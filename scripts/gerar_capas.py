"""Gera a imagem de fundo da capa do site e dos slides (SVG, 1920x1080).

A imagem é feita só com código, sem material de terceiros.
Uso:  python3 scripts/gerar_capas.py
Saída: recursos/capa/capa-orbitas.svg

O desenho mostra uma pessoa no centro de órbitas de dados: os pontos que a
cercam são os registros que ela deixa, e as linhas ligam alguns deles de volta
a ela. O lado esquerdo fica limpo para o título.
"""
import math
import random
from pathlib import Path

W, H = 1920, 1080
SAIDA = Path(__file__).resolve().parent.parent / "recursos" / "capa" / "capa-orbitas.svg"
FUNDO, CLARO = "#08292a", "#12504d"
CORES = ["#8fd3c4", "#8fd3c4", "#cdeee6", "#f2b84b", "#e07a5f"]
CX, CY = 1440, 500


def capa_orbitas():
    rnd = random.Random(2027)
    aneis, pontos, linhas = [], [], []
    for k, r in enumerate(range(130, 1000, 78)):
        # Cada órbita é um arco aberto: ninguém é vigiado por igual o tempo todo.
        comprimento = 2 * math.pi * r
        traco = rnd.uniform(0.55, 0.85) * comprimento
        aneis.append(f'<circle cx="{CX}" cy="{CY}" r="{r}" stroke-opacity="{0.34 - k * 0.02:.2f}" '
                     f'stroke-dasharray="{traco:.0f} {comprimento - traco:.0f}" '
                     f'transform="rotate({rnd.uniform(0, 360):.0f} {CX} {CY})"/>')
        for _ in range(8 + 3 * k):
            a = rnd.uniform(0, 2 * math.pi)
            x, y = CX + r * math.cos(a), CY + r * math.sin(a)
            if not (-20 < x < W + 20 and -20 < y < H + 20):
                continue
            raio = rnd.choice([2.5, 3.5, 5, 7, 9])
            pontos.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{raio}" fill="{rnd.choice(CORES)}" '
                          f'fill-opacity="{rnd.uniform(0.6, 0.95):.2f}"/>')
            if rnd.random() < 0.22:
                linhas.append(f'<line x1="{CX}" y1="{CY}" x2="{x:.0f}" y2="{y:.0f}"/>')
    pessoa = (f'<circle cx="{CX}" cy="{CY}" r="78" fill="{FUNDO}" stroke="#f2b84b" stroke-width="3"/>'
              f'<circle cx="{CX}" cy="{CY - 20}" r="19" fill="#f2b84b"/>'
              f'<path d="M{CX - 36},{CY + 42} a36,34 0 0 1 72,0 z" fill="#f2b84b"/>')
    defs = (f'<radialGradient id="bg" cx="0.75" cy="0.46" r="0.9"><stop offset="0" stop-color="{CLARO}"/>'
            f'<stop offset="1" stop-color="{FUNDO}"/></radialGradient>'
            f'<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{FUNDO}"/><stop offset="0.46" stop-color="{FUNDO}" stop-opacity="0.94"/>'
            f'<stop offset="0.74" stop-color="{FUNDO}" stop-opacity="0"/></linearGradient>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'preserveAspectRatio="xMidYMid slice">\n<defs>{defs}</defs>\n'
            f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
            f'<g fill="none" stroke="#9fdccf" stroke-width="1.6">{"".join(aneis)}</g>'
            f'<g stroke="#9fdccf" stroke-opacity="0.22" stroke-width="1.2">{"".join(linhas)}</g>'
            f'<g>{"".join(pontos)}</g>{pessoa}'
            f'<rect width="{W}" height="{H}" fill="url(#fade)"/>\n</svg>\n')


if __name__ == "__main__":
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(capa_orbitas(), encoding="utf-8")
    print(SAIDA)
