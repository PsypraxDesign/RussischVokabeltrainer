// Pinselkasten für die Filme im Kino des Mausoleums. Jede Szene ist eine Funktion (c, t): c = 2D-Kontext mit
// 1024 × 576 Punkten (B × H), t = Sekunden seit Szenenbeginn. Eine Szene merkt sich nichts – gleiche Zeit, gleiches Bild.
//
// Zeit:    weich(a, b, t) 0…1 weich zwischen a und b · rampe (linear) · lerp · zufall(saat) → Funktion (nie Math.random)
// Farbe:   misch('#a', '#b', f) · dunkler(f, n) · heller(f, n) · mitAlpha(farbe, a) · verlauf(c, x0, y0, x1, y1, [[0, f], …])
// Schichten: ebene(name, male, w?, h?) malt Unbewegtes einmal auf einen eigenen Canvas und gibt ihn zurück →
//            c.drawImage(ebene('himmel', (e) => …), x, y). Namen mit der Film-id beginnen ('rus-himmel').
//            Der Player räumt nach jeder Szene auf (leeren()).
// Bild:    kamera(c, { x, y, zoom }, fn) · vieleck · linie · kreis · huegel · wasser · wolken · schnee · regen · rauch · feuer
//          sonne · sterne · tanne · birke · isba · kuppel · kirche · kremlturm · zinnenmauer · schiff · fahne
// Menschen: figur(c, x, y, h, {…}) · reiter · pferd · menge – Fußpunkt (x, y), Höhe h in Punkten
// Karte:   karte(c, { w, o, n, s }) Osteuropa mit Meeren und Flüssen → ort(länge, breite) = [x, y]
// Stil:    pergament · vignette · korn · wochenschau (Kratzer, Flackern) · rahmen · schrift

export const B = 1024, H = 576;
const PI2 = Math.PI * 2;

// ---------------- Zeit und Zahl ----------------
export const klemm = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const lerp = (a, b, f) => a + (b - a) * f;
export const rampe = (a, b, t) => klemm((t - a) / (b - a));
export const weich = (a, b, t) => { const f = rampe(a, b, t); return f * f * (3 - 2 * f); };
export function zufall(saat = 1) {
    let s = (Math.abs(Math.floor(saat * 7919)) % 2147483646) + 1;
    return (a = 0, b = 1) => { s = (s * 16807) % 2147483647; return a + (b - a) * (s / 2147483647); };
}

// ---------------- Farbe ----------------
const rgb = (f) => { let h = f.slice(1); if (h.length === 3) h = [...h].map(x => x + x).join(''); return [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)); };
const hex = (a) => '#' + a.map(v => Math.round(klemm(v, 0, 255)).toString(16).padStart(2, '0')).join('');
export const misch = (a, b, f) => { const x = rgb(a), y = rgb(b); return hex(x.map((v, i) => lerp(v, y[i], klemm(f)))); };
export const dunkler = (f, n = 0.25) => misch(f, '#000000', n);
export const heller = (f, n = 0.25) => misch(f, '#ffffff', n);
export const mitAlpha = (f, a) => { const [r, g, b] = rgb(f); return `rgba(${r},${g},${b},${a})`; };
export function verlauf(c, x0, y0, x1, y1, stopps) {
    const g = c.createLinearGradient(x0, y0, x1, y1);
    stopps.forEach(([p, f]) => g.addColorStop(p, f));
    return g;
}
export function schein(c, x, y, r, farbe, staerke = 1) {     // weicher Lichtfleck (addiert)
    const g = c.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, mitAlpha(farbe, staerke)); g.addColorStop(0.35, mitAlpha(farbe, staerke * 0.4)); g.addColorStop(1, mitAlpha(farbe, 0));
    c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); c.restore();
}

// ---------------- Schichten ----------------
let lager = new Map();
export function ebene(name, male, w = B, h = H) {
    let e = lager.get(name);
    if (!e) {
        e = document.createElement('canvas'); e.width = Math.ceil(w); e.height = Math.ceil(h);
        male(e.getContext('2d'), w, h);
        lager.set(name, e);
    }
    return e;
}
export function leeren() { lager.forEach(e => { e.width = e.height = 0; }); lager = new Map(); }

export function kamera(c, { x = B / 2, y = H / 2, zoom = 1, dreh = 0 }, fn) {   // (x, y) kommt in die Bildmitte
    c.save(); c.translate(B / 2, H / 2); if (dreh) c.rotate(dreh); c.scale(zoom, zoom); c.translate(-x, -y); fn(c); c.restore();
}

// ---------------- Grundformen ----------------
export function vieleck(c, punkte, fuellung, strich, breite = 2) {
    c.beginPath(); punkte.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath();
    if (fuellung) { c.fillStyle = fuellung; c.fill(); }
    if (strich) { c.strokeStyle = strich; c.lineWidth = breite; c.stroke(); }
}
export function linie(c, punkte, farbe, breite = 2, rund = true) {
    c.beginPath(); punkte.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y)));
    c.lineCap = rund ? 'round' : 'butt'; c.lineJoin = rund ? 'round' : 'miter'; c.strokeStyle = farbe; c.lineWidth = breite; c.stroke();
}
export function kreis(c, x, y, r, farbe, ry = r) { c.beginPath(); c.ellipse(x, y, r, ry, 0, 0, PI2); c.fillStyle = farbe; c.fill(); }
export function rund(c, x, y, w, h, r, farbe) { c.beginPath(); c.roundRect(x, y, w, h, r); c.fillStyle = farbe; c.fill(); }
export function schrift(c, text, x, y, groesse, farbe = '#fff', { font = '"PT Serif"', dick = 700, aus = 'center', sperr = 0 } = {}) {
    c.font = `${dick} ${groesse}px ${font}`; c.textAlign = aus; c.textBaseline = 'middle'; c.fillStyle = farbe;
    if ('letterSpacing' in c) c.letterSpacing = sperr + 'px';
    c.fillText(text, x, y);
    if ('letterSpacing' in c) c.letterSpacing = '0px';
}
export function rahmen(c, farbe = '#c9a24a', rand = 14, breite = 5) {
    c.strokeStyle = farbe; c.lineWidth = breite; c.strokeRect(rand, rand, B - 2 * rand, H - 2 * rand);
    c.lineWidth = 1.5; c.strokeRect(rand + 9, rand + 9, B - 2 * rand - 18, H - 2 * rand - 18);
}

