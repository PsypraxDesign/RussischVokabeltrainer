// Урок 2: Сложение – plus rechnen mit Äpfeln.
import { tafel, schreibe, strich, kreis, pfeil, unter, bild, FONT, WEISS, GELB, ROT, BLAU, GRUEN } from './kreide.js';

// Zeile aus farbigen Teilen [text, farbe], nacheinander geschrieben; x = Mitte
function zeile(c, teile, x, y, t, { g = 54, ab = 0, in: dauer = null } = {}) {
    c.font = `700 ${g}px ${FONT}`;
    const breit = teile.map(([s]) => c.measureText(s).width), ganz = teile.reduce((n, [s]) => n + s.length, 0);
    const d = dauer ?? Math.min(1.8, 0.2 + ganz * 0.06);
    let xx = x - breit.reduce((a, b) => a + b, 0) / 2, a = ab;
    teile.forEach(([s, farbe], i) => { const teil = d * s.length / ganz; schreibe(c, s, xx, y, t, { groesse: g, farbe: farbe || WEISS, ab: a, in: teil }); xx += breit[i]; a += teil; });
}
const aepfel = (c, xs, y, g, t, ab = 0) => xs.forEach((x, i) => bild(c, 'apfel', x, y, g, t, { ab: ab + i * 0.15, in: 0.45 }));
// Rechnung: Zeichen an festen Plätzen, damit die Gruppen darüber passen
function zeichen(c, s, x, t, ab, farbe = WEISS, y = 370, g = 130) { zeile(c, [[s, farbe]], x, y, t, { g, ab, in: 0.3 }); }

// ---------- 2 + 3 ----------
const LINKS = [130, 250], RECHTS = [455, 565, 675];
function aufgabe(c, t, ab) {
    aepfel(c, LINKS, 165, 110, t, ab); aepfel(c, RECHTS, 165, 110, t, ab + 0.5);
    zeichen(c, '2', 190, t, ab + 0.3); zeichen(c, '+', 377, t, ab + 0.9, GELB); zeichen(c, '3', 565, t, ab + 1.1); zeichen(c, '=', 750, t, ab + 1.6, BLAU);
}
// ---------- 4 + 4 ----------
const VIER = [85, 175, 265, 355], VIER2 = [670, 760, 850, 940];
function vierVier(c, t, ab = 0) { aepfel(c, VIER, 170, 84, t, ab); aepfel(c, VIER2, 170, 84, t, ab + 0.7); zeile(c, [['+', GELB]], 512, 170, t, { g: 110, ab: ab + 0.6, in: 0.2 }); }
// ---------- Anja ----------
function anja(c, t, ab = 0) { bild(c, 'maedchen', 130, 240, 250, t, { ab, in: 0.8 }); zeile(c, [['Аня', BLAU]], 130, 405, t, { g: 52, ab: ab + 0.5, in: 0.3 }); }
const dreiAepfel = (c, t, ab) => aepfel(c, [290, 400, 510], 220, 105, t, ab);
function zweiMehr(c, t, ab) { zeile(c, [['+', GELB]], 610, 220, t, { g: 100, ab, in: 0.2 }); aepfel(c, [715, 825], 220, 105, t, ab + 0.3); }

