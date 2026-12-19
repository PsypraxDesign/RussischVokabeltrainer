// Film „Peter der Große“ (1697–1721) – Stil: Kupferstich des 18. Jahrhunderts. Tusche auf altem Papier, Schraffuren statt
// Flächen, sparsame Farbwäsche (Wasserblau, Zinnoberrot, Ocker). Figuren = figur() mit dünnem Umriss und Schraffur
// (als Sprite zwischengespeichert); darüber liegt ein feines Stichraster.
import { B, H, ebene, zufall, weich, rampe, lerp, klemm, misch, dunkler, heller, mitAlpha, verlauf, schein, figur, pferd, reiter, kamera, linie, kreis, schiff, schrift } from './pinsel.js';

const TI = '#2a1e15', PA = '#ebe0c4', ROT = '#b0473a', BLAU = '#8fa9b8', OCKER = '#cfae6c', GRAU = '#b9b2a0';
const O8 = [[1, 0], [-1, 0], [0, 1], [0, -1], [.7, .7], [-.7, .7], [.7, -.7], [-.7, -.7]];
const S = (c, f, w = 1.4) => { c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = f || TI; c.lineWidth = w; c.stroke(); };

// ---------- Stich-Werkzeuge ----------
function pfad(c, pts, schliessen = true) { c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); if (schliessen) c.closePath(); }
function form(c, pts, fill, w = 1.6) { pfad(c, pts); if (fill) { c.fillStyle = fill; c.fill(); } S(c, TI, w); }
function schraff(c, x, y, w, h, ang = .6, abst = 4, breite = .9, alpha = .5, farbe = TI) {    // Schraffur im Rechteck (Linien parallel)
    c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); c.strokeStyle = farbe; c.globalAlpha = alpha; c.lineWidth = breite; c.beginPath();
    const dx = Math.tan(ang) * h;
    for (let i = -Math.abs(dx); i < w + Math.abs(dx); i += abst) { c.moveTo(x + i, y); c.lineTo(x + i + dx, y + h); }
    c.stroke(); c.restore();
}
function schraffPfad(c, pts, ang, abst, breite = .9, alpha = .5) {
    c.save(); pfad(c, pts); c.clip();
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; pts.forEach(([x, y]) => { x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y); });
    schraff(c, x0, y0, x1 - x0, y1 - y0, ang, abst, breite, alpha); c.restore();
}
function himmelStich(c, hoehe, key, staerke = .55) {      // waagerechte Stichlagen, oben dichter
    c.drawImage(ebene('pyotr-hi-' + key, (e) => {
        e.fillStyle = PA; e.fillRect(0, 0, B, H);
        const z = zufall(4);
        for (let y = 2; y < hoehe; y += 3.1) {
            const f = 1 - y / hoehe, a = staerke * (.12 + .88 * f * f) ; e.strokeStyle = TI; e.globalAlpha = a; e.lineWidth = .8 + f * .9; e.beginPath();
            let x = 0; e.moveTo(0, y); while (x < B) { x += 40; e.lineTo(x, y + Math.sin(x * .01 + y * .3) * .5); } e.stroke();
        }
        e.globalAlpha = 1;
    }), 0, 0);
}
function wolkeS(c, x, y, s) {   // sauberes Papierweiß mit Umriss und Schraffur unten
    const k = [[0, 0, 24], [28, -12, 30], [62, -2, 26], [30, 8, 24], [-24, 8, 16], [88, 8, 16]];
    c.fillStyle = TI; k.forEach(([dx, dy, r]) => { c.beginPath(); c.arc(x + dx * s, y + dy * s, r * s + 1.4, 0, 6.3); c.fill(); });
    c.fillStyle = PA; k.forEach(([dx, dy, r]) => { c.beginPath(); c.arc(x + dx * s, y + dy * s, r * s, 0, 6.3); c.fill(); });
    c.save(); c.beginPath(); k.forEach(([dx, dy, r]) => { c.moveTo(x + dx * s + r * s, y + dy * s); c.arc(x + dx * s, y + dy * s, r * s, 0, 6.3); }); c.clip();
    schraff(c, x - 50 * s, y + 4 * s, 180 * s, 40 * s, .5, 3.2, .8, .4); c.restore();
}
function papier(c) {
    c.drawImage(ebene('pyotr-papier', (e) => {
        e.fillStyle = PA; e.fillRect(0, 0, B, H); const z = zufall(9);
        for (let i = 0; i < 300; i++) { e.globalAlpha = z(.03, .08); e.fillStyle = z() < .5 ? '#a58b55' : '#fff6dc'; e.beginPath(); e.arc(z(0, B), z(0, H), z(1, 20), 0, 6.3); e.fill(); }
        e.globalAlpha = 1;
    }), 0, 0);
}
function raster(c) {     // feines Stichraster + Rahmen + Vignette, zuletzt
    c.drawImage(ebene('pyotr-raster', (e) => {
        e.strokeStyle = TI; e.globalAlpha = .07; e.lineWidth = 1; e.beginPath(); for (let y = 0; y < H; y += 3) { e.moveTo(0, y + .5); e.lineTo(B, y + .5); } e.stroke(); e.globalAlpha = 1;
        const g = e.createRadialGradient(B / 2, H / 2, H * .45, B / 2, H / 2, B * .66); g.addColorStop(0, 'rgba(110,80,40,0)'); g.addColorStop(1, 'rgba(110,80,40,.38)'); e.fillStyle = g; e.fillRect(0, 0, B, H);
        e.strokeStyle = TI; e.lineWidth = 3; e.strokeRect(14, 14, B - 28, H - 28); e.lineWidth = 1; e.strokeRect(21, 21, B - 42, H - 42);
        [[14, 14], [B - 14, 14], [14, H - 14], [B - 14, H - 14]].forEach(([x, y]) => { e.beginPath(); e.arc(x, y, 6, 0, 6.3); e.fillStyle = PA; e.fill(); e.lineWidth = 1.6; e.stroke(); });
    }), 0, 0);
}
function wasserS(c, y0, y1, t, { tempo = 10, abst = 5, ton = BLAU, alpha = .5, amp = 1.6 } = {}) {   // Wellenlinien
    c.fillStyle = mitAlpha(ton, .3); c.fillRect(0, y0, B, y1 - y0);
    c.strokeStyle = TI; c.lineWidth = .9; c.lineCap = 'round';
    for (let y = y0 + 2, j = 0; y < y1; y += abst, j++) {
        const f = (y - y0) / (y1 - y0); c.globalAlpha = alpha * (.4 + .6 * f); c.beginPath();
        for (let x = 0; x <= B; x += 14) { const yy = y + Math.sin(x * .03 * (1 + f) + t * tempo * .12 + j * 1.7) * amp * (.4 + f); x ? c.lineTo(x, yy) : c.moveTo(x, yy); }
        c.stroke();
    }
    c.globalAlpha = 1;
}
// Mensch als Stich-Sprite: dünner Umriss, blasse Fläche, Schraffur nur auf der Figur
function figW(g, x, y, h, o) {
    const w = o.werkzeug, oo = { ...o }; delete oo.werkzeug;
    if (w === 'hammer') oo.hand = (c) => { c.save(); c.rotate(o.hw || 0); linie(c, [[0, .02], [0, -.17]], TI, .022); c.fillStyle = TI; c.fillRect(-.05, -.2, .1, .045); c.restore(); };
    if (w === 'schere') oo.hand = (c) => { const a = o.hw || 0; linie(c, [[0, 0], [.07, -.05 - a]], TI, .012); linie(c, [[0, 0], [.07, -.05 + a]], TI, .012); linie(c, [[0, 0], [-.025, .03]], TI, .012); };
    if (w === 'stab') oo.hand = (c) => { linie(c, [[0, .15], [0, -.2]], '#6a4a2a', .014); };
    if (w === 'degen') oo.hand = (c) => { c.save(); c.rotate(o.hw || -.5); linie(c, [[0, .02], [0, -.42]], TI, .018); linie(c, [[0, -.42], [0, -.4]], '#fff', .006); c.restore(); };
    if (w === 'gewehr') oo.hand = (c) => { linie(c, [[-.12, .2], [.07, -.66]], TI, .016); };
    if (w === 'rolle') oo.hand = (c) => { c.save(); c.rotate(-.4); c.fillStyle = '#f2ead2'; c.fillRect(-.02, -.09, .045, .13); c.strokeStyle = TI; c.lineWidth = .008; c.strokeRect(-.02, -.09, .045, .13); c.restore(); };
    figur(g, x, y, h, oo);
}
function mensch(c, x, y, h, o = {}, { dy = 0, wipp = 0, beuge = 0, schraffur = true } = {}) {
    const key = 'm' + JSON.stringify([Math.round(h), o]);
    const e = ebene('pyotr-' + key, (g) => {
        const d = Math.max(1.1, h * .011);
        O8.forEach(([a, b]) => figW(g, h * .65 + a * d, h * 1.3 + b * d, h, { ...o, silhouette: TI }));
        figW(g, h * .65, h * 1.3, h, o);
        if (schraffur) {
            g.globalCompositeOperation = 'source-atop'; g.strokeStyle = 'rgba(42,30,21,.55)'; g.lineWidth = .8; g.beginPath();
            for (let i = -h * 1.4; i < h * 1.3; i += Math.max(2.6, h * .02)) { g.moveTo(i, 0); g.lineTo(i + h * .6, h * 1.4); } g.stroke();
            const gr = g.createLinearGradient(0, 0, h * 1.3, 0); gr.addColorStop(0, 'rgba(42,30,21,0)'); gr.addColorStop(.55, 'rgba(42,30,21,0)'); gr.addColorStop(1, 'rgba(42,30,21,.5)'); g.fillStyle = gr; g.fillRect(0, 0, h * 1.3, h * 1.4);
            g.globalCompositeOperation = 'source-over';
        }
    }, h * 1.3, h * 1.4);
    c.save(); c.translate(x, y + dy); if (beuge) { c.translate(0, -h * .5); c.rotate(beuge * (o.blick || 1)); c.translate(0, h * .5); } if (wipp) c.rotate(wipp); c.drawImage(e, -h * .65, -h * 1.3); c.restore();
}
function reiterS(c, x, y, h, o = {}, m = {}) {
    const fr = o.lauf === undefined ? -1 : Math.round(((o.lauf % 6.2832) + 6.2832) % 6.2832 / 6.2832 * 8) % 8;
    const key = 'r' + JSON.stringify([Math.round(h), { ...o, lauf: fr }, { ...m, hand: 0 }]);
    const e = ebene('pyotr-' + key, (g) => {
        const d = Math.max(1.2, h * .012), oo = fr < 0 ? o : { ...o, lauf: fr * 6.2832 / 8 };
        const mm = { ...m }; const w = mm.werkzeug; delete mm.werkzeug; if (w === 'degen') mm.hand = (c) => { c.save(); c.rotate(-.5); linie(c, [[0, .02], [0, -.42]], TI, .018); c.restore(); };
        O8.forEach(([a, b]) => reiter(g, h * 1.1 + a * d, h * 1.9 + b * d, h, { ...oo, silhouette: TI }, { ...mm, silhouette: TI }));
        reiter(g, h * 1.1, h * 1.9, h, oo, mm);
        g.globalCompositeOperation = 'source-atop'; g.strokeStyle = 'rgba(42,30,21,.5)'; g.lineWidth = .8; g.beginPath();
        for (let i = -h * 2; i < h * 2.2; i += Math.max(2.8, h * .02)) { g.moveTo(i, 0); g.lineTo(i + h, h * 2); } g.stroke(); g.globalCompositeOperation = 'source-over';
    }, h * 2.2, h * 2.0);
    c.drawImage(e, x - h * 1.1, y - h * 1.9 + Math.sin(o.lauf || 0) * h * .015);
}
const KLEID = { rock: '#d8ccaa', rock2: '#c2b48e', blau: '#9fb2bd', rot: '#c88a78' };
const herr = (o) => ({ gewand: 'kaftan', farbe: KLEID.rock, farbe2: '#8a7a58', hose: '#b4a888', schuh: '#3a2c20', haut: '#e9cfb0', haar: '#7a6a58', kopf: 'dreispitz', kopfFarbe: '#3a342c', ...o });

