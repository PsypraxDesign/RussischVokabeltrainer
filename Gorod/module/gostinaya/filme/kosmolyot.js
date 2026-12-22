// «Кора́бль „Восто́к-7“» – Mini-Sci-Fi, 22:00. Stil: sowjetischer Raumfahrt-Retro-Trickfilm: tiefes Petrolblau, Orange, Cyan,
// kräftige Umrisse, leuchtende Armaturen. Figuren: figuren.js (mit Umriss), dazu der Roboter Шарик und das Wesen Зу́ля.
import * as P from './pinsel.js';
import { darsteller, spricht, mundauf, blinzeln } from './figuren.js';

const { B, H, klemm, lerp, weich, misch, dunkler, heller, mitAlpha, verlauf, schein, kreis, linie, vieleck, ebene, rund } = P;
const PI2 = Math.PI * 2, UM = '#0a1530', ORANGE = '#ff8a3d', CYAN = '#38e1ea';
const sid = (s, v) => (s && s.id) || v;
const ziel = (x, y, r, px, py) => [(px - x) / r, (py - y) / r];

// ---------------- Rollen ----------------
const KAPITAEN = { frau: true, kontur: UM, frisur: 'bob', haar: '#241a1c', augen: '#2f6f8a', lippen: '#c23a3a', kleidung: 'raumanzug', farbe: ORANGE, haut: '#f1c7a8', saat: 2.9, wange: 0.4 };
const PAWEL = { kontur: UM, frisur: 'kurz', haar: '#7a4a24', brille: '#1a2a55', augen: '#3a5a2f', kleidung: 'raumanzug', farbe: '#2f6fc0', haut: '#e8b690', saat: 6.1, wange: 0.2 };
const kap = (c, t, s, x, y, r, e) => darsteller(c, t, s, 'Капитан Орлова', KAPITAEN, x, y, r, e);
const pawel = (c, t, s, x, y, r, e) => darsteller(c, t, s, 'Павел', PAWEL, x, y, r, e);

// ---------------- Roboter Шарик ----------------
function roboter(c, t, s, x, y, g) {
    const an = spricht(s, 'Шарик'), auf = mundauf(t, an, 3.3), schweb = Math.sin(t * 2.2) * 4, blinz = blinzeln(t, 1.3);
    c.save(); c.translate(x, y + schweb); c.scale(g, g);
    // Düsenflamme
    for (let i = 0; i < 3; i++) { const l = 22 + Math.sin(t * 18 + i * 2) * 6; c.beginPath(); c.moveTo(-14 + i * 14, 70); c.lineTo(-8 + i * 14, 70 + l); c.lineTo(-2 + i * 14, 70); c.fillStyle = i === 1 ? '#fff2a8' : ORANGE; c.fill(); }
    // Arme
    [-1, 1].forEach((sg) => { const w = Math.sin(t * 3 + sg) * 0.15 + (an ? Math.sin(t * 6) * 0.25 : 0); c.save(); c.translate(sg * 50, 22); c.rotate(sg * (0.7 + w)); linie(c, [[0, 0], [0, 34]], UM, 12); linie(c, [[0, 0], [0, 34]], '#b9c4d6', 7); c.beginPath(); c.arc(0, 40, 9, 0.5, PI2 - 0.5); c.strokeStyle = UM; c.lineWidth = 7; c.stroke(); c.strokeStyle = '#8fa0b8'; c.lineWidth = 3; c.stroke(); c.restore(); });
    // Rumpf
    c.beginPath(); c.ellipse(0, 36, 48, 40, 0, 0, PI2); c.fillStyle = verlauf(c, -48, 0, 48, 76, [[0, '#e3e9f4'], [1, '#8d9db8']]); c.fill(); c.lineWidth = 5; c.strokeStyle = UM; c.stroke();
    c.fillStyle = ORANGE; c.fillRect(-36, 28, 72, 9); c.strokeStyle = UM; c.lineWidth = 3; c.strokeRect(-36, 28, 72, 9);
    kreis(c, 0, 52, 7, '#d33a3a'); c.beginPath(); c.arc(0, 52, 7, 0, PI2); c.stroke();
    // Kopf
    c.beginPath(); c.ellipse(0, -22, 40, 36, 0, 0, PI2); c.fillStyle = verlauf(c, -40, -58, 40, 14, [[0, '#f2f5fb'], [1, '#9aaac4']]); c.fill(); c.lineWidth = 5; c.strokeStyle = UM; c.stroke();
    rund(c, -30, -38, 60, 34, 16, '#0b1a36'); c.beginPath(); c.roundRect(-30, -38, 60, 34, 16); c.strokeStyle = '#3a4c78'; c.lineWidth = 3; c.stroke();
    const ah = blinz > 0.5 ? 2 : 9; [-1, 1].forEach((sg) => { c.beginPath(); c.ellipse(sg * 14, -26, 8, ah, 0, 0, PI2); c.fillStyle = CYAN; c.fill(); schein(c, sg * 14, -26, 20, CYAN, 0.5); });
    for (let i = -3; i <= 3; i++) { const h = 2 + (an ? auf * 7 * (0.4 + 0.6 * Math.abs(Math.sin(t * 9 + i))) : 0); c.fillStyle = CYAN; c.fillRect(i * 6 - 2, -13 - h / 2, 4, h); }
    linie(c, [[0, -57], [3, -78]], UM, 5); kreis(c, 3, -82, 7, Math.sin(t * 6) > 0 ? '#ff4d4d' : '#7a1f1f'); schein(c, 3, -82, 22, '#ff4d4d', Math.sin(t * 6) > 0 ? 0.6 : 0.1);
    c.restore();
}

