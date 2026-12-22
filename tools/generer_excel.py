"""Génère excel.html depuis assets/excel.xlsx (Python 3, sans dépendance)."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from html import escape
import posixpath
import re

ROOT = Path(__file__).resolve().parent.parent
M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

def column_number(ref):
    n = 0
    for letter in re.match(r"[A-Za-z]+", ref).group().upper():
        n = n * 26 + ord(letter) - 64
    return n

def string_text(node):
    return "".join(t.text or "" for t in node.iter(M + "t"))

def read_sheets(path):
    with ZipFile(path) as z:
        workbook = ET.fromstring(z.read("xl/workbook.xml"))
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        targets = {r.get("Id"): r.get("Target") for r in rels}
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            shared = [string_text(si) for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
        for sheet in workbook.find(M + "sheets"):
            target = targets[sheet.get(R + "id")]
            filename = target.lstrip("/") if target.startswith("/") else posixpath.normpath(posixpath.join("xl", target))
            xml = ET.fromstring(z.read(filename))
            rows = []
            for row in xml.findall("./" + M + "sheetData/" + M + "row"):
                cells = {}
                for cell in row.findall(M + "c"):
                    ref = cell.get("r")
                    if not ref:
                        continue
                    value = cell.findtext(M + "v", "")
                    kind = cell.get("t")
                    if kind == "s" and value:
                        value = shared[int(value)]
                    elif kind == "inlineStr":
                        value = string_text(cell)
                    elif kind == "b":
                        value = "VRAI" if value == "1" else "FAUX"
                    elif kind == "d":
                        value = value.split("T")[0]
                    cells[column_number(ref)] = value
                if cells:
                    rows.append(cells)
            yield sheet.get("name"), rows

def table(rows):
    if not rows:
        return "<p>Feuille vide.</p>"
    width = max(max(row) for row in rows)
    out = ['<div class="sheet-scroll" tabindex="0" role="region" aria-label="Tableau défilant"><table class="sheet-table">']
    for i, row in enumerate(rows):
        tag = "th" if i == 0 else "td"
        attr = ' scope="col"' if i == 0 else ""
        if i == 0:
            out.append("<thead>")
        if i == 1:
            out.append("<tbody>")
        out.append("<tr>" + "".join(f"<{tag}{attr}>{escape(str(row.get(j, '')))}</{tag}>" for j in range(1, width + 1)) + "</tr>")
        if i == 0:
            out.append("</thead>")
    if len(rows) > 1:
        out.append("</tbody>")
    out.append("</table></div>")
    return "\n".join(out)

def main():
    sheets = list(read_sheets(ROOT / "assets/excel.xlsx"))
    nav_names = [("index", "Accueil"), ("promotions", "Promotions"), ("equipements", "Équipements"), ("marchandises", "Marchandises"), ("manuel", "PDF de test"), ("excel", "Classeur Excel")]
    nav = "\n".join(f'<a href="{key}.html"' + (' class="active" aria-current="page"' if key == "excel" else "") + f'>{label}</a>' for key, label in nav_names)
    tabs = "\n".join(f'<a href="#feuille-{i}" data-sheet="{i}">{escape(name)}</a>' for i, (name, _) in enumerate(sheets))
    panels = "\n".join(f'<section id="feuille-{i}" class="sheet-panel"><h2>{escape(name)}</h2>{table(rows)}</section>' for i, (name, rows) in enumerate(sheets))
    page = f'''<!doctype html>
<html lang="fr-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Classeur Excel | Patterson Dentaire Québec</title>
<link rel="stylesheet" href="style.css">
<script src="excel.js" defer></script>
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<div class="top">Patterson Dentaire Québec · Solutions pour les professionnels dentaires</div>
<header><div class="nav">
<a class="brand" href="index.html"><span class="mark">PD</span><span>Patterson Dentaire Québec<small>PRODUITS · ÉQUIPEMENTS · SOLUTIONS</small></span></a>
<nav aria-label="Navigation principale">{nav}</nav>
</div></header>
<main id="contenu">
<section class="intro"><div class="wrap"><span class="tag">DOCUMENT EXCEL</span><h1>Consulter le classeur</h1><p>Choisissez une feuille pour consulter ses données dans le navigateur.</p></div></section>
<div class="wrap">
<div class="pdf-actions"><a class="btn" href="assets/excel.xlsx" download>Télécharger le fichier Excel</a></div>
<nav class="sheet-nav" aria-label="Feuilles du classeur">{tabs}</nav>
{panels}
</div>
</main>
<footer><div class="foot"><div><b>Patterson Dentaire Québec</b><p>Des solutions pour accompagner les professionnels dentaires.</p></div><div><a href="index.html">Retour à l’accueil</a></div></div></footer>
</body>
</html>
'''
    (ROOT / "excel.html").write_text(page, encoding="utf-8")

if __name__ == "__main__":
    main()
