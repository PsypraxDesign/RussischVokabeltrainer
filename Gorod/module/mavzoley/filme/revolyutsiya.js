// Film „Die Revolution“ (1917) – konstruktivistisches Plakat: Rot, Schwarz, Creme; Diagonalen, Keile, große Formen.
// Menschen sind flache Silhouetten; die Farbe trägt die Erzählung. Alles gemalt, gleiche Zeit → gleiches Bild.
import { B, H, kreis, linie, vieleck, rund, figur, pferd, weich, rampe, lerp, klemm, zufall, misch, dunkler, heller, mitAlpha, verlauf, schein, ebene, kamera,
    vignette, korn, schrift, fuenfstern } from './pinsel.js';

const E = (n) => 'rev-' + n;
const CREME = '#ece0c4', TINTE = '#16140f', ROT = '#c4281b', DUNKELROT = '#7d1a12', GRAU = '#9c927a';
const PI2 = Math.PI * 2;

function papier(c, grund = CREME) {      // bedrucktes Papier: Fasern, Flecken, dunkle Ränder – einmal gemalt
    c.drawImage(ebene(E('papier-' + grund), (e) => {
        e.fillStyle = grund; e.fillRect(0, 0, B, H);
        const z = zufall(grund.length * 7 + grund.charCodeAt(2));
        for (let i = 0; i < 1400; i++) { e.globalAlpha = z(0.02, 0.07); const x = z(0, B), y = z(0, H); e.strokeStyle = z() < 0.5 ? '#6a5a3a' : '#ffffff'; e.lineWidth = 1; e.beginPath(); e.moveTo(x, y); e.lineTo(x + z(-9, 9), y + z(-3, 3)); e.stroke(); }
        e.globalAlpha = 1;
    }), 0, 0);
}
function finish(c, t, tint = null, kornAlpha = 0.07) {      // Druckrand und Korn
    c.drawImage(ebene(E('rand'), (e) => {
        const g = e.createRadialGradient(B / 2, H / 2, H * 0.4, B / 2, H / 2, B * 0.66); g.addColorStop(0, 'rgba(60,40,10,0)'); g.addColorStop(1, 'rgba(60,40,10,.42)'); e.fillStyle = g; e.fillRect(0, 0, B, H);
        e.strokeStyle = 'rgba(40,25,5,.35)'; e.lineWidth = 3; e.strokeRect(8, 8, B - 16, H - 16);
    }), 0, 0);
    if (tint) { c.fillStyle = tint; c.fillRect(0, 0, B, H); }
    korn(c, t, kornAlpha);
}
function text(c, s, x, y, gr, farbe, winkel = 0, o = {}) {      // fette Schrift, gedreht, mit versetztem Zweitdruck
    c.save(); c.translate(x, y); c.rotate(winkel);
    if (o.schatten) schrift(c, s, 5, 5, gr, o.schatten, { font: 'Manrope', dick: 800, aus: o.aus || 'left', sperr: o.sperr || 0 });
    schrift(c, s, 0, 0, gr, farbe, { font: 'Manrope', dick: 800, aus: o.aus || 'left', sperr: o.sperr || 0 });
    c.restore();
}
const si = (farbe = TINTE) => ({ silhouette: farbe });
function menschKeil(c, x, y, h, farbe, o = {}) { figur(c, x, y, h, { silhouette: farbe, ...o }); }
function gewehr(c) { linie(c, [[0, 0.2], [0.03, -0.95]], TINTE, 0.03); }

