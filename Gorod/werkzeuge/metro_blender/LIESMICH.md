# Metro in Blender

Stationen, Wagen, Zugkopf, Tunnel und Rolltreppen des Moduls `module/metro` entstehen aus Python-Skripten; gebacken wird mit der Werkstatt des
Zuges (`../zug_blender/`: `LIESMICH.md`, `werkstatt.py`, `backen.py`). Die App zeichnet nur Menschen, Türen, Scheiben, Bildschirme und Bewegung.

| Datei | Inhalt |
|---|---|
| `st_<id>.py` | je eine der 13 Stationen (Farben, Pfeiler, Decke, Leuchten), Aufbau aus `station.py` |
| `station.py` | gemeinsamer Aufbau eines Jochs, Gleisbett, Bahnsteigkante; `GROESSE` (Lichtbild), `MITTEL` (Helligkeit für alle Stationen gleich) |
| `kit.py` | Bögen, Rippen, Pfeiler, Bänke, Leuchten; `entflimmern()` |
| `m_wagen`, `m_kopf`, `m_tunnel`, `m_ende` | Wagenabschnitt 4,8 m, Zugnase, Tunnelstück 6 m, Rolltreppen |
| `stoffe.py`, `texturen.py` | Materialien, gemalte Oberflächen |

Befehle (aus dem Gorod-Ordner, Git Bash; `B="/c/Program Files/Blender Foundation/Blender 4.5/blender.exe"`):

    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- st_arbat --bilder <datei.png> "x,y,z>x,y,z"   # ansehen
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- st_arbat                                      # endgültig (≈ 2 Minuten, nur einer zur Zeit)

## Lagen (x Ost, y hoch, z Süd; verbindlich, `module/metro/raum3d.js` rechnet damit)
- Gleis A z = 0, Bahnsteig z −1,5 … −16,5 auf y = 0, Pfeiler z −4,4 … −6, Mittelhalle z −6 … −12, Gleis B z = −18.
- **Alles ist um (0, −9) drehsymmetrisch (180°):** Beim Umsteigen dreht die App Besucher, Züge und Menschen, die Station bleibt.
- Ein Joch ist 6 m lang und steht zwölfmal (x −36 … 36); der Zug hat zwölf Abschnitte zu 4,8 m, Türmitten bei (i − 5,5) · 4,8.

## Regeln
- Beim Fahren stehen Besucher und Zug still, Station und Tunnel ziehen vorbei.
- Offene Flächen (Bögen, Gewölbe) nimmt `entflimmern()` aus, sonst klafft ein Spalt.
- `flaeche()` aus `station.py` nehmen, nicht aus `werkstatt.py`: Die gespiegelte Seite zeigte sonst nach unten und war in der App schwarz.
- Unter Rippen ist das Lichtbild schwarz; `backen.py` füllt den Saum (nur bei Plänen mit `MITTEL`), sonst erscheinen gestrichelte Linien.
- Neue Station: `st_<id>.py`, dazu Halt in `werkzeuge/metro/fahrt.py` (auch `NAMEN_DE`), dann `python -X utf8 werkzeuge/metro_inhalt.py`.
