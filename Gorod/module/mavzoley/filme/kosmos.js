// Film „Der Mensch im Weltall“ (1961): Raumfahrtplakat der 60er – satte Flächen, Raster, Strahlen, Sterne.
import { B, H, klemm, lerp, weich, rampe, zufall, misch, dunkler, heller, mitAlpha, verlauf, schein, ebene, kamera, vieleck, linie, kreis, rund, schrift,
    huegel, sterne, rauch, figur, menge, korn, vignette, fuenfstern, wolken } from './pinsel.js';

const PI2 = Math.PI * 2;
const P = { nacht: '#0d1b44', tief: '#08122e', blau: '#1f4d9c', hell: '#5d8fd6', rot: '#d8372a', gelb: '#f3b83a', creme: '#f2e6c8', orange: '#ee7a2c', gruen: '#3c8a5a', papier: '#e9dcb8' };

// Halbtonraster: Punktgitter, dessen Größe von f(x, y) (0…1) abhängt
function raster(c, x, y, w, h, schritt, farbe, f, alpha = 1) {      // gemalt wird einmal, danach nur kopiert
    const e = ebene('kos-r' + [x, y, w, h, schritt, farbe, alpha].join('_'), (k) => rasterRoh(k, 0, 0, w, h, schritt, farbe, (px, py) => f(px + x, py + y), alpha), w, h);
    c.drawImage(e, x, y);
}
function rasterRoh(c, x, y, w, h, schritt, farbe, f, alpha = 1) {
    c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); c.fillStyle = farbe; c.globalAlpha = alpha; c.beginPath();
    for (let j = 0; j * schritt < h + schritt; j++) for (let i = 0; i * schritt < w + schritt; i++) {
        const px = x + i * schritt + (j % 2) * schritt / 2, py = y + j * schritt, r = f(px, py) * schritt * 0.55;
        if (r > 0.3) { c.moveTo(px + r, py); c.arc(px, py, r, 0, PI2); }
    }
    c.fill(); c.restore();
}
function strahlen(c, x, y, n, laenge, drehung, farbe, alpha) {      // abwechselnde Keile, wie auf dem Plakat
    c.save(); c.fillStyle = mitAlpha(farbe, alpha);
    for (let i = 0; i < n; i += 2) { const a0 = drehung + i / n * PI2, a1 = drehung + (i + 1) / n * PI2; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(a0) * laenge, y + Math.sin(a0) * laenge); c.lineTo(x + Math.cos(a1) * laenge, y + Math.sin(a1) * laenge); c.fill(); }
    c.restore();
}
function erde(c, x, y, r, t, { tempo = 0.05, rand = '#9fd0ff' } = {}) {      // Scheibe einmal gemalt; nur die Wolken ziehen
    const e = ebene('kos-erde' + Math.round(r), (k) => {
        k.beginPath(); k.arc(r, r, r, 0, PI2); k.clip();
        k.fillStyle = verlauf(k, 0, 0, 2 * r, 2 * r, [[0, '#2f78d8'], [1, '#0f3478']]); k.fillRect(0, 0, 2 * r, 2 * r);
        const z = zufall(31); k.fillStyle = '#4f9c5c';
        for (let i = 0; i < 9; i++) {
            const bx = z(0.1, 1.9) * r, by = r + z(-0.8, 0.8) * r, s = z(0.14, 0.34) * r;
            k.beginPath(); k.moveTo(bx, by - s * 0.5);
            k.bezierCurveTo(bx + s * 0.9, by - s * 0.8, bx + s * 1.3, by + s * 0.1, bx + s * 0.4, by + s * 0.6); k.bezierCurveTo(bx, by + s * 0.9, bx - s * 0.9, by + s * 0.4, bx - s * 0.6, by - s * 0.1); k.closePath(); k.fill();
        }
        k.fillStyle = verlauf(k, 0, 0, 1.6 * r, 1.6 * r, [[0, 'rgba(255,255,255,.18)'], [0.55, 'rgba(255,255,255,0)'], [1, 'rgba(0,0,0,.35)']]); k.fillRect(0, 0, 2 * r, 2 * r);
    }, 2 * r, 2 * r);
    const vx = Math.max(0, x - r), vy = Math.max(0, y - r), vw = Math.min(B, x + r) - vx, vh = Math.min(H, y + r) - vy;      // nur der sichtbare Teil
    if (vw > 0 && vh > 0) c.drawImage(e, vx - (x - r), vy - (y - r), vw, vh, vx, vy, vw, vh);
    const z = zufall(33); c.fillStyle = 'rgba(255,255,255,.55)'; c.beginPath();
    for (let i = 0; i < 9; i++) {
        const dy = z(-0.85, 0.85) * r, half = Math.sqrt(r * r - dy * dy) * 0.96, cw = Math.min(z(0.1, 0.28) * r, half * 0.5), px = Math.sin(t * tempo * (0.6 + z(0, 0.8)) * 6 + z(0, 6)) * (half - cw);
        c.moveTo(x + px + cw, y + dy); c.ellipse(x + px, y + dy, cw, cw * 0.17, 0, 0, PI2);
    }
    c.fill();
    c.strokeStyle = rand; c.lineWidth = Math.max(2, r * 0.012); c.globalAlpha = 0.9; c.beginPath(); c.arc(x, y, r + 1, Math.PI * 1.05, Math.PI * 1.95); c.stroke(); c.globalAlpha = 1;
}
function kugelSputnik(c, x, y, r, t) {
    for (let i = 0; i < 4; i++) {      // vier lange Antennen nach hinten (links)
        const a = Math.PI + (i - 1.5) * 0.17 + Math.sin(t * 0.9) * 0.01;
        linie(c, [[x + Math.cos(a) * r * 0.9, y + Math.sin(a) * r * 0.9], [x + Math.cos(a) * r * 8, y + Math.sin(a) * r * 8]], P.creme, Math.max(1.2, r * 0.05));
    }
    kreis(c, x, y, r, '#c9ccd0');
    c.beginPath(); c.arc(x, y, r, 0, PI2); c.fillStyle = verlauf(c, x - r, y - r, x + r, y + r, [[0, '#ffffff'], [0.4, '#cfd3d8'], [1, '#5e6670']]); c.fill();
    c.strokeStyle = 'rgba(40,50,70,.45)'; c.lineWidth = r * 0.04; c.beginPath(); c.arc(x, y, r * 0.99, 0, PI2); c.stroke(); c.beginPath(); c.ellipse(x, y, r, r * 0.18, 0, 0, PI2); c.stroke();
}
function rakete(c, x, y, h, t, { feuerAn = 0 } = {}) {      // Fuß (x, y); h = Gesamthöhe; Wostok: Kern und vier Booster, Booster laufen spitz zusammen
    const w = h * 0.045;
    const bst = (dx, s) => {
        c.beginPath(); c.moveTo(x + dx * (w * 2.1) - w * 0.8, y); c.lineTo(x + dx * (w * 2.1) + w * 0.8, y); c.lineTo(x + dx * w * 0.5 + w * 0.2, y - h * 0.52); c.lineTo(x + dx * w * 0.5 - w * 0.2, y - h * 0.52); c.closePath();
        c.fillStyle = s; c.fill();
    };
    bst(-1, '#b9bcc2'); bst(1, '#8a8f98');
    // Kern
    c.beginPath(); c.moveTo(x - w * 0.62, y); c.lineTo(x + w * 0.62, y); c.lineTo(x + w * 0.5, y - h * 0.64); c.lineTo(x - w * 0.5, y - h * 0.64); c.closePath();
    c.fillStyle = verlauf(c, x - w, 0, x + w, 0, [[0, '#f4f0e6'], [0.6, '#cfcbc0'], [1, '#8a8a84']]); c.fill();
    c.beginPath(); c.moveTo(x - w * 0.5, y - h * 0.64); c.lineTo(x + w * 0.5, y - h * 0.64); c.lineTo(x + w * 0.4, y - h * 0.86); c.quadraticCurveTo(x, y - h * 1.02, x - w * 0.4, y - h * 0.86); c.closePath();
    c.fillStyle = verlauf(c, x - w, 0, x + w, 0, [[0, '#ffffff'], [0.6, '#dad6cb'], [1, '#8a8a84']]); c.fill();
    c.fillStyle = P.rot; c.fillRect(x - w * 0.5, y - h * 0.5, w, h * 0.03); c.fillRect(x - w * 0.55, y - h * 0.2, w * 1.1, h * 0.025);
    schrift(c, 'СССР', x, y - h * 0.38, h * 0.026, P.rot, { font: 'Manrope', dick: 800, sperr: 1 });
    bst(-0.0001, 'rgba(0,0,0,0)');
    // Booster vorn (links/rechts zu sehen)
    c.beginPath(); c.moveTo(x - w * 2.9, y); c.lineTo(x - w * 1.3, y); c.lineTo(x - w * 0.55, y - h * 0.5); c.lineTo(x - w * 0.8, y - h * 0.5); c.closePath(); c.fillStyle = '#d6d3c9'; c.fill();
    c.beginPath(); c.moveTo(x + w * 2.9, y); c.lineTo(x + w * 1.3, y); c.lineTo(x + w * 0.55, y - h * 0.5); c.lineTo(x + w * 0.8, y - h * 0.5); c.closePath(); c.fillStyle = '#a7a8a8'; c.fill();
    if (feuerAn > 0) {
        const f = feuerAn;
        [[-1.9, 0.9], [0, 1.2], [1.9, 0.9]].forEach(([dx, g], i) => {
            const fl = h * 0.5 * f * g * (0.9 + 0.12 * Math.sin(t * 30 + i * 2));
            c.beginPath(); c.moveTo(x + dx * w - w * 0.75, y); c.quadraticCurveTo(x + dx * w - w * 0.4, y + fl * 0.6, x + dx * w, y + fl); c.quadraticCurveTo(x + dx * w + w * 0.4, y + fl * 0.6, x + dx * w + w * 0.75, y); c.closePath();
            c.fillStyle = verlauf(c, 0, y, 0, y + fl, [[0, '#fff6c8'], [0.35, P.gelb], [1, 'rgba(238,122,44,0)']]); c.fill();
        });
        schein(c, x, y + h * 0.05, h * 0.5 * f, P.orange, 0.5);
    }
}
function titel(c, text, x, y, groesse, farbe = P.creme, aus = 'left') { schrift(c, text, x, y, groesse, farbe, { font: '"Playfair Display"', dick: 800, aus, sperr: 3 }); }

