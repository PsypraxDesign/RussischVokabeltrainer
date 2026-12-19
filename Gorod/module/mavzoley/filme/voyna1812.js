// Film „Der Krieg gegen Napoleon“ (1812–1814) – Stil: romantisches Ölgemälde. Dramatische Himmel, Pulverdampf, Gegenlicht und
// Glut, Schnee; weiche Verläufe, sichtbare Pinselstriche (Lack-Ebene), Vignette. Figuren = figur() ohne Umriss, oft als
// Schattenriss gegen das Licht.
import { B, H, ebene, zufall, weich, rampe, lerp, klemm, misch, dunkler, heller, mitAlpha, verlauf, schein, figur, pferd, reiter, kamera, linie, kreis, vieleck, kuppel, rahmen, schnee, birke, wasser, huegel } from './pinsel.js';

// ---------- Maler-Werkzeuge ----------
function puff(c, x, y, r, farbe, a = 1) { const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, mitAlpha(farbe, a)); g.addColorStop(.6, mitAlpha(farbe, a * .55)); g.addColorStop(1, mitAlpha(farbe, 0)); c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); }
function himmel(c, stops, h = H) { c.fillStyle = verlauf(c, 0, 0, 0, h, stops); c.fillRect(-300, 0, B + 600, h); }
function wolkenBank(c, t, { y = 110, farbe = '#3a2a3a', rand = '#e08a50', n = 7, tempo = 6, saat = 3, gr = 1, a = .85 } = {}) {
    const z = zufall(saat);
    for (let i = 0; i < n; i++) {
        const s = z(.8, 1.6) * gr, x = ((z(0, B + 500) + t * tempo * s) % (B + 500)) - 250, yy = y + z(-60, 80);
        for (let k = 0; k < 6; k++) puff(c, x + (k - 2.5) * 52 * s, yy + Math.sin(k * 1.7 + i) * 14 * s, 70 * s, farbe, a);
        for (let k = 0; k < 4; k++) puff(c, x + (k - 1.5) * 60 * s, yy + 34 * s, 46 * s, rand, a * .28);
    }
}
function qualm(c, x, y, r, farbe = '#4a3a3c', a = .5) { puff(c, x, y, r, farbe, a); puff(c, x - r * .2, y - r * .25, r * .6, heller(farbe, .25), a * .55); }
function flamme(c, x, y, g, t, ph = 0, glow = true) {
    const f = 1 + .14 * Math.sin(t * 11 + ph * 2), s = Math.sin(t * 6 + ph) * g * .06;
    if (glow) puff(c, x, y - g * .45, g * 1.5, '#ff8a2a', .3 + .06 * Math.sin(t * 8 + ph));
    [['#d8421a', 1, .5], ['#f58a1f', .74, .36], ['#ffd65a', .42, .2]].forEach(([fa, hh, b]) => {
        const h1 = g * hh * f; c.beginPath(); c.moveTo(x - g * b / 2, y); c.bezierCurveTo(x - g * b * .9, y - h1 * .45, x - g * b * .1 + s, y - h1 * .5, x + s * 1.6, y - h1);
        c.bezierCurveTo(x + g * b * .3 + s, y - h1 * .55, x + g * b * .95, y - h1 * .4, x + g * b / 2, y); c.closePath(); c.fillStyle = fa; c.fill();
    });
}
function lack(c, ton = 'rgba(255,170,90,.0)', staerke = .5) {      // Pinselstriche, Vignette, Farbstich – zuletzt
    c.drawImage(ebene('voyna1812-lack', (e) => {
        const z = zufall(21);
        for (let i = 0; i < 700; i++) {
            const x = z(0, B), y = z(0, H), l = z(24, 90), a = z(-.5, .5), hell = z() < .5;
            e.globalAlpha = z(.025, .07); e.strokeStyle = hell ? '#fff1d8' : '#1a1018'; e.lineWidth = z(2, 7); e.lineCap = 'round'; e.beginPath(); e.moveTo(x, y); e.quadraticCurveTo(x + Math.cos(a) * l * .5, y + Math.sin(a) * l * .5 + z(-8, 8), x + Math.cos(a) * l, y + Math.sin(a) * l); e.stroke();
        }
        e.globalAlpha = 1; const g = e.createRadialGradient(B / 2, H / 2, H * .38, B / 2, H / 2, B * .66); g.addColorStop(0, 'rgba(10,6,12,0)'); g.addColorStop(1, 'rgba(10,6,12,.55)'); e.fillStyle = g; e.fillRect(0, 0, B, H);
    }), 0, 0);
    if (ton) { c.fillStyle = ton; c.fillRect(0, 0, B, H); }
}
function pfadPunkt(p, u) {
    const L = [0]; for (let i = 1; i < p.length; i++) L.push(L[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]));
    const d = u * L[L.length - 1]; let i = 1; while (i < p.length - 1 && L[i] < d) i++;
    const f = (d - L[i - 1]) / ((L[i] - L[i - 1]) || 1); return [lerp(p[i - 1][0], p[i][0], f), lerp(p[i - 1][1], p[i][1], f)];
}
function kolonne(c, pfad, n, t, tempo, { farbe = '#23284a', hmin = 5, hmax = 22, y0 = 300, y1 = 576, gurt = '#d8d0b8', ph = 0, rich = 1 } = {}) {
    for (let i = n - 1; i >= 0; i--) {
        const u = (((i / n + t * tempo * rich + ph) % 1) + 1) % 1, [x, y] = pfadPunkt(pfad, u), h = lerp(hmin, hmax, klemm((y - y0) / (y1 - y0))), b = Math.abs(Math.sin(t * 5 + i * 1.3)) * h * .08;
        c.fillStyle = farbe; c.fillRect(x - h * .2, y - h * .72 - b, h * .4, h * .55); c.fillRect(x - h * .16, y - h * .2 - b, h * .12, h * .2 + b); c.fillRect(x + h * .04, y - h * .2 + (i % 2 ? 0 : -b), h * .12, h * .2);
        c.beginPath(); c.arc(x, y - h * .84 - b, h * .12, 0, 6.3); c.fillStyle = '#d8b8a0'; c.fill(); c.fillStyle = farbe; c.fillRect(x - h * .12, y - h * 1.02 - b, h * .24, h * .12);
        if (h > 9) { linie(c, [[x - h * .18, y - h * .7 - b], [x + h * .18, y - h * .34 - b]], gurt, Math.max(1, h * .07)); linie(c, [[x + h * .22, y - h * .6 - b], [x + h * .26, y - h * 1.3 - b]], '#8a8a90', Math.max(.8, h * .04)); }
    }
}
const NAPO = (c, x, y, h, blick, t, o = {}) => {
    figur(c, x, y, h, { gewand: 'mantel', farbe: '#767a86', farbe2: '#c9b060', hose: '#e8e4da', schuh: '#1a1414', haut: '#e6c4a8', haar: '#3a2a22', arme: 'gefaltet', blick, ...o });
    c.save(); c.translate(x, y); c.scale(blick * h, h); c.rotate(-.05); c.beginPath(); c.moveTo(-.12, -.955); c.quadraticCurveTo(-.06, -1.03, 0, -.985); c.quadraticCurveTo(.07, -1.03, .13, -.95); c.quadraticCurveTo(.02, -.975, -.12, -.955); c.closePath(); c.fillStyle = '#17141a'; c.fill();
    c.beginPath(); c.arc(.1, -.968, .012, 0, 6.3); c.fillStyle = '#d8d0b0'; c.fill(); c.restore();
};
function bg(c, key, fn, x = 0, w = B) { c.drawImage(ebene('voyna1812-' + key, (e) => fn(e), w, H), x, 0); }
function gebeugt(c, x, y, h, o, neig, pivot = .45) { c.save(); c.translate(x, y - h * pivot); c.rotate(neig); c.translate(-x, -(y - h * pivot)); figur(c, x, y, h, o); c.restore(); }
const FR = { gewand: 'uniform', farbe: '#2f4f9a', farbe2: '#eee6d0', hose: '#eee8dc', kopf: 'tschako', kopfFarbe: '#1d1a20' };
const RU = { gewand: 'uniform', farbe: '#3d6b48', farbe2: '#cfc2a0', hose: '#e6e0d0', kopf: 'tschako', kopfFarbe: '#1d1a20' };