// ---------------- Wesen Зу́ля ----------------
function wesen(c, t, s, x, y, g, o = {}) {
    const an = spricht(s, 'Зуля'), auf = mundauf(t, an, 5.1), wip = Math.sin(t * 3.1), blinz = blinzeln(t, 2.7), blau = '#4fb7d8', hell = '#a4ebf2', dkl = '#2a7fa6';
    c.save(); c.translate(x, y + Math.abs(wip) * -3 * g); c.scale(g * (1 - 0.02 * wip), g * (1 + 0.03 * wip));
    // Antennen
    [-1, 1].forEach((sg) => { const sw = Math.sin(t * 2.4 + sg) * 8; linie(c, [[sg * 18, -140], [sg * 34 + sw, -176], [sg * 40 + sw * 1.4, -200]], UM, 9); linie(c, [[sg * 18, -140], [sg * 34 + sw, -176], [sg * 40 + sw * 1.4, -200]], dkl, 4); kreis(c, sg * 40 + sw * 1.4, -206, 11, '#ffe27a'); c.beginPath(); c.arc(sg * 40 + sw * 1.4, -206, 11, 0, PI2); c.lineWidth = 3; c.strokeStyle = UM; c.stroke(); schein(c, sg * 40 + sw * 1.4, -206, 36, '#ffe27a', 0.6); });
    // Körper (birnenförmig)
    c.beginPath(); c.moveTo(0, -150); c.bezierCurveTo(70, -150, 74, -40, 96, 24); c.bezierCurveTo(100, 54, 50, 66, 0, 66); c.bezierCurveTo(-50, 66, -100, 54, -96, 24); c.bezierCurveTo(-74, -40, -70, -150, 0, -150); c.closePath();
    c.fillStyle = verlauf(c, -80, -150, 80, 60, [[0, hell], [0.5, blau], [1, dkl]]); c.fill(); c.lineWidth = 6; c.strokeStyle = UM; c.lineJoin = 'round'; c.stroke();
    // Bauch + Punkte
    c.beginPath(); c.ellipse(0, 20, 52, 38, 0, 0, PI2); c.fillStyle = 'rgba(200,250,255,.35)'; c.fill(); for (let i = 0; i < 6; i++) kreis(c, -50 + i * 20, -64 + (i % 2) * 14, 5, 'rgba(255,255,255,.3)');
    // Arme mit drei Fingern
    [-1, 1].forEach((sg) => { const w = o.winken && sg === 1 ? Math.sin(t * 7) * 0.4 - 0.9 : Math.sin(t * 2 + sg) * 0.08 + 0.3; c.save(); c.translate(sg * 84, -10); c.rotate(sg * w); linie(c, [[0, 0], [sg * 12, 46]], UM, 20); linie(c, [[0, 0], [sg * 12, 46]], blau, 14); [-1, 0, 1].forEach((f) => linie(c, [[sg * 12, 46], [sg * 12 + f * 9, 66]], UM, 8)); [-1, 0, 1].forEach((f) => linie(c, [[sg * 12, 46], [sg * 12 + f * 9, 66]], hell, 4)); c.restore(); });
    // Gesicht: große Augen
    [-1, 1].forEach((sg) => {
        const ex = sg * 28, ey = -92; kreis(c, ex, ey, 25, '#fffbe8', 28); c.beginPath(); c.ellipse(ex, ey, 25, 28, 0, 0, PI2); c.lineWidth = 4; c.strokeStyle = UM; c.stroke();
        const px = ex + (o.blick || 0.3) * 8 * -sg * 0 + (o.blick === undefined ? 4 : o.blick * 8), py = ey + 3; kreis(c, px, py, 14, '#7a3fa0'); kreis(c, px, py, 8, '#10091e'); kreis(c, px - 4, py - 5, 4, '#fff'); kreis(c, px + 4, py + 4, 2, '#fff');
        if (blinz > 0.4) { c.fillStyle = blau; c.fillRect(ex - 28, ey - 31, 56, 31 + blinz * 24); c.strokeStyle = UM; c.lineWidth = 4; c.beginPath(); c.moveTo(ex - 25, ey + blinz * 22); c.quadraticCurveTo(ex, ey + blinz * 22 + 6, ex + 25, ey + blinz * 22); c.stroke(); }
    });
    kreis(c, -52, -60, 11, 'rgba(255,120,150,.45)', 8); kreis(c, 52, -60, 11, 'rgba(255,120,150,.45)', 8);
    // Mund
    const lach = o.froh ? 1 : 0.5, a = Math.max(auf * 22, o.froh ? 8 : 0);
    c.beginPath(); c.moveTo(-22, -50); c.quadraticCurveTo(0, -50 + 12 * lach + a * 1.2, 22, -50); if (a > 3) c.quadraticCurveTo(0, -50 + 4 + a * 0.1, -22, -50); c.closePath();
    c.fillStyle = a > 3 ? '#4a1030' : UM; c.fill(); c.lineWidth = 4; c.strokeStyle = UM; c.stroke();
    if (a > 8) { c.save(); c.clip(); c.fillStyle = '#ff7a9a'; c.beginPath(); c.ellipse(0, -50 + a * 0.9, 10, 6, 0, 0, PI2); c.fill(); c.restore(); }
    c.restore();
}

