// Maltafel Psychologische Fakultät (Galerie): Porträts (frei gemalt, keine Fotos), Zeitleiste, Karte, Anschlagbrett, Teppich, Kleinkram.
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

const LEUTE = {
    p_sechenov: ['Сеченов', { bart: 0.55, haar: '#5a4a3c', saat: 2 }],
    p_pavlov: ['Павлов', { bart: 0.75, haar: '#e8e4da', grund: '#64707c', saat: 3 }],
    p_bekhterev: ['Бехтерев', { bart: 0.85, haar: '#6a5644', wild: true, grund: '#6d5a48', saat: 4 }],
    p_vygotsky: ['Выготский', { haar: '#2e2018', grund: '#59667a', saat: 5 }],
    p_luria: ['Лурия', { haar: '#3a2a20', brille: true, grund: '#5a6e66', saat: 6 }],
    p_leontyev: ['Леонтьев', { haar: '#8a8078', brille: true, rock: '#3a3430', saat: 7 }],
    p_rubinshteyn: ['Рубинштейн', { haar: '#6a605a', brille: true, schnurr: true, grund: '#6a5a62', saat: 8 }],
    p_zeygarnik: ['Зейгарник', { frau: true, haar: '#3c2a22', rock: '#5c3440', grund: '#7a6a52', saat: 9 }],
    p_galperin: ['Гальперин', { glatze: true, haar: '#8c847a', brille: true, saat: 10 }],
    p_elkonin: ['Эльконин', { haar: '#6c6258', schnurr: true, grund: '#566a70', rock: '#3a3a40', saat: 11 }],
    p_bernshteyn: ['Бернштейн', { glatze: true, haar: '#4a4038', brille: true, schnurr: true, grund: '#6a6448', saat: 12 }],
    p_anokhin: ['Анохин', { haar: '#b8b2a8', grund: '#4e5e6e', saat: 13 }],
    p_ukhtomsky: ['Ухтомский', { bart: 1.1, haar: '#c8c2b4', rock: '#23242a', saat: 14 }],
    p_shpilreyn: ['Шпильрейн', { frau: true, haar: '#4a2e1e', rock: '#2f4a44', grund: '#6e6258', saat: 15 }],
    p_chelpanov: ['Челпанов', { bart: 0.45, haar: '#7a6248', schnurr: true, grund: '#4c5a4c', saat: 16 }],
};

const FELDER = {};
for (const [id, [name, o]] of Object.entries(LEUTE)) FELDER[id] = [220, 286, gelehrter(name, o)];

