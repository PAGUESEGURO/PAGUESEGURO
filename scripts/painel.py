"""Use fixed shared geometry for both cards, even when language counts change."""
from html import escape
from pathlib import Path
import re
import sys
from xml.etree import ElementTree as ET

WIDTH = 434
GAP = 20
COLORS = ["#62E6C3", "#FFD18A", "#92B7FF", "#DBA3FC", "#FF978D", "#A1C6CD"]


def metrics(directory):
    def values(name, label):
        root = ET.parse(directory / f"{name}.svg")
        return [" ".join("".join(el.itertext()).split())
                for el in root.findall(f".//*[@data-testid='{label}']")]

    total, = values("commits", "commits")
    languages = []
    for item in values("linguagens", "lang-name"):
        title, percent = item.rsplit(" ", 1)
        languages.append((title, float(percent.rstrip("%").replace(",", "."))))
    if not languages or not 99 <= sum(p for _,p in languages) <= 101:
        raise ValueError("As porcentagens das linguagens não somam 100%")
    if len(languages)>6:
        languages = languages[:5] + [("Outras",sum(p for _,p in languages[5:]))]
    if not re.fullmatch(r"[\d.,]+[kKmM]?", total):
        raise ValueError("Contagem de commits inválida")
    return total, languages


def render(total, languages, *, mobile):
    h = 146 + 30*((len(languages)-1)//2)
    width, height = (WIDTH, 2*h+GAP) if mobile else (2*WIDTH+GAP, h)
    x, y = (0, h+GAP) if mobile else (WIDTH+GAP, 0)
    panel = f'<rect x=".75" y=".75" rx="17" width="{WIDTH-1.5}" height="{h-1.5}" fill="#0B1423" stroke="#293D58" stroke-width="1.5"/>'
    # The branch is decorative. Only the bar encodes a numerical proportion.
    body = f"""
  <g id="activity">
    {panel}
    <text class="heading" x="26" y="45">Atividade pública</text>
    <g transform="translate(0 {(h-146)//2})">
      <text x="25" y="113" fill="#FFFBF2" font-size="52" font-weight="700" letter-spacing="-2">{total}<tspan dx="11" font-size="21" font-weight="500" fill="#BECFE5" letter-spacing="0">commits</tspan></text>
      <g transform="translate(254 94)" fill="#0B1423" stroke-linecap="round" stroke-width="3.5" stroke="#62E6C3">
        <path d="M0 13H150"/>
        <path d="M8 13C40 13 26-20 57-20H87C119-20 105 13 139 13" stroke="#FFD18A"/>
        <circle cx="8" cy="13" r="7"/><circle cx="73" cy="13" r="7"/><circle cx="140" cy="13" r="7"/>
        <circle cx="73" cy="-20" r="7" stroke="#FFD18A"/>
      </g>
    </g>
  </g>
  <g id="languages" transform="translate({x} {y})">
    {panel}
    <text class="heading" x="26" y="45">Linguagens públicas</text>
    <clipPath id="rounded"><rect width="382" height="12" x="26" y="68" rx="6"/></clipPath>"""
    start=26
    for i,(name,value) in enumerate(languages):
        color=COLORS[i]
        n=382*value/100
        col,row=32+194*(i%2),110+30*(i//2)
        label=escape(name if len(name)<=12 else name[:11]+"…")
        pct=f"{value:.2f}".replace(".",",")
        size=16 if len(name)>10 else 18
        body+=f"""
    <rect x="{start:.2f}" y="68" width="{n+.25:.2f}" height="12" fill="{color}" clip-path="url(#rounded)"/>
    <circle cx="{col}" cy="{row}" r="6" fill="{color}"/>
    <text x="{col+14}" y="{row+6}" fill="#F3F6FC" font-size="{size}" font-weight="600">{label}<tspan fill="#C1CFE4" font-weight="400" dx="7">{pct}%</tspan></text>"""
        start+=n
    desc = " · ".join(f"{escape(name)} {pct:g}%" for name,pct in languages)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{total} commits. {desc}">
  <style>text{{font-family:Arial,Helvetica,sans-serif}} .heading{{font-weight:700;font-size:23px;fill:#FFD893}}</style>
  {body}
  </g>
</svg>
"""


if __name__=="__main__":
    directory=Path(sys.argv[1])
    stats=metrics(directory)
    for mobile,suffix in [(False,""), (True,"-mobile")]:
        content=render(*stats,mobile=mobile)
        root=ET.fromstring(content)
        shapes=[g.find("{*}rect").attrib for g in root.findall("{*}g")]
        assert len(shapes)==2 and shapes[0]==shapes[1]
        (directory/f"painel{suffix}.svg").write_text(content,encoding="utf-8",newline="\n")
    print("OK · cartões com dimensões idênticas em ambos os layouts")
