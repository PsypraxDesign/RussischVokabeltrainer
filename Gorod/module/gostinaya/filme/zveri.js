// Sendung „Жизнь леса“ (Ein Jahr im russischen Wald) – Stil: große Naturdokumentation. Malerische Landschaften mit
// Gegenlicht, Nebel und Parallaxe; Tiere aus weichen Fellkörpern (Ellipsen-Ketten mit Randlicht, Haarsaum und
// echtem Schrittzyklus). Szenen mit gleichem Bild (bild:) laufen mit durchgehender Zeit weiter.
import { B, H, ebene, zufall, weich, rampe, lerp, klemm, misch, dunkler, heller, mitAlpha, verlauf, schein, kreis, linie, vieleck, kamera, schrift, vignette, korn, himmel, schnee, sterne } from './pinsel.js';

const PI = Math.PI, PI2 = Math.PI * 2, SN = Math.sin, CS = Math.cos;
const hash = (n) => { const s = Math.sin(n * 12.9898 + 78.233) * 43758.5453; return s - Math.floor(s); };

// ---------------- Fellkörper ----------------
// teile: [[x, y, rx, ry, drehung?], …] – die Vereinigung aller Ellipsen ist der Körper
function pfad(c, teile, ox = 0, oy = 0) {
    c.beginPath();
    for (const [x, y, rx, ry, r = 0] of teile) { c.moveTo(x + ox + rx * CS(r), y + oy + rx * SN(r)); c.ellipse(x + ox, y + oy, rx, ry, r, 0, PI2); }
}
// f: oben, unten (Verlauf y0…y1), schatten, licht (Randlicht), haar (Haarsaum), sx/sy (Richtung zur Lichtquelle), sh (Schattentiefe),
//    innen {n, box:[x0,y0,x1,y1], dunkel, hell}, nach(c) (Malen im Körper), haarLaenge, abstand
function pelz(c, teile, f) {
    const y0 = f.y0 ?? -150, y1 = f.y1 ?? 0, sh = f.sh ?? 6;
    if (f.leicht) { pfad(c, teile); c.fillStyle = verlauf(c, 0, y0, 0, y1, [[0, f.oben], [1, f.unten]]); c.fill(); }
    else { pfad(c, teile); c.fillStyle = f.schatten; c.fill(); }
    if (!f.leicht) { c.save(); pfad(c, teile); c.clip();
    pfad(c, teile, 0, -sh); c.fillStyle = verlauf(c, 0, y0, 0, y1, [[0, f.oben], [1, f.unten]]); c.fill(); }
    if (f.innen && !f.leicht) {
        const { n, box: [bx0, by0, bx1, by1], dunkel, hell } = f.innen, a = f.innen.winkel ?? 0.25, l = f.innen.laenge ?? 9;
        const d = [], h = [];
        for (let i = 0; i < n; i++) {
            const x = lerp(bx0, bx1, hash(i * 3.1 + (f.saat || 0))), y = lerp(by0, by1, hash(i * 5.7 + 1 + (f.saat || 0))), w = a + (hash(i * 2.3) - 0.5) * 0.6;
            ((i % 3) ? d : h).push([x, y, x + CS(w) * l, y + SN(w) * l]);
        }
        c.lineWidth = f.innen.dick ?? 1.1; c.lineCap = 'round';
        c.globalAlpha = f.innen.alpha ?? 0.3; c.strokeStyle = dunkel || f.schatten; c.beginPath(); d.forEach(([a1, b1, a2, b2]) => { c.moveTo(a1, b1); c.lineTo(a2, b2); }); c.stroke();
        c.globalAlpha = (f.innen.alpha ?? 0.3) * 0.75; c.strokeStyle = hell || f.licht; c.beginPath(); h.forEach(([a1, b1, a2, b2]) => { c.moveTo(a1, b1); c.lineTo(a2, b2); }); c.stroke();
        c.globalAlpha = 1;
    }
    if (f.nach && !f.leicht) f.nach(c);
    if (!f.leicht) c.restore();
    // Haarsaum: kurze Striche am Rand (oben im Licht heller)
    const sx = f.sx ?? 0, sy = f.sy ?? -1, hl = f.haarLaenge ?? 4, ab = f.abstand ?? 3.6;
    const hellS = [], dunkelS = [];
    for (let i = 0; i < teile.length; i++) {
        const [x, y, rx, ry, r = 0] = teile[i], cr = CS(r), sr = SN(r);
        const n = Math.max(6, Math.round(PI2 * Math.sqrt((rx * rx + ry * ry) / 2) / ab / 3) * 3);
        for (let k = 0; k < n; k++) {
            const a = (k + hash(i * 17.3 + k) * 0.8) / n * PI2, ca = CS(a), sa = SN(a);
            const px = x + rx * ca * cr - ry * sa * sr, py = y + rx * ca * sr + ry * sa * cr;
            if (f.hMin !== undefined && py < f.hMin) continue;
            let inn = false;
            for (let j = 0; j < teile.length && !inn; j++) {
                if (j === i) continue;
                const [x2, y2, rx2, ry2, r2 = 0] = teile[j], dx = px - x2, dy = py - y2, c2 = CS(r2), s2 = SN(r2), u = dx * c2 + dy * s2, v = -dx * s2 + dy * c2;
                if ((u / rx2) * (u / rx2) + (v / ry2) * (v / ry2) < 0.9) inn = true;
            }
            if (inn) continue;
            let nx = ca / rx * cr - sa / ry * sr, ny = ca / rx * sr + sa / ry * cr; const nl = Math.hypot(nx, ny) || 1; nx /= nl; ny /= nl;
            const L = hl * (0.55 + hash(i * 7.1 + k * 1.3) * 0.95), sw = (hash(k * 3.9 + i) - 0.5) * 0.9;
            const ex = px + nx * L - ny * sw * L * 0.6 + (f.fx ?? 0) * L * 0.8, ey = py + ny * L + nx * sw * L * 0.6 + (f.fy ?? 0) * L * 0.8;
            ((nx * sx + ny * sy) > 0.42 ? hellS : dunkelS).push([px - nx * 1.5, py - ny * 1.5, ex, ey]);
        }
    }
    c.lineCap = 'round';
    c.lineWidth = f.haarDick ?? 1.25; c.strokeStyle = f.haar; c.globalAlpha = 0.8; c.beginPath(); dunkelS.forEach(([a1, b1, a2, b2]) => { c.moveTo(a1, b1); c.lineTo(a2, b2); }); c.stroke();
    c.lineWidth = f.haarDick ?? 1.25; c.strokeStyle = f.licht; c.globalAlpha = 0.75; c.beginPath(); hellS.forEach(([a1, b1, a2, b2]) => { c.moveTo(a1, b1); c.lineTo(a2, b2); }); c.stroke();
    c.globalAlpha = 1;
}
// Knochenkette aus Kreisen (Bein, Hals, Schwanz): von (x0,y0,r0) nach (x1,y1,r1)
function kette(teile, x0, y0, r0, x1, y1, r1) {
    const d = Math.hypot(x1 - x0, y1 - y0), w = Math.atan2(y1 - y0, x1 - x0), n = Math.max(1, Math.ceil(d / (Math.min(r0, r1) * 1.3)));
    for (let i = 0; i <= n; i++) { const f = i / n, r = lerp(r0, r1, f); teile.push([lerp(x0, x1, f), lerp(y0, y1, f), r * 1.35, r, w]); }
}
// Zwei-Knochen-Gelenk: Knie/Ellbogen; seite +1 = Knick nach hinten (−x), −1 = nach vorn
function ik(hx, hy, fx, fy, l1, l2, seite) {
    let dx = fx - hx, dy = fy - hy, d = Math.hypot(dx, dy) || 1;
    const ux = dx / d, uy = dy / d; d = Math.min(Math.max(d, Math.abs(l1 - l2) + 0.5), l1 + l2 - 0.2);
    const a = (l1 * l1 - l2 * l2 + d * d) / (2 * d), h = Math.sqrt(Math.max(0, l1 * l1 - a * a));
    return [hx + ux * a - uy * h * seite, hy + uy * a + ux * h * seite];
}
// Schrittzyklus: Phase p (0…1), Schrittweite S, Fußhub; Standanteil 0,6. → Fußversatz [dx, dy]
function schritt(p, S, hub, anteil = 0.6) {
    p = ((p % 1) + 1) % 1;
    if (p < anteil) return [S / 2 - S * (p / anteil), 0];
    const q = (p - anteil) / (1 - anteil), e = q * q * (3 - 2 * q);
    return [-S / 2 + S * e, -hub * SN(PI * q)];
}
function bodenSchatten(c, x, y, rx, ry, a = 0.35) {
    c.save(); c.globalAlpha = a; c.fillStyle = '#0c0a08'; c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, PI2); c.fill(); c.restore();
}
const ellipse = (c, x, y, rx, ry, farbe, rot = 0, a = 1) => { c.save(); c.globalAlpha = a; c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, PI2); c.fillStyle = farbe; c.fill(); c.restore(); };
// Auge: dunkle Perle mit Glanzpunkt und Lid
function auge(c, x, y, r, { farbe = '#150e0a', ring = null, lid = 0, glanz = 0.9 } = {}) {
    if (ring) ellipse(c, x, y, r * 1.45, r * 1.35, ring);
    ellipse(c, x, y, r, r * (1 - lid * 0.9), farbe);
    if (lid < 0.7) { ellipse(c, x - r * 0.3, y - r * 0.35, r * 0.34, r * 0.3, '#ffffff', 0, glanz); }
}

// Zwischengespeicherte Körperteile (Rumpf, Kopf): malen(e) in lokalen Maßen; Ursprung (ox, oy) im Bild
function sprite(name, w, h, ox, oy, malen, q = 1.5) {
    const img = ebene('zveri-sp-' + name, (e) => { e.scale(q, q); e.translate(ox, oy); malen(e); }, w * q, h * q);
    return { img, ox, oy, w, h };
}
function zeige(c, sp, sy = 1, ankerY = 0) {
    c.save(); if (sy !== 1) { c.translate(0, ankerY); c.scale(1, sy); c.translate(0, -ankerY); }
    c.drawImage(sp.img, -sp.ox, -sp.oy, sp.w, sp.h); c.restore();
}

// ---------------- Landschaftswerkzeuge ----------------
function fichte(c, x, y, h, farbe, o = {}) {      // gezackte Fichte mit hängenden Ästen; Fußmitte (x, y)
    const N = o.n ?? 9, w0 = h * (o.breit ?? 0.2), top = y - h, R = [], L = [];
    for (let k = 0; k < N; k++) {
        const ya = top + h * (0.04 + 0.9 * k / N), yb = top + h * (0.04 + 0.9 * (k + 1) / N) + h * 0.05, w = w0 * (0.26 + 0.74 * (k + 1) / N) * (1 + 0.08 * (hash(x * 0.7 + k) - 0.5));
        R.push([x + w * 0.34, ya + (yb - ya) * 0.12], [x + w, yb - (yb - ya) * 0.02], [x + w * 0.5, yb - (yb - ya) * 0.16]);
        L.push([x - w * 0.34, ya + (yb - ya) * 0.12], [x - w * (0.94 + 0.1 * hash(x + k)), yb], [x - w * 0.5, yb - (yb - ya) * 0.16]);
    }
    const pts = [[x, top], ...R, [x + w0 * 0.1, y - h * 0.02], [x + w0 * 0.1, y], [x - w0 * 0.1, y], [x - w0 * 0.1, y - h * 0.02], ...L.reverse()];
    vieleck(c, pts, farbe);
    if (o.schatten !== false) vieleck(c, [[x, top], ...R, [x + w0 * 0.1, y - h * 0.02], [x + w0 * 0.1, y], [x, y]], mitAlpha(o.dunkel || '#000000', o.dunkelA ?? 0.2));
    if (o.schnee) {
        c.save(); c.fillStyle = o.schnee; c.beginPath();
        for (let k = 0; k < N; k++) { const ya = top + h * (0.04 + 0.9 * k / N), w = w0 * (0.26 + 0.74 * (k + 1) / N); c.moveTo(x - w * 0.8, ya + h * 0.07); c.quadraticCurveTo(x, ya - h * 0.01, x + w * 0.85, ya + h * 0.075); c.quadraticCurveTo(x, ya + h * 0.04, x - w * 0.8, ya + h * 0.07); }
        c.globalAlpha = 0.9; c.fill(); c.restore();
    }
}
function waldreihe(e, { y, h, n, farbe, saat, x0 = -60, x1 = B + 60, streu = 0.3, mischen = null }) {
    const z = zufall(saat);
    for (let i = 0; i < n; i++) {
        const x = lerp(x0, x1, (i + z(-0.4, 0.4)) / n), hh = h * z(1 - streu, 1 + streu * 0.6);
        fichte(e, x, y + z(-6, 8), hh, mischen ? misch(farbe, mischen, z(0, 0.5)) : farbe, { schatten: true, dunkelA: 0.14 });
    }
}
function birkenstamm(c, x, y, h, w, { krone = null, kronenFarbe = '#9bbf55', saat = 1, aeste = true, rinde = '#e9e6dc', dunkel = '#2b2724', t = 0 } = {}) {
    const sw = SN(t * 0.6 + saat) * h * 0.004;
    c.beginPath(); c.moveTo(x - w * 0.55, y); c.quadraticCurveTo(x - w * 0.5 + sw, y - h * 0.5, x - w * 0.3 + sw * 2, y - h); c.lineTo(x + w * 0.3 + sw * 2, y - h); c.quadraticCurveTo(x + w * 0.5 + sw, y - h * 0.5, x + w * 0.55, y); c.closePath();
    c.fillStyle = verlauf(c, x - w, 0, x + w, 0, [[0, rinde], [0.6, rinde], [1, dunkler(rinde, 0.28)]]); c.fill();
    c.fillStyle = dunkel;
    for (let i = 0; i < 14; i++) { const yy = y - h * (0.05 + 0.92 * hash(saat * 9 + i)), ww = w * (0.18 + hash(i + saat) * 0.5), xx = x - w * 0.5 + hash(saat * 3 + i * 1.7) * w * 0.7 + sw * (1 - (y - yy) / h); c.beginPath(); c.moveTo(xx, yy); c.lineTo(xx + ww, yy + w * 0.12); c.lineTo(xx + ww * 0.8, yy + w * 0.3); c.lineTo(xx, yy + w * 0.15); c.fill(); }
    if (aeste) { c.strokeStyle = dunkler(rinde, 0.5); c.lineCap = 'round'; for (let i = 0; i < 8; i++) { const yy = y - h * (0.5 + 0.48 * hash(saat + i * 4.1)), d = (i % 2 ? 1 : -1), l = h * (0.07 + 0.1 * hash(i + saat * 2)); c.lineWidth = Math.max(1, w * 0.18 * (1 - i / 10)); c.beginPath(); c.moveTo(x + sw, yy); c.quadraticCurveTo(x + d * l * 0.6, yy - l * 0.5, x + d * l, yy - l * 1.1); c.stroke(); } }
    if (krone) for (let cl = 0; cl < 8; cl++) {
        const cx = x + (hash(saat * 5 + cl) - 0.5) * h * 0.46, cy = y - h * (0.66 + 0.32 * hash(saat * 7 + cl)), R = h * (0.06 + 0.05 * hash(cl + saat));
        for (let i = 0; i < 16; i++) {
            const a = hash(cl * 13 + i * 3.1 + saat) * PI2, d = Math.sqrt(hash(cl * 7 + i * 1.9 + saat)) * R, px = cx + CS(a) * d, py = cy + SN(a) * d * 0.8, r = h * (0.014 + 0.02 * hash(i + cl * 5));
            c.globalAlpha = 0.85; kreis(c, px, py, r, misch(heller(kronenFarbe, 0.15), dunkler(kronenFarbe, 0.5), klemm((py - (cy - R)) / (R * 1.6))));
        }
    }
    c.globalAlpha = 1;
}
function gras(c, x0, x1, y0, y1, n, farben, saat, hoch = 14) {
    const z = zufall(saat);
    farben.forEach((f, k) => {
        c.strokeStyle = f; c.lineWidth = 1.3; c.beginPath();
        for (let i = 0; i < n / farben.length; i++) { const x = z(x0, x1), y = z(y0, y1), h = z(0.4, 1) * hoch * (0.4 + 0.6 * (y - y0) / (y1 - y0 || 1)), s = z(-4, 4); c.moveTo(x, y); c.quadraticCurveTo(x + s * 0.4, y - h * 0.6, x + s, y - h); }
        c.stroke();
    });
}
// weicher Nebel: breite Kachel, nahtlos verschoben
function nebel(c, y, t, { hoehe = 90, farbe = '#e8eef0', alpha = 0.35, tempo = 10, saat = 1, ver = 0 } = {}) {
    const k = ebene('zveri-nebel-' + saat + '-' + hoehe, (e) => {
        const z = zufall(saat);
        for (let i = 0; i < 26; i++) {
            const x = z(0, B), yy = z(0.25, 0.75) * hoehe, rx = z(90, 220), ry = z(0.18, 0.4) * hoehe;
            [-B, 0, B].forEach(d => { const g = e.createRadialGradient(x + d, yy, 0, x + d, yy, rx); g.addColorStop(0, 'rgba(255,255,255,0.26)'); g.addColorStop(1, 'rgba(255,255,255,0)'); e.save(); e.translate(0, yy); e.scale(1, ry / rx); e.translate(0, -yy); e.fillStyle = g; e.fillRect(x + d - rx, yy - rx, rx * 2, rx * 2); e.restore(); });
        }
    }, B, hoehe);
    const dx = ((t * tempo + ver) % B + B) % B;
    c.save(); c.globalAlpha = alpha; c.globalCompositeOperation = 'source-over';
    // Farbe über Maske: Kachel ist weiß → erst in Farbe tauchen
    const f2 = ebene('zveri-nebelfarbe-' + saat + '-' + hoehe + '-' + farbe, (e) => { e.drawImage(k, 0, 0); e.globalCompositeOperation = 'source-in'; e.fillStyle = farbe; e.fillRect(0, 0, B, hoehe); }, B, hoehe);
    c.drawImage(f2, -dx, y); c.drawImage(f2, B - dx, y);
    c.restore();
}
function strahlen(c, t, { x = 300, n = 5, winkel = 0.5, breite = 70, laenge = 560, farbe = '#fff2c0', alpha = 0.16, saat = 3, y = -20 } = {}) {
    const z = zufall(saat); c.save(); c.globalCompositeOperation = 'lighter';
    for (let i = 0; i < n; i++) {
        const x0 = x + i * (B / n) * 0.9 + z(-30, 30), w = breite * z(0.5, 1.5), a = alpha * (0.55 + 0.45 * SN(t * 0.5 + i * 1.9)) * z(0.6, 1);
        const dx = SN(winkel) * laenge, dy = CS(winkel) * laenge;
        const g = c.createLinearGradient(x0, y, x0 + dx, y + dy); g.addColorStop(0, mitAlpha(farbe, a)); g.addColorStop(1, mitAlpha(farbe, 0));
        c.fillStyle = g; c.beginPath(); c.moveTo(x0 - w * 0.2, y); c.lineTo(x0 + w * 0.2, y); c.lineTo(x0 + dx + w, y + dy); c.lineTo(x0 + dx - w, y + dy); c.closePath(); c.fill();
    }
    c.restore();
}
function staub(c, t, { n = 40, farbe = '#fff4c8', saat = 5, wind = 8, alpha = 0.7, gr = 1, y0 = 0, y1 = H }) {
    const z = zufall(saat); c.save(); c.fillStyle = farbe;
    for (let i = 0; i < n; i++) {
        const x = (z(0, B) + t * wind * z(0.4, 1.4) + SN(t * 0.7 + i) * 14 + B * 4) % B, y = y0 + (z(0, y1 - y0) + t * z(1, 5) + SN(t * 0.5 + i * 2) * 8 + (y1 - y0) * 4) % (y1 - y0), g = z(0.8, 2.3) * gr;
        c.globalAlpha = alpha * (0.35 + 0.65 * Math.abs(SN(t * z(0.5, 1.5) + i))); c.beginPath(); c.arc(x, y, g, 0, PI2); c.fill();
    }
    c.restore();
}
// Parallaxschicht: Ebene mit Rand, um depth * cx verschoben
function schicht(c, name, tiefe, cx, male, rand = 90) {
    c.drawImage(ebene('zveri-' + name, (e) => { e.translate(rand, 0); male(e); }, B + 2 * rand, H), -rand - cx * tiefe, 0);
}
function ortsschild(c, text, t, ab = 0.5, bis = 5.5) {      // Beschriftung oben links wie in der Dokumentation
    const a = weich(ab, ab + 0.8, t) * (1 - weich(bis, bis + 0.8, t)); if (a <= 0) return;
    c.save(); c.globalAlpha = a; c.fillStyle = 'rgba(0,0,0,0.28)'; c.fillRect(46, 40, 6 + text.length * 17 + 24, 44);
    c.fillStyle = '#f3e6c4'; c.fillRect(46, 40, 4, 44);
    schrift(c, text, 68, 63, 25, '#f6ecd0', { aus: 'left', font: '"PT Serif"', dick: 700, sperr: 6 });
    c.restore();
}
function filmlook(c, t, { vig = 0.5, kornA = 0.05, farbe = '#0a0f0a' } = {}) { vignette(c, vig, farbe); korn(c, t, kornA); }
function sonneGlut(c, x, y, r, farbe, a = 1) { schein(c, x, y, r, farbe, a); }


