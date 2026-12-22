// Sendung „Реклама“ (19:25) – drei Werbespots, jeder in eigenem Stil: Kwas „Бульк“ als sowjetisches Lithoplakat, Waschpulver „Медведь“
// als bunter Trickfilm, Sofa „Лень“ als schläfrige Luxuswerbung. Dazwischen ein Pop-Art-Blitz „Nur heute“. Alle Produkte erfunden.
import { B, H, ebene, zufall, weich, rampe, lerp, klemm, misch, dunkler, heller, mitAlpha, verlauf, schein, linie, kreis, vieleck, rund, schrift } from './pinsel.js';
import { buste, arm, sprechen, spricht } from './tv1_figuren.js';

const _s = { id: null, t0: 0 };
function lok(szene, t) {
    if (!szene) return t;
    if (_s.id !== szene.id || t < _s.t0) { _s.id = szene.id; _s.t0 = t; }
    return t - _s.t0;
}
const mund = (t, szene, name, ph = 0) => sprechen(t, !!szene && !spricht(szene, name), ph);
const stern = (c, x, y, r, n, innen, drehung, farbe) => { c.beginPath(); for (let i = 0; i < n * 2; i++) { const a = drehung + i * Math.PI / n, rr = i % 2 ? r * innen : r; c.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } c.closePath(); c.fillStyle = farbe; c.fill(); };
const punkte = (c, x, y, w, h, abst, r, farbe, alpha = 0.2) => { c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); c.fillStyle = farbe; c.globalAlpha = alpha; c.beginPath(); for (let j = 0, yy = y; yy < y + h + abst; yy += abst * 0.87, j++) for (let xx = x + (j % 2) * abst / 2; xx < x + w + abst; xx += abst) { c.moveTo(xx + r, yy); c.arc(xx, yy, r, 0, 7); } c.fill(); c.restore(); };

