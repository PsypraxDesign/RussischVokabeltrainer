// Maltafel eines Zimmers: malt alle Felder aus malen/<zimmer>.js und legt sie als module/dom/modell/t_<zimmer>.webp ab;
// die Lagen kommen nach atlas/<zimmer>.json (liest kit.py). malen/gemeinsam.js wird vorher geladen (zufall, farbe, blume, baum …).
// malen/<zimmer>.js:  const GROESSE = 1024;  const FELDER = { teppich: [breit, hoch, (c, w, h) => { … }], … };   – die Lage auf der Tafel packt dieses Skript.
// Aufruf: node werkzeuge/haus_blender/bilder.js <zimmer> [--ansehen <datei.png>]
const path = require('path'), fs = require('fs');
const puppeteer = require(path.join(__dirname, '..', '..', '..', 'Vokabeltrainer', 'node_modules', 'puppeteer-core'));
const zimmer = process.argv[2], schau = process.argv.includes('--ansehen') ? process.argv[process.argv.indexOf('--ansehen') + 1] : null;
(async () => {
    const browser = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', args: ['--no-first-run'] });
    try {
        const seite = await browser.newPage();
        seite.on('pageerror', e => { console.error(e.message); process.exitCode = 1; });
        const q = ['gemeinsam', zimmer].map(n => fs.readFileSync(path.join(__dirname, 'malen', n + '.js'), 'utf8')).join('\n');
        await seite.addScriptTag({ content: q + '\nwindow.FELDER = FELDER; window.GROESSE = GROESSE;' });
        const erg = await seite.evaluate(() => {
            const N = GROESSE, A = { groesse: N }, R = 12, frei = [];       // Regale: hohe Felder zuerst, je Zeile von links
            let x = 0, y = 0, zeile = 0;
            for (const [id, [w, h]] of Object.entries(FELDER).sort((a, b) => b[1][1] - a[1][1])) {
                const luecke = frei.find(f => f.x + w + R <= N && f.h >= h);
                if (luecke) { A[id] = [luecke.x, luecke.y, w, h]; luecke.x += w + R; continue; }
                if (x + w > N) { frei.push({ x, y, h: zeile }); x = 0; y += zeile + R; zeile = 0; }
                if (y + h > N) throw new Error(`Tafel voll bei ${id} (${w}×${h}): GROESSE erhöhen (512, 1024, 2048) oder Felder verkleinern`);
                A[id] = [x, y, w, h]; x += w + R; zeile = Math.max(zeile, h);
            }
            const cv = document.createElement('canvas'); cv.width = cv.height = N;
            const c = cv.getContext('2d'); c.fillStyle = '#8a7a68'; c.fillRect(0, 0, N, N);
            for (const [id, [w, h, male]] of Object.entries(FELDER)) {
                const t = document.createElement('canvas'); t.width = w; t.height = h; male(t.getContext('2d'), w, h);
                const [X, Y] = A[id]; c.drawImage(t, X - 5, Y - 5, w + 10, h + 10); c.drawImage(t, X, Y);
            }
            return { A, webp: cv.toDataURL('image/webp', 0.88), png: cv.toDataURL('image/png') };
        });
        fs.writeFileSync(path.join(__dirname, 'atlas', zimmer + '.json'), JSON.stringify(erg.A, null, 1));
        const ziel = path.join(__dirname, '..', '..', 'module', 'dom', 'modell', `t_${zimmer}.webp`);
        fs.writeFileSync(ziel, Buffer.from(erg.webp.split(',')[1], 'base64'));
        if (schau) fs.writeFileSync(schau, Buffer.from(erg.png.split(',')[1], 'base64'));
        console.log('geschrieben', ziel, Math.round(fs.statSync(ziel).size / 1024), 'KB');
    } finally { await browser.close(); }
})().catch(e => { console.error(e.message); process.exit(1); });
