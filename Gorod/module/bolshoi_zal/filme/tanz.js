// Gemeinsames für die Aufführungen im Bolschoi: die gemalte Bühne (Prospekt, Kulissen, Boden, Rampenlicht) und Tänzer.
// Tänzer: Fußpunkt (x, y), Höhe h; Maße in Körperhöhen (Scheitel −1). Unten (y > 450) liegt das Untertitelband.
import { B, H, verlauf, kreis, vieleck, linie, ebene, schein, zufall } from './pinsel.js';

export const BODEN = 452;

// Bühne: hinten(c) malt den Prospekt, danach Boden und Kulissen. Alles Feste in eine Schicht.
export function buehne(c, name, hinten, { boden = ['#6b4a34', '#2e1d14'], kulisse = '#140d18' } = {}) {
    c.drawImage(ebene('tanz-' + name, (e) => {
        hinten(e);
        e.fillStyle = verlauf(e, 0, 400, 0, H, [[0, boden[0]], [1, boden[1]]]); e.fillRect(0, 400, B, H - 400);
        e.strokeStyle = 'rgba(0,0,0,.22)'; e.lineWidth = 2;
        for (let i = -12; i <= 12; i++) { e.beginPath(); e.moveTo(B / 2 + i * 44, 400); e.lineTo(B / 2 + i * 150, H); e.stroke(); }
    }), 0, 0);
    c.drawImage(ebene('tanz-' + name + '-vorn', (e) => {
        [[0, 1], [B, -1]].forEach(([x, s]) => {      // Seitenkulissen und roter Vorhangrand
            vieleck(e, [[x, 0], [x + s * 86, 0], [x + s * 58, 250], [x + s * 74, 448], [x, 470]], kulisse);
            vieleck(e, [[x, 0], [x + s * 44, 0], [x + s * 22, 300], [x + s * 34, H], [x, H]], '#7a0f18');
            linie(e, [[x + s * 44, 0], [x + s * 22, 300], [x + s * 34, H]], '#d9ac4e', 4);
        });
        e.fillStyle = '#7a0f18'; e.fillRect(0, 0, B, 28);
        for (let i = 0; i <= 12; i++) kreis(e, i * B / 12, 28, B / 24, '#7a0f18', 22);
        for (let i = 0; i <= 12; i++) kreis(e, i * B / 12 + B / 24, 30, 6, '#d9ac4e', 8);
    }), 0, 0);
}
export function spot(c, x, y = BODEN - 10, r = 150, farbe = '#fff2cf', a = 0.22) { schein(c, x, y - r * 0.6, r * 1.1, farbe, a); c.save(); c.globalAlpha = a * 0.9; kreis(c, x, y + 4, r * 0.75, farbe, r * 0.13); c.restore(); }

