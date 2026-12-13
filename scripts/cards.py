"""Only publish valid GitHub Readme Stats SVGs. Keep the latest good cards."""
from pathlib import Path
import re
import sys
from urllib.request import urlopen
import xml.etree.ElementTree as ET

API = "https://github-readme-stats.vercel.app/api"
THEME = (
    "username=PAGUESEGURO&locale=pt-br&bg_color=0B1423&title_color=FFD893"
    "&text_color=EEF3FD&icon_color=62E6C3&border_color=293D58&border_radius=14"
    "&disable_animations=true"
)
CARDS = {
    "commits": (
        f"{API}?{THEME}&show_icons=true&hide_rank=true&hide=stars,issues,prs,contribs"
        "&include_all_commits=true&cache_seconds=43200&custom_title=Atividade%20p%C3%BAblica"
        "&card_width=360&line_height=37", "commits",
    ),
    "linguagens": (
        f"{API}/top-langs/?{THEME}&layout=compact&card_width=360&custom_title=Linguagens%20p%C3%BAblicas",
        "lang-name",
    ),
}
ALLOWED = {"svg","desc","title","style","g","mask","rect","circle","path","text","tspan","defs","clipPath"}


def validate(data, metric):
    if len(data)>65536 or re.search(r"<!DOCTYPE|<!ENTITY|@import|url\(\s*[^#]|went wrong",data,re.I):
        raise ValueError("resposta inesperada")
    root = ET.fromstring(data)
    if root.tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError("formato inválido")
    for node in root.iter():
        if node.tag.split("}")[-1] not in ALLOWED:
            raise ValueError("elemento não permitido")
        if any(k.lower().startswith("on") or k.endswith("href") for k in node.attrib):
            raise ValueError("atributos não permitidos")
    fields = root.findall(f".//*[@data-testid='{metric}']")
    if not any(re.search(r"\d", "".join(node.itertext())) for node in fields):
        raise ValueError("métrica ausente")
    return "\n".join(line.rstrip() for line in data.strip().splitlines())+"\n"


def update(previous, dest):
    dest.mkdir(exist_ok=True, parents=True)
    for name, (url, metric) in CARDS.items():
        filename = name + ".svg"
        try:
            with urlopen(url,timeout=12) as response:
                data = validate(response.read(65537).decode("utf-8"),metric)
            print(f"{name} atualizado")
        except (OSError, ValueError, ET.ParseError) as exc:
            print(f"{name} · preservando a última versão válida ({exc})")
            data = validate((previous/filename).read_text(encoding="utf-8"),metric)
        (dest/filename).write_text(data,encoding="utf-8",newline="\n")


if __name__ == "__main__":
    update(Path(sys.argv[1]),Path(sys.argv[2]))
