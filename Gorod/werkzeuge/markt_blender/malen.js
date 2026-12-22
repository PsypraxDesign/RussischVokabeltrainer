// Gemalte Bilder des Supermarkts (Canvas 2D), je Feld eine Funktion (c, w, h); bilder.js packt sie auf eine Tafel (atlas.json) und malt die Preisleiste.
// Gastronom-Look: cremefarbene und goldene Serifenschrift auf tiefem Grün, Kreidetafeln mit Holzrand, eigene Retro-Plakate.
// Nur Systemschriften (Georgia, Segoe Print) – bilder.js lädt keine Schriften nach.
const GRUEN = '#2f6b4f', GRUEN_D = '#1f4a37', CREME = '#f7ecd0', GOLD = '#e8c675';
const SERIFE = 'Georgia, "Times New Roman", serif', KREIDESCHRIFT = '"Segoe Print", "Comic Sans MS", cursive';
const FELDER = {};

// fester Zufall: die Bilder sehen bei jedem Lauf gleich aus
let saat = 7;
const zufall = () => (saat = (saat * 16807) % 2147483647) / 2147483647;

// Schrift einpassen: so groß wie möglich, höchstens px, nicht breiter als max
function schrift(c, text, px, max, gewicht = 700, familie = SERIFE) {
    do { c.font = `${gewicht} ${px}px ${familie}`; px -= 1; } while (c.measureText(text).width > max && px > 8);
    return px + 1;
}
function mitte(c, text, x, y, px, max, farbe, gewicht = 700, familie = SERIFE, schatten = false) {
    c.textAlign = 'center'; c.textBaseline = 'alphabetic';
    schrift(c, text, px, max, gewicht, familie);
    if (schatten) { c.fillStyle = 'rgba(0,0,0,.35)'; c.fillText(text, x + 2, y + 3); }
    c.fillStyle = farbe; c.fillText(text, x, y);
}
function raute(c, x, y, r, farbe) {
    c.fillStyle = farbe; c.beginPath(); c.moveTo(x, y - r); c.lineTo(x + r, y); c.lineTo(x, y + r); c.lineTo(x - r, y); c.closePath(); c.fill();
}
function zierlinie(c, x, y, halb, farbe) {
    c.fillStyle = farbe;
    c.fillRect(x - halb, y - 1.5, halb - 16, 3); c.fillRect(x + 16, y - 1.5, halb - 16, 3);
    raute(c, x, y, 7, farbe); raute(c, x - halb - 2, y, 4, farbe); raute(c, x + halb + 2, y, 4, farbe);
}
// Abteilungsschild: grüner Grund, doppelter Goldrand, Name, darunter die Zierlinie
function abteilung(c, w, h, text) {
    const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#357657'); g.addColorStop(1, GRUEN_D);
    c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.strokeStyle = GOLD; c.lineWidth = 6; c.strokeRect(7, 7, w - 14, h - 14);
    c.lineWidth = 2; c.strokeRect(17, 17, w - 34, h - 34);
    mitte(c, text, w / 2, h * 0.62, Math.round(h * 0.45), w - 60, CREME, 700, SERIFE, true);
    zierlinie(c, w / 2, h * 0.775, Math.min(w * 0.26, 150), GOLD);
}
const ABTEILUNG = { ovoshchi: 'ОВОЩИ И ФРУКТЫ', produkty: 'ПРОДУКТЫ', moloko: 'МОЛОКО', syry: 'СЫРЫ И КОЛБАСЫ', kassa: 'КАССА', khleb: 'ХЛЕБ' };
Object.entries(ABTEILUNG).forEach(([k, t]) => { FELDER[k] = (c, w, h) => abteilung(c, w, h, t); });

// Wandschrift: Grund genau wie das grüne Band, so verschmilzt das Schild mit der Wand
const WAND = { w_ovoshchi: 'СВЕЖИЕ ОВОЩИ И ФРУКТЫ', w_moloko: 'МОЛОЧНЫЕ ПРОДУКТЫ', w_syry: 'СЫРЫ · КОЛБАСЫ · ДЕЛИКАТЕСЫ', w_spasibo: 'СПАСИБО ЗА ПОКУПКУ!', w_dobro: 'ДОБРО ПОЖАЛОВАТЬ!' };
Object.entries(WAND).forEach(([k, t]) => {
    FELDER[k] = (c, w, h) => {
        c.fillStyle = GRUEN; c.fillRect(0, 0, w, h);
        mitte(c, t, w / 2, h * 0.71, Math.round(h * 0.62), w - 130, CREME, 700, SERIFE, true);
        const halb = c.measureText(t).width / 2;
        [-1, 1].forEach(s => { raute(c, w / 2 + s * (halb + 26), h / 2, 9, GOLD); raute(c, w / 2 + s * (halb + 46), h / 2, 5, GOLD); });
    };
});

