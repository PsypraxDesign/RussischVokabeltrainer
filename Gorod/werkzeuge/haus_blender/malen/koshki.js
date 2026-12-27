// Katzenkeller der Eremitage: Fell und Gesichter der neun Katzen, Schilder, Plakate, Teppich.
// Körperfeld: Mitte = Rücken, Ränder links und rechts = Bauch, oben = Brust, unten = Hinterteil. Kopffeld: Mitte = Gesicht.
const GROESSE = 2048;

function korn(c, w, h, saat, hell, dunkel, n, l = 9) {          // feines, ruhiges Fellkorn (kurze Striche von vorn nach hinten)
    const r = zufall(saat);
    for (let i = 0; i < n; i++) { const x = r() * w, y = r() * h; strich(c, r() < 0.5 ? hell : dunkel, 1.6, [[x, y], [x + (r() - 0.5) * 3, y + l * (0.5 + r())]]); }
}
function fleck(c, x, y, rx, ry, f, saat) {                       // weich umrandeter, unregelmäßiger Fleck
    const r = zufall(saat); c.fillStyle = f; c.beginPath();
    const p = []; for (let i = 0; i < 11; i++) { const a = i / 11 * Math.PI * 2, k = 0.78 + r() * 0.4; p.push([x + Math.cos(a) * rx * k, y + Math.sin(a) * ry * k]); }
    c.moveTo((p[10][0] + p[0][0]) / 2, (p[10][1] + p[0][1]) / 2);
    p.forEach((q, i) => { const n = p[(i + 1) % 11]; c.quadraticCurveTo(q[0], q[1], (q[0] + n[0]) / 2, (q[1] + n[1]) / 2); });
    c.fill();
}
function band(c, x, y, halb, dick, f) {                          // Tigerstreifen: in der Mitte dick, zu den Enden spitz
    c.fillStyle = f; c.beginPath(); c.moveTo(x - halb, y + dick * 0.6); c.quadraticCurveTo(x, y - dick * 1.3, x + halb, y + dick * 0.6); c.quadraticCurveTo(x, y + dick * 0.3, x - halb, y + dick * 0.6); c.fill();
}

const KATZEN = {
    ryzhik:  { fell: '#d9822f', dunkel: '#a9531a', hell: '#fbf1e0', auge: '#e8a81c', tiger: true, bauch: true, schnute: true, socken: '#fbf1e0', brust: true },
    dymka:   { fell: '#8d97a3', dunkel: '#6f7884', hell: '#c9d0d8', auge: '#6fae3f', socken: '#8d97a3' },
    snezhok: { fell: '#f6f3ee', dunkel: '#ded8cf', hell: '#ffffff', auge: '#3f8fe0', socken: '#f6f3ee', rosaOhr: true },
    ugolyok: { fell: '#2b2a30', dunkel: '#1b1a20', hell: '#4a4852', auge: '#f4c41c', socken: '#2b2a30' },
    murka:   { fell: '#f4efe6', dunkel: '#d8d0c4', hell: '#ffffff', auge: '#5fa850', dreifarbig: true, socken: '#f4efe6' },
    baron:   { fell: '#2d2b30', dunkel: '#1c1b20', hell: '#f8f5ee', auge: '#86b83a', bauch: true, schnute: true, blesse: true, socken: '#f8f5ee', brust: true },
    sonya:   { fell: '#ecdcc0', dunkel: '#6a4a3a', hell: '#f8efdc', auge: '#3f8fe0', maske: true, socken: '#6a4a3a', zu: true },
    tishka:  { fell: '#a8845c', dunkel: '#55392a', hell: '#e4d2b4', auge: '#9ab83a', tiger: true, schnute: true, socken: '#e4d2b4' },
    pushok:  { fell: '#efd9b4', dunkel: '#cfae7e', hell: '#fdf6e8', auge: '#c9861e', bauch: true, schnute: true, socken: '#fdf6e8', brust: true, lang: true },
};

