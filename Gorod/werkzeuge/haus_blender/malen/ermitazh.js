// Eremitage: eigene, angedeutete Fassungen und erfundene Bilder, Teppich, Schilder. Keine fremden Bilddateien.
const GROESSE = 2048;
const A = { font: 'Arial' };

function leinwand(c, w, h, saat, n = 2600) {             // Pinselkorn über das fertige Bild
    const r = zufall(saat);
    for (let i = 0; i < n; i++) { const x = r() * w, y = r() * h; strich(c, r() < 0.5 ? 'rgba(255,240,200,.07)' : 'rgba(20,10,0,.09)', 2 + r() * 2, [[x, y], [x + 4 + r() * 7, y + r() * 4 - 2]]); }
}
function oval(c, x, y, a, b, f, d = 0) { c.fillStyle = f; c.beginPath(); c.ellipse(x, y, a, b, d, 0, 7); c.fill(); }
function schein(c, x, y, r, f) { const g = c.createRadialGradient(x, y, 2, x, y, r); g.addColorStop(0, f); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(x - r, y - r, 2 * r, 2 * r); }

// nach Rembrandts „Rückkehr des verlorenen Sohnes“, stark vereinfacht: kniender Sohn, Vater mit rotem Mantel, rechts der stehende Bruder
function sohn(c, w, h) {
    voll(c, w, h, '#1c140e'); schein(c, w * 0.34, h * 0.4, w * 0.62, 'rgba(150,100,50,.55)');
    // Bruder rechts
    form(c, '#5a2a1c', [[w * 0.7, h * 0.36], [w * 0.84, h * 0.33], [w * 0.9, h * 0.94], [w * 0.68, h * 0.94]]);
    oval(c, w * 0.765, h * 0.29, w * 0.05, h * 0.052, '#c99a70'); oval(c, w * 0.768, h * 0.253, w * 0.06, h * 0.03, '#7a3a22'); oval(c, w * 0.765, h * 0.345, w * 0.045, h * 0.035, '#6a5038');
    strich(c, '#8a6a40', 5, [[w * 0.73, h * 0.5], [w * 0.72, h * 0.92]]); oval(c, w * 0.745, h * 0.52, w * 0.035, h * 0.022, '#c99a70');
    // Vater: roter Mantel
    form(c, '#8c2b1e', [[w * 0.25, h * 0.33], [w * 0.36, h * 0.25], [w * 0.53, h * 0.28], [w * 0.6, h * 0.48], [w * 0.57, h * 0.84], [w * 0.2, h * 0.84], [w * 0.19, h * 0.55]]);
    form(c, '#a83a26', [[w * 0.25, h * 0.35], [w * 0.34, h * 0.3], [w * 0.3, h * 0.6], [w * 0.22, h * 0.68]]);
    form(c, '#9a6a3a', [[w * 0.33, h * 0.33], [w * 0.5, h * 0.33], [w * 0.46, h * 0.52], [w * 0.36, h * 0.52]]);
    oval(c, w * 0.415, h * 0.235, w * 0.063, h * 0.065, '#d9ab80', 0.25); oval(c, w * 0.405, h * 0.19, w * 0.072, h * 0.035, '#8a5a34', 0.2);
    form(c, '#d8d0c0', [[w * 0.38, h * 0.27], [w * 0.47, h * 0.27], [w * 0.44, h * 0.38]]);
    [[0.415, 0.232], [0.452, 0.24]].forEach(([x, y]) => strich(c, '#5a3420', 2.5, [[w * x - 6, h * y], [w * x + 6, h * y + 2]]));
    // Sohn: kniet, Rücken zu uns, zerlumptes Gewand, geschorener Kopf, eine Fußsohle nackt
    form(c, '#b58c4e', [[w * 0.3, h * 0.55], [w * 0.47, h * 0.53], [w * 0.54, h * 0.72], [w * 0.5, h * 0.86], [w * 0.28, h * 0.86], [w * 0.26, h * 0.7]]);
    const r = zufall(7); for (let i = 0; i < 70; i++) { const x = w * (0.29 + r() * 0.22), y = h * (0.57 + r() * 0.27); strich(c, r() < 0.5 ? '#8a6434' : '#cfa868', 2.5, [[x, y], [x + r() * 10 - 5, y + r() * 12]]); }
    oval(c, w * 0.385, h * 0.495, w * 0.058, h * 0.062, '#b88a62'); oval(c, w * 0.38, h * 0.478, w * 0.05, h * 0.04, '#8c6a4c');
    form(c, '#5a3c26', [[w * 0.28, h * 0.83], [w * 0.55, h * 0.83], [w * 0.57, h * 0.9], [w * 0.28, h * 0.9]]);
    oval(c, w * 0.285, h * 0.9, w * 0.05, h * 0.022, '#c99a70', -0.35); oval(c, w * 0.47, h * 0.91, w * 0.045, h * 0.024, '#5a4028', 0.1);
    // die beiden Hände des Vaters auf dem Rücken
    [[0.335, 0.59, 0.5], [0.45, 0.575, -0.45]].forEach(([x, y, d]) => { oval(c, w * x, h * y, w * 0.036, h * 0.036, '#dcae84', d); for (let i = -1; i <= 1; i++) strich(c, '#dcae84', 6, [[w * x + i * 8, h * y], [w * x + i * 9 + d * 10, h * (y + 0.05)]]); });
    voll(c, w, 0, '#000'); c.fillStyle = 'rgba(40,24,12,.85)'; c.fillRect(0, h * 0.93, w, h * 0.07);
    leinwand(c, w, h, 3);
}
// erfundene Landschaft für die Bildbeschreibung: vorn Hirte mit Hund und Schafen, Mitte Fluss und Brücke, hinten Berge und Schloss
function landschaft(c, w, h) {
    verlauf(c, w, h * 0.55, '#8fbbe0', '#f0e2c4'); wolke(c, w * 0.22, h * 0.14, h * 0.3); wolke(c, w * 0.66, h * 0.1, h * 0.22);
    form(c, '#8a9ab8', [[0, h * 0.52], [w * 0.18, h * 0.22], [w * 0.34, h * 0.46], [w * 0.52, h * 0.18], [w * 0.76, h * 0.5], [w, h * 0.3], [w, h * 0.55], [0, h * 0.55]]);
    voll(c, 0, 0, '#000'); c.fillStyle = '#7f9a5a'; c.fillRect(0, h * 0.5, w, h * 0.5);
    c.fillStyle = '#e0d2b4'; c.fillRect(w * 0.7, h * 0.33, w * 0.13, h * 0.17); [0.69, 0.81].forEach(x => { c.fillStyle = '#e0d2b4'; c.fillRect(w * x, h * 0.26, w * 0.035, h * 0.24); form(c, '#a84a34', [[w * x - 4, h * 0.26], [w * (x + 0.035) + 4, h * 0.26], [w * (x + 0.0175), h * 0.17]]); });
    form(c, '#6aa0c8', [[w * 0.42, h * 0.52], [w * 0.5, h * 0.52], [w * 0.72, h * 0.72], [w, h * 0.76], [w, h * 0.86], [w * 0.62, h * 0.8], [w * 0.4, h * 0.6]]);
    // Bogenbrücke mit Geländer: muss man erkennen, sie kommt in der Bildbeschreibung vor
    const bruecke = (y0) => Array.from({ length: 13 }, (_, i) => { const u = i / 12; return [w * (0.45 + 0.25 * u), h * (y0 - 0.075 * Math.sin(Math.PI * u) + 0.03 * u)]; });
    strich(c, '#5e3a20', 20, bruecke(0.665)); strich(c, '#b98a54', 12, bruecke(0.655));
    bruecke(0.655).forEach(([x, y], i) => { if (i % 2 === 0) strich(c, '#5e3a20', 5, [[x, y], [x, y - h * 0.075]]); }); strich(c, '#7a4c28', 6, bruecke(0.58));
    baum(c, w * 0.1, h * 0.93, h * 0.82, '#3f6b38'); baum(c, w * 0.93, h * 0.68, h * 0.34, '#4f7a40');
    // Hirte
    form(c, '#a8382c', [[w * 0.3, h * 0.6], [w * 0.36, h * 0.6], [w * 0.38, h * 0.82], [w * 0.28, h * 0.82]]); oval(c, w * 0.33, h * 0.555, w * 0.022, h * 0.045, '#e2b48c'); oval(c, w * 0.33, h * 0.52, w * 0.045, h * 0.016, '#6a4a2a');
    [0.31, 0.35].forEach(x => strich(c, '#3a2a20', 8, [[w * x, h * 0.82], [w * x, h * 0.92]])); strich(c, '#6a4a2a', 5, [[w * 0.385, h * 0.55], [w * 0.4, h * 0.92]]);
    // Hund
    oval(c, w * 0.46, h * 0.87, w * 0.045, h * 0.035, '#8a5a30'); oval(c, w * 0.505, h * 0.83, w * 0.022, h * 0.032, '#8a5a30'); [0.43, 0.445, 0.475, 0.49].forEach(x => strich(c, '#6a4220', 5, [[w * x, h * 0.88], [w * x, h * 0.93]])); kreis(c, w * 0.51, h * 0.825, 2.5, '#111');
    // Schafe
    [[0.62, 0.9], [0.72, 0.86], [0.8, 0.93]].forEach(([x, y]) => { [[-0.022, 0], [0.022, 0], [0, -0.025]].forEach(([dx, dy]) => oval(c, w * (x + dx), h * (y + dy), w * 0.028, h * 0.035, '#f0ead8')); oval(c, w * (x + 0.055), h * (y - 0.02), w * 0.016, h * 0.026, '#4a3a2c'); [-0.02, 0.025].forEach(d => strich(c, '#4a3a2c', 4, [[w * (x + d), h * (y + 0.025)], [w * (x + d), h * (y + 0.065)]])); });
    leinwand(c, w, h, 5);
}
function sturm(c, w, h) {
    verlauf(c, w, h * 0.6, '#2a3448', '#b98a5a'); schein(c, w * 0.66, h * 0.4, w * 0.36, 'rgba(255,220,150,.8)');
    c.fillStyle = '#1f5560'; c.fillRect(0, h * 0.55, w, h * 0.45);
    for (let j = 0; j < 6; j++) for (let i = -1; i < 6; i++) { const x = (i + (j % 2) * 0.5) * w / 5, y = h * (0.56 + j * 0.08), a = h * (0.03 + j * 0.012); form(c, j % 2 ? '#2a6a72' : '#184850', [[x, y + a], [x + w * 0.09, y - a], [x + w * 0.12, y - a * 0.4], [x + w * 0.2, y + a]]); strich(c, 'rgba(230,240,235,.8)', 2.5, [[x + w * 0.06, y - a * 0.4], [x + w * 0.09, y - a], [x + w * 0.12, y - a * 0.4]]); }
    form(c, '#4a2c1c', [[w * 0.24, h * 0.58], [w * 0.52, h * 0.54], [w * 0.47, h * 0.68], [w * 0.29, h * 0.69]]);
    [[0.33, 0.14], [0.43, 0.2]].forEach(([x, y]) => { strich(c, '#2a1a10', 5, [[w * x, h * y], [w * x, h * 0.57]]); form(c, '#e6dcc4', [[w * x + 3, h * (y + 0.04)], [w * x + w * 0.09, h * (y + 0.2)], [w * x + 3, h * (y + 0.3)]]); });
    leinwand(c, w, h, 8);
}
function obst(c, w, h) {
    voll(c, w, h, '#231a14'); schein(c, w * 0.4, h * 0.45, w * 0.55, 'rgba(120,90,60,.6)'); c.fillStyle = '#6a4228'; c.fillRect(0, h * 0.7, w, h * 0.3); c.fillStyle = '#d8d0bc'; c.fillRect(w * 0.55, h * 0.7, w * 0.3, h * 0.2);
    form(c, '#9aa4a0', [[w * 0.2, h * 0.62], [w * 0.55, h * 0.62], [w * 0.46, h * 0.74], [w * 0.29, h * 0.74]]);
    [[0.28, 0.56, '#c03a2a'], [0.38, 0.53, '#d8a02a'], [0.48, 0.57, '#8aa030'], [0.38, 0.6, '#c85a20']].forEach(([x, y, f]) => { kreis(c, w * x, h * y, w * 0.062, f); kreis(c, w * x - 7, h * y - 8, w * 0.016, 'rgba(255,255,255,.45)'); });
    for (let i = 0; i < 16; i++) { const z = [[0, 0], [1, 0], [2, 0], [3, 0], [0.5, 1], [1.5, 1], [2.5, 1], [1, 2], [2, 2], [1.5, 3]][i % 10]; kreis(c, w * 0.62 + z[0] * 20, h * 0.66 + z[1] * 17, 11, '#5a2a5a'); kreis(c, w * 0.62 + z[0] * 20 - 3, h * 0.66 + z[1] * 17 - 3, 3, 'rgba(255,255,255,.35)'); }
    form(c, '#e8c23a', [[w * 0.72, h * 0.8], [w * 0.82, h * 0.76], [w * 0.88, h * 0.82], [w * 0.8, h * 0.86]]);
    leinwand(c, w, h, 11, 1500);
}
function dame(c, w, h) {
    voll(c, w, h, '#2e3a30'); schein(c, w * 0.5, h * 0.35, w * 0.7, 'rgba(150,130,90,.5)');
    form(c, '#2f4f7a', [[w * 0.18, h], [w * 0.28, h * 0.62], [w * 0.5, h * 0.55], [w * 0.72, h * 0.62], [w * 0.84, h]]);
    form(c, '#f2ead8', [[w * 0.36, h * 0.6], [w * 0.5, h * 0.76], [w * 0.64, h * 0.6], [w * 0.5, h * 0.55]]);
    c.fillStyle = '#e8bd98'; c.fillRect(w * 0.45, h * 0.45, w * 0.1, h * 0.14);
    oval(c, w * 0.5, h * 0.3, w * 0.22, h * 0.17, '#c9bfb0'); oval(c, w * 0.34, h * 0.45, w * 0.06, h * 0.09, '#c9bfb0'); oval(c, w * 0.66, h * 0.45, w * 0.06, h * 0.09, '#c9bfb0');
    oval(c, w * 0.5, h * 0.37, w * 0.135, h * 0.13, '#eec6a2');
    [-1, 1].forEach(s => { oval(c, w * 0.5 + s * w * 0.055, h * 0.355, 6, 4, '#3a2a20'); strich(c, '#7a5a40', 2.5, [[w * 0.5 + s * w * 0.085, h * 0.332], [w * 0.5 + s * w * 0.03, h * 0.33]]); oval(c, w * 0.5 + s * w * 0.075, h * 0.4, 9, 6, 'rgba(200,80,80,.35)'); });
    strich(c, '#c08a70', 3, [[w * 0.5, h * 0.37], [w * 0.495, h * 0.405]]); strich(c, '#a83a3a', 4, [[w * 0.465, h * 0.44], [w * 0.5, h * 0.452], [w * 0.535, h * 0.44]]);
    for (let i = 0; i < 9; i++) kreis(c, w * (0.4 + i * 0.025), h * (0.55 + Math.sin(i / 8 * Math.PI) * 0.035), 5, '#fdfaf0');
    oval(c, w * 0.6, h * 0.19, 16, 16, '#b23a4a');
    leinwand(c, w, h, 13, 1200);
}
function herr(c, w, h) { portraet(c, w, h, { grund: '#3a2a22', haut: '#e4b48e', haar: '#b8b0a4', kleid: '#5a2028', haare: 'kurz', bart: true }); c.fillStyle = '#e8d9b4'; form(c, '#f0e8d6', [[w * 0.42, h * 0.66], [w * 0.5, h * 0.8], [w * 0.58, h * 0.66]]); leinwand(c, w, h, 17, 900); }
function schild(t, z, f = '#fbf6e6', s = '#2a2118') { return (c, w, h) => { voll(c, w, h, f); c.strokeStyle = '#a8864a'; c.lineWidth = 4; c.strokeRect(3, 3, w - 6, h - 6); if (z) { schrift(c, t, w / 2, h * 0.34, h * 0.3, s, { font: 'Arial', max: w - 14 }); schrift(c, z, w / 2, h * 0.72, h * 0.23, s, { font: 'Arial', max: w - 14 }); } else schrift(c, t, w / 2, h / 2, h * 0.44, s, { font: 'Arial', max: w - 18 }); }; }

