import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from carreira_tech.__main__ import criar_servidor
from carreira_tech.nucleo import CHECKLIST_PORTFOLIO, TRILHAS, demo, grafico_svg, montar_plano


class TestPlano(unittest.TestCase):
    def test_cinco_trilhas_completas(self):
        self.assertEqual(len(TRILHAS), 5)
        for t in TRILHAS.values():
            self.assertGreaterEqual(len(t["fundamentos"]), 5)
            self.assertGreaterEqual(len(t["projetos"]), 4)
            self.assertTrue(t["vagas"])

    def test_plano_demo(self):
        p = demo()["plano_exemplo"]
        self.assertEqual(p["total_horas_12_semanas"], 120)
        self.assertEqual(len(p["fases"]), 4)
        self.assertEqual(sum(f["horas"] for f in p["fases"]), 120)

    def test_prontidao_extremos(self):
        cheio = montar_plano("dados", 8, marcados=[True] * len(CHECKLIST_PORTFOLIO))
        self.assertEqual(cheio["prontidao"]["nota"], 100)
        vazio = montar_plano("dados", 8, marcados=[False] * len(CHECKLIST_PORTFOLIO))
        self.assertEqual(vazio["prontidao"]["nota"], 0)
        self.assertEqual(len(vazio["prontidao"]["faltando"]), len(CHECKLIST_PORTFOLIO))

    def test_erros(self):
        with self.assertRaises(ValueError):
            montar_plano("astronauta", 10)
        with self.assertRaises(ValueError):
            montar_plano("dados", 0)

    def test_alerta_poucas_horas(self):
        p = montar_plano("qualidade", 2)
        self.assertTrue(any("24" in a for a in p["alertas"]))

    def test_demo_e_grafico_deterministicos(self):
        self.assertEqual(demo(), demo())
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("12 semanas", grafico_svg())


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = criar_servidor(0)
        cls.porta = cls.srv.server_address[1]
        cls.thread = threading.Thread(target=cls.srv.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def get(self, caminho):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{caminho}") as r:
            return r.status, r.read().decode("utf-8")

    def test_health_demo_pagina(self):
        _, corpo = self.get("/api/health")
        h = json.loads(corpo)
        self.assertEqual(h["agente"], "ara198")
        self.assertTrue(h["ok"])
        _, corpo = self.get("/api/demo")
        self.assertEqual(len(json.loads(corpo)["trilhas"]), 5)
        _, pagina = self.get("/")
        self.assertIn("Carreira em", pagina)

    def test_post_plano(self):
        dados = json.dumps({"trilha": "dados", "horas_semana": 6, "marcados": [True] * 10}).encode()
        req = urllib.request.Request(f"http://127.0.0.1:{self.porta}/api/plano",
                                     data=dados, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            p = json.loads(r.read())
        self.assertEqual(p["prontidao"]["nota"], 100)
        self.assertEqual(p["total_horas_12_semanas"], 72)


if __name__ == "__main__":
    unittest.main()