// ---------------- Raumschiff von außen ----------------
function schiffAussen(c, x, y, g, t, { flamme = 1, rot = 0, beine = 0 } = {}) {
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(g, g);
    if (flamme > 0) { const l = 70 + Math.sin(t * 20) * 14; schein(c, 0, 90 + l * 0.4, 160, '#ffb050', 0.5 * flamme);
        [['#ff6a2a', 1], ['#ffb347', 0.7], ['#fff2a8', 0.4]].forEach(([f, k]) => { c.beginPath(); c.moveTo(-26 * k, 70); c.quadraticCurveTo(-8 * k, 70 + l * k * 0.7, 0, 70 + l * k * flamme); c.quadraticCurveTo(8 * k, 70 + l * k * 0.7, 26 * k, 70); c.closePath(); c.fillStyle = f; c.fill(); }); }
    if (beine) [-1, 1].forEach((sg) => { linie(c, [[sg * 36, 40], [sg * 78, 96]], UM, 11); linie(c, [[sg * 36, 40], [sg * 78, 96]], '#9aa6bc', 6); linie(c, [[sg * 66, 96], [sg * 92, 96]], UM, 9); });
    // Flossen
    [-1, 1].forEach((sg) => { vieleck(c, [[sg * 34, 6], [sg * 82, 78], [sg * 34, 62]], '#d65a2e', UM, 5); });
    // Rumpf (Kapsel-Rakete)
    c.beginPath(); c.moveTo(0, -122); c.bezierCurveTo(56, -86, 52, 6, 42, 72); c.lineTo(-42, 72); c.bezierCurveTo(-52, 6, -56, -86, 0, -122); c.closePath();
    c.fillStyle = verlauf(c, -50, 0, 50, 0, [[0, '#f4f7fc'], [0.55, '#c3cddf'], [1, '#6f80a0']]); c.fill(); c.lineWidth = 6; c.strokeStyle = UM; c.stroke();
    c.fillStyle = '#d65a2e'; c.beginPath(); c.moveTo(0, -122); c.bezierCurveTo(30, -104, 40, -86, 42, -70); c.lineTo(-42, -70); c.bezierCurveTo(-40, -86, -30, -104, 0, -122); c.fill(); c.stroke();
    c.fillStyle = '#d65a2e'; c.fillRect(-42, 44, 84, 18); c.strokeRect(-42, 44, 84, 18);
    kreis(c, 0, -28, 22, '#10264e'); c.beginPath(); c.arc(0, -28, 22, 0, PI2); c.lineWidth = 5; c.strokeStyle = '#9aa6bc'; c.stroke(); c.strokeStyle = UM; c.lineWidth = 2; c.stroke();
    kreis(c, -6, -34, 8, 'rgba(160,230,255,.6)'); kreis(c, 0, 14, 5, CYAN); kreis(c, 0, 28, 5, ORANGE);
    c.restore();
}
function sternenLauf(c, t, tempo = 30, dicht = 90, saat = 5, schief = 0) {
    const z = P.zufall(saat);
    for (let i = 0; i < dicht; i++) { const x = z(0, B), y = z(0, H), sp = z(0.2, 1), gr = z(0.6, 2.2); const xx = ((x - t * tempo * sp) % (B + 20) + B + 20) % (B + 20) - 10;
        c.fillStyle = `rgba(255,255,255,${0.35 + sp * 0.6})`; c.fillRect(xx, y + (schief ? xx * schief : 0), gr * (1 + sp), gr); }
}
function mond(c, x, y, r, f = '#e8d4b0', t = 0) {
    kreis(c, x, y, r, f); c.save(); c.beginPath(); c.arc(x, y, r, 0, PI2); c.clip(); const g = c.createRadialGradient(x - r * 0.4, y - r * 0.4, r * 0.1, x, y, r * 1.1); g.addColorStop(0, 'rgba(255,255,255,.25)'); g.addColorStop(1, 'rgba(10,20,50,.6)'); c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2);
    [[-0.3, -0.2, 0.22], [0.25, 0.3, 0.16], [0.3, -0.4, 0.12]].forEach(([a, b, q]) => kreis(c, x + a * r, y + b * r, q * r, 'rgba(60,40,30,.3)')); c.restore(); c.beginPath(); c.arc(x, y, r, 0, PI2); c.lineWidth = 3; c.strokeStyle = UM; c.stroke(); void t;
}

