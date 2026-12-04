# Ancient Lords Wiki

Anleitung und Regelwerk zu Ancient Lords, veröffentlicht über GitHub Pages:
https://oliverkoh.github.io/AncientLords-Wiki/

## Seiten bearbeiten

1. Inhalt in `quellen/<seite>.html` ändern. Jede Quelle beginnt mit `titel:` und `einleitung:`, danach `---` und der HTML-Inhalt.
2. `python3 werkzeuge/baue.py` ausführen. Das Skript erzeugt die Seiten mit einheitlicher Navigation, legt Weiterleitungen für frühere Seiten an und meldet fehlende Seiten, Anker und Bilder.
3. Erzeugte Seiten und Quellen gemeinsam committen.

Neue Seiten werden in `NAVIGATION` in `werkzeuge/baue.py` eingetragen.

## Kennzeichnung

Jeder Abschnitt trägt eine Kennzeichnung: **Im Spiel** (umgesetzt), **Geplant** (beschlossen) oder **Konzept** (Idee).

## Bilder aus dem Spiel

Im Unity-Editor *Ancient Lords → Neuaufbau → Wiki-Bilder rendern* ausführen. Die Bilder landen in `Spiel/Temp/WikiBilder` des Spiel-Repositorys und werden zugeschnitten als JPG unter `assets/img/spiel/` abgelegt.
