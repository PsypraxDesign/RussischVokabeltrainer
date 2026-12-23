// Supermarkt in 3D – die Ware: Verpackungen mit gemalten Etiketten, Obst und Gemüse, Brot, Käse und Wurst.
// Alles Gemalte liegt auf zwei Bildern (Etiketten, Frisches, je 2048 × 2048). Marken sind erfunden.
// Sparsam für die GeForce GT 710: Die Ware wird nicht je Sorte instanziert, sondern je Ladenbereich und
// Materialart zu einem Netz zusammengefügt (außer Sicht fällt weg); was man nie sieht (Rückseiten, Böden,
// hintere Reihen, untere Lagen im Haufen), wird gar nicht erst gebaut.
// Licht kommt nur noch aus der Umgebung: Tiefe steckt in den Eckenfarben (unten, seitlich, hinten dunkler)
// und im Schattenverlauf der Etiketten.

const BILD = 2048;

// ------------------------------------------------------------------ Etiketten
// g: Grundfarbe oben/unten · band: Farbstreifen · mk: Marke · t: Name · u: Zusatz · m: Menge · bild: Zeichen
const ETIKETTEN = {
    chay: { g: ['#1f5c44', '#0f3022'], band: '#e3c274', mk: 'Купеческий', t: 'ЧАЙ', u: 'чёрный', m: '100 пакетиков', bild: 'tasse', ufg: '#2a2110' },
    chay2: { g: ['#8f1d22', '#4e0c10'], band: '#f0d9a0', mk: 'Купеческий', t: 'ЧАЙ', u: 'с бергамотом', m: '25 пакетиков', bild: 'tasse', ufg: '#4a1a10' },
    chay3: { g: ['#86b85a', '#47762c'], band: '#f4f1dc', mk: 'Купеческий', t: 'ЧАЙ', u: 'зелёный', m: '25 пакетиков', bild: 'blatt', ufg: '#2f5a1c' },
    sok: { g: ['#ffae2e', '#e8650e'], band: '#fff8ea', mk: 'Добрый сад', t: 'СОК', u: 'апельсиновый', m: '1 л', bild: 'orange', ufg: '#b8500a' },
    sok2: { g: ['#a6d058', '#4f9028'], band: '#fbfbea', mk: 'Добрый сад', t: 'СОК', u: 'яблочный', m: '1 л', bild: 'apfel', ufg: '#2f6412' },
    sok3: { g: ['#dd3c30', '#90180f'], band: '#fff2e4', mk: 'Добрый сад', t: 'СОК', u: 'томатный', m: '1 л', bild: 'tomate', ufg: '#a01810' },
    sok4: { g: ['#fbe0e8', '#e58aa6'], band: '#8a1438', mk: 'Добрый сад', t: 'НЕКТАР', u: 'вишнёвый', m: '1 л', bild: 'kirsche', fg: '#741030', ufg: '#fff2f4' },
    voda: { g: ['#f4fbff', '#b4dcf4'], band: '#1a5ea8', mk: 'Родник', t: 'ВОДА', u: 'питьевая', m: '1,5 л', bild: 'tropfen', fg: '#0f4a86', ufg: '#ffffff' },
    voda5: { g: ['#e2f4fd', '#8cc6ea'], band: '#0f4f95', mk: 'Родник', t: 'ВОДА', u: 'питьевая', m: '5 л', bild: 'berg', fg: '#0b3f7a', ufg: '#ffffff' },
    yaytsa: { g: ['#e9dcbc', '#cdb88c'], band: '#a8402a', mk: 'Ферма «Заря»', t: 'ЯЙЦО', u: 'куриное С1', m: '10 шт.', bild: 'ei', fg: '#6a2a14', ufg: '#fff4e0' },
    grechka: { g: ['#8a5a2b', '#4e2e12'], band: '#f3e2b8', mk: 'Колосок', t: 'ГРЕЧКА', u: 'ядрица', m: '900 г', bild: 'korn', ufg: '#5e3a18' },
    ris: { g: ['#fbfaf4', '#d5dfe9'], band: '#234f94', mk: 'Колосок', t: 'РИС', u: 'круглозёрный', m: '900 г', bild: 'reis', fg: '#183670', ufg: '#ffffff' },
    makarony: { g: ['#ffd446', '#eaa510'], band: '#1d3f78', mk: 'Мельница №5', t: 'МАКАРОНЫ', u: 'рожки', m: '450 г', bild: 'nudel', fg: '#172f5c', ufg: '#ffffff' },
    muka: { g: ['#fbf6e8', '#e3d6b4'], band: '#a83224', mk: 'Мельница №5', t: 'МУКА', u: 'пшеничная', m: '2 кг', bild: 'aehre', fg: '#7c2216', ufg: '#ffffff' },
    sahar: { g: ['#ffffff', '#d8e4f2'], band: '#245296', mk: 'Сладко', t: 'САХАР', u: 'песок', m: '1 кг', bild: 'kristall', fg: '#a82a20', ufg: '#ffffff' },
    sol: { g: ['#e6f0f8', '#b4cce6'], band: '#2e609e', mk: 'Озёрная', t: 'СОЛЬ', u: 'поваренная', m: '1 кг', bild: 'kristall', fg: '#1d3f6e', ufg: '#ffffff' },
    maslo_p: { g: ['#ffe476', '#eeb020'], band: '#2a6e32', mk: 'Подсолнух', t: 'МАСЛО', u: 'подсолнечное', m: '1 л', bild: 'sonne', fg: '#274d16', ufg: '#ffffff' },
    goroshek: { g: ['#4f9c3c', '#22601e'], band: '#fff0b8', mk: 'Дача', t: 'ГОРОШЕК', u: 'зелёный', m: '400 г', bild: 'erbsen', ufg: '#2a5e1c' },
    kukuruza: { g: ['#ffd030', '#e89a10'], band: '#286e32', mk: 'Дача', t: 'КУКУРУЗА', u: 'сладкая', m: '340 г', bild: 'mais', fg: '#22461a', ufg: '#ffffff' },
    sgushchenka: { g: ['#ffffff', '#cfe0f4'], band: '#1f57a6', mk: 'Белый луг', t: 'СГУЩЁНКА', u: 'с сахаром', m: '380 г', bild: 'welle', fg: '#153f80', ufg: '#ffffff' },
    varenye: { g: ['#f6ead0', '#e6d2a8'], band: '#9a1426', mk: 'Бабушкин погреб', t: 'ВАРЕНЬЕ', u: 'клубничное', m: '350 г', bild: 'beere', fg: '#7a0e1e', ufg: '#fff1e0' },
    myod: { g: ['#fff0c4', '#f2cc6a'], band: '#6a3c06', mk: 'Пасека', t: 'МЁД', u: 'цветочный', m: '500 г', bild: 'wabe', fg: '#5a3200', ufg: '#ffe9b0' },
    ogurtsy_m: { g: ['#3f7a2e', '#1f4a1a'], band: '#f3ecd0', mk: 'Бабушкин погреб', t: 'ОГУРЦЫ', u: 'маринованные', m: '720 мл', bild: 'gurke', ufg: '#24501c' },
    pechenye: { g: ['#f2c468', '#d08e28'], band: '#6e3210', mk: 'Сладко', t: 'ПЕЧЕНЬЕ', u: 'сахарное', m: '300 г', bild: 'keks', fg: '#52220a', ufg: '#ffffff' },
    shokolad: { g: ['#4e1e10', '#2a0f08'], band: '#d6a446', mk: 'Метелица', t: 'ШОКОЛАД', u: 'горький 72 %', m: '90 г', bild: 'tafel', fg: '#f4d692', ufg: '#2a0f08' },
    shokolad2: { g: ['#336abf', '#173878'], band: '#ffffff', mk: 'Метелица', t: 'ШОКОЛАД', u: 'молочный', m: '90 г', bild: 'tafel', ufg: '#173878' },
    konfety: { g: ['#c82a42', '#7c0e24'], band: '#ffe2a8', mk: 'Метелица', t: 'КОНФЕТЫ', u: 'ассорти', m: '250 г', bild: 'bonbon', ufg: '#7a0a1e' },
    pryaniki: { g: ['#b27234', '#6c3c14'], band: '#fbeccc', mk: 'Тульский дворик', t: 'ПРЯНИКИ', u: 'медовые', m: '400 г', bild: 'keks', ufg: '#5e300a' },
    kofe: { g: ['#2e1c12', '#100905'], band: '#c8963a', mk: 'Утро', t: 'КОФЕ', u: 'растворимый', m: '95 г', bild: 'bohne', fg: '#f0d49a', ufg: '#2a1a12' },
    kvas: { g: ['#f3d488', '#bd7e20'], band: '#5e2a0a', mk: 'Старый погреб', t: 'КВАС', u: 'хлебный', m: '1,5 л', bild: 'aehre', fg: '#4e1e04', ufg: '#ffe9b8' },
    limonad: { g: ['#fff06a', '#a8d02c'], band: '#1f7a32', mk: 'Искра', t: 'ЛИМОНАД', u: 'газированный', m: '1 л', bild: 'zitrone', fg: '#1c521a', ufg: '#ffffff' },
    mors: { g: ['#c01436', '#6e0820'], band: '#ffe6ec', mk: 'Лесная ягода', t: 'МОРС', u: 'клюквенный', m: '1 л', bild: 'kirsche', ufg: '#7a0a24' },
    kompot: { g: ['#f8e6d8', '#eccbb6'], band: '#8a1430', mk: 'Бабушкин погреб', t: 'КОМПОТ', u: 'вишнёвый', m: '1 л', bild: 'kirsche', fg: '#6a0e22', ufg: '#fff1e0' },
    moloko: { g: ['#2f74c6', '#123f82'], band: '#ffffff', mk: 'Белый луг', t: 'МОЛОКО', u: '3,2 %', m: '1 л', bild: 'glas', ufg: '#123f82' },
    moloko2: { g: ['#8fd0f6', '#3c94d6'], band: '#ffffff', mk: 'Деревенское', t: 'МОЛОКО', u: '2,5 %', m: '930 мл', bild: 'wiese', fg: '#08325c', ufg: '#08325c' },
    kefir: { g: ['#3fa054', '#175c28'], band: '#ffffff', mk: 'Белый луг', t: 'КЕФИР', u: '2,5 %', m: '1 л', bild: 'glas', ufg: '#175c28' },
    ryazhenka: { g: ['#f6e3c4', '#dfb67e'], band: '#8c5220', mk: 'Деревенское', t: 'РЯЖЕНКА', u: '4 %', m: '500 г', bild: 'krug', fg: '#62340c', ufg: '#ffffff' },
    smetana: { g: ['#ffffff', '#e4ebf6'], band: '#b42630', mk: 'Белый луг', t: 'СМЕТАНА', u: '20 %', m: '300 г', bild: 'loeffel', fg: '#153f80', ufg: '#ffffff' },
    yogurt: { g: ['#fff2f5', '#fbbac9'], band: '#c83458', mk: 'Зорька', t: 'ЙОГУРТ', u: 'клубника', m: '125 г', bild: 'beere', fg: '#96143a', ufg: '#ffffff' },
    yogurt2: { g: ['#fff8ea', '#fbcd8a'], band: '#d8721c', mk: 'Зорька', t: 'ЙОГУРТ', u: 'персик', m: '125 г', bild: 'orange', fg: '#9a4604', ufg: '#ffffff' },
    tvorog: { g: ['#ffffff', '#dcebf6'], band: '#23789e', mk: 'Деревенское', t: 'ТВОРОГ', u: '9 %', m: '200 г', bild: 'wiese', fg: '#125470', ufg: '#ffffff' },
    maslo_s: { g: ['#f8d864', '#dca824'], band: '#fffaf0', mk: 'Деревенское', t: 'МАСЛО', u: 'сливочное 82,5 %', m: '180 г', bild: 'blume', fg: '#523800', ufg: '#7a5400' },
    syrok: { g: ['#6a3a1c', '#361a0a'], band: '#ffd9a0', mk: 'Зорька', t: 'СЫРОК', u: 'глазированный', m: '45 г', bild: null, ufg: '#361a0a' },
    sosiski: { g: ['#f6dcd2', '#e09c8c'], band: '#a83224', mk: 'Мясной двор', t: 'СОСИСКИ', u: 'молочные', m: '400 г', bild: null, fg: '#74160c', ufg: '#ffffff' },
    pelmeni: { g: ['#2b579c', '#142e5e'], band: '#ffffff', mk: 'Сибирский край', t: 'ПЕЛЬМЕНИ', u: 'сибирские', m: '800 г', bild: 'pelmen', ufg: '#142e5e' },
    vareniki: { g: ['#3f8a50', '#1f5430'], band: '#fff6dc', mk: 'Сибирский край', t: 'ВАРЕНИКИ', u: 'с картофелем', m: '800 г', bild: 'pelmen', ufg: '#1f5430' },
    morozhenoe: { g: ['#f0f9ff', '#98cbee'], band: '#1f57a6', mk: 'Снежинка', t: 'МОРОЖЕНОЕ', u: 'пломбир', m: '450 г', bild: 'eis', fg: '#153f80', ufg: '#ffffff' },
    ovoshchi_z: { g: ['#6cb45c', '#2c702a'], band: '#ffffff', mk: 'Дача', t: 'ОВОЩИ', u: 'замороженные', m: '400 г', bild: 'erbsen', ufg: '#245a1a' },
    zhvachka: { g: ['#34b4bc', '#12707c'], band: '#ffffff', mk: '', t: 'ЖВАЧКА', u: 'мятная', m: '', bild: 'blatt', ufg: '#105a64' },
    batonchik: { g: ['#e8a81a', '#a86206'], band: '#4e2006', mk: '', t: 'БАТОНЧИК', u: 'с орехами', m: '50 г', bild: null, fg: '#321402', ufg: '#ffe2a8' },
    papier: { g: ['#e9dfc8', '#d6c8a6'], mk: '', t: '', u: '', m: '', bild: null },
};
// kleine Farbflächen für Deckel, Flaschenkörper, Inhalt der Gläser
const FLECK = { wasser: '#c4ddec', kwas: '#4e2610', oel: '#dba516', gruenglas: '#b9b23a', weiss: '#f2f1ec', blau: '#1c56a0', rot: '#a82824', gold: '#c49a3c', gruen: '#2c7a44', dunkel: '#26221f', metall: '#aeb2b8', braun: '#7c5128', beige: '#e3d3ae', konfituere: '#6e0c1a', honig: '#c8800c', lake: '#77822c', kaffee: '#341c0e', kompott: '#701024', pappe: '#d8c496' };

