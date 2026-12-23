// Урок 1: Счёт от одного до десяти – Zahlen 1–10 und Zählen von Dingen.
import { tafel, schreibe, strich, kreis, unter, bild, FONT, WEISS, GELB, ROT, BLAU, GRUEN } from './kreide.js';

// Zeile aus farbigen Teilen [text, farbe], nacheinander geschrieben; x = Mitte
function zeile(c, teile, x, y, t, { g = 54, ab = 0, in: dauer = null } = {}) {
    c.font = `700 ${g}px ${FONT}`;
    const breit = teile.map(([s]) => c.measureText(s).width), ganz = teile.reduce((n, [s]) => n + s.length, 0);
    const d = dauer ?? Math.min(1.8, 0.2 + ganz * 0.06);
    let xx = x - breit.reduce((a, b) => a + b, 0) / 2, a = ab;
    teile.forEach(([s, farbe], i) => { const teil = d * s.length / ganz; schreibe(c, s, xx, y, t, { groesse: g, farbe: farbe || WEISS, ab: a, in: teil }); xx += breit[i]; a += teil; });
}
const WORTE = ['один', 'два', 'три', 'четыре', 'пять', 'шесть', 'семь', 'восемь', 'девять', 'десять'];
const kopf = (c, t, ab = 0.3) => { zeile(c, [['Счёт от 1 до 10', GELB]], 512, 52, t, { g: 46, ab }); unter(c, 355, 670, 86, t, { ab: ab + 1.1 }); };
// Zahl (groß) mit Wort darunter, Reihe 0 (1–5) oder 1 (6–10)
function zahl(c, n, t, ab) {
    const i = (n - 1) % 5, x = 112 + i * 200, y = n > 5 ? 355 : 170;
    zeile(c, [[String(n), GELB]], x, y, t, { g: 108, ab, in: 0.18 });
    zeile(c, [[WORTE[n - 1]]], x, y + 80, t, { g: 42, ab: ab + 0.15, in: 0.3 });
}
const baelle = (c, n, y, g, t, ab = 0, abstand = 175) => { for (let i = 0; i < n; i++) bild(c, 'ball', 512 + (i - (n - 1) / 2) * abstand, y, g, t, { ab: ab + i * 0.25, in: 0.5 }); };
const aepfel = (c, t, ab = 0) => { for (let i = 0; i < 6; i++) bild(c, 'apfel', 137 + i * 150, 190, 130, t, { ab: ab + i * 0.2, in: 0.5 }); };
const nummern = (c, n, y, t, ab, abstand) => { for (let i = 0; i < n; i++) zeile(c, [[String(i + 1), BLAU]], 512 + (i - (n - 1) / 2) * abstand, y, t, { g: 46, ab: ab + i * 0.2, in: 0.15 }); };

// ---------- Zusammenfassung 1 / 2–4 / 5+ ----------
function regelZeile(c, i, t, ab) {
    const y = [125, 265, 405][i];
    const [zif, n, teile] = [['1', 1, [['один мяч']]], ['2, 3, 4', 2, [['два мяч'], ['а́', GELB]]], ['5 … 10', 5, [['пять мяч'], ['е́й', ROT]]]][i];
    zeile(c, [[zif, BLAU]], 130, y, t, { g: 60, ab, in: 0.3 });
    for (let k = 0; k < n; k++) bild(c, 'ball', 270 + k * 62, y, 66, t, { ab: ab + 0.2 + k * 0.08, in: 0.35 });
    zeile(c, teile, 800, y, t, { g: 66, ab: ab + 0.45, in: 0.6 });
}

