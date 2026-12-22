// Sucht Löcher in den Filmbildern des Mausoleums: malt jede Szene auf zwei verschiedenfarbige Gründe.
// Wo sich die Bilder unterscheiden, scheint der Untergrund durch (Kamera fährt über den Bildrand, Fläche fehlt).
// Prüft zugleich: gleiche Zeit → gleiches Bild, keine Fehler bei langen Szenen, Malzeit im eingeschwungenen Zustand.
// Aufruf: node werkzeuge/film_raender.js [film …] [--modul dom] [--zeiten 0,3,7,12,20,32]   (ohne Film: alle)
const path = require('path'), fs = require('fs');
const puppeteer = require(path.join(__dirname, '..', '..', 'Vokabeltrainer', 'node_modules', 'puppeteer-core'));
const a = process.argv.slice(2), mo = a.indexOf('--modul'), modul = mo >= 0 ? a.splice(mo, 2)[1] : 'mavzoley', z = a.indexOf('--zeiten');
const filmOrdner = (m) => path.join(__dirname, '..', 'module', m, 'filme'), ordner = filmOrdner(modul);
const zeiten = (z >= 0 ? a.splice(z, 2)[1] : '0,3,7,12,20,32').split(',').map(Number);
const filme = a.length ? a : fs.readdirSync(ordner).filter(f => /\.js$/.test(f) && !/^(index|pinsel|(.*_)?figuren)\.js$/.test(f)).map(f => f.slice(0, -3));

(async () => {
    const browser = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', args: ['--no-first-run', '--mute-audio'] });
    let maengel = 0;
    try {
        const page = await browser.newPage();
        await page.setRequestInterception(true);
        page.on('request', r => {
            const u = new URL(r.url()), name = path.basename(u.pathname), p = path.join(name === 'pinsel.js' ? filmOrdner('mavzoley') : ordner, name);
            if (u.hostname !== 'film.test') return r.abort();
            if (u.pathname === '/') return r.respond({ contentType: 'text/html', body: '<meta charset="utf-8"><link rel="icon" href="data:,"><body>' });
            return fs.existsSync(p) ? r.respond({ contentType: 'text/javascript; charset=utf-8', body: fs.readFileSync(p) }) : r.respond({ status: 404, body: '' });
        });
        await page.goto('http://film.test/');
        for (const film of filme) {
            const erg = await page.evaluate(async (film, zeiten) => {
                const P = await import('/pinsel.js'), f = (await import(`/${film}.js`)).default, raus = [], ms = {};
                const c = new OffscreenCanvas(1024, 576).getContext('2d'), k = new OffscreenCanvas(256, 144).getContext('2d', { willReadFrequently: true });
                k.imageSmoothingEnabled = false;
                const mal = (id, t, grund) => { c.save(); c.fillStyle = grund; c.fillRect(0, 0, 1024, 576); f.szenen[id](c, t); c.restore(); c.globalAlpha = 1; k.drawImage(c.canvas, 0, 0, 256, 144); return k.getImageData(0, 0, 256, 144).data; };
                const anders = (p, q) => { let n = 0, x0 = 256, x1 = 0, y0 = 144, y1 = 0; for (let i = 0; i < p.length; i += 4) if (Math.abs(p[i] - q[i]) + Math.abs(p[i + 1] - q[i + 1]) + Math.abs(p[i + 2] - q[i + 2]) > 24) { n++; const x = i / 4 % 256, y = Math.floor(i / 4 / 256); x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); } return n ? `${n} Punkte, x ${x0 * 4}–${x1 * 4 + 3}, y ${y0 * 4}–${y1 * 4 + 3}` : ''; };
                for (const id of Object.keys(f.szenen)) {
                    P.leeren();
                    for (const t of zeiten) {
                        try {
                            const m = mal(id, t, '#ff00ff'), g = mal(id, t, '#00ff00'), m2 = mal(id, t, '#ff00ff');
                            const loch = anders(m, g), wackel = anders(m, m2);
                            if (loch) raus.push(`${id} t=${t}: Loch (${loch})`); if (wackel) raus.push(`${id} t=${t}: zweimal gemalt, zwei Bilder (${wackel})`);
                        } catch (e) { raus.push(`${id} t=${t}: ${e.message}`); }
                    }
                    const t0 = performance.now(); for (let n = 0; n < 40; n++) f.szenen[id](c, 3 + n * 0.05); c.getImageData(0, 0, 1, 1); ms[id] = +((performance.now() - t0) / 40).toFixed(1);
                }
                return { raus, ms };
            }, film, zeiten);
            maengel += erg.raus.length;
            console.log(erg.raus.length ? 'MANGEL' : 'ok    ', film, JSON.stringify(erg.ms)); erg.raus.forEach(r => console.log('    ', r));
        }
        console.log(maengel ? maengel + ' Mängel' : 'Keine Löcher.');
    } finally { await browser.close(); }
})().catch(e => { console.error(e); process.exit(1); });
