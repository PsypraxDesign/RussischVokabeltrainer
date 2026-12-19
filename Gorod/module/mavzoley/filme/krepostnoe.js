// Film „Das Ende der Leibeigenschaft“ (1861) – Malerei der Wanderer (Peredwischniki): weite Felder, gedämpftes Licht,
// Genreszenen mit leiser Handlung. Alles gemalt; gleiche Zeit → gleiches Bild.
import { B, H, himmel, huegel, wolken, schnee, rauch, kreis, linie, vieleck, rund, kirche, birke, tanne, isba, figur, pferd, reiter, menge,
    weich, rampe, lerp, klemm, zufall, misch, dunkler, heller, mitAlpha, verlauf, schein, ebene, kamera, vignette, wasser, schrift } from './pinsel.js';

const E = (n) => 'kre-' + n;
const PI2 = Math.PI * 2;

// ---------- eigene Pinsel ----------
function striche(c, x, y, w, h, farben, n, saat, len = 14, schief = 0.15, breite = 1.3, alpha = 0.6) {
    const z = zufall(saat); c.save(); c.lineCap = 'round'; c.lineWidth = breite; c.globalAlpha = alpha;
    for (let i = 0; i < n; i++) {
        const px = x + z(0, w), py = y + z(0, h), l = len * z(0.6, 1.3), a = schief + z(-0.2, 0.2);
        c.strokeStyle = farben[Math.floor(z(0, farben.length)) % farben.length];
        c.beginPath(); c.moveTo(px, py); c.lineTo(px + Math.sin(a) * l, py - Math.cos(a) * l); c.stroke();
    }
    c.restore();
}
function tupfen(c, x, y, w, h, farben, n, saat, gr = 6, alpha = 0.5) {
    const z = zufall(saat); c.save(); c.globalAlpha = alpha;
    for (let i = 0; i < n; i++) kreis(c, x + z(0, w), y + z(0, h), z(0.4, 1) * gr, farben[Math.floor(z(0, farben.length)) % farben.length], z(0.3, 0.7) * gr);
    c.restore();
}
function schatten(c, x, y, h, l = 0.7, a = 0.28) { c.save(); c.globalAlpha = a; kreis(c, x + h * l * 0.45, y + 1, h * l * 0.5, '#1e1a14', h * 0.05); c.restore(); }
function leinwand(c) {      // Gewebe der Leinwand: feine helle und dunkle Striche
    c.drawImage(ebene(E('leinwand'), (e) => { striche(e, 0, 0, B, H, ['#ffffff'], 800, 71, 9, 1.2, 1, 0.045); striche(e, 0, 0, B, H, ['#000000'], 800, 72, 9, 1.2, 1, 0.05); }), 0, 0);
}
const wahl = (z, liste) => liste[Math.floor(z(0, liste.length)) % liste.length];
function ast(c, x, y, l, w, a, tiefe, z, farbe) {      // kahler Baum, rekursiv
    const x2 = x + Math.sin(a) * l, y2 = y - Math.cos(a) * l; linie(c, [[x, y], [x2, y2]], farbe, w);
    if (tiefe <= 0) return;
    ast(c, x2, y2, l * z(0.66, 0.8), w * 0.68, a - z(0.3, 0.6), tiefe - 1, z, farbe);
    ast(c, x2, y2, l * z(0.62, 0.78), w * 0.68, a + z(0.3, 0.6), tiefe - 1, z, farbe);
}
function kahlBaum(c, x, y, h, saat, farbe = '#3b3128') { ast(c, x, y, h * 0.34, Math.max(1.5, h * 0.03), 0, 5, zufall(saat), farbe); }

