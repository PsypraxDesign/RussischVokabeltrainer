// «Инспе́ктор Ло́мов» – Mini-Krimi, 21:15. Stil: Film noir, Graublau mit EINEM Farbakzent (Kirschrot: Kirsche und Sahne),
// Jalousien-Schatten, Regen, hartes Licht, Filmkorn. Figuren: figuren.js (Halbfiguren, harte Schatten).
import * as P from './pinsel.js';
import { darsteller, hand } from './figuren.js';

const { B, H, klemm, lerp, weich, misch, dunkler, heller, mitAlpha, verlauf, schein, kreis, linie, vieleck, ebene, rund } = P;
const PI2 = Math.PI * 2;
const ROT = '#e0344a';                       // der einzige Farbakzent
const HAUT = '#cdd4de', LIPPE = '#707988', AUGE = '#3a4254', LICHT = { x: -0.55, art: 'hart', farbe: '#1c2540', staerke: 0.34 };

// ---------------- Rollen ----------------
const BASIS = { haut: HAUT, lippen: LIPPE, augen: AUGE, licht: LICHT, wange: 0 };
const LOMOW = { ...BASIS, frisur: 'kurz', haar: '#1d212b', hut: 'hut', hutFarbe: '#2a303d', hutFarbe2: '#59616f', kleidung: 'trench', farbe: '#4a5364', schnurr: '#1a1d26', saat: 2.2, alter: 0.5 };
const BORIS = { ...BASIS, frisur: 'glatze', haar: '#2a2f3b', brille: '#1a1d26', kleidung: 'anzug', farbe: '#555d6d', farbe2: '#2a303d', breit: 2.2, saat: 5.3, alter: 0.4 };
const WERA = { ...BASIS, frau: true, frisur: 'lang', haar: '#69738a', kleidung: 'pulli', farbe: '#7a8396', lippen: '#5a6272', saat: 7.7 };
const MISCHA = { ...BASIS, frisur: 'wuschel', haar: '#232834', kleidung: 'pulli', farbe: '#7a8394', breit: 1.5, saat: 9.4, wange: 0.3 };
const TAMARA = { ...BASIS, frau: true, frisur: 'dutt', haar: '#5a6379', brille: '#2a303d', kleidung: 'kleid', farbe: '#7d8798', alter: 0.8, saat: 3.6, licht: { x: -0.3, art: 'weich' } };
const sid = (s, v) => (s && s.id) || v;
const ziel = (x, y, r, px, py) => [(px - x) / r, (py - y) / r];

// ---------------- Stimmung ----------------
// Jalousie-Streifen und Vignette werden einmal auf Zwischenleinwände gemalt und dann nur kopiert
function jalousie(c, t, a = 0.3, versatz = 0) {
    const e = ebene(`detektiv-jal-${a}`, (k) => {
        k.fillStyle = `rgba(4,7,16,${a})`;
        for (let i = -3; i < 16; i++) { const x = i * 84 + 120; k.beginPath(); k.moveTo(x, -10); k.lineTo(x + 46, -10); k.lineTo(x + 46 - 190, H + 10); k.lineTo(x - 190, H + 10); k.closePath(); k.fill(); }
    }, B + 240, H);
    c.drawImage(e, Math.round(Math.sin(t * 0.25) * 6 + versatz - 120 + 84 * 0), 0);
}
function noir(c, t, v = 0.75) {
    c.drawImage(ebene(`detektiv-vig-${v}`, (k) => P.vignette(k, v, '#02040a')), 0, 0);
    P.korn(c, t, 0.09);          // Korn: eine 256er-Kachel, nur kopiert
}
function tafelLampe(c, x, y, t) {
    schein(c, x + 50, y + 90, 360, '#e9eef8', 0.5);
    linie(c, [[x, y + 130], [x + 20, y + 60], [x + 80, y + 10]], '#15181f', 6); linie(c, [[x - 40, y + 140], [x + 40, y + 140]], '#15181f', 10);
    c.beginPath(); c.moveTo(x + 60, y - 6); c.lineTo(x + 130, y + 40); c.lineTo(x + 70, y + 40); c.closePath(); c.fillStyle = '#242a36'; c.fill();
    void t;
}
function telefonBild(c, x, y) {
    c.fillStyle = '#10131a'; c.beginPath(); c.ellipse(x, y, 60, 18, 0, 0, PI2); c.fill();
    linie(c, [[x, y - 4], [x, y - 70]], '#10131a', 10); rund(c, x - 22, y - 96, 44, 30, 8, '#10131a'); kreis(c, x, y - 4, 24, '#1c212b', 10);
    linie(c, [[x - 16, y - 90], [x + 16, y - 90]], '#2a303d', 3);
}

