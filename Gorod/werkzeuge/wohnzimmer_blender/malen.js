// Gemalte Bilder des Wohnzimmers (Canvas 2D): Teppich, Gemälde, Fotos, Programmzeitung … – bilder.js packt sie auf eine Tafel (atlas.json).
// Jede Funktion malt in (c, w, h).

export function zufall(saat = 1) { let s = saat * 9301 + 49297; return () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; }

// ---------------------------------------------------------------- Teppich: Bordüren, Ranken, Medaillon – ein Viertel gemalt und gespiegelt
export function teppich(c, w, h) {
    const R = '#8a2329', B = '#1c2c50', G = '#dcc48c', O = '#b9702f', H = '#efe2c0', D = '#5e151c';
    const rosette = (x, y, r, a = G, b = O, m = B) => {
        c.fillStyle = a; for (let i = 0; i < 8; i++) { const w0 = i * Math.PI / 4; c.beginPath(); c.ellipse(x + Math.cos(w0) * r * 0.6, y + Math.sin(w0) * r * 0.6, r * 0.42, r * 0.2, w0, 0, 7); c.fill(); }
        c.fillStyle = b; for (let i = 0; i < 8; i++) { const w0 = (i + 0.5) * Math.PI / 4; c.beginPath(); c.ellipse(x + Math.cos(w0) * r * 0.4, y + Math.sin(w0) * r * 0.4, r * 0.24, r * 0.12, w0, 0, 7); c.fill(); }
        c.fillStyle = m; c.beginPath(); c.arc(x, y, r * 0.24, 0, 7); c.fill(); c.fillStyle = H; c.beginPath(); c.arc(x, y, r * 0.11, 0, 7); c.fill();
    };
    c.fillStyle = B; c.fillRect(0, 0, w, h);
    const rahmen = (d, dick, f) => { c.strokeStyle = f; c.lineWidth = dick; c.strokeRect(d, d, w - 2 * d, h - 2 * d); };
    c.fillStyle = D; c.fillRect(0, 0, w, h); rahmen(16, 5, G);
    c.fillStyle = B; c.fillRect(26, 26, w - 52, h - 52); rahmen(28, 3, O); rahmen(116, 3, O); rahmen(124, 7, G); c.fillStyle = R; c.fillRect(132, 132, w - 264, h - 264);
    // Bordüre: Wellenranke mit Rosetten und Blättern
    const kante = (x1, y1, x2, y2, n) => {
        const l = Math.hypot(x2 - x1, y2 - y1), a = Math.atan2(y2 - y1, x2 - x1);
        c.save(); c.translate(x1, y1); c.rotate(a);
        c.strokeStyle = O; c.lineWidth = 4; c.beginPath(); for (let i = 0; i <= 200; i++) { const x = l * i / 200, y = Math.sin(i / 200 * n * Math.PI * 2) * 16; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke();
        for (let i = 0; i < 2 * n; i++) { const x = l * (i + 0.5) / (2 * n); rosette(x, i % 2 ? 8 : -8, i % 2 ? 23 : 28, i % 2 ? '#c9504a' : G, i % 2 ? H : O); [-1, 1].forEach(s => { c.fillStyle = '#5f8468'; c.beginPath(); c.ellipse(x + s * l / (4 * n), 14 * (i % 2 ? -s : s), 13, 6, s * 0.7, 0, 7); c.fill(); }); }
        c.restore();
    };
    kante(112, 72, w - 112, 72, 9); kante(w - 112, h - 72, 112, h - 72, 9); kante(72, h - 112, 72, 112, 7); kante(w - 72, 112, w - 72, h - 112, 7);
    [[72, 72], [w - 72, 72], [72, h - 72], [w - 72, h - 72]].forEach(([x, y]) => rosette(x, y, 36, H, '#c9504a'));
    // Feld: Ranken im ersten Viertel, viermal gespiegelt
    c.save(); c.beginPath(); c.rect(132, 132, w - 264, h - 264); c.clip();
    for (let q = 0; q < 4; q++) {
        c.save(); c.translate(q % 2 ? w : 0, q > 1 ? h : 0); c.scale(q % 2 ? -1 : 1, q > 1 ? -1 : 1);
        c.fillStyle = B; c.beginPath(); c.moveTo(132, 132); c.lineTo(440, 132); c.quadraticCurveTo(400, 190, 330, 196); c.quadraticCurveTo(300, 270, 226, 290); c.quadraticCurveTo(206, 340, 132, 370); c.fill(); c.strokeStyle = G; c.lineWidth = 6; c.stroke();
        rosette(214, 206, 50, G, '#c9504a'); rosette(322, 162, 22, '#c9504a', H); rosette(162, 296, 22, '#c9504a', H);
        c.strokeStyle = '#c08a4a'; c.lineWidth = 4;
        [[440, 330, 70, 0.4], [330, 400, 58, 2.2], [500, 220, 46, 1.2], [230, 440, 46, 3.4]].forEach(([x, y, r, a]) => {
            c.beginPath(); for (let i = 0; i < 40; i++) { const w0 = a + i * 0.2, rr = r * (1 - i / 48); c.lineTo(x + Math.cos(w0) * rr, y + Math.sin(w0) * rr); } c.stroke();
            for (let i = 0; i < 7; i++) { const w0 = a + i * 0.75, rr = r * (1.12 - i / 11); c.fillStyle = i % 2 ? '#6f9276' : G; c.beginPath(); c.ellipse(x + Math.cos(w0) * rr, y + Math.sin(w0) * rr, 13, 6, w0 + 0.7, 0, 7); c.fill(); }
            rosette(x, y, 21, H, '#d98a5a');
        });
        c.restore();
    }
    // Medaillon: gebogter Stern in drei Lagen
    const stern = (r, f, rand) => { c.fillStyle = f; c.beginPath(); for (let i = 0; i <= 240; i++) { const a = i / 240 * Math.PI * 2, s = r * (0.86 + 0.14 * Math.abs(Math.cos(4 * a))); c.lineTo(w / 2 + Math.cos(a) * s * 1.28, h / 2 + Math.sin(a) * s); } c.closePath(); c.fill(); c.strokeStyle = rand; c.lineWidth = 6; c.stroke(); };
    [-1, 1].forEach(s => { c.fillStyle = B; c.beginPath(); c.ellipse(w / 2 + s * 322, h / 2, 52, 34, 0, 0, 7); c.fill(); c.strokeStyle = G; c.lineWidth = 5; c.stroke(); rosette(w / 2 + s * 322, h / 2, 26); });
    stern(222, B, G); for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8; rosette(w / 2 + Math.cos(a) * 232, h / 2 + Math.sin(a) * 181, i % 2 ? 17 : 25, i % 2 ? '#c9504a' : G, i % 2 ? H : O); }
    stern(142, D, G); stern(104, '#c7ab74', O); rosette(w / 2, h / 2, 96, R, H, B);
    c.restore();
    const r = zufall(3); for (let i = 0; i < 26000; i++) { c.fillStyle = r() < 0.5 ? 'rgba(0,0,0,.09)' : 'rgba(255,240,210,.06)'; c.fillRect(r() * w, r() * h, 3, 1); }      // Flor
}

