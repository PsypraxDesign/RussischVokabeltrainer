// 8. Stunde „Один и много“: Plural -ы / -и / -а. Endung in der Farbe des Geschlechts: männlich BLAU, weiblich ROT, sächlich GRÜN.
import { tafel, schreibe, strich, kreis, pfeil, unter, bild, da, bogen, WEISS, GELB, ROT, BLAU, GRUEN, FONT } from './kreide.js';

function teile(c, stuecke, x, y, t, { groesse = 60, ab = 0, in: dauer = 1 } = {}) {
    c.save(); c.font = `700 ${groesse}px ${FONT}`; const br = stuecke.map(([s]) => c.measureText(s).width); c.restore();
    const lang = stuecke.reduce((a, [s]) => a + s.length, 0);
    let x0 = x - br.reduce((a, b) => a + b, 0) / 2, z = ab;
    stuecke.forEach(([s, farbe], i) => { const d = dauer * s.length / lang; schreibe(c, s, x0, y, t, { groesse, farbe: farbe || WEISS, ab: z, in: d }); x0 += br[i]; z += d; });
}
const M = (c, s, x, y, t, o = {}) => schreibe(c, s, x, y, t, { aus: 'center', ...o });
const durch = (c, x1, x2, y, t, ab) => strich(c, [[x1, y + 4], [x2, y - 6]], t, { farbe: ROT, breite: 9, ab, in: 0.3 });
const form = (c, x, y, g, t, ab, farbe, liste, dauer = 0.7) => liste.forEach((p, i) => strich(c, p.map(([a, b]) => [x + a * g, y + b * g]), t, { farbe, breite: Math.max(3, g * 0.045), ab: ab + i * dauer / liste.length, in: dauer / liste.length }));