// ---------------- Braunbär (Mutter und Junge) ----------------
// Lokale Maße (Faktor 1): Boden y = 0, Blick nach +x, Schulterhöhe ≈ 120.
// o: dir (+1 rechts, −1 links) · p Gangphase (null = stehen) · S Schrittweite · kopf Neigung (rad, + = Nase nach unten)
//    ohr (−1…1) · atem (Phase) · jung (Kopf größer) · neig (Aufrichten um die Hinterfüße, rad) · fuesse (Überschreibung der vier Füße)
//    sx (Lichtrichtung lokal) · hoch (Körper anheben) · mund (0…1 offen) · lid (0…1 geschlossen)
const BAER = { id: 'b', oben: '#6e4c33', unten: '#3d281a', schatten: '#22150d', licht: '#f3c47d', haar: '#52361f', fern: ['#4d3523', '#2b1c12'] };
const BFS = [48, -80], BHP = [-80, -76];
function baerRumpf(farbe, sx) {
    return sprite('baer-rumpf-' + farbe.id + sx, 300, 200, 160, 170, (e) => {
        const rumpf = [[-86, -88, 52, 50], [-28, -88, 66, 50], [32, -112, 52, 45, -0.12], [54, -82, 42, 44], [80, -102, 34, 31], [-86, -78, 46, 44], [-40, -62, 60, 28]];
        pelz(e, rumpf, { ...farbe, sx, sy: -0.7, fx: -0.7, fy: 0.2, y0: -150, y1: 0, haarLaenge: 3.8, abstand: 2.6, haarDick: 1.05, innen: { n: 900, box: [-140, -150, 100, -30], winkel: 0.12, laenge: 11, dick: 1, alpha: 0.26, dunkel: farbe.schatten, hell: farbe.licht }, nach: (cc) => { schein(cc, 20, -150, 130, farbe.licht, 0.18); } });
    });
}
function baerKopf(farbe, sx) {
    return sprite('baer-kopf-' + farbe.id + sx, 190, 140, 70, 80, (e) => {
        const k = [[26, 3, 36, 31], [60, 13, 27, 19], [86, 18, 14, 12]];
        const ohr = [[8, -26, 12, 12], [26, -31, 10, 10]];
        pelz(e, [...ohr, ...k], { ...farbe, sx, sy: -0.7, fx: -0.6, fy: 0.1, y0: -40, y1: 40, haarLaenge: 3.2, abstand: 2.4, haarDick: 1, innen: { n: 260, box: [-8, -24, 100, 30], winkel: 0.1, laenge: 7, dick: 0.9, alpha: 0.28 } });
        ellipse(e, 9, -25, 6.2, 6.4, '#1a0f09', 0, 0.8); ellipse(e, 27, -30, 5, 5, '#1a0f09', 0, 0.7);
        ellipse(e, 66, 21, 21, 12, '#8d6a47', 0, 0.78);
        ellipse(e, 95, 13, 8.5, 6.5, '#100a07'); ellipse(e, 92.5, 10.5, 3.4, 1.7, '#7a706a', -0.3, 0.9);
        e.strokeStyle = '#150d08'; e.lineWidth = 1.7; e.lineCap = 'round'; e.beginPath(); e.moveTo(90, 21); e.quadraticCurveTo(73, 30, 52, 26); e.stroke();
        auge(e, 40, 1, 3.1);
        ellipse(e, 37, -7, 7, 2.6, '#2a1b11', -0.22, 0.55);
    });
}
function baer(c, x, y, s, o = {}) {
    const dir = o.dir ?? 1, p = o.p ?? null, S = o.S ?? 56, kopf = o.kopf ?? 0.3, atem = o.atem ?? 0, jung = o.jung ? 1 : 0, farbe = o.farbe || BAER;
    const hub = 13, bob = p === null ? 0 : SN(PI2 * p * 2) * 1.6, ks = jung ? 1.28 : 1, sx = o.sx ?? -0.7;
    const stand = [[BFS[0] + 4, -10], [BFS[0] + 16, -10], [BHP[0] - 4, -10], [BHP[0] + 10, -10]], ph = [0.25, 0.75, 0, 0.5];
    const fuss = stand.map(([fx, fy], i) => {
        if (o.fuesse && o.fuesse[i]) return o.fuesse[i];
        if (p === null) return [fx, fy];
        const [dx, dy] = schritt(p + ph[i], S, hub), g = 1 - (o.halt || 0); return [fx + dx * g, fy + dy * g];
    });
    c.save(); c.translate(x, y); c.scale(dir * s, s);
    if (o.neig) { c.translate(BHP[0] - 4, 0); c.rotate(-o.neig); c.translate(-(BHP[0] - 4), 0); }
    c.translate(0, -(o.hoch || 0) - bob);
    const mitte = misch(farbe.oben, farbe.unten, 0.4);
    const f = { ...farbe, oben: mitte, unten: farbe.unten, sx, sy: -0.7, fx: -0.7, fy: 0.25, y0: -92, y1: 0, haarLaenge: 3.4, haarDick: 1.1, hMin: -64, leicht: true, abstand: 5.2 * (o.fein || 1),
        innen: { n: 46, box: [-120, -92, 100, 0], winkel: 1.3, laenge: 10, dunkel: farbe.schatten, hell: farbe.licht } };
    const bein = (hx, hy, ft, l1, l2, r0, r1, r2, seite) => {
        const t = [], [kx, ky] = ik(hx, hy, ft[0], ft[1], l1, l2, seite);
        kette(t, hx, hy, r0, kx, ky, r1); kette(t, kx, ky, r1, ft[0], ft[1], r2); t.push([ft[0] + 9, ft[1] + 3, 20, 9.5, -0.04]); return t;
    };
    const klaue = (ft) => { c.strokeStyle = '#d9ccb0'; c.lineWidth = 1.7; c.lineCap = 'round'; c.beginPath(); for (let i = 0; i < 3; i++) { c.moveTo(ft[0] + 24, ft[1] + 1 + i * 3); c.lineTo(ft[0] + 29, ft[1] + 2.5 + i * 3); } c.stroke(); };
    // ferne Beine
    pelz(c, bein(BFS[0] + 12, BFS[1] + 2, fuss[1], 42, 44, 22, 17, 14.5, 1), { ...f, oben: farbe.fern[0], unten: farbe.fern[1], licht: dunkler(farbe.licht, 0.45), sh: 0, hMin: -50, innen: null });
    pelz(c, bein(BHP[0] + 14, BHP[1] + 2, fuss[3], 44, 42, 25, 18, 14.5, -1), { ...f, oben: farbe.fern[0], unten: farbe.fern[1], licht: dunkler(farbe.licht, 0.45), sh: 0, hMin: -50, innen: null });
    klaue(fuss[1]); klaue(fuss[3]);
    // Rumpf (Sprite, atmet)
    zeige(c, baerRumpf(farbe, sx), 1 + 0.016 * SN(PI2 * atem), -40);
    // nahe Beine
    pelz(c, bein(BHP[0], BHP[1], fuss[2], 44, 42, 27, 18.5, 15, -1), { ...f, sh: 0 });
    pelz(c, bein(BFS[0], BFS[1], fuss[0], 42, 44, 25, 17.5, 15, 1), { ...f, sh: 0 });
    klaue(fuss[2]); klaue(fuss[0]);
    // Kopf
    c.save(); c.translate(96, -106); c.rotate(kopf); c.scale(ks, ks);
    const lid = o.lid || 0; zeige(c, baerKopf(farbe, sx));
    if (o.mund) { c.fillStyle = '#4b1b19'; c.beginPath(); c.moveTo(88, 22); c.quadraticCurveTo(70, 31, 52, 27); c.quadraticCurveTo(70, 31 + o.mund * 11, 88, 22); c.fill(); }
    if (lid > 0.3) { ellipse(c, 40, 1, 4.6, 4.2, farbe.oben, 0, 1); c.strokeStyle = '#150d08'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(36.5, 2); c.quadraticCurveTo(40, 4.5, 43.5, 2); c.stroke(); }
    c.restore();
    c.restore();
}

// ---------------- Rotfuchs ----------------
// Maße: Boden y = 0, Blick +x, Rückenhöhe ≈ 62, Länge mit Schwanz ≈ 170. o: dir, p/S (Gang), kopf, ohr (−1…1 Lauschen), atem, schwanz (Auslenkung), neig, hoch, fuesse, lid, mund
const FUCHS = { id: 'f', oben: '#e07a34', unten: '#ad4a1c', schatten: '#552210', licht: '#ffdca4', haar: '#c05a24' };
const FFS = [22, -38], FHP = [-34, -38];
function fuchsRumpf(sx) {
    return sprite('fuchs-rumpf' + sx, 150, 100, 78, 80, (e) => {
        pelz(e, [[-44, -45, 26, 19], [-14, -46, 29, 17], [14, -44, 22, 18.5], [34, -53, 13.5, 12]], { ...FUCHS, sx, sy: -0.7, fx: -0.7, fy: 0.15, y0: -68, y1: -22, haarLaenge: 3, abstand: 2.2, haarDick: 1, sh: 4, innen: { n: 380, box: [-72, -66, 50, -24], winkel: 0.1, laenge: 7, dick: 0.9, alpha: 0.3 },
            nach: (cc) => { ellipse(cc, -10, -29, 40, 9, '#f4e8d0', 0, 0.95); ellipse(cc, 30, -42, 9, 15, '#f7efdc', 0, 0.95); schein(cc, -5, -66, 56, FUCHS.licht, 0.2); } });
    });
}
function fuchsKopf(sx) {
    return sprite('fuchs-kopf' + sx, 84, 60, 28, 34, (e) => {
        const k = [[12, 0, 14, 12.2], [30, 4.6, 14.5, 5.6, 0.07], [19, 7, 12, 6.2, 0.15]];
        pelz(e, [[3, -14, 5.6, 11.5, -0.5], [13, -13.5, 5.2, 11, -0.12], ...k], { ...FUCHS, sx, sy: -0.7, fx: -0.6, fy: 0.1, y0: -18, y1: 18, haarLaenge: 2.4, abstand: 2.2, haarDick: 0.9, sh: 3, innen: { n: 120, box: [-4, -16, 40, 14], winkel: 0.1, laenge: 5, dick: 0.8, alpha: 0.3 },
            nach: (cc) => { ellipse(cc, 24, 8.5, 17, 4.2, '#f7efdc', 0, 0.95); ellipse(cc, 13, 9, 9, 4, '#f7efdc', 0, 0.9); } });
        ellipse(e, 3, -20, 3.2, 5, '#1d1410', -0.5, 0.95); ellipse(e, 14.5, -21, 3, 4.6, '#1d1410', -0.12, 0.95);
        ellipse(e, 4, -13, 2.6, 6.8, '#3a2216', -0.5, 0.55); ellipse(e, 13.5, -12, 2.4, 6.5, '#3a2216', -0.12, 0.5);
        ellipse(e, 44, 3.2, 3.3, 2.6, '#0e0907'); ellipse(e, 43, 2.2, 1.1, 0.6, '#887f78', 0, 0.9);
        e.strokeStyle = '#1c120c'; e.lineWidth = 1.2; e.lineCap = 'round'; e.beginPath(); e.moveTo(41, 7); e.quadraticCurveTo(32, 11, 21, 9.2); e.stroke();
        e.beginPath(); e.moveTo(13, 0.5); e.quadraticCurveTo(18, -3.5, 25, -1.4); e.stroke();          // schwarzer Augenstrich
        ellipse(e, 19.5, -0.4, 2.9, 2.35, '#e9b73a'); ellipse(e, 19.6, -0.4, 0.95, 2.1, '#0d0806'); ellipse(e, 18.6, -1.3, 0.7, 0.6, '#fff', 0, 0.9);
    });
}
function fuchsSchwanz(sx) {
    return sprite('fuchs-schwanz' + sx, 110, 80, 100, 30, (e) => {
        const f = { ...FUCHS, sx, sy: -0.7, fx: -0.8, fy: 0.1, y0: -20, y1: 40, haarLaenge: 3.6, abstand: 2.3, haarDick: 1, sh: 3, innen: { n: 220, box: [-90, -15, 5, 40], winkel: 0.3, laenge: 6, dick: 0.9, alpha: 0.3 } };
        const tl = []; kette(tl, 0, 0, 6.5, -24, 3, 11.5); kette(tl, -24, 3, 11.5, -48, 13, 13.5); kette(tl, -48, 13, 13.5, -66, 25, 9.5);
        pelz(e, tl, f);
        const tw = []; kette(tw, -64, 24, 9.8, -82, 32, 6);
        pelz(e, tw, { ...f, oben: '#fbf6ea', unten: '#d9d0bd', schatten: '#9a917f', licht: '#ffffff', haar: '#e8e0cc', innen: null, sh: 2 });
    }, 2);
}
function fuchs(c, x, y, s, o = {}) {
    const dir = o.dir ?? 1, p = o.p ?? null, S = o.S ?? 26, kopf = o.kopf ?? 0.1, atem = o.atem ?? 0, sx = o.sx ?? -0.7, hub = 7;
    const stand = [[FFS[0] + 3, -5], [FFS[0] + 11, -5], [FHP[0] - 3, -5], [FHP[0] + 8, -5]], ph = [0.25, 0.75, 0, 0.5];
    const fuss = stand.map(([fx, fy], i) => { if (o.fuesse && o.fuesse[i]) return o.fuesse[i]; if (p === null) return [fx, fy]; const [dx, dy] = schritt(p + ph[i], S, hub), g = 1 - (o.halt || 0); return [fx + dx * g, fy + dy * g]; });
    c.save(); c.translate(x, y); c.scale(dir * s, s);
    if (o.neig) { c.translate(FHP[0], 0); c.rotate(-o.neig); c.translate(-FHP[0], 0); }
    c.translate(0, -(o.hoch || 0) - (p === null ? 0 : SN(PI2 * p * 2) * 1.0));
    const bein = (hx, hy, ft, l1, l2, r0, r1, r2, seite) => {
        const t = [], [kx, ky] = ik(hx, hy, ft[0], ft[1], l1, l2, seite);
        kette(t, hx, hy, r0, kx, ky, r1); kette(t, kx, ky, r1, ft[0], ft[1], r2); t.push([ft[0] + 4.5, ft[1] + 2, 8, 3.6]); return t;
    };
    const fl = { ...FUCHS, oben: '#c4601f', unten: '#1f1511', sx, sy: -0.7, fx: -0.5, fy: 0.2, y0: -40, y1: 0, haarLaenge: 2.6, abstand: 3.4, sh: 0, hMin: -34, leicht: true };
    // Schwanz (Sprite, schwingt um den Ansatz)
    c.save(); c.translate(-62, -50); c.rotate((o.schwanz ?? 0) * 0.22 + SN((o.t || 0) * 1.4) * 0.05); zeige(c, fuchsSchwanz(sx)); c.restore();
    pelz(c, bein(FFS[0] + 6, FFS[1] + 4, fuss[1], 19, 20, 7, 4.8, 3.9, -1), { ...fl, oben: '#8a3d17', licht: dunkler(FUCHS.licht, 0.5) });
    pelz(c, bein(FHP[0] + 6, FHP[1] + 4, fuss[3], 20, 20, 9, 5, 3.9, 1), { ...fl, oben: '#8a3d17', licht: dunkler(FUCHS.licht, 0.5) });
    zeige(c, fuchsRumpf(sx), 1 + 0.018 * SN(PI2 * atem), -40);
    pelz(c, bein(FHP[0], FHP[1], fuss[2], 20, 20, 10, 5.2, 4, 1), fl);
    pelz(c, bein(FFS[0], FFS[1], fuss[0], 19, 20, 7.6, 5, 4, -1), fl);
    // Kopf
    c.save(); c.translate(38, -56); c.rotate(kopf);
    const oh = o.ohr ?? 0;
    c.save(); c.translate(8, -12); c.rotate(oh * 0.45); c.translate(-8, 12); zeige(c, fuchsKopf(sx)); c.restore();
    if ((o.lid || 0) > 0.3) { ellipse(c, 19.5, -0.4, 3.4, 3, '#cf6a2c'); c.strokeStyle = '#1c120c'; c.lineWidth = 1; c.beginPath(); c.moveTo(16.5, -0.2); c.quadraticCurveTo(19.5, 1.8, 22.5, -0.2); c.stroke(); }
    if (o.mund) { c.fillStyle = '#4b1b19'; c.beginPath(); c.moveTo(41, 7); c.quadraticCurveTo(32, 11 + o.mund * 6, 22, 9.2); c.quadraticCurveTo(32, 10, 41, 7); c.fill(); }
    c.restore();
    c.restore();
}

