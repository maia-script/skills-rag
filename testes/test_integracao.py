"""Instalação limpa, reindexação e segurança das fontes. Nenhuma chamada real."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
from paginas import gerar
from rag import Motor

ID = "laravel-tdd"
FONTE = """---
name: laravel-tdd
description: Testes e exemplos
---
# Conferência de ações
Uma palavra agulhaunica e um exemplo de texto 中文.
"""


class Integracao(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.raiz = Path(self.tmp.name).resolve()
        self.m = Motor(local=self.raiz / "dados", perfil=self.raiz / "pessoa")
        self.addCleanup(self.m.db.close)
        self.arq = self.m.local / "fontes" / ID / "SKILL.md"
        self.arq.parent.mkdir(parents=True)
        self.gravar(FONTE)

    def gravar(self, texto):
        dados = texto.encode("utf8")
        self.arq.write_bytes(dados)
        self.m.fontes[ID]["sha256"] = hashlib.sha256(dados).hexdigest()

    def test_linhas_e_cache(self):
        self.assertEqual(self.m.indexar([ID]), {"atualizado": [ID]})
        self.assertEqual(self.m.indexar([ID]), {"conferido": [ID]})
        self.assertEqual(self.m.buscar("agulhaunica"), [ID])
        s = self.m.responder(ID)["etapas"][0]["trechos"][0]
        self.assertEqual(s["texto"], "\n".join(FONTE.splitlines()[s["inicio"]-1:s["fim"]]))
        self.gravar(FONTE.replace("agulhaunica", "mudancanova"))
        self.m.indexar([ID])
        self.assertEqual(self.m.buscar("agulhaunica"), [])
        self.assertEqual(self.m.buscar("mudancanova"), [ID])
        self.arq.unlink()
        self.assertEqual(self.m.buscar("mudancanova"), [])
        self.assertFalse(self.m.secoes(ID))

    def test_corrupcao(self):
        self.m.indexar([ID])
        self.arq.write_bytes(b"textos trocados")
        self.assertEqual(self.m.responder(ID)["estado"], "bloqueado")
        self.assertFalse(self.m.secoes(ID))
        self.assertFalse(self.m.buscar("agulhaunica"))

    def test_evidencia_e_invocacao(self):
        with patch("fontes._baixar", side_effect=AssertionError("rede")):
            r = self.m.responder(ID)
        self.assertFalse(r["executado"])
        self.assertEqual(r["etapas"][0]["estado_ferramenta"], "nao_verificada")
        self.assertEqual(r["etapas"][0]["manual"], "M")
        self.assertEqual(self.m.responder("$prototype")["etapas"][0]["id"], "prototype")

    def test_parcial(self):
        r = self.m.responder("understand; $inexistente")
        self.assertEqual(r["estado"], "parcial")
        self.assertEqual(r["lacunas"], ["$inexistente"])

    def test_paginas(self):
        paginas = gerar()
        self.assertEqual(len(paginas), 10)
        for arq, conteudo in paginas.items():
            self.assertEqual(arq.read_bytes(), conteudo)

    def test_metadados(self):
        self.assertEqual(self.m.sin["intencoes"].keys(), self.m.itens.keys())
        for k, r in self.m.roteiros.items():
            self.assertIn(k, self.m.itens)
            self.assertNotIn(k, self.m.grupo)
            self.assertGreaterEqual(len(r["passos"]), 2)
            self.assertTrue(r["validacao"])

    def test_cli_de_outra_pasta(self):
        raw = subprocess.check_output([sys.executable, "-I", str(ROOT/"ferramentas/buscar.py"),
                                       str(ROOT/"catalogo/skills.jsonl"), "--json", "--sem-perfil",
                                       "quero um protótipo"], cwd=self.raiz)
        self.assertEqual(json.loads(raw)["estado"], "esclarecer")
