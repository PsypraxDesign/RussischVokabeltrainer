// Film „Die Zeit der Wirren und der erste Romanow“ (1598–1613) – Stil: Lubok, der russische Volksbilderbogen:
// dicke Tuschkonturen, flache kräftige Farben, Ornamentrahmen, Papierton. Figuren = figur() mit Umriss (acht versetzte
// Silhouetten) und als Sprite zwischengespeichert, damit die Malzeit klein bleibt.
import { B, H, ebene, zufall, weich, rampe, lerp, klemm, misch, dunkler, heller, mitAlpha, verlauf, schein, figur, pferd, reiter, kamera, vieleck, linie, kreis, feuer, fahne, schrift } from './pinsel.js';

const TI = '#1e1511', PAPIER = '#efe0bd', ROT = '#c4372b', GOLD = '#e0a93a', BLAU = '#2f5d8a', GRUEN = '#4f8a5b', WEISS = '#f7f0df';
const O8 = [[1, 0], [-1, 0], [0, 1], [0, -1], [.7, .7], [-.7, .7], [.7, -.7], [-.7, -.7]];

// ---------- Lubok-Werkzeuge ----------
const kontur = (c, w = 3) => { c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = TI; c.lineWidth = w; c.stroke(); };
function pf(c, pts, fill, w = 3) { c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); c.fillStyle = fill; c.fill(); kontur(c, w); }
function rk(c, x, y, w, h, fill, lw = 3) { c.fillStyle = fill; c.fillRect(x, y, w, h); c.lineJoin = 'miter'; c.strokeStyle = TI; c.lineWidth = lw; c.strokeRect(x, y, w, h); }
function kreisL(c, x, y, r, fill, ry = r, lw = 3) { c.beginPath(); c.ellipse(x, y, r, ry, 0, 0, 6.2832); c.fillStyle = fill; c.fill(); kontur(c, lw); }
function wolke(c, x, y, s, fill = WEISS) {   // Umriss der Vereinigung: erst Tusche-Kreise, dann Füllkreise
    const k = [[0, 0, 26], [30, -10, 30], [62, 0, 26], [30, 8, 26], [-26, 6, 18], [86, 8, 18]];
    c.fillStyle = TI; k.forEach(([dx, dy, r]) => { c.beginPath(); c.arc(x + dx * s, y + dy * s, r * s + 3, 0, 6.2832); c.fill(); });
    c.fillStyle = fill; k.forEach(([dx, dy, r]) => { c.beginPath(); c.arc(x + dx * s, y + dy * s, r * s, 0, 6.2832); c.fill(); });
}
function zwiebel(c, x, y, r, fill = GOLD) {   // Zwiebelkuppel mit Kreuz, (x, y) Fuß
    const hh = r * 1.9;
    c.beginPath(); c.moveTo(x - r * .86, y); c.bezierCurveTo(x - r * 1.5, y - hh * .42, x - r * .55, y - hh * .66, x, y - hh);
    c.bezierCurveTo(x + r * .55, y - hh * .66, x + r * 1.5, y - hh * .42, x + r * .86, y); c.closePath(); c.fillStyle = fill; c.fill(); kontur(c, 3);
    c.beginPath(); c.moveTo(x - r * .3, y - hh * .38); c.quadraticCurveTo(x - r * .1, y - hh * .6, x, y - hh * .85); c.strokeStyle = 'rgba(255,255,255,.55)'; c.lineWidth = r * .16; c.stroke();
    linie(c, [[x, y - hh], [x, y - hh - r * 1.0]], TI, 3); linie(c, [[x - r * .3, y - hh - r * .65], [x + r * .3, y - hh - r * .65]], TI, 3); linie(c, [[x - r * .2, y - hh - r * .3], [x + r * .2, y - hh - r * .3]], TI, 3);
}
function zinnen(c, x1, x2, y, h, fill = ROT) {   // Mauer mit Zinnen und Ziegelstrichen
    rk(c, x1, y - h, x2 - x1, h, fill);
    for (let x = x1; x < x2 - 12; x += 26) { c.fillStyle = fill; c.fillRect(x + 2, y - h - 14, 18, 15); c.lineWidth = 3; c.strokeStyle = TI; c.strokeRect(x + 2, y - h - 14, 18, 15); }
    c.fillStyle = fill; c.fillRect(x1 + 2, y - h - 2, x2 - x1 - 4, 5);
    c.strokeStyle = 'rgba(30,21,17,.45)'; c.lineWidth = 1.6; c.beginPath();
    for (let j = 1; j < h / 14; j++) { c.moveTo(x1, y - h + j * 14); c.lineTo(x2, y - h + j * 14); for (let x = x1 + (j % 2) * 14; x < x2; x += 28) { c.moveTo(x, y - h + j * 14); c.lineTo(x, y - h + j * 14 + 14); } }
    c.stroke();
}
function turm(c, x, y, b, h, dach = GRUEN) {
    rk(c, x - b / 2, y - h, b, h, ROT);
    rk(c, x - b * .62, y - h - 14, b * 1.24, 16, ROT);
    pf(c, [[x - b * .62, y - h - 14], [x, y - h - 14 - b * 1.1], [x + b * .62, y - h - 14]], dach);
    rect2(c, x - 7, y - h * .72, 14, 26);
    kreisL(c, x, y - h - 14 - b * 1.1 - 4, 5, GOLD, 5, 2.5);
}
function rect2(c, x, y, w, h) { c.beginPath(); c.roundRect(x, y, w, h, [w / 2, w / 2, 0, 0]); c.fillStyle = '#2a2a38'; c.fill(); kontur(c, 2.5); }
function kirchlein(c, x, y, b) {   // weiße Kirche mit drei Kuppeln
    const h = b * .55; rk(c, x - b / 2, y - h, b, h, WEISS);
    [-.25, 0, .25].forEach(d => rect2(c, x + d * b - 6, y - h * .8, 12, h * .5));
    [-.3, .3].forEach(d => { rk(c, x + d * b - b * .08, y - h - b * .14, b * .16, b * .15, WEISS); zwiebel(c, x + d * b, y - h - b * .14, b * .1, d < 0 ? BLAU : GOLD); });
    rk(c, x - b * .12, y - h - b * .24, b * .24, b * .25, WEISS); zwiebel(c, x, y - h - b * .24, b * .15, GOLD);
}
function sonneL(c, x, y, r, t = 0, fill = GOLD) {
    for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8 + t * .05, q = i % 2 ? 1.5 : 1.85; linie(c, [[x + Math.cos(a) * r * 1.15, y + Math.sin(a) * r * 1.15], [x + Math.cos(a) * r * q, y + Math.sin(a) * r * q]], TI, 7); linie(c, [[x + Math.cos(a) * r * 1.15, y + Math.sin(a) * r * 1.15], [x + Math.cos(a) * r * q, y + Math.sin(a) * r * q]], fill, 3.2); }
    kreisL(c, x, y, r, fill, r, 4);
}
function huegelL(c, y, hub, saat, fill, versatz = 0) {
    const z = zufall(saat), p = z(0, 6), q = z(0, 6);
    c.beginPath(); c.moveTo(-10, H);
    for (let x = -10; x <= B + 10; x += 12) c.lineTo(x, y - hub * (.6 * Math.sin((x + versatz) / 150 + p) + .4 * Math.sin((x + versatz) / 61 + q)));
    c.lineTo(B + 10, H); c.closePath(); c.fillStyle = fill; c.fill(); kontur(c, 3.5);
}
function himmelL(c, farben, h = 330) { const n = farben.length; farben.forEach((f, i) => { c.fillStyle = f; c.fillRect(-500, i * h / n, B + 1200, h / n + 1); }); }
function papier(c) {
    c.drawImage(ebene('smuta-papier', (e) => {
        e.fillStyle = PAPIER; e.fillRect(0, 0, B, H); const z = zufall(5);
        for (let i = 0; i < 420; i++) { e.globalAlpha = z(.03, .1); e.fillStyle = z() < .5 ? '#a07b3c' : '#fff4d6'; e.fillRect(z(0, B), z(0, H), z(1, 34), z(.6, 1.6)); }
        for (let i = 0; i < 40; i++) { e.globalAlpha = z(.05, .12); e.fillStyle = '#7a5a2a'; e.beginPath(); e.arc(z(0, B), z(0, H), z(1, 5), 0, 6.3); e.fill(); }
        e.globalAlpha = 1;
    }), 0, 0);
}
const RAND = 34;
function rahmen(c) {
    c.drawImage(ebene('smuta-rahmen', (e) => {
        e.fillStyle = TI; e.fillRect(0, 0, B, H);
        e.clearRect(RAND, RAND, B - 2 * RAND, H - 2 * RAND - 6);
        e.fillStyle = ROT; e.fillRect(7, 7, B - 14, H - 14);
        e.clearRect(RAND, RAND, B - 2 * RAND, H - 2 * RAND - 6);
        e.fillStyle = PAPIER; e.fillRect(5, 5, B - 10, 3); e.fillRect(5, H - 8, B - 10, 3);
        e.globalCompositeOperation = 'source-over'; e.fillStyle = WEISS;
        for (let x = 20; x < B - 20; x += 22) { [11, H - 11].forEach(y => { e.beginPath(); e.moveTo(x, y - 7); e.lineTo(x + 7, y); e.lineTo(x, y + 7); e.lineTo(x - 7, y); e.closePath(); e.fill(); e.strokeStyle = TI; e.lineWidth = 1.5; e.stroke(); }); }
        for (let y = 20; y < H - 20; y += 22) { [11, B - 11].forEach(x => { e.beginPath(); e.moveTo(x, y - 7); e.lineTo(x + 7, y); e.lineTo(x, y + 7); e.lineTo(x - 7, y); e.closePath(); e.fill(); e.strokeStyle = TI; e.lineWidth = 1.5; e.stroke(); }); }
        e.strokeStyle = TI; e.lineWidth = 4; e.strokeRect(RAND - 1, RAND - 1, B - 2 * RAND + 2, H - 2 * RAND - 4); e.strokeRect(3, 3, B - 6, H - 6);
    }), 0, 0);
}
function lubok(c, fn) {    // Papier, Bild im Rahmenfenster, Ornamentrahmen
    papier(c); c.save(); c.beginPath(); c.rect(RAND, RAND, B - 2 * RAND, H - 2 * RAND); c.clip(); fn(c); c.restore(); rahmen(c);
}
// Mensch mit Tuschumriss, als Sprite zwischengespeichert; o wie bei figur (ohne Funktionen)
function mensch(c, x, y, h, o = {}, { wipp = 0, dy = 0, beuge = 0 } = {}) {
    const key = 'm' + JSON.stringify([Math.round(h), o]);
    const e = ebene('smuta-' + key, (g) => {
        const d = Math.max(1.7, h * .024);
        O8.forEach(([a, b]) => figur(g, h * .65 + a * d, h * 1.3 + b * d, h, { ...o, silhouette: TI }));
        figur(g, h * .65, h * 1.3, h, o);
    }, h * 1.3, h * 1.4);
    c.save(); c.translate(x, y + dy); if (beuge) { c.translate(0, -h * .5); c.rotate(beuge * (o.blick || 1)); c.translate(0, h * .5); } if (wipp) c.rotate(wipp); c.drawImage(e, -h * .65, -h * 1.3); c.restore();
}
function reiterL(c, x, y, h, o = {}, m = {}, phase = 0) {
    const fr = o.lauf === undefined ? -1 : Math.round(((o.lauf % 6.2832) + 6.2832) % 6.2832 / 6.2832 * 8) % 8;
    const key = 'r' + JSON.stringify([Math.round(h), { ...o, lauf: fr }, m]);
    const e = ebene('smuta-' + key, (g) => {
        const d = Math.max(1.8, h * .022), oo = fr < 0 ? o : { ...o, lauf: fr * 6.2832 / 8 };
        O8.forEach(([a, b]) => reiter(g, h * 1.1 + a * d, h * 1.9 + b * d, h, { ...oo, silhouette: TI }, { ...m, silhouette: TI }));
        reiter(g, h * 1.1, h * 1.9, h, oo, m);
    }, h * 2.2, h * 2.0);
    c.drawImage(e, x - h * 1.1, y - h * 1.9 + Math.sin(o.lauf || 0) * h * .02);
}
function pferdL(c, x, y, h, o = {}) {
    const fr = o.lauf === undefined ? -1 : Math.round(((o.lauf % 6.2832) + 6.2832) % 6.2832 / 6.2832 * 8) % 8;
    const key = 'p' + JSON.stringify([Math.round(h), { ...o, lauf: fr }]);
    const e = ebene('smuta-' + key, (g) => {
        const d = Math.max(1.8, h * .022), oo = fr < 0 ? o : { ...o, lauf: fr * 6.2832 / 8 };
        O8.forEach(([a, b]) => pferd(g, h * 1.0 + a * d, h * 1.1 + b * d, h, { ...oo, silhouette: TI }));
        pferd(g, h * 1.0, h * 1.1, h, oo);
    }, h * 2.1, h * 1.6);
    c.drawImage(e, x - h, y - h * 1.1);
}
const NASE = (c, x, y, h) => { c.fillStyle = 'rgba(255,255,255,.0)'; };

