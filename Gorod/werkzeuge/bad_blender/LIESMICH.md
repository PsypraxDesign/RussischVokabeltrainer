# Bad in Blender

Das Bad im Wohnhaus (`module/vannaya`, ва́нная) entsteht hier aus Python-Skripten; gebacken wird mit der Werkstatt des Zuges
(`../zug_blender/`, dort `LIESMICH.md` und `werkstatt.py` lesen: Koordinaten, Formen, Fallen). Ergebnis: `module/vannaya/modell/bad.zug`
samt `bad_licht.webp`, geladen von `module/vannaya/raum3d.js`, das nur Klickflächen und Wege meldet. **Alles Sichtbare kommt aus Blender.**
Vorbild für Aufbau und Regeln: `../kueche_blender/` (Küche).

Befehle (aus dem Gorod-Ordner, Git Bash; `B="/c/Program Files/Blender Foundation/Blender 4.5/blender.exe"`):

    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- t_wanne --bilder <ordner>/w.png "1.9,1.6,-0.4>0.9,0.5,-3"   # ein Teil ansehen
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- bad --bilder <ordner>/b.png "1.9,1.62,-0.2>1.9,1.1,-3.4"       # alles ansehen
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- bad --entwurf     # Entwurf backen
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- bad               # endgültig (Minuten, nur einer zur Zeit)
    "$B" -b --factory-startup -P werkzeuge/bad_blender/texturen.py                    # Oberflächenbilder t_*.webp

`t_huelle` heißt in der Küche genauso: dafür `WERKSTATT=bad_blender "$B" … -- t_huelle …`, sonst baut `backen.py` die Küchen-Hülle.

`--bilder` meldet Dreiecke je Material, Ausmaße und `FLIMMERN` (deckungsgleiche Flächen). Blickangabe `"x,y,z>x,y,z"` = Auge > Ziel.

## Raum (App-Koordinaten, Meter: x Ost, y hoch, z Süd)
Innenkanten **x 0 … 3,8, z −3,4 … 0, Höhe 2,6**. Wandfliesen ringsum vom Boden bis **y 1,5** (in der Dusche bis 2,1), darüber Putz.
Fenster (Milchglas) **Nord über der Wanne x 0,45 … 1,45, y 1,35 … 2,15**, Laibung 0,2 tief. Tür **Süd x 2,6 … 3,4**, Höhe 2,05, geschlossen.

| Teile-Skript | Inhalt (Budget Dreiecke) | Lage |
|---|---|---|
| `t_huelle` | Boden, Wände mit Fliesen und Bordüre, Decke, Fenster mit Milchglas, Fensterbank mit Blumentopf, Tür mit Zarge und Klinke, Deckenleuchte, Lüftungsgitter, Steckdose (6.000) | s. u. |
| `t_wanne` | Einbauwanne mit gefliester Schürze, Wannenarmatur mit Handbrause, Wannenbrett mit Shampoo, Duschgel, Waschlappen; Badeente; Badematte (8.000) | Nordwand West |
| `t_dusche` | Walk-in-Dusche mit Glaswand, Kopfbrause, Thermostat, Handbrause; Handtuchheizkörper mit zwei Handtüchern (6.000) | Nordostecke, Nordwand Mitte |
| `t_waschtisch` | Doppelwaschtisch (Unterschrank, Platte, zwei Becken, zwei Armaturen), Spiegel, Lichtleiste, Glasablage, Handtuchhaken mit Handtuch, Föhnhalter mit Föhn, Badematte (8.000) | Ostwand |
| `t_kosmetik` | alles Kleine auf Waschtisch und Ablage: Zahnbürsten, Zahnpasta, Seife, Rasierer, Rasierschaum, Rasierwasser, Deo, Kamm, Haarbürste, Parfüm, Creme, Lippenstift, Wimperntusche, Kosmetiktasche, Schere, Wattepads (9.000) | Ostwand |
| `t_westwand` | WC mit Spülkasten, Papierhalter mit Rolle, WC-Bürste; Waschmaschine mit Waschpulver; Wandregal mit Handtuchstapel; Wäschekorb; Bademantel am Haken; Hausschuhe; Waage; Mülleimer (8.000) | Westwand, Südwand, Boden |

