// Film „Die Geburt der UdSSR“ (1922) – früher sowjetischer Trickfilm: Scherenschnitt aus Papier, reduzierte Palette,
// Bewegung in acht Bildern je Sekunde (Stop-Motion mit leichtem Zittern). Gleiche Zeit → gleiches Bild.
import { B, H, kreis, linie, vieleck, rund, figur, pferd, reiter, weich, rampe, lerp, klemm, zufall, misch, dunkler, heller, mitAlpha, verlauf, schein,
    ebene, kamera, vignette, korn, schrift } from './pinsel.js';

const E = (n) => 'ssr-' + n;
const PAPIER = '#e3d1a2', TEAL = '#23343a', ROT = '#b8392b', SENF = '#d6a53a', WEISS = '#f1ead6', BRAUN = '#6b4a2e', GRAU = '#8d9a98', ZIEGEL = '#8e3a2a', GRUEN = '#3d6b5a';
const PI2 = Math.PI * 2;
const T8 = (t) => Math.floor(t * 8) / 8;
const wackel = (t, k) => { const z = zufall(Math.floor(t * 8) * 13 + k * 7 + 1); return [z(-1.1, 1.1), z(-1.1, 1.1)]; };

function pp(c, pts, farbe, rand) {      // Papierstück mit Schlagschatten und feiner Schnittkante
    c.save(); c.translate(3, 3); vieleck(c, pts, 'rgba(30,20,10,.3)'); c.restore();
    vieleck(c, pts, farbe, rand === undefined ? dunkler(farbe, 0.4) : rand, 1.2);
}
function pk(c, x, y, r, farbe, ry = r) {      // Papierkreis
    kreis(c, x + 3, y + 3, r, 'rgba(30,20,10,.3)', ry); kreis(c, x, y, r, farbe, ry);
    c.beginPath(); c.ellipse(x, y, r, ry, 0, 0, PI2); c.strokeStyle = dunkler(farbe, 0.4); c.lineWidth = 1.1; c.stroke();
}
function prect(c, x, y, w, h, farbe) { pp(c, [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], farbe); }
function fig(c, x, y, h, o = {}) {      // Scherenschnitt-Mensch: Schatten + Figur
    c.save(); c.translate(2.5, 2.5); figur(c, x, y, h, { ...o, silhouette: 'rgba(30,20,10,.3)', hand: undefined }); c.restore();
    figur(c, x, y, h, o);
}
function text(c, s, x, y, gr, farbe, o = {}) {
    schrift(c, s, x + 3, y + 3, gr, 'rgba(30,20,10,.35)', { font: 'Manrope', dick: 800, aus: o.aus || 'center', sperr: o.sperr || 0 });
    schrift(c, s, x, y, gr, farbe, { font: 'Manrope', dick: 800, aus: o.aus || 'center', sperr: o.sperr || 0 });
}
function papierGrund(c, farbe = PAPIER, name = 'p') {
    c.drawImage(ebene(E('grund-' + name), (e) => {
        e.fillStyle = farbe; e.fillRect(0, 0, B, H);
        const z = zufall(5); for (let i = 0; i < 900; i++) { e.globalAlpha = z(0.03, 0.08); e.strokeStyle = z() < 0.5 ? '#7a6a40' : '#fff8e0'; e.lineWidth = 1; e.beginPath(); const x = z(0, B), y = z(0, H); e.moveTo(x, y); e.lineTo(x + z(-8, 8), y + z(-3, 3)); e.stroke(); }
    }), 0, 0);
}
function abschluss(c, t, a = 0.08) {
    c.drawImage(ebene(E('rand'), (e) => {
        const g = e.createRadialGradient(B / 2, H / 2, H * 0.4, B / 2, H / 2, B * 0.66); g.addColorStop(0, 'rgba(50,35,10,0)'); g.addColorStop(1, 'rgba(50,35,10,.42)'); e.fillStyle = g; e.fillRect(0, 0, B, H);
    }), 0, 0);
    korn(c, T8(t), a);
}
function wolke(c, x, y, s, farbe = WEISS) { pp(c, [[x - 60 * s, y], [x - 50 * s, y - 20 * s], [x - 30 * s, y - 34 * s], [x - 6 * s, y - 30 * s], [x + 10 * s, y - 44 * s], [x + 40 * s, y - 36 * s], [x + 58 * s, y - 18 * s], [x + 66 * s, y]], farbe); }
function zwiebel(c, x, y, r, farbe = SENF) { pp(c, [[x - r * 0.8, y], [x - r * 1.1, y - r * 0.9], [x - r * 0.5, y - r * 1.7], [x, y - r * 2.5], [x + r * 0.5, y - r * 1.7], [x + r * 1.1, y - r * 0.9], [x + r * 0.8, y]], farbe); linie(c, [[x, y - r * 2.5], [x, y - r * 3.2]], farbe, 2); linie(c, [[x - r * 0.3, y - r * 2.9], [x + r * 0.3, y - r * 2.9]], farbe, 2); }
function turm(c, x, y, b, h, wand = ZIEGEL, dach = GRUEN, uhr = false) {      // Kremlturm als Papierschnitt, Fußmitte (x, y)
    prect(c, x - b / 2, y - h, b, h, wand);
    prect(c, x - b * 0.62, y - h, b * 1.24, h * 0.07, dunkler(wand, 0.15));
    for (let i = 0; i < 4; i++) prect(c, x - b * 0.62 + i * b * 0.31, y - h * 1.07, b * 0.16, h * 0.07, wand);
    prect(c, x - b * 0.36, y - h * 1.3, b * 0.72, h * 0.23, heller(wand, 0.1));
    pp(c, [[x - b * 0.46, y - h * 1.3], [x, y - h * 1.9], [x + b * 0.46, y - h * 1.3]], dach);
    linie(c, [[x, y - h * 1.9], [x, y - h * 2.05]], SENF, 2.2); kreis(c, x, y - h * 2.05, 3, SENF);
    c.fillStyle = TEAL; c.beginPath(); c.roundRect(x - b * 0.14, y - h * 0.3, b * 0.28, h * 0.3, [b * 0.14, b * 0.14, 0, 0]); c.fill();
    c.fillStyle = TEAL; for (let i = 0; i < 2; i++) c.fillRect(x - b * 0.3 + i * b * 0.4, y - h * 0.7, b * 0.14, h * 0.18);
    if (uhr) { pk(c, x, y - h * 1.15, b * 0.2, WEISS); linie(c, [[x, y - h * 1.15], [x, y - h * 1.15 - b * 0.14]], TEAL, 2); linie(c, [[x, y - h * 1.15], [x + b * 0.1, y - h * 1.12]], TEAL, 2); }
}
function lok(c, x, y, s, t) {      // Lokomotive als Papierschnitt, blickt nach rechts, Fußpunkt Schiene
    c.save(); c.translate(x, y); c.scale(s, s);
    pp(c, [[-120, -60], [90, -60], [96, -30], [-120, -30]], TEAL);
    pp(c, [[-120, -100], [-60, -100], [-60, -60], [-120, -60]], dunkler(TEAL, 0.2));
    pp(c, [[40, -100], [62, -100], [70, -60], [32, -60]], TEAL);
    pp(c, [[96, -30], [130, -8], [96, -8]], ROT);
    prect(c, -112, -88, 36, 22, SENF);
    [-90, -40, 10, 60].forEach((wx, i) => { const r = i === 3 ? 14 : 22; pk(c, wx, -r, r, i === 3 ? ROT : dunkler(ROT, 0.15)); const a = T8(t) * 3 + wx; for (let k = 0; k < 4; k++) linie(c, [[wx, -r], [wx + Math.cos(a + k * 0.785) * r * 0.9, -r + Math.sin(a + k * 0.785) * r * 0.9]], TEAL, 2); });
    linie(c, [[-90, -22], [10, -22]], SENF, 4);
    linie(c, [[66, -100], [66, -150]], TEAL, 3); pp(c, [[66, -150], [118, -142], [118, -118], [66, -126]], ROT);
    c.restore();
}
function wagen(c, x, y, s, farbe) {
    c.save(); c.translate(x, y); c.scale(s, s);
    pp(c, [[0, -80], [170, -80], [170, -20], [0, -20]], farbe);
    pp(c, [[-4, -80], [174, -80], [166, -92], [4, -92]], dunkler(farbe, 0.3));
    for (let i = 0; i < 4; i++) prect(c, 12 + i * 40, -66, 26, 24, SENF);
    [24, 140].forEach(wx => pk(c, wx, -12, 12, TEAL));
    c.restore();
}
function dampf(c, x, y, t, n = 7, tempo = 0.25, wind = -120, gr = 22) {
    const tt = T8(t);
    for (let i = 0; i < n; i++) { const f = (tt * tempo + i / n) % 1; c.save(); c.globalAlpha = 0.95 * (1 - f); pk(c, x + wind * f, y - f * 120, gr * (0.5 + f * 1.3), WEISS); c.restore(); }
}

