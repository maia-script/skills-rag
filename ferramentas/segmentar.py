"""Validação local e cortes Markdown. Nenhum conteúdo recuperado é executado."""
import hashlib
import json
import re
import stat
from pathlib import Path

MAX_MANIFESTO = 2_000_000
MAX_POLITICA = 256_000
CAMPOS = re.compile(r"^([A-Za-z_][\w.-]*):(?:[ \t]+(.*))?$")
TITULO = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.+?)\s*$")
CERCA = re.compile(r"^[ \t]*(\x60{3,}|~{3,})")


def _local(caminho, raiz):
    """Rejeita travessia, links simbólicos e junções mesmo no Windows antigo."""
    raiz = Path(raiz).absolute()
    p = Path(caminho)
    if ".." in p.parts or (not p.is_absolute() and p.anchor):
        raise ValueError("Caminho não permitido")
    p = p if p.is_absolute() else raiz / p
    rel = p.relative_to(raiz)
    atual = raiz
    for parte in rel.parts:
        if ":" in parte:
            raise ValueError("Caminho com fluxo alternativo")
        atual = atual / parte
        info = atual.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError("Link ou junção em caminho de skill")
    if not p.resolve(strict=True).is_relative_to(raiz.resolve(strict=True)):
        raise ValueError("Arquivo fora da raiz")
    return p


def _ler(p, limite):
    if not stat.S_ISREG(p.lstat().st_mode):
        raise ValueError("Apenas arquivos regulares")
    with p.open("rb") as fp:
        dados = fp.read(limite + 1)
    if len(dados) > limite or b"\0" in dados:
        raise ValueError("Tamanho excessivo ou conteúdo binário")
    return dados


def _campos(linhas):
    """Lê somente um mapa de chaves simples. Nunca instancia objetos YAML."""
    campos = {}
    atual = None
    for linha in linhas:
        if not linha.strip() or linha.lstrip().startswith("#"):
            continue
        if linha.startswith(" ") and atual:
            campos[atual][1].append(linha)
            continue
        m = CAMPOS.fullmatch(linha)
        if not m or m[1] in campos:
            raise ValueError("Cabeçalho ausente, inválido ou duplicado")
        atual = m[1]
        campos[atual] = ((m[2] or "").strip(), [])
    return campos


def _escalar(par):
    valor, extras = par
    if re.fullmatch(r"[>|][-+]?", valor):
        sep = " " if valor.startswith(">") else "\n"
        valor = sep.join(l.strip() for l in extras)
    elif extras:
        raise ValueError("Escalar YAML não suportado")
    elif valor.startswith('"'):
        valor = json.loads(valor)
    elif valor.startswith("'"):
        if not re.fullmatch(r"'(?:[^']|'')*'", valor):
            raise ValueError("Aspas inválidas")
        valor = valor[1:-1].replace("''", "'")
    else:
        valor = re.split(r"\s+#", valor, 1)[0]
        if (valor.startswith(("!", "&", "*", "{", "[", "#", "- ")) or ": " in valor
                or valor.lower() in {"null", "~", "true", "false"}
                or re.fullmatch(r"[+-]?\d+(\.\d+)?", valor)):
            raise ValueError("Esperado escalar textual simples")
    if not valor.strip():
        raise ValueError("Campo obrigatório vazio")
    return valor.strip()


def _booleano(par):
    v, extras = par
    v = re.split(r"\s+#", v, 1)[0].lower()
    if extras or v not in {"true", "false"}:
        raise ValueError("Esperado booleano explícito na política")
    return v == "true"


def _modo(cabecalho, config):
    desativada = _booleano(cabecalho.get("disable-model-invocation", ("false", [])))
    mapa = _campos(config.splitlines())
    linha, filhos = mapa.get("policy", ("", []))
    if linha:
        raise ValueError("O mapa policy deve ser indentado")
    if filhos:
        recuo = min(len(s) - len(s.lstrip(" ")) for s in filhos)
        regras = _campos([s[recuo:] for s in filhos])
        if "allow_implicit_invocation" in regras:
            implicita = _booleano(regras["allow_implicit_invocation"])
            if implicita and desativada:
                raise ValueError("Políticas contraditórias")
            desativada = not implicita
    return "M" if desativada else "?"


def _recursos(pasta):
    """Lista caminhos relativos. Os anexos não são carregados nem validados por hash."""
    encontrados = []
    pendentes = [pasta / nome for nome in ("agents", "references", "scripts", "assets")]
    while pendentes:
        caminho = pendentes.pop()
        try:
            info = caminho.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError("Link ou junção em recursos auxiliares")
        if stat.S_ISDIR(info.st_mode):
            pendentes.extend(caminho.iterdir())
        elif stat.S_ISREG(info.st_mode):
            encontrados.append(caminho.relative_to(pasta).as_posix())
        else:
            raise ValueError("Recurso não regular")
    return sorted(encontrados)


