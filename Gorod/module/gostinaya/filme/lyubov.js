// «Любо́вь в Москве́» – Mini-Soap, 20:30. Stil: schmalziges Rosa-Gold, Weichzeichner-Glanz, schwebende Herzen,
// dramatische Nahaufnahmen mit schräger Teilung, langsame Fahrten. Figuren: figuren.js (Halbfiguren mit Mimik).
import * as P from './pinsel.js';
import { darsteller, kopf, hand, spricht, mundauf, blinzeln } from './figuren.js';

const { B, H, klemm, lerp, weich, rampe, misch, dunkler, heller, mitAlpha, verlauf, schein, kreis, linie, vieleck, ebene } = P;
const PI2 = Math.PI * 2;
const ohneAkzent = (s) => String(s).replace(/\u0301/g, '');

// ---------------- Rollen ----------------
const LENA = { frau: true, frisur: 'lang', haar: '#8c3b1f', augen: '#3f6b4f', lippen: '#c23a55', kleidung: 'pulli', farbe: '#d86f8c', saat: 1.3 };
const ANDREJ = { frisur: 'kurz', haar: '#2b2119', augen: '#4a3a2a', kleidung: 'mantel', farbe: '#27406b', schal: '#d8a93c', saat: 4.1 };
const lena = (c, t, s, x, y, r, e) => darsteller(c, t, s, 'Лена', LENA, x, y, r, e);
const andrej = (c, t, s, x, y, r, e) => darsteller(c, t, s, 'Андрей', ANDREJ, x, y, r, e);
const sid = (s, vorgabe) => (s && s.id) || vorgabe;

// ---------------- Kleinkram ----------------
function herz(c, x, y, s, f) {
    c.beginPath(); c.moveTo(x, y + s * 0.35); c.bezierCurveTo(x - s * 1.1, y - s * 0.4, x - s * 0.5, y - s * 1.1, x, y - s * 0.45);
    c.bezierCurveTo(x + s * 0.5, y - s * 1.1, x + s * 1.1, y - s * 0.4, x, y + s * 0.35); c.fillStyle = f; c.fill();
}
// Schwebende Lichtkreise und Herzen (Bokeh), steigen langsam auf
function bokeh(c, t, { n = 14, saat = 1, farben = ['#ff9ec0', '#ffd27a', '#ffffff'], alpha = 0.22, herzen = 0.35, gr = 1, y0 = -40, y1 = H + 40 } = {}) {
    const z = P.zufall(saat);
    c.save(); c.globalCompositeOperation = 'lighter';
    for (let i = 0; i < n; i++) {
        const x = z(0, B) + Math.sin(t * 0.4 + i) * 18, sp = z(10, 26), s = z(10, 34) * gr, ph = z(0, 1), f = farben[i % farben.length];
        const lauf = (ph + t * sp / (y1 - y0) * 0.6) % 1, y = y1 - lauf * (y1 - y0), a = alpha * Math.sin(lauf * Math.PI);
        if (i / n < herzen) herz(c, x, y, s * 0.8, mitAlpha(f, a * 1.2)); else { kreis(c, x, y, s, mitAlpha(f, a)); c.beginPath(); c.arc(x, y, s, 0, PI2); c.strokeStyle = mitAlpha(f, a * 0.8); c.lineWidth = 1.5; c.stroke(); }
    }
    c.restore();
}
const weichVignette = (c, f = '#4a0a26', a = 0.55) => { const g = c.createRadialGradient(B / 2, H / 2, 260, B / 2, H / 2, 720); g.addColorStop(0, mitAlpha(f, 0)); g.addColorStop(1, mitAlpha(f, a)); c.fillStyle = g; c.fillRect(0, 0, B, H); };
const glanz = (c, x, y, r, t, f = '#fff') => { const a = 0.6 + 0.4 * Math.sin(t * 3 + x); c.save(); c.globalCompositeOperation = 'lighter'; linie(c, [[x - r, y], [x + r, y]], mitAlpha(f, a * 0.8), 1.6); linie(c, [[x, y - r], [x, y + r]], mitAlpha(f, a * 0.8), 1.6); kreis(c, x, y, r * 0.18, mitAlpha(f, a)); c.restore(); };

