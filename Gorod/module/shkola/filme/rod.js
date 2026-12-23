// 7. Stunde „Он, она, оно“: Geschlecht an der Endung. Durchgehend: männlich BLAU, weiblich ROT, sächlich GRÜN.
import { tafel, schreibe, strich, kreis, pfeil, unter, bild, da, bogen, WEISS, GELB, ROT, BLAU, GRUEN, FONT } from './kreide.js';

function teile(c, stuecke, x, y, t, { groesse = 60, ab = 0, in: dauer = 1 } = {}) {
    c.save(); c.font = `700 ${groesse}px ${FONT}`; const br = stuecke.map(([s]) => c.measureText(s).width); c.restore();
    const lang = stuecke.reduce((a, [s]) => a + s.length, 0);
    let x0 = x - br.reduce((a, b) => a + b, 0) / 2, z = ab;
    stuecke.forEach(([s, farbe], i) => { const d = dauer * s.length / lang; schreibe(c, s, x0, y, t, { groesse, farbe: farbe || WEISS, ab: z, in: d }); x0 += br[i]; z += d; });
}
const M = (c, s, x, y, t, o = {}) => schreibe(c, s, x, y, t, { aus: 'center', ...o });
const durch = (c, x1, x2, y, t, ab) => strich(c, [[x1, y + 4], [x2, y - 6]], t, { farbe: ROT, breite: 9, ab, in: 0.3 });