// ---------------- Titel / Schluss ----------------
function titel(c, t) {
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#02071a'], [1, '#143a6a']]); c.fillRect(0, 0, B, H);
    sternenLauf(c, t, 60, 120, 2);
    // Planet
    kreis(c, 820, 470, 220, '#c4502e'); c.save(); c.beginPath(); c.arc(820, 470, 220, 0, PI2); c.clip(); const g = c.createRadialGradient(740, 380, 20, 820, 470, 260); g.addColorStop(0, 'rgba(255,200,140,.5)'); g.addColorStop(1, 'rgba(30,5,20,.75)'); c.fillStyle = g; c.fillRect(580, 230, 480, 480);
    for (let i = 0; i < 5; i++) { c.fillStyle = 'rgba(120,30,20,.35)'; c.beginPath(); c.ellipse(740 + i * 34, 330 + i * 26, 70, 9, -0.3, 0, PI2); c.fill(); } c.restore();
    const fl = weich(0, 3.2, t); schiffAussen(c, lerp(-100, 190, fl), lerp(680, 470, fl), 0.9, t, { rot: 1.05 });
    c.save(); c.globalAlpha = weich(0.4, 1.2, t);
    P.schrift(c, 'КОРАБЛЬ', 512, 168, 50, CYAN, { font: 'Manrope', dick: 800, sperr: 14 });
    c.font = '800 96px "Playfair Display"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.lineWidth = 12; c.strokeStyle = UM; c.strokeText('«ВОСТОК-7»', 512, 262); c.fillStyle = ORANGE; c.fillText('«ВОСТОК-7»', 512, 262);
    P.schrift(c, 'Фантастика · 22:00', 512, 345, 28, '#cfe6ff', { font: 'Manrope', dick: 600, sperr: 4 }); c.restore();
}
function schluss(c, t) {
    c.fillStyle = '#02071a'; c.fillRect(0, 0, B, H); sternenLauf(c, t, 40, 90, 8);
    const a = Math.min(1, t / 0.7); c.save(); c.globalAlpha = a; schiffAussen(c, 512 + t * 60, 250 - t * 20, 0.6, t, { rot: 1.1 }); P.schrift(c, 'КОНЕЦ', 512, 410, 58, ORANGE, { font: '"Playfair Display"', dick: 800, sperr: 10 }); c.restore();
}