// Eigene Zeichnungen
const EIGEN = {
    lampe: [[[-.22, -.4], [.22, -.4], [.36, -.06], [-.36, -.06], [-.22, -.4]], [[0, -.06], [0, .36]], [[-.22, .42], [.22, .42]]],
    stuhl: [[[-.25, -.46], [-.25, .46]], [[-.25, -.46], [-.1, -.46], [-.1, .04]], [[-.25, .06], [.3, .06]], [[.3, .06], [.3, .46]]],
    tuer: [[[-.26, .46], [-.26, -.46], [.26, -.46], [.26, .46], [-.26, .46]], bogen(.13, 0, .04, .04, 0, Math.PI * 2, 10)],
    messer: [[[-.48, .04], [-.36, -.07], [-.2, -.11], [.08, -.11], [.08, .08], [-.2, .09], [-.48, .04]], [[.08, -.08], [.44, -.08], [.48, -.01], [.44, .06], [.08, .06]], [[.2, -.01], [.23, -.01]], [[.34, -.01], [.37, -.01]]],
    kalender: [[[-.36, -.3], [.36, -.3], [.36, .4], [-.36, .4], [-.36, -.3]], [[-.36, -.1], [.36, -.1]], [[-.18, -.42], [-.18, -.22]], [[.18, -.42], [.18, -.22]], [[-.2, .06], [-.12, .06]], [[0, .06], [.08, .06]], [[-.2, .22], [-.12, .22]], [[0, .22], [.08, .22]]],
    pirog: [bogen(0, .14, .46, .3, Math.PI, Math.PI * 2, 20), [[-.46, .14], [.46, .14], [.38, .3], [-.38, .3], [-.46, .14]], [[-.18, -.06], [-.1, .04]], [[.04, -.1], [.12, 0]], [[.22, -.04], [.3, .06]]],
};
function ding(c, was, x, y, g, t, ab, farbe, dauer = 0.6) {
    if (EIGEN[was]) form(c, x, y, g, t, ab, farbe, EIGEN[was], dauer); else bild(c, was, x, y, g, t, { ab, in: dauer, farbe });
}
// Die Standardreihe: oben Bilder (eins | viele), unten die Wörter
function paar(c, t, was, eins, viele, farbe, { y = 195, g = 190, wy = 430, groesse = 86 } = {}) {
    tafel(c);
    ding(c, was, 230, y, g, t, 0.3, farbe);
    pfeil(c, 390, y, 470, y, t, { ab: 0.9, in: 0.2 });
    [[640, -35], [850, -35], [745, 60]].forEach(([x, dy], i) => ding(c, was, x, y + dy, g * 0.62, t, 1.0 + i * 0.25, farbe, 0.4));
    teile(c, eins, 230, wy, t, { groesse, ab: 0.7, in: 0.6 });
    teile(c, viele, 745, wy, t, { groesse, ab: 1.9, in: 0.9 });
}
const stol = (c, t) => paar(c, t, 'tisch', [['стол']], [['стол'], ['ы', BLAU]], BLAU);
const lampa = (c, t) => paar(c, t, 'lampe', [['ламп'], ['а', ROT]], [['ламп'], ['ы', ROT]], ROT);
const okno = (c, t) => paar(c, t, 'fenster', [['окн'], ['о́', GRUEN]], [['о́', WEISS], ['кн'], ['а', GRUEN]], GRUEN);
function fehler(c, t) {
    paar(c, t, 'buch', [['книг'], ['а', ROT]], [['книг'], ['ы', GELB]], ROT);
    M(c, '?', 930, 430, t, { groesse: 120, ab: 2.6, in: 0.3, farbe: GELB });
}
function igi(c, t) {
    tafel(c);
    teile(c, [['кни'], ['г', GELB], ['ы', ROT]], 512, 150, 99, { groesse: 140 });
    durch(c, 590, 690, 150, t, 0.3);
    teile(c, [['кни'], ['ги', GELB]], 512, 390, t, { groesse: 170, ab: 1.0, in: 1.2 });
    unter(c, 505, 680, 485, t, { ab: 2.3 });
}
function regel(c, t) {
    tafel(c);
    M(c, 'после', 512, 70, t, { groesse: 48, ab: 0.2, in: 0.3, farbe: GELB });
    ['г', 'к', 'х', 'ж', 'ч', 'ш', 'щ'].forEach((b, i) => M(c, b, 140 + i * 124, 185, t, { groesse: 120, ab: 0.4 + i * 0.15, in: 0.15 }));
    pfeil(c, 512, 260, 512, 325, t, { ab: 1.6, in: 0.3 });
    M(c, 'и', 370, 420, t, { groesse: 160, ab: 1.9, in: 0.4, farbe: GRUEN });
    M(c, 'ы', 660, 420, t, { groesse: 160, ab: 2.3, in: 0.3 });
    durch(c, 590, 735, 420, t, 2.6);
}
function zwei(c, t, l, r) {          // zwei Wortpaare mit Zeichnung, links und rechts
    tafel(c);
    strich(c, [[512, 50], [512, 515]], t, { breite: 3, ab: 0.1, in: 0.3 });
    [l, r].forEach((p, i) => {
        const x = 256 + i * 512, ab = 0.3 + i * 1.0;
        ding(c, p.was, x, 140, 170, t, ab, p.farbe);
        teile(c, p.eins, x, 300, t, { groesse: 72, ab: ab + 0.4, in: 0.4 });
        pfeil(c, x, 350, x, 385, t, { ab: ab + 0.8, in: 0.1, kopf: 12 });
        teile(c, p.viele, x, 450, t, { groesse: 82, ab: ab + 0.9, in: 0.7 });
    });
}
const ruchki = (c, t) => zwei(c, t,
    { was: 'stift', farbe: ROT, eins: [['ручк'], ['а', ROT]], viele: [['руч'], ['к', GELB], ['и', ROT]] },
    { was: 'messer', farbe: BLAU, eins: [['нож']], viele: [['но'], ['ж', GELB], ['и', BLAU]] });
const dver = (c, t) => zwei(c, t,
    { was: 'tuer', farbe: ROT, eins: [['двер'], ['ь', ROT]], viele: [['двер'], ['и', ROT]] },
    { was: 'kalender', farbe: ROT, eins: [['недел'], ['я', ROT]], viele: [['недел'], ['и', ROT]] });
