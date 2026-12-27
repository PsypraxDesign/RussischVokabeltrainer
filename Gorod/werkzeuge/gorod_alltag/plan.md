# Polizeistation und Poliklinik beim Roten Platz (Wunsch des Nutzers vom 26.12.2026)

**Bauplätze:** Kitai-Gorod, gleich hinter dem GUM: `politsiya` x 122, z −70 · `poliklinika` x 122, z 0 (beide in `FREIE_PLAETZE` von `static/stadt3d.js`; fest in `PLAETZE` eintragen, eigene Häuser in `BAUER`).

## Poliklinik (`poliklinika`), ein Haus mit vier Bereichen
- **Anmeldung** (регистрату́ра): Termin, Karte, Police (по́лис ОМС), Nummer; Wartezimmer mit Schlange («Кто после́дний?»).
- **Allgemeinmedizin** (терапе́вт): Beschwerden, Untersuchung («Дыши́те!», «Не дыши́те!»), Rezept, Krankschreibung (больни́чный).
- **Zahnarzt** (стомато́лог): Behandlungsstuhl, Lampe, «Откро́йте рот!», Betäubung, Füllung.
- **Notaufnahme** (приёмный поко́й, dazu травмпу́нкт): Rettungswagen, Knochenbruch, Allergie, Notruf 103/112.
- Stufen: Entdecken · Hören · **„Wo tut es weh?“** (Körper antippen: у меня́ боли́т/боля́т + Nominativ) · Gespräche in vier Bereichen · **„Anweisungen befolgen“** (Imperativ hören, richtig handeln) · **„Notruf“** (wer, was, wo, in der richtigen Reihenfolge) · Apotheke/Rezept (три ра́за в день, до еды́/по́сле еды́) · Geschichten.
- Grammatik: у меня́ боли́т, мне пло́хо/хо́лодно (Dativ), Imperativ Sie, Dauer (уже́ три дня), на что жа́луетесь (Akkusativ).
- Fakten: Bei mos.ru: Zuordnung und kostenlose Behandlung mit ОМС-Police, Termin online bis zwei Wochen voraus. Für Ausländer ohne Police NICHTS behaupten, bevor es belegt ist. Sprachkurs, kein medizinischer Rat: Dosierungen nur allgemein.

## Polizeistation (`politsiya`)
- **Wache** (дежу́рная часть, Tresen mit Scheibe, Karte, Telefon), **Büro der Ermittlerin** (сле́дователь), **Fundstelle** (стол нахо́док) mit Regal, Wartebank. Freundlich und alltagsnah; keine Gewalt, eine Arrestzelle höchstens als leere Tür.
- Stufen: Entdecken · Hören · **„Anzeige aufgeben“** (Was, wo, wann gestohlen; Vergangenheit, Aspekt) · **„Personenbeschreibung“** (Phantombild nach Gehör: с бородо́й, в си́ней ку́ртке → Baustein `kto` der Damenmode wiederverwenden) · **„Fundbüro“** (Чей э́то зо́нт? Possessiva, Genitiv) · Pass verloren (Konsulat) · **Krimi in Folgen** „Wo ist die Matrjoschka?“ (Zeugen befragen, Aussagen vergleichen; Kommissarin aus der Fernsehserie `film_detektiv` wieder aufnehmen).
- Grammatik: у меня́ укра́ли … (man-Form), кто/что/где/когда́, Vergangenheit v./uv., Uhrzeit (в + Akkusativ, о́коло + Genitiv).
- Fakten: Diebstahl als „кра́жа“ melden, nicht als Verlust; bei verlorenem Pass Bescheinigung der Polizei, dann Konsulat. Notruf 102/112 und Anzeigebestätigung (тало́н-уведомле́ние) vor Einbau belegen (мвд.рф).

Beide auch miteinander und mit der Stadt verknüpfen: Sturz auf dem Roten Platz → Notaufnahme; Handy in der Metro gestohlen → Polizei. Personen und Adressen nur erfunden.
Quellen: https://www.mos.ru/otvet-zdorovie/kak-zapisatsya-na-priem-k-vrachu/ · https://www.mos.ru/otvet-zdorovie/kak-prikrepitsya-k-poliklinike-v-moskve/ · https://www.mos.ru/services/pereezd-v-moskve/first-month/health/ · https://ppt.ru/art/zayavlenie/v-politsiyu-o-krazhe-imushchestva · https://www.klerk.ru/blogs/rosco/560161/

**Umsetzung (26.12.2026 begonnen):** vier Räume nach dem Zimmer-Baukasten (`werkzeuge/haus_blender/LIESMICH.md`): `poliklinika` (Anmeldung, Wartezimmer, Allgemeinarzt), `zubnoy` (Zahnarzt), `neotlozhka` (Notaufnahme), `politsiya` (Wache, Fundbüro, Büro der Ermittlerin). Körper antippen über Modellfigur/Schautafel mit Wörtern je Körperteil, Phantombild über eine Fotowand – beides mit dem vorhandenen Baustein `auftrag`.