## Lagen (verbindlich – die Klickflächen in `raum3d.js` hängen daran)
Angaben „x a…b, y c…d, z e…f“ = Außenmaße des Dings. Ein Ding füllt seine Fläche und ragt höchstens 2 cm darüber hinaus.

**t_huelle**
- Boden y 0 (`b_bodenfliese`), Decke y 2,6 (`b_decke`). Wände: unten `b_wandfliese` bis 1,5 (Dusche x 2,75 … 3,8, z −3,4 … −2,4: bis 2,1),
  darauf eine Bordüre 4 cm (`b_borte`, 1 cm vorstehend), darüber `b_wand`.
- Fenster: Rahmen `b_lack`, Scheibe `b_milchglas` (leuchtet), Fensterbank y 1,33 … 1,36, x 0,4 … 1,5, z −3,4 … −3,22 (gefliest oder Stein),
  darauf Blumentopf mit Grünpflanze bei x 1,3, z −3,3 (x 1,22 … 1,38, y 1,36 … 1,7).
- Tür Süd: Zarge, Türblatt mit zwei Füllungen, Klinke an der Westseite (x 2,7, y 1,05), Innenseite bei z −0,03.
- Deckenleuchte rund (Durchmesser 0,42) bei x 1,9, z −1,7, Unterseite y 2,52, Glas aus `b_lampe`.
- Lüftungsgitter an der Nordwand x 2,15 … 2,45, y 2,25 … 2,45. Steckdose an der Ostwand neben dem Spiegel: x 3,79 … 3,8, y 1,1 … 1,18, z −0,38 … −0,3.

**t_wanne**
- Wanne x 0 … 1,7, z −3,4 … −2,65, Rand oben y 0,58, Rand 8 cm breit, Innenbecken gerundet (Boden y 0,12), Schürze vorn gefliest (`b_wandfliese`).
- Armatur an der Nordwand: x 0,75 … 0,95, y 0,7 … 0,85, z −3,4 … −3,28; Handbrause in Halter an der Wand x 0,4 … 0,55, y 1,05 … 1,35, Schlauch dazwischen.
- Wannenbrett quer über die Wanne x 1,1 … 1,35, y 0,59 … 0,62, z −3,38 … −2,67 (`b_eiche`); darauf: Shampoo (Flasche) x 1,17 … 1,27, y 0,62 … 0,84,
  z −3,27 … −3,17; Duschgel (Tube stehend, Kappe unten) x 1,17 … 1,27, y 0,62 … 0,82, z −3,12 … −3,02; Waschlappen/Badeschwamm
  (моча́лка, gefaltet, `b_frottee_rosa` oder Schwamm) x 1,12 … 1,32, y 0,62 … 0,68, z −2,95 … −2,78.
- Badeente (gelb, Schnabel orange) auf dem Wannenrand x 0,25 … 0,36, y 0,58 … 0,68, z −2,73 … −2,65.
- Badematte vor der Wanne x 0,35 … 1,25, y 0 … 0,012, z −2,6 … −2,05 (`b_frottee_blau`).

**t_dusche**
- Duschtasse flach x 2,75 … 3,8, y 0 … 0,05, z −3,4 … −2,4 (`b_keramik`), Ablauf in der Mitte. Glaswand x 2,74 … 2,76, y 0,05 … 2,0,
  z −3,4 … −2,55 (`b_duschglas`), Chromprofil an der Wand, Haltestange von der Oberkante zur Nordwand.
- Kopfbrause rund (Ø 0,25) an Wandarm von der Ostwand: Mitte x 3,35, y 2,08, z −2,95. Thermostat an der Ostwand x 3,72 … 3,8, y 1,0 … 1,12,
  z −3,1 … −2,8; Brausestange x 3,76 … 3,8, y 1,15 … 1,9, z −2,62 … −2,58 mit Handbrause. Ablage (Nische oder Eckkorb) Nordostecke y 1,2 … 1,25
  mit zwei Flaschen (Shampoo für ihn, dunkelblau).
- Handtuchheizkörper an der Nordwand x 1,85 … 2,55, y 0,3 … 1,4, z −3,4 … −3,3 (weiß lackierte Rohre, `b_lack`); darüber gehängt zwei
  Handtücher x 1,9 … 2,5, y 0,7 … 1,3, z −3,34 … −3,24 (`b_frottee_blau` und `b_frottee_weiss`, weich gefaltet).