const FELDER = {
    sohn: [430, 560, sohn],
    landschaft: [640, 420, landschaft],
    sturm: [460, 320, sturm],
    obst: [360, 290, obst],
    dame: [300, 380, dame],
    herr: [260, 320, herr],
    s_sohn: [440, 110, schild('По мотивам картины Рембрандта', '«Возвращение блудного сына»')],
    s_land: [340, 90, schild('«Пастух у реки»', 'нарисовано для игры')],
    s_sturm: [300, 90, schild('«Буря на море»', 'нарисовано для игры')],
    ne_trogat: [300, 110, schild('НЕ ТРОГАТЬ!', '', '#fff', '#a8231c')],
    kassa: [360, 90, schild('КАССА', '', '#1f3a5a', '#f6e7c0')],
    garderob: [360, 90, schild('ГАРДЕРОБ', '', '#1f3a5a', '#f6e7c0')],
    s_chasy: [320, 90, schild('Часы «Павлин»', 'мастер Джеймс Кокс')],
    plan: [300, 220, (c, w, h) => { voll(c, w, h, '#f6efdc'); schrift(c, 'ПЛАН МУЗЕЯ', w / 2, 26, 24, '#1f3a5a', A); c.strokeStyle = '#1f3a5a'; c.lineWidth = 3; c.strokeRect(24, 50, w - 48, h - 74); [[24, 50, 90, 70], [114, 50, 90, 70], [24, 120, 120, 76], [204, 50, 72, 146]].forEach(([x, y, a, b]) => c.strokeRect(x, y, a, b)); kreis(c, 170, 170, 8, '#c0392b'); schrift(c, 'Вы здесь', 170, 190, 15, '#c0392b', A); }],
    bilet: [180, 90, (c, w, h) => { voll(c, w, h, '#e8d9b4'); schrift(c, 'БИЛЕТ', w / 2, 30, 26, '#5a2a20', A); schrift(c, 'Эрмитаж', w / 2, 64, 22, '#2a2118', A); }],
    nomerok: [90, 90, (c, w, h) => { voll(c, w, h, '#d9ae5c'); kreis(c, w / 2, h / 2, 36, '#f0d590'); schrift(c, '27', w / 2, h / 2 + 2, 42, '#4a3210', A); }],
    teppich: [160, 512, (c, w, h) => { voll(c, w, h, '#9a1f24'); c.fillStyle = '#c99a3f'; c.fillRect(8, 0, 6, h); c.fillRect(w - 14, 0, 6, h); c.fillStyle = 'rgba(0,0,0,.12)'; for (let y = 0; y < h; y += 16) c.fillRect(14, y, w - 28, 3); }],
    lauf: [420, 260, (c, w, h) => musterteppich(c, w, h, { grund: '#6a2028', rand: '#22365a', hell: '#e3cc98', zier: '#c2903a', felder: 3 })],
    boden: [256, 256, (c, w, h) => { voll(c, w, h, '#e9e2d4'); form(c, '#b9ac98', [[w / 2, 20], [w - 20, h / 2], [w / 2, h - 20], [20, h / 2]]); form(c, '#8a3a32', [[w / 2, 80], [w - 80, h / 2], [w / 2, h - 80], [80, h / 2]]); c.strokeStyle = '#c9bfae'; c.lineWidth = 4; c.strokeRect(2, 2, w - 4, h - 4); }],
};