function passend(c, text, x, y, breit, gross, gewicht = '800', schrift = 'Manrope', stil = '') {
    let px = gross;
    do { c.font = `${stil} ${gewicht} ${px}px ${schrift}`; px -= 1; } while (c.measureText(text).width > breit && px > 7);
    c.fillText(text, x, y);
}
const kreis = (c, x, y, r, f) => { c.fillStyle = f; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); };
const oval = (c, x, y, rx, ry, f, dreh = 0) => { c.fillStyle = f; c.beginPath(); c.ellipse(x, y, rx, ry, dreh, 0, 7); c.fill(); };
function zeichen(c, art, x, y, r) {
    c.save(); c.translate(x, y);
    kreis(c, 0, 0, r, 'rgba(255,255,255,.9)');
    const s = r / 38; c.scale(s, s);
    const blatt = (bx, by, d = -0.6) => oval(c, bx, by, 9, 4.5, '#3f9a3a', d);
    switch (art) {
        case 'tasse': c.fillStyle = '#b8392b'; c.beginPath(); c.moveTo(-17, -4); c.lineTo(15, -4); c.quadraticCurveTo(13, 20, -1, 20); c.quadraticCurveTo(-15, 20, -17, -4); c.fill();
            c.strokeStyle = '#b8392b'; c.lineWidth = 4; c.beginPath(); c.arc(17, 5, 7, -1.3, 1.5); c.stroke();
            c.strokeStyle = '#b9a58a'; c.lineWidth = 2.5; [-8, 0, 8].forEach(q => { c.beginPath(); c.moveTo(q, -10); c.quadraticCurveTo(q + 5, -16, q, -22); c.stroke(); }); break;
        case 'blatt': oval(c, 0, 0, 22, 11, '#3f9a3a', -0.7); c.strokeStyle = '#d9f0c8'; c.lineWidth = 2; c.beginPath(); c.moveTo(-14, 12); c.lineTo(14, -12); c.stroke(); break;
        case 'orange': kreis(c, 0, 3, 19, '#f58a1f'); kreis(c, -6, -3, 5, 'rgba(255,255,255,.35)'); blatt(6, -17); break;
        case 'apfel': kreis(c, -6, 4, 14, '#d8342a'); kreis(c, 6, 4, 14, '#d8342a'); c.fillStyle = '#5e3920'; c.fillRect(-1.5, -19, 3, 12); blatt(9, -16); break;
        case 'tomate': kreis(c, 0, 4, 19, '#e23c2c'); c.fillStyle = '#3f9a3a'; for (let i = 0; i < 5; i++) { c.save(); c.translate(0, -11); c.rotate(i * 1.257); c.beginPath(); c.moveTo(0, 0); c.lineTo(-3, -9); c.lineTo(3, -9); c.fill(); c.restore(); } break;
        case 'kirsche': kreis(c, -9, 10, 10, '#b3122e'); kreis(c, 10, 8, 10, '#c8183a'); c.strokeStyle = '#3f7a2a'; c.lineWidth = 2.5; c.beginPath(); c.moveTo(-9, 2); c.quadraticCurveTo(-2, -16, 4, -20); c.moveTo(10, 0); c.quadraticCurveTo(8, -12, 4, -20); c.stroke(); blatt(12, -19, 0.3); break;
        case 'tropfen': c.fillStyle = '#2a86d8'; c.beginPath(); c.moveTo(0, -22); c.quadraticCurveTo(18, 4, 0, 20); c.quadraticCurveTo(-18, 4, 0, -22); c.fill(); oval(c, -5, 6, 3, 6, 'rgba(255,255,255,.6)', 0.4); break;
        case 'berg': c.fillStyle = '#5a9ad8'; c.beginPath(); c.moveTo(-26, 16); c.lineTo(-8, -16); c.lineTo(2, 0); c.lineTo(10, -10); c.lineTo(26, 16); c.fill();
            c.fillStyle = '#fff'; c.beginPath(); c.moveTo(-8, -16); c.lineTo(-14, -5); c.lineTo(-8, -8); c.lineTo(-3, -4); c.fill(); break;
        case 'ei': oval(c, 0, 2, 14, 19, '#f2dcb8'); oval(c, -4, -4, 4, 7, 'rgba(255,255,255,.5)', 0.3); break;
        case 'korn': c.fillStyle = '#8a5a2b'; for (let i = 0; i < 16; i++) { const a = i * 2.4, d = 4 + (i * 7) % 20; c.save(); c.translate(Math.cos(a) * d, Math.sin(a) * d); c.rotate(a); c.beginPath(); c.moveTo(0, -4); c.lineTo(3.5, 3); c.lineTo(-3.5, 3); c.fill(); c.restore(); } break;
        case 'reis': for (let i = 0; i < 16; i++) { const a = i * 2.4, d = 4 + (i * 7) % 20; oval(c, Math.cos(a) * d, Math.sin(a) * d, 5, 2, '#d9d2c0', a); } break;
        case 'nudel': c.strokeStyle = '#e0a020'; c.lineWidth = 6; c.lineCap = 'round'; [[-10, -8, 0.2], [8, -6, 1.6], [-4, 10, 2.8], [12, 12, 4]].forEach(([nx, ny, a]) => { c.beginPath(); c.arc(nx, ny, 8, a, a + 2.4); c.stroke(); }); break;
        case 'aehre': c.strokeStyle = '#b8862a'; c.lineWidth = 2.5; c.beginPath(); c.moveTo(0, 24); c.lineTo(0, -8); c.stroke(); for (let i = 0; i < 5; i++) { oval(c, -6, -14 + i * 7, 6, 3, '#d9a83a', 0.7); oval(c, 6, -14 + i * 7, 6, 3, '#d9a83a', -0.7); } oval(c, 0, -21, 3, 6, '#d9a83a'); break;
        case 'kristall': c.fillStyle = '#bcd4ea'; [[-8, 2, 9], [6, -6, 7], [8, 9, 6]].forEach(([qx, qy, q]) => { c.save(); c.translate(qx, qy); c.rotate(0.5); c.fillRect(-q, -q, 2 * q, 2 * q); c.restore(); }); break;
        case 'sonne': kreis(c, 0, 0, 10, '#7a4a12'); c.fillStyle = '#f0b01a'; for (let i = 0; i < 12; i++) { c.save(); c.rotate(i * 0.5236); c.beginPath(); c.ellipse(0, -18, 4, 8, 0, 0, 7); c.fill(); c.restore(); } break;
        case 'erbsen': [[-11, 6], [0, -8], [11, 6], [0, 12]].forEach(([qx, qy]) => kreis(c, qx, qy, 9, '#5fae3a')); kreis(c, -3, -11, 2.5, 'rgba(255,255,255,.5)'); break;
        case 'mais': oval(c, 0, 0, 12, 22, '#f2c21a', 0.5); c.strokeStyle = '#c9920a'; c.lineWidth = 1.5; for (let i = -3; i <= 3; i++) { c.beginPath(); c.moveTo(i * 5 - 10, -16); c.lineTo(i * 5 + 10, 16); c.stroke(); } blatt(-12, 16, 1.2); break;
        case 'welle': c.strokeStyle = '#2a66b8'; c.lineWidth = 5; [-10, 2, 14].forEach(q => { c.beginPath(); c.moveTo(-24, q); c.bezierCurveTo(-12, q - 12, 0, q + 12, 24, q - 4); c.stroke(); }); break;
        case 'beere': c.fillStyle = '#d8243a'; c.beginPath(); c.moveTo(0, 22); c.bezierCurveTo(-26, 0, -14, -16, 0, -8); c.bezierCurveTo(14, -16, 26, 0, 0, 22); c.fill();
            c.fillStyle = '#ffe9a0'; [[-7, 0], [5, -2], [-1, 9], [8, 6], [-9, 8]].forEach(([qx, qy]) => c.fillRect(qx, qy, 2, 3)); blatt(-6, -13, 0.4); blatt(6, -13, -0.4); break;
        case 'wabe': c.fillStyle = '#e8a01a'; [[0, -12], [-11, 6], [11, 6]].forEach(([qx, qy]) => { c.beginPath(); for (let i = 0; i < 6; i++) c.lineTo(qx + Math.cos(i * 1.047 + 0.52) * 10, qy + Math.sin(i * 1.047 + 0.52) * 10); c.fill(); }); break;
        case 'gurke': oval(c, 0, 0, 24, 8, '#3f8a2f', -0.5); oval(c, -4, -3, 10, 2, 'rgba(255,255,255,.3)', -0.5); break;
        case 'zitrone': oval(c, 0, 0, 20, 14, '#f2d21f', -0.3); blatt(14, -14, -0.2); break;
        case 'keks': kreis(c, 0, 0, 20, '#d9a04a'); kreis(c, 0, 0, 15, '#e8b866'); [[-6, -5], [6, -6], [0, 6], [-8, 6], [8, 5]].forEach(([qx, qy]) => kreis(c, qx, qy, 1.8, '#a86e22')); break;
        case 'tafel': c.fillStyle = '#5a2412'; c.fillRect(-20, -14, 40, 28); c.strokeStyle = '#8a4a2a'; c.lineWidth = 2; for (let i = 1; i < 4; i++) { c.beginPath(); c.moveTo(-20 + i * 10, -14); c.lineTo(-20 + i * 10, 14); c.stroke(); } c.beginPath(); c.moveTo(-20, 0); c.lineTo(20, 0); c.stroke(); break;
        case 'bonbon': oval(c, 0, 0, 13, 9, '#d8344a'); c.fillStyle = '#f2a03a'; [[-1, 1], [1, -1]].forEach(([sx]) => { c.beginPath(); c.moveTo(sx * 12, 0); c.lineTo(sx * 25, -9); c.lineTo(sx * 25, 9); c.fill(); }); break;
        case 'bohne': oval(c, -8, 2, 9, 14, '#4a2a14', 0.4); oval(c, 9, -2, 9, 14, '#5e3920', -0.4); c.strokeStyle = '#d9b88a'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(-11, -9); c.quadraticCurveTo(-4, 2, -6, 14); c.stroke(); break;
        case 'blasen': [[-8, 8, 9], [8, 0, 7], [-2, -12, 5], [12, 14, 4]].forEach(([qx, qy, q]) => { c.strokeStyle = '#147a6a'; c.lineWidth = 2.5; c.beginPath(); c.arc(qx, qy, q, 0, 7); c.stroke(); }); break;
        case 'glas': kreis(c, 0, 0, 33, '#7fb4ea'); c.fillStyle = '#dce9f6'; c.beginPath(); c.moveTo(-13, -18); c.lineTo(13, -18); c.lineTo(9, 20); c.lineTo(-9, 20); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(-12, -10); c.lineTo(12, -10); c.lineTo(9, 20); c.lineTo(-9, 20); c.fill(); c.strokeStyle = '#9ab4d0'; c.lineWidth = 2; c.beginPath(); c.moveTo(-13, -18); c.lineTo(-9, 20); c.lineTo(9, 20); c.lineTo(13, -18); c.stroke(); break;
        case 'wiese': c.fillStyle = '#6ab84a'; c.beginPath(); c.moveTo(-28, 20); c.quadraticCurveTo(-10, -2, 28, 12); c.lineTo(28, 24); c.lineTo(-28, 24); c.fill(); kreis(c, 10, -10, 8, '#ffd23c'); break;
        case 'krug': c.fillStyle = '#b8743a'; c.beginPath(); c.moveTo(-10, -18); c.lineTo(10, -18); c.quadraticCurveTo(20, 0, 12, 20); c.lineTo(-12, 20); c.quadraticCurveTo(-20, 0, -10, -18); c.fill(); oval(c, 0, -18, 10, 3, '#f6e3c4'); break;
        case 'loeffel': oval(c, -6, -8, 10, 13, '#c9ccd0', 0.6); oval(c, -6, -8, 7, 10, '#fff', 0.6); c.strokeStyle = '#c9ccd0'; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.moveTo(1, 2); c.lineTo(16, 20); c.stroke(); break;
        case 'blume': kreis(c, 0, 0, 6, '#f0b01a'); c.fillStyle = '#fff'; for (let i = 0; i < 8; i++) { c.save(); c.rotate(i * 0.785); c.beginPath(); c.ellipse(0, -14, 4, 8, 0, 0, 7); c.fill(); c.strokeStyle = '#e0c060'; c.lineWidth = 1; c.stroke(); c.restore(); } break;
        case 'pelmen': [[-10, -6], [10, -4], [0, 10]].forEach(([qx, qy]) => { oval(c, qx, qy, 11, 8, '#f3e6c8'); c.strokeStyle = '#d9c49a'; c.lineWidth = 2; c.beginPath(); c.arc(qx, qy, 8, 3.4, 6); c.stroke(); }); break;
        case 'eis': c.fillStyle = '#d9a04a'; c.beginPath(); c.moveTo(-10, 0); c.lineTo(10, 0); c.lineTo(0, 24); c.fill(); kreis(c, 0, -6, 13, '#fff7e6'); kreis(c, -4, -10, 3, 'rgba(255,255,255,.9)'); break;
        default: break;
    }
    c.restore();
}

