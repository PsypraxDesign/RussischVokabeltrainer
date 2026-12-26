// Findet russische Sätze und Antworten in module/*/inhalt.json ohne deutsche Übersetzung.
// Ohne Übersetzung zeigt eine Erklärung oben nur die aneinandergereihten Wortbedeutungen („Wort für Wort“,
// G.wortFuerWort in static/kern.js) statt des ganzen Satzes auf Deutsch.
//
// Aufruf: node werkzeuge/uebersetzung_pruefen.js [modul] [--alle]
//   --alle: jede Fundstelle einzeln statt nur gezählt
// Rückgabecode 1, wenn Lücken da sind.
//
// Was geprüft wird (jedes Feld mit russischem Text, der kein deutsches Wort enthält):
//   text, ru   → braucht ein Geschwisterfeld `de` (Dialogzeilen, Antworten, Fragen, Durchsagen, Literaturzeilen,
//                Aufträge `aufgaben[].ru` und `danach.ru`, Auskunft, Bewohner, Räume …)
//   satz       → Beispielsatz einer Wortkarte: `satz_de` oder Eintrag in static/saetze_de.json
//                (Schlüssel wie G.satzDe in kern.js); in Antworten (wege `richtig.satz`) zählt das `de` der Frage
//   <name>     → jedes andere Feld mit mindestens zwei russischen Wörtern (muster, nichtda, akk, zettel, lob …)
//                braucht `<name>_de` (oder – für Sätze, die der Baustein mit der Frage übersetzt – gleich unten
//                unter AUSNAHMEN aufgeführt)
//
// AUSNAHMEN (bewusst, jeweils mit Grund):
//   *.status, fahrplan.zuege[].ziel, durchsagen.fluege[]  – Zeilen der Anzeigetafeln (Status/Ziel in Großbuchstaben);
//                                                          sie stehen nur auf der Tafel, nie als Satz in einer Erklärung
//   kasus.aufgaben[].anzeige.*                             – Tafelzeile, Fahrkarte, Schild in „Fälle am Bahnhof“ (Großbuchstaben)
//   bild.zeit, bild.ziel.schild                            – Beschriftung im Bild von „Gehen & Fahren“; die Frage
//                                                          darunter trägt die Übersetzung des ganzen Satzes
//   woerter[].ru / umgebung[].ru / menue[].ru / raeume[].ru, auftrag.ziele.*.ru – Namen von Dingen: haben `de`
//                                                          (Wortkarte zeigt die Übersetzung), sonst Fund wie oben
//   hinweis                                                – deutscher Erklärtext mit eingestreuten russischen Beispielen
//   teile[].erkl                                           – Erklärung zu einem Satzstück (Fernsehen), deutsch mit russischen Formen
//   .akk                                                   – Wortform im Akkusativ, wird in einen Satz mit `muster_de` eingesetzt
//   .posten, .liste_satz                                   – Kassenzettel-Zeilen (Waren stehen mit `de` in `liste[]` des Einkaufszettels)
//                                                          und der vorgelesene ganze Zettel; beide erscheinen nicht als antippbarer Satz
//   reisende[].p.*                                         – Platzhalter-Werte für {…} in Texten; geprüft wird stattdessen,
//                                                          dass jeder Platzhalter in `text` UND `de` für jeden Reisenden gefüllt ist
//   einkaufen_text, grammatik.*.titel, bilet.ziel, .name, .autor – Überschriften, Orts- und Eigennamen, nicht antippbar
//   richtig.satz in wege                                   – ganzer Satz zur Frage; `de` der Frage übersetzt ihn
//   <name>_ru                                              – gilt als übersetzt, wenn `<name>_de` da ist (puppe_ru/puppe_de)
//   kino.filme[].jahr = „3-й уро́к“                        – Nummer der Unterrichtsstunde (Schule), eine Bezeichnung, kein Satz
const fs = require('fs'), path = require('path');
const wurzel = path.join(__dirname, '..');
const args = process.argv.slice(2);
const alle = args.includes('--alle');
const nur = args.find(a => !a.startsWith('--'));
const KYR = /[А-Яа-яЁё]/;
const DEUTSCH = /[a-zäöüß]{4}/;   // Erklärtexte (Aufgabenstellungen) sind deutsch und brauchen keine Übersetzung

// Satzübersetzungen aus werkzeuge/saetze.py – gleiche Schlüsselbildung wie G.satzDe in static/kern.js
const schluessel = (ru) => String(ru || '').replace(/́/g, '').replace(/ё/g, 'е').replace(/Ё/g, 'Е')
    .toLowerCase().split(/\s+/).filter(Boolean).join(' ');
const saetzeDe = JSON.parse(fs.readFileSync(path.join(wurzel, 'static', 'saetze_de.json'), 'utf8'));