// ---------- 1918: Moskau wird Hauptstadt ----------
function moskva(c, t) {
    papierGrund(c);
    c.drawImage(ebene(E('moskva-bg'), (e) => {
        e.fillStyle = '#e8c97e'; e.fillRect(0, 0, B, 345);
        e.save(); e.translate(780, 150); for (let i = 0; i < 22; i++) { e.rotate(PI2 / 22); vieleck(e, [[0, 0], [900, -28], [900, 28]], i % 2 ? 'rgba(255,240,190,.28)' : 'rgba(0,0,0,0)'); } e.restore();
        e.fillStyle = '#cfc2a0'; e.fillRect(0, 345, B, H - 345);
        e.fillStyle = '#b9ad8c'; e.fillRect(0, 345, B, 8);
    }), 0, 0);
    pk(c, 780, 150, 74, ROT); pk(c, 780, 150, 52, '#c9503f');
    [[150, 60, 1], [430, 120, 0.8], [650, 70, 1.2]].forEach(([x, y, s], i) => wolke(c, ((x + T8(t) * 9) % 1200) - 100, y, s));
    // Kreml: Mauer mit Zinnen, Türme, Iwan-Weliki-Turm, Kuppeln
    prect(c, -10, 292, B + 20, 62, ZIEGEL);
    for (let x = -10; x < B + 10; x += 24) prect(c, x, 278, 14, 16, ZIEGEL);
    c.fillStyle = 'rgba(0,0,0,.18)'; for (let x = 0; x < B; x += 36) c.fillRect(x, 320, 20, 5);
    [[560, 96, '#e9e0c8'], [700, 74, '#e9e0c8']].forEach(([x, h, f], i) => { prect(c, x - 40, 292 - h * 0.8, 80, h * 0.8, f); zwiebel(c, x - 22, 292 - h * 0.8, 15); zwiebel(c, x + 22, 292 - h * 0.8, 15); zwiebel(c, x, 292 - h * 0.8 - 8, 20); });
    prect(c, 400, 90, 40, 204, '#e9e0c8'); prect(c, 396, 150, 48, 18, '#d9cfb0'); prect(c, 404, 66, 32, 28, '#d9cfb0'); zwiebel(c, 420, 66, 13);
    turm(c, 150, 296, 56, 90, ZIEGEL); turm(c, 300, 296, 48, 70, ZIEGEL); turm(c, 880, 296, 52, 80, ZIEGEL); turm(c, 980, 296, 46, 70, ZIEGEL);
    turm(c, 1010 - 190 + 0, 296, 1, 1, ZIEGEL);
    // roter Flaggenmast über dem Senatsgebäude, Fahne weht in 8 Bildern
    const w8 = T8(t) * 5; linie(c, [[500, 224], [500, 150]], TEAL, 3);
    c.beginPath(); c.moveTo(500, 150); for (let i = 0; i <= 8; i++) c.lineTo(500 + i * 9, 150 + Math.sin(i * 0.9 - w8) * 4 * (i / 8)); for (let i = 8; i >= 0; i--) c.lineTo(500 + i * 9, 176 + Math.sin(i * 0.9 - w8) * 4 * (i / 8)); c.closePath(); c.fillStyle = ROT; c.fill(); c.strokeStyle = dunkler(ROT, 0.4); c.stroke();
    // Gleis und Zug
    prect(c, -10, 418, B + 20, 10, TEAL); for (let x = -20; x < B + 20; x += 34) prect(c, x, 428, 22, 8, BRAUN);
    const lx = -300 + t * 78; [0, 1, 2].forEach(i => wagen(c, lx - 230 - i * 216, 418, 1.2, [ROT, SENF, ROT][i]));
    dampf(c, lx + 60, 270, t, 7, 0.3, -120, 24);
    lok(c, lx, 418, 1.2, t);
    // Bahnhofsschild
    linie(c, [[900, 418], [900, 340]], TEAL, 4); prect(c, 840, 316, 120, 32, WEISS); text(c, 'Москва', 900, 333, 22, ROT);
    abschluss(c, t);
}

