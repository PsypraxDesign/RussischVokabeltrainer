// Урок 4: Который час? – Uhr an der Tafel; die Zeiger drehen sich von der alten zur neuen Zeit.
import { tafel, schreibe, strich, kreis, pfeil, unter, bild, da, FONT, WEISS, GELB, ROT, BLAU, GRUEN } from './kreide.js';

// Zeile aus farbigen Teilen [text, farbe], nacheinander geschrieben; x = Mitte
function zeile(c, teile, x, y, t, { g = 54, ab = 0, in: dauer = null } = {}) {
    c.font = `700 ${g}px ${FONT}`;
    const breit = teile.map(([s]) => c.measureText(s).width), ganz = teile.reduce((n, [s]) => n + s.length, 0);
    const d = dauer ?? Math.min(1.8, 0.2 + ganz * 0.06);
    let xx = x - breit.reduce((a, b) => a + b, 0) / 2, a = ab;
    teile.forEach(([s, farbe], i) => { const teil = d * s.length / ganz; schreibe(c, s, xx, y, t, { groesse: g, farbe: farbe || WEISS, ab: a, in: teil }); xx += breit[i]; a += teil; });
}
const X = 270, Y = 285, R = 205;
function blatt(c, t, ab = 0) {                      // Zifferblatt mit Zahlen und Minutenstrichen
    kreis(c, X, Y, R, t, { ab, in: 0.7, breite: 7 });
    for (let i = 1; i <= 12; i++) { const w = i * Math.PI / 6; schreibe(c, String(i), X + Math.sin(w) * R * 0.78, Y - Math.cos(w) * R * 0.78, t, { groesse: 40, ab: ab + 0.4 + i * 0.05, in: 0.1, aus: 'center' }); }
    for (let i = 0; i < 60; i++) { const w = i * Math.PI / 30, a = i % 5 ? 0.95 : 0.91; strich(c, [[X + Math.sin(w) * R * a, Y - Math.cos(w) * R * a], [X + Math.sin(w) * R * 0.98, Y - Math.cos(w) * R * 0.98]], t, { ab: ab + 0.5, in: 0.2, breite: i % 5 ? 2 : 4 }); }
}
// Zeiger: Winkel in Bogenmaß; Stundenzeiger kurz und gelb, Minutenzeiger lang und blau
function zeiger(c, w, l, breite, farbe, t, ab = 0) {
    const x = X + Math.sin(w) * l, y = Y - Math.cos(w) * l;
    pfeil(c, X, Y, x, y, t, { farbe, breite, kopf: breite * 2.6, ab, in: 0.3 });
}
// Uhr auf h:m; dreht in ~1 s von der Zeit „von“ (Stunden als Dezimalzahl) dorthin
function uhrzeit(c, t, von, bis, ab = 0.3, stil = 99) {
    const h = von + (bis - von) * da(t, ab, 1.0);
    zeiger(c, h / 12 * Math.PI * 2, R * 0.46, 12, GELB, stil);
    zeiger(c, (h % 1) * Math.PI * 2, R * 0.66, 7, BLAU, stil);
    c.save(); c.fillStyle = WEISS; c.beginPath(); c.arc(X, Y, 10, 0, 7); c.fill(); c.restore();
}
// Uhr links, Uhrzeit groß rechts
function stunde(c, t, von, bis, ziffer, teile) {
    tafel(c); blatt(c, 99);
    uhrzeit(c, t, von, bis);
    zeile(c, [[ziffer, BLAU]], 745, 175, t, { g: 120, ab: 1.0, in: 0.5 });
    zeile(c, teile, 745, 355, t, { g: 82, ab: 1.6, in: 1.0 });
}

