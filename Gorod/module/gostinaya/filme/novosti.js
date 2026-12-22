// Sendung „Новости“ (19:00) – Stil: klassische Abendnachrichten. Burgunder und Nachtblau, Gold, Glasplatte des Nachrichtentischs,
// Laufband, Einspieler mit „Direkt“-Marke und Reporterin vor Ort. Alle Meldungen erfunden und harmlos.
import { B, H, ebene, zufall, weich, rampe, lerp, klemm, misch, dunkler, heller, mitAlpha, verlauf, schein, figur, linie, kreis, vieleck, schrift, regen, wolken } from './pinsel.js';
import { buste, arm, sprechen, spricht } from './tv1_figuren.js';

const BURG = '#6b1021', NAVY = '#0d1b3a', GOLD = '#e2b34a', PAPIER = '#f5efe2';

const _s = { id: null, t0: 0 };
function lok(szene, t) {
    if (!szene) return t;
    if (_s.id !== szene.id || t < _s.t0) { _s.id = szene.id; _s.t0 = t; }
    return t - _s.t0;
}
const mund = (t, szene, name, ph = 0) => sprechen(t, !!szene && !spricht(szene, name), ph);

// ---------- gemeinsame Teile ----------
const MELDUNGEN = 'ГОЛУБИ НА ПЛОЩАДИ ПОЛУЧИЛИ НОВУЮ КОРМУШКУ   ◆   В БИБЛИОТЕКЕ ОТКРЫЛСЯ ЧАЙНЫЙ УГОЛОК   ◆   ЗАВТРА В ПАРКЕ ПРАЗДНИК ВОЗДУШНЫХ ЗМЕЕВ   ◆   ВЕЛОСИПЕДИСТЫ ВЫБРАЛИ САМЫЙ КРАСИВЫЙ МОСТ   ◆   ';
function laufband(c, t, o = {}) {
    const y = 410, h = 36;
    c.fillStyle = 'rgba(30,6,14,.92)'; c.fillRect(0, y, B, h); c.fillStyle = GOLD; c.fillRect(0, y, B, 2);
    c.save(); c.beginPath(); c.rect(176, y, B - 176, h); c.clip();
    c.font = '700 19px Manrope'; c.textBaseline = 'middle'; c.textAlign = 'left'; c.fillStyle = '#fff1d6';
    const w = c.measureText(MELDUNGEN).width, x = -((t * 60) % w);
    c.fillText(MELDUNGEN, x, y + h / 2 + 1); c.fillText(MELDUNGEN, x + w, y + h / 2 + 1);
    c.restore();
    c.fillStyle = GOLD; c.fillRect(0, y + 2, 170, h - 2); schrift(c, o.marke || 'НОВОСТИ', 85, y + h / 2 + 1, 20, BURG, { font: 'Manrope', dick: 800, sperr: 2 });
}
function logoN(c, t, x = 36, y = 30) {
    c.save(); c.translate(x, y);
    c.fillStyle = BURG; c.beginPath(); c.roundRect(0, 0, 196, 46, 6); c.fill(); c.fillStyle = GOLD; c.fillRect(0, 0, 8, 46);
    schrift(c, 'НОВОСТИ', 104, 24, 27, '#fff3dc', { font: 'Playfair Display', dick: 800, sperr: 2 });
    c.restore();
}
function livemarke(c, t, text = 'ПРЯМОЙ ЭФИР') {
    c.save(); c.translate(36, 90); c.fillStyle = '#d4202a'; c.beginPath(); c.roundRect(0, 0, 40 + text.length * 12.4, 30, 5); c.fill();
    c.fillStyle = '#fff'; c.beginPath(); c.arc(16, 15, 5 + Math.sin(t * 6) * 1.2, 0, 7); c.fill();
    schrift(c, text, 32, 16, 16, '#ffffff', { font: 'Manrope', dick: 800, aus: 'left', sperr: 1 }); c.restore();
}
function bauchbinde(c, zeile1, zeile2, x = 40, y = 352, w = 380) {
    c.fillStyle = 'rgba(20,6,12,.9)'; c.beginPath(); c.roundRect(x, y, w, 52, 4); c.fill(); c.fillStyle = GOLD; c.fillRect(x, y, 8, 52);
    schrift(c, zeile1, x + 22, y + 18, 20, '#ffffff', { font: 'Manrope', dick: 800, aus: 'left' }); schrift(c, zeile2, x + 22, y + 39, 14, GOLD, { font: 'Manrope', dick: 600, aus: 'left' });
}
function himmelWolken(c, t, y) { wolken(c, t, { y, alpha: 0.7, n: 4, tempo: 5, saat: 11, gr: 1.2 }); }