// ---------- Szenen ----------
function szeneZar(c, t) {
    const zoom = lerp(1.22, 1.5, weich(0, 18, t));
    lubok(c, (c) => kamera(c, { x: 512, y: lerp(300, 340, weich(0, 18, t)), zoom }, (c) => {
        c.drawImage(ebene('smuta-saal', (e) => {
            e.fillStyle = '#b4412e'; e.fillRect(0, 0, B, H);
            e.fillStyle = '#2f4f7a'; e.fillRect(0, 0, B, 70); e.strokeStyle = TI; e.lineWidth = 4; e.beginPath(); e.moveTo(0, 70); e.lineTo(B, 70); e.stroke();
            for (let x = 22; x < B; x += 44) { fuenf(e, x, 35, 9, GOLD); }
            for (let j = 0; j < 5; j++) for (let x = (j % 2) * 30; x < B; x += 60) { e.fillStyle = 'rgba(224,169,58,.55)'; e.beginPath(); e.arc(x, 120 + j * 62, 4.5, 0, 6.3); e.fill(); e.fillStyle = 'rgba(30,21,17,.35)'; e.fillRect(x - 1, 120 + j * 62 + 6, 2, 9); }
            e.fillStyle = '#7a4d2a'; e.fillRect(0, 436, B, 140);
            e.strokeStyle = TI; e.lineWidth = 3; e.beginPath(); e.moveTo(0, 436); e.lineTo(B, 436); e.stroke();
            e.lineWidth = 2; e.beginPath(); for (let i = -6; i <= 6; i++) { e.moveTo(512 + i * 56, 436); e.lineTo(512 + i * 190, 576); } for (let y = 470; y < 576; y += 34) { e.moveTo(0, y); e.lineTo(B, y); } e.stroke();
        }), 0, 0);
        [190, 834].forEach((wx, k) => fenster(c, wx, 96, 92, 168, t, k));
        // Thron mit Stufen
        rk(c, 352, 424, 320, 22, ROT); rk(c, 392, 402, 240, 22, GOLD); rk(c, 430, 382, 164, 20, ROT);
        pf(c, [[448, 392], [448, 168], [512, 118], [576, 168], [576, 392]], GOLD, 4);
        pf(c, [[462, 384], [462, 176], [512, 138], [562, 176], [562, 384]], '#8a2a25', 3);
        for (let i = 0; i < 5; i++) { kreisL(c, 512, 186 + i * 36, 9, GOLD, 9, 2.5); }
        rk(c, 440, 372, 16, 36, GOLD); rk(c, 568, 372, 16, 36, GOLD);
        pf(c, [[420, 130], [512, 62], [604, 130]], ROT, 4);   // Baldachin
        pf(c, [[420, 130], [440, 130], [452, 330], [430, 322]], '#1b1b22', 3); pf(c, [[604, 130], [584, 130], [572, 330], [594, 322]], '#1b1b22', 3);
        [[430, 322], [452, 330]].forEach(([x, y]) => { linie(c, [[x, y], [x, y + 24]], GOLD, 3); }); [[594, 322], [572, 330]].forEach(([x, y]) => linie(c, [[x, y], [x, y + 24]], GOLD, 3));
        // Kissen und Krone, davor ein warmes Leuchten
        kreisL(c, 512, 392, 36, '#a9302a', 9, 3);
        schein(c, 512, 352, 90, '#ffd27a', .34 + .06 * Math.sin(t * 3));
        c.beginPath(); c.ellipse(512, 378, 25, 8, 0, 0, 6.3); c.fillStyle = '#5a3d2a'; c.fill(); kontur(c, 3);
        c.beginPath(); c.moveTo(488, 376); c.bezierCurveTo(488, 346, 500, 340, 512, 330); c.bezierCurveTo(524, 340, 536, 346, 536, 376); c.closePath(); c.fillStyle = GOLD; c.fill(); kontur(c, 3);
        linie(c, [[512, 330], [512, 314]], TI, 3); linie(c, [[505, 320], [519, 320]], TI, 3);
        for (let i = 0; i < 4; i++) kreisL(c, 500 + i * 8, 362, 2.4, ROT, 2.4, 1.4);
        // Kerzenständer
        [326, 698].forEach((x, k) => {
            linie(c, [[x, 440], [x, 256]], TI, 9); linie(c, [[x, 440], [x, 256]], GOLD, 4.5);
            c.fillStyle = GOLD; c.fillRect(x - 24, 436, 48, 8); linie(c, [[x - 26, 276], [x - 26, 258], [x + 26, 258], [x + 26, 276], [x - 26, 276]], TI, 3);
            [-26, 0, 26].forEach((d, i) => { c.fillStyle = WEISS; c.fillRect(x + d - 4, 240, 8, 20); c.lineWidth = 2; c.strokeStyle = TI; c.strokeRect(x + d - 4, 240, 8, 20); flamme(c, x + d, 240, 24, t + i * .7 + k); });
        });
        // Bojaren in Trauer
        const farben = ['#7a2f2a', '#2f4f7a', '#3d6b48', '#8a6a2a'];
        for (let i = 0; i < 3; i++) {
            const bl = { gewand: 'kaftan', farbe: farben[i], farbe2: GOLD, kopf: 'pelz', kopfFarbe: '#4b3426', bart: i % 2 ? '#d8d2c4' : '#4a2f1e', arme: i % 2 ? 'kopf' : 'gefaltet' };
            const bow = weich(3 + i * .5, 5 + i * .5, t) * .11 * (1 - weich(11, 13, t));
            mensch(c, 150 + i * 70, 466 + (i % 2) * 6, 232 - (i % 2) * 10, { ...bl, blick: 1 }, { wipp: Math.sin(t * .8 + i) * .006, beuge: bow });
            mensch(c, 874 - i * 70, 466 + (i % 2) * 6, 232 - (i % 2) * 10, { ...bl, farbe: farben[(i + 2) % 4], blick: -1, arme: i % 2 ? 'gefaltet' : 'kopf' }, { wipp: Math.sin(t * .8 + i + 2) * .006, beuge: bow });
        }
    }));
}
function flamme(c, x, y, g, t) {
    const f = 1 + .12 * Math.sin(t * 11) , s = Math.sin(t * 7) * 2.5;
    schein(c, x, y - g * .5, g * 2.2, '#ffb54a', .3 + .05 * Math.sin(t * 9));
    c.beginPath(); c.moveTo(x - 5, y); c.quadraticCurveTo(x - 7, y - g * .5 * f, x + s, y - g * f); c.quadraticCurveTo(x + 7, y - g * .5 * f, x + 5, y); c.closePath(); c.fillStyle = '#f58a1f'; c.fill(); kontur(c, 2);
    c.beginPath(); c.moveTo(x - 2.5, y); c.quadraticCurveTo(x - 3, y - g * .3, x + s * .6, y - g * .62 * f); c.quadraticCurveTo(x + 3, y - g * .3, x + 2.5, y); c.fillStyle = '#ffe27a'; c.fill();
}
function fuenf(e, x, y, r, f) { e.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * .45 : r; e.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } e.closePath(); e.fillStyle = f; e.fill(); }
function fenster(c, x, y, w, h, t, k) {
    c.save(); c.beginPath(); c.roundRect(x - w / 2, y, w, h, [w / 2, w / 2, 0, 0]); c.clip();
    c.fillStyle = '#a9bfd0'; c.fillRect(x - w / 2, y, w, h);
    const z = zufall(7 + k); c.fillStyle = '#fff';
    for (let i = 0; i < 40; i++) { const g = z(1.5, 3.4), px = x - w / 2 + (((z(0, w) + t * 9 * g + Math.sin(t + i) * 4) % w) + w) % w, py = y + (z(0, h) + t * 26 * g) % h; c.beginPath(); c.arc(px, py, g, 0, 6.3); c.fill(); }
    c.restore();
    c.beginPath(); c.roundRect(x - w / 2, y, w, h, [w / 2, w / 2, 0, 0]); kontur(c, 5);
    linie(c, [[x, y + 6], [x, y + h]], TI, 4); linie(c, [[x - w / 2, y + h * .5], [x + w / 2, y + h * .5]], TI, 4);
    rk(c, x - w / 2 - 10, y + h, w + 20, 10, GOLD, 3);
}