// ---------------- Elch (Bulle im Sommer: Bastgeweih, hoher Widerrist, lange helle Beine) ----------------
// Maße: Füße auf y = 0, Blick +x, Widerrist ≈ 210 hoch. o: dir, k (Kopfhaltung 0 … 1,3), kau, ohr, atem
const kapsel = (e, x0, y0, r0, x1, y1, r1, fill) => {
    const d = Math.hypot(x1 - x0, y1 - y0) || 0.001, phi = Math.atan2(y1 - y0, x1 - x0), be = Math.acos(klemm((r0 - r1) / d, -1, 1));
    e.beginPath(); e.arc(x0, y0, r0, phi + be, phi + PI2 - be); e.arc(x1, y1, r1, phi - be, phi + be); e.closePath(); e.fillStyle = fill; e.fill();
};
function elchKoerper() {
    return sprite('elch2-koerper', 330, 270, 190, 258, (e) => {
        const bein = (pts, fern) => {
            const g = verlauf(e, 0, -128, 0, 0, [[0, fern ? '#2f241b' : '#3d2e23'], [0.38, fern ? '#6a5b49' : '#8f7f68'], [1, fern ? '#9a8c76' : '#c9bda4']]);
            for (let k = 0; k < pts.length - 1; k++) { const a = pts[k], b = pts[k + 1]; kapsel(e, a[0], a[1], a[2], b[0], b[1], b[3] ?? b[2], g); }
            const f = pts[pts.length - 1]; e.fillStyle = '#241b15'; e.beginPath(); e.ellipse(f[0] + 3, -3, 10, 5.5, 0, 0, PI2); e.fill();
            e.fillStyle = 'rgba(255,255,255,0.12)'; kapsel(e, pts[1][0] - 3, pts[1][1] + 6, 2.2, f[0] - 3, f[1] - 12, 1.6, 'rgba(255,255,255,0.14)');
        };
        // hintere (ferne) Beine, dann vordere ferne
        bein([[-60, -122, 19], [-52, -66, 11, 10], [-64, -22, 8, 7], [-64, 0, 7, 7]], true);
        bein([[30, -122, 17], [24, -66, 10.5, 9.5], [16, -20, 7.5, 6.6], [16, 0, 6.6, 6.6]], true);
        // Rumpf
        const rumpf = () => { e.beginPath(); e.moveTo(-134, -146); e.bezierCurveTo(-136, -174, -108, -184, -82, -180); e.bezierCurveTo(-40, -180, -12, -200, 18, -226); e.bezierCurveTo(42, -240, 76, -218, 90, -188); e.bezierCurveTo(102, -164, 100, -130, 80, -110); e.bezierCurveTo(54, -94, 0, -96, -40, -102); e.bezierCurveTo(-92, -102, -132, -110, -134, -146); e.closePath(); };
        rumpf(); e.fillStyle = verlauf(e, 0, -222, 0, -96, [[0, '#251a14'], [0.45, '#3f3025'], [1, '#6a5241']]); e.fill();
        e.save(); rumpf(); e.clip();
        ellipse(e, 30, -150, 40, 52, 'rgba(20,12,8,0.28)', 0, 1);                      // Schulter dunkler
        ellipse(e, -70, -118, 60, 20, 'rgba(210,180,140,0.16)');                        // Bauchhaar heller
        schein(e, 10, -200, 90, '#e8c48c', 0.14);
        const z = (n) => hash(n * 3.7 + 11);
        for (let i = 0; i < 620; i++) {                                                  // Fellhaare
            const x = -134 + z(i) * 235, y = -222 + z(i + 700) * 125, l = 6 + z(i + 1400) * 8, w = 0.65 + z(i + 2100) * 0.5;
            e.strokeStyle = z(i + 2800) > 0.45 ? 'rgba(14,8,5,0.34)' : 'rgba(222,188,140,0.20)'; e.lineWidth = w;
            e.beginPath(); e.moveTo(x, y); e.lineTo(x - l * 0.9, y + l * 0.45 + z(i + 3500) * 3); e.stroke();
        }
        for (let i = 0; i < 70; i++) {                                                   // Mähne am Widerrist
            const x = -6 + z(i + 4000) * 80, y = -214 + z(i + 4700) * 24; e.strokeStyle = 'rgba(12,7,4,0.55)'; e.lineWidth = 1.1;
            e.beginPath(); e.moveTo(x, y); e.lineTo(x - 11, y - 6 + z(i + 5400) * 4); e.stroke();
        }
        e.restore();
        ellipse(e, -136, -148, 7, 12, '#2a1e16');                                       // Stummelschwanz
        // vordere und hintere nahe Beine
        bein([[-82, -124, 21], [-74, -68, 11.5, 10.5], [-90, -24, 8.4, 7.4], [-90, 0, 7.4, 7.4]], false);
        bein([[54, -126, 19], [62, -64, 11, 10], [54, -20, 8, 7], [54, 0, 7, 7]], false);
    }, 1.5);
}
function elchPose(k) {
    const na = 0.12 + 0.6 * k, ha = 0.7 + 0.55 * k, P = [76, -182], Hh = [P[0] + 62 * CS(na), P[1] + 62 * SN(na)];
    const w = (x, y) => [Hh[0] + x * CS(ha) - y * SN(ha), Hh[1] + x * SN(ha) + y * CS(ha)];
    return { na, ha, P, H: Hh, w, maul: w(98, 18) };
}
function elchGeweih(e, ohrAlpha) {
    const palme = (dx, dy, sc, f0, f1, a) => {
        e.save(); e.translate(dx, dy); e.scale(sc, sc); e.globalAlpha = a;
        const g = verlauf(e, -30, -130, 40, -60, [[0, f0], [1, f1]]);
        // Stange
        e.fillStyle = g; e.beginPath(); e.moveTo(-2, -22); e.quadraticCurveTo(-14, -48, -10, -70); e.lineTo(10, -70); e.quadraticCurveTo(12, -46, 8, -22); e.closePath(); e.fill();
        // Schaufel mit Zinken
        e.beginPath(); e.moveTo(-12, -66);
        const Z = [[-34, -78], [-44, -100], [-30, -98], [-34, -124], [-18, -112], [-14, -138], [0, -118], [8, -142], [16, -116], [30, -128], [30, -104], [48, -108], [40, -84], [56, -80], [34, -64]];
        for (const [x, y] of Z) e.lineTo(x, y);
        e.quadraticCurveTo(12, -54, -12, -66); e.closePath(); e.fillStyle = g; e.fill();
        e.strokeStyle = 'rgba(48,34,22,0.8)'; e.lineWidth = 2; e.lineJoin = 'round'; e.stroke();
        e.strokeStyle = 'rgba(40,28,18,0.35)'; e.lineWidth = 1.2; e.beginPath(); for (let i = 0; i < 6; i++) { e.moveTo(6, -66); e.lineTo(-30 + i * 14, -108 - (i % 2) * 14); } e.stroke();
        e.restore();
    };
    palme(-18, 8, 0.82, '#6b5539', '#3d2e1f', 0.9);       // ferne Schaufel
    palme(2, 0, 1, '#a98c63', '#6f5638', 1);               // nahe Schaufel
}
function elchKopf(e, o) {
    const jaw = (o.kau || 0) * SN((o.kau || 0) * 14) * 2.2;
    // Ohr (hinten, lang)
    e.save(); e.translate(-12, -18); e.rotate(-1.05 + 0.18 * (o.ohr || 0)); ellipse(e, 0, -12, 8.5, 21, '#4a382b'); ellipse(e, 0, -12, 4.6, 15, '#a67f6c', 0, 0.85); e.restore();
    elchGeweih(e);
    // Unterkiefer
    kapsel(e, 18, 24 + jaw, 13, 84, 30 + jaw, 8.2, '#3a2b21');
    // Schädel und Schnauze (nach vorn abfallend, überhängende Oberlippe)
    e.beginPath(); e.moveTo(-14, -2); e.bezierCurveTo(-12, -26, 14, -30, 32, -24); e.bezierCurveTo(60, -22, 82, -14, 100, 2); e.bezierCurveTo(112, 14, 106, 32, 90, 32); e.bezierCurveTo(70, 30, 50, 32, 30, 36); e.bezierCurveTo(4, 42, -14, 24, -14, -2); e.closePath();
    e.fillStyle = verlauf(e, 0, -30, 0, 40, [[0, '#4f3b2e'], [0.6, '#5f4838'], [1, '#6e5644']]); e.fill();
    ellipse(e, 90, 18, 19, 15, '#7b6049'); ellipse(e, 98, 12, 12, 9, '#8a6e56', 0, 0.8);          // Nasenpolster, hängende Oberlippe
    ellipse(e, 100, 8, 4.6, 2.8, '#120a06', -0.5);                                                // Nasenloch
    e.strokeStyle = '#150d08'; e.lineWidth = 1.8; e.lineCap = 'round'; e.beginPath(); e.moveTo(104, 28 + jaw * 0.4); e.quadraticCurveTo(70, 34 + jaw, 40, 32 + jaw); e.stroke();
    // Stirn-/Augenpartie
    ellipse(e, 6, -12, 20, 11, 'rgba(25,15,10,0.35)');
    e.fillStyle = '#17100b'; e.beginPath(); e.ellipse(32, -4, 5.4, 4.6, 0.1, 0, PI2); e.fill(); e.fillStyle = 'rgba(255,255,255,0.8)'; e.beginPath(); e.arc(33.6, -5.4, 1.4, 0, PI2); e.fill();
    e.strokeStyle = 'rgba(15,9,5,0.7)'; e.lineWidth = 1.6; e.beginPath(); e.arc(32, -4, 6.8, PI * 1.05, PI * 1.95); e.stroke();
    for (let i = 0; i < 40; i++) { const x = -8 + hash(i * 1.7) * 100, y = -22 + hash(i * 2.9) * 50; e.strokeStyle = 'rgba(15,9,5,0.25)'; e.lineWidth = 0.9; e.beginPath(); e.moveTo(x, y); e.lineTo(x + 7, y + 3); e.stroke(); }
}
function elch(c, x, y, s, o = {}) {
    const dir = o.dir ?? 1, k = o.k ?? 0.1, T = elchPose(k);
    c.save(); c.translate(x, y); c.scale(dir * s, s);
    c.translate(0, -SN(PI2 * (o.atem || 0)) * 1.2);
    zeige(c, elchKoerper());
    // Hals
    const dx = T.H[0] - T.P[0], dy = T.H[1] - T.P[1];
    kapsel(c, T.P[0] - 6, T.P[1] + 8, 34, T.H[0], T.H[1], 21, verlauf(c, 60, -210, 60, -90, [[0, '#2c2018'], [1, '#54402f']]));
    for (let i = 0; i < 46; i++) { const f = hash(i * 1.3), px = T.P[0] + dx * f + (hash(i * 2.1) - 0.5) * 24, py = T.P[1] + dy * f - 14 - hash(i * 3.3) * 16; c.strokeStyle = 'rgba(12,7,4,0.5)'; c.lineWidth = 1.1; c.beginPath(); c.moveTo(px, py); c.lineTo(px - 9, py - 4); c.stroke(); }
    // Kinnbart (Bell) hängt senkrecht
    const [bx, by] = T.w(20, 34), sw = SN((o.atem || 0) * 9) * 1.5;
    c.save(); c.translate(bx, by);
    c.rotate(-T.ha * 0); c.fillStyle = '#2d2119'; c.beginPath(); c.moveTo(-8, -4); c.quadraticCurveTo(-10 + sw, 22, 0 + sw, 40); c.quadraticCurveTo(8 + sw, 20, 9, -4); c.closePath(); c.fill();
    for (let i = 0; i < 6; i++) { c.strokeStyle = 'rgba(12,7,4,0.7)'; c.lineWidth = 1; c.beginPath(); c.moveTo(-4 + i * 1.7, 30); c.lineTo(-5 + i * 1.8 + sw, 40 + (i % 2) * 4); c.stroke(); }
    c.restore();
    // Kopf
    c.save(); c.translate(T.H[0], T.H[1]); c.rotate(T.ha); elchKopf(c, o); c.restore();
    c.restore();
    return T;
}

