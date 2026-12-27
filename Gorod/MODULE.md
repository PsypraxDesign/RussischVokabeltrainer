# Modul-Beschreibung (Vertrag zwischen Kern und Gebäude)

Jedes Gebäude ist ein Ordner unter `module/<id>/` (id: Kleinbuchstaben, Ziffern,
`-`, `_`). Der Server prüft jedes Modul beim Start (`pruefe_modul` in
`server.py`); Module mit Fehlern erscheinen nicht auf der Karte, die Fehler
stehen auf der Startseite.

```
module/cafe/
  modul.json     – Steckbrief
  inhalt.json    – Wörter, Menü, Dialog
  grafik/
    aussen.svg   – Fassade für die Straße
    innen.svg    – Innenraum mit Klickflächen
```

## modul.json

| Feld | Pflicht | Bedeutung |
| --- | --- | --- |
| `titel` | ja | `{ "ru": "кафе́", "de": "Café" }` |
| `praeposition` | ja | `в`, `во`, `на` oder `у` (Я иду́ в/на …; bei `у` ist `satz_hin` Pflicht) |
| `satz_hin`, `satz_hin_de` | nein | gesprochen beim Hineingehen |
| `stufen` | ja | Reihenfolge der Bausteine: `entdecken`, `hoeren`, `dialog`, `bezahlen`, `wo`, `etagen`, `aufzug`, `fahrt`, `poezdka`, `avto`, `dopros`, `kino`, `televizor`, `urok`, `spektakl`, `pass`, `gepaeck`, `zoll`, `fahrplan`, `fahrkarte`, `zug`, `einkaufen`, `theke`, `kasse`, `stundenplan`, `unterricht`, `anprobe`, `rechnen`, `literatur`, `wege`, `durchsagen`, Zug: `platz`, `verstauen`, `tee`, `provodnitsa`, `sosedi`, `klasse`; Mode: `naryad`, `kto`, `poryadok`, `vozvrat`, `atele`; Küche: `produkty`, `kochen`, `zeiten`, `vkus`, `zdorovye`, `stol`, `obed`; Bad: `utro` (Morgenroutine, auftrag.js, Ziele `ziel-u-<wort>`, Inhalt `werkzeuge/vannaya/utro.py`); Zimmer des Wohnhauses: `istoriya`, `zadaniya`, `uprazhneniya` |
| `grafik` | ja | `{ "aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg" }` |
| `stufen_titel` | nein | eigene Namen in der Stufenleiste, z. B. `{ "einkaufen": "Ranzen packen" }` |
| `farbe` | nein | Akzentfarbe des Gebäudes |
| `breite` | nein | Breite der Fassade auf der Straße in px (Standard 215) |
| `in_stadt` | nein | `false`: kein Haus in der 3D-Stadt (nicht in `FREIE_PLAETZE`, kein Metro-Ziel) – das Modul steht nur auf der gezeichneten Straße und wird von anderen Modulen aus geöffnet (`Gorod.oeffneModul(id, satz, satzDe)`, z. B. Zug vom Bahnsteig). Der Server reicht das Feld durch. |
| `nebenan` | nein | `[{ "id": "kukhnya", "zeichen": "🍲", "ru": "На ку́хню", "de": "mit Wera kochen" }]`: Knöpfe neben dem Titel, die in ein anderes Modul führen (Wohnhaus ↔ Küche) |

Stufenleiste: Module mit mehr als 8 Stufen (Zug: 10) bekommen die Klasse `.stufen.viele` – die Leiste bricht um und wird enger.

## inhalt.json

- `woerter[]`: `id`, `ru` (mit Betonung ◌́), `de`, `hotspot` (Pflicht);
  `genus` (`m`/`f`/`n`/`pl`), `satz`, `hinweis` (optional). `de_zahl: "sg"`, wenn das russische
  Wort Plural ist, das deutsche aber nicht (часы́ = die Uhr) – für die übersetzte Frage „Wo ist …?“.
- `menue[]` (für Dialog/Bezahlen): `id`, `ru`, `de` (im Akkusativ-Sinn: „einen Tee“),
  `art` (frei wählbar, z. B. `getraenk`/`essen`/`extra`), `preis` (₽), optional `akk`
  (russischer Akkusativ, wenn er sich vom Nominativ unterscheidet: „минера́льную во́ду“),
  `auf_dem_tisch` (SVG-id), `hinweis`.
- `arten{}`: Überschriften der Speisekarte je Art, `{ "getraenk": { "ru": "Напи́тки", "de": "Getränke" } }`.
- `raeume[]` (optional, z. B. Wohnhaus): `id`, `ru`, `de`, `wo` (Präpositiv: „на ку́хне“), `wo_de`,
  `etage`, `etage_de`, `ansicht` [x, y, Breite, Höhe] im Bild, `hinweis`. Jedes Wort bekommt dann
  `raum`. Im Bild ist jedes Zimmer eine `<g id="raum-<id>" class="raum">` mit einer Fläche
  `class="raum-flaeche"`. Ermöglicht Zoom ins Zimmer und die Stufe `wo` („Wo ist das?“).
  `uebersicht`: Beschriftung des Zurück-Knopfs (z. B. „Ganzes Haus“).
  `etage_nr` (1 = Erdgeschoss) für die Stufe `etagen` (Stockwerke im Haus); `schild` [x, y]
  setzt das Namensschild (nötig bei nicht rechteckigen Räumen wie dem Dachboden).
- `entdecken_hinweis`: Text im leeren Wimmelbild.
- `etagen` (für die Stufe `aufzug`, optional): `haus` (Schild am Tastenfeld), `stockwerke` (bis 20),
  `bewohner[]` {`ru`, `de`} für Sätze wie „Ба́бушка живёт на пя́том этаже́“ oder `ziele[]` {`n`, `ru`, `de`, `schild`, `zeichen`, `farbe`}
  mit fester Etage, `verb`, `verb_de`, `falle` (Universität). Kann der 3D-Raum Aufzug fahren, steht man in der Kabine
  (`module/vysotka/raum3d.js`); sonst legt die Stufe ein
  Hochhaus mit Aufzug über das Bild; Ordnungszahlen liefert `Zahlwort.ordinal(n, 'nom'|'praep'|'gen')`.
- `tafel`: was auf die Kreidetafel im Bild passt, `{ "titel": "Напитки", "arten": ["getraenk"] }`.
- `dialog`: `start`, `figuren` (`stimme`: `weiblich`/`maennlich`, `name`, `blase` {x, y}
  als Anteil der Bildgröße, `seite: "links"` für Figuren am rechten Rand), `auftraege[]` (`de`, `teile[]` = Menü-ids), `knoten{}`.
  Knoten: `sprecher`, `text`, `de`, dann `optionen[]` oder `auswahl`
  (`art`, `muster` mit `{ru}`, `muster_de` mit `{de}`), `weiter`, `aktion`
  (`servieren`, `bezahlen`). Platzhalter im Text: `{summe}`, `{summe_de}`.
  Option: `text`, `de`, dann `weiter` oder `hinweis` (unpassend → Hinweis, bleibt)
  oder `ende: true`; optional `zahlart` (`bar`/`karte`).
  `auswahl`: Platzhalter `{akk}` (Akkusativ, sonst `ru`) oder `{ru}`; `wiederholen: true`
  fragt nach jeder Wahl erneut (für Extras), `abschluss` = Schluss-Option („Э́то всё“),
  richtig erst, wenn alles dieser Art vom Zettel bestellt ist.
  `dialog.zahlarten: true` würfelt pro Auftrag „bar“ oder „mit Karte“ aus; bei `aktion:
  "bezahlen"` öffnet sich dann Barkasse oder Kartenterminal (abgelehnt → bar).
  Für Gespräche, die keine Bestellung sind (Termin am Telefon, `psikhkab`): `dialog.titel` (Überschrift statt „Bestellen“), `zettel`
  (statt „Bestelle“), `knopf` (statt „Noch einmal bestellen“), `ergebnis` (Schlusssatz mit `{auftrag}`; dann ohne Summe und ohne
  Zählung in `stand.bestellungen`).

- `reise` (für die Schalter-Stufen `pass`, `gepaeck`, `zoll`, `fahrkarte`, `zug`, `theke`, `kasse`,
  Baustein `schalter.js`):
  `figuren` (wie beim Dialog; `erzaehler` für Erzählsätze), `reisende[]` und `szenen{<stufe>}`.
  Reisende(r): `id`, `geschlecht` (`m`/`f`, bestimmt die eigene Stimme), `pass` {`familie`, `imya`,
  `otchestvo`, `geburt`}, `gepaeck` {`art`: `chemodan`/`sumka`/`ryukzak`, `farbe`, `gross`},
  `zettel{<stufe>: [Zeilen auf Deutsch]}`, `p{}` (Platzhalter `{…}` für Texte) und
  `felder{}` = `{ richtig: {text, de}, falsch: [{text, de, hinweis}] }`.
  Szene: `titel`, `zettel_titel`, `geschafft`, `start`, `knoten{}`, wahlweise `danach` {`modul`, `knopf`, `ru`, `de`}
  (Knopf am Ende der Szene, der in ein anderes Modul führt – Bahnhof „Im Zug“ → `poezd`). Knoten: `sprecher`, `text`, `de`,
  dann `optionen[]` (wie beim Dialog) oder `feld` (Antworten aus dem Feld der Reisenden),
  `weiter`, `pause` (ms), `aktion`: `stempel` (Pass), `bezahlen` (Kasse/Terminal, braucht
  `reisende[].preis`, optional `posten` als Text oder [{ru, preis}]), `drucken` (Fahrkarte erscheint),
  `scannen` (Waren aus `posten` laufen mit Piep über den Scanner). `reise.start_stufe`: wo eine
  neue Reise beginnt (Supermarkt: `einkaufen`). Optionen mit `zahlart`
  (`bar`/`karte`) werden gegen `reisende[].zahlart` geprüft. Statt `pass` kann eine Reise eine
  Fahrkarte `bilet` {`poezd`, `abfahrt`, `datum`, `ziel`, `wagen`, `mesto`, `klasse`, `preis`} haben;
  `szene.bilet_drucken: true` zeigt sie erst nach `drucken`. `reise.neu_knopf` beschriftet den
  Knopf für die nächste Reise. Eine Reise gilt für alle Schalter, bis man
  „Neue Reise“ wählt. Erzeugt werden Flughafen, Bahnhof und Supermarkt per Skript (`werkzeuge/aeroport_inhalt.py`,
  `werkzeuge/vokzal_inhalt.py`, `werkzeuge/supermarket_inhalt.py`, `werkzeuge/shkola_inhalt.py`, `werkzeuge/zhenskaya_inhalt.py`, `werkzeuge/muzhskaya_inhalt.py`), damit alle Formen
  einheitlich sind – Namen und Daten der Reisenden sind erfunden.

