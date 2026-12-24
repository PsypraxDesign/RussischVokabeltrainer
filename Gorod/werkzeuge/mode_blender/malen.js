// Gemalte Bilder der Modeläden (Canvas 2D): FELDER[id] = [Breite, Höhe, Funktion (c, w, h)]. bilder.js packt sie auf eine Tafel (→ atlas.json).
const BEERE = '#8a2a4c', GOLD = '#d8b45a', CREME = '#f7eeda', NACHT = '#1f3553', SERIFE = 'Georgia, "Times New Roman", serif';
const FELDER = {};
let saat = 7;
const zufall = () => (saat = (saat * 16807) % 2147483647) / 2147483647;
function text(c, t, x, y, px, max, farbe, stil = 700, fam = SERIFE) {
    c.textAlign = 'center'; c.textBaseline = 'middle';
    do { c.font = `${stil} ${px}px ${fam}`; px -= 1; } while (c.measureText(t).width > max && px > 6);
    c.fillStyle = farbe; c.fillText(t, x, y);
}
function tafel(c, w, h, grund, grund2, zeilen, schrift, r = 0.05) {
    const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, grund); g.addColorStop(1, grund2); c.fillStyle = g; c.fillRect(0, 0, w, h);
    const m = Math.max(4, h * r); c.strokeStyle = GOLD; c.lineWidth = Math.max(2, h * 0.02); c.strokeRect(m, m, w - 2 * m, h - 2 * m);
    zeilen.forEach(([t, y, px]) => text(c, t, w / 2, h * y, h * px, w - 5 * m, schrift));
}
// Die Schilder der Damenmode sind rosa (Beispielsatz «Вы́веска ро́зовая»)
const D = (w, h, t, px = 0.6) => [w, h, (c) => tafel(c, w, h, '#f7cbd5', '#eba9b9', [[t, 0.53, px]], BEERE)];
const H = (w, h, zeilen) => [w, h, (c) => tafel(c, w, h, '#294568', NACHT, zeilen, CREME)];
Object.assign(FELDER, {
    d_razmer: [700, 104, (c) => tafel(c, 700, 104, '#9a3459', BEERE, [['РАЗМЕРЫ   42 · 44 · 46 · 48', 0.53, 0.5]], CREME)],
    d_platya: D(300, 78, 'ПЛАТЬЯ'), d_yubki: D(270, 78, 'ЮБКИ'), d_bryuki: D(270, 78, 'БРЮКИ'), d_palto: D(400, 78, 'ПАЛЬТО И КУРТКИ'),
    d_band: [1000, 80, (c) => tafel(c, 1000, 80, '#f7cbd5', '#eba9b9', [['ЖЕНСКАЯ ОДЕЖДА', 0.54, 0.66]], BEERE)],
    d_bluzki: [256, 76, (c) => tafel(c, 256, 76, '#9a3459', BEERE, [['БЛУЗКИ', 0.54, 0.56]], CREME)],
    d_konsultant: [256, 66, (c) => tafel(c, 256, 66, '#9a3459', BEERE, [['КОНСУЛЬТАНТ', 0.54, 0.5]], CREME)],
    personal: [200, 60, (c) => tafel(c, 200, 60, '#3a3a40', '#26262c', [['ПЕРСОНАЛ', 0.54, 0.5]], CREME)],
    h_kostyumy: H(400, 200, [['КОСТЮМЫ', 0.52, 0.34]]), h_bryuki: H(360, 180, [['БРЮКИ', 0.52, 0.36]]), h_rubashki: H(400, 200, [['РУБАШКИ', 0.52, 0.34]]),
    h_palto: H(360, 180, [['ПАЛЬТО', 0.52, 0.36]]), h_kassa: H(360, 180, [['КАССА', 0.52, 0.42]]), h_atelier: H(450, 125, [['АТЕЛЬЕ', 0.54, 0.56]]),
    h_band: H(700, 95, [['МУЖСКАЯ ОДЕЖДА', 0.54, 0.58]]),
    h_razmer: [440, 124, (c) => tafel(c, 440, 124, '#fbf4e8', '#eadcc0', [['РАЗМЕРЫ', 0.32, 0.28], ['46 · 48 · 50 · 52 · 54', 0.68, 0.3]], NACHT)],
    d_preis1: [128, 90, (c) => preis(c, '3 900 ₽')], d_preis2: [128, 90, (c) => preis(c, '5 200 ₽')], h_preis: [128, 90, (c) => preis(c, '1 800 ₽')],
});
function preis(c, t) { c.fillStyle = '#fbf6ea'; c.fillRect(0, 0, 128, 90); c.strokeStyle = GOLD; c.lineWidth = 4; c.strokeRect(4, 4, 120, 82); text(c, 'ГУМ', 64, 26, 18, 100, BEERE); text(c, t, 64, 59, 28, 108, '#26262c'); }

