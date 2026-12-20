"""Consulta local de skills. Sem --obter não baixa fontes. Nunca executa a skill."""
import argparse
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from indice import AREAS, LISTA
from rag import Motor


def formatar(r):
    if r["estado"] == "esclarecer":
        return r["pergunta"]
    blocos = []
    for i, s in enumerate(r["etapas"], 1):
        modo = "invocação explícita" if s["manual"] == "M" else "conferir política do cliente"
        linha = [f"### [{i}] {s['id']} · {s['categoria']} · {modo}",
                 s["escolha"], f"Catálogo — {s['citacao']}", f"Original — {s['url']}",
                 "Fonte " + {"conferido":"conferida", "somente_catalogo":"apenas no catálogo", "bloqueado":"bloqueada"}[s["estado_fonte"]] + " · ferramentas por verificar"]
        if s["familia"]:
            linha.append(f"Fluxo compartilhado — {s['roteiro']}")
        elif s["roteiro"]:
            linha.append("Roteiro — " + s["roteiro"])
        if s["estado_fonte"] == "bloqueado":
            linha.append("Arquivo inválido ou política divergente. Revise a cópia antes de usar.")
            blocos.append("\n".join(linha))
            continue
        if s["estado_fonte"] == "somente_catalogo":
            linha.append(f"Para ler o manifesto verificado, consulte {s['id']} com --obter.")
        else:
            linha.append(f"{s['caminho']} · SHA-256 {s['sha256']}")
        linha.append("Plataforma — " + s["plataforma"])
        if s["dependencias"]:
            linha.append("Pré-requisitos — " + " · ".join(s["dependencias"]))
        if s["efeitos"]:
            linha.append("Efeitos possíveis — " + " · ".join(s["efeitos"]))
        if s["observacao"]:
            linha.append(s["observacao"])
        linha.extend(f"{j}. {p}" for j, p in enumerate(s["passos"], 1))
        linha.append("Verificação proposta — " + s["validacao"])
        for t in s["trechos"]:
            linha.append(f"• {t['secao']} · {t['citacao']}")
            linha.append("> " + t["texto"][:400].strip().replace("\n", "\n> ")
                         + (" […]" if len(t["texto"]) > 400 else ""))
        if s["alternativas"]:
            linha.append("Outras opções\n" + "\n".join(
                f"- {a['id']} — {a['uso']}" for a in s["alternativas"]))
        blocos.append("\n".join(linha))
    if r.get("lacunas") or not blocos:
        blocos.append("Sem resultado. Informe a ação, o artefato e a plataforma.")
    if r.get("sintese"):
        blocos.insert(0, "Síntese local\n" + r["sintese"])
    return "\n\n".join(blocos) + "\n\nConsulta concluída. Nenhuma skill executada."


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("entrada", nargs="+", help="Pedido ou caminho do JSONL seguido do pedido")
    ap.add_argument("--categoria", choices=AREAS)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--obter", action="store_true", help="Baixar o SKILL.md público de cada primeira opção")
    ap.add_argument("--e5", action="store_true", help="Combinar FTS5 com embeddings locais")
    ap.add_argument("--sem-perfil", action="store_true", help="Ignorar instalações no perfil")
    ap.add_argument("--llm-local", type=int, metavar="PORTA", help="Sintetizar com llama-server local")
    grupo = ap.add_mutually_exclusive_group()
    grupo.add_argument("--secoes", action="store_true")
    grupo.add_argument("--linhas", type=int, nargs=2, metavar=("DE", "ATE"))
    grupo.add_argument("--conferir", action="store_true")
    grupo.add_argument("--jsonl", action="store_true")
    args = ap.parse_intermixed_args()
    entrada = args.entrada[:]
    arquivo = Path(entrada.pop(0)).resolve() if entrada[0].endswith(".jsonl") else LISTA
    q = " ".join(entrada).strip()
    try:
        m = Motor(perfil=None if args.sem_perfil else Path.home(), e5=args.e5, arquivo=arquivo)
        def emitir(d):
            print(json.dumps(d, ensure_ascii=False))
        if args.jsonl or args.conferir:
            chaves = [k for k, x in m.itens.items() if (not args.categoria or x["categoria"] == args.categoria)
                      and (not q or q.removeprefix("$") == k)]
            if not chaves:
                ap.error("ID ou categoria sem correspondência.")
            if args.jsonl:
                for k in chaves:
                    emitir(m.itens[k])
            else:
                emitir(m.indexar(chaves))
            return
        if not q or len(q) > 4096:
            ap.error("Informe um pedido de até 4096 caracteres.")
        if args.secoes or args.linhas:
            k = q.removeprefix("$")
            if k not in m.itens or not m.buscar(k, args.categoria):
                ap.error("Informe um ID exato compatível com a categoria.")
            if args.obter:
                from fontes import obter
                obter(k, m.local / "fontes")
            with m.db:
                estado, material = m.sincronizar(k)
            if not material:
                ap.error(f"Fonte {estado}. Confira o perfil ou use --sem-perfil --obter.")
            tipo, rel, sha, texto, _, _ = material
            resposta = dict(id=k, caminho=rel, fonte=tipo, sha256=sha)
            if args.secoes:
                resposta["secoes"] = [{a: v for a, v in s.items() if a != "texto"} for s in m.secoes(k)]
            else:
                ini, fim = args.linhas
                linhas = texto.splitlines()
                if not (1 <= ini <= fim <= len(linhas) and fim-ini < 200):
                    ap.error("Intervalo fora do arquivo ou acima de 200 linhas.")
                resposta.update(linhas=[ini, fim], texto="\n".join(linhas[ini-1:fim]))
            emitir(resposta)
            return
        r = m.responder(q, args.categoria, args.obter)
        if args.llm_local is not None and r["estado"] == "orientacao":
            from gerar import sintetizar
            r["sintese"] = sintetizar(q, r["etapas"], args.llm_local)
        if args.json:
            emitir(r)
        else:
            print(formatar(r))
    except (ValueError, KeyError, OSError, sqlite3.Error, ImportError) as e:
        ap.error(str(e))


if __name__ == "__main__":
    main()
