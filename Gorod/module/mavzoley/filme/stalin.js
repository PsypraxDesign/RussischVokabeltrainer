// Film „Stalin und der Terror“ (1937) – kontrastreiches Grau mit einem einzigen Rot; nüchtern, würdevoll.
// Gewalt wird nur angedeutet. Gleiche Zeit → gleiches Bild.
import { B, H, kreis, linie, vieleck, rund, figur, pferd, weich, rampe, lerp, klemm, zufall, misch, dunkler, heller, mitAlpha, verlauf, schein, ebene, kamera,
    vignette, korn, schrift, rauch, schnee, himmel } from './pinsel.js';

const E = (n) => 'sta-' + n;
const PI2 = Math.PI * 2;
const ROT = '#c4161c';
const g = (v) => { const h = Math.round(klemm(v) * 255).toString(16).padStart(2, '0'); return '#' + h + h + h; };
const ga = (v, a) => `rgba(${Math.round(v * 255)},${Math.round(v * 255)},${Math.round(v * 255)},${a})`;
const wahl = (z, l) => l[Math.floor(z(0, l.length)) % l.length];

function ende(c, t, vig = 0.55, k = 0.1) {      // Korn, feine Kratzer, dunkle Ränder
    c.drawImage(ebene(E('rand'), (e) => { vignette(e, vig, '#000000'); }), 0, 0);
    korn(c, t, k);
}
function striche(c, x, y, w, h, farben, n, saat, len = 14, schief = 0.15, breite = 1.2, alpha = 0.5) {
    const z = zufall(saat); c.save(); c.lineCap = 'round'; c.lineWidth = breite; c.globalAlpha = alpha;
    for (let i = 0; i < n; i++) { const px = x + z(0, w), py = y + z(0, h), l = len * z(0.6, 1.3), a = schief + z(-0.2, 0.2); c.strokeStyle = wahl(z, farben); c.beginPath(); c.moveTo(px, py); c.lineTo(px + Math.sin(a) * l, py - Math.cos(a) * l); c.stroke(); }
    c.restore();
}
function tupfen(c, x, y, w, h, farben, n, saat, gr = 6, alpha = 0.4) {
    const z = zufall(saat); c.save(); c.globalAlpha = alpha;
    for (let i = 0; i < n; i++) kreis(c, x + z(0, w), y + z(0, h), z(0.4, 1) * gr, wahl(z, farben), z(0.3, 0.7) * gr);
    c.restore();
}
function qualm(c, x, y, t, { farbe = g(0.45), n = 10, hoehe = 220, r0 = 16, r1 = 70, wind = 40, alpha = 0.4, tempo = 0.07, saat = 1 } = {}) {
    const z = zufall(saat); c.save();
    for (let i = 0; i < n; i++) {
        const f = (i / n + t * tempo) % 1, w = z(-1, 1), r = lerp(r0, r1, f), px = x + w * r0 * 0.6 + f * wind + Math.sin(f * 5 + i) * 8, py = y - f * hoehe, a = alpha * Math.sin(Math.PI * f);
        const gr = c.createRadialGradient(px, py, 0, px, py, r); gr.addColorStop(0, mitAlpha(farbe, a)); gr.addColorStop(0.55, mitAlpha(farbe, a * 0.55)); gr.addColorStop(1, mitAlpha(farbe, 0));
        c.fillStyle = gr; c.fillRect(px - r, py - r, r * 2, r * 2);
    }
    c.restore();
}

