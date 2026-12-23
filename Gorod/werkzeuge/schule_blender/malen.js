// Gemalte Bilder der Schule (Canvas 2D), je Feld eine Funktion (c, w, h); bilder.js packt sie auf die Tafel (atlas.json).
// Alles eigene Malerei, nur Systemschriften (Georgia, Segoe Print, Arial).
const FELDER = {};
const SERIFE = 'Georgia, "Times New Roman", serif', KREIDE = '"Segoe Print", "Comic Sans MS", cursive', GROT = '"Segoe UI", Arial, sans-serif';

// fester Zufall: die Bilder sehen bei jedem Lauf gleich aus
let saat = 7;
const zufall = () => (saat = (saat * 16807) % 2147483647) / 2147483647;

// ------------------------------------------------------------------ Helfer
function text(c, t, x, y, px, max, farbe, gewicht = 700, familie = SERIFE, aus = 'center') {
    do { c.font = `${gewicht} ${px}px ${familie}`; px -= 1; } while (c.measureText(t).width > max && px > 6);
    c.textAlign = aus; c.textBaseline = 'alphabetic'; c.fillStyle = farbe; c.fillText(t, x, y);
}
const grund = (c, w, h, f) => { c.fillStyle = f; c.fillRect(0, 0, w, h); };
const oval = (c, x, y, rx, ry, f, dreh = 0) => { c.fillStyle = f; c.beginPath(); c.ellipse(x, y, Math.abs(rx), Math.abs(ry), dreh, 0, 7); c.fill(); };
const rund = (c, x, y, w, h, r, f) => { c.fillStyle = f; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); };
function form(c, pkt, f, rand, dick = 2) {
    c.beginPath(); pkt.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.closePath();
    if (f) { c.fillStyle = f; c.fill(); }
    if (rand) { c.strokeStyle = rand; c.lineWidth = dick; c.lineJoin = 'round'; c.stroke(); }
}
function linie(c, pkt, f, dick) {
    c.strokeStyle = f; c.lineWidth = dick; c.lineCap = 'round'; c.lineJoin = 'round';
    c.beginPath(); pkt.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.stroke();
}
// weiche Kurve durch die Punkte
function weich(c, pkt, f, dick) {
    c.strokeStyle = f; c.lineWidth = dick; c.lineCap = 'round'; c.beginPath(); c.moveTo(...pkt[0]);
    for (let i = 1; i < pkt.length - 1; i++) c.quadraticCurveTo(...pkt[i], (pkt[i][0] + pkt[i + 1][0]) / 2, (pkt[i][1] + pkt[i + 1][1]) / 2);
    c.lineTo(...pkt[pkt.length - 1]); c.stroke();
}
function flecken(c, x, y, w, h, n, farben, gr = 2) {
    for (let i = 0; i < n; i++) { c.fillStyle = farben[i % farben.length]; c.fillRect(x + zufall() * w, y + zufall() * h, 1 + zufall() * gr, 1 + zufall() * gr); }
}
function stern(c, x, y, r, f) {
    const p = []; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * 0.45 : r; p.push([x + q * Math.cos(a), y + q * Math.sin(a)]); }
    form(c, p, f, '#fff', 1.5);
}
function herbstblatt(c, x, y, r, a, f) {
    c.save(); c.translate(x, y); c.rotate(a);
    form(c, [[0, -r], [r * .22, -r * .45], [r * .7, -r * .62], [r * .55, -r * .12], [r * .98, r * .05], [r * .5, r * .28], [r * .58, r * .7], [r * .1, r * .48], [0, r * .66], [-r * .1, r * .48], [-r * .58, r * .7], [-r * .5, r * .28], [-r * .98, r * .05], [-r * .55, -r * .12], [-r * .7, -r * .62], [-r * .22, -r * .45]], f, '#8a4a1c', 1);
    linie(c, [[0, r], [0, -r * .7]], '#8a4a1c', 1.4); linie(c, [[0, r * .2], [r * .55, -r * .2]], '#8a4a1c', 1); linie(c, [[0, r * .2], [-r * .55, -r * .2]], '#8a4a1c', 1);
    c.restore();
}

// ------------------------------------------------------------------ Landkarte Russlands (Kegelentwurf, Mittelmeridian 100° O)
const RUSSLAND = [
    [28, 59.5], [30.2, 60], [28, 60.6], [30, 62], [31.5, 63], [30, 64], [29.5, 66], [30, 67.7], [28.5, 68.5], [28.4, 69], [31, 69.8], [33, 69.4], [36, 69.1], [40, 67.8], [41, 66.8],
    [40, 66.2], [36, 66.3], [33, 67], [32.5, 66], [35, 64.6], [37, 63.9], [38, 64.8], [40.5, 64.6], [39.5, 65.6], [42, 66.4], [44, 66.2], [44.5, 67.3], [43.5, 68.4], [46.5, 68], [46, 66.8],
    [48, 67.6], [54, 68.3], [58, 68.9], [60.5, 69.8], [66, 69], [68.5, 68.3], [69, 69.2], [67, 69.6], [66.8, 71], [69, 72.8], [72.5, 72.8], [72, 71.3], [73, 69.5], [72.5, 68], [73.5, 67.5],
    [73.8, 69], [75, 70.5], [74.5, 72], [75.5, 71.4], [79, 72], [80.5, 73.5], [87, 73.8], [86, 74.5], [92, 75.5], [100, 76.5], [104, 77.7], [111, 76.7], [113.5, 75.5], [108, 74], [112, 73.7],
    [118, 73.2], [123, 73.3], [129, 73], [129, 71.2], [133, 71.5], [140, 72.5], [141, 72.8], [150, 71.5], [159, 70.9], [162, 69.6], [170, 70], [176, 69.8], [181, 68.8], [185, 67.6], [190, 66],
    [187, 64.6], [181, 65], [178, 64.5], [180, 62.3], [173, 61], [170, 60], [166, 60.2], [163, 58.5], [163.2, 56.2], [161.8, 54.9], [160, 53.2], [158.5, 52.8], [156.7, 51], [155.6, 55], [156.8, 57],
    [160, 58.5], [163, 60], [164, 61.5], [160, 61], [157, 61.7], [155, 59.2], [151, 59], [143, 59.4], [140, 57.8], [135, 54.7], [137, 54], [141, 53.3], [140.5, 50.5], [139, 48], [136, 44.5],
    [133, 42.7], [130.7, 42.3], [131, 44.9], [134.8, 48.4], [131, 47.7], [127.5, 49.6], [126, 52.8], [121, 53.3], [117.8, 49.5], [114, 50.2], [108, 49.4], [103, 50.2], [98, 50.2], [97, 49.9],
    [92, 50.7], [87.3, 49.1], [83, 51], [80, 51], [77, 54], [71, 54.2], [68, 55], [62, 54], [60, 52], [61, 50.8], [54, 51], [51, 51.7], [47.5, 50.4], [47, 49], [48.8, 46.3], [47.5, 45.5],
    [47.5, 43], [48.5, 41.8], [46, 42], [43.5, 42.8], [40, 43.5], [37, 45], [38.5, 46], [39.2, 47.2], [38.2, 47.5], [40, 49.5], [38, 50], [35.5, 50.4], [34, 52.2], [31.8, 52.1], [31, 53.2],
    [31, 55], [29, 56], [27.7, 57.5]];
const INSELN = [
    [[53, 70.7], [57.5, 70.7], [56, 73], [61, 75.3], [68.5, 76.7], [66, 77], [58, 75.8], [53.5, 73.3], [51.5, 71.8]],          // Nowaja Semlja
    [[142.2, 54.3], [143.2, 52], [143, 49.3], [144.5, 48.8], [143.3, 46.8], [142, 46], [142, 49], [141.8, 52]],                  // Sachalin
    [[92, 80], [97, 81.2], [103, 79.5], [99, 78.2]], [[138, 75], [143, 76], [145, 74.8], [139, 74]],
    [[19.8, 54.4], [22.8, 54.3], [22.6, 55.1], [21.2, 55.2], [20, 54.9]]];                                                       // Kaliningrad