// ---------- Figuren ----------
function kot(c, x, y, s, t, o = {}) {      // sitzender Kater, Blick nach rechts-vorn; (x, y) Fuß
    const fell = '#d9822b', dk = '#a85a16', hell = '#fff2dc', schweif = Math.sin(t * 2.2) * 0.35;
    c.save(); c.translate(x, y);
    // Schwanz
    c.beginPath(); c.moveTo(0.7 * s, -0.2 * s); c.bezierCurveTo(1.7 * s, -0.1 * s, 1.5 * s + schweif * s, -1.7 * s, 1.1 * s + schweif * s, -1.9 * s); c.strokeStyle = fell; c.lineWidth = 0.34 * s; c.lineCap = 'round'; c.stroke();
    c.strokeStyle = dk; c.lineWidth = 0.1 * s; for (let i = 0; i < 4; i++) { const f = 0.25 + i * 0.2; c.beginPath(); c.arc(1.45 * s + schweif * s * f, -0.35 * s - f * 1.5 * s, 0.17 * s, 0, 3.14); c.stroke(); }
    // Körper
    c.beginPath(); c.moveTo(-0.8 * s, 0); c.bezierCurveTo(-1.0 * s, -1.2 * s, -0.5 * s, -1.9 * s, 0, -1.9 * s); c.bezierCurveTo(0.5 * s, -1.9 * s, 1.0 * s, -1.2 * s, 0.8 * s, 0); c.closePath();
    const g = c.createLinearGradient(-s, 0, s, 0); g.addColorStop(0, dunkler(fell, 0.1)); g.addColorStop(0.5, fell); g.addColorStop(1, dunkler(fell, 0.22)); c.fillStyle = g; c.fill();
    c.strokeStyle = dk; c.lineWidth = 0.07 * s; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(-0.85 * s, -0.5 * s - i * 0.35 * s); c.quadraticCurveTo(-0.65 * s, -0.55 * s - i * 0.35 * s, -0.5 * s, -0.45 * s - i * 0.35 * s); c.stroke(); }
    c.beginPath(); c.ellipse(0, -0.8 * s, 0.38 * s, 0.7 * s, 0, 0, 7); c.fillStyle = hell; c.fill();
    // Vorderpfoten
    [-0.2, 0.2].forEach(d => { c.beginPath(); c.roundRect((d - 0.14) * s, -0.55 * s, 0.28 * s, 0.55 * s, 0.12 * s); c.fillStyle = hell; c.fill(); });
    // Halsband mit Fahrkarte
    c.strokeStyle = '#c6283a'; c.lineWidth = 0.12 * s; c.beginPath(); c.arc(0, -1.78 * s, 0.5 * s, 0.25, 2.9); c.stroke();
    c.save(); c.translate(0.02 * s, -1.28 * s); c.rotate(0.1 + Math.sin(t * 2.2) * 0.05); c.fillStyle = '#ffd34d'; c.fillRect(-0.12 * s, 0, 0.24 * s, 0.2 * s); c.restore();
    // Kopf
    const ky = -2.35 * s; c.translate(0, ky + Math.sin(t * 1.2) * 0.02 * s); c.rotate(o.drehung || 0);
    [-1, 1].forEach(d => { c.beginPath(); c.moveTo(d * 0.18 * s, -0.5 * s); c.lineTo(d * 0.62 * s, -1.05 * s); c.lineTo(d * 0.68 * s, -0.25 * s); c.closePath(); c.fillStyle = fell; c.fill(); c.beginPath(); c.moveTo(d * 0.28 * s, -0.5 * s); c.lineTo(d * 0.56 * s, -0.88 * s); c.lineTo(d * 0.6 * s, -0.3 * s); c.closePath(); c.fillStyle = '#f2a9a0'; c.fill(); });
    c.beginPath(); c.ellipse(0, 0, 0.78 * s, 0.66 * s, 0, 0, 7); c.fillStyle = fell; c.fill();
    c.fillStyle = dk; [-0.14, 0, 0.14].forEach(d => c.fillRect(d * s - 0.025 * s, -0.62 * s, 0.05 * s, 0.22 * s));
    c.beginPath(); c.ellipse(0, 0.25 * s, 0.4 * s, 0.3 * s, 0, 0, 7); c.fillStyle = hell; c.fill();
    const blinz = ((t + 1) % 3.7) < 0.13 ? 0.12 : 1, bl = o.blick || 0;
    [-1, 1].forEach(d => { c.beginPath(); c.ellipse(d * 0.3 * s, -0.04 * s, 0.17 * s, 0.17 * s * blinz, 0, 0, 7); c.fillStyle = '#d8e86a'; c.fill(); if (blinz > 0.5) { c.beginPath(); c.ellipse(d * 0.3 * s + bl * 0.05 * s, -0.04 * s, 0.05 * s, 0.14 * s, 0, 0, 7); c.fillStyle = '#17120c'; c.fill(); } });
    vieleck(c, [[-0.07 * s, 0.1 * s], [0.07 * s, 0.1 * s], [0, 0.19 * s]], '#e07d86');
    c.strokeStyle = '#6a3a22'; c.lineWidth = 0.035 * s; c.beginPath(); c.moveTo(0, 0.19 * s); c.lineTo(0, 0.28 * s); c.moveTo(-0.14 * s, 0.34 * s); c.quadraticCurveTo(0, 0.28 * s, 0, 0.28 * s); c.quadraticCurveTo(0, 0.28 * s, 0.14 * s, 0.34 * s); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 0.02 * s; [-1, 1].forEach(d => [-0.06, 0.04, 0.14].forEach(v => { c.beginPath(); c.moveTo(d * 0.18 * s, (0.24 + v) * s); c.lineTo(d * 0.75 * s, (0.15 + v * 1.8) * s); c.stroke(); }));
    c.restore();
}
function ente(c, x, y, s, t, ph = 0) {       // Ente, schaut nach rechts, watschelt
    c.save(); c.translate(x, y - Math.abs(Math.sin(t * 5 + ph)) * s * 0.06); c.rotate(Math.sin(t * 5 + ph) * 0.07);
    c.beginPath(); c.ellipse(0, -0.5 * s, 0.7 * s, 0.46 * s, 0, 0, 7); c.fillStyle = '#f7e9b0'; c.fill();
    c.beginPath(); c.ellipse(-0.1 * s, -0.5 * s, 0.4 * s, 0.26 * s, -0.2, 0, 7); c.fillStyle = '#e4cf86'; c.fill();
    c.beginPath(); c.moveTo(-0.62 * s, -0.6 * s); c.lineTo(-0.92 * s, -0.84 * s); c.lineTo(-0.5 * s, -0.78 * s); c.fillStyle = '#f7e9b0'; c.fill();
    kreis(c, 0.46 * s, -0.98 * s, 0.26 * s, '#6a8a3a'); c.fillStyle = '#6a8a3a'; c.fillRect(0.36 * s, -1.0 * s, 0.1 * s, 0.4 * s);
    vieleck(c, [[0.64 * s, -1.0 * s], [0.95 * s, -0.92 * s], [0.64 * s, -0.84 * s]], '#f08a24'); kreis(c, 0.52 * s, -1.03 * s, 0.035 * s, '#111');
    linie(c, [[-0.1 * s, -0.1 * s], [-0.1 * s, 0]], '#f08a24', 0.08 * s); linie(c, [[0.15 * s, -0.1 * s], [0.15 * s + Math.sin(t * 5 + ph) * 0.08 * s, 0]], '#f08a24', 0.08 * s);
    c.restore();
}
function mikrofon(c, x, y, r = 1) { c.fillStyle = '#222'; c.fillRect(x - 4 * r, y, 8 * r, 40 * r); kreis(c, x, y - 2 * r, 13 * r, '#444'); kreis(c, x, y - 2 * r, 9 * r, '#d4202a'); }