// ---------- 1929: Fünfjahrplan ----------
function hochofen(e, x, y, w, h) {
    e.fillStyle = verlauf(e, x - w / 2, 0, x + w / 2, 0, [[0, g(0.42)], [0.5, g(0.26)], [1, g(0.1)]]); e.fillRect(x - w / 2, y - h, w, h);
    vieleck(e, [[x - w / 2, y - h], [x - w * 0.22, y - h * 1.12], [x + w * 0.22, y - h * 1.12], [x + w / 2, y - h]], g(0.2));
    e.fillStyle = g(0.14); e.fillRect(x - w * 0.12, y - h * 1.25, w * 0.24, h * 0.14);
    for (let i = 1; i < 6; i++) linie(e, [[x - w / 2, y - h * i / 6], [x + w / 2, y - h * i / 6]], g(0.08), 2);
    linie(e, [[x + w / 2, y - h * 0.9], [x + w * 1.6, y - h * 0.4], [x + w * 1.6, y]], g(0.12), w * 0.1);
    // Gerüst aus Fachwerk
    const gx = x - w * 0.9; for (let i = 0; i < 8; i++) { const yy = y - h * 1.0 + i * h / 8; linie(e, [[gx, yy], [gx + w * 0.4, yy + h / 8]], g(0.06), 2); linie(e, [[gx + w * 0.4, yy], [gx, yy + h / 8]], g(0.06), 2); }
    linie(e, [[gx, y], [gx, y - h]], g(0.06), 4); linie(e, [[gx + w * 0.4, y], [gx + w * 0.4, y - h]], g(0.06), 4);
}
function plan(c, t) {
    const f = Math.min(1, t / 16);
    kamera(c, { x: 512, y: lerp(288, 280, f), zoom: lerp(1, 1.08, f) }, (c) => {
        c.drawImage(ebene(E('plan-bg'), (e) => {
            himmel(e, g(0.5), g(0.86), 380); e.fillStyle = g(0.6); e.fillRect(0, 370, B, 40); schein(e, 760, 330, 330, g(1), 0.45);
            tupfen(e, 0, 40, B, 280, [g(0.9), g(0.6), g(0.7)], 120, 2, 50, 0.1);
            for (let i = 0; i < 14; i++) { e.fillStyle = g(0.66); e.fillRect(20 + i * 74, 340 - (i * 37) % 30, 46, 40); }
            [[210, 400, 120, 170], [470, 400, 100, 210], [720, 400, 130, 150]].forEach(([x, y, w, h]) => hochofen(e, x, y, w, h));
            [[90, 120], [350, 70], [600, 150], [900, 90]].forEach(([x, h]) => { e.fillStyle = verlauf(e, x - 14, 0, x + 14, 0, [[0, g(0.36)], [1, g(0.12)]]); e.fillRect(x - 14, 400 - 250 - h, 28, 250 + h); e.fillStyle = g(0.08); e.fillRect(x - 14, 400 - 90 - h, 28, 14); });
            e.fillStyle = verlauf(e, 0, 395, 0, H, [[0, g(0.28)], [1, g(0.08)]]); e.fillRect(0, 395, B, H - 395);
            linie(e, [[0, 450], [B, 450]], g(0.5), 3); linie(e, [[0, 462], [B, 462]], g(0.5), 3); for (let x = 0; x < B; x += 26) e.fillRect(x, 448, 14, 16);
            tupfen(e, 0, 400, B, 180, [g(0.4), g(0.05), g(0.2)], 300, 5, 12, 0.3);
        }), 0, 0);
        [[90, 120], [350, 70], [600, 150], [900, 90]].forEach(([x, h], i) => qualm(c, x, 400 - 250 - h, t, { farbe: i % 2 ? g(0.2) : g(0.55), n: 7, hoehe: 240, r0: 18, r1: 80, wind: 90, alpha: 0.5, tempo: 0.06, saat: i + 3 }));
        // Baukran mit der roten Fahne – das einzige Rot
        const kx = 910, ky = 400, kh = 292; linie(c, [[kx, ky], [kx, ky - kh]], g(0.06), 10);
        for (let i = 0; i < 8; i++) { linie(c, [[kx - 14, ky - i * 36], [kx + 14, ky - i * 36 - 36]], g(0.06), 2.4); linie(c, [[kx + 14, ky - i * 36], [kx - 14, ky - i * 36 - 36]], g(0.06), 2.4); }
        const ar = Math.sin(t * 0.35) * 0.09, jx = kx - Math.cos(ar) * 330, jy = ky - kh - Math.sin(ar) * 330;
        linie(c, [[kx + Math.cos(ar) * 60, ky - kh + Math.sin(ar) * 60], [jx, jy]], g(0.06), 8);
        linie(c, [[kx, ky - kh - 40], [jx, jy]], g(0.1), 2);
        const hy = jy + 120 + Math.sin(t * 1.1) * 8; linie(c, [[jx + 20, jy], [jx + 20, hy]], g(0.06), 2); c.fillStyle = g(0.14); c.fillRect(jx - 10, hy, 60, 22);
        linie(c, [[kx, ky - kh - 40], [kx, ky - kh - 60]], g(0.06), 3);
        const w = (i) => Math.sin(i * 0.6 - t * 5) * 4 * (i / 8);
        c.beginPath(); for (let i = 0; i <= 8; i++) c.lineTo(kx + i * 9, ky - kh - 60 + w(i)); for (let i = 8; i >= 0; i--) c.lineTo(kx + i * 9, ky - kh - 38 + w(i)); c.closePath(); c.fillStyle = ROT; c.fill();
        // Arbeiter tragen einen Balken über das Gleis
        const bx = 880 - (t * 24) % 1200, ys = 492;
        for (let i = 0; i < 5; i++) figur(c, bx + i * 54 + Math.sin(t * 1.2 + i) * 1, ys + (i % 2) * 4, 124, { silhouette: g(0.04), gang: t * 3.2 + i * 0.6, gewand: 'hemd', kopf: i % 2 ? 'schiebermuetze' : 'tuch', arme: 'unten', armV: [0.04, -0.84], armH: [-0.08, -0.84], blick: -1 });
        linie(c, [[bx - 24, ys - 98], [bx + 5 * 54 + 10, ys - 102]], g(0.1), 7);
        // Wagen mit Ziegeln
        const wx = 160 + t * 6; c.fillStyle = g(0.1); c.fillRect(wx, 440, 120, 34); for (let i = 0; i < 12; i++) c.fillRect(wx + 8 + i * 9, 428 - (i % 2) * 5, 7, 14); kreis(c, wx + 20, 478, 12, g(0.05)); kreis(c, wx + 100, 478, 12, g(0.05));
    });
    ende(c, t);
}

