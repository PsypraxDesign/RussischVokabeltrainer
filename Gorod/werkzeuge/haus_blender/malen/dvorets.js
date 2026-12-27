const GROESSE = 2048;
// Doppeladler: goldener Vogel auf rotem Schild, in der Mitte der Reiter (stark vereinfacht)
function adler(c, x, y, g) {
    const gold = '#e8bb4d', dunkel = '#9c7420';
    [-1, 1].forEach(s => {
        const p = (a, b) => [x + s * a * g, y + b * g];
        for (let i = 0; i < 7; i++) form(c, i % 2 ? gold : '#d6a638', [p(0.1, -0.08 + i * 0.012), p(0.46 - i * 0.025, -0.34 + i * 0.075), p(0.44 - i * 0.03, -0.27 + i * 0.075), p(0.1, 0.02 + i * 0.022)]);
        form(c, gold, [p(0.02, -0.1), p(0.13, -0.26), p(0.19, -0.27), p(0.09, -0.02)]);             // Hals
        kreis(c, x + s * 0.17 * g, y - 0.285 * g, 0.052 * g, gold); form(c, gold, [p(0.2, -0.32), p(0.29, -0.27), p(0.2, -0.25)]); kreis(c, x + s * 0.18 * g, y - 0.3 * g, 0.009 * g, '#5a1d18');
        krone(c, x + s * 0.17 * g, y - 0.355 * g, 0.1 * g);
        strich(c, gold, 0.035 * g, [p(0.07, 0.14), p(0.2, 0.25), p(0.24, 0.32)]); [-0.04, 0, 0.04].forEach(d => strich(c, gold, 0.014 * g, [p(0.24, 0.32), p(0.27 + d, 0.36)]));
    });
    form(c, gold, [[x - 0.13 * g, y - 0.1 * g], [x + 0.13 * g, y - 0.1 * g], [x + 0.1 * g, y + 0.16 * g], [x, y + 0.22 * g], [x - 0.1 * g, y + 0.16 * g]]);
    for (let i = -2; i <= 2; i++) form(c, gold, [[x, y + 0.14 * g], [x + i * 0.085 * g - 0.03 * g, y + (0.4 - Math.abs(i) * 0.03) * g], [x + i * 0.085 * g + 0.03 * g, y + (0.4 - Math.abs(i) * 0.03) * g]]);
    krone(c, x, y - 0.42 * g, 0.17 * g);
    strich(c, gold, 0.014 * g, [[x + 0.24 * g, y + 0.32 * g], [x + 0.32 * g, y + 0.19 * g]]); kreis(c, x - 0.25 * g, y + 0.3 * g, 0.038 * g, gold);
    const sch = (q, f) => { c.fillStyle = f; c.beginPath(); c.moveTo(x - q, y - q); c.lineTo(x + q, y - q); c.lineTo(x + q, y + q * 0.55); c.quadraticCurveTo(x + q, y + q * 1.2, x, y + q * 1.45); c.quadraticCurveTo(x - q, y + q * 1.2, x - q, y + q * 0.55); c.closePath(); c.fill(); };
    sch(0.085 * g, dunkel); sch(0.072 * g, '#b3261f');
    c.fillStyle = '#f2efe6'; c.beginPath(); c.ellipse(x, y + 0.025 * g, 0.043 * g, 0.022 * g, -0.25, 0, 7); c.fill(); kreis(c, x + 0.035 * g, y - 0.005 * g, 0.016 * g, '#f2efe6'); kreis(c, x - 0.006 * g, y - 0.025 * g, 0.018 * g, '#2f5484');
    [-0.03, -0.012, 0.012, 0.03].forEach(d => strich(c, '#f2efe6', 0.007 * g, [[x + d * g, y + 0.035 * g], [x + d * 1.3 * g, y + 0.075 * g]]));
}
function krone(c, x, y, g) { form(c, '#e8bb4d', [[x - g * 0.45, y + g * 0.25], [x - g * 0.5, y - g * 0.2], [x - g * 0.22, y - g * 0.02], [x, y - g * 0.42], [x + g * 0.22, y - g * 0.02], [x + g * 0.5, y - g * 0.2], [x + g * 0.45, y + g * 0.25]]); kreis(c, x, y - g * 0.46, g * 0.09, '#f6d67a'); }
function goldrand(c, w, h, b = 14) { c.strokeStyle = '#c99a32'; c.lineWidth = b; c.strokeRect(b / 2, b / 2, w - b, h - b); c.strokeStyle = '#f3d98a'; c.lineWidth = 3; c.strokeRect(b + 5, b + 5, w - 2 * b - 10, h - 2 * b - 10); }
function kasten(c, x, y, b, h, titel, unter, farbe = '#8f2f2a') { c.fillStyle = '#fffdf6'; c.fillRect(x, y, b, h); c.strokeStyle = farbe; c.lineWidth = 6; c.strokeRect(x, y, b, h); schrift(c, titel, x + b / 2, y + h * 0.36, 40, farbe, { max: b - 20 }); unter.forEach((t, i) => schrift(c, t, x + b / 2, y + h * (0.66 + i * 0.2), 26, '#2a2118', { max: b - 16, dick: 400 })); }
const FELDER = {
    gerb: [600, 660, (c, w, h) => { verlauf(c, w, h, '#bd2a22', '#8d1c18'); goldrand(c, w, h, 22); adler(c, w / 2, h / 2 + 10, 570); }],
    buch: [220, 290, (c, w, h) => { voll(c, w, h, '#8a2320'); goldrand(c, w, h, 8); adler(c, w / 2, 76, 92); schrift(c, 'КОНСТИТУЦИЯ', w / 2, 158, 30, '#f3d98a', { max: w - 34 }); schrift(c, 'РОССИЙСКОЙ', w / 2, 196, 24, '#f3d98a', { max: w - 34 }); schrift(c, 'ФЕДЕРАЦИИ', w / 2, 224, 24, '#f3d98a', { max: w - 34 }); schrift(c, '1993', w / 2, 262, 20, '#f3d98a'); }],
    tafel: [800, 860, (c, w, h) => { voll(c, w, h, '#f4ecd8'); goldrand(c, w, h, 14); schrift(c, 'КТО ЧТО ДЕЛАЕТ?', w / 2, 66, 54, '#2f3f63'); kasten(c, 200, 120, 400, 150, 'ПРЕЗИДЕНТ', ['глава государства'], '#8f2f2a'); strich(c, '#8a7a5a', 6, [[400, 270], [400, 320]]); strich(c, '#8a7a5a', 6, [[140, 370], [140, 320], [660, 320], [660, 370]]); strich(c, '#8a7a5a', 6, [[400, 320], [400, 370]]); kasten(c, 30, 370, 236, 260, 'СОБРАНИЕ', ['Федеральное', 'принимает законы'], '#2f5484'); kasten(c, 282, 370, 236, 260, 'ПРАВИТЕЛЬСТВО', ['исполнительная', 'власть'], '#3f6b4c'); kasten(c, 534, 370, 236, 260, 'СУД', ['правосудие', 'судебная власть'], '#6a4a7a'); schrift(c, 'Государственная дума  ·  Совет Федерации', w / 2, 690, 30, '#2f5484', { max: w - 60 }); schrift(c, 'Три ветви власти', w / 2, 748, 34, '#2a2118'); schrift(c, 'по Конституции России', w / 2, 800, 30, '#5a4a38', { dick: 400 }); }],
    karta: [1000, 600, (c, w, h) => { voll(c, w, h, '#a9c7d6');
        form(c, '#e6d5a6', [[20, 270], [60, 200], [130, 170], [150, 120], [210, 150], [250, 200], [290, 160], [300, 110], [340, 150], [390, 145], [420, 90], [470, 70], [520, 120], [600, 105], [660, 130], [720, 105], [800, 130], [880, 110], [985, 150], [960, 210], [900, 225], [930, 290], [890, 330], [860, 270], [820, 300], [800, 380], [850, 450], [830, 520], [780, 470], [700, 450], [640, 480], [560, 455], [490, 490], [400, 470], [330, 500], [250, 470], [220, 520], [150, 500], [90, 440], [40, 380]]);
        [[[250, 200], [235, 290], [200, 340], [230, 420], [220, 480]], [[560, 130], [545, 260], [590, 360], [570, 450]], [[700, 130], [690, 250], [730, 340], [720, 430]]].forEach(f => strich(c, '#5f93b0', 5, f));
        [[190, 300, 'Москва', 1], [150, 215, 'Санкт-Петербург', 0], [250, 370, 'Казань', 0], [360, 350, 'Екатеринбург', 0], [540, 395, 'Новосибирск', 0], [700, 420, 'Иркутск', 0], [836, 480, 'Владивосток', 0]].forEach(([x, y, n, m]) => { kreis(c, x, y, m ? 13 : 8, m ? '#b3261f' : '#4a3a2a'); schrift(c, n, x + (n.length > 12 ? 30 : 0), y - 25, m ? 34 : 24, m ? '#b3261f' : '#2a2118'); });
        schrift(c, 'ГОРОДА РОССИИ', w / 2, 40, 40, '#1f3550'); goldrand(c, w, h, 14); }],
    gramota: [320, 420, (c, w, h) => { voll(c, w, h, '#e9d9ae'); const r = zufall(11); for (let i = 0; i < 300; i++) { c.fillStyle = 'rgba(120,80,30,.09)'; c.fillRect(r() * w, r() * h, 9, 6); } schrift(c, 'ГРАМОТА', w / 2, 50, 40, '#6a2418'); for (let i = 0; i < 11; i++) { const y = 100 + i * 23; let x = 30; c.beginPath(); c.moveTo(x, y); while (x < w - 36) { x += 5; c.lineTo(x, y + (r() - 0.5) * 9); } c.strokeStyle = '#4a3420'; c.lineWidth = 1.6; c.stroke(); } kreis(c, w / 2, 375, 28, '#9c241c'); kreis(c, w / 2, 375, 17, '#b8382c'); }],
    schild: [360, 150, (c, w, h) => { voll(c, w, h, '#fbf7ea'); goldrand(c, w, h, 8); schrift(c, 'Руками', w / 2, 52, 40, '#6a2418'); schrift(c, 'не трогать!', w / 2, 102, 40, '#6a2418', { max: w - 30 }); }],
    broschuere: [150, 200, (c, w, h) => { voll(c, w, h, '#2f4a6b'); adler(c, w / 2, 72, 100); schrift(c, 'Большой', w / 2, 142, 22, '#f3d98a'); schrift(c, 'Кремлёвский', w / 2, 166, 20, '#f3d98a', { max: w - 16 }); schrift(c, 'дворец', w / 2, 188, 20, '#f3d98a'); }],
};
