// Maltafel der Polizeiwache: Schilder, Stadtplan, Aushang, acht erfundene Gesichter für die Fotowand, Papiere.
const GROESSE = 1024;

// Ein Gesicht ohne reale Vorlage. art: bart, schnurr, brille, glatze, muetze, tuch, zoepfe, lang
function gesicht(c, w, h, { grund, haut = '#eec3a2', haar = '#5a3a24', kleid, art = {} }) {
    voll(c, w, h, grund);
    const x = w / 2, y = h * 0.43, r = w * 0.22;
    if (art.lang) { c.fillStyle = haar; c.beginPath(); c.ellipse(x, y + r * 0.7, r * 1.35, r * 2.0, 0, 0, 7); c.fill(); }
    if (art.zoepfe) [-1, 1].forEach(s => { for (let i = 0; i < 4; i++) kreis(c, x + s * r * (1.15 + i * 0.05), y + r * (0.3 + i * 0.5), r * 0.3, haar); kreis(c, x + s * r * 1.34, y + r * 2.15, r * 0.14, '#d8433a'); });
    if (art.tuch) { c.fillStyle = art.tuch; c.beginPath(); c.ellipse(x, y + r * 0.2, r * 1.42, r * 1.7, 0, 0, 7); c.fill(); }
    c.fillStyle = kleid; c.beginPath(); c.ellipse(x, h * 1.04, w * 0.42, h * 0.33, 0, 0, 7); c.fill();
    c.fillStyle = haut; c.fillRect(x - r * 0.35, y + r * 0.6, r * 0.7, r * 0.95);
    c.beginPath(); c.ellipse(x, y, r, r * 1.2, 0, 0, 7); c.fill();
    if (art.glatze) { c.fillStyle = 'rgba(255,255,255,.45)'; c.beginPath(); c.ellipse(x - r * 0.3, y - r * 0.75, r * 0.3, r * 0.14, -0.5, 0, 7); c.fill(); strich(c, haar, r * 0.16, [[x - r * 0.98, y], [x - r * 0.88, y - r * 0.35]]); strich(c, haar, r * 0.16, [[x + r * 0.98, y], [x + r * 0.88, y - r * 0.35]]); }
    else if (art.muetze) { c.fillStyle = art.muetze; c.beginPath(); c.ellipse(x, y - r * 0.55, r * 1.18, r * 1.0, 0, Math.PI, 0); c.fill(); c.fillRect(x - r * 1.18, y - r * 0.6, r * 2.36, r * 0.3); kreis(c, x, y - r * 1.62, r * 0.28, '#fff6ea'); }
    else if (art.tuch) { c.fillStyle = art.tuch; c.beginPath(); c.ellipse(x, y - r * 0.62, r * 1.12, r * 0.85, 0, Math.PI, 0); c.fill(); form(c, art.tuch, [[x - r * 0.35, y + r * 1.35], [x + r * 0.35, y + r * 1.35], [x, y + r * 2.1]]); }
    else { c.fillStyle = haar; c.beginPath(); c.ellipse(x, y - r * 0.58, r * 1.07, r * 0.8, 0, Math.PI, 0); c.fill(); }
    [-1, 1].forEach(s => { kreis(c, x + s * r * 0.38, y, r * 0.11, '#33241a'); strich(c, haar, r * 0.08, [[x + s * r * 0.2, y - r * 0.28], [x + s * r * 0.55, y - r * 0.3]]);
        if (art.brille) { c.strokeStyle = '#1d1d22'; c.lineWidth = r * 0.11; c.beginPath(); c.arc(x + s * r * 0.4, y, r * 0.3, 0, 7); c.stroke(); } });
    if (art.brille) strich(c, '#1d1d22', r * 0.1, [[x - r * 0.1, y], [x + r * 0.1, y]]);
    strich(c, '#b57f64', r * 0.09, [[x, y + r * 0.1], [x - r * 0.1, y + r * 0.42], [x + r * 0.05, y + r * 0.45]]);
    c.strokeStyle = '#9c4038'; c.lineWidth = r * 0.11; c.beginPath(); c.arc(x, y + r * 0.52, r * 0.3, 0.35, Math.PI - 0.35); c.stroke();
    if (art.bart) { c.fillStyle = haar; c.beginPath(); c.moveTo(x - r * 0.95, y + r * 0.2); c.quadraticCurveTo(x - r * 0.9, y + r * 1.75, x, y + r * 1.8); c.quadraticCurveTo(x + r * 0.9, y + r * 1.75, x + r * 0.95, y + r * 0.2); c.quadraticCurveTo(x + r * 0.5, y + r * 0.7, x, y + r * 0.62); c.quadraticCurveTo(x - r * 0.5, y + r * 0.7, x - r * 0.95, y + r * 0.2); c.fill(); strich(c, '#9c4038', r * 0.12, [[x - r * 0.25, y + r * 0.85], [x + r * 0.25, y + r * 0.85]]); }
    if (art.schnurr) { c.fillStyle = haar; [-1, 1].forEach(s => { c.beginPath(); c.ellipse(x + s * r * 0.28, y + r * 0.58, r * 0.36, r * 0.15, s * 0.3, 0, 7); c.fill(); }); }
    c.strokeStyle = '#ffffff'; c.lineWidth = w * 0.06; c.strokeRect(w * 0.03, w * 0.03, w - w * 0.06, h - w * 0.06);
}
const P = (o) => [128, 165, (c, w, h) => gesicht(c, w, h, o)];