// ---------------- Titel / Schluss ----------------
function titel(c, t) {
    const auf = weich(0, 1.2, t);
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#7b1f58'], [0.55, '#d9487a'], [1, '#ffb27a']]); c.fillRect(0, 0, B, H);
    schein(c, B / 2, 250, 520, '#ffd6e6', 0.55 * auf);
    bokeh(c, t + 3, { n: 26, saat: 5, alpha: 0.35, herzen: 0.6, gr: 1.6 });
    c.save(); c.globalAlpha = auf;
    const g = 1 + Math.sin(t * 2.4) * 0.02, y = 270 - (1 - auf) * 24;
    c.translate(B / 2, y); c.scale(g, g);
    P.schrift(c, 'Любовь в Москве', 5, 7, 128, 'rgba(70,5,40,.55)', { font: '"Caveat"', dick: 700 });
    c.lineWidth = 9; c.strokeStyle = '#7b1f58'; c.lineJoin = 'round'; c.font = '700 128px Caveat'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.strokeText('Любовь в Москве', 0, 0);
    P.schrift(c, 'Любовь в Москве', 0, 0, 128, '#fff4f8', { font: '"Caveat"', dick: 700 });
    c.restore();
    c.save(); c.globalAlpha = weich(0.8, 1.8, t);
    herz(c, B / 2, 380, 26 + Math.sin(t * 5) * 2, '#ffe6a8'); P.schrift(c, 'Мелодрама в одной серии', B / 2, 432, 30, '#fff0dc', { font: 'Manrope', dick: 600, sperr: 2 });
    c.restore(); glanz(c, 640, 214, 22, t); glanz(c, 250, 300, 14, t + 1);
    weichVignette(c, '#3a0420', 0.5);
}
function schluss(c, t) {
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#3a0a2a'], [1, '#12060f']]); c.fillRect(0, 0, B, H);
    const a = Math.min(1, t / 0.7), s = 1 + Math.sin(t * 6) * 0.06;
    c.save(); c.globalAlpha = a; herz(c, B / 2, 230, 90 * s, '#d9487a'); herz(c, B / 2 - 20, 205, 24, 'rgba(255,255,255,.35)'); P.schrift(c, 'Конец первой серии', B / 2, 380, 48, '#ffd9e6', { font: '"Caveat"', dick: 700 }); c.restore();
}

