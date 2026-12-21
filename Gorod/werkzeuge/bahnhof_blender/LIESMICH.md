# Bahnhof in Blender

Halle, Bahnsteig und Zug von außen (`module/vokzal`) entstehen hier aus Python-Skripten; gebacken wird mit der Werkstatt des Zuges
(`../zug_blender/`, dort `LIESMICH.md` und `werkstatt.py` lesen: Koordinaten, Formen, Fallen). Ergebnis: `module/vokzal/modell/<name>.zug`
samt `<name>_licht.webp`, geladen von `static/raum3d_modell.js`.

| Modell (Plan) | Teile-Skripte | Inhalt |
|---|---|---|
| `halle` | `t_halle`, `t_schalter`, `t_moebel` | Baukörper der Halle; Kasse und Kiosk; Bänke, Uhr, Leuchter, Pflanzen, Kleinkram |
| `bahnsteig` | `t_bahnsteig` | Bahnsteig, Dach, Fassade, Gleise, Möbel, Signal |
| `zug` | `t_wagen`, `t_lok` | Wagen 7 und 8, Lokomotive |

Befehle (aus dem Gorod-Ordner, Git Bash; `B="/c/Program Files/Blender Foundation/Blender 4.5/blender.exe"`):

    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- t_lok --bilder <ordner>/lok.png "14,1.6,-2>13,1.5,-7.75" "…"   # ansehen (≈10 s je Bild)
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- halle --entwurf        # Entwurf backen
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- halle                  # endgültig (Minuten)
    "$B" -b --factory-startup -P werkzeuge/bahnhof_blender/texturen.py                     # Oberflächenbilder t_*.webp

## Regeln für ein Teile-Skript `t_<name>.py`
- Kopf: `from werkstatt import *`, dazu `from raum` gibt es nicht – die Maße stehen in `module/vokzal/raum3d_masse.js`. Eine Funktion `bau()`
  baut alles; je Gegenstand eine eigene, deutsch benannte Funktion. Koordinaten wie in der App: x Ost, y hoch, z Süd, in Metern.
- **Lage und Außenmaße** kommen aus `module/vokzal/raum3d.js` und `raum3d_bahnsteig.js`: Dort stehen Klickflächen (`k.zone`, `k.hotspot`),
  Hindernisse und Wege, die bleiben, wie sie sind. Ein Ding füllt seine Klickfläche aus und ragt höchstens ein paar Zentimeter darüber hinaus.
- **In der App bleiben** (nicht bauen): Menschen, Tauben, alle beschrifteten Flächen (Schilder, Abfahrtstafel, Zifferblatt, Plakat, Karte,
  Wagennummern), Himmel, Stadtsilhouette. Für beschriftete Flächen nur Rahmen und Rückwand bauen: Vorderkante des Rückens mindestens 1 cm
  hinter der beschrifteten Fläche, Rahmen außen herum. Dicke und Lage der heutigen Schilder im Code nachsehen.
- **Keine Lichter** im Teile-Skript (die setzt der Plan `halle.py`/`bahnsteig.py`/`zug.py`). Lampenkörper aus `lampenglas` bauen.
- Materialien aus `stoffe.py` und `werkstatt.alles()`, sparsam: jedes ist ein Zeichenaufruf. Im Bahnhof gibt es nur diese Bilder:
  korn, holz, gewebe, leder, marmor, boden, platten, schotter – also kein Material mit `lino`, `parkett`, `teppich…`, `karo`, `netz`, `zeitung`.
- Dreiecke sind knapp (Grafikkarte GT 710): Budget einhalten, kleine Kanten ohne Fase (`r=0`), Rundes mit wenigen Seiten, nichts bauen,
  was niemand sieht. Nur Formen, die man aus Augenhöhe (1,62 m) von den begehbaren Stellen erkennt.
- **Keine deckungsgleichen Flächen**: Meldungen `FLIMMERN` müssen auf null. Aufsetzen mit 2–3 mm Abstand oder hineinstecken.
- Keine Flächen mit der Rückseite nach außen (sie sind unsichtbar): `dreh()`-Profile von unten nach oben.