// ---------- 1850: Feld und Gutshaus ----------
function schnitter(c, x, y, h, t, ph, o = {}) {
    const { hemd = '#a8553f', hose = '#5b4a3a', frau = false, tuch = '#a8392b', dir = 1, sichel = true } = o;
    const s = Math.sin(t * 1.4 + ph), lean = 0.72 + 0.13 * s;
    c.save(); c.translate(x, y); c.scale(dir, 1);
    const hy = -h * 0.5, L = h * 0.36, sx = Math.sin(lean) * L, sy = hy - Math.cos(lean) * L;
    if (frau) { vieleck(c, [[-h * 0.06, hy + h * 0.02], [h * 0.08, hy + h * 0.02], [h * 0.19, -h * 0.05], [-h * 0.17, -h * 0.05]], hose); linie(c, [[-h * 0.06, -h * 0.05], [-h * 0.07, 0]], '#d9ad88', h * 0.04); linie(c, [[h * 0.07, -h * 0.05], [h * 0.09, 0]], '#d9ad88', h * 0.04); }
    else { linie(c, [[-h * 0.03, hy], [-h * 0.1, -h * 0.24], [-h * 0.12, -h * 0.02]], dunkler(hose, 0.3), h * 0.085); linie(c, [[h * 0.03, hy], [h * 0.1, -h * 0.25], [h * 0.14, -h * 0.02]], hose, h * 0.085); linie(c, [[-h * 0.12, -h * 0.02], [-h * 0.06, -h * 0.02]], '#241a14', h * 0.05); linie(c, [[h * 0.14, -h * 0.02], [h * 0.2, -h * 0.02]], '#241a14', h * 0.05); }
    linie(c, [[0, hy + h * 0.03], [sx, sy + h * 0.02]], dunkler(hemd, 0.28), h * 0.2);
    linie(c, [[-h * 0.01, hy + h * 0.01], [sx - h * 0.01, sy - h * 0.01]], hemd, h * 0.17);
    linie(c, [[-h * 0.025, hy], [h * 0.02, hy - h * 0.025]], '#4a2a20', h * 0.03);
    const kx = sx + Math.sin(lean) * h * 0.07 + h * 0.055, ky = sy - Math.cos(lean) * h * 0.05 + h * 0.05;
    kreis(c, kx, ky, h * 0.08, '#d9ad88');
    if (frau) { c.beginPath(); c.ellipse(kx - h * 0.015, ky - h * 0.02, h * 0.09, h * 0.082, 0, Math.PI * 0.85, Math.PI * 2.15); c.fillStyle = tuch; c.fill(); linie(c, [[kx - h * 0.07, ky - h * 0.01], [kx - h * 0.12, ky + h * 0.06]], tuch, h * 0.05); }
    else { c.beginPath(); c.ellipse(kx, ky - h * 0.04, h * 0.12, h * 0.035, -0.12, 0, PI2); c.fillStyle = '#c9ad6a'; c.fill(); c.beginPath(); c.ellipse(kx - h * 0.01, ky - h * 0.055, h * 0.07, h * 0.04, 0, Math.PI, 0); c.fill(); }
    const hx = sx + h * 0.2 - s * h * 0.07, hy2 = -h * 0.11 - s * h * 0.02, ex = sx + h * 0.1, ey = sy + h * 0.2;
    linie(c, [[sx, sy + h * 0.02], [ex, ey], [hx, hy2]], dunkler(hemd, 0.15), h * 0.06);
    kreis(c, hx, hy2, h * 0.032, '#d9ad88');
    if (sichel) { c.beginPath(); c.moveTo(hx, hy2); c.quadraticCurveTo(hx + h * 0.2, hy2 - h * 0.05, hx + h * 0.3, hy2 + h * 0.07); c.strokeStyle = '#2c3034'; c.lineWidth = Math.max(2.4, h * 0.035); c.stroke(); c.strokeStyle = '#dfe5e8'; c.lineWidth = Math.max(1.1, h * 0.016); c.stroke(); }
    c.restore();
}
function garbe(c, x, y, h) {      // Getreidehaufen (Stiege)
    vieleck(c, [[x - h * 0.3, y], [x - h * 0.06, y - h * 0.9], [x, y - h], [x + h * 0.08, y - h * 0.88], [x + h * 0.32, y]], '#c9a64e');
    vieleck(c, [[x, y - h], [x + h * 0.08, y - h * 0.88], [x + h * 0.32, y], [x + h * 0.05, y]], '#a88636');
    linie(c, [[x - h * 0.2, y - h * 0.4], [x + h * 0.24, y - h * 0.4]], '#6b4f26', h * 0.05);
    striche(c, x - h * 0.25, y - h * 0.9, h * 0.5, h * 0.9, ['#e2c46a', '#8f7430'], 14, Math.floor(x), h * 0.3, 0.05, 1, 0.7);
}
function gutshaus(e) {      // 300 × 160, Fußlinie y = 150
    [[28, 118], [262, 112]].forEach(([x, y]) => { kreis(e, x, y, 30, '#4f5a3c', 36); kreis(e, x + 10, y - 8, 20, '#5f6a46', 24); });
    e.fillStyle = '#e9dfc2'; e.fillRect(46, 116, 40, 34); e.fillRect(214, 116, 40, 34);
    vieleck(e, [[42, 117], [66, 104], [90, 117]], '#4b5f4f'); vieleck(e, [[210, 117], [234, 104], [258, 117]], '#4b5f4f');
    e.fillStyle = '#efe5c8'; e.fillRect(84, 100, 132, 50);
    vieleck(e, [[80, 101], [150, 82], [220, 101]], '#4f6652');
    vieleck(e, [[114, 101], [150, 87], [186, 101]], '#efe5c8');
    e.fillStyle = '#fbf6e6'; for (let i = 0; i < 6; i++) e.fillRect(114 + i * 13, 101, 5, 49);
    e.fillStyle = '#3b3f4a'; [92, 202].forEach(x => { e.fillRect(x, 112, 8, 14); }); [52, 70, 220, 238].forEach(x => e.fillRect(x, 126, 7, 12));
    e.fillStyle = 'rgba(80,60,40,.25)'; e.fillRect(84, 140, 132, 10);
}
function qualm(c, x, y, t, { farbe = '#d6c8c0', n = 12, hoehe = 200, r0 = 18, r1 = 70, wind = 40, alpha = 0.4, tempo = 0.08, saat = 1 } = {}) {      // weicher Rauch aus Verlaufskreisen
    const z = zufall(saat); c.save();
    for (let i = 0; i < n; i++) {
        const f = (i / n + t * tempo) % 1, w = z(-1, 1), r = lerp(r0, r1, f), px2 = x + w * r0 * 0.6 + f * wind + Math.sin(f * 5 + i) * 8, py2 = y - f * hoehe;
        const g = c.createRadialGradient(px2, py2, 0, px2, py2, r), a = alpha * Math.sin(Math.PI * f);
        g.addColorStop(0, mitAlpha(farbe, a)); g.addColorStop(0.55, mitAlpha(farbe, a * 0.55)); g.addColorStop(1, mitAlpha(farbe, 0));
        c.fillStyle = g; c.fillRect(px2 - r, py2 - r, r * 2, r * 2);
    }
    c.restore();
}
function abschluss(c, name, tint, vig = 0.45, vigFarbe = '#10131c') {      // Tönung, Vignette und Leinwand in einem Zug
    c.drawImage(ebene(E('fin-' + name), (e) => {
        if (tint) { e.fillStyle = tint; e.fillRect(0, 0, B, H); }
        vignette(e, vig, vigFarbe);
        striche(e, 0, 0, B, H, ['#ffffff'], 800, 71, 9, 1.2, 1, 0.045); striche(e, 0, 0, B, H, ['#000000'], 800, 72, 9, 1.2, 1, 0.05);
    }), 0, 0);
}
function laubwerk(c, cx, cy, rx, ry, farben, n, saat, gr = 9, alpha = 0.55) {
    const z = zufall(saat); c.save(); c.globalAlpha = alpha;
    for (let i = 0; i < n; i++) { const a = z(0, PI2), r = Math.sqrt(z()); kreis(c, cx + Math.cos(a) * rx * r, cy + Math.sin(a) * ry * r, z(0.5, 1) * gr, wahl(z, farben), z(0.3, 0.6) * gr); }
    c.restore();
}
function pole(c, t) {
    const f = Math.min(1, t / 20);
    kamera(c, { x: lerp(512, 500, f), y: lerp(288, 300, f), zoom: lerp(1, 1.06, f) }, (c) => {
        c.drawImage(ebene(E('pole-welt'), (e) => {
            himmel(e, '#9fb0b8', '#f1dcae', 350); e.fillStyle = '#d9c38c'; e.fillRect(0, 336, B, 50); schein(e, 200, 340, 440, '#ffd58a', 0.7); schein(e, 200, 330, 150, '#fff0c8', 0.6);
            huegel(e, 348, 12, 3, '#b9b99f', 0); huegel(e, 360, 10, 8, '#a2a884', 140);
            kirche(e, 128, 358, 72, { wand: '#efe8d6', dom: '#c9a34a', kuppeln: 1 });
            [[52, 362, 36], [200, 361, 32], [236, 363, 28]].forEach(([x, y, b], i) => isba(e, x, y, b, { schneeAuf: false, farbe: '#7a5a3a', dach: '#5a4a38', licht: '#e8c070' }));
            laubwerk(e, 90, 352, 70, 10, ['#5f6e48', '#4f5d3c'], 40, 4, 8, 0.7); laubwerk(e, 270, 354, 50, 9, ['#5f6e48', '#4f5d3c'], 30, 5, 8, 0.7);
            e.save(); e.translate(560, 208); gutshaus(e); e.restore();
            huegel(e, 380, 9, 11, '#8f9873', 40);
            laubwerk(e, 745, 362, 36, 14, ['#4f5a3c', '#5f6a46'], 40, 6, 8, 0.7);
            e.fillStyle = 'rgba(250,225,175,.4)'; e.fillRect(0, 340, B, 40);
            // Acker: gemähte Stoppeln unten links, stehendes Korn oben rechts
            e.fillStyle = verlauf(e, 0, 372, 0, H, [[0, '#b3a05e'], [0.35, '#c4aa5a'], [1, '#806a34']]); e.fillRect(0, 372, B, H - 372);
            for (let i = -26; i <= 26; i++) linie(e, [[520 + i * 5, 376], [520 + i * 76, H + 20]], 'rgba(70,50,20,0.15)', 1.4);
            for (let k = 0; k < 8; k++) { const y0 = 376 + k * k * 3.4; striche(e, 0, y0, B, 30 + k * 16, ['#dcc67c', '#cdb468', '#e8d694', '#bba458', '#a48c48'], 300 + k * 90, 20 + k, 7 + k * 3.8, 0.08, 0.9 + k * 0.16, 0.62); }
            tupfen(e, 0, 372, B, H - 372, ['#c9a850', '#8f7a3a', '#d9c27c'], 380, 7, 10, 0.16);
            e.save(); e.beginPath(); e.moveTo(0, 371); e.lineTo(B, 488); e.lineTo(B, H); e.lineTo(0, H); e.closePath(); e.clip();
            e.fillStyle = verlauf(e, 0, 372, 0, H, [[0, '#bda76a'], [1, '#8d7843']]); e.fillRect(0, 360, B, H - 340);
            striche(e, 0, 372, B, H - 372, ['#dccb94', '#a08a54', '#ebdba6', '#8c7646'], 1100, 33, 6, 1.45, 1.1, 0.6);
            striche(e, 0, 430, B, 150, ['#dccb94', '#8c7644'], 400, 34, 13, 1.5, 1.5, 0.5);
            e.restore();
            // Streifen aus gebundenen Garben wie Perlen entlang der Stoppeln
            e.fillStyle = 'rgba(40,30,10,.12)'; e.beginPath(); e.moveTo(0, 371); e.lineTo(B, 488); e.lineTo(B, 494); e.lineTo(0, 376); e.fill();
        }), 0, 0);
        wolken(c, t, { y: 90, farbe: '#fff4e0', alpha: 0.36, n: 4, tempo: 3, saat: 12, gr: 1.6 });
        const dinge = [];
        for (let i = 0; i < 6; i++) {
            const x = 190 + i * 125, y = 392 + (x - 150) * 0.112 + 9, h = (y - 340) * 1.02;
            dinge.push([y, () => { schatten(c, x, y, h * 0.8); schnitter(c, x, y, h, t, i * 1.3, { frau: i % 2 === 1, hemd: ['#8a7a60', '#b9533f', '#d3cbb4', '#5f7e98', '#c9a44e', '#a8553f'][i], tuch: ['#a8392b', '#d9d0b8', '#3f6b78'][i % 3], hose: i % 3 ? '#5b4a3a' : '#4a4f5c', dir: 1 }); }]);
        }
        [[96, 420, 40], [300, 446, 50], [420, 486, 56], [650, 520, 70]].forEach(([x, y, h]) => dinge.push([y, () => { schatten(c, x, y, h); garbe(c, x, y, h); }]));
        dinge.push([458, () => { schatten(c, 560, 470, 120); schnitter(c, 560, 470, 120, t, 0.7, { frau: true, tuch: '#3f6b78', hemd: '#d4cab0', hose: '#7a3a32', sichel: false, dir: -1 }); }]);
        dinge.push([432, () => { schatten(c, 250, 440, 92); schnitter(c, 250, 440, 92, t, 2.2, { frau: true, tuch: '#a8392b', hemd: '#e0d8c4', hose: '#4a4f5c', sichel: false }); }]);
        dinge.push([420, () => { schatten(c, 905, 418, 66); reiter(c, 905, 418, 46, { blick: -1, farbe: '#4a3524' }, { gewand: 'kaftan', farbe: '#6b3d2a', kopf: 'pelz', hose: '#2f2a24', arme: 'zeigt' }); }]);
        dinge.push([383, () => {
            schatten(c, 790, 384, 40);
            figur(c, 790, 384, 42, { gewand: 'mantel', farbe: '#2f3a46', farbe2: '#7a6a48', kopf: 'zylinder', arme: 'zeigt', hose: '#2a2a2c', schnurr: '#4a3323' });
            kreis(c, 812, 380, 5, '#3a2a20', 3); kreis(c, 817, 377, 2.6, '#3a2a20');
        }]);
        dinge.sort((a, b) => a[0] - b[0]).forEach(d => d[1]());
        // Birke vorn links, Laub in Strichen
        birke(c, 66, 700, 700, null, t, 4);
        for (let i = 0; i < 5; i++) linie(c, [[60, 230 + i * 36], [100 + i * 22, 200 + i * 28 + Math.sin(t * 0.8 + i) * 2]], '#e6e0d2', 5 - i * 0.5);
        laubwerk(c, 120, 80 + Math.sin(t * 0.8) * 2, 160, 90, ['#8fa24a', '#b3b45a', '#6f8c3e', '#c9c070'], 130, 9, 11, 0.5);
        laubwerk(c, 190, 220, 110, 50, ['#8fa24a', '#b3b45a', '#6f8c3e'], 60, 10, 9, 0.5);
        // Gegenlicht und Staub
        c.fillStyle = verlauf(c, 0, 0, B, 0, [[0, 'rgba(255,205,130,0.26)'], [0.6, 'rgba(255,205,130,0)'], [1, 'rgba(40,30,20,0.2)']]); c.fillRect(0, 0, B, H);
        const z = zufall(6); c.save(); c.globalCompositeOperation = 'lighter';
        for (let i = 0; i < 22; i++) { const x = (z(0, B) + t * z(4, 12)) % B, y = z(300, 470) + Math.sin(t * 0.8 + i) * 8; kreis(c, x, y, z(0.8, 1.8), mitAlpha('#ffe6b0', 0.35 * (0.5 + 0.5 * Math.sin(t + i)))); }
        c.restore();
    });
    abschluss(c, 'pole', null, 0.45, '#2a2014');
}