// ---------------------------------------------------------------- Modeplakate: schlanke Figur im Stil der Reklame um 1955
function dame(c, w, h, { grund, grund2, kleid, dunkel, titel, hut }) {
    const g = c.createLinearGradient(0, 0, w * 0.4, h); g.addColorStop(0, grund); g.addColorStop(1, grund2); c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.fillStyle = 'rgba(255,255,255,.28)'; c.beginPath(); c.arc(w * 0.5, h * 0.45, w * 0.4, 0, 7); c.fill();
    const X = (a) => w * (0.5 + a), Y = (a) => h * a, haut = '#f2cfb4';
    const form = (f, p) => { c.fillStyle = f; c.beginPath(); p(); c.closePath(); c.fill(); };
    c.strokeStyle = haut; c.lineCap = 'round'; c.lineJoin = 'round'; c.lineWidth = w * 0.032;              // Arme
    c.beginPath(); c.moveTo(X(-0.085), Y(0.335)); c.lineTo(X(-0.19), Y(0.43)); c.lineTo(X(-0.07), Y(0.49)); c.stroke();
    c.beginPath(); c.moveTo(X(0.085), Y(0.335)); c.lineTo(X(0.2), Y(0.4)); c.lineTo(X(0.26), Y(0.3)); c.stroke();
    c.lineWidth = w * 0.036; [[-0.05, -0.06], [0.05, 0.09]].forEach(([a, b]) => { c.beginPath(); c.moveTo(X(a), Y(0.76)); c.lineTo(X(b), Y(0.89)); c.stroke(); form('#26262c', () => { c.moveTo(X(b - 0.03), Y(0.88)); c.lineTo(X(b + 0.1), Y(0.915)); c.lineTo(X(b - 0.02), Y(0.92)); }); });
    form(kleid, () => { c.moveTo(X(-0.1), Y(0.31)); c.quadraticCurveTo(X(0), Y(0.36), X(0.1), Y(0.31)); c.lineTo(X(0.075), Y(0.49)); c.bezierCurveTo(X(0.2), Y(0.58), X(0.34), Y(0.7), X(0.36), Y(0.78)); for (let i = 0; i < 6; i++) c.quadraticCurveTo(X(0.36 - 0.12 * i - 0.06), Y(0.815), X(0.36 - 0.12 * (i + 1)), Y(0.78)); c.bezierCurveTo(X(-0.34), Y(0.7), X(-0.2), Y(0.58), X(-0.075), Y(0.49)); });
    c.strokeStyle = dunkel; c.lineWidth = 2.5; [-0.24, -0.12, 0, 0.12, 0.24].forEach(a => { c.beginPath(); c.moveTo(X(a * 0.25), Y(0.51)); c.quadraticCurveTo(X(a * 0.6), Y(0.62), X(a), Y(0.79)); c.stroke(); });
    c.fillStyle = dunkel; c.fillRect(X(-0.077), Y(0.478), w * 0.154, h * 0.02);
    form(haut, () => { c.moveTo(X(-0.026), Y(0.25)); c.lineTo(X(0.026), Y(0.25)); c.lineTo(X(0.05), Y(0.325)); c.lineTo(X(-0.05), Y(0.325)); });
    c.fillStyle = '#4a2a1a'; c.beginPath(); c.ellipse(X(-0.012), Y(0.215), w * 0.078, h * 0.055, 0, 0, 7); c.fill();
    c.fillStyle = haut; c.beginPath(); c.ellipse(X(0.012), Y(0.222), w * 0.055, h * 0.05, 0, 0, 7); c.fill();
    c.fillStyle = '#b3222c'; c.beginPath(); c.ellipse(X(0.024), Y(0.247), w * 0.014, 2.5, 0, 0, 7); c.fill();
    c.strokeStyle = '#3a2418'; c.lineWidth = 2; [-0.012, 0.038].forEach(a => { c.beginPath(); c.arc(X(a), Y(0.221), w * 0.012, 0.2, 2.9); c.stroke(); });
    c.save(); c.translate(X(0), Y(0.175)); c.rotate(-0.16); c.fillStyle = hut; c.beginPath(); c.ellipse(0, 4, w * 0.15, h * 0.014, 0, 0, 7); c.fill(); c.beginPath(); c.ellipse(0, 0, w * 0.07, h * 0.038, 0, Math.PI, 0); c.fill(); c.fillStyle = dunkel; c.fillRect(-w * 0.07, -3, w * 0.14, 6); c.restore();
    text(c, titel, w / 2, h * 0.075, h * 0.075, w * 0.88, '#fff8ea'); text(c, 'ГУМ · МОСКВА', w / 2, h * 0.957, h * 0.036, w * 0.8, '#fff8ea');
}
const plakat = (o) => [300, 412, (c) => dame(c, 300, 412, o)];
FELDER.d_plakat1 = plakat({ grund: '#e9aeb8', grund2: '#c9788c', kleid: '#9b2f55', dunkel: '#651b37', titel: 'ОСЕНЬ – ЗИМА', hut: '#7b2444' });
FELDER.d_plakat2 = plakat({ grund: '#a9c1df', grund2: '#6f8fbb', kleid: '#2b5fa8', dunkel: '#1a3c70', titel: 'НОВИНКИ', hut: '#efe2c6' });
FELDER.d_plakat3 = plakat({ grund: '#e6cf92', grund2: '#c39d50', kleid: '#3f7d4e', dunkel: '#245232', titel: 'МОДА', hut: '#2e5f3b' });
FELDER.h_eleganz = [300, 450, (c, w, h) => {
    const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#2f4d72'); g.addColorStop(1, '#16283f'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.fillStyle = 'rgba(216,180,90,.25)'; c.beginPath(); c.arc(w / 2, h * 0.4, w * 0.4, 0, 7); c.fill();
    const f = (farbe, ...p) => { c.fillStyle = farbe; c.beginPath(); p.forEach(([x, y], i) => c[i ? 'lineTo' : 'moveTo'](w * x, h * y)); c.closePath(); c.fill(); };
    f('#efc9a8', [0.45, 0.27], [0.55, 0.27], [0.57, 0.36], [0.43, 0.36]); c.beginPath(); c.ellipse(w / 2, h * 0.235, w * 0.075, h * 0.06, 0, 0, 7); c.fill();
    f('#7d6a55', [0.4, 0.33], [0.6, 0.33], [0.77, 0.38], [0.84, 0.66], [0.75, 0.67], [0.7, 0.5], [0.71, 0.84], [0.29, 0.84], [0.3, 0.5], [0.25, 0.67], [0.16, 0.66], [0.23, 0.38]);
    f('#f7f2e6', [0.42, 0.33], [0.58, 0.33], [0.5, 0.56]); f('#a8262c', [0.475, 0.35], [0.525, 0.35], [0.535, 0.5], [0.5, 0.545], [0.465, 0.5]);
    f('#5f4f3e', [0.42, 0.325], [0.36, 0.4], [0.4, 0.43], [0.5, 0.59]); f('#5f4f3e', [0.58, 0.325], [0.64, 0.4], [0.6, 0.43], [0.5, 0.59]); f('#2b2622', [0.3, 0.84], [0.7, 0.84], [0.68, 0.9], [0.32, 0.9]);
    c.fillStyle = '#3a3029'; c.beginPath(); c.ellipse(w / 2, h * 0.19, w * 0.15, h * 0.014, 0, 0, 7); c.fill(); c.beginPath(); c.moveTo(w * 0.42, h * 0.19); c.lineTo(w * 0.44, h * 0.125); c.quadraticCurveTo(w / 2, h * 0.145, w * 0.56, h * 0.125); c.lineTo(w * 0.58, h * 0.19); c.fill();
    text(c, 'ЭЛЕГАНТНОСТЬ', w / 2, h * 0.07, 34, w * 0.88, GOLD); text(c, 'ГУМ · 1953', w / 2, h * 0.95, 20, w * 0.8, CREME);
}];
FELDER.h_neu = [300, 400, (c, w, h) => { tafel(c, w, h, '#8d3140', '#5e1b2a', [['НОВАЯ', 0.3, 0.12], ['КОЛЛЕКЦИЯ', 0.45, 0.12], ['ОСЕНЬ – ЗИМА', 0.66, 0.075]], CREME, 0.03); c.fillStyle = GOLD; c.fillRect(w * 0.3, h * 0.555, w * 0.4, 3); }];
FELDER.h_krawatten = [400, 200, (c, w, h) => {
    c.fillStyle = '#efe4cc'; c.fillRect(0, 0, w, h);
    ['#b52b2b', '#24416b', '#3f7d4e', '#c79a35', '#7a1f3d', '#5d6670'].forEach((f, i) => {
        const x = 44 + i * 62; c.save(); c.beginPath(); c.moveTo(x - 9, 26); c.lineTo(x + 9, 26); c.lineTo(x + 7, 42); c.lineTo(x + 19, 146); c.lineTo(x, 174); c.lineTo(x - 19, 146); c.lineTo(x - 7, 42); c.closePath(); c.fillStyle = f; c.fill(); c.clip();
        c.strokeStyle = 'rgba(255,240,205,.75)'; c.lineWidth = 4; if (i % 3 === 0) for (let y = 30; y < 220; y += 20) { c.beginPath(); c.moveTo(x - 30, y); c.lineTo(x + 30, y - 28); c.stroke(); }
        else { c.fillStyle = 'rgba(255,240,205,.8)'; for (let y = 50; y < 176; y += 14) for (let q = -1; q < 2; q++) { c.beginPath(); c.arc(x + q * 11 + (y % 28 ? 5 : 0), y, i % 3 === 1 ? 2 : 3, 0, 7); c.fill(); } } c.restore();
    });
}];
FELDER.h_moskau = [600, 300, (c, w, h) => {
    const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#5f93c4'); g.addColorStop(0.7, '#f7dcae'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.fillStyle = 'rgba(255,255,255,.6)'; [[90, 60], [430, 45], [520, 90]].forEach(([x, y]) => { for (let i = 0; i < 5; i++) { c.beginPath(); c.ellipse(x + i * 20, y + (i % 2) * 6, 22, 11, 0, 0, 7); c.fill(); } });
    c.fillStyle = '#9c3d2b'; c.fillRect(0, 205, w, 55); for (let x = 0; x < w; x += 18) c.fillRect(x, 194, 10, 13); c.fillStyle = 'rgba(0,0,0,.14)'; c.fillRect(0, 226, w, 4);
    const turm = (x, b, hh) => { c.fillStyle = '#a84530'; c.fillRect(x - b / 2, 260 - hh, b, hh); c.fillStyle = '#f1e2c4'; c.fillRect(x - b / 2 - 3, 260 - hh, b + 6, 5); c.fillStyle = '#2f6b4f'; c.beginPath(); c.moveTo(x - b / 2, 260 - hh); c.lineTo(x, 200 - hh); c.lineTo(x + b / 2, 260 - hh); c.fill(); c.fillStyle = '#d8342a'; c.beginPath(); c.arc(x, 196 - hh, 6, 0, 7); c.fill(); };
    turm(400, 44, 120); turm(550, 34, 80); c.fillStyle = '#23252b'; c.beginPath(); c.arc(400, 160, 13, 0, 7); c.fill(); c.strokeStyle = GOLD; c.lineWidth = 2; c.stroke();
    [[130, 90, 20, '#2f8f5a'], [176, 128, 24, '#c33b2e'], [222, 96, 20, '#3a68b0'], [90, 66, 17, '#d9a32e'], [262, 68, 17, '#2f8f5a']].forEach(([x, hh, r, f]) => {
        c.fillStyle = '#b24a34'; c.fillRect(x - r * 0.75, 260 - hh, r * 1.5, hh); c.fillStyle = f; c.beginPath(); c.moveTo(x - r * 0.7, 260 - hh); c.bezierCurveTo(x - r * 1.5, 240 - hh, x - r * 0.4, 226 - hh, x, 212 - hh); c.bezierCurveTo(x + r * 0.4, 226 - hh, x + r * 1.5, 240 - hh, x + r * 0.7, 260 - hh); c.fill();
        c.strokeStyle = 'rgba(255,240,200,.8)'; c.lineWidth = 2.5; [-0.5, 0, 0.5].forEach(q => { c.beginPath(); c.moveTo(x + q * r, 259 - hh); c.quadraticCurveTo(x + q * r * 1.5, 238 - hh, x, 214 - hh); c.stroke(); });
    });
    c.fillStyle = '#8f8578'; c.fillRect(0, 258, w, 42); c.fillStyle = 'rgba(255,255,255,.13)'; for (let i = 0; i < 90; i++) c.fillRect(zufall() * w, 260 + zufall() * 38, 9, 2);
}];
// ---------------------------------------------------------------- Teppiche
function orient(c, w, h, a, b, d) {
    c.fillStyle = a; c.fillRect(0, 0, w, h);
    const r = Math.round(h * 0.13);
    c.fillStyle = b; c.fillRect(0, 0, w, r); c.fillRect(0, h - r, w, r); c.fillRect(0, 0, r, h); c.fillRect(w - r, 0, r, h);
    c.strokeStyle = GOLD; c.lineWidth = 3; c.strokeRect(5, 5, w - 10, h - 10); c.strokeRect(r, r, w - 2 * r, h - 2 * r); c.lineWidth = 1.5; c.strokeRect(r + 7, r + 7, w - 2 * r - 14, h - 2 * r - 14);
    const bl = (x, y, s, f1, f2) => { for (let i = 0; i < 8; i++) { c.save(); c.translate(x, y); c.rotate(i * Math.PI / 4); c.fillStyle = i % 2 ? f1 : f2; c.beginPath(); c.ellipse(0, -s * 0.6, s * 0.2, s * 0.44, 0, 0, 7); c.fill(); c.restore(); } c.fillStyle = GOLD; c.beginPath(); c.arc(x, y, s * 0.2, 0, 7); c.fill(); };
    const n = Math.round((w - r) / (r * 1.05)), m = Math.round((h - r) / (r * 1.05));
    for (let i = 0; i <= n; i++) [r / 2, h - r / 2].forEach(y => bl(r / 2 + (w - r) * i / n, y, r * 0.38, '#f0dfba', d));
    for (let i = 1; i < m; i++) [r / 2, w - r / 2].forEach(x => bl(x, r / 2 + (h - r) * i / m, r * 0.38, '#f0dfba', d));
    const med = (s, f) => { c.fillStyle = f; c.beginPath(); for (let i = 0; i <= 64; i++) { const t = i / 64 * 2 * Math.PI, q = 1 + 0.09 * Math.cos(8 * t); c.lineTo(w / 2 + Math.sin(t) * w * s * q, h / 2 + Math.cos(t) * h * s * q); } c.fill(); };
    med(0.3, b); med(0.27, '#ecd9b2'); med(0.24, d); med(0.15, b); bl(w / 2, h / 2, h * 0.15, '#f0dfba', GOLD);
    [[0.2, 0.25], [0.8, 0.25], [0.2, 0.75], [0.8, 0.75]].forEach(([x, y]) => bl(w * x, h * y, h * 0.09, '#f0dfba', d));
    for (let i = 0; i < 70; i++) { const x = r * 1.4 + zufall() * (w - 2.8 * r), y = r * 1.4 + zufall() * (h - 2.8 * r); if (Math.hypot((x - w / 2) / w, (y - h / 2) / h) < 0.35) continue; c.fillStyle = i % 2 ? 'rgba(240,223,186,.75)' : d; c.beginPath(); c.arc(x, y, 3.2, 0, 7); c.fill(); }
    c.globalAlpha = 0.07; for (let y = 0; y < h; y += 2) { c.fillStyle = y % 4 ? '#000' : '#fff'; c.fillRect(0, y, w, 1); } c.globalAlpha = 1;
}
FELDER.orient_h = [600, 390, (c, w, h) => orient(c, w, h, '#8a2b2b', '#22324f', '#36608c')];
FELDER.orient_d = [440, 380, (c, w, h) => orient(c, w, h, '#b7687c', '#7a2545', '#e8c6c4')];
FELDER.laeufer = [416, 224, (c, w, h) => { c.fillStyle = BEERE; c.fillRect(0, 0, w, h); c.strokeStyle = GOLD; c.lineWidth = 6; c.strokeRect(12, 12, w - 24, h - 24); c.lineWidth = 2; c.strokeRect(24, 24, w - 48, h - 48); text(c, 'ГУМ', w / 2, h / 2, 88, 260, GOLD); c.globalAlpha = 0.08; for (let y = 0; y < h; y += 2) { c.fillStyle = y % 4 ? '#000' : '#fff'; c.fillRect(0, y, w, 1); } c.globalAlpha = 1; }];
// ---------------------------------------------------------------- Kleinkram
FELDER.uhr = [256, 256, (c) => {
    c.fillStyle = '#fbf6ea'; c.fillRect(0, 0, 256, 256); c.fillStyle = '#2f241c';
    [...'12,1,2,3,4,5,6,7,8,9,10,11'.split(',')].forEach((t, i) => text(c, t, 128 + Math.sin(i * Math.PI / 6) * 94, 128 - Math.cos(i * Math.PI / 6) * 94, 28, 50, '#2f241c'));
    c.strokeStyle = '#2f241c'; c.lineCap = 'round'; for (const [a, l, b] of [[-1.05, 52, 9], [1.05, 78, 6]]) { c.lineWidth = b; c.beginPath(); c.moveTo(128, 128); c.lineTo(128 + Math.sin(a) * l, 128 - Math.cos(a) * l); c.stroke(); }
    c.fillStyle = GOLD; c.beginPath(); c.arc(128, 128, 8, 0, 7); c.fill();
}];
[['MODA', 'МОДА', '#c8302a', '#f3d9cd'], ['STIL', 'СТИЛЬ', '#2b5fa8', '#d6e3f0'], ['GUM', 'ГУМ', BEERE, '#f0dcc8']].forEach(([id, t, f, g]) => { FELDER['heft_' + id] = [96, 128, (c, w, h) => { c.fillStyle = g; c.fillRect(0, 0, w, h); c.fillStyle = f; c.fillRect(0, 0, w, 34); c.beginPath(); c.moveTo(w * 0.36, 66); c.lineTo(w * 0.64, 66); c.lineTo(w * 0.8, h); c.lineTo(w * 0.2, h); c.fill(); c.fillStyle = '#e9bd9c'; c.beginPath(); c.arc(w / 2, 54, 11, 0, 7); c.fill(); text(c, t, w / 2, 18, 24, w - 10, '#fff'); }]; });
FELDER.schachtel = [160, 64, (c, w, h) => { c.fillStyle = '#f3e9d6'; c.fillRect(0, 0, w, h); c.fillStyle = BEERE; c.fillRect(0, 0, w, 9); c.fillRect(0, h - 9, w, 9); text(c, 'ГУМ', w / 2, h / 2 + 1, 30, 100, BEERE); }];
FELDER.tuete = [160, 208, (c, w, h) => { c.fillStyle = '#f6eddb'; c.fillRect(0, 0, w, h); c.fillStyle = BEERE; c.fillRect(0, h - 34, w, 34); c.strokeStyle = GOLD; c.lineWidth = 3; c.strokeRect(14, 18, w - 28, h - 70); text(c, 'ГУМ', w / 2, 84, 50, 120, BEERE); text(c, 'МОСКВА', w / 2, 126, 18, 110, BEERE); }];
FELDER.monitor = [160, 100, (c) => { c.fillStyle = '#10243a'; c.fillRect(0, 0, 160, 100); c.fillStyle = '#6fd3ff'; [60, 84, 48, 70].forEach((b, i) => c.fillRect(12, 14 + i * 13, b, 5)); text(c, '2 450 ₽', 105, 82, 20, 90, '#ffd24a'); }];
FELDER.terminal = [64, 96, (c) => { c.fillStyle = '#26282c'; c.fillRect(0, 0, 64, 96); c.fillStyle = '#7fe0a8'; c.fillRect(8, 8, 48, 26); c.fillStyle = '#d9dadd'; for (let r = 0; r < 4; r++) for (let q = 0; q < 3; q++) c.fillRect(9 + q * 17, 42 + r * 12, 12, 8); }];
FELDER.massband = [600, 28, (c, w, h) => { c.fillStyle = '#f2c230'; c.fillRect(0, 0, w, h); c.fillStyle = '#2a2a2a'; for (let i = 0; i < 50; i++) { c.fillRect(i * 12, 0, 1.5, i % 5 ? 8 : 14); if (i % 5 === 0) text(c, String(i * 2), i * 12 + 10, 20, 12, 20, '#2a2a2a', 700, 'Arial'); } }];
FELDER.naeh = [200, 50, (c, w, h) => { c.fillStyle = '#26272b'; c.fillRect(0, 0, w, h); text(c, 'ПОДОЛЬСК', w / 2, 20, 26, 180, GOLD); c.strokeStyle = GOLD; c.lineWidth = 2; c.beginPath(); for (let x = 14; x < w - 14; x += 3) c.lineTo(x, 40 + Math.sin(x / 6) * 4); c.stroke(); }];