const FELDER = {
    p1: P({ grund: '#c9d5dc', haar: '#4a3022', kleid: '#2f5f9e', art: { bart: true } }),                     // Bart, blaue Jacke, ohne Brille
    p2: P({ grund: '#dcd3bf', haar: '#8a5a2e', kleid: '#4f8a52', art: { bart: true, brille: true } }),       // Bart, Brille, grüner Pullover
    p3: P({ grund: '#cfd6c6', haar: '#2a2422', kleid: '#8b9096', art: { schnurr: true } }),                  // Schnurrbart, graues Sakko
    p4: P({ grund: '#d8cbd6', haar: '#6a5a4c', kleid: '#b8463a', art: { glatze: true, brille: true } }),     // Glatze, Brille, roter Pulli
    p5: P({ grund: '#c5d8cf', haar: '#3a2418', kleid: '#e8e0d0', art: { muetze: '#c22f2a', lang: true } }),  // Frau mit roter Mütze
    p6: P({ grund: '#d6c9b4', haar: '#e5c268', kleid: '#6a4f8a', art: { lang: true, brille: true } }),       // lange helle Haare, Brille
    p7: P({ grund: '#bfd0e0', haar: '#d8d4cc', kleid: '#6b5a4a', haut: '#e8c0a4', art: { tuch: '#c96a78' } }),   // Großmutter mit Kopftuch
    p8: P({ grund: '#dbd2c2', haar: '#a8622e', kleid: '#e8b93a', art: { zoepfe: true } }),                   // Mädchen mit Zöpfen, gelbe Jacke
    fototitel: [384, 48, (c, w, h) => { voll(c, w, h, '#f4eeda'); schrift(c, 'ФОТОРОБОТ', w / 2, h / 2, 30, '#23304a', { max: w - 30 }); }],
    stol: [360, 68, (c, w, h) => { voll(c, w, h, '#2f4f74'); schrift(c, 'СТОЛ НАХОДОК', w / 2, h / 2, 36, '#f6f2e2', { max: w - 30 }); }],
    dch: [360, 60, (c, w, h) => { voll(c, w, h, '#2f4f74'); schrift(c, 'ДЕЖУРНАЯ ЧАСТЬ', w / 2, h / 2, 32, '#f6f2e2', { max: w - 30 }); }],
    karta: [360, 252, (c, w, h) => { voll(c, w, h, '#e8e0c4'); const r = zufall(8);
        for (let i = 0; i < 34; i++) { c.fillStyle = ['#d8c9a0', '#cfd9b0', '#e2cfae'][i % 3]; c.fillRect(r() * w, r() * h, 25 + r() * 55, 20 + r() * 40); }
        strich(c, '#7fb0cc', 20, [[0, h * 0.75], [w * 0.3, h * 0.6], [w * 0.55, h * 0.78], [w, h * 0.55]]);
        [[0, 0.3, 1, 0.34], [0.35, 0, 0.42, 1], [0.7, 0, 0.6, 1], [0, 0.9, 1, 0.1]].forEach(([a, b, x, y]) => strich(c, '#fbf7ea', 9, [[a * w, b * h], [x * w, y * h]]));
        c.strokeStyle = '#c04a3a'; c.lineWidth = 5; c.beginPath(); c.arc(w * 0.46, h * 0.45, 80, 0, 7); c.stroke(); kreis(c, w * 0.46, h * 0.45, 12, '#a63d32');
        [[0.2, 0.2], [0.75, 0.3], [0.62, 0.7]].forEach(([a, b]) => { kreis(c, a * w, b * h, 9, '#2f5f9e'); });
        voll(c, 0, 0, '#000'); schrift(c, 'МОСКВА · КИТАЙ-ГОРОД', w / 2, 20, 22, '#3a3020', { max: w - 20 }); }],
    plakat: [200, 262, (c, w, h) => { voll(c, w, h, '#f7f3e6'); voll(c, w, 64, '#b23a34'); schrift(c, 'ВНИМАНИЕ!', w / 2, 38, 26, '#fff', { max: w - 16 });
        schrift(c, 'Полиция', w / 2, 100, 30); schrift(c, '102', w / 2, 146, 56, '#1f4f8a'); schrift(c, 'или 112', w / 2, 192, 28); schrift(c, 'с мобильного', w / 2, 232, 20, '#555', { dick: 400, max: w - 16 }); }],
    obyavleniya: [320, 240, (c, w, h) => { voll(c, w, h, '#b98a58'); const r = zufall(5);
        c.save(); c.scale(w / 360, h / 270); [['#fdfbf2', 18, 20, 100, 120], ['#f5e7a6', 135, 30, 92, 92], ['#d8e8f4', 245, 18, 96, 130], ['#fdfbf2', 30, 160, 130, 90], ['#f0c8c8', 190, 150, 110, 98]].forEach(([f, x, y, b, hh], i) => {
            c.fillStyle = f; c.fillRect(x, y, b, hh); for (let k = 0; k < 6; k++) { c.fillStyle = '#8a8a86'; c.fillRect(x + 10, y + 16 + k * 14, b * (0.45 + r() * 0.35), 4); } kreis(c, x + b / 2, y + 8, 6, '#c23f34'); });
        schrift(c, 'Пропал кот', 70, 40, 16); c.restore(); }],
    kalender: [160, 200, (c, w, h) => { voll(c, w, h, '#fbf8ee'); voll(c, w, 52, '#2f4f74'); schrift(c, 'ДЕКАБРЬ', w / 2, 28, 24, '#fff', { max: w - 10 });
        schrift(c, '26', w / 2, 118, 82, '#222'); schrift(c, 'суббота', w / 2, 178, 22, '#666', { dick: 400 }); }],
    blankpapier: [130, 169, (c, w, h) => { voll(c, w, h, '#fdfbf4'); schrift(c, 'ЗАЯВЛЕНИЕ', w / 2, 24, 18, '#2a2118', { max: w - 10 }); for (let i = 0; i < 9; i++) { c.fillStyle = '#8f8f8a'; c.fillRect(14, 46 + i * 11, i % 4 === 3 ? 56 : 100, 2); } strich(c, '#24408a', 2, [[76, 154], [90, 147], [96, 158], [116, 150]]); }],
    passbild: [130, 180, (c, w, h) => { voll(c, w, h, '#7e2a2e'); schrift(c, 'REISEPASS', w / 2, 40, 17, '#e8d28a', { font: 'Arial' }); c.strokeStyle = '#e8d28a'; c.lineWidth = 3; c.beginPath(); c.arc(w / 2, 100, 28, 0, 7); c.stroke(); strich(c, '#e8d28a', 3, [[w / 2 - 28, 100], [w / 2 + 28, 100]]); strich(c, '#e8d28a', 3, [[w / 2, 72], [w / 2, 128]]); schrift(c, 'MUSTER', w / 2, 152, 16, '#e8d28a', { font: 'Arial' }); }],
    bildschirm: [256, 176, (c, w, h) => { voll(c, w, h, '#dce7f2'); voll(c, w, 34, '#2f4f74'); schrift(c, 'КУСП № 1042', 16, 18, 20, '#fff', { mitte: false });
        const r = zufall(12); for (let i = 0; i < 9; i++) { c.fillStyle = '#5c6a7a'; c.fillRect(18, 50 + i * 18, 60 + r() * 200, 5); } c.fillStyle = '#b23a34'; c.fillRect(18, 194, 70, 14); }],
    schild: [260, 80, (c, w, h) => { voll(c, w, h, '#f4eeda'); schrift(c, 'СЛЕДОВАТЕЛЬ', w / 2, 30, 30, '#23304a', { max: w - 16 }); schrift(c, 'кабинет 3', w / 2, 60, 22, '#555', { dick: 400 }); }],
    bild: [260, 186, (c, w, h) => { verlauf(c, w, h, '#9cc4e4', '#eee6d2'); tanne(c, 50, h - 20, 150); tanne(c, 280, h - 15, 130); c.fillStyle = '#a63d32'; c.fillRect(120, 90, 90, 100); form(c, '#3f6a4a', [[110, 92], [220, 92], [165, 40]]); kreis(c, 165, 36, 6, '#d8433a'); voll(c, 0, 0, '#000'); c.fillStyle = '#fff'; c.fillRect(0, h - 36, w, 36); }],
};
