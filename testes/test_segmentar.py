"""Testes de leitura em arquivos isolados, sem rede e sem pacotes externos."""
import hashlib
import tempfile
import unittest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ferramentas.segmentar import trechos, validar


def digest(data):
    return hashlib.sha256(data).hexdigest()


class TestLeitura(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory(prefix="teste módulo ")
        self.addCleanup(pasta.cleanup)
        self.raiz = Path(pasta.name).resolve() / "home"
        self.pasta = self.raiz / "skills" / "exemplo"
        self.pasta.mkdir(parents=True)
        self.caminho = self.pasta / "SKILL.md"
        self.base = "---\nname: exemplo\ndescription: Uma habilidade.\n---\n# Título\nTeste.\n"
        self.caminho.write_bytes(self.base.encode())

    def ler(self, manual="?", politica=True, nomes=None):
        return validar(self.caminho, self.raiz, digest(self.caminho.read_bytes()),
                       nomes or {"exemplo"}, manual, politica)

    def test_bom_multilingue_e_recursos(self):
        raw = self.base.replace("Uma habilidade.", ">-\n  Ler arquivos\n  em 中文 e português.").replace("\n", "\r\n")
        self.caminho.write_bytes(raw.encode("utf-8-sig"))
        for nome in ["references/um.md", "assets/b.png", "scripts/nao_rodar.py"]:
            caminho = self.pasta / nome
            caminho.parent.mkdir()
            caminho.write_bytes(b"raise RuntimeError('nao executar')")
        texto, descricao, recursos = self.ler()
        self.assertFalse(texto.startswith("\ufeff"))
        self.assertEqual(descricao, "Ler arquivos em 中文 e português.")
        self.assertEqual(recursos, ["assets/b.png", "references/um.md", "scripts/nao_rodar.py"])

    def test_invalido(self):
        for alteracao in ["", "!!python/object:algo", "[item]", "null", "&alias valor",
                          "*alias", "texto\ndescription: duplicado", "texto\nname: intruso"]:
            with self.subTest(alteracao=alteracao):
                self.caminho.write_bytes(self.base.replace("Uma habilidade.", alteracao).encode())
                with self.assertRaises(ValueError):
                    self.ler()
        self.caminho.write_bytes(b"\xff")
        with self.assertRaises(ValueError):
            self.ler()

    def test_hash_antes_de_interpretar(self):
        self.caminho.write_bytes(b"\xff")
        with self.assertRaisesRegex(ValueError, "SHA"):
            validar(self.caminho, self.raiz, "0" * 64, {"exemplo"}, "?")

    def test_nome_e_alias(self):
        with self.assertRaises(ValueError):
            self.ler(nomes={"diferente"})
        self.assertEqual(self.ler(nomes={"exemplo", "alias"})[1], "Uma habilidade.")

    def test_politica_e_origem(self):
        with self.assertRaises(ValueError):
            self.ler("M")
        self.assertEqual(self.ler("M", politica=False)[1], "Uma habilidade.")
        aux = self.pasta / "agents" / "openai.yaml"
        aux.parent.mkdir()
        aux.write_text("policy:\n  allow_implicit_invocation: false\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.ler("?")
        self.assertIn("agents/openai.yaml", self.ler("M")[2])
        aux.write_text("policy:\n  allow_implicit_invocation: true\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.ler("M")
        aux.write_text("policy:\n  allow_implicit_invocation: maybe\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.ler("?")

    def test_desvio(self):
        externo = self.raiz.parent / "SKILL.md"
        externo.write_bytes(self.caminho.read_bytes())
        for caminho in (externo, self.pasta / ".." / "exemplo" / "SKILL.md"):
            with self.assertRaises(ValueError):
                validar(caminho, self.raiz, digest(self.caminho.read_bytes()), {"exemplo"}, "?")

    def test_link_externo(self):
        fora = self.raiz.parent / "fora"
        fora.mkdir()
        try:
            (self.pasta / "scripts").symlink_to(fora, target_is_directory=True)
        except OSError:
            self.skipTest("A conta não permite criar links.")
        with self.assertRaises(ValueError):
            self.ler()


class TestSegmentos(unittest.TestCase):
    def test_hierarquia_e_linhas(self):
        texto = "---\nname: a\ndescription: teste\n---\n# Guia\n## Etapa\nPrimeiro\n### Mais\nSegundo\n## Último\nFim"
        blocos = trechos(texto)
        self.assertEqual([b["secao"] for b in blocos], ["Guia > Etapa", "Guia > Etapa > Mais", "Guia > Último"])
        self.assertEqual(blocos[0]["inicio"], 6)
        self.assertEqual(blocos[-1]["fim"], 11)
        for b in blocos:
            self.assertEqual(b["texto"], "\n".join(texto.splitlines()[b["inicio"] - 1:b["fim"]]))

    def test_blocos_atomicos(self):
        codigo = "~~~~python\n# não é título\n" + "x = 1\n" * 500 + "~~~~"
        tabela = "A | B\n---|---\n" + "a | valor\n" * 350
        texto = "# Pai\n" + codigo + "\n\n" + tabela + "\n## Fecho\nÚltima parte"
        partes = trechos(texto)
        self.assertEqual(sum(codigo in b["texto"] for b in partes), 1)
        self.assertEqual(sum(tabela.rstrip() in b["texto"] for b in partes), 1)
        self.assertEqual(set(b["secao"] for b in partes), {"Pai", "Pai > Fecho"})

    def test_trecho_longo(self):
        texto = "\n".join(f"Linha {i} " + "abc " * 8 for i in range(250))
        partes = trechos(texto)
        self.assertGreater(len(partes), 2)
        self.assertEqual(partes[0]["inicio"], 1)
        self.assertEqual(partes[-1]["fim"], 250)
        for a, b in zip(partes, partes[1:]):
            self.assertLess(a["inicio"], b["inicio"])
            self.assertLessEqual(b["inicio"], a["fim"] + 1)
            self.assertLessEqual(a["fim"] + 1 - b["inicio"], 6)
            self.assertLessEqual(len(a["texto"].encode()), 2400)
        self.assertEqual(trechos(""), [])
