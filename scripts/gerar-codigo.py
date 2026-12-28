"""Gera o motivo de "código abstrato" da capa do LinkedIn como SVG.

Usa o mesmo algoritmo e a mesma semente de `code()` em capas/gerar-capa.py,
então as barras são as mesmas do lado direito da capa. O SVG não desbota:
quem faz as barras sumirem para a esquerda é a máscara no CSS (.pds-codigo).

Uso: python scripts/gerar-codigo.py
"""
import random
from pathlib import Path

W, H = 1584, 396
X0, X1 = 880, W - 70          # área das barras na capa
PAD = 20

VARIANTES = {
    # para cima do degradê ou de fundo escuro: as cores originais da capa
    "codigo-abstrato.svg": ["#FFFFFF", "#EB5F78", "#825FD2", "#FFEBAA", "#D75096"],
    # para fundo claro: troca branco e amarelo por tons que aparecem no lilás claro
    "codigo-abstrato-claro.svg": ["#BEA5F0", "#EB5F78", "#825FD2", "#FFB496", "#D75096"],
}


def barras(cols):
    rnd = random.Random(7)
    out = []
    lh, y, indent = 28, 30, 0
    while y < H - 30:
        x = X0
        if rnd.random() < 0.12:
            y += lh
            indent = max(0, indent - 1)
            continue
        x += indent * 34
        for _ in range(rnd.randint(3, 7)):
            w = rnd.choice([30, 46, 60, 80, 110, 140])
            if x + w > X1:
                break
            c = rnd.choice(cols)
            out.append((x, y, w, c))
            x += w + 14
        r = rnd.random()
        if r < 0.3:
            indent = min(4, indent + 1)
        elif r < 0.5:
            indent = max(0, indent - 1)
        y += lh
    return out


def svg(cols):
    vx, vy, vw, vh = X0 - PAD, 30 - PAD, (X1 - X0) + 2 * PAD, (H - 60) + 2 * PAD
    rects = "\n".join(
        f'  <rect x="{x}" y="{y}" width="{w}" height="12" rx="6" fill="{c}" fill-opacity="0.94"/>'
        for x, y, w, c in barras(cols)
    )
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vx} {vy} {vw} {vh}" '
            f'width="{vw}" height="{vh}" aria-hidden="true">\n{rects}\n</svg>\n')


if __name__ == "__main__":
    assets = Path(__file__).resolve().parent.parent / "assets"
    assets.mkdir(exist_ok=True)
    for nome, cols in VARIANTES.items():
        (assets / nome).write_text(svg(cols), encoding="utf-8")
        print("gerado", assets / nome)
