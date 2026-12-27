# Zimmer des Wohnhauses: Raum aus Blender + Geschichten + Aufträge + Übungen

13 Zimmer (`im_haus`, `in_stadt: false`), je ein Modul: prikhozhaya, stolovaya, spalnya, detskaya, kabinet, sportzal, zimniy_sad, masterskaya, cherdak, podval, sauna, garazh, sad.
Küche, Bad und Wohnzimmer sind älter und haben eigene Werkstätten. **Vorbild für alles: `spalnya`** – beide Dateien ganz lesen, bevor man ein Zimmer baut.

| Datei (je Zimmer selbst schreiben) | Zweck |
|---|---|
| `werkzeuge/haus_blender/malen/<zimmer>.js` | Maltafel: Bilder, Teppiche, Plakate, Etiketten (Canvas), Helfer in `malen/gemeinsam.js` |
| `werkzeuge/haus_blender/<zimmer>.py` | der Raum (Blender), Helfer `kit.py`, Materialien `stoffe.py`, Grundformen `../zug_blender/werkstatt.py` |
| `werkzeuge/haus/<zimmer>.py` | Wörter `W`, Drumherum `U`, `RAUM` (Standplätze, Figuren), `GESCHICHTEN`, `AUFTRAG`, `UEBUNGEN` |
| `module/<zimmer>/raum3d.js` | entsteht von selbst (3 Zeilen); nur für Bewegtes ergänzen, siehe Kopf von `static/raum3d_zimmer.js` |