// ---------- 1825: Senatsplatz ----------
function reiterbild(c, x, y, s) {      // Bronzener Reiter auf dem Donnerstein (Silhouette)
    c.save(); c.translate(x, y); c.scale(s, s);
    vieleck(c, [[-86, 0], [-70, -34], [-40, -62], [8, -74], [52, -60], [84, -30], [100, 0]], '#7a7e83');
    vieleck(c, [[8, -74], [52, -60], [84, -30], [100, 0], [44, 0]], '#5a5e63');
    vieleck(c, [[-86, 0], [-70, -34], [-52, -52], [-60, -20], [-50, 0]], '#8f9296');
    c.translate(0, -22);
    const bron = '#262b2a', rim = 'rgba(255,226,170,.55)';
    // Schweif
    c.beginPath(); c.moveTo(-34, -92); c.bezierCurveTo(-60, -90, -84, -70, -70, -26); c.bezierCurveTo(-76, -60, -56, -78, -30, -80); c.closePath(); c.fillStyle = bron; c.fill();
    // Pferd
    c.beginPath(); c.moveTo(-34, -92);
    c.bezierCurveTo(-30, -110, -8, -124, 18, -130);          // Rücken
    c.bezierCurveTo(30, -140, 32, -158, 40, -172);           // Nacken
    c.lineTo(46, -182); c.lineTo(54, -178); c.lineTo(52, -172);   // Ohr
    c.bezierCurveTo(60, -168, 72, -160, 74, -150);           // Stirn und Nase
    c.lineTo(66, -146); c.bezierCurveTo(60, -148, 54, -150, 48, -148);   // Maul
    c.bezierCurveTo(46, -138, 44, -126, 38, -116);           // Kehle
    c.bezierCurveTo(52, -112, 66, -118, 78, -134);           // erstes Vorderbein vor
    c.lineTo(84, -130); c.bezierCurveTo(76, -108, 58, -98, 40, -98);
    c.bezierCurveTo(52, -90, 64, -84, 70, -70);              // zweites Vorderbein
    c.lineTo(64, -66); c.bezierCurveTo(54, -78, 40, -84, 28, -84);
    c.bezierCurveTo(14, -80, 4, -78, -4, -76);               // Bauch
    c.lineTo(-6, -54); c.lineTo(2, -52); c.lineTo(-2, -48); c.lineTo(-18, -50); c.lineTo(-16, -74);   // Hinterbein vorn
    c.lineTo(-26, -76); c.lineTo(-34, -50); c.lineTo(-48, -50); c.lineTo(-42, -80); c.closePath();      // Hinterbein hinten
    c.fillStyle = bron; c.fill();
    // Reiter mit Mantel
    c.beginPath(); c.moveTo(0, -122); c.bezierCurveTo(-4, -140, -2, -160, 6, -170); c.lineTo(18, -168); c.bezierCurveTo(22, -150, 18, -132, 14, -122); c.closePath(); c.fillStyle = bron; c.fill();
    vieleck(c, [[4, -166], [-8, -152], [-30, -134], [-34, -114], [-16, -122], [2, -126]], '#1d2120');
    kreis(c, 14, -180, 9.5, bron, 10.5);
    linie(c, [[16, -160], [46, -178], [80, -182]], bron, 7); kreis(c, 84, -184, 5, '#33403a');
    // Lichtkante zur Sonne links
    linie(c, [[-30, -106], [-6, -124], [18, -130], [30, -140], [34, -160], [40, -172]], rim, 1.6);
    linie(c, [[4, -168], [-6, -156]], rim, 1.4);
    c.restore();
}
function soldat(c, x, y, h, i, t) {
    const gew = ['#686e75', '#5d646b', '#727880'][i % 3];
    figur(c, x, y + Math.sin(t * 2.2 + i * 1.9) * h * 0.004, h, {
        gewand: 'mantel', farbe: gew, farbe2: '#cfc7ad', hose: '#3d4046', kopf: 'tschako', arme: 'vor', riemen: false,
        hand: (c) => { linie(c, [[0, 0.26], [0.014, -0.84]], '#272727', 0.022); linie(c, [[0.014, -0.84], [0.018, -1.06]], '#cdd3d8', 0.014); },
    });
}
function dekabristy(c, t) {
    const f = Math.min(1, t / 16);
    kamera(c, { x: 520, y: lerp(348, 318, f), zoom: lerp(1.28, 1.12, f) }, (c) => {
        c.drawImage(ebene(E('dek-welt'), (e) => {
            himmel(e, '#8a949c', '#dcd0b6', 305); schein(e, 250, 296, 330, '#ffcf8a', 0.5);
            e.fillStyle = '#c3b182'; e.fillRect(10, 256, 340, 46); e.fillStyle = '#e8e0cb'; e.fillRect(10, 253, 340, 4);
            e.fillStyle = 'rgba(60,50,40,.35)'; for (let i = 0; i < 40; i++) e.fillRect(18 + i * 8.2, 266, 4, 8);
            e.fillStyle = '#d6cba8'; e.fillRect(150, 214, 48, 44); e.fillStyle = '#e8e0cb'; e.fillRect(146, 211, 56, 5);
            e.fillStyle = '#cdc2a0'; e.fillRect(158, 186, 32, 26); e.fillStyle = '#f0e8d0'; for (let i = 0; i < 4; i++) e.fillRect(160 + i * 8, 190, 3, 20);
            vieleck(e, [[166, 186], [174, 112], [182, 186]], '#e2c26a'); vieleck(e, [[174, 112], [182, 186], [176, 186]], '#b99a3e'); linie(e, [[174, 112], [174, 96]], '#e2c26a', 1.5);
            vieleck(e, [[170, 100], [182, 98], [175, 104]], '#e2c26a');
            e.fillStyle = '#b9ad90'; e.fillRect(690, 240, 330, 66); e.fillStyle = '#ddd2b6'; e.fillRect(690, 236, 330, 5);
            vieleck(e, [[800, 240], [850, 214], [900, 240]], '#d6cbb0'); e.fillStyle = '#e6dcc2'; for (let i = 0; i < 8; i++) e.fillRect(800 + i * 6.6, 241, 3, 62);
            e.fillStyle = 'rgba(50,45,50,.35)'; for (let i = 0; i < 26; i++) e.fillRect(698 + i * 12, 256, 5, 9);
            e.fillStyle = 'rgba(205,205,205,.32)'; e.fillRect(0, 214, B, 90);
            e.fillStyle = verlauf(e, 0, 300, 0, H, [[0, '#d6dce2'], [0.35, '#c4ced8'], [1, '#9eabb9']]); e.fillRect(0, 300, B, H - 300);
            tupfen(e, 0, 310, B, 270, ['#8fa0b2', '#ffffff', '#a9b8c8'], 900, 4, 6, 0.2);
            striche(e, 0, 330, B, 250, ['#7d8da0'], 160, 8, 8, 1.5, 1.2, 0.18);
            for (let i = 0; i < 16; i++) { const x = 790 + i * 11 + (i % 2) * 2, y = 340 + (i % 3) * 2; figur(e, x, y, 25, { gewand: 'mantel', farbe: '#3d4650', hose: '#2a2d33', kopf: 'tschako', arme: 'vor', riemen: false }); }
            for (let i = 0; i < 4; i++) reiter(e, 740 + i * 30, 330, 14, { blick: -1, farbe: '#2f2a28' }, { gewand: 'uniform', farbe: '#2f3a4a', kopf: 'helm', riemen: false });
            linie(e, [[905, 350], [925, 344]], '#222', 5); kreis(e, 900, 352, 6, '#2a2a2a'); kreis(e, 900, 352, 3, '#666');
            reiterbild(e, 508, 384, 1.12);
            // Aufständische: Front und Flanken des Karrees, dicht gestaffelt
            [[408, 56, 0], [425, 62, 1], [443, 70, 2]].forEach(([y, h, r]) => { for (let i = 0; i < 26; i++) soldat(e, 262 + i * 19.6 + (r % 2) * 5 + (i % 3) * 0.8, y, h, i + r * 5, 0); });
            [[286, 'l'], [758, 'r']].forEach(([x]) => { for (let k = 0; k < 4; k++) soldat(e, x + (k % 2) * 6, 403 - k * 11, 50 - k * 4, k, 0); });
        }), 0, 0);
        wolken(c, t, { y: 70, farbe: '#5f6a72', alpha: 0.5, n: 5, tempo: 3, saat: 21, gr: 2.2 });
        wolken(c, t, { y: 150, farbe: '#7d868c', alpha: 0.32, n: 3, tempo: 4, saat: 23, gr: 1.6 });
        for (let i = 0; i < 6; i++) {
            const a = t * 0.5 + i * 1.1, x = 520 + Math.cos(a) * (130 + i * 26), y = 160 + Math.sin(a * 1.3) * 26 + i * 10, fl = Math.sin(t * 9 + i) * 4;
            linie(c, [[x - 6, y - fl], [x, y], [x + 6, y - fl]], '#1d2124', 1.6);
        }
        rauch(c, 926, 344, t, { farbe: '#d4d4d2', n: 9, hoehe: 90, breite: 16, wind: -70, alpha: 0.5, tempo: 0.12, saat: 5 });
        // Offiziere vor der Front, Säbel erhoben
        [[392, 486, 112, 'hoch'], [494, 494, 118, 'zeigt'], [606, 488, 114, 'hoch'], [716, 482, 108, 'hoch']].forEach(([x, y, h, a], k) => {
            schatten(c, x, y, h);
            figur(c, x, y + Math.sin(t * 2 + k) * 0.8, h, {
                gewand: 'uniform', farbe: ['#35563f', '#3a4c6a', '#35563f', '#3d5a52'][k], farbe2: '#d6b25a', kopf: k === 1 ? 'dreispitz' : 'tschako', arme: a === 'hoch' ? 'unten' : a, hose: '#d9d4c4', schnurr: '#4a3323',
                armV: a === 'hoch' ? [0.2 + 0.03 * Math.sin(t * 2.4 + k), -1.04] : undefined,
                hand: (c) => { linie(c, [[0, 0.05], [-0.05, -0.62]], '#1f2328', 0.03); linie(c, [[0, 0.05], [-0.05, -0.62]], '#e4e9ed', 0.013); linie(c, [[-0.012, 0.03], [0.034, 0.03]], '#c9a24a', 0.03); },
            });
        });
        rauch(c, 380, 470, t, { farbe: '#d6d6d6', n: 6, hoehe: 40, breite: 8, wind: 20, alpha: 0.15, tempo: 0.2, saat: 7 });
        schnee(c, t, { n: 110, saat: 5, wind: 16, gr: 1.1 });
    });
    abschluss(c, 'dek', 'rgba(190,205,225,0.1)', 0.5, '#10151c');
}

