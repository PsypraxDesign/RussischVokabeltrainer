// Gemalte Bilder des Cafés (Canvas 2D): Plakate, Gschel-Muster, Tellerrand, Zeitung, Fußmatte – bilder.js packt sie auf eine Tafel (atlas.json).
// Jede Funktion malt in (c, w, h).
function zufall(saat = 1) { let s = saat * 9301 + 49297; return () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; }
const papier = (c, w, h, saat) => { const r = zufall(saat); for (let i = 0; i < 9000; i++) { c.fillStyle = r() < 0.5 ? 'rgba(80,50,20,.05)' : 'rgba(255,250,230,.06)'; c.fillRect(r() * w, r() * h, 2, 2); } };
const schrift = (c, t, x, y, gr, f, breit) => { c.fillStyle = f; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = `900 ${gr}px "Arial Black", Impact, sans-serif`; c.fillText(t, x, y, breit); };
const strahlen = (c, w, h, x, y, a, b, n = 28) => { c.fillStyle = a; c.fillRect(0, 0, w, h); c.fillStyle = b; for (let i = 0; i < n; i += 2) { const p = i / n * Math.PI * 2, q = (i + 1) / n * Math.PI * 2; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(p) * 1400, y + Math.sin(p) * 1400); c.lineTo(x + Math.cos(q) * 1400, y + Math.sin(q) * 1400); c.fill(); } };

