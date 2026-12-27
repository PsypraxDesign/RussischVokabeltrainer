# Bauaufträge, zweite Welle (27.12.2026)

Der Nutzer hat am 27.12. gesagt: „setze jetzt alle vereinbarten ziele um und höre nicht auf, bevor sie erreicht sind“.
Es gelten **alle gemeinsamen Regeln aus `werkzeuge/petersburg/auftrag.md`** (Kopf der Datei). Zusätzlich:
- Alle Räume unten sind in `werkzeuge/haus_inhalt.py` angemeldet (auch Nachbarn `poezd`, `vokzal`, `vysotka`, `metro` über `EXTERN`). Dort nichts ändern.
- Klickflächen gleich mit `eng.flaechen_json(AUGEN)` (`werkzeuge/haus_blender/eng.py`); Schilder im Raum ohne Betonungszeichen.
- Eine neue Stufe braucht `static/index.html`, `STUFEN_TITEL` (kern.js) und `STUFEN` (server.py), sonst verschwindet das ganze Modul.
- Je Raum 4–7 Lektionen/Geschichten und 3–4 Übungen, dazu Aufträge. Jede Tatsache mit Fundstelle in der Quellendatei; Heikles als umstritten oder Überlieferung kennzeichnen.
- Vor jedem Lauf fragen: Geht es kürzer oder in Teilen? Nicht still auf einen Hintergrundlauf warten: Wer auf den Prüfstand wartet, arbeitet am nächsten Raum weiter und meldet Zwischenstände.
- Der Prüfstand hat seit 13:55 zwei Plätze (`sperre()` in `raum_pruefen.js`); Zeitmessung und endgültiges Backen belegen beide. Meldet ein Lauf nur Zeitüberschreitungen, einmal wiederholen, bevor man sucht.
- Fertig heißt hier: Entwurf gebacken, Bilder selbst angesehen, Raster/Hinführen/Wörter geprüft (Ziel ab 93 %), Wörterbuch und Sätze ohne offene Einträge. Endgültiges Licht: Hauptsitzung.

| Raum | Agent | Plan |
|---|---|---|
| Zugfahrt fertigstellen, dann Fahr-Baustein `avto` und `zapravka`, dann Geländewagen-Strecke zu `kpp` | garage-garten | `werkzeuge/gorod_alltag/tankstelle.md`, `werkzeuge/murmansk/plan.md` |
| `nevskiy` fertigstellen, dann `dostoevskiy` | polizei-notaufnahme | `quellen.md` |
| `koshki`, `ermitazh` fertigstellen, dann `russkiy_muzey` | khram-innen | `quellen.md` |
| `bolshoi_zal`, `bolshoi`, alle acht Aufführungen, Fassade | kreml-saele | `werkzeuge/bolschoi/quellen.md` |
| Metrofahrt Universität → Bolschoi (Modul `metro`), dann `borodino`, `borodino_muzey` | poliklinik-zahnarzt | `werkzeuge/bolschoi/quellen.md`, `werkzeuge/borodino/plan.md` |
| `krepost`, `kronshtadt` | fitness-wintergarten | `quellen.md` |
| `kinoatelye`, `yusupov` | atelier-dachboden | `quellen.md` |
| `podlodka`, `kpp` | keller-sauna | `werkzeuge/murmansk/plan.md` |
| `psikhfak`, `psikhseminar`, Aufzugziel im Foyer | flur-esszimmer | `werkzeuge/psychologie/plan.md`, Abschnitt 3 |
| `psikhlab`, `psikhkab` | kinder-arbeitszimmer | ebenso |
| Kurstexte Labor: A1–A6, B, D, G, H, S2, S8, S11 | woerterbuch-kreml | ebenso, Abschnitte 1 und 2 |
| Kurstexte übrige: C, E, F, I, J, K, S1, S3–S7, S9, S10, S12–S16 | sprachlehrer-kreml | ebenso |

**Psychologie, Festlegungen** (der Nutzer hat die Auswahl nicht einzeln beantwortet, es gelten die Vorschläge des Plans): alle 16 Einführungskurse und S1–S16; eigenes Modul über den Aufzug im Foyer; eigener Kurs „Психоло́гия и власть“.
Kurse sind Lektionen im bekannten Format (`werkzeuge/haus/lektionen/`, Vorbild Kreml): je Kurs eine Datei `werkzeuge/haus/lektionen/psy_<nr>.py`, die das Raumskript einbindet; Zuordnung Kurs → Raum nach Abschnitt 3 des Plans (S1, S3, S12, S14, S15, S16, K: `psikhfak`).
Reihenfolge der Texte: A2, A3, S2, S4, S5, S8 aus den Entwürfen zuerst. Keine Patienten außer veröffentlichten klassischen Fällen, nichts Diagnostisches, nichts OFFENes verwenden, historische Personen nur als gemaltes Porträt ohne eigene Stimme.

**Reihenfolge der Türen am Newski:** `nevskiy` bekommt `nebenan` zu russkiy_muzey, krepost, dostoevskiy, yusupov, kronshtadt, kinoatelye (die Räume führen alle dorthin zurück). `borodino` ↔ `vokzal`; `zapravka` ↔ `garazh`; `kpp` ↔ `podlodka`, `kpp` ↔ `poezd`.