const HAUT = '#f0c6a4';
function kopf(c, haar, o) {
    linie(c, [[0, -0.8], [0.004, -0.86]], HAUT, 0.042);
    if (o.frau) kreis(c, -0.045, -0.945, 0.038, haar);
    kreis(c, 0.004, -0.915, 0.06, HAUT, 0.072);
    c.beginPath(); c.ellipse(0.0, -0.933, 0.066, 0.066, 0, Math.PI * 0.86, Math.PI * 2.02); c.quadraticCurveTo(0.02, -0.955, -0.03, -0.93); c.quadraticCurveTo(-0.05, -0.91, -0.06, -0.885); c.closePath(); c.fillStyle = haar; c.fill();
    kreis(c, 0.028, -0.918, 0.0075, '#2a1c14'); linie(c, [[0.022, -0.882], [0.042, -0.884]], '#b5524a', 0.008);
    if (o.krone) vieleck(c, [[-0.045, -0.975], [-0.052, -1.035], [-0.022, -1.0], [0.005, -1.05], [0.03, -1.0], [0.058, -1.035], [0.052, -0.975]], o.krone);
    if (o.federn) [-1, 1].forEach(s => linie(c, [[0.0, -0.975], [s * 0.05, -0.965], [s * 0.062, -0.9]], o.federn, 0.022));
}
// Arm als weicher Bogen von der Schulter; w = Winkel der Hand (0 = waagrecht nach außen, + = nach oben)
function arm(c, s, w, farbe, dick = 0.03, lang = 0.36) {
    const sx = s * 0.075, sy = -0.765, mx = sx + s * Math.cos(w * 0.45) * lang * 0.52, my = sy - Math.sin(w * 0.45 - 0.25) * lang * 0.5, hx = sx + s * Math.cos(w) * lang, hy = sy - Math.sin(w) * lang;
    c.strokeStyle = farbe; c.lineWidth = dick; c.lineCap = 'round'; c.beginPath(); c.moveTo(sx, sy); c.quadraticCurveTo(mx, my, hx, hy); c.stroke();
    kreis(c, hx, hy, dick * 0.55, farbe);
}
// Ballerina: tutu, spitze (auf den Zehen), fluegel = Armwinkel [links, rechts], arabeske = Bein nach hinten
export function ballerina(c, x, y, h, { tutu = '#f6f7fb', mieder = tutu, haar = '#4a2f1c', arme = [0.2, 0.2], arabeske = 0, blick = 1, krone = '#dfe8f2', federn = null, schatten = true } = {}) {
    c.save(); c.translate(x, y); c.scale(blick * h, h);
    if (schatten) { c.save(); c.globalAlpha = 0.3; kreis(c, 0, 0.005, 0.14, '#000', 0.022); c.restore(); }
    const bein = (pkt) => { linie(c, pkt, '#f3d6c0', 0.042); const [ex, ey] = pkt[pkt.length - 1], [vx, vy] = pkt[pkt.length - 2], l = Math.hypot(ex - vx, ey - vy) || 1; linie(c, [[ex, ey], [ex + (ex - vx) / l * 0.055, ey + (ey - vy) / l * 0.055]], '#f2b9b4', 0.032); };
    if (arabeske > 0.02) bein([[-0.03, -0.5], [-0.17 - 0.1 * arabeske, -0.3 - 0.2 * arabeske], [-0.24 - 0.24 * arabeske, -0.1 - 0.42 * arabeske]]);
    else bein([[-0.035, -0.5], [-0.03, -0.28], [-0.022, -0.055]]);
    bein([[0.035, -0.5], [0.026, -0.28], [0.018, -0.055]]);
    arm(c, -1, arme[0], '#e9bd9c');
    // Tutu: flache, gezackte Scheibe in drei Lagen
    for (let k = 2; k >= 0; k--) {
        const r = 0.22 + k * 0.022, yy = -0.515 + k * 0.022;
        c.beginPath(); c.moveTo(-0.06, -0.555);
        for (let i = 0; i <= 12; i++) { const u = i / 12, px = -r + 2 * r * u; c.lineTo(px, yy + (i % 2 ? 0.022 : -0.004) - Math.sin(u * Math.PI) * -0.012); }
        c.lineTo(0.06, -0.555); c.closePath(); c.fillStyle = k ? tutu : tutu; c.globalAlpha = k ? 0.75 : 1; c.fill(); c.globalAlpha = 1;
        c.strokeStyle = 'rgba(60,70,110,.25)'; c.lineWidth = 0.004; c.stroke();
    }
    vieleck(c, [[-0.055, -0.535], [0.055, -0.535], [0.05, -0.66], [0.082, -0.775], [0, -0.745], [-0.082, -0.775], [-0.05, -0.66]], mieder);
    linie(c, [[-0.075, -0.775], [0.075, -0.775]], '#f0c6a4', 0.022);
    kopf(c, haar, { frau: true, krone, federn });
    arm(c, 1, arme[1], HAUT);
    c.restore();
}
// Tänzer: wams, hose, umhang, krone; arme = Winkel; sprung hebt ab und öffnet die Beine
export function prinz(c, x, y, h, { wams = '#2f5fa0', hose = '#e9e4da', haar = '#6a4522', arme = [-1.0, -1.0], blick = 1, sprung = 0, knie = false, umhang = null, krone = null, besatz = '#e0b64c' } = {}) {
    c.save(); c.translate(x, y - sprung * h * 0.18); c.scale(blick * h, h);
    c.save(); c.globalAlpha = 0.3; kreis(c, 0, 0.005 + sprung * 0.18, 0.13, '#000', 0.022); c.restore();
    if (umhang) vieleck(c, [[-0.09, -0.78], [0.06, -0.78], [-0.02, -0.14], [-0.27, -0.12]], umhang);
    arm(c, -1, arme[0], wams, 0.048, 0.34);
    const bein = (pkt) => { linie(c, pkt, hose, 0.058); const e = pkt[pkt.length - 1]; linie(c, [[e[0], e[1]], [e[0] + 0.055, e[1] + 0.012]], '#2a1d18', 0.04); };
    if (knie) { bein([[0.02, -0.34], [0.16, -0.3], [0.16, -0.03]]); bein([[-0.02, -0.34], [-0.06, -0.04], [-0.22, -0.03]]); c.translate(0, 0.16); }
    else { bein([[-0.035, -0.5], [-0.05 - sprung * 0.14, -0.27 + sprung * 0.04], [-0.045 - sprung * 0.28, -0.03 - sprung * 0.06]]); bein([[0.035, -0.5], [0.05 + sprung * 0.14, -0.27], [0.045 + sprung * 0.26, -0.03 - sprung * 0.02]]); }
    vieleck(c, [[-0.075, -0.49], [0.075, -0.49], [0.06, -0.62], [0.1, -0.78], [-0.1, -0.78], [-0.06, -0.62]], wams);
    linie(c, [[-0.068, -0.53], [0.068, -0.53]], besatz, 0.022); linie(c, [[0, -0.78], [0, -0.54]], besatz, 0.012);
    kopf(c, haar, { krone });
    arm(c, 1, arme[1], wams, 0.048, 0.34);
    c.restore();
}
// Zauberer mit Eulenumhang; hebt die Arme = der Umhang öffnet sich wie Flügel
export function zauberer(c, x, y, h, { auf = 0.3, blick = 1, t = 0 } = {}) {
    c.save(); c.translate(x, y); c.scale(blick * h, h);
    const w = 0.22 + auf * 0.36 + Math.sin(t * 3) * 0.015 * auf, o = -0.66 - auf * 0.36;
    vieleck(c, [[0, -0.8], [w, o], [w * 0.82, -0.3], [w * 0.62, -0.38], [w * 0.5, -0.1], [w * 0.28, -0.2], [0.12, 0], [-0.12, 0], [-w * 0.28, -0.2], [-w * 0.5, -0.1], [-w * 0.62, -0.38], [-w * 0.82, -0.3], [-w, o]], '#1f1a2b');
    [-1, 1].forEach(s => linie(c, [[s * 0.03, -0.78], [s * w * 0.96, o + 0.02]], '#5b4a86', 0.018));
    vieleck(c, [[-0.09, -0.78], [0.09, -0.78], [0.12, 0], [-0.12, 0]], '#2c2440');
    kreis(c, 0, -0.9, 0.065, '#d9c3b0', 0.078);
    vieleck(c, [[-0.085, -0.93], [-0.11, -1.09], [-0.035, -0.99], [0, -1.02], [0.035, -0.99], [0.11, -1.09], [0.085, -0.93]], '#14101c');
    [-1, 1].forEach(s => { kreis(c, s * 0.027, -0.915, 0.014, '#ffcf3a'); linie(c, [[s * 0.008, -0.94], [s * 0.052, -0.958]], '#14101c', 0.012); });
    vieleck(c, [[-0.038, -0.875], [0.038, -0.875], [0, -0.79]], '#14101c');
    c.restore();
}
// Schwan auf dem Wasser oder im Flug (fluegel −1 … 1)
export function schwan(c, x, y, g, { blick = 1, fluegel = null } = {}) {
    c.save(); c.translate(x, y); c.scale(blick * g, g);
    if (fluegel === null) { kreis(c, 0, 0, 0.5, '#f4f6fa', 0.24); vieleck(c, [[-0.4, -0.05], [-0.68, -0.26], [-0.28, -0.2]], '#f4f6fa'); vieleck(c, [[-0.34, -0.08], [0.2, -0.24], [0.05, 0.04]], '#dde4ee'); }
    else { kreis(c, 0, 0, 0.42, '#f4f6fa', 0.13); [1, 0.72].forEach((k, i) => vieleck(c, [[-0.2, -0.04], [-0.55 * k, -0.62 * fluegel * k - 0.06], [-0.05, -0.34 * fluegel * k - 0.1], [0.18, -0.04]], i ? '#ffffff' : '#d5dde9')); }
    c.strokeStyle = '#f4f6fa'; c.lineWidth = 0.11; c.lineCap = 'round'; c.beginPath(); c.moveTo(0.34, -0.06); c.bezierCurveTo(0.68, -0.2, 0.3, -0.52, 0.58, -0.62); c.stroke();
    kreis(c, 0.6, -0.62, 0.09, '#f4f6fa', 0.075); vieleck(c, [[0.66, -0.66], [0.82, -0.56], [0.65, -0.57]], '#e8892c'); kreis(c, 0.63, -0.635, 0.016, '#1a1a1a');
    c.restore();
}
export function glitzer(c, x, y, r, t, n = 26, saat = 5, farbe = '#fff6c8') {
    const z = zufall(saat);
    for (let i = 0; i < n; i++) { const a = z(0, 7), d = z(0.2, 1) * r, p = (t * z(0.5, 1.3) + z(0, 1)) % 1, g = Math.sin(p * Math.PI) * z(3, 8); const px = x + Math.cos(a) * d, py = y + Math.sin(a) * d * 0.8 - p * 30; linie(c, [[px - g, py], [px + g, py]], farbe, 1.6); linie(c, [[px, py - g], [px, py + g]], farbe, 1.6); }
}