// ---------------- Landschaft ----------------
export function himmel(c, oben, unten, hoehe = H) { c.fillStyle = verlauf(c, 0, 0, 0, hoehe, [[0, oben], [1, unten]]); c.fillRect(0, 0, B, hoehe); }
// Hügelkette über die ganze Breite; versatz schiebt sie (Parallaxe)
export function huegel(c, y, hub, saat, farbe, versatz = 0, weite = 1) {
    const z = zufall(saat), p1 = z(0, 6), p2 = z(0, 6), p3 = z(0, 6);
    c.beginPath(); c.moveTo(0, H);
    for (let x = 0; x <= B; x += 16) {
        const u = (x + versatz) / (170 * weite);
        c.lineTo(x, y - hub * (0.55 * Math.sin(u + p1) + 0.3 * Math.sin(u * 2.3 + p2) + 0.15 * Math.sin(u * 5.1 + p3)));
    }
    c.lineTo(B, H); c.closePath(); c.fillStyle = farbe; c.fill();
}
export function wasser(c, y, t, { oben = '#3f6f86', unten = '#1d3d50', glanz = '#dbeaf0', hoehe = H - y, n = 46, saat = 3 } = {}) {
    c.fillStyle = verlauf(c, 0, y, 0, y + hoehe, [[0, oben], [1, unten]]); c.fillRect(0, y, B, hoehe);
    const z = zufall(saat);
    for (let i = 0; i < n; i++) {
        const f = z(), yy = y + 4 + f * f * hoehe, w = 14 + f * 90, x = ((z(0, B + 200) + t * (6 + f * 22)) % (B + 200)) - 100;
        c.globalAlpha = (0.12 + 0.3 * f) * (0.6 + 0.4 * Math.sin(t * 1.6 + i));
        c.fillStyle = glanz; c.fillRect(x, yy, w, 1 + f * 2.4);
    }
    c.globalAlpha = 1;
}
export function wolken(c, t, { y = 110, farbe = '#ffffff', alpha = 0.5, n = 5, tempo = 6, saat = 5, gr = 1 } = {}) {
    const z = zufall(saat); c.save(); c.globalAlpha = alpha; c.fillStyle = farbe;
    for (let i = 0; i < n; i++) {
        const g = z(0.6, 1.4) * gr, x = ((z(0, B + 400) + t * tempo * g) % (B + 400)) - 200, yy = y + z(-60, 60);
        c.beginPath();
        for (let j = 0; j < 5; j++) { const cx = x + (j - 2) * 34 * g, cy = yy - Math.sin((j + 0.5) / 5 * Math.PI) * 16 * g; c.moveTo(cx + 38 * g, cy); c.ellipse(cx, cy, 38 * g, 17 * g, 0, 0, PI2); }
        c.fill();
    }
    c.restore();
}
export function sonne(c, x, y, r, farbe = '#ffd27a') { schein(c, x, y, r * 5, farbe, 0.55); kreis(c, x, y, r, heller(farbe, 0.45)); }
export function sterne(c, t, n = 120, saat = 9, hoehe = H) {
    const z = zufall(saat); c.fillStyle = '#fff';
    for (let i = 0; i < n; i++) { const x = z(0, B), y = z(0, hoehe), g = z(0.6, 2); c.globalAlpha = 0.35 + 0.5 * Math.abs(Math.sin(t * z(0.4, 1.4) + i)); c.fillRect(x, y, g, g); }
    c.globalAlpha = 1;
}
export function schnee(c, t, { n = 130, saat = 4, wind = 18, farbe = '#ffffff', gr = 1 } = {}) {
    const z = zufall(saat); c.fillStyle = farbe; c.beginPath();
    for (let i = 0; i < n; i++) {
        const g = z(1, 3.2) * gr, x = (((z(0, B) + t * wind * g + Math.sin(t * 0.9 + i) * 12) % B) + B) % B, y = (z(0, H) + t * 32 * g) % H;
        c.moveTo(x + g, y); c.arc(x, y, g, 0, PI2);
    }
    c.globalAlpha = 0.85; c.fill(); c.globalAlpha = 1;
}
export function regen(c, t, { n = 110, saat = 6, farbe = 'rgba(210,225,235,.45)' } = {}) {
    const z = zufall(saat); c.strokeStyle = farbe; c.lineWidth = 1.3; c.beginPath();
    for (let i = 0; i < n; i++) { const x = z(0, B + 60), y = (z(0, H) + t * z(520, 760)) % (H + 40) - 20; c.moveTo(x, y); c.lineTo(x - 5, y + 22); }
    c.stroke();
}
export function rauch(c, x, y, t, { farbe = '#3a3634', n = 12, hoehe = 220, breite = 26, wind = 40, alpha = 0.4, tempo = 0.16, saat = 2 } = {}) {
    const z = zufall(saat); c.save(); c.fillStyle = farbe;
    for (let i = 0; i < n; i++) {
        const f = (i / n + t * tempo) % 1, w = z(-1, 1);
        c.globalAlpha = alpha * Math.sin(Math.PI * f); c.beginPath();
        c.arc(x + w * breite * 0.5 + f * wind + Math.sin(f * 5 + i) * 8, y - f * hoehe, breite * (0.35 + f * 1.25), 0, PI2); c.fill();
    }
    c.restore();
}
export function feuer(c, x, y, g, t, saat = 1) {      // (x, y) Fuß der Flamme, g Höhe
    schein(c, x, y - g * 0.4, g * 1.6, '#ff8a2a', 0.35 + 0.08 * Math.sin(t * 13 + saat));
    [['#d8421a', 1, 0.5], ['#f58a1f', 0.72, 0.36], ['#ffd65a', 0.42, 0.2]].forEach(([f, hh, b], k) => {
        const h1 = g * hh * (0.9 + 0.12 * Math.sin(t * 9 + saat * 3 + k * 2)), s = Math.sin(t * 7 + saat + k) * g * 0.08;
        c.beginPath(); c.moveTo(x - g * b / 2, y);
        c.bezierCurveTo(x - g * b * 0.9, y - h1 * 0.45, x - g * b * 0.1 + s, y - h1 * 0.5, x + s * 1.6, y - h1);
        c.bezierCurveTo(x + g * b * 0.3 + s, y - h1 * 0.55, x + g * b * 0.95, y - h1 * 0.4, x + g * b / 2, y);
        c.closePath(); c.fillStyle = f; c.fill();
    });
}
export function tanne(c, x, y, h, farbe = '#2c4a3c', schneeAuf = false) {
    c.fillStyle = dunkler(farbe, 0.5); c.fillRect(x - h * 0.025, y - h * 0.12, h * 0.05, h * 0.12);
    for (let i = 0; i < 4; i++) {
        const b = h * (0.26 - i * 0.052), u = y - h * (0.08 + i * 0.2), o = u - h * 0.34;
        vieleck(c, [[x - b, u], [x, o], [x + b, u], [x + b * 0.3, u - h * 0.02], [x - b * 0.3, u - h * 0.02]], farbe);
        vieleck(c, [[x, o], [x + b, u], [x + b * 0.2, u - h * 0.02]], dunkler(farbe, 0.2));
        if (schneeAuf) vieleck(c, [[x - b * 0.62, u - h * 0.13], [x, o], [x + b * 0.5, u - h * 0.16], [x, u - h * 0.19]], '#eef4f7');
    }
}
export function birke(c, x, y, h, laub = '#8fae4a', t = 0, saat = 1) {
    const z = zufall(saat), w = Math.sin(t * 0.8 + saat) * h * 0.012;
    linie(c, [[x, y], [x + w * 0.5, y - h * 0.5], [x + w, y - h * 0.9]], '#f0ece2', h * 0.035);
    for (let i = 0; i < 7; i++) { c.fillStyle = '#2b2724'; c.fillRect(x - h * 0.015 + w * i / 9, y - h * (0.1 + i * 0.11), h * z(0.012, 0.026), h * 0.008); }
    if (laub) for (let i = 0; i < 16; i++) { c.globalAlpha = 0.75; kreis(c, x + w + z(-0.2, 0.2) * h, y - h * z(0.55, 1.02), h * z(0.04, 0.09), misch(laub, dunkler(laub, 0.4), z())); }
    c.globalAlpha = 1;
}