function windmuehle(c, x, y, h, t, ph = 0) {
    const b = h * .22;
    form(c, [[x - b, y], [x - b * .55, y - h], [x + b * .55, y - h], [x + b, y]], '#d9cba8', 1.6); schraffPfad(c, [[x, y], [x, y - h], [x + b * .55, y - h], [x + b, y]], .4, 3, .8, .5);
    for (let j = 1; j < 6; j++) { c.beginPath(); c.moveTo(x - b + b * .45 * (j / 6) * 0.9 - (b - b * .55) * 0 + (j / 6) * b * .45, y - h * j / 6); c.lineTo(x + b - (j / 6) * b * .45, y - h * j / 6); S(c, TI, .6); }
    form(c, [[x - b * .62, y - h], [x, y - h - h * .12], [x + b * .62, y - h]], '#9a8a6a', 1.5);
    const a = t * .45 + ph, L = h * .6;
    for (let i = 0; i < 4; i++) {
        const w = a + i * Math.PI / 2, cx = x, cy = y - h * 1.02;
        c.save(); c.translate(cx, cy); c.rotate(w); linie(c, [[0, 0], [0, -L]], TI, 2); c.fillStyle = 'rgba(235,224,196,.8)'; c.fillRect(3, -L, L * .22, L * .84); c.lineWidth = .9; c.strokeStyle = TI; c.strokeRect(3, -L, L * .22, L * .84);
        c.beginPath(); for (let k = 1; k < 8; k++) { c.moveTo(3, -L + k * L * .105); c.lineTo(3 + L * .22, -L + k * L * .105); } c.moveTo(3 + L * .11, -L); c.lineTo(3 + L * .11, -L * .16); c.lineWidth = .6; c.stroke(); c.restore();
    }
}

function lagen(c, y0, y1, abst = 6, alpha = .22, breite = .8) {     // waagrechte Stichlagen für Boden
    c.strokeStyle = TI; c.lineWidth = breite; c.globalAlpha = alpha; c.beginPath();
    for (let y = y0; y < y1; y += abst) { const f = (y - y0) / (y1 - y0); const sk = 1 + f * 2; for (let x = ((y * 13) % 29); x < B; x += 24 * sk + ((y * 7) % 11)) { c.moveTo(x, y); c.lineTo(x + 10 * sk, y); } }
    c.stroke(); c.globalAlpha = 1;
}
function tanneS(c, x, y, h) {
    linie(c, [[x, y], [x, y - h * .12]], TI, 1.4);
    for (let i = 0; i < 4; i++) { const b = h * (.2 - i * .035), u = y - h * (.08 + i * .2); form(c, [[x - b, u], [x, u - h * .3], [x + b, u]], '#aab08c', 1.2); schraffPfad(c, [[x, u - h * .3], [x + b, u], [x, u]], .5, 2.4, .7, .6); }
}
function huegelS(c, y, hub, saat, farbe, versatz = 0, alpha = .25) {
    const z = zufall(saat), p = z(0, 6), q = z(0, 6), pts = [[-10, H]];
    for (let x = -10; x <= B + 10; x += 12) pts.push([x, y - hub * (.6 * Math.sin((x + versatz) / 170 + p) + .4 * Math.sin((x + versatz) / 63 + q))]);
    pts.push([B + 10, H]); pfad(c, pts); c.fillStyle = farbe; c.fill(); S(c, TI, 1.5);
    c.save(); pfad(c, pts); c.clip(); lagen(c, y - hub - 4, y + 90, 4.5, alpha, .8); c.restore();
}
function span(c, x, y, ph, t) {      // fliegende Späne
    c.strokeStyle = TI; c.lineWidth = 1.2; c.beginPath();
    for (let i = 0; i < 6; i++) { const f = klemm(t - ph, 0, 1), a = -.5 - i * .5, px = x + Math.cos(a) * 40 * f * (1 + i * .1), py = y + Math.sin(a) * 40 * f + 70 * f * f; if (f > 0 && f < 1) { c.moveTo(px, py); c.lineTo(px + 5, py + 1.5); } }
    c.stroke();
}