// ---------------- Titel / Schluss ----------------
function titel(c, t) {
    c.fillStyle = '#0a0d14'; c.fillRect(0, 0, B, H);
    const g = c.createRadialGradient(512, 100, 20, 512, 300, 640); g.addColorStop(0, '#46506a'); g.addColorStop(1, '#05070c'); c.fillStyle = g; c.fillRect(0, 0, B, H);
    c.save(); c.globalAlpha = 0.5; jalousie(c, t * 0.5, 0.9, -30); c.restore();
    // Lupe mit rotem Punkt
    const a = weich(0, 1, t); c.save(); c.globalAlpha = a; c.translate(512, 160); c.rotate(-0.5);
    c.lineWidth = 12; c.strokeStyle = '#cfd6e2'; c.beginPath(); c.arc(0, 0, 64, 0, PI2); c.stroke(); linie(c, [[0, 64], [0, 160]], '#cfd6e2', 20);
    c.fillStyle = 'rgba(200,215,240,.12)'; c.beginPath(); c.arc(0, 0, 58, 0, PI2); c.fill(); kreis(c, 8, 4, 18, ROT); kreis(c, 3, -1, 5, '#ff9aa8'); linie(c, [[8, -12], [20, -50]], '#cfd6e2', 3);
    c.restore();
    c.save(); c.globalAlpha = weich(0.5, 1.4, t); P.schrift(c, 'ИНСПЕКТОР ЛОМОВ', 512, 345, 70, '#eef2f8', { font: '"Playfair Display"', dick: 800, sperr: 6 }); c.restore();
    const n = Math.floor(klemm((t - 1.1) / 1.2) * 14); c.save(); c.globalAlpha = 0.95; P.schrift(c, 'Кто съел торт?'.slice(0, n) + (Math.floor(t * 3) % 2 ? '_' : ''), 512, 420, 34, '#9aa6bb', { font: '"PT Serif"', dick: 400, sperr: 3 }); c.restore();
    noir(c, t, 0.85);
}
function schluss(c, t) {
    c.fillStyle = '#05070c'; c.fillRect(0, 0, B, H);
    const a = Math.min(1, t / 0.7); c.save(); c.globalAlpha = a; kreis(c, 512, 215, 34, ROT); kreis(c, 504, 208, 9, '#ff9aa8'); linie(c, [[520, 190], [545, 150], [575, 142]], '#cfd6e2', 4);
    P.schrift(c, 'КОНЕЦ', 512, 340, 64, '#cfd6e2', { font: '"Playfair Display"', dick: 800, sperr: 10 }); c.restore(); noir(c, t);
}