function szeneGolod(c, t) {
    lubok(c, (c) => {
        himmelL(c, ['#e8d49a', '#ecd9a6', '#f0dfb2', '#f2e4be'], 270);
        sonneL(c, 800, 150, 50, t, '#f4e3a0');
        wolke(c, 220 - (t * 3) % 40, 120, 1.0, '#f4ecd3'); wolke(c, 500 + (t * 2) % 30, 80, .7, '#f4ecd3');
        huegelL(c, 290, 38, 4, '#a58a55', t * 1.2); huegelL(c, 330, 30, 8, '#8d7544', t * 2.5);
        // verlassene Hütte
        const hx = 780; rk(c, hx - 60, 290, 120, 62, '#8a6038'); pf(c, [[hx - 78, 296], [hx, 238], [hx + 78, 296]], '#6b5a3a');
        rect2(c, hx - 11, 318, 22, 34); c.fillStyle = '#2a2a38'; c.fillRect(hx + 28, 304, 20, 20); c.strokeStyle = TI; c.lineWidth = 2.5; c.strokeRect(hx + 28, 304, 20, 20);
        // Acker mit Furchen und Rissen
        c.fillStyle = '#b48a48'; c.fillRect(0, 340, B, 240); c.fillStyle = '#a07a3c'; c.fillRect(0, 392, B, 190); c.fillStyle = '#8a6a30'; c.fillRect(0, 462, B, 120);
        c.strokeStyle = TI; c.lineWidth = 3.5; c.beginPath(); c.moveTo(0, 340); c.lineTo(B, 340); c.stroke();
        c.lineWidth = 2; c.beginPath(); for (let i = -8; i <= 8; i++) { c.moveTo(512 + i * 40, 342); c.lineTo(512 + i * 190, 576); } c.stroke();
        c.lineWidth = 2.6; c.beginPath(); [[120, 480], [380, 430], [600, 495], [880, 440]].forEach(([x, y]) => { c.moveTo(x, y); c.lineTo(x + 26, y + 8); c.lineTo(x + 18, y + 20); c.lineTo(x + 52, y + 30); c.moveTo(x + 26, y + 8); c.lineTo(x + 50, y - 6); }); c.stroke();
        // toter Baum
        const bx = 110; linie(c, [[bx, 430], [bx + 8, 330], [bx + 2, 262]], TI, 18); linie(c, [[bx, 430], [bx + 8, 330], [bx + 2, 262]], '#6b4a2a', 11);
        [[[bx + 6, 340], [bx - 50, 296], [bx - 66, 262]], [[bx + 4, 300], [bx + 56, 266], [bx + 70, 226]], [[bx + 3, 270], [bx - 20, 228]], [[bx - 38, 304], [bx - 80, 300]], [[bx + 38, 276], [bx + 90, 270]]].forEach(p => { linie(c, p, TI, 8); linie(c, p, '#6b4a2a', 4); });
        // Raben kreisen
        for (let i = 0; i < 6; i++) {
            const a = t * (.5 + i * .04) + i * 1.1, px = 330 + Math.cos(a) * (190 + i * 26), py = 150 + Math.sin(a) * (38 + i * 7), fl = Math.sin(t * 9 + i * 2) * 8, r = i % 2 ? 1 : -1;
            const dir = -Math.sin(a) >= 0 ? 1 : -1;
            c.save(); c.translate(px, py); c.scale(dir, 1);
            linie(c, [[-18, -fl - 6], [-3, -2], [0, 0], [3, -2], [18, -fl - 6]], TI, 5.5); kreisL(c, 0, 0, 6, TI, 4.5, 1); linie(c, [[6, -1], [12, 1]], TI, 3);
            c.restore();
        }
        // Menschen ziehen mit Bündeln fort
        const L = [[70, 436, 196, 'tuch', '#b5392a', 1], [160, 446, 204, null, '#5a6a8a', 1], [236, 438, 132, null, '#b8883a', 1], [320, 450, 196, 'tuch', '#6b8a5a', 1], [410, 444, 172, null, '#8a4a3a', 1], [478, 440, 108, 'tuch', '#c0773a', 1]];
        L.forEach(([x0, y0, h, kopf, farbe, b], i) => {
            const fr = Math.round((t * 1.9 + i * .5) % 8 * 1) % 8, x = x0 + t * 13 + Math.sin(t * 1.2 + i) * 2;
            const frau = !!kopf;
            mensch(c, x, y0 + Math.abs(Math.sin(t * 3 + i)) * -3, h, { gewand: frau ? 'kleid' : 'hemd', farbe, farbe2: GOLD, frau, haar: '#3a2a1c', kopf, kopfFarbe: '#e8d6a2', arme: 'vor', gang: [0, 1, 2, 3, 4, 5, 6, 7][fr] * .785, bart: i === 1 ? '#6b5a44' : null, blick: 1 });
            if (h > 110) { c.save(); c.translate(x - h * .13, y0 - h * .73 - Math.abs(Math.sin(t * 3 + i)) * 3); c.beginPath(); c.ellipse(0, 0, h * .12, h * .1, 0, 0, 6.3); c.fillStyle = '#9a7a4a'; c.fill(); kontur(c, 3); c.restore(); }
        });
        // trockene Halme im Vordergrund
        c.strokeStyle = TI; c.lineWidth = 2.6; c.beginPath(); for (let i = 0; i < 14; i++) { const x = 40 + i * 74 + (i % 3) * 11, y = 520 + (i % 4) * 8; c.moveTo(x, y); c.quadraticCurveTo(x + 6, y - 22, x + 3 * Math.sin(t + i) + 10, y - 40); } c.stroke();
    });
}

