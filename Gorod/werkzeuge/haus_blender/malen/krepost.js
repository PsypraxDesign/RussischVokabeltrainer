// Maltafel der Peter-und-Paul-Festung: Schilder, Adler am Tor, Grabtafel, Zifferblatt, Blick über die Newa (selbst gemalt).
const GROESSE = 2048;

const tafelfeld = (grund, rand, zeilen) => (c, w, h) => {
    voll(c, w, h, grund); c.strokeStyle = rand; c.lineWidth = 8; c.strokeRect(8, 8, w - 16, h - 16);
    zeilen.forEach(([t, y, px, f]) => schrift(c, t, w / 2, y, px, f || '#2a2118', { max: w - 40 }));
};

function newa(c, w, h) {
    verlauf(c, w, h, '#8fb8dc', '#d9e8f2', '#f4ead6');
    wolke(c, w * 0.18, h * 0.18, 90); wolke(c, w * 0.72, h * 0.12, 120);
    const ufer = h * 0.6;
    // gegenüber: der Winterpalast – grün mit weißen Säulen
    const x0 = w * 0.2, br = w * 0.6, y0 = ufer - h * 0.22;
    c.fillStyle = '#5f9c8c'; c.fillRect(x0, y0, br, h * 0.22);
    c.fillStyle = '#f4f0e4'; c.fillRect(x0, y0 - 6, br, 8); c.fillRect(x0, y0 + h * 0.105, br, 5);
    for (let i = 0; i < 46; i++) {
        const x = x0 + 6 + i * br / 46;
        c.fillStyle = '#f4f0e4'; c.fillRect(x, y0 + 4, 4, h * 0.2);
        c.fillStyle = '#35505a'; c.fillRect(x + 6, y0 + 10, 4, h * 0.06); c.fillRect(x + 6, y0 + h * 0.13, 4, h * 0.06);
    }
    for (let i = 0; i < 24; i++) kreis(c, x0 + 12 + i * br / 24, y0 - 9, 3, '#7a6a4a');
    [[0, 0.14, '#c98d58'], [0.08, 0.1, '#d8b98a'], [0.81, 0.13, '#c9a070'], [0.9, 0.17, '#a9b8c4']].forEach(([x, hh, f]) => { c.fillStyle = f; c.fillRect(w * x, ufer - h * hh, w * 0.09, h * hh); });
    // Granitufer und Fluss
    c.fillStyle = '#8d8780'; c.fillRect(0, ufer, w, h * 0.06);
    c.fillStyle = '#4f7d99'; c.fillRect(0, ufer + h * 0.06, w, h);
    const r = zufall(7);
    for (let i = 0; i < 230; i++) strich(c, i % 3 ? '#8fb6c9' : '#35607c', 2, [[r() * w, ufer + h * 0.08 + r() * h * 0.32], [0, 0]].map((p, j, a) => (j ? [a[0][0] + 14 + r() * 26, a[0][1]] : p)));
    // ein weißes Ausflugsschiff
    form(c, '#f4f0e4', [[w * 0.58, h * 0.8], [w * 0.76, h * 0.8], [w * 0.735, h * 0.86], [w * 0.6, h * 0.86]]);
    c.fillStyle = '#c0453a'; c.fillRect(w * 0.6, h * 0.845, w * 0.14, 5);
    c.fillStyle = '#f4f0e4'; c.fillRect(w * 0.62, h * 0.755, w * 0.1, h * 0.045);
    for (let i = 0; i < 7; i++) { c.fillStyle = '#35505a'; c.fillRect(w * 0.627 + i * w * 0.013, h * 0.765, 7, 9); }
}

