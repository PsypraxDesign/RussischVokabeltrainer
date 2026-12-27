const GROESSE = 2048;
// Fenster im Abendrot der weißen Nacht: rosa Himmel spiegelt sich, manche Zimmer sind schon hell
function glas(c, x, y, w, h, hell) { const g = c.createLinearGradient(x, y, x + w, y + h); (hell ? ['#ffe9b0', '#f4c064'] : ['#7d8fb4', '#d9a5a8', '#4a5578']).forEach((f, i, a) => g.addColorStop(i / (a.length - 1), f)); c.fillStyle = g; c.fillRect(x, y, w, h); }
function fensterbild(c, w, h, { bogen = false, hell = false, giebel = false } = {}) {
    voll(c, w, h, '#00000000'); c.fillStyle = '#f3ede0'; c.fillRect(0, 0, w, h);
    const r = w * 0.07;
    c.save(); c.beginPath();
    if (bogen) { c.moveTo(r, h - r); c.lineTo(r, w / 2); c.arc(w / 2, w / 2, w / 2 - r, Math.PI, 0); c.lineTo(w - r, h - r); } else c.rect(r, giebel ? h * 0.17 : r, w - 2 * r, h - r - (giebel ? h * 0.17 : r));
    c.closePath(); c.clip(); glas(c, 0, 0, w, h, hell); c.restore();
    c.fillStyle = '#f3ede0'; c.fillRect(w / 2 - 4, bogen ? w * 0.1 : h * 0.17, 8, h); c.fillRect(0, h * 0.4, w, 7);
    if (giebel) form(c, '#d8cdb4', [[w * 0.04, h * 0.14], [w / 2, 4], [w * 0.96, h * 0.14]]);
    c.fillStyle = '#b9ad94'; c.fillRect(0, h - r * 0.8, w, r * 0.8);
}
function schild(c, w, h, text, grund, farbe, px = h * 0.55) { voll(c, w, h, grund); c.strokeStyle = farbe; c.lineWidth = 5; c.strokeRect(7, 7, w - 14, h - 14); schrift(c, text, w / 2, h / 2 + 2, px, farbe, { max: w - 40 }); }
function laden(c, w, h, auslage) {
    voll(c, w, h, '#3b2f28'); glas(c, 14, 14, w - 28, h - 28, true);
    auslage(c, w, h);
    c.fillStyle = '#3b2f28'; [0.34, 0.66].forEach(q => c.fillRect(w * q - 4, 0, 8, h));
    c.fillRect(0, h * 0.2, w, 7);
}
const FELDER = {
    fenster: [150, 250, (c, w, h) => fensterbild(c, w, h)],
    fenster_hell: [150, 250, (c, w, h) => fensterbild(c, w, h, { hell: true })],
    fenster_giebel: [150, 270, (c, w, h) => fensterbild(c, w, h, { giebel: true })],
    fenster_bogen: [160, 270, (c, w, h) => fensterbild(c, w, h, { bogen: true })],
    fenster_bogen_hell: [160, 270, (c, w, h) => fensterbild(c, w, h, { bogen: true, hell: true })],
    auslage_buecher: [500, 300, (c, w, h) => laden(c, w, h, () => { const r = zufall(5); for (let z = 0; z < 2; z++) { let x = 24; while (x < w - 50) { const b = 16 + r() * 22, ho = 60 + r() * 40; c.fillStyle = ['#8f2f2a', '#23406b', '#3f6a54', '#c08a3c', '#6a4a7a'][Math.floor(r() * 5)]; c.fillRect(x, 150 + z * 120 - ho, b, ho); c.fillStyle = '#f2e6c4'; c.fillRect(x + 3, 150 + z * 120 - ho * 0.7, b - 6, 6); x += b + 4; } c.fillStyle = '#7a5434'; c.fillRect(14, 150 + z * 120, w - 28, 10); } })],
    auslage_torte: [500, 300, (c, w, h) => laden(c, w, h, () => { c.fillStyle = '#7a5434'; c.fillRect(14, 225, w - 28, 14); [[90, '#f2d0d6'], [250, '#e9c58a'], [405, '#8a5236']].forEach(([x, f]) => { c.fillStyle = '#fff'; c.fillRect(x - 62, 214, 124, 10); c.fillStyle = f; c.fillRect(x - 50, 160, 100, 54); c.fillStyle = '#fff6ea'; c.fillRect(x - 50, 154, 100, 14); [-30, 0, 30].forEach(d => kreis(c, x + d, 148, 8, '#b8323c')); }); for (let i = 0; i < 9; i++) { kreis(c, 50 + i * 50, 262, 16, '#d69a4a'); } })],
    auslage_kleider: [500, 300, (c, w, h) => laden(c, w, h, () => { [[90, '#23406b'], [250, '#a8443c'], [410, '#3f6a54']].forEach(([x, f]) => { kreis(c, x, 82, 18, '#e8c8a8'); form(c, f, [[x - 26, 104], [x + 26, 104], [x + 52, 250], [x - 52, 250]]); c.fillStyle = '#4a3a2e'; c.fillRect(x - 3, 250, 6, 30); }); })],
    cafe_tuer: [220, 330, (c, w, h) => { voll(c, w, h, '#5a3420'); glas(c, 24, 24, w - 48, h * 0.62, true); c.fillStyle = '#5a3420'; c.fillRect(w / 2 - 4, 24, 8, h * 0.62); schild(c, w, 60, 'ОТКРЫТО', '#f6efdc', '#7a2a20', 30); kreis(c, w - 40, h * 0.72, 9, '#e9b23c'); }],
    tuer: [220, 330, (c, w, h) => { voll(c, w, h, '#4a3426'); c.strokeStyle = '#7a5a40'; c.lineWidth = 8; [[20, 24, 82, 130], [118, 24, 82, 130], [20, 180, 82, 130], [118, 180, 82, 130]].forEach(q => c.strokeRect(...q)); kreis(c, 96, 172, 8, '#e9b23c'); kreis(c, 124, 172, 8, '#e9b23c'); }],
    s_nevskiy: [520, 110, (c, w, h) => schild(c, w, h, 'Невский проспект', '#1f4e8c', '#ffffff')],
    s_vokzal: [860, 110, (c, w, h) => schild(c, w, h, 'МОСКОВСКИЙ ВОКЗАЛ', '#efe6d2', '#6a2a1c')],
    s_kafe: [700, 100, (c, w, h) => schild(c, w, h, 'ЛИТЕРАТУРНОЕ КАФЕ', '#2e4a36', '#f2dda0')],
    s_knigi: [520, 110, (c, w, h) => schild(c, w, h, 'ДОМ КНИГИ', '#23201c', '#e9c25a')],
    s_eliseev: [640, 100, (c, w, h) => schild(c, w, h, 'ЕЛИСЕЕВСКИЙ МАГАЗИН', '#4a1f2a', '#f2d68a')],
    s_dvor: [640, 100, (c, w, h) => schild(c, w, h, 'ГОСТИНЫЙ ДВОР', '#efe6d2', '#6a4a10')],
    s_metro: [130, 130, (c, w, h) => { voll(c, w, h, '#fff'); kreis(c, w / 2, h / 2, 60, '#1f4e8c'); schrift(c, 'М', w / 2, h / 2 + 5, 84, '#fff'); }],
    s_morozhenoe: [380, 90, (c, w, h) => schild(c, w, h, 'МОРОЖЕНОЕ', '#f6d3dc', '#8a2448')],
    s_kater: [420, 150, (c, w, h) => { voll(c, w, h, '#f6efdc'); schrift(c, 'ПРОГУЛКИ ПО КАНАЛАМ', w / 2, 40, 34, '#1f4e8c', { max: w - 20 }); schrift(c, 'на катере', w / 2, 92, 30); strich(c, '#1f4e8c', 6, [[60, 128], [120, 116], [180, 128], [240, 116], [300, 128], [360, 116]]); }],
    ostanovka: [260, 120, (c, w, h) => { voll(c, w, h, '#fff'); schrift(c, 'ОСТАНОВКА', w / 2, 36, 34, '#23201c', { max: w - 16 }); schrift(c, 'троллейбус 7', w / 2, 84, 28, '#1f4e8c'); }],
    plan: [520, 400, (c, w, h) => { voll(c, w, h, '#f6efdc'); schrift(c, 'ЦЕНТР ПЕТЕРБУРГА', w / 2, 30, 28, '#8f2f2a'); strich(c, '#8fb8d8', 34, [[0, 90], [130, 70], [280, 40], [520, 70]]); strich(c, '#d98a3c', 14, [[60, 130], [480, 300]]); [[150, 100, 185, 260], [250, 130, 250, 340], [390, 180, 370, 380]].forEach(([a, b, x, y]) => strich(c, '#8fb8d8', 9, [[a, b], [x, y]])); kreis(c, 455, 288, 11, '#c0302a'); schrift(c, 'вы здесь', 450, 322, 24, '#c0302a'); schrift(c, 'Адмиралтейство', 120, 160, 20); schrift(c, 'Невский проспект', 320, 190, 24, '#8a5a1c'); schrift(c, 'Нева', 70, 62, 22, '#2a5a80'); }],
    uhr: [200, 200, (c, w, h) => { voll(c, w, h, '#e9e0c8'); kreis(c, 100, 100, 92, '#fffaf0'); c.strokeStyle = '#3a2a18'; c.lineWidth = 8; c.beginPath(); c.arc(100, 100, 92, 0, 7); c.stroke(); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; strich(c, '#3a2a18', 6, [[100 + 68 * Math.sin(a), 100 - 68 * Math.cos(a)], [100 + 82 * Math.sin(a), 100 - 82 * Math.cos(a)]]); } strich(c, '#3a2a18', 9, [[100, 100], [62, 78]]); strich(c, '#3a2a18', 6, [[100, 100], [100, 30]]); }],
    zebra: [256, 256, (c, w, h) => { voll(c, w, h, '#55555c'); c.fillStyle = '#e8e6de'; for (let i = 0; i < 4; i++) c.fillRect(0, i * 64 + 14, w, 34); }],
    gitter: [512, 128, (c, w, h) => { voll(c, w, h, '#2a3038'); c.strokeStyle = '#7d8894'; c.lineWidth = 6; for (let i = 0; i < 4; i++) { const x = 64 + i * 128; c.beginPath(); c.arc(x - 24, 64, 24, 0, 7); c.stroke(); c.beginPath(); c.arc(x + 24, 64, 24, 0, 7); c.stroke(); strich(c, '#7d8894', 6, [[x, 16], [x, 112]]); kreis(c, x, 16, 9, '#c9a85a'); } c.strokeRect(4, 6, w - 8, h - 12); }],
    wasser: [256, 256, (c, w, h) => { voll(c, w, h, '#4d5f86'); const r = zufall(9); for (let i = 0; i < 260; i++) { c.strokeStyle = ['rgba(240,170,160,.6)', 'rgba(150,175,220,.6)', 'rgba(30,40,70,.5)', 'rgba(255,215,170,.45)'][i % 4]; c.lineWidth = 2 + r() * 3; const x = r() * w, y = r() * h; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + 14, y - 4, x + 28 + r() * 20, y); c.stroke(); } }],
    trolley: [640, 200, (c, w, h) => { voll(c, w, h, '#2f6fb0'); c.fillStyle = '#f2f0e8'; c.fillRect(0, 0, w, 30); for (let i = 0; i < 6; i++) glas(c, 24 + i * 100, 42, 84, 80, false); c.fillStyle = '#e9b23c'; c.fillRect(0, 140, w, 10); schrift(c, '7  Адмиралтейство', w / 2, 174, 30, '#fff'); }],
    s_most: [460, 90, (c, w, h) => schild(c, w, h, 'Аничков мост', '#efe9da', '#3a3020')],
    wegweiser: [720, 520, (c, w, h) => { voll(c, w, h, '#1f4e8c'); c.strokeStyle = '#fff'; c.lineWidth = 6; c.strokeRect(10, 10, w - 20, h - 20); schrift(c, 'КУДА ДАЛЬШЕ?', w / 2, 52, 46, '#f2dda0'); ['Эрмитаж', 'Русский музей', 'Петропавловская крепость', 'Квартал Достоевского', 'Юсуповский дворец'].forEach((t, i) => schrift(c, t, w / 2, 118 + i * 56, 38, '#fff', { max: w - 50 })); strich(c, '#f2dda0', 4, [[40, 388], [w - 40, 388]]); schrift(c, 'АВТОБУС', w / 2, 424, 34, '#f2dda0'); schrift(c, 'Кронштадт · Киностудия', w / 2, 476, 36, '#fff', { max: w - 50 }); }],
    flag: [128, 96, (c, w, h) => { voll(c, w, h / 3, '#fff'); c.fillStyle = '#1c57a5'; c.fillRect(0, h / 3, w, h / 3); c.fillStyle = '#d52b1e'; c.fillRect(0, 2 * h / 3, w, h / 3); }],
};