// ---------- 1. Holland, 1697 ----------
function szeneHolland(c, t) {
    papier(c); himmelStich(c, 336, 'h1', .6);
    wolkeS(c, 200 - (t * 3) % 30, 112, 1.35); wolkeS(c, 560 + (t * 2) % 20, 78, 1.0); wolkeS(c, 880, 150, .9);
    c.fillStyle = 'rgba(176,170,112,.34)'; c.fillRect(0, 336, B, 250); lagen(c, 338, 576, 6, .2);
    windmuehle(c, 790, 342, 170, t, 0); windmuehle(c, 960, 342, 120, t, 1.7); windmuehle(c, 70, 342, 110, t, .8);
    wasserS(c, 342, 392, t, { alpha: .45 });
    // Kanal mit fernem Segler
    schiffGrau(c, 480, 372, 150, t);
    // Schiffsrumpf im Bau: Spanten, Planken, Gerüst
    const top = x => 330 - 40 * Math.pow((x - 400) / 280, 2), bot = x => 450;
    c.fillStyle = 'rgba(200,162,104,.5)'; c.beginPath(); c.moveTo(130, bot(130)); for (let x = 130; x <= 330; x += 10) c.lineTo(x, top(x) + 6); c.lineTo(330, bot(330)); c.closePath(); c.fill();
    c.strokeStyle = TI; c.lineWidth = 1.1; c.beginPath();
    for (let r = 0; r < 10; r++) { c.moveTo(130, lerp(top(130) + 6, 448, r / 10) + 0); for (let x = 130; x <= 330; x += 10) c.lineTo(x, lerp(top(x) + 6, 448, r / 10)); }
    c.stroke();
    c.lineWidth = 3.2; c.beginPath(); for (let x = 330; x <= 660; x += 30) { c.moveTo(x, 448); c.quadraticCurveTo(x + (x < 400 ? -6 : 8), (top(x) + 448) / 2 + 4, x + 3, top(x)); } c.stroke();
    c.lineWidth = 1; c.strokeStyle = '#d8c9a2'; c.beginPath(); for (let x = 330; x <= 660; x += 30) { c.moveTo(x + 2, 448); c.quadraticCurveTo(x + (x < 400 ? -4 : 10), (top(x) + 448) / 2 + 4, x + 5, top(x)); } c.stroke();
    c.strokeStyle = TI; c.lineWidth = 4; c.beginPath(); c.moveTo(120, 452); c.lineTo(670, 452); c.moveTo(130, 452); c.quadraticCurveTo(100, 380, 125, 300); c.moveTo(655, 452); c.quadraticCurveTo(715, 380, 700, 288); c.stroke();
    c.lineWidth = 2.2; c.beginPath(); for (let x = 140; x < 660; x += 10) { c.lineTo(x, top(x)); } c.stroke();
    c.lineWidth = 1.6; c.beginPath(); for (let x = 340; x <= 650; x += 30) { c.moveTo(x - 6, top(x) + 24); c.lineTo(x + 20, top(x) + 24); } c.stroke();
    // Gerüst und Leiter
    c.lineWidth = 3; c.beginPath(); c.moveTo(740, 456); c.lineTo(740, 244); c.moveTo(860, 456); c.lineTo(860, 244); c.moveTo(740, 330); c.lineTo(860, 330); c.moveTo(740, 280); c.lineTo(860, 280); c.stroke();
    c.lineWidth = 1.6; c.beginPath(); c.moveTo(740, 330); c.lineTo(860, 280); c.moveTo(860, 330); c.lineTo(740, 280); for (let y = 270; y < 456; y += 16) { c.moveTo(900, 456); c.lineTo(900, 262); c.moveTo(930, 456); c.lineTo(930, 262); c.moveTo(900, y); c.lineTo(930, y); } c.stroke();
    // Arbeiter
    const hf = (p) => { const s = Math.pow(Math.max(0, Math.sin(((t * 1.5 + p) % 1) * 6.2832)) , 1.4); return Math.round(s * 5) / 5; };
    const ham = (p, x, y, h, f) => { const s = hf(p); mensch(c, x, y, h, { ...f, arme: 'vor', armV: [.3, lerp(-.5, -.98, s)], hw: lerp(1.35, -.6, s), werkzeug: 'hammer', blick: 1 }); return s; };
    const s1 = ham(0, 560, 454, 262, { gewand: 'hemd', farbe: '#d8d0b8', farbe2: '#8a7a58', hose: '#9a8a68', haar: '#2a1d12', schnurr: '#2a1d12', kopf: 'barett', kopfFarbe: '#6a5a46', haut: '#e9cfb0' });
    ham(.4, 250, 454, 206, { gewand: 'hemd', farbe: '#c9c1a8', farbe2: '#8a7a58', hose: '#8a7a60', haar: '#6a5a40', kopf: 'barett', kopfFarbe: '#4a4036' });
    mensch(c, 820, 466, 198, { gewand: 'hemd', farbe: '#bcb492', hose: '#7a6a50', haar: '#3a2a1c', kopf: 'barett', kopfFarbe: '#5a4a38', arme: 'unten', gang: Math.round(t * 1.2 % 8) * .785, blick: -1 });
    if (s1 > .75) span(c, 640, 360, 0, (s1 - .75) * 3);
    // Werkstattboden
    lagen(c, 456, 576, 5, .34, 1);
    c.fillStyle = TI; for (let i = 0; i < 10; i++) { c.beginPath(); c.ellipse(130 + i * 83 + (i % 3) * 17, 488 + (i % 4) * 11, 9, 2.2, (i % 5) * .5, 0, 6.3); c.globalAlpha = .6; c.fill(); } c.globalAlpha = 1;
    raster(c);
}
function schiffGrau(c, x, y, l, t) {
    c.save(); c.translate(x, y + Math.sin(t) * 1.2);
    form(c, [[-l * .5, -l * .1], [-l * .44, l * .02], [l * .42, l * .02], [l * .52, -l * .12]], '#b9ab88', 1.3);
    [-.2, .12].forEach((m, i) => { linie(c, [[l * m, -l * .08], [l * m, -l * .55]], TI, 1.2); [0, 1].forEach(k => { const yy = -l * .5 + k * l * .22; form(c, [[l * m - l * .12, yy], [l * m + l * .12, yy], [l * m + l * .1, yy + l * .19], [l * m - l * .1, yy + l * .19]], PA, 1); schraff(c, l * m - l * .12, yy, l * .24, l * .19, .05, 3, .6, .5); }); });
    c.restore();
}

