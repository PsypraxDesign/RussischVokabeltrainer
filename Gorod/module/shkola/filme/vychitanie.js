// Урок 3: Вычитание – minus rechnen mit Äpfeln und Kreisen.
import { tafel, schreibe, strich, kreis, pfeil, unter, bild, FONT, WEISS, GELB, ROT, BLAU, GRUEN } from './kreide.js';

// Zeile aus farbigen Teilen [text, farbe], nacheinander geschrieben; x = Mitte
function zeile(c, teile, x, y, t, { g = 54, ab = 0, in: dauer = null } = {}) {
    c.font = `700 ${g}px ${FONT}`;
    const breit = teile.map(([s]) => c.measureText(s).width), ganz = teile.reduce((n, [s]) => n + s.length, 0);
    const d = dauer ?? Math.min(1.8, 0.2 + ganz * 0.06);
    let xx = x - breit.reduce((a, b) => a + b, 0) / 2, a = ab;
    teile.forEach(([s, farbe], i) => { const teil = d * s.length / ganz; schreibe(c, s, xx, y, t, { groesse: g, farbe: farbe || WEISS, ab: a, in: teil }); xx += breit[i]; a += teil; });
}
const durch = (c, x, y, r, t, ab) => { strich(c, [[x - r, y - r], [x + r, y + r]], t, { farbe: ROT, breite: 9, ab, in: 0.2 }); strich(c, [[x + r, y - r], [x - r, y + r]], t, { farbe: ROT, breite: 9, ab: ab + 0.2, in: 0.2 }); };

// ---------- 7 Äpfel auf dem Tisch ----------
const AX = (i) => 137 + i * 125, AY = 180;
function tisch(c, t, ab = 0) {
    for (let i = 0; i < 7; i++) bild(c, 'apfel', AX(i), AY, 104, t, { ab: ab + i * 0.12, in: 0.4 });
    strich(c, [[55, 240], [969, 240]], t, { farbe: GELB, breite: 10, ab: ab + 0.9, in: 0.5 });
    [[110, 80], [914, 944]].forEach(([a, b]) => strich(c, [[a, 244], [b, 320]], t, { farbe: GELB, breite: 8, ab: ab + 1.4, in: 0.3 }));
}
function weg(c, t, ab) { durch(c, AX(5), AY, 42, t, ab); durch(c, AX(6), AY, 42, t, ab + 0.45); }
function petja(c, t, ab) { bild(c, 'junge', 878, 385, 150, t, { ab, in: 0.7 }); zeile(c, [['Петя', BLAU]], 878, 485, t, { g: 44, ab: ab + 0.4, in: 0.3 }); }
const rechnung = (c, t, ergebnis, farbe, ab = 0, y = 370) => zeile(c, [['7 − 2 = '], [ergebnis, farbe]], 440, y, t, { g: 100, ab, in: 0.9 });

// ---------- 10 Kreise ----------
const KX = (i) => 120 + (i % 5) * 196, KY = (i) => i < 5 ? 100 : 228;
const kreise = (c, t, ab = 0) => { for (let i = 0; i < 10; i++) kreis(c, KX(i), KY(i), 46, t, { farbe: BLAU, ab: ab + i * 0.1, in: 0.25, breite: 7 }); };
const vierWeg = (c, t, ab) => { for (let i = 6; i < 10; i++) durch(c, KX(i), KY(i), 40, t, ab + (i - 6) * 0.3); };
const zahlen6 = (c, t, ab) => { for (let i = 0; i < 6; i++) zeile(c, [[String(i + 1)]], KX(i), KY(i) + 2, t, { g: 48, ab: ab + i * 0.25, in: 0.15 }); };

