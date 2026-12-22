# Café in Blender

Das Café (`module/cafe`) entsteht aus Python-Skripten; gebacken wird mit der Werkstatt des Zuges (`../zug_blender/`, dort `LIESMICH.md`
und `werkstatt.py` lesen). Zwei Modelle: `cafe` (Raum) und `speisen` (die 15 Posten der Speisekarte), Ergebnis in `module/cafe/modell/`,
geladen über `module/cafe/raum3d.js`. Stimmung: sonniger Nachmittag am Roten Platz.

| Datei | Inhalt |
|---|---|
| `cafe.py` | Plan Raum: ruft die Teile auf, setzt Sonne, Himmel, Lampen |
| `t_huelle.py` | Boden, Vertäfelung, Tapete, Fenster, Türen, Kreidetafel (Rahmen), Wandbord mit Gschel-Kanne, Uhr, Lampen, Plakate |
| `t_theke.py` | Theke mit Auslage, Kaffeemaschine, Tasse, Torte, Registrierkasse, Schrank dahinter |
| `t_moebel.py` | gedeckter Tisch, Fenstertisch, Banktische, Stühle, Lederbank, Anrichte mit Samowar, Garderobe, Schirme, Pflanze |
| `speisen_formen.py` | Formen aller Speisen und Getränke, auch für die Auslage |
| `speisen.py` | Plan Speisen: Posten i steht bei x = i · 0,6, z = 0, y = 0,78 |
| `stoffe.py`, `kit.py` | Materialien (c_* Raum, s_* Speisen); Hilfsformen |
| `malen.js`, `bilder.js`, `atlas.json` | gemalte Bilder (Plakate, Gschel-Muster, Tellerrand, Zeitung) → `t_bilder.webp` |
| `texturen.py` | Oberflächen `t_*.webp` |

**Das zeichnet die App, nicht Blender:** Kellnerin und Gast, Kreideschrift mit Preisen (aus `inhalt.json`), Zifferblatt, Aussicht.
`raum3d_speisen.js` schneidet `speisen` nach den Plätzen auseinander und stellt das Bestellte auf den Tisch (Aktion `auftischen`/`abraeumen`
aus `static/bausteine/dialog.js`). Neues Gericht: Form in `speisen_formen.py`, an `ALLE` **und** an `SPEISEN` in `raum3d_speisen.js` anhängen
(gleiche Reihenfolge), Posten in `inhalt.json`, `speisen` neu backen.

Befehle (Gorod-Ordner, Git Bash; `B="/c/Program Files/Blender Foundation/Blender 4.5/blender.exe"`):

    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- cafe --bilder <datei.png> "3.3,1.6,-0.7>3.3,1.25,-5"   # ansehen
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- cafe --entwurf      # Lichtentwurf (Sekunden, fleckig)
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- cafe                # endgültig (Minuten, nur einer zur Zeit)
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- speisen
    node werkzeuge/cafe_blender/bilder.js                                               # Bilder neu malen

Einzelne Teile (`t_huelle` gibt es auch in Küche und Bad) nur mit `WERKSTATT=cafe_blender` davor aufrufen.
Während des Backens ist das Modell schon neu, die Lichtkarte noch alt: Der Raum sieht dann in der App schwarz-fleckig aus. Ende abwarten.

## Verbindliche Lagen (App-Koordinaten in Metern: x Ost, y hoch, z Süd)
Raum x 0 … 7,2 · z −6 … 0 · Höhe 3,1; Vertäfelung bis y 1,0. **Wer ein Ding verschiebt, ändert Teile-Skript und Klickfläche in `raum3d.js`.**

- **Nord:** Kreidetafel x 0,55 … 2,09, y 1,13 … 2,53 (Schreibfläche der App 1,4 × 1,26, Mitte 1,32/1,83); Wandbord x 2,9 … 5,15, Oberkante y 2,0
  (Kanne 3,25, Marmeladen 3,66 … 3,94, Teller 4,24/4,5, Gläser 4,74 … 5,04); Uhr 5,78/2,32; Küchentür x 6,2 … 6,98; Schrank x 2,3 … 5,8, y 0,92, z bis −5,6;
  Pflanze 0,42/−5,45.
- **Theke:** x 1,95 … 5,85, z −4,75 … −4,15, Höhe 1,06; Auslage x 2,95 … 4,75, y 0,34 … 0,93; Kaffeemaschine x 2,08 … 2,78; Tasse 2,98/−4,36;
  Torte 4,55/−4,47; Kasse x 5,08 … 5,52. Kellnerin 3,75/−5,2. Lampen x 2,8 / 3,75 / 4,6, z −4,45, y 2,2.
- **Gedeckter Tisch:** 3,3/−2,25, r 0,6, y 0,76; Teller 3,3/−1,92, Gabel und Serviette links, Messer und Löffel rechts, Vase 3,32/−2,38, Zuckerdose 3,1/−2,45;
  Stühle x 2,5 und 4,1. Bestelltes: Getränk 3,62/−2,14, Essen auf dem Teller, Butter 3,02/−2,17, Marmelade 3,13/−2,27. Lampe darüber y 2,12.
- **West:** Fenster z −4,6 … −2,1, y 0,72 … 2,5; Geranien z −3,62/−3,08; Ladentür z −1,45 … −0,55; Fußmatte davor; Schirmständer 0,27/−1,8; Fenstertisch 1,12/−3,3, r 0,42.
- **Ost:** Lederbank x ab 6,58, z −4,75 … −0,55; Tische 6,05/−3,6 und 6,05/−1,75; Gast 6,78/−3,6; Plakate z −4,5 / −3,35 / −1,4, y 1,95; Wandlampen z −3,92 / −2,4 / −0,7.
- **Süd:** Anrichte x 2,3 … 3,9, y 0,9, z bis −0,42 (Samowar 3,1, Kringel 2,62, Gläser 3,46, Gebäck 3,72); Plakat МОСКВА 3,1/1,95; Garderobe 5,6/−0,42.