// ---------- 2. Bärte, 1698 ----------
function saal(c) {
    c.drawImage(ebene('pyotr-saal', (e) => {
        e.fillStyle = PA; e.fillRect(0, 0, B, H); e.fillStyle = 'rgba(207,174,108,.24)'; e.fillRect(0, 0, B, 392);
        lagen(e, 0, 390, 5, .13);
        [170, 400, 630, 860].forEach((x, i) => {
            e.save(); e.beginPath(); e.roundRect(x - 62, 110, 124, 230, [62, 62, 0, 0]); e.clip(); e.fillStyle = PA; e.fillRect(x - 62, 110, 124, 230);
            e.strokeStyle = TI; e.lineWidth = .8; e.globalAlpha = .45; e.beginPath(); for (let y = 112; y < 340; y += 3.4) { e.moveTo(x - 62, y); e.lineTo(x + 62, y); } e.stroke(); e.globalAlpha = 1; e.restore();
            e.beginPath(); e.roundRect(x - 62, 110, 124, 230, [62, 62, 0, 0]); S(e, TI, 2.6); e.beginPath(); e.roundRect(x - 72, 100, 144, 250, [72, 72, 0, 0]); S(e, TI, 1.2);
            e.fillStyle = '#d9cba8'; e.fillRect(x - 82, 338, 164, 14); e.strokeStyle = TI; e.lineWidth = 1.6; e.strokeRect(x - 82, 338, 164, 14);
        });
        [285, 515, 745].forEach(x => { form(e, [[x - 22, 392], [x - 22, 90], [x + 22, 90], [x + 22, 392]], '#d9cdae', 1.8); schraff(e, x + 4, 90, 18, 302, .0, 3.2, .8, .6); for (let k = 0; k < 4; k++) { e.beginPath(); e.moveTo(x - 16 + k * 10, 100); e.lineTo(x - 16 + k * 10, 380); S(e, TI, .6); } form(e, [[x - 30, 90], [x + 30, 90], [x + 30, 76], [x - 30, 76]], '#cfc09c', 1.6); });
        e.fillStyle = 'rgba(176,160,120,.18)'; e.fillRect(0, 392, B, 190);
        const ys = [392, 414, 442, 482, 540, 640], xb = (k, y) => 512 + (k * 150 - 512 + 512 - 512 + 0) * ((y - 250) / 390);
        for (let r = 0; r < 5; r++) for (let k = -4; k < 5; k++) if ((r + k) % 2 === 0) { const x0 = 512 + k * 150 * ((ys[r] - 250) / 390), x1 = 512 + (k + 1) * 150 * ((ys[r] - 250) / 390), x2 = 512 + (k + 1) * 150 * ((ys[r + 1] - 250) / 390), x3 = 512 + k * 150 * ((ys[r + 1] - 250) / 390); schraffPfad(e, [[x0, ys[r]], [x1, ys[r]], [x2, ys[r + 1]], [x3, ys[r + 1]]], .4, 3, .8, .5); }
        e.strokeStyle = TI; e.lineWidth = 1; e.beginPath(); ys.forEach(y => { e.moveTo(0, y); e.lineTo(B, y); }); for (let k = -8; k < 9; k++) { e.moveTo(512 + k * 150 * (142 / 390), 392); e.lineTo(512 + k * 150, 640); } e.stroke();
        e.lineWidth = 2.4; e.beginPath(); e.moveTo(0, 392); e.lineTo(B, 392); e.stroke();
        // Tafel hinten links
        form(e, [[40, 388], [350, 388], [336, 340], [54, 340]], '#e6dcc0', 1.8); schraff(e, 40, 360, 310, 28, .0, 3, .7, .45);
        [[110, 338, 24], [210, 338, 18]].forEach(([x, y, r]) => { e.beginPath(); e.ellipse(x, y, r, r * .35, 0, 0, 6.3); e.fillStyle = '#cfc09c'; e.fill(); S(e, TI, 1.2); });
        form(e, [[270, 338], [262, 300], [286, 300], [282, 338]], '#b9ab88', 1.3);
    }), 0, 0);
}
function szeneBorody(c, t) {
    papier(c); saal(c);
    linie(c, [[512, 22], [512, 74]], TI, 1.4); c.beginPath(); c.ellipse(512, 90, 82, 14, 0, 0, 6.3); S(c, TI, 2); c.beginPath(); c.ellipse(512, 92, 82, 14, 0, 0, 3.14); S(c, TI, 1);
    for (let i = 0; i < 7; i++) { const x = 512 - 72 + i * 24, y = 90 + Math.sin(i / 6 * 3.14) * 12 - 4; c.fillStyle = PA; c.fillRect(x - 2, y - 14, 4, 14); c.strokeStyle = TI; c.lineWidth = 1; c.strokeRect(x - 2, y - 14, 4, 14); const f = 1 + .15 * Math.sin(t * 11 + i * 2); c.beginPath(); c.moveTo(x - 2.6, y - 14); c.quadraticCurveTo(x - 4, y - 24 * f, x, y - 30 * f); c.quadraticCurveTo(x + 4, y - 24 * f, x + 2.6, y - 14); c.fillStyle = '#f0d27a'; c.fill(); S(c, TI, .8); }
    schein(c, 512, 84, 150, '#ffd890', .22);
    const geschnitten = t > 3.3;
    const bojar = (x, y, h, f, o = {}, m = {}) => mensch(c, x, y, h, { gewand: 'kaftan', farbe: f, farbe2: '#8a7a58', hose: '#6a5a48', schuh: '#3a2c20', haut: '#e9cfb0', kopf: 'pelz', kopfFarbe: '#6a5a4a', haar: '#8a8070', bart: '#b9b3a2', blick: 1, ...o }, m);
    // Hintergrund: kleine Figuren
    bojar(110, 440, 176, '#b8a888', { arme: 'unten' }); bojar(186, 446, 168, '#9fb0b8', { armV: [.07, -.76], arme: 'unten', bart: '#6a6258' });
    bojar(262, 440, 178, '#c8aa98', { arme: 'kopf', bart: '#8a8272' }, { dy: -Math.abs(Math.sin(t * 2)) * 1.5 }); bojar(338, 446, 170, '#a8a888', { arme: 'kopf', bart: '#5a5248' });
    const lacher = (x, y, h, f, ph, o = {}) => mensch(c, x, y, h, herr({ farbe: f, farbe2: '#d8c27a', blick: -1, ...o }), { dy: -Math.abs(Math.sin(t * 6 + ph)) * (geschnitten ? 3 : 0) });
    lacher(790, 440, 176, '#c88a78', 0, { arme: 'hueften' }); lacher(868, 446, 170, '#9fb2bd', 1, { arme: 'vor', werkzeug: 'stab' }); lacher(944, 440, 174, '#d8ccaa', 2, { arme: 'gefaltet' });
    // das Opfer und Peter, groß im Vordergrund
    bojar(420, 520, 318, '#d0c09a', geschnitten ? { arme: 'kopf', bart: null, schnurr: '#8a8070' } : { arme: 'unten', schnurr: '#8a8070' }, { wipp: Math.sin(t * 7) * (geschnitten ? .012 : 0) });
    const a = geschnitten ? 0 : (Math.sin(t * 8) > 0 ? .08 : .015);
    mensch(c, 590, 528, 372, herr({ farbe: '#b3c0c8', farbe2: '#d8c27a', blick: -1, armV: [.35, -.705], arme: 'hueften', werkzeug: 'schere', hw: a, haar: '#2a1d12', schnurr: '#2a1d12', kopf: null }));
    if (t > 3.3) {
        const f = t - 3.3, x0 = 440, y0 = 278, yy = Math.min(y0 + 200 * f * f + 6 * f, 508), x = x0 + 26 * Math.min(f, 1.1), r = Math.min(f, .9) * 1.8 + .4;
        c.save(); c.translate(x, yy); c.rotate(r); c.scale(1.5, 1.5); c.beginPath(); c.moveTo(-9, -22); c.quadraticCurveTo(-13, 0, -2, 28); c.quadraticCurveTo(8, 8, 9, -22); c.quadraticCurveTo(0, -27, -9, -22); c.fillStyle = '#c9c3b2'; c.fill(); S(c, TI, 1);
        c.beginPath(); for (let i = -6; i <= 6; i += 3) { c.moveTo(i, -20); c.lineTo(i * .4, 22); } S(c, TI, .5); c.restore();
    }
    lagen(c, 560, 576, 5, .3, 1);
    raster(c);
}

