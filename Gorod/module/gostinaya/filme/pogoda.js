// Sendung „Прогноз погоды“ (18:55) – Stil: moderne Wetter-Grafik. Tiefblaue Nachtkarte mit leuchtenden Städten, Glas-Tafeln,
// flache Wettersymbole (Sonne, Wolke, Schnee, Regen, Wind), Moderatorin als Büste; Kamerafahrt von Stadt zu Stadt.
// Karte: vereinfachtes Russland nach Länge/Breite (Projektion x = 30 + (λ−25)·8,1 · y = 35 + (70−φ)·14).
import { B, H, ebene, zufall, weich, rampe, lerp, klemm, misch, dunkler, heller, mitAlpha, verlauf, schein, kamera, linie, kreis, vieleck, rund, schrift, schnee, regen, wolken } from './pinsel.js';
import { buste, arm, sprechen, spricht } from './tv1_figuren.js';

const NACHT = '#0b1f45', BLAU = '#14407a', HELL = '#8fd0ff', ORANGE = '#ff9f2e', GELB = '#ffd54a', WEISS = '#f4f9ff';
const X = (lon) => 30 + (lon - 25) * 8.1, Y = (lat) => 35 + (70 - lat) * 14;
const P = (a) => a.map(([lo, la]) => [X(lo), Y(la)]);

// ---------- Geographie (grob, aber stimmig) ----------
const RUS = [[28.0, 59.5], [27.5, 57.8], [27.8, 56.4], [30.9, 55.6], [31.6, 54.0], [32.2, 53.4], [31.8, 52.1], [33.5, 52.3], [35.4, 51.9], [36.5, 50.3], [38.0, 50.1], [40.1, 49.6], [39.8, 48.0], [38.2, 47.1],
    [38.3, 46.7], [37.4, 45.3], [36.9, 45.2], [37.3, 44.9], [37.8, 44.7], [39.1, 44.1], [39.8, 43.5], [41.0, 43.4], [42.0, 43.2], [43.7, 42.6], [45.0, 42.7], [46.6, 41.8], [47.9, 41.2], [48.3, 42.0], [47.5, 43.0],
    [47.2, 44.2], [47.5, 45.3], [48.8, 46.3], [47.0, 47.3], [47.4, 49.0], [48.5, 50.0], [50.8, 51.6], [54.7, 50.8], [57.5, 51.1], [61.2, 50.8], [61.4, 53.0], [65.0, 54.6], [68.0, 55.3], [70.5, 55.2], [73.5, 53.9],
    [76.5, 54.1], [77.8, 53.2], [79.8, 50.9], [83.0, 51.0], [85.0, 50.1], [87.3, 49.1], [89.7, 49.9], [92.0, 50.7], [95.0, 50.0], [98.0, 50.0], [102.0, 51.4], [105.0, 50.5], [107.5, 50.3], [111.5, 49.4],
    [116.0, 49.8], [117.8, 49.5], [119.8, 50.3], [120.8, 52.7], [124.0, 53.3], [126.0, 52.8], [127.5, 50.5], [130.5, 48.9], [132.5, 47.7], [135.0, 48.4], [134.5, 47.3], [133.0, 45.0], [131.0, 43.3], [130.7, 42.4],
    [131.9, 43.1], [132.9, 42.8], [135.0, 43.8], [137.0, 45.5], [139.5, 47.9], [140.4, 49.0], [140.5, 50.5], [141.3, 52.2], [139.0, 54.2], [135.5, 54.7], [137.5, 56.0], [140.5, 58.0], [143.2, 59.3], [148.0, 59.3],
    [150.8, 59.5], [154.0, 59.3], [157.0, 61.2], [160.5, 62.0], [163.0, 62.3], [164.2, 60.2], [162.2, 58.0], [160.0, 54.5], [158.6, 53.0], [156.7, 51.0], [155.8, 54.5], [155.6, 57.5], [156.8, 59.4], [159.3, 61.0],
    [164.0, 62.5], [170.0, 60.2], [172.0, 61.5], [178.0, 62.5], [180.0, 64.5], [186.0, 64.5], [190.0, 66.0], [184.0, 69.0], [170.0, 69.7], [160.0, 70.8], [150.0, 71.0], [140.0, 72.7], [129.0, 73.0], [125.0, 73.4],
    [113.0, 73.7], [110.0, 76.0], [104.3, 77.7], [100.0, 76.5], [96.0, 76.0], [88.0, 75.3], [80.0, 73.4], [72.0, 72.5], [69.0, 72.8], [68.5, 70.5], [66.0, 68.8], [60.5, 69.7], [55.0, 68.5], [50.0, 68.0], [44.5, 68.5],
    [44.0, 66.1], [40.5, 64.5], [38.0, 64.3], [35.5, 64.5], [34.5, 66.0], [33.0, 66.8], [35.5, 66.5], [37.5, 66.2], [41.0, 66.5], [41.2, 67.5], [39.0, 68.0], [33.0, 69.0], [30.8, 69.7], [28.5, 69.1], [28.0, 68.5],
    [28.9, 67.6], [30.0, 66.5], [30.1, 65.2], [29.8, 64.0], [31.5, 62.9], [30.2, 61.7], [28.6, 60.6], [29.5, 60.0]];