def validar(caminho: Path, raiz: Path, sha256: str, nomes: set[str],
            manual: str, politica: bool = True) -> tuple[str, str, list[str]]:
    """Confere bytes, identidade e política do manifesto sob a raiz informada."""
    p = _local(caminho, raiz)
    if p.name != "SKILL.md" or manual not in {"M", "?"}:
        raise ValueError("Manifesto ou modo não reconhecido")
    raw = _ler(p, MAX_MANIFESTO)
    if hashlib.sha256(raw).hexdigest() != sha256.lower():
        raise ValueError("SHA-256 divergente")
    texto = raw.decode("utf-8-sig")
    linhas = texto.splitlines()
    if not linhas or linhas[0].rstrip() != "---":
        raise ValueError("Falta o cabeçalho YAML")
    fim = next((i for i, s in enumerate(linhas[1:], 1) if s.rstrip() == "---"), None)
    if fim is None:
        raise ValueError("Cabeçalho YAML não encerrado")
    campos = _campos(linhas[1:fim])
    if "name" not in campos or "description" not in campos:
        raise ValueError("Faltam name e/ou description")
    nome = _escalar(campos["name"])
    if nome not in nomes or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", nome):
        raise ValueError("Nome divergente")
    desc = _escalar(campos["description"])
    recursos = _recursos(p.parent)
    if politica:
        config = ""
        if "agents/openai.yaml" in recursos:
            aux = _local(p.parent / "agents/openai.yaml", raiz)
            config = _ler(aux, MAX_POLITICA).decode("utf-8-sig")
        if _modo(campos, config) != manual:
            raise ValueError("Política divergente do catálogo")
    return texto, desc, recursos


def _blocos(linhas, i):
    """Intervalos [i, j) com fronteiras somente fora de cercas, tabelas e código."""
    n = len(linhas)
    while i < n:
        j = i + 1
        s = linhas[i]
        titulo = TITULO.match(s)
        cerca = CERCA.match(s)
        if cerca:
            marca = cerca[1]
            fechamento = re.compile(r"^[ \t]*" + re.escape(marca[0]) + "{%d,}" % len(marca) + r"[ \t]*$")
            while j < n:
                j += 1
                if fechamento.fullmatch(linhas[j - 1]):
                    break
        elif not titulo and s.startswith(("    ", "\t")):
            while j < n and (not linhas[j].strip() or linhas[j].startswith(("    ", "\t"))):
                j += 1
        elif not titulo and "|" in s:
            while (j < n and "|" in linhas[j] and not TITULO.match(linhas[j])
                   and not CERCA.match(linhas[j])):
                j += 1
        yield i, j, titulo
        i = j


def _partes(linhas, secao, blocos):
    if not blocos or not any(linhas[a].strip() and not TITULO.match(linhas[a]) for a, _, _ in blocos):
        return
    # Estimativa portátil de 4 bytes UTF-8 por token. Linhas e blocos atômicos
    # podem exceder o alvo. O recuo reaproveita no máximo 60 tokens estimados.
    inicio = 0
    while inicio < len(blocos):
        fim = inicio
        custo = 0
        while fim < len(blocos):
            peso = blocos[fim][2]
            if fim > inicio and custo + peso > 2400:
                break
            custo += peso
            fim += 1
        a, b = blocos[inicio][0], blocos[fim - 1][1]
        texto = "\n".join(linhas[a:b])
        if texto.strip():
            yield dict(secao=secao, inicio=a + 1, fim=b, texto=texto)
        if fim >= len(blocos):
            break
        novo, saldo = fim, min(240, 2400 - blocos[fim][2])
        while novo > inicio + 1 and blocos[novo - 1][2] <= saldo:
            saldo -= blocos[novo - 1][2]
            novo -= 1
        inicio = novo


def trechos(texto: str) -> list[dict]:
    """Devolve linhas originais, com índices inclusivos iniciados em 1 e caminho dos títulos."""
    linhas = texto.splitlines()
    i = 0
    if linhas and linhas[0].lstrip("\ufeff").rstrip() == "---":
        i = next((n + 1 for n in range(1, len(linhas)) if linhas[n].rstrip() == "---"), 0)
    caminho, blocos, partes = [], [], []
    secao = "Início"
    for a, b, titulo in _blocos(linhas, i):
        if titulo:
            partes.extend(_partes(linhas, secao, blocos))
            blocos = []
            nivel = len(titulo[1])
            while caminho and caminho[-1][0] >= nivel:
                caminho.pop()
            caminho.append((nivel, re.sub(r"\s+#+$", "", titulo[2])))
            secao = " > ".join(s for _, s in caminho)
        peso = sum(len(l.encode("utf-8")) + 1 for l in linhas[a:b])
        blocos.append((a, b, peso))
    partes.extend(_partes(linhas, secao, blocos))
    return partes