**t_waschtisch**
- Unterschrank x 3,27 … 3,8, y 0,12 … 0,82, z −2,35 … −0,45 (wandhängend, `b_eiche`), zwei Fächer mit Griffmulden. Platte y 0,82 … 0,86,
  x 3,25 … 3,8, z −2,35 … −0,45 (`b_stein`).
- Zwei Einbaubecken (`b_keramik`, oval 0,42 × 0,36, eingelassen) mit Mitte x 3,5 und z −1,85 bzw. −0,95. Armaturen (Einhebel, `chrom`)
  hinter den Becken bei x 3,72, z −1,85 bzw. −0,95: x 3,66 … 3,78, y 0,86 … 1,08.
- Spiegel x 3,78 … 3,8, y 1,05 … 1,85, z −2,25 … −0,55 (`b_spiegel`, schmaler Rahmen erlaubt); Lichtleiste darüber x 3,7 … 3,8, y 1,88 … 1,94,
  z −2,15 … −0,65 (`b_lampe` unten). Glasablage unter dem Spiegel x 3,66 … 3,8, y 0,98 … 1,0, z −2,1 … −0,7 (`glas`, Chromhalter).
- Handtuchhaken an der Ostwand südlich des Waschtischs: Handtuch hängend x 3,7 … 3,8, y 0,85 … 1,45, z −0,4 … −0,2 (`b_frottee_rosa`).
- Föhnhalter an der Ostwand über dem Handtuch: Föhn (фен) im Halter x 3,62 … 3,8, y 1,5 … 1,78, z −0,4 … −0,2, Kabel zur Steckdose.
- Badematte vor dem Waschtisch x 2,75 … 3,2, y 0 … 0,012, z −2,0 … −0,8 (`b_frottee_weiss` oder `b_frottee_blau`).

**t_kosmetik** (Platte oben bei y 0,86, Glasablage oben bei y 1,0; Becken frei lassen: z −2,05 … −1,65 und −1,15 … −0,75 bei x 3,3 … 3,7)
- *Mitte* (z −1,65 … −1,15): Zahnputzbecher mit zwei Zahnbürsten (blau, rosa) x 3,56 … 3,68, y 0,86 … 1,06, z −1,56 … −1,44;
  Zahnpastatube liegend x 3,3 … 3,48, y 0,86 … 0,9, z −1,5 … −1,44; Seifenschale mit Seifenstück x 3,55 … 3,69, y 0,86 … 0,9, z −1,32 … −1,22.
- *Er* (Nordende z −2,35 … −2,05 und Ablage Nord): Elektrorasierer in Ladeständer x 3,5 … 3,58, y 0,86 … 1,03, z −2,24 … −2,16;
  Rasierschaumdose x 3,64 … 3,72, y 0,86 … 1,04, z −2,32 … −2,24; Kamm liegend x 3,3 … 3,45, y 0,86 … 0,875, z −2,24 … −2,2;
  auf der Ablage: Rasierwasser/Eau de Cologne (одеколо́н, eckige Glasflasche) x 3,7 … 3,78, y 1,0 … 1,14, z −1,98 … −1,92;
  Deo (Spraydose) x 3,7 … 3,78, y 1,0 … 1,15, z −1,82 … −1,76.
- *Sie* (Südende z −0,75 … −0,45 und Ablage Süd): Kosmetiktasche x 3,3 … 3,5, y 0,86 … 0,98, z −0,7 … −0,5; Haarbürste liegend x 3,55 … 3,77,
  y 0,86 … 0,9, z −0,64 … −0,56; auf der Ablage: Parfüm (runder Flakon) x 3,7 … 3,78, y 1,0 … 1,12, z −0,98 … −0,92; Cremetiegel
  x 3,7 … 3,78, y 1,0 … 1,05, z −1,12 … −1,04; Lippenstift x 3,72 … 3,76, y 1,0 … 1,07, z −0,82 … −0,79; Wimperntusche x 3,72 … 3,76,
  y 1,0 … 1,12, z −0,76 … −0,73.
- *Ablage Mitte*: Schere liegend x 3,69 … 3,79, y 1,0 … 1,01, z −1,4 … −1,3; Glas mit Wattepads x 3,7 … 3,78, y 1,0 … 1,1, z −1,6 … −1,52.