// ---------------- Café ----------------
function kafeHintergrund(c) {
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#6a2a3a'], [0.6, '#4a1e2c'], [1, '#2a1018']]); c.fillRect(0, 0, B, H);
    // Täfelung
    c.fillStyle = '#5b3226'; c.fillRect(0, 330, B, 250);
    for (let x = 0; x < B; x += 128) { c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(x + 8, 348, 112, 150); c.strokeStyle = 'rgba(255,200,150,.18)'; c.lineWidth = 2; c.strokeRect(x + 8, 348, 112, 150); }
    c.fillStyle = '#7a4a34'; c.fillRect(0, 326, B, 10);
    // Fenster mit Abend-Moskau
    const wx = 352, wy = 44, ww = 320, wh = 290;
    c.save(); c.beginPath(); c.roundRect(wx, wy, ww, wh, [150, 150, 6, 6]); c.clip();
    c.fillStyle = verlauf(c, 0, wy, 0, wy + wh, [[0, '#1a1c4d'], [0.55, '#6c3f7e'], [1, '#f0a07a']]); c.fillRect(wx, wy, ww, wh);
    P.sterne(c, 0, 40, 3, wy + 90);
    // Stadtrand
    c.fillStyle = '#2b1f40'; for (let i = 0; i < 12; i++) { const x = wx + i * 28 - 6, h = 40 + ((i * 53) % 70); c.fillRect(x, wy + wh - h, 22, h); }
    c.fillStyle = '#ffd27a'; for (let i = 0; i < 40; i++) { const x = wx + 6 + (i * 37) % ww, y = wy + wh - 70 + (i * 29) % 60; c.fillRect(x, y, 3, 3); }
    P.kremlturm(c, wx + 215, wy + wh + 4, 190, { nacht: true, uhr: true });
    P.zinnenmauer(c, wx + 100, wx + ww, wy + wh - 40, 42, '#6a2a2f');
    [[wx + 90, 0, 40, '#e0b64c'], [wx + 124, 14, 30, '#2f8f6f'], [wx + 58, 20, 28, '#c23b32']].forEach(([x, dy, r, f]) => P.kuppel(c, x, wy + wh - 80 + dy, r, dunkler(f, 0.35)));
    c.fillStyle = '#3a2438'; c.fillRect(wx + 44, wy + wh - 80, 94, 80);
    c.restore();
    // Rahmen + Vorhänge
    c.lineWidth = 10; c.strokeStyle = '#2a1410'; c.beginPath(); c.roundRect(wx, wy, ww, wh, [150, 150, 6, 6]); c.stroke();
    c.lineWidth = 4; c.beginPath(); c.moveTo(wx + ww / 2, wy); c.lineTo(wx + ww / 2, wy + wh); c.moveTo(wx, wy + 150); c.lineTo(wx + ww, wy + 150); c.stroke();
    [[wx - 90, 1], [wx + ww + 90, -1]].forEach(([x, s]) => { c.fillStyle = '#b8344f'; c.beginPath(); c.moveTo(x - s * 20, 0); c.lineTo(x + s * 70, 0); c.quadraticCurveTo(x + s * 55, 190, x + s * 78, 336); c.lineTo(x - s * 20, 336); c.closePath(); c.fill();
        for (let i = 0; i < 5; i++) linie(c, [[x - s * 10 + s * i * 16, 0], [x - s * 10 + s * i * 16 + s * 4, 330]], 'rgba(0,0,0,.2)', 4); });
    // Hängelampen
    [[150], [874]].forEach(([x]) => { linie(c, [[x, 0], [x, 120]], '#1a0c10', 3); c.beginPath(); c.moveTo(x - 36, 150); c.quadraticCurveTo(x, 90, x + 36, 150); c.closePath(); c.fillStyle = '#e8b04a'; c.fill(); });
    // Regal mit Tassen links und rechts
    c.fillStyle = '#3a1f18'; c.fillRect(0, 210, 120, 8); c.fillRect(904, 210, 120, 8);
    for (let i = 0; i < 4; i++) { rund(c, 12 + i * 28, 190, 18, 20, '#f2e6d4'); rund(c, 912 + i * 28, 190, 18, 20, '#f2e6d4'); }
}
const rund = P.rund;
function tisch(c, t, tasse = true) {
    c.fillStyle = verlauf(c, 0, 410, 0, H, [[0, '#8a5a3a'], [1, '#4a2a1c']]); c.fillRect(0, 410, B, H - 410);
    c.fillStyle = 'rgba(255,255,255,.1)'; c.fillRect(0, 410, B, 3);
    c.fillStyle = '#f4c6d2'; c.beginPath(); c.moveTo(0, 422); c.lineTo(B, 422); c.lineTo(B, H); c.lineTo(0, H); c.closePath(); c.globalAlpha = 0.9; c.fill(); c.globalAlpha = 1;
    // Kerze
    c.fillStyle = '#f1e8d6'; c.fillRect(498, 380, 28, 60); P.feuer(c, 512, 380, 36, t, 2);
    if (tasse) [[250, 438], [790, 438]].forEach(([x, y]) => { kreis(c, x, y, 52, '#f4efe8', 14); kreis(c, x, y - 2, 34, '#fff8ef', 9); kreis(c, x, y - 4, 26, '#6a3a22', 6); c.beginPath(); c.arc(x + 44, y - 12, 14, -1.2, 1.2); c.strokeStyle = '#f4efe8'; c.lineWidth = 7; c.stroke();
        for (let i = 0; i < 3; i++) { const a = (t * 0.5 + i / 3) % 1; c.globalAlpha = 0.35 * (1 - a); kreis(c, x + Math.sin(a * 6 + i) * 8, y - 24 - a * 70, 9 + a * 12, '#fff'); } c.globalAlpha = 1; });
}
function kafe(c, t, s) {
    const id = sid(s, 'sneg'), z = 1 + 0.012 * Math.min(t, 24);
    P.kamera(c, { x: 512, y: 288, zoom: z }, (c) => {
        c.drawImage(ebene('lyubov-kafe', kafeHintergrund), 0, 0);
        c.save(); c.beginPath(); c.roundRect(352, 44, 320, 290, [150, 150, 6, 6]); c.clip(); P.schnee(c, t, { n: 40, saat: 8, wind: 14, gr: 1.5 }); c.restore();
        schein(c, 150, 150, 230, '#ffcf80', 0.45); schein(c, 874, 150, 230, '#ffcf80', 0.45);
        const lenaSpr = id === 'opazdyvaet';
        lena(c, t, s, id === 'privet' ? 270 : 330, 236, 88, id === 'sneg'
            ? { mimik: 'traurig', dreh: 0.5, blick: [0.9, -0.3], arme: { l: [-1.7, 7, 'offen', 0], r: [0.4, 3.5, 'offen', -0.4] } }
            : lenaSpr ? { mimik: 'zornig', dreh: 0.3, blick: [0.6, 0], arme: { r: [1.1, 2.8, 'zeigt', -0.3], l: [-1.7, 7, 'offen', 0] } }
                : { mimik: 'froh', dreh: 0.45, blick: [0.9, 0], arme: { r: [0.6, 3.4, 'offen', -0.4], l: [-1.7, 7, 'offen', 0] } });
        if (id === 'privet') andrej(c, t, s, 740, 240, 92, { mimik: 'froh', dreh: -0.45, blick: [-0.9, 0.1], arme: { l: [-0.9, 3.0, 'offen', 0.4], r: [1.7, 7, 'offen', 0] } });
        tisch(c, t);
        bokeh(c, t, { n: 6, saat: 3, alpha: 0.2, herzen: 0.4 });
        schein(c, 512, 330, 220, '#ffb070', 0.3);
        weichVignette(c, '#3a0a1a', 0.5);
    });
}