// ---------- Bild 1: Studio ----------
function studio(c, t, szene) {
    const lt = lok(szene, t), id = (szene && szene.id) || 'gruss';
    // Wand
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#15264f'], [1, '#0a1230']]); c.fillRect(0, 0, B, H);
    for (let i = 0; i < 14; i++) { c.fillStyle = mitAlpha('#ffffff', 0.025); c.fillRect(i * 80 + 20, 0, 36, 410); }
    // große Bildwand in der Mitte
    const px = 312, py = 40, pw = 400, ph = 222;
    c.fillStyle = '#05091c'; c.beginPath(); c.roundRect(px - 8, py - 8, pw + 16, ph + 16, 10); c.fill();
    c.save(); c.beginPath(); c.roundRect(px, py, pw, ph, 6); c.clip();
    c.fillStyle = verlauf(c, px, py, px, py + ph, [[0, '#5a0d1e'], [1, '#2a0712']]); c.fillRect(px, py, pw, ph);
    if (id === 'gruss' || id === 'final') {      // Weltkugel aus Linien
        c.translate(px + pw / 2, py + ph / 2); c.strokeStyle = mitAlpha(GOLD, 0.7); c.lineWidth = 1.6;
        for (let i = 0; i < 7; i++) { c.beginPath(); c.ellipse(0, 0, 90 * Math.abs(Math.cos(t * 0.5 + i * 0.45)), 90, 0, 0, 7); c.stroke(); }
        for (let i = -3; i <= 3; i++) { c.beginPath(); c.ellipse(0, i * 24, Math.sqrt(8100 - i * i * 576), 8, 0, 0, 7); c.stroke(); }
        schrift(c, 'НОВОСТИ', 0, -4, 34, '#fff3dc', { font: 'Playfair Display', dick: 800, sperr: 4 });
    } else {                                      // Baum-Bild: Park
        const g = c.createLinearGradient(0, py, 0, py + ph); g.addColorStop(0, '#9fd3ee'); g.addColorStop(1, '#bde3ee'); c.fillStyle = g; c.fillRect(px, py, pw, ph);
        c.fillStyle = '#6fb356'; c.fillRect(px, py + 150, pw, 80);
        [[80, 120, 40], [170, 100, 52], [290, 118, 44], [350, 108, 36]].forEach(([x, y, r]) => { c.fillStyle = '#6a4326'; c.fillRect(px + x - 4, py + y, 8, 60); kreis(c, px + x, py + y, r, '#3f8a3e'); kreis(c, px + x - 10, py + y - 8, r * 0.6, '#58a84c'); });
        linie(c, [[px + 120, py + 220], [px + 210, py + 170], [px + 280, py + 150]], '#d9c79a', 26);
        c.fillStyle = BURG; c.fillRect(px, py + 8, pw, 32); schrift(c, 'НОВЫЙ ПАРК', px + pw / 2, py + 25, 22, '#fff3dc', { font: 'Manrope', dick: 800, sperr: 3 });
    }
    c.restore();
    c.strokeStyle = GOLD; c.lineWidth = 3; c.beginPath(); c.roundRect(px - 8, py - 8, pw + 16, ph + 16, 10); c.stroke();
    // Sprecher
    const r = id === 'final' ? 'Игорь' : id === 'park0' ? 'Ольга' : 'Игорь';
    buste(c, 150, 222, 76, { t, frisur: 'kurz', haar: '#3b2a20', kleid: '#1d2a4a', hemd: '#f4f1ea', krawatte: BURG, mund: mund(t, szene, 'Игорь', 0), laune: 0.3, brauen: 0.15, blick: 0.6, neigung: 0.02, phase: 0, schultern: 0.95 });
    buste(c, 870, 222, 72, { t, frau: true, frisur: 'dutt', haar: '#2a1c18', kleid: '#8a1a30', kette: GOLD, ohrring: GOLD, mund: mund(t, szene, 'Ольга', 1), laune: 0.4, brauen: 0.1, blick: -0.6, neigung: -0.02, phase: 1.3, schultern: 0.95 });
    // Tisch
    c.fillStyle = verlauf(c, 0, 372, 0, H, [[0, '#3a2427'], [0.12, '#1c1012'], [1, '#0c0608']]); c.fillRect(0, 372, B, H - 372);
    c.fillStyle = 'rgba(255,255,255,.07)'; c.fillRect(0, 372, B, 5); c.fillStyle = GOLD; c.fillRect(0, 370, B, 3); c.fillStyle = 'rgba(226,179,74,.35)'; c.fillRect(0, 404, B, 2);
    // Arme und Hände liegen auf der Tischplatte, davor Blätter
    arm(c, 150 - 1.75 * 76, 222 + 1.75 * 76, 112, 366, 34, '#1d2a4a', '#f1c9a6', -26); arm(c, 150 + 1.75 * 76, 222 + 1.75 * 76, 214, 366, 34, '#1d2a4a', '#f1c9a6', 26);
    arm(c, 870 - 1.75 * 72, 222 + 1.75 * 72, 810, 366, 32, '#8a1a30', '#f1c9a6', -24); arm(c, 870 + 1.75 * 72, 222 + 1.75 * 72, 934, 366, 32, '#8a1a30', '#f1c9a6', 24);
    c.fillStyle = PAPIER; c.save(); c.translate(120, 378); c.rotate(-0.06); c.fillRect(0, -10, 78, 12); c.restore(); c.save(); c.translate(800, 378); c.rotate(0.05); c.fillRect(0, -10, 78, 12); c.restore();
    logoN(c, t); laufband(c, t);
    const name = lt < 0 ? '' : '';
    c.fillStyle = 'rgba(20,6,12,.9)'; c.fillRect(34, 330, 220, 36); schrift(c, 'ИГОРЬ СОКОЛОВ', 46, 349, 17, '#fff', { font: 'Manrope', dick: 800, aus: 'left' });
    c.fillStyle = 'rgba(20,6,12,.9)'; c.fillRect(770, 330, 220, 36); schrift(c, 'ОЛЬГА МИРОНОВА', 782, 349, 17, '#fff', { font: 'Manrope', dick: 800, aus: 'left' });
}

