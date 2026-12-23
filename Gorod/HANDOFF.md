# Übergabe Gorod

**Stand 22.12.2026** – Wohnzimmer, Café und Supermarkt aus Blender committet (`f448dfa`, nicht gepusht); **Schule in 3D fertig, nicht committet**. `.claude/` bleibt bewusst außerhalb des Repos.

## Erledigt
- **Wohnzimmer** (`gostinaya`) mit Fernseher, acht Sendungen. **Café** (`cafe`): Bestelltes steht wirklich auf dem Tisch. **Supermarkt**: Halle, Regale, Theke, Kassen aus Blender
  (`werkzeuge/markt_blender/`), Ware weiter gemalt im Code (rund ein Viertel der früheren Dreiecke), 23 Wörter + 78 Drumherum.
- **Wiederholen-Knopf** 🔊 in jeder Sprechblase (`G.hoerKnopf`), Prüfskript `werkzeuge/sprechblasen_pruefen.js`.
- Je Raum geprüft: Raster ohne Tipp ins Leere, Hinführen für jedes Wort, Konsole sauber, Wörterbuch/Sätze 0 offen, Sprachlehrer-Agent.

- **Schule** (`shkola`, nicht committet): Klassenzimmer aus Blender, 18 Wörter + 39 Drumherum, neue Stufe **„Unterricht läuft“** mit zehn Anfängerstunden (Aufbau: `CLAUDE.md`).
  Geprüft: Raster 91.800/0, Hinführen vollständig, höchstens 79 Aufrufe, alle zehn Stunden angespielt samt Fragen, Ranzen packen, Unterrichtsgespräch; Sprachlehrer-Agent.

- **Supermarkt, Nachbesserung** (nicht committet): jede Packung und Frucht zeigt ihr eigenes Wort (`k.ding`; vorher fing der Regal-Quader alles als „полка“ ab), neue Prüfung `raum_pruefen.js supermarket --woerter`;
  Kaufhausmusik (`werkzeuge/supermarket_musik.py`, Knopf „Musik“) und 12 Durchsagen beim Entdecken (`werkzeuge/supermarket_durchsagen.py`).

- **Literatur, Vorlesen** (nicht committet): Tipp auf einen Satz (Wort, 🔊 oder Zeile) hält das Vorlesen an und liest genau diesen Satz, beliebig oft; Zeilen mit zwei Sätzen sind geteilt (`literatur.js`, `G.satz(…, { stumm })`).

## Ungeprüft
- Bildrate auf der GT 710 des Nutzers nicht gemessen; Ton nirgends angehört; sechs Fernsehsendungen nicht durchgespielt.
- Schule: ob die Stimme einzelne Buchstaben sauber spricht („А, О, У, Э“); angetippte Einzelbuchstaben zeigen ihre Bedeutung als Wort (в = in).
- Klein: Karte `imperativ_kleidung` zeigt nur Kleidungsbeispiele; „-ее“ im Zusatztext der Werbung öffnet die Karte zu её.
- Von früher offen: Kino-Personenkarten nicht im Browser angesehen; Newski-Film ohne Sprachlehrer-Prüfung.

## Nächster Schritt
- Rückmeldung zu Supermarkt, Café, Schule; Commit der Schule und Push nur auf Wunsch.
- In den anderen Räumen fehlt `pruefPunkte()` noch: dort ist nur geprüft, dass keine Fläche ganz in einer größeren steckt (vier Einzelfälle, jedes Wort trotzdem erreichbar).
- Danach übriges Wohnhaus und Garten: `C:\Users\klaus\Desktop\Russisch\Gorod_Haus_Baustelle\LIESMICH.md` (nicht in Git).

## Entscheidungen & Learnings
- Supermarkt gemischt: Gebäude und Möbel aus Blender (Licht), Ware im Code (scharfe Etiketten, einzeln beweglich).
- `k.hindernis(…, höhe)` legt eine namenlose Sperre an → Tipps gehen ins Leere; Höhe nur, wo wirklich nötig.
- Schattenkisten (`PROXYS`) dicht am Boden machen sichtbare Lücken schwarz.
- `backen.py` wählt den Teile-Ordner nach `<plan>.py`; Teile eindeutig nennen, sonst `WERKSTATT=<ordner>` setzen.
- Auftrag-Stufen brauchen `AUFTRAEGE` in `server.py` und je Ziel eine Fläche im SVG-Ersatzbild (Memory `neue_stufe_eintragen`).

## Stolpersteine
- Testserver startet neu, sobald eine `.py`-Datei geändert wird: ein Prüflauf im selben Moment bricht mit „Waiting failed“ ab – einfach wiederholen.
- Während des Backens ist das Modell schon neu, die Lichtkarte noch alt: Raum sieht schwarz-fleckig aus. Ende abwarten.
- Nur ein Blender-Backen zur Zeit; 3D-Prüfläufe nicht neben dem Backen; Bildrate nur ohne Vsync vergleichbar.
- Verschobenes Ding = Teile-Skript **und** Klickfläche in `raum3d.js` ändern.
- `kern.css` hat gemischte Zeilenenden. Python-Einzeiler mit Kyrillisch: `python -X utf8`.
- Offenes App-Fenster nach Serverneustart: F5.
