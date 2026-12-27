// Russisches Museum: eigene, stark vereinfachte Andeutungen gemeinfreier Werke (Brjullow, Aiwasowski, Repin, Wasnezow, Malewitsch,
// Ikone des 12. Jahrhunderts). Keine fremden Bilddateien. Schilder ohne Betonungszeichen.
const GROESSE = 2048;
const A = { font: 'Arial' };

function korn(c, w, h, saat, n = 2600) {
    const r = zufall(saat);
    for (let i = 0; i < n; i++) { const x = r() * w, y = r() * h; strich(c, r() < 0.5 ? 'rgba(255,240,200,.07)' : 'rgba(20,10,0,.09)', 2 + r() * 2, [[x, y], [x + 4 + r() * 7, y + r() * 4 - 2]]); }
}
function oval(c, x, y, a, b, f, d = 0) { c.fillStyle = f; c.beginPath(); c.ellipse(x, y, a, b, d, 0, 7); c.fill(); }
function schein(c, x, y, r, f) { const g = c.createRadialGradient(x, y, 2, x, y, r); g.addColorStop(0, f); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(x - r, y - r, 2 * r, 2 * r); }
function mann(c, x, y, s, hemd, hose, neig = 0) {                 // Figur, Füße bei (x, y)
    c.save(); c.translate(x, y); c.rotate(neig);
    strich(c, hose, 9 * s, [[-6 * s, 0], [-2 * s, -30 * s]]); strich(c, hose, 9 * s, [[9 * s, 0], [3 * s, -30 * s]]);
    form(c, hemd, [[-11 * s, -30 * s], [11 * s, -30 * s], [13 * s, -66 * s], [-13 * s, -66 * s]]);
    oval(c, 2 * s, -76 * s, 9 * s, 10 * s, '#d8a880'); oval(c, 1 * s, -82 * s, 10 * s, 5 * s, '#5a3a22');
    strich(c, hemd, 6 * s, [[-9 * s, -60 * s], [-4 * s, -40 * s], [12 * s, -36 * s]]);
    c.restore();
}