// ---------- 3. Petersburg, 1703 ----------
function szenePeterburg(c, t) {
    papier(c); himmelStich(c, 300, 'p3', .95);
    wolkeS(c, 140 - (t * 2.4) % 40, 120, 1.7); wolkeS(c, 520 + (t * 2) % 30, 90, 1.5); wolkeS(c, 900 - (t * 2.4) % 40, 150, 1.2);
    // Ufer fern: Tannen, Festungsumriss im Bau
    c.fillStyle = 'rgba(160,168,150,.3)'; c.fillRect(0, 300, B, 100);
    wasserS(c, 300, 400, t, { ton: '#8fa0aa', alpha: .5, amp: 1.2, tempo: 6 });
    [30, 76, 128, 205, 262].forEach((x, i) => tanneS(c, x, 304 + (i % 2) * 3, 56 + (i % 3) * 12));
    [860, 910, 962, 1004].forEach((x, i) => tanneS(c, x, 304, 50 + (i % 2) * 14));
    form(c, [[500, 304], [520, 288], [740, 288], [770, 304]], '#b0a684', 1.4); schraff(c, 520, 288, 220, 16, .3, 2.6, .7, .55);
    c.beginPath(); for (let x = 524; x < 740; x += 7) { c.moveTo(x, 288); c.lineTo(x, 280); } S(c, TI, 1);
    linie(c, [[690, 288], [690, 238]], TI, 1.5); linie(c, [[690, 242], [736, 262 + Math.sin(t * .8) * 2]], TI, 1.2); linie(c, [[736, 262 + Math.sin(t * .8) * 2], [736, 284]], TI, .8);
    form(c, [[560, 288], [560, 268], [600, 268], [600, 288]], '#c2b490', 1.2); form(c, [[556, 268], [580, 254], [604, 268]], '#8f8264', 1.2);
    // Nebel
    c.save(); const fg = verlauf(c, 0, 280, 0, 400, [[0, 'rgba(235,224,196,0)'], [.5, 'rgba(235,224,196,.7)'], [1, 'rgba(235,224,196,0)']]); c.fillStyle = fg; c.fillRect(0, 280, B, 130);
    c.globalAlpha = .5; c.fillStyle = PA; for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(((i * 230 + t * 9) % 1300) - 150, 340 + (i % 3) * 14, 150, 18, 0, 0, 6.3); c.fill(); } c.restore();
    // Sumpfboden
    c.fillStyle = 'rgba(140,146,112,.34)'; c.fillRect(0, 400, B, 190); lagen(c, 402, 576, 5, .3, .9);
    for (let i = 0; i < 12; i++) { const x = 40 + i * 88 + (i % 3) * 14, y = 420 + (i % 5) * 22; c.beginPath(); c.ellipse(x, y, 34, 5, 0, 0, 6.3); c.fillStyle = 'rgba(143,169,184,.35)'; c.fill(); S(c, TI, .7); }
    c.strokeStyle = TI; c.lineWidth = 1; c.beginPath(); for (let i = 0; i < 40; i++) { const x = 16 + i * 26 + (i % 5) * 4, y = 412 + (i * 37) % 120; for (let k = -2; k <= 2; k++) { c.moveTo(x, y); c.lineTo(x + k * 3, y - 14 - Math.abs(k) * -2); } } c.stroke();
    // Holzkreuze am Rand
    [[58, 416], [92, 422], [126, 414]].forEach(([x, y]) => { linie(c, [[x, y], [x, y - 30]], TI, 2); linie(c, [[x - 8, y - 22], [x + 8, y - 22]], TI, 2); });
    // Rammbock
    const cyc = 2.8, ph = t % cyc, hub = ph < 1.9 ? weich(0, 1.9, ph) : 1 - Math.pow(rampe(1.9, 2.05, ph), 2), n = Math.floor(t / cyc), pileTop = 360 + Math.min(n, 6) * 3 + (ph > 2.0 ? 3 : 0);
    c.strokeStyle = TI; c.lineWidth = 4; c.beginPath(); c.moveTo(266, 456); c.lineTo(274, 236); c.moveTo(334, 456); c.lineTo(326, 236); c.moveTo(262, 236); c.lineTo(338, 236); c.stroke();
    c.lineWidth = 1.6; c.beginPath(); c.moveTo(268, 420); c.lineTo(332, 340); c.moveTo(332, 420); c.lineTo(268, 340); c.moveTo(270, 340); c.lineTo(330, 280); c.moveTo(330, 340); c.lineTo(270, 280); c.stroke();
    kreis(c, 300, 244, 8, PA); c.beginPath(); c.arc(300, 244, 8, 0, 6.3); S(c, TI, 1.6);
    const wy = lerp(398, 300, hub);
    linie(c, [[300, 244], [300, wy - 24]], TI, 1.6);
    form(c, [[282, wy - 24], [318, wy - 24], [316, wy + 24], [284, wy + 24]], '#b3a584', 1.8); schraff(c, 282, wy - 24, 36, 48, .2, 3, .8, .6);
    c.fillStyle = '#9c8c68'; c.fillRect(294, pileTop, 12, 456 - pileTop); c.strokeStyle = TI; c.lineWidth = 1.4; c.strokeRect(294, pileTop, 12, 456 - pileTop);
    if (ph > 1.95 && ph < 2.3) { const f = (ph - 1.95) / .35; c.strokeStyle = TI; c.lineWidth = 1.2; c.beginPath(); for (let i = 0; i < 8; i++) { const a = -3.14 + i * .45; c.moveTo(300 + Math.cos(a) * 14, 450 + Math.sin(a) * 6); c.lineTo(300 + Math.cos(a) * (14 + 26 * f), 450 + Math.sin(a) * (6 + 22 * f)); } c.stroke(); }
    // Arbeiter am Seil
    const zug = ph < 1.9 ? 1 : .25;
    for (let i = 0; i < 5; i++) {
        const x = 70 + i * 36, y = 462 + (i % 2) * 6, h = 178 + (i % 2) * 8;
        linie(c, [[300, 244], [x + h * .22, y - h * .72 - (i % 2) * 6]], TI, .9);
        mensch(c, x, y, h, { gewand: 'hemd', farbe: ['#c2b898', '#a9a58a', '#bfae8a', '#9a9a86', '#c8bc9c'][i], farbe2: '#7a6a50', hose: '#6a5a48', haar: '#3a2a1c', kopf: i % 2 ? 'tuch' : null, kopfFarbe: '#c9bda0', arme: 'vor', blick: 1 }, { beuge: -.2 * zug, dy: 0 });
    }
    // Schubkarren ziehen vorbei
    for (let i = 0; i < 3; i++) {
        const x = 1100 - ((i * 430 + t * 22) % 1300), y = 500 + i * 14 - (i === 1 ? 20 : 0), h = 150;
        c.save(); c.translate(x, y); linie(c, [[-70, -h * .46], [-10, -h * .5]], TI, 2.4); form(c, [[-60, -h * .46], [-36, -h * .24], [10, -h * .24], [28, -h * .52], [-8, -h * .5]], '#b3a584', 1.4); schraffPfad(c, [[-36, -h * .24], [10, -h * .24], [28, -h * .52], [-8, -h * .5]], .5, 3, .7, .6);
        c.beginPath(); c.arc(-48, -14, 14, 0, 6.3); c.fillStyle = PA; c.fill(); S(c, TI, 1.8); c.save(); c.translate(-48, -14); c.rotate(t * 3 * (i + 1) * -1); linie(c, [[-13, 0], [13, 0]], TI, 1); linie(c, [[0, -13], [0, 13]], TI, 1); c.restore();
        c.restore();
        mensch(c, x + 62, y, h, { gewand: 'hemd', farbe: ['#bbb090', '#a9a88e', '#c4b48e'][i], hose: '#6a5a48', haar: '#3a2a1c', kopf: i % 2 ? 'tuch' : 'schiebermuetze', kopfFarbe: '#c9bda0', arme: 'vor', blick: -1, gang: Math.round(t * 1.5 + i) % 8 * .785 });
    }
    // Peter auf dem Hügel
    c.beginPath(); c.ellipse(840, 468, 120, 26, 0, 0, 6.3); c.fillStyle = 'rgba(140,146,112,.5)'; c.fill(); S(c, TI, 1.4); c.save(); c.beginPath(); c.ellipse(840, 468, 120, 26, 0, 0, 6.3); c.clip(); lagen(c, 446, 494, 3.6, .5, .8); c.restore();
    mensch(c, 840, 464, 256, herr({ farbe: '#c2b898', umhang: '#8a7f66', blick: -1, arme: 'zeigt', haar: '#2a1d12', schnurr: '#2a1d12' }));
    lagen(c, 540, 576, 5, .3, 1);
    raster(c);
}