// ---------- 1930: Kollektivierung ----------
function kuh(c, x, y, s, t, blick = 1) {
    c.save(); c.translate(x, y); c.scale(blick * s, s); const st = Math.sin(t * 3);
    [[-34, 0], [-22, 1], [26, 0.5], [38, 1.5]].forEach(([lx, ph], i) => linie(c, [[lx, -40], [lx + Math.sin(t * 3 + ph * 2) * 8, 0]], g(0.12), 7));
    c.beginPath(); c.moveTo(-52, -78); c.quadraticCurveTo(-50, -44, -40, -42); c.lineTo(40, -42); c.quadraticCurveTo(54, -50, 52, -80); c.quadraticCurveTo(20, -92, -52, -78); c.closePath(); c.fillStyle = g(0.16); c.fill();
    vieleck(c, [[48, -84], [74, -82], [86, -58], [72, -48], [58, -56], [48, -60]], g(0.18)); linie(c, [[58, -86], [56, -98]], g(0.5), 3); linie(c, [[70, -84], [76, -96]], g(0.5), 3);
    linie(c, [[-52, -76], [-62, -60 + st * 3]], g(0.12), 3);
    c.restore();
}
function schlitten(c, x, y, s, t) {
    c.save(); c.translate(x, y); c.scale(s, s);
    linie(c, [[-90, 0], [90, 0], [104, -14]], g(0.06), 6);
    c.fillStyle = g(0.14); c.fillRect(-80, -56, 160, 50);
    vieleck(c, [[-70, -56], [-50, -92], [10, -96], [40, -56]], g(0.3)); vieleck(c, [[-10, -56], [20, -108], [70, -100], [66, -56]], g(0.22));
    kreis(c, 50, -84, 20, g(0.26), 24);
    linie(c, [[-100, 0], [-130, 0]], g(0.06), 4);
    c.restore();
}
function kolkhoz(c, t) {
    const f = Math.min(1, t / 16);
    kamera(c, { x: 512, y: 288, zoom: lerp(1.05, 1, f) }, (c) => {
        c.drawImage(ebene(E('kol-bg'), (e) => {
            e.fillStyle = verlauf(e, 0, 0, 0, 340, [[0, g(0.58)], [1, g(0.9)]]); e.fillRect(-60, 0, B + 120, 340);
            tupfen(e, 0, 30, B, 260, [g(0.95), g(0.7), g(0.8)], 140, 4, 46, 0.1);
            const z = zufall(6); e.fillStyle = g(0.3); for (let i = 0; i < 60; i++) { const x = i * 18 + z(-6, 6), h = z(20, 50); vieleck(e, [[x - 10, 345], [x, 345 - h], [x + 10, 345]], g(0.22)); }
            e.fillStyle = verlauf(e, 0, 340, 0, H, [[0, g(0.9)], [0.5, g(0.8)], [1, g(0.62)]]); e.fillRect(-60, 340, B + 120, H - 340);
            tupfen(e, 0, 345, B, 230, [g(1), g(0.7), g(0.85)], 500, 8, 12, 0.3);
            striche(e, 0, 400, B, 180, [g(0.55)], 200, 3, 10, 1.5, 1.4, 0.3);
            // Dorf: dunkle Häuser, der Schnee auf den Dächern
            [[120, 352, 100], [290, 356, 84], [800, 352, 110], [960, 356, 90]].forEach(([x, y, b]) => {
                const h = b * 0.46; e.fillStyle = g(0.2); e.fillRect(x - b / 2, y - h, b, h); vieleck(e, [[x - b * 0.6, y - h], [x, y - h - b * 0.36], [x + b * 0.6, y - h]], g(0.94)); vieleck(e, [[x - b * 0.52, y - h + 2], [x, y - h - b * 0.28], [x + b * 0.52, y - h + 2]], g(0.28));
                e.fillStyle = g(0.55); [-0.22, 0.2].forEach(d => e.fillRect(x + d * b - 6, y - h * 0.7, 12, 12));
            });
            // Hoftor mit Pfosten
            e.fillStyle = g(0.1); e.fillRect(495, 290, 14, 190); e.fillRect(695, 290, 14, 190); e.fillRect(495, 284, 214, 12);
            tupfen(e, 480, 440, 250, 40, [g(0.5), g(0.3)], 40, 4, 10, 0.4);
        }), 0, 0);
        // Fahne über dem Tor – rot, das einzige Rot
        const w = (i) => Math.sin(i * 0.5 - t * 4) * 5 * (i / 12);
        c.beginPath(); for (let i = 0; i <= 12; i++) c.lineTo(500 + i * 17, 296 + w(i)); for (let i = 12; i >= 0; i--) c.lineTo(500 + i * 17, 344 + w(i)); c.closePath(); c.fillStyle = ROT; c.fill();
        schrift(c, 'КОЛХОЗ', 602, 322 + w(6), 30, '#f3f0ea', { font: 'Manrope', dick: 800, sperr: 3 });
        qualm(c, 120, 330, t, { farbe: g(0.85), n: 7, hoehe: 100, r0: 8, r1: 30, wind: 30, alpha: 0.5, tempo: 0.1, saat: 4 }); qualm(c, 800, 328, t, { farbe: g(0.85), n: 7, hoehe: 100, r0: 8, r1: 30, wind: 30, alpha: 0.5, tempo: 0.1, saat: 5 });
        // Tisch mit zwei Beamten in Lederjacken, Papiere
        c.fillStyle = g(0.14); c.fillRect(370, 442, 96, 10); c.fillRect(376, 452, 6, 30); c.fillRect(454, 452, 6, 30); c.fillStyle = g(0.86); c.fillRect(384, 436, 30, 6); c.fillRect(420, 438, 24, 5);
        figur(c, 398, 436, 120, { silhouette: g(0.06), gewand: 'mantel', kopf: 'schirmmuetze', arme: 'vor', armV: [0.1 + 0.02 * Math.sin(t * 3), -0.52], blick: 1 });
        figur(c, 450, 436, 118, { silhouette: g(0.08), gewand: 'mantel', kopf: 'schirmmuetze', arme: 'unten', blick: -1 });
        // Bauern führen Kuh und Pferd durchs Tor, die Kuh gehört ihnen nicht mehr
        const u = t * 15, kx = 160 + u * 0.7;
        figur(c, kx - 78, 482, 130, { silhouette: g(0.1), gang: t * 3, gewand: 'mantel', kopf: 'pelz', arme: 'vor', armV: [0.24, -0.6], blick: 1 });
        kuh(c, kx, 482, 1.15, t);
        // Familie auf dem Schlitten zieht in die Ferne
        const sx = 960 - t * 20;
        pferd(c, sx - 170, 492, 74, { blick: -1, lauf: t * 4, silhouette: g(0.06) });
        schlitten(c, sx, 492, 1.1, t);
        figur(c, sx - 124, 492, 112, { silhouette: g(0.08), gang: t * 3, gewand: 'mantel', kopf: 'pelz', arme: 'vor', blick: -1 });
        schnee(c, t, { n: 90, saat: 3, wind: 22, gr: 1.1, farbe: '#ffffff' });
    });
    ende(c, t);
}

