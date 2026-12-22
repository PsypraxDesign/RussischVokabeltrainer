// Kontaktabzug der Filme im Mausoleum: malt jede Szene zu mehreren Zeiten und misst die Malzeit.
// Aufruf: node werkzeuge/film_bilder.js <film-id> [--modul dom] [--ziel <ordner>] [--zeiten 1,5,9] [--szene <id>] [--gross]
//   ohne --gross: ein Blatt je Film, eine Zeile je Szene (Bilder 480 × 270)
//   mit --gross (nur mit --szene): jede Zeit als eigenes Bild in voller Größe
// Braucht keinen Server: die Dateien gehen über eine abgefangene Adresse an Chrome.
const path = require('path'), fs = require('fs');
const puppeteer = require(path.join(__dirname, '..', '..', 'Vokabeltrainer', 'node_modules', 'puppeteer-core'));
const a = process.argv.slice(2), film = a[0], wert = (n, s) => (a.includes(n) ? a[a.indexOf(n) + 1] : s);
const filme = (m) => path.join(__dirname, '..', 'module', m, 'filme'), ordner = filme(wert('--modul', 'mavzoley'));
const ziel = wert('--ziel', '.'), zeiten = wert('--zeiten', '1,5,9').split(',').map(Number), nur = wert('--szene', null), gross = a.includes('--gross') && nur;

(async () => {
    const browser = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', args: ['--no-first-run', '--mute-audio'] });
    try {
        const page = await browser.newPage();
        page.on('pageerror', e => console.log('FEHLER', e.message));
        page.on('console', m => { if (m.type() === 'error') console.log('FEHLER', m.text()); });
        await page.setRequestInterception(true);
        page.on('request', r => {
            const u = new URL(r.url());
            if (u.hostname !== 'film.test') return /fonts\.g/.test(u.hostname) ? r.continue() : r.abort();
            if (u.pathname === '/') return r.respond({ contentType: 'text/html', body: '<meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Caveat:wght@700&family=Manrope:wght@600;800&family=PT+Serif:wght@400;700&family=Playfair+Display:wght@700;800&display=swap" rel="stylesheet"><body>' });
            const name = path.basename(u.pathname), p = path.join(name === 'pinsel.js' ? filme('mavzoley') : ordner, name);
            return fs.existsSync(p) ? r.respond({ contentType: 'text/javascript; charset=utf-8', body: fs.readFileSync(p) }) : r.respond({ status: 404, body: '' });
        });
        await page.goto('http://film.test/');
        const erg = await page.evaluate(async (film, zeiten, nur, gross) => {
            await Promise.all(['700 40px "PT Serif"', '800 40px "Playfair Display"', '800 40px Manrope', '700 40px Caveat'].map(f => document.fonts.load(f, 'Жя')));
            const P = await import('/pinsel.js'), f = (await import(`/${film}.js`)).default;
            const ids = Object.keys(f.szenen).filter(s => !nur || s === nur), zeit = {}, bilder = [];
            const w = gross ? 1024 : 480, h = gross ? 576 : 270, voll = document.createElement('canvas'); voll.width = 1024; voll.height = 576;
            const c = voll.getContext('2d', { willReadFrequently: false });
            const blatt = document.createElement('canvas'); blatt.width = zeiten.length * (w + 8); blatt.height = ids.length * (h + 26); const b = blatt.getContext('2d'); b.fillStyle = '#222'; b.fillRect(0, 0, blatt.width, blatt.height);
            ids.forEach((id, j) => {
                P.leeren();
                zeiten.forEach((t, i) => {
                    c.save(); c.clearRect(0, 0, 1024, 576); f.szenen[id](c, t); c.restore(); c.globalAlpha = 1;
                    if (gross) bilder.push([`${film}_${id}_${t}`, voll.toDataURL('image/png')]);
                    else { b.drawImage(voll, i * (w + 8), j * (h + 26) + 22, w, h); b.fillStyle = '#ffd'; b.font = '15px sans-serif'; b.fillText(`${id}  t=${t}`, i * (w + 8) + 6, j * (h + 26) + 16); }
                });
                const t0 = performance.now(); for (let n = 0; n < 20; n++) { c.save(); f.szenen[id](c, 2 + n * 0.05); c.restore(); } c.getImageData(0, 0, 1, 1);
                zeit[id] = +((performance.now() - t0) / 20).toFixed(1);
            });
            if (!gross) bilder.push([film, blatt.toDataURL('image/png')]);
            return { zeit, bilder, plakat: f.plakat, plakatDa: !!(f.plakat && f.szenen[f.plakat.szene]) };
        }, film, zeiten, nur, gross);
        fs.mkdirSync(ziel, { recursive: true });
        erg.bilder.forEach(([n, d]) => { const p = path.resolve(ziel, n + '.png'); fs.writeFileSync(p, Buffer.from(d.split(',')[1], 'base64')); console.log(p); });
        console.log('Malzeit je Bild (ms):', JSON.stringify(erg.zeit), erg.plakatDa ? '' : 'FEHLER: plakat.szene fehlt');
    } finally { await browser.close(); }
})().catch(e => { console.error(e); process.exit(1); });