// ---------- 4. Poltawa, 1709 ----------
function qualm(c, x, y, r, a = 1) {     // Pulverdampf: Papierweiß mit Umriss und Schraffur
    c.save(); c.globalAlpha = a; c.beginPath(); c.arc(x, y, r, 0, 6.3); c.fillStyle = PA; c.fill(); S(c, TI, 1.1);
    c.save(); c.beginPath(); c.arc(x, y, r, 0, 6.3); c.clip(); schraff(c, x - r, y - r * .1, r * 2, r * 1.2, .5, 2.6, .7, .45); c.restore(); c.restore();
}
function szenePoltava(c, t) {
    papier(c); himmelStich(c, 330, 'p4', .5);
    wolkeS(c, 240 - (t * 3) % 30, 100, 1.5); wolkeS(c, 760 + (t * 2) % 30, 80, 1.2);
    huegelS(c, 338, 22, 5, 'rgba(170,176,140,.34)', t * 2);
    for (let r = 0; r < 2; r++) for (let i = 0; i < 8; i++) {
        const x = 720 + i * 38 + r * 16 + Math.min(t * 2, 30), y = 350 + r * 14;
        mensch(c, x, y, 50, { gewand: 'uniform', farbe: '#9fb2c8', farbe2: '#d8c27a', hose: '#b8b098', kopf: 'dreispitz', kopfFarbe: '#3a342c', arme: 'vor', werkzeug: 'gewehr', blick: -1 }, { dy: Math.sin(t * 3 + i) * .6 });
    }
    const sink = weich(6, 14, t);
    c.save(); c.translate(880, 296); c.rotate(sink * .9); linie(c, [[0, 40], [0, -30]], TI, 1.6); c.fillStyle = '#8fa4c0'; c.fillRect(0, -30, 44, 28); c.strokeStyle = TI; c.lineWidth = 1; c.strokeRect(0, -30, 44, 28); c.fillStyle = '#d8c27a'; c.fillRect(0, -19, 44, 6); c.fillRect(13, -30, 6, 28); c.restore();
    // Russische Linien mit Fahnen, rücken vor; Salven
    const reihen = [[388, 84, 9, 330, 0], [440, 112, 6, 430, 1.3]];
    reihen.forEach(([y, h, n, x0, ph], r) => {
        for (let i = 0; i < n; i++) {
            const x = x0 + i * (940 - x0) / n + t * 4 + r * 14; if (x > 640 + r * 120 && r === 1) continue;
            mensch(c, x, y, h, { gewand: 'uniform', farbe: '#aab59a', farbe2: ROT, hose: '#c8c0a6', kopf: 'dreispitz', kopfFarbe: '#3a342c', arme: 'vor', werkzeug: 'gewehr', blick: 1 }, { dy: Math.abs(Math.sin(t * 2.8 + i * .8)) * -1.8 });
            const p = ((t * .33 + i * .173 + r * .31 + ph) % 1);
            if (p < .3) qualm(c, x + h * .42 + p * 26, y - h * .66 - p * 26, h * (.1 + p * .7), 1 - p / .3);
            if (r === 0 && i % 4 === 1) { const fx = x + h * .1; linie(c, [[fx, y - h * .1], [fx, y - h * 1.75]], TI, 1.8); c.beginPath(); c.moveTo(fx, y - h * 1.75); for (let k = 0; k <= 8; k++) c.lineTo(fx + k * 5.4, y - h * 1.75 + Math.sin(k * .8 - t * 5) * 2.4 + k * .5); for (let k = 8; k >= 0; k--) c.lineTo(fx + k * 5.4, y - h * 1.75 + 19 + Math.sin(k * .8 - t * 5) * 2.4 + k * .5); c.closePath(); c.fillStyle = ROT; c.fill(); S(c, TI, 1); }
        }
    });
    // Geschütz vorn links
    const zp = t % 3.1, rück = zp < .4 ? Math.sin(zp / .4 * 3.14) * 16 : 0;
    c.save(); c.translate(210 - rück, 520); c.scale(1.7, 1.7); c.beginPath(); c.arc(-4, -22, 30, 0, 6.3); c.fillStyle = PA; c.fill(); S(c, TI, 2); c.beginPath(); for (let k = 0; k < 8; k++) { c.moveTo(-4, -22); c.lineTo(-4 + Math.cos(k * .785) * 30, -22 + Math.sin(k * .785) * 30); } S(c, TI, 1.2); c.beginPath(); c.arc(-4, -22, 7, 0, 6.3); c.fillStyle = TI; c.fill();
    form(c, [[-60, -34], [60, -46], [60, -36], [-60, -22]], '#a99a72', 1.4); form(c, [[-30, -72], [150, -60], [152, -42], [-30, -42]], '#6a6254', 1.5); schraffPfad(c, [[-30, -72], [150, -60], [152, -52], [-30, -57]], .3, 2.6, .7, .6); form(c, [[144, -64], [162, -66], [162, -38], [144, -40]], '#5a5246', 1.4); [0, 50, 100].forEach(x => linie(c, [[x, -70 + x * .05], [x, -43]], TI, 2));
    c.restore();
    if (zp < .8) { const f = zp / .8; schein(c, 480 - rück, 470, 90 * (1 - f * .5), '#ffd48a', .85 * (1 - f)); qualm(c, 500 + f * 90, 450 - f * 40, 30 + f * 80, 1 - f * .8); qualm(c, 540 + f * 140, 430 - f * 70, 20 + f * 60, .8 - f * .7); }
    mensch(c, 60, 520, 250, { gewand: 'uniform', farbe: '#aab59a', farbe2: ROT, kopf: 'dreispitz', kopfFarbe: '#3a342c', arme: 'vor', werkzeug: 'stab', blick: 1 });
    mensch(c, 360, 526, 226, { gewand: 'hemd', farbe: '#c9bda0', hose: '#8a7a60', kopf: 'tuch', kopfFarbe: '#a9a58a', arme: 'vor', blick: 1 });
    // Peter zu Pferd, groß
    reiterS(c, 740 + Math.sin(t * .5) * 6, 510, 190, { farbe: '#d2c8aa', lauf: t * 3.4 }, { gewand: 'uniform', farbe: '#aab59a', farbe2: ROT, kopf: 'dreispitz', kopfFarbe: '#3a342c', arme: 'hoch', werkzeug: 'degen', decke: ROT, haar: '#2a1d12', schnurr: '#2a1d12', bart: null });
    lagen(c, 520, 576, 5, .3, 1);
    raster(c);
}