// ---------- 1932: Hunger ----------
function kreuz(c, x, y, h, lean, farbe = g(0.06)) {
    c.save(); c.translate(x, y); c.rotate(lean); linie(c, [[0, 0], [0, -h]], farbe, h * 0.09); linie(c, [[-h * 0.26, -h * 0.68], [h * 0.26, -h * 0.68]], farbe, h * 0.08); linie(c, [[-h * 0.02, -h * 0.97], [-h * 0.02, -h * 0.05]], ga(0.9, 0.18), h * 0.02); c.restore();
}
function golod(c, t) {
    c.drawImage(ebene(E('gol-bg'), (e) => {
        e.fillStyle = verlauf(e, 0, 0, 0, 330, [[0, g(0.4)], [0.6, g(0.72)], [1, g(0.92)]]); e.fillRect(0, 0, B, 330);
        schein(e, 640, 318, 360, g(1), 0.55); kreis(e, 640, 318, 34, g(0.97));
        tupfen(e, 0, 20, B, 260, [g(0.9), g(0.5), g(0.65)], 140, 3, 60, 0.1);
        for (let i = 0; i < 6; i++) { e.fillStyle = ga(0.35 + i * 0.03, 0.9); e.fillRect(0, 316 + i * 3, B, 4); }
        e.fillStyle = verlauf(e, 0, 330, 0, H, [[0, g(0.45)], [0.3, g(0.3)], [1, g(0.12)]]); e.fillRect(0, 330, B, H - 330);
        for (let k = 0; k < 8; k++) { const y0 = 336 + k * k * 3.6; striche(e, 0, y0, B, 24 + k * 14, [g(0.55), g(0.35), g(0.22), g(0.62)], 160 + k * 90, 40 + k, 5 + k * 2.6, 0.08, 0.8 + k * 0.15, 0.5); }
        e.fillStyle = g(0.08); vieleck(e, [[0, 345], [B, 348], [B, 360], [0, 358]], g(0.1));      // Bahndamm
        for (let x = 0; x < B; x += 40) { e.fillStyle = g(0.2); e.fillRect(x, 342, 3, 10); }
        // Weg, der in die Ferne führt
        vieleck(e, [[470, H], [560, H], [655, 360], [630, 360]], g(0.5)); vieleck(e, [[470, H], [520, H], [632, 360], [630, 360]], g(0.38));
    }), 0, 0);
    // Güterzug mit Getreide fährt nach rechts weg, auf jedem Wagen ein roter Stern
    const hx = -300 + t * 64, ys = 346;
    for (let i = 0; i < 13; i++) {
        const x = hx - i * 74; if (x < -80 || x > B + 80) continue;
        c.fillStyle = g(0.1); c.fillRect(x - 66, ys - 40, 66, 34); c.fillStyle = g(0.18); c.fillRect(x - 66, ys - 42, 66, 4);
        c.fillStyle = g(0.4); for (let k = 0; k < 4; k++) c.fillRect(x - 60 + k * 16, ys - 36, 2, 26);
        kreis(c, x - 46, ys - 4, 5, g(0.04)); kreis(c, x - 14, ys - 4, 5, g(0.04));
        c.beginPath(); for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, r = k % 2 ? 4.2 : 10; c.lineTo(x - 33 + Math.cos(a) * r, ys - 22 + Math.sin(a) * r); } c.closePath(); c.fillStyle = ROT; c.fill();
    }
    c.fillStyle = g(0.06); c.fillRect(hx + 4, ys - 44, 64, 38); c.fillRect(hx + 36, ys - 66, 22, 24); c.fillRect(hx + 8, ys - 56, 18, 12); kreis(c, hx + 68, ys - 20, 18, g(0.06), 18);
    qualm(c, hx + 47, ys - 70, t, { farbe: g(0.7), n: 9, hoehe: 80, r0: 10, r1: 36, wind: -110, alpha: 0.6, tempo: 0.2, saat: 3 });
    // einsame Frau mit Kind am Weg
    figur(c, 330, 478, 150, { silhouette: g(0.03), gewand: 'kleid', frau: true, kopf: 'tuch', arme: 'gefaltet', blick: 1 });
    figur(c, 372, 478, 80, { silhouette: g(0.03), gewand: 'hemd', arme: 'unten', blick: 1 });
    // Kreuze wachsen am Wegrand – eines nach dem anderen
    const n = Math.floor(klemm(rampe(1, 13, t), 0, 1) * 22), z = zufall(14);
    for (let i = 0; i < 22; i++) { const x = 40 + z(0, 940), y = 410 + z(0, 50), h = z(34, 70) * (0.7 + (y - 410) / 90), l = z(-0.12, 0.12); if (i < n) kreuz(c, x, y, h, l); }
    qualm(c, 640, 330, t, { farbe: g(0.9), n: 4, hoehe: 40, r0: 40, r1: 90, wind: 20, alpha: 0.12, tempo: 0.03, saat: 7 });
    ende(c, t, 0.6, 0.12);
}