// ---------- 1905: der Zug zum Winterpalast ----------
function krovavoe(c, t) {
    papier(c);
    const sw = weich(4.6, 7.4, t);
    // rote Sonne hinter dem Palast
    kreis(c, 560, 70, 170, ROT);
    // Palast: schwarzer Block mit schrägem Dach und Fensterreihen
    vieleck(c, [[480, 74], [1040, -10], [1040, 340], [480, 340]], TINTE);
    c.fillStyle = CREME;
    for (let r = 0; r < 3; r++) for (let i = 0; i < 12; i++) { const x = 506 + i * 44, top = 74 - (x - 480) * 0.15 + 40 + r * 70; if (top < 300) c.fillRect(x, top, 18, 40); }
    c.fillStyle = ROT; c.fillRect(506 + 5 * 44, 74 - (506 + 5 * 44 - 480) * 0.15 + 40 + 70, 18, 40);
    for (let i = 0; i < 6; i++) vieleck(c, [[486 + i * 96, 340], [486 + i * 96, 322], [534 + i * 96, 322], [534 + i * 96, 340]], dunkler(TINTE, 0));
    // Rampe, auf der die Menge geht
    vieleck(c, [[-20, 520], [640, 340], [640, 372], [-20, 566]], TINTE);
    linie(c, [[-20, 520], [640, 340]], ROT, 5);
    // Soldaten am Fuß des Palastes: kleine schwarze Reihe mit Gewehren
    for (let i = 0; i < 14; i++) { const x = 660 + i * 26; figur(c, x, 342, 48, { silhouette: CREME, blick: -1, arme: 'vor', hand: (c) => linie(c, [[0, 0.2], [-0.05, -0.8]], CREME, 0.04) }); }
    // roter Keil: die Schüsse
    if (sw > 0) {
        c.save(); c.translate(650, 336); c.scale(sw, sw); c.translate(-650, -336);
        vieleck(c, [[650, 334], [120, 410], [260, 520]], mitAlpha(ROT, 0.95)); vieleck(c, [[650, 334], [120, 410], [160, 440]], DUNKELROT);
        for (let i = 0; i < 5; i++) linie(c, [[650, 334], [200 + i * 20, 430 + i * 20]], CREME, 1.4);
        c.restore();
    }
    // Der Zug: Menschen werden nach hinten kleiner, vorne wenige große mit Kreuz und Fahne
    const gehen = t < 4.6 ? t : 4.6 + (t - 4.6) * 0.0;
    const pos = (u) => { const x = lerp(-40, 600, u), y = 520 - (x + 20) / 660 * 180; return [x, y, lerp(150, 62, u)]; };
    for (let r = 2; r >= 0; r--) for (let i = 0; i < 11; i++) {
        const u = ((i + r * 0.33) / 11 + gehen * 0.018) % 1.02 * 0.95 + 0.04, [x, y, h] = pos(u);
        if (x > 640) continue;
        const rot = x > lerp(760, 160, sw);
        figur(c, x + r * 7, y - r * 5 * (h / 100), h * (1 - r * 0.05), { silhouette: rot ? ROT : TINTE, gang: t < 4.6 ? t * 6 + i : undefined, gewand: i % 3 ? 'mantel' : 'kleid', frau: i % 3 === 0, kopf: i % 3 ? 'schiebermuetze' : 'tuch', arme: i % 4 === 0 ? 'hoch' : 'unten', blick: 1 });
    }
    // Priester mit Kreuz und Fahnen vorn
    const [px, py, ph] = pos(0.42 + 0.0 * t);
    figur(c, px, py, ph * 1.1, { silhouette: sw > 0.6 ? ROT : TINTE, gewand: 'robe', arme: 'hoch', hand: (c) => { linie(c, [[0, 0.1], [0, -0.3]], sw > 0.6 ? ROT : TINTE, 0.03); linie(c, [[-0.07, -0.18], [0.07, -0.18]], sw > 0.6 ? ROT : TINTE, 0.03); } });
    for (let k = 0; k < 3; k++) { const [x, y, h] = pos(0.12 + k * 0.17); const fx = x + 6, fy = y - h * 1.15; linie(c, [[fx, y - h * 0.5], [fx, fy - 40]], TINTE, 3); vieleck(c, [[fx, fy - 40], [fx + 54, fy - 34 + Math.sin(t * 3 + k) * 3], [fx + 54, fy - 6 + Math.sin(t * 3 + k) * 3], [fx, fy]], k === 1 ? ROT : CREME, TINTE, 2); }
    // Papierblätter (die Bittschrift) wirbeln herab
    for (let i = 0; i < 9; i++) { const u = rampe(5 + i * 0.3, 11 + i * 0.3, t); if (u <= 0) continue; const x = 520 - i * 38 + Math.sin(u * 6 + i) * 24, y = 300 + u * 210 + i * 6; c.save(); c.translate(x, y); c.rotate(u * 5 + i); vieleck(c, [[-9, -6], [9, -6], [9, 6], [-9, 6]], CREME, TINTE, 1.6); c.restore(); }
    text(c, '1905', 40, 90, 120, TINTE, -0.1, { schatten: ROT });
    finish(c, t);
}