// Ein- und Ausgang (die Leuchtschilder über den Türen bauen ihre Buchstaben selbst; die Felder bleiben als Reserve)
[['vkhod', 'ВХОД'], ['vykhod', 'ВЫХОД']].forEach(([k, t]) => {
    FELDER[k] = (c, w, h) => { c.fillStyle = '#1f9a4e'; c.fillRect(0, 0, w, h); mitte(c, t, w / 2, h * 0.73, 46, w - 24, '#ffffff'); };
});

// Kreideschildchen: dunkle Tafel im Holzrand, Name hell, Preis gelb
const KREIDE = { kartofel: ['КАРТОФЕЛЬ', '45 ₽/кг'], luk: ['ЛУК', '39 ₽/кг'], morkov: ['МОРКОВЬ', '49 ₽/кг'], kapusta: ['КАПУСТА', '35 ₽/кг'], yabloki: ['ЯБЛОКИ', '30 ₽/шт'], banany: ['БАНАНЫ', '25 ₽/шт'], limony: ['ЛИМОНЫ', '45 ₽/шт'], pomidory: ['ПОМИДОРЫ', '40 ₽/шт'],
    ogurtsy: ['ОГУРЦЫ', '35 ₽/шт'], perets: ['ПЕРЕЦ', '199 ₽/кг'], apelsiny: ['АПЕЛЬСИНЫ', '129 ₽/кг'], grushi: ['ГРУШИ', '159 ₽/кг'], arbuzy: ['АРБУЗЫ', '29 ₽/кг'], syr: ['СЫР', '1200 ₽/кг'], kolbasa: ['КОЛБАСА', '800 ₽/кг'], vetchina: ['ВЕТЧИНА', '1000 ₽/кг'] };
function kreide(c, w, h, name, preis) {
    c.fillStyle = '#a9743f'; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 90; i++) { c.fillStyle = i % 2 ? 'rgba(90,55,25,.35)' : 'rgba(230,190,130,.35)'; c.fillRect(zufall() * w, zufall() * h, 20 + zufall() * 50, 1.5); }
    c.strokeStyle = '#6a4220'; c.lineWidth = 2; c.strokeRect(1, 1, w - 2, h - 2);
    c.fillStyle = '#22302a'; c.fillRect(9, 9, w - 18, h - 18);
    for (let i = 0; i < 9; i++) {                               // verwischte Kreide
        const x = 20 + zufall() * (w - 40), y = 20 + zufall() * (h - 40), g = c.createRadialGradient(x, y, 2, x, y, 40);
        g.addColorStop(0, 'rgba(220,230,220,.07)'); g.addColorStop(1, 'rgba(220,230,220,0)');
        c.fillStyle = g; c.fillRect(9, 9, w - 18, h - 18);
    }
    mitte(c, name, w / 2, h * 0.45, 34, w - 34, '#f6f2e6', 700, KREIDESCHRIFT);
    mitte(c, preis, w / 2, h * 0.82, 36, w - 34, '#ffd86a', 700, KREIDESCHRIFT);
}
Object.entries(KREIDE).forEach(([k, [n, p]]) => { FELDER['k_' + k] = (c, w, h) => kreide(c, w, h, n, p); });

// ---------------------------------------------------------------- Retro-Plakate (eigene Entwürfe)
// Grund, Sonnenstrahlen, breiter Papierrand; bild() malt die Mitte, unten zwei Zeilen
function plakat(c, w, h, { grund, strahl, ober, unter, bandfarbe, schriftfarbe }, bild) {
    c.fillStyle = '#f3e8cc'; c.fillRect(0, 0, w, h);
    c.save(); c.beginPath(); c.rect(26, 26, w - 52, h - 52); c.clip();
    c.fillStyle = grund; c.fillRect(0, 0, w, h);
    c.fillStyle = strahl;
    for (let i = 0; i < 20; i++) {
        const a = i * Math.PI / 10;
        c.beginPath(); c.moveTo(w / 2, h * 0.47); c.arc(w / 2, h * 0.47, w * 1.3, a, a + Math.PI / 20); c.closePath(); c.fill();
    }
    bild(c, w, h);
    c.fillStyle = bandfarbe; c.fillRect(0, 26, w, 100); c.fillRect(0, h - 140, w, 120);
    c.fillStyle = '#f3e8cc'; c.fillRect(0, 126, w, 5); c.fillRect(0, h - 145, w, 5);
    mitte(c, ober, w / 2, 100, 62, w - 90, schriftfarbe);
    mitte(c, unter, w / 2, h - 66, 40, w - 90, schriftfarbe);
    c.restore();
    c.strokeStyle = '#3a2c1e'; c.lineWidth = 3; c.strokeRect(26, 26, w - 52, h - 52);
}
const oval = (c, x, y, rx, ry, f, dreh = 0) => { c.fillStyle = f; c.beginPath(); c.ellipse(x, y, rx, ry, dreh, 0, 7); c.fill(); };
const rund = (c, x, y, w, h, r, f) => { c.fillStyle = f; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); };

