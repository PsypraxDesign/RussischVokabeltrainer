// Sendung „Хоккей“ (20:15) – Spielbericht mit aufgeregtem Kommentator. Stil: schrille Sport-Übertragung – sattes Rot gegen Blau,
// Einblendungen (Spielstand, «ГОЛ!», «ПОВТОР»), Tribüne mit Publikum, Zeitlupe. Spieler aus Gliedern mit Gelenken, eigener
// Schlittschuh-Schritt und Schuss-Ablauf. Die Szenen mit gleichem Bild laufen mit durchgehender Zeit weiter.
import { B, H, ebene, zufall, weich, rampe, lerp, klemm, misch, dunkler, heller, mitAlpha, verlauf, schein, kreis, linie, vieleck, kamera, schrift, vignette, korn, rund } from './pinsel.js';

const PI = Math.PI, PI2 = Math.PI * 2, SN = Math.sin, CS = Math.cos;
const hash = (n) => { const s = Math.sin(n * 12.9898 + 78.233) * 43758.5453; return s - Math.floor(s); };
const ellipse = (c, x, y, rx, ry, farbe, rot = 0, a = 1) => { c.save(); c.globalAlpha = a; c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, PI2); c.fillStyle = farbe; c.fill(); c.restore(); };

const ROT = '#d11f2b', ROT_D = '#8c1119', BLAU = '#1d63c4', BLAU_D = '#113a78', GOLD = '#f6c945', EIS = '#e8f3fb';
const TEAM = {
    baer: { jersey: ROT, dunkel: ROT_D, hose: '#3a0d10', helm: '#f4f0e8', streif: '#ffffff', name: 'МЕДВЕДИ' },
    ref: { jersey: '#1d1f24', dunkel: '#0f1013', hose: '#101114', helm: '#1b1b1b', streif: '#ffffff', name: 'SCHIRI' },
    wolf: { jersey: BLAU, dunkel: BLAU_D, hose: '#0c1a33', helm: '#1b222c', streif: '#e9eef5', name: 'ВОЛКИ' },
};

function strahlen(c, t, { x = 300, n = 5, winkel = 0.5, breite = 70, laenge = 560, farbe = '#fff2c0', alpha = 0.16, saat = 3, y = -20 } = {}) {
    const z = zufall(saat); c.save(); c.globalCompositeOperation = 'lighter';
    for (let i = 0; i < n; i++) {
        const x0 = x + i * (B / n) * 0.9 + z(-30, 30), w = breite * z(0.5, 1.5), a = alpha * (0.55 + 0.45 * SN(t * 0.5 + i * 1.9)) * z(0.6, 1), dx = SN(winkel) * laenge, dy = CS(winkel) * laenge;
        const g = c.createLinearGradient(x0, y, x0 + dx, y + dy); g.addColorStop(0, mitAlpha(farbe, a)); g.addColorStop(1, mitAlpha(farbe, 0));
        c.fillStyle = g; c.beginPath(); c.moveTo(x0 - w * 0.2, y); c.lineTo(x0 + w * 0.2, y); c.lineTo(x0 + dx + w, y + dy); c.lineTo(x0 + dx - w, y + dy); c.closePath(); c.fill();
    }
    c.restore();
}

// ---------------- Körperteile ----------------
function glied(c, x0, y0, r0, x1, y1, r1, farbe) {         // Kapsel mit verschiedenen Radien
    const d = Math.hypot(x1 - x0, y1 - y0) || 0.001, phi = Math.atan2(y1 - y0, x1 - x0), be = Math.acos(klemm((r0 - r1) / d, -1, 1));
    c.beginPath(); c.arc(x0, y0, r0, phi + be, phi + PI2 - be); c.arc(x1, y1, r1, phi - be, phi + be); c.closePath(); c.fillStyle = farbe; c.fill();
}
function ik(hx, hy, fx, fy, l1, l2, seite) {
    let dx = fx - hx, dy = fy - hy, d = Math.hypot(dx, dy) || 1; const ux = dx / d, uy = dy / d; d = Math.min(Math.max(d, Math.abs(l1 - l2) + 0.001), l1 + l2 - 0.001);
    const a = (l1 * l1 - l2 * l2 + d * d) / (2 * d), h = Math.sqrt(Math.max(0, l1 * l1 - a * a));
    return [hx + ux * a - uy * h * seite, hy + uy * a + ux * h * seite];
}
function klinge(o) {
    const pose = o.pose || 'lauf', q = o.q ?? 0, u = o.u ?? 0; let bl = o.stock || [0.46, -0.012];
    if (pose === 'schuss') {
        const k = klemm(q);
        if (k < 0.42) { const f = weich(0, 0.42, k); bl = [lerp(0.46, -0.16, f), lerp(-0.012, -0.12 - 0.05 * f, f)]; }
        else if (k < 0.58) { const f = (k - 0.42) / 0.16; bl = [lerp(-0.16, 0.56, f), lerp(-0.17, -0.01, f * f)]; }
        else { const f = weich(0.58, 1, k); bl = [lerp(0.56, 0.70, f), lerp(-0.01, -0.50, f)]; }
    }
    if (pose === 'jubel') bl = [0.18, -1.12 + 0.04 * SN(u * PI2 * 2)];
    return bl;
}
const SPREF = 230;
function spieler(c, x, y, h, o = {}) {          // zwischengespeichert: Pose und Schrittphase werden gerastert
    const dir = o.dir ?? 1, uq = Math.round(((o.u ?? 0) % 1 + 1) % 1 * 12) / 12, lq = Math.round((o.lean ?? 0.12) * 50) / 50, qq = Math.round(klemm(o.q ?? 0) * 28) / 28;
    const so = { ...o, dir: 1, u: uq, lean: lq, q: qq };
    const key = [o.team || 'baer', o.pose || 'lauf', uq, lq, qq, o.helmFarbe || '', o.mund || 0, o.senk || 0, o.kopfy || 0, o.stock ? o.stock.map(v => v.toFixed(2)).join(',') : ''].join('|');
    const W = Math.round(SPREF * 1.9), Hh = Math.round(SPREF * 1.55), ox = Math.round(SPREF * 0.55), oy = Math.round(SPREF * 1.45);
    const img = ebene('sport-sp-' + key, (e) => { e.translate(ox, oy); spielerRoh(e, 0, 0, SPREF, so); }, W, Hh);
    c.save(); c.translate(x, y); c.scale(dir * h / SPREF, h / SPREF); c.drawImage(img, -ox, -oy); c.restore();
    return klinge(so);
}
// Spieler (Blick nach +x), Fußpunkt (x, y), Körperhöhe h. o: team, nr, u (Schrittphase), lean, pose 'lauf'|'schuss'|'jubel'|'steht', q (Schussablauf 0…1), stock (Klingenpunkt [x,y] in h, Überschreibung), blick, helmFarbe
function spielerRoh(c, x, y, h, o = {}) {
    const T = TEAM[o.team || 'baer'], dir = o.dir ?? 1, u = o.u ?? 0, pose = o.pose || 'lauf', lean = o.lean ?? 0.12, q = o.q ?? 0;
    c.save(); c.translate(x, y); c.scale(dir * h, h);
    const lw = (v) => v / h;                    // Pixelbreite → Einheit
    // Schrittgeometrie: zwei Beine mit Gegenphase
    const hip = [-0.02 - lean * 0.2, -0.50 + (pose === 'jubel' ? -0.02 : 0)], schulter = [hip[0] + 0.10 + lean * 0.35, -0.80 + lean * 0.12 + (o.senk || 0)];
    const ease = (v) => v * v * (3 - 2 * v);
    const stride = (p) => { p = ((p % 1) + 1) % 1; if (p < 0.55) return [0.20 - 0.52 * ease(p / 0.55), 0]; const qq = (p - 0.55) / 0.45; return [-0.32 + 0.52 * ease(qq), -0.06 * SN(PI * qq)]; };
    let fA, fB;
    if (pose === 'steht' || pose === 'jubel') { fA = [0.10, 0]; fB = [-0.12, 0]; }
    else { const a = stride(u), b = stride(u + 0.5); fA = [a[0] * 0.8, a[1]]; fB = [b[0] * 0.8, b[1]]; }
    const bein = (f, farbe, hell) => {
        const [kx, ky] = ik(hip[0], hip[1], f[0], f[1] - 0.045, 0.27, 0.27, -1);
        glied(c, hip[0], hip[1], 0.075, kx, ky, 0.07, farbe); glied(c, kx, ky, 0.07, f[0], f[1] - 0.045, 0.052, T.hose);
        // Stutzen / Beinschutz
        glied(c, (kx + f[0]) / 2, (ky + f[1] - 0.045) / 2, 0.056, f[0], f[1] - 0.05, 0.05, T.dunkel);
        // Schlittschuh: Schaft, Kufe
        ellipse(c, f[0] + 0.03, f[1] - 0.045, 0.085, 0.038, '#15181c', 0);
        c.fillStyle = '#c3cbd4'; c.fillRect(f[0] - 0.07, f[1] - 0.012, 0.2, 0.014); c.fillStyle = '#7e8892'; c.fillRect(f[0] - 0.02, f[1] - 0.026, 0.02, 0.016); c.fillRect(f[0] + 0.07, f[1] - 0.026, 0.02, 0.016);
    };
    bein(fB, T.hose, false);
    // Stock: Blattpunkt B (ist vorn), Handgriff oben
    const bl = klinge(o);
    const sw = schulter;
    const dirS = [(0.20 - bl[0]) , (-0.62 - bl[1])], ds = Math.hypot(dirS[0], dirS[1]) || 1;            // Richtung Blatt → Griff
    const griff = pose === 'jubel' ? [0.24, -0.98] : [bl[0] + dirS[0] / ds * 0.78, bl[1] + dirS[1] / ds * 0.78];
    const untere = pose === 'jubel' ? [0.10, -1.0] : [bl[0] + dirS[0] / ds * 0.46, bl[1] + dirS[1] / ds * 0.46];
    // Arme (hinterer Arm vor dem Rumpf, Hände am Stock)
    const arm = (hand, farbe, seite) => { const [ex, ey] = ik(sw[0], sw[1], hand[0], hand[1], 0.19, 0.19, seite); glied(c, sw[0], sw[1], 0.06, ex, ey, 0.052, farbe); glied(c, ex, ey, 0.052, hand[0], hand[1], 0.04, farbe === T.jersey ? T.dunkel : farbe); ellipse(c, hand[0], hand[1], 0.05, 0.05, '#222'); };
    arm(untere, T.dunkel, 1);
    // Rumpf (Trikot) mit Streifen
    glied(c, hip[0], hip[1], 0.12, sw[0], sw[1], 0.12, T.jersey);
    glied(c, (hip[0] + sw[0]) / 2 - 0.02, (hip[1] + sw[1]) / 2 + 0.07, 0.115, hip[0] - 0.005, hip[1] + 0.03, 0.12, T.dunkel);
    c.save(); c.strokeStyle = T.streif; c.lineWidth = 0.028; c.lineCap = 'butt'; for (const f of [0.28, 0.4]) { const px = lerp(hip[0], sw[0], f), py = lerp(hip[1], sw[1], f); c.beginPath(); c.moveTo(px - 0.12, py - 0.03); c.lineTo(px + 0.12, py + 0.03); c.stroke(); } c.restore();
    bein(fA, T.hose, true);
    // Kopf mit Helm und Visier
    const kopf = [schulter[0] + 0.06 + lean * 0.06, schulter[1] - 0.10 + (o.kopfy || 0)];
    glied(c, schulter[0], schulter[1], 0.04, kopf[0], kopf[1] + 0.03, 0.04, '#d9a47a');
    ellipse(c, kopf[0], kopf[1], 0.074, 0.082, '#e2b08a'); ellipse(c, kopf[0] + 0.05, kopf[1] + 0.005, 0.03, 0.036, '#e2b08a');
    ellipse(c, kopf[0] - 0.005, kopf[1] - 0.02, 0.09, 0.08, o.helmFarbe || T.helm); ellipse(c, kopf[0] - 0.04, kopf[1] + 0.02, 0.05, 0.05, o.helmFarbe || T.helm);
    c.fillStyle = 'rgba(70,90,120,0.45)'; c.beginPath(); c.ellipse(kopf[0] + 0.045, kopf[1] + 0.006, 0.04, 0.05, 0, 0, PI2); c.fill();
    ellipse(c, kopf[0] + 0.045, kopf[1] - 0.012, 0.011, 0.012, '#1a1410'); ellipse(c, kopf[0] + 0.04, kopf[1] - 0.025, 0.02, 0.006, '#4a3020', -0.2);
    if (pose === 'jubel' || o.mund) { c.fillStyle = '#5a1a1a'; c.beginPath(); c.ellipse(kopf[0] + 0.062, kopf[1] + 0.043, 0.02, 0.014 + 0.01 * (o.mund || 1), 0, 0, PI2); c.fill(); }
    // Stock
    c.strokeStyle = '#1a1612'; c.lineWidth = 0.028; c.lineCap = 'round'; c.beginPath(); c.moveTo(bl[0], bl[1]); c.lineTo(bl[0] + dirS[0] / ds * 1.1, bl[1] + dirS[1] / ds * 1.1); c.stroke();
    c.strokeStyle = '#d6dde5'; c.lineWidth = 0.012; c.beginPath(); c.moveTo(bl[0] + dirS[0] / ds * 0.05, bl[1] + dirS[1] / ds * 0.05); c.lineTo(bl[0] + dirS[0] / ds * 1.08, bl[1] + dirS[1] / ds * 1.08); c.stroke();
    c.fillStyle = '#1a1612'; c.beginPath(); c.moveTo(bl[0] - 0.03, bl[1] + 0.008); c.lineTo(bl[0] + 0.16, bl[1] + 0.008); c.lineTo(bl[0] + 0.16, bl[1] - 0.025); c.lineTo(bl[0] + 0.01, bl[1] - 0.07); c.lineTo(bl[0] - 0.04, bl[1] - 0.04); c.closePath(); c.fill();
    arm(griff, T.jersey, 1);
    c.restore();
}

