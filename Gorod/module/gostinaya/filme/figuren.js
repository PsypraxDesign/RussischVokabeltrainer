// Köpfe und Halbfiguren für die Fernsehsendungen (Soap, Krimi, Science-Fiction).
// Alles gemalt; Maße in „Kopfradien“ r (Kopf = 2r hoch), Ursprung = Kopfmitte, y nach unten.
//
//   kopf(c, x, y, r, o)       Kopf mit Hals-Ansatz, (x, y) = Kopfmitte
//   halbfigur(c, x, y, r, o)  Kopf + Schultern + Körper bis zum Bildrand + Arme/Hände, (x, y) = Kopfmitte
//   hand(c, x, y, s, art, winkel, haut, o)   einzelne Hand (art: offen | zeigt | faust | daumen)
//   spricht(szene, name) → true, wenn in dieser Szene `name` spricht · mundauf(t, spricht) → 0…1 · blinzeln(t, saat) → 0…1
//
// Optionen (alle optional):
//   frau: true | mann (Standard)         dreh: −1…1 Kopfdrehung (Blick nach links/rechts, Dreiviertelansicht)
//   neigung: Bogenmaß (Kopf zur Seite)   blick: [bx, by] −1…1 Blickrichtung      blinzeln: 0…1 (Lid zu)
//   mimik: neutral | froh | lachen | traurig | zornig | erstaunt | skeptisch | verliebt | angst | ernst | schlau
//   sprich: 0…1 Mundöffnung (aus mundauf)   haut, haar, lippen, augen (Farben)   alter: 0…1 (Falten)
//   frisur: lang | kurz | bob | dutt | zopf | wuschel | glatze | locken | kurzfrau | scheitel      ohr: true
//   bart: Farbe (Vollbart) · schnurr: Farbe · brille: Farbe · hut: 'hut' | 'muetze' | 'bommel' | 'ushanka' | 'helm' | 'kappe'
//   hutFarbe, hutFarbe2    licht: { x: −1…1, art: 'weich' | 'hart', farbe? }   kontur: Farbe (Zeichentrick-Umriss)   wange: 0…1
//   Körper: kleidung: pulli | rolli | mantel | anzug | raumanzug | kleid | kittel | trench · farbe, farbe2 (Krawatte, Besatz) ·
//           schal: Farbe · arme: { l: [x, y, art, winkel], r: […] } oder Vorgabe-Name · breit (Schulterweite)

import { klemm, lerp, weich, misch, dunkler, heller, mitAlpha, linie, vieleck, kreis } from './pinsel.js';

const PI = Math.PI, PI2 = Math.PI * 2;
const ohne = (s) => String(s || '').replace(/\u0301/g, '').trim().toLowerCase();

// ---------------- Zeit: Sprechen und Blinzeln ----------------
export const spricht = (szene, name) => !!(szene && szene.wer && ohne(szene.wer.ru) === ohne(name));
export function mundauf(t, an = true, saat = 0) {
    if (!an) return 0;
    const a = Math.abs(Math.sin(t * 9.1 + saat)), b = Math.abs(Math.sin(t * 5.3 + saat * 2 + 1)), pause = Math.sin(t * 2.1 + saat) > 0.82 ? 0.15 : 1;
    return klemm((0.12 + 0.88 * a * (0.55 + 0.45 * b)) * pause);
}
export function blinzeln(t, saat = 0) {
    const p = ((t + saat * 1.37) % 3.7 + 3.7) % 3.7, d = 0.16;
    return p < d ? Math.sin(p / d * PI) : 0;
}

// ---------------- Mimik ----------------
// b = Brauen [innen, außen] (positiv = hoch), bl/br überschreiben links/rechts, mund = [Breite, Kurve (positiv lächelt), Öffnung, schief]
const MIMIK = {
    neutral: { b: [0, 0], mund: [0.3, 0.04, 0, 0], lid: 0 },
    ernst: { b: [-0.04, 0], mund: [0.3, -0.02, 0, 0], lid: 0.12 },
    froh: { b: [0.04, 0.09], mund: [0.42, 0.24, 0.1, 0], lid: 0.12, wange: 1 },
    lachen: { b: [0.08, 0.14], mund: [0.5, 0.3, 0.38, 0], lid: 0.38, wange: 1 },
    traurig: { b: [0.17, -0.06], mund: [0.26, -0.17, 0, 0], lid: 0.28, nass: 1 },
    zornig: { b: [-0.16, 0.02], mund: [0.34, -0.1, 0.03, 0], lid: 0.22 },
    erstaunt: { b: [0.2, 0.22], mund: [0.18, 0, 0.3, 0], lid: -0.15 },
    angst: { b: [0.22, 0.06], mund: [0.3, -0.05, 0.14, 0], lid: -0.12 },
    skeptisch: { b: [0, 0], bl: [-0.08, -0.04], br: [0.14, 0.22], mund: [0.3, 0.02, 0, 0.12], lid: 0.15 },
    schlau: { b: [-0.04, 0.05], bl: [0.1, 0.18], mund: [0.34, 0.14, 0, 0.1], lid: 0.28 },
    verliebt: { b: [0.12, 0.05], mund: [0.36, 0.2, 0.04, 0], lid: 0.1, wange: 1.4, glanz: 1 },
};

// ---------------- Kopf ----------------
const HALB = [[0.55, -1, 0.82, -0.66, 0.82, -0.14], [0.82, 0.34, 0.72, 0.62, 0.4, 0.92]];       // rechte Gesichtshälfte (Mann)
function umriss(c, frau, bt) {
    const k = frau ? 0.86 : 1, segs = frau
        ? [[0.55, -1, 0.8, -0.66, 0.8, -0.14], [0.8, 0.36, 0.6, 0.7, 0.3, 0.95], [0.2, 1.01, 0.08, 1.03, 0, 1.03]]
        : [[0.56, -1, 0.84, -0.66, 0.84, -0.14], [0.84, 0.36, 0.72, 0.74, 0.4, 0.97], [0.26, 1.03, 0.1, 1.05, 0, 1.05]];
    void HALB; void k;
    c.beginPath(); c.moveTo(0, -1);
    segs.forEach((s) => c.bezierCurveTo(s[0] * bt, s[1], s[2] * bt, s[3], s[4] * bt, s[5]));
    for (let i = segs.length - 1; i >= 0; i--) {
        const s = segs[i], p = i ? segs[i - 1] : [0, 0, 0, 0, 0, -1];
        c.bezierCurveTo(-s[2] * bt, s[3], -s[0] * bt, s[1], -p[4] * bt, p[5]);
    }
    c.closePath();
}