export default {
    id: 'vychitanie',
    plakat: { szene: 'tisch', t: 9 },
    szenen: {
        start(c, t) {
            tafel(c);
            zeile(c, [['Вычитание', GELB]], 512, 150, t, { g: 110, ab: 0.3, in: 1.0 });
            strich(c, [[372, 355], [652, 355]], t, { breite: 30, ab: 1.6, in: 0.5 });
        },
        zeichen(c, t) {
            tafel(c);
            zeile(c, [['−', GELB]], 250, 180, t, { g: 280, ab: 0.3, in: 0.4 });
            zeile(c, [['минус', GELB]], 250, 390, t, { g: 90, ab: 0.8, in: 0.6 });
            [590, 700, 810].forEach((x, i) => bild(c, 'apfel', x, 260, 100, t, { ab: 1.2 + i * 0.15, in: 0.4 }));
            durch(c, 810, 260, 46, t, 2.0);
            pfeil(c, 835, 200, 950, 100, t, { farbe: ROT, ab: 2.4, in: 0.4 });
        },
        tisch(c, t) {
            tafel(c);
            tisch(c, t, 0.3);
            zeile(c, [['на стол'], ['е́', GELB], [' семь яблок']], 512, 440, t, { g: 72, ab: 1.6, in: 1.3 });
        },
        nimmt(c, t) {
            tafel(c);
            tisch(c, 99); petja(c, t, 0.3); weg(c, t, 1.3);
            zeile(c, [['берёт два яблока', ROT]], 420, 420, t, { g: 72, ab: 1.6, in: 1.2 });
        },
        rest(c, t) {
            tafel(c);
            tisch(c, 99); weg(c, 99, 0); petja(c, 99, 0);
            rechnung(c, t, '?', ROT, 0.3, 385);
            zeile(c, [['Сколько осталось?', GELB]], 420, 490, t, { g: 56, ab: 1.4, in: 1.0 });
        },
        anja(c, t) {
            tafel(c);
            tisch(c, 99); weg(c, 99, 0); petja(c, 99, 0);
            for (let i = 0; i < 5; i++) zeile(c, [[String(i + 1), BLAU]], AX(i), 85, t, { g: 48, ab: 0.3 + i * 0.25, in: 0.15 });
            rechnung(c, t, '5', GRUEN, 1.6, 385);
            zeile(c, [['осталось пять яблок', GRUEN]], 420, 490, t, { g: 56, ab: 2.0, in: 0.9 });
        },
        satz(c, t) {
            tafel(c);
            zeile(c, [['7 − 2 = '], ['5', GRUEN]], 512, 180, t, { g: 180, ab: 0.3, in: 1.0 });
            zeile(c, [['семь '], ['минус', GELB], [' два – '], ['пять', GRUEN]], 512, 380, t, { g: 76, ab: 1.4, in: 1.4 });
            zeile(c, [['✓', GRUEN]], 900, 180, t, { g: 140, ab: 2.6, in: 0.3 });
        },
        frage2(c, t) {
            tafel(c);
            kreise(c, t, 0.3);
            zeile(c, [['10 − 4 = '], ['?', ROT]], 512, 420, t, { g: 100, ab: 1.6, in: 1.0 });
        },
        falsch(c, t) {
            tafel(c);
            kreise(c, 99);
            zeile(c, [['10 − 4 = '], ['5 ?', ROT]], 512, 420, t, { g: 100, ab: 0.3, in: 1.1 });
        },
        streichen(c, t) {
            tafel(c);
            kreise(c, 99); vierWeg(c, t, 0.4);
            zeile(c, [['10 − 4 = '], ['?', ROT]], 512, 420, t, { g: 100, ab: 1.9, in: 0.9 });
        },
        sechs(c, t) {
            tafel(c);
            kreise(c, 99); vierWeg(c, 99, 0); zahlen6(c, t, 0.3);
            zeile(c, [['10 − 4 = '], ['6', GRUEN]], 512, 390, t, { g: 100, ab: 1.7, in: 0.8 });
            zeile(c, [['шесть', GRUEN]], 512, 490, t, { g: 58, ab: 2.4, in: 0.5 });
        },
        mascha(c, t) {
            tafel(c);
            for (let i = 0; i < 9; i++) bild(c, 'stern', 112 + i * 100, 140, 90, t, { ab: 0.3 + i * 0.12, in: 0.4 });
            zeile(c, [['9 − 9 = '], ['?', ROT]], 512, 340, t, { g: 130, ab: 1.6, in: 1.1 });
        },
        null(c, t) {
            tafel(c);
            for (let i = 0; i < 9; i++) { bild(c, 'stern', 112 + i * 100, 110, 90, 99); durch(c, 112 + i * 100, 110, 36, t, 0.3 + i * 0.12); }
            zeile(c, [['9 − 9 = '], ['0', GRUEN]], 512, 290, t, { g: 130, ab: 1.4, in: 0.9 });
            zeile(c, [['ноль', GRUEN]], 512, 415, t, { g: 80, ab: 2.3, in: 0.5 });
        },
        ende(c, t) {
            tafel(c);
            zeile(c, [['Молодцы!', GELB]], 512, 110, t, { g: 100, ab: 0.3, in: 0.7 });
            zeile(c, [['7 − 2 = 5']], 270, 265, t, { g: 72, ab: 1.0, in: 0.5 });
            zeile(c, [['10 − 4 = 6']], 754, 265, t, { g: 72, ab: 1.5, in: 0.5 });
            zeile(c, [['9 − 9 = 0']], 512, 365, t, { g: 72, ab: 2.0, in: 0.5 });
            for (let i = 0; i < 5; i++) bild(c, 'stern', 312 + i * 100, 462, 80, t, { ab: 2.3 + i * 0.12, in: 0.3 });
        },
    },
};
