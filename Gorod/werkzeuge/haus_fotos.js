// Fotowand für die Ansicht ohne 3D: führt in einem Haus-Zimmer zu jedem Wort (und jedem Auftragsziel), schneidet die Bildmitte aus
// und schreibt module/<zimmer>/grafik/fotos.webp + fotos.json. Danach: python -X utf8 werkzeuge/haus_inhalt.py <zimmer>
// Aufruf: node werkzeuge/haus_fotos.js <zimmer> [--port 5090]
const path = require('path'), fs = require('fs');
const { starte } = require('./raum_pruefen.js');
(async () => {
    const zimmer = process.argv[2], port = process.argv.includes('--port') ? +process.argv[process.argv.indexOf('--port') + 1] : 5090;
    const dir = path.join(__dirname, '..', 'module', zimmer), inh = JSON.parse(fs.readFileSync(path.join(dir, 'inhalt.json'), 'utf8'));
    const ids = inh.woerter.map(w => w.id).concat(inh.umgebung.map(u => u.id).filter(i => inh.auftrag.ziele['ziel-u-' + i]));
    const t = await starte({ port, breite: 1280, hoehe: 800 });
    try {
        await t.oeffne(zimmer, 'entdecken');
        const S = 200, H = 150, n = 6, bilder = [];
        for (const id of ids) {
            const start = inh.raum.start; await t.stelle(start);
            await t.page.evaluate((i) => { Gorod.raum3d.offen().fuehreZu(i); }, inh.woerter.some(w => w.id === id) ? 'hs-' + id : id);
            await t.page.evaluate(() => Gorod.raum3d.offen().angekommen(null, 30));      // Weg zu Ende gehen – auf langen Straßen reichen 5 s nicht
            await t.ruhig(5000);
            await t.page.evaluate(() => { const s = document.createElement('style'); s.id = 'nurraum'; s.textContent = '.r3 > *:not(canvas) { visibility: hidden !important; } .r3-pfeil { display: none !important; }'; document.head.append(s); });
            const r = await t.page.evaluate(() => { const b = document.querySelector('.r3 canvas').getBoundingClientRect(); return { x: b.left, y: b.top, w: b.width, h: b.height }; });
            const w = Math.min(r.w, r.h * 4 / 3) * 0.62, h = w * 3 / 4;
            bilder.push(await t.page.screenshot({ encoding: 'base64', clip: { x: r.x + (r.w - w) / 2, y: r.y + (r.h - h) / 2, width: w, height: h } }));
            await t.page.evaluate(() => document.getElementById('nurraum').remove());
        }
        const url = await t.page.evaluate(async (bilder, S, H, n) => {
            const c = document.createElement('canvas'); c.width = n * S; c.height = Math.ceil(bilder.length / n) * H; const g = c.getContext('2d');
            for (let i = 0; i < bilder.length; i++) { const m = new Image(); m.src = 'data:image/png;base64,' + bilder[i]; await m.decode(); g.drawImage(m, (i % n) * S, Math.floor(i / n) * H, S, H); }
            return c.toDataURL('image/webp', 0.82);
        }, bilder, S, H, n);
        fs.writeFileSync(path.join(dir, 'grafik', 'fotos.webp'), Buffer.from(url.split(',')[1], 'base64')); fs.writeFileSync(path.join(dir, 'grafik', 'fotos.json'), JSON.stringify(ids));
        console.log(`${ids.length} Bilder → module/${zimmer}/grafik/fotos.webp`);
    } finally { await t.zu(); }
})().catch(e => { console.error(e); process.exit(1); });
