"""Núcleo do ARA 884 Py Hologramas.

Geometria da pirâmide holográfica de Pepper's ghost: quatro faces de
acrílico a 45° sobre a tela refletem quatro vistas do mesmo conteúdo e,
no centro, aparece uma presença flutuando. Tudo local, só biblioteca
padrão, determinístico.
"""
import html
import math

DATA_REFERENCIA = "2026-12-16"
CONTEUDOS = ("peixe", "foguete", "coracao", "estrela", "planeta")
CORES = {"dourado": "#f2b33d", "ciano": "#37c8d9", "coral": "#ff7a5c",
         "verde": "#5fd68a", "rosa": "#f27bb5", "branco": "#f4f6f8"}


class ErroHolograma(ValueError):
    pass


def _num(valor, campo, minimo, maximo):
    try:
        v = float(valor)
    except (TypeError, ValueError):
        raise ErroHolograma(f"{campo} precisa ser um número") from None
    if not minimo <= v <= maximo:
        raise ErroHolograma(f"{campo} fora da faixa {minimo}–{maximo}: {v}")
    return v


def projetar(pedido):
    """Calcula a pirâmide e o layout das 4 vistas a partir da tela.

    pedido: {largura_tela_cm, altura_tela_cm, margem_cm?, topo_relativo?,
             conteudo?, cor?, tamanho_relativo?, rotacao_graus?, brilho_pct?}
    """
    if not isinstance(pedido, dict):
        raise ErroHolograma("pedido precisa ser um objeto JSON")
    largura = _num(pedido.get("largura_tela_cm", 24.0), "largura_tela_cm", 5, 200)
    altura = _num(pedido.get("altura_tela_cm", 17.0), "altura_tela_cm", 5, 200)
    margem = _num(pedido.get("margem_cm", 1.0), "margem_cm", 0, 10)
    topo_rel = _num(pedido.get("topo_relativo", 0.18), "topo_relativo", 0.05, 0.6)
    tamanho_rel = _num(pedido.get("tamanho_relativo", 0.62),
                       "tamanho_relativo", 0.1, 1.0)
    rotacao = _num(pedido.get("rotacao_graus", 0), "rotacao_graus", -360, 360)
    brilho = _num(pedido.get("brilho_pct", 90), "brilho_pct", 10, 100)
    conteudo = str(pedido.get("conteudo", "peixe")).lower()
    if conteudo not in CONTEUDOS:
        raise ErroHolograma(f"conteudo desconhecido: {conteudo} "
                            f"(use {', '.join(CONTEUDOS)})")
    cor_nome = str(pedido.get("cor", "dourado")).lower()
    if cor_nome not in CORES:
        raise ErroHolograma(f"cor desconhecida: {cor_nome} "
                            f"(use {', '.join(CORES)})")

    # Base quadrada que cabe na tela com margem dos dois lados.
    base = min(largura, altura) - 2 * margem
    if base < 4:
        raise ErroHolograma("tela pequena demais para a margem pedida")
    topo = base * topo_rel
    # Faces a 45°: a altura é metade da diferença entre base e topo.
    altura_piramide = (base - topo) / 2.0
    # Trapézio de cada face: lados inclinados e altura da chapa.
    projecao = (base - topo) / 2.0
    altura_face = math.hypot(projecao, altura_piramide)
    lado_face = math.hypot((base - topo) / 2.0, altura_face)
    area_face = (base + topo) / 2.0 * altura_face
    area_total = 4 * area_face
    angulo_face = math.degrees(math.atan2(altura_piramide, projecao))

    # Figura virtual: aparece no centro, com o tamanho da vista refletida.
    figura_cm = altura_piramide * tamanho_rel * 2  # vista útil ≈ 2× altura útil
    figura_cm = min(figura_cm, base * tamanho_rel)

    avisos = []
    if brilho < 70:
        avisos.append("brilho abaixo de 70%: o reflexo some em sala clara; "
                      "suba o brilho da tela ou apague a luz")
    if tamanho_rel > 0.85:
        avisos.append("figura muito grande: as 4 vistas se encostam e o "
                      "reflexo vaza pelas arestas")
    if base < 8:
        avisos.append("pirâmide pequena (< 8 cm de base): corte com régua "
                      "de metal e lâmina nova, o erro aparece no reflexo")
    if abs(largura - altura) / max(largura, altura) > 0.55:
        avisos.append("tela bem retangular: sobra faixa dos lados — "
                      "centralize o quadrado das vistas")
    avisos.append("fundo preto puro nas 4 vistas: é o preto que vira "
                  "transparência no acrílico")

    vistas = layout_vistas(base, tamanho_rel, rotacao)
    espessura = 2 if base <= 15 else (3 if base <= 30 else 4)
    return {
        "data_referencia": DATA_REFERENCIA,
        "tela_cm": {"largura": round(largura, 2), "altura": round(altura, 2)},
        "piramide_cm": {
            "base": round(base, 2), "topo": round(topo, 2),
            "altura": round(altura_piramide, 2),
            "angulo_face_graus": round(angulo_face, 1),
            "face_trapezio": {"base_maior": round(base, 2),
                              "base_menor": round(topo, 2),
                              "altura_chapa": round(altura_face, 2),
                              "lado_inclinado": round(lado_face, 2)},
            "area_acrilico_cm2": round(area_total, 1),
            "espessura_recomendada_mm": espessura,
            "cortes": 4,
        },
        "figura": {"conteudo": conteudo, "cor": cor_nome,
                   "cor_hex": CORES[cor_nome],
                   "tamanho_virtual_cm": round(figura_cm, 2),
                   "tamanho_relativo": tamanho_rel,
                   "rotacao_graus": rotacao, "brilho_pct": brilho},
        "vistas": vistas,
        "avisos": avisos,
    }