// ---------- 1914: Millionen ziehen an die Front ----------
function soldat(c, x, y, h, farbe, ph, t) {
    figur(c, x, y, h, { silhouette: farbe, gang: t * 5.5 + ph, gewand: 'uniform', kopf: 'schirmmuetze', arme: 'vor', hand: (c) => { linie(c, [[0, 0.3], [0.05, -0.9]], farbe, 0.035); } });
}
function krieg(c, t) {
    papier(c);
    kreis(c, 770, 210, 215, ROT);
    kreis(c, 770, 210, 215 - 18, 'rgba(0,0,0,0)'); c.save(); c.strokeStyle = TINTE; c.lineWidth = 7; c.beginPath(); c.arc(770, 210, 160, 0, PI2); c.stroke(); c.restore();
    // Kanone: schräges Rohr, Rad
    vieleck(c, [[-60, 440], [840, 70], [880, 134], [-40, 520]], TINTE);
    vieleck(c, [[790, 56], [870, 24], [900, 100], [840, 130]], TINTE);
    kreis(c, 140, 440, 118, TINTE); kreis(c, 140, 440, 96, CREME); kreis(c, 140, 440, 20, TINTE);
    for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4 + t * 0.06; linie(c, [[140, 440], [140 + Math.cos(a) * 96, 440 + Math.sin(a) * 96]], TINTE, 6); }
    // Strichliste der Toten und Eingezogenen, wächst
    const n = Math.floor(klemm(t * 16, 0, 300));
    for (let i = 0; i < n; i++) { const col = i % 60, row = Math.floor(i / 60), x = 40 + col * 6.2, y = 130 + row * 30; if (col % 5 === 4) linie(c, [[x - 28, y + 20], [x + 2, y - 2]], ROT, 2); else linie(c, [[x, y], [x, y + 22]], ROT, 2.4); }
    // Marschkolonnen in Reihen: vorn schnell und groß, hinten klein und langsam
    [[300, 70, 0.55, '#37322a'], [372, 96, 0.8, TINTE], [452, 124, 1.15, TINTE]].forEach(([y, h, v, f], r) => {
        for (let i = -1; i < 12; i++) { const sp = 120 * (1 + r * 0.2), x = ((i * sp + t * 38 * v * (1 + r * 0.5)) % (12 * sp)) - sp * 0.5; soldat(c, x, y, h, f, i * 1.7 + r, t); }
    });
    text(c, '1914', 380, 90, 130, TINTE, -0.1, { schatten: ROT });
    finish(c, t);
}

// ---------- Februar 1917: Frauen fordern Brot ----------
function krone(c, x, y, s, farbe = TINTE) {
    c.save(); c.translate(x, y); c.scale(s, s);
    vieleck(c, [[-70, 0], [-70, -60], [-40, -30], [-20, -90], [0, -40], [20, -90], [40, -30], [70, -60], [70, 0]], farbe);
    c.fillStyle = ROT; c.fillRect(-70, -16, 140, 16);
    kreis(c, 0, -50, 9, ROT); kreis(c, -45, -44, 6, ROT); kreis(c, 45, -44, 6, ROT);
    c.restore();
}
function fevral(c, t) {
    papier(c);
    vieleck(c, [[1024, -10], [1024, 600], [380, 600]], ROT);
    vieleck(c, [[1024, -10], [1024, 140], [820, -10]], TINTE);
    // Krone: schwankt, dann bricht sie entzwei und fällt
    const f = Math.max(0, t - 7.6), fall = 0.5 * 520 * f * f * 0.5;
    if (t < 7.6) { krone(c, 790, 400, 2.5 + Math.sin(t * 2) * 0.01); }
    else {
        [-1, 1].forEach(sd => { c.save(); c.translate(790 + sd * f * 70, 400 + fall); c.rotate(sd * f * 0.9); c.beginPath(); c.rect(sd < 0 ? -200 : 0, -300, 200, 330); c.clip(); c.translate(-790, -400); krone(c, 790, 400, 2.5); c.restore(); });
    }
    if (t >= 7.6 && t < 7.8) { c.fillStyle = `rgba(236,224,196,${(7.8 - t) * 3})`; c.fillRect(0, 0, B, H); }
    // Zug der Frauen mit Transparent
    const bx = 10 + t * 19;
    for (let i = 0; i < 13; i++) { const x = bx + (i % 7) * 70 + (i > 6 ? 34 : 0), y = i > 6 ? 466 : 450, h = i > 6 ? 150 : 162; figur(c, x, y, h, { silhouette: TINTE, gang: t * 5 + i * 0.8, frau: true, gewand: 'kleid', kopf: 'tuch', arme: i === 2 || i === 4 ? 'hoch' : 'unten', blick: 1 }); }
    // Transparent „ХЛЕБ“ zwischen zwei Stangen
    const tx = bx + 110, ty = 168;
    linie(c, [[tx, 300], [tx, ty]], TINTE, 5); linie(c, [[tx + 370, 300], [tx + 370, ty]], TINTE, 5);
    c.save(); c.translate(tx + 185, ty + 75); c.rotate(-0.07 + Math.sin(t * 2.2) * 0.01); vieleck(c, [[-185, -75], [185, -75], [185, 75], [-185, 75]], CREME, TINTE, 6);
    text(c, 'ХЛЕБ', 0, 4, 100, ROT, 0, { aus: 'center', sperr: 4 }); c.restore();
    text(c, '1917', 36, 74, 84, TINTE, 0, { schatten: ROT });
    finish(c, t);
}

