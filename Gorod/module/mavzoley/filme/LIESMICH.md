# Filme im Kino des Mausoleums – Auftrag für Film-Autoren

Jeder Film = zwei Dateien mit denselben Szenen-ids:
- `werkzeuge/mavzoley/film_<id>.py` – Untertitel und Fragen (→ `inhalt.json`, Skript `werkzeuge/mavzoley_inhalt.py`)
- `module/mavzoley/filme/<id>.js` – die gemalten, bewegten Bilder (Canvas 2D, 1024 × 576)

## Ablauf im Kino
Vorspann → je Szene: Bild bewegt sich, die Erzählerstimme liest `ru`, darunter das Untertitelband (Russisch und/oder Deutsch,
beides umschaltbar, jedes Wort antippbar) → Überblendung → nach dem Film die Fragen. Eine Szene dauert so lange wie die Stimme
plus Nachlauf, meist **7–14 s** (nach „Pause“ oder „Nochmal“ länger): Bewegung muss bis t ≈ 20 sinnvoll weitergehen oder ruhig
auslaufen; das Wesentliche ist ab t ≈ 1 zu sehen.

## Texte (`film_<id>.py`)
```python
FILM = dict(
  id="rus", jahr="862", ru="Ки́евская Русь", de="Die Kiewer Rus",
  szenen=[
    dict(id="ladya", jahr="862", ru="По ре́кам плыву́т ладьи́.", de="Auf den Flüssen fahren Boote.",
         info="Ein bis zwei Sätze Hintergrund auf Deutsch (Geschichte; wo nützlich ein Wort zur Sprache)."),
  ],
  fragen=[dict(ru="Когда́ …?", de="Wann …?", richtig=("в 988 году́", "im Jahr 988"),
               falsch=[("в 862 году́", "im Jahr 862", "862 beginnt die Geschichte der Rus mit Rjurik.")], erkl="optional, deutsch")],
)
```
- 5–6 Szenen, 3 Fragen je Film (je 2 falsche Antworten, jede mit `de` und einem **erklärenden** Hinweis: was an der Antwort
  falsch ist / wozu sie gehört). Die Fragen prüfen, was im Film zu hören war; keine Antwort darf auch richtig sein.
- **Russisch A2, natürlich und fehlerfrei:** ein bis zwei kurze Hauptsätze je Szene, höchstens ~14 Wörter; meist Präteritum,
  konkrete Verben, keine Partizipien, kaum Nebensätze. Zentrale Vokabeln wiederholen. Ein schweres Wort je Szene ist erlaubt
  (крепостны́е, восста́ние …) und wird in `info` erklärt.
- **Jedes mehrsilbige russische Wort trägt die Betonung** (U+0301 hinter dem Vokal; ё braucht keine) – auch Namen, auch in Antworten
  und in russischen Wörtern in `info`/Hinweisen. Jahreszahlen als Ziffern mit Wort: „в 1861 году́“.
- `de` ist eine schlichte, natürliche Übersetzung des ganzen Satzes.
- **Geschichtlich genau und fair:** gesicherte Fakten, keine Legende als Tatsache (Legenden so benennen: „Ле́топись расска́зывает: …“).
  Keine Verherrlichung, kein Feindbild; Opfer und Verbrechen beim Namen nennen. Die Kiewer Rus ist gemeinsames Erbe von
  Belarus, Russland und der Ukraine. Daten vor 1918: bekannte Jahreszahl; Tagesdaten nach heutigem Kalender nur, wenn nötig.

## Bilder (`<id>.js`)
```js
import { himmel, wasser, schiff, weich, ebene } from './pinsel.js';
export default {
    id: 'rus',
    plakat: { szene: 'ladya', t: 4 },          // dieses Bild hängt als Plakat im Kinosaal: klar, erkennbar, starke Komposition
    szenen: {
        ladya(c, t) { … },                     // t = Sekunden seit Szenenbeginn
    },
};
```
- Alles gemalt, keine Bilddateien, kein `Math.random`/`Date`: gleiche Zeit → gleiches Bild (`zufall(saat)`).
- Werkzeuge in `pinsel.js` (Kopfkommentar, Optionen bei `figur`): **erst lesen.** Eigene Hilfsfunktionen in die eigene Filmdatei;
  `pinsel.js` nicht ändern (mehrere Autoren arbeiten gleichzeitig).
- **Jede Epoche im Bildstil ihrer Zeit** – das macht das Kino unverwechselbar. Nicht einfach Figuren nebeneinander stellen:
  Vorder-, Mittel-, Hintergrund, Licht, Kamerafahrt (`kamera`, Parallaxe), ein Blickfang, eine kleine Handlung je Szene
  (etwas geschieht und ist nach ~5 s zu Ende oder läuft weich weiter). Wechsel der Einstellung: weit – halbnah – Detail.
- **Das untere Fünftel (y > 450) wird vom Untertitelband verdeckt:** dort nur Boden/Wasser, nichts Wichtiges. Figuren mit den Füßen
  bei y ≈ 440–470 oder größer angeschnitten. Wenig Schrift im Bild (Jahr, Ortsnamen auf Karten; auf Russisch, ohne Betonung).
- Malzeit: höchstens **8 ms je Bild** (zeigt `film_bilder.js`). Unbewegtes in `ebene('<film>-<name>', …)`; nie `c.filter`, nie `shadowBlur`,
  kein `getImageData`. Schwarz-Weiß entsteht durch graue Farben.
- `c.save()/restore()` paarweise; am Ende keine Reste (globalAlpha, Transform).
- Gewalt andeuten, nicht zeigen (Silhouetten, leere Schuhe, Kerzen, Rauch am Horizont).

## Prüfen
`node werkzeuge/film_bilder.js <id> --ziel <ordner>` → Kontaktabzug (t = 1, 5, 9) und Malzeit; mit `--szene <id> --gross --zeiten 3,8`
volle Größe. **Ansehen und mindestens zweimal verbessern**: Anatomie, Überschneidungen, schwebende Figuren, Lesbarkeit, Komposition.
Danach `node werkzeuge/film_raender.js <id>` → muss „Keine Löcher.“ melden (Stellen, an denen bei Kamerafahrten keine Fläche gemalt ist;
höchstens fünf Filme je Aufruf). Die Malzeiten enthalten dort den einmaligen Aufbau der zwischengespeicherten Ebenen.