// ---------- Bild 2: Park ----------
function park(c, t, szene) {
    const lt = lok(szene, t);
    c.fillStyle = verlauf(c, 0, 0, 0, 300, [[0, '#7fc3ee'], [1, '#d6efff']]); c.fillRect(0, 0, B, H); himmelWolken(c, t, 70);
    // Hügel und Bäume
    c.fillStyle = '#7bbd62'; c.beginPath(); c.moveTo(0, 250); c.quadraticCurveTo(300, 190, 560, 245); c.quadraticCurveTo(800, 285, B, 230); c.lineTo(B, H); c.lineTo(0, H); c.fill();
    const z = zufall(3);
    for (let i = 0; i < 9; i++) { const x = 40 + i * 118 + z(-20, 20), y = 235 + z(-12, 22), r = 36 + z(0, 20); c.fillStyle = '#5c3b20'; c.fillRect(x - 5, y, 10, 50); kreis(c, x, y - 6, r, dunkler('#3f9a47', z(0, 0.15))); kreis(c, x - r * 0.3, y - r * 0.35, r * 0.62, '#62b455'); }
    // Teich rechts
    c.beginPath(); c.ellipse(830, 370, 190, 54, 0, 0, 7); c.fillStyle = '#4fa4cf'; c.fill(); c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 2;
    for (let i = 0; i < 4; i++) { const f = (t * 0.4 + i * 0.25) % 1; c.globalAlpha = 1 - f; c.beginPath(); c.ellipse(780 + i * 40, 372 + (i % 2) * 8, 20 + f * 26, 5 + f * 6, 0, 0, 7); c.stroke(); } c.globalAlpha = 1;
    // Weg
    c.fillStyle = '#e8d6a6'; c.beginPath(); c.moveTo(380, 300); c.quadraticCurveTo(600, 330, 560, 440); c.lineTo(180, 440); c.quadraticCurveTo(360, 350, 330, 300); c.closePath(); c.fill();
    // Band mit Schleife
    const bx1 = 330, bx2 = 400, by = 330, cut = weich(3.6, 4.3, lt);
    c.strokeStyle = '#d4202a'; c.lineWidth = 9; c.lineCap = 'round';
    c.beginPath(); c.moveTo(bx1 - 10, by + 10); c.lineTo(lerp(bx2, bx1 + 30, cut) , by + 14 + cut * 40); c.stroke();
    c.beginPath(); c.moveTo(bx2 + 120, by + 14); c.lineTo(lerp(bx2 + 10, bx2 + 80, cut), by + 14 + cut * 50); c.stroke();
    linie(c, [[bx1 - 10, by + 10], [bx1 - 10, by + 80]], '#7a5230', 9); linie(c, [[bx2 + 120, by + 14], [bx2 + 120, by + 84]], '#7a5230', 9);
    // Enten im Gänsemarsch den Weg hinauf zum Band
    for (let i = 3; i >= 0; i--) { const f = klemm((lt - i * 0.55) / 3.4); ente(c, lerp(560 - i * 14, 440 + i * 6, f), lerp(436, 372, f), lerp(52, 36, f), t, i * 1.3); }
    // Leute im Hintergrund
    [[180, 300, 0.4], [640, 320, -1], [700, 300, -1]].forEach(([x, y, d], i) => figur(c, x + Math.sin(t * 0.5 + i) * 6, y, 78, { blick: d > 0 ? 1 : -1, farbe: ['#3a6ea5', '#c9503a', '#5a8a4a'][i], hose: '#2c2c36', arme: 'unten', gang: t * 4 + i }));
    // Girlande
    linie(c, [[0, 120], [260, 160], [520, 120], [800, 160], [B, 118]], '#444', 2);
    for (let i = 0; i < 14; i++) { const x = i * 76 + 10, y = 120 + Math.sin(i / 14 * 6.28 * 1.5) * 0 + (i % 2 ? 30 : 36); vieleck(c, [[x, y - 30], [x + 22, y - 30], [x + 11, y + 4]], ['#d4202a', '#f2c230', '#3a86d4', '#4aa84a'][i % 4]); }
    // Reporterin
    buste(c, 150, 275, 62, { t, frau: true, frisur: 'locken', haar: '#5a2a1c', kleid: '#2a6a8a', schal: '#f2c230', mund: mund(t, szene, 'Катя', 0.7), laune: 0.7, brauen: 0.3, blick: 0.4, phase: 0.8, ohrring: GOLD });
    arm(c, 150 + 1.5 * 62, 275 + 1.8 * 62, 262, 300, 28, '#2a6a8a', '#f1c9a6', -26); mikrofon(c, 262, 284, 1.1);
    arm(c, 150 - 1.7 * 62, 275 + 1.7 * 62, 150 - 1.35 * 62, 275 + 3.6 * 62, 30, '#2a6a8a', '#f1c9a6', -14);
    livemarke(c, t); logoN(c, t, 790, 30); bauchbinde(c, 'КАТЯ ОРЛОВА', 'у входа в новый парк', 610, 352, 340); laufband(c, t, { marke: 'ПАРК' });
}