FELDER.plakat1 = (c, w, h) => plakat(c, w, h, { grund: '#6fa8c9', strahl: '#8cc0da', ober: 'ПЕЙТЕ МОЛОКО!', unter: 'КАЖДЫЙ ДЕНЬ', bandfarbe: '#b8392b', schriftfarbe: '#fbf1d6' }, () => {
    oval(c, w / 2, 495, 190, 26, 'rgba(30,60,80,.3)');
    // Flasche
    c.fillStyle = '#fdfaf0'; c.beginPath(); c.moveTo(150, 190); c.lineTo(214, 190); c.lineTo(214, 245); c.quadraticCurveTo(258, 280, 258, 325); c.lineTo(258, 480);
    c.quadraticCurveTo(258, 495, 240, 495); c.lineTo(124, 495); c.quadraticCurveTo(106, 495, 106, 480); c.lineTo(106, 325); c.quadraticCurveTo(106, 280, 150, 245); c.closePath(); c.fill();
    c.strokeStyle = '#2c4a66'; c.lineWidth = 5; c.stroke();
    rund(c, 144, 172, 76, 24, 8, '#2b5fa8');
    rund(c, 108, 350, 148, 80, 6, '#2b5fa8'); mitte(c, 'МОЛОКО', 182, 402, 34, 134, '#fbf1d6');
    rund(c, 122, 300, 16, 40, 8, 'rgba(150,190,220,.5)');
    // Glas
    c.fillStyle = 'rgba(235,248,255,.6)'; c.beginPath(); c.moveTo(280, 330); c.lineTo(390, 330); c.lineTo(374, 495); c.lineTo(296, 495); c.closePath(); c.fill(); c.strokeStyle = '#2c4a66'; c.stroke();
    c.fillStyle = '#fdfaf0'; c.beginPath(); c.moveTo(286, 362); c.lineTo(387, 362); c.lineTo(374, 490); c.lineTo(296, 490); c.closePath(); c.fill();
    oval(c, 336.5, 362, 50, 9, '#ffffff');
});
FELDER.plakat2 = (c, w, h) => plakat(c, w, h, { grund: '#e8a53a', strahl: '#f0ba55', ober: 'СВЕЖИЕ ФРУКТЫ', unter: 'ИЗ САДА — К СТОЛУ', bandfarbe: GRUEN_D, schriftfarbe: '#fbf1d6' }, () => {
    const blatt = (x, y, a) => { oval(c, x, y, 34, 14, '#3f8a3e', a); c.strokeStyle = '#2b6230'; c.lineWidth = 2; c.beginPath(); c.moveTo(x - 30 * Math.cos(a), y - 30 * Math.sin(a)); c.lineTo(x + 30 * Math.cos(a), y + 30 * Math.sin(a)); c.stroke(); };
    // Birne
    c.fillStyle = '#c9c43a'; c.beginPath(); c.moveTo(318, 210); c.bezierCurveTo(352, 210, 344, 265, 374, 295); c.bezierCurveTo(420, 345, 385, 420, 320, 418); c.bezierCurveTo(255, 420, 225, 350, 268, 298); c.bezierCurveTo(296, 265, 284, 210, 318, 210); c.fill();
    // Äpfel
    [[165, 345, 80, '#c0302a'], [262, 395, 68, '#d8492e']].forEach(([x, y, r, f]) => {
        oval(c, x - r * 0.3, y, r * 0.75, r * 0.9, f); oval(c, x + r * 0.3, y, r * 0.75, r * 0.9, f); oval(c, x - r * 0.45, y - r * 0.35, r * 0.18, r * 0.3, 'rgba(255,235,220,.55)', 0.6);
    });
    c.strokeStyle = '#5a3a1e'; c.lineWidth = 7; [[165, 278, 175, 235], [262, 338, 270, 305], [318, 212, 330, 180]].forEach(([a, b, d, e]) => { c.beginPath(); c.moveTo(a, b); c.quadraticCurveTo(a, e + 10, d, e); c.stroke(); });
    blatt(205, 248, -0.4); blatt(362, 188, -0.3);
    // Korb
    c.fillStyle = '#9a6a34'; c.beginPath(); c.moveTo(62, 410); c.lineTo(418, 410); c.lineTo(375, 495); c.lineTo(105, 495); c.closePath(); c.fill();
    c.strokeStyle = '#6c4620'; c.lineWidth = 4;
    for (let x = 80; x < 420; x += 34) { c.beginPath(); c.moveTo(x, 414); c.lineTo(x - (x - 240) * 0.14, 492); c.stroke(); }
    [436, 464].forEach(y => { c.beginPath(); c.moveTo(72, y); c.lineTo(408, y); c.stroke(); });
    rund(c, 52, 398, 376, 20, 10, '#b5844a');
});
FELDER.plakat3 = (c, w, h) => plakat(c, w, h, { grund: '#2f6b4f', strahl: '#3b7c5e', ober: 'ХОРОШИЙ СЫР', unter: 'К ЗАВТРАКУ И К УЖИНУ', bandfarbe: '#8a2c20', schriftfarbe: '#fbf1d6' }, () => {
    oval(c, w / 2, 478, 200, 30, 'rgba(0,0,0,.28)');
    oval(c, w / 2, 448, 188, 42, '#8a5a30'); oval(c, w / 2, 440, 188, 40, '#b5844a');
    const form = (punkte, f) => { c.fillStyle = f; c.beginPath(); punkte.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.closePath(); c.fill(); };
    form([[90, 330], [390, 262], [390, 372], [90, 440]], '#f0b93a');
    form([[90, 330], [296, 222], [390, 262]], '#f9d566');
    form([[90, 330], [90, 440], [112, 446], [112, 336]], '#d99a26');
    [[150, 385, 26], [235, 352, 17], [300, 345, 30], [180, 420, 12], [352, 300, 14], [262, 390, 9]].forEach(([x, y, r]) => { oval(c, x, y, r, r * 0.85, '#c98a1e'); oval(c, x + 3, y + 3, r * 0.72, r * 0.6, '#e2a52c'); });
    [[240, 268, 20, 9], [305, 262, 12, 6]].forEach(([x, y, a, b]) => oval(c, x, y, a, b, '#e2b23c', -0.2));
});

