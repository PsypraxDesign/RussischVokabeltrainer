// Film „Iwan der Schreckliche“ (1547) – Stil: Fresko / Parsuna, dunkles Rot, Gold, Kerzenlicht, Brokat.
import { B, H, kreis, linie, vieleck, figur, kuppel, feuer, schein, ebene, kamera, karte, kartenOrt, zufall, weich, rampe, lerp, klemm, misch, dunkler, heller,
    mitAlpha, verlauf, schrift, rauch, fahne, zinnenmauer, kremlturm, sonne, schnee } from './pinsel.js';

const ROT = '#8a2418', DUNKELROT = '#4a0f10', GOLD = '#d4a843', OCKER = '#b88a42', GRUEN = '#2a4a3a', BLAU = '#2c3f6a', RUSS = '#150d0b';

// ---------- gemeinsame Teile ----------
function freskoRand(c) {
    c.drawImage(ebene('gro-fresko', e => {
        const z = zufall(14);
        e.fillStyle = 'rgba(255,225,170,.06)'; e.fillRect(0, 0, B, H);
        for (let i = 0; i < 900; i++) { e.globalAlpha = z(0.03, 0.1); e.fillStyle = z() < 0.5 ? '#2a1008' : '#f0d8a8'; e.fillRect(z(0, B), z(0, H), z(1, 10), z(1, 4)); }
        e.globalAlpha = 0.28; e.strokeStyle = '#1a0a04'; e.lineWidth = 1;                 // Risse im Putz
        for (let i = 0; i < 40; i++) { let x = z(0, B), y = z(0, H); e.beginPath(); e.moveTo(x, y); for (let k = 0; k < 7; k++) { x += z(-26, 26); y += z(-26, 26); e.lineTo(x, y); } e.stroke(); }
        e.globalAlpha = 1;
        const g = e.createRadialGradient(B / 2, H / 2, H * 0.38, B / 2, H / 2, B * 0.62); g.addColorStop(0, 'rgba(20,6,2,0)'); g.addColorStop(1, 'rgba(20,6,2,.62)'); e.fillStyle = g; e.fillRect(0, 0, B, H);
        // Ornamentband
        e.fillStyle = DUNKELROT; e.beginPath(); e.rect(0, 0, B, H); e.rect(30, 30, B - 60, H - 60); e.fill('evenodd');
        e.strokeStyle = GOLD; e.lineWidth = 2.4; e.strokeRect(30, 30, B - 60, H - 60); e.lineWidth = 1.2; e.strokeRect(8, 8, B - 16, H - 16);
        const blatt = (x, y, r, a) => { e.save(); e.translate(x, y); e.rotate(a); e.beginPath(); e.moveTo(0, 0); e.quadraticCurveTo(r * 0.8, -r * 0.5, r * 1.6, 0); e.quadraticCurveTo(r * 0.8, r * 0.5, 0, 0); e.fillStyle = GOLD; e.fill(); e.restore(); };
        for (let x = 40; x < B - 40; x += 34) [19, H - 19].forEach((y, k) => { blatt(x, y, 7, 0); blatt(x + 17, y, 7, Math.PI); kreis(e, x + 8, y, 2, '#e8c870'); });
        for (let y = 40; y < H - 40; y += 34) [19, B - 19].forEach(x => { blatt(x, y, 7, Math.PI / 2); blatt(x, y + 17, 7, -Math.PI / 2); kreis(e, x, y + 8, 2, '#e8c870'); });
    }), 0, 0);
}
function kerze(c, x, y, h, t, i = 0, gross = 1) {
    c.fillStyle = '#f0e2b8'; c.fillRect(x - 2.2, y - h, 4.4, h); c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(x + 0.6, y - h, 1.8, h);
    const fl = 0.8 + 0.2 * Math.sin(t * 11 + i * 2.3) * Math.sin(t * 6.1 + i);
    schein(c, x, y - h - 6, 34 * gross * fl, '#ffb050', 0.7);
    c.beginPath(); c.moveTo(x, y - h - 12 * gross * fl); c.quadraticCurveTo(x + 4.4 * gross, y - h - 4, x, y - h); c.quadraticCurveTo(x - 4.4 * gross, y - h - 4, x, y - h - 12 * gross * fl); c.fillStyle = '#ffe9a0'; c.fill();
}
function brokat(c, x, y, w, h, grund, muster = GOLD) {
    c.fillStyle = verlauf(c, x, y, x + w, y, [[0, dunkler(grund, 0.2)], [0.5, grund], [1, dunkler(grund, 0.3)]]); c.fillRect(x, y, w, h);
    c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); c.strokeStyle = mitAlpha(muster, 0.5); c.lineWidth = 1.2;
    for (let yy = y - 20; yy < y + h + 20; yy += 26) for (let xx = x; xx < x + w + 26; xx += 26) {
        const o = (Math.floor((yy - y) / 26) % 2) * 13; c.beginPath(); c.moveTo(xx + o, yy - 10); c.lineTo(xx + o + 10, yy); c.lineTo(xx + o, yy + 10); c.lineTo(xx + o - 10, yy); c.closePath(); c.stroke(); kreis(c, xx + o, yy, 2, mitAlpha(muster, 0.6));
    } c.restore();
}
// Zwiebelkuppel mit Muster, Fußmitte (x, y)
function zwiebel(c, x, y, r, farbe, muster, farbe2, s = 1) {
    r *= s; const hh = r * 1.9;
    const pfad = () => { c.beginPath(); c.moveTo(x - r * 0.86, y); c.bezierCurveTo(x - r * 1.5, y - hh * 0.42, x - r * 0.55, y - hh * 0.66, x, y - hh); c.bezierCurveTo(x + r * 0.55, y - hh * 0.66, x + r * 1.5, y - hh * 0.42, x + r * 0.86, y); c.closePath(); };
    pfad(); c.fillStyle = farbe; c.fill(); c.save(); pfad(); c.clip(); c.strokeStyle = farbe2; c.lineWidth = r * 0.12;
    if (muster === 'streifen') for (let i = -8; i < 8; i++) { c.beginPath(); c.moveTo(x + i * r * 0.28 - r * 0.6, y); c.lineTo(x + i * r * 0.28 + r * 0.6, y - hh); c.stroke(); }
    if (muster === 'netz') { for (let i = -8; i < 8; i++) { c.beginPath(); c.moveTo(x + i * r * 0.3 - r * 0.6, y); c.lineTo(x + i * r * 0.3 + r * 0.6, y - hh); c.moveTo(x + i * r * 0.3 + r * 0.6, y); c.lineTo(x + i * r * 0.3 - r * 0.6, y - hh); c.stroke(); } }
    if (muster === 'zack') for (let k = 0; k < 6; k++) { c.beginPath(); for (let i = -4; i <= 4; i++) c.lineTo(x + i * r * 0.3, y - hh * (0.12 + k * 0.15) - (i % 2 ? r * 0.12 : 0)); c.stroke(); }
    if (muster === 'spirale') for (let i = -6; i < 6; i++) { c.beginPath(); c.moveTo(x + i * r * 0.3, y); c.quadraticCurveTo(x + i * r * 0.3 + r * 0.7, y - hh * 0.5, x + i * r * 0.1, y - hh); c.stroke(); }
    c.fillStyle = 'rgba(255,255,255,.22)'; c.beginPath(); c.ellipse(x - r * 0.32, y - hh * 0.48, r * 0.14, hh * 0.22, 0.2, 0, 7); c.fill();
    c.fillStyle = 'rgba(0,0,0,.2)'; c.beginPath(); c.ellipse(x + r * 0.5, y - hh * 0.4, r * 0.4, hh * 0.35, 0, 0, 7); c.fill(); c.restore();
    pfad(); c.strokeStyle = mitAlpha('#1a0c08', 0.7); c.lineWidth = 1.6; c.stroke();
    linie(c, [[x, y - hh], [x, y - hh - r * 0.55]], GOLD, 2.2); linie(c, [[x - r * 0.2, y - hh - r * 0.32], [x + r * 0.2, y - hh - r * 0.32]], GOLD, 2);
}
function reiterS(c, x, y, h, lauf, blick = 1, farbe = RUSS) {       // dunkler Reiter, grob
    c.save(); c.translate(x, y + Math.sin(lauf * 2) * h * 0.03); c.scale(blick, 1); c.fillStyle = farbe; c.strokeStyle = farbe; c.lineCap = 'round';
    c.lineWidth = h * 0.09; [[-0.32, 0], [-0.22, 2.4], [0.26, 1.2], [0.36, 3.4]].forEach(([bx, ph]) => { const a = Math.sin(lauf + ph) * 0.5; c.beginPath(); c.moveTo(bx * h, -h * 0.5); c.lineTo(bx * h + Math.sin(a) * h * 0.32, -h * 0.25); c.lineTo(bx * h + Math.sin(a) * h * 0.5, -h * 0.02); c.stroke(); });
    c.beginPath(); c.ellipse(0, -h * 0.62, h * 0.5, h * 0.2, 0, 0, 7); c.fill();
    c.beginPath(); c.moveTo(h * 0.32, -h * 0.7); c.quadraticCurveTo(h * 0.5, -h * 0.95, h * 0.58, -h * 1.0); c.lineTo(h * 0.74, -h * 0.9); c.quadraticCurveTo(h * 0.55, -h * 0.82, h * 0.48, -h * 0.58); c.closePath(); c.fill();
    c.lineWidth = h * 0.05; c.beginPath(); c.moveTo(-h * 0.46, -h * 0.68); c.quadraticCurveTo(-h * 0.72, -h * 0.6 - Math.sin(lauf) * h * 0.06, -h * 0.7, -h * 0.28); c.stroke();
    c.beginPath(); c.moveTo(-h * 0.1, -h * 0.8); c.quadraticCurveTo(-h * 0.55, -h * 0.9 + Math.sin(lauf) * h * 0.05, -h * 0.5, -h * 0.5); c.lineTo(h * 0.1, -h * 0.6); c.closePath(); c.fill();      // Umhang
    c.fillRect(-h * 0.07, -h * 1.2, h * 0.15, h * 0.42); c.beginPath(); c.arc(0, -h * 1.27, h * 0.085, 0, 7); c.fill(); c.beginPath(); c.moveTo(-h * 0.1, -h * 1.32); c.lineTo(0, -h * 1.5); c.lineTo(h * 0.1, -h * 1.32); c.fill();
    c.restore();
}

