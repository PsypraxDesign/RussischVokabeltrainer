# Zug von innen – Blender-Werkstatt

Wände, Möbel und Kleinkram der fünf Wagen (`module/poezd`) sind Blender-Modelle. Sie werden vollständig aus Skripten gebaut
(Blender 4.5, ohne Fenster), das Licht wird vorab gerechnet („gebacken“). Die App zeigt nur noch fertige Flächen mit fertigem Licht:
schöner als vorher und trotzdem leicht genug für die GeForce GT 710.

## Dateien
- `werkstatt.py` – Materialien (`alles()`), Formen (`kiste`, `polster`, `dreh`, `rohr`, `vorhang` …), Wagenteile (`fenster`, `lampe`,
  `wand_x`, `wand_z`, `uebergang`, `aussentuer` …), Kleinkram (`teeglas`, `koffer`, `buch` …)
- `texturen.py` – kachelbare Oberflächen (Holz, Lino, Gewebe, Teppich …), gerechnet, keine fremden Bilder
- `wagen5.py` … `wagen9.py` – je ein Wagen: `bau()` und `AUGEN` (begehbare Rechtecke x1, z1, x2, z2)
- `backen.py` – baut, sortiert nie Sichtbares aus, backt das Licht, schreibt `module/poezd/modell/wagen<nr>.zug` und `wagen<nr>_licht.webp`
- In der App: `static/raum3d_modell.js` (Lader); Klickflächen, Wege, Menschen, Schilder, Landschaft bleiben in
  `module/poezd/raum3d.js` (Wagen 7, 6) und `raum3d_klassen.js` (Wagen 9, 8, 5)

## Aufrufen (Git Bash, im Gorod-Ordner)
```
B="/c/Program Files/Blender Foundation/Blender 4.5/blender.exe"
"$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- 7 --entwurf    # etwa 10 s, körnig: zum Ausprobieren
"$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- 7              # endgültig, einige Minuten (alle Kerne)
"$B" -b --factory-startup -P werkzeuge/zug_blender/texturen.py                 # nur nach Änderungen an texturen.py
node werkzeuge/raum_bilder.js poezd --port 5090 --ziel <ordner> "x,z,dreh,neig" …     # ansehen (eigener Testserver!)
node werkzeuge/raum_pruefen.js poezd --port 5090 --teil 0                      # Raster: kein Tipp darf ins Leere gehen
```
`dreh`: 0 = Blick nach Norden (−z), 1.57 = Westen, −1.57 = Osten, 3.14 = Süden. Immer nur **ein** endgültiges Backen zur Zeit.

## Regeln
- **Koordinaten wie in der App** (Meter): x Ost, y oben, z Süd. Innenraum z 0 … 3,4, Höhe 2,6; Maße in `raum3d_masse.js`.
- **Jedes Ding steht in seiner Klickfläche** (`zn`/`Z`, `hs`/`HS` im Bauplan), höchstens etwa 2 cm darüber hinaus, und füllt sie
  ungefähr aus. Kein Ding ohne Klickfläche. Wer etwas verschiebt, ändert beide Dateien.
- Schilder, Platznummern, Menschen und Landschaft zeichnet die App. Für die Nummern und Schilder glatte Stellen freihalten;
  `person(…)` gibt beim Backen nur den Schatten. Figuren sitzen mit dem Gesäß auf der Sitzhöhe der Klickfläche.
- **Budget je Wagen:** höchstens etwa 70.000 Dreiecke nach dem Aussortieren und 45 Materialien (jedes Material = ein Zeichenaufruf).
  Kleines grob (`seg`, `ringe`, `fein` klein), Großes sauber gefast.
- Keine deckungsgleichen Flächen (Flimmern): mindestens 2–3 mm Abstand oder sauber ineinander stecken.
- Eigene Farben mit `material(…)` im Wagen-Skript anlegen (Farbe hell genug: das Bild wird damit malgenommen).
- Licht kommt nur aus `sonne()`, `fenster(…)`, `lampe(…)` und `flaechenlicht(…)`; die Zahlen sind Watt.

Auch der Bahnhof (`module/vokzal`) wird mit diesem `backen.py` gebacken: Name statt Nummer, z. B. `-- halle` – Pläne und Teile in `../bahnhof_blender/`.
Für ihn gibt es `--bilder` (schnelle Ansichten ohne Backen) und in den Plänen `RASTER`, `WELT` (Himmelslicht) und `GROB` (weniger Lichtbild für große Flächen).