// ---------------- Schneehase (sitzend, wachsam) ----------------
// Maße: Boden y = 0, Blick +x, Sitzhöhe ≈ 58 (Ohren bis 95). o: dir, wint (0 = Sommerfell … 1 = Winterfell), ohr (Drehung), atem, nase (Zucken), lid
const HASE_S = { oben: '#9c7e5a', unten: '#5e4730', schatten: '#34261a', licht: '#f0d7a4', haar: '#7d6243' };
const HASE_W = { oben: '#fafcff', unten: '#c3d1df', schatten: '#7e90a6', licht: '#ffffff', haar: '#e3ebf3' };
function haseFarbe(w) {
    const b = weich(0.55, 1, w), m = (k) => misch(HASE_S[k], HASE_W[k], b);
    return { oben: m('oben'), unten: m('unten'), schatten: m('schatten'), licht: b > 0.5 ? '#ffffff' : HASE_S.licht, haar: m('haar') };
}
function haseFlecken(cc, w) {        // weiße Flecken beim Fellwechsel: je größer w, desto mehr
    if (w <= 0.02 || w >= 0.98) return;
    for (let i = 0; i < 70; i++) {
        const th = hash(i * 1.7), ein = klemm((w * 1.1 - th * 0.85) / 0.12); if (ein <= 0) continue;
        ellipse(cc, lerp(-52, 40, hash(i * 3.3)), lerp(-64, -2, hash(i * 5.1)), (5 + 7 * hash(i + 1)) * ein, (3.5 + 5 * hash(i + 2)) * ein, '#f6f9fc', hash(i) * 3, 0.95);
    }
}
function haseRumpf(w, sx) {
    return sprite('hase-rumpf-' + w + sx, 130, 90, 66, 80, (e) => {
        const farbe = haseFarbe(w), fl = { ...farbe, sx, sy: -0.7, fx: -0.6, fy: 0.15, y0: -60, y1: 0, haarLaenge: 3, abstand: 2.4, haarDick: 1, sh: 4, innen: { n: 300, box: [-52, -64, 40, -4], winkel: 0.3, laenge: 6, dick: 0.9, alpha: 0.28 }, nach: (cc) => haseFlecken(cc, w) };
        pelz(e, [[-14, -23, 27, 22], [-26, -9, 30, 11]], fl);
        pelz(e, [[4, -35, 29, 22, -0.5], [22, -42, 18, 18], [-34, -17, 10, 10]], fl);
        const vl = []; kette(vl, 20, -26, 6, 24, -5, 3.8); vl.push([29, -2, 8.5, 3.6]);
        pelz(e, vl, { ...fl, innen: null, hMin: -22, leicht: false });
        pelz(e, [[-38, -22, 6.5, 6]], { ...fl, oben: '#fbfcff', unten: '#d5dde6', licht: '#ffffff', haar: '#eef3f8', sh: 1, innen: null, nach: null });
    });
}
function haseKopf(w, sx) {
    return sprite('hase-kopf-' + w + sx, 70, 50, 20, 26, (e) => {
        const farbe = haseFarbe(w), fl = { ...farbe, sx, sy: -0.7, fx: -0.6, fy: 0.15, y0: -16, y1: 16, haarLaenge: 2.6, abstand: 2.2, haarDick: 0.9, sh: 3, innen: { n: 100, box: [-8, -12, 34, 10], winkel: 0.2, laenge: 5, dick: 0.8, alpha: 0.28 } };
        pelz(e, [[8, 0, 14, 12.2, 0.1], [22, 4.4, 11.5, 8.2, 0.2]], fl);
        ellipse(e, 17, 7.6, 7, 4.2, w > 0.5 ? '#fdfdff' : '#d9c3a1', 0, 0.9);
        auge(e, 14, -1.5, 3.7, { ring: '#2a2218' });
        e.strokeStyle = '#1d1712'; e.lineWidth = 1.1; e.beginPath(); e.arc(14, -1.5, 5.2, 3.4, 5.4); e.stroke();
    });
}
function hase(c, x, y, s, o = {}) {
    const dir = o.dir ?? 1, w = klemm(o.wint ?? 1), wq = Math.round(w * 12) / 12, atem = o.atem ?? 0, sx = o.sx ?? -0.7, ohr = o.ohr ?? 0, t = o.t ?? 0;
    const farbe = haseFarbe(wq);
    c.save(); c.translate(x, y); c.scale(dir * s, s);
    bodenSchatten(c, 0, 1, 44, 6, 0.3);
    zeige(c, haseRumpf(wq, sx), 1 + 0.02 * SN(PI2 * atem), -4);
    // Kopf
    c.save(); c.translate(28, -54); c.rotate(o.kopf ?? -0.05);
    const nz = o.nase ? SN(t * 22) * 0.9 : 0;
    [[-6, -2, -1.32 + ohr * 0.4 - 0.2, 1], [4, -3, -1.12 + ohr * 0.4, 0.92]].forEach(([ax, ay, wi, hl], k) => {
        c.save(); c.translate(ax, ay); c.rotate(wi);
        pelz(c, [[13, 0, 15 * hl, 5.4], [27, 0, 13 * hl, 5.2]], { ...farbe, sx, sy: -0.7, leicht: true, y0: -10, y1: 10, haarLaenge: 2.2, abstand: 3.2, haarDick: 0.9, fx: -0.2, fy: 0 });
        ellipse(c, 35 * hl, 0, 6.5, 4.6, '#2d2a2a'); ellipse(c, 17, 0.5, 14, 2.2, k ? '#c98e86' : '#d9a39b', 0, 0.55);
        c.restore();
    });
    zeige(c, haseKopf(wq, sx));
    ellipse(c, 30.5 + nz * 0.3, 2.6, 2.9, 2.4, '#8c5a54'); ellipse(c, 31.2, 2.3, 0.9, 0.7, '#d9b5ad', 0, 0.9);
    c.strokeStyle = 'rgba(245,248,250,0.8)'; c.lineWidth = 0.9; c.beginPath();
    for (let i = 0; i < 3; i++) { c.moveTo(26, 5 + i * 1.5); c.quadraticCurveTo(36, 4 + i * 3 + nz, 46, 2 + i * 6 + nz); }
    c.stroke();
    if ((o.lid || 0) > 0.3) { ellipse(c, 14, -1.5, 5.8, 5.4, farbe.oben); c.strokeStyle = '#1d1712'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(9, -1); c.quadraticCurveTo(14, 2.5, 19, -1); c.stroke(); }
    c.restore();
    c.restore();
}

// ---------------- Igel ----------------
// Maße: Boden y = 0, Blick +x, Länge ≈ 62, Höhe ≈ 38. o: dir, p (Trippeln), kopf, atem, nase (Schnuppern 0…1), kau (0…1)
function igelRuecken(sx) {
    return sprite('igel-stacheln' + sx, 110, 80, 52, 62, (e) => {
        const z = zufall(31), n = 1500, sp = [];
        for (let i = 0; i < n; i++) {
            const a = PI * (0.9 + 1.2 * z()), r = Math.sqrt(z(0.12, 1)), rx = 26, ry = 20;
            const px = -3 + CS(a) * rx * r, py = -13 + SN(a) * ry * r * 1.0;
            let nx = CS(a) * 0.8, ny = SN(a) * 1.0 - 0.15; const nl = Math.hypot(nx, ny); nx /= nl; ny /= nl;
            const L = 8 + 5 * r * z(0.6, 1.2), w = z(-0.3, 0.3), dx = nx * CS(w) - ny * SN(w), dy = nx * SN(w) + ny * CS(w);
            sp.push([r, px, py, dx, dy, L, z()]);
        }
        sp.sort((a, b) => a[0] - b[0]);
        e.fillStyle = '#34261a'; e.beginPath(); e.ellipse(-3, -13, 25, 16, 0, 0, PI2); e.fill();
        e.lineCap = 'round';
        const farben = ['#d4c294', '#8d6e49', '#e6d7ac', '#5b432b'];
        farben.forEach((f, k) => {
            e.strokeStyle = f; e.lineWidth = 1.55; e.beginPath();
            sp.forEach(([r, px, py, dx, dy, L, q], i) => { if ((i + k) % 4 !== 0) return; e.moveTo(px, py); e.lineTo(px + dx * L * 0.55, py + dy * L * 0.55); });
            e.stroke();
        });
        e.strokeStyle = '#33241a'; e.lineWidth = 1.5; e.beginPath();
        sp.forEach(([r, px, py, dx, dy, L, q], i) => { if (i % 3 !== 0) return; e.moveTo(px + dx * L * 0.5, py + dy * L * 0.5); e.lineTo(px + dx * L, py + dy * L); });
        e.stroke();
        e.strokeStyle = '#efe3bc'; e.lineWidth = 1.2; e.globalAlpha = 0.7; e.beginPath();
        sp.forEach(([r, px, py, dx, dy, L, q], i) => { if (i % 7 !== 0 || dy > -0.3) return; e.moveTo(px + dx * L * 0.6, py + dy * L * 0.6); e.lineTo(px + dx * L * 1.02, py + dy * L * 1.02); });
        e.stroke(); e.globalAlpha = 1;
        schein(e, 6, -30, 28, '#ffe0a0', 0.2);
    }, 2);
}
function igel(c, x, y, s, o = {}) {
    const dir = o.dir ?? 1, p = o.p ?? null, atem = o.atem ?? 0, sx = o.sx ?? -0.7, nase = o.nase ?? 0;
    c.save(); c.translate(x, y); c.scale(dir * s, s);
    bodenSchatten(c, 2, 1, 36, 5, 0.38);
    const wipp = p === null ? 0 : SN(PI2 * p * 2) * 0.8;
    c.translate(0, -wipp);
    // Beine
    const bn = (px, ph) => { const [dx, dy] = p === null ? [0, 0] : schritt(p + ph, 8, 3); ellipse(c, px + dx, -3.2 + dy, 6.2, 3.4, '#bda57e'); ellipse(c, px + dx + 3, -2.2 + dy, 3.5, 1.8, '#7b6446'); };
    bn(-14, 0.5); bn(14, 0.25);
    // Rücken
    c.save(); c.translate(0, -16); c.scale(1, 1 + 0.025 * SN(PI2 * atem)); c.translate(0, 16); zeige(c, igelRuecken(sx)); c.restore();
    bn(-6, 0); bn(21, 0.75);
    // Gesicht
    c.save(); c.translate(21, -11); c.rotate(o.kopf ?? 0.12);
    const sn = nase * SN(o.t ? o.t * 13 : 0) * 1.4;
    pelz(c, [[3, 0, 11, 8.6, 0.1], [14, 2.6, 10.5, 5.6, 0.25], [24, 4.4 + sn * 0.3, 6.4, 3.6, 0.2]], { oben: '#dcc79c', unten: '#a68a62', schatten: '#4f3b28', licht: '#fff0c8', haar: '#bda37a', sx, sy: -0.7, fx: 0.2, fy: 0.1, y0: -10, y1: 10, haarLaenge: 2.4, abstand: 2.6, sh: 2 });
    ellipse(c, 30, 5 + sn, 3.6, 3.1, '#0f0a07'); ellipse(c, 30.8, 3.9 + sn, 1.2, 0.9, '#8a817a', 0, 0.9);
    ellipse(c, 1, -6, 3.8, 3.4, '#a58b64'); ellipse(c, 1, -5.7, 2.2, 1.8, '#4a3623');
    auge(c, 14, -1.8, 2.5, { lid: o.lid || 0 });
    c.strokeStyle = '#2a1c12'; c.lineWidth = 0.9; c.beginPath(); c.moveTo(25, 8); c.quadraticCurveTo(18, 10 + (o.kau || 0) * SN((o.t || 0) * 16) * 1.2, 10, 8); c.stroke();
    c.restore();
    c.restore();
}

// ---------------- Maus ----------------
function maus(c, x, y, s, o = {}) {
    const dir = o.dir ?? 1, t = o.t ?? 0, lauf = o.lauf ?? 0;
    c.save(); c.translate(x, y); c.scale(dir * s, s);
    // Schwanz
    c.strokeStyle = '#c9a995'; c.lineWidth = 1.6; c.lineCap = 'round'; c.beginPath(); c.moveTo(-14, -6); c.quadraticCurveTo(-26, -2 + SN(t * 9) * 3 * lauf, -34, -9 + SN(t * 7) * 4); c.stroke();
    const fl = { oben: '#a08468', unten: '#6e5740', schatten: '#3a2c1f', licht: '#f0d8b0', haar: '#8c7258', sx: -0.7, sy: -0.7, fx: -0.5, fy: 0.1, y0: -16, y1: 0, haarLaenge: 1.3, abstand: 2.2, sh: 2 };
    const pk = lauf ? SN(t * 22) * 2 : 0;
    ellipse(c, -4 + pk, -1.4, 3.6, 1.5, '#d9bfa6'); ellipse(c, 8 - pk, -1.4, 3.6, 1.5, '#d9bfa6');
    pelz(c, [[-6, -7, 11, 6.4], [6, -8, 7.5, 5.6], [15, -8, 5.5, 3.4, 0.1]], fl);
    ellipse(c, 21, -8, 1.7, 1.4, '#3a2020'); ellipse(c, 9.5, -12.6, 3.4, 3.8, '#c99a8d', -0.2); ellipse(c, 9.5, -12.4, 2.1, 2.5, '#e6b3a8', -0.2);
    auge(c, 14, -10, 1.4);
    c.restore();
}

// ---------------- Waldkauz (frontal auf dem Ast) ----------------
// Fußpunkt (0, 0) auf dem Ast, Höhe ≈ 165. o: dreh (−1…1 Kopfdrehung), lid (0…1), atem, sx, nick (Kopfneigung seitlich, rad)
function eulenRumpf(sx) {
    return sprite('eule-rumpf' + sx, 110, 130, 55, 122, (e) => {
        const F = { oben: '#94775a', unten: '#4c3a29', schatten: '#271c12', licht: '#c3d6f5', haar: '#6e573d', sx, sy: -0.8, fx: 0, fy: 0.5, y0: -120, y1: 0, haarLaenge: 3.4, abstand: 2.4, haarDick: 1, sh: 5 };
        pelz(e, [[0, -58, 33, 54], [0, -34, 31, 36], [0, -92, 28, 22]], { ...F, innen: { n: 300, box: [-30, -110, 30, -6], winkel: 1.5, laenge: 8, dick: 1, alpha: 0.26 }, nach: (cc) => {
            ellipse(cc, 0, -62, 21, 40, '#d2c0a0', 0, 0.7);
            cc.strokeStyle = '#3b2c1e'; cc.lineWidth = 1.7; cc.lineCap = 'round'; cc.globalAlpha = 0.75; cc.beginPath();
            for (let i = 0; i < 34; i++) { const a = lerp(-17, 17, hash(i * 1.7)), b = lerp(-98, -26, hash(i * 2.9)); cc.moveTo(a, b); cc.lineTo(a * 0.96 + (hash(i) - 0.5) * 2, b + 8 + 5 * hash(i + 3)); }
            cc.stroke(); cc.globalAlpha = 1;
            [-1, 1].forEach(sd => { cc.save(); cc.translate(sd * 24, -62); cc.rotate(sd * 0.12); cc.strokeStyle = '#2d2116'; cc.globalAlpha = 0.6; cc.lineWidth = 1.5; cc.beginPath(); for (let i = 0; i < 9; i++) { cc.moveTo(-9, -44 + i * 11); cc.quadraticCurveTo(0, -36 + i * 11, 9, -44 + i * 11); } cc.stroke(); cc.restore(); });
            schein(cc, sd1(sx) * 28, -100, 60, '#bcd2ff', 0.22);
        } });
    });
}
function eule(c, x, y, s, o = {}) {
    const dr = o.dreh ?? 0, lid = o.lid ?? 0, atem = o.atem ?? 0, sx = o.sx ?? 0.5, A = 1 + 0.012 * SN(PI2 * atem);
    const F = { oben: '#94775a', unten: '#4c3a29', schatten: '#271c12', licht: '#c3d6f5', haar: '#6e573d', sx, sy: -0.8, fx: 0, fy: 0.5, y0: -120, y1: 0, haarLaenge: 4, abstand: 3.5, sh: 5 };
    c.save(); c.translate(x, y); c.scale(s, s);
    // Füße
    [-13, 13].forEach(dx => { ellipse(c, dx, -6, 10, 9, '#a99a7a'); c.strokeStyle = '#26211b'; c.lineWidth = 2.3; c.lineCap = 'round'; c.beginPath(); for (let i = -1; i <= 1; i++) { c.moveTo(dx + i * 5, 2); c.lineTo(dx + i * 6.5, 7); } c.stroke(); });
    // Körper mit Flügeln (Sprite, atmet)
    c.save(); c.translate(0, 0); c.scale(1, A); zeige(c, eulenRumpf(sx)); c.restore();
    // Kopf (dreht sich seitlich, schmaler wenn weggedreht)
    c.save(); c.translate(dr * 7, -124 + (o.hoch || 0)); c.rotate(o.nick ?? 0);
    const kw = 1 - 0.16 * Math.abs(dr);
    pelz(c, [[0, 0, 38 * kw, 33], [0, 10, 30 * kw, 24]], { ...F, y0: -36, y1: 30, sh: 4, abstand: 3.2 });
    // Gesichtsschleier
    [-1, 1].forEach(sd => {
        const cx = sd * 16 * kw + dr * 9 * (sd === Math.sign(dr || 1) ? 0.6 : 1.1), rx = (18 + (sd === Math.sign(dr) ? -2 : 0.6 * Math.abs(dr) * -4)) * kw;
        ellipse(c, cx, 2, rx, 22, '#d9c7a4'); c.strokeStyle = '#4a3624'; c.lineWidth = 2.2; c.beginPath(); c.ellipse(cx, 2, rx, 22, 0, 0, PI2); c.stroke();
        ellipse(c, cx, 2, rx * 0.75, 17, '#e4d5b7', 0, 0.55);
    });
    // Augen
    [-1, 1].forEach(sd => {
        const cx = sd * 15.5 * kw + dr * 9 * (sd === Math.sign(dr || 1) ? 0.4 : 1.0), rr = 8.8 * (sd === Math.sign(dr) ? 1.0 - 0.18 * Math.abs(dr) : 1);
        ellipse(c, cx, 0, rr, rr * (1 - 0.1), '#0a0b10');
        ellipse(c, cx - rr * 0.28, -rr * 0.35, rr * 0.3, rr * 0.28, '#ffffff', 0, 0.92); ellipse(c, cx + rr * 0.3, rr * 0.3, rr * 0.14, rr * 0.12, '#8fa8d8', 0, 0.8);
        if (lid > 0.02) { c.save(); c.beginPath(); c.ellipse(cx, 0, rr * 1.05, rr * 1.05, 0, 0, PI2); c.clip(); c.fillStyle = '#7a6045'; c.fillRect(cx - rr * 1.2, -rr * 1.2, rr * 2.4, rr * 2.4 * lid); c.restore(); }
        // Braue
        c.strokeStyle = '#efe6d2'; c.lineWidth = 2.6; c.lineCap = 'round'; c.globalAlpha = 0.85; c.beginPath(); c.moveTo(cx - rr * 0.9, -rr * 1.25); c.quadraticCurveTo(cx, -rr * 1.9, cx + rr * 0.8, -rr * 1.2); c.stroke(); c.globalAlpha = 1;
    });
    // Schnabel
    const bx = dr * 8;
    c.beginPath(); c.moveTo(bx - 4.5, 4); c.quadraticCurveTo(bx, 0, bx + 4.5, 4); c.quadraticCurveTo(bx + 3, 11, bx, 15); c.quadraticCurveTo(bx - 3, 11, bx - 4.5, 4); c.fillStyle = '#cdbf8c'; c.fill(); c.strokeStyle = '#5a4d30'; c.lineWidth = 0.9; c.stroke();
    c.restore();
    c.restore();
}
const sd1 = (v) => (v < 0 ? -1 : 1);
function eulenFlug(c, x, y, s, t, a = 0.95) {          // Silhouette im Flug, Flügelschlag
    const sch = SN(t * 4.4), up = sch * 0.5, lw = 96 * s;
    c.save(); c.translate(x, y); c.globalAlpha = a;
    const f = '#0b0f17', rim = 'rgba(205,222,255,0.55)';
    [-1, 1].forEach(sd => {
        c.save(); c.scale(sd, 1);
        c.beginPath(); c.moveTo(4 * s, -8 * s);
        c.bezierCurveTo(lw * 0.3, (-34 - up * 40) * s, lw * 0.7, (-34 - up * 70) * s, lw * 1.05, (-14 - up * 96) * s);
        c.lineTo(lw * 1.08, (-4 - up * 92) * s);
        for (let i = 0; i < 6; i++) { const q = i / 6; c.lineTo(lw * (1.0 - q * 0.8), (-2 - up * 90 * (1 - q) + 8 + q * 20) * s); c.lineTo(lw * (0.94 - q * 0.8), (-2 - up * 90 * (1 - q) + 2 + q * 20) * s); }
        c.lineTo(4 * s, 26 * s); c.closePath(); c.fillStyle = f; c.fill(); c.strokeStyle = rim; c.lineWidth = 1.2; c.stroke(); c.restore();
    });
    c.beginPath(); c.ellipse(0, 8 * s, 17 * s, 28 * s, 0, 0, PI2); c.fillStyle = f; c.fill();
    c.beginPath(); c.arc(0, -22 * s, 14 * s, 0, PI2); c.fill();
    c.restore();
}