// ---------------- Torwart ----------------
// Blick nach +x (dir −1 = nach links). o: team, pose (0 = Grundstellung … 1 = voll gestreckt), dive (Drehung rad), hand [x,y] (Fanghandziel in h), q
function torwart(c, x, y, h, o = {}) {
    const T = TEAM[o.team || 'wolf'], dir = o.dir ?? 1, dv = o.dive || 0, st = o.streck || 0, pad = '#eef1f5';
    c.save(); c.translate(x, y); c.rotate(dir * dv * 0.9); c.scale(dir * h, h);
    const k = 0.04 * SN((o.t || 0) * 2.2);       // leichtes Wippen
    const hip = [-0.04, -0.44 + k], sch = [0.07 + 0.04 * st, -0.74 + k * 0.5 - 0.05 * st];
    // Beinschoner: breite, weiße Polster, leicht nach außen gestellt
    [[-0.16, -1], [0.10, 1]].forEach(([fx, sd], i) => {
        const kn = [fx + 0.03 * sd + 0.06 * st * sd, -0.27 + k * 0.4], fu = [fx + 0.09 * sd + 0.12 * st * sd, -0.035];
        glied(c, hip[0] + 0.02 * sd, hip[1], 0.11, kn[0], kn[1], 0.1, T.dunkel);
        glied(c, kn[0], kn[1] - 0.03, 0.1, fu[0], fu[1] - 0.02, 0.092, pad);
        c.strokeStyle = '#c4cbd4'; c.lineWidth = 0.008; c.beginPath(); for (let r = 0; r < 4; r++) { c.moveTo(kn[0] - 0.09, kn[1] + 0.05 + r * 0.06); c.lineTo(kn[0] + 0.09, kn[1] + 0.05 + r * 0.06 + 0.01 * sd); } c.stroke();
        c.strokeStyle = T.jersey; c.lineWidth = 0.025; c.beginPath(); c.moveTo(kn[0] - 0.095, kn[1] + 0.12); c.lineTo(kn[0] + 0.095, kn[1] + 0.12); c.stroke();
        ellipse(c, kn[0] + 0.02 * sd, kn[1] - 0.02, 0.11, 0.075, pad); ellipse(c, fu[0] + 0.05, -0.016, 0.13, 0.034, '#d4d9df');
    });
    // Rumpf
    glied(c, hip[0], hip[1], 0.15, sch[0], sch[1], 0.19, T.jersey); ellipse(c, sch[0] - 0.02, sch[1] + 0.04, 0.14, 0.19, T.jersey);
    glied(c, hip[0], hip[1] + 0.05, 0.13, (hip[0] + sch[0]) / 2, (hip[1] + sch[1]) / 2, 0.16, T.dunkel);
    c.strokeStyle = T.streif; c.lineWidth = 0.025; c.beginPath(); c.moveTo(-0.1, -0.56 + k); c.lineTo(0.16, -0.5 + k); c.moveTo(-0.08, -0.66 + k); c.lineTo(0.18, -0.6 + k); c.stroke();
    // Arme: Fanghand (groß) vorn, Blocker hinten
    const fang = o.hand || [0.30 + 0.28 * st, -0.58 - 0.5 * st], blo = [0.26, -0.40];
    glied(c, sch[0] - 0.02, sch[1] + 0.02, 0.06, blo[0] - 0.03, blo[1] + 0.03, 0.055, T.jersey);
    c.save(); c.translate(blo[0], blo[1]); c.rotate(-0.2); rund(c, -0.05, -0.08, 0.11, 0.17, 0.02, '#eef1f5'); c.restore();
    c.strokeStyle = '#2a2018'; c.lineWidth = 0.022; c.beginPath(); c.moveTo(blo[0], blo[1] + 0.06); c.lineTo(blo[0] + 0.28, -0.012); c.stroke();     // Schläger
    ellipse(c, blo[0] + 0.3, -0.012, 0.1, 0.016, '#2a2018');
    glied(c, sch[0], sch[1], 0.06, fang[0] - 0.03, fang[1] + 0.03, 0.055, T.jersey);
    ellipse(c, fang[0] + 0.03, fang[1] - 0.01, 0.1, 0.115, '#eef1f5'); ellipse(c, fang[0] + 0.04, fang[1], 0.07, 0.085, T.jersey, 0, 0.9);
    c.strokeStyle = '#8a929c'; c.lineWidth = 0.008; c.beginPath(); c.arc(fang[0] + 0.03, fang[1] - 0.01, 0.1, 3.6, 5.6); c.stroke();
    // Maske
    const kp = [sch[0] + 0.07, sch[1] - 0.14];
    ellipse(c, kp[0], kp[1], 0.095, 0.11, '#f4f2ee'); ellipse(c, kp[0] + 0.02, kp[1] - 0.02, 0.06, 0.06, T.jersey, 0, 0.85);
    c.fillStyle = 'rgba(40,40,50,0.5)'; c.beginPath(); c.ellipse(kp[0] + 0.05, kp[1] + 0.02, 0.05, 0.065, 0, 0, PI2); c.fill();
    c.strokeStyle = '#9aa3ad'; c.lineWidth = 0.01; c.beginPath(); for (let i = 0; i < 4; i++) { c.moveTo(kp[0] + 0.01 + i * 0.022, kp[1] - 0.04); c.lineTo(kp[0] + 0.01 + i * 0.022, kp[1] + 0.08); } for (let j = 0; j < 3; j++) { c.moveTo(kp[0], kp[1] - 0.02 + j * 0.04); c.lineTo(kp[0] + 0.11, kp[1] - 0.02 + j * 0.04); } c.stroke();
    ellipse(c, kp[0] + 0.05, kp[1] + 0.0, 0.013, 0.015, '#111');
    c.restore();
}

