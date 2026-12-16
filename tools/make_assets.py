#!/usr/bin/env python3
"""Gera assets/logo.svg, print.png e demo.gif com PIL (só p/ apresentação)."""
import math
import os

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ASSETS = os.path.join(RAIZ, "assets")

LOGO = """<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
  <rect width="240" height="240" rx="36" fill="#10181d"/>
  <rect x="28" y="168" width="184" height="34" rx="10" fill="#39434a"/>
  <rect x="40" y="176" width="160" height="18" fill="#000000"/>
  <polygon points="86,52 154,52 196,176 44,176" fill="#bfe9f2" fill-opacity="0.16"
           stroke="#9fd8e8" stroke-width="4" stroke-linejoin="round"/>
  <line x1="120" y1="52" x2="120" y2="176" stroke="#9fd8e8" stroke-width="2" opacity="0.6"/>
  <path d="M84 118 Q104 96 132 106 L152 92 L147 118 L152 144 L132 130 Q104 140 84 118 Z"
        fill="#f2b33d"/>
  <circle cx="99" cy="112" r="4.5" fill="#10222b"/>
</svg>
"""


def fonte(tamanho, negrito=False):
    nomes = ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if negrito
             else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for nome in nomes:
        if os.path.exists(nome):
            return ImageFont.truetype(nome, tamanho)
    return ImageFont.load_default()


def peixe(d, cx, cy, escala, cor=(242, 179, 61), giro=0):
    """Peixe dourado centrado em (cx, cy), girado em graus."""
    pontos = [(-42, 0), (-14, -24), (20, -15), (44, -34), (37, 0),
              (44, 34), (20, 15), (-14, 24)]
    a = math.radians(giro)
    pts = [(cx + escala * (x * math.cos(a) - y * math.sin(a)),
            cy + escala * (x * math.sin(a) + y * math.cos(a)))
           for x, y in pontos]
    d.polygon(pts, fill=cor)
    ex = cx + escala * (-24 * math.cos(a) + 6 * math.sin(a))
    ey = cy + escala * (-24 * math.sin(a) - 6 * math.cos(a))
    r = max(2, escala * 5)
    d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(16, 34, 43))


def cena(largura=1180, altura=760, flutua=0.0):
    img = Image.new("RGB", (largura, altura), (36, 26, 18))
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, largura, 118):  # tábuas da mesa
        d.line([(x, 0), (x, altura)], fill=(28, 20, 13), width=3)
    d.text((42, 30), "ARA 884 · Py Hologramas", font=fonte(40, True),
           fill=(243, 233, 215))
    d.text((44, 82), "presenças projetadas — quatro reflexos, uma figura no ar",
           font=fonte(21), fill=(201, 180, 143))
    # tablet deitado
    d.rounded_rectangle([60, 140, 760, 690], 34, fill=(16, 24, 29),
                        outline=(57, 67, 74), width=5)
    d.rectangle([92, 172, 728, 640], fill=(0, 0, 0))
    # as 4 vistas na tela
    peixe(d, 410, 245, 1.15, giro=180)
    peixe(d, 410, 575, 1.15)
    peixe(d, 185, 410, 1.15, giro=90)
    peixe(d, 640, 410, 1.15, giro=270)
    # pirâmide de acrílico
    topo_y, base_y = 240, 585
    d.polygon([(340, topo_y), (410, topo_y), (410, base_y), (235, base_y)],
              fill=(160, 220, 240, 52))
    d.polygon([(410, topo_y), (480, topo_y), (590, base_y), (410, base_y)],
              fill=(160, 220, 240, 34))
    d.polygon([(340, topo_y), (480, topo_y), (590, base_y), (235, base_y)],
              outline=(191, 233, 242, 220), width=4)
    d.line([(410, topo_y), (410, base_y)], fill=(191, 233, 242, 130), width=2)
    # sombra de luz + figura flutuando
    cy = 430 + flutua
    d.ellipse([320, 545, 505, 580], fill=(242, 179, 61, 60))
    peixe(d, 412, cy, 1.9)
    d.text((410, 712), "a pirâmide de acrílico sobre o tablet",
           font=fonte(20), fill=(166, 143, 104), anchor="ma")
    # ficha de corte
    d.rectangle([800, 150, 1130, 680], fill=(246, 238, 218))
    for y in range(196, 670, 34):
        d.line([(812, y), (1118, y)], fill=(231, 217, 189), width=2)
    d.text((826, 166), "Ficha de corte", font=fonte(30, True), fill=(51, 39, 26))
    linhas = ["tela 24 × 17 cm", "base 15,0 cm · topo 2,7 cm",
              "altura 6,15 cm · faces 45°", "4 trapézios de acrílico",
              "chapa 8,7 cm · 2 mm", "", "quem flutua: peixe dourado",
              "figura de 7,6 cm no ar", "", "fundo preto puro:",
              "o preto vira transparência"]
    for i, linha in enumerate(linhas):
        d.text((826, 222 + i * 34), linha, font=fonte(21), fill=(51, 39, 26))
    d.rounded_rectangle([826, 606, 1104, 656], 6, fill=(179, 84, 58))
    d.text((965, 631), "Projetar a presença", font=fonte(22, True),
           fill=(255, 246, 232), anchor="mm")
    return img


def main():
    os.makedirs(ASSETS, exist_ok=True)
    with open(os.path.join(ASSETS, "logo.svg"), "w", encoding="utf-8") as f:
        f.write(LOGO)
    cena().save(os.path.join(ASSETS, "print.png"))
    quadros = [cena(flutua=16 * math.sin(2 * math.pi * i / 12))
               .resize((590, 380)) for i in range(12)]
    quadros[0].save(os.path.join(ASSETS, "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=140, loop=0)
    print("assets gerados: logo.svg, print.png, demo.gif")


if __name__ == "__main__":
    main()