// ---------------------------------------------------------------- Gemälde: mit vielen kurzen Pinselstrichen über den Formen
function striche(c, w, h, n, saat, l = 22) {                 // nimmt die Farbe unter dem Strich auf und zieht sie leicht verändert aus
    const r = zufall(saat), d = c.getImageData(0, 0, w, h).data;
    for (let i = 0; i < n; i++) {
        const x = r() * w, y = r() * h, k = ((y | 0) * w + (x | 0)) * 4, t = (r() - 0.5) * 34, a = (r() - 0.5) * 0.9, s = l * (0.4 + r() * 0.8);
        c.strokeStyle = `rgba(${d[k] + t},${d[k + 1] + t},${d[k + 2] + t * 0.8},.55)`; c.lineWidth = 2 + r() * 4; c.lineCap = 'round';
        c.beginPath(); c.moveTo(x - Math.cos(a) * s / 2, y - Math.sin(a) * s / 2); c.lineTo(x + Math.cos(a) * s / 2, y + Math.sin(a) * s / 2); c.stroke();
    }
}
const tanne = (c, x, y, hh, f, schnee) => { for (let j = 0; j < 6; j++) { const b = hh * 0.3 * (1 - j / 6.6), yy = y - hh * j * 0.145; c.fillStyle = f; c.beginPath(); c.moveTo(x - b, yy); c.quadraticCurveTo(x, yy - hh * 0.08, x, yy - hh * 0.27); c.quadraticCurveTo(x, yy - hh * 0.08, x + b, yy); c.fill(); if (schnee) { c.fillStyle = schnee; c.beginPath(); c.moveTo(x - b, yy); c.quadraticCurveTo(x - b * 0.3, yy - hh * 0.09, x, yy - hh * 0.27); c.quadraticCurveTo(x - b * 0.1, yy - hh * 0.07, x - b, yy); c.fill(); } } };
export function winterkirche(c, w, h) {
    const r = zufall(7), g = c.createLinearGradient(0, 0, 0, h * 0.7); g.addColorStop(0, '#2c3f6c'); g.addColorStop(0.55, '#a56f86'); g.addColorStop(1, '#f3b06e'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 9; i++) { c.fillStyle = `rgba(${230 + r() * 25},${150 + r() * 50},${120 + r() * 40},.28)`; c.beginPath(); c.ellipse(r() * w, h * (0.2 + r() * 0.35), 90 + r() * 120, 8 + r() * 12, -0.05, 0, 7); c.fill(); }
    c.fillStyle = '#5b6488'; c.beginPath(); c.moveTo(0, h * 0.62); for (let x = 0; x <= w; x += 14) c.lineTo(x, h * (0.585 + 0.02 * Math.sin(x / 60)) - r() * 14); c.lineTo(w, h); c.lineTo(0, h); c.fill();       // ferner Wald
    const s = c.createLinearGradient(0, h * 0.6, 0, h); s.addColorStop(0, '#f0d3cc'); s.addColorStop(0.4, '#cdd6ea'); s.addColorStop(1, '#8fa3cc'); c.fillStyle = s; c.beginPath(); c.moveTo(0, h * 0.7); c.quadraticCurveTo(w * 0.3, h * 0.6, w * 0.6, h * 0.68); c.quadraticCurveTo(w * 0.85, h * 0.72, w, h * 0.64); c.lineTo(w, h); c.lineTo(0, h); c.fill();
    const kx = w * 0.63, ky = h * 0.7;                                                                                                            // Kirche mit fünf Kuppeln
    c.fillStyle = '#f2ebe0'; c.fillRect(kx - 62, ky - 88, 124, 92); c.fillStyle = '#cbbfc6'; c.fillRect(kx + 18, ky - 88, 44, 92); c.fillStyle = '#4b6a58'; c.beginPath(); c.moveTo(kx - 70, ky - 86); c.lineTo(kx, ky - 116); c.lineTo(kx + 70, ky - 86); c.fill();
    const kuppel = (x, y, q) => { c.fillStyle = '#efe6da'; c.fillRect(x - 9 * q, y - 4, 18 * q, 34 * q); c.fillStyle = '#d9a02c'; c.beginPath(); c.moveTo(x - 9 * q, y); c.bezierCurveTo(x - 25 * q, y - 18 * q, x - 6 * q, y - 30 * q, x, y - 46 * q); c.bezierCurveTo(x + 6 * q, y - 30 * q, x + 25 * q, y - 18 * q, x + 9 * q, y); c.fill(); c.fillStyle = '#ffe39a'; c.beginPath(); c.ellipse(x - 7 * q, y - 15 * q, 3 * q, 9 * q, 0.2, 0, 7); c.fill(); c.fillStyle = '#e8b53a'; c.fillRect(x - 1.5, y - 66 * q, 3, 22 * q); c.fillRect(x - 6 * q, y - 60 * q, 12 * q, 2.5); };
    kuppel(kx - 40, ky - 106, 0.75); kuppel(kx + 40, ky - 106, 0.75); kuppel(kx, ky - 138, 1.25);
    c.fillStyle = '#ffcf6b'; [[-40, -56], [-8, -56], [24, -56]].forEach(([x, y]) => { c.beginPath(); c.arc(kx + x + 8, ky + y, 8, Math.PI, 0); c.fillRect(kx + x, ky + y, 16, 28); c.fill(); });
    [[0.2, 0.71], [0.31, 0.69], [0.86, 0.71]].forEach(([x, y]) => { const X = w * x, Y = h * y; c.fillStyle = '#5a3b2a'; c.fillRect(X - 30, Y - 28, 60, 32); c.fillStyle = '#e4e6f1'; c.beginPath(); c.moveTo(X - 38, Y - 24); c.lineTo(X, Y - 56); c.lineTo(X + 38, Y - 24); c.fill(); c.fillStyle = '#ffd074'; c.fillRect(X - 14, Y - 16, 12, 12); c.fillRect(X + 8, Y - 16, 12, 12); });
    c.strokeStyle = '#a9b6d6'; c.lineWidth = 16; c.beginPath(); c.moveTo(w * 0.42, h); c.quadraticCurveTo(w * 0.45, h * 0.84, w * 0.6, h * 0.72); c.stroke();            // Weg
    striche(c, w, h, 5200, 21, 20);
    [[0.05, 0.96, 250], [0.13, 0.9, 170], [0.95, 0.98, 270], [0.86, 0.9, 150]].forEach(([x, y, hh]) => tanne(c, w * x, h * y, hh, '#1f3a3c', '#dfe7f4'));
    c.fillStyle = '#fff'; for (let i = 0; i < 150; i++) { c.globalAlpha = 0.4 + r() * 0.5; c.beginPath(); c.arc(r() * w, r() * h, 1 + r() * 1.6, 0, 7); c.fill(); } c.globalAlpha = 1;
}
export function birkenwald(c, w, h) {
    const r = zufall(11), g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#6fa3cf'); g.addColorStop(0.5, '#d7e3de'); g.addColorStop(0.62, '#e8c874'); g.addColorStop(1, '#96702c'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.fillStyle = '#7f8b52'; c.beginPath(); c.moveTo(0, h * 0.56); for (let x = 0; x <= w; x += 12) c.lineTo(x, h * 0.55 - r() * 26); c.lineTo(w, h * 0.68); c.lineTo(0, h * 0.68); c.fill();
    c.fillStyle = '#c99a3c'; c.fillRect(0, h * 0.64, w, h * 0.36);
    c.fillStyle = '#5d93c4'; c.beginPath(); c.moveTo(w * 0.46, h * 0.64); c.bezierCurveTo(w * 0.62, h * 0.7, w * 0.3, h * 0.8, w * 0.44, h); c.lineTo(w * 0.72, h); c.bezierCurveTo(w * 0.52, h * 0.82, w * 0.7, h * 0.7, w * 0.52, h * 0.64); c.fill();      // Bach
    striche(c, w, h, 4200, 5, 20);
    const birke = (x, unten, bw, nah) => {
        c.lineCap = 'round';
        for (let j = 0; j < 7; j++) { const y = h * (0.06 + j * 0.055), s = j % 2 ? 1 : -1; c.strokeStyle = '#4a4038'; c.lineWidth = 2.5; c.beginPath(); c.moveTo(x, y + 40); c.quadraticCurveTo(x + s * 26, y + 4, x + s * (48 + r() * 26), y + 6 + r() * 26); c.stroke(); }
        const st = c.createLinearGradient(x - bw / 2, 0, x + bw / 2, 0); st.addColorStop(0, '#fffdf4'); st.addColorStop(0.6, '#e9e3d6'); st.addColorStop(1, '#9c948e'); c.fillStyle = st; c.beginPath(); c.moveTo(x - bw * 0.25, 0); c.lineTo(x + bw * 0.25, 0); c.lineTo(x + bw * 0.6, unten); c.lineTo(x - bw * 0.6, unten); c.fill();
        c.fillStyle = '#2b2622'; for (let j = 0; j < 17; j++) { const y = unten * (0.05 + 0.93 * r()), b = bw * (0.3 + r() * 0.5); c.beginPath(); c.ellipse(x + (r() - 0.6) * bw * 0.5, y, b / 2, 1.5 + r() * 2.5, 0, 0, 7); c.fill(); }
        for (let j = 0; j < nah; j++) { const a = r() * 7, d = Math.sqrt(r()); c.fillStyle = ['#f2c22e', '#e6a51f', '#f7da63', '#cf8420', '#fbe98c'][r() * 5 | 0]; c.beginPath(); c.ellipse(x + Math.cos(a) * d * 82, h * 0.2 + Math.sin(a) * d * h * 0.22, 3 + r() * 5, 2 + r() * 3, r() * 3, 0, 7); c.fill(); }
    };
    [[0.3, 0.7, 9], [0.62, 0.69, 8], [0.77, 0.71, 10], [0.18, 0.76, 13]].forEach(([x, y, b]) => birke(w * x, h * y, b, 300));
    [[0.07, 0.92, 24], [0.9, 0.95, 26], [0.4, 0.83, 17]].forEach(([x, y, b]) => birke(w * x, h * y, b, 520));
    for (let i = 0; i < 700; i++) { c.fillStyle = ['#f2c22e', '#d98a1e', '#a8551c'][r() * 3 | 0]; c.beginPath(); c.ellipse(r() * w, h * (0.68 + r() * 0.32), 3 + r() * 3, 1.5 + r() * 1.5, r() * 3, 0, 7); c.fill(); }
}
export function stillleben(c, w, h) {
    const g = c.createRadialGradient(w * 0.35, h * 0.3, 20, w * 0.4, h * 0.4, w * 0.8); g.addColorStop(0, '#8d7a4e'); g.addColorStop(1, '#2b2a22'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    const t = c.createLinearGradient(0, h * 0.7, 0, h); t.addColorStop(0, '#d9cdb0'); t.addColorStop(1, '#9c8f74'); c.fillStyle = t; c.beginPath(); c.moveTo(0, h * 0.74); c.lineTo(w, h * 0.7); c.lineTo(w, h); c.lineTo(0, h); c.fill();
    striche(c, w, h, 2600, 9, 18);
    const x = w * 0.36, y = h * 0.8, m = c.createLinearGradient(x - 78, 0, x + 78, 0); m.addColorStop(0, '#6e4312'); m.addColorStop(0.28, '#ffe7a0'); m.addColorStop(0.42, '#d99a34'); m.addColorStop(0.8, '#8a5516'); m.addColorStop(1, '#c08a3a');
    c.fillStyle = 'rgba(20,12,4,.35)'; c.beginPath(); c.ellipse(x + 40, y + 4, 120, 18, 0, 0, 7); c.fill(); c.fillStyle = m;                       // Samowar
    c.fillRect(x - 44, y - 14, 88, 14); c.fillRect(x - 20, y - 40, 40, 30);
    c.beginPath(); c.moveTo(x - 26, y - 36); c.bezierCurveTo(x - 58, y - 70, x - 80, y - 150, x - 72, y - 202); c.lineTo(x + 72, y - 202); c.bezierCurveTo(x + 80, y - 150, x + 58, y - 70, x + 26, y - 36); c.fill();
    c.fillRect(x - 80, y - 210, 160, 10); c.beginPath(); c.ellipse(x, y - 210, 62, 20, 0, Math.PI, 0); c.fill(); c.fillRect(x - 24, y - 252, 48, 26); c.fillRect(x - 34, y - 258, 68, 8);
    c.strokeStyle = '#a86f22'; c.lineWidth = 9; [-1, 1].forEach(s => { c.beginPath(); c.arc(x + s * 84, y - 150, 24, s > 0 ? -1.5 : 1.6, s > 0 ? 1.5 : 4.7); c.stroke(); });
    c.fillStyle = '#d99a34'; c.fillRect(x - 6, y - 92, 12, 26); c.fillRect(x - 14, y - 98, 28, 8);
    const apfel = (X, Y, q, f) => { const a = c.createRadialGradient(X - q * 0.35, Y - q * 0.4, q * 0.1, X, Y, q); a.addColorStop(0, '#ffe6a8'); a.addColorStop(0.3, f); a.addColorStop(1, '#4a120c'); c.fillStyle = 'rgba(20,12,4,.3)'; c.beginPath(); c.ellipse(X + 12, Y + q * 0.9, q * 1.1, q * 0.25, 0, 0, 7); c.fill(); c.fillStyle = a; c.beginPath(); c.arc(X, Y, q, 0, 7); c.fill(); c.strokeStyle = '#3a2412'; c.lineWidth = 3; c.beginPath(); c.moveTo(X, Y - q * 0.8); c.lineTo(X + 5, Y - q * 1.25); c.stroke(); };
    apfel(w * 0.66, h * 0.76, 33, '#c9361f'); apfel(w * 0.78, h * 0.78, 31, '#d9a52c'); apfel(w * 0.72, h * 0.84, 34, '#b52a1c');
    c.strokeStyle = '#d9a852'; c.lineWidth = 15; for (let i = 0; i < 3; i++) { c.beginPath(); c.ellipse(w * 0.55 + i * 9, h * 0.89 - i * 5, 27, 15, 0, 0, 7); c.stroke(); }                 // Bubliki
}

// ---------------------------------------------------------------- Familienfotos: 0 Paar, 1 Großmutter, 2 Familie, 3 Kind
export function foto(v) {
    return (c, w, h) => {
        const [f1, f2] = [['#dbe6ea', '#7fa07c'], ['#e9dcc4', '#a88a62'], ['#bfe0f2', '#d9c795'], ['#d7ecd0', '#6f9f68']][v], g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, f1); g.addColorStop(1, f2); c.fillStyle = g; c.fillRect(0, 0, w, h);
        const r = zufall(v + 3); for (let i = 0; i < 26; i++) { c.fillStyle = `rgba(255,255,255,${0.05 + r() * 0.12})`; c.beginPath(); c.arc(r() * w, r() * h, 8 + r() * 26, 0, 7); c.fill(); }
        const kopf = (x, y, s, haar, hemd, lang) => {
            if (lang) { c.fillStyle = haar; c.beginPath(); c.ellipse(x, y + s * 0.35, s * 1.0, s * 1.35, 0, 0, 7); c.fill(); }
            c.fillStyle = hemd; c.beginPath(); c.moveTo(x - s * 1.6, h); c.quadraticCurveTo(x - s * 1.6, y + s * 1.25, x - s * 0.4, y + s * 1.1); c.lineTo(x + s * 0.4, y + s * 1.1); c.quadraticCurveTo(x + s * 1.6, y + s * 1.25, x + s * 1.6, h); c.fill();
            c.fillStyle = '#d9a888'; c.fillRect(x - s * 0.28, y + s * 0.6, s * 0.56, s * 0.62); c.fillStyle = '#eec3a2'; c.beginPath(); c.ellipse(x, y, s * 0.74, s * 0.95, 0, 0, 7); c.fill();
            c.fillStyle = haar; c.beginPath(); c.moveTo(x - s * 0.82, y + s * 0.12); c.bezierCurveTo(x - s * 1.0, y - s * 1.35, x + s * 1.0, y - s * 1.35, x + s * 0.82, y + s * 0.12); c.quadraticCurveTo(x + s * 0.6, y - s * 0.5, x + s * 0.1, y - s * 0.52); c.quadraticCurveTo(x - s * 0.6, y - s * 0.45, x - s * 0.82, y + s * 0.12); c.fill();
            c.fillStyle = '#2c2019'; [-1, 1].forEach(q => { c.beginPath(); c.arc(x + q * s * 0.28, y + s * 0.02, s * 0.075, 0, 7); c.fill(); });
            c.strokeStyle = '#a8463c'; c.lineWidth = s * 0.08; c.lineCap = 'round'; c.beginPath(); c.arc(x, y + s * 0.3, s * 0.3, 0.35, Math.PI - 0.35); c.stroke();
        };
        if (v === 0) { kopf(w * 0.36, h * 0.36, h * 0.13, '#3d2a1c', '#2f4a6e'); kopf(w * 0.66, h * 0.43, h * 0.12, '#8a4a22', '#b8443c', true); }
        else if (v === 1) kopf(w * 0.5, h * 0.42, h * 0.18, '#d8d4cc', '#6a4a7a');
        else if (v === 2) { kopf(w * 0.27, h * 0.36, h * 0.14, '#2f241c', '#3f6b4a'); kopf(w * 0.72, h * 0.4, h * 0.13, '#a8622c', '#d8a63a', true); kopf(w * 0.5, h * 0.64, h * 0.11, '#d9b46a', '#c23b32'); }
        else kopf(w * 0.5, h * 0.46, h * 0.16, '#d9b46a', '#e2703a');
    };
}