// ---------- 1. Die Große Armee am Njemen ----------
function szeneArmiya(c, t) {
    const z = lerp(1.14, 1.3, weich(0, 20, t));
    kamera(c, { x: lerp(470, 540, weich(0, 20, t)), y: 576 - 288 / z, zoom: z }, (c) => {
        bg(c, 'armiya', (e) => {
            himmel(e, [[0, '#262552'], [.3, '#6a3f72'], [.55, '#d86a58'], [.72, '#f8a45a'], [1, '#ffd890']], 340);
            puff(e, 760, 330, 340, '#ffcf80', .9); kreis(e, 760, 330, 34, '#fff0c0'); puff(e, 760, 330, 80, '#fff6d8', .8);
            wolkenBank(e, 0, { y: 120, farbe: '#4a3156', rand: '#ff9a58', n: 6, tempo: 3, saat: 5 });
            e.fillStyle = '#1b1f35'; e.beginPath(); e.moveTo(-100, 340); for (let x = -100; x <= B + 100; x += 10) e.lineTo(x, 316 - 10 * Math.sin(x / 90) - 4 * Math.sin(x / 17)); e.lineTo(B + 100, 350); e.lineTo(-100, 350); e.closePath(); e.fill();
            e.fillStyle = verlauf(e, 0, 340, 0, 420, [[0, '#f0a070'], [.4, '#8a6a88'], [1, '#2e3258']]); e.fillRect(-100, 336, B + 200, 86);
            [[430, 412, 472, 332], [640, 414, 708, 332]].forEach(([x0, y0, x1, y1]) => {
                e.strokeStyle = '#1a1626'; e.lineWidth = 12; e.beginPath(); e.moveTo(x0, y0); e.lineTo(x1, y1); e.stroke(); e.strokeStyle = '#8a6a50'; e.lineWidth = 7; e.stroke();
                for (let k = 1; k < 7; k++) { const f = k / 7; e.fillStyle = '#1a1626'; e.beginPath(); e.ellipse(lerp(x0, x1, f) - 7, lerp(y0, y1, f) + 3, 10 - f * 4, 3, 0, 0, 6.3); e.fill(); }
            });
            e.fillStyle = verlauf(e, 0, 410, 0, 576, [[0, '#4a4a58'], [1, '#1e1a28']]); e.beginPath(); e.moveTo(-100, 412); e.quadraticCurveTo(300, 400, 430, 412); e.lineTo(470, 414); e.quadraticCurveTo(560, 410, 640, 414); e.lineTo(B + 100, 418); e.lineTo(B + 100, 600); e.lineTo(-100, 600); e.closePath(); e.fill();
            e.fillStyle = 'rgba(255,170,100,.3)'; e.fillRect(-100, 412, B + 200, 12);
            e.fillStyle = verlauf(e, 0, 440, 0, 576, [[0, 'rgba(0,0,0,0)'], [1, 'rgba(20,14,26,.7)']]); e.fillRect(0, 440, B, 140);
        });
        c.fillStyle = 'rgba(255,225,160,.55)'; const zz = zufall(3); for (let i = 0; i < 18; i++) { const yy = 340 + zz(0, 70), w = 6 + (yy - 340) * .5; c.fillRect(760 - w / 2 + Math.sin(t * 2 + i) * 6, yy, w, 1.6); }
        const P1 = [[190, 600], [330, 500], [420, 440], [440, 410], [470, 372], [500, 330], [520, 300]], P2 = [[820, 600], [720, 500], [660, 440], [645, 414], [690, 372], [708, 332], [730, 300]];
        const kol = { farbe: '#3d58a8', hmin: 9, hmax: 38, y0: 300, y1: 600, gurt: '#f0e8d0' };
        kolonne(c, P1, 34, t, .03, kol); kolonne(c, P2, 30, t, .028, { ...kol, ph: .3 }); kolonne(c, [[560, 600], [600, 520], [650, 440], [645, 414]], 12, t, .03, { ...kol, ph: .15 });
        [[.18, P1], [.33, P1], [.2, P2], [.06, P2]].forEach(([u, P]) => { const uu = (u + t * .028) % 1, [x, y] = pfadPunkt(P, uu), h = lerp(7, 30, klemm((y - 300) / 300)); linie(c, [[x, y - h * .6], [x, y - h * 2.3]], '#2a2230', Math.max(1, h * .07)); kreis(c, x, y - h * 2.4, h * .22, '#e0bc5a'); });
        [[120, 330], [260, 326], [880, 326], [960, 332]].forEach(([x, y], i) => flamme(c, x, y, 12, t, i, false));
        c.fillStyle = verlauf(c, 0, 440, 0, 576, [[0, '#2a2530'], [1, '#14111a']]); c.beginPath(); c.moveTo(-100, 600); c.lineTo(-100, 470); c.quadraticCurveTo(80, 440, 200, 452); c.quadraticCurveTo(340, 470, 440, 600); c.closePath(); c.fill();
        puff(c, 220, 480, 200, '#ffb070', .3);
        figur(c, 90, 544, 232, { ...FR, farbe: '#2a3f7a', farbe2: '#d9b25a', kopf: 'dreispitz', kopfFarbe: '#1d1a20', arme: 'zeigt', blick: 1, haut: '#e0b898' });
        NAPO(c, 210, 540, 252, 1, t);
        figur(c, 330, 548, 226, { ...FR, farbe: '#2a3f7a', farbe2: '#d9b25a', kopf: 'dreispitz', kopfFarbe: '#1d1a20', arme: 'vor', blick: 1, hand: (g) => { linie(g, [[0, 0], [.18, -.09]], '#d9b25a', .022); } });
    });
    lack(c, 'rgba(255,150,70,.05)');
}

