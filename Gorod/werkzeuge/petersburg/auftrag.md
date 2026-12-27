# Bauaufträge Petersburg und Bolschoi (27.12.2026)

Gemeinsame Regeln für alle vier Aufträge:
- Bauweise wie die 29 Räume: `werkzeuge/haus_blender/LIESMICH.md` (auch „Klickflächen und Grenzen“), Inhalt `werkzeuge/haus/<raum>.py`, Raum `werkzeuge/haus_blender/<raum>.py`. Die Räume sind in `werkzeuge/haus_inhalt.py` (`STADT`) schon angemeldet; dort nichts ändern, `nebenan` steht im Inhaltsskript. Solange ein Nachbar noch fehlt, prüft man mit den vorhandenen.
- Fakten nur aus `werkzeuge/petersburg/quellen.md` bzw. `werkzeuge/bolschoi/quellen.md`. Fehlt eine Angabe oder steht dort „noch prüfen“: selbst nachschlagen (WebSearch), Fundstelle in der Quellendatei ergänzen, sonst weglassen. Nichts erfinden; erfundene Figuren sind erlaubt, reale heutige Personen nicht darstellen.
- Bilder und Kunstwerke selbst gemalt (`malen/<raum>.js`), keine fremden Bilddateien. Keine fremden Aufnahmen, keine geschützte Musik (Strawinsky bis Ende 2041, Schostakowitsch bis Ende 2045).
- Grenzen: höchstens 45 Stoffe, ca. 130 Zeichenaufrufe, 30–70 Tsd. Dreiecke, `modell/<raum>.json` unter 350 KB, keine zusätzlichen Lampen.
- Alles antippbar mit dem richtigen Wort (Ziel ab 93 %), kein Tipp ins Leere, Hinführen zu jedem Wort. Jede russische Antwort hat `de`, jede falsche einen `hinweis` (Fall und Grund zuerst, dann die Endung). Betonungszeichen U+0301. Keine Tastatureingabe. Wiederholen-Knopf an jeder Sprechblase.
- Wörterbuch: eigene Datei `werkzeuge/woerterbuch/teil_haus_<raum>.py`; Sätze: eigene Datei nach dem Muster in `werkzeuge/saetze/`. Gemeinsame Dateien nur mit kleinen, gezielten Änderungen, CRLF erhalten, nichts mit sed bearbeiten.
- Backen nur als Entwurf (`backen.py -- <raum> --entwurf`; ohne `--entwurf` startet ein endgültiger Lauf!). Das endgültige Licht macht die Hauptsitzung. 3D-Prüfungen laufen über die Warteschlange des Prüfstands, Server Port 5090; Port 5083 gehört dem Nutzer und bleibt unberührt. Nichts committen. Keine fremden Prozesse beenden.
- Zuerst den Raum im Bild ansehen (eigene Vorschaubilder), dann Klickflächen und Texte. Lange Läufe in Teile zerlegen.
- Meldung am Ende: was gebaut ist, Messwerte der Prüfung, was offen ist, was nicht angesehen wurde.

## 1 Zugfahrt Moskau – St. Petersburg (Modul `poezd`)
Neue Stufe „Fahrt nach St. Petersburg“ (`poezdka`), als erste Stufe des Zuges und vom Bahnsteig aus erreichbar. Vorbild für Ablauf und Raumbefehle: `static/bausteine/metro.js`. Eigener Baustein, eigenes Inhaltsskript.
- Wahl: Nachtzug (Schlafwagen, Kupé) oder Tageszug (Sitzwagen); beide im vorhandenen Zug. Keine Zugnummern und Fahrzeiten ohne Beleg.
- Halte und Strecke belegen (Twer, Bologoje …) und in `quellen.md` eintragen. Zwischen den Halten zieht die Landschaft vorbei; an den Halten steht der Zug an einem Bahnsteig mit Stationsschild. Dazwischen kleine Szenen: Fahrkarte zeigen, Tee, Gespräch mit Mitreisenden, Durchsagen, kurzer Ausstieg, morgens wecken und Bettwäsche abgeben.
- Grammatik: из Москвы́ в Санкт-Петербу́рг, че́рез + Akkusativ, прие́хать/прое́хать/подъе́хать/вы́йти, Uhrzeiten.
- Ankunft Moskauer Bahnhof, Knopf „Вы́йти в го́род“ → Modul `nevskiy`; Rückfahrt von dort in den Zug und nach Moskau. Solange `nevskiy` fehlt, Ankunft ohne diesen Knopf. Jederzeit sichtbarer Ausweg.

