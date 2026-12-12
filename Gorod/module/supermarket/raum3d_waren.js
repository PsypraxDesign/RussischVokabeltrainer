// Supermarkt in 3D – die Ware: Verpackungen mit gemalten Etiketten, Obst und Gemüse, Brot, Käse und Wurst.
// Alles Gemalte liegt auf zwei großen Bildern (Etiketten, Frisches); jede Sorte ist ein Zeichenaufruf,
// egal wie oft sie im Regal steht. Marken sind erfunden – auf den Packungen steht nur, was drin ist.

const Z = 8, PX = 256, GANZ = Z * PX;          // 8 × 8 Felder je Bild
const VORN = 176 / PX;                          // links im Feld die Schauseite, rechts der schmale Rand

// ------------------------------------------------------------------ Etiketten (Feld für Feld gemalt)
// g: Grundfarbe(n) oben/unten · band: Farbstreifen · t: Name · u: Zusatz · m: Menge · bild: kleines Zeichen
const ETIKETTEN = {
    chay: { g: ['#1f5c44', '#113526'], band: '#d9b65c', t: 'ЧАЙ', u: 'чёрный', m: '100 пакетиков', bild: 'tasse', ufg: '#2a2110' },
    chay2: { g: ['#8f1d22', '#5c1014'], band: '#f0d9a0', t: 'ЧАЙ', u: 'с бергамотом', m: '25 пакетиков', bild: 'tasse', ufg: '#4a1a10' },
    chay3: { g: ['#9bc56a', '#5f9440'], band: '#f4f1dc', t: 'ЧАЙ', u: 'зелёный', m: '25 пакетиков', bild: 'blatt', ufg: '#2f5a1c' },
    sok: { g: ['#ffb238', '#f07a1a'], band: '#ffffff', t: 'СОК', u: 'апельсиновый', m: '1 л', bild: 'orange', ufg: '#d0600a' },
    sok2: { g: ['#b9dc6a', '#6fae35'], band: '#ffffff', t: 'СОК', u: 'яблочный', m: '1 л', bild: 'apfel', ufg: '#3c7a1c' },
    sok3: { g: ['#e8473a', '#b32a22'], band: '#ffffff', t: 'СОК', u: 'томатный', m: '1 л', bild: 'tomate', ufg: '#a82018' },
    sok4: { g: ['#f6c9d6', '#e58aa6'], band: '#ffffff', t: 'НЕКТАР', u: 'вишнёвый', m: '1 л', bild: 'kirsche', fg: '#7a1030', ufg: '#a0204a' },
    voda: { g: ['#e9f6fd', '#bfe2f5'], band: '#1f6fc0', t: 'ВОДА', u: 'питьевая', m: '1,5 л', bild: 'tropfen', fg: '#145a9e', ufg: '#ffffff' },
    voda5: { g: ['#d6effb', '#9fd3ef'], band: '#0f4f95', t: 'ВОДА', u: 'питьевая', m: '5 л', bild: 'berg', fg: '#0f4f95', ufg: '#ffffff' },
    yaytsa: { g: ['#f3ecd9', '#e2d5b5'], band: '#c8553d', t: 'ЯЙЦО', u: 'куриное С1', m: '10 шт.', bild: 'ei', fg: '#7a3a22', ufg: '#ffffff' },
    grechka: { g: ['#8a5a2b', '#5e3a18'], band: '#f3e2b8', t: 'ГРЕЧКА', u: 'ядрица', m: '900 г', bild: 'korn', ufg: '#5e3a18' },
    ris: { g: ['#f7f7f2', '#dfe6ee'], band: '#2b5fa8', t: 'РИС', u: 'круглозёрный', m: '900 г', bild: 'reis', fg: '#1d3f78', ufg: '#ffffff' },
    makarony: { g: ['#ffd84a', '#f2b318'], band: '#1d3f78', t: 'МАКАРОНЫ', u: 'рожки', m: '450 г', bild: 'nudel', fg: '#1d3f78', ufg: '#ffffff' },
    muka: { g: ['#fbf8ee', '#efe6cf'], band: '#b8392b', t: 'МУКА', u: 'пшеничная', m: '2 кг', bild: 'aehre', fg: '#8a2a1e', ufg: '#ffffff' },
    sahar: { g: ['#ffffff', '#e8eef6'], band: '#2b5fa8', t: 'САХАР', u: 'песок', m: '1 кг', bild: 'kristall', fg: '#b8392b', ufg: '#ffffff' },
    sol: { g: ['#eef4fa', '#c9daec'], band: '#3a6fb5', t: 'СОЛЬ', u: 'поваренная', m: '1 кг', bild: 'kristall', fg: '#274f86', ufg: '#ffffff' },
    maslo_p: { g: ['#ffe680', '#f0b92a'], band: '#2f7d3a', t: 'МАСЛО', u: 'подсолнечное', m: '1 л', bild: 'sonne', fg: '#2f5a1c', ufg: '#ffffff' },
    goroshek: { g: ['#5fae4a', '#2f7a2c'], band: '#fff6c8', t: 'ГОРОШЕК', u: 'зелёный', m: '400 г', bild: 'erbsen', ufg: '#2f6a22' },
    kukuruza: { g: ['#ffd23c', '#f0a81a'], band: '#2f7d3a', t: 'КУКУРУЗА', u: 'сладкая', m: '340 г', bild: 'mais', fg: '#2f5a1c', ufg: '#ffffff' },
    sgushchenka: { g: ['#ffffff', '#dbe9f8'], band: '#2a66b8', t: 'СГУЩЁНКА', u: 'с сахаром', m: '380 г', bild: 'welle', fg: '#1d4f9a', ufg: '#ffffff' },
    varenye: { g: ['#c8243a', '#8a1024'], band: '#fff1e0', t: 'ВАРЕНЬЕ', u: 'клубничное', m: '350 г', bild: 'beere', ufg: '#8a1024' },
    myod: { g: ['#f6b62c', '#c9820e'], band: '#fff4d0', t: 'МЁД', u: 'цветочный', m: '500 г', bild: 'wabe', fg: '#5a3200', ufg: '#7a4a00' },
    ogurtsy_m: { g: ['#4f8a3a', '#2c5a24'], band: '#f3ecd0', t: 'ОГУРЦЫ', u: 'маринованные', m: '720 мл', bild: 'gurke', ufg: '#2c5a24' },
    pechenye: { g: ['#f0c36a', '#d99a32'], band: '#7a3a12', t: 'ПЕЧЕНЬЕ', u: 'сахарное', m: '300 г', bild: 'keks', fg: '#5e2a0c', ufg: '#ffffff' },
    shokolad: { g: ['#5a2412', '#33130a'], band: '#d6a446', t: 'ШОКОЛАД', u: 'горький 72 %', m: '90 г', bild: 'tafel', ufg: '#33130a' },
    shokolad2: { g: ['#3a6fc8', '#1f4696'], band: '#ffffff', t: 'ШОКОЛАД', u: 'молочный', m: '90 г', bild: 'tafel', ufg: '#1f4696' },
    konfety: { g: ['#d8344a', '#9a1630'], band: '#ffe2a8', t: 'КОНФЕТЫ', u: 'ассорти', m: '250 г', bild: 'bonbon', ufg: '#8a1024' },
    pryaniki: { g: ['#b7763a', '#7c4a1c'], band: '#fbeccc', t: 'ПРЯНИКИ', u: 'медовые', m: '400 г', bild: 'keks', ufg: '#6a3a10' },
    kofe: { g: ['#2a1a12', '#120a06'], band: '#c8963a', t: 'КОФЕ', u: 'растворимый', m: '95 г', bild: 'bohne', ufg: '#2a1a12' },
    kvas: { g: ['#f3d48a', '#c98a2a'], band: '#6a2f0e', t: 'КВАС', u: 'хлебный', m: '1,5 л', bild: 'aehre', fg: '#5a2408', ufg: '#ffe9b8' },
    limonad: { g: ['#fff07a', '#b8dc3a'], band: '#2f8f3a', t: 'ЛИМОНАД', u: 'газированный', m: '1 л', bild: 'zitrone', fg: '#2f6a22', ufg: '#ffffff' },
    mors: { g: ['#c8183a', '#8a0f2a'], band: '#ffe6ec', t: 'МОРС', u: 'клюквенный', m: '1 л', bild: 'kirsche', ufg: '#8a0f2a' },
    kompot: { g: ['#a02038', '#6a1024'], band: '#fff1e0', t: 'КОМПОТ', u: 'вишнёвый', m: '1 л', bild: 'kirsche', ufg: '#6a1024' },
    moloko: { g: ['#ffffff', '#e4eefb'], band: '#2a66b8', t: 'МОЛОКО', u: '3,2 %', m: '1 л', bild: 'glas', fg: '#1d4f9a', ufg: '#ffffff' },
    moloko2: { g: ['#ffffff', '#e8f4ff'], band: '#48a0e0', t: 'МОЛОКО', u: '2,5 %', m: '930 мл', bild: 'wiese', fg: '#1d6fb8', ufg: '#ffffff' },
    kefir: { g: ['#ffffff', '#e6f5e6'], band: '#3a9a4a', t: 'КЕФИР', u: '2,5 %', m: '1 л', bild: 'glas', fg: '#267a34', ufg: '#ffffff' },
    ryazhenka: { g: ['#f6e3c4', '#e6c492'], band: '#a8642a', t: 'РЯЖЕНКА', u: '4 %', m: '500 г', bild: 'krug', fg: '#7a4212', ufg: '#ffffff' },
    smetana: { g: ['#ffffff', '#eef2f8'], band: '#c8303a', t: 'СМЕТАНА', u: '20 %', m: '300 г', bild: 'loeffel', fg: '#1d4f9a', ufg: '#ffffff' },
    yogurt: { g: ['#fff0f3', '#ffc6d2'], band: '#e04a6a', t: 'ЙОГУРТ', u: 'клубника', m: '125 г', bild: 'beere', fg: '#b8244a', ufg: '#ffffff' },
    yogurt2: { g: ['#fff6e6', '#ffd9a0'], band: '#f08a2c', t: 'ЙОГУРТ', u: 'персик', m: '125 г', bild: 'orange', fg: '#c8600a', ufg: '#ffffff' },
    tvorog: { g: ['#ffffff', '#e9f1f9'], band: '#2f8fb8', t: 'ТВОРОГ', u: '9 %', m: '200 г', bild: 'wiese', fg: '#1d6a8a', ufg: '#ffffff' },
    maslo_s: { g: ['#f6d66a', '#e0b030'], band: '#ffffff', t: 'МАСЛО', u: 'сливочное 82,5 %', m: '180 г', bild: 'blume', fg: '#6a4a00', ufg: '#8a6200' },
    syrok: { g: ['#6a3a1c', '#3f200e'], band: '#ffd9a0', t: 'СЫРОК', u: 'глазированный', m: '45 г', bild: null, ufg: '#3f200e' },
    sosiski: { g: ['#f6dcd2', '#e8a898'], band: '#b8392b', t: 'СОСИСКИ', u: 'молочные', m: '400 г', bild: null, fg: '#8a1e14', ufg: '#ffffff' },
    pelmeni: { g: ['#2f5fa8', '#1d3f78'], band: '#ffffff', t: 'ПЕЛЬМЕНИ', u: 'сибирские', m: '800 г', bild: 'pelmen', ufg: '#1d3f78' },
    vareniki: { g: ['#4a9a5a', '#2c6a3a'], band: '#fff6dc', t: 'ВАРЕНИКИ', u: 'с картофелем', m: '800 г', bild: 'pelmen', ufg: '#2c6a3a' },
    morozhenoe: { g: ['#eaf6ff', '#a8d4f0'], band: '#2a66b8', t: 'МОРОЖЕНОЕ', u: 'пломбир', m: '450 г', bild: 'eis', fg: '#1d4f9a', ufg: '#ffffff' },
    ovoshchi_z: { g: ['#7ac06a', '#3f8f3a'], band: '#ffffff', t: 'ОВОЩИ', u: 'замороженные', m: '400 г', bild: 'erbsen', ufg: '#2f6a22' },
    zhvachka: { g: ['#3ac0c8', '#1f8a96'], band: '#ffffff', t: 'ЖВАЧКА', u: 'мятная', m: '', bild: 'blatt', ufg: '#1f8a96' },
    batonchik: { g: ['#e8a81a', '#b8720a'], band: '#5a2408', t: 'БАТОНЧИК', u: 'с орехами', m: '50 г', bild: null, fg: '#3f1a04', ufg: '#ffe2a8' },
    paket: { g: ['#ffffff', '#f2f2ee'], t: 'ГОРОД', u: 'супермаркет', m: '', bild: 'blatt', fg: '#3f8f5f', ufg: '#3f8f5f', bildR: 30 },
    papier: { g: ['#f4efe2', '#e6dcc6'], t: '', bild: null },
};
// kleine Farbflächen für Deckel, Flaschenkörper, Metall (ein Feld, 4 × 4 geteilt)
const FLECKEN = ['#cfe6f4', '#5a2f14', '#e8b923', '#2f6b3a', '#f6f6f2', '#1f5fb0', '#c9302c', '#d6a642', '#2f8f4e', '#2a2a2a', '#c9ccd0', '#8a5a2b', '#e8dcc0', '#9fc7b4', '#f08a2c', '#f2a7b5'];
const FLECK = { wasser: 0, kwas: 1, oel: 2, gruenglas: 3, weiss: 4, blau: 5, rot: 6, gold: 7, gruen: 8, dunkel: 9, metall: 10, braun: 11, beige: 12, tuerkis: 13, orange: 14, rosa: 15 };

