# Übergabe Gorod

**Stand 24.12.2026** – Roter Platz in 3D und beide Modeläden (Blender) neu gebaut, committet (Läden: `werkzeuge/mode_blender/`, `module/zhenskaya|muzhskaya/modell/`, `raum3d*.js` beider Läden, `static/raum3d_modell.js`, `backen.py`; Platz: `static/stadt3d_platz.js`, `static/stadt3d_worte.js`, `werkzeuge/stadt_bilder.js`, `werkzeuge/woerterbuch/teil_34.py`). Davor alles committet bis `bbe49e0`, vier Commits nicht gepusht.

## Neu am 26.12.2026: Universität von innen
Modul `module/vysotka/`: Foyer, Hörsaal, Aufzugkabine mit Etagenflur, alles aus Blender, three.js. Drei Stufen (Entdecken, Hören, Aufzug), 22 Wörter, 36 Drumherum.
- Geprüft: Raster 81.600 Tipps, 0 ins Leere; Hinführen 22/22 und 36/36; Aufzug-Stufe eine ganze Runde; ohne 3D weiter das gezeichnete Hochhaus; GT 710 ohne Vsync 1,2–5,0 ms je Bild; Sprachlehrer-Agent.
- Ton nicht angehört. Urteil des Nutzers offen.
- Das alte Treppenhaus (Concierge, Briefkästen, Gegensprechanlage, Fußmatte, Haustür) ist damit aus der App; Wörter in Git (`git show HEAD:./module/vysotka/inhalt.json`), Kandidaten für das Wohnhaus.
- **Godot verworfen** (Entscheidung des Nutzers nach Messung): gleiches Bild, 7,0–8,2 statt 1,9–3,4 ms, Öffnen 3–6,5 s statt 0,5–1,5 s, 38 MB. Das Programm bleibt auf Wunsch des Nutzers installiert, außerhalb des Projekts (`%LOCALAPPDATA%\Programs\Godot`, Vorlagen `%APPDATA%\Godot`).
- Aufzug-Baustein: Antworten haben jetzt `de`, Hinweise beginnen mit der Übersetzung. Kleinigkeit offen: Karte `pod_instr` markiert „под окно́м горя́чая“ statt nur „под окно́м“.

## Neu am 26.12.2026: Fernsehen – ganzer Satz erklärt, Klick hält an
- Alle 81 Sätze Stück für Stück erklärt: `werkzeuge/gostinaya/erklaerungen.py` (Inhaltsskript prüft Vollständigkeit). Satz in der Liste antippen: vorlesen, anhalten; ▶ spielt weiter.
- Ebenso Kino (107) und Schule (137), je von einem Sprachlehrer-Agenten geschrieben. Klick auf einen Satz hält überall an.
- Alle übrigen Module: Der Kern erklärt automatisch den ganzen Satz aus Grammatikregeln und Wörterbuch (5.737 Sätze geprüft, Lücken nur bei Abkürzungen wie „ст. л.“ und Einzelbuchstaben). Bedeutungen kommen dort aus dem
  Wörterbuch und können mehrdeutig sein („der Schalter; die Kasse“); wo das stört, eigene `teile` mitgeben.

## Erledigt (Aufbau jeweils in `CLAUDE.md`)
- **Metro (24.12.):** Modul `module/metro/` statt der flachen Fahrt-Animation: 13 Stationen, zwei Strecken, Umsteigen. Dateien: `static/bausteine/metro.*`, `werkzeuge/metro*`, `metro_blender/`, `woerterbuch/teil_35.py`, Änderungen in `stadt3d.js`, `raum3d.js`, `raum3d_modell.js`, `kern.*`, `server.py`, `backen.py`, `grammatik_regeln.py`. Beide Strecken und die Nebenwege (Schneller, Anderes Ziel, Umsehen, Stufenwechsel, Bild-Modus, Eingang in der Stadt) im Browser durchgefahren; Der Zug steht beim Öffnen offen da: hineingehen, antippen oder Knopf im Raum → Abfahrt (Wunsch des Nutzers). Durchsagen auf den Bahnsteigen (`metro/durchsagen.py`, `woerterbuch/teil_36.py`; Wunsch des Nutzers), mit Lautsprecherklang (`static/lautsprecher.js`). Hinführen 35/35; richtiges Wort 95 %; Sprachlehrer-Agent. Ansagen mit Lautsprecherklang vom Nutzer bestätigt („funktioniert“).
- **Roter Platz:** alle Bauten mit Relief, neue Figuren, Tauben, Bänke, Blumen; 41 Wörter antippbar; Bildzeit wie vorher (13–16 ms bei 1440×800 auf der GT 710). Urteil des Nutzers offen.
- **Damen- und Herrenmode:** Hülle, Möbel, Ware aus Blender mit gebackenem Licht; keine neuen Wörter. Stufen im Raum per Bild geprüft. Bildzeit 0,4–8 ms (1440×800, ohne Vsync; alte Fassung nicht im selben Lauf gemessen). Urteil des Nutzers offen.
- **Wohnzimmer** mit Fernseher, **Café**, **Supermarkt**, **Schule** mit Stufe „Unterricht läuft“ (zehn Stunden): alle als Räume aus Blender.
- **Supermarkt:** jede Ware einzeln antippbar, Kaufhausmusik, zwölf Durchsagen. **Literatur:** jeder Satz einzeln und beliebig oft vorlesbar.
- **Wiederholen-Knopf** in jeder Sprechblase.
- Geprüft: in den vier Räumen Raster ohne Tipp ins Leere und Hinführen vollständig; Supermarkt rund 97 % richtiges Wort; Literatur im Browser an „Verbrechen und Strafe“; `offen.txt` (Wörter, Sätze) leer; Sprachlehrer-Agent für die neuen Inhalte.