const NACHBARN = [                                                                                                              // übriges Festland, nur angedeutet
    [[5, 62], [14, 68], [25, 71], [31, 70], [28.4, 69], [30, 64], [28, 60.6], [23, 60], [22, 63], [25, 66], [21, 64], [18, 60], [12, 56], [10, 59], [5, 59]],
    [[8, 54], [20, 54.5], [24, 58], [28, 59.5], [27.7, 57.5], [31, 55], [31.8, 52.1], [38, 50], [39.2, 47.2], [37, 46], [33, 46], [30, 46.5], [28, 44], [28, 41], [23, 38], [12, 44], [2, 44], [2, 51]],
    [[36, 45], [33.5, 44.4], [32.5, 45.3], [34, 46.2], [36.5, 45.5]],
    [[27, 41], [41, 41.5], [40, 43.5], [46, 42], [48.5, 41.8], [50, 40], [49, 37.5], [54, 37], [53, 40], [50, 44], [53, 46.8], [48.8, 46.3], [47, 49], [54, 51], [60, 52], [68, 55], [77, 54],
     [83, 51], [87.3, 49.1], [98, 50.2], [108, 49.4], [117.8, 49.5], [126, 52.8], [134.8, 48.4], [130.7, 42.3], [129, 41], [129.3, 35.2], [126, 35], [125, 39.5], [121, 40], [118, 39],
     [122, 37], [120, 34], [122, 30], [110, 20], [90, 22], [70, 24], [57, 25], [48, 30], [35, 33], [27, 37]],
    [[131, 33], [136, 35], [141, 36], [141.5, 41], [140, 41], [137, 37], [132, 35]], [[140, 42], [141.5, 45.4], [145.5, 43.3], [143, 42]]];

FELDER.karte = (c, w, h) => {
    const r = Math.PI / 180, n = (Math.cos(50 * r) - Math.cos(70 * r)) / (20 * r), G = Math.cos(50 * r) / n + 50 * r;
    const roh = ([lon, lat]) => { const q = G - lat * r, a = n * (lon - 100) * r; return [q * Math.sin(a), q * Math.cos(a)]; };
    const alle = [...RUSSLAND, ...INSELN.flat()].map(roh);
    const x0 = Math.min(...alle.map(p => p[0])), x1 = Math.max(...alle.map(p => p[0])), y0 = Math.min(...alle.map(p => p[1])), y1 = Math.max(...alle.map(p => p[1]));
    const s = Math.min((w - 60) / (x1 - x0), (h - 120) / (y1 - y0));
    const P = p => { const [a, b] = roh(p); return [(w - (x1 - x0) * s) / 2 + (a - x0) * s, (h - (y1 - y0) * s) / 2 + 14 + (b - y0) * s]; };
    const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#a8d5e8'); g.addColorStop(1, '#7fbcd8');
    grund(c, w, h, g);
    // Gradnetz
    c.lineWidth = 1;
    for (let lon = 0; lon <= 200; lon += 20) linie(c, Array.from({ length: 30 }, (_, i) => P([lon, 25 + i * 2.2])), 'rgba(255,255,255,.4)', 1.2);
    for (let lat = 30; lat <= 80; lat += 10) linie(c, Array.from({ length: 81 }, (_, i) => P([i * 2.5, lat])), 'rgba(255,255,255,.4)', 1.2);
    NACHBARN.forEach(l => form(c, l.map(P), '#e6dcc0', '#b9ab86', 2));
    [RUSSLAND, ...INSELN].forEach(l => { c.save(); c.shadowColor = 'rgba(30,70,100,.45)'; c.shadowBlur = 10; c.shadowOffsetY = 4; form(c, l.map(P), '#9cc46c'); c.restore(); });
    // Landschaften
    c.save(); c.beginPath();
    [RUSSLAND, ...INSELN].forEach(l => { l.map(P).forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.closePath(); }); c.clip();
    const band = (lat1, lat2, farbe) => form(c, [...Array.from({ length: 70 }, (_, i) => P([i * 3, lat1 + Math.sin(i * .9) * 1.2])), ...Array.from({ length: 70 }, (_, i) => P([(69 - i) * 3, lat2]))], farbe);
    band(68.5, 85, '#d8e2c4'); band(56, 63, '#87b35c'); band(30, 53, '#c9cd74');
    form(c, [[60, 55], [68, 54], [84, 53], [88, 62], [86, 68], [70, 68], [62, 64]].map(P), 'rgba(190,212,130,.55)');
    for (let i = 0; i < 260; i++) {                                    // Tannen in der Taiga, Berge im Osten
        const lon = 36 + zufall() * 104, lat = 55 + zufall() * 12, [x, y] = P([lon, lat]);
        form(c, [[x, y - 6], [x + 4, y + 3], [x - 4, y + 3]], lon > 90 ? '#4f8448' : '#5d9450');
    }
    for (let i = 0; i < 90; i++) {
        const [x, y] = P([104 + zufall() * 68, 58 + zufall() * 11]);
        linie(c, [[x - 7, y + 4], [x, y - 5], [x + 7, y + 4]], '#a8834e', 2.4);
    }
    c.restore();
    [RUSSLAND, ...INSELN].forEach(l => form(c, l.map(P), null, '#4f7a3c', 2.4));
    // Meere
    const see = l => form(c, l.map(P), '#86c3de', '#4c93bd', 2);
    see([[28.5, 46.5], [33, 46], [36.5, 45.3], [37, 45], [40, 43.5], [41.5, 41.8], [35, 41.5], [28, 41.5], [28, 44]]);
    see([[47.5, 45.5], [48.8, 46.5], [53, 47], [51, 45], [50, 44], [53, 42], [54, 40], [53.8, 37], [49.5, 37.5], [50, 40], [48.5, 42], [47.5, 43]]);
    // Ural
    for (let i = 0; i < 17; i++) {
        const [x, y] = P([59 + Math.sin(i * 1.3) * .9 + (i > 13 ? (i - 13) * 1.6 : 0), 51.5 + i * 1.02]);
        form(c, [[x - 9, y + 5], [x, y - 9], [x + 9, y + 5]], '#b98f58', '#7d5a2c', 1.5);
        form(c, [[x - 3.5, y - 3.5], [x, y - 9], [x + 3.5, y - 3.5]], '#fff');
    }
    // Flüsse
    const fluss = l => weich(c, l.map(P), '#2f86c4', 3.6);
    fluss([[33, 57.2], [36, 56.8], [38.5, 58], [40, 57.6], [44, 56.3], [47, 56.1], [49, 55.7], [49.5, 54], [50, 53.2], [46.5, 52], [45.5, 50], [44.5, 48.7], [46, 47.5], [48, 46.2]]);
    fluss([[87, 52], [84, 53.5], [83, 55], [82, 58], [76, 61], [69, 61], [65.5, 63.5], [66, 66.5], [71, 66.6], [72.5, 68.5], [73, 71]]);
    fluss([[95, 51.5], [91, 53.5], [93, 56], [93, 58.2], [90, 60.5], [87.5, 64], [87, 67], [83.5, 70], [82, 72]]);
    fluss([[108, 54], [106, 55], [108, 57], [112, 59.5], [117, 60.3], [123, 61], [129.5, 62], [129, 64], [124, 66], [123.5, 69], [127, 72.8]]);
    form(c, [[103.8, 51.6], [106, 52], [108, 53.2], [109.8, 55.6], [108.6, 55.2], [106.6, 53], [104.2, 52.2]].map(P), '#2f86c4', '#1d5f8f', 1.5);
    // Namen
    const schild = (t, p, dx, dy, px, farbe, dreh = 0, schraeg = 'italic 700') => {
        const [x, y] = P(p); c.save(); c.translate(x + dx, y + dy); c.rotate(dreh);
        c.font = `${schraeg} ${px}px ${SERIFE}`; c.textAlign = 'center'; c.lineWidth = 4; c.lineJoin = 'round';
        c.strokeStyle = 'rgba(255,253,240,.85)'; c.strokeText(t, 0, 0); c.fillStyle = farbe; c.fillText(t, 0, 0); c.restore();
    };
    schild('Волга', [45.5, 50], 30, 14, 19, '#135d92');
    schild('Обь', [76, 61], 0, -9, 21, '#135d92');
    schild('Енисей', [90, 60.5], 18, 4, 20, '#135d92', 1.35);
    schild('Лена', [117, 60.3], 0, 26, 21, '#135d92');
    schild('Байкал', [108, 53.2], 40, 22, 20, '#135d92');
    schild('Урал', [59, 63], -30, 0, 21, '#6e4a1c');
    schild('СИБИРЬ', [101, 65], 0, 0, 34, '#3d6330', 0, '700');
    schild('Северный Ледовитый океан', [100, 83], 20, 8, 24, '#1f6a96');
    c.save(); c.translate(w - 112, 452); c.rotate(-.35);
    text(c, 'Тихий', 0, 0, 25, 120, '#1f6a96', 700); text(c, 'океан', 0, 30, 25, 120, '#1f6a96', 700); c.restore();
    const stadt = (t, p, dx, dy, haupt) => {
        const [x, y] = P(p);
        if (haupt) stern(c, x, y, 13, '#d3302a'); else { oval(c, x, y, 6.5, 6.5, '#fff'); oval(c, x, y, 4.5, 4.5, '#b3261f'); }
        schild(t, p, dx, dy, haupt ? 27 : 19, '#3a2418', 0, '700');
    };
    stadt('Санкт-Петербург', [30.3, 59.9], 44, -22);
    stadt('Москва', [37.6, 55.75], -58, 14, true);
    stadt('Казань', [49.1, 55.8], 30, 24);
    stadt('Екатеринбург', [60.6, 56.8], 46, -14);
    stadt('Новосибирск', [82.9, 55], 6, 27);
    stadt('Владивосток', [131.9, 43.1], -76, 8);
    // Titel und Rahmen
    rund(c, 30, 28, 290, 82, 14, '#fff6dc'); c.strokeStyle = '#8a5a2c'; c.lineWidth = 4; c.stroke();
    c.lineWidth = 1.5; c.strokeRect(40, 38, 270, 62);
    text(c, 'РОССИЯ', 175, 87, 52, 250, '#a8322a');
    c.strokeStyle = '#fff6dc'; c.lineWidth = 16; c.strokeRect(8, 8, w - 16, h - 16);
    c.strokeStyle = '#8a5a2c'; c.lineWidth = 3; c.strokeRect(17, 17, w - 34, h - 34);
};

