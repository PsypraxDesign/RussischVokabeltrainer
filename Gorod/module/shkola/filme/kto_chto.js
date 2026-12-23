// 6. Stunde „Кто это? Что это?“: это + Nominativ, ohne „ist“, Belebtes (кто) und Unbelebtes (что).
import { tafel, schreibe, strich, kreis, pfeil, unter, bild, da, bogen, WEISS, GELB, ROT, BLAU, GRUEN, FONT } from './kreide.js';

function teile(c, stuecke, x, y, t, { groesse = 60, ab = 0, in: dauer = 1 } = {}) {
    c.save(); c.font = `700 ${groesse}px ${FONT}`; const br = stuecke.map(([s]) => c.measureText(s).width); c.restore();
    const lang = stuecke.reduce((a, [s]) => a + s.length, 0);
    let x0 = x - br.reduce((a, b) => a + b, 0) / 2, z = ab;
    stuecke.forEach(([s, farbe], i) => { const d = dauer * s.length / lang; schreibe(c, s, x0, y, t, { groesse, farbe: farbe || WEISS, ab: z, in: d }); x0 += br[i]; z += d; });
}
const M = (c, s, x, y, t, o = {}) => schreibe(c, s, x, y, t, { aus: 'center', ...o });
const durch = (c, x1, x2, y, t, ab) => strich(c, [[x1, y + 4], [x2, y - 6]], t, { farbe: ROT, breite: 9, ab, in: 0.3 });
const linien = (c, t, liste, o = {}) => liste.forEach((p, i) => strich(c, p, t, { ...o, ab: (o.ab || 0) + i * 0.12, in: 0.25 }));
function stuhl(c, x, y, g, t, ab) {
    linien(c, t, [[[-.25, -.48], [-.25, .46]], [[-.25, -.48], [-.1, -.48], [-.1, .04]], [[-.25, .06], [.3, .06]], [[.3, .06], [.3, .46]]].map(p => p.map(([a, b]) => [x + a * g, y + b * g])), { farbe: GELB, breite: 8, ab });
}
// Der Direktor: Kopf, Brille, Schnurrbart, Anzug mit Schlips
function direktor(c, x, y, g, t, ab) {
    const P = (p) => p.map(([a, b]) => [x + a * g, y + b * g]), s = (p, f, z, br = 6) => strich(c, P(p), t, { farbe: f, breite: br, ab: ab + z, in: 0.25 });
    s(bogen(0, -.28, .17, .19), WEISS, 0);
    s(bogen(-.07, -.31, .05, .045), BLAU, .2, 4); s(bogen(.07, -.31, .05, .045), BLAU, .3, 4); s([[-.02, -.31], [.02, -.31]], BLAU, .4, 4);
    s([[-.09, -.2], [0, -.23], [.09, -.2]], GELB, .45, 7);
    s([[-.12, -.1], [-.32, -.02], [-.34, .46], [.34, .46], [.32, -.02], [.12, -.1]], WEISS, .55);
    s([[-.12, -.1], [0, .08], [.12, -.1]], WEISS, .75, 4);
    s([[0, -.08], [-.05, .22], [0, .3], [.05, .22], [0, -.08]], ROT, .85, 6);
}

