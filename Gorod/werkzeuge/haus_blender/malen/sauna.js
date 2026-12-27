const GROESSE = 1024;
function brandmal(c, w, h, zeilen, groesse) {
    voll(c, w, h, '#d9b07a'); const r = zufall(9); for (let i = 0; i < 40; i++) strich(c, 'rgba(120,75,35,.22)', 1.5, [[0, r() * h], [w, r() * h * 1.0]]);
    c.strokeStyle = '#6a3d1c'; c.lineWidth = 6; c.strokeRect(9, 9, w - 18, h - 18);
    zeilen.forEach(([t, y, q = 1]) => schrift(c, t, w / 2, y, groesse * q, '#5a2d10', { max: w - 40 }));
}
const FELDER = {
    spruch: [420, 120, (c, w, h) => brandmal(c, w, h, [['С лёгким па́ром!', 62]], 48)],
    pravila: [300, 380, (c, w, h) => brandmal(c, w, h, [['ПРА́ВИЛА БА́НИ', 46, 1.15], ['1. Сними́ ча́сы.', 108], ['2. Наде́нь ша́пку.', 152], ['3. Сиди́ 10 мину́т.', 196], ['4. Пото́м — в во́ду!', 240], ['5. Пей чай.', 284], ['6. Не спо́рь с де́дом.', 336]], 28)],
    termometr: [200, 200, (c, w, h) => { voll(c, w, h, '#f4ead2'); for (let i = 0; i <= 12; i++) { const a = Math.PI * (0.75 + i * 0.125), x = w / 2, y = h / 2; strich(c, i >= 8 ? '#b23a34' : '#4a3520', 4, [[x + Math.cos(a) * 80, y + Math.sin(a) * 80], [x + Math.cos(a) * 92, y + Math.sin(a) * 92]]); if (i % 2 === 0) schrift(c, String(i * 10), x + Math.cos(a) * 60, y + Math.sin(a) * 60, 20, '#2a2118', { font: 'Arial' }); } const a = Math.PI * (0.75 + 9 * 0.125); strich(c, '#c0281e', 7, [[w / 2, h / 2], [w / 2 + Math.cos(a) * 68, h / 2 + Math.sin(a) * 68]]); kreis(c, w / 2, h / 2, 10, '#3a2a18'); schrift(c, '°C', w / 2, h * 0.76, 30, '#4a3520'); }],
    bild_banya: [320, 240, (c, w, h) => { verlauf(c, w, h * 0.65, '#20385a', '#d88a6a'); kreis(c, 260, 44, 18, '#fbeec2'); voll(c, w, 0, '#fff'); c.fillStyle = '#e9eef2'; c.fillRect(0, h * 0.68, w, h * 0.32); [40, 80, 270, 300].forEach((x, i) => tanne(c, x, h * 0.72, 90 + (i % 2) * 20, '#1e3b35')); c.fillStyle = '#7a4a26'; c.fillRect(105, 110, 120, 80); for (let y = 118; y < 190; y += 14) strich(c, '#4f2c14', 2, [[105, y], [225, y]]); form(c, '#eef2f4', [[90, 118], [240, 118], [165, 64]]); c.fillStyle = '#ffd37a'; c.fillRect(128, 134, 28, 26); c.fillStyle = '#5a321a'; c.fillRect(178, 134, 28, 56); c.fillStyle = '#6a3d22'; c.fillRect(196, 70, 16, 30); [[204, 54, 12], [216, 38, 16], [232, 22, 20]].forEach(([x, y, r]) => kreis(c, x, y, r, 'rgba(255,255,255,.75)')); }],
    matte: [260, 200, (c, w, h) => musterteppich(c, w, h, { grund: '#3f7a80', rand: '#2d4e55', hell: '#efe3c6', zier: '#d99a52', felder: 2 })],
    skala: [120, 40, (c, w, h) => { voll(c, w, h, '#e9ddc0'); schrift(c, 'ВЕСЫ́', w / 2, h / 2, 22, '#5a2d10'); }],
    kvas: [160, 90, (c, w, h) => { voll(c, w, h, '#f1dfa8'); c.strokeStyle = '#8a4a1a'; c.lineWidth = 4; c.strokeRect(5, 5, w - 10, h - 10); schrift(c, 'КВАС', w / 2, 40, 36, '#7a3a10'); schrift(c, 'дома́шний', w / 2, 70, 18, '#3a2a18'); }],
    med: [160, 70, (c, w, h) => { voll(c, w, h, '#f7eecb'); schrift(c, 'МЁД', w / 2, 36, 34, '#8a5a10'); }],
};
