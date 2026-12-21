# Übergabe Gorod

**Stand 20.12.2026 (ca. 22:30)** – Letzter Commit 3699c25 (19.12.), nicht weiter gepusht; danach **alles uncommittet** (62 Einträge in `git status`): Küche-Feinschliff, Kino (Personenkarten, Film „Newski“), Zug und Bahnhof in Blender, 🔊-Knopf, Fälle am Bahnhof.

## Erledigt
- **Zug von innen** und **Bahnhof** in Blender (`werkzeuge/zug_blender/`, `werkzeuge/bahnhof_blender/`, je `LIESMICH.md`); Fahr- und Bahnhofsgeräusche; Teeglas jetzt im Abteil hinter offenem Fenster. Geprüft: Raster 0 leer, Hinführen vollständig, Bildzeit schneller.
- **🔊 an jeder Sprechblase** (`G.blaseHoeren` in `kern.js`, auch `raum3d.js` `rede()`): ganzen Satz nochmal hören. Im Browser geprüft (Café, Bahnhof, Zug, Mode, Supermarkt-Auskunft).
- **Neue Bahnhofsstufe `kasus` „Fälle am Bahnhof“**: `static/bausteine/kasus.js` + `kasus.css`, Inhalt `werkzeuge/vokzal_kasus.py` (130 Lückensätze, 6 Schritte + gemischt), Server-Prüfung in `server.py`, `teil_25.py` im Wörterbuch. Geprüft: Sprachlehrer-Agent (13 Korrekturen), `uebersetzung_pruefen.js` „Alles übersetzt.“, `saetze.py` 0 offen, Browser alle 7 Schritte, Konsole sauber.
- Kino: Personenkarten (Film Stalin) und Film „Newski“; Küche-Feinschliff (Einzelheiten in `git diff`).

## Ungeprüft / nicht gelaufen
- **Server des Nutzers (5083) muss neu starten** – sonst öffnet der Bahnhof nicht (Stufe `kasus` unbekannt). Danach F5.
- Kasus: `grammatik_pruefen.js` lief nur als Gesamtlauf, nicht gezielt; Teeglas: Raster nach letzter Klickflächen-Änderung nicht wiederholt.
- Kino-Personenkarten nicht im Browser angesehen; Newski-Film ohne Sprachlehrer-Agent, Geschichtsangaben aus Modellwissen.
- Küche: voller `raum_pruefen.js kukhnya` und Sprachlehrer-Agent offen.
- `woerterbuch/offen.txt`: Мандельштам, Мейерхольд, Флоренск (Kino) fehlen noch.

## Nächster Schritt
- Urteil des Nutzers zu Bahnhof, Zug, Ton und Fälle-Stufe; Commit nur auf Wunsch.
- Danach Wohnhaus/Garten/Fernseher: `C:\Users\klaus\Desktop\Russisch\Gorod_Haus_Baustelle\LIESMICH.md` (nicht in Git).

## Entscheidungen & Learnings
- Neue Stufe = auch `STUFEN` in `server.py` (sonst öffnet das Modul nicht, Fehler nur in `Gorod.fehler`).
- Kasus: Durchsagen, die die Lösung enthalten, lässt `vokzal_kasus.py` weg (sonst verraten sie die Antwort).
- Falsche Antworten dürfen nicht ebenfalls richtig sein (от … до bei Öffnungszeiten, биле́т в Каза́нь, сесть на по́езд sind korrekt).

## Stolpersteine
- `module/vokzal/*.js` direkt bearbeiten; altes `umbau.py` aus dem Scratchpad nie wieder laufen lassen.
- `glas` ist in der App undurchsichtig; verschobenes Ding = Teile-Skript **und** Klickfläche ändern.
- 3D-Prüfläufe nacheinander, nicht neben dem Backen; Bildrate nur ohne Vsync vergleichbar.
- `kern.css` hat gemischte Zeilenenden. Küche immer aus dem Projekt, Haus aus der Baustelle.
- Offenes App-Fenster nach Serverneustart: F5.
