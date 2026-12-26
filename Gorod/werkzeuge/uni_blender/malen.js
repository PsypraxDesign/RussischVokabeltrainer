// Gemalte Bilder der Universität (Canvas 2D), je Feld eine Funktion (c, w, h); bilder.js packt sie auf die Tafel (atlas.json).
// Alles eigene Malerei, nur Systemschriften. Namen und Nummern sind erfunden (außer Lomonossow).
const FELDER = {};
const SERIFE = 'Georgia, "Times New Roman", serif', GROT = '"Segoe UI", Arial, sans-serif', HAND = '"Segoe Print", cursive';
let saat = 11;
const zufall = () => (saat = (saat * 16807) % 2147483647) / 2147483647;
function text(c, t, x, y, px, max, farbe, gewicht = 700, familie = SERIFE, aus = 'center') {
    do { c.font = `${gewicht} ${px}px ${familie}`; px -= 1; } while (c.measureText(t).width > max && px > 6);
    c.textAlign = aus; c.textBaseline = 'alphabetic'; c.fillStyle = farbe; c.fillText(t, x, y);
}
const grund = (c, w, h, f) => { c.fillStyle = f; c.fillRect(0, 0, w, h); };
function messing(c, w, h) {
    const g = c.createLinearGradient(0, 0, w, h); g.addColorStop(0, '#e8c46c'); g.addColorStop(.5, '#c99a3e'); g.addColorStop(1, '#ecd08a');
    grund(c, w, h, g); c.strokeStyle = '#6d4c14'; c.lineWidth = 4; c.strokeRect(10, 10, w - 20, h - 20);
}
const schildchen = (t) => (c, w, h) => { messing(c, w, h); text(c, t, w / 2, h * .68, h * .56, w - 60, '#3b2708'); };

