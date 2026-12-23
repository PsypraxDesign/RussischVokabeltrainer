// 10. Stunde „Где? В школе, на столе“: в / на + Präpositiv. Die Endung -е ist GELB.
import { tafel, schreibe, strich, kreis, pfeil, unter, bild, da, bogen, WEISS, GELB, ROT, BLAU, GRUEN, FONT } from './kreide.js';

function teile(c, stuecke, x, y, t, { groesse = 60, ab = 0, in: dauer = 1 } = {}) {
    c.save(); c.font = `700 ${groesse}px ${FONT}`; const br = stuecke.map(([s]) => c.measureText(s).width); c.restore();
    const lang = stuecke.reduce((a, [s]) => a + s.length, 0);
    let x0 = x - br.reduce((a, b) => a + b, 0) / 2, z = ab;
    stuecke.forEach(([s, farbe], i) => { const d = dauer * s.length / lang; schreibe(c, s, x0, y, t, { groesse, farbe: farbe || WEISS, ab: z, in: d }); x0 += br[i]; z += d; });
}
const M = (c, s, x, y, t, o = {}) => schreibe(c, s, x, y, t, { aus: 'center', ...o });
const durch = (c, x1, x2, y, t, ab) => strich(c, [[x1, y + 4], [x2, y - 6]], t, { farbe: ROT, breite: 9, ab, in: 0.3 });
const zug = (c, t, ab, farbe, liste, dauer = 0.8, breite = 6) => liste.forEach((p, i) => strich(c, p, t, { farbe, breite, ab: ab + i * dauer / liste.length, in: dauer / liste.length }));

// Ein Schreibtisch mit Schublade; (x, y) = Mitte der Platte
function tisch(c, x, y, t, ab, offen = false) {
    zug(c, t, ab, GELB, [[[x - 190, y], [x + 190, y], [x + 190, y + 22], [x - 190, y + 22], [x - 190, y]], [[x - 165, y + 22], [x - 170, y + 180]], [[x + 165, y + 22], [x + 170, y + 180]]]);
    if (offen) zug(c, t, ab + 0.6, GELB, [[[x - 110, y + 22], [x - 110, y + 105], [x + 110, y + 105], [x + 110, y + 22]], [[x - 18, y + 92], [x + 18, y + 92]]], 0.4);
}
function frau(c, x, y, g, t, ab) { bild(c, 'maedchen', x, y, g, t, { ab, in: 0.8 }); }
function tasche(c, x, y, t, ab) {
    zug(c, t, ab, BLAU, [[[x - 140, y - 40], [x + 140, y - 40], [x + 115, y + 150], [x - 115, y + 150], [x - 140, y - 40]], bogen(x, y - 40, 80, 90, Math.PI, Math.PI * 2, 20)], 0.9, 7);
}
function schulhaus(c, x, y, t, ab) {
    zug(c, t, ab, WEISS, [[[x - 170, y + 150], [x - 170, y - 70], [x + 170, y - 70], [x + 170, y + 150], [x - 170, y + 150]], [[x - 190, y - 66], [x, y - 170], [x + 190, y - 66]], [[x - 35, y + 150], [x - 35, y + 60], [x + 35, y + 60], [x + 35, y + 150]]], 0.9);
    [-105, 105].forEach((d, i) => zug(c, t, ab + 0.9 + i * 0.15, BLAU, [[[x + d - 38, y - 30], [x + d + 38, y - 30], [x + d + 38, y + 40], [x + d - 38, y + 40], [x + d - 38, y - 30]], [[x + d, y - 30], [x + d, y + 40]]], 0.3, 5));
    M(c, 'ШКОЛА', x, y - 100, t, { groesse: 34, ab: ab + 1.2, in: 0.4, farbe: GELB });
}

