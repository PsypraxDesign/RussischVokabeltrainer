const GROESSE = 1024;
function schild(c, w, h, grund, rand, zeilen) {
    voll(c, w, h, grund); c.strokeStyle = rand; c.lineWidth = 6; c.strokeRect(5, 5, w - 10, h - 10);
    zeilen.forEach(([t, y, px, f]) => schrift(c, t, w / 2, y * h, px, f, { font: 'Arial', max: w - 24 }));
}
const FELDER = {
    stoi: [200, 156, (c, w, h) => schild(c, w, h, '#f4f1e6', '#c0241c', [['СТОЙ!', 0.3, 44, '#c0241c'], ['ПРЕДЪЯВИ', 0.58, 27, '#1c1c1c'], ['ПРОПУСК', 0.8, 27, '#1c1c1c']])],
    kpp: [190, 100, (c, w, h) => schild(c, w, h, '#1f3550', '#f4efe0', [['КПП', 0.54, 50, '#f4efe0']])],
    km: [190, 136, (c, w, h) => schild(c, w, h, '#1d5a8a', '#f4f4f4', [['СЕВЕРОМОРСК', 0.34, 24, '#fff'], ['↑  1 км', 0.68, 32, '#fff']])],
    gorod: [220, 84, (c, w, h) => schild(c, w, h, '#f4f4ee', '#1c1c1c', [['СЕВЕРОМОРСК', 0.54, 28, '#1c1c1c']])],
    nomer: [160, 44, (c, w, h) => schild(c, w, h, '#1c1c1c', '#f4f4f4', [['БОРЩ 51', 0.56, 26, '#f4f4f4']])],
    thermometer: [52, 190, (c, w, h) => {
        voll(c, w, h, '#f7f4ea'); c.fillStyle = '#c0241c'; c.fillRect(w / 2 - 3, h * 0.68, 6, h * 0.22); kreis(c, w / 2, h * 0.9, 8, '#c0241c'); strich(c, '#888', 2, [[w / 2, h * 0.12], [w / 2, h * 0.68]]);
        [['+20', 0.14], ['0', 0.34], ['−20', 0.68]].forEach(([t, y]) => { schrift(c, t, 14, y * h, 13, '#222', { font: 'Arial' }); strich(c, '#222', 2, [[w / 2 - 2, y * h], [w / 2 + 10, y * h]]); });
    }],
    propusk: [180, 130, (c, w, h) => {
        voll(c, w, h, '#f6ecd0'); c.strokeStyle = '#8a1f1f'; c.lineWidth = 4; c.strokeRect(5, 5, w - 10, h - 10);
        schrift(c, 'ОСОБЫЙ ПРОПУСК', w / 2, 24, 17, '#8a1f1f', { max: w - 16 }); schrift(c, 'Министерство Борща', w / 2, 46, 14, '#2a2118', { max: w - 16 });
        schrift(c, 'ИГРУШЕЧНЫЙ', w / 2, 64, 13, '#2f5a8a', { max: w - 16 }); c.strokeStyle = '#2f5a8a'; c.lineWidth = 3; c.beginPath(); c.arc(132, 98, 22, 0, 7); c.stroke(); schrift(c, '★', 132, 99, 24, '#2f5a8a');
    }],
    plan: [240, 144, (c, w, h) => {
        voll(c, w, h, '#e8e2cc'); c.fillStyle = '#9cc0d0'; c.fillRect(0, 0, w, 38); strich(c, '#8a6a4a', 5, [[20, h], [70, 100], [120, 90], [190, 60], [220, 40]]); kreis(c, 120, 90, 7, '#c0241c'); schrift(c, 'КПП', 122, 112, 16, '#222'); schrift(c, 'ФЬОРД', 60, 20, 16, '#24485f');
    }],
    uhr: [90, 90, (c, w, h) => { voll(c, w, h, '#3a3d40'); kreis(c, 45, 45, 43, '#f6f2e4'); for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; strich(c, '#222', 2, [[45 + Math.cos(a) * 34, 45 + Math.sin(a) * 34], [45 + Math.cos(a) * 40, 45 + Math.sin(a) * 40]]); } strich(c, '#222', 5, [[45, 45], [45, 22]]); strich(c, '#222', 3, [[45, 45], [68, 52]]); }],
};