function szeneSamozvanets(c, t) {
    lubok(c, (c) => {
        himmelL(c, ['#8bb5cb', '#9cc2d4', '#aecfdc', '#c2dde5'], 300);
        sonneL(c, 190, 130, 44, t);
        wolke(c, 640 - (t * 5) % 80, 110, 1.1); wolke(c, 920 - (t * 4) % 60, 70, .8);
        // Kreml als Hintergrund (Parallaxe)
        const px = -t * 5;
        c.save(); c.translate(px, 0);
        zinnen(c, 300, 1150, 320, 48, ROT); turm(c, 360, 320, 46, 110); turm(c, 640, 320, 50, 130); turm(c, 960, 320, 46, 100);
        kirchlein(c, 520, 276, 130);
        c.restore();
        c.fillStyle = '#6b9a4e'; c.fillRect(0, 320, B, 260); c.fillStyle = '#5c8a42'; c.fillRect(0, 400, B, 180);
        c.strokeStyle = TI; c.lineWidth = 3.5; c.beginPath(); c.moveTo(0, 320); c.lineTo(B, 320); c.stroke();
        c.fillStyle = '#c9a56a'; c.beginPath(); c.moveTo(0, 470); c.lineTo(B, 440); c.lineTo(B, 520); c.lineTo(0, 540); c.closePath(); c.fill(); kontur(c, 3);
        // Menge beiderseits, Mützen fliegen
        const cols = ['#b5392a', '#2f5d8a', '#c8923a', '#4f8a5b', '#8a4a6a', '#7a6a4a'];
        for (let i = 0; i < 9; i++) {
            const x = i < 5 ? 40 + i * 78 : 640 + (i - 5) * 82 + 40, jub = Math.abs(Math.sin(t * 3.4 + i * 1.7)) * 8, h = 150 + (i % 3) * 14, frau = i % 4 === 1;
            mensch(c, x, 452 + (i % 2) * 14, h, { gewand: frau ? 'kleid' : (i % 2 ? 'kaftan' : 'hemd'), farbe: cols[i % 6], farbe2: GOLD, frau, kopf: frau ? 'tuch' : (i % 3 ? 'pelz' : null), kopfFarbe: frau ? '#e8d6a2' : '#4b3426', bart: !frau && i % 2 ? '#5a3a22' : null, arme: 'hoch', blick: i < 5 ? 1 : -1, haar: '#4a3323' }, { dy: -jub });
        }
        for (let i = 0; i < 6; i++) {
            const f = ((t * .45 + i * .17) % 1), x = 120 + i * 150 + Math.sin(i * 3) * 30, y = 300 - Math.sin(f * Math.PI) * 130 + 30, r = f * 12 + i;
            c.save(); c.translate(x + f * 40, y); c.rotate(r * .5); c.beginPath(); c.ellipse(0, 0, 12, 7, 0, 0, 6.3); c.fillStyle = i % 2 ? '#4b3426' : '#b5392a'; c.fill(); kontur(c, 2.6); c.restore();
        }
        // der Reiter in der Mitte
        const wipp = Math.sin(t * 3.2) * 2;
        reiterL(c, 512, 470 + wipp, 150, { farbe: '#f3eee2', lauf: t * 4.2 }, { gewand: 'kaftan', farbe: ROT, farbe2: GOLD, kopf: 'zarenmuetze', kopfFarbe: '#d9ae45', arme: 'hoch', bart: '#4a2f1e', decke: BLAU, haar: '#3a2a1c' });
        // Banner mit Kreuz
        [[330, 410], [700, 410]].forEach(([x, y], i) => { linie(c, [[x, y + 40], [x, y - 150]], TI, 8); linie(c, [[x, y + 40], [x, y - 150]], '#7a5a3a', 4); fahne(c, x + 2, y - 148, 80, 54, t + i, [i ? BLAU : ROT], { mast: 0, wind: .8, zeichen: (cc, w, h) => { cc.fillStyle = GOLD; cc.fillRect(w * .46, h * .12, w * .08, h * .76); cc.fillRect(w * .3, h * .3, w * .4, h * .08); } }); });
    });
}

