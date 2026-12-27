const GROESSE = 2048;
const BLAU = '#16324f', GOLD = '#d9b46a', CREME = '#f6f1e4';
function eule(c, x, y, r) {
    c.fillStyle = '#fdfdfb'; c.beginPath(); c.ellipse(x, y + r * 0.45, r * 0.82, r * 1.05, 0, 0, 7); c.fill(); kreis(c, x, y - r * 0.45, r * 0.68, '#fdfdfb');
    [-1, 1].forEach(s => { kreis(c, x + s * r * 0.27, y - r * 0.5, r * 0.21, '#f2c230'); kreis(c, x + s * r * 0.27, y - r * 0.5, r * 0.1, '#14100c'); });
    form(c, '#3a3128', [[x - r * 0.08, y - r * 0.32], [x + r * 0.08, y - r * 0.32], [x, y - r * 0.12]]);
}
function zwiebel(c, x, y, r) { c.fillStyle = GOLD; c.beginPath(); c.ellipse(x, y, r, r * 1.05, 0, 0, 7); c.fill(); form(c, GOLD, [[x - r * 0.4, y - r * 0.85], [x + r * 0.4, y - r * 0.85], [x, y - r * 1.9]]); strich(c, GOLD, 3, [[x, y - r * 1.9], [x, y - r * 2.5]]); strich(c, GOLD, 3, [[x - 5, y - r * 2.25], [x + 5, y - r * 2.25]]); }
function turm(c, x, fuss, b, h, stern = false) {
    c.fillStyle = '#a2392d'; c.fillRect(x - b / 2, fuss - h, b, h); c.fillStyle = '#e9ddc6'; c.fillRect(x - b / 2 - 4, fuss - h - 8, b + 8, 8); c.fillRect(x - b * 0.32, fuss - h * 0.62, b * 0.64, 6);
    c.fillStyle = '#a2392d'; c.fillRect(x - b * 0.32, fuss - h - 46, b * 0.64, 40); kreis(c, x, fuss - h - 26, b * 0.19, '#14100c'); kreis(c, x, fuss - h - 26, b * 0.15, GOLD);
    form(c, '#2f6a52', [[x - b * 0.42, fuss - h - 44], [x + b * 0.42, fuss - h - 44], [x, fuss - h - 130]]);
    if (stern) { const y = fuss - h - 142; c.fillStyle = '#e8402f'; c.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? 6 : 15; c[i ? 'lineTo' : 'moveTo'](x + Math.cos(a) * r, y + Math.sin(a) * r); } c.closePath(); c.fill(); }
    else strich(c, GOLD, 4, [[x, fuss - h - 130], [x, fuss - h - 148]]);
}
function blick(c, w, h) {
    verlauf(c, w, h, '#27406e', '#7a7fa8', '#f0b48c'); const z = zufall(5); for (let i = 0; i < 50; i++) kreis(c, z() * w, z() * h * 0.35, 1 + z() * 1.6, 'rgba(255,255,255,.8)');
    const fuss = h * 0.76;
    c.fillStyle = '#e8e2d2'; c.fillRect(380, fuss - 190, 34, 190); zwiebel(c, 397, fuss - 205, 24);
    [[235, 110], [285, 140], [330, 105], [480, 120], [525, 95]].forEach(([x, hh]) => { c.fillStyle = '#f1ebdc'; c.fillRect(x - 20, fuss - hh, 40, hh); zwiebel(c, x, fuss - hh - 14, 19); });
    c.fillStyle = '#e0c25e'; c.fillRect(540, fuss - 110, 140, 60);
    c.fillStyle = '#94322a'; c.fillRect(0, fuss - 62, w, 62); for (let x = 6; x < w; x += 24) c.fillRect(x, fuss - 76, 13, 16);
    turm(c, 110, fuss, 64, 138, true); turm(c, 640, fuss, 56, 108); turm(c, 735, fuss, 46, 78); turm(c, 30, fuss, 40, 70);
    c.fillStyle = '#1f3a5c'; c.fillRect(0, fuss, w, h - fuss); for (let i = 0; i < 60; i++) { const x = z() * w, y = fuss + 6 + z() * (h - fuss - 36); strich(c, 'rgba(255,205,140,.55)', 2, [[x, y], [x + 8 + z() * 22, y]]); }
    c.fillStyle = '#dfe6ee'; c.fillRect(0, h - 26, w, 26); for (let x = 40; x < w; x += 95) { strich(c, '#1b222c', 4, [[x, h - 14], [x, h - 62]]); kreis(c, x, h - 66, 8, '#ffd98a'); }
}
function zettel(titel, zeilen, fuss) { return (c, w, h) => { voll(c, w, h, '#fbfaf4'); c.fillStyle = BLAU; c.fillRect(0, 0, w, h * 0.17); schrift(c, titel, w / 2, h * 0.09, w * 0.11, '#f3e4bc', { max: w - 14 }); zeilen.forEach((t, i) => schrift(c, t, w / 2, h * (0.29 + i * 0.12), w * 0.085, '#24282e', { max: w - 16 })); if (fuss) schrift(c, fuss, w / 2, h * 0.92, w * 0.08, '#8a3b2f', { max: w - 16 }); }; }
const FELDER = {
    blick: [760, 640, blick],
    bild: [520, 330, (c, w, h) => { verlauf(c, w, h, '#1b2c4e', '#5a7da6'); kreis(c, 420, 72, 36, '#f4f0d8'); form(c, '#e8f0f8', [[0, 270], [140, 230], [300, 262], [520, 220], [520, 330], [0, 330]]); [[60, 272, 150], [120, 260, 110], [450, 262, 160], [380, 270, 100]].forEach(t => tanne(c, t[0], t[1], t[2], '#24443a')); eule(c, 260, 160, 52); strich(c, '#5a3f2a', 10, [[190, 244], [340, 236]]); const z = zufall(9); for (let i = 0; i < 70; i++) kreis(c, z() * w, z() * h, 1 + z() * 2, '#fff'); }],
    schild: [180, 380, (c, w, h) => { voll(c, w, h, '#a3282f'); c.fillStyle = '#f6f1e4'; kreis(c, w / 2, 52, 30, '#f6f1e4'); schrift(c, 'НЕ', w / 2, 140, 52, '#fff'); schrift(c, 'БЕСПОКОИТЬ!', w / 2, 200, 28, '#fff', { max: w - 14 }); eule(c, w / 2, 280, 34); }],
    tv: [480, 280, (c, w, h) => { verlauf(c, w, h, '#2a4a7c', '#16263f'); schrift(c, 'Добро пожаловать!', w / 2, 80, 44, '#fff', { font: 'Arial', max: w - 30 }); schrift(c, 'Гостиница «Снежная сова»', w / 2, 140, 28, '#f3e4bc', { max: w - 30 }); eule(c, w / 2, 205, 34); }],
    service: [260, 340, zettel('Услуги', ['Завтрак 7:00–10:30', 'Обслуживание', 'в номерах: 100', 'Горничная: 102', 'Администратор: 0', 'Wi-Fi: SOVA-GOST'], 'Приятного отдыха!')],
    minibar: [260, 340, zettel('Мини-бар', ['Вода — 150 ₽', 'Сок — 200 ₽', 'Лимонад — 180 ₽', 'Шоколад — 250 ₽', 'Орехи — 300 ₽'], 'Оплата при выезде')],
    plan: [220, 280, zettel('План эвакуации', ['этаж 3', 'вы здесь: 305', 'лестница →', 'не пользуйтесь', 'лифтом'], '101 — пожарные')],
    konditsioner: [220, 60, (c, w, h) => { voll(c, w, h, '#f4f4f1'); schrift(c, '22 °C', w - 56, h / 2 + 2, 28, '#2f8a55', { font: 'Arial' }); strich(c, '#c9ced4', 3, [[14, 22], [110, 22]]); strich(c, '#c9ced4', 3, [[14, 38], [110, 38]]); }],
    teppich: [520, 340, (c, w, h) => musterteppich(c, w, h, { grund: '#c9b59a', rand: '#1d4466', hell: '#f1e8d2', zier: '#9a3f36', felder: 3 })],
    tuer: [200, 100, (c, w, h) => { voll(c, w, h, GOLD); c.strokeStyle = BLAU; c.lineWidth = 6; c.strokeRect(6, 6, w - 12, h - 12); schrift(c, '305', w / 2, h / 2 + 3, 62, BLAU); }],
};
