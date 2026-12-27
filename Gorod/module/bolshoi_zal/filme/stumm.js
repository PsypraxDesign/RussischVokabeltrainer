// Aufführungen ohne Musik (geschützt): „Der Feuervogel“, „Petruschka“, „Das Frühlingsopfer“, „Lady Macbeth von Mzensk“. Eigene Bilder.
import { B, H, verlauf, kreis, vieleck, linie, schein, weich, lerp, zufall, figur as grundfigur } from './pinsel.js';
import { BODEN, buehne, spot, ballerina, prinz, zauberer, glitzer } from './tanz.js';

const BD = BODEN - 8;
// wie figur, dazu die Haltung 'weit' (ausgebreitete Arme)
const figur = (c, x, y, h, o = {}) => grundfigur(c, x, y, h, o.arme === 'weit' ? { ...o, arme: null, armV: [0.3, -0.68], armH: [-0.3, -0.68] } : o);
function garten(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#120a2a'], [1, '#3a2450']]); e.fillRect(0, 0, B, 420);
    const z = zufall(5);
    for (let i = 0; i < 60; i++) kreis(e, z(0, B), z(30, 200), z(1, 2.4), '#e8e0ff');
    [130, 300, 740, 890].forEach((x, i) => { e.fillStyle = '#2a1a22'; e.fillRect(x - 9, 250, 18, 160); for (let k = 0; k < 16; k++) kreis(e, x + z(-70, 70), 230 + z(-70, 50), z(24, 44), i % 2 ? '#1e4030' : '#264a36'); for (let k = 0; k < 9; k++) kreis(e, x + z(-70, 70), 230 + z(-60, 40), 8, '#e8b838'); });
}
function markt(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#7a9ac0'], [1, '#e8d8c8']]); e.fillRect(0, 0, B, 420);
    [[60, '#b83a3a'], [250, '#3a6aa0'], [640, '#3a8a5a'], [830, '#b8862a']].forEach(([x, f]) => { e.fillStyle = '#c9b48a'; e.fillRect(x + 8, 270, 130, 130); for (let k = 0; k < 6; k++) vieleck(e, [[x + k * 24, 270], [x + k * 24 + 24, 270], [x + 72, 200]], k % 2 ? f : '#f4ecd8'); });
    e.fillStyle = '#eef2f6'; e.fillRect(0, 390, B, 30);
    linie(e, [[0, 150], [200, 190], [420, 150], [620, 195], [830, 150], [1024, 180]], '#6a4a30', 3);
    const z = zufall(3); for (let i = 0; i < 30; i++) vieleck(e, [[i * 35, 160 + z(0, 24)], [i * 35 + 22, 162 + z(0, 24)], [i * 35 + 10, 196 + z(0, 14)]], ['#d0453c', '#f4c43a', '#3a8a5a', '#3a6aa0'][i % 4]);
}
function steppe(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#6aa8d8'], [1, '#e8ecc0']]); e.fillRect(0, 0, B, 420);
    kreis(e, 800, 100, 46, '#f7d860');
    [[250, 430, 360, 150, '#8aa84a'], [780, 440, 420, 180, '#6a9038'], [520, 470, 520, 130, '#a8b858']].forEach(([x, y, rx, ry, f]) => { e.beginPath(); e.ellipse(x, y, rx, ry, 0, 0, 7); e.fillStyle = f; e.fill(); });
    const z = zufall(7); for (let i = 0; i < 50; i++) { const x = z(40, B - 40), y = z(340, 415); linie(e, [[x, y], [x, y - 16]], '#e8e0d0', 4); kreis(e, x, y - 20, 7, '#4a7a30'); }
}
function haus(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#3a3024'], [1, '#6a5438']]); e.fillRect(0, 0, B, 420);
    for (let x = 0; x < B; x += 52) linie(e, [[x, 0], [x, 400]], 'rgba(0,0,0,.18)', 4);
    [180, 760].forEach(x => { e.fillStyle = '#8a9098'; e.fillRect(x, 100, 90, 130); linie(e, [[x + 45, 100], [x + 45, 230]], '#2a2018', 6); linie(e, [[x, 160], [x + 90, 160]], '#2a2018', 6); e.strokeStyle = '#2a2018'; e.lineWidth = 10; e.strokeRect(x, 100, 90, 130); });
    e.fillStyle = '#2a2018'; e.fillRect(470, 180, 90, 220); kreis(e, 544, 292, 6, '#c9a24a');
}
function fluss(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#4a505a'], [1, '#9aa0a8']]); e.fillRect(0, 0, B, 420);
    e.fillStyle = '#2e3a48'; e.fillRect(0, 300, B, 120);
    const z = zufall(2); for (let i = 0; i < 70; i++) { const x = z(0, B), y = z(310, 412); linie(e, [[x, y], [x + z(20, 60), y]], 'rgba(200,215,230,.35)', 3); }
    for (let i = 0; i < 24; i++) { const x = z(0, B), h = z(30, 70); vieleck(e, [[x - h * 0.2, 300], [x, 300 - h], [x + h * 0.2, 300]], '#30363a'); }
}
const G = { garten: ['#2a2040', '#100a1c'], markt: ['#e8eef4', '#8a9ab0'], steppe: ['#7a9a40', '#3a5020'], haus: ['#5a4028', '#241808'], fluss: ['#5a5a62', '#25252c'] };
const B_ = (c, n, f) => buehne(c, n, f, { boden: G[n] });
const dunkel = (c, a) => { c.fillStyle = `rgba(6,4,20,${a})`; c.fillRect(0, 0, B, H); };
function schnee(c, t) { const z = zufall(4); for (let i = 0; i < 60; i++) kreis(c, z(70, B - 70), (z(0, 420) + t * z(18, 40)) % 430, z(1.5, 3), '#fff'); }