// ---------------- Büro: nachts, Regen, Telefon ----------------
function bueroBg(c) {
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#33405c'], [1, '#161c2c']]); c.fillRect(0, 0, B, H);
    c.fillStyle = '#222b40'; for (let x = 0; x < B; x += 70) c.fillRect(x, 0, 3, 420);
    // Fenster
    c.fillStyle = '#05080f'; c.fillRect(60, 50, 270, 270);
    c.fillStyle = '#2a3348'; for (let i = 0; i < 14; i++) c.fillRect(70 + (i * 61) % 250, 190 + (i * 37) % 120, 8, 12);
    c.fillStyle = '#4a556e'; for (let i = 0; i < 9; i++) c.fillRect(84 + i * 28, 120 + ((i * 47) % 140), 16, 140);
    c.strokeStyle = '#0a0d14'; c.lineWidth = 12; c.strokeRect(60, 50, 270, 270); c.beginPath(); c.moveTo(195, 50); c.lineTo(195, 320); c.moveTo(60, 185); c.lineTo(330, 185); c.stroke();
    // Wanduhr 3:10
    kreis(c, 440, 110, 40, '#0a0d14'); kreis(c, 440, 110, 35, '#c7cedb'); [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].forEach((i) => { const a = i * Math.PI / 6; linie(c, [[440 + Math.cos(a) * 30, 110 + Math.sin(a) * 30], [440 + Math.cos(a) * 34, 110 + Math.sin(a) * 34]], '#222', 2); });
    linie(c, [[440, 110], [440 + 20, 110 - 3]], '#111', 4); linie(c, [[440, 110], [440 - 8, 110 - 24]], '#111', 3);
    // Schreibtisch
    c.fillStyle = '#242d40'; c.fillRect(0, 405, B, H - 405); c.fillStyle = '#4a556e'; c.fillRect(0, 405, B, 8);
    // Aktenschrank rechts
    c.fillStyle = '#2d374c'; c.fillRect(900, 120, 124, 290); for (let i = 0; i < 4; i++) { c.fillStyle = '#2b3446'; c.fillRect(910, 130 + i * 70, 104, 60); c.fillStyle = '#7e889c'; c.fillRect(950, 152 + i * 70, 24, 6); }
}
function buero(c, t, s) {
    const id = sid(s, 'telefon');
    P.kamera(c, { x: 512, y: 288, zoom: 1 + 0.012 * Math.min(t, 20) }, (c) => {
        c.drawImage(ebene('detektiv-buero', bueroBg), 0, 0);
        c.save(); c.beginPath(); c.rect(60, 50, 270, 270); c.clip(); P.regen(c, t, { n: 160, saat: 4, farbe: 'rgba(190,205,225,.5)' }); c.restore();
        tafelLampe(c, 560, 262, t);
        const hx = 640, hy = 252, r = 96;
        const sprechen = id === 'torta';
        darsteller(c, t, s, 'Ломов', LOMOW, hx, hy, r, { mimik: sprechen ? 'ernst' : 'ernst', dreh: -0.12, blick: [-0.2, 0.2], arme: { r: [1.45, 0.45, 'faust', 0.3, 'aussen'], l: [-1.7, 7, 'offen', 0] },
            vorn: (k) => { k.save(); k.translate(1.05, 0.1); k.rotate(0.12); rund(k, -0.2, -0.7, 0.4, 1.9, 0.18, '#0a0c12'); rund(k, -0.34, -0.74, 0.62, 0.34, 0.14, '#12151d'); rund(k, -0.34, 0.8, 0.62, 0.34, 0.14, '#12151d'); k.restore(); } });
        telefonBild(c, 430, 420);
        const wx = 640 + 108, wy = 258; c.beginPath(); c.moveTo(430, 340); c.bezierCurveTo(430, 470, wx + 10, 470, wx + 10, wy + 90); c.strokeStyle = '#0c0e14'; c.lineWidth = 4; c.stroke();
        // Stimme aus dem Hörer: Wellen
        if (sprechen) for (let i = 0; i < 3; i++) { const a = (t * 1.2 + i / 3) % 1; c.beginPath(); c.arc(wx + 18, wy - 10, 22 + a * 60, -0.9, 0.9); c.strokeStyle = `rgba(210,222,240,${0.7 * (1 - a)})`; c.lineWidth = 3; c.stroke(); }
        jalousie(c, t, 0.14);
        schein(c, 640, 240, 330, '#dfe6f5', 0.32);
        noir(c, t, 0.5);
    });
}

