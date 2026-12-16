"""Servidor local do ARA 884 — só 127.0.0.1, só biblioteca padrão."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import core
from .web import PAGINA

PORTA = 8840


def _resposta(handler, codigo, corpo, tipo="application/json; charset=utf-8"):
    dados = corpo if isinstance(corpo, bytes) else corpo.encode("utf-8")
    handler.send_response(codigo)
    handler.send_header("Content-Type", tipo)
    handler.send_header("Content-Length", str(len(dados)))
    handler.end_headers()
    handler.wfile.write(dados)


class Manipulador(BaseHTTPRequestHandler):
    def log_message(self, *args):  # silêncio: nada de log da visita
        pass

    def do_GET(self):
        if self.path == "/api/health":
            _resposta(self, 200, json.dumps(
                {"ok": True, "agente": "ara884", "porta": PORTA}))
        elif self.path == "/api/demo":
            _resposta(self, 200, json.dumps(core.demo(), ensure_ascii=False))
        elif self.path in ("/", "/index.html"):
            _resposta(self, 200, PAGINA, "text/html; charset=utf-8")
        else:
            _resposta(self, 404, json.dumps({"erro": "não encontrado"},
                                            ensure_ascii=False))

    def do_POST(self):
        if self.path != "/api/projetar":
            _resposta(self, 404, json.dumps({"erro": "não encontrado"},
                                            ensure_ascii=False))
            return
        try:
            tamanho = int(self.headers.get("Content-Length") or 0)
            pedido = json.loads(self.rfile.read(tamanho) or b"{}")
            projeto = core.projetar(pedido)
            projeto["svg_quatro_vistas"] = core.svg_quatro_vistas(projeto)
            _resposta(self, 200, json.dumps(projeto, ensure_ascii=False))
        except (core.ErroHolograma, ValueError) as e:
            _resposta(self, 400, json.dumps({"erro": str(e)},
                                            ensure_ascii=False))


def criar_servidor(porta=PORTA):
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


def servir(porta=PORTA):
    servidor = criar_servidor(porta)
    print(f"ARA 884 Py Hologramas em http://127.0.0.1:{porta} (Ctrl+C para sair)")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
