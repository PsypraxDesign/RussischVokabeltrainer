// Fitnessraum: Anatomie-Plakat (Vorder- und Rückansicht), Motivationsplakat, Anzeige am Laufband, Uhr, Waage.
const GROESSE = 1024;
// Körper: Mitte x, Scheitel y = 66; hinten = Rückansicht
function koerper(c, x, hinten) {
    const haut = '#f0c4a0', linie = '#8a5a40', hose = '#3f5f8a', hemd = '#e8ecf2';
    c.strokeStyle = linie; c.lineWidth = 2.5;
    const f = (farbe, pkt) => { form(c, farbe, pkt); c.stroke(); };
    // Beine
    f(haut, [[x - 40, 318], [x - 4, 318], [x - 8, 470], [x - 34, 470]]); f(haut, [[x + 4, 318], [x + 40, 318], [x + 34, 470], [x + 8, 470]]);
    f('#555a66', [[x - 36, 468], [x - 7, 468], [x - 5, 494], [x - 48, 494]]); f('#555a66', [[x + 7, 468], [x + 36, 468], [x + 48, 494], [x + 5, 494]]);
    f(hose, [[x - 46, 280], [x + 46, 280], [x + 42, 336], [x + 4, 336], [x, 312], [x - 4, 336], [x - 42, 336]]);
    // Arme
    [-1, 1].forEach(s => { f(haut, [[x + s * 46, 182], [x + s * 72, 194], [x + s * 82, 258], [x + s * 90, 326], [x + s * 72, 330], [x + s * 60, 262], [x + s * 45, 222]]); kreis(c, x + s * 82, 342, 14, haut); c.stroke(); });
    // Rumpf
    f(haut, [[x - 14, 148], [x + 14, 148], [x + 16, 170], [x - 16, 170]]);
    f(hinten ? haut : hemd, [[x - 16, 168], [x + 16, 168], [x + 52, 182], [x + 44, 230], [x + 42, 282], [x - 42, 282], [x - 44, 230], [x - 52, 182]]);
    if (hinten) { strich(c, '#b07a5c', 4, [[x, 180], [x, 276]]); for (let y = 186; y < 276; y += 13) strich(c, '#b07a5c', 3, [[x - 7, y], [x + 7, y]]); [-1, 1].forEach(s => strich(c, '#c08a68', 3, [[x + s * 14, 196], [x + s * 36, 214], [x + s * 26, 236]])); }
    else { strich(c, '#aab4c4', 2, [[x, 200], [x, 282]]); kreis(c, x, 256, 2.5, '#8a93a6'); }
    // Kopf
    c.fillStyle = haut; c.beginPath(); c.ellipse(x, 110, 34, 42, 0, 0, 7); c.fill(); c.stroke();
    if (hinten) { c.fillStyle = '#6b4226'; c.beginPath(); c.ellipse(x, 102, 36, 38, 0, 0, 7); c.fill(); c.stroke(); }
    else {
        c.fillStyle = '#6b4226'; c.beginPath(); c.ellipse(x, 90, 36, 26, 0, Math.PI, 0); c.fill();
        [-1, 1].forEach(s => kreis(c, x + s * 12, 108, 3.5, '#33241a')); strich(c, '#a8443c', 2.5, [[x - 10, 130], [x, 134], [x + 10, 130]]); strich(c, linie, 2, [[x, 112], [x - 3, 120], [x + 2, 121]]);
    }
    [-1, 1].forEach(s => { kreis(c, x + s * 35, 112, 6, haut); });
    // Knie
    [-1, 1].forEach(s => { c.beginPath(); c.arc(x + s * 21, 364, 8, 0.2, 2.9); c.stroke(); });
}
function beschrift(c, t, x, y, zx, zy) { strich(c, '#c0392b', 2, [[x, y + 9], [zx, zy]]); kreis(c, zx, zy, 3.5, '#c0392b'); schrift(c, t, x, y, 19, '#22303f', { max: 100 }); }
const FELDER = {
    anatomie: [600, 520, (c, w, h) => {
        voll(c, w, h, '#f6f1e3'); c.fillStyle = '#2f5f7a'; c.fillRect(0, 0, w, 52); schrift(c, 'ТЕЛО ЧЕЛОВЕКА', w / 2, 27, 30, '#fff');
        koerper(c, 150, false); koerper(c, 450, true);
        beschrift(c, 'голова', 250, 82, 178, 96); beschrift(c, 'шея', 252, 140, 166, 160); beschrift(c, 'грудь', 250, 192, 176, 204); beschrift(c, 'живот', 252, 244, 168, 250); beschrift(c, 'колено', 252, 364, 176, 366); beschrift(c, 'нога', 250, 440, 172, 432);
        beschrift(c, 'плечо', 46, 140, 100, 188); beschrift(c, 'рука', 40, 270, 74, 278);
        beschrift(c, 'спина', 555, 190, 472, 218);
        schrift(c, 'спереди', 150, 508, 16, '#66707c'); schrift(c, 'сзади', 450, 508, 16, '#66707c');
    }],
    motto: [300, 390, (c, w, h) => { verlauf(c, w, h, '#f7b05c', '#e2604a'); kreis(c, w * 0.74, 84, 40, '#ffe9a8'); form(c, '#7a3550', [[0, 300], [110, 180], [190, 270], [240, 215], [300, 280], [300, 390], [0, 390]]); strich(c, '#2a2030', 12, [[150, 160], [142, 212]]); kreis(c, 152, 138, 16, '#2a2030'); strich(c, '#2a2030', 10, [[142, 212], [116, 240], [92, 236]]); strich(c, '#2a2030', 10, [[142, 212], [172, 232], [170, 270]]); strich(c, '#2a2030', 9, [[148, 172], [120, 184], [108, 164]]); strich(c, '#2a2030', 9, [[148, 172], [176, 188], [196, 176]]); schrift(c, 'ДВИЖЕНИЕ —', w / 2, 318, 34, '#fff', { max: 270 }); schrift(c, 'ЭТО ЖИЗНЬ!', w / 2, 358, 34, '#fff', { max: 270 }); }],
    anzeige: [200, 110, (c, w, h) => { voll(c, w, h, '#0f1c24'); schrift(c, '5,8 км/ч', w / 2, 36, 34, '#7df0c0', { font: 'Arial' }); schrift(c, 'время 12:04', w / 2, 68, 20, '#9fd8ff', { font: 'Arial' }); strich(c, '#f2a65a', 6, [[20, 92], [60, 92], [70, 80], [100, 98], [120, 92], [180, 92]]); }],
    uhr: [220, 220, (c, w, h) => { voll(c, w, h, '#fbf8ee'); for (let i = 1; i < 13; i++) { const a = i * Math.PI / 6; schrift(c, String(i), w / 2 + Math.sin(a) * 82, h / 2 - Math.cos(a) * 82, 26, '#222', { font: 'Arial' }); } strich(c, '#1b1b1b', 9, [[w / 2, h / 2], [w / 2 + 40, h / 2 + 22]]); strich(c, '#1b1b1b', 6, [[w / 2, h / 2], [w / 2, h / 2 - 70]]); kreis(c, w / 2, h / 2, 8, '#c0392b'); }],
    zifferblatt: [160, 160, (c, w, h) => { voll(c, w, h, '#fbf8ee'); c.strokeStyle = '#333'; for (let i = 0; i <= 12; i++) { const a = -2.3 + i * 0.383; strich(c, '#333', i % 2 ? 2 : 3, [[w / 2 + Math.sin(a) * 52, h / 2 - Math.cos(a) * 52], [w / 2 + Math.sin(a) * 66, h / 2 - Math.cos(a) * 66]]); if (i % 2 === 0) schrift(c, String(i * 10), w / 2 + Math.sin(a) * 40, h / 2 - Math.cos(a) * 40, 14, '#222', { font: 'Arial' }); } schrift(c, 'кг', w / 2, h / 2 + 26, 18, '#555', { font: 'Arial' }); strich(c, '#c0392b', 5, [[w / 2, h / 2], [w / 2 - 52, h / 2 - 22]]); kreis(c, w / 2, h / 2, 7, '#333'); }],
    matte: [200, 500, (c, w, h) => { voll(c, w, h, '#6a5590'); const r = zufall(9); for (let i = 0; i < 900; i++) { c.fillStyle = i % 2 ? 'rgba(255,255,255,.07)' : 'rgba(0,0,0,.07)'; c.fillRect(r() * w, r() * h, 3, 3); } c.strokeStyle = '#d8c8f0'; c.lineWidth = 4; c.strokeRect(16, 16, w - 32, h - 32); for (let y = 90; y < h - 60; y += 120) { kreis(c, w / 2, y, 26, 'rgba(216,200,240,.35)'); blume(c, w / 2, y, 24, '#b7a2d8', '#f0d8a0', 8); } }],
};
