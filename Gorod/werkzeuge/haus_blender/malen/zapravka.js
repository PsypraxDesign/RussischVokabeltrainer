// Maltafel der Tankstelle: Schilder, Preistafel, Säulennummern, Etiketten; Nummernschild, Tacho und Melone wie in der Garage (dasselbe Auto).
const GROESSE = 1024;
const AR = { font: 'Arial' };
const tafel = (text, grund, farbe, px) => (c, w, h) => { voll(c, w, h, grund); c.strokeStyle = farbe; c.lineWidth = 5; c.strokeRect(5, 5, w - 10, h - 10); schrift(c, text, w / 2, h / 2 + 2, px, farbe, { font: 'Arial', max: w - 30 }); };
const nummer = (n) => [110, 110, (c, w, h) => { voll(c, w, h, '#fbfaf2'); kreis(c, w / 2, h / 2, 48, '#1f8a5b'); schrift(c, String(n), w / 2, h / 2 + 4, 66, '#fff', AR); }];
const tuete = (text, grund) => [110, 130, (c, w, h) => { voll(c, w, h, grund); kreis(c, w / 2, 86, 30, 'rgba(255,255,255,.35)'); schrift(c, text, w / 2, 34, 24, '#fff', { font: 'Arial', max: 98 }); }];
const FELDER = {
    zapravkaschild: [620, 90, tafel('ЗАПРАВКА № 3', '#1f8a5b', '#ffffff', 56)],
    magazin: [420, 80, tafel('МАГАЗИН · КАССА', '#20303f', '#ffe9a6', 40)],
    moyka: [300, 80, tafel('АВТОМОЙКА', '#2f5f86', '#ffffff', 44)],
    tablo: [300, 380, (c, w, h) => { voll(c, w, h, '#14171c'); schrift(c, 'ЦЕНЫ ЗА ЛИТР', w / 2, 36, 30, '#ffffff', AR); [['АИ-92', '61,50'], ['АИ-95', '66,90'], ['ДТ', '74,30']].forEach(([a, b], i) => { const y = 108 + i * 84; voll2(c, 14, y - 32, w - 28, 66, '#232830'); schrift(c, a, 74, y + 2, 32, '#ffffff', { font: 'Arial', max: 106 }); schrift(c, b, 214, y + 2, 46, '#7dff9a', { font: 'Arial', max: 140 }); }); schrift(c, 'учебные цены', w / 2, 354, 20, '#aab2bd', { font: 'Arial', dick: 400 }); }],
    display: [200, 110, (c, w, h) => { voll(c, w, h, '#1b2a22'); schrift(c, 'ЛИТРЫ  20,00', w / 2, 32, 24, '#9fe8b4', { font: 'Arial', max: 180 }); schrift(c, '₽  1338,00', w / 2, 78, 30, '#9fe8b4', { font: 'Arial', max: 180 }); }],
    sorten: [200, 60, (c, w, h) => { voll(c, w, h, '#e8ecf0'); schrift(c, '92 · 95 · ДТ', w / 2, h / 2 + 2, 30, '#20303f', AR); }],
    nr1: nummer(1), nr2: nummer(2), nr3: nummer(3),
    nekurit: [240, 100, (c, w, h) => { voll(c, w, h, '#ffffff'); kreis(c, 50, 50, 40, '#d93a2b'); kreis(c, 50, 50, 30, '#fff'); c.fillStyle = '#222'; c.fillRect(30, 46, 40, 9); strich(c, '#d93a2b', 8, [[27, 27], [73, 73]]); schrift(c, 'НЕ КУРИТЬ', 164, 52, 26, '#8a2f2a', { font: 'Arial', max: 135 }); }],
    vyezd: [260, 90, tafel('ВЫЕЗД →', '#2b5fa8', '#ffffff', 48)],
    vozdukh: [260, 80, tafel('ВОЗДУХ · ВОДА', '#e0a830', '#20242a', 32)],
    kofeschild: [200, 70, tafel('КОФЕ', '#6a4030', '#f6e8d0', 40)],
    maslo: [130, 130, (c, w, h) => { voll(c, w, h, '#c8922c'); c.fillStyle = '#f4ecd0'; c.fillRect(0, 34, w, 62); schrift(c, 'МАСЛО', w / 2, 56, 30, '#8a2f2a', AR); schrift(c, 'моторное', w / 2, 82, 18, '#33241a', AR); }],
    chipsy: tuete('ЧИПСЫ', '#c0432f'), shokolad: tuete('ШОКОЛАД', '#5a3626'), pechenye: tuete('ПЕЧЕНЬЕ', '#c98a2f'), voda: tuete('ВОДА', '#2f7fb0'),
    chek: [110, 170, (c, w, h) => { voll(c, w, h, '#fbfaf4'); schrift(c, 'ЧЕК', w / 2, 22, 24, '#222', AR); for (let i = 0; i < 7; i++) strich(c, '#999', 3, [[14, 48 + i * 15], [70 + (i % 3) * 12, 48 + i * 15]]); schrift(c, 'КОЛОНКА 3', w / 2, 156, 15, '#222', AR); }],
    nummer: [260, 66, (c, w, h) => { voll(c, w, h, '#fbfaf2'); c.strokeStyle = '#1c1c1c'; c.lineWidth = 5; c.strokeRect(3, 3, w - 6, h - 6); schrift(c, 'К 214 ОТ', w / 2, h / 2 + 2, 44, '#1c1c1c', AR); }],
    tacho: [150, 80, (c, w, h) => { voll(c, w, h, '#1d1f22'); kreis(c, 42, 40, 30, '#efe9d8'); kreis(c, 108, 40, 30, '#efe9d8'); strich(c, '#b23a34', 3, [[42, 40], [30, 24]]); strich(c, '#b23a34', 3, [[108, 40], [124, 30]]); }],
    melone: [200, 200, (c, w, h) => { voll(c, w, h, '#4f8a3f'); const r = zufall(3); for (let i = 0; i < 9; i++) { const x = i * 24 + 4; strich(c, '#24562c', 9, [[x, 0], [x + 8 * (r() - 0.5), 50], [x - 7 * (r() - 0.5), 110], [x + 6, 200]]); } }],
};
function voll2(c, x, y, w, h, f) { c.fillStyle = f; c.fillRect(x, y, w, h); }