// ---------------- Brücke ----------------
function bruckeBg(c) {
    c.fillStyle = '#0d1d3c'; c.fillRect(0, 0, B, H);
    // Wandplatten
    c.fillStyle = '#16305c'; for (let i = 0; i < 8; i++) { c.fillRect(i * 132 + 6, 0, 120, 330); c.fillStyle = i % 2 ? '#16305c' : '#1a3868'; }
    c.fillStyle = '#0a1530'; for (let i = 0; i < 9; i++) c.fillRect(i * 132 - 4, 0, 8, 330);
    // Konsole
    c.fillStyle = verlauf(c, 0, 330, 0, H, [[0, '#2a4a80'], [1, '#0f2147']]); c.beginPath(); c.moveTo(0, 360); c.lineTo(B, 360); c.lineTo(B, H); c.lineTo(0, H); c.closePath(); c.fill();
    c.fillStyle = '#0a1530'; c.fillRect(0, 356, B, 8);
    for (let i = 0; i < 36; i++) { const x = 20 + i * 28, y = 384 + (i * 17) % 40; kreis(c, x, y, 7, i % 3 === 0 ? '#2a3550' : '#1d2a4a'); }
    for (let i = 0; i < 6; i++) { rund(c, 40 + i * 164, 436, 130, 12, 5, '#0a1530'); }
}
function bruecke(c, t, s) {
    const id = sid(s, 'signal');
    P.kamera(c, { x: 512, y: 288, zoom: 1 + 0.012 * Math.min(t, 24) }, (c) => {
        c.drawImage(ebene('kosmo-bruecke', bruckeBg), 0, 0);
        // großes Fenster
        c.save(); c.beginPath(); c.roundRect(150, 24, 724, 320, [160, 160, 8, 8]); c.clip();
        c.fillStyle = verlauf(c, 0, 24, 0, 344, [[0, '#010514'], [1, '#12306a']]); c.fillRect(150, 24, 724, 320);
        sternenLauf(c, t, 14, 130, 3);
        const pr = 56 + t * 3.2; kreis(c, 690, 250, pr, '#c4502e'); c.save(); c.beginPath(); c.arc(690, 250, pr, 0, PI2); c.clip(); const g = c.createRadialGradient(690 - pr * 0.4, 250 - pr * 0.4, pr * 0.1, 690, 250, pr * 1.1); g.addColorStop(0, 'rgba(255,205,150,.5)'); g.addColorStop(1, 'rgba(25,5,25,.8)'); c.fillStyle = g; c.fillRect(690 - pr, 250 - pr, pr * 2, pr * 2);
        for (let i = 0; i < 4; i++) { c.fillStyle = 'rgba(120,30,20,.3)'; c.beginPath(); c.ellipse(690, 220 + i * pr * 0.25, pr * 0.9, pr * 0.05, -0.2, 0, PI2); c.fill(); } c.restore();
        mond(c, 380, 120, 20, '#d9c7a4');
        // Signal: Funkwellen aus Richtung Planet
        for (let i = 0; i < 3; i++) { const a = (t * 0.5 + i / 3) % 1; c.beginPath(); c.arc(690, 250, pr + a * 120, 0, PI2); c.strokeStyle = `rgba(56,225,234,${0.5 * (1 - a)})`; c.lineWidth = 3; c.stroke(); }
        c.restore();
        c.beginPath(); c.roundRect(150, 24, 724, 320, [160, 160, 8, 8]); c.lineWidth = 14; c.strokeStyle = UM; c.stroke(); c.lineWidth = 3; c.strokeStyle = '#3a5a98'; c.stroke();
        // Holo-Schirm mit Signalkurve
        const bx = 512, by = 170; c.save(); c.globalAlpha = 0.9; rund(c, bx - 120, by - 60, 240, 120, 10, 'rgba(6,30,50,.82)'); c.beginPath(); c.roundRect(bx - 120, by - 60, 240, 120, 10); c.lineWidth = 3; c.strokeStyle = CYAN; c.stroke(); c.restore();
        c.beginPath(); for (let i = 0; i <= 80; i++) { const x = bx - 108 + i * 2.7, amp = (30 + 10 * Math.sin(t * 2)) * Math.sin(i * 0.5 - t * 8) * Math.sin(i * 0.11 + t) * (Math.sin(i * 0.9) > 0.6 ? 1.6 : 0.7); i ? c.lineTo(x, by + amp) : c.moveTo(x, by + amp); } c.strokeStyle = '#7dff9a'; c.lineWidth = 3; c.stroke();
        P.schrift(c, 'СИГНАЛ', bx, by - 48, 15, CYAN, { font: 'Manrope', dick: 800, sperr: 3 });
        schein(c, bx, by, 210, CYAN, 0.15);
        // Figuren
        kap(c, t, s, 215, 252, 74, { mimik: id === 'zvuk' ? 'ernst' : id === 'kurs' ? 'froh' : 'erstaunt', dreh: 0.3, blick: [0.8, -0.3], arme: id === 'kurs' ? { l: [-2.0, 0.5, 'zeigt', -0.1], r: [1.7, 7, 'offen', 0] } : { l: [-1.7, 7, 'offen', 0], r: [1.7, 7, 'offen', 0] } });
        pawel(c, t, s, 805, 256, 74, { mimik: id === 'quelle' ? 'ernst' : 'erstaunt', dreh: -0.3, blick: [-0.8, -0.3], arme: id === 'quelle' ? { r: [2.0, 0.5, 'zeigt', 0.1], l: [-1.7, 7, 'offen', 0] } : { l: [-1.7, 7, 'offen', 0], r: [1.7, 7, 'offen', 0] } });
        roboter(c, t, s, 512, 326, 0.85);
        c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(0, 356, B, 4);
        // blinkende Armaturen
        for (let i = 0; i < 12; i++) { const on = Math.sin(t * (2 + i * 0.37) + i) > 0; kreis(c, 70 + i * 80, 408, 6, on ? ['#ff5a4d', '#5dff8a', '#ffd24d'][i % 3] : '#26324f'); }
        P.vignette(c, 0.45, '#000820');
    });
}