- **Schalter-Stufen im Zug** (`tee`, `provodnitsa`, `sosedi`, `klasse`; derselbe Baustein `schalter.js`, Inhalt wie `reise`
  oben, Szenen unter `reise.szenen.<stufe>`; Server prüft sie wie die übrigen Schalter-Stufen). „Weiter“ am Ende führt zur
  nächsten *Schalter*-Stufe des Moduls (Stufen dazwischen wie `dialog` oder `durchsagen` werden dabei übersprungen).
- `auftrag` (Stufen `platz` und `verstauen`, Baustein `auftrag.js`): im 3D-Raum durch den Zug gehen und ein **Ziel**
  antippen. Schema:
  ```
  "auftrag": {
    "ziele": { "ziel-m7-5": { "ru": "ваго́н 7, ме́сто 5 — ни́жнее", "de": "Wagen 7, Platz 5 – unten" }, … alle Ziele },
    "platz":     { "titel", "text" (deutsche Einleitung), "runde": 8, "aufgaben": [ … ] },
    "verstauen": { "titel", "text", "runde": 8, "aufgaben": [ … ] }
  }
  Aufgabe: { "id", "ru" (wird vorgelesen und gezeigt), "de", "ziel": "ziel-…", "hinweis" (deutscher Tipp),
             "karte"?: { "poezd", "wagen", "mesto", "klasse", "ziel_ort" }   (Fahrkarte oben in der Tafel, nur platz),
             "ding"?: "chemodan" (verstauen; geht an den Raum), "danach"?: { "ru", "de" } (Satz nach dem Treffer),
             "falsch"?: { "wagen", "seite", "hoehe", "<ziel-id>" } (Erklärungen, deutsch) }
  ```
  **Ziele je Stufe:** Jede Auftrags-Stufe schaltet nur ihre eigenen Ziele ein – `ziel_muster` im Stufenblock (Regex-Text,
  z. B. platz `"^ziel-m\\d"`, verstauen `"^ziel-(?!m\\d)"`); ohne Muster gelten die `ziel` der Aufgaben und die
  `ziel-…`-Schlüssel in `falsch`. Der Baustein ruft `ctx.zieleSetzen(ids)` (Raum: `raum.zieleSetzen(ids)`; inaktive Ziele
  gibt es nicht – Tipp, `tippTest`, Markierung; Bild: Klasse `ziel-aus`). Der Raum akzeptiert als dritten Wert von
  `stufe(name, antippbar, ziele)` auch ein Array von ids. Der Server prüft, dass das Muster gültig ist und ein Ziel trifft.
  Ablauf je Aufgabe: Satz wird vorgelesen und über `Gorod.satz()` gezeigt (Wörter/Grammatik antippbar); Knöpfe
  „Nochmal hören“, „Übersetzung“ (Hilfe) und „💡 Tipp“ (Hilfe; erst der `hinweis`, beim zweiten Mal Rahmen und Pfeil am
  Ziel; wer dreimal danebenliegt, bekommt den Pfeil von selbst). Treffer: grüne Markierung, `danach` wird gezeigt und
  gesprochen, „Weiter“. Falsch: rote Markierung und Rückmeldung „Das ist <Name> – <Name de>“ (`ziele[id]`) plus Erklärung.
  Die Erklärung wählt der Baustein so: `falsch[<angetippte id>]`; sonst bei `platz` aus der id `ziel-m<wagen>-<nr>`
  (ungerade = unten, gerade = oben; Wagen 9 = Sitze ohne Höhe, Wagen 5 nur untere Liegen; Seitenplätze 49–54 zählen als
  Paare 49/50, 51/52, 53/54): anderer Wagen → `falsch.wagen`; richtiger Wagen, gleiches Abteil und gleiche Seite, aber
  unten/oben vertauscht → `falsch.hoehe`; sonst im richtigen Wagen → `falsch.seite`; zuletzt `hinweis`. Bei `verstauen`
  `falsch[<ziel-id>]`, sonst `hinweis`. Ergebnis mit Sternen (≥ 85 % auf Anhieb = 3, ≥ 60 % = 2; „auf Anhieb“ = ohne Fehler
  und ohne Hilfe), bestes Ergebnis in `stand.module.<id>.auftrag_bestes.<stufe>`, Knöpfe „Noch eine Runde“ (andere
  Aufgaben zuerst) und „Weiter“. Der Server prüft: `ziele` (id beginnt mit `ziel-`, ru, de, **Klickfläche
  `ziel-…` im Ersatzbild**), je Stufe titel/text/aufgaben, jede Aufgabe id (eindeutig), ru, de, ziel (steht in `ziele`),
  hinweis, `falsch`-Schlüssel mit `ziel-` müssen bekannte Ziele sein.
- **Mode: `kto`, `poryadok`** (Damen- und Herrenmode, ebenfalls `auftrag.js`, `ziele: true`; Blöcke `auftrag.kto` / `auftrag.poryadok`,
  Ziele in `auftrag.ziele`, Schema wie `platz`/`verstauen`; Stufennamen „Wer ist das?“ / „Aufräumen“):
  - `kto` („Найди́те же́нщину в кра́сном пальто́ и чёрной ша́пке.“): eine **Person** antippen, Ziele `ziel-k-<id>`. Ohne
    `ziel_muster` sind alle `ziel-k-…` aktiv (nicht nur die der Aufgaben, sonst wären falsche Personen nicht antippbar).
    `danach` = Satz der Person („Да, э́то я!“), `falsch["ziel-k-…"]` erklärt, was die Angetippte trägt. Keine Raum-Aktion.
    Im Ersatzbild tragen Personen, die es nur in dieser Stufe geben soll, die CSS-Klasse `nur-ziel` (`<g id="ziel-k-vera"
    class="hotspot ziel nur-ziel">`): außerhalb der Auftrags-Stufen ist `display: none`.
  - `poryadok` („Пове́сьте пальто́ на ве́шалку.“ – вешать/класть/ставить + Akkusativ: wohin?): einen **Ort** antippen
    (`ziel-veshalka`, `ziel-polka` …), `danach` „Тепе́рь пальто́ виси́т на ве́шалке.“ (wo? + Präpositiv). `ding` ist hier ein
    **Objekt** `{ "wort": "<wort-id>", "art": "<ART>", "farbe": "#rrggbb" }` (der Server prüft es). In der Tafel zeigt eine kleine
    Zeichnung („In deiner Hand“), was man hält; der Raum bekommt `aktion('poryadok', { hand: ding })` zu Beginn jeder Aufgabe,
    `aktion('poryadok', { ziel, ding })` beim Treffer, `aktion('poryadok', null)` räumt ab. Alle Orte sind aktiv.
  Bei `kto`/`poryadok` heißt das Ergebnis „auf Anhieb gefunden“ bzw. „… richtig aufgeräumt“; Texte wie „Fahrkarte“ oder
  „Gepäck“ kommen nicht vor (die Fahrkartenkarte gibt es nur bei `platz`).
- **Mode: `naryad` – Einkleiden** (Baustein `naryad.js`, `klickbar: true`; Damen und Herren): Man hört „Наде́ньте на манеке́н
  си́нее пла́тье и чёрные ту́фли.“ (Herren: den Anlass, „Ива́н идёт в теа́тр …“), sucht die Sachen im Raum und tippt sie an; sie
  erscheinen auf einer gezeichneten **Papierpuppe** in der Tafel (und auf der Schaufensterpuppe im Raum). „Гото́во“ prüft.
  ```
  "naryad": {
    "titel", "text" (deutsche Einleitung), "runde": 6, "figur": "f" | "m",
    "puppe_ru": "На манеке́не", "puppe_de": "Auf der Schaufensterpuppe",
    "teile": { "<wort-id>": { "art": "<ART>", "farbe": "#rrggbb", "akk": "си́нее пла́тье", "akk_de": "das blaue Kleid" }, … },
    "aufgaben": [ { "id", "ru", "de", "soll": [["plate_sinee"], ["tufli","sapogi"]], "hinweis",
                    "falsch"?: { "<wort-id>": "Erklärung" }, "danach"?: { "ru", "de" } } ]
  }
  ```
  `teile`-Schlüssel sind ids aus `woerter` (angetippt wird deren `hotspot`; Nominativ steht dort). `soll` = Gruppen, aus
  jeder genau ein Teil; mehrere Einträge einer Gruppe sind Alternativen im **gleichen Slot**; Gruppen einer Aufgabe dürfen
  sich in den Slots nicht überschneiden (der Server prüft das). ARTEN: `kleid rock hose jeans pulli bluse hemd jacke mantel
  anzug sakko schal krawatte guertel muetze handschuhe pumps schuhe stiefel tasche socken`. Slots (ein neues Teil im selben Slot
  ersetzt das alte): kleid → oben+unten; anzug → jacke+unten; rock/hose/jeans → unten; pulli/bluse/hemd → oben; sakko → jacke;
  mantel/jacke → mantel; schal → hals; krawatte → kragen; guertel → taille; muetze → kopf; handschuhe → haende;
  pumps/schuhe/stiefel → fuesse; socken → socken; tasche → tasche.
  Ablauf: Satz (`Gorod.satz`, 🔊), Knöpfe „Übersetzung“, „💡 Tipp“ (beim zweiten Mal Rahmen/Pfeil am nächsten fehlenden Teil), „🧭
  Hinführen“ (zum nächsten fehlenden Teil) und – nur im 3D-Raum – „👀 Puppe ansehen“. Antippen zieht an (Chip „На манеке́не:
  …“ mit × zum Ausziehen; nochmaliges Antippen sagt nur an). „Гото́во“: falsche Teile werden einzeln genannt (Name – deutsch, dann
  `falsch[<id>]` oder ein allgemeiner Satz), Fehlendes beim ersten Mal nur als Anzahl, ab dem zweiten Mal mit Namen. Sterne wie bei
  `auftrag.js` (auf Anhieb = ohne Fehler und Hilfe), bestes Ergebnis `stand.naryad_bestes`. **Raum:** bei jeder Änderung
  `aktion('naryad', { teile: [{ id, art, farbe }…], neu: '<wort-id>' | null })` (immer die ganze Liste, am Anfang jeder Aufgabe leer),
  `aktion('naryad', null)` beim Verlassen, `aktion('naryad_hin')` = Knopf „Puppe ansehen“.
  Dieselben Kleidungszeichnungen stehen als `Gorod.kleidung` (`puppe`, `symbol`, `ersetze`, `slotsVon`) allen Bausteinen offen.