// Notenblatt: fünf Linien, ein paar Noten
export function noten(c, w, h) {
    const r = zufall(2);
    c.fillStyle = '#f4efe2'; c.fillRect(0, 0, w, h);
    c.strokeStyle = '#2a2622'; c.fillStyle = '#2a2622'; c.lineWidth = 1;
    for (let z = 0; z < 4; z++) {
        const y0 = h * (0.1 + z * 0.23);
        for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(w * 0.05, y0 + i * h * 0.026); c.lineTo(w * 0.95, y0 + i * h * 0.026); c.stroke(); }
        for (let i = 0; i < 9; i++) { const x = w * (0.14 + i * 0.09), y = y0 + r() * h * 0.1; c.beginPath(); c.ellipse(x, y, 3.5, 2.6, -0.4, 0, 7); c.fill(); c.fillRect(x + 2.5, y - h * 0.07, 1.2, h * 0.07); }
    }
}

// ---------------------------------------------------------------- Programmzeitung: das echte Programm des Fernsehers
export function programm(c, w, h) {
    c.fillStyle = '#efe8d6'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#9c2a22'; c.fillRect(14, 14, w - 28, 66);
    c.fillStyle = '#fff6e2'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = '800 36px Georgia, serif'; c.fillText('ТЕЛЕПРОГРАММА', w / 2, 49, w - 48);
    const zeilen = [['18:55', 'Прогноз погоды'], ['19:00', 'Новости'], ['19:25', 'Реклама'], ['19:30', 'Жизнь леса'], ['20:15', 'Хоккей'], ['20:30', 'Любовь в Москве'], ['21:15', 'Инспектор Ломов'], ['22:00', 'Корабль «Восток-7»']];
    c.textAlign = 'left';
    zeilen.forEach(([zeit, titel], i) => {
        const y = 116 + i * 38;
        if (i % 2) { c.fillStyle = 'rgba(120,90,40,.12)'; c.fillRect(14, y - 19, w - 28, 38); }
        c.fillStyle = '#9c2a22'; c.font = '700 23px Georgia, serif'; c.fillText(zeit, 26, y);
        c.fillStyle = '#26211a'; c.font = '600 23px Georgia, serif'; c.fillText(titel, 106, y, w - 126);
    });
    const y0 = 428, g = c.createLinearGradient(0, y0, 0, h - 16); g.addColorStop(0, '#4d6f94'); g.addColorStop(1, '#d9c79c');   // Bild unten: Wald mit Bär
    c.fillStyle = g; c.fillRect(20, y0, w - 40, h - y0 - 18);
    for (let i = 0; i < 9; i++) { const x = 40 + i * 42; c.fillStyle = i % 2 ? '#28463a' : '#355a48'; c.beginPath(); c.moveTo(x - 24, h - 30); c.lineTo(x, y0 + 22 + (i * 37) % 30); c.lineTo(x + 24, h - 30); c.fill(); }
    c.fillStyle = '#5d3b22'; c.beginPath(); c.ellipse(w * 0.55, h - 46, 46, 27, 0, 0, 7); c.fill(); c.beginPath(); c.arc(w * 0.55 - 46, h - 62, 18, 0, 7); c.fill();
    c.beginPath(); c.arc(w * 0.55 - 57, h - 77, 6, 0, 7); c.arc(w * 0.55 - 37, h - 78, 6, 0, 7); c.fill();
}

