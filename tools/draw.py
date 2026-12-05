"""Cloak of Darkness' pictures, drawn from code so they stay alike.

    python tools/draw.py            writes pictures/<name>.svg

Rooms are 800 x 500, things 100 x 100 (the engine places them: adventure.json
"at" is the top left corner and the size). Plain SVG: shapes and gradients,
no scripts, no animation, no images inside - so they show on every screen.
"""
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "pictures"
random.seed(3)                      # the same pictures every time


def svg(w, h, *parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            + "".join(parts) + "</svg>\n")


def gradient(id_, top, bottom):
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>')


def chandelier(x, y, s=1.0):
    arms = "".join(f'<path d="M{x} {y + 30 * s} Q{x + dx * s} {y + 60 * s} {x + dx * 1.4 * s} {y + 40 * s}" '
                   f'fill="none" stroke="#e8c15a" stroke-width="{4 * s:.1f}"/>'
                   f'<circle cx="{x + dx * 1.4 * s}" cy="{y + 34 * s}" r="{7 * s:.1f}" fill="#fff6c8"/>'
                   for dx in (-50, -25, 25, 50))
    glow = (f'<circle cx="{x}" cy="{y + 40 * s}" r="{90 * s:.0f}" fill="#ffe9a0" fill-opacity="0.12"/>')
    return (glow + f'<line x1="{x}" y1="0" x2="{x}" y2="{y + 30 * s}" stroke="#a88a3a" stroke-width="3"/>' + arms
            + f'<circle cx="{x}" cy="{y + 46 * s}" r="{12 * s:.1f}" fill="#e8c15a"/>')


def doorway(x, y, w=110, h=200, label_dark=True):
    inside = "#0b0608" if label_dark else "#3a2a20"
    return (f'<path d="M{x} {y + h} V{y + w / 2} A{w / 2} {w / 2} 0 0 1 {x + w} {y + w / 2} V{y + h} Z" fill="#d4af37"/>'
            f'<path d="M{x + 10} {y + h} V{y + w / 2} A{w / 2 - 10} {w / 2 - 10} 0 0 1 {x + w - 10} {y + w / 2} V{y + h} Z" '
            f'fill="{inside}"/>')


def rain(n=120):
    return "".join(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x - 6:.0f}" y2="{y + 22:.0f}" stroke="#9fb4c8" '
                   f'stroke-opacity="0.45" stroke-width="1.5"/>'
                   for x, y in ((random.uniform(0, 820), random.uniform(-20, 480)) for _ in range(n)))


def sawdust(y0=400, n=260):
    return "".join(f'<circle cx="{random.uniform(0, 800):.0f}" cy="{random.uniform(y0, 500):.0f}" '
                   f'r="{random.uniform(0.8, 2.2):.1f}" fill="#f0d9a8" fill-opacity="{random.uniform(0.3, 0.8):.2f}"/>'
                   for _ in range(n))


# ---- rooms ------------------------------------------------------------------

def foyer():
    stairs = "".join(f'<rect x="{300 - i * 18}" y="{420 + i * 14}" width="{200 + i * 36}" height="14" fill="#7a1622"/>'
                     for i in range(6))
    columns = "".join(f'<rect x="{x}" y="90" width="34" height="330" fill="#e9d9b0"/>'
                      f'<rect x="{x - 8}" y="80" width="50" height="16" fill="#d4af37"/>'
                      f'<rect x="{x - 8}" y="412" width="50" height="12" fill="#d4af37"/>' for x in (120, 646))
    return svg(800, 500, gradient("wall", "#7d1020", "#3c0610"), '<rect width="800" height="500" fill="url(#wall)"/>',
               '<rect y="420" width="800" height="80" fill="#4a0c14"/>',
               '<path d="M0 60 H800" stroke="#d4af37" stroke-width="8"/>', columns,
               doorway(20, 220, 90, 200), doorway(345, 190, 110, 230, True), stairs,
               '<path d="M690 420 V250 H780 V420" fill="#1b2633"/>'
               + "".join(f'<line x1="{x}" y1="{y}" x2="{x - 4}" y2="{y + 16}" stroke="#9fb4c8" stroke-opacity="0.5"/>'
                         for x, y in ((random.randint(700, 776), random.randint(256, 400)) for _ in range(14))),
               chandelier(280, 30, 0.9), chandelier(520, 30, 0.9))


def cloakroom():
    marks = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#5a4636"/>' for x in range(120, 700, 60) for y in (150,)
                    if x != 400)
    return svg(800, 500, gradient("cw", "#8b6d4f", "#5d4632"), '<rect width="800" height="500" fill="url(#cw)"/>',
               '<rect y="400" width="800" height="100" fill="#3e2c1f"/>',
               '<rect y="130" width="800" height="40" fill="#6e553e"/>', marks,
               doorway(660, 200, 100, 200, True))