// ---------------- Landung ----------------
function himmelRot(c) {
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#2a1250'], [0.45, '#b4426a'], [0.7, '#ff9a5a'], [1, '#ffd08a']]); c.fillRect(0, 0, B, H);
}
function felsen(c, y, h, farbe, saat, versatz = 0) {
    const z = P.zufall(saat); c.beginPath(); c.moveTo(-10, H);
    for (let x = -10; x <= B + 40; x += 38) c.lineTo(x, y - h * (0.35 + 0.65 * z()) * (0.5 + 0.5 * Math.sin((x + versatz) * 0.012 + saat)));
    c.lineTo(B + 10, H); c.closePath(); c.fillStyle = farbe; c.fill();
}
function planetenBg(c) {
    himmelRot(c); const z = P.zufall(4); for (let i = 0; i < 40; i++) kreis(c, z(0, B), z(0, 200), z(0.6, 1.6), 'rgba(255,255,255,.7)');
    mond(c, 200, 120, 46, '#f1d8b0'); mond(c, 820, 80, 24, '#c9b8e8');
    schein(c, 500, 330, 360, '#ffdca0', 0.45);
    felsen(c, 380, 110, '#8a3a4c', 3); felsen(c, 420, 70, '#6a2a48', 7, 200);
    // Pflanzen (Hintergrund)
    [[90, 380, 60], [330, 392, 40], [620, 388, 52], [960, 384, 70]].forEach(([x, y, h]) => pflanze(c, x, y, h, 0));
    c.fillStyle = '#7a2d3f'; c.fillRect(0, 440, B, H - 440);
    c.fillStyle = verlauf(c, 0, 430, 0, H, [[0, '#b0485a'], [1, '#5a1f38']]); c.fillRect(0, 430, B, H - 430);
    for (let i = 0; i < 24; i++) { c.fillStyle = 'rgba(40,10,30,.25)'; c.beginPath(); c.ellipse(20 + i * 44, 450 + (i * 37) % 120, 22, 5, 0, 0, PI2); c.fill(); }
}
function pflanze(c, x, y, h, t) {
    linie(c, [[x, y], [x + 6, y - h * 0.5], [x - 4, y - h]], UM, 11); linie(c, [[x, y], [x + 6, y - h * 0.5], [x - 4, y - h]], '#c25a8a', 6);
    kreis(c, x - 4, y - h - 8, 12, '#ffe27a'); c.beginPath(); c.arc(x - 4, y - h - 8, 12, 0, PI2); c.lineWidth = 3; c.strokeStyle = UM; c.stroke(); schein(c, x - 4, y - h - 8, 44 + Math.sin(t * 3 + x) * 4, '#ffe27a', 0.55);
    [-1, 1].forEach((sg) => { c.beginPath(); c.ellipse(x + sg * 16, y - h * 0.4, 14, 7, sg * 0.7, 0, PI2); c.fillStyle = '#e07aa8'; c.fill(); c.lineWidth = 3; c.strokeStyle = UM; c.stroke(); });
}
function landung(c, t) {
    c.drawImage(ebene('kosmo-landung', (e) => { himmelRot(e); const z = P.zufall(9); for (let i = 0; i < 70; i++) kreis(e, z(0, B), z(0, 320), z(0.6, 1.8), 'rgba(255,255,255,.75)'); mond(e, 190, 110, 50, '#f1d8b0'); mond(e, 800, 70, 24, '#c9b8e8'); felsen(e, 400, 120, '#8a3a4c', 3); felsen(e, 440, 60, '#6a2a48', 7, 200); e.fillStyle = verlauf(e, 0, 440, 0, H, [[0, '#b0485a'], [1, '#5a1f38']]); e.fillRect(0, 440, B, H - 440); }), 0, 0);
    const f = weich(0, 4.2, t), y = lerp(-170, 330, f), ruhe = f > 0.995 ? 0 : 1 - weich(3.4, 4.2, t) * 0.0;
    const flamme = klemm(1 - weich(3.6, 4.4, t));
    c.save(); c.globalAlpha = weich(3.0, 6, t) * 0.8; for (let i = 0; i < 12; i++) { const a = (t - 3.6 + i * 0.05) * 1.4, dx = Math.cos(i * 0.9) * (60 + a * 170), r = 26 + a * 50; if (a > 0) { c.globalAlpha = 0.45 * Math.max(0, 1 - a * 0.7); kreis(c, 512 + dx, 462 - a * 12, r, '#d58a6a', r * 0.4); } } c.restore();
    schiffAussen(c, 512, y, 1.5, t, { flamme, beine: 1 }); void ruhe;
    c.save(); c.globalAlpha = weich(3.2, 4.4, t); P.schrift(c, 'ВОСТОК-7', 512, y + 40, 15, '#10264e', { font: 'Manrope', dick: 800 }); c.restore();
    sternenLauf(c, 0, 0, 0, 1); P.vignette(c, 0.45, '#10051f');
}

