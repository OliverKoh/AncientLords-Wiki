#!/usr/bin/env python3
"""Baut die Wiki-Seiten aus quellen/*.html.

Jede Quelldatei beginnt mit zwei Kopfzeilen:
    titel: Überschrift der Seite
    einleitung: Ein Satz unter der Überschrift
danach folgt der Seiteninhalt als HTML (Abschnitte). Navigation, Rahmen und Fußzeile kommen von hier,
damit alle Seiten gleich aussehen und die Navigation überall stimmt.

Aufruf aus dem Repository-Stamm:  python3 werkzeuge/baue.py
"""
import html
import pathlib
import re
import sys

STAMM = pathlib.Path(__file__).resolve().parent.parent

# (Datei, Nummer, Navigationstext); None trennt Gruppen mit Überschrift.
NAVIGATION = [
    ("Anleitung", [
        ("index.html", "⌂", "Hauptseite"),
        ("gameplay.html", "01", "Spielprinzip"),
        ("economy.html", "02", "Stadt und Bauen"),
        ("resources.html", "03", "Wirtschaft"),
        ("helden.html", "04", "Helden"),
        ("combat.html", "05", "Kampf"),
        ("neutrale-gegner.html", "06", "Monster, Höhlen, Wellen"),
        ("uiux.html", "07", "Bedienung"),
    ]),
    ("Welt und Konzepte", [
        ("factions.html", "08", "Fraktionen"),
        ("kartenwelt.html", "09", "Kartenwelt"),
        ("magic.html", "10", "Wunder, Magie, Alchemie"),
        ("multiplayer.html", "11", "Spielmodi"),
        ("kampagne.html", "12", "Kampagne Totenglocke"),
    ]),
    ("Projekt", [
        ("changelog.html", "13", "Fahrplan und Stand"),
        ("open-points.html", "14", "Entscheidungen"),
        ("technical.html", "15", "Technik"),
    ]),
]

# Frühere Seiten, die in andere aufgegangen sind: Weiterleitung, damit alte Links aus Aufgaben weiter funktionieren.
WEITERLEITUNGEN = {
    "vision.html": "gameplay.html",
    "alchemy.html": "magic.html#alchemie",
    "runes.html": "magic.html#runen",
    "ranking.html": "multiplayer.html#rangliste",
    "bugs.html": "changelog.html",
    "flusstal-spieltest.html": "changelog.html#version-011",
}

STAND = "Stand 19.12.2026 · Neukonzept"


def navigation(aktiv):
    teile = []
    for gruppe, eintraege in NAVIGATION:
        teile.append(f'<div class="nav-title">{html.escape(gruppe)}</div>')
        teile.append('<nav class="nav" aria-label="' + html.escape(gruppe) + '">')
        for datei, nummer, text in eintraege:
            klasse = ' class="active" aria-current="page"' if datei == aktiv else ""
            teile.append(f'<a{klasse} href="{datei}"><span class="num">{nummer}</span><span>{html.escape(text)}</span></a>')
        teile.append("</nav>")
    return "\n".join(teile)


def seite(datei, titel, einleitung, inhalt, startseite=False):
    kopf = "" if startseite else (
        f'<header class="page-head"><div><h1>{html.escape(titel)}</h1>'
        f'<p>{einleitung}</p></div></header>\n')
    seitentitel = "Ancient Lords Wiki" if startseite else f"{titel} · Ancient Lords Wiki"
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{html.escape(seitentitel)}</title>
<link rel="stylesheet" href="assets/style.css"/>
</head>
<body>
<div class="layout">
  <aside class="sidebar">
    <div class="brand">
      <div class="brand-mark">AL</div>
      <div>
        <h1>Ancient Lords</h1>
        <small>Anleitung und Regelwerk</small>
      </div>
    </div>
    <div class="nav-group">
{navigation(datei)}
    </div>
    <div class="side-note">
      <strong>Kennzeichnung</strong>
      <span class="badge fixed">Im Spiel</span> umgesetzt und prüfbar ·
      <span class="badge open">Geplant</span> beschlossen, noch nicht gebaut ·
      <span class="badge concept">Konzept</span> Idee, noch nicht entschieden
    </div>
  </aside>
  <main class="main detailseite">
{kopf}{inhalt}
<p class="footer">{STAND}</p>
  </main>
</div>
</body>
</html>
"""


def weiterleitung(ziel):
    return f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"/>
<meta http-equiv="refresh" content="0; url={ziel}"/>
<link rel="canonical" href="{ziel}"/><title>Weiterleitung · Ancient Lords Wiki</title></head>
<body><p>Diese Seite ist umgezogen: <a href="{ziel}">{ziel}</a></p></body></html>
"""


def lies_quelle(pfad):
    text = pfad.read_text(encoding="utf-8")
    kopf, _, inhalt = text.partition("\n---\n")
    felder = dict(re.findall(r"^(\w+):\s*(.*)$", kopf, flags=re.M))
    return felder.get("titel", pfad.stem), felder.get("einleitung", ""), inhalt.strip()


def main():
    dateien = [d for _, eintraege in NAVIGATION for d, _, _ in eintraege]
    fehlend = [d for d in dateien if not (STAMM / "quellen" / d).exists()]
    if fehlend:
        sys.exit("Quellen fehlen: " + ", ".join(fehlend))
    for datei in dateien:
        titel, einleitung, inhalt = lies_quelle(STAMM / "quellen" / datei)
        (STAMM / datei).write_text(seite(datei, titel, einleitung, inhalt, startseite=datei == "index.html"), encoding="utf-8")
    for alt, ziel in WEITERLEITUNGEN.items():
        (STAMM / alt).write_text(weiterleitung(ziel), encoding="utf-8")
    # Verwaiste Links finden: jede interne Seite und jeder Anker muss existieren.
    ziele = set(dateien) | set(WEITERLEITUNGEN)
    probleme = []
    for datei in dateien:
        text = (STAMM / datei).read_text(encoding="utf-8")
        for link in re.findall(r'href="([^"#:]+\.html)(?:#([^"]*))?"', text):
            seite_, anker = link
            if seite_ not in ziele:
                probleme.append(f"{datei}: Link auf fehlende Seite {seite_}")
            elif anker and seite_ in dateien:
                zieltext = (STAMM / seite_).read_text(encoding="utf-8")
                if f'id="{anker}"' not in zieltext:
                    probleme.append(f"{datei}: Anker #{anker} fehlt in {seite_}")
        for bild in re.findall(r'src="([^"]+)"', text):
            if not bild.startswith("http") and not (STAMM / bild).exists():
                probleme.append(f"{datei}: Bild fehlt {bild}")
    print(f"{len(dateien)} Seiten, {len(WEITERLEITUNGEN)} Weiterleitungen gebaut.")
    for p in probleme:
        print("PROBLEM", p)
    return 1 if probleme else 0


if __name__ == "__main__":
    sys.exit(main())
