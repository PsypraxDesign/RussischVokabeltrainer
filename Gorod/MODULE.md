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
| `praeposition` | ja | `в` oder `на` (Я иду́ в/на …) |
| `satz_hin`, `satz_hin_de` | nein | gesprochen beim Hineingehen |
| `stufen` | ja | Reihenfolge der Bausteine: `entdecken`, `hoeren`, `dialog`, `bezahlen`, `wo`, `etagen`, `aufzug`, `pass`, `gepaeck`, `zoll`, `fahrplan`, `fahrkarte`, `zug`, `einkaufen`, `theke`, `kasse`, `stundenplan`, `unterricht`, `anprobe`, `rechnen`, `literatur`, `wege`, `durchsagen`, Zug: `platz`, `verstauen`, `tee`, `provodnitsa`, `sosedi`, `klasse` |
| `grafik` | ja | `{ "aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg" }` |
| `stufen_titel` | nein | eigene Namen in der Stufenleiste, z. B. `{ "einkaufen": "Ranzen packen" }` |
| `farbe` | nein | Akzentfarbe des Gebäudes |
| `breite` | nein | Breite der Fassade auf der Straße in px (Standard 215) |
| `in_stadt` | nein | `false`: kein Haus in der 3D-Stadt (nicht in `FREIE_PLAETZE`, kein Metro-Ziel) – das Modul steht nur auf der gezeichneten Straße und wird von anderen Modulen aus geöffnet (`Gorod.oeffneModul(id, satz, satzDe)`, z. B. Zug vom Bahnsteig). Der Server reicht das Feld durch. |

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
  `bewohner[]` {`ru`, `de`} für Sätze wie „Ба́бушка живёт на пя́том этаже́“. Die Stufe legt ein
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

## Grafik

- `innen.svg`, viewBox frei (Café: 0 0 1000 620). Jede Klickfläche ist eine
  `<g id="hs-…" class="hotspot">`; ein unsichtbares `<rect class="treffer"
  fill="transparent">` vergrößert die Fläche für kleine Dinge.
- Was erst beim Servieren erscheint: `<g id="tisch-…" class="aufgetischt">`.
- Eine Kreidetafel `<g id="tafel-text">` füllt der Kern mit dem Menü.
- ids in Mustern/Verläufen mit Modul-Präfix (`cafe-…`), damit sich Module nicht stören.
- Text im Bild: Schriften des Kerns (`Caveat`, `PT Serif`, `Playfair Display`).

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
- **Regel für die Ware:** Ein Wort der Stufen steht nur an seiner Klickfläche. Was sonst im Regal steht,
  bekommt einen eigenen Namen (`k.zone`) – sonst tippt man beim Hören „richtig“ und bekommt nichts.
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
- **Zug von innen** (`module/poezd/raum3d.js` Wagen 7 Kupé und 6 Speisewagen, `raum3d_klassen.js` Wagen 9 Sitzwagen,
  8 Platzkart, 5 СВ, `raum3d_masse.js`; seit 12.12.): ein langer Raum entlang x, fünf Wagen mit Übergängen, Landschaft
  zieht hinter den Fenstern vorbei (eigener Zeitgeber, `k.fordere(1)`). 20 Wörter, 43 Drumherum, 56 Ziele (50 Plätze
  `ziel-m<wagen>-<nr>`, 6 Verstau-Orte in Abteil II). `aktion('verstauen', { ziel, ding })` zeigt das Gepäck am Ort,
  `aktion('platz', { ziel })` eine Marke über dem Platz. Aus dem Zug zurück: `Gorod.ankunft = 'bahnsteig'` vor
  `oeffneModul('vokzal')` – der Bahnhof startet dann vor der Wagentür.
  Prüfstand 12.12.: Raster 107.640 Tipps, 0 ins Leere; 20/20 Wörter, 56/56 Ziele; höchstens ~130 Aufrufe / 38.000 Dreiecke.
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
- **Einsteigen am Bahnhof** (`module/vokzal/raum3d_bahnsteig.js`): gibt es das Modul `poezd`, erscheint beim Entdecken
  näher als 4 m an der offenen Tür von Wagen 7 (x 1,5, z ≈ −6) der Knopf „🚆 Einsteigen – в ваго́н“ (unten Mitte, Klasse
  `r3-einsteigen`); Klick → `Gorod.oeffneModul('poezd', 'Я сажу́сь в по́езд.', 'Ich steige in den Zug.')`. Der Wechsel
  schließt den Bahnhofs-Raum sauber (`zeigeModul` → `G.raum3d.schliesse()` → `ende()`), „Zur Karte“ gilt im Zug wie überall.
- **Menschen** für alle Räume: `import { leute } from '/static/raum3d_leute.js'` → `mensch(o)` (Kleidung, sitzend,
  Dienstmütze `kappe`, Schulterstücke, Krawatte, Halstuch …) und `schaut(liste, dt, s)` (Köpfe drehen sich zum
  Besucher). Der Supermarkt nutzt dieselbe Datei.
- Wer ein Wort der Stufen in der Hand hält oder vor sich hat (Bordkarte der Passagierin), verdeckt mit dessen
  Klickfläche die eigene Mitte: den Tipp-Standplatz der Figur so legen, dass man an dem Ding vorbeischaut.
- Bildrate: Festes wird am Ende je Material verschmolzen; Bewegliches mit `userData.einzeln = true`
  markieren, Massenware über `k.instanzen`. Keine weiteren Lichtquellen. Messen wie bei der Stadt
  (Chrome ohne Vsync, frische Seite je Messung).
