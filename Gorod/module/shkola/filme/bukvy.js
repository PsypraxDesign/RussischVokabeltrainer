// 5. Stunde „Буквы и звуки“: Buchstaben, die täuschen, Selbst-/Mitlaute, erstes Lesen, unbetontes о.
import { tafel, schreibe, strich, kreis, pfeil, unter, bild, da, bogen, WEISS, GELB, ROT, BLAU, GRUEN, FONT } from './kreide.js';

// Wort aus verschiedenfarbigen Teilen, nacheinander geschrieben
function teile(c, stuecke, x, y, t, { groesse = 60, ab = 0, in: dauer = 1, aus = 'center' } = {}) {
    c.save(); c.font = `700 ${groesse}px ${FONT}`; const br = stuecke.map(([s]) => c.measureText(s).width); c.restore();
    const ganz = br.reduce((a, b) => a + b, 0), lang = stuecke.reduce((a, [s]) => a + s.length, 0);
    let x0 = aus === 'center' ? x - ganz / 2 : x, z = ab;
    stuecke.forEach(([s, farbe], i) => { const d = dauer * s.length / lang; schreibe(c, s, x0, y, t, { groesse, farbe: farbe || WEISS, ab: z, in: d }); x0 += br[i]; z += d; });
    return ganz;
}
const M = (c, s, x, y, t, o = {}) => schreibe(c, s, x, y, t, { aus: 'center', ...o });
const stern = (c, x, y, g, t, ab) => bild(c, 'stern', x, y, g, t, { ab, in: 0.5 });

// ---------- Die Täuscher: eine Tabelle, die Spalte für Spalte wächst ----------
const SPALTEN = [['В', 'B', 'w', 'вот', 'в'], ['Н', 'H', 'n', 'нос', 'н'], ['Р', 'P', 'r', 'рот', 'р'], ['С', 'C', 'ß', 'сок', 'с'], ['У', 'Y', 'u', 'тут', 'у'], ['Х', 'X', 'ch', 'ухо', 'х']];
function spalte(c, i, t) {
    const [gross, latein, laut, wort, k] = SPALTEN[i], x = 92 + i * 168;
    M(c, gross, x, 168, t, { groesse: 120, ab: 0.3, in: 0.5, farbe: GELB });
    teile(c, [['≠ ', ROT], [latein]], x, 280, t, { groesse: 62, ab: 0.9, in: 0.5 });
    M(c, '[' + laut + ']', x, 380, t, { groesse: 54, ab: 1.7, in: 0.5, farbe: GRUEN });
    const n = wort.indexOf(k);
    teile(c, [[wort.slice(0, n)], [k, GELB], [wort.slice(n + 1)]].filter(s => s[0]), x, 485, t, { groesse: 52, ab: 2.3, in: 0.6 });
}
function tabelle(c, t, fertig, neu) {
    tafel(c);
    M(c, 'Осторожно!', 512, 58, 99, { groesse: 46, farbe: ROT });
    for (let i = 1; i <= Math.min(5, neu); i++) strich(c, [[8 + i * 168, 105], [8 + i * 168, 530]], 99, { breite: 2 });
    for (let i = 0; i < fertig; i++) spalte(c, i, 99);
    for (let i = fertig; i < neu; i++) spalte(c, i, t);
}

