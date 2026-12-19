// Bilder aus einem 3D-Raum: stellt sich an Plätze und speichert Screenshots (nur der Raum, ohne Tafel).
// Aufruf: node werkzeuge/raum_bilder.js <modul> --port 5090 --ziel <ordner> [--stufe kochen] [--tu "JS …"] [--warte ms] [--name praefix] [--ganz] "x,z,dreh,neig[,e]" …
//   dreh 0 = Blick nach Norden (−z), π/2 = nach Westen (gegen den Uhrzeiger); e = Ebene (nur im Wohnhaus, sonst weglassen)
//   --tu läuft vor den Bildern in der Seite; der Raum ist Gorod.raum3d.offen(). --ganz = ganze Seite mit Tafel.
const path = require('path'), fs = require('fs');
const { starte } = require('./raum_pruefen.js');
(async () => {
    const a = process.argv.slice(2), opt = {}, rest = [];
    for (let i = 0; i < a.length; i++) if (a[i] === '--ganz') opt.ganz = true; else if (a[i].startsWith('--')) opt[a[i].slice(2)] = a[++i]; else rest.push(a[i]);
    const modul = rest.shift(), ziel = path.resolve(opt.ziel || '.');
    fs.mkdirSync(ziel, { recursive: true });
    const t = await starte({ port: +(opt.port || 5090), breite: 1280, hoehe: 800 });
    try {
        const mf = await t.modulFehler(); if (mf.length) console.log('Modul-Fehler:', mf.slice(0, 12));
        await t.oeffne(modul, opt.stufe || 'entdecken');
        if (opt.tu) { const r = await t.page.evaluate((js) => { const x = (0, eval)(js); return x && x.then ? null : JSON.stringify(x); }, opt.tu); if (r) console.log('Ergebnis:', r); }
        if (opt.warte) await t.pause(+opt.warte);
        let n = 0;
        for (const p of rest.length ? rest : [null]) {
            if (p) { const [x, z, dreh = 0, neig = 0, e = 0] = p.split(',').map(Number); await t.stelle({ x, z, dreh, neig, e }); }
            await t.pause(350);
            const datei = path.join(ziel, `${opt.name || modul}_${++n}.png`), el = opt.ganz ? t.page : await t.page.$('.r3');
            await el.screenshot({ path: datei });
            const i = await t.info();
            console.log(datei, `${i.aufrufe} Aufrufe, ${i.dreiecke} Dreiecke`);
        }
        console.log(t.fehler.length ? 'Konsole:\n' + [...new Set(t.fehler)].slice(0, 15).join('\n') : 'Konsole: sauber');
    } finally { await t.zu(); }
})().catch(e => { console.error(e); process.exit(1); });