// Feuervogel: rote Tänzerin mit goldenem Schweif, (x, y) Füße
function vogel(c, x, y, h, t, o = {}) {
    for (let i = -3; i <= 3; i++) { const a = i * 0.3 + Math.sin(t * 3 + i) * 0.07; const sx = x - Math.sin(a) * h * 0.62, sy = y - h * 0.5 - Math.cos(a) * h * 0.2 + Math.abs(i) * h * 0.05; linie(c, [[x, y - h * 0.46], [(x + sx) / 2, sy - h * 0.14], [sx, sy]], i % 2 ? '#f4a020' : '#e8501c', h * 0.035); kreis(c, sx, sy, h * 0.032, '#f7d860'); }
    schein(c, x, y - h * 0.55, h * 0.75, '#ff9a30', 0.35);
    ballerina(c, x, y, h, { tutu: '#e8441c', mieder: '#f4a020', haar: '#8a1a10', krone: '#f7d860', arme: [0.6 + Math.sin(t * 5) * 0.6, 0.6 + Math.sin(t * 5) * 0.6], schatten: false, ...o });
}
// Puppen mit Fäden
const faden = (c, x, y) => [-24, 24].forEach(d => linie(c, [[x + d * 0.4, 40], [x + d, y]], 'rgba(60,40,30,.55)', 1.5));
const petruschka = (c, x, y, h, o = {}) => { figur(c, x, y, h, { gewand: 'kaftan', farbe: '#f0e4c0', farbe2: '#c8342a', hose: '#c8342a', haar: '#3a2418', haut: '#f4e0d0', ...o }); vieleck(c, [[x - h * 0.09, y - h * 0.93], [x + h * 0.07, y - h * 0.93], [x + h * 0.14, y - h * 1.12]], '#c8342a'); kreis(c, x + h * 0.14, y - h * 1.12, h * 0.025, '#f4c43a'); };
const balerina = (c, x, y, h, o = {}) => ballerina(c, x, y, h, { tutu: '#f49ac0', mieder: '#3a6aa0', haar: '#3a2418', ...o });
const arap = (c, x, y, h, o = {}) => figur(c, x, y, h, { gewand: 'robe', farbe: '#1f6a5a', farbe2: '#f4c43a', kopf: 'turban', haut: '#b07a50', bart: '#20160f', ...o });
const fokusnik = (c, x, y, h, o = {}) => figur(c, x, y, h, { gewand: 'robe', farbe: '#2a2050', farbe2: '#c9a24a', bart: '#dcd8d0', haar: '#dcd8d0', kopf: 'zylinder', ...o });
const volk = (c, t, xs, arme) => xs.forEach((x, i) => figur(c, x, 436 - (i % 2) * 12, 140 + (i % 3) * 10, { gewand: i % 3 === 1 ? 'kleid' : 'mantel', frau: i % 3 === 1, farbe: ['#7a3a2a', '#3f5a6a', '#5a4a6a', '#4a6a4a'][i % 4], kopf: i % 3 === 1 ? 'tuch' : 'pelz', arme: Math.sin(t * 2 + i) > 0 ? arme : 'unten', blick: x < 512 ? 1 : -1 }));
const maedchen = (c, x, y, h, t, i, o = {}) => figur(c, x, y - Math.abs(Math.sin(t * 4 + i)) * 8, h, { gewand: 'kleid', frau: true, farbe: '#f0e8d8', farbe2: ['#c8342a', '#3a6aa0', '#3a8a5a'][i % 3], kopf: 'tuch', kopfFarbe: ['#c8342a', '#d8962a'][i % 2], arme: 'hoch', ...o });
const katerina = (c, x, y, h, o = {}) => figur(c, x, y, h, { gewand: 'kleid', frau: true, farbe: '#7a2a4a', farbe2: '#e8d8b0', haar: '#5a3418', ...o });
const sergei = (c, x, y, h, o = {}) => figur(c, x, y, h, { gewand: 'kaftan', farbe: '#a84a2a', hose: '#2a2a32', haar: '#c9964a', ...o });
const vater = (c, x, y, h, o = {}) => figur(c, x, y, h, { gewand: 'mantel', farbe: '#24242a', bart: '#b8b4ac', haar: '#b8b4ac', stock: true, ...o });
const wache = (c, x, y, h, o = {}) => figur(c, x, y, h, { gewand: 'uniform', farbe: '#2a3a5a', farbe2: '#c9a24a', kopf: 'muetze', bart: '#4a3323', ...o });