// ---------- 5. Petersburg als Hauptstadt, 1712 – „Fenster nach Europa“ ----------
function fregatteZeichnen(c, l, t = 0, ph = 0) {
    c.save(); c.scale(l, l);
    const w = (px) => px / l, hull = () => { c.beginPath(); c.moveTo(-.5, -.17); c.lineTo(-.5, -.12); c.quadraticCurveTo(-.47, .03, -.2, .045); c.lineTo(.35, .04); c.quadraticCurveTo(.52, .02, .6, -.1); c.lineTo(.3, -.085); c.lineTo(-.1, -.08); c.lineTo(-.34, -.09); c.lineTo(-.34, -.17); c.closePath(); };
    const masten = [[-.26, .5], [.02, .62], [.28, .48]];
    masten.forEach(([mx, mh]) => {
        [0, 1, 2].forEach(k => {
            const top = -.08 - mh * .93 + k * mh * .3, sh = mh * .26, br = (.14 + k * .03) * (mh / .5), bul = .035 * (1 + Math.sin(t * .9 + ph + k) * .2);
            c.beginPath(); c.moveTo(mx - br, top); c.lineTo(mx + br, top); c.quadraticCurveTo(mx + br + bul, top + sh * .5, mx + br * .96, top + sh); c.quadraticCurveTo(mx, top + sh + bul * .9, mx - br * .96, top + sh); c.quadraticCurveTo(mx - br - bul, top + sh * .5, mx - br, top); c.closePath(); c.fillStyle = PA; c.fill();
            c.save(); c.clip(); c.strokeStyle = TI; c.lineWidth = w(.7); c.globalAlpha = .5; c.beginPath(); for (let u = -br; u < br; u += w(3)) { c.moveTo(mx + u, top); c.lineTo(mx + u + .01, top + sh + .05); } c.stroke(); c.restore();
            c.lineWidth = w(1.1); c.strokeStyle = TI; c.stroke(); linie(c, [[mx - br - .02, top], [mx + br + .02, top]], TI, w(1.8));
        });
        linie(c, [[mx, -.08], [mx, -.08 - mh]], TI, w(2));
        c.lineWidth = w(.6); c.strokeStyle = TI; c.beginPath(); [-1, 1].forEach(sd => { for (let k = 0; k < 3; k++) { c.moveTo(mx, -.08 - mh * (.78 - k * .06)); c.lineTo(mx + sd * (.07 + k * .02), -.085); } }); c.stroke();
        c.beginPath(); c.moveTo(mx, -.08 - mh); c.lineTo(mx + (mx < 0 ? -.3 : .32), -.1); c.stroke();
    });
    hull(); c.fillStyle = '#cdbf99'; c.fill(); c.save(); hull(); c.clip(); c.strokeStyle = TI; c.globalAlpha = .55; c.lineWidth = w(.8); c.beginPath(); for (let u = -.55; u < .65; u += w(2.8)) { c.moveTo(u, -.18); c.lineTo(u + .05, .06); } c.stroke(); c.restore();
    hull(); c.strokeStyle = TI; c.lineWidth = w(1.5); c.stroke();
    c.fillStyle = TI; for (let i = 0; i < 8; i++) c.fillRect(-.3 + i * .085, -.065, .028, .018);
    linie(c, [[.6, -.1], [.78, -.2]], TI, w(2)); form2(c, [[.7, -.3], [.78, -.2], [.4, -.2]], PA, w(1));
    c.restore();
}
function fregatteS(c, x, y, l, t, blick = 1, ph = 0) {
    const e = ebene('pyotr-fr' + Math.round(l) + '_' + ph, (g) => { g.translate(l * .55, l * .95); fregatteZeichnen(g, l, 0, ph); }, l * 1.45, l * 1.1);
    c.save(); c.translate(x, y + Math.sin(t * 1.2 + ph) * l * .012); c.rotate(Math.sin(t * .8 + ph) * .012); c.scale(blick, 1);
    c.drawImage(e, -l * .55, -l * .95);
    const fl = Math.sin(t * 5 + ph) * .01 * l; c.beginPath(); c.moveTo(l * .02, -l * .7); c.quadraticCurveTo(l * .07, -l * .69 + fl, l * .12, -l * .7); c.lineTo(l * .12, -l * .675); c.quadraticCurveTo(l * .07, -l * .665 + fl, l * .02, -l * .675); c.closePath(); c.fillStyle = ROT; c.fill();
    c.restore();
}
function form2(c, pts, fill, lw) { pfad(c, pts); c.fillStyle = fill; c.fill(); c.lineWidth = lw; c.strokeStyle = TI; c.stroke(); }
const FENSTER = [110, 44, 804, 408, 290];
function szeneStolitsa(c, t) {
    const [fx, fy, fw, fh, fr] = FENSTER, fen = (g) => { g.beginPath(); g.roundRect(fx, fy, fw, fh, [fr, fr, 0, 0]); };
    c.save(); fen(c); c.clip();
    himmelStich(c, 318, 'p5', .55);
    const sx = 700, sy = 190; c.strokeStyle = TI; c.lineWidth = .9; c.globalAlpha = .5; c.beginPath(); for (let i = 0; i < 30; i++) { const a = i * .2094 + t * .01; c.moveTo(sx + Math.cos(a) * 60, sy + Math.sin(a) * 60); c.lineTo(sx + Math.cos(a) * (170 + (i % 2) * 100), sy + Math.sin(a) * (170 + (i % 2) * 100)); } c.stroke(); c.globalAlpha = 1;
    kreis(c, sx, sy, 48, PA); c.beginPath(); c.arc(sx, sy, 48, 0, 6.3); S(c, TI, 1.6);
    wolkeS(c, 330 - (t * 2.5) % 40, 130, 1.5); wolkeS(c, 520 + (t * 2) % 30, 240, 1.1);
    c.fillStyle = 'rgba(176,160,120,.26)'; c.fillRect(100, 318, 820, 40);
    const uy = 326; form(c, [[240, uy], [240, uy - 22], [470, uy - 22], [470, uy]], '#d9cdae', 1.2); schraff(c, 240, uy - 22, 230, 22, .0, 3, .7, .5);
    [[276, 24], [320, 30], [372, 22], [430, 28]].forEach(([x, h]) => { form(c, [[x - 16, uy - 22], [x - 16, uy - 22 - h], [x, uy - 30 - h], [x + 16, uy - 22 - h], [x + 16, uy - 22]], '#cfc09c', 1.2); });
    form(c, [[346, uy - 22], [346, uy - 62], [372, uy - 62], [372, uy - 22]], '#d9cdae', 1.3); linie(c, [[359, uy - 62], [359, uy - 178]], TI, 1.8); form(c, [[354, uy - 62], [359, uy - 136], [364, uy - 62]], OCKER, 1.2); kreis(c, 359, uy - 182, 3, TI);
    form(c, [[560, uy], [560, uy - 26], [820, uy - 26], [820, uy]], '#d9cdae', 1.2); schraff(c, 560, uy - 26, 260, 26, .0, 3, .7, .55);
    form(c, [[656, uy - 26], [656, uy - 66], [704, uy - 66], [704, uy - 26]], '#cfc09c', 1.3); form(c, [[664, uy - 66], [680, uy - 116], [696, uy - 66]], OCKER, 1.2); linie(c, [[680, uy - 116], [680, uy - 156]], TI, 1.5);
    [580, 620, 740, 780].forEach(x => { c.fillStyle = TI; c.fillRect(x, uy - 18, 8, 10); });
    wasserS(c, 334, 460, t, { alpha: .6, amp: 2, tempo: 9, abst: 6 });
    fregatteS(c, 500 - weich(0, 22, t) * 70, 416, 350, t, -1, 0); fregatteS(c, 790 - weich(0, 25, t) * 40, 372, 190, t, -1, 2);
    [[220, 366], [850, 404]].forEach(([x, y], i) => { c.save(); c.translate(x, y + Math.sin(t * 1.4 + i)); form(c, [[-16, -5], [-12, 3], [14, 3], [20, -7]], '#b9ab88', 1); linie(c, [[0, -4], [0, -26]], TI, 1); form(c, [[0, -25], [14, -8], [0, -8]], PA, .9); c.restore(); });
    c.restore();
    c.drawImage(ebene('pyotr-rahmen5', (e) => {
        e.save(); e.beginPath(); e.rect(0, 0, B, H); e.roundRect(fx, fy, fw, fh, [fr, fr, 0, 0]); e.clip('evenodd');
        e.fillStyle = '#d7cbab'; e.fillRect(0, 0, B, H);
        e.strokeStyle = TI; e.lineWidth = .9; e.beginPath(); for (let y = 0; y < H; y += 46) { e.moveTo(0, y); e.lineTo(B, y); for (let x = ((y / 46) % 2) * 60; x < B; x += 120) { e.moveTo(x, y); e.lineTo(x, y + 46); } } e.stroke();
        schraff(e, 0, 0, B, H, .55, 3.6, .8, .26); e.restore();
        fen(e); S(e, TI, 3.2); e.beginPath(); e.roundRect(fx - 20, fy - 18, fw + 40, fh + 40, [fr + 20, fr + 20, 0, 0]); S(e, TI, 1.4);
        form(e, [[492, 6], [532, 6], [542, 66], [482, 66]], '#cfc09c', 1.8); schraffPfad(e, [[492, 6], [532, 6], [542, 66], [512, 66]], .3, 2.6, .8, .5);
        form(e, [[70, 452], [954, 452], [980, 482], [44, 482]], '#d9cdae', 2); schraff(e, 44, 452, 936, 30, .0, 3.4, .8, .45);
    }), 0, 0);
    c.save(); c.translate(272, 452); linie(c, [[-24, 0], [0, -20], [24, 0]], TI, 2.4); kreis(c, 0, -60, 40, '#d8cdae'); c.beginPath(); c.arc(0, -60, 40, 0, 6.3); S(c, TI, 1.8);
    c.save(); c.beginPath(); c.arc(0, -60, 40, 0, 6.3); c.clip(); c.beginPath(); [-.5, 0, .5].forEach(k => { c.ellipse(0, -60, 40 * Math.abs(Math.cos(t * .3 + k * 2)), 40, 0, 0, 6.3); }); for (let k = -2; k <= 2; k++) { c.moveTo(-40, -60 + k * 15); c.quadraticCurveTo(0, -60 + k * 17, 40, -60 + k * 15); } S(c, TI, .8); c.beginPath(); c.arc(8, -70, 18, 0, 6.3); c.fillStyle = 'rgba(143,169,184,.4)'; c.fill(); c.restore(); c.restore();
    [[1, fx], [-1, fx + fw]].forEach(([sg, x0], i) => {
        c.save(); c.translate(x0, 0); const sw = Math.sin(t * .7 + i) * 3;
        c.beginPath(); c.moveTo(0, 0); c.lineTo(sg * 118, 0); c.bezierCurveTo(sg * 118 + sw, 150, sg * 70, 300, sg * 104 + sw, 456); c.lineTo(sg * 14, 456); c.bezierCurveTo(sg * -10, 300, sg * 24 + sw, 150, 0, 0); c.closePath();
        c.fillStyle = '#c98f7e'; c.fill(); c.save(); c.clip(); c.strokeStyle = TI; c.lineWidth = .9; c.globalAlpha = .55; c.beginPath(); for (let k = 0; k < 9; k++) { c.moveTo(sg * (k * 13 + sw * .2), 0); c.bezierCurveTo(sg * (k * 13 + 16), 150, sg * (k * 10 + 16), 300, sg * (k * 11 + 14 + sw), 460); } c.stroke(); c.restore(); S(c, TI, 1.8); c.restore();
    });
    c.beginPath(); c.moveTo(fx, 0); c.quadraticCurveTo(512, 96 + Math.sin(t * .7) * 3, fx + fw, 0); c.closePath(); c.fillStyle = '#c98f7e'; c.fill(); S(c, TI, 1.6);
    raster(c);
}

