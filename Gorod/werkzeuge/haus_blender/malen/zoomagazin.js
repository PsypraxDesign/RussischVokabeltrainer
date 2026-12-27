const GROESSE = 1024;
const HAND = '"Segoe Print", "Comic Sans MS", cursive';
function sack(c, w, h, farbe, tier, zeile) {
    voll(c, w, h, farbe); c.fillStyle = 'rgba(255,255,255,.16)'; c.fillRect(0, 0, w, h * 0.12);
    kreis(c, w / 2, h * 0.52, w * 0.31, '#fbf3dd'); schrift(c, 'КОРМ', w / 2, h * 0.24, 38, '#fff', { font: 'Arial', max: w - 10 });
    schrift(c, tier, w / 2, h * 0.52, 58, '#5a3a20'); schrift(c, zeile, w / 2, h * 0.87, 24, '#fff', { font: 'Arial', max: w - 12 });
}
function preis(c, w, h, t, p) { voll(c, w, h, '#fbf6e6'); c.strokeStyle = '#3f7a4a'; c.lineWidth = 4; c.strokeRect(3, 3, w - 6, h - 6); schrift(c, t, w / 2, h * 0.34, 26, '#2a2118', { font: 'Arial', max: w - 14 }); schrift(c, p, w / 2, h * 0.72, 24, '#b23a34', { font: 'Arial', max: w - 14 }); }
const FELDER = {
    vyveska: [640, 120, (c, w, h) => { voll(c, w, h, '#2f6b52'); c.strokeStyle = '#f0d58a'; c.lineWidth = 7; c.strokeRect(9, 9, w - 18, h - 18); schrift(c, 'ЗООМАГАЗИ́Н «ДРУГ»', w / 2, h / 2, 56, '#fbf0c8', { font: 'Arial', max: w - 70 }); }],
    akva: [360, 100, (c, w, h) => { verlauf(c, w, h, '#2b7fb0', '#123e66'); schrift(c, 'АКВАРИ́УМЫ', w * 0.58, h / 2, 40, '#eaf8ff', { font: 'Arial', max: w * 0.7 }); form(c, '#ffb34a', [[30, 50], [62, 34], [82, 50], [62, 66]]); form(c, '#ffb34a', [[76, 50], [98, 34], [98, 66]]); kreis(c, 46, 46, 4, '#222'); [[330, 26, 7], [345, 52, 5], [325, 72, 4]].forEach(([x, y, r]) => kreis(c, x, y, r, 'rgba(255,255,255,.6)')); }],
    plakat: [260, 340, (c, w, h) => { voll(c, w, h, '#f6e7c0'); schrift(c, 'ПИТО́МЕЦ —', w / 2, 44, 34, '#7a3a20', { font: 'Arial', max: w - 20 }); schrift(c, 'НЕ ИГРУ́ШКА!', w / 2, 88, 34, '#b23a34', { font: 'Arial', max: w - 20 }); c.fillStyle = '#c98a4e'; c.beginPath(); c.ellipse(w / 2, 196, 60, 52, 0, 0, 7); c.fill(); [-1, 1].forEach(s => { form(c, '#c98a4e', [[w / 2 + s * 56, 176], [w / 2 + s * 50, 116], [w / 2 + s * 18, 148]]); kreis(c, w / 2 + s * 22, 188, 8, '#2a2118'); }); kreis(c, w / 2, 210, 8, '#a8443c'); schrift(c, 'Поду́май снача́ла:', w / 2, 278, 24, '#2a2118', { font: 'Arial', max: w - 20 }); schrift(c, 'у тебя́ есть вре́мя?', w / 2, 312, 24, '#2a2118', { font: 'Arial', max: w - 20 }); }],
    sack_kot: [150, 200, (c, w, h) => sack(c, w, h, '#c05a3a', '🐱', 'для ко́шек')],
    sack_sobaka: [150, 200, (c, w, h) => sack(c, w, h, '#3f6b9a', '🐶', 'для соба́к')],
    sack_homyak: [150, 200, (c, w, h) => sack(c, w, h, '#c79332', '🐹', 'для хомяко́в')],
    sack_ptiza: [150, 200, (c, w, h) => sack(c, w, h, '#5a8a48', '🦜', 'для попуга́ев')],
    cen_homyak: [180, 90, (c, w, h) => preis(c, w, h, 'Хомя́к', '450 ₽')],
    cen_svinka: [180, 90, (c, w, h) => preis(c, w, h, 'Морски́е сви́нки', 'то́лько па́рой')],
    cen_krolik: [180, 90, (c, w, h) => preis(c, w, h, 'Кро́лики', 'живу́т 8–10 лет')],
    cen_cherepaha: [180, 90, (c, w, h) => preis(c, w, h, 'Черепа́ха', 'нужна́ ла́мпа')],
    kesha: [200, 70, (c, w, h) => { voll(c, w, h, '#f4e8c4'); schrift(c, 'Ке́ша', w / 2, h / 2, 38, '#2f5a44', { font: HAND }); }],
    ne_prodayotsya: [220, 90, (c, w, h) => { voll(c, w, h, '#fff'); c.strokeStyle = '#b23a34'; c.lineWidth = 5; c.strokeRect(4, 4, w - 8, h - 8); schrift(c, 'Му́ся —', w / 2, 30, 26, '#2a2118', { font: 'Arial' }); schrift(c, 'не продаётся!', w / 2, 62, 26, '#b23a34', { font: 'Arial', max: w - 16 }); }],
    bild_tiere: [360, 260, (c, w, h) => { verlauf(c, w, h * 0.62, '#9fd0ee', '#dff0e0'); voll(c, w, 0, '#fff'); c.fillStyle = '#7fae5a'; c.fillRect(0, h * 0.62, w, h * 0.38); baum(c, 62, h * 0.66, 130); c.fillStyle = '#efe9df'; [[200, 190, 46, 30], [236, 160, 24, 22]].forEach(([x, y, a, b]) => { c.beginPath(); c.ellipse(x, y, a, b, 0, 0, 7); c.fill(); }); [-9, 9].forEach(d => { c.beginPath(); c.ellipse(236 + d, 122, 7, 24, d / 60, 0, 7); c.fill(); }); kreis(c, 244, 156, 3, '#222'); c.fillStyle = '#b0744a'; c.beginPath(); c.ellipse(300, 214, 34, 24, 0, 0, 7); c.fill(); kreis(c, 322, 200, 17, '#b0744a'); kreis(c, 328, 196, 3, '#222'); blume(c, 130, 225, 16); blume(c, 165, 240, 13, '#f2c94c'); }],
    bild_fuettern: [260, 200, (c, w, h) => { voll(c, w, h, '#f6e7c0'); schrift(c, 'КОРМИ́ТЕ', w / 2, 34, 32, '#2f5a44', { font: 'Arial' }); schrift(c, 'ПО ЧАСА́М!', w / 2, 70, 30, '#2f5a44', { font: 'Arial' }); kreis(c, w / 2, 138, 48, '#fff'); strich(c, '#222', 6, [[w / 2, 138], [w / 2, 104]]); strich(c, '#222', 6, [[w / 2, 138], [w / 2 + 28, 138]]); }],
    matte: [260, 180, (c, w, h) => musterteppich(c, w, h, { grund: '#4f8a5a', rand: '#2f5a3a', hell: '#efe3c6', zier: '#d99a52', felder: 2 })],
};
