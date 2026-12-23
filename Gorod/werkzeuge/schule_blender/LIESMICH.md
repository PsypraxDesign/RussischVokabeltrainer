# Schule in Blender

Das Klassenzimmer (`module/shkola`) entsteht aus Python-Skripten, gebacken mit der Werkstatt des Zuges (`../zug_blender/`: `LIESMICH.md`, `werkstatt.py`).
**Look:** russische Grundschule, 1. Klasse, sonniger Septembermorgen: warmes Creme, salbeigrüner Ölfarbensockel, Holzdielen, weiß lackierte Fenster,
grüne Wandtafel, Birnen in Kugellampen, viel Kinderwerk an den Wänden. Freundlich, gepflegt, lebendig – nicht düster.
Plan `schule.py` (setzt alles Licht), Teile `t_klassenraum` (Baukörper, Tafel, Wände) und `t_schulmoebel` (Möbel, Schulsachen), `stoffe.py`, `kit.py`
(`bild`, `schild`, `schlauch`, `gruppe`, `blatt`), `atlas.json` + `malen.js` + `bilder.js` (Bilder → `t_bilder.webp`).

    B="/c/Program Files/Blender Foundation/Blender 4.5/blender.exe"      # aus dem Gorod-Ordner, Git Bash
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- schule --bilder <datei.png> "x,y,z>x,y,z" ["…>…"]     # ansehen
    "$B" … -- schule --entwurf      # Lichtentwurf        "$B" … -- schule      # endgültig (Minuten, nur einer zur Zeit)

## Verbindliche Lagen (x Ost, y hoch, z Süd; Norden = −z = Tafelwand; Meter)
**Raum** x −4,6…4,6 · z −3,8…3,8 · Höhe 3,3. Sockel bis y 1,1.
**Nordwand:** Mitteltafel – Schreibfläche x −1,17…1,67, y 0,88…2,4775 (16:9), Ebene z −3,74; die App legt ihr Bild auf z −3,735, dahinter einfach k_tafel. Holzrahmen
rundum 5 cm; Seitentafeln (Felder `tafel_links`/`tafel_rechts`) x −2,17…−1,22 und 1,72…2,67, gleiche Höhe. Kreideleiste y 0,80…0,84, z −3,74…−3,60 über die ganze Breite mit
Kreide (weiß und bunt) bei x −0,9…−0,5 und Schwamm bei x 1,2. Tafelleuchte y 2,62 (Gehäuse z −3,3). Bilderleiste Alphabet über den Seitentafeln, wenn Platz ist.
Uhr: runder Rahmen r 0,2, Mitte (3,15 / 2,65), Zifferblatt zeichnet die App (z −3,735). Schulklingel (rot, rund, r 0,11) Mitte (3,85 / 2,55).
**Westwand:** drei Fenster, Mitten z −2,2 / 0 / 2,2, je 1,7 breit, y 0,95…2,75, Laibung 0,2 tief nach außen; Rahmen weiß, Glas und Aussicht (x −5) zeichnet die App: dort außen
nichts bauen. Fensterbank, Heizkörper darunter, zarte Gardinen seitlich, Topfpflanzen auf der Bank.
**Ostwand:** Landkarte Russlands (`karta`-Feld `karte`, 1,95 × 1,27) Mitte (y 1,95 / z −1,9); Tür z 1,95…2,95, y 0…2,15 mit Zarge und Oberlicht; dazwischen Porträts Puschkin,
Tolstoi, Gagarin (y 2,1) und Regeltafel; Stundenplan neben der Tür.
**Südwand:** Bücherschrank x −4,3…−2,5 (Höhe 2,1, tief 0,4, offen mit Buchrücken, oben Pokal/Kiste), Garderobe x −1,8…0,6 (Hakenleiste y 1,5 mit Kinderjacken, darunter Bank mit
Schuhbeuteln), Wandzeitung x 1,1…2,3 (y 1,2…2,05), Kinderbilder daneben und darüber, Zahlenreihe `zahlen` oben.
**Lehrertisch** x 2,75…4,15, z −2,75…−2,1, Platte y 0,75; darauf Globus (r 0,15) Mitte (3,9 / 1,03 / −2,45), Klassenbuch flach (3,2 / 0,757 / −2,38; 0,3 × 0,22),
Becher, Apfel. Stuhl dahinter (3,45 / −3,15). Die Lehrerin (App) steht bei (2,05 / −3,15).
**Schulbänke** (па́рта: Tisch + zwei Stühle, Blick nach Norden): Spalten x −2,7 / −0,75 / 1,25, Reihen z −0,7 / 0,7 / 2,1 = Tischmitte; Platte 1,2 × 0,5, y 0,66 (Kindermaß);
Stühle bei x ± 0,3, Tischmitte z + 0,48, Sitzhöhe 0,42, Lehne im Süden. Mittelgang x −0,15…0,65 bleibt frei (dort steht man vor der Tafel), ebenso x > 1,9.
Auf den Stühlen `KINDER` (siehe `schule.py`) sitzen Kinder der App.
**Schulsachen** auf der ersten Bank rechts (Spalte 1,25, z −0,7; Platte y 0,66), jedes gut einzeln antippbar: Schulbücher-Stapel (0,79 / −0,78), Hefte-Stapel (1,04 / −0,78),
Becher mit Bleistiften (1,22 / −0,84), Becher oder Etui mit Kulis (1,4 / −0,84), Lineal 30 cm (1,2 / −0,58), Radiergummi (1,44 / −0,6). Ranzen auf dem Boden (2,05 / −0,5), ca. 0,34 × 0,42 × 0,22.
Auf den übrigen Bänken je ein aufgeschlagenes Heft oder Buch, sparsam.
**Lampen:** Kugel r 0,15 an Stange, Mitte y 2,75, x −2,7 / 0 / 2,7, z −1,5 / 1,7.

## Wie gebaut (Abweichungen und Ergänzungen; Klickflächen in `raum3d.js` folgen dem)
- Alphabet als eine Reihe über die ganze Tafelbreite (y 2,93…3,13), Kalender Nordwand x 3,32…3,68, große Topfpflanze in der Nordwestecke, Lichtschalter z 1,75 neben der Tür.
- Klassenbuch hochkant; Kulis im offenen Etui; Vase, Apfel, Stiftebecher auf dem Lehrertisch; Hutbrett über der Garderobe (y 1,71); Raketenmodell auf dem Schrank.
- Zusammen rund 42.000 Dreiecke, 24 Materialien; in der App höchstens 79 Zeichenaufrufe.

## Regeln für die Teile-Skripte
- `bau()` baut alles, je Gegenstand eine deutsch benannte Funktion. Keine Lichter, keine Menschen, keine Scheiben. Neue Materialien nur am Ende von `stoffe.py`.
- `FLIMMERN`-Meldungen auf null; Rückseiten unsichtbar; Dreiecke sparen (GeForce GT 710): kleine Kanten `r=0`, wenige Segmente.
