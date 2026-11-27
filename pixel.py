#!/usr/bin/env python3
"""Dusk workshop pixel banner for Awesome Craft Databricks. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "F": ["111", "100", "110", "100", "100"],
    "I": ["111", "010", "010", "010", "111"],
    "K": ["101", "101", "110", "101", "101"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.sweep{animation:sweep 2.8s steps(4) infinite}
@keyframes sweep{0%,100%{opacity:.25}50%{opacity:1}}
</style>
"""


def glyph(ch, x, y, col="#e8f0ee"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Cool dusk over a brick workshop, teal water-line, no brand marks
sky = ["#10141c", "#141820", "#1a2030", "#1e2838", "#243040", "#2a3848", "#324050"]
for i, c in enumerate(sky):
    r(0, i * 4, W, 4, c)
r(0, 22, W, 2, "#3d8a8a")
r(0, 24, W, 2, "#2a4a58")
r(0, 26, W, 8, "#12141a")
r(0, 26, W, 1, "#3a4a4c")

title = "CRAFT DATABRICKS"
tx, ty = 16, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8f0ee")

# Distant workshop silhouettes
for i, x in enumerate(range(6, 96, 6)):
    h = 3 + (i * 2) % 5
    r(x, 22 - h, 4, h, "#161a22")
    if i % 2 == 0:
        r(x + 1, 22 - h + 1, 1, 1, "#e08a4a", "led")
    if i % 3 == 0:
        r(x + 2, 22 - 2, 1, 1, "#7ec8c4", "led2")

# Workbench
r(2, 26, 96, 2, "#3a3632")
r(2, 28, 96, 5, "#16141a")
r(2, 28, 96, 1, "#5a5048")

# Left: stacked lakehouse layers on the bench (generic blocks, no logos)
r(6, 13, 24, 13, "#14181e")
r(6, 13, 24, 1, "#c4844a")
r(8, 16, 20, 2, "#5a3a28")
r(9, 16, 10, 1, "#e08a4a", "glow")
r(8, 19, 20, 2, "#2a3a44")
r(9, 19, 12, 1, "#c4c8d0", "glow2")
r(8, 22, 20, 2, "#1c3a3a")
r(9, 22, 14, 1, "#7ec8c4", "led")

# Centre: a catalog ledger
r(34, 13, 32, 13, "#14181e")
r(34, 13, 32, 1, "#7ec8c4")
r(36, 16, 28, 8, "#0e1218")
r(38, 17, 8, 1, "#e08a4a", "sweep")
r(48, 17, 14, 1, "#7ec8c4", "led")
r(38, 19, 24, 1, "#c4c8d0", "glow")
r(38, 21, 16, 1, "#e0b070", "glow2")
r(38, 23, 10, 1, "#3dbea0", "led3")

# Right: a SQL terminal and notebook stack
r(70, 13, 24, 13, "#14181e")
r(70, 13, 24, 1, "#e08a4a")
r(72, 16, 20, 8, "#0c1016")
r(74, 18, 16, 1, "#7ec8c4", "led")
r(74, 20, 10, 1, "#e08a4a", "glow")
r(74, 22, 12, 1, "#c4c8d0", "sweep")

# Ceiling ticks
for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#e08a4a", "#7ec8c4", "#e0b070", "#c4844a"][i % 4]
    r(x, 8, 1, 1, col, cls)

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#c8d4d2">'
    f"&gt; open tools, the cloud platform is not"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-databricks.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
