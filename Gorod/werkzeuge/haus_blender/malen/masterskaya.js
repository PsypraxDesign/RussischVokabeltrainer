// Maltafel Atelier (masterskaya): das angefangene Oma-Porträt, fertige Bilder, Skizzen, leere Leinwand, Etiketten.
const GROESSE = 1024;
const leinen = (c, w, h) => { const r = zufall(3); for (let i = 0; i < w * h / 60; i++) { c.fillStyle = r() > 0.5 ? 'rgba(255,255,255,.18)' : 'rgba(90,70,40,.10)'; c.fillRect(r() * w, r() * h, 3, 1); } };
const pinselfleck = (c, x, y, rx, ry, f, a = 0) => { c.fillStyle = f; c.beginPath(); c.ellipse(x, y, rx, ry, a, 0, 7); c.fill(); };

// Das Porträt: oben fertig gemalt (Oma mit Brille und Dutt – aber mit Ohren, Schnurrhaaren und grünen Augen wie Barsik), unten erst Kohlestriche
function omaKater(c, w, h) {
    voll(c, w, h, '#efe6d2'); leinen(c, w, h);
    const r = zufall(9);
    for (let i = 0; i < 90; i++) pinselfleck(c, r() * w, r() * h * 0.62, 26 + r() * 34, 9 + r() * 10, ['#7ea6a0', '#6e96a8', '#90b4a4', '#5f869a'][i % 4], r() * 3);
    const x = w / 2, y = h * 0.36;
    // Ohren (wie beim Kater)
    form(c, '#c98a4e', [[x - 92, y - 38], [x - 78, y - 128], [x - 24, y - 84]]); form(c, '#c98a4e', [[x + 92, y - 38], [x + 78, y - 128], [x + 24, y - 84]]);
    form(c, '#e8a89a', [[x - 78, y - 56], [x - 72, y - 108], [x - 42, y - 82]]); form(c, '#e8a89a', [[x + 78, y - 56], [x + 72, y - 108], [x + 42, y - 82]]);
    // Gesicht
    pinselfleck(c, x, y + 8, 84, 96, '#ecc4a4'); pinselfleck(c, x - 36, y + 34, 20, 14, 'rgba(220,120,100,.45)'); pinselfleck(c, x + 36, y + 34, 20, 14, 'rgba(220,120,100,.45)');
    // Haar mit Dutt, grau-orange gemischt
    pinselfleck(c, x, y - 62, 88, 44, '#bdb6ac'); pinselfleck(c, x, y - 108, 32, 26, '#c9c2b8'); pinselfleck(c, x - 74, y - 24, 16, 40, '#c98a4e', 0.2); pinselfleck(c, x + 74, y - 24, 16, 40, '#c98a4e', -0.2);
    for (let i = 0; i < 14; i++) strich(c, i % 2 ? '#c98a4e' : '#948d84', 3, [[x - 70 + i * 10, y - 78], [x - 76 + i * 11, y - 48]]);
    // grüne Katzenaugen hinter runder Brille
    [-1, 1].forEach(s => { pinselfleck(c, x + s * 34, y - 2, 17, 13, '#d9e6a0'); pinselfleck(c, x + s * 34, y - 2, 5, 12, '#1d2a1a'); kreis(c, x + s * 36, y - 7, 3, '#fff'); c.strokeStyle = '#5a4630'; c.lineWidth = 4; c.beginPath(); c.arc(x + s * 34, y - 2, 26, 0, 7); c.stroke(); });
    strich(c, '#5a4630', 4, [[x - 8, y - 4], [x + 8, y - 4]]);
    form(c, '#c0605a', [[x - 11, y + 26], [x + 11, y + 26], [x, y + 40]]);
    strich(c, '#8a3b34', 3, [[x, y + 40], [x, y + 50], [x - 16, y + 58]]); strich(c, '#8a3b34', 3, [[x, y + 50], [x + 16, y + 58]]);
    [-1, 1].forEach(s => [-10, 4, 18].forEach((d, i) => strich(c, '#4a3a2a', 2, [[x + s * 26, y + 40 + i * 4], [x + s * 134, y + 30 + d]])));
    // unten: noch nicht gemalt – nur Kohlestriche (Kragen, Schultern, Hände)
    const k = 'rgba(70,60,55,.75)';
    strich(c, k, 2.5, [[x - 40, y + 100], [x - 130, y + 170], [x - 150, h - 20]]); strich(c, k, 2.5, [[x + 40, y + 100], [x + 130, y + 170], [x + 152, h - 20]]);
    strich(c, k, 2, [[x - 44, y + 104], [x, y + 150], [x + 44, y + 104]]); strich(c, k, 2, [[x - 58, y + 120], [x - 4, y + 172]]);
    for (let i = 0; i < 5; i++) strich(c, k, 1.6, [[x - 36 + i * 18, y + 214], [x - 40 + i * 18, y + 236]]);
    strich(c, k, 2, [[x - 46, y + 210], [x + 52, y + 208]]);
    schrift(c, 'Ба́бушка', w * 0.72, h - 26, 24, '#8a3b2f', { font: 'Segoe Script, cursive' });
}