function koerper(k, saat) {
    return (c, w, h) => {
        voll(c, w, h, k.fell);
        korn(c, w, h, saat, k.hell + '55', k.dunkel + '66', k.lang ? 900 : 700, k.lang ? 18 : 9);
        if (k.tiger) { for (let i = 0; i < 6; i++) band(c, w / 2, h * (0.1 + i * 0.15), w * (0.3 - (i % 2) * 0.04), h * 0.045, k.dunkel); strich(c, k.dunkel, w * 0.05, [[w / 2, 0], [w / 2, h]]); }
        if (k.dreifarbig) {
            [[0.42, 0.22, 0.2, 0.16, '#d98a34'], [0.66, 0.55, 0.17, 0.2, '#35302e'], [0.3, 0.66, 0.15, 0.13, '#35302e'], [0.55, 0.85, 0.16, 0.11, '#d98a34'], [0.74, 0.14, 0.12, 0.1, '#35302e'], [0.2, 0.4, 0.1, 0.12, '#d98a34']]
                .forEach(([x, y, a, b, f], i) => fleck(c, x * w, y * h, a * w, b * h, f, saat + i));
        }
        if (k.maske) { fleck(c, w / 2, h, w * 0.2, h * 0.14, '#d8c2a0', saat); }
        if (k.bauch) [0, w].forEach((x, i) => fleck(c, x, h * 0.45, w * 0.19, h * 0.75, k.hell, saat + 20 + i));
        if (k.brust) [0, w].forEach((x, i) => fleck(c, x, h * 0.08, w * 0.27, h * 0.26, k.hell, saat + 30 + i));
        voll(c, w * 0.1, 0, k.socken); c.fillStyle = k.socken; c.fillRect(0, h * 0.92, w * 0.1, h * 0.08);       // Ecke für die Pfoten
    };
}
function schwanz(k, saat) {
    return (c, w, h) => {
        voll(c, w, h, k.maske ? k.dunkel : k.fell); korn(c, w, h, saat, k.hell + '40', k.dunkel + '66', 90, k.lang ? 14 : 8);
        if (k.tiger) for (let i = 0; i < 4; i++) { c.fillStyle = k.dunkel; c.fillRect(0, h * (0.08 + i * 0.2), w, h * 0.08); }
        if (k.dreifarbig) { c.fillStyle = '#35302e'; c.fillRect(0, 0, w, h * 0.4); c.fillStyle = '#d98a34'; c.fillRect(0, h * 0.4, w, h * 0.25); }
        if (k.tiger) { c.fillStyle = k.dunkel; c.fillRect(0, 0, w, h * 0.12); }
    };
}
function bein(k, saat) {
    return (c, w, h) => {
        voll(c, w, h, k.maske ? k.dunkel : (k.dreifarbig ? '#f4efe6' : k.fell)); korn(c, w, h, saat, k.hell + '40', k.dunkel + '55', 50);
        if (k.tiger) for (let i = 0; i < 3; i++) { c.fillStyle = k.dunkel; c.fillRect(0, h * (0.12 + i * 0.18), w, h * 0.06); }
        c.fillStyle = k.socken; c.fillRect(0, h * 0.72, w, h * 0.28);
    };
}
function kopf(k, saat) {
    return (c, w, h) => {
        const x = w / 2, y = h / 2, p = h / 288;
        voll(c, w, h, k.fell); korn(c, w, h, saat, k.hell + '45', k.dunkel + '55', 500, k.lang ? 13 : 7);
        if (k.dreifarbig) { fleck(c, x - 62 * p, y - 40 * p, 62 * p, 55 * p, '#d98a34', saat); fleck(c, x + 64 * p, y - 46 * p, 56 * p, 52 * p, '#35302e', saat + 1); fleck(c, x + 170 * p, y, 60 * p, 90 * p, '#d98a34', saat + 2); }
        if (k.tiger) { [-30, -12, 12, 30].forEach((d, i) => strich(c, k.dunkel, 7 * p, [[x + d * p, y - (i % 3 ? 88 : 80) * p], [x + d * 0.6 * p, y - 46 * p]])); [-1, 1].forEach(s => { strich(c, k.dunkel, 6 * p, [[x + s * 66 * p, y - 6 * p], [x + s * 108 * p, y - 14 * p]]); strich(c, k.dunkel, 6 * p, [[x + s * 62 * p, y + 14 * p], [x + s * 102 * p, y + 16 * p]]); }); }
        if (k.maske) fleck(c, x, y + 18 * p, 66 * p, 62 * p, k.dunkel, saat);
        if (k.blesse) form(c, k.hell, [[x, y - 70 * p], [x + 12 * p, y - 20 * p], [x + 44 * p, y + 40 * p], [x - 44 * p, y + 40 * p], [x - 12 * p, y - 20 * p]]);
        if (k.schnute) fleck(c, x, y + 40 * p, 46 * p, 34 * p, k.hell, saat + 5);
        // Augen
        [-1, 1].forEach(s => {
            const ax = x + s * 37 * p, ay = y - 10 * p, rx = 21 * p, ry = 19 * p;
            if (k.zu) { c.lineCap = 'round'; c.strokeStyle = '#1c1210'; c.lineWidth = 5.5 * p; c.beginPath(); c.arc(ax, ay - 9 * p, rx * 0.9, 0.5, Math.PI - 0.5); c.stroke(); return; }
            c.fillStyle = k.fell === '#2b2a30' ? '#0c0b10' : '#2a1c16'; c.beginPath(); c.ellipse(ax, ay, rx + 3.5 * p, ry + 3.5 * p, -s * 0.16, 0, 7); c.fill();
            c.fillStyle = k.auge; c.beginPath(); c.ellipse(ax, ay, rx, ry, -s * 0.16, 0, 7); c.fill();
            c.fillStyle = '#120c0a'; c.beginPath(); c.ellipse(ax, ay + p, rx * 0.48, ry * 0.86, 0, 0, 7); c.fill();
            kreis(c, ax - 6 * p, ay - 7 * p, 5.5 * p, '#fff'); kreis(c, ax + 6 * p, ay + 7 * p, 2.5 * p, '#fff');
        });
        // Nase, Maul, Barthaarpunkte
        const hellNase = k.maske || k.fell === '#2b2a30';
        form(c, k.maske ? '#3a241c' : '#e07f88', [[x - 11 * p, y + 20 * p], [x + 11 * p, y + 20 * p], [x, y + 32 * p]]);
        const lippe = hellNase && !k.schnute ? '#c9b0a8' : '#5a3a34';
        strich(c, lippe, 3 * p, [[x, y + 32 * p], [x, y + 40 * p]]);
        c.strokeStyle = lippe; c.lineWidth = 3 * p; c.lineCap = 'round';
        [-1, 1].forEach(s => { c.beginPath(); c.arc(x + s * 9 * p, y + 39 * p, 9 * p, 0.15, Math.PI - 0.15); c.stroke(); [[22, 34], [31, 38], [23, 43]].forEach(([a, b]) => kreis(c, x + s * a * p, y + b * p, 2 * p, lippe)); });
        // Ecke hinten unten: Innenohr und Nase
        c.fillStyle = k.maske ? '#8a5f55' : '#e9a2a8'; c.fillRect(0, h * 0.86, w * 0.08, h * 0.14);
        c.fillStyle = k.maske ? k.dunkel : (k.dreifarbig ? '#d98a34' : k.fell); c.fillRect(w * 0.1, h * 0.86, w * 0.08, h * 0.14);
        c.fillStyle = k.maske ? k.dunkel : (k.dreifarbig ? '#35302e' : k.fell); c.fillRect(w * 0.2, h * 0.86, w * 0.08, h * 0.14);
    };
}

