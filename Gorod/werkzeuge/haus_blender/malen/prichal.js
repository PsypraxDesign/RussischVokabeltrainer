const GROESSE = 1024;
function schild(c, w, h, grund, rand, zeilen) {
    voll(c, w, h, grund); c.strokeStyle = rand; c.lineWidth = 6; c.strokeRect(5, 5, w - 10, h - 10);
    zeilen.forEach(([t, y, px, f]) => schrift(c, t, w / 2, y * h, px, f, { font: 'Arial', max: w - 24 }));
}
const FELDER = {
    pirs: [240, 90, (c, w, h) => schild(c, w, h, '#1f3550', '#f4efe0', [['ПРИЧАЛ № 1', 0.54, 34, '#f4efe0']])],
    pfeil: [220, 92, (c, w, h) => schild(c, w, h, '#1d5a8a', '#f4f4f4', [['К ЛОДКЕ', 0.34, 30, '#fff'], ['↑', 0.72, 34, '#fff']])],
    parol: [200, 130, (c, w, h) => schild(c, w, h, '#f4f1e6', '#c0241c', [['СТОЙ!', 0.32, 40, '#c0241c'], ['СКАЖИ ПАРОЛЬ', 0.7, 22, '#1c1c1c']])],
    nomer: [160, 100, (c, w, h) => { voll(c, w, h, '#47535f'); schrift(c, '51', w / 2, h * 0.54, 74, '#f4f4f4', { font: 'Arial' }); }],
    wimpel: [72, 48, (c, w, h) => { voll(c, w, h, '#1f4f9a'); schrift(c, '★', w / 2, h * 0.54, 34, '#f4f4f4', { font: 'Arial' }); }],
    n_kreyser: [200, 32, (c, w, h) => { voll(c, w, h, '#7d8b99'); schrift(c, 'СЕВЕРНЫЙ', w / 2, h * 0.55, 26, '#f4f4f4', { font: 'Arial', max: w - 8 }); }],
    n_ledokol: [160, 32, (c, w, h) => { voll(c, w, h, '#d0322a'); schrift(c, 'МЕДВЕДЬ', w / 2, h * 0.55, 25, '#fff', { font: 'Arial', max: w - 8 }); }],
    n_korvet: [160, 32, (c, w, h) => { voll(c, w, h, '#aebccb'); schrift(c, 'МОРЖ', w / 2, h * 0.55, 27, '#1f3550', { font: 'Arial', max: w - 8 }); }],
    n_kater: [144, 32, (c, w, h) => { voll(c, w, h, '#4f7d78'); schrift(c, 'ТЮЛЕНЬ', w / 2, h * 0.55, 25, '#fff', { font: 'Arial', max: w - 8 }); }],
    flag: [92, 64, (c, w, h) => { voll(c, w, h, '#f4f4f4'); c.fillStyle = '#d0322a'; c.fillRect(0, h * 0.72, w, h * 0.28); schrift(c, 'БОРЩ', w / 2, h * 0.36, 24, '#1f3550', { font: 'Arial', max: w - 8 }); }],
};
