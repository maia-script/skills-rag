"""Revalida e indexa arquivos permitidos que já existem. Não baixa pacotes."""
import argparse
import json
import sqlite3
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from indice import Indice, VERSAO


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("ids", nargs="*", help="Omitir para indexar todos os IDs")
    ap.add_argument("--e5", action="store_true")
    ap.add_argument("--sem-perfil", action="store_true", help="Usar apenas .local/fontes/")
    op = ap.parse_args()
    inicio = time.perf_counter()
    try:
        m = Indice(perfil=None if op.sem_perfil else Path.home(), e5=op.e5)
        if set(op.ids) - m.itens.keys():
            ap.error("ID fora do catálogo.")
        estados = m.indexar(list(dict.fromkeys(op.ids)) or None)
        info = {k: len(v) for k, v in estados.items()}
        info["trechos_no_indice"] = m.db.execute("SELECT count(*) FROM secoes").fetchone()[0]
        info["versao"] = VERSAO
        info["segundos"] = round(time.perf_counter()-inicio, 3)
        if op.e5:
            from vetores import REVISAO
            info["e5"] = REVISAO
        if "bloqueado" in estados:
            info["revisar"] = estados["bloqueado"]
        print(json.dumps(info, ensure_ascii=False))
        if "bloqueado" in estados:
            sys.exit(1)
    except (OSError, ValueError, KeyError, sqlite3.Error, ImportError) as exc:
        ap.error(str(exc))


if __name__ == "__main__":
    main()
