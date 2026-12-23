// 9. Stunde „Я читаю, ты читаешь“: чита́ть (-ю, -ешь …) und говори́ть (-ю, -ишь …). Die Tabelle wächst Zeile für Zeile.
import { tafel, schreibe, strich, kreis, pfeil, unter, bild, da, bogen, WEISS, GELB, ROT, BLAU, GRUEN, FONT } from './kreide.js';

function teile(c, stuecke, x, y, t, { groesse = 60, ab = 0, in: dauer = 1, aus = 'center' } = {}) {
    c.save(); c.font = `700 ${groesse}px ${FONT}`; const br = stuecke.map(([s]) => c.measureText(s).width); c.restore();
    const lang = stuecke.reduce((a, [s]) => a + s.length, 0);
    let x0 = aus === 'center' ? x - br.reduce((a, b) => a + b, 0) / 2 : x, z = ab;
    stuecke.forEach(([s, farbe], i) => { const d = dauer * s.length / lang; schreibe(c, s, x0, y, t, { groesse, farbe: farbe || WEISS, ab: z, in: d }); x0 += br[i]; z += d; });
}
const M = (c, s, x, y, t, o = {}) => schreibe(c, s, x, y, t, { aus: 'center', ...o });

const WER = ['я', 'ты', 'он', 'мы', 'вы', 'они'];
const LES = [['чита', 'ю'], ['чита', 'ешь'], ['чита', 'ет'], ['чита', 'ем'], ['чита', 'ете'], ['чита', 'ют']];
const SPR = [['говор', 'ю'], ['говор', 'ишь'], ['говор', 'ит'], ['говор', 'им'], ['говор', 'ите'], ['говор', 'ят']];
const zy = (i) => 135 + i * 74;
function zeile(c, x, i, formen, t, ab) {
    schreibe(c, WER[i], x, zy(i), t, { groesse: 52, ab, in: 0.3, aus: 'right' });
    teile(c, [[formen[i][0]], [formen[i][1], GELB]], x + 26, zy(i), t, { groesse: 52, ab: ab + 0.3, in: 0.6, aus: 'left' });
}
const kopf = (c, x, s, t, ab = 0) => { M(c, s, x, 48, t, { groesse: 46, ab, in: 0.4, farbe: GELB }); unter(c, x - 115, x + 115, 82, t, { ab: ab + 0.4, in: 0.3 }); };
// Linke Tabelle: die ersten `fertig` Zeilen stehen, die Zeilen aus `neu` werden geschrieben
function lesen(c, t, fertig, neu = []) {
    tafel(c);
    kopf(c, 250, 'читать', 99);
    for (let i = 0; i < fertig; i++) zeile(c, 130, i, LES, 99, 0);
    neu.forEach((i, k) => zeile(c, 130, i, LES, t, 0.3 + k * 0.8));
    strich(c, [[512, 30], [512, 525]], 99, { breite: 3 });
}
const leser = (c, was, x, y, g, t, ab) => { bild(c, was, x, y, g, t, { ab, in: 0.8 }); bild(c, 'buch', x, y + g * 0.14, g * 0.45, t, { ab: ab + 0.8, in: 0.4 }); };
function frage(c, t, ab, y = 150) { teile(c, [['Что ты '], ['дела', GELB], ['ешь', ROT], ['?']], 766, y, t, { groesse: 56, ab, in: 1.2 }); }