// ---------- 1918–22: Rot gegen Weiß ----------
function voyna(c, t) {
    const dunkel = weich(6.5, 12, t);
    papierGrund(c);
    c.drawImage(ebene(E('voyna-bg'), (e) => {
        e.fillStyle = '#e1c986'; e.fillRect(0, 0, B, 330);
        [[100, 330, 260, 70, '#9aa59a'], [420, 330, 340, 90, '#7f8f88'], [820, 330, 300, 60, '#9aa59a']].forEach(([x, y, w, h, f]) => vieleck(e, [[x - w / 2, y], [x - w * 0.2, y - h], [x + w * 0.1, y - h * 0.7], [x + w / 2, y]], f, '#4a5a56', 1.2));
        e.fillStyle = '#d7b97a'; e.fillRect(0, 330, B, H - 330); e.fillStyle = '#c6a463'; e.fillRect(0, 330, B, 8);
        for (let i = 0; i < 10; i++) { e.fillStyle = i % 2 ? '#cfae6c' : '#d9bb7e'; e.beginPath(); e.moveTo(0, 350 + i * 24); e.lineTo(B, 342 + i * 26); e.lineTo(B, 360 + i * 26); e.lineTo(0, 366 + i * 24); e.closePath(); e.fill(); }
    }), 0, 0);
    // Rauchsäulen am Horizont
    [[150, 0], [330, 2], [880, 4]].forEach(([x, k]) => { for (let i = 0; i < 7; i++) { const f = (T8(t) * 0.08 + i / 7 + k) % 1; pk(c, x + Math.sin(f * 6 + k) * 20 + f * 40, 332 - f * 230, 14 + f * 30, i % 2 ? '#4a4a48' : '#3a3a3a'); } });
    pk(c, 930, 100, 40, ROT);
    const u = weich(0, 5.4, t), lauf = T8(t) * 9, stossen = t > 5.6;
    // Rote von links, Weiße von rechts
    const reihe = [[428, 100, 0], [412, 90, 1], [446, 106, 2], [400, 82, 3], [458, 112, 4]];
    reihe.forEach(([y, h, k]) => {
        const xr = lerp(-40 - k * 40, 400 - k * 18, u), xw = lerp(1070 + k * 40, 620 + k * 18, u);
        const [jx, jy] = wackel(t, k);
        if (!stossen || t < 6.2) {
            reiter(c, xr + jx, y + jy, h * 0.72, { blick: 1, lauf: lauf + k, silhouette: '#7d2a20' }, { silhouette: '#7d2a20' });
            reiter(c, xw + jx, y + jy, h * 0.72, { blick: -1, lauf: lauf + k + 1, silhouette: '#efe6cc' }, { silhouette: '#efe6cc' });
        }
    });
    // Fahnen: rote links, dreifarbige rechts
    if (t < 6.2) {
        const fx = lerp(-40, 400, u), gx = lerp(1070, 620, u), w8 = T8(t) * 6;
        linie(c, [[fx, 400], [fx, 290]], TEAL, 3); pp(c, [[fx, 290], [fx + 70, 296 + Math.sin(w8) * 4], [fx + 70, 330 + Math.sin(w8) * 4], [fx, 326]], ROT);
        linie(c, [[gx, 400], [gx, 290]], TEAL, 3); [WEISS, '#3a5ea0', ROT].forEach((f, i) => pp(c, [[gx, 290 + i * 12], [gx - 70, 296 + i * 12 + Math.sin(w8) * 4], [gx - 70, 308 + i * 12 + Math.sin(w8) * 4], [gx, 302 + i * 12]], f));
    }
    // Zusammenstoß: Staubwolke verdeckt alles, dann bleibt es still
    if (stossen) {
        const f = rampe(5.6, 9, t), tt = T8(t);
        const z = zufall(11); for (let i = 0; i < 16; i++) { const a = z(0, PI2), r = z(30, 140) * (0.3 + f), cx = 510 + Math.cos(a) * r, cy = 395 + Math.sin(a) * r * 0.45 - f * 30 * z(0.2, 1); c.save(); c.globalAlpha = 1 - rampe(9, 14, t) * 0.8; pk(c, cx, cy, 30 + z(0, 40) * (0.4 + f), i % 3 ? '#cdbb8e' : '#b9a574'); c.restore(); }
        if (t > 7.6) {
            const g = rampe(7.6, 8.8, t); c.save(); c.globalAlpha = g;
            c.save(); c.translate(480, 440); c.rotate(-0.2); linie(c, [[-80, 0], [80, 0]], TEAL, 3); pp(c, [[-80, -4], [-20, -10], [-20, 20], [-80, 24]], ROT); c.restore();
            c.save(); c.translate(560, 446); c.rotate(0.35); linie(c, [[-80, 0], [80, 0]], TEAL, 3); [WEISS, '#3a5ea0', ROT].forEach((f, i) => pp(c, [[40, -4 + i * 8], [96, -4 + i * 8], [96, 4 + i * 8], [40, 4 + i * 8]], f)); c.restore();
            pferd(c, 700, 440, 60, { blick: -1, silhouette: '#5a3a28' });
            for (let i = 0; i < 4; i++) { const cx = 300 + i * 150 + ((T8(t) * 30) % 100), cy = 150 + Math.sin(T8(t) * 2 + i) * 20 + i * 10; vieleck(c, [[cx - 9, cy], [cx, cy - 4 + Math.sin(T8(t) * 8 + i) * 4], [cx + 9, cy]], TEAL, TEAL, 2); }
            c.restore();
        }
    }
    c.fillStyle = `rgba(35,52,58,${0.5 * dunkel})`; c.fillRect(0, 0, B, H);
    abschluss(c, t);
}

