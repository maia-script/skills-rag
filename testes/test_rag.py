"""Aceitação offline da edição de 589 skills."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
from rag import Motor, catalogo, combinar


class TestRag(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.raiz = Path(cls.tmp.name) / "perfil de teste ç 中文"
        cls.m = Motor(local=cls.raiz, perfil=None)

    @classmethod
    def tearDownClass(cls):
        cls.m.db.close()
        cls.tmp.cleanup()

    def test_todos_os_nomes(self):
        self.assertEqual(len(self.m.itens), 589)
        self.assertEqual(sum(i["manual"] == "M" for i in self.m.itens.values()), 501)
        self.assertEqual(len({i["categoria"] for i in self.m.itens.values()}), 10)
        for k, item in self.m.itens.items():
            grupo = "codigo" if item["categoria"] != "codigo" else "agentes"
            self.assertEqual(self.m.buscar("$" + k), [k])
            self.assertEqual(self.m.buscar(k, grupo), [])

    def test_ranking(self):
        scores = combinar(["a", "b"], ["b", "c"])
        self.assertAlmostEqual(scores["b"], 1/62 + 1/61)
        self.assertEqual(scores["a"], scores["c"] * 62/61)

    def test_lacuna(self):
        for q in ["$nao-cadastrada", "nao-cadastrada", "zzzqqq", "?!", ""]:
            self.assertEqual(self.m.buscar(q), [])
        self.assertEqual(self.m.responder("quero um protótipo")["estado"], "esclarecer")
        self.assertEqual(self.m.responder("xyzxyzzy")["estado"], "lacuna")

    def test_proveniencia(self):
        r = self.m.responder("laravel-plugin-discovery")
        primeira = r["etapas"][0]
        self.assertIn("LaraPlugins MCP", str(primeira))
        self.assertEqual(primeira["manual"], "M")
        self.assertEqual(primeira["estado_ferramenta"], "nao_verificada")
        self.assertEqual(primeira["estado_fonte"], "somente_catalogo")
        self.assertTrue(primeira["url"].startswith("https://raw.githubusercontent.com/"))
        self.assertIn("catalogo/skills.jsonl", primeira["citacao"])

    def test_composto(self):
        r = self.m.responder("mapeie o projeto e explique o impacto do PR")
        self.assertEqual([p["id"] for p in r["etapas"]], ["understand", "understand-diff"])

    def test_entradas_invalidas(self):
        p = self.raiz / "teste.jsonl"
        row = next(iter(self.m.itens.values())).copy()
        for rows in [[row, row], [dict(row, manifesto="../a")],
                     [dict(row, manifesto="/etc/passwd")], [dict(row, manual="sim")]]:
            p.write_text("\n".join(map(json.dumps, rows)), "utf-8")
            with self.assertRaises(ValueError):
                catalogo(p)

    def test_familias(self):
        for k in ["council", "ecc-council"]:
            self.assertEqual(self.m.responder(k)["etapas"][0]["id"], k)
        r = self.m.buscar("conselho de agentes para decidir")
        self.assertLessEqual(len({"council", "ecc-council"}.intersection(r)), 1)

    def test_cache_invalido(self):
        arq = self.raiz / "fontes/laravel-tdd/SKILL.md"
        arq.parent.mkdir(parents=True, exist_ok=True)
        arq.write_bytes(b"corrompido")
        try:
            self.m.indexar(["laravel-tdd"])
            self.assertEqual(self.m.responder("laravel-tdd")["etapas"][0]["estado_fonte"], "bloqueado")
        finally:
            arq.unlink()
            self.m.indexar(["laravel-tdd"])


if __name__ == "__main__":
    unittest.main()