function chto(c, t) {
    tafel(c);
    teile(c, [['Что', GELB], [' это?']], 512, 100, t, { groesse: 100, ab: 0.3, in: 1.0 });
    bild(c, 'apfel', 470, 345, 300, t, { ab: 1.3, in: 1.0 });
    M(c, '?', 720, 320, t, { groesse: 160, ab: 2.3, in: 0.4, farbe: GELB });
}
function yabloko(c, t) {
    tafel(c);
    bild(c, 'apfel', 512, 210, 320, t, { ab: 0.3, in: 0.9 });
    M(c, 'Это яблоко.', 512, 460, t, { groesse: 100, ab: 1.3, in: 1.3 });
}
function ist(c, t) {
    tafel(c);
    M(c, 'по-немецки:', 512, 70, t, { groesse: 36, ab: 0.2, in: 0.3, farbe: GELB });
    M(c, 'Das ist ein Apfel.', 512, 150, t, { groesse: 70, ab: 0.4, in: 0.8 });
    c.save(); c.font = `700 70px ${FONT}`; const x0 = 512 - c.measureText('Das ist ein Apfel.').width / 2, a = x0 + c.measureText('Das ').width, b = x0 + c.measureText('Das ist ein').width; c.restore();
    durch(c, a, b, 152, t, 1.3);
    M(c, 'по-русски:', 512, 270, t, { groesse: 36, ab: 1.6, in: 0.3, farbe: GELB });
    teile(c, [['Это ', GELB], ['яблоко.', ROT]], 512, 380, t, { groesse: 100, ab: 1.9, in: 1.0 });
}
function stol(c, t) {
    tafel(c);
    bild(c, 'tisch', 270, 230, 320, t, { ab: 0.3, in: 0.7 });
    stuhl(c, 760, 230, 300, t, 1.1);
    strich(c, [[512, 80], [512, 500]], t, { breite: 3, ab: 0.2, in: 0.3 });
    M(c, 'Это стол.', 265, 450, t, { groesse: 72, ab: 0.9, in: 0.8 });
    M(c, 'А это стул.', 765, 450, t, { groesse: 72, ab: 1.9, in: 0.9 });
}
function ktoeto(c, t) {
    tafel(c);
    teile(c, [['А '], ['кто', GELB], [' это?']], 512, 100, t, { groesse: 100, ab: 0.3, in: 1.0 });
    strich(c, [[362, 195], [662, 195], [662, 505], [362, 505]], t, { zu: true, ab: 1.3, in: 0.8 });
    M(c, '?', 512, 355, t, { groesse: 200, ab: 2.1, in: 0.5, farbe: GELB });
}
function koshka(c, t) {
    tafel(c);
    bild(c, 'katze', 512, 210, 370, t, { ab: 0.3, in: 1.2 });
    M(c, 'Это кошка!', 512, 470, t, { groesse: 96, ab: 1.6, in: 1.2 });
}
function spalten(c, t) {
    tafel(c);
    strich(c, [[512, 40], [512, 525]], t, { breite: 5, ab: 0.1, in: 0.3 });
    M(c, 'Кто?', 256, 90, t, { groesse: 90, ab: 0.3, in: 0.4, farbe: GELB });
    bild(c, 'junge', 145, 270, 200, t, { ab: 0.6, in: 0.6 });
    bild(c, 'katze', 372, 270, 200, t, { ab: 1.0, in: 0.6 });
    M(c, 'Что?', 768, 90, t, { groesse: 90, ab: 1.5, in: 0.4, farbe: BLAU });
    bild(c, 'apfel', 657, 270, 180, t, { ab: 1.8, in: 0.5 });
    bild(c, 'tisch', 880, 270, 190, t, { ab: 2.1, in: 0.5 });
    M(c, 'люди, животные', 256, 450, t, { groesse: 46, ab: 2.3, in: 0.6 });
    M(c, 'вещи', 768, 450, t, { groesse: 46, ab: 2.6, in: 0.3 });
}
function mama(c, t) {
    tafel(c);
    teile(c, [['Кто', GELB], [' это?']], 370, 90, t, { groesse: 80, ab: 0.3, in: 0.6 });
    bild(c, 'maedchen', 800, 260, 370, t, { ab: 0.8, in: 1.2 });
    M(c, 'Это моя', 370, 270, t, { groesse: 90, ab: 1.3, in: 0.7 });
    M(c, 'мама.', 370, 400, t, { groesse: 110, ab: 2.0, in: 0.7, farbe: ROT });
}
function hund(c, t) {
    tafel(c);
    bild(c, 'hund', 512, 225, 370, t, { ab: 0.3, in: 1.2 });
    teile(c, [['Это кошка'], ['?', GELB]], 512, 465, t, { groesse: 96, ab: 1.6, in: 1.1 });
}
function net(c, t) {
    tafel(c);
    bild(c, 'hund', 210, 265, 320, t, { ab: 0.2, in: 0.8 });
    teile(c, [['Нет, это '], ['не', ROT], [' кошка.']], 690, 150, t, { groesse: 62, ab: 0.7, in: 1.0 });
    bild(c, 'katze', 690, 265, 120, t, { ab: 1.6, in: 0.4 });
    durch(c, 615, 765, 265, t, 2.0);
    teile(c, [['Это '], ['собака', GELB], ['!']], 690, 420, t, { groesse: 80, ab: 2.2, in: 0.8 });
}
function direktorBild(c, t) {
    tafel(c);
    direktor(c, 260, 290, 430, t, 0.3);
    teile(c, [['А '], ['что', ROT], [' это?']], 710, 140, t, { groesse: 84, ab: 1.1, in: 0.8 });
    teile(c, [['Это '], ['директор', GELB], ['!']], 710, 330, t, { groesse: 74, ab: 2.0, in: 1.0 });
}
function kto(c, t) {
    tafel(c);
    direktor(c, 260, 290, 430, 99, 0.3);
    M(c, 'что?', 710, 130, 99, { groesse: 84, farbe: ROT });
    durch(c, 615, 805, 130, t, 0.4);
    teile(c, [['Кто', GELB], [' это?']], 710, 300, t, { groesse: 110, ab: 0.9, in: 1.0 });
    M(c, 'директор ≠ стол', 710, 450, t, { groesse: 52, ab: 2.0, in: 0.8 });
}
function klass(c, t) {
    tafel(c);
    teile(c, [['А это '], ['наш класс', GELB], ['!']], 512, 90, t, { groesse: 80, ab: 0.3, in: 1.3 });
    ['junge', 'maedchen', 'junge', 'maedchen'].forEach((w, i) => { bild(c, w, 152 + i * 240, 300, 220, t, { ab: 0.8 + i * 0.35, in: 0.6 }); bild(c, 'tisch', 152 + i * 240, 440, 170, t, { ab: 2.0 + i * 0.15, in: 0.4 }); });
}

function titel(c, t) {
    tafel(c);
    M(c, '6-й урок', 512, 110, t, { groesse: 54, ab: 0.2, in: 0.5, farbe: GELB });
    M(c, 'Кто это? Что это?', 512, 260, t, { groesse: 96, ab: 0.6, in: 1.3 });
    bild(c, 'katze', 390, 420, 170, t, { ab: 1.6, in: 0.6 }); bild(c, 'apfel', 640, 420, 150, t, { ab: 2.1, in: 0.6 });
}
function schluss(c, t) { tafel(c); M(c, 'Молодцы!', 512, 250, 99, { groesse: 120, farbe: GRUEN }); bild(c, 'stern', 512, 410, 140, t, { ab: 0.1, in: 0.5 }); }

export default {
    id: 'kto_chto', plakat: { szene: 'koshka', t: 3 }, titel, schluss,
    szenen: { chto, yabloko, ist, stol, ktoeto, koshka, spalten, mama, hund, net, direktor: direktorBild, kto, klass },
};
