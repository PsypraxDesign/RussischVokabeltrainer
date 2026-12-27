const GROESSE = 2048;
// Dostojewskis Viertel am Abend: dunkle und erleuchtete Fenster, Schilder ohne Betonungszeichen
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
    fenster_bogen: [160, 270, (c, w, h) => fensterbild(c, w, h, { bogen: true })],
    fenster_bogen_hell: [160, 270, (c, w, h) => fensterbild(c, w, h, { bogen: true, hell: true })],
    tuer: [220, 330, (c, w, h) => { voll(c, w, h, '#4a3426'); c.strokeStyle = '#7a5a40'; c.lineWidth = 8; [[20, 24, 82, 130], [118, 24, 82, 130], [20, 180, 82, 130], [118, 180, 82, 130]].forEach(q => c.strokeRect(...q)); kreis(c, 96, 172, 8, '#e9b23c'); kreis(c, 124, 172, 8, '#e9b23c'); }],
    gitter: [512, 128, (c, w, h) => { voll(c, w, h, '#2a3038'); c.strokeStyle = '#7d8894'; c.lineWidth = 6; for (let i = 0; i < 4; i++) { const x = 64 + i * 128; c.beginPath(); c.arc(x - 24, 64, 24, 0, 7); c.stroke(); c.beginPath(); c.arc(x + 24, 64, 24, 0, 7); c.stroke(); strich(c, '#7d8894', 6, [[x, 16], [x, 112]]); kreis(c, x, 16, 9, '#c9a85a'); } c.strokeRect(4, 6, w - 8, h - 12); }],
    wasser: [256, 256, (c, w, h) => { voll(c, w, h, '#4d5f86'); const r = zufall(9); for (let i = 0; i < 260; i++) { c.strokeStyle = ['rgba(240,170,160,.6)', 'rgba(150,175,220,.6)', 'rgba(30,40,70,.5)', 'rgba(255,215,170,.45)'][i % 4]; c.lineWidth = 2 + r() * 3; const x = r() * w, y = r() * h; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + 14, y - 4, x + 28 + r() * 20, y); c.stroke(); } }],
    s_sennaya: [640, 100, (c, w, h) => schild(c, w, h, 'СЕННАЯ ПЛОЩАДЬ', '#23406b', '#ffffff')],
    s_kanal: [640, 100, (c, w, h) => schild(c, w, h, 'канал Грибоедова', '#23406b', '#ffffff')],
    s_most: [460, 90, (c, w, h) => schild(c, w, h, 'Кокушкин мост', '#efe9da', '#3a3020')],
    s_lavka: [560, 100, (c, w, h) => schild(c, w, h, 'ХЛЕБ · РЫБА · ЧАЙ', '#4a2f1e', '#f2dda0')],
    s_dom: [620, 260, (c, w, h) => { voll(c, w, h, '#efe6d2'); c.strokeStyle = '#6a2a1c'; c.lineWidth = 6; c.strokeRect(9, 9, w - 18, h - 18); schrift(c, 'Говорят,', w / 2, 56, 46, '#6a2a1c'); schrift(c, 'здесь жил', w / 2, 116, 46, '#23201c'); schrift(c, 'Раскольников', w / 2, 180, 62, '#23201c', { max: w - 40 }); schrift(c, 'герой романа', w / 2, 230, 30, '#6a2a1c'); }],
    s_naverh: [300, 200, (c, w, h) => { voll(c, w, h, '#3a4a42'); schrift(c, 'КВАРТИРЫ', w / 2, 50, 38, '#f2eee0', { max: w - 16 }); schrift(c, '1 – 14', w / 2, 106, 44, '#f2eee0'); strich(c, '#f2eee0', 9, [[100, 160], [200, 160]]); strich(c, '#f2eee0', 9, [[170, 138], [205, 160], [170, 182]]); }],
    oboi: [256, 256, (c, w, h) => { voll(c, w, h, '#cdb46a'); const r = zufall(31); for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { const px = x * 64 + 32 + (y % 2) * 32, py = y * 64 + 32; [0, w, -w].forEach(d => { kreis(c, px + d, py, 6, 'rgba(120,90,30,.45)'); [[-10, 0], [10, 0], [0, -10], [0, 10]].forEach(([a, b]) => kreis(c, px + d + a, py + b, 4, 'rgba(235,215,150,.7)')); }); } for (let i = 0; i < 9; i++) { const x = r() * w, y = r() * h, g = c.createRadialGradient(x, y, 2, x, y, 30 + r() * 30); g.addColorStop(0, 'rgba(110,80,35,.22)'); g.addColorStop(1, 'rgba(110,80,35,0)'); c.fillStyle = g; c.fillRect(0, 0, w, h); } }],
    stend: [560, 760, (c, w, h) => { voll(c, w, h, '#f4ecd8'); c.strokeStyle = '#6a2a1c'; c.lineWidth = 8; c.strokeRect(10, 10, w - 20, h - 20); schrift(c, 'ФЁДОР ДОСТОЕВСКИЙ', w / 2, 56, 40, '#23201c', { max: w - 40 });
        c.fillStyle = '#c9b791'; c.fillRect(110, 100, 340, 460); form(c, '#2e2a28', [[150, 560], [180, 420], [280, 390], [385, 420], [415, 560]]); form(c, '#efe8da', [[255, 398], [280, 470], [305, 398]]); kreis(c, 280, 285, 88, '#e0b898'); form(c, '#d9a987', [[262, 285], [280, 340], [298, 335]]);
        form(c, '#6a5040', [[196, 270], [205, 215], [250, 196], [190, 300]]); form(c, '#6a5040', [[364, 270], [355, 215], [330, 196], [372, 300]]); form(c, '#5a4434', [[215, 330], [280, 352], [345, 330], [325, 430], [280, 455], [236, 430]]); strich(c, '#4a362a', 8, [[232, 262], [262, 256]]); strich(c, '#4a362a', 8, [[298, 256], [328, 262]]); kreis(c, 248, 279, 6, '#2a1e18'); kreis(c, 312, 279, 6, '#2a1e18'); strich(c, '#8a5a48', 5, [[256, 358], [304, 358]]);
        schrift(c, '1821 – 1881', w / 2, 620, 48, '#6a2a1c'); schrift(c, 'писатель', w / 2, 690, 36, '#23201c'); }],
    zettel: [300, 380, (c, w, h) => { voll(c, w, h, '#efe4c6'); const r = zufall(4); for (let i = 0; i < 13; i++) strich(c, '#5a4a3a', 3, [[26, 40 + i * 25], [w - 30 - r() * 70, 40 + i * 25 + r() * 4]]); }],
};
