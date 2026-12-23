// Kreide für die Wandtafel im Unterricht: Die Schrift entsteht Strich für Strich, als schriebe die Lehrerin gerade.
// Canvas 1024 × 576 (16:9). t = Sekunden seit Szenenbeginn; ab = wann es losgeht, in = Dauer des Schreibens.
// Alles ist reine Zeitfunktion: gleiche t, gleiches Bild – so lässt sich eine Szene jederzeit neu zeichnen.
import { B, H, klemm, zufall } from './pinsel.js';

export { B, H };
export const WEISS = '#f4f1e6', GELB = '#ffd866', ROT = '#ff9a86', BLAU = '#9fd3ff', GRUEN = '#b5e48c';
export const FONT = '"PT Serif"';
const fortschritt = (t, ab, dauer) => klemm((t - ab) / Math.max(0.001, dauer));

// Tafelfläche: Grün mit Wischspuren; einmal gemalt, danach aus dem Zwischenbild. rand: Heftlinien? 'karo' | 'linien'
let grund = {};
export function tafel(c, rand = '') {
    if (!grund[rand]) {
        const g = grund[rand] = document.createElement('canvas'); g.width = B; g.height = H;
        const k = g.getContext('2d'), z = zufall(7);
        const v = k.createRadialGradient(B * 0.45, H * 0.4, 60, B / 2, H / 2, 700); v.addColorStop(0, '#386653'); v.addColorStop(1, '#264a3c'); k.fillStyle = v; k.fillRect(0, 0, B, H);
        k.lineCap = 'round';
        for (let i = 0; i < 70; i++) { k.strokeStyle = `rgba(235,240,230,${0.012 + z() * 0.022})`; k.lineWidth = 24 + z() * 60; const x = z() * B, y = z() * H; k.beginPath(); k.moveTo(x, y); k.quadraticCurveTo(x + 90 - z() * 180, y + 40, x + 240 * (z() - 0.5), y + 90 * (z() - 0.5)); k.stroke(); }
        if (rand) { k.strokeStyle = 'rgba(235,240,230,.09)'; k.lineWidth = 1.5; for (let y = 48; y < H; y += 48) { k.beginPath(); k.moveTo(0, y); k.lineTo(B, y); k.stroke(); } if (rand === 'karo') for (let x = 32; x < B; x += 48) { k.beginPath(); k.moveTo(x, 0); k.lineTo(x, H); k.stroke(); } }
    }
    c.drawImage(grund[rand], 0, 0);
}

// Text wird von links nach rechts geschrieben. Gibt die Breite zurück. o: { groesse, farbe, ab, in, aus: 'left'|'center'|'right', dick }
export function schreibe(c, text, x, y, t, { groesse = 54, farbe = WEISS, ab = 0, in: dauer = null, aus = 'left', dick = 700 } = {}) {
    c.save();
    c.font = `${dick} ${groesse}px ${FONT}`; c.textBaseline = 'middle'; c.textAlign = 'left';
    const w = c.measureText(text).width, x0 = aus === 'center' ? x - w / 2 : aus === 'right' ? x - w : x, f = fortschritt(t, ab, dauer ?? 0.25 + text.length * 0.055);
    if (f > 0) {
        c.beginPath(); c.rect(x0 - 6, y - groesse, (w + 12) * f, groesse * 2); c.clip();
        c.fillStyle = farbe; c.globalAlpha = 0.93; c.fillText(text, x0, y);
        c.globalAlpha = 0.22; c.fillText(text, x0 + 1.2, y + 0.8);
        c.globalAlpha = 1; c.globalCompositeOperation = 'source-atop';
        const z = zufall(text.length * 31 + Math.round(x + y)); c.fillStyle = 'rgba(44,84,68,.5)';                    // Körnung
        for (let i = 0; i < w * groesse / 260; i++) c.fillRect(x0 + z() * w, y - groesse * 0.45 + z() * groesse * 0.95, 2.2, 1.4);
    }
    c.restore();
    return w;
}
// Linie/Kurve durch Punkte, wird gezogen. o: { farbe, breite, ab, in, zu (schließen), fuell }
export function strich(c, punkte, t, { farbe = WEISS, breite = 5, ab = 0, in: dauer = 0.6, zu = false, fuell = null } = {}) {
    const p = zu ? [...punkte, punkte[0]] : punkte, f = fortschritt(t, ab, dauer); if (f <= 0) return;
    const l = p.slice(1).map((q, i) => Math.hypot(q[0] - p[i][0], q[1] - p[i][1])), ganz = l.reduce((a, b) => a + b, 0); let rest = ganz * f;
    c.save(); c.lineCap = c.lineJoin = 'round'; c.beginPath(); c.moveTo(...p[0]);
    for (let i = 0; i < l.length && rest > 0; i++) { const u = Math.min(1, rest / (l[i] || 1)); c.lineTo(p[i][0] + (p[i + 1][0] - p[i][0]) * u, p[i][1] + (p[i + 1][1] - p[i][1]) * u); rest -= l[i]; }
    if (fuell && f >= 1) { c.fillStyle = fuell; c.globalAlpha = 0.35; c.fill(); }
    c.strokeStyle = farbe; c.globalAlpha = 0.9; c.lineWidth = breite; c.stroke(); c.globalAlpha = 0.25; c.lineWidth = breite * 1.7; c.stroke();
    c.restore();
}
export const bogen = (x, y, rx, ry = rx, a = -Math.PI / 2, b = Math.PI * 1.5, n = 40) => Array.from({ length: n + 1 }, (_, i) => { const w = a + (b - a) * i / n; return [x + Math.cos(w) * rx, y + Math.sin(w) * ry]; });
export const kreis = (c, x, y, r, t, o = {}) => strich(c, bogen(x, y, r, o.ry || r), t, o);
export function pfeil(c, x1, y1, x2, y2, t, o = {}) {
    const d = o.in ?? 0.5, w = Math.atan2(y2 - y1, x2 - x1), k = o.kopf || 18; strich(c, [[x1, y1], [x2, y2]], t, { ...o, in: d });
    [-0.5, 0.5].forEach(s => strich(c, [[x2, y2], [x2 - Math.cos(w + s) * k, y2 - Math.sin(w + s) * k]], t, { ...o, ab: (o.ab || 0) + d, in: 0.12 }));
}
// Etwas farbig hervorheben: Unterstreichen, einkreisen
export const unter = (c, x1, x2, y, t, o = {}) => strich(c, [[x1, y], [(x1 + x2) / 2, y + 4], [x2, y - 1]], t, { farbe: GELB, breite: 6, in: 0.4, ...o });
// Erscheinen (0 → 1) für kleine gemalte Dinge
export const da = (t, ab, dauer = 0.3) => { const f = fortschritt(t, ab, dauer); return f * f * (3 - 2 * f); };

