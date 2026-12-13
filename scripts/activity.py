"""Export a fixed snapshot of this public profile. No account or private repo access."""
from collections import Counter
from datetime import datetime, timezone
import csv
import json
from pathlib import Path
import subprocess

import pandas as pd
import pygwalker
from pygwalker.services.global_var import GlobalVarManager

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "portfolio" / "public" / "media"
REV = "8240a9990d4ff3646b110d04a70d838339959841"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, encoding="utf-8")


def snapshot():
    rows, days = [], Counter()
    changes = git("log", "--reverse", "--format=@%h %at", "--name-status", "--no-renames", REV)
    for line in changes.splitlines():
        if line.startswith("@"):
            revision, stamp = line[1:].split()
            date = datetime.fromtimestamp(int(stamp), timezone.utc).date().isoformat()
            days[date] += 1
        elif line:
            status, filename = line.split("\t", 1)
            path = Path(filename)
            folder = path.parts[0] if len(path.parts) > 1 else "raiz"
            rows.append({
                "Dia": date, "Commit": revision, "Pasta": folder, "Formato": path.suffix[1:].upper(),
                "Operação": {"A": "Criação", "D": "Remoção", "M": "Edição"}.get(status, "Outra"),
                "Alterações": 1,
            })
    return rows, days


if __name__ == "__main__":
    DEST.mkdir(parents=True, exist_ok=True)
    rows, days = snapshot()
    (DEST / "dias.json").write_text(json.dumps(sorted(days.items())), encoding="utf-8")
    with (DEST / "atividade.csv").open("w", newline="", encoding="utf-8-sig") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    GlobalVarManager.set_privacy("offline")
    explorer = pygwalker.to_html(pd.DataFrame(rows), gid="perfil", appearance="light",
                                  default_tab="vis", height=840)
    header = """<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Atividade do perfil · Wesley de Carvalho</title>
<style>body{margin:0;background:#f8f7f2;color:#171817;font:16px/1.5 system-ui}header{padding:16px 3vw}
a{color:#1849a6}p{margin:4px 0 0}iframe{width:100%;border:0;min-height:840px}</style>
<header><a href="../#bastidores">← Portfólio</a> · <a href="./atividade.csv" download>Baixar CSV</a>
<p>Histórico do perfil até 13/12/2026. Arraste <b>Pasta</b> para colunas e <b>Alterações</b> para linhas.
Para comparar períodos, use <b>Dia</b> no eixo horizontal.</p></header>"""
    (DEST / "dados.html").write_text(header + "\n".join(line.rstrip() for line in explorer.split("\n")) + "</html>", encoding="utf-8")
    print(sum(days.values()), "commits /", len(rows), "alterações em arquivos")