function frisurHinten(c, o, farbe, dk) {
    const f = o.frisur;
    if (f === 'lang' || f === 'locken') {
        const w = f === 'locken' ? 1.3 : 1.12;
        c.beginPath(); c.moveTo(-0.84, -0.2); c.bezierCurveTo(-1.25, 0.5, -w - 0.1, 1.6, -w + 0.08, 2.5); c.quadraticCurveTo(0, 3.0, w - 0.08, 2.5); c.bezierCurveTo(w + 0.1, 1.6, 1.25, 0.5, 0.84, -0.2);
        c.bezierCurveTo(0.9, -1.2, -0.9, -1.2, -0.84, -0.2); c.fillStyle = dk; c.fill();
        if (f === 'locken') for (let i = 0; i < 5; i++) { kreis(c, -1.05 + (i % 2) * 0.08, 0.3 + i * 0.5, 0.3, dk); kreis(c, 1.05 - (i % 2) * 0.08, 0.3 + i * 0.5, 0.3, dk); }
    } else if (f === 'bob') {
        c.beginPath(); c.moveTo(-0.84, -0.3); c.bezierCurveTo(-1.15, 0.2, -1.05, 0.9, -0.9, 1.2); c.lineTo(0.9, 1.2); c.bezierCurveTo(1.05, 0.9, 1.15, 0.2, 0.84, -0.3);
        c.bezierCurveTo(0.9, -1.2, -0.9, -1.2, -0.84, -0.3); c.fillStyle = dk; c.fill();
    } else if (f === 'zopf') {
        c.beginPath(); c.moveTo(0.5, 0.9); c.bezierCurveTo(1.2, 1.4, 1.5, 2.2, 1.0, 3.4); c.lineTo(0.7, 3.3); c.bezierCurveTo(1.0, 2.3, 0.8, 1.6, 0.3, 1.1); c.fillStyle = dk; c.fill();
        for (let i = 0; i < 6; i++) { const y = 1.5 + i * 0.3, x = 0.8 + Math.sin(i) * 0.05; kreis(c, x + (i > 3 ? -0.15 : 0.1), y + 0.2, 0.17, i % 2 ? dk : farbe); }
    } else if (f === 'dutt') {
        kreis(c, 0, -1.2, 0.42, dk);
    } else if (f === 'wuschel') {
        for (let i = 0; i < 9; i++) { const a = -PI + i * PI / 8; kreis(c, Math.cos(a) * 0.95, -0.05 + Math.sin(a) * 1.05, 0.28, dk); }
    }
}
function frisurVorn(c, o, farbe, dk, hell) {
    const f = o.frisur || (o.frau ? 'lang' : 'kurz'), s = o.dreh || 0;
    if (f === 'glatze') {
        [-1, 1].forEach((sg) => { c.beginPath(); c.moveTo(sg * 0.82, 0.04); c.bezierCurveTo(sg * 0.98, -0.3, sg * 0.92, -0.58, sg * 0.74, -0.7); c.lineTo(sg * 0.6, -0.12); c.closePath(); c.fillStyle = dk; c.fill(); });
        c.beginPath(); c.ellipse(-0.25, -0.78, 0.3, 0.12, -0.5, 0, PI2); c.fillStyle = 'rgba(255,255,255,.14)'; c.fill();
        return;
    }
    const kurz = f === 'kurz', lang = f === 'lang' || f === 'locken' || f === 'bob' || f === 'zopf' || f === 'dutt' || f === 'kurzfrau' || f === 'scheitel';
    const sx = -0.3 + s * 0.25, voll = f === 'locken' ? 1.2 : 1;
    // Haarmasse mit Volumen über die Schädellinie hinaus
    c.beginPath();
    c.moveTo(-0.88, kurz ? -0.04 : 0.1);
    c.bezierCurveTo(-1.18 * voll, -0.95, -0.64, -1.46, 0, -1.43);
    c.bezierCurveTo(0.64, -1.46, 1.18 * voll, -0.95, 0.88, kurz ? -0.04 : 0.1);
    if (f === 'wuschel') { c.lineTo(0.7, -0.4); c.lineTo(0.5, -0.66); c.lineTo(0.28, -0.46); c.lineTo(0.05, -0.74); c.lineTo(-0.2, -0.5); c.lineTo(-0.45, -0.7); c.lineTo(-0.7, -0.4); }
    else if (kurz) { c.lineTo(0.78, -0.2); c.bezierCurveTo(0.76, -0.5, 0.5, -0.74, 0.18, -0.72); c.lineTo(0.05, -0.62); c.lineTo(-0.1, -0.74); c.bezierCurveTo(-0.5, -0.74, -0.74, -0.52, -0.78, -0.2); }
    else { c.lineTo(0.76, -0.1); c.bezierCurveTo(0.74, -0.6, 0.38, -0.92, sx, -0.88); c.bezierCurveTo(-0.34, -0.8, -0.7, -0.46, -0.78, -0.02); }
    c.closePath(); c.fillStyle = farbe; c.fill();
    c.save(); c.clip();
    // dunklere Tiefe am Rand und unter dem Ansatz
    c.globalAlpha = 0.55; const rg = c.createRadialGradient(0, -0.7, 0.3, 0, -0.5, 1.4); rg.addColorStop(0, 'rgba(0,0,0,0)'); rg.addColorStop(1, dk); c.fillStyle = rg; c.fillRect(-1.5, -1.6, 3, 2.4);
    // Strähnen vom Scheitel zum Rand
    c.globalAlpha = 0.5; c.strokeStyle = dk; c.lineWidth = 0.03; c.lineCap = 'round';
    for (let k = -6; k <= 6; k++) { const x1 = sx + k * 0.15; c.beginPath(); c.moveTo(sx + k * 0.02, -1.38); c.quadraticCurveTo(x1 * 1.05, -1.0, x1 * 1.12, -0.5 + Math.abs(k) * 0.02); c.stroke(); }
    c.restore();
    // Strähnen in die Stirn (Pony / Tolle) mit eigenem Schwung
    const strn = (x0, y0, x1, y1, cx, cy, br) => { c.beginPath(); c.moveTo(x0, y0); c.quadraticCurveTo(cx, cy, x1, y1); c.quadraticCurveTo(cx + br, cy + 0.1, x0 + br * 0.6, y0 + 0.02); c.closePath(); c.fillStyle = farbe; c.fill(); c.strokeStyle = dk; c.lineWidth = 0.014; c.stroke(); };
    if (kurz) { [[-0.1, -0.74, -0.34, -0.5, -0.3, -0.68, 0.2], [0.1, -0.74, -0.02, -0.46, 0.1, -0.64, 0.16], [0.32, -0.7, 0.34, -0.44, 0.38, -0.62, 0.14], [-0.38, -0.66, -0.62, -0.4, -0.56, -0.6, 0.16]].forEach((a) => strn(...a)); }
    else if (f === 'wuschel') { [[-0.4, -0.7, -0.5, -0.46, -0.5, -0.64, 0.12], [0.2, -0.7, 0.3, -0.42, 0.34, -0.62, 0.12]].forEach((a) => strn(...a)); }
    else {
        // Seitenpony von der Scheitelung über die Stirn
        c.beginPath(); c.moveTo(sx + 0.05, -0.92); c.bezierCurveTo(sx - 0.3, -0.78, -0.62, -0.58, -0.84, -0.1); c.bezierCurveTo(-0.66, -0.36, -0.36, -0.56, sx + 0.22, -0.7); c.closePath(); c.fillStyle = farbe; c.fill(); c.strokeStyle = dk; c.lineWidth = 0.015; c.stroke();
        strn(sx + 0.2, -0.76, 0.0, -0.46, sx + 0.05, -0.66, 0.16); strn(0.3, -0.74, 0.4, -0.4, 0.44, -0.62, 0.14);
        // seitliche Locken über Ohr und Wange
        if (f !== 'dutt' && f !== 'kurzfrau') [-1, 1].forEach((sg) => {
            c.beginPath(); c.moveTo(sg * 0.74, -0.36); c.bezierCurveTo(sg * 0.98, 0.1, sg * 1.02, 0.7, sg * (f === 'bob' ? 0.82 : 0.96), f === 'bob' ? 1.0 : 1.4); c.lineTo(sg * 0.72, f === 'bob' ? 0.95 : 1.3); c.bezierCurveTo(sg * 0.9, 0.5, sg * 0.82, 0.1, sg * 0.64, -0.12); c.closePath(); c.fillStyle = farbe; c.fill(); c.strokeStyle = dk; c.lineWidth = 0.015; c.stroke();
        });
    }
    // Glanzlicht quer über die Haarmasse
    c.save(); c.beginPath(); c.moveTo(-0.9, -0.6); c.bezierCurveTo(-0.6, -1.3, 0.4, -1.4, 0.9, -0.7); c.lineTo(0.84, -0.78); c.bezierCurveTo(0.4, -1.28, -0.5, -1.2, -0.82, -0.66); c.closePath();
    c.globalAlpha = 0.38; c.fillStyle = hell; c.fill(); c.restore();
    if (o.frau && f === 'dutt') { c.beginPath(); c.arc(0.05, -1.55, 0.44, 0, PI2); c.fillStyle = farbe; c.fill(); c.strokeStyle = dk; c.lineWidth = 0.02; c.stroke(); for (let k = 0; k < 4; k++) { c.beginPath(); c.arc(0.05, -1.55, 0.14 + k * 0.08, 0.4 + k, 2.2 + k); c.strokeStyle = k % 2 ? hell : dk; c.lineWidth = 0.03; c.globalAlpha = 0.6; c.stroke(); c.globalAlpha = 1; } }
    void lang;
}