function adler(c, w, h) {
    voll(c, w, h, '#ece5d2');
    const m = w / 2;
    for (const s of [-1, 1]) {
        for (let i = 0; i < 5; i++) form(c, '#3a3328', [[m + s * 18, h * 0.46 + i * 9], [m + s * (w * 0.42 - i * 12), h * 0.2 + i * 24], [m + s * (w * 0.4 - i * 14), h * 0.34 + i * 24], [m + s * 20, h * 0.62 + i * 6]]);
        form(c, '#3a3328', [[m + s * 6, h * 0.4], [m + s * 46, h * 0.18], [m + s * 74, h * 0.22], [m + s * 50, h * 0.25], [m + s * 60, h * 0.3], [m + s * 22, h * 0.42]]);
        kreis(c, m + s * 46, h * 0.21, 4, '#e0ac34');
        strich(c, '#e0ac34', 6, [[m + s * 22, h * 0.72], [m + s * 58, h * 0.84]]);
    }
    form(c, '#3a3328', [[m - 30, h * 0.38], [m + 30, h * 0.38], [m + 22, h * 0.76], [m, h * 0.92], [m - 22, h * 0.76]]);
    form(c, '#b8412f', [[m - 22, h * 0.45], [m + 22, h * 0.45], [m + 22, h * 0.6], [m, h * 0.7], [m - 22, h * 0.6]]);
    form(c, '#e0ac34', [[m - 26, h * 0.17], [m - 30, h * 0.05], [m - 12, h * 0.11], [m, h * 0.02], [m + 12, h * 0.11], [m + 30, h * 0.05], [m + 26, h * 0.17]]);
}

function zifferblatt(c, w, h) {
    voll(c, w, h, '#1f2b33'); kreis(c, w / 2, h / 2, w * 0.47, '#e0ac34'); kreis(c, w / 2, h / 2, w * 0.42, '#1f2b33');
    for (let i = 1; i <= 12; i++) { const a = i / 6 * Math.PI; schrift(c, String(i), w / 2 + Math.sin(a) * w * 0.33, h / 2 - Math.cos(a) * w * 0.33, w * 0.09, '#f4d68a'); }
    strich(c, '#f4d68a', 9, [[w / 2, h / 2], [w / 2, h * 0.24]]); strich(c, '#f4d68a', 13, [[w / 2, h / 2], [w / 2 - w * 0.04, h * 0.31]]); kreis(c, w / 2, h / 2, 10, '#f4d68a');
}

const FELDER = {
    haupt: [520, 300, tafelfeld('#efe9da', '#8f2f2a', [['ПЕТРОПАВЛОВСКАЯ', 62, 44, '#8f2f2a'], ['КРЕПОСТЬ', 118, 52, '#8f2f2a'], ['основана 16 (27) мая 1703 года', 178, 28], ['Заячий остров', 222, 34], ['музей истории города', 262, 26, '#555']])],
    mittag: [320, 200, tafelfeld('#23405c', '#e0ac34', [['ПОЛДЕНЬ', 66, 46, '#f4d68a'], ['12:00', 134, 62, '#fff4dc']])],
    bastion: [520, 130, tafelfeld('#efe9da', '#3a3328', [['ТРУБЕЦКОЙ БАСТИОН', 48, 40], ['тюрьма-музей', 95, 30, '#8f2f2a']])],
    nummer: [130, 100, tafelfeld('#3a3328', '#e0ac34', [['КАМЕРА', 34, 22, '#f4d68a'], ['47', 70, 38, '#fff4dc']])],
    peter: [300, 90, tafelfeld('#e9e2d2', '#b89a4a', [['ПЁТР I', 46, 46, '#6a5320']])],
    nikolai: [300, 90, tafelfeld('#e9e2d2', '#b89a4a', [['НИКОЛАЙ II', 34, 34, '#6a5320'], ['† 1918 · здесь с 1998', 70, 22, '#6a5320']])],
    pridel: [420, 130, tafelfeld('#e9e2d2', '#b89a4a', [['ЕКАТЕРИНИНСКИЙ', 48, 38, '#6a5320'], ['ПРИДЕЛ', 96, 34, '#6a5320']])],
    regeln: [220, 300, (c, w, h) => { voll(c, w, h, '#f1ead6'); schrift(c, 'ПРАВИЛА', w / 2, 34, 30, '#8f2f2a'); schrift(c, 'для арестантов', w / 2, 68, 22); for (let i = 0; i < 11; i++) { c.fillStyle = '#8a8172'; c.fillRect(22, 100 + i * 17, w - 44 - (i % 3) * 22, 4); } }],
    adler: [300, 260, adler],
    uhr: [220, 220, zifferblatt],
    newa: [1010, 320, newa],
};