// ---------- 1861: das Manifest wird verlesen ----------
function manifest(c, t) {
    const cx = lerp(512, 1290, weich(4.5, 10, t));
    const welt = ebene(E('mf-welt'), (e) => {
        e.fillStyle = verlauf(e, 0, 0, 0, 340, [[0, '#a9b5bc'], [0.6, '#dcd8c8'], [1, '#ece0c4']]); e.fillRect(0, 0, 1800, 340); e.fillStyle = '#e4dcc6'; e.fillRect(0, 330, 1800, 30);
        tupfen(e, 0, 20, 1800, 260, ['#ffffff', '#c9d2d8', '#e8d8bc'], 160, 3, 40, 0.1);
        e.fillStyle = 'rgba(160,172,160,.5)'; e.fillRect(0, 316, 1800, 30);
        [90, 260, 1120, 1640, 1780].forEach((x, i) => isba(e, x, 352 + (i % 2) * 4, 84 + (i % 3) * 14, { schneeAuf: true, farbe: ['#7a5233', '#6b4a30', '#85603c'][i % 3], licht: '#ffcf6b' }));
        for (let i = 0; i < 16; i++) kahlBaum(e, 330 + i * 42 + (i % 3) * 11, 346, 52 + (i % 4) * 8, 40 + i, '#4a4038');
        for (let i = 0; i < 12; i++) kahlBaum(e, 1150 + i * 44, 350, 54 + (i % 4) * 9, 80 + i, '#4a4038');
        kirche(e, 830, 386, 310, { wand: '#efe6d2', dom: '#c9a34a', kuppeln: 3 });
        e.fillStyle = verlauf(e, 0, 340, 0, H, [[0, '#dde0dc'], [0.25, '#cfd3cf'], [1, '#aeb0aa']]); e.fillRect(0, 346, 1800, H - 346);
        tupfen(e, 0, 350, 1800, 230, ['#ffffff', '#b5bcc4', '#e8ecee'], 700, 5, 14, 0.25);
        tupfen(e, 0, 400, 1800, 180, ['#7a6a52', '#8a7a60', '#5f523f'], 520, 6, 8, 0.2);
        [[420, 520, 90], [1050, 505, 70], [1620, 512, 110]].forEach(([x, y, w]) => { e.save(); e.globalAlpha = 0.55; kreis(e, x, y, w, '#9fb0b8', w * 0.14); e.globalAlpha = 0.5; kreis(e, x - w * 0.2, y - 2, w * 0.4, '#d9e2e6', w * 0.05); e.restore(); });
        // Gemeinde vor der Kirche: alle schauen nach rechts zum Vorleser
        menge(e, {
            x1: 290, x2: 745, y: 486, h: 104, n: 15, reihen: 3, saat: 9, t: 0, wippen: 0,
            stil: (i, z) => {
                if (z() < 0.3) return { frau: true, gewand: 'kleid', farbe: wahl(z, ['#7a3a32', '#3f5560', '#8a6a3a', '#5b3f58']), kopf: 'tuch', kopfFarbe: wahl(z, ['#b5392a', '#d9d2c0', '#3f6b78', '#c9a24a']), haar: '#6b4a30', arme: z() < 0.4 ? 'gefaltet' : 'unten' };
                const hut = z() < 0.45;
                return { gewand: 'mantel', farbe: wahl(z, ['#6d5a45', '#8a7a60', '#4f4a42', '#a89677', '#3e3b36', '#7a6d58']), farbe2: '#5a4630', kopf: hut ? 'pelz' : null, kopfFarbe: wahl(z, ['#4b3426', '#6b5a48', '#2f2a26']), haar: wahl(z, ['#4a3323', '#8a7a68', '#b0a590', '#2b2420']), bart: z() < 0.55 ? wahl(z, ['#5a4636', '#9a8c78', '#c8c0b0']) : null, arme: z() < 0.15 ? 'salut' : (z() < 0.4 ? 'hueften' : 'unten') };
            },
        });
        kahlBaum(e, 1590, 470, 250, 91, '#3e342b');
        kahlBaum(e, 1710, 440, 200, 92, '#3e342b');
    }, 1800, H);
    kamera(c, { x: cx, y: 288, zoom: 1 }, (c) => {
        c.drawImage(welt, 0, 0);
        [90, 260, 1120, 1640].forEach((x, i) => rauch(c, x + 22, 306 - (i % 2) * 6, t, { farbe: '#d4d2cc', n: 7, hoehe: 90, breite: 8, wind: 22, alpha: 0.38, tempo: 0.1, saat: 3 + i }));
        // Vorleser auf der Treppe, daneben der Priester
        c.fillStyle = '#5a4128'; c.fillRect(752, 466, 92, 12); c.fillStyle = '#3d2c1b'; c.fillRect(752, 478, 92, 6);
        figur(c, 788, 466, 106, { gewand: 'uniform', farbe: '#3d5646', farbe2: '#d9b45a', kopf: null, haar: '#5a4a38', bart: '#6a5a48', bartKurz: true, arme: 'vor', armV: [0.26, -0.7], hand: (c) => { c.fillStyle = '#f0e6cd'; c.fillRect(-0.03, -0.1, 0.1, 0.24); c.strokeStyle = '#b8a98a'; c.lineWidth = 0.004; c.strokeRect(-0.03, -0.1, 0.1, 0.24); } });
        figur(c, 836, 466, 104, { gewand: 'robe', farbe: '#2a2a2e', farbe2: '#c9a24a', haar: '#8a7a68', bart: '#8a7a68', kopf: null, arme: 'gefaltet' });
        // Zahltisch hinten: Beamter, Rechenbrett, Bauer mit Hut in der Hand, Schlange
        c.fillStyle = '#6a4a2f'; c.fillRect(1396, 452, 130, 12); c.fillStyle = '#4e3622'; c.fillRect(1402, 464, 118, 70);
        figur(c, 1470, 456, 104, { gewand: 'uniform', farbe: '#3d5646', farbe2: '#d9b45a', kopf: null, haar: '#3a2c20', arme: 'vor', armV: [0.12 + 0.02 * Math.sin(t * 4), -0.5], hand: (c) => linie(c, [[0, 0], [0.06, -0.12]], '#efe6cf', 0.014) });
        c.fillStyle = '#6a4a2f'; c.fillRect(1396, 452, 130, 12);
        c.fillStyle = '#efe6cf'; c.fillRect(1400, 446, 34, 7); c.fillStyle = '#7a2a28'; c.fillRect(1400, 443, 34, 3);      // Hauptbuch
        c.fillStyle = '#4a3622'; c.fillRect(1484, 440, 30, 12); for (let i = 0; i < 3; i++) { linie(c, [[1486, 443 + i * 3.5], [1512, 443 + i * 3.5]], '#2a1f14', 0.8); for (let j = 0; j < 3; j++) kreis(c, 1490 + j * 8 + (i * 5) % 6, 443 + i * 3.5, 1.5, '#d9c27c'); }
        for (let i = 0; i < 7; i++) kreis(c, 1440 + i * 3 + (i % 2) * 2, 449 - (i % 3) * 1.6, 2.4, '#e2c04e', 1.6);
        figur(c, 1366, 490, 106, { gewand: 'mantel', farbe: '#7a6a52', farbe2: '#5a4630', kopf: null, haar: '#b0a590', bart: '#b0a590', arme: 'vor', armV: [0.3 + 0.02 * Math.sin(t * 2), -0.6], hand: (c) => kreis(c, 0.02, -0.02, 0.02, '#e2c04e', 0.012) });
        menge(c, { x1: 1190, x2: 1320, y: 494, h: 104, n: 5, reihen: 1, saat: 21, t, wippen: 0.004, stil: (i, z) => ({ gewand: 'mantel', farbe: wahl(z, ['#6d5a45', '#4f4a42', '#8a7a60']), kopf: z() < 0.6 ? 'pelz' : null, haar: '#5a4636', bart: z() < 0.5 ? '#6a5a48' : null }) });
        // Krähen im Schnee
        const z = zufall(31); for (let i = 0; i < 6; i++) { const x = z(950, 1700), y = z(500, 560), s = 6; vieleck(c, [[x - s, y], [x + s, y - 2], [x + s * 1.6, y - 6], [x + s, y + 1]], '#1d1b1c'); }
    });
    abschluss(c, 'mf', null, 0.4, '#1c2026');
}