## 2 Newski-Prospekt (`nevskiy`)
Außenraum wie `kreml`/`khram`: gestauchter, begehbarer Abschnitt mit Moskauer Bahnhof am einen und Admiralität am anderen Ende; dazwischen Anitschkow-Brücke mit den Pferden, Gostiny Dwor, Singer-Haus, Kasaner Kathedrale, ein Kanal, ein Café. Winterabend oder helle Nacht, was besser aussieht.
Lektionen: Ankunft und nach dem Weg fragen · Peter gründet die Stadt · Weiße Nächte und Brücken · Die Pferde von Klodt · Singer-Haus/Dom Knigi · Gogols „Newski-Prospekt“ (nur eigene einfache Nacherzählung). Übungen: Wegbeschreibung, Bewegungsverben, Lagewörter, Paare.
`nebenan`: poezd (Rückfahrt), ermitazh. Platz für spätere Türen lassen (Russisches Museum, Festung, Dostojewski, Jussupow-Palais).

## 3 Eremitage (`ermitazh`) und Katzenkeller (`koshki`)
`ermitazh`: Jordantreppe und ein Bildersaal; angedeutete, selbst gemalte Fassungen bekannter Bilder mit ehrlicher Beschriftung. Lektionen: Katharina kauft Bilder · Ein Bild beschreiben · Rembrandts verlorener Sohn · Die Pfauenuhr · Im Museum (Karte, Garderobe, „Не тро́гать!“). Übung Bildbeschreibung (на пере́днем пла́не …).
`koshki`: Dem Nutzer WICHTIG. Kellergewölbe mit Rohren, Körben, Leitern, Napfregal, Futterküche, Krankenecke; mindestens acht verschiedene Katzen, jede mit Namen, eigenem Fell und klarem Gesicht, in der Art der Tiere im Zoofachgeschäft (`zoomagazin`: glattes Fell, keine Streifenfehler). Freiwillige als erfundene Figuren. Lektionen: Ein Tag im Keller · Futter zubereiten · Peter, Elisabeth, Katharina und die Katzen · Die Blockade und die Katzen aus Jaroslawl (als Überlieferung kennzeichnen) · Eine Katze aufnehmen · Tag der Katze. Übungen: Wer ist wer? · Wer frisst was? · Näpfe verteilen · Fragebogen. Der Verein ist nicht gegengeprüft: „Freiwillige und Freunde des Museums“ schreiben oder belegen.
`nebenan`: ermitazh ↔ koshki, ermitazh → nevskiy.

## 4 Bolschoi (`bolshoi`, `bolshoi_zal`)
`bolshoi`: Foyer mit Kasse, Garderobe, Treppe, Buffet, Programmheften. `bolshoi_zal`: Zuschauerraum in Rot und Gold mit Rängen, Leuchter, Orchestergraben, Bühne mit Vorhang.
Eigene Stufe „Aufführung“ (`spektakl`) im Saal, auf Grundlage von `kino.js` (`kino.art: 'teatr'`; Vorbilder: Mausoleum-Kino, Wohnzimmer-Fernseher, Schultafel): Vorhang auf, gemalte bewegte Szenen auf der Bühne, Erzähler, Untertitel, Fragen, Ganzsatz-Erklärungen je Szene. Zuerst: Schwanensee, Nussknacker, Boris Godunow, Bilder einer Ausstellung. Danach, ohne die Musik nachzuspielen: Feuervogel, Petruschka, Frühlingsopfer, Lady Macbeth (Handlung und Geschichte des Skandals; Klang höchstens über ein eingebettetes offizielles Video mit Internet-Hinweis, Vorbild App `..\Lieder`; sonst still). Musik zu den freien Werken selbst setzen wie `werkzeuge/supermarket_musik.py`, nur aus gemeinfreien Notenausgaben.
Lektionen: Karten kaufen · Garderobe und Platz · Schwanensee fiel durch · Skandal in Paris 1913 · „Chaos statt Musik“ 1936 · Lenas erste Probe. Übungen: Reihe und Platz (Ordnungszahlen, Präpositiv), Meinung sagen, Handlung ordnen.
Fassade in der 3D-Stadt (Säulen, Quadriga) am reservierten Platz `bolshoi` in `static/stadt3d.js` (`BAUER`). `nebenan`: bolshoi ↔ bolshoi_zal. Die Metrofahrt ab Universität kommt danach als eigener Auftrag.