function ring(c, t, n, rx, ry, male) { Array.from({ length: n }, (_, i) => { const a = t * 0.5 + i / n * Math.PI * 2; return [512 + Math.cos(a) * rx, 410 + Math.sin(a) * ry, i, Math.sin(a) > 0 ? -1 : 1]; }).sort((a, b) => a[1] - b[1]).forEach(([x, y, i, s]) => male(x, y, i, s)); }

export const zharptitsa = {
    id: 'zharptitsa', plakat: { szene: 'dar', t: 3 },
    szenen: {
        sad(c, t) { B_(c, 'garten', garten); const x = lerp(90, 450, weich(0, 7, t)); spot(c, x, BD, 130, '#cfd8ff', 0.22); prinz(c, x, BD, 210, { wams: '#3a6a4a', umhang: '#8a2a2a', krone: '#e0b64c', arme: [-0.5, 0.2 + Math.sin(t * 3) * 0.2] }); if (t > 3) schein(c, 800, 210, 120, '#ff9a30', 0.3 + 0.2 * Math.sin(t * 4)); },
        pero(c, t) { B_(c, 'garten', garten); const k = weich(1, 3.5, t); vogel(c, lerp(880, 570, k) + Math.sin(t * 6) * 8 * k, BD - (1 - k) * 120, 210, t); prinz(c, lerp(260, 470, k), BD, 214, { wams: '#3a6a4a', umhang: '#8a2a2a', krone: '#e0b64c', arme: [-0.5, lerp(0.1, 0.55, k)] }); glitzer(c, 570, 300, 130, t, 18, 2, '#ffd060'); },
        dar(c, t) { B_(c, 'garten', garten); prinz(c, 350, BD, 220, { wams: '#3a6a4a', umhang: '#8a2a2a', krone: '#e0b64c', arme: [-0.4, 0.45] }); vogel(c, 660, BD - 30 - Math.sin(t * 2) * 10, 220, t, { blick: -1 }); const k = weich(1, 3.5, t), x = lerp(640, 420, k), y = 250 + Math.sin(k * Math.PI) * -60 + k * 50; schein(c, x, y, 46, '#ffb040', 0.7); linie(c, [[x - 22, y + 20], [x, y], [x + 24, y - 22]], '#f7d860', 6); linie(c, [[x, y], [x + 26, y - 6]], '#f4a020', 4); },
        tsarevny(c, t) { B_(c, 'garten', garten); ring(c, t, 6, 260, 40, (x, y, i, s) => ballerina(c, x, y, 150, { tutu: ['#eef0ff', '#dfeee8', '#f4e8f0'][i % 3], mieder: '#c8d0e8', krone: '#e0c060', blick: s, arme: [0.3 + Math.sin(t * 2 + i) * 0.3, 0.6] })); schein(c, 512, 330, 260, '#cfd8ff', 0.18); prinz(c, 110, 430, 160, { wams: '#3a6a4a', krone: '#e0b64c' }); },
        koshchey(c, t) { B_(c, 'garten', garten); dunkel(c, 0.25 + weich(0, 2, t) * 0.2); spot(c, 620, BD, 170, '#b0ffb0', 0.22); zauberer(c, lerp(880, 640, weich(0.3, 3, t)), BD, 260, { auf: weich(2.5, 4, t), t, blick: -1 }); [760, 850, 930].forEach((x, i) => figur(c, lerp(x + 300, x, weich(1 + i * 0.5, 4 + i * 0.5, t)), 436 - i % 2 * 16, 140, { gewand: 'robe', farbe: '#2a3a2a', haut: '#8aa878', bart: '#4a5a3a', kopf: 'helm', arme: 'hoch', blick: -1 })); prinz(c, 250, BD, 210, { wams: '#3a6a4a', umhang: '#8a2a2a', krone: '#e0b64c', arme: [-0.3, 0.7] }); },
        plyaska(c, t) { B_(c, 'garten', garten); const muede = weich(6, 10, t); [220, 330, 700, 820].forEach((x, i) => { c.save(); c.translate(x + Math.sin(t * 6 + i) * 24 * (1 - muede), BD - Math.abs(Math.sin(t * 6 + i)) * 26 * (1 - muede)); c.rotate(muede * (i < 2 ? -1.3 : 1.3)); figur(c, 0, 0, 160, { gewand: 'robe', farbe: '#2a3a2a', haut: '#8aa878', kopf: 'helm', arme: muede > 0.5 ? 'unten' : 'hoch', blick: i < 2 ? 1 : -1 }); c.restore(); }); vogel(c, 512 + Math.sin(t * 1.4) * 90, BD - 40, 210, t, { blick: Math.cos(t * 1.4) > 0 ? 1 : -1 }); },
        yaytso(c, t) { B_(c, 'garten', garten); const k = weich(2.5, 3.2, t); prinz(c, 420, BD, 220, { wams: '#3a6a4a', umhang: '#8a2a2a', krone: '#e0b64c', arme: [-0.4, lerp(1.2, 0.1, k)] }); c.save(); c.globalAlpha = 1 - weich(3, 6, t); zauberer(c, 750, BD, 240 - weich(3, 6, t) * 60, { auf: 1, t: t * 3, blick: -1 }); c.restore(); if (k < 1) { const y = lerp(230, 420, k); kreis(c, 490, y, 22, '#f4ecd8', 29); kreis(c, 483, y - 10, 6, '#fff'); } else { [-1, 1].forEach(s => { c.save(); c.translate(490 + s * 26, 424); c.rotate(s * 0.9); kreis(c, 0, 0, 20, '#f4ecd8', 13); c.restore(); }); if (t < 6) glitzer(c, 490, 390, 90, t, 26, 6, '#c8ff90'); } },
        svadba(c, t) { B_(c, 'garten', garten); c.fillStyle = `rgba(255,200,130,${weich(0, 4, t) * 0.22})`; c.fillRect(0, 0, B, H); spot(c, 512, BD, 210); prinz(c, 460, BD, 224, { wams: '#c8342a', krone: '#e0b64c', arme: [-0.4, 0.35] }); ballerina(c, 560, BD, 200, { tutu: '#fff4f8', krone: '#f7d860', blick: -1, arme: [0.4, 0.1] }); [130, 220, 800, 894].forEach((x, i) => maedchen(c, x, 436, 140, t, i)); vogel(c, lerp(-80, 1100, (t / 11) % 1), 190, 120, t); if (t > 3) glitzer(c, 512, 260, 200, t, 30, 9, '#ffd060'); },
    },
};