// ---------------- Bauten ----------------
export function isba(c, x, y, b, { farbe = '#7a5233', dach = '#4d3a2c', schneeAuf = false, licht = '#ffcf6b' } = {}) {    // Blockhaus, Fußmitte (x, y)
    const h = b * 0.5; c.fillStyle = farbe; c.fillRect(x - b / 2, y - h, b, h);
    c.strokeStyle = dunkler(farbe, 0.35); c.lineWidth = Math.max(1, b * 0.012); c.beginPath();
    for (let i = 1; i < 6; i++) { c.moveTo(x - b / 2, y - h * i / 6); c.lineTo(x + b / 2, y - h * i / 6); } c.stroke();
    vieleck(c, [[x - b * 0.6, y - h * 0.96], [x, y - h - b * 0.42], [x + b * 0.6, y - h * 0.96]], schneeAuf ? '#eef3f6' : dach);
    vieleck(c, [[x - b * 0.44, y - h], [x, y - h - b * 0.31], [x + b * 0.44, y - h]], dunkler(farbe, 0.12));
    [-0.24, 0.24].forEach(d => {
        c.fillStyle = '#e9dcc0'; c.fillRect(x + d * b - b * 0.1, y - h * 0.72, b * 0.2, b * 0.2);
        c.fillStyle = licht || '#2a3a44'; c.fillRect(x + d * b - b * 0.07, y - h * 0.67, b * 0.14, b * 0.15);
        c.fillStyle = '#e9dcc0'; c.fillRect(x + d * b - b * 0.008, y - h * 0.67, b * 0.016, b * 0.15);
    });
}
export function kreuz(c, x, y, h, farbe = '#e0b64c') {      // russisches Kreuz, Fuß (x, y)
    c.fillStyle = farbe; const d = h * 0.09;
    c.fillRect(x - d / 2, y - h, d, h); c.fillRect(x - h * 0.28, y - h * 0.72, h * 0.56, d); c.fillRect(x - h * 0.14, y - h * 0.9, h * 0.28, d * 0.8);
    c.save(); c.translate(x, y - h * 0.34); c.rotate(0.35); c.fillRect(-h * 0.17, -d / 2, h * 0.34, d); c.restore();
}
// art: 'zwiebel' | 'helm' (frühe Kirchen der Rus)
export function kuppel(c, x, y, r, farbe = '#d9a93c', { art = 'zwiebel', kreuzFarbe = '#e8c460', mitKreuz = true } = {}) {
    const hh = art === 'helm' ? r * 1.35 : r * 1.9, bb = art === 'helm' ? 1 : 1.18;
    c.beginPath(); c.moveTo(x - r * 0.86, y);
    c.bezierCurveTo(x - r * 1.35 * bb, y - hh * 0.42, x - r * 0.55, y - hh * 0.66, x, y - hh);
    c.bezierCurveTo(x + r * 0.55, y - hh * 0.66, x + r * 1.35 * bb, y - hh * 0.42, x + r * 0.86, y); c.closePath();
    c.fillStyle = verlauf(c, x - r, 0, x + r, 0, [[0, dunkler(farbe, 0.3)], [0.32, heller(farbe, 0.45)], [0.6, farbe], [1, dunkler(farbe, 0.45)]]); c.fill();
    if (mitKreuz) kreuz(c, x, y - hh + 1, r * 1.15, kreuzFarbe);
}
export function kirche(c, x, y, b, { wand = '#f2ece0', dom = '#d9a93c', kuppeln = 3, art = 'zwiebel', tor = '#4a3426' } = {}) {   // Fußmitte (x, y), Breite b
    const h = b * 0.62, n = 3;
    c.fillStyle = verlauf(c, x - b / 2, 0, x + b / 2, 0, [[0, heller(wand, 0.15)], [0.65, wand], [1, dunkler(wand, 0.22)]]); c.fillRect(x - b / 2, y - h, b, h);
    for (let i = 0; i < n; i++) {                          // Rundgiebel und Lisenen
        const bx = x - b / 2 + b * (i + 0.5) / n;
        c.beginPath(); c.arc(bx, y - h, b / n / 2, Math.PI, 0); c.fillStyle = i === n - 1 ? dunkler(wand, 0.16) : wand; c.fill();
        c.fillStyle = dunkler(wand, 0.18); c.fillRect(x - b / 2 + b * i / n - b * 0.008, y - h, b * 0.016, h);
        c.fillStyle = '#39424a'; c.beginPath(); c.roundRect(bx - b * 0.022, y - h * 0.82, b * 0.044, h * 0.3, b * 0.022); c.fill();
    }
    c.fillStyle = tor; c.beginPath(); c.roundRect(x - b * 0.07, y - h * 0.4, b * 0.14, h * 0.4, [b * 0.07, b * 0.07, 0, 0]); c.fill();
    const trommel = (tx, r, hh) => {
        c.fillStyle = verlauf(c, tx - r, 0, tx + r, 0, [[0, heller(wand, 0.1)], [1, dunkler(wand, 0.25)]]); c.fillRect(tx - r * 0.84, y - h - hh, r * 1.68, hh);
        c.fillStyle = '#39424a'; [-0.4, 0.15].forEach(d => c.fillRect(tx + d * r, y - h - hh * 0.8, r * 0.2, hh * 0.5));
        kuppel(c, tx, y - h - hh, r, dom, { art });
    };
    if (kuppeln >= 5) [-0.4, 0.4].forEach(d => trommel(x + d * b * 0.95, b * 0.07, b * 0.2));
    if (kuppeln >= 3) [-0.27, 0.27].forEach(d => trommel(x + d * b, b * 0.085, b * 0.24));
    trommel(x, b * 0.125, b * 0.34);
}
export function zinnenmauer(c, x1, x2, y, h, farbe = '#a5412f') {
    c.fillStyle = farbe; c.fillRect(x1, y - h, x2 - x1, h);
    const b = h * 0.2;
    for (let x = x1; x < x2 - b * 0.6; x += b * 1.7) vieleck(c, [[x, y - h + 1], [x, y - h * 1.32], [x + b * 0.5, y - h * 1.2], [x + b, y - h * 1.32], [x + b, y - h + 1]], farbe);
    c.fillStyle = 'rgba(0,0,0,.14)'; c.fillRect(x1, y - h * 0.2, x2 - x1, h * 0.2); c.fillStyle = 'rgba(255,255,255,.16)'; c.fillRect(x1, y - h * 0.94, x2 - x1, h * 0.03);
}
// stern: roter Stern (erst ab 1935/37!), sonst goldene Spitze; uhr: Erlöserturm (Spasskaja)
export function kremlturm(c, x, y, h, { farbe = '#a5412f', dach = '#2f6b50', stern = true, uhr = false, nacht = false } = {}) {
    const b = h * 0.22;
    const q = (bb, u, o, f = farbe) => { c.fillStyle = verlauf(c, x - bb / 2, 0, x + bb / 2, 0, [[0, heller(f, 0.12)], [0.6, f], [1, dunkler(f, 0.3)]]); c.fillRect(x - bb / 2, y - h * o, bb, h * (o - u)); };
    q(b, 0, 0.42); q(b * 1.1, 0.42, 0.45, '#e6dccb'); q(b * 0.74, 0.45, 0.62); q(b * 0.8, 0.62, 0.64, '#e6dccb'); q(b * 0.5, 0.64, 0.72);
    vieleck(c, [[x - b * 0.3, y - h * 0.72], [x, y - h * 0.94], [x + b * 0.3, y - h * 0.72]], dach);
    vieleck(c, [[x, y - h * 0.94], [x + b * 0.3, y - h * 0.72], [x + b * 0.06, y - h * 0.72]], dunkler(dach, 0.25));
    c.fillStyle = '#2b211c'; c.beginPath(); c.roundRect(x - b * 0.2, y - h * 0.16, b * 0.4, h * 0.16, [b * 0.2, b * 0.2, 0, 0]); c.fill();
    if (uhr) {
        const uy = y - h * 0.535; kreis(c, x, uy, b * 0.27, '#d9b44a'); kreis(c, x, uy, b * 0.23, '#1c1b1d');
        linie(c, [[x, uy], [x, uy - b * 0.17]], '#e8c85e', b * 0.03); linie(c, [[x, uy], [x + b * 0.11, uy + h * 0.015]], '#e8c85e', b * 0.035);
    }
    if (stern) { if (nacht) schein(c, x, y - h * 0.97, h * 0.13, '#ff3b2a', 0.7); fuenfstern(c, x, y - h * 0.97, h * 0.035, '#d3281c'); } else kreis(c, x, y - h * 0.955, h * 0.014, '#e0b64c');
}
export function fuenfstern(c, x, y, r, farbe, innen = 0.4) {
    c.beginPath();
    for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * innen : r; c.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); }
    c.closePath(); c.fillStyle = farbe; c.fill();
}
// Wehende Fahne: (x, y) oben am Mast; streifen = Farben von oben nach unten; zeichen(c, w, h) malt darauf
export function fahne(c, x, y, w, h, t, streifen = ['#b8281f'], { mast = h * 2, mastFarbe = '#5a4632', wind = 1, zeichen } = {}) {
    if (mast) { c.fillStyle = mastFarbe; c.fillRect(x - w * 0.018, y - h * 0.08, w * 0.03, mast + h * 0.08); }
    const n = 14, hub = (i) => Math.sin(i * 0.62 - t * 5 * wind) * h * 0.07 * (i / n);
    streifen.forEach((f, s) => {
        c.beginPath(); const o = h * s / streifen.length, u = h * (s + 1) / streifen.length;
        for (let i = 0; i <= n; i++) c.lineTo(x + w * i / n, y + o + hub(i));
        for (let i = n; i >= 0; i--) c.lineTo(x + w * i / n, y + u + hub(i) + 0.6);
        c.closePath(); c.fillStyle = f; c.fill();
    });
    for (let i = 0; i < n; i++) { const s = Math.cos(i * 0.62 - t * 5 * wind) * (i / n); c.fillStyle = s > 0 ? `rgba(0,0,0,${0.18 * s})` : `rgba(255,255,255,${-0.16 * s})`; c.fillRect(x + w * i / n, y + hub(i), w / n, h); }
    if (zeichen) { c.save(); c.translate(x, y + hub(n * 0.35)); zeichen(c, w, h); c.restore(); }
}
// Schiff: (x, y) Wasserlinie Mitte, l Länge; art 'ladya' (Boot der Rus mit Rudern), 'fregatte' (Segelkriegsschiff, 18. Jh.), 'kreuzer' (um 1900)
export function schiff(c, x, y, l, t, { art = 'ladya', segel = '#e9dcc0', streif = '#b5392a', rumpf = '#6a4327', blick = 1 } = {}) {
    c.save(); c.translate(x, y + Math.sin(t * 1.3 + l) * l * 0.008); c.rotate(Math.sin(t * 0.9 + l) * 0.015); if (blick < 0) c.scale(-1, 1);
    if (art === 'kreuzer') {
        vieleck(c, [[-l / 2, -l * 0.09], [l * 0.52, -l * 0.11], [l * 0.47, l * 0.02], [-l * 0.46, l * 0.02]], rumpf);
        c.fillStyle = heller(rumpf, 0.2); c.fillRect(-l * 0.28, -l * 0.14, l * 0.56, l * 0.05);
        [-0.14, 0, 0.14].forEach((d, i) => {
            c.fillStyle = heller(rumpf, 0.3); c.fillRect(l * d - l * 0.02, -l * 0.27, l * 0.04, l * 0.14); c.fillStyle = '#17181a'; c.fillRect(l * d - l * 0.02, -l * 0.28, l * 0.04, l * 0.02);
            rauch(c, l * d, -l * 0.28, t + i, { hoehe: l * 0.2, breite: l * 0.03, wind: -l * 0.18, n: 8, alpha: 0.3 });
        });
        [-0.25, 0.27].forEach(d => linie(c, [[l * d, -l * 0.14], [l * d, -l * 0.38]], dunkler(rumpf, 0.3), l * 0.007));
        linie(c, [[l * 0.36, -l * 0.135], [l * 0.47, -l * 0.155]], dunkler(rumpf, 0.2), l * 0.014);
        c.restore(); return;
    }
    const gr = art === 'fregatte';
    c.beginPath(); c.moveTo(-l * 0.5, -l * (gr ? 0.2 : 0.17)); c.quadraticCurveTo(-l * 0.42, l * 0.04, 0, l * 0.045); c.quadraticCurveTo(l * 0.42, l * 0.04, l * 0.54, -l * (gr ? 0.15 : 0.22));
    c.quadraticCurveTo(l * 0.3, -l * 0.06, 0, -l * 0.065); c.quadraticCurveTo(-l * 0.3, -l * 0.06, -l * 0.5, -l * (gr ? 0.2 : 0.17)); c.closePath(); c.fillStyle = rumpf; c.fill();
    const tuch = (mx, my, w, h) => {
        c.beginPath(); c.moveTo(mx - w / 2, my); c.lineTo(mx + w / 2, my); c.quadraticCurveTo(mx + w * 0.72, my + h * 0.5, mx + w / 2, my + h); c.quadraticCurveTo(mx, my + h * 0.86, mx - w / 2, my + h); c.quadraticCurveTo(mx - w * 0.3, my + h * 0.5, mx - w / 2, my); c.closePath();
        c.fillStyle = verlauf(c, mx - w / 2, 0, mx + w * 0.6, 0, [[0, dunkler(segel, 0.14)], [0.6, segel], [1, heller(segel, 0.25)]]); c.fill();
    };
    if (gr) {
        c.strokeStyle = heller(rumpf, 0.35); c.lineWidth = l * 0.012; c.beginPath(); c.moveTo(-l * 0.43, -l * 0.07); c.quadraticCurveTo(0, -l * 0.01, l * 0.45, -l * 0.07); c.stroke();
        for (let i = 0; i < 9; i++) { c.fillStyle = '#1b1512'; c.fillRect(-l * 0.34 + i * l * 0.08, -l * 0.045 + Math.sin(i / 8 * Math.PI) * l * 0.02, l * 0.022, l * 0.018); }
        [[-0.26, 0.5], [0.02, 0.6], [0.28, 0.5]].forEach(([mx, mh]) => {
            linie(c, [[l * mx, -l * 0.05], [l * mx, -l * mh]], dunkler(rumpf, 0.2), l * 0.012);
            [0, 1, 2].forEach(i => tuch(l * mx, -l * mh + l * (0.03 + i * 0.135), l * (0.13 + i * 0.045), l * 0.12));
        });
        linie(c, [[l * 0.5, -l * 0.15], [l * 0.68, -l * 0.26]], dunkler(rumpf, 0.2), l * 0.012); vieleck(c, [[l * 0.3, -l * 0.42], [l * 0.65, -l * 0.25], [l * 0.36, -l * 0.17]], heller(segel, 0.1));
    } else {
        linie(c, [[0, -l * 0.05], [0, -l * 0.5]], dunkler(rumpf, 0.2), l * 0.014); tuch(0, -l * 0.47, l * 0.34, l * 0.32);
        if (streif) { c.save(); c.globalAlpha = 0.85; for (let i = 0; i < 3; i++) { c.fillStyle = streif; c.fillRect(-l * 0.13 + i * l * 0.11, -l * 0.455, l * 0.045, l * 0.27); } c.restore(); }
        for (let i = 0; i < 8; i++) {
            const a = Math.sin(t * 2.4) * 0.35, sx = -l * 0.3 + i * l * 0.085;
            kreis(c, sx, -l * 0.075 + Math.sin(i / 7 * Math.PI) * l * 0.018, l * 0.028, i % 2 ? '#b5392a' : '#d7a94a');
            linie(c, [[sx + l * 0.02, -l * 0.03], [sx + l * 0.02 - l * (0.08 + a * 0.12), l * 0.09]], '#b98d5c', l * 0.007);
        }
        linie(c, [[l * 0.52, -l * 0.21], [l * 0.56, -l * 0.29], [l * 0.6, -l * 0.27]], rumpf, l * 0.02);
    }
    c.restore();
}