// ---------------- Planet: Begegnung ----------------
function planet(c, t, s) {
    const id = sid(s, 'kto'), z = 1 + 0.012 * Math.min(t, 24);
    P.kamera(c, { x: 512, y: 288, zoom: z }, (c) => {
        c.drawImage(ebene('kosmo-planet', planetenBg), 0, 0);
        [[90, 380, 60], [330, 392, 40], [620, 388, 52], [960, 384, 70]].forEach(([x, y, h]) => schein(c, x - 4, y - h - 8, 50 + Math.sin(t * 3 + x) * 5, '#ffe27a', 0.3));
        schiffAussen(c, 870, 360, 0.6, t, { flamme: 0, beine: 1 });
        // Wesen: kommt näher, je nach Szene
        const nah = id !== 'kto';
        if (!nah) wesen(c, t, s, 640 + Math.sin(t * 0.4) * 10, 392, 0.36); else wesen(c, t, s, id === 'borshch' ? 690 : 700, 420, 0.76, { froh: id === 'borshch' || id === 'privet', winken: id === 'privet', blick: -0.7 });
        kap(c, t, s, 150, 258, 64, { mimik: id === 'chto' ? 'ernst' : 'erstaunt', dreh: 0.35, blick: [0.9, 0.1], arme: id === 'chto' ? { r: [1.0, 2.6, 'offen', -0.4], l: [-1.7, 7, 'offen', 0] } : { l: [-1.7, 7, 'offen', 0], r: [1.7, 7, 'offen', 0] } });
        pawel(c, t, s, 330, 262, 62, { mimik: id === 'kto' ? 'angst' : 'erstaunt', dreh: 0.3, blick: [0.9, 0.2], arme: id === 'kto' ? { r: [2.0, 0.5, 'zeigt', 0.1], l: [-1.7, 7, 'offen', 0] } : { l: [-1.7, 7, 'offen', 0], r: [1.7, 7, 'offen', 0] } });
        roboter(c, t, s, 450, 400, 0.5);
        if (id === 'borshch') for (let i = 0; i < 6; i++) { const a = (t * 0.5 + i / 6) % 1; c.globalAlpha = 1 - a; P.schrift(c, '♥', 700 + Math.sin(i * 2 + t) * 60, 220 - a * 90, 26, '#ff7a9a', { font: 'Manrope', dick: 800 }); c.globalAlpha = 1; }
        P.vignette(c, 0.4, '#10051f');
    });
}

