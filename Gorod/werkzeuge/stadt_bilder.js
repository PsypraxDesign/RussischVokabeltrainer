// Bilder und Bildzeiten aus der 3D-Stadt (eigener Testserver, nie der des Nutzers).
// Aufruf: node werkzeuge/stadt_bilder.js --port 5090 --ziel <ordner> [--name praefix] [--abend] [--messen] [--woerter] "x,z,dreh[,hoch[,abstand]]" …
//   dreh 0 = Blick nach Süden (+z, Basilius), π = Norden, π/2 = Osten (GUM), −π/2 = Westen (Kreml); hoch = Blick heben; abstand = Kamera (1 = üblich)
//   --woerter: Raster über jedes Bild – welche Wörter kommen, welche der Stadt sind von keinem Ort aus zu treffen?
//   --messen: echte Bildzeit je Standort, nach jedem Bild wird auf die Grafikkarte gewartet (alt gegen neu vergleichen!)
const path = require('path'), fs = require('fs');
const { starte } = require('./raum_pruefen.js');
(async () => {
    const a = process.argv.slice(2), opt = {}, orte = [];
    for (let i = 0; i < a.length; i++) if (['--abend', '--messen', '--woerter'].includes(a[i])) opt[a[i].slice(2)] = true; else if (a[i].startsWith('--')) opt[a[i].slice(2)] = a[++i]; else orte.push(a[i]);
    const ziel = path.resolve(opt.ziel || '.');
    fs.mkdirSync(ziel, { recursive: true });
    const t = await starte({ port: +(opt.port || 5090), breite: 1440, hoehe: 860, args: opt.messen ? ['--disable-gpu-vsync', '--disable-frame-rate-limit'] : [] });
    try {
        let n = 0;
        const alle = (orte.length ? orte : ['2,-112,0']).map(o => { const [x, z, dreh = 0, hoch = 0, abstand = 1] = o.split(',').map(Number); return { x, z, dreh, hoch, abstand }; });
        // Die Stadt wird nur einmal gebaut, danach springt die Figur von Ort zu Ort
        const los = Date.now();
        await t.page.evaluate((p) => { Gorod.stand.stadt3d = { welt: 'moskva', ...p }; return Gorod.zeigeStadt3D(); }, { x: alle[0].x, z: alle[0].z, dreh: alle[0].dreh, abend: !!opt.abend });
        await t.page.waitForFunction(() => document.getElementById('stadt3d') && !document.getElementById('s3-laden') && Gorod.stadt3dInfo, { timeout: 60000 });
        console.log(`Aufbau: ${((Date.now() - los) / 1000).toFixed(1)} s`);
        await t.page.evaluate(() => { document.getElementById('s3-hilfe').style.display = 'none'; });
        await t.pause(opt.messen ? 4000 : 1200);      // beim Messen erst alles übersetzen und hochladen lassen
        const gezaehlt = {};
        for (const o of alle) {
            await t.page.evaluate((p) => Gorod.stadt3dStelle(p), o);
            await t.pause(opt.messen ? 700 : 350);
            const i = await t.page.evaluate(() => Gorod.stadt3dInfo());
            if (opt.woerter) {
                const e = await t.page.evaluate(() => { const z = {}; for (let x = -0.95; x < 1; x += 0.1) for (let y = -0.9; y < 1; y += 0.12) { const w = Gorod.stadt3dTipp(x, y); z[w] = (z[w] || 0) + 1; } return z; });
                console.log(Object.values(o).join(), JSON.stringify(e)); Object.assign(gezaehlt, e); continue;
            }
            const datei = path.join(ziel, `${opt.name || 'stadt'}_${++n}.png`);
            let zeit = '';
            if (opt.messen) { const m = await t.page.evaluate(() => Gorod.stadt3dMessen(60)); zeit = `${m.mittel.toFixed(1)} ms je Bild (längstes ${m.max.toFixed(1)})`; }
            else await (await t.page.$('#stadt3d')).screenshot({ path: datei });
            console.log(opt.messen ? Object.values(o).join() : datei, `${i.aufrufe} Aufrufe, ${i.dreiecke} Dreiecke`, zeit);
        }
        if (opt.woerter) console.log('nicht getroffen:', (await t.page.evaluate(() => Object.keys(Gorod.stadtWorte))).filter(w => !gezaehlt[w]).join(', ') || 'keins');
        console.log(t.fehler.length ? 'Konsole:\n' + [...new Set(t.fehler)].slice(0, 15).join('\n') : 'Konsole: sauber');
    } finally { await t.zu(); }
})().catch(e => { console.error(e); process.exit(1); });
