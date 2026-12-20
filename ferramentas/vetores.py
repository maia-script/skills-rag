"""E5 multilíngue opcional, inferência local. Apenas --baixar acessa a rede."""
import argparse
import hashlib
import urllib.request
from pathlib import Path

REVISAO = "761b726dd34fb83930e26aab4e9ac3899aa1fa78"
ARQUIVOS = {
    "onnx/model_quantized.onnx": (118308185, "f80102d3f2a1229f387d3c81909990d8945513e347b0eab049f7de3c6f98c193"),
    "tokenizer.json": (17082730, "0b44a9d7b51c3c62626640cda0e2c2f70fdacdc25bbbd68038369d14ebdf4c39"),
}


def conferir(pasta, baixar=False):
    pasta.mkdir(exist_ok=True, parents=True)
    for nome, (tamanho, sha) in ARQUIVOS.items():
        arquivo = pasta / Path(nome).name
        if arquivo.is_symlink():
            raise ValueError("Modelo em link simbólico.")
        if not arquivo.exists() and baixar:
            url = f"https://huggingface.co/Xenova/multilingual-e5-small/resolve/{REVISAO}/{nome}"
            with urllib.request.urlopen(url, timeout=120) as resposta:
                dados = resposta.read(tamanho + 1)
            if len(dados) != tamanho or hashlib.sha256(dados).hexdigest() != sha:
                raise ValueError(f"Download inválido de {nome}.")
            with arquivo.open("xb") as saida:
                saida.write(dados)
        if not arquivo.exists():
            raise ValueError("Use python -I ferramentas/vetores.py --baixar antes de usar --e5.")
        h = hashlib.sha256()
        with arquivo.open("rb") as arq:
            for parte in iter(lambda: arq.read(1024*1024), b""):
                h.update(parte)
        if h.hexdigest() != sha:
            raise ValueError(f"Modelo divergente em {nome}.")


class E5:
    def __init__(self, pasta, db, descricoes):
        import numpy as np
        import onnxruntime as ort
        from tokenizers import Tokenizer

        conferir(pasta)
        self.np = np
        op = ort.SessionOptions()
        op.intra_op_num_threads = 4
        self.modelo = ort.InferenceSession(str(pasta / "model_quantized.onnx"), op,
                                           providers=["CPUExecutionProvider"])
        self.tk = Tokenizer.from_file(str(pasta / "tokenizer.json"))
        self.tk.enable_truncation(max_length=128)
        self.tk.enable_padding(pad_id=1, pad_token="<pad>")
        self.ids = list(descricoes)
        db.execute("CREATE TABLE IF NOT EXISTS vetores(id PRIMARY KEY, chave, vetor BLOB)")
        cache = {k: (ch, v) for k, ch, v in db.execute("SELECT * FROM vetores")}
        chaves = {k: hashlib.sha256(("mean-v1:" + REVISAO + texto).encode()).hexdigest()
                  for k, texto in descricoes.items()}
        gerar = [k for k in self.ids if k not in cache or cache[k][0] != chaves[k]]
        with db:
            db.executemany("DELETE FROM vetores WHERE id=?", [(k,) for k in cache.keys()-descricoes.keys()])
            for i in range(0, len(gerar), 16):
                lote = gerar[i:i+16]
                vetores = self.codificar(["passage: " + descricoes[k] for k in lote])
                for k, v in zip(lote, vetores):
                    cache[k] = chaves[k], v.astype("<f4").tobytes()
                    db.execute("INSERT OR REPLACE INTO vetores VALUES(?,?,?)", (k, *cache[k]))
        self.matriz = np.stack([np.frombuffer(cache[k][1], dtype="<f4") for k in self.ids])

    def codificar(self, textos):
        np = self.np
        tokens = self.tk.encode_batch(textos)
        ids = np.array([t.ids for t in tokens], dtype=np.int64)
        mask = np.array([t.attention_mask for t in tokens], dtype=np.int64)
        entradas = dict(input_ids=ids, attention_mask=mask, token_type_ids=np.zeros_like(ids))
        y = self.modelo.run(None, entradas)[0]
        peso = mask[:, :, None].astype(np.float32)
        media = (y * peso).sum(1) / peso.sum(1)
        return media / np.maximum(np.linalg.norm(media, axis=1, keepdims=True), 1e-10)

    def ranking(self, texto, grupo):
        sim = self.matriz @ self.codificar(["query: " + texto])[0]
        return [self.ids[i] for i in self.np.argsort(-sim) if self.ids[i] in grupo][:50]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--baixar", action="store_true")
    conferir(Path(__file__).resolve().parents[1] / ".local/e5", ap.parse_args().baixar)
    print("E5 · arquivos conferidos ·", REVISAO)
