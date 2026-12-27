// Malhilfen für alle Zimmer (von bilder.js vor malen/<zimmer>.js geladen). Alles malt in (c, w, h) eines Canvas-2D.
function zufall(saat = 1) { let s = saat * 9301 + 49297; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; r(); r(); r(); return r; }
function voll(c, w, h, f) { c.fillStyle = f; c.fillRect(0, 0, w, h); }
function verlauf(c, w, h, ...f) { const g = c.createLinearGradient(0, 0, 0, h); f.forEach((x, i) => g.addColorStop(i / (f.length - 1), x)); c.fillStyle = g; c.fillRect(0, 0, w, h); }
function kreis(c, x, y, r, f) { c.fillStyle = f; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
function form(c, f, pkt) { c.fillStyle = f; c.beginPath(); pkt.forEach((p, i) => (i ? c.lineTo(...p) : c.moveTo(...p))); c.closePath(); c.fill(); }
function strich(c, f, b, pkt) { c.strokeStyle = f; c.lineWidth = b; c.lineCap = c.lineJoin = 'round'; c.beginPath(); pkt.forEach((p, i) => (i ? c.lineTo(...p) : c.moveTo(...p))); c.stroke(); }
function schrift(c, t, x, y, px, f = '#2a2118', { font = 'Georgia, "Times New Roman", serif', dick = 700, max = 0, mitte = true } = {}) {
    do { c.font = `${dick} ${px}px ${font}`; px -= 1; } while (max && c.measureText(t).width > max && px > 6);
    c.fillStyle = f; c.textAlign = mitte ? 'center' : 'left'; c.textBaseline = 'middle'; c.fillText(t, x, y);
}
function blume(c, x, y, r, f = '#e8a0a0', mitte = '#f0c848', n = 6) { c.fillStyle = f; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; c.beginPath(); c.ellipse(x + Math.cos(a) * r * 0.58, y + Math.sin(a) * r * 0.58, r * 0.5, r * 0.32, a, 0, 7); c.fill(); } kreis(c, x, y, r * 0.26, mitte); }
function baum(c, x, y, g, laub = '#5f9450', stamm = '#6a4a34') { c.fillStyle = stamm; c.fillRect(x - g * 0.05, y - g * 0.5, g * 0.1, g * 0.5); [[0, -0.75, 0.3], [-0.2, -0.6, 0.23], [0.2, -0.6, 0.23], [0, -0.52, 0.26]].forEach(([dx, dy, r]) => kreis(c, x + dx * g, y + dy * g, r * g, laub)); }
function tanne(c, x, y, g, f = '#2f5a44') { for (let i = 0; i < 4; i++) form(c, f, [[x - g * (0.3 - i * 0.06), y - g * (0.1 + i * 0.2)], [x + g * (0.3 - i * 0.06), y - g * (0.1 + i * 0.2)], [x, y - g * (0.42 + i * 0.2)]]); }
function haus(c, x, y, g, wand = '#c98d58', dach = '#8a3b2f') { c.fillStyle = wand; c.fillRect(x - g * 0.4, y - g * 0.45, g * 0.8, g * 0.45); form(c, dach, [[x - g * 0.5, y - g * 0.43], [x + g * 0.5, y - g * 0.43], [x, y - g * 0.85]]); c.fillStyle = '#fbe9b0'; [-0.24, 0.08].forEach(d => c.fillRect(x + d * g, y - g * 0.32, g * 0.16, g * 0.18)); }
function wolke(c, x, y, g, f = 'rgba(255,255,255,.9)') { [[0, 0, 0.2], [-0.22, 0.05, 0.15], [0.22, 0.05, 0.16], [0.08, -0.08, 0.16]].forEach(([dx, dy, r]) => kreis(c, x + dx * g, y + dy * g, r * g, f)); }
// Foto einer Person (Brustbild): haare 'lang' | 'kurz' | 'zoepfe'
function portraet(c, w, h, { grund = '#b9c9d4', haut = '#eec3a2', haar = '#5a3a24', kleid = '#a8443c', haare = 'kurz', bart = false, brille = false } = {}) {
    voll(c, w, h, grund); const x = w / 2, y = h * 0.42, r = Math.min(w, h) * 0.19;
    if (haare === 'lang') { c.fillStyle = haar; c.beginPath(); c.ellipse(x, y + r * 0.5, r * 1.32, r * 1.75, 0, 0, 7); c.fill(); }
    if (haare === 'zoepfe') [-1, 1].forEach(s => { c.fillStyle = haar; c.beginPath(); c.ellipse(x + s * r * 1.15, y + r * 0.9, r * 0.28, r * 0.8, 0, 0, 7); c.fill(); });
    c.fillStyle = kleid; c.beginPath(); c.ellipse(x, h * 1.02, w * 0.36, h * 0.32, 0, 0, 7); c.fill(); c.fillStyle = haut; c.fillRect(x - r * 0.35, y + r * 0.6, r * 0.7, r * 0.9);
    c.beginPath(); c.ellipse(x, y, r, r * 1.2, 0, 0, 7); c.fill(); c.fillStyle = haar; c.beginPath(); c.ellipse(x, y - r * 0.55, r * 1.06, r * 0.78, 0, Math.PI, 0); c.fill();
    [-1, 1].forEach(s => { kreis(c, x + s * r * 0.38, y + r * 0.02, r * 0.1, '#33241a'); if (brille) { c.strokeStyle = '#2a2a2e'; c.lineWidth = Math.max(1, r * 0.07); c.beginPath(); c.arc(x + s * r * 0.38, y + r * 0.02, r * 0.28, 0, 7); c.stroke(); } });
    if (bart) { c.fillStyle = haar; c.beginPath(); c.ellipse(x, y + r * 0.8, r * 0.66, r * 0.5, 0, 0, 7); c.fill(); } c.strokeStyle = '#a8443c'; c.lineWidth = Math.max(1, r * 0.09); c.beginPath(); c.arc(x, y + r * 0.42, r * 0.3, 0.3, Math.PI - 0.3); c.stroke();
}
// Teppich: Rand, Streifen, Rauten
function musterteppich(c, w, h, { grund = '#8a2f34', rand = '#22365a', hell = '#e8d5a4', zier = '#c98a3f', felder = 3 } = {}) {
    voll(c, w, h, rand); const d = Math.min(w, h) * 0.05; c.fillStyle = hell; c.fillRect(d, d, w - 2 * d, h - 2 * d); c.fillStyle = grund; c.fillRect(d * 1.4, d * 1.4, w - 2.8 * d, h - 2.8 * d); c.strokeStyle = zier; c.lineWidth = d * 0.25; c.strokeRect(d * 2.4, d * 2.4, w - 4.8 * d, h - 4.8 * d);
    const b = (w - 6 * d) / felder; for (let i = 0; i < felder; i++) { const x = 3 * d + b * (i + 0.5), y = h / 2; [[0.46, hell], [0.4, rand], [0.3, zier], [0.2, grund], [0.1, hell]].forEach(([q, f]) => form(c, f, [[x - b * q, y], [x, y - (h - 6 * d) * q], [x + b * q, y], [x, y + (h - 6 * d) * q]])); }
}
