"""Rebuild the Platane/snk calendar with an in-bounds, continuous path."""
from collections import deque
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

STEP = 16
ROWS = 7
START = tuple((x, 3) for x in range(4, -1, -1))
GOLD = ("#FFF1BB", "#FFCF76", "#F6AE46", "#D68A38", "#B67331")
MINT = ("#1D314A", "#236C72", "#2BA893", "#54DEC1", "#AEFFE4")


def calendar(source):
    # The class indices in snk are per cell, not contribution levels.
    root = ET.parse(source).getroot()
    css = root.find("{*}style").text
    levels = dict(re.findall(r"\.c\.(c\d+)\{fill:var\(--c(\d)\)", css))
    cells = {}
    for rect in root.findall(".//{*}rect"):
        classes = rect.get("class", "").split()
        if not classes or classes[0] != "c":
            continue
        pos = tuple(int(float(rect.get(axis))) // STEP for axis in ("x", "y"))
        cells[pos] = int(levels[classes[1]]) if len(classes) > 1 else 0
    if not 360 <= len(cells) <= 371 or not all(0 <= n <= 4 for n in cells.values()):
        raise ValueError("Formato inesperado do calendário. Mantendo a publicação anterior.")
    cols = max(x for x, _ in cells)+1
    if not 52 <= cols <= 54 or any(not 0 <= y < ROWS for _, y in cells):
        raise ValueError("Dimensões inesperadas do calendário")
    return cols, {p: level for p, level in cells.items() if level}


def moves(body, cols):
    x, y = body[0]
    for point in ((x+1, y), (x, y+1), (x-1, y), (x, y-1)):
        a, b = point
        if 0 <= a < cols and 0 <= b < ROWS and point not in body:
            yield (point, *body[:-1])


def route(cols, active):
    # Search with the whole body, so a turn never crosses the tail.
    path = [START]
    remaining = set(active) - {START[0]}

    def visit(goal):
        queue = deque([path[-1]])
        parent = {path[-1]: None}
        while queue:
            state = queue.popleft()
            if goal(state):
                reverse = []
                while parent[state] is not None:
                    reverse.append(state)
                    state = parent[state]
                path.extend(reversed(reverse))
                return
            for step in moves(state, cols):
                if step not in parent:
                    parent[step] = state
                    queue.append(step)
        raise RuntimeError("Sem caminho dentro da grade")

    while remaining:
        visit(lambda s: s[0] in remaining)
        remaining.remove(path[-1][0])
    if max(s[0][0] for s in path) < cols-2:
        visit(lambda s: s[0] == (cols-1, 2))
    visit(lambda s: s[0] == (1, 5))
    visit(lambda s: s == START)
    return path


def render(width, active, dark=True):
    path = route(width, active)
    steps = len(path)-1
    first = {}
    for i, state in enumerate(path):
        first.setdefault(state[0], i)
    duration = max(12, steps * .115)
    def pct(i):
        return f"{100*i/steps:.4f}%"

    def position(p):
        return f"translate({p[0]*STEP}px,{p[1]*STEP}px)"

    # Compress straight runs without skipping any turns.
    frames = []
    for i, state in enumerate(path):
        p = state[0]
        if 0 < i < steps and all(2*p[j] == path[i-1][0][j]+path[i+1][0][j] for j in (0,1)):
            continue
        frames.append(f"{pct(i)}{{transform:{position(p)}}}")
    style = [
        f"@keyframes travel{{{''.join(frames)}}}",
        f".piece{{animation:travel {duration:.3f}s linear infinite}}",
        ".cell{fill:#1D314A}",
    ]
    rects = []
    for x in range(width):
        for y in range(ROWS):
            p = x, y
            tag = "cell"
            if p in active:
                tag = f"p{x}_{y}"
                at = first[p]
                end = min(steps-.1, at + 36)
                style.extend([
                    f".{tag}{{fill:{MINT[active[p]]};animation:{tag} {duration:.3f}s linear infinite}}",
                    f"@keyframes {tag}{{{pct(at)}{{opacity:1}} {pct(at+.4)},{pct(end)}{{opacity:.15}} 100%{{opacity:1}}}}",
                ])
            rects.append(f'<rect class="{tag}" x="{STEP*x+2}" y="{STEP*y+2}" width="12" height="12" rx="3"/>')
    pieces=[]
    for i in reversed(range(len(START))):
        size = 14.8 - i * 1.2
        pad = (STEP-size)/2
        delay = -(steps-i)*duration/steps
        style.append(f".s{i}{{animation-delay:{delay:.5f}s;transform:{position(START[i])}}}")
        face = '<path d="M5 6v1M11 6v1" stroke="#452D1B" stroke-width="2.1" stroke-linecap="round"/>' if not i else ""
        pieces.append(f'<g class="piece s{i}"><rect x="{pad:.1f}" y="{pad:.1f}" width="{size:.1f}" height="{size:.1f}" rx="5" fill="{GOLD[i]}"/>{face}</g>')
    style.append("@media (prefers-reduced-motion:reduce){.piece,rect{animation:none!important}.piece{display:none}}")
    w = width * STEP + 40
    border = "#2D425E" if dark else "#A7803A"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 152" width="{w}" height="152" role="img" aria-labelledby="titulo">
<title id="titulo">Wesley de Carvalho · Contribuições no GitHub</title>
<desc>Calendário de Platane/snk. A minhoca dourada visita os dias com contribuições, em tons de verde.</desc>
<style>{''.join(style)}</style>
<rect x=".5" y=".5" width="{w-1}" height="151" rx="16" fill="#0B1423" stroke="{border}"/>
<path d="M13 30V13H30M{w-30} 13h17v17M13 122v17h17M{w-30} 139h17v-17" stroke="#EAC78C" opacity=".72" stroke-width="1.4" fill="none"/>
<g transform="translate(20 20)">
{''.join(rects)}
{''.join(pieces)}
</g></svg>"""


if __name__ == "__main__":
    source, out = map(Path,sys.argv[1:])
    cols, active = calendar(source)
    out.mkdir(parents=True, exist_ok=True)
    for name,dark in [("contribuicoes",False), ("contribuicoes-noite",True)]:
        (out/(name+".svg")).write_text(render(cols,active,dark)+"\n",encoding="utf-8",newline="\n")
    print(f"{cols} colunas, {ROWS} linhas, {len(active)} dias ativos")