// ---------------- Küche: Tatort ----------------
function kuecheBg(c) {
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#262e3f'], [1, '#10141d']]); c.fillRect(0, 0, B, H);
    c.fillStyle = '#313a4d'; for (let y = 0; y < 330; y += 46) for (let x = (y / 46 % 2) * 23; x < B; x += 46) { c.fillRect(x + 1, y + 1, 44, 44); }
    c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(0, 0, B, 330);
    c.fillStyle = '#c4ccd9'; c.fillRect(30, 60, 150, 340); c.fillStyle = '#9aa4b6'; c.fillRect(30, 60, 150, 6); c.fillRect(30, 200, 150, 5); c.fillStyle = '#6a7488'; c.fillRect(160, 100, 6, 70); c.fillRect(160, 240, 6, 90);
    c.fillStyle = '#05080f'; c.fillRect(760, 70, 200, 200); c.strokeStyle = '#0a0d14'; c.lineWidth = 10; c.strokeRect(760, 70, 200, 200);
    c.fillStyle = '#10141d'; c.fillRect(0, 400, B, H - 400);
}
function kueche(c, t, s) {
    P.kamera(c, { x: 512, y: 288, zoom: 1 + 0.015 * Math.min(t, 18) }, (c) => {
        c.drawImage(ebene('detektiv-kueche', kuecheBg), 0, 0);
        c.save(); c.beginPath(); c.rect(760, 70, 200, 200); c.clip(); P.regen(c, t, { n: 70, saat: 8 }); c.restore();
        // Tisch
        c.fillStyle = '#2a3243'; c.beginPath(); c.moveTo(220, 400); c.lineTo(900, 400); c.lineTo(980, 470); c.lineTo(150, 470); c.closePath(); c.fill();
        c.fillStyle = '#394358'; c.beginPath(); c.moveTo(150, 470); c.lineTo(980, 470); c.lineTo(980, H); c.lineTo(150, H); c.closePath(); c.fill();
        // Teller, leer, mit Kirsche und Krümeln
        c.fillStyle = '#10131a'; c.beginPath(); c.ellipse(500, 438, 150, 22, 0, 0, PI2); c.fill();
        c.fillStyle = '#e4e9f2'; c.beginPath(); c.ellipse(500, 430, 150, 24, 0, 0, PI2); c.fill(); c.fillStyle = '#c3cad8'; c.beginPath(); c.ellipse(500, 432, 112, 15, 0, 0, PI2); c.fill();
        const z = P.zufall(3); c.fillStyle = '#8b94a6'; for (let i = 0; i < 26; i++) c.fillRect(380 + z(0, 240), 426 + z(-4, 10), z(2, 5), z(2, 4));
        c.fillStyle = '#7d869a'; for (let i = 0; i < 18; i++) c.fillRect(640 + i * 14 + z(-4, 4), 440 + i * 1.5 + z(-3, 5), z(2, 4), z(2, 3));
        schein(c, 520, 420, 90, ROT, 0.55 + 0.1 * Math.sin(t * 2));
        kreis(c, 520, 422, 16, ROT); kreis(c, 514, 416, 5, '#ff9aa8'); linie(c, [[522, 410], [534, 392], [548, 388]], '#6d7788', 3);
        // Lupe über den Krümeln
        const lx = 640 + Math.sin(t * 0.5) * 40, ly = 360;
        c.save(); linie(c, [[lx + 40, ly + 40], [lx + 110, ly + 130]], '#0d1018', 14); c.beginPath(); c.arc(lx, ly, 58, 0, PI2); c.fillStyle = 'rgba(200,215,240,.16)'; c.fill(); c.lineWidth = 9; c.strokeStyle = '#d3dae6'; c.stroke();
        c.beginPath(); c.arc(lx - 18, ly - 20, 16, 3.3, 4.6); c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 4; c.stroke(); c.restore();
        // Inspektor rechts, Lupe in der Hand
        darsteller(c, t, s, 'Ломов', LOMOW, 840, 250, 92, { mimik: 'skeptisch', dreh: -0.5, blick: [-0.8, 0.5], arme: { r: ziel(840, 250, 92, 750, 470).concat(['faust', 0.2]), l: [-1.7, 7, 'offen', 0] } });
        jalousie(c, t, 0.3, 60);
        noir(c, t);
    });
}

