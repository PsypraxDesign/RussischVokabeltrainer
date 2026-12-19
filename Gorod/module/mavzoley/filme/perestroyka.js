// Film „Perestroika und das Ende der UdSSR“ (1991): Bild einer Röhrenfernsehers der 80er – gewölbter Schirm, Zeilen, warme Farben.
import { B, H, klemm, lerp, weich, rampe, zufall, misch, dunkler, heller, mitAlpha, verlauf, schein, ebene, kamera, vieleck, linie, kreis, rund, schrift,
    himmel, huegel, schnee, rauch, figur, menge, korn, vignette, fuenfstern, zinnenmauer, kremlturm, fahne } from './pinsel.js';

const PI2 = Math.PI * 2;
const RX = B * 0.05, RY = H * 0.05, RW = B * 0.9, RH = H * 0.9;      // Bildfläche im Gehäuse

// Rahmen, Wölbung, Zeilen – einmal gemalt; dazu Flackern und ein laufender heller Streifen
function roehre(c, t) {
    const m = ebene('per-roehre', (e) => {
        e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, '#4a3a2c'], [0.5, '#2c2218'], [1, '#1b140e']]); e.fillRect(0, 0, B, H);
        e.fillStyle = 'rgba(255,230,190,.12)'; e.fillRect(0, 0, B, 3); e.fillRect(0, 0, 3, H);
        e.globalCompositeOperation = 'destination-out'; e.fillStyle = '#000'; e.beginPath(); e.roundRect(RX, RY, RW, RH, 56); e.fill(); e.globalCompositeOperation = 'source-over';
        // innerer Schatten der Wölbung
        const g = e.createRadialGradient(B / 2, H / 2, H * 0.36, B / 2, H / 2, B * 0.62); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.55)');
        e.fillStyle = g; e.beginPath(); e.roundRect(RX, RY, RW, RH, 56); e.fill();
        e.strokeStyle = 'rgba(0,0,0,.7)'; e.lineWidth = 6; e.beginPath(); e.roundRect(RX - 3, RY - 3, RW + 6, RH + 6, 58); e.stroke();
        // Zeilen
        e.fillStyle = 'rgba(0,0,0,.18)'; for (let y = RY; y < RY + RH; y += 3) e.fillRect(RX, y, RW, 1);
        // Glanz oben links
        const gl = e.createLinearGradient(RX, RY, RX + 300, RY + 220); gl.addColorStop(0, 'rgba(255,255,255,.1)'); gl.addColorStop(1, 'rgba(255,255,255,0)');
        e.fillStyle = gl; e.beginPath(); e.roundRect(RX, RY, 360, 240, [56, 0, 120, 0]); e.fill();
    });
    c.drawImage(m, 0, 0);
    const fl = (Math.sin(t * 61) * 0.5 + Math.sin(t * 17.3) * 0.5) * 0.02;
    c.fillStyle = fl > 0 ? `rgba(255,240,210,${fl})` : `rgba(0,0,0,${-fl})`; c.fillRect(RX, RY, RW, RH);
    const y = RY + (((t * 70) % (RH + 160)) - 80);
    const g = c.createLinearGradient(0, y - 50, 0, y + 50); g.addColorStop(0, 'rgba(255,240,210,0)'); g.addColorStop(0.5, 'rgba(255,240,210,.05)'); g.addColorStop(1, 'rgba(255,240,210,0)');
    c.fillStyle = g; c.fillRect(RX, y - 50, RW, 100);
    const z = zufall(Math.floor(t * 15) + 5); if (z() < 0.12) { c.fillStyle = 'rgba(255,255,255,.12)'; c.fillRect(RX + 8, RY + z(0, RH), RW - 16, 2); }
    korn(c, t, 0.05);
}
function bild(c, t, fn) {      // Szene in die Bildfläche setzen
    c.fillStyle = '#000'; c.fillRect(0, 0, B, H);
    c.save(); c.translate(RX, RY); c.scale(0.9, 0.9); fn(c); c.restore();
    roehre(c, t);
}
// Hammer und Sichel mit Stern darüber (Mitte, Größe)
function sowjetZeichen(c, x, y, g) {
    c.save(); c.strokeStyle = '#f0c030'; c.lineWidth = g * 0.2; c.lineCap = 'round';
    c.beginPath(); c.arc(x, y, g * 0.75, -1.5, 2.3); c.stroke();
    c.beginPath(); c.moveTo(x + g * 0.7, y + g * 0.8); c.lineTo(x - g * 0.4, y - g * 0.4); c.stroke();
    c.lineWidth = g * 0.36; c.beginPath(); c.moveTo(x - g * 0.7, y - g * 0.12); c.lineTo(x - g * 0.15, y - g * 0.66); c.stroke(); c.restore();
    fuenfstern(c, x, y - g * 1.4, g * 0.36, '#f0c030');
}
function datum(c, text) { schrift(c, text, 932, 76, 30, 'rgba(0,0,0,.7)', { font: 'Manrope', dick: 800, sperr: 4, aus: 'right' }); schrift(c, text, 930, 74, 30, '#ffdf7a', { font: 'Manrope', dick: 800, sperr: 4, aus: 'right' }); }
const mantelFarben = ['#6b4a2e', '#4f5a34', '#8a6a2a', '#5a3a3a', '#3a4650', '#7a5a46'];