// ---------- Bild 3: Metro ----------
function metro(c, t, szene) {
    const lt = lok(szene, t), id = (szene && szene.id) || 'metro1', halt = id === 'hozyayka';
    // Wand und Decke
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#d8dde5'], [1, '#aeb6c4']]); c.fillRect(0, 0, B, H);
    c.fillStyle = '#eef1f5'; c.fillRect(0, 0, B, 56); for (let i = 0; i < 6; i++) { c.fillStyle = '#fffbe0'; c.beginPath(); c.roundRect(60 + i * 170, 18, 110, 14, 7); c.fill(); schein(c, 115 + i * 170, 28, 70, '#fff4b0', 0.35); }
    // Linienband über dem Fenster
    c.fillStyle = '#fff'; c.fillRect(300, 66, 680, 28); c.fillStyle = '#d4202a'; c.fillRect(300, 94, 680, 4);
    for (let i = 0; i < 9; i++) { kreis(c, 330 + i * 78, 80, 5, i === 4 ? '#d4202a' : '#555'); if (i) linie(c, [[330 + (i - 1) * 78, 80], [330 + i * 78, 80]], '#888', 2); }
    // Fenster
    const fx = 300, fy = 112, fw = 680, fh = 220;
    c.save(); c.beginPath(); c.roundRect(fx, fy, fw, fh, 10); c.clip();
    if (!halt || lt < 0.4) {      // Tunnel: Lampen ziehen vorbei, Kabel
        c.fillStyle = '#10131c'; c.fillRect(fx, fy, fw, fh);
        const v = 520, off = (halt ? 0 : t * v);
        for (let i = -1; i < 8; i++) { const x = fx + ((i * 140 - off) % 980 + 980) % 980 - 100; schein(c, x, fy + 40, 60, '#ffd88a', 0.8); kreis(c, x, fy + 40, 6, '#fff1c0'); c.fillStyle = 'rgba(255,255,255,.06)'; c.fillRect(x - 3, fy, 6, fh); }
        for (let k = 0; k < 3; k++) linie(c, [[fx, fy + 70 + k * 22], [fx + fw, fy + 70 + k * 22]], '#2a2f3c', 6);
    } else {                    // Bahnhof: bremst, Frau mit Fisch läuft ins Bild
        const off = 900 * (1 - Math.exp(-(lt - 0.4) * 1.3));
        c.fillStyle = verlauf(c, 0, fy, 0, fy + fh, [[0, '#d9c9a0'], [1, '#b8a47a']]); c.fillRect(fx, fy, fw, fh);
        for (let i = -1; i < 9; i++) { const x = fx + ((i * 190 - off * 0.9) % 1520 + 1520) % 1520 - 160; c.fillStyle = '#e9dcc0'; c.fillRect(x, fy, 56, fh); c.fillStyle = '#8f7a4a'; c.fillRect(x - 6, fy + 4, 68, 14); schein(c, x + 28, fy + 30, 50, '#fff0b0', 0.5); }
        c.fillStyle = '#4a4a50'; c.fillRect(fx, fy + 176, fw, 44); c.fillStyle = '#f2c230'; c.fillRect(fx, fy + 176, fw, 4);
        const wx = fx + 1400 - off * 1.0 - 120; const lx = klemm(wx, fx + 80, fx + 2000);
        // Frau mit Fisch, winkt
        const frx = wx - 300 + 300 * 0 + 0; const px = fx + 1480 - off * 1.0;
        const fxx = Math.max(fx + 420, px - 540);
        const fig = fxx;
        buste(c, fig, fy + 112, 36, { t, frau: true, frisur: 'bob', haar: '#c9c2b6', kleid: '#8a4a7a', mund: sprechen(t, true), laune: 1, brauen: 0.6, blick: -0.8, phase: 3, schultern: 0.9 });
        const w = Math.sin(t * 7) * 14;
        arm(c, fig - 1.5 * 36, fy + 112 + 1.7 * 36, fig - 66, fy + 118 + w * 0.2, 14, '#8a4a7a', '#f1c9a6', 14);
        arm(c, fig + 1.5 * 36, fy + 112 + 1.7 * 36, fig + 70, fy + 106 + w, 14, '#8a4a7a', '#f1c9a6', -14);
        c.save(); c.translate(fig - 66, fy + 118); c.rotate(-0.4 + Math.sin(t * 3) * 0.1); c.fillStyle = '#9db9cf'; c.beginPath(); c.ellipse(0, 0, 40, 13, 0, 0, 7); c.fill(); vieleck(c, [[34, 0], [58, -14], [58, 14]], '#7e9db6'); kreis(c, -24, -3, 3, '#111'); c.restore();
    }
    c.restore();
    c.strokeStyle = '#666'; c.lineWidth = 8; c.beginPath(); c.roundRect(fx, fy, fw, fh, 10); c.stroke(); c.strokeStyle = 'rgba(255,255,255,.18)'; c.lineWidth = 3; c.beginPath(); c.moveTo(fx + 40, fy + fh); c.lineTo(fx + 200, fy); c.stroke();
    // Haltestangen und Haltegriffe
    linie(c, [[250, 56], [250, 440]], '#bdbdc4', 12); linie(c, [[990, 56], [990, 440]], '#bdbdc4', 10);
    for (let i = 0; i < 5; i++) { const x = 360 + i * 130, sw = Math.sin(t * 2 + i) * 4 * (halt ? 0.3 : 1); linie(c, [[x, 56], [x + sw, 96]], '#888', 3); c.strokeStyle = '#d4202a'; c.lineWidth = 6; c.beginPath(); c.arc(x + sw, 108, 12, 0, 6.3); c.stroke(); }
    // Sitzbank
    c.fillStyle = '#8a1a2c'; c.beginPath(); c.roundRect(0, 330, B, 80, 10); c.fill(); c.fillStyle = '#a82840'; c.fillRect(0, 330, B, 12);
    for (let i = 0; i < 6; i++) { c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(i * 175 + 170, 336, 3, 74); }
    c.fillStyle = '#555a66'; c.fillRect(0, 410, B, 40);
    // Fahrgäste auf der Bank (schauen zum Kater): Oberkörper bis zur Sitzfläche, davor Oberschenkel, Unterschenkel und Schuhe
    c.save(); c.beginPath(); c.rect(0, 0, B, 376); c.clip();
    buste(c, 650, 318, 34, { t, frisur: 'seite', haar: '#6a5a4a', kleid: '#3a5a7a', hemd: '#e6e0d2', mund: 0.1, laune: 0.7, brauen: 0.5, blick: -1, phase: 2, schultern: 0.9, brille: '#333' });
    buste(c, 820, 322, 33, { t, frau: true, frisur: 'locken', haar: '#8a4a2a', kleid: '#c27a2a', mund: 0.3, laune: 0.9, brauen: 0.7, blick: -1, phase: 4, schultern: 0.9 });
    buste(c, 950, 330, 30, { t, frisur: 'glatze', kleid: '#556b2f', hemd: '#e8dfc8', mund: 0.05, laune: 0.5, brauen: 0.4, blick: -1, phase: 6, schultern: 0.9 });
    c.restore();
    c.fillStyle = '#8a1a2c'; c.fillRect(0, 372, B, 38); c.fillStyle = '#a82840'; c.fillRect(0, 372, B, 5);
    [[650, 34, '#2c3a52', '#3a5a7a'], [820, 33, '#3a2a4a', '#c27a2a'], [950, 30, '#33382a', '#556b2f']].forEach(([x, s2, hose, oben], i) => {
        const w = s2 * 0.62; c.fillStyle = hose;
        c.beginPath(); c.roundRect(x - 1.25 * s2, 372, 2.5 * s2, 34, 14); c.fill();                                       // Oberschenkel
        [-1, 1].forEach(d => { c.beginPath(); c.roundRect(x + d * 0.62 * s2 - w / 2, 396, w, 52, 10); c.fill(); c.fillStyle = '#17171c'; c.beginPath(); c.ellipse(x + d * 0.62 * s2 + 3, 449, w * 0.75, 9, 0, 0, 7); c.fill(); c.fillStyle = hose; });
        arm(c, x - 1.7 * s2, 372 - 12, x - 0.5 * s2, 392, 17, oben, '#f1c9a6', -14); arm(c, x + 1.7 * s2, 372 - 12, x + 0.5 * s2, 392, 17, oben, '#f1c9a6', 14);   // Hände im Schoß
    });
    // Kater
    kot(c, 150, 424, 78, t, { blick: 0.9, drehung: halt ? 0.08 : -0.04 });
    // Fahrkarten-Zettel (Sprechblase der Neugier)
    livemarke(c, t, 'ВИДЕО'); logoN(c, t, 790, 130 - 100 + 0);
    laufband(c, t, { marke: 'ПОЕЗДКА' });
    bauchbinde(c, 'КОТ БОРИС', halt ? 'станция «Центр»' : 'кольцевая линия', 300, 352, 300);
}