// ---------------- Menschen ----------------
// Maße in Körperhöhen: Füße (0, 0), Schultern −0,8, Scheitel −1. o:
//   blick 1 | −1 · gewand 'hemd' | 'kaftan' | 'mantel' | 'robe' | 'uniform' | 'ruestung' | 'kleid' | 'anzug' | 'raumanzug'
//   farbe, farbe2 (Besatz, Gürtel), hose, schuh, haut, haar, frau, bart (Farbe), bartKurz, schnurr (Farbe), glatze, umhang (Farbe)
//   kopf 'helm' | 'krone' | 'zarenmuetze' | 'pelz' | 'dreispitz' | 'zylinder' | 'tschako' | 'budjonowka' | 'schirmmuetze' | 'stahlhelm' |
//        'schiebermuetze' | 'tuch' | 'raumhelm' | 'mongole' | 'barett' | 'mitra' | null, kopfFarbe
//   arme 'unten' | 'vor' | 'hoch' | 'zeigt' | 'gefaltet' | 'hueften' | 'salut' | 'kopf', oder armV / armH = [x, y] Handpunkt vorn / hinten
//   gang: Zahl (Schrittphase, z. B. t * 6) · hand(c): malt am vorderen Handpunkt (Einheit = Körperhöhe) · silhouette: Farbe → alles einfarbig
const ARME = {
    unten: [[0.12, -0.44], [-0.12, -0.44]], vor: [[0.28, -0.62], [0.24, -0.58]], hoch: [[0.17, -1.1], [-0.16, -1.1]], zeigt: [[0.37, -0.82], [-0.12, -0.44]],
    gefaltet: [[0.05, -0.6], [0.03, -0.58]], hueften: [[0.12, -0.53], [-0.12, -0.53]], salut: [[0.07, -0.93], [-0.12, -0.44]], kopf: [[0.09, -0.97], [-0.09, -0.97]],
};
const SAUM = { robe: 0.03, kleid: 0.03, mantel: 0.2, kaftan: 0.28, ruestung: 0.36, uniform: 0.4, hemd: 0.4, anzug: 0.42, raumanzug: 0.44 };
const WEITE = { robe: 0.17, kleid: 0.25, mantel: 0.155, kaftan: 0.17, ruestung: 0.14, hemd: 0.13, raumanzug: 0.14 };
export function figur(c, x, y, h, o = {}) {
    const S = o.silhouette, f = (v) => S || v, b = o.blick || 1;
    const farbe = f(o.farbe || '#8a3a2c'), f2 = f(o.farbe2 || '#d8b25a'), haut = f(o.haut || '#e9bd98'), haar = f(o.haar || '#4a3323'), hose = f(o.hose || '#3a3836'), schuh = f(o.schuh || '#2a211b');
    const g = o.gewand || 'hemd', lang = SAUM[g] ?? 0.4, weit = WEITE[g] || 0.12;
    const [pv, ph] = ARME[o.arme || 'unten'], hv = o.armV || pv, hh = o.armH || ph;
    const gang = o.gang === undefined ? null : Math.sin(o.gang) * 0.13, dick = g === 'raumanzug' ? 0.1 : 0.062;
    const arm = (sx, [hx, hy], fa) => {      // Ellbogen aus der Mitte nach außen geknickt
        const sy = -0.775, l = Math.hypot(hx - sx, hy - sy), k = Math.sqrt(Math.max(0, 0.19 * 0.19 - l * l / 4)), n = sx >= 0 ? 1 : -1;
        const ex = (sx + hx) / 2 + n * k * Math.abs(hy - sy) / (l || 1), ey = (sy + hy) / 2 + k * Math.abs(hx - sx) / (l || 1);
        linie(c, [[sx, sy], [ex, ey], [hx, hy]], fa, dick); kreis(c, hx, hy, 0.027, g === 'raumanzug' ? f('#e8e8e8') : haut);
    };
    c.save(); c.translate(x, y - (gang !== null ? Math.abs(gang) * 0.06 * h : 0)); c.scale(b * h, h);
    if (o.umhang) vieleck(c, [[-0.1, -0.82], [0.06, -0.82], [0.02, -0.1], [-0.26 - (gang || 0) * 0.4, -0.07]], f(o.umhang));
    arm(-0.09, hh, S || dunkler(farbe, 0.22));
    if (lang > 0.1) [[-0.045, gang === null ? -0.05 : -gang], [0.045, gang === null ? 0.05 : gang]].forEach(([a, e], i) => {
        linie(c, [[a, -0.48], [(a + e) / 2 + 0.02, -0.25], [e, -0.06]], S || (i ? hose : dunkler(hose, 0.2)), g === 'raumanzug' ? 0.11 : 0.075);
        linie(c, [[e, o.stiefel === false ? -0.03 : -0.17], [e, -0.03], [e + 0.055, -0.022]], schuh, o.stiefel === false ? 0.045 : 0.07);
    });
    // Rumpf
    c.beginPath(); c.moveTo(-0.1, -0.79); c.quadraticCurveTo(0, -0.85, 0.1, -0.79);
    if (g === 'kleid') { c.lineTo(0.065, -0.56); c.quadraticCurveTo(weit * 0.9, -0.42, weit, -lang); c.lineTo(-weit, -lang); c.quadraticCurveTo(-weit * 0.9, -0.42, -0.065, -0.56); }
    else { c.lineTo(0.095, -0.56); c.lineTo(weit - 0.02, -lang); c.lineTo(-weit + 0.02, -lang); c.lineTo(-0.095, -0.56); }
    c.closePath(); c.fillStyle = S || verlauf(c, -0.14, 0, 0.14, 0, [[0, dunkler(farbe, 0.28)], [0.55, farbe], [1, heller(farbe, 0.1)]]); c.fill();
    if (!S) {
        if (g === 'robe' || g === 'kaftan' || g === 'mantel') { c.fillStyle = f2; c.fillRect(0.01, -0.8, 0.022, 0.8 - lang); if (g !== 'mantel') c.fillRect(-weit + 0.025, -lang - 0.03, 2 * weit - 0.05, 0.028); }
        if (g === 'hemd' || g === 'kaftan') { c.fillStyle = f2; c.fillRect(-0.097, -0.57, 0.194, 0.026); }
        if (g === 'uniform') {
            c.fillStyle = f2; c.fillRect(-0.097, -0.56, 0.194, 0.028);
            if (o.riemen !== false) linie(c, [[-0.085, -0.77], [0.085, -0.56]], f2, 0.02, false);
            for (let i = 0; i < 4; i++) kreis(c, 0.03, -0.76 + i * 0.055, 0.008, f2);
        }
        if (g === 'ruestung') { c.fillStyle = 'rgba(255,255,255,.2)'; for (let j = 0; j < 9; j++) for (let i = 0; i < 6; i++) c.fillRect(-0.09 + i * 0.031 + (j % 2) * 0.015, -0.78 + j * 0.042, 0.017, 0.012); c.fillStyle = f2; c.fillRect(-0.1, -0.57, 0.2, 0.03); }
        if (g === 'anzug') { vieleck(c, [[-0.005, -0.81], [0.06, -0.81], [0.035, -0.62]], '#f2efe8'); vieleck(c, [[0.02, -0.8], [0.037, -0.8], [0.034, -0.66]], f2); }
        if (g === 'raumanzug') { c.fillStyle = f2; c.fillRect(-0.1, -0.83, 0.2, 0.035); c.fillRect(-0.03, -0.72, 0.09, 0.07); }
    }
    // Kopf
    c.fillStyle = haut; c.fillRect(-0.026, -0.86, 0.052, 0.07);
    if (o.frau && o.kopf !== 'raumhelm') { c.beginPath(); c.ellipse(-0.03, -0.885, 0.06, 0.095, 0.1, 0, PI2); c.fillStyle = haar; c.fill(); }
    kreis(c, 0, -0.915, 0.062, haut, 0.073); if (!S) vieleck(c, [[0.054, -0.925], [0.076, -0.902], [0.055, -0.895]], haut);
    c.beginPath(); c.ellipse(-0.008, -0.928, 0.066, 0.07, 0, Math.PI * 0.82, Math.PI * 1.86); c.quadraticCurveTo(0.01, -0.955, -0.02, -0.94); c.quadraticCurveTo(-0.04, -0.92, -0.05, -0.885); c.closePath(); c.fillStyle = o.glatze ? haut : haar; c.fill();
    if (o.bart) { c.beginPath(); c.moveTo(-0.045, -0.9); c.quadraticCurveTo(-0.03, o.bartKurz ? -0.81 : -0.785, 0.03, o.bartKurz ? -0.83 : -0.775); c.quadraticCurveTo(0.066, -0.84, 0.057, -0.885); c.quadraticCurveTo(0.02, -0.872, -0.045, -0.9); c.fillStyle = f(o.bart); c.fill(); }
    if (o.schnurr) linie(c, [[0.015, -0.876], [0.045, -0.885], [0.068, -0.874]], f(o.schnurr), 0.014);
    if (!S) { kreis(c, 0.032, -0.922, 0.0075, '#221a16'); linie(c, [[0.018, -0.94], [0.046, -0.942]], haar, 0.007); }
    kopfputz(c, o.kopf, S || o.kopfFarbe, S);
    arm(0.085, hv, S || heller(farbe, 0.04));
    if (o.hand) { c.save(); c.translate(hv[0], hv[1]); o.hand(c); c.restore(); }
    c.restore();
}
function kopfputz(c, art, farbe, S) {
    if (!art) return;
    const F = (v) => farbe || v, gold = S || '#d9ae45';
    const kappe = (pts, f) => { c.beginPath(); c.moveTo(pts[0], pts[1]); for (let i = 2; i < pts.length; i += 4) c.quadraticCurveTo(pts[i], pts[i + 1], pts[i + 2], pts[i + 3]); c.closePath(); c.fillStyle = f; c.fill(); };
    if (art === 'helm') {
        kappe([-0.07, -0.93, -0.06, -1.0, 0, -1.07, 0.06, -1.0, 0.072, -0.93], F('#8d979d')); c.fillStyle = gold; c.fillRect(-0.07, -0.942, 0.142, 0.016);
        if (!S) vieleck(c, [[-0.066, -0.93], [-0.03, -0.93], [-0.04, -0.83], [-0.1, -0.82]], dunkler(F('#8d979d'), 0.2));
    }
    if (art === 'mongole') { kappe([-0.07, -0.94, 0, -1.06, 0.07, -0.94], F('#6d4a2c')); linie(c, [[-0.07, -0.945], [0.07, -0.945]], S || '#3a2718', 0.035); linie(c, [[0, -1.0], [0, -1.07]], S || '#b5392a', 0.014); }
    if (art === 'krone') vieleck(c, [[-0.065, -0.95], [-0.075, -1.03], [-0.035, -0.99], [0, -1.045], [0.035, -0.99], [0.075, -1.03], [0.065, -0.95]], F('#e0b64c'));
    if (art === 'zarenmuetze') {
        kappe([-0.06, -0.96, -0.05, -1.04, 0, -1.06, 0.05, -1.04, 0.06, -0.96], F('#d9ae45')); linie(c, [[-0.062, -0.965], [0.062, -0.965]], S || '#4a3020', 0.042);
        linie(c, [[0, -1.06], [0, -1.1]], gold, 0.01); linie(c, [[-0.015, -1.085], [0.015, -1.085]], gold, 0.008); if (!S) kreis(c, 0, -1.02, 0.012, '#b5281e');
    }
    if (art === 'pelz') { c.beginPath(); c.roundRect(-0.08, -1.03, 0.16, 0.095, 0.04); c.fillStyle = F('#4b3426'); c.fill(); }
    if (art === 'mitra') { vieleck(c, [[-0.062, -0.95], [-0.075, -1.04], [0, -1.1], [0.075, -1.04], [0.062, -0.95]], F('#e6c66a')); kreis(c, 0, -1.02, 0.014, S || '#a8281e'); }
    if (art === 'dreispitz') { kappe([-0.115, -0.95, -0.03, -1.07, 0.02, -1.03, 0.07, -1.0, 0.13, -0.955, 0, -0.985, -0.115, -0.95], F('#1f1d20')); linie(c, [[-0.11, -0.955], [0.02, -0.98], [0.125, -0.958]], gold, 0.009); }
    if (art === 'zylinder') { c.fillStyle = F('#1f1d20'); c.fillRect(-0.055, -1.1, 0.11, 0.15); c.fillRect(-0.095, -0.965, 0.19, 0.02); }
    if (art === 'tschako') { vieleck(c, [[-0.06, -0.95], [-0.068, -1.08], [0.068, -1.08], [0.06, -0.95]], F('#1f1d20')); linie(c, [[0.02, -0.945], [0.095, -0.94]], S || '#111111', 0.014); linie(c, [[0, -1.08], [0, -1.17]], S || '#e8e4da', 0.024); kreis(c, 0.01, -1.01, 0.018, gold); }
    if (art === 'budjonowka') { kappe([-0.07, -0.93, -0.055, -1.0, 0, -1.075, 0.055, -1.0, 0.075, -0.94], F('#7d7a5c')); linie(c, [[0.04, -0.938], [0.095, -0.93]], F('#7d7a5c'), 0.014); fuenfstern(c, 0.03, -0.985, 0.028, S || '#c0281d'); }
    if (art === 'schirmmuetze') {
        kreis(c, 0, -1.0, 0.088, F('#5c6242'), 0.036); c.fillRect(-0.066, -0.99, 0.132, 0.035); c.fillStyle = S || '#b5281e'; c.fillRect(-0.066, -0.974, 0.132, 0.018);
        linie(c, [[0.035, -0.95], [0.1, -0.938]], S || '#16161a', 0.014);
    }
    if (art === 'stahlhelm') { c.beginPath(); c.ellipse(0, -0.94, 0.083, 0.085, 0, Math.PI, 0); c.lineTo(0.095, -0.925); c.lineTo(-0.095, -0.915); c.closePath(); c.fillStyle = F('#59613f'); c.fill(); }
    if (art === 'schiebermuetze') { c.beginPath(); c.ellipse(-0.005, -0.972, 0.082, 0.036, -0.08, 0, PI2); c.fillStyle = F('#4a4642'); c.fill(); linie(c, [[0.03, -0.955], [0.1, -0.944]], S || dunkler(F('#4a4642'), 0.25), 0.016); }
    if (art === 'barett') { c.beginPath(); c.ellipse(-0.015, -0.98, 0.085, 0.032, -0.15, 0, PI2); c.fillStyle = F('#7a2a2a'); c.fill(); }
    if (art === 'tuch') { c.beginPath(); c.moveTo(0.045, -0.975); c.quadraticCurveTo(-0.02, -1.03, -0.07, -0.95); c.quadraticCurveTo(-0.095, -0.85, -0.07, -0.79); c.lineTo(0.035, -0.8); c.quadraticCurveTo(0, -0.85, 0.012, -0.9); c.quadraticCurveTo(0.015, -0.95, 0.045, -0.975); c.fillStyle = F('#b5392a'); c.fill(); }
    if (art === 'raumhelm') {
        c.beginPath(); c.arc(0, -0.92, 0.115, 0, PI2); c.fillStyle = S || 'rgba(190,225,240,.28)'; c.fill(); linie(c, [[-0.1, -0.86], [-0.115, -0.93], [-0.07, -1.01], [0, -1.035], [0.07, -1.01]], S || '#f2f2f0', 0.026);
        if (!S) { c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 0.01; c.beginPath(); c.arc(0, -0.92, 0.095, -0.9, -0.1); c.stroke(); }
    }
}
// Pferd: Fußmitte (x, y), h = Widerristhöhe; o: farbe, blick, lauf (Phase, z. B. t * 9; ohne = steht), silhouette
export function pferd(c, x, y, h, o = {}) {
    const S = o.silhouette, fa = S || o.farbe || '#6b4329', dk = S || dunkler(fa, 0.28), l = o.lauf;
    c.save(); c.translate(x, y + (l !== undefined ? Math.sin(l) * h * 0.04 : 0)); c.scale((o.blick || 1) * h, h); if (l !== undefined) c.rotate(Math.sin(l + 0.6) * 0.04);
    const bein = (bx, ph, f, vorn) => {      // Oberschenkel schwingt, Unterschenkel knickt beim Vorholen ein (vorn nach hinten, hinten nach hinten)
        const a = l === undefined ? 0 : Math.sin(l + ph) * 0.62, kx = bx + Math.sin(a) * 0.27, ky = -0.5 + Math.cos(a) * 0.26;
        const knick = l === undefined ? 0 : Math.max(0, Math.cos(l + ph)) * (vorn ? 1.3 : 0.9), bb = a - knick, ex = kx + Math.sin(bb) * 0.22, ey = ky + Math.cos(bb) * 0.22;
        linie(c, [[bx, -0.54], [kx, ky]], f, 0.1); linie(c, [[kx, ky], [ex, Math.min(-0.015, ey)]], f, 0.056);
    };
    bein(0.3, 1.1, dk, true); bein(-0.34, 3.6, dk, false);
    const wild = l !== undefined ? 0.16 : 0;
    c.beginPath(); c.moveTo(-0.44, -0.83); c.quadraticCurveTo(-0.62 - wild, -0.84, -0.62 - wild * 1.6, -0.36 - wild * 1.7); c.quadraticCurveTo(-0.55 - wild * 0.4, -0.5, -0.45, -0.7); c.closePath(); c.fillStyle = S || dunkler(fa, 0.5); c.fill();
    c.beginPath(); c.moveTo(-0.47, -0.78); c.bezierCurveTo(-0.4, -0.98, -0.1, -0.9, 0.12, -0.94); c.bezierCurveTo(0.28, -1.0, 0.36, -1.18, 0.46, -1.36); c.lineTo(0.49, -1.45); c.lineTo(0.54, -1.36);
    c.bezierCurveTo(0.6, -1.31, 0.7, -1.16, 0.74, -1.1); c.quadraticCurveTo(0.73, -1.02, 0.65, -1.05); c.quadraticCurveTo(0.57, -1.11, 0.53, -1.12); c.bezierCurveTo(0.5, -0.95, 0.5, -0.8, 0.42, -0.62);
    c.bezierCurveTo(0.25, -0.46, -0.1, -0.46, -0.28, -0.52); c.bezierCurveTo(-0.45, -0.52, -0.52, -0.66, -0.47, -0.78); c.closePath(); c.fillStyle = S || verlauf(c, 0, -1.3, 0, -0.45, [[0, heller(fa, 0.12)], [1, dunkler(fa, 0.22)]]); c.fill();
    c.beginPath(); c.moveTo(0.48, -1.42); c.bezierCurveTo(0.36, -1.35, 0.22, -1.15, 0.12, -0.94); c.quadraticCurveTo(0.3, -1.02, 0.45, -1.28); c.closePath(); c.fillStyle = S || dunkler(fa, 0.5); c.fill();
    if (!S) kreis(c, 0.6, -1.24, 0.014, '#120d0a');
    bein(0.33, 0, fa, true); bein(-0.3, 2.6, fa, false);
    c.restore();
}
// Reiter: (x, y) Boden, h = Widerristhöhe; o wie pferd, mensch = Optionen wie bei figur (dazu decke = Farbe der Satteldecke)
export function reiter(c, x, y, h, o = {}, mensch = {}) {
    const b = o.blick || 1, l = o.lauf, hub = l !== undefined ? Math.sin(l) * h * 0.04 : 0, S = o.silhouette || mensch.silhouette;
    pferd(c, x, y, h, { ...o, silhouette: S });
    if (!S) { c.save(); c.translate(x, y + hub); c.scale(b * h, h); vieleck(c, [[-0.2, -0.95], [0.1, -0.97], [0.14, -0.7], [-0.22, -0.68]], mensch.decke || '#8f2f26'); c.restore(); }
    c.save(); c.beginPath(); c.rect(x - h * 2, y - h * 5, h * 4, h * 4.2 + hub); c.clip();      // Oberkörper bis zum Sattel
    figur(c, x - b * h * 0.03, y + hub - h * 0.17, h * 1.36, { ...mensch, blick: b, silhouette: S, gang: undefined });
    c.restore();
    linie(c, [[x, y + hub - h * 0.88], [x + b * h * 0.13, y + hub - h * 0.62], [x + b * h * 0.08, y + hub - h * 0.4], [x + b * h * 0.16, y + hub - h * 0.38]], S || mensch.hose || '#3a3836', h * 0.095);
}
// Menschenmenge in Reihen (hintere zuerst); stil(i, z) → Optionen für figur, z = Zufallsfunktion
export function menge(c, { x1 = 0, x2 = B, y, h = 90, n = 20, reihen = 2, saat = 1, t = 0, stil = () => ({}), wippen = 0.01, staffel = 0.22 }) {
    const z = zufall(saat);
    for (let r = 0; r < reihen; r++) for (let i = 0; i < n; i++) {
        const hh = h * z(0.92, 1.06) * (1 - (reihen - 1 - r) * 0.06), px = lerp(x1, x2, (i + 0.5 + (r % 2) * 0.4 + z(-0.22, 0.22)) / n);
        figur(c, px, y - (reihen - 1 - r) * h * staffel + Math.sin(t * 3 + i * 1.7 + r) * h * wippen, hh, stil(i + r * n, z));
    }
}