// ---------------- Hintergründe ----------------
const FANFARBEN = [ROT, ROT, ROT, '#f2f0ea', BLAU, '#2b2f3c', GOLD, ROT_D, '#e98b2d'];
function tribuene(e) {
    const W = B + 600;
    e.fillStyle = verlauf(e, 0, 0, 0, 280, [[0, '#0a1230'], [1, '#232b5c']]); e.fillRect(0, 0, W, 280);
    for (let r = 0; r < 14; r++) {
        const y = 78 + r * 12.4, f = r / 14;
        e.fillStyle = `rgba(${14 + f * 26 | 0},${18 + f * 30 | 0},${48 + f * 40 | 0},1)`; e.fillRect(0, y + 4, W, 12);
        for (let x = (r % 2) * 6; x < W; x += 12) {
            const k = hash(r * 977 + x * 0.37), farbe = FANFARBEN[(k * FANFARBEN.length) | 0], dim = 0.55 + 0.45 * f;
            e.globalAlpha = dim; e.fillStyle = farbe; e.beginPath(); e.ellipse(x + 5, y + 14, 5.2, 6.2, 0, PI, PI2); e.fill();
            e.fillStyle = k > 0.5 ? '#e2b08a' : '#c98f6a'; e.beginPath(); e.arc(x + 5, y + 5.6, 3.1, 0, PI2); e.fill();
            if (hash(r * 31 + x) > 0.9) { e.fillStyle = farbe; e.fillRect(x + 1, y + 1.5, 8, 2); }
        }
    }
    e.globalAlpha = 1;
    // hängende Banner
    [['МЕДВЕДИ', ROT, 160], ['ВОЛКИ', BLAU, 520], ['МЕДВЕДИ', ROT, 880], ['ВОЛКИ', BLAU, 1240]].forEach(([w, f, x]) => {
        e.fillStyle = f; e.beginPath(); e.moveTo(x, 40); e.lineTo(x + 130, 40); e.lineTo(x + 130, 130); e.lineTo(x + 65, 150); e.lineTo(x, 130); e.closePath(); e.fill();
        e.strokeStyle = '#fff'; e.lineWidth = 3; e.stroke(); schrift(e, w, x + 65, 82, 22, '#fff', { font: 'Manrope', dick: 800 });
    });
    // Lichtgitter
    e.fillStyle = '#05081a'; e.fillRect(0, 0, W, 26);
    for (let x = 20; x < W; x += 54) { e.fillStyle = '#fff6d8'; e.beginPath(); e.arc(x, 14, 6, 0, PI2); e.fill(); schein(e, x, 20, 46, '#fff0b0', 0.55); }
}
function bande(e) {          // periodisch in 256 px: Werbeflächen
    e.fillStyle = '#f4f6f9'; e.fillRect(0, 0, B + 256, 52);
    const panels = [['ЛЁД', '#0d58c0', '#fff'], ['СПОРТ', '#f3c200', '#222'], ['ГОРОД', '#d11f2b', '#fff'], ['ХОККЕЙ', '#1c1f26', '#ffd54a']];
    for (let x = 0; x < B + 256; x += 64) { const [w, f, tf] = panels[(x / 64) % 4]; e.fillStyle = f; e.fillRect(x + 2, 6, 60, 30); schrift(e, w, x + 32, 21, w.length > 4 ? 12 : 15, tf, { font: 'Manrope', dick: 800 }); }
    e.fillStyle = '#2b2f38'; e.fillRect(0, 40, B + 256, 12);
    e.fillStyle = 'rgba(255,255,255,0.28)'; e.fillRect(0, 0, B + 256, 3);
}
function eisflaeche(e) {
    e.fillStyle = verlauf(e, 0, 300, 0, H, [[0, '#cfe3f2'], [0.18, '#e8f3fb'], [1, '#a9c8e2']]); e.fillRect(0, 300, B, H - 300);
    const z = zufall(5); e.strokeStyle = 'rgba(255,255,255,0.6)'; e.lineWidth = 1.2; e.beginPath();
    for (let i = 0; i < 90; i++) { const x = z(-20, B), y = 310 + z(0, 1) * z(0, 1) * 260, l = 30 + z(0, 140); e.moveTo(x, y); e.quadraticCurveTo(x + l / 2, y + z(-6, 6), x + l, y + z(-3, 3)); }
    e.stroke();
    e.strokeStyle = 'rgba(110,150,190,0.35)'; e.beginPath(); for (let i = 0; i < 60; i++) { const x = z(-20, B), y = 320 + z(0, 1) * 250, l = 20 + z(0, 100); e.moveTo(x, y); e.quadraticCurveTo(x + l / 2, y + z(-4, 4), x + l, y + z(-2, 2)); } e.stroke();
}
function eisStreifen(c, x, w, farbe, a) { c.save(); c.globalAlpha = a; c.fillStyle = farbe; c.beginPath(); c.moveTo(x - w * 0.2, 304); c.lineTo(x + w * 0.2, 304); c.lineTo(x + w * 1.4, H); c.lineTo(x - w * 1.4, H); c.closePath(); c.fill(); c.restore(); }