// ---------- 2. Borodino ----------
function szeneBorodino(c, t) {
    bg(c, 'borodino', (e) => {
        himmel(e, [[0, '#3a2c3a'], [.35, '#7a4a44'], [.65, '#d08a50'], [1, '#f6c078']], 352);
        puff(e, 560, 200, 170, '#f8dca8', .9); kreis(e, 560, 200, 24, '#fff2d0');
        wolkenBank(e, 0, { y: 90, farbe: '#34262c', rand: '#e0883a', n: 8, tempo: 7, saat: 9, gr: 1.2 });
        e.fillStyle = '#6a5040'; e.beginPath(); e.moveTo(-10, 340); for (let x = -10; x <= B + 10; x += 12) e.lineTo(x, 330 - 18 * Math.sin(x / 130 + 1) - 7 * Math.sin(x / 41)); e.lineTo(B + 10, 400); e.lineTo(-10, 400); e.closePath(); e.fill();
        e.fillStyle = verlauf(e, 0, 340, 0, 576, [[0, '#7a5c46'], [.5, '#4a382e'], [1, '#2a2020']]); e.fillRect(-10, 346, B + 20, 240);
        puff(e, 520, 352, 340, '#ffb060', .3);
        e.fillStyle = '#4a362e'; e.beginPath(); e.moveTo(380, 372); e.lineTo(430, 330); e.lineTo(660, 330); e.lineTo(720, 372); e.closePath(); e.fill(); e.fillStyle = '#2a1e1c'; e.fillRect(430, 330, 230, 6);
        e.fillStyle = '#2a2020'; e.beginPath(); e.moveTo(-20, 600); e.lineTo(-20, 500); e.quadraticCurveTo(160, 450, 330, 520); e.lineTo(400, 600); e.closePath(); e.fill();
    });
    [450, 520, 590].forEach((x, i) => { linie(c, [[x, 334], [x - 34, 322 + i]], '#14101a', 8); const f = ((t * .6 + i * .33) % 1); if (f < .14) { schein(c, x - 36, 322, 50, '#ffd890', 1 - f * 5); qualm(c, x - 60, 310 - f * 120, 30 + f * 200, '#6a5a58', .8 - f * 3); } });
    for (let r = 0; r < 2; r++) for (let i = 0; i < 22; i++) {
        const x = 740 + i * 11 + r * 5, y = 372 + r * 11, f = (t * .5 + i * .137 + r * .4) % 1;
        c.fillStyle = '#1a1620'; c.fillRect(x - 2, y - 14, 4, 12); c.beginPath(); c.arc(x, y - 17, 2.4, 0, 6.3); c.fill(); linie(c, [[x + 3, y - 12], [x + 5, y - 30]], '#8a8a92', 1);
        if (f < .22) { c.globalAlpha = 1 - f / .22; kreis(c, x + 7, y - 28 - f * 20, 3 + f * 18, '#f0e4d0'); c.globalAlpha = 1; if (f < .04) kreis(c, x + 6, y - 28, 4, '#ffd070'); }
    }
    for (let i = 0; i < 6; i++) { const x = 1160 - ((t * 78 + i * 140) % 1500), y = 376 + (i % 3) * 8; reiter(c, x, y, 40 + (i % 3) * 4, { silhouette: '#1a1218', lauf: t * 9 + i }, { silhouette: '#1a1218', arme: 'hoch' }); linie(c, [[x + 4, y - 70], [x - 16, y - 92]], '#1a1218', 1.4); }
    for (let k = 0; k < 4; k++) { const x = ((k * 400 + t * (14 + k * 3)) % 1600) - 300; qualm(c, x, 360 + (k % 3) * 22, 140 + (k % 2) * 60, '#4a3a3a', .4); }
    puff(c, 160, 500, 160, '#ff9a50', .25);
    figur(c, 130, 540, 252, { gewand: 'mantel', farbe: '#3a5a44', farbe2: '#c9b060', hose: '#e8e4da', schuh: '#1a1414', haut: '#e6c4a8', haar: '#e8e4e0', kopf: 'schirmmuetze', kopfFarbe: '#ece8dc', arme: 'vor', blick: 1, armV: [.3, -.82], hand: (g) => { g.save(); g.rotate(-.2); g.fillStyle = '#4a3a2a'; g.fillRect(-.01, -.2, .028, .26); g.fillStyle = '#c9b060'; g.fillRect(-.012, -.2, .032, .02); g.restore(); } });
    figur(c, 250, 548, 232, { ...RU, farbe2: '#c24a3e', kopf: 'dreispitz', kopfFarbe: '#1d1a20', arme: 'zeigt', blick: 1 });
    const zp = t % 2.7, rueck = zp < .3 ? Math.sin(zp / .3 * 3.14) * 14 : 0;
    c.save(); c.translate(820 + rueck, 530); c.fillStyle = '#16121a';
    linie(c, [[-90, -50], [60, -30]], '#16121a', 26); linie(c, [[-110, -56], [-86, -50]], '#16121a', 32); c.beginPath(); c.arc(0, -10, 40, 0, 6.3); c.fill(); c.strokeStyle = '#2a2430'; c.lineWidth = 4; c.beginPath(); for (let k = 0; k < 8; k++) { c.moveTo(0, -10); c.lineTo(Math.cos(k * .785) * 38, -10 + Math.sin(k * .785) * 38); } c.stroke(); c.fillStyle = '#16121a'; c.fillRect(30, -34, 160, 10); c.restore();
    if (zp < .6) { const f = zp / .6; schein(c, 700, 484, 130 * (1 - f * .4), '#ffd890', 1 - f); puff(c, 690 - f * 40, 480 - f * 20, 60 + f * 160, '#d8c8b0', .8 * (1 - f)); qualm(c, 640 - f * 120, 470 - f * 50, 40 + f * 130, '#5a4a48', .7 * (1 - f * .6)); }
    figur(c, 930, 560, 200, { silhouette: '#14101a', gewand: 'uniform', kopf: 'tschako', arme: 'vor', blick: -1 }); figur(c, 980, 566, 180, { silhouette: '#14101a', gewand: 'uniform', kopf: 'tschako', arme: 'hoch', blick: -1 });
    [[380, 556], [440, 566], [320, 570]].forEach(([x, y], i) => { c.save(); c.translate(x, y); c.rotate(.6 - i * .5); c.fillStyle = '#1a161c'; c.fillRect(-9, -14, 18, 16); c.fillStyle = '#8a7a4a'; c.fillRect(-9, -3, 18, 2); c.restore(); });
    lack(c, 'rgba(255,140,60,.04)');
}