const FELDER = {
    vyveska: [520, 130, (c, w, h) => { voll(c, w, h, '#7a2f2a'); c.strokeStyle = '#e8c56a'; c.lineWidth = 7; c.strokeRect(9, 9, w - 18, h - 18); schrift(c, 'КОШКИН ДОМ', w / 2, h / 2 + 2, 58, '#fbeec2', { font: 'Arial', max: w - 60 }); }],
    plakat: [300, 390, (c, w, h) => { voll(c, w, h, '#f4ecd6'); schrift(c, 'РАСПОРЯДОК ДНЯ', w / 2, 40, 28, '#7a2f2a', { font: 'Arial', max: w - 24 }); [['10:00', 'завтрак'], ['12:00', 'отдых'], ['15:00', 'перекус'], ['18:00', 'ужин'], ['среда', 'врач']].forEach(([a, b], i) => { const y = 100 + i * 62; schrift(c, a, 24, y, 28, '#2a2118', { mitte: false, font: 'Arial' }); schrift(c, b, 150, y, 28, '#2f5a44', { mitte: false, font: 'Arial' }); strich(c, '#c9b48c', 2, [[20, y + 30], [w - 20, y + 30]]); }); }],
    prazdnik: [300, 390, (c, w, h) => { verlauf(c, w, h, '#f7d58a', '#f2a86a'); schrift(c, 'ДЕНЬ', w / 2, 44, 42, '#5a2a20', { font: 'Arial' }); schrift(c, 'ЭРМИТАЖНОГО', w / 2, 92, 30, '#5a2a20', { font: 'Arial', max: w - 20 }); schrift(c, 'КОТА', w / 2, 136, 42, '#5a2a20');
        c.fillStyle = '#3a2a30'; c.beginPath(); c.ellipse(w / 2, 280, 62, 76, 0, 0, 7); c.fill(); kreis(c, w / 2, 204, 46, '#3a2a30'); [-1, 1].forEach(s => { form(c, '#3a2a30', [[w / 2 + s * 44, 190], [w / 2 + s * 44, 138], [w / 2 + s * 10, 164]]); kreis(c, w / 2 + s * 18, 200, 8, '#f4c41c'); }); schrift(c, 'весной', w / 2, 372, 28, '#5a2a20', { font: 'Arial' }); }],
    blank: [200, 270, (c, w, h) => { voll(c, w, h, '#fffdf4'); schrift(c, 'АНКЕТА', w / 2, 30, 28, '#2a2118'); ['Имя', 'Возраст', 'Квартира', 'Есть ли дети?', 'Почему кот?'].forEach((t, i) => { const y = 72 + i * 38; schrift(c, t, 14, y, 17, '#2a2118', { mitte: false, font: 'Arial' }); strich(c, '#8a8070', 1.5, [[14, y + 16], [w - 14, y + 16]]); }); }],
    kopilka: [220, 90, (c, w, h) => { voll(c, w, h, '#fbf3dd'); schrift(c, 'НА КОРМ', w / 2, 30, 30, '#7a2f2a', { font: 'Arial' }); schrift(c, 'котам Эрмитажа', w / 2, 66, 22, '#2a2118', { font: 'Arial', max: w - 14 }); }],
    aptechka: [120, 120, (c, w, h) => { voll(c, w, h, '#f4f2ec'); c.fillStyle = '#2f8a5a'; c.fillRect(46, 20, 28, 80); c.fillRect(20, 46, 80, 28); }],
    imena: [512, 60, (c, w, h) => { voll(c, w, h, '#e8d9b4'); ['Рыжик', 'Дымка', 'Снежок', 'Мурка'].forEach((t, i) => schrift(c, t, 64 + i * 128, h / 2, 28, '#3a2418', { font: 'Arial', max: 120 })); }],
    imena2: [640, 60, (c, w, h) => { voll(c, w, h, '#e8d9b4'); ['Уголёк', 'Барон', 'Соня', 'Тишка', 'Пушок'].forEach((t, i) => schrift(c, t, 64 + i * 128, h / 2, 28, '#3a2418', { font: 'Arial', max: 120 })); }],
    sack: [180, 240, (c, w, h) => { voll(c, w, h, '#c05a3a'); voll(c, w, 0, '#fff'); kreis(c, w / 2, h * 0.55, w * 0.32, '#fbf3dd'); schrift(c, 'КОРМ', w / 2, h * 0.2, 44, '#fff', { font: 'Arial' }); schrift(c, 'для кошек', w / 2, h * 0.87, 26, '#fff', { font: 'Arial', max: w - 12 }); form(c, '#3a2a30', [[60, 128], [70, 96], [88, 118], [92, 118], [110, 96], [120, 128]]); kreis(c, 90, 140, 30, '#3a2a30'); }],
    banka_etikett: [200, 60, (c, w, h) => { voll(c, w, h, '#2f6b8a'); c.fillStyle = '#fbf3dd'; c.fillRect(0, 14, w, 32); [30, 130].forEach(x => schrift(c, 'РЫБА', x + 20, h / 2, 24, '#7a2f2a', { font: 'Arial' })); }],
    foto: [220, 170, (c, w, h) => { verlauf(c, w, h, '#bcd6ea', '#e8e0cc'); c.fillStyle = '#cfe0d4'; c.fillRect(20, 60, w - 40, 76); for (let i = 0; i < 9; i++) { c.fillStyle = '#fbf6ea'; c.fillRect(28 + i * 20, 72, 9, 56); c.fillStyle = '#4a7a68'; c.fillRect(30 + i * 20, 84, 5, 26); } c.fillStyle = '#e8d9b4'; c.fillRect(14, 48, w - 28, 14); c.fillStyle = '#8a8078'; c.fillRect(0, 136, w, h - 136); schrift(c, 'Эрмитаж', w / 2, 154, 22, '#fff', { font: 'Arial' }); }],
    teppich: [420, 260, (c, w, h) => musterteppich(c, w, h, { grund: '#8a3a2f', rand: '#3a2a3a', hell: '#e3cc98', zier: '#c2803a', felder: 3 })],
    decke: [256, 256, (c, w, h) => { voll(c, w, h, '#4f7196'); for (let i = 0; i < 9; i++) { c.fillStyle = 'rgba(255,255,255,.28)'; c.fillRect(i * 32, 0, 8, h); c.fillRect(0, i * 32, w, 8); } }],
};
const HAND = '"Segoe Print", "Comic Sans MS", cursive';
Object.entries(KATZEN).forEach(([id, k], i) => {
    FELDER[id + '_koerper'] = [300, 320, koerper(k, 11 + i * 7)];
    FELDER[id + '_kopf'] = [520, 260, kopf(k, 101 + i * 5)];
    FELDER[id + '_schwanz'] = [56, 190, schwanz(k, 201 + i)];
    FELDER[id + '_bein'] = [56, 120, bein(k, 301 + i)];
});