// ---------- Bild 4: Blini-Berg ----------
function blinGrund(g) {      // Zelte, Platz, Leiter, Bäcker, Zuschauer – unbewegt
    [[60, '#d4202a'], [210, '#f2c230'], [790, '#3a86d4'], [930, '#d4202a']].forEach(([x, f]) => {
        vieleck(g, [[x - 70, 300], [x, 220], [x + 70, 300]], f); for (let j = -3; j <= 3; j++) vieleck(g, [[x + j * 10 - 5, 300], [x, 220], [x + j * 10 + 5, 300]], j % 2 ? '#fff' : f);
        g.fillStyle = '#6a4a2a'; g.fillRect(x - 60, 300, 120, 70); g.fillStyle = 'rgba(255,255,255,.2)'; g.fillRect(x - 60, 320, 120, 12);
    });
    g.fillStyle = '#cdbb98'; g.fillRect(0, 370, B, H - 370); for (let i = 0; i < 12; i++) { g.fillStyle = 'rgba(0,0,0,.05)'; g.fillRect(i * 90, 370, 2, H); }
    for (let i = 0; i < 10; i++) { const x = 90 + i * 92 + ((i * 37) % 24); if (x > 330 && x < 700) continue; figur(g, x, 462 + (i % 3) * 6, 124 - (i % 3) * 6, { gewand: i % 3 === 1 ? 'kleid' : 'hemd', frau: i % 3 === 1, farbe: ['#c9503a', '#3a6ea5', '#e8a03a', '#5a8a4a', '#8a4a7a'][i % 5], arme: i % 4 === 0 ? 'hoch' : 'unten', blick: x < 512 ? 1 : -1, hose: '#33343c' }); }
}
function blinTurm(g) {
    const z = zufall(8), cx = 512, boden = 410, n = 36, hoehe = 8;
    for (let i = 0; i < n; i++) {
        const w = 150 + Math.sin(i * 0.5) * 6 - i * 0.7 + z(-4, 4), y = boden - i * hoehe, tone = misch('#e8b04a', '#b8742a', 0.2 + z(0, 0.5));
        g.beginPath(); g.ellipse(cx + Math.sin(i * 1.7) * 3, y, w, 8, 0, 0, 7); g.fillStyle = tone; g.fill(); g.strokeStyle = 'rgba(100,50,10,.35)'; g.lineWidth = 1.5; g.stroke();
        g.beginPath(); g.ellipse(cx + Math.sin(i * 1.7) * 3, y - 2, w * 0.9, 4.5, 0, 3.4, 6.1); g.strokeStyle = 'rgba(255,230,160,.55)'; g.stroke();
    }
    g.beginPath(); g.ellipse(cx, boden - n * hoehe - 6, 50, 10, 0, 0, 7); g.fillStyle = '#fffaf0'; g.fill(); g.fillStyle = '#ffe36a'; g.fillRect(cx - 18, boden - n * hoehe - 24, 36, 18); g.fillStyle = '#fff3a0'; g.fillRect(cx - 18, boden - n * hoehe - 24, 36, 5);
}
function blin(c, t, szene) {
    const lt = lok(szene, t), id = (szene && szene.id) || 'blin1', rest = id === 'blin2' ? 1 - weich(0.5, 5.0, lt) : 1, zahl = Math.round(3000 * rest);
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#9ed2f2'], [0.6, '#e9f4fb'], [1, '#f6efe0']]); c.fillRect(0, 0, B, H);
    himmelWolken(c, t, 70);
    c.drawImage(ebene('novosti-blin-grund', blinGrund), 0, 0);
    // Berg aus Blinis wächst am Anfang von unten nach oben
    const wachs = id === 'blin1' ? weich(0, 2.0, lt) : rest, boden = 410, obenY = boden - 36 * 8 * wachs - 40;
    c.save(); c.beginPath(); c.rect(0, obenY - 30, B, boden + 20 - (obenY - 30)); c.clip(); c.drawImage(ebene('novosti-blin-turm', blinTurm), 0, 0); c.restore();
    // Leiter und Bäcker oben auf dem Berg (steigt mit der Höhe)
    c.strokeStyle = '#8a5a2a'; c.lineWidth = 7; c.beginPath(); c.moveTo(672, 412); c.lineTo(612, 172); c.moveTo(702, 412); c.lineTo(642, 172); c.stroke(); for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(672 - i * 6.6 - 3, 398 - i * 27); c.lineTo(702 - i * 6.6 - 3, 398 - i * 27); c.stroke(); }
    const by = Math.max(172, 410 - 36 * 8 * wachs), bx = 687 - (412 - by) * 0.25 + 5;
    figur(c, bx, by, 78, { gewand: 'hemd', farbe: '#f4f1ea', kopf: 'schiebermuetze', kopfFarbe: '#f4f1ea', arme: 'hoch', blick: -1 });
    // Dampf
    c.save(); for (let i = 0; i < 6; i++) { const f = (t * 0.25 + i / 6) % 1; c.globalAlpha = (1 - f) * 0.35; kreis(c, 512 - 36 + i * 14 + Math.sin(t + i) * 8, obenY - 10 - f * 90, 14 + f * 16, '#ffffff'); } c.restore();
    // Anzeigetafel
    c.save(); c.translate(512, 60); c.fillStyle = BURG; c.beginPath(); c.roundRect(-230, -28, 460, 56, 12); c.fill(); c.strokeStyle = GOLD; c.lineWidth = 3; c.stroke();
    schrift(c, id === 'blin2' ? zahl + ' БЛИНОВ' : 'ГОРА БЛИНОВ', 0, 1, 36, '#fff3dc', { font: 'Playfair Display', dick: 800, sperr: 2 }); c.restore();
    logoN(c, t, 36, 30); livemarke(c, t, 'ВИДЕО'); laufband(c, t, { marke: 'РЫНОК' });
}

