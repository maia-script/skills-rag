"""Teste de contrato. A rede é simulada em todos os testes unitários."""
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from ferramentas import fontes

ID = "exemplo"
BASE = "https://raw.githubusercontent.com/org/projeto/"
URL = BASE + "b" * 40 + "/skills/exemplo/SKILL.md"
TEXTO = "---\nname: exemplo\ndescription: Ação de teste\n---\n# Exemplo\n".encode()
OK = {
    "url": URL, "repositorio": "org/projeto",
    "sha256": hashlib.sha256(TEXTO).hexdigest(),
    "nome_original": ID,
}


class Resposta(io.BytesIO):
    status = 200

    def geturl(self):
        return URL


class TestFontes(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="origem com acento ó ")
        self.addCleanup(tmp.cleanup)
        self.raiz = Path(tmp.name)
        self.pasta = self.raiz / "cache"
        self.alvo = self.pasta / ID / "SKILL.md"

    def test_requisitos_e_politica(self):
        req = json.loads((RAIZ / "catalogo/requisitos.json").read_text(encoding="utf8"))
        mapa = fontes.origens()
        self.assertEqual(mapa.keys(), req.keys())
        for chave, item in req.items():
            self.assertEqual(item["manual"], "M" if mapa[chave]["manual"] else "?")
            self.assertTrue(item["plataforma"].strip())
            for campo in ("dependencias", "efeitos"):
                self.assertIsInstance(item[campo], list)
                self.assertTrue(all(s.strip() for s in item[campo]))
        for nome in ("SearchPluginTool", "GetPluginDetailsTool", "LaraPlugins MCP"):
            self.assertIn(nome, req["laravel-plugin-discovery"]["dependencias"])
        self.assertIn("knowledge-graph.json", str(req["understand-diff"]["dependencias"]))
        self.assertIn("publicação", req["understand-publish"]["efeitos"])
        self.assertNotIn("publicação", req["understand-diff"]["efeitos"])

    @patch("ferramentas.fontes._baixar")
    def test_fonte_sem_comprovacao(self, baixar):
        for campo in ("sha256", "url"):
            with patch.object(fontes, "origens", return_value={ID: {**OK, campo: ""}}):
                with self.assertRaises(ValueError):
                    fontes.obter(ID, self.pasta)
        baixar.assert_not_called()

    @patch("ferramentas.fontes._baixar", return_value=bytes([255]))
    def test_rejeita_dados_binarios(self, _):
        item = {**OK, "sha256": hashlib.sha256(bytes([255])).hexdigest()}
        with patch.object(fontes, "origens", return_value={ID: item}):
            with self.assertRaises(ValueError):
                fontes.obter(ID, self.pasta)
        self.assertFalse(self.alvo.exists())

    def test_catalogo_publicado(self):
        mapa = fontes.origens()
        self.assertEqual(len(mapa), 589)
        publicos = {k: v for k, v in mapa.items() if v["url"]}
        self.assertEqual(len(publicos), 589)
        self.assertEqual(len({v["repositorio"] for v in publicos.values()}), 24)
        self.assertEqual(sum(v["manual"] for v in mapa.values()), 501)
        self.assertEqual(sum(v["sha256"] != v["sha256_local"] for v in publicos.values()), 67)
        plugin = mapa["verification-before-completion"]
        self.assertEqual(plugin["repositorio"], "obra/superpowers")
        self.assertEqual(plugin["sha256"], plugin["sha256_local"])
        self.assertEqual(mapa["emil-prototype"]["nome_original"], "prototype")
        self.assertEqual(mapa["laravel-plugin-discovery"]["sha256"],
                         "6cf2b48ae39f26df7f8d17cf6480635b5203f6942a756a290efa27cf339169d3")
        for chave, item in publicos.items():
            fontes._validar(chave, item)
            self.assertRegex(item["blob"], "^[0-9a-f]{40}$")
            self.assertRegex(item["sha256_local"], "^[0-9a-f]{64}$")

    @patch("ferramentas.fontes._baixar")
    def test_sem_rede_para_ids_invalidos(self, baixar):
        for chave in ("../x", "nova-skill", "$exemplo", "x/.."):
            with self.subTest(chave=chave), self.assertRaises(ValueError):
                fontes.obter(chave, self.pasta)
        baixar.assert_not_called()
        self.assertFalse(self.pasta.exists())

    @patch("ferramentas.fontes._baixar")
    def test_destino_malformado(self, baixar):
        for url in [
            URL.replace("https:", "http:"), URL.replace(".com/", ".com.evil/"),
            BASE + "main/SKILL.md", URL + "?key=x", URL + "#abc", URL + "/outro",
            URL.replace("/skills/", "/../"), URL.replace("/skills/", "/%2e%2e/"),
            URL.replace("/org/", "/outra/"), URL.replace("https://", "https://a@"),
            URL.replace("/SKILL.md", "/executar.py"),
        ]:
            with self.subTest(url=url), patch.object(fontes, "origens", return_value={
                ID: {**OK, "url": url}
            }), self.assertRaises(ValueError):
                fontes.obter(ID, self.pasta)
        baixar.assert_not_called()

    @patch("ferramentas.fontes.origens", return_value={ID: OK})
    @patch("ferramentas.fontes._baixar", return_value=TEXTO)
    def test_cache_ignora_download_repetido_e_preserva_diferenca(self, baixar, _):
        self.assertEqual(fontes.obter(ID, self.pasta), self.alvo)
        self.assertEqual(self.alvo.read_bytes(), TEXTO)
        self.assertEqual(fontes.obter(ID, self.pasta), self.alvo)
        baixar.assert_called_once_with(URL)
        self.alvo.write_bytes(b"meus dados")
        with self.assertRaises(ValueError):
            fontes.obter(ID, self.pasta)
        self.assertEqual(self.alvo.read_bytes(), b"meus dados")

    @patch("ferramentas.fontes.origens", return_value={ID: OK})
    @patch("ferramentas.fontes._baixar", return_value=b"conteudo alterado")
    def test_rejeita_divergencia(self, *_):
        with self.assertRaises(ValueError):
            fontes.obter(ID, self.pasta)
        self.assertFalse(self.alvo.exists())

    @patch("ferramentas.fontes.origens", return_value={ID: OK})
    @patch("ferramentas.fontes._baixar")
    def test_desvio_no_cache(self, baixar, _):
        with self.assertRaises(ValueError):
            fontes.obter(ID, self.pasta / "../externo")
        baixar.assert_not_called()

    @patch("ferramentas.fontes.urllib.request.build_opener")
    def test_https_e_limite(self, construir):
        abrir = construir.return_value.open
        abrir.return_value = Resposta(TEXTO)
        self.assertEqual(fontes._baixar(URL), TEXTO)
        abrir.return_value = Resposta(b"x" * (fontes.LIMITE + 1))
        with self.assertRaises(ValueError):
            fontes._baixar(URL)
        abrir.return_value = Resposta(TEXTO)
        abrir.return_value.geturl = lambda: URL + "#desvio"
        with self.assertRaises(ValueError):
            fontes._baixar(URL)
        with self.assertRaises(ValueError):
            fontes._SemRedirecao().redirect_request(None, None, 302, "", {}, URL)


if __name__ == "__main__":
    unittest.main()