function auge(c, s, o, bt, haut, mi, blinz) {
    const frau = o.frau, ex = s * 0.37 * bt, ey = -0.1, drehen = o.dreh || 0;
    const fern = s * drehen > 0 ? 1 - Math.abs(drehen) * 0.22 : 1 + Math.abs(drehen) * 0.06;
    const w = (frau ? 0.22 : 0.2) * fern, wt = klemm(1 + (mi.weite || 0) + (mi.lid < 0 ? -mi.lid : 0), 0.8, 1.5), h = (frau ? 0.135 : 0.115) * wt;
    const zu = klemm(blinz + Math.max(0, mi.lid || 0));        // Lidschluss 0…1
    const lidY = lerp(-h * 1.7, h * 0.9, zu);
    c.save(); c.translate(ex, ey);
    const mandel = () => { c.beginPath(); c.moveTo(-w, 0.01); c.quadraticCurveTo(0, -h * 3.0, w, 0.01); c.quadraticCurveTo(0, h * 2.1, -w, 0.01); c.closePath(); };
    mandel(); c.fillStyle = '#f6f2ec'; c.fill();
    c.save(); mandel(); c.clip();
    const bx = (o.blick ? o.blick[0] : 0) * 0.075 + drehen * 0.04, by = (o.blick ? o.blick[1] : 0) * 0.045, ir = 0.105 * (mi.glanz ? 1.12 : 1);
    kreis(c, bx, by - 0.005, ir, o.augen || '#5b4a3a');
    c.beginPath(); c.arc(bx, by - 0.005, ir, 0, PI2); c.lineWidth = 0.022; c.strokeStyle = dunkler(o.augen || '#5b4a3a', 0.5); c.stroke();
    kreis(c, bx, by, ir * 0.5, '#15110e');
    kreis(c, bx - ir * 0.35, by - ir * 0.4, ir * 0.3, 'rgba(255,255,255,.95)');
    kreis(c, bx + ir * 0.4, by + ir * 0.35, ir * 0.14, 'rgba(255,255,255,.6)');
    // Oberlid (Haut) und Schatten darunter
    c.fillStyle = misch(haut, '#5a3a30', 0.18); c.fillRect(-w - 0.1, -0.5, w * 2 + 0.2, lidY + 0.5);
    c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(-w - 0.1, lidY, w * 2 + 0.2, 0.035);
    c.restore();
    // Lidstrich + Wimpern
    c.lineCap = 'round'; c.strokeStyle = frau ? '#1c1411' : dunkler(o.haar || '#3a2a20', 0.4); c.lineWidth = frau ? 0.052 : 0.04;
    c.beginPath();
    if (zu > 0.55) { c.moveTo(-w, 0.01); c.quadraticCurveTo(0, lidY * 1.1 + 0.02, w, 0.01); }
    else { c.moveTo(-w, 0.012); c.quadraticCurveTo(0, Math.min(lidY, -h * 1.75) * 1.7, w, 0.012); }
    c.stroke();
    if (frau) { linie(c, [[s * w * 0.85, -0.03], [s * (w + 0.08), -0.1]], '#1c1411', 0.04); linie(c, [[s * w * 0.6, -0.08], [s * (w + 0.03), -0.17]], '#1c1411', 0.03); }
    c.strokeStyle = 'rgba(80,40,30,.28)'; c.lineWidth = 0.025; c.beginPath(); c.moveTo(-w * 0.8, 0.05); c.quadraticCurveTo(0, h * 2.4, w * 0.8, 0.05); c.stroke();
    // Lidfalte
    c.strokeStyle = 'rgba(90,50,40,.3)'; c.lineWidth = 0.028; c.beginPath(); c.moveTo(-w * 0.9, -0.1 - h * 0.4); c.quadraticCurveTo(0, -h * 4.2 - 0.04, w * 0.9, -0.1 - h * 0.4); c.stroke();
    c.restore();
    if (o.alter > 0.45) { c.save(); c.translate(ex, ey); for (let i = 0; i < 2; i++) linie(c, [[s * (w + 0.04), 0.0 + i * 0.05], [s * (w + 0.14), -0.02 + i * 0.09]], 'rgba(90,50,40,.25)', 0.02); c.restore(); }
}