function maleEtikett(c, e, w, h) {
    const [a, b] = e.g, fg = e.fg || '#ffffff', k = Math.min(w, h);
    const gr = c.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, a); gr.addColorStop(1, b || a);
    c.fillStyle = gr; c.fillRect(-4, -4, w + 8, h + 8);
    if (!e.t) return;
    // Lichtschein hinter dem Bild, damit die Fläche nicht tot wirkt
    const breit = w / h, querformat = breit > 1.15, flach = breit > 2.4;
    const bx = flach ? h * 0.52 : querformat ? w * 0.24 : w / 2, by = flach ? h * 0.5 : querformat ? h * 0.46 : h * 0.52;
    const br = flach ? h * 0.36 : querformat ? Math.min(w * 0.2, h * 0.34) : Math.min(w * 0.36, h * 0.2);
    const sch = c.createRadialGradient(bx, by, 0, bx, by, br * 2.4);
    sch.addColorStop(0, 'rgba(255,250,230,.38)'); sch.addColorStop(1, 'rgba(255,250,230,0)');
    c.fillStyle = sch; c.fillRect(0, 0, w, h);
    // feiner Rahmen in der Bandfarbe
    if (e.band && !flach) { c.strokeStyle = e.band; c.globalAlpha = 0.75; c.lineWidth = Math.max(1.5, k * 0.012); c.strokeRect(k * 0.04, k * 0.04, w - k * 0.08, h - k * 0.08); c.globalAlpha = 1; }
    c.textAlign = 'center'; c.textBaseline = 'middle';
    const marke = (x, y, breite, px) => { if (e.mk) { c.fillStyle = fg; passend(c, e.mk, x, y, breite, px, '700', 'Georgia', 'italic'); } };
    const name = (x, y, breite, px) => {
        c.save(); c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowOffsetY = fg === '#ffffff' || fg[1] === 'f' ? Math.max(1, px * 0.06) : 0; c.shadowBlur = 2;
        c.fillStyle = fg; passend(c, e.t, x, y, breite, px, '800'); c.restore();
    };
    const zusatz = (x, y, breite, hoch) => {
        if (!e.u) return;
        if (e.band) { c.fillStyle = e.band; c.beginPath(); c.roundRect(x - breite / 2, y - hoch / 2, breite, hoch, hoch * 0.18); c.fill(); }
        c.fillStyle = e.ufg || fg; passend(c, e.u, x, y + 1, breite * 0.9, hoch * 0.72, '700');
    };
    const bild = (x, y, r) => {
        if (!e.bild) return;
        kreis(c, x, y + r * 0.07, r * 1.08, 'rgba(0,0,0,.22)');
        zeichen(c, e.bild, x, y, r);
        c.strokeStyle = e.band || '#fff'; c.lineWidth = Math.max(1.5, r * 0.08); c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke();
    };
    if (flach) {
        const links = e.bild ? h * 1.0 : h * 0.1, tw = w - links - h * 0.1, tx = links + tw / 2;
        bild(bx, by, br);
        name(tx, h * 0.4, tw, h * 0.56);
        zusatz(tx, h * 0.8, tw * 0.8, h * 0.26);
    } else if (querformat) {
        const links = e.bild ? w * 0.42 : w * 0.06, tw = w - links - w * 0.05, tx = links + tw / 2;
        bild(bx, by, br);
        marke(tx, h * 0.16, tw, h * 0.14);
        name(tx, h * 0.44, tw, h * 0.34);
        zusatz(tx, h * 0.72, tw, h * 0.19);
        if (e.m) { c.fillStyle = fg; passend(c, e.m, e.bild ? bx : tx, h * 0.9, w * 0.3, h * 0.1, '700'); }
    } else {
        marke(w / 2, h * 0.1, w * 0.84, k * 0.13);
        name(w / 2, h * 0.245, w * 0.9, Math.min(h * 0.2, w * 0.4));
        bild(bx, by, br);
        zusatz(w / 2, h * 0.79, w * 0.86, Math.min(h * 0.13, w * 0.24));
        if (e.m) { c.fillStyle = fg; passend(c, e.m, w / 2, h * 0.915, w * 0.8, Math.min(h * 0.07, w * 0.13), '700'); }
    }
}
// Schattenverlauf: unten steht die Packung im Dunkeln, oben fängt sie das Licht der Decke
function schatten(c, w, h) {
    const u = c.createLinearGradient(0, h * 0.7, 0, h);
    u.addColorStop(0, 'rgba(30,15,0,0)'); u.addColorStop(0.75, 'rgba(30,15,0,.14)'); u.addColorStop(1, 'rgba(30,15,0,.42)');
    c.fillStyle = u; c.fillRect(-4, h * 0.7, w + 8, h * 0.3 + 4);
    const o = c.createLinearGradient(0, 0, 0, h * 0.2);
    o.addColorStop(0, 'rgba(255,250,235,.2)'); o.addColorStop(1, 'rgba(255,250,235,0)');
    c.fillStyle = o; c.fillRect(-4, -4, w + 8, h * 0.2 + 4);
    const q = c.createLinearGradient(0, 0, w, 0);
    q.addColorStop(0, 'rgba(0,0,0,.2)'); q.addColorStop(0.07, 'rgba(0,0,0,0)'); q.addColorStop(0.3, 'rgba(255,255,255,.08)'); q.addColorStop(0.5, 'rgba(255,255,255,0)'); q.addColorStop(0.93, 'rgba(0,0,0,0)'); q.addColorStop(1, 'rgba(0,0,0,.2)');
    c.fillStyle = q; c.fillRect(0, 0, w, h);
}
// schmale Seite: Name hochkant, Nährwert-Zeilen, Strichcode
function maleSeite(c, e, w, h) {
    const [a, b] = e.g, fg = e.fg || '#ffffff';
    const gr = c.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, a); gr.addColorStop(1, b || a);
    c.fillStyle = gr; c.fillRect(-4, -4, w + 8, h + 8);
    if (!e.t) return;
    c.save(); c.translate(w * 0.5, h * 0.33); c.rotate(-Math.PI / 2);
    c.fillStyle = fg; c.textAlign = 'center'; c.textBaseline = 'middle'; passend(c, e.t, 0, 0, h * 0.55, w * 0.55);
    c.restore();
    c.fillStyle = 'rgba(255,255,255,.9)'; c.fillRect(w * 0.14, h * 0.64, w * 0.72, h * 0.26);
    c.fillStyle = '#222';
    for (let i = 0, x = w * 0.2; x < w * 0.8; i++, x += w * 0.045) c.fillRect(x, h * 0.73, w * (i % 3 ? 0.018 : 0.03), h * 0.14);
    for (let i = 0; i < 3; i++) c.fillRect(w * 0.2, h * (0.66 + i * 0.022), w * (0.34 + (i * 5 % 3) * 0.1), Math.max(1, h * 0.006));
}