FELDER.raspisanie = (c, w, h) => {
    grund(c, w, h, '#fbf7ea'); c.fillStyle = '#7a2a22'; c.fillRect(0, 0, w, 120);
    text(c, 'РАСПИСАНИЕ ЗАНЯТИЙ', w / 2, 86, 76, w - 80, '#fff6de');
    const sp = [150, 505, 860], tage = ['Понедельник', 'Вторник', 'Среда'];
    tage.forEach((t, i) => text(c, t, sp[i] + 175, 172, 38, 330, '#7a2a22', 700, GROT));
    const plan = [['9:00', 'История', 'ауд. 1', 'Физика', 'ауд. 5', 'Русский язык', 'ауд. 2'], ['10:45', 'Химия', 'ауд. 7', 'Литература', 'ауд. 1', 'Математика', 'ауд. 4'],
        ['12:30', 'Математика', 'ауд. 4', 'Русский язык', 'ауд. 2', 'Биология', 'ауд. 6'], ['14:15', 'Философия', 'ауд. 3', 'История', 'ауд. 1', 'Спорт', 'зал']];
    plan.forEach((z, i) => {
        const y = 196 + i * 162; c.fillStyle = i % 2 ? '#f0e8d2' : '#fffdf4'; c.fillRect(16, y, w - 32, 156);
        text(c, z[0], 82, y + 92, 42, 120, '#333', 700, GROT);
        for (let k = 0; k < 3; k++) { text(c, z[1 + 2 * k], sp[k] + 175, y + 74, 42, 330, '#22303f', 700, GROT); text(c, z[2 + 2 * k], sp[k] + 175, y + 124, 34, 330, '#8a5a2a', 500, GROT); }
    });
    c.strokeStyle = '#b9a988'; c.lineWidth = 3; sp.forEach(x => { c.beginPath(); c.moveTo(x - 6, 130); c.lineTo(x - 6, h - 10); c.stroke(); });
};
FELDER.uhr = (c, w, h) => {
    grund(c, w, h, '#c99a3e'); const m = w / 2; c.translate(m, m);
    c.fillStyle = '#fdf9ec'; c.beginPath(); c.arc(0, 0, m - 6, 0, 7); c.fill();
    for (let i = 0; i < 60; i++) { c.save(); c.rotate(i * Math.PI / 30); c.fillStyle = '#26221c'; c.fillRect(-(i % 5 ? 1.5 : 4), -(m - 16), i % 5 ? 3 : 8, i % 5 ? 10 : 22); c.restore(); }
    for (let i = 1; i <= 12; i++) { const a = i * Math.PI / 6; text(c, String(i), Math.sin(a) * (m - 62), -Math.cos(a) * (m - 62) + 15, 42, 60, '#26221c'); }
    const zeiger = (a, l, b) => { c.save(); c.rotate(a); c.fillStyle = '#1c1a17'; c.fillRect(-b / 2, -l, b, l + 22); c.restore(); };
    zeiger((10 + 10 / 60) * Math.PI / 6, 90, 13); zeiger(10 * Math.PI / 30, 138, 8);
    c.fillStyle = '#c99a3e'; c.beginPath(); c.arc(0, 0, 11, 0, 7); c.fill();
};
FELDER.tafel_lomonosov = (c, w, h) => { messing(c, w, h); text(c, 'М. В. ЛОМОНОСОВ', w / 2, 88, 66, w - 60, '#3b2708'); text(c, '1711 – 1765', w / 2, 142, 44, w - 60, '#3b2708', 500); };
FELDER.s_garderob = schildchen('ГАРДЕРОБ');
FELDER.s_lift = schildchen('ЛИФТ');
FELDER.s_vykhod = schildchen('ВЫХОД');
FELDER.s_auditoriya = schildchen('АУДИТОРИЯ 1');
const zettel = (farbe, kopf, zeilen, bunt) => (c, w, h) => {
    grund(c, w, h, farbe); c.fillStyle = bunt; c.fillRect(0, 0, w, h * .24); text(c, kopf, w / 2, h * .165, h * .11, w - 24, '#fff', 700, GROT);
    zeilen.forEach((z, i) => text(c, z, w / 2, h * (.40 + i * .15), h * .085, w - 28, '#2a2a2a', i ? 500 : 700, GROT));
};
FELDER.zettel1 = zettel('#fffdf2', 'КОНЦЕРТ', ['Студенческий хор', 'в пятницу', 'в 19:00', 'Вход свободный'], '#a3262a');
FELDER.zettel2 = zettel('#eef6ff', 'ЛЕКЦИЯ', ['История Москвы', 'в среду', 'в 17:00', 'аудитория 1'], '#2c5f9c');
FELDER.zettel3 = zettel('#fff6dc', 'СПОРТ', ['Волейбол', 'по вторникам', 'в 18:30', 'Приходите!'], '#3d7a3a');
FELDER.zettel4 = zettel('#fbeef2', 'КЛУБ', ['Шахматы', 'каждый четверг'], '#8a3f6a');
FELDER.zettel5 = zettel('#f2f2ee', 'НАЙДЕН', ['синий шарф', 'спросите в гардеробе'], '#6a6a62');
FELDER.bilet = (c, w, h) => {
    grund(c, w, h, '#1f3f7a'); c.strokeStyle = '#e6c565'; c.lineWidth = 6; c.strokeRect(14, 14, w - 28, h - 28);
    text(c, 'МГУ', w / 2, 96, 74, w - 60, '#e6c565'); text(c, 'СТУДЕНЧЕСКИЙ', w / 2, 172, 44, w - 60, '#e6c565'); text(c, 'БИЛЕТ', w / 2, 230, 52, w - 60, '#e6c565');
};
FELDER.gemaelde = (c, w, h) => {              // das Hauptgebäude im Winter
    const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#5f8fc4'); g.addColorStop(.6, '#cfdfea'); g.addColorStop(1, '#f7efe2'); grund(c, w, h, g);
    for (let i = 0; i < 26; i++) { c.fillStyle = 'rgba(255,255,255,.18)'; c.beginPath(); c.ellipse(zufall() * w, 40 + zufall() * 170, 90 + zufall() * 90, 10 + zufall() * 14, 0, 0, 7); c.fill(); }
    const m = w * .27, block = (b, ho, unten, f) => { c.fillStyle = f; c.fillRect(m - b / 2, unten - ho, b, ho); c.fillStyle = 'rgba(90,60,40,.16)'; c.fillRect(m + b * .18, unten - ho, b * .32, ho); };
    const u = h * .82;
    block(560, 130, u, '#e3cfae'); [-240, 240].forEach(x => { c.fillStyle = '#dcc6a2'; c.fillRect(m + x - 50, u - 230, 100, 230); c.fillStyle = '#b9a27c'; c.beginPath(); c.moveTo(m + x - 50, u - 230); c.lineTo(m + x, u - 290); c.lineTo(m + x + 50, u - 230); c.fill(); });
    block(300, 250, u, '#ead7b6'); block(210, 350, u, '#e6d2b0'); block(130, 430, u, '#ead9ba'); block(74, 474, u, '#e0caa4');
    c.fillStyle = '#c8a24a'; c.beginPath(); c.moveTo(m - 16, u - 474); c.lineTo(m, u - 545); c.lineTo(m + 16, u - 474); c.fill();
    c.fillStyle = '#d9b14a'; c.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 6 : 14; c.lineTo(m + r * Math.cos(a), u - 545 + r * Math.sin(a)); } c.fill();
    c.fillStyle = 'rgba(70,60,60,.5)'; for (let y = u - 330; y < u - 12; y += 17) for (let x = m - 92; x < m + 92; x += 14) c.fillRect(x, y, 5, 9);
    for (let y = u - 115; y < u - 10; y += 19) for (let x = m - 270; x < m + 270; x += 17) if (Math.abs(x - m) > 150) c.fillRect(x, y, 6, 10);
    c.fillStyle = '#f6f7fb'; c.beginPath(); c.moveTo(0, u + 6); c.quadraticCurveTo(m, u - 16, w, u + 6); c.lineTo(w, h); c.lineTo(0, h); c.fill();
    for (let i = 0; i < 44; i++) { const x = zufall() * w, s = .6 + zufall() * .7, y = u + 8 + zufall() * 50; if (Math.abs(x - m) < 70) continue; c.fillStyle = '#39584a'; c.beginPath(); c.moveTo(x - 17 * s, y); c.lineTo(x, y - 62 * s); c.lineTo(x + 17 * s, y); c.fill(); c.fillStyle = 'rgba(255,255,255,.75)'; c.beginPath(); c.moveTo(x - 8 * s, y - 32 * s); c.lineTo(x, y - 62 * s); c.lineTo(x + 5 * s, y - 40 * s); c.fill(); }
};
FELDER.bildschirm = (c, w, h) => { grund(c, w, h, '#17324f'); ['Вход 1', 'Вход 2', 'Лифт', 'Гардероб'].forEach((t, i) => { const x = 14 + (i % 2) * 232, y = 14 + Math.floor(i / 2) * 140; c.fillStyle = ['#7d8d99', '#93a0a6', '#8b857a', '#9a8f80'][i]; c.fillRect(x, y, 220, 130); c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(x, y + 80, 220, 50); text(c, t, x + 8, y + 24, 20, 200, '#fff', 700, GROT, 'left'); }); };
FELDER.etage = (c, w, h) => { grund(c, w, h, '#17130c'); text(c, '1', w / 2, h * .82, 104, w, '#ffb43a', 700, GROT); };
// ------------------------------------------------------------------ Hörsaal (atlas2.json)
FELDER.kreide = (c, w, h) => {
    grund(c, w, h, '#23483a');
    for (let i = 0; i < 60; i++) { c.fillStyle = 'rgba(255,255,255,.018)'; c.beginPath(); c.ellipse(zufall() * w, zufall() * h, 120 + zufall() * 260, 20 + zufall() * 50, zufall() * .6 - .3, 0, 7); c.fill(); }
    const k = '#f2f1e6', g = '#f4dc84', r = '#f0a9a0';
    text(c, 'Лекция 1. Русский язык', w / 2, 128, 96, w - 200, g, 700, HAND);
    c.strokeStyle = g; c.lineWidth = 5; c.beginPath(); c.moveTo(500, 160); c.quadraticCurveTo(1024, 150, 1550, 164); c.stroke();
    text(c, 'Где?', 330, 290, 88, 500, r, 700, HAND); text(c, 'Куда?', 1500, 290, 88, 500, r, 700, HAND);
    [['в университете', 'в университет'], ['в аудитории', 'в аудиторию'], ['в библиотеке', 'в библиотеку'], ['на лекции', 'на лекцию']].forEach((z, i) => {
        text(c, z[0], 120, 420 + i * 122, 84, 800, k, 500, HAND, 'left'); text(c, z[1], 1180, 420 + i * 122, 84, 800, k, 500, HAND, 'left'); });
    c.strokeStyle = 'rgba(242,241,230,.8)'; c.lineWidth = 5; c.beginPath(); c.moveTo(1050, 220); c.lineTo(1046, 850); c.stroke();
};
FELDER.folie = (c, w, h) => {
    grund(c, w, h, '#fbfaf5'); c.fillStyle = '#5b3f8c'; c.fillRect(0, 0, w, 120); text(c, 'М. В. Ломоносов', w / 2, 86, 70, w - 80, '#fff');
    c.fillStyle = '#e7ddc6'; c.fillRect(60, 170, 400, 470); c.fillStyle = '#7a5d86'; c.beginPath(); c.moveTo(90, 640); c.quadraticCurveTo(110, 480, 260, 470); c.quadraticCurveTo(410, 480, 430, 640); c.fill();
    c.fillStyle = '#efe9dd'; c.beginPath(); c.ellipse(260, 330, 116, 122, 0, 0, 7); c.fill(); [150, 370].forEach(x => { c.beginPath(); c.ellipse(x, 390, 34, 70, 0, 0, 7); c.fill(); });
    c.fillStyle = '#e8b996'; c.beginPath(); c.ellipse(260, 360, 80, 100, 0, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(215, 455); c.lineTo(305, 455); c.lineTo(280, 560); c.lineTo(240, 560); c.fill();
    c.fillStyle = '#33291f'; [230, 290].forEach(x => { c.beginPath(); c.arc(x, 350, 7, 0, 7); c.fill(); }); c.strokeStyle = '#8c4b3c'; c.lineWidth = 5; c.beginPath(); c.arc(260, 396, 24, .3, 2.84); c.stroke();
    [['1711 – 1765', 700], ['учёный и поэт', 500], ['основал университет', 500], ['в Москве', 500], ['в 1755 году', 700]].forEach(([t, g], i) => text(c, t, 510, 230 + i * 92, 60, 650, '#2a2a33', g, GROT, 'left'));
};
FELDER.tabelle = (c, w, h) => {
    grund(c, w, h, '#fdfcf6'); text(c, 'ТАБЛИЦА МЕНДЕЛЕЕВА', w / 2, 50, 42, w - 40, '#7a2a22', 700, GROT);
    const E = 'H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og'.split(' ');
    const b = (w - 32) / 18, ho = 46;
    E.forEach((e, i) => {
        const n = i + 1; let s, z;
        if (n === 1) [s, z] = [0, 0]; else if (n === 2) [s, z] = [17, 0]; else if (n <= 10) [s, z] = [n < 5 ? n - 3 : n + 7, 1]; else if (n <= 18) [s, z] = [n < 13 ? n - 11 : n - 1, 2];
        else if (n <= 36) [s, z] = [n - 19, 3]; else if (n <= 54) [s, z] = [n - 37, 4]; else if (n < 57) [s, z] = [n - 55, 5]; else if (n <= 71) [s, z] = [n - 55, 7.3]; else if (n <= 86) [s, z] = [n - 69, 5];
        else if (n < 89) [s, z] = [n - 87, 6]; else if (n <= 103) [s, z] = [n - 87, 8.3]; else [s, z] = [n - 101, 6];
        const x = 16 + s * b, y = 66 + z * ho * .98;
        c.fillStyle = z > 7 ? '#cfe3c4' : s < 2 ? '#f3b8a8' : s < 12 ? '#f5dc9c' : s < 17 ? '#b9d5ec' : '#d9c6ea'; c.fillRect(x + 1, y + 1, b - 2, ho - 3); text(c, e, x + b / 2, y + 32, 24, b - 4, '#222', 700, GROT);
    });
};
FELDER.laptop = (c, w, h) => { grund(c, w, h, '#2c5f9c'); c.fillStyle = '#f7f7f2'; c.fillRect(30, 30, w - 60, h - 60); text(c, 'Лекция 1', w / 2, 100, 46, w - 90, '#5b3f8c', 700, GROT); for (let i = 0; i < 3; i++) { c.fillStyle = '#b9bfc8'; c.fillRect(70, 135 + i * 26, w - 140 - i * 40, 10); } };
