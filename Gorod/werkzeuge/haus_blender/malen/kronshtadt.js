// Maltafel Kronstadt: Schilder, Pegellatte, Plan des Damms, Forderungen von 1921, Messstreifen des Pegelschreibers, Blick aufs Meer (selbst gemalt).
const GROESSE = 2048;

const tafelfeld = (grund, rand, zeilen) => (c, w, h) => {
    voll(c, w, h, grund); c.strokeStyle = rand; c.lineWidth = 8; c.strokeRect(8, 8, w - 16, h - 16);
    zeilen.forEach(([t, y, px, f]) => schrift(c, t, w / 2, y, px, f || '#2a2118', { max: w - 40 }));
};

function meer(c, w, h) {
    verlauf(c, w, h, '#d9e1ea', '#d6e0ea', '#e9eef2');
    wolke(c, w * 0.12, h * 0.2, 80); wolke(c, w * 0.55, h * 0.12, 110); wolke(c, w * 0.86, h * 0.22, 70);
    const horizont = h * 0.58;
    c.fillStyle = '#5a85a0'; c.fillRect(0, horizont, w, h);
    const r = zufall(11);
    for (let i = 0; i < 260; i++) { const x = r() * w, y = horizont + 8 + r() * h * 0.4; strich(c, i % 3 ? '#8fb2c6' : '#41688a', 2, [[x, y], [x + 12 + r() * 30, y]]); }
    // der Damm mit Autobahn am Horizont
    c.fillStyle = '#8d8780'; c.fillRect(0, horizont - 7, w * 0.64, 12);
    for (let i = 0; i < 7; i++) { c.fillStyle = '#d9d4c8'; c.fillRect(w * 0.08 + i * w * 0.028, horizont - 24, 8, 30); c.fillStyle = '#b8412f'; c.fillRect(w * 0.08 + i * w * 0.028 - 3, horizont - 28, 14, 6); }
    for (let i = 0; i < 9; i++) { c.fillStyle = ['#b8412f', '#2f5f8a', '#f4f0e4', '#3a3328'][i % 4]; c.fillRect(w * 0.3 + i * w * 0.035, horizont - 13, 14, 6); }
    // Leuchtturm und rundes Fort
    form(c, '#f4f0e4', [[w * 0.72 - 9, horizont], [w * 0.72 - 5, horizont - 66], [w * 0.72 + 5, horizont - 66], [w * 0.72 + 9, horizont]]);
    c.fillStyle = '#3a3328'; c.fillRect(w * 0.72 - 8, horizont - 76, 16, 10); kreis(c, w * 0.72, horizont - 71, 3.5, '#f4d68a');
    c.fillStyle = '#9a6a50'; c.fillRect(w * 0.83, horizont - 30, w * 0.1, 34); c.beginPath(); c.ellipse(w * 0.88, horizont - 30, w * 0.05, 9, 0, 0, 7); c.fillStyle = '#b48268'; c.fill();
    for (let i = 0; i < 8; i++) { c.fillStyle = '#3a2f2a'; c.fillRect(w * 0.838 + i * w * 0.0115, horizont - 17, 5, 8); }
}

function latte(c, w, h) {
    voll(c, w, h, '#f4f0e4');
    const null_ = h * 0.62;
    for (let i = -14; i <= 24; i++) {
        const y = null_ - i * h * 0.024, lang = i % 5 ? 30 : 56;
        c.fillStyle = i % 2 ? '#2a2118' : '#b8412f'; c.fillRect(10, y - 3, lang, 6);
        if (!(i % 10)) schrift(c, i ? String(i / 10) : '0', w - 36, y, 30);
    }
    c.fillStyle = '#c98a3f'; c.fillRect(0, null_ - 8, w, 16); schrift(c, '0 м', w / 2 + 16, null_ - 28, 30, '#8f2f2a');
}

function damm(c, w, h) {
    voll(c, w, h, '#f4efe0'); schrift(c, 'КОМПЛЕКС ЗАЩИТНЫХ СООРУЖЕНИЙ', w / 2, 30, 26, '#2f5f73', { max: w - 24 });
    c.fillStyle = '#b9d6e2'; c.fillRect(16, 54, w - 32, h - 70);
    form(c, '#a9c98a', [[16, 54], [w - 16, 54], [w - 16, 76], [w * 0.6, 96], [w * 0.2, 80], [16, 100]]);
    form(c, '#a9c98a', [[16, h - 16], [w - 16, h - 16], [w - 16, h - 60], [w * 0.62, h - 40], [w * 0.2, h - 66], [16, h - 46]]);
    form(c, '#d8c48a', [[w * 0.34, h * 0.56], [w * 0.5, h * 0.53], [w * 0.55, h * 0.6], [w * 0.4, h * 0.62]]);
    strich(c, '#b8412f', 7, [[w * 0.36, 84], [w * 0.38, h * 0.55], [w * 0.5, h * 0.59], [w * 0.45, h - 50]]);
    schrift(c, 'Котлин', w * 0.6, h * 0.55, 22); schrift(c, 'Финский залив', w * 0.17, h * 0.55, 20, '#2f5f73'); schrift(c, 'Санкт-Петербург', w * 0.8, h * 0.45, 20);
    schrift(c, '25,4 км · с 2011 года', w * 0.72, h - 28, 20);
}

function streifen(c, w, h) {
    voll(c, w, h, '#fbf8ee');
    for (let x = 0; x < w; x += 22) { c.fillStyle = '#cbd8d0'; c.fillRect(x, 0, 1.5, h); }
    for (let y = 0; y < h; y += 22) { c.fillStyle = '#cbd8d0'; c.fillRect(0, y, w, 1.5); }
    const p = []; for (let x = 0; x <= w; x += 4) p.push([x, h / 2 - Math.sin(x / 34) * h * 0.26 - Math.sin(x / 9) * 3]);
    strich(c, '#2f4a8a', 4, p);
}

const FELDER = {
    sobor: [460, 150, tafelfeld('#efe9da', '#8a6a2a', [['МОРСКОЙ СОБОР', 56, 46, '#6a4a10'], ['освящён в 1913 году', 108, 30]])],
    bruecke: [360, 130, tafelfeld('#2b5fa8', '#f0ebdd', [['СИНИЙ МОСТ', 48, 42, '#fff'], ['Обводный канал', 96, 28, '#fff']])],
    futschtok: [460, 180, tafelfeld('#efe9da', '#8f2f2a', [['КРОНШТАДТСКИЙ', 46, 36, '#8f2f2a'], ['ФУТШТОК', 98, 48, '#8f2f2a'], ['отсюда считают высоты', 148, 28]])],
    latte: [150, 440, latte],
    damm: [620, 340, damm],
    resolution: [360, 420, tafelfeld('#e9dfc4', '#4a4238', [['РЕЗОЛЮЦИЯ', 50, 40, '#8f2f2a'], ['28 февраля 1921', 98, 30], ['новые выборы Советов', 164, 27], ['свобода слова и печати', 210, 27], ['освободить', 256, 27], ['политзаключённых', 292, 27], ['равные пайки', 338, 27], ['свободный труд крестьян', 384, 27]])],
    erinnerung: [360, 130, tafelfeld('#5a544c', '#c9b48c', [['1921', 46, 44, '#f4e4bd'], ['Памяти кронштадтцев', 98, 28, '#f4e4bd']])],
    streifen: [300, 160, streifen],
    meer: [1540, 360, meer],
};
