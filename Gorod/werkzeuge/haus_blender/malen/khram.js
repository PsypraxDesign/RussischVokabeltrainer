const GROESSE = 1024;
const ranke = (c, w, h, grund, a, b) => { voll(c, w, h, grund); const n = 2; for (let i = 0; i < n; i++) { const x = (i + 0.5) * w / n; blume(c, x, h * 0.5, h * 0.24, i % 2 ? a : b, '#e0ac34', 8); c.strokeStyle = '#4c8260'; c.lineWidth = 5; c.beginPath(); c.moveTo(x + h * 0.26, h * 0.5); c.quadraticCurveTo(x + w / n / 2, h * (i % 2 ? 0.12 : 0.88), x + w / n - h * 0.26, h * 0.5); c.stroke(); } c.fillStyle = '#e0ac34'; c.fillRect(0, 0, w, 8); c.fillRect(0, h - 8, w, 8); };
const FELDER = {
    band1: [330, 200, (c, w, h) => ranke(c, w, h, '#f0e6d2', '#2f7a8a', '#b8412f')],
    band2: [330, 200, (c, w, h) => ranke(c, w, h, '#2f5f73', '#f0d9a0', '#d9694f')],
    tafel: [480, 300, (c, w, h) => { voll(c, w, h, '#efe9da'); c.strokeStyle = '#3f7a55'; c.lineWidth = 8; c.strokeRect(8, 8, w - 16, h - 16); schrift(c, 'ПОКРОВСКИЙ СОБОР', w / 2, 58, 38, '#3f7a55'); schrift(c, 'Храм Василия Блаженного', w / 2, 112, 28); schrift(c, '1555–1561', w / 2, 164, 36); schrift(c, 'музей и действующий храм', w / 2, 214, 24, '#333', { dick: 400 }); schrift(c, 'зодчие Барма и Постник', w / 2, 254, 24, '#333', { dick: 400 }); }],
    kassa: [420, 110, (c, w, h) => { voll(c, w, h, '#8f2f2a'); schrift(c, 'КАССА', w / 2, h / 2, 64, '#fff4dc'); }],
    preise: [300, 380, (c, w, h) => { voll(c, w, h, '#fbf6e8'); schrift(c, 'МУЗЕЙ', w / 2, 44, 40, '#8f2f2a'); schrift(c, 'открыт', w / 2, 100, 30); schrift(c, '10:00–18:00', w / 2, 146, 36); schrift(c, 'первая среда', w / 2, 220, 26, '#333', { dick: 400 }); schrift(c, 'месяца –', w / 2, 254, 26, '#333', { dick: 400 }); schrift(c, 'выходной', w / 2, 290, 30, '#8f2f2a'); }],
    inschrift: [620, 150, (c, w, h) => { voll(c, w, h, '#8d8780'); schrift(c, 'ГРАЖДАНИНУ МИНИНУ', w / 2, 36, 32, '#e9c36a'); schrift(c, 'И КНЯЗЮ ПОЖАРСКОМУ', w / 2, 76, 32, '#e9c36a'); schrift(c, 'БЛАГОДАРНАЯ РОССІЯ 1818', w / 2, 116, 28, '#e9c36a'); }],
};