// ---------------- Gemeinsame Bildbausteine der Szenen ----------------
function sp(c, x, y, r, f, a = 1) { c.save(); c.globalAlpha = a; c.fillStyle = f; c.beginPath(); c.arc(x, y, r, 0, PI2); c.fill(); c.restore(); }
function hang(c, pts, fuellung, strich, breite = 2) { vieleck(c, pts, fuellung, strich, breite); }
function bodenSaum(e, y, farbe, hoehe = 40) { e.fillStyle = verlauf(e, 0, y, 0, y + hoehe, [[0, mitAlpha(farbe, 0.0)], [1, mitAlpha(farbe, 0.8)]]); e.fillRect(-100, y, B + 200, hoehe); }
function schneeFleck(e, x, y, rx, ry, a = 1, farbe = '#eef4fa', schat = '#aebdd2') {
    const blob = (dx, dy, k, f) => { e.beginPath(); const n = 14; for (let i = 0; i <= n; i++) { const w = i / n * PI2, r = 1 + 0.2 * SN(w * 3 + x * 0.07) + 0.12 * SN(w * 5 + y * 0.11), px = x + dx + CS(w) * rx * k * r, py = y + dy + SN(w) * ry * k * (0.8 + 0.2 * r); i ? e.lineTo(px, py) : e.moveTo(px, py); } e.closePath(); e.fillStyle = f; e.fill(); };
    e.save(); e.globalAlpha = a; blob(0, ry * 0.25, 1, schat); blob(-rx * 0.03, -ry * 0.1, 0.94, farbe); e.restore();
}
function blume(e, x, y, r, farbe, mitte = '#f6e27a', n = 6) {
    e.fillStyle = farbe; for (let i = 0; i < n; i++) { const a = i / n * PI2; e.beginPath(); e.ellipse(x + CS(a) * r * 0.6, y + SN(a) * r * 0.4, r * 0.5, r * 0.22, a, 0, PI2); e.fill(); }
    e.fillStyle = mitte; e.beginPath(); e.arc(x, y, r * 0.2, 0, PI2); e.fill();
}
function stamm(e, x, y, h, w, farbe, licht, saat = 1) {      // dicker, dunkler Baumstamm im Vordergrund mit Rindenstruktur und Randlicht
    e.fillStyle = verlauf(e, x - w, 0, x + w, 0, [[0, licht], [0.18, farbe], [1, dunkler(farbe, 0.5)]]);
    e.beginPath(); e.moveTo(x - w * 0.55, y); e.quadraticCurveTo(x - w * 0.5, y - h * 0.5, x - w * 0.38, y - h); e.lineTo(x + w * 0.4, y - h); e.quadraticCurveTo(x + w * 0.5, y - h * 0.5, x + w * 0.6, y); e.closePath(); e.fill();
    e.strokeStyle = dunkler(farbe, 0.55); e.lineWidth = 1.6; e.globalAlpha = 0.6; e.beginPath();
    for (let i = 0; i < 18; i++) { const xx = x - w * 0.4 + hash(i + saat) * w * 0.8, y0 = y - h * hash(i * 2.3 + saat), l = h * (0.05 + 0.18 * hash(i * 4.1)); e.moveTo(xx, y0); e.quadraticCurveTo(xx + (hash(i) - 0.5) * 6, y0 - l / 2, xx + (hash(i * 1.7) - 0.5) * 5, y0 - l); }
    e.stroke(); e.globalAlpha = 1;
}

// ---------------- Titel und Schluss ----------------
function titel(c, t) {
    const z = 1 + 0.07 * weich(0, 5.5, t);
    kamera(c, { x: B / 2, y: 330, zoom: z }, (k) => {
        k.drawImage(ebene('zveri-titel-bg', (e) => {
            himmel(e, '#16394f', '#f0b868', 380);
            e.fillStyle = verlauf(e, 0, 200, 0, 380, [[0, 'rgba(255,190,110,0)'], [1, 'rgba(255,200,120,0.55)']]); e.fillRect(0, 200, B, 180);
            schein(e, 512, 326, 360, '#ffd48a', 0.9); sp(e, 512, 330, 34, '#fff1c8');
            waldreihe(e, { y: 380, h: 120, n: 40, farbe: '#7d8f9a', saat: 2, mischen: '#d7b88a' });
            waldreihe(e, { y: 410, h: 170, n: 26, farbe: '#4d6670', saat: 4 });
            e.fillStyle = '#e9c28a'; e.globalAlpha = 0.25; e.fillRect(0, 380, B, 40); e.globalAlpha = 1;
            waldreihe(e, { y: 470, h: 250, n: 15, farbe: '#223a3d', saat: 7 });
            e.fillStyle = verlauf(e, 0, 430, 0, H, [[0, '#1f3235'], [1, '#0e1a1c']]); e.fillRect(0, 440, B, H);
        }, B, H), 0, 0);
        nebel(k, 330, t, { hoehe: 120, farbe: '#ffe2b4', alpha: 0.5, tempo: 7, saat: 4 });
        strahlen(k, t, { x: 380, n: 7, winkel: 0.25, breite: 60, laenge: 420, farbe: '#ffe2a0', alpha: 0.16, y: 300 });
        nebel(k, 400, t, { hoehe: 140, farbe: '#c9d9d6', alpha: 0.42, tempo: 12, saat: 9 });
        waldreihe(k, { y: 560, h: 330, n: 7, farbe: '#0f1c1e', saat: 11 });
        // Vogelschwarm
        for (let i = 0; i < 9; i++) { const x = 700 - t * 40 + i * 18 + SN(i) * 10, y = 240 + SN(i * 2.1) * 20 + i * 4, f = SN(t * 8 + i); k.strokeStyle = '#1a2a2e'; k.lineWidth = 1.6; k.beginPath(); k.moveTo(x - 6, y - f * 3); k.quadraticCurveTo(x - 2, y - 4, x, y); k.quadraticCurveTo(x + 2, y - 4, x + 6, y - f * 3); k.stroke(); }
    });
    staub(c, t, { n: 30, saat: 2, wind: 6, alpha: 0.5 });
    const a = weich(0.7, 1.9, t), a2 = weich(1.3, 2.4, t);
    c.save(); c.globalAlpha = a2 * 0.9; schrift(c, 'ФИЛЬМ  О  ПРИРОДЕ', B / 2, 168, 20, '#f6e6c0', { font: 'Manrope', dick: 600, sperr: 8 });
    c.fillStyle = '#f6e6c0'; const lw = 280 * weich(1.6, 2.8, t); c.fillRect(B / 2 - lw, 186, lw * 2, 1.5); c.restore();
    c.save(); c.globalAlpha = a; c.translate(0, (1 - a) * 10);
    schrift(c, 'Жизнь ле́са', B / 2 + 3, 253, 104, 'rgba(10,20,20,0.55)', { font: '"Playfair Display"', dick: 800 });
    schrift(c, 'Жизнь ле́са', B / 2, 250, 104, '#fbf0d4', { font: '"Playfair Display"', dick: 800 });
    c.restore();
    filmlook(c, t, { vig: 0.55, kornA: 0.06 });
}
function schluss(c, t) {
    c.fillStyle = '#0c1514'; c.fillRect(0, 0, B, H);
    schein(c, 512, 260, 380, '#2d5a4a', 0.5);
    nebel(c, 260, t, { hoehe: 180, farbe: '#9fc0b4', alpha: 0.18, tempo: 6, saat: 4 });
    c.globalAlpha = Math.min(1, t / 0.7); schrift(c, 'Конец', B / 2, 250, 96, '#f3e7c6', { font: '"Playfair Display"', dick: 800 });
    c.globalAlpha = 1; filmlook(c, t, { vig: 0.6 });
}

// ================= Szene: Frühling – Bärin mit Jungen (zwei Sätze, durchlaufende Zeit) =================
function baerinHimmel(e) {
    himmel(e, '#86aec9', '#fbe6b4', 380);
    e.fillStyle = verlauf(e, 0, 230, 0, 400, [[0, 'rgba(255,214,150,0)'], [1, 'rgba(255,208,140,0.6)']]); e.fillRect(0, 230, B, 170);
    schein(e, 120, 300, 360, '#ffd58e', 0.85); sp(e, 118, 306, 30, '#fff4d2');
    // weiche Frühlingswolken
    for (let i = 0; i < 6; i++) { const x = 150 + i * 170 + hash(i) * 40, y = 90 + hash(i * 3) * 80; for (let k = 0; k < 5; k++) ellipse(e, x + k * 28, y + SN(k) * 6, 60 - k * 5, 15, '#fff2da', 0, 0.28); }
}
function baerin(c, t, szene) {
    const cam = -34 * weich(0, 16, t);
    schicht(c, 'ba-himmel', 0, cam, baerinHimmel);
    schicht(c, 'ba-fern', 0.1, cam, (e) => { waldreihe(e, { y: 345, h: 160, n: 40, farbe: '#a1b6b6', saat: 3, mischen: '#e8c995', x0: -80, x1: B + 80 }); });
    nebel(c, 255, t, { hoehe: 110, farbe: '#fbe3b8', alpha: 0.4, tempo: 5, saat: 2, ver: cam * 0.1 });
    schicht(c, 'ba-mitte', 0.24, cam, (e) => {
        waldreihe(e, { y: 392, h: 230, n: 22, farbe: '#5d7f78', saat: 8, x0: -80, x1: B + 80, mischen: '#2f4a4c' });
        for (let i = 0; i < 9; i++) birkenstamm(e, 40 + i * 120 + hash(i) * 50, 400, 190 + hash(i + 4) * 80, 8 + hash(i) * 4, { saat: i + 2, krone: true, kronenFarbe: '#c8d884', rinde: '#dad6c8' });
    });
    nebel(c, 330, t, { hoehe: 100, farbe: '#efe0c0', alpha: 0.3, tempo: 9, saat: 5, ver: cam * 0.3 });
    strahlen(c, t, { x: 40, n: 6, winkel: 0.6, breite: 54, laenge: 520, farbe: '#ffe3a2', alpha: 0.13, y: 0 });
    // Boden, Höhle (hinten)
    schicht(c, 'ba-welt', 1, cam, (e) => {
        e.fillStyle = verlauf(e, 0, 380, 0, H, [[0, '#788553'], [0.35, '#5b6a3c'], [1, '#3a4529']]); e.fillRect(-100, 392, B + 200, H);
        // Hügel mit Höhle rechts
        hang(e, [[640, 400], [690, 350], [730, 296], [790, 244], [870, 196], [960, 164], [1114, 150], [1114, 400]], '#59492f');
        hang(e, [[640, 400], [690, 350], [730, 296], [790, 244], [870, 196], [960, 164], [1030, 152], [960, 190], [880, 232], [820, 280], [770, 330], [720, 372]], '#7a6741');
        e.fillStyle = '#6f8140'; e.beginPath(); e.moveTo(690, 352); e.quadraticCurveTo(760, 250, 960, 164); e.lineTo(1114, 150); e.lineTo(1114, 190); e.quadraticCurveTo(900, 220, 790, 300); e.closePath(); e.fill();
        // Höhleneingang: dunkel
        const hoehle = [[738, 330], [748, 312], [790, 296], [860, 286], [950, 278], [1114, 268], [1114, 446], [736, 446]];
        e.fillStyle = '#0a0705'; e.beginPath(); hoehle.forEach(([x, y], i) => (i ? e.lineTo(x, y) : e.moveTo(x, y))); e.closePath(); e.fill();
        e.fillStyle = verlauf(e, 736, 0, 900, 0, [[0, 'rgba(58,40,26,0.9)'], [1, 'rgba(10,7,5,0)']]); e.fillRect(736, 300, 200, 146);
        // Schneereste und Moos auf dem Hügel
        schneeFleck(e, 842, 228, 44, 9, 0.9); schneeFleck(e, 930, 186, 36, 7, 0.9); schneeFleck(e, 748, 292, 22, 5, 0.9);
        for (let i = 0; i < 7; i++) fichte(e, 770 + i * 52 + hash(i) * 20, 262 - i * 14 + hash(i + 3) * 10, 110 + hash(i * 2) * 30, '#385046', { dunkelA: 0.18 });
        // Waldboden: Streifen, Laubreste, Gras
        gras(e, -90, B + 90, 398, 450, 360, ['#8d9a5a', '#6b7c42', '#a2a468'], 5, 15);
        e.fillStyle = 'rgba(120,86,44,0.35)'; for (let i = 0; i < 80; i++) { e.beginPath(); e.ellipse(-80 + hash(i) * (B + 160), 400 + hash(i * 2) * 50, 5 + hash(i + 1) * 7, 2 + hash(i + 5) * 2.5, hash(i) * 3, 0, PI2); e.fill(); }
        // Schmelzwasser-Pfütze mit Himmelsspiegelung
        const g = e.createLinearGradient(0, 424, 0, 452); g.addColorStop(0, '#d8e6e6'); g.addColorStop(1, '#8fb0b8'); e.fillStyle = g; e.beginPath(); e.ellipse(220, 440, 90, 9, 0, 0, PI2); e.fill();
        e.strokeStyle = 'rgba(255,255,255,0.6)'; e.lineWidth = 1.5; e.beginPath(); e.ellipse(220, 439, 70, 6, 0, 3.6, 5.6); e.stroke();
        // Blausterne (Scilla) und Schneeglöckchen
        for (let i = 0; i < 46; i++) { const x = -60 + hash(i * 3) * (B + 120), y = 410 + hash(i * 7) * 36; if (x > 700 && x < 1000 && y < 450) continue; blume(e, x, y, 3 + y * 0.004 * 0, '#5d86d6', '#e8e6ff', 6); }
        for (let i = 0; i < 14; i++) { const x = 40 + hash(i * 9) * 500, y = 416 + hash(i * 5) * 30; e.strokeStyle = '#5a7a3a'; e.lineWidth = 1.5; e.beginPath(); e.moveTo(x, y); e.lineTo(x, y - 12); e.stroke(); sp(e, x, y - 13, 2.6, '#f6f6ee'); }
        // Baumstumpf-Stamm, vermodert
        const lg = e.createLinearGradient(0, 404, 0, 438); lg.addColorStop(0, '#8a6b4a'); lg.addColorStop(1, '#4a3626');
        e.fillStyle = lg; e.beginPath(); e.moveTo(244, 438); e.quadraticCurveTo(236, 414, 262, 410); e.lineTo(392, 408); e.quadraticCurveTo(414, 412, 408, 438); e.closePath(); e.fill();
        e.fillStyle = '#b9a07a'; e.beginPath(); e.ellipse(258, 421, 8, 14, 0, 0, PI2); e.fill();
        e.strokeStyle = 'rgba(40,28,18,0.5)'; e.lineWidth = 1.2; for (let i = 0; i < 12; i++) { e.beginPath(); e.moveTo(272 + i * 11, 411); e.lineTo(268 + i * 11 + hash(i) * 6, 436); e.stroke(); }
        e.fillStyle = 'rgba(110,140,70,0.8)'; for (let i = 0; i < 12; i++) { e.beginPath(); e.ellipse(270 + i * 11, 410, 7, 3, 0, 0, PI2); e.fill(); }
    });
    // Tiere
    const sx = 0.7, dir = -1, S = 56, s = 0.95, D = S * s / 0.6;
    const bx = lerp(905, 470, weich(0.4, 12.6, t)), halt = weich(11.4, 13.0, t);
    const graben = weich(12.6, 14.2, t) * (0.5 + 0.5 * SN(t * 2.4)), tief = weich(12.8, 14.4, t);
    const c1x = lerp(900, 612, weich(4.0, 14.0, t)), c2x = lerp(905, 700, weich(6.4, 15.0, t));
    c.save();
    bodenSchatten(c, bx, 441, 130, 12, 0.35);
    baer(c, bx, 438, s, { dir, p: Math.abs(905 - bx) / D, S, halt, kopf: lerp(0.3 + 0.05 * SN(t * 1.6), 1.0, tief) + 0.05 * SN(t * 3) * tief, atem: t * 0.35, sx: dir * -sx,
        fuesse: tief > 0.3 ? [[BFS[0] + 14 + 18 * graben, -10 - 28 * Math.max(0, SN(t * 3.2))], null, null, null] : null, ohr: SN(t * 0.9) });
    // Jungtier 1 – folgt, schnuppert später
    const s1 = 0.5, d1 = 34 * s1 / 0.6;
    bodenSchatten(c, c1x, 443, 68, 7, 0.3);
    baer(c, c1x, 443, s1, { dir, jung: true, fein: 1.7, p: Math.abs(900 - c1x) / d1, S: 34, halt: weich(13, 14.4, t), kopf: lerp(0.35, 0.85 + 0.2 * SN(t * 2.1), weich(13.2, 14.6, t)), atem: t * 0.7, sx: dir * -sx });
    // Jungtier 2 – hüpft
    const s2 = 0.46, d2 = 34 * s2 / 0.6, u = ((t - 15.2) * 0.8) % 1, hop = t > 15.2 && u < 0.62 ? SN(PI * u / 0.62) : 0, luft = Math.min(1, hop * 4);
    bodenSchatten(c, c2x, 442, 64 - hop * 10, 6.5, 0.3 - hop * 0.1);
    baer(c, c2x, 442, s2, { dir, jung: true, fein: 1.7, p: Math.abs(905 - c2x) / d2, S: 34, halt: weich(14, 15.2, t), hoch: hop * 26, kopf: 0.4 - hop * 0.3, atem: t * 0.8, sx: dir * -sx,
        fuesse: luft > 0.05 ? [[BFS[0] + 4 + 26 * luft, -10 - 20 * luft], [BFS[0] + 16 + 34 * luft, -10 - 14 * luft], [BHP[0] - 4 - 24 * luft, -10 - 18 * luft], [BHP[0] + 10 - 14 * luft, -10 - 22 * luft]] : null });
    c.restore();
    // Dunkelheit in der Höhle über den Tieren
    c.save(); c.translate(-cam, 0);
    const dk = c.createLinearGradient(742, 0, 960, 0); dk.addColorStop(0, 'rgba(8,5,3,0)'); dk.addColorStop(0.55, 'rgba(8,5,3,0.78)'); dk.addColorStop(1, 'rgba(8,5,3,1)');
    c.fillStyle = dk; c.fillRect(742, 262, 400, 190); c.restore();
    // Vordergrund: Wurzeln vor der Höhle, Stämme, Gräser
    schicht(c, 'ba-vorn', 1, cam, (e) => {
        hang(e, [[736, 336], [744, 312], [790, 296], [860, 286], [950, 278], [1114, 268], [1114, 300], [1000, 316], [930, 318], [860, 326], [800, 330], [760, 346]], '#3c2c1d');
        e.strokeStyle = '#2a1e14'; e.lineCap = 'round'; for (let i = 0; i < 16; i++) { const x = 748 + i * 24 + hash(i) * 10, y = 316 - Math.min(40, i * 2) * 0, l = 26 + hash(i * 2) * 60; e.lineWidth = 2.5 - hash(i) * 1.3; e.beginPath(); e.moveTo(x, y + 4); e.bezierCurveTo(x + 4, y + l * 0.4, x - 6, y + l * 0.7, x + (hash(i + 3) - 0.5) * 16, y + l); e.stroke(); }
        e.strokeStyle = 'rgba(255,230,160,0.5)'; e.lineWidth = 1.6; e.beginPath(); e.moveTo(738, 334); e.quadraticCurveTo(760, 300, 860, 288); e.stroke();
        for (let i = 0; i < 10; i++) { const x = 770 + i * 26, y = 330 + hash(i) * 20; e.fillStyle = 'rgba(190,225,255,0.7)'; e.beginPath(); e.ellipse(x, y + (i % 3) * 14, 1.5, 3, 0, 0, PI2); e.fill(); }
    });
    schicht(c, 'ba-rahmen', 1.3, cam, (e) => {
        stamm(e, 20, H + 40, 640, 72, '#201a14', '#6a5a3c', 3); stamm(e, 1010, H + 30, 600, 56, '#1e1913', '#7a6644', 7);
        gras(e, -90, 140, 480, 580, 90, ['#2a3a1e', '#3c5026'], 4, 46); gras(e, 880, 1110, 480, 580, 90, ['#2a3a1e', '#3c5026'], 6, 46);
    });
    staub(c, t, { n: 46, saat: 3, wind: 9, farbe: '#fff0c0', alpha: 0.75, y0: 120, y1: 440 });
    ortsschild(c, 'ВЕСНА', t);
    filmlook(c, t, { vig: 0.5, kornA: 0.05, farbe: '#1a0f08' });
}