// ---------- 3. Moskau brennt ----------
function szeneMoskva(c, t) {
    bg(c, 'moskva', (e) => {
        himmel(e, [[0, '#240c14'], [.3, '#6a1c1a'], [.62, '#d84a1c'], [.85, '#ff9a3a'], [1, '#ffc260']], 420);
        puff(e, 600, 380, 520, '#ff8a2a', .75); puff(e, 520, 360, 240, '#ffd070', .5);
        for (let k = 0; k < 4; k++) { const x = 260 + k * 190; for (let j = 0; j < 7; j++) qualm(e, x + Math.sin(k * 2 + j) * 20 + j * 6, 340 - j * 48, 60 + j * 14, '#2a1416', .62); }
        const SI = '#150a0e'; e.fillStyle = SI;
        e.fillRect(300, 350, 640, 30); [330, 450, 770, 900].forEach((x, i) => { e.fillRect(x - 17, 290 - (i % 2) * 10, 34, 70); vieleck(e, [[x - 22, 292 - (i % 2) * 10], [x, 238 - (i % 2) * 10], [x + 22, 292 - (i % 2) * 10]], SI); });
        for (let x = 300; x < 940; x += 18) e.fillRect(x, 344, 10, 8);
        e.fillRect(448, 220, 26, 130); vieleck(e, [[440, 224], [461, 168], [482, 224]], SI); e.fillRect(459, 130, 3, 40); kreis(e, 460.5, 128, 5, SI);
        const bx = 610, by = 350; e.fillRect(bx - 34, by - 130, 68, 130); vieleck(e, [[bx - 38, by - 130], [bx, by - 250], [bx + 38, by - 130]], SI); e.fillRect(bx - 2, by - 280, 4, 36); kreis(e, bx, by - 282, 4, SI);
        [[-86, 70], [86, 70], [-52, 100], [52, 100], [-120, 52], [120, 52]].forEach(([dx, hh], i) => { e.fillRect(bx + dx - 16, by - hh, 32, hh); const r = 22 - (i > 3 ? 4 : 0); e.beginPath(); e.moveTo(bx + dx - r, by - hh); e.bezierCurveTo(bx + dx - r * 1.5, by - hh - r * 1.4, bx + dx - r * .5, by - hh - r * 2.3, bx + dx, by - hh - r * 3); e.bezierCurveTo(bx + dx + r * .5, by - hh - r * 2.3, bx + dx + r * 1.5, by - hh - r * 1.4, bx + dx + r, by - hh); e.fill(); });
        for (let i = 0; i < 12; i++) { const x = 40 + i * 84 + (i % 3) * 12, w = 54 + (i % 3) * 14, hh = 36 + (i % 4) * 8; e.fillRect(x, 392 - hh, w, hh); vieleck(e, [[x - 5, 392 - hh], [x + w / 2, 392 - hh - 22], [x + w + 5, 392 - hh]], SI); }
        e.fillStyle = verlauf(e, 0, 392, 0, 480, [[0, '#7a2a18'], [.4, '#4a1a1a'], [1, '#180c12']]); e.fillRect(0, 392, B, 100);
        e.fillStyle = '#0c0608'; e.fillRect(0, 470, B, 110); for (let x = 0; x < B; x += 76) e.fillRect(x + 10, 440, 46, 34);
        e.fillStyle = 'rgba(255,170,80,.55)'; e.fillRect(0, 470, B, 2); for (let x = 0; x < B; x += 76) e.fillRect(x + 10, 440, 46, 2);
    });
    for (let i = 0; i < 12; i++) { const x = 66 + i * 84 + (i % 3) * 12; flamme(c, x, 380 - (i % 4) * 8, 52 + (i % 3) * 22, t, i, i % 4 === 0); flamme(c, x + 22, 372, 34, t, i + 3, false); }
    const zr = zufall(4); c.fillStyle = 'rgba(255,150,60,.5)'; for (let i = 0; i < 40; i++) { const x = zr(0, B), y = 396 + zr(0, 80), w = 16 + zr(0, 40) * (y - 396) / 80; c.globalAlpha = .25 + .5 * Math.abs(Math.sin(t * 2 + i)); c.fillRect(x + Math.sin(t * 1.6 + i) * 6, y, 3, w * .6); } c.globalAlpha = 1;
    for (let k = 0; k < 4; k++) { const f = (t * .06 + k * .21) % 1; qualm(c, 260 + k * 190 + Math.sin(f * 6) * 24, 340 - f * 60, 80 + f * 30, '#2a1416', .35); }
    c.fillStyle = '#ffd070'; const zf = zufall(11); for (let i = 0; i < 60; i++) { const f = (t * .22 + zf()) % 1; c.globalAlpha = (1 - f) * .9; c.fillRect(zf(40, 980) + Math.sin(f * 8 + i) * 18, 380 - f * 300, 2, 2); } c.globalAlpha = 1;
    figur(c, 170, 480, 250, { silhouette: '#0c0608', gewand: 'mantel', arme: 'gefaltet', blick: 1 });
    c.save(); c.translate(170, 480); c.scale(250, 250); c.beginPath(); c.moveTo(-.12, -.955); c.quadraticCurveTo(-.06, -1.03, 0, -.985); c.quadraticCurveTo(.07, -1.03, .13, -.95); c.quadraticCurveTo(.02, -.975, -.12, -.955); c.closePath(); c.fillStyle = '#0c0608'; c.fill(); c.restore();
    figur(c, 262, 484, 226, { silhouette: '#0c0608', gewand: 'uniform', kopf: 'dreispitz', arme: 'zeigt', blick: 1 });
    lack(c, 'rgba(255,90,30,.04)');
}