// ---------------------------------------------------------------- Klaviertasten: 52 weiße, 36 schwarze (A bis c5), hinten oben
export function tasten(c, w, h) {
    const n = 52, b = w / n;
    c.fillStyle = '#f7f3e8'; c.fillRect(0, 0, w, h);
    const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, 'rgba(60,40,20,.35)'); g.addColorStop(0.25, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.fillStyle = '#6d6557'; for (let i = 1; i < n; i++) c.fillRect(i * b - 1, 0, 2, h);
    c.fillStyle = '#16120f';
    for (let i = 0; i < n - 1; i++) if (![1, 4].includes(i % 7)) c.fillRect((i + 1) * b - b * 0.3, 0, b * 0.6, h * 0.62);
}

// ---------------------------------------------------------------- Matrjoschka (Abwicklung: das Gesicht sitzt in der Mitte, oben = Kopf)
export function matrjoschka(c, w, h) {
    const m = w / 2;
    c.fillStyle = '#b8272b'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#e8b53a'; for (let i = 0; i < 46; i++) { c.beginPath(); c.arc((i * 61) % w, (i * 37) % (h * 0.5), 4, 0, 7); c.fill(); }     // Tupfen im Kopftuch
    c.fillStyle = '#22478e'; c.fillRect(0, h * 0.56, w, h * 0.44);                                                                              // Kleid
    c.fillStyle = '#f4ecd8'; c.beginPath(); c.moveTo(m - w * 0.17, h * 0.55); c.quadraticCurveTo(m, h * 0.5, m + w * 0.17, h * 0.55); c.lineTo(m + w * 0.14, h * 0.96); c.lineTo(m - w * 0.14, h * 0.96); c.fill();     // Schürze
    const blume = (x, y, r, f) => { c.fillStyle = f; for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(x + Math.cos(i * 1.047) * r * 0.62, y + Math.sin(i * 1.047) * r * 0.62, r * 0.46, r * 0.3, i * 1.047, 0, 7); c.fill(); } c.fillStyle = '#f0c040'; c.beginPath(); c.arc(x, y, r * 0.3, 0, 7); c.fill(); };
    c.fillStyle = '#2f7a44'; [[-34, 0.8], [34, 0.8], [0, 0.9], [-20, 0.66], [20, 0.66]].forEach(([dx, y]) => { c.beginPath(); c.ellipse(m + dx, h * y, 17, 7, dx / 40, 0, 7); c.fill(); });
    blume(m, h * 0.75, 27, '#c9302c'); blume(m - 35, h * 0.68, 13, '#d9688a'); blume(m + 35, h * 0.68, 13, '#d9688a');
    [0.1, 0.24, 0.76, 0.9].forEach(x => blume(w * x, h * 0.78, 18, '#e8b53a'));
    c.fillStyle = '#f0d0b0'; c.beginPath(); c.ellipse(m, h * 0.27, w * 0.1, h * 0.155, 0, 0, 7); c.fill();                                         // Gesicht
    c.fillStyle = '#5a3418'; c.beginPath(); c.moveTo(m - w * 0.1, h * 0.27); c.quadraticCurveTo(m - w * 0.09, h * 0.12, m, h * 0.115); c.quadraticCurveTo(m + w * 0.09, h * 0.12, m + w * 0.1, h * 0.27); c.quadraticCurveTo(m + w * 0.06, h * 0.18, m, h * 0.165); c.quadraticCurveTo(m - w * 0.06, h * 0.18, m - w * 0.1, h * 0.27); c.fill();
    c.fillStyle = 'rgba(222,90,80,.6)'; [-1, 1].forEach(s => { c.beginPath(); c.arc(m + s * w * 0.057, h * 0.32, 10, 0, 7); c.fill(); });
    c.fillStyle = '#231a14'; [-1, 1].forEach(s => { c.beginPath(); c.ellipse(m + s * w * 0.038, h * 0.265, 5, 6, 0, 0, 7); c.fill(); });
    c.strokeStyle = '#5a3418'; c.lineWidth = 2.5; [-1, 1].forEach(s => { c.beginPath(); c.arc(m + s * w * 0.038, h * 0.262, 12, Math.PI * 1.2, Math.PI * 1.8); c.stroke(); });
    c.fillStyle = '#c0282a'; c.beginPath(); c.ellipse(m, h * 0.36, 9, 5, 0, 0, 7); c.fill();
    c.fillStyle = '#e8b53a'; c.beginPath(); c.moveTo(m, h * 0.46); c.lineTo(m - 30, h * 0.55); c.lineTo(m - 6, h * 0.53); c.lineTo(m, h * 0.6); c.lineTo(m + 6, h * 0.53); c.lineTo(m + 30, h * 0.55); c.fill();    // Knoten des Tuchs
}

