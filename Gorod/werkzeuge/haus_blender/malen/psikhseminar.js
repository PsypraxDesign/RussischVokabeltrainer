// Maltafel Seminarraum der Psychologischen Fakultät: Wandtafel, Leinwand, Poster, Karte Usbekistans, Porträts (frei gemalt), Kleinkram.
const GROESSE = 2048;

// Gemaltes Brustbild im Stil eines Ölporträts: Kennzeichen grob (Bart, Brille, Frisur, Kleidung), Namensschild darunter.
function gelehrter(name, o) {
    return (c, w, h) => {
        const { grund = '#5c6b58', haar = '#4a3626', haut = '#e4b894', rock = '#2e3038', frau = false, glatze = false, bart = 0, schnurr = false, brille = false, wild = false, saat = 1 } = o;
        const r = zufall(saat), x = w / 2, y = h * 0.37, k = w * 0.19;
        verlauf(c, w, h, grund, '#2b2a24');
        for (let i = 0; i < 260; i++) { c.fillStyle = `rgba(${r() > 0.5 ? '255,240,210' : '0,0,0'},.05)`; c.beginPath(); c.ellipse(r() * w, r() * h, 3 + r() * 14, 2 + r() * 6, r() * 3, 0, 7); c.fill(); }
        if (frau) { c.fillStyle = haar; c.beginPath(); c.ellipse(x, y + k * 0.15, k * 1.35, k * 1.5, 0, 0, 7); c.fill(); }
        if (wild) { c.fillStyle = haar; c.beginPath(); c.ellipse(x, y - k * 0.1, k * 1.45, k * 1.3, 0, 0, 7); c.fill(); }
        c.fillStyle = rock; c.beginPath(); c.ellipse(x, h * 0.92, w * 0.42, h * 0.3, 0, 0, 7); c.fill();
        form(c, '#f2eee2', [[x - k * 0.5, y + k * 1.45], [x, y + k * 2.3], [x + k * 0.5, y + k * 1.45]]);
        if (!frau) form(c, '#6a2f2a', [[x - k * 0.1, y + k * 1.7], [x + k * 0.1, y + k * 1.7], [x + k * 0.16, y + k * 2.5], [x, y + k * 2.75], [x - k * 0.16, y + k * 2.5]]);
        c.fillStyle = haut; c.fillRect(x - k * 0.34, y + k * 0.7, k * 0.68, k * 0.8);
        kreis(c, x - k * 0.98, y + k * 0.05, k * 0.2, haut); kreis(c, x + k * 0.98, y + k * 0.05, k * 0.2, haut);
        c.fillStyle = haut; c.beginPath(); c.ellipse(x, y, k, k * 1.25, 0, 0, 7); c.fill();
        c.fillStyle = 'rgba(120,60,30,.18)'; c.beginPath(); c.ellipse(x + k * 0.45, y + k * 0.1, k * 0.5, k * 1.05, 0, 0, 7); c.fill();
        c.fillStyle = haar;
        if (glatze) { [-1, 1].forEach(s => { c.beginPath(); c.ellipse(x + s * k * 0.92, y - k * 0.25, k * 0.24, k * 0.6, s * 0.2, 0, 7); c.fill(); }); }
        else {
            c.beginPath(); c.ellipse(x, y - k * 0.62, k * 1.07, k * 0.78, 0, Math.PI, 0); c.fill();
            form(c, haar, [[x - k * 1.05, y - k * 0.62], [x - k * 0.2, y - k * 1.0], [x + k * 0.9, y - k * 0.62], [x + k * 1.05, y - k * 0.2], [x + k * 0.55, y - k * 0.72], [x - k * 0.5, y - k * 0.6], [x - k * 1.0, y - k * 0.1]]);
        }
        [-1, 1].forEach(s => {
            strich(c, haar, k * 0.09, [[x + s * k * 0.17, y - k * 0.24], [x + s * k * 0.62, y - k * 0.28]]);
            c.fillStyle = '#f4ece0'; c.beginPath(); c.ellipse(x + s * k * 0.39, y - k * 0.04, k * 0.17, k * 0.09, 0, 0, 7); c.fill();
            kreis(c, x + s * k * 0.39, y - k * 0.04, k * 0.08, '#35261c');
            if (brille) { c.strokeStyle = '#1f1d20'; c.lineWidth = k * 0.075; c.beginPath(); c.arc(x + s * k * 0.39, y - k * 0.03, k * 0.28, 0, 7); c.stroke(); }
        });
        if (brille) strich(c, '#1f1d20', k * 0.07, [[x - k * 0.11, y - k * 0.06], [x + k * 0.11, y - k * 0.06]]);
        strich(c, 'rgba(120,65,40,.8)', k * 0.07, [[x + k * 0.02, y - k * 0.05], [x + k * 0.13, y + k * 0.4], [x - k * 0.08, y + k * 0.45]]);
        strich(c, '#9a4a40', k * 0.1, [[x - k * 0.3, y + k * 0.76], [x, y + k * 0.8], [x + k * 0.3, y + k * 0.76]]);
        c.fillStyle = haar;
        if (bart) {
            c.beginPath(); c.moveTo(x - k * 0.95, y + k * 0.25); c.quadraticCurveTo(x - k * 0.9, y + k * (1.1 + bart), x, y + k * (1.2 + bart * 1.2)); c.quadraticCurveTo(x + k * 0.9, y + k * (1.1 + bart), x + k * 0.95, y + k * 0.25);
            c.quadraticCurveTo(x + k * 0.5, y + k * 0.95, x, y + k * 0.62); c.quadraticCurveTo(x - k * 0.5, y + k * 0.95, x - k * 0.95, y + k * 0.25); c.fill();
        }
        if (bart || schnurr) { c.beginPath(); c.ellipse(x - k * 0.22, y + k * 0.62, k * 0.3, k * 0.11, 0.25, 0, 7); c.fill(); c.beginPath(); c.ellipse(x + k * 0.22, y + k * 0.62, k * 0.3, k * 0.11, -0.25, 0, 7); c.fill(); }
        voll2(c, 0, h * 0.875, w, h * 0.125, '#c9a75c'); c.strokeStyle = '#7a5f2a'; c.lineWidth = 3; c.strokeRect(3, h * 0.875 + 3, w - 6, h * 0.125 - 6);
        schrift(c, name, x, h * 0.94, h * 0.075, '#2a1f10', { max: w - 16 });
    };
}
function voll2(c, x, y, w, h, f) { c.fillStyle = f; c.fillRect(x, y, w, h); }

