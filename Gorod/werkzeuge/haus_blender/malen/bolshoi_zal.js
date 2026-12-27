// Maltafel Bolschoi-Zuschauerraum: Deckengemälde, Brüstungen, Nummern, Schilder, Programmheft, Noten.
const GROESSE = 2048;
const GOLD = '#d9ac4e', HELL = '#f6dfa0', ROT = '#7d141c';

function muse(c, x, y, r, a, kleid) {      // schwebende Figur auf Wolke
    c.save(); c.translate(x, y); c.rotate(a);
    wolke(c, 0, r * 0.9, r * 2.6, 'rgba(255,250,240,.92)');
    form(c, kleid, [[-r * 0.55, r * 0.85], [r * 0.55, r * 0.85], [r * 0.22, -r * 0.1], [-r * 0.22, -r * 0.1]]);
    strich(c, '#eec3a2', r * 0.14, [[-r * 0.2, 0], [-r * 0.75, -r * 0.45]]); strich(c, '#eec3a2', r * 0.14, [[r * 0.2, 0], [r * 0.7, r * 0.2]]);
    kreis(c, 0, -r * 0.35, r * 0.24, '#eec3a2'); kreis(c, 0, -r * 0.52, r * 0.2, '#7a4a28');
    c.restore();
}
function plafon(c, w, h) {
    voll(c, w, h, '#efe3c6');
    const x = w / 2, y = h / 2, R = w * 0.49;
    kreis(c, x, y, R, GOLD); kreis(c, x, y, R * 0.95, '#f3e7c8');
    const g = c.createRadialGradient(x, y, R * 0.1, x, y, R * 0.9); g.addColorStop(0, '#f8e7b4'); g.addColorStop(0.45, '#bcd7ea'); g.addColorStop(1, '#6f9cc4');
    kreis(c, x, y, R * 0.9, g);
    const kleider = ['#b8473f', '#3f6fa4', '#4f8a5c', '#c98a3f', '#7a5a96', '#d8d2c2', '#2f7a82', '#a8324a', '#5a70b0'];
    for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2; muse(c, x + Math.sin(a) * R * 0.62, y - Math.cos(a) * R * 0.62, R * 0.12, a, kleider[i % 9]); }
    c.strokeStyle = GOLD; c.lineWidth = R * 0.03; c.beginPath(); c.arc(x, y, R * 0.34, 0, 7); c.stroke();
    for (let i = 0; i < 36; i++) { const a = i / 36 * Math.PI * 2; strich(c, GOLD, R * 0.012, [[x + Math.sin(a) * R * 0.34, y - Math.cos(a) * R * 0.34], [x + Math.sin(a) * R * (i % 2 ? 0.4 : 0.44), y - Math.cos(a) * R * (i % 2 ? 0.4 : 0.44)]]); }
}
function bruestung(c, w, h) {
    voll(c, w, h, '#f0e4c4');
    c.fillStyle = GOLD; c.fillRect(0, 0, w, h * 0.09); c.fillRect(0, h * 0.86, w, h * 0.14);
    for (let x = 0; x < w; x += w / 4) {
        const m = x + w / 8;
        strich(c, GOLD, 5, [[x + 6, h * 0.18], [x + w / 4 - 6, h * 0.18], [x + w / 4 - 6, h * 0.76], [x + 6, h * 0.76], [x + 6, h * 0.18]]);
        c.strokeStyle = GOLD; c.lineWidth = 5; [-1, 1].forEach(s => { c.beginPath(); c.arc(m + s * 16, h * 0.47, 17, 0, 7); c.stroke(); c.beginPath(); c.arc(m + s * 38, h * 0.52, 8, 0, 7); c.stroke(); });
        kreis(c, m, h * 0.34, 9, GOLD); kreis(c, m, h * 0.64, 6, GOLD);
    }
}
function nummer(t) { return (c, w, h) => { voll(c, w, h, GOLD); voll(c, w * 1, h, GOLD); c.fillStyle = '#f7e7b0'; c.fillRect(3, 3, w - 6, h - 6); schrift(c, t, w / 2, h / 2 + 2, h * 0.72, '#4a2a10'); }; }
function schild(t, px, grund = '#4a0c12') { return (c, w, h) => { voll(c, w, h, grund); c.strokeStyle = GOLD; c.lineWidth = 5; c.strokeRect(5, 5, w - 10, h - 10); schrift(c, t, w / 2, h / 2 + 3, px, HELL, { max: w - 26 }); }; }
const FELDER = {
    plafon: [720, 720, plafon],
    bruestung: [512, 120, bruestung],
    wappen: [240, 150, (c, w, h) => { voll(c, w, h, ROT); c.strokeStyle = GOLD; c.lineWidth = 8; c.strokeRect(6, 6, w - 12, h - 12); const x = w / 2; strich(c, HELL, 7, [[x - 42, 112], [x - 58, 66], [x - 30, 34], [x - 26, 92], [x + 26, 92], [x + 30, 34], [x + 58, 66], [x + 42, 112]]); [-30, 0, -12, 12, 30].forEach(d => strich(c, HELL, 3, [[x + d, 40], [x + d * 0.6, 92]])); strich(c, HELL, 9, [[x - 44, 114], [x + 44, 114]]); }],
    s_bolshoi: [760, 100, schild('БОЛЬШОЙ ТЕАТР', 66)],
    s_vykhod: [240, 80, schild('ВЫХОД', 48, '#1d6b3a')],
    s_orkestr: [200, 60, schild('ОРКЕСТР', 32)],
    s_lozha: [200, 60, schild('ЛОЖА  А', 34)],
    r1: [52, 52, nummer('1')], r2: [52, 52, nummer('2')], r3: [52, 52, nummer('3')], r4: [52, 52, nummer('4')],
    r5: [52, 52, nummer('5')], r6: [52, 52, nummer('6')], r7: [52, 52, nummer('7')], r8: [52, 52, nummer('8')],
    programm: [220, 300, (c, w, h) => { voll(c, w, h, ROT); c.strokeStyle = GOLD; c.lineWidth = 6; c.strokeRect(10, 10, w - 20, h - 20); schrift(c, 'БОЛЬШОЙ ТЕАТР', w / 2, 46, 24, HELL, { max: w - 30 }); schrift(c, 'Лебединое', w / 2, 130, 36, '#fff6de', { max: w - 30 }); schrift(c, 'озеро', w / 2, 172, 36, '#fff6de'); schrift(c, 'П. И. Чайковский', w / 2, 232, 19, HELL); schrift(c, 'программа', w / 2, 266, 19, HELL); }],
    noten: [200, 140, (c, w, h) => { voll(c, w, h, '#fbf7ea'); for (let k = 0; k < 4; k++) { const y = 16 + k * 32; for (let i = 0; i < 5; i++) strich(c, '#555', 1, [[8, y + i * 5], [w - 8, y + i * 5]]); const z = zufall(k + 3); for (let i = 0; i < 9; i++) { const x = 18 + i * 19, yy = y + Math.floor(z() * 5) * 5; kreis(c, x, yy, 3.4, '#111'); strich(c, '#111', 1.4, [[x + 3, yy], [x + 3, yy - 15]]); } } }],
    boden_gang: [128, 768, (c, w, h) => { voll(c, w, h, '#5e0d15'); c.fillStyle = GOLD; c.fillRect(9, 0, 6, h); c.fillRect(w - 15, 0, 6, h); c.fillStyle = '#93202a'; c.fillRect(20, 0, w - 40, h); for (let y = 24; y < h; y += 48) { form(c, '#b5862f', [[w / 2 - 14, y], [w / 2, y - 16], [w / 2 + 14, y], [w / 2, y + 16]]); kreis(c, w / 2, y, 5, '#5e0d15'); } }],
};
