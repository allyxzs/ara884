import json
import math
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from hologramas import core
from hologramas.server import criar_servidor


class TestGeometria(unittest.TestCase):
    def test_demo_medidas(self):
        d = core.demo()
        pir = d["piramide_cm"]
        self.assertEqual(pir["base"], 15.0)          # min(24,17) - 2×1
        self.assertEqual(pir["topo"], 2.7)           # 15 × 0,18
        self.assertEqual(pir["altura"], 6.15)        # (15-2,7)/2
        self.assertEqual(pir["angulo_face_graus"], 45.0)
        self.assertEqual(pir["cortes"], 4)
        self.assertEqual(d["figura"]["conteudo"], "peixe")

    def test_face_trapezio_pitagoras(self):
        p = core.projetar({"largura_tela_cm": 30, "altura_tela_cm": 30,
                           "margem_cm": 0})
        f = p["piramide_cm"]["face_trapezio"]
        esperado = math.hypot((30 - 5.4) / 2, p["piramide_cm"]["altura"])
        self.assertAlmostEqual(f["altura_chapa"], round(esperado, 2), places=2)
        area = 4 * (30 + 5.4) / 2 * esperado
        self.assertAlmostEqual(p["piramide_cm"]["area_acrilico_cm2"],
                               round(area, 1), places=1)

    def test_base_usa_menor_lado(self):
        p = core.projetar({"largura_tela_cm": 50, "altura_tela_cm": 20,
                           "margem_cm": 2})
        self.assertEqual(p["piramide_cm"]["base"], 16.0)

    def test_erros(self):
        for pedido in ({"conteudo": "dragao"}, {"cor": "roxo"},
                       {"largura_tela_cm": 1}, {"tamanho_relativo": 2},
                       {"largura_tela_cm": 6, "altura_tela_cm": 6,
                        "margem_cm": 2}, "não é dict"):
            with self.assertRaises(core.ErroHolograma):
                core.projetar(pedido)

    def test_avisos(self):
        p = core.projetar({"brilho_pct": 40, "tamanho_relativo": 0.95})
        texto = " ".join(p["avisos"])
        self.assertIn("brilho", texto)
        self.assertIn("vaza", texto)


class TestVistasESvg(unittest.TestCase):
    def test_layout_quatro_vistas(self):
        vistas = core.layout_vistas(15.0)
        self.assertEqual([v["lado"] for v in vistas],
                         ["norte", "leste", "sul", "oeste"])
        self.assertEqual([v["rotacao_graus"] for v in vistas],
                         [180, 270, 0, 90])
        # simetria em torno do centro do quadrado (400,400)
        self.assertEqual(vistas[0]["centro_px"][0], 400.0)
        self.assertEqual(vistas[2]["centro_px"][0], 400.0)
        self.assertAlmostEqual(vistas[0]["centro_px"][1]
                               + vistas[2]["centro_px"][1], 800.0)

    def test_svg_quatro_vistas(self):
        svg = core.svg_quatro_vistas(core.demo())
        self.assertIn('fill="#000000"', svg)         # fundo preto puro
        self.assertEqual(svg.count("<g transform="), 4)
        for giro in ("rotate(180)", "rotate(270)", "rotate(0)", "rotate(90)"):
            self.assertIn(giro, svg)
        self.assertIn("#f2b33d", svg)                # peixe dourado

    def test_todos_conteudos(self):
        for conteudo in core.CONTEUDOS:
            svg = core.svg_quatro_vistas(core.projetar({"conteudo": conteudo}))
            self.assertEqual(svg.count("<g transform="), 4, conteudo)

    def test_demo_e_grafico_deterministicos(self):
        self.assertEqual(core.demo(), core.demo())
        self.assertEqual(core.grafico_svg(), core.grafico_svg())
        self.assertIn("base 15.0 cm", core.grafico_svg())


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)
        cls.porta = cls.servidor.server_address[1]
        cls.fio = threading.Thread(target=cls.servidor.serve_forever,
                                   daemon=True)
        cls.fio.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, caminho):
        with urllib.request.urlopen(
                f"http://127.0.0.1:{self.porta}{caminho}", timeout=5) as r:
            return r.status, r.read().decode("utf-8")

    def test_health(self):
        status, corpo = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(corpo),
                         {"ok": True, "agente": "ara884", "porta": 8840})

    def test_demo_e_pagina(self):
        _, corpo = self._get("/api/demo")
        self.assertEqual(json.loads(corpo)["piramide_cm"]["base"], 15.0)
        _, pagina = self._get("/")
        self.assertIn("pirâmide de acrílico", pagina)
        self.assertIn("ARA 884", pagina)

    def test_post_projetar(self):
        pedido = json.dumps({"largura_tela_cm": 30, "altura_tela_cm": 20,
                             "conteudo": "foguete", "cor": "ciano"}).encode()
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/projetar", data=pedido,
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=5) as r:
            d = json.loads(r.read().decode("utf-8"))
        self.assertEqual(d["piramide_cm"]["base"], 18.0)
        self.assertIn("<svg", d["svg_quatro_vistas"])


if __name__ == "__main__":
    unittest.main()