function braue(c, s, o, bt, mi) {
    const sp = (s < 0 ? mi.bl : mi.br) || mi.b, [in_, au] = sp, frau = o.frau;
    const col = o.brauen || dunkler(o.haar || '#3a2a20', frau ? 0.1 : 0.0), dr = o.dreh || 0;
    const x0 = s * 0.12 * bt + dr * 0.07, x1 = s * 0.6 * bt + dr * 0.07, y0 = -0.4 - in_, y1 = -0.34 - au;
    const bogen = frau ? -0.14 : -0.07;
    c.lineCap = 'round'; c.strokeStyle = col;
    c.beginPath(); c.moveTo(x0, y0); c.quadraticCurveTo((x0 + x1) / 2, Math.min(y0, y1) + bogen, x1, y1);
    c.lineWidth = frau ? 0.06 : 0.095; c.stroke();
    if (!frau) { c.lineWidth = 0.05; c.globalAlpha = 0.6; c.beginPath(); c.moveTo(x0, y0 + 0.02); c.quadraticCurveTo((x0 + x1) / 2, Math.min(y0, y1) + bogen + 0.02, x1, y1 + 0.02); c.stroke(); c.globalAlpha = 1; }
}

function mund(c, o, mi, offen) {
    const [w0, k0, a0, sch] = mi.mund, a = Math.max(a0, offen * 0.4), w = w0 * (1 - offen * 0.18), k = k0 - offen * 0.04, yc = 0.56 + (o.dreh ? 0 : 0);
    const lip = o.lippen || (o.frau ? '#b8484f' : '#a45f55'), dr = (o.dreh || 0) * 0.12;
    const ly = (x) => yc - k * 0.55 * Math.pow(Math.abs(x) / w, 2) + (x > 0 ? 1 : -1) * sch * 0.12 * Math.abs(x) / w * -1;   // Mundwinkel hoch bei k>0
    const xl = -w + dr, xr = w + dr, yl = yc - k * 0.5 + sch * 0.12, yr = yc - k * 0.5 - sch * 0.12;
    c.lineCap = 'round'; c.lineJoin = 'round';
    void ly;
    if (a > 0.025) {
        c.beginPath(); c.moveTo(xl, yl); c.quadraticCurveTo(dr, yc - 0.1 + k * 0.1, xr, yr); c.quadraticCurveTo(dr, yc + a * 2.1 + 0.06, xl, yl); c.closePath();
        c.fillStyle = dunkler(lip, 0.78); c.fill();
        c.save(); c.clip();
        c.fillStyle = o.zaehne || '#f5efe6'; c.fillRect(xl, yc - 0.2, w * 2, 0.05 + a * 0.55);
        c.fillStyle = heller(lip, 0.06); c.beginPath(); c.ellipse(dr, yc + a * 1.5 + 0.06, w * 0.55, a * 0.65, 0, 0, PI2); c.fill();
        c.restore();
        c.beginPath(); c.moveTo(xl, yl); c.quadraticCurveTo(dr, yc - 0.1 + k * 0.1, xr, yr); c.strokeStyle = lip; c.lineWidth = o.frau ? 0.06 : 0.045; c.stroke();
        c.beginPath(); c.moveTo(xl, yl); c.quadraticCurveTo(dr, yc + a * 2.1 + 0.06, xr, yr); c.strokeStyle = lip; c.lineWidth = o.frau ? 0.09 : 0.05; c.stroke();
    } else {
        if (o.frau) {
            c.beginPath(); c.moveTo(xl, yl); c.quadraticCurveTo(dr, yc - 0.1 + k * 0.45, xr, yr); c.quadraticCurveTo(dr, yc + 0.17 + k * 0.1, xl, yl); c.closePath();
            c.fillStyle = lip; c.fill();
            c.beginPath(); c.moveTo(xl, yl); c.quadraticCurveTo(dr, yc + 0.02 + k * 0.4, xr, yr); c.strokeStyle = dunkler(lip, 0.4); c.lineWidth = 0.028; c.stroke();
            c.beginPath(); c.ellipse(dr - 0.05, yc + 0.07, 0.1, 0.025, 0, 0, PI2); c.fillStyle = 'rgba(255,255,255,.28)'; c.fill();
        } else {
            c.beginPath(); c.moveTo(xl, yl); c.quadraticCurveTo(dr, yc + 0.02 + k * 0.5, xr, yr);
            c.strokeStyle = dunkler(lip, 0.45); c.lineWidth = 0.05; c.stroke();
            c.beginPath(); c.moveTo(xl + 0.12, yc + 0.09 + k * 0.1); c.quadraticCurveTo(dr, yc + 0.17 + k * 0.1, xr - 0.12, yc + 0.09 + k * 0.1); c.strokeStyle = 'rgba(120,60,50,.35)'; c.lineWidth = 0.03; c.stroke();
        }
    }
    if (k > 0.15) { [[xl, yl, -1], [xr, yr, 1]].forEach(([x, y, s]) => linie(c, [[x + s * 0.05, y - 0.02], [x + s * 0.1, y - 0.1], [x + s * 0.09, y - 0.16]], 'rgba(120,60,50,.35)', 0.025)); }
}

function nase(c, o, haut, bt) {
    const dr = (o.dreh || 0) * 0.13, sh = misch(haut, '#4a2a22', 0.32);
    c.lineCap = 'round';
    c.beginPath(); c.moveTo(0.02 + dr * 0.6, -0.18); c.quadraticCurveTo(0.08 + dr, 0.1, 0.1 + dr, 0.27); c.strokeStyle = mitAlpha(sh, 0.4); c.lineWidth = 0.05; c.stroke();
    c.beginPath(); c.moveTo(-0.16 + dr, 0.3); c.quadraticCurveTo(dr, 0.4, 0.16 + dr, 0.3); c.strokeStyle = mitAlpha(sh, 0.8); c.lineWidth = 0.04; c.stroke();
    kreis(c, -0.1 + dr, 0.335, 0.032, mitAlpha('#2a1410', 0.55), 0.02); kreis(c, 0.1 + dr, 0.335, 0.032, mitAlpha('#2a1410', 0.55), 0.02);
    kreis(c, dr - 0.02, 0.24, 0.045, 'rgba(255,255,255,.22)', 0.06);
    void bt;
}