export default {
    id: 'perestroyka',
    plakat: { szene: 'putsch', t: 5 },
    szenen: {
        // ---------------------------------------------------------------- leere Regale, Schlange
        polki(c, t) {
            bild(c, t, (k) => {
                const bg = ebene('per-polki', (e) => {
                    e.fillStyle = verlauf(e, 0, 0, 0, 430, [[0, '#cdbf8e'], [1, '#a89a68']]); e.fillRect(0, 0, B, 430);
                    // Kacheln
                    e.strokeStyle = 'rgba(80,60,30,.18)'; e.lineWidth = 1; for (let x = 0; x < B; x += 48) { e.beginPath(); e.moveTo(x, 0); e.lineTo(x, 420); e.stroke(); } for (let y = 0; y < 420; y += 48) { e.beginPath(); e.moveTo(0, y); e.lineTo(B, y); e.stroke(); }
                    // Boden mit Fluchtlinien
                    e.fillStyle = verlauf(e, 0, 420, 0, H, [[0, '#7c6a4a'], [1, '#4c3e2a']]); e.fillRect(0, 420, B, 160);
                    for (let i = -6; i < 14; i++) { e.strokeStyle = 'rgba(0,0,0,.14)'; e.beginPath(); e.moveTo(700 + (i - 4) * 12, 420); e.lineTo(700 + (i - 4) * 150, 580); e.stroke(); }
                    // Neonröhren an der Decke
                    for (let i = 0; i < 3; i++) { e.fillStyle = '#f3f0d8'; e.fillRect(120 + i * 320, 24, 200, 8); }
                    // Regale: fast leer
                    for (let r = 0; r < 2; r++) {
                        const x0 = 40 + r * 400, w = 360;
                        e.fillStyle = '#4a3322'; e.fillRect(x0 - 10, 80, 12, 340); e.fillRect(x0 + w - 2, 80, 12, 340);
                        for (let s = 0; s < 4; s++) { e.fillStyle = '#6a4a30'; e.fillRect(x0 - 10, 130 + s * 76, w + 22, 10); e.fillStyle = 'rgba(0,0,0,.25)'; e.fillRect(x0, 140 + s * 76, w, 8); e.fillStyle = '#85694a'; e.fillRect(x0, 68 + s * 76 + 76 - 8, w, 3); }
                    }
                    const z = zufall(7);
                    const dose = (x, y, f) => { e.fillStyle = f; e.fillRect(x, y - 30, 22, 30); e.fillStyle = '#e8e2cc'; e.fillRect(x, y - 20, 22, 10); e.fillStyle = 'rgba(255,255,255,.3)'; e.fillRect(x + 3, y - 30, 3, 30); };
                    [[70, 216], [96, 216], [122, 216], [450, 140], [680, 292], [706, 292], [72, 368], [820, 368], [846, 368], [872, 368], [898, 368]].forEach(([x, y], i) => dose(x, y + 2, ['#b0312a', '#2d5aa0', '#3c7a4a', '#c88a2a'][i % 4]));
                    e.fillStyle = '#e8e2cc'; e.fillRect(300, 330, 60, 36); e.fillStyle = '#b0312a'; e.fillRect(300, 340, 60, 6);
                    // Schild
                    e.fillStyle = '#e8e2cc'; e.fillRect(440, 26, 150, 38); e.strokeStyle = '#3a2a1a'; e.lineWidth = 3; e.strokeRect(440, 26, 150, 38);
                    schrift(e, 'МОЛОКО', 515, 46, 24, '#7a1f1a', { font: 'Manrope', dick: 800, sperr: 2 });
                    // Theke mit Waage hinten rechts
                    e.fillStyle = '#6a4a30'; e.fillRect(770, 300, 244, 130); e.fillStyle = '#8a6a48'; e.fillRect(764, 292, 256, 12);
                    e.fillStyle = '#bfbfb4'; e.fillRect(850, 262, 40, 30); e.fillStyle = '#e8e2cc'; e.beginPath(); e.arc(870, 262, 24, Math.PI, 0); e.fill(); e.fillStyle = '#2a2a2a'; e.fillRect(860, 258, 20, 3);
                });
                k.drawImage(bg, 0, 0);
                // Verkäuferin
                figur(k, 930, 430, 220, { gewand: 'kleid', farbe: '#e8e2cc', farbe2: '#b0312a', haar: '#5a3a24', kopf: 'tuch', kopfFarbe: '#e8e2cc', frau: true, arme: 'gefaltet', blick: -1 });
                // Schlange: Diagonale von vorn links zur Theke hinten rechts; rückt langsam vor
                const n = 10, rueck = (t * 4) % 40;
                for (let i = n - 1; i >= 0; i--) {
                    const u = i / (n - 1), p = klemm(u + rueck / 480 * 0 + 0.0), s = 1 - u * 0.42, sw = Math.sin(t * 0.7 + i * 1.9) * 7, x = lerp(110, 700, u) + sw, y = lerp(560, 440, u), hh = 300 * s;
                    const farbe = mantelFarben[i % 6], frau = i % 3 === 1;
                    figur(k, x + weich(0, 16, t) * (-5 + i * 1.5), y, hh, { gewand: 'mantel', farbe, farbe2: dunkler(farbe, 0.35), hose: '#2d2a28', kopf: frau ? 'tuch' : (i % 3 === 0 ? 'pelz' : 'schiebermuetze'), kopfFarbe: frau ? ['#a43a2a', '#d0b060', '#5a7a50'][i % 3] : '#3a2a22', frau, blick: 1, arme: i % 2 ? 'unten' : 'gefaltet', haut: '#e0b08a',
                        hand: i % 2 ? (cc) => { cc.strokeStyle = '#d6c8a0'; cc.lineWidth = 0.012; for (let g = 0; g < 4; g++) { cc.beginPath(); cc.moveTo(0, 0); cc.quadraticCurveTo(-0.04 + g * 0.03, 0.17, 0, 0.27); cc.stroke(); } cc.strokeStyle = '#d6c8a0'; cc.strokeRect(-0.07, 0.1, 0.14, 0.17); } : null });
                }
                schein(k, 300, 20, 400, '#fff2c0', 0.18);
            });
            datum(c, '1980-е');
        },

        // ---------------------------------------------------------------- Gorbatschow, Glasnost
        glasnost(c, t) {
            bild(c, t, (k) => {
                const bg = ebene('per-glas', (e) => {
                    e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, '#8e1f1c'], [1, '#4a0f10']]); e.fillRect(0, 0, B, H);
                    e.strokeStyle = 'rgba(255,200,140,.12)'; e.lineWidth = 3; for (let x = 20; x < B; x += 48) { e.beginPath(); e.moveTo(x, 0); e.quadraticCurveTo(x + 14, 200, x, H); e.stroke(); }
                    e.fillStyle = 'rgba(255,210,120,.18)'; e.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? 90 : 230; e.lineTo(512 + Math.cos(a) * q, 230 + Math.sin(a) * q); } e.fill();
                });
                k.drawImage(bg, 0, 0);
                // Redner
                const w = Math.sin(t * 3.2) * 0.03;
                figur(k, 512, 545, 400, { gewand: 'anzug', farbe: '#3a3530', farbe2: '#c8b890', haar: '#8a8070', haut: '#e0b08a', arme: 'zeigt', armV: [0.33 + w, -0.83 + Math.sin(t * 2.1) * 0.04], blick: 1 });
                // Holzpult und Mikrofon
                k.fillStyle = '#6a4326'; k.beginPath(); k.moveTo(380, 330); k.lineTo(644, 330); k.lineTo(660, 560); k.lineTo(364, 560); k.fill();
                k.fillStyle = '#8a5c34'; k.fillRect(370, 324, 284, 14); k.fillStyle = '#3a2214'; k.fillRect(494, 370, 36, 70);
                linie(k, [[470, 328], [466, 290], [488, 262]], '#202020', 4); kreis(k, 492, 260, 9, '#303030');
                // Zeitungen schweben herab, drehen sich
                const z = zufall(12);
                for (let i = 0; i < 12; i++) {
                    const u = (z(0, 1) + t * 0.07 * z(0.7, 1.3)) % 1, x = z(60, 960) + Math.sin(t * 0.8 + i) * 30, y = -60 + u * 640, r = Math.sin(t * 0.9 + i * 2) * 0.5 + i;
                    k.save(); k.translate(x, y); k.rotate(r * 0.4); k.fillStyle = '#e8e0c8'; k.fillRect(-26, -34, 52, 68); k.fillStyle = '#2a2420'; k.fillRect(-20, -28, 40, 8); k.fillStyle = '#6a6458'; for (let l = 0; l < 6; l++) k.fillRect(-20, -14 + l * 8, l % 2 ? 40 : 28, 3); k.restore();
                }
                // Banner
                k.globalAlpha = weich(0, 1.5, t); schrift(k, 'ПЕРЕСТРОЙКА', 512, 56, 46, '#ffe9b8', { font: '"Playfair Display"', dick: 800, sperr: 6 }); k.globalAlpha = weich(3, 4.5, t);
                schrift(k, 'ГЛАСНОСТЬ', 512, 108, 42, '#ffc95c', { font: '"Playfair Display"', dick: 800, sperr: 6 }); k.globalAlpha = 1;
                // Zuhörer von hinten: Köpfe und Schultern, klatschende Hände
                const zz = zufall(3);
                for (let i = 0; i < 12; i++) {
                    const x = 30 + i * 86 + zz(-14, 14), y = 575 + zz(-10, 10), hh = 190 + zz(-10, 24), kl = Math.abs(Math.sin(t * 6 + i * 1.7));
                    k.fillStyle = ['#241814', '#2c1c14', '#1c1410'][i % 3]; k.beginPath(); k.ellipse(x, y, 48, 72, 0, Math.PI, 0); k.fill();
                    k.fillStyle = ['#c89a78', '#d6ac88', '#b88a68'][i % 3]; k.beginPath(); k.ellipse(x, y - 78, 22, 26, 0, 0, PI2); k.fill();
                    k.fillStyle = ['#3a2a1c', '#6a4a2a', '#1a1410', '#8a6a3a'][i % 4]; k.beginPath(); k.ellipse(x, y - 86, 23, 22, 0, Math.PI, 0); k.fill();
                }
                schein(k, 512, 60, 420, '#ffe0a0', 0.2);
            });
            datum(c, '1985');
        },

        // ---------------------------------------------------------------- Tschernobyl
        tschernobyl(c, t) {
            bild(c, t, (k) => {
                const bg = ebene('per-tsch', (e) => {
                    e.fillStyle = verlauf(e, 0, 0, 0, 440, [[0, '#04090d'], [0.6, '#0d1d1c'], [1, '#2a3a24']]); e.fillRect(0, 0, B, 440);
                    const z = zufall(9); e.fillStyle = '#cfe8d8'; for (let i = 0; i < 70; i++) { e.globalAlpha = z(0.2, 0.7); e.fillRect(z(0, B), z(0, 260), 1.5, 1.5); } e.globalAlpha = 1;
                    // ferne Wälder
                    e.fillStyle = '#0a1410'; e.beginPath(); e.moveTo(0, 440); for (let x = 0; x <= B; x += 14) e.lineTo(x, 396 - Math.abs(Math.sin(x * 0.07)) * 18 - z(0, 14)); e.lineTo(B, 440); e.fill();
                    // Kraftwerk: Hallen, Block und gestreifter Schornstein
                    e.fillStyle = '#2c3d38'; e.fillRect(300, 330, 330, 82); e.fillRect(360, 296, 120, 40); e.fillStyle = '#374a44'; e.fillRect(520, 310, 90, 100);
                    e.fillStyle = '#2c3d38'; e.fillRect(240, 350, 70, 62);
                    for (let i = 0; i < 9; i++) { e.fillStyle = 'rgba(255,230,140,.7)'; if (i % 3 !== 1) e.fillRect(312 + i * 34, 348, 16, 8); }
                    for (let i = 0; i < 8; i++) { e.fillStyle = i % 2 ? '#d8d0c4' : '#b03a2a'; e.fillRect(676, 130 + i * 28, 26, 28); }
                    e.fillStyle = '#1b2523'; e.fillRect(690, 130, 4, 300); e.fillRect(666, 410, 56, 4);
                    // Straße
                    e.fillStyle = '#10130f'; e.fillRect(0, 412, B, 170); e.fillStyle = '#242a22'; e.beginPath(); e.moveTo(0, 470); e.lineTo(B, 440); e.lineTo(B, 540); e.lineTo(0, 560); e.fill();
                    e.strokeStyle = '#8a8a70'; e.setLineDash([36, 28]); e.lineWidth = 3; e.beginPath(); e.moveTo(0, 515); e.lineTo(B, 490); e.stroke(); e.setLineDash([]);
                });
                k.drawImage(bg, 0, 0);
                // Rauchfahne, grünlich-gelb angestrahlt
                const gl = 0.5 + 0.08 * Math.sin(t * 2.2);
                schein(k, 420, 300, 260, '#9bd84a', gl * 0.8); schein(k, 420, 250, 160, '#ffd84a', gl * 0.5);
                rauch(k, 430, 300, t, { farbe: '#415a3a', hoehe: 340, breite: 34, wind: 220, alpha: 0.4, n: 26, tempo: 0.07, saat: 6 });
                rauch(k, 430, 300, t + 0.4, { farbe: '#7a8a50', hoehe: 280, breite: 20, wind: 190, alpha: 0.28, n: 18, tempo: 0.09, saat: 3 });
                // Riesenrad im Vordergrund links, steht still, Gondeln leicht schaukelnd
                const rx = 180, ry = 262, rr = 132;
                k.strokeStyle = '#26332f'; k.lineWidth = 6; k.beginPath(); k.arc(rx, ry, rr, 0, PI2); k.stroke(); k.lineWidth = 3; k.beginPath(); k.arc(rx, ry, rr * 0.55, 0, PI2); k.stroke();
                for (let i = 0; i < 12; i++) { const a = i / 12 * PI2 + 0.2; linie(k, [[rx, ry], [rx + Math.cos(a) * rr, ry + Math.sin(a) * rr]], '#26332f', 2.5);
                    const gx = rx + Math.cos(a) * rr, gy = ry + Math.sin(a) * rr + 12, sw = Math.sin(t * 1.4 + i) * 0.04; k.save(); k.translate(gx, gy - 12); k.rotate(sw); k.translate(0, 12); k.fillStyle = ['#b03a2a', '#d8a030', '#3a6a9a'][i % 3]; k.fillRect(-9, -8, 18, 16); k.restore(); }
                linie(k, [[rx - 74, 430], [rx, ry], [rx + 74, 430]], '#26332f', 8); kreis(k, rx, ry, 10, '#26332f');
                // Busse fahren die Straße entlang
                const bus = (x, y, s) => {
                    k.fillStyle = '#c8a028'; k.fillRect(x, y - 44 * s, 128 * s, 44 * s); k.fillStyle = '#e8d070'; k.fillRect(x, y - 44 * s, 128 * s, 6 * s);
                    for (let i = 0; i < 6; i++) { k.fillStyle = '#16221e'; k.fillRect(x + 10 * s + i * 19 * s, y - 36 * s, 14 * s, 14 * s); }
                    kreis(k, x + 24 * s, y, 8 * s, '#101010'); kreis(k, x + 100 * s, y, 8 * s, '#101010'); schein(k, x + 130 * s, y - 14 * s, 90 * s, '#fff0b0', 0.55);
                };
                for (let i = 0; i < 4; i++) { const x = ((1100 - t * 90 + i * 330) % 1500) - 200; bus(x, 520 - (x / B) * 22, 1.5 - x / B * 0.4); }
            });
            datum(c, '1986');
        },

        // ---------------------------------------------------------------- Mauer, Afghanistan
        mauer(c, t) {
            const A = t >= 5.2;      // A: Mauer (ab 5,2 s) – davor die Brücke aus Afghanistan
            bild(c, t, (k) => {
                if (A) {
                    const bg = ebene('per-mauer', (e) => {
                        e.fillStyle = verlauf(e, 0, 0, 0, 440, [[0, '#0b1020'], [1, '#33304a']]); e.fillRect(0, 0, B, 440);
                        // Brandenburger Tor ganz schlicht im Hintergrund
                        e.fillStyle = '#4a4258'; e.fillRect(280, 170, 460, 24); e.fillRect(290, 194, 440, 14); for (let i = 0; i < 6; i++) e.fillRect(300 + i * 80, 208, 22, 180);
                        e.fillStyle = '#5a4f68'; e.fillRect(420, 140, 180, 30);
                        e.fillStyle = '#242030'; e.fillRect(0, 420, B, 160);
                    });
                    k.drawImage(bg, 0, 0);
                    // Scheinwerferstrahlen
                    k.save(); k.globalCompositeOperation = 'lighter'; [[120, 0.25], [900, -0.3]].forEach(([x, a], i) => { const aa = a + Math.sin(t * 0.8 + i) * 0.12; k.fillStyle = 'rgba(255,240,200,.1)'; k.beginPath(); k.moveTo(x, 60); k.lineTo(x + Math.sin(aa) * 800 - 90, 60 + Math.cos(aa) * 800); k.lineTo(x + Math.sin(aa) * 800 + 90, 60 + Math.cos(aa) * 800); k.fill(); }); k.restore();
                    // Mauer: Betonplatten mit bunten Bildern, Krone mit Rohr
                    for (let i = 0; i < 6; i++) {
                        const x = i * 190 - 20; k.fillStyle = verlauf(k, 0, 360, 0, 560, [[0, '#cfcbc0'], [1, '#9a968a']]); k.fillRect(x, 360, 186, 230);
                        k.fillStyle = '#a8a498'; k.fillRect(x, 360, 186, 6); k.fillStyle = '#e8e4d8'; k.beginPath(); k.ellipse(x + 93, 356, 93, 14, 0, 0, PI2); k.fill();
                        const z = zufall(i + 20); ['#e04a8a', '#3aa0d8', '#f0c030', '#5ac060', '#ff7a30'].forEach((f, j) => { k.fillStyle = f; k.globalAlpha = 0.85; k.beginPath(); k.ellipse(x + z(30, 150), 420 + z(0, 120), z(18, 46), z(8, 20), z(0, 3), 0, PI2); k.fill(); }); k.globalAlpha = 1;
                    }
                    // Menschen auf der Mauer, jubelnd
                    for (let i = 0; i < 9; i++) {
                        const x = 70 + i * 112 + Math.sin(i * 3) * 24, ss = 1 - (i % 3) * 0.06, jub = Math.abs(Math.sin(t * 4 + i * 1.3)) * 10;
                        figur(k, x, 362 - jub, 150 * ss, { gewand: i % 2 ? 'mantel' : 'hemd', farbe: ['#c84a2a', '#2a6aa8', '#e8c048', '#5a8a48', '#a83a6a'][i % 5], hose: '#242028', kopf: i % 4 === 0 ? 'schiebermuetze' : null, frau: i % 3 === 1, arme: 'hoch', haut: '#e0b08a', blick: i % 2 ? 1 : -1, farbe2: '#d8c8a0' });
                    }
                    // Hammer und Funken, vorn unten
                    const sp = zufall(Math.floor(t * 10) + 2);
                    for (let i = 0; i < 16; i++) { k.fillStyle = '#ffd860'; k.fillRect(540 + sp(-90, 90), 470 + sp(-30, 40), 2.4, 2.4); }
                    fahne(k, 730, 170, 110, 70, t, ['#101010', '#c8281c', '#f0c030'], { mast: 200, wind: 1.1 });
                    if (t < 5.9) { const z = zufall(Math.floor(t * 30)); k.fillStyle = `rgba(255,255,255,${0.6 * (1 - (t - 5.2) / 0.7)})`; for (let q = 0; q < 50; q++) k.fillRect(0, z(0, H), B, z(1, 9)); }
                } else {
                    // Brücke über den Grenzfluss, früher Morgen: heimkehrende Kolonne
                    const bg = ebene('per-afgh', (e) => {
                        e.fillStyle = verlauf(e, 0, 0, 0, 460, [[0, '#d8a07a'], [0.6, '#f0d4a0'], [1, '#e8d8b0']]); e.fillRect(0, 0, B, 460);
                        e.fillStyle = '#a89070'; e.beginPath(); e.moveTo(0, 360); for (let x = 0; x <= B; x += 40) e.lineTo(x, 330 - Math.abs(Math.sin(x * 0.012)) * 50); e.lineTo(B, 460); e.lineTo(0, 460); e.fill();
                        e.fillStyle = '#7a8a8a'; e.fillRect(0, 456, B, 130);
                        for (let i = 0; i < 9; i++) { e.fillStyle = '#4a5050'; e.fillRect(i * 130 + 20, 280, 10, 190); }
                        e.strokeStyle = '#4a5050'; e.lineWidth = 6; e.beginPath(); e.moveTo(0, 282); e.lineTo(B, 282); e.stroke();
                        for (let i = 0; i < 18; i++) { e.lineWidth = 3; e.beginPath(); e.moveTo(i * 65 + 20, 470); e.lineTo(i * 65 + 52, 282); e.lineTo(i * 65 + 85, 470); e.stroke(); }
                        e.fillStyle = '#6a6a60'; e.fillRect(0, 468, B, 14);
                    });
                    k.drawImage(bg, 0, 0);
                    const fz = (x, y, s, i) => {      // Schützenpanzer mit sitzenden Soldaten
                        k.fillStyle = '#5a6040'; k.beginPath(); k.moveTo(x, y); k.lineTo(x + 20 * s, y - 40 * s); k.lineTo(x + 140 * s, y - 44 * s); k.lineTo(x + 170 * s, y - 20 * s); k.lineTo(x + 170 * s, y); k.fill();
                        k.fillStyle = '#7a8058'; k.fillRect(x + 70 * s, y - 56 * s, 56 * s, 14 * s); k.fillStyle = '#2a2a24'; k.fillRect(x + 126 * s, y - 52 * s, 34 * s, 4 * s);
                        for (let w = 0; w < 4; w++) kreis(k, x + (26 + w * 36) * s, y - 2 * s, 11 * s, '#1a1a16');
                        for (let q = 0; q < 3; q++) figur(k, x + (50 + q * 32) * s, y - 40 * s + Math.sin(t * 3 + q + i) * 2, 70 * s, { gewand: 'uniform', farbe: '#6a7048', farbe2: '#6a7048', kopf: q % 2 ? 'stahlhelm' : 'budjonowka', kopfFarbe: '#6a7048', arme: q === 1 ? 'hoch' : 'unten', haut: '#d8a888', stiefel: false, blick: -1, riemen: false });
                    };
                    for (let i = 0; i < 2; i++) { const x = (t * 80 - i * 620 + 900) % 1400 - 460; fz(x, 470, 2.3, i); }
                    fahne(k, 940, 190, 80, 52, t, ['#c8281c'], { mast: 270, wind: 1.1 });
                }
            });
            datum(c, A ? '1989' : '1989');
        },

        // ---------------------------------------------------------------- Putsch, August 1991
        putsch(c, t) {
            bild(c, t, (k) => {
                const bg = ebene('per-putsch', (e) => {
                    e.fillStyle = verlauf(e, 0, 0, 0, 440, [[0, '#2e2a58'], [0.55, '#c8685a'], [1, '#f0b070']]); e.fillRect(0, 0, B, 440);
                    // Weißes Haus: Mittelblock, Flügel, Turm
                    e.fillStyle = '#e8e0d0'; e.fillRect(300, 190, 420, 200); e.fillRect(240, 240, 70, 150); e.fillRect(710, 240, 70, 150); e.fillStyle = '#d8d0be'; e.fillRect(440, 120, 140, 80);
                    e.fillStyle = '#c8c0ae'; e.fillRect(470, 90, 80, 34); e.fillStyle = '#8a8478'; e.fillRect(508, 56, 4, 40);
                    for (let r = 0; r < 8; r++) for (let i = 0; i < 20; i++) { e.fillStyle = (r * 7 + i * 3) % 5 === 0 ? '#ffd890' : '#4a5668'; e.fillRect(308 + i * 20.5, 200 + r * 23, 11, 12); }
                    for (let r = 0; r < 6; r++) for (let i = 0; i < 3; i++) { e.fillStyle = '#4a5668'; e.fillRect(248 + i * 20, 250 + r * 22, 10, 12); e.fillRect(718 + i * 20, 250 + r * 22, 10, 12); }
                    e.fillStyle = '#4a4440'; e.fillRect(0, 390, B, 190); e.fillStyle = '#6a625a'; e.fillRect(0, 388, B, 5);
                });
                k.drawImage(bg, 0, 0);
                // Trikolore groß, links hinten
                fahne(k, 120, 40, 200, 130, t, ['#f2f2f2', '#2a5ca8', '#d03a2a'], { mast: 380, wind: 0.9 });
                fahne(k, 840, 70, 140, 90, t + 1, ['#f2f2f2', '#2a5ca8', '#d03a2a'], { mast: 330, wind: 1.1 });
                // Barrikade: Gitter, Balken, Bus
                for (let i = 0; i < 18; i++) { const x = 10 + i * 60; linie(k, [[x, 470], [x + 30, 410], [x + 56, 470]], '#2a2622', 4); }
                k.fillStyle = '#6a625a'; k.fillRect(0, 464, B, 18);
                // Panzer
                const px = 512, py = 440;
                k.fillStyle = '#4a5238'; k.beginPath(); k.moveTo(px - 220, py); k.lineTo(px - 200, py - 46); k.lineTo(px + 190, py - 46); k.lineTo(px + 230, py); k.fill();
                k.fillStyle = '#5a6444'; k.beginPath(); k.ellipse(px, py - 56, 100, 28, 0, Math.PI, 0); k.fill(); k.fillRect(px - 100, py - 58, 200, 14);
                k.fillStyle = '#3a4230'; k.fillRect(px + 90, py - 66, 190, 10);
                k.fillStyle = '#2a2a22'; k.fillRect(px - 232, py - 4, 464, 40); for (let i = 0; i < 7; i++) { kreis(k, px - 200 + i * 66, py + 18, 22, '#4a4a40'); kreis(k, px - 200 + i * 66, py + 18, 9, '#2a2a22'); }
                k.strokeStyle = '#1a1a16'; k.lineWidth = 3; for (let i = 0; i < 40; i++) { const x = px - 228 + i * 11.6 + (t * 20) % 11.6; k.beginPath(); k.moveTo(x, py - 4); k.lineTo(x, py - 1); k.stroke(); }
                // Jelzin auf dem Panzer: schlichte Gestalt, Arm erhoben, spricht
                figur(k, px - 20, py - 70, 210, { gewand: 'anzug', farbe: '#2a2e3c', farbe2: '#e8e0d0', haar: '#d0c8c0', haut: '#e0b08a', arme: 'zeigt', armV: [0.3, -1.02 + Math.sin(t * 2.4) * 0.04], blick: 1 });
                // Menschen um den Panzer, Fahnen und Blumen
                const z = zufall(5);
                for (let i = 0; i < 14; i++) {
                    const x = 30 + i * 70 + z(-14, 14), y = 500 + z(0, 16), hh = 170 + z(-10, 12), farb = ['#c84a2a', '#4a6a9a', '#d8b048', '#6a8a50', '#8a4a6a', '#6a5a4a'][i % 6];
                    if (Math.abs(x - px) < 250) continue;
                    figur(k, x, y, hh, { gewand: i % 3 === 1 ? 'mantel' : 'hemd', farbe: farb, farbe2: dunkler(farb, 0.3), hose: '#2a2628', frau: i % 4 === 1, kopf: i % 5 === 0 ? 'schiebermuetze' : null, haut: '#dfae88', arme: i % 3 === 0 ? 'hoch' : 'unten', blick: x < px ? 1 : -1, gang: undefined });
                }
                schein(k, 512, 360, 360, '#ffb070', 0.18);
            });
            datum(c, '19–21.08.1991');
        },

        // ---------------------------------------------------------------- Flagge sinkt, 15 Staaten
        flagge(c, t) {
            bild(c, t, (k) => {
                const bg = ebene('per-flagge', (e) => {
                    e.fillStyle = verlauf(e, 0, 0, 0, 500, [[0, '#0e1630'], [0.7, '#2e3a62'], [1, '#5a5a78']]); e.fillRect(0, 0, B, 500);
                    // Kremlmauer und Senatsgebäude
                    zinnenmauer(e, 0, B, 440, 100, '#8a3a2c');
                    e.fillStyle = '#c8a84a'; e.fillRect(360, 200, 300, 242); e.fillStyle = '#e6d08a'; e.fillRect(360, 200, 300, 12);
                    for (let r = 0; r < 4; r++) for (let i = 0; i < 9; i++) { e.fillStyle = (r + i) % 3 ? '#ffe9a0' : '#8a7a44'; e.fillRect(374 + i * 32, 224 + r * 46, 16, 28); }
                    e.fillStyle = '#2e6b50'; e.beginPath(); e.ellipse(510, 200, 90, 70, 0, Math.PI, 0); e.fill(); e.fillRect(420, 196, 180, 8);
                    e.fillStyle = '#e6d08a'; e.fillRect(498, 120, 24, 30); e.fillStyle = '#d9b44a'; e.beginPath(); e.arc(510, 118, 14, 0, PI2); e.fill();
                    // Boden
                    e.fillStyle = verlauf(e, 0, 440, 0, H, [[0, '#3a3a48'], [1, '#1c1c26']]); e.fillRect(0, 440, B, 140);
                });
                k.drawImage(bg, 0, 0);
                kremlturm(k, 150, 440, 330, { uhr: false, nacht: true }); kremlturm(k, 880, 440, 300, { uhr: false, nacht: true });
                schein(k, 510, 330, 380, '#ffd890', 0.25);
                // Fahnenstange auf dem Dach (Mast von y = 118 bis 30), Fahne wandert
                const mastY = 120, top = 22, laenge = 98;
                linie(k, [[510, mastY], [510, top]], '#8a8478', 4);
                const ab = weich(0.4, 5.4, t), auf = weich(5.8, 9.6, t);
                if (ab < 1) fahne(k, 511, lerp(top + 2, mastY + 10, ab), 86, 56, t, ['#c8281c'], { mast: 0, wind: 1.1, zeichen: (cc, w, h) => { sowjetZeichen(cc, w * 0.2, h * 0.38, h * 0.2); } });
                if (auf > 0) fahne(k, 511, lerp(mastY + 10, top + 2, auf), 86, 56, t + 2, ['#f2f2f2', '#2a5ca8', '#d03a2a'], { mast: 0, wind: 1.1 });
                // 15 Staaten: Fähnchen erscheinen nacheinander über der Menge (Datum und Kremlfahne bleiben frei)
                const fa = ['#f08a70', '#2a5ca8', '#e8d040', '#3a8a4a', '#f2f2f2', '#d06a28', '#8a3a8a', '#28a0a0', '#c8a040', '#e88ab0', '#406ac8', '#58a838', '#d84870', '#707070', '#30a878'];
                for (let i = 0; i < 15; i++) {
                    const u = weich(4.5 + i * 0.3, 4.9 + i * 0.3, t); if (u <= 0) continue;
                    const x = 100 + i * 60.5, y = 352 + (1 - u) * 40; k.globalAlpha = u; linie(k, [[x, y + 110], [x, y]], '#d8d0c0', 2); vieleck(k, [[x, y], [x + 36, y + 6 + Math.sin(t * 4 + i) * 2], [x, y + 18]], fa[i]); k.globalAlpha = 1;
                }
                // Menschen auf dem Platz, Schatten gegen das Licht
                menge(k, { x1: 40, x2: 984, y: 560, h: 150, n: 18, reihen: 2, saat: 3, t, stil: (i, z) => ({ silhouette: '#15151f', gewand: i % 3 ? 'mantel' : 'anzug', kopf: i % 3 === 1 ? 'pelz' : null, frau: i % 4 === 0, arme: 'unten' }), wippen: 0.005 });
                schnee(k, t, { n: 120, saat: 6, wind: 10, farbe: '#ffffff', gr: 1.3 });
            });
            datum(c, '25.12.1991');
        },
    },
};