// geflügelter Husar (Lubok-Pferd mit Reiter, Flügel hinten am Rücken)
function husar(c, x, y, h, t, ph, blick = 1) {
    c.save(); c.translate(x, y); c.scale(blick, 1);
    const sx = -h * .22, sy = -h * 1.5;     // Schulterhöhe im Sattel
    for (let i = 0; i < 8; i++) {
        const a = -2.75 + i * .15 + Math.sin(t * 4 + ph) * .015, l = h * (1.0 - Math.abs(i - 3.5) * .05), nx = Math.cos(a + 1.57), ny = Math.sin(a + 1.57), w = h * .085;
        const ex = sx + Math.cos(a) * l, ey = sy + Math.sin(a) * l;
        c.beginPath(); c.moveTo(sx, sy); c.quadraticCurveTo(sx + Math.cos(a) * l * .55 + nx * w, sy + Math.sin(a) * l * .55 + ny * w, ex, ey);
        c.quadraticCurveTo(sx + Math.cos(a) * l * .55 - nx * w, sy + Math.sin(a) * l * .55 - ny * w, sx, sy); c.fillStyle = i % 2 ? WEISS : '#e8dcc0'; c.fill(); kontur(c, Math.max(1.6, h * .02));
    }
    c.restore();
    reiterL(c, x, y, h, { farbe: ph % 2 ? '#3a3430' : '#f1ece2', lauf: t * 3.6 + ph, blick }, { gewand: 'ruestung', farbe: '#8d979d', farbe2: GOLD, kopf: 'helm', arme: 'vor', decke: ROT, bart: null, schnurr: '#3a2a1c', blick });
    c.save(); c.translate(x, y); c.scale(blick, 1);
    linie(c, [[h * .3, -h * 1.18], [h * .33, -h * 2.5]], TI, h * .04); linie(c, [[h * .3, -h * 1.18], [h * .33, -h * 2.5]], '#8a6a3a', h * .02);   // Lanze
    pf(c, [[h * .33, -h * 2.48], [h * .33 + h * .24, -h * 2.4 + Math.sin(t * 6 + ph) * 4], [h * .33, -h * 2.3]], i2(ph), 2.5);
    c.restore();
}
const i2 = (p) => (p % 2 ? WEISS : ROT);