export function kopf(c, x, y, r, o = {}) { kopfTeil(c, x, y, r, o, 'alles'); }
function kopfTeil(c, x, y, r, o, teil) {
    const frau = !!o.frau, mi = MIMIK[o.mimik || 'neutral'] || MIMIK.neutral, dr = klemm(o.dreh || 0, -1, 1), bt = 1 - Math.abs(dr) * 0.1;
    const haut = o.haut || (frau ? '#f0c5a6' : '#e3b08c'), haar = o.haar || '#4a3323', dk = dunkler(haar, 0.28), hell = heller(haar, 0.4);
    const blinz = o.blinzeln || 0, lic = o.licht || { x: -0.5, art: 'weich' };
    c.save(); c.translate(x, y); c.rotate(o.neigung || 0); c.scale(r, r);
    if (o.kontur) { c.lineJoin = 'round'; }
    if (teil !== 'vorn') frisurHinten(c, { ...o, frau }, haar, dk);
    if (teil === 'hinten') { c.restore(); return; }
    // Ohren
    if (o.ohr !== false) [-1, 1].forEach((s) => {
        const ox = s * 0.83 * bt + dr * 0.1, sicht = s * dr > 0.55 ? 0 : 1; if (!sicht) return;
        c.beginPath(); c.ellipse(ox, 0.08, 0.12, 0.22, s * 0.15, 0, PI2); c.fillStyle = misch(haut, '#7a3a2a', 0.1); c.fill();
    });
    // Gesicht
    c.save(); c.translate(dr * 0.06, 0); umriss(c, frau, bt);
    const g = c.createLinearGradient(-0.8, -1, 0.8, 1); g.addColorStop(0, heller(haut, 0.06)); g.addColorStop(1, dunkler(haut, 0.1));
    c.fillStyle = g; c.fill();
    if (o.kontur) { c.strokeStyle = o.kontur; c.lineWidth = 0.05; c.stroke(); }
    c.save(); umriss(c, frau, bt); c.clip();
    // Wangen
    const wr = (mi.wange || 0) * (o.wange === undefined ? 1 : o.wange) + (o.wange || 0) * 0.4;
    if (wr > 0 || frau) { [-1, 1].forEach((s) => { const g2 = c.createRadialGradient(s * 0.5 * bt + dr * 0.08, 0.32, 0, s * 0.5 * bt + dr * 0.08, 0.32, 0.32); g2.addColorStop(0, `rgba(235,110,110,${0.32 * Math.max(wr, frau ? 0.5 : 0)})`); g2.addColorStop(1, 'rgba(235,110,110,0)'); c.fillStyle = g2; c.fillRect(s * 0.5 - 0.4, 0, 0.8, 0.7); }); }
    // Falten
    if (o.alter > 0.2) { for (let i = 0; i < 3; i++) linie(c, [[-0.4, -0.62 + i * 0.07], [0, -0.67 + i * 0.07], [0.4, -0.62 + i * 0.07]], `rgba(90,50,40,${0.12 * o.alter * 2})`, 0.02); }
    c.restore(); // clip
    // Gesichtszüge
    c.translate(dr * 0.1, 0);
    [-1, 1].forEach((s) => braue(c, s, { ...o, frau }, bt, mi));
    [-1, 1].forEach((s) => auge(c, s, { ...o, frau }, bt, haut, mi, blinz));
    if (mi.nass) kreis(c, -0.42 * bt, 0.1, 0.035, 'rgba(180,220,255,.8)', 0.06);
    nase(c, o, haut, bt);
    if (o.bart) {
        c.beginPath(); c.moveTo(-0.82, 0.05); c.bezierCurveTo(-0.8, 0.8, -0.4, 1.12, 0, 1.12); c.bezierCurveTo(0.4, 1.12, 0.8, 0.8, 0.82, 0.05);
        c.bezierCurveTo(0.7, 0.4, 0.5, 0.42, 0.3, 0.46); c.bezierCurveTo(0.1, 0.4, -0.1, 0.4, -0.3, 0.46); c.bezierCurveTo(-0.5, 0.42, -0.7, 0.4, -0.82, 0.05);
        c.moveTo(0.42, 0.6); c.ellipse(0, 0.6, 0.42, 0.15, 0, 0, PI2); c.fillStyle = o.bart; c.fill('evenodd');
    }
    mund(c, { ...o, frau }, mi, o.sprich || 0);
    if (o.schnurr) {
        const sc = o.schnurr; c.fillStyle = sc;
        c.beginPath(); c.moveTo(0, 0.43); c.bezierCurveTo(-0.25, 0.36, -0.55, 0.42, -0.62, 0.6); c.bezierCurveTo(-0.5, 0.52, -0.25, 0.5, 0, 0.5);
        c.bezierCurveTo(0.25, 0.5, 0.5, 0.52, 0.62, 0.6); c.bezierCurveTo(0.55, 0.42, 0.25, 0.36, 0, 0.43); c.fill();
    }
    c.translate(-dr * 0.1, 0);
    // Licht und Schatten (über den Zügen)
    c.save(); umriss(c, frau, bt); c.clip();
    if (lic.art === 'hart') {
        const sx = lic.x || -0.5, seite = sx < 0 ? 1 : -1;
        c.beginPath(); c.moveTo(seite * (0.1 - sx * 0.3), -1.2); c.bezierCurveTo(seite * 0.05, -0.4, seite * 0.2, 0.3, seite * 0.0, 1.2); c.lineTo(seite * 1.5, 1.2); c.lineTo(seite * 1.5, -1.2); c.closePath();
        c.fillStyle = mitAlpha(lic.farbe || '#0b1220', lic.staerke || 0.5); c.fill();
    } else {
        const lx = (lic.x || -0.5) * 0.5, rg = c.createRadialGradient(lx, -0.3, 0.1, 0, 0.1, 1.15);
        rg.addColorStop(0, 'rgba(255,255,255,.1)'); rg.addColorStop(0.6, 'rgba(255,255,255,0)'); rg.addColorStop(1, 'rgba(90,40,30,.25)');
        c.fillStyle = rg; c.fillRect(-1.2, -1.2, 2.4, 2.4);
    }
    c.restore();
    c.restore();
    frisurVorn(c, { ...o, frau }, haar, dk, hell);
    if (o.brille) { const bc = o.brille; [-1, 1].forEach((s) => { c.beginPath(); c.roundRect(s * 0.37 * bt - 0.27 + dr * 0.1, -0.3, 0.54, 0.4, 0.14); c.fillStyle = 'rgba(180,220,255,.16)'; c.fill(); c.strokeStyle = bc; c.lineWidth = 0.055; c.stroke(); });
        linie(c, [[-0.1 + dr * 0.1, -0.12], [0.1 + dr * 0.1, -0.12]], bc, 0.05); linie(c, [[-0.64 * bt, -0.12], [-0.84, -0.1]], bc, 0.04); linie(c, [[0.64 * bt, -0.12], [0.84, -0.1]], bc, 0.04); }
    if (o.hut) hut(c, o, dr);
    c.restore();
}

