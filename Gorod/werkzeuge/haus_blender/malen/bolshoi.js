// Maltafel Bolschoi-Foyer: Schilder, Plakate, Preistafel, Programmheft, Garderobenmarken, Läufer, Uhr.
const GROESSE = 2048;
const GOLD = '#d9ac4e', HELL = '#f6dfa0', ROT = '#7d141c', CREME = '#f5ecd6';

function schild(t, px, grund = '#4a0c12') { return (c, w, h) => { voll(c, w, h, grund); c.strokeStyle = GOLD; c.lineWidth = 5; c.strokeRect(5, 5, w - 10, h - 10); schrift(c, t, w / 2, h / 2 + 3, px, HELL, { max: w - 26 }); }; }
function rahmen(c, w, h) { c.strokeStyle = GOLD; c.lineWidth = 8; c.strokeRect(10, 10, w - 20, h - 20); c.lineWidth = 2; c.strokeRect(22, 22, w - 44, h - 44); }
function plakat(art, titel, zeile, grund, bild) { return (c, w, h) => { voll(c, w, h, grund); bild(c, w, h); rahmen(c, w, h); schrift(c, 'БОЛЬШОЙ ТЕАТР', w / 2, 46, 24, HELL, { max: w - 40 }); schrift(c, art, w / 2, 84, 20, HELL); schrift(c, titel, w / 2, h - 90, 36, '#fff6de', { max: w - 40 }); schrift(c, zeile, w / 2, h - 44, 19, HELL, { max: w - 40 }); }; }
const schwan = (c, w, h) => { const x = w / 2, y = h * 0.52; kreis(c, x + 60, y - 100, 34, '#f4efd8'); c.fillStyle = '#f8f8f6'; c.beginPath(); c.ellipse(x, y, 74, 36, 0, 0, 7); c.fill(); form(c, '#f8f8f6', [[x - 66, y - 4], [x - 112, y - 42], [x - 40, y - 30]]); strich(c, '#f8f8f6', 15, [[x + 50, y - 8], [x + 78, y - 40], [x + 46, y - 66], [x + 72, y - 86]]); kreis(c, x + 76, y - 88, 13, '#f8f8f6'); form(c, '#e8892c', [[x + 86, y - 92], [x + 108, y - 80], [x + 84, y - 80]]); [42, 62, 84].forEach((d, i) => strich(c, 'rgba(255,255,255,.5)', 3, [[x - 90 + i * 18, y + d], [x + 90 - i * 18, y + d]])); };
const nuss = (c, w, h) => { const x = w / 2, y = h * 0.5; c.fillStyle = '#b02a2e'; c.fillRect(x - 38, y - 30, 76, 100); c.fillStyle = '#eec3a2'; c.fillRect(x - 30, y - 92, 60, 62); c.fillStyle = '#1a1a24'; c.fillRect(x - 36, y - 138, 72, 48); c.fillStyle = GOLD; c.fillRect(x - 36, y - 100, 72, 10); c.fillRect(x - 6, y - 30, 12, 100); [-14, 14].forEach(d => kreis(c, x + d, y - 68, 6, '#20160f')); c.fillStyle = '#f4f0e6'; c.fillRect(x - 24, y - 50, 48, 18); [-22, 22].forEach(d => { c.fillStyle = '#22365a'; c.fillRect(x + d - 12, y + 70, 24, 70); }); };
const krone = (c, w, h) => { const x = w / 2, y = h * 0.5; form(c, GOLD, [[x - 90, y + 40], [x - 100, y - 50], [x - 50, y - 6], [x - 26, y - 80], [x, y - 20], [x + 26, y - 80], [x + 50, y - 6], [x + 100, y - 50], [x + 90, y + 40]]); c.fillStyle = '#6a4424'; c.fillRect(x - 96, y + 40, 192, 24); [[-60, '#3f6fa4'], [0, '#b8473f'], [60, '#4f8a5c']].forEach(([d, f]) => kreis(c, x + d, y + 18, 12, f)); strich(c, GOLD, 8, [[x, y - 84], [x, y - 122]]); strich(c, GOLD, 8, [[x - 14, y - 108], [x + 14, y - 108]]); };
function uhr(c, w, h) { voll(c, w, h, '#b98f4a'); const x = w / 2, y = h / 2, r = w / 2 - 8; kreis(c, x, y, r, '#fbfaf5'); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; strich(c, '#222', i % 3 ? 4 : 8, [[x + Math.sin(a) * r * 0.82, y - Math.cos(a) * r * 0.82], [x + Math.sin(a) * r * 0.93, y - Math.cos(a) * r * 0.93]]); } const am = 45 * Math.PI / 30, as = (6 + 45 / 60) * Math.PI / 6; strich(c, '#111', 10, [[x, y], [x + Math.sin(as) * r * 0.48, y - Math.cos(as) * r * 0.48]]); strich(c, '#111', 6, [[x, y], [x + Math.sin(am) * r * 0.76, y - Math.cos(am) * r * 0.76]]); kreis(c, x, y, 8, '#a8322a'); }
const FELDER = {
    s_kassa: [320, 90, schild('КАССА', 56)],
    s_garderob: [420, 90, schild('ГАРДЕРОБ', 56)],
    s_bufet: [320, 90, schild('БУФЕТ', 56)],
    s_parter: [320, 80, schild('ПАРТЕР', 46)],
    s_balkon: [320, 80, schild('БАЛКОН · ЛОЖИ', 36)],
    s_vykhod: [240, 80, schild('ВЫХОД', 48, '#1d6b3a')],
    s_bolshoi: [760, 100, schild('БОЛЬШОЙ ТЕАТР', 66)],
    s_prog: [320, 70, schild('ПРОГРАММКИ', 36)],
    afisha1: [300, 440, plakat('балет', 'Лебединое озеро', 'музыка Чайковского', '#1d3a66', schwan)],
    afisha2: [300, 440, plakat('балет', 'Щелкунчик', 'музыка Чайковского', '#3d1f4e', nuss)],
    afisha3: [300, 440, plakat('опера', 'Борис Годунов', 'музыка Мусоргского', '#5e1a14', krone)],
    preise: [420, 520, (c, w, h) => { voll(c, w, h, CREME); c.fillStyle = ROT; c.fillRect(0, 0, w, 90); schrift(c, 'БИЛЕТЫ', w / 2, 48, 46, HELL); [['Партер', '6 000 ₽'], ['Ложа', '4 500 ₽'], ['1-й ярус', '3 000 ₽'], ['Балкон', '1 200 ₽']].forEach((r, i) => { const y = 140 + i * 76; schrift(c, r[0], 28, y, 36, '#2a2118', { mitte: false }); schrift(c, r[1], w - 150, y, 36, '#2a2118', { mitte: false }); strich(c, '#c9b98f', 2, [[28, y + 36], [w - 28, y + 36]]); }); schrift(c, 'Начало в 19:00', w / 2, 470, 30, ROT); }],
    bufetkarte: [360, 420, (c, w, h) => { voll(c, w, h, '#1f2a24'); rahmen(c, w, h); schrift(c, 'Буфет', w / 2, 58, 44, HELL); [['Чай', '150 ₽'], ['Кофе', '250 ₽'], ['Сок', '200 ₽'], ['Бутерброд', '350 ₽'], ['Пирожное', '300 ₽'], ['Шампанское', '600 ₽']].forEach((r, i) => { const y = 122 + i * 46; schrift(c, r[0], 34, y, 28, '#f3ead6', { mitte: false }); schrift(c, r[1], w - 108, y, 28, '#f3ead6', { mitte: false }); }); }],
    programm: [220, 300, (c, w, h) => { voll(c, w, h, ROT); c.strokeStyle = GOLD; c.lineWidth = 6; c.strokeRect(10, 10, w - 20, h - 20); schrift(c, 'БОЛЬШОЙ ТЕАТР', w / 2, 46, 24, HELL, { max: w - 30 }); schrift(c, 'Лебединое', w / 2, 130, 36, '#fff6de', { max: w - 30 }); schrift(c, 'озеро', w / 2, 172, 36, '#fff6de'); schrift(c, 'программа', w / 2, 266, 19, HELL); }],
    bilet: [260, 120, (c, w, h) => { voll(c, w, h, CREME); c.strokeStyle = ROT; c.lineWidth = 5; c.strokeRect(5, 5, w - 10, h - 10); schrift(c, 'БИЛЕТ', w / 2, 32, 30, ROT); schrift(c, 'партер · ряд 5 · место 3', w / 2, 72, 18, '#2a2118', { max: w - 24 }); schrift(c, '19:00', w / 2, 100, 20, '#2a2118'); }],
    nummer: [90, 90, (c, w, h) => { voll(c, w, h, '#b98f4a'); kreis(c, w / 2, h / 2, w * 0.42, '#f3d890'); schrift(c, '37', w / 2, h / 2 + 3, 44, '#3a2410'); }],
    uhr: [240, 240, uhr],
    laeufer: [160, 768, (c, w, h) => { voll(c, w, h, '#5e0d15'); c.fillStyle = GOLD; c.fillRect(10, 0, 7, h); c.fillRect(w - 17, 0, 7, h); c.fillStyle = '#93202a'; c.fillRect(24, 0, w - 48, h); for (let y = 32; y < h; y += 64) { form(c, '#b5862f', [[w / 2 - 22, y], [w / 2, y - 24], [w / 2 + 22, y], [w / 2, y + 24]]); kreis(c, w / 2, y, 7, '#5e0d15'); } }],
};