// ---------- 1937: Nacht, schwarze Autos ----------
function emka(c, x, y, s, t, licht = 1) {      // Limousine, blickt nach rechts, Fußpunkt (x, y)
    c.save(); c.translate(x, y); c.scale(s, s);
    c.beginPath(); c.moveTo(-124, -26); c.lineTo(-124, -58); c.quadraticCurveTo(-120, -70, -100, -72); c.lineTo(-52, -74); c.quadraticCurveTo(-34, -112, 0, -114); c.lineTo(52, -112); c.quadraticCurveTo(72, -108, 86, -76);
    c.lineTo(116, -68); c.quadraticCurveTo(128, -62, 128, -48); c.lineTo(128, -26); c.closePath(); c.fillStyle = g(0.03); c.fill();
    vieleck(c, [[-46, -76], [-28, -104], [-2, -106], [-2, -76]], g(0.3)); vieleck(c, [[8, -76], [8, -106], [50, -104], [72, -76]], g(0.26));
    linie(c, [[-124, -52], [128, -52]], g(0.16), 1.4);
    linie(c, [[-120, -32], [128, -32]], g(0.12), 3);
    [-76, 76].forEach(wx => { kreis(c, wx, -22, 24, g(0.02)); kreis(c, wx, -22, 12, g(0.3)); kreis(c, wx, -22, 4, g(0.06)); });
    kreis(c, 120, -54, 9, g(licht ? 0.98 : 0.4)); kreis(c, 120, -54, 5, g(1));
    kreis(c, -122, -50, 5, ROT);      // Rücklicht
    c.restore();
}
function terror(c, t) {
    const hell = [[0, 1], [1, 3], [2, 5], [3, 6], [4, 8]];
    c.drawImage(ebene(E('ter-bg'), (e) => {
        e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, g(0.04)], [0.6, g(0.14)], [1, g(0.08)]]); e.fillRect(0, 0, B, H);
        schein(e, 520, 20, 500, g(0.45), 0.35);
        // Mietshaus: fünf Stockwerke, strenge Fenster
        e.fillStyle = g(0.17); e.fillRect(-10, 20, B + 20, 380); e.fillStyle = g(0.24); e.fillRect(-10, 20, B + 20, 10); e.fillStyle = g(0.12); e.fillRect(-10, 380, B + 20, 22);
        for (let r = 0; r < 5; r++) for (let i = 0; i < 12; i++) { e.fillStyle = g(0.05); e.fillRect(26 + i * 82, 50 + r * 66, 40, 46); e.fillStyle = g(0.1); e.fillRect(26 + i * 82, 50 + r * 66, 40, 3); linie(e, [[46 + i * 82, 50 + r * 66], [46 + i * 82, 96 + r * 66]], g(0.12), 2); }
        hell.forEach(([r, i]) => { e.fillStyle = g(0.78); e.fillRect(26 + (i * 3 + 1) * 82, 50 + r * 66, 40, 46); linie(e, [[46 + (i * 3 + 1) * 82, 50 + r * 66], [46 + (i * 3 + 1) * 82, 96 + r * 66]], g(0.3), 2); });
        e.fillStyle = verlauf(e, 0, 400, 0, H, [[0, g(0.3)], [1, g(0.07)]]); e.fillRect(-10, 400, B + 20, H - 400);
        tupfen(e, 0, 404, B, 170, [g(0.55), g(0.12), g(0.4)], 200, 4, 18, 0.25);
        // Haustür
        e.fillStyle = g(0.06); e.fillRect(700, 306, 110, 100); e.fillStyle = g(0.3); e.fillRect(690, 298, 130, 10); e.fillRect(690, 404, 130, 8);
    }), 0, 0);
    // Fenster erlöschen eines nach dem anderen
    hell.forEach(([r, i], k) => { if (t > 6 + k * 0.9) { c.fillStyle = g(0.05); c.fillRect(26 + (i * 3 + 1) * 82, 50 + r * 66, 40, 46); } });
    // Laterne
    linie(c, [[120, 430], [120, 270]], g(0.05), 6); linie(c, [[120, 270], [150, 262]], g(0.05), 4);
    const lampe = 0.8 + 0.1 * Math.sin(t * 7) * (Math.sin(t * 2.3) > 0.8 ? 1 : 0.3);
    schein(c, 152, 268, 170, g(0.95), 0.55 * lampe); kreis(c, 152, 266, 6, g(1));
    // Auto kommt von links, hält, fährt später wieder weg
    const x = t < 3.4 ? lerp(-200, 520, weich(0, 3.4, t)) : (t < 9 ? 520 : lerp(520, 1500, weich(9, 14, t)));
    const strahl = c.createLinearGradient(x + 130, 0, x + 560, 0); strahl.addColorStop(0, ga(0.95, 0.5)); strahl.addColorStop(1, ga(0.95, 0));
    c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = strahl; vieleck(c, [[x + 130, 420], [x + 560, 360], [x + 560, 560], [x + 130, 436]], strahl); c.restore();
    schein(c, x - 124, 428, 70, ROT, t > 9 ? 0.9 : 0.6);
    emka(c, x, 478, 1.2, t, 1);
    // Haustür öffnet sich, Licht fällt heraus
    const auf = weich(4, 5, t) * (1 - weich(8, 8.8, t));
    if (auf > 0) { c.fillStyle = ga(0.85, auf); c.fillRect(706, 312, 98, 94); schein(c, 755, 410, 130, g(0.9), 0.4 * auf); }
    // Drei Gestalten: zwei Männer in Mänteln und Mützen, in der Mitte der Abgeholte mit Koffer
    const wg = weich(5, 8.6, t);
    const px = lerp(756, 640, wg), vis = t > 4.4 && t < 8.7;
    if (vis) {
        const gang = wg > 0 && wg < 1 ? t * 3.6 : undefined;
        figur(c, px + 36, 436, 132, { silhouette: g(0.015), gang, gewand: 'mantel', kopf: 'schirmmuetze', arme: 'unten', blick: -1 });
        figur(c, px - 36, 436, 132, { silhouette: g(0.015), gang, gewand: 'mantel', kopf: 'schirmmuetze', arme: 'unten', blick: -1 });
        figur(c, px, 440, 124, { silhouette: g(0.05), gang, gewand: 'mantel', kopf: 'pelz', arme: 'unten', blick: -1, hand: (c) => { c.fillStyle = g(0.04); c.fillRect(-0.06, -0.02, 0.16, 0.18); c.fillStyle = g(0.3); c.fillRect(-0.06, -0.02, 0.16, 0.02); } });
    }
    schnee(c, t, { n: 70, saat: 3, wind: 10, gr: 1.0, farbe: '#ffffff' });
    ende(c, t, 0.7, 0.13);
}