// ---------- 1881: Katharinenkanal ----------
const VX = 540, VY = 262;
const px = (xw, z) => VX + xw / z, py = (yw, z) => VY + yw / z;
function wandquad(c, xw, z0, z1, y0, y1, fuell) { vieleck(c, [[px(xw, z0), py(y0, z0)], [px(xw, z1), py(y0, z1)], [px(xw, z1), py(y1, z1)], [px(xw, z0), py(y1, z0)]], fuell); }
function strasse(e) {
    const g = e.createLinearGradient(0, 0, 0, 330); g.addColorStop(0, '#2f3f5e'); g.addColorStop(0.55, '#b27d7e'); g.addColorStop(1, '#f2b97c'); e.fillStyle = g; e.fillRect(0, 0, B, 340);
    const gl = e.createRadialGradient(VX, VY - 6, 4, VX, VY - 6, 330); gl.addColorStop(0, 'rgba(255,200,130,.75)'); gl.addColorStop(1, 'rgba(255,200,130,0)'); e.fillStyle = gl; e.fillRect(0, 0, B, 340);
    tupfen(e, 0, 40, B, 190, ['#6e7aa0', '#c98d86', '#8a6f8a'], 120, 3, 36, 0.12);
    // ferne Dächer im Dunst
    for (let i = 0; i < 14; i++) { const x = 440 + i * 16, hh = 8 + ((i * 7) % 5) * 4; e.fillStyle = '#9d7f86'; e.fillRect(x, VY - hh, 14, hh + 6); }
    // Boden: Schnee auf Fahrbahn und Eis des Kanals
    const boden = (x1, x2, f, z0 = 0.46, z1 = 60) => vieleck(e, [[px(x1, z0), py(150, z0)], [px(x1, z1), py(150, z1)], [px(x2, z1), py(150, z1)], [px(x2, z0), py(150, z0)]], f);
    e.fillStyle = verlauf(e, 0, VY, 0, H, [[0, '#e6c9b0'], [0.3, '#b9b7c0'], [1, '#7f8ba3']]); e.fillRect(0, VY, B, H - VY);
    boden(-880, -300, verlauf(e, 0, VY, 0, H, [[0, '#d7b8ad'], [0.5, '#9fb0c8'], [1, '#6f7fa0']]));      // Eis des Kanals
    boden(-300, 330, verlauf(e, 0, VY, 0, H, [[0, '#f0d2b4'], [0.3, '#cfc4c4'], [1, '#98a1b8']]));
    for (let i = 0; i < 90; i++) { const z = 0.6 + i * i * 0.012, xw = ((i * 137) % 600) - 280; e.fillStyle = 'rgba(70,80,110,.16)'; e.fillRect(px(xw, z), py(150, z) - 1, 26 / z, 2 / z + 0.6); }
    for (let k = -1; k <= 1; k += 2) for (let i = 0; i < 40; i++) { const z = 0.6 + i * i * 0.04; linie(e, [[px(k * 45, z), py(150, z)], [px(k * 45, z + 0.3), py(150, z + 0.3)]], 'rgba(60,70,100,.25)', 4 / z + 0.5); }      // Schlittenspuren
    // Häuser beider Seiten
    const farben = [['#8a6f48', '#c49a58'], ['#8f5f58', '#c68a76'], ['#7d7a68', '#b5ae8c'], ['#667a6a', '#9db094'], ['#8a6a46', '#c8975a'], ['#6f6678', '#a99cb4']];
    const haeuser = [[0.5, 1.5], [1.5, 2.5], [2.5, 3.8], [3.8, 5.6], [5.6, 8.5], [8.5, 14], [14, 30]];
    [[330, 280, 'r'], [-830, 232, 'l']].forEach(([xw, hoeh, seite]) => {
        haeuser.forEach(([z0, z1], i) => {
            const [wf, df] = farben[(i + (seite === 'l' ? 3 : 0)) % farben.length], top = 150 - hoeh - (i % 2) * 24;
            const gr = e.createLinearGradient(px(xw, z0), 0, px(xw, z1), 0); gr.addColorStop(0, wf); gr.addColorStop(1, df);
            wandquad(e, xw, z0, z1, top, 150, gr);
            wandquad(e, xw, z0, z1, top, top + 14, 'rgba(255,240,210,.55)');
            wandquad(e, xw, z0, z1, 150 - 26, 150, 'rgba(40,40,60,.35)');
            const dz = 0.13 * z0, floors = Math.floor((150 - top - 30) / 62);
            for (let z = z0 + dz * 0.4; z + dz * 0.5 < z1; z += dz) for (let f = 0; f < floors; f++) {
                const y1 = top + 28 + f * 62, lit = ((Math.floor(z * 11) * 7 + f * 3 + i) % 7) < 2;
                wandquad(e, xw, z, z + dz * 0.5, y1, y1 + 38, lit ? '#f6c66a' : '#2a3250');
                wandquad(e, xw, z, z + dz * 0.5, y1 - 4, y1, 'rgba(225,215,195,.6)');
            }
            wandquad(e, xw, z1 - 0.01, z1 + 0.01, top, 150, 'rgba(30,30,60,.35)');
        });
    });
    // Geländer am Kanal und Laternen
    for (let z = 0.62; z < 30; z += 0.1 + z * 0.05) linie(e, [[px(-300, z), py(150, z)], [px(-300, z), py(80, z)]], '#14161e', 3 / z + 0.5);
    linie(e, [[px(-300, 0.62), py(80, 0.62)], [px(-300, 30), py(80, 30)]], '#14161e', 2.4); linie(e, [[px(-300, 0.62), py(105, 0.62)], [px(-300, 30), py(105, 30)]], '#14161e', 1.4);
    [0.85, 1.7, 2.9, 4.8, 8].forEach(z => { linie(e, [[px(-280, z), py(150, z)], [px(-280, z), py(-40, z)]], '#14161e', 6 / z + 1); linie(e, [[px(-280, z), py(-40, z)], [px(-280, z) + 12 / z, py(-52, z)]], '#14161e', 3 / z + 0.8); });
}
function kutsche(c, x, y, s, t) {      // Seitenansicht, Fußpunkt (x, y), Länge ≈ 200·s, blickt nach links
    c.save(); c.translate(x, y); c.scale(s, s);
    rund(c, -90, -122, 150, 96, 14, '#17181c'); rund(c, -84, -116, 138, 84, 10, '#232630');
    c.fillStyle = '#c9a24a'; c.fillRect(-90, -62, 150, 4);
    rund(c, -66, -104, 44, 40, 4, '#d9a95a'); rund(c, 0, -104, 44, 40, 4, '#d9a95a');
    c.fillStyle = 'rgba(255,220,150,.55)'; c.fillRect(-62, -100, 36, 32); c.fillRect(4, -100, 36, 32);
    vieleck(c, [[-96, -125], [66, -125], [58, -138], [-86, -138]], '#17181c');
    [-60, 30].forEach(wx => { kreis(c, wx, -22, 26, '#14151a'); kreis(c, wx, -22, 20, '#6a5a3a'); kreis(c, wx, -22, 4, '#14151a'); for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3 + 0.2; linie(c, [[wx, -22], [wx + Math.cos(a) * 20, -22 + Math.sin(a) * 20]], '#14151a', 2); } });
    linie(c, [[-90, -36], [-130, -34]], '#14151a', 4);
    c.restore();
}
function attentat(c, t) {
    const f = t / 16;
    kamera(c, { x: lerp(512, 505, f), y: lerp(288, 312, f), zoom: lerp(1, 1.1, f) }, (c) => {
        c.drawImage(ebene(E('att-strasse'), strasse), 0, 0);
        [0.85, 1.7, 2.9, 4.8, 8].forEach((z, i) => schein(c, px(-280, z) + 12 / z, py(-56, z), 70 / z + 18, '#ffd58a', 0.5 + 0.08 * Math.sin(t * 3 + i)));
        // Kutsche, Gespann von der Seite (stehend), Kosaken der Eskorte
        const zk = 1.5, ks = 0.74, ky = py(150, zk);
        kutsche(c, px(40, zk), ky, ks, t);
        pferd(c, px(-130, zk), ky, 78 * ks / 0.74 * 0.82, { blick: -1, farbe: '#2a2220' });
        pferd(c, px(-160, zk) + 14, ky - 2, 74, { blick: -1, farbe: '#5a3d2c' });
        reiter(c, px(185, zk), ky + 6, 74, { blick: -1, farbe: '#3a2a22', lauf: t * 5 }, { gewand: 'uniform', farbe: '#2f3a4a', farbe2: '#b9a24a', kopf: 'pelz', riemen: false });
        reiter(c, px(-300, 1.0) + 40, py(150, 1.0) - 6, 100, { blick: 1, farbe: '#2c2420' }, { gewand: 'uniform', farbe: '#3a2f3a', farbe2: '#b9a24a', kopf: 'pelz', riemen: false });
        // Menschen eilen herbei (Silhouetten, nach Tiefe)
        const z = zufall(5);
        for (let i = 0; i < 9; i++) {
            const zz = z(1.9, 4.4), xw = z(-200, 260), x = px(xw, zz) + Math.sin(t * 0.6 + i) * 6 + (t % 8) * (i % 2 ? -3 : 4), y = py(150, zz), h = 170 / zz;
            figur(c, x, y, h, { silhouette: i % 3 ? '#1a1a24' : '#2a2430', gang: t * 7 + i * 2, arme: i % 3 === 0 ? 'hoch' : 'unten', blick: i % 2 ? -1 : 1, gewand: 'mantel', kopf: i % 4 === 0 ? 'zylinder' : 'pelz' });
        }
        // Rauch der Explosion steigt und zieht ab
        qualm(c, px(80, zk), ky - 14, t, { farbe: '#e0d2c8', n: 12, hoehe: 240, r0: 24, r1: 90, wind: 70, alpha: 0.6, tempo: 0.07, saat: 8 });
        qualm(c, px(60, zk), ky - 10, t + 3, { farbe: '#8a7f88', n: 8, hoehe: 150, r0: 20, r1: 60, wind: 40, alpha: 0.45, tempo: 0.08, saat: 9 });
        schnee(c, t, { n: 90, saat: 3, wind: 8, gr: 1.1, farbe: '#fff2e6' });
    });
    abschluss(c, 'att', 'rgba(40,60,110,0.12)', 0.55, '#0f1424');
}

