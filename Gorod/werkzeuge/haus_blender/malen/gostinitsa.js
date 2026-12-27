const GROESSE = 2048;
const BLAU = '#16324f', GOLD = '#d9b46a', CREME = '#f6f1e4';
// Schneeeule: weißer Vogel mit gesprenkeltem Gefieder
function eule(c, x, y, r) {
    c.fillStyle = '#fdfdfb'; c.beginPath(); c.ellipse(x, y + r * 0.45, r * 0.82, r * 1.05, 0, 0, 7); c.fill();
    kreis(c, x, y - r * 0.45, r * 0.68, '#fdfdfb');
    [-1, 1].forEach(s => { kreis(c, x + s * r * 0.27, y - r * 0.5, r * 0.21, '#f2c230'); kreis(c, x + s * r * 0.27, y - r * 0.5, r * 0.1, '#14100c'); });
    form(c, '#3a3128', [[x - r * 0.08, y - r * 0.32], [x + r * 0.08, y - r * 0.32], [x, y - r * 0.12]]);
    c.fillStyle = '#7d766b'; for (let j = 0; j < 4; j++) for (let i = -2; i <= 2; i++) { c.beginPath(); c.ellipse(x + i * r * 0.27 + (j % 2) * r * 0.1, y + r * (0.2 + j * 0.3), r * 0.07, r * 0.03, 0, 0, 7); c.fill(); }
    strich(c, '#e0b23a', r * 0.1, [[x - r * 0.3, y + r * 1.45], [x - r * 0.3, y + r * 1.62]]); strich(c, '#e0b23a', r * 0.1, [[x + r * 0.3, y + r * 1.45], [x + r * 0.3, y + r * 1.62]]);
}
function flocke(c, x, y, r, f) { for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; strich(c, f, Math.max(1, r * 0.14), [[x, y], [x + Math.cos(a) * r, y + Math.sin(a) * r]]); } }
function uhr(c, w, h, std, min) {
    voll(c, w, h, '#b98f4a'); const x = w / 2, y = h / 2, r = w / 2 - 8; kreis(c, x, y, r, '#fbfaf5');
    for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; strich(c, '#222', i % 3 ? 4 : 8, [[x + Math.sin(a) * r * 0.82, y - Math.cos(a) * r * 0.82], [x + Math.sin(a) * r * 0.93, y - Math.cos(a) * r * 0.93]]); }
    for (let i = 3; i <= 12; i += 3) { const a = i * Math.PI / 6; schrift(c, String(i), x + Math.sin(a) * r * 0.64, y - Math.cos(a) * r * 0.64, 30, '#222', { font: 'Arial' }); }
    const am = min * Math.PI / 30, as = (std % 12 + min / 60) * Math.PI / 6;
    strich(c, '#111', 10, [[x, y], [x + Math.sin(as) * r * 0.48, y - Math.cos(as) * r * 0.48]]); strich(c, '#111', 6, [[x, y], [x + Math.sin(am) * r * 0.76, y - Math.cos(am) * r * 0.76]]); kreis(c, x, y, 8, '#a8322a');
}
function schild(t, px = 58) { return (c, w, h) => { voll(c, w, h, BLAU); c.strokeStyle = GOLD; c.lineWidth = 6; c.strokeRect(7, 7, w - 14, h - 14); schrift(c, t, w / 2, h / 2 + 3, px, '#f3e4bc', { max: w - 34 }); }; }
const FELDER = {
    nadpis: [960, 260, (c, w, h) => { voll(c, w, h, BLAU); c.strokeStyle = GOLD; c.lineWidth = 8; c.strokeRect(10, 10, w - 20, h - 20); eule(c, 126, 118, 70); schrift(c, 'ГОСТИНИЦА', w / 2 + 90, 70, 58, GOLD); schrift(c, '«Снежная сова»', w / 2 + 90, 166, 94, '#f7edd0', { max: w - 290 }); [[880, 46, 16], [920, 200, 11], [260, 222, 10]].forEach(f => flocke(c, f[0], f[1], f[2], '#cfe4f5')); }],
    sova: [440, 560, (c, w, h) => { verlauf(c, w, h, '#1b2c4e', '#4a6d96'); kreis(c, 330, 110, 56, '#f4f0d8'); const z = zufall(7); for (let i = 0; i < 90; i++) kreis(c, z() * w, z() * h * 0.8, 1 + z() * 3, 'rgba(255,255,255,.85)'); form(c, '#e8f0f8', [[0, 470], [110, 430], [260, 468], [440, 420], [440, 560], [0, 560]]); [[50, 470, 210], [390, 455, 240]].forEach(t => tanne(c, t[0], t[1], t[2], '#24443a')); strich(c, '#5a3f2a', 18, [[60, 412], [380, 396]]); eule(c, 215, 270, 88); }],
    winter: [640, 420, (c, w, h) => { verlauf(c, w, h, '#9fc0dd', '#f1e3d4'); c.fillStyle = '#f4f7fb'; c.fillRect(0, 290, w, 130); c.fillStyle = '#9b3a30'; c.fillRect(0, 232, w, 68); for (let x = 8; x < w; x += 34) c.fillRect(x, 216, 18, 18); [[150, 150], [470, 120]].forEach(([x, y]) => { c.fillStyle = '#a8463a'; c.fillRect(x - 28, y, 56, 232 - y); form(c, '#2f6a52', [[x - 34, y], [x + 34, y], [x, y - 80]]); kreis(c, x, y - 86, 7, GOLD); }); [[250, 190], [310, 160], [368, 188]].forEach(([x, y]) => { c.fillStyle = '#f1ece0'; c.fillRect(x - 20, y, 40, 232 - y); c.fillStyle = GOLD; c.beginPath(); c.ellipse(x, y - 14, 22, 24, 0, 0, 7); c.fill(); form(c, GOLD, [[x - 8, y - 30], [x + 8, y - 30], [x, y - 52]]); }); [60, 590].forEach(x => tanne(c, x, 360, 150)); const z = zufall(3); for (let i = 0; i < 120; i++) kreis(c, z() * w, z() * h, 1 + z() * 2.4, '#fff'); }],
    uhr_moskva: [240, 240, (c, w, h) => uhr(c, w, h, 14, 10)],
    uhr_berlin: [240, 240, (c, w, h) => uhr(c, w, h, 12, 10)],
    uhr_london: [240, 240, (c, w, h) => uhr(c, w, h, 11, 10)],
    uhr_tokio: [240, 240, (c, w, h) => uhr(c, w, h, 20, 10)],
    s_moskva: [300, 70, schild('МОСКВА', 40)],
    s_berlin: [300, 70, schild('БЕРЛИН', 40)],
    s_london: [300, 70, schild('ЛОНДОН', 40)],
    s_tokio: [300, 70, schild('ТОКИО', 40)],
    s_reg: [520, 110, schild('РЕГИСТРАЦИЯ', 60)],
    s_konserzh: [420, 100, schild('КОНСЬЕРЖ', 56)],
    s_kamera: [520, 100, schild('КАМЕРА ХРАНЕНИЯ', 48)],
    s_lift: [240, 90, schild('ЛИФТ', 56)],
    s_zavtrak: [620, 100, schild('РЕСТОРАН · ЗАВТРАК', 44)],
    anzeige: [200, 90, (c, w, h) => { voll(c, w, h, '#14171c'); schrift(c, '▲ 3', w / 2, h / 2 + 4, 62, '#ff9b3a', { font: 'Arial' }); }],
    tarif: [520, 640, (c, w, h) => { voll(c, w, h, CREME); c.fillStyle = BLAU; c.fillRect(0, 0, w, 96); schrift(c, 'Цены за ночь', w / 2, 50, 48, '#f3e4bc'); const z = [['Одноместный', '4 500 ₽'], ['Двухместный', '6 200 ₽'], ['Люкс', '11 000 ₽']]; z.forEach((r, i) => { const y = 160 + i * 74; schrift(c, r[0], 30, y, 38, '#24282e', { mitte: false }); schrift(c, r[1], w - 160, y, 38, '#24282e', { mitte: false }); strich(c, '#c9bfa6', 2, [[30, y + 36], [w - 30, y + 36]]); }); ['Завтрак: 7:00–10:30', 'Заезд с 14:00', 'Выезд до 12:00', 'Wi-Fi: SOVA-GOST'].forEach((t, i) => schrift(c, t, w / 2, 410 + i * 58, 36, i === 3 ? '#8a3b2f' : '#24282e')); }],
    anketa: [240, 320, (c, w, h) => { voll(c, w, h, '#fbfaf4'); schrift(c, 'АНКЕТА', w / 2, 34, 36, BLAU); ['Фамилия', 'Имя', 'Адрес', 'Паспорт', 'Дата'].forEach((t, i) => { const y = 82 + i * 40; schrift(c, t, 18, y, 19, '#3a3f48', { mitte: false }); strich(c, '#8a8f98', 2, [[112, y + 8], [222, y + 8]]); }); schrift(c, 'Подпись', 18, 290, 19, '#3a3f48', { mitte: false }); strich(c, '#2a3f8a', 3, [[120, 296], [140, 278], [152, 298], [170, 282], [214, 290]]); }],
    pasport: [160, 220, (c, w, h) => { voll(c, w, h, '#6d1f28'); schrift(c, 'ПАСПОРТ', w / 2, 40, 28, GOLD); kreis(c, w / 2, 116, 36, GOLD); kreis(c, w / 2, 116, 28, '#6d1f28'); eule(c, w / 2, 112, 15); schrift(c, 'PASS', w / 2, 188, 26, GOLD); }],
    klyuchkarte: [220, 140, (c, w, h) => { verlauf(c, w, h, '#1d4466', '#10283f'); eule(c, 42, 56, 24); schrift(c, 'Снежная сова', 138, 50, 22, '#f3e4bc', { max: 140 }); schrift(c, '305', 138, 100, 50, '#fff', { font: 'Arial' }); }],
    zeitung: [240, 320, (c, w, h) => { voll(c, w, h, '#ece8dc'); schrift(c, 'НОВОСТИ', w / 2, 32, 40, '#1b1b1b'); c.fillStyle = '#1b1b1b'; c.fillRect(12, 56, w - 24, 3); schrift(c, 'Снег в Москве', w / 2, 86, 27, '#1b1b1b'); c.fillStyle = '#8fa2b8'; c.fillRect(16, 108, 130, 90); c.fillStyle = '#6a6a66'; for (let i = 0; i < 9; i++) c.fillRect(156, 110 + i * 10, 68, 4); for (let i = 0; i < 10; i++) { c.fillRect(16, 212 + i * 10, 96, 4); c.fillRect(126, 212 + i * 10, 98, 4); } }],
    plan: [640, 480, (c, w, h) => { voll(c, w, h, '#f1ead6'); c.fillStyle = BLAU; c.fillRect(0, 0, w, 64); schrift(c, 'ПЛАН ГОРОДА', w / 2, 34, 38, '#f3e4bc'); strich(c, '#8fc0e0', 26, [[0, 400], [170, 340], [300, 380], [440, 320], [640, 350]]); [70, 130, 190].forEach(r => { c.strokeStyle = '#d0a84e'; c.lineWidth = 8; c.beginPath(); c.arc(320, 260, r, 0, 7); c.stroke(); }); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; strich(c, '#fff', 6, [[320, 260], [320 + Math.cos(a) * 200, 260 + Math.sin(a) * 180]]); } form(c, '#a8392e', [[290, 250], [350, 250], [320, 292]]); schrift(c, 'Кремль', 320, 234, 24, '#6a1f18'); kreis(c, 440, 170, 14, '#c4342c'); schrift(c, 'Мы здесь', 444, 140, 24, '#c4342c'); schrift(c, 'Большой театр', 196, 196, 22, '#2a2118'); kreis(c, 200, 216, 8, '#2a2118'); }],
    broschuere: [200, 280, (c, w, h) => { verlauf(c, w, h, '#b9433a', '#7a2420'); schrift(c, 'МОСКВА', w / 2, 48, 40, '#fff'); c.fillStyle = '#f1ece0'; c.fillRect(70, 130, 60, 90); c.fillStyle = GOLD; c.beginPath(); c.ellipse(100, 112, 30, 34, 0, 0, 7); c.fill(); form(c, GOLD, [[90, 86], [110, 86], [100, 60]]); schrift(c, 'экскурсии', w / 2, 250, 30, '#f3e4bc'); }],
    afisha: [380, 520, (c, w, h) => { voll(c, w, h, '#f2e8d2'); c.fillStyle = '#7c1f26'; c.fillRect(0, 0, w, 130); schrift(c, 'БОЛЬШОЙ', w / 2, 48, 52, '#f3d9a0'); schrift(c, 'ТЕАТР', w / 2, 100, 44, '#f3d9a0'); for (let i = 0; i < 6; i++) { c.fillStyle = '#d9c7a0'; c.fillRect(56 + i * 50, 190, 22, 150); } form(c, '#c9a86a', [[34, 190], [346, 190], [190, 140]]); c.fillStyle = '#c9a86a'; c.fillRect(34, 340, 312, 18); schrift(c, '«Лебединое озеро»', w / 2, 405, 36, '#2a2118', { max: w - 30 }); schrift(c, 'балет · 19:00', w / 2, 462, 32, '#7c1f26'); }],
    bildschirm: [320, 200, (c, w, h) => { voll(c, w, h, '#eef2f8'); c.fillStyle = BLAU; c.fillRect(0, 0, w, 30); schrift(c, 'Бронирование', 12, 16, 19, '#fff', { font: 'Arial', mitte: false }); [['303', '#8fc08a'], ['304', '#d98a80'], ['305', '#8fc08a'], ['501', '#d98a80'], ['502', '#d98a80'], ['503', '#8fc08a'], ['504', '#8fc08a'], ['505', '#d98a80']].forEach((z, i) => { const x = 14 + (i % 4) * 76, y = 44 + Math.floor(i / 4) * 72; c.fillStyle = z[1]; c.fillRect(x, y, 66, 60); schrift(c, z[0], x + 33, y + 31, 24, '#1c2430', { font: 'Arial' }); }); }],
    n_schl: [600, 440, (c, w, h) => { voll(c, w, h, '#5a3a24'); const nr = ['301', '302', '303', '304', '305', '401', '402', '403', '404', '405', '501', '502', '503', '504', '505']; nr.forEach((t, i) => { const x = (i % 5) * 120, y = Math.floor(i / 5) * 146; c.fillStyle = '#2b1a10'; c.fillRect(x + 8, y + 8, 104, 100); c.fillStyle = GOLD; c.fillRect(x + 26, y + 114, 68, 28); schrift(c, t, x + 60, y + 129, 24, '#2b1a10', { font: 'Arial' }); }); }],
    teppich: [400, 900, (c, w, h) => musterteppich(c, w, h, { grund: '#7e2a32', rand: '#16324f', hell: '#e8d5a4', zier: '#c99a46', felder: 1 })],
    teppich2: [700, 500, (c, w, h) => musterteppich(c, w, h, { grund: '#1d4466', rand: '#0f2438', hell: '#e8dcc0', zier: '#b8863f', felder: 3 })],
    s_admin: [380, 100, schild('АДМИНИСТРАТОР', 40)],
    wifi: [240, 160, (c, w, h) => { voll(c, w, h, '#fff'); [56, 36, 16].forEach(r => { c.strokeStyle = BLAU; c.lineWidth = 9; c.beginPath(); c.arc(w / 2, 82, r, Math.PI * 1.22, Math.PI * 1.78); c.stroke(); }); kreis(c, w / 2, 84, 8, BLAU); schrift(c, 'Бесплатный Wi-Fi', w / 2, 126, 26, BLAU, { font: 'Arial', max: w - 16 }); }],
};
// Große Bilder verkleinern, damit alles auf die Tafel passt
for (const [n, f] of [['nadpis', 0.8], ['sova', 0.75], ['winter', 0.7], ['plan', 0.75], ['tarif', 0.7], ['n_schl', 0.75], ['teppich', 0.7], ['teppich2', 0.65], ['afisha', 0.7]]) {
    const [w, h, mal] = FELDER[n];
    FELDER[n] = [Math.round(w * f), Math.round(h * f), c => { c.save(); c.scale(f, f); mal(c, w, h); c.restore(); }];
}