const SUED = RUS.slice(0, RUS.indexOf(RUS.find(p => p[0] === 130.7 && p[1] === 42.4)) + 1);
const NORD = RUS.slice(RUS.findIndex(p => p[0] === 30.8 && p[1] === 69.7));
const NACHBAR = [...SUED, [129.6, 40.7], [127.7, 39.0], [129.4, 37.0], [129.2, 35.2], [127.5, 34.6], [126.4, 35.0], [126.6, 37.5], [125.0, 38.0], [124.0, 39.8], [121.5, 39.0], [120, 20], [0, 20], [0, 72], ...NORD];
const SEEN = [
    [[29.1, 41.2], [28.0, 42.0], [28.6, 43.4], [29.0, 44.5], [30.5, 45.5], [30.8, 46.5], [32.0, 46.5], [33.2, 46.1], [32.5, 45.4], [33.6, 44.6], [35.0, 44.8], [36.5, 45.3], [37.3, 44.9], [37.8, 44.7], [39.1, 44.1], [39.8, 43.5], [41.6, 42.0], [41.5, 41.5], [39.0, 41.0], [36.5, 41.4], [35.0, 42.0], [33.0, 41.9], [31.0, 41.1]],
    [[36.5, 45.4], [35.2, 46.2], [35.0, 46.6], [37.0, 47.0], [38.3, 47.1], [39.2, 47.2], [38.3, 46.6], [37.4, 45.8]],
    [[49.5, 46.8], [51.5, 47.0], [53.2, 46.7], [53.0, 45.3], [51.3, 44.4], [51.2, 43.5], [52.8, 42.5], [53.0, 41.0], [53.9, 40.0], [54.0, 38.5], [53.9, 37.3], [52.0, 36.8], [50.2, 37.0], [49.0, 38.0], [49.3, 39.3], [50.3, 40.4], [49.3, 40.6], [48.3, 42.0], [47.5, 43.0], [47.2, 44.4], [47.5, 45.5], [48.5, 46.0]],
    [[30.3, 59.95], [28.2, 59.45], [26, 59.5], [24.0, 59.3], [23.0, 58.5], [21.3, 58.0], [21.0, 57], [21.0, 55.2], [15, 55], [15, 64], [21.4, 63.6], [23, 63], [21.6, 61.5], [22.5, 60.2], [25, 60.2], [28.5, 60.5], [29.6, 60.2]],
    [[0, 30], [36.2, 30], [36.2, 36.0], [33, 36.2], [30, 36.4], [28, 36.8], [27, 37.9], [26.2, 40.0], [23, 40.3], [21.5, 38], [0, 38]],
];
const INSELN = [[[139.8, 42.5], [140.5, 43.3], [141.4, 45.4], [142.9, 44.6], [145.3, 43.4], [143.3, 42.0], [141.0, 42.2], [140.3, 41.8]],
    [[140.0, 40.5], [139.9, 39.5], [139.0, 38.0], [137.2, 37.4], [136.7, 36.5], [135.7, 35.7], [133.0, 35.5], [131.0, 34.5], [132.5, 34.2], [135.0, 34.4], [136.8, 34.5], [138.2, 34.6], [139.8, 35.0], [140.9, 35.7], [141.0, 38.3], [141.9, 39.5], [141.5, 41.0], [140.4, 41.4]]];
const SACHALIN = [[142.1, 54.0], [143.2, 53.2], [143.5, 51.0], [144.7, 49.0], [143.0, 46.5], [142.5, 46.0], [141.9, 46.4], [142.1, 47.5], [142.0, 49.5], [142.0, 51.5]];

// Städte: Koordinaten, Wetter, Temperatur, Kartenschild-Seite
const STAEDTE = {
    moskva: { n: 'Москва', lo: 37.6, la: 55.8, w: 'schnee', g: -5, seite: 1 },
    piter: { n: 'Санкт-Петербург', lo: 30.3, la: 59.9, w: 'regen', g: 2, seite: 1 },
    sochi: { n: 'Сочи', lo: 39.7, la: 43.7, w: 'sonne', g: 12, seite: 1 },
    novosibirsk: { n: 'Новосибирск', lo: 82.9, la: 55.0, w: 'schnee', g: -25, seite: -1 },
    vladivostok: { n: 'Владивосток', lo: 131.9, la: 43.1, w: 'wind', g: -9, seite: -1 },
};
const KAM = {      // Kamerazustand je Szene: Mittelpunkt (Weltpunkt) und Zoom
    start: { x: 515, y: 235, zoom: 1.0 },
    sputnik: { x: 560, y: 230, zoom: 1.12 },
    moskva: { x: X(37.6) + 70, y: Y(55.8) + 5, zoom: 2.3 }, piter: { x: X(30.3) + 90, y: Y(59.9) + 5, zoom: 2.3 }, sochi: { x: X(39.7) + 70, y: Y(43.7) - 20, zoom: 2.3 },
    novosibirsk: { x: X(82.9) - 20, y: Y(55.0), zoom: 2.1 }, vladivostok: { x: X(131.9) - 50, y: Y(43.1) - 20, zoom: 2.1 },
    zavtra: { x: X(37.6) + 70, y: Y(55.8) + 5, zoom: 2.3 },
};
const VORHER = { moskva: 'sputnik', piter: 'moskva', sochi: 'piter', novosibirsk: 'sochi', vladivostok: 'novosibirsk', zavtra: 'zavtra' };