// ---------- 1938: Lager im Schnee ----------
function gulag(c, t) {
    c.drawImage(ebene(E('gul-bg'), (e) => {
        e.fillStyle = verlauf(e, 0, 0, 0, 340, [[0, g(0.3)], [0.65, g(0.62)], [1, g(0.9)]]); e.fillRect(0, 0, B, 346);
        tupfen(e, 0, 20, B, 280, [g(0.85), g(0.4), g(0.55)], 160, 2, 50, 0.09);
        schein(e, 560, 338, 380, ROT, 0.28);
        e.fillStyle = ROT; e.fillRect(0, 336, B, 4); e.fillStyle = ga(0.1, 0.4); e.fillRect(0, 338, B, 6);
        e.fillStyle = g(0.14); for (let i = 0; i < 80; i++) { const x = i * 13, h = 10 + ((i * 17) % 7) * 3; vieleck(e, [[x - 6, 346], [x, 346 - h], [x + 6, 346]], g(0.18)); }
        e.fillStyle = verlauf(e, 0, 340, 0, H, [[0, g(0.8)], [0.4, g(0.92)], [1, g(0.7)]]); e.fillRect(0, 344, B, H - 344);
        striche(e, 0, 350, B, 230, [g(1), g(0.62), g(0.78)], 700, 5, 22, 1.5, 1.6, 0.35);
        tupfen(e, 0, 350, B, 230, [g(1), g(0.65)], 300, 6, 20, 0.2);
    }), 0, 0);
    // lange Kolonne: kleine dunkle Gestalten ziehen vom Horizont nach links vorn
    const n = 34;
    for (let i = 0; i < n; i++) {
        const u = ((i / n + t * 0.012) % 1), x = lerp(980, 60, Math.pow(u, 0.9)) + Math.sin(u * 9) * 14, y = lerp(352, 440, Math.pow(u, 1.6)), h = lerp(13, 82, Math.pow(u, 1.5));
        if (u > 0.985) continue;
        figur(c, x, y, h, { silhouette: g(0.05), gang: t * 3 + i, gewand: 'mantel', kopf: 'pelz', arme: 'unten', blick: -1 });
    }
    for (let i = 0; i < 6; i++) { const u = ((i / 6 + 0.04 + t * 0.012) % 1), x = lerp(980, 60, Math.pow(u, 0.9)) + 26 + Math.sin(u * 9) * 14, y = lerp(352, 440, Math.pow(u, 1.6)) + 4, h = lerp(13, 84, Math.pow(u, 1.5)); figur(c, x, y, h, { silhouette: g(0.015), gang: t * 3 + i, gewand: 'mantel', kopf: 'budjonowka', arme: 'vor', blick: -1 }); }
    // Wachturm links mit kreisendem Scheinwerfer
    const tx = 150;
    [[-38, 0], [38, 0]].forEach(([d]) => { linie(c, [[tx + d, 470], [tx + d * 0.6, 270]], g(0.06), 8); });
    linie(c, [[tx - 36, 400], [tx + 22, 330]], g(0.06), 4); linie(c, [[tx + 36, 400], [tx - 22, 330]], g(0.06), 4); linie(c, [[tx - 38, 470], [tx + 38, 470]], g(0.06), 6);
    c.fillStyle = g(0.04); c.fillRect(tx - 48, 224, 96, 52); vieleck(c, [[tx - 62, 226], [tx, 190], [tx + 62, 226]], g(0.03)); c.fillStyle = g(0.9); c.fillRect(tx - 30, 238, 60, 14);
    const a = 0.2 + 0.5 * (0.5 + 0.5 * Math.sin(t * 0.45));
    c.save(); c.globalCompositeOperation = 'lighter'; const sg = c.createLinearGradient(tx + 40, 248, tx + 700, 248 + 300 * a); sg.addColorStop(0, ga(1, 0.55)); sg.addColorStop(1, ga(1, 0)); c.fillStyle = sg; vieleck(c, [[tx + 40, 244], [tx + 800, 248 + 420 * a - 90], [tx + 800, 248 + 420 * a + 90], [tx + 40, 254]], sg); c.restore();
    // Stacheldrahtzaun vorn (unbewegt, einmal gemalt)
    c.drawImage(ebene(E('gul-zaun'), (e) => {
        for (let i = 0; i < 8; i++) { const x = -20 + i * 150; linie(e, [[x, 500], [x + 3, 360]], g(0.04), 8); linie(e, [[x - 18, 368], [x + 20, 356]], g(0.04), 4); }
        [380, 410, 440].forEach((y, k) => { e.beginPath(); for (let x = -20; x <= B + 20; x += 10) e.lineTo(x, y + Math.sin(x * 0.04 + k) * 3); e.strokeStyle = g(0.05); e.lineWidth = 1.8; e.stroke(); for (let x = 0; x < B; x += 34) { linie(e, [[x, y - 5], [x + 8, y + 5]], g(0.05), 1.5); linie(e, [[x + 8, y - 5], [x, y + 5]], g(0.05), 1.5); } });
    }), 0, 0);
    // Schneetreiben
    schnee(c, t, { n: 80, saat: 8, wind: 130, gr: 1.2, farbe: '#ffffff' });
    c.save(); c.globalAlpha = 0.25; c.strokeStyle = '#fff'; c.lineWidth = 1.2; const z = zufall(9); c.beginPath(); for (let i = 0; i < 40; i++) { const x = (z(0, B + 400) + t * 260) % (B + 400) - 200, y = z(340, 520); c.moveTo(x, y); c.lineTo(x - 70, y + 3); } c.stroke(); c.restore();
    ende(c, t, 0.55, 0.12);
}

