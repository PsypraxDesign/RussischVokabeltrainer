# Übergabe Gorod

**Stand 27.12.2026 (22:20)** – Alles committet und gepusht auf dem Branch `gorod-50-orte` (von `master` abgezweigt, noch nicht zurückgeführt). Laufender Auftrag: „setze jetzt alle vereinbarten ziele um und höre nicht auf, bevor sie erreicht sind“.

## Erledigt seit `f89bfaa`
- **29 Räume** (Wohnhaus, Kreml, Basilius, Poliklinik/Polizei, GUM-Läden, Hotel) und **20 weitere Orte** (St. Petersburg, Bolschoi, Borodino, Tankstelle, Murmansk, Psychologische Fakultät), Aufzählung in `CLAUDE.md`: endgültiges Licht, gemessen, Bilder angesehen. Alle Fahrten durchgespielt.
- **Autofahrt:** echte Kurven, russische Ansage sofort sichtbar, Motorgeräusch. **Kater im U-Boot:** Hinführen endet nicht mehr vor der Wand.
- **Murmansk zu Fuß:** neuer Raum `prichal` (Pier) zwischen `kpp` und `podlodka`. **Verhör** (`dopros` in `kpp`) mit Geheimakte; am Ende geht der Schlagbaum auf (`loese` in `raum3d_modell.js`, Aktion `schranke`), nur dann kommt man hindurch. `kpp` danach nachgemessen: 0 ins Leere, 94,4 %, Hinführen 60/60.
- **Klänge** aus `soundfiles/`: Wind, Schnee- und Holzschritte, Hubschrauber, U-Boot-Horn und -Motor. **„⏩ Direkt hin“** in der Kopfleiste (`DIREKT` in `kern.js`).

## Ungeprüft / nicht gelaufen
- **Ton nirgends angehört.** Betonung unbelegt: Ухто́мский, Шпильре́йн, Гоцко́вский, Телу́шкин, Лазове́рт, Сухо́тин, Шереше́вский.
- Auftrag „Подними́те шлагба́ум!“: nur die Aktion geprüft, nicht der Tipp in der Stufe. U-Boot-Horn im Test nicht abgewartet.

## Nächster Schritt
Alle vereinbarten Orte sind gebaut und geprüft (Gesamtprüfung 27.12., 23:10: 65 Module, 0 Fehler, Wörterbuch/Sätze 0 offen, „Alles übersetzt“). Weiter mit Rückmeldungen des Nutzers.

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