// ------------------------------------------------------------------ Buchstaben (3 Zeilen zu 11 – der Bauplan legt sie zu einer Leiste aneinander)
FELDER.alphabet = (c, w, h) => {
    const abc = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ', vok = 'АЕЁИОУЫЭЮЯ', b = w / 11, zh = h / 3;
    grund(c, w, h, '#fff8e4');
    [...abc].forEach((z, i) => {
        const x = (i % 11) * b, y = Math.floor(i / 11) * zh;
        const f = vok.includes(z) ? '#c82a20' : 'ЪЬ'.includes(z) ? '#3f7a3a' : '#2255a8';
        rund(c, x + 3, y + 6, b - 6, zh - 12, 10, i % 2 ? '#fffdf4' : '#fdf0cc');
        c.strokeStyle = f; c.lineWidth = 3; c.stroke();
        text(c, z + z.toLowerCase(), x + b / 2, y + zh * 0.68, 44, b - 12, f, 700);
    });
};

// ------------------------------------------------------------------ Zahlenreihe
FELDER.zahlen = (c, w, h) => {
    const b = w / 10, farben = ['#c82a20', '#e07a18', '#c99a10', '#4a8a2c', '#1f8a80', '#2a6ab0', '#4a4ab0', '#8a3a9a', '#c03a70', '#8a5228'];
    grund(c, w, h, '#fff8e4');
    for (let n = 1; n <= 10; n++) {
        const x = (n - 1) * b, f = farben[n - 1];
        rund(c, x + 3, 6, b - 6, h - 12, 12, '#fffdf6'); c.strokeStyle = f; c.lineWidth = 4; c.stroke();
        text(c, String(n), x + b / 2, 74, 66, b - 14, f);
        linie(c, [[x + 16, 90], [x + b - 16, 90]], f, 2);
        for (let i = 0; i < n; i++) oval(c, x + b / 2 + (i % 2 ? 13 : -13), 111 + Math.floor(i / 2) * 21, 8.5, 8.5, f);
    }
};

// ------------------------------------------------------------------ Seitentafeln (gezeichnet 400 × 672, gestaucht: an der Wand hochkant)
function tafelgrund(c, w, h) {
    c.scale(1, h / 672);
    grund(c, 400, 672, '#2f5a48');
    for (let i = 0; i < 26; i++) {
        const x = zufall() * 400, y = zufall() * 672, g = c.createRadialGradient(x, y, 4, x, y, 90);
        g.addColorStop(0, 'rgba(220,235,225,.07)'); g.addColorStop(1, 'rgba(220,235,225,0)'); grund(c, 400, 672, g);
    }
    flecken(c, 0, 0, 400, 672, 900, ['rgba(255,255,255,.10)', 'rgba(0,0,0,.10)']);
}
const WEISS = '#f4f4e8', KGELB = '#ffe27a', KROT = '#ff9c8a', KBLAU = '#a8dcff', KGRUEN = '#bfeea0';
FELDER.tafel_links = (c, w, h) => {
    tafelgrund(c, w, h);
    text(c, 'Сегодня', 200, 110, 56, 340, WEISS, 400, KREIDE);
    text(c, '1 сентября.', 200, 196, 56, 350, WEISS, 400, KREIDE);
    weich(c, [[60, 236], [150, 224], [250, 244], [340, 228]], KGELB, 5);
    text(c, 'Классная', 200, 340, 54, 340, KGELB, 400, KREIDE);
    text(c, 'работа.', 200, 420, 54, 340, KGELB, 400, KREIDE);
    // Schreibzeilen mit Probebuchstaben
    for (const y of [500, 560, 620]) linie(c, [[40, y], [360, y]], 'rgba(244,244,232,.35)', 2);
    text(c, 'Аа Аа Аа', 200, 552, 46, 320, KBLAU, 400, KREIDE);
    text(c, 'Мм Мм', 200, 612, 46, 320, KGRUEN, 400, KREIDE);
};
FELDER.tafel_rechts = (c, w, h) => {
    tafelgrund(c, w, h);
    text(c, '1 «А» класс', 200, 90, 58, 350, KGELB, 400, KREIDE);
    // Sonne
    c.strokeStyle = KGELB; c.lineWidth = 6; c.beginPath(); c.arc(90, 200, 40, 0, 7); c.stroke();
    for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; linie(c, [[90 + 52 * Math.cos(a), 200 + 52 * Math.sin(a)], [90 + 72 * Math.cos(a), 200 + 72 * Math.sin(a)]], KGELB, 5); }
    linie(c, [[76, 190], [78, 192]], KGELB, 8); linie(c, [[103, 190], [105, 192]], KGELB, 8); weich(c, [[70, 212], [90, 232], [112, 212]], KGELB, 4);
    // Haus
    form(c, [[60, 420], [230, 420], [230, 560], [60, 560]], null, WEISS, 6);
    form(c, [[45, 420], [145, 320], [245, 420]], null, KROT, 6);
    form(c, [[90, 455], [135, 455], [135, 500], [90, 500]], null, KBLAU, 5); linie(c, [[112, 455], [112, 500]], KBLAU, 3); linie(c, [[90, 477], [135, 477]], KBLAU, 3);
    form(c, [[165, 560], [165, 475], [208, 475], [208, 560]], null, WEISS, 5);
    linie(c, [[188, 362], [188, 335], [208, 335], [208, 382]], WEISS, 5); weich(c, [[199, 322], [214, 300], [200, 282], [222, 262]], WEISS, 3);
    // Baum
    linie(c, [[316, 560], [316, 440]], WEISS, 8); linie(c, [[316, 480], [346, 452]], WEISS, 5);
    c.strokeStyle = KGRUEN; c.lineWidth = 6;
    [[316, 372, 48], [280, 418, 40], [352, 418, 40], [316, 440, 34]].forEach(([x, y, q]) => { c.beginPath(); c.arc(x, y, q, 0, 7); c.stroke(); });
    [[300, 380], [340, 410], [285, 425]].forEach(([x, y]) => oval(c, x, y, 7, 7, KROT));
    // Wiese
    for (let x = 24; x < 380; x += 18) linie(c, [[x, 592], [x + 5, 572], [x + 9, 592]], KGRUEN, 3);
    [[40, 618, KROT], [130, 630, KGELB], [255, 622, KBLAU], [350, 632, KROT]].forEach(([x, y, f]) => { for (let i = 0; i < 6; i++) oval(c, x + 9 * Math.cos(i), y + 9 * Math.sin(i), 6, 6, f); oval(c, x, y, 5, 5, WEISS); });
};