// ---------------- Verhör ----------------
function lomowSchatten(c, dx) {         // Lomow als schwarzer Scherenschnitt im Vordergrund
    c.save(); c.translate(dx, 0); c.fillStyle = '#05070c'; c.beginPath(); c.moveTo(-20, H); c.lineTo(-20, 240); c.bezierCurveTo(60, 150, 200, 170, 250, 300); c.lineTo(300, H); c.fill();
    c.beginPath(); c.ellipse(135, 168, 120, 22, -0.1, 0, PI2); c.fill(); c.beginPath(); c.moveTo(50, 168); c.bezierCurveTo(60, 90, 210, 90, 220, 168); c.fill(); c.restore();
}
function verhoerBg(c) {
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#1c2230'], [1, '#0a0d14']]); c.fillRect(0, 0, B, H);
    // Größenlinien an der Wand
    c.fillStyle = '#c9d0dc'; c.globalAlpha = 0.22; c.fillRect(0, 60, B, 330); c.globalAlpha = 1;
    for (let i = 0; i < 12; i++) { const y = 80 + i * 26; c.fillStyle = 'rgba(10,14,22,.8)'; c.fillRect(0, y, B, 2); if (i % 2 === 0) c.fillRect(0, y, 60, 4); }
    c.fillStyle = '#0b0e15'; c.fillRect(0, 395, B, H - 395);
}
function verhoer(c, t, s) {
    const id = sid(s, 'vopros'), z = 1 + 0.015 * Math.min(t, 22), lampe = Math.sin(t * 1.3) * 22;
    P.kamera(c, { x: 512, y: 288, zoom: z }, (c) => {
        c.drawImage(ebene('detektiv-verhoer', verhoerBg), 0, 0);
        if (id === 'vopros') {
            // Gegenüberstellung: drei Verdächtige vor der Messlatte, Ломов im Vordergrund als Schatten
            const rolle = [[BORIS, 'Борис', 200, 'angst'], [WERA, 'Вера', 512, 'ernst'], [MISCHA, 'Миша', 824, 'skeptisch']];
            rolle.forEach(([b, n, x, m], i) => darsteller(c, t, s, n, b, x, 258 + (i === 2 ? 28 : 0), i === 2 ? 66 : 74, { mimik: m, dreh: (1 - i) * 0.12, blick: [-0.8, 0.1], licht: { x: -0.3, art: 'hart', farbe: '#070b16' }, arme: { l: [-1.7, 7, 'offen', 0], r: [1.7, 7, 'offen', 0] } }));
            schein(c, 512, 120, 520, '#e6ecf8', 0.4);
            lomowSchatten(c, -90);
        } else {
            const t_ = { boris: [BORIS, 'Борис', 'ernst', 'zornig', 0.8], vera: [WERA, 'Вера', 'ernst', 'froh', 1], misha: [MISCHA, 'Миша', 'skeptisch', 'erstaunt', 1.1] }[id] || [BORIS, 'Борис', 'ernst'];
            const [b, n, m] = t_;
            // Verhörlampe von oben
            c.save(); c.globalCompositeOperation = 'lighter'; vieleck(c, [[512 + lampe * 0.6 - 30, 40], [512 + lampe * 0.6 + 30, 40], [740, 470], [284, 470]], 'rgba(230,236,250,.1)'); c.restore();
            linie(c, [[512 + lampe * 0.6, 0], [512 + lampe * 0.6, 40]], '#05070c', 3); kreis(c, 512 + lampe * 0.6, 48, 17, '#f4f7fd'); schein(c, 512 + lampe * 0.6, 48, 250, '#f4f7fd', 0.6);
            const sp = s && s.wer && s.wer.ru.replace(/\u0301/g, '') === n;
            darsteller(c, t, s, n, b, 512 + lampe * 0.1, 232, id === 'misha' ? 124 : 118, { mimik: sp ? m : 'ernst', dreh: -0.12, blick: [-0.6, 0.2], neigung: 0.02, licht: { x: 0.1, art: 'hart', farbe: '#070b16' },
                arme: { l: [-1.7, 7, 'offen', 0], r: [1.7, 7, 'offen', 0] } });
            lomowSchatten(c, 0);
        }
        c.save(); c.globalAlpha = 0.5; jalousie(c, t, 0.0); c.restore();
        noir(c, t, 0.85);
    });
}

