"""Recuperação híbrida e geração de um roteiro com referências verificáveis."""
import re
from collections import Counter

from indice import Indice, catalogo, normalizar


def combinar(*rankings):
    soma = Counter()
    for ordem in rankings:
        for posicao, chave in enumerate(dict.fromkeys(ordem), 1):
            soma[chave] += 1 / (60 + posicao)
    return soma


def consulta(palavras):
    return " OR ".join(f'"{t}"' for t in palavras[:32])


def separar(pedido):
    # Só divida onde há evidência de outro resultado. "Pest e PHPUnit" é uma única intenção.
    p = normalizar(pedido)
    if (re.search(r"\b(pr|pull request|diff)\b", p)
            and re.search(r"\b(mapear|mapeie|mapa|mapearmos|grafo)\b", p)
            and re.search(r"\b(e|depois|entao|tambem)\b", p)):
        return ["understand", "understand-diff"]
    return [s.strip() for s in re.split(
        r";|\n|,\s*depois\s+|\s+e\s+(?:depois\s+|em seguida\s+|(?=(?:gravar|transcrever|medir|testar|publicar|mapear|revisar|gerar|criar|editar|comparar|avaliar|analisar|\$)\b))",
        pedido, flags=re.I) if s.strip()]


class Motor(Indice):
    def _corpo(self, palavras, permitidos):
        texto = consulta(palavras)
        sql = """SELECT s.id FROM corpo JOIN secoes s ON s.rowid=corpo.rowid
                 WHERE corpo MATCH ? ORDER BY bm25(corpo,4,1),s.rowid LIMIT 90"""
        return list(dict.fromkeys(s[0] for s in self.db.execute(sql, (texto,)) if s[0] in permitidos))

    def buscar(self, pedido, categoria=None, limite=5):
        q = pedido.strip().casefold()
        nome = q.removeprefix("$")
        if nome in self.itens:
            return [nome] if not categoria or categoria == self.itens[nome]["categoria"] else []
        if q.startswith("$") or re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)+", q):
            return []
        ts = self.termos(q)[:32]
        if not ts:
            return []
        possiveis = {k for k, i in self.itens.items() if not categoria or i["categoria"] == categoria}
        if "publicar" not in ts and "compartilhar" not in ts:
            possiveis.discard("understand-publish")
        sql = """SELECT id, bm25(busca,0,3.0,5.0,1.8,0.3) AS peso FROM busca
                 WHERE busca MATCH ? ORDER BY peso,id"""
        lexico = {r[0]: -r[1] for r in self.db.execute(sql, (consulta(ts),)) if r[0] in possiveis}
        # Busque termos originais também nas seções, mesmo se o catálogo usou um sinônimo.
        brutos = [t for t in normalizar(q).split() if t not in self.stop]
        corpo = self._corpo(list(dict.fromkeys(brutos+ts)), possiveis)
        if not lexico and not corpo and (not self.vetor or len(ts) < 2):
            return []
        rankings = [list(lexico)[:60]]
        if self.vetor:
            rankings.append(self.vetor.ranking(pedido, possiveis))
        rrf = combinar(*rankings)
        # Seções já carregadas podem melhorar ou ampliar a busca sem monopolizar
        # resultados porque só algumas fontes podem estar presentes no perfil.
        top = max(lexico.values(), default=1)
        notas = {}
        for k in set(rrf) | set(corpo[:12]):
            if k in corpo[:12] or (not lexico and k not in rrf):
                # Uma fonte removida depois de indexada não serve de evidência.
                estado = self.indexar([k])
                if "bloqueado" in estado or "somente_catalogo" in estado:
                    if k not in rrf:
                        continue
                    corpo.remove(k)
            bonus = 0.0
            if k in corpo:
                bonus = (0.12 if lexico else 1) / (1 + corpo.index(k)/6)
            especificos = set(self.termos(k)) & set(ts)
            notas[k] = 60 * rrf[k] + 1.5 * lexico.get(k, 0)/top + bonus + 0.06*len(especificos)
        saida, vistos = [], set()
        for k in sorted(notas, key=lambda x: (-notas[x], x)):
            familia = self.grupo.get(k, k)
            if familia not in vistos:
                vistos.add(familia)
                saida.append(k)
                if len(saida) >= limite:
                    break
        return saida

    def evidencias(self, k, pedido, limite=3):
        partes = self.secoes(k)
        t = set(self.termos(pedido))
        def valor(s):
            titulo = set(self.termos(s["secao"]))
            afinidade = len(t.intersection(titulo))*4 + len(t.intersection(self.termos(s["texto"])))
            if titulo.intersection({"requisitos", "requirement", "requirements", "workflow", "usage", "steps"}):
                afinidade += 2
            return -afinidade, s["inicio"]
        escolhidas = []
        for s in sorted(partes, key=valor):
            if len(escolhidas) >= limite:
                break
            if len(s["texto"].strip()) < 25:
                continue
            if not any(a["inicio"] <= s["fim"] and s["inicio"] <= a["fim"] for a in escolhidas):
                escolhidas.append(s)
        return escolhidas or partes[:1]

    def etapa(self, pedido, ids):
        k = ids[0]
        item = self.itens[k]
        origem = self.fontes[k]
        req = self.requisitos[k]
        with self.db:
            estado, material = self.sincronizar(k)
        citacao = f"catalogo/skills.jsonl#L{self.linhas[k]}"
        slug = self.grupo.get(k)
        fam = self.familias.get(slug, self.roteiros.get(k, {}))
        criterio = fam.get("escolha", {}).get(k, item["uso"])
        passos = fam.get("passos", [
            f"Delimite entradas e resultado para a tarefa «{item['uso']}».",
            f"Confira a fonte de {k} e valide seus pré-requisitos no ambiente.",
            "Aplique somente as instruções pertinentes ao pedido e guarde uma evidência da entrega.",
        ])
        res = dict(id=k, categoria=item["categoria"], uso=item["uso"], manual=item["manual"],
                   citacao=citacao, url=origem["url"], sha256_origem=origem["sha256"],
                   manifesto=item["manifesto"], sha256_local=item["sha256"],
                   familia=slug, escolha=criterio, passos=passos,
                   roteiro=("catalogo/familias.json#" + slug if slug else
                            "catalogo/roteiros.json#" + k if k in self.roteiros else None),
                   validacao=fam.get("validacao", "Compare o artefato produzido com o resultado solicitado e registre o teste realizado."),
                   dependencias=req["dependencias"], efeitos=req["efeitos"], plataforma=req["plataforma"],
                   observacao=req.get("observacao", ""), estado_ferramenta="nao_verificada",
                   estado_fonte=estado, trechos=[], alternativas=[
                       {"id": x, "uso": self.itens[x]["uso"]} for x in ids[1:]])
        if estado == "bloqueado":
            res.update(passos=[], validacao="Revise a fonte divergente.", roteiro=None)
        if material:
            tipo, rel, sha, _, desc, recursos = material
            partes = self.evidencias(k, pedido)
            for t in partes:
                t["citacao"] = f"{rel}#L{t['inicio']}-L{t['fim']}"
            res.update(estado_fonte="conferido", fonte=tipo, caminho=rel, sha256=sha,
                       descricao=desc, trechos=partes, recursos=recursos)
        return res

    def responder(self, pedido, categoria=None, obter=False):
        etapas = []
        lacunas = []
        partes = separar(pedido)
        if len(partes) > 3:
            return dict(estado="esclarecer", pergunta="Quais são as três primeiras entregas?", etapas=[])
        for parte in partes:
            if self.termos(parte) == ["prototipo"] and parte.strip().lstrip("$").lower() != "prototype":
                return dict(estado="esclarecer", etapas=[],
                            pergunta="Você quer comparar interfaces ou testar uma hipótese de lógica?")
            ids = self.buscar(parte, categoria)
            if not ids:
                lacunas.append(parte)
                continue
            if any(s["id"] == ids[0] for s in etapas):
                continue
            if obter:
                from fontes import obter as obter_fonte
                if self.perfil is None or not (self.perfil / self.itens[ids[0]]["manifesto"]).exists():
                    obter_fonte(ids[0], self.local / "fontes")
            etapas.append(self.etapa(parte, ids))
        estado = "orientacao" if etapas else "lacuna"
        if etapas and lacunas:
            estado = "parcial"
        if any(s["estado_fonte"] == "bloqueado" for s in etapas):
            estado = "bloqueado"
        return dict(estado=estado, etapas=etapas, lacunas=lacunas, executado=False)
