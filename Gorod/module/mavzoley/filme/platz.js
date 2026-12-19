// Bonusfilm „Der Rote Platz und das Mausoleum“: Sommerabend, Winter 1924, Baustelle 1930, Regen 1945, Dämmerung 1991, heller Vormittag heute.
import { B, H, weich, rampe, lerp, zufall, misch, dunkler, heller, mitAlpha, verlauf, schein, ebene, kamera, vieleck, linie, kreis, himmel, huegel, wolken,
    schnee, regen, tanne, kuppel, kreuz, zinnenmauer, kremlturm, fahne, figur, menge, vignette, schrift } from './pinsel.js';

// Basilius-Kathedrale: neun Türme um das hohe Zeltdach; Fußmitte (x, y), Gesamthöhe h
function basilius(c, x, y, h, licht = 0) {
    const zieg = misch('#b04a34', '#ffb070', licht * 0.25), hell = '#efe0c6';
    const turm = (dx, b, hoch, r, farben, art) => {
        const tx = x + dx * h, w = b * h, o = y - hoch * h;
        c.fillStyle = verlauf(c, tx - w / 2, 0, tx + w / 2, 0, [[0, heller(zieg, 0.12)], [0.55, zieg], [1, dunkler(zieg, 0.35)]]); c.fillRect(tx - w / 2, o, w, y - o);
        c.fillStyle = hell; [0.02, 0.3, 0.55].forEach(f => c.fillRect(tx - w * 0.54, o + (y - o) * f, w * 1.08, h * 0.009));
        c.fillStyle = dunkler(zieg, 0.6); [-0.24, 0.1].forEach(f => { c.beginPath(); c.roundRect(tx + f * w, o + (y - o) * 0.09, w * 0.15, (y - o) * 0.14, w * 0.07); c.fill(); });
        for (let i = -1; i <= 1; i++) { c.beginPath(); c.arc(tx + i * w * 0.33, o + h * 0.002, w * 0.17, Math.PI, 0); c.fillStyle = hell; c.fill(); }
        const R = r * h, ky = o - h * 0.012;
        c.fillStyle = zieg; c.fillRect(tx - R * 0.78, ky - h * 0.02, R * 1.56, h * 0.03);
        kuppel(c, tx, ky - h * 0.018, R, farben[0], { mitKreuz: false });
        c.save(); c.beginPath(); const kh = R * 1.9, ku = ky - h * 0.018;      // Muster nur auf der Kuppel
        c.moveTo(tx - R * 0.86, ku); c.bezierCurveTo(tx - R * 1.59, ku - kh * 0.42, tx - R * 0.55, ku - kh * 0.66, tx, ku - kh); c.bezierCurveTo(tx + R * 0.55, ku - kh * 0.66, tx + R * 1.59, ku - kh * 0.42, tx + R * 0.86, ku); c.closePath(); c.clip();
        c.strokeStyle = farben[1]; c.lineWidth = R * 0.2; c.globalAlpha = 0.85;
        if (art === 'dreh') for (let i = -4; i < 8; i++) { c.beginPath(); c.moveTo(tx - R * 1.5, ku - i * R * 0.5); c.quadraticCurveTo(tx, ku - i * R * 0.5 - R * 0.5, tx + R * 1.5, ku - i * R * 0.5 - R * 1.3); c.stroke(); }
        else if (art === 'zick') for (let i = 0; i < 6; i++) { c.beginPath(); for (let j = 0; j <= 8; j++) c.lineTo(tx - R * 1.4 + j * R * 0.35, ku - i * R * 0.42 - (j % 2) * R * 0.24); c.stroke(); }
        else for (let i = -2; i <= 2; i++) { c.beginPath(); c.moveTo(tx + i * R * 0.3, ku); c.quadraticCurveTo(tx + i * R * 0.62, ku - kh * 0.45, tx, ku - kh); c.stroke(); }
        c.restore();
        kreuz(c, tx, ku - kh + 1, R * 0.95, '#f0cd6a');
    };
    turm(-0.3, 0.1, 0.36, 0.062, ['#2f7a55', '#e2b84a'], 'dreh'); turm(0.3, 0.1, 0.36, 0.062, ['#c4402f', '#f0e4c8'], 'dreh');
    // Mitte: Zeltdach
    const m = h * 0.085; c.fillStyle = verlauf(c, x - m, 0, x + m, 0, [[0, heller(zieg, 0.1)], [0.55, zieg], [1, dunkler(zieg, 0.35)]]); c.fillRect(x - m, y - h * 0.6, m * 2, h * 0.6);
    for (let k = 0; k < 2; k++) for (let i = -1; i <= 1; i++) { c.beginPath(); c.arc(x + i * m * 0.64, y - h * (0.6 - k * 0.045), m * 0.33, Math.PI, 0); c.fillStyle = k ? dunkler(hell, 0.1) : hell; c.fill(); }
    vieleck(c, [[x - m * 0.95, y - h * 0.6], [x, y - h * 0.9], [x + m * 0.95, y - h * 0.6]], zieg); vieleck(c, [[x, y - h * 0.9], [x + m * 0.95, y - h * 0.6], [x + m * 0.25, y - h * 0.6]], dunkler(zieg, 0.28));
    linie(c, [[x - m * 0.5, y - h * 0.6], [x, y - h * 0.88]], '#e2b84a', h * 0.005); linie(c, [[x + m * 0.25, y - h * 0.6], [x, y - h * 0.88]], '#e2b84a', h * 0.005);
    kuppel(c, x, y - h * 0.885, h * 0.022, '#e0b64c', {}); 
    turm(-0.175, 0.115, 0.47, 0.07, ['#2b5fa8', '#f0ead8'], 'dreh'); turm(0.175, 0.115, 0.47, 0.07, ['#2f7a55', '#c4402f'], 'zick');
    turm(-0.075, 0.1, 0.3, 0.058, ['#c4402f', '#e2b84a'], 'rippe'); turm(0.085, 0.1, 0.32, 0.06, ['#e2b84a', '#2b5fa8'], 'zick');
    // Galerie mit Bögen
    c.fillStyle = verlauf(c, 0, y - h * 0.15, 0, y, [[0, zieg], [1, dunkler(zieg, 0.4)]]); c.fillRect(x - h * 0.4, y - h * 0.14, h * 0.8, h * 0.14);
    c.fillStyle = '#3f7d62'; vieleck(c, [[x - h * 0.42, y - h * 0.135], [x - h * 0.38, y - h * 0.17], [x + h * 0.38, y - h * 0.17], [x + h * 0.42, y - h * 0.135]], '#3f7d62');
    for (let i = 0; i < 9; i++) { c.beginPath(); c.roundRect(x - h * 0.37 + i * h * 0.084, y - h * 0.1, h * 0.056, h * 0.1, [h * 0.028, h * 0.028, 0, 0]); c.fillStyle = dunkler(zieg, 0.62); c.fill(); }
}
// Mausoleum (Stein 1930 oder Holz 1924), Fußmitte (x, y), Breite b; bau 0…1 = wie viele Stufen schon stehen
function mausoleum(c, x, y, b, { holz = false, bau = 1, rot = '#8c2f27', dunkel = '#2d2325', t = 0 } = {}) {
    const st = holz ? [[1, 0.13], [0.8, 0.1], [0.6, 0.09], [0.42, 0.08]] : [[1, 0.14], [0.94, 0.022], [0.82, 0.12], [0.76, 0.022], [0.62, 0.1], [0.55, 0.02], [0.44, 0.07]];
    let o = y;
    st.forEach(([w, h], i) => {
        const f = rampe(i / st.length, (i + 1) / st.length, bau); if (f <= 0) return;
        const farbe = holz ? '#9a6a3c' : i % 2 ? dunkel : rot, yy = o - h * b - (1 - f) * 90;
        c.globalAlpha = Math.min(1, f * 1.6);
        c.fillStyle = verlauf(c, x - w * b / 2, 0, x + w * b / 2, 0, [[0, heller(farbe, 0.12)], [0.6, farbe], [1, dunkler(farbe, 0.3)]]); c.fillRect(x - w * b / 2, yy, w * b, h * b);
        c.strokeStyle = mitAlpha(dunkler(farbe, 0.45), 0.5); c.lineWidth = 1; c.beginPath();
        if (holz) for (let k = 1; k < 5; k++) { c.moveTo(x - w * b / 2, yy + h * b * k / 5); c.lineTo(x + w * b / 2, yy + h * b * k / 5); }
        else if (h > 0.05) for (let k = 1; k < 9; k++) { c.moveTo(x - w * b / 2 + w * b * k / 9, yy); c.lineTo(x - w * b / 2 + w * b * k / 9, yy + h * b); }
        c.stroke(); c.globalAlpha = 1; o -= h * b;
    });
    const f = weich(0.85, 1, bau); if (f <= 0) return;
    c.globalAlpha = f; const dk = holz ? '#5a3a20' : dunkel;
    for (let i = 0; i < 6; i++) c.fillRect(x - b * 0.19 + i * b * 0.073, o - b * 0.07, b * 0.016, b * 0.07);
    c.fillStyle = dk; for (let i = 0; i < 6; i++) c.fillRect(x - b * 0.19 + i * b * 0.073, o - b * 0.07, b * 0.016, b * 0.07);
    c.fillStyle = holz ? '#7a5230' : rot; c.fillRect(x - b * 0.215, o - b * 0.092, b * 0.43, b * 0.026);
    c.fillStyle = dk; c.fillRect(x - b * 0.17, y - b * 0.245, b * 0.34, b * 0.07);
    schrift(c, 'ЛЕНИН', x, y - b * 0.207, b * 0.055, holz ? '#e8d3a8' : '#c8503f', { font: 'Manrope', dick: 800, sperr: b * 0.012 });
    c.fillStyle = '#120c0b'; c.fillRect(x - b * 0.05, y - b * 0.125, b * 0.1, b * 0.125);
    if (!holz) { c.fillStyle = mitAlpha('#ffc27a', 0.65 + 0.1 * Math.sin(t * 2)); c.fillRect(x - b * 0.036, y - b * 0.11, b * 0.072, b * 0.11); }
    c.globalAlpha = 1;
}
function pflaster(c, y, farbe, saat = 4) {      // Platz in Perspektive
    c.fillStyle = verlauf(c, 0, y, 0, H, [[0, heller(farbe, 0.1)], [1, dunkler(farbe, 0.35)]]); c.fillRect(0, y, B, H - y);
    const z = zufall(saat);
    for (let i = 0; i < 16; i++) { const yy = y + Math.pow(i / 16, 1.8) * (H - y), hh = 1 + i * 0.16; for (let x = -z(0, 60); x < B; x += 26 + i * 6) { c.globalAlpha = z(0.05, 0.22); c.fillStyle = z() < 0.5 ? '#000' : '#fff'; c.fillRect(x, yy, 22 + i * 5, hh + i * 0.5); } }
    c.globalAlpha = 1;
}
function kulisse(c, { mauer = '#8f3a2c', turm = {}, y = 440 } = {}) {      // Kremlmauer mit Senats- und Erlöserturm, Tannen davor
    zinnenmauer(c, 0, B, y - 20, 96, mauer);
    kremlturm(c, 905, y - 14, 372, { farbe: mauer, uhr: true, ...turm });
    kremlturm(c, 300, y - 14, 236, { farbe: mauer, ...turm, stern: false });
}