function szenePolaki(c, t) {
    lubok(c, (c) => {
        himmelL(c, ['#8f95b0', '#a1a6bf', '#b3b7cc', '#c6c8d6'], 280);
        wolke(c, 300 - (t * 4) % 40, 100, 1.2, '#dcdceb'); wolke(c, 820, 70, .9, '#dcdceb');
        const px = -t * 4;
        c.save(); c.translate(px, 0);
        zinnen(c, 80, 1100, 330, 74, '#b9462f'); [180, 480, 790, 1040].forEach((x, i) => turm(c, x, 330, 62, 150 + (i % 2) * 24, i % 2 ? GRUEN : '#7a3a2a'));
        kirchlein(c, 640, 236, 150);
        [[480, 330 - 74 - 14 - 62 * 1.1 - 120]].forEach(([x, y]) => { });
        c.restore();
        // Rauch hinter der Mauer
        c.save(); c.fillStyle = '#4a4650'; for (let i = 0; i < 9; i++) { const f = (i / 9 + t * .09) % 1; c.globalAlpha = .55 * Math.sin(Math.PI * f); c.beginPath(); c.arc(300 + f * 70 + Math.sin(f * 6 + i) * 8, 190 - f * 150, 14 + f * 30, 0, 6.3); c.fill(); } c.restore();
        // weiß-rote Fahne am Turm
        fahne(c, 482 + px, 108, 74, 48, t, [WEISS, ROT], { mast: 150, mastFarbe: TI });
        c.fillStyle = '#e8e8f0'; c.fillRect(0, 330, B, 250); c.fillStyle = '#d9dae8'; c.fillRect(0, 410, B, 170);
        c.strokeStyle = TI; c.lineWidth = 3.5; c.beginPath(); c.moveTo(0, 330); c.lineTo(B, 330); c.stroke();
        // Schnee-Wehen
        c.strokeStyle = 'rgba(120,125,160,.6)'; c.lineWidth = 3; c.beginPath(); [[60, 480, 190], [420, 520, 260], [760, 470, 200]].forEach(([x, y, w]) => { c.moveTo(x, y); c.quadraticCurveTo(x + w / 2, y - 14, x + w, y); }); c.stroke();
        // Hussaren, drei Tiefen
        husar(c, 190 + Math.sin(t * .4) * 4, 400, 84, t, 1); husar(c, 760, 410, 90, t, 2, -1);
        husar(c, 480 + t * 3, 484, 132, t, 3);
        // Russen ziehen abseits
        for (let i = 0; i < 3; i++) mensch(c, 880 + i * 42 - t * 4, 438 + i * 5, 92 - i * 4, { gewand: 'kaftan', farbe: ['#6b5a4a', '#5a6a7a', '#7a4a3a'][i], kopf: 'pelz', kopfFarbe: '#4b3426', arme: 'gefaltet', bart: '#6b5a44', blick: 1, gang: (t * 2 + i) % 8 * .785 });
        // Schnee fällt
        c.fillStyle = WEISS; const z = zufall(11); for (let i = 0; i < 80; i++) { const g = z(1.5, 4), x = ((z(0, B) + t * 18 * g + Math.sin(t + i) * 8) % B + B) % B, y = (z(0, H) + t * 36 * g) % H; c.beginPath(); c.arc(x, y, g, 0, 6.3); c.fill(); }
    });
}

