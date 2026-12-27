# Город — Russisch lernen in einer Stadtsimulation

Plan (Claude-Doc): https://claude.ai/artifact/HqsuTV5UJEyAuCahCwgMrF
Stand 27.12.2026: Gebäude cafe, dom (Villa), vysotka (seit 31.10. als Lomonossow-Universität, „университе́т“;
seit 26.12. innen Foyer, Hörsaal, Aufzug), aeroport (Flughafen), vokzal (Bahnhof), supermarket (Supermarkt), shkola (Schule),
zhenskaya (Damenmode im GUM), muzhskaya (Herrenmode im GUM; 31.10. von zwei Agenten gebaut), kukhnya (Küche, 19.12.),
vannaya (Bad mit Morgenroutine, 21.12.), gostinaya (Wohnzimmer mit Fernseher, 22.12.), poezd (Zug von innen, 12.12.), mavzoley (Mausoleum mit Kino, 19.12.); seit 27.12. dazu 50 Orte im Haus-Muster (unten), zuletzt prichal (Pier) und das Verhör `dopros` am Kontrollposten.

@../../PSYCHO_TEST_PROGRAMMIERUNG/_shared/frontend-design.md

## Aufbau
- `server.py` (Flask, Port 5083): liefert Kern + Module, prüft Module beim Start,
  speichert den Spielstand sofort in `daten/spielstand.json` (vorherige Fassung `.bak`).
- `static/` = Kern: `kern.js` (Karte, Modul-Ansicht, Stufenleiste, Spielstand,
  Geldbörse, Zurück-Sperre), `stimmen.js`, `zahlwort.js`, `kern.css`.
- `static/bausteine/` = Lernformen, von allen Modulen genutzt:
  `entdecken` (Wimmelbild), `hoeren` (Hören & Zeigen), `dialog`, `bezahlen`, `wo`,
  `etagen`, `aufzug`, `durchsage` (Lautsprecher-Durchsagen am Flughafen), `schalter` (Stufen `pass`/`gepaeck`/`zoll` am Flughafen, `fahrkarte`/`zug`
  am Bahnhof, `theke`/`kasse` im Supermarkt und in der Mode, `anprobe` in der Herrenmode), `fahrplan` (Abfahrtstafel, auch `stundenplan`), `einkaufen` (Einkaufszettel / Ranzen packen),
  Schalter-Stufe `unterricht`, `rechnen` (Mathe), `literatur` (Buch mit Vorlesen) – alle Schule.
  `wege` (Gehen & Fahren: идти́/ходи́ть/е́хать/е́здить/пойти́ mit bewegter Szene, Inhalt aus `werkzeuge/wege.py`) – Bahnhof.
  `kasus` (Fälle am Bahnhof: von … nach, Gleis, Uhrzeit, Verspätung, Wagen, Kasse – Lückensätze mit Regelkarte und Fall-Leiste,
  Inhalt aus `werkzeuge/vokzal_kasus.py`, CSS `bausteine/kasus.css`) – Bahnhof.
  Inhalte von Flughafen, Bahnhof, Supermarkt, Schule, Damen- und Herrenmode erzeugen die Skripte
  in `werkzeuge/` – dort ändern, nicht im JSON.
- Grammatik zum Antippen: `static/grammatik.js` + Regeln aus `werkzeuge/grammatik_regeln.py`
  (→ `static/grammatik.json`); Bausteine zeigen russische Sätze über `Gorod.satz()`.
  Prüfen mit `node werkzeuge/grammatik_pruefen.js`. Details in `MODULE.md`.