def layout_vistas(base_cm, tamanho_rel=0.62, rotacao_graus=0, lado_px=800):
    """Posições das 4 vistas no quadrado da tela (norte/sul/leste/oeste).

    Cada vista é girada para 'apontar' para o centro: quem olha de cada
    lado da mesa vê a figura de pé. Coordenadas em pixels do quadrado.
    """
    centro = lado_px / 2.0
    # Distância do centro do quadrado ao centro de cada vista.
    afastamento = lado_px * 0.30
    tamanho = lado_px * 0.34 * tamanho_rel / 0.62
    tamanho = min(tamanho, lado_px * 0.40)
    direcoes = [("norte", 0, -1, 180), ("leste", 1, 0, 270),
                ("sul", 0, 1, 0), ("oeste", -1, 0, 90)]
    vistas = []
    for nome, dx, dy, giro in direcoes:
        vistas.append({
            "lado": nome,
            "centro_px": [round(centro + dx * afastamento, 1),
                          round(centro + dy * afastamento, 1)],
            "tamanho_px": round(tamanho, 1),
            "rotacao_graus": (giro + rotacao_graus) % 360,
        })
    return vistas


def _figura_svg(conteudo, cor):
    """Figura centrada na origem, caixa de -50..50, desenhada à mão."""
    if conteudo == "peixe":
        return (f'<path d="M-42 0 Q-12 -30 22 -16 L44 -34 L38 0 L44 34 '
                f'L22 16 Q-12 30 -42 0 Z" fill="{cor}"/>'
                f'<circle cx="-24" cy="-6" r="5" fill="#10222b"/>'
                f'<path d="M-6 -18 Q6 0 -6 18" fill="none" stroke="#10222b" '
                f'stroke-width="4" opacity="0.35"/>')
    if conteudo == "foguete":
        return (f'<path d="M0 -46 Q20 -18 16 18 L-16 18 Q-20 -18 0 -46 Z" '
                f'fill="{cor}"/><circle cx="0" cy="-12" r="9" fill="#10222b"/>'
                f'<path d="M-16 6 L-34 34 L-14 30 Z M16 6 L34 34 L14 30 Z" '
                f'fill="{cor}" opacity="0.75"/>'
                f'<path d="M-9 22 Q0 48 9 22 Q0 30 -9 22 Z" fill="#ff8a3d"/>')
    if conteudo == "coracao":
        return (f'<path d="M0 40 C-44 8 -38 -34 -14 -34 C-4 -34 0 -26 0 -20 '
                f'C0 -26 4 -34 14 -34 C38 -34 44 8 0 40 Z" fill="{cor}"/>'
                f'<ellipse cx="-16" cy="-16" rx="8" ry="5" fill="#ffffff" '
                f'opacity="0.45" transform="rotate(-30 -16 -16)"/>')
    if conteudo == "estrela":
        pts = []
        for i in range(10):
            r = 44 if i % 2 == 0 else 19
            a = math.radians(-90 + i * 36)
            pts.append(f"{r * math.cos(a):.1f},{r * math.sin(a):.1f}")
        return f'<polygon points="{" ".join(pts)}" fill="{cor}"/>'
    # planeta
    return (f'<circle cx="0" cy="0" r="27" fill="{cor}"/>'
            f'<path d="M-27 -6 Q0 8 27 -6" fill="none" stroke="#10222b" '
            f'stroke-width="4" opacity="0.3"/>'
            f'<ellipse cx="0" cy="4" rx="47" ry="13" fill="none" '
            f'stroke="{cor}" stroke-width="6" opacity="0.8" '
            f'transform="rotate(-14)"/>')


def svg_quatro_vistas(projeto, lado_px=800):
    """SVG pronto para a tela: fundo preto + 4 vistas giradas p/ o centro."""
    fig = projeto["figura"]
    partes = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{lado_px}" '
              f'height="{lado_px}" viewBox="0 0 {lado_px} {lado_px}">',
              f'<rect width="{lado_px}" height="{lado_px}" fill="#000000"/>']
    for vista in projeto["vistas"]:
        cx, cy = vista["centro_px"]
        escala = vista["tamanho_px"] / 100.0
        partes.append(
            f'<g transform="translate({cx:g} {cy:g}) '
            f'rotate({vista["rotacao_graus"]:g}) scale({escala:.4f})">'
            f'{_figura_svg(fig["conteudo"], fig["cor_hex"])}</g>')
    # Marca discreta do centro: onde a pirâmide pousa.
    c = lado_px / 2
    partes.append(f'<circle cx="{c:g}" cy="{c:g}" r="3" fill="#223"/>')
    partes.append("</svg>")
    return "\n".join(partes) + "\n"