export const petrushka = {
    id: 'petrushka', plakat: { szene: 'komnata', t: 2 },
    szenen: {
        maslenitsa(c, t) { B_(c, 'markt', markt); volk(c, t, [150, 250, 350, 660, 760, 870], 'hoch'); figur(c, 512, BD, 180, { gewand: 'kaftan', farbe: '#c8342a', farbe2: '#f4c43a', kopf: 'pelz', bart: '#6a4a2a', arme: 'weit' }); for (let i = 0; i < 4; i++) kreis(c, 512 + (i - 1.5) * 40, 300 - i % 2 * 30, 18, '#e8b04a', 6); schnee(c, t); },
        fokusnik(c, t) { B_(c, 'markt', markt); const auf = weich(1.5, 3, t); c.fillStyle = '#2a1a30'; c.fillRect(220, 150, 560, 270); [-1, 1].forEach(s => { const x = 500 + s * lerp(140, 300, auf); vieleck(c, [[x - 140, 150], [x + 140, 150], [x + 100, 420], [x - 100, 420]], auf < 1 && Math.abs(x - 500) < 200 ? '#8a1f2a' : '#8a1f2a'); }); if (auf > 0.4) [[360, petruschka], [500, balerina], [650, arap]].forEach(([x, m], i) => { faden(c, x, 260); m(c, x, 420 - (t > 5 ? Math.abs(Math.sin(t * 5 + i)) * 14 : 0), 150, { arme: i === 1 ? [0.5, 0.5] : (t > 5 ? 'hoch' : 'unten'), schatten: false }); }); c.fillStyle = '#8a1f2a'; c.fillRect(200, 128, 600, 30); fokusnik(c, 860, BD, 220, { blick: -1, arme: t > 1 && t < 6 ? 'zeigt' : 'unten' }); schnee(c, t); },
        lyubit(c, t) { B_(c, 'markt', markt); faden(c, 260, 250); faden(c, 510, 270); faden(c, 760, 250); petruschka(c, 260 + Math.sin(t * 2) * 16, BD, 200, { arme: 'vor' }); balerina(c, 510, BD - Math.abs(Math.sin(t * 3)) * 6, 210, { arme: [0.6, 0.3 + Math.sin(t * 3) * 0.3], arabeske: weich(2, 3, t) * 0.6 }); arap(c, 760, BD, 220, { blick: -1, arme: t > 4 ? 'weit' : 'gefaltet' }); for (let i = 0; i < 3; i++) { const p = (t * 0.4 + i / 3) % 1; const x = 290 + p * 80, y = 240 - p * 90; kreis(c, x - 6, y, 7, `rgba(210,50,70,${1 - p})`); kreis(c, x + 6, y, 7, `rgba(210,50,70,${1 - p})`); vieleck(c, [[x - 13, y + 2], [x + 13, y + 2], [x, y + 17]], `rgba(210,50,70,${1 - p})`); } },
        komnata(c, t) { B_(c, 'haus', (e) => { e.fillStyle = '#1c1a2c'; e.fillRect(0, 0, B, 420); const z = zufall(11); for (let i = 0; i < 60; i++) kreis(e, z(0, B), z(20, 390), z(1, 3), '#e8e0c0'); kreis(e, 830, 120, 34, '#f4efd8'); e.fillStyle = '#4a2a30'; e.fillRect(140, 170, 110, 140); kreis(e, 195, 220, 26, '#c9a882'); e.fillRect(172, 244, 46, 60); }); dunkel(c, 0.2); const x = 512 + Math.sin(t * 0.8) * 160; spot(c, x, BD, 160, '#cfd8ff', 0.3); faden(c, x, 260); petruschka(c, x, BD, 230, { arme: Math.sin(t * 2) > 0 ? 'kopf' : 'weit', gang: t * 3, blick: Math.cos(t * 0.8) > 0 ? 1 : -1 }); },
        ssora(c, t) { B_(c, 'markt', markt); dunkel(c, 0.2); const rein = weich(0.5, 2.5, t), raus = weich(4, 6, t); balerina(c, 620, BD, 200, { blick: -1, arme: [0.9, 0.9] }); arap(c, 760 - raus * 170, BD, 226, { blick: -1, arme: t > 3.5 ? 'zeigt' : 'gefaltet' }); petruschka(c, lerp(60, 450, rein) - raus * 260, BD - Math.abs(Math.sin(t * 8)) * 12, 200, { arme: raus > 0.1 ? 'hoch' : 'zeigt', gang: t * 8, blick: raus > 0.1 ? -1 : 1 }); },
        udar(c, t) { B_(c, 'markt', markt); volk(c, t, [120, 210, 810, 900], 'kopf'); const k = weich(2.5, 3.1, t), fall = weich(3.1, 4.2, t); arap(c, 400, BD, 230, { arme: k < 1 ? 'hoch' : 'zeigt' }); c.save(); c.translate(400 + 50 + k * 60, 240 + k * 70); c.rotate(-1 + k * 2.2); linie(c, [[-10, 0], [80, 0]], '#c8c8d8', 8); c.restore(); c.save(); c.translate(590, BD); c.rotate(fall * 1.45); petruschka(c, 0, 0, 200, { blick: -1, arme: fall < 0.5 ? 'hoch' : 'unten' }); c.restore(); schnee(c, t); },
        opilki(c, t) { B_(c, 'markt', markt); volk(c, t, [150, 250, 780, 880], 'zeigt'); const heb = weich(1, 2.5, t); fokusnik(c, 390, BD, 220, { arme: 'vor' }); c.save(); c.translate(lerp(610, 510, heb), lerp(428, 300, heb)); c.rotate(lerp(1.45, 0.35, heb)); petruschka(c, 0, lerp(0, 100, heb), 180, { arme: 'unten', schatten: false }); c.restore(); const z = zufall(5); for (let i = 0; i < 40; i++) { const p = (t * 0.6 + z(0, 1)) % 1; if (t > 2.5) kreis(c, 510 + z(-30, 30), 330 + p * 100, 3, '#d8b878'); } if (t > 3) kreis(c, 510, 428, Math.min(60, (t - 3) * 16), '#d8b878', Math.min(14, (t - 3) * 4)); },
        dukh(c, t) { B_(c, 'markt', markt); dunkel(c, 0.45); c.fillStyle = '#6a2a30'; c.fillRect(330, 260, 260, 160); vieleck(c, [[310, 260], [460, 180], [610, 260]], '#8a3a2a'); const k = weich(1, 3, t); c.save(); c.globalAlpha = k * 0.85; schein(c, 460, 160, 130, '#cfe0ff', 0.6); petruschka(c, 460 + Math.sin(t * 2) * 12, 250 - Math.sin(t * 3) * 8, 150, { arme: t % 2 < 1 ? 'zeigt' : 'hoch', schatten: false }); c.restore(); fokusnik(c, 780 + weich(5, 8, t) * 90 + Math.sin(t * 15) * 3 * k, BD, 210, { blick: -1, arme: k > 0.6 ? 'kopf' : 'unten' }); schnee(c, t); },
    },
};

