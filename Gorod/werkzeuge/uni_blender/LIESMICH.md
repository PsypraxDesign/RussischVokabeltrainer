# Universität in Blender

Foyer, Hörsaal und Aufzug (`module/vysotka`) entstehen aus Python-Skripten, gebacken mit der Werkstatt des Zuges (`../zug_blender/`: `LIESMICH.md`, `werkstatt.py`).
**Look:** Lomonossow-Universität, sowjetischer Klassizismus, sonniger Wintervormittag: heller Putz, rosa Marmor, rotes Granitband, Messing, Eiche.
Fünf Pläne: `foyer`, `hoersaal` (Teile `t_hoersaal`), `etage` (Flur oben), `kabine`, `tueren` (bewegliche Blätter der linken Aufzugtür). Foyer: Plan `foyer.py` (Licht), Teile `t_foyer` (Baukörper, Treppe, Türen, Leuchter) und `t_foyer_moebel` (Möbel, Büste, Mäntel), `stoffe.py`, `kit.py`,
Schilder und Aushänge: `atlas.json` + `malen.js` + `bilder.js` (`node werkzeuge/uni_blender/bilder.js` → `t_bilder.webp`; Hörsaal: `atlas2.json` → `t_bilder2.webp`).

    B="/c/Program Files/Blender Foundation/Blender 4.5/blender.exe"      # aus dem Gorod-Ordner, Git Bash
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- foyer --bilder <datei.png> "x,y,z>x,y,z"     # ansehen
    "$B" … -- foyer      # endgültig (Foyer und Hörsaal je rund 7 Minuten, die anderen unter 2; nur einer zur Zeit)

## Verbindliche Lagen (x Ost, y hoch, z Süd; Norden = −z = Treppe; Meter)
**Halle** x −7…7 · z −5…5 · Höhe 5,2. **Säulen** x ±2,75, z −3,4 / −0,4 / 3,0. **Leuchter** (0 / −2,2) und (0 / 1,6), Ringe y 3,55 und 3,86.
**Nordwand:** Aufzüge Mitte x −5,7 / −4,1, Ruftaste x −4,9 y 1,2; Treppe x ±2,2 (12 Stufen, Podest y 1,8 ab z −8,6), Büste (0 / −9,55), Gemälde dahinter; Uhr (0 / 4,32); Hörsaaltür Mitte x 4,9 (offen, Flügel im Hörsaal).
**Westwand:** Garderobe z −3,2…1,0 (Tresen y 1,06, Raum dahinter bis x −9,6), Spiegel z 1,4…2,4. **Ostwand:** Stundenplan Mitte z −3,1, Schwarzes Brett z −0,8, Bank z 0,5…2,1, Abfalleimer z 2,5.
**Südwand:** Eingang x ±1,2, Fenster Mitte x ±4,6. **Absperrung** z 3,0; Drehkreuze x ±0,55 / ±1,45 (z 2,5…3,5, Mitte offen); Tisch der Wache x 3,4…5,4, z 2,68…3,36.

**Hörsaal** x 2,7…15 · z −12,8…−5,5 · Höhe 5,2. Tafelwand im Westen: Tafel z −10,9…−7,3 (y 1,03…2,61), Leinwand darüber, Periodensystem z −7,0…−5,7, Schrank mit Globus z −12,5…−11,35.
Rednerpult (4,35 / −7,65), Professor westlich davon; Lehrertisch x 4,0…4,7, z −11,4…−9,9. Reihen i = 0…5: x = 8,0 + 1,05·i, Boden y = 0,2·i, Bänke z −11,7…−6,9, Gänge außen. Sitzplätze: `SITZE` in `t_hoersaal.py` **und** `flaechen.py`.
**Aufzug (linke Tür, Mitte x −5,7):** Kabine x −6,45…−4,95, z −6,95…−5,4; Türblätter z −5,16…−5,11, schieben je 0,45 m in die Wand. **Etage:** Flur z −5…−2 an der Stelle des Foyers (die App zeigt
nur eines von beiden), Schildrahmen Mitte (−5,7 / 2,05 / −2,03), Schrift aus der App (2,4 × 1,12 m).

Klickflächen, Wege und Menschen stehen in `../universitet/flaechen.py`: Wer ein Ding verschiebt, ändert beides.
