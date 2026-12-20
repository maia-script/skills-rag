"""Consulta de proveniência e cópia pontual de um manifesto público para o cache."""
import argparse
import hashlib
import json
import re
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CATALOGO = RAIZ / "catalogo" / "origens.json"
LIMITE = 2_000_000
_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
_RAW = re.compile(
    r"https://raw\.githubusercontent\.com/"
    r"([A-Za-z0-9_-]+/[A-Za-z0-9_-][\w.-]*)/"
    r"[0-9a-f]{40}/(?:[\w.-]+/)*SKILL\.md", re.ASCII
)


def origens() -> dict[str, dict]:
    """Lê o inventário de origens sem abrir conexões ou importar código externo."""
    return json.loads(CATALOGO.read_text(encoding="utf-8"))


def _validar(chave: str, item: dict) -> None:
    if not _ID.fullmatch(chave):
        raise ValueError("Identificador inválido.")
    url = item.get("url", "")
    if not url:
        raise ValueError("Fonte sem endereço público verificado.")
    m = _RAW.fullmatch(url)
    if not m or m[1] != item["repositorio"] or {"..", "."}.intersection(url.split("/")):
        raise ValueError("Endereço fora das origens permitidas.")
    if not re.fullmatch(r"[0-9a-f]{64}", item.get("sha256", "")):
        raise ValueError("Falta o hash da fonte original.")


class _SemRedirecao(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("A origem tentou redirecionar a consulta.")


def _baixar(url: str) -> bytes:
    # Só URLs montadas no catálogo passam pela validação de obter().
    cliente = urllib.request.build_opener(_SemRedirecao())
    req = urllib.request.Request(url, headers={"User-Agent": "skills-rag/1"})
    with cliente.open(req, timeout=20) as resposta:
        if resposta.geturl() != url or resposta.status != 200:
            raise ValueError("Resposta de origem inesperada.")
        dados = resposta.read(LIMITE + 1)
    if len(dados) > LIMITE:
        raise ValueError("Manifesto acima do limite de tamanho.")
    return dados


def _destino_seguro(alvo: Path) -> None:
    # Caminhos Temp do Windows podem abreviar o diretório do usuário em 8.3.
    raiz = alvo.parent.parent.resolve()
    if ".." in alvo.parts or alvo.resolve() != raiz / alvo.parent.name / alvo.name:
        raise ValueError("Atalho ou desvio no destino.")
    if any(p.is_symlink() or getattr(p, "is_junction", lambda: False)()
           for p in (alvo, *alvo.parents)):
        raise ValueError("O destino contém um link simbólico.")


def _conferir(dados: bytes, esperado: str) -> None:
    if len(dados) > LIMITE or hashlib.sha256(dados).hexdigest() != esperado:
        raise ValueError("Hash da origem divergente. Nenhum arquivo será substituído.")
    dados.decode("utf-8-sig")


def obter(id: str, destino: Path) -> Path:
    """Confere uma cópia existente ou baixa um único SKILL.md, sem instalar nada."""
    item = origens().get(id)
    if item is None:
        raise ValueError("Identificador fora do catálogo.")
    _validar(id, item)
    alvo = Path(destino) / id / "SKILL.md"
    _destino_seguro(alvo)
    if alvo.exists():
        if not alvo.is_file():
            raise ValueError("Já existe outro objeto no destino.")
        with alvo.open("rb") as stream:
            _conferir(stream.read(LIMITE + 1), item["sha256"])
        return alvo

    dados = _baixar(item["url"])
    _conferir(dados, item["sha256"])
    alvo.parent.mkdir(parents=True, exist_ok=True)
    _destino_seguro(alvo)
    with alvo.open("xb") as arquivo:
        arquivo.write(dados)
    return alvo


def main() -> None:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("id", help="Identificador exato da skill")
    cli.add_argument("--obter", action="store_true", help="Obter o manifesto no cache local")
    cli.add_argument("--destino", type=Path, default=RAIZ / ".local" / "fontes")
    args = cli.parse_args()
    try:
        if args.obter:
            print(obter(args.id, args.destino))
        else:
            item = origens().get(args.id)
            if item is None:
                raise ValueError("Identificador fora do catálogo.")
            print(json.dumps(item, ensure_ascii=False, indent=2))
    except (OSError, ValueError, urllib.error.URLError) as exc:
        cli.error(str(exc))


if __name__ == "__main__":
    main()