// ---------------- Karte Osteuropas ----------------
const MEERE = [
    [[9.8, 54.8], [11, 54.2], [12.5, 54.4], [14.3, 53.9], [16.5, 54.5], [18.6, 54.7], [19.6, 54.4], [21, 55.2], [21.1, 57], [22.6, 57.7], [24.2, 57.2], [24.4, 58.3], [23.5, 59.2], [25.5, 59.6], [28, 59.5], [30.1, 59.9], [28.5, 60.5], [25, 60.2], [22.9, 59.8], [21.3, 61], [21.4, 62.8], [23, 63.9], [25.3, 65], [24.1, 65.8], [22.2, 65.6], [21.3, 64.4], [19, 63.2], [17.4, 61.7], [17.2, 60.6], [18.8, 60], [18.3, 59], [16.6, 57.8], [16.3, 56.4], [14.5, 55.5], [12.8, 55.5], [12.5, 56.4], [11.6, 57.9], [10.6, 57.7], [10.4, 56.5], [10, 55.5]],
    [[28, 41.3], [27.7, 42.6], [28.6, 43.8], [29.6, 45], [30.8, 46.5], [32, 46.4], [33.5, 46.1], [32.5, 45.4], [33.6, 44.4], [35.4, 45], [36.5, 45.2], [37.5, 44.7], [39, 43.9], [41.4, 42.5], [41.5, 41.5], [39.5, 41], [36.5, 41.3], [35, 42], [32, 41.7], [30, 41.2]],
    [[35, 46.2], [36.8, 46.8], [39.2, 47.2], [38, 46.5], [37.6, 45.6], [36.6, 45.4], [35.3, 45.4], [34.8, 46]],
    [[47, 44.5], [47.8, 45.6], [49, 46.4], [51, 47], [53, 46.8], [53, 45.3], [51, 44.5], [50.3, 44.4], [51.5, 43.2], [52.7, 42], [54, 41], [53.8, 39], [53.8, 37], [51, 36.8], [49, 37.5], [48.9, 39], [49.6, 40.4], [48, 41.8], [47.5, 43]],
    [[10, 64], [12.5, 66], [15, 68.3], [19, 69.9], [25, 71], [31, 70.2], [33, 69.4], [37, 68.6], [41, 67.4], [40.5, 66.5], [37, 66.4], [33, 66.8], [34.8, 64.6], [37, 64], [38.2, 64.8], [40.5, 64.7], [40, 65.6], [42.2, 66.4], [44, 66], [44, 68.3], [46, 68], [46.5, 66.9], [49, 67.8], [54, 68.5], [60, 68.9], [66, 69], [67, 72], [67, 84], [-25, 84], [-25, 64]],
    [[26.2, 40.9], [24, 40.8], [23, 40.3], [23.6, 38], [21, 37], [19.5, 41.8], [16, 43.5], [13.5, 45.5], [12.3, 45.2], [14, 42.5], [18.4, 40], [17, 39], [15.7, 38], [15.7, 34], [30, 34], [28, 36.6], [27.3, 37.5], [26.3, 39], [26.8, 40.4]],
    [[9.8, 57.4], [8.2, 56.8], [8.5, 55], [8.8, 54], [7, 53.5], [4.5, 52.5], [2, 51], [-5, 48.5], [-25, 48], [-25, 64], [5, 62], [5.3, 59], [7.5, 58], [8.5, 58.2]],
    [[30.8, 60.6], [31.6, 59.95], [33, 60.3], [32.8, 61], [31, 61.6], [30.2, 61.1]], [[34.6, 61.7], [35.6, 60.9], [36.4, 61.2], [35.2, 62.3]],
];
export const FLUESSE = {
    dnepr: [[33.7, 55.6], [32, 54.8], [30.3, 53.9], [30.6, 51.5], [30.5, 50.4], [32.5, 49.2], [35, 48.5], [35.1, 47.8], [33.4, 46.8], [32.3, 46.5]],
    wolga: [[32.8, 57], [35.9, 56.9], [38.8, 58], [40.9, 57.8], [44, 56.3], [49.1, 55.7], [49.5, 53.5], [46, 51.5], [44.5, 48.7], [46.5, 47.3], [48, 46.3]],
    don: [[38.3, 53.9], [39.2, 51.6], [41.5, 49.8], [43.6, 48.7], [41.5, 47.6], [39.4, 47.2]], wolchow: [[30.9, 56.3], [31.3, 58.5], [32.2, 60.1], [31, 59.9], [30.2, 59.9]],
};
// Ausschnitt in Grad: w(est), o(st), n(ord), s(üd). karte() malt und liefert ort(länge, breite) → [x, y].
// Die Karte selbst steht still: in ebene() malen und die Punkte darüber mit kartenOrt(gleicher Ausschnitt) setzen.
// Seitenverhältnis: etwa o − w = 3,2 × (n − s) bei 55° Breite, damit nichts verzerrt.
export const kartenOrt = ({ w = 8, o = 68, n = 63, s = 43 } = {}) => (la, br) => [(la - w) / (o - w) * B, (n - br) / (n - s) * H];
export function karte(c, a = {}) {
    const ort = kartenOrt(a), { land = '#d9c596', meer = '#8fb0b5', rand = '#6d5a3a', fluss = '#7ba0a8', strich = 2 } = a;
    c.fillStyle = land; c.fillRect(0, 0, B, H);
    MEERE.forEach(m => vieleck(c, m.map(([x, y]) => ort(x, y)), meer, rand, strich));
    Object.values(FLUESSE).forEach(f => linie(c, f.map(([x, y]) => ort(x, y)), fluss, strich * 1.6));
    return ort;
}

