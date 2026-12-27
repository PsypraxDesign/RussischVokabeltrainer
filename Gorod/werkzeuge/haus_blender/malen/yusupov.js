// Maltafel Jussupow-Palais (yusupov): gemalte Porträts, Winternacht an der Moika, Zeitung, Obduktionsblatt, Teppich. Alles selbst gemalt.
const GROESSE = 2048;
const pf = (c, x, y, rx, ry, f, a = 0) => { c.fillStyle = f; c.beginPath(); c.ellipse(x, y, rx, ry, a, 0, 7); c.fill(); };
const gesicht = (c, x, y, haut) => { c.fillStyle = haut; c.fillRect(x - 20, y + 50, 40, 46); pf(c, x, y, 56, 74, haut); [-1, 1].forEach(s => { kreis(c, x + s * 21, y - 2, 5, '#2b2119'); strich(c, '#4a3626', 4, [[x + s * 8, y - 16], [x + s * 36, y - 19]]); }); strich(c, '#a8745a', 3, [[x + 2, y - 2], [x - 5, y + 28], [x + 5, y + 30]]); strich(c, '#8a3f34', 4, [[x - 16, y + 47], [x + 16, y + 46]]); };

// Rasputin: langes dunkles Haar mit Mittelscheitel, Vollbart, dunkles Hemd
function rasputin(c, w, h) {
    voll(c, w, h, '#5a4a3c'); const x = w / 2, y = h * 0.37;
    pf(c, x, h * 1.02, w * 0.44, h * 0.36, '#2a2a33');
    pf(c, x - 48, y + 18, 26, 96, '#2e2018'); pf(c, x + 48, y + 18, 26, 96, '#2e2018');
    gesicht(c, x, y, '#d5a582');
    pf(c, x - 30, y - 62, 40, 24, '#2e2018', -0.35); pf(c, x + 30, y - 62, 40, 24, '#2e2018', 0.35);
    form(c, '#35251a', [[x - 54, y + 26], [x - 40, y + 118], [x, y + 150], [x + 40, y + 118], [x + 54, y + 26], [x + 20, y + 58], [x, y + 46], [x - 20, y + 58]]);
    strich(c, '#35251a', 9, [[x - 30, y + 40], [x, y + 37], [x + 30, y + 40]]);
}
// der Thronfolger: Junge im Matrosenkragen
function alexej(c, w, h) {
    voll(c, w, h, '#b9a98c'); const x = w / 2, y = h * 0.42;
    pf(c, x, h * 1.02, w * 0.4, h * 0.32, '#f2efe6'); form(c, '#2c3f66', [[x - 70, h * 0.74], [x, h * 0.94], [x + 70, h * 0.74], [x + 52, h * 0.7], [x, h * 0.83], [x - 52, h * 0.7]]);
    gesicht(c, x, y, '#efc5a4');
    pf(c, x, y - 56, 60, 32, '#8a5c34'); pf(c, x - 30, y - 44, 24, 16, '#8a5c34');
}
// Fürst Jussupow: schmal, glattes dunkles Haar, Uniformjacke
function yusupov(c, w, h) {
    voll(c, w, h, '#7d6f62'); const x = w / 2, y = h * 0.39;
    pf(c, x, h * 1.02, w * 0.42, h * 0.34, '#33384a'); form(c, '#f0ece2', [[x - 18, h * 0.66], [x, h * 0.73], [x + 18, h * 0.66]]);
    gesicht(c, x, y, '#e8bd9b');
    pf(c, x, y - 54, 60, 30, '#241a14'); pf(c, x - 46, y - 30, 14, 34, '#241a14'); pf(c, x + 46, y - 30, 14, 34, '#241a14');
}
// Winternacht an der Moika: Kanal, Bogenbrücke, Häuser, Schnee
function moika(c, w, h) {
    verlauf(c, w, h * 0.55, '#141c36', '#33436a', '#6a6f8c');
    const r = zufall(8);
    for (let x = -10; x < w;) { const b = 80 + r() * 90, hh = 90 + r() * 80, y = h * 0.55; c.fillStyle = ['#4a3c4a', '#56443c', '#3f4458'][Math.floor(r() * 3)]; c.fillRect(x, y - hh, b, hh); c.fillStyle = '#e8ecf4'; c.fillRect(x - 3, y - hh - 7, b + 6, 9); for (let fy = y - hh + 18; fy < y - 16; fy += 34) for (let fx = x + 12; fx < x + b - 16; fx += 28) { c.fillStyle = r() > 0.65 ? '#f3c766' : '#1c2136'; c.fillRect(fx, fy, 12, 19); } x += b + 3; }
    c.fillStyle = '#1a2a44'; c.fillRect(0, h * 0.55, w, h * 0.45);
    for (let i = 0; i < 80; i++) pf(c, r() * w, h * 0.6 + r() * h * 0.38, 16 + r() * 34, 3 + r() * 5, r() > 0.5 ? 'rgba(215,228,244,.55)' : 'rgba(243,199,102,.22)');
    c.fillStyle = '#57525e'; c.beginPath(); c.moveTo(w * 0.08, h * 0.74); c.quadraticCurveTo(w * 0.5, h * 0.44, w * 0.92, h * 0.74); c.lineTo(w * 0.92, h * 0.82); c.quadraticCurveTo(w * 0.5, h * 0.54, w * 0.08, h * 0.82); c.closePath(); c.fill();
    strich(c, '#e8ecf4', 6, [[w * 0.08, h * 0.74], [w * 0.29, h * 0.625], [w * 0.5, h * 0.59], [w * 0.71, h * 0.625], [w * 0.92, h * 0.74]]);
    c.fillStyle = '#e8ecf4'; c.fillRect(0, h * 0.88, w, h * 0.12); strich(c, '#22262f', 4, [[0, h * 0.86], [w, h * 0.86]]);
    for (let x = 10; x < w; x += 26) strich(c, '#22262f', 3, [[x, h * 0.86], [x, h * 0.92]]);
    [0.22, 0.78].forEach(u => { strich(c, '#14161d', 6, [[w * u, h * 0.9], [w * u, h * 0.55]]); pf(c, w * u, h * 0.53, 26, 26, 'rgba(255,214,130,.35)'); pf(c, w * u, h * 0.53, 9, 11, '#ffe2a0'); });
    for (let i = 0; i < 420; i++) kreis(c, r() * w, r() * h, 0.8 + r() * 2.4, 'rgba(255,255,255,.85)');
}
function zeitung(c, w, h) {
    voll(c, w, h, '#e6dcc4'); schrift(c, 'ПЕТРОГРАДЪ', w / 2, h * 0.11, 46, '#26211c', { max: w * 0.9 }); strich(c, '#26211c', 4, [[14, h * 0.19], [w - 14, h * 0.19]]);
    schrift(c, 'ДЕКАБРЬ 1916', w / 2, h * 0.27, 26, '#26211c', { max: w * 0.9 });
    const r = zufall(12);
    for (let s = 0; s < 3; s++) for (let y = h * 0.35; y < h - 16; y += 11) strich(c, 'rgba(40,35,28,.6)', 3, [[18 + s * (w / 3), y], [18 + s * (w / 3) + (w / 3 - 34) * (0.6 + r() * 0.4), y]]);
}
function protokoll(c, w, h) {
    voll(c, w, h, '#f0e9d6'); schrift(c, 'ПРОТОКОЛ', w / 2, h * 0.11, 34, '#26211c', { max: w * 0.9 }); schrift(c, 'вскрытия', w / 2, h * 0.19, 26, '#26211c');
    const r = zufall(13);
    for (let y = h * 0.27; y < h * 0.8; y += 18) strich(c, 'rgba(50,45,70,.65)', 2.5, [[26, y], [w * 0.4, y - 2], [26 + (w - 52) * (0.55 + r() * 0.45), y]]);
    c.strokeStyle = '#8a2f2a'; c.lineWidth = 4; c.beginPath(); c.arc(w * 0.7, h * 0.88, 26, 0, 7); c.stroke();
    strich(c, '#2a2f55', 3, [[30, h * 0.9], [60, h * 0.86], [80, h * 0.91], [110, h * 0.87], [140, h * 0.89]]);
}
const FELDER = {
    rasputin: [300, 380, rasputin],
    alexej: [260, 320, alexej],
    fuerst: [280, 360, yusupov],
    moika: [760, 520, moika],
    zeitung: [380, 280, zeitung],
    protokoll: [280, 380, protokoll],
    perser: [620, 420, (c, w, h) => musterteppich(c, w, h, '#7a2b2a', '#d9b36a', '#23355c')],
};