export default {
    id: 'vremya',
    plakat: { szene: 'zwei', t: 9 },
    szenen: {
        start(c, t) {
            tafel(c);
            blatt(c, t, 0.3);
            if (t > 1.5) uhrzeit(c, t, 3, 3, 0, t - 1.5);
            zeile(c, [['Который', GELB]], 745, 215, t, { g: 86, ab: 1.1, in: 0.6 });
            zeile(c, [['час?', GELB]], 745, 325, t, { g: 86, ab: 1.8, in: 0.5 });
        },
        zeiger(c, t) {
            tafel(c); blatt(c, 99); uhrzeit(c, t, 3, 1 + 1 / 3, 0.3);
            zeile(c, [['часы', GELB]], 760, 100, t, { g: 90, ab: 0.4, in: 0.5 });
            zeile(c, [['часовая', GELB]], 800, 240, t, { g: 52, ab: 1.4, in: 0.4 });
            zeile(c, [['стрелка', GELB]], 800, 300, t, { g: 52, ab: 1.8, in: 0.4 });
            zeile(c, [['минутная', BLAU]], 800, 400, t, { g: 52, ab: 2.2, in: 0.4 });
            zeile(c, [['стрелка', BLAU]], 800, 460, t, { g: 52, ab: 2.6, in: 0.4 });
            // Hinweislinien von den Wörtern zu den Zeigerspitzen
            pfeil(c, 690, 255, 346, 213, t, { farbe: GELB, breite: 3, ab: 1.9, in: 0.4 });
            pfeil(c, 685, 425, 402, 358, t, { farbe: BLAU, breite: 3, ab: 2.6, in: 0.4 });
        },
        eins(c, t) { stunde(c, t, 1 + 1 / 3, 1, '1:00', [['час']]); },
        zwei(c, t) { stunde(c, t, 1, 2, '2:00', [['2 час'], ['а́', GELB]]); },
        drei(c, t) {
            tafel(c); blatt(c, 99);
            uhrzeit(c, t, t < 1.9 ? 2 : 3, t < 1.9 ? 3 : 4, t < 1.9 ? 0.3 : 1.9);
            zeile(c, [['три час'], ['а́', GELB]], 745, 200, t, { g: 84, ab: 0.6, in: 0.9 });
            zeile(c, [['четыре час'], ['а́', GELB]], 745, 360, t, { g: 74, ab: 2.0, in: 0.9 });
        },
        frage(c, t) {
            tafel(c); blatt(c, 99); uhrzeit(c, t, 4, 5);
            zeile(c, [['Миша,', BLAU]], 745, 175, t, { g: 76, ab: 0.4, in: 0.4 });
            zeile(c, [['который час?']], 745, 305, t, { g: 72, ab: 1.0, in: 0.9 });
            zeile(c, [['?', GELB]], 745, 440, t, { g: 110, ab: 2.3, in: 0.2 });
        },
        irrtum(c, t) {
            stunde(c, t, 5, 5, '5:00', [['пять часа́']]);
            zeile(c, [['?', ROT]], 745, 465, t, { g: 100, ab: 2.7, in: 0.2 });
        },
        richtig(c, t) {
            tafel(c); blatt(c, 99); uhrzeit(c, 99, 5, 5);
            zeile(c, [['5:00', BLAU]], 745, 140, 99, { g: 100 });
            zeile(c, [['пять часа́']], 745, 280, 99, { g: 68 });
            strich(c, [[570, 286], [920, 274]], t, { farbe: ROT, breite: 8, ab: 0.4, in: 0.4 });
            zeile(c, [['пять час'], ['о́в', ROT]], 745, 405, t, { g: 84, ab: 1.1, in: 1.0 });
            unter(c, 830, 930, 460, t, { ab: 2.4, farbe: ROT });
        },
        sieben(c, t) { stunde(c, t, 5, 7, '7:00', [['семь час'], ['о́в', ROT]]); },
        acht(c, t) {
            tafel(c); blatt(c, 99); uhrzeit(c, t, 7, 8);
            zeile(c, [['8:00', BLAU]], 745, 130, t, { g: 100, ab: 0.8, in: 0.4 });
            zeile(c, [['в ', GELB], ['восемь часов']], 745, 270, t, { g: 62, ab: 1.3, in: 0.9 });
            bild(c, 'buch', 745, 400, 150, t, { ab: 2.0, in: 0.6 });
            zeile(c, [['урок', GELB]], 745, 505, t, { g: 50, ab: 2.6, in: 0.3 });
        },
        mittag(c, t) {
            tafel(c); blatt(c, 99); uhrzeit(c, t, 8, 12);
            zeile(c, [['12:00', BLAU]], 745, 130, t, { g: 100, ab: 0.9, in: 0.4 });
            zeile(c, [['в ', GELB], ['двенадцать']], 745, 270, t, { g: 68, ab: 1.4, in: 0.8 });
            bild(c, 'tisch', 745, 410, 190, t, { ab: 1.9, in: 0.5 }); bild(c, 'apfel', 710, 350, 70, t, { ab: 2.3, in: 0.3 });
            zeile(c, [['обед', GELB]], 745, 505, t, { g: 50, ab: 2.6, in: 0.3 });
        },
        regel(c, t) {
            tafel(c);
            [['1', [['час']]], ['2, 3, 4', [['час'], ['а́', GELB]]], ['5 … 12', [['час'], ['о́в', ROT]]]].forEach(([z, teile], i) => {
                const y = 120 + i * 145, ab = 0.3 + i * 0.8;
                zeile(c, [[z, BLAU]], 300, y, t, { g: 84, ab, in: 0.3 });
                pfeil(c, 450, y, 540, y, t, { ab: ab + 0.3, in: 0.2 });
                zeile(c, teile, 720, y, t, { g: 100, ab: ab + 0.45, in: 0.35 });
                if (i < 2) strich(c, [[90, y + 72], [934, y + 72]], t, { breite: 3, ab: ab + 0.5 });
            });
        },
        halb(c, t) {
            tafel(c); blatt(c, 99);
            strich(c, [[X, Y], ...Array.from({ length: 19 }, (_, i) => { const w = i * Math.PI / 18; return [X + Math.sin(w) * R * 0.66, Y - Math.cos(w) * R * 0.66]; })], t, { zu: true, fuell: BLAU, farbe: BLAU, breite: 2, ab: 1.3, in: 0.7 });
            uhrzeit(c, t, 12, 12.5);
            zeile(c, [['12:30', BLAU]], 745, 140, t, { g: 100, ab: 0.9, in: 0.4 });
            zeile(c, [['половина', GELB]], 745, 300, t, { g: 80, ab: 1.5, in: 0.7 });
            zeile(c, [['перв'], ['ого', ROT]], 745, 405, t, { g: 80, ab: 2.3, in: 0.6 });
        },
        ende(c, t) {
            tafel(c); blatt(c, 99); uhrzeit(c, 99, 12.5, 12.5);
            zeile(c, [['12 : 30', BLAU]], 745, 150, t, { g: 110, ab: 0.3, in: 0.7 });
            zeile(c, [['двенадцать']], 745, 300, t, { g: 74, ab: 1.1, in: 0.8 });
            zeile(c, [['тридцать']], 745, 400, t, { g: 74, ab: 1.9, in: 0.7 });
        },
    },
};