// ---------- Die Tabelle, drei Spalten ----------
const SP = [
    { x: 172, f: BLAU, kopf: 'он', ding: 'tisch', stamm: 'сто', ende: 'л', mein: 'мой', regel: ['согласный, -й'] },
    { x: 512, f: ROT, kopf: 'она', ding: 'buch', stamm: 'книг', ende: 'а', mein: 'моя', regel: ['-а, -я'] },
    { x: 852, f: GRUEN, kopf: 'оно', ding: 'fenster', stamm: 'окн', ende: 'о', mein: 'моё', regel: ['-о, -е, -ё'] },
];
function kopf(c, i, t, ab = 0) { const s = SP[i]; M(c, s.kopf, s.x, 66, t, { groesse: 78, ab, in: 0.4, farbe: s.f }); unter(c, s.x - 70, s.x + 70, 112, t, { farbe: s.f, ab: ab + 0.4, in: 0.3 }); }
function spalte(c, i, t) {
    const s = SP[i];
    bild(c, s.ding, s.x, 208, 150, t, { ab: 0.3, in: 0.8, farbe: s.f });
    teile(c, [[s.stamm], [s.ende, s.f]], s.x, 340, t, { groesse: 66, ab: 1.2, in: 0.7 });
    teile(c, [[s.mein + ' ', s.f], [s.stamm], [s.ende, s.f]], s.x, 430, t, { groesse: 46, ab: 2.0, in: 0.8 });
}
function tabelle(c, t, fertig) {
    tafel(c);
    strich(c, [[342, 30], [342, 525]], 99, { breite: 3 }); strich(c, [[682, 30], [682, 525]], 99, { breite: 3 });
    SP.forEach((_, i) => kopf(c, i, 99));
    for (let i = 0; i < fertig; i++) spalte(c, i, 99);
}
function start(c, t) {
    tafel(c);
    strich(c, [[342, 30], [342, 525]], t, { breite: 3, ab: 0.2, in: 0.4 }); strich(c, [[682, 30], [682, 525]], t, { breite: 3, ab: 0.4, in: 0.4 });
    SP.forEach((s, i) => { kopf(c, i, t, 0.6 + i * 0.6); M(c, '?', s.x, 320, t, { groesse: 160, ab: 2.2 + i * 0.2, in: 0.2, farbe: s.f }); });
}
const stol = (c, t) => { tabelle(c, t, 0); spalte(c, 0, t); };
const kniga = (c, t) => { tabelle(c, t, 1); spalte(c, 1, t); };
const okno = (c, t) => { tabelle(c, t, 2); spalte(c, 2, t); };
function endung(c, t) {
    tabelle(c, t, 0);
    SP.forEach((s, i) => {
        teile(c, [[s.stamm], [s.ende, s.f]], s.x, 215, 99, { groesse: 80 });
        const b = i === 0 ? 27 : 28;
        c.save(); c.font = `700 80px ${FONT}`; const w = c.measureText(s.stamm + s.ende).width, e = c.measureText(s.ende).width; c.restore();
        kreis(c, s.x + w / 2 - e / 2, 217, b + 12, t, { farbe: GELB, ab: 0.3 + i * 0.3, in: 0.5, breite: 5, ry: 48 });
        pfeil(c, s.x, 278, s.x, 340, t, { farbe: s.f, ab: 1.3 + i * 0.3, in: 0.2 });
        M(c, s.regel[0], s.x, 405, t, { groesse: i === 0 ? 40 : 58, ab: 1.7 + i * 0.3, in: 0.6, farbe: s.f });
    });
}
function dom(c, t) {
    tafel(c);
    bild(c, 'haus', 290, 285, 370, t, { ab: 0.3, in: 1.0 });
    teile(c, [['до'], ['м', BLAU]], 730, 130, t, { groesse: 130, ab: 1.0, in: 0.6 });
    teile(c, [['он', BLAU]], 730, 280, t, { groesse: 90, ab: 1.7, in: 0.4 });
    teile(c, [['мой ', BLAU], ['дом!']], 730, 420, t, { groesse: 90, ab: 2.2, in: 0.8 });
}
function ruchka(c, t) {
    tafel(c);
    teile(c, [['Где моя ручка?']], 512, 90, t, { groesse: 76, ab: 0.3, in: 0.9 });
    bild(c, 'stift', 290, 320, 300, t, { ab: 1.0, in: 0.7, farbe: ROT });
    teile(c, [['ручк'], ['а', ROT]], 720, 260, t, { groesse: 100, ab: 1.6, in: 0.6 });
    teile(c, [['Вот '], ['она', ROT], ['!']], 720, 420, t, { groesse: 90, ab: 2.3, in: 0.7 });
}
function fehler(c, t) {
    tafel(c);
    bild(c, 'apfel', 270, 290, 330, t, { ab: 0.3, in: 0.9 });
    teile(c, [['моя ', ROT], ['яблоко']], 690, 250, t, { groesse: 80, ab: 1.2, in: 1.1 });
    M(c, '?!', 690, 400, t, { groesse: 130, ab: 2.4, in: 0.4, farbe: GELB });
}
function moyo(c, t) {
    tafel(c);
    bild(c, 'apfel', 270, 290, 330, 99);
    M(c, 'моя', 690, 100, 99, { groesse: 70, farbe: ROT });
    durch(c, 610, 770, 100, t, 0.3);
    teile(c, [['моё ', GRUEN], ['яблок'], ['о', GRUEN]], 690, 260, t, { groesse: 80, ab: 0.8, in: 1.2 });
    c.save(); c.font = `700 80px ${FONT}`; const w = c.measureText('моё яблоко').width, o = c.measureText('о').width; c.restore();
    kreis(c, 690 + w / 2 - o / 2, 263, 32, t, { farbe: GELB, ab: 2.1, in: 0.4, ry: 40 });
    M(c, '-о  →  оно', 690, 420, t, { groesse: 60, ab: 2.4, in: 0.6, farbe: GRUEN });
}
function vater(c, x, y, g, t, ab) {
    bild(c, 'junge', x, y, g, t, { ab, in: 0.8 });
    strich(c, [[x - g * 0.08, y - g * 0.23], [x, y - g * 0.25], [x + g * 0.08, y - g * 0.23]], t, { farbe: GELB, breite: 7, ab: ab + 0.8, in: 0.2 });
}
function papa(c, t) {
    tafel(c);
    vater(c, 270, 290, 400, t, 0.3);
    teile(c, [['пап'], ['а', ROT]], 700, 170, t, { groesse: 130, ab: 1.0, in: 0.6 });
    teile(c, [['она', ROT], ['?!', GELB]], 700, 370, t, { groesse: 110, ab: 2.0, in: 0.7 });
}
function papa2(c, t) {
    tafel(c);
    vater(c, 240, 290, 400, 99, 0);
    M(c, 'она', 690, 80, 99, { groesse: 60, farbe: ROT }); durch(c, 615, 765, 80, t, 0.2);
    teile(c, [['он', BLAU], [' — мой папа']], 690, 200, t, { groesse: 76, ab: 0.5, in: 1.0 });
    teile(c, [['дяд'], ['я', GELB]], 690, 340, t, { groesse: 72, ab: 1.7, in: 0.5 });
    teile(c, [['дедушк'], ['а', GELB]], 690, 450, t, { groesse: 72, ab: 2.3, in: 0.6 });
}
function weich(c, t) {
    tafel(c);
    M(c, 'ь', 512, 190, t, { groesse: 260, ab: 0.3, in: 0.7, farbe: GELB });
    M(c, 'он', 180, 250, t, { groesse: 100, ab: 1.2, in: 0.4, farbe: BLAU });
    M(c, 'она', 844, 250, t, { groesse: 100, ab: 1.5, in: 0.4, farbe: ROT });
    M(c, '?', 340, 250, t, { groesse: 110, ab: 2.0, in: 0.2 }); M(c, '?', 684, 250, t, { groesse: 110, ab: 2.1, in: 0.2 });
    M(c, 'надо запомнить!', 512, 440, t, { groesse: 76, ab: 1.9, in: 1.0 });
}
function dver(c, t) {
    tafel(c);
    strich(c, [[512, 40], [512, 525]], t, { breite: 3, ab: 0.1, in: 0.3 });
    const P = (p) => p.map(([a, b]) => [130 + a, 210 + b]);
    strich(c, P([[-60, 110], [-60, -130], [70, -130], [70, 110]]), t, { farbe: ROT, breite: 7, ab: 0.3, in: 0.6 });
    kreis(c, 175, 205, 9, t, { farbe: GELB, ab: 0.9, in: 0.2 });
    bild(c, 'sonne', 640, 200, 180, t, { ab: 1.3, in: 0.7 });
    teile(c, [['двер'], ['ь', GELB]], 355, 150, t, { groesse: 70, ab: 0.8, in: 0.5 });
    M(c, 'она', 355, 250, t, { groesse: 70, ab: 1.3, in: 0.3, farbe: ROT });
    teile(c, [['ден'], ['ь', GELB]], 865, 150, t, { groesse: 70, ab: 1.6, in: 0.5 });
    M(c, 'он', 865, 250, t, { groesse: 70, ab: 2.1, in: 0.3, farbe: BLAU });
    M(c, 'ночь · тетрадь', 256, 420, t, { groesse: 48, ab: 2.1, in: 0.8, farbe: ROT });
    M(c, 'словарь', 768, 420, t, { groesse: 48, ab: 2.4, in: 0.5, farbe: BLAU });
}

function titel(c, t) {
    tafel(c);
    M(c, '7-й урок', 512, 110, t, { groesse: 54, ab: 0.2, in: 0.5, farbe: GELB });
    teile(c, [['он', BLAU], [', '], ['она', ROT], [', '], ['оно', GRUEN]], 512, 270, t, { groesse: 120, ab: 0.6, in: 1.5 });
    bild(c, 'tisch', 300, 430, 140, t, { ab: 1.6, farbe: BLAU }); bild(c, 'buch', 512, 430, 140, t, { ab: 2.0, farbe: ROT }); bild(c, 'fenster', 724, 430, 140, t, { ab: 2.4, in: 0.5, farbe: GRUEN });
}
function schluss(c, t) { tafel(c); M(c, 'Молодцы!', 512, 250, 99, { groesse: 120, farbe: GRUEN }); bild(c, 'stern', 512, 410, 140, t, { ab: 0.1, in: 0.5 }); }

export default {
    id: 'rod', plakat: { szene: 'endung', t: 3 }, titel, schluss,
    szenen: { start, stol, kniga, okno, endung, dom, ruchka, fehler, moyo, papa, papa2, weich, dver },
};