const hat = (s) => typeof s === 'string' && s.trim() !== '';
const woerter = (s) => (s.match(/[А-Яа-яЁё́]+/g) || []).length;
// Anzeigetafeln und Bildbeschriftungen (siehe oben)
const TAFEL = /\.status$|\.kasus\.aufgaben\[\]\.anzeige\.|\.status\.|\.fluege\[\]|\.zuege\[\]\.ziel$|\.bild\.zeit$|\.bild\.ziel\.schild$/;
// Felder, die keine übersetzungspflichtigen Sätze sind (Begründung im Kopf)
const AUSNAHME_PFAD = /\.hinweis$|\.teile\[\]\.erkl$|\.akk$|\.posten(\[\]\.ru)?$|\.liste_satz$|\.p\.[^.]+$|^\.?einkaufen_text|\.grammatik\.[^.]+\.titel$|\.bilet\.ziel$|\.name$|\.autor$/;

const STUNDE = /^\d+-й уро́к$/;   // Stundenzähler der Schule

const zaehler = {};
let summe = 0;
const melde = (m, pfad, text) => {
    const k = `${m} ${pfad}`;
    (zaehler[k] = zaehler[k] || { n: 0, bsp: [] }).n++;
    zaehler[k].bsp.push(text);
    summe++;
};

for (const m of fs.readdirSync(path.join(wurzel, 'module'))) {
    if (nur && m !== nur) continue;
    const datei = path.join(wurzel, 'module', m, 'inhalt.json');
    if (!fs.existsSync(datei)) continue;
    const daten = JSON.parse(fs.readFileSync(datei, 'utf8'));
    (function gang(o, pfad, vorfahrDe) {
        if (Array.isArray(o)) return o.forEach(x => gang(x, pfad + '[]', vorfahrDe));
        if (!o || typeof o !== 'object') return;
        for (const k in o) {
            const v = o[k];
            if (typeof v === 'string' && KYR.test(v) && !DEUTSCH.test(v) && !TAFEL.test(pfad + '.' + k) && !AUSNAHME_PFAD.test(pfad + '.' + k) && !(pfad + '.' + k === '.kino.filme[].jahr' && STUNDE.test(v))) {
                if (k === 'text' || k === 'ru') {
                    if (!hat(o.de)) melde(m, pfad + '.' + k, v);
                } else if (k === 'satz') {
                    // Antwort mit Satz (wege): Übersetzung der Frage; sonst satz_de oder saetze_de.json
                    if (!hat(o.satz_de) && !saetzeDe[schluessel(v)] && !hat(vorfahrDe)) melde(m, pfad + '.' + k, v);
                } else if (/_de$/.test(k) || k === 'de') {
                    // Übersetzungsfelder selbst
                } else if (woerter(v) >= 2 && !hat(o[k + '_de']) && !(/_ru$/.test(k) && hat(o[k.replace(/_ru$/, '_de')]))) {
                    melde(m, pfad + '.' + k, v);
                }
            }
        }
        // `de` der Frage gilt für die Antwortsätze darunter (richtig.satz), nicht darüber hinaus
        for (const k in o) gang(o[k], pfad + '.' + k, k === 'richtig' || k === 'falsch' ? o.de : '');
    })(daten, '', '');
    // Platzhalter {schluessel} in Text und Übersetzung der Gespräche: jeder Reisende muss sie füllen
    // (reisende[].p, dazu {summe}/{summe_de} aus dem Preis) – sonst steht in der Übersetzung ein nacktes „{neu_de}“
    const reise = daten.reise;
    if (reise && reise.szenen && Array.isArray(reise.reisende)) {
        const stellen = [];
        (function sammle(o, pfad) {
            if (Array.isArray(o)) return o.forEach(x => sammle(x, pfad + '[]'));
            if (!o || typeof o !== 'object') return;
            for (const k in o) if (typeof o[k] === 'string' && (k === 'text' || k === 'de') && /\{\w+\}/.test(o[k])) stellen.push([pfad + '.' + k, o[k]]);
            for (const k in o) sammle(o[k], pfad + '.' + k);
        })(reise.szenen, '.reise.szenen');
        for (const [pfad, t] of stellen) {
            for (const r of reise.reisende) {
                for (const [, key] of t.matchAll(/\{(\w+)\}/g)) {
                    const preis = r.preis || Object.values(r.preise || {}).some(x => x && x.preis);
                    if (!hat((r.p || {})[key]) && !(preis && (key === 'summe' || key === 'summe_de'))) melde(m, `${pfad} Platzhalter {${key}} ungefüllt bei ${r.id}`, t);
                }
            }
        }
    }
}
for (const [k, v] of Object.entries(zaehler)) {
    console.log(`${String(v.n).padStart(4)}  ${k}  | ${v.bsp[0]}`);
    if (alle) v.bsp.forEach(t => console.log('        ' + t));
}
console.log(summe ? `\n${summe} Stellen ohne Übersetzung.` : 'Alles übersetzt.');
process.exitCode = summe ? 1 : 0;