// ---------------- Einblendungen ----------------
function anzeige(c, t, { a = 0, b = 0, zeit = null, wechsel = -9, wer = 'a', x = 34, y = 30 } = {}) {
    const pop = klemm(1 - (t - wechsel) / 0.7), ease = pop * pop, big = 1 + 0.5 * ease * SN(Math.min(1, (t - wechsel) / 0.7) * PI * 3 + 0.5) * (t >= wechsel ? 1 : 0);
    c.save(); c.translate(x, y);
    c.fillStyle = 'rgba(8,12,30,0.88)'; c.beginPath(); c.roundRect(0, 0, 380, 58, 6); c.fill();
    c.fillStyle = ROT; c.beginPath(); c.roundRect(0, 0, 150, 58, [6, 0, 0, 6]); c.fill(); c.fillStyle = BLAU; c.beginPath(); c.roundRect(230, 0, 150, 58, [0, 6, 6, 0]); c.fill();
    schrift(c, 'МЕДВЕДИ', 75, 29, 21, '#fff', { font: 'Manrope', dick: 800 }); schrift(c, 'ВОЛКИ', 305, 29, 21, '#fff', { font: 'Manrope', dick: 800 });
    const gl = (v, cx, wer2) => { const s = wer2 === wer && t >= wechsel ? big : 1; c.save(); c.translate(cx, 29); c.scale(s, s); schrift(c, String(v), 0, 0, 40, wer2 === wer && ease > 0.05 ? '#ffe36a' : '#fff', { font: 'Manrope', dick: 800 }); c.restore(); };
    gl(a, 172, 'a'); gl(b, 208, 'b'); schrift(c, ':', 190, 27, 34, '#aab4d4', { font: 'Manrope', dick: 800 });
    if (zeit) { c.fillStyle = 'rgba(8,12,30,0.94)'; c.beginPath(); c.roundRect(95, 64, 190, 30, [0, 0, 10, 10]); c.fill(); c.fillStyle = GOLD; c.fillRect(95, 64, 190, 2); schrift(c, zeit, 190, 81, 19, '#ffd45a', { font: 'Manrope', dick: 800, sperr: 1 }); }
    c.restore();
}
function torBanner(c, t, t0) {         // «ГОЛ!» mit Einflug, Wackeln, Ausflug
    const u = t - t0; if (u < 0 || u > 2.9) return;
    const ein = weich(0, 0.28, u), aus = weich(2.5, 2.9, u), sc = (0.2 + 0.8 * ein + 0.18 * SN(PI * Math.min(1, u / 0.5))) * (1 - aus * 0.3), shake = u < 0.7 ? SN(u * 60) * 4 * (1 - u / 0.7) : 0;
    c.save(); c.globalAlpha = 1 - aus; c.translate(B / 2 + shake, 214); c.scale(sc, sc); c.transform(1, 0, -0.18, 1, 0, 0);
    c.fillStyle = 'rgba(8,10,30,0.8)'; c.fillRect(-420, -80, 840, 160);
    c.fillStyle = ROT; c.fillRect(-420, -80, 840, 14); c.fillRect(-420, 66, 840, 14);
    schrift(c, 'ГОЛ!', 6, 8, 170, '#000', { font: 'Manrope', dick: 800 }); schrift(c, 'ГОЛ!', 0, 2, 170, GOLD, { font: 'Manrope', dick: 800 });
    c.restore();
}
function kommentator(c, t, wer, erregt = 0.5, x = 868, y = 30) {
    const frau = /Ни/.test(wer || '');
    c.save(); c.translate(x, y);
    c.beginPath(); c.roundRect(0, 0, 138, 112, 8); c.clip();
    c.fillStyle = verlauf(c, 0, 0, 138, 112, [[0, frau ? '#3c5a8c' : '#7a2c2c'], [1, '#1a2036']]); c.fillRect(0, 0, 138, 112);
    for (let i = 0; i < 5; i++) { c.fillStyle = 'rgba(255,255,255,0.07)'; c.fillRect(i * 30 - 8, 0, 12, 112); }
    const bob = SN(t * 9) * 1.4 * erregt, mund = Math.abs(SN(t * 13)) * (0.5 + 0.5 * SN(t * 2.6 + 1)) * (0.5 + erregt * 0.5);
    c.translate(69, 62 + bob);
    ellipse(c, 0, 52, 46, 30, frau ? '#f0e8dc' : '#273452'); ellipse(c, 0, 30, 10, 12, '#d9a47a');
    if (frau) { ellipse(c, 0, -4, 33, 40, '#7a3a1c'); }
    ellipse(c, 0, 0, 25, 30, '#e8b896');
    if (frau) { ellipse(c, 0, -22, 28, 14, '#8c4422'); ellipse(c, -22, 6, 8, 30, '#8c4422'); ellipse(c, 22, 6, 8, 30, '#8c4422'); }
    else { ellipse(c, 0, -22, 26, 11, '#241812'); }
    // Augen
    const aw = 1 + 0.4 * erregt;
    [-1, 1].forEach(sd => { ellipse(c, sd * 10, -5, 6.2 * aw * 0.8, 6.8 * aw * 0.85, '#fff'); ellipse(c, sd * 10 + SN(t * 1.3) * 1.2, -4.6, 2.8, 3, '#2a1c14'); c.strokeStyle = '#3a2418'; c.lineWidth = 2; c.beginPath(); c.moveTo(sd * 15, -17 - erregt * 5); c.lineTo(sd * 4, -14 - erregt * 3 - SN(t * 3) * 0.6); c.stroke(); });
    ellipse(c, 0, 4, 2.6, 3.4, '#d49c78');
    // Mund (offen, laut)
    ellipse(c, 0, 15 + mund * 2, 8 + mund * 3, 2.4 + mund * 8, '#5a1c20'); ellipse(c, 0, 15 + mund * 1.2, 5.4 + mund * 2, 1.5 + mund * 2, '#e96a72', 0, 0.8);
    // Kopfhörer und Mikrofon
    c.strokeStyle = '#15171c'; c.lineWidth = 4.5; c.beginPath(); c.arc(0, -2, 31, PI * 1.05, PI * 1.95); c.stroke();
    ellipse(c, -30, 2, 7, 11, '#1c2028'); ellipse(c, 30, 2, 7, 11, '#1c2028');
    c.lineWidth = 2.4; c.beginPath(); c.moveTo(-30, 10); c.quadraticCurveTo(-30, 26, -10, 22); c.stroke(); ellipse(c, -9, 22, 4.5, 3.6, '#222');
    c.restore();
    c.save(); c.translate(x, y); c.fillStyle = 'rgba(0,0,0,0.5)'; c.fillRect(0, 92, 138, 20); schrift(c, wer ? wer.replace(/[\u0301]/g, '').toUpperCase() : '', 69, 102, 12, '#fff', { font: 'Manrope', dick: 800, sperr: 1 });
    c.fillStyle = '#ff2b3a'; c.beginPath(); c.arc(12, 12, 4.5 * (0.7 + 0.3 * Math.abs(SN(t * 3))), 0, PI2); c.fill(); schrift(c, 'ЭФИР', 24, 12, 11, '#fff', { font: 'Manrope', dick: 800, aus: 'left', sperr: 1 });
    c.restore();
    c.save(); c.strokeStyle = '#ffffff'; c.lineWidth = 2.4; c.beginPath(); c.roundRect(x, y, 138, 112, 8); c.stroke(); c.restore();
}

