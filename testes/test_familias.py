"""Contrato público de fusões funcionais. Não requer as skills instaladas."""
import json
import re
import unittest
from pathlib import Path

CATALOGO = Path(__file__).resolve().parents[1] / "catalogo"


def sem_repeticoes(pares):
    obj = dict(pares)
    if len(obj) != len(pares):
        raise ValueError("Chave JSON repetida")
    return obj


class FamiliasTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.familias = json.loads(
            (CATALOGO / "familias.json").read_text(encoding="utf-8-sig"),
            object_pairs_hook=sem_repeticoes,
        )
        with (CATALOGO / "skills.jsonl").open(encoding="utf-8-sig") as registros:
            cls.catalogo = {item["id"]: item for item in map(json.loads, registros)}
        cls.indice = {
            nome: familia
            for familia, dados in cls.familias.items()
            for nome in dados["membros"]
        }

    def test_integridade(self):
        vistos = set()
        for slug, dados in self.familias.items():
            with self.subTest(slug=slug):
                self.assertRegex(slug, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertNotIn(slug, self.catalogo, "Família não pode ocultar um ID")
                nomes = dados["membros"]
                self.assertGreaterEqual(len(nomes), 2)
                self.assertEqual(len(set(nomes)), len(nomes))
                self.assertIn(dados["principal"], nomes)
                self.assertFalse(vistos.intersection(nomes))
                self.assertEqual(set(nomes), set(dados["escolha"]))
                self.assertTrue(set(nomes) <= self.catalogo.keys())
                vistos.update(nomes)
        self.assertGreaterEqual(len(self.familias), 10)

    def test_decisao_e_evidencia(self):
        for chave, dados in self.familias.items():
            with self.subTest(chave=chave):
                self.assertTrue(dados["titulo"].strip())
                self.assertGreaterEqual(len(dados["passos"]), 3)
                self.assertTrue(all(p.strip() for p in dados["passos"]))
                self.assertTrue(dados["validacao"].strip())
                decisoes = list(dados["escolha"].values())
                self.assertTrue(all(len(x.split()) >= 3 for x in decisoes))
                self.assertEqual(len(decisoes), len(set(decisoes)))
                self.assertIsNone(re.search(r"[a-zA-Z]:[\\/]|/Users/|/home/", str(dados)))

    def test_contexto_preserva_o_modo_de_cada_fonte(self):
        grupo = self.indice["council"]
        self.assertEqual(grupo, self.indice["ecc-council"])
        self.assertEqual(self.catalogo["council"]["manual"], "M")
        self.assertEqual(self.catalogo["ecc-council"]["manual"], "?")
        self.assertNotIn("manual", self.familias[grupo])
        self.assertNotEqual(
            self.catalogo["council"]["sha256"], self.catalogo["ecc-council"]["sha256"]
        )

    def test_variantes_agrupadas(self):
        for referencia, variante in [
            ("planning-with-files", "planning-with-files-zht"),
            ("agent-desktop", "agent-desktop-windows"),
            ("accessibility", "frontend-a11y"),
            ("test-driven-development", "laravel-tdd"),
            ("brag", "brag-slim"),
            ("ui-demo", "llamacpp-ui-demo"),
        ]:
            self.assertEqual(self.indice[referencia], self.indice[variante])

    def test_nomes_proximos_com_objetivos_diferentes(self):
        for a, b in [
            ("prototype", "emil-prototype"),
            ("laravel-plugin-discovery", "laravel-tdd"),
            ("code-review", "codebase-onboarding"),
            ("understand", "understand-diff"),
            ("benchmark", "benchmark-methodology"),
            ("video", "video-editing"),
            ("obsidian-cli", "obsidian-markdown"),
            ("agent-desktop", "agent-desktop-ffi"),
        ]:
            self.assertIn(a, self.catalogo)
            self.assertIn(b, self.catalogo)
            self.assertNotEqual(self.indice.get(a, a), self.indice.get(b, b))


if __name__ == "__main__":
    unittest.main()
