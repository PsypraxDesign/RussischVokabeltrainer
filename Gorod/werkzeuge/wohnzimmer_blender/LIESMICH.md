# Wohnzimmer in Blender

Das Wohnzimmer (`module/gostinaya`) entsteht aus Python-Skripten; gebacken wird mit der Werkstatt des Zuges (`../zug_blender/`, dort
`LIESMICH.md` und `werkstatt.py` lesen). Ergebnis: `module/gostinaya/modell/wohnzimmer.zug` + `wohnzimmer_licht.webp`, geladen von
`static/raum3d_modell.js` über `module/gostinaya/raum3d.js`. Stimmung: Winterabend – Lampen, Kamin, blaue Stunde am Fenster.

| Datei | Inhalt |
|---|---|
| `wohnzimmer.py` | Plan: ruft die Teile auf, setzt das Licht |
| `t_raum.py` | Parkett, Tapete, Vertäfelung, Stuck, Fenster, Vorhänge, Heizkörper, Tür, Fotos |
| `t_fernsehwand.py` | Bücherschrank, Lowboard, Fernsehgehäuse, Matrjoschkas, Kommode mit Samowar, Palme |
| `t_sitzgruppe.py` | Teppich, Sofa, Kissen, Decke, Couchtisch, Sessel, Stehlampe, Kronleuchter |
| `t_kaminecke.py` | Kamin, Sims, Holzkorb, Kaminbesteck, Kater, Standuhr |
| `t_klavier.py` | Klavier, Hocker, Noten, Metronom |
| `stoffe.py`, `kit.py` | Materialien; Hilfsformen (Bilder auf Flächen, Schläuche, Blätter) |
| `malen.js`, `bilder.js`, `atlas.json` | gemalte Bilder (Teppich, Gemälde, Fotos, Noten) → `t_bilder.webp` |
| `texturen.py` | Oberflächen `t_*.webp` |

**Das zeichnet die App, nicht Blender** (bewegt): Fernsehbild und Sendungs-Hüllen (`raum3d_tv.js`), Flammen, Zifferblatt und Pendel der
Standuhr, Winterlandschaft vor dem Fenster (`raum3d.js`).

Befehle (Gorod-Ordner, Git Bash; `B="/c/Program Files/Blender Foundation/Blender 4.5/blender.exe"`):

    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- wohnzimmer --bilder <datei.png> "3.2,1.6,-0.5>3.2,1.3,-5"   # ansehen
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- wohnzimmer --entwurf   # Lichtentwurf (Sekunden, fleckig)
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- wohnzimmer             # endgültig (Minuten, nur einer zur Zeit)
    node werkzeuge/wohnzimmer_blender/bilder.js                                            # Bilder neu malen

Während des Backens ist das Modell schon neu, die Lichtkarte noch alt: Der Raum sieht dann in der App schwarz-fleckig aus. Ende abwarten.

## Verbindliche Lagen (App-Koordinaten in Metern: x Ost, y hoch, z Süd)
Raum x 0 … 6,4 · z −5,6 … 0 · Höhe 2,75; Vertäfelung bis y 0,92. **Wer ein Ding verschiebt, ändert Teile-Skript und Klickfläche in `raum3d.js`.**

- **West:** Fenster z −3,75 … −2,05, y 0,85 … 2,25; Vorhänge z −4,28 … −3,66 und −2,14 … −1,56; Heizkörper z −3,5 … −2,2; Klavier x bis 0,78,
  z −1,48 … −0,05, y bis 1,24; Hocker x 0,95 … 1,33, z −1,05 … −0,48; Birkenbild y 1,93, z −0,765.
- **Nord:** Bücherschrank x 0,12 … 1,62, y bis 2,15; Lowboard x 1,9 … 4,5, y bis 0,55; Fernsehgehäuse x 2,06 … 4,34, y 0,84 … 2,16 (Bildfläche der App
  2,2 × 1,24, Mitte 3,2/1,5); Hüllen x 2,44 … 3,96; Matrjoschkas x 4,02 … 4,4; Kommode x 4,85 … 5,8, y bis 0,86; Samowar x 5,03 … 5,35; Palme x 6,09, z −5,27.
- **Ost:** Kamin z −3,9 … −2,4 ab x 5,86, Öffnung z −3,6 … −2,7, y 0,1 … 0,8; Sims y 1,15; Vorplatte ab x 5,33; Holzkorb 6,08/−4,33; Besteck 6,16/−2,13;
  Standuhr x ab 6,05, z −0,95 … −0,4, y bis 2,22 (Zifferblatt y 1,8, z −0,675, r 0,17).
- **Süd:** Tür x 4,7 … 5,5; Schalter x 4,44 … 4,53, y 1,15; Fotos x 2,45 / 3,2 / 3,95, y 1,6.
- **Mitte:** Teppich x 1,7 … 4,7, z −3,87 … −1,4; Sofa x 2,1 … 4,3, z −2,05 … −1,1; Couchtisch x 2,65 … 3,75, z −3,0 … −2,45, y 0,43; Sessel Mitte 5,3/−1,45;
  Stehlampe 6,05/−1,62; Kater 5,02/−3,05; Kronleuchter 3,2/−2,55, y ab 2,17.