export default {
    id: 'kosmos',
    plakat: { szene: 'start', t: 7 },
    szenen: {
        // ---------------------------------------------------------------- Tauwetter
        otepel(c, t) {
            const bg = ebene('kos-otepel', (e) => {
                e.fillStyle = verlauf(e, 0, 0, 0, 380, [[0, '#46678f'], [0.55, '#e7c788'], [1, '#f6e2a8']]); e.fillRect(0, 0, B, 392);
                huegel(e, 372, 22, 8, '#8d9fb0', 0, 1.7); huegel(e, 386, 12, 12, '#6b7f94', 120, 1.2);
                e.fillStyle = verlauf(e, 0, 384, 0, 576, [[0, '#dcebf0'], [1, '#bcd3de']]); e.fillRect(0, 384, B, 200);
                const z = zufall(6);
                for (let i = 0; i < 34; i++) { const x = z(-40, B), y = 392 + z(0, 180), w = z(60, 190), h = (y - 380) * 0.14 + 4; vieleck(e, [[x, y], [x + w * 0.5, y - h * 0.7], [x + w, y], [x + w * 0.55, y + h]], i % 3 ? '#e8f2f4' : '#b7d0dc'); }
            });
            const sx = 600, sy = 300, ph = t * 0.05;
            c.drawImage(bg, 0, 0);
            // Sonne mit Strahlen, die langsam aufgeht
            const hoch = weich(0, 8, t), cy = lerp(430, 300, hoch);
            c.save(); c.beginPath(); c.rect(0, 0, B, 384); c.clip();
            strahlen(c, sx, cy, 28, 1200, ph, '#fff3c0', 0.22);
            kreis(c, sx, cy, 150, '#f8cf6a'); kreis(c, sx, cy, 112, '#ffe49a'); kreis(c, sx, cy, 70, '#fff3c8');
            c.restore();
            // Wasserlache wächst
            const pf = weich(2, 14, t);
            c.save(); c.beginPath(); c.rect(0, 384, B, 200); c.clip();
            c.fillStyle = verlauf(c, 0, 400, 0, 520, [[0, '#6aa8d0'], [1, '#2d6a98']]); c.beginPath(); c.ellipse(560, 424, 90 + 380 * pf, 10 + 26 * pf, 0, 0, PI2); c.fill();
            c.fillStyle = mitAlpha('#fff3c0', 0.5); c.beginPath(); c.ellipse(sx - 10 + Math.sin(t) * 6, 424 + 4 * pf, 30 + 80 * pf, 2 + 4 * pf, 0, 0, PI2); c.fill();
            // Risse im Eis
            const risse = [[[120, 430], [210, 452], [250, 500]], [[860, 420], [780, 460], [700, 500]], [[420, 520], [480, 490], [540, 470]]];
            risse.forEach((r, i) => { const k = weich(1 + i, 6 + i, t), pts = r.slice(0, 1).concat(r.slice(1).map(([x, y], j) => [lerp(r[0][0], x, Math.min(1, k * 3 - j * 0)), lerp(r[0][1], y, Math.min(1, k * 3))])); linie(c, pts, '#3d6f94', 3); });
            c.restore();
            // Eisschollen treiben im Wasser
            [[430, 420, 0], [650, 430, 1.5], [540, 438, 3]].forEach(([x, y, p]) => { const o = Math.sin(t * 0.5 + p) * 12 * pf; vieleck(c, [[x + o, y], [x + o + 46, y - 8], [x + o + 80, y + 2], [x + o + 40, y + 12]], '#f3fafb', null); });
            // Menschen gehen in die Sonne
            const lauf = weich(0, 14, t);
            [[0, 0.8, 120], [1, 1, 170], [2, 0.9, 150], [3, 1.1, 190], [4, 0.85, 140]].forEach(([i, s, hh]) => {
                const x = lerp(-60 - i * 120, 140 + i * 125, lauf), y = 456 + (i % 2) * 8;
                figur(c, x, y, hh, { silhouette: '#12244f', gewand: i % 2 ? 'mantel' : 'anzug', kopf: i % 3 === 0 ? 'schiebermuetze' : (i === 2 ? 'tuch' : null), frau: i === 2, gang: t * 4 + i * 1.7, blick: 1 });
            });
            // Birke mit knospendem Laub
            const b = weich(4, 14, t); c.save(); c.translate(0, 0);
            linie(c, [[930, 470], [938, 360], [926, 270]], '#f4efe2', 9); linie(c, [[935, 400], [980, 340], [996, 300]], '#f4efe2', 5); linie(c, [[932, 340], [880, 290], [868, 250]], '#f4efe2', 4);
            const z2 = zufall(15); for (let i = 0; i < 26; i++) { const px = 870 + z2(0, 130), py = 250 + z2(0, 130); c.globalAlpha = b; kreis(c, px, py, 7 * b + 1, i % 2 ? '#8fc060' : '#b6d878'); } c.globalAlpha = 1; c.restore();
            // Plakatrand und Jahr
            raster(c, 0, 0, B, 120, 9, P.nacht, (x, y) => 1 - y / 120, 0.25);
            titel(c, '1953 – 1956', 56, 64, 34, '#13264f');
            vignette(c, 0.25, '#2a1a08'); korn(c, t, 0.035);
        },

        // ---------------------------------------------------------------- Sputnik 1957
        sputnik(c, t) {
            const bg = ebene('kos-sputnik', (e) => {
                e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, P.tief], [1, P.nacht]]); e.fillRect(0, 0, B, H);
                const z = zufall(4); e.fillStyle = '#fff'; for (let i = 0; i < 150; i++) { e.globalAlpha = z(0.3, 0.95); const s = z(0.8, 2.4); e.fillRect(z(0, B), z(0, 420), s, s); } e.globalAlpha = 1;
                raster(e, 0, 330, B, 250, 10, '#2a56a8', (x, y) => Math.max(0, (y - 330) / 250), 0.6);
            });
            c.drawImage(bg, 0, 0);
            erde(c, 512, 1180, 780, t, { tempo: 0.012 });
            schein(c, 512, 460, 380, '#7db8ff', 0.22);
            const ell = (a) => [512 + Math.cos(a) * 760, 1180 + Math.sin(a) * 890];
            c.strokeStyle = mitAlpha(P.creme, 0.5); c.lineWidth = 2; c.setLineDash([10, 10]); c.beginPath(); for (let a = 1.25 * Math.PI; a <= 1.75 * Math.PI; a += 0.02) { const [x, y] = ell(a); a === 1.25 * Math.PI ? c.moveTo(x, y) : c.lineTo(x, y); } c.stroke(); c.setLineDash([]);
            const a = lerp(Math.PI * 1.27, Math.PI * 1.73, weich(0, 18, t)), [sx, sy] = ell(a);
            for (let i = 0; i < 4; i++) { const u = (t * 0.7 + i / 4) % 1; c.strokeStyle = mitAlpha(P.gelb, 0.75 * (1 - u)); c.lineWidth = 3; c.beginPath(); c.arc(sx, sy, 26 + u * 190, 0, PI2); c.stroke(); }
            for (let i = 0; i < 3; i++) { const u = (t * 0.5 + i / 3) % 1; c.strokeStyle = mitAlpha(P.rot, 0.55 * (1 - u)); c.lineWidth = 2.5; c.beginPath(); c.arc(sx, sy, 70 + u * 280, 0.55, 2.55); c.stroke(); }
            kugelSputnik(c, sx, sy, 24, t);
            rund(c, 52, 46, 12, 64, 0, P.rot); titel(c, 'СПУТНИК', 80, 64, 40); schrift(c, '4.10.1957', 82, 106, 24, P.gelb, { aus: 'left', font: 'Manrope', dick: 800, sperr: 4 });
            raster(c, 0, 0, B, 180, 9, P.tief, (x, y) => 1 - y / 180, 0.2);
            vignette(c, 0.3); korn(c, t, 0.04);
        },

        // ---------------------------------------------------------------- Start 12. April 1961
        start(c, t) {
            const t0 = 3.2, ab = Math.max(0, t - t0), hoehe = 14 * ab * ab * 1.0;      // Höhe der Rakete über dem Boden (Punkte)
            const bg = ebene('kos-start', (e) => {
                // Steppe im Abendlicht, weites Feld
                e.fillStyle = verlauf(e, 0, 0, 0, 470, [[0, '#1e3f86'], [0.55, '#d9774a'], [1, '#f8c36a']]); e.fillRect(0, 0, B, 470);
                e.fillStyle = verlauf(e, 0, 470, 0, 700, [[0, '#d4a45a'], [1, '#8d6a3a']]); e.fillRect(0, 470, B, 130);
                huegel(e, 478, 6, 3, '#b98a4c', 0, 3);
            });
            const camY = Math.min(288, 470 - 120 - hoehe * 0.9) - 0;
            const camy = Math.min(288, camY + 0);
            const cy = Math.min(288, 470 - 190 - hoehe * 0.95);
            kamera(c, { x: 512, y: cy, zoom: 1 }, (k) => {
                // Himmel über der Szene: verlängert nach oben
                const alt = hoehe;
                k.fillStyle = verlauf(k, 0, -4000, 0, 0, [[0, '#050b22'], [1, '#1e3f86']]); k.fillRect(-100, -30000, B + 200, 30010);
                k.drawImage(bg, 0, 0);
                // Gantry-Gittertürme links und rechts, öffnen sich
                const auf = weich(0.5, 3, t);
                const turm = (x, sgn) => {
                    k.fillStyle = '#3b3f4c'; k.fillRect(x - 9, 160, 18, 320);
                    for (let i = 0; i < 12; i++) { linie(k, [[x - 9, 170 + i * 26], [x + 9, 196 + i * 26]], '#3b3f4c', 2); linie(k, [[x + 9, 170 + i * 26], [x - 9, 196 + i * 26]], '#3b3f4c', 2); }
                    k.save(); k.translate(x, 330); k.rotate(sgn * auf * 0.62); linie(k, [[0, 0], [sgn * -78, 0]], '#4a4e5c', 8); linie(k, [[sgn * -78, 0], [sgn * -78, -28]], '#4a4e5c', 6); k.restore();
                };
                turm(405, -1); turm(619, 1);
                // Bodenplatte
                vieleck(k, [[300, 480], [724, 480], [790, 540], [240, 540]], '#585c6a');
                rakete(k, 512, 478 - hoehe, 360, t, { feuerAn: t > t0 - 0.7 ? Math.min(1, (t - t0 + 0.7) * 1.5) : 0 });
                // Startrauch: Wolken, die seitlich wegziehen
                if (t > t0 - 0.7) {
                    const z = zufall(8), tt = t - t0 + 0.7;
                    for (let i = 0; i < 32; i++) {
                        const s = i % 2 ? 1 : -1, u = klemm(tt * 0.18 - i * 0.012), x = 512 + s * (30 + u * (140 + z(0, 330))), y = 484 - u * z(10, 110) - (i % 5) * 4, r = (26 + z(0, 40)) * (0.6 + u);
                        k.globalAlpha = 0.85 * (1 - u * 0.6) * klemm(tt * 3 - i * 0.05); kreis(k, x, y, r, i % 3 ? '#efe2c4' : '#d6bf94', r * 0.55);
                    }
                    k.globalAlpha = 1;
                }
                // Gedenkstern/Fahnen am Rand
            });
            // Sterne und Schrift, wenn die Rakete steigt
            const st = weich(5, 12, t); if (st > 0) { c.globalAlpha = st * 0.9; sterne(c, t, 90, 14, 330); c.globalAlpha = 1; }
            const tx = weich(4, 5, t) * (1 - weich(10, 12, t));
            if (tx > 0) { c.globalAlpha = tx; titel(c, 'Поехали!', 56, 84, 60, P.creme, 'left'); schrift(c, '12.4.1961', 58, 132, 26, P.gelb, { font: 'Manrope', dick: 800, sperr: 6, aus: 'left' }); c.globalAlpha = 1; }
            vignette(c, 0.3); korn(c, t, 0.03);
        },

        // ---------------------------------------------------------------- Gagarin im Orbit
        orbit(c, t) {
            const bg = ebene('kos-orbit', (e) => {
                e.fillStyle = P.tief; e.fillRect(0, 0, B, H);
                const z = zufall(22); e.fillStyle = '#fff'; for (let i = 0; i < 180; i++) { e.globalAlpha = z(0.3, 0.95); const s = z(0.8, 2.6); e.fillRect(z(0, B), z(0, H), s, s); } e.globalAlpha = 1;
            });
            const cx = 292, cy = 280, R = 195;
            // Maske: Sternenhimmel mit kreisrundem Loch und Rahmen – so braucht das Bullauge keinen Clip
            const maske = ebene('kos-orbit-maske', (e) => {
                e.drawImage(bg, 0, 0); e.globalCompositeOperation = 'destination-out'; e.beginPath(); e.arc(cx, cy, R, 0, PI2); e.fill(); e.globalCompositeOperation = 'source-over';
                e.lineWidth = 26; e.strokeStyle = '#8b929e'; e.beginPath(); e.arc(cx, cy, R + 13, 0, PI2); e.stroke();
                e.lineWidth = 6; e.strokeStyle = '#d6dae0'; e.beginPath(); e.arc(cx, cy, R + 24, 0, PI2); e.stroke(); e.strokeStyle = '#4e5560'; e.beginPath(); e.arc(cx, cy, R + 1, 0, PI2); e.stroke();
                for (let i = 0; i < 16; i++) { const a = i / 16 * PI2; kreis(e, cx + Math.cos(a) * (R + 13), cy + Math.sin(a) * (R + 13), 4.5, '#3a4048'); }
            });
            c.fillStyle = P.tief; c.fillRect(cx - R, cy - R, 2 * R, 2 * R);
            erde(c, cx + 80 - weich(0, 18, t) * 80, cy + 260, 380, t, { tempo: 0.04 });
            schein(c, cx - 110, cy - 150, 160, '#fff6c8', 0.45);
            c.drawImage(maske, 0, 0);
            // Uhr: 108 Minuten
            const ux = 884, uy = 250, ur = 100, m = weich(0, 20, t) * 108;
            c.lineWidth = 16; c.strokeStyle = 'rgba(242,230,200,.18)'; c.beginPath(); c.arc(ux, uy, ur, -Math.PI / 2, Math.PI * 1.5); c.stroke();
            c.strokeStyle = P.rot; c.lineCap = 'round'; c.beginPath(); c.arc(ux, uy, ur, -Math.PI / 2, -Math.PI / 2 + m / 108 * PI2); c.stroke(); c.lineCap = 'butt';
            for (let i = 0; i < 12; i++) { const a = i / 12 * PI2; linie(c, [[ux + Math.cos(a) * (ur - 26), uy + Math.sin(a) * (ur - 26)], [ux + Math.cos(a) * (ur - 38), uy + Math.sin(a) * (ur - 38)]], P.creme, 2); }
            schrift(c, String(Math.floor(m)), ux, uy - 4, 64, P.creme, { font: '"Playfair Display"', dick: 800 }); schrift(c, 'минут', ux, uy + 44, 20, P.gelb, { font: 'Manrope', dick: 800, sperr: 3 });
            // Kosmonaut, schwerelos schwebend, mit Bleistift
            const fy = Math.sin(t * 0.8) * 8;
            c.save(); c.translate(0, fy);
            figur(c, 660, 640, 520, { gewand: 'raumanzug', farbe: '#f0762a', farbe2: P.creme, hose: '#e0661f', kopf: 'raumhelm', haut: '#e9bd98', arme: 'zeigt', blick: -1, stiefel: false });
            c.restore();
            c.save(); c.translate(520, 190 + fy * -1.4); c.rotate(Math.sin(t * 0.9) * 0.4 + 0.3); linie(c, [[-18, 0], [18, 0]], P.gelb, 5); linie(c, [[18, 0], [24, 0]], '#222', 5); c.restore();
            raster(c, 0, 440, B, 140, 9, P.tief, (x, y) => (y - 440) / 140, 0.4);
            vignette(c, 0.3); korn(c, t, 0.03);
        },

        // ---------------------------------------------------------------- Tereschkowa 1963
        tereshkova(c, t) {
            const bg = ebene('kos-tereshk', (e) => {
                e.fillStyle = P.rot; e.fillRect(0, 0, B, H);
                strahlen(e, 400, 380, 32, 1400, 0.1, '#ff8a4a', 0.45);
            });
            c.drawImage(bg, 0, 0);
            const ph = t * 0.025; strahlen(c, 400, 380, 32, 1400, ph, '#ffc27a', 0.14);
            // Erde als großer Kreis unten
            const R = 340, ex = 400, ey = 700;
            erde(c, ex, ey, R, t, { tempo: 0.04, rand: P.creme });
            // Kapsel kreist (Kugel mit Luke)
            const a = lerp(Math.PI * 1.15, Math.PI * 1.85, weich(0, 22, t)), kx = ex + Math.cos(a) * (R + 90), ky = ey + Math.sin(a) * (R + 90) * 0.85;
            c.strokeStyle = mitAlpha(P.creme, 0.6); c.setLineDash([8, 9]); c.lineWidth = 2; c.beginPath(); c.ellipse(ex, ey, R + 90, (R + 90) * 0.85, 0, Math.PI * 1.1, Math.PI * 1.9); c.stroke(); c.setLineDash([]);
            kreis(c, kx, ky, 22, '#d9dadf'); c.beginPath(); c.arc(kx, ky, 22, 0, PI2); c.fillStyle = verlauf(c, kx - 22, ky - 22, kx + 22, ky + 22, [[0, '#fff'], [1, '#6a717c']]); c.fill(); kreis(c, kx - 6, ky - 4, 6, P.nacht); linie(c, [[kx + 20, ky - 6], [kx + 44, ky - 18]], '#d9dadf', 3);
            // Denkmal-Haltung: Kosmonautin auf der rechten Seite, Arm zum Gruß
            const sw = Math.sin(t * 0.9) * 6;
            figur(c, 760, 560 + sw, 480, { gewand: 'raumanzug', farbe: '#f4f0e6', farbe2: P.rot, hose: '#e8e3d6', kopf: 'raumhelm', haut: '#e9bd98', frau: true, arme: 'salut', blick: -1, stiefel: false });
            // Titel
            titel(c, 'ВОСТОК-6', 56, 70, 44); schrift(c, '1963', 58, 118, 34, P.gelb, { font: 'Manrope', dick: 800, aus: 'left', sperr: 6 });
            raster(c, 560, 0, 464, 200, 9, '#8f1c14', (x, y) => 1 - y / 200, 0.35);
            vignette(c, 0.3, '#3a0a06'); korn(c, t, 0.035);
        },

        // ---------------------------------------------------------------- Chruschtschowka
        alltag(c, t) {
            const bg = ebene('kos-alltag', (e) => {
                e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#14275a'], [0.6, '#5a6ea8'], [1, '#e9a46a']]); e.fillRect(0, 0, B, 420);
                const z = zufall(2); e.fillStyle = '#fff'; for (let i = 0; i < 60; i++) { e.globalAlpha = z(0.2, 0.8) * (1 - 0); const s = z(0.8, 2); e.fillRect(z(0, B), z(0, 190), s, s); } e.globalAlpha = 1;
                e.fillStyle = '#2d3550'; e.fillRect(0, 420, B, 160);
                e.fillStyle = '#c8b99a'; e.fillRect(0, 462, B, 120); e.fillStyle = '#a8977a'; e.fillRect(0, 462, B, 5);
            });
            c.drawImage(bg, 0, 0);
            // Raketenspur am Himmel
            const sp = weich(1, 8, t); c.save(); c.globalAlpha = 0.9;
            linie(c, [[110, 330], [260, 220 + 20], [400, 120], [470, 60 + (1 - sp) * 0]].map(([x, y], i, a) => [lerp(a[0][0], x, sp), lerp(a[0][1], y, sp)]), P.creme, 6);
            c.globalAlpha = 0.4; linie(c, [[110, 330], [270, 230], [410, 130]].map(([x, y], i, a) => [lerp(a[0][0], x, sp) + 6, lerp(a[0][1], y, sp) + 10]), P.creme, 14);
            c.restore(); schein(c, lerp(110, 470, sp), lerp(330, 60, sp), 26, '#ffffff', 0.9);
            // Plattenbauten, fünf Stockwerke, drei Blöcke mit Perspektive
            const block = (x, y, b, h, farbe, n, seed) => {
                const z = zufall(seed); c.fillStyle = farbe; c.fillRect(x, y - h, b, h); c.fillStyle = dunkler(farbe, 0.15); c.fillRect(x, y - h - 8, b, 8);
                const ny = 5, nx = n, fw = b / nx;
                for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
                    const an = klemm((t * 1.1 - z(0.3, 8)) * 2), warm = z() < 0.78, fx = x + i * fw + fw * 0.2, fy = y - h + 14 + j * (h - 20) / ny;
                    c.fillStyle = dunkler(farbe, 0.4); c.fillRect(fx, fy, fw * 0.6, (h - 20) / ny - 12);
                    if (warm && an > 0) { c.globalAlpha = an; c.fillStyle = z() < 0.5 ? '#ffd27a' : '#ffe9b0'; c.fillRect(fx + 2, fy + 2, fw * 0.6 - 4, (h - 20) / ny - 16); c.globalAlpha = 1; }
                    if (z() < 0.35) { c.fillStyle = z() < 0.5 ? '#d8372a' : '#e8e8e0'; c.fillRect(fx - 2, fy + (h - 20) / ny - 16, fw * 0.62, 3); }
                }
                // Antennen auf dem Dach
                for (let i = 0; i < 4; i++) { const ax = x + b * (0.15 + i * 0.22); linie(c, [[ax, y - h - 8], [ax, y - h - 38]], '#202638', 2); linie(c, [[ax - 11, y - h - 32], [ax + 11, y - h - 32]], '#202638', 2); linie(c, [[ax - 7, y - h - 24], [ax + 7, y - h - 24]], '#202638', 2); }
            };
            block(30, 470, 330, 280, '#e0d6bc', 7, 1); block(380, 470, 360, 300, '#d4c8aa', 8, 2); block(760, 470, 330, 270, '#e4dcc4', 7, 3);
            // Spielende Kinder, Laternen, Bank
            [[190, 0], [540, 1], [850, 2]].forEach(([x, i]) => { linie(c, [[x, 488], [x, 400]], '#202638', 3); schein(c, x, 396, 70, '#ffd27a', 0.5); });
            [[120, 0.9], [290, 1.1], [470, 1.0], [640, 0.95], [860, 1.05]].forEach(([x, s], i) => {
                const spring = Math.abs(Math.sin(t * 3 + i * 1.3)) * 14 * (i % 2);
                figur(c, x, 520 - spring, 120 * s, { gewand: i % 2 ? 'kleid' : 'hemd', farbe: ['#d8372a', '#3c8a5a', '#f3b83a', '#4a7fd0', '#e0708a'][i], hose: '#2a3558', kopf: i === 1 ? 'schiebermuetze' : null, frau: i % 2 === 1, arme: i % 2 ? 'hoch' : 'unten', gang: i % 2 ? undefined : t * 4 + i, blick: i % 2 ? 1 : -1 });
            });
            titel(c, 'ХРУЩЁВКИ', 56, 64, 38); schrift(c, '1960-е', 60, 108, 26, P.gelb, { font: 'Manrope', dick: 800, aus: 'left', sperr: 5 });
            vignette(c, 0.3, '#0a0a20'); korn(c, t, 0.035);
        },
    },
};