- **Mode: `vozvrat` (Umtausch, Damen) und `atele` (Maßatelier, Herren)**: Schalter-Stufen (`schalter.js`, Szenen unter
  `reise.szenen.<stufe>`). Neu für jeden Knoten: wahlweise `"raum": "<name>"` (Text oder Liste) → sobald der Knoten beginnt, geht
  `ctx.raum3d.aktion('<name>', { wer: <Reisende(r)>, knoten: '<id>' })` an den Raum (ohne 3D-Raum nichts; Fehler des Raums
  stören das Gespräch nicht). Namen: `vorhang_zu`, `vorhang_auf`, `spiegel` (Kundin/Kunde steht mit `wer.anprobe` im Spiegel),
  `spiegel_passt` (dasselbe, jetzt passend), `spiegel_weg`, `massband` (nur atele), `stoff` (Stoffballen `wer.stoff` rollt aus, nur
  atele), `tresen` (das zurückgebrachte Teil `wer.zurueck` liegt auf dem Kassentisch), `tresen_weg`. Beim Neustart der Szene
  („Noch einmal“) und beim Verlassen räumen `vorhang_auf`, `spiegel_weg`, `tresen_weg` auf (nur bei Szenen, die `raum` benutzen).
  Reisende: `anprobe` { `art`, `farbe`, `passt`: `klein` | `gross` }, `zurueck` { `art`, `farbe` }, `stoff` (#rrggbb) – der Server
  verlangt sie, wo ein Knoten sie braucht. In der Tafel ändert sich dadurch nichts. „Weiter“ am Ende führt zur nächsten
  Schalter-Stufe des Moduls; nach der letzten beginnt mit `reise.start_stufe` (Damen: `einkaufen`, Herren: `theke`; ohne Angabe die
  erste Schalter-Stufe) eine neue Reise.
- `stundenplan` (Stufe `stundenplan`, derselbe Baustein): statt `zuege` gibt es `spalten[]`, `zeilen[]`
  {`id`, `zellen[]`} und `raster` (CSS-Spalten); `stil: "kreide"` schreibt die Tafel mit Kreide.
  Fragen verweisen mit `zeile` auf eine Zeile. `einkaufen_text` passt die Texte des Einkaufs an
  (Schule: Ranzen packen). Schalter-`aktion: "klingeln"` lässt `element` (Standard `hs-zvonok`) wackeln.
- `fahrplan` (Stufe `fahrplan`, Baustein `fahrplan.js`): `titel` der Fallblatt-Tafel, `zuege[]`
  {`id`, `nr`, `ziel`, `zeit`, `weg`, `status`, `verspaetet`} und `fragen[]` {`zug`, `text`, `de`,
  `richtig` {text, de}, `falsch` [{text, hinweis}]}. Eine Runde = 8 Fragen, möglichst je ein Zug.

- Stufe `einkaufen` (Baustein `einkaufen.js`): nutzt `reise.reisende[].liste` [{`ware` (Wort-id mit
  Klickfläche), `menge`, `text` (z. B. „три я́блока“), `de`, `bild` (Emoji)}] und `liste_satz` (wird
  vorgelesen). Jedes Antippen im Bild legt eins in den Korb; „Prüfen“ vergleicht die Mengen.
  Wörter mit `an_der_theke: true` bekommen den Hinweis „gibt es gleich an der Theke“.
  Bausteine mit `klickbar: true` machen das Bild antippbar (Mauszeiger).

- `rechnen` (Baustein `rechnen.js`): `nomen[]` {`id`, `ru` [1, 2–4, 5+], `g`, `de` [Sg, Pl], `bild`} und
  `aufgaben[]` {`op` (+/−), `nomen` [ids], `text`, `de` (Platzhalter {a} {b} {pl} {a_de} {b_de} {pl_de}),
  `a`/`b` [von, bis]}. Hör- und Leseaufgaben erzeugt der Baustein selbst (Zahlwort.js).
  Grammatik zum Antippen: Im `text` markiert `[Wörter|schlüssel]` eine Stelle, die Erklärung steht in
  `grammatik` {schlüssel: {`titel`, `text`}} (`\n` = Absatz). Enthält die Stelle {a}/{b}, wird die
  Zahlregel `zahl_1` / `zahl_2_4` / `zahl_5` / `zahl_11_14` ({menge}, {zahlwort}, {klingt}, {falle}) plus die
  Übersicht `zahl_alle` ({eins} {f1} {f2} {f5} = Formen des Nomens) angehängt. `person` {de, nom, gen, regel}
  einer Aufgabe füllt {p_de} {p_nom} {p_gen} {p_regel}. Der Server meldet fehlende Schlüssel.
- `durchsagen` (Stufe „Durchsagen“, Baustein `durchsage.js`, Flughafen und Bahnhof): `titel`/`titel_de` der Abflugtafel,
  `stufe_titel`, wahlweise `spalten` [5 Überschriften der Tafel ohne 3D] und `klassen` {Statustext: `spaet`|`aus`|`los`|`neu`}
  (Bahnhof: Zug-Spalten; die Schlüssel `fluege`, `flug`, `gate` bleiben auch für Züge, `gate` = Gleis), `stimme_ersatz` [[aus, ein]] (wie die Stimme vorliest: „GD“ → „Гэ-Дэ“), `fluege[]` {`id`, `nr`, `ziel`,
  `zeit`, `gate`, `status`} und `ansagen[]` {`id`, `flug`?, `ru`, `de`, `status`? {`text`, `zeit`?, `gate`?} (so springt die
  Tafel danach um), `fragen[]` {`text`, `de`, `richtig` {text, de}, `falsch` [{text, hinweis}]}}. Eine Runde = 8 Durchsagen
  mit je einer zufälligen Frage; erst Gong und Stimme, der Text bleibt verdeckt („Text zeigen“ zählt als Hilfe), nach der
  richtigen Antwort wird er aufgedeckt (Wörter und Grammatik antippbar). Das Lautsprecher-Band zeigt Russisch und Deutsch; beide Schalter
  („Русский“, „Deutsch“) blenden ihre Zeile aus, die Wahl gilt überall und steht in `stand.durchsage_anzeige` {ru, de}.
  Vor der Antwort gilt sie nicht: dort zeigen die Schalter bzw. „Text zeigen“ / „Durchsage auf Deutsch“ den Text nur
  für diese Durchsage und zählen als Hilfe (`band.beiHilfe(sprache)`, `band.zeigeJetzt(sprache)`); „Frage auf Deutsch“ ebenso. Bestes Ergebnis: `stand.durchsagen_bestes`.
  Gong, Lautsprecher-Band und Abspielen stehen als `Gorod.durchsage` {`gong`, `band(eltern)`, `spiele(ansage, band, opt)`,
  `tafelStart`, `tafelNach`} auch Bauplänen zur Verfügung (Durchsagen von selbst in der 3D-Halle). Erzeugt von
  `werkzeuge/aeroport_inhalt.py` (`DURCHSAGEN`, `FLUEGE`); der Server prüft Flug-Bezüge und doppelte Antworten.
  Anzeige über `Gorod.grammatikSatz(ziel, teile, box, sage)` in kern.js – auch für andere Bausteine nutzbar.
- `literatur` (Baustein `literatur.js`): `texte[]` {`id`, `titel`, `autor`, `jahr`, `bild`
  (prestuplenie/karamazovy/karenina/voina/otcy/geroi/master), `hinweis`, `zeilen` [{ru, de}], `fragen` [{text, de, zeile, richtig, falsch}]}.
  Nur gemeinfreie Texte oder eigene Inhaltsangaben verwenden.
- `kasus` (Baustein `kasus.js` + `kasus.css`, Stufe „Fälle am Bahnhof“): {`titel`, `schritte[]` {`id`, `titel`, `info` (HTML der
  Regelkarte), `runde`?}, `aufgaben[]` {`schritt`, `text` (Lücke …), `de`, `vor`? {`text`, `de`}, `anzeige`? {`art`: `tafel`|`ticket`|`uhr`|`schild`, …},
  `richtig` {`text`, `de`, `satz`, `erklaerung`}, `falsch` [{`text`, `de`, `hinweis`}]}}. Schritt `alles` mischt alle. Die Erklärung beginnt mit dem
  Fall („Genitiv, denn: woher?“) – der Baustein liest daraus den Fall, der in der Fall-Leiste aufleuchtet. Eine Durchsage (`vor`), die die
  Lösung enthält, lässt das Skript weg. Erzeugt von `werkzeuge/vokzal_kasus.py`; der Server prüft Lücke, Schritt und `de` jeder falschen Antwort.
- `wege` (Baustein `wege.js`, Stufe „Gehen & Fahren“ – Verben der Bewegung): `fragen[]` {`muster`
  (`jetzt`, `regel`, `umher`, `hin_zurueck`, `unterwegs`, `los`, `zukunft`, `zukunft_regel`), `bild` {`art` geh/fahr,
  `mittel` fuss/bus/auto/metro/zug, `ziel` {`icon` haus/stadt/meer/datscha/park, `schild`, `farbe`}, `zeit` (Schild oben),
  `tage` (0 = пн … 6 = вс), `ereignis` telefon/regen, `leer`, `geist`}, `vor` {text, de}, `text` (Lücke = …), `de`,
  `richtig` {`text`, `satz`, `erklaerung`}, `falsch` [{`text`, `hinweis`}]}. Die Szene über dem Bild zeigt das Muster
  als Bewegung (einmal hin, hin und zurück, Wochentage, umher, Haus bleibt leer, blass = geplant).
  Erzeugt von `werkzeuge/wege.py` (`from wege import fragen`) – jedes Modul kann die Stufe so bekommen; Bahnhof nutzt sie.
  Lernschritte 1–7 stecken im Baustein (`STUFEN`): Zu Fuß/fahren → jetzt/regelmäßig → Gegenwart komplett →
  Vergangenheit (war dort / unterwegs) → + losgegangen → Zukunft (einmal / regelmäßig) → alles gemischt. Jeder Schritt
  zeigt nur die Antworten, die sich im geübten Punkt unterscheiden (`richtig.m` / `falsch[].m` = [art, typ, zeit]).
  Ab Schritt 2 kommt vor der Verbwahl ein Zwischenschritt „Was zeigt das Bild?“ (`schritt` {frage, texte, bildhinweis, merke}).
  Sterne je Schritt: `stand.wege_stufen`, zuletzt gewählter Schritt: `stand.wege_stufe`.

- **Küche** (`module/kukhnya/`, Inhalte aus `werkzeuge/kukhnya_inhalt.py` + `werkzeuge/kukhnya/*.py`, **nie im JSON ändern**). Köchin heißt Ве́ра, deutsch **Wera**.
  - `produkty` (Zutaten holen) und `stol` (Tisch decken): Baustein `auftrag.js`, Blöcke `auftrag.produkty` / `auftrag.stol`, Ziele `ziel-z-<wort>` bzw.
    `ziel-t-<ort>`; `dann?` = zweiter Teil „… и пото́м …“. Raum: `aktion('zeig', { id })`, `aktion('tisch', { ziel, ding })`.
  - `kochen` (Baustein `kochen.js`): `gerichte[]` mit `zutaten`, `geraete`, `schritte[]` (`ru`, `de`, `aktion {tat, was, in, min?}`, `frage?`, `info?`), Nährwerten,
    Beschreibung und Herkunft (`rezepte_1.py`, `rezepte_2.py`). „Zuschauen“ oder „Mitkochen“; nach jedem Satz hält Wera an, bis man „Weiter“ tippt (auch vor dem Wecker). Zeitfragen: Die deutsche Übersetzung lässt die Zahl aus (…).
  - `zeiten` (Küchenuhr, `zeiten.js`), `vkus` (Geschmack, `vkus.js`, enthält auch `Gorod.kuche` und `Gorod.wahlrunde`), `zdorovye` (Ernährung, `zdorovye.js`),
    `obed` (Gäste zum Essen, `schalter.js`, Knotenfeld `gaeste: [id…]`). Kochzeiten müssen in Rezepten und `zeiten.py` gleich sein.
  - Bilder aller Speisen und Geräte: `Gorod.speise(id)` (`speisenbilder.js`); 3D-Modelle `module/kukhnya/speisen3d.js`.
  - Raum `module/kukhnya/kueche_*.js`: `baueKueche(k, { imHaus })`; weitere Aktionen `kochen`, `gericht`, `servieren`, `gaeste`, `uhr {h, m}`, `wecker {min, klingelt}`,
    `koechin {laune}`, `platz {fuer}`. Ohne 3D zeichnen die Bausteine alles über das Bild.
    In `stol` liegt ein Grundgedeck (Teller, Glas, Serviette), auf das sich die Sätze beziehen; in `obed` ist für jeden anwesenden Gast gedeckt.
    `kueche_sammler.js` fasst einfarbige Teile zu einem Netz zusammen; Modelle mit Bild (Speisen, Etiketten) behalten ihr Material – sonst werden sie weiß.
- `kino` (Stufe „Kino“, Baustein `kino.js`, Lenin-Mausoleum): `titel`/`titel_de`, `filme[]` mit `id`, `jahr` (auch „Сего́дня“ oder „★“), `ru`/`de`,
  `szenen[]` (`id`, `ru`, `de`, `jahr?`, `info?` = deutscher Hintergrund für die Tafel) und `fragen[]` (`text`, `de`, `erkl?`, `richtig {text, de}`,
  `falsch[] {text, de, hinweis}`). Zu jedem Film gehört `module/<id>/filme/<film>.js` mit gleichen Szenen-ids: `export default { id, plakat: { szene, t },
  szenen: { <id>(c, t) } }` – gemalt auf 1024 × 576 Punkten, ohne Zufall und ohne Gedächtnis (gleiche Zeit → gleiches Bild). Werkzeuge in
  `filme/pinsel.js`, Auftrag für neue Filme in `filme/LIESMICH.md`, Reihenfolge in `filme/index.js` **und** `REIHE` in `werkzeuge/mavzoley_inhalt.py`.
  Texte je Film: `werkzeuge/mavzoley/film_<id>.py`. Ansehen und Malzeit messen: `node werkzeuge/film_bilder.js <film> --ziel <ordner>`.
  Eine Szene steht, bis der Sprecher fertig ist (mindestens die Lesezeit). Wort im Untertitel antippen hält an. Untertitel-Wahl: `G.stand.kino_untertitel`;
  Ergebnis je Film: `stand.kino.<film> {gesehen, sterne}`.
  **Fernsehen** (Stufe `televizor`, Modul `gostinaya`): derselbe Baustein mit `kino.art: 'tv'`; `jahr` ist die Sendezeit („19:00“), eine Szene kann
  `wer {ru, de}` haben (Sprechername im Untertitel). Der Raum liefert dieselben Aktionen (`raum3d_tv.js`), die Hüllen sind Ziele `ziel-film-<id>`.
  **Jede Erklärung umfasst den ganzen Satz** (Wunsch des Nutzers, 26.12.2026): Szenen im Fernsehen haben `teile[]` {`ru`, `de`, `erkl`}, die zusammen den
  ganzen Satz ergeben (`werkzeuge/gostinaya/erklaerungen.py`, vom Inhaltsskript geprüft); angezeigt über `G.satzErklaerung(ru, de, teile, dazu)`. Ebenso Kino und Schule
  (`werkzeuge/mavzoley/erklaerungen.py`, `werkzeuge/shkola/erklaerungen.py`; gemeinsames Lesen und Prüfen: `werkzeuge/satzteile.py`). **In allen anderen Modulen** setzt der Kern die Stücke
  selbst zusammen (`stuecke` in `kern.js`: Grammatik-Stelle = ein Stück mit Regel und Grundform, übrige Wörter aus dem Wörterbuch): in jedem Erklärfeld von `G.satz()` unter der
  angetippten Stelle („Der ganze Satz“) und auf jeder Wortkarte. Eigene Stücke über `G.satz(…, { teile })`; `knapp: true`, wenn der ganze Satz schon daneben steht. Satz in der Liste antippen: Bild und Erklärung, einmal vorlesen, **anhalten**; ▶ spielt weiter.
  **Unterricht** (Stufe `urok`, Modul `shkola`): ebenso mit `kino.art: 'urok'`; `jahr` ist die Stundennummer („№ 3“), `filme/index.js` liefert gemeinsame Bilder
  `vorspann`, `titel(c, t, film)` und `schluss`. Der Raum bekommt zusätzlich `aktion('spricht', name | null)`: Das Kind, das antwortet, meldet sich.
  **Aufführung** (Stufe `spektakl`, Modul `bolshoi_zal`): `kino.art: 'teatr'` – wie Fernsehen (Stimmen, `teile`), aber der Vorhang geht auf. `filme[]` darf `farbe` (Titelbild)
  und `musik` (Datei im Modulordner, z. B. `klang/<stück>.ogg`; läuft leise in Schleife, hält bei Pause an) haben; ohne Musik steht „· ohne Musik“ im Titel.
  Stücke `werkzeuge/bolschoi/film_<id>.py` und `erklaerungen.py`, Zusammenbau `stuecke.py` (`kino()`, eingehängt über `DAZU` in `werkzeuge/haus/bolshoi_zal.py`).
  Die Musik setzt und rendert `python -X utf8 werkzeuge/bolschoi/musik.py` selbst (keine fremde Aufnahme, nur gemeinfreie Komponisten; Rechte in `quellen.md`).
- **`dopros` – Verhör** (`dopros.js` + `dopros.css`, Kontrollposten `kpp`): zwei Wachen fragen in Abschnitten, man antwortet nach der **Geheimakte**
  (vorab ausgewürfelte Identität: je `merke`-Frage eine der guten Antworten; bleibt offen, beim ersten Fragen leuchtet die Zeile). Im Kreuzverhör wird anders formuliert nachgefragt
  (Abweichung: ansprechen und neu wählen, kein Neustart). Alle Kombinationen der Antworten müssen zueinander passen. `inhalt.dopros = { wachen, felder, abschnitte[{ru,de,schritte}],
  wiederhole, widerspruch, ruhe, ende, stempel, ziele }`, Schritte `sage` · `frage` (`merke`) · `pruefe` (`feld`, Antworten je Wert). Daten `werkzeuge/gorod_alltag/dopros.py`.
  `ziele`: der erste vorhandene Ort (`prichal`, sonst `podlodka`) bekommt den Weiter-Knopf. Stand `stand.kpp.verhoer`.
- **`avto` – Losfahren** (`avto.js`, Garage ↔ Tankstelle, Fahrt bei Murmansk): am Steuer, die Straße ist gemalt (kein 3D). `inhalt.avto = { titel, titel_de, knopf: {ru, de}, text,
  landschaft: 'stadt'|'tundra', wagen: 'auto'|'jeep', start, wer: {id: [ru, de]}, worte: {id: [ru, de, satz, satz_de]}, schritte[], dinge: [{typ, s, seite}], ziel: {modul, knopf, satz, satz_de} }`.
  Schritt: `art` `sage` · `tat` (`ziel` = id aus `worte` im Bild antippen, `hinweis`) · `wahl` (`richtung` links/rechts/gerade) · `frage` (`antworten[] {ru, de, ok, hinweis}`) ·
  `ankunft`; dazu `wer`, `ru`, `de`, `m` (Meter Fahrt davor). `ziel.modul` = das eigene Modul → danach `entdecken`. Daten `werkzeuge/gorod_alltag/avto.py`
  (`DAZU` in `haus/garazh.py`, `zapravka.py`, `kpp.py` mit der Jeepfahrt durch die Tundra `AVTO_KPP`);
  neue Gegend: Eintrag in `LAND` im Baustein.
  Kreuzung: der Satz der Ansage steht sofort in der Karte und im Navi (Tipp darauf liest vor), die Übersetzung auf Knopfdruck; links/rechts fährt das Auto wirklich um die Ecke (`biegeAb`). Gelenkt wird mit den Knöpfen, dem Lenkrad (links/rechts), Gas (geradeaus) oder den Pfeiltasten; falsch gewählt → Satz mit
  Übersetzung, gleich noch einmal wählen (kein Wenden). Motorgeräusch erzeugt `motorklang()` im Browser (Anlasser, Leerlauf, drei Gänge, Jeep tiefer);
  Schalter oben rechts (`stand.motor_aus`), Messwerte für Tests: `document.querySelector('.av-buehne').klang()`.
- **`poezdka` – Zugreise** (`poezdka.js`, Modul `poezd`): Zug wählen und Szene für Szene mitfahren. `inhalt.poezdka = { titel, titel_de, text, halte[], halte_ru{id: {ru, de}},
  wer{id: [ru, de]}, bahnsteig: [[ru, de, satz]], draussen[], zuege: [{ id, ru, de, icon, wagen, hin[], zurueck?[], halte?, winter?, draussen?, bahnsteig?, ziel? }] }`.
  Szene: `art` `sage` | `frage` (`antworten[] {ru, de, ok, hinweis?}`) | `ankunft`, `wer`, `ru`, `de`, `ort`, `licht`, `halt`. Ein Zug mit `ziel {modul, stufe?, ru, de, satz, satz_de}`
  endet dort (Geheimauftrag → `kpp`, Stufe `avto`); sonst geht es in Petersburg nach `nevskiy`, `G.ankunft = 'nevskiy'` wählt die Rückfahrt vor. Raum:
  `aktion('poezdka', { ort, licht, halt, faehrt })`, `null` = zurück. Daten `werkzeuge/petersburg/poezdka.py` (über `poezd_inhalt.py`); der Server prüft die Szenen.

## Grammatik zum Antippen (alle Gebäude)

Jeder russische Satz, den ein Baustein anzeigt (Fragen, Lösungssätze, Gesprächszeilen,
Einkaufszettel, Kassensatz), läuft durch `Gorod.satz(el, text)`. Gefundene Stellen
(Präposition + Fall, Zahl + Nomen, Datum, Verben, feste Wendungen …) sind gepunktet
unterstrichen; Antippen zeigt die Erklärung. Antwort-Knöpfe bleiben ohne Stellen.

- Regeln: `werkzeuge/grammatik_regeln.py` → `static/grammatik.json` (nie von Hand ändern).
  Reihenfolge = Vorrang. Grundformen („Москва́ → в Москве́“) im `LEXIKON` dort.
- Suche: `static/grammatik.js` (ohne Betonung, е statt ё; Regeln mit `betont` sehen die Betonung).
- Prüfen: `node werkzeuge/grammatik_pruefen.js` zeigt je Regel Treffer über alle Module,
  `… pruefen.js <regel-id>` alle Treffer einer Regel mit Erklärung. Nach neuen Inhalten laufen lassen.
- Ein Modul muss nichts dafür tun. Mathe (`rechnen`) hat zusätzlich eigene, handgeschriebene Stellen.
- **Übersetzung oben in der Erklärung** (seit 13.12.2026): Zuerst und groß steht die Übersetzung des ganzen Satzes,
  darunter klein „Die Stelle: …“ aus dem Regel-Feld `ueb` („Вам о́чень идёт“ → „… steht Ihnen sehr gut“), erst danach
  die Regel. Ohne Satzübersetzung steht `ueb` oben. Die Bedeutungen der einzelnen Wörter stehen nur unten in der
  Wortliste, **nie aneinandergereiht als Übersetzung** (Rückmeldung des Nutzers: Wortsalat, „begraben unter
  Grammatikerklärungen“).
  - Regel: `regel(…, ueb="?ne:… {de.verb} {de.wem} nicht\n… {de.verb} {de.wem} gut", de={"wem": {"вам": "Ihnen", …}})` –
    es gilt die erste Zeile, die übrig bleibt (`?name:` nur mit, `!name:` nur ohne Gruppe), `{de.name}` übersetzt eine
    Gruppe über die Tafel. Kein `ueb` ist besser als ein holpriges.
  - Baustein: `Gorod.satz(el, ru, { de })` gibt die Satzübersetzung mit – **bei jedem Satz**, auch bei Aufgabensätzen
    (Wunsch des Nutzers: wer eine Stelle antippt, holt sich eine Erklärung, und die beginnt mit der Übersetzung).
    Sprechblasen bekommen sie als 4. Wert von `ctx.blase(text, de, figur, satzDe)`, auch wenn „immer übersetzen“ aus ist.
    Pflicht seit 22.12.: Auch jede andere Blase mit Figurenrede (Gesprächszeilen, Wera …) bekommt `G.hoerKnopf(text, stimme)`;
    prüfen mit `node werkzeuge/sprechblasen_pruefen.js <ordner> <modul,…>`.
    Jede Sprechblase hat rechts einen Knopf 🔊 (`G.blaseHoeren`, seit 20.12.): liest den ganzen Satz der Figur mit ihrer Stimme noch einmal
    (Wort antippen liest nur das Wort). Gilt für `ctx.blase` und die Auskunft im Raum; eigene Blasen (Küche) haben eigene 🔊-Knöpfe.
  - Fehlt `de`, schlägt `G.satzDe(ru)` in `static/saetze_de.json` nach. Das erzeugt `python werkzeuge/saetze.py` aus
    `werkzeuge/saetze/teil_*.py` (`SAETZE = {"Ру́сский.": "Deutsch."}`); es sammelt alle Beispielsätze der Wortkarten
    (`woerter`/`umgebung`, Feld `satz` ohne `satz_de`) und meldet fehlende in `werkzeuge/saetze/offen.txt`.
    **Nach neuen Inhalten laufen lassen**, bis offen.txt leer ist – wie beim Wörterbuch.

## Grafik

- `innen.svg`, viewBox frei (Café: 0 0 1000 620). Jede Klickfläche ist eine
  `<g id="hs-…" class="hotspot">`; ein unsichtbares `<rect class="treffer"
  fill="transparent">` vergrößert die Fläche für kleine Dinge.
- Was erst beim Servieren erscheint: `<g id="tisch-…" class="aufgetischt">`.
  Im 3D-Raum meldet der Baustein `dialog` dasselbe als Aktion: `aktion('auftischen', { id })` je bestelltem Posten, `aktion('abraeumen')` bei neuer Bestellung und am Ende (Vorbild: `module/cafe/raum3d.js`).
- Eine Kreidetafel `<g id="tafel-text">` füllt der Kern mit dem Menü.
- ids in Mustern/Verläufen mit Modul-Präfix (`cafe-…`), damit sich Module nicht stören.
- Text im Bild: Schriften des Kerns (`Caveat`, `PT Serif`, `Playfair Display`).

## Zimmer des Wohnhauses (`im_haus`)
13 Module mit gleichem Aufbau (prikhozhaya, stolovaya, spalnya, detskaya, kabinet, sportzal, zimniy_sad, masterskaya, cherdak, podval, sauna, garazh, sad), erzeugt aus
`werkzeuge/haus/<zimmer>.py` (Inhalt) und `werkzeuge/haus_blender/<zimmer>.py` (Raum). Vertrag, Befehle, Familie: `werkzeuge/haus_blender/LIESMICH.md`.
- `modul.json`: `im_haus: true` = kein eigenes Haus auf der gezeichneten Straße. `nebenan[].etage` („Russisch|Deutsch“) ordnet die Türen des Wohnhauses nach Stockwerken in eine eigene Leiste (`.zimmerwahl`).
- **Raum** (`static/raum3d_zimmer.js`): Klickflächen, Hindernisse, Einzelstücke (`k.ding`), Aussicht und Prüfpunkte stehen in `module/dom/modell/<zimmer>.json`, das beim Backen aus dem Modell entsteht.
  Aktionen: `figuren` (Lagen je Figur oder `null`), `licht` (`nacht`, `abend`, `morgen`, `null`), `schau` (Kamera vor eine Figur). `zielVomStueck: true` im Bauplan: In Auftrags-Stufen entscheidet das angetippte Bauteil.
- **`istoriya` – Geschichten** (`geschichte.js`): `inhalt.geschichten = [{ id, ru, de, zeichen, thema, szenen: [{ ru, de, wer?, blick?, figuren?, licht?, teile? }], fragen, ordnen }]`. Spielt im Raum: Figuren wandern, die Kamera
  geht zum Ding (`blick`) oder zum Sprecher; danach Fragen und Sätze ordnen. Ohne 3D läuft sie mit Untertitel über der Fotowand.
- **`zadaniya` – Aufträge**: `auftrag.js` mit Zielen `ziel-u-<wort>`; Titel des Knopfs je Zimmer über `stufen_titel`.
  Wohin die Kamera schaut, in dieser Reihenfolge: `ort` = Nummer aus `raum.orte` oder `{ x, z, dreh, neig }` bzw. `{ x, z, auf: { x, y, z }, zeige?: [x1, y1, z1, x2, y2, z2] }` (`zeige` rahmt die Stelle ein), dann `blick` (Wort oder Drumherum), sonst wer spricht.
  Handelt der Satz von einem Menschen, muss dieser zu sehen sein: `ort` statt `blick` auf ein Möbel. `figuren` ersetzt je Name die ganze Lage; wer ein `x` bekommt, ist sichtbar. `raum.helligkeit` (Menschen) erst nach dem endgültigen Licht einstellen.
  Ansehen: `node werkzeuge/haus_szenen.js <raum> <ordner> <geschichte ab 0> <satz ab 1,…>`.
- **`uprazhneniya` – Übungen** (`uebung.js`): `inhalt.uebungen = [{ id, titel, zeichen, art: luecke | bauen | paare | versuch, regel, runde, aufgaben, gruppe? }]`, Felder im Kopf der Datei. Auch für andere Module verwendbar.
  `gruppe`: Zwischenüberschrift in der Auswahl, sobald sie wechselt (gleiche Gruppen also hintereinander).
- **`versuch` – Selbstversuche** (`versuch.js`, Labor `psikhlab`): Aufgabe `{ versuch: 'wuerfe' | 'silben' | 'signal' | 'linie' | 'puzzle' }` = `Gorod.versuche[name](box, ctx, fertig, raum)`.
  Keine Wertung, nichts gespeichert; `fertig()` zeigt „Weiter“, die Rückgabe hält Zeitgeber an, `raum(…)` steuert Dinge im Raum. `haus_inhalt.py` prüft diese Art nicht:
  Sie kommt über `DAZU` (`uebungen`) dazu.
- **Eigene Stufen eines Raums** (`haus/<raum>.py`): im Raum-Block `stufen_dazu` (Liste; kommt nach Entdecken und Hören) und `titel_dazu` (`{stufe: Name}`), im Modul `DAZU = dict(…)`
  (eigene Blöcke von `inhalt.json`: `avto`, `kino`, `dialog`, `menue`; gleiche Schlüssel wie `uebungen` werden ersetzt).

## Weitere Orte (Zimmer-Muster)
Aufbau wie die Zimmer des Wohnhauses (`haus/<raum>.py`, `haus_blender/<raum>.py`; Entdecken, Hören, `istoriya`, `zadaniya`, `uprazhneniya`), alle ohne eigenes Haus in der 3D-Stadt außer `bolshoi`.
Die Türen stehen in `modul.json` `nebenan`.

**St. Petersburg** (Anreise: `poezdka`; alle Ausflüge führen zurück zu `nevskiy`)
- `nevskiy` Newski-Prospekt: Verteiler zu `ermitazh`, `russkiy_muzey`, `krepost`, `dostoevskiy`, `yusupov`, `kronshtadt`, `kinoatelye`; zurück in den Zug (`poezd`).
- `ermitazh` Eremitage: Säle und Bilder; Tür zu `koshki`.
- `koshki` Katzenkeller der Eremitage mit Futterküche; zurück nach `ermitazh`.
- `russkiy_muzey` Russisches Museum: Gemälde. · `krepost` Peter-und-Paul-Festung: Kathedrale, Zarengräber, Gefängnis.
- `dostoevskiy` Dostojewskis Viertel. · `yusupov` Jussupow-Palais: Rasputin, Legende und Befund.
- `kronshtadt` Kronstadt: Insel, Flutwehr, Marinekathedrale. · `kinoatelye` Filmatelier: „Panzerkreuzer Potemkin“, Eisenstein (nur selbst gemalte Bilder).

**Bolschoi** (Metro-Strecke ab «Университе́т», Umstieg «Театра́льная»; zurück ebenso)
- `bolshoi` Foyer: Karten, Garderobe, Theaterskandale; Tür in den Saal.
- `bolshoi_zal` Zuschauerraum mit Bühne: dazu `spektakl`; zurück ins Foyer.

**Borodino** (Vorortzug: Knopf am Bahnhof)
- `borodino` Schlachtfeld; `borodino_muzey` Museum (Lermontow, Tolstoi). Beide führen zueinander und zum `vokzal`.

**Auto und Geheimauftrag**
- `zapravka` Tankstelle: dazu `avto` (Rückfahrt); Ankunft mit `avto` aus `garazh`, Tür zurück dorthin.
- `kpp` Kontrollposten bei Murmansk (Ziel der `poezdka` „Arktika“): Türen zu `podlodka` und `poezd`.
- `podlodka` U-Boot; zurück zum `kpp`.

**Psychologische Fakultät** (Tür im Foyer der Universität, `vysotka`)
- `psikhfak` Galerie und Bibliothek: Türen zu `vysotka`, `psikhlab`, `psikhseminar`, `psikhkab`.
- `psikhlab` Labor mit Selbstversuchen; Türen zu `psikhfak`, `psikhkab`. · `psikhseminar` Seminarraum; zurück zu `psikhfak`.
- `psikhkab` Beratungszimmer mit Telefongespräch (`dialog`); Türen zu `psikhfak`, `psikhlab`.

## 3D-Raum statt Bild (`grafik.raum3d`)

Optional: `"grafik": { …, "raum3d": "raum3d.js" }` – dann zeigt die Modul-Ansicht statt `innen.svg` einen
begehbaren Raum (three.js). `innen.svg` bleibt Pflicht: es ist der Ersatz ohne WebGL und über den Knopf
„🖼️ Bild“ (zurück mit „🧊 3D“, gemerkt in `stand.raum3d_aus`). Vorbild: `module/supermarket/`.

- Gerüst `static/raum3d.js` (`Gorod.raum3d`): Gehen (Tasten, Ziehen, Klick auf den Boden mit Wegsuche),
  Abteilungs-Knöpfe, Markierungen, Sprechblasen, spiegelnder Boden, feste Schattenkarte, Zeichnen nur bei
  Bedarf, Gütestufen 0–3, die sich selbst herunterregeln (`stand.raum3d_guete`).
- Bauplan `module/<id>/raum3d.js`: ES-Modul mit `export default function (k)`. `k` ist der Werkzeugkasten
  (`kiste`, `zylinder`, `netz`, `stoff`, `bild`, `instanzen`, `quader` …). Der Bauplan meldet an:
  `k.hotspot('hs-<wort>', quader, [x, z])` je Wort (mehrere Quader je Wort erlaubt; `[x, z]` = Standpunkt,
  von dem man es sieht), `k.zone('<id>' | {ru, de}, quader, opt)` für benanntes Drumherum (nur beim Entdecken angesagt),
  `k.hindernis`, `k.wegpunkt`, `k.grenzen`. Rückgabe: `start`, `orte` (Abteilungen), `stufen` (Standpunkt je
  Stufe), `figuren` (Kopf je Sprecher für die Sprechblase), optional `stufe(name)`, `korb(korb)`,
  `aktion(name, daten)`, `jedesBild(dt, zeit, s)`.
- Bewegte Räume (Metro): `k.geheZu(ort, sofort)` führt oder versetzt den Besucher aus dem Bauplan heraus, `k.hindernis(…)` gibt das Hindernis
  zurück (Türen auf/zu), `reihe(k, vorlage, lagen, hoechstens)` aus `raum3d_modell.js` stellt ein Blender-Teil mehrfach auf und verschiebt es über
  `userData.setzeLagen`. Vorbild: `module/metro/raum3d.js`, gesteuert von der Stufe `fahrt` (`static/bausteine/metro.js`).
- Die Bausteine merken davon nichts: `ctx.markiere/entmarkiere/blase` gehen an den Raum. Zusätzlich gibt es
  `ctx.raum3d` (nur im Raum): `einkaufen` meldet den Korb (`korb`), `schalter` beim Scannen jede Ware
  (`aktion('scannen', …)`).
- **Auskunft (Mitarbeiter fragen):** Meldet der Bauplan `auskunft: [{ x, z, ry, kopfPunkt, stimme }]` (im Supermarkt
  drei `M.mensch` in grüner Weste) und hat der Inhalt einen Block `auskunft`, tragen diese Figuren in den Stufen
  `entdecken`, `hoeren`, `einkaufen` (änderbar: `auskunftStufen`) ein „?“. Antippen → man geht hin → Wort wählen
  („Извини́те, где …?“, keine Tastatur) → Antwort als Sprechblase: Wort + `richtung` (`nah`/`vorn`/`links`/`rechts`/
  `hinten`, vom Platz vor dem Mitarbeiter aus berechnet zur nächsten Klickfläche des Wortes) + `orte[<wort-id>]`
  (fester Platz, muss zur Aufstellung passen). Weitere Schlüssel: `gruss`, `frage` ({wort}, {ist}), `dank`, `bitte`,
  `nochmal`, `weiter` – je {ru, de}. In `hoeren` zählt die Frage nach dem Gesuchten als Hilfe (Ereignis
  `gorod-auskunft`). Mitarbeiter so stellen, dass sie keinen Weg und keinen Blick vom Tipp-Standplatz verstellen.
- **Sperren und Klickflächen:** Eine `k.sperre` (auch die von `k.hindernis(…, höhe)`) verdeckt alles dahinter. Die
  Klickfläche eines Wortes muss deshalb ein Stück vor der Sperre desselben Möbels beginnen, sonst schluckt die Sperre
  den Tipp (so geschehen bei Theke, Regal und Kasse). Nach Änderungen jedes Wort einmal vom Tipp-Standplatz antippen.
- **Dinge unter Bodenhöhe** (Kanal, Fluss): Die Klickfläche oder Zone muss bis y = 0,02 heraufreichen (`zone(wort, x1, -0.7, z1, x2, 0.02, z2)`), sonst gewinnt beim
  Tippen die gedachte Bodenebene. Liegt ein getroffenes Einzelstück (`k.ding`) unter y = −0,05, rechnet `raum3d.js` mit dem Abstand dieser Fläche desselben Wortes.
- **Regel für die Ware:** Ein Wort der Stufen steht nur an seiner Klickfläche. Was sonst im Regal steht,
  bekommt einen eigenen Namen (`k.zone`) – sonst tippt man beim Hören „richtig“ und bekommt nichts.
- **Prüfstand** `werkzeuge/raum_pruefen.js`: öffnet ein Modul headless gegen einen eigenen Testserver (nie 5083), prüft das Raster
  (kein Tipp ins Leere), alle Wörter und Drumherum auf Hinführen, Zeichenaufrufe/Dreiecke und die Konsole; auch als Baustein für
  eigene Testskripte (`starte`, `raster`, `hinfuehren`; Kopfkommentar der Datei).
  **Zwei Prüfplätze** (`sperre()`, seit 27.12.): `starte` belegt den ersten freien von zweien (Sperrordner `gorod_pruefstand`, `…_2` im Temp-Ordner), Wartende kommen der Reihe
  nach dran; `sperre({ allein: true })` (Zeitmessung mit `--disable-frame-rate-limit`, Lichtbacken) belegt beide. Plätze abgestürzter Läufe werden frei.
- **Schutz des endgültigen Lichts** (`werkzeuge/zug_blender/backen.py`): Liegt schon ein Lichtbild ab 2048 px vor, bricht `--entwurf` ab. Stattdessen `--nur-flaechen` (nur
  Klickflächen) oder `--ziel <ordner>` (Vorschau); `--trotzdem` ersetzt bewusst (danach neu endgültig backen).
- **Zweiter Raum: Flughafen** (`module/aeroport/raum3d.js` + `raum3d_dinge.js`, seit 07.12.): Ankunftshalle mit
  Passkontrolle, Gepäckband, Gepäckermittlung, Zoll und Ausgang; draußen das Rollfeld mit dem Flugzeug. Dafür kam ins
  Gerüst:
  - `k.hotspot(id, quader, [x, z], auch)` – `auch = ['hs-…']`: Wörter, für die diese Fläche beim Hören & Zeigen
    ebenfalls richtig ist (der Koffer auf dem Band ist бага́ж **und** чемода́н; Koffer, Tasche, Rucksack am Boden sind
    auch бага́ж). Beim Entdecken zählt nur `id`.
  - `k.beweglich(id)` – die Quader dieses Wortes verschiebt der Bauplan selbst (Gepäck auf dem Band); Rahmen und
    Schild fahren mit. Das Band läuft über einen eigenen Zeitgeber mit 25 Bildern/s (`k.fordere(1)`), nicht über
    `k.bewege` – sonst zählte die Güte-Regelung jedes Bild mit. Zeitgeber in `ende()` des Bauplans beenden.
  - Rückgabe `sprecherOrte: { <figur-id>: ort }` – spricht diese Figur und steht man weiter als 1,5 m weg, geht man
    hin (Stufe „Gepäck“: erst am Band, dann zum Schalter). `orteHilfe` – Text der Hilfe zu den Knöpfen oben.
  - **Einzelstücke** (`k.ding(wort, box, lage)`, seit 22.12.2026): Wo viele kleine Dinge nebeneinander liegen (Ware im Regal, Obst in Kisten), meldet der Bauplan zusätzlich
    zu den großen Flächen (`hotspot`/`zone`, sie fangen die Lücken) jedes Stück mit eigenem, mitgedrehtem Quader. Trifft der Strahl ein Stück und steht nichts anderes davor, gilt
    dessen Wort. Behälter (Truhe, Regal) nie als vollen Quader melden, sonst verdecken sie ihren Inhalt: nur Wände und Böden. Nennt der Bauplan `pruefPunkte()`
    (→ `[{ x, y, z, r, soll, was }]`), prüft `raum_pruefen.js <modul> --woerter [--teil 1/3]`, ob an jeder sichtbaren Stelle das richtige Wort kommt. Vorbild: Supermarkt (≈ 97 %, Rest Streifblicke).
  - `modul.json`: `grafik.klang = { datei, laut, titel }` – Hintergrundgeräusch (`static/klang.js`, auch beim gezeichneten Bild): läuft über alle
    Stufen durch, wird leise, wenn eine Stimme spricht, Knopf neben dem Titel (`stand.klang_aus`). Nahtlose Schleife aus einer Aufnahme:
    `python werkzeuge/klang_schleife.py <quelle> <ziel.ogg> --von 3 --bis 82`. Vorbild: `module/poezd/klang/fahrt.ogg`.
    Mehrere Spuren (`spuren`), einzelne Ereignisse mit Pausen (`pause`, Datei mit `--einmal` erzeugen) und Geräusche nur in einem Teil des Raums
    (`bereich`): Kopf von `static/klang.js`, Vorbild `module/vokzal/modul.json`.
    Schritte beim Gehen (`schritte`): Datei mit `werkzeuge/klang_schritte.py` schneiden; Vorbild `klang` in `werkzeuge/haus/kpp.py`.
  - Ferne Orte, die man sonst nur mit einer Fahrt erreicht, gehören zusätzlich in `DIREKT` (`static/kern.js`, Knopf „⏩ Direkt hin“ in der Kopfleiste).
  - `modul.json`: `grafik.raum3d_laden = { zeichen, text }` – was beim Aufbau des Raums zu lesen ist.
- **Abflugbereich am Flughafen** (`module/aeroport/raum3d_abflug.js`, seit 08.12.): westlich der Passkontrolle, durch
  eine Öffnung in der Trennwand (x = −14). Gates 5 und 6 mit Schalter und Anzeigesäule, Glasfront mit Glastür und
  Fluggastbrücke zum zweiten Flugzeug, Abflugtafel «ВЫЛЕТ» an der Westwand (Canvas, wird neu gezeichnet), Sitzreihen mit
  Wartenden und Gepäck, Kiosk, Pflanzen, fünf Lautsprecher. Boden, Decke, Himmel und Schattenkarte gehen über beide
  Hallen (`XA` … `X2`). Beim **Entdecken** im Abflugbereich spielt der Raum nach ~5 s und dann alle 35–55 s eine Durchsage
  aus `inhalt.durchsagen` (nur wenn seit 4 s niemand spricht: `Stimmen.ruhe()`), danach springt die Tafel um; in anderen
  Stufen schweigen die Lautsprecher. Die Stufe „Durchsagen“ stellt sich vor die Tafel und steuert sie über
  `raum.aktion('tafel', { zustand, neu })`. Neu im Gerüst dafür: `k.huelle` (HTML-Fläche über dem Raum für eigene
  Anzeigen), `k.zone(…, { hinterGlas: true })` (Drumherum hinter einer Scheibe – die Fluggastbrücke – geht dem Fenster vor
  wie ein Wort), `raum.tippTest(nx, ny)` für die Raster-Prüfung, in `mensch()` die Option `beine` (Unterschenkel für
  Sitzende auf Bänken). Figuren hinter der Trennwand blendet der Bauplan aus, solange man sie nicht durch die Öffnung
  sieht (`verdecke(s)`, spart ~60 Zeichenaufrufe).
- **Bahnhof** (`module/vokzal/raum3d.js` Halle, `raum3d_bahnsteig.js` Bahnsteig, `raum3d_masse.js` gemeinsame Maße;
  seit 12.12.): Halle mit Kassen, Abfahrtstafel «ОТПРАВЛЕНИЕ» (Canvas), Wartesaal, Kiosk, Uhr; durch das Tor in der
  Nordwand auf den überdachten Bahnsteig mit Zug (Lok, Wagen 7 mit offener Tür und Schaffnerin, Wagen 8), Gleis, Signal.
  Durchsagen wie am Flughafen (beim Entdecken von selbst, Stufe `durchsagen` vor der Tafel, `aktion('tafel')`).
  Neu im Gerüst dafür: `boden` darf eine Funktion `(x, z) → id` sein (Halle «пол», Bahnsteig «перро́н»);
  `bodenNurInnen: true` – der Boden zählt nur innerhalb von `k.grenzen`, damit Tieferliegendes daneben (das Gleis)
  antippbar bleibt. Ein Wort mit Flächen in beiden Teilen (Bank, Fahrgast, ВОКЗАЛ-Schild): die zuerst gemeldete Fläche
  trägt den Tipp-Pfeil, der zuletzt angegebene Standplatz gilt – auf dem Bahnsteig deshalb keinen Standplatz angeben.
  Prüfstand 12.12.: Raster 60.840 Tipps, 0 ins Leere; 15 von 15 Wörtern vom Standplatz getroffen; höchstens 121 Aufrufe / 46.000 Dreiecke.
  **Bahnhof aus Blender** (seit 20.12.): drei Modelle `halle`, `bahnsteig`, `zug` in `module/vokzal/modell/`, gebaut in `werkzeuge/bahnhof_blender/`
  (`LIESMICH.md`), gebacken mit `zug_blender/backen.py`. `raum3d*.js` melden nur Klickflächen, Wege, Menschen, Schilder, Himmel. Der Hallenboden
  spiegelt über das Rundumbild mit Kasten (`spiegelungen(augen, { weit, kasten })`), ohne den Raum ein zweites Mal zu zeichnen.
- **Zug von innen** (`module/poezd/raum3d.js` Wagen 7 Kupé und 6 Speisewagen, `raum3d_klassen.js` Wagen 9 Sitzwagen,
  8 Platzkart, 5 СВ, `raum3d_masse.js`; seit 12.12.): ein langer Raum entlang x, fünf Wagen mit Übergängen, Landschaft
  zieht hinter den Fenstern vorbei (eigener Zeitgeber, `k.fordere(1)`). 20 Wörter, 43 Drumherum, 56 Ziele (50 Plätze
  `ziel-m<wagen>-<nr>`, 6 Verstau-Orte in Abteil II). `aktion('verstauen', { ziel, ding })` zeigt das Gepäck am Ort,
  `aktion('platz', { ziel })` eine Marke über dem Platz. Aus dem Zug zurück: `Gorod.ankunft = 'bahnsteig'` vor
  `oeffneModul('vokzal')` – der Bahnhof startet dann vor der Wagentür.
  Prüfstand 12.12.: Raster 107.640 Tipps, 0 ins Leere; 20/20 Wörter, 56/56 Ziele; höchstens ~130 Aufrufe / 38.000 Dreiecke.
  **Optik aus Blender** (seit 20.12.): Alles Feste (Wände, Möbel, Kleinkram, Spiegelungen) steckt mit vorab gerechnetem Licht in
  `module/poezd/modell/wagen5…9.zug` + `_licht.webp`; gebaut und gebacken in `werkzeuge/zug_blender/` (`LIESMICH.md`). Der Bauplan meldet
  nur Klickflächen und Wege und stellt Bewegliches hin. Dafür hat `static/raum3d.js` zwei neue, freiwillige Stellen: `export async function
  vorab()` (läuft vor `baue`, lädt Dateien) und `fertig()` im Rückgabewert (nach dem Aufbau, hier: Spiegelbilder aufnehmen). Laden und
  Aufstellen: `static/raum3d_modell.js`. Wagen, die mehr als 26 m weit weg sind, werden ausgeblendet. Fehlt eine Modelldatei, startet der
  3D-Raum nicht und das gezeichnete Bild springt ein.
  Prüfstand 20.12.: Raster 71.400 Tipps, 0 ins Leere; Hinführen 20/20 Wörter, 46/46 Drumherum, 56/56 Ziele; höchstens ~160 Aufrufe / 203.000 Dreiecke;
  Bildzeit ohne Vsync auf der GT 710 2,0–5,2 ms (vorher 2,0–4,3).
  Toilette in Wagen 7 (seit 20.12.): offene Tür, begehbarer Raum mit WC (`hs-tualet`), Waschbecken, Seife, Papier, Spiegel.
  Beim Hören & Zeigen zählt ein Wort hinter einer `stena`-Fläche nicht mehr (früher bis 1 m dahinter: Hinführen blieb vor der falschen Wand stehen).
  Beim Prüfen beachten: Liegt ein Wort/Ziel schon im Bild, dreht der Tipp nicht hin (nur Pfeil) – „Bildmitte trifft“
  ist dann kein gültiges Kriterium, „im Bild antippbar“ schon.
- **Hinführen – niemand soll suchen müssen** (Wunsch des Nutzers, 12.12.): `raum.fuehreZu(id)` / `ctx.fuehreZu(id)` geht
  zu einem Platz, von dem man das Gesuchte sieht, schaut hin und setzt Rahmen und Pfeil. `id` = Wort (`hs-…`), Ziel
  (`ziel-…`) oder Drumherum (id aus `umgebung`, auch der Boden); im gezeichneten Bild setzt es nur den Rahmen. Knöpfe:
  „🧭 Hinführen“ in Hören & Zeigen und in den Auftrags-Stufen, „🧭 Zeig mir, was noch fehlt“ beim Entdecken, 🧭 an jeder
  Zeile des Einkaufszettels (zählt jeweils als Hilfe). Jeder neue Baustein, in dem man etwas im Raum finden muss,
  bekommt denselben Knopf. Der Platz wird berechnet (gemeldeter Standplatz, Wegpunkte, Abteilungen, Ringe ums Ziel;
  genommen wird einer, von dem ein Tipp das Gesuchte wirklich trifft) – dafür müssen die **Wegpunkte zusammenhängen**
  (im Zug fehlte einer an einer Tür; dann gilt jenseits davon nichts als erreichbar).
  Prüfstand 12.12.: Zug 63/63, Bahnhof 48/48, Supermarkt 23/23, Flughafen 46/46 Namen.
- **Drumherum – alles ist antippbar (Pflicht für jeden neuen Raum und jede Erweiterung, seit 08.12.):** Beim Entdecken
  hat jeder Gegenstand und jede Fläche einen Namen – Boden, Wände, Decke, Lampen, Fenster, Türen, Schilder, Möbel,
  Abfalleimer, Nebenfiguren. Kein Tipp darf ins Leere gehen.
  - Wörter: `inhalt.umgebung = [{ id, ru, de, genus?, satz?, hinweis? }]`, erzeugt vom Inhaltsskript (Flughafen: Liste
    `U`). Sätze und Hinweise laufen durchs Wörterbuch (`python werkzeuge/woerterbuch.py`, `offen.txt` leeren) und
    werden vom Sprachlehrer-Agenten geprüft wie alle Inhalte.
  - Flächen: `k.zone('<id>', quader, opt)`; die alte Form `k.zone({ ru, de }, quader)` geht weiter (Karte ohne Genus
    und Satz, ohne Zählung). Boden: Rückgabe `boden: '<id>'` – ein Tipp auf den Boden geht hin **und** nennt ihn
    (angesagt nur beim ersten Mal). Wände als Quader hinter der Wandfläche: sie ersetzen dort die `k.sperre`.
  - `opt.durch = <Meter>`: durchsichtig (Fenster, Glas, hängende Wegweiser) – liegt so weit dahinter ein Wort der
    Stufen, geht es vor (Flugzeug hinter dem Fenster), in jeder Stufe. `opt.statt = 'hs-…'`: außerhalb des Entdeckens
    zählt die Fläche als dieses Wort (Scheibe der Passkabine → Passkontrolle).
  - Anzeige: Schild im Raum (bei großen Flächen an der Tippstelle) und Wortkarte in der Tafel mit dem Etikett
    „Drumherum“; gezählt wird getrennt von den Wörtern der Stufen (`stand.umgebung`, Zeile unter den Perlen).
    Der Raum meldet den Tipp über `raum.beiName(name, istBoden)` → `ctx.beiName` (Baustein `entdecken`).
  - Beim Hören & Zeigen sagt das Drumherum nichts (wie bisher); es darf dort kein Wort vom Tipp-Standplatz aus
    verdecken – nach Änderungen jedes Wort erneut vom Standplatz antippen.
  - Prüfen: Raster über das Bild aus mehreren Blickwinkeln (auch zur Decke) – jede Zelle muss ein Wort oder ein
    Drumherum liefern.
- **Ziele für Auftrags-Stufen** (`k.ziel`, seit 12.12., Zug): `k.ziel('ziel-…', quader, [x, z])` – gleiche Argumente wie
  `k.hotspot`, die id muss mit `ziel-` beginnen. Ein Ziel ist eine Klickfläche, die **nur** zählt, wenn der Baustein der
  laufenden Stufe die Eigenschaft `ziele: true` trägt (`Gorod.bausteine.platz = { ziele: true, start }`; der Kern reicht sie
  als dritten Wert an `raum.stufe(name, antippbar, ziele)` weiter). In solchen Stufen gehen Ziele allem anderen vor (Wörtern,
  Drumherum, Boden); nur eine reine `k.sperre`/`k.hindernis(…, höhe)` davor verdeckt sie. In allen anderen Stufen gibt es sie
  nicht (auch nicht im `tippTest`, der in der Auftrags-Stufe `{ hs: 'ziel-…' }` liefert). Ein getipptes Ziel geht an
  `ctx.beiKlick('ziel-…')` wie ein Wort; `ctx.markiere('ziel-…', 'tipp' | 'richtig' | 'falsch')`, `entmarkiere` und der
  Tipp-Pfeil („geh hin und schau hin“) funktionieren wie bei Wörtern (ein Ziel hat kein Wort → kein Schild). Der Baustein
  ruft `aktion('platz' | 'verstauen', { ziel, ding })` am Bauplan (`ctx.raum3d.aktion`), `aktion(name, null)` räumt ab
  (`platz`: nach jeder Aufgabe; `verstauen`: Gepäck bleibt während der Runde stehen, bei neuer Runde und beim Verlassen weg).
  Im Ersatzbild: `<g id="ziel-…" class="hotspot ziel">`; `.hotspot.ziel` ist außerhalb der Auftrags-Stufen nicht
  antippbar und nicht hervorgehoben, in Auftrags-Stufen sind dafür alle anderen `.hotspot` stumm (`.szene.ziele-an`).
- **Modeläden** (`module/zhenskaya/`, `module/muzhskaya/`, seit 12.12.2026): je `raum3d.js` mit Teilmodulen; Damen hell in
  Altrosa, Herren mit Nussholz und Maßatelier, beide mit GUM-Galerie vor den Schaufenstern. Kleidung, Schaufensterpuppe, gekleidete
  Personen, Spiegel und Ladenmöbel kommen aus der **Kleiderkammer `static/raum3d_mode.js`** (`import { mode }`, `const M = mode(k)`;
  alle Signaturen, Arten, Farben und Kosten im Kopfkommentar). Neue Kleidung oder Möbel dort ergänzen, nicht im Raum nachbauen.
  Arten und Farben müssen zu `naryad.teile` passen (Papierpuppe in `naryad.js` und 3D-Puppe zeigen dasselbe).
  - Seit 24.12.2026 kommen Hülle, Möbel und Ware aus Blender (`werkzeuge/mode_blender/LIESMICH.md`). Die `M.*`-Aufrufe für Möbel stehen noch im Bauplan, liefern aber
    nur Quader und Ablageplätze: `const nurMasse = merke(k)` vor dem Bauen, danach `nurMasse([was bleibt], [was sonst noch weg soll])`; `nurTeile(gruppe, pruefe)`
    behält von einer Gruppe einzelne Teile (Vorhang der Kabine). Beides in `static/raum3d_modell.js`.
  - Personen aus `M.person` sind verschmolzen (3 Zeichenaufrufe), `zieheAn` baut sie neu; nur die Puppe blendet Teile weich ein.
  - Der Spiegel ist ein Trugbild: eine Nische, in der mit `zeige({ art, farbe, passt })` eine Figur steht (zu eng / zu weit / passend).
  - `kto`: vier der sieben Personen gibt es nur in dieser Stufe; unsichtbare Personen haben keine Klickfläche.
  - Prüfstand 24.12. (Blender-Fassung): Raster je 71.400 Tipps, 0 ins Leere; Hinführen vollständig; richtiges Wort (`--woerter`, `pruefPunkte()`) Damen 93 %,
    Herren 90 %; höchstens 96 / 112 Aufrufe und rund 228.000 / 198.000 Dreiecke; Bildzeit 0,4–8 ms (1440×800, ohne Vsync, Güte 3).
  - Alte Fassung, 12./13.12.: Raster je 71.400 Tipps, 0 ins Leere; Hinführen Damen 25 + 31, Herren 20 + 37, alle angekommen; höchstens
    128 / 135 Aufrufe und 115.000 / 107.000 Dreiecke. Bildzeit auf der GT 710 ohne Vsync (Güte 0, acht Blickrichtungen): beide Läden 5–13 ms,
    zum Vergleich Bahnhof 5–9 ms, Supermarkt 21–32 ms. Je Raum eine frische Seite; einmal wiederholen – läuft nebenher etwas anderes auf der Karte, sind die
    Werte doppelt so hoch.
- `tippTest` meldet Auskunft-Personen mit `frag: true` (sie haben weder `hs` noch `name`).
- **Lenin-Mausoleum** (`module/mavzoley/raum3d.js` + `raum3d_vorraum.js` Vestibül und Trauerhalle, `raum3d_kino.js` Kinosaal,
  `raum3d_bau.js` Bauhelfer, `raum3d_stoffe.js` gemalte Oberflächen, `raum3d_masse.js` Maße; seit 19.12.): drei Säle hintereinander
  nach Norden (−z). 15 Wörter, 27 Drumherum (`werkzeuge/mavzoley/raum.py`), 17 Filmplakate als Ziele `ziel-film-<id>`.
  Für den Baustein `kino`: `aktion('leinwand', canvas | null)`, `aktion('bild')` (Canvas neu hochladen), `aktion('saal', { dunkel })`,
  `aktion('gesehen', [ids])`, `aktion('platz')` → Standplatz vor der Leinwand. `raum.angekommen(ort)` (in `static/raum3d.js`)
  wartet, bis der Weg dorthin zu Ende ist – erst dann beginnt der Film.
  Prüfstand 19.12.: Raster 61.200 Tipps, 0 ins Leere; Hinführen 15/15 Wörter, 27/27 Drumherum; höchstens 124 Aufrufe / 41.000 Dreiecke;
  auf der GT 710 60 Bilder/s, auch mit laufendem Film.
- **Einsteigen am Bahnhof** (`module/vokzal/raum3d_bahnsteig.js`): gibt es das Modul `poezd`, erscheint beim Entdecken
  näher als 4 m an der offenen Tür von Wagen 7 (x 1,5, z ≈ −6) der Knopf „🚆 Einsteigen – в ваго́н“ (unten Mitte, Klasse
  `r3-einsteigen`); Klick → `Gorod.oeffneModul('poezd', 'Я сажу́сь в по́езд.', 'Ich steige in den Zug.')`. Der Wechsel
  schließt den Bahnhofs-Raum sauber (`zeigeModul` → `G.raum3d.schliesse()` → `ende()`), „Zur Karte“ gilt im Zug wie überall.
- **Menschen** für alle Räume: `import { leute } from '/static/raum3d_leute.js'` → `mensch(o)` (Kleidung, sitzend,
  Dienstmütze `kappe`, Schulterstücke, Krawatte, Halstuch …) und `schaut(liste, dt, s)` (Köpfe drehen sich zum
  Besucher). Der Supermarkt nutzt dieselbe Datei.
- Wer ein Wort der Stufen in der Hand hält oder vor sich hat (Bordkarte der Passagierin), verdeckt mit dessen
  Klickfläche die eigene Mitte: den Tipp-Standplatz der Figur so legen, dass man an dem Ding vorbeischaut.
- Räume auch beim **zweiten** Öffnen ansehen (Gebäude verlassen, wieder hinein) und **mit Bildschirmfoto**, nicht nur per Raster: Das Raster bemerkt weder ein leeres Bild noch fehlende Farben.
- Bildrate: Festes wird am Ende je Material verschmolzen; Bewegliches mit `userData.einzeln = true`
  markieren, Massenware über `k.instanzen`. Keine weiteren Lichtquellen. Messen wie bei der Stadt
  (Chrome ohne Vsync, frische Seite je Messung).
