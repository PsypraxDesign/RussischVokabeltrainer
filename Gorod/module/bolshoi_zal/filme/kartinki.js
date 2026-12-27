// Konzert „Bilder einer Ausstellung“: Orchester auf der Bühne, darüber das jeweilige Bild im Rahmen (selbst gemalt).
import { B, H, verlauf, kreis, vieleck, linie, schein, weich, lerp, zufall, figur, ebene } from './pinsel.js';
import { BODEN, buehne } from './tanz.js';

const R = { x: 282, y: 52, w: 460, h: 288 };
function saal(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#1c2a24'], [1, '#3a5444']]); e.fillRect(0, 0, B, 420);
    for (let x = 90; x < B; x += 56) linie(e, [[x, 0], [x, 400]], 'rgba(255,230,180,.07)', 8);
    [[110, 120], [840, 120]].forEach(([x, y]) => { e.fillStyle = '#b98f3a'; e.fillRect(x, y, 80, 110); e.fillStyle = '#4a5a6a'; e.fillRect(x + 9, y + 9, 62, 92); });
}
function orchester(c, t) {
    for (let i = 0; i < 8; i++) {
        const x = 150 + i * 106 + (i > 3 ? 20 : 0), y = 446 - (i % 2) * 10;
        figur(c, x, y, 112, { gewand: 'anzug', farbe: '#14141a', haar: i % 3 ? '#3a2a1c' : '#8a7a62', frau: i % 3 === 1, armV: [0.24 + Math.sin(t * 7 + i * 1.9) * 0.05, -0.56], armH: [0.08, -0.6], blick: i < 4 ? 1 : -1 });
        c.save(); c.translate(x + (i < 4 ? 20 : -20), y - 62); c.rotate((i < 4 ? -1 : 1) * 0.5); kreis(c, 0, 0, 15, '#a85a2a', 10); linie(c, [[10, 0], [34, 0]], '#4a2a14', 4); c.restore();
    }
    figur(c, 512, BODEN + 26, 150, { gewand: 'anzug', farbe: '#0c0c10', haar: '#9a958e', arme: null, armV: [0.3, -0.86 + Math.sin(t * 3.4) * 0.16], armH: [-0.28, -0.8 - Math.sin(t * 3.4) * 0.14] });
}
function rahmen(c, male, t) {
    const { x, y, w, h } = R;
    c.fillStyle = '#d9ae45'; c.fillRect(x - 18, y - 18, w + 36, h + 36); c.fillStyle = '#8a6a22'; c.fillRect(x - 6, y - 6, w + 12, h + 12);
    c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); c.translate(x, y); male(c, t, w, h); c.restore();
    [[x - 12, y - 12], [x + w + 12, y - 12], [x - 12, y + h + 12], [x + w + 12, y + h + 12]].forEach(([a, b]) => kreis(c, a, b, 9, '#f4d98a'));
    linie(c, [[512, 0], [x + 60, y - 18]], '#c9b27a', 2); linie(c, [[512, 0], [x + w - 60, y - 18]], '#c9b27a', 2);
}
const szene = (male) => (c, t) => { buehne(c, 'vystavka', saal, { boden: ['#7a5a38', '#2a1c10'] }); rahmen(c, male, t); orchester(c, t); };

