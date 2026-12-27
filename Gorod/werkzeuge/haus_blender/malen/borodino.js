// Maltafel Borodino: Inschriften, Wegweiser und die Karte am Eingang (Schilder ohne Betonungszeichen).
const GROESSE = 1024;
const stein = (c, w, h, zeilen, gr) => { voll(c, w, h, '#26242a'); c.strokeStyle = '#caa24a'; c.lineWidth = 5; c.strokeRect(6, 6, w - 12, h - 12); zeilen.forEach((t, i) => schrift(c, t, w / 2, h * (i + 0.7) / (zeilen.length + 0.4), gr, '#e9c36a')); };
const weiser = (text) => (c, w, h) => { voll(c, w, h, '#e9d9b4'); schrift(c, text, w / 2, h / 2, 46, '#3b2a18'); };
const FELDER = {
    doska: [440, 280, (c, w, h) => stein(c, w, h, ['ГЕРОЯМ', 'БОРОДИНСКОГО', 'СРАЖЕНИЯ', '1812'], 38)],
    grab: [560, 80, (c, w, h) => stein(c, w, h, ['П. И. БАГРАТИОН'], 46)],
    regiment1: [300, 180, (c, w, h) => stein(c, w, h, ['ГЕРОЯМ', '1812 ГОДА'], 40)],
    regiment2: [300, 180, (c, w, h) => stein(c, w, h, ['СЛАВА', 'ПАВШИМ'], 40)],
    weiser1: [300, 60, weiser('МУЗЕЙ →')],
    weiser2: [300, 60, weiser('← СТАНЦИЯ')],
    karta: [490, 290, (c, w, h) => {
        voll(c, w, h, '#efe6cc'); schrift(c, 'БОРОДИНСКОЕ ПОЛЕ', w / 2, 24, 28, '#5a2a18');
        c.strokeStyle = '#4f86a8'; c.lineWidth = 9; c.beginPath(); c.moveTo(0, 90); c.bezierCurveTo(130, 40, 260, 130, w, 70); c.stroke();
        c.strokeStyle = '#9a7a4a'; c.lineWidth = 3; c.setLineDash([10, 8]); c.beginPath(); c.moveTo(40, h); c.bezierCurveTo(150, 200, 300, 260, w - 30, 110); c.stroke(); c.setLineDash([]);
        [[150, 180, 'флеши'], [270, 150, 'батарея'], [390, 190, 'музей'], [80, 230, 'монастырь']].forEach(([x, y, t]) => { c.fillStyle = '#8f2f2a'; c.beginPath(); c.arc(x, y, 9, 0, 7); c.fill(); schrift(c, t, x, y + 26, 24, '#3b2a18'); });
        for (let i = 0; i < 5; i++) { c.fillStyle = '#2f6b3f'; c.fillRect(120 + i * 62, 112 + (i % 2) * 8, 34, 14); c.fillStyle = '#2b4a9e'; c.fillRect(100 + i * 66, 228 + (i % 3) * 6, 34, 14); }
    }],
};
