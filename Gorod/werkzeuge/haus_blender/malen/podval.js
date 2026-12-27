const GROESSE = 1024;
const HAND = '"Segoe Print", "Comic Sans MS", cursive';
// Handgeschriebenes Etikett auf vergilbtem Papier; die Mitte des Felds schaut nach vorn
function etikett(c, w, h, zeile1, zeile2, rand = '#b23a34') {
    voll(c, w, h, '#f3e9cd'); c.fillStyle = rand; c.fillRect(0, 0, w, 6); c.fillRect(0, h - 6, w, 6);
    schrift(c, zeile1, w / 2, h * 0.42, 30, '#2b2a55', { font: HAND, max: w * 0.26 }); schrift(c, zeile2, w / 2, h * 0.74, 20, '#7a3b2a', { font: HAND, max: w * 0.22 });
}
function karton(c, w, h, text, unter) {
    voll(c, w, h, '#c79d66'); c.fillStyle = 'rgba(120,80,40,.18)'; for (let i = 0; i < w; i += 7) c.fillRect(i, 0, 2, h);
    c.fillStyle = '#e6d3a8'; c.fillRect(0, h * 0.04, w, h * 0.1);
    schrift(c, text, w / 2, h * 0.48, 40, '#3a2a18', { font: HAND, max: w * 0.9 }); schrift(c, unter, w / 2, h * 0.76, 24, '#7a2a20', { font: HAND, max: w * 0.9 });
}
const FELDER = {
    et_gurken: [320, 70, (c, w, h) => etikett(c, w, h, 'Огурцы́', 'а́вгуст', '#4f7a3a')],
    et_tomaten: [320, 70, (c, w, h) => etikett(c, w, h, 'Помидо́ры', 'сентя́брь')],
    et_malina: [320, 70, (c, w, h) => etikett(c, w, h, 'Мали́на', 'от ба́бушки')],
    et_vishnya: [320, 70, (c, w, h) => etikett(c, w, h, 'Ви́шня', 'ию́ль', '#7a1f3a')],
    et_abrikos: [320, 70, (c, w, h) => etikett(c, w, h, 'Абрико́с', 'не тро́гать!', '#d08a2a')],
    karton_elka: [230, 170, (c, w, h) => karton(c, w, h, 'ЁЛКА', 'игру́шки')],
    karton_zima: [230, 170, (c, w, h) => karton(c, w, h, 'ЗИМА́', 'ша́пки, ша́рфы')],
    karton_foto: [230, 170, (c, w, h) => karton(c, w, h, 'ФОТО', '1975–1995')],
    karton_raznoe: [230, 170, (c, w, h) => karton(c, w, h, 'РА́ЗНОЕ', '???')],
    wein: [120, 90, (c, w, h) => { voll(c, w, h, '#f1e6c8'); c.strokeStyle = '#7a1f2a'; c.lineWidth = 3; c.strokeRect(5, 5, w - 10, h - 10); schrift(c, 'ВИНО́', w / 2, 34, 28, '#7a1f2a'); schrift(c, '1998', w / 2, 64, 20, '#333'); }],
    bedienung: [300, 70, (c, w, h) => { voll(c, w, h, '#e9e7e2'); c.fillStyle = '#20303c'; c.fillRect(178, 14, 70, 42); schrift(c, '40°', 213, 36, 28, '#7fe0a0', { font: 'Arial' }); kreis(c, 140, 35, 23, '#b9bdc2'); kreis(c, 140, 35, 16, '#eef0f2'); strich(c, '#444', 4, [[140, 35], [151, 22]]); schrift(c, 'ЛА́ДА-6', 56, 25, 20, '#40474e', { font: 'Arial' }); schrift(c, 'сти́рка 1:30', 56, 50, 16, '#6a7178', { font: 'Arial' }); [268, 286].forEach(x => kreis(c, x, 35, 7, '#8d949a')); }],
    pulver: [130, 160, (c, w, h) => { verlauf(c, w, h, '#2f6fb0', '#1f4f86'); wolke(c, w / 2, 100, 100, 'rgba(255,255,255,.85)'); schrift(c, 'БЕЛИЗНА́', w / 2, 36, 26, '#fff', { max: w - 14 }); schrift(c, 'порошо́к', w / 2, 100, 20, '#1f4f86', { max: w - 20 }); schrift(c, '3 кг', w / 2, 142, 18, '#ffe08a'); }],
    mehl: [150, 110, (c, w, h) => { voll(c, w, h, '#cbb88f'); schrift(c, 'МУКА́', w / 2, 46, 38, '#4a3520'); schrift(c, '10 кг', w / 2, 84, 22, '#4a3520'); }],
    schild: [190, 150, (c, w, h) => { voll(c, w, h, '#f2c230'); form(c, '#1d1d1d', [[w / 2, 14], [w - 40, 90], [40, 90]]); form(c, '#f2c230', [[w / 2, 30], [w - 58, 82], [58, 82]]); form(c, '#1d1d1d', [[w / 2 + 6, 40], [w / 2 - 12, 64], [w / 2, 64], [w / 2 - 8, 80], [w / 2 + 14, 56], [w / 2 + 1, 56]]); schrift(c, 'ЩИТО́К', w / 2, 122, 30, '#1d1d1d', { font: 'Arial' }); }],
    plakat: [260, 340, (c, w, h) => { voll(c, w, h, '#f1e2bd'); verlauf(c, w, 230, '#9fd0e0', '#f6dfae'); kreis(c, 200, 62, 30, '#ffd35a'); c.fillStyle = '#6f9a4a'; c.fillRect(0, 170, w, 70); form(c, '#d9efef', [[104, 112], [156, 112], [162, 212], [98, 212]]); c.fillStyle = '#5a8a3a'; [[116, 150, 14], [140, 172, 14], [122, 192, 13]].forEach(([x, y, r]) => { c.beginPath(); c.ellipse(x, y, r * 0.6, r * 1.6, 0.4, 0, 7); c.fill(); }); c.fillStyle = '#b23a34'; c.fillRect(100, 96, 60, 18); c.fillStyle = '#8a2a22'; c.fillRect(0, 236, w, h - 236); schrift(c, 'КОНСЕРВИ́РУЙ', w / 2, 268, 32, '#f8ecc8', { max: w - 20 }); schrift(c, 'ЛЕ́ТО!', w / 2, 312, 40, '#ffd35a'); }],
};