// ================= Szene: Sommer – Elch im Fluss =================
function schilf(e, x, y, h, farbe, kolben, saat) {
    e.strokeStyle = farbe; e.lineWidth = 2.2; e.lineCap = 'round';
    for (let i = 0; i < 7; i++) {
        const dx = (hash(saat + i) - 0.5) * 60, hh = h * (0.6 + 0.4 * hash(saat * 2 + i));
        e.beginPath(); e.moveTo(x + i * 5, y); e.quadraticCurveTo(x + i * 5 + dx * 0.2, y - hh * 0.6, x + i * 5 + dx, y - hh); e.stroke();
        if (kolben && i % 2 === 0) { e.lineWidth = 6.5; e.strokeStyle = '#3b2a1e'; e.beginPath(); e.moveTo(x + i * 5 + dx * 0.97, y - hh * 0.97); e.lineTo(x + i * 5 + dx * 1.02, y - hh * 0.8); e.stroke(); e.lineWidth = 2.2; e.strokeStyle = farbe; }
    }
}
function losMaul(x, y, s, dir, k) {
    const m = elchPose(k).maul;
    return [x + dir * s * m[0], y + s * m[1]];
}
function los(c, t) {
    const cam = -26 * weich(0, 9, t), WS = 412;
    schicht(c, 'lo-himmel', 0, cam, (e) => {
        himmel(e, '#78a3c2', '#ffe2b0', 330);
        e.fillStyle = verlauf(e, 0, 200, 0, 340, [[0, 'rgba(255,200,130,0)'], [1, 'rgba(255,196,120,0.65)']]); e.fillRect(0, 200, B, 140);
        schein(e, 800, 300, 420, '#ffd08a', 0.9); sp(e, 800, 304, 28, '#fff3cf');
        for (let i = 0; i < 5; i++) { const x = 60 + i * 230 + hash(i) * 60, y = 70 + hash(i + 2) * 90; for (let k = 0; k < 6; k++) ellipse(e, x + k * 30, y + SN(k) * 5, 70 - k * 6, 14, '#fff0dc', 0, 0.3); }
    });
    schicht(c, 'lo-fern', 0.08, cam, (e) => { waldreihe(e, { y: 352, h: 150, n: 40, farbe: '#9cb0b0', saat: 12, mischen: '#f0cc98', x0: -80, x1: B + 80 }); });
    nebel(c, 280, t, { hoehe: 100, farbe: '#fde4b8', alpha: 0.45, tempo: 4, saat: 3, ver: cam * 0.1 });
    schicht(c, 'lo-mitte', 0.2, cam, (e) => {
        waldreihe(e, { y: 376, h: 210, n: 20, farbe: '#5e8076', saat: 14, mischen: '#31503f', x0: -80, x1: B + 80 });
        for (let i = 0; i < 6; i++) birkenstamm(e, 80 + i * 190 + hash(i) * 70, 380, 170 + hash(i) * 80, 9, { saat: i + 9, krone: true, kronenFarbe: '#88b24c', rinde: '#e2ded0' });
        e.fillStyle = verlauf(e, 0, 360, 0, 392, [[0, '#9db269'], [1, '#5d7a3e']]); e.fillRect(-100, 366, B + 200, 30);
        for (let i = 0; i < 40; i++) sp(e, -80 + hash(i * 3) * (B + 160), 372 + hash(i * 5) * 16, 1.6 + hash(i) * 1.4, hash(i) > 0.5 ? '#f3e060' : '#ffffff');
    });
    // Fluss
    const fluss = (e) => {
        e.fillStyle = verlauf(e, 0, 384, 0, H, [[0, '#f1cf9c'], [0.12, '#b4bfae'], [0.45, '#4d7a7d'], [1, '#233f48']]); e.fillRect(-100, 384, B + 200, H);
        schein(e, 800, 410, 220, '#ffe4b0', 0.35);
        e.fillStyle = '#3a5532'; e.fillRect(-100, 376, B + 200, 10);
    };
    schicht(c, 'lo-fluss', 1, cam, fluss);
    // glitzernde Wellen
    c.save(); c.translate(-cam, 0);
    const z = zufall(7); c.fillStyle = '#fff1d0';
    for (let i = 0; i < 70; i++) { const f = z(), y = 392 + f * f * 120, w = 14 + f * 80, x = ((z(-100, B + 100) + t * (4 + f * 12)) % (B + 200)) - 100; c.globalAlpha = (0.15 + 0.35 * (1 - f)) * (0.5 + 0.5 * SN(t * 1.5 + i)); c.fillRect(x, y, w, 1.2 + f * 2); }
    c.globalAlpha = 1;
    // Elch
    const ex = 540, ey = 466, s = 1.0, dir = -1;
    const u = (t % 10) / 10, runter = weich(0.17, 0.3, u) * (1 - weich(0.5, 0.64, u)), k = lerp(0.1 + 0.04 * SN(t * 0.8), 1.3, runter);
    const kauen = weich(0.62, 0.7, u) * (1 - weich(0.97, 1, u)) + (u < 0.14 ? 1 : 0);
    bodenSchatten(c, ex, 396, 170, 7, 0.0);
    elch(c, ex, ey, s, { dir, k, atem: t * 0.3, kau: kauen, ohr: SN(t * 1.2) });
    // Spiegelbild
    c.save(); c.beginPath(); c.rect(0, WS, B, 200); c.clip(); c.globalAlpha = 0.24;
    c.translate(ex, 2 * WS - ey); c.scale(dir * s, -s); zeige(c, elchKoerper()); c.restore();
    c.restore();
    // Wasser vor den Beinen: Fluss noch einmal, durchscheinend
    c.save(); c.beginPath(); c.rect(0, WS, B, H - WS); c.clip(); c.globalAlpha = 0.55; schicht(c, 'lo-fluss', 1, cam, fluss); c.restore();
    c.save(); c.translate(-cam, 0);
    c.strokeStyle = 'rgba(255,240,200,0.7)'; c.lineWidth = 1.5; c.beginPath(); for (let i = 0; i < 9; i++) { const rr = 40 + i * 24, a = 0.5 * SN(t * 1.4 + i); c.moveTo(ex - rr, WS + 6 + i * 2 + a); c.lineTo(ex + rr * 0.8, WS + 6 + i * 2 - a); } c.stroke();
    // Ringe am Maul, Wasserpflanzen und Tropfen
    const [mx, my] = losMaul(ex, ey, s, dir, k);
    if (my > WS - 6) { for (let i = 0; i < 3; i++) { const f = ((t * 0.6 + i / 3) % 1); c.strokeStyle = `rgba(255,248,225,${0.65 * (1 - f)})`; c.lineWidth = 1.4; c.beginPath(); c.ellipse(mx, WS + 8, 12 + f * 56, 3 + f * 9, 0, 0, PI2); c.stroke(); } }
    if (runter < 0.45 && u > 0.55) {
        const q = weich(0.56, 0.68, u) * (1 - weich(0.9, 1, u));
        c.strokeStyle = '#3f7d3a'; c.lineWidth = 2.4; c.lineCap = 'round';
        for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(mx - 2 + i * 2, my - 2); c.quadraticCurveTo(mx - 6 + i * 3 + SN(t * 3 + i) * 3, my + 12 * q, mx - 10 + i * 5, my + (22 + i * 4) * q); c.stroke(); }
        for (let i = 0; i < 6; i++) { const f = ((t * 1.3 + i * 0.37) % 1), dy = f * f * 60; c.fillStyle = `rgba(235,245,255,${0.9 * (1 - f)})`; c.beginPath(); c.ellipse(mx - 6 + i * 3 + (i % 2) * 6, my + 16 + dy, 1.4, 2.6, 0, 0, PI2); c.fill(); }
    }
    c.restore();
    // Libellen
    for (let i = 0; i < 2; i++) { const x = 200 + i * 380 + SN(t * 0.7 + i * 3) * 60, y = 330 + SN(t * 0.9 + i) * 30; c.strokeStyle = '#1a2a30'; c.lineWidth = 2; c.beginPath(); c.moveTo(x - 8, y); c.lineTo(x + 9, y); c.stroke(); c.fillStyle = 'rgba(230,245,255,0.55)'; const fl = SN(t * 40 + i) * 3; c.beginPath(); c.ellipse(x - 1, y - 4 - fl, 9, 2.4, -0.2, 0, PI2); c.ellipse(x - 1, y + 4 + fl, 9, 2.4, 0.2, 0, PI2); c.fill(); }
    nebel(c, 352, t, { hoehe: 70, farbe: '#fff0d0', alpha: 0.5, tempo: 7, saat: 11, ver: cam * 0.5 });
    nebel(c, 392, t, { hoehe: 60, farbe: '#f5ead0', alpha: 0.28, tempo: 10, saat: 6, ver: cam * 0.8 });
    strahlen(c, t, { x: 560, n: 6, winkel: -0.45, breite: 60, laenge: 500, farbe: '#ffe3a2', alpha: 0.13, y: 0 });
    schicht(c, 'lo-vorn', 1.25, cam, (e) => {
        schilf(e, -50, 590, 330, '#35502a', true, 3); schilf(e, 60, 600, 250, '#40602f', true, 9); schilf(e, 900, 600, 340, '#35502a', true, 5); schilf(e, 980, 590, 260, '#47683a', true, 12);
        for (let i = 0; i < 4; i++) { const x = 140 + i * 90, y = 520 + (i % 2) * 24; ellipse(e, x, y, 52, 11, '#2c5a35'); ellipse(e, x - 4, y - 2, 46, 8, '#3b7544'); }
        blume(e, 230, 516, 14, '#fdf6f0', '#f4d24a', 9);
    });
    staub(c, t, { n: 36, saat: 8, wind: 6, farbe: '#fff3c8', alpha: 0.7, y0: 150, y1: 420 });
    ortsschild(c, 'ЛЕТО', t);
    filmlook(c, t, { vig: 0.48, kornA: 0.05, farbe: '#10180f' });
}