## Ungeprüft / nicht gelaufen
- **Ton nirgends angehört:** Musik und Lautstärke, Durchsagen, einzelne Buchstaben in der Stunde „Буквы“.
- Bildrate auf der GT 710 für Wohnzimmer, Supermarkt und Schule nicht gemessen; sechs der acht Fernsehsendungen nicht durchgespielt.
- `raum_pruefen.js --woerter` geht im Supermarkt und in beiden Modeläden (Damen 93 %, Herren 90 % richtig; Rest: schräge Blicke, bei denen Nachbarn sich überdecken, vor allem auf dem Tisch der Herren). Den anderen Räumen fehlt `pruefPunkte()`; für das Mausoleum liegt kein Ergebnis vor.
- Klein: Einzelbuchstaben im Untertitel zeigen ihre Bedeutung als Wort (в = in); Karte `imperativ_kleidung` hat nur Kleidungsbeispiele; „-ее“ in der Werbung öffnet die Karte zu её.
- Von früher: Kino-Personenkarten nicht im Browser angesehen; Newski-Film ohne Sprachlehrer-Prüfung.

## Nächster Schritt
- Rückmeldung des Nutzers zu Ton, Musik, Schule und Literatur abwarten; Push nur auf Wunsch.
- Danach übriges Wohnhaus und Garten: `C:\Users\klaus\Desktop\Russisch\Gorod_Haus_Baustelle\LIESMICH.md` (nicht in Git).

## Entscheidungen & Learnings
- „Kein Tipp ins Leere“ genügt nicht: Im Supermarkt war das Raster sauber, aber ein Regal-Quader fing fast alles als „полка“ ab. Flächen nur um Böden und Wände legen, Ware über `k.ding`.
- Vorlesen immer satzweise und wiederholbar (Wunsch des Nutzers, Memory `feedback_satzweise_vorlesen`).
- Supermarkt gemischt: Gebäude und Möbel aus Blender (Licht), Ware im Code (scharfe Etiketten, einzeln beweglich).

## Stolpersteine
- `ctx.sage` wird beim Öffnen einer Stufe übernommen: Ton-Mitschnitt im Test **vorher** einsetzen.
- Testserver startet bei jeder `.py`-Änderung neu; ein Prüflauf bricht dann mit „Waiting failed“ ab – wiederholen.
- Gebackenes Licht und Bewegtes müssen gleich hell sein: `umgebungStaerke` im Bauplan (Modeläden 0,5), sonst wird Rot zu Rosa.
- Nur ein Blender-Backen zur Zeit, keine 3D-Prüfläufe daneben; bis zum Ende sieht der Raum schwarz-fleckig aus.
- Verschobenes Ding = Teile-Skript **und** Klickfläche in `raum3d.js` ändern. `backen.py` wählt den Ordner nach `<plan>.py`; Teile eindeutig nennen, sonst `WERKSTATT=<ordner>`.
- `k.hindernis(…, höhe)` ist eine namenlose Sperre (Tipps ins Leere); `PROXYS` dicht am Boden machen Lücken schwarz.
- Auftrag-Stufen brauchen `AUFTRAEGE` in `server.py` und je Ziel eine Fläche im SVG-Ersatzbild (Memory `neue_stufe_eintragen`).
- `kern.css` hat gemischte Zeilenenden. Kyrillisch in Python: `python -X utf8`. Offenes App-Fenster nach Serverneustart: F5.
