// Aufführung „Boris Godunow“: Kathedralenplatz, Krönung, Mönchszelle, Grenze, Palast. Texte: werkzeuge/bolschoi/film_boris.py.
import { B, H, verlauf, kreis, vieleck, linie, schein, weich, lerp, zufall, figur } from './pinsel.js';
import { BODEN, buehne, spot } from './tanz.js';

function zwiebel(e, x, y, r, f) { e.beginPath(); e.moveTo(x - r * 0.7, y); e.bezierCurveTo(x - r * 1.5, y - r * 1.1, x - r * 0.15, y - r * 1.3, x, y - r * 2.1); e.bezierCurveTo(x + r * 0.15, y - r * 1.3, x + r * 1.5, y - r * 1.1, x + r * 0.7, y); e.fillStyle = f; e.fill(); linie(e, [[x, y - r * 2.1], [x, y - r * 2.6]], '#e8c34a', 4); linie(e, [[x - r * 0.25, y - r * 2.4], [x + r * 0.25, y - r * 2.4]], '#e8c34a', 4); }
function platz(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#8a9ab4'], [1, '#e8d8c0']]); e.fillRect(0, 0, B, 420);
    const kirche = (x, b, h) => { e.fillStyle = '#f2ede2'; e.fillRect(x - b / 2, 400 - h, b, h); for (let i = 0; i < 3; i++) { const px = x - b / 3 + i * b / 3; e.beginPath(); e.arc(px, 400 - h, b / 6, Math.PI, 0); e.fill(); e.fillRect(px - 15, 400 - h - b / 6 - 26, 30, 34); zwiebel(e, px, 400 - h - b / 6 - 24, i === 1 ? 30 : 24, '#d9ae45'); e.fillStyle = '#f2ede2'; e.fillStyle = '#f2ede2'; } e.fillStyle = '#6a5a48'; for (let i = 0; i < 4; i++) e.fillRect(x - b / 2 + 24 + i * b / 4, 400 - h * 0.6, 14, 44); e.fillStyle = '#f2ede2'; };
    kirche(300, 210, 170); kirche(730, 240, 190);
    e.fillStyle = '#9c4538'; e.fillRect(0, 330, B, 80); for (let x = 0; x < B; x += 40) e.fillRect(x, 312, 24, 20);
}
function zelle(e) {
    e.fillStyle = '#2a1f1a'; e.fillRect(0, 0, B, 420);
    for (let y = 40; y < 400; y += 44) for (let x = (y % 88 ? 0 : 50); x < B; x += 100) { e.fillStyle = 'rgba(255,200,140,.07)'; e.fillRect(x + 3, y + 3, 94, 38); }
    e.fillStyle = '#16244a'; e.beginPath(); e.moveTo(700, 230); e.lineTo(700, 140); e.arc(750, 140, 50, Math.PI, 0); e.lineTo(800, 230); e.fill(); linie(e, [[750, 90], [750, 230]], '#4a3826', 6); linie(e, [[700, 160], [800, 160]], '#4a3826', 6);
    e.fillStyle = '#8a6a2a'; e.fillRect(216, 110, 74, 96); e.fillStyle = '#e0b64c'; e.fillRect(222, 116, 62, 84); kreis(e, 253, 146, 18, '#8a4a2a'); vieleck(e, [[232, 200], [253, 162], [274, 200]], '#7a2a2a');
}
function grenze(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#2a2e4a'], [1, '#8a7a8a']]); e.fillRect(0, 0, B, 420);
    const z = zufall(6);
    for (let i = 0; i < 60; i++) { const x = z(-20, B + 20), h = z(80, 210); vieleck(e, [[x - h * 0.22, 400], [x, 400 - h], [x + h * 0.22, 400]], i % 2 ? '#22303a' : '#2e404a'); }
    linie(e, [[790, 260], [790, 410]], '#d8d2c2', 16); for (let k = 0; k < 6; k++) linie(e, [[782, 270 + k * 24], [798, 284 + k * 24]], '#8a2a2a', 6);
}
function palast(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#3a0e14'], [1, '#7a2a20']]); e.fillRect(0, 0, B, 420);
    for (let i = 0; i < 4; i++) { const x = 130 + i * 254; e.fillStyle = '#b98f3a'; e.beginPath(); e.moveTo(x - 70, 400); e.lineTo(x - 70, 160); e.arc(x, 160, 70, Math.PI, 0); e.lineTo(x + 70, 400); e.fill(); e.fillStyle = '#521218'; e.beginPath(); e.moveTo(x - 52, 400); e.lineTo(x - 52, 162); e.arc(x, 162, 52, Math.PI, 0); e.lineTo(x + 52, 400); e.fill(); }
    const z = zufall(8); for (let i = 0; i < 90; i++) kreis(e, z(0, B), z(20, 90), 3, 'rgba(232,195,74,.5)');
}
const boris = (c, x, y, h, o = {}) => figur(c, x, y, h, { gewand: 'robe', farbe: '#7a1f2a', farbe2: '#e0b64c', bart: '#2e2018', haar: '#2e2018', kopf: 'zarenmuetze', ...o });
const volk = (c, t, n, y, h, x0, dx, arme = 'vor', blick = 1) => { const F = ['#6a5a42', '#7a3a2a', '#3f5a6a', '#5a4a6a', '#4a6a4a', '#8a6a3a']; for (let i = 0; i < n; i++) figur(c, x0 + i * dx, y - (i % 2) * 12, h + (i % 3) * 8, { gewand: i % 3 === 1 ? 'kleid' : 'kaftan', frau: i % 3 === 1, farbe: F[i % 6], farbe2: '#c9a36a', kopf: i % 3 === 1 ? 'tuch' : 'pelz', bart: i % 3 === 0 ? '#4a3323' : null, arme: Math.sin(t * 1.3 + i) > 0.2 ? arme : 'gefaltet', blick }); };
function glocke(c, x, y, g, a) { c.save(); c.translate(x, y); c.rotate(a); linie(c, [[0, -g * 0.3], [0, 0]], '#4a3826', g * 0.12); c.beginPath(); c.moveTo(-g * 0.22, 0); c.quadraticCurveTo(-g * 0.34, g * 0.5, -g * 0.55, g * 0.7); c.lineTo(g * 0.55, g * 0.7); c.quadraticCurveTo(g * 0.34, g * 0.5, g * 0.22, 0); c.closePath(); c.fillStyle = '#c99a3a'; c.fill(); kreis(c, -a * g * 0.6, g * 0.78, g * 0.09, '#8a6a2a'); c.restore(); }
function kerze(c, x, y, t) { c.fillStyle = '#e8dcc0'; c.fillRect(x - 5, y - 34, 10, 34); schein(c, x, y - 44, 130, '#ffb050', 0.4 + 0.05 * Math.sin(t * 9)); vieleck(c, [[x - 5, y - 36], [x + Math.sin(t * 7) * 2, y - 56], [x + 5, y - 36]], '#ffd060'); }