def demo():
    projeto = projetar({"largura_tela_cm": 24.0, "altura_tela_cm": 17.0,
                        "margem_cm": 1.0, "conteudo": "peixe",
                        "cor": "dourado", "tamanho_relativo": 0.62,
                        "brilho_pct": 90})
    projeto["resumo"] = (
        f"tablet 24×17 cm → pirâmide de base {projeto['piramide_cm']['base']} cm, "
        f"altura {projeto['piramide_cm']['altura']} cm, faces a "
        f"{projeto['piramide_cm']['angulo_face_graus']}°; peixe dourado de "
        f"{projeto['figura']['tamanho_virtual_cm']} cm flutuando no centro")
    return projeto


def grafico_svg():
    """Planta do quadrado das vistas + corte lateral da pirâmide."""
    p = demo()
    pir, fig = p["piramide_cm"], p["figura"]
    vistas = layout_vistas(pir["base"], fig["tamanho_relativo"], 0, lado_px=360)
    partes = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="440" '
              'viewBox="0 0 760 440">',
              '<rect width="760" height="440" fill="#0e1a21"/>',
              '<text x="30" y="38" font-family="monospace" font-size="17" '
              'fill="#e8f2f4">ARA 884 · as 4 vistas sobre a tela (planta)</text>']
    # Quadrado da tela com as 4 vistas.
    partes.append('<rect x="30" y="60" width="360" height="360" fill="#000000" '
                  'stroke="#37c8d9" stroke-width="2"/>')
    for v in vistas:
        cx, cy = 30 + v["centro_px"][0], 60 + v["centro_px"][1]
        escala = v["tamanho_px"] / 100.0
        partes.append(f'<g transform="translate({cx:g} {cy:g}) '
                      f'rotate({v["rotacao_graus"]:g}) scale({escala:.4f})">'
                      f'{_figura_svg(fig["conteudo"], fig["cor_hex"])}</g>')
    partes.append('<rect x="150" y="180" width="120" height="120" fill="none" '
                  'stroke="#f2b33d" stroke-dasharray="6 5"/>')
    partes.append('<text x="210" y="320" font-family="monospace" font-size="12" '
                  'fill="#f2b33d" text-anchor="middle">base da pirâmide</text>')
    # Corte lateral: trapézio, figura flutuando, raios do reflexo.
    x0, ybase, escala = 470, 380, 15.0
    base_px, topo_px = pir["base"] * escala, pir["topo"] * escala
    alt_px = pir["altura"] * escala
    cx = x0 + base_px / 2
    partes.append(f'<line x1="{x0 - 20}" y1="{ybase}" x2="{x0 + base_px + 20}" '
                  f'y2="{ybase}" stroke="#5b7a86" stroke-width="6"/>')
    partes.append(
        f'<polygon points="{x0},{ybase} {cx - topo_px / 2:.1f},{ybase - alt_px:.1f} '
        f'{cx + topo_px / 2:.1f},{ybase - alt_px:.1f} {x0 + base_px},{ybase}" '
        f'fill="#bfe9f2" fill-opacity="0.13" stroke="#9fd8e8" stroke-width="2"/>')
    partes.append(f'<g transform="translate({cx:.1f} {ybase - alt_px * 0.55:.1f}) '
                  f'scale(0.85)">{_figura_svg(fig["conteudo"], fig["cor_hex"])}</g>')
    for sx in (x0 + 26, x0 + base_px - 26):
        partes.append(f'<line x1="{sx}" y1="{ybase - 4}" x2="{cx:.1f}" '
                      f'y2="{ybase - alt_px * 0.55:.1f}" stroke="#f2b33d" '
                      f'stroke-dasharray="4 4" opacity="0.8"/>')
    rotulos = [
        (x0, ybase + 24, f"base {pir['base']} cm"),
        (cx, ybase - alt_px - 14, f"topo {pir['topo']} cm"),
        (x0 + base_px + 8, ybase - alt_px / 2, f"{pir['altura']} cm · 45°"),
    ]
    for x, y, texto in rotulos:
        partes.append(f'<text x="{x:g}" y="{y:g}" font-family="monospace" '
                      f'font-size="13" fill="#cfe3e8">{html.escape(texto)}</text>')
    partes.append('<text x="470" y="38" font-family="monospace" font-size="17" '
                  'fill="#e8f2f4">corte lateral: o reflexo vira presença</text>')
    partes.append("</svg>")
    return "\n".join(partes) + "\n"
