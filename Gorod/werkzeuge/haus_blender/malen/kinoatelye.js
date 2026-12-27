// Maltafel Filmatelier (kinoatelye): gemalte Kulissen (Meer, Hafenstadt), eigenes Plakat, Porträt Eisensteins, Filmklappe, Filmstreifen.
// Alles selbst gemalt; keine Original-Einstellungen und keine Originalplakate.
const GROESSE = 2048;
const pf = (c, x, y, rx, ry, f, a = 0) => { c.fillStyle = f; c.beginPath(); c.ellipse(x, y, rx, ry, a, 0, 7); c.fill(); };

// Meereskulisse: Himmel, Wolken, Horizont, Wellen, fern die Küste
function meer(c, w, h) {
    verlauf(c, w, h * 0.62, '#7d93a8', '#b9c6cc', '#e6d8bc');
    const r = zufall(5);
    for (let i = 0; i < 26; i++) wolke(c, r() * w, 40 + r() * h * 0.34, 90 + r() * 130, 'rgba(244,240,232,.55)');
    c.fillStyle = '#6d7a72'; c.beginPath(); c.moveTo(0, h * 0.62);
    for (let x = 0; x <= w; x += 60) c.lineTo(x, h * 0.62 - 18 - (x > w * 0.68 ? 34 : 6) * (0.6 + r() * 0.6));
    c.lineTo(w, h * 0.62); c.closePath(); c.fill();
    const g = c.createLinearGradient(0, h * 0.62, 0, h); g.addColorStop(0, '#5f7f8c'); g.addColorStop(1, '#22414f'); c.fillStyle = g; c.fillRect(0, h * 0.62, w, h * 0.38);
    for (let i = 0; i < 700; i++) { const y = h * 0.63 + r() * r() * h * 0.36, x = r() * w, l = 8 + (y - h * 0.6) * 0.14 * r(); strich(c, r() > 0.6 ? 'rgba(220,232,232,.55)' : 'rgba(20,50,62,.5)', 1.5 + (y - h * 0.6) * 0.008, [[x, y], [x + l, y - 2], [x + l * 2, y]]); }
    // Möwen
    for (let i = 0; i < 7; i++) { const x = 100 + r() * (w - 200), y = 60 + r() * h * 0.36; strich(c, '#3b4a55', 3, [[x - 14, y + 4], [x, y - 2], [x + 6, y + 3], [x + 12, y - 2], [x + 26, y + 4]]); }
}
// Hafenstadt am Hang (hinter der Treppe): frei erfundene Häuser
function stadt(c, w, h) {
    verlauf(c, w, h, '#93a5b6', '#e3d3b4');
    const r = zufall(11);
    for (let reihe = 0; reihe < 3; reihe++) {
        const boden = h * (0.55 + reihe * 0.2);
        for (let x = -20; x < w;) {
            const b = 60 + r() * 90, hh = 60 + r() * 110;
            const wand = ['#d9c3a0', '#cbb093', '#e4d6bb', '#b99f8c', '#d3b98e'][Math.floor(r() * 5)];
            c.fillStyle = wand; c.fillRect(x, boden - hh, b, hh + h * 0.2);
            form(c, ['#8a4a38', '#70584c', '#9a5a40'][Math.floor(r() * 3)], [[x - 5, boden - hh], [x + b * 0.5, boden - hh - 24 - r() * 20], [x + b + 5, boden - hh]]);
            for (let fy = boden - hh + 16; fy < boden - 12; fy += 30) for (let fx = x + 12; fx < x + b - 14; fx += 24) { c.fillStyle = '#4c4f5a'; c.fillRect(fx, fy, 10, 17); c.fillStyle = '#efe6d2'; c.fillRect(fx - 2, fy + 17, 14, 3); }
            x += b + 4;
        }
    }
    for (let i = 0; i < 12; i++) baum(c, r() * w, h * 0.98, 70 + r() * 50, '#5e7348');
}
// Plakat: eigener Entwurf, rote Schrägen, Schiffssilhouette
function plakat(c, w, h) {
    voll(c, w, h, '#e9ddc2');
    form(c, '#b22a22', [[0, 0], [w, 0], [w, h * 0.24], [0, h * 0.4]]);
    form(c, '#1f1d1b', [[w * 0.06, h * 0.66], [w * 0.95, h * 0.64], [w * 0.84, h * 0.73], [w * 0.14, h * 0.74]]);
    c.fillStyle = '#1f1d1b';
    [[0.3, 0.6, 0.12, 0.06], [0.46, 0.52, 0.06, 0.14], [0.57, 0.55, 0.05, 0.11], [0.68, 0.6, 0.1, 0.06]].forEach(([x, y, b, hh]) => c.fillRect(w * x, h * y, w * b, h * hh));
    strich(c, '#1f1d1b', 4, [[w * 0.4, h * 0.62], [w * 0.4, h * 0.42]]); strich(c, '#1f1d1b', 4, [[w * 0.22, h * 0.63], [w * 0.1, h * 0.59]]); strich(c, '#1f1d1b', 4, [[w * 0.76, h * 0.62], [w * 0.9, h * 0.57]]);
    form(c, '#b22a22', [[w * 0.4, h * 0.42], [w * 0.56, h * 0.45], [w * 0.4, h * 0.48]]);
    schrift(c, 'БРОНЕНОСЕЦ', w / 2, h * 0.12, 40, '#f4ead2', { max: w * 0.92 });
    schrift(c, '«ПОТЁМКИН»', w / 2, h * 0.22, 40, '#f4ead2', { max: w * 0.9 });
    schrift(c, '1925', w / 2, h * 0.84, 54, '#b22a22'); schrift(c, 'С. ЭЙЗЕНШТЕЙН', w / 2, h * 0.93, 24, '#1f1d1b', { max: w * 0.9 });
}
// Porträt Sergej Eisenstein: hohe Stirn, wildes Haar, dunkler Pullover
function eisenstein(c, w, h) {
    voll(c, w, h, '#a9936f'); const x = w / 2, y = h * 0.43, r = zufall(4);
    pf(c, x, h * 1.02, w * 0.42, h * 0.3, '#3b3a42');
    c.fillStyle = '#d9a983'; c.fillRect(x - 24, y + 56, 48, 56);
    for (let i = 0; i < 70; i++) { const a = Math.PI * (0.94 + r() * 1.12); pf(c, x + Math.cos(a) * (62 + r() * 22), y - 20 + Math.sin(a) * (80 + r() * 26), 14 + r() * 12, 7 + r() * 6, ['#4a3222', '#5d412c', '#38261a'][i % 3], a + 1); }
    pf(c, x, y, 62, 82, '#e3b592'); pf(c, x, y - 48, 50, 30, '#eac3a0');
    [-1, 1].forEach(s => { kreis(c, x + s * 24, y + 2, 5.5, '#2c2118'); strich(c, '#4a3222', 4, [[x + s * 10, y - 12], [x + s * 40, y - 17]]); pf(c, x + s * 64, y + 6, 9, 15, '#d9a983'); });
    strich(c, '#b07c5c', 3, [[x + 2, y], [x - 6, y + 32], [x + 6, y + 34]]);
    strich(c, '#8a3f34', 4, [[x - 20, y + 52], [x, y + 57], [x + 20, y + 50]]);
}
function klappe(c, w, h) {
    voll(c, w, h, '#1d1c1b');
    for (let i = 0; i < 6; i++) form(c, '#f2efe6', [[i * w / 6, 0], [i * w / 6 + w / 12, 0], [i * w / 6 + w / 24, h * 0.18], [i * w / 6 - w / 24, h * 0.18]]);
    strich(c, '#f2efe6', 3, [[8, h * 0.22], [w - 8, h * 0.22]]);
    schrift(c, 'ПОТЁМКИН', w / 2, h * 0.4, 34, '#f2efe6', { max: w * 0.9 });
    schrift(c, 'СЦЕНА 5 · КАДР 12', w / 2, h * 0.62, 26, '#f2efe6', { max: w * 0.9 });
    schrift(c, 'ДУБЛЬ 3', w / 2, h * 0.84, 26, '#f2efe6');
}
// Filmstreifen mit kleinen gemalten Bildern
function film(c, w, h) {
    voll(c, w, h, '#26211d');
    for (let x = 6; x < w; x += 18) { c.fillStyle = '#e9e2d0'; c.fillRect(x, 4, 9, 9); c.fillRect(x, h - 13, 9, 9); }
    for (let i = 0; i < w / 80; i++) { const x = i * 80 + 6; c.fillStyle = ['#8f9aa0', '#a9a291', '#7d868c'][i % 3]; c.fillRect(x, 18, 68, h - 36);
        if (i % 3 === 0) { kreis(c, x + 34, h / 2 - 4, 13, '#3a3430'); c.fillStyle = '#3a3430'; c.fillRect(x + 20, h / 2 + 8, 28, 16); } else if (i % 3 === 1) { form(c, '#2f3a40', [[x + 6, h - 26], [x + 62, h - 28], [x + 52, h - 20], [x + 14, h - 20]]); c.fillStyle = '#2f3a40'; c.fillRect(x + 26, h - 40, 16, 14); } else { pf(c, x + 34, h / 2 + 8, 24, 13, '#4a4038'); strich(c, '#d8d2c4', 3, [[x + 30, h / 2 - 6], [x + 34, h / 2 - 18]]); } }
}
// derselbe Streifen zum Aufhängen: Bilder aufrecht untereinander, Lochung links und rechts
function filmHaengt(c, w, h) {
    voll(c, w, h, '#26211d');
    for (let y = 6; y < h; y += 18) { c.fillStyle = '#e9e2d0'; c.fillRect(4, y, 9, 9); c.fillRect(w - 13, y, 9, 9); }
    for (let i = 0; i < h / 80; i++) { const y = i * 80 + 6, m = w / 2; c.fillStyle = ['#8f9aa0', '#a9a291', '#7d868c'][i % 3]; c.fillRect(18, y, w - 36, 68);
        if (i % 3 === 0) { kreis(c, m, y + 26, 13, '#3a3430'); c.fillStyle = '#3a3430'; c.fillRect(m - 14, y + 38, 28, 24); } else if (i % 3 === 1) { form(c, '#2f3a40', [[24, y + 46], [w - 24, y + 44], [w - 32, y + 58], [32, y + 58]]); c.fillStyle = '#2f3a40'; c.fillRect(m - 8, y + 24, 16, 22); } else { pf(c, m, y + 46, 26, 15, '#4a4038'); strich(c, '#d8d2c4', 3, [[m - 4, y + 32], [m, y + 16]]); } }
}
const FELDER = {
    meer: [1500, 620, meer],
    stadt: [620, 560, stadt],
    plakat: [300, 420, plakat],
    eisenstein: [280, 340, eisenstein],
    klappe: [300, 220, klappe],
    film: [640, 110, film],
    film_haengt: [110, 640, filmHaengt],
};