function szeneMinin(c, t) {
    const cam = lerp(512, 1200, weich(1, 20, t));
    papier(c); c.save(); c.beginPath(); c.rect(RAND, RAND, B - 2 * RAND, H - 2 * RAND); c.clip();
    himmelL(c, ['#f0b868', '#f4c47a', '#f7d38c', '#f9e0a4'], 300);
    sonneL(c, 640 - cam * .12, 250, 70, t, '#f7e3a0');
    c.save(); c.translate(-(cam - 512) * .3, 0); wolke(c, 220, 90, 1.2, '#fbeed0'); wolke(c, 700, 130, 1.0, '#fbeed0'); wolke(c, 1200, 80, 1.3, '#fbeed0'); c.restore();
    c.save(); c.translate(-(cam - 512) * .6, 0);
    huegelL(c, 330, 30, 12, '#9c8a62');
    zinnen(c, 1000, 1900, 340, 44, ROT); turm(c, 1060, 340, 44, 110); turm(c, 1450, 340, 48, 120); kirchlein(c, 1260, 302, 130); turm(c, 1800, 340, 44, 100);
    c.restore();
    kamera(c, { x: cam, y: 288 }, (c) => {
        c.fillStyle = '#e9e3d6'; c.fillRect(-200, 340, 3200, 300); c.fillStyle = '#d6d2c9'; c.fillRect(-200, 430, 3200, 200);
        c.strokeStyle = TI; c.lineWidth = 3.5; c.beginPath(); c.moveTo(-200, 340); c.lineTo(3000, 340); c.stroke();
        // Podest und Redner
        rk(c, 300, 424, 150, 46, '#8a6a3a'); rk(c, 288, 410, 174, 18, '#a68248');
        mensch(c, 372, 412, 210, { gewand: 'kaftan', farbe: '#2f4f7a', farbe2: GOLD, kopf: 'pelz', kopfFarbe: '#4b3426', bart: '#5a3a22', arme: 'zeigt', blick: 1 });
        // Truhe mit Gaben
        rk(c, 130, 420, 82, 46, '#7a4d2a'); rk(c, 126, 404, 90, 20, '#8a5a30'); linie(c, [[170, 404], [170, 466]], GOLD, 5);
        for (let i = 0; i < 4; i++) { const f = (t * .5 + i * .25) % 1; kreisL(c, 160 + i * 14, 396 - Math.sin(f * 3.14) * 40 + f * 10, 4.5, GOLD, 4.5, 2); schein(c, 160 + i * 14, 396 - Math.sin(f * 3.14) * 40, 14, '#ffe08a', .5); }
        // Volk hört zu
        const fa = ['#b5392a', '#2f5d8a', '#c8923a', '#4f8a5b', '#8a4a6a', '#7a6a4a'];
        for (let i = 0; i < 11; i++) {
            const x = 470 + (i % 6) * 74 + (i > 5 ? 36 : 0), y = 458 + (i > 5 ? -18 : 6), h = 170 - (i > 5 ? 18 : 0) + (i % 3) * 6, frau = i % 4 === 2;
            mensch(c, x, y, h, { gewand: frau ? 'kleid' : 'kaftan', farbe: fa[i % 6], farbe2: GOLD, frau, kopf: frau ? 'tuch' : 'pelz', kopfFarbe: frau ? '#e8d6a2' : '#4b3426', bart: !frau && i % 2 ? '#5a3a22' : null, arme: (i + Math.floor(t * 1.4)) % 3 ? 'hoch' : 'gefaltet', blick: -1, haar: '#4a3323' }, { dy: -Math.abs(Math.sin(t * 2.6 + i)) * 4 });
        }
        // Heer zieht nach Moskau; Fürst Poscharski auf dem Pferd voran
        const mx = 960 + t * 10;
        for (let i = 0; i < 7; i++) {
            const x = mx + i * 56, y = 446 + (i % 2) * 22, h = 150 + (i % 3) * 8, fr = Math.round(((t * 1.9 + i * .37) % 8)) % 8;
            mensch(c, x, y, h, { gewand: 'kaftan', farbe: ['#7a2f2a', '#3d6b48', '#2f5d8a'][i % 3], farbe2: GOLD, kopf: i % 2 ? 'helm' : 'pelz', kopfFarbe: i % 2 ? '#8d979d' : '#4b3426', bart: '#5a3a22', arme: 'vor', blick: 1, gang: fr * .785 }, { dy: -Math.abs(Math.sin(t * 3.4 + i)) * 4 });
            linie(c, [[x + h * .26, y - h * .66], [x + h * .26, y - h * 1.5]], TI, 6); linie(c, [[x + h * .26, y - h * .66], [x + h * .26, y - h * 1.5]], '#8a6a3a', 3); pf(c, [[x + h * .26, y - h * 1.5], [x + h * .31, y - h * 1.62], [x + h * .36, y - h * 1.5]], '#c9ced0', 2);
        }
        reiterL(c, mx + 470, 462, 126, { farbe: '#7a5030', lauf: t * 3.4 }, { gewand: 'kaftan', farbe: ROT, farbe2: GOLD, kopf: 'helm', arme: 'vor', decke: BLAU, bart: '#5a3a22' });
        // Ikonen-Banner
        const bx = mx + 380; linie(c, [[bx, 470], [bx, 190]], TI, 9); linie(c, [[bx, 470], [bx, 190]], '#7a5a3a', 5);
        rk(c, bx - 4, 196, 110, 130, WEISS); fahne(c, bx - 4, 196, 110, 130, t, [BLAU], { mast: 0, wind: .35 });
        kreisL(c, bx + 51, 238, 22, '#f0c8a0', 22, 3); kreisL(c, bx + 51, 238, 30, 'rgba(0,0,0,0)', 30, 2.6); schein(c, bx + 51, 238, 50, '#ffe08a', .6); rk(c, bx + 18, 272, 66, 34, ROT, 3);
    });
    c.restore(); rahmen(c);
}