function passend(c, text, x, y, breit, gross, gewicht = '800', schrift = 'Manrope') {
    let px = gross;
    do { c.font = `${gewicht} ${px}px ${schrift}`; px -= 1; } while (c.measureText(text).width > breit && px > 8);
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
        case 'glas': c.fillStyle = '#dce9f6'; c.beginPath(); c.moveTo(-13, -18); c.lineTo(13, -18); c.lineTo(9, 20); c.lineTo(-9, 20); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(-12, -10); c.lineTo(12, -10); c.lineTo(9, 20); c.lineTo(-9, 20); c.fill(); c.strokeStyle = '#9ab4d0'; c.lineWidth = 2; c.beginPath(); c.moveTo(-13, -18); c.lineTo(-9, 20); c.lineTo(9, 20); c.lineTo(13, -18); c.stroke(); break;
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
function maleEtikett(c, e) {
    const [a, b] = e.g, F = 176;
    const gr = c.createLinearGradient(0, 0, 0, PX);
    gr.addColorStop(0, a); gr.addColorStop(1, b || a);
    c.fillStyle = gr; c.fillRect(0, 0, PX, PX);
    if (!e.t) return;
    // weicher Glanzstreifen, damit die Fläche nicht tot wirkt
    const gl = c.createLinearGradient(0, 0, F, 0);
    gl.addColorStop(0, 'rgba(255,255,255,0)'); gl.addColorStop(0.3, 'rgba(255,255,255,.14)'); gl.addColorStop(0.55, 'rgba(255,255,255,0)');
    c.fillStyle = gl; c.fillRect(0, 0, F, PX);
    const fg = e.fg || '#ffffff';
    c.textAlign = 'center'; c.textBaseline = 'alphabetic';
    c.fillStyle = fg; passend(c, e.t, F / 2, 46, F - 22, 40);
    if (e.bild) zeichen(c, e.bild, F / 2, 104, e.bildR || 40);
    if (e.band) { c.fillStyle = e.band; c.fillRect(0, 156, F, 44); }
    if (e.u) { c.fillStyle = e.ufg || fg; passend(c, e.u, F / 2, e.band ? 186 : 176, F - 18, 22, '700'); }
    if (e.m) { c.fillStyle = fg; c.font = '700 17px Manrope'; c.fillText(e.m, F / 2, 232); }
    // schmaler Rand: Name hochkant, Nährwert-Zeilen, Strichcode (die obere Ecke bleibt frei für Deckflächen)
    c.save(); c.translate(F + 28, 150); c.rotate(-Math.PI / 2);
    c.fillStyle = fg; passend(c, e.t, 0, 0, 120, 22);
    c.restore();
    c.fillStyle = 'rgba(255,255,255,.85)'; c.fillRect(F + 44, 150, 28, 84);
    c.fillStyle = '#222';
    for (let i = 0; i < 11; i++) c.fillRect(F + 47 + i * 2.2, 196, i % 3 ? 1 : 1.6, 30);
    c.fillStyle = 'rgba(0,0,0,.45)';
    for (let i = 0; i < 6; i++) c.fillRect(F + 47, 156 + i * 6, 16 + (i * 5) % 7, 1.6);
}

// ------------------------------------------------------------------ Frisches (zweites Bild, 6 × 6 Felder zu 256)
const FRISCH = ['apfel', 'apfelgruen', 'banane', 'zitrone', 'tomate', 'gurke', 'kartoffel', 'zwiebel', 'moehre', 'kohl', 'orange', 'birne', 'paprika', 'melone', 'brot', 'baton',
    'kaeserinde', 'kaese', 'wurstrosa', 'wurstdunkel', 'wurstschnitt', 'schinken', 'schinkenschnitt', 'ei', 'holz', 'papier'];
const FZ = 6, FPX = 256, FGANZ = FZ * FPX;
function sprenkel(c, n, farben, rMin, rMax, alpha = 1) {
    for (let i = 0; i < n; i++) {
        c.globalAlpha = alpha * (0.4 + Math.random() * 0.6);
        kreis(c, Math.random() * FPX, Math.random() * FPX, rMin + Math.random() * (rMax - rMin), farben[i % farben.length]);
    }
    c.globalAlpha = 1;
}
function verlauf(c, oben, unten, quer) {
    const g = quer ? c.createLinearGradient(0, 0, FPX, 0) : c.createLinearGradient(0, 0, 0, FPX);
    (Array.isArray(oben) ? oben : [oben, unten]).forEach((f, i, a) => g.addColorStop(i / (a.length - 1), f));
    c.fillStyle = g; c.fillRect(0, 0, FPX, FPX);
}
const MALE_FRISCH = {
    apfel(c) { verlauf(c, ['#6a3a1c', '#b8201c', '#d8342a', '#c8281e', '#e0a030']); c.globalAlpha = 0.5; for (let i = 0; i < 70; i++) { c.fillStyle = i % 3 ? '#e8b040' : '#8a1410'; c.fillRect(Math.random() * FPX, 30 + Math.random() * 200, 2, 20 + Math.random() * 50); } c.globalAlpha = 1; oval(c, 190, 150, 46, 60, 'rgba(232,190,70,.55)'); },
    apfelgruen(c) { verlauf(c, ['#6a5a1c', '#8fc04a', '#a6d05a', '#9cc850', '#c8d86a']); sprenkel(c, 160, ['#e6f0b0', '#6a9a2a'], 0.6, 1.4, 0.7); oval(c, 70, 150, 40, 56, 'rgba(232,120,90,.35)'); },
    banane(c) { verlauf(c, ['#4a3214', '#c9b030', '#f2d84a', '#f6dc52', '#f2d84a', '#b8c040', '#5a4a1c'], null, true); sprenkel(c, 60, ['#8a6a1c'], 0.6, 1.6, 0.5); },
    zitrone(c) { verlauf(c, ['#c8b020', '#f6de2a', '#f8e23a', '#f2d21f', '#c8b020']); sprenkel(c, 500, ['#e0c21a', '#fff07a'], 0.5, 1.2, 0.5); },
    tomate(c) { verlauf(c, ['#3a8a2a', '#e03020', '#e83a26', '#d82a1c', '#b81c14']); c.fillStyle = '#3f9a2f'; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(i * 43 - 6, 0); c.lineTo(i * 43 + 21, 34); c.lineTo(i * 43 + 48, 0); c.fill(); } oval(c, 128, 90, 110, 22, 'rgba(255,255,255,.14)'); },
    gurke(c) { verlauf(c, ['#2f6a22', '#3f8a2f', '#2f6a22'], null, true); c.globalAlpha = 0.35; for (let i = 0; i < 14; i++) { c.fillStyle = '#9ac86a'; c.fillRect(i * 19, 0, 4, FPX); } c.globalAlpha = 1; sprenkel(c, 220, ['#1f4a18', '#b8d890'], 0.8, 1.8, 0.6); },
    kartoffel(c) { verlauf(c, '#c8a06a', '#a8804a'); sprenkel(c, 300, ['#7a5a32', '#e0c08a', '#5e4220'], 0.6, 2.4, 0.6); },
    zwiebel(c) { verlauf(c, ['#8a5a1c', '#d99a3a', '#e8b04a', '#d08a2a', '#b87a2a']); c.globalAlpha = 0.25; for (let i = 0; i < 40; i++) { c.fillStyle = i % 2 ? '#fff0c0' : '#8a5210'; c.fillRect(i * 6.5, 0, 1.5, FPX); } c.globalAlpha = 1; },
    moehre(c) { verlauf(c, ['#3f8a2a', '#f08a1c', '#f59a2a', '#e87a14']); c.globalAlpha = 0.3; for (let i = 0; i < 26; i++) { c.fillStyle = '#b85a0a'; c.fillRect(0, 30 + i * 9, FPX, 1.5); } c.globalAlpha = 1; },
    kohl(c) { verlauf(c, ['#e6f0c0', '#b8d88a', '#a6cc7a', '#c8e0a0']); c.strokeStyle = 'rgba(255,255,240,.7)'; c.lineWidth = 2.5; for (let i = 0; i < 12; i++) { c.beginPath(); c.moveTo(i * 22, FPX); c.bezierCurveTo(i * 22 + 30, 170, i * 22 - 30, 90, i * 22 + 10, 0); c.stroke(); } },
    orange(c) { verlauf(c, ['#e87a14', '#f59a1f', '#f08a14']); sprenkel(c, 700, ['#d86a0a', '#ffb84a'], 0.5, 1.3, 0.5); },
    birne(c) { verlauf(c, ['#5e4a1c', '#b8c84a', '#c8d05a', '#d8c84a']); sprenkel(c, 300, ['#8a8a2a', '#e8e08a'], 0.5, 1.2, 0.5); oval(c, 60, 170, 40, 60, 'rgba(216,120,60,.3)'); },
    paprika(c) { verlauf(c, ['#3a7a2a', '#ffffff', '#f4f4f4', '#e6e6e6']); c.globalAlpha = 0.18; for (let i = 0; i < 4; i++) { c.fillStyle = '#000'; c.fillRect(i * 64 + 28, 30, 6, FPX); } c.globalAlpha = 1; oval(c, 128, 100, 120, 18, 'rgba(255,255,255,.35)'); },
    melone(c) { c.fillStyle = '#3f8a3a'; c.fillRect(0, 0, FPX, FPX); c.fillStyle = '#1f4a22'; for (let i = 0; i < 10; i++) { c.beginPath(); c.moveTo(i * 25.6, 0); for (let y = 0; y <= FPX; y += 16) c.lineTo(i * 25.6 + Math.sin(y * 0.2 + i) * 4 + 5, y); for (let y = FPX; y >= 0; y -= 16) c.lineTo(i * 25.6 + Math.sin(y * 0.23 + i * 2) * 4 - 5, y); c.fill(); } },
    brot(c) { verlauf(c, ['#3a200e', '#5a3418', '#4a2a12', '#2e180a']); sprenkel(c, 900, ['#2a1408', '#7a4a22', '#8a5a2a'], 0.5, 1.6, 0.5); },
    baton(c) { verlauf(c, ['#e8c888', '#d99a3a', '#c8862a', '#d99a3a', '#e8c888']); c.strokeStyle = '#f3e2b8'; c.lineWidth = 12; c.lineCap = 'round'; for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(30 + i * 44, 96); c.lineTo(56 + i * 44, 160); c.stroke(); } sprenkel(c, 300, ['#b8742a', '#f0d8a0'], 0.5, 1.4, 0.4); },
    kaeserinde(c) { verlauf(c, ['#e8a81a', '#f2b82a', '#e09a14']); sprenkel(c, 200, ['#c8880a', '#ffd86a'], 0.6, 2, 0.4); },
    kaese(c) { verlauf(c, '#f8d85a', '#f2c83a'); for (let i = 0; i < 22; i++) { const x = Math.random() * FPX, y = Math.random() * FPX, r = 5 + Math.random() * 13; kreis(c, x, y, r, '#d9a82a'); kreis(c, x + r * 0.2, y + r * 0.25, r * 0.8, '#e8ba3a'); } },
    wurstrosa(c) { verlauf(c, ['#e8a09a', '#f0b4ac', '#e39890']); sprenkel(c, 120, ['#f6d0c8', '#d88880'], 0.8, 2, 0.5); c.fillStyle = '#c9a23a'; c.fillRect(0, 0, FPX, 10); c.fillRect(0, FPX - 10, FPX, 10); },
    wurstdunkel(c) { verlauf(c, ['#5a1a14', '#7a241c', '#5a1a14']); sprenkel(c, 520, ['#f0d8c8', '#3a0e0a', '#f6e6da'], 0.7, 1.9, 0.75); },
    wurstschnitt(c) { verlauf(c, '#e8a8a0', '#e09a92'); sprenkel(c, 260, ['#f8e0d8', '#fff0ea', '#c87a72'], 1, 4, 0.8); },
    schinken(c) { verlauf(c, ['#b8643a', '#d8845a', '#c8744a']); sprenkel(c, 160, ['#8a4222', '#e8a47a'], 0.8, 2.4, 0.4); },
    schinkenschnitt(c) { verlauf(c, '#f0a0a0', '#e88a90'); c.strokeStyle = 'rgba(255,236,230,.8)'; c.lineWidth = 5; for (let i = 0; i < 7; i++) { c.beginPath(); c.moveTo(0, 20 + i * 36); c.bezierCurveTo(80, i * 36, 170, 50 + i * 36, FPX, 16 + i * 36); c.stroke(); } },
    ei(c) { verlauf(c, '#f6e6cc', '#e8d2ae'); sprenkel(c, 80, ['#d9bf96'], 0.5, 1.2, 0.5); },
    holz(c) { verlauf(c, ['#c9a26b', '#b88e58', '#c9a26b', '#b48a52'], null, false); c.globalAlpha = 0.35; for (let i = 0; i < 90; i++) { c.fillStyle = i % 2 ? '#8a6234' : '#e0c08a'; c.fillRect(0, Math.random() * FPX, FPX, 1 + Math.random() * 1.5); } c.globalAlpha = 1; },
    papier(c) { verlauf(c, '#f4efe2', '#e6dcc6'); sprenkel(c, 200, ['#d9cdb4'], 0.5, 1.2, 0.4); },
};