// ---------------- Die Eisszene: Angriff, Schuss, Tor (alles aus einem Plan) ----------------
// p: team (angreifer), gegner, schussT (Zeit des Schlagens), links (Tor links, Vordergrund gespiegelt), von/nach [Medvedi, Volki], torWer 'a'|'b',
//    treffer (true) | gehalten, uhr (Sekunden Restzeit beim Schuss oder null), mehrere (Mitspieler)
function eisSzene(c, t, p) {
    const T = TEAM[p.team], G = TEAM[p.gegner], sT = p.schussT, goalT = sT + 0.38, links = !!p.links;
    const fe = p.fahrt || sT, ak = weich(0, fe - 0.4, t), goalx = lerp(1210, 836, weich(0, fe - 1.3, t)), off = goalx - 836;       // Kamerafahrt: das Tor kommt ins Bild
    const sgn = links ? -1 : 1, wx = (x) => (links ? B - x : x);
    // Hintergrund (nicht gespiegelt), läuft gegen die Fahrtrichtung
    const m = 300, o1 = off * 0.28 * sgn;
    c.drawImage(ebene('sport-tribuene', tribuene, B + 2 * m, 290), -m - o1, 0);
    // Publikum springt bei Toren
    const jub = klemm((t - goalT) / 0.4) * (1 - weich(goalT + 2, goalT + 3.4, t)), schwach = 0.4 + 0.6 * jub;
    for (let i = 0; i < 28; i++) { const x = ((i * 147 + 40) % B), y = 205 + (i % 4) * 11, hb = Math.abs(SN(t * (4 + hash(i) * 3) + i)) * 9 * jub; ellipse(c, x, y - hb, 5, 6, FANFARBEN[i % 4 === 3 ? 4 : 0], 0, 0.9); ellipse(c, x, y - 8 - hb, 3, 3, '#e2b08a'); if (jub > 0.3 && i % 2 === 0) { c.strokeStyle = FANFARBEN[i % 4 === 3 ? 4 : 0]; c.lineWidth = 2; c.beginPath(); c.moveTo(x - 4, y - 2 - hb); c.lineTo(x - 7, y - 16 - hb - SN(t * 9 + i) * 3); c.moveTo(x + 4, y - 2 - hb); c.lineTo(x + 7, y - 16 - hb + SN(t * 9 + i + 1) * 3); c.stroke(); } }
    const bo = (((off * sgn) % 256) + 256) % 256;
    c.drawImage(ebene('sport-bande', bande, B + 256, 52), -bo, 250);
    c.drawImage(ebene('sport-eis', eisflaeche, B, H), 0, 0);
    // Spiegelung der Bande im Eis, Linien
    c.save(); c.globalAlpha = 0.18; c.translate(0, 300 + 52 + 14); c.scale(1, -0.45); c.drawImage(ebene('sport-bande', bande, B + 256, 52), -bo, 0); c.restore();
    const gx = wx(goalx);
    eisStreifen(c, wx(goalx - 560), 6, '#1f5fd0', 0.5); eisStreifen(c, wx(goalx + 8), 3, ROT, 0.6);
    c.save(); c.strokeStyle = 'rgba(214,40,50,0.55)'; c.lineWidth = 3; c.beginPath(); c.ellipse(wx(goalx - 330), 480, 210, 52, 0, 0, PI2); c.stroke(); ellipse(c, wx(goalx - 330), 480, 12, 4, 'rgba(214,40,50,0.6)'); c.restore();
    c.save(); c.fillStyle = 'rgba(120,190,240,0.4)'; c.beginPath(); c.ellipse(wx(goalx - 30), 436, 60, 24, 0, PI * 0.5, PI * 1.5, links); c.fill(); c.restore();
    // ----- Vordergrund (bei links gespiegelt) -----
    c.save(); if (links) { c.translate(B, 0); c.scale(-1, 1); }
    const gl = goalx;
    // Tor: Netzhinterseite, Netz, Rahmen
    const treffer = t > goalT, bul = treffer ? Math.max(0, 1 - (t - goalT) / 1.4) * SN((t - goalT) * 22) * 14 : 0;
    const netz = (dx) => { c.beginPath(); c.moveTo(gl, 440); c.lineTo(gl, 272); c.lineTo(gl + 86 + dx, 286); c.lineTo(gl + 92 + dx, 440); c.closePath(); };
    c.save(); netz(bul); c.fillStyle = 'rgba(230,236,246,0.18)'; c.fill(); c.clip(); c.strokeStyle = 'rgba(235,240,250,0.65)'; c.lineWidth = 1;
    c.beginPath(); for (let i = 0; i < 12; i++) { c.moveTo(gl + i * 8, 262); c.lineTo(gl + i * 8 + 12, 442); c.moveTo(gl - 10, 276 + i * 15); c.lineTo(gl + 120, 286 + i * 15); } c.stroke(); c.restore();
    // Torwart (vor dem Netz)
    // Spieler: Verteidiger (Gegner), Angreifer
    const ax = lerp(150, 470, ak) + 80 * weich(sT + 0.1, sT + 1.5, t), du = t * 0.95;
    const jubelT = goalT + 0.5, im = p.treffer && t > jubelT;
    // Gegner jagt hinterher
    const dx2 = lerp(-120, ax - 140, weich(0, sT - 0.2, t)) + 30 * weich(sT, sT + 1.6, t);
    spieler(c, dx2, 428, 232, { team: p.gegner, dir: 1, u: du * 0.9 + 0.3, lean: 0.2, pose: t > sT + 0.2 ? 'steht' : 'lauf', helmFarbe: p.gegner === 'wolf' ? '#14181f' : '#f4f0e8' });
    // Schlittschuhspray
    for (let i = 0; i < 10; i++) { const f = ((t * 2.4 + i / 10) % 1); sp2(c, ax - 40 - f * 120, 438 - f * 10, 2.2 + 2 * f, 0.7 * (1 - f)); }
    // Torwart
    const gdive = p.treffer ? weich(sT + 0.03, sT + 0.35, t) : 0;
    torwart(c, gl - 36, 436 - gdive * 50, 236, { team: p.gegner, dir: -1, t, dive: gdive * 0.9 * (1 - weich(sT + 0.8, sT + 1.6, t)), streck: gdive, hand: gdive ? [0.30 + 0.28 * gdive, -0.6 - 0.5 * gdive] : null });
    // Angreifer
    const q0 = sT - 0.73, qq = (t - q0) / 1.4, schuss = t >= q0 && t < sT + 0.75;
    const blade = spieler(c, ax, 440, 252, { team: p.team, dir: 1, u: t * 0.95, lean: schuss ? 0.1 : 0.2, pose: im ? 'jubel' : schuss ? 'schuss' : 'lauf', q: qq });
    // Puck
    let px, py, pa = 1;
    const rel = t >= sT;
    if (!rel) { px = ax + 252 * (schuss ? 0.5 : blade[0]); py = 438; if (!schuss) px = ax + 252 * 0.55 + SN(t * 6) * 3; }
    else {
        const f = klemm((t - sT) / 0.38), sx0 = ax + 252 * 0.56, sy0 = 438;
        px = lerp(sx0, p.treffer ? gl + 18 : gl - 74, f); py = lerp(sy0, p.treffer ? 420 : 380, f * f) - 14 * SN(PI * f) * 0.4;
        if (p.treffer && t > goalT) { px = gl + 18 + (t - goalT) * 120 * Math.max(0, 1 - (t - goalT) * 1.5); py = 420 + (t - goalT) * 14; pa = 1 - weich(goalT, goalT + 0.5, t); }
        if (!p.treffer && t > sT + 0.38) { px = gl - 74; py = 380 + 20 * weich(sT + 0.4, sT + 0.9, t); }
    }
    if (rel && t < goalT + 0.02) { c.strokeStyle = 'rgba(30,30,40,0.35)'; c.lineWidth = 5; c.beginPath(); c.moveTo(px - 40, py + 2); c.lineTo(px, py); c.stroke(); }
    c.save(); c.globalAlpha = pa; ellipse(c, px, py + 3, 10, 3, 'rgba(20,30,50,0.3)'); ellipse(c, px, py, 9.5, 5, '#15171c'); ellipse(c, px - 2, py - 2, 5, 1.4, '#6a7078', 0, 0.8); c.restore();
    // Netzrahmen vorn (rote Pfosten) über dem Puck
    c.strokeStyle = '#e8eaee'; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(gl, 440); c.lineTo(gl, 272); c.lineTo(gl + 86 + bul * 0.2, 286); c.stroke();
    c.strokeStyle = ROT; c.lineWidth = 3; c.beginPath(); c.moveTo(gl, 440); c.lineTo(gl, 272); c.lineTo(gl + 86 + bul * 0.2, 286); c.stroke();
    // Tor-Lampe
    if (treffer) { const fl = (t - goalT) < 2.4 ? (SN((t - goalT) * 16) > -0.2 ? 1 : 0.3) : 0; if (fl) { schein(c, gl + 20, 252, 90, '#ff4040', 0.8 * fl); } }
    ellipse(c, gl + 20, 258, 8, 8, treffer && t - goalT < 2.4 ? '#ff5a4a' : '#6a2020');
    // Mitspieler jubelt
    if (p.treffer) { const mx = lerp(-70, ax - 150, weich(goalT + 0.2, goalT + 1.7, t)); spieler(c, mx, 432, 236, { team: p.team, dir: 1, u: t * 1.1, lean: 0.1, pose: t > goalT + 1.7 ? 'jubel' : 'lauf', stock: t > goalT + 0.2 && t <= goalT + 1.7 ? [0.1, -1.1] : null, mund: 1 }); }
    c.restore();
    // Funken im Publikum beim Tor
    if (treffer && t - goalT < 1.6) for (let i = 0; i < 12; i++) { const k = hash(i * 7 + Math.floor((t - goalT) * 10)); sp2(c, k * B, 80 + hash(i + 3) * 170, 3.5, 0.9 * (1 - (t - goalT) / 1.6) * (SN(t * 30 + i) > 0 ? 1 : 0.3), '#ffffff'); }
    // Einblendungen
    const vor = p.von, nach = p.nach, gez = t >= goalT && p.treffer;
    anzeige(c, t, { a: gez ? nach[0] : vor[0], b: gez ? nach[1] : vor[1], zeit: '3 ПЕРИОД', wechsel: goalT, wer: p.torWer });
    torBanner(c, t, goalT + 0.1);
    return { goalT };
}
function sp2(c, x, y, r, a, farbe = '#f6fbff') { c.save(); c.globalAlpha = Math.max(0, a); c.fillStyle = farbe; c.beginPath(); c.arc(x, y, r, 0, PI2); c.fill(); c.restore(); }
const uhrText = (s) => { s = Math.max(0, s); const m = Math.floor(s / 60), ss = Math.floor(s % 60), z = Math.floor((s % 1) * 10); return s < 10 ? `0${m}:0${ss}.${z}` : `${m < 10 ? '0' : ''}${m}:${ss < 10 ? '0' : ''}${ss}`; };