export default {
    id: 'slozhenie',
    plakat: { szene: 'frage1', t: 9 },
    szenen: {
        start(c, t) {
            tafel(c);
            zeile(c, [['Сложение', GELB]], 512, 130, t, { g: 110, ab: 0.3, in: 0.9 });
            strich(c, [[512, 240], [512, 460]], t, { breite: 26, farbe: WEISS, ab: 1.4, in: 0.4 });
            strich(c, [[402, 350], [622, 350]], t, { breite: 26, farbe: WEISS, ab: 1.8, in: 0.4 });
        },
        zeichen(c, t) {
            tafel(c);
            zeile(c, [['+', GELB]], 280, 190, t, { g: 240, ab: 0.3, in: 0.5 });
            zeile(c, [['плюс', GELB]], 280, 400, t, { g: 90, ab: 0.9, in: 0.5 });
            zeile(c, [['=', BLAU]], 744, 190, t, { g: 240, ab: 1.7, in: 0.5 });
            zeile(c, [['равно́', BLAU]], 744, 400, t, { g: 90, ab: 2.3, in: 0.6 });
        },
        frage1(c, t) {
            tafel(c);
            aufgabe(c, t, 0.3);
            zeichen(c, '?', 885, t, 2.3, ROT);
            zeile(c, [['Сколько будет?', GELB]], 512, 488, t, { g: 52, ab: 2.0, in: 0.7 });
        },
        antwort1(c, t) {
            tafel(c);
            aufgabe(c, 99, 0);
            zeichen(c, '5', 885, t, 0.5, GRUEN);
            zeile(c, [['два плюс три – '], ['пять', GRUEN]], 512, 488, t, { g: 60, ab: 1.1, in: 1.3 });
        },
        lob(c, t) {
            tafel(c);
            aufgabe(c, 99, 0); zeichen(c, '5', 885, 99, 0, GRUEN);
            zeile(c, [['✓', GRUEN]], 940, 120, t, { g: 130, ab: 0.4, in: 0.4 });
            zeile(c, [['Молодец!', GELB]], 512, 488, t, { g: 68, ab: 1.0, in: 0.8 });
        },
        frage2(c, t) {
            tafel(c);
            vierVier(c, t, 0.3);
            zeile(c, [['4 + 4 = '], ['?', ROT]], 512, 380, t, { g: 150, ab: 1.8, in: 1.1 });
        },
        falsch(c, t) {
            tafel(c);
            vierVier(c, 99);
            zeile(c, [['4 + 4 = '], ['7 ?', ROT]], 512, 380, t, { g: 150, ab: 0.3, in: 1.2 });
        },
        nachzaehlen(c, t) {
            tafel(c);
            zeile(c, [['Давай посчитаем!', GELB]], 512, 75, t, { g: 64, ab: 0.3, in: 0.8 });
            for (let i = 0; i < 8; i++) {
                const x = 92 + i * 120;
                bild(c, 'apfel', x, 245, 108, t, { ab: 0.3 + i * 0.08, in: 0.4 });
                zeile(c, [[String(i + 1), i === 7 ? GRUEN : BLAU]], x, 370, t, { g: 68, ab: 1.2 + i * 0.2, in: 0.15 });
            }
        },
        acht(c, t) {
            tafel(c);
            for (let i = 0; i < 8; i++) { const x = 92 + i * 120; bild(c, 'apfel', x, 140, 108, 99); zeile(c, [[String(i + 1), BLAU]], x, 240, 99, { g: 52 }); }
            zeile(c, [['4 + 4 = '], ['8', GRUEN]], 512, 360, t, { g: 100, ab: 0.4, in: 1.0 });
            zeile(c, [['восемь', GRUEN]], 512, 470, t, { g: 72, ab: 1.6, in: 0.7 });
        },
        anja(c, t) {
            tafel(c);
            anja(c, t, 0.3); dreiAepfel(c, t, 1.0);
            zeile(c, [['у Ан'], ['и', GELB], [' три яблока']], 560, 440, t, { g: 68, ab: 1.6, in: 1.2 });
        },
        mama(c, t) {
            tafel(c);
            anja(c, 99); dreiAepfel(c, 99, 0); zweiMehr(c, t, 0.4);
            pfeil(c, 900, 110, 800, 150, t, { farbe: GELB, ab: 1.4 });
            zeile(c, [['мама', GELB]], 910, 75, t, { g: 48, ab: 1.3, in: 0.4 });
            zeile(c, [['ещё два яблока']], 600, 440, t, { g: 68, ab: 1.8, in: 1.0 });
        },
        wieviel(c, t) {
            tafel(c);
            anja(c, 99); dreiAepfel(c, 99, 0); zweiMehr(c, 99, 0);
            zeile(c, [['3 + 2 = '], ['?', ROT]], 560, 360, t, { g: 96, ab: 0.3, in: 1.0 });
            zeile(c, [['Сколько яблок?', GELB]], 600, 480, t, { g: 58, ab: 1.5, in: 0.9 });
        },
        fuenf(c, t) {
            tafel(c);
            anja(c, 99); dreiAepfel(c, 99, 0); zweiMehr(c, 99, 0);
            zeile(c, [['3 + 2 = '], ['5', GRUEN]], 560, 360, t, { g: 96, ab: 0.3, in: 0.9 });
            zeile(c, [['пять яблок', GRUEN]], 600, 480, t, { g: 68, ab: 1.4, in: 0.8 });
        },
        ende(c, t) {
            tafel(c);
            zeile(c, [['Отлично!', GELB]], 512, 110, t, { g: 100, ab: 0.3, in: 0.7 });
            zeile(c, [['2 + 3 = 5']], 270, 265, t, { g: 72, ab: 1.0, in: 0.5 });
            zeile(c, [['4 + 4 = 8']], 754, 265, t, { g: 72, ab: 1.5, in: 0.5 });
            zeile(c, [['3 + 2 = 5']], 512, 365, t, { g: 72, ab: 2.0, in: 0.5 });
            for (let i = 0; i < 5; i++) bild(c, 'stern', 312 + i * 100, 462, 80, t, { ab: 2.3 + i * 0.12, in: 0.3 });
        },
    },
};
