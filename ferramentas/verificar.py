"""Regressão e métricas. Sem downloads, sem acesso ao perfil de skills."""
import argparse
import json
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "ferramentas"), str(ROOT)]
from rag import Motor


def medir(m, lote, detalhes=False):
    casos = [json.loads(l) for l in (ROOT / "testes" / (lote+".jsonl")).read_text("utf-8").splitlines()]
    top1 = top3 = 0
    inicio = time.perf_counter()
    for caso in casos:
        ids = m.buscar(caso["q"])
        correto = set(caso["ids"])
        if not correto or not correto.issubset(m.itens):
            raise ValueError("Gabarito inválido.")
        top1 += bool(correto.intersection(ids[:1]))
        top3 += bool(correto.intersection(ids[:3]))
        if detalhes and not correto.intersection(ids[:1]):
            print(json.dumps(dict(q=caso["q"], alvo=caso["ids"], ranking=ids[:3]), ensure_ascii=False))
    print(json.dumps(dict(lote=lote, modo="FTS5+E5" if m.vetor else "FTS5", total=len(casos),
                          top1=top1, top3=top3,
                          ms_por_busca=round(1000*(time.perf_counter()-inicio)/len(casos), 2))))
    return top1 == len(casos)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--e5", action="store_true")
    cli.add_argument("--detalhes", action="store_true")
    cli.add_argument("--so-ajuste", action="store_true")
    args = cli.parse_args()
    suite = unittest.defaultTestLoader.discover(str(ROOT/"testes"))
    sucesso = unittest.TextTestRunner().run(suite).wasSuccessful()
    with tempfile.TemporaryDirectory() as pasta:
        m = Motor(local=Path(pasta).resolve(), perfil=None)
        try:
            if args.e5:
                from vetores import E5
                from indice import LOCAL
                m.vetor = E5(LOCAL / "e5", m.db, m.descricoes)
            sucesso = medir(m, "consultas", args.detalhes) and sucesso
            if not args.so_ajuste:
                medir(m, "ineditas", args.detalhes)
                medir(m, "reserva", args.detalhes)
        finally:
            m.db.close()
    if not sucesso:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
