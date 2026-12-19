// Film „Der Krieg 1941–1945“: schwarz-weiße Wochenschau, im letzten Bild kehrt die Farbe zurück.
import { B, H, klemm, lerp, weich, rampe, zufall, misch, dunkler, heller, mitAlpha, verlauf, schein, ebene, kamera, vieleck, linie, kreis, schrift,
    himmel, huegel, schnee, rauch, feuer, tanne, fahne, figur, menge, karte, kartenOrt, vignette, wochenschau, fuenfstern, zinnenmauer } from './pinsel.js';

const PI2 = Math.PI * 2;
const G = (v) => { const h = Math.round(klemm(v) * 255).toString(16).padStart(2, '0'); return '#' + h + h + h; };

function flieger(c, x, y, s, farbe = G(0.06), blick = 1) {      // Bomber von der Seite, Nase nach +x
    c.save(); c.translate(x, y); c.scale(s * blick, s);
    vieleck(c, [[-6, 0], [10, -1], [26, -27], [16, -28]], farbe); vieleck(c, [[-6, 1], [10, 2], [22, 27], [12, 27]], farbe);
    c.fillStyle = farbe; c.beginPath(); c.ellipse(0, 0, 38, 6.5, 0, 0, PI2); c.fill();
    vieleck(c, [[-32, -1], [-42, -17], [-35, -17], [-24, -3]], farbe);
    [-12, 12].forEach(d => { c.beginPath(); c.ellipse(d, d < 0 ? -10 : 12, 7, 3.5, 0, 0, PI2); c.fill(); });
    c.globalAlpha = 0.35; c.beginPath(); c.ellipse(38, 0, 3, 11, 0, 0, PI2); c.fill(); c.globalAlpha = 1;
    c.restore();
}

function haus(c, x, y, b, h, farbe, fenster, saat = 1) {      // Mietshaus mit Fensterreihen; fenster(i, j) → Farbe oder null
    c.fillStyle = farbe; c.fillRect(x, y - h, b, h);
    c.fillStyle = dunkler(farbe, 0.25); c.fillRect(x, y - h, b, h * 0.03);
    const nx = Math.max(2, Math.floor(b / 34)), ny = Math.floor(h / 40);
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
        const f = fenster(i, j), fx = x + 8 + i * (b - 16) / nx, fy = y - h + 18 + j * 40;
        c.fillStyle = f || dunkler(farbe, 0.45); c.fillRect(fx, fy, (b - 16) / nx - 10, 24);
    }
}