function hut(c, o, dr) {
    const f = o.hutFarbe || '#3a3a3a', f2 = o.hutFarbe2 || '#c23b32', a = o.hut;
    if (a === 'hut') {            // Filzhut mit breiter Krempe, wirft Schatten über die Augen
        c.beginPath(); c.moveTo(-0.84, -0.56); c.bezierCurveTo(-0.9, -1.3, -0.5, -1.75, 0, -1.75); c.bezierCurveTo(0.5, -1.75, 0.9, -1.3, 0.84, -0.56); c.closePath(); c.fillStyle = f; c.fill();
        c.beginPath(); c.moveTo(-0.86, -0.7); c.quadraticCurveTo(0, -0.82, 0.86, -0.7); c.lineTo(0.86, -0.92); c.quadraticCurveTo(0, -1.04, -0.86, -0.92); c.closePath(); c.fillStyle = f2; c.fill();
        c.beginPath(); c.ellipse(0, -0.56, 1.45, 0.22, -0.03, 0, PI2); c.fillStyle = dunkler(f, 0.12); c.fill();
        c.beginPath(); c.ellipse(0, -0.56, 1.45, 0.22, -0.03, 0.05, PI - 0.05); c.fillStyle = dunkler(f, 0.3); c.fill();
        const sg = c.createLinearGradient(0, -0.4, 0, 0.12); sg.addColorStop(0, 'rgba(6,10,22,.55)'); sg.addColorStop(1, 'rgba(6,10,22,0)'); c.fillStyle = sg; c.fillRect(-0.85, -0.4, 1.7, 0.55);
    } else if (a === 'bommel' || a === 'muetze') {
        c.beginPath(); c.moveTo(-0.9, -0.5); c.bezierCurveTo(-1.0, -1.3, -0.5, -1.62, 0, -1.62); c.bezierCurveTo(0.5, -1.62, 1.0, -1.3, 0.9, -0.5); c.closePath(); c.fillStyle = f; c.fill();
        c.beginPath(); c.roundRect(-0.94, -0.74, 1.88, 0.34, 0.16); c.fillStyle = f2; c.fill();
        for (let i = -4; i < 5; i++) linie(c, [[i * 0.2, -0.72], [i * 0.2, -0.42]], 'rgba(0,0,0,.18)', 0.03);
        if (a === 'bommel') { kreis(c, 0, -1.74, 0.26, f2); kreis(c, -0.06, -1.79, 0.1, heller(f2, 0.3)); }
    } else if (a === 'ushanka') {
        c.beginPath(); c.moveTo(-0.98, 0.35); c.bezierCurveTo(-1.14, -0.9, -0.6, -1.62, 0, -1.62); c.bezierCurveTo(0.6, -1.62, 1.14, -0.9, 0.98, 0.35); c.lineTo(0.72, 0.35); c.lineTo(0.72, -0.4); c.quadraticCurveTo(0, -0.6, -0.72, -0.4); c.lineTo(-0.72, 0.35); c.closePath();
        c.fillStyle = f; c.fill();
        for (let i = 0; i < 26; i++) { const an = -PI + i * PI / 25; linie(c, [[Math.cos(an) * 0.98, -0.3 + Math.sin(an) * 1.2], [Math.cos(an) * 1.1, -0.3 + Math.sin(an) * 1.32]], f, 0.14); }
        c.beginPath(); c.roundRect(-0.92, -0.74, 1.84, 0.34, 0.14); c.fillStyle = heller(f, 0.15); c.fill();
    } else if (a === 'helm') {
        c.beginPath(); c.arc(0, -0.1, 1.2, 0, PI2); c.fillStyle = 'rgba(180,215,240,.18)'; c.fill();
        c.lineWidth = 0.09; c.strokeStyle = f; c.stroke();
        c.beginPath(); c.arc(-0.1, -0.3, 0.95, -2.5, -1.6); c.strokeStyle = 'rgba(255,255,255,.55)'; c.lineWidth = 0.07; c.stroke();
    } else if (a === 'kappe') {
        c.beginPath(); c.moveTo(-0.88, -0.55); c.bezierCurveTo(-0.95, -1.35, -0.5, -1.6, 0, -1.6); c.bezierCurveTo(0.5, -1.6, 0.95, -1.35, 0.88, -0.55); c.closePath(); c.fillStyle = f; c.fill();
        c.beginPath(); c.roundRect(-0.9, -0.72, 1.8, 0.2, 0.1); c.fillStyle = f2; c.fill();
        c.beginPath(); c.ellipse(0.1, -0.52, 1.0, 0.15, 0.04, 0, PI); c.fillStyle = dunkler(f, 0.3); c.fill();
        fuenf(c, 0, -1.1, 0.15, f2);
    }
    void dr;
}
function fuenf(c, x, y, r, f) { c.beginPath(); for (let i = 0; i < 10; i++) { const a = -PI / 2 + i * PI / 5, rr = i % 2 ? r * 0.4 : r; c.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } c.closePath(); c.fillStyle = f; c.fill(); }

// ---------------- Hand ----------------
export function hand(c, x, y, s, art = 'offen', winkel = 0, haut = '#e3b08c', o = {}) {
    // Hand zeigt in Ruhelage nach oben (Finger bei −y); Länge ≈ s
    const dk = dunkler(haut, 0.22), br = 0.088;
    c.save(); c.translate(x, y); c.rotate(winkel); c.scale(s, s); c.translate(0, -0.36); c.lineCap = 'round'; c.lineJoin = 'round';
    const finger = (bx, tx, ty, l = 0.085) => { linie(c, [[bx, 0.02], [bx + (tx - bx) * 0.5, ty * 0.55], [tx, ty]], dk, l + 0.03); linie(c, [[bx, 0.02], [bx + (tx - bx) * 0.5, ty * 0.55], [tx, ty]], haut, l); };
    const handteller = () => { c.beginPath(); c.roundRect(-0.2, -0.08, 0.4, 0.46, 0.14); c.fillStyle = haut; c.fill(); c.strokeStyle = dk; c.lineWidth = 0.02; c.stroke(); };
    if (art === 'faust' || art === 'daumen') {
        handteller();
        for (let i = 0; i < 4; i++) { const fx = -0.15 + i * 0.1; c.beginPath(); c.roundRect(fx - 0.05, -0.14, 0.11, 0.22, 0.05); c.fillStyle = haut; c.fill(); c.strokeStyle = dk; c.lineWidth = 0.02; c.stroke(); }
        if (art === 'daumen') { finger(0.17, 0.3, -0.34, 0.1); } else { c.beginPath(); c.roundRect(-0.2, 0.0, 0.34, 0.12, 0.06); c.fillStyle = haut; c.fill(); c.strokeStyle = dk; c.stroke(); }
    } else if (art === 'zeigt') {
        handteller();
        finger(-0.12, -0.12, -0.62, 0.085);
        for (let i = 1; i < 4; i++) { const fx = -0.12 + i * 0.085; c.beginPath(); c.roundRect(fx - 0.04, -0.12, 0.09, 0.2, 0.04); c.fillStyle = haut; c.fill(); c.strokeStyle = dk; c.lineWidth = 0.018; c.stroke(); }
        finger(0.17, 0.3, -0.14, 0.095);
    } else {
        const sp = o.spreiz === undefined ? 1 : o.spreiz, L = [0.55, 0.62, 0.58, 0.45];
        finger(0.2, 0.42 + 0.12 * sp, -0.12, 0.095);
        for (let i = 0; i < 4; i++) { const bx = -0.145 + i * 0.097, a = (i - 1.5) * 0.16 * sp; finger(bx, bx + Math.sin(a) * L[i], -Math.cos(a) * L[i], 0.082); }
        handteller();
    }
    c.restore();
}