export default {
    id: 'boris',
    plakat: { szene: 'koronatsiya', t: 4 },
    szenen: {
        narod(c, t) {
            buehne(c, 'sobor', platz, { boden: ['#8a7a68', '#3a3028'] });
            volk(c, t, 5, 438, 150, 130, 66, 'hoch'); volk(c, t + 1, 5, 436, 150, 630, 66, 'hoch', -1);
            spot(c, 512, BODEN - 8, 130);
            boris(c, 512, BODEN - 10, 220, { arme: 'gefaltet', kopf: 'pelz', blick: Math.sin(t * 0.5) > 0 ? 1 : -1 });
        },
        koronatsiya(c, t) {
            buehne(c, 'sobor', platz, { boden: ['#8a7a68', '#3a3028'] });
            glocke(c, 180, 70, 90, Math.sin(t * 3) * 0.4); glocke(c, 844, 70, 90, Math.sin(t * 3 + 1.6) * 0.4);
            vieleck(c, [[462, 452], [486, 396], [538, 396], [562, 452]], '#8a1f2a');
            spot(c, 512, BODEN - 8, 170);
            boris(c, 512, 420, 236, { arme: t > 4 ? 'vor' : 'gefaltet', kopf: t > 3 ? 'zarenmuetze' : null });
            figur(c, lerp(300, 412, weich(0, 3, t)), BODEN - 8, 216, { gewand: 'robe', farbe: '#e8e0cc', farbe2: '#c9a24a', bart: '#d8d4cc', kopf: 'mitra', arme: t > 1.5 && t < 4.5 ? 'hoch' : 'vor' });
            volk(c, t, 4, 438, 146, 120, 58, 'hoch'); volk(c, t + 2, 4, 438, 146, 730, 58, 'hoch', -1);
            if (t > 3) { const z = zufall(3); for (let i = 0; i < 60; i++) { const y = (z(0, 420) + t * z(30, 80)) % 430; kreis(c, z(80, B - 80), y, 3, '#f4d35e'); } }
        },
        toska(c, t) {
            buehne(c, 'palast', palast, { boden: ['#5a2a1a', '#24100a'] });
            c.fillStyle = 'rgba(0,0,0,.4)'; c.fillRect(0, 0, B, H);
            const x = 512 + Math.sin(t * 0.6) * 130;
            spot(c, x, BODEN - 8, 190, '#fff2cf', 0.3);
            boris(c, x, BODEN - 8, 260, { arme: Math.sin(t * 1.2) > 0 ? 'kopf' : 'gefaltet', blick: Math.cos(t * 0.6) > 0 ? 1 : -1, gang: t * 3 });
        },
        pimen(c, t) {
            buehne(c, 'zelle', zelle, { boden: ['#4a3826', '#1c140e'], kulisse: '#100a08' });
            vieleck(c, [[470, 352], [640, 352], [650, 368], [460, 368]], '#6a4a2a'); c.fillStyle = '#4a3420'; c.fillRect(474, 368, 16, 80); c.fillRect(620, 368, 16, 80);
            figur(c, 430, BODEN - 10, 214, { gewand: 'robe', farbe: '#2c2a2e', farbe2: '#4a4650', bart: '#dcd8d0', haar: '#dcd8d0', kopf: 'tuch', kopfFarbe: '#1c1a1e', armV: [0.24 + Math.sin(t * 6) * 0.015, -0.5], armH: [0.14, -0.48] });
            vieleck(c, [[502, 344], [590, 340], [596, 352], [506, 356]], '#f2e8cc'); for (let i = 0; i < 4; i++) linie(c, [[516 + i * 2, 344 + i * 3], [516 + i * 2 + Math.min(60, t * 9 - i * 14 > 0 ? t * 9 - i * 14 : 0), 342 + i * 3]], '#5a3a22', 1.4);
            kerze(c, 614, 352, t);
            const auf = weich(4, 6, t);
            c.save(); c.translate(810, lerp(442, BODEN - 8, auf)); c.rotate((1 - auf) * -1.3); figur(c, 0, 0, 200, { gewand: 'robe', farbe: '#2c2a2e', haar: '#8a4a22', blick: -1, arme: auf > 0.9 ? 'zeigt' : 'unten' }); c.restore();
        },
        sluh(c, t) {
            buehne(c, 'zelle', zelle, { boden: ['#4a3826', '#1c140e'], kulisse: '#100a08' });
            kerze(c, 512, 420, t);
            figur(c, 400, BODEN - 8, 224, { gewand: 'robe', farbe: '#2c2a2e', bart: '#dcd8d0', haar: '#dcd8d0', kopf: 'tuch', kopfFarbe: '#1c1a1e', arme: Math.sin(t * 1.4) > 0 ? 'zeigt' : 'gefaltet' });
            figur(c, 640, BODEN - 8, 220, { gewand: 'robe', farbe: '#2c2a2e', haar: '#8a4a22', blick: -1, arme: t > 5 ? 'vor' : 'gefaltet' });
            c.save(); c.globalAlpha = weich(1.5, 4, t) * 0.55; schein(c, 512, 180, 130, '#cfe0ff', 0.6); figur(c, 512, 250, 130, { gewand: 'robe', farbe: '#f4f0e6', farbe2: '#e0b64c', haar: '#c9964a', kopf: 'krone', stiefel: false }); c.restore();
        },
        samozvanets(c, t) {
            buehne(c, 'grenze', grenze, { boden: ['#5a5060', '#221c28'] });
            const x = lerp(160, 900, weich(0.5, 9, t));
            figur(c, x, BODEN - 8 - Math.abs(Math.sin(t * 6)) * 6, 214, { gewand: 'mantel', farbe: '#3a3a44', haar: '#8a4a22', gang: t * 7, umhang: '#22202a', arme: 'vor', kopf: t > 5 ? 'zarenmuetze' : null });
            figur(c, 130, BODEN - 12, 196, { gewand: 'uniform', farbe: '#7a2a24', farbe2: '#d8b25a', kopf: 'helm', bart: '#4a3323', arme: t > 3 ? 'zeigt' : 'unten' });
        },
        sovest(c, t) {
            buehne(c, 'palast', palast, { boden: ['#5a2a1a', '#24100a'] });
            c.fillStyle = 'rgba(0,0,0,.5)'; c.fillRect(0, 0, B, H);
            const nah = weich(0.5, 5, t);
            c.save(); c.globalAlpha = nah * (0.55 + 0.25 * Math.sin(t * 2.2)); schein(c, 720, 260, 190, '#d8e4ff', 0.6); figur(c, 720, 420, 190, { gewand: 'hemd', farbe: '#eef0f6', farbe2: '#a83a3a', haar: '#c9964a', blick: -1, arme: 'vor' }); c.restore();
            spot(c, 340, BODEN - 8, 170, '#ffd0b0', 0.3);
            boris(c, 340 - nah * 60 + Math.sin(t * 14) * 2 * nah, BODEN - 8, 262, { kopf: null, arme: t > 3 ? 'salut' : 'vor' });
        },
        yurodivyy(c, t) {
            buehne(c, 'sobor', platz, { boden: ['#8a8890', '#3a3640'] });
            c.fillStyle = 'rgba(40,50,80,.28)'; c.fillRect(0, 0, B, H);
            volk(c, t, 4, 436, 146, 140, 60, 'gefaltet');
            boris(c, 790, BODEN - 8, 236, { blick: -1, arme: t > 4 ? 'kopf' : 'gefaltet' });
            spot(c, 500, BODEN - 8, 150);
            figur(c, 500 + Math.sin(t * 3) * 6, BODEN - 4, 200, { gewand: 'hemd', farbe: '#8a8272', farbe2: '#5a5246', hose: '#6a6256', bart: '#7a6a52', haar: '#7a6a52', stiefel: false, arme: t > 1.5 ? 'zeigt' : 'vor' });
            linie(c, [[476, 320], [500, 348], [524, 320]], '#4a4a52', 5); linie(c, [[500, 344], [500, 372]], '#8a8a92', 4); linie(c, [[488, 354], [512, 354]], '#8a8a92', 4);
            const z = zufall(4); for (let i = 0; i < 70; i++) kreis(c, z(80, B - 80), (z(0, 420) + t * z(20, 50)) % 430, z(1.5, 3), '#fff');
        },
        smert(c, t) {
            buehne(c, 'palast', palast, { boden: ['#5a2a1a', '#24100a'] });
            const fall = weich(5, 8, t);
            c.fillStyle = `rgba(0,0,0,${0.2 + fall * 0.4})`; c.fillRect(0, 0, B, H);
            c.fillStyle = '#b98f3a'; c.fillRect(436, 300, 150, 140); c.fillStyle = '#7a1f2a'; c.fillRect(448, 312, 126, 116);
            spot(c, 510, BODEN - 8, 180, '#fff2cf', 0.3);
            c.save(); c.translate(500, BODEN - 6); c.rotate(fall * -1.25); boris(c, 0, 0, 244, { kopf: null, arme: t < 4 ? 'vor' : 'gefaltet' }); c.restore();
            figur(c, 660, BODEN - 8, 174, { gewand: 'kaftan', farbe: '#e8e0cc', farbe2: '#c9a24a', haar: '#6a4522', blick: -1, arme: fall > 0.3 ? 'kopf' : 'vor' });
        },
    },
};