// ---------- 4. Der Rückzug im Winter ----------
function szeneOtstuplenie(c, t) {
    const cam = 500 + t * 14;
    bg(c, 'otstup-himmel', (e) => {
        himmel(e, [[0, '#8a93a6'], [.5, '#c2c8d4'], [1, '#e6e9ee']], 340); puff(e, 800, 150, 160, '#fff6e8', .5);
        e.fillStyle = verlauf(e, 0, 340, 0, 576, [[0, '#dfe3ea'], [1, '#aab2c0']]); e.fillRect(-10, 336, B + 20, 250);
    });
    c.save(); c.translate(-(cam - 500) * .2, 0); bg(c, 'otstup-wald', (e) => {
        e.fillStyle = '#58606e'; e.beginPath(); e.moveTo(-100, 352); for (let x = -100; x <= B + 400; x += 12) e.lineTo(x, 330 - 12 * Math.sin(x / 80) - 18 * Math.sin(x / 200)); e.lineTo(B + 400, 380); e.lineTo(-100, 380); e.closePath(); e.fill();
        for (let i = 0; i < 40; i++) { const x = -80 + i * 36, h = 40 + (i % 5) * 9; vieleck(e, [[x - 8, 340], [x, 340 - h], [x + 8, 340]], '#3c4452'); }
    }, -100, B + 600); c.restore();
    c.fillStyle = 'rgba(232,236,242,.45)'; c.fillRect(0, 300, B, 80);
    c.save(); c.translate(-(cam - 500) * .35, 0); [[280, 352], [330, 350], [880, 356]].forEach(([x, y], i) => reiter(c, x, y, 24, { silhouette: '#454c5c', lauf: t * 7 + i }, { silhouette: '#454c5c', arme: 'hoch' })); c.restore();
    kamera(c, { x: cam, y: 288 }, (c) => {
        c.strokeStyle = 'rgba(110,122,142,.5)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-100, 470); c.quadraticCurveTo(500, 440, 1900, 466); c.stroke();
        c.beginPath(); c.ellipse(1010, 470, 120, 24, 0, 0, 6.3); c.fillStyle = '#f2f4f8'; c.fill(); c.beginPath(); c.ellipse(1050, 452, 70, 16, 0, 0, 6.3); c.fill();
        c.save(); c.translate(1040, 440); c.strokeStyle = '#3a2e2a'; c.lineWidth = 8; c.beginPath(); c.arc(0, 0, 44, 0, 6.3); c.stroke(); c.lineWidth = 4; c.beginPath(); for (let k = 0; k < 8; k++) { c.moveTo(0, 0); c.lineTo(Math.cos(k * .785 + .2) * 44, Math.sin(k * .785 + .2) * 44); } c.stroke(); kreis(c, 0, 0, 7, '#3a2e2a'); c.beginPath(); c.ellipse(0, 30, 90, 24, 0, 0, 6.3); c.fillStyle = '#f2f4f8'; c.fill(); c.restore();
        const farb = ['#4a5068', '#5a4a4a', '#4a5a5a', '#6a5a52', '#3e4660'];
        for (let i = 0; i < 14; i++) {
            const x = 40 + i * 118 + t * 14 + ((i * 53) % 40), y = 454 + (i % 4) * 9, h = 150 + (i % 3) * 12, fr = t * 2.6 + i * 1.4;
            gebeugt(c, x, y - Math.abs(Math.sin(fr)) * 2.5, h, { gewand: 'mantel', farbe: farb[i % 5], farbe2: '#8a8a98', hose: '#5a5a66', schuh: '#2a2630', kopf: i % 3 ? 'tuch' : 'pelz', kopfFarbe: i % 3 ? '#7a6a5a' : '#3a3036', haut: '#c9a898', arme: 'vor', gang: fr * .8, blick: 1, haar: '#3a3030', umhang: i % 2 ? '#6a6a74' : null, bart: i % 4 === 0 ? '#6a6a6a' : null }, .16 + (i % 3) * .05);
        }
        const ax = 40 + 5 * 118 + t * 14 + 6; linie(c, [[ax + 28, 380], [ax + 28, 250]], '#3a2e2a', 4); kreis(c, ax + 28, 244, 9, '#b89a4a'); c.beginPath(); for (let k = 0; k <= 7; k++) c.lineTo(ax + 28 + k * 8, 262 + Math.sin(k * .9 - t * 6) * 5 + k * 1.4); for (let k = 7; k >= 0; k--) c.lineTo(ax + 28 + k * 8, 296 + Math.sin(k * .9 - t * 6) * 5 + k * 2.4); c.closePath(); c.fillStyle = '#9a3a3a'; c.fill();
        [[80, 470, 330], [760, 480, 300], [1280, 476, 340], [1700, 474, 310]].forEach(([x, y, h], i) => birke(c, x, y, h, null, t, i));
    });
    c.fillStyle = verlauf(c, 0, 280, 0, 420, [[0, 'rgba(225,230,238,0)'], [.5, 'rgba(225,230,238,.5)'], [1, 'rgba(225,230,238,0)']]); c.fillRect(0, 280, B, 140);
    schnee(c, t, { n: 150, saat: 4, wind: 60, gr: 1.1 }); schnee(c, t * 1.3, { n: 60, saat: 8, wind: 90, gr: 1.9, farbe: '#ffffff' });
    c.fillStyle = 'rgba(190,200,220,.18)'; c.fillRect(0, 0, B, H);
    lack(c, 'rgba(120,150,200,.06)');
}