// ---------------- Körper ----------------
function schulterBahn(c, sw, ob, unten) {
    c.beginPath(); c.moveTo(-0.34, ob - 0.1);
    c.bezierCurveTo(-0.6, ob + 0.05, -sw * 0.78, ob + 0.05, -sw, ob + 0.55);
    c.bezierCurveTo(-sw * 1.08, ob + 1.0, -sw * 1.08, unten * 0.5, -sw * 1.06, unten);
    c.lineTo(sw * 1.06, unten);
    c.bezierCurveTo(sw * 1.08, unten * 0.5, sw * 1.08, ob + 1.0, sw, ob + 0.55);
    c.bezierCurveTo(sw * 0.78, ob + 0.05, 0.6, ob + 0.05, 0.34, ob - 0.1);
    c.closePath();
}
const ARMPOSEN = {
    ruhe: { l: [-1.55, 7, 'offen', 0.1], r: [1.55, 7, 'offen', -0.1] },
    brust: { l: [-0.35, 3.6, 'offen', 0.6], r: [0.5, 3.4, 'offen', -0.6] },
    kinn: { r: [0.38, 1.35, 'zeigt', -0.35], l: [-1.2, 7, 'offen', 0.1] },
    telefon: { r: [0.98, 0.15, 'faust', 0.3], l: [-1.4, 7, 'offen', 0.1] },
    breit: { l: [-3.4, 3.4, 'offen', 0.5], r: [3.4, 3.4, 'offen', -0.5] },
    zeigt: { r: [3.5, 2.6, 'zeigt', 1.45], l: [-1.4, 7, 'offen', 0.1] },
    winkt: { r: [3.0, 1.2, 'offen', -0.25], l: [-1.4, 7, 'offen', 0.1] },
    herz: { l: [-0.3, 3.1, 'faust', 0.4], r: [0.3, 3.1, 'faust', -0.4] },
};
function arm(c, s, sx, sy, hx, hy, breite, farbe, o, aussen) {
    const up = 2.0, fo = 1.7, dx = hx - sx, dy = hy - sy, l = Math.min(Math.hypot(dx, dy), up + fo - 0.05), k = Math.sqrt(Math.max(0, up * up - Math.pow((l * l + up * up - fo * fo) / (2 * l), 2)));
    const ux = dx / (l || 1), uy = dy / (l || 1), a = (l * l + up * up - fo * fo) / (2 * l), mx = sx + ux * a, my = sy + uy * a;
    const c1 = [mx - uy * k, my + ux * k], c2 = [mx + uy * k, my - ux * k], e = (aussen ? s * c1[0] > s * c2[0] : c1[1] + 0.25 * s * c1[0] > c2[1] + 0.25 * s * c2[0]) ? c1 : c2;
    const ex = e[0], ey = e[1], hx2 = sx + ux * l, hy2 = sy + uy * l;
    linie(c, [[sx, sy], [ex, ey]], farbe, breite); linie(c, [[ex, ey], [hx2, hy2]], farbe, breite * 0.82);
    linie(c, [[ex + (hx2 - ex) * 0.84, ey + (hy2 - ey) * 0.84], [hx2, hy2]], dunkler(farbe, 0.18), breite * 0.84);
    const ang = Math.atan2(hy2 - ey, hx2 - ex) + PI / 2;
    return [hx2, hy2, ang];
}