export const vesna = {
    id: 'vesna', plakat: { szene: 'khorovod', t: 2 },
    szenen: {
        zemlya(c, t) { B_(c, 'steppe', steppe); [180, 290, 400, 620, 740, 860].forEach((x, i) => figur(c, x + (x < 512 ? -1 : 1) * (1 - weich(0, 6, t)) * 260, 438 - i % 2 * 14, 160, { gewand: i % 2 ? 'kleid' : 'kaftan', frau: !!(i % 2), farbe: '#f0e8d8', farbe2: '#c8342a', hose: '#8a6a48', kopf: i % 2 ? 'tuch' : 'pelz', arme: t > 6 ? 'hoch' : 'vor', blick: x < 512 ? 1 : -1, gang: t < 6 ? t * 6 + i : null })); },
        starets(c, t) { B_(c, 'steppe', steppe); const k = weich(1, 3.5, t) - weich(6, 8, t); c.save(); c.translate(460, BD); c.rotate(k * 0.55); figur(c, 0, 0, 220, { gewand: 'robe', farbe: '#e8e0cc', farbe2: '#c8342a', bart: '#f0eee8', haar: '#f0eee8', arme: k > 0.5 ? 'vor' : 'weit' }); c.restore(); if (t > 4) for (let i = 0; i < 14; i++) { const x = 150 + i * 56, h = weich(4 + i % 4 * 0.5, 7 + i % 4 * 0.5, t) * 60; linie(c, [[x, 428], [x, 428 - h]], '#4a8a2a', 5); if (h > 40) kreis(c, x, 428 - h, 9, ['#f4c43a', '#e85a82', '#fff'][i % 3]); } },
        khorovod(c, t) { B_(c, 'steppe', steppe); ring(c, t, 8, 250, 34, (x, y, i, s) => maedchen(c, x, y, 150, t, i, { blick: s, arme: 'weit' })); },
        vybor(c, t) { B_(c, 'steppe', steppe); const k = weich(3, 5, t); if (k < 1) ring(c, t * (1 - k), 8, 250, 34, (x, y, i, s) => { if (i !== 2) maedchen(c, x, y, 144, t * (1 - k), i, { blick: s, arme: 'weit' }); }); else ring(c, 0, 8, 310, 34, (x, y, i, s) => { if (i !== 2) maedchen(c, x, y, 144, 0, i, { blick: s, arme: 'gefaltet' }); }); spot(c, 512, BD, 120); maedchen(c, 512, BD, 176, 0, 0, { arme: k > 0.5 ? 'gefaltet' : 'weit' }); },
        predki(c, t) { B_(c, 'steppe', steppe); c.fillStyle = 'rgba(40,20,10,.25)'; c.fillRect(0, 0, B, H); [150, 260, 370, 660, 770, 880].forEach((x, i) => { figur(c, x, 438 - i % 2 * 12, 186, { gewand: 'robe', farbe: '#5a3a20', farbe2: '#3a2414', bart: '#c8c4bc', haar: '#5a3a20', arme: 'gefaltet', blick: x < 512 ? 1 : -1, stock: i % 3 === 0 }); const y = 438 - i % 2 * 12 - 180; kreis(c, x, y + 6, 22, '#4a2e18'); [-15, 15].forEach(d => kreis(c, x + d, y - 10, 8, '#4a2e18')); }); maedchen(c, 512, BD, 170, 0, 0, { arme: 'gefaltet' }); },
        tanets(c, t) { B_(c, 'steppe', steppe); const wild = 1 - weich(8, 10, t), fall = weich(8.5, 10, t); c.fillStyle = `rgba(90,20,10,${0.15 + weich(2, 9, t) * 0.25})`; c.fillRect(0, 0, B, H); [130, 220, 810, 900].forEach((x, i) => figur(c, x, 436, 160, { gewand: 'robe', farbe: '#5a3a20', bart: '#c8c4bc', arme: 'gefaltet', blick: x < 512 ? 1 : -1 })); c.save(); c.translate(512 + Math.sin(t * 2.6) * 150 * wild, BD - Math.abs(Math.sin(t * 7)) * 44 * wild); c.rotate(Math.sin(t * 5) * 0.2 * wild + fall * 1.45); maedchen(c, 0, 0, 210, 0, 0, { arme: t % 1.2 < 0.6 ? 'hoch' : 'weit', blick: Math.cos(t * 2.6) > 0 ? 1 : -1 }); c.restore(); },
        skandal(c, t) { buehne(c, 'saal', (e) => { e.fillStyle = '#4a1218'; e.fillRect(0, 0, B, 420); for (let r = 0; r < 3; r++) { e.fillStyle = '#b98f3a'; e.fillRect(0, 120 + r * 80, B, 10); for (let x = 70; x < B; x += 110) { e.fillStyle = '#1c060a'; e.fillRect(x, 70 + r * 80, 70, 50); } } }, { boden: ['#3a1216', '#14060a'] }); for (let r = 0; r < 3; r++) for (let i = 0; i < 9 - r % 2; i++) { const x = 130 + i * 94 + r % 2 * 46, auf = Math.sin(t * 3 + i * 1.7 + r) > -0.2; figur(c, x, 330 + r * 58 - (auf ? 12 : 0), 120, { gewand: i % 2 ? 'kleid' : 'anzug', frau: !!(i % 2), farbe: ['#14141a', '#3a2a4a', '#1f3a4a'][i % 3], kopf: i % 4 === 0 ? 'zylinder' : null, arme: auf ? ['hoch', 'zeigt', 'weit'][(i + r) % 3] : 'gefaltet', blick: i % 3 ? 1 : -1, schatten: false }); } const z = zufall(9); for (let i = 0; i < 10; i++) { const p = (t * 0.5 + z(0, 1)) % 1, x = z(150, 870); c.fillStyle = '#f4ecd8'; c.fillRect(x + p * 60, 160 + p * p * 220, 22, 15); } },
    },
};