// ======================= Spot 1: Kwas (Lithoplakat) =======================
const LP = { creme: '#f2e2b6', rot: '#c0301f', gruen: '#1f4a37', senf: '#e0a82e', braun: '#5a2f16', tinte: '#2a1c14' };
function plakatGrund(c, t) {
    c.drawImage(ebene('reklama-plakat', (g) => {
        g.fillStyle = LP.creme; g.fillRect(0, 0, B, H);
        for (let i = 0; i < 28; i++) { g.fillStyle = i % 2 ? '#ecd49a' : '#f6e9c4'; g.beginPath(); g.moveTo(512, 270); const a0 = i / 28 * Math.PI * 2, a1 = (i + 1) / 28 * Math.PI * 2; g.lineTo(512 + Math.cos(a0) * 1200, 270 + Math.sin(a0) * 1200); g.lineTo(512 + Math.cos(a1) * 1200, 270 + Math.sin(a1) * 1200); g.fill(); }
        punkte(g, 0, 0, B, H, 9, 1.8, '#8a5a2a', 0.18);
        g.strokeStyle = LP.gruen; g.lineWidth = 16; g.strokeRect(10, 10, B - 20, H - 20); g.lineWidth = 3; g.strokeRect(30, 30, B - 60, H - 60);
    }), 0, 0);
}
function flasche(c, x, y, h, t, o = {}) {      // (x, y) Fuß; Bernsteinflasche mit Etikett
    const w = h * 0.3, farbe = o.farbe || '#6a3b14';
    c.save(); c.translate(x, y); if (o.dreh) c.rotate(o.dreh);
    c.beginPath(); c.moveTo(-w / 2, 0); c.lineTo(-w / 2, -h * 0.55); c.quadraticCurveTo(-w / 2, -h * 0.68, -w * 0.18, -h * 0.76); c.lineTo(-w * 0.18, -h * 0.93); c.lineTo(w * 0.18, -h * 0.93); c.lineTo(w * 0.18, -h * 0.76); c.quadraticCurveTo(w / 2, -h * 0.68, w / 2, -h * 0.55); c.lineTo(w / 2, 0); c.closePath();
    const g = c.createLinearGradient(-w / 2, 0, w / 2, 0); g.addColorStop(0, dunkler(farbe, 0.25)); g.addColorStop(0.35, heller(farbe, 0.2)); g.addColorStop(1, dunkler(farbe, 0.3)); c.fillStyle = g; c.fill();
    c.strokeStyle = LP.tinte; c.lineWidth = 3; c.stroke();
    c.fillStyle = '#c9a24a'; c.fillRect(-w * 0.2, -h * 0.97, w * 0.4, h * 0.05); c.strokeRect(-w * 0.2, -h * 0.97, w * 0.4, h * 0.05);
    c.fillStyle = o.etikett || LP.creme; c.fillRect(-w / 2, -h * 0.5, w, h * 0.3); c.strokeRect(-w / 2, -h * 0.5, w, h * 0.3);
    if (o.text) { c.fillStyle = LP.rot; c.fillRect(-w / 2, -h * 0.5, w, h * 0.06); schrift(c, o.text, 0, -h * 0.31, h * 0.085, LP.tinte, { font: 'Playfair Display', dick: 800 }); }
    c.fillStyle = 'rgba(255,255,255,.35)'; c.fillRect(-w * 0.36, -h * 0.17, w * 0.08, -h * 0.35 * (o.text ? 0 : 1));
    c.restore();
}
function kruege(c, x, y, s, t, o = {}) {
    c.fillStyle = '#d8ecf2'; c.beginPath(); c.roundRect(x - s * 0.4, y - s * 0.7, s * 0.8, s * 0.7, 6); c.fill(); c.strokeStyle = LP.tinte; c.lineWidth = 3; c.stroke();
    c.fillStyle = LP.senf; c.fillRect(x - s * 0.34, y - s * 0.55, s * 0.68, s * 0.5);
    c.beginPath(); c.arc(x + s * 0.5, y - s * 0.38, s * 0.22, -1.5, 1.5); c.lineWidth = 7; c.stroke();
    c.fillStyle = '#fff'; [[-0.28, 0], [-0.1, -0.06], [0.1, -0.02], [0.28, -0.05]].forEach(([dx, dy]) => { c.beginPath(); c.arc(x + dx * s, y - s * 0.74 + dy * s, s * 0.14, 0, 7); c.fill(); });
}
function schneemann(c, x, y, s, t) {
    const z = Math.sin(t * 22) * 2;
    c.save(); c.translate(x + z, y);
    kreis(c, 0, -0.5 * s, 0.55 * s, '#f6fbff'); kreis(c, 0, -1.3 * s, 0.4 * s, '#f6fbff'); c.strokeStyle = LP.tinte; c.lineWidth = 3;
    [[0, -0.5, 0.55], [0, -1.3, 0.4]].forEach(([a, b, r]) => { c.beginPath(); c.arc(a * s, b * s, r * s, 0, 7); c.stroke(); });
    [-1, 1].forEach(d => { kreis(c, d * 0.15 * s, -1.37 * s, 0.045 * s, LP.tinte); });
    vieleck(c, [[0, -1.3 * s], [0.34 * s, -1.26 * s], [0, -1.22 * s]], '#e07a1f');
    c.beginPath(); c.moveTo(-0.14 * s, -1.14 * s); c.quadraticCurveTo(0, -1.2 * s, 0.14 * s, -1.14 * s); c.stroke();
    [-1, 1].forEach(d => { c.fillStyle = 'rgba(80,140,230,.45)'; c.beginPath(); c.arc(d * 0.24 * s, -1.22 * s, 0.07 * s, 0, 7); c.fill(); });
    c.fillStyle = LP.rot; c.fillRect(-0.4 * s, -1.0 * s, 0.8 * s, 0.1 * s); c.fillRect(0.15 * s, -1.0 * s, 0.12 * s, 0.4 * s);
    c.fillStyle = LP.tinte; c.fillRect(-0.3 * s, -1.85 * s, 0.6 * s, 0.1 * s); c.fillRect(-0.2 * s, -2.2 * s, 0.4 * s, 0.4 * s);
    linie(c, [[-0.5 * s, -0.7 * s], [-0.9 * s, -0.95 * s]], '#5a3a1a', 5); linie(c, [[0.5 * s, -0.7 * s], [0.9 * s, -0.95 * s]], '#5a3a1a', 5);
    c.restore();
}
function kvas(c, t, szene) {
    const lt = lok(szene, t), id = (szene && szene.id) || 'kvas1';
    plakatGrund(c, t);
    // Titel im Plakatstil
    c.save(); c.translate(512, 80); c.rotate(-0.025); schrift(c, 'КВАС «БУЛЬК»', 4, 4, 76, LP.tinte, { font: 'Playfair Display', dick: 800, sperr: 2 }); schrift(c, 'КВАС «БУЛЬК»', 0, 0, 76, LP.rot, { font: 'Playfair Display', dick: 800, sperr: 2 }); c.restore();
    // Flasche
    const wipp = Math.sin(t * 2) * 0.01;
    flasche(c, 512, 440, 330, t, { text: 'БУЛЬК', dreh: wipp });
    // Blasen steigen
    c.fillStyle = 'rgba(255,255,255,.8)'; c.strokeStyle = LP.tinte; c.lineWidth = 1.5;
    for (let i = 0; i < 9; i++) { const f = (t * 0.5 + i * 0.37) % 1, x = 512 + Math.sin(i * 2.1 + t) * 12 + (i - 4) * 4, y = 330 - f * 190; c.globalAlpha = 1 - f * 0.8; c.beginPath(); c.arc(x, y, 4 + (i % 3) * 2, 0, 7); c.fill(); c.stroke(); } c.globalAlpha = 1;
    // Wassertropfen
    c.fillStyle = 'rgba(210,235,245,.85)'; for (let i = 0; i < 5; i++) { const f = (t * 0.25 + i * 0.2) % 1; c.beginPath(); c.ellipse(512 - 36 + i * 17, 270 + f * 110, 3, 5, 0, 0, 7); c.fill(); }
    if (id === 'kvas1') {
        // Mann mit Mütze und Krug (Plakatfarben)
        const gx = 840, gy = 230, s = 74;
        buste(c, gx, gy, s, { t, frisur: 'kurz', haar: '#3a2a1c', haut: '#e6b184', kleid: LP.rot, hemd: '#f2e2b6', mund: mund(t, szene, 'Диктор', 0), laune: 1, brauen: 0.6, blick: -0.8, phase: 1 });
        c.save(); c.translate(gx - 4, gy - 0.82 * s); c.fillStyle = LP.gruen; c.beginPath(); c.ellipse(0, 0, 0.9 * s, 0.34 * s, 0, 3.14, 6.28); c.fill(); c.fillRect(-0.9 * s, -2, 1.8 * s, 12); c.restore();
        arm(c, gx - 1.6 * s, gy + 1.8 * s, 705, 330 + Math.sin(t * 2) * 6, 40, LP.rot, '#e6b184', 40); kruege(c, 695, 360 + Math.sin(t * 2) * 6, 80, t);
    } else {
        // links lässt der Limonade die Luft raus, rechts friert der Schneemann
        const l = weich(0, 1.2, lt);
        flasche(c, 250, 440, 220, t, { farbe: '#9cc84a', etikett: '#fff0a0', text: 'ЛИМОНАД', dreh: -0.3 * l });
        c.fillStyle = 'rgba(100,160,255,.9)'; for (let i = 0; i < 3; i++) { const f = (t * 0.8 + i * 0.33) % 1; c.beginPath(); c.ellipse(285 + i * 6, 255 + f * 60, 4, 7, 0, 0, 7); c.fill(); }
        schneemann(c, 800, 440, 120, t);
        // Eiszapfen und Schneeflocken über dem Kwas, der trotzdem kälter ist
        c.fillStyle = '#ffffff'; for (let i = 0; i < 20; i++) { const f = (t * 0.3 + i * 0.37) % 1; c.globalAlpha = 0.8; c.beginPath(); c.arc(((i * 97) % 1000) + 12 + Math.sin(t + i) * 8, 110 + f * 330, 3 + (i % 3), 0, 7); c.fill(); } c.globalAlpha = 1;
    }
}
// ======================= Aktionsblitz =======================
function akciya(c, t, szene) {
    const lt = lok(szene, t);
    c.fillStyle = '#e0267a'; c.fillRect(0, 0, B, H);
    c.save(); c.translate(512, 250); c.rotate(t * 0.12); for (let i = 0; i < 24; i++) { c.rotate(Math.PI / 12); c.fillStyle = i % 2 ? '#ff4d9a' : '#c91d6a'; c.beginPath(); c.moveTo(0, 0); c.lineTo(1100, -110); c.lineTo(1100, 110); c.fill(); } c.restore();
    punkte(c, 0, 0, B, H, 12, 3, '#ffd23a', 0.35);
    // Riesenstern
    const puls = 1 + Math.sin(t * 5) * 0.04, ein = weich(0, 0.5, lt);
    c.save(); c.translate(512, 235); c.scale(puls * (0.3 + 0.7 * ein), puls * (0.3 + 0.7 * ein)); c.rotate(Math.sin(t * 2) * 0.04);
    stern(c, 7, 9, 300, 14, 0.78, 0, '#12121a'); stern(c, 0, 0, 300, 14, 0.78, 0, '#ffe23a'); stern(c, 0, 0, 262, 14, 0.78, 0, '#ffd000'); c.restore();
    c.save(); c.translate(512, 232); c.rotate(-0.06); c.globalAlpha = ein;
    schrift(c, 'ТОЛЬКО', 5, -64, 90, '#12121a', { font: 'Manrope', dick: 800 }); schrift(c, 'ТОЛЬКО', 0, -68, 90, '#e0267a', { font: 'Manrope', dick: 800 });
    schrift(c, 'СЕГОДНЯ!', 5, 38, 100, '#12121a', { font: 'Manrope', dick: 800 }); schrift(c, 'СЕГОДНЯ!', 0, 34, 100, '#ffffff', { font: 'Manrope', dick: 800 }); c.restore();
    // zwei Flaschen: die zweite plumpst herein
    flasche(c, 150, 436, 250, t, { text: 'БУЛЬК' });
    const fall = klemm((lt - 0.8) / 0.6), y2 = lerp(-200, 436, fall * fall) - (fall >= 1 ? Math.abs(Math.sin((lt - 1.4) * 7)) * 22 * Math.exp(-(lt - 1.4) * 2) : 0);
    flasche(c, 874, y2, 250, t, { text: 'БУЛЬК', dreh: 0.1 * (1 - fall) });
    // Band „БЕСПЛАТНО“
    const w = weich(1.6, 2.2, lt); c.save(); c.translate(874, 300); c.rotate(-0.25); c.scale(w, w); c.fillStyle = '#12121a'; c.fillRect(-110, -26, 220, 54); c.fillStyle = '#35e07a'; c.fillRect(-114, -30, 220, 54); schrift(c, 'БЕСПЛАТНО', -4, -3, 30, '#12121a', { font: 'Manrope', dick: 800 }); c.restore();
    for (let i = 0; i < 6; i++) { const a = (t * 1.5 + i) % 3.14, x = 120 + i * 160 + Math.sin(i) * 30, y = 70 + (i % 2) * 330; stern(c, x, y, 14 + 6 * Math.sin(t * 4 + i), 4, 0.3, 0, '#ffffff'); }
}
// ======================= Spot 2: Waschpulver (bunter Trickfilm) =======================
function waescheTrickfilm(c, t) {
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#cfeaf5'], [1, '#e9f6ef']]); c.fillRect(0, 0, B, H);
    c.fillStyle = 'rgba(255,255,255,.7)'; for (let i = 0; i < 12; i++) kreis(c, 40 + i * 90, 40 + (i % 3) * 30, 14, 'rgba(255,255,255,.55)');
    c.fillStyle = '#b9d9cf'; c.fillRect(0, 410, B, 40);
    // Wäscheleine
    linie(c, [[0, 70], [512, 110], [B, 66]], '#555', 3);
    ['#f2c230', '#e0527a', '#3a86d4', '#4aa84a', '#fff'].forEach((f, i) => { const x = 110 + i * 200, sw = Math.sin(t * 1.5 + i) * 4; vieleck(c, [[x, 82 + i % 2 * 8], [x + 44, 86 + i % 2 * 8], [x + 40 + sw, 140], [x + 4 + sw, 138]], f); });
}
function pyatno(c, t, szene) {
    const lt = lok(szene, t), id = (szene && szene.id) || 'pyatno1', zwei = id === 'pyatno2';
    waescheTrickfilm(c, t);
    const gl = zwei ? weich(2.6, 3.4, lt) : 0, s = 88, px = 360, py = 220;
    buste(c, px, py, s, { t, frisur: 'seite', haar: '#5a3a22', kleid: '#f3f3f6', hemd: '#ffffff', schultern: 1.05, mund: zwei ? lerp(0.15, 0.3, gl) + 0 : 0.85, laune: lerp(-1, 1, gl), brauen: lerp(1, 0.1, gl), blick: 0.3, phase: 2, brille: zwei ? undefined : undefined });
    // Tränen
    if (!gl) { c.fillStyle = '#7ec8ff'; [-1, 1].forEach(d => { for (let i = 0; i < 2; i++) { const f = (t * 1.2 + i * 0.5) % 1; c.beginPath(); c.ellipse(px + d * 0.4 * s, py + 0.05 * s + f * 0.8 * s, 6, 10, 0, 0, 7); c.fill(); } }); }
    // Fleck auf dem Hemd: riesig, glänzend, schrumpft am Ende
    const sc = 1 - (zwei ? weich(2.8, 4.2, lt) : 0) * 0.97;
    c.save(); c.translate(px + 10, py + 1.9 * s); c.scale(sc * (1 + Math.sin(t * 6) * 0.03), sc);
    c.beginPath(); for (let i = 0; i < 18; i++) { const a = i / 18 * 6.28, r = 62 + Math.sin(a * 3 + 1) * 14 + Math.cos(a * 5) * 8; c.lineTo(Math.cos(a) * r * 1.2, Math.sin(a) * r * 0.9); } c.closePath(); c.fillStyle = '#c4281f'; c.fill();
    c.beginPath(); c.ellipse(-20, -20, 18, 10, -0.5, 0, 7); c.fillStyle = 'rgba(255,255,255,.4)'; c.fill(); c.restore();
    // Hände hoch / zeigt auf Fleck
    arm(c, px + 1.5 * s, py + 1.7 * s, px + 70, py + 2.15 * s, 38, '#f3f3f6', '#e9b98a', 24, true); arm(c, px - 1.5 * s, py + 1.7 * s, px - 1.9 * s, py + 0.2 * s, 38, '#f3f3f6', '#e9b98a', -30);
    if (zwei) {      // Packung saust herein
        const f = weich(0.2, 1.1, lt), x = lerp(1150, 780, f), y = 250 + Math.sin(t * 3) * 10 - (1 - f) * 40;
        c.save(); c.translate(x, y); c.rotate((1 - f) * 0.5 + Math.sin(t * 2) * 0.03);
        c.fillStyle = '#12121a'; c.fillRect(-92, -150, 190, 290);
        c.fillStyle = '#2a6fd0'; c.fillRect(-100, -158, 190, 290); c.fillStyle = '#fff'; c.fillRect(-100, -60, 190, 80);
        // Bärengesicht
        kreis(c, -5, -92, 40, '#7a4a28'); kreis(c, -40, -122, 14, '#7a4a28'); kreis(c, 30, -122, 14, '#7a4a28'); kreis(c, -5, -82, 20, '#e8c493'); kreis(c, -5, -88, 6, '#222'); kreis(c, -20, -102, 5, '#222'); kreis(c, 10, -102, 5, '#222');
        schrift(c, 'МЕДВЕДЬ', -5, -20, 30, '#2a6fd0', { font: 'Manrope', dick: 800 }); schrift(c, 'порошок', -5, 60, 26, '#ffffff', { font: 'Manrope', dick: 600 }); schrift(c, '★ ★ ★', -5, 100, 24, '#ffd23a', { font: 'Manrope', dick: 800 });
        c.restore();
        if (lt > 2.6) for (let i = 0; i < 9; i++) { const a = i / 9 * 6.28 + t, f = (lt - 2.6) * 0.9; stern(c, px + 10 + Math.cos(a) * (40 + f * 60), py + 1.9 * s + Math.sin(a) * (30 + f * 40), 12 + 5 * Math.sin(t * 8 + i), 4, 0.3, 0, '#ffffff'); }
    }
}
function maschine(c, x, y, t, zeit) {
    c.save(); c.translate(x, y);
    c.fillStyle = 'rgba(0,0,0,.15)'; c.beginPath(); c.ellipse(0, 190, 230, 18, 0, 0, 7); c.fill();
    c.fillStyle = '#9fb3c8'; c.beginPath(); c.roundRect(-190, -200, 380, 400, 22); c.fill(); c.fillStyle = '#f1f5f9'; c.beginPath(); c.roundRect(-196, -206, 380, 400, 22); c.fill(); c.strokeStyle = '#a9b6c4'; c.lineWidth = 3; c.stroke();
    c.fillStyle = '#dde6ee'; c.fillRect(-196, -150, 380, 6);
    kreis(c, 130, -178, 14, '#c3ced9'); kreis(c, 130, -178, 8, '#2a6fd0'); kreis(c, 90, -178, 10, '#c3ced9');
    c.fillStyle = '#0c1a2a'; c.beginPath(); c.roundRect(-160, -194, 120, 36, 6); c.fill(); schrift(c, zeit, -100, -176, 28, '#39ff8a', { font: 'Manrope', dick: 800, sperr: 3 });
    c.restore();
}
function baer(c, x, y, s, t, o = {}) {
    c.save(); c.translate(x, y);
    [-1, 1].forEach(d => { kreis(c, d * 0.7 * s, -0.7 * s, 0.28 * s, '#7a4a28'); kreis(c, d * 0.7 * s, -0.7 * s, 0.14 * s, '#c58a5a'); });
    kreis(c, 0, 0, 0.95 * s, '#8a5530', 0.9 * s); kreis(c, 0, 0.3 * s, 0.45 * s, '#e8c493', 0.34 * s); kreis(c, 0, 0.12 * s, 0.14 * s, '#2a1a12', 0.1 * s);
    const bl = ((t + 2) % 4) < 0.13 ? 0.15 : 1;
    [-1, 1].forEach(d => { c.beginPath(); c.ellipse(d * 0.36 * s, -0.12 * s, 0.1 * s, 0.1 * s * bl, 0, 0, 7); c.fillStyle = '#17110c'; c.fill(); if (bl > 0.5) kreis(c, d * 0.36 * s - 0.03 * s, -0.16 * s, 0.03 * s, '#fff'); });
    c.strokeStyle = '#2a1a12'; c.lineWidth = 0.05 * s; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0.3 * s); c.lineTo(0, 0.4 * s); c.moveTo(-0.22 * s, 0.42 * s); c.quadraticCurveTo(0, 0.62 * s, 0.22 * s, 0.42 * s); c.stroke();
    // Duschhaube und Seifenschaum-Bart
    c.beginPath(); c.ellipse(0, -0.62 * s, 0.72 * s, 0.3 * s, 0, 3.14, 6.28); c.fillStyle = '#ff8ab4'; c.fill(); for (let i = 0; i < 6; i++) kreis(c, -0.6 * s + i * 0.24 * s, -0.62 * s, 0.1 * s, '#ff8ab4');
    for (let i = 0; i < 7; i++) kreis(c, -0.4 * s + i * 0.13 * s, 0.62 * s + Math.sin(i * 2) * 0.05 * s, 0.14 * s, '#ffffff');
    c.restore();
}
function trommel(c, x, y, r, t, tempo) {
    c.save(); c.beginPath(); c.arc(x, y, r, 0, 7); c.clip();
    c.fillStyle = '#2a4660'; c.fillRect(x - r, y - r, 2 * r, 2 * r);
    const cols = ['#e0527a', '#f2c230', '#3a86d4', '#4aa84a', '#ffffff', '#ff8a2a'];
    for (let i = 0; i < 9; i++) { const a = t * tempo + i * 0.7, rr = r * (0.3 + 0.45 * ((i * 37) % 10) / 10); c.fillStyle = cols[i % 6]; c.save(); c.translate(x + Math.cos(a) * rr, y + Math.sin(a) * rr); c.rotate(a * 2); c.fillRect(-16, -12, 32, 24); c.restore(); }
    for (let i = 0; i < 14; i++) { const f = (t * 0.7 + i * 0.31) % 1; c.fillStyle = 'rgba(255,255,255,.55)'; c.beginPath(); c.arc(x + Math.sin(i * 7.3) * r * 0.8, y + r * 0.8 - f * r * 1.6, 5 + (i % 4) * 3, 0, 7); c.fill(); }
    c.restore();
}
function medved(c, t, szene) {
    const lt = lok(szene, t), id = (szene && szene.id) || 'medved1', zwei = id === 'medved2';
    waescheTrickfilm(c, t);
    const sec = zwei ? 0 : Math.max(0, 59 - Math.floor(lt * 14)), zeit = '0:' + String(sec).padStart(2, '0');
    const x = 512, y = 235, auf = zwei ? weich(0.3, 1.0, lt) : 0;
    maschine(c, x, y, t, zeit);
    // Tür: Glas, Trommel, Rand
    const dx = x - 6, dy = y + 20;
    kreis(c, dx, dy, 150, '#8fa3b6'); kreis(c, dx, dy, 138, '#c9d4de');
    if (!zwei) {
        trommel(c, dx, dy, 124, t, 7); kreis(c, dx - 40, dy - 50, 22, 'rgba(255,255,255,.3)');
        if (lt > 2.2) { const a = weich(2.2, 3.0, lt) * 0.9; c.save(); c.globalAlpha = a; kreis(c, dx - 26, dy - 10, 8, '#fff7c0'); kreis(c, dx + 26, dy - 10, 8, '#fff7c0'); kreis(c, dx - 26, dy - 10, 3.5, '#111'); kreis(c, dx + 26, dy - 10, 3.5, '#111'); c.restore(); }
    } else {
        c.save(); c.beginPath(); c.arc(dx, dy, 124, 0, 7); c.clip(); c.fillStyle = '#2a4660'; c.fillRect(dx - 124, dy - 124, 248, 248); c.fillStyle = '#e6f2fa'; for (let i = 0; i < 12; i++) kreis(c, dx - 90 + (i % 4) * 60, dy + 70 - Math.floor(i / 4) * 20, 26, '#e6f2fa');
        baer(c, dx, dy + 18 - (1 - auf) * 30, 62, t); c.restore();
        // Tür schwingt links auf
        c.save(); c.translate(dx - 138, dy); c.scale(1 - auf * 0.8, 1); c.beginPath(); c.arc(138, 0, 140, 0, 7); c.fillStyle = 'rgba(190,215,235,.55)'; c.fill(); c.strokeStyle = '#8fa3b6'; c.lineWidth = 12; c.stroke(); c.restore();
        // Daumen hoch
        const dh = weich(0.9, 1.5, lt); c.save(); c.translate(dx + 98, dy + 40 - (1 - dh) * 20); c.globalAlpha = dh; kreis(c, 0, 0, 24, '#8a5530'); c.fillStyle = '#8a5530'; c.beginPath(); c.roundRect(-8, -50, 16, 40, 8); c.fill(); c.restore();
        for (let i = 0; i < 7; i++) { const f = (t * 0.8 + i / 7) % 1; c.globalAlpha = 1 - f; kreis(c, dx - 90 + i * 30, dy - 130 - f * 70, 8 + (i % 3) * 4, 'rgba(255,255,255,.9)'); } c.globalAlpha = 1;
        schrift(c, 'ВСЁ', 170, 190, 54, '#2a6fd0', { font: 'Manrope', dick: 800, sperr: 2 }); schrift(c, 'ЧИСТО!', 170, 250, 54, '#2a6fd0', { font: 'Manrope', dick: 800, sperr: 2 });
    }
    kreis(c, dx, dy, 150, 'rgba(255,255,255,0)'); c.strokeStyle = '#9fb3c8'; c.lineWidth = 12; c.beginPath(); c.arc(dx, dy, 144, 0, 7); c.stroke();
}
// ======================= Spot 3: Sofa „Лень“ (schläfrige Luxuswerbung) =======================
function sofa(c, x, y, w, t, o = {}) {      // Fußmitte (x, y); teil 'hinten' | 'vorn' | beides
    const stoff = o.stoff || '#2a8a8f', sw = w;
    c.save(); c.translate(x, y);
    if (o.teil !== 'vorn') {
    c.fillStyle = 'rgba(0,0,0,.3)'; c.beginPath(); c.ellipse(0, 4, sw * 0.58, 14, 0, 0, 7); c.fill();
    c.fillStyle = '#4a3326'; [-1, 1].forEach(d => c.fillRect(d * sw * 0.45 - 8, -20, 16, 22));
    c.beginPath(); c.roundRect(-sw / 2, -sw * 0.26, sw, sw * 0.17, 12); c.fillStyle = dunkler(stoff, 0.2); c.fill();
    c.beginPath(); c.roundRect(-sw / 2 + 10, -sw * 0.56, sw - 20, sw * 0.38, 40); c.fillStyle = stoff; c.fill();
    c.fillStyle = mitAlpha('#ffffff', 0.08); c.beginPath(); c.roundRect(-sw / 2 + 24, -sw * 0.52, sw - 48, sw * 0.1, 30); c.fill();
    }
    if (o.teil === 'hinten') { c.restore(); return; }
    c.beginPath(); c.roundRect(-sw / 2 + 4, -sw * 0.24, sw - 8, sw * 0.2, 26); c.fillStyle = heller(stoff, 0.08); c.fill();   // Sitzpolster
    [-1, 1].forEach(d => { c.beginPath(); c.roundRect(d > 0 ? sw / 2 - 40 : -sw / 2 - 6, -sw * 0.42, 46, sw * 0.4, 22); c.fillStyle = dunkler(stoff, 0.08); c.fill(); });  // Armlehnen
    for (let i = 1; i < 3; i++) { c.strokeStyle = 'rgba(0,0,0,.25)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-sw / 2 + i * sw / 3, -sw * 0.24); c.lineTo(-sw / 2 + i * sw / 3, -sw * 0.06); c.stroke(); }
    if (o.kissen !== false) [[-sw * 0.3, '#f0c04a'], [sw * 0.3, '#e0527a']].forEach(([px, f]) => { c.save(); c.translate(px, -sw * 0.3); c.rotate(px < 0 ? -0.15 : 0.15); c.beginPath(); c.roundRect(-34, -34, 68, 68, 18); c.fillStyle = f; c.fill(); c.restore(); });
    c.restore();
}
function raumNoir(c, t, hell = 0) {
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#22143a'], [1, '#3a2850']]); c.fillRect(0, 0, B, H);
    c.fillStyle = '#2a1c40'; c.fillRect(0, 380, B, 70);
    for (let i = 0; i < 8; i++) { c.fillStyle = 'rgba(255,200,230,.03)'; c.fillRect(i * 140, 0, 50, 380); }
    // Lichtkegel
    c.fillStyle = 'rgba(255,230,190,.10)'; c.beginPath(); c.moveTo(430, 0); c.lineTo(594, 0); c.lineTo(760, 430); c.lineTo(264, 430); c.fill();
    c.fillStyle = '#4a2a5e'; c.beginPath(); c.ellipse(512, 436, 330, 30, 0, 0, 7); c.fill();
    schein(c, 512, 40, 260, '#ffd9a0', 0.35 + hell);
}
function schlafwolke(c, x, y, s, t, mood) {
    c.save(); c.translate(x, y + Math.sin(t * 1.4) * 6);
    [[-0.6, 0.1, 0.5], [-0.15, -0.25, 0.62], [0.4, -0.05, 0.55], [0.75, 0.2, 0.38], [-0.9, 0.3, 0.3]].forEach(([dx, dy, r]) => kreis(c, dx * s, dy * s, r * s, '#f5f8ff'));
    c.fillStyle = 'rgba(190,205,235,.6)'; c.beginPath(); c.ellipse(0, 0.4 * s, 1.0 * s, 0.22 * s, 0, 0, 7); c.fill();
    [-1, 1].forEach(d => { kreis(c, d * 0.28 * s, 0.0, 0.07 * s, '#223'); });
    c.strokeStyle = '#223'; c.lineWidth = 0.05 * s; c.lineCap = 'round'; c.beginPath(); c.arc(0, 0.28 * s, 0.12 * s, 3.4, 6.0); c.stroke();
    c.fillStyle = '#7ec8ff'; const f = (t * 1.2) % 1; c.beginPath(); c.ellipse(0.4 * s, 0.1 * s + f * 0.4 * s, 0.05 * s, 0.09 * s, 0, 0, 7); c.fill();
    c.restore();
}
function divan(c, t, szene) {
    const lt = lok(szene, t), id = (szene && szene.id) || 'divan1', zwei = id === 'divan2';
    raumNoir(c, t);
    // Titel in Schreibschrift
    c.save(); c.globalAlpha = weich(0, 1.2, lt); schrift(c, 'диван «Лень»', 512, 70, 74, '#ffe2a8', { font: 'Caveat', dick: 700 }); c.restore();
    sofa(c, 512, 432, 560, t, { teil: 'hinten' });
    // Der Mann sinkt in Zeitlupe in die Polster
    const sink = weich(0.5, 4.5, lt), mx = 512, my = lerp(180, 238, sink);
    c.save(); c.beginPath(); c.rect(0, 0, B, 412); c.clip(); c.translate(mx, my + 40); c.rotate(lerp(0, -0.12, sink)); c.translate(-mx, -(my + 40));
    arm(c, mx - 1.75 * 62, my + 1.8 * 62, mx - 1.05 * 62, my - 0.35 * 62, 34, '#6a4a9a', '#f1c9a6', -50); arm(c, mx + 1.75 * 62, my + 1.8 * 62, mx + 1.05 * 62, my - 0.35 * 62, 34, '#6a4a9a', '#f1c9a6', 50);
    buste(c, mx, my, 62, { t, frisur: 'seite', haar: '#6a4a30', kleid: '#6a4a9a', hemd: '#c9b6e6', mund: 0.05, laune: 0.9, brauen: -0.2, blick: 0, phase: 3, zu: sink > 0.8, neigung: lerp(0, 0.35, sink), schultern: 1.0 });
    c.restore();
    sofa(c, 512, 432, 560, t, { teil: 'vorn' });
    // Federn schweben
    c.fillStyle = 'rgba(255,255,255,.85)'; for (let i = 0; i < 7; i++) { const f = (t * 0.12 + i * 0.15) % 1, x = 220 + i * 90 + Math.sin(t * 0.9 + i) * 30, y = 80 + f * 320; c.save(); c.translate(x, y); c.rotate(Math.sin(t + i)); c.beginPath(); c.ellipse(0, 0, 14, 3, 0, 0, 7); c.fill(); c.restore(); }
    // Zzz
    if (sink > 0.8) for (let i = 0; i < 3; i++) { const f = (t * 0.4 + i / 3) % 1; c.globalAlpha = 1 - f; schrift(c, 'z', 600 + f * 80 + i * 10, 200 - f * 110, 26 + i * 12, '#ffe2a8', { font: 'Caveat', dick: 700 }); } c.globalAlpha = 1;
    if (zwei) {      // Wolke zieht neidisch vorbei
        const f = weich(0, 1.6, lt); schlafwolke(c, lerp(-160, 190, f), 190, 70, t, 0);
        c.save(); c.globalAlpha = weich(1.4, 2.2, lt); schrift(c, '<', 340, 200, 60, '#ffe2a8', { font: 'Caveat', dick: 700 }); c.restore();
    }
}
function dostavka(c, t, szene) {
    const lt = lok(szene, t);
    raumNoir(c, t, 0.1);
    // Fenster mit schlafender Sonne
    c.fillStyle = '#17102a'; c.beginPath(); c.roundRect(740, 70, 210, 190, 12); c.fill(); c.fillStyle = '#6aa7d8'; c.fillRect(750, 80, 190, 170);
    kreis(c, 845, 160, 46, '#ffd54a'); c.strokeStyle = '#7a5a10'; c.lineWidth = 3; [-1, 1].forEach(d => { c.beginPath(); c.arc(845 + d * 17, 154, 8, 0.2, 2.9); c.stroke(); }); c.beginPath(); c.arc(845, 178, 8, 0.3, 2.8); c.stroke();
    c.fillStyle = '#d4202a'; c.beginPath(); c.moveTo(800, 128); c.quadraticCurveTo(840, 70, 880, 110); c.lineTo(890, 130); c.closePath(); c.fill(); kreis(c, 892, 124, 10, '#fff');
    c.strokeStyle = '#17102a'; c.lineWidth = 8; c.beginPath(); c.moveTo(845, 80); c.lineTo(845, 250); c.moveTo(750, 165); c.lineTo(940, 165); c.stroke();
    // Kalender mit „ЗАВТРА“
    c.save(); c.translate(150, 140); c.rotate(-0.04); c.fillStyle = '#f5efe2'; c.beginPath(); c.roundRect(-70, -70, 140, 150, 8); c.fill(); c.fillStyle = '#c0301f'; c.fillRect(-70, -70, 140, 34); schrift(c, 'ДЕКАБРЬ', 0, -53, 20, '#fff', { font: 'Manrope', dick: 800 });
    schrift(c, 'ЗАВТРА', 0, 8, 28, '#2a1c14', { font: 'Manrope', dick: 800 }); c.strokeStyle = '#c0301f'; c.lineWidth = 4; c.beginPath(); c.ellipse(0, 8, 64, 24, -0.05, 0, 7); c.stroke(); c.restore();
    sofa(c, 512, 432, 560, t, { kissen: false, teil: 'hinten' });
    // Zusteller schläft auf dem Sofa, Mütze übers Gesicht gerutscht
    const s = 58, mx = 512, my = 222;
    c.save(); c.beginPath(); c.rect(0, 0, B, 412); c.clip(); c.translate(mx, my + 60); c.rotate(-0.1 + Math.sin(t * 1.3) * 0.01); c.translate(-mx, -(my + 60));
    buste(c, mx, my, s, { t, frisur: 'kurz', haar: '#2a2018', kleid: '#e8742a', hemd: '#e8dfc8', mund: 0.1 + Math.abs(Math.sin(t * 1.3)) * 0.18, laune: 0.4, zu: true, neigung: 0.3, schultern: 1.0 });
    c.fillStyle = '#e8742a'; c.beginPath(); c.ellipse(mx - 6, my - 0.75 * s, 0.9 * s, 0.38 * s, 0.05, 3.14, 6.28); c.fill(); c.fillRect(mx - 0.9 * s - 6, my - 0.76 * s, 1.8 * s, 12);
    // Karierte Decke bis zum Kinn, eine Hand hält den Rand
    c.save(); c.beginPath(); c.moveTo(mx - 2.2 * s, my + 1.55 * s); c.quadraticCurveTo(mx - 1.0 * s, my + 1.15 * s, mx, my + 1.4 * s); c.quadraticCurveTo(mx + 1.0 * s, my + 1.7 * s, mx + 2.2 * s, my + 1.35 * s); c.lineTo(mx + 2.4 * s, my + 6 * s); c.lineTo(mx - 2.4 * s, my + 6 * s); c.closePath(); c.fillStyle = '#b83a2a'; c.fill(); c.clip();
    c.strokeStyle = 'rgba(255,230,190,.35)'; c.lineWidth = 7; for (let i = -6; i < 7; i++) { c.beginPath(); c.moveTo(mx + i * 0.5 * s, my + 1 * s); c.lineTo(mx + i * 0.5 * s - 20, my + 6 * s); c.stroke(); } for (let j = 0; j < 8; j++) { c.beginPath(); c.moveTo(mx - 2.4 * s, my + (1.5 + j * 0.55) * s); c.lineTo(mx + 2.4 * s, my + (1.5 + j * 0.55) * s); c.stroke(); }
    c.strokeStyle = 'rgba(60,10,5,.35)'; c.lineWidth = 3; c.beginPath(); c.moveTo(mx - 2.2 * s, my + 1.55 * s); c.quadraticCurveTo(mx - 1.0 * s, my + 1.15 * s, mx, my + 1.4 * s); c.quadraticCurveTo(mx + 1.0 * s, my + 1.7 * s, mx + 2.2 * s, my + 1.35 * s); c.stroke(); c.restore();
    arm(c, mx + 1.3 * s, my + 1.8 * s, mx + 0.5 * s, my + 1.55 * s, 30, '#e8742a', '#f1c9a6', 12);
    c.restore();
    sofa(c, 512, 432, 560, t, { kissen: false, teil: 'vorn' });
    // Pakete
    c.fillStyle = '#c9a068'; c.fillRect(340, 330, 80, 70); c.fillStyle = '#b08850'; c.fillRect(340, 330, 80, 12); c.fillStyle = '#fff'; c.fillRect(374, 330, 12, 70);
    c.fillStyle = '#c9a068'; c.fillRect(610, 340, 70, 60); c.fillStyle = '#fff'; c.fillRect(640, 340, 10, 60);
    for (let i = 0; i < 3; i++) { const f = (t * 0.35 + i / 3) % 1; c.globalAlpha = 1 - f; schrift(c, 'z', 600 + f * 70 + i * 12, 220 - f * 100, 28 + i * 14, '#ffe2a8', { font: 'Caveat', dick: 700 }); } c.globalAlpha = 1;
    c.save(); c.globalAlpha = weich(0.5, 1.6, lt); schrift(c, 'доставка: завтра', 512, 70, 56, '#ffe2a8', { font: 'Caveat', dick: 700 }); c.restore();
}
// ======================= Titel, Schluss =======================
function titel(c, t) {
    c.fillStyle = '#111118'; c.fillRect(0, 0, B, H);
    const f = weich(0, 0.7, t), cols = ['#c0301f', '#ff4d9a', '#2a6fd0', '#2a8a8f'];
    for (let i = 0; i < 4; i++) { const x = lerp(-1100, 0, weich(i * 0.15, 0.7 + i * 0.15, t)); c.fillStyle = cols[i]; c.beginPath(); c.moveTo(x, i * 144); c.lineTo(x + B + 120, i * 144 - 50); c.lineTo(x + B + 120, i * 144 + 94); c.lineTo(x, i * 144 + 144); c.fill(); }
    punkte(c, 0, 0, B, H, 12, 2.5, '#ffffff', 0.08);
    c.save(); c.translate(512, 270); c.rotate(-0.05); c.scale(0.6 + 0.4 * weich(0.5, 1.2, t), 0.6 + 0.4 * weich(0.5, 1.2, t)); c.globalAlpha = weich(0.5, 1.0, t);
    schrift(c, 'РЕКЛАМА', 8, 8, 130, '#111118', { font: 'Manrope', dick: 800, sperr: 4 }); schrift(c, 'РЕКЛАМА', 0, 0, 130, '#fff6d8', { font: 'Manrope', dick: 800, sperr: 4 }); c.restore();
    for (let i = 0; i < 8; i++) stern(c, 80 + i * 124, 440 + (i % 2) * 10, 12 + 5 * Math.sin(t * 5 + i), 4, 0.3, 0, '#ffd23a');
}
function schluss(c, t) { c.fillStyle = '#111118'; c.fillRect(0, 0, B, H); schrift(c, 'ЛЕНЬ — ЗАВТРА', B / 2, H / 2, 50, '#ffe2a8', { font: 'Caveat', dick: 700 }); }

export default {
    id: 'reklama',
    plakat: { szene: 'kvas', t: 3 },
    titel, schluss,
    szenen: {
        kvas, akciya, pyatno, medved, divan, dostavka,
        kvas1: (c, t, s) => kvas(c, t, s || { id: 'kvas1' }), kvas2: (c, t, s) => kvas(c, t, s || { id: 'kvas2' }), akciya1: (c, t, s) => akciya(c, t, s || { id: 'akciya1' }),
        pyatno1: (c, t, s) => pyatno(c, t, s || { id: 'pyatno1' }), pyatno2: (c, t, s) => pyatno(c, t, s || { id: 'pyatno2' }),
        medved1: (c, t, s) => medved(c, t, s || { id: 'medved1' }), medved2: (c, t, s) => medved(c, t, s || { id: 'medved2' }),
        divan1: (c, t, s) => divan(c, t, s || { id: 'divan1' }), divan2: (c, t, s) => divan(c, t, s || { id: 'divan2' }), dostavka1: (c, t, s) => dostavka(c, t, s || { id: 'dostavka1' }),
    },
};