export function halbfigur(c, x, y, r, o = {}) {
    kopfTeil(c, x, y, r, o, 'hinten');
    const frau = !!o.frau, haut = o.haut || (frau ? '#f0c5a6' : '#e3b08c'), farbe = o.farbe || '#4a5a7a', farbe2 = o.farbe2 || '#c23b32';
    const sw = o.breit || (frau ? 1.62 : 1.85), kl = o.kleidung || 'pulli', dr = o.dreh || 0, ob = 1.55, unten = 14;
    const pose = typeof o.arme === 'string' ? ARMPOSEN[o.arme] : (o.arme || ARMPOSEN.ruhe);
    c.save(); c.translate(x, y); c.rotate((o.neigung || 0) * 0.18); c.scale(r, r);
    if (o.arm_hinten) o.arm_hinten(c);
    // Hals
    c.beginPath(); c.moveTo(-0.33, 0.5); c.lineTo(-0.34, ob); c.lineTo(0.34, ob); c.lineTo(0.33, 0.5); c.closePath(); c.fillStyle = misch(haut, '#6a3a30', 0.1); c.fill();
    // Körper
    schulterBahn(c, sw, ob, unten);
    const gk = c.createLinearGradient(-sw, ob, sw, unten * 0.3); gk.addColorStop(0, heller(farbe, 0.08)); gk.addColorStop(1, dunkler(farbe, 0.22));
    c.fillStyle = kl === 'raumanzug' ? '#e6e8ec' : gk; c.fill();
    if (kl === 'raumanzug') { c.save(); schulterBahn(c, sw, ob, unten); c.clip(); const rg = c.createLinearGradient(-sw, 0, sw, 0); rg.addColorStop(0, 'rgba(255,255,255,.4)'); rg.addColorStop(0.6, 'rgba(120,130,150,.0)'); rg.addColorStop(1, 'rgba(60,70,100,.35)'); c.fillStyle = rg; c.fillRect(-4, 0, 8, 15); c.restore(); }
    if (o.kontur) { c.strokeStyle = o.kontur; c.lineWidth = 0.06; c.stroke(); }
    c.save(); schulterBahn(c, sw, ob, unten); c.clip();
    if (kl === 'pulli') {
        c.beginPath(); c.ellipse(0, ob - 0.05, 0.55, 0.3, 0, 0, PI); c.fillStyle = misch(haut, '#6a3a30', 0.1); c.fill();
        c.beginPath(); c.ellipse(0, ob - 0.1, 0.62, 0.34, 0, 0.1, PI - 0.1); c.strokeStyle = heller(farbe, 0.2); c.lineWidth = 0.17; c.stroke();
        for (let i = -5; i <= 5; i++) linie(c, [[i * 0.3, 3], [i * 0.3 + 0.1, 14]], 'rgba(0,0,0,.07)', 0.04);
    } else if (kl === 'rolli') {
        c.beginPath(); c.roundRect(-0.46, 1.0, 0.92, 0.6, 0.2); c.fillStyle = heller(farbe, 0.12); c.fill();
        for (let i = -3; i <= 3; i++) linie(c, [[i * 0.14, 1.04], [i * 0.14, 1.58]], 'rgba(0,0,0,.12)', 0.03);
    } else if (kl === 'anzug' || kl === 'trench' || kl === 'mantel') {
        const hem = kl === 'anzug' ? '#f4f1ea' : dunkler(farbe, 0.4);
        vieleck(c, [[-0.34, ob - 0.1], [0.34, ob - 0.1], [0.0, 4.4]], hem);
        if (kl === 'anzug') { vieleck(c, [[-0.08, ob + 0.02], [0.08, ob + 0.02], [0.14, 2.0], [0, 2.8], [-0.14, 2.0]], farbe2); vieleck(c, [[-0.2, ob - 0.06], [0.2, ob - 0.06], [0.06, ob + 0.12], [-0.06, ob + 0.12]], dunkler(farbe2, 0.2)); }
        const rev = (s) => { vieleck(c, [[s * 0.34, ob - 0.1], [s * 0.2, 4.6], [s * 0.04, 3.2], [s * 0.92, ob + 0.45], [s * 0.78, ob - 0.22], [s * 0.5, ob - 0.45]], dunkler(farbe, 0.06), dunkler(farbe, 0.4), 0.03); };
        rev(-1); rev(1);
        if (kl !== 'anzug') { [-1, 1].forEach((s) => vieleck(c, [[s * 0.3, ob - 0.5], [s * 0.74, ob - 0.3], [s * 0.9, ob + 0.4], [s * 0.4, ob + 0.15]], heller(farbe, 0.08), dunkler(farbe, 0.4), 0.03)); }
        for (let i = 0; i < 3; i++) kreis(c, 0.28, 5.2 + i * 1.3, 0.1, dunkler(farbe, 0.5));
        if (kl === 'trench') { c.fillStyle = dunkler(farbe, 0.3); c.fillRect(-sw * 1.1, 6.6, sw * 2.2, 0.38); c.fillStyle = heller(farbe, 0.2); c.fillRect(-0.12, 6.55, 0.3, 0.48); }
    } else if (kl === 'raumanzug') {
        c.beginPath(); c.ellipse(0, ob - 0.15, 0.78, 0.4, 0, 0, PI2); c.fillStyle = '#c9cdd4'; c.fill(); c.lineWidth = 0.08; c.strokeStyle = '#9aa1ad'; c.stroke();
        c.beginPath(); c.roundRect(-0.9, 2.5, 1.8, 1.1, 0.14); c.fillStyle = '#d4d8de'; c.fill(); c.strokeStyle = '#a7aeb9'; c.lineWidth = 0.05; c.stroke();
        for (let i = 0; i < 4; i++) kreis(c, -0.6 + i * 0.4, 3.05, 0.1, i % 2 ? '#d33a2f' : '#2a8f55');
        c.beginPath(); c.roundRect(1.1, 2.1, 0.7, 0.45, 0.06); c.fillStyle = '#d33a2f'; c.fill(); fuenf(c, 1.45, 2.32, 0.15, '#ffe27a');
        c.beginPath(); c.roundRect(-1.8, 2.1, 0.7, 0.45, 0.06); c.fillStyle = farbe; c.fill();
    } else if (kl === 'kleid') {
        c.beginPath(); c.moveTo(-0.5, ob - 0.1); c.quadraticCurveTo(0, ob + 0.75, 0.5, ob - 0.1); c.lineTo(0.5, ob - 0.3); c.lineTo(-0.5, ob - 0.3); c.fillStyle = misch(haut, '#6a3a30', 0.05); c.fill();
        c.beginPath(); c.moveTo(-0.5, ob - 0.1); c.quadraticCurveTo(0, ob + 0.75, 0.5, ob - 0.1); c.strokeStyle = heller(farbe, 0.25); c.lineWidth = 0.08; c.stroke();
        for (let i = 0; i < 9; i++) { const a = 0.35 + i * 0.28; kreis(c, Math.cos(a) * 0.48, ob + 0.12 + Math.sin(a) * 0.5, 0.05, '#f4efe6'); }
    } else if (kl === 'kittel') {
        vieleck(c, [[-0.34, ob - 0.1], [0.34, ob - 0.1], [0.0, 4.2]], '#5a7a9a');
        [-1, 1].forEach((s) => vieleck(c, [[s * 0.3, ob - 0.4], [s * 0.7, ob - 0.2], [s * 0.18, 4.6]], heller(farbe, 0.2)));
    }
    if (o.falten !== false) { [-1, 1].forEach((s) => { c.beginPath(); c.moveTo(s * sw * 0.7, ob + 1.2); c.quadraticCurveTo(s * sw * 0.45, 4, s * sw * 0.6, 8); c.strokeStyle = 'rgba(0,0,0,.1)'; c.lineWidth = 0.07; c.stroke(); }); }
    c.restore();
    if (o.schal) {
        c.beginPath(); c.moveTo(-0.62, ob - 0.42); c.quadraticCurveTo(0, ob + 0.38, 0.62, ob - 0.42); c.lineTo(0.72, ob + 0.16); c.quadraticCurveTo(0, ob + 0.72, -0.72, ob + 0.16); c.closePath(); c.fillStyle = o.schal; c.fill();
        c.beginPath(); c.roundRect(0.1, ob + 0.15, 0.55, 1.9, 0.2); c.fillStyle = dunkler(o.schal, 0.1); c.fill();
        for (let i = 0; i < 4; i++) linie(c, [[0.18, ob + 0.5 + i * 0.4], [0.6, ob + 0.5 + i * 0.4]], 'rgba(255,255,255,.35)', 0.07);
    }
    // Kopf
    c.translate(0, 0); c.rotate(-(o.neigung || 0) * 0.18);
    c.save(); c.rotate(0); c.restore();
    c.beginPath(); c.ellipse(0.0, 1.07, 0.45, 0.12, 0, 0, PI2); c.fillStyle = 'rgba(70,30,25,.28)'; c.fill();
    c.restore();
    kopfTeil(c, x, y, r, o, 'vorn');
    // Arme (über dem Kopf, damit Hände vorm Gesicht liegen)
    c.save(); c.translate(x, y); c.scale(r, r);
    const t = o.t || 0;
    [['l', -1], ['r', 1]].forEach(([k, s]) => {
        const p = pose[k]; if (!p || p[1] >= 6) return;
        let [hx, hy, art, wk] = p; const sx = s * (sw - 0.22), sy = ob + 0.55;
        if (o.wink && s === 1 && art === 'offen' && pose === ARMPOSEN.winkt) wk += Math.sin(t * 7) * 0.35;
        const [ax, ay, ang] = arm(c, s, sx, sy, hx, hy, 0.66, kl === 'raumanzug' ? '#dfe2e7' : farbe, o, p[4] === 'aussen');
        const ht = kl === 'raumanzug' ? '#d8dce2' : haut;
        if (kl === 'raumanzug') kreis(c, ax, ay, 0.34, '#c4c9d2');
        hand(c, ax, ay, 1.15, art, ang + (wk || 0) * 0.5, kl === 'raumanzug' ? ht : haut, o.hand || {});
        void ang;
    });
    if (o.vorn) o.vorn(c);
    c.restore();
}

// ---------------- Darsteller: Figur mit Mundbewegung, Blinzeln und leichtem Atmen ----------------
// name = Name, wie er in `wer` der Szene steht (Betonung egal); basis = feste Optionen der Rolle; extra = Mimik/Geste dieser Einstellung
export function darsteller(c, t, szene, name, basis, x, y, r, extra = {}) {
    const an = spricht(szene, name), saat = basis.saat || name.length * 1.7, atem = Math.sin(t * 1.7 + saat) * 0.012;
    halbfigur(c, x, y + atem * r * 0.6, r, {
        ...basis, t, sprich: mundauf(t, an, saat) * (basis.frau ? 1 : 1.15), blinzeln: blinzeln(t, saat),
        neigung: (basis.neigung || 0) + Math.sin(t * 0.9 + saat) * 0.015 + (an ? Math.sin(t * 4 + saat) * 0.012 : 0), ...extra,
    });
    return an;
}
