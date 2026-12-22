# Supermarkt in Blender

Gebäude und Möbel des Supermarkts (`module/supermarket`) entstehen aus Python-Skripten; gebacken wird mit der Werkstatt des Zuges
(`../zug_blender/`: `LIESMICH.md`, `werkstatt.py`). **Ware, Menschen, Glas und Bewegtes zeichnet die App** (`module/supermarket/raum3d*.js`).
Look: Gastronom im GUM – cremefarbener Putz, tiefes Grün, Eiche, Messing, Marmor, Kugelleuchten. Hell, freundlich, gepflegt.

| Modell (Plan) | Teile-Skripte | Inhalt |
|---|---|---|
| `markt_halle` | `t_markthalle` | Boden, Wände, Decke, Lampen, Fenster, Türen, alle Schilder an Wand und Decke, Plakate, Pflanzen |
| `markt_regale` | `t_regale`, `t_frische` | Gondelregale, Kühlregal, Truhen; Obstregal, Melonenkiste, Brotstand |
| `markt_tresen` | `t_tresen` | Käse-/Wursttheke mit Rückwand, Waage, Kassen, Stuhl, Tütenständer, Kleinkram |

`raum.py` Maße und Lampenplätze, `licht.py` das Licht für alle drei, `stoffe.py` Materialien, `kit.py` Schilder/Preisleisten/Pflanzen,
`malen.js` + `bilder.js` + `atlas.json` gemalte Schilder (→ `t_bilder.webp`, `t_preise.webp`), `texturen.py` Oberflächen.

Befehle (aus dem Gorod-Ordner, Git Bash; `B="/c/Program Files/Blender Foundation/Blender 4.5/blender.exe"`):

    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- markt_regale --bilder <datei.png> "x,y,z>x,y,z" ["…>…"]   # ansehen (≈ 15 s je Bild)
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- markt_regale --entwurf      # Lichtentwurf
    "$B" -b --factory-startup -P werkzeuge/zug_blender/backen.py -- markt_regale                # endgültig (Minuten, nur einer zur Zeit)

## Regeln für die Teile-Skripte
- `bau()` baut alles, je Gegenstand eine deutsch benannte Funktion. Koordinaten wie in der App: x Ost, y hoch, z Süd (Norden = −z), Meter.
- **Lagen, Außenmaße, Fachhöhen** exakt wie bisher in `raum3d.js` (Aufrufe) und `raum3d_moebel.js` (Funktionen): Ware und Klickflächen hängen daran.
- **Keine Lichter** (setzt `licht.py`), keine Ware, keine Menschen, keine durchsichtigen Scheiben. Wo die Ware steht, je Fach eine unsichtbare
  Schattenkiste bauen: `kiste('proxy', …, r=0, liste=PROXYS)` – so liegen die Fächer dahinter natürlich im Schatten.
- `FLIMMERN`-Meldungen auf null. Rückseiten sind unsichtbar. Dreiecke sparen (GeForce GT 710): kleine Kanten `r=0`, wenige Segmente.
- Weitere Materialien nur, wenn wirklich nötig (in `stoffe.py` am Ende anfügen).

## Verbindliche Lagen (Kurzfassung; Klickflächen in `raum3d.js` hängen daran)
- Raum x −11…11, z −8…8, Höhe 3,5. Eingang x −3,38…−0,62, Schaufenster 0,12…5,48, Ausgang 5,82…8,58 (alle Südwand).
- Gondeln x −3,7 / −0,7, z −4,4…2,6, Böden 0,14/0,50/0,85/1,19/1,51. Kühlregal x −6,6…1,4, Nordwand, Böden 0,36/0,72/1,05/1,36/1,66.
- Truhen x 2,6…3,7, z −3,8…−1,35 und −1,25…1,2. Obstregal Westwand z −6,1…5,1. Melonenkiste (−9,2/6,6). Brotstand x 0,9…2,3, z 2,45…3,07.
- Theke x 3,9…9,7, Vorderkante z −5,5, Auslage y 0,89. Kassen x 6,7…7,5 (offen) und 8,9…9,7 (geschlossen), z 1,6…5,4, Platte y 0,875.
- Pflanzen (±10,55/±7,55). Nummernleuchte, Glas, Band, Laser, Anzeigen, Wagen und Körbe zeichnet `raum3d_moebel.js`.

## Fallen
- Schattenkisten (PROXYS) nie dicht auf einen Boden legen, der in Lücken der Ware sichtbar bleibt: er wird dort pechschwarz (Brot, Truhen).
- `k.hindernis(…, höhe)` legt eine Sperre ohne Namen an, Tipps gehen dort ins Leere – im Markt daher ohne Höhe, dafür volle Klickflächen.
- Mitarbeiter mit „?“ haben keine Wortkarte: Antippen öffnet dort die Auskunft.