**t_westwand**
- WC (Stand-WC mit Spülkasten, Deckel offen, Brille, `b_keramik`) x 0 … 0,68, y 0 … 0,82, z −1,95 … −1,55. Papierhalter mit Rolle an der Westwand
  x 0 … 0,14, y 0,62 … 0,8, z −1,4 … −1,2. WC-Bürste im Halter x 0,08 … 0,2, y 0 … 0,4, z −1,12 … −1,0.
- Waschmaschine (Frontlader, Bullauge, Bedienblende) x 0 … 0,6, y 0 … 0,85, z −0,62 … −0,02; darauf Waschpulver (Karton, bunt)
  x 0,15 … 0,35, y 0,85 … 1,1, z −0,45 … −0,3.
- Wandregal über der Waschmaschine x 0 … 0,32, y 1,45 … 1,85, z −0,62 … −0,08 (`b_eiche`, zwei Böden) mit gestapelten Handtüchern
  x 0,02 … 0,3, y 1,47 … 1,62 und 1,67 … 1,8, z −0,55 … −0,15.
- Wäschekorb x 0,8 … 1,2, y 0 … 0,55, z −0,42 … −0,02 (`b_korb`, Deckel). Bademantel am Haken an der Südwand x 1,45 … 1,85, y 0,75 … 1,75,
  z −0,14 … 0 (`b_frottee_weiss`, mit Gürtel). Waage x 1,95 … 2,27, y 0 … 0,05, z −0,42 … −0,12.
- Hausschuhe (ein Paar, `b_frottee_rosa`) auf der Badematte vor dem Waschtisch x 2,85 … 3,07, y 0 … 0,08, z −1,47 … −1,2.
- Mülleimer (Treteimer, Chrom) x 3,5 … 3,75, y 0 … 0,35, z −0,38 … −0,12.

## Regeln für ein Teile-Skript `t_<name>.py`
- Kopf: `from werkstatt import *` (Formen: `kiste`, `polster`, `dreh`, `zylinder`, `rohr`, `kugel`, `flaeche`, `laeufer`, `vorhang`, `rahmen` …).
  Eine Funktion `bau()` baut alles; je Gegenstand eine eigene, deutsch benannte Funktion. Keine Nebenwirkung beim Import.
- Lagen und Außenmaße **genau wie oben**; Formen dürfen so schön werden, wie das Budget erlaubt (Fasen, Profile, Füllungen, Falten,
  Etiketten als farbige Streifen). Kleines darf nicht schweben und nicht versinken: Böden der Dinge genau auf der Platte (+1–2 mm).
- **Keine Lichter** im Teile-Skript (die setzt `bad.py`). Leuchtendes aus `b_lampe` / `b_milchglas`.
- Materialien aus `stoffe.py` (Präfix `b_`) und `werkstatt.alles()` (z. B. `chrom`, `stahl`, `porzellan`, `glas`, `weiss`, `dunkel`, `rot`, `gelb`,
  `glas_blau`, `glas_braun`), sparsam: jedes ist ein Zeichenaufruf (Bad gesamt ≤ 45). Höchstens zwei eigene je Skript, angelegt in einer
  Funktion `_stoffe()` mit `material(…)` und mit Präfix des Teils (z. B. `bk_…` für t_kosmetik). Bilder gibt es nur: korn, holz, gewebe,
  frottee, wandfliese, bodenfliese.
- **Dreiecke knapp** (Grafikkarte GT 710, Bad gesamt ≤ 50.000): kleine Kanten ohne Fase (`r=0`), Rundes mit wenigen Seiten (Kleinkram 8–12),
  nichts bauen, was niemand sieht (Rückseiten an der Wand, Unterseiten).
- **Keine deckungsgleichen Flächen**: `FLIMMERN` muss null sein. Aufsetzen mit 2–3 mm Abstand oder hineinstecken.
- Keine Flächen mit der Rückseite nach außen: `dreh()`-Profile von unten nach oben.
- Nur die eigene Datei anlegen und ändern – `stoffe.py`, `bad.py`, `werkstatt.py`, `backen.py`, `LIESMICH.md` und das JS nicht anfassen.
