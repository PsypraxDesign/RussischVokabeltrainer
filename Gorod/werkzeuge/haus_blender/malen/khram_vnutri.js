// Maltafel der Basilius-Kathedrale von innen: Ikonen auf Goldgrund, Ranken, Bordüre, Steinboden, Kuppelspirale.
const GROESSE = 2048;
const GOLD = '#d7a93e';
function goldgrund(c, w, h, saat) {
    verlauf(c, w, h, '#e3bb52', '#c9952f', '#dcae45'); const r = zufall(saat);
    for (let i = 0; i < w * h / 450; i++) { c.fillStyle = r() < 0.5 ? 'rgba(255,240,180,.28)' : 'rgba(120,75,15,.16)'; c.fillRect(r() * w, r() * h, 3, 2); }
}
function rahmen(c, x, y, w, h, b = 7) { c.strokeStyle = '#7d2a1f'; c.lineWidth = b; c.strokeRect(x + b / 2, y + b / 2, w - b, h - b); c.strokeStyle = '#f0d27a'; c.lineWidth = 2; c.strokeRect(x + b + 3, y + b + 3, w - 2 * b - 6, h - 2 * b - 6); }
function oval(c, x, y, rx, ry, f) { c.fillStyle = f; c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, 7); c.fill(); }
function nimbus(c, x, y, r) { kreis(c, x, y, r, '#efc75c'); c.strokeStyle = '#8c4a1c'; c.lineWidth = Math.max(1.5, r * 0.06); c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke(); c.strokeStyle = 'rgba(255,245,200,.8)'; c.lineWidth = Math.max(1, r * 0.03); c.beginPath(); c.arc(x, y, r * 0.9, 0, 7); c.stroke(); }
// Antlitz im Ikonenstil: längliches Oval, große Augen, schmale Nase, kleiner Mund. r = halbe Gesichtsbreite
function antlitz(c, x, y, r, { haar = '#5a3319', bart = 0, neigung = 0 } = {}) {
    c.save(); c.translate(x, y); c.rotate(neigung);
    oval(c, 0, -r * 0.12, r * 1.18, r * 1.5, haar);
    oval(c, 0, r * 0.08, r * 0.9, r * 1.24, '#d9a46f');
    oval(c, r * 0.08, r * 0.02, r * 0.66, r * 1.0, '#e6b684');
    c.fillStyle = haar; c.beginPath(); c.ellipse(0, -r * 0.86, r * 0.92, r * 0.46, 0, Math.PI, 0); c.fill();
    [-1, 1].forEach(s => {
        strich(c, '#6a3a1c', r * 0.09, [[s * r * 0.13, -r * 0.34], [s * r * 0.36, -r * 0.47], [s * r * 0.68, -r * 0.33]]);
        oval(c, s * r * 0.38, -r * 0.14, r * 0.2, r * 0.11, '#f5e8d2'); kreis(c, s * r * 0.37, -r * 0.13, r * 0.095, '#3a2012');
        strich(c, '#5a2c14', r * 0.06, [[s * r * 0.17, -r * 0.15], [s * r * 0.38, -r * 0.27], [s * r * 0.6, -r * 0.13]]);
    });
    strich(c, '#9a5a34', r * 0.065, [[-r * 0.1, -r * 0.3], [-r * 0.08, r * 0.34], [r * 0.06, r * 0.42], [r * 0.14, r * 0.34]]);
    if (bart) {
        c.fillStyle = haar; c.beginPath(); c.moveTo(-r * 0.82, r * 0.3); c.quadraticCurveTo(-r * 0.66, r * (1.2 + bart), 0, r * (1.35 + bart)); c.quadraticCurveTo(r * 0.66, r * (1.2 + bart), r * 0.82, r * 0.3); c.quadraticCurveTo(0, r * 1.02, -r * 0.82, r * 0.3); c.fill();
    }
    strich(c, '#9c3f2e', r * 0.09, [[-r * 0.24, r * 0.66], [0, r * 0.62], [r * 0.24, r * 0.66]]); strich(c, '#b86a4a', r * 0.06, [[-r * 0.13, r * 0.76], [r * 0.13, r * 0.76]]);
    c.restore();
}
function falten(c, pkt, f, b) { strich(c, f, b, pkt); }
// Gewand: Schultern bei y, bis unten; Mantel schräg darüber, helle Faltenlinien
function gewand(c, x, y, b, unten, kleid, mantel, licht = 'rgba(255,235,190,.5)') {
    form(c, kleid, [[x - b * 0.42, y], [x - b * 0.18, y - b * 0.1], [x + b * 0.18, y - b * 0.1], [x + b * 0.42, y], [x + b * 0.5, unten], [x - b * 0.5, unten]]);
    const h = unten - y;
    form(c, mantel, [[x + b * 0.46, y + h * 0.04], [x + b * 0.52, unten], [x - b * 0.34, unten], [x - b * 0.46, y + h * 0.6], [x + b * 0.1, y + h * 0.28], [x + b * 0.24, y]]);
    [[0.3, 0.1, -0.3, 0.62], [0.36, 0.3, -0.18, 0.82], [0.4, 0.52, 0.0, 0.96], [-0.3, 0.05, -0.4, 0.4]].forEach(([a, p, q, s]) => falten(c, [[x + b * a, y + h * p], [x + b * ((a + q) / 2 + 0.04), y + h * (p + s) / 2], [x + b * q, y + h * s]], licht, Math.max(1.2, b * 0.022)));
}
function hand(c, x, y, r, segnend) {
    oval(c, x, y, r * 0.5, r * 0.62, '#dfae7c');
    if (segnend) [[-0.24, -1.15], [0.02, -1.25], [0.3, -0.85]].forEach(([dx, dy]) => strich(c, '#dfae7c', r * 0.24, [[x + dx * r * 0.7, y - r * 0.3], [x + dx * r, y + dy * r]]));
    strich(c, '#9a5a34', Math.max(1, r * 0.08), [[x - r * 0.3, y + r * 0.1], [x + r * 0.3, y - r * 0.1]]);
}
function buchoffen(c, x, y, b, h, text) {
    form(c, '#8a2a22', [[x - b / 2 - 4, y - h / 2 - 4], [x + b / 2 + 4, y - h / 2 - 4], [x + b / 2 + 4, y + h / 2 + 4], [x - b / 2 - 4, y + h / 2 + 4]]);
    c.fillStyle = '#f5ecd2'; c.fillRect(x - b / 2, y - h / 2, b, h); strich(c, '#a88c5a', 2, [[x, y - h / 2], [x, y + h / 2]]);
    if (text) { schrift(c, text[0], x - b * 0.25, y - h * 0.18, h * 0.17, '#3a2414'); schrift(c, text[1], x + b * 0.25, y - h * 0.18, h * 0.17, '#3a2414'); }
    for (let i = 0; i < 4; i++) { strich(c, '#8a6a4a', 1.5, [[x - b * 0.42, y + h * (0.02 + i * 0.11)], [x - b * 0.08, y + h * (0.02 + i * 0.11)]]); strich(c, '#8a6a4a', 1.5, [[x + b * 0.08, y + h * (0.02 + i * 0.11)], [x + b * 0.42, y + h * (0.02 + i * 0.11)]]); }
}
// Christus, halbfigurig: segnende Hand, offenes Evangelium, Kreuznimbus, IС ХС
function spas(c, w, h) {
    goldgrund(c, w, h, 3); const x = w / 2, y = h * 0.29, r = w * 0.135;
    nimbus(c, x, y, r * 2.05);
    [[0, -1], [-1, 0], [1, 0]].forEach(([dx, dy]) => strich(c, '#a8382a', r * 0.34, [[x + dx * r * 1.1, y + dy * r * 1.1], [x + dx * r * 1.9, y + dy * r * 1.9]]));
    gewand(c, x, y + r * 1.75, w * 0.86, h - 14, '#8c2f2a', '#23456e', 'rgba(170,200,235,.55)');
    antlitz(c, x, y + r * 0.04, r, { haar: '#54301a', bart: 0.15 });
    oval(c, x - r * 1.05, y + r * 1.3, r * 0.34, r * 0.7, '#54301a');
    hand(c, x - w * 0.19, h * 0.62, r * 0.82, true); buchoffen(c, x + w * 0.16, h * 0.68, w * 0.36, h * 0.17, ['А', 'Ѡ']);
    hand(c, x + w * 0.27, h * 0.775, r * 0.55, false);
    schrift(c, 'IС', w * 0.15, h * 0.075, w * 0.11, '#8c2018'); schrift(c, 'ХС', w * 0.85, h * 0.075, w * 0.11, '#8c2018'); rahmen(c, 0, 0, w, h, 12);
}
// Gottesmutter mit dem Kind: dunkelroter Schleier mit drei Sternen, ΜΡ ΘΥ
function bogomater(c, w, h) {
    goldgrund(c, w, h, 8); const x = w * 0.46, y = h * 0.29, r = w * 0.125;
    nimbus(c, x, y, r * 2.0);
    form(c, '#6e1f2c', [[x - r * 1.55, y - r * 0.2], [x - r * 1.2, y - r * 1.35], [x, y - r * 1.8], [x + r * 1.2, y - r * 1.35], [x + r * 1.55, y - r * 0.2], [x + w * 0.44, h - 14], [x - w * 0.4, h - 14]]);
    antlitz(c, x, y + r * 0.1, r, { haar: '#2c4a72', neigung: 0.13 });
    strich(c, '#d9a93f', r * 0.16, [[x - r * 1.15, y + r * 1.5], [x - r * 1.05, y - r * 0.6], [x, y - r * 1.32], [x + r * 1.05, y - r * 0.6], [x + r * 1.1, y + r * 1.5]]);
    [[0, -1.56], [-1.55, 1.75], [1.6, 2.1]].forEach(([dx, dy]) => blume(c, x + dx * r, y + dy * r, r * 0.22, '#f4d675', '#fff', 8));
    const kx = x + w * 0.21, ky = h * 0.52, kr = r * 0.66;
    nimbus(c, kx, ky, kr * 1.75); gewand(c, kx, ky + kr * 1.2, w * 0.36, h * 0.84, '#c8842a', '#a8541e', 'rgba(255,230,150,.75)');
    antlitz(c, kx, ky, kr, { haar: '#8a5424', neigung: -0.16 });
    hand(c, x - w * 0.14, h * 0.7, r * 0.8, false); hand(c, kx - w * 0.1, h * 0.66, kr * 0.8, true);
    for (let i = 0; i < 3; i++) strich(c, 'rgba(230,180,120,.55)', 2.5, [[x - w * 0.3 + i * 22, h * 0.56], [x - w * 0.36 + i * 20, h - 20]]);
    schrift(c, 'МР', w * 0.14, h * 0.075, w * 0.1, '#8c2018'); schrift(c, 'ѲУ', w * 0.86, h * 0.075, w * 0.1, '#8c2018'); rahmen(c, 0, 0, w, h, 12);
}
// ein stehender Heiliger (ganze Figur) zwischen x-b/2 … x+b/2
function stehend(c, x, oben, b, h, o) {
    const r = Math.min(b * 0.15, h * 0.075), y = oben + h * 0.2;
    nimbus(c, x, y, r * 1.9);
    gewand(c, x, y + r * 1.55, b * 0.74, oben + h * 0.91, o.kleid, o.mantel);
    if (o.fluegel) [-1, 1].forEach(s => form(c, '#8c5a2c', [[x + s * b * 0.2, y + r * 1.6], [x + s * b * 0.46, y + r * 0.6], [x + s * b * 0.4, oben + h * 0.66]]));
    if (o.tuch) oval(c, x, y - r * 0.3, r * 1.5, r * 1.75, o.tuch);
    antlitz(c, x, y, r, { haar: o.haar || '#5a3319', bart: o.bart || 0, neigung: o.neigung || 0 });
    hand(c, x + (o.neigung > 0 ? b * 0.14 : -b * 0.14), oben + h * 0.47, r * 0.8, o.segen);
    if (o.rolle) { c.fillStyle = '#f5ecd2'; c.fillRect(x + b * 0.06, oben + h * 0.43, b * 0.14, h * 0.22); strich(c, '#7a5a3a', 1.5, [[x + b * 0.09, oben + h * 0.48], [x + b * 0.17, oben + h * 0.48]]); strich(c, '#7a5a3a', 1.5, [[x + b * 0.09, oben + h * 0.53], [x + b * 0.17, oben + h * 0.53]]); }
    if (o.buch) buchoffen(c, x + b * 0.08, oben + h * 0.5, b * 0.28, h * 0.13);
    form(c, '#5a6a3a', [[x - b * 0.42, oben + h * 0.91], [x + b * 0.42, oben + h * 0.91], [x + b * 0.46, oben + h * 0.97], [x - b * 0.46, oben + h * 0.97]]);
    [-1, 1].forEach(s => oval(c, x + s * b * 0.1, oben + h * 0.915, b * 0.065, h * 0.016, '#7a3a24'));
}
const F = [['#2f5a4a', '#8c2f2a'], ['#23456e', '#3f6a54'], ['#6a3a6a', '#b06a2a'], ['#8c2f2a', '#2f5a6e'], ['#c8b88a', '#6a2a24'], ['#3f6a54', '#c08a3c']];
function heiliger1(c, w, h, saat, o) { goldgrund(c, w, h, saat); stehend(c, w / 2, h * 0.02, w, h * 0.98, o); schrift(c, o.name, w / 2, h * 0.05, w * 0.085, '#8c2018', { max: w * 0.88 }); rahmen(c, 0, 0, w, h, 10); }
// Deesis: in der Mitte Christus auf dem Thron, zu ihm gewandt Maria, Johannes, Erzengel, Apostel
function deisus(c, w, h) {
    goldgrund(c, w, h, 21); const b = w / 9;
    const figuren = [{ kleid: F[0][0], mantel: F[0][1], bart: 0.3, haar: '#8a8278', neigung: 0.14 }, { kleid: F[1][0], mantel: F[1][1], bart: 0.1, neigung: 0.14, buch: true }, { kleid: F[5][0], mantel: F[2][1], fluegel: true, neigung: 0.14, haar: '#7a4a22' },
        { kleid: '#23456e', mantel: '#6e1f2c', tuch: '#6e1f2c', neigung: 0.14 }, null, { kleid: '#3f6a54', mantel: '#8a6a3a', bart: 0.5, neigung: -0.14, rolle: true }, { kleid: F[5][0], mantel: F[0][1], fluegel: true, neigung: -0.14, haar: '#7a4a22' },
        { kleid: F[2][0], mantel: F[3][1], bart: 0.45, neigung: -0.14, rolle: true, haar: '#8a8278' }, { kleid: F[3][0], mantel: F[4][1], bart: 0.3, neigung: -0.14, buch: true }];
    figuren.forEach((o, i) => { if (o) stehend(c, b * (i + 0.5), 4, b, h - 8, o); });
    const x = w / 2, y = h * 0.24, r = h * 0.075;
    form(c, '#8c2f2a', [[x, h * 0.03], [x + b * 0.48, h * 0.5], [x, h * 0.97], [x - b * 0.48, h * 0.5]]); oval(c, x, h * 0.5, b * 0.36, h * 0.4, '#2a4a7a');
    nimbus(c, x, y, r * 1.9); gewand(c, x, y + r * 1.5, b * 0.62, h * 0.82, '#c8862a', '#a85a20', 'rgba(255,230,150,.8)');
    antlitz(c, x, y, r, { haar: '#54301a', bart: 0.15 }); hand(c, x - b * 0.17, h * 0.48, r * 0.8, true); buchoffen(c, x + b * 0.1, h * 0.56, b * 0.3, h * 0.14);
    for (let i = 1; i < 9; i++) strich(c, '#7d2a1f', 4, [[b * i, 0], [b * i, h]]);
    c.strokeStyle = '#7d2a1f'; c.lineWidth = 6; c.strokeRect(3, 3, w - 6, h - 6);
}
// Festtagsreihe: elf kleine Szenen (Berg, Gebäude, Figuren)
function feste(c, w, h) {
    const n = 11, b = w / n, r = zufall(31);
    for (let i = 0; i < n; i++) {
        const x0 = b * i; c.save(); c.beginPath(); c.rect(x0, 0, b, h); c.clip(); c.translate(x0, 0);
        goldgrund(c, b, h, 40 + i);
        if (i % 2) form(c, '#b8854a', [[0, h], [b * 0.2, h * 0.3], [b * 0.5, h * 0.5], [b * 0.75, h * 0.22], [b, h]]);
        else { c.fillStyle = '#c9a57a'; c.fillRect(b * 0.08, h * 0.28, b * 0.28, h * 0.6); c.fillRect(b * 0.66, h * 0.38, b * 0.28, h * 0.5); form(c, '#8c2f2a', [[b * 0.06, h * 0.3], [b * 0.22, h * 0.12], [b * 0.38, h * 0.3]]); form(c, '#3f6a54', [[b * 0.64, h * 0.4], [b * 0.8, h * 0.24], [b * 0.96, h * 0.4]]); }
        if (i === 5 || i === 2) { oval(c, b / 2, h * 0.36, b * 0.2, h * 0.3, '#f6e7b0'); }
        const zahl = 2 + Math.floor(r() * 3);
        for (let k = 0; k < zahl; k++) {
            const x = b * (0.2 + 0.6 * (k + 0.5) / zahl), y = h * (0.48 + 0.1 * r()), s = F[(i + k) % 6];
            nimbus(c, x, y, h * 0.085); gewand(c, x, y + h * 0.07, b * 0.24, h * 0.94, s[0], s[1]); oval(c, x, y, h * 0.045, h * 0.06, '#dba877');
        }
        c.restore(); rahmen(c, x0, 0, b, h, 5);
    }
}
function propheten(c, w, h) {
    goldgrund(c, w, h, 51); const n = 11, b = w / n;
    for (let i = 0; i < n; i++) {
        const x = b * (i + 0.5), y = h * 0.34, r = h * 0.12, s = F[(i * 5) % 6], mitte = i === 5;
        nimbus(c, x, y, r * 1.8); gewand(c, x, y + r * 1.4, b * 0.68, h * 0.98, mitte ? '#23456e' : s[0], mitte ? '#6e1f2c' : s[1]);
        if (mitte) { oval(c, x, y - r * 0.2, r * 1.35, r * 1.6, '#6e1f2c'); antlitz(c, x, y, r, { haar: '#2c4a72' }); nimbus(c, x, h * 0.66, r * 0.9); oval(c, x, h * 0.66, r * 0.4, r * 0.52, '#dfae7c'); }
        else { antlitz(c, x, y, r, { haar: i % 3 ? '#5a3319' : '#9a9288', bart: 0.1 + (i % 4) * 0.12, neigung: i < 5 ? 0.12 : -0.12 }); c.fillStyle = '#f5ecd2'; c.save(); c.translate(x + (i < 5 ? b * 0.16 : -b * 0.16), h * 0.7); c.rotate(i < 5 ? -0.2 : 0.2); c.fillRect(-b * 0.09, -h * 0.14, b * 0.18, h * 0.28); c.restore(); }
        strich(c, '#7d2a1f', 4, [[b * i, 0], [b * i, h]]);
    }
    c.strokeStyle = '#7d2a1f'; c.lineWidth = 6; c.strokeRect(3, 3, w - 6, h - 6);
}
// Flügel der Königstür: oben Verkündigung (links Engel, rechts Maria), darunter zwei Evangelisten
function fluegel(c, w, h, links) {
    goldgrund(c, w, h, links ? 61 : 62); const x = w / 2;
    const ranke = (y0, y1) => { for (let i = 0; i < 9; i++) { const y = y0 + (y1 - y0) * (i + 0.5) / 9, px = links ? 14 : w - 14; blume(c, px, y, 9, '#9a5a18', '#f4d675', 6); } };
    ranke(0, h); rahmen(c, 18, h * 0.04, w - 36, h * 0.34, 5);
    stehend(c, x, h * 0.05, w * 0.78, h * 0.33, links ? { kleid: '#3f6a54', mantel: '#c8502a', fluegel: true, neigung: 0.15, segen: true, haar: '#7a4a22' } : { kleid: '#23456e', mantel: '#6e1f2c', tuch: '#6e1f2c', neigung: -0.12 });
    [[0.41, links ? 'Матфей' : 'Марк', F[0]], [0.69, links ? 'Лука' : 'Иоанн', F[3]]].forEach(([q, name, s], i) => {
        rahmen(c, 18, h * q, w - 36, h * 0.27, 5); const y = h * (q + 0.085), r = w * 0.1;
        nimbus(c, x - w * 0.08, y, r * 1.8); gewand(c, x - w * 0.08, y + r * 1.4, w * 0.56, h * (q + 0.25), s[0], s[1]);
        antlitz(c, x - w * 0.08, y, r, { bart: 0.15 + 0.2 * (i ^ (links ? 0 : 1)), haar: i && !links ? '#9a9288' : '#5a3319', neigung: 0.12 });
        buchoffen(c, x + w * 0.16, h * (q + 0.19), w * 0.36, h * 0.055); schrift(c, name, x, h * (q + 0.028), w * 0.11, '#8c2018');
    });
}
function ranke(c, w, h) {
    voll(c, w, h, '#eddcb6'); const r = zufall(71);
    for (let i = 0; i < 700; i++) { c.fillStyle = i % 2 ? 'rgba(255,250,225,.35)' : 'rgba(150,110,60,.09)'; c.fillRect(r() * w, r() * h, 9, 5); }
    const blatt = (x, y, a, g, f) => { c.save(); c.translate(x, y); c.rotate(a); oval(c, g * 0.6, 0, g * 0.6, g * 0.26, f); c.restore(); };
    for (let s = 0; s < 3; s++) {
        const x0 = w * (s + 0.5) / 3, pkt = [];
        for (let y = -10; y <= h + 10; y += 8) pkt.push([x0 + Math.sin(y / h * Math.PI * 4) * w * 0.07, y]);
        strich(c, '#4c7258', 6, pkt);
        for (let i = 0; i < 8; i++) {
            const y = h * (i + 0.5) / 8, x = x0 + Math.sin(y / h * Math.PI * 4) * w * 0.07, d = i % 2 ? 1 : -1;
            blatt(x, y, d > 0 ? -0.6 : Math.PI + 0.6, 34, '#5d8566'); blatt(x, y + 14, d > 0 ? 0.5 : Math.PI - 0.5, 24, '#7da072');
            if (i % 2) blume(c, x + d * w * 0.085, y - 6, 24, '#b9503a', '#e9b64a', 7); else { strich(c, '#4c7258', 3, [[x, y], [x + d * 30, y - 8], [x + d * 40, y + 8]]); blume(c, x + d * 42, y + 10, 13, '#3f6a8a', '#f3dfa4', 5); }
        }
    }
}
function borduere(c, w, h) {
    voll(c, w, h, '#8c2f26'); c.fillStyle = '#e9cf8a'; c.fillRect(0, 6, w, 5); c.fillRect(0, h - 11, w, 5);
    for (let i = 0; i < 12; i++) { const x = (i + 0.5) * w / 12; blume(c, x, h / 2, h * 0.3, '#e9dcb2', '#2f5a4a', 8); form(c, '#2f5a4a', [[x + w / 24, h * 0.22], [x + w / 24 + 14, h / 2], [x + w / 24, h * 0.78], [x + w / 24 - 14, h / 2]]); }
}
// Steinboden: 4 × 4 Fliesen, übereck gemustert
function boden(c, w, h) {
    const n = 4, s = w / n, r = zufall(81);
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
        const x = i * s, y = j * s;
        c.fillStyle = (i + j) % 2 ? '#8e8478' : '#b3a794'; c.fillRect(x, y, s, s);
        form(c, (i + j) % 2 ? '#c3b7a0' : '#7a5448', [[x + s / 2, y + s * 0.12], [x + s * 0.88, y + s / 2], [x + s / 2, y + s * 0.88], [x + s * 0.12, y + s / 2]]);
        c.fillStyle = (i + j) % 2 ? '#56514d' : '#c9bda6'; c.fillRect(x + s * 0.41, y + s * 0.41, s * 0.18, s * 0.18);
        c.strokeStyle = 'rgba(58,48,40,.8)'; c.lineWidth = 2.5; c.strokeRect(x, y, s, s);
    }
    for (let i = 0; i < 2600; i++) { c.fillStyle = r() < 0.5 ? 'rgba(40,30,20,.14)' : 'rgba(255,245,220,.12)'; c.fillRect(r() * w, r() * h, 2 + r() * 4, 2 + r() * 3); }
}
function spirale(c, w, h) {
    voll(c, w, h, '#e7d3a4'); const x = w / 2, y = h / 2;
    for (let k = 0; k < 8; k++) {
        const pkt = []; for (let i = 0; i <= 60; i++) { const t = i / 60, a = k * Math.PI / 4 + t * 2.6, q = w * 0.5 * (1 - t * 0.82); pkt.push([x + Math.cos(a) * q, y + Math.sin(a) * q]); }
        strich(c, k % 2 ? '#8c2f26' : '#2f5a4a', 16, pkt);
    }
    kreis(c, x, y, w * 0.12, '#c99b35'); blume(c, x, y, w * 0.1, '#f4d675', '#8c2f26', 8);
}
const FELDER = {
    spas: [300, 475, spas],
    bogomater: [300, 475, bogomater],
    nikola: [240, 450, (c, w, h) => heiliger1(c, w, h, 11, { name: 'Николай', kleid: '#8c2f2a', mantel: '#e3d9bc', bart: 0.25, haar: '#b8b0a2', buch: true, segen: true })],
    georgiy: [240, 450, (c, w, h) => heiliger1(c, w, h, 12, { name: 'Георгий', kleid: '#2f5a4a', mantel: '#a8382a', haar: '#7a4a22' })],
    sergiy: [240, 450, (c, w, h) => heiliger1(c, w, h, 13, { name: 'Сергий', kleid: '#5a4632', mantel: '#3c3026', bart: 0.3, haar: '#a8a094', rolle: true, segen: true })],
    vasiliy: [240, 450, (c, w, h) => heiliger1(c, w, h, 14, { name: 'Василий', kleid: '#d9a46f', mantel: '#c48a58', bart: 0.35, haar: '#9a9288' })],
    fluegel_l: [200, 700, (c, w, h) => fluegel(c, w, h, true)],
    fluegel_r: [200, 700, (c, w, h) => fluegel(c, w, h, false)],
    deisus: [1700, 200, deisus],
    feste: [1700, 122, feste],
    propheten: [1700, 140, propheten],
    pokrov: [300, 400, (c, w, h) => {                        // Ikone auf dem Pult: Schutz und Fürbitte – Maria hält den Schleier über Kirche und Menschen
        goldgrund(c, w, h, 91);
        c.fillStyle = '#c9a57a'; c.fillRect(w * 0.14, h * 0.42, w * 0.72, h * 0.3);
        [[0.24, 0.3], [0.5, 0.2], [0.76, 0.3]].forEach(([x, y]) => { c.fillStyle = '#e3d0a8'; c.fillRect(x * w - 18, y * h + 24, 36, h * 0.2); form(c, '#3f6a54', [[x * w - 22, y * h + 26], [x * w - 18, y * h + 6], [x * w, y * h - 14], [x * w + 18, y * h + 6], [x * w + 22, y * h + 26]]); strich(c, '#8c5a1c', 3, [[x * w, y * h - 14], [x * w, y * h - 30]]); strich(c, '#8c5a1c', 3, [[x * w - 7, y * h - 23], [x * w + 7, y * h - 23]]); });
        nimbus(c, w / 2, h * 0.36, 30); gewand(c, w / 2, h * 0.42, w * 0.3, h * 0.66, '#23456e', '#6e1f2c'); oval(c, w / 2, h * 0.355, 18, 24, '#6e1f2c'); antlitz(c, w / 2, h * 0.365, 10, { haar: '#2c4a72' });
        c.strokeStyle = '#c8402e'; c.lineWidth = 9; c.beginPath(); c.moveTo(w * 0.22, h * 0.53); c.quadraticCurveTo(w / 2, h * 0.63, w * 0.78, h * 0.53); c.stroke();
        for (let i = 0; i < 9; i++) { const x = w * (0.12 + i * 0.095), y = h * (0.78 + (i % 2) * 0.03), s = F[i % 6]; gewand(c, x, y, 34, h - 16, s[0], s[1]); nimbus(c, x, y - 12, 15); oval(c, x, y - 12, 8, 10, '#dba877'); }
        rahmen(c, 0, 0, w, h, 14);
    }],
    seite: [220, 300, (c, w, h) => { goldgrund(c, w, h, 93); const x = w / 2; nimbus(c, x, h * 0.3, 52); gewand(c, x, h * 0.42, w * 0.74, h - 12, '#2f5a4a', '#a8382a'); [-1, 1].forEach(s => form(c, '#8c5a2c', [[x + s * 40, h * 0.45], [x + s * 100, h * 0.2], [x + s * 92, h * 0.74]])); antlitz(c, x, h * 0.3, 26, { haar: '#7a4a22' }); hand(c, x - 28, h * 0.66, 18, true); schrift(c, 'Михаил', x, 24, 22, '#8c2018'); rahmen(c, 0, 0, w, h, 9); }],
    ranke: [512, 384, ranke],
    borduere: [1024, 80, borduere],
    boden: [400, 400, boden],
    spirale: [360, 360, spirale],
    buch: [360, 240, (c, w, h) => {                          // aufgeschlagenes Kirchenbuch mit roten Anfangsbuchstaben
        voll(c, w, h, '#f1e4c2'); strich(c, '#a88c5a', 4, [[w / 2, 0], [w / 2, h]]);
        const r = zufall(95);
        for (const x0 of [22, w / 2 + 16]) {
            schrift(c, x0 < 100 ? 'Г' : 'В', x0 + 14, 34, 40, '#a8281c');
            for (let z = 0; z < 11; z++) { let x = x0 + (z < 2 ? 38 : 0); const y = 24 + z * 19; while (x < x0 + w / 2 - 46) { const l = 10 + r() * 26; strich(c, z % 5 === 4 ? '#a8281c' : '#3a2414', 4, [[x, y], [Math.min(x + l, x0 + w / 2 - 40), y]]); x += l + 8; } }
        }
    }],
    tablichka: [360, 220, (c, w, h) => { voll(c, w, h, '#f6efdc'); c.strokeStyle = '#7d2a1f'; c.lineWidth = 9; c.strokeRect(8, 8, w - 16, h - 16); schrift(c, 'Просим вас', w / 2, 48, 34, '#7d2a1f'); schrift(c, 'выключить', w / 2, 92, 38); schrift(c, 'телефон.', w / 2, 134, 38); schrift(c, 'Спасибо!', w / 2, 180, 30, '#7d2a1f'); }],
    schild_kerzen: [360, 120, (c, w, h) => { voll(c, w, h, '#4a2f1e'); c.strokeStyle = GOLD; c.lineWidth = 6; c.strokeRect(6, 6, w - 12, h - 12); schrift(c, 'СВЕЧИ', w / 2, h / 2 + 3, 62, '#f2d680'); }],
    zettel: [160, 200, (c, w, h) => { voll(c, w, h, '#fbf6e6'); strich(c, '#7d2a1f', 4, [[w / 2, 12], [w / 2, 44]]); strich(c, '#7d2a1f', 4, [[w / 2 - 12, 24], [w / 2 + 12, 24]]); schrift(c, 'о здравии', w / 2, 66, 24, '#7d2a1f'); ['Нины', 'Марии', 'Андрея', 'Николая'].forEach((t, i) => schrift(c, t, w / 2, 100 + i * 25, 20, '#33261a', { dick: 400 })); }],
    handtuch: [120, 420, (c, w, h) => { voll(c, w, h, '#f6f0e2'); for (const y of [h - 118, h - 40]) { c.fillStyle = '#b23a2c'; c.fillRect(0, y, w, 7); c.fillRect(0, y + 15, w, 3); } for (let i = 0; i < 4; i++) { const x = 15 + i * 30; form(c, '#b23a2c', [[x, h - 94], [x + 14, h - 76], [x, h - 58], [x - 14, h - 76]]); form(c, '#2a2a30', [[x, h - 86], [x + 7, h - 76], [x, h - 66], [x - 7, h - 76]]); } for (let x = 3; x < w; x += 9) strich(c, '#c9b896', 3, [[x, h - 14], [x, h - 2]]); }],
};