// ---------------- Finale: Borschtsch am Feuer ----------------
function festmahl(c, t, s) {
    P.kamera(c, { x: 512, y: 288, zoom: 1 + 0.012 * Math.min(t, 18) }, (c) => {
        c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#0b0a30'], [0.55, '#3a1a5a'], [1, '#7a2a4a']]); c.fillRect(0, 0, B, H);
        const z = P.zufall(12); for (let i = 0; i < 90; i++) kreis(c, z(0, B), z(0, 300), z(0.6, 1.9), `rgba(255,255,255,${0.4 + 0.5 * Math.abs(Math.sin(t * 2 + i))})`);
        mond(c, 200, 110, 42, '#f1d8b0'); mond(c, 830, 90, 26, '#c9b8e8');
        felsen(c, 400, 90, '#4a1f45', 3); c.fillStyle = verlauf(c, 0, 400, 0, H, [[0, '#7a2d4a'], [1, '#3a1233']]); c.fillRect(0, 400, B, H - 400);
        [[110, 392, 70], [930, 392, 80]].forEach(([x, y, h]) => { pflanze(c, x, y, h, t); });
        schiffAussen(c, 900, 396, 0.5, t, { flamme: 0, beine: 1 });
        // Lagerfeuer + Topf
        schein(c, 512, 380, 340, '#ffa040', 0.5);
        c.fillStyle = '#2a2230'; c.beginPath(); c.ellipse(512, 392, 72, 24, 0, 0, PI2); c.fill(); rund(c, 442, 392, 140, 50, 18, '#4a4658'); c.beginPath(); c.roundRect(442, 392, 140, 50, 18); c.lineWidth = 5; c.strokeStyle = UM; c.stroke();
        c.beginPath(); c.ellipse(512, 392, 70, 20, 0, 0, PI2); c.fillStyle = '#c0261f'; c.fill(); c.lineWidth = 5; c.stroke();
        for (let i = 0; i < 5; i++) { const a = (t * 0.7 + i / 5) % 1; c.globalAlpha = 0.5 * (1 - a); kreis(c, 480 + i * 16 + Math.sin(a * 6 + i) * 8, 380 - a * 110, 12 + a * 20, '#fff', 8); } c.globalAlpha = 1;
        kreis(c, 530, 388, 8, '#fff6e6', 5);
        P.feuer(c, 482, 452, 54, t, 3); P.feuer(c, 542, 452, 48, t + 1, 5);
        // Figuren am Feuer
        kap(c, t, s, 170, 262, 66, { mimik: 'lachen', dreh: 0.35, blick: [0.9, 0.5], arme: { l: [-1.7, 7, 'offen', 0], r: [1.7, 7, 'offen', 0] } });
        pawel(c, t, s, 330, 266, 64, { mimik: 'froh', dreh: 0.3, blick: [0.9, 0.5], arme: { l: [-1.7, 7, 'offen', 0], r: [1.7, 7, 'offen', 0] } });
        wesen(c, t, s, 740, 430, 0.74, { froh: true, winken: true, blick: -0.7 });
        roboter(c, t, s, 512, 250, 0.7);
        // Kelle in Scharik's Hand
        linie(c, [[556, 266], [556, 330], [531, 372]], UM, 9); linie(c, [[556, 266], [556, 330], [531, 372]], '#cfd6e2', 4);
        P.vignette(c, 0.45, '#10051f');
    });
}

export default {
    id: 'kosmolyot',
    plakat: { szene: 'planeta', t: 5 },
    titel,
    schluss,
    szenen: { bruecke, landung, planeta: planet, festmahl },
};