// ---------------------------------------------------------------- Gschel: blaue Blüten auf Weiß (Abwicklung der Vase)
export function gzhel(c, w, h) {
    c.fillStyle = '#f8f9fb'; c.fillRect(0, 0, w, h);
    const blatt = (x, y, l, b, a, tief = '#17428f', hell = '#7aa0d8') => { c.save(); c.translate(x, y); c.rotate(a); const g = c.createLinearGradient(0, 0, 0, -l); g.addColorStop(0, tief); g.addColorStop(1, hell); c.fillStyle = g; c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(b, -l * 0.3, b * 0.8, -l * 0.9, 0, -l); c.bezierCurveTo(-b * 0.8, -l * 0.9, -b, -l * 0.3, 0, 0); c.fill(); c.restore(); };
    for (let i = 0; i < 4; i++) {
        const x = w * (i + 0.5) / 4, y = h * 0.52;
        c.strokeStyle = '#1b4592'; c.lineWidth = 3; c.beginPath(); c.moveTo(x, y); c.bezierCurveTo(x + 40, y + 60, x - 30, y + 80, x + 10, h * 0.86); c.stroke();
        for (let j = 0; j < 8; j++) blatt(x, y, 46, 17, j * Math.PI / 4);
        for (let j = 0; j < 6; j++) blatt(x, y, 22, 9, j * Math.PI / 3 + 0.3, '#0f2f6d', '#3d6bb5');
        blatt(x + 12, h * 0.76, 38, 12, 1.2); blatt(x - 6, h * 0.8, 38, 12, -1.3);
    }
    c.fillStyle = '#17428f'; c.fillRect(0, h * 0.03, w, 9); c.fillRect(0, h * 0.94, w, 11); c.fillRect(0, h * 0.2, w, 3); c.fillRect(0, h * 0.89, w, 3);
    for (let i = 0; i < 24; i++) { c.beginPath(); c.arc(w * (i + 0.5) / 24, h * 0.13, 6, 0, 7); c.fill(); }
}

