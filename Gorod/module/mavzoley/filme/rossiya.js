// Film „Russland heute“: klares, modernes Flächendesign, Nachtlichter, ruhige Kamera.
import { B, H, klemm, lerp, weich, rampe, zufall, misch, dunkler, heller, mitAlpha, verlauf, schein, ebene, kamera, vieleck, linie, kreis, rund, schrift,
    schnee, rauch, figur, menge, karte, kartenOrt, korn, vignette, fuenfstern } from './pinsel.js';

const PI2 = Math.PI * 2;
const C = { nacht: '#0b1226', tief: '#121c3a', blau: '#1d2d5c', teal: '#2a8fa0', gold: '#ffb347', weiss: '#f2f0ea', rot: '#e0483a', rosa: '#d86a8a', grau: '#6a7490' };
const lauf = (t, a, b) => weich(a, b, t);

function ueberschrift(c, text, y = 64, farbe = C.weiss) { schrift(c, text, 56, y, 34, farbe, { font: 'Manrope', dick: 800, aus: 'left', sperr: 5 }); }
function mensch(c, x, y, h, o) { figur(c, x, y, h, { silhouette: o.s || '#0a0e1c', gewand: o.g || 'mantel', ...o }); }

export default {
    id: 'rossiya',
    plakat: { szene: 'ukraina', t: 9 },
    szenen: {
        // ---------------------------------------------------------------- die 90er
        devyanostye(c, t) {
            const bg = ebene('ros-90', (e) => {
                e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#3b3f5a'], [0.7, '#9a8a86'], [1, '#d8b48a']]); e.fillRect(0, 0, B, 420);
                const z = zufall(5);
                // graue Plattenbauten in der Ferne
                for (let i = 0; i < 7; i++) { const x = -30 + i * 160, h = 170 + z(0, 80); e.fillStyle = '#4a4e66'; e.fillRect(x, 400 - h, 130, h); for (let r = 0; r < Math.floor(h / 30); r++) for (let j = 0; j < 5; j++) { e.fillStyle = z() < 0.22 ? '#f0c878' : '#3a3e56'; e.fillRect(x + 10 + j * 24, 400 - h + 12 + r * 30, 12, 16); } }
                e.fillStyle = '#8c8a8a'; e.fillRect(0, 400, B, 200); e.fillStyle = verlauf(e, 0, 400, 0, 600, [[0, 'rgba(255,255,255,.15)'], [1, 'rgba(0,0,0,.25)']]); e.fillRect(0, 400, B, 200);
                // Schlammspuren im Schnee
                for (let i = 0; i < 30; i++) { e.fillStyle = 'rgba(70,60,50,.18)'; e.beginPath(); e.ellipse(z(0, B), 440 + z(0, 140), z(30, 120), z(3, 9), 0, 0, PI2); e.fill(); }
            });
            const px = lerp(545, 480, lauf(t, 0, 16));
            kamera(c, { x: px, y: 296, zoom: 1.1 }, (k) => {
                k.drawImage(bg, 0, 0);
                // Kiosk mit leuchtendem Schriftzug (links)
                k.fillStyle = '#2a3552'; k.fillRect(40, 300, 190, 150); k.fillStyle = '#e8d8a8'; k.fillRect(56, 330, 158, 66); k.fillStyle = '#1a2036'; k.fillRect(40, 288, 190, 16);
                schein(k, 135, 366, 150, '#ffd890', 0.5 + 0.05 * Math.sin(t * 9)); schrift(k, 'ТОВАРЫ', 135, 312, 22, '#ffb040', { font: 'Manrope', dick: 800, sperr: 3 });
                for (let i = 0; i < 6; i++) { k.fillStyle = ['#d8483a', '#3a8aa8', '#e8b040', '#8a5aa8'][i % 4]; k.fillRect(66 + i * 24, 346, 16, 30); }
                // Tische aus Brettern auf Kisten, darauf Waren; Verkäufer dahinter
                const waren = [(x, y) => { for (let i = 0; i < 3; i++) { k.fillStyle = ['#8a4a3a', '#2a3a5a', '#4a6a4a'][i]; k.fillRect(x + i * 22, y - 12, 18, 12); } },
                    (x, y) => { for (let i = 0; i < 4; i++) { k.fillStyle = '#9ab8c8'; k.fillRect(x + i * 14, y - 26, 10, 26); k.fillStyle = '#d8483a'; k.fillRect(x + i * 14, y - 26, 10, 5); } },
                    (x, y) => { k.fillStyle = '#4a4a4a'; k.fillRect(x, y - 24, 48, 24); k.fillStyle = '#9a9a9a'; kreis(k, x + 14, y - 12, 7, '#9a9a9a'); kreis(k, x + 36, y - 12, 7, '#9a9a9a'); k.fillStyle = '#c8b050'; k.fillRect(x + 6, y - 22, 36, 4); },
                    (x, y) => { for (let i = 0; i < 5; i++) { k.fillStyle = ['#c8483a', '#3a5a9a', '#e8c058', '#4a8a5a', '#8a4a8a'][i]; k.fillRect(x + i * 11, y - 30 + (i % 2) * 4, 9, 30 - (i % 2) * 4); } }];
                [[300, 0], [470, 1], [640, 2], [810, 3], [960, 1]].forEach(([x, i]) => {
                    mensch(k, x + 40, 440, 190, { g: 'mantel', kopf: i % 2 ? 'pelz' : 'tuch', frau: i % 2 === 0, arme: 'gefaltet', blick: i % 2 ? -1 : 1 });
                    k.fillStyle = '#5a4630'; k.fillRect(x - 6, 424, 100, 8); k.fillStyle = '#3a2e20'; k.fillRect(x, 432, 12, 30); k.fillRect(x + 76, 432, 12, 30);
                    waren[i % 4](x + 6, 424); waren[(i + 1) % 4](x + 52, 424);
                    // Atemwolke
                    for (let b = 0; b < 3; b++) { const u = (t * 0.5 + b / 3 + i * 0.2) % 1; k.globalAlpha = 0.45 * (1 - u); kreis(k, x + 52 + u * 24, 340 - u * 26, 5 + u * 9, '#ffffff'); } k.globalAlpha = 1;
                });
                // Passanten
                [[0, 0.9], [1, 1.0], [2, 0.95]].forEach(([i, s]) => { const x = ((t * (26 + i * 8) + i * 520) % 1500) - 200; mensch(k, x, 500, 230 * s, { g: i % 2 ? 'mantel' : 'anzug', kopf: i === 1 ? 'schiebermuetze' : 'pelz', gang: t * 5 + i, blick: 1, arme: 'unten' }); });
                // Laternenlicht
                [[420, 0], [880, 1]].forEach(([x, i]) => { linie(k, [[x, 440], [x, 250]], '#1a2036', 5); kreis(k, x, 248, 9, '#ffe0a0'); schein(k, x, 260, 170, '#ffd890', 0.35 + 0.1 * Math.sin(t * 7 + i * 2)); });
            });
            schnee(c, t, { n: 110, saat: 5, wind: 20, farbe: '#ffffff', gr: 1.1 });
            ueberschrift(c, '1990-е'); vignette(c, 0.35, '#080a18'); korn(c, t, 0.03);
        },

        // ---------------------------------------------------------------- Putin, Wachstum, weniger Freiheit
        putin(c, t) {
            // Welt 1900 Punkte breit: Hochhausviertel links, Fernsehturm rechts
            const WEL = 1900;
            const bg = ebene('ros-skyline', (e) => {
                e.fillStyle = verlauf(e, 0, 0, 0, 440, [[0, '#0e1630'], [0.6, '#33406e'], [1, '#e08a60']]); e.fillRect(0, 0, WEL, 440);
                const z = zufall(11); e.fillStyle = '#fff'; for (let i = 0; i < 90; i++) { e.globalAlpha = z(0.2, 0.7); e.fillRect(z(0, WEL), z(0, 200), 1.6, 1.6); } e.globalAlpha = 1;
                // Fluss und Ufer
                e.fillStyle = verlauf(e, 0, 440, 0, 576, [[0, '#2a3a68'], [1, '#101a38']]); e.fillRect(0, 440, WEL, 140);
                // Türme
                const turm = (x, b, h, f1, f2, spitze) => {
                    e.fillStyle = verlauf(e, x, 0, x + b, 0, [[0, f1], [1, f2]]); e.fillRect(x, 440 - h, b, h); if (spitze) { vieleck(e, [[x, 440 - h], [x + b, 440 - h], [x + b / 2, 440 - h - spitze]], f2); }
                    for (let r = 0; r < Math.floor(h / 16); r++) for (let j = 0; j < Math.floor(b / 11); j++) { if (z() < 0.55) { e.fillStyle = z() < 0.7 ? '#ffd890' : '#bfe4ee'; e.globalAlpha = z(0.5, 1); e.fillRect(x + 3 + j * 11, 440 - h + 6 + r * 16, 6, 8); } } e.globalAlpha = 1;
                };
                [[30, 70, 160], [110, 60, 230], [180, 90, 340, 90], [280, 70, 200], [360, 80, 280, 40], [450, 60, 170], [520, 100, 300, 70], [630, 70, 210], [710, 90, 260], [810, 60, 180], [880, 80, 240, 30]].forEach(([x, b, h, sp], i) => turm(x, b, h, ['#2a4a7a', '#26566e', '#3a4a8a'][i % 3], ['#1a2e52', '#143444', '#222c58'][i % 3], sp || 0));
                // niedrigere Wohnblöcke und Bäume zwischen Hochhäusern und Fernsehturm
                for (let x = 960; x < WEL; x += 92) { if (x > 1500 && x < 1620) continue; const h = 70 + z(0, 70); turm(x, 78, h, '#232c58', '#1a2248', 0); }
                for (let x = 940; x < WEL; x += 26) { e.fillStyle = z() < 0.5 ? '#0d1a30' : '#101e38'; e.beginPath(); e.ellipse(x, 436, 22, 14 + z(0, 8), 0, Math.PI, 0); e.fill(); }
                // Fernsehturm
                const tx = 1560; e.fillStyle = '#e8e4da'; e.beginPath(); e.moveTo(tx - 22, 440); e.lineTo(tx - 7, 140); e.lineTo(tx + 7, 140); e.lineTo(tx + 22, 440); e.fill();
                e.fillStyle = '#d8d4ca'; e.beginPath(); e.moveTo(tx - 7, 140); e.lineTo(tx - 3, 14); e.lineTo(tx + 3, 14); e.lineTo(tx + 7, 140); e.fill();
                for (let i = 0; i < 5; i++) { e.fillStyle = i % 2 ? '#d8483a' : '#f4f2ea'; e.fillRect(tx - 3, 14 + i * 12, 6, 12); }
                e.fillStyle = '#c8c4ba'; e.beginPath(); e.moveTo(tx - 44, 260); e.lineTo(tx + 44, 260); e.lineTo(tx + 30, 300); e.lineTo(tx - 30, 300); e.fill(); e.fillStyle = '#2a3a68'; e.fillRect(tx - 36, 268, 72, 16);
            }, WEL, H);
            const pan = lauf(t, 5.5, 14), cx = lerp(512, 1290, pan), zoom = 1.0;
            kamera(c, { x: cx, y: 288, zoom }, (k) => {
                k.drawImage(bg, 0, 0);
                // Spiegelungen im Fluss
                const zz = zufall(4); for (let i = 0; i < 40; i++) { k.fillStyle = mitAlpha(['#ffd890', '#bfe4ee'][i % 2], 0.25); k.fillRect(zz(0, 1000), 450 + zz(0, 110), 3, zz(6, 20) * (1 + Math.sin(t * 2 + i) * 0.2)); }
                // Lichtspuren der Autos auf der Uferstraße
                for (let i = 0; i < 6; i++) { const x = ((t * (70 + i * 10) + i * 250) % 1300) - 100; k.fillStyle = mitAlpha(i % 2 ? '#ffe9b0' : '#ff6a5a', 0.9); k.fillRect(x, 436 + (i % 3) * 3, 22, 3); k.fillStyle = mitAlpha(i % 2 ? '#ffe9b0' : '#ff6a5a', 0.25); k.fillRect(x - 60 * (i % 2 ? -1 : 1), 437 + (i % 3) * 3, 60, 1.5); }
                // Lichter am Fernsehturm: gehen nach und nach aus
                for (let i = 0; i < 14; i++) { const an = t < 8.5 + i * 0.35; if (an) { const y = 330 + i * 8; k.globalAlpha = 0.9; kreis(k, 1560 + (i % 2 ? 10 : -10), y, 2.2, '#ffd890'); k.globalAlpha = 1; } }
                for (let i = 0; i < 9; i++) { const an = t < 9 + i * 0.4; if (an) { kreis(k, 1560 - 28 + i * 7, 276, 2.6, '#ffd890'); } }
                const auf = 1 - weich(8.5, 13, t); schein(k, 1560, 280, 130, '#ffd890', 0.3 * auf + 0.05);
            });
            // Wachstumskurve im Bild
            const kv = lauf(t, 0.4, 5), ab = 1 - weich(6, 8, t);
            if (ab > 0) {
                c.save(); c.globalAlpha = ab; const pts = [[60, 400], [150, 372], [260, 378], [370, 330], [470, 300], [580, 280], [690, 214], [800, 176], [900, 120]];
                const n = kv * (pts.length - 1), seg = pts.slice(0, Math.floor(n) + 1); if (Math.floor(n) < pts.length - 1) { const a = pts[Math.floor(n)], b2 = pts[Math.floor(n) + 1], u = n % 1; seg.push([lerp(a[0], b2[0], u), lerp(a[1], b2[1], u)]); }
                if (seg.length > 1) { linie(c, seg, mitAlpha(C.gold, 0.3), 16); linie(c, seg, C.gold, 5); const p = seg[seg.length - 1]; kreis(c, p[0], p[1], 9, '#fff2d0'); schein(c, p[0], p[1], 50, C.gold, 0.8); }
                c.restore();
            }
            ueberschrift(c, 'С 2000 ГОДА');
            vignette(c, 0.3, '#050818'); korn(c, t, 0.025);
        },

        // ---------------------------------------------------------------- Krim 2014, Überfall 2022
        ukraina(c, t) {
            const A = { w: 20, o: 52, n: 53, s: 43 }, ort = kartenOrt(A);
            const bg = ebene('ros-karte', (e) => {
                karte(e, { ...A, land: '#25304f', meer: '#0e1730', rand: '#3a4a78', fluss: '#2a3c68', strich: 2 });
                e.fillStyle = 'rgba(8,12,30,.35)'; e.fillRect(0, 0, B, H);
            });
            const poly = (c2, pts, f, s, bw = 2) => vieleck(c2, pts.map(([a, b]) => ort(a, b)), f, s, bw);
            const UKR = [[22.15, 48.4], [22.9, 47.95], [24.3, 47.9], [26.0, 48.2], [26.6, 48.25], [28.2, 48.2], [28.9, 46.5], [29.6, 45.4], [29.7, 45.2], [30.8, 46.45], [31.5, 46.6], [32.4, 46.45], [33.5, 46.1], [34.9, 46.1], [35.2, 46.4], [36.2, 46.7], [37.5, 47.1], [38.2, 47.1], [39.2, 47.3], [39.9, 47.9], [40.1, 48.6], [39.7, 49.5], [38.0, 49.9], [36.5, 50.3], [35.3, 51.1], [34.4, 51.7], [33.5, 52.3], [31.8, 52.1], [30.5, 51.35], [29.2, 51.4], [27.7, 51.6], [26.0, 51.9], [24.1, 51.8], [23.6, 51.5], [24.0, 50.5], [23.5, 49.9], [22.6, 49.1]];
            const KRIM = [[33.55, 46.05], [34.6, 46.05], [35.3, 45.4], [36.6, 45.35], [36.5, 45.05], [35.4, 45.0], [34.4, 44.7], [33.9, 44.4], [33.5, 44.55], [33.4, 45.2], [32.5, 45.35], [33.0, 45.7]];
            c.drawImage(bg, 0, 0);
            const phase2 = lauf(t, 5.3, 7), puls = 0.5 + 0.5 * Math.sin(t * 4);
            // Ukraine: zarter Umriss, blau gefüllt
            c.save(); c.globalAlpha = 0.9; poly(c, UKR, 'rgba(60,110,190,.35)', '#7fb0ee', 2.5); poly(c, UKR, null, mitAlpha('#ffd84a', 0.55), 1); c.restore();
            // Krim leuchtet auf (2014)
            const kr = lauf(t, 0.6, 2); c.save(); c.globalAlpha = kr; poly(c, KRIM, mitAlpha(C.rot, 0.5 + 0.2 * puls), '#ff8a7a', 3); c.restore();
            const [kx, ky] = ort(34.2, 45.4); if (kr > 0) { c.strokeStyle = mitAlpha('#ff8a7a', 0.7 * (1 - (t * 0.6 % 1))); c.lineWidth = 3; c.beginPath(); c.arc(kx, ky, 20 + (t * 0.6 % 1) * 90, 0, PI2); c.stroke(); schrift(c, 'Крым', kx, ky + 58, 26, C.weiss, { font: 'Manrope', dick: 800, sperr: 2 }); }
            // Pfeile 2022
            const pf = [[[30.0, 52.4], [30.5, 50.6]], [[37.6, 52.2], [36.3, 50.1]], [[42.5, 49.0], [37.7, 47.2]], [[34.6, 45.9], [32.7, 46.6]], [[41.0, 51.0], [37.0, 49.9]]];
            pf.forEach(([a, b2], i) => {
                const u = lauf(t, 5.6 + i * 0.25, 9 + i * 0.25); if (u <= 0) return;
                const [x0, y0] = ort(...a), [x1, y1] = ort(...b2), px = lerp(x0, x1, u), py = lerp(y0, y1, u), ang = Math.atan2(y1 - y0, x1 - x0);
                linie(c, [[x0, y0], [px, py]], mitAlpha(C.rot, 0.35), 18); linie(c, [[x0, y0], [px, py]], C.rot, 6);
                c.save(); c.translate(px, py); c.rotate(ang); vieleck(c, [[18, 0], [-6, -17], [-6, 17]], '#ff6a56'); c.restore();
            });
            // Städte
            [[30.5, 50.45], [36.25, 50.0], [37.55, 47.1], [32.6, 46.6], [24.0, 49.84], [30.7, 46.5]].forEach(([la, br], i) => { const [x, y] = ort(la, br); kreis(c, x, y, 5, '#fff2d0'); if (phase2 > 0 && i < 4) { c.strokeStyle = mitAlpha('#ff8a7a', 0.8 * (1 - ((t * 0.8 + i * 0.3) % 1))); c.lineWidth = 2.5; c.beginPath(); c.arc(x, y, 8 + ((t * 0.8 + i * 0.3) % 1) * 36, 0, PI2); c.stroke(); } });
            // Jahreszahlen
            const a1 = 1 - phase2; c.globalAlpha = a1; schrift(c, '2014', 980, 70, 52, C.weiss, { font: '"Playfair Display"', dick: 800, sperr: 6, aus: 'right' }); c.globalAlpha = phase2;
            schrift(c, '24.02.2022', 980, 70, 52, C.weiss, { font: '"Playfair Display"', dick: 800, sperr: 6, aus: 'right' }); c.globalAlpha = 1;
            vignette(c, 0.4, '#04060f'); korn(c, t, 0.025);
        },

        // ---------------------------------------------------------------- Flucht
        flucht(c, t) {
            const bg = ebene('ros-flucht', (e) => {
                e.fillStyle = verlauf(e, 0, 0, 0, 440, [[0, '#080e22'], [0.7, '#1c2850'], [1, '#6a4a5a']]); e.fillRect(0, 0, B, 440);
                const z = zufall(8); e.fillStyle = '#fff'; for (let i = 0; i < 80; i++) { e.globalAlpha = z(0.2, 0.8); e.fillRect(z(0, B), z(0, 220), 1.5, 1.5); } e.globalAlpha = 1;
                // zerstörte Häuser als Silhouetten, ein Fenster brennt
                let x = -20; while (x < B) { const b = 80 + z(0, 70), h = 120 + z(0, 140); e.fillStyle = '#0e1630'; e.beginPath(); e.moveTo(x, 440); e.lineTo(x, 440 - h); for (let s = 0; s <= b; s += 14) e.lineTo(x + s, 440 - h - z(0, 30) * (s > b * 0.4 ? 1.4 : 0.3)); e.lineTo(x + b, 440); e.fill();
                    for (let r = 0; r < Math.floor(h / 30); r++) for (let j = 0; j < Math.floor(b / 24); j++) { if (z() < 0.7) { e.fillStyle = '#17204a'; e.fillRect(x + 8 + j * 22, 440 - h + 14 + r * 30, 10, 16); } } x += b + 4; }
                e.fillStyle = '#10142a'; e.fillRect(0, 440, B, 140); e.fillStyle = verlauf(e, 0, 440, 0, 576, [[0, 'rgba(255,170,120,.2)'], [1, 'rgba(0,0,0,.4)']]); e.fillRect(0, 440, B, 140);
                e.fillStyle = '#2a3258'; e.beginPath(); e.moveTo(0, 520); e.lineTo(B, 478); e.lineTo(B, 552); e.lineTo(0, 576); e.fill();
            });
            const cam = lerp(545, 480, lauf(t, 0, 18));
            kamera(c, { x: cam, y: 296, zoom: 1.1 }, (k) => {
                k.drawImage(bg, 0, 0);
                // Brand am Horizont
                [[200, 440], [760, 440]].forEach(([x, y], i) => { schein(k, x, y - 10, 200, '#ff8a3a', 0.45 + 0.08 * Math.sin(t * 3 + i)); rauch(k, x, y - 10, t + i, { farbe: '#1a2040', hoehe: 280, breite: 24, wind: 70, alpha: 0.5, n: 20, saat: i + 3 }); });
                // ein Fenster leuchtet
                k.fillStyle = '#ffd890'; k.fillRect(540, 330, 12, 16); schein(k, 546, 338, 60, '#ffd890', 0.5);
                // Bus mit Licht, wartet rechts
                k.fillStyle = '#e8e4da'; k.fillRect(880, 440, 220, 74); k.fillStyle = '#c8c4ba'; k.fillRect(880, 440, 220, 8); for (let i = 0; i < 6; i++) { k.fillStyle = '#ffe0a0'; k.fillRect(892 + i * 34, 456, 24, 24); }
                kreis(k, 920, 516, 14, '#0a0e1c'); kreis(k, 1060, 516, 14, '#0a0e1c'); schein(k, 1104, 480, 160, '#fff0c0', 0.5);
                // Menschen mit Koffern, auf der Straße von links nach rechts
                const gang = t * 3.2;
                [[0, 120, 1.0, 'tasche'], [1, 245, 0.8, 'kind'], [2, 340, 1.0, 'koffer'], [3, 520, 0.95, 'koffer'], [4, 660, 1.0, 'rucksack'], [5, 800, 0.85, 'kind']].forEach(([i, x0, s, was]) => {
                    const x = x0 + (t * 14) % 1400 - 200 + i * 0 + 0, y = 510 - i * 0 + (i % 2) * 14 - (x0 > 500 ? 6 : 0);
                    const hh = (was === 'kind' ? 118 : 230) * s;
                    mensch(k, x, y, hh, { g: was === 'kind' ? 'hemd' : 'mantel', gang: gang + i * 1.3, blick: 1, arme: was === 'kind' ? 'zeigt' : 'unten', armV: was === 'kind' ? [0.34, -0.5] : undefined, kopf: i % 2 ? 'pelz' : 'tuch', frau: i % 2 === 0, hand: (was === 'koffer' || was === 'tasche') ? (cc) => { cc.fillStyle = '#0a0e1c'; cc.fillRect(-0.09, 0.0, 0.2, 0.27); } : null });
                });
            });
            schnee(c, t, { n: 90, saat: 3, wind: 16, farbe: '#dfe8ff', gr: 1.1 });
            vignette(c, 0.5, '#02040c'); korn(c, t, 0.03);
        },

        // ---------------------------------------------------------------- Weggehen, Protest
        wegzug(c, t) {
            const A = t < 5.8;
            if (A) {
                const bg = ebene('ros-halle', (e) => {
                    e.fillStyle = verlauf(e, 0, 0, 0, 440, [[0, '#101a38'], [1, '#2a3a6a']]); e.fillRect(0, 0, B, 440);
                    // große Fensterfront mit Flugzeug
                    e.fillStyle = '#1a2850'; e.fillRect(80, 90, 864, 250); e.fillStyle = '#243a72'; e.fillRect(80, 220, 864, 120);
                    vieleck(e, [[600, 280], [820, 270], [840, 262], [830, 258], [640, 262]], '#e8e4da'); vieleck(e, [[700, 265], [740, 235], [760, 235], [750, 268]], '#d0ccc2');
                    e.strokeStyle = '#0e1630'; e.lineWidth = 6; for (let i = 0; i < 7; i++) { e.beginPath(); e.moveTo(80 + i * 144, 90); e.lineTo(80 + i * 144, 340); e.stroke(); }
                    // Anzeigetafel
                    e.fillStyle = '#0a0e1c'; e.fillRect(300, 14, 424, 62); e.fillStyle = '#e8b040';
                    ['Тбилиси', 'Ереван', 'Стамбул'].forEach((s, i) => schrift(e, s, 330 + i * 130, 46, 22, '#ffc850', { font: 'Manrope', dick: 700, aus: 'left' }));
                    e.fillStyle = verlauf(e, 0, 340, 0, 576, [[0, '#3a4a78'], [1, '#161e3c']]); e.fillRect(0, 340, B, 240);
                    for (let i = 0; i < 12; i++) { e.fillStyle = 'rgba(255,255,255,.05)'; e.fillRect(0, 360 + i * 22, B, 2); }
                });
                c.drawImage(bg, 0, 0);
                // Reisende ziehen Koffer nach rechts
                for (let i = 0; i < 6; i++) {
                    const x = ((t * (46 + (i % 3) * 14) + i * 230) % 1400) - 200, s = 1 - (i % 3) * 0.08;
                    mensch(c, x, 456 + (i % 3) * 6, 250 * s, { g: i % 2 ? 'mantel' : 'anzug', gang: t * 4 + i * 1.3, blick: 1, arme: 'unten', kopf: i % 3 === 0 ? 'schiebermuetze' : null, frau: i % 2 === 0, hand: (cc) => { cc.fillStyle = '#0a0e1c'; cc.fillRect(0.0, 0.1, 0.18, 0.24); cc.fillRect(0.14, 0.04, 0.012, 0.16); } });
                }
            } else {
                const bg = ebene('ros-nacht-platz', (e) => {
                    e.fillStyle = verlauf(e, 0, 0, 0, 440, [[0, '#070c1e'], [1, '#26305c']]); e.fillRect(0, 0, B, 440);
                    const z = zufall(3); e.fillStyle = '#fff'; for (let i = 0; i < 60; i++) { e.globalAlpha = z(0.2, 0.7); e.fillRect(z(0, B), z(0, 200), 1.5, 1.5); } e.globalAlpha = 1;
                    e.fillStyle = '#0e1630'; e.fillRect(0, 300, 380, 140); e.fillRect(700, 280, 324, 160);
                    for (let i = 0; i < 18; i++) { e.fillStyle = z() < 0.4 ? '#ffd890' : '#18204a'; e.fillRect(20 + i * 20, 330 + (i % 3) * 30, 9, 14); }
                    e.fillStyle = '#d8d4ca'; e.fillRect(500, 340, 24, 100); // Laterne ersatz
                    e.fillStyle = '#1a2246'; e.fillRect(0, 440, B, 140); e.fillStyle = 'rgba(255,255,255,.06)'; for (let i = 0; i < 10; i++) e.fillRect(0, 450 + i * 14, B, 1);
                });
                c.drawImage(bg, 0, 0);
                linie(c, [[512, 440], [512, 220]], '#242c52', 6); kreis(c, 512, 214, 10, '#ffe9b0'); schein(c, 512, 224, 220, '#ffe0a0', 0.45);
                // Einzelne Person mit weißem Blatt
                const lt = t - 5.8;
                mensch(c, 470, 470, 270, { g: 'mantel', arme: 'vor', armV: [0.33, -0.86], blick: 1, kopf: null, haar: '#0a0e1c', hand: (cc) => { cc.fillStyle = '#f4f2ea'; cc.fillRect(-0.02, -0.18, 0.2, 0.26); cc.fillStyle = 'rgba(0,0,0,.08)'; cc.fillRect(-0.02, -0.18, 0.2, 0.012); } });
                // zwei Polizisten nähern sich von rechts, im Gegenlicht
                [0, 1].forEach((i) => { const x = lerp(1150 + i * 140, 660 + i * 60, lauf(lt, 0.5, 6)); mensch(c, x, 470 + i * 6, 280, { g: 'uniform', kopf: 'schirmmuetze', gang: t * 3 + i, blick: -1, arme: 'unten' }); });
                // Lichtkegel des Transporters rechts
                c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,240,200,.12)'; c.beginPath(); c.moveTo(1024, 330); c.lineTo(440, 440); c.lineTo(440, 520); c.lineTo(1024, 430); c.fill(); c.restore();
            }
            vignette(c, 0.4, '#04060f'); korn(c, t, 0.025);
        },

        // ---------------------------------------------------------------- Sprache, Bücher, Menschen
        most(c, t) {
            const bg = ebene('ros-most', (e) => {
                e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, '#0b1230'], [0.7, '#2a2a5a'], [1, '#6a4a6a']]); e.fillRect(0, 0, B, H);
                const z = zufall(13); e.fillStyle = '#fff'; for (let i = 0; i < 100; i++) { e.globalAlpha = z(0.2, 0.9); e.fillRect(z(0, B), z(0, 300), 1.6, 1.6); } e.globalAlpha = 1;
                // zwei Wohnhäuser links und rechts, Fenster leuchten
                const haus = (x, b, h, f) => { e.fillStyle = f; e.fillRect(x, 576 - h, b, h); for (let r = 0; r < Math.floor(h / 40); r++) for (let j = 0; j < Math.floor(b / 34); j++) { e.fillStyle = z() < 0.45 ? '#ffd890' : '#161e44'; e.fillRect(x + 12 + j * 34, 576 - h + 16 + r * 40, 18, 24); } };
                haus(20, 230, 380, '#10183a'); haus(774, 230, 400, '#10183a'); haus(270, 120, 230, '#0c1230'); haus(634, 120, 250, '#0c1230');
                // Skyline unten in der Mitte
                for (let i = 0; i < 12; i++) { const x = 390 + i * 20, h = 60 + z(0, 80); e.fillStyle = '#0a1028'; e.fillRect(x, 576 - h, 18, h); }
            });
            c.drawImage(bg, 0, 0);
            // zwei besondere Fenster, an denen Menschen lesen
            [[96, 252, 1], [850, 232, -1]].forEach(([x, y, s]) => {
                c.fillStyle = '#ffe3a0'; c.fillRect(x - 4, y - 4, 46, 50); schein(c, x + 20, y + 20, 110, '#ffd890', 0.6 + 0.05 * Math.sin(t * 4 + x));
                mensch(c, x + 20, y + 52, 70, { g: 'hemd', blick: s, arme: 'vor', s: '#2a1e3a' });
                c.fillStyle = '#10183a'; c.fillRect(x - 6, y + 44, 50, 6);
            });
            // Wörter wie Laternen steigen auf, ziehen als Bögen von Fenster zu Fenster
            const woerter = ['друг', 'книга', 'мир', 'дом', 'песня', 'слово', 'язык', 'город', 'чай', 'весна'];
            const bahn = [0, 4, 1, 5, 2, 6, 3, 7];
            for (let i = 0; i < 8; i++) {
                const u = ((t * 0.07 + i / 8) % 1);
                const x = lerp(120, 870, u), y = lerp(280, 250, u) - Math.sin(u * Math.PI) * (50 + bahn[i] * 28);
                const al = Math.sin(u * Math.PI);
                c.globalAlpha = al; schein(c, x, y, 70, i % 2 ? '#ffb347' : '#7fd0e8', 0.5);
                schrift(c, woerter[i], x, y, 26, i % 2 ? '#ffe3b0' : '#d6f2fb', { font: '"Playfair Display"', dick: 700, sperr: 1 }); c.globalAlpha = 1;
            }
            // Lichtbogen als Brücke
            c.strokeStyle = mitAlpha('#ffd890', 0.22); c.lineWidth = 3; c.setLineDash([2, 10]); c.beginPath(); c.moveTo(140, 280); c.quadraticCurveTo(512, 40, 870, 262); c.stroke(); c.setLineDash([]);
            vignette(c, 0.35, '#04060f'); korn(c, t, 0.025);
        },
    },
};