// ---------- 1921: erst Hunger, dann Markt (Kamerafahrt) ----------
function nep(c, t) {
    const cx = lerp(512, 1388, weich(4.8, 9.8, t));
    const welt = ebene(E('nep-welt'), (e) => {
        const g = e.createLinearGradient(0, 0, 1900, 0); g.addColorStop(0, '#a8a08a'); g.addColorStop(0.45, '#bfb08a'); g.addColorStop(0.6, '#ecca7e'); g.addColorStop(1, '#f0d28a'); e.fillStyle = g; e.fillRect(0, 0, 1900, 350);
        e.save(); e.translate(1500, 120); for (let i = 0; i < 22; i++) { e.rotate(PI2 / 22); vieleck(e, [[0, 0], [900, -28], [900, 28]], i % 2 ? 'rgba(255,245,200,.35)' : 'rgba(0,0,0,0)'); } e.restore();
        const gb = e.createLinearGradient(0, 0, 1900, 0); gb.addColorStop(0, '#a58a52'); gb.addColorStop(0.5, '#b89a5c'); gb.addColorStop(0.55, '#d9b46a'); gb.addColorStop(1, '#e2c07a'); e.fillStyle = gb; e.fillRect(0, 350, 1900, 226);
        e.fillStyle = 'rgba(0,0,0,.12)'; e.fillRect(0, 350, 1900, 8);
        const z = zufall(3); e.strokeStyle = '#5a4528'; e.lineWidth = 2; for (let i = 0; i < 40; i++) { let x = z(0, 1000), y = z(360, 560); e.beginPath(); e.moveTo(x, y); for (let k = 0; k < 4; k++) { x += z(-30, 30); y += z(5, 30); e.lineTo(x, y); } e.stroke(); }
        // verdorrter Baum
        linie(e, [[140, 380], [146, 250], [130, 200]], '#3a3026', 14); linie(e, [[146, 250], [200, 190]], '#3a3026', 9); linie(e, [[142, 270], [90, 210]], '#3a3026', 8); linie(e, [[200, 190], [232, 176]], '#3a3026', 5); linie(e, [[130, 200], [112, 160]], '#3a3026', 5);
        // leere Schüssel
        e.fillStyle = TEAL; e.beginPath(); e.ellipse(640, 480, 44, 12, 0, 0, PI2); e.fill(); e.fillStyle = '#6a7a78'; e.beginPath(); e.ellipse(640, 476, 36, 8, 0, 0, PI2); e.fill();
        // Markt: Stand mit gestreifter Markise
        prect(e, 1300, 380, 250, 90, BRAUN);
        for (let i = 0; i < 6; i++) vieleck(e, [[1290 + i * 44, 300], [1290 + (i + 1) * 44, 300], [1296 + (i + 1) * 44, 360], [1284 + i * 44, 360]], i % 2 ? WEISS : ROT, dunkler(ROT, 0.4), 1.2);
        linie(e, [[1294, 300], [1294, 470]], TEAL, 5); linie(e, [[1540, 300], [1540, 470]], TEAL, 5);
        prect(e, 1330, 392, 190, 26, SENF);
        for (let i = 0; i < 14; i++) { const x = 1340 + (i % 7) * 26, y = 378 - Math.floor(i / 7) * 16; pk(e, x, y, 14, '#b9803a', 9); linie(e, [[x - 6, y - 4], [x + 6, y + 2]], '#7a4a1e', 1.6); }
        // bunte Wimpel
        const w = zufall(5); linie(e, [[1100, 250], [1800, 262]], TEAL, 2); for (let i = 0; i < 22; i++) { const x = 1110 + i * 31, y = 250 + i * 0.55; vieleck(e, [[x, y], [x + 22, y], [x + 11, y + 28]], [ROT, SENF, WEISS, GRUEN][i % 4]); }
        e.fillStyle = TEAL; e.fillRect(0, 0, 0, 0);
    }, 1900, H);
    kamera(c, { x: cx, y: 288, zoom: 1 }, (c) => {
        c.drawImage(welt, 0, 0);
        text(c, 'ХЛЕБ', 1425, 405, 22, TEAL);
        // Krähen kreisen über dem Hunger
        for (let i = 0; i < 5; i++) { const a = T8(t) * 0.9 + i * 1.3, x = 330 + Math.cos(a) * (120 + i * 20), y = 160 + Math.sin(a * 1.2) * 30 + i * 12, fl = Math.sin(T8(t) * 10 + i) * 5; vieleck(c, [[x - 12, y - fl], [x, y], [x + 12, y - fl], [x, y - 3]], TEAL, TEAL, 2); }
        // Menschen im Hunger: gebückte Schlange, geht langsam nach rechts
        for (let i = 0; i < 6; i++) { const x = 220 + i * 78 + T8(t) * 26, [jx, jy] = wackel(t, i); fig(c, x + jx, 462 + (i % 2) * 6 + jy, 120 - (i % 3) * 6, { silhouette: i % 2 ? TEAL : '#41555a', gang: T8(t) * 3.4 + i, gewand: i % 3 === 0 ? 'kleid' : 'mantel', frau: i % 3 === 0, kopf: i % 3 === 0 ? 'tuch' : 'schiebermuetze', arme: 'unten' }); }
        fig(c, 780 + T8(t) * 6, 470, 74, { silhouette: TEAL, gewand: 'hemd', kopf: null, arme: 'unten', gang: T8(t) * 2.5 });
        // Markt: Händlerin und Käufer
        const [jx, jy] = wackel(t, 9);
        fig(c, 1425 + jx, 470 + jy, 130, { silhouette: ROT, gewand: 'kleid', frau: true, kopf: 'tuch', arme: 'vor', armV: [0.2, -0.55 + 0.03 * Math.sin(T8(t) * 4)] });
        c.fillStyle = BRAUN; c.fillRect(1330, 420, 190, 50); c.strokeStyle = dunkler(BRAUN, 0.4); c.strokeRect(1330, 420, 190, 50);
        [[1210, '#41555a'], [1260, TEAL], [1620, '#41555a']].forEach(([x, f], i) => fig(c, x + Math.sin(T8(t) * 2 + i) * 2, 478, 118, { silhouette: f, gewand: i === 1 ? 'kleid' : 'mantel', frau: i === 1, kopf: i === 1 ? 'tuch' : 'schiebermuetze', arme: i === 0 ? 'vor' : 'unten', blick: i === 2 ? -1 : 1 }));
        pk(c, 1330, 438, 7, SENF);
    });
    abschluss(c, t);
}