// ---------------------------------------------------------------- Globus (grobe Erdteile, Plattkarte)
export function globus(c, w, h) {
    c.fillStyle = '#5b93b8'; c.fillRect(0, 0, w, h);
    c.strokeStyle = 'rgba(255,255,255,.35)'; c.lineWidth = 1; for (let i = 1; i < 12; i++) { c.beginPath(); c.moveTo(w * i / 12, 0); c.lineTo(w * i / 12, h); c.stroke(); } for (let i = 1; i < 6; i++) { c.beginPath(); c.moveTo(0, h * i / 6); c.lineTo(w, h * i / 6); c.stroke(); }
    const P = (f, pts) => { c.fillStyle = f; c.beginPath(); pts.forEach(([l, b], i) => c[i ? 'lineTo' : 'moveTo']((l + 180) / 360 * w, (90 - b) / 180 * h)); c.fill(); };
    P('#d9b06a', [[-165, 65], [-100, 72], [-60, 58], [-80, 28], [-97, 16], [-118, 33], [-128, 52]]); P('#9ab86a', [[-80, 10], [-50, 0], [-36, -8], [-58, -36], [-70, -54], [-75, -18]]);
    P('#e0c07a', [[-16, 28], [10, 36], [32, 31], [50, 11], [38, -18], [20, -35], [12, -6], [-10, 6]]); P('#c98a5a', [[-10, 38], [2, 51], [10, 60], [28, 71], [40, 66], [30, 46], [12, 44]]);
    P('#c0574a', [[30, 70], [70, 74], [110, 76], [178, 68], [142, 52], [130, 43], [85, 50], [50, 50], [32, 52]]); P('#b9a85a', [[35, 45], [85, 49], [130, 42], [120, 24], [105, 10], [80, 8], [70, 22], [45, 14], [36, 32]]);
    P('#cf9a5a', [[114, -22], [135, -12], [153, -27], [146, -39], [116, -34]]); P('#f2f5f7', [[-180, -72], [180, -72], [180, -90], [-180, -90]]); P('#f2f5f7', [[-50, 60], [-22, 70], [-30, 82], [-58, 78]]);
}

const FELDER = { teppich, winter: winterkirche, birken: birkenwald, still: stillleben, zeitung: programm, noten, foto0: foto(0), foto1: foto(1), foto2: foto(2), foto3: foto(3), globus, matr: matrjoschka, gzhel, tasten };
