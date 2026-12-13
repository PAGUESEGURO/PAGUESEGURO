"""Gera o cabeçalho do perfil. O W é um gráfico de uma função de quarto grau."""
from io import BytesIO
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "portfolio/node_modules/@fontsource-variable"
CX, CY, UNIT = 969, 333, 142
LIMIT = 1.55


def f(x):
    return (x**2 - 1)**2


def curve():
    # A mesma escala nos dois eixos preserva a forma da função.
    for i in range(157):
        x = LIMIT * (i / 78 - 1)
        yield f"{CX + UNIT*x:.2f},{CY - UNIT*f(x):.2f}"


def number(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


def lettering(text, x, y, size, weight, color, family="space-grotesk", tracking=0, center=False):
    """Converte o texto em contornos para não depender das fontes do visitante."""
    filename = FONTS / family / "files" / f"{family}-latin-wght-normal.woff2"
    font = instantiateVariableFont(TTFont(filename), {"wght": weight})
    units = font["head"].unitsPerEm
    sfnt = BytesIO()
    font.flavor = None
    font.save(sfnt)
    face = hb.Font(hb.Face(sfnt.getvalue()))
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(face, buf)
    glyphs = font.getGlyphSet()
    s = size / units
    if center:
        x -= (sum(p.x_advance for p in buf.glyph_positions) * s + (len(text)-1)*tracking)/2
    pen = SVGPathPen(glyphs, ntos=number)
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = font.getGlyphName(info.codepoint)
        transform = (s, 0, 0, -s, x+pos.x_offset*s, y-pos.y_offset*s)
        glyphs[name].draw(TransformPen(pen, transform))
        x += pos.x_advance*s + tracking
    return f'<path fill="{color}" aria-label="{text}" d="{pen.getCommands()}"/>'


def render():
    path = 'M' + ' '.join(curve())
    labels = [
        lettering("Olá, eu sou", 133, 85, 34, 550, "#EDD3A4", "manrope", -.8),
        lettering("Wesley", 60, 187, 112, 700, "#FFFBF2", tracking=-4.6),
        lettering("de Carvalho", 61, 309, 112, 700, "#FFFBF2", tracking=-4.6),
        lettering("Desenvolvedor full stack  /  Professor de matemática", 67, 383, 25.5, 550, "#EBD7AD", "manrope", -.56),
        lettering("f(x) = (x² − 1)²", CX, 409, 30, 500, "#EFD4A1", tracking=.2, center=True),
    ]
    ticks = []
    for n in (-1,0,1):
        x=CX+UNIT*n
        ticks.append(lettering(str(n).replace("-", "−"), x, CY+34, 19, 500, "#A7B3C8", center=True))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1280" height="444" viewBox="0 0 1280 444" role="img" aria-labelledby="name story">
<title id="name">Olá, eu sou Wesley de Carvalho</title>
<desc id="story">Desenvolvedor full stack e professor de matemática. Um ponto percorre o gráfico de f(x) = (x² − 1)² e desenha a letra W.</desc>
<defs>
  <radialGradient id="sky" cx=".77" cy=".54" r=".72">
    <stop stop-color="#172C47"/><stop offset=".69" stop-color="#0B1423"/><stop offset="1" stop-color="#090F1B"/>
  </radialGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="1" y2=".4">
    <stop stop-color="#FFE4A1"/><stop offset=".33" stop-color="#D69940"/><stop offset=".67" stop-color="#FFD993"/><stop offset="1" stop-color="#EFB04E"/>
  </linearGradient>
  <linearGradient id="fade">
    <stop offset=".44" stop-color="white" stop-opacity="0"/><stop offset=".68" stop-color="white"/>
  </linearGradient>
  <mask id="right"><rect width="1280" height="444" fill="url(#fade)"/></mask>
  <pattern id="grid" x="969" y="333" width="35.5" height="35.5" patternUnits="userSpaceOnUse">
    <path d="M0 35.5V0H35.5" fill="none" stroke="#9AB5D1" stroke-opacity=".22" stroke-width="1.5"/>
    <circle r="2.2" fill="#AEC6EB" opacity=".42"/>
  </pattern>
  <path id="w" pathLength="1000" d="{path}"/>
  <clipPath id="bounds"><rect width="1280" height="444" rx="26"/></clipPath>
  <filter id="blur" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="8"/></filter>
  <style>
    .spark {{ stroke-dasharray: .1 2100; animation: draw 8s cubic-bezier(.37,0,.63,1) infinite }}
    .tail {{ stroke-dasharray: 112 2100; animation: draw 8s cubic-bezier(.37,0,.63,1) infinite }}
    @keyframes draw {{
      0% {{ stroke-dashoffset: 114; opacity:0 }}
      5% {{ opacity:1 }}
      74% {{ opacity:1 }}
      80%,100% {{ stroke-dashoffset: -1000; opacity:0 }}
    }}
    .spark {{ animation-name: lead }}
    @keyframes lead {{
      0% {{ stroke-dashoffset: 2; opacity:0 }}
      5%,74% {{ opacity:1 }}
      80%,100% {{ stroke-dashoffset:-1112;opacity:0 }}
    }}
    @media(prefers-reduced-motion: reduce) {{ .spark,.tail {{animation:none;display:none}} }}
  </style>
</defs>
<g clip-path="url(#bounds)">
  <rect width="1280" height="444" fill="url(#sky)"/>
  <rect width="1280" height="444" fill="url(#grid)" mask="url(#right)"/>
  <g fill="none" stroke="#A7B3C8" stroke-width="1.5" opacity=".72">
    <path d="M690 333H1241m-9-6 9 6-9 6M969 354V29m-6 9 6-9 6 9"/>
    <path stroke-dasharray="4 7" d="M827 333V191H1111V333" opacity=".62"/>
  </g>
  {''.join(ticks)}
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <use xlink:href="#w" stroke="#E2A039" stroke-width="28" filter="url(#blur)" opacity=".23"/>
    <use xlink:href="#w" stroke="url(#gold)" stroke-width="10"/>
    <use xlink:href="#w" class="tail" stroke="#FFF0C4" stroke-width="8"/>
    <use xlink:href="#w" class="spark" stroke="#FFD270" stroke-width="40" opacity=".9" filter="url(#blur)"/>
    <use xlink:href="#w" class="spark" stroke="#FFFCDE" stroke-width="19"/>
  </g>
  <g fill="#0D1525" stroke="#FFE0A1" stroke-width="4">
    <circle cx="827" cy="333" r="8"/><circle cx="969" cy="191" r="8"/><circle cx="1111" cy="333" r="8"/>
  </g>
  <path d="M71 61 84 74 71 87M91 87H111" fill="none" stroke="#F0BC66" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  {''.join(labels)}
</g>
</svg>"""


if __name__ == "__main__":
    (ROOT/"assets/assinatura.svg").write_text(render()+"\n", encoding="utf-8", newline="\n")