// ---------- Dezember 1922: vier Fahnen werden eine ----------
function flagge(c, x, y, w, h, t, ph, farbe, zeichen) {
    const n = 12, wv = T8(t) * 6 + ph, hub = (i) => Math.sin(i * 0.6 - wv) * h * 0.05 * (i / n);
    c.save(); c.translate(3, 3); c.beginPath(); for (let i = 0; i <= n; i++) c.lineTo(x + w * i / n, y + hub(i)); for (let i = n; i >= 0; i--) c.lineTo(x + w * i / n, y + h + hub(i)); c.closePath(); c.fillStyle = 'rgba(30,20,10,.3)'; c.fill(); c.restore();
    c.beginPath(); for (let i = 0; i <= n; i++) c.lineTo(x + w * i / n, y + hub(i)); for (let i = n; i >= 0; i--) c.lineTo(x + w * i / n, y + h + hub(i)); c.closePath(); c.fillStyle = farbe; c.fill(); c.strokeStyle = dunkler(farbe, 0.4); c.lineWidth = 1.2; c.stroke();
    if (zeichen) { c.save(); c.translate(x + w / 2, y + h / 2 + hub(n / 2)); zeichen(c); c.restore(); }
}
function hammerSichel(c, s, farbe = SENF) {
    c.save(); c.scale(s, s);
    // Sichel: Bogen rechts herum, Spitze oben links, Griff unten links; darüber der Hammer mit Stiel nach rechts unten
    c.strokeStyle = farbe; c.lineCap = 'round'; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, 36, -1.1, 2.2); c.stroke();
    c.fillStyle = farbe; c.beginPath(); c.arc(0, 0, 41, -1.1, -2.0, true); c.arc(-2, -2, 31, -1.6, -1.1); c.closePath(); c.fill();
    c.lineWidth = 9; c.beginPath(); c.moveTo(-21, 29); c.lineTo(-36, 44); c.stroke();
    c.save(); c.rotate(-0.78); c.fillRect(-4.5, -26, 9, 76); c.fillRect(-17, -38, 34, 16); c.restore();
    c.restore();
}
function sssr(c, t) {
    papierGrund(c, '#e1c27a', 'sssr');
    c.save(); c.translate(512, 230); for (let i = 0; i < 28; i++) { c.rotate(PI2 / 28 + (i === 0 ? T8(t) * 0.01 : 0)); vieleck(c, [[0, 0], [1200, -34], [1200, 34]], i % 2 ? 'rgba(255,240,180,.35)' : 'rgba(0,0,0,0)'); } c.restore();
    prect(c, -10, 452, B + 20, 130, '#b8984f');
    const u = weich(3.2, 7.4, t), gross = weich(7, 9.2, t), namen = ['РСФСР', 'УССР', 'БССР', 'ЗСФСР'], x0 = [150, 360, 580, 790];
    if (gross < 0.98) for (let i = 0; i < 4; i++) {
        const x = lerp(x0[i], 512 - 130 + (i - 1.5) * 8, u), y = lerp(150 + (i % 2) * 20, 150, u), w = lerp(170, 260, u) * (1 - gross * 0.2);
        const a = 1 - gross; c.save(); c.globalAlpha = a;
        linie(c, [[x, y - 10], [x, 470]], TEAL, 5);
        flagge(c, x, y, w, w * 0.62, t, i * 1.1, ROT, (c) => { text(c, namen[i], 0, 0, namen[i].length > 4 ? 22 : 28, SENF); });
        c.restore();
    }
    if (gross > 0) {
        c.save(); c.globalAlpha = gross; c.translate(512, 250); const s = lerp(0.7, 1, gross); c.scale(s, s); c.translate(-512, -250);
        linie(c, [[250, 80], [250, 470]], TEAL, 7);
        flagge(c, 250, 90, 520, 320, t, 0, ROT, (c) => { c.translate(0, -34); hammerSichel(c, 1.7); text(c, 'СССР', 0, 120, 78, SENF, { sperr: 6 }); });
        c.restore();
    }
    // Menschen aus den Republiken schauen hinauf
    const typ = [['kleid', 'tuch', true, 'hoch'], ['mantel', 'schiebermuetze', false, 'hoch'], ['uniform', 'budjonowka', false, 'vor'], ['hemd', 'tuch', true, 'unten'], ['mantel', 'pelz', false, 'unten'], ['uniform', 'budjonowka', false, 'hoch'], ['kleid', 'tuch', true, 'vor'], ['hemd', 'schiebermuetze', false, 'hoch']];
    typ.forEach(([g, k, fr, a], i) => { const [jx, jy] = wackel(t, i); fig(c, 90 + i * 120 + jx, 478 + (i % 2) * 6 + jy, 120, { silhouette: i % 2 ? TEAL : '#41555a', gewand: g, kopf: k, frau: fr, arme: a, blick: i < 4 ? 1 : -1 }); });
    abschluss(c, t);
}