- Wörter zum Antippen (seit 31.10.): jedes Wort in `Gorod.satz()` zeigt Grundform, Deutsch und Form aus
  `static/woerterbuch.json`. Erzeugt von `python werkzeuge/woerterbuch.py` aus `werkzeuge/woerterbuch/teil_*.py`.
  **Nach neuen Inhalten** das Skript laufen lassen: fehlende Wortformen stehen dann mit Beispielsatz in
  `werkzeuge/woerterbuch/offen.txt` – nachtragen (neue Datei `teil_4.py` o. ä.), bis dort nichts mehr steht.
  Ebenso `python werkzeuge/saetze.py`: deutsche Übersetzung jedes Beispielsatzes der Wortkarten (`werkzeuge/saetze/teil_*.py`
  → `static/saetze_de.json`, fehlende in `werkzeuge/saetze/offen.txt`); die Grammatik-Erklärung zeigt sie oben.
- `module/<id>/` = ein Gebäude; Vertrag in `MODULE.md`. Neues Gebäude = neuer Ordner.
- `static/stadt3d.js` = begehbare 3D-Stadt (three.js 0.170 lokal in `static/vendor/`, MIT), seit 31.10.
  Moskaus Mitte, nur zu Fuß: Roter Platz mit Kreml und Basilius, Café und Supermarkt als Eingänge im GUM,
  Brücke nach Samoskworetschje (Wohnhaus, Schule), Universität (MGU) auf den Sperlingsbergen. Bahnhof und
  Flughafen stehen nicht in der Stadt: die Metro «Охо́тный Ряд» fährt hin (`METRO_ZIELE`, Eingang zum Modul `metro`).
  Vor der Kremlmauer das Lenin-Mausoleum: Eingang zum Modul `mavzoley` (Kino der Geschichte, s. u.). Namenstafeln an den historischen Bauten (`tafelAn`, antippen = vorlesen). Ortsanzeige über `ORTE` (на/в + Präpositiv). Bauplätze und eigens gestaltete Häuser stehen in
  `PLAETZE` / `BAUER`; ein neues Modul bekommt automatisch ein einfaches Haus in seiner Farbe in Kitai-Gorod.
  Seit 06.12.: Ziegel-, Pflaster- und Fassadenbilder (alle gemalt, keine Bilddateien), Himmelskuppel, Lobnoje Mesto,
  Kandelaber, Turmuhren mit Moskauer Zeit und eine **Abendstimmung** (Knopf 🌙, `stand.stadt3d.abend`): was abends
  leuchtet, meldet sich mit `leuchtet(material, nacht, tag)` an; `stimmung(a)` blendet Himmel, Licht und Lichter über.
  **Bildrate:** Der Rechner des Nutzers hat nur eine GeForce GT 710 – die Stadt läuft dort knapp mit 60 Bildern/s.
  Deshalb fasst `verschmelze()` am Ende alles Feste je Material zu wenigen Netzen zusammen (≈ 500 statt 1.700
  Zeichenaufrufe). Folgen für neue Teile: Bewegliches oder einzeln Anklickbares mit `userData.einzeln = true`
  markieren; einfarbige `mat(farbe)` sind geteilt und dürfen nicht nachträglich verändert werden; keine zusätzlichen
  Lichtquellen, kein Relief/Glanz je Bildpunkt, keine großen durchsichtigen Flächen – nach Änderungen die Bildzeit
  ohne Vsync messen (Chrome mit `--disable-gpu-vsync --disable-frame-rate-limit`), alt gegen neu.
  Seit 24.12. stehen die Bauten am Roten Platz (Kremltürme, Basilius, GUM mit Ladenportalen, Museum, Auferstehungstor, Kasaner Kathedrale,
  Mausoleum, Denkmal, Bänke, Tannen, Kandelaber, Menschen, Tauben) in `static/stadt3d_platz.js` (`Gorod.platzBau`), mit echtem Relief. Alles auf dem Platz ist
  **antippbar**: Wörter und Zonen (Quader → Wort) in `static/stadt3d_worte.js`; Bewegliches trägt `userData.wort`, Bänke, Laternen, Bäume melden sich über `zone(…)`.
  Wer etwas verschiebt, ändert auch die Zone. Danach `woerterbuch.py` laufen lassen. Ansehen, messen, Wörter prüfen: `node werkzeuge/stadt_bilder.js`
  (`--abend`, `--messen`, `--woerter`; Kopf der Datei). Gegen Ruckeln: Verschmelzen je Bereich, Schatten nur jedes dritte Bild, Böden nach den Häusern,
  Auflösung sinkt von selbst; keine zweite Lampe – das gekippte Himmelslicht hellt die Nordwestseiten auf.