// Kreidezeichnungen (Mitte x, y; g = Größe in Punkten): apfel, ball, stift, katze, hund, haus, buch, stern, sonne, junge, maedchen, fenster, tisch
export function bild(c, was, x, y, g, t, o = {}) {
    const m = ZEICHNUNGEN[was]; if (!m) throw new Error('Kreidezeichnung fehlt: ' + was);
    const n = m.length, dauer = (o.in ?? 0.9) / n;
    m.forEach(([pkt, farbe, fuell], i) => strich(c, pkt.map(([a, b]) => [x + a * g, y + b * g]), t, { farbe: o.farbe || farbe || WEISS, breite: o.breite || Math.max(3, g * 0.045), ab: (o.ab || 0) + i * dauer, in: dauer, fuell }));
}
const kr = (x, y, r, ry) => bogen(x, y, r, ry, -Math.PI / 2, Math.PI * 1.5, 24);
export const ZEICHNUNGEN = {
    apfel: [[[[0, -0.28], [0.14, -0.36], [0.34, -0.3], [0.42, -0.06], [0.34, 0.24], [0.16, 0.42], [0, 0.37], [-0.16, 0.42], [-0.34, 0.24], [-0.42, -0.06], [-0.34, -0.3], [-0.14, -0.36], [0, -0.28]], ROT, ROT], [[[0, -0.28], [0.04, -0.5]], WEISS], [[[0.04, -0.42], [0.2, -0.52], [0.28, -0.44], [0.14, -0.38], [0.04, -0.42]], GRUEN, GRUEN]],
    ball: [[kr(0, 0, 0.4), BLAU, BLAU], [[[-0.38, -0.1], [0, 0.04], [0.38, -0.1]], WEISS], [[[-0.3, 0.26], [0, 0.18], [0.3, 0.26]], WEISS]],
    stift: [[[[-0.42, 0.3], [0.24, -0.36], [0.36, -0.24], [-0.3, 0.42], [-0.42, 0.3]], GELB, GELB], [[[-0.42, 0.3], [-0.5, 0.5], [-0.3, 0.42]], WEISS]],
    katze: [[kr(0, -0.08, 0.28, 0.24), GELB, GELB], [[[-0.26, -0.18], [-0.26, -0.46], [-0.08, -0.3]], GELB], [[[0.26, -0.18], [0.26, -0.46], [0.08, -0.3]], GELB], [[[-0.22, 0.1], [-0.3, 0.46], [0.3, 0.46], [0.22, 0.1]], GELB], [[[0.3, 0.44], [0.5, 0.36], [0.46, 0.1]], GELB], [[[-0.1, -0.12], [-0.1, -0.08]], WEISS], [[[0.1, -0.12], [0.1, -0.08]], WEISS], [[[-0.07, 0.02], [0, 0.05], [0.07, 0.02]], ROT]],
    hund: [[kr(0, -0.1, 0.27, 0.25), WEISS], [[[-0.24, -0.24], [-0.4, -0.1], [-0.34, 0.12], [-0.22, -0.02]], WEISS, WEISS], [[[0.24, -0.24], [0.4, -0.1], [0.34, 0.12], [0.22, -0.02]], WEISS, WEISS], [[[-0.2, 0.12], [-0.26, 0.46], [0.26, 0.46], [0.2, 0.12]], WEISS], [kr(0, 0, 0.05), ROT, ROT], [[[-0.1, -0.16], [-0.1, -0.12]], WEISS], [[[0.1, -0.16], [0.1, -0.12]], WEISS]],
    haus: [[[[-0.38, 0.44], [-0.38, -0.06], [0.38, -0.06], [0.38, 0.44], [-0.38, 0.44]], WEISS], [[[-0.48, -0.04], [0, -0.46], [0.48, -0.04]], ROT], [[[-0.08, 0.44], [-0.08, 0.14], [0.12, 0.14], [0.12, 0.44]], GELB], [[[-0.3, 0.06], [-0.16, 0.06], [-0.16, 0.2], [-0.3, 0.2], [-0.3, 0.06]], BLAU, BLAU]],
    buch: [[[[0, -0.28], [-0.22, -0.36], [-0.46, -0.3], [-0.46, 0.28], [-0.22, 0.22], [0, 0.3], [0, -0.28]], BLAU, BLAU], [[[0, -0.28], [0.22, -0.36], [0.46, -0.3], [0.46, 0.28], [0.22, 0.22], [0, 0.3]], BLAU, BLAU], [[[-0.36, -0.12], [-0.12, -0.14]], WEISS], [[[0.12, -0.14], [0.36, -0.12]], WEISS]],
    stern: [[Array.from({ length: 11 }, (_, i) => { const w = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 0.18 : 0.44; return [Math.cos(w) * r, Math.sin(w) * r]; }), GELB, GELB]],
    sonne: [[kr(0, 0, 0.24), GELB, GELB], ...Array.from({ length: 8 }, (_, i) => { const w = i * Math.PI / 4; return [[[Math.cos(w) * 0.32, Math.sin(w) * 0.32], [Math.cos(w) * 0.48, Math.sin(w) * 0.48]], GELB]; })],
    junge: [[kr(0, -0.26, 0.17), WEISS], [[[-0.16, -0.32], [-0.06, -0.46], [0.1, -0.46], [0.17, -0.3]], GELB], [[[-0.16, 0.44], [-0.14, 0.12], [-0.18, -0.06], [0.18, -0.06], [0.14, 0.12], [0.16, 0.44]], BLAU], [[[-0.18, -0.04], [-0.36, 0.18]], BLAU], [[[0.18, -0.04], [0.36, 0.18]], BLAU], [[[-0.065, -0.29], [-0.065, -0.27]], WEISS], [[[0.065, -0.29], [0.065, -0.27]], WEISS], [[[-0.06, -0.2], [0, -0.17], [0.06, -0.2]], ROT]],
    maedchen: [[kr(0, -0.26, 0.17), WEISS], [[[-0.16, -0.3], [-0.3, -0.1], [-0.26, 0]], GELB], [[[0.16, -0.3], [0.3, -0.1], [0.26, 0]], GELB], [[[-0.17, -0.34], [0, -0.46], [0.17, -0.34]], GELB], [[[-0.1, -0.08], [-0.3, 0.34], [0.3, 0.34], [0.1, -0.08], [-0.1, -0.08]], ROT, ROT], [[[-0.1, 0.34], [-0.1, 0.48]], WEISS], [[[0.1, 0.34], [0.1, 0.48]], WEISS], [[[-0.065, -0.29], [-0.065, -0.27]], WEISS], [[[0.065, -0.29], [0.065, -0.27]], WEISS], [[[-0.06, -0.2], [0, -0.17], [0.06, -0.2]], ROT]],
    fenster: [[[[-0.36, -0.42], [0.36, -0.42], [0.36, 0.42], [-0.36, 0.42], [-0.36, -0.42]], BLAU], [[[0, -0.42], [0, 0.42]], BLAU], [[[-0.36, -0.06], [0.36, -0.06]], BLAU]],
    tisch: [[[[-0.48, -0.12], [0.48, -0.12], [0.48, -0.02], [-0.48, -0.02], [-0.48, -0.12]], GELB, GELB], [[[-0.4, 0], [-0.42, 0.44]], GELB], [[[0.4, 0], [0.42, 0.44]], GELB]],
};

// Zifferblatt mit Zeigern (h, m) – für die Uhrzeit-Stunde
export function uhr(c, x, y, r, h, m, t, o = {}) {
    const ab = o.ab || 0; kreis(c, x, y, r, t, { ab, in: 0.8, breite: 6 });
    for (let i = 1; i <= 12; i++) { const w = i * Math.PI / 6; schreibe(c, String(i), x + Math.sin(w) * r * 0.8, y - Math.cos(w) * r * 0.8, t, { groesse: r * 0.2, ab: ab + 0.6 + i * 0.05, in: 0.1, aus: 'center' }); }
    const z = (w, l, b, f, n) => strich(c, [[x, y], [x + Math.sin(w) * l * r, y - Math.cos(w) * l * r]], t, { ab: ab + 1.3 + n, in: 0.35, breite: b, farbe: f });
    z((h % 12 + m / 60) * Math.PI / 6, 0.45, 10, GELB, 0); z(m * Math.PI / 30, 0.66, 6, BLAU, 0.35);
}