// ---------- 5. An der Beresina ----------
function szeneBerezina(c, t) {
    const cam = lerp(420, 640, weich(0, 20, t)), sx = 880 - (cam - 520) * .2;
    bg(c, 'bere-himmel', (e) => {
        himmel(e, [[0, '#a2a4b4'], [.45, '#dcc4c0'], [1, '#f0b8a0']], 340);
        e.fillStyle = verlauf(e, 0, 340, 0, 470, [[0, '#a8a8b8'], [.5, '#6a7288'], [1, '#2e3448']]); e.fillRect(-10, 340, B + 20, 240);
    });
    puff(c, sx, 320, 300, '#ff9a6a', .6); kreis(c, sx, 320, 38, '#ffd8b0'); puff(c, sx, 320, 90, '#ffb080', .6);
    c.save(); c.translate(-(cam - 520) * .3, 0); bg(c, 'bere-huegel', (e) => { e.fillStyle = '#6a5a66'; e.beginPath(); e.moveTo(-100, 350); for (let x = -100; x <= B + 400; x += 14) e.lineTo(x, 326 - 12 * Math.sin(x / 100 + 2) - 6 * Math.sin(x / 27)); e.lineTo(B + 400, 360); e.lineTo(-100, 360); e.closePath(); e.fill(); }, -100, B + 600); c.restore();
    for (let i = 0; i < 16; i++) { const x = ((i * 160 - t * (10 + (i % 4) * 5)) % 1500 + 1500) % 1500 - 200 - (cam - 520) * (.4 + (i % 3) * .2), y = 352 + (i * 37) % 110, w = 30 + (i % 4) * 22; c.beginPath(); c.moveTo(x, y); c.lineTo(x + w * .5, y - 4); c.lineTo(x + w, y + 1); c.lineTo(x + w * .8, y + 6); c.lineTo(x + w * .1, y + 6); c.closePath(); c.fillStyle = 'rgba(232,238,246,.85)'; c.fill(); }
    c.fillStyle = 'rgba(255,170,120,.28)'; for (let i = 0; i < 20; i++) c.fillRect(sx - 40 + (i % 5) * 18, 346 + i * 2.6, 40 - i, 1.4);
    for (let i = 0; i < 5; i++) { const x = 560 + i * 90 - (cam - 520) * .3, f = (t * .7 + i * .37) % 1; if (f < .16) puff(c, x, 330, 40, '#ffd890', 1 - f * 6); qualm(c, x + 20 + f * 40, 316 - f * 40, 20 + f * 60, '#5a4a52', .35 * (1 - f)); }
    kamera(c, { x: cam, y: 288 }, (c) => {
        const bruecke = (x0, y0, x1, y1) => {
            for (let k = 0; k <= 12; k++) { const f = k / 12, x = lerp(x0, x1, f), y = lerp(y0, y1, f); linie(c, [[x - 5, y], [x - 8, y + 60 + 20 * f]], '#1a1620', 4); linie(c, [[x + 5, y], [x + 8, y + 60 + 20 * f]], '#1a1620', 4); }
            c.strokeStyle = '#16121a'; c.lineWidth = 14; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.stroke();
        };
        bruecke(-40, 430, 560, 396);
        c.strokeStyle = '#16121a'; c.lineWidth = 14; c.beginPath(); c.moveTo(560, 396); c.lineTo(640, 432); c.stroke(); linie(c, [[640, 432], [700, 440]], '#16121a', 8); linie(c, [[740, 388], [980, 360]], '#16121a', 12);
        for (let i = 0; i < 14; i++) { const x = ((i * 42 + t * 18) % 640) - 20, y = lerp(430, 396, (x + 40) / 600) - 2, h = 30 + (i % 3) * 3; c.fillStyle = '#16121a'; c.fillRect(x - 4, y - h * .7, 8, h * .6); c.beginPath(); c.arc(x, y - h * .82, 4, 0, 6.3); c.fill(); }
        c.fillStyle = verlauf(c, 0, 420, 0, 576, [[0, '#2a2430'], [1, '#100c14']]); c.beginPath(); c.moveTo(-200, 600); c.lineTo(-200, 436); c.quadraticCurveTo(60, 420, 200, 450); c.lineTo(360, 600); c.closePath(); c.fill();
        const z = zufall(15); for (let i = 0; i < 20; i++) { const x = z(-100, 280), y = 470 + z(0, 70), h = z(100, 170), fr = t * 3 + i; figur(c, x, y - Math.abs(Math.sin(fr)) * 2, h, { silhouette: '#0e0a12', gewand: i % 3 ? 'mantel' : 'hemd', kopf: i % 4 === 0 ? 'tschako' : null, arme: i % 3 === 0 ? 'hoch' : 'vor', blick: 1, gang: i % 5 ? undefined : fr }); }
        c.save(); c.translate(300, 520); c.fillStyle = '#0e0a12'; c.fillRect(-60, -70, 120, 40); c.beginPath(); c.arc(-34, -18, 26, 0, 6.3); c.fill(); c.beginPath(); c.arc(40, -18, 26, 0, 6.3); c.fill(); c.restore();
        pferd(c, 170, 546, 120, { silhouette: '#0e0a12', blick: 1, lauf: t * 2 });
    });
    c.fillStyle = verlauf(c, 0, 300, 0, 420, [[0, 'rgba(240,215,205,0)'], [.5, 'rgba(240,215,205,.55)'], [1, 'rgba(240,215,205,0)']]); c.fillRect(0, 300, B, 120);
    schnee(c, t, { n: 70, saat: 2, wind: 30 });
    lack(c, 'rgba(255,150,100,.04)');
}

