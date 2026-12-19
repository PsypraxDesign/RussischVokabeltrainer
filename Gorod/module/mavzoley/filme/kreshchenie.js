// Film „Die Taufe der Rus“ (988) – Stil: Ikone auf Goldgrund (Zinnober, Lapislazuli, Malachit, Ocker), Holztafel mit Craquelé.
import { B, H, kreis, linie, vieleck, figur, menge, kuppel, feuer, schein, ebene, kamera, zufall, weich, rampe, lerp, klemm, misch, dunkler, heller,
    mitAlpha, verlauf, schrift, wolken, regen, rauch, huegel, fahne } from './pinsel.js';

const ZIN = '#b3321f', GOLD = '#dcae42', LAPIS = '#27428a', MALACHIT = '#2f7a56', OCKER = '#c99a45', WEISS = '#f2ead2', DUNKEL = '#2a1810';

// ---------- gemeinsame Teile ----------
function goldgrund(c) {
    c.drawImage(ebene('kre-gold', e => {
        e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, '#f2d067'], [0.5, '#e6bb4a'], [1, '#c4902e']]); e.fillRect(0, 0, B, H);
        const g = e.createRadialGradient(B / 2, H * 0.4, 20, B / 2, H * 0.4, B * 0.6); g.addColorStop(0, 'rgba(255,240,170,.55)'); g.addColorStop(1, 'rgba(120,70,10,.25)'); e.fillStyle = g; e.fillRect(0, 0, B, H);
        const z = zufall(21);
        for (let i = 0; i < 1400; i++) { e.globalAlpha = z(0.05, 0.18); e.fillStyle = z() < 0.5 ? '#fff4b8' : '#8a5a14'; e.fillRect(z(0, B), z(0, H), z(1, 5), z(1, 3)); }
        e.globalAlpha = 0.5; e.strokeStyle = '#fbe9a0'; e.lineWidth = 1;     // Punzierung: Kreise aus Pünktchen
        for (let i = 0; i < 14; i++) { const x = z(80, B - 80), y = z(60, 300), r = z(14, 36); for (let a = 0; a < 6.28; a += 0.45) { e.beginPath(); e.arc(x + Math.cos(a) * r, y + Math.sin(a) * r, 1.3, 0, 7); e.stroke(); } }
        e.globalAlpha = 1;
    }), 0, 0);
}
function ikonenbrett(c) {
    c.drawImage(ebene('kre-brett', e => {
        const z = zufall(5);
        e.strokeStyle = 'rgba(40,20,5,.22)'; e.lineWidth = 1;            // Craquelé
        for (let i = 0; i < 70; i++) { let x = z(0, B), y = z(0, H); e.beginPath(); e.moveTo(x, y); for (let k = 0; k < 6; k++) { x += z(-30, 30); y += z(-30, 30); e.lineTo(x, y); } e.stroke(); }
        const g = e.createRadialGradient(B / 2, H / 2, H * 0.4, B / 2, H / 2, B * 0.62); g.addColorStop(0, 'rgba(40,16,0,0)'); g.addColorStop(1, 'rgba(40,16,0,.5)'); e.fillStyle = g; e.fillRect(0, 0, B, H);
        e.fillStyle = '#4a2a16'; e.beginPath(); e.rect(0, 0, B, H); e.rect(26, 26, B - 52, H - 52); e.fill('evenodd');
        e.fillStyle = ZIN; e.beginPath(); e.rect(26, 26, B - 52, H - 52); e.rect(36, 36, B - 72, H - 72); e.fill('evenodd');
        e.strokeStyle = GOLD; e.lineWidth = 2.5; e.strokeRect(31, 31, B - 62, H - 62); e.lineWidth = 1.5; e.strokeRect(42, 42, B - 84, H - 84);
        e.fillStyle = 'rgba(255,230,170,.25)'; e.fillRect(0, 0, B, 4); e.fillRect(0, 0, 4, H);
        e.fillStyle = 'rgba(0,0,0,.35)'; e.fillRect(0, H - 4, B, 4); e.fillRect(B - 4, 0, 4, H);
    }), 0, 0);
}
function nimbus(c, x, y, r) {
    kreis(c, x, y, r, '#f6d870'); c.strokeStyle = ZIN; c.lineWidth = 2; c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke();
    c.strokeStyle = mitAlpha('#8a5a14', 0.7); c.lineWidth = 1; c.beginPath(); c.arc(x, y, r * 0.78, 0, 7); c.stroke();
    c.fillStyle = mitAlpha('#8a5a14', 0.5); for (let a = 0; a < 6.28; a += 0.5) c.fillRect(x + Math.cos(a) * r * 0.9 - 0.8, y + Math.sin(a) * r * 0.9 - 0.8, 1.6, 1.6);
}
// Ikonenhügel: geschichtete, eckige Felsen
function felsen(c, x, y, w, h, farbe = OCKER) {
    vieleck(c, [[x, y], [x + w * 0.08, y - h * 0.5], [x + w * 0.3, y - h * 0.72], [x + w * 0.5, y - h], [x + w * 0.72, y - h * 0.7], [x + w * 0.92, y - h * 0.45], [x + w, y]], farbe, mitAlpha(DUNKEL, 0.7), 2);
    vieleck(c, [[x + w * 0.5, y - h], [x + w * 0.72, y - h * 0.7], [x + w * 0.92, y - h * 0.45], [x + w, y], [x + w * 0.62, y], [x + w * 0.58, y - h * 0.5]], dunkler(farbe, 0.2));
    c.strokeStyle = mitAlpha(DUNKEL, 0.35); c.lineWidth = 1.2; c.beginPath(); for (let i = 1; i < 4; i++) { c.moveTo(x + w * 0.1 * i, y - h * 0.18 * i); c.lineTo(x + w * (0.5 + 0.1 * i), y - h * 0.12 * i); } c.stroke();
    c.fillStyle = mitAlpha(WEISS, 0.18); c.beginPath(); c.moveTo(x + w * 0.5, y - h); c.lineTo(x + w * 0.3, y - h * 0.72); c.lineTo(x + w * 0.42, y - h * 0.5); c.closePath(); c.fill();
}
function rolle(c, x, y, g, farbe) { c.fillStyle = farbe; c.fillRect(x, y, g, g * 0.18); }
function etikette(c, text, x, y, g, farbe = DUNKEL) { c.font = `700 ${g}px "PT Serif"`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = farbe; c.fillText(text, x, y); }
function bahre() { }
const rot = (f) => misch(f, ZIN, 0.2);

