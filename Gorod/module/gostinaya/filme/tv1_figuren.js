// Gemeinsame Figuren für die Sendungen pogoda, novosti, reklama (Agent TV1): Büste mit Gesicht, Mimik, Blinzeln, Sprechmund.
// (x, y) = Kopfmitte, s = halbe Kopfhöhe in Punkten. Schultern und Rumpf laufen nach unten aus dem Bild.
import { lerp, misch, dunkler, heller, mitAlpha, klemm, linie, kreis } from './pinsel.js';

const PI = Math.PI;

// Sprechbewegung: 0 … 1 (Mundöffnung); aus = Mund still
export const sprechen = (t, aus = false, phase = 0) => aus ? 0 : klemm(Math.abs(Math.sin(t * 9.3 + phase)) * (0.45 + 0.55 * Math.sin(t * 2.6 + phase * 2 + 1)) * 1.15);
// Spricht gerade diese Person? (szene fehlt im Prüfwerkzeug: dann nein)
const ohne = (t) => String(t).replace(/\u0301/g, '');
export const spricht = (szene, name) => !!(szene && szene.wer && (ohne(szene.wer.ru) === ohne(name) || szene.wer.de === name));

// o: t, frau, haut, haar, frisur 'kurz'|'seite'|'lang'|'bob'|'dutt'|'glatze'|'locken', kleid, hemd, krawatte, schal, brille, bart, mund 0…1,
//    laune −1…1, brauen −1…1, blick −1…1, neigung (rad), phase, augen (Farbe), wangen, ohrring, schultern (Faktor), ohneKoerper
export function buste(c, x, y, s, o = {}) {
    const t = o.t || 0, ph = o.phase || 0, haut = o.haut || '#f1c9a6', haar = o.haar || '#3b2a20', kleid = o.kleid || '#27406e';
    const frisur = o.frisur || (o.frau ? 'lang' : 'kurz'), mund = o.mund || 0, laune = o.laune ?? 0.4, br = o.brauen || 0, blick = o.blick || 0;
    const sw = o.schultern || 1;
    const blinz = o.zu || ((t + ph * 1.7) % 4.3) < 0.14 ? 0.12 : 1;
    const nick = Math.sin(t * 1.1 + ph) * 0.012 + (o.neigung || 0) + (mund > 0.2 ? Math.sin(t * 5 + ph) * 0.006 : 0);
    c.save();
    c.translate(x, y + Math.sin(t * 1.3 + ph) * s * 0.012);
    // ---- Haar hinten
    if (frisur === 'lang' || frisur === 'locken') {
        c.beginPath(); c.moveTo(-0.86 * s, -0.3 * s); c.bezierCurveTo(-1.1 * s, -1.2 * s, 1.1 * s, -1.2 * s, 0.86 * s, -0.3 * s);
        c.lineTo(1.0 * s, 1.55 * s); c.quadraticCurveTo(0, 1.75 * s, -1.0 * s, 1.55 * s); c.closePath(); c.fillStyle = dunkler(haar, 0.18); c.fill();
    }
    if (frisur === 'bob') {
        c.beginPath(); c.moveTo(-0.86 * s, -0.3 * s); c.bezierCurveTo(-1.1 * s, -1.2 * s, 1.1 * s, -1.2 * s, 0.86 * s, -0.3 * s);
        c.lineTo(0.95 * s, 0.75 * s); c.quadraticCurveTo(0, 0.95 * s, -0.95 * s, 0.75 * s); c.closePath(); c.fillStyle = dunkler(haar, 0.18); c.fill();
    }
    if (frisur === 'dutt') { kreis(c, 0, -1.12 * s, 0.34 * s, dunkler(haar, 0.1)); }
    // ---- Körper
    if (!o.ohneKoerper) {
        c.save(); c.rotate(-nick * 0.5);
        c.beginPath(); c.moveTo(-0.62 * s, 1.1 * s); c.bezierCurveTo(-1.3 * s, 1.16 * s, -1.75 * s * sw, 1.3 * s, -2.0 * s * sw, 2.0 * s);
        c.lineTo(-2.05 * s * sw, 8 * s); c.lineTo(2.05 * s * sw, 8 * s); c.lineTo(2.0 * s * sw, 2.0 * s); c.bezierCurveTo(1.75 * s * sw, 1.3 * s, 1.3 * s, 1.16 * s, 0.62 * s, 1.1 * s); c.closePath();
        const gk = c.createLinearGradient(-2 * s, 0, 2 * s, 0); gk.addColorStop(0, dunkler(kleid, 0.2)); gk.addColorStop(0.5, kleid); gk.addColorStop(1, dunkler(kleid, 0.28));
        c.fillStyle = gk; c.fill();
        // Ärmel andeuten: dunkle Nähte unter den Schultern, Schulterglanz
        c.strokeStyle = 'rgba(0,0,0,.2)'; c.lineWidth = 0.07 * s; [-1, 1].forEach(d => { c.beginPath(); c.moveTo(d * 1.62 * s * sw, 2.05 * s); c.lineTo(d * 1.7 * s * sw, 8 * s); c.stroke(); });
        c.strokeStyle = 'rgba(255,255,255,.12)'; c.lineWidth = 0.1 * s; [-1, 1].forEach(d => { c.beginPath(); c.moveTo(d * 0.9 * s, 1.2 * s); c.quadraticCurveTo(d * 1.6 * s * sw, 1.3 * s, d * 1.9 * s * sw, 1.95 * s); c.stroke(); });
        // Hals
        c.fillStyle = dunkler(haut, 0.1); c.fillRect(-0.3 * s, 0.55 * s, 0.6 * s, 0.75 * s);
        c.fillStyle = mitAlpha('#000000', 0.12); c.beginPath(); c.ellipse(0, 0.82 * s, 0.34 * s, 0.22 * s, 0, 0, PI); c.fill();
        if (o.frau) {      // Ausschnitt
            c.beginPath(); c.moveTo(-0.5 * s, 1.15 * s); c.quadraticCurveTo(0, 1.9 * s, 0.5 * s, 1.15 * s); c.closePath(); c.fillStyle = dunkler(haut, 0.06); c.fill();
            if (o.schal) { linie(c, [[-0.5 * s, 1.18 * s], [-0.2 * s, 1.5 * s], [0.25 * s, 1.5 * s], [0.5 * s, 1.18 * s]], o.schal, 0.2 * s); }
            if (o.kette) { c.beginPath(); c.arc(0, 1.12 * s, 0.34 * s, 0.1, PI - 0.1); c.strokeStyle = o.kette; c.lineWidth = 0.05 * s; c.stroke(); kreis(c, 0, 1.46 * s, 0.07 * s, o.kette); }
        } else {            // Hemd, Krawatte, Revers
            c.beginPath(); c.moveTo(-0.55 * s, 1.15 * s); c.lineTo(0, 2.1 * s); c.lineTo(0.55 * s, 1.15 * s); c.closePath(); c.fillStyle = o.hemd || '#f4f1ea'; c.fill();
            c.beginPath(); c.moveTo(-0.52 * s, 1.14 * s); c.lineTo(-0.9 * s, 2.5 * s); c.lineTo(-0.1 * s, 2.0 * s); c.lineTo(-0.02 * s, 1.5 * s); c.closePath(); c.fillStyle = dunkler(kleid, 0.15); c.fill();
            c.beginPath(); c.moveTo(0.52 * s, 1.14 * s); c.lineTo(0.9 * s, 2.5 * s); c.lineTo(0.1 * s, 2.0 * s); c.lineTo(0.02 * s, 1.5 * s); c.closePath(); c.fillStyle = dunkler(kleid, 0.1); c.fill();
            if (o.krawatte) { c.beginPath(); c.moveTo(-0.1 * s, 1.18 * s); c.lineTo(0.1 * s, 1.18 * s); c.lineTo(0.15 * s, 2.5 * s); c.lineTo(0, 2.7 * s); c.lineTo(-0.15 * s, 2.5 * s); c.closePath(); c.fillStyle = o.krawatte; c.fill(); }
        }
        c.restore();
    }
    c.rotate(nick);
    // ---- Kopf
    const gh = c.createRadialGradient(-0.25 * s, -0.35 * s, 0.1 * s, 0, 0, 1.15 * s);
    gh.addColorStop(0, heller(haut, 0.12)); gh.addColorStop(0.7, haut); gh.addColorStop(1, dunkler(haut, 0.14));
    // Ohren
    [-1, 1].forEach(d => { c.beginPath(); c.ellipse(d * 0.8 * s, 0.1 * s, 0.12 * s, 0.2 * s, 0, 0, 2 * PI); c.fillStyle = dunkler(haut, 0.06); c.fill(); });
    if (o.ohrring) [-1, 1].forEach(d => kreis(c, d * 0.8 * s, 0.34 * s, 0.05 * s, o.ohrring));
    c.beginPath(); c.ellipse(0, 0, 0.8 * s, 1.0 * s, 0, 0, 2 * PI); c.fillStyle = gh; c.fill();
    // Kinn leicht spitzer
    c.beginPath(); c.moveTo(-0.62 * s, 0.55 * s); c.quadraticCurveTo(0, 1.22 * s, 0.62 * s, 0.55 * s); c.quadraticCurveTo(0, 0.8 * s, -0.62 * s, 0.55 * s); c.fillStyle = haut; c.fill();
    // Wangen
    if (o.wangen !== false) { const w = (o.frau ? 0.2 : 0.1) + Math.max(0, laune) * 0.08; [-1, 1].forEach(d => { const g = c.createRadialGradient(d * 0.46 * s, 0.3 * s, 0, d * 0.46 * s, 0.3 * s, 0.26 * s); g.addColorStop(0, mitAlpha('#e0685a', w)); g.addColorStop(1, mitAlpha('#e0685a', 0)); c.fillStyle = g; c.fillRect(d * 0.46 * s - 0.3 * s, 0, 0.6 * s, 0.6 * s); }); }
    // Augen
    [-1, 1].forEach(d => {
        const ex = d * 0.33 * s, ey = -0.04 * s, rx = 0.17 * s, ry = 0.105 * s * blinz;
        c.beginPath(); c.ellipse(ex, ey, rx, Math.max(0.012 * s, ry), 0, 0, 2 * PI); c.fillStyle = '#fffefa'; c.fill();
        if (blinz > 0.5) {
            c.save(); c.beginPath(); c.ellipse(ex, ey, rx, ry, 0, 0, 2 * PI); c.clip();
            kreis(c, ex + blick * 0.06 * s, ey + 0.005 * s, 0.085 * s, o.augen || '#5b4128'); kreis(c, ex + blick * 0.06 * s, ey + 0.005 * s, 0.042 * s, '#14100d');
            kreis(c, ex + blick * 0.06 * s - 0.03 * s, ey - 0.03 * s, 0.022 * s, '#ffffff'); c.restore();
        }
        c.beginPath(); c.ellipse(ex, ey, rx, Math.max(0.012 * s, ry), 0, PI, 2 * PI); c.strokeStyle = o.frau ? '#2a1c17' : dunkler(haar, 0.4); c.lineWidth = (o.frau ? 0.05 : 0.036) * s; c.stroke();
        if (o.frau) { linie(c, [[ex + d * rx, ey - 0.01 * s], [ex + d * (rx + 0.06 * s), ey - 0.06 * s]], '#2a1c17', 0.03 * s); }
        // Braue
        const by = -0.3 * s - br * 0.1 * s - (d * br * 0.02 * s);
        linie(c, [[ex - 0.2 * s, by + 0.04 * s + (laune < -0.3 ? -d * -0.04 * s : 0)], [ex, by - 0.03 * s], [ex + 0.2 * s, by + 0.03 * s - (br > 0.3 ? 0.03 * s : 0)]], dunkler(haar, o.frau ? 0.05 : 0), (o.frau ? 0.05 : 0.07) * s);
    });
    // Nase
    linie(c, [[0.02 * s, -0.02 * s], [0.07 * s, 0.26 * s], [-0.02 * s, 0.33 * s]], dunkler(haut, 0.2), 0.04 * s);
    c.beginPath(); c.ellipse(0.02 * s, 0.35 * s, 0.1 * s, 0.05 * s, 0, 0, PI); c.fillStyle = mitAlpha('#5a2a20', 0.18); c.fill();
    // Mund
    const my = 0.6 * s, mw = (0.26 + Math.max(0, laune) * 0.06) * s, lippe = o.frau ? '#c43f4e' : '#b6665a';
    if (mund > 0.04) {
        const oh = mund * 0.2 * s + 0.02 * s;
        c.beginPath(); c.moveTo(-mw, my); c.quadraticCurveTo(0, my - 0.02 * s, mw, my); c.quadraticCurveTo(0, my + oh * 2.1, -mw, my); c.closePath(); c.fillStyle = '#4a1517'; c.fill();
        c.save(); c.clip(); c.fillStyle = '#f7f2ea'; c.fillRect(-mw, my - 0.02 * s, 2 * mw, 0.07 * s * Math.min(1, mund * 2)); c.fillStyle = '#c4585f'; c.beginPath(); c.ellipse(0, my + oh * 1.6, 0.16 * s, oh * 0.7, 0, 0, 2 * PI); c.fill(); c.restore();
        linie(c, [[-mw, my], [0, my - 0.025 * s], [mw, my]], lippe, 0.045 * s); linie(c, [[-mw * 0.9, my + 0.02 * s], [0, my + oh * 2.2], [mw * 0.9, my + 0.02 * s]], lippe, 0.05 * s);
    } else {
        linie(c, [[-mw, my - laune * 0.06 * s], [0, my + 0.03 * s + laune * 0.04 * s], [mw, my - laune * 0.06 * s]], lippe, 0.06 * s);
    }
    if (o.bart) { c.beginPath(); c.moveTo(-0.6 * s, 0.35 * s); c.quadraticCurveTo(-0.55 * s, 1.05 * s, 0, 1.12 * s); c.quadraticCurveTo(0.55 * s, 1.05 * s, 0.6 * s, 0.35 * s); c.quadraticCurveTo(0.3 * s, 0.7 * s, 0, 0.66 * s); c.quadraticCurveTo(-0.3 * s, 0.7 * s, -0.6 * s, 0.35 * s); c.fillStyle = o.bart; c.fill(); }
    // ---- Haar vorn
    if (frisur !== 'glatze') {
        c.beginPath(); c.moveTo(-0.82 * s, -0.12 * s);
        c.bezierCurveTo(-1.0 * s, -1.4 * s, 1.0 * s, -1.6 * s, 0.84 * s, -0.12 * s);
        if (frisur === 'seite') { c.quadraticCurveTo(0.7 * s, -0.55 * s, 0.25 * s, -0.66 * s); c.quadraticCurveTo(-0.4 * s, -0.5 * s, -0.82 * s, -0.12 * s); }
        else if (frisur === 'kurz') { c.quadraticCurveTo(0.6 * s, -0.55 * s, 0.1 * s, -0.62 * s); c.quadraticCurveTo(-0.45 * s, -0.55 * s, -0.82 * s, -0.12 * s); }
        else { c.quadraticCurveTo(0.7 * s, -0.5 * s, 0.2 * s, -0.6 * s); c.quadraticCurveTo(-0.3 * s, -0.7 * s, -0.82 * s, -0.12 * s); }
        c.closePath(); c.fillStyle = haar; c.fill();
        c.beginPath(); c.ellipse(-0.2 * s, -0.86 * s, 0.4 * s, 0.09 * s, -0.25, 0, 2 * PI); c.fillStyle = mitAlpha('#ffffff', 0.1); c.fill();
        if (frisur === 'lang' || frisur === 'locken' || frisur === 'bob') [-1, 1].forEach(d => {
            c.beginPath(); c.moveTo(d * 0.8 * s, -0.25 * s); c.quadraticCurveTo(d * 0.95 * s, 0.4 * s, d * 0.98 * s, (frisur === 'bob' ? 0.78 : 1.45) * s);
            c.lineTo(d * 0.74 * s, (frisur === 'bob' ? 0.8 : 1.4) * s); c.quadraticCurveTo(d * 0.8 * s, 0.4 * s, d * 0.66 * s, -0.1 * s); c.closePath(); c.fillStyle = haar; c.fill();
        });
    } else { c.beginPath(); c.ellipse(-0.2 * s, -0.7 * s, 0.3 * s, 0.14 * s, -0.4, 0, 2 * PI); c.fillStyle = mitAlpha('#ffffff', 0.25); c.fill(); }
    // Brille
    if (o.brille) {
        [-1, 1].forEach(d => { c.beginPath(); c.roundRect(d * 0.33 * s - 0.25 * s, -0.17 * s, 0.5 * s, 0.34 * s, 0.09 * s); c.strokeStyle = o.brille; c.lineWidth = 0.05 * s; c.stroke(); });
        linie(c, [[-0.08 * s, -0.04 * s], [0.08 * s, -0.04 * s]], o.brille, 0.04 * s);
    }
    c.restore();
}

// Arm mit Ellbogen: Schulter (x0, y0) → Hand (x1, y1); knick = Ausbeulung des Ellbogens in Punkten
export function arm(c, x0, y0, x1, y1, breite, farbe, haut = '#f1c9a6', knick = 30, zeigt = false) {
    const mx = (x0 + x1) / 2, my = (y0 + y1) / 2, dx = x1 - x0, dy = y1 - y0, l = Math.hypot(dx, dy) || 1;
    const ex = mx + (dy / l) * knick, ey = my - (dx / l) * knick;
    linie(c, [[x0, y0], [ex, ey], [x1, y1]], farbe, breite);
    kreis(c, x1, y1, breite * 0.55, haut);
    if (zeigt) { const a = Math.atan2(y1 - ey, x1 - ex); linie(c, [[x1, y1], [x1 + Math.cos(a) * breite * 0.9, y1 + Math.sin(a) * breite * 0.9]], haut, breite * 0.28); }
}