// ---------- 6. Kaiser, 1721 ----------
function adler(c, x, y, s) {
    c.save(); c.translate(x, y); c.scale(s, s); c.lineJoin = 'round'; const w = 1.6 / s;
    [-1, 1].forEach(sd => {
        for (let i = 0; i < 7; i++) { const a = -.5 - i * .17; c.beginPath(); c.moveTo(sd * 12, -6); c.quadraticCurveTo(sd * (40 + i * 6), -28 - i * 7, sd * (60 - i * 3), -34 + i * 11 + 8); c.quadraticCurveTo(sd * (40 + i * 3), -4 + i * 6, sd * 12, 4 + i * 2); c.closePath(); c.fillStyle = i % 2 ? '#e2c47a' : '#d6b46a'; c.fill(); c.lineWidth = w; c.strokeStyle = TI; c.stroke(); }
        c.beginPath(); c.ellipse(sd * 14, -38, 8, 10, 0, 0, 6.3); c.fillStyle = '#e2c47a'; c.fill(); c.stroke(); c.beginPath(); c.moveTo(sd * 20, -40); c.lineTo(sd * 32, -37); c.lineTo(sd * 20, -34); c.closePath(); c.fillStyle = TI; c.fill();
    });
    c.beginPath(); c.moveTo(-14, -20); c.quadraticCurveTo(0, -30, 14, -20); c.lineTo(11, 30); c.lineTo(-11, 30); c.closePath(); c.fillStyle = '#e2c47a'; c.fill(); c.lineWidth = w; c.stroke();
    c.beginPath(); c.moveTo(-16, 30); c.lineTo(-22, 52); c.lineTo(0, 44); c.lineTo(22, 52); c.lineTo(16, 30); c.closePath(); c.fillStyle = '#d6b46a'; c.fill(); c.stroke();
    c.beginPath(); c.moveTo(-14, -52); c.lineTo(-10, -66); c.lineTo(-4, -58); c.lineTo(0, -70); c.lineTo(4, -58); c.lineTo(10, -66); c.lineTo(14, -52); c.closePath(); c.fillStyle = '#e2c47a'; c.fill(); c.stroke();
    c.restore();
}
function feuerwerk(c, x, y, r, f) {     // f 0…1: Strahlen laufen aus
    if (f <= 0 || f >= 1) return;
    const a = 1 - f * f, l = r * (1 - Math.pow(1 - f, 2.2));
    c.save(); c.globalAlpha = a; c.strokeStyle = PA; c.lineWidth = 2.4; c.beginPath();
    for (let i = 0; i < 26; i++) { const an = i * .2417 + x; c.moveTo(x + Math.cos(an) * l * .35, y + Math.sin(an) * l * .35); c.lineTo(x + Math.cos(an) * l, y + Math.sin(an) * l + f * f * 26); }
    c.stroke(); c.fillStyle = '#e8c27a'; for (let i = 0; i < 26; i++) { const an = i * .2417 + x; c.beginPath(); c.arc(x + Math.cos(an) * l, y + Math.sin(an) * l + f * f * 26, 2.2, 0, 6.3); c.fill(); } c.restore();
}
function szeneImperator(c, t) {
    papier(c); himmelStich(c, 380, 'p6', 1.1);
    const dk = c.createLinearGradient(0, 0, 0, 380); dk.addColorStop(0, 'rgba(30,22,16,.5)'); dk.addColorStop(1, 'rgba(30,22,16,.12)'); c.fillStyle = dk; c.fillRect(0, 0, B, 380);
    [[160, 190, 0], [860, 150, 1.1], [330, 110, 2.3], [700, 100, 3.4], [512, 80, 4.4], [70, 80, 1.7], [960, 230, 5.2]].forEach(([x, y, ph]) => { const f = ((t * .42 + ph / 4.8) % 1); feuerwerk(c, x, y, 84 + (ph % 2) * 30, f * 1.2 - .1); });
    c.fillStyle = TI; c.globalAlpha = .9; c.fillRect(0, 352, B, 40); c.beginPath(); c.moveTo(60, 352); c.lineTo(72, 292); c.lineTo(84, 352); c.moveTo(740, 352); c.lineTo(740, 316); c.lineTo(752, 316); c.lineTo(752, 352); c.moveTo(930, 352); c.lineTo(942, 282); c.lineTo(954, 352); c.fill(); c.fillRect(110, 330, 110, 24); c.fillRect(140, 312, 28, 20); c.globalAlpha = 1;
    form(c, [[250, 470], [774, 470], [774, 448], [250, 448]], '#d2c5a2', 1.8); form(c, [[300, 448], [724, 448], [724, 428], [300, 428]], '#d9cdae', 1.8); schraff(c, 250, 428, 524, 42, .0, 3.4, .8, .4);
    [[340], [684]].forEach(([x]) => { form(c, [[x - 12, 430], [x - 12, 50], [x + 12, 50], [x + 12, 430]], '#c6b88e', 1.8); schraff(c, x + 2, 50, 10, 380, .0, 3, .8, .6); });
    form(c, [[310, 50], [714, 50], [714, 76], [310, 76]], '#c98f7e', 1.8);
    c.beginPath(); c.moveTo(310, 76); for (let x = 310; x <= 714; x += 50.5) c.quadraticCurveTo(x + 25, 106 + Math.sin(t + x) * 2, x + 50.5, 76); c.fillStyle = '#c98f7e'; c.fill(); S(c, TI, 1.6);
    c.save(); c.beginPath(); c.rect(310, 50, 404, 60); c.clip(); schraff(c, 310, 50, 404, 60, .0, 3.6, .8, .45); c.restore();
    c.beginPath(); c.arc(512, 126, 46, 0, 6.3); c.fillStyle = 'rgba(176,71,58,.55)'; c.fill(); S(c, TI, 2); c.beginPath(); c.arc(512, 126, 40, 0, 6.3); S(c, TI, .9);
    schein(c, 512, 126, 120, '#ffe2a0', .2 + .04 * Math.sin(t * 3));
    adler(c, 512, 136, .58);
    mensch(c, 512, 492, 292, herr({ gewand: 'mantel', farbe: '#b0462e', farbe2: '#e8e0cc', umhang: '#d6c9a8', kopf: null, blick: 1, arme: 'vor', werkzeug: 'stab', haar: '#2a1d12', schnurr: '#2a1d12' }));
    c.save(); c.translate(512, 492 - 292 * .925); c.strokeStyle = TI; c.lineWidth = 1; for (let i = 0; i < 11; i++) { const a = 2.9 + i * .3, lx = Math.cos(a) * 20, ly = Math.sin(a) * 12 + 3; c.beginPath(); c.ellipse(lx, ly - 4, 7, 3, a + 1.6, 0, 6.3); c.fillStyle = '#9db08a'; c.fill(); c.stroke(); } c.restore();
    const bow = weich(1, 4, t) * .3 * (1 - weich(14, 17, t) * .6);
    for (let i = 0; i < 3; i++) {
        const f = ['#c9bda0', '#9fb2bd', '#c88a78'][i], sp = i * 84;
        mensch(c, 150 + sp, 530 + (i % 2) * 10, 270, herr({ farbe: f, farbe2: '#d8c27a', blick: 1, arme: 'gefaltet' }), { beuge: bow });
        mensch(c, 874 - sp, 530 + (i % 2) * 10, 270, herr({ farbe: ['#9fb2bd', '#c88a78', '#c9bda0'][i], farbe2: '#d8c27a', blick: -1, arme: 'gefaltet' }), { beuge: bow });
    }
    [[44, 0], [980, 1.6]].forEach(([x, ph]) => { const f = ((t * .5 + ph) % 1); for (let i = 0; i < 5; i++) { const g = klemm(f * 1.5 - i * .12, 0, 1); if (g > 0 && g < 1) qualm(c, x + Math.sin(i + ph) * 16 * g, 440 - g * 190 - i * 8, 18 + g * 34, 1 - g); } });
    raster(c);
}

export default {
    id: 'pyotr',
    plakat: { szene: 'peterburg', t: 4 },
    szenen: { gollandiya: szeneHolland, borody: szeneBorody, peterburg: szenePeterburg, poltava: szenePoltava, stolitsa: szeneStolitsa, imperator: szeneImperator },
};
