// Abnahmebilder in einem einzigen Prüfstandlauf: je Geschichte erster, mittlerer, letzter Satz, dazu alle Ortsknöpfe – als eine Tafel je Raum.
//   node werkzeuge/haus_abnahme.js <raum,raum,…> <zielordner> [--port 5090]      → <zielordner>/tafel_<raum>.jpg
const { starte } = require('./raum_pruefen.js'), fs = require('fs'), path = require('path');
(async () => {
    const [raeume, ziel] = process.argv.slice(2), port = process.argv.includes('--port') ? +process.argv[process.argv.indexOf('--port') + 1] : 5090;
    fs.mkdirSync(ziel, { recursive: true });
    const t = await starte({ port, breite: 1200, hoehe: 760 }), p = t.page;
    try {
        for (const m of raeume.split(',')) {
            const bilder = [], nimm = async (was) => { await p.evaluate(() => Gorod.raum3d.offen().angekommen(null, 40)); await t.pause(250); await foto(was); }, foto = async (was) => bilder.push([was, await (await p.$('.szene-rahmen')).screenshot({ encoding: 'base64', type: 'jpeg', quality: 80 })]);
            const orte = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'module', m, 'inhalt.json'), 'utf8')).raum.orte || [];
            await t.oeffne(m, 'entdecken');
            for (const o of orte) { if (o.x === undefined) await t.ruhig(3000); else { await t.stelle(o); await t.ruhig(2500); } await nimm(o.de); }
            await t.oeffne(m, 'istoriya');
            const zahl = await p.evaluate(() => document.querySelectorAll('.ge-karte').length);
            for (let g = 0; g < zahl; g++) {
                await p.evaluate((g) => document.querySelectorAll('.ge-karte')[g].click(), g); await t.pause(400);
                const n = await p.evaluate(() => document.querySelectorAll('.ge-saetze li').length);
                for (const k of [...new Set([0, n >> 1, n - 1])]) {
                    await p.evaluate((k) => document.querySelectorAll('.ge-saetze li')[k].click(), k); await t.ruhig(4000); await t.pause(200); await nimm(`G${g + 1} Satz ${k + 1}`);
                }
                await p.evaluate(() => { const a = document.querySelector('#ge-alle'); if (a) a.click(); }); await t.pause(200);
            }
            const url = await p.evaluate(async (bilder) => {
                const B = 480, H = 330, n = 4, c = document.createElement('canvas'); c.width = n * B; c.height = Math.ceil(bilder.length / n) * H; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height);
                for (let i = 0; i < bilder.length; i++) { const b = new Image(); b.src = 'data:image/jpeg;base64,' + bilder[i][1]; await b.decode(); const f = Math.min((B - 6) / b.width, (H - 24) / b.height), X = (i % n) * B, Y = (i / n | 0) * H;
                    x.drawImage(b, X, Y + 20, b.width * f, b.height * f); x.fillStyle = '#000'; x.font = '15px sans-serif'; x.fillText(bilder[i][0], X + 4, Y + 15); }
                return c.toDataURL('image/jpeg', 0.85);
            }, bilder);
            fs.writeFileSync(path.join(ziel, `tafel_${m}.jpg`), Buffer.from(url.split(',')[1], 'base64'));
            console.log(m, bilder.length, 'Bilder', t.fehler.splice(0).slice(0, 5));
        }
    } finally { await t.zu(); }
})().catch(e => { console.error(e); process.exit(1); });