// Einkaufstüte
FELDER.tuete = (c, w, h) => {
    c.fillStyle = '#c99a62'; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 700; i++) { c.fillStyle = i % 2 ? 'rgba(120,85,45,.18)' : 'rgba(255,235,200,.18)'; c.fillRect(zufall() * w, zufall() * h, 1.5, 3 + zufall() * 6); }
    c.strokeStyle = GRUEN_D; c.lineWidth = 6; c.beginPath(); c.arc(w / 2, h / 2, 100, 0, 7); c.stroke(); c.lineWidth = 2; c.beginPath(); c.arc(w / 2, h / 2, 90, 0, 7); c.stroke();
    mitte(c, 'ГОРОД', w / 2, h * 0.54, 50, 160, GRUEN_D);
    zierlinie(c, w / 2, h * 0.61, 56, GRUEN_D);
    mitte(c, 'ГАСТРОНОМ', w / 2, h * 0.72, 22, 140, GRUEN_D);
};

// Preisschildchen an der Regalkante: 16 Stück auf 1,92 m, ab und zu ein gelbes Angebot
function preise(c, w, h) {
    c.fillStyle = '#d9d4c6'; c.fillRect(0, 0, w, h);
    const liste = ['89', '149', '65', '120', '54', '99', '210', '75', '39', '135', '180', '59', '95', '249', '45', '110'];
    liste.forEach((p, i) => {
        const x = i * 64 + 4, angebot = i % 5 === 3;
        c.fillStyle = angebot ? '#ffd83a' : '#fffdf6'; c.fillRect(x, 2, 56, 28);
        c.fillStyle = angebot ? '#c8201a' : '#1c1c1c'; c.textAlign = 'right'; c.textBaseline = 'alphabetic';
        c.font = `700 21px Arial, sans-serif`; c.fillText(p, x + 42, 25);
        c.font = `700 13px "Segoe UI", Arial, sans-serif`; c.fillText('₽', x + 53, 22);
        c.fillStyle = angebot ? '#c8201a' : GRUEN; c.fillRect(x, 2, 56, 4);
        c.fillStyle = '#9aa0a6'; c.fillRect(x + 4, 11, 13, 2); c.fillRect(x + 4, 16, 9, 2);
    });
}