// ---------------- Stil ----------------
export function pergament(c, farbe = '#e6d3a3') {          // einmal in ebene() malen
    c.fillStyle = farbe; c.fillRect(0, 0, B, H); const z = zufall(11);
    for (let i = 0; i < 900; i++) { c.globalAlpha = z(0.02, 0.09); kreis(c, z(0, B), z(0, H), z(1, 16), z() < 0.5 ? '#8a6a35' : '#fff6da'); }
    c.globalAlpha = 1; vignette(c, 0.45, '#5a3c14');
}
export function vignette(c, staerke = 0.5, farbe = '#000000') {
    const g = c.createRadialGradient(B / 2, H / 2, H * 0.42, B / 2, H / 2, B * 0.62);
    g.addColorStop(0, mitAlpha(farbe, 0)); g.addColorStop(1, mitAlpha(farbe, staerke)); c.fillStyle = g; c.fillRect(0, 0, B, H);
}
let kornBild = null;
export function korn(c, t, alpha = 0.07) {                 // Filmkorn, springt 12-mal je Sekunde
    if (!kornBild) {
        kornBild = document.createElement('canvas'); kornBild.width = kornBild.height = 256;
        const k = kornBild.getContext('2d'), d = k.createImageData(256, 256), z = zufall(77);
        for (let i = 0; i < d.data.length; i += 4) { d.data[i] = d.data[i + 1] = d.data[i + 2] = z() < 0.5 ? 0 : 255; d.data[i + 3] = z(0, 255); }
        k.putImageData(d, 0, 0);
    }
    const z = zufall(Math.floor(t * 12) + 3), dx = Math.floor(z(0, 256)), dy = Math.floor(z(0, 256));
    c.save(); c.globalAlpha = alpha; for (let x = -dx; x < B; x += 256) for (let y = -dy; y < H; y += 256) c.drawImage(kornBild, x, y); c.restore();
}
export function wochenschau(c, t) {                        // alter Schwarz-Weiß-Film: Flackern, Kratzer, Staub, Korn
    const z = zufall(Math.floor(t * 12) + 17);
    c.fillStyle = `rgba(0,0,0,${z(0, 0.1)})`; c.fillRect(0, 0, B, H);
    c.fillStyle = 'rgba(255,255,255,.3)'; if (z() < 0.5) c.fillRect(z(0, B), 0, 1.4, H); for (let i = 0; i < 4; i++) c.fillRect(z(0, B), z(0, H), z(1, 4), z(1, 9));
    korn(c, t, 0.1); vignette(c, 0.55);
}