Object.assign(FELDER, {
    teppich: [760, 560, (c, w, h) => musterteppich(c, w, h, { grund: '#6e2b3a', rand: '#1f3048', hell: '#dccb9c', zier: '#b98a3f', felder: 3 })],
    lenta: [1400, 270, (c, w, h) => {
        voll(c, w, h, '#efe3c6'); strich(c, '#8a2f34', 9, [[50, 140], [w - 50, 140]]); form(c, '#8a2f34', [[w - 60, 122], [w - 22, 140], [w - 60, 158]]);
        schrift(c, 'ИСТОРИЯ ПСИХОЛОГИИ', w / 2, 34, 34, '#2a2118');
        [['1863', 'Сеченов'], ['1879', 'Вундт'], ['1904', 'Павлов'], ['1912', 'Институт'], ['1927', 'Зейгарник'], ['1936', 'Педология'], ['1950', 'Сессия'], ['1966', 'Факультет']].forEach(([j, t], i) => {
            const x = 110 + i * 166, oben = i % 2 === 0;
            strich(c, '#22365a', 4, [[x, 140], [x, oben ? 100 : 180]]); kreis(c, x, 140, 13, '#c9a75c'); kreis(c, x, 140, 6, '#22365a');
            schrift(c, j, x, oben ? 90 : 198, 28, '#8a2f34'); schrift(c, t, x, oben ? 60 : 232, 24, '#2a2118', { dick: 400, max: 150 });
        });
    }],
    karta: [760, 520, (c, w, h) => {
        verlauf(c, w, h, '#a9c6d8', '#98b8cc');
        form(c, '#c99a72', [[60, 190], [110, 120], [190, 150], [260, 90], [340, 110], [420, 70], [520, 100], [610, 80], [720, 140], [690, 200], [720, 270], [660, 290], [640, 350], [580, 330], [520, 370], [430, 350], [380, 420], [300, 410], [250, 370], [170, 390], [130, 330], [160, 280], [80, 260]]);
        form(c, '#b7c48e', [[70, 440], [150, 400], [300, 430], [420, 470], [620, 420], [740, 480], [740, 520], [70, 520]]);
        [['Москва', 190, 220, 1], ['Ленинград', 170, 160, 0], ['Харьков', 165, 300, 0], ['Ростов', 210, 335, 0], ['Самарканд', 340, 390, 0]].forEach(([t, x, y, s]) => { kreis(c, x, y, s ? 9 : 6, '#8a2f34'); schrift(c, t, x + 14, y, s ? 26 : 21, '#2a2118', { mitte: false }); });
        schrift(c, 'СССР', 470, 220, 66, 'rgba(60,30,20,.55)'); c.strokeStyle = '#6d5a42'; c.lineWidth = 8; c.strokeRect(4, 4, w - 8, h - 8);
    }],
    doska: [460, 380, (c, w, h) => {
        voll(c, w, h, '#a9774a'); const r = zufall(5);
        for (let i = 0; i < 900; i++) kreis(c, r() * w, r() * h, 1 + r() * 2, r() > 0.5 ? '#b9875a' : '#96683f');
        [[30, 30, 180, 150, '#f6f1e2', 'СЕМИНАР', 'среда, 16:00'], [240, 24, 190, 120, '#f2df9a', 'БИБЛИОТЕКА', '9–18'], [40, 205, 170, 140, '#cfe0ea', 'ЭКЗАМЕН', 'в июне'], [236, 175, 190, 170, '#f6f1e2', 'КРУЖОК', 'по пятницам']].forEach(([x, y, b, hh, f, a, z]) => {
            voll2(c, x + 5, y + 6, b, hh, 'rgba(0,0,0,.22)'); voll2(c, x, y, b, hh, f); schrift(c, a, x + b / 2, y + 36, 26, '#2a2118', { max: b - 16 }); schrift(c, z, x + b / 2, y + 76, 23, '#5a3a24', { dick: 400, max: b - 16 });
            for (let i = 0; i < 2 && y + 100 + i * 18 < y + hh - 8; i++) strich(c, '#9a9488', 3, [[x + 22, y + 104 + i * 18], [x + b - 22 - r() * 40, y + 104 + i * 18]]);
            kreis(c, x + b / 2, y + 9, 8, '#b23a34');
        });
    }],
    zifferblatt: [256, 256, (c, w, h) => {
        voll(c, w, h, '#b99a58'); kreis(c, w / 2, h / 2, w * 0.47, '#fbf6e8');
        for (let i = 1; i <= 12; i++) { const a = i / 12 * Math.PI * 2; schrift(c, String(i), w / 2 + Math.sin(a) * w * 0.37, h / 2 - Math.cos(a) * h * 0.37, 26, '#2a2118'); }
        strich(c, '#2a2118', 9, [[w / 2, h / 2], [w / 2 + 48, h / 2 - 28]]); strich(c, '#2a2118', 5, [[w / 2, h / 2], [w / 2, h / 2 - 82]]); kreis(c, w / 2, h / 2, 9, '#8a2f34');
    }],
    globus: [512, 256, (c, w, h) => {
        verlauf(c, w, h, '#6d9ab8', '#7fabc4', '#6d9ab8');
        [[90, 80, 55, 34], [130, 165, 28, 46], [270, 70, 40, 26], [290, 140, 34, 50], [360, 72, 90, 42], [420, 185, 34, 22]].forEach(([x, y, a, b]) => { c.fillStyle = '#c6a668'; c.beginPath(); c.ellipse(x, y, a, b, 0.2, 0, 7); c.fill(); });
        c.strokeStyle = 'rgba(255,255,255,.35)'; c.lineWidth = 2; for (let x = 0; x <= w; x += 64) strich(c, 'rgba(255,255,255,.35)', 2, [[x, 0], [x, h]]); for (let y = 32; y < h; y += 48) strich(c, 'rgba(255,255,255,.35)', 2, [[0, y], [w, y]]);
    }],
    pismo: [300, 400, (c, w, h) => {
        voll(c, w, h, '#f1e6c8'); schrift(c, 'В Совнарком СССР', w / 2, 40, 26, '#2a2118', { max: w - 30 }); const r = zufall(8);
        for (let y = 80; y < h - 70; y += 20) { const p = []; for (let x = 26; x < w - 26 - r() * 50; x += 9) p.push([x, y + Math.sin(x * 0.4 + y) * 2.6 + r() * 3]); strich(c, '#3a3a5a', 2, p); }
        schrift(c, 'Ив. Павлов', w - 90, h - 34, 27, '#22365a', { font: '"Segoe Script", cursive', dick: 400 });
    }],
    knizhka: [240, 320, (c, w, h) => {
        voll(c, w, h, '#2f5e56'); c.strokeStyle = '#e0c070'; c.lineWidth = 6; c.strokeRect(16, 16, w - 32, h - 32);
        schrift(c, 'А. Р. Лурия', w / 2, 62, 28, '#f4e6b8'); ['Маленькая', 'книжка', 'о большой', 'памяти'].forEach((t, i) => schrift(c, t, w / 2, 122 + i * 40, 33, '#fff6da', { max: w - 40 }));
    }],
    bukvar: [240, 320, (c, w, h) => {
        voll(c, w, h, '#c8553d'); voll2(c, 18, 18, w - 36, h - 36, '#f6efd8'); schrift(c, 'БУКВАРЬ', w / 2, 66, 44, '#8a2f34', { max: w - 50 });
        baum(c, 80, 250, 110); haus(c, 170, 250, 90); kreis(c, 190, 130, 24, '#f0c848'); voll2(c, 36, 250, w - 72, 14, '#7a9a54');
    }],
});