// ================= Szene: Herbst – Igel im Laub =================
function blatt(c, x, y, r, rot, farbe, a = 1) {
    c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha = a; c.fillStyle = farbe;
    c.beginPath(); c.moveTo(-r, 0); c.quadraticCurveTo(-r * 0.2, -r * 0.62, r, 0); c.quadraticCurveTo(-r * 0.2, r * 0.62, -r, 0); c.fill();
    c.strokeStyle = 'rgba(60,30,10,0.4)'; c.lineWidth = Math.max(0.6, r * 0.07); c.beginPath(); c.moveTo(-r, 0); c.lineTo(r * 0.8, 0); c.stroke(); c.restore();
}
const HERBST = ['#d9772b', '#c2451f', '#e8b030', '#a8541f', '#d89a2a', '#8a3a18', '#e06a22'];
function fallLaub(c, t, n, saat, gr, alpha, y0 = -20, y1 = H + 20) {
    const z = zufall(saat);
    for (let i = 0; i < n; i++) {
        const sp = z(22, 46), x0 = z(0, B), ph = z(0, 6.3), y = y0 + ((z(0, y1 - y0) + t * sp) % (y1 - y0)), x = ((x0 + SN(t * 0.8 + ph) * 40 + t * 10) % (B + 60) + B + 60) % (B + 60) - 30;
        blatt(c, x, y, gr * z(0.7, 1.3), SN(t * 1.6 + ph) * 1.2 + ph, HERBST[i % HERBST.length], alpha);
    }
}
function kaefer(c, x, y, s, t, lauf = 1) {
    c.save(); c.translate(x, y); c.scale(s, s);
    c.strokeStyle = '#120d0a'; c.lineWidth = 1.2; c.lineCap = 'round'; c.beginPath();
    for (let i = 0; i < 3; i++) { const w = SN(t * 14 * lauf + i * 2) * 2.2; c.moveTo(-3 + i * 4, -3); c.lineTo(-5 + i * 4 + w, 1); c.moveTo(-3 + i * 4, -3); c.lineTo(-1 + i * 4 - w, 1); }
    c.moveTo(11, -5); c.quadraticCurveTo(15, -10, 17, -9); c.moveTo(11, -5); c.quadraticCurveTo(16, -6, 18, -4); c.stroke();
    ellipse(c, 0, -5, 11, 6.5, '#1f4a38'); ellipse(c, 0, -5, 11, 6.5, '#0d1814', 0, 0.35); ellipse(c, -2, -7.5, 6, 2.2, '#8cc8b0', -0.1, 0.55); ellipse(c, 10, -5, 4, 3.4, '#10130f');
    c.strokeStyle = '#0a1210'; c.lineWidth = 0.9; c.beginPath(); c.moveTo(-10, -5); c.lineTo(9, -5); c.stroke();
    c.restore();
}
function fliegenpilz(e, x, y, s) {
    e.save(); e.translate(x, y); e.scale(s, s);
    e.fillStyle = verlauf(e, -8, 0, 8, 0, [[0, '#e8dcc0'], [1, '#b8a888']]); e.beginPath(); e.moveTo(-6, 0); e.quadraticCurveTo(-5, -20, -4, -34); e.lineTo(4, -34); e.quadraticCurveTo(5, -20, 6, 0); e.fill();
    ellipse(e, 0, -34, 7, 3, '#fff6e2', 0, 0.9);
    e.fillStyle = verlauf(e, -26, 0, 26, 0, [[0, '#e8472a'], [0.5, '#c4281a'], [1, '#6e1410']]); e.beginPath(); e.moveTo(-28, -34); e.bezierCurveTo(-30, -62, 30, -62, 28, -34); e.quadraticCurveTo(0, -28, -28, -34); e.fill();
    e.fillStyle = 'rgba(255,248,230,0.95)'; [[-14, -46, 3.5], [0, -52, 4.4], [14, -46, 3.3], [-6, -40, 2.6], [20, -39, 2.4], [-22, -39, 2.4]].forEach(([a, b, r]) => { e.beginPath(); e.ellipse(a, b, r, r * 0.7, 0, 0, PI2); e.fill(); });
    ellipse(e, -10, -53, 8, 3, '#ffb09a', -0.3, 0.5);
    e.restore();
}
function ezh(c, t) {
    const cam = -22 * weich(0, 12, t);
    schicht(c, 'ez-hinten', 0.04, cam, (e) => {
        himmel(e, '#d98a3a', '#ffe0a0', H);
        const z = zufall(5);
        for (let i = 0; i < 40; i++) schein(e, z(0, B), z(0, 400), z(30, 110), ['#ffcf6a', '#ff9e4a', '#ffe9a8', '#e8742c'][i % 4], z(0.15, 0.45));
        for (let i = 0; i < 12; i++) { const x = i * 95 + z(-20, 20), w = z(14, 34); e.fillStyle = verlauf(e, x, 0, x + w, 0, [[0, 'rgba(70,40,18,0.55)'], [1, 'rgba(50,28,12,0.3)']]); e.fillRect(x, 0, w, 470); }
        e.fillStyle = verlauf(e, 0, 330, 0, 480, [[0, 'rgba(255,205,120,0)'], [1, 'rgba(255,205,120,0.5)']]); e.fillRect(0, 330, B, 150);
    });
    schicht(c, 'ez-mitte', 0.22, cam, (e) => {
        for (let i = 0; i < 8; i++) { const x = 40 + i * 140 + hash(i) * 60; birkenstamm(e, x, 420, 300 + hash(i + 2) * 120, 14, { saat: i + 20, krone: true, kronenFarbe: ['#e8b030', '#e08a28', '#f0c850'][i % 3], rinde: '#e9e4d2' }); }
        for (let i = 0; i < 80; i++) blatt(e, -80 + hash(i * 3) * (B + 160), 90 + hash(i * 5) * 250, 7 + hash(i) * 7, hash(i + 4) * 6, HERBST[i % 7], 0.5);
    });
    strahlen(c, t, { x: -30, n: 7, winkel: 0.9, breite: 70, laenge: 520, farbe: '#ffd68a', alpha: 0.17, y: 0 });
    schicht(c, 'ez-boden', 1, cam, (e) => {
        e.fillStyle = verlauf(e, 0, 400, 0, H, [[0, '#6a4220'], [0.4, '#4d2f18'], [1, '#2a180c']]); e.fillRect(-100, 408, B + 200, H);
        e.fillStyle = verlauf(e, 0, 395, 0, 430, [[0, 'rgba(255,205,120,0)'], [1, 'rgba(255,205,120,0.25)']]); e.fillRect(-100, 395, B + 200, 35);
        for (let i = 0; i < 430; i++) { const y = 405 + hash(i * 3) * 140, f = (y - 405) / 140; blatt(e, -90 + hash(i) * (B + 180), y, 5 + f * 20 + hash(i + 7) * 7, hash(i * 2) * 6, HERBST[i % 7], 0.95); }
        gras(e, -90, B + 90, 405, 470, 140, ['#7a8a3a', '#a08a30', '#586a2a'], 7, 22);
        // Baumstamm hinten
        e.fillStyle = verlauf(e, 0, 372, 0, 420, [[0, '#7c5a38'], [1, '#34210f']]); e.beginPath(); e.moveTo(640, 418); e.quadraticCurveTo(634, 384, 660, 378); e.lineTo(900, 374); e.quadraticCurveTo(930, 384, 924, 420); e.closePath(); e.fill();
        e.fillStyle = 'rgba(120,150,60,0.8)'; for (let i = 0; i < 16; i++) { e.beginPath(); e.ellipse(668 + i * 16, 376, 9, 3.6, 0, 0, PI2); e.fill(); }
        fliegenpilz(e, 850, 440, 1.5); fliegenpilz(e, 910, 436, 1.0); fliegenpilz(e, 800, 432, 0.7);
        for (let i = 0; i < 6; i++) { const x = 60 + i * 120 + hash(i) * 40; e.strokeStyle = '#3f5a22'; e.lineWidth = 2; e.beginPath(); for (let k = -5; k <= 5; k++) { e.moveTo(x, 440); e.quadraticCurveTo(x + k * 8, 410 - Math.abs(k) * -4, x + k * 13, 420 + Math.abs(k) * 4); } e.stroke(); }
    });
    // Käfer
    const kx = 650 - 6 * weich(2, 6.3, t) - 0 * t;
    if (t < 6.75) kaefer(c, kx - cam, 442, 3.0, t, t < 6.3 ? 1 : 0);
    // Igel
    const s = 3.5, D = 8 * s / 0.6, w1 = weich(0, 3.4, t), w2 = weich(4.6, 6.2, t);
    const x = lerp(100, 430, w1) + (535 - 430) * w2;
    const dist = (x - 100), still = (t > 3.4 && t < 4.6) || t > 6.2;
    const beisst = weich(6.15, 6.5, t) * (1 - weich(6.9, 7.5, t)), kauen = weich(6.9, 7.3, t);
    const kopf = 0.1 + 0.12 * SN(t * 2.2) * (1 - beisst) + 0.55 * beisst + kauen * 0.09 * SN(t * 14);
    c.save(); c.translate(-cam, 0);
    igel(c, x, 446, s, { dir: 1, p: still ? null : dist / D, atem: t * 0.7, kopf, nase: still && t < 6.2 ? 1 : 0.3, kau: kauen, t, sx: -0.7 });
    c.restore();
    fallLaub(c, t, 12, 4, 20, 0.9);
    schicht(c, 'ez-vorn', 1.3, cam, (e) => {
        for (let i = 0; i < 70; i++) { const y = 500 + hash(i * 3) * 100; blatt(e, -90 + hash(i) * (B + 180), y, 16 + hash(i + 7) * 20, hash(i * 2) * 6, HERBST[i % 7], 0.9); }
        gras(e, -90, B + 90, 520, 600, 90, ['#243016', '#34421c'], 11, 60);
    });
    fallLaub(c, t, 5, 9, 38, 0.6);
    staub(c, t, { n: 50, saat: 6, wind: 8, farbe: '#ffe7a8', alpha: 0.7, gr: 1.2, y0: 100, y1: 460 });
    ortsschild(c, 'ОСЕНЬ', t);
    filmlook(c, t, { vig: 0.5, kornA: 0.05, farbe: '#1a0c04' });
}

// ================= Szene: Herbst/Winteranfang – Schneehase wird weiß =================
function zayats(c, t) {
    const cam = -18 * weich(0, 11, t), w = weich(0.8, 9.5, t), sn = weich(0, 10, t);
    schicht(c, 'za-himmel', 0, cam, (e) => {
        himmel(e, '#6b7f9c', '#d9d5dd', 380);
        e.fillStyle = verlauf(e, 0, 250, 0, 380, [[0, 'rgba(240,200,190,0)'], [1, 'rgba(244,206,190,0.6)']]); e.fillRect(0, 250, B, 130);
        for (let i = 0; i < 5; i++) { const x = 40 + i * 220, y = 70 + hash(i) * 70; for (let k = 0; k < 6; k++) ellipse(e, x + k * 34, y + SN(k) * 6, 80 - k * 7, 18, '#9fa9bd', 0, 0.35); }
    });
    schicht(c, 'za-fern', 0.1, cam, (e) => { waldreihe(e, { y: 350, h: 150, n: 40, farbe: '#8a96a6', saat: 21, mischen: '#cdb8b8', x0: -80, x1: B + 80 }); });
    nebel(c, 250, t, { hoehe: 120, farbe: '#d8dbe6', alpha: 0.4, tempo: 4, saat: 15, ver: cam * 0.1 });
    schicht(c, 'za-mitte', 0.24, cam, (e) => {
        waldreihe(e, { y: 392, h: 220, n: 18, farbe: '#4b5f6c', saat: 23, mischen: '#2a3a4a', x0: -80, x1: B + 80 });
        for (let i = 0; i < 9; i++) birkenstamm(e, 30 + i * 125 + hash(i + 3) * 60, 404, 200 + hash(i) * 110, 8 + hash(i) * 4, { saat: i + 30, krone: i % 2 === 0, kronenFarbe: '#b8a050', rinde: '#e6e6e6' });
    });
    nebel(c, 340, t, { hoehe: 100, farbe: '#dfe0ea', alpha: 0.35, tempo: 8, saat: 8, ver: cam * 0.3 });
    schicht(c, 'za-boden', 1, cam, (e) => {
        e.fillStyle = verlauf(e, 0, 392, 0, H, [[0, '#7a6a48'], [0.4, '#5a4a30'], [1, '#33281a']]); e.fillRect(-100, 392, B + 200, H);
        gras(e, -90, B + 90, 398, 470, 420, ['#9a8a58', '#7a6a3c', '#b0a070'], 13, 20);
        for (let i = 0; i < 30; i++) { const x = hash(i * 2) * B, y = 410 + hash(i * 7) * 40; ellipse(e, x, y, 16, 5, '#4a3a22', 0, 0.5); }
    });
    schicht(c, 'za-schnee', 1, cam, (e) => {          // der erste Schnee: Flecken auf dem Boden
        const z = zufall(44);
        for (let i = 0; i < 90; i++) { const x = z(-80, B + 80), y = z(398, 500), f = (y - 398) / 100; e.globalAlpha = 0.9; schneeFleck(e, x, y, 20 + f * 60 + z(0, 40), 4 + f * 14, 1, '#f1f5fb', '#b4c2d8'); }
        e.globalAlpha = 1;
    });
    // Schneedecke wächst (Ebene mit steigender Deckkraft)
    c.save(); c.globalAlpha = 0.9 * sn * 0 + 0.0; c.restore();
    c.save(); c.translate(-cam, 0);
    const lid = (t % 4.5 > 3.5 && t % 4.5 < 3.7) ? 0.9 : 0;
    bodenSchatten(c, 430, 443, 140, 12, 0.3);
    hase(c, 430, 440, 2.9, { dir: 1, wint: w, t, ohr: SN(t * 1.3) * 0.6 + (t > 5.5 && t < 8 ? 0.7 : 0), nase: 1, atem: t * 0.8, lid, kopf: -0.05 + 0.1 * SN(t * 0.7), sx: -0.7 });
    c.restore();
    schnee(c, t, { n: Math.round(40 + 150 * sn), saat: 3, wind: 22, gr: 1.1 });
    schicht(c, 'za-vorn', 1.3, cam, (e) => {
        gras(e, -90, B + 90, 500, 600, 100, ['#2a2214', '#3c3120'], 9, 50);
        for (let i = 0; i < 20; i++) schneeFleck(e, -80 + hash(i * 3) * (B + 160), 520 + hash(i) * 70, 60 + hash(i + 2) * 80, 10 + hash(i) * 16, 0.8);
        stamm(e, 990, H + 30, 600, 60, '#1c1a1a', '#5a5a68', 5);
    });
    ortsschild(c, 'ПОЗДНЯЯ ОСЕНЬ', t);
    filmlook(c, t, { vig: 0.5, kornA: 0.05, farbe: '#0c1018' });
}