// ---------- Oktober 1917: Kreuzer „Aurora“ ----------
function aurora(c, t) {
    papier(c);
    kreis(c, 700, 230, 190, ROT);
    // Suchscheinwerfer-Strahlen
    c.save(); c.globalAlpha = 0.9; vieleck(c, [[420, 330], [-40, 60], [-40, 250]], CREME); vieleck(c, [[420, 330], [-40, 60], [-40, 100]], mitAlpha(ROT, 0.9)); c.restore();
    // Wasser: schwarze Fläche mit hellen Zacken
    c.fillStyle = TINTE; c.fillRect(0, 390, B, H - 390);
    for (let r = 0; r < 4; r++) { c.beginPath(); for (let x = -40; x <= B + 40; x += 28) { const y = 410 + r * 26 + (Math.floor(x / 28) % 2 ? -7 : 7) * Math.sin(t * 1.4 + r + x * 0.01); c.lineTo(x - ((t * 20 * (1 + r * 0.3)) % 56), y); } c.strokeStyle = CREME; c.lineWidth = 2.6; c.stroke(); }
    // Schiff
    c.save(); c.translate(520, 392 + Math.sin(t * 0.9) * 2); c.rotate(-0.025 + Math.sin(t * 0.7) * 0.004);
    vieleck(c, [[-420, -22], [380, -34], [470, -66], [420, 12], [-380, 12]], TINTE);
    c.fillStyle = ROT; c.fillRect(-400, -4, 800, 7);
    vieleck(c, [[-200, -22], [-170, -60], [210, -60], [250, -26]], TINTE);
    [-130, -20, 90].forEach((x, i) => { c.fillStyle = TINTE; c.fillRect(x - 24, -150, 48, 92); c.fillStyle = ROT; c.fillRect(x - 24, -136, 48, 12); vieleck(c, [[x - 28, -150], [x + 28, -150], [x + 20, -166], [x - 20, -166]], TINTE); });
    linie(c, [[-250, -60], [-260, -250]], TINTE, 5); linie(c, [[280, -34], [296, -230]], TINTE, 5); linie(c, [[-290, -190], [-210, -190]], TINTE, 3); linie(c, [[250, -170], [334, -170]], TINTE, 3);
    linie(c, [[-260, -250], [296, -230]], TINTE, 1.6);
    linie(c, [[330, -50], [470, -86]], TINTE, 12); rund(c, 300, -64, 70, 24, 8, TINTE);
    c.restore();
    // Rauch: schwarze Keile
    [-130, -20, 90].forEach((x, i) => { for (let k = 0; k < 4; k++) { const f = ((t * 0.18 + k / 4 + i * 0.2) % 1), px = 520 + x - f * 190, py = 392 - 160 - f * 120; c.save(); c.globalAlpha = 0.9 * (1 - f); vieleck(c, [[px, py], [px - 50 - f * 50, py - 16], [px - 36 - f * 40, py + 18]], TINTE); c.restore(); } });
    // Mündungsfeuer: roter und heller Strahlenstern
    const fl = rampe(6.2, 6.5, t) * (1 - rampe(6.5, 8.2, t));
    if (fl > 0) { const mx = 520 + 470 * 0.985, my = 392 - 90; c.save(); c.translate(mx, my); c.rotate(t * 0.4); for (let i = 0; i < 12; i++) { c.rotate(PI2 / 12); vieleck(c, [[0, -8], [190 * fl * (i % 2 ? 0.6 : 1), 0], [0, 8]], i % 2 ? CREME : ROT); } c.restore(); kreis(c, mx, my, 40 * fl, CREME); }
    // Rotgardisten am Ufer, Redner auf dem Block
    rund(c, 70, 385, 96, 60, 0, ROT);
    figur(c, 118, 387, 130, { silhouette: TINTE, gewand: 'mantel', kopf: null, glatze: true, arme: 'zeigt', bart: TINTE, bartKurz: true });
    for (let i = 0; i < 6; i++) figur(c, 215 + i * 40, 446 + (i % 2) * 4, 100, { silhouette: TINTE, gewand: 'mantel', kopf: 'schirmmuetze', arme: 'vor', hand: gewehr });
    linie(c, [[330, 440], [330, 330]], TINTE, 4); vieleck(c, [[330, 330], [420, 318 + Math.sin(t * 3) * 4], [420, 372 + Math.sin(t * 3) * 4], [330, 384]], ROT);
    text(c, '1917', 560, 70, 120, TINTE, 0, { schatten: ROT });
    finish(c, t);
}