// ------------------------------------------------------------------ Frisches (zweites Bild, 8 × 8 Felder zu 256)
// Feld: oben im Bild = oben an der Frucht; links → rechts einmal rundum.
function sprenkel(c, n, farben, rMin, rMax, alpha = 1) {
    for (let i = 0; i < n; i++) {
        c.globalAlpha = alpha * (0.4 + Math.random() * 0.6);
        kreis(c, Math.random() * 256, Math.random() * 256, rMin + Math.random() * (rMax - rMin), farben[i % farben.length]);
    }
    c.globalAlpha = 1;
}
function verlauf(c, oben, unten, quer) {
    const g = quer ? c.createLinearGradient(0, 0, 256, 0) : c.createLinearGradient(0, 0, 0, 256);
    (Array.isArray(oben) ? oben : [oben, unten]).forEach((f, i, a) => g.addColorStop(i / (a.length - 1), f));
    c.fillStyle = g; c.fillRect(0, 0, 256, 256);
}
// weiche Farbflecken (Reife, Backfarbe …), über den Rand hinweg fortgesetzt, damit keine Naht entsteht
function wolken(c, n, farbe, rMin, rMax, alpha) {
    for (let i = 0; i < n; i++) {
        const x = Math.random() * 256, y = Math.random() * 256, r = rMin + Math.random() * (rMax - rMin);
        [x, x - 256, x + 256].forEach((px) => {
            const g = c.createRadialGradient(px, y, 0, px, y, r);
            g.addColorStop(0, `rgba(${farbe},${alpha})`); g.addColorStop(1, `rgba(${farbe},0)`);
            c.fillStyle = g; c.fillRect(px - r, y - r, 2 * r, 2 * r);
        });
    }
}
function striche(c, n, farbe, breit, von, lang, alpha) {
    c.strokeStyle = farbe; c.globalAlpha = alpha;
    for (let i = 0; i < n; i++) {
        const x = Math.random() * 256, y = von + Math.random() * 60;
        c.lineWidth = breit * (0.5 + Math.random()); c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + (Math.random() - 0.5) * 16, y + lang / 2, x + (Math.random() - 0.5) * 12, y + lang * (0.4 + Math.random() * 0.6)); c.stroke();
    }
    c.globalAlpha = 1;
}
const delle = (c, x, y, r, farbe) => { const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, farbe); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(x - r, y - r, 2 * r, 2 * r); };
function stielgrube(c, farbe) { const g = c.createLinearGradient(0, 0, 0, 34); g.addColorStop(0, farbe); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, 256, 34); }
// Anschnitt: Kreis in der Feldmitte
function scheibenBild(c, haut, fett, fleisch, koerner, n, rMin, rMax) {
    c.fillStyle = haut; c.fillRect(0, 0, 256, 256);
    kreis(c, 128, 128, 117, fett); kreis(c, 128, 128, 106, fleisch);
    for (let i = 0; i < n; i++) { const a = Math.random() * 7, d = Math.sqrt(Math.random()) * 100; c.globalAlpha = 0.45 + Math.random() * 0.5; oval(c, 128 + Math.cos(a) * d, 128 + Math.sin(a) * d, rMin + Math.random() * (rMax - rMin), rMin + Math.random() * (rMax - rMin) * 0.7, koerner[i % koerner.length], Math.random() * 3); }
    c.globalAlpha = 1;
    delle(c, 100, 96, 90, 'rgba(255,240,225,.18)');
}
const MALE_FRISCH = {
    apfel(c) { verlauf(c, ['#a3221c', '#b4231d', '#c4392a', '#b8301f']); wolken(c, 5, '224,176,72', 40, 80, 0.75); wolken(c, 8, '120,12,18', 24, 60, 0.55); striche(c, 130, '#7c0c10', 2, 20, 150, 0.35); striche(c, 50, '#e8a852', 1.4, 40, 120, 0.3); sprenkel(c, 220, ['#f2d8a0'], 0.5, 1.2, 0.6); stielgrube(c, 'rgba(96,70,24,.95)'); },
    apfelgruen(c) { verlauf(c, ['#93b144', '#9fbc4c', '#aac456', '#9ab348']); wolken(c, 6, '226,214,112', 30, 70, 0.6); wolken(c, 3, '200,92,58', 30, 60, 0.35); striche(c, 60, '#728c28', 1.6, 30, 130, 0.3); sprenkel(c, 320, ['#e4e8b4', '#6c8428'], 0.5, 1.3, 0.55); stielgrube(c, 'rgba(92,74,28,.9)'); },
    banane(c) { verlauf(c, ['#6a4e1c', '#cfae3a', '#ecc63e', '#f2cd48', '#eec844', '#d4bc40', '#8a7428']); striche(c, 26, '#a8842a', 2.5, 20, 200, 0.45); wolken(c, 10, '150,100,30', 6, 18, 0.45); sprenkel(c, 90, ['#6a4a14'], 0.5, 1.8, 0.6); },
    zitrone(c) { verlauf(c, ['#c2ae2c', '#e9cb30', '#efd23a', '#e6c52c', '#c4a824']); wolken(c, 8, '190,190,48', 20, 46, 0.35); sprenkel(c, 1100, ['#c9a818', '#f8e678'], 0.5, 1.4, 0.55); stielgrube(c, 'rgba(104,110,34,.75)'); },
    tomate(c) { verlauf(c, ['#c8321e', '#c2271a', '#b91f16', '#97160f']); wolken(c, 7, '232,112,36', 24, 56, 0.45); wolken(c, 5, '120,6,8', 30, 60, 0.45); sprenkel(c, 140, ['#f08860'], 0.4, 1, 0.5); c.fillStyle = '#4a7228'; for (let i = 0; i < 7; i++) { c.beginPath(); c.moveTo(i * 37 - 8, 0); c.lineTo(i * 37 + 14, 26 + (i % 3) * 9); c.lineTo(i * 37 + 36, 0); c.fill(); } c.fillStyle = '#35561c'; c.fillRect(0, 0, 256, 7); },
    gurke(c) { verlauf(c, ['#8aa83c', '#4c8430', '#40762a', '#549032', '#98b448']); for (let i = 0; i < 16; i++) { c.globalAlpha = 0.28; c.fillStyle = i % 2 ? '#c4de84' : '#254c18'; c.fillRect(i * 16 + 3, 14, 4, 228); } c.globalAlpha = 1; wolken(c, 14, '36,70,18', 12, 30, 0.4); sprenkel(c, 320, ['#234c16', '#d4e8a0'], 0.7, 1.9, 0.65); },
    kartoffel(c) { verlauf(c, ['#b89460', '#ac8552', '#b08a56']); wolken(c, 14, '124,86,44', 16, 46, 0.45); wolken(c, 8, '222,190,132', 14, 36, 0.45); sprenkel(c, 700, ['#7c5a30', '#dcbe8a', '#5c3f1e'], 0.5, 1.6, 0.6); for (let i = 0; i < 16; i++) { const x = Math.random() * 256, y = 30 + Math.random() * 200; oval(c, x, y, 6, 2.6, '#6e4c26', Math.random()); oval(c, x, y + 3, 5, 1.6, '#d2b07c'); } },
    zwiebel(c) { verlauf(c, ['#8c6a30', '#bc7a2a', '#c8892f', '#b06e22', '#8a5a26']); for (let i = 0; i < 60; i++) { c.globalAlpha = 0.18 + Math.random() * 0.22; c.fillStyle = i % 2 ? '#f2d59a' : '#7a4610'; c.fillRect(i * 4.3, 0, 1 + Math.random() * 1.6, 256); } c.globalAlpha = 1; wolken(c, 8, '232,190,110', 18, 44, 0.4); wolken(c, 6, '110,58,14', 14, 34, 0.4); stielgrube(c, 'rgba(214,186,130,.9)'); },
    moehre(c) { verlauf(c, ['#3f6a20', '#3f6a20', '#c95f10', '#d96e16', '#dd7418', '#c2620e']); c.fillStyle = '#d96e16'; c.fillRect(0, 36, 256, 30); verlauf2(c); },
    kohl(c) { verlauf(c, ['#d4e2ac', '#b4cf88', '#a2c074', '#c2d696']); wolken(c, 10, '108,142,60', 24, 60, 0.4); c.strokeStyle = 'rgba(238,244,214,.85)'; for (let i = 0; i < 7; i++) { c.lineWidth = 5; c.beginPath(); c.moveTo(i * 37 + 10, 256); c.bezierCurveTo(i * 37 + 44, 180, i * 37 - 20, 100, i * 37 + 18, 14); c.stroke(); c.lineWidth = 2; for (let j = 0; j < 5; j++) { const y = 220 - j * 40, s = j % 2 ? 1 : -1; c.beginPath(); c.moveTo(i * 37 + 16, y); c.quadraticCurveTo(i * 37 + 16 + s * 16, y - 10, i * 37 + 16 + s * 24, y - 30); c.stroke(); } } c.strokeStyle = 'rgba(90,120,50,.4)'; c.lineWidth = 3; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(i * 47, 20); c.quadraticCurveTo(i * 47 + 46, 96 + i * 9, i * 47 + 8, 210); c.stroke(); } },
    orange(c) { verlauf(c, ['#dd7412', '#ea8416', '#e2780f', '#c96408']); wolken(c, 8, '248,166,44', 30, 66, 0.45); sprenkel(c, 1500, ['#b85a06', '#ffb553'], 0.5, 1.3, 0.55); stielgrube(c, 'rgba(120,100,30,.55)'); kreis(c, 60, 12, 6, '#6a6a24'); kreis(c, 188, 12, 6, '#6a6a24'); },
    birne(c) { verlauf(c, ['#8c7a2c', '#c0b446', '#cabb48', '#bfa83c']); wolken(c, 7, '160,176,60', 26, 60, 0.5); wolken(c, 3, '208,110,48', 30, 60, 0.45); sprenkel(c, 650, ['#8a6c24', '#eadf94'], 0.5, 1.3, 0.55); wolken(c, 6, '128,92,40', 8, 22, 0.5); stielgrube(c, 'rgba(92,62,24,.9)'); },
    paprika(c) { verlauf(c, ['#e8e8e4', '#fafaf6', '#f2f2ee', '#cfcfc8']); for (let i = 0; i < 4; i++) delle(c, i * 64 + 32, 128, 30, 'rgba(0,0,0,.22)'); wolken(c, 12, '150,150,140', 14, 40, 0.25); stielgrube(c, 'rgba(70,104,40,.95)'); },
    melone(c) { c.fillStyle = '#4c7e34'; c.fillRect(0, 0, 256, 256); wolken(c, 14, '150,184,90', 16, 44, 0.5); c.fillStyle = '#1d3f1a'; for (let i = 0; i < 10; i++) { c.beginPath(); const x = i * 25.6 + 6; for (let y = 0; y <= 256; y += 10) c.lineTo(x + Math.sin(y * 0.2 + i) * 4 + Math.random() * 4 + 4, y); for (let y = 256; y >= 0; y -= 10) c.lineTo(x + Math.sin(y * 0.23 + i * 2) * 4 - Math.random() * 4 - 4, y); c.fill(); } sprenkel(c, 300, ['#8aa852', '#173014'], 0.6, 1.6, 0.4); stielgrube(c, 'rgba(160,150,80,.6)'); },
    brot(c) { verlauf(c, ['#a4642c', '#84491e', '#925426', '#7c441c']); wolken(c, 18, '60,28,8', 14, 40, 0.4); wolken(c, 12, '156,96,42', 14, 36, 0.5); c.strokeStyle = '#a87440'; c.lineWidth = 7; c.lineCap = 'round'; for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(74, 46 + i * 54); c.quadraticCurveTo(128, 70 + i * 54, 182, 52 + i * 54); c.stroke(); } c.strokeStyle = '#3a1c08'; c.lineWidth = 2.5; for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(74, 42 + i * 54); c.quadraticCurveTo(128, 66 + i * 54, 182, 48 + i * 54); c.stroke(); } for (let i = 0; i < 500; i++) { c.globalAlpha = 0.12 + Math.random() * 0.35; kreis(c, 128 + (Math.random() - 0.5) * (Math.random() + 0.3) * 150, Math.random() * 256, 0.5 + Math.random() * 1.3, '#e6d4b0'); } c.globalAlpha = 1; },
    baton(c) { verlauf(c, ['#b4742c', '#c98a36', '#c58432', '#aa6a26']); wolken(c, 16, '226,170,84', 14, 40, 0.55); wolken(c, 10, '130,68,18', 12, 32, 0.45); c.lineCap = 'round'; for (let i = 0; i < 4; i++) { const y = 46 + i * 52; c.strokeStyle = '#8c4c14'; c.lineWidth = 18; c.beginPath(); c.moveTo(24, y - 8); c.quadraticCurveTo(64, y + 10, 108, y + 26); c.stroke(); c.strokeStyle = '#eccf94'; c.lineWidth = 11; c.beginPath(); c.moveTo(26, y - 10); c.quadraticCurveTo(64, y + 7, 106, y + 23); c.stroke(); } sprenkel(c, 420, ['#f4e2ba', '#9a5c20'], 0.4, 1.2, 0.5); },
    kaeserinde(c) { verlauf(c, ['#d8981c', '#e4a624', '#d0901a']); wolken(c, 16, '248,200,80', 16, 44, 0.4); wolken(c, 10, '164,98,8', 14, 40, 0.35); sprenkel(c, 500, ['#b87808', '#f8d478'], 0.5, 1.6, 0.4); },
    kaese(c) { verlauf(c, '#f2d568', '#ecc94e'); wolken(c, 10, '252,232,150', 20, 56, 0.6); for (let i = 0; i < 26; i++) { const x = Math.random() * 256, y = Math.random() * 256, r = 3 + Math.random() * Math.random() * 16; oval(c, x, y, r, r * 0.86, '#c99a26'); oval(c, x + r * 0.1, y + r * 0.22, r * 0.84, r * 0.66, '#e4bc44'); } c.strokeStyle = '#c8901a'; c.lineWidth = 8; c.strokeRect(0, 0, 256, 256); },
    wurstrosa(c) { verlauf(c, ['#d8968a', '#e2a498', '#d28a80']); wolken(c, 12, '248,214,200', 14, 36, 0.45); wolken(c, 8, '168,80,70', 14, 36, 0.3); sprenkel(c, 180, ['#f2d0c6', '#c07a70'], 0.6, 1.8, 0.45); c.strokeStyle = 'rgba(150,100,70,.5)'; c.lineWidth = 2; [30, 226].forEach(y => { c.beginPath(); c.moveTo(0, y); c.lineTo(256, y); c.stroke(); }); c.fillStyle = '#8a6a30'; c.fillRect(0, 0, 256, 14); c.fillRect(0, 242, 256, 14); },
    wurstdunkel(c) { verlauf(c, ['#561813', '#74241a', '#5c1a14']); wolken(c, 12, '40,6,4', 12, 32, 0.45); sprenkel(c, 620, ['#e8cbb8', '#360c08', '#f0ded0'], 0.7, 2.1, 0.75); wolken(c, 14, '232,224,212', 10, 26, 0.3); c.strokeStyle = 'rgba(226,210,180,.6)'; c.lineWidth = 2; for (let y = 24; y < 240; y += 44) { c.beginPath(); c.moveTo(0, y); c.lineTo(256, y + 6); c.stroke(); } c.fillStyle = '#2a0c08'; c.fillRect(0, 0, 256, 9); c.fillRect(0, 247, 256, 9); },
    wurstschnitt(c) { scheibenBild(c, '#c9867c', '#eab4a8', '#e6a89e', ['#f6dcd4', '#fdf0ea', '#c87a72'], 190, 2, 8); },
    schinken(c) { verlauf(c, ['#92492a', '#b86a3e', '#a85c34', '#8c4626']); wolken(c, 14, '224,150,96', 16, 44, 0.45); wolken(c, 12, '88,34,12', 14, 40, 0.5); c.strokeStyle = 'rgba(232,208,166,.75)'; c.lineWidth = 2.4; for (let i = -8; i < 16; i++) { c.beginPath(); c.moveTo(i * 32, 0); c.lineTo(i * 32 + 256, 256); c.stroke(); c.beginPath(); c.moveTo(i * 32 + 256, 0); c.lineTo(i * 32, 256); c.stroke(); } sprenkel(c, 200, ['#6c2c12', '#e8ac80'], 0.7, 2, 0.45); },
    schinkenschnitt(c) { scheibenBild(c, '#96502e', '#f4e2d4', '#dc8688', ['#eaa4a2', '#c96c72', '#f2c4bc'], 60, 6, 22); c.strokeStyle = 'rgba(250,232,224,.8)'; c.lineWidth = 4; c.beginPath(); c.moveTo(44, 140); c.bezierCurveTo(90, 100, 150, 178, 214, 120); c.stroke(); c.lineWidth = 2.5; c.beginPath(); c.moveTo(80, 70); c.bezierCurveTo(120, 100, 130, 60, 172, 78); c.stroke(); },
    ei(c) { verlauf(c, '#f0ddbc', '#e2c89e'); wolken(c, 8, '206,164,112', 20, 44, 0.3); sprenkel(c, 120, ['#c9a878'], 0.4, 1.2, 0.5); },
    holz(c) { verlauf(c, ['#c9a26b', '#b88e58', '#c9a26b', '#b48a52']); c.globalAlpha = 0.35; for (let i = 0; i < 90; i++) { c.fillStyle = i % 2 ? '#8a6234' : '#e0c08a'; c.fillRect(0, Math.random() * 256, 256, 1 + Math.random() * 1.5); } c.globalAlpha = 1; },
    grund(c) { c.fillStyle = '#4a443c'; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 150; i++) { const x = (i % 12) * 22 + Math.random() * 14, y = Math.floor(i / 12) * 21 + Math.random() * 12, r = 11 + Math.random() * 5; const g = c.createRadialGradient(x - 3, y - 4, 1, x, y, r); g.addColorStop(0, '#f4f0e8'); g.addColorStop(0.75, '#b4aea2'); g.addColorStop(1, '#5a544a'); kreis(c, x, y, r, g); } },
    papier(c) { verlauf(c, '#f4efe2', '#e6dcc6'); sprenkel(c, 200, ['#d9cdb4'], 0.5, 1.2, 0.4); },
};
// Möhre: Querrillen und heller Glanzstreifen
function verlauf2(c) { c.globalAlpha = 0.35; c.fillStyle = '#9c4606'; for (let i = 0; i < 60; i++) c.fillRect(Math.random() * 256, 50 + Math.random() * 200, 14 + Math.random() * 34, 1.6); c.globalAlpha = 1; wolken(c, 10, '248,160,60', 14, 30, 0.45); }