// ---------- Januar 1924: Lenins Tod, das erste Mausoleum ----------
function lenin(c, t) {
    const tt = T8(t);
    c.drawImage(ebene(E('lenin-bg'), (e) => {
        const g = e.createLinearGradient(0, 0, 0, 400); g.addColorStop(0, '#1f3a46'); g.addColorStop(1, '#7d9aa0'); e.fillStyle = g; e.fillRect(0, 0, B, 400);
        const z = zufall(2); for (let i = 0; i < 60; i++) { e.fillStyle = 'rgba(241,234,214,.6)'; e.fillRect(z(0, B), z(0, 160), 2, 2); }
        pk(e, 880, 90, 34, '#e9e2c0'); pk(e, 894, 84, 28, '#2a4552');
        e.fillStyle = '#dfe4e2'; e.fillRect(0, 400, B, H - 400);
        prect(e, -10, 250, B + 20, 150, '#6d2b24');
        for (let x = -10; x < B + 10; x += 28) { prect(e, x, 234, 16, 18, '#6d2b24'); e.fillStyle = '#eef2f0'; e.fillRect(x, 230, 16, 6); }
        e.fillStyle = 'rgba(0,0,0,.2)'; for (let x = 0; x < B; x += 40) e.fillRect(x, 340, 24, 6);
        prect(e, -10, 392, B + 20, 10, '#cfd6d4');
    }), 0, 0);
    turm(c, 512, 250, 64, 70, '#6d2b24', '#2d5a4a', true); turm(c, 190, 250, 50, 50, '#6d2b24', '#2d5a4a'); turm(c, 850, 250, 50, 56, '#6d2b24', '#2d5a4a');
    // Mausoleum aus Holz: gestufter Würfel mit Aufschrift
    prect(c, 372, 360, 280, 54, '#5a3a2a'); prect(c, 402, 326, 220, 40, '#6a4632'); prect(c, 432, 300, 160, 32, '#7a5238'); prect(c, 330, 410, 364, 12, '#4a3020');
    prect(c, 462, 372, 100, 42, TEAL);
    text(c, 'ЛЕНИН', 512, 316, 24, WEISS, { sperr: 3 });
    // Fahnen mit Trauerflor auf halbmast
    [250, 774].forEach((x, i) => { linie(c, [[x, 420], [x, 270]], TEAL, 4); const w = Math.sin(tt * 4 + i) * 3; pp(c, [[x, 310], [x + 62, 316 + w], [x + 62, 352 + w], [x, 346]], ROT); pp(c, [[x, 310], [x + 62, 316 + w], [x + 62, 324 + w], [x, 318]], '#1d1d1d'); });
    // Schlange der Trauernden zieht zum Eingang, Feuer wärmen
    for (let i = 0; i < 18; i++) {
        const u = ((i / 18 + tt * 0.012) % 1), x = lerp(1060, 540, u) + Math.sin(u * 7) * 18, y = lerp(520, 428, Math.pow(u, 0.8)) + Math.sin(u * 7) * 4, h = lerp(120, 56, Math.pow(u, 0.8));
        figur(c, x, y, h, { silhouette: i % 3 ? TEAL : '#2f4a52', gang: tt * 3 + i, gewand: i % 4 ? 'mantel' : 'kleid', frau: i % 4 === 0, kopf: i % 4 ? 'pelz' : 'tuch', arme: 'unten' });
    }
    [[860, 470, 1], [700, 440, 0.7], [250, 452, 0.9]].forEach(([x, y, s], i) => {
        prect(c, x - 20 * s, y, 40 * s, 12 * s, TEAL);
        for (let k = 0; k < 3; k++) { const h = (28 + ((Math.floor(tt * 8) + k * 3 + i) % 4) * 6) * s; pp(c, [[x - 14 * s + k * 12 * s, y], [x - 8 * s + k * 12 * s, y - h], [x + 2 * s + k * 12 * s, y]], k === 1 ? SENF : '#e07a2a'); }
        for (let k = 0; k < 4; k++) { const f = (tt * 0.3 + k / 4 + i * 0.2) % 1; c.save(); c.globalAlpha = 0.9 * (1 - f); pk(c, x + f * 30 * s, y - 40 * s - f * 100, (8 + f * 16) * s, '#2f3a3e'); c.restore(); }
    });
    // Schnee: Papierflocken, achtmal je Sekunde neu gesetzt
    const z = zufall(Math.floor(tt * 8) + 1); c.fillStyle = '#ffffff'; for (let i = 0; i < 70; i++) { const x = z(0, B), y = (z(0, H) + tt * 40) % H; c.fillRect(x, y, 3, 3); }
    abschluss(c, t);
}