// nach Aiwasowski „Die neunte Woge“: Morgensonne, große Welle, Schiffbrüchige auf einem Mast
function volna(c, w, h) {
    verlauf(c, w, h * 0.6, '#5a4a6a', '#f2b46a'); schein(c, w * 0.52, h * 0.3, w * 0.34, 'rgba(255,236,170,.95)'); kreis(c, w * 0.52, h * 0.3, w * 0.035, '#fff4c8');
    c.fillStyle = '#1f6a62'; c.fillRect(0, h * 0.52, w, h * 0.48);
    form(c, '#2a8a78', [[0, h * 0.34], [w * 0.1, h * 0.3], [w * 0.22, h * 0.38], [w * 0.3, h * 0.55], [w * 0.36, h * 0.72], [0, h * 0.8]]);
    strich(c, '#e8f4ee', 9, [[0, h * 0.34], [w * 0.1, h * 0.3], [w * 0.22, h * 0.38], [w * 0.27, h * 0.48]]);
    const r = zufall(21);
    for (let j = 0; j < 7; j++) for (let i = 0; i < 7; i++) { const x = (i + r() * 0.8) * w / 7, y = h * (0.6 + j * 0.06); form(c, j % 2 ? '#2f7f70' : '#175048', [[x, y + 14], [x + 34, y - 6 - j * 2], [x + 46, y + 2], [x + 80, y + 14]]); strich(c, 'rgba(235,245,238,.75)', 2.5, [[x + 22, y - 2 - j * 2], [x + 34, y - 6 - j * 2], [x + 46, y + 2]]); }
    strich(c, '#4a2c18', 15, [[w * 0.56, h * 0.88], [w * 0.9, h * 0.72]]); strich(c, '#3a2212', 9, [[w * 0.66, h * 0.93], [w * 0.74, h * 0.72]]);
    [[0.63, 0.83, '#a8362c'], [0.7, 0.8, '#e8e0d0'], [0.77, 0.77, '#3a5a8a'], [0.82, 0.76, '#7a5a30']].forEach(([x, y, f], i) => { oval(c, w * x, h * y, 11, 19, f, 0.4); kreis(c, w * x + 8, h * y - 24, 9, '#e2b48c'); if (i === 1) { strich(c, '#e2b48c', 5, [[w * x, h * y - 6], [w * x + 26, h * y - 46]]); form(c, '#c8382c', [[w * x + 24, h * y - 50], [w * x + 52, h * y - 56], [w * x + 30, h * y - 36]]); } });
    korn(c, w, h, 22);
}
// nach Repin „Die Wolgatreidler“: Männer ziehen an Riemen ein Lastschiff, Sandufer, breiter Fluss
function burlaki(c, w, h) {
    verlauf(c, w, h * 0.42, '#a8c4d0', '#e8ddbc');
    c.fillStyle = '#6a94a8'; c.fillRect(0, h * 0.42, w, h * 0.2);
    form(c, '#d6b878', [[0, h * 0.6], [w * 0.4, h * 0.56], [w, h * 0.66], [w, h], [0, h]]);
    form(c, '#7a5030', [[w * 0.78, h * 0.42], [w * 0.99, h * 0.4], [w * 0.95, h * 0.54], [w * 0.8, h * 0.54]]); strich(c, '#4a2c18', 5, [[w * 0.88, h * 0.1], [w * 0.88, h * 0.42]]); form(c, '#d8cfb8', [[w * 0.885, h * 0.14], [w * 0.95, h * 0.24], [w * 0.885, h * 0.34]]);
    const f = [['#8a6a4a', '#4a3a30'], ['#a89474', '#5a4a3a'], ['#c05a3a', '#3a4a5a'], ['#6a7a5a', '#4a3a2a'], ['#9a8a7a', '#3a3030'], ['#4a5a7a', '#5a4030'], ['#b8a47a', '#4a3a30']];
    f.forEach(([a, b], i) => mann(c, w * (0.1 + i * 0.085), h * (0.93 - i * 0.022), 1.9 - i * 0.09, a, b, -0.22));
    strich(c, '#3a2a1a', 3, [[w * 0.12, h * 0.56], [w * 0.4, h * 0.48], [w * 0.62, h * 0.47], [w * 0.88, h * 0.15]]);
    korn(c, w, h, 31);
}
// nach Wasnezow „Der Ritter am Scheideweg“: Reiter auf weißem Pferd vor einem Stein, Raben, Steppe
function vityaz(c, w, h) {
    verlauf(c, w, h * 0.55, '#8a92a0', '#e8c890'); c.fillStyle = '#7a6a40'; c.fillRect(0, h * 0.55, w, h * 0.45);
    const r = zufall(41); for (let i = 0; i < 220; i++) { const x = r() * w, y = h * (0.57 + r() * 0.42); strich(c, r() < 0.5 ? '#5a4a28' : '#a8965a', 2, [[x, y], [x + r() * 6 - 3, y - 7 - r() * 8]]); }
    form(c, '#8c8a82', [[w * 0.07, h * 0.9], [w * 0.11, h * 0.52], [w * 0.2, h * 0.45], [w * 0.31, h * 0.56], [w * 0.33, h * 0.9]]);
    [0.6, 0.67, 0.74].forEach((y, i) => strich(c, '#4a4840', 3, [[w * 0.13, h * y], [w * (0.27 - i * 0.02), h * y]]));
    // Pferd
    oval(c, w * 0.63, h * 0.66, w * 0.15, h * 0.1, '#e8e4d8');
    form(c, '#e8e4d8', [[w * 0.5, h * 0.66], [w * 0.44, h * 0.52], [w * 0.49, h * 0.47], [w * 0.55, h * 0.6]]); oval(c, w * 0.44, h * 0.53, w * 0.045, h * 0.035, '#e8e4d8', 0.5); form(c, '#e8e4d8', [[w * 0.46, h * 0.49], [w * 0.475, h * 0.44], [w * 0.495, h * 0.48]]);
    strich(c, '#c9c4b4', 8, [[w * 0.48, h * 0.48], [w * 0.55, h * 0.58]]); strich(c, '#d8d2c0', 10, [[w * 0.77, h * 0.63], [w * 0.82, h * 0.76], [w * 0.8, h * 0.86]]);
    [0.53, 0.58, 0.68, 0.74].forEach(x => strich(c, '#d8d4c6', 10, [[w * x, h * 0.7], [w * x, h * 0.92]]));
    // Reiter
    form(c, '#7a2a22', [[w * 0.6, h * 0.58], [w * 0.7, h * 0.58], [w * 0.69, h * 0.36], [w * 0.61, h * 0.37]]);
    oval(c, w * 0.645, h * 0.31, w * 0.035, h * 0.045, '#d8a880'); form(c, '#9aa0a8', [[w * 0.605, h * 0.29], [w * 0.645, h * 0.19], [w * 0.685, h * 0.29]]);
    oval(c, w * 0.69, h * 0.47, w * 0.04, h * 0.075, '#a8862a'); strich(c, '#5a3a20', 5, [[w * 0.565, h * 0.08], [w * 0.565, h * 0.62]]); form(c, '#c8ccd0', [[w * 0.55, h * 0.1], [w * 0.565, h * 0.02], [w * 0.58, h * 0.1]]);
    strich(c, '#7a2a22', 10, [[w * 0.66, h * 0.56], [w * 0.62, h * 0.72]]);
    [[0.14, 0.86], [0.36, 0.2], [0.87, 0.16]].forEach(([x, y]) => { form(c, '#15130f', [[w * x - 24, h * y - 8], [w * x, h * y + 3], [w * x + 26, h * y - 10], [w * x + 4, h * y + 10]]); });
    korn(c, w, h, 42);
}
// nach Brjullow „Der letzte Tag von Pompeji“: roter Himmel, Blitz, stürzende Statuen, fliehende Menschen
function pompei(c, w, h) {
    verlauf(c, w, h, '#1c0f10', '#4a2018'); schein(c, w * 0.3, h * 0.2, w * 0.45, 'rgba(230,80,30,.85)');
    strich(c, '#fff2c8', 7, [[w * 0.66, 0], [w * 0.6, h * 0.14], [w * 0.69, h * 0.19], [w * 0.62, h * 0.36]]);
    c.fillStyle = '#a8927a'; [[0.02, 0.2, 0.14], [0.8, 0.24, 0.18]].forEach(([x, y, b]) => { c.fillRect(w * x, h * y, w * b, h * 0.55); for (let i = 0; i < 4; i++) { c.fillStyle = '#8a7460'; c.fillRect(w * x + i * w * b / 4 + 4, h * y + 8, 6, h * 0.5); c.fillStyle = '#a8927a'; } });
    form(c, '#d8cfc0', [[w * 0.82, h * 0.16], [w * 0.9, h * 0.05], [w * 0.92, h * 0.1], [w * 0.87, h * 0.24]]);
    c.fillStyle = '#5a4434'; c.fillRect(0, h * 0.8, w, h * 0.2);
    const F = ['#c8a050', '#b8382c', '#e8dcc4', '#3a5a7a', '#8a5a8a', '#4a6a4a'];
    const r = zufall(51); for (let i = 0; i < 15; i++) { const x = w * (0.14 + r() * 0.72), y = h * (0.74 + r() * 0.22); mann(c, x, y, 1.0 + r() * 0.35, F[i % 6], '#4a3428', r() * 0.7 - 0.35); if (i % 3 === 0) strich(c, '#d8a880', 6, [[x - 6, y - 72], [x - 30, y - 104]]); }
    korn(c, w, h, 52, 2000);
}
function angel(c, w, h) {
    voll(c, w, h, '#c89a3a'); c.fillStyle = '#7a5a20'; c.strokeStyle = '#8a5a1c'; c.lineWidth = 10; c.strokeRect(12, 12, w - 24, h - 24);
    oval(c, w / 2, h * 0.42, w * 0.34, h * 0.3, '#5a3a18');
    form(c, '#6a2a20', [[w * 0.12, h - 18], [w * 0.28, h * 0.68], [w * 0.5, h * 0.62], [w * 0.72, h * 0.68], [w * 0.88, h - 18]]); form(c, '#2f4a5a', [[w * 0.3, h - 18], [w * 0.5, h * 0.72], [w * 0.62, h - 18]]);
    for (let i = 0; i < 17; i++) { const a = Math.PI * (0.95 + i * 0.07); strich(c, i % 2 ? '#f4d060' : '#8a5a20', 6, [[w / 2 + Math.cos(a) * w * 0.05, h * 0.3], [w / 2 + Math.cos(a) * w * 0.23, h * 0.36 + Math.sin(a) * h * 0.11], [w / 2 + Math.cos(a) * w * 0.22, h * 0.48]]); }
    c.fillStyle = '#d8a870'; c.fillRect(w * 0.45, h * 0.55, w * 0.1, h * 0.12);
    oval(c, w / 2, h * 0.43, w * 0.17, h * 0.16, '#e2b684');
    [-1, 1].forEach(s => { oval(c, w / 2 + s * w * 0.07, h * 0.42, w * 0.042, h * 0.018, '#f8f0e0'); kreis(c, w / 2 + s * w * 0.07, h * 0.42, w * 0.018, '#2a1808'); strich(c, '#6a3a18', 3, [[w / 2 + s * w * 0.12, h * 0.39], [w / 2 + s * w * 0.03, h * 0.385]]); });
    strich(c, '#9a5a3a', 3, [[w / 2, h * 0.41], [w * 0.49, h * 0.49]]); strich(c, '#8a2a20', 5, [[w * 0.46, h * 0.53], [w * 0.54, h * 0.53]]);
    korn(c, w, h, 61, 700);
}
function ikone(farbe, mantel, saat) { return (c, w, h) => { voll(c, w, h, farbe); c.strokeStyle = '#8a5a1c'; c.lineWidth = 9; c.strokeRect(10, 10, w - 20, h - 20); kreis(c, w / 2, h * 0.28, w * 0.2, '#e8c25a'); form(c, mantel, [[w * 0.22, h - 18], [w * 0.34, h * 0.4], [w * 0.66, h * 0.4], [w * 0.78, h - 18]]); oval(c, w / 2, h * 0.29, w * 0.11, h * 0.09, '#dcae78'); [-1, 1].forEach(s => kreis(c, w / 2 + s * w * 0.04, h * 0.28, 3, '#2a1808')); strich(c, '#dcae78', 7, [[w * 0.38, h * 0.6], [w * 0.52, h * 0.52]]); korn(c, w, h, saat, 400); }; }
function quadrat(c, w, h) { voll(c, w, h, '#ece6d6'); c.fillStyle = '#121110'; form(c, '#121110', [[w * 0.14, h * 0.15], [w * 0.86, h * 0.13], [w * 0.87, h * 0.86], [w * 0.13, h * 0.85]]); const r = zufall(71); for (let i = 0; i < 90; i++) { const x = w * (0.16 + r() * 0.66), y = h * (0.17 + r() * 0.64); strich(c, 'rgba(120,110,100,.28)', 1.2, [[x, y], [x + r() * 20 - 10, y + r() * 20 - 10]]); } korn(c, w, h, 72, 500); }
function skizze(c, w, h) { voll(c, w, h, '#f2ead8'); c.fillStyle = '#9ec4d4'; c.fillRect(0, 0, w, h * 0.55); c.fillStyle = '#2f7f70'; c.fillRect(0, h * 0.55, w, h * 0.45); kreis(c, w * 0.6, h * 0.3, w * 0.09, '#f8d870'); form(c, '#1f6a62', [[0, h * 0.6], [w * 0.25, h * 0.4], [w * 0.45, h * 0.62]]); strich(c, '#f0f8f4', 6, [[0, h * 0.6], [w * 0.25, h * 0.4]]); korn(c, w, h, 81, 500); }