// ---------------- Auflösung: Notizbrett mit Alibis ----------------
function foto(c, x, y, w, h, kind, a = 1) {
    c.save(); c.translate(x, y); c.rotate(kind === 'b' ? -0.03 : kind === 'v' ? 0.02 : -0.01);
    c.fillStyle = '#d9dfe9'; c.fillRect(-w / 2, -h / 2, w, h); c.fillStyle = '#6d7688'; c.fillRect(-w / 2 + 6, -h / 2 + 6, w - 12, h - 28);
    c.fillStyle = '#9aa4b6'; c.beginPath(); c.arc(0, -h / 2 + 52, 24, 0, PI2); c.fill(); c.fillRect(-34, -h / 2 + 76, 68, 40);
    c.fillStyle = '#10141c'; c.font = '700 15px "PT Serif"'; c.textAlign = 'center'; c.fillText(kind === 'b' ? 'Борис' : kind === 'v' ? 'Вера' : 'Миша', 0, h / 2 - 8);
    kreis(c, 0, -h / 2 - 2, 5, '#10141c');
    if (a > 0) { c.globalAlpha = a; c.strokeStyle = '#f4f7fd'; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.moveTo(-w / 2 + 10, -h / 2 + 10); c.lineTo(-w / 2 + 10 + (w - 20) * Math.min(1, a * 2), -h / 2 + 10 + (h - 40) * Math.min(1, a * 2)); if (a > 0.5) { c.moveTo(w / 2 - 10, -h / 2 + 10); c.lineTo(w / 2 - 10 - (w - 20) * Math.min(1, (a - 0.5) * 2), -h / 2 + 10 + (h - 40) * Math.min(1, (a - 0.5) * 2)); } c.stroke(); }
    c.restore();
}
function aufloesung(c, t, s) {
    const id = sid(s, 'proverka');
    P.kamera(c, { x: 512, y: 288, zoom: 1 + 0.015 * Math.min(t, 18) }, (c) => {
        c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#33405c'], [1, '#141a2a']]); c.fillRect(0, 0, B, H);
        // Brett mit drei Fotos, durchgestrichen
        c.fillStyle = '#4a5674'; c.fillRect(40, 50, 450, 330); c.strokeStyle = '#0a0d14'; c.lineWidth = 8; c.strokeRect(40, 50, 450, 330);
        const kreuz = (i) => (id === 'proverka' ? klemm((t - 1.4 - i * 1.3) / 1.2) : 1);
        foto(c, 130, 190, 112, 150, 'b', kreuz(0)); foto(c, 265, 200, 112, 150, 'v', kreuz(1)); foto(c, 400, 190, 112, 150, 'm', kreuz(2));
        c.strokeStyle = '#9aa4b6'; c.lineWidth = 3; c.setLineDash([8, 6]); c.beginPath(); c.moveTo(130, 114); c.lineTo(265, 124); c.lineTo(400, 114); c.stroke(); c.setLineDash([]);
        // Lomow groß rechts, Lampe
        tafelLampe(c, 640, 300, t);
        const lm = id === 'kto' ? { mimik: 'erstaunt', blick: [0, 0.3] } : { mimik: 'ernst', blick: [-0.6, 0.2] };
        darsteller(c, t, s, 'Ломов', LOMOW, 770, 255, 110, { ...lm, dreh: id === 'kto' ? 0 : -0.3, arme: id === 'kto' ? { r: [0.4, 1.9, 'zeigt', -0.2], l: [-1.7, 7, 'offen', 0] } : { r: ziel(770, 255, 110, 640, 480).concat(['faust', 0]), l: [-1.7, 7, 'offen', 0] } });
        jalousie(c, t, 0.12, -80);
        schein(c, 770, 250, 280, '#dfe6f5', 0.3);
        noir(c, t, 0.5);
    });
}

// ---------------- Spiegel: die Auflösung ----------------
function spiegel(c, t, s) {
    const z = 1 + 0.03 * Math.min(t, 12), blink = t > 3.5 ? 1 : 0;
    P.kamera(c, { x: 512, y: 288, zoom: z }, (c) => {
        c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#222a3a'], [1, '#0a0d14']]); c.fillRect(0, 0, B, H);
        c.fillStyle = '#313a4d'; for (let y = 0; y < 450; y += 50) for (let x = (y / 50 % 2) * 25; x < B; x += 50) c.fillRect(x + 1, y + 1, 48, 48);
        c.fillStyle = 'rgba(0,0,0,.4)'; c.fillRect(0, 0, B, H);
        // Spiegel mit Rahmen, Spiegelbild
        c.fillStyle = '#0a0d14'; c.beginPath(); c.roundRect(300, 30, 424, 420, 36); c.fill();
        c.save(); c.beginPath(); c.roundRect(314, 44, 396, 392, 26); c.clip();
        c.fillStyle = verlauf(c, 0, 44, 0, 436, [[0, '#46526a'], [1, '#232b3b']]); c.fillRect(314, 44, 396, 392);
        const sp = s && s.wer;
        darsteller(c, t, s, 'Ломов', { ...LOMOW, schnurr: '#1a1d26' }, 512, 256, 110, { mimik: blink ? 'erstaunt' : 'ernst', dreh: 0, blick: [0, 0.3], licht: { x: -0.4, art: 'weich' }, arme: { l: [-1.7, 7, 'offen', 0], r: [1.7, 7, 'offen', 0] },
            vorn: (k) => { const a = weich(1, 2.4, t); k.globalAlpha = a; [[-0.38, 0.6, 0.12], [-0.12, 0.7, 0.09], [0.3, 0.7, 0.13], [0.52, 0.62, 0.09]].forEach(([x, y, r]) => { kreis(k, x, y, r, '#f6f1f3'); kreis(k, x - r * 0.3, y - r * 0.3, r * 0.4, '#ffffff'); });
                kreis(k, 0.1, 0.8, 0.16, ROT); kreis(k, 0.05, 0.75, 0.05, '#ff9aa8'); linie(k, [[0.12, 0.66], [0.2, 0.5], [0.3, 0.46]], '#9aa4b6', 0.03); k.globalAlpha = 1; } });
        c.fillStyle = 'rgba(210,225,250,.1)'; vieleck(c, [[330, 44], [450, 44], [350, 436], [314, 436]], 'rgba(220,232,255,.07)');
        c.restore();
        linie(c, [[330, 60], [450, 60]], 'rgba(255,255,255,.2)', 5);
        if (sp) { /* Sprecher: nur zur Mundbewegung im Spiegel */ }
        jalousie(c, t, 0.22, 20);
        schein(c, 512, 250, 260, ROT, 0.07 * weich(1, 2.4, t));
        noir(c, t, 0.9);
    });
}