export default {
    id: 'platz',
    plakat: { szene: 'name', t: 5 },
    szenen: {
        name(c, t) {                                 // Sommerabend: langsam auf die Kathedrale zu, Schwalben
            himmel(c, '#3f5f93', '#f3b27c', 520); schein(c, 210, 400, 420, '#ffb060', 0.55); wolken(c, t, { y: 150, farbe: '#ffd9b0', alpha: 0.42, n: 5, tempo: 5 });
            kamera(c, { x: lerp(513, 560, weich(0, 16, t)), y: lerp(288, 258, weich(0, 16, t)), zoom: lerp(1.01, 1.16, weich(0, 16, t)) }, (k) => {
                k.drawImage(ebene('platz-sommer', (e) => {
                    huegel(e, 440, 26, 8, '#8a6a7a'); zinnenmauer(e, -40, 360, 436, 74, '#8f4436'); kremlturm(e, 128, 446, 344, { farbe: '#9c4836', stern: false, uhr: true });
                    pflaster(e, 440, '#8d7468'); basilius(e, 610, 452, 408, 1);
                    [[455, 450, 16], [780, 450, 16]].forEach(([x, y, r]) => { for (let i = 0; i < 7; i++) kreis(e, x + i * 11 - 33, y - 8 - (i % 3) * 4, r * 0.8, i % 2 ? '#4f7a4a' : '#3f6a42'); });
                }), 0, 0);
                const z = zufall(5);
                for (let i = 0; i < 9; i++) { const x = ((z(0, 1200) + t * z(40, 70)) % 1200) - 80, y = z(60, 230) + Math.sin(t * 1.4 + i) * 16, f = Math.sin(t * 9 + i) * 4; linie(k, [[x - 9, y - f], [x, y], [x + 9, y - f]], '#2a2036', 2); }
                [[330, 470, 62, '#b55a6a', true, 1.4], [372, 474, 66, '#39567a', false, 1.4], [880, 480, 64, '#5a4a66', false, -1.1]].forEach(([x, y, h, f, frau, v]) => figur(k, x + t * v * 5, y, h, { farbe: f, frau, gewand: frau ? 'kleid' : 'anzug', blick: v < 0 ? -1 : 1, gang: t * 4 }));
            });
            vignette(c, 0.35, '#2a1020');
        },
        holz(c, t) {                                 // Januar 1924: Schnee, Feuer, lange Schlange
            c.drawImage(ebene('platz-winter', (e) => {
                himmel(e, '#59687a', '#b9c0c6', 460); kulisse(e, { mauer: '#6d4a48', turm: { stern: false, dach: '#4a5a5c' } });
                e.fillStyle = 'rgba(190,198,206,.42)'; e.fillRect(0, 0, B, 440);
                [60, 420, 700, 790].forEach((x, i) => tanne(e, x, 440, 120 + i * 8, '#3f5458', true));
                e.fillStyle = verlauf(e, 0, 430, 0, H, [[0, '#dfe5e9'], [1, '#a9b5bf']]); e.fillRect(0, 430, B, H - 430);
            }), 0, 0);
            mausoleum(c, 560, 446, 330, { holz: true });
            c.fillStyle = '#eef3f6'; [[0.5, 0.13], [0.4, 0.23], [0.3, 0.32]].forEach(([w, h]) => { c.beginPath(); c.roundRect(560 - 330 * w, 446 - 330 * h - 5, 660 * w, 7, 3); c.fill(); });
            const z = zufall(31);
            for (let i = 0; i < 17; i++) { const p = ((i + t * 0.14) % 17) / 17, x = lerp(-30, 520, p), y = 500 - p * 46; figur(c, x, y, lerp(112, 66, p), { gewand: 'mantel', farbe: misch('#2f3238', '#5c5048', z()), kopf: z() < 0.4 ? 'tuch' : 'pelz', kopfFarbe: misch('#3a2f2a', '#6d5a50', z()), gang: t * 1.8 + i }); }
            schein(c, 800, 470, 150, '#ff9a3c', 0.4 + 0.08 * Math.sin(t * 9)); vieleck(c, [[782, 478], [818, 478], [812, 498], [788, 498]], '#3a2f2a'); [0, 1, 2].forEach(i => kreis(c, 792 + i * 8, 474 - Math.abs(Math.sin(t * 7 + i)) * 12, 7, i === 1 ? '#ffd65a' : '#f5842a', 12));
            figur(c, 760, 500, 84, { gewand: 'mantel', farbe: '#3a3f46', kopf: 'budjonowka', arme: 'vor' }); figur(c, 846, 502, 84, { gewand: 'mantel', farbe: '#443a34', kopf: 'pelz', arme: 'vor', blick: -1 });
            schnee(c, t, { n: 170, wind: 26 }); vignette(c, 0.45, '#1c2430');
        },
        stein(c, t) {                                // 1930: die Stufen setzen sich, Stein für Stein; Kran und Architekt
            c.drawImage(ebene('platz-bau', (e) => {
                himmel(e, '#d9b98a', '#f4e6c8', 470); kulisse(e, { mauer: '#b5674a', turm: { stern: false, dach: '#6f8a76' } });
                e.fillStyle = 'rgba(244,226,190,.35)'; e.fillRect(0, 0, B, 440); pflaster(e, 418, '#a8947a');
                [[90, 448], [190, 456], [800, 452]].forEach(([x, y], j) => [0, 1, 2].forEach(i => { e.fillStyle = i % 2 ? '#7a2b24' : '#93382e'; e.fillRect(x + (i % 2) * 34, y - 18 - (i > 1 ? 19 : 0), 44, 17); }));
            }), 0, 0);
            const bau = weich(0.2, 8.5, t);
            mausoleum(c, 540, 452, 470, { bau: 0.12 + 0.88 * bau, t });
            const a = Math.sin(t * 0.5) * 46, kx = 770 + a, seil = 120 + Math.sin(t * 0.9) * 40;      // Holzkran
            linie(c, [[860, 452], [860, 120]], '#6a4a2c', 13); linie(c, [[860, 250], [760, 452]], '#6a4a2c', 7); linie(c, [[900, 160], [680, 96]], '#7a5634', 11); linie(c, [[860, 122], [700, 102]], '#3a2c20', 2);
            linie(c, [[kx - 60, 118], [kx - 60, 118 + seil]], '#3a2c20', 2.5); c.fillStyle = '#93382e'; c.fillRect(kx - 92, 118 + seil, 64, 30); linie(c, [[kx - 90, 118 + seil], [kx - 60, 98 + seil], [kx - 30, 118 + seil]], '#3a2c20', 2);
            figur(c, 182, 520, 168, { gewand: 'anzug', farbe: '#4a4238', bart: '#3a2c24', bartKurz: true, kopf: 'schirmmuetze', kopfFarbe: '#5a5044', arme: 'zeigt' });
            figur(c, 252, 516, 150, { gewand: 'hemd', farbe: '#d9c9a4', farbe2: '#6a4a2c', kopf: 'schiebermuetze', armV: [0.2, -0.6], armH: [0.12, -0.6], hand: (q) => { q.fillStyle = '#dfe9f2'; q.fillRect(-0.13, -0.05, 0.22, 0.14); q.strokeStyle = '#2b5fa8'; q.lineWidth = 0.008; q.strokeRect(-0.1, -0.02, 0.1, 0.07); } });
            vignette(c, 0.3, '#4a2a10');
        },
        parad(c, t) {                                // Juni 1945: Regen, Marschblöcke, glänzendes Pflaster
            c.drawImage(ebene('platz-regen', (e) => {
                himmel(e, '#5c6870', '#a9b2b2', 460); kulisse(e, { mauer: '#7a4038', turm: { dach: '#3f5c50' } }); mausoleum(e, 560, 424, 360);
                e.fillStyle = 'rgba(150,162,166,.28)'; e.fillRect(0, 0, B, 430); pflaster(e, 424, '#5f6668');
                for (let i = 0; i < 9; i++) figur(e, 478 + i * 20, 424 - 360 * 0.302, 34, { gewand: 'mantel', farbe: i === 4 ? '#b9b4a2' : '#5c6242', kopf: 'schirmmuetze' });
            }), 0, 0);
            [0, 1].forEach(r => { const y = 452 + r * 62, h = 96 + r * 40, w = 62 + r * 18;
                for (let i = 0; i < 18; i++) { const x = (((i * w + t * (34 + r * 12)) % (18 * w)) + 18 * w) % (18 * w) - 80; if (x > B + 60) continue;
                    figur(c, x, y, h, { gewand: 'uniform', farbe: '#5f6645', farbe2: '#4a3526', hose: '#4a5038', kopf: 'stahlhelm', gang: t * 5.2 + i * 0.02, arme: 'vor' }); }
            });
            const sx = ((t * 34) % 1300) - 120; fahne(c, sx, 290, 92, 56, t, ['#b3231b'], { mast: 130, wind: 0.8 });
            c.globalAlpha = 0.14; c.fillStyle = '#e4ecee'; for (let i = 0; i < 10; i++) c.fillRect((i * 137 + 40) % B, 470 + (i * 29) % 90, 90, 2); c.globalAlpha = 1;
            regen(c, t, { n: 130 }); vignette(c, 0.45, '#10181c');
        },
        flagge(c, t) {                               // Dezemberabend 1991: rote Fahne sinkt, die neue steigt
            c.drawImage(ebene('platz-91', (e) => {
                himmel(e, '#1a2142', '#8a5566', 470); schein(e, 250, 440, 420, '#e0805a', 0.35); kulisse(e, { mauer: '#5c2a2a', turm: { dach: '#27463e', nacht: true } });
                // Senatskuppel mit Fahnenmast
                e.fillStyle = '#b9a98e'; e.fillRect(440, 284, 260, 80); e.beginPath(); e.ellipse(570, 286, 70, 50, 0, Math.PI, 0); e.fillStyle = '#4c7a68'; e.fill(); linie(e, [[570, 244], [570, 64]], '#c9c2b4', 5);
                zinnenmauer(e, 380, 850, 420, 96, '#5c2a2a'); e.fillStyle = '#d7dde6'; e.fillRect(0, 430, B, H - 430); e.fillStyle = verlauf(e, 0, 430, 0, H, [[0, '#8d90a8'], [1, '#3b3f5c']]); e.fillRect(0, 430, B, H - 430);
                [80, 470, 830].forEach(x => tanne(e, x, 440, 110, '#24433f', true)); mausoleum(e, 620, 450, 300, { rot: '#6d2620', dunkel: '#1c1618' });
            }), 0, 0);
            const ab = weich(1, 4.5, t), auf = weich(4.8, 8.5, t);
            c.save(); c.beginPath(); c.rect(0, 0, B, 246); c.clip();
            if (ab < 1) fahne(c, 573, lerp(70, 250, ab), 118, 66, t, ['#c0261d'], { mast: 0, wind: 0.8 });
            if (auf > 0) fahne(c, 573, lerp(250, 70, auf), 118, 66, t, ['#f4f4f2', '#2b4fa0', '#c8281e'], { mast: 0, wind: 0.8 });
            c.restore();
            menge(c, { x1: 40, x2: 420, y: 520, h: 96, n: 7, reihen: 2, saat: 9, t, wippen: 0.004, stil: (i, z) => ({ gewand: 'mantel', farbe: misch('#23263c', '#5a3f4a', z()), kopf: z() < 0.6 ? 'pelz' : 'tuch', kopfFarbe: misch('#2a2430', '#6d4a4a', z()) }) });
            schnee(c, t, { n: 70, wind: 8 }); vignette(c, 0.5, '#070a18');
        },
        heute(c, t) {                                // Vormittag (nur da ist geöffnet): Besucher stehen an, durchgestrichener Fotoapparat
            const z0 = weich(0, 14, t);
            himmel(c, '#4f93cf', '#dcecf0', 470); wolken(c, t, { y: 130, alpha: 0.75, n: 5, tempo: 7 });
            kamera(c, { x: 512, y: lerp(288, 300, z0), zoom: lerp(1, 1.1, z0) }, (k) => {
                k.drawImage(ebene('platz-heute', (e) => {
                    kulisse(e, { mauer: '#a04a34', turm: {} });
                    pflaster(e, 418, '#8f8a88'); [70, 190, 440, 720, 1000].forEach((x, i) => tanne(e, x, 436, 100 + (i % 2) * 14, '#4f8276'));
                    mausoleum(e, 560, 450, 400, {});
                }), 0, 0);
                for (let i = 0; i < 7; i++) { const p = (i / 7 + t * 0.012) % 1; figur(k, lerp(190, 540, p), 500 - p * 44, lerp(104, 62, p), { farbe: ['#b5483a', '#3f6a8f', '#d0a24a', '#4f7a5a', '#8a5a8f', '#c9c2b4', '#3a3f5c'][i], gewand: i % 3 ? 'mantel' : 'anzug', frau: i % 2 === 0, gang: t * 2 + i }); }
            });
            const s = weich(3, 3.8, t);              // Schild: Fotografieren verboten
            if (s > 0) {
                c.save(); c.translate(850, 320); c.scale(s, s); kreis(c, 0, 0, 74, '#f6f2e8'); c.fillStyle = '#23263c'; c.beginPath(); c.roundRect(-38, -22, 76, 50, 8); c.fill(); c.fillRect(-14, -33, 28, 13); kreis(c, 0, 3, 17, '#f6f2e8'); kreis(c, 0, 3, 10, '#23263c');
                c.lineWidth = 11; c.strokeStyle = '#c8281e'; c.beginPath(); c.arc(0, 0, 68, 0, Math.PI * 2); c.stroke(); c.beginPath(); c.moveTo(-48, -48); c.lineTo(48, 48); c.stroke(); c.restore();
            }
            vignette(c, 0.25, '#1a2438');
        },
    },
};