// ---------- Die Bilder ----------
function hallo(c, t) {
    tafel(c);
    M(c, 'Буквы и звуки', 512, 100, t, { groesse: 82, ab: 0.3, in: 1.1 });
    unter(c, 260, 765, 158, t, { ab: 1.4 });
    ['А', 'К', 'М', 'О', 'Т', 'В', 'Н', 'Р', 'С', 'У', 'Х'].forEach((b, i) => M(c, b, 92 + i * 84, 265, t, { groesse: 68, ab: 1.5 + i * 0.08, in: 0.15, farbe: i < 5 ? GRUEN : GELB }));
    bild(c, 'junge', 380, 420, 190, t, { ab: 1.4, in: 0.9 });
    bild(c, 'maedchen', 640, 420, 190, t, { ab: 1.9, in: 0.9 });
}
function freunde(c, t) {
    tafel(c);
    M(c, 'Друзья', 512, 70, t, { groesse: 60, ab: 0.3, in: 0.5, farbe: GRUEN });
    ['А', 'К', 'М', 'О', 'Т'].forEach((b, i) => {
        const x = 152 + i * 180;
        M(c, b, x, 222, t, { groesse: 140, ab: 0.5 + i * 0.3, in: 0.3 });
        M(c, '=', x, 335, t, { groesse: 46, ab: 1.9 + i * 0.1, in: 0.1, farbe: GELB });
        M(c, ['A', 'K', 'M', 'O', 'T'][i], x, 430, t, { groesse: 90, ab: 2 + i * 0.15, in: 0.2, farbe: GRUEN });
    });
}
const we = (c, t) => tabelle(c, t, 0, 1);
function ha(c, t) {       // Mischas Irrtum: Н = H?
    tabelle(c, t, 1, 1);
    M(c, 'Н', 260, 168, t, { groesse: 120, ab: 0.3, in: 0.5, farbe: GELB });
    M(c, 'H ?', 260, 285, t, { groesse: 66, ab: 1.0, in: 0.5, farbe: ROT });
    bild(c, 'junge', 620, 310, 230, t, { ab: 1.4, in: 0.9 });
    M(c, '«ха»?', 800, 190, t, { groesse: 62, ab: 2.2, in: 0.6, farbe: ROT });
}
const en = (c, t) => tabelle(c, t, 1, 2);
const er = (c, t) => tabelle(c, t, 2, 4);
const ux = (c, t) => tabelle(c, t, 4, 6);