// ---------- Nacht im Oktober: der „Sturm“ war klein ----------
function zimniy(c, t) {
    const f = t / 16;
    kamera(c, { x: lerp(512, 540, f), y: lerp(288, 260, f), zoom: lerp(1, 1.12, f) }, (c) => {
        c.drawImage(ebene(E('palast'), (e) => {
            e.fillStyle = '#1a1712'; e.fillRect(-60, -60, B + 120, H + 120);
            // Palastfassade: Creme-Band mit Fensterreihen, Dachbalustrade
            e.fillStyle = CREME; e.fillRect(-40, 170, B + 80, 170);
            e.fillStyle = TINTE; for (let r = 0; r < 3; r++) for (let i = 0; i < 28; i++) e.fillRect(-30 + i * 38, 188 + r * 48, 18, 34);
            e.fillStyle = CREME; for (let i = 0; i < 60; i++) { e.fillRect(-40 + i * 18, 150, 8, 20); }
            for (let i = 0; i < 14; i++) vieleck(e, [[-40 + i * 76, 150], [-40 + i * 76 + 10, 128], [-40 + i * 76 + 20, 150]], CREME);
            e.fillStyle = TINTE; e.beginPath(); e.roundRect(470, 252, 84, 88, [42, 42, 0, 0]); e.fill();
            e.fillStyle = '#2b261d'; e.fillRect(-40, 340, B + 80, 300);
            // Alexandersäule
            e.fillStyle = CREME; e.fillRect(180, 60, 26, 280); e.fillRect(168, 330, 50, 14); e.fillRect(172, 54, 38, 10); kreis(e, 193, 46, 10, CREME);
            // Stern- und Mondstaub
            const z = zufall(4); for (let i = 0; i < 70; i++) { e.fillStyle = 'rgba(236,224,196,.5)'; e.fillRect(z(0, B), z(0, 120), 2, 2); }
        }), 0, 0);
        // rot beleuchtete Fenster flackern
        [[-30 + 5 * 38, 236], [-30 + 14 * 38, 188], [-30 + 21 * 38, 236], [-30 + 9 * 38, 188]].forEach(([x, y], i) => { c.fillStyle = Math.sin(t * 9 + i * 2) > -0.4 ? ROT : DUNKELROT; c.fillRect(x, y, 18, 34); });
        // Suchscheinwerfer streicht über die Fassade
        c.save(); c.globalAlpha = 0.32; const sx = lerp(100, 900, 0.5 + 0.5 * Math.sin(t * 0.5)); vieleck(c, [[-20, 576], [sx - 70, 160], [sx + 70, 160]], CREME); c.restore();
        // Die Legende: ein riesiger roter Keil – blasst vor unseren Augen
        const g = 1 - weich(2.5, 6.5, t);
        if (g > 0) { c.save(); c.globalAlpha = 0.85 * g; vieleck(c, [[-20, 590], [500, 330], [-20, 420]], ROT); for (let i = 0; i < 7; i++) linie(c, [[40 + i * 20, 580 - i * 10], [480 - i * 4, 340]], CREME, 1.5); c.restore(); }
        // Die Wirklichkeit: wenige kleine Gestalten laufen zum Tor
        for (let i = 0; i < 14; i++) {
            const u = rampe(0.5 + i * 0.35, 9 + i * 0.35, t), x = lerp(120 + (i % 5) * 40, 500 + (i % 3) * 16, u), y = 395 + (i % 4) * 14 + Math.sin(u * 40) * 1.5;
            figur(c, x, y, 30, { silhouette: CREME, gang: u * 70, gewand: 'mantel', kopf: i % 3 ? 'schiebermuetze' : null, arme: 'vor', hand: i % 2 ? gewehr2 : undefined });
        }
        figur(c, lerp(200, 520, rampe(3, 11, t)), 430, 34, { silhouette: ROT, gang: t * 6, arme: 'hoch', gewand: 'mantel' });
        // wenige Schüsse: kurze rote Blitze
        [3.4, 5.8, 8.2].forEach((ts, i) => { const a = 1 - rampe(ts, ts + 0.25, t); if (t >= ts && a > 0) { kreis(c, 470 + i * 50, 332, 11 * a, ROT); linie(c, [[470 + i * 50, 332], [452 + i * 50, 320]], CREME, 2); } });
    });
    text(c, '1917', 800, 66, 74, CREME, -0.06, { schatten: ROT });
    finish(c, t, null, 0.09);
}
function gewehr2(c) { linie(c, [[0, 0.2], [0.04, -0.9]], CREME, 0.05); }