function ya(c, t) {
    lesen(c, t, 0, [0]);
    M(c, 'Что я делаю?', 766, 120, t, { groesse: 56, ab: 0.3, in: 0.8 });
    leser(c, 'maedchen', 766, 360, 270, t, 1.2);
}
function vopros(c, t) { lesen(c, t, 1); frage(c, t, 0.3, 140); bild(c, 'junge', 766, 345, 270, t, { ab: 1.6, in: 0.8 }); M(c, '?', 920, 300, t, { groesse: 130, ab: 2.4, in: 0.3, farbe: GELB }); }
function tozhe(c, t) { lesen(c, t, 1); M(c, 'Я тоже читаю!', 766, 120, t, { groesse: 56, ab: 0.3, in: 1.0 }); leser(c, 'junge', 766, 360, 270, t, 1.3); }
function komiks(c, t) {
    lesen(c, t, 1, [1]);
    leser(c, 'junge', 766, 230, 250, t, 0.3);
    M(c, 'комикс', 766, 450, t, { groesse: 70, ab: 1.6, in: 0.7, farbe: BLAU });
    unter(c, 660, 872, 495, t, { ab: 2.4, in: 0.3 });
}
function on(c, t) {
    lesen(c, t, 2, [2]);
    leser(c, 'junge', 660, 240, 220, t, 0.8); leser(c, 'maedchen', 880, 240, 220, t, 1.6);
    M(c, 'он', 660, 420, t, { groesse: 64, ab: 1.6, in: 0.3, farbe: BLAU }); M(c, 'она', 880, 420, t, { groesse: 64, ab: 2.4, in: 0.4, farbe: ROT });
}
function my(c, t) {
    lesen(c, t, 3, [3]);
    bild(c, 'buch', 766, 190, 210, t, { ab: 0.3, in: 0.7 });
    teile(c, [['книг'], ['а', ROT]], 766, 350, t, { groesse: 68, ab: 1.0, in: 0.5 });
    pfeil(c, 766, 390, 766, 425, t, { ab: 1.6, in: 0.2 });
    teile(c, [['читаем книг'], ['у', GELB]], 766, 470, t, { groesse: 58, ab: 1.9, in: 1.0 });
}
function vy(c, t) {
    lesen(c, t, 4, [4]);
    leser(c, 'maedchen', 660, 230, 200, t, 0.5); leser(c, 'junge', 880, 230, 200, t, 1.0);
    M(c, 'очень хорошо!', 766, 420, t, { groesse: 62, ab: 1.7, in: 1.0, farbe: GRUEN });
}
function fehler(c, t) {
    lesen(c, t, 5);
    schreibe(c, 'они', 130, zy(5), t, { groesse: 52, ab: 0.3, in: 0.3, aus: 'right' });
    teile(c, [['чита'], ['ет', ROT], [' ?']], 156, zy(5), t, { groesse: 52, ab: 0.7, in: 0.9, aus: 'left' });
    bild(c, 'junge', 766, 250, 280, t, { ab: 0.6, in: 0.8 });
    M(c, '?!', 920, 190, t, { groesse: 100, ab: 2.2, in: 0.4, farbe: ROT });
}
function oni(c, t) {
    lesen(c, t, 5, [5]);
    M(c, 'так же:', 766, 130, t, { groesse: 44, ab: 1.2, in: 0.3, farbe: GELB });
    ['делать', 'думать', 'знать'].forEach((s, i) => M(c, s, 766, 230 + i * 100, t, { groesse: 62, ab: 1.5 + i * 0.45, in: 0.45 }));
}
function govor(c, t, fertig, neu) {
    lesen(c, t, 6);
    kopf(c, 725, 'говорить', fertig ? 99 : t, 0.1);
    for (let i = 0; i < fertig; i++) zeile(c, 628, i, SPR, 99, 0);
    neu.forEach((i, k) => zeile(c, 628, i, SPR, t, 0.6 + k * 0.7));
}
const govor1 = (c, t) => govor(c, t, 0, [0, 1]);
const govor2 = (c, t) => govor(c, t, 2, [2, 3, 4]);
const govor3 = (c, t) => govor(c, t, 5, [5]);
function petya(c, t) {
    tafel(c);
    teile(c, [['Петя, что ты '], ['дела', GELB], ['ешь', ROT], ['?']], 512, 110, t, { groesse: 68, ab: 0.3, in: 1.5 });
    bild(c, 'junge', 512, 350, 330, t, { ab: 1.7, in: 1.0 });
}
function dumayu(c, t) {
    tafel(c);
    bild(c, 'junge', 210, 380, 280, t, { ab: 0.2, in: 0.7 });
    [[310, 250, 14], [355, 215, 22]].forEach(([x, y, r], i) => kreis(c, x, y, r, t, { ab: 0.7 + i * 0.2, in: 0.2 }));
    strich(c, bogen(650, 165, 295, 115, 0, Math.PI * 2, 60).map(([x, y], i) => { const w = 1 + 0.06 * Math.abs(Math.sin(i * Math.PI / 6)); return [650 + (x - 650) * w, 165 + (y - 165) * w]; }), t, { ab: 1.0, in: 0.7 });
    teile(c, [['Я дума'], ['ю', GELB], ['!']], 650, 165, t, { groesse: 90, ab: 1.6, in: 0.8 });
    teile(c, [['я дума'], ['ю', GELB], [',  ты дума'], ['ешь', GELB]], 660, 420, t, { groesse: 50, ab: 2.2, in: 0.8 });
}

function titel(c, t) {
    tafel(c);
    M(c, '9-й урок', 512, 110, t, { groesse: 54, ab: 0.2, in: 0.5, farbe: GELB });
    teile(c, [['Я чита'], ['ю', GELB], [',']], 512, 250, t, { groesse: 96, ab: 0.6, in: 0.8 });
    teile(c, [['ты чита'], ['ешь', GELB]], 512, 370, t, { groesse: 96, ab: 1.5, in: 0.9 });
    bild(c, 'buch', 512, 480, 100, t, { ab: 2.4, in: 0.5 });
}
function schluss(c, t) { tafel(c); M(c, 'Молодцы!', 512, 250, 99, { groesse: 120, farbe: GRUEN }); bild(c, 'stern', 512, 410, 140, t, { ab: 0.1, in: 0.5 }); }

export default {
    id: 'glagol', plakat: { szene: 'oni', t: 3 }, titel, schluss,
    szenen: { ya, vopros, tozhe, komiks, on, my, vy, fehler, oni, govor1, govor2, govor3, petya, dumayu },
};