**Nie von Hand ändern** (erzeugt): `module/<zimmer>/*.json`, `grafik/*`, `module/dom/modell/<zimmer>.*`, `t_<zimmer>.webp`, `atlas/`.
Gemeinsame Dateien (kit, stoffe, gemeinsam.js, haus_inhalt.py, static/*, server.py, Wörterbuch) ändert nur, wer das Ganze leitet.

## Befehle (aus dem Gorod-Ordner)
    node werkzeuge/haus_blender/bilder.js <zimmer> --ansehen <tafel.png>
    "/c/Program Files/Blender Foundation/Blender 4.5/blender.exe" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- <zimmer> --bilder <raum.png> --schnell "x,y,z>x,y,z" …   # ansehen, 5–8 s je Blick
    … -- <zimmer> --entwurf          # Modell und Klickflächen mit grobem Licht, 11 s – genügt für alle Prüfungen in der App
    … -- <zimmer>                    # endgültig, Minuten; NUR EINER ZUR ZEIT
    python -X utf8 werkzeuge/haus_inhalt.py <zimmer>          # Modul schreiben und prüfen; ohne Namen: alle + Zimmerliste im Wohnhaus
    node werkzeuge/raum_pruefen.js <zimmer> --port 5090       # Raster, Hinführen, Wörter
    node werkzeuge/haus_fotos.js <zimmer> --port 5090         # Bilder für die Ansicht ohne 3D

## Raum
Koordinaten der App in Metern: x 0 … b nach Osten, z −t … 0 (Norden negativ), y nach oben. Tür meist im Süden.
Plan-Kopf: `AUGEN` (begehbare Rechtecke x1, z1, x2, z2 – was man von dort nie sieht, fliegt raus; RECHTECKE, keine Standpunkte, und sie müssen alles Begehbare abdecken – prüfen: `python -X utf8 werkzeuge/haus_augen.py`), `RASTER = 0.42`, `MITTEL = 0.62` (Belichtung), `WELT`, `FLAECHEN = kit.flaechen_json`, `bau()`.
- **Alles steht in `with ding('<wort>')`.** Daraus entstehen Klickfläche und Hindernis. Ein Block = ein Quader; L-förmiges und Sperriges in mehrere Blöcke gleichen Worts teilen. Das kleinere Ding gewinnt gegen das größere dahinter.
  `frei=True` für alles, was auf Möbeln steht, hängt oder flach liegt. Jedes Wort im Raum steht in `W` oder `U` und umgekehrt (haus_inhalt.py prüft es).
- `Raum(...)` baut Hülle mit den Wörtern `stena`, `potolok`, `pol` (Boden, zählt von selbst), `plintus`, `okno`, `podokonnik`, `dver`; umbenennen mit `namen=`. `RAUM['boden']` im Inhalt, wenn der Boden anders heißt.
- Grenzen: ≤ 45 Materialien, 30–70 Tsd. Dreiecke, `polster(…, fein=2)` für Kleines. Keine zwei Flächen in derselben Ebene (Flimmern): mindestens 2 mm Abstand.
- Licht nur im Plan (`flaechenlicht`, `deckenlampe`, `tischlampe`, `aufhellung` 15–25 W); gebacken. Der Raum soll nach seiner Stimmung aussehen (Dachboden: warmer Staubstrahl; Sauna: Glut), aber jede Ecke bleibt erkennbar.
- Figuren stehen NICHT im Modell, die zeichnet die App (`RAUM['figuren']`): freie Standfläche lassen. Kater, Papagei und andere kleine Tiere, die nur sitzen, gehören ins Modell.
- Wohnlich statt Katalog: benutzte Dinge, offene Schublade, etwas liegt herum – und jedes davon hat ein Wort. Ziel: 14–18 Wörter in `W`, 20–32 in `U`.

## Die Familie (überall dieselbe)
| Figur | Name | Aussehen (`figuren`) |
|---|---|---|
| mama | Ве́ра | `stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66"` |
| papa | Андре́й | `stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a"` |
| masha (8) | Ма́ша | `stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78` |
| kolya (5) | Ко́ля | `stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68` |
| babushka | Ни́на Петро́вна | `stimme="weiblich", frau=True, haar="#c9c4bc", oben="#8a6f9a", hose="#5a4a58"` |
| dedushka | Ива́н Ильи́ч | `stimme="maennlich", haar="#d8d5ce", oben="#7a6a4a", hose="#4a4238"` |
Kater Ба́рсик (rot, Modell). Kleidung darf zum Zimmer passen. `ry`: 0 = schaut nach Süden (+z), π/2 = nach Osten. Sitzen: `sitzt=True, beine=True`, Sitzhöhe 0,47 + `podest`.
`weg=True` in der Ausgangslage = nur in Geschichten da (braucht dann kein Wort). In Szenen gelten `figuren`/`licht` weiter, bis eine Szene sie ändert; dort immer vollständige Lage angeben (x, z, ry).
`dreh` der Standplätze: 0 = Blick nach Norden, π/2 = Westen, −π/2 = Osten, π = Süden. Augenhöhe 1,65.

## Inhalt
Niveau A1–A2, natürliche russische Sprache, wie man sie zu Hause spricht. Betonungszeichen U+0301 in jedem mehrsilbigen Wort (nicht bei ё). Personalien nur erfunden.
- **Drei Geschichten**, je 10–13 Sätze, 3–9 Wörter je Satz, mit Anfang, Verwicklung und kleiner Pointe; Erzähler und Dialog gemischt. Sie spielen IN diesem Zimmer: `blick` zeigt das Ding, um das es geht, Figuren gehen dorthin. Verschiedene Stimmungen und Themen, keine Belehrung.
  Je vier Fragen (jede mit einer richtigen und zwei falschen Antworten; Hinweis erklärt aus dem Text, ohne die Lösung zu verraten) und `ordnen` (3–6 Satznummern, deren Folge logisch eindeutig ist).
- **Aufträge** (12–16): Bitten einer Figur, die man durch Antippen erfüllt; `danach` = ihre Antwort; `falsch` = Hinweis für die naheliegendste Verwechslung. Das Ziel ist immer eindeutig.
- **Übungen** (3): `luecke` (8–10) zum Grammatikthema des Zimmers, `bauen` (7–8), `paare` (3–4). Jede Lücke hat nur EINE richtige Antwort; `auch` nennt alle anderen richtigen Wortstellungen.
- **Hinweise zu Fällen**: zuerst Fall + Grund („Akkusativ, denn wohin?“), dann die Endung. **Jede** russische Antwort, auch jede falsche, hat ein `de`. Gibt es die Form nicht: „(diese Form gibt es nicht)“.
- Deutsch: natürlich, knapp, ohne Fachwort-Ketten; die Übersetzung ist die, die man sagen würde.
- Dieselbe `id` heißt in allen Zimmern dasselbe Wort (siehe `spalnya`); nicht zwei Wörter für dasselbe Ding in einem Zimmer.

## Reihenfolge für ein Zimmer
1. Grundriss ausdenken: Was erzählt dieser Raum über die Familie? Wo steht man, was sieht man zuerst? Dann Maltafel, dann Raum in Etappen mit `--schnell` ansehen (2–4 Blicke) und ehrlich
   beurteilen: Proportionen, Kanten, schwebende oder durchdrungene Teile, Leere, Farben. Nachbessern, bis man gern darin stünde.
2. Inhalt schreiben, `haus_inhalt.py <zimmer>` bis „ok“.
3. `--entwurf`, dann `raum_pruefen.js <zimmer>` und (`--woerter --teil 1/8`) – Ziel: 0 Tipps ins Leere, alles hinführbar, wenige falsche Wörter (Ränder und Streifblicke sind normal).
   Es läuft immer nur ein Prüfstand; weitere warten von selbst.
4. `python -X utf8 werkzeuge/haus_woerter.py <zimmer>` → fehlende Formen in `werkzeuge/woerterbuch/teil_haus_<zimmer>.py` nachtragen (Kopf wie `teil_38.py`; Endungen ohne Wortsinn: `None`).
   `woerterbuch.py` selbst NICHT aufrufen (schreibt die gemeinsame Datei).
5. Bilder der Geschichten ansehen (`node werkzeuge/haus_szenen.js <zimmer> <ordner> <geschichte 0–2> 4,8`): wer spricht, muss zu sehen sein; Figuren stehen nicht in Möbeln.

## Klickflächen und Grenzen (27.12.2026)
- Ziel: mindestens 93 % richtiges Wort. Reicht `kit.py` nicht (Laub, Gitter, Fahrzeuge), im Plan `FLAECHEN = lambda: eng.flaechen_json(AUGEN)` (`eng.py`): teilt Quader nur dort, wo ein Tipp sonst falsch träfe.
- Nur die Klickflächen neu schreiben (Modell und Licht bleiben): `backen.py -- <raum> --entwurf --nur-flaechen`, wenige Sekunden; danach `raum_pruefen.js`. Sehr flache Dinge (Schild auf der Tür) in `VOR` von `eng.py` eintragen, sonst fängt das Ding dahinter den Tipp ab.
- Höchstens 3.000 `stuecke` und 350 KB je `modell/<raum>.json`; ≤ 45 Materialien, ≤ 130 Zeichenaufrufe, 30–70 Tsd. Dreiecke.
- Vor dem endgültigen Licht: `python -X utf8 werkzeuge/haus_augen.py` (`AUGEN` = Rechtecke, die alles Begehbare abdecken, sonst fehlen Rückseiten), dann `node werkzeuge/haus_backen.js <raum>` (einer nach dem anderen, etwa 3 min). `backen.py` ohne `--entwurf`/`--schnell` nie direkt starten.
- Figuren nicht vor kleine Dinge oder Steckdosen stellen: Das kostet richtige Wörter und das Hinführen.
- Kommt etwas in einer Geschichte vor (Socke am Rohr), muss es im Modell zu sehen sein – und nichts zeigen, was der Satz verneint.
