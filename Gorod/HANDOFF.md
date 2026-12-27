# Übergabe Gorod

**Stand 27.12.2026 (22:20)** – Letzter Commit `f89bfaa` (lokal, noch nicht gepusht). Seither rund 250 geänderte oder neue Einträge in `git status`, **nichts davon committet**; Commit nur auf Wunsch des Nutzers. Laufender Auftrag: „setze jetzt alle vereinbarten ziele um und höre nicht auf, bevor sie erreicht sind“.

## Erledigt seit dem Commit
- **29 Räume** (Wohnhaus, Kreml, Basilius, Poliklinik/Polizei, GUM-Läden, Hotel) und **20 weitere Orte** (St. Petersburg, Bolschoi, Borodino, Tankstelle, Murmansk, Psychologische Fakultät), Aufzählung in `CLAUDE.md`: endgültiges Licht, gemessen, Bilder angesehen. Alle Fahrten durchgespielt.
- **Autofahrt:** echte Kurven, russische Ansage sofort sichtbar, Motorgeräusch. **Kater im U-Boot:** Hinführen endet nicht mehr vor der Wand.
- **Murmansk zu Fuß:** neuer Raum `prichal` (Pier) zwischen `kpp` und `podlodka`. **Verhör** (`dopros` in `kpp`) mit Geheimakte; am Ende geht der Schlagbaum auf (`loese` in `raum3d_modell.js`, Aktion `schranke`), nur dann kommt man hindurch. `kpp` danach nachgemessen: 0 ins Leere, 94,4 %, Hinführen 60/60.
- **Klänge** aus `soundfiles/`: Wind, Schnee- und Holzschritte, Hubschrauber, U-Boot-Horn und -Motor. **„⏩ Direkt hin“** in der Kopfleiste (`DIREKT` in `kern.js`).

## Ungeprüft / nicht gelaufen
- **`prichal`:** nur Entwurfslicht. `garage-garten` baut gerade Kriegsschiffe um das U-Boot (Wunsch des Nutzers); der Raum kann mitten im Umbau sein.
- **Verhör und Pier:** Sprachprüfung durch einen Agenten, der sie nicht geschrieben hat. `poliklinik-zahnarzt` hat unstimmige Identitäten in `werkzeuge/gorod_alltag/dopros.py` geändert, sein Abschlussbericht fehlt.
- `psikhseminar`: Kontrollbild des Rubinstein-Porträts. `bolshoi_zal`: Bildzeit (einmal 16,7 ms unter Last). `geschichten_pruefen.js 3d` für `borodino_muzey` und `prichal`.
- Auftrag „Подними́те шлагба́ум!“: nur die Aktion geprüft, nicht der Tipp in der Stufe. U-Boot-Horn im Test nicht abgewartet.
- `grammatik_pruefen.js` und `uebersetzung_pruefen.js` nach den letzten Änderungen; Gesamtprüfung mit frischem Server. Wörterbuch und Sätze: `offen.txt` leer (22:16).
- **Ton nirgends angehört.** Betonung unbelegt: Ухто́мский, Шпильре́йн, Гоцко́вский, Телу́шкин, Лазове́рт, Сухо́тин, Шереше́вский.

## Nächster Schritt
1. Schiffe ansehen, dann `node werkzeuge/haus_backen.js prichal` → `haus_fotos.js prichal --port 5090` → `haus_inhalt.py prichal` → `raum_pruefen.js prichal --port 5090`.
2. Die offenen Punkte oben, zuletzt Gesamtprüfung und **Schlussbericht an den Nutzer** (F5, Ton ungehört, unsichere Betonungen).

## Entscheidungen & Learnings
- **Aufgabe muss ohne Raten lösbar sein:** Im Verhör fehlte die Identität, beim Navi die sichtbare Ansage; der Nutzer kam beide Male nicht weiter (Memory `feedback_gorod_aufgabe_klar`).
- **Ferne Orte brauchen eine Abkürzung:** Der Nutzer will nicht jedes Mal die Zugfahrt absolvieren; neue Orte in `DIREKT` eintragen.
- **Pressesaal:** nur belegte Aussagen, keine Figur, kein Bild, keine Stimme heutiger Politiker.

## Stolpersteine
- Verschobenes Ding = Teile-Skript **und** Klickfläche ändern; Figuren haben gebackenen Schatten. `himmel=True` in `RAUM` legt den Taghimmel über die Polarnacht.
- Nur ein Backen zur Zeit, höchstens zwei Prüfläufe. Fertig erst bei „] fertig“ **und** neuer `_licht.webp`.
- Testserver 5090 lädt `server.py` nicht selbst neu; 5083 gehört dem Nutzer (lief um 22:16 nicht).
- Alle Identitäten im Verhör sind Zufallskombinationen: Jede neue Antwort muss zu allen anderen passen.
- Neue Stufe: Memory `neue_stufe_eintragen`. Kyrillisch in Python: `python -X utf8`. `kern.css` hat gemischte Zeilenenden.
- Agenten melden sich nach Hintergrundläufen oft nicht von selbst: Dateizeiten ansehen, nachfragen.