// ------------------------------------------------------------------ Formen
export function waren(k) {
    const { THREE } = k;

    // Maße je Sorte (Meter) und Art der Packung – danach richtet sich auch die Größe des Etiketts
    const S = (w, h, d, etikett) => ({ art: 'schachtel', w, h, d, etikett });
    const Beutel = (w, h, d, etikett) => ({ art: 'beutel', w, h, d, etikett });
    const T = (etikett) => ({ art: 'tetra', w: 0.092, h: 0.235, d: 0.066, etikett });
    const Dose = (r, h, etikett) => ({ art: 'dose', r, h, etikett });
    const Glas = (r, h, etikett, deckel, inhalt) => ({ art: 'glas', r, h, etikett, deckel, inhalt });
    const Becher = (r, h, etikett) => ({ art: 'becher', r, h, etikett });
    const Flasche = (r, h, etikett, koerper, deckel, von = 0.2, bis = 0.56) => ({ art: 'flasche', r, h, etikett, koerper, deckel, von, bis });
    const SORTEN = {
        chay: S(0.15, 0.1, 0.07, 'chay'), chay2: S(0.075, 0.125, 0.065, 'chay2'), chay3: S(0.075, 0.125, 0.065, 'chay3'),
        sok: T('sok'), sok2: T('sok2'), sok3: T('sok3'), sok4: T('sok4'),
        voda: Flasche(0.046, 0.29, 'voda', 'wasser', 'blau', 0.22, 0.58), voda5: Flasche(0.085, 0.32, 'voda5', 'wasser', 'blau', 0.22, 0.6),
        yaytsa: { art: 'eier', w: 0.245, h: 0.068, d: 0.105, etikett: 'yaytsa' },
        grechka: S(0.125, 0.19, 0.05, 'grechka'), ris: S(0.125, 0.19, 0.05, 'ris'), makarony: S(0.14, 0.2, 0.055, 'makarony'),
        muka: Beutel(0.13, 0.2, 0.085, 'muka'), sahar: Beutel(0.12, 0.17, 0.07, 'sahar'), sol: Beutel(0.1, 0.14, 0.06, 'sol'),
        maslo_p: Flasche(0.04, 0.275, 'maslo_p', 'oel', 'gold', 0.2, 0.58),
        goroshek: Dose(0.037, 0.105, 'goroshek'), kukuruza: Dose(0.037, 0.105, 'kukuruza'), sgushchenka: Dose(0.037, 0.085, 'sgushchenka'),
        varenye: Glas(0.04, 0.115, 'varenye', 'rot', 'konfituere'), myod: Glas(0.042, 0.105, 'myod', 'gold', 'honig'), ogurtsy_m: Glas(0.052, 0.16, 'ogurtsy_m', 'gruen', 'lake'), kofe: Glas(0.04, 0.14, 'kofe', 'dunkel', 'kaffee'),
        pechenye: S(0.2, 0.065, 0.075, 'pechenye'), shokolad: S(0.075, 0.16, 0.012, 'shokolad'), shokolad2: S(0.075, 0.16, 0.012, 'shokolad2'),
        konfety: S(0.17, 0.2, 0.06, 'konfety'), pryaniki: S(0.17, 0.2, 0.07, 'pryaniki'),
        kvas: Flasche(0.048, 0.29, 'kvas', 'kwas', 'gold'), limonad: Flasche(0.042, 0.28, 'limonad', 'gruenglas', 'gold', 0.22, 0.58),
        mors: T('mors'), kompot: Glas(0.055, 0.2, 'kompot', 'rot', 'kompott'),
        moloko: T('moloko'), moloko2: Flasche(0.042, 0.255, 'moloko2', 'weiss', 'blau', 0.16, 0.6),
        kefir: T('kefir'), ryazhenka: Flasche(0.038, 0.2, 'ryazhenka', 'beige', 'braun', 0.16, 0.62),
        smetana: Becher(0.046, 0.095, 'smetana'), yogurt: Becher(0.032, 0.075, 'yogurt'), yogurt2: Becher(0.032, 0.075, 'yogurt2'),
        tvorog: S(0.11, 0.04, 0.075, 'tvorog'), maslo_s: S(0.105, 0.035, 0.065, 'maslo_s'), syrok: S(0.085, 0.024, 0.035, 'syrok'),
        sosiski: S(0.2, 0.035, 0.13, 'sosiski'),
        pelmeni: S(0.2, 0.3, 0.06, 'pelmeni'), vareniki: S(0.2, 0.3, 0.06, 'vareniki'), ovoshchi_z: S(0.16, 0.24, 0.05, 'ovoshchi_z'),
        morozhenoe: S(0.18, 0.075, 0.12, 'morozhenoe'),
        zhvachka: S(0.075, 0.022, 0.03, 'zhvachka'), batonchik: S(0.11, 0.022, 0.035, 'batonchik'),
        paeckchen: S(0.17, 0.05, 0.12, 'papier'),
    };

    // ---------------- Etikettenbild: jedes Etikett im Seitenverhältnis seiner Fläche, dicht gepackt ----------------
    const teile = [];                                    // { n, w, h (Meter), male(c, w, h) }
    const gesehen = {};
    Object.values(SORTEN).forEach((s) => {
        const n = s.etikett, e = ETIKETTEN[n];
        if (gesehen[n]) return;
        gesehen[n] = true;
        const rund = s.r !== undefined;
        const w = rund ? Math.PI * s.r : s.w;
        const h = !rund ? s.h * (s.art === 'eier' ? 0.62 : 1) : s.h * (s.art === 'flasche' ? s.bis - s.von : s.art === 'glas' ? 0.64 : 0.86);
        teile.push({ n, w, h, male: (c, pw, ph) => { maleEtikett(c, e, pw, ph); schatten(c, pw, ph); } });
        if (!rund) teile.push({ n: n + '|seite', w: Math.max(0.03, s.d), h: Math.max(0.03, s.h), male: (c, pw, ph) => { maleSeite(c, e, pw, ph); schatten(c, pw, ph); } });
    });
    Object.entries(FLECK).forEach(([n, f]) => teile.push({ n: '#' + n, fest: 24, male: (c, pw, ph) => { c.fillStyle = f; c.fillRect(-4, -4, pw + 8, ph + 8); } }));
    const RAND = 4;
    function packe(dichte) {
        const liste = teile.map(t => ({ t, pw: t.fest || Math.round(Math.min(330, t.w * dichte)), ph: t.fest || Math.round(t.h * dichte) })).sort((a, b) => b.ph - a.ph || b.pw - a.pw);
        let x = 0, y = 0, zeile = 0;
        for (const p of liste) {
            if (x + p.pw + 2 * RAND > BILD) { x = 0; y += zeile; zeile = 0; }
            p.x = x + RAND; p.y = y + RAND; x += p.pw + 2 * RAND; zeile = Math.max(zeile, p.ph + 2 * RAND);
        }
        return y + zeile <= BILD ? liste : null;
    }
    let dichte = 1700, lage = packe(dichte);
    while (!lage) lage = packe(dichte *= 0.96);
    const uvs = {};
    lage.forEach(p => {
        const i = p.t.fest ? p.pw / 2 : 0.5;                 // Farbflächen: nur die Mitte
        uvs[p.t.n] = [(p.x + i) / BILD, 1 - (p.y + p.ph - i) / BILD, (p.x + p.pw - i) / BILD, 1 - (p.y + i) / BILD];
    });
    const etiketten = k.bild('sup-etiketten', BILD, BILD, (c) => {
        c.fillStyle = '#998f80'; c.fillRect(0, 0, BILD, BILD);
        lage.forEach(p => {
            c.save(); c.translate(p.x, p.y);
            c.beginPath(); c.rect(-RAND, -RAND, p.pw + 2 * RAND, p.ph + 2 * RAND); c.clip();
            p.t.male(c, p.pw, p.ph);
            c.restore();
        });
    });
    // Feld eines Etiketts als (u0, v0, u1, v1); teil: 'vorn', 'rand' oder 'deck' (einfarbige Ecke)
    function feld(name, teil = 'vorn') {
        if (teil === 'rand') return uvs[name + '|seite'] || uvs[name];
        if (teil === 'deck') { const f = uvs[name], u = f[0] + (f[2] - f[0]) * 0.012 + 0.001, v = f[3] - (f[3] - f[1]) * 0.012 - 0.001; return [u, v, u + 0.001, v + 0.0005]; }
        return uvs[name];
    }
    const fleck = (name) => uvs['#' + name];

    // ---------------- Frisches ----------------
    const FZ = 8, FPX = 256;
    const frischBild = k.bild('sup-frisch', BILD, BILD, (c) => {
        Object.values(MALE_FRISCH).forEach((male, i) => {
            c.save(); c.translate((i % FZ) * FPX, Math.floor(i / FZ) * FPX);
            c.beginPath(); c.rect(0, 0, FPX, FPX); c.clip();
            male(c);
            c.restore();
        });
    });
    function frischFeld(name) {
        const i = Object.keys(MALE_FRISCH).indexOf(name), e = 5 / BILD, d = 1 / FZ;
        return [(i % FZ) * d + e, 1 - Math.floor(i / FZ) * d - d + e, (i % FZ) * d + d - e, 1 - Math.floor(i / FZ) * d - e];
    }

    // Materialien: die der Ware rechnen die Eckenfarben mit; die nach außen gegebenen (matt …) nicht
    const stoffe = (vertexColors) => ({
        matt: new THREE.MeshStandardMaterial({ map: etiketten, roughness: 0.62, envMapIntensity: 0.9, vertexColors }),
        glanz: new THREE.MeshStandardMaterial({ map: etiketten, roughness: 0.24, metalness: 0.08, vertexColors }),
        frischGlanz: new THREE.MeshStandardMaterial({ map: frischBild, roughness: 0.46, envMapIntensity: 0.75, vertexColors }),
        frischMatt: new THREE.MeshStandardMaterial({ map: frischBild, roughness: 0.86, envMapIntensity: 0.8, vertexColors }),
    });
    const innen = stoffe(true), { matt, frischMatt, frischGlanz } = stoffe(false);

    // ---------------- Werkzeuge für Formen (auch für die Möbel) ----------------
    // (u, v) einer fertigen Form aus dem Bereich 0…1 in ein Feld schieben
    function inFeld(geo, f, vVon = 0, vBis = 1) {
        const uv = geo.attributes.uv;
        for (let i = 0; i < uv.count; i++) uv.setXY(i, f[0] + uv.getX(i) * (f[2] - f[0]), f[1] + (vVon + uv.getY(i) * (vBis - vVon)) * (f[3] - f[1]));
        return geo;
    }
    // Form aus einzelnen Flächen: [[Punkte…], [uv…]] – Vierecke und Dreiecke, außen gegen den Uhrzeigersinn
    function ausFlaechen(flaechen) {
        const pos = [], uv = [];
        flaechen.forEach(([p, t]) => {
            const ecken = p.length === 4 ? [0, 1, 2, 0, 2, 3] : [0, 1, 2];
            ecken.forEach(i => { pos.push(...p[i]); uv.push(...t[i]); });
        });
        const geo = new THREE.BufferGeometry();
        geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
        geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
        geo.computeVertexNormals();
        return geo;
    }
    function vereine(geos) {
        const t = geos.map(g => (g.index ? g.toNonIndexed() : g));
        const geo = new THREE.BufferGeometry();
        ['position', 'normal', 'uv'].forEach((name) => {
            const alle = new Float32Array(t.reduce((s, g) => s + g.attributes[name].array.length, 0));
            let ab = 0;
            t.forEach(g => { alle.set(g.attributes[name].array, ab); ab += g.attributes[name].array.length; });
            geo.setAttribute(name, new THREE.BufferAttribute(alle, name === 'uv' ? 2 : 3));
        });
        return geo;
    }

    // ---------------- Eigene Bauteile: Ecken mit Lage, Normale, Bildstelle und Helligkeit ----------------
    const teil = () => ({ p: [], n: [], t: [], c: [], i: [] });
    const ecke = (g, p, n, t, h) => { g.p.push(p[0], p[1], p[2]); g.n.push(n[0], n[1], n[2]); g.t.push(t[0], t[1]); g.c.push(h); return g.c.length - 1; };
    const glatt = (t) => { const x = Math.max(0, Math.min(1, t)); return x * x * (3 - 2 * x); };
    const fuss = (t) => 0.66 + 0.34 * glatt(t / 0.3);         // unten dunkler (Kontaktschatten)
    // Viereck (oder Dreieck) mit ebener Normale; hell: Zahl oder je Ecke
    function vier(g, p, t, hell = 1) {
        const a = p[0], b = p[1], d = p[p.length - 1];
        const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = d[0] - a[0], vy = d[1] - a[1], vz = d[2] - a[2];
        const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, l = Math.hypot(nx, ny, nz) || 1;
        const e = p.map((q, j) => ecke(g, q, [nx / l, ny / l, nz / l], t[j], Array.isArray(hell) ? hell[j] : hell));
        g.i.push(e[0], e[1], e[2]);
        if (p.length === 4) g.i.push(e[0], e[2], e[3]);
    }
    const uv4 = (f, v0 = 0, v1 = 1) => { const a = f[1] + v0 * (f[3] - f[1]), b = f[1] + v1 * (f[3] - f[1]); return [[f[0], a], [f[2], a], [f[2], b], [f[0], b]]; };
    const punkt = (f) => [(f[0] + f[2]) / 2, (f[1] + f[3]) / 2];

    // Was von einer Packung gebaut wird: 'voll' (einzeln hingelegt), 'vorn' (vorderste im Fach), 'hinten'
    // (nur was über die vorderen hinausschaut). oben: Deckfläche sichtbar, seiten: Seitenflächen nötig.
    function schachtel({ w, h, d, etikett }, art, oben, seiten) {
        const g = teil(), a = w / 2, t = d / 2, V = feld(etikett), R = feld(etikett, 'rand'), D = punkt(feld(etikett, 'deck'));
        const vorn = art !== 'hinten';
        const hoehen = h > 0.05 ? [0, 0.3, 1] : [0, 1];
        const bahn = (pa, pb, f, licht) => {
            for (let j = 0; j + 1 < hoehen.length; j++) {
                const y0 = hoehen[j], y1 = hoehen[j + 1];
                const h0 = licht * (hoehen.length > 2 ? fuss(y0) : 0.82), h1 = licht * (hoehen.length > 2 ? fuss(y1) : 1);
                vier(g, [[pa[0], y0 * h, pa[1]], [pb[0], y0 * h, pb[1]], [pb[0], y1 * h, pb[1]], [pa[0], y1 * h, pa[1]]], uv4(f, y0, y1), [h0, h0, h1, h1]);
            }
        };
        if (vorn) bahn([-a, t], [a, t], V, 1);
        if (art === 'voll') bahn([a, -t], [-a, -t], V, 0.9);
        if (seiten) { bahn([a, t], [a, -t], R, 0.74); bahn([-a, -t], [-a, t], R, 0.8); }
        if (oben) vier(g, [[-a, h, t], [a, h, t], [a, h, -t], [-a, h, -t]], [D, D, D, D], vorn ? [1, 1, 0.8, 0.8] : 0.78);
        return g;
    }
    // Papierbeutel (Mehl, Zucker, Salz): oben zusammengefaltet, unten etwas eingezogen
    function beutel({ w, h, d, etikett }, art, oben, seiten) {
        const g = teil(), a = w / 2, V = feld(etikett), R = feld(etikett, 'rand'), D = punkt(feld(etikett, 'deck'));
        const P = [[0, 0.9], [0.07, 1], [0.66, 1], [0.9, 0.36], [1, 0.32]].map(([y, z]) => [y, z * d / 2]);
        const licht = [0.68, 0.95, 1, 1.0, 0.82];
        for (let j = 0; j < 4; j++) {
            const [y0, z0] = P[j], [y1, z1] = P[j + 1], eng = j >= 2 ? 0.985 : 1;
            if (art !== 'hinten' || (oben && j >= 2)) vier(g, [[-a, y0 * h, z0], [a, y0 * h, z0], [a * eng, y1 * h, z1], [-a * eng, y1 * h, z1]], uv4(V, y0, y1), [licht[j], licht[j], licht[j + 1], licht[j + 1]]);
            if (art === 'voll') vier(g, [[a, y0 * h, -z0], [-a, y0 * h, -z0], [-a * eng, y1 * h, -z1], [a * eng, y1 * h, -z1]], uv4(V, y0, y1), 0.85);
            if (seiten) [1, -1].forEach(s => vier(g, [[s * a, y0 * h, s * z0], [s * a, y0 * h, -s * z0], [s * a * eng, y1 * h, -s * z1], [s * a * eng, y1 * h, s * z1]], uv4(R, y0, y1), 0.72 * (licht[j] + licht[j + 1]) / 2));
        }
        if (oben) { const [y, z] = P[4]; vier(g, [[-a * 0.985, y * h, z], [a * 0.985, y * h, z], [a * 0.985, y * h, -z], [-a * 0.985, y * h, -z]], [D, D, D, D], 0.9); }
        return g;
    }
    // Tetrapak mit Giebel und Schweißnaht
    function tetra({ w, h, d, etikett }, art, oben, seiten) {
        const g = teil(), a = w / 2, t = d / 2, h1 = h * 0.83, h2 = h * 0.95, V = feld(etikett), R = feld(etikett, 'rand'), vorn = art !== 'hinten';
        const mitte = (f) => [(f[0] + f[2]) / 2, f[3]];
        if (vorn) {
            vier(g, [[-a, 0, t], [a, 0, t], [a, h * 0.25, t], [-a, h * 0.25, t]], uv4(V, 0, 0.25), [0.66, 0.66, 0.98, 0.98]);
            vier(g, [[-a, h * 0.25, t], [a, h * 0.25, t], [a, h1, t], [-a, h1, t]], uv4(V, 0.25, 0.83), [0.98, 0.98, 1, 1]);
        }
        if (vorn || oben) vier(g, [[-a, h1, t], [a, h1, t], [a, h2, 0], [-a, h2, 0]], uv4(V, 0.83, 0.95), 1);
        if (oben || art === 'voll') vier(g, [[a, h1, -t], [-a, h1, -t], [-a, h2, 0], [a, h2, 0]], uv4(V, 0.83, 0.95), 0.74);
        if (vorn || oben) vier(g, [[-a, h2, 0], [a, h2, 0], [a, h, 0], [-a, h, 0]], uv4(V, 0.95, 1), 0.85);
        if (art === 'voll') vier(g, [[a, 0, -t], [-a, 0, -t], [-a, h1, -t], [a, h1, -t]], uv4(V, 0, 0.83), 0.85);
        if (seiten) [1, -1].forEach(s => {
            vier(g, [[s * a, 0, s * t], [s * a, 0, -s * t], [s * a, h1, -s * t], [s * a, h1, s * t]], uv4(R, 0, 0.83), [0.6, 0.6, 0.82, 0.82]);
            vier(g, [[s * a, h1, s * t], [s * a, h1, -s * t], [s * a, h2, 0]], [[R[0], R[3]], [R[2], R[3]], mitte(R)], 0.68);
        });
        return g;
    }
    // Eierkarton: schräge Schale, flacher Deckel mit zehn Höckern
    function eier({ w, h, d, etikett }, art, oben, seiten) {
        const g = teil(), a = w / 2, t = d / 2, V = feld(etikett), D = punkt(feld(etikett, 'deck')), P = punkt(fleck('pappe'));
        const y1 = h * 0.62, y2 = h * 0.76, ui = 0.9;
        const ring = [[ui, 0, 0.62], [1, y1, 1], [0.95, y2, 0.9]];
        const um = (s, y) => [[-a * s, y, t * s], [a * s, y, t * s], [a * s, y, -t * s], [-a * s, y, -t * s]];
        for (let j = 0; j < 2; j++) {
            const u = um(ring[j][0], ring[j][1]), o = um(ring[j + 1][0], ring[j + 1][1]), h0 = ring[j][2], h1 = ring[j + 1][2];
            const seite = (i, hell) => vier(g, [u[i], u[(i + 1) % 4], o[(i + 1) % 4], o[i]], j === 0 && i % 2 === 0 ? uv4(V) : [P, P, P, P], [h0 * hell, h0 * hell, h1 * hell, h1 * hell]);
            if (art !== 'hinten') seite(0, 1);
            if (art === 'voll') seite(2, 0.85);
            if (seiten) { seite(1, 0.8); seite(3, 0.85); }
        }
        if (oben) {
            vier(g, um(0.95, y2), [D, D, D, D], 0.86);
            if (art !== 'hinten') for (let i = 0; i < 5; i++) for (let j = 0; j < 2; j++) {
                const x = (i - 2) * w * 0.176, z = (j - 0.5) * d * 0.44, r = w * 0.074, q = d * 0.18;
                const e = [[x - r, y2, z + q], [x + r, y2, z + q], [x + r, y2, z - q], [x - r, y2, z - q]];
                for (let s = 0; s < 4; s++) vier(g, [e[s], e[(s + 1) % 4], [x, h, z]], [P, P, P], [0.8, 0.8, 1]);
            }
        }
        return g;
    }
    // Drehteil (Flaschen, Dosen, Gläser, Becher). Die Mitte des Etiketts zeigt nach vorn (+z).
    // baender: { r0, y0, r1, y1, uv, et (Etikett), v0, v1, hell }; deckel: { y, r, uv, hell }
    function drehteil(baender, deckel, seg, von, bis) {
        const g = teil();
        const licht = (w) => Math.min(1, 0.76 + 0.24 * Math.max(0, Math.cos(w)) - 0.08 * Math.sin(w));
        baender.forEach(b => {
            const dr = b.r1 - b.r0, dy = b.y1 - b.y0, l = Math.hypot(dr, dy) || 1, nr = dy / l, ny = -dr / l, f = b.uv;
            const va = f[1] + (b.v0 ?? 0) * (f[3] - f[1]), vb = f[1] + (b.v1 ?? 1) * (f[3] - f[1]);
            for (let i = 0; i < seg; i++) {
                const a0 = von + (bis - von) * i / seg, a1 = von + (bis - von) * (i + 1) / seg;
                const nr0 = Math.floor((a0 + a1) / 2 / Math.PI + 0.5);              // welche Hälfte: Etikett zweimal rundum
                const u = (w) => (b.et ? f[0] + (w / Math.PI + 0.5 - nr0) * (f[2] - f[0]) : (f[0] + f[2]) / 2);
                const P = (r, w, y) => [r * Math.sin(w), y, r * Math.cos(w)];
                const N = (w) => [nr * Math.sin(w), ny, nr * Math.cos(w)];
                const e0 = ecke(g, P(b.r0, a0, b.y0), N(a0), [u(a0), va], licht(a0) * b.hell[0]);
                const e1 = ecke(g, P(b.r0, a1, b.y0), N(a1), [u(a1), va], licht(a1) * b.hell[0]);
                const e2 = ecke(g, P(b.r1, a1, b.y1), N(a1), [u(a1), vb], licht(a1) * b.hell[1]);
                const e3 = ecke(g, P(b.r1, a0, b.y1), N(a0), [u(a0), vb], licht(a0) * b.hell[1]);
                g.i.push(e0, e1, e2, e0, e2, e3);
            }
        });
        (deckel || []).forEach(dk => {
            const t = punkt(dk.uv), m = ecke(g, [0, dk.y, 0], [0, 1, 0], t, 0.72);      // Mitte dunkler: wirkt wie ein Rand
            const n = Math.max(8, seg), ring = [];
            for (let i = 0; i < n; i++) { const w = i / n * Math.PI * 2; ring.push(ecke(g, [dk.r * Math.sin(w), dk.y, dk.r * Math.cos(w)], [0, 1, 0], t, 0.84 + 0.14 * Math.cos(w))); }
            for (let i = 0; i < n; i++) g.i.push(m, ring[i], ring[(i + 1) % n]);
        });
        return g;
    }
    function rundform(s, art, oben) {
        const { r, h, etikett } = s, voll = art === 'voll', hinten = art === 'hinten';
        const seg = voll ? 16 : hinten ? 4 : 6, weit = voll ? Math.PI : hinten ? Math.PI / 2 : Math.PI * 0.75;
        const dreh = (b, dk) => drehteil(b, oben ? dk : null, seg, -weit, weit);
        const E = feld(etikett);
        if (s.art === 'dose') {
            const M = fleck('metall');
            const b = hinten ? [{ r0: r, y0: 0, r1: r, y1: h, uv: E, et: true, hell: [0.6, 0.95] }] : [{ r0: r, y0: 0, r1: r, y1: h * 0.07, uv: M, hell: [0.5, 0.7] },
                { r0: r, y0: h * 0.07, r1: r, y1: h * 0.93, uv: E, et: true, hell: [0.74, 1] },
                { r0: r, y0: h * 0.93, r1: r * 0.94, y1: h, uv: M, hell: [1, 1] }];
            return dreh(b, [{ y: h, r: r * 0.94, uv: M }]);
        }
        if (s.art === 'becher') {
            const M = fleck('metall');
            const b = [{ r0: r * 0.78, y0: 0, r1: r * 0.96, y1: h * 0.88, uv: E, et: true, v0: 0, v1: 1, hell: [0.68, 1] },
                { r0: r, y0: h * 0.88, r1: r, y1: h, uv: fleck('weiss'), hell: [0.85, 1] }];
            return dreh(b, [{ y: h, r, uv: M }]);
        }
        if (s.art === 'glas') {
            const I = fleck(s.inhalt), D = fleck(s.deckel);
            const b = [{ r0: r, y0: h * 0.7, r1: r * 0.84, y1: h * 0.85, uv: I, hell: [0.9, 1] },
                { r0: r * 0.9, y0: h * 0.85, r1: r * 0.9, y1: h, uv: D, hell: [0.85, 1] }];
            if (hinten) b.unshift({ r0: r, y0: 0, r1: r, y1: h * 0.7, uv: E, et: true, hell: [0.6, 0.95] });
            else b.unshift({ r0: r * 0.93, y0: 0, r1: r, y1: h * 0.06, uv: I, hell: [0.55, 0.8] }, { r0: r, y0: h * 0.06, r1: r, y1: h * 0.7, uv: E, et: true, hell: [0.78, 1] });
            return dreh(b, [{ y: h, r: r * 0.9, uv: D }]);
        }
        const K = fleck(s.koerper), D = fleck(s.deckel), n = r * 0.34, { von, bis } = s;
        const b = [{ r0: r, y0: h * bis, r1: r, y1: h * 0.67, uv: K, hell: [1, 1] },
            { r0: r, y0: h * 0.67, r1: n, y1: h * 0.9, uv: K, hell: [1, 0.92] },
            { r0: n * 1.2, y0: h * 0.9, r1: n * 1.2, y1: h, uv: D, hell: [0.8, 1] }];
        b.unshift({ r0: r * 1.004, y0: h * von, r1: r * 1.004, y1: h * bis, uv: E, et: true, hell: [hinten ? 0.8 : 0.96, 1] });
        if (!hinten) b.unshift({ r0: r * 0.9, y0: 0, r1: r, y1: h * von, uv: K, hell: [0.55, 0.95] });
        return dreh(b, [{ y: h, r: n * 1.2, uv: D }]);
    }
    const BAU = { schachtel, beutel, tetra, eier };

    const GLANZ = new Set(['voda', 'voda5', 'maslo_p', 'goroshek', 'kukuruza', 'sgushchenka', 'varenye', 'myod', 'ogurtsy_m', 'kofe', 'kvas', 'limonad', 'kompot', 'moloko2', 'ryazhenka', 'smetana', 'yogurt', 'yogurt2', 'maslo_s', 'shokolad', 'shokolad2']);

    // --- Frisches: fein = einzeln in der Hand, auf der Theke; sonst die sparsame Fassung für Kisten ---
    // Form von three.js übernehmen: Bildstelle ins Feld schieben, unten abdunkeln
    function ausThree(geo, feldName, { unten = 0.6, g = teil() } = {}) {
        const f = frischFeld(feldName), P = geo.attributes.position, N = geo.attributes.normal, T = geo.attributes.uv, I = geo.index;
        geo.computeBoundingBox();
        const y0 = geo.boundingBox.min.y, hoch = geo.boundingBox.max.y - y0 || 1, ab = g.c.length;
        for (let i = 0; i < P.count; i++) {
            const h = unten + (1 - unten) * glatt((P.getY(i) - y0) / hoch / 0.75);
            ecke(g, [P.getX(i), P.getY(i), P.getZ(i)], [N.getX(i), N.getY(i), N.getZ(i)], [f[0] + T.getX(i) * (f[2] - f[0]), f[1] + T.getY(i) * (f[3] - f[1])], h);
        }
        const n = I ? I.count : P.count, ort = (i) => (I ? I.getX(i) : i);
        const gleich = (a, b) => Math.abs(P.getX(a) - P.getX(b)) + Math.abs(P.getY(a) - P.getY(b)) + Math.abs(P.getZ(a) - P.getZ(b)) < 1e-5;
        for (let i = 0; i < n; i += 3) {
            const a = ort(i), b = ort(i + 1), c = ort(i + 2);
            if (!gleich(a, b) && !gleich(b, c) && !gleich(a, c)) g.i.push(ab + a, ab + b, ab + c);
        }
        geo.dispose();
        return g;
    }
    // Kugelförmiges; sparsam ohne die Unterseite (liegt nie oben). beule: unregelmäßige Oberfläche
    function kugel(fein, r, name, sx = 1, sy = 1, sz = 1, { beule = 0, ws = 7, hs = 4 } = {}) {
        const geo = new THREE.SphereGeometry(r, fein ? 18 : ws, fein ? 12 : hs, 0, Math.PI * 2, 0, fein ? Math.PI : Math.PI * 0.76);
        if (beule) {
            const p = geo.attributes.position;
            for (let i = 0; i < p.count; i++) {
                const x = p.getX(i), y = p.getY(i), z = p.getZ(i), q = 1 + beule * Math.sin(x / r * 5 + 1) * Math.sin(y / r * 4 + 2) * Math.sin(z / r * 4.5);
                p.setXYZ(i, x * q, y * q, z * q);
            }
        }
        geo.scale(sx, sy, sz);
        if (beule) geo.computeVertexNormals();
        return ausThree(geo, name);
    }
    // Drehkörper aus einem Umriss [[r, y], …], liegend wenn gewünscht; rippen: Buckel rundum
    function dreher(fein, umriss, name, { seg = 6, liegend = false, rippen = 0, knapp = null } = {}) {
        const punkte = fein ? umriss : knapp ? knapp.map(i => umriss[i]) : umriss;
        const geo = new THREE.LatheGeometry(punkte.map(([r, y]) => new THREE.Vector2(r, y)), fein ? 16 : seg);
        if (rippen) {
            const p = geo.attributes.position;
            for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), q = 1 + rippen * Math.cos(4 * Math.atan2(x, z)); p.setXYZ(i, x * q, p.getY(i), z * q); }
            geo.computeVertexNormals();
        }
        if (liegend) geo.rotateZ(Math.PI / 2);
        return ausThree(geo, name);
    }
    function bananen(fein) {
        const g = teil(), f = frischFeld('banane'), L = fein ? 10 : 5, R = fein ? 8 : 5, zahl = fein ? 5 : 3;
        const kurve = new THREE.CatmullRomCurve3([new THREE.Vector3(-0.085, 0.05, 0), new THREE.Vector3(-0.05, 0.012, 0), new THREE.Vector3(0.01, 0, 0), new THREE.Vector3(0.07, 0.022, 0), new THREE.Vector3(0.095, 0.05, 0)]);
        const dick = (t) => (fein ? 0.0175 : 0.019) * (0.42 + 0.58 * Math.sin(Math.PI * Math.min(0.97, Math.max(0.03, t * 0.94 + 0.02))) ** 0.45);
        const auf = new THREE.Vector3(), quer = new THREE.Vector3(0, 0, 1), dreh = new THREE.Euler();
        for (let b = 0; b < zahl; b++) {
            const lage = (b - (zahl - 1) / 2) * (4 / (zahl - 1)) * 0.5, ab = g.c.length, hell = 0.9 + 0.1 * ((b * 3) % 4) / 3;
            dreh.set(lage * 0.66, 0, 0);
            for (let i = 0; i <= L; i++) {
                const t = i / L, m = kurve.getPoint(t), tan = kurve.getTangent(t);
                auf.crossVectors(quer, tan).normalize();
                for (let j = 0; j <= R; j++) {
                    const w = j / R * Math.PI * 2 + Math.PI / 4, n = new THREE.Vector3().addScaledVector(auf, Math.cos(w)).addScaledVector(quer, Math.sin(w));
                    const p = m.clone().addScaledVector(n, dick(t)).applyEuler(dreh);
                    n.applyEuler(dreh);
                    ecke(g, [p.x, p.y + 0.017, p.z + lage * 0.028], [n.x, n.y, n.z], [f[0] + j / R * (f[2] - f[0]), f[1] + t * (f[3] - f[1])], hell * (n.y > 0 ? 1 : 0.68));
                }
            }
            for (let i = 0; i < L; i++) for (let j = 0; j < R; j++) {
                const a = ab + i * (R + 1) + j, c = a + R + 1;
                g.i.push(a, a + 1, c, a + 1, c + 1, c);
            }
        }
        return g;
    }
    // Kastenbrot: gewölbter Querschnitt, abgerundete Enden
    function laib(fein) {
        const g = teil(), f = frischFeld('brot'), R = fein ? 12 : 8;
        const Z = [[-0.11, 0.5], [-0.102, 0.82], [-0.08, 0.97], [0, 1], [0.08, 0.97], [0.102, 0.82], [0.11, 0.5]];
        const quer = (j, s) => { const w = Math.PI * j / R, c = Math.cos(w), si = Math.sin(w); return [-0.055 * Math.sign(c) * Math.abs(c) ** 0.55 * (0.5 + 0.5 * s), 0.11 * si ** 0.6 * (0.55 + 0.45 * s)]; };
        Z.forEach(([z, s], i) => {
            for (let j = 0; j <= R; j++) {
                const [x, y] = quer(j, s), l = Math.hypot(x / 0.055, y / 0.11 - 0.3) || 1, ende = Math.abs(z) > 0.09 ? Math.sign(z) * 0.6 : 0;
                const n = [x / 0.055 / l, (y / 0.11 - 0.3) / l, ende], nl = Math.hypot(...n);
                ecke(g, [x, y, z], n.map(v => v / nl), [f[0] + j / R * (f[2] - f[0]), f[1] + (z + 0.11) / 0.22 * (f[3] - f[1])], 0.6 + 0.4 * glatt(y / 0.09));
            }
            if (i) for (let j = 0; j < R; j++) { const b = g.c.length - (R + 1) + j, a = b - (R + 1); g.i.push(a, b, a + 1, a + 1, b, b + 1); }
        });
        [[0, -1], [Z.length - 1, 1]].forEach(([i, sn]) => {          // Anschnittseiten
            const [z, s] = Z[i], ab = g.c.length;
            for (let j = 0; j <= R; j++) { const [x, y] = quer(j, s); ecke(g, [x, y, z], [0, 0, sn], [f[0] + (0.1 + 0.2 * j / R) * (f[2] - f[0]), f[1] + (0.3 + y * 2) * (f[3] - f[1])], 0.65 + 0.3 * glatt(y / 0.08)); }
            for (let j = 1; j < R; j++) g.i.push(ab, sn > 0 ? ab + j + 1 : ab + j, sn > 0 ? ab + j : ab + j + 1);
        });
        return g;
    }
    // Scheibe (Achse y): Schnittfläche rund aus dem Feld, Rand rundum
    function scheibe(r, d, schnitt, rand, seg = 20, y0 = -d / 2, nurDeckel = false, g = teil()) {
        const S = frischFeld(schnitt), R = frischFeld(rand), y1 = y0 + d;
        const t = (w, q) => [S[0] + (0.5 + q * Math.sin(w)) * (S[2] - S[0]), S[1] + (0.5 - q * Math.cos(w)) * (S[3] - S[1])];
        [[y1, 1], [y0, -1]].forEach(([y, sn]) => {
            if (nurDeckel && sn < 0) return;
            const m = ecke(g, [0, y, 0], [0, sn, 0], t(0, 0), 1), ab = g.c.length;
            for (let i = 0; i <= seg; i++) { const w = i / seg * Math.PI * 2; ecke(g, [r * Math.sin(w), y, r * Math.cos(w)], [0, sn, 0], t(w, 0.49), 0.95); }
            for (let i = 0; i < seg; i++) g.i.push(m, sn > 0 ? ab + i : ab + i + 1, sn > 0 ? ab + i + 1 : ab + i);
        });
        if (!nurDeckel) for (let i = 0; i < seg; i++) {
            const a0 = i / seg * Math.PI * 2, a1 = (i + 1) / seg * Math.PI * 2;
            const e = [[a0, y0, 0], [a1, y0, 0], [a1, y1, 1], [a0, y1, 1]].map(([w, y, v], j) => ecke(g, [r * Math.sin(w), y, r * Math.cos(w)], [Math.sin(w), 0, Math.cos(w)], [R[0] + (w / (Math.PI * 2)) * (R[2] - R[0]), R[1] + (0.1 + 0.8 * v) * (R[3] - R[1])], j < 2 ? 0.72 : 0.95));
            g.i.push(e[0], e[1], e[2], e[0], e[2], e[3]);
        }
        return g;
    }
    // Teil kippen (Scheiben stehen quer zur x-Achse) und stauchen
    function kippe(g, winkel, sy = 1) {
        const c = Math.cos(winkel), s = Math.sin(winkel);
        for (let i = 0; i < g.c.length; i++) [g.p, g.n].forEach((a, nr) => {
            const x = a[i * 3], y = a[i * 3 + 1], f = nr ? 1 / sy : sy;
            a[i * 3] = c * x - s * y; a[i * 3 + 1] = (s * x + c * y) * f;
        });
        return g;
    }
    function kaesekeil() {              // Tortenstück vom Laib: Schnittflächen mit Löchern, Rinde außen
        const S = frischFeld('kaese'), R = frischFeld('kaeserinde'), r = 0.16, h = 0.09, w = 0.5;
        const p = (a, y) => [Math.sin(a) * r, y, Math.cos(a) * r - r / 2];
        const m0 = [0, 0, -r / 2], m1 = [0, h, -r / 2], g = teil();
        const stufe = [0.7, 0.7, 1, 1];
        vier(g, [m0, p(-w, 0), p(-w, h), m1], uv4(S), stufe);
        vier(g, [p(w, 0), m0, m1, p(w, h)], uv4(S), stufe);
        vier(g, [p(-w, 0), p(0, 0), p(0, h), p(-w, h)], uv4(R), stufe);
        vier(g, [p(0, 0), p(w, 0), p(w, h), p(0, h)], uv4(R), stufe);
        [[-w, 0], [0, w]].forEach(([a, b]) => vier(g, [m1, p(a, h), p(b, h)], [[S[0], S[1]], [S[2], S[1]], [S[2], S[3]]]));
        return g;
    }
    function kaeseblock() {
        const g = teil(), S = frischFeld('kaese'), R = frischFeld('kaeserinde'), a = 0.1, h = 0.08, t = 0.05, st = [0.68, 0.68, 1, 1];
        vier(g, [[-a, 0, t], [a, 0, t], [a, h, t], [-a, h, t]], uv4(S), st);
        vier(g, [[a, 0, -t], [-a, 0, -t], [-a, h, -t], [a, h, -t]], uv4(R), st);
        vier(g, [[a, 0, t], [a, 0, -t], [a, h, -t], [a, h, t]], uv4(S), st);
        vier(g, [[-a, 0, -t], [-a, 0, t], [-a, h, t], [-a, h, -t]], uv4(R), st);
        vier(g, [[-a, h, t], [a, h, t], [a, h, -t], [-a, h, -t]], uv4(R));
        return g;
    }
    const wurstUmriss = (r, l) => [[0.001, -l / 2], [r * 0.7, -l / 2 + r * 0.25], [r, -l / 2 + r * 0.9], [r, l / 2 - r * 0.9], [r * 0.7, l / 2 - r * 0.25], [0.001, l / 2]];
    const wurst = (fein, r, name) => dreher(fein, wurstUmriss(r, 0.3), name, { seg: 8, liegend: true });
    const FRISCHES = {
        apfel: [(f) => kugel(f, 0.038, 'apfel', 1, 0.9, 1), 1], apfelgruen: [(f) => kugel(f, 0.038, 'apfelgruen', 1, 0.9, 1), 1],
        banane: [bananen, 0],
        zitrone: [(f) => dreher(f, [[0.001, -0.05], [0.012, -0.044], [0.027, -0.025], [0.0325, 0], [0.027, 0.025], [0.012, 0.044], [0.001, 0.05]], 'zitrone', { liegend: true, knapp: [0, 2, 3, 4, 6] }), 0],
        tomate: [(f) => kugel(f, 0.036, 'tomate', 1, 0.82, 1), 1],
        gurke: [(f) => dreher(f, [[0.001, -0.085], [0.015, -0.076], [0.019, -0.045], [0.02, 0.045], [0.015, 0.076], [0.001, 0.085]], 'gurke', { liegend: true }), 1],
        kartoffel: [(f) => kugel(f, 0.04, 'kartoffel', 1.28, 0.85, 0.95, { beule: 0.08 }), 0],
        zwiebel: [(f) => dreher(f, [[0.001, -0.032], [0.027, -0.022], [0.0338, 0], [0.026, 0.022], [0.007, 0.038], [0.003, 0.052]], 'zwiebel', { seg: 6, knapp: [0, 1, 2, 3, 4, 5] }), 0],
        moehre: [(f) => dreher(f, [[0.001, -0.09], [0.008, -0.068], [0.015, 0.02], [0.017, 0.074], [0.009, 0.088], [0.001, 0.09]], 'moehre', { seg: 5, liegend: true, knapp: [0, 1, 3, 4, 5] }), 0],
        kohl: [(f) => kugel(f, 0.1, 'kohl', 1, 0.9, 1, { beule: 0.05, ws: 14, hs: 8 }), 0],
        orange: [(f) => kugel(f, 0.041, 'orange'), 0],
        birne: [(f) => dreher(f, [[0.001, -0.045], [0.028, -0.036], [0.0345, -0.012], [0.029, 0.01], [0.018, 0.033], [0.012, 0.047], [0.003, 0.054]], 'birne', { seg: 7, knapp: [0, 1, 2, 4, 6] }), 0],
        paprika: [(f) => dreher(f, [[0.001, -0.036], [0.026, -0.04], [0.0368, -0.012], [0.036, 0.024], [0.022, 0.042], [0.005, 0.037], [0.004, 0.055]], 'paprika', { seg: 8, rippen: 0.09, knapp: [0, 1, 2, 3, 4, 6] }), 1],
        melone: [(f) => kugel(f, 0.15, 'melone', 1, 0.95, 1.12, { ws: 12, hs: 7 }), 1],
        laib: [(f) => laib(f), 0],
        baton: [(f) => {
            const geo = new THREE.LatheGeometry([[0.001, -0.15], [0.028, -0.14], [0.042, -0.1], [0.045, 0], [0.042, 0.1], [0.028, 0.14], [0.001, 0.15]].map(([r, y]) => new THREE.Vector2(r, y)), f ? 14 : 8);
            geo.rotateZ(Math.PI / 2); geo.rotateY(Math.PI / 2); geo.scale(1, 0.75, 1); geo.translate(0, 0.034, 0);
            return ausThree(geo, 'baton');
        }, 0],
        kaeselaib: [() => {
            const geo = new THREE.LatheGeometry([[0.153, 0], [0.16, 0.014], [0.16, 0.076], [0.153, 0.09]].map(([r, y]) => new THREE.Vector2(r, y)), 22);
            return scheibe(0.153, 0.09, 'kaeserinde', 'kaeserinde', 22, 0, true, ausThree(geo, 'kaeserinde', { unten: 0.68 }));
        }, 0],
        kaesekeil: [kaesekeil, 0],
        kaeseblock: [kaeseblock, 0],
        wurst: [(f) => wurst(f, 0.045, 'wurstrosa'), 1],
        wurstschnitt: [() => kippe(scheibe(0.0445, 0.004, 'wurstschnitt', 'wurstrosa'), Math.PI / 2), 0],
        salami: [(f) => wurst(f, 0.023, 'wurstdunkel'), 0],
        schinken: [() => {
            const geo = new THREE.LatheGeometry([[0.001, -0.12], [0.038, -0.113], [0.066, -0.092], [0.085, -0.04], [0.083, 0.04], [0.081, 0.1]].map(([r, y]) => new THREE.Vector2(r, y)), 16);
            const g = ausThree(geo, 'schinken');
            scheibe(0.081, 0.001, 'schinkenschnitt', 'schinken', 16, 0.099, true, g);
            return kippe(g, -Math.PI / 2, 0.72);
        }, 0],
        schinkenschnitt: [() => kippe(scheibe(0.085, 0.004, 'schinkenschnitt', 'schinken'), Math.PI / 2, 0.72), 0],
        ei: [(f) => dreher(f, [[0.001, -0.027], [0.014, -0.02], [0.02, -0.004], [0.017, 0.014], [0.009, 0.026], [0.001, 0.029]], 'ei', { seg: 8 }), 0],
    };
    const GRUND = { apfel: 0xa82a1c, apfelgruen: 0x88a438, banane: 0xc8a42c, zitrone: 0xd4b420, tomate: 0xb02416, gurke: 0x3c6a26, kartoffel: 0x96703e, zwiebel: 0xb07426, moehre: 0xc46212, orange: 0xd06c0e, birne: 0xa89c36, paprika: 0x8a3a18 };

    // ---------------- Lager ----------------
    const formen = {}, plaetze = {};
    function form(sorte, art = 'voll', oben = true, seiten = true) {
        const key = `${sorte}|${art}|${+oben}${+seiten}`;
        if (formen[key]) return formen[key];
        const s = SORTEN[sorte];
        let g, stoff;
        if (s) {
            g = s.r !== undefined ? rundform(s, art, oben) : BAU[s.art](s, art, oben, seiten);
            stoff = GLANZ.has(sorte) ? 'glanz' : 'matt';
        } else {
            const [bau, glanz] = FRISCHES[sorte];
            g = bau(art === 'voll');
            stoff = glanz ? 'frischGlanz' : 'frischMatt';
        }
        return formen[key] = { g, stoff };
    }
    // als BufferGeometry (für Einzelstücke: Korb, Kassenband)
    const fertig = {};
    function alsGeometrie(sorte) {
        if (fertig[sorte]) return fertig[sorte];
        const { g, stoff } = form(sorte);
        const geo = new THREE.BufferGeometry();
        geo.setAttribute('position', new THREE.Float32BufferAttribute(g.p, 3));
        geo.setAttribute('normal', new THREE.Float32BufferAttribute(g.n, 3));
        geo.setAttribute('uv', new THREE.Float32BufferAttribute(g.t, 2));
        geo.setAttribute('color', new THREE.Float32BufferAttribute(g.c.flatMap(h => [h, h, h]), 3));
        geo.setIndex(g.i);
        geo.computeBoundingBox();
        return fertig[sorte] = { geo, mat: innen[stoff] };
    }
    const masseListe = {};
    function masse(sorte) {
        if (masseListe[sorte]) return masseListe[sorte];
        const s = SORTEN[sorte];
        if (s) {
            const r = s.r !== undefined ? 2 * s.r * (s.art === 'flasche' ? 1.004 : 1) : 0;
            return masseListe[sorte] = { w: r || s.w, h: s.h, d: r || s.d, unten: 0 };
        }
        const b = alsGeometrie(sorte).geo.boundingBox;
        return masseListe[sorte] = { w: b.max.x - b.min.x, h: b.max.y - b.min.y, d: b.max.z - b.min.z, unten: b.min.y };
    }
    // platz: { x, y, z, ry, rx, rz, s | sx sy sz, farbe } oder { m: Matrix4 }; dazu (neu) hell: Helligkeit 0…1,
    // art: 'voll' | 'vorn' | 'hinten', oben, seiten (nur Packungen: was davon gebaut wird)
    const lege = (sorte, platz) => { (plaetze[sorte] = plaetze[sorte] || []).push(platz); };
    const alle = () => plaetze;               // für die Prüfung „kommt das richtige Wort?“
    const einzeln = (sorte) => { const f = alsGeometrie(sorte); return new THREE.Mesh(f.geo, f.mat); };

    const zufall = (() => { let s = 20261206; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })();
    // Regalfach füllen. o: Anfang der Vorderkante [x, y, z]; lang: Länge; entlang/hinein: Richtungen am Boden
    // (Einheitsvektoren [x, z]); reihen nach hinten, stapel nach oben; luecke: Anteil fehlender Packungen vorn
    function fach(sorte, o, lang, entlang, hinein, { reihen = 2, stapel = 1, abstand = 0.006, luecke = 0.06, tiefe = 0.4, dreh = 0 } = {}) {
        const m = masse(sorte);
        const n = Math.max(1, Math.floor((lang + abstand) / (m.w + abstand)));
        const rest = lang - n * m.w - (n - 1) * abstand;
        const ry = Math.atan2(-hinein[0], -hinein[1]) + dreh;
        const r = Math.min(reihen, Math.max(1, Math.floor(tiefe / (m.d + 0.004))));
        const licht = 0.9 + 0.1 * Math.min(1, o[1] / 1.4);            // untere Böden etwas dunkler
        for (let i = 0; i < n; i++) {
            const fehlt = zufall() < luecke;            // vorn hat schon jemand zugegriffen
            const erste = fehlt && r > 1 ? 1 : 0;
            if (fehlt && r === 1) continue;
            for (let j = erste; j < r; j++) for (let s = 0; s < stapel; s++) {
                const a = rest / 2 + i * (m.w + abstand) + m.w / 2, t = 0.012 + m.d / 2 + j * (m.d + 0.004) + (zufall() - 0.5) * 0.006;
                const kopf = o[1] + (s + 1) * m.h, sicht = s === stapel - 1 && kopf < 1.62;       // Deckfläche nur unter Augenhöhe
                const art = j === erste ? 'vorn' : 'hinten';
                const rundflasche = SORTEN[sorte] && SORTEN[sorte].art === 'flasche';
                const winkel = (zufall() - 0.5) * 0.07;
                // hinten und verdeckt: gar nicht bauen
                if (art === 'hinten' && !rundflasche && (j > erste + (m.d < 0.03 ? 3 : 2) || (!sicht && !(s === stapel - 1 && SORTEN[sorte] && SORTEN[sorte].art === 'glas')))) continue;
                if (art === 'hinten' && rundflasche && j > erste + 1) continue;
                lege(sorte, { x: o[0] + entlang[0] * a + hinein[0] * t, y: o[1] + s * m.h - m.unten, z: o[2] + entlang[1] * a + hinein[1] * t, ry: ry + winkel,
                    art, oben: sicht || s === stapel - 1 && !!SORTEN[sorte] && SORTEN[sorte].r !== undefined, seiten: art === 'vorn' || i === 0 || i === n - 1,
                    hell: licht * (1 - 0.17 * (j - erste)) * (j > erste ? 0.94 : 1) * (0.95 + zufall() * 0.05) });
            }
        }
    }
    // Haufen runder Dinge in einer Kiste: m = Lage der Kiste (Matrix4), w × d Innenmaß, lagen übereinander.
    // Von den unteren Lagen wird nur gebaut, was hervorschaut; darunter liegt ein dunkler Grund derselben Frucht.
    const hm = new THREE.Matrix4(), hq = new THREE.Quaternion(), he = new THREE.Euler(), hp = new THREE.Vector3(), hs = new THREE.Vector3(1, 1, 1);
    function haufen(sorte, m, w, d, { lagen = 2, eng = 1, rund = true, streu = 0.25, farben } = {}) {
        const ms = masse(sorte), a = Math.max(ms.w, ms.d) * eng, hoch = ms.h * 0.78;
        const schichten = [];
        for (let l = 0; l < lagen; l++) {
            const ein = l * a * 0.45, nx = Math.max(1, Math.floor((w - 2 * ein) / a)), nz = Math.max(1, Math.floor((d - 2 * ein) / (a * (rund ? 0.88 : 0.5))));
            const schicht = [];
            for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) {
                if (l && zufall() < 0.16) continue;
                schicht.push({ x: -w / 2 + ein + (i + 0.5 + (j % 2 ? 0.25 : -0.25) + (zufall() - 0.5) * streu) * (w - 2 * ein) / nx, z: -d / 2 + ein + (j + 0.5 + (zufall() - 0.5) * streu) * (d - 2 * ein) / nz,
                    ry: rund ? zufall() * 6.3 : (zufall() - 0.5) * 0.9, rx: (zufall() - 0.5) * (rund ? 0.9 : 0.25), rz: (zufall() - 0.5) * (rund ? 0.9 : 0.2), s: 0.9 + zufall() * 0.2,
                    hell: rund ? 0.86 + zufall() * 0.14 : 0.66 + zufall() * 0.34, farbe: farben ? farben[Math.floor(zufall() * farben.length)] : undefined });
            }
            schichten.push(schicht);
        }
        const gross = ms.h > 0.12, weit = a * (rund ? 0.66 : 0.5);
        schichten.forEach((schicht, l) => {
            const darueber = schichten[l + 1];
            schicht.forEach(q => {
                const rein = (l + 1) * a * 0.45 + a * 0.55, innen2 = Math.abs(q.x) < w / 2 - rein && Math.abs(q.z) < d / 2 - rein;
                if (darueber && !gross && (innen2 || l === 0) && darueber.some(o => Math.hypot(o.x - q.x, (o.z - q.z) * (rund ? 1 : 1.6)) < weit)) return;
                // in der Mitte höher aufgeschüttet als am Rand
                const berg = gross ? 0 : hoch * 0.75 * (l / Math.max(1, lagen - 1)) * Math.max(0, 1 - (2 * q.x / w) ** 2) * Math.max(0, 1 - (2 * q.z / d) ** 2);
                hp.set(q.x, l * hoch + berg - ms.unten + 0.004, q.z);
                he.set(q.rx, q.ry, q.rz);
                hm.compose(hp, hq.setFromEuler(he), hs.set(q.s, q.s, q.s)).premultiply(m);
                lege(sorte, { m: hm.clone(), art: 'kiste', farbe: q.farbe, hell: q.hell * (0.62 + 0.38 * (l + 1) / lagen) });
            });
        });
        if (!gross) {
            const y = Math.max(0.02, (lagen - 1) * hoch - hoch * 0.55);
            hp.set(0, y, 0);
            hm.compose(hp, hq.identity(), hs.set(w - 0.03 - a * 0.9, 1, d - 0.03 - a * 0.9)).premultiply(m);
            lege(sorte, { m: hm.clone(), grund: true, farbe: GRUND[sorte] || 0x8a6a40, hell: 0.85 });
        }
    }
    const grundForm = {};
    function grund() {                        // ebene Fläche 1 × 1: verschattetes Obst darunter (Farbe je Sorte)
        if (grundForm.g) return grundForm;
        const g = teil();
        vier(g, [[-0.5, 0, 0.5], [0.5, 0, 0.5], [0.5, 0, -0.5], [-0.5, 0, -0.5]], uv4(frischFeld('grund')));
        grundForm.g = g; grundForm.stoff = 'frischMatt';
        return grundForm;
    }

    // ---------------- Alles Gesammelte in die Szene stellen ----------------
    // Ein Netz je Ladenbereich und Material: Was nicht im Blick ist, wird nicht gezeichnet.
    const bereich = (x, z) => `${Math.floor((x + 11) / 4.4)},${Math.floor((z + 8) / 5.34)}`;
    function einraeumen() {
        let anzahl = 0;
        const netze = {}, lm = new THREE.Matrix4(), lq = new THREE.Quaternion(), le = new THREE.Euler(), lp = new THREE.Vector3(), ls = new THREE.Vector3(), nm = new THREE.Matrix3(), farbe = new THREE.Color();
        Object.entries(plaetze).forEach(([sorte, liste]) => {
            liste.forEach((p) => {
                const f = p.grund ? grund(sorte) : form(sorte, p.art || 'voll', p.oben !== false, p.seiten !== false);
                if (!p.grund) anzahl++;
                if (!f.g.i.length) return;
                const m = p.m || lm.compose(lp.set(p.x, p.y, p.z), lq.setFromEuler(le.set(p.rx || 0, p.ry || 0, p.rz || 0, 'YXZ')), ls.set(p.sx || p.s || 1, p.sy || p.s || 1, p.sz || p.s || 1));
                const e = m.elements;
                const key = `${f.stoff}|${bereich(e[12], e[14])}`;
                (netze[key] = netze[key] || { stoff: f.stoff, liste: [], ecken: 0, idx: 0 }).liste.push([f.g, e.slice(), p.farbe, p.hell ?? 1]);
                netze[key].ecken += f.g.c.length;
                netze[key].idx += f.g.i.length;
            });
        });
        Object.values(netze).forEach((z) => {
            const pos = new Float32Array(z.ecken * 3), nor = new Int8Array(z.ecken * 3), uv = new Uint16Array(z.ecken * 2), col = new Uint8Array(z.ecken * 3), idx = new Uint32Array(z.idx);
            let v = 0, ii = 0;
            z.liste.forEach(([g, e, ton, hell]) => {
                if (ton !== undefined) farbe.set(ton); else farbe.setRGB(1, 1, 1);
                nm.setFromMatrix4(lm.fromArray(e)).invert().transpose();
                const N = nm.elements, ab = v;
                for (let i = 0; i < g.c.length; i++, v++) {
                    const x = g.p[i * 3], y = g.p[i * 3 + 1], w = g.p[i * 3 + 2];
                    pos[v * 3] = e[0] * x + e[4] * y + e[8] * w + e[12];
                    pos[v * 3 + 1] = e[1] * x + e[5] * y + e[9] * w + e[13];
                    pos[v * 3 + 2] = e[2] * x + e[6] * y + e[10] * w + e[14];
                    const a = g.n[i * 3], b = g.n[i * 3 + 1], c = g.n[i * 3 + 2];
                    const nx = N[0] * a + N[3] * b + N[6] * c, ny = N[1] * a + N[4] * b + N[7] * c, nz = N[2] * a + N[5] * b + N[8] * c, l = 127 / (Math.hypot(nx, ny, nz) || 1);
                    nor[v * 3] = nx * l; nor[v * 3 + 1] = ny * l; nor[v * 3 + 2] = nz * l;
                    uv[v * 2] = g.t[i * 2] * 65535; uv[v * 2 + 1] = g.t[i * 2 + 1] * 65535;
                    const h = Math.min(1, g.c[i] * hell) * 255;
                    col[v * 3] = farbe.r * h; col[v * 3 + 1] = farbe.g * h; col[v * 3 + 2] = farbe.b * h;
                }
                for (let i = 0; i < g.i.length; i++) idx[ii++] = ab + g.i[i];
            });
            const geo = new THREE.BufferGeometry();
            geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
            geo.setAttribute('normal', new THREE.BufferAttribute(nor, 3, true));
            geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2, true));
            geo.setAttribute('color', new THREE.BufferAttribute(col, 3, true));
            geo.setIndex(new THREE.BufferAttribute(idx, 1));
            geo.computeBoundingSphere();
            const netz = new THREE.Mesh(geo, innen[z.stoff]);
            netz.castShadow = false; netz.receiveShadow = true;
            netz.userData.einzeln = true;
            k.szene.add(netz);
        });
        return anzahl;
    }
    return { alle, fach, haufen, lege, masse, einzeln, einraeumen, zufall, frischFeld, inFeld, ausFlaechen, vereine, frischBild, frischMatt, frischGlanz, etiketten, feld, matt };
}