// ================= Szene: Winter – Fuchs lauscht auf die Maus (zwei Sätze, durchlaufende Zeit) =================
function inLokal(G, neig, P) {            // Bodenpunkt G (Welt) → Punkt im gekippten Körper (Kippen um P)
    const vx = G[0] - P[0], vy = G[1] - P[1], a = neig;
    return [P[0] + vx * CS(a) - vy * SN(a), P[1] + vx * SN(a) + vy * CS(a)];
}
function pfote(e, x, y, a = 0.5) { ellipse(e, x, y, 5, 2.6, '#7d92b8', 0.1, a); ellipse(e, x + 5, y - 1, 2, 1.4, '#7d92b8', 0, a); ellipse(e, x - 3, y - 1.5, 2, 1.4, '#7d92b8', 0, a); }
function lisa(c, t) {
    const cam = 30 * weich(0, 14, t), s = 1.6, FS_ = 26, D = FS_ * s / 0.6;
    schicht(c, 'li-himmel', 0, cam, (e) => {
        himmel(e, '#25406b', '#f0a67e', 400);
        e.fillStyle = verlauf(e, 0, 150, 0, 400, [[0, 'rgba(150,130,180,0)'], [0.6, 'rgba(210,150,160,0.35)'], [1, 'rgba(255,190,130,0.7)']]); e.fillRect(0, 150, B, 250);
        schein(e, 150, 330, 380, '#ffb870', 0.9); sp(e, 150, 336, 26, '#fff0d0');
        for (let i = 0; i < 4; i++) { const x = 220 + i * 240, y = 100 + hash(i) * 100; for (let k = 0; k < 6; k++) ellipse(e, x + k * 36, y + SN(k) * 6, 90 - k * 8, 14, '#f2c7a6', 0, 0.3); }
    });
    schicht(c, 'li-fern', 0.09, cam, (e) => { waldreihe(e, { y: 372, h: 170, n: 44, farbe: '#6c7fa3', saat: 31, mischen: '#e7a583', x0: -80, x1: B + 80 }); });
    nebel(c, 296, t, { hoehe: 100, farbe: '#f2b98f', alpha: 0.32, tempo: 3, saat: 19, ver: cam * 0.1 });
    schicht(c, 'li-mitte', 0.22, cam, (e) => {
        waldreihe(e, { y: 414, h: 240, n: 16, farbe: '#3a5072', saat: 33, mischen: '#1f2f4b', x0: -80, x1: B + 80 });
        const z = zufall(36);
        for (let i = 0; i < 10; i++) fichte(e, 20 + i * 108 + z(-30, 30), 420, z(190, 300), '#35496a', { schnee: 'rgba(238,244,255,0.95)', dunkelA: 0.2 });
        for (let i = 0; i < 6; i++) birkenstamm(e, 60 + i * 180 + z(-20, 20), 424, z(210, 300), 9, { saat: i + 50, aeste: true, rinde: '#d9dff0' });
    });
    nebel(c, 360, t, { hoehe: 90, farbe: '#f3c7a8', alpha: 0.25, tempo: 5, saat: 12, ver: cam * 0.3 });
    // Schneeboden mit langen Schatten
    schicht(c, 'li-schnee', 1, cam, (e) => {
        e.fillStyle = verlauf(e, 0, 410, 0, H, [[0, '#f1ccb4'], [0.12, '#d8d8ee'], [0.5, '#9fb3d8'], [1, '#6e86b6']]); e.fillRect(-100, 410, B + 200, H);
        for (let i = 0; i < 9; i++) { const x = -60 + i * 150; e.fillStyle = 'rgba(52,76,132,0.34)'; e.beginPath(); e.moveTo(x, 418); e.lineTo(x + 40, 418); e.lineTo(x + 420, 470 + (i % 3) * 20); e.lineTo(x + 330, 480 + (i % 3) * 20); e.closePath(); e.fill(); }
        e.strokeStyle = 'rgba(255,255,255,0.6)'; e.lineWidth = 1.4; e.beginPath(); for (let i = 0; i < 26; i++) { const x = hash(i * 3) * (B + 160) - 80, y = 424 + hash(i * 5) * 120, l = 40 + hash(i) * 90; e.moveTo(x, y); e.quadraticCurveTo(x + l * 0.5, y - 5 - hash(i) * 6, x + l, y); } e.stroke();
        e.strokeStyle = 'rgba(70,92,150,0.4)'; e.beginPath(); for (let i = 0; i < 20; i++) { const x = hash(i * 7) * (B + 160) - 80, y = 440 + hash(i * 2) * 100, l = 60 + hash(i + 3) * 110; e.moveTo(x, y); e.quadraticCurveTo(x + l * 0.5, y + 7 + hash(i) * 8, x + l, y); } e.stroke();
        // Spur des Fuchses von links
        for (let i = 0; i < 14; i++) pfote(e, -80 + i * 36 + (i % 2) * 4, 438 + (i % 2) * 6, 0.55);
        // Hügelchen unter dem Schnee (Mäusegang)
        e.strokeStyle = 'rgba(255,255,255,0.8)'; e.lineWidth = 1.5; e.beginPath(); e.moveTo(560, 444); e.quadraticCurveTo(620, 436, 700, 442); e.stroke();
    });
    const fx0 = 150, wx = lerp(fx0, 400, weich(0, 3.3, t)), dist = wx - fx0;
    const flug = rampe(7.0, 8.0, t), gelandet = t >= 8.0;
    const fox = lerp(wx, 520, weich(7.0, 8.0, t));
    const erhol = weich(9.8, 11.2, t), kauer = weich(6.2, 7.0, t) * (1 - weich(7.0, 7.15, t));
    let neig = 0.0, hoch = 0, kopf = 0.5 + 0.05 * SN(t * 1.2), fuesse = null, halt = weich(2.7, 3.5, t), ohr = SN(t * 2.1) * 0.9, pp = dist / D, schw = 0.2;
    if (t < 3.4) { kopf = lerp(0.1, 0.5, weich(2.6, 3.5, t)); ohr = 0.3; }
    if (t >= 3.4 && t < 7.0) { kopf = 0.55 + 0.1 * SN(t * 0.9) + 0.18 * weich(5.4, 6.2, t); ohr = SN(t * 2.3) * 0.9 - 0.2 * weich(6, 7, t); neig = -0.08 * kauer; hoch = -4 * kauer; }
    if (t >= 7.0 && t < 8.0) {
        const q = flug, e = SN(PI * q); hoch = 70 * e; neig = lerp(0.2, -0.9, weich(0, 1, q)); kopf = lerp(0.0, 0.15, q); ohr = -0.6; halt = 1;
        fuesse = [[FFS[0] + 12 + 26 * q, -22 - 10 * (1 - q)], [FFS[0] + 20 + 26 * q, -26], [FHP[0] + 10, -26 + 8 * q], [FHP[0] + 22, -22]]; schw = 0.9;
    }
    if (t >= 8.0) {
        const nb = lerp(-0.9, -0.62, weich(8.0, 8.4, t)) * (1 - erhol); neig = nb; hoch = 0; halt = 1; const P = [FHP[0] - 3, 0];
        const g = (dx) => inLokal([FFS[0] + dx, -5], neig, P);
        fuesse = [g(14), g(26), null, null];
        kopf = lerp(0.95 + 0.1 * SN(t * 9), 0.05, erhol); ohr = lerp(-0.5, 0.2, erhol); schw = 0.5;
    }
    c.save(); c.translate(-cam, 0);
    // Maus unter dem Schnee, dann auf der Flucht
    const mauT = t < 8.3;
    if (mauT) {
        const mx = 610 + 12 * SN(t * 0.7), pulse = t > 6 ? 1 : 0.4;
        c.save(); c.beginPath(); c.ellipse(mx, 446, 24, 7 + 1.5 * SN(t * 7) * pulse, 0, PI, PI2); c.fillStyle = '#e8eef9'; c.fill(); c.strokeStyle = '#8fa4cc'; c.lineWidth = 1.5; c.stroke(); c.restore();
    } else {
        const mx = lerp(660, 1020, weich(8.3, 10.0, t)), lauf = t < 10.1;
        if (t < 10.3) { maus(c, mx, 450, 1.9, { dir: 1, t, lauf: 1 }); for (let i = 0; i < 5; i++) { const f = (t - 8.3) * 3 - i * 0.2; if (f > 0 && f < 1.2) sp(c, mx - 30 - i * 14, 446 - f * 8, 3 + i * 0.6, 'rgba(245,250,255,0.8)', 1 - f / 1.2); } }
    }
    // Fuchs
    bodenSchatten(c, fox, 444, 110 - hoch * 0.5, 9 - hoch * 0.05, 0.28 - hoch * 0.003);
    fuchs(c, fox, 442, s, { dir: 1, p: t < 7 ? pp : null, S: FS_, halt, kopf, atem: t * 0.5, sx: -0.7, ohr, neig, hoch, fuesse, schwanz: schw, t, lid: 0 });
    // Schnee auf der Nase, Pulverschnee beim Aufprall
    if (t >= 8.0) {
        const f = t - 8.0;
        for (let i = 0; i < 34; i++) { const a = hash(i * 2.1) * PI - PI * 0.9, v = 60 + 150 * hash(i + 5), life = 0.9 + hash(i) * 1.2; if (f > life) continue; const x = fox + 120 + CS(a) * v * f * 0.8 * (a < -PI / 2 ? 1 : 1), y = 438 + SN(a) * v * f * 0.9 + 190 * f * f; sp(c, x, y, 2.5 + hash(i + 2) * 3, 'rgba(248,251,255,0.95)', 1 - f / life); }
        const sf = weich(8.1, 8.5, t) * (1 - weich(10.5, 12, t));
        if (sf > 0.01) { c.save(); c.globalAlpha = sf; ellipse(c, fox + 150 + 12 * Math.max(0, kopf - 0.4) * 0, 452, 9, 4, '#f4f8ff'); c.restore(); }
    }
    c.restore();
    schicht(c, 'li-vorn', 1.35, cam, (e) => {
        for (let i = 0; i < 5; i++) fichte(e, 920 + i * 12, 700, 640 - i * 20, '#1f2f4d', { schnee: 'rgba(240,246,255,0.96)', dunkelA: 0.25, breit: 0.3 });
        for (let i = 0; i < 12; i++) schneeFleck(e, -80 + hash(i * 3) * (B + 160), 540 + hash(i) * 50, 70 + hash(i + 2) * 90, 12 + hash(i) * 18, 0.95, '#cfdcf3', '#7f95c4');
    });
    staub(c, t, { n: 50, saat: 14, wind: 3, farbe: '#ffe2c0', alpha: 0.8, gr: 0.8, y0: 330, y1: 520 });
    schnee(c, t, { n: 36, saat: 2, wind: 6, gr: 0.9 });
    ortsschild(c, 'ЗИМА', t);
    filmlook(c, t, { vig: 0.5, kornA: 0.05, farbe: '#0a0e1c' });
}

// ================= Szene: Nacht – Eule wacht, die Bärin schläft =================
function nachtDampf(c, x, y, t, s = 1) {         // Atemwolken aus der Höhle (alle 3,4 s eine)
    for (let k = 0; k < 3; k++) {
        const f = ((t / 3.4 + k / 3) % 1), a = SN(PI * Math.min(1, f * 1.15)), yy = y - f * 90 * s, xx = x + f * 60 * s + SN(t * 0.8 + k) * 6;
        const g = c.createRadialGradient(xx, yy, 0, xx, yy, 40 * s * (0.55 + f)); g.addColorStop(0, `rgba(232,240,255,${0.78 * a})`); g.addColorStop(1, 'rgba(226,236,255,0)');
        c.fillStyle = g; c.fillRect(xx - 60 * s, yy - 60 * s, 120 * s, 120 * s);
    }
}
function schlafZ(c, x, y, t) {                    // „Z z z“ steigt aus der Höhle (alle 4,2 s drei)
    for (let k = 0; k < 3; k++) {
        const f = ((t / 4.2 + k / 3) % 1), a = SN(PI * f) ** 0.7, size = 28 + f * 34, xx = x + f * 70 + SN(t * 1.3 + k * 2) * 4, yy = y - f * 100;
        c.save(); c.globalAlpha = a * 0.95; c.translate(xx, yy); c.rotate(-0.12 + 0.1 * SN(t * 2 + k));
        schrift(c, 'Z', 1.5, 1.5, size, 'rgba(10,20,50,0.6)', { font: 'Manrope', dick: 800 }); schrift(c, 'Z', 0, 0, size, '#f2f6ff', { font: 'Manrope', dick: 800 }); c.restore();
    }
}
function noch(c, t) {
    const cam = 14 * SN(t * 0.15) * weich(0, 3, t);
    schicht(c, 'no-himmel', 0, cam, (e) => {
        himmel(e, '#050d1e', '#2c4f78', 400);
        sterne(e, 0, 150, 3, 330);
        schein(e, 770, 170, 330, '#bcd6ff', 0.5); schein(e, 770, 170, 120, '#e4efff', 0.55);
        sp(e, 770, 170, 62, '#f6f9ff');
        const z = zufall(3); e.fillStyle = 'rgba(150,172,205,0.5)'; for (let i = 0; i < 40; i++) { e.beginPath(); e.ellipse(770 + z(-40, 40), 170 + z(-38, 38), z(3, 11), z(2, 8), 0, 0, PI2); e.fill(); }
        for (let i = 0; i < 3; i++) { const y = 90 + i * 70; for (let k = 0; k < 6; k++) ellipse(e, 520 + k * 70 + i * 40, y + SN(k + i) * 5, 90, 8, '#5c7aa6', 0, 0.16); }
    });
    // Sterne funkeln
    c.save(); c.translate(-cam * 0.02, 0); sterne(c, t, 90, 17, 320); c.restore();
    schicht(c, 'no-fern', 0.1, cam, (e) => { waldreihe(e, { y: 380, h: 150, n: 40, farbe: '#223a5e', saat: 41, mischen: '#3b5f8c', x0: -80, x1: B + 80 }); });
    nebel(c, 330, t, { hoehe: 100, farbe: '#7f9fcf', alpha: 0.22, tempo: 3, saat: 7, ver: cam * 0.1 });
    schicht(c, 'no-mitte', 0.25, cam, (e) => { waldreihe(e, { y: 410, h: 220, n: 17, farbe: '#14263f', saat: 43, mischen: '#0a1626', x0: -80, x1: B + 80 }); const z = zufall(22); for (let i = 0; i < 8; i++) fichte(e, 40 + i * 130 + z(-20, 20), 416, z(150, 230), '#14263f', { schnee: 'rgba(170,196,236,0.55)', dunkelA: 0.25 }); });
    // Lichtung mit Mondschnee und Höhle
    schicht(c, 'no-schnee', 1, cam, (e) => {
        e.fillStyle = verlauf(e, 0, 410, 0, H, [[0, '#a9c0e6'], [0.2, '#7a95c4'], [1, '#2c4678']]); e.fillRect(-100, 410, B + 200, H);
        e.strokeStyle = 'rgba(235,244,255,0.5)'; e.lineWidth = 1.4; e.beginPath(); for (let i = 0; i < 24; i++) { const x = hash(i * 3) * (B + 160) - 80, y = 424 + hash(i * 5) * 130, l = 50 + hash(i) * 100; e.moveTo(x, y); e.quadraticCurveTo(x + l * 0.5, y - 4 - hash(i) * 6, x + l, y); } e.stroke();
        // Schatten der Bäume (Mond rechts hinten → Schatten nach links vorn)
        for (let i = 0; i < 8; i++) { const x = 100 + i * 140; e.fillStyle = 'rgba(14,26,60,0.35)'; e.beginPath(); e.moveTo(x, 416); e.lineTo(x + 26, 416); e.lineTo(x - 260, 500 + (i % 3) * 14); e.lineTo(x - 300, 492 + (i % 3) * 14); e.closePath(); e.fill(); }
        // Hügel mit Bärenhöhle
        e.fillStyle = verlauf(e, 0, 372, 0, 446, [[0, '#d7e4fa'], [1, '#8da7d6']]); e.beginPath(); e.moveTo(560, 446); e.bezierCurveTo(610, 400, 690, 376, 780, 372); e.bezierCurveTo(860, 372, 930, 400, 980, 446); e.closePath(); e.fill();
        e.strokeStyle = 'rgba(255,255,255,0.7)'; e.lineWidth = 2; e.beginPath(); e.moveTo(600, 418); e.bezierCurveTo(660, 388, 720, 378, 790, 374); e.stroke();
        e.fillStyle = '#05080f'; e.beginPath(); e.moveTo(738, 447); e.bezierCurveTo(736, 420, 758, 404, 790, 404); e.bezierCurveTo(824, 404, 846, 422, 844, 447); e.closePath(); e.fill();
        e.fillStyle = 'rgba(0,0,0,0.5)'; e.beginPath(); e.ellipse(791, 440, 40, 12, 0, 0, PI2); e.fill();
        e.strokeStyle = '#dce8fb'; e.lineWidth = 5; e.lineCap = 'round'; e.beginPath(); e.moveTo(736, 440); e.bezierCurveTo(734, 414, 758, 398, 790, 398); e.bezierCurveTo(826, 398, 848, 416, 848, 440); e.stroke();
        e.strokeStyle = '#6f8ec4'; e.lineWidth = 2; e.beginPath(); e.moveTo(742, 444); e.bezierCurveTo(740, 420, 760, 406, 790, 406); e.stroke();
        // Mondglitzer im Schnee
    });
    c.save(); c.translate(-cam, 0); nachtDampf(c, 792, 410, t, 1.0); schlafZ(c, 800, 398, t); c.restore();
    // vorbeigleitende Eule vor dem Mond
    const fx = 1180 - 118 * (t - 1.2);
    if (fx > -120 && fx < 1160 && t > 1.2) eulenFlug(c, fx, 172 + 16 * SN(t * 0.9), 0.62, t, 0.95);
    // Ast mit Eule links
    schicht(c, 'no-ast', 1.2, cam, (e) => {
        e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, '#0d1626'], [1, '#05080f']]); e.fillRect(-100, 0, 150, H + 20);
        e.fillStyle = verlauf(e, -100, 0, 80, 0, [[0, '#0b101a'], [0.8, '#101c30'], [1, '#2a4468']]); e.beginPath(); e.moveTo(-100, 0); e.lineTo(50, 0); e.quadraticCurveTo(70, 160, 56, 330); e.quadraticCurveTo(48, 470, 64, 600); e.lineTo(-100, 600); e.closePath(); e.fill();
        e.fillStyle = '#16233b'; e.beginPath(); e.moveTo(40, 332); e.bezierCurveTo(160, 312, 280, 318, 460, 296); e.lineTo(462, 308); e.bezierCurveTo(300, 332, 180, 338, 52, 356); e.closePath(); e.fill();
        e.fillStyle = 'rgba(190,212,250,0.75)'; e.beginPath(); e.moveTo(60, 330); e.bezierCurveTo(170, 310, 290, 314, 458, 292); e.bezierCurveTo(300, 306, 180, 312, 64, 328); e.fill();
        // Zweige mit Nadeln
        e.strokeStyle = '#0c1626'; e.lineCap = 'round'; for (let i = 0; i < 10; i++) { const x = 100 + i * 36, y = 318 - i * 2; e.lineWidth = 2; e.beginPath(); e.moveTo(x, y); e.quadraticCurveTo(x + 14, y + 30, x + 6, y + 56 + hash(i) * 30); e.stroke(); for (let k = 0; k < 8; k++) { e.lineWidth = 1.4; e.beginPath(); e.moveTo(x + 8, y + 30 + k * 4); e.lineTo(x + 8 + (k % 2 ? 12 : -12), y + 38 + k * 5); e.stroke(); } }
        for (let i = 0; i < 6; i++) { e.fillStyle = 'rgba(220,235,255,0.8)'; e.beginPath(); e.ellipse(120 + i * 62, 318 - i * 3, 22, 4, 0, 0, PI2); e.fill(); }
    });
    // Eule
    const u = t % 10, drehW = weich(1.2, 2.6, u) * (1 - weich(3.0, 4.4, u)) * -1 + weich(5.2, 6.8, u) * (1 - weich(7.4, 8.8, u)) * 1;
    const lidA = (x) => weich(x, x + 0.12, t % 10) * (1 - weich(x + 0.16, x + 0.3, t % 10));
    c.save(); c.translate(-cam * 1.2, 0);
    eule(c, 290, 312, 1.45, { dreh: drehW * 0.85, lid: Math.max(lidA(2.1), lidA(6.4), lidA(9.0) * 0.8), atem: t * 0.4, sx: 0.6, nick: 0.05 * drehW });
    c.restore();
    schnee(c, t, { n: 70, saat: 9, wind: 8, gr: 0.85 });
    staub(c, t, { n: 22, saat: 4, wind: 2, farbe: '#cfe0ff', alpha: 0.6, gr: 0.8, y0: 200, y1: 440 });
    ortsschild(c, 'НОЧЬ', t);
    filmlook(c, t, { vig: 0.6, kornA: 0.06, farbe: '#020510' });
}

// Untergrund: damit zwischen den Schichten nie ein Loch bleibt
function grund(farbe, fn) { return (c, t, sz) => { c.fillStyle = farbe; c.fillRect(0, 0, B, H); fn(c, t, sz); }; }

export default {
    id: 'zveri',
    plakat: { szene: 'baerin', t: 8 },
    titel,
    schluss,
    szenen: {
        baerin: grund('#59634a', baerin), los: grund('#42625c', los), ezh: grund('#4a4234', ezh),
        zayats: grund('#7f8a92', zayats), lisa: grund('#8d96b0', lisa), noch: grund('#0b1424', noch),
    },
};
