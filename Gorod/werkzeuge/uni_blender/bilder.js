// Malt alle Bilder der Universität (malen.js) auf zwei Tafeln: module/vysotka/modell/t_bilder.webp (Foyer) und t_bilder2.webp (Hörsaal). Lagen: atlas.json, atlas2.json (auch von kit.py gelesen).
// Aufruf: node werkzeuge/uni_blender/bilder.js
const path = require('path'), fs = require('fs');
const puppeteer = require(path.join(__dirname, '..', '..', '..', 'Vokabeltrainer', 'node_modules', 'puppeteer-core'));

(async () => {
    const browser = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', args: ['--no-first-run'] });
    try {
        const seite = await browser.newPage();
        seite.on('pageerror', e => { console.error(e.message); process.exitCode = 1; });
        const quelle = fs.readFileSync(path.join(__dirname, 'malen.js'), 'utf8').replace(/export function/g, 'function');
        await seite.addScriptTag({ content: quelle + '\nwindow.FELDER = FELDER;' });
        for (const nr of ['', '2']) {
        const ATLAS = JSON.parse(fs.readFileSync(path.join(__dirname, `atlas${nr}.json`), 'utf8'));
        const url = await seite.evaluate((A) => {
            const cv = document.createElement('canvas'); cv.width = cv.height = A.groesse;
            const c = cv.getContext('2d'); c.fillStyle = '#6a5a48'; c.fillRect(0, 0, A.groesse, A.groesse);
            for (const [id, r] of Object.entries(A)) {
                if (id === 'groesse') continue;
                const [x, y, w, h] = r, t = document.createElement('canvas'); t.width = w; t.height = h;
                window.FELDER[id](t.getContext('2d'), w, h);
                c.drawImage(t, x - 4, y - 4, w + 8, h + 8);          // Rand auffüllen: beim Verkleinern läuft nichts hinein
                c.drawImage(t, x, y);
            }
            return cv.toDataURL('image/webp', 0.9);
        }, ATLAS);
        const ziel = path.join(__dirname, '..', '..', 'module', 'vysotka', 'modell', `t_bilder${nr}.webp`);
        fs.writeFileSync(ziel, Buffer.from(url.split(',')[1], 'base64'));
        console.log('geschrieben', ziel, Math.round(fs.statSync(ziel).size / 1024), 'KB');
        }
    } finally { await browser.close(); }
})();