// ---------------- Das Foto: schräg geteilte Nahaufnahme ----------------
function foto(c, t, s) {
    const id = sid(s, 'foto'), lenaAn = id === 'foto', z = 1 + 0.02 * Math.min(t, 16), sw = Math.sin(t * 14) * 0.6;
    P.kamera(c, { x: 512, y: 288, zoom: z }, (c) => {
        // links: Lena, rosa Glut; rechts: Andrej, tiefes Blau
        c.save(); c.beginPath(); c.moveTo(-40, -20); c.lineTo(640, -20); c.lineTo(420, H + 20); c.lineTo(-40, H + 20); c.closePath(); c.clip();
        c.fillStyle = verlauf(c, 0, 0, 600, H, [[0, '#ff7aa8'], [1, '#8a1f52']]); c.fillRect(0, 0, B, H);
        schein(c, 250, 220, 420, '#ffd2e0', 0.6); bokeh(c, t, { n: 10, saat: 2, alpha: 0.3, herzen: 0.7, gr: 1.4 });
        const mimL = lenaAn ? (id === 'foto' ? 'zornig' : 'traurig') : 'traurig';
        lena(c, t, s, 250, lenaAn ? 248 : 270, lenaAn ? 128 : 104, lenaAn ? { mimik: 'zornig', dreh: 0.25, blick: [0.9, 0.5], wange: 0.4 } : { mimik: mimL, dreh: 0.3, blick: [0.9, 0.6] });
        c.restore();
        c.save(); c.beginPath(); c.moveTo(640, -20); c.lineTo(B + 40, -20); c.lineTo(B + 40, H + 20); c.lineTo(420, H + 20); c.closePath(); c.clip();
        c.fillStyle = verlauf(c, 1024, 0, 500, H, [[0, '#2f4f9a'], [1, '#101a3c']]); c.fillRect(0, 0, B, H);
        schein(c, 780, 200, 380, '#9db8ff', 0.35);
        if (!lenaAn) c.rotate(0);
        andrej(c, t, s, lenaAn ? 790 : 770, lenaAn ? 282 : 250, lenaAn ? 100 : 128, lenaAn ? { mimik: 'angst', dreh: -0.3, blick: [-0.9, 0.3], neigung: sw * 0.02 } : { mimik: 'angst', dreh: -0.25, blick: [-0.9, 0.4], neigung: sw * 0.02, arme: { l: [-0.5, 2.9, 'offen', 0.5], r: [1.7, 7, 'offen', 0] } });
        // Schweißtropfen
        if (!lenaAn || true) { const a = (t * 0.7) % 1, dx = lenaAn ? 790 : 770, dy = lenaAn ? 282 : 250, r = lenaAn ? 100 : 128; c.globalAlpha = 1 - a * a; c.beginPath(); c.ellipse(dx + r * 0.78, dy - r * 0.6 + a * r * 0.9, 5, 8, 0, 0, PI2); c.fillStyle = '#bfe6ff'; c.fill(); c.globalAlpha = 1; }
        c.restore();
        // Trennlicht
        c.save(); c.globalCompositeOperation = 'lighter'; linie(c, [[640, -20], [420, H + 20]], 'rgba(255,255,255,.7)', 5); linie(c, [[640, -20], [420, H + 20]], 'rgba(255,180,220,.35)', 18); c.restore();
        // Handy mit Foto
        c.save(); c.translate(512, 330 + Math.sin(t * 2) * 3); c.rotate(-0.09 + sw * 0.004);
        schein(c, 0, -20, 190, '#cfe4ff', 0.35);
        rund(c, -88, -140, 176, 290, 24, '#14161c'); rund(c, -80, -128, 160, 266, 16, '#eef3fb');
        c.save(); c.beginPath(); c.roundRect(-72, -116, 144, 120, 8); c.clip();
        c.fillStyle = verlauf(c, 0, -116, 0, 4, [[0, '#ffd8a8'], [1, '#f08aa0']]); c.fillRect(-72, -116, 144, 120);
        c.fillStyle = '#fff'; c.beginPath(); c.arc(0, -40, 90, 0, PI2); c.globalAlpha = 0.2; c.fill(); c.globalAlpha = 1;
        kopf(c, -24, -44, 24, { ...ANDREJ, mimik: 'froh', ohr: true, dreh: 0.2 });
        kopf(c, 24, -40, 22, { ...LENA, haar: '#d7b061', frisur: 'bob', mimik: 'lachen', dreh: -0.2, lippen: '#d83b5a' });
        P.schrift(c, '♥', 0, -92, 22, '#e23b5a', { font: 'Manrope', dick: 800 });
        c.restore();
        c.fillStyle = '#c9d3e4'; for (let i = 0; i < 3; i++) c.fillRect(-60, 18 + i * 20, 120 - i * 28, 7);
        rund(c, -56, 90, 112, 34, 10, '#2f8fe0'); c.restore();
        // halten: Hand
        hand(c, 470, 470 + Math.sin(t * 2) * 3, 78, 'faust', -0.12, '#f0c5a6');
        weichVignette(c, '#14061c', 0.55);
    });
}

