const GROESSE = 1024;
// Schild am Schott: weiß auf dunkelblau, ohne Betonungszeichen
function schott(c, w, h, text) { voll(c, w, h, '#1f3550'); c.strokeStyle = '#e8e2cf'; c.lineWidth = 3; c.strokeRect(5, 5, w - 10, h - 10); schrift(c, text, w / 2, h / 2 + 1, 36, '#f4efe0', { font: 'Arial', max: w - 26 }); }
const FELDER = {
    sch_kambuz: [260, 66, (c, w, h) => schott(c, w, h, 'КАМБУЗ')],
    sch_post: [260, 66, (c, w, h) => schott(c, w, h, 'ЦЕНТРАЛЬНЫЙ ПОСТ')],
    sch_kubrik: [260, 66, (c, w, h) => schott(c, w, h, 'КУБРИК')],
    sch_torpedy: [260, 66, (c, w, h) => schott(c, w, h, 'ТОРПЕДНЫЙ ОТСЕК')],
    zifferblatt: [128, 128, (c, w, h) => {
        voll(c, w, h, '#3a3d40'); kreis(c, 64, 64, 62, '#f2eedd');
        for (let i = 0; i <= 10; i++) { const a = Math.PI * (0.75 + i * 0.15); strich(c, '#222', i % 5 ? 2 : 4, [[64 + Math.cos(a) * 44, 64 + Math.sin(a) * 44], [64 + Math.cos(a) * 55, 64 + Math.sin(a) * 55]]); }
        strich(c, '#c0392b', 5, [[64, 64], [34, 40]]); kreis(c, 64, 64, 7, '#222'); schrift(c, 'атм', 64, 96, 18, '#333', { font: 'Arial' });
    }],
    uhr: [128, 128, (c, w, h) => {
        voll(c, w, h, '#3a3d40'); kreis(c, 64, 64, 62, '#f6f2e4');
        for (let i = 1; i <= 12; i++) { const a = i / 12 * Math.PI * 2 - Math.PI / 2; schrift(c, String(i), 64 + Math.cos(a) * 46, 65 + Math.sin(a) * 46, 16, '#1c1c1c', { font: 'Arial' }); }
        strich(c, '#1c1c1c', 6, [[64, 64], [64, 34]]); strich(c, '#1c1c1c', 4, [[64, 64], [96, 76]]); kreis(c, 64, 64, 5, '#c0392b');
    }],
    kompass: [128, 128, (c, w, h) => {
        voll(c, w, h, '#8a6b30'); kreis(c, 64, 64, 61, '#f3ecd6');
        for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; strich(c, '#444', 2, [[64 + Math.cos(a) * 40, 64 + Math.sin(a) * 40], [64 + Math.cos(a) * 54, 64 + Math.sin(a) * 54]]); }
        form(c, '#c0392b', [[64, 26], [73, 64], [55, 64]]); form(c, '#2a3a55', [[64, 102], [73, 64], [55, 64]]); schrift(c, 'С', 64, 17, 18, '#222'); schrift(c, 'Ю', 64, 113, 18, '#222'); schrift(c, 'З', 16, 65, 18, '#222'); schrift(c, 'В', 112, 65, 18, '#222');
    }],
    seekarte: [340, 270, (c, w, h) => {
        voll(c, w, h, '#cfe0dc'); c.strokeStyle = 'rgba(60,90,110,.35)'; c.lineWidth = 1; for (let x = 0; x < w; x += 34) strich(c, 'rgba(60,90,110,.3)', 1, [[x, 0], [x, h]]); for (let y = 0; y < h; y += 34) strich(c, 'rgba(60,90,110,.3)', 1, [[0, y], [w, y]]);
        form(c, '#d8c592', [[0, 190], [50, 170], [78, 200], [110, 150], [130, 190], [170, 205], [215, 180], [260, 225], [340, 200], [340, 270], [0, 270]]);
        strich(c, '#c0392b', 3, [[118, 168], [130, 120], [185, 90], [260, 58]]); kreis(c, 118, 170, 5, '#222'); kreis(c, 260, 58, 6, '#c0392b');
        schrift(c, 'БАРЕНЦЕВО МОРЕ', 190, 34, 22, '#24485f', { font: 'Arial' }); schrift(c, 'Мурманск', 80, 232, 18, '#4a3520'); schrift(c, 'с', 315, 34, 18, '#222'); form(c, '#222', [[315, 8], [322, 24], [308, 24]]);
    }],
    tafel_ahoi: [200, 220, (c, w, h) => {
        voll(c, w, h, '#f1ead2'); c.strokeStyle = '#1f3550'; c.lineWidth = 6; c.strokeRect(6, 6, w - 12, h - 12); schrift(c, 'КОМАНДЫ', w / 2, 34, 26, '#8a1f1f');
        ['Полный вперёд!', 'Стоп машина!', 'Лево руля!', 'Право руля!', 'Погружение!', 'Всплытие!'].forEach((t, i) => schrift(c, t, w / 2, 70 + i * 26, 19, '#1f2a3a', { max: w - 24 }));
    }],
    plakat_chef: [200, 236, (c, w, h) => {
        voll(c, w, h, '#f1e2bd'); verlauf(c, w, 150, '#e9b96a', '#f6dfae'); kreis(c, 100, 100, 36, '#eec3a2'); voll(c, 0, 0, 0, '#000');
        c.fillStyle = '#fff'; c.beginPath(); c.ellipse(100, 58, 40, 24, 0, 0, 7); c.fill(); c.fillRect(70, 58, 60, 18); [-13, 13].forEach(d => kreis(c, 100 + d, 96, 4, '#33241a')); strich(c, '#a8443c', 4, [[86, 115], [100, 122], [114, 115]]);
        form(c, '#fff', [[62, 150], [100, 130], [138, 150], [150, 170], [50, 170]]); schrift(c, 'Щи да каша —', w / 2, 192, 24, '#8a1f1f', { max: w - 16 }); schrift(c, 'пища наша!', w / 2, 218, 24, '#8a1f1f', { max: w - 16 });
    }],
    plakat_stille: [240, 196, (c, w, h) => {
        voll(c, w, h, '#1f3550'); kreis(c, 62, 80, 32, '#eec3a2'); [-11, 11].forEach(d => kreis(c, 62 + d, 74, 4, '#222')); strich(c, '#a8443c', 4, [[56, 96], [68, 96]]); voll(c, 0, 0, 0, '#000'); c.fillStyle = '#eec3a2'; c.fillRect(57, 86, 10, 44);
        schrift(c, 'ТИШИНА', 166, 66, 30, '#ffe08a', { max: 140 }); schrift(c, 'в отсеке!', 166, 104, 26, '#fff', { max: 140 }); schrift(c, 'Акустик слушает', w / 2, 166, 22, '#cfe0ee', { max: w - 20 });
    }],
    museum: [240, 120, (c, w, h) => { voll(c, w, h, '#f4efe0'); c.strokeStyle = '#8a6b30'; c.lineWidth = 6; c.strokeRect(5, 5, w - 10, h - 10); schrift(c, 'МУЗЕЙ', w / 2, 42, 34, '#1f3550'); schrift(c, 'Руками не трогать!', w / 2, 84, 22, '#8a1f1f', { max: w - 20 }); }],
    rezept: [200, 236, (c, w, h) => {
        voll(c, w, h, '#f3e6bf'); kreis(c, 160, 196, 22, 'rgba(150,40,40,.28)'); kreis(c, 40, 40, 14, 'rgba(120,80,30,.22)'); const F = '"Segoe Print", "Comic Sans MS", cursive';
        schrift(c, 'БОРЩ', w / 2, 34, 32, '#8a1f1f', { font: F }); ['свёкла — 2 шт.', 'капуста — полкочана', 'морковь — 1 шт.', 'картошка — 4 шт.', 'соль по вкусу', 'и много любви!'].forEach((t, i) => schrift(c, t, w / 2, 74 + i * 28, 17, '#2b2a55', { font: F, max: w - 18 }));
    }],
    kalender: [140, 180, (c, w, h) => { voll(c, w, h, '#fbf8ee'); voll(c, w, 40, '#a8302a'); schrift(c, 'ДЕКАБРЬ', w / 2, 21, 22, '#fff', { font: 'Arial' }); for (let i = 0; i < 31; i++) schrift(c, String(i + 1), 16 + (i % 7) * 18, 62 + Math.floor(i / 7) * 24, 13, i % 7 === 6 ? '#a8302a' : '#222', { font: 'Arial' }); }],
    salz: [70, 70, (c, w, h) => { voll(c, w, h, '#e9e2d3'); schrift(c, 'СОЛЬ', w / 2, h / 2, 24, '#2a4a7a', { font: 'Arial' }); }],
    foto_boot: [200, 140, (c, w, h) => {
        voll(c, w, h, '#efe8d8'); verlauf(c, w, 96, '#9aa9ae', '#c9cfc8'); c.fillStyle = '#5b6c74'; c.fillRect(0, 96, w, 44);
        form(c, '#2b3338', [[20, 98], [60, 86], [160, 86], [188, 98], [150, 108], [46, 108]]); c.fillStyle = '#2b3338'; c.fillRect(92, 62, 34, 26); strich(c, '#2b3338', 4, [[108, 62], [108, 34]]); c.strokeStyle = '#efe8d8'; c.lineWidth = 10; c.strokeRect(0, 0, w, h);
    }],
    foto_familie: [170, 160, (c, w, h) => { portraet(c, w, h, { haare: 'zoepfe', haar: '#8a5a30', kleid: '#4f7196', grund: '#d8c9a8' }); c.strokeStyle = '#f4efe0'; c.lineWidth = 12; c.strokeRect(0, 0, w, h); }],
};