// ------------------------------------------------------------------ Globus (Plattkarte, −180 … 180)
const ERDTEILE = [
    ['#e59a4a', [[-168, 66], [-156, 71], [-125, 70], [-95, 72], [-80, 73], [-62, 66], [-78, 62], [-93, 58], [-80, 52], [-70, 62], [-55, 52], [-66, 44], [-75, 35], [-81, 25], [-90, 30], [-97, 26], [-97, 19], [-87, 21], [-83, 9], [-92, 15], [-105, 20], [-117, 32], [-124, 40], [-124, 48], [-135, 57], [-150, 60], [-165, 55], [-160, 59]]],
    ['#eee6da', [[-55, 82], [-22, 82], [-20, 70], [-42, 60], [-52, 66], [-70, 77]]],
    ['#d9606a', [[-77, 8], [-62, 11], [-50, 0], [-35, -5], [-39, -16], [-48, -28], [-58, -36], [-66, -45], [-68, -55], [-75, -50], [-71, -30], [-70, -18], [-81, -5], [-78, 2]]],
    ['#e8cc4a', [[-17, 15], [-10, 30], [-5, 36], [10, 37], [20, 31], [32, 31], [43, 12], [51, 12], [40, -3], [40, -15], [33, -26], [25, -34], [18, -34], [12, -17], [9, 3], [-8, 5]]],
    ['#e8cc4a', [[44, -16], [50, -16], [47, -25], [43, -23]]],
    ['#9ac46a', [[-10, 36], [-9, 43], [-1, 46], [-5, 48], [3, 51], [8, 54], [8, 57], [5, 61], [14, 68], [25, 71], [40, 68], [45, 68], [60, 70], [73, 72], [105, 77], [130, 73], [160, 71], [180, 69], [180, 65], [163, 60], [156, 51], [156, 61], [143, 59], [135, 55], [141, 52], [131, 43], [127, 35], [121, 40], [122, 30], [108, 21], [105, 9], [99, 8], [98, 16], [92, 22], [80, 8], [72, 21], [61, 25], [52, 29], [57, 25], [59, 22], [43, 13], [35, 28], [35, 36], [28, 37], [26, 40], [23, 37], [19, 42], [13, 45], [18, 40], [15, 38], [10, 44], [3, 43], [-2, 37]]],
    ['#9ac46a', [[-6, 50], [1, 51], [-2, 56], [-6, 58], [-4, 54]]], ['#9ac46a', [[131, 31], [141, 36], [141, 45], [137, 37], [130, 34]]],
    ['#9ac46a', [[95, 5], [106, -6], [101, -3]]], ['#9ac46a', [[109, 1], [119, 5], [116, -4], [110, -3]]], ['#9ac46a', [[131, -1], [150, -7], [142, -9]]],
    ['#b884c8', [[114, -22], [122, -17], [131, -12], [136, -12], [142, -11], [146, -19], [153, -27], [150, -37], [141, -38], [131, -32], [115, -34]]],
    ['#b884c8', [[173, -35], [178, -38], [174, -41]]], ['#b884c8', [[167, -46], [174, -41], [171, -44]]],
    ['#f6f6f2', [[-180, -90], [-180, -74], [-120, -73], [-70, -72], [-60, -64], [-45, -77], [0, -70], [60, -67], [120, -66], [170, -72], [180, -74], [180, -90]]]];
FELDER.globus = (c, w, h) => {
    const P = ([lon, lat]) => [(lon + 180) / 360 * w, (90 - lat) / 180 * h];
    const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#8cc4e0'); g.addColorStop(.5, '#3f8fc4'); g.addColorStop(1, '#8cc4e0');
    grund(c, w, h, g);
    for (let lon = -180; lon <= 180; lon += 30) linie(c, [P([lon, 90]), P([lon, -90])], 'rgba(255,255,255,.35)', 1.5);
    for (let lat = -60; lat <= 60; lat += 30) linie(c, [P([-180, lat]), P([180, lat])], 'rgba(255,255,255,.35)', 1.5);
    ERDTEILE.forEach(([f, l]) => form(c, l.map(P), f, 'rgba(90,60,30,.7)', 2));
    form(c, RUSSLAND.map(P).map(([x, y]) => [Math.min(x, w), y]), '#e8705a', 'rgba(90,60,30,.7)', 2);
    [[[50, 46], [54, 40], [50, 38], [48, 44]], [[29, 45], [41, 42], [30, 41]]].forEach(l => form(c, l.map(P), '#4c98c8'));
    linie(c, [P([-180, 0]), P([180, 0])], 'rgba(200,50,40,.6)', 2);
    text(c, 'РОССИЯ', P([98, 62])[0], P([98, 62])[1], 30, 200, '#fff', 700);
};

