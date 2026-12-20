"""Catálogo, validação e persistência incremental em SQLite FTS5."""
import hashlib
import json
import re
import sqlite3
import unicodedata
from pathlib import Path

from fontes import origens
from segmentar import trechos, validar

RAIZ = Path(__file__).resolve().parents[1]
CAT = RAIZ / "catalogo"
LISTA = CAT / "skills.jsonl"
LOCAL = RAIZ / ".local"
PLUGIN = ".codex/plugins/cache/openai-curated-remote/superpowers/7.1.0/skills"
VERSAO = "secoes-2"
AREAS = "agentes codigo qualidade sistemas dados design audiovisual marketing conhecimento operacoes".split()


def dados(nome):
    return json.loads((CAT / (nome + ".json")).read_text("utf-8"))


def catalogo(arquivo=LISTA):
    itens = {}
    for n, s in enumerate(Path(arquivo).read_text("utf-8-sig").splitlines(), 1):
        x = json.loads(s)
        k = x["id"]
        bases = [".agents/skills", ".codex/skills"]
        if k == "verification-before-completion":
            bases.append(PLUGIN)
        if (not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", k) or k in itens
                or x["categoria"] not in AREAS or x["manual"] not in ("?", "M")
                or not re.fullmatch("[0-9a-f]{64}", x["sha256"])
                or x["manifesto"] not in [f"{base}/{k}/SKILL.md" for base in bases]):
            raise ValueError(f"Registro inválido ou duplicado na linha {n}")
        itens[k] = x
    return itens


def normalizar(texto):
    limpo = unicodedata.normalize("NFKD", texto.casefold())
    return " ".join(re.findall(r"[^\W_]+", "".join(c for c in limpo if not unicodedata.combining(c))))


def hash_texto(s):
    return hashlib.sha256(s.encode()).hexdigest()


def serial(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False)