// ---------- 6. Paris, 1814 ----------
function szeneParizh(c, t) {
    bg(c, 'parizh', (e) => {
        himmel(e, [[0, '#7fb4e8'], [.5, '#c8e0f2'], [1, '#fdf0d0']], 362);
        puff(e, 200, 120, 200, '#fff8d8', .8);
        wolkenBank(e, 0, { y: 90, farbe: '#fffaf0', rand: '#f2c8b0', n: 5, tempo: 4, saat: 7, a: .9 });
        const dx = 760; e.fillStyle = '#e6d8bc'; e.fillRect(dx - 110, 270, 220, 90); e.fillStyle = '#d8c8a8'; e.fillRect(dx - 60, 230, 120, 40);
        e.beginPath(); e.moveTo(dx - 56, 230); e.bezierCurveTo(dx - 60, 170, dx - 30, 150, dx, 142); e.bezierCurveTo(dx + 30, 150, dx + 60, 170, dx + 56, 230); e.closePath(); e.fillStyle = verlauf(e, dx - 56, 0, dx + 56, 0, [[0, '#b8902a'], [.4, '#f4d870'], [1, '#a88020']]); e.fill(); linie(e, [[dx, 142], [dx, 108]], '#d9b040', 3);
        const haus = (x, w, h, f, hell) => { e.fillStyle = verlauf(e, x, 0, x + w, 0, [[0, heller(f, hell)], [1, dunkler(f, .08)]]); e.fillRect(x, 360 - h, w, h + 40); e.fillStyle = '#6a7a96'; e.fillRect(x - 4, 356 - h, w + 8, 12); for (let j = 0; j < 4; j++) for (let k = 0; k < Math.floor(w / 34); k++) { e.fillStyle = '#5a6a8a'; e.fillRect(x + 8 + k * 34, 380 - h + j * 40, 16, 26); e.fillStyle = '#2a2a3a'; e.fillRect(x + 4 + k * 34, 408 - h + j * 40, 24, 3); } };
        haus(-20, 150, 220, '#f0e0c0', .1); haus(130, 120, 260, '#ecd8b8', .05); haus(850, 120, 250, '#f0e0c0', .08); haus(960, 120, 210, '#e8d4b4', .05);
        e.fillStyle = '#d8c8a8'; e.fillRect(0, 358, B, 22); e.fillStyle = verlauf(e, 0, 380, 0, 576, [[0, '#cfc2a2'], [1, '#a8987a']]); e.fillRect(0, 380, B, 200);
        [[250, 400, 1], [360, 392, .8], [670, 394, .85], [770, 402, 1.05]].forEach(([x, y, s]) => { linie(e, [[x, y], [x, y - 90 * s]], '#4a3a2a', 9 * s); [[0, -110], [-40, -96], [40, -100], [-20, -140], [24, -134]].forEach(([dx2, dy], k) => puff(e, x + dx2 * s, y + dy * s, 48 * s, k % 2 ? '#5f9a52' : '#78b060', .95)); [[-30, -118], [20, -148], [44, -108]].forEach(([dx2, dy]) => puff(e, x + dx2 * s, y + dy * s, 14 * s, '#fff2f4', .9)); });
    });
    c.fillStyle = '#fff0f4'; const zp = zufall(6); for (let i = 0; i < 40; i++) { const f = (t * .12 + zp()) % 1, x = (zp(0, B) + f * 90 + Math.sin(t + i) * 20) % B, y = f * 520; c.globalAlpha = .8; c.beginPath(); c.ellipse(x, y, 3.4, 1.8, f * 6, 0, 6.3); c.fill(); } c.globalAlpha = 1;
    for (let i = 0; i < 12; i++) {
        const left = i < 6, x = left ? 20 + i * 62 : 680 + (i - 6) * 56 + 20, y = 448 + (i % 3) * 10, h = 150 + (i % 4) * 10, frau = i % 3 === 1;
        figur(c, x, y - Math.abs(Math.sin(t * 3 + i * 1.3)) * 4, h, { gewand: frau ? 'kleid' : 'mantel', frau, farbe: ['#c8708a', '#6a82b0', '#e0c070', '#7aa88a', '#d8d0c8'][i % 5], farbe2: '#f0e6d0', hose: '#4a4a5a', kopf: frau ? null : 'zylinder', kopfFarbe: '#2a2630', haar: frau ? '#6a4a3a' : '#4a3a30', arme: 'hoch', blick: left ? 1 : -1 });
    }
    puff(c, 512, 400, 360, '#fff0c0', .35);
    for (let i = 0; i < 3; i++) { const x = 330 + i * 160, y = 396 + (i % 2) * 6; reiter(c, x, y, 62, { farbe: ['#6a4a30', '#3a3030', '#8a6a48'][i], lauf: t * 3 + i }, { ...RU, arme: 'vor', decke: '#c24a3e' }); }
    for (let i = 0; i < 4; i++) { const x = 250 + i * 140, y = 420; reiter(c, x, y, 78, { farbe: ['#8a6a48', '#4a3a30', '#6a5040', '#b89a78'][i], lauf: t * 3 + i * 1.4 }, { gewand: 'kaftan', farbe: '#2a4a8a', farbe2: '#c24a3e', kopf: 'pelz', kopfFarbe: '#2a2630', arme: 'hoch', decke: '#c24a3e', bart: '#4a3a2a' }); linie(c, [[x + 22, y - 130], [x + 30, y - 215]], '#3a2a1a', 2.4); }
    sock(c, 520, 506); reiter(c, 520, 500 + Math.sin(t * 3) * 1.5, 172, { farbe: '#c8c8d0', lauf: t * 3.2 }, { gewand: 'uniform', farbe: '#3d6b48', farbe2: '#d9b25a', kopf: 'dreispitz', kopfFarbe: '#1d1a20', arme: 'salut', decke: '#c24a3e', haut: '#eccfb8', haar: '#c9b080', hose: '#f0ecdc' });
    c.save(); c.translate(520 + 172 * .05, 500 - 172 * 1.7); c.beginPath(); for (let k = 0; k < 9; k++) c.lineTo(-30 + k * 7, -4 - Math.sin(k * .5) * 6 + Math.sin(t * 5 + k) * 1.2); c.strokeStyle = '#3d9a4a'; c.lineWidth = 5; c.stroke(); c.restore();
    const fx = 180; linie(c, [[fx, 470], [fx, 210]], '#4a3a2a', 4); c.beginPath(); for (let k = 0; k <= 9; k++) c.lineTo(fx + k * 8, 212 + Math.sin(k * .8 - t * 4) * 4 + k * .6); for (let k = 9; k >= 0; k--) c.lineTo(fx + k * 8, 262 + Math.sin(k * .8 - t * 4) * 4 + k * .6); c.closePath(); c.fillStyle = '#e8e4da'; c.fill(); kreis(c, fx + 36, 238, 10, '#d9b040');
    lack(c, 'rgba(255,220,140,.06)', .4);
}
function sock(c, x, y) { c.save(); c.globalAlpha = .3; c.fillStyle = '#3a2a2a'; c.beginPath(); c.ellipse(x, y, 130, 12, 0, 0, 6.3); c.fill(); c.restore(); }

export default {
    id: 'voyna1812',
    plakat: { szene: 'moskva', t: 5 },
    szenen: { armiya: szeneArmiya, borodino: szeneBorodino, moskva: szeneMoskva, otstuplenie: szeneOtstuplenie, berezina: szeneBerezina, parizh: szeneParizh },
};