// ---------------- Brücke im Schnee ----------------
function brueckeHintergrund(c) {
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#2a2d6b'], [0.42, '#a45c92'], [0.62, '#f2a98a'], [1, '#f6c9a0']]); c.fillRect(0, 0, B, H);
    // Skyline Moskau: Kremlmauer mit Türmen, Basilius
    c.fillStyle = '#4b3a63'; for (let i = 0; i < 20; i++) { const x = i * 56 - 10, h = 50 + ((i * 71) % 90); c.fillRect(x, 330 - h, 48, h + 20); }
    c.fillStyle = '#5a3a4f'; P.zinnenmauer(c, 0, B, 330, 46, '#7a3a44');
    P.kremlturm(c, 700, 340, 190, { nacht: true, uhr: true }); P.kremlturm(c, 330, 340, 150, { nacht: true }); P.kremlturm(c, 900, 340, 120, { nacht: true });
    [[520, 0, 38, '#c23b32'], [572, 12, 30, '#2f8f6f'], [468, 10, 28, '#e0b64c'], [544, -34, 26, '#6a3fa0']].forEach(([x, dy, r, f]) => { c.fillStyle = '#6a3a4f'; c.fillRect(x - r * 0.55, 270 + dy + r * 0.8, r * 1.1, 60 - dy); P.kuppel(c, x, 270 + dy, r, dunkler(f, 0.2)); });
    c.fillStyle = '#ffd27a'; for (let i = 0; i < 60; i++) c.fillRect((i * 97) % B, 250 + ((i * 43) % 100), 3, 4);
    // Fluss mit Eisschollen und Lichtbahn
    c.fillStyle = verlauf(c, 0, 350, 0, H, [[0, '#6c5a96'], [1, '#2a2a5a']]); c.fillRect(0, 350, B, H - 350);
    for (let i = 0; i < 40; i++) { const x = (i * 131) % B, y = 360 + ((i * 59) % 190); c.fillStyle = 'rgba(255,255,255,.35)'; c.beginPath(); c.ellipse(x, y, 30 + (i % 4) * 8, 5, 0, 0, PI2); c.fill(); }
}
function bruecke(c, t, s) {
    const id = sid(s, 'most'), z = 1 + 0.014 * Math.min(t, 24);
    P.kamera(c, { x: 512, y: 288, zoom: z }, (c) => {
        c.drawImage(ebene('lyubov-bruecke', brueckeHintergrund), 0, 0);
        schein(c, 560, 360, 380, '#ffd0a0', 0.5);
        // Geländer hinten + Laternen
        c.fillStyle = '#2a2236'; c.fillRect(0, 392, B, 16); for (let x = 0; x < B; x += 26) c.fillRect(x, 408, 8, 78);
        c.fillStyle = 'rgba(255,255,255,.85)'; c.fillRect(0, 388, B, 7);
        [110, 900].forEach((x) => { linie(c, [[x, 120], [x, 400]], '#1b1424', 9); kreis(c, x, 106, 20, '#fff2c8'); schein(c, x, 106, 190, '#ffd27a', 0.8); });
        // Figuren
        const lenaOben = id === 'most';
        lena(c, t, s, lenaOben ? 470 : 330, 230, 74, { kleidung: 'mantel', farbe: '#b8283a', hut: 'bommel', hutFarbe: '#f4f0ea', hutFarbe2: '#c23b32', mimik: lenaOben ? 'traurig' : 'traurig', dreh: lenaOben ? 0.15 : -0.5, blick: lenaOben ? [0, 0.7] : [-0.9, 0.4], neigung: lenaOben ? 0.12 : 0, arme: { l: [-1.7, 7, 'offen', 0], r: [0.05, 2.0, 'offen', -0.3] } });
        if (!lenaOben) andrej(c, t, s, 730, 232, 76, { kleidung: 'mantel', farbe: '#27406b', mimik: 'angst', dreh: -0.4, blick: [-0.9, 0.1], arme: { l: [-2.7, 2.4, 'offen', 0.6], r: [2.9, 2.6, 'offen', -0.6] } });
        // Träne
        if (lenaOben) { const a = (t * 0.5) % 1, x = 470 - 74 * 0.36 + 3; c.globalAlpha = 1 - a; kreis(c, x, 232 + 10 + a * 70, 4, '#cfeaff', 7); c.globalAlpha = 1; }
        bokeh(c, t, { n: 8, saat: 7, alpha: 0.1, herzen: 0.1, gr: 0.7 });
        P.schnee(c, t, { n: 90, saat: 6, wind: 24, gr: 1.7 });
        weichVignette(c, '#1a0a2a', 0.5);
    });
}