function vopros(c, t) {
    tafel(c);
    teile(c, [['Где', GELB], [' моя книга?']], 512, 100, t, { groesse: 90, ab: 0.3, in: 1.2 });
    tisch(c, 320, 290, t, 1.3, true);
    bild(c, 'buch', 730, 320, 180, t, { ab: 1.9, in: 0.6 });
    M(c, '?', 860, 300, t, { groesse: 170, ab: 2.5, in: 0.4, farbe: GELB });
}
function nastole(c, t) {
    tafel(c);
    tisch(c, 512, 215, t, 0.2);
    bild(c, 'buch', 512, 158, 170, t, { ab: 0.8, in: 0.6 });
    teile(c, [['Книга '], ['на', GELB], [' стол'], ['е', GELB], ['!']], 512, 470, t, { groesse: 90, ab: 1.4, in: 1.3 });
}
function vstole(c, t) {
    tafel(c);
    tisch(c, 512, 150, t, 0.2, true);
    bild(c, 'buch', 512, 213, 80, t, { ab: 1.0, in: 0.5 });
    pfeil(c, 800, 215, 645, 215, t, { ab: 1.4, in: 0.3, farbe: GELB });
    teile(c, [['Книга '], ['в', GELB], [' стол'], ['е', GELB], ['.']], 512, 450, t, { groesse: 90, ab: 1.6, in: 1.3 });
}
function regel(c, t) {
    tafel(c);
    strich(c, [[512, 50], [512, 515]], t, { breite: 3, ab: 0.1, in: 0.3 });
    const kasten = (x, ab) => zug(c, t, ab, WEISS, [[[x - 120, 250], [x + 120, 250], [x + 120, 390], [x - 120, 390], [x - 120, 250]]], 0.5);
    M(c, 'на', 256, 90, t, { groesse: 110, ab: 0.3, in: 0.4, farbe: GELB });
    kasten(256, 0.7); kreis(c, 256, 215, 32, t, { farbe: ROT, ab: 1.2, in: 0.3, fuell: ROT, breite: 8 });
    M(c, 'сверху', 256, 470, t, { groesse: 60, ab: 1.4, in: 0.5 });
    M(c, 'в', 768, 90, t, { groesse: 110, ab: 1.7, in: 0.3, farbe: GELB });
    kasten(768, 1.9); kreis(c, 768, 322, 32, t, { farbe: ROT, ab: 2.3, in: 0.3, fuell: ROT, breite: 8 });
    M(c, 'внутри', 768, 470, t, { groesse: 60, ab: 2.4, in: 0.6 });
}
function endung(c, t) {
    tafel(c);
    M(c, 'где?', 512, 60, t, { groesse: 54, ab: 0.1, in: 0.3, farbe: GELB });
    [[['стол'], [['на стол'], ['е', GELB]], BLAU], [['школ', 'а', ROT], [['в школ'], ['е', GELB]], ROT], [['окн', 'о', GRUEN], [['на окн'], ['е', GELB]], GRUEN]].forEach(([g, n, f], i) => {
        const y = 165 + i * 140, ab = 0.3 + i * 0.75;
        teile(c, g[1] ? [[g[0]], [g[1], f]] : [[g[0]]], 230, y, t, { groesse: 76, ab, in: 0.4 });
        pfeil(c, 390, y, 480, y, t, { ab: ab + 0.4, in: 0.15 });
        teile(c, n, 730, y, t, { groesse: 76, ab: ab + 0.55, in: 0.55 });
    });
}
function shkole(c, t) {
    tafel(c);
    schulhaus(c, 290, 300, t, 0.2);
    teile(c, [['Мы']], 760, 130, t, { groesse: 90, ab: 0.8, in: 0.3 });
    teile(c, [['в', GELB], [' школ'], ['е', GELB], ['!']], 760, 260, t, { groesse: 90, ab: 1.2, in: 0.9 });
    bild(c, 'junge', 700, 420, 160, t, { ab: 1.9, in: 0.5 }); bild(c, 'maedchen', 830, 420, 160, t, { ab: 2.4, in: 0.5 });
}
function fehler(c, t) {
    tafel(c);
    bild(c, 'katze', 260, 300, 340, t, { ab: 0.2, in: 0.9 });
    teile(c, [['Кот']], 720, 130, t, { groesse: 80, ab: 0.8, in: 0.3 });
    teile(c, [['в школ'], ['а', ROT]], 720, 270, t, { groesse: 90, ab: 1.3, in: 0.9 });
    M(c, '?!', 720, 420, t, { groesse: 120, ab: 2.4, in: 0.4, farbe: ROT });
}
function richtig(c, t) {
    tafel(c);
    M(c, 'Где?', 512, 80, t, { groesse: 76, ab: 0.2, in: 0.4, farbe: GELB });
    teile(c, [['в школ'], ['а', ROT]], 512, 215, 99, { groesse: 90 });
    durch(c, 340, 690, 215, t, 0.6);
    teile(c, [['в школ'], ['е', GELB], ['!']], 512, 400, t, { groesse: 150, ab: 1.2, in: 1.2 });
    unter(c, 330, 700, 490, t, { ab: 2.5 });
}
function rabota(c, t) {
    tafel(c);
    frau(c, 200, 260, 300, t, 0.2);
    zug(c, t, 0.7, BLAU, [[[320, 215], [450, 215], [450, 305], [320, 305], [320, 215]], [[385, 305], [385, 340]], [[290, 340], [480, 340]], [[305, 340], [305, 430]], [[465, 340], [465, 430]]], 0.8);
    teile(c, [['на', GELB], [' работ'], ['е', GELB]], 745, 140, t, { groesse: 80, ab: 1.0, in: 0.8 });
    ['на уроке', 'на улице', 'на почте'].forEach((s, i) => teile(c, [[s.slice(0, -1)], [s.slice(-1), GELB]], 745, 270 + i * 95, t, { groesse: 56, ab: 1.8 + i * 0.35, in: 0.4 }));
}
function moskva(c, t) {
    tafel(c);
    // Kremlturm
    zug(c, t, 0.2, ROT, [[[180, 500], [180, 290], [320, 290], [320, 500], [180, 500]], [[198, 290], [198, 215], [302, 215], [302, 290]], [[198, 215], [250, 90], [302, 215]]], 1.0, 7);
    kreis(c, 250, 252, 25, t, { farbe: GELB, ab: 1.2, in: 0.3 });
    bild(c, 'stern', 250, 66, 60, t, { ab: 1.4, in: 0.4, farbe: ROT });
    teile(c, [['Москв'], ['а', ROT]], 700, 130, t, { groesse: 80, ab: 0.6, in: 0.6 });
    pfeil(c, 700, 180, 700, 215, t, { ab: 1.3, in: 0.2 });
    teile(c, [['в', GELB], [' Москв'], ['е', GELB]], 700, 280, t, { groesse: 96, ab: 1.5, in: 0.8 });
    teile(c, [['в Росси'], ['и', GELB]], 700, 440, t, { groesse: 66, ab: 2.3, in: 0.7 });
}
function sumka(c, t) {
    tafel(c);
    tasche(c, 280, 300, t, 0.2);
    bild(c, 'hund', 280, 205, 190, t, { ab: 1.1, in: 0.7 });
    M(c, 'Ой!', 730, 140, t, { groesse: 100, ab: 0.6, in: 0.4, farbe: ROT });
    teile(c, [['в', GELB], [' сумк'], ['е', GELB]], 730, 300, t, { groesse: 100, ab: 1.5, in: 0.9 });
    teile(c, [['собака!']], 730, 440, t, { groesse: 80, ab: 2.3, in: 0.7 });
}
function tetradi(c, t) {
    tafel(c);
    teile(c, [['Где', GELB], [' тетради?']], 512, 100, t, { groesse: 90, ab: 0.3, in: 1.0 });
    [0, 1, 2].forEach(i => { const x = 180 + i * 130; zug(c, t, 1.0 + i * 0.25, BLAU, [[[x, 200], [x + 95, 215], [x + 80, 345], [x - 15, 330], [x, 200]], [[x + 14, 235], [x + 70, 244]]], 0.4); });
    M(c, '?', 800, 275, t, { groesse: 160, ab: 1.6, in: 0.3, farbe: GELB });
    teile(c, [['тетрад'], ['ь', ROT], ['  →  в тетрад'], ['и', GELB]], 512, 450, t, { groesse: 66, ab: 1.8, in: 1.2 });
}
function doma(c, t) {
    tafel(c);
    bild(c, 'haus', 260, 270, 390, t, { ab: 0.2, in: 0.9 });
    ['z', 'z', 'Z'].forEach((s, i) => M(c, s, 395 + i * 45, 135 - i * 35, t, { groesse: 40 + i * 14, ab: 2.4 + i * 0.2, in: 0.2, farbe: BLAU }));
    teile(c, [['до́ма', GELB]], 740, 180, t, { groesse: 120, ab: 1.0, in: 0.7 });
    teile(c, [['в до́м'], ['е', GELB]], 740, 380, t, { groesse: 80, ab: 1.8, in: 0.9 });
    M(c, '≠', 740, 280, t, { groesse: 70, ab: 1.7, in: 0.2 });
}

function titel(c, t) {
    tafel(c);
    M(c, '10-й урок', 512, 110, t, { groesse: 54, ab: 0.2, in: 0.5, farbe: GELB });
    M(c, 'Где?', 512, 250, t, { groesse: 130, ab: 0.6, in: 0.7 });
    teile(c, [['в', GELB], [' школ'], ['е', GELB], [',  '], ['на', GELB], [' стол'], ['е', GELB]], 512, 410, t, { groesse: 72, ab: 1.4, in: 1.5 });
}
function schluss(c, t) { tafel(c); M(c, 'Молодцы!', 512, 250, 99, { groesse: 120, farbe: GRUEN }); bild(c, 'stern', 512, 410, 140, t, { ab: 0.1, in: 0.5 }); }

export default {
    id: 'gde', plakat: { szene: 'nastole', t: 3 }, titel, schluss,
    szenen: { vopros, nastole, vstole, regel, endung, shkole, fehler, richtig, rabota, moskva, sumka, tetradi, doma },
};
