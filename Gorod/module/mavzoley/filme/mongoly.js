// Film „Der Mongolensturm“ (1237) – Stil: Tuschemalerei / Miniatur auf kaltem Papier, Steppe, Rauch; ein einziger roter Farbfleck je Bild.
import { B, H, kreis, linie, vieleck, figur, reiter, pferd, kuppel, feuer, schein, ebene, kamera, zufall, weich, rampe, lerp, klemm, misch, dunkler, heller,
    mitAlpha, verlauf, schnee, rauch, fahne, tanne, schiff, kirche } from './pinsel.js';

const TUSCHE = '#1b2126', BLAU = '#4a6a80', GRAU = '#7a8c98', ROT = '#a8321f', GOLD = '#d9a93c', PAPIER = '#d5dde0';

// ---------- gemeinsame Teile ----------
function waschung(c, x, y, w, h, farbe, a = 0.3) {       // weicher Tuschefleck
    c.save(); c.translate(x, y); c.scale(w / h, 1); const g = c.createRadialGradient(0, 0, 0, 0, 0, h);
    g.addColorStop(0, mitAlpha(farbe, a)); g.addColorStop(0.6, mitAlpha(farbe, a * 0.5)); g.addColorStop(1, mitAlpha(farbe, 0)); c.fillStyle = g; c.fillRect(-h, -h, h * 2, h * 2); c.restore();
}
function himmelT(c, oben, mitte, unten, hy) { c.fillStyle = verlauf(c, 0, 0, 0, hy, [[0, oben], [0.6, mitte], [1, unten]]); c.fillRect(0, 0, B, hy + 1); }
function tuschewolken(c, t, hy, saat, farbe = '#8a9aa6', n = 7, a = 0.28, tempo = 3) {
    const z = zufall(saat);
    for (let i = 0; i < n; i++) { const w = z(160, 360), x = ((z(0, B + 400) + t * tempo * (0.5 + z())) % (B + 400)) - 200, y = z(30, hy * 0.7); waschung(c, x, y, w, w * 0.2, farbe, a); waschung(c, x + w * 0.2, y - 10, w * 0.6, w * 0.12, '#ffffff', a * 0.8); }
}
function papierT(c) {
    c.drawImage(ebene('mon-papier', e => {
        const z = zufall(3);
        e.fillStyle = 'rgba(214,224,228,.18)'; e.fillRect(0, 0, B, H);
        for (let i = 0; i < 600; i++) { e.globalAlpha = z(0.04, 0.12); e.fillStyle = z() < 0.5 ? '#6a7a86' : '#ffffff'; e.fillRect(z(0, B), z(0, H), z(1, 9), z(0.6, 1.6)); }
        e.globalAlpha = 1; const g = e.createRadialGradient(B / 2, H / 2, H * 0.42, B / 2, H / 2, B * 0.62); g.addColorStop(0, 'rgba(30,40,50,0)'); g.addColorStop(1, 'rgba(30,40,50,.5)'); e.fillStyle = g; e.fillRect(0, 0, B, H);
        e.fillStyle = PAPIER; e.beginPath(); e.rect(0, 0, B, H); e.rect(22, 22, B - 44, H - 44); e.fill('evenodd');
        e.strokeStyle = TUSCHE; e.lineWidth = 3; e.strokeRect(22, 22, B - 44, H - 44); e.lineWidth = 1; e.strokeRect(14, 14, B - 28, H - 28);
        // rotes Siegel oben rechts
        e.fillStyle = ROT; e.beginPath(); e.roundRect(B - 78, 34, 34, 34, 4); e.fill(); e.fillStyle = PAPIER; e.fillRect(B - 71, 41, 6, 20); e.fillRect(B - 71, 41, 20, 6); e.fillRect(B - 57, 48, 6, 13); e.fillRect(B - 71, 55, 20, 6);
    }), 0, 0);
}
function gras(c, y0, y1, t, farbe, saat, n = 160) {
    const z = zufall(saat); c.strokeStyle = farbe; c.lineWidth = 1.3; c.beginPath();
    for (let i = 0; i < n; i++) { const x = z(0, B), y = z(y0, y1), h = 6 + (y - y0) / (y1 - y0) * 14, w = Math.sin(t * 1.7 + x * 0.02) * h * 0.25; c.moveTo(x, y); c.quadraticCurveTo(x + w * 0.5, y - h * 0.6, x + w + 2, y - h); }
    c.stroke();
}
// einfacher Reiter in Silhouette: (x, y) Boden, h Widerristhöhe
function reiterK(c, x, y, h, lauf, farbe = TUSCHE, blick = 1, hut = true) {
    c.save(); c.translate(x, y + Math.sin(lauf * 2) * h * 0.03); c.scale(blick, 1); c.fillStyle = farbe; c.strokeStyle = farbe; c.lineCap = 'round';
    c.lineWidth = h * 0.09; [[-0.32, 0], [-0.22, 2.4], [0.26, 1.2], [0.36, 3.4]].forEach(([bx, ph]) => { const a = Math.sin(lauf + ph) * 0.5; c.beginPath(); c.moveTo(bx * h, -h * 0.5); c.lineTo(bx * h + Math.sin(a) * h * 0.32, -h * 0.25); c.lineTo(bx * h + Math.sin(a) * h * 0.5 - Math.max(0, Math.cos(lauf + ph)) * h * 0.08, -h * 0.02); c.stroke(); });
    c.beginPath(); c.ellipse(0, -h * 0.62, h * 0.5, h * 0.2, 0, 0, 7); c.fill();
    c.beginPath(); c.moveTo(h * 0.32, -h * 0.7); c.quadraticCurveTo(h * 0.5, -h * 0.95, h * 0.58, -h * 1.0); c.lineTo(h * 0.74, -h * 0.9); c.quadraticCurveTo(h * 0.55, -h * 0.82, h * 0.48, -h * 0.58); c.closePath(); c.fill();
    c.lineWidth = h * 0.05; c.beginPath(); c.moveTo(-h * 0.46, -h * 0.68); c.quadraticCurveTo(-h * 0.72, -h * 0.6 - Math.sin(lauf) * h * 0.06, -h * 0.7, -h * 0.28); c.stroke();
    c.fillRect(-h * 0.07, -h * 1.18, h * 0.15, h * 0.4); c.beginPath(); c.arc(0, -h * 1.26, h * 0.085, 0, 7); c.fill();
    if (hut) { c.beginPath(); c.moveTo(-h * 0.09, -h * 1.3); c.lineTo(0, -h * 1.46); c.lineTo(h * 0.09, -h * 1.3); c.closePath(); c.fill(); }
    c.restore();
}
function tug(c, x, y, h, t, farbe = TUSCHE) {     // Rossschweifstandarte
    linie(c, [[x, y], [x, y - h]], farbe, 3); kreis(c, x, y - h, h * 0.045, farbe); kreis(c, x, y - h * 0.9, h * 0.03, ROT);
    for (let i = 0; i < 9; i++) { const a = -0.9 + i * 0.22; linie(c, [[x, y - h * 0.86], [x + Math.sin(a) * h * 0.28 + Math.sin(t * 2.2 + i) * 4, y - h * 0.86 + Math.cos(a) * h * 0.34]], farbe, 1.6); }
}
const kaltRot = '#8a3a2e';