// ---------- 1891: Transsib und Fabriken ----------
function lok(c, x, y, s, t) {      // Dampflok mit Tender, blickt nach rechts, Fußpunkt auf der Schiene (x = Vorderkante)
    c.save(); c.translate(x, y); c.scale(s, s);
    // Tender
    rund(c, -196, -52, 62, 40, 3, '#1b1d20'); c.fillStyle = '#7a2a22'; c.fillRect(-196, -22, 62, 3);
    // Kessel
    rund(c, -126, -60, 100, 38, 18, '#26282c'); c.fillStyle = verlauf(c, 0, -60, 0, -22, [[0, 'rgba(255,255,255,.22)'], [1, 'rgba(0,0,0,.1)']]); c.fillRect(-120, -58, 94, 30);
    c.fillStyle = '#7a2a22'; c.fillRect(-126, -34, 100, 4);
    vieleck(c, [[-22, -60], [-2, -50], [-2, -24], [-22, -24]], '#1e2024'); kreis(c, -3, -40, 11, '#c9c4b2'); kreis(c, -3, -40, 6, '#e8e0c0');
    vieleck(c, [[-82, -60], [-78, -86], [-62, -86], [-58, -60]], '#14161a'); vieleck(c, [[-86, -86], [-54, -86], [-60, -96], [-80, -96]], '#14161a');      // Schornstein
    kreis(c, -34, -66, 8, '#c49a3a', 6);
    rund(c, -168 + 78, -62, 18, 14, 3, '#c49a3a');
    rund(c, -178, -84, 52, 34, 3, '#2a2c30'); c.fillStyle = '#f3c56a'; c.fillRect(-170, -76, 12, 12); c.fillRect(-152, -76, 12, 12);     // Führerhaus
    vieleck(c, [[-182, -86], [-122, -86], [-130, -94], [-176, -94]], '#14161a');
    // Räder und Gestänge
    const dr = (wx, r) => { kreis(c, wx, -r, r, '#1b1d20'); kreis(c, wx, -r, r * 0.8, '#7a2a22'); kreis(c, wx, -r, r * 0.55, '#1b1d20'); const a = t * 3 + wx; kreis(c, wx + Math.cos(a) * r * 0.55, -r + Math.sin(a) * r * 0.55, 2.4, '#c9c4b2'); };
    [-100, -68, -36].forEach(w => dr(w, 15)); dr(-10, 8);
    linie(c, [[-100 + Math.cos(t * 3 - 100) * 8, -15 + Math.sin(t * 3 - 100) * 8], [-36 + Math.cos(t * 3 - 36) * 8, -15 + Math.sin(t * 3 - 36) * 8]], '#c9c4b2', 3);
    [-180, -150].forEach(w => dr(w, 9));
    c.restore();
}
function wagen(c, x, y, s, farbe) {      // Personenwagen, linke Kante x
    c.save(); c.translate(x, y); c.scale(s, s);
    rund(c, 0, -58, 80, 40, 3, farbe); c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(0, -26, 80, 8); c.fillStyle = 'rgba(255,255,255,.18)'; c.fillRect(0, -58, 80, 4);
    c.fillStyle = '#f3c56a'; for (let i = 0; i < 6; i++) c.fillRect(6 + i * 12.5, -50, 8, 12);
    vieleck(c, [[-2, -58], [82, -58], [76, -64], [4, -64]], '#1e2024');
    [14, 66].forEach(wx => { kreis(c, wx, -8, 8, '#1b1d20'); kreis(c, wx, -8, 3, '#6a6a6a'); }); c.fillStyle = '#1b1d20'; c.fillRect(0, -17, 80, 3);
    c.restore();
}
function doroga(c, t) {
    const f = Math.min(1, t / 20);
    kamera(c, { x: lerp(500, 512, f), y: 288, zoom: lerp(1.05, 1, weich(0, 16, t)) }, (c) => {
        c.drawImage(ebene(E('dor-welt'), (e) => {
            himmel(e, '#33486a', '#f6bc7c', 340); e.fillStyle = '#e0a67a'; e.fillRect(0, 330, B, 20); e.fillStyle = '#374a58'; e.fillRect(0, 346, B, 24); schein(e, 700, 330, 380, '#ffd88a', 0.8); kreis(e, 700, 330, 26, '#fff0c0');
            tupfen(e, 0, 30, B, 260, ['#6a7fa5', '#d89a8a', '#8f86a5'], 140, 6, 40, 0.12);
            huegel(e, 336, 16, 5, '#5a5f7e', 0); huegel(e, 352, 12, 9, '#374a58', 0);
            // Fabrikstadt am Horizont links
            e.fillStyle = '#4a4258'; e.fillRect(20, 322, 260, 14); for (let i = 0; i < 6; i++) { e.fillRect(30 + i * 40, 304, 28, 20); vieleck(e, [[30 + i * 40, 304], [44 + i * 40, 294], [58 + i * 40, 304]], '#4a4258'); }
            [60, 120, 180, 240].forEach((x, i) => e.fillRect(x, 252 - (i % 2) * 14, 7, 74));
            for (let i = 0; i < 12; i++) e.fillRect(300 + i * 14, 326 - ((i * 7) % 4) * 5, 12, 20);
            const z = zufall(8); for (let i = 0; i < 90; i++) tanne(e, i * 12 + z(-6, 6), 350 + z(-6, 8), z(30, 58), misch('#1f3a34', '#2c4a3c', z()));
            e.fillStyle = verlauf(e, 0, 350, 0, 360, [[0, 'rgba(255,200,140,.25)'], [1, 'rgba(255,200,140,0)']]); e.fillRect(0, 350, B, 10);
        }), 0, 0);
        wolken(c, t, { y: 150, farbe: '#f0b78e', alpha: 0.4, n: 4, tempo: 4, saat: 17, gr: 1.6 });
        [60, 120, 180, 240].forEach((x, i) => rauch(c, x + 3, 252 - (i % 2) * 14, t, { farbe: '#5d5568', n: 8, hoehe: 70, breite: 8, wind: 60, alpha: 0.5, tempo: 0.09, saat: 2 + i }));
        wasser(c, 362, t, { oben: '#e8a878', unten: '#2f4560', glanz: '#ffe8be', hoehe: 90, n: 60, saat: 4 });
        // Brücke: Fachwerk unter der Fahrbahn, Pfeiler im Wasser
        c.drawImage(ebene(E('dor-bruecke'), (e) => {
            [120, 330, 540, 750, 960].forEach(x => { vieleck(e, [[x - 14, 346], [x + 14, 346], [x + 18, 448], [x - 18, 448]], '#2a2c32'); vieleck(e, [[x - 14, 346], [x + 14, 346], [x + 18, 448], [x + 7, 448]], '#1d1f24'); });
            for (let i = 0; i < 52; i++) { const x0 = -10 + i * 20; linie(e, [[x0, 372], [x0 + 10, 350]], '#14161a', 2.2); linie(e, [[x0 + 10, 350], [x0 + 20, 372]], '#14161a', 2.2); }
            linie(e, [[-10, 373], [B + 10, 373]], '#14161a', 3.6); linie(e, [[-10, 348], [B + 10, 348]], '#14161a', 3.6);
            e.fillStyle = '#2b2218'; for (let x = -10; x < B + 20; x += 14) e.fillRect(x, 343, 8, 6);
            linie(e, [[-10, 342], [B + 10, 342]], '#8a8a90', 2);
            for (let i = 0; i < 7; i++) { const x = 70 + i * 160; linie(e, [[x, 342], [x, 288]], '#1c1a18', 3.4); linie(e, [[x - 14, 294], [x + 14, 294]], '#1c1a18', 2.2); linie(e, [[x - 10, 304], [x + 10, 304]], '#1c1a18', 1.6); }
        }), 0, 0);
        const S = 1.35, hx = 330 + t * 52, ys = 342;
        lok(c, hx, ys, S, t);
        [['#4a5e3f', 0], ['#5a4a36', 1], ['#3f5368', 2], ['#4a5e3f', 3], ['#5a4a36', 4]].forEach(([fa, i]) => wagen(c, hx - 205 * S - 87 * S * (i + 1), ys, S, fa));
        rauch(c, hx - 70 * S, ys - 98 * S, t, { farbe: '#efe6dc', n: 18, hoehe: 90, breite: 26, wind: -230, alpha: 0.6, tempo: 0.2, saat: 3 });
        schein(c, hx - 3 * S, ys - 38 * S, 70, '#ffe2a0', 0.5);
        // Vordergrund: Damm mit Gleisbauern, die Schwellen und eine Schiene tragen
        c.drawImage(ebene(E('dor-damm'), (e) => {
            vieleck(e, [[0, 442], [B, 430], [B, H], [0, H]], verlauf(e, 0, 430, 0, H, [[0, '#4a3a2c'], [1, '#2a2018']]));
            tupfen(e, 0, 436, B, 140, ['#6a5844', '#3a2c20', '#7a6850'], 260, 6, 12, 0.3);
        }), 0, 0);
        for (let i = 0; i < 5; i++) {
            const x = 90 + i * 74, y = 492 + (i % 2) * 7, h = 118; schatten(c, x, y, h);
            figur(c, x + Math.sin(t * 1.4 + i) * 1.5, y, h, { gewand: 'hemd', farbe: ['#8a7a60', '#6f7f8a', '#7a4a3a', '#6a6a52', '#8a6a4a'][i], kopf: i % 2 ? 'schiebermuetze' : 'tuch', kopfFarbe: '#4a4036', arme: 'hoch', armV: [0.12, -0.84], armH: [-0.1, -0.84], gang: t * 2 + i, haar: '#3a2c20', bart: i === 2 ? '#5a4636' : null, hose: '#3a3836' });
        }
        linie(c, [[40, 400], [480, 392]], '#2a2a30', 6); linie(c, [[40, 398], [480, 390]], '#b4b4bc', 3.4);
        tanne(c, 990, 570, 420, '#16302a'); tanne(c, 900, 600, 320, '#1b3830');
    });
    abschluss(c, 'dor', 'rgba(255,170,110,0.07)', 0.45, '#10131c');
}