// ------------------------------------------------------------------ Porträts (eigene Malerei)
function leinwand(c, w, h, f1, f2, name) {
    const g = c.createRadialGradient(w * .45, h * .34, 20, w / 2, h * .45, h * .75); g.addColorStop(0, f1); g.addColorStop(1, f2);
    grund(c, w, h, g);
    for (let i = 0; i < 160; i++) { c.save(); c.translate(zufall() * w, zufall() * h); c.rotate(-.7); oval(c, 0, 0, 10 + zufall() * 16, 3, i % 2 ? 'rgba(255,240,200,.07)' : 'rgba(40,20,10,.08)'); c.restore(); }
    return () => {
        rund(c, 14, h - 62, w - 28, 50, 8, '#f3e7c6'); c.strokeStyle = '#8a6a30'; c.lineWidth = 2; c.stroke();
        text(c, name, w / 2, h - 28, 30, w - 48, '#3a2418', 700);
    };
}
function gesicht(c, x, y, rx, ry, haut, schatten) {
    rund(c, x - rx * .42, y + ry * .5, rx * .84, ry * .8, 14, schatten);
    oval(c, x, y, rx, ry, haut);
    c.save(); c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, 7); c.clip(); oval(c, x + rx * .85, y + ry * .1, rx * .55, ry, 'rgba(150,80,40,.22)'); c.restore();
}
function augen(c, x, y, d, farbe, brauen, dick) {
    for (const s of [-1, 1]) {
        oval(c, x + s * d, y, 10, 5.5, '#fbf3ea'); oval(c, x + s * d + 1, y, 4.8, 4.8, farbe); oval(c, x + s * d - .5, y - 2, 1.5, 1.5, '#fff');
        weich(c, [[x + s * d - 12, y - 3], [x + s * d, y - 9], [x + s * d + 12, y - 3]], '#6a3a28', 2.2);
        weich(c, [[x + s * d - 17, y - 14], [x + s * d, y - 22], [x + s * d + 16, y - 15]], brauen, dick);
    }
}
function nase(c, x, y, l, f) { weich(c, [[x - 1, y], [x - 4, y + l * .7], [x - 11, y + l], [x + 2, y + l + 5]], f, 3); weich(c, [[x + 2, y + l + 5], [x + 9, y + l + 3], [x + 11, y + l - 4]], f, 2.4); }
function locken(c, punkte, r, f1, f2) {
    punkte.forEach(([x, y]) => oval(c, x, y, r, r, f1));
    punkte.forEach(([x, y], i) => { c.strokeStyle = i % 2 ? f2 : '#1c100a'; c.lineWidth = 2.5; c.beginPath(); c.arc(x, y, r * .55, i, i + 4.2); c.stroke(); });
}
FELDER.pushkin = (c, w, h) => {
    const fuss = leinwand(c, w, h, '#b7a27a', '#4c3a2a', 'А. С. Пушкин');
    // Frack, Kragen, Halstuch
    form(c, [[30, 380], [42, 290], [95, 248], [150, 262], [205, 248], [262, 290], [274, 380]], '#23262e');
    form(c, [[104, 250], [150, 330], [196, 250], [176, 226], [124, 226]], '#f7f4ea');
    form(c, [[112, 236], [126, 206], [150, 250]], '#fffdf6', '#c9c2b0', 1.5); form(c, [[188, 236], [174, 206], [150, 250]], '#fffdf6', '#c9c2b0', 1.5);
    form(c, [[128, 245], [150, 236], [172, 245], [160, 262], [168, 292], [150, 284], [132, 292], [140, 262]], '#1b1c22');
    form(c, [[95, 250], [150, 345], [118, 380], [60, 280]], '#30343e'); form(c, [[205, 250], [150, 345], [182, 380], [240, 280]], '#30343e');
    locken(c, [[92, 92], [112, 70], [140, 58], [170, 60], [196, 74], [212, 98], [218, 126], [214, 152], [84, 118], [82, 146], [90, 168], [210, 172], [150, 76], [120, 86], [182, 88]], 23, '#3a2314', '#8a5c34');
    gesicht(c, 150, 142, 56, 74, '#e6b890', '#c48c66');
    locken(c, [[108, 80], [132, 72], [160, 76], [184, 88], [100, 98], [198, 106]], 15, '#3a2314', '#8a5c34');
    for (const s of [-1, 1]) locken(c, [[150 + s * 54, 138], [150 + s * 55, 158], [150 + s * 50, 176], [150 + s * 42, 192]], 10, '#3a2314', '#7a4c28');
    augen(c, 150, 132, 24, '#4a6a78', '#3a2314', 4);
    nase(c, 150, 136, 34, '#a86c48');
    weich(c, [[131, 190], [142, 186], [150, 189], [158, 186], [169, 190]], '#8a3a30', 3.4); weich(c, [[134, 191], [150, 201], [166, 191]], '#b8605a', 4);
    fuss();
};
FELDER.tolstoi = (c, w, h) => {
    const fuss = leinwand(c, w, h, '#b9b79a', '#3f4636', 'Л. Н. Толстой');
    form(c, [[24, 380], [38, 282], [100, 244], [200, 244], [262, 282], [276, 380]], '#6b6a62');
    linie(c, [[150, 260], [150, 340]], '#55544e', 3); linie(c, [[72, 300], [62, 370]], '#55544e', 4); linie(c, [[228, 300], [240, 370]], '#55544e', 4);
    for (const s of [-1, 1]) oval(c, 150 + s * 56, 138, 17, 46, '#d9d5cc', s * .18);
    gesicht(c, 150, 128, 58, 76, '#dfb092', '#bc8a6c');
    oval(c, 139, 78, 30, 14, 'rgba(255,230,210,.45)');
    for (const y of [86, 96]) weich(c, [[120, y], [150, y - 5], [180, y]], 'rgba(140,80,55,.45)', 2);
    augen(c, 150, 126, 24, '#4a5a6a', '#f0ede4', 9);
    for (const s of [-1, 1]) oval(c, 150 + s * 56, 140, 9, 18, '#d8a688');
    nase(c, 150, 128, 36, '#a06446');
    // Bart
    c.fillStyle = '#e8e5dc'; c.beginPath(); c.moveTo(94, 158);
    c.bezierCurveTo(70, 230, 100, 244, 98, 268); c.quadraticCurveTo(122, 262, 126, 292); c.quadraticCurveTo(142, 274, 152, 300);
    c.quadraticCurveTo(166, 272, 182, 290); c.quadraticCurveTo(186, 262, 206, 264); c.bezierCurveTo(200, 236, 232, 222, 206, 158);
    c.quadraticCurveTo(180, 186, 150, 180); c.quadraticCurveTo(118, 186, 94, 158); c.fill();
    for (let i = 0; i < 120; i++) {
        const x = 104 + zufall() * 92, y = 182 + zufall() * 80;
        weich(c, [[x, y], [x + (x - 150) * .08 + (zufall() - .5) * 12, y + 10], [x + (x - 150) * .1, y + 20 + zufall() * 8]], i % 3 ? 'rgba(150,145,135,.45)' : 'rgba(255,255,252,.8)', 1.6);
    }
    weich(c, [[108, 196], [124, 176], [150, 172], [176, 176], [192, 196]], '#f6f4ee', 13);
    weich(c, [[137, 189], [150, 193], [163, 189]], '#8a4a40', 3.5);
    for (const s of [-1, 1]) { weich(c, [[150 + s * 52, 100], [150 + s * 66, 130], [150 + s * 62, 172]], '#efece4', 7); weich(c, [[150 + s * 50, 86], [150 + s * 68, 116], [150 + s * 72, 150]], '#cfcbc0', 4); }
    fuss();
};
FELDER.gagarin = (c, w, h) => {
    const fuss = leinwand(c, w, h, '#4a6ea8', '#101c3c', 'Ю. А. Гагарин');
    for (let i = 0; i < 40; i++) oval(c, zufall() * w, zufall() * 190, 1 + zufall() * 1.4, 1 + zufall() * 1.4, '#fff8d8');
    form(c, [[26, 380], [38, 290], [92, 246], [208, 246], [262, 290], [274, 380]], '#e2702a');
    linie(c, [[150, 268], [150, 330]], '#a84c18', 5); for (const s of [-1, 1]) linie(c, [[150 + s * 70, 280], [150 + s * 92, 370]], '#a84c18', 4);
    oval(c, 150, 250, 74, 20, '#b9bfc8'); oval(c, 150, 244, 62, 13, '#6c7480');
    // Helm
    oval(c, 150, 134, 100, 108, '#f4f2ec');
    oval(c, 122, 76, 34, 20, '#fff', -.5);
    c.strokeStyle = '#b9bfc8'; c.lineWidth = 3; c.beginPath(); c.ellipse(150, 134, 100, 108, 0, 0, 7); c.stroke();
    oval(c, 150, 144, 68, 84, '#2a3346'); oval(c, 150, 146, 62, 78, '#8aa0c0');
    text(c, 'СССР', 150, 56, 30, 110, '#c8261e', 800, GROT);
    gesicht(c, 150, 150, 49, 64, '#eec09a', '#d09a74');
    c.fillStyle = '#7a5432'; c.beginPath(); c.moveTo(101, 140); c.bezierCurveTo(98, 70, 202, 70, 199, 140); c.bezierCurveTo(186, 100, 150, 116, 120, 104); c.quadraticCurveTo(108, 116, 101, 140); c.fill();
    augen(c, 150, 142, 21, '#3d6a98', '#7a5030', 3.5);
    nase(c, 150, 146, 26, '#b87850');
    // Lächeln
    c.fillStyle = '#a84a44'; c.beginPath(); c.moveTo(124, 187); c.quadraticCurveTo(150, 194, 176, 186); c.quadraticCurveTo(164, 210, 149, 210); c.quadraticCurveTo(133, 210, 124, 187); c.fill();
    c.fillStyle = '#fffaf0'; c.beginPath(); c.moveTo(129, 189); c.quadraticCurveTo(150, 195, 171, 188); c.quadraticCurveTo(164, 199, 150, 199); c.quadraticCurveTo(137, 199, 129, 189); c.fill();
    for (const s of [-1, 1]) oval(c, 150 + s * 31, 176, 10, 6, 'rgba(220,90,70,.3)');
    fuss();
};