function yabloko(c, t) {
    paar(c, t, 'apfel', [['яблок'], ['о', GRUEN]], [['яблок'], ['и', GELB]], null, { wy: 390 });
    M(c, 'исключение!', 512, 495, t, { groesse: 56, ab: 2.3, in: 0.7, farbe: GELB });
}
function stul(c, t) {
    paar(c, t, 'stuhl', [['стул']], [['стул'], ['ья', GELB]], BLAU, { wy: 370 });
    M(c, 'брат → братья     друг → друзья', 512, 490, t, { groesse: 48, ab: 2.1, in: 0.9 });
}
function doma(c, t) {
    paar(c, t, 'haus', [['дом']], [['дом'], ['а́', GELB]], null, { wy: 370 });
    teile(c, [['город  →  город'], ['а́', GELB]], 512, 490, t, { groesse: 58, ab: 2.1, in: 0.9 });
}
function deti(c, t) {
    tafel(c);
    bild(c, 'junge', 230, 170, 250, t, { ab: 0.3, in: 0.6 });
    pfeil(c, 380, 170, 470, 170, t, { ab: 0.8, in: 0.2 });
    ['maedchen', 'junge', 'maedchen'].forEach((w, i) => bild(c, w, 600 + i * 150, 170, 210, t, { ab: 0.9 + i * 0.25, in: 0.4 }));
    teile(c, [['ребёнок']], 230, 360, t, { groesse: 68, ab: 0.6, in: 0.6 });
    teile(c, [['дети', GELB]], 750, 360, t, { groesse: 90, ab: 1.6, in: 0.6 });
    teile(c, [['человек  →  '], ['люди', GELB]], 512, 485, t, { groesse: 60, ab: 2.1, in: 0.9 });
}
function moi(c, t) {
    tafel(c);
    ['мой стол', 'моя книга', 'моё окно'].forEach((s, i) => {
        const y = 120 + i * 150, f = [BLAU, ROT, GRUEN][i], ab = 0.3 + i * 0.7;
        const [a, b] = s.split(' ');
        teile(c, [[a.slice(0, 2)], [a.slice(2), f], [' ' + b]], 250, y, t, { groesse: 66, ab, in: 0.4 });
        pfeil(c, 455, y, 540, y, t, { ab: ab + 0.4, in: 0.15 });
        const [v, e] = [['стол', 'ы'], ['книг', 'и'], ['окн', 'а']][i];
        teile(c, [['мо'], ['и ', GELB], [v], [e, f]], 750, y, t, { groesse: 66, ab: ab + 0.6, in: 0.5 });
    });
}
function pirogi(c, t) {
    paar(c, t, 'pirog', [['мой пирог']], [['мои пирог'], ['и́', BLAU]], GELB, { groesse: 70 });
}

function titel(c, t) {
    tafel(c);
    M(c, '8-й урок', 512, 110, t, { groesse: 54, ab: 0.2, in: 0.5, farbe: GELB });
    M(c, 'Один и много', 512, 260, t, { groesse: 104, ab: 0.6, in: 1.3 });
    bild(c, 'apfel', 260, 420, 140, t, { ab: 1.6, in: 0.4 });
    [0, 1, 2].forEach(i => bild(c, 'apfel', 610 + i * 110, 420, 110, t, { ab: 2.0 + i * 0.2, in: 0.3 }));
}
function schluss(c, t) { tafel(c); M(c, 'Молодцы!', 512, 250, 99, { groesse: 120, farbe: GRUEN }); bild(c, 'stern', 512, 410, 140, t, { ab: 0.1, in: 0.5 }); }

export default {
    id: 'mnozhestvennoe', plakat: { szene: 'stol', t: 3 }, titel, schluss,
    szenen: { stol, lampa, okno, fehler, igi, regel, ruchki, dver, yabloko, stul, doma, deti, moi, pirogi },
};