const PLAN_TOR1 = { team: 'baer', gegner: 'wolf', schussT: 4.3, von: [0, 0], nach: [1, 0], torWer: 'a', treffer: true, links: false };
function angriff(c, t, sz) { eisSzene(c, t, PLAN_TOR1); kommentator(c, t, 'Комментатор', 0.7); filmlook(c, t); }
function zeitlupe(c, t) {
    const tt = 2.2 + t * 0.3;
    eisSzene(c, tt, PLAN_TOR1);
    c.save(); c.globalAlpha = 0.2; c.fillStyle = '#2040a0'; c.fillRect(0, 0, B, H); c.restore();
    c.save(); c.globalAlpha = 0.18; c.fillStyle = '#fff'; c.fillRect(0, (t * 80) % H, B, 2); c.restore();
    // Wischer am Anfang
    const w = 1 - weich(0, 0.6, t); if (w > 0) { c.save(); c.fillStyle = ROT; c.beginPath(); c.moveTo(B * (1 - w * 1.3), 0); c.lineTo(B * (1.3 - w * 1.3) + 80, 0); c.lineTo(B * (1.3 - w * 1.3) - 100, H); c.lineTo(B * (1 - w * 1.3) - 180, H); c.closePath(); c.fill(); c.restore(); }
    // ПОВТОР-Marke
    c.save(); c.translate(36, 104); c.fillStyle = ROT; c.beginPath(); c.moveTo(0, 0); c.lineTo(190, 0); c.lineTo(176, 34); c.lineTo(-14, 34); c.closePath(); c.fill(); schrift(c, 'ПОВТОР', 92, 18, 22, '#fff', { font: 'Manrope', dick: 800, sperr: 2 }); c.restore();
    kommentator(c, t, 'Нина', 0.2);
    filmlook(c, t);
}
const PLAN_TOR2 = { team: 'wolf', gegner: 'baer', schussT: 2.6, von: [1, 0], nach: [1, 1], torWer: 'b', treffer: true, links: true };
function konter(c, t) { eisSzene(c, t, PLAN_TOR2); kommentator(c, t, 'Комментатор', 1.0); filmlook(c, t); }
const PLAN_TOR3 = { team: 'baer', gegner: 'wolf', von: [1, 1], nach: [2, 1], torWer: 'a', treffer: true, links: false, fahrt: 5.5 };
// Das Tor ist an den Satz gekoppelt: es fällt ~1,2 s nachdem die Szene „fin2“ beginnt (ohne Szenenangabe wie bei der Vorschau: bei t = 5).
const fin = { t2: null, last: -1 };
function finale(c, t, sz) {
    if (t < fin.last - 0.3) fin.t2 = null;
    fin.last = t;
    if (sz && sz.id === 'fin1') fin.t2 = null;
    else if (fin.t2 == null && (!sz || sz.id === 'fin2')) fin.t2 = sz ? t : 5;
    const t2 = fin.t2, sT = t2 == null ? 999 : t2 + 0.82;
    eisSzene(c, t, { ...PLAN_TOR3, schussT: sT });
    // große Spieluhr: zählt von 7 herunter, bleibt bei 0,4 stehen, bis der Schuss fällt
    const r0 = Math.max(0.4, 7 - t * 0.9), rest = t2 == null || t < t2 ? r0 : Math.max(0, Math.max(0.4, 7 - t2 * 0.9) * (1 - (t - t2) / 0.82)), blink = rest < 3 ? (SN(t * 12) > 0 ? 1 : 0.55) : 1;
    c.save(); c.translate(B / 2, 74); c.fillStyle = 'rgba(8,10,28,0.9)'; c.beginPath(); c.roundRect(-110, -34, 220, 68, 8); c.fill(); c.strokeStyle = ROT; c.lineWidth = 3; c.stroke();
    c.globalAlpha = blink; schrift(c, uhrText(rest), 0, 2, 52, rest < 3 ? '#ff4a3a' : '#ffd45a', { font: 'Manrope', dick: 800 }); c.restore();
    if (t2 != null) { const g = t2 + 1.2, f = weich(g - 0.05, g + 0.05, t) * (1 - weich(g + 0.05, g + 0.9, t)); if (f > 0) { c.save(); c.globalAlpha = f * 0.45; c.fillStyle = '#fff'; c.fillRect(0, 0, B, H); c.restore(); } }
    kommentator(c, t, 'Комментатор', 1.0);
    filmlook(c, t);
}
function filmlook(c, t) { vignette(c, 0.4, '#050818'); korn(c, t, 0.035); }

// ---------------- Torwart-Nahaufnahme ----------------
function vratar(c, t) {
    c.fillStyle = '#0d1430'; c.fillRect(0, 0, B, H);
    c.drawImage(ebene('sport-tribuene', tribuene, B + 600, 290), -300 - 60, -40);
    c.fillStyle = 'rgba(6,10,28,0.55)'; c.fillRect(0, 0, B, 300);
    c.drawImage(ebene('sport-eis', eisflaeche, B, H), 0, 120);
    c.fillStyle = verlauf(c, 0, 280, 0, 340, [[0, 'rgba(10,16,40,0.5)'], [1, 'rgba(10,16,40,0)']]); c.fillRect(0, 280, B, 60);
    // großes Tor
    c.save(); c.beginPath(); c.rect(250, 90, 700, 380); c.clip(); c.fillStyle = 'rgba(14,20,40,0.6)'; c.fillRect(250, 90, 700, 380);
    c.strokeStyle = 'rgba(235,240,250,0.5)'; c.lineWidth = 1.2; c.beginPath(); for (let i = 0; i < 40; i++) { c.moveTo(250 + i * 20, 90); c.lineTo(250 + i * 20, 470); } for (let j = 0; j < 20; j++) { c.moveTo(250, 90 + j * 20); c.lineTo(950, 90 + j * 20); } c.stroke(); c.restore();
    c.strokeStyle = '#e8eaee'; c.lineWidth = 14; c.lineCap = 'round'; c.beginPath(); c.moveTo(250, 470); c.lineTo(250, 90); c.lineTo(950, 90); c.lineTo(950, 470); c.stroke();
    c.strokeStyle = ROT; c.lineWidth = 7; c.beginPath(); c.moveTo(250, 470); c.lineTo(250, 90); c.lineTo(950, 90); c.lineTo(950, 470); c.stroke();
    // Schütze von links
    const sx = lerp(-90, 150, weich(0, 1.5, t)), sch = t > 1.3 && t < 2.4, q = (t - 1.2) / 1.4;
    const shot = 1.2 + 0.73;
    spieler(c, sx, 448, 150, { team: 'baer', dir: 1, u: t * 0.95, lean: 0.15, pose: sch ? 'schuss' : t > 2.4 ? 'steht' : 'lauf', q: q });
    // Torwart
    const fang = weich(shot + 0.05, shot + 0.30, t), sw = SN(t * 1.5) * 0.01;
    const gst = fang, nick = t > shot + 0.3 ? 0.04 * SN(t * 5) : 0;
    torwart(c, 640, 504 + sw * 100, 380, { team: 'wolf', dir: -1, t, streck: 0.35 * gst, hand: [0.25 + 0.30 * gst, -0.62 - 0.12 * gst + 0.08 * (1 - gst) * SN(t * 2)], dive: nick });
    // Puck: von links nach hinten in die Fanghand (wird größer), dann in der Hand
    const hx = 640 - 380 * (0.25 + 0.30), hy = 504 - 380 * (0.74 + 0.12 * 1);
    if (t >= shot && t < shot + 0.3) { const f = (t - shot) / 0.3; const x = lerp(220, hx - 6, f), y = lerp(430, hy + 4, f), r = lerp(5, 17, f); c.strokeStyle = 'rgba(30,30,40,0.4)'; c.lineWidth = r * 0.8; c.lineCap = 'round'; c.beginPath(); c.moveTo(x - 90 * (1 - f * 0.4), y + 30 * (1 - f)); c.lineTo(x, y); c.stroke(); ellipse(c, x, y, r, r * 0.5, '#15171c'); }
    if (t >= shot + 0.3) {
        const f = (t - shot - 0.3); ellipse(c, hx - 4, hy - 38 * 0.0, 16, 8, '#15171c', 0, weich(0.3, 0.45, f + 0.3) * 0 + 1);
        for (let i = 0; i < 14; i++) { const a = hash(i) * PI2, r = f * 150 * hash(i + 3); sp2(c, hx + CS(a) * r, hy + SN(a) * r * 0.8, 3, 0.9 * (1 - f / 0.7), '#fff6c0'); }
        if (f < 0.12) { c.save(); c.globalAlpha = 0.4 * (1 - f / 0.12); c.fillStyle = '#fff'; c.fillRect(0, 0, B, H); c.restore(); }
    }
    anzeige(c, t, { a: 1, b: 1, zeit: '3 ПЕРИОД', wechsel: -9 });
    kommentator(c, t, 'Комментатор', 1.0);
    // Zielkreuz / Tempo-Anzeige
    if (t > shot - 0.5 && t < shot + 0.3) { c.save(); c.globalAlpha = 0.9; c.fillStyle = 'rgba(8,10,30,0.8)'; c.fillRect(36, 104, 210, 40); schrift(c, '152 КМ/Ч', 141, 124, 26, '#ffd45a', { font: 'Manrope', dick: 800 }); c.restore(); }
    filmlook(c, t);
}

