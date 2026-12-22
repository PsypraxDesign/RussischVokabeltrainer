# Übergabe Gorod

**Stand 22.12.2026** – Wohnzimmer, Café und Supermarkt aus Blender fertig und committet (nicht gepusht); **Schule in 3D in Arbeit, nicht committet**. `.claude/` bleibt bewusst außerhalb des Repos.

## Erledigt
- **Wohnzimmer** (`gostinaya`) mit Fernseher, acht Sendungen. **Café** (`cafe`): Bestelltes steht wirklich auf dem Tisch. **Supermarkt**: Halle, Regale, Theke, Kassen aus Blender
  (`werkzeuge/markt_blender/`), Ware weiter gemalt im Code (rund ein Viertel der früheren Dreiecke), 23 Wörter + 78 Drumherum.
- **Wiederholen-Knopf** 🔊 in jeder Sprechblase (`G.hoerKnopf`), Prüfskript `werkzeuge/sprechblasen_pruefen.js`.
- Je Raum geprüft: Raster ohne Tipp ins Leere, Hinführen für jedes Wort, Konsole sauber, Wörterbuch/Sätze 0 offen, Sprachlehrer-Agent.

## In Arbeit: Schule
- Klassenzimmer `werkzeuge/schule_blender/` (Lagen: `LIESMICH.md`) → `module/shkola/modell/`; Raumplan `module/shkola/raum3d.js`, Tafel `raum3d_tafel.js`.
- Neue Stufe **„Unterricht läuft“** (`urok` = `kino.js` mit `kino.art: 'urok'`): zehn Stunden (Zählen, Plus, Minus, Uhrzeit, Buchstaben, Wer/Was, Geschlecht, Plural, Verben, Wo).
  Texte `werkzeuge/shkola/urok_<id>.py`, Tafelbilder `module/shkola/filme/<id>.js` (Kreide: `kreide.js`), Zusammenbau `werkzeuge/shkola/stunden.py` über `shkola_inhalt.py`.

## Ungeprüft
- Bildrate auf der GT 710 des Nutzers nicht gemessen; Ton nirgends angehört; sechs Fernsehsendungen nicht durchgespielt.
- Klein: Karte `imperativ_kleidung` zeigt nur Kleidungsbeispiele; „-ее“ im Zusatztext der Werbung öffnet die Karte zu её.
- Von früher offen: Kino-Personenkarten nicht im Browser angesehen; Newski-Film ohne Sprachlehrer-Prüfung.

## Nächster Schritt
- Schule fertigstellen (backen, Raster, Hinführen, alle Stufen durchspielen, Sprachlehrer). Push nur auf Wunsch.
- Danach übriges Wohnhaus und Garten: `C:\Users\klaus\Desktop\Russisch\Gorod_Haus_Baustelle\LIESMICH.md` (nicht in Git).

## Entscheidungen & Learnings
- Supermarkt gemischt: Gebäude und Möbel aus Blender (Licht), Ware im Code (scharfe Etiketten, einzeln beweglich).
- `k.hindernis(…, höhe)` legt eine namenlose Sperre an → Tipps gehen ins Leere; Höhe nur, wo wirklich nötig.
- Schattenkisten (`PROXYS`) dicht am Boden machen sichtbare Lücken schwarz.
- `backen.py` wählt den Teile-Ordner nach `<plan>.py`; Teile eindeutig nennen, sonst `WERKSTATT=<ordner>` setzen.
- Auftrag-Stufen brauchen `AUFTRAEGE` in `server.py` und je Ziel eine Fläche im SVG-Ersatzbild (Memory `neue_stufe_eintragen`).

## Stolpersteine
- Während des Backens ist das Modell schon neu, die Lichtkarte noch alt: Raum sieht schwarz-fleckig aus. Ende abwarten.
- Nur ein Blender-Backen zur Zeit; 3D-Prüfläufe nicht neben dem Backen; Bildrate nur ohne Vsync vergleichbar.
- Verschobenes Ding = Teile-Skript **und** Klickfläche in `raum3d.js` ändern.
- `kern.css` hat gemischte Zeilenenden. Python-Einzeiler mit Kyrillisch: `python -X utf8`.
- Offenes App-Fenster nach Serverneustart: F5.