// ------------------------------------------------------------------ Kinderbilder (Wachsmalstift)
function papier(c, w, h, f = '#fdfbf3') { grund(c, w, h, f); flecken(c, 0, 0, w, h, w * h / 160, ['rgba(160,140,100,.12)', 'rgba(255,255,255,.6)']); }
function kinder(c, x, y, s, kleid, haar, rock) {
    linie(c, [[x - 5 * s, y + 26 * s], [x - 7 * s, y + 44 * s]], '#4a3a30', 2.5 * s); linie(c, [[x + 5 * s, y + 26 * s], [x + 7 * s, y + 44 * s]], '#4a3a30', 2.5 * s);
    if (rock) form(c, [[x, y], [x + 16 * s, y + 28 * s], [x - 16 * s, y + 28 * s]], kleid); else rund(c, x - 10 * s, y, 20 * s, 28 * s, 5 * s, kleid);
    linie(c, [[x - 18 * s, y + 18 * s], [x, y + 6 * s], [x + 18 * s, y + 18 * s]], '#e2a57c', 3 * s);
    oval(c, x, y - 11 * s, 12 * s, 12 * s, '#f6c9a0');
    c.fillStyle = haar; c.beginPath(); c.arc(x, y - 13 * s, 13 * s, Math.PI * .95, Math.PI * 2.05); c.fill();
    if (rock) for (const q of [-1, 1]) oval(c, x + q * 14 * s, y - 10 * s, 4.5 * s, 8 * s, haar);
    oval(c, x - 4 * s, y - 11 * s, 1.6 * s, 1.6 * s, '#333'); oval(c, x + 4 * s, y - 11 * s, 1.6 * s, 1.6 * s, '#333');
    weich(c, [[x - 5 * s, y - 5 * s], [x, y - 1 * s], [x + 5 * s, y - 5 * s]], '#c0392b', 1.6 * s);
}
function wiese(c, w, y, h) { grund(c, 0, 0, 'transparent'); c.fillStyle = '#7ab84a'; c.fillRect(0, y, w, h - y); for (let x = 3; x < w; x += 7) linie(c, [[x, y + 3], [x + 2, y - 4 - zufall() * 5]], '#5a9a34', 2); }
function sonne(c, x, y, r) {
    for (let i = 0; i < 11; i++) { const a = i * 0.571; linie(c, [[x + r * 1.3 * Math.cos(a), y + r * 1.3 * Math.sin(a)], [x + r * 1.9 * Math.cos(a), y + r * 1.9 * Math.sin(a)]], '#f2a81c', 3.5); }
    oval(c, x, y, r, r, '#ffd21c');
}
FELDER.kinderbild1 = (c, w, h) => {
    papier(c, w, h);
    c.fillStyle = '#bfe3f7'; c.fillRect(0, 0, w, 70); wiese(c, w, 168, h); sonne(c, 40, 42, 18);
    c.fillStyle = '#f2c14e'; c.fillRect(140, 92, 92, 78); form(c, [[130, 94], [186, 48], [242, 94]], '#d0463a', '#8a2a20', 2);
    c.fillStyle = '#6fb0e0'; c.fillRect(152, 106, 26, 24); linie(c, [[165, 106], [165, 130]], '#fff', 2); linie(c, [[152, 118], [178, 118]], '#fff', 2);
    c.fillStyle = '#8a5a30'; c.fillRect(192, 124, 26, 46); oval(c, 213, 148, 2.5, 2.5, '#ffd21c');
    kinder(c, 58, 126, 1, '#3a7ac0', '#6a4020'); kinder(c, 102, 132, .85, '#d84a6a', '#d09a30', true); kinder(c, 278, 120, 1.15, '#c0392b', '#4a2a18', true);
    text(c, 'Мой дом', w - 70, 36, 30, 130, '#2a4a9a', 700, KREIDE);
};
FELDER.kinderbild2 = (c, w, h) => {
    papier(c, w, h);
    wiese(c, w, 174, h);
    linie(c, [[84, 178], [86, 90]], '#7a4a24', 16); linie(c, [[85, 120], [55, 82]], '#7a4a24', 8); linie(c, [[86, 112], [118, 80]], '#7a4a24', 8);
    for (let i = 0; i < 70; i++) herbstblatt(c, 86 + (zufall() - .5) * 120 * (1 - zufall() * .3), 74 + (zufall() - .5) * 74, 11, zufall() * 6, ['#e8a11c', '#d8581c', '#c0342a', '#f2c830'][i % 4]);
    for (let i = 0; i < 12; i++) herbstblatt(c, 20 + zufall() * 290, 160 + zufall() * 36, 8, zufall() * 6, ['#e8a11c', '#d8581c'][i % 2]);
    // Igel
    oval(c, 236, 158, 46, 28, '#8a6238');
    for (let i = 0; i < 34; i++) { const a = Math.PI + i / 33 * Math.PI, x = 236 + 40 * Math.cos(a), y = 158 + 24 * Math.sin(a); linie(c, [[x, y], [x + 14 * Math.cos(a), y + 14 * Math.sin(a)]], '#4a3018', 3); }
    oval(c, 276, 164, 20, 14, '#e8c39a'); oval(c, 295, 164, 4.5, 4.5, '#2a1a10'); oval(c, 276, 160, 3, 3, '#2a1a10');
    oval(c, 222, 134, 11, 10, '#d0342a'); linie(c, [[222, 125], [225, 118]], '#5a3a1e', 3);
    text(c, 'Осень', 240, 52, 34, 140, '#c0501c', 700, KREIDE);
};
FELDER.kinderbild3 = (c, w, h) => {
    grund(c, w, h, '#27366e'); flecken(c, 0, 0, w, h, 260, ['rgba(80,100,180,.5)', 'rgba(20,30,70,.5)'], 4);
    for (let i = 0; i < 14; i++) stern(c, 8 + zufall() * (w - 16), 8 + zufall() * (h - 16), 3 + zufall() * 4, '#ffe27a');
    oval(c, 34, 128, 40, 40, '#3f9ad0'); oval(c, 24, 114, 14, 9, '#6ab84a', .4); oval(c, 46, 134, 10, 15, '#6ab84a');
    c.save(); c.translate(132, 76); c.rotate(.75);
    form(c, [[-16, 26], [-32, 48], [-12, 40]], '#d0342a'); form(c, [[16, 26], [32, 48], [12, 40]], '#d0342a');
    form(c, [[-9, 42], [0, 68], [9, 42]], '#ffb01c');
    c.fillStyle = '#f2f2ee'; c.beginPath(); c.moveTo(0, -52); c.bezierCurveTo(24, -30, 22, 20, 14, 44); c.lineTo(-14, 44); c.bezierCurveTo(-22, 20, -24, -30, 0, -52); c.fill();
    oval(c, 0, -8, 10, 10, '#6fc0f0'); oval(c, 0, -10, 4, 4, '#f6c9a0');
    c.restore();
    text(c, 'Космос', 62, 34, 27, 108, '#fff', 700, KREIDE);
};
FELDER.kinderbild4 = (c, w, h) => {
    papier(c, w, h, '#fff6e8');
    const blume = (x, y, f) => {
        linie(c, [[x, y], [116 + (x - 116) * .2, 120]], '#4a8a2c', 3.5);
        for (let i = 0; i < 6; i++) oval(c, x + 11 * Math.cos(i * 1.05), y + 11 * Math.sin(i * 1.05), 8, 8, f);
        oval(c, x, y, 6.5, 6.5, '#ffd21c');
    };
    blume(72, 62, '#d8405a'); blume(116, 44, '#8a5ac0'); blume(160, 62, '#e8701c'); blume(96, 82, '#3a8ad0'); blume(140, 84, '#d8405a');
    form(c, [[92, 104], [140, 104], [130, 146], [102, 146]], '#4aa0a0', '#2a6a6a', 2);
    text(c, 'Маме', 40, 136, 26, 72, '#c0392b', 700, KREIDE);
};