const FELDER = {
    portret: [360, 460, omaKater],
    sonnen: [220, 280, (c, w, h) => { voll(c, w, h, '#5c7ea8'); c.fillStyle = '#a9743f'; c.fillRect(0, h * 0.82, w, h * 0.18); leinen(c, w, h); form(c, '#d9a441', [[w * 0.34, h * 0.62], [w * 0.66, h * 0.62], [w * 0.6, h * 0.86], [w * 0.4, h * 0.86]]); [[0.3, 0.3, 40], [0.68, 0.24, 44], [0.52, 0.48, 36], [0.24, 0.55, 28], [0.76, 0.52, 30]].forEach(([x, y, r]) => { strich(c, '#4f7a38', 5, [[w / 2, h * 0.64], [x * w, y * h]]); blume(c, x * w, y * h, r, '#f2c233', '#7a4a1e', 12); }); }],
    landschaft: [300, 210, (c, w, h) => { verlauf(c, w, h, '#a9cbe4', '#e9eecd'); wolke(c, w * 0.7, h * 0.22, 90); form(c, '#7fa66a', [[0, h * 0.62], [w * 0.3, h * 0.42], [w * 0.62, h * 0.66], [w * 0.8, h * 0.54], [w, h * 0.62], [w, h], [0, h]]); form(c, '#c9b152', [[0, h * 0.74], [w, h * 0.7], [w, h], [0, h]]); haus(c, w * 0.28, h * 0.72, 56); baum(c, w * 0.74, h * 0.76, 80); strich(c, '#e6d9b0', 9, [[w * 0.3, h * 0.74], [w * 0.42, h * 0.86], [w * 0.36, h]]); }],
    katze: [190, 230, (c, w, h) => { voll(c, w, h, '#2f4f6a'); leinen(c, w, h); const x = w / 2, y = h * 0.5; pinselfleck(c, x, h * 0.94, 70, 62, '#c98a4e'); form(c, '#c98a4e', [[x - 56, y - 16], [x - 48, y - 82], [x - 12, y - 46]]); form(c, '#c98a4e', [[x + 56, y - 16], [x + 48, y - 82], [x + 12, y - 46]]); pinselfleck(c, x, y, 58, 50, '#d99a5c'); [-1, 1].forEach(s => { pinselfleck(c, x + s * 22, y - 6, 12, 10, '#cfe070'); pinselfleck(c, x + s * 22, y - 6, 3, 9, '#141a10'); }); form(c, '#c0605a', [[x - 8, y + 12], [x + 8, y + 12], [x, y + 22]]); [-1, 1].forEach(s => [-6, 6].forEach(d => strich(c, '#fff3dc', 1.6, [[x + s * 14, y + 24], [x + s * 70, y + 20 + d]]))); schrift(c, 'Ба́рсик', x, h - 18, 22, '#ffe9b0'); }],
    meer2: [180, 230, (c, w, h) => { verlauf(c, w, h, '#f0c9a0', '#f4e3c4'); c.fillStyle = '#4f8aa0'; c.fillRect(0, h * 0.55, w, h * 0.45); for (let i = 0; i < 14; i++) strich(c, i % 2 ? '#8fc0c8' : '#2f6478', 4, [[(i * 53) % w, h * 0.6 + i * 6], [(i * 53) % w + 40, h * 0.6 + i * 6]]); kreis(c, w * 0.65, h * 0.4, 20, '#fff1c8'); leinen(c, w, h); }],
    abstrakt: [220, 220, (c, w, h) => { voll(c, w, h, '#ece3cf'); const r = zufall(21), f = ['#c23b32', '#2f5f95', '#e6bd3a', '#2b2e33', '#3d8a5a', '#d97a2f']; for (let i = 0; i < 14; i++) { const x = r() * w, y = r() * h; if (i % 3 === 0) kreis(c, x, y, 10 + r() * 30, f[i % 6]); else form(c, f[i % 6], [[x, y], [x + 20 + r() * 60, y + r() * 30 - 15], [x + r() * 30, y + 20 + r() * 50]]); } for (let i = 0; i < 5; i++) strich(c, '#1b1b1b', 3, [[r() * w, r() * h], [r() * w, r() * h]]); leinen(c, w, h); }],
    skizze_hand: [150, 200, (c, w, h) => { voll(c, w, h, '#f6f1e2'); const k = '#4a4440'; strich(c, k, 2.4, [[50, 190], [46, 130], [30, 96], [38, 90], [56, 112], [56, 50], [68, 48], [70, 104], [76, 36], [90, 38], [88, 104], [98, 48], [110, 52], [104, 112], [116, 76], [126, 82], [112, 150], [104, 190]]); for (let i = 0; i < 9; i++) strich(c, 'rgba(74,68,64,.4)', 1.4, [[52 + i * 6, 150 + (i % 3) * 4], [62 + i * 6, 136]]); schrift(c, 'рука́', 108, 22, 20, k, { font: 'Segoe Script, cursive' }); }],
    skizze_auge: [150, 200, (c, w, h) => { voll(c, w, h, '#f6f1e2'); const k = '#4a4440'; [[60, 1], [140, 0.7]].forEach(([y, q]) => { c.strokeStyle = k; c.lineWidth = 2.4; c.beginPath(); c.moveTo(75 - 56 * q, y); c.quadraticCurveTo(75, y - 40 * q, 75 + 56 * q, y); c.quadraticCurveTo(75, y + 34 * q, 75 - 56 * q, y); c.stroke(); kreis(c, 75, y - 2, 17 * q, '#77706a'); kreis(c, 75, y - 2, 8 * q, '#26221f'); kreis(c, 80, y - 8, 3, '#fff'); }); }],
    skizze_apfel: [150, 120, (c, w, h) => { voll(c, w, h, '#f6f1e2'); const k = '#5a504a'; [[45, 66, 30], [100, 70, 24]].forEach(([x, y, r]) => { c.strokeStyle = k; c.lineWidth = 2.2; c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke(); strich(c, k, 2.4, [[x, y - r], [x + 6, y - r - 12]]); for (let i = 0; i < 7; i++) strich(c, 'rgba(90,80,74,.45)', 1.3, [[x - r * 0.1 + i * 4, y + r * 0.7], [x + r * 0.2 + i * 4, y]]); }); }],
    leer: [200, 260, (c, w, h) => { voll(c, w, h, '#f1ead8'); leinen(c, w, h); c.strokeStyle = 'rgba(90,70,45,.25)'; c.lineWidth = 3; c.strokeRect(3, 3, w - 6, h - 6); strich(c, 'rgba(80,70,64,.6)', 2, [[60, 170], [80, 90], [130, 84], [150, 168]]); }],
    tuch: [220, 150, (c, w, h) => { voll(c, w, h, '#f4eee0'); for (let x = 0; x < w; x += 44) { c.fillStyle = 'rgba(178,58,52,.55)'; c.fillRect(x, 0, 16, h); } for (let y = 0; y < h; y += 44) { c.fillStyle = 'rgba(178,58,52,.4)'; c.fillRect(0, y, w, 16); } leinen(c, w, h); }],
    dose: [256, 80, (c, w, h) => { voll(c, w, h, '#e9e4d6'); c.fillStyle = '#2f5f95'; c.fillRect(0, 14, w, 52); schrift(c, 'КРА́СКА', w * 0.25, h / 2, 26, '#fff', { font: 'Arial' }); schrift(c, 'КРА́СКА', w * 0.75, h / 2, 26, '#fff', { font: 'Arial' }); }],
};