export const ledi = {
    id: 'ledi', plakat: { szene: 'dom', t: 2 },
    szenen: {
        dom(c, t) { B_(c, 'haus', haus); vieleck(c, [[590, 360], [720, 360], [730, 374], [580, 374]], '#6a4a2a'); c.fillStyle = '#4a3420'; c.fillRect(598, 374, 12, 70); c.fillRect(700, 374, 12, 70); kreis(c, 655, 334, 20, '#c9a24a', 28); katerina(c, 430 + Math.sin(t * 0.4) * 30, BD, 224, { arme: Math.sin(t * 0.8) > 0.4 ? 'kopf' : 'gefaltet' }); },
        svyokor(c, t) { B_(c, 'haus', haus); const x = lerp(250, 640, weich(0, 7, t)); katerina(c, x, BD, 214, { gang: t < 7 ? t * 5 : null, arme: 'gefaltet' }); vater(c, x - 170, BD, 236, { gang: t < 7 ? t * 5 + 1.6 : null }); },
        sergey(c, t) { B_(c, 'haus', haus); const k = weich(1, 6, t); katerina(c, lerp(340, 460, k), BD, 214, { arme: t > 5 ? 'vor' : 'gefaltet' }); sergei(c, lerp(760, 570, k), BD, 232, { blick: -1, arme: t > 6 ? 'vor' : 'unten', gang: k < 1 ? t * 5 : null }); if (t > 4) schein(c, 515, 280, 120, '#ff9a70', 0.25 * weich(4, 7, t)); },
        prestuplenie(c, t) { B_(c, 'haus', haus); dunkel(c, 0.3 + weich(0, 4, t) * 0.35); spot(c, 512, BD, 170, '#ff8a70', 0.25); katerina(c, 470, BD, 230, { arme: t > 4 ? 'gefaltet' : 'kopf' }); sergei(c, 590, BD, 236, { blick: -1, arme: 'gefaltet' }); const g = 1 + weich(1, 7, t) * 0.7; c.save(); c.globalAlpha = 0.5; c.fillStyle = '#05030a'; kreis(c, 250, 280 - g * 40, 36 * g, '#05030a'); vieleck(c, [[250 - 90 * g, 420], [250 - 50 * g, 300 - g * 40], [250 + 50 * g, 300 - g * 40], [250 + 90 * g, 420]], '#05030a'); c.restore(); },
        svadba(c, t) { B_(c, 'haus', haus); const rein = weich(3, 6, t); katerina(c, 450, BD, 220, { farbe: '#f4f0e8', farbe2: '#c9a24a', kopf: 'tuch', kopfFarbe: '#fff', arme: rein > 0.6 ? 'kopf' : 'gefaltet' }); sergei(c, 545, BD, 232, { blick: -1, farbe: '#2a2a32', arme: rein > 0.6 ? 'weit' : 'gefaltet' }); [150, 250].forEach((x, i) => maedchen(c, x, 436, 150, t * (1 - rein), i, { arme: rein > 0.5 ? 'kopf' : 'hoch' })); wache(c, lerp(1100, 700, rein), BD, 232, { blick: -1, arme: 'zeigt', gang: rein < 1 ? t * 6 : null }); wache(c, lerp(1200, 820, rein), 436, 220, { blick: -1, gang: rein < 1 ? t * 6 + 2 : null }); },
        sibir(c, t) { B_(c, 'fluss', fluss); const x = lerp(330, 620, weich(0, 11, t)); wache(c, x + 230, BD, 224, { gang: t * 4 }); sergei(c, x + 40, BD, 210, { farbe: '#5a564e', hose: '#3a3830', arme: 'gefaltet', gang: t * 4 + 2 }); katerina(c, x - 110, BD, 204, { farbe: '#5a564e', farbe2: '#8a867c', kopf: 'tuch', kopfFarbe: '#6a665e', arme: 'gefaltet', gang: t * 4 + 1 }); wache(c, x - 250, BD, 224, { gang: t * 4 + 3 }); schnee(c, t); },
        konets(c, t) { B_(c, 'fluss', fluss); dunkel(c, 0.1 + weich(4, 10, t) * 0.45); const k = weich(1, 7, t); c.save(); c.globalAlpha = 1 - weich(6, 9, t); katerina(c, lerp(430, 560, k), BD - k * 40, 200 - k * 50, { farbe: '#5a564e', farbe2: '#8a867c', kopf: 'tuch', kopfFarbe: '#6a665e', arme: 'gefaltet', gang: k < 1 ? t * 3 : null }); c.restore(); if (t > 6) for (let i = 0; i < 3; i++) { const p = ((t - 6) * 0.3 + i / 3) % 1; c.strokeStyle = `rgba(210,220,235,${(1 - p) * 0.7})`; c.lineWidth = 3; c.beginPath(); c.ellipse(560, 390, 20 + p * 140, 5 + p * 26, 0, 0, 7); c.stroke(); } schnee(c, t); },
    },
};