function kofe(c, w, h) {
    strahlen(c, w, h, w / 2, h * 0.56, '#e9b04a', '#f3cb77');
    c.strokeStyle = '#fff6e0'; c.lineWidth = 15; c.lineCap = 'round';
    [-62, 0, 62].forEach((d, i) => { c.beginPath(); c.moveTo(w / 2 + d, h * 0.42); c.bezierCurveTo(w / 2 + d - 46, h * 0.36, w / 2 + d + 46, h * 0.3, w / 2 + d, h * (i === 1 ? 0.2 : 0.24)); c.stroke(); });
    c.fillStyle = '#f6eedd'; c.beginPath(); c.ellipse(w / 2, h * 0.755, 185, 34, 0, 0, 7); c.fill();
    c.strokeStyle = '#a5321f'; c.lineWidth = 24; c.beginPath(); c.ellipse(w / 2 + 132, h * 0.56, 48, 52, 0, 0, 7); c.stroke();
    c.fillStyle = '#b93c26'; c.beginPath(); c.moveTo(w / 2 - 138, h * 0.45); c.bezierCurveTo(w / 2 - 134, h * 0.68, w / 2 - 82, h * 0.745, w / 2 - 50, h * 0.75); c.lineTo(w / 2 + 50, h * 0.75); c.bezierCurveTo(w / 2 + 82, h * 0.745, w / 2 + 134, h * 0.68, w / 2 + 138, h * 0.45); c.fill();
    c.fillStyle = '#8b2917'; c.beginPath(); c.ellipse(w / 2, h * 0.45, 138, 30, 0, 0, 7); c.fill(); c.fillStyle = '#3a1c10'; c.beginPath(); c.ellipse(w / 2, h * 0.455, 120, 22, 0, 0, 7); c.fill();
    c.fillStyle = '#5b2113'; c.fillRect(0, h * 0.84, w, h * 0.16); schrift(c, 'КОФЕ', w / 2, h * 0.922, 92, '#f6d58b', w - 60); papier(c, w, h, 3);
}
function chai(c, w, h) {
    strahlen(c, w, h, w / 2, h * 0.45, '#2f6f68', '#3b8279');
    const X = w / 2, m = '#d9a441', d = '#a87422';
    c.fillStyle = d; c.fillRect(X - 78, h * 0.7, 156, 20); c.fillRect(X - 36, h * 0.65, 72, 40);
    c.fillStyle = m; c.beginPath(); c.moveTo(X - 100, h * 0.3); c.bezierCurveTo(X - 118, h * 0.46, X - 78, h * 0.6, X - 40, h * 0.67); c.lineTo(X + 40, h * 0.67); c.bezierCurveTo(X + 78, h * 0.6, X + 118, h * 0.46, X + 100, h * 0.3); c.fill();
    c.fillStyle = '#f0cc7a'; c.beginPath(); c.ellipse(X - 52, h * 0.42, 15, 66, 0.12, 0, 7); c.fill();
    c.fillStyle = d; c.fillRect(X - 108, h * 0.285, 216, 17); c.fillStyle = m; c.fillRect(X - 50, h * 0.245, 100, 28);
    c.fillStyle = '#f7f2e6'; c.beginPath(); c.ellipse(X, h * 0.2, 48, 30, 0, 0, 7); c.fill(); c.fillStyle = '#2d59a8'; [-24, 0, 24].forEach(q => { c.beginPath(); c.arc(X + q, h * 0.2, 7, 0, 7); c.fill(); });
    c.strokeStyle = d; c.lineWidth = 14; [-1, 1].forEach(s => { c.beginPath(); c.arc(X + s * 112, h * 0.4, 28, s > 0 ? -1.4 : Math.PI - 1.7, s > 0 ? 1.7 : Math.PI + 1.4); c.stroke(); });
    c.fillStyle = d; c.fillRect(X - 9, h * 0.55, 18, 34); c.fillRect(X - 26, h * 0.545, 52, 12);
    [[95, 0.755], [w - 95, 0.755]].forEach(([x, y]) => { c.fillStyle = '#f6eedd'; c.beginPath(); c.ellipse(x, h * y + 10, 58, 12, 0, 0, 7); c.fill(); c.fillStyle = '#c14a2c'; c.beginPath(); c.moveTo(x - 38, h * y - 40); c.quadraticCurveTo(x - 32, h * y + 6, x - 14, h * y + 8); c.lineTo(x + 14, h * y + 8); c.quadraticCurveTo(x + 32, h * y + 6, x + 38, h * y - 40); c.fill(); });
    c.fillStyle = '#f3e4c0'; c.fillRect(0, h * 0.84, w, h * 0.16); schrift(c, 'ЧАЙ', w / 2, h * 0.922, 92, '#a5321f', w - 60); papier(c, w, h, 5);
}
function moroz(c, w, h) {
    strahlen(c, w, h, w / 2, h * 0.5, '#8fc3d6', '#a9d4e2');
    const X = w / 2;
    c.fillStyle = '#d79a4e'; c.beginPath(); c.moveTo(X - 88, h * 0.42); c.lineTo(X + 88, h * 0.42); c.lineTo(X, h * 0.8); c.fill();
    c.strokeStyle = '#a86c2a'; c.lineWidth = 5; c.save(); c.clip(); for (let i = -10; i < 12; i++) { c.beginPath(); c.moveTo(X - 160 + i * 34, h * 0.4); c.lineTo(X + i * 34, h * 0.82); c.moveTo(X + 160 + i * 34, h * 0.4); c.lineTo(X + i * 34, h * 0.82); c.stroke(); } c.restore();
    [['#f7efe0', -54, 0.36], ['#e88a9a', 54, 0.36], ['#7a4326', 0, 0.25]].forEach(([f, d, y]) => { c.fillStyle = f; c.beginPath(); c.arc(X + d, h * y, 70, 0, 7); c.fill(); c.fillStyle = 'rgba(255,255,255,.35)'; c.beginPath(); c.ellipse(X + d - 24, h * y - 28, 18, 11, -0.6, 0, 7); c.fill(); });
    c.fillStyle = '#c22f24'; c.beginPath(); c.arc(X + 6, h * 0.135, 19, 0, 7); c.fill(); c.strokeStyle = '#3f7a3a'; c.lineWidth = 5; c.beginPath(); c.moveTo(X + 6, h * 0.11); c.quadraticCurveTo(X + 20, h * 0.07, X + 44, h * 0.065); c.stroke();
    c.fillStyle = '#b93c26'; c.fillRect(0, h * 0.84, w, h * 0.16); schrift(c, 'МОРОЖЕНОЕ', w / 2, h * 0.922, 60, '#fff3d8', w - 40); papier(c, w, h, 7);
}
// Basilius-Kathedrale: Türme mit bunten Zwiebeln – auch die App malt sie so (Aussicht in raum3d.js)
function zwiebel(c, x, y, b, hh, f1, f2, art) {
    c.save(); c.beginPath(); c.moveTo(x - b * 0.62, y); c.bezierCurveTo(x - b * 1.35, y - hh * 0.36, x - b * 0.5, y - hh * 0.66, x, y - hh); c.bezierCurveTo(x + b * 0.5, y - hh * 0.66, x + b * 1.35, y - hh * 0.36, x + b * 0.62, y); c.closePath();
    c.fillStyle = f1; c.fill(); c.clip(); c.strokeStyle = f2; c.fillStyle = f2; c.lineWidth = b * 0.26;
    if (art === 'dreh') for (let i = -5; i < 7; i++) { c.beginPath(); c.moveTo(x + i * b * 0.5 - b, y + 4); c.quadraticCurveTo(x + i * b * 0.5, y - hh * 0.5, x + i * b * 0.5 + b * 0.7, y - hh); c.stroke(); }
    else if (art === 'streif') for (let i = -2; i < 3; i++) { c.beginPath(); c.moveTo(x + i * b * 0.52, y); c.quadraticCurveTo(x + i * b * 0.75, y - hh * 0.4, x, y - hh); c.stroke(); }
    else for (let j = 0; j < 7; j++) for (let i = -3; i < 4; i++) { c.beginPath(); c.arc(x + (i + (j % 2) / 2) * b * 0.48, y - j * hh * 0.13 - 3, b * 0.12, 0, 7); c.fill(); }
    c.restore(); c.strokeStyle = '#e6b23c'; c.lineWidth = Math.max(1.5, b * 0.08); c.beginPath(); c.moveTo(x, y - hh * 0.97); c.lineTo(x, y - hh * 1.26); c.moveTo(x - b * 0.16, y - hh * 1.16); c.lineTo(x + b * 0.16, y - hh * 1.16); c.stroke();
}
function basilius(c, x, y, s) {
    const turm = (d, br, ho, f) => { c.fillStyle = f; c.fillRect(x + d * s - br * s / 2, y - ho * s, br * s, ho * s); c.fillStyle = '#f0e4cf'; for (let k = 0; k < 3; k++) c.fillRect(x + d * s - br * s * 0.56, y - ho * s * (0.45 + k * 0.25), br * s * 1.12, 3 * s); c.fillStyle = '#5b2a20'; c.fillRect(x + d * s - 3 * s, y - ho * s * 0.86, 6 * s, 13 * s); };
    turm(-34, 26, 118, '#a8432f'); turm(38, 26, 112, '#b04a34'); zwiebel(c, x - 34 * s, y - 118 * s, 17 * s, 36 * s, '#3c7f58', '#e3b94a', 'streif'); zwiebel(c, x + 38 * s, y - 112 * s, 17 * s, 36 * s, '#2f5fa6', '#f1f1ea', 'streif');
    turm(0, 34, 150, '#b54e37'); c.fillStyle = '#b54e37'; c.beginPath(); c.moveTo(x - 19 * s, y - 148 * s); c.lineTo(x, y - 232 * s); c.lineTo(x + 19 * s, y - 148 * s); c.fill(); c.strokeStyle = '#efdcc0'; c.lineWidth = 2 * s; [-9, 0, 9].forEach(q => { c.beginPath(); c.moveTo(x + q * s, y - 150 * s); c.lineTo(x + q * 0.2 * s, y - 220 * s); c.stroke(); }); zwiebel(c, x, y - 228 * s, 7 * s, 18 * s, '#e6b23c', '#e6b23c', 'streif');
    turm(-66, 26, 82, '#b54e37'); turm(66, 26, 78, '#a8432f'); turm(-18, 24, 84, '#c05a40'); turm(22, 24, 80, '#b54e37');
    zwiebel(c, x - 66 * s, y - 82 * s, 18 * s, 38 * s, '#d8a12e', '#2f7a58', 'dreh'); zwiebel(c, x + 66 * s, y - 78 * s, 18 * s, 38 * s, '#c33b2e', '#f1ead8', 'dreh'); zwiebel(c, x - 18 * s, y - 84 * s, 15 * s, 32 * s, '#2f5fa6', '#e9c14c', 'punkt'); zwiebel(c, x + 22 * s, y - 80 * s, 15 * s, 32 * s, '#3c8a5c', '#c33b2e', 'punkt');
    c.fillStyle = '#a03f2c'; c.fillRect(x - 86 * s, y - 34 * s, 172 * s, 34 * s); c.fillStyle = '#f0e4cf'; c.fillRect(x - 88 * s, y - 37 * s, 176 * s, 5 * s); for (let i = 0; i < 9; i++) { c.fillStyle = '#4b241b'; c.beginPath(); c.arc(x + (-76 + i * 19) * s, y - 15 * s, 6 * s, Math.PI, 0); c.rect(x + (-82 + i * 19) * s, y - 15 * s, 12 * s, 15 * s); c.fill(); }
}
function moskva(c, w, h) {
    const g = c.createLinearGradient(0, 0, 0, h * 0.8); g.addColorStop(0, '#e98b4a'); g.addColorStop(0.6, '#f6cf8e'); g.addColorStop(1, '#f9e6bd'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.fillStyle = '#fff3d0'; c.beginPath(); c.arc(w * 0.68, h * 0.34, 62, 0, 7); c.fill();
    c.fillStyle = '#c9764e'; for (let i = 0; i < 16; i++) { const x = i * 64, hh = 50 + (i * 37) % 60; c.fillRect(x, h * 0.72 - hh, 58, hh + 10); }
    c.fillStyle = '#9d3a28'; c.fillRect(w * 0.5, h * 0.6, w * 0.5, h * 0.16); for (let i = 0; i < 17; i++) c.fillRect(w * 0.5 + i * 30, h * 0.575, 16, 20);
    const tx = w * 0.82; c.fillStyle = '#a8432f'; c.fillRect(tx - 38, h * 0.36, 76, h * 0.4); c.fillRect(tx - 26, h * 0.24, 52, h * 0.14); c.fillStyle = '#2f6b52'; c.beginPath(); c.moveTo(tx - 28, h * 0.25); c.lineTo(tx, h * 0.07); c.lineTo(tx + 28, h * 0.25); c.fill(); c.fillStyle = '#c22f24'; c.beginPath(); c.arc(tx, h * 0.065, 9, 0, 7); c.fill(); c.fillStyle = '#1d1a1c'; c.beginPath(); c.arc(tx, h * 0.42, 24, 0, 7); c.fill(); c.strokeStyle = '#e6b23c'; c.lineWidth = 4; c.stroke(); c.beginPath(); c.moveTo(tx, h * 0.42); c.lineTo(tx, h * 0.39); c.moveTo(tx, h * 0.42); c.lineTo(tx + 12, h * 0.43); c.stroke();
    basilius(c, w * 0.29, h * 0.77, 1.62);
    c.fillStyle = '#6b4a3a'; c.fillRect(0, h * 0.76, w, h * 0.24); c.fillStyle = '#f3e4c0'; c.fillRect(0, h * 0.82, w, h * 0.18); schrift(c, 'МОСКВА', w / 2, h * 0.912, 74, '#a5321f', w - 80); papier(c, w, h, 9);
}
function gzhel(c, w, h) {
    c.fillStyle = '#fbfaf5'; c.fillRect(0, 0, w, h); const B = '#2450a0', H = '#6f97d6';
    c.fillStyle = B; c.fillRect(0, 0, w, 12); c.fillRect(0, h - 12, w, 12); c.fillStyle = H; c.fillRect(0, 18, w, 5); c.fillRect(0, h - 23, w, 5);
    for (let i = 0; i < 4; i++) {
        const x = (i + 0.5) * w / 4, y = h / 2;
        c.strokeStyle = B; c.lineWidth = 4; c.beginPath(); c.moveTo(x - 100, y + 50); c.bezierCurveTo(x - 40, y + 90, x + 40, y - 90, x + 100, y - 40); c.stroke();
        for (let j = 0; j < 8; j++) { const a = j * Math.PI / 4; c.fillStyle = j % 2 ? B : H; c.beginPath(); c.ellipse(x + Math.cos(a) * 34, y + Math.sin(a) * 34, 28, 15, a, 0, 7); c.fill(); } c.fillStyle = '#fff'; c.beginPath(); c.arc(x, y, 13, 0, 7); c.fill(); c.fillStyle = B; c.beginPath(); c.arc(x, y, 7, 0, 7); c.fill();
        [[-88, 44, 0.5], [-66, 76, -0.4], [88, -44, 0.5], [66, -78, -0.4], [-78, -60, 0.9], [78, 62, 0.9]].forEach(([p, q, a]) => { c.fillStyle = H; c.beginPath(); c.ellipse(x + p, y + q, 24, 10, a, 0, 7); c.fill(); c.strokeStyle = B; c.lineWidth = 2; c.stroke(); });
    }
}
function tellerrand(c, w, h) {
    const m = w / 2; c.fillStyle = '#fbfaf5'; c.fillRect(0, 0, w, h); c.strokeStyle = '#2450a0'; c.lineWidth = 9; c.beginPath(); c.arc(m, m, m * 0.95, 0, 7); c.stroke(); c.lineWidth = 3; c.beginPath(); c.arc(m, m, m * 0.66, 0, 7); c.stroke();
    for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8, x = m + Math.cos(a) * m * 0.81, y = m + Math.sin(a) * m * 0.81; if (i % 2) { for (let j = 0; j < 6; j++) { const b = j * Math.PI / 3; c.fillStyle = '#3f6fc0'; c.beginPath(); c.ellipse(x + Math.cos(b) * 9, y + Math.sin(b) * 9, 9, 5, b, 0, 7); c.fill(); } } else { c.fillStyle = '#7ea2dc'; c.beginPath(); c.ellipse(x, y, 20, 8, a + 0.9, 0, 7); c.fill(); } }
}
function zeitung(c, w, h) {
    c.fillStyle = '#efe9da'; c.fillRect(0, 0, w, h); c.fillStyle = '#1c1a18'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = '700 54px "Playfair Display", Georgia, serif'; c.fillText('Вечерний город', w / 2, 44, w - 40); c.fillRect(20, 78, w - 40, 3); c.fillRect(20, 84, w - 40, 1);
    c.fillStyle = '#9aa3a8'; c.fillRect(22, 100, 240, 170); c.fillStyle = '#5f6b70'; for (let i = 0; i < 8; i++) c.fillRect(30 + i * 29, 190 - (i * 41) % 60, 22, 80 + (i * 41) % 60);
    c.fillStyle = '#6b655c'; for (let i = 0; i < 14; i++) c.fillRect(278, 104 + i * 12, 118 - (i % 5 === 4 ? 40 : 0), 4); for (let s = 0; s < 3; s++) for (let i = 0; i < 24; i++) c.fillRect(22 + s * 128, 292 + i * 12, 116 - (i % 6 === 5 ? 46 : 0), 4);
}
function matte(c, w, h) {
    c.fillStyle = '#7b5a38'; c.fillRect(0, 0, w, h); c.strokeStyle = '#2c2119'; c.lineWidth = 16; c.strokeRect(26, 26, w - 52, h - 52);
    c.save(); c.translate(w / 2, h / 2); c.font = '700 60px "Playfair Display", Georgia, serif'; c.fillStyle = '#2c2119'; c.textAlign = 'center'; c.fillText('Добро', 0, -14); c.fillText('пожаловать!', 0, 60); c.restore(); papier(c, w, h, 12); const r = zufall(4); for (let i = 0; i < 30000; i++) { c.fillStyle = r() < 0.5 ? 'rgba(0,0,0,.12)' : 'rgba(255,220,170,.1)'; c.fillRect(r() * w, r() * h, 1.5, 4); }
}
function kassenschild(c, w, h) { c.fillStyle = '#fbf5e4'; c.fillRect(0, 0, w, h); c.strokeStyle = '#a87422'; c.lineWidth = 8; c.strokeRect(6, 6, w - 12, h - 12); schrift(c, '₽', w / 2, h / 2 + 4, 84, '#8a2f1e', w); }
function spitze(c, w, h) {              // Kante der Tischdecke: gestickte rote Borte
    c.fillStyle = '#f5efe0'; c.fillRect(0, 0, w, h); c.fillStyle = '#b3382a'; c.fillRect(0, 16, w, 7); c.fillRect(0, h - 23, w, 7);
    for (let i = 0; i < 28; i++) { const x = (i + 0.5) * w / 28, y = h / 2; if (i % 2) { c.beginPath(); c.moveTo(x, y - 30); c.lineTo(x + 19, y); c.lineTo(x, y + 30); c.lineTo(x - 19, y); c.fill(); c.fillStyle = '#f5efe0'; c.fillRect(x - 5, y - 5, 10, 10); c.fillStyle = '#b3382a'; } else { c.fillRect(x - 4, y - 24, 8, 48); c.fillRect(x - 20, y - 4, 40, 8); [-13, 13].forEach(d => { c.fillRect(x + d - 4, y - 17, 8, 8); c.fillRect(x + d - 4, y + 9, 8, 8); }); } }
}
const FELDER = { kofe, chai, moroz, moskva, gzhel, tellerrand, zeitung, matte, kassenschild, spitze };