function szeneRomanov(c, t) {
    const zoom = lerp(1.18, 1.32, weich(0, 16, t));
    papier(c); c.save(); c.beginPath(); c.rect(RAND, RAND, B - 2 * RAND, H - 2 * RAND); c.clip();
    kamera(c, { x: 640, y: 330, zoom }, (c) => {
        himmelL(c, ['#9cc4dc', '#aed0e2', '#c0dce9', '#d3e8ef'], 300);
        wolke(c, 160 - (t * 3) % 30, 90, 1.0); wolke(c, 860 + (t * 2) % 30, 120, .8);
        c.fillStyle = '#eef1f3'; c.fillRect(-100, 330, 1300, 300); c.fillStyle = '#dfe4e8'; c.fillRect(-100, 430, 1300, 200);
        c.strokeStyle = TI; c.lineWidth = 3.5; c.beginPath(); c.moveTo(-100, 330); c.lineTo(1200, 330); c.stroke();
        // Ipatjew-Kloster: Mauer, Tor, Kirche mit Glockenturm
        zinnen(c, 40, 460, 350, 70, '#e9ddc4'); rk(c, 190, 280, 100, 70, '#e9ddc4'); c.beginPath(); c.roundRect(214, 300, 52, 50, [26, 26, 0, 0]); c.fillStyle = '#4a3426'; c.fill(); kontur(c, 3);
        kirchlein(c, 120, 282, 150);
        rk(c, 340, 160, 54, 190, WEISS); rk(c, 334, 150, 66, 14, WEISS); pf(c, [[334, 150], [367, 80], [400, 150]], BLAU); kreisL(c, 367, 74, 5, GOLD, 5, 2); [210, 250].forEach(y => rect2(c, 357, y, 20, 34));
        const sw = Math.sin(t * 4) * .35; c.save(); c.translate(367, 180); c.rotate(sw); c.beginPath(); c.moveTo(-14, 16); c.quadraticCurveTo(-14, -4, 0, -8); c.quadraticCurveTo(14, -4, 14, 16); c.closePath(); c.fillStyle = GOLD; c.fill(); kontur(c, 2.5); c.restore();
        // Mikhail: junger Mann in schlichtem Gewand, Gesandte knien mit Krone und Ikone
        mensch(c, 640, 478, 238, { gewand: 'kaftan', farbe: '#b94a30', farbe2: GOLD, kopf: null, haar: '#6a4a2a', arme: 'gefaltet', blick: -1 });
        const kn = weich(2, 4.5, t);
        [[858, '#2f4f7a'], [956, '#7a2f2a']].forEach(([x, f], i) => {
            mensch(c, x, 480, 232, { gewand: 'kaftan', farbe: f, farbe2: GOLD, kopf: 'pelz', kopfFarbe: '#4b3426', bart: '#d8d2c4', arme: i ? 'gefaltet' : 'vor', blick: -1 }, { beuge: kn * (.3 - i * .1) });
        });
        // Krone auf rotem Kissen, in den Armen des vorderen Gesandten
        rk(c, 770, 352, 76, 22, '#a9302a', 3); c.beginPath(); c.ellipse(808, 348, 30, 10, 0, 0, 6.3); c.fillStyle = '#5a3d2a'; c.fill(); kontur(c, 3);
        c.beginPath(); c.moveTo(780, 346); c.bezierCurveTo(780, 316, 794, 308, 808, 296); c.bezierCurveTo(822, 308, 836, 316, 836, 346); c.closePath(); c.fillStyle = GOLD; c.fill(); kontur(c, 3); linie(c, [[808, 296], [808, 278]], TI, 3.5); linie(c, [[800, 286], [816, 286]], TI, 3.5);
        schein(c, 808, 322, 100, '#ffd27a', .32 + .06 * Math.sin(t * 3));
        // Ikone
        
        // Bauern/Volk läuft zusammen
        for (let i = 0; i < 5; i++) mensch(c, 520 - i * 56 + (i % 2) * 14, 452 + (i % 2) * 8, 120, { gewand: i % 2 ? 'hemd' : 'kleid', frau: i % 2 === 0, farbe: ['#5a6a8a', '#8a5a3a', '#6b8a5a'][i % 3], kopf: i % 2 ? 'pelz' : 'tuch', kopfFarbe: i % 2 ? '#4b3426' : '#e8d6a2', arme: 'hoch', blick: 1 }, { dy: -Math.abs(Math.sin(t * 3 + i)) * 4 });
    });
    c.restore(); rahmen(c);
    // Schlussbild: 1613 – 1917
    const a = weich(8, 11, t);
    if (a > 0) {
        c.save(); c.globalAlpha = a; c.translate(512, 92 + (1 - a) * -10); c.beginPath(); c.roundRect(-150, -34, 300, 68, 14); c.fillStyle = ROT; c.fill(); kontur(c, 5);
        c.lineWidth = 2; c.strokeStyle = GOLD; c.strokeRect(-140, -26, 280, 52); schrift(c, '1613 – 1917', 0, 1, 40, WEISS, { font: '"PT Serif"', dick: 800 }); c.restore();
    }
}

export default {
    id: 'smuta',
    plakat: { szene: 'romanov', t: 4 },
    szenen: { zar: szeneZar, golod: szeneGolod, samozvanets: szeneSamozvanets, polaki: szenePolaki, minin: szeneMinin, romanov: szeneRomanov },
};