// ------------------------------------------------------------------ Wandzeitung
FELDER.wandzeitung = (c, w, h) => {
    grund(c, w, h, '#f2e2b6'); flecken(c, 0, 0, w, h, 1500, ['rgba(160,120,60,.14)', 'rgba(255,250,230,.4)']);
    rund(c, 150, 12, 340, 66, 12, '#c4382c');
    text(c, 'Наш класс', 320, 58, 44, 310, '#fff4d8');
    const pin = (x, y, f) => { oval(c, x + 1.5, y + 2, 7, 7, 'rgba(0,0,0,.25)'); oval(c, x, y, 6.5, 6.5, f); oval(c, x - 2, y - 2, 2, 2, '#fff'); };
    const zettel = (x, y, b, hh, a, bild, f = '#fffdf6') => {
        c.save(); c.translate(x, y); c.rotate(a);
        c.fillStyle = 'rgba(60,40,10,.22)'; c.fillRect(-b / 2 + 4, -hh / 2 + 5, b, hh);
        c.fillStyle = f; c.fillRect(-b / 2, -hh / 2, b, hh);
        c.beginPath(); c.rect(-b / 2, -hh / 2, b, hh); c.clip(); bild(); c.restore();
    };
    // Fotos
    const foto = (x, y, a, leute) => zettel(x, y, 156, 122, a, () => {
        c.fillStyle = '#a8d4ec'; c.fillRect(-70, -53, 140, 66); c.fillStyle = '#8ab860'; c.fillRect(-70, 10, 140, 40);
        leute.forEach(([dx, k, haar, rock], i) => kinder(c, dx, -4 + (i % 2) * 5, .8, k, haar, rock));
    });
    foto(104, 154, -.05, [[-44, '#2a4a7a', '#6a4020'], [-2, '#8a2a3a', '#d09a30', true], [42, '#3a6a4a', '#2a1a10']]);
    foto(536, 152, .06, [[-32, '#c0392b', '#4a2a18', true], [30, '#2a4a7a', '#a86a20']]);
    // Gedicht
    zettel(320, 176, 210, 164, .015, () => {
        text(c, 'С Днём знаний!', 0, -44, 27, 190, '#c4382c');
        text(c, 'Школа, здравствуй!', 0, -4, 19, 190, '#2a3a5a', 400, KREIDE);
        text(c, '1 «А» класс', 0, 30, 22, 190, '#2a6a4a', 400, KREIDE);
        for (let i = 0; i < 3; i++) herbstblatt(c, -50 + i * 50, 58, 14, i - 1, ['#d8581c', '#e8a11c', '#c0342a'][i]);
    });
    // Zeichnungen
    const kopie = (feld, x, y, b, a) => {
        const [fw, fh] = feld === 'kinderbild1' ? [330, 210] : [232, 150], t = document.createElement('canvas'); t.width = fw; t.height = fh;
        FELDER[feld](t.getContext('2d'), fw, fh);
        zettel(x, y, b, b * fh / fw, a, () => c.drawImage(t, -b / 2, -b * fh / fw / 2, b, b * fh / fw));
    };
    kopie('kinderbild3', 118, 334, 180, .04); kopie('kinderbild4', 522, 336, 180, -.05); kopie('kinderbild1', 320, 350, 190, -.02);
    [[104, 98, '#2a6ab0'], [536, 96, '#4a8a2c'], [320, 100, '#e8a11c'], [118, 282, '#c4382c'], [320, 296, '#2a6ab0'], [522, 284, '#e8a11c']].forEach(([x, y, f]) => pin(x, y, f));
    [[48, 44, 30, -.4, '#d8581c'], [96, 56, 22, .6, '#e8a11c'], [590, 46, 32, .5, '#c0342a'], [540, 58, 21, -.5, '#f2b81c'], [24, 418, 24, .9, '#e8a11c'], [220, 420, 18, -.8, '#c0342a'], [424, 416, 22, .5, '#d8581c'], [618, 416, 24, -.6, '#e8a11c'], [624, 244, 18, .3, '#d8581c'], [16, 236, 18, -.3, '#c0342a']].forEach(([x, y, r, a, f]) => herbstblatt(c, x, y, r, a, f));
};