// ---------- Szenen ----------
const szenen = {
    sammeln(c, t) {
        const A = { w: 16, o: 68, n: 62, s: 44 }, ort = kartenOrt(A);
        const gross = ebene('gro-karte', e => {
            e.scale(2, 2); karte(e, { ...A, land: '#cfae70', meer: '#6a8a8c', rand: '#4a2a14', fluss: '#5a8284', strich: 1.8 });
            const z = zufall(21); for (let i = 0; i < 380; i++) { const x = z(0, B), y = z(0, H), g = z(5, 8); e.fillStyle = 'rgba(60,70,30,.45)'; e.beginPath(); e.moveTo(x - g * 0.5, y); e.lineTo(x, y - g * 1.4); e.lineTo(x + g * 0.5, y); e.fill(); }
            e.fillStyle = 'rgba(60,20,10,.12)'; e.fillRect(0, 0, B, H);
        }, B * 2, H * 2);
        const M = ort(37.6, 55.75);
        const orte = [['Москва', 37.6, 55.75, 0, 0], ['Тверь', 35.9, 56.9, 1.2, 70], ['Новгород', 31.3, 58.5, 2.6, 130], ['Казань', 49.1, 55.8, 4.6, 150], ['Астрахань', 48, 46.3, 6.4, 120]];
        const zoom = 1.85 - weich(0, 11, t) * 0.7, mid = [lerp(M[0], ort(43, 52)[0], weich(0, 11, t) * 0.75), lerp(M[1], ort(43, 52)[1], weich(0, 11, t) * 0.7)];
        kamera(c, { x: klemm(mid[0], B / 2 / zoom, B - B / 2 / zoom), y: klemm(mid[1], H / 2 / zoom, H - H / 2 / zoom), zoom }, () => {
            c.drawImage(gross, 0, 0, B, H);
            // wachsendes Moskauer Land: rote Tönung
            orte.forEach(([n, la, br, t0, r]) => { const [x, y] = ort(la, br), f = weich(t0, t0 + 2.2, t), rr = (r || 40) * f + 20; if (f > 0) { const g = c.createRadialGradient(x, y, 0, x, y, rr * 2.2); g.addColorStop(0, `rgba(150,30,20,${0.55 * f})`); g.addColorStop(0.7, `rgba(150,30,20,${0.28 * f})`); g.addColorStop(1, 'rgba(150,30,20,0)'); c.fillStyle = g; c.fillRect(x - rr * 2.2, y - rr * 2.2, rr * 4.4, rr * 4.4); } });
            orte.forEach(([n, la, br, t0], i) => {
                const [x, y] = ort(la, br), f = weich(t0 - 0.2, t0 + 0.8, t); if (i) { const g = weich(t0, t0 + 1.4, t), [sx, sy] = M, mx = (sx + x) / 2, my = Math.min(sy, y) - 30; c.beginPath(); c.moveTo(sx, sy); c.setLineDash([260, 260]); c.lineDashOffset = 260 * (1 - g); c.quadraticCurveTo(mx, my, x, y); c.strokeStyle = GOLD; c.lineWidth = 2.4; c.stroke(); c.setLineDash([]); }
                c.globalAlpha = i ? f : 1; kreis(c, x, y, 6, '#2a0c08'); kreis(c, x, y, 4.6, i ? GOLD : '#e03a24');
                c.font = `700 ${i ? 11 : 14}px "PT Serif"`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineWidth = 3.4; c.strokeStyle = 'rgba(244,224,170,.9)'; c.strokeText(n, x, y - 14); c.fillStyle = '#3a0c08'; c.fillText(n, x, y - 14); c.globalAlpha = 1;
            });
            const kz = ort(37.6, 55.75); kuppel(c, kz[0], kz[1] - 6, 6, GOLD, { kreuzFarbe: '#e8c460' });
        });
        freskoRand(c);
    },

    krone(c, t) {
        const T = 5.8, f = rampe(2.2, T, t), ar = weich(0, 12, t);
        kamera(c, { x: 512, y: 300 - ar * 14, zoom: 1.0 + ar * 0.16 }, () => {
            c.drawImage(ebene('gro-krone-bg', e => {
                e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, '#2a0808'], [0.5, '#4a1010'], [1, '#2a0c08']]); e.fillRect(0, 0, B, H);
                // Säulen mit Heiligenfiguren (Fresko)
                [[0, 130], [894, 130]].forEach(([x, w]) => { e.fillStyle = verlauf(e, x, 0, x + w, 0, [[0, '#6a2a20'], [0.5, '#8a3a2a'], [1, '#5a2018']]); e.fillRect(x, 0, w, H); [90, 230, 370].forEach((y, k) => { kreis(e, x + w / 2, y, 22, '#d9b860'); kreis(e, x + w / 2, y, 16, '#e0a888'); e.fillStyle = k % 2 ? '#2c3f6a' : '#8a1f18'; e.fillRect(x + w / 2 - 24, y + 22, 48, 66); }); });
                // Ikonostas
                e.fillStyle = '#7a5a20'; e.fillRect(236, 56, 552, 330); e.fillStyle = verlauf(e, 0, 56, 0, 386, [[0, '#d0a440'], [1, '#a47a2a']]); e.fillRect(244, 64, 536, 314);
                for (let r = 0; r < 3; r++) for (let i = 0; i < 9; i++) { if (r === 2 && i > 3 && i < 5) continue; const x = 258 + i * 58, y = 76 + r * 100; e.fillStyle = ['#8a1f18', '#2c3f6a', '#2a4a3a', '#5a2030'][(i + r) % 4]; e.beginPath(); e.roundRect(x, y, 46, 84, [23, 23, 2, 2]); e.fill(); kreis(e, x + 23, y + 26, 10, '#e8c870'); kreis(e, x + 23, y + 26, 6, '#d8a888'); e.fillStyle = 'rgba(232,200,112,.6)'; e.fillRect(x + 10, y + 42, 26, 36); }
                e.fillStyle = '#e0b850'; e.beginPath(); e.roundRect(470, 236, 84, 150, [42, 42, 0, 0]); e.fill(); e.strokeStyle = '#6a4a10'; e.lineWidth = 3; e.stroke(); e.fillStyle = '#7a1810'; e.fillRect(482, 252, 28, 134); e.fillRect(514, 252, 28, 134);
                // Boden
                e.fillStyle = '#1a0806'; e.fillRect(0, 410, B, 170); for (let i = 0; i < 20; i++) for (let j = 0; j < 4; j++) { if ((i + j) % 2) { e.fillStyle = '#2c100a'; e.fillRect(i * 52, 410 + j * 42, 52, 42); } }
                vieleck(e, [[440, 410], [584, 410], [680, 580], [344, 580]], '#5a1410', GOLD, 2);
            }), 0, 0);
            // Kronleuchter und Kerzenständer
            c.strokeStyle = GOLD; c.lineWidth = 3; c.beginPath(); c.ellipse(512, 36, 150, 16, 0, 0, 7); c.stroke();
            for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; kerze(c, 512 + Math.cos(a) * 150, 36 + Math.sin(a) * 16 + 6, 20, t, i, 0.8); }
            [[160, 430], [864, 430]].forEach(([x, y], k) => { c.fillStyle = '#7a5a20'; c.fillRect(x - 5, y - 150, 10, 150); for (let i = -2; i <= 2; i++) kerze(c, x + i * 20, y - 150 + Math.abs(i) * 8, 28, t, i + k * 5, 0.9); });
            // Bojaren im Hintergrund
            [[240, 410], [310, 424], [714, 424], [784, 410]].forEach(([x, y], i) => figur(c, x, y, 168, { gewand: 'kaftan', farbe: ['#8a1f18', '#2c3f6a', '#2a4a3a', '#6a2a50'][i], farbe2: GOLD, kopf: 'pelz', kopfFarbe: '#3a2a20', bart: ['#3a2a1c', '#8a8a8a', '#5a3a20', '#3a2a1c'][i], arme: 'gefaltet', blick: x < 512 ? 1 : -1 }));
            // Iwan und Metropolit
            figur(c, 380, 450, 244, { gewand: 'robe', farbe: '#b02a1c', farbe2: GOLD, umhang: '#e8d8a8', kopf: f >= 1 ? 'zarenmuetze' : undefined, haar: '#6a4a2a', arme: 'gefaltet', blick: 1 });
            const mx = 640, my = 452, mh = 252;
            figur(c, mx, my, mh, { gewand: 'robe', farbe: '#e8e0c8', farbe2: GOLD, kopf: 'mitra', kopfFarbe: '#e8c460', bart: '#e8e8e8', haar: '#d8d8d8', arme: 'vor', blick: -1,
                hand: (g) => { g.fillStyle = '#7a1810'; g.fillRect(-0.09, -0.01, 0.15, 0.05); g.fillStyle = GOLD; g.fillRect(-0.09, 0.04, 0.15, 0.012); } });
            // Kopfbedeckung wandert vom Kissen auf Iwans Kopf
            const sx = mx - 0.28 * mh - 0.02 * mh, sy = my - 0.62 * mh - 8, ex = 380 + 2, ey = 450 - 244 * 1.02;
            if (f < 1) {
                const px = lerp(sx, ex, weich(0, 1, f)), py = lerp(sy, ey, weich(0, 1, f)) - Math.sin(weich(0, 1, f) * Math.PI) * 70;
                c.fillStyle = '#d9ae45'; c.beginPath(); c.moveTo(px - 15, py); c.lineTo(px + 15, py); c.lineTo(px + 12, py - 20); c.lineTo(px, py - 30); c.lineTo(px - 12, py - 20); c.closePath(); c.fill(); c.strokeStyle = '#4a2a10'; c.lineWidth = 1.6; c.stroke();
                c.fillStyle = '#3a2418'; c.fillRect(px - 16, py - 4, 32, 7); kreis(c, px, py - 12, 3, '#b5281e'); linie(c, [[px, py - 30], [px, py - 38]], GOLD, 2); schein(c, px, py - 14, 54, '#ffe9a0', 0.55);
            }
            const gl = weich(T, T + 0.4, t) * (1 - weich(T + 0.6, T + 2.6, t)); if (gl > 0) schein(c, 382, 450 - 244 * 0.98, 190, '#fff0b0', gl);
            // Weihrauch
            rauch(c, 540, 330, t, { farbe: '#cfc2a0', hoehe: 160, breite: 12, n: 8, alpha: 0.16, wind: 14, saat: 7 });
            c.fillStyle = 'rgba(255,150,60,.06)'; c.fillRect(0, 0, B, H);
        });
        freskoRand(c);
    },

    kazan(c, t) {
        const f = weich(0, 12, t), ex = rampe(6, 6.7, t), plume = rampe(6.4, 14, t);
        kamera(c, { x: 512 + f * 20, y: 296, zoom: 1.0 + f * 0.1 }, () => {
            c.drawImage(ebene('gro-kazan-bg', e => {
                e.fillStyle = verlauf(e, 0, 0, 0, 360, [[0, '#2a0c10'], [0.45, '#7a1c18'], [0.85, '#d8862c'], [1, '#f0c068']]); e.fillRect(0, 0, B, 360);
                e.fillStyle = verlauf(e, 0, 330, 0, H, [[0, '#4a3a2a'], [1, '#1c1410']]); e.fillRect(0, 330, B, H - 330);
                // Hügel mit Kasaner Kreml
                e.beginPath(); e.moveTo(-20, 455); e.bezierCurveTo(200, 450, 420, 400, 480, 340); e.bezierCurveTo(520, 300, 580, 292, 640, 292); e.bezierCurveTo(820, 286, 900, 350, 1040, 360); e.lineTo(1040, 600); e.lineTo(-20, 600); e.closePath(); e.fillStyle = '#5a4a32'; e.fill();
                zinnenmauer(e, 560, 1010, 340, 60, '#e0d4b8');
                [[610, 86, 36], [760, 100, 40], [930, 78, 34]].forEach(([x, h, b]) => { e.fillStyle = '#e8dcc0'; e.fillRect(x - b / 2, 340 - h, b, h); e.fillStyle = '#7a8a8a'; vieleck(e, [[x - b * 0.62, 340 - h], [x, 340 - h - b * 1.1], [x + b * 0.62, 340 - h]], '#7a8a8a'); e.fillStyle = 'rgba(0,0,0,.25)'; e.fillRect(x + b * 0.1, 340 - h, b * 0.4, h); });
                [[690, 170], [820, 140]].forEach(([x, h]) => { e.fillStyle = '#efe6cc'; e.fillRect(x - 7, 330 - h, 14, h); e.fillStyle = '#e8dcc0'; e.fillRect(x - 10, 330 - h - 6, 20, 8); vieleck(e, [[x - 8, 330 - h - 6], [x, 330 - h - 38], [x + 8, 330 - h - 6]], '#4a7a7a'); kreis(e, x, 330 - h - 40, 4, GOLD); });
                e.fillStyle = '#e8dcc0'; e.beginPath(); e.arc(760, 270, 36, Math.PI, 0); e.lineTo(796, 330); e.lineTo(724, 330); e.fill(); kreis(e, 760, 232, 7, '#4a7a7a'); e.strokeStyle = '#1a0c08'; e.lineWidth = 1.4; e.stroke();
            }), 0, 0);
            schein(c, 640, 330, 380, '#ffb050', 0.28);
            // Sprengung: Blitz, dann Rauchsäule an der Mauer
            if (ex > 0 && ex < 1) schein(c, 700, 340, 200 * (1 + ex), '#fff0c0', 1 - ex);
            if (plume > 0) rauch(c, 700, 342, t * 0.5 + 3, { farbe: '#2a2220', hoehe: 40 + plume * 260, breite: 30, n: 14, wind: 40, alpha: 0.7 * Math.min(1, plume * 3), saat: 5, tempo: 0.08 });
            rauch(c, 620, 312, t, { farbe: '#3a2c28', hoehe: 110, breite: 12, n: 6, alpha: 0.3, wind: 26, saat: 9 });
            // Russisches Lager unten: Zelte, Banner, Schützen (Strelizen)
            [[110, 470, 190], [470, 466, 150], [920, 470, 160]].forEach(([x, y, b], i) => { vieleck(c, [[x - b / 2, y], [x, y - b * 0.62], [x + b / 2, y]], ['#b02a1c', '#d8c8a0', '#b02a1c'][i], '#1a0c08', 2); vieleck(c, [[x, y - b * 0.62], [x + b / 2, y], [x + b * 0.08, y]], 'rgba(0,0,0,.3)'); kreis(c, x, y - b * 0.64, 4, GOLD); });
            for (let i = 0; i < 8; i++) { const x = 90 + i * 112 + (i % 2) * 30, y = 478 + (i % 3) * 8, h = 142; linie(c, [[x + 20, y - 8], [x + 36, y - h * 0.62]], '#2a1a10', 3.4); figur(c, x, y, h, { gewand: 'kaftan', farbe: ['#b02a1c', '#8a1f18', '#a02a30'][i % 3], farbe2: GOLD, kopf: 'pelz', kopfFarbe: '#3a2a20', bart: '#3a2a1c', arme: 'vor', blick: 1 }); }
            // Iwan vorn auf dem Hügel, goldenes Banner
            const ix = 290, iy = 470; linie(c, [[ix - 60, iy], [ix - 60, iy - 330]], '#2a1a10', 5);
            fahne(c, ix - 60, iy - 330, 100, 130, t, ['#7a1810', '#a02a18'], { mast: 0, zeichen: (g, w, h) => { kreis(g, w * 0.5, h * 0.5, h * 0.22, GOLD); kreis(g, w * 0.5, h * 0.5, h * 0.12, '#7a1810'); } });
            figur(c, ix, iy, 290, { gewand: 'robe', farbe: '#9a1c14', farbe2: GOLD, umhang: '#2a1a40', kopf: 'zarenmuetze', arme: 'zeigt', haar: '#5a3a20', bart: '#5a3a20', blick: 1 });
        });
        freskoRand(c);
    },

    sobor(c, t) {
        const zoom = 1.0 + weich(0, 12, t) * 0.1;
        kamera(c, { x: 512, y: 298 - weich(0, 12, t) * 18, zoom }, () => {
            c.drawImage(ebene('gro-sobor-bg', e => {
                e.fillStyle = verlauf(e, 0, 0, 0, 450, [[0, '#4a0c14'], [0.5, '#9a2a1c'], [0.85, '#e8923a'], [1, '#f4c874']]); e.fillRect(0, 0, B, 450);
                const z = zufall(4); for (let i = 0; i < 20; i++) { const x = z(0, B), y = z(10, 200); e.globalAlpha = 0.1; kreis(e, x, y, z(40, 120), '#2a0610', z(10, 26)); } e.globalAlpha = 1;
                sonne(e, 512, 300, 50, '#ffd890');
                zinnenmauer(e, -10, 300, 400, 80, '#a5412f'); zinnenmauer(e, 724, 1034, 400, 80, '#a5412f'); kremlturm(e, 150, 400, 220, { stern: false, dach: '#2f6b50' }); kremlturm(e, 880, 400, 200, { stern: false, dach: '#2f6b50' });
                e.fillStyle = verlauf(e, 0, 440, 0, H, [[0, '#6a5a48'], [1, '#2a2018']]); e.fillRect(0, 440, B, H - 440);
                for (let x = 0; x < B; x += 26) for (let y = 440; y < H; y += 17) { e.fillStyle = (x / 26 + y / 17) % 2 < 1 ? 'rgba(0,0,0,.1)' : 'rgba(255,255,255,.04)'; e.fillRect(x + ((y / 17) % 2) * 13, y, 24, 15); }
            }), 0, 0);
            const kb = (key, r, fa, mu, f2) => ebene('gro-dome-' + key, e => zwiebel(e, r * 1.7, r * 2.8 - 4, r, fa, mu, f2), r * 3.4, r * 2.8);
            const kbZeichne = (img, r, x, y, p) => { c.save(); c.translate(x, y); c.scale(p, p); c.drawImage(img, -r * 1.7, -(r * 2.8 - 4)); c.restore(); };
            const pop = (t0) => { const f = weich(t0, t0 + 0.6, t); return f ? f * (1 + 0.12 * Math.sin(f * Math.PI)) : 0; };
            c.save(); c.translate(512, 455); c.scale(1.18, 1.18); c.translate(-512, -455);
            c.fillStyle = verlauf(c, 270, 0, 760, 0, [[0, '#a8341f'], [0.5, '#c24a2a'], [1, '#8a2818']]); c.fillRect(270, 400, 490, 54);
            c.strokeStyle = 'rgba(30,8,4,.55)'; c.lineWidth = 1.2; c.beginPath(); for (let y = 408; y < 454; y += 8) { c.moveTo(270, y); c.lineTo(760, y); } c.stroke();
            for (let i = 0; i < 9; i++) { const x = 296 + i * 54; c.fillStyle = '#1a0c08'; c.beginPath(); c.roundRect(x - 9, 418, 18, 36, [9, 9, 0, 0]); c.fill(); c.strokeStyle = '#f0e0b8'; c.lineWidth = 2; c.stroke(); }
            c.fillStyle = verlauf(c, 470, 0, 554, 0, [[0, '#d8441f'], [0.5, '#ec5a2c'], [1, '#a83018']]); c.fillRect(468, 296, 88, 112);
            c.fillStyle = '#f0e6cc'; for (let i = 0; i < 4; i++) { c.beginPath(); c.arc(480 + i * 21, 300, 10, Math.PI, 0); c.fill(); }
            const zp = pop(0.3); c.save(); c.translate(512, 296); c.scale(1, Math.max(0.01, zp)); vieleck(c, [[-46, 0], [0, -158], [46, 0]], '#f2e8d0', '#1a0c08', 2); vieleck(c, [[0, -158], [46, 0], [14, 0], [0, -100]], 'rgba(160,50,30,.4)');
            c.strokeStyle = '#b8381f'; c.lineWidth = 3; [[-34, 0], [-17, 0], [0, 0], [17, 0], [34, 0]].forEach(([x]) => { c.beginPath(); c.moveTo(x * 0.98, 0); c.lineTo(x * 0.05, -154); c.stroke(); }); c.restore();
            if (zp > 0.8) kbZeichne(kb('mitte', 15, GOLD, 'streifen', '#a07a20'), 15, 512, 296 - 158 * zp - 6, Math.min(zp, 1));
            [[372, 360, 38, '#b02a1c', 'streifen', '#f2e8c8', 1.2], [652, 360, 38, '#2f7a4a', 'netz', '#e8c860', 1.8], [318, 396, 31, GOLD, 'netz', '#8a5a14', 2.4], [706, 396, 31, '#2c4f9a', 'zack', '#f2e8c8', 3.0], [432, 346, 28, '#d8a030', 'spirale', '#7a2a18', 3.6], [592, 346, 28, '#c03a2a', 'zack', '#f0d890', 4.2]].forEach(([x, y, r, fa, mu, f2, t0], i) => {
                const p = pop(t0 * 0.35 + 0.2); if (p <= 0) return;
                c.fillStyle = '#f2e8d0'; c.fillRect(x - r * 0.68, y - r * 0.5, r * 1.36, r * 0.9 + 8); c.strokeStyle = '#1a0c08'; c.lineWidth = 1.4; c.strokeRect(x - r * 0.68, y - r * 0.5, r * 1.36, r * 0.9 + 8);
                c.fillStyle = '#6a2418'; [-0.35, 0.35].forEach(d => c.fillRect(x + d * r - 2.5, y - r * 0.3, 5, r * 0.5));
                kbZeichne(kb('s' + i, r, fa, mu, f2), r, x, y - r * 0.5, p);
            });
            c.restore();
            // Gerüst links und Handwerker unten
            c.strokeStyle = '#3a2416'; c.lineWidth = 4; const gf = 1 - weich(7, 11, t); if (gf > 0) { c.globalAlpha = gf; c.beginPath(); c.moveTo(250, 460); c.lineTo(250, 250); c.moveTo(300, 460); c.lineTo(300, 250); [260, 320, 380].forEach(y => { c.moveTo(250, y); c.lineTo(300, y); }); c.stroke(); c.globalAlpha = 1; }
            [[190, 494], [850, 500]].forEach(([x, y], i) => figur(c, x, y, 130, { gewand: 'hemd', farbe: ['#8a6a4a', '#6a7a5a'][i], farbe2: '#c9a24a', kopf: 'pelz', arme: i ? 'hoch' : 'vor', bart: '#5a3a20', blick: i ? -1 : 1 }));
            schein(c, 512, 300, 360, '#ffd080', 0.18 * (0.9 + 0.1 * Math.sin(t * 2)));
            for (let i = 0; i < 6; i++) { const x = 100 + i * 150 + Math.sin(t * 0.5 + i) * 40, y = 110 + Math.sin(t * 0.9 + i * 2) * 20 + (i % 3) * 20; linie(c, [[x - 8, y - Math.sin(t * 8 + i) * 4], [x, y], [x + 8, y - Math.sin(t * 8 + i) * 4]], '#1a0c08', 2); }
        });
        freskoRand(c);
    },

    opritschnina(c, t) {
        const f = weich(0, 12, t), fk = zufall(3);
        kamera(c, { x: 512 - f * 24, y: 300, zoom: 1.0 + f * 0.09 }, () => {
            c.drawImage(ebene('gro-oprit-bg', e => {
                e.fillStyle = verlauf(e, 0, 0, 0, 340, [[0, '#0c0608'], [0.55, '#2a0c0e'], [0.9, '#8a2a1c'], [1, '#c8582a']]); e.fillRect(0, 0, B, 340);
                const z = zufall(9); for (let i = 0; i < 12; i++) { e.globalAlpha = 0.5; kreis(e, z(0, B), z(30, 220), z(60, 150), '#0c0506', z(14, 36)); } e.globalAlpha = 1;
                e.fillStyle = verlauf(e, 0, 330, 0, H, [[0, '#2a2226'], [1, '#0a0608']]); e.fillRect(0, 330, B, H - 330);
                // Dorf links
                [[90, 346, 90], [210, 340, 100], [330, 348, 80]].forEach(([x, y, b], i) => { e.fillStyle = '#1a100c'; e.fillRect(x - b / 2, y - b * 0.45, b, b * 0.45); vieleck(e, [[x - b * 0.6, y - b * 0.43], [x, y - b * 0.9], [x + b * 0.6, y - b * 0.43]], '#100908'); e.fillStyle = '#0a0606'; e.fillRect(x - b * 0.2, y - b * 0.3, b * 0.14, b * 0.14); e.fillRect(x + b * 0.08, y - b * 0.3, b * 0.14, b * 0.14); });
                // Straße
                vieleck(e, [[640, 330], [740, 330], [1100, 576], [-40, 576], [300, 420]], '#3a2e2c');
                e.beginPath(); e.moveTo(670, 330); e.lineTo(720, 330); e.lineTo(1000, 576); e.lineTo(180, 576); e.closePath(); e.fillStyle = verlauf(e, 0, 330, 0, 576, [[0, '#4a3a36'], [1, '#6a5a52']]); e.fill();
            }), 0, 0);
            // Glut am Horizont
            const fl = 0.9 + 0.1 * Math.sin(t * 6); schein(c, 700, 330, 420 * fl, '#ff5a20', 0.5);
            c.save(); [[640, 306, 60], [760, 312, 80], [880, 316, 50]].forEach(([x, y, g], i) => feuer(c, x, y, g, t, i + 4)); c.restore();
            rauch(c, 760, 300, t, { farbe: '#0c0808', hoehe: 190, breite: 28, n: 8, alpha: 0.5, wind: 60, saat: 6 });
            c.fillStyle = 'rgba(8,4,6,.0)';
            // Reiter: schwarze Kolonne mit Fackeln, kommt über die Straße näher
            const R = [[0.1, 0, -1], [0.24, 1.3, 1], [0.38, 2.2, -1], [0.54, 3.1, 1], [0.72, 4.4, -1]];
            R.forEach(([s0, p, sd], i) => {
                const s = Math.min(0.96, s0 + t * 0.018), x = lerp(700, 470, s) + sd * (30 + 190 * s) * s, y = lerp(334, 575, s * s * 0.65 + s * 0.35), h = 18 + s * 150;
                const gl = schein; reiterS(c, x, y, h, t * 4 + p, -1);
                // Hundekopf und Besen am Sattel
                c.fillStyle = RUSS; c.strokeStyle = RUSS; c.save(); c.translate(x + h * 0.55, y - h * 0.86); c.beginPath(); c.ellipse(0, 0, h * 0.1, h * 0.065, 0.2, 0, 7); c.fill(); c.beginPath(); c.moveTo(-h * 0.05, -h * 0.05); c.lineTo(-h * 0.03, -h * 0.13); c.lineTo(h * 0.01, -h * 0.06); c.fill(); c.restore();
                linie(c, [[x + h * 0.5, y - h * 0.8], [x + h * 0.9, y - h * 1.3]], RUSS, Math.max(1, h * 0.03));
                // Fackel
                const fx = x - h * 0.28, fy = y - h * 1.1; linie(c, [[fx, fy + h * 0.2], [fx - h * 0.05, fy - h * 0.18]], '#3a2418', Math.max(1.4, h * 0.03)); schein(c, fx - h * 0.05, fy - h * 0.24, h * 0.7 * fl, '#ff9a30', 0.7); feuer(c, fx - h * 0.05, fy - h * 0.16, h * 0.2, t, i + 1);
            });
            // Vordergrund: Zaunpfähle ziehen vorbei, ein Fenster mit Kerze
            for (let i = 0; i < 10; i++) { const x = ((i * 130 - t * 60) % 1300 + 1300) % 1300 - 100, y = 520; c.fillStyle = '#0a0606'; c.beginPath(); c.moveTo(x - 6, 600); c.lineTo(x - 6, y - 60); c.lineTo(x, y - 74); c.lineTo(x + 6, y - 60); c.lineTo(x + 6, 600); c.fill(); }
            c.fillStyle = '#ffcf70'; c.fillRect(205, 322, 9, 9); schein(c, 210, 326, 24, '#ffb050', 0.6 + 0.2 * Math.sin(t * 7));
            schnee(c, t, { n: 70, saat: 5, wind: 24, farbe: '#d8d0d0', gr: 0.8 });
        });
        freskoRand(c);
    },

    nachfolger(c, t) {
        const f = weich(0, 12, t), ver = weich(3, 10, t), ar = weich(0, 12, t);
        kamera(c, { x: 540 + f * 10, y: 300, zoom: 1.0 + ar * 0.1 }, () => {
            c.drawImage(ebene('gro-stamm-bg', e => {
                e.fillStyle = verlauf(e, 0, 0, 0, H, [[0, '#1e0808'], [1, '#2a100c']]); e.fillRect(0, 0, B, H);
                e.fillStyle = 'rgba(255,200,120,.04)'; for (let i = 0; i < 6; i++) e.fillRect(0, i * 90, B, 40);
                e.fillStyle = '#12090a'; e.fillRect(0, 462, B, 120);
                brokat(e, 150, 40, 760, 420, '#3a0c10', '#c9a040');
                e.fillStyle = 'rgba(0,0,0,.35)'; e.fillRect(150, 40, 760, 420);
                e.strokeStyle = GOLD; e.lineWidth = 4; e.strokeRect(150, 40, 760, 420);
            }), 0, 0);
            // Stammbaum der Rjurikiden: Stamm und Äste
            const tx = 640, ty = 462;
            const aeste = [[[0, 0], [0, -120], [0, -250]], [[0, -90], [-90, -140], [-190, -200]], [[0, -90], [95, -140], [190, -210]], [[0, -170], [-70, -220], [-120, -300]], [[0, -170], [66, -230], [130, -306]], [[-90, -140], [-150, -150], [-230, -170]], [[95, -140], [170, -128], [250, -150]]];
            aeste.forEach(a => { c.strokeStyle = '#c9a040'; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); a.forEach(([x, y], i) => i ? c.quadraticCurveTo(tx + (a[i - 1][0] + x) / 2 + 8, ty + (a[i - 1][1] + y) / 2, tx + x, ty + y) : c.moveTo(tx + x, ty + y)); c.stroke(); c.strokeStyle = '#6a4a14'; c.lineWidth = 2; c.stroke(); });
            const med = [[0, -250, 0], [-190, -200, 1], [190, -210, 2], [-120, -300, 3], [130, -306, 4], [-230, -170, 5], [250, -150, 6], [0, -120, 7], [-90, -140, 8], [95, -140, 9], [0, 0, 10]];
            med.forEach(([dx, dy, k]) => {
                const x = tx + dx, y = ty + dy, spaet = k <= 6 ? ver * (0.2 + k * 0.13) : 0, a = 1 - Math.min(1, spaet);
                kreis(c, x, y, 25, '#3a1210'); kreis(c, x, y, 21, misch('#7a1810', '#3a3236', 1 - a)); kreis(c, x, y - 2, 9, misch('#d8a888', '#8a8480', 1 - a)); vieleck(c, [[x - 8, y - 9], [x - 8, y - 17], [x - 3, y - 12], [x, y - 18], [x + 3, y - 12], [x + 8, y - 17], [x + 8, y - 9]], misch(GOLD, '#7a7a78', 1 - a));
                c.strokeStyle = misch(GOLD, '#6a6a68', 1 - a); c.lineWidth = 2.6; c.beginPath(); c.arc(x, y, 25, 0, 7); c.stroke();
            });
            // Blätter
            const z = zufall(5); for (let i = 0; i < 40; i++) { const dx = z(-250, 260), dy = z(-320, -140), sw = Math.sin(t * 1.2 + i) * 3; c.save(); c.translate(tx + dx + sw, ty + dy); c.rotate(z(0, 6)); c.beginPath(); c.ellipse(0, 0, 6, 3, 0, 0, 7); c.fillStyle = misch('#b88a30', '#5a5450', Math.min(1, ver * (z(0, 1.2)))); c.fill(); c.restore(); }
            // Prinzenporträt (Parsuna) mit Lämpchen
            c.fillStyle = '#6a4a14'; c.fillRect(190, 120, 120, 160); c.fillStyle = '#b87a50'; c.fillRect(198, 128, 104, 144); c.fillStyle = '#3a2418'; c.fillRect(198, 128, 104, 40); kreis(c, 250, 190, 26, '#e0b898', 32); vieleck(c, [[228, 160], [250, 138], [272, 160]], GOLD); c.fillStyle = '#8a1f18'; c.fillRect(214, 218, 72, 54); c.fillStyle = GOLD; c.fillRect(214, 222, 72, 5);
            c.fillStyle = 'rgba(0,0,0,' + 0.45 * ver + ')'; c.fillRect(198, 128, 104, 144);
            // Lampe davor
            linie(c, [[250, 40], [250, 98]], GOLD, 2); c.fillStyle = '#d84a2a'; c.beginPath(); c.ellipse(250, 104, 12, 9, 0, 0, Math.PI); c.fill(); schein(c, 250, 100, 60, '#ff8a3a', 0.5 * (1 - ver * 0.6));
            // Iwan, alt, im dunklen Gewand, mit Kerze
            const hx = 0.27, hy = -0.58;
            schein(c, 420 + hx * 300, 470 + hy * 300, 300, '#ff9a40', 0.3 * (1 - ver * 0.5));
            figur(c, 420, 470, 300, { gewand: 'kaftan', farbe: '#2a1a1c', farbe2: '#6a4a2a', kopf: undefined, haar: '#7a7a78', bart: '#b8b0a8', glatze: false, arme: 'vor', armV: [hx, hy], armH: [0.06, -0.52], blick: 1, haut: '#d8b090',
                hand: (g) => { g.fillStyle = '#f0e2b8'; g.fillRect(-0.01, -0.12, 0.022, 0.12); const fl = 0.8 + 0.2 * Math.sin(t * 11); g.beginPath(); g.moveTo(0.001, -0.17 * fl - 0.02); g.quadraticCurveTo(0.012, -0.14, 0.001, -0.12); g.quadraticCurveTo(-0.01, -0.14, 0.001, -0.17 * fl - 0.02); g.fillStyle = '#ffe9a0'; g.fill(); } });
            figur(c, 160, 480, 220, { gewand: 'kaftan', farbe: '#3a2a3a', farbe2: GOLD, kopf: 'pelz', kopfFarbe: '#2a2018', bart: '#6a5a4a', arme: 'gefaltet', blick: 1 });
            c.fillStyle = `rgba(10,4,4,${0.28 * ver})`; c.fillRect(0, 0, B, H);
        });
        freskoRand(c);
    },
};

export default { id: 'groznyy', plakat: { szene: 'krone', t: 7 }, szenen };