// ---------- 1918: sieben Kerzen ----------
function semya(c, t) {
    c.fillStyle = '#100e0b'; c.fillRect(0, 0, B, H);
    // Kellerfenster
    c.save(); c.translate(512, 120); c.strokeStyle = CREME; c.lineWidth = 4; c.beginPath(); c.roundRect(-84, -50, 168, 116, [84, 84, 0, 0]); c.stroke();
    c.lineWidth = 2; for (let i = -2; i <= 2; i++) { c.beginPath(); c.moveTo(i * 28, -46); c.lineTo(i * 28, 66); c.stroke(); } c.restore();
    const hoehen = [200, 190, 170, 165, 160, 150, 120], aus = [4.4, 5.5, 6.5, 7.5, 8.5, 9.5, 10.8];
    hoehen.forEach((hh, i) => {
        const x = 210 + i * 100, y0 = 440, top = y0 - hh, brennt = t < aus[i], f = Math.max(0, t - aus[i]);
        if (brennt) { schein(c, x, top - 20, 150, ROT, 0.45 + 0.05 * Math.sin(t * 9 + i)); }
        c.fillStyle = CREME; c.fillRect(x - 17, top, 34, hh);
        c.fillStyle = 'rgba(0,0,0,.15)'; c.fillRect(x + 4, top, 13, hh);
        c.fillStyle = TINTE; c.fillRect(x - 1, top - 8, 2, 8);
        if (brennt) {
            const w = Math.sin(t * 11 + i * 2) * 3, fh = 40 + Math.sin(t * 7 + i) * 4;
            vieleck(c, [[x - 10, top - 4], [x + w, top - fh], [x + 10, top - 4]], ROT); vieleck(c, [[x - 5, top - 4], [x + w * 0.6, top - fh * 0.6], [x + 5, top - 4]], CREME);
        } else if (f < 3) {
            c.save(); c.globalAlpha = 0.8 * (1 - f / 3); c.beginPath(); for (let k = 0; k <= 30; k++) { const u = k / 30; c.lineTo(x + Math.sin(u * 9 + f * 3) * 8 * u, top - 6 - u * 130 * (0.4 + f * 0.25)); } c.strokeStyle = CREME; c.lineWidth = 2.4; c.stroke(); c.restore();
        }
    });
    // eine rote Schräge schiebt sich zum Schluss durch das Dunkel
    const d = weich(11.5, 14.5, t); if (d > 0) { c.save(); c.globalAlpha = 0.9; vieleck(c, [[-10, 470], [lerp(-10, 1040, d), 470 - d * 360], [lerp(-10, 1040, d), 470 - d * 360 + 8], [-10, 478]], ROT); c.restore(); }
    text(c, '1918', 60, 74, 56, CREME, 0, { schatten: DUNKELROT });
    finish(c, t, null, 0.08);
}

export default {
    id: 'revolyutsiya',
    plakat: { szene: 'aurora', t: 4 },
    szenen: { krovavoe, krieg, fevral, aurora, zimniy, semya },
};