// ------------------------------------------------------------------ Formen
export function waren(k) {
    const { THREE } = k;
    const zelle = {};
    Object.keys(ETIKETTEN).forEach((n, i) => { zelle[n] = i; });
    const etiketten = k.bild('sup-etiketten', GANZ, GANZ, (c) => {
        c.fillStyle = '#999'; c.fillRect(0, 0, GANZ, GANZ);
        Object.entries(ETIKETTEN).forEach(([, e], i) => {
            c.save(); c.translate((i % Z) * PX, Math.floor(i / Z) * PX);
            c.beginPath(); c.rect(0, 0, PX, PX); c.clip();
            maleEtikett(c, e);
            c.restore();
        });
        FLECKEN.forEach((f, i) => { c.fillStyle = f; c.fillRect((Z - 1) * PX + (i % 4) * 64, (Z - 1) * PX + Math.floor(i / 4) * 64, 64, 64); });
    });
    const frischBild = k.bild('sup-frisch', FGANZ, FGANZ, (c) => {
        FRISCH.forEach((n, i) => {
            c.save(); c.translate((i % FZ) * FPX, Math.floor(i / FZ) * FPX);
            c.beginPath(); c.rect(0, 0, FPX, FPX); c.clip();
            MALE_FRISCH[n](c);
            c.restore();
        });
    });
    const matt = new THREE.MeshStandardMaterial({ map: etiketten, roughness: 0.55 });
    const glanz = new THREE.MeshStandardMaterial({ map: etiketten, roughness: 0.2, metalness: 0.05 });
    const frischGlanz = new THREE.MeshStandardMaterial({ map: frischBild, roughness: 0.32 });
    const frischMatt = new THREE.MeshStandardMaterial({ map: frischBild, roughness: 0.75 });

    // Feld eines Etiketts als (u0, v0, u1, v1); teil: 'vorn', 'rand' oder 'deck' (einfarbige Ecke)
    function feld(name, teil = 'vorn') {
        const i = zelle[name], e = 3 / GANZ;
        const u0 = (i % Z) / Z, v1 = 1 - Math.floor(i / Z) / Z, d = 1 / Z;
        if (teil === 'vorn') return [u0 + e, v1 - d + e, u0 + d * VORN - e, v1 - e];
        if (teil === 'rand') return [u0 + d * VORN + e, v1 - d + e, u0 + d - e, v1 - 0.12 * d];
        return [u0 + d * 0.9, v1 - d * 0.06, u0 + d * 0.95, v1 - d * 0.03];
    }
    const fleck = (name) => {
        const i = FLECK[name], u = (Z - 1) / Z + ((i % 4) + 0.5) / (4 * Z), v = 1 - ((Z - 1) / Z + (Math.floor(i / 4) + 0.5) / (4 * Z));
        return [u, v, u, v];
    };
    function frischFeld(name) {
        const i = FRISCH.indexOf(name), e = 4 / FGANZ, d = 1 / FZ;
        return [(i % FZ) * d + e, 1 - Math.floor(i / FZ) * d - d + e, (i % FZ) * d + d - e, 1 - Math.floor(i / FZ) * d - e];
    }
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
    const ecken4 = (f, v0 = 0, v1 = 1) => { const a = f[1] + v0 * (f[3] - f[1]), b = f[1] + v1 * (f[3] - f[1]); return [[f[0], a], [f[2], a], [f[2], b], [f[0], b]]; };
    function vereine(geos) {
        const teile = geos.map(g => (g.index ? g.toNonIndexed() : g));
        const geo = new THREE.BufferGeometry();
        ['position', 'normal', 'uv'].forEach((name) => {
            const n = name === 'uv' ? 2 : 3;
            const alle = new Float32Array(teile.reduce((s, t) => s + t.attributes[name].array.length, 0));
            let ab = 0;
            teile.forEach(t => { alle.set(t.attributes[name].array, ab); ab += t.attributes[name].array.length; });
            geo.setAttribute(name, new THREE.BufferAttribute(alle, n));
        });
        return geo;
    }

    // Schachtel: Schauseite vorn und hinten, schmaler Rand an den Seiten, einfarbig oben
    function schachtel(w, h, d, etikett) {
        const geo = new THREE.BoxGeometry(w, h, d);
        geo.translate(0, h / 2, 0);
        const uv = geo.attributes.uv, felder = [feld(etikett, 'rand'), feld(etikett, 'rand'), feld(etikett, 'deck'), feld(etikett, 'deck'), feld(etikett), feld(etikett)];
        for (let i = 0; i < uv.count; i++) { const f = felder[Math.floor(i / 4)]; uv.setXY(i, f[0] + uv.getX(i) * (f[2] - f[0]), f[1] + uv.getY(i) * (f[3] - f[1])); }
        return geo;
    }
    // Tetrapak mit Giebel
    function tetra(w, h, d, etikett) {
        const a = w / 2, t = d / 2, h1 = h * 0.86, V = feld(etikett), R = feld(etikett, 'rand');
        const dreieck = (f) => [[f[0], f[1] + 0.86 * (f[3] - f[1])], [f[2], f[1] + 0.86 * (f[3] - f[1])], [(f[0] + f[2]) / 2, f[3]]];
        return ausFlaechen([
            [[[-a, 0, t], [a, 0, t], [a, h1, t], [-a, h1, t]], ecken4(V, 0, 0.86)],
            [[[-a, h1, t], [a, h1, t], [a, h, 0], [-a, h, 0]], ecken4(V, 0.86, 1)],
            [[[a, 0, -t], [-a, 0, -t], [-a, h1, -t], [a, h1, -t]], ecken4(V, 0, 0.86)],
            [[[a, h1, -t], [-a, h1, -t], [-a, h, 0], [a, h, 0]], ecken4(V, 0.86, 1)],
            [[[a, 0, t], [a, 0, -t], [a, h1, -t], [a, h1, t]], ecken4(R, 0, 0.86)],
            [[[-a, 0, -t], [-a, 0, t], [-a, h1, t], [-a, h1, -t]], ecken4(R, 0, 0.86)],
            [[[a, h1, t], [a, h1, -t], [a, h, 0]], dreieck(R)],
            [[[-a, h1, -t], [-a, h1, t], [-a, h, 0]], dreieck(R)],
        ]);
    }
    // Drehteil aus Bändern: { r0, y0, r1, y1, uv: Feld, mal: Etikett so oft rundum, v0, v1 }; deckel: { y, r, uv }
    function drehteil(baender, deckel, seg = 12) {
        const pos = [], nor = [], uv = [];
        const P = (r, a, y) => [r * Math.cos(a), y, r * Math.sin(a)];
        baender.forEach(b => {
            const dr = b.r1 - b.r0, dy = b.y1 - b.y0, l = Math.hypot(dr, dy) || 1, nr = dy / l, ny = -dr / l;
            const f = b.uv, mal = b.mal || 0, va = f[1] + (b.v0 ?? 0) * (f[3] - f[1]), vb = f[1] + (b.v1 ?? 1) * (f[3] - f[1]);
            for (let i = 0; i < seg; i++) {
                // Winkel so verschoben, dass die Mitte des Etiketts nach vorn (+z) zeigt
                const a0 = (i / seg) * Math.PI * 2 + Math.PI / 2 - Math.PI / (mal || 1), a1 = a0 + Math.PI * 2 / seg;
                let ua = f[0], ub = f[0];
                if (mal) { const q = (i * mal / seg) % 1; ua = f[2] - q * (f[2] - f[0]); ub = f[2] - (q + mal / seg) * (f[2] - f[0]); }
                const A = P(b.r0, a0, b.y0), B = P(b.r0, a1, b.y0), C = P(b.r1, a1, b.y1), D = P(b.r1, a0, b.y1);
                const n0 = [nr * Math.cos(a0), ny, nr * Math.sin(a0)], n1 = [nr * Math.cos(a1), ny, nr * Math.sin(a1)];
                pos.push(...A, ...D, ...C, ...A, ...C, ...B);
                nor.push(...n0, ...n0, ...n1, ...n0, ...n1, ...n1);
                uv.push(ua, va, ua, vb, ub, vb, ua, va, ub, vb, ub, va);
            }
        });
        (deckel || []).forEach(dk => {
            const u = (dk.uv[0] + dk.uv[2]) / 2, v = (dk.uv[1] + dk.uv[3]) / 2;
            for (let i = 0; i < seg; i++) {
                const a0 = (i / seg) * Math.PI * 2, a1 = a0 + Math.PI * 2 / seg;
                pos.push(0, dk.y, 0, ...P(dk.r, a1, dk.y), ...P(dk.r, a0, dk.y));
                nor.push(0, 1, 0, 0, 1, 0, 0, 1, 0);
                uv.push(u, v, u, v, u, v);
            }
        });
        const geo = new THREE.BufferGeometry();
        geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
        geo.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
        geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
        return geo;
    }
    const dose = (r, h, etikett, deck = 'metall') => drehteil([{ r0: r, y0: 0, r1: r, y1: h, uv: feld(etikett), mal: 2, v0: 0.12, v1: 0.92 }], [{ y: h, r, uv: fleck(deck) }]);
    const glas = (r, h, etikett, deck = 'gold') => drehteil([
        { r0: r, y0: 0, r1: r, y1: h * 0.8, uv: feld(etikett), mal: 2, v0: 0.1, v1: 0.92 },
        { r0: r, y0: h * 0.8, r1: r * 0.86, y1: h * 0.86, uv: fleck(deck) },
        { r0: r * 0.92, y0: h * 0.86, r1: r * 0.92, y1: h, uv: fleck(deck) },
    ], [{ y: h, r: r * 0.92, uv: fleck(deck) }]);
    const becher = (r, h, etikett) => drehteil([{ r0: r * 0.78, y0: 0, r1: r, y1: h, uv: feld(etikett), mal: 2, v0: 0.1, v1: 0.92 }], [{ y: h, r, uv: fleck('metall') }]);
    function flasche(r, h, etikett, koerper, deckel, etVon = 0.2, etBis = 0.56) {
        const K = fleck(koerper), n = r * 0.34;
        return drehteil([
            { r0: r * 0.92, y0: 0, r1: r, y1: h * 0.04, uv: K },
            { r0: r, y0: h * 0.04, r1: r, y1: h * etVon, uv: K },
            { r0: r * 1.005, y0: h * etVon, r1: r * 1.005, y1: h * etBis, uv: feld(etikett), mal: 2, v0: 0.14, v1: 0.9 },
            { r0: r, y0: h * etBis, r1: r, y1: h * 0.66, uv: K },
            { r0: r, y0: h * 0.66, r1: n, y1: h * 0.86, uv: K },
            { r0: n, y0: h * 0.86, r1: n, y1: h * 0.93, uv: K },
            { r0: n * 1.25, y0: h * 0.93, r1: n * 1.25, y1: h, uv: fleck(deckel) },
        ], [{ y: h, r: n * 1.25, uv: fleck(deckel) }]);
    }

    // Sorten: Form, Maße in Metern, Etikett
    const SORTEN = {
        chay: () => schachtel(0.15, 0.1, 0.07, 'chay'), chay2: () => schachtel(0.075, 0.125, 0.065, 'chay2'), chay3: () => schachtel(0.075, 0.125, 0.065, 'chay3'),
        sok: () => tetra(0.092, 0.235, 0.066, 'sok'), sok2: () => tetra(0.092, 0.235, 0.066, 'sok2'), sok3: () => tetra(0.092, 0.235, 0.066, 'sok3'), sok4: () => tetra(0.092, 0.235, 0.066, 'sok4'),
        voda: () => flasche(0.046, 0.29, 'voda', 'wasser', 'blau'), voda5: () => flasche(0.085, 0.32, 'voda5', 'wasser', 'blau', 0.22, 0.6),
        yaytsa: () => schachtel(0.245, 0.068, 0.105, 'yaytsa'),
        grechka: () => schachtel(0.125, 0.19, 0.05, 'grechka'), ris: () => schachtel(0.125, 0.19, 0.05, 'ris'), makarony: () => schachtel(0.14, 0.2, 0.055, 'makarony'),
        muka: () => schachtel(0.13, 0.2, 0.085, 'muka'), sahar: () => schachtel(0.12, 0.17, 0.07, 'sahar'), sol: () => schachtel(0.1, 0.14, 0.06, 'sol'),
        maslo_p: () => flasche(0.04, 0.275, 'maslo_p', 'oel', 'gold'),
        goroshek: () => dose(0.037, 0.105, 'goroshek'), kukuruza: () => dose(0.037, 0.105, 'kukuruza'), sgushchenka: () => dose(0.037, 0.085, 'sgushchenka'),
        varenye: () => glas(0.04, 0.115, 'varenye', 'rot'), myod: () => glas(0.042, 0.105, 'myod', 'gold'), ogurtsy_m: () => glas(0.052, 0.16, 'ogurtsy_m', 'gruen'), kofe: () => glas(0.04, 0.14, 'kofe', 'dunkel'),
        pechenye: () => schachtel(0.2, 0.065, 0.075, 'pechenye'), shokolad: () => schachtel(0.075, 0.16, 0.012, 'shokolad'), shokolad2: () => schachtel(0.075, 0.16, 0.012, 'shokolad2'),
        konfety: () => schachtel(0.17, 0.2, 0.06, 'konfety'), pryaniki: () => schachtel(0.17, 0.2, 0.07, 'pryaniki'),
        kvas: () => flasche(0.048, 0.29, 'kvas', 'kwas', 'gold'), limonad: () => flasche(0.042, 0.28, 'limonad', 'gruenglas', 'gold'),
        mors: () => tetra(0.092, 0.235, 0.066, 'mors'), kompot: () => glas(0.055, 0.2, 'kompot', 'rot'),
        moloko: () => tetra(0.092, 0.235, 0.066, 'moloko'), moloko2: () => flasche(0.042, 0.255, 'moloko2', 'weiss', 'blau', 0.16, 0.6),
        kefir: () => tetra(0.092, 0.235, 0.066, 'kefir'), ryazhenka: () => flasche(0.038, 0.2, 'ryazhenka', 'beige', 'braun', 0.16, 0.6),
        smetana: () => becher(0.046, 0.095, 'smetana'), yogurt: () => becher(0.032, 0.075, 'yogurt'), yogurt2: () => becher(0.032, 0.075, 'yogurt2'),
        tvorog: () => schachtel(0.11, 0.04, 0.075, 'tvorog'), maslo_s: () => schachtel(0.105, 0.035, 0.065, 'maslo_s'), syrok: () => schachtel(0.085, 0.024, 0.035, 'syrok'),
        sosiski: () => schachtel(0.2, 0.035, 0.13, 'sosiski'),
        pelmeni: () => schachtel(0.2, 0.3, 0.06, 'pelmeni'), vareniki: () => schachtel(0.2, 0.3, 0.06, 'vareniki'), ovoshchi_z: () => schachtel(0.16, 0.24, 0.05, 'ovoshchi_z'),
        morozhenoe: () => schachtel(0.18, 0.075, 0.12, 'morozhenoe'),
        zhvachka: () => schachtel(0.075, 0.022, 0.03, 'zhvachka'), batonchik: () => schachtel(0.11, 0.022, 0.035, 'batonchik'),
        paeckchen: () => schachtel(0.17, 0.05, 0.12, 'papier'),
    };
    const GLANZ = new Set(['voda', 'voda5', 'maslo_p', 'goroshek', 'kukuruza', 'sgushchenka', 'varenye', 'myod', 'ogurtsy_m', 'kofe', 'kvas', 'limonad', 'kompot', 'moloko2', 'ryazhenka', 'smetana', 'yogurt', 'yogurt2', 'maslo_s', 'shokolad', 'shokolad2']);

    // --- Frisches ---
    const kugel = (r, name, sx = 1, sy = 1, sz = 1, seg = 14) => { const g = new THREE.SphereGeometry(r, seg, Math.max(6, Math.round(seg * 0.7))); g.scale(sx, sy, sz); return inFeld(g, frischFeld(name)); };
    // Drehkörper aus einem Umriss [[r, y], …], liegend (um z gedreht) wenn gewünscht
    const koerper = (umriss, name, seg = 10, liegend = false) => {
        const g = new THREE.LatheGeometry(umriss.map(([r, y]) => new THREE.Vector2(r, y)), seg);
        if (liegend) g.rotateZ(Math.PI / 2);
        return inFeld(g, frischFeld(name));
    };
    function bananen() {
        const teile = [];
        for (let i = 0; i < 5; i++) {
            const kurve = new THREE.CatmullRomCurve3([new THREE.Vector3(-0.085, 0.05, 0), new THREE.Vector3(-0.05, 0.012, 0), new THREE.Vector3(0.01, 0, 0), new THREE.Vector3(0.07, 0.022, 0), new THREE.Vector3(0.095, 0.05, 0)]);
            const g = new THREE.TubeGeometry(kurve, 8, 0.017, 6, false);
            g.rotateX((i - 2) * 0.33); g.translate(0, 0.017, (i - 2) * 0.012);
            teile.push(g);
        }
        return inFeld(vereine(teile), frischFeld('banane'));
    }
    function kaesekeil() {              // Tortenstück vom Laib: Schnittflächen mit Löchern, Rinde außen
        const S = frischFeld('kaese'), R = frischFeld('kaeserinde'), r = 0.16, h = 0.09, w = 0.5;
        const p = (a, y) => [Math.sin(a) * r, y, Math.cos(a) * r - r / 2];
        const m0 = [0, 0, -r / 2], m1 = [0, h, -r / 2];
        return ausFlaechen([
            [[m0, p(-w, 0), p(-w, h), m1], ecken4(S)], [[p(w, 0), m0, m1, p(w, h)], ecken4(S)],
            [[p(-w, 0), p(0, 0), p(0, h), p(-w, h)], ecken4(R)], [[p(0, 0), p(w, 0), p(w, h), p(0, h)], ecken4(R)],
            [[m1, p(-w, h), p(0, h)], [[S[0], S[1]], [S[2], S[1]], [S[2], S[3]]]], [[m1, p(0, h), p(w, h)], [[S[0], S[1]], [S[2], S[1]], [S[2], S[3]]]],
        ]);
    }
    const wurstUmriss = (r, l) => [[0.001, -l / 2], [r * 0.7, -l / 2 + r * 0.25], [r, -l / 2 + r * 0.9], [r, l / 2 - r * 0.9], [r * 0.7, l / 2 - r * 0.25], [0.001, l / 2]];
    function scheibe(r, d, schnitt, rand) {   // dicke Scheibe/Laib: Schnittfläche oben und unten, Rand rundum
        const g = new THREE.CylinderGeometry(r, r, d, 20);
        const uv = g.attributes.uv, pos = g.attributes.position, S = frischFeld(schnitt), R = frischFeld(rand);
        for (let i = 0; i < uv.count; i++) {
            const seite = Math.abs(Math.abs(pos.getY(i)) - d / 2) > 1e-6 || i < 42;      // die ersten 2 × 21 Ecken sind der Mantel
            const f = seite ? R : S;
            uv.setXY(i, f[0] + uv.getX(i) * (f[2] - f[0]), f[1] + uv.getY(i) * (f[3] - f[1]));
        }
        return g;
    }
    const FRISCHES = {
        apfel: [() => kugel(0.038, 'apfel', 1, 0.9, 1), 1], apfelgruen: [() => kugel(0.038, 'apfelgruen', 1, 0.9, 1), 1],
        banane: [bananen, 0], zitrone: [() => koerper([[0.001, -0.05], [0.012, -0.044], [0.03, -0.022], [0.034, 0], [0.03, 0.022], [0.012, 0.044], [0.001, 0.05]], 'zitrone', 10, true), 0],
        tomate: [() => kugel(0.036, 'tomate', 1, 0.82, 1), 1], gurke: [() => koerper([[0.001, -0.085], [0.014, -0.078], [0.019, -0.05], [0.02, 0.05], [0.014, 0.078], [0.001, 0.085]], 'gurke', 8, true), 0],
        kartoffel: [() => kugel(0.04, 'kartoffel', 1.3, 0.85, 1, 10), 0], zwiebel: [() => koerper([[0.001, -0.032], [0.026, -0.022], [0.035, 0], [0.026, 0.024], [0.008, 0.04], [0.003, 0.052]], 'zwiebel', 10), 1],
        moehre: [() => koerper([[0.001, -0.09], [0.008, -0.07], [0.016, 0.04], [0.017, 0.08], [0.008, 0.09], [0.001, 0.09]], 'moehre', 8, true), 0],
        kohl: [() => kugel(0.1, 'kohl', 1, 0.9, 1, 16), 0], orange: [() => kugel(0.041, 'orange'), 0],
        birne: [() => koerper([[0.001, -0.045], [0.028, -0.035], [0.036, -0.012], [0.03, 0.012], [0.017, 0.035], [0.012, 0.05], [0.001, 0.054]], 'birne', 10), 0],
        paprika: [() => koerper([[0.001, -0.04], [0.03, -0.034], [0.04, -0.005], [0.038, 0.025], [0.02, 0.042], [0.006, 0.04], [0.004, 0.055]], 'paprika', 8), 1],
        melone: [() => kugel(0.15, 'melone', 1, 0.95, 1.12, 18), 1],
        laib: [() => { const g = new THREE.BoxGeometry(0.11, 0.1, 0.22, 2, 2, 2); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { if (p.getY(i) > 0.04) p.setXYZ(i, p.getX(i) * 0.82, 0.05 + (Math.abs(p.getX(i)) < 0.01 ? 0.012 : 0), p.getZ(i) * 0.94); } g.translate(0, 0.05, 0); g.computeVertexNormals(); return inFeld(g, frischFeld('brot')); }, 0],
        baton: [() => { const g = koerper([[0.001, -0.15], [0.026, -0.14], [0.042, -0.1], [0.045, 0], [0.042, 0.1], [0.026, 0.14], [0.001, 0.15]], 'baton', 10, true); g.rotateY(Math.PI / 2); g.scale(1, 0.75, 1); g.translate(0, 0.034, 0); return g; }, 0],
        kaeselaib: [() => { const g = scheibe(0.16, 0.09, 'kaeserinde', 'kaeserinde'); g.translate(0, 0.045, 0); return g; }, 0],
        kaesekeil: [kaesekeil, 0],
        kaeseblock: [() => { const g = new THREE.BoxGeometry(0.2, 0.08, 0.1); g.translate(0, 0.04, 0); return inFeld(g, frischFeld('kaese')); }, 0],
        wurst: [() => koerper(wurstUmriss(0.045, 0.3), 'wurstrosa', 12, true), 1],
        wurstschnitt: [() => { const g = scheibe(0.0445, 0.004, 'wurstschnitt', 'wurstrosa'); g.rotateZ(Math.PI / 2); return g; }, 0],
        salami: [() => koerper(wurstUmriss(0.024, 0.3), 'wurstdunkel', 10, true), 1],
        schinken: [() => { const g = koerper([[0.001, -0.12], [0.06, -0.1], [0.085, -0.04], [0.085, 0.07], [0.085, 0.1]], 'schinken', 14, true); g.scale(1, 0.72, 1); return g; }, 0],
        schinkenschnitt: [() => { const g = scheibe(0.085, 0.004, 'schinkenschnitt', 'schinken'); g.rotateZ(Math.PI / 2); g.scale(1, 0.72, 1); return g; }, 0],
        ei: [() => koerper([[0.001, -0.027], [0.014, -0.02], [0.021, -0.004], [0.018, 0.014], [0.009, 0.026], [0.001, 0.029]], 'ei', 10), 0],
    };

    // --- Lager: jede Sorte eine Liste von Plätzen, am Ende ein Zeichenaufruf je Sorte ---
    const formen = {}, plaetze = {};
    function form(sorte) {
        if (!formen[sorte]) {
            if (SORTEN[sorte]) formen[sorte] = { geo: SORTEN[sorte](), mat: GLANZ.has(sorte) ? glanz : matt };
            else { const [bau, gl] = FRISCHES[sorte]; formen[sorte] = { geo: bau(), mat: gl ? frischGlanz : frischMatt }; }
            formen[sorte].geo.computeBoundingBox();
        }
        return formen[sorte];
    }
    const masse = (sorte) => { const b = form(sorte).geo.boundingBox; return { w: b.max.x - b.min.x, h: b.max.y - b.min.y, d: b.max.z - b.min.z, unten: b.min.y }; };
    const lege = (sorte, platz) => { (plaetze[sorte] = plaetze[sorte] || []).push(platz); };
    const einzeln = (sorte) => { const f = form(sorte); return new THREE.Mesh(f.geo, f.mat); };

    const zufall = (() => { let s = 20261206; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })();
    // Regalfach füllen. o: Anfang der Vorderkante [x, y, z]; lang: Länge; entlang/hinein: Richtungen am Boden
    // (Einheitsvektoren [x, z]); reihen nach hinten, stapel nach oben; luecke: Anteil fehlender Packungen vorn
    function fach(sorte, o, lang, entlang, hinein, { reihen = 2, stapel = 1, abstand = 0.006, luecke = 0.06, tiefe = 0.4, dreh = 0 } = {}) {
        const m = masse(sorte);
        const n = Math.max(1, Math.floor((lang + abstand) / (m.w + abstand)));
        const rest = lang - n * m.w - (n - 1) * abstand;
        const ry = Math.atan2(-hinein[0], -hinein[1]) + dreh;
        const r = Math.min(reihen, Math.max(1, Math.floor(tiefe / (m.d + 0.004))));
        for (let i = 0; i < n; i++) {
            const fehlt = zufall() < luecke;            // vorn hat schon jemand zugegriffen
            for (let j = fehlt ? 1 : 0; j < r; j++) for (let s = 0; s < stapel; s++) {
                const a = rest / 2 + i * (m.w + abstand) + m.w / 2, t = 0.012 + m.d / 2 + j * (m.d + 0.004) + (zufall() - 0.5) * 0.006;
                lege(sorte, { x: o[0] + entlang[0] * a + hinein[0] * t, y: o[1] + s * m.h - m.unten, z: o[2] + entlang[1] * a + hinein[1] * t, ry: ry + (zufall() - 0.5) * 0.07 });
            }
        }
    }
    // Haufen runder Dinge in einer Kiste: m = Lage der Kiste (Matrix4), w × d Innenmaß, lagen übereinander
    const hm = new THREE.Matrix4(), hq = new THREE.Quaternion(), he = new THREE.Euler(), hp = new THREE.Vector3(), hs = new THREE.Vector3(1, 1, 1);
    function haufen(sorte, m, w, d, { lagen = 2, eng = 1, rund = true, streu = 0.25, farben } = {}) {
        const ms = masse(sorte), a = Math.max(ms.w, ms.d) * eng, hoch = ms.h * 0.78;
        for (let l = 0; l < lagen; l++) {
            const ein = l * a * 0.45, nx = Math.max(1, Math.floor((w - 2 * ein) / a)), nz = Math.max(1, Math.floor((d - 2 * ein) / (a * (rund ? 0.88 : 0.5))));
            for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) {
                if (l && zufall() < 0.22) continue;
                hp.set(-w / 2 + ein + (i + 0.5 + (j % 2 ? 0.25 : -0.25) + (zufall() - 0.5) * streu) * (w - 2 * ein) / nx, l * hoch - ms.unten + 0.004, -d / 2 + ein + (j + 0.5 + (zufall() - 0.5) * streu) * (d - 2 * ein) / nz);
                if (rund) he.set(zufall() * 6.3, zufall() * 6.3, zufall() * 6.3); else he.set((zufall() - 0.5) * 0.25, (zufall() - 0.5) * 0.9, (zufall() - 0.5) * 0.2);
                const s = 0.9 + zufall() * 0.2;
                hm.compose(hp, hq.setFromEuler(he), hs.set(s, s, s)).premultiply(m);
                lege(sorte, { m: hm.clone(), farbe: farben ? farben[Math.floor(zufall() * farben.length)] : undefined });
            }
        }
    }
    // Alles Gesammelte in die Szene stellen
    function einraeumen() {
        let anzahl = 0;
        Object.entries(plaetze).forEach(([sorte, liste]) => {
            const f = form(sorte);
            k.instanzen(f.geo, f.mat, liste);
            anzahl += liste.length;
        });
        return anzahl;
    }
    return { fach, haufen, lege, masse, einzeln, einraeumen, zufall, frischFeld, inFeld, ausFlaechen, vereine, frischBild, frischMatt, frischGlanz, etiketten, feld, matt };
}