// lokale Zeit seit Beginn der Szene (die Zeit läuft über mehrere Sätze desselben Bildes durch)
const _s = { id: null, t0: 0 };
function lok(szene, t) {
    if (!szene) return t;
    if (_s.id !== szene.id || t < _s.t0) { _s.id = szene.id; _s.t0 = t; }
    return t - _s.t0;
}

// ---------- Wettersymbole ----------
function wolkenform(c, x, y, r, farbe) {
    c.beginPath(); c.arc(x - 0.5 * r, y + 0.05 * r, 0.45 * r, Math.PI * 0.5, Math.PI * 1.5); c.arc(x - 0.1 * r, y - 0.28 * r, 0.52 * r, Math.PI, Math.PI * 1.9); c.arc(x + 0.5 * r, y - 0.05 * r, 0.4 * r, Math.PI * 1.45, Math.PI * 0.5);
    c.closePath(); c.fillStyle = farbe; c.fill();
}
function symbol(c, art, x, y, r, t) {
    c.save();
    if (art === 'sonne') {
        const rot = t * 0.5;
        c.strokeStyle = GELB; c.lineWidth = r * 0.12; c.lineCap = 'round';
        for (let i = 0; i < 10; i++) { const a = rot + i * Math.PI / 5, l = 0.22 + 0.06 * Math.sin(t * 3 + i); c.beginPath(); c.moveTo(x + Math.cos(a) * r * 0.72, y + Math.sin(a) * r * 0.72); c.lineTo(x + Math.cos(a) * r * (0.72 + l), y + Math.sin(a) * r * (0.72 + l)); c.stroke(); }
        const g = c.createRadialGradient(x - r * 0.2, y - r * 0.2, 0, x, y, r * 0.6); g.addColorStop(0, '#fff3a8'); g.addColorStop(1, ORANGE); c.beginPath(); c.arc(x, y, r * 0.55, 0, 7); c.fillStyle = g; c.fill();
    } else {
        const dunkel = art === 'regen' || art === 'wind' ? '#aebbd0' : '#dfe9f6';
        if (art === 'wind') {
            c.strokeStyle = '#dfeeff'; c.lineWidth = r * 0.1; c.lineCap = 'round';
            for (let i = 0; i < 3; i++) { const yy = y - r * 0.25 + i * r * 0.32, ph = (t * 0.9 + i * 0.3) % 1, sh = (ph - 0.5) * r * 0.5; c.beginPath(); c.moveTo(x - r * 0.7 + sh, yy); c.lineTo(x + r * 0.5 + sh, yy); c.arc(x + r * 0.5 + sh, yy - r * 0.12, r * 0.12, Math.PI / 2, -Math.PI * 0.9, true); c.stroke(); }
            wolkenform(c, x - r * 0.1, y - r * 0.5, r * 0.8, dunkel);
        } else {
            wolkenform(c, x, y - r * 0.12, r * 0.95, dunkel);
            if (art === 'regen') {
                c.strokeStyle = '#6fc3ff'; c.lineWidth = r * 0.09; c.lineCap = 'round';
                for (let i = 0; i < 4; i++) { const ph = (t * 1.6 + i * 0.27) % 1, xx = x - r * 0.45 + i * r * 0.3 - ph * r * 0.1, yy = y + r * 0.2 + ph * r * 0.5; c.globalAlpha = 1 - ph * 0.7; c.beginPath(); c.moveTo(xx, yy); c.lineTo(xx - r * 0.05, yy + r * 0.2); c.stroke(); }
                c.globalAlpha = 1;
            }
            if (art === 'schnee') {
                c.fillStyle = '#ffffff';
                for (let i = 0; i < 5; i++) { const ph = (t * 0.7 + i * 0.21) % 1, xx = x - r * 0.5 + i * r * 0.25 + Math.sin(t * 2 + i) * r * 0.05, yy = y + r * 0.15 + ph * r * 0.6; c.globalAlpha = 1 - ph * 0.6; c.beginPath(); c.arc(xx, yy, r * 0.07, 0, 7); c.fill(); }
                c.globalAlpha = 1;
            }
        }
    }
    c.restore();
}
const MINUS = '\u2212';
const gradText = (g) => (g > 0 ? '+' : g < 0 ? MINUS : '') + Math.abs(g) + '°';