// ---------------- Maskottchen ----------------
function maskottchen(c, x, y, s, art, t, ph = 0) {
    const bear = art === 'baer', fell = bear ? '#8a5a34' : '#7f8896', hell = bear ? '#d8b088' : '#dfe4ea', dunkel = bear ? '#5b3a20' : '#4c5460', tr = bear ? ROT : BLAU;
    const hup = Math.abs(SN(t * 5 + ph)) * 0.12;
    c.save(); c.translate(x, y - hup * s * 60); c.scale(s, s);
    ellipse(c, 0, 62 + hup * 60, 36, 7, 'rgba(0,0,0,0.3)');
    if (!bear) { const wag = SN(t * 5 + ph) * 8; c.fillStyle = fell; c.beginPath(); c.moveTo(18, 40); c.quadraticCurveTo(62 + wag, 44, 58 + wag, 6 + wag * 0.4); c.quadraticCurveTo(46 + wag * 0.6, 34, 26, 26); c.closePath(); c.fill(); c.fillStyle = '#e9edf1'; c.beginPath(); c.arc(58 + wag, 8 + wag * 0.4, 7, 0, PI2); c.fill(); }
    glied(c, -16, 40, 12, -18, 70, 11, dunkel); glied(c, 16, 40, 12, 18, 70, 11, dunkel); ellipse(c, -20, 72, 16, 8, '#222'); ellipse(c, 20, 72, 16, 8, '#222');
    ellipse(c, 0, 14, 34, 34, tr); ellipse(c, 0, 14, 34, 34, 'rgba(255,255,255,0.12)', 0, 0.5); c.fillStyle = '#fff'; c.fillRect(-34, 8, 68, 6);
    const w = SN(t * 6 + ph);
    glied(c, -28, 0, 9, -48, -14 - w * 10, 8, fell); glied(c, 28, 0, 9, 48, -20 + w * 12, 8, fell);
    ellipse(c, -48, -16 - w * 10, 9, 9, fell); ellipse(c, 48, -22 + w * 12, 9, 9, fell);
    if (bear) {
    ellipse(c, -24, -46, 12, 12, fell); ellipse(c, 24, -46, 12, 12, fell); ellipse(c, -24, -46, 6, 6, hell); ellipse(c, 24, -46, 6, 6, hell);
    ellipse(c, 0, -28, 32, 30, fell); ellipse(c, 0, -20, 19, 15, hell);
    ellipse(c, -11, -34, 8, 9, '#fff'); ellipse(c, 11, -34, 8, 9, '#fff'); ellipse(c, -10 + SN(t) * 1.5, -33, 3.6, 4, '#111'); ellipse(c, 12 + SN(t) * 1.5, -33, 3.6, 4, '#111');
    ellipse(c, 0, -23, 6, 4.4, '#1a1208'); c.strokeStyle = '#3a1a10'; c.lineWidth = 2.2; c.beginPath(); c.arc(0, -17, 9, 0.2, PI - 0.2); c.stroke();
    } else {
        // Wolf: spitze Ohren, schmale lange Schnauze, helle Wangen, buschige Rute (hinter dem Körper gezeichnet unten)
        const dreieck = (pts, f) => { c.fillStyle = f; c.beginPath(); c.moveTo(pts[0], pts[1]); for (let k = 2; k < pts.length; k += 2) c.lineTo(pts[k], pts[k + 1]); c.closePath(); c.fill(); };
        dreieck([-30, -38, -22, -78, -8, -50], fell); dreieck([30, -38, 22, -78, 8, -50], fell);
        dreieck([-25, -45, -22, -68, -14, -50], '#d7a3a0'); dreieck([25, -45, 22, -68, 14, -50], '#d7a3a0');
        ellipse(c, 0, -28, 28, 27, fell);
        dreieck([-28, -20, -14, -6, -30, -10], hell); dreieck([28, -20, 14, -6, 30, -10], hell);          // Backenfell
        ellipse(c, 0, -14, 12, 13, hell); ellipse(c, 0, -10, 8, 9, '#ecf0f3');
        ellipse(c, 0, -22, 6, 11, hell);                                                                   // Nasenrücken
        ellipse(c, 0, -3, 6.2, 4.6, '#16181c');                                                           // Nasenspitze
        c.strokeStyle = '#2a2d34'; c.lineWidth = 2; c.beginPath(); c.moveTo(0, 1); c.lineTo(0, 5); c.moveTo(-6, 6); c.quadraticCurveTo(0, 10, 6, 6); c.stroke();
        [-1, 1].forEach(sd => { c.fillStyle = '#fff'; c.beginPath(); c.ellipse(sd * 10.5, -32, 6.4, 5, sd * 0.35, 0, PI2); c.fill(); c.fillStyle = '#e7b43a'; c.beginPath(); c.arc(sd * 10.5 + SN(t) * 1, -32, 3.3, 0, PI2); c.fill(); ellipse(c, sd * 10.5 + SN(t) * 1, -32, 1.5, 3, '#111'); c.strokeStyle = '#2a2d34'; c.lineWidth = 2.2; c.beginPath(); c.moveTo(sd * 17, -42); c.lineTo(sd * 5, -37); c.stroke(); });
    }
    c.restore();
}