class Indice:
    def __init__(self, local=LOCAL, perfil=Path.home(), e5=False, arquivo=LISTA):
        self.local = Path(local).absolute()
        if self.local.is_symlink() or self.local.resolve() != self.local.parent.resolve() / self.local.name:
            raise ValueError("Diretório local redirecionado")
        self.local = self.local.resolve()
        self.local.mkdir(exist_ok=True, parents=True)
        self.perfil = Path(perfil).resolve() if perfil else None
        self.itens = catalogo(arquivo)
        if arquivo != LISTA and self.itens != catalogo():
            raise ValueError("A lista precisa corresponder à edição registrada.")
        self.linhas = {k: i for i, k in enumerate(self.itens, 1)}
        self.fontes = origens()
        self.requisitos = dados("requisitos")
        self.familias = dados("familias")
        self.roteiros = dados("roteiros")
        self.grupo = {k: slug for slug, f in self.familias.items() for k in f["membros"]}
        self.sin = dados("sinonimos")
        self.stop = set(self.sin["ignorar"])
        if self.itens.keys() != self.fontes.keys() or self.itens.keys() != self.requisitos.keys():
            raise ValueError("Listas de IDs inconsistentes.")
        for k, x in self.itens.items():
            if (x["sha256"] != self.fontes[k]["sha256_local"]
                    or (x["manual"] == "M") != self.fontes[k]["manual"]
                    or self.requisitos[k]["manual"] != x["manual"]):
                raise ValueError(f"Conflito de política ou hash de {k}")
        arq = self.local / "indice.sqlite3"
        if arq.is_symlink():
            raise ValueError("Índice redirecionado.")
        self.db = sqlite3.connect(arq, timeout=40)
        self.db.row_factory = sqlite3.Row
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS fichas(id TEXT PRIMARY KEY, assinatura, categoria, requisitos, manual);
        CREATE VIRTUAL TABLE IF NOT EXISTS busca USING fts5(id UNINDEXED,nome,uso,intencao,area);
        CREATE TABLE IF NOT EXISTS fontes(id TEXT PRIMARY KEY, versao, tipo, caminho, sha, descricao, recursos);
        CREATE TABLE IF NOT EXISTS secoes(
            id, caminho, sha, titulo, inicio INTEGER, fim INTEGER, texto,
            UNIQUE(id,caminho,sha,inicio,fim));
        CREATE VIRTUAL TABLE IF NOT EXISTS corpo USING fts5(titulo,texto,content=secoes);
        CREATE TRIGGER IF NOT EXISTS inserir AFTER INSERT ON secoes BEGIN
          INSERT INTO corpo(rowid,titulo,texto) VALUES(new.rowid,new.titulo,new.texto);
        END;
        CREATE TRIGGER IF NOT EXISTS apagar AFTER DELETE ON secoes BEGIN
          INSERT INTO corpo(corpo,rowid,titulo,texto) VALUES('delete',old.rowid,old.titulo,old.texto);
        END;
        """)
        self.vetor = None
        self._fichas(e5)

    def termos(self, texto):
        sub = self.sin["equivalencias"]
        return list(dict.fromkeys(sub.get(t, t) for t in normalizar(texto).split() if t not in self.stop))

    def _fichas(self, e5):
        antigos = dict(self.db.execute("SELECT id,assinatura FROM fichas"))
        descricoes = {}
        chave = hash_texto(serial([self.sin["ignorar"], self.sin["equivalencias"]]))
        with self.db:
            for k in antigos.keys()-self.itens.keys():
                self._limpar(k)
                self.db.execute("DELETE FROM fichas WHERE id=?", (k,))
                self.db.execute("DELETE FROM busca WHERE id=?", (k,))
            for k, item in self.itens.items():
                req = serial(self.requisitos[k])
                familia = self.familias.get(self.grupo.get(k), {})
                extra = self.sin["intencoes"].get(k, "")
                criterio = familia.get("escolha", {}).get(k, "")
                descricoes[k] = f"{item['uso']}. {k.replace('-', ' ')}. {extra} {criterio}".strip()
                sig = hash_texto(serial(item)+chave+extra+req+criterio+VERSAO+self.fontes[k]["sha256"])
                if antigos.get(k) == sig:
                    continue
                if k in antigos:
                    self.db.execute("DELETE FROM busca WHERE id=?", (k,))
                self.db.execute("INSERT OR REPLACE INTO fichas VALUES(?,?,?,?,?)",
                                (k, sig, item["categoria"], req, item["manual"]))
                campos = (k, item["uso"], extra+" "+criterio, item["categoria"])
                self.db.execute("INSERT INTO busca VALUES(?,?,?,?,?)",
                                (k, *(" ".join(self.termos(t)) for t in campos)))
            # Descarte fontes que deixaram de fazer parte das revisões permitidas.
            for k, rev, tipo, sha in self.db.execute("SELECT id,versao,tipo,sha FROM fontes").fetchall():
                esperado = self.itens[k]["sha256"] if tipo == "perfil" else self.fontes[k]["sha256"]
                if sha != esperado or rev != VERSAO:
                    self._limpar(k)
        self.descricoes = descricoes
        if e5:
            from vetores import E5
            self.vetor = E5(self.local / "e5", self.db, descricoes)

    def _limpar(self, k):
        self.db.execute("DELETE FROM secoes WHERE id=?", (k,))
        self.db.execute("DELETE FROM fontes WHERE id=?", (k,))

    def ler(self, k):
        item, fonte = self.itens[k], self.fontes[k]
        caminho = item["manifesto"]
        if self.perfil and ((self.perfil / caminho).exists() or (self.perfil / caminho).is_symlink()):
            base, sha, tipo, nomes = self.perfil, item["sha256"], "perfil", {k}
            rel = caminho
        else:
            base, sha, tipo, nomes = self.local, fonte["sha256"], "origem", {k, fonte["nome_original"]}
            caminho = "fontes/" + k + "/SKILL.md"
            rel = ".local/" + caminho
            if not (base / caminho).exists() and not (base / caminho).is_symlink():
                return None
        texto, desc, recursos = validar(base / caminho, base, sha, nomes, item["manual"], tipo == "perfil")
        return tipo, rel, sha, texto, desc, recursos

    def sincronizar(self, k):
        """Revalida mesmo em acertos de cache. Uma alteração não pode servir trechos antigos."""
        try:
            atual = self.ler(k)
        except (OSError, RuntimeError, ValueError):
            self._limpar(k)
            return "bloqueado", None
        if atual is None:
            self._limpar(k)
            return "somente_catalogo", None
        tipo, rel, sha, texto, desc, recursos = atual
        anterior = self.db.execute("SELECT * FROM fontes WHERE id=?", (k,)).fetchone()
        meta = (k, VERSAO, tipo, rel, sha, desc, serial(recursos))
        if anterior is not None and tuple(anterior) == meta:
            return "conferido", atual
        novos = trechos(texto)
        # O hash do arquivo muda mesmo para parágrafos preservados. Só atualize a
        # proveniência desses trechos, sem reescrever seus termos no índice FTS.
        existentes = {(s["titulo"], s["inicio"], s["fim"], s["texto"]): s["rowid"]
                      for s in self.db.execute("SELECT rowid,* FROM secoes WHERE id=?", (k,))}
        inserir = []
        for t in novos:
            chave = t["secao"], t["inicio"], t["fim"], t["texto"]
            if existentes.pop(chave, None) is None:
                inserir.append((k, rel, sha, *chave))
        self.db.executemany("DELETE FROM secoes WHERE rowid=?", [(i,) for i in existentes.values()])
        self.db.execute("UPDATE secoes SET caminho=?,sha=? WHERE id=?", (rel, sha, k))
        self.db.executemany("INSERT INTO secoes VALUES(?,?,?,?,?,?,?)", inserir)
        self.db.execute("INSERT OR REPLACE INTO fontes VALUES(?,?,?,?,?,?,?)", meta)
        return "atualizado", atual

    def indexar(self, ids=None):
        resumo = {}
        with self.db:
            for k in self.itens if ids is None else ids:
                estado, _ = self.sincronizar(k)
                resumo.setdefault(estado, []).append(k)
        return resumo

    def secoes(self, k):
        return [dict(s) for s in self.db.execute(
            "SELECT titulo AS secao,inicio,fim,texto FROM secoes WHERE id=? ORDER BY inicio", (k,))]