// ---------------- Blumen ----------------
function strauss(c, x, y, t) {
    c.save(); c.translate(x, y + Math.sin(t * 1.5) * 3);
    c.fillStyle = '#f4efe6'; c.beginPath(); c.moveTo(-70, -10); c.lineTo(70, -10); c.lineTo(22, 120); c.lineTo(-22, 120); c.closePath(); c.fill();
    c.fillStyle = 'rgba(0,0,0,.08)'; c.beginPath(); c.moveTo(0, -10); c.lineTo(70, -10); c.lineTo(22, 120); c.lineTo(0, 120); c.fill();
    const z = P.zufall(11);
    for (let i = 0; i < 9; i++) { const a = -Math.PI + i * Math.PI / 8 + 0.1; linie(c, [[0, 20], [Math.cos(a) * 60, -10 + Math.sin(a) * 50]], '#2f7a4a', 6); }
    for (let i = 0; i < 11; i++) {
        const a = -Math.PI * 0.95 + i * (Math.PI * 0.9) / 10, d = 50 + z(-12, 18), fx = Math.cos(a) * d * 1.05, fy = -26 + Math.sin(a) * d * 0.85 - 12, r = 21 + z(0, 8);
        kreis(c, fx, fy, r, i % 3 === 1 ? '#f06d8a' : '#c8243c'); kreis(c, fx - 2, fy - 2, r * 0.66, i % 3 === 1 ? '#f89ab0' : '#e0475a'); kreis(c, fx, fy, r * 0.3, i % 3 === 1 ? '#d84a6a' : '#9a1228');
        c.beginPath(); c.arc(fx, fy, r * 0.5, 0.4, 3.4); c.strokeStyle = 'rgba(100,0,20,.35)'; c.lineWidth = 2; c.stroke();
    }
    c.restore();
}
function blumen(c, t, s) {
    const id = sid(s, 'glupaya'), z = 1 + 0.018 * Math.min(t, 18);
    P.kamera(c, { x: 512, y: 288, zoom: z }, (c) => {
        c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#6e2a6a'], [0.5, '#e0608a'], [1, '#ffc7a0']]); c.fillRect(0, 0, B, H);
        schein(c, 512, 230, 560, '#fff0d0', 0.7);
        c.save(); c.translate(512, 250); c.rotate(t * 0.04); for (let i = 0; i < 16; i++) { c.rotate(PI2 / 16); vieleck(c, [[0, 0], [900, -40], [900, 40]], 'rgba(255,240,210,.1)'); } c.restore();
        bokeh(c, t, { n: 18, saat: 9, alpha: 0.42, herzen: 0.5, gr: 1.6 });
        const spL = id === 'glupaya';
        lena(c, t, s, 300, 218, 96, { kleidung: 'mantel', farbe: '#b8283a', hut: 'bommel', hutFarbe: '#f4f0ea', hutFarbe2: '#c23b32', mimik: spL ? 'lachen' : 'verliebt', dreh: 0.38, blick: [0.9, 0.1], neigung: 0.05, arme: { l: [-1.7, 7, 'offen', 0], r: [0.7, 3.3, 'offen', 0] } });
        andrej(c, t, s, 735, 224, 98, { mimik: spL ? 'froh' : 'verliebt', dreh: -0.38, blick: [-0.9, 0.1], neigung: -0.05, arme: { l: [-0.3, 3.8, 'faust', 0.3], r: [1.7, 7, 'offen', 0] } });
        strauss(c, 512, 335, t);
        hand(c, 490, 420, 58, 'faust', 0, '#e3b08c'); hand(c, 536, 424, 58, 'faust', 0, '#e3b08c');
        // fallende Blütenblätter
        const zz = P.zufall(5); for (let i = 0; i < 26; i++) { const x0 = zz(0, B), v = zz(18, 40), ph = zz(0, 6), y = (zz(0, H) + t * v) % (H + 40) - 20; c.save(); c.translate(x0 + Math.sin(t * 1.3 + ph) * 28, y); c.rotate(t * 1.5 + ph); c.beginPath(); c.ellipse(0, 0, 7, 4, 0, 0, PI2); c.fillStyle = i % 2 ? '#ffc0d0' : '#f0607d'; c.fill(); c.restore(); }
        glanz(c, 420, 250, 18, t); glanz(c, 620, 190, 14, t + 2); glanz(c, 520, 340, 12, t + 1);
        weichVignette(c, '#4a0a2a', 0.45);
    });
}