// ---------------- Finale: zweiter Kuchen ----------------
function finale(c, t, s) {
    P.kamera(c, { x: 512, y: 288, zoom: 1 + 0.014 * Math.min(t, 18) }, (c) => {
        c.drawImage(ebene('detektiv-kueche', kuecheBg), 0, 0);
        c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(38,46,66,1)'; c.fillRect(0, 0, B, H); c.restore();
        c.fillStyle = '#2a3243'; c.beginPath(); c.moveTo(120, 410); c.lineTo(960, 410); c.lineTo(1024, 480); c.lineTo(60, 480); c.closePath(); c.fill(); c.fillStyle = '#394358'; c.fillRect(60, 480, 964, H - 480);
        // neuer Kuchen mit Kerzen und Kirsche
        c.fillStyle = '#10131a'; c.beginPath(); c.ellipse(512, 450, 170, 26, 0, 0, PI2); c.fill();
        const kuchen = (x, y, w) => { c.fillStyle = '#9ea7b8'; c.fillRect(x - w, y - 56, w * 2, 56); c.fillStyle = '#e4e9f2'; c.beginPath(); c.ellipse(x, y - 56, w, 20, 0, 0, PI2); c.fill(); c.fillStyle = '#b8c0cf'; c.fillRect(x - w, y - 30, w * 2, 6);
            for (let i = 0; i < 5; i++) { const cx = x - w * 0.7 + i * w * 0.35; c.fillStyle = '#cfd6e2'; c.fillRect(cx - 3, y - 98, 6, 40); P.feuer(c, cx, y - 98, 15, t, i); }
            schein(c, x, y - 90, 200, '#f4f7fd', 0.4); kreis(c, x, y - 66, 17, ROT); kreis(c, x - 5, y - 71, 5, '#ff9aa8'); schein(c, x, y - 66, 80, ROT, 0.6); };
        kuchen(512, 440, 120);
        darsteller(c, t, s, 'Тамара', TAMARA, 190, 238, 90, { mimik: 'froh', dreh: 0.4, blick: [0.9, 0.2], arme: { l: [-1.7, 7, 'offen', 0], r: [2.5, 3.3, 'offen', 0.3] } });
        darsteller(c, t, s, 'Ломов', LOMOW, 830, 245, 92, { mimik: 'froh', dreh: -0.4, blick: [-0.9, 0.3], hut: 'hut', arme: { l: [-1.7, 7, 'offen', 0], r: [0.5, 3.4, 'offen', -0.3] } });
        schein(c, 190, 240, 260, '#dfe6f5', 0.3); schein(c, 830, 245, 260, '#dfe6f5', 0.3); jalousie(c, t, 0.1, 40); noir(c, t, 0.45);
    });
}

export default {
    id: 'detektiv',
    plakat: { szene: 'spiegel', t: 4 },
    titel,
    schluss,
    szenen: { buero, kueche, verhoer, aufloesung, spiegel, finale },
};
