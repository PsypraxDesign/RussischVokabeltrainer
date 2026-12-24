# Damen- und Herrenmode in Blender

Hülle, Möbel und Ware der beiden Läden im GUM (`module/zhenskaya`, `module/muzhskaya`) entstehen aus Python-Skripten; gebacken wird mit der
Werkstatt des Zuges (`../zug_blender/`: `LIESMICH.md`, `werkstatt.py`). Die App zeichnet nur Menschen, Schaufensterpuppe, Standspiegel, Vorhänge,
Bildschirm (Damen), die Passage vor den Fenstern und alles, was die Stufen bewegen oder ablegen (`static/raum3d_mode.js`).
Look: **Damen** – Belle-Époque-Boutique, weiße Boiserie, rosa Seide, Messing, Marmor; Beere nur bei Vorhang, Samt, Teppich. **Herren** – Herrenausstatter,
Nussholz, blaue Wände, Fischgrätparkett, Leder.

| Modell (Plan) | Teile-Skript | Inhalt |
|---|---|---|
| `damen_raum`, `herren_raum` | `t_damen_huelle`, `t_herren_huelle` | Boden, Wände, Dach, Front, Säulen, Lampen, Schilder, Bilder, Uhr, Fensterbänke |
| `damen_moebel`, `herren_moebel` | `t_damen_moebel`, `t_herren_moebel` | Kleidernischen, Regale, Tische, Ware, Sessel, Kabinen, Kasse, Atelier |

`kit.py` Kleidung (`kleid, rock, hose, sakko, anzug, mantel, jacke, bluse, reihe, stapel, schuh, hut …`), Möbel, Front, Dach · `stoffe.py` Materialien ·
`licht_damen.py` / `licht_herren.py` je ein Licht für beide Modelle · `raum.py` Schattengeber, `entflimmern()` · `malen.js` + `bilder.js` + `atlas.json`
Schilder, Plakate, Teppiche (→ `t_bilder.webp` in beiden Modulen) · `texturen.py` Oberflächen.

Befehle (aus dem Gorod-Ordner, Git Bash; `B="/c/Program Files/Blender Foundation/Blender 4.5/blender.exe"`):

    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- damen_moebel --bilder <datei.png> "x,y,z>x,y,z"   # ansehen (≈ 45 s je Bild)
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- damen_moebel --entwurf     # Lichtentwurf (≈ 15 s; Schmutz an Leisten ist normal)
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- damen_moebel               # endgültig (Minuten, nur einer zur Zeit)
    node werkzeuge/mode_blender/bilder.js                                                      # nach Änderung an malen.js; danach alle vier Modelle neu backen

## Regeln
- **Lagen, Brett- und Stangenhöhen** genau wie in `raum3d.js` / `raum3d_ware.js` / `raum3d_dinge.js`: Klickflächen, Spiegel, Puppe und die Ablageorte der Stufen
  hängen daran. Die dortigen `M.*`-Aufrufe liefern nur noch Maße; `merke(k)` nimmt ihre Körper wieder heraus. Wer etwas verschiebt, ändert beides.
- **Ware der Stufen nur an ihrer Klickfläche** (rotes Kleid, schwarze Hose …), alles Übrige in anderen Farben. Vorn hängt je Gruppe ein Schaustück.
- Beispielsätze legen Farben fest: Damen – Schild und Vorhang rosa, Boden heller Stein; Herren – Wände blau, vorn schwarze Hosen, grüne Jacke, beiger Mantel.
- **Frei bleiben (Herren):** Regalfeld 4 in den Ebenen Pullover und Jeans, zwei Krawattenhaken, Mantelstange ab x 6,68, die Schuhplätze aus `M.schuhregal`,
  offene Schublade, Hakenleiste, Stuhlsitz (0,46), Mitte der Sockenschachtel, Tischflächen, Zuschneidetisch.
- Menschen, Puppe und Spiegel stehen als Schattengeber in `licht_*.py`; wer sie in der App versetzt, versetzt sie auch dort und backt neu.

## Fallen
- Der leuchtende Himmel darf keine Schatten werfen (sonst ist das Schaubild dunkler als das Gebackene).
- `dreh()` schließt offene Enden mit einem Deckel: flache Ringe brauchen `offen=True`, sonst liegt eine schwarze Scheibe darüber.
- Regale stehen vor einer getäfelten Wand: Rückwand erst bei +4,6 cm, sonst sticht die Täfelung durch.