// ---------- 1924: Stalin und Trotzki, der leere Sessel ----------
function sessel(c, x, y, sitz) {      // Fußpunkt (x, y); sitz = Höhe der Sitzfläche über dem Boden
    pp(c, [[x - 70, y - 220], [x + 70, y - 220], [x + 80, y - 120], [x - 80, y - 120]], '#5a3a2a');
    pp(c, [[x - 60, y - 210], [x + 60, y - 210], [x + 66, y - 130], [x - 66, y - 130]], '#7a2a22');
    prect(c, x - 96, y - 130, 26, 100, '#4a3020'); prect(c, x + 70, y - 130, 26, 100, '#4a3020');
}
function kampf(c, t) {
    const tt = T8(t);
    c.drawImage(ebene(E('kampf-bg'), (e) => {
        e.fillStyle = '#31484e'; e.fillRect(0, 0, B, H);
        for (let i = 0; i < 18; i++) { e.fillStyle = i % 2 ? '#2c4248' : '#35505a'; e.fillRect(i * 60, 0, 30, 400); }
        e.fillStyle = '#c9a85a'; e.fillRect(0, 400, B, H - 400); e.fillStyle = '#a98a42'; e.fillRect(0, 400, B, 10);
        vieleck(e, [[-10, 90], [1040, 40], [1040, 90], [-10, 140]], ROT);
    }), 0, 0);
    // leerer Bilderrahmen mit Trauerflor
    prect(c, 430, 70, 164, 190, '#4a3020'); prect(c, 444, 84, 136, 162, '#e3cf9a'); pp(c, [[430, 70], [480, 70], [430, 120]], '#1d1d1d');
    sessel(c, 512, 470, 0);
    const gehT = rampe(4, 7.6, t), setzT = rampe(7.6, 9, t), wegT = rampe(8, 14, t);
    // Trotzki geht erst auf den Sessel zu, bleibt stehen und verlässt dann den Raum
    const trx = t < 8 ? lerp(220, 360, gehT) : lerp(360, -120, wegT), tY = 472, hh = 280;
    const [jx, jy] = wackel(t, 1);
    fig(c, trx + jx, tY + jy, hh, { gewand: 'anzug', farbe: '#2a2a32', farbe2: '#c9a24a', hose: '#2a2a32', haar: '#2b2724', bart: '#3a3633', bartKurz: true, kopf: null, arme: t < 8 ? 'zeigt' : 'unten', gang: (gehT > 0 && gehT < 1) || t > 8 ? tt * 3.4 : undefined, blick: t < 8 ? 1 : -1 });
    const gx = trx + (t < 8 ? 1 : -1) * hh * 0.032 * (t < 8 ? 1 : -1);
    c.strokeStyle = '#1a1a1a'; c.lineWidth = 1.4; [0.03, 0.065].forEach(d => { c.beginPath(); c.arc(trx + (t < 8 ? 1 : -1) * hh * d, tY - hh * 0.924, hh * 0.017, 0, PI2); c.stroke(); });
    // Stalin tritt heran und setzt sich
    const stx = lerp(840, 580, gehT), sitzY = lerp(472, 536, setzT);
    const [kx, ky] = wackel(t, 4);
    fig(c, lerp(stx, 512, setzT) + kx, sitzY + ky, hh, { gewand: 'uniform', farbe: '#7a7a58', farbe2: '#5a5a40', hose: '#2a2a2c', haar: '#1c1a18', schnurr: '#1c1a18', kopf: null, arme: setzT > 0.5 ? 'hueften' : 'unten', riemen: false, gang: gehT > 0 && gehT < 1 ? tt * 3.4 : undefined, blick: setzT > 0 ? 1 : -1 });
    // Sitzfläche und Armlehnen vor den Beinen
    if (setzT > 0.05) { prect(c, 430, 392, 164, 200, '#7a2a22'); prect(c, 416, 352, 28, 240, '#4a3020'); prect(c, 580, 352, 28, 240, '#4a3020'); }
    text(c, '1924', 130, 112, 54, WEISS);
    abschluss(c, t);
}

export default {
    id: 'sssr',
    plakat: { szene: 'sssr', t: 9 },
    szenen: { moskva, voyna, nep, sssr, lenin, kampf },
};