// ---------------- Die Halle: Weitwinkel (Anpfiff und Siegesfeier) ----------------
function halle(c, t, sz) {
    c.fillStyle = '#0d1430'; c.fillRect(0, 0, B, H);
    const fin = !!(sz && (sz.id === 'sieg' || sz.id === 'schluss'));
    const zoom = 1 + 0.06 * weich(0, 14, t);
    kamera(c, { x: B / 2, y: 330, zoom }, (k) => {
        const m = 300;
        k.drawImage(ebene('sport-tribuene', tribuene, B + 2 * m, 290), -m - 20 * SN(t * 0.2), -10);
        // Fans springen
        const jub = fin ? 1 : 0.3;
        for (let i = 0; i < 70; i++) { const x = (i * 71 + 20) % B, y = 215 + (i % 5) * 11, hb = Math.abs(SN(t * (3 + hash(i) * 4) + i)) * 10 * jub; ellipse(k, x, y - hb, 5, 6, FANFARBEN[(i * 3) % FANFARBEN.length], 0, 0.95); ellipse(k, x, y - 8 - hb, 3, 3, '#e2b08a'); if (fin || i % 3 === 0) { k.strokeStyle = FANFARBEN[(i * 3) % FANFARBEN.length]; k.lineWidth = 2; k.beginPath(); k.moveTo(x - 4, y - 2 - hb); k.lineTo(x - 7, y - 15 - hb - SN(t * 8 + i) * 3); k.moveTo(x + 4, y - 2 - hb); k.lineTo(x + 7, y - 15 - hb + SN(t * 8 + i + 1) * 3); k.stroke(); } }
        // Seitenbanden und Eis in Perspektive
        k.fillStyle = '#0d1430'; k.fillRect(0, 290, B, H);
        k.fillStyle = '#e9edf3'; k.fillRect(236, 284, 552, 30);
        k.fillStyle = '#2b2f38'; k.fillRect(236, 308, 552, 8);
        const wand = (x0, x1, y0, y1) => { k.fillStyle = '#e9edf3'; k.beginPath(); k.moveTo(x0, y0 - 28); k.lineTo(x0, y0); k.lineTo(x1, y1); k.lineTo(x1, y1 - 40); k.closePath(); k.fill(); k.strokeStyle = '#2b2f38'; k.lineWidth = 6; k.beginPath(); k.moveTo(x0, y0); k.lineTo(x1, y1); k.stroke(); };
        wand(236, -180, 316, 640); wand(788, 1204, 316, 640);
        k.beginPath(); k.moveTo(236, 316); k.lineTo(788, 316); k.lineTo(1204, 640); k.lineTo(-180, 640); k.closePath();
        k.fillStyle = verlauf(k, 0, 316, 0, 600, [[0, '#cfe3f2'], [0.3, '#e8f3fb'], [1, '#a4c4e0']]); k.fill();
        k.save(); k.clip();
        const hz = (y, f, w) => { k.fillStyle = f; k.fillRect(0, y, B, w); };
        hz(348, 'rgba(31,95,208,0.6)', 5); hz(420, 'rgba(214,40,50,0.7)', 9); hz(512, 'rgba(31,95,208,0.6)', 14);
        k.strokeStyle = 'rgba(214,40,50,0.6)'; k.lineWidth = 3; k.beginPath(); k.ellipse(512, 424, 150, 34, 0, 0, PI2); k.stroke(); ellipse(k, 512, 424, 14, 4, ROT, 0, 0.8);
        const z = zufall(4); k.strokeStyle = 'rgba(255,255,255,0.5)'; k.lineWidth = 1; k.beginPath(); for (let i = 0; i < 50; i++) { const x = z(0, B), y = 330 + z(0, 1) * 250, l = 30 + z(0, 100); k.moveTo(x, y); k.quadraticCurveTo(x + l / 2, y + z(-3, 3), x + l, y); } k.stroke();
        k.restore();
        // Tor am anderen Ende
        k.strokeStyle = '#e8eaee'; k.lineWidth = 3; k.strokeRect(470, 292, 84, 24); k.strokeStyle = 'rgba(235,240,250,0.5)'; k.lineWidth = 0.8; k.beginPath(); for (let i = 1; i < 10; i++) { k.moveTo(470 + i * 8.4, 292); k.lineTo(470 + i * 8.4, 316); } k.stroke();
        // Spieler
        const S = 92;
        if (!fin) {
            const ein = weich(0, 3.6, t), drop = t > 6.8, wild = drop ? weich(6.8, 7.4, t) : 0;
            const linie_ = (team, dir, x0, x1, n) => { for (let i = 0; i < n; i++) { const yy = 410 + (i - (n - 1) / 2) * 24 + (i % 2) * 3, xx = lerp(x0 + (dir > 0 ? -380 : 380) + i * 14, x1 + (i - 2) * (dir > 0 ? -16 : 16) * 0, ein) + (drop ? 30 * dir * Math.min(1, wild) * (i === 2 ? 1.2 : 0.4) + SN(t * 3 + i) * 10 * wild : 0); spieler(k, xx, yy + 18, S * (0.9 + (yy - 380) / 300), { team, dir, u: ein < 1 ? t * 1.4 + i * 0.3 : 0, lean: ein < 1 ? 0.18 : 0.28, pose: ein < 1 && !drop ? 'lauf' : 'steht', stock: ein >= 1 && !drop ? [0.42, -0.012] : null, helmFarbe: null }); } };
            linie_('baer', 1, 380, 376, 5); linie_('wolf', -1, 644, 648, 5);
            // Schiedsrichter lässt den Puck fallen
            const py2 = drop ? Math.min(424, 378 + (t - 6.8) * (t - 6.8) * 260) : 372 - 8 * Math.max(0, SN(t * 2));
            spieler(k, 512, 436, S * 1.1, { team: 'ref', dir: 1, u: 0, lean: 0.08, pose: 'steht', stock: [0.3, -0.5], helmFarbe: '#1a1a1a' });
            ellipse(k, 520, py2, 5, 2.4, '#15171c');
            if (t > 7.5) for (let i = 0; i < 9; i++) sp2(k, 512 + SN(i * 2 + t * 4) * 40, 430 + hash(i) * 10, 2, 0.6, '#fff');
        } else {
            for (let i = 0; i < 6; i++) { const xx = 470 + (i - 2.5) * 26 + SN(t * 6 + i) * 4, hb = Math.abs(SN(t * 5 + i)) * 12; spieler(k, xx, 440 - hb, S * 1.25, { team: 'baer', dir: i % 2 ? -1 : 1, u: 0, lean: 0.0, pose: 'jubel', mund: 1 }); }
            for (let i = 0; i < 4; i++) spieler(k, 690 + i * 34, 446, S * 1.1, { team: 'wolf', dir: -1, u: 0, lean: 0.5, pose: 'steht', stock: [0.2, -0.012], senk: 0.08, kopfy: 0.06 });
            spieler(k, 580, 428, S * 1.1, { team: 'ref', dir: -1, u: 0, lean: 0.08, pose: 'steht', stock: [0.3, -0.5] });
        }
        maskottchen(k, 130, 470, 0.9, 'baer', t, 0); maskottchen(k, 902, 470, 0.9, 'wolf', t, 2);
    });
    // Feuerwerk / Konfetti im Sieg
    if (fin) {
        for (let i = 0; i < 3; i++) { const u2 = ((t * 0.6 + i / 3) % 1), cx = 220 + i * 290, cy = 130 + (i % 2) * 40; if (u2 < 0.8) for (let k2 = 0; k2 < 26; k2++) { const a = k2 / 26 * PI2, r = u2 * 120; sp2(c, cx + CS(a) * r, cy + SN(a) * r * 0.9 + u2 * u2 * 40, 3 - u2 * 1.5, 1 - u2 / 0.8, ['#ffd45a', '#ff5a4a', '#8fd0ff'][i]); } }
        const z = zufall(6); for (let i = 0; i < 110; i++) { const x = z(0, B) + SN(t * 1.5 + i) * 18, y = (z(0, H) + t * z(70, 150)) % (H + 20) - 10; c.save(); c.translate(x, y); c.rotate(t * 3 * z(0.5, 2) + i); c.fillStyle = ['#ff3b4a', '#ffd45a', '#2f7fe8', '#ffffff', '#52d68a'][i % 5]; c.fillRect(-4, -2, 8, 4 * Math.abs(CS(t * 4 + i))); c.restore(); }
        // Ergebnistafel
        const a = weich(0.4, 1.0, t); c.save(); c.globalAlpha = a; c.translate(B / 2, 60 + (1 - a) * -30);
        c.fillStyle = 'rgba(8,10,30,0.92)'; c.beginPath(); c.roundRect(-290, -38, 580, 82, 10); c.fill();
        c.fillStyle = ROT; c.fillRect(-290, -38, 220, 82); c.fillStyle = BLAU; c.fillRect(70, -38, 220, 82);
        schrift(c, 'МЕДВЕДИ', -180, 3, 30, '#fff', { font: 'Manrope', dick: 800 }); schrift(c, 'ВОЛКИ', 180, 3, 30, '#fff', { font: 'Manrope', dick: 800 });
        schrift(c, '2 : 1', 0, 4, 66, GOLD, { font: 'Manrope', dick: 800 }); c.restore();
    } else {
        anzeige(c, t, { a: 0, b: 0, zeit: 'НАЧАЛО ИГРЫ' });
    }
    kommentator(c, t, fin && sz && sz.id === 'schluss' ? 'Нина' : 'Комментатор', fin ? 0.9 : 0.6);
    filmlook(c, t);
}

// ---------------- Titel und Schluss ----------------
function titel(c, t) {
    c.drawImage(ebene('sport-tribuene', tribuene, B + 600, 290), -300, 0);
    c.fillStyle = 'rgba(5,8,26,0.6)'; c.fillRect(0, 0, B, H); c.fillStyle = '#e4eff8'; c.fillRect(0, 300, B, H);
    c.drawImage(ebene('sport-eis', eisflaeche, B, H), 0, 0);
    const e1 = weich(0, 0.5, t), e2 = weich(0.25, 0.8, t);
    c.save(); c.fillStyle = ROT; c.beginPath(); c.moveTo(-100 + 760 * e1, 0); c.lineTo(520 + 760 * e1, 0); c.lineTo(340 + 760 * e1, H); c.lineTo(-280 + 760 * e1, H); c.closePath(); c.globalAlpha = 0.95; c.fill();
    c.fillStyle = BLAU; c.beginPath(); c.moveTo(B + 100 - 760 * e2, 0); c.lineTo(B - 520 - 760 * e2 + 1000 * 0, 0); c.lineTo(B - 340 - 760 * e2 + 0, H); c.lineTo(B + 280 - 760 * e2, H); c.closePath(); c.fill(); c.restore();
    // Puck rutscht quer durchs Bild
    const px = lerp(-80, B + 80, weich(0.3, 1.4, t)); c.strokeStyle = 'rgba(255,255,255,0.7)'; c.lineWidth = 6; c.beginPath(); c.moveTo(px - 200, 470); c.lineTo(px, 470); c.stroke(); ellipse(c, px, 470, 26, 11, '#15171c'); ellipse(c, px - 6, 466, 14, 3, '#7a8088', 0, 0.8);
    const a = weich(0.9, 1.5, t), s = 0.7 + 0.3 * a + 0.05 * SN(PI * Math.min(1, (t - 0.9) / 0.4));
    c.save(); c.translate(B / 2, 250); c.scale(s, s); c.transform(1, 0, -0.16, 1, 0, 0); c.globalAlpha = a;
    schrift(c, 'Хокке́й', 8, 10, 190, 'rgba(0,0,0,0.6)', { font: 'Manrope', dick: 800 }); schrift(c, 'Хокке́й', 0, 0, 190, '#ffffff', { font: 'Manrope', dick: 800 });
    c.fillStyle = GOLD; c.fillRect(-300, 120, 600, 10); c.restore();
    c.save(); c.globalAlpha = weich(1.4, 2, t); c.fillStyle = 'rgba(8,10,30,0.82)'; c.fillRect(0, 378, B, 44); schrift(c, 'ПРЯМОЙ ЭФИР  ·  МЕДВЕДИ — ВОЛКИ', B / 2, 400, 28, '#ffe9a0', { font: 'Manrope', dick: 800, sperr: 3 }); c.restore();
    // Blitze im Publikum
    for (let i = 0; i < 18; i++) { const k = hash(i * 5 + Math.floor(t * 8)); if (k > 0.55) sp2(c, hash(i) * B, 60 + hash(i + 7) * 180, 4, 0.9, '#fff'); }
    filmlook(c, t);
}
function schluss(c, t) {
    c.fillStyle = '#080b1e'; c.fillRect(0, 0, B, H); c.fillStyle = verlauf(c, 0, 0, B, 0, [[0, ROT], [0.5, 'rgba(0,0,0,0)'], [1, BLAU]]); c.globalAlpha = 0.5; c.fillRect(0, 0, B, 12); c.fillRect(0, H - 12, B, 12); c.globalAlpha = 1;
    c.globalAlpha = Math.min(1, t / 0.7); schrift(c, 'Конец', B / 2, 250, 100, '#fff', { font: 'Manrope', dick: 800 }); c.globalAlpha = 1; korn(c, t, 0.05);
}

export default {
    id: 'sport',
    plakat: { szene: 'angriff', t: 4.6 },
    titel,
    schluss,
    szenen: { halle, angriff, zeitlupe, konter, vratar, finale, sieg: (c, t, sz) => halle(c, t, { id: sz && sz.id === 'schluss' ? 'schluss' : 'sieg' }) },
};
