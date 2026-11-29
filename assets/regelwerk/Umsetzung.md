# Regelwerk 0.1 – Implementierungsstand

Auftrag: [#195](https://github.com/OliverKoh/AncientLords/issues/195). Stand 29.11.2026, Singleplayer-Umsetzung zur fachlichen Abnahme. Prüfung und Bearbeitung erfolgen ohne Desktopübernahme. Verbindliche Ergebnisse stehen in den unten genannten Protokollen.

## Quellen und Vorrang

Die vier Originaldateien in diesem Ordner bleiben unverändert. Teil III konkretisiert Teil II, Teil II ersetzt ältere Kampfwerte. Der JSON-Katalog liefert 32 Bäume, 352 Talente und 72 Standardfähigkeiten. [Wiki-Regelwerk und Katalog](https://oliverkoh.github.io/AncientLords-Wiki/regelwerk.html); genauer Veröffentlichungscommit in `Pruefungen/Regelwerk/Wiki-Publikation.json`.

## Architektur

- `Heldenregeln` und `Trefferregeln`: Klassenbasis, Attributpaare, Erfahrung, Erschöpfung, zentrale Trefferreihenfolge.
- `Talentkatalog`: unveränderte Definitionen und Zulässigkeit der Talentwahl. `Talenteffekte` liest explizite numerische Zuordnungen der passiven Definitionen.
- `Faehigkeitsprogramme`: explizite Programme für alle 184 aktiven Definitionen; eine vorhandene Zuordnung allein beweist noch keine vollständig implementierte Spezialmechanik.
- `FlusstalTalententwicklung`, `FlusstalTalentwerte`, `FlusstalWirkungswerte`: autonome Auswahl, Ausbildung, Wirkungsberechnung.
- `FlusstalFaehigkeiten`, `FlusstalRegelflaechen`, `FlusstalSchutzwirkungen`: Ressourcen, Cast/GCD/CD, zeitliche Zustände, Kontroll-DR, Flächen und Schutz.
- `FlusstalRegelkampf`, `FlusstalFurcht`: individuelle Bedrohung, Heilbedrohung, Gefahrenbewertung und nachvollziehbare Gründe.
- `FlusstalBegleiter`, `FlusstalWerkstatt`, `FlusstalWiederbelebung`: Tier-/Konstruktzustände, Nachkauf/Reparatur, Grabsteinrückkehr.
- `FlusstalRegelportrait`, `Talenticons`: fünf Portraitseiten mit echten Werten, Eigenschaften, aktiven Fähigkeiten, Talentbäumen und wirkungsbezogenen Symbolen.
- Neue Zustände liegen in den vorhandenen Figuren-Speicherdaten; Flächen werden im Partiestand mitgeführt. Referenzen zwischen neuen Zuständen verwenden gespeicherte IDs. Begleiter besitzen eine eigene Liste im vorhandenen Figuren-Speicherkatalog.

## Arbeitswerte und sichtbare Entwicklungsvarianten

Waffen-Min/Max-Spannen und Fernwaffenintervalle sind in `Resources/Waffenprofile.json` als vorläufige Profile gekennzeichnet; die Unterlagen geben dafür noch keinen vollständigen Gegenstandskatalog vor. Neue Priester-/Hüter-/Paladin-Klassen verwenden vorhandene Modelle. Der Tierhort nutzt vorläufig das vorhandene Jägerhallenmodell. Konstrukte besitzen einfache prozedurale Modelle. Neue Originalgrafiken oder kostenpflichtige Generierung wurden nicht angefordert.

Noch unbestätigte Detailwerte werden nicht als endgültiges Balancing ausgegeben: Dauer des Todesereignis-Gefahrenbonus derzeit 10 Sekunden, höherstufig ab +3, Überzahl anhand lebender Figuren in 18 Metern, Kampfmarkierung fünf Sekunden. Die Startverteilung verwendet 70/20/10 Prozent Klassenstil/ausgeglichen/ungewöhnlich und abnehmende Gewichte bereits belegter Attribute. Innerhalb der 30 Punkte wird bis zu mindestens 30 Prozent der Klassenbasis-LP umverteilt, ohne zusätzliche Punkte; 1000 Verteilungen pro Klasse geprüft. Höhlen geben vorläufig 20 × Bewohner-Gefahrenklasse EP. Ansturm verwendet zweifaches Lauftempo und bricht bei unerreichbarem Ziel nach spätestens acht Sekunden ab. Neue Originalmodelle, sichtbare Rüstungsteile und hochwertige individuelle Fähigkeitseffekte bleiben Grafikaufbau; die Talentsymbole sind funktionale Laufzeitsymbole.

## Prüfungen

Die Hintergrundbrücke `Temp/Regelwerk-Test.request` startet `RegelwerkSpieltest`. Sie prüft im echten Flusstal-Spiel die Kataloggrenzen, acht Klassen, Talentwahl, XP, Ressourcen, zentrale Trefferauflösung, Castabbruch, Kontroll-DR und verzögerte periodische Wirkung. Screenshots entstehen direkt aus Unity, ohne Maus-/Tastatursteuerung. Resultate: `Pruefungen/Regelwerk/Spieltest.txt`, Portrait-0 bis Portrait-3.png.

Die finale Regelprobe besteht mit 319 Einzelprüfungen und umfasst Katalog-/Zulässigkeitsprüfungen aller 184 aktiven Definitionen und gezielte Verhaltensprüfungen für die gemeinsamen Systeme und Sondermechaniken. Die genaue Zahl steht im Prüfbericht. Das ist kein erschöpfender Verhaltenstest jeder Kombination aller 424 Definitionen. 162 passive Modifikatorschlüssel besitzen Laufzeitverwendungen; der statische Abgleich allein ersetzt keinen Verhaltenstest. Während der Entwicklung gefundene Fehler, unter anderem Startwaffen-NEED, getrennte Schildpools, Kanalgeschosse und pfadgebundener Ansturm, wurden korrigiert und nachgeprüft.

## Ergänzungen während des Abgleichs

`FlusstalSpezialwirkungen` ergänzt bedingte Angriffe, Kettenheilung, Reinigung/Entzaubern und Schadenstypen. Aktive Einzelzielgeschosse nutzen die bestehende sichtbare Projektilsimulation; verzögerte Meteor-/Sprengladungs-/Fallenwirkungen und ihre Rohwerte sind gespeichert. HoTs erhalten natürliche Endimpulse und Reinigung, keine Endheilung beim vorzeitigen Entfernen. Begleiter können zur Abrichtung geführt und außerhalb Kampf wiederbelebt werden; Ballisten schießen echte Geschosse. Eigene Befehlseffekte lenken Tier und Konstrukte.

`FlusstalAusruestung` ergänzt 13 Plätze, zwei Ringe, Waffen-/Nebenhand, Rüstungsklassen, Mindeststufen und Gegenstandsattributwerte. Alte Gegenstände erhalten eine eindeutige Zuordnung, vorhandene Startwaffen/-schilde werden als Ausrüstung erfasst. Daten ohne explizite Gegenstandswerte behalten ihre bisherigen Arbeitswerte. Umspezialisierung entfernt den alten Spezialbaum und verteilt die erstatteten Punkte legal; allgemeine Talente bleiben erhalten.

Die offenen Wirtschafts-/EP-Zahlen sind konfigurierbare Arbeitswerte in `FlusstalSpielregeln`: erstes Betreten eines Kartenfelds außerhalb des Startfelds 20 EP, höchstens ein Grundlagentraining pro Spieltag mit 10 EP bis Stufe 5, Umschulungsprüfung frühestens alle drei Spieltage bei tatsächlich fehlender Tank-/Heilerrolle und Überbesetzung der bisherigen Rolle; Kosten 100 + 20 × Stufe, Dauer 60 Sekunden. Kein automatischer Wechsel nach jedem Kampf. Tierbindung wächst vorläufig um einen Punkt je positiver EP-Gutschrift des Besitzers, modifiziert durch Bindungstalente, maximal 100. Diese Werte sind keine nachträglich behaupteten Festlegungen Olivers.

Altstände vor Regelversion 1 behalten Stufe (bis 30), Gegenstände und Identität. Ihre natürlichen Attribute werden bei abweichendem Budget proportional und deterministisch auf 30 + 4 × (Stufe − 1), Einzelgrenze 50, überführt; Erfahrung wird mindestens auf die neue Startschwelle der erhaltenen Stufe gesetzt. Neue Attribute, Talente, Ressourcen und Eigenschaften werden danach gespeichert. Die Migration und ihre Wiederholungsfreiheit sind Teil der Regelprobe.

## Ergebnis des Regelumbaus

Acht Klassen und 24 Spezialisierungen, Stufe 30, vier natürliche Punkte und ein Talentpunkt je Stufe. Die ersten fünf Punkte gehen allgemein, Ausbildung ab 5, Spezialtalente ab 6, Standards auf 10/20/30 mit Nachholung. AP/MP/BT, Erschöpfungsstufen, Ruhebedingungen, sechs Schadensarten, Positionswinkel, Rüstung/Resistenz/Block/Absorption und tatsächliche Werteblasen sind im Kampf angeschlossen. Kritische Treffer umgehen nur die vollständige nichtkritische Abwehr. Flächen prüfen ihre Ziele pro Impuls erneut, treffen keine Freunde und teilen ab mehr als fünf Zielen ihr Budget.

Cast-/Kanalunterbrechung, Ressourcen und GCD/CD, sichtbare Geschosse, Kettenheilung, Reinigung, Entzaubern, Markierungen, Kontroll-DR, Provokation und eigene Bedrohungstabellen sind integriert. Kanäle starten nach vollständigem Intervall und enden bei Tod/Abbruch; Ansturm läuft über einen begehbaren Pfad und betäubt bei Ankunft. Tierabrichtung bezahlt einmalig 15 Gold und wartet 45 Sekunden; normale Tierwiederbelebung benötigt acht Sekunden und 30 AP. Sprengfässer detonieren nach drei Sekunden und verwenden Belagerungsschaden an Gebäuden.

Heilpriorität berücksichtigt fehlende LP, Rolle, Bedrohung, HoTs und Persönlichkeit. Wirksame Heilung zählt zur Kampfteilnahme, Überheilung nicht. Gruppen teilen einen Pool von 125 Prozent, anschließend gelten persönliche Stufen-/Lernfaktoren. Gruppen bilden sich freiwillig und marschieren mit Tank vorne; Gefahrengedächtnis und verbindlicher Rückzug verhindern Pendeln. Individuelle Gründe, Anführer, Rollen und aktuelle Absprache bleiben sichtbar.

## Heldenportrait

Fünf Seiten: Übersicht, Fähigkeiten, Talentbaum, Kampf und Logbuch. Übersicht mit Persönlichkeit, Handlung, tatsächlicher Gruppe, elf Attributen, allen 13 Ausrüstungsplätzen und Gepäck. Fähigkeitenblatt mit 0–3 Eigenschaften, 19 Ableitungen, Ressourcen und paginierten erlernten Fähigkeiten. Allgemeiner und gewählter Spezialbaum zeigen Ebenenpunkte, Ränge und gesperrte Talente. Dynamische Symbole und scrollbare Detailtexte zeigen Originalwirkung, Kosten, Ziele, Ausführung, CD und Voraussetzungen. Die Kampfseite erklärt tatsächliche Schutz-/Waffenwerte und letzten Treffer. Screenshots: Portrait-0 bis Portrait-3 sowie Portrait-Talentdetail.png. Ein zusätzlich gemalter Kampfbildschirm ist nicht nötig.

## Breite Prüfungen

| Nachweis unter `Pruefungen/` | Ergebnis |
|---|---|
| Regelwerk/Spieltest.txt | Katalog, acht Klassen, echte XP-Aufstiege, Ressourcen, Spezialfälle, Abrichtung/Tierwiederbelebung, Training, Ausrüstung, Migration und vollständiger Regel-Speicherstand. |
| Regelwerk/Autonome-Simulation.txt | Drei simulierte Minuten, acht autonome Klassen, Fähigkeitenwahl/-kosten, Laden nach 90 Sekunden, gültige Ressourcen und eindeutige IDs. Begleiter entstanden hier nicht; sie sind separat gezielt geprüft. |
| Heldenleben/Spieltest.txt | Einladung, Fünfergruppe, Sammeln/Marsch/Kohäsion/Tankvorhut, Rückzug ohne Pendeln, Erkundung, Wege, Kopfanker und Speicherung. |
| Alltag/Spieltest.txt | Materiallieferung, Zugänge, Innenraumschutz, Zielwechsel, Magierrückzug, Wolf-/Zombiebewegung und invertiertes Rechtsziehen. |
| Kampf/Spieltest.txt | Rüstung/Resistenz/Krit, sechs Werteblasen, P-Schalter, Heilung, Rudelabwägung und Pfeilaufprall. |
| Loot/Spieltest.txt | Tabellenintervalle, Gold, Einmaligkeit, Klassen/Plätze, Tränke, NEED und Laden. |
| Menue-Spielstaende/Spieltest.txt | Start, Pause über zehn Frames, Laden aus Partie/Hauptmenü, Löschen und beschädigte Datei. |
| Menue-Spielstaende/vergleich.py | Vollständiger JSON-Vergleich: null Abweichungen nach beiden Ladewegen. |
| Menue-Spielstaende/Windows-Build.txt | Windows-Development-Build erfolgreich, 0 Fehler, 462 Warnungen. 459 Meldungen betreffen fehlende Skripte in ungenutzten mitgelieferten Photon/Fusion-Statistik-Prefabs (153 verschiedene Meldungen, dreifach ausgegeben); zusätzlich zwei veraltete Unity-Aufrufe und ein ungenutztes vorhandenes Feld. Details: Regelwerk/Build-Warnungen.txt. |

Der vollständige Board-Abgleich steht in `Pruefungen/Regelwerk/Board-Abgleich.md`. Getestete Umsetzung erhält **In Prüfung**, bestehende Abnahmen bleiben erhalten. Multiplayer, göttliche Visionen, weitere Forschungs-/Wirtschaftssysteme und andere Zukunftsthemen werden nicht durch diesen Singleplayer-Auftrag als erledigt ausgegeben. Die fachliche Abnahme bleibt bei Oliver gemäß `AGENTS.md`.