function bildnis(c, t, w, h) {           // der Freund am Zeichentisch
    c.fillStyle = verlauf(c, 0, 0, 0, h, [[0, '#8a6a52'], [1, '#4a3428']]); c.fillRect(0, 0, w, h);
    figur(c, w / 2, h + 110, 320, { gewand: 'anzug', farbe: '#2a2a32', haar: '#4a2f1c', bart: '#4a2f1c', bartKurz: true, arme: 'gefaltet' });
    schein(c, 90, 90, 120, '#ffd890', 0.45);
}
function ausstellung(c, t, w, h) {
    c.fillStyle = '#c9b8a0'; c.fillRect(0, 0, w, h); c.fillStyle = '#8a6a48'; c.fillRect(0, h - 70, w, 70);
    [[24, 34, 90, 110, '#4a6a8a'], [134, 60, 120, 80, '#8a4a3a'], [274, 30, 70, 120, '#4a7a52'], [364, 52, 76, 86, '#8a7a3a']].forEach(([x, y, b, hh, f]) => { c.fillStyle = '#b98f3a'; c.fillRect(x - 6, y - 6, b + 12, hh + 12); c.fillStyle = f; c.fillRect(x, y, b, hh); kreis(c, x + b / 2, y + hh * 0.4, Math.min(b, hh) * 0.2, 'rgba(255,255,255,.5)'); });
    [[60, '#2f4a6a'], [190, '#7a2a3a'], [350, '#2a2a2a']].forEach(([x, f], i) => figur(c, x + Math.sin(t * 0.4 + i * 2) * 14, h - 6, 130, { gewand: i === 1 ? 'kleid' : 'anzug', frau: i === 1, farbe: f, kopf: i === 2 ? 'zylinder' : null, arme: i === 0 ? 'zeigt' : 'gefaltet' }));
}
function galerie(c, t, w, h) {          // Prohulka: Bilder ziehen vorbei
    c.fillStyle = '#a89478'; c.fillRect(0, 0, w, h); c.fillStyle = '#6a4a30'; c.fillRect(0, h - 60, w, 60);
    const F = ['#4a6a8a', '#8a4a3a', '#4a7a52', '#8a7a3a', '#6a4a7a'];
    for (let i = 0; i < 9; i++) { const x = i * 150 - (t * 34) % 750; c.fillStyle = '#d9ae45'; c.fillRect(x + 20, 46, 108, 134); c.fillStyle = F[i % 5]; c.fillRect(x + 28, 54, 92, 118); vieleck(c, [[x + 34, 166], [x + 70, 96 + (i % 3) * 12], [x + 114, 166]], 'rgba(255,255,255,.35)'); }
    figur(c, w / 2, h - 8, 140, { gewand: 'anzug', farbe: '#2a2a32', bart: '#3a2418', haar: '#3a2418', gang: t * 5, arme: 'gefaltet' });
}
function gnom(c, t, w, h) {
    c.fillStyle = verlauf(c, 0, 0, 0, h, [[0, '#2a2440'], [1, '#5a4a5a']]); c.fillRect(0, 0, w, h);
    c.fillStyle = '#3a3428'; c.fillRect(0, h - 44, w, 44);
    const p = (t * 0.55) % 2, x = 60 + (p < 1 ? p : 2 - p) * (w - 120), sprung = Math.abs(Math.sin(t * 5.2)) * (Math.sin(t * 1.3) > 0 ? 44 : 14), dreh = Math.sin(t * 5.2) * 0.16;
    c.save(); c.translate(x, h - 36 - sprung); c.rotate(dreh); c.scale(p < 1 ? 1 : -1, 1);
    linie(c, [[-12, -34], [-34, -16], [-20, 0]], '#4a6a3a', 13); linie(c, [[12, -34], [30, -22], [44, 0]], '#4a6a3a', 13);
    kreis(c, 0, -62, 34, '#8a3a2a', 36); kreis(c, 6, -112, 28, '#d9a882'); vieleck(c, [[-24, -122], [34, -122], [-30, -178]], '#b8282e'); kreis(c, -30, -178, 7, '#f4d35e');
    vieleck(c, [[-12, -104], [34, -104], [14, -56]], '#e8e4dc'); kreis(c, 16, -118, 4, '#20160f'); kreis(c, 34, -110, 8, '#c98a6a');
    linie(c, [[18, -74], [52, -90]], '#8a3a2a', 11);
    c.restore();
}
function schlossbild(c, t, w, h) {
    c.fillStyle = verlauf(c, 0, 0, 0, h, [[0, '#2a2a52'], [0.7, '#c97a52'], [1, '#e8b070']]); c.fillRect(0, 0, w, h);
    kreis(c, 80, 66, 30, '#f7e8c0');
    c.fillStyle = '#3a2e3a'; c.fillRect(170, 120, 190, 130);
    [[170, 90], [346, 70], [262, 56]].forEach(([x, y]) => { c.fillRect(x - 26, y, 52, 250 - y); vieleck(c, [[x - 34, y], [x, y - 46], [x + 34, y]], '#2a1e2a'); for (let i = -1; i <= 1; i++) c.fillRect(x + i * 18 - 6, y - 4, 12, 8); c.fillStyle = '#ffd070'; c.fillRect(x - 7, y + 30, 14, 22); c.fillStyle = '#3a2e3a'; });
    c.fillStyle = '#2a3428'; c.fillRect(0, 244, w, 44);
    figur(c, 108, h - 12, 130, { gewand: 'kaftan', farbe: '#5a2a5a', farbe2: '#e0b64c', haar: '#6a4522', kopf: 'barett', armV: [0.18 + Math.sin(t * 4) * 0.02, -0.5], armH: [0.04, -0.6] });
    c.save(); c.translate(122, h - 82); c.rotate(-0.6); kreis(c, 0, 0, 20, '#a86a2a', 14); linie(c, [[14, 0], [46, 0]], '#4a2a14', 5); c.restore();
    for (let i = 0; i < 3; i++) { const p = (t * 0.3 + i / 3) % 1; const x = 140 + p * 120, y = 190 - p * 110 + Math.sin(p * 9) * 10; kreis(c, x, y, 6, `rgba(255,240,200,${1 - p})`); linie(c, [[x + 5, y], [x + 5, y - 20]], `rgba(255,240,200,${1 - p})`, 2.4); }
}
function huette(c, x, y, g, t) {
    c.save(); c.translate(x, y); c.scale(g, g); c.rotate(Math.sin(t * 2.2) * 0.05);
    [-1, 1].forEach(s => { const heb = Math.max(0, Math.sin(t * 4.4 + (s > 0 ? Math.PI : 0))) * 14; linie(c, [[s * 30, -80], [s * 44, -44 - heb], [s * 34, -6 - heb]], '#e0a030', 9); [-18, 0, 18].forEach(d => linie(c, [[s * 34, -8 - heb], [s * 34 + d, 4 - heb]], '#e0a030', 6)); });
    c.fillStyle = '#7a5230'; c.fillRect(-66, -176, 132, 98); for (let i = 0; i < 7; i++) linie(c, [[-66, -170 + i * 14], [66, -170 + i * 14]], '#5a3a20', 3);
    vieleck(c, [[-84, -172], [0, -246], [84, -172]], '#4a3420'); linie(c, [[0, -246], [0, -262]], '#4a3420', 5);
    c.fillStyle = '#ffd060'; c.fillRect(-24, -148, 48, 42); linie(c, [[0, -148], [0, -106]], '#5a3a20', 4); linie(c, [[-24, -127], [24, -127]], '#5a3a20', 4);
    c.restore();
}
function wald(c, w, h) { c.fillStyle = verlauf(c, 0, 0, 0, h, [[0, '#0e1a30'], [1, '#2a4050']]); c.fillRect(0, 0, w, h); const z = zufall(12); for (let i = 0; i < 26; i++) { const x = z(0, w), hh = z(60, 180); vieleck(c, [[x - hh * 0.22, h - 24], [x, h - 24 - hh], [x + hh * 0.22, h - 24]], '#10262a'); } c.fillStyle = '#1c2a20'; c.fillRect(0, h - 28, w, 28); }
function izba(c, t, w, h) { wald(c, w, h); kreis(c, w - 70, 56, 28, '#f4efd8'); huette(c, w / 2 + Math.sin(t * 0.9) * 40, h - 18, 0.95, t); }
function stupa(c, t, w, h) {
    wald(c, w, h); kreis(c, 90, 70, 44, '#f4efd8');
    const x = ((t * 70) % (w + 220)) - 110, y = 130 + Math.sin(t * 2.4) * 26;
    c.save(); c.translate(x, y); c.rotate(0.12 + Math.sin(t * 2.4) * 0.06);
    linie(c, [[-20, -26], [-92, 16]], '#8a6a3a', 6); for (let i = 0; i < 9; i++) linie(c, [[-90, 14], [-118 + i * 3, 36 + i * 3]], '#c9a85a', 3);
    kreis(c, 0, -74, 19, '#c9a882'); vieleck(c, [[14, -78], [40, -66], [14, -64]], '#b98a62'); vieleck(c, [[-20, -82], [4, -102], [24, -86]], '#5a2a3a'); linie(c, [[-10, -68], [-46, -50]], '#c8c4bc', 5); kreis(c, 8, -78, 4, '#c92a2a');
    vieleck(c, [[-22, -58], [20, -58], [30, -6], [-30, -6]], '#3a2a44');
    vieleck(c, [[-40, -14], [40, -14], [28, 46], [-28, 46]], '#6a4a2a'); linie(c, [[-40, -12], [40, -12]], '#8a6a3a', 8); linie(c, [[-33, 16], [33, 16]], '#3a2818', 5);
    c.restore();
}
function tor(c, t, w, h) {
    c.fillStyle = verlauf(c, 0, 0, 0, h, [[0, '#5a86c0'], [1, '#f4d9a0']]); c.fillRect(0, 0, w, h);
    schein(c, w / 2, 130, 210, '#fff0b0', 0.35 + 0.25 * weich(1, 6, t));
    c.fillStyle = '#e8dcc0'; c.fillRect(70, 110, w - 140, h - 110);
    c.fillStyle = '#b8402e'; for (let x = 70; x < w - 70; x += 22) c.fillRect(x, 120, 11, 11);
    const auf = weich(1.5, 6, t);
    c.fillStyle = '#ffe8a0'; c.beginPath(); c.moveTo(w / 2 - 70, h); c.lineTo(w / 2 - 70, 190); c.arc(w / 2, 190, 70, Math.PI, 0); c.lineTo(w / 2 + 70, h); c.fill();
    [-1, 1].forEach(s => { const b = 70 * (1 - auf * 0.75); c.fillStyle = '#6a4424'; c.fillRect(s < 0 ? w / 2 - 70 : w / 2 + 70 - b, 150, b, h - 150); });
    [[w / 2, 108, 34], [100, 110, 24], [w - 100, 110, 24]].forEach(([x, y, r]) => { c.fillStyle = '#e8dcc0'; c.fillRect(x - r, y - 26, r * 2, 30); c.beginPath(); c.moveTo(x - r * 0.9, y - 26); c.bezierCurveTo(x - r * 1.5, y - 26 - r, x - r * 0.1, y - 26 - r * 1.2, x, y - 26 - r * 1.9); c.bezierCurveTo(x + r * 0.1, y - 26 - r * 1.2, x + r * 1.5, y - 26 - r, x + r * 0.9, y - 26); c.fillStyle = '#d9ae45'; c.fill(); });
    [120, w - 120].forEach((x, i) => { const a = Math.sin(t * 4 + i * 2) * 0.5; c.save(); c.translate(x, 160); c.rotate(a); c.beginPath(); c.moveTo(-10, 0); c.quadraticCurveTo(-14, 28, -24, 36); c.lineTo(24, 36); c.quadraticCurveTo(14, 28, 10, 0); c.fillStyle = '#8a6a2a'; c.fill(); kreis(c, -a * 18, 40, 5, '#4a3820'); c.restore(); });
}
function noten(c, t, w, h) {
    c.fillStyle = '#f4ecd4'; c.fillRect(0, 0, w, h);
    for (let k = 0; k < 6; k++) { const y = 30 + k * 44; for (let i = 0; i < 5; i++) linie(c, [[20, y + i * 6], [w - 20, y + i * 6]], '#8a8070', 1); const z = zufall(k + 5); const bis = w * weich(k * 0.9, k * 0.9 + 1.6, t); for (let x = 40; x < Math.min(bis, w - 30); x += 24) { const yy = y + Math.floor(z(0, 5)) * 6; kreis(c, x, yy, 5.5, '#201a14', 4); linie(c, [[x + 5, yy], [x + 5, yy - 24]], '#201a14', 1.8); } }
}

export default {
    id: 'kartinki',
    plakat: { szene: 'izba', t: 3 },
    szenen: { pamyat: szene(bildnis), gartman: szene(ausstellung), progulka: szene(galerie), gnom: szene(gnom), zamok: szene(schlossbild), izba: szene(izba), stupa: szene(stupa), vorota: szene(tor), ravel: szene(noten) },
};