// ---------- Bild 5: Schwan auf der Straße ----------
function schwan(c, t, x, y, s, o = {}) {       // schaut nach links
    const zisch = o.zisch || 0;
    c.save(); c.translate(x, y);
    // Schwanzfedern und Körper
    c.beginPath(); c.moveTo(0.9 * s, -0.7 * s); c.quadraticCurveTo(1.45 * s, -1.05 * s, 1.15 * s, -1.3 * s); c.quadraticCurveTo(0.5 * s, -1.2 * s, -0.7 * s, -1.0 * s); c.quadraticCurveTo(-0.9 * s, -0.3 * s, -0.2 * s, -0.2 * s); c.quadraticCurveTo(0.7 * s, -0.2 * s, 0.9 * s, -0.7 * s); c.closePath();
    const g = c.createLinearGradient(0, -1.3 * s, 0, -0.1 * s); g.addColorStop(0, '#ffffff'); g.addColorStop(1, '#dbe6f0'); c.fillStyle = g; c.fill();
    // Flügel
    const fl = Math.sin(t * (zisch ? 14 : 1.4)) * (zisch ? 0.35 : 0.06);
    c.save(); c.translate(0.1 * s, -0.8 * s); c.rotate(fl); c.beginPath(); c.moveTo(-0.45 * s, 0); c.quadraticCurveTo(0.1 * s, -0.7 * s, 0.85 * s, -0.35 * s); c.quadraticCurveTo(1.2 * s, -0.05 * s, 0.85 * s, 0.15 * s); c.quadraticCurveTo(0.3 * s, 0.32 * s, -0.45 * s, 0.2 * s); c.fillStyle = '#f3f8fd'; c.fill(); c.strokeStyle = '#c4d2e0'; c.lineWidth = 0.03 * s; c.stroke(); c.restore();
    // Hals
    const kopfX = -0.95 * s + Math.sin(t * 1.3) * 0.03 * s - zisch * 0.15 * s, kopfY = -2.0 * s + Math.sin(t * 1.1) * 0.03 * s;
    c.strokeStyle = '#ffffff'; c.lineCap = 'round'; c.lineWidth = 0.32 * s; c.beginPath(); c.moveTo(-0.5 * s, -0.95 * s); c.bezierCurveTo(-1.0 * s, -1.2 * s, -0.3 * s, -1.6 * s, kopfX + 0.1 * s, kopfY); c.stroke();
    c.strokeStyle = '#e1ecf5'; c.lineWidth = 0.05 * s; c.beginPath(); c.moveTo(-0.45 * s, -1.0 * s); c.bezierCurveTo(-0.9 * s, -1.25 * s, -0.2 * s, -1.6 * s, kopfX + 0.15 * s, kopfY + 0.05 * s); c.stroke();
    kreis(c, kopfX, kopfY, 0.22 * s, '#ffffff', 0.19 * s);
    vieleck(c, [[kopfX - 0.17 * s, kopfY - 0.06 * s], [kopfX - 0.52 * s, kopfY + 0.04 * s + zisch * 0.04 * s], [kopfX - 0.17 * s, kopfY + 0.1 * s]], '#f08a24');
    c.fillStyle = '#111'; c.fillRect(kopfX - 0.57 * s, kopfY - 0.02 * s, 0.1 * s, 0.05 * s); kreis(c, kopfX - 0.06 * s, kopfY - 0.06 * s, 0.035 * s, '#111');
    if (zisch) { c.strokeStyle = '#d4202a'; c.lineWidth = 0.025 * s; c.beginPath(); c.moveTo(kopfX - 0.5 * s, kopfY + 0.05 * s); c.lineTo(kopfX - 0.2 * s, kopfY + 0.07 * s); c.stroke(); }
    // Füße
    linie(c, [[-0.2 * s, -0.25 * s], [-0.2 * s, 0]], '#222', 0.07 * s); linie(c, [[0.25 * s, -0.25 * s], [0.25 * s, 0]], '#222', 0.07 * s);
    c.restore();
}
function auto(c, x, y, w, farbe, t, ph, fahrer) {      // Seitenansicht, schaut nach links
    c.save(); c.translate(x, y + Math.sin(t * 9 + ph) * 0.8);
    const h = w * 0.3;
    c.fillStyle = 'rgba(0,0,0,.25)'; c.beginPath(); c.ellipse(0, 3, w * 0.55, 7, 0, 0, 7); c.fill();
    c.beginPath(); c.roundRect(-w / 2, -h, w, h * 0.6, 12); c.fillStyle = farbe; c.fill();
    c.beginPath(); c.moveTo(-w * 0.25, -h); c.quadraticCurveTo(-w * 0.2, -h * 1.55, -w * 0.05, -h * 1.55); c.lineTo(w * 0.22, -h * 1.55); c.quadraticCurveTo(w * 0.32, -h * 1.5, w * 0.36, -h); c.closePath(); c.fill();
    c.fillStyle = '#bfe0f2'; c.beginPath(); c.moveTo(-w * 0.2, -h * 1.03); c.quadraticCurveTo(-w * 0.17, -h * 1.45, -w * 0.05, -h * 1.45); c.lineTo(w * 0.2, -h * 1.45); c.quadraticCurveTo(w * 0.27, -h * 1.4, w * 0.3, -h * 1.03); c.closePath(); c.fill();
    buste(c, w * 0.02, -h * 1.22, h * 0.17, { t, ...fahrer, ohneKoerper: true, mund: 0.3 + 0.3 * Math.abs(Math.sin(t * 5 + ph)), laune: -0.7, brauen: -0.6, blick: -1, phase: ph, wangen: false });
    [-w * 0.3, w * 0.3].forEach(wx => { kreis(c, wx, -h * 0.1, h * 0.28, '#222'); kreis(c, wx, -h * 0.1, h * 0.14, '#aaa'); });
    kreis(c, -w * 0.49, -h * 0.65, 5, '#fff4b0'); schein(c, -w * 0.49, -h * 0.65, 30, '#fff4b0', 0.5);
    c.restore();
}
function lebed(c, t, szene) {
    const lt = lok(szene, t), id = (szene && szene.id) || 'lebed1', zisch = id === 'lebed2' ? 1 : 0;
    c.fillStyle = verlauf(c, 0, 0, 0, 260, [[0, '#9fc9e6'], [1, '#e8d9c0']]); c.fillRect(0, 0, B, H);
    // Stadtkulisse
    for (let i = 0; i < 12; i++) { const x = i * 90 - 20, h = 90 + ((i * 53) % 90); c.fillStyle = ['#8a8f9e', '#9a8f86', '#7e8aa0', '#a09a8e'][i % 4]; c.fillRect(x, 270 - h, 84, h); for (let j = 0; j < 4; j++) for (let k = 0; k < 3; k++) { c.fillStyle = 'rgba(255,240,180,.6)'; c.fillRect(x + 10 + k * 24, 270 - h + 12 + j * 22, 12, 12); } }
    c.fillStyle = '#6aa55a'; c.fillRect(0, 262, B, 30);
    // Straße
    c.fillStyle = '#4a4c54'; c.fillRect(0, 292, B, 148); c.fillStyle = '#7e7e86'; c.fillRect(0, 286, B, 8); c.fillStyle = '#d9d6cc'; c.fillRect(0, 436, B, 6);
    for (let i = 0; i < 9; i++) { c.fillStyle = '#f2f2f2'; c.fillRect(i * 130 + 20, 364, 80, 7); }
    // Autoschlange rechts, hupen
    const farben = ['#d4202a', '#2a6ab0', '#f2c230', '#3a9a5a'];
    const fahrer = [{ frisur: 'kurz', haar: '#222', kleid: '#444' }, { frau: true, frisur: 'locken', haar: '#7a3a1a', kleid: '#6a2a6a' }, { frisur: 'glatze', kleid: '#555', schultern: 1 }, { frisur: 'seite', haar: '#8a6a3a', kleid: '#355', brille: '#222' }];
    [[700, 402, 190], [900, 402, 200], [1100, 402, 190]].forEach(([x, y, w], i) => auto(c, x, y, w, farben[i], t, i * 1.7, fahrer[i]));
    auto(c, 720, 330, 150, farben[3], t, 5, fahrer[3]);
    for (let i = 0; i < 3; i++) { const f = (t * 1.2 + i * 0.33) % 1; c.globalAlpha = 1 - f; schrift(c, '♪', 660 + i * 36, 290 - f * 40, 26, '#222', { font: 'Manrope', dick: 800 }); } c.globalAlpha = 1;
    // Schwan
    schwan(c, t, 480, 414, 100, { zisch });
    // Reporterin
    buste(c, 150, 275, 62, { t, frau: true, frisur: 'locken', haar: '#5a2a1c', kleid: '#2a6a8a', schal: '#f2c230', mund: mund(t, szene, 'Катя', 0.7), laune: id === 'lebed2' ? 0.2 : 0.4, brauen: 0.8, blick: 0.9, phase: 0.8, ohrring: GOLD });
    arm(c, 150 + 1.5 * 62, 275 + 1.8 * 62, 262, 300, 28, '#2a6a8a', '#f1c9a6', -26); mikrofon(c, 262, 284, 1.1);
    arm(c, 150 - 1.7 * 62, 275 + 1.7 * 62, 150 - 1.35 * 62, 275 + 3.6 * 62, 30, '#2a6a8a', '#f1c9a6', -14);
    livemarke(c, t); logoN(c, t, 790, 30); laufband(c, t, { marke: 'ПРОБКА' }); bauchbinde(c, 'КАТЯ ОРЛОВА', 'на набережной', 40, 352, 330);
}