// ------------------------------------------------------------------ Bücher, Hefte, Klassenbuch
FELDER.buchruecken = (c, w, h) => {
    grund(c, w, h, '#3a2414');
    const farben = ['#a8322a', '#2a5a8a', '#3a7a4a', '#d8a02c', '#6a3a7a', '#c8622a', '#2a7a80', '#8a2a44', '#4a5a2a', '#e8dcc0', '#2c3a5c'];
    const titel = ['СКАЗКИ', 'АЗБУКА', 'ПУШКИН', 'МАТЕМАТИКА', 'РУССКИЙ ЯЗЫК', 'ЧТЕНИЕ', 'СТИХИ', 'ПРИРОДА', 'СЛОВАРЬ', 'ТОЛСТОЙ', 'ЧУКОВСКИЙ', 'КОСМОС', 'РАССКАЗЫ', 'ЗАГАДКИ', 'МУЗЫКА', 'МИР ВОКРУГ'];
    let x = 0, i = 0;
    while (x < w) {
        let b = 30 + Math.floor(zufall() * 26);
        if (w - x - b < 30) b = w - x;
        const hoch = h - 4 - Math.floor(zufall() * 26), f = farben[(i * 4 + 1) % farben.length], y = h - hoch, hell = f === '#e8dcc0' || f === '#d8a02c';
        c.fillStyle = f; c.fillRect(x + 1, y, b - 2, hoch);
        const g = c.createLinearGradient(x, 0, x + b, 0); g.addColorStop(0, 'rgba(0,0,0,.35)'); g.addColorStop(.3, 'rgba(255,255,255,.16)'); g.addColorStop(1, 'rgba(0,0,0,.3)');
        c.fillStyle = g; c.fillRect(x + 1, y, b - 2, hoch);
        c.fillStyle = hell ? '#7a2a20' : '#f2d27a'; c.fillRect(x + 3, y + 12, b - 6, 3); c.fillRect(x + 3, h - 18, b - 6, 3);
        c.save(); c.translate(x + b / 2, y + hoch / 2); c.rotate(-Math.PI / 2);
        text(c, titel[i % titel.length], 0, 6, Math.min(18, b - 14), hoch - 46, hell ? '#3a1c10' : '#fbf0d0');
        c.restore();
        x += b; i++;
    }
};
FELDER.schulbuch = (c, w, h) => {
    grund(c, w, h, '#2f7ac0'); c.fillStyle = '#245f98'; c.fillRect(0, 0, 14, h);
    rund(c, 24, 16, w - 36, 62, 10, '#fff6dc'); text(c, 'Букварь', w / 2 + 6, 60, 44, w - 50, '#c4382c');
    sonne(c, 172, 118, 17);
    c.fillStyle = '#7ab84a'; c.beginPath(); c.ellipse(w / 2, 300, 150, 80, 0, 0, 7); c.fill();
    const klotz = (x, y, f, z, a) => { c.save(); c.translate(x, y); c.rotate(a); rund(c, -30, -30, 60, 60, 7, f); c.strokeStyle = '#fff'; c.lineWidth = 3; c.strokeRect(-23, -23, 46, 46); text(c, z, 0, 14, 40, 44, '#fff'); c.restore(); };
    klotz(70, 214, '#d0442e', 'А', -.08); klotz(136, 216, '#e8a11c', 'Б', .06); klotz(104, 154, '#3a8a4a', 'В', -.04);
    text(c, '1 класс', w / 2 + 6, h - 16, 24, w - 40, '#fff');
};
FELDER.heft = (c, w, h) => {
    grund(c, w, h, '#8ccaa0'); flecken(c, 0, 0, w, h, 300, ['rgba(40,100,60,.15)', 'rgba(255,255,255,.25)']);
    c.strokeStyle = '#2f6a48'; c.lineWidth = 3; c.strokeRect(12, 12, w - 24, h - 24);
    text(c, 'Тетрадь', w / 2, 78, 44, w - 40, '#1f4a32');
    text(c, 'для работ', w / 2, 122, 22, w - 44, '#1f4a32', 400);
    text(c, 'по русскому языку', w / 2, 150, 22, w - 40, '#1f4a32', 400);
    for (const [t, y] of [['ученика', 188], ['1 «А» класса', 222]]) { text(c, t, w / 2, y, 20, w - 44, '#1f4a32', 400); linie(c, [[30, y + 8], [w - 30, y + 8]], '#2f6a48', 1.5); }
    linie(c, [[30, 266], [w - 30, 266]], '#2f6a48', 1.5);
};
FELDER.journal = (c, w, h) => {
    grund(c, w, h, '#7a2832'); flecken(c, 0, 0, w, h, 1200, ['rgba(0,0,0,.14)', 'rgba(255,200,200,.10)']);
    c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(18, 0, 4, h);
    c.strokeStyle = '#e8c675'; c.lineWidth = 3; c.strokeRect(34, 20, w - 54, h - 40); c.lineWidth = 1; c.strokeRect(41, 27, w - 68, h - 54);
    text(c, 'Классный', w / 2 + 8, 118, 36, w - 84, '#f2d88a');
    text(c, 'журнал', w / 2 + 8, 164, 36, w - 84, '#f2d88a');
    linie(c, [[80, 190], [w - 62, 190]], '#e8c675', 2);
    text(c, '1 «А» класс', w / 2 + 8, 240, 24, w - 84, '#f2d88a', 400);
};
FELDER.stundenplan = (c, w, h) => {
    grund(c, w, h, '#fff8e2');
    c.fillStyle = '#3a7a70'; c.fillRect(0, 0, w, 54);
    text(c, 'Расписание', w / 2, 39, 34, w - 90, '#fff6dc');
    herbstblatt(c, 30, 27, 17, -.4, '#f2b81c'); herbstblatt(c, w - 30, 27, 17, .4, '#e8701c');
    const tage = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт'], plan = [['Матем.', 'Русский', 'Матем.', 'Англ.', 'Матем.'], ['Русский', 'Матем.', 'Рисов.', 'Русский', 'Чтение'], ['Чтение', 'Англ.', 'Чтение', 'Физ-ра', 'Русский'], ['Музыка', 'Окр. мир', '', 'Матем.', 'Окр. мир']];
    const x0 = 34, b = (w - x0 - 8) / 5, farben = { 'Матем.': '#cfe4f8', 'Русский': '#f8d6cc', 'Чтение': '#d8ecc4', 'Англ.': '#eadcf4', 'Музыка': '#fbe7b0', 'Рисов.': '#fbe7b0', 'Физ-ра': '#c8ece4', 'Окр. мир': '#dcecb0' };
    tage.forEach((t, i) => text(c, t, x0 + (i + .5) * b, 80, 21, b - 6, '#8a2a20'));
    for (let z = 0; z < 4; z++) {
        const y = 90 + z * 51;
        text(c, String(z + 1), 18, y + 33, 22, 24, '#3a7a70');
        plan[z].forEach((t, i) => { rund(c, x0 + i * b + 2, y + 2, b - 4, 47, 6, farben[t] || '#f0ead8'); text(c, t, x0 + (i + .5) * b, y + 31, 16, b - 8, '#2a2a3a', 700, GROT); });
    }
};
FELDER.regeln = (c, w, h) => {
    grund(c, w, h, '#fff6da');
    c.strokeStyle = '#3a6ea5'; c.lineWidth = 12; c.strokeRect(6, 6, w - 12, h - 12);
    text(c, 'Правила', w / 2, 66, 48, w - 60, '#c4382c');
    linie(c, [[110, 82], [w - 110, 82]], '#e8a11c', 4);
    const zeile = (y, f, t, bild) => { oval(c, 62, y, 28, 28, f); bild(62, y); text(c, t, 108, y + 10, 29, w - 132, '#23344e', 700, SERIFE, 'left'); };
    zeile(126, '#f2b81c', 'Поднимай руку!', (x, y) => {                       // erhobene Hand
        rund(c, x - 11, y - 4, 22, 22, 8, '#f6c9a0'); for (let i = 0; i < 4; i++) rund(c, x - 11 + i * 5.6, y - 18 + (i % 3 ? 0 : 4), 5, 18, 3, '#f6c9a0');
        linie(c, [[x + 8, y + 10], [x + 17, y - 2]], '#f6c9a0', 6);
    });
    zeile(190, '#7ab86a', 'Слушай учителя!', (x, y) => {                      // Ohr
        oval(c, x, y, 13, 18, '#f6c9a0'); weich(c, [[x - 4, y + 8], [x - 1, y - 2], [x + 6, y - 6], [x + 2, y - 12], [x - 6, y - 8]], '#b0704a', 3);
    });
    zeile(254, '#e87a5a', 'Не опаздывай!', (x, y) => {                        // Uhr
        oval(c, x, y, 19, 19, '#fff'); linie(c, [[x, y - 13], [x, y], [x + 10, y + 4]], '#23344e', 3.5);
    });
};
FELDER.kalender = (c, w, h) => {
    grund(c, w, h, '#fffdf6');
    c.fillStyle = '#a8d4ec'; c.fillRect(0, 0, w, 104); c.fillStyle = '#8ab860'; c.fillRect(0, 84, w, 20);
    linie(c, [[60, 92], [60, 56]], '#7a4a24', 8); [[60, 40, 27, '#e8a11c'], [42, 56, 18, '#d8581c'], [78, 56, 18, '#f2c830']].forEach(([x, y, r, f]) => oval(c, x, y, r, r, f));
    sonne(c, 188, 34, 13); for (let i = 0; i < 6; i++) herbstblatt(c, 98 + i * 23, 44 + (i % 3) * 18, 9, i, ['#d8581c', '#e8a11c', '#c0342a'][i % 3]);
    c.fillStyle = '#c4382c'; c.fillRect(0, 104, w, 40);
    text(c, 'Сентябрь', w / 2, 133, 29, w - 20, '#fff6dc');
    const b = (w - 16) / 7;
    ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс'].forEach((t, i) => text(c, t, 8 + (i + .5) * b, 166, 15, b - 3, i > 4 ? '#c4382c' : '#3a4a6a', 700, GROT));
    for (let tag = 1; tag <= 30; tag++) {                                      // 1. September 2026 = Dienstag
        const k = tag, x = 8 + (k % 7 + .5) * b, y = 192 + Math.floor(k / 7) * 24;
        if (tag === 1) { oval(c, x, y - 6, 13, 12, '#f2b81c'); }
        text(c, String(tag), x, y, 17, b - 3, k % 7 > 4 ? '#c4382c' : '#23232c', tag === 1 ? 800 : 400, GROT);
    }
    for (let i = 0; i < 8; i++) oval(c, 30 + i * 26, 6, 3.5, 3.5, '#8a8a92');
};