// ---------- 1880: die großen Romane ----------
function globus(c, x, y, r) {
    c.save(); c.fillStyle = '#5a3f26'; c.fillRect(x - r * 0.1, y + r * 0.6, r * 0.2, r * 2.6); rund(c, x - r * 0.6, y + r * 3.1, r * 1.2, r * 0.16, 3, '#5a3f26');
    kreis(c, x, y, r, '#3b5a74'); c.beginPath(); c.arc(x, y, r, 0, PI2); c.clip();
    c.fillStyle = '#8f9a58'; c.beginPath(); c.moveTo(x - r * 0.1, y - r * 0.6); c.quadraticCurveTo(x + r * 0.5, y - r * 0.8, x + r * 0.9, y - r * 0.1); c.quadraticCurveTo(x + r * 0.5, y + r * 0.4, x + r * 0.1, y + r * 0.1); c.quadraticCurveTo(x - r * 0.3, y + r * 0.2, x - r * 0.4, y - r * 0.2); c.closePath(); c.fill();
    c.fillStyle = '#b5392a'; c.beginPath(); c.moveTo(x + r * 0.1, y - r * 0.5); c.quadraticCurveTo(x + r * 0.5, y - r * 0.6, x + r * 0.8, y - r * 0.2); c.quadraticCurveTo(x + r * 0.4, y - r * 0.1, x + r * 0.1, y - r * 0.3); c.closePath(); c.fill();
    c.fillStyle = verlauf(c, x - r, y - r, x + r, y + r, [[0, 'rgba(255,230,180,.45)'], [0.5, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,.5)']]); c.fillRect(x - r, y - r, r * 2, r * 2);
    c.restore();
}
function knigi(c, t) {
    const f = weich(1, 14, t);
    const fl = 0.04 * Math.sin(t * 7.3) + 0.03 * Math.sin(t * 12.1 + 1);
    kamera(c, { x: lerp(560, 512, f), y: lerp(330, 288, f), zoom: lerp(1.55, 1, f) }, (c) => {
        c.drawImage(ebene(E('kn-raum'), (e) => {
            e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, '#3c2a22'], [1, '#1f1511']]); e.fillRect(0, 0, B, H);
            tupfen(e, 0, 0, B, 420, ['#4a3328', '#2c1f19', '#553a2c'], 200, 3, 40, 0.15);
            // Regal links
            e.fillStyle = '#2b1d16'; e.fillRect(0, 36, 330, 380); const z = zufall(9);
            for (let r = 0; r < 6; r++) { const y = 44 + r * 62; let x = 12; while (x < 316) { const w = z(7, 17), hh = z(38, 54); e.fillStyle = wahl(z, ['#6b2c28', '#2f4a3c', '#3f3a58', '#7a5a2c', '#8a7a58', '#3a2a22', '#5a3a4a', '#2c3e50']); e.fillRect(x, y + 56 - hh, w, hh); e.fillStyle = '#c9a24a'; e.fillRect(x + 1, y + 56 - hh + 6, w - 2, 1.5); x += w + 0.6; } e.fillStyle = '#4a3324'; e.fillRect(6, y + 56, 318, 6); }
            // Fenster rechts mit Vorhang
            e.fillStyle = '#4a3324'; e.fillRect(690, 70, 230, 270); e.fillStyle = verlauf(e, 0, 80, 0, 330, [[0, '#1e2e44'], [1, '#34486a']]); e.fillRect(700, 80, 210, 250);
            e.fillStyle = '#4a3324'; e.fillRect(803, 80, 5, 250); e.fillRect(700, 195, 210, 5);
            e.fillStyle = '#5a1f1f'; vieleck(e, [[690, 62], [740, 62], [724, 340], [690, 340]], '#5a1f1f'); vieleck(e, [[920, 62], [878, 62], [896, 340], [920, 340]], '#5a1f1f');
            e.fillStyle = '#3a1414'; for (let i = 0; i < 5; i++) e.fillRect(696 + i * 9, 62, 2, 278);
            // Wandleiste
            e.fillStyle = '#2a1c15'; e.fillRect(0, 410, B, 12); e.fillStyle = '#3a281d'; e.fillRect(0, 422, B, 150);
            // Schreibtisch
            vieleck(e, [[230, 366], [900, 366], [930, 392], [210, 392]], '#6a4a30'); e.fillStyle = '#4a3220'; e.fillRect(210, 392, 720, 200);
            e.fillStyle = '#5a3d27'; e.fillRect(228, 402, 320, 70); e.fillRect(572, 402, 320, 70); e.fillStyle = '#c9a24a'; e.fillRect(378, 432, 20, 5); e.fillRect(722, 432, 20, 5);
        }), 0, 0);
        globus(c, 968, 318, 44);
        c.save(); c.beginPath(); c.rect(700, 80, 210, 250); c.clip(); schnee(c, t, { n: 70, saat: 8, wind: 10, gr: 0.9 }); c.restore();
        // Der Schreiber (Tolstoi-Typ): Oberkörper hinter dem Tisch, die Hand schreibt
        figur(c, 470, 534, 330, {
            gewand: 'hemd', farbe: '#6c7a8c', farbe2: '#4b3a2a', hose: '#3a3430', haut: '#dab08c', haar: '#d6d2c8', bart: '#e6e2d8', glatze: true, kopf: null,
            arme: 'vor', armV: [0.3 + 0.01 * Math.sin(t * 5), -0.54 + 0.004 * Math.sin(t * 9)], armH: [0.1, -0.52],
            hand: (c) => { linie(c, [[0, 0], [-0.07, -0.19]], '#efe9dc', 0.01); linie(c, [[0, 0], [0.012, 0.01]], '#222', 0.008); },
        });
        // Tisch noch einmal vor die Beine
        vieleck(c, [[230, 366], [900, 366], [930, 392], [210, 392]], '#6a4a30'); c.fillStyle = '#4a3220'; c.fillRect(210, 392, 720, 200);
        c.fillStyle = '#5a3d27'; c.fillRect(228, 402, 320, 70); c.fillRect(572, 402, 320, 70); c.fillStyle = '#c9a24a'; c.fillRect(378, 432, 20, 5); c.fillRect(722, 432, 20, 5);
        // Papier mit wachsender Schrift, Tintenfass
        vieleck(c, [[520, 372], [640, 372], [660, 388], [506, 388]], '#efe6d0');
        const lang = 20 + 90 * rampe(0, 18, t);
        for (let i = 0; i < 3; i++) linie(c, [[528 + i * 3, 376 + i * 4], [528 + i * 3 + Math.min(lang, 100 - i * 14), 376 + i * 4]], 'rgba(40,30,30,.65)', 0.8);
        rund(c, 454, 360, 16, 10, 2, '#1a1a1e'); linie(c, [[462, 360], [462, 351]], '#1a1a1e', 2);
        // Bücher mit Namen auf dem Rücken
        [['ТОЛСТОЙ', '#6b2c28', 0], ['ДОСТОЕВСКИЙ', '#2f4a3c', 1], ['ЧЕХОВ', '#3f3a58', 2]].forEach(([n, fa, i]) => {
            const x = 706 + (i === 1 ? 6 : 0), y = 364 - i * 25;
            rund(c, x, y - 24, 150, 24, 3, fa); c.fillStyle = '#e6d9b8'; c.fillRect(x + 4, y - 4, 142, 3);
            c.fillStyle = '#c9a24a'; c.fillRect(x + 10, y - 22, 3, 20); c.fillRect(x + 137, y - 22, 3, 20);
            schrift(c, n, x + 75, y - 12, 11, '#e2c46a', { font: '"PT Serif"', dick: 700, sperr: 1 });
        });
        // Petroleumlampe und ihr Licht
        c.fillStyle = '#3b3b34'; c.fillRect(634, 330, 12, 36); rund(c, 622, 360, 36, 8, 3, '#8a6a3a');
        c.fillStyle = 'rgba(255,238,190,.5)'; c.beginPath(); c.ellipse(640, 316, 14, 22, 0, 0, PI2); c.fill();
        kreis(c, 640, 318, 5, '#fff2c0', 9 + fl * 30);
        vieleck(c, [[616, 304], [664, 304], [650, 288], [630, 288]], '#2f5a46');
        schein(c, 640, 320, 420, '#ffcf7a', 0.55 + fl); schein(c, 640, 330, 140, '#fff0c0', 0.5 + fl);
    });
    abschluss(c, 'kn', null, 0.62, '#0a0604');
}

export default {
    id: 'krepostnoe',
    plakat: { szene: 'manifest', t: 3 },
    szenen: { pole, dekabristy, manifest, attentat, doroga, knigi },
};