// ---------- heute: Gedenken ----------
function stein(c, x, y, s) {      // Findling vom Solowezki-Archipel
    c.save(); c.translate(x, y); c.scale(s, s);
    const pts = [[-110, 0], [-118, -40], [-96, -86], [-58, -122], [-6, -140], [48, -130], [92, -96], [118, -50], [112, 0]];
    c.beginPath(); pts.forEach(([a, b], i) => i ? c.lineTo(a, b) : c.moveTo(a, b)); c.closePath(); c.fillStyle = verlauf(c, -110, -140, 110, 0, [[0, g(0.52)], [0.5, g(0.32)], [1, g(0.14)]]); c.fill();
    vieleck(c, [[-96, -86], [-58, -122], [-6, -140], [-30, -90], [-70, -56]], ga(0.8, 0.22)); vieleck(c, [[48, -130], [92, -96], [118, -50], [60, -70]], ga(0.04, 0.3));
    const z = zufall(3); for (let i = 0; i < 30; i++) { c.fillStyle = ga(z() < 0.5 ? 0.05 : 0.8, 0.14); c.fillRect(z(-100, 100), z(-130, -6), z(2, 7), 2); }
    c.restore();
}
function nelke(c, x, y, h, t, ph) { c.save(); linie(c, [[x, y], [x + Math.sin(t * 0.8 + ph) * 0.8, y - h]], g(0.1), 2); kreis(c, x + Math.sin(t * 0.8 + ph) * 0.8, y - h, 5.2, ROT, 4); c.restore(); }
function kerze(c, x, y, t, ph, s = 1) { c.fillStyle = g(0.9); c.fillRect(x - 3 * s, y - 14 * s, 6 * s, 14 * s); const fl = 1 + 0.2 * Math.sin(t * 9 + ph); schein(c, x, y - 20 * s, 34 * s, g(1), 0.5); vieleck(c, [[x - 3 * s, y - 14 * s], [x, y - (24 + 4 * fl) * s], [x + 3 * s, y - 14 * s]], g(1)); }
function pamyat(c, t) {
    const sch = weich(5.2, 10, t), zo = weich(9.5, 14, t), cx = lerp(lerp(512, 1280, sch), 1331, zo), cy = lerp(288, 300, zo), zm = lerp(1, 1.75, zo);
    const welt = ebene(E('pam-welt'), (e) => {
        e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, g(0.12)], [0.5, g(0.3)], [1, g(0.1)]]); e.fillRect(0, 0, 1800, H);
        tupfen(e, 0, 0, 1800, 300, [g(0.5), g(0.1), g(0.35)], 160, 2, 60, 0.12);
        // Platz: große Fassade im Dunst
        e.fillStyle = g(0.38); e.fillRect(0, 90, 1000, 300); e.fillStyle = g(0.5); e.fillRect(0, 86, 1000, 10);
        for (let r = 0; r < 5; r++) for (let i = 0; i < 20; i++) { e.fillStyle = g(0.12); e.fillRect(24 + i * 50, 120 + r * 54, 26, 36); if ((i * 7 + r * 3) % 9 === 0) { e.fillStyle = g(0.75); e.fillRect(24 + i * 50, 120 + r * 54, 26, 36); } }
        e.fillStyle = g(0.16); e.fillRect(0, 384, 1800, 10);
        e.fillStyle = verlauf(e, 0, 390, 0, H, [[0, g(0.3)], [1, g(0.08)]]); e.fillRect(0, 390, 1800, H - 390);
        tupfen(e, 0, 394, 1800, 180, [g(0.55), g(0.1), g(0.4)], 400, 6, 16, 0.25);
        // Hauswand rechts mit Putz und kleiner Tafel
        e.fillStyle = verlauf(e, 1060, 0, 1800, 0, [[0, g(0.3)], [1, g(0.46)]]); e.fillRect(1060, 0, 740, 394);
        tupfen(e, 1060, 0, 740, 394, [g(0.55), g(0.2), g(0.4)], 500, 9, 16, 0.14);
        striche(e, 1060, 0, 740, 394, [g(0.15)], 140, 4, 22, 0.02, 1, 0.2);
        e.fillStyle = g(0.2); e.fillRect(1060, 380, 740, 14);
        e.fillStyle = g(0.12); e.fillRect(1500, 60, 120, 200); e.fillStyle = g(0.04); e.fillRect(1508, 68, 104, 184);      // Fenster
        // „Letzte Adresse“: schlichtes Blech, links ein ausgeschnittenes leeres Quadrat statt eines Fotos, rechts Schriftzeilen
        const tf = e.createLinearGradient(1288, 208, 1374, 258); tf.addColorStop(0, g(0.8)); tf.addColorStop(1, g(0.5)); e.fillStyle = tf; e.fillRect(1288, 208, 86, 50);
        e.strokeStyle = g(0.2); e.lineWidth = 2; e.strokeRect(1288, 208, 86, 50);
        e.fillStyle = g(0.14); e.fillRect(1296, 221, 24, 24);
        [[0, 38], [8, 30], [16, 36], [24, 24], [32, 33]].forEach(([dy, b]) => { e.fillStyle = g(0.2); e.fillRect(1329, 216 + dy, b, 2.5); });
    }, 1800, H);
    kamera(c, { x: cx, y: cy, zoom: zm }, (c) => {
        c.drawImage(welt, 0, 0);
        // Stein, Blumen und Kerzen
        stein(c, 520, 452, 1.4);
        for (let i = 0; i < 12; i++) nelke(c, 380 + i * 32 + (i % 3) * 5, 462 + (i % 2) * 8, 20 + (i % 4) * 5, t, i);
        const nn = Math.floor(klemm(rampe(2, 12, t), 0, 1) * 6); for (let i = 0; i < nn; i++) nelke(c, 440 + i * 46, 470, 24, t, i + 7);
        for (let i = 0; i < 14; i++) kerze(c, 360 + i * 22 + (i % 2) * 6, 478 + (i % 3) * 4, t, i, 1);
        // Menschen, einzelne mit Kerzen, schauen auf den Stein
        [[250, 1], [310, 0], [700, -1], [760, -1], [830, -1], [180, 1]].forEach(([x, bl], i) => {
            figur(c, x + Math.sin(t * 0.8 + i) * 0.5, 478 + (i % 2) * 6, 150 - (i % 3) * 6, { silhouette: g(0.02), gewand: 'mantel', kopf: i % 2 ? 'pelz' : 'tuch', frau: i % 2 === 0, arme: i % 3 === 0 ? 'gefaltet' : 'unten', blick: bl });
        });
        figur(c, 1290, 484, 160, { silhouette: g(0.02), gewand: 'mantel', kopf: 'pelz', arme: 'vor', armV: [0.22, -0.52], blick: 1 });
        // Tafel „Letzte Adresse“: Kerze und eine rote Nelke darunter
        kerze(c, 1328, 432, t, 3, 1.3); nelke(c, 1344, 436, 26, t, 4);
        schein(c, 1331, 232, 90, g(1), 0.2);
        // Atem und feiner Regen
        c.save(); c.globalAlpha = 0.25; c.strokeStyle = '#fff'; c.lineWidth = 1; const z = zufall(5); c.beginPath(); for (let i = 0; i < 70; i++) { const x = z(0, 1800), y = (z(0, H) + t * 420) % H; c.moveTo(x, y); c.lineTo(x - 3, y + 14); } c.stroke(); c.restore();
    });
    ende(c, t, 0.6, 0.12);
}

export default {
    id: 'stalin',
    plakat: { szene: 'terror', t: 6 },
    szenen: { plan, kolkhoz, golod, terror, gulag, pamyat },
};