def bar():
    planks = "".join(f'<rect x="0" y="{y}" width="800" height="2" fill="#2a1a10" fill-opacity="0.6"/>' for y in range(40, 380, 34))
    bottles = "".join(f'<rect x="{x}" y="{150 - h}" width="16" height="{h}" rx="4" fill="{c}"/>'
                      for x, h, c in ((470, 46, "#2f6b3a"), (500, 56, "#6b2f2f"), (530, 40, "#c9a23a"),
                                      (560, 60, "#3a4f6b"), (590, 48, "#2f6b3a")))
    return svg(800, 500, gradient("bw", "#5a3a22", "#2c1b10"), '<rect width="800" height="500" fill="url(#bw)"/>', planks,
               '<rect x="440" y="150" width="200" height="8" fill="#3a2414"/>', bottles,
               '<rect x="420" y="250" width="380" height="150" fill="#3b2516"/><rect x="410" y="240" width="390" height="16" fill="#6b4426"/>',
               '<rect y="400" width="800" height="100" fill="#8a6a42"/>', sawdust(),
               doorway(40, 200, 100, 200, False),
               '<circle cx="260" cy="70" r="60" fill="#ffd27a" fill-opacity="0.12"/><circle cx="260" cy="70" r="12" fill="#ffe2a0"/>')


def street():
    houses = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{500 - y}" fill="#141c26"/>'
                     + "".join(f'<rect x="{x + 14 + i * 34}" y="{y + 30}" width="16" height="22" fill="#e7c66a" fill-opacity="0.7"/>'
                               for i in range(max(1, w // 40)))
                     for x, y, w in ((0, 200, 160), (170, 160, 140), (520, 180, 150), (680, 140, 120)))
    return svg(800, 500, gradient("night", "#0b1220", "#1e2b3c"), '<rect width="800" height="500" fill="url(#night)"/>', houses,
               '<rect x="320" y="150" width="190" height="270" fill="#5c0f1b"/><rect x="380" y="290" width="70" height="130" fill="#ffd27a"/>',
               '<rect y="420" width="800" height="80" fill="#202a36"/>', rain())


def end():
    stars = "".join(f'<circle cx="{random.uniform(0, 800):.0f}" cy="{random.uniform(0, 500):.0f}" r="{random.uniform(1, 3):.1f}" '
                    f'fill="#ffe9a0" fill-opacity="{random.uniform(0.4, 1):.2f}"/>' for _ in range(70))
    curtain = lambda x, flip: (f'<path d="M{x} 0 Q{x + flip * 140} 200 {x + flip * 60} 500 H{x} Z" fill="#8c1426"/>')
    return svg(800, 500, gradient("stage", "#2a0810", "#0d0306"), '<rect width="800" height="500" fill="url(#stage)"/>', stars,
               curtain(0, 1), curtain(800, -1),
               '<path d="M400 120 l26 70 h74 l-60 44 24 72 -64 -44 -64 44 24 -72 -60 -44 h74 z" fill="#d4af37"/>',
               '<rect y="440" width="800" height="60" fill="#8a6a42"/>', sawdust(440, 120))


# ---- things -----------------------------------------------------------------

def cloak():
    return svg(100, 100, gradient("velvet", "#2a2a35", "#000"),
               '<path d="M50 8 C40 8 34 14 34 20 L14 92 Q50 100 86 92 L66 20 C66 14 60 8 50 8 Z" fill="url(#velvet)"/>',
               '<path d="M34 20 Q50 30 66 20" fill="none" stroke="#b9a4d8" stroke-width="3"/>',
               '<path d="M14 92 Q50 100 86 92" fill="none" stroke="#b9a4d8" stroke-width="3"/>')


def hook():
    return svg(100, 100, '<rect x="35" y="20" width="30" height="16" rx="5" fill="#b08d3a"/>',
               '<path d="M50 36 V62 Q50 82 68 78" fill="none" stroke="#d4af37" stroke-width="9" stroke-linecap="round"/>')


def hung():
    return svg(100, 100, gradient("velvet2", "#2a2a35", "#000"),
               '<rect x="44" y="0" width="12" height="8" fill="#d4af37"/>',
               '<path d="M50 6 C42 6 36 12 36 16 L20 96 Q50 100 80 96 L64 16 C64 12 58 6 50 6 Z" fill="url(#velvet2)"/>',
               '<path d="M36 16 Q50 24 64 16" fill="none" stroke="#b9a4d8" stroke-width="2.5"/>')


def message():
    strokes = ("M8 50 q6 -14 12 0 t12 0", "M36 48 l8 -12 l8 12", "M58 38 v14 q8 4 12 -6", "M76 52 q4 -16 12 -10 q-6 6 0 12")
    return svg(100, 100, '<ellipse cx="50" cy="52" rx="48" ry="26" fill="#a5814f" fill-opacity="0.5"/>',
               "".join(f'<path d="{d}" fill="none" stroke="#4a3018" stroke-width="3.5" stroke-linecap="round"/>' for d in strokes))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, draw in (("foyer", foyer), ("cloakroom", cloakroom), ("bar", bar), ("street", street), ("end", end),
                       ("cloak", cloak), ("hook", hook), ("hung", hung), ("message", message)):
        (OUT / f"{name}.svg").write_text(draw(), encoding="utf-8")
        print(name)