function vokale(c, t, x0, y, abst, groesse, ab) { ['А', 'О', 'У', 'Э', 'Ы', 'И'].forEach((b, i) => M(c, b, x0 + i * abst, y, t, { groesse, ab: ab + i * 0.2, in: 0.2, farbe: GELB })); }
function glasnye(c, t) {
    tafel(c);
    M(c, 'гласные', 512, 70, t, { groesse: 68, ab: 0.3, in: 0.7 });
    unter(c, 390, 636, 112, t, { ab: 1.0 });
    vokale(c, t, 137, 235, 150, 130, 0.8);
    M(c, '6 звуков · 10 букв', 512, 355, t, { groesse: 48, ab: 1.9, in: 0.7 });
    M(c, 'и ещё:  Я  Ё  Ю  Е', 512, 465, t, { groesse: 62, ab: 2.2, in: 0.8, farbe: BLAU });
}
function soglasnye(c, t) {
    tafel(c);
    strich(c, [[512, 40], [512, 525]], 99, { breite: 4 });
    M(c, 'гласные', 256, 80, 99, { groesse: 56, farbe: GELB });
    ['А', 'О', 'У', 'Э', 'Ы', 'И'].forEach((b, i) => M(c, b, 136 + (i % 3) * 120, 215 + Math.floor(i / 3) * 135, 99, { groesse: 92, farbe: GELB }));
    M(c, 'согласные', 768, 80, t, { groesse: 56, ab: 0.3, in: 0.8, farbe: BLAU });
    ['М', 'Н', 'К', 'Т'].forEach((b, i) => M(c, b, 690 + (i % 2) * 156, 215 + Math.floor(i / 2) * 135, t, { groesse: 110, ab: 1.1 + i * 0.3, in: 0.3, farbe: BLAU }));
    M(c, '… 21', 768, 490, t, { groesse: 50, ab: 2.4, in: 0.4 });
}
function mama(c, t) {
    tafel(c);
    M(c, 'ма', 190, 170, t, { groesse: 130, ab: 0.3, in: 0.4 });
    M(c, 'ма', 440, 170, t, { groesse: 130, ab: 1.0, in: 0.4 });
    strich(c, bogen(190, 250, 90, 34, Math.PI, 0, 20), t, { farbe: GELB, ab: 0.7, in: 0.3 });
    strich(c, bogen(440, 250, 90, 34, Math.PI, 0, 20), t, { farbe: GELB, ab: 1.4, in: 0.3 });
    pfeil(c, 315, 320, 315, 370, t, { ab: 1.8, in: 0.3 });
    teile(c, [['ма́', GELB], ['ма']], 315, 450, t, { groesse: 130, ab: 2.1, in: 0.7 });
    bild(c, 'maedchen', 770, 270, 340, t, { ab: 1.0, in: 1.4 });
}
function schule(c, t) {
    tafel(c);
    ['ш', 'к', 'о', 'л', 'а'].forEach((b, i) => {
        const x = 88 + i * 130;
        strich(c, [[x - 52, 80], [x + 52, 80], [x + 52, 200], [x - 52, 200]], t, { breite: 3, zu: true, ab: 0.3 + i * 0.3, in: 0.2 });
        M(c, b, x, 140, t, { groesse: 86, ab: 0.45 + i * 0.3, in: 0.15, farbe: i === 0 ? GELB : WEISS });
    });
    M(c, '[sch]', 88, 255, t, { groesse: 40, ab: 0.8, in: 0.3, farbe: GRUEN });
    pfeil(c, 348, 250, 348, 320, t, { ab: 1.9, in: 0.3 });
    teile(c, [['шк'], ['о́', GELB], ['ла']], 348, 420, t, { groesse: 140, ab: 2.1, in: 0.8 });
    bild(c, 'haus', 840, 290, 260, t, { ab: 1.4, in: 1.2 });
}
function okno(c, t) {
    tafel(c);
    bild(c, 'fenster', 170, 250, 260, t, { ab: 0.3, in: 0.8 });
    M(c, 'пишем', 640, 78, t, { groesse: 40, ab: 0.5, in: 0.4, farbe: GELB });
    teile(c, [['о', ROT], ['кно́']], 640, 170, t, { groesse: 120, ab: 0.8, in: 0.8 });
    pfeil(c, 640, 245, 640, 305, t, { ab: 1.7, in: 0.3 });
    M(c, 'говорим', 640, 345, t, { groesse: 40, ab: 1.9, in: 0.4, farbe: GELB });
    teile(c, [['['], ['а', ROT], ['кно́]']], 640, 440, t, { groesse: 120, ab: 2.2, in: 0.8 });
}
function sobaka(c, t) {
    tafel(c);
    bild(c, 'hund', 220, 270, 330, t, { ab: 0.3, in: 1.2 });
    teile(c, [['с'], ['о', ROT], ['ба́ка']], 685, 170, t, { groesse: 110, ab: 0.8, in: 0.8 });
    teile(c, [['[с'], ['а', ROT], ['ба́ка] ?']], 685, 350, t, { groesse: 100, ab: 1.9, in: 1.0 });
}
function molodcy(c, t) {
    tafel(c);
    M(c, 'пишем:', 215, 130, 99, { groesse: 46, farbe: GELB });
    teile(c, [['с'], ['о', ROT], ['ба́ка']], 620, 130, 99, { groesse: 90 });
    M(c, 'говорим:', 215, 250, 99, { groesse: 46, farbe: GELB });
    teile(c, [['[с'], ['а', ROT], ['ба́ка]']], 620, 250, 99, { groesse: 90 });
    M(c, 'Молодцы!', 512, 420, t, { groesse: 120, ab: 0.5, in: 1.2, farbe: GRUEN });
    stern(c, 130, 420, 130, t, 1.7); stern(c, 894, 420, 130, t, 2.2);
}

function titel(c, t) {
    tafel(c);
    M(c, '1-й урок', 512, 110, t, { groesse: 54, ab: 0.2, in: 0.5, farbe: GELB });
    M(c, 'Буквы и звуки', 512, 260, t, { groesse: 100, ab: 0.6, in: 1.2 });
    unter(c, 210, 814, 335, t, { ab: 1.8 });
    M(c, 'А Б В', 512, 440, t, { groesse: 80, ab: 2.0, in: 0.8, farbe: BLAU });
}
function schluss(c, t) { tafel(c); M(c, 'Молодцы!', 512, 260, 99, { groesse: 120, farbe: GRUEN }); stern(c, 512, 420, 140, t, 0.1); }

export default {
    id: 'bukvy', plakat: { szene: 'hallo', t: 3 }, titel, schluss,
    szenen: { hallo, freunde, we, ha, en, er, ux, glasnye, soglasnye, mama, schule, okno, sobaka, molodcy },
};
