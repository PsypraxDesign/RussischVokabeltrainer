# Küche in Blender

Weras Küche (`module/kukhnya`) entsteht hier aus Python-Skripten; gebacken wird mit der Werkstatt des Zuges
(`../zug_blender/`, dort `LIESMICH.md` und `werkstatt.py` lesen: Koordinaten, Formen, Fallen). Ergebnis: `module/kukhnya/modell/kueche.zug`
samt `kueche_licht.webp`, geladen von `static/raum3d_modell.js` über `module/kukhnya/raum3d.js`.
Im Wohnhaus (`imHaus`, Baustelle) baut die Küche weiter die alte JS-Fassung (`kueche_moebel.js`) – die bleibt unverändert liegen.

| Teile-Skript | Inhalt | Vorlage im JS |
|---|---|---|
| `t_huelle` | Boden (Dielen), Wände, Decke, Deckenbalken, beide Fenster (Rahmen, Kreuz, Fensterbänke), Gardinen und Stangen, zwei Türen, Sockelleisten, Steckdosen | `kueche_moebel.js` Z. 14–80, 143–146 |
| `t_nordzeile` | Nordzeile mit Spüle, Becken, Wasserhahn, Schwamm, Spülmittel, Handtuch; Backofenturm (ohne Ofentür) | Z. 96–117, 160–169 |
| `t_zeilen` | Westzeile, Ostzeile, Anrichte unter dem Ostfenster, offene Regale West und Ost, Fliesenspiegel, Gschel-Teller-Rahmen, Bilderrahmen, Kräuterbündel | Z. 119–159, 242–244; `kueche_vorrat.js` Z. 122–124 (Anrichte) |
| `t_kuehlschrank` | Kühlschrank offen (Korpus, Böden, Gemüseschublade, Tür 80° offen mit Fächern), Magnete, Gemüsekiste daneben | Z. 183–211 |
| `t_insel` | Kochinsel mit Fronten, Arbeitsplatte, Kochfeld, Knebel, Dunstabzugshaube, zwei Hängelampen, Läufer | Z. 212–241 |
| `t_tisch` | Esstisch mit Tischtuch, vier Stühle, Stuhl mit Kissen für den Kater, Mülleimer, Korb | Z. 246–270; `kueche_tier.js` Z. 15–17 (Katerstuhl) |

Plan `kueche.py` ruft die Teile auf und setzt das Licht (Sonne von Osten, Himmel vor den Fenstern, Lampen). Materialien: `stoffe.py`.

Befehle (aus dem Gorod-Ordner, Git Bash; `B="/c/Program Files/Blender Foundation/Blender 4.5/blender.exe"`):

    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- t_insel --bilder <ordner>/insel.png "4.3,1.6,-0.6>4.3,0.9,-2.6" "…"  # ein Teil ansehen
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- kueche --bilder <ordner>/k.png "4.3,1.62,0.5>4.3,1.2,-4"           # alles ansehen
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- kueche --entwurf     # Entwurf backen
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- kueche               # endgültig (Minuten, nur einer zur Zeit)
    "$B" -b --factory-startup -P werkzeuge/kueche_blender/texturen.py                    # Oberflächenbilder t_*.webp

`--bilder` meldet die Dreiecke je Material, die Ausmaße und `FLIMMERN` (deckungsgleiche Flächen).

## Raum (App-Koordinaten, Meter: x Ost, y hoch, z Süd)
Innenkanten x 1,7 … 6,5, z −5,5 … 0,8, Höhe 2,7. Fenster Nord x 3,2 … 5,0 und Ost z −3,4 … −1,6 (je y 1,0 … 2,2).
Türen West z −0,3 … 0,7 (Diele), Süd x 2,1 … 3,1. Arbeitshöhe 0,92. Alle Maße: `module/kukhnya/kueche_masse.js`.
In `kueche_moebel.js` heißen `S.box(w, h, d, farbe, x, y, z)` und `k.kiste(...)`: Breite, Höhe, Tiefe, Farbe, **Mitte x, Unterkante y, Mitte z**.
`S.zyl(r, h, farbe, x, y, z, seg, rOben)` steht mit der Unterkante auf y. `S.stab(r, länge, farbe, x, y, z, achse)` liegt mittig.

## Regeln für ein Teile-Skript `t_<name>.py`
- Kopf: `from werkstatt import *` (Formen: `kiste`, `polster`, `dreh`, `zylinder`, `rohr`, `kugel`, `flaeche`, `laeufer`, `vorhang`, `rahmen` …).
  Eine Funktion `bau()` baut alles; je Gegenstand eine eigene, deutsch benannte Funktion. Keine Nebenwirkung beim Import.
- **Lage und Außenmaße wie im JS** (Tabelle oben): Klickflächen (`kueche_bau.js`, `h('…')`/`zone`) und die Dinge, die die App weiter
  zeichnet (Vorräte, Geräte, Teller), bleiben, wo sie sind. Regalbretter, Arbeitsplatten, Kühlschrankböden, Tischplatte **auf derselben
  Höhe** – sonst schweben oder versinken Vorräte. Ein Ding füllt seine Klickfläche und ragt höchstens 2 cm darüber hinaus.
  Formen dürfen schöner werden (Fasen, Profile, Füllungen, Griffe, Falten), Lage und Größe nicht.
- **In der App bleiben** (nicht bauen): Ofentür, Glut, Vera, Kater, Wanduhr, alle Vorräte, Geräte auf Insel und Regalen, Samowar, Tassen,
  Teller und Bild an der Westwand (nur Rahmen bauen, die Bildfläche selbst zeichnet die App 1–2 cm davor), Garten hinter den Fenstern.
- **Keine Lichter** im Teile-Skript (die setzt `kueche.py`). Leuchtendes (Glühbirnen, Haubenlicht, Kühlschranklicht) aus `k_lampe`/`k_kuehllicht`.
- Materialien aus `stoffe.py` (Präfix `k_`) und `werkstatt.alles()` (z. B. `stahl`, `chrom`, `messing`, `gummi`, `porzellan`, `glas`), sparsam:
  jedes ist ein Zeichenaufruf (Küche gesamt ≤ 45). Höchstens zwei eigene je Skript, angelegt in einer Funktion `_stoffe()` mit `material(…)`
  und mit Präfix des Teils (z. B. `kh_…`). Bilder gibt es nur: korn, holz, gewebe, karo, laeufer, dielen, fliese.
- **Dreiecke knapp** (Grafikkarte GT 710, Küche gesamt ≤ 70.000): kleine Kanten ohne Fase (`r=0`), Rundes mit wenigen Seiten, nichts bauen,
  was niemand sieht (Rückseiten an der Wand, Unterseiten). Budget je Teil steht im Auftrag.
- **Keine deckungsgleichen Flächen**: `FLIMMERN` muss null sein. Aufsetzen mit 2–3 mm Abstand oder hineinstecken.
- Keine Flächen mit der Rückseite nach außen: `dreh()`-Profile von unten nach oben.
- Nur die eigene Datei anlegen und ändern – `stoffe.py`, `kueche.py`, `werkstatt.py`, `backen.py` und das JS nicht anfassen.