// ---------------- Cliffhanger ----------------
function finale(c, t, s) {
    const puls = Math.abs(Math.sin(t * 5)), zit = Math.sin(t * 38) * 2.2 * (t % 1.4 < 0.9 ? 1 : 0.2);
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#240a2e'], [1, '#4a0f3a']]); c.fillRect(0, 0, B, H);
    c.save(); c.translate(512, 270); c.rotate(-t * 0.06); for (let i = 0; i < 14; i++) { c.rotate(PI2 / 14); vieleck(c, [[0, 0], [900, -50], [900, 50]], `rgba(255,${60 + puls * 40},110,${0.05 + puls * 0.05})`); } c.restore();
    schein(c, 512, 290, 380, '#ff4d7a', 0.25 + puls * 0.25);
    // Klingelwellen
    for (let i = 0; i < 3; i++) { const a = (t * 1.3 + i / 3) % 1; c.beginPath(); c.arc(512, 290, 120 + a * 230, 0, PI2); c.strokeStyle = `rgba(255,190,210,${0.5 * (1 - a)})`; c.lineWidth = 4; c.stroke(); }
    lena(c, t, s, 190, 268, 84, { kleidung: 'mantel', farbe: '#b8283a', hut: 'bommel', hutFarbe: '#f4f0ea', hutFarbe2: '#c23b32', mimik: 'erstaunt', dreh: 0.45, blick: [0.9, 0], licht: { x: 0.8, art: 'hart', farbe: '#2a0a30' }, arme: { l: [-1.7, 7, 'offen', 0], r: [1.7, 7, 'offen', 0] } });
    andrej(c, t, s, 834, 272, 86, { mimik: 'erstaunt', dreh: -0.45, blick: [-0.9, 0], licht: { x: -0.8, art: 'hart', farbe: '#2a0a30' }, arme: { l: [-1.7, 7, 'offen', 0], r: [1.7, 7, 'offen', 0] } });
    // Handy, klingelnd
    c.save(); c.translate(512 + zit, 300); c.rotate(-0.06 + zit * 0.01);
    rund(c, -92, -150, 184, 300, 26, '#0d0e14'); rund(c, -84, -138, 168, 276, 18, '#1b2035');
    c.fillStyle = 'rgba(255,255,255,.14)'; c.beginPath(); c.arc(0, -64, 44, 0, PI2); c.fill();
    P.schrift(c, '?', 0, -64, 70, '#cfd8ee', { font: 'Manrope', dick: 800 });
    P.schrift(c, 'Неизвестный', 0, 6, 22, '#fff', { font: 'Manrope', dick: 800 }); P.schrift(c, 'номер', 0, 32, 22, '#fff', { font: 'Manrope', dick: 800 });
    kreis(c, -44, 100, 26, '#d33a4a'); kreis(c, 44, 100, 26 + puls * 3, '#2fb55a');
    c.restore();
    // Schlusssatz
    const a = weich(1.2, 2.4, t);
    c.save(); c.globalAlpha = a; c.font = '700 74px Caveat'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.lineWidth = 8; c.strokeStyle = 'rgba(40,0,30,.8)'; c.strokeText('Продолжение следует …', 512, 78 - (1 - a) * 12);
    c.fillStyle = '#ffe9a8'; c.fillText('Продолжение следует …', 512, 78 - (1 - a) * 12); c.restore();
    weichVignette(c, '#0a0210', 0.6);
}

export default {
    id: 'lyubov',
    plakat: { szene: 'blumy', t: 4 },
    titel,
    schluss,
    szenen: { kafe, foto, most: bruecke, blumy: blumen, final: finale },
};