function schild(t, z, f = '#fbf6e6', s = '#2a2118') { return (c, w, h) => { voll(c, w, h, f); c.strokeStyle = '#a8864a'; c.lineWidth = 4; c.strokeRect(3, 3, w - 6, h - 6); if (z) { schrift(c, t, w / 2, h * 0.34, h * 0.3, s, { font: 'Arial', max: w - 14 }); schrift(c, z, w / 2, h * 0.72, h * 0.23, s, { font: 'Arial', max: w - 14 }); } else schrift(c, t, w / 2, h / 2, h * 0.44, s, { font: 'Arial', max: w - 18 }); }; }

const FELDER = {
    pompei: [620, 440, pompei],
    volna: [560, 390, volna],
    burlaki: [640, 310, burlaki],
    vityaz: [520, 330, vityaz],
    angel: [270, 340, angel],
    ikona_a: [160, 230, ikone('#b98a32', '#8a2a22', 62)],
    ikona_b: [160, 230, ikone('#a84a2a', '#1f4a3a', 63)],
    quadrat: [300, 300, quadrat],
    skizze: [260, 200, skizze],
    s_pompei: [380, 100, schild('Брюллов «Последний день Помпеи»', 'нарисовано по мотивам')],
    s_volna: [320, 100, schild('Айвазовский «Девятый вал»', 'нарисовано по мотивам')],
    s_burlaki: [340, 100, schild('Репин «Бурлаки на Волге»', 'нарисовано по мотивам')],
    s_vityaz: [340, 100, schild('Васнецов «Витязь на распутье»', 'нарисовано по мотивам')],
    s_angel: [320, 100, schild('Икона «Ангел Златые власы»', 'нарисовано по мотивам')],
    s_quadrat: [320, 100, schild('Малевич «Чёрный квадрат»', 'нарисовано по мотивам')],
    vyveska: [560, 90, schild('РУССКИЙ МУЗЕЙ', '', '#1f3a5a', '#f6e7c0')],
    audio: [300, 90, schild('АУДИОГИД', '', '#1f3a5a', '#f6e7c0')],
    ne_trogat: [300, 110, schild('НЕ ТРОГАТЬ!', '', '#fff', '#a8231c')],
    buklet: [120, 160, (c, w, h) => { voll(c, w, h, '#24486a'); schrift(c, 'РУССКИЙ', w / 2, 34, 22, '#f6e7c0', A); schrift(c, 'МУЗЕЙ', w / 2, 62, 22, '#f6e7c0', A); c.fillStyle = '#e8d9b4'; c.fillRect(18, 84, w - 36, 58); }],
    plan: [300, 220, (c, w, h) => { voll(c, w, h, '#f6efdc'); schrift(c, 'ПЛАН МУЗЕЯ', w / 2, 26, 24, '#1f3a5a', A); c.strokeStyle = '#1f3a5a'; c.lineWidth = 3; c.strokeRect(24, 50, w - 48, h - 74); [[24, 50, 90, 70], [114, 50, 90, 70], [24, 120, 120, 76], [204, 50, 72, 146]].forEach(([x, y, a, b]) => c.strokeRect(x, y, a, b)); kreis(c, 170, 165, 8, '#c0392b'); schrift(c, 'Вы здесь', 170, 184, 15, '#c0392b', A); }],
};