// ---------- Karte ----------
function weltkarteZeichnen(c, t, o = {}) {
    const sput = !!o.sputnik;
    // Meer
    c.fillStyle = verlauf(c, 0, -300, 0, 800, [[0, sput ? '#06142e' : '#0a2a5c'], [1, sput ? '#0a2447' : '#0b2347']]); c.fillRect(-900, -500, 3200, 1600);
    // Nachbarland
    vieleck(c, P(NACHBAR), sput ? '#16304f' : '#1d3b68', mitAlpha('#8fd0ff', 0.2), 1);
    SEEN.forEach(s => vieleck(c, P(s), sput ? '#06142e' : '#0a2a5c', mitAlpha('#8fd0ff', 0.2), 1));
    INSELN.forEach(s => vieleck(c, P(s), sput ? '#16304f' : '#1d3b68', mitAlpha('#8fd0ff', 0.2), 1));
    // Russland
    const g = c.createLinearGradient(0, Y(72), 0, Y(42)); g.addColorStop(0, sput ? '#2d5c7e' : '#2f78b8'); g.addColorStop(1, sput ? '#3d6b52' : '#3a95a8');
    vieleck(c, P(RUS), g, mitAlpha('#ffffff', 0.7), 1.6); vieleck(c, P(SACHALIN), g, mitAlpha('#ffffff', 0.7), 1.2);
    // Gitternetz
    c.save(); c.strokeStyle = mitAlpha('#bfe3ff', 0.1); c.lineWidth = 1; c.beginPath();
    for (let lo = 20; lo <= 190; lo += 10) { c.moveTo(X(lo), Y(80)); c.lineTo(X(lo), Y(25)); }
    for (let la = 30; la <= 80; la += 10) { c.moveTo(X(10), Y(la)); c.lineTo(X(190), Y(la)); }
    c.stroke(); c.restore();
}
// Die Karte wird einmal gemalt (Maßstab 1,5, Weltausschnitt x −150…1250, y −80…540) und dann nur noch gezeichnet
const WX = -150, WY = -80, WB = 1400, WH = 620, WS = 1.5;
function weltkarte(c, t, o = {}) {
    const e = ebene('pogoda-welt' + (o.sputnik ? '-s' : ''), (g) => { g.scale(WS, WS); g.translate(-WX, -WY); weltkarteZeichnen(g, 0, o); }, WB * WS, WH * WS);
    c.drawImage(e, WX, WY, WB, WH);
}
// Wolkenband über der Karte (zieht von West nach Ost)
function wolkenband(c, t, o = {}) {
    const e = ebene('pogoda-wolken', (g) => {
        const z = zufall(7);
        for (let i = 0; i < 34; i++) {
            const x = z(0, 1500), by = z(Y(68), Y(46)) - WY, r = z(30, 80);
            g.globalAlpha = z(0.5, 1);
            const gr = g.createRadialGradient(x, by, 0, x, by, r); gr.addColorStop(0, '#ffffff'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(x - r, by - r, r * 2, r * 2);
            if (x < 200) { const x2 = x + 1500, gr2 = g.createRadialGradient(x2, by, 0, x2, by, r); gr2.addColorStop(0, '#ffffff'); gr2.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr2; g.fillRect(x2 - r, by - r, r * 2, r * 2); }
        }
    }, 3000, WH);
    const off = (t * 9) % 1500;
    c.save(); c.globalAlpha = o.alpha || 0.2; c.drawImage(e, 0, 0, 1500, WH, WX - off, WY, 1500, WH); c.drawImage(e, 0, 0, 1500, WH, WX - off + 1500, WY, 1500, WH); c.restore();
}
function marke(c, st, t, aktiv, zoom) {
    const x = X(st.lo), y = Y(st.la), k = 1 / zoom;
    c.save(); c.translate(x, y); c.scale(k, k);
    const p = (t * 0.8) % 1; c.beginPath(); c.arc(0, 0, 8 + p * 22, 0, 7); c.strokeStyle = mitAlpha(ORANGE, (1 - p) * (aktiv ? 0.9 : 0.5)); c.lineWidth = 2; c.stroke();
    kreis(c, 0, 0, 7, '#ffffff'); kreis(c, 0, 0, 4.5, ORANGE);
    c.restore();
}
function kleinesSymbol(c, st, t, zoom) {
    const x = X(st.lo), y = Y(st.la), k = 1 / zoom;
    c.save(); c.translate(x, y - 34 * k); c.scale(k, k);
    c.fillStyle = 'rgba(8,24,56,.72)'; c.beginPath(); c.roundRect(-30, -20, 60, 40, 10); c.fill(); c.strokeStyle = mitAlpha('#8fd0ff', 0.5); c.lineWidth = 1.2; c.stroke();
    symbol(c, st.w, -11, 0, 21, t); schrift(c, gradText(st.g), 13, 1, 15, '#ffffff', { font: 'Manrope', dick: 800 });
    c.restore();
}
function schild(c, st, lt, zoom) {     // großes Schild neben der Stadt, springt auf
    const a = weich(0.3, 1.0, lt), k = (1 / zoom) * (0.6 + 0.4 * (1 - Math.pow(1 - a, 3)));
    const x = X(st.lo), y = Y(st.la);
    c.save(); c.translate(x, y); c.scale(k, k); c.globalAlpha = a;
    const off = st.seite * 40, w = 270, h = 150, x0 = st.seite > 0 ? off : -off - w, y0 = -h * 0.55;
    c.fillStyle = 'rgba(6,20,48,.86)'; c.beginPath(); c.roundRect(x0, y0, w, h, 18); c.fill(); c.strokeStyle = mitAlpha(HELL, 0.7); c.lineWidth = 2; c.stroke();
    c.fillStyle = ORANGE; c.beginPath(); c.roundRect(x0, y0, w, 34, [18, 18, 0, 0]); c.fill();
    schrift(c, st.n, x0 + w / 2, y0 + 18, st.n.length > 12 ? 18 : 22, '#10223f', { font: 'Manrope', dick: 800 });
    symbol(c, st.w, x0 + 74, y0 + 98, 60, lt * 1.1);
    schrift(c, gradText(st.g), x0 + 190, y0 + 94, 54, '#ffffff', { font: 'Manrope', dick: 800 });
    linie(c, [[st.seite > 0 ? x0 : x0 + w, y0 + h * 0.55], [0, 0]], mitAlpha(HELL, 0.8), 2);
    c.restore();
}
function inset(c, t, szene, name, o = {}) {      // Moderatorin im Fenster unten rechts
    const x = 790, y = 238, w = 214, h = 200;
    c.save(); c.beginPath(); c.roundRect(x, y, w, h, 16); c.clip();
    c.fillStyle = verlauf(c, x, y, x, y + h, [[0, '#2a5da8'], [1, '#12306a']]); c.fillRect(x, y, w, h);
    buste(c, x + w / 2 + 6, y + 82, 40, { t, frau: true, frisur: 'bob', haar: '#7a4a2a', kleid: '#e8602c', kette: '#ffe08a', mund: sprechen(t, !spricht(szene, name)), laune: 0.5, ...o });
    c.restore();
    c.strokeStyle = mitAlpha('#ffffff', 0.85); c.lineWidth = 3; c.beginPath(); c.roundRect(x, y, w, h, 16); c.stroke();
}
function logo(c, t) {
    c.save(); c.translate(54, 50);
    c.fillStyle = ORANGE; c.beginPath(); c.roundRect(-30, -22, 262, 44, 10); c.fill();
    symbol(c, 'sonne', 0, 0, 30, t * 0.6);
    schrift(c, 'ПОГОДА', 128, 1, 26, '#10223f', { font: 'Manrope', dick: 800, sperr: 3 });
    c.restore();
}

// ---------- Bild: Karte mit Kamerafahrt ----------
function karte(c, t, szene, id) {
    const idd = id || (szene && szene.id) || 'moskva', lt = lok(szene || { id: idd }, t), sput = idd === 'sputnik';
    const von = KAM[VORHER[idd]] || KAM.start, nach = KAM[idd] || KAM.moskva, f = weich(0, 1.6, lt);
    const cam = { x: lerp(von.x, nach.x, f), y: lerp(von.y, nach.y, f), zoom: lerp(von.zoom, nach.zoom, f) };
    c.save(); c.fillStyle = NACHT; c.fillRect(0, 0, B, H);
    kamera(c, cam, (c) => {
        weltkarte(c, t, { sputnik: sput });
        wolkenband(c, t, { alpha: sput ? 0.7 : 0.18 });
        if (sput) {      // Wirbel
            c.save(); c.translate(X(40), Y(62)); c.rotate(t * 0.05); c.strokeStyle = 'rgba(255,255,255,.4)'; c.lineWidth = 9; c.lineCap = 'round';
            for (let i = 0; i < 4; i++) { c.beginPath(); for (let a = 0; a < 5.4; a += 0.2) { const r = 14 + a * 22, aa = a + i * Math.PI / 2; c.lineTo(Math.cos(aa) * r, Math.sin(aa) * r * 0.8); } c.stroke(); }
            c.restore();
        }
        if (!sput) Object.keys(STAEDTE).forEach(k => { const st = STAEDTE[k]; marke(c, st, t, k === idd, cam.zoom); if (k !== idd || lt < 0.6) kleinesSymbol(c, st, t, cam.zoom); });
        else Object.keys(STAEDTE).forEach(k => marke(c, STAEDTE[k], t, false, cam.zoom));
        if (STAEDTE[idd] && idd !== 'zavtra') schild(c, STAEDTE[idd], lt, cam.zoom);
    });
    if (sput) {
        c.fillStyle = 'rgba(0,10,30,.55)'; c.beginPath(); c.roundRect(40, 90, 300, 40, 8); c.fill();
        schrift(c, 'СПУТНИК  ·  ОБЛАКА', 190, 111, 20, '#bfe3ff', { font: 'Manrope', dick: 800, sperr: 2 });
        c.fillStyle = '#ff4a4a'; c.beginPath(); c.arc(60, 110, 6 + 2 * Math.sin(t * 5), 0, 7); c.fill();
    }
    vignetteKarte(c); logo(c, t);
    inset(c, t, szene, 'Марина');
    c.restore();
}
function vignetteKarte(c) {
    const g = c.createRadialGradient(B / 2, H / 2, H * 0.4, B / 2, H / 2, B * 0.7); g.addColorStop(0, 'rgba(5,14,36,0)'); g.addColorStop(1, 'rgba(5,14,36,.55)'); c.fillStyle = g; c.fillRect(0, 0, B, H);
}

// ---------- Bild: Studio ----------
function studioHintergrund(c, t) {
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#16397a'], [1, '#0a1c42']]); c.fillRect(0, 0, B, H);
    // Lichtsäulen
    for (let i = 0; i < 6; i++) { const x = 40 + i * 190, g = c.createLinearGradient(x, 0, x + 60, 0); g.addColorStop(0, 'rgba(120,190,255,0)'); g.addColorStop(0.5, 'rgba(120,190,255,.08)'); g.addColorStop(1, 'rgba(120,190,255,0)'); c.fillStyle = g; c.fillRect(x, 0, 60, H); }
    // Videowand mit Karte
    c.save(); c.beginPath(); c.roundRect(34, 96, 560, 330, 18); c.clip();
    c.save(); c.translate(34 - 20 * 0.56, 96 + 10 * 0.56); c.scale(0.56, 0.56); weltkarte(c, t); wolkenband(c, t, { alpha: 0.2 }); Object.values(STAEDTE).forEach(st => marke(c, st, t, false, 0.8)); c.restore();
    c.restore();
    c.strokeStyle = mitAlpha(HELL, 0.8); c.lineWidth = 4; c.beginPath(); c.roundRect(34, 96, 560, 330, 18); c.stroke();
    c.strokeStyle = mitAlpha(HELL, 0.25); c.lineWidth = 12; c.beginPath(); c.roundRect(28, 90, 572, 342, 22); c.stroke();
}
function studio(c, t, szene) {
    const lt = lok(szene, t);
    studioHintergrund(c, t); logo(c, t);
    const s = 114, px = 790, py = 232, mund = sprechen(t, !spricht(szene, 'Марина') && !!szene);
    // Zeigearm Richtung Karte
    const hx = 640 + Math.sin(t * 1.4) * 12, hy = 300 + Math.cos(t * 1.1) * 8, aktiv = weich(0.4, 1.2, lt);
    arm(c, px - 1.55 * s, py + 1.65 * s, lerp(px - 1.1 * s, hx, aktiv), lerp(py + 3.0 * s, hy, aktiv), 38, '#e8602c', '#f1c9a6', 44, true);
    buste(c, px, py, s, { t, frau: true, frisur: 'bob', haar: '#7a4a2a', kleid: '#e8602c', kette: '#ffe08a', mund, laune: 0.6, brauen: 0.2, blick: -0.6, neigung: -0.03, ohrring: '#ffe08a' });
    // Bauchbinde
    c.fillStyle = 'rgba(8,24,56,.88)'; c.beginPath(); c.roundRect(420, 388, 400, 52, 8); c.fill(); c.fillStyle = ORANGE; c.fillRect(420, 388, 8, 52);
    schrift(c, 'МАРИНА ВОЛКОВА', 440, 406, 21, '#ffffff', { font: 'Manrope', dick: 800, aus: 'left' }); schrift(c, 'синоптик', 440, 428, 15, HELL, { font: 'Manrope', dick: 600, aus: 'left' });
}
// ---------- Bild: morgen (Moskau, Sonne) ----------
function zavtra(c, t, szene) {
    const lt = lok(szene, t);
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#4aa3ea'], [1, '#bfe3ff']]); c.fillRect(0, 0, B, H);
    schein(c, 330, 170, 330, '#fff3b0', 0.8);
    // Skyline Moskau (Kreml-Türme als Scherenschnitt)
    const sky = ['#1b4f86', '#245f9c'];
    [[40, 330, 70, 150], [130, 290, 54, 190], [210, 340, 90, 140], [330, 300, 60, 180], [430, 330, 80, 150], [540, 280, 50, 200]].forEach(([x, y, w, h], i) => { c.fillStyle = sky[i % 2]; c.fillRect(x, y, w, h); for (let j = 0; j < 6; j++) { c.fillStyle = 'rgba(255,240,170,.6)'; c.fillRect(x + 8 + (j % 2) * (w / 2 - 4), y + 14 + Math.floor(j / 2) * 36, 10, 14); } });
    // Turm mit Stern
    c.fillStyle = '#9b3a2a'; c.fillRect(244, 250, 44, 190); vieleck(c, [[236, 252], [266, 196], [296, 252]], '#2a6b52'); linie(c, [[266, 198], [266, 170]], '#d9b25a', 3); kreis(c, 266, 166, 8, '#ff3b3b');
    // Thermometer-Tafel
    c.save(); c.translate(500, 170); const a = weich(0.3, 1.1, lt); c.globalAlpha = a; c.scale(0.8 + 0.2 * a, 0.8 + 0.2 * a);
    c.fillStyle = 'rgba(6,20,48,.88)'; c.beginPath(); c.roundRect(-20, -60, 290, 190, 20); c.fill(); c.strokeStyle = mitAlpha(HELL, 0.7); c.lineWidth = 2; c.stroke();
    schrift(c, 'ЗАВТРА · МОСКВА', 125, -34, 21, ORANGE, { font: 'Manrope', dick: 800 });
    symbol(c, 'sonne', 55, 56, 76, t); schrift(c, gradText(-3), 185, 62, 62, '#ffffff', { font: 'Manrope', dick: 800 });
    c.restore();
    // Thermometer links
    const th = lerp(0.2, 0.52, weich(0.5, 2.0, lt));
    c.fillStyle = '#f2f5fa'; c.beginPath(); c.roundRect(420, 120, 26, 250, 13); c.fill(); kreis(c, 433, 378, 26, '#f2f5fa'); c.fillStyle = '#e03a3a'; c.beginPath(); c.roundRect(427, 372 - th * 250, 12, th * 250, 6); c.fill(); kreis(c, 433, 378, 20, '#e03a3a');
    logo(c, t);
    inset(c, t, szene, 'Марина');
}
// ---------- Bild: Rat mit Pointe ----------
function gieskanne(c, x, y, wipp) {      // Spitze zeigt nach links unten, Fußpunkt der Brause bei (x − 120, y + 52)
    c.save(); c.translate(x, y); c.rotate(wipp);
    c.fillStyle = '#4c9e5c'; c.beginPath(); c.roundRect(-10, -48, 110, 86, 14); c.fill();
    c.fillStyle = '#3b8049'; c.fillRect(-10, 18, 110, 8);
    c.strokeStyle = '#3b8049'; c.lineWidth = 12; c.lineCap = 'round'; c.beginPath(); c.arc(60, -50, 34, Math.PI * 1.1, Math.PI * 1.95); c.stroke();
    linie(c, [[-6, 16], [-70, 40], [-112, 56]], '#3b8049', 14); vieleck(c, [[-124, 40], [-96, 64], [-122, 72], [-132, 50]], '#5ab86a', '#3b8049', 3);
    c.restore();
}
function sovet(c, t, szene) {
    const lt = lok(szene, t), id = (szene && szene.id) || 'zont';
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#2f6ec0'], [1, '#12306a']]); c.fillRect(0, 0, B, H);
    for (let i = 0; i < 5; i++) { const x = 30 + i * 215, g = c.createLinearGradient(x, 0, x + 70, 0); g.addColorStop(0, 'rgba(160,210,255,0)'); g.addColorStop(0.5, 'rgba(160,210,255,.10)'); g.addColorStop(1, 'rgba(160,210,255,0)'); c.fillStyle = g; c.fillRect(x, 0, 70, H); }
    // Blumentopf links
    vieleck(c, [[40, 450], [160, 450], [150, 350], [52, 350]], '#b5593a'); c.fillStyle = '#8a3f28'; c.fillRect(46, 340, 108, 18);
    for (let i = 0; i < 7; i++) { const a = -0.9 + i * 0.3, wip = Math.sin(t * 1.5 + i) * 0.04; c.save(); c.translate(100, 342); c.rotate(a + wip); const gl = c.createLinearGradient(0, 0, 0, -120); gl.addColorStop(0, '#1f7a3e'); gl.addColorStop(1, '#46b05a'); c.beginPath(); c.ellipse(0, -75, 24, 84, 0, 0, 7); c.fillStyle = gl; c.fill(); c.restore(); }
    const regen = id === 'zont' ? 0 : id === 'oy' ? weich(0.1, 0.9, lt) : 1, auf = id === 'zont' ? 0 : id === 'oy' ? weich(0.6, 1.3, lt) : 1;
    const mx = id === 'sasha' ? 440 : 480, my = 238, s = 118, hx = mx + 1.5 * s, hy = my + 1.0 * s;
    const redet = id === 'sasha' ? false : !!szene || true;
    // Gießkanne und Regen
    if (id !== 'zont') {
        const wp = Math.sin(t * 2) * 0.03; gieskanne(c, 790, 80, 0.2 + wp);
        c.save(); c.strokeStyle = 'rgba(200,230,255,.8)'; c.lineWidth = 2.4; c.lineCap = 'round'; c.globalAlpha = regen; c.beginPath();
        const z = zufall(5);
        for (let i = 0; i < 80; i++) { const x = 560 + z(0, 300), y0 = 125 + z(0, 330), ph = (t * z(330, 480) + y0) % 330, yy = 125 + ph; c.moveTo(x - ph * 0.1, yy); c.lineTo(x - ph * 0.1 - 3, yy + 20); }
        c.stroke(); c.restore();
    }
    // Marina
    const sprichtM = id !== 'sasha';
    buste(c, mx, my, s, { t, frau: true, frisur: 'bob', haar: '#7a4a2a', kleid: '#e8602c', kette: '#ffe08a', ohrring: '#ffe08a',
        mund: sprichtM ? sprechen(t, !spricht(szene, 'Марина') && !!szene) : 0.08, laune: id === 'oy' ? -0.5 : 0.5, brauen: id === 'oy' ? 1 : id === 'sasha' ? 0.5 : 0.15, blick: id === 'sasha' ? 0.9 : 0 });
    // Schirm: zu und hochgehalten, dann offen über dem Kopf
    if (auf < 0.02) {
        arm(c, mx + 1.55 * s, my + 1.75 * s, hx + 40, hy + 40, 40, '#e8602c', '#f1c9a6', -30);
        c.save(); c.translate(hx + 40, hy + 40); c.rotate(-0.12); c.fillStyle = '#2a2a33'; c.fillRect(-3, -150, 6, 200); vieleck(c, [[-12, -150], [0, -225], [12, -150]], '#d33a4a'); linie(c, [[0, 50], [10, 62], [24, 56]], '#2a2a33', 6); c.restore();
    } else {
        const cx = mx + 0.35 * s, cy = my - 1.05 * s, rw = 175 * auf;
        arm(c, mx + 1.55 * s, my + 1.75 * s, hx, hy, 40, '#e8602c', '#f1c9a6', -30);
        linie(c, [[cx, cy], [hx, hy - 6]], '#2a2a33', 6);
        c.save(); c.translate(cx, cy); c.fillStyle = '#d33a4a'; c.beginPath(); c.moveTo(-rw, 0); c.quadraticCurveTo(0, -130 * auf - 6, rw, 0);
        for (let i = 0; i < 4; i++) c.quadraticCurveTo(rw - (i + 0.5) * rw / 2, 22, rw - (i + 1) * rw / 2, 0); c.closePath(); c.fill();
        c.strokeStyle = 'rgba(0,0,0,.2)'; c.lineWidth = 2; for (let i = -2; i <= 2; i++) { c.beginPath(); c.moveTo(0, -62 * auf); c.lineTo(i * rw / 2.4, 2); c.stroke(); }
        kreis(c, 0, -60 * auf, 6, '#2a2a33'); c.restore();
        // Tropfen perlen am Schirmrand
    }
    // Sascha mit Kanne
    if (id === 'sasha') {
        buste(c, 850, 340, 56, { t, frisur: 'kurz', haar: '#2b2118', kleid: '#556b2f', hemd: '#e8dfc8', mund: sprechen(t, !spricht(szene, 'Саша') && !!szene), laune: 0.7, brauen: 0.5, blick: -0.9, phase: 2 });
        arm(c, 850 + 1.3 * 56, 340 + 1.7 * 56, 872, 150, 22, '#556b2f', '#f1c9a6', 30);
    }
    // Bauchbinde
    c.fillStyle = 'rgba(8,24,56,.88)'; c.beginPath(); c.roundRect(60, 388, 330, 52, 8); c.fill(); c.fillStyle = ORANGE; c.fillRect(60, 388, 8, 52);
    schrift(c, id === 'sasha' ? 'САША · ЭЛЕКТРИК' : 'ЗАВТРА: СОЛНЦЕ', 80, 414, 20, '#ffffff', { font: 'Manrope', dick: 800, aus: 'left' });
    logo(c, t);
}
// ---------- Titel / Schluss ----------
function titel(c, t) {
    const a = weich(0, 0.8, t), k = weich(0.4, 1.6, t);
    c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#0b2a63'], [1, '#2f78b8']]); c.fillRect(0, 0, B, H);
    c.save(); c.translate(B / 2, H / 2 + 20); c.rotate(t * 0.15); for (let i = 0; i < 16; i++) { c.rotate(Math.PI / 8); c.fillStyle = mitAlpha('#ffffff', i % 2 ? 0.05 : 0.02); c.beginPath(); c.moveTo(0, 0); c.lineTo(900, -80); c.lineTo(900, 80); c.fill(); } c.restore();
    wolken(c, t, { y: 400, alpha: 0.5, n: 6, tempo: 14, saat: 3, gr: 1.6 }); wolken(c, t, { y: 120, alpha: 0.35, n: 5, tempo: 9, saat: 8, gr: 1.1 });
    symbol(c, 'sonne', 512 - 270, 250, 150 * (0.7 + 0.3 * k), t); symbol(c, 'schnee', 512 + 270, 262, 140 * (0.7 + 0.3 * k), t); 
    c.save(); c.globalAlpha = a; c.fillStyle = ORANGE; c.beginPath(); c.roundRect(236, 205, 552, 120, 18); c.fill();
    schrift(c, 'ПРОГНОЗ ПОГОДЫ', 512, 266, 62, '#10223f', { font: 'Manrope', dick: 800, sperr: 2 }); c.restore();
    schrift(c, '18:55  ·  Первый канал города', 512, 372, 22, '#d8ecff', { font: 'Manrope', dick: 600, sperr: 3 });
}
function schluss(c, t) {
    c.fillStyle = '#0b1f45'; c.fillRect(0, 0, B, H); symbol(c, 'sonne', 512, 260, 120, t);
    schrift(c, 'ПОГОДА · ДО ЗАВТРА!', 512, 380, 36, '#ffffff', { font: 'Manrope', dick: 800, sperr: 2 });
}

export default {
    id: 'pogoda',
    plakat: { szene: 'studio', t: 3 },
    titel, schluss,
    szenen: {
        studio, karte: (c, t, s) => karte(c, t, s), zavtra, sovet, gruss: (c, t, s) => studio(c, t, s || { id: 'gruss' }),
        sputnik: (c, t, s) => karte(c, t, s || { id: 'sputnik' }, 'sputnik'),
        moskva: (c, t, s) => karte(c, t, s || { id: 'moskva' }, 'moskva'), piter: (c, t, s) => karte(c, t, s || { id: 'piter' }, 'piter'),
        sochi: (c, t, s) => karte(c, t, s || { id: 'sochi' }, 'sochi'), novosibirsk: (c, t, s) => karte(c, t, s || { id: 'novosibirsk' }, 'novosibirsk'),
        vladivostok: (c, t, s) => karte(c, t, s || { id: 'vladivostok' }, 'vladivostok'),
        zont: (c, t, s) => sovet(c, t, s || { id: 'zont' }), oy: (c, t, s) => sovet(c, t, s || { id: 'oy' }), sasha: (c, t, s) => sovet(c, t, s || { id: 'sasha' }),
    },
};