export default {
    id: 'schyot',
    plakat: { szene: 'sechs', t: 9 },
    szenen: {
        start(c, t) {
            tafel(c);
            zeile(c, [['Здравствуйте, дети!']], 512, 115, t, { g: 58, ab: 0.3 });
            zeile(c, [['Счёт', GELB]], 512, 255, t, { g: 120, ab: 1.6, in: 0.7 });
            ['1', '2', '3', '…', '10'].forEach((z, i) => zeile(c, [[z, [WEISS, BLAU, GRUEN, WEISS, ROT][i]]], 312 + i * 100, 410, t, { g: 72, ab: 2.3 + i * 0.12, in: 0.15 }));
        },
        eins(c, t) {
            tafel(c); kopf(c, 99);
            for (let n = 1; n <= 5; n++) zahl(c, n, t, 0.4 + (n - 1) * 0.5);
        },
        sechs(c, t) {
            tafel(c); kopf(c, 99);
            for (let n = 1; n <= 5; n++) zahl(c, n, 99, 0);
            for (let n = 6; n <= 10; n++) zahl(c, n, t, 0.3 + (n - 6) * 0.5);
        },
        ball1(c, t) {
            tafel(c);
            baelle(c, 1, 190, 210, t, 0.3);
            zeile(c, [['1', GELB]], 250, 190, t, { g: 130, ab: 1.0, in: 0.3 });
            zeile(c, [['один мяч']], 512, 400, t, { g: 92, ab: 1.5, in: 0.9 });
        },
        ball2(c, t) {
            tafel(c);
            baelle(c, 2, 190, 170, t, 0.3, 230);
            zeile(c, [['2', GELB]], 170, 190, t, { g: 130, ab: 0.9, in: 0.3 });
            zeile(c, [['два мяч'], ['а́', GELB]], 512, 400, t, { g: 92, ab: 1.3, in: 1.0 });
            unter(c, 640, 690, 460, t, { ab: 2.5 });
        },
        ball34(c, t) {
            tafel(c);
            baelle(c, 3, 125, 110, t, 0.3, 160); baelle(c, 4, 345, 110, t, 1.3, 160);
            zeile(c, [['три мяч'], ['а́', GELB]], 512, 230, t, { g: 68, ab: 0.9, in: 0.7 });
            zeile(c, [['четыре мяч'], ['а́', GELB]], 512, 462, t, { g: 68, ab: 2.0, in: 0.9 });
        },
        frage(c, t) {
            tafel(c);
            baelle(c, 5, 170, 140, t, 0.3);
            zeile(c, [['Сколько здесь мячей?']], 512, 345, t, { g: 70, ab: 1.6, in: 1.0 });
            zeile(c, [['?', GELB]], 512, 450, t, { g: 100, ab: 2.7, in: 0.2 });
        },
        irrtum(c, t) {
            tafel(c);
            baelle(c, 5, 170, 140, 99); nummern(c, 5, 270, t, 0.3, 175);
            zeile(c, [['пять мяча́']], 512, 380, t, { g: 84, ab: 1.4, in: 0.9 });
            zeile(c, [['?', ROT]], 770, 380, t, { g: 100, ab: 2.5, in: 0.2 });
        },
        richtig(c, t) {
            tafel(c);
            baelle(c, 5, 170, 140, 99); nummern(c, 5, 270, 99, 0, 175);
            zeile(c, [['пять мяча́']], 512, 370, 99, { g: 70 });
            strich(c, [[320, 374], [710, 362]], t, { farbe: ROT, breite: 8, ab: 0.4, in: 0.4 });
            zeile(c, [['пять мяч'], ['е́й', ROT]], 512, 465, t, { g: 88, ab: 1.1, in: 1.0 });
            unter(c, 620, 700, 522, t, { ab: 2.4, farbe: ROT });
        },
        verstanden(c, t) {
            tafel(c);
            baelle(c, 5, 170, 140, 99); nummern(c, 5, 270, 99, 0, 175);
            zeile(c, [['пять мяч'], ['е́й', ROT]], 512, 400, 99, { g: 96 });
            zeile(c, [['✓', GRUEN]], 830, 400, t, { g: 130, ab: 0.6, in: 0.4 });
        },
        regel(c, t) {
            tafel(c);
            regelZeile(c, 0, t, 0.3); regelZeile(c, 1, t, 1.1); regelZeile(c, 2, t, 1.9);
            strich(c, [[60, 195], [964, 195]], t, { breite: 3, ab: 0.9 }); strich(c, [[60, 335], [964, 335]], t, { breite: 3, ab: 1.7 });
        },
        apfelfrage(c, t) {
            tafel(c);
            aepfel(c, t, 0.3);
            zeile(c, [['Сколько здесь яблок?']], 512, 390, t, { g: 70, ab: 1.8, in: 1.0 });
        },
        apfel(c, t) {
            tafel(c);
            aepfel(c, 99);
            nummern(c, 6, 300, t, 0.3, 150);
            zeile(c, [['шесть яблок']], 512, 430, t, { g: 92, ab: 1.6, in: 1.0 });
            unter(c, 535, 745, 492, t, { ab: 2.7 });
        },
        ende(c, t) {
            tafel(c);
            zeile(c, [['Молодцы!', GELB]], 512, 110, t, { g: 100, ab: 0.3, in: 0.7 });
            for (let n = 1; n <= 10; n++) { const x = 71 + (n - 1) * 98; zeile(c, [[String(n)]], x, 275, t, { g: 64, ab: 0.9 + n * 0.14, in: 0.12 }); bild(c, 'stern', x, 370, 70, t, { ab: 1.0 + n * 0.14, in: 0.4 }); }
            zeile(c, [['до десяти́', BLAU]], 512, 470, t, { g: 60, ab: 2.5, in: 0.5 });
            kreis(c, 71 + 9 * 98, 275, 48, t, { farbe: ROT, ab: 2.5, in: 0.4 });
        },
    },
};
