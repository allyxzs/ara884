"""CLI do ARA 884 Py Hologramas."""
import argparse
import json
import os
import sys

from . import __version__, core
from .server import servir


def _imprimir_projeto(titulo, p):
    pir, fig = p["piramide_cm"], p["figura"]
    f = pir["face_trapezio"]
    print(titulo)
    print(f"  tela {p['tela_cm']['largura']}×{p['tela_cm']['altura']} cm → "
          f"pirâmide de base {pir['base']} cm, topo {pir['topo']} cm, "
          f"altura {pir['altura']} cm, faces a {pir['angulo_face_graus']}°")
    print(f"  corte: 4 trapézios (base maior {f['base_maior']} cm, base menor "
          f"{f['base_menor']} cm, chapa {f['altura_chapa']} cm, lado "
          f"{f['lado_inclinado']} cm)")
    print(f"  acrílico: {pir['area_acrilico_cm2']} cm² de "
          f"{pir['espessura_recomendada_mm']} mm")
    print(f"  presença: {fig['conteudo']} {fig['cor']} de "
          f"{fig['tamanho_virtual_cm']} cm flutuando no centro")
    for v in p["vistas"]:
        print(f"  vista {v['lado']}: centro {v['centro_px']} px, "
              f"tamanho {v['tamanho_px']} px, giro {v['rotacao_graus']}°")
    for aviso in p["avisos"]:
        print(f"  aviso: {aviso}")


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="ara884",
        description="ARA 884 Py Hologramas — pirâmide holográfica de "
                    "Pepper's ghost: medidas de corte e as 4 vistas em SVG, "
                    "100% local.")
    p.add_argument("--version", action="version",
                   version=f"ARA 884 Py Hologramas {__version__}")
    sub = p.add_subparsers(dest="comando")
    sub.add_parser("demo", help="demonstração determinística offline")
    g = sub.add_parser("grafico", help="gera o SVG planta + corte lateral")
    g.add_argument("arquivo", nargs="?", default="assets/grafico.svg")
    s = sub.add_parser("serve", help="tablet com pirâmide em 127.0.0.1:8840")
    s.add_argument("--porta", type=int, default=8840)
    pr = sub.add_parser("projetar", help="projeta a pirâmide de um pedido JSON")
    pr.add_argument("pedido", help="arquivo JSON (veja exemplo/piramide.json)")
    pr.add_argument("--svg", help="escreve o SVG das 4 vistas neste arquivo")
    pr.add_argument("--json", action="store_true", help="saída em JSON")
    args = p.parse_args(argv)
    try:
        if args.comando in (None, "demo"):
            d = core.demo()
            print(f"ARA 884 · Py Hologramas — demo ({d['data_referencia']})")
            _imprimir_projeto("Peixe dourado sobre o tablet:", d)
            print(d["resumo"])
        elif args.comando == "grafico":
            pasta = os.path.dirname(os.path.abspath(args.arquivo))
            os.makedirs(pasta, exist_ok=True)
            with open(args.arquivo, "w", encoding="utf-8") as f:
                f.write(core.grafico_svg())
            print(f"gráfico escrito em {args.arquivo}")
        elif args.comando == "serve":
            servir(args.porta)
        elif args.comando == "projetar":
            with open(args.pedido, encoding="utf-8") as f:
                projeto = core.projetar(json.load(f))
            if args.svg:
                with open(args.svg, "w", encoding="utf-8") as f:
                    f.write(core.svg_quatro_vistas(projeto))
                print(f"SVG das 4 vistas escrito em {args.svg}")
            if args.json:
                print(json.dumps(projeto, ensure_ascii=False, indent=2))
            else:
                _imprimir_projeto(f"Projeto de {args.pedido}:", projeto)
    except (core.ErroHolograma, OSError, ValueError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0
