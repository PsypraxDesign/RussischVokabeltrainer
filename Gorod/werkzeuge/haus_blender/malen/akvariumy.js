const GROESSE = 1024;
const AR = { font: 'Arial' };
function karte(c, w, h, t, u) { voll(c, w, h, '#10273a'); c.strokeStyle = '#7fd0f0'; c.lineWidth = 4; c.strokeRect(3, 3, w - 6, h - 6); schrift(c, t, w / 2, h * 0.36, 30, '#eaf8ff', { font: 'Arial', max: w - 14 }); schrift(c, u, w / 2, h * 0.74, 22, '#9fdcf5', { font: 'Arial', max: w - 14 }); }
function fisch(c, x, y, l, f) { c.fillStyle = f; c.beginPath(); c.ellipse(x, y, l, l * 0.55, 0, 0, 7); c.fill(); form(c, f, [[x - l * 0.8, y], [x - l * 1.6, y - l * 0.6], [x - l * 1.6, y + l * 0.6]]); kreis(c, x + l * 0.5, y - l * 0.12, l * 0.1, '#111'); }
const FELDER = {
    vyveska: [640, 110, (c, w, h) => { verlauf(c, w, h, '#1d5f86', '#0c2c48'); schrift(c, 'АКВАРИ́УМНЫЙ ОТДЕ́Л', w / 2, h / 2, 52, '#eaf8ff', { font: 'Arial', max: w - 40 }); }],
    k_presn: [240, 90, (c, w, h) => karte(c, w, h, 'Пре́сная вода́', '24–26 °C')],
    k_zolot: [240, 90, (c, w, h) => karte(c, w, h, 'Золоты́е ры́бки', 'нужна́ больша́я вода́')],
    k_more: [240, 90, (c, w, h) => karte(c, w, h, 'Морска́я вода́', 'солёная')],
    k_krev: [240, 90, (c, w, h) => karte(c, w, h, 'Креве́тки', 'лю́бят расте́ния')],
    plakat: [300, 380, (c, w, h) => { voll(c, w, h, '#eef6f4'); schrift(c, 'ПЕ́РВЫЙ АКВАРИ́УМ', w / 2, 40, 28, '#0c3c5c', { font: 'Arial', max: w - 16 }); ['1. Гра́вий', '2. Расте́ния', '3. Вода́ и фильтр', '4. Ждать 3–4 неде́ли', '5. Ры́бки'].forEach((t, i) => { voll(c, 0, 0, '#000'); schrift(c, t, w / 2, 100 + i * 54, 28, i === 3 ? '#b23a34' : '#1b2b36', { font: 'Arial', max: w - 16 }); }); fisch(c, w / 2 + 20, 352, 22, '#ef8a2c'); }],
    kartina: [360, 240, (c, w, h) => { verlauf(c, w, h, '#2e86b8', '#0e3a5e'); c.fillStyle = '#d8b878'; c.fillRect(0, h * 0.86, w, h * 0.14); [40, 70, 300, 330].forEach((x, i) => strich(c, '#3f9a58', 9, [[x, h * 0.9], [x + 14, h * 0.62], [x - 6, h * 0.4 + i * 8]])); fisch(c, 190, 100, 40, '#f4b32c'); fisch(c, 110, 165, 20, '#e8603c'); fisch(c, 270, 60, 16, '#7fe0f0'); [[240, 110, 6], [250, 80, 9], [236, 46, 5]].forEach(([x, y, r]) => kreis(c, x, y, r, 'rgba(255,255,255,.55)')); }],
    kalendar: [220, 260, (c, w, h) => { voll(c, w, h, '#fbfaf4'); voll(c, 0, 0, '#000'); c.fillStyle = '#1d5f86'; c.fillRect(0, 0, w, 56); schrift(c, 'ЗАПУ́СК', w / 2, 28, 30, '#fff', { font: 'Arial' }); for (let i = 0; i < 28; i++) { const x = 14 + (i % 7) * 28, y = 76 + Math.floor(i / 7) * 44; c.strokeStyle = '#999'; c.lineWidth = 1; c.strokeRect(x, y, 24, 34); if (i < 17) strich(c, '#b23a34', 3, [[x + 4, y + 6], [x + 20, y + 28]]); } }],
    korm_ryb: [120, 140, (c, w, h) => { voll(c, w, h, '#e0a026'); schrift(c, 'КОРМ', w / 2, 32, 32, '#fff', AR); schrift(c, 'для рыб', w / 2, 118, 24, '#fff', AR); fisch(c, w / 2 + 10, 76, 22, '#fff'); }],
    cifer: [160, 160, (c, w, h) => { voll(c, w, h, '#eef2f4'); kreis(c, 80, 80, 74, '#fff'); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; strich(c, '#222', 4, [[80 + Math.sin(a) * 58, 80 - Math.cos(a) * 58], [80 + Math.sin(a) * 68, 80 - Math.cos(a) * 68]]); } strich(c, '#222', 8, [[80, 80], [110, 62]]); strich(c, '#222', 5, [[80, 80], [80, 24]]); }],
};
