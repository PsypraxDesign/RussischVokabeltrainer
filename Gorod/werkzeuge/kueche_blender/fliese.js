// Malt das Gschel-Fliesenbild der Küche (2 × 2 Fliesen à 15 cm, wie bisher in module/kukhnya/kueche_stoffe.js) in doppelter
// Auflösung und legt es als module/kukhnya/modell/t_fliese.webp ab. Aufruf: node werkzeuge/kueche_blender/fliese.js
const path = require('path'), fs = require('fs');
const puppeteer = require(path.join(__dirname, '..', '..', '..', 'Vokabeltrainer', 'node_modules', 'puppeteer-core'));

function malen(N) {
    const cv = document.createElement('canvas'); cv.width = cv.height = N;
    const c = cv.getContext('2d'), k = N / 256;                  // Linienstärken wie im Original (256 px)
    function petal(x, y, len, wid, ang, tief = '#17428f', hell = '#5b86cf') {
        c.save(); c.translate(x, y); c.rotate(ang);
        const g = c.createLinearGradient(0, 0, 0, -len); g.addColorStop(0, tief); g.addColorStop(0.55, hell); g.addColorStop(1, '#dfe9f8');
        c.fillStyle = g; c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(wid, -len * 0.25, wid * 0.8, -len * 0.85, 0, -len); c.bezierCurveTo(-wid * 0.8, -len * 0.85, -wid, -len * 0.25, 0, 0); c.fill();
        c.strokeStyle = tief; c.lineWidth = 1.1 * k; c.stroke();
        c.restore();
    }
    function kachelA(x0, y0, s, drehung) {
        c.save(); c.translate(x0 + s / 2, y0 + s / 2); c.rotate(drehung);
        for (let i = 0; i < 4; i++) { c.save(); c.rotate(i * Math.PI / 2 + Math.PI / 4); petal(0, 0, s * 0.46, s * 0.1, 0, '#1b4592', '#7aa0d8'); c.restore(); }
        for (let i = 0; i < 6; i++) petal(0, 0, s * 0.27, s * 0.095, i * Math.PI / 3);
        c.fillStyle = '#17428f'; c.beginPath(); c.arc(0, 0, s * 0.045, 0, 7); c.fill();
        c.fillStyle = '#e8eefa'; c.beginPath(); c.arc(0, 0, s * 0.02, 0, 7); c.fill();
        for (let i = 0; i < 4; i++) {
            c.save(); c.rotate(i * Math.PI / 2); c.translate(s * 0.4, s * 0.4);
            for (let j = 0; j < 3; j++) petal(0, 0, s * 0.15, s * 0.04, Math.PI * 0.75 + (j - 1) * 0.5, '#1f4c9a', '#8fb0e0');
            c.restore();
        }
        c.restore();
    }
    function kachelB(x0, y0, s, drehung) {
        c.save(); c.translate(x0 + s / 2, y0 + s / 2); c.rotate(drehung);
        c.strokeStyle = '#1b4592'; c.lineWidth = 2.2 * k; c.beginPath(); c.moveTo(0, -s * 0.4); c.lineTo(s * 0.4, 0); c.lineTo(0, s * 0.4); c.lineTo(-s * 0.4, 0); c.closePath(); c.stroke();
        c.lineWidth = 1 * k; c.beginPath(); c.moveTo(0, -s * 0.34); c.lineTo(s * 0.34, 0); c.lineTo(0, s * 0.34); c.lineTo(-s * 0.34, 0); c.closePath(); c.stroke();
        for (let i = 0; i < 4; i++) { c.save(); c.rotate(i * Math.PI / 2); petal(0, 0, s * 0.24, s * 0.085, 0, '#1b4592', '#6f98d4'); c.restore(); }
        for (let i = 0; i < 4; i++) { c.save(); c.rotate(i * Math.PI / 2 + Math.PI / 4); c.fillStyle = '#2a5aae'; for (let j = 0; j < 3; j++) { c.beginPath(); c.arc(0, -s * 0.31 - j * s * 0.045, (2.2 - j * 0.4) * k, 0, 7); c.fill(); } c.restore(); }
        for (let i = 0; i < 4; i++) { c.save(); c.rotate(i * Math.PI / 2); c.translate(s * 0.4, s * 0.4); petal(0, 0, s * 0.18, s * 0.05, Math.PI * 0.75, '#1f4c9a', '#9db8e4'); c.restore(); }
        c.restore();
    }
    const s = N / 2;
    [[kachelA, 0], [kachelB, Math.PI / 4], [kachelB, 0], [kachelA, Math.PI / 2]].forEach(([f, d], i) => {
        const x = (i % 2) * s, y = Math.floor(i / 2) * s;
        const g = c.createLinearGradient(x, y, x + s, y + s); g.addColorStop(0, '#fbfcfe'); g.addColorStop(1, '#e9eef6');
        c.fillStyle = g; c.fillRect(x, y, s, s);
        f(x, y, s, d);
        c.strokeStyle = 'rgba(255,255,255,.9)'; c.lineWidth = 2 * k; c.strokeRect(x + 2 * k, y + 2 * k, s - 4 * k, s - 4 * k);
    });
    const f = 1.5 * k;
    c.fillStyle = '#b9c0cb'; c.fillRect(0, s - f, N, 2 * f); c.fillRect(s - f, 0, 2 * f, N); c.fillRect(0, 0, N, f); c.fillRect(0, 0, f, N); c.fillRect(0, N - f, N, f); c.fillRect(N - f, 0, f, N);
    return cv.toDataURL('image/webp', 0.9);
}

(async () => {
    const browser = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', args: ['--no-first-run'] });
    const seite = await browser.newPage();
    const url = await seite.evaluate(malen, 512);
    await browser.close();
    const ziel = path.join(__dirname, '..', '..', 'module', 'kukhnya', 'modell', 't_fliese.webp');
    fs.writeFileSync(ziel, Buffer.from(url.split(',')[1], 'base64'));
    console.log('geschrieben', ziel, fs.statSync(ziel).size, 'Bytes');
})();
