// Maltafel Borodino-Museum: selbst gemalte Porträts (stilisiert, keine Kopien), Karte, Gedicht, Fahne, Schilder (ohne Betonungszeichen).
const GROESSE = 2048;
const offizier1812 = (grund, rock, haar, kahl) => (c, w, h) => {
    voll(c, w, h, grund); const m = w / 2;
    c.fillStyle = rock; c.beginPath(); c.moveTo(w * 0.08, h); c.quadraticCurveTo(w * 0.14, h * 0.62, m, h * 0.58); c.quadraticCurveTo(w * 0.86, h * 0.62, w * 0.92, h); c.fill();
    c.fillStyle = '#d9a441'; [[0.2], [0.8]].forEach(([x]) => { c.beginPath(); c.ellipse(w * x, h * 0.72, w * 0.11, h * 0.035, 0, 0, 7); c.fill(); });
    for (let i = 0; i < 5; i++) { c.beginPath(); c.arc(m, h * (0.68 + i * 0.065), w * 0.022, 0, 7); c.fill(); }
    c.fillStyle = '#8f2f2a'; c.fillRect(w * 0.38, h * 0.55, w * 0.24, h * 0.07);
    c.fillStyle = '#e7bd96'; c.beginPath(); c.ellipse(m, h * 0.36, w * 0.19, h * 0.19, 0, 0, 7); c.fill();
    c.fillStyle = haar;
    if (kahl) [[-1], [1]].forEach(([s]) => { c.beginPath(); c.ellipse(m + s * w * 0.18, h * 0.34, w * 0.055, h * 0.1, 0, 0, 7); c.fill(); });
    else { c.beginPath(); c.ellipse(m, h * 0.24, w * 0.22, h * 0.1, 0, 0, 7); c.fill(); [[-1], [1]].forEach(([s]) => { c.beginPath(); c.ellipse(m + s * w * 0.17, h * 0.33, w * 0.06, h * 0.11, 0, 0, 7); c.fill(); }); }
    c.fillStyle = '#3b2a20'; [[-1], [1]].forEach(([s]) => { c.beginPath(); c.arc(m + s * w * 0.075, h * 0.35, w * 0.016, 0, 7); c.fill(); });
    c.strokeStyle = '#9a6a52'; c.lineWidth = w * 0.015; c.beginPath(); c.moveTo(m, h * 0.36); c.lineTo(m - w * 0.02, h * 0.42); c.stroke(); c.beginPath(); c.moveTo(m - w * 0.06, h * 0.47); c.lineTo(m + w * 0.06, h * 0.47); c.stroke();
};
const namensschild = (t) => (c, w, h) => { voll(c, w, h, '#f4ecd6'); schrift(c, t, w / 2, h / 2, 28, '#3b2a18'); };
const FELDER = {
    kutuzov: [360, 460, offizier1812('#4a5a48', '#2f4a36', '#d8d4cc', false)],
    bagration: [360, 460, offizier1812('#5a4a3a', '#2f4a36', '#1e1a18', false)],
    barklay: [360, 460, offizier1812('#3f4a5c', '#2f4a36', '#8f8a80', true)],
    kutuzov_name: [290, 70, namensschild('М. И. КУТУЗОВ')],
    bagration_name: [290, 70, namensschild('П. И. БАГРАТИОН')],
    barklay_name: [290, 70, namensschild('М. Б. БАРКЛАЙ')],
    maket_name: [380, 45, namensschild('БОРОДИНО, 1812')],
    karta: [720, 500, (c, w, h) => {
        voll(c, w, h, '#efe3c2'); schrift(c, 'ВОЙНА 1812 ГОДА', w / 2, 34, 38, '#5a2a18');
        c.strokeStyle = '#4f86a8'; c.lineWidth = 8; c.beginPath(); c.moveTo(60, 80); c.bezierCurveTo(120, 200, 60, 320, 130, 470); c.stroke();
        schrift(c, 'Неман', 130, 100, 30, '#2f5f80');
        c.strokeStyle = '#2b4a9e'; c.lineWidth = 7; c.beginPath(); c.moveTo(110, 270); c.bezierCurveTo(250, 240, 380, 300, 610, 240); c.stroke();
        c.fillStyle = '#2b4a9e'; c.beginPath(); c.moveTo(640, 232); c.lineTo(602, 222); c.lineTo(608, 262); c.fill();
        c.strokeStyle = '#8f2f2a'; c.setLineDash([14, 10]); c.lineWidth = 5; c.beginPath(); c.moveTo(620, 290); c.bezierCurveTo(480, 400, 300, 380, 130, 340); c.stroke(); c.setLineDash([]);
        [[270, 258, 'Смоленск'], [480, 278, 'Бородино'], [640, 244, 'Москва']].forEach(([x, y, t]) => { c.fillStyle = '#8f2f2a'; c.beginPath(); c.arc(x, y, 11, 0, 7); c.fill(); schrift(c, t, x, y - 36, 30, '#3b2a18'); });
    }],
    stikhi: [520, 640, (c, w, h) => {
        voll(c, w, h, '#f4ecd6'); schrift(c, 'М. Ю. ЛЕРМОНТОВ', w / 2, 50, 30, '#5a2a18'); schrift(c, 'БОРОДИНО', w / 2, 100, 46, '#8f2f2a');
        ['— Скажи-ка, дядя, ведь не даром', 'Москва, спаленная пожаром,', 'Французу отдана?', 'Ведь были ж схватки боевые,', 'Да, говорят, еще какие!', 'Недаром помнит вся Россия', 'Про день Бородина!'].forEach((t, i) => schrift(c, t, w / 2, 180 + i * 56, 28, '#2a2018', { dick: 400 }));
        schrift(c, '1837', w / 2, 600, 30, '#5a2a18');
    }],
    znamya: [360, 420, (c, w, h) => { voll(c, w, h, '#efe9da'); c.fillStyle = '#2f5a3c'; c.beginPath(); c.moveTo(0, 0); c.lineTo(w / 2, h / 2); c.lineTo(w, 0); c.fill(); c.beginPath(); c.moveTo(0, h); c.lineTo(w / 2, h / 2); c.lineTo(w, h); c.fill(); c.strokeStyle = '#d9a441'; c.lineWidth = 14; c.strokeRect(7, 7, w - 14, h - 14); c.fillStyle = '#d9a441'; c.beginPath(); c.arc(w / 2, h / 2, 46, 0, 7); c.fill(); schrift(c, '1812', w / 2, h / 2, 30, '#3b2a18'); }],
    rezhim: [320, 400, (c, w, h) => { voll(c, w, h, '#fbf6e8'); schrift(c, 'МУЗЕЙ', w / 2, 56, 46, '#8f2f2a'); schrift(c, 'Руками', w / 2, 150, 40); schrift(c, 'не трогать!', w / 2, 204, 40); schrift(c, 'Тихо,', w / 2, 290, 34, '#333', { dick: 400 }); schrift(c, 'пожалуйста.', w / 2, 334, 34, '#333', { dick: 400 }); }],
    kovyor: [720, 230, (c, w, h) => { voll(c, w, h, '#7a2e2a'); c.strokeStyle = '#d9a441'; c.lineWidth = 8; c.strokeRect(16, 16, w - 32, h - 32); c.strokeStyle = '#e9d9b4'; c.lineWidth = 4; c.strokeRect(34, 34, w - 68, h - 68); }],
};