// ---------- Titel / Schluss ----------
function titel(c, t) {
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#4a0a18'], [1, '#14081a']]); c.fillRect(0, 0, B, H);
    c.save(); c.translate(B / 2, H / 2); for (let i = 0; i < 24; i++) { c.rotate(Math.PI / 12); c.fillStyle = mitAlpha(GOLD, i % 2 ? 0.07 : 0.02); c.beginPath(); c.moveTo(0, 0); c.lineTo(1100, -90); c.lineTo(1100, 90); c.fill(); } c.restore();
    const a = weich(0, 0.9, t); c.save(); c.globalAlpha = a; c.translate(B / 2, H / 2 - 10); c.scale(0.85 + 0.15 * a, 0.85 + 0.15 * a);
    c.strokeStyle = GOLD; c.lineWidth = 3; c.strokeRect(-290, -64, 580, 128);
    schrift(c, 'НОВОСТИ', 0, 2, 100, '#fff3dc', { font: 'Playfair Display', dick: 800, sperr: 8 }); c.restore();
    c.fillStyle = GOLD; c.fillRect(0, 410, B * weich(0.3, 1.5, t), 3);
    schrift(c, 'вечерний выпуск  ·  19:00', B / 2, 380, 22, '#e8d6b0', { font: 'Manrope', dick: 600, sperr: 4 });
}
function schluss(c, t) {
    c.fillStyle = '#14081a'; c.fillRect(0, 0, B, H); schrift(c, 'НОВОСТИ · ДО ЗАВТРА', B / 2, H / 2, 46, '#fff3dc', { font: 'Playfair Display', dick: 800, sperr: 5 });
}

export default {
    id: 'novosti',
    plakat: { szene: 'studio', t: 3 },
    titel, schluss,
    szenen: {
        studio, park, metro, blin, lebed,
        gruss: (c, t, s) => studio(c, t, s || { id: 'gruss' }), final: (c, t, s) => studio(c, t, s || { id: 'final' }),
        park0: (c, t, s) => studio(c, t, s || { id: 'park0' }), park1: (c, t, s) => park(c, t, s || { id: 'park1' }),
        metro1: (c, t, s) => metro(c, t, s || { id: 'metro1' }), metro2: (c, t, s) => metro(c, t, s || { id: 'metro2' }), hozyayka: (c, t, s) => metro(c, t, s || { id: 'hozyayka' }),
        blin1: (c, t, s) => blin(c, t, s || { id: 'blin1' }), blin2: (c, t, s) => blin(c, t, s || { id: 'blin2' }),
        lebed1: (c, t, s) => lebed(c, t, s || { id: 'lebed1' }), lebed2: (c, t, s) => lebed(c, t, s || { id: 'lebed2' }),
    },
};