export default {
    id: 'voyna1941',
    plakat: { szene: 'ueberfall', t: 5 },
    szenen: {
        // ---------------------------------------------------------------- 1939: der Pakt
        pakt(c, t) {
            c.fillStyle = G(0.1); c.fillRect(0, 0, B, H);
            const bg = ebene('v41-pakt', (e) => {
                e.fillStyle = verlauf(e, 0, 0, 0, 440, [[0, G(0.14)], [1, G(0.27)]]); e.fillRect(0, 0, B, 440);
                e.fillStyle = G(0.1); e.fillRect(0, 410, B, 40);                                  // Sockel
                // hohes Fenster mit Lichtstreifen
                e.fillStyle = G(0.62); e.fillRect(60, 40, 150, 330); e.fillStyle = G(0.2); e.fillRect(133, 40, 6, 330); e.fillRect(60, 160, 150, 6);
                e.fillStyle = mitAlpha('#ffffff', 0.07); e.beginPath(); e.moveTo(60, 370); e.lineTo(210, 370); e.lineTo(560, 470); e.lineTo(180, 470); e.fill();
                // Vorhang
                [[40, 0.12], [196, 0.12]].forEach(([x]) => { e.fillStyle = G(0.09); e.fillRect(x, 20, 34, 360); e.fillStyle = G(0.15); e.fillRect(x + 8, 20, 4, 360); });
                // Karte an der Wand
                e.fillStyle = G(0.12); e.fillRect(612, 62, 336, 196);
                const kk = document.createElement('canvas'); kk.width = B; kk.height = H; karte(kk.getContext('2d'), { w: 6, o: 46, n: 60, s: 47.5, land: G(0.74), meer: G(0.45), rand: G(0.3), fluss: G(0.5), strich: 3 });
                e.drawImage(kk, 620, 70, 320, 180); e.strokeStyle = G(0.05); e.lineWidth = 3; e.strokeRect(620, 70, 320, 180);
            });
            const ort = kartenOrt({ w: 6, o: 46, n: 60, s: 47.5 });
            const f = weich(0, 13, t);
            kamera(c, { x: lerp(480, 640, weich(5, 12, t)), y: lerp(250, 205, weich(5, 12, t)), zoom: lerp(1.0, 1.18, f) }, (k) => {
                k.drawImage(bg, 0, 0);
                // Linie auf der Karte: Nord → Süd, wächst
                const pts = [[23.5, 56], [23.2, 54], [23, 52.3], [22.7, 50.5], [22.4, 48.5]].map(([a, b]) => { const [x, y] = ort(a, b); return [620 + x * 0.3125, 70 + y * 0.3125]; });
                const n = weich(5.5, 9, t) * (pts.length - 1), part = pts.slice(0, Math.floor(n) + 1);
                if (n % 1 > 0 && Math.floor(n) < pts.length - 1) { const a = pts[Math.floor(n)], b2 = pts[Math.floor(n) + 1], u = n % 1; part.push([lerp(a[0], b2[0], u), lerp(a[1], b2[1], u)]); }
                if (part.length > 1) linie(k, part, G(0.04), 5);
                // Männer als schlichte Silhouetten, im Gegenlicht
                figur(k, 330, 452, 330, { silhouette: G(0.04), gewand: 'anzug', arme: 'zeigt', armV: [0.2 + Math.sin(t * 5) * 0.012, -0.5], blick: 1 });
                figur(k, 520, 452, 345, { silhouette: G(0.04), gewand: 'anzug', arme: 'gefaltet', blick: -1 });
                // Tisch
                vieleck(k, [[110, 372], [800, 372], [880, 520], [30, 520]], G(0.2)); k.fillStyle = G(0.09); k.fillRect(30, 520, 850, 80);
                vieleck(k, [[110, 372], [800, 372], [804, 379], [106, 379]], G(0.33));
                vieleck(k, [[345, 470], [470, 470], [492, 500], [330, 500]], G(0.88)); vieleck(k, [[500, 462], [590, 462], [606, 486], [490, 486]], G(0.8));
                linie(k, [[360, 482], [380 + Math.sin(t * 7) * 6, 486], [410, 481], [440 + Math.sin(t * 5) * 4, 488]], G(0.15), 2);
                // Lampe
                k.fillStyle = G(0.05); k.fillRect(452, 392, 5, 56); vieleck(k, [[430, 392], [480, 392], [468, 360], [442, 360]], G(0.1));
                schein(k, 455, 395, 220, '#ffffff', 0.38 + 0.03 * Math.sin(t * 9));
            });
            vignette(c, 0.4); wochenschau(c, t);
        },

        // ---------------------------------------------------------------- 22. Juni 1941
        ueberfall(c, t) {
            c.fillStyle = G(0.1); c.fillRect(0, 0, B, H);
            const bg = ebene('v41-ueb', (e) => {
                himmel(e, G(0.07), G(0.62), 380);
                e.fillStyle = G(0.62); e.fillRect(0, 380, B, 220);
                huegel(e, 372, 18, 4, G(0.2), 0, 1.6);
                for (let i = 0; i < 40; i++) tanne(e, i * 28 - 6, 400 - (i % 3) * 3, 56 + (i * 37 % 30), G(0.08));
                e.fillStyle = verlauf(e, 0, 400, 0, 576, [[0, G(0.16)], [1, G(0.28)]]); e.fillRect(0, 398, B, 200);
                // Weg, Grenzstreifen
                vieleck(e, [[0, 575], [1024, 575], [1024, 520], [0, 500]], G(0.34));
            });
            const z = zufall(3);
            kamera(c, { x: lerp(500, 540, weich(0, 14, t)), y: lerp(300, 270, weich(0, 14, t)), zoom: lerp(1.06, 1.15, weich(0, 14, t)) }, (k) => {
                k.drawImage(bg, 0, 0);
                // Morgenlicht am Horizont
                schein(k, 640, 372, 340, '#ffffff', 0.55);
                // Rauchsäulen am Horizont + Blitze
                [[260, 395], [520, 392], [820, 396]].forEach(([x, y], i) => {
                    const an = weich(2 + i * 1.4, 4 + i * 1.4, t);
                    if (an > 0) { rauch(k, x, y, t + i, { farbe: G(0.05), hoehe: 150 * an, breite: 18, wind: 60, alpha: 0.6, n: 14, saat: i + 2 }); schein(k, x, y, 80 * an, '#ffffff', 0.5 * (0.6 + 0.4 * Math.sin(t * 11 + i))); }
                });
                // Bomber, von links oben nach rechts, in Staffeln
                for (let i = 0; i < 7; i++) {
                    const s = 0.7 + (i % 3) * 0.3, px = -240 + ((t * (38 + (i % 3) * 14)) + i * 190) % 1500, py = 90 + (i % 4) * 46 + (i % 3) * 20;
                    flieger(k, px, py, s);
                }
                // Grenzpfahl und Wachturm im Vordergrund
                k.fillStyle = G(0.04); k.fillRect(110, 280, 14, 250);
                for (let i = 0; i < 7; i++) vieleck(k, [[110, 300 + i * 30], [124, 300 + i * 30], [124, 315 + i * 30], [110, 315 + i * 30]], i % 2 ? G(0.9) : G(0.04));
                linie(k, [[124, 336], [520, 372], [880, 364]], G(0.05), 2);
                k.fillStyle = G(0.04); k.fillRect(790, 240, 8, 280); k.fillRect(870, 240, 8, 280); k.fillRect(780, 230, 110, 14);
                vieleck(k, [[770, 230], [884, 230], [826, 196]], G(0.04)); k.fillRect(790, 268, 90, 40);
                // Suchscheinwerfer
                const a = Math.sin(t * 0.7) * 0.5 - 0.2;
                k.save(); k.globalCompositeOperation = 'lighter'; k.fillStyle = mitAlpha('#ffffff', 0.12);
                k.beginPath(); k.moveTo(834, 262); k.lineTo(834 + Math.cos(-1.9 + a) * 700, 262 + Math.sin(-1.9 + a) * 700); k.lineTo(834 + Math.cos(-1.75 + a) * 700, 262 + Math.sin(-1.75 + a) * 700); k.fill(); k.restore();
            });
            // Titelzeile: Datum
            const al = weich(1, 2.2, t) * (1 - weich(11, 13, t));
            c.globalAlpha = al; schrift(c, '22.06.1941', 512, 70, 38, G(0.92), { sperr: 6 }); schrift(c, '04:00', 512, 108, 24, G(0.78), { sperr: 8 }); c.globalAlpha = 1;
            vignette(c, 0.45); wochenschau(c, t);
        },

        // ---------------------------------------------------------------- Leningrad
        blokada(c, t) {
            const bg = ebene('v41-blokada', (e) => {
                himmel(e, G(0.16), G(0.62), 400); const z = zufall(5);
                e.fillStyle = G(0.16); e.fillRect(0, 380, B, 220);
                // Häuserzeile mit wenigen schwachen Lichtern
                let x = -20, i = 0;
                while (x < B + 20) { const b = 130 + z(0, 70), h = 190 + z(0, 130); haus(e, x, 400, b, h, G(0.2 + z(0, 0.07)), (a, j) => ((a * 7 + j * 3 + i) % 17 === 0 ? G(0.72) : null)); x += b + 6; i++; }
                // Turm mit Nadel (Admiralität, ganz schlicht)
                e.fillStyle = G(0.14); e.fillRect(440, 130, 30, 270); vieleck(e, [[440, 130], [470, 130], [455, 60]], G(0.14)); e.fillRect(453, 20, 4, 50);
                // Straße im Schnee
                e.fillStyle = verlauf(e, 0, 400, 0, 576, [[0, G(0.5)], [1, G(0.8)]]); e.fillRect(0, 398, B, 200);
                vieleck(e, [[0, 470], [1024, 440], [1024, 576], [0, 576]], G(0.74));
            });
            const kx = lerp(540, 490, weich(0, 16, t));
            kamera(c, { x: kx, y: 288, zoom: 1.06 }, (k) => {
                k.drawImage(bg, 0, 0);
                // Lautsprecher mit Metronom-Schlag
                k.fillStyle = G(0.05); k.fillRect(205, 190, 8, 270);
                const tick = (t * 1.3) % 1;
                k.fillStyle = G(0.05); k.beginPath(); k.moveTo(180, 205); k.lineTo(238, 188); k.lineTo(238, 224); k.lineTo(180, 215); k.fill();
                for (let r = 0; r < 3; r++) { const u = (tick + r / 3) % 1; k.strokeStyle = mitAlpha('#ffffff', 0.5 * (1 - u)); k.lineWidth = 2; k.beginPath(); k.arc(238, 206, 12 + u * 60, -0.9, 0.9); k.stroke(); }
                // Schlitten mit Wassertonne, gezogen von einer Gestalt in Mänteln
                const sx = lerp(330, 720, weich(0, 20, t)) + 0, sy = 470 - (sx - 260) * 0.0;
                const gang = t * 4.0;
                k.save(); k.translate(sx, 0);
                linie(k, [[-130, 462], [-60, 466], [20, 462]], G(0.05), 5);                      // Zugseil
                vieleck(k, [[-30, 458], [90, 458], [100, 450], [-20, 450]], G(0.07));            // Kufen/Brett
                k.fillStyle = G(0.09); k.fillRect(-6, 392, 74, 58); k.fillStyle = G(0.2); k.fillRect(-6, 400, 74, 5); k.fillRect(-6, 434, 74, 5);
                figur(k, -170, 462, 270, { gewand: 'mantel', farbe2: G(0.08), farbe: G(0.04), hose: G(0.03), kopf: 'tuch', kopfFarbe: G(0.16), blick: 1, armV: [0.2, -0.62], gang, stiefel: true, haut: G(0.55) });
                figur(k, 190, 466, 220, { gewand: 'mantel', farbe2: G(0.08), farbe: G(0.05), kopf: 'pelz', kopfFarbe: G(0.03), blick: -1, gang: gang * 0.8 + 1, haut: G(0.55), stiefel: true });
                k.restore();
                // Gestalten weiter hinten
                [[640, 0.9], [790, 0.8], [330, 0.85]].forEach(([x, s], i) => figur(k, x, 432, 250 * s, { gewand: 'mantel', farbe2: G(0.08), farbe: G(0.05), hose: G(0.04), kopf: i % 2 ? 'pelz' : 'tuch', kopfFarbe: G(0.05), gang: t * 3 + i, blick: i % 2 ? -1 : 1, haut: G(0.5) }));
            });
            schnee(c, t, { n: 150, saat: 8, wind: 14, farbe: G(0.92) });
            // Brotkarte: 125 g
            const a = weich(2.5, 4, t);
            if (a > 0) {
                c.save(); c.globalAlpha = a; c.translate(808, 128); c.rotate(0.06);
                c.fillStyle = G(0.9); c.fillRect(-110, -62, 220, 124); c.strokeStyle = G(0.15); c.lineWidth = 3; c.strokeRect(-102, -54, 204, 108);
                schrift(c, '125', -42, -4, 62, G(0.1), { font: '"Playfair Display"', dick: 800 }); schrift(c, 'грамм', 62, 8, 24, G(0.15), { aus: 'center' });
                // Brotscheibe
                c.fillStyle = G(0.38); c.beginPath(); c.ellipse(-8, 36, 30, 12, 0, 0, PI2); c.fill(); c.fillStyle = G(0.5); c.beginPath(); c.ellipse(-8, 34, 24, 8, 0, 0, PI2); c.fill();
                c.restore();
            }
            vignette(c, 0.45); wochenschau(c, t);
        },

        // ---------------------------------------------------------------- Stalingrad
        stalingrad(c, t) {
            const bg = ebene('v41-stal', (e) => {
                himmel(e, G(0.22), G(0.72), 360); const z = zufall(9);
                e.fillStyle = G(0.8); e.fillRect(0, 360, B, 240);
                // zerschossene Fassaden
                let x = -30;
                while (x < B) {
                    const b = 100 + z(0, 100), h = 150 + z(0, 150), fa = G(0.12 + z(0, 0.08));
                    e.fillStyle = fa; e.beginPath(); e.moveTo(x, 420); e.lineTo(x, 420 - h);
                    for (let s = 0; s <= b; s += 14) e.lineTo(x + s, 420 - h - z(0, 40) * (s / b > 0.4 ? 1.6 : 0.5)); e.lineTo(x + b, 420); e.fill();
                    const nx = Math.floor(b / 30), ny = Math.floor(h / 36);
                    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { if (z() < 0.8) { e.fillStyle = G(0.82 - j * 0.02); e.fillRect(x + 8 + i * 28, 420 - h + 12 + j * 36, 14, 22); } }
                    x += b + 4;
                }
                e.fillStyle = verlauf(e, 0, 420, 0, 576, [[0, G(0.55)], [1, G(0.8)]]); e.fillRect(0, 418, B, 200);
                // Trümmerhaufen
                for (let i = 0; i < 120; i++) { const px = z(0, B), py = 430 + z(0, 140), s = z(6, 20); vieleck(e, [[px, py], [px + s, py - s * 0.5], [px + s * 1.3, py + s * 0.3], [px + s * 0.3, py + s * 0.5]], G(0.2 + z(0, 0.25))); }
            });
            const kx = lerp(480, 560, weich(0, 15, t));
            kamera(c, { x: kx, y: 290, zoom: 1.12 }, (k) => {
                k.drawImage(bg, 0, 0);
                [[150, 400], [470, 405], [800, 398]].forEach(([x, y], i) => rauch(k, x, y, t + i * 0.37, { farbe: G(0.06), hoehe: 320, breite: 30, wind: 60, alpha: 0.3, n: 26, saat: i + 4 }));
                // Mauer aus Sandsäcken im Vordergrund und Soldaten, die vorrücken
                for (let i = 0; i < 6; i++) vieleck(k, [[600 + i * 70, 500], [610 + i * 70, 482], [650 + i * 70, 482], [660 + i * 70, 500]], G(0.2 + (i % 2) * 0.05));
                const stil = (i) => ({ gewand: 'uniform', farbe2: G(0.5), farbe: G(0.82), hose: G(0.38), kopf: i % 3 === 0 ? 'stahlhelm' : 'pelz', kopfFarbe: i % 3 === 0 ? G(0.3) : G(0.6), haut: G(0.55), arme: 'vor', riemen: false, hand: (cc) => { cc.fillStyle = G(0.05); cc.fillRect(-0.12, -0.02, 0.5, 0.04); } });
                [[220, 478, 260], [350, 466, 240], [470, 480, 270]].forEach(([x, y, h], i) => {
                    const lauf = weich(0.2 + i * 0.3, 14, t) * 40;
                    figur(k, x + lauf, y, h, { ...stil(i), gang: t * 5 + i * 2, blick: 1 });
                });
                // Mündungsfeuer und Detonationen weiter hinten
                [[300, 380], [700, 392]].forEach(([x, y], i) => { const p = Math.max(0, Math.sin(t * 3.1 + i * 2)); if (p > 0.7) schein(k, x, y, 70 + 30 * p, '#ffffff', 0.7); });
            });
            schnee(c, t, { n: 90, saat: 6, wind: 30, farbe: G(0.95), gr: 1.2 });
            vignette(c, 0.5); wochenschau(c, t);
        },

        // ---------------------------------------------------------------- Berlin, 1945
        berlin(c, t) {
            const bg = ebene('v41-berlin', (e) => {
                himmel(e, G(0.28), G(0.76), 420);
                e.fillStyle = G(0.58); e.fillRect(0, 410, B, 200);
                // Reichstag als Schattenriss: Block, Säulen, Kuppelrest
                e.fillStyle = G(0.14); e.fillRect(220, 250, 590, 170); e.fillRect(220, 232, 590, 22);
                for (let i = 0; i < 9; i++) { e.fillStyle = G(0.2); e.fillRect(340 + i * 38, 262, 14, 140); }
                vieleck(e, [[470, 232], [555, 232], [520, 205], [505, 205]], G(0.14));
                e.fillStyle = G(0.14); e.fillRect(460, 196, 110, 38); e.fillStyle = G(0.8); [0, 1, 2, 3, 4].forEach(i => e.fillRect(468 + i * 21, 205, 11, 22));
                e.beginPath(); e.arc(515, 196, 60, Math.PI, Math.PI * 1.6); e.lineTo(515, 196); e.fillStyle = G(0.14); e.fill();       // aufgerissene Kuppel
                e.fillStyle = G(0.8); [0, 1, 2, 3, 4, 5].forEach(i => e.fillRect(236 + i * 20, 292, 8, 30));
                e.fillStyle = verlauf(e, 0, 410, 0, 576, [[0, G(0.4)], [1, G(0.72)]]); e.fillRect(0, 410, B, 200);
                for (let i = 0; i < 90; i++) { const z = zufall(i + 40), px = z(0, B), py = 420 + z(0, 150), s = z(8, 28); vieleck(e, [[px, py], [px + s, py - s * 0.5], [px + s * 1.2, py + s * 0.4], [px + s * 0.2, py + s * 0.5]], G(0.1 + z(0, 0.3))); }
            });
            const fz = weich(0, 12, t);
            kamera(c, { x: 520, y: lerp(334, 215, fz), zoom: lerp(1.2, 1.5, fz) }, (k) => {
                k.drawImage(bg, 0, 0);
                [[300, 330], [720, 340], [560, 205]].forEach(([x, y], i) => rauch(k, x, y, t + i * 0.3, { farbe: G(0.1), hoehe: 260, breite: 30, wind: 50, alpha: 0.55, n: 14, saat: 20 + i }));
                // Soldat mit Fahne auf dem Dach: steigt von 0 an
                const fa = weich(1, 7, t);
                figur(k, 520, 197, 84, { gewand: 'uniform', farbe2: G(0.3), farbe: G(0.18), kopf: 'pelz', kopfFarbe: G(0.12), arme: 'hoch', haut: G(0.55), blick: 1 });
                linie(k, [[534, 190], [534, 70]], G(0.08), 3);
                k.save(); k.translate(0, (1 - fa) * 8);
                fahne(k, 536, 72, 120, 74, t, [G(0.06)], { mast: 0, wind: 1.2 }); k.restore();
                fuenfstern(k, 560, 100, 10, G(0.9));
            });
            // Jubelnde Soldaten am unteren Bildrand
            const jub = weich(5, 8, t);
            menge(c, { x1: 40, x2: 984, y: 612, h: 250, n: 8, reihen: 1, saat: 4, t, stil: (i) => ({ gewand: 'uniform', farbe2: G(0.3), farbe: G(0.2), hose: G(0.12), kopf: i % 2 ? 'stahlhelm' : 'pelz', kopfFarbe: G(0.14), haut: G(0.55), arme: i % 3 ? 'hoch' : 'unten', riemen: false, blick: i % 2 ? 1 : -1 }), wippen: 0.02 * jub });
            const a = weich(8, 9.5, t);
            c.globalAlpha = a; schrift(c, '9.5.1945', 190, 76, 40, G(0.95), { sperr: 6 }); c.globalAlpha = 1;
            vignette(c, 0.5); wochenschau(c, t);
        },

        // ---------------------------------------------------------------- Gedenken, Farbe
        pamyat(c, t) {
            const bg = ebene('v41-pam', (e) => {
                himmel(e, '#0b1224', '#2c2f4a', 380);
                e.fillStyle = '#121626'; e.fillRect(0, 380, B, 220);
                // Kremlmauer mit Zinnen und Turm
                zinnenmauer(e, 0, B, 330, 150, '#7d2f27');
                for (let i = 0; i < 6; i++) { e.fillStyle = 'rgba(255,200,120,.1)'; e.fillRect(i * 190 + 40, 220, 8, 44); }
                // Granitplatten
                const g = verlauf(e, 0, 330, 0, 576, [[0, '#2a2c3a'], [1, '#15161e']]); e.fillStyle = g; e.fillRect(0, 330, B, 270);
                for (let i = 0; i < 9; i++) { e.strokeStyle = 'rgba(255,255,255,.05)'; e.beginPath(); e.moveTo(512 + (i - 4) * 14, 340); e.lineTo(512 + (i - 4) * 180, 580); e.stroke(); }
            });
            const kx = lerp(512, 512, 0), zoom = lerp(1.0, 1.1, weich(0, 16, t));
            kamera(c, { x: kx, y: lerp(288, 270, weich(0, 16, t)), zoom }, (k) => {
                k.drawImage(bg, 0, 0);
                // Ewiges Feuer in der Sternschale
                const sx = 512, sy = 410;
                schein(k, sx, sy - 30, 280, '#ff9a3a', 0.5 + 0.06 * Math.sin(t * 8));
                k.save(); k.translate(sx, sy); k.scale(1, 0.38); fuenfstern(k, 0, 0, 120, '#6f4a22'); fuenfstern(k, 0, -6, 108, '#a47a38'); k.restore();
                feuer(k, sx, sy - 6, 80, t, 2); feuer(k, sx - 26, sy - 2, 40, t, 5); feuer(k, sx + 28, sy - 2, 44, t, 8);
                // Blumen
                const z = zufall(12);
                for (let i = 0; i < 26; i++) { const x = z(300, 724), y = 430 + z(0, 70); linie(k, [[x, y], [x + z(-4, 4), y + 14]], '#2b5a34', 2); kreis(k, x, y, 5 + z(0, 3), i % 2 ? '#c8283a' : '#f0e8d8'); }
                // Kerzen im Vordergrund, flackernd
                for (let i = 0; i < 40; i++) {
                    const x = z(30, 994), y = 470 + z(0, 100), s = 1 + (y - 470) / 100;
                    k.fillStyle = '#e9e1cc'; k.fillRect(x - 3 * s, y - 14 * s, 6 * s, 14 * s);
                    schein(k, x, y - 18 * s, 34 * s, '#ffb050', 0.55 + 0.15 * Math.sin(t * 7 + i * 1.7)); kreis(k, x, y - 18 * s, 2.4 * s, '#ffe9a0', 4 * s);
                }
                // Menschen stehen still, von hinten: dunkle Gestalten mit Kerzenschein auf der Seite
                [[190, 0], [250, 1], [830, 2], [780, 3], [120, 4]].forEach(([x, i]) => figur(k, x, 500, 230 - (i % 2) * 20, { gewand: i % 2 ? 'mantel' : 'anzug', farbe: ['#2d3250', '#40303a', '#22343a', '#3a3a2e', '#32283e'][i], hose: '#1a1a24', haut: '#bd9272', kopf: i === 1 ? 'tuch' : null, kopfFarbe: '#7a2f34', blick: x < 512 ? 1 : -1, arme: 'gefaltet', frau: i % 2 === 1 }));
            });
            // Farbe kommt zurück: Grau, das sich auflöst
            const gr = 1 - weich(0.5, 5.5, t);
            if (gr > 0.004) { c.save(); c.globalCompositeOperation = 'saturation'; c.globalAlpha = gr; c.fillStyle = '#808080'; c.fillRect(0, 0, B, H); c.restore(); }
            vignette(c, 0.4, '#000000');
            if (gr > 0.004) { c.save(); c.globalAlpha = Math.min(1, gr * 1.2); wochenschau(c, t); c.restore(); }
            const a = weich(9, 11, t);
            c.globalAlpha = a; schrift(c, '1941 – 1945', 512, 68, 34, '#f0e6c8', { sperr: 6 }); c.globalAlpha = 1;
        },
    },
};
