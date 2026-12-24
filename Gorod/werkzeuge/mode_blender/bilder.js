// Malt die Schilder, Plakate und Teppiche beider Modeläden (malen.js), packt sie auf eine Tafel, schreibt atlas.json (liest kit.py)
// und t_bilder.webp in beide Module. Aufruf: node werkzeuge/mode_blender/bilder.js   – danach die Modelle neu backen (Lagen ändern sich).
const path = require('path'), fs = require('fs');
const puppeteer = require(path.join(__dirname, '..', '..', '..', 'Vokabeltrainer', 'node_modules', 'puppeteer-core'));
(async () => {
    const browser = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', args: ['--no-first-run'] });
    try {
        const seite = await browser.newPage();
        seite.on('pageerror', e => { console.error(e.message); process.exitCode = 1; });
        await seite.addScriptTag({ content: fs.readFileSync(path.join(__dirname, 'malen.js'), 'utf8') + '\nwindow.FELDER = FELDER;' });
        const { url, atlas } = await seite.evaluate(() => {
            const N = 2048, R = 8, atlas = { groesse: N };
            let x = R, y = R, zeile = 0;
            for (const [id, [w, h]] of Object.entries(FELDER).sort((a, b) => b[1][1] - a[1][1])) {
                if (x + w + R > N) { x = R; y += zeile + 2 * R; zeile = 0; }
                atlas[id] = [x, y, w, h]; x += w + 2 * R; zeile = Math.max(zeile, h);
            }
            if (y + zeile > N) throw new Error('Tafel zu klein: ' + (y + zeile));
            const cv = document.createElement('canvas'); cv.width = cv.height = N;
            const c = cv.getContext('2d'); c.fillStyle = '#8a7a68'; c.fillRect(0, 0, N, N);
            for (const [id, [w, h, f]] of Object.entries(FELDER)) {
                const t = document.createElement('canvas'), [a, b] = atlas[id]; t.width = w; t.height = h; f(t.getContext('2d'), w, h);
                c.drawImage(t, a - 4, b - 4, w + 8, h + 8); c.drawImage(t, a, b);
            }
            return { url: cv.toDataURL('image/webp', 0.9), atlas };
        });
        fs.writeFileSync(path.join(__dirname, 'atlas.json'), JSON.stringify(atlas));
        for (const m of ['zhenskaya', 'muzhskaya']) {
            const o = path.join(__dirname, '..', '..', 'module', m, 'modell'); fs.mkdirSync(o, { recursive: true });
            fs.writeFileSync(path.join(o, 't_bilder.webp'), Buffer.from(url.split(',')[1], 'base64'));
        }
        console.log('Felder:', Object.keys(atlas).length - 1);
    } finally { await browser.close(); }
})().catch(e => { console.error(e); process.exit(1); });