const FELDER = {};
for (const [id, name, o] of [['p_vygotsky', 'Выготский', { haar: '#2e2018', grund: '#59667a', saat: 5 }], ['p_luria', 'Лурия', { haar: '#3a2a20', brille: true, grund: '#5a6e66', saat: 6 }],
    ['p_leontyev', 'Леонтьев', { haar: '#8a8078', brille: true, rock: '#3a3430', saat: 7 }], ['p_rubinshteyn', 'Рубинштейн', { haar: '#6a605a', brille: true, schnurr: true, grund: '#6a5a62', saat: 8 }],
    ['p_galperin', 'Гальперин', { glatze: true, haar: '#8c847a', brille: true, saat: 10 }], ['p_elkonin', 'Эльконин', { haar: '#6c6258', schnurr: true, grund: '#566a70', rock: '#3a3a40', saat: 11 }]])
    FELDER[id] = [220, 286, gelehrter(name, o)];

Object.assign(FELDER, {
    doska: [1100, 500, (c, w, h) => {
        voll(c, w, h, '#2e4a3c'); const r = zufall(3);
        for (let i = 0; i < 500; i++) { c.fillStyle = 'rgba(255,255,255,.035)'; c.beginPath(); c.ellipse(r() * w, r() * h, 8 + r() * 40, 2 + r() * 6, r(), 0, 7); c.fill(); }
        const kreide = '#eef2e8';
        schrift(c, 'ПСИХОЛОГИЯ', w / 2, 66, 60, kreide, { dick: 400 });
        strich(c, kreide, 4, [[300, 105], [800, 105]]);
        ['память', 'внимание', 'мышление', 'речь'].forEach((t, i) => schrift(c, '• ' + t, 70, 180 + i * 70, 46, kreide, { mitte: false, dick: 400 }));
        c.strokeStyle = kreide; c.lineWidth = 4;
        [70, 125, 180].forEach(rad => { c.beginPath(); c.arc(730, 310, rad, 0, 7); c.stroke(); });
        schrift(c, 'могу сам', 730, 312, 32, kreide, { dick: 400 }); schrift(c, 'с помощью', 730, 212, 30, '#f4df8a', { dick: 400 }); schrift(c, 'пока не могу', 730, 152, 26, '#cfd8d0', { dick: 400 });
    }],
    ekran: [760, 500, (c, w, h) => {
        voll(c, w, h, '#f7f6f0'); voll2(c, 0, 0, w, 88, '#4a2a5a'); schrift(c, 'Семинар: Как учится ребёнок?', w / 2, 46, 36, '#fdf8ff', { max: w - 40 });
        [['ИГРА', '#c8553d'], ['УЧЁБА', '#3f6e8c'], ['ТРУД', '#5f8a4a']].forEach(([t, f], i) => { const x = 60 + i * 230; voll2(c, x, 190, 180, 120, f); schrift(c, t, x + 90, 250, 40, '#fff'); if (i < 2) form(c, '#6a6470', [[x + 190, 232], [x + 222, 250], [x + 190, 268]]); });
        schrift(c, 'Что ведёт развитие в каждом возрасте?', w / 2, 400, 30, '#2a2118', { max: w - 40, dick: 400 });
    }],
    tablitsa: [420, 520, (c, w, h) => {
        voll(c, w, h, '#f6f1e2'); schrift(c, 'ТАБЛИЦА УМНОЖЕНИЯ', w / 2, 34, 30, '#8a2f34', { max: w - 20 });
        for (let i = 0; i < 5; i++) for (let j = 0; j < 9; j++) { const a = i + 2; schrift(c, `${a}×${j + 1}=${a * (j + 1)}`, 46 + i * 82, 92 + j * 47, 21, i % 2 ? '#22365a' : '#2a2118', { dick: 400 }); }
    }],
    plakat: [420, 560, (c, w, h) => {
        voll(c, w, h, '#f2e4c4'); schrift(c, 'ПАМЯТЬ', w / 2, 52, 52, '#4a2a5a');
        c.fillStyle = '#d9a29a'; c.beginPath(); c.ellipse(w / 2, 270, 150, 120, 0, 0, 7); c.fill();
        const r = zufall(9); for (let i = 0; i < 26; i++) { const x = 90 + r() * 240, y = 180 + r() * 180; strich(c, '#a8605a', 7, [[x, y], [x + 25, y - 12], [x + 48, y + 6]]); }
        schrift(c, 'Повторяй!', w / 2, 450, 40, '#2a2118'); schrift(c, 'Спи достаточно!', w / 2, 505, 34, '#2a2118', { dick: 400 });
    }],
    karta: [640, 440, (c, w, h) => {
        voll(c, w, h, '#e6dcc0'); schrift(c, 'УЗБЕКИСТАН', w / 2, 40, 40, '#2a2118');
        form(c, '#c6a668', [[60, 190], [170, 110], [260, 120], [290, 190], [380, 240], [420, 200], [480, 230], [520, 190], [600, 230], [540, 270], [470, 265], [440, 310], [470, 370], [420, 400], [360, 350], [300, 340], [240, 270], [150, 280], [110, 240]]);
        [['Ташкент', 452, 262], ['Самарканд', 385, 325], ['Фергана', 565, 218], ['Бухара', 250, 286], ['Хива', 160, 205]].forEach(([t, x, y]) => { kreis(c, x, y, 7, '#8a2f34'); schrift(c, t, x, y - 22, 22, '#2a2118'); });
        schrift(c, 'Экспедиция 1931–1932', w / 2, h - 22, 24, '#5a3a24', { dick: 400 }); c.strokeStyle = '#6d5a42'; c.lineWidth = 8; c.strokeRect(4, 4, w - 8, h - 8);
    }],
    zifferblatt: [256, 256, (c, w, h) => {
        voll(c, w, h, '#c9ccd0'); kreis(c, w / 2, h / 2, w * 0.47, '#fbf9f2');
        for (let i = 1; i <= 12; i++) { const a = i / 12 * Math.PI * 2; schrift(c, String(i), w / 2 + Math.sin(a) * w * 0.37, h / 2 - Math.cos(a) * h * 0.37, 26, '#2a2118'); }
        strich(c, '#2a2118', 9, [[w / 2, h / 2], [w / 2 - 44, h / 2 - 34]]); strich(c, '#2a2118', 5, [[w / 2, h / 2], [w / 2, h / 2 - 82]]); kreis(c, w / 2, h / 2, 9, '#8a2f34');
    }],
    kartinki: [384, 128, (c, w, h) => {
        voll(c, w, h, '#fbf8ee'); baum(c, 64, 112, 90); haus(c, 192, 112, 80); kreis(c, 320, 66, 34, '#f0c848'); strich(c, '#c9c2ae', 4, [[128, 0], [128, h]]); strich(c, '#c9c2ae', 4, [[256, 0], [256, h]]);
    }],
    kompyuter: [320, 200, (c, w, h) => {
        verlauf(c, w, h, '#3a5a8a', '#1f2f4a'); voll2(c, 24, 26, 190, 130, '#f4f4f0'); for (let i = 0; i < 6; i++) voll2(c, 36, 44 + i * 18, 150 - (i % 3) * 30, 6, '#8a94a8'); voll2(c, 236, 40, 60, 60, '#d9a84a');
    }],
    kniga: [240, 320, (c, w, h) => {
        voll(c, w, h, '#7a2f3c'); c.strokeStyle = '#e0c070'; c.lineWidth = 5; c.strokeRect(16, 16, w - 32, h - 32);
        schrift(c, 'Л. С. Выготский', w / 2, 70, 25, '#f4e6b8', { max: w - 36 }); ['Мышление', 'и речь'].forEach((t, i) => schrift(c, t, w / 2, 150 + i * 46, 38, '#fff6da', { max: w - 40 }));
    }],
    uchebnik: [240, 320, (c, w, h) => {
        voll(c, w, h, '#3f6e8c'); voll2(c, 20, 50, w - 40, 90, '#f6efd8'); schrift(c, 'Психология', w / 2, 80, 34, '#22365a', { max: w - 50 }); schrift(c, 'учебник', w / 2, 118, 26, '#22365a', { dick: 400 }); kreis(c, w / 2, 220, 52, '#d9a84a'); kreis(c, w / 2, 220, 26, '#f6efd8');
    }],
    bukvar: [240, 320, (c, w, h) => {
        voll(c, w, h, '#c8553d'); voll2(c, 18, 18, w - 36, h - 36, '#f6efd8'); schrift(c, 'БУКВАРЬ', w / 2, 66, 44, '#8a2f34', { max: w - 50 });
        baum(c, 80, 250, 110); haus(c, 170, 250, 90); kreis(c, 190, 130, 24, '#f0c848'); voll2(c, 36, 250, w - 72, 14, '#7a9a54');
    }],
    teppich: [640, 640, (c, w, h) => { voll(c, w, h, '#d9c9a0'); [[310, '#5f8a8a'], [260, '#d9c9a0'], [225, '#b8705a'], [180, '#e8dcc0']].forEach(([r, f]) => kreis(c, w / 2, h / 2, r, f)); }],
});