// ---------- Szenen ----------
const szenen = {
    perun(c, t) {
        const p = (t - 0.9) % 3.4, blitz = p >= 0 && p < 0.45 ? 1 - p / 0.45 : 0, fl = 0.85 + 0.15 * Math.sin(t * 12) * Math.sin(t * 7.3);
        const nr = Math.floor((t - 0.9) / 3.4);
        kamera(c, { x: 512, y: 300, zoom: 1.0 + t * 0.006 }, () => {
            c.drawImage(ebene('kre-perun-bg', e => {
                e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, '#0f1630'], [0.5, '#233360'], [1, '#3a3a58']]); e.fillRect(0, 0, B, H);
                const z = zufall(7);
                for (let k = 0; k < 11; k++) { const x = z(-50, B), y = z(10, 190), r = z(50, 120); e.globalAlpha = 0.7; kreis(e, x, y, r, mix(z)); e.strokeStyle = 'rgba(20,25,50,.8)'; e.lineWidth = 2; e.beginPath(); e.ellipse(x, y, r, r * 0.8, 0, 0.3, 2.6); e.stroke(); }
                e.globalAlpha = 1;
                function mix(zz) { return misch('#2a3a70', '#6a6a9a', zz()); }
                vieleck(e, [[0, 330], [150, 290], [300, 330], [420, 300], [520, 340], [700, 300], [860, 335], [1024, 305], [1024, 576], [0, 576]], '#141a30', mitAlpha('#6a78b0', 0.5), 1.5);
                vieleck(e, [[0, 450], [160, 400], [330, 380], [512, 360], [700, 380], [880, 400], [1024, 450], [1024, 576], [0, 576]], '#1c2438', mitAlpha('#8a98c8', 0.4), 1.5);
            }), 0, 0);
            if (blitz) { const z = zufall(nr * 9 + 4); let x = 180 + (nr % 3) * 260, y = 0; const pts = [[x, y]]; while (y < 340) { x += z(-34, 26); y += z(22, 44); pts.push([x, y]); }
                c.globalAlpha = blitz; schein(c, pts[pts.length - 1][0], 330, 160, '#cfe0ff', 0.7); linie(c, pts, '#dfe9ff', 9); linie(c, pts, '#ffffff', 3.2); c.globalAlpha = 1;
                c.fillStyle = `rgba(190,210,255,${0.22 * blitz})`; c.fillRect(0, 0, B, H); }
            regen(c, t, { n: 70, farbe: 'rgba(170,190,230,.28)' });
            // Hügel des Heiligtums
            c.beginPath(); c.moveTo(150, 500); c.bezierCurveTo(260, 420, 400, 392, 512, 390); c.bezierCurveTo(624, 392, 764, 420, 874, 500); c.closePath(); c.fillStyle = '#3a3a2c'; c.fill(); c.strokeStyle = mitAlpha('#c8b080', 0.5); c.lineWidth = 2; c.stroke();
            // Feuer links und rechts
            [[330, 428], [694, 428]].forEach(([x, y], i) => { feuer(c, x, y, 70, t, i + 1); });
            // Götterbild
            const ix = 512, iy = 405;
            schein(c, ix, iy - 190, 240 * fl, '#ff9a3a', 0.22);
            c.fillStyle = verlauf(c, ix - 38, 0, ix + 38, 0, [[0, '#2c1a0e'], [0.4, '#7a4a28'], [1, '#2a180c']]);
            c.beginPath(); c.moveTo(ix - 34, iy); c.lineTo(ix - 30, iy - 250); c.lineTo(ix + 30, iy - 250); c.lineTo(ix + 34, iy); c.closePath(); c.fill(); c.strokeStyle = '#140a04'; c.lineWidth = 2; c.stroke();
            c.strokeStyle = mitAlpha('#e0b060', 0.6); c.lineWidth = 2; c.beginPath(); for (let k = 0; k < 9; k++) { const yy = iy - 40 - k * 20; c.moveTo(ix - 26, yy); c.lineTo(ix - 12, yy - 9); c.lineTo(ix, yy); c.lineTo(ix + 12, yy - 9); c.lineTo(ix + 26, yy); } c.stroke();
            kreis(c, ix, iy - 150, 17, GOLD); c.strokeStyle = '#7a4a10'; c.lineWidth = 1.4; for (let k = 0; k < 6; k++) { const a = k * 1.047; linie(c, [[ix, iy - 150], [ix + Math.cos(a) * 14, iy - 150 + Math.sin(a) * 14]], '#7a4a10', 1.4); }
            kreis(c, ix, iy - 150, 6, GOLD);
            kreis(c, ix, iy - 277, 34, '#c8ccd2', 40); vieleck(c, [[ix - 30, iy - 292], [ix, iy - 330], [ix + 30, iy - 292]], '#c8ccd2');
            c.fillStyle = 'rgba(255,255,255,.35)'; c.beginPath(); c.ellipse(ix - 12, iy - 290, 9, 22, 0.2, 0, 7); c.fill();
            [-1, 1].forEach(s => { vieleck(c, [[ix + s * 6, iy - 266], [ix + s * 14, iy - 276], [ix + s * 26, iy - 268], [ix + s * 14, iy - 266]], '#15100c'); });
            linie(c, [[ix - 4, iy - 266], [ix - 28, iy - 262], [ix - 38, iy - 248]], GOLD, 7); linie(c, [[ix + 4, iy - 266], [ix + 28, iy - 262], [ix + 38, iy - 248]], GOLD, 7);
            linie(c, [[ix, iy - 280], [ix, iy - 268]], '#6a6e76', 3);
            c.fillStyle = 'rgba(255,170,80,.12)'; c.beginPath(); c.ellipse(ix, iy - 277, 36, 42, 0, 0, 7); c.fill();
            // Verehrer im Feuerschein
            const gebet = (x, y, h, i, kn) => figur(c, x, y, h, { gewand: 'hemd', farbe: ['#8a4a2a', '#6a5a3a', '#7a3a2a'][i % 3], farbe2: '#c9a24a', arme: kn ? 'hoch' : 'gefaltet', haar: ['#4a3323', '#9a7a4a'][i % 2], bart: i % 2 ? '#4a3323' : undefined, blick: x < ix ? 1 : -1, gang: undefined });
            [[280, 480, 140], [356, 500, 156], [436, 478, 124], [588, 478, 124], [668, 500, 156], [744, 480, 140]].forEach(([x, y, h], i) => gebet(x, y + Math.sin(t * 2.4 + i) * 2 * (i % 2 ? 1 : 0), h, i, Math.sin(t * 1.3 + i * 1.7) > 0.1));
            rauch(c, 330, 380, t, { farbe: '#7a7a8a', hoehe: 150, breite: 12, n: 8, alpha: 0.18, wind: 24 }); rauch(c, 694, 380, t, { farbe: '#7a7a8a', hoehe: 150, breite: 12, n: 8, alpha: 0.18, wind: -24, saat: 4 });
        });
        ikonenbrett(c);
    },

    vybor(c, t) {
        goldgrund(c);
        const f = (a, b) => weich(a, b, t), fin = f(6.5, 8.5), zeig = f(7, 8);
        kamera(c, { x: 512, y: 300, zoom: 1.0 + f(0, 12) * 0.08 }, () => {
            // Baldachin und Vorhang hinter dem Fürsten
            vieleck(c, [[352, 40], [672, 40], [690, 440], [334, 440]], mitAlpha(ZIN, 0.95), mitAlpha(DUNKEL, 0.8), 3);
            c.strokeStyle = mitAlpha('#f0c0a0', 0.25); c.lineWidth = 2; for (let x = 372; x < 670; x += 26) { c.beginPath(); c.moveTo(x, 40); c.quadraticCurveTo(x + (x < 512 ? 8 : -8), 240, x + (x - 512) * 0.1, 440); c.stroke(); }
            c.beginPath(); c.arc(512, 112, 100, Math.PI, 0); c.lineTo(612, 112); c.lineTo(412, 112); c.closePath(); c.fillStyle = LAPIS; c.fill(); c.strokeStyle = GOLD; c.lineWidth = 3; c.stroke();
            [[-60, 70], [0, 40], [60, 70]].forEach(([dx, dy]) => kreis(c, 512 + dx, dy + 40, 7, GOLD));
            // Podest
            [[0, 0], [1, 14], [2, 28]].forEach(([i, d]) => { c.fillStyle = ['#7a2a1c', '#9a3a26', '#b24a30'][i]; c.fillRect(402 + d * 1.5, 402 + d * 0.9 - 0, 220 - d * 3, 30 - d * 0.0); });
            c.fillStyle = '#c24a30'; c.fillRect(402, 428, 220, 16); c.fillStyle = '#9a3a26'; c.fillRect(420, 414, 184, 14);
            c.strokeStyle = GOLD; c.lineWidth = 2; c.strokeRect(402, 428, 220, 16);
            // Fürst
            figur(c, 512, 416, 245, { gewand: 'kaftan', farbe: '#a6341f', farbe2: GOLD, umhang: LAPIS, kopf: 'krone', bart: '#6a4423', haar: '#6a4423', arme: zeig > 0.4 ? 'zeigt' : 'gefaltet', blick: zeig > 0.4 ? -1 : 1 });
            // Gesandte und Symbole in goldenen Scheiben
            const sym = [
                { x: 190, fa: '#e8e0c8', kopf: 'barett', kf: '#f2f2ea', zeichen: (g) => { c.fillStyle = '#2c7a4a'; c.beginPath(); c.arc(0, 0, g * 0.5, 0.65, 5.63); c.arc(g * 0.18, 0, g * 0.4, 5.4, 0.9, true); c.fill(); fuenf(c, g * 0.42, -g * 0.06, g * 0.11); } },
                { x: 340, fa: '#4a5a86', kopf: 'barett', kf: '#241c2c', zeichen: (g) => { sechs(c, 0, 0, g * 0.5, LAPIS); } },
                { x: 684, fa: '#b8b0a0', kopf: 'mitra', kf: '#d8c8a0', zeichen: (g) => { c.fillStyle = '#3a2a1a'; c.fillRect(-g * 0.07, -g * 0.5, g * 0.14, g); c.fillRect(-g * 0.32, -g * 0.2, g * 0.64, g * 0.14); } },
                { x: 834, fa: '#d9a93c', kopf: 'mitra', kf: '#e8d070', zeichen: (g) => { c.fillStyle = ZIN; c.fillRect(-g * 0.06, -g * 0.52, g * 0.12, g * 1.04); c.fillRect(-g * 0.34, -g * 0.34, g * 0.68, g * 0.1); c.fillRect(-g * 0.22, -g * 0.52, g * 0.44, g * 0.08); c.save(); c.rotate(0.38); c.fillRect(-g * 0.28, g * 0.16, g * 0.56, g * 0.09); c.restore(); } },
            ];
            sym.forEach((s, i) => {
                const a = f(0.2 + i * 1.3, 1.4 + i * 1.3), mir = i < 2 ? 1 : -1;
                const hell = i === 3 ? 1 : (1 - fin * 0.7), akt = i === 3 ? fin : 0;
                figur(c, s.x, 446, 206, { gewand: 'robe', farbe: s.fa, farbe2: GOLD, kopf: s.kopf, kopfFarbe: s.kf, bart: i % 2 ? '#2a1a10' : '#5a3a1a', haut: ['#c89870', '#e4b890', '#e9bd98', '#dcae84'][i], arme: 'zeigt', blick: mir, gang: undefined });
                c.save(); c.globalAlpha = a * hell; const y = 120 - (1 - a) * 20 + Math.sin(t * 1.2 + i) * 3;
                if (akt > 0) schein(c, s.x, y, 120 * (0.6 + akt * 0.6), '#fff2b0', akt * 0.8);
                kreis(c, s.x, y, 56, '#f5df8a'); c.strokeStyle = i === 3 ? ZIN : '#8a5a1a'; c.lineWidth = 3.5; c.beginPath(); c.arc(s.x, y, 56, 0, 7); c.stroke(); c.lineWidth = 1.2; c.beginPath(); c.arc(s.x, y, 48, 0, 7); c.stroke();
                c.save(); c.translate(s.x, y); s.zeichen(70); c.restore(); c.restore();
            });
            // Strahlen vom vierten Zeichen zum Fürsten
            if (fin > 0) { c.globalAlpha = fin * 0.6; linie(c, [[834, 130], [700, 200], [570, 200]], '#fff2b0', 3.5); c.globalAlpha = 1; }
        });
        ikonenbrett(c);
        function fuenf(g, x, y, r) { fuenfstern(g, x, y, r, '#2c7a4a'); }
        function sechs(g, x, y, r, f) { [1, -1].forEach(s => vieleck(g, [0, 1, 2].map(k => [x + Math.cos(-1.5708 * s + k * 2.0944) * r, y + Math.sin(-1.5708 * s + k * 2.0944) * r]), null, f, 4)); }
        function fuenfstern(g, x, y, r, f) { g.beginPath(); for (let i = 0; i < 10; i++) { const a = -1.5708 + i * 0.6283, q = i % 2 ? r * 0.4 : r; g.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } g.closePath(); g.fillStyle = f; g.fill(); }
    },

    kreshchenie(c, t) {
        const f = weich(0, 12, t), ra = weich(3, 6, t);
        kamera(c, { x: 512 + f * 20, y: 300, zoom: 1.0 + f * 0.12 }, () => {
            c.drawImage(ebene('kre-fluss-bg', e => {
                e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, '#f0cd62'], [1, '#cfa038']]); e.fillRect(0, 0, B, H);
                felsen(e, -40, 360, 360, 190, OCKER); felsen(e, 70, 380, 240, 130, '#b88a3a'); felsen(e, 700, 350, 380, 200, OCKER); felsen(e, 620, 375, 220, 120, '#b88a3a');
                // Fluss als Band in die Tiefe
                e.beginPath(); e.moveTo(420, 205); e.lineTo(610, 205); e.lineTo(900, 576); e.lineTo(120, 576); e.closePath();
                e.fillStyle = verlauf(e, 0, 205, 0, 576, [[0, '#3f7f8f'], [1, '#2a5f7a']]); e.fill(); e.strokeStyle = DUNKEL; e.lineWidth = 3; e.stroke();
                // Kuppeln Kiews in der Ferne
                [[470, 214, 14], [512, 202, 18], [556, 216, 12]].forEach(([x, y, r], i) => { e.fillStyle = '#e8ddc0'; e.fillRect(x - r, y, r * 2, 14); kuppel(e, x, y, r * 0.8, '#7aa888', { art: 'helm' }); });
            }), 0, 0);
            // Wellenlinien im Wasser
            c.strokeStyle = 'rgba(210,235,235,.4)'; c.lineWidth = 1.4;
            for (let r = 0; r < 9; r++) { const yy = 230 + r * r * 5 + r * 14, w = 160 + r * 52; c.beginPath(); for (let x = 512 - w / 2; x < 512 + w / 2; x += 30) { const o = Math.sin(t * 1.4 + r + x * 0.02) * 3; c.moveTo(x, yy + o); c.quadraticCurveTo(x + 7, yy - 5 + o, x + 15, yy + o); } c.stroke(); }
            // Lichtkreuz von oben
            c.globalAlpha = ra; [0.12, 0.08, 0.05].forEach((a, i) => { c.fillStyle = `rgba(255,248,190,${a * 1.4})`; c.beginPath(); c.moveTo(512, -10); c.lineTo(512 + 300 + i * 60, 460); c.lineTo(512 - 300 - i * 60, 460); c.closePath(); c.fill(); });
            schein(c, 512, 255, 110, '#fff6c0', 0.6); const k = 28 + Math.sin(t * 2) * 1.5; c.fillStyle = '#fff3b0'; c.fillRect(512 - 3.5, 255 - k, 7, k * 2); c.fillRect(512 - k * 0.6, 255 - k * 0.5, k * 1.2, 7); c.globalAlpha = 1;
            // Priester am Ufer links
            const ps = [[196, 392, 212, '#e8d070'], [292, 372, 186, '#f2ead2']];
            ps.forEach(([x, y, h, fa], i) => { nimbus(c, x + 2, y - h * 1.0 + 8, 18); figur(c, x, y, h, { gewand: 'robe', farbe: fa, farbe2: ZIN, umhang: i ? undefined : ZIN, bart: '#5a3a1a', arme: i ? 'hoch' : 'zeigt', blick: 1, hand: i ? undefined : (g) => { g.fillStyle = GOLD; g.fillRect(-0.01, -0.22, 0.02, 0.26); g.fillRect(-0.06, -0.17, 0.12, 0.02); } }); });
            // Fürst am rechten Ufer
            figur(c, 842, 404, 180, { gewand: 'kaftan', farbe: '#a6341f', farbe2: GOLD, umhang: LAPIS, kopf: 'krone', bart: '#6a4423', arme: 'gefaltet', blick: -1 });
            // Menschen im Wasser: reihenweise hinein; nach jeder Reihe deckt ein Wasserstreifen die Beine zu
            const reihen = [
                [[470, 336, 92, 0], [548, 340, 66, 1], [600, 334, 92, 3]],
                [[420, 392, 130, 2], [530, 398, 134, 7], [640, 394, 128, 8]],
                [[330, 470, 176, 5], [500, 466, 172, 4], [690, 468, 170, 6]],
            ];
            reihen.forEach((row) => {
                row.forEach(([x, y, h, i]) => figur(c, x, y, h, { gewand: i % 3 === 0 ? 'kleid' : 'hemd', frau: i % 3 === 0, farbe: ['#c9a24a', '#7a8a5a', '#a03a2a', '#e8dcc0', '#6a7aa0', '#b56a3a', '#d8d0b8', '#8a5a7a', '#5a8a7a'][i], farbe2: ZIN, kopf: i % 3 === 0 ? 'tuch' : undefined, kopfFarbe: '#efe2bd', arme: (i + Math.floor(t * 0.3)) % 2 ? 'hoch' : 'gefaltet', haar: ['#4a3323', '#c9a060', '#2a1a10'][i % 3], blick: x > 512 ? -1 : 1, gang: undefined }));
                const wy = row[0][1] - row[0][2] * 0.36;
                c.save(); c.beginPath(); c.moveTo(420, 205); c.lineTo(610, 205); c.lineTo(900, 576); c.lineTo(120, 576); c.closePath(); c.clip();
                c.fillStyle = verlauf(c, 0, 205, 0, 576, [[0, 'rgba(63,127,143,.93)'], [1, 'rgba(42,95,122,.97)']]); c.beginPath(); c.moveTo(0, wy);
                for (let x = 0; x <= B; x += 16) c.lineTo(x, wy + Math.sin(x * 0.05 + t * 2 + wy) * 2.4); c.lineTo(B, 600); c.lineTo(0, 600); c.closePath(); c.fill();
                c.strokeStyle = 'rgba(225,244,244,.7)'; c.lineWidth = 1.6; c.beginPath(); for (let x = 0; x <= B; x += 16) { const yy = wy + Math.sin(x * 0.05 + t * 2 + wy) * 2.4; x ? c.lineTo(x, yy) : c.moveTo(x, yy); } c.stroke(); c.restore();
            });
        });
        ikonenbrett(c);
    },

    sofiya(c, t) {
        goldgrund(c);
        const f = weich(-1.6, 3.6, t), cx = 600, bas = 452;
        kamera(c, { x: 560, y: 300 - weich(0, 12, t) * 10, zoom: 1.0 + weich(0, 12, t) * 0.07 }, () => {
            schein(c, cx, 250, 420, '#fff2b8', 0.55);
            c.save(); c.translate(cx, bas + 10); c.scale(1.22, 1.22); c.translate(-cx, -bas - 10); c.beginPath(); c.rect(0, lerp(bas + 10, -60, f), B, 700); c.clip();
            const streifen = (x1, x2, y1, y2) => { c.fillStyle = '#f0e4c6'; c.fillRect(x1, y1, x2 - x1, y2 - y1); c.fillStyle = '#d9a283'; for (let y = y1 + 6; y < y2; y += 12) c.fillRect(x1, y, x2 - x1, 6); c.strokeStyle = mitAlpha(DUNKEL, 0.7); c.lineWidth = 2; c.strokeRect(x1, y1, x2 - x1, y2 - y1); };
            const fenster = (x, y, w, h) => { c.fillStyle = '#2a2230'; c.beginPath(); c.roundRect(x - w / 2, y, w, h, [w / 2, w / 2, 0, 0]); c.fill(); c.strokeStyle = '#fff6dc'; c.lineWidth = 2; c.stroke(); };
            const trommel = (x, yu, w, h, r, hh) => { c.fillStyle = '#f0e4c6'; c.fillRect(x - w / 2, yu - h, w, h); c.strokeStyle = mitAlpha(DUNKEL, 0.7); c.lineWidth = 2; c.strokeRect(x - w / 2, yu - h, w, h); for (let k = 0; k < 3; k++) fenster(x - w * 0.3 + k * w * 0.3, yu - h * 0.8, w * 0.14, h * 0.55); kuppel(c, x, yu - h, r, '#6aa08a', { art: 'helm', kreuzFarbe: GOLD }); };
            streifen(cx - 230, cx + 230, 366, bas);
            streifen(cx - 180, cx + 180, 306, 366);
            [-190, -150, -110, -70, 70, 110, 150, 190].forEach(d => fenster(cx + d, 388, 24, 50)); [-120, -60, 0, 60, 120].forEach(d => fenster(cx + d, 328, 22, 30));
            c.fillStyle = '#4a2a16'; c.beginPath(); c.roundRect(cx - 24, bas - 66, 48, 66, [24, 24, 0, 0]); c.fill(); c.strokeStyle = GOLD; c.lineWidth = 3; c.stroke();
            [-210, 210].forEach(d => trommel(cx + d, 366, 34, 26, 17, 0));
            [-150, 150].forEach(d => trommel(cx + d, 306, 46, 44, 24, 0));
            [-86, 86].forEach(d => trommel(cx + d, 306, 36, 32, 19, 0));
            trommel(cx, 306, 78, 108, 44, 0);
            c.restore();
            // Fürst Jaroslaw mit Kirchenmodell
            const ya = Math.sin(t * 1.4) * 2;
            figur(c, 190, 470, 292, { gewand: 'kaftan', farbe: '#7a2a2a', farbe2: GOLD, umhang: LAPIS, kopf: 'krone', bart: '#5a3a1a', haar: '#5a3a1a', armV: [0.3, -0.72 + ya * 0.004], armH: [0.12, -0.6], blick: 1,
                hand: (g) => { g.save(); g.translate(0.02, -0.08); g.fillStyle = '#f0e4c6'; g.fillRect(-0.09, -0.07, 0.18, 0.07); g.strokeStyle = DUNKEL; g.lineWidth = 0.008; g.strokeRect(-0.09, -0.07, 0.18, 0.07); g.fillRect(-0.045, -0.13, 0.09, 0.06); g.strokeRect(-0.045, -0.13, 0.09, 0.06); g.fillStyle = '#6aa08a'; g.beginPath(); g.arc(0, -0.13, 0.045, Math.PI, 0); g.fill(); g.fillStyle = GOLD; g.fillRect(-0.004, -0.2, 0.008, 0.07); g.restore(); } });
            for (let i = 0; i < 6; i++) { const a = (t * 0.7 + i * 0.37) % 2.2, x = cx + (i - 2.5) * 22, y = 120 - a * 14; if (f > 0.9) { c.globalAlpha = Math.sin(a / 2.2 * Math.PI) * 0.8; fuenfglanz(c, x, y, 7); c.globalAlpha = 1; } }
        });
        ikonenbrett(c);
        function fuenfglanz(g, x, y, r) { linie(g, [[x - r, y], [x + r, y]], '#fffbe0', 1.6); linie(g, [[x, y - r], [x, y + r]], '#fffbe0', 1.6); }
    },

    bukvy(c, t) {
        const f = weich(0, 12, t), sch = rampe(1, 9, t) * 7.99, n = Math.floor(sch);
        kamera(c, { x: 480 + f * 20, y: 300, zoom: 1.0 + f * 0.16 }, () => {
            c.drawImage(ebene('kre-skript-bg', e => {
                e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, '#4a2c1a'], [1, '#2a170d']]); e.fillRect(0, 0, B, H);
                // Rundbogenfenster mit Abendgold
                e.beginPath(); e.roundRect(700, 70, 170, 280, [85, 85, 0, 0]); e.fillStyle = verlauf(e, 0, 70, 0, 350, [[0, '#f6d870'], [1, '#d9902a']]); e.fill(); e.strokeStyle = '#7a5a30'; e.lineWidth = 8; e.stroke();
                e.strokeStyle = '#7a5a30'; e.lineWidth = 5; e.beginPath(); e.moveTo(785, 70); e.lineTo(785, 350); e.moveTo(700, 190); e.lineTo(870, 190); e.stroke();
                // Regale mit Büchern
                e.fillStyle = '#3a2214'; e.fillRect(40, 90, 280, 12); e.fillRect(40, 200, 280, 12); e.fillRect(40, 310, 280, 12);
                const z = zufall(12); [90, 200, 310].forEach(y => { let x = 48; while (x < 300) { const w = z(14, 26), h = z(60, 96), fa = ['#7a2a1c', '#2a5a4a', '#5a3a1a', '#8a6a2a', '#3a3a6a'][Math.floor(z(0, 5))]; e.fillStyle = fa; e.fillRect(x, y - h, w, h); e.fillStyle = GOLD; e.fillRect(x + 2, y - h + 10, w - 4, 3); e.fillRect(x + 2, y - 14, w - 4, 3); x += w + 2; } });
                e.fillStyle = '#1e100a'; e.fillRect(0, 440, B, 140);
            }), 0, 0);
            schein(c, 785, 200, 260, '#ffd070', 0.35);
            // Hintergrundmönch am Regal
            figur(c, 150, 440, 215, { gewand: 'robe', farbe: '#3a2a22', farbe2: '#6a4a2a', kopf: 'tuch', kopfFarbe: '#2a1c16', bart: '#8a7a6a', arme: 'vor', blick: 1 });
            c.save(); c.translate(70, 0);
            c.fillStyle = '#6a4424'; c.beginPath(); c.moveTo(380, 330); c.lineTo(790, 330); c.lineTo(830, 470); c.lineTo(340, 470); c.closePath(); c.fill(); c.strokeStyle = '#2a1408'; c.lineWidth = 3; c.stroke();
            c.fillStyle = '#3a2210'; c.fillRect(350, 470, 20, 110); c.fillRect(800, 470, 20, 110);
            // Buch
            c.save(); c.translate(580, 400); c.fillStyle = '#f1e4bc'; c.beginPath(); c.moveTo(-190, -64); c.lineTo(190, -64); c.lineTo(214, 40); c.lineTo(-214, 40); c.closePath(); c.fill(); c.strokeStyle = '#6a4a22'; c.lineWidth = 3; c.stroke();
            c.strokeStyle = 'rgba(90,60,20,.5)'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(0, -64); c.lineTo(0, 40); c.stroke();
            c.strokeStyle = 'rgba(90,60,20,.28)'; c.lineWidth = 1; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(14, -48 + i * 14); c.lineTo(170 + i * 3, -48 + i * 14); c.stroke(); }
            kreis(c, -148, -22, 22, mitAlpha(GOLD, 0.28), 22);
            const buch = ['А', 'Б', 'В', 'Г', 'Д', 'Е', 'Ж', 'З'];
            for (let i = 0; i < 8; i++) { const sp = i % 4, ze = Math.floor(i / 4), x = -170 + sp * 34, y = -22 + ze * 42; if (i < n) { c.globalAlpha = 1; schrift(c, buch[i], x + 22, y, 30, i === 0 ? ZIN : '#2a1a10', { font: '"PT Serif"', dick: 700 }); } else if (i === n) { c.globalAlpha = sch - n; schrift(c, buch[i], x + 22, y, 30, '#2a1a10'); c.globalAlpha = 1; } }
            c.globalAlpha = 1; c.restore();
            c.restore();
            // Schreiber links neben dem Pult
            figur(c, 350, 506, 306, { gewand: 'robe', farbe: '#2a1c16', farbe2: '#8a6a3a', kopf: 'tuch', kopfFarbe: '#1c120e', bart: '#9a8a7a', armV: [0.43 + (n % 4) * 0.055 + Math.sin(t * 6) * 0.008, -0.37 + Math.floor(n / 4) * 0.137 + Math.sin(t * 9) * 0.006], armH: [0.1, -0.42], blick: 1, hand: (g) => { linie(g, [[0, 0.01], [0.05, -0.17]], '#f2ead2', 0.012); linie(g, [[0.03, -0.1], [0.01, -0.14]], '#d8d0b8', 0.02); } });
            // Kerze
            c.fillStyle = '#6a4a22'; c.fillRect(902, 360, 8, 120); c.fillStyle = '#e8d8a0'; c.fillRect(897, 320, 18, 46); schein(c, 906, 300, 160, '#ffb050', 0.55 + 0.1 * Math.sin(t * 10)); feuer(c, 906, 322, 26, t, 3);
            c.fillStyle = 'rgba(255,160,60,.08)'; c.fillRect(0, 0, B, H);
        });
        ikonenbrett(c);
    },
};

export default { id: 'kreshchenie', plakat: { szene: 'kreshchenie', t: 6 }, szenen };