- `static/raum3d.js` = begehbarer 3D-Innenraum für Module (seit 06.12.): ein Modul mit `grafik.raum3d` bekommt statt
  des SVG-Bildes einen Raum; alle Stufen laufen darin unverändert, das SVG bleibt als Ersatz (Knopf „🖼️ Bild“).
  Erster Raum: Supermarkt (`module/supermarket/raum3d.js` + `raum3d_moebel.js`, `raum3d_waren.js`;
  seit 22.12. Mischung: Halle, Regale, Theke, Kassen aus Blender – `werkzeuge/markt_blender/`, `LIESMICH.md` –, Ware/Glas/Wagen/Band gemalt im Code). Vertrag und Regeln in `MODULE.md`, Abschnitt „3D-Raum statt Bild“.
  Seit 07.12.: **Auskunft** – drei Mitarbeiter im Supermarkt (Zeichen „?“), die man antippt und per Wortauswahl fragt
  („Извини́те, где …?“); sie antworten mit Richtung (berechnet) und Platz (Texte: Block `auskunft` in
  `werkzeuge/supermarket_inhalt.py`; die Plätze müssen zur Aufstellung in `raum3d.js` passen).
  Seit 07.12. auch der **Flughafen** (`module/aeroport/raum3d.js` + `raum3d_dinge.js`): Ankunftshalle mit laufendem
  Gepäckband, Flugzeug vor dem Fenster, Passkontrolle, Gepäckermittlung, Zoll. Menschen für alle Räume stehen in
  `static/raum3d_leute.js`. Gepäck zählt beim Hören & Zeigen doppelt (Koffer = чемода́н und бага́ж, `auch` in `k.hotspot`).
  Seit 08.12.: Im Flughafen ist das ganze **Drumherum** antippbar (18 Wörter in `U` in `werkzeuge/aeroport_inhalt.py`
  → `inhalt.umgebung`): Wortkarte beim Entdecken, eigener Zähler (`stand.umgebung`). Der Supermarkt ebenso seit 22.12. (78 Wörter in
  `werkzeuge/supermarket_umgebung.py`; jede Packung einzeln antippbar über `k.ding`), mit Kaufhausmusik (`werkzeuge/supermarket_musik.py`, komponiert im Code) und
  Durchsagen beim Entdecken (`werkzeuge/supermarket_durchsagen.py`; Angebote nur für Ware ohne Preis in den Stufen). Seit 08.12. auch der **Abflugbereich** (`module/aeroport/raum3d_abflug.js`):
  Gates, Fluggastbrücke, Abflugtafel, Wartende; über die Lautsprecher kommen beim Entdecken von selbst Durchsagen
  (Gong + Stimme + antippbarer Text, Tafel springt um). Dazu die Stufe **„Durchsagen“** (`static/bausteine/durchsage.js`,
  Texte und Fragen in `DURCHSAGEN` in `werkzeuge/aeroport_inhalt.py`).
  Seit 12.12. auch der **Bahnhof** (`module/vokzal/raum3d.js` + `raum3d_bahnsteig.js`, `raum3d_masse.js`): Halle mit
  Kassen, Abfahrtstafel, Wartesaal und Kiosk, durch das Tor auf den Bahnsteig mit Zug, Schaffnerin, Gleis und Signal;
  48 antippbare Namen (15 Wörter + 33 Drumherum in `U` in `werkzeuge/vokzal_inhalt.py`), Lautsprecher-Durchsagen beim
  Entdecken und neue Stufe **„Durchsagen“** (`DURCHSAGEN` im selben Skript, Tafel mit Zug-Spalten über `spalten`/`klassen`).
  Seit 12.12. dazu das Modul **`poezd` (Zug von innen)**: vom Bahnsteig über den Knopf „Einsteigen“ an der offenen
  Wagentür (zurück mit „Aussteigen“, `Gorod.ankunft`), auf der gezeichneten Straße ein eigenes Haus, in der 3D-Stadt
  keins (`in_stadt: false`). Fünf Wagen: 9 Sitzwagen, 8 Platzkart, 7 Kupé (Schaffnerin, Titan, Abteile), 6 Speisewagen,
  5 СВ (`module/poezd/raum3d.js` + `raum3d_klassen.js`, `raum3d_masse.js`). Zehn Stufen: Entdecken, Hören, **Platz finden**
  und **Gepäck verstauen** (neuer Baustein `static/bausteine/auftrag.js`: Satz hören, im Zug das richtige Ziel antippen –
  Klickflächen `k.ziel('ziel-…')`, die nur in diesen Stufen zählen), Tee bestellen, Bettwäsche & Wecken, Mitreisende,
  Zugklassen (Schalter-Szenen), Speisewagen (`dialog`), Durchsagen im Zug. Inhalte: `werkzeuge/poezd_inhalt.py`.
  Seit 12.12. auch die **Damen- und Herrenmode** (`module/zhenskaya/`, `module/muzhskaya/`) als begehbare Läden im GUM mit je acht
  Stufen. Neu: **„Wer ist das?“** (`kto`, Damen: Person nach der Kleidung finden, в + Präpositiv), **„Aufräumen“** (`poryadok`, Herren:
  пове́сить/положи́ть/поста́вить, wohin/wo), **„Einkleiden“** (`naryad`, eigener Baustein `static/bausteine/naryad.js` mit Papierpuppe,
  dazu die Schaufensterpuppe im Raum), **„Umtausch“** (`vozvrat`, Damen) und **„Maßatelier“** (`atele`, Herren) als Gespräche; Anprobe mit
  Vorhang und Spiegelbild (Knotenfeld `raum` in `schalter.js`). Kleidung, Puppe, Personen, Ladenmöbel: `static/raum3d_mode.js`.
  Seit 24.12. sind Hülle, Möbel und Ware beider Modeläden **in Blender modelliert** (gebackenes Licht): `werkzeuge/mode_blender/` (`LIESMICH.md`: verbindliche Lagen)
  → `module/zhenskaya|muzhskaya/modell/`. Die App zeichnet nur Menschen, Puppe, Spiegel, Vorhänge und Bewegtes; die `M.*`-Möbel in den `raum3d*.js` liefern nur noch
  Maße (`merke(k)` in `raum3d_modell.js`). Wer ein Ding verschiebt, ändert Teile-Skript **und** Klickfläche.
  Seit 19.12. das **Lenin-Mausoleum von innen** (`module/mavzoley/`, `in_stadt: false`, Eingang am Mausoleum der 3D-Stadt): Vestibül, Trauerhalle,
  Kinosaal. Stufe **„Kino“** (`static/bausteine/kino.js`): 18 gemalte, bewegte Kurzfilme von der Kiewer Rus bis heute mit Sprecher, Untertiteln
  Русский/Deutsch (antippbar) und Fragen. Texte `werkzeuge/mavzoley/film_<id>.py`, Bilder `module/mavzoley/filme/<id>.js` (Auftrag für neue Filme:
  `filme/LIESMICH.md`), erzeugen mit `python werkzeuge/mavzoley_inhalt.py`, ansehen mit `node werkzeuge/film_bilder.js <id> --ziel <ordner>`, Löcher suchen mit `node werkzeuge/film_raender.js <id>`.
  Seit 19.12. die **Küche** (`module/kukhnya/`, `in_stadt: false`, Eingang: Knopf „На ку́хню“ im Wohnhaus, `nebenan` in `modul.json`): Hausfrau Wera, neun Stufen – Entdecken, Hören,
  Zutaten holen, **Mit Wera kochen** (12 Gerichte: zuschauen oder mitkochen), Küchenuhr (Zeiten), Wie schmeckt das?, Gesund essen (Ernährungslehre), Tisch decken,
  Gäste zum Essen. Inhalte `werkzeuge/kukhnya/*.py` → `python werkzeuge/kukhnya_inhalt.py`; Einzelheiten in `MODULE.md`.
  **Wohnhaus in 3D (ganzes Haus, Garten):** angefangen, liegt in `..\Gorod_Haus_Baustelle\` (dort `LIESMICH.md` lesen).
  Räume prüfen: `node werkzeuge/raum_pruefen.js <modul> --port 5090` (Raster, Hinführen, Zeichenaufrufe; eigener Testserver).
  Seit 20.12. ist der **Zug von innen in Blender modelliert** (gebackenes Licht): Wände, Möbel, Kleinkram der fünf Wagen entstehen aus Skripten in
  `werkzeuge/zug_blender/` (`LIESMICH.md` dort lesen) → `module/poezd/modell/`, geladen von `static/raum3d_modell.js`. In `raum3d.js`/`raum3d_klassen.js`
  stehen nur noch Klickflächen, Wege, Menschen, Schilder, Landschaft: Wer ein Ding verschiebt, ändert Wagen-Skript **und** Klickfläche.
  Ebenso der **Bahnhof** (Halle, Bahnsteig, Zug von außen): Teile in `werkzeuge/bahnhof_blender/` (`LIESMICH.md`) → `module/vokzal/modell/`.
  Seit 21.12. auch die **Küche** (Hülle, Zeilen, Insel, Kühlschrank, Tisch): Teile in `werkzeuge/kueche_blender/` (`LIESMICH.md`) → `module/kukhnya/modell/`;
  `kueche_bau.js` mit `modell: true` baut dann nur Bewegliches, Vorräte, Vera; ohne Modell und im Wohnhaus (`imHaus`) bleibt die JS-Fassung.
  Seit 21.12. das **Bad** (`module/vannaya/`, `in_stadt: false`, Knopf „В ва́нную“ im Wohnhaus): Stufen Entdecken und Hören, 31 Wörter (Seife, Zahnbürste,
  Föhn, Rasierer, Parfüm, Wimperntusche …) + 24 Drumherum (`werkzeuge/vannaya/*.py` → `python werkzeuge/vannaya_inhalt.py`). Ganz aus Blender:
  `werkzeuge/bad_blender/` (`LIESMICH.md`: verbindliche Lagen) → `module/vannaya/modell/`; `raum3d.js` hat nur Klickflächen und Wege.
  Seit 22.12. das **Wohnzimmer** (`module/gostinaya/`, `in_stadt: false`, Knopf „В гости́ную“ im Wohnhaus) aus Blender (`werkzeuge/wohnzimmer_blender/`,
  `LIESMICH.md`: verbindliche Lagen). Stufen Entdecken, Hören und **„Fernsehen“** (`televizor` = `kino.js` mit `kino.art: 'tv'`): acht Sendungen –
  Wetter, Nachrichten, Werbung, Tierdoku, Eishockey, Liebesserie, Krimi, Science-Fiction; beim Entdecken läuft das Programm stumm von selbst
  (`raum3d_tv.js`). Texte `werkzeuge/gostinaya/film_<id>.py`, Bilder `module/gostinaya/filme/<id>.js`, erzeugen mit
  `python -X utf8 werkzeuge/gostinaya_inhalt.py`; prüfen mit `film_bilder.js` / `film_raender.js … --modul gostinaya`.
  Seit 24.12. die **Metro** (`module/metro/`, `in_stadt: false`, Eingang «Охо́тный Ряд» in der 3D-Stadt): Stufe **„Fahren“** (`fahrt`, Baustein
  `static/bausteine/metro.js`) mit zwei Strecken durch 13 Moskauer Stationen (Bahnhöfe; Flughafen mit Umsteigen), dazu Entdecken und Hören. Wer in den Wagen geht (oder „Einsteigen“ im Raum drückt), fährt sofort ab. Auf den Bahnsteigen kommen
  von selbst Durchsagen mit Gong (`werkzeuge/metro/durchsagen.py`: je Station eine, dann allgemeine);
  sie klingen wie aus Lautsprechern mit Hall (`static/lautsprecher.js`, Regler `WERTE`; `Stimmen.sage(…, { halle: true | 'wagen' })`), ebenso die Ansagen der Fahrt; der Knopf 🔊 am Text liest klar vor. Der Raum hört auf Befehle
  (`stelle, kommt, rein, ab, halt …` in `raum3d.js`); beim Fahren steht der Zug, Station und Tunnel ziehen vorbei. Inhalte `werkzeuge/metro/*.py` →
  `python -X utf8 werkzeuge/metro_inhalt.py`; Modelle `werkzeuge/metro_blender/` (`LIESMICH.md`: verbindliche Lagen, neue Station).
  Seit 22.12. auch das **Café** (`module/cafe/`) als Raum aus Blender: zwei Modelle, Raum und Speisen (`werkzeuge/cafe_blender/`, `LIESMICH.md`: verbindliche
  Lagen). Was man in „Bestellen“ bestellt, stellt die App wirklich auf den Tisch (`auftischen`/`abraeumen`, `raum3d_speisen.js`); die Kreidetafel nimmt die Preise aus
  `inhalt.json`. Wörter, Speisekarte, Dialog dort weiter von Hand; nur das Drumherum (32) kommt aus `werkzeuge/cafe/umgebung.py` (`python -X utf8 werkzeuge/cafe_inhalt.py`).
  Seit 22.12. auch die **Schule** (`module/shkola/`) als Klassenzimmer aus Blender (`werkzeuge/schule_blender/`, `LIESMICH.md`: verbindliche Lagen) mit Lehrerin, sechs Kindern
  und der Stufe **„Unterricht läuft“** (`urok` = `kino.js` mit `kino.art: 'urok'`): zehn Anfängerstunden an der Wandtafel (Buchstaben, Zählen, Plus, Minus, Uhrzeit, Wer/Was,
  Geschlecht, Plural, Verben, Wo?), beim Entdecken läuft der Unterricht stumm (`raum3d_tafel.js`). Texte `werkzeuge/shkola/urok_<id>.py`, Reihenfolge und Zusammenbau
  `werkzeuge/shkola/stunden.py`, Kreidebilder `module/shkola/filme/<id>.js` (Werkzeug `kreide.js`), Drumherum (39) `werkzeuge/shkola/umgebung.py`; erzeugen mit
  `python -X utf8 werkzeuge/shkola_inhalt.py`, Tafelbilder ansehen mit `film_bilder.js <id> --modul shkola`.
  Seit 26.12. die **Universität von innen** (`module/vysotka/`) aus Blender (`werkzeuge/uni_blender/`, `LIESMICH.md`: verbindliche Lagen): Foyer, Hörsaal (durch die offene Tür) und
  Aufzug. In der Stufe „Aufzug“ steht man in der Kabine, die Tür geht auf der jeweiligen Etage auf (`aktion('aufzug' | 'etage' | 'tuer' | 'anzeige')`; ohne 3D weiter das gezeichnete Hochhaus).
  22 Wörter, 36 Drumherum, Etagen, Klickflächen, Figuren in `werkzeuge/universitet/*.py` → `python -X utf8 werkzeuge/universitet_inhalt.py`. Godot wurde geprüft und verworfen
  (gleiches Bild, 2–4-mal langsamer, 38 MB): neue Räume bleiben bei three.js.
  Seit 27.12. **29 Räume nach einem gemeinsamen Muster** (Inhalt `werkzeuge/haus/<raum>.py`, Raum `werkzeuge/haus_blender/<raum>.py`, Vertrag und Befehle `werkzeuge/haus_blender/LIESMICH.md`, App-Seite `static/raum3d_zimmer.js`):
  **Wohnhaus** (Knöpfe im Wohnhaus): prikhozhaya, stolovaya, spalnya, detskaya, kabinet, sportzal, zimniy_sad, masterskaya, cherdak, podval, sauna, garazh, sad. **Kreml**: kreml (Kathedralenplatz), dvorets, pressa; **Basilius**: khram, khram_vnutri.
  **Kitai-Gorod**: poliklinika, zubnoy, neotlozhka, politsiya, Hotel gostinitsa, nomer, restoran_gost. **Im GUM**: knizhny, zoomagazin mit akvariumy, bank. Jeder Raum hat neben Entdecken und Hören die Stufen **Geschichten** (`istoriya`, `geschichte.js`),
  **Aufträge** (`zadaniya`) und **Übungen** (`uprazhneniya`, `uebung.js`). Erzeugen: `python -X utf8 werkzeuge/haus_inhalt.py [<raum>]`; endgültiges Licht nur mit `node werkzeuge/haus_backen.js <raum>`.
  **Pressesaal:** nur belegte Aussagen mit Datum und Quelle (`werkzeuge/haus_blender/kreml_quellen.md`); keine Figur, kein Bild, keine Stimme realer heutiger Politiker, nichts erfinden.
  Ebenfalls seit 27.12. nach demselben Muster **20 weitere Orte** (Türen, Sonderstufen: `MODULE.md`): **St. Petersburg** (Anreise: Stufe `poezdka` im Zug → nevskiy, von dort ermitazh, koshki, russkiy_muzey, krepost,
  dostoevskiy, yusupov, kronshtadt, kinoatelye), **Bolschoi** (bolshoi, bolshoi_zal mit Stufe `spektakl`; Metro ab Universität), **Borodino** (borodino, borodino_muzey, ab Bahnhof), **Tankstelle** (zapravka; Autofahrt `avto` ab Garage),
  **Murmansk** (kpp, podlodka; Zug „Arktika“, dann Geländewagen), **Psychologische Fakultät** (psikhfak, psikhlab, psikhseminar, psikhkab; Aufzug der Universität). Quellen: `werkzeuge/{petersburg,bolschoi,borodino,murmansk,psychologie}/`.
  Strawinsky und Schostakowitsch sind geschützt (bis Ende 2041 bzw. 2045): nur eingebettete offizielle Videos, nie nachspielen. Raum abnehmen: `node werkzeuge/haus_abnahme.js <raum,raum> <ordner>` (Bildtafel, ansehen).
  Großes (Fassade, Bühne) braucht in `RAUM` einen festen Aussichtspunkt `ansicht`, sonst führt der Wegweiser zu dicht davor.
- Start: `start_gorod.bat` (App-Fenster per `--app`).

## Regeln
- Stimmen/Schlüssel NICHT kopieren: der Server reicht `../Vokabeltrainer/api-key.js`,
  `js/tts.js`, `js/azure-tts.js` unter `/geteilt/` durch.
- Ton erst nach dem ersten Klick (Autoplay-Sperre): `Stimmen.darfTon()`.
- Keine Tastatureingabe für Russisch — nur antippen, wählen, (später) sprechen.
- **Alles ist antippbar und hat einen Namen** (Wunsch des Nutzers, 08.12.2026 – gilt für jede künftige Erweiterung:
  neuer Raum, neues Gebäude, neue Möbel). In einem 3D-Raum zeigt beim Entdecken jeder Gegenstand und jede Fläche
  ihre Vokabel: nicht nur die Wörter der Stufen, auch Boden, Wände, Decke, Lampen, Fenster, Türen, Schilder,
  Abfalleimer, Bänke, Nebenfiguren. Die Wörter stehen als `umgebung` im Inhaltsskript (Genus, Beispielsatz,
  Hinweis), der Bauplan meldet nur die Flächen (`k.zone('<id>', quader)`, Boden über `boden: '<id>'`). Vor dem
  Melden per Raster prüfen, dass kein Tipp ins Leere geht **und das richtige Wort kommt** (`--woerter`). Vorbild: Flughafen. Einzelheiten in `MODULE.md`.
- **Niemand soll suchen müssen** (Wunsch des Nutzers, 12.12.2026: „es geht um Russisch lernen, nicht um Labyrinth
  suchen“): Wo man im Raum etwas finden muss, gibt es einen Knopf, der immer zum Ziel führt (`ctx.fuehreZu(id)`:
  hingehen, hinschauen, Pfeil). Gilt für jede neue Stufe und jeden neuen Raum; nach Änderungen an einem Raum prüfen,
  dass das Hinführen für jedes Wort und jedes Drumherum ankommt. Einzelheiten in `MODULE.md`.
- **Übersetzung zuerst** (Wunsch des Nutzers, 12.12.2026): In jeder Erklärung steht die schlichte deutsche Übersetzung
  am Anfang und hervorgehoben, Regel und Einzelheiten erst darunter und kleiner. Umgesetzt in `kern.js`
  (`wortHtml`, `stelleHtml`: Kasten `.gb-ueb`; `G.hinweisHtml` für Hinweise zu falschen Antworten – hat die Antwort
  kein `de`, steht dort Wort für Wort, was das Wörterbuch kennt). Neue Bausteine nutzen dieselben Helfer.
  Seit 14.12.: **Jede russische Antwort braucht ein `de`** – auch jede falsche (Bedeutung dessen, was sie sagt; der
  Fehler steht im `hinweis`), sonst sieht der Nutzer nur die Wortreihe. Prüfen: `node werkzeuge/uebersetzung_pruefen.js`
  (muss „Alles übersetzt.“ melden; zur Laufzeit erzeugte Antworten wie in `rechnen.js` sieht es nicht). Die Wortkarte
  zeigt oben groß die Übersetzung des ganzen Satzes (`satzDe`), darunter „Das Wort: …“.
- **Erklärungen umfassen immer den ganzen Satz** (Wunsch des Nutzers, 26.12.2026): nie nur ein, zwei Stellen, sondern Übersetzung und dann jedes Stück des Satzes
  (im Kern automatisch für jeden `G.satz()` und jede Wortkarte; Filme mit eigenen Texten in `werkzeuge/{gostinaya,mavzoley,shkola}/erklaerungen.py`, Pflicht für jede neue Szene). Ein angetippter Satz wird vorgelesen und hält einen laufenden Film an.
- **Jede Sprechblase hat einen Wiederholen-Knopf** (Wunsch des Nutzers, 22.12.2026): überall, wo eine Figur etwas sagt (Blase im Bild,
  Gesprächszeilen, Weras Blasen), `G.hoerKnopf(text, stimme)` einsetzen; prüfen mit `node werkzeuge/sprechblasen_pruefen.js`.
- Russische Texte mit Betonungszeichen (U+0301); die Sprachausgabe entfernt sie.
- Personalien/Adressen in Inhalten nur erfunden.
- Nach jeder Erweiterung (Gebäude, Stufe, Inhalte, Grammatikregeln) prüft ein Sprachlehrer-Agent – erfahrener
  Didaktiker für Russisch als Fremdsprache – alle Erklärungen im Satzzusammenhang
  (`node werkzeuge/grammatik_pruefen.js [regel-id]`) und überarbeitet sie, wo nötig: Passt die Erklärung zur
  Stelle, ist die Regel vollständig, widersprechen sich Regeln oder Module, werden falsche Antworten richtig erklärt?
- Tests: headless mit puppeteer-core aus `../Vokabeltrainer/node_modules`, gegen
  einen eigenen Testserver (`GOROD_PORT=5090`, `GOROD_DATEN=<scratchpad>`), Screenshots
  ansehen (Design-Loop, siehe frontend-design.md). Den Server des Nutzers nie beenden.