// ---------- Szenen ----------
const szenen = {
    step(c, t) {
        const hy = 330;
        kamera(c, { x: 512, y: 300, zoom: 1.02 + t * 0.004 }, () => {
            c.drawImage(ebene('mon-step-bg', e => {
                himmelT(e, '#c6d2d8', '#dfe6ea', '#eef0ee', hy);
                e.fillStyle = verlauf(e, 0, hy, 0, H, [[0, '#a8b49a'], [0.4, '#7f8f76'], [1, '#5a6a58']]); e.fillRect(0, hy, B, H - hy);
                const z = zufall(4); for (let k = 0; k < 3; k++) { e.beginPath(); e.moveTo(0, hy); for (let x = 0; x <= B; x += 20) e.lineTo(x, hy - 6 - k * 8 - 10 * Math.sin(x * 0.01 + k * 2 + z())); e.lineTo(B, hy); e.closePath(); e.fillStyle = ['#b8c4c4', '#a2b0b2', '#8c9c9c'][k]; e.fill(); }
            }), 0, 0);
            tuschewolken(c, t, hy, 5, '#7a8c98', 8, 0.3, 4);
            waschung(c, 512, hy - 4, 700, 46, '#e8d8b0', 0.7); waschung(c, 400, hy - 20, 500, 30, '#d8cdb0', 0.4);              // Staubwolke am Horizont
            gras(c, hy + 4, 540, t, "#44564a", 7, 110);
            // Reiterheere kommen näher
            const z = zufall(12), reihe = [];
            for (let i = 0; i < 18; i++) reihe.push({ x: z(0, 1), d: z(0, 0.62), v: z(0.03, 0.05) });
            reihe.sort((a, b) => a.d - b.d).forEach((r, i) => {
                const d = r.d + t * r.v * 0.55, y = hy + 6 + d * d * 220 + d * 20, h = 8 + d * 68, x = 512 + (r.x - 0.5) * B * (0.35 + d * 1.5);
                if (y < H + 20) reiterK(c, x, y, h, t * 7 + i, d < 0.5 ? '#2a3238' : TUSCHE, 1);
            });
            // Batu im Vordergrund mit Standarte
            tug(c, 702, 462, 250, t);
            reiter(c, 760, 470, 112, { lauf: t * 6, farbe: '#262c32', blick: -1 }, { gewand: 'kaftan', farbe: '#3a4a5c', farbe2: GOLD, kopf: 'mongole', schnurr: '#1a1a1a', bart: '#1a1a1a', bartKurz: true, haut: '#c8a07c', arme: 'unten', decke: ROT, blick: -1 });
            // Krähen
            for (let i = 0; i < 6; i++) { const x = 140 + i * 38 + Math.sin(t * 0.6 + i) * 30, y = 130 + Math.sin(t * 0.8 + i * 1.7) * 26 + i * 9; linie(c, [[x - 7, y - Math.sin(t * 9 + i) * 4], [x, y], [x + 7, y - Math.sin(t * 9 + i) * 4]], TUSCHE, 2); }
        });
        papierT(c);
    },

    ryazan(c, t) {
        const fl = 0.88 + 0.12 * Math.sin(t * 9) * Math.sin(t * 5.3), z0 = 1.0 + weich(0, 12, t) * 0.12;
        kamera(c, { x: 512 - weich(0, 12, t) * 40, y: 290, zoom: z0 }, () => {
            c.drawImage(ebene('mon-rjasan-bg', e => {
                himmelT(e, '#1c2838', '#3a4a60', '#8a6a58', 380);
                e.fillStyle = verlauf(e, 0, 380, 0, H, [[0, '#6a7a92'], [0.35, '#9aaac0'], [1, '#d8e2ee']]); e.fillRect(0, 380, B, H - 380);
                // Stadthügel mit Palisade
                e.beginPath(); e.moveTo(-20, 478); e.bezierCurveTo(200, 476, 400, 462, 480, 420); e.bezierCurveTo(540, 350, 560, 322, 640, 318); e.bezierCurveTo(780, 308, 870, 410, 1060, 440); e.lineTo(1060, 600); e.lineTo(-20, 600); e.closePath(); e.fillStyle = verlauf(e, 0, 320, 0, 560, [[0, '#c8d4e2'], [1, '#e8eef6']]); e.fill(); e.strokeStyle = mitAlpha(TUSCHE, 0.55); e.lineWidth = 2; e.stroke();
                for (let x = 520; x < 940; x += 9) { const y = 326 + Math.abs(x - 700) * 0.12; e.fillStyle = '#241a16'; e.beginPath(); e.moveTo(x, y + 40); e.lineTo(x, y - 18); e.lineTo(x + 4.5, y - 28); e.lineTo(x + 9, y - 18); e.lineTo(x + 9, y + 40); e.fill(); }
                [[560, 300, 40, 90], [820, 330, 38, 80]].forEach(([x, y, b, h]) => { e.fillStyle = '#2a1e18'; e.fillRect(x - b / 2, y - h, b, h); vieleck(e, [[x - b * 0.65, y - h], [x, y - h - b * 1.1], [x + b * 0.65, y - h]], '#1c1410'); });
                [[640, 310, 54], [730, 316, 64], [780, 322, 46]].forEach(([x, y, b]) => { e.fillStyle = '#2a1e18'; e.fillRect(x - b / 2, y - b * 0.5, b, b * 0.5); vieleck(e, [[x - b * 0.6, y - b * 0.48], [x, y - b * 0.95], [x + b * 0.6, y - b * 0.48]], '#18100c'); });
                const k = kirche; k(e, 690, 310, 120, { wand: '#8a8a88', dom: '#3a3228', kuppeln: 1, art: 'helm', tor: '#18100c' });
                for (let i = 0; i < 40; i++) { const zz = zufall(i + 3); e.fillStyle = 'rgba(255,255,255,.5)'; }
            }), 0, 0);
            // Feuerschein und Flammen
            schein(c, 690, 330, 380 * fl, '#ff7a24', 0.5);
            [[560, 296, 70], [640, 298, 52], [700, 282, 90], [770, 322, 60], [830, 330, 78], [900, 396, 46]].forEach(([x, y, g], i) => feuer(c, x, y + 6, g * (0.9 + 0.1 * Math.sin(t * 5 + i)), t, i + 2));
            // Rauchsäulen
            [[560, 230], [700, 200], [830, 250], [640, 230]].forEach(([x, y], i) => rauch(c, x, y + 20, t + i * 3, { farbe: '#2a2220', hoehe: 280, breite: 34, n: 11, wind: 120, alpha: 0.5, saat: i + 2, tempo: 0.1 }));
            waschung(c, 700, 220, 520, 70, '#ff8a3a', 0.16 * fl);
            // Funken
            c.fillStyle = '#ffc060'; for (let i = 0; i < 40; i++) { const zz = zufall(i + 40), ph = (zz(0, 1) + t * zz(0.1, 0.25)) % 1, x = 560 + zz(0, 340) + ph * 90, y = 330 - ph * 280; c.globalAlpha = (1 - ph) * 0.9; c.fillRect(x, y, 2, 2); } c.globalAlpha = 1;
            schnee(c, t, { n: 90, saat: 8, wind: 14, farbe: '#e6ecf4', gr: 0.9 });
            // Reiter der Horde, links in der Dämmerung, mit Standarten
            [[120, 440, 60, 0], [220, 462, 70, 2], [320, 450, 54, 4]].forEach(([x, y, h, p]) => { tug(c, x + 30, y, h * 2.8, t); reiterK(c, x, y, h, t * 3 + p, '#151a20', 1); });
            // Vordergrund: Schild im Schnee
            c.save(); c.translate(600, 478); c.rotate(-0.25); kreis(c, 0, 0, 34, '#8a2a1e', 38); kreis(c, 0, 0, 30, '#a8321f', 34); kreis(c, 0, 0, 7, '#d8c070'); c.restore();
            c.fillStyle = 'rgba(210,222,235,.9)'; c.beginPath(); c.ellipse(600, 504, 50, 8, 0, 0, 7); c.fill();
        });
        papierT(c);
    },

    nevsky(c, t) {
        const nahe = weich(0, 12, t), hy = 285;
        kamera(c, { x: 512 + nahe * 20, y: 300, zoom: 1.0 + nahe * 0.14 }, () => {
            c.drawImage(ebene('mon-newski-bg', e => {
                himmelT(e, '#aebdc8', '#d4dee4', '#eef2f2', hy);
                e.fillStyle = verlauf(e, 0, hy, 0, H, [[0, '#e8f0f4'], [0.5, '#c4d6e0'], [1, '#98b4c4']]); e.fillRect(0, hy, B, H - hy);
                // Ufer mit Tannen (Tusche)
                e.beginPath(); e.moveTo(0, hy); for (let x = 0; x <= B; x += 16) e.lineTo(x, hy - 8 - 6 * Math.sin(x * 0.03)); e.lineTo(B, hy); e.closePath(); e.fillStyle = '#4a5a62'; e.fill();
                const z = zufall(6); for (let i = 0; i < 46; i++) tanne(e, z(0, B), hy - 4 + z(-2, 6), z(40, 80), z() < 0.5 ? '#2a3a40' : '#34464c', true);
                // Eisrisse
                e.strokeStyle = 'rgba(70,100,120,.5)'; e.lineWidth = 1.2; for (let i = 0; i < 26; i++) { let x = z(0, B), y = z(hy + 10, H); e.beginPath(); e.moveTo(x, y); for (let k = 0; k < 5; k++) { x += z(-40, 40); y += z(-12, 14); e.lineTo(x, y); } e.stroke(); }
            }), 0, 0);
            waschung(c, 512, hy + 6, 700, 38, '#ffffff', 0.7);
            // wachsende Risse
            const zz = zufall(33); c.strokeStyle = 'rgba(40,70,100,.7)'; c.lineWidth = 1.6; c.beginPath();
            for (let i = 0; i < 6; i++) { let x = 300 + zz(-60, 420), y = 360 + zz(0, 60); const L = Math.floor(2 + rampe(0, 12, t) * 7); c.moveTo(x, y); for (let k = 0; k < L; k++) { x += zz(-30, 30); y += zz(2, 18); c.lineTo(x, y); } } c.stroke();
            // Schlachtreihen: links Rus (rot), rechts Ritter (grau/weiß)
            const vor = Math.sin(t * 0.5) * 4;
            for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) {
                const x = 70 + i * 62 + r * 30, y = 420 + r * 34, h = 104 - r * 10;
                linie(c, [[x + 14, y], [x + 18, y - h * 1.9]], '#3a2a20', 2.2);
                figur(c, x + vor, y, h, { gewand: 'kaftan', farbe: ['#8a3a2e', '#a8603a', '#6a4a3a'][i % 3], farbe2: '#c9a24a', kopf: 'helm', haar: '#4a3323', bart: i % 2 ? '#6a4a2a' : undefined, arme: 'vor', blick: 1 });
            }
            for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) {
                const x = 950 - i * 62 - r * 30, y = 420 + r * 34, h = 108 - r * 10;
                linie(c, [[x - 14, y], [x - 20, y - h * 1.9]], '#3a3a40', 2.2);
                figur(c, x - vor, y, h, { gewand: 'ruestung', farbe: '#9aa4ac', farbe2: '#3a3a42', kopf: 'helm', kopfFarbe: '#7a848c', arme: 'vor', blick: -1, umhang: '#e8ecee' });
            }
            // Alexander Newski zu Pferd, Banner
            const ax = 430, ay = 515;
            linie(c, [[ax - 40, ay - 10], [ax - 40, ay - 250]], '#3a2a20', 4); fahne(c, ax - 40, ay - 250, 96, 62, t, ['#a8321f'], { mast: 0 });
            reiter(c, ax, ay, 112, { farbe: '#d8d2c6', blick: 1, lauf: t * 1.5 }, { gewand: 'ruestung', farbe: '#7c8a92', farbe2: GOLD, kopf: 'helm', umhang: ROT, arme: 'zeigt', bart: '#c9a060', decke: ROT });
            // Atemnebel
            waschung(c, ax + 40 + Math.sin(t) * 6, 392, 70, 26, '#ffffff', 0.3);
            schnee(c, t, { n: 70, saat: 3, wind: 10, farbe: '#ffffff', gr: 0.8 });
        });
        papierT(c);
    },

    dan(c, t) {
        const f = weich(0, 12, t);
        const beuge = (x, y, h, w, o) => { c.save(); c.translate(x, y); c.rotate(w); figur(c, 0, 0, h, o); c.restore(); };
        kamera(c, { x: 512 - f * 24, y: 300, zoom: 1.0 + f * 0.1 }, () => {
            c.drawImage(ebene('mon-dan-bg', e => {
                himmelT(e, '#c8d4da', '#e6e8e4', '#f0e8d4', 300);
                e.fillStyle = verlauf(e, 0, 300, 0, H, [[0, '#b4b8a0'], [1, '#8a8a70']]); e.fillRect(0, 300, B, H - 300);
                [[110, 320, 56], [230, 312, 42], [900, 322, 50]].forEach(([x, y, r]) => { e.fillStyle = '#e8e4d8'; e.beginPath(); e.arc(x, y, r, Math.PI, 0); e.lineTo(x + r, y); e.lineTo(x - r, y); e.fill(); e.strokeStyle = TUSCHE; e.lineWidth = 1.6; e.stroke(); e.fillStyle = '#3a2a1c'; e.fillRect(x - r * 0.18, y - r * 0.4, r * 0.36, r * 0.4); });
                const z = zufall(9); for (let i = 0; i < 18; i++) reiterK(e, z(0, B), z(318, 340), 12, i, '#3a4248', z() < 0.5 ? 1 : -1, false);
            }), 0, 0);
            gras(c, 340, 540, t, '#6a6a50', 4, 120);
            // großes goldenes Jurtenzelt
            const jx = 560, jy = 395, r = 190;
            c.fillStyle = verlauf(c, jx - r, 0, jx + r, 0, [[0, '#d8d2c0'], [0.5, '#f2ecd8'], [1, '#b8b098']]); c.beginPath(); c.moveTo(jx - r, jy); c.lineTo(jx - r, jy - 70); c.bezierCurveTo(jx - r, jy - 200, jx - 60, jy - 250, jx, jy - 252); c.bezierCurveTo(jx + 60, jy - 250, jx + r, jy - 200, jx + r, jy - 70); c.lineTo(jx + r, jy); c.closePath(); c.fill(); c.strokeStyle = TUSCHE; c.lineWidth = 2.4; c.stroke();
            c.strokeStyle = GOLD; c.lineWidth = 7; c.beginPath(); c.moveTo(jx - r, jy - 70); c.lineTo(jx + r, jy - 70); c.stroke(); c.lineWidth = 3; c.beginPath(); c.moveTo(jx - r, jy - 80); c.lineTo(jx + r, jy - 80); c.stroke();
            for (let i = 0; i < 9; i++) { const x = jx - r + 20 + i * 41; c.fillStyle = i % 2 ? GOLD : ROT; vieleck(c, [[x, jy - 70], [x + 10, jy - 58], [x, jy - 46], [x - 10, jy - 58]], c.fillStyle); }
            vieleck(c, [[jx - 14, jy - 252], [jx, jy - 285], [jx + 14, jy - 252]], GOLD, TUSCHE, 1.5); kreis(c, jx, jy - 290, 7, GOLD);
            c.fillStyle = '#5a1e14'; c.beginPath(); c.roundRect(jx - 40, jy - 130, 80, 130, [40, 40, 0, 0]); c.fill(); c.strokeStyle = GOLD; c.lineWidth = 3; c.stroke();
            // Teppich
            vieleck(c, [[jx - 70, jy], [jx + 70, jy], [jx + 130, 520], [jx - 130, 520]], '#8a2a1e', GOLD, 3); vieleck(c, [[jx - 40, jy + 10], [jx + 40, jy + 10], [jx + 72, 505], [jx - 72, 505]], '#a8402a');
            // Mongolischer Beamter und Schreiber
            figur(c, jx + 90, jy + 18, 170, { gewand: 'kaftan', farbe: '#d8a830', farbe2: '#8a2a1e', kopf: 'mongole', haut: '#c8a07c', schnurr: '#1a1a1a', bart: '#1a1a1a', bartKurz: true, arme: 'zeigt', blick: -1 });
            figur(c, jx - 80, jy + 20, 150, { gewand: 'robe', farbe: '#3a4a62', farbe2: GOLD, kopf: 'mongole', haut: '#c8a07c', arme: 'vor', blick: 1, hand: (g) => { g.fillStyle = '#e8dcc0'; g.fillRect(-0.02, -0.08, 0.11, 0.15); g.strokeStyle = TUSCHE; g.lineWidth = 0.008; g.strokeRect(-0.02, -0.08, 0.11, 0.15); } });
            // Russischer Fürst verneigt sich am Teppich
            beuge(jx + 34, 496, 190, -(0.2 + 0.06 * Math.sin(t * 1.1)), { gewand: 'kaftan', farbe: '#7a2a2a', farbe2: GOLD, kopf: 'pelz', bart: '#5a3a1a', arme: 'gefaltet', blick: -1 });
            // Zug der Bauern mit Säcken und Pelzen, von links
            for (let i = 0; i < 5; i++) {
                const x = ((i * 190 + t * 22) % 1100) - 80, y = 470 + (i % 2) * 24, h = 150 - (i % 2) * 14;
                figur(c, x, y, h, { gewand: 'hemd', farbe: ['#7a6a4a', '#5a6a5a', '#8a5a3a', '#6a6a7a'][i % 4], farbe2: '#bbb', kopf: 'pelz', arme: 'vor', haar: '#4a3323', bart: i % 2 ? '#5a4030' : undefined, gang: t * 4 + i, blick: 1,
                    hand: (g) => { g.fillStyle = ['#b08a50', '#6a4a30', '#c0b090'][i % 3]; g.beginPath(); g.ellipse(0.02, -0.02, 0.12, 0.09, 0.2, 0, 7); g.fill(); g.strokeStyle = TUSCHE; g.lineWidth = 0.008; g.stroke(); } });
            }
            // Wagen mit Pelzballen
            const wx = 130 + Math.sin(t * 0.3) * 4; c.fillStyle = '#5a3a24'; c.fillRect(wx, 420, 150, 22); [30, 120].forEach((d) => { c.strokeStyle = '#3a2416'; c.lineWidth = 5; c.beginPath(); c.arc(wx + d, 452, 24, 0, 7); c.stroke(); for (let k = 0; k < 6; k++) { const a = k * 1.047 + t * 1.5; linie(c, [[wx + d, 452], [wx + d + Math.cos(a) * 24, 452 + Math.sin(a) * 24]], '#3a2416', 2); } });
            [[20, 392], [70, 388], [112, 394]].forEach(([d, y], i) => { c.fillStyle = ['#6a4a30', '#8a6a4a', '#4a3a2c'][i]; c.beginPath(); c.roundRect(wx + d, y, 42, 32, 12); c.fill(); c.strokeStyle = TUSCHE; c.lineWidth = 1.4; c.stroke(); });
        });
        papierT(c);
    },

    kulikovo(c, t) {
        const f = weich(0, 12, t);
        kamera(c, { x: 512 + f * 10, y: 296, zoom: 1.0 + f * 0.1 }, () => {
            c.drawImage(ebene('mon-kulik-bg', e => {
                himmelT(e, '#9fb2c0', '#dcc8b0', '#f0dcc0', 300);
                e.fillStyle = verlauf(e, 0, 300, 0, H, [[0, '#a8b090'], [1, '#6a7658']]); e.fillRect(0, 300, B, H - 300);
                waschung(e, 700, 300, 260, 150, '#fff2c0', 0.9);
            }), 0, 0);
            gras(c, 310, 450, t, '#5a6a48', 2, 120);
            // Horde in der Ferne (rechts, graue Silhouetten, viele Lanzen)
            const z = zufall(5);
            for (let i = 0; i < 46; i++) { const x = 500 + z(0, 520), y = 322 + z(0, 40), h = 24 + (y - 322) * 0.4; linie(c, [[x, y], [x - 3, y - h * 2.2]], '#4a545a', 1.4); reiterK(c, x, y, h, t * 2 + i, '#4a545a', -1, true); }
            [[640, 340], [820, 336], [960, 342]].forEach(([x, y], i) => tug(c, x, y, 120, t + i, '#3a4248'));
            // Nebelbänder
            [[330, 0.34], [370, 0.28], [420, 0.22]].forEach(([y, a], i) => waschung(c, 300 + Math.sin(t * 0.3 + i) * 80 + i * 200, y, 640, 30, '#f2f4f2', a));
            // Russisches Heer im Vordergrund: Rücken, Lanzen, Banner
            const spieße = zufall(8);
            for (let i = 0; i < 12; i++) { const x = -20 + i * 96 + spieße(-14, 14), y = 480 + spieße(-14, 12), h = 150 + spieße(-8, 10); linie(c, [[x + 20, y], [x + 24 + Math.sin(t + i) * 1.4, y - h * 2.4]], '#2a2218', 2.8); }
            for (let i = 0; i < 11; i++) { const x = 20 + i * 96 + (i % 2) * 36, y = 482 + (i % 3) * 8, h = 160 - (i % 3) * 10; figur(c, x, y, h, { gewand: 'ruestung', farbe: ['#4a5a68', '#5a4a40', '#6a6a60'][i % 3], farbe2: '#a8924a', kopf: 'helm', kopfFarbe: '#6a747a', umhang: i % 4 === 1 ? ROT : undefined, arme: i % 3 === 0 ? 'vor' : 'unten', blick: 1, silhouette: undefined, haar: '#3a2a1c' }); }
            // Großfürst Dmitri vorn, großes rotes Banner
            const dx = 470 + f * 20, dy = 500;
            linie(c, [[dx - 56, dy - 20], [dx - 56, dy - 330]], '#2a2218', 5); fahne(c, dx - 56, dy - 330, 120, 150, t * 0.8, [ROT, '#7a2418'], { mast: 0, zeichen: (g, w, h) => { kreis(g, w * 0.5, h * 0.5, h * 0.2, GOLD); kreis(g, w * 0.5, h * 0.5, h * 0.13, '#7a2418'); } });
            reiter(c, dx, dy + 10, 118, { farbe: '#efe9dc', blick: 1, lauf: t * 1.2 }, { gewand: 'ruestung', farbe: '#7c8a92', farbe2: GOLD, kopf: 'helm', umhang: ROT, arme: 'zeigt', bart: '#6a4a2a', decke: '#7a2418' });
            for (let i = 0; i < 7; i++) { const x = 520 + i * 60 + Math.sin(t * 0.7 + i) * 30, y = 120 + Math.sin(t * 1.1 + i * 2) * 30 + i * 6; linie(c, [[x - 8, y - Math.sin(t * 8 + i) * 4], [x, y], [x + 8, y - Math.sin(t * 8 + i) * 4]], TUSCHE, 2); }
        });
        papierT(c);
    },

    ugra(c, t) {
        const ab = weich(3.5, 11, t), f = weich(0, 12, t);
        kamera(c, { x: 512, y: 296, zoom: 1.0 + f * 0.08 }, () => {
            c.drawImage(ebene('mon-ugra-bg', e => {
                himmelT(e, '#b8c4cc', '#dce2e2', '#ece8de', 290);
                // Herbstufer links und rechts, Fluss in der Mitte
                e.fillStyle = verlauf(e, 0, 290, 0, H, [[0, '#a89a68'], [1, '#6a6444']]); e.fillRect(0, 290, B, H - 290);
                e.beginPath(); e.moveTo(380, 290); e.lineTo(640, 290); e.lineTo(760, 576); e.lineTo(240, 576); e.closePath(); e.fillStyle = verlauf(e, 0, 290, 0, H, [[0, '#9ab0bc'], [1, '#5a7686']]); e.fill(); e.strokeStyle = TUSCHE; e.lineWidth = 2; e.stroke();
                const z = zufall(11); for (let i = 0; i < 30; i++) { const x = z(0, B), y = z(284, 300); if (x > 360 && x < 660) continue; birkeT(e, x, y, z(40, 90)); }
                function birkeT(g, x, y, h) { linie(g, [[x, y], [x, y - h]], '#d8d4c8', h * 0.05); g.fillStyle = z() < 0.5 ? '#c8a038' : '#a86a2a'; g.globalAlpha = 0.8; g.beginPath(); g.ellipse(x, y - h, h * 0.22, h * 0.3, 0, 0, 7); g.fill(); g.globalAlpha = 1; }
            }), 0, 0);
            // Eisschollen treiben
            c.fillStyle = 'rgba(240,248,252,.85)'; for (let i = 0; i < 10; i++) { const zz = zufall(i + 60), y0 = zz(300, 540), x = lerp(500, 500, 0) + zz(-90, 90) * (0.4 + (y0 - 290) / 290) + Math.sin(t * 0.3 + i) * 6, yy = (y0 - 290 + t * (6 + i)) % 260 + 300, w = 14 + (yy - 290) * 0.12; c.beginPath(); c.ellipse(512 + (x - 512) * (0.4 + (yy - 290) / 290) , yy, w, w * 0.28, 0, 0, 7); c.fill(); }
            // Linkes Ufer: Russen mit Bannern, Fürst Iwan
            for (let i = 0; i < 6; i++) { const x = 60 + i * 52 + (i % 2) * 14, y = 410 + (i % 3) * 20, h = 112 - (i % 3) * 8; linie(c, [[x + 14, y], [x + 16, y - h * 2.2]], '#2a2218', 2.4); figur(c, x, y, h, { gewand: 'ruestung', farbe: ['#5a6a78', '#6a5a48', '#7a7a70'][i % 3], farbe2: '#a8924a', kopf: 'helm', kopfFarbe: '#6a747a', arme: 'vor', blick: 1, umhang: i === 2 ? ROT : undefined }); }
            linie(c, [[250, 430], [250, 190]], '#2a2218', 4); fahne(c, 250, 190, 78, 100, t, [ROT], { mast: 0 });
            figur(c, 300, 450, 150, { gewand: 'kaftan', farbe: '#7a2a2a', farbe2: GOLD, kopf: 'pelz', bart: '#4a3020', arme: 'zeigt', blick: 1, umhang: LAPISX() });
            function LAPISX() { return '#27428a'; }
            // Rechtes Ufer: Horde, am Ende zieht sie ab
            const z = zufall(17);
            for (let i = 0; i < 16; i++) {
                const x0 = 740 + z(0, 240), y = 400 + z(-30, 50), h = 40 + (y - 370) * 0.5, wende = ab > 0.01 + i * 0.01, x = x0 + (wende ? ab * 340 * (0.7 + (i % 5) * 0.15) : 0);
                reiterK(c, x, y + Math.sin(t * 0.4 + i), h, wende ? t * 6 + i : 0.5 + Math.sin(t * 0.6 + i) * 0.1, TUSCHE, wende ? 1 : -1);
            }
            tug(c, 800 + ab * 340, 410, 150, t); tug(c, 900 + ab * 340, 428, 130, t + 1);
            waschung(c, 512, 320, 760, 28, '#f4f6f4', 0.4 + 0.1 * Math.sin(t * 0.4)); waschung(c, 600, 360, 700, 22, '#f4f6f4', 0.28);
            for (let i = 0; i < 20; i++) { const zz = zufall(i + 70), x = ((zz(0, B) + t * (6 + i)) % (B + 40)) - 20, y = 60 + zz(0, 200); c.fillStyle = ['#c8a038', '#a86a2a', '#8a4a20'][i % 3]; c.globalAlpha = 0.8; c.fillRect(x, y + Math.sin(t * 1.5 + i) * 8, 4, 2); } c.globalAlpha = 1;
        });
        papierT(c);
    },
};

export default { id: 'mongoly', plakat: { szene: 'ryazan', t: 5 }, szenen };
