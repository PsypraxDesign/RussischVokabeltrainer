// Film „Katharina die Große“ (1744–1783) – Stil: Rokoko. Pastelltöne (Rosé, Mint, Himmelblau, Creme), Gold und Rocaille,
// weiche Verläufe statt Konturen, Perücken und Reifröcke, Licht wie auf einem Gemälde von Boucher oder Fragonard.
import { B, H, ebene, zufall, weich, rampe, lerp, klemm, misch, dunkler, heller, mitAlpha, verlauf, schein, figur, pferd, reiter, kamera, linie, kreis, vieleck, feuer, kuppel, karte, kartenOrt, schrift, schnee, tanne } from './pinsel.js';

const P = { rose: '#f0b8c4', pink: '#f8dadf', mint: '#bcdfcd', sky: '#a9cde6', creme: '#fbf0d9', lav: '#cbbfe4', gold: '#d9b25a', goldL: '#f5e3a4', goldD: '#a47e2c', puder: '#f4eff3', gruen: '#4f7a5a', rot: '#b5473f', tinte: '#6a4a5a' };

// ---------- Rokoko-Werkzeuge ----------
function puff(c, x, y, r, farbe, a = 1) { const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, mitAlpha(farbe, a)); g.addColorStop(.55, mitAlpha(farbe, a * .6)); g.addColorStop(1, mitAlpha(farbe, 0)); c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); }
function wolke(c, x, y, s, hell = '#fff8f0', schatten = '#f0c0cc') {
    [[0, 0, 46], [44, -14, 52], [94, -2, 44], [48, 12, 50], [-34, 10, 32], [128, 12, 32]].forEach(([dx, dy, r]) => puff(c, x + dx * s, y + dy * s + 8 * s, r * s, schatten, .55));
    [[0, -4, 42], [44, -20, 48], [94, -8, 40], [48, 2, 46], [-34, 4, 28], [128, 6, 28]].forEach(([dx, dy, r]) => puff(c, x + dx * s, y + dy * s, r * s, hell, .95));
}
function himmel(c, stops, hoehe = H) { c.fillStyle = verlauf(c, 0, 0, 0, hoehe, stops); c.fillRect(-600, 0, B + 1400, hoehe); }
function sock(c, x, y, rx, ry, a = .28) { c.save(); c.globalAlpha = a; c.fillStyle = '#5a3a5a'; c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, 6.3); c.fill(); c.restore(); }
function rocaille(c, x, y, s, sg = 1, farbe = P.gold) {        // ein Eck-Ornament: C-Schnecken und Blatt
    c.save(); c.translate(x, y); c.scale(sg * s, s); c.lineCap = 'round';
    const gold = (w) => { c.lineWidth = w; c.strokeStyle = P.goldD; c.stroke(); c.lineWidth = w * .55; c.strokeStyle = farbe; c.stroke(); c.lineWidth = w * .2; c.strokeStyle = P.goldL; c.stroke(); };
    c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(46, 0, 70, 22, 54, 44); c.bezierCurveTo(44, 56, 26, 50, 30, 38); gold(9);
    c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(0, 46, 22, 70, 44, 54); c.bezierCurveTo(56, 44, 50, 26, 38, 30); gold(9);
    c.beginPath(); c.moveTo(10, 10); c.bezierCurveTo(40, 30, 62, 70, 100, 76); gold(5);
    c.beginPath(); c.moveTo(10, 10); c.bezierCurveTo(30, 40, 70, 62, 76, 100); gold(5);
    c.beginPath(); c.ellipse(60, 60, 9, 5, .8, 0, 6.3); c.fillStyle = farbe; c.fill(); c.strokeStyle = P.goldD; c.lineWidth = 1.6; c.stroke();
    c.restore();
}
function rahmen(c) {
    c.drawImage(ebene('ekaterina-rahmen', (e) => {
        const g = (x0, y0, x1, y1) => verlauf(e, x0, y0, x1, y1, [[0, P.goldD], [.3, P.goldL], [.55, P.gold], [1, P.goldD]]);
        e.fillStyle = g(0, 0, B, H); e.fillRect(0, 0, B, 24); e.fillRect(0, H - 24, B, 24); e.fillRect(0, 0, 24, H); e.fillRect(B - 24, 0, 24, H);
        e.strokeStyle = '#7a5a1a'; e.lineWidth = 2; e.strokeRect(1, 1, B - 2, H - 2); e.strokeRect(24, 24, B - 48, H - 48);
        e.strokeStyle = P.goldL; e.lineWidth = 1.5; e.strokeRect(10, 10, B - 20, H - 20);
        e.fillStyle = P.creme; for (let x = 38; x < B - 30; x += 18) { [12, H - 12].forEach(y => { e.beginPath(); e.arc(x, y, 3.2, 0, 6.3); e.fill(); }); }
        for (let y = 38; y < H - 30; y += 18) { [12, B - 12].forEach(x => { e.beginPath(); e.arc(x, y, 3.2, 0, 6.3); e.fill(); }); }
        rocaille(e, 6, 6, .8, 1); rocaille(e, B - 6, 6, .8, -1); e.save(); e.translate(0, H); e.scale(1, -1); rocaille(e, 6, 6, .8, 1); rocaille(e, B - 6, 6, .8, -1); e.restore();
        // Muschel oben Mitte
        e.save(); e.translate(B / 2, 22); for (let i = 0; i < 9; i++) { const a = Math.PI + (i + .5) / 9 * Math.PI; e.beginPath(); e.moveTo(0, 6); e.quadraticCurveTo(Math.cos(a) * 30, Math.sin(a) * 30 + 6, Math.cos(a) * 46, Math.sin(a) * 40 + 8); e.lineTo(Math.cos(a + .2) * 46, Math.sin(a + .2) * 40 + 8); e.closePath(); e.fillStyle = i % 2 ? P.gold : P.goldL; e.fill(); e.strokeStyle = P.goldD; e.lineWidth = 1.2; e.stroke(); } e.restore();
    }), 0, 0);
}
function fenster(c, fn) { c.save(); c.beginPath(); c.rect(24, 24, B - 48, H - 48); c.clip(); fn(c); c.restore(); }
function szene(c, fn) { fenster(c, fn); rahmen(c); }
function boden(c, y, farbe, farbe2) { c.fillStyle = verlauf(c, 0, y, 0, H, [[0, farbe], [1, farbe2]]); c.fillRect(-600, y, B + 1400, H - y + 20); }
function perueckeKopf(c, x, y, h, blick = 1, t = 0) {     // gepuderte Frisur über dem Kopf (Maße in h)
    c.save(); c.translate(x, y); c.scale(blick * h, h);
    puff(c, -.01, -.985, .1, P.puder, .98); puff(c, -.045, -.93, .06, P.puder, .9);
    c.beginPath(); c.ellipse(-.01, -.99, .06, .045, 0, 0, 6.3); c.fillStyle = P.puder; c.fill();
    c.restore();
}
function perueckeHerr(c, x, y, h, blick = 1) {        // Herrenperücke: Seitenlocken
    c.save(); c.translate(x, y); c.scale(blick * h, h); c.beginPath(); c.ellipse(-.012, -.935, .072, .08, 0, 0, 6.3); c.fillStyle = P.puder; c.fill();
    [-.05, -.07].forEach((dx, i) => { c.beginPath(); c.ellipse(dx, -.88 + i * .02, .028, .02, 0, 0, 6.3); c.fillStyle = '#e6dfe6'; c.fill(); });
    c.restore();
}
function dame(c, x, y, h, o = {}) {
    const b = o.blick || 1, sw = Math.sin((o.t || 0) * 1.4 + (o.ph || 0)) * .012;
    figur(c, x, y, h, { gewand: 'kleid', frau: true, farbe: o.oben || P.rose, farbe2: P.goldL, haar: '#d8d0d8', haut: '#f3d3c0', arme: o.arme || 'gefaltet', ...o.figur, blick: b });
    c.save(); c.translate(x, y); c.scale(b * h, h);
    const sk = o.rock || P.pink, br = o.breite || .42;
    c.beginPath(); c.moveTo(-.075, -.58); c.bezierCurveTo(-.14, -.46, -br * 1.05 + sw, -.36, -br + sw * 2, -.07);
    for (let i = 0; i <= 8; i++) { const u = -br + sw * 2 + (2 * br - sw * 4) * i / 8; c.quadraticCurveTo(u + br / 8, -.03 + (i % 2 ? .012 : -.012), u + br / 4, -.07 + (i % 2 ? 0 : .0)); i++; }
    c.lineTo(br - sw * 2, -.07); c.bezierCurveTo(br * 1.05 - sw, -.36, .14, -.46, .075, -.58); c.closePath();
    c.fillStyle = verlauf(c, -br, 0, br, 0, [[0, dunkler(sk, .14)], [.45, heller(sk, .25)], [1, dunkler(sk, .1)]]); c.fill();
    c.strokeStyle = mitAlpha('#8a5a6a', .35); c.lineWidth = .004; c.beginPath(); for (let i = -3; i <= 3; i++) { c.moveTo(i * .02, -.55); c.quadraticCurveTo(i * .1, -.3, i * br * .28, -.08); } c.stroke();
    c.beginPath(); c.moveTo(-br + .02, -.12); c.quadraticCurveTo(0, -.22, br - .02, -.12); c.lineWidth = .02; c.strokeStyle = P.creme; c.stroke();     // Spitzensaum
    [[-.2, -.3], [.18, -.26], [0, -.18]].forEach(([rx, ry]) => { c.beginPath(); c.arc(rx, ry, .022, 0, 6.3); c.fillStyle = P.rot; c.fill(); });
    c.restore();
    perueckeKopf(c, x, y, h, b);
}
function herr(c, x, y, h, o = {}) {
    figur(c, x, y, h, { gewand: 'mantel', farbe: o.farbe || '#9fb7d8', farbe2: P.goldL, hose: '#f4efe8', schuh: '#3a2c30', haut: '#f0d2bb', haar: '#e6dfe6', arme: 'unten', ...o });
    if (!o.kopf) perueckeHerr(c, x, y, h, o.blick || 1);
}

// ---------- 1. Prinzessin Sophie reist nach Russland ----------
function kutsche(c, x, y, t, farbe = P.rose) {
    c.save(); c.translate(x, y); sock(c, 0, 2, 120, 12, .3);
    // Räder
    [[-72, 36], [72, 30]].forEach(([wx, r]) => {
        c.save(); c.translate(wx, -r); c.beginPath(); c.arc(0, 0, r, 0, 6.3); c.strokeStyle = '#6a4a2a'; c.lineWidth = 6; c.stroke(); c.strokeStyle = P.gold; c.lineWidth = 2.2; c.stroke();
        c.rotate(t * 3 * (36 / r) * -1); c.strokeStyle = '#6a4a2a'; c.lineWidth = 3; c.beginPath(); for (let k = 0; k < 8; k++) { c.moveTo(0, 0); c.lineTo(Math.cos(k * .785) * r, Math.sin(k * .785) * r); } c.stroke(); c.restore();
    });
    // Kasten
    c.beginPath(); c.moveTo(-104, -46); c.bezierCurveTo(-120, -80, -118, -130, -96, -152); c.bezierCurveTo(-60, -182, 60, -182, 96, -152); c.bezierCurveTo(118, -130, 120, -80, 104, -46);
    c.bezierCurveTo(60, -30, -60, -30, -104, -46); c.closePath(); c.fillStyle = verlauf(c, -110, 0, 110, 0, [[0, dunkler(farbe, .1)], [.5, heller(farbe, .2)], [1, dunkler(farbe, .15)]]); c.fill(); c.lineWidth = 3; c.strokeStyle = P.goldD; c.stroke();
    // Fenster mit Sophie
    c.save(); c.beginPath(); c.roundRect(-52, -146, 104, 68, 14); c.clip(); c.fillStyle = '#cfe4f2'; c.fillRect(-60, -150, 120, 80);
    figur(c, 0, -52, 118, { gewand: 'kleid', frau: true, farbe: '#9fc4a8', farbe2: P.goldL, haar: '#c9a890', haut: '#f3d3c0', arme: 'gefaltet', kopf: 'pelz', kopfFarbe: '#f6f0f0', blick: 1 });
    c.restore(); c.beginPath(); c.roundRect(-52, -146, 104, 68, 14); c.lineWidth = 4; c.strokeStyle = P.gold; c.stroke(); c.lineWidth = 1.2; c.strokeStyle = P.goldD; c.stroke();
    c.lineWidth = 3; c.strokeStyle = P.gold; c.beginPath(); c.moveTo(-96, -120); c.quadraticCurveTo(-76, -110, -76, -80); c.moveTo(96, -120); c.quadraticCurveTo(76, -110, 76, -80); c.moveTo(-100, -64); c.quadraticCurveTo(0, -46, 100, -64); c.stroke();
    [[-66, -108], [66, -108]].forEach(([sx, sy]) => { c.beginPath(); c.ellipse(sx, sy, 8, 5, 0, 0, 6.3); c.fillStyle = P.goldL; c.fill(); });
    // Kutscher vorn
    c.fillStyle = '#7a5a6a'; c.fillRect(100, -86, 38, 6);
    figur(c, 126, -80, 78, { gewand: 'mantel', farbe: '#6a7aa8', farbe2: P.gold, kopf: 'dreispitz', kopfFarbe: '#2a2630', arme: 'vor', blick: 1, haut: '#e8c2a8' });
    c.restore();
}
function szenePrinzessin(c, t) {
    szene(c, (c) => {
        const cam = 520 + t * 38;
        himmel(c, [[0, '#9cc4e8'], [.55, '#d9e6f2'], [1, '#fbe4d4']], 340);
        puff(c, 760 - (cam - 600) * .1, 250, 260, '#fff2cf', .8);
        c.save(); c.translate(-(cam - 600) * .12, 0); wolke(c, 160, 100, 1.3); wolke(c, 640, 70, 1.0); wolke(c, 1000, 130, 1.4, '#fffaf4', '#f2cbd8'); c.restore();
        const grenze = (y) => 1050 + Math.sin(y * .04) * 16;
        kamera(c, { x: cam, y: 330, zoom: 1.28 }, (c) => {
            // ferne Hügel
            c.save(); c.beginPath(); c.moveTo(-400, 360); for (let x = -400; x <= 2400; x += 20) c.lineTo(x, 330 - 26 * Math.sin(x / 190) - 12 * Math.sin(x / 70)); c.lineTo(2400, 380); c.lineTo(-400, 380); c.closePath(); c.fillStyle = verlauf(c, -400, 0, 2400, 0, [[0, '#c3d9ce'], [.43, '#cfe0d4'], [.46, '#e8eef6'], [1, '#e4eaf4']]); c.fill(); c.restore();
            // Wiese links, Schnee rechts
            c.fillStyle = verlauf(c, 0, 340, 0, 560, [[0, '#b7e0aa'], [1, '#86c08a']]); c.fillRect(-400, 340, 1100 + 400, 240);
            c.save(); c.beginPath(); c.moveTo(grenze(340), 340); for (let y = 340; y <= 580; y += 12) c.lineTo(grenze(y), y); c.lineTo(2500, 580); c.lineTo(2500, 340); c.closePath(); c.fillStyle = verlauf(c, 0, 340, 0, 560, [[0, '#f6f8fc'], [1, '#dce5f2']]); c.fill(); c.restore();
            // Weg
            c.beginPath(); c.moveTo(-400, 436); for (let x = -400; x <= 2400; x += 30) c.lineTo(x, 440 + Math.sin(x / 140) * 4); for (let x = 2400; x >= -400; x -= 30) c.lineTo(x, 486 + Math.sin(x / 140) * 4); c.closePath(); c.fillStyle = verlauf(c, -400, 0, 2400, 0, [[0, '#dcc79a'], [.43, '#d6c39c'], [.47, '#d9dde8'], [1, '#cfd6e4']]); c.fill();
            // Gärten und Bäume links
            [150, 380, 560, 800, 920].forEach((x, i) => { const s = .85 + (i % 3) * .15; sock(c, x, 400, 40 * s, 8 * s); linie(c, [[x, 400], [x, 340 - 20 * s]], '#7a5a4a', 7 * s); puff(c, x, 310 - 16 * s, 56 * s, i % 2 ? '#90c890' : '#a9d89a', 1); puff(c, x - 12 * s, 300 - 16 * s, 34 * s, '#d4efc0', .8); });
            // Fachwerkhaus
            const fw = (x, y, w, s) => {
                sock(c, x, y, w * .6, 10 * s); c.fillStyle = '#f7ecd2'; c.fillRect(x - w / 2, y - 80 * s, w, 80 * s); c.strokeStyle = '#7a5a3a'; c.lineWidth = 4 * s; c.strokeRect(x - w / 2, y - 80 * s, w, 80 * s);
                c.beginPath(); c.moveTo(x - w / 2, y - 40 * s); c.lineTo(x + w / 2, y - 40 * s); c.moveTo(x - w / 4, y - 80 * s); c.lineTo(x - w / 4, y); c.moveTo(x + w / 4, y - 80 * s); c.lineTo(x + w / 4, y); c.moveTo(x - w / 2, y); c.lineTo(x - w / 4, y - 40 * s); c.moveTo(x + w / 2, y); c.lineTo(x + w / 4, y - 40 * s); c.stroke();
                vieleck(c, [[x - w * .6, y - 78 * s], [x, y - 140 * s], [x + w * .6, y - 78 * s]], '#c8605a'); vieleck(c, [[x, y - 140 * s], [x + w * .6, y - 78 * s], [x + w * .2, y - 78 * s]], '#a84a4a');
                [-.28, .28].forEach(d => { c.fillStyle = '#cfe4f2'; c.fillRect(x + d * w - 10 * s, y - 66 * s, 20 * s, 20 * s); c.strokeStyle = '#7a5a3a'; c.lineWidth = 2; c.strokeRect(x + d * w - 10 * s, y - 66 * s, 20 * s, 20 * s); });
                c.fillStyle = '#d87a8a'; for (let k = 0; k < 6; k++) { c.beginPath(); c.arc(x - w / 2 + 6 + k * w / 5.6, y + 2, 4 * s, 0, 6.3); c.fill(); }
            };
            fw(250, 392, 150, 1); fw(690, 388, 100, .7);
            for (let i = 0; i < 4; i++) puff(c, 275 + i * 10 + Math.sin(t * .6 + i) * 4, 232 - i * 22 - ((t * 6) % 10), 14 + i * 6, '#ffffff', .4 - i * .07);
            // Schnee-Tannen rechts
            [1130, 1210, 1330, 1450, 1640, 1760].forEach((x, i) => { const h = 120 + (i % 3) * 30; sock(c, x, 408, 34, 7, .2); tanne(c, x, 408, h, i % 2 ? '#4e7a68' : '#5a8a74', true); });
            // Kirche
            sock(c, 1540, 410, 110, 12, .2);
            c.fillStyle = verlauf(c, 1460, 0, 1620, 0, [[0, '#fbf3ea'], [.7, '#f6e4e4'], [1, '#d8c4d4']]); c.fillRect(1460, 330, 160, 80);
            vieleck(c, [[1450, 332], [1540, 296], [1630, 332]], '#f4f6fb'); [-50, 0, 50].forEach(d => { c.fillStyle = '#6a7aa8'; c.beginPath(); c.roundRect(1540 + d - 7, 346, 14, 30, [7, 7, 0, 0]); c.fill(); });
            c.fillStyle = '#f6e4e4'; c.fillRect(1520, 250, 40, 60); kuppel(c, 1540, 250, 24, P.gold); [-62, 62].forEach(d => { c.fillRect(1540 + d - 12, 290, 24, 24); kuppel(c, 1540 + d, 290, 12, '#6a7aa8', { kreuzFarbe: P.gold }); });
            // die Kutsche samt Gespann
            const kx = 360 + t * 46, bob = Math.sin(t * 5) * 1.4;
            kutsche(c, kx, 480 + bob, t, P.rose);
            [[200, '#f4efe6', 0], [300, '#c8c0c8', 1.6]].forEach(([dx, f, ph]) => { sock(c, kx + dx, 482, 50, 7, .3); pferd(c, kx + dx, 478 + bob, 92, { farbe: f, lauf: t * 6.3 + ph, blick: 1 }); });
            linie(c, [[kx + 112, 410], [kx + 216, 420], [kx + 316, 422]], '#7a5a4a', 1.6);
        });
        // Schneefall sobald die Kutsche die Grenze überquert
        const a = weich(10, 16, t);
        if (a > 0) { c.save(); c.globalAlpha = a; schnee(c, t, { n: 110, saat: 3, wind: 10, farbe: '#ffffff' }); c.restore(); }
    });
}

// ---------- 2. Der Umsturz, 1762 ----------
function szenePerevorot(c, t) {
    szene(c, (c) => {
        himmel(c, [[0, '#2f3560'], [.35, '#6a5a98'], [.62, '#e69aa0'], [.82, '#ffd2a0'], [1, '#ffe8b8']], 380);
        const sz = zufall(5); for (let i = 0; i < 40; i++) { c.globalAlpha = .6 * (1 - sz(0, 1) * .7); c.fillStyle = '#fff'; c.fillRect(sz(0, B), sz(0, 170), 1.6, 1.6); } c.globalAlpha = 1;
        puff(c, 160, 90, 70, '#fff4d0', .8); kreis(c, 160, 90, 26, '#fff8e0');
        puff(c, 830, 330, 300, '#ffe0a0', .85);
        wolke(c, 300 - (t * 2.5) % 60, 190, 1.2, '#f8d0d8', '#9a7aa8'); wolke(c, 620 + (t * 2) % 40, 150, 1.0, '#fbd8c8', '#a88aa8');
        // Stadt am Horizont
        c.fillStyle = '#7a6a9a'; c.beginPath(); c.moveTo(380, 380); [[420, 350], [470, 350], [520, 380]].forEach(([x, y]) => c.lineTo(x, y)); c.lineTo(1100, 380); c.closePath(); c.fill();
        c.fillStyle = '#7a6a9a'; c.fillRect(560, 340, 300, 42); [[610, 300], [700, 288], [790, 304]].forEach(([x, y]) => { c.fillRect(x - 14, y, 28, 44); vieleck(c, [[x - 18, y], [x, y - 44], [x + 18, y]], '#7a6a9a'); });
        c.fillRect(698, 230, 4, 62); vieleck(c, [[696, 290], [700, 232], [704, 290]], '#8a7aaa'); [[900, 330], [950, 322]].forEach(([x, y]) => { c.fillRect(x - 20, y, 40, 56); kuppel(c, x, y, 17, '#a08aaa', { mitKreuz: false }); });
        boden(c, 380, '#9a8ab8', '#5a5278');
        c.fillStyle = verlauf(c, 0, 380, 0, 420, [[0, 'rgba(255,214,170,.7)'], [1, 'rgba(255,214,170,0)']]); c.fillRect(0, 380, B, 40);
        // Straße
        c.beginPath(); c.moveTo(380, 382); c.lineTo(520, 382); c.lineTo(900, 576); c.lineTo(-120, 576); c.closePath(); c.fillStyle = 'rgba(230,200,190,.45)'; c.fill();
        // Soldaten der Garde marschieren hinter ihr
        const grün = '#4a7a5a', gr2 = '#3a6a4a';
        for (let i = 0; i < 9; i++) {
            const row = i % 3, col = Math.floor(i / 3), x = 80 + col * 98 + row * 28 + Math.sin(t * .5) * 2, y = 454 + row * 12 - col * 4, h = 168 - row * 6;
            const fr = t * 3.2 + i * .9;
            sock(c, x, y + 2, 26, 5, .3);
            const hand = i % 3 === 1 ? (g) => { linie(g, [[0, .02], [0, -.34]], '#6a4a2a', .022); feuer(g, 0, -.33, .16, t + i, i); } : (g) => linie(g, [[-.1, .15], [.04, -.62]], '#4a3a30', .018);
            figur(c, x, y - Math.abs(Math.sin(fr)) * 2.6, h, { gewand: 'uniform', farbe: grün, farbe2: '#f1e6d0', hose: '#f1ece2', kopf: 'dreispitz', kopfFarbe: '#2a2630', arme: 'vor', haut: '#e8c2a8', haar: '#e6dfe6', gang: fr, blick: 1, riemen: true, hand });
        }
        // Katharina auf Schimmel in Gardeuniform
        const hub = Math.sin(t * 3.2) * 2;
        puff(c, 600, 330, 200, '#ffe9bc', .6);
        sock(c, 600, 476, 130, 12, .32);
        reiter(c, 600, 470 + hub, 176, { farbe: '#f2eeee', lauf: t * 3.2 }, { gewand: 'uniform', farbe: grün, farbe2: '#c24a3e', frau: true, kopf: 'dreispitz', kopfFarbe: '#2a2630', arme: 'zeigt', haar: '#9a7050', haut: '#f3d3c0', decke: '#c24a3e', hose: '#f1ece2' });
        c.save(); c.translate(600 + 176 * .18, 470 + hub - 176 * 1.62); [0, 1, 2, 3, 4].forEach(i => { c.beginPath(); c.ellipse(-30 + i * 8, -4 + Math.abs(i - 2) * 2, 7, 3.4, .3 * (i - 2), 0, 6.3); c.fillStyle = '#5a8a4a'; c.fill(); }); c.restore();
        // Fahne der Garde
        const fx = 330; linie(c, [[fx, 470], [fx, 206]], '#7a5a3a', 4); c.beginPath(); for (let k = 0; k <= 10; k++) c.lineTo(fx + k * 7.4, 208 + Math.sin(k * .8 - t * 4) * 3 + k * .6); for (let k = 10; k >= 0; k--) c.lineTo(fx + k * 7.4, 262 + Math.sin(k * .8 - t * 4) * 3 + k * .6); c.closePath(); c.fillStyle = '#e0e0ea'; c.fill(); c.strokeStyle = P.gold; c.lineWidth = 2; c.stroke(); kreis(c, fx + 38, 236, 11, P.gold);
        schein(c, 600, 300, 380, '#ffd9a0', .1);
    });
}

// ---------- 3. Briefe an Voltaire ----------
function szeneVoltaire(c, t) {
    szene(c, (c) => {
        c.drawImage(ebene('ekaterina-salon', (e) => {
            e.fillStyle = verlauf(e, 0, 0, 0, 470, [[0, '#f9eee2'], [1, '#f1d9cf']]); e.fillRect(0, 0, B, 470);
            e.fillStyle = verlauf(e, 0, 0, 0, 110, [[0, '#e8c9a0'], [1, 'rgba(232,201,160,0)']]); e.fillRect(0, 0, B, 110);
            // Wandfelder mit Goldleisten
            for (let i = 0; i < 4; i++) { const x = 60 + i * 250; e.beginPath(); e.roundRect(x, 120, 200, 310, 18); e.fillStyle = i % 2 ? 'rgba(188,223,205,.55)' : 'rgba(248,218,223,.7)'; e.fill(); e.lineWidth = 5; e.strokeStyle = P.goldD; e.stroke(); e.lineWidth = 2; e.strokeStyle = P.goldL; e.stroke(); }
            // Spiegel
            e.beginPath(); e.ellipse(160, 240, 70, 100, 0, 0, 6.3); e.fillStyle = verlauf(e, 100, 140, 220, 340, [[0, '#e8f2f8'], [.5, '#c8dcea'], [1, '#e8f2f8']]); e.fill(); e.lineWidth = 12; e.strokeStyle = P.goldD; e.stroke(); e.lineWidth = 7; e.strokeStyle = P.gold; e.stroke(); e.lineWidth = 2; e.strokeStyle = P.goldL; e.stroke();
            e.strokeStyle = 'rgba(255,255,255,.7)'; e.lineWidth = 6; e.beginPath(); e.moveTo(120, 180); e.lineTo(150, 150); e.stroke();
            // Gemälde der Sammlung (pastellige Landschaften)
            [[600, 150, 100, 120, '#bfd8ee', '#9fc8a0'], [640, 300, 90, 70, '#d8e8c8', '#9ab8d8']].forEach(([x, y, w, h, a, b]) => {
                e.fillStyle = a; e.fillRect(x, y, w, h * .6); e.fillStyle = b; e.fillRect(x, y + h * .6, w, h * .4); e.fillStyle = '#fff8e0'; e.beginPath(); e.arc(x + w * .7, y + h * .2, h * .12, 0, 6.3); e.fill();
                e.lineWidth = 7; e.strokeStyle = P.goldD; e.strokeRect(x - 4, y - 4, w + 8, h + 8); e.lineWidth = 3; e.strokeStyle = P.gold; e.strokeRect(x - 4, y - 4, w + 8, h + 8);
            });
            // Parkett
            e.fillStyle = '#e8cfa0'; e.fillRect(0, 470, B, 120); e.strokeStyle = 'rgba(122,90,60,.35)'; e.lineWidth = 1.4; e.beginPath(); for (let k = -10; k < 12; k++) { e.moveTo(512 + k * 60, 470); e.lineTo(512 + k * 160, 576); } for (let y = 480; y < 576; y += 22) { e.moveTo(0, y); e.lineTo(B, y); } e.stroke();
            e.fillStyle = verlauf(e, 0, 470, 0, 490, [[0, 'rgba(90,50,60,.25)'], [1, 'rgba(90,50,60,0)']]); e.fillRect(0, 470, B, 20);
            // Fenster rechts mit Vorhängen
            e.beginPath(); e.roundRect(820, 80, 170, 380, [85, 85, 0, 0]); e.fillStyle = verlauf(e, 0, 80, 0, 460, [[0, '#9cc9ee'], [1, '#fdeed8']]); e.fill(); e.lineWidth = 8; e.strokeStyle = P.gold; e.stroke();
            e.strokeStyle = P.goldD; e.lineWidth = 4; e.beginPath(); e.moveTo(905, 80); e.lineTo(905, 460); e.moveTo(820, 240); e.lineTo(990, 240); e.stroke();
        }), 0, 0);
        // Fenster: Wolken, Brise
        c.save(); c.beginPath(); c.roundRect(822, 82, 166, 376, [83, 83, 0, 0]); c.clip(); wolke(c, 900 - (t * 6) % 200 + 100, 190, .6); c.restore();
        c.beginPath(); c.moveTo(808, 70); c.bezierCurveTo(850 + Math.sin(t) * 4, 200, 830, 330, 850 + Math.sin(t) * 5, 470); c.lineTo(800, 470); c.lineTo(790, 70); c.closePath(); c.fillStyle = P.rose; c.fill(); c.strokeStyle = P.goldD; c.lineWidth = 2; c.stroke();
        c.beginPath(); c.moveTo(1000, 70); c.bezierCurveTo(960 - Math.sin(t) * 4, 200, 980, 330, 965 - Math.sin(t) * 5, 470); c.lineTo(1010, 470); c.lineTo(1020, 70); c.closePath(); c.fillStyle = P.rose; c.fill(); c.stroke();
        // Kronleuchter
        linie(c, [[512, 24], [512, 96]], P.goldD, 3); c.beginPath(); c.ellipse(512, 104, 70, 12, 0, 0, 6.3); c.strokeStyle = P.gold; c.lineWidth = 6; c.stroke();
        for (let i = 0; i < 6; i++) { const x = 512 - 55 + i * 22; c.fillStyle = P.creme; c.fillRect(x - 2, 82, 4, 16); const f = 1 + .15 * Math.sin(t * 9 + i * 2); c.beginPath(); c.moveTo(x - 3, 82); c.quadraticCurveTo(x - 4, 72, x, 62 / f * f - 0); c.quadraticCurveTo(x + 4, 72, x + 3, 82); c.fillStyle = '#ffe6a0'; c.fill(); }
        schein(c, 512, 80, 220, '#ffe2a0', .35);
        // Voltaire-Büste auf Sockel
        c.save(); c.translate(700, 470); sock(c, 0, 0, 52, 8, .3); c.fillStyle = verlauf(c, -30, 0, 30, 0, [[0, '#e0d4d4'], [.5, '#f8f2f0'], [1, '#d0c4c8']]); c.fillRect(-26, -120, 52, 120); c.fillRect(-34, -130, 68, 12); c.strokeStyle = P.goldD; c.lineWidth = 2; c.strokeRect(-34, -130, 68, 12);
        c.beginPath(); c.moveTo(-32, -130); c.quadraticCurveTo(-34, -168, -20, -180); c.lineTo(20, -180); c.quadraticCurveTo(34, -168, 32, -130); c.closePath(); c.fillStyle = '#f4eeec'; c.fill();
        puff(c, 0, -228, 44, '#ffffff', 1); c.beginPath(); c.ellipse(0, -214, 24, 32, 0, 0, 6.3); c.fillStyle = '#f2ecea'; c.fill(); [-1, 1].forEach(sd => { c.beginPath(); c.ellipse(sd * 27, -196, 9, 14, 0, 0, 6.3); c.fillStyle = '#ece4e4'; c.fill(); });
        c.strokeStyle = '#a89898'; c.lineWidth = 1.8; c.beginPath(); c.moveTo(-9, -204); c.quadraticCurveTo(0, -198, 11, -207); c.moveTo(-12, -224); c.lineTo(-4, -226); c.moveTo(6, -226); c.lineTo(14, -224); c.stroke(); c.beginPath(); c.moveTo(0, -222); c.lineTo(-2, -213); c.lineTo(3, -213); c.stroke(); c.restore();
        // Stehpult und Katharina
        c.save(); sock(c, 500, 476, 120, 10, .3); c.fillStyle = '#c8905a'; c.beginPath(); c.moveTo(430, 300); c.lineTo(590, 286); c.lineTo(590, 304); c.lineTo(430, 318); c.closePath(); c.fill(); c.strokeStyle = P.goldD; c.lineWidth = 3; c.stroke();
        c.fillStyle = '#b98050'; c.fillRect(440, 318, 10, 154); c.fillRect(572, 304, 10, 168); c.fillRect(440, 400, 142, 8);
        c.fillStyle = '#fffaf0'; c.beginPath(); c.moveTo(470, 301); c.lineTo(560, 292); c.lineTo(565, 298); c.lineTo(476, 307); c.closePath(); c.fill(); c.restore();
        const wr = Math.sin(t * 5) * .012;
        dame(c, 350, 476, 300, { oben: '#9fc4e8', rock: '#fbe4ea', t, breite: .36, arme: 'vor', figur: { armV: [.30 + wr, -.585], haar: '#b8a090', hand: (g) => { g.save(); g.rotate(.5); linie(g, [[0, 0], [.06, -.2]], '#f6f0e6', .012); linie(g, [[0, 0], [.012, .02]], P.tinte, .006); g.restore(); } } });
        // Briefe fliegen zum Fenster hinaus
        for (let i = 0; i < 5; i++) {
            const f = ((t * .17 + i * .21) % 1), x = lerp(540, 900, f), y = lerp(290, 190, f) - Math.sin(f * 3.14) * 90 + Math.sin(t * 3 + i) * 5, w = 38 * (1 - f * .4);
            c.save(); c.translate(x, y); c.rotate(Math.sin(t * 2 + i) * .4 + f * .7); c.globalAlpha = 1 - weich(.8, 1, f); c.fillStyle = '#fffaf0'; c.fillRect(-w / 2, -w * .35, w, w * .7); c.strokeStyle = '#b8a888'; c.lineWidth = 1; c.strokeRect(-w / 2, -w * .35, w, w * .7); c.beginPath(); c.moveTo(-w / 2, -w * .35); c.lineTo(0, 0); c.lineTo(w / 2, -w * .35); c.stroke(); kreis(c, 0, 0, 3, P.rot); c.restore();
        }
        puff(c, 520, 280, 90, '#fff0c8', .25 + .05 * Math.sin(t * 3));
    });
}

// ---------- 4. Siedler an der Wolga, 1763 ----------
function planwagen(c, x, y, t, f = '#f4ead2') {
    c.save(); c.translate(x, y); sock(c, 0, 2, 100, 9, .3);
    [[-52, 34], [52, 28]].forEach(([wx, r]) => {
        c.save(); c.translate(wx, -r); c.beginPath(); c.arc(0, 0, r, 0, 6.3); c.strokeStyle = '#6a4a2a'; c.lineWidth = 5; c.stroke(); c.rotate(t * 1.6 * (30 / r)); c.lineWidth = 2.4; c.beginPath(); for (let k = 0; k < 10; k++) { c.moveTo(0, 0); c.lineTo(Math.cos(k * .628) * r, Math.sin(k * .628) * r); } c.stroke(); c.restore();
    });
    c.fillStyle = '#8a5a3a'; c.beginPath(); c.moveTo(-92, -62); c.lineTo(88, -62); c.lineTo(96, -86); c.lineTo(-100, -86); c.closePath(); c.fill(); c.strokeStyle = '#5a3a24'; c.lineWidth = 2; c.stroke();
    c.beginPath(); c.moveTo(-96, -86); c.bezierCurveTo(-110, -140, -50, -178, 0, -178); c.bezierCurveTo(60, -178, 110, -140, 94, -86); c.closePath(); c.fillStyle = verlauf(c, -100, 0, 100, 0, [[0, '#e8dcc0'], [.5, f], [1, '#d6c8b0']]); c.fill(); c.strokeStyle = '#8a7a5a'; c.lineWidth = 2; c.stroke();
    c.beginPath(); for (let k = -3; k <= 3; k++) { c.moveTo(k * 28, -86); c.quadraticCurveTo(k * 30, -140, k * 14, -176); } c.strokeStyle = 'rgba(138,122,90,.6)'; c.lineWidth = 1.4; c.stroke();
    c.beginPath(); c.ellipse(-96, -132, 18, 40, -.1, 0, 6.3); c.fillStyle = '#4a3a30'; c.fill();
    c.fillStyle = '#d87a8a'; c.fillRect(-50, -122, 14, 10); c.fillStyle = '#9fc4a8'; c.fillRect(-30, -128, 12, 14);
    c.restore();
}
function szeneKolonisty(c, t) {
    szene(c, (c) => {
        himmel(c, [[0, '#8fc4ea'], [.6, '#cfe6f2'], [1, '#fdf0d4']], 330);
        puff(c, 800, 150, 200, '#fff4c8', .9); kreis(c, 800, 150, 28, '#fffbe8');
        wolke(c, 220 - (t * 3) % 40, 110, 1.4); wolke(c, 560 + (t * 2) % 30, 70, 1.0, '#fffaf4', '#f2cbd8');
        c.fillStyle = verlauf(c, 0, 250, 0, 330, [[0, '#c3e0c8'], [1, '#a9d4b0']]); c.beginPath(); c.moveTo(-10, 330); for (let x = -10; x <= B + 10; x += 16) c.lineTo(x, 296 - 22 * Math.sin(x / 120) - 9 * Math.sin(x / 41)); c.lineTo(B + 10, 330); c.closePath(); c.fill();
        c.fillStyle = '#fbf0f0'; c.fillRect(268, 262, 20, 40); vieleck(c, [[264, 262], [278, 216], [292, 262]], '#6a7aa8'); kreis(c, 278, 210, 3, P.gold);
        // Wolga
        c.fillStyle = verlauf(c, 0, 318, 0, 400, [[0, '#a8d2ea'], [1, '#6fa8cc']]); c.fillRect(0, 318, B, 82);
        const z = zufall(5); c.fillStyle = 'rgba(255,255,255,.55)'; for (let i = 0; i < 40; i++) { const f = z(), y = 322 + f * 70, w = 10 + f * 50, x = ((z(0, B + 100) + t * (5 + f * 14)) % (B + 100)) - 50; c.fillRect(x, y, w, 1.6 + f * 1.2); }
        // Lastkahn mit Segel
        const bx = 610 + Math.sin(t * .2) * 10; c.save(); c.translate(bx, 366 + Math.sin(t * 1.3) * 1.2); sock(c, 0, 6, 60, 5, .25);
        c.beginPath(); c.moveTo(-70, -10); c.quadraticCurveTo(-60, 10, 0, 10); c.quadraticCurveTo(66, 10, 80, -16); c.lineTo(-70, -10); c.fillStyle = '#9a6a42'; c.fill(); linie(c, [[0, -8], [0, -92]], '#6a4a2a', 3);
        c.beginPath(); c.moveTo(0, -90); c.quadraticCurveTo(44, -60, 34, -22); c.lineTo(0, -20); c.closePath(); c.fillStyle = '#fbf3e4'; c.fill(); c.strokeStyle = '#c8b898'; c.lineWidth = 1; c.stroke(); c.restore();
        boden(c, 400, '#bfe3a8', '#82bd88');
        const zf = zufall(9); for (let i = 0; i < 90; i++) { const x = zf(0, B), y = zf(404, 576); c.fillStyle = ['#f8d0dc', '#fff4b0', '#ffffff', '#d4c4f0'][i % 4]; c.beginPath(); c.arc(x, y, 1.8 + (y - 404) / 80, 0, 6.3); c.fill(); }
        // Weg
        c.beginPath(); c.moveTo(-10, 478); c.quadraticCurveTo(300, 462, 560, 474); c.quadraticCurveTo(800, 484, 1040, 470); c.lineTo(1040, 520); c.quadraticCurveTo(800, 536, 560, 526); c.quadraticCurveTo(300, 514, -10, 530); c.closePath(); c.fillStyle = 'rgba(224,200,150,.8)'; c.fill();
        // Wagen und Pferde
        const wx = 300 + t * 9; [[wx, 0], [wx + 250, 1.2]].forEach(([x, ph], i) => { planwagen(c, x, 494 + i * 4, t + ph); sock(c, x + 150, 498 + i * 4, 40, 6, .3); pferd(c, x + 150, 494 + i * 4, 84, { farbe: i ? '#b88a5a' : '#8a6a50', lauf: t * 3.6 + ph, blick: 1 }); linie(c, [[x + 96, 436 + i * 4], [x + 132, 424 + i * 4]], '#6a4a2a', 1.6); });
        // Siedlerfamilie geht mit
        const fam = [[wx - 130, 220, '#9fc4a8', true], [wx - 200, 130, '#d89aa8', true], [wx - 80, 190, '#6a7aa8', false], [wx + 170, 200, '#c8a888', false], [wx + 400, 210, '#a8b8d8', true]];
        fam.forEach(([x, h, f, fr], i) => {
            const g = t * 2.6 + i;
            if (fr) dame(c, x, 536 - Math.abs(Math.sin(g)) * 2, h, { oben: f, rock: ['#f6e8d8', '#e8f0e0'][i % 2], t, breite: .3, arme: 'unten', figur: { kopf: 'tuch', kopfFarbe: '#fbf4ea', haar: '#a07a58', gang: g } });
            else herr(c, x, 536 - Math.abs(Math.sin(g)) * 2, h, { farbe: f, kopf: 'barett', kopfFarbe: '#4a3a3a', arme: 'unten', gang: g, haar: '#8a6a4a' });
        });
        // Beamter mit Manifest
        herr(c, 100, 540, 270, { gewand: 'uniform', farbe: '#4a7a5a', farbe2: '#f1e6d0', kopf: 'dreispitz', kopfFarbe: '#2a2630', arme: 'zeigt', blick: 1, hand: (g) => { g.save(); g.rotate(-.5); g.fillStyle = '#fffaf0'; g.fillRect(-.03, -.12, .06, .2); g.strokeStyle = '#c8b898'; g.lineWidth = .004; g.strokeRect(-.03, -.12, .06, .2); g.fillStyle = P.rot; g.beginPath(); g.arc(0, .06, .016, 0, 6.3); g.fill(); g.restore(); } });
        // Hausgerüst im Bau
        const jx = 840; c.strokeStyle = '#a8784a'; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.moveTo(jx, 530); c.lineTo(jx, 384); c.moveTo(jx + 140, 530); c.lineTo(jx + 140, 384); c.moveTo(jx - 6, 392); c.lineTo(jx + 146, 392); c.moveTo(jx, 440); c.lineTo(jx + 140, 440); c.moveTo(jx - 10, 392); c.lineTo(jx + 70, 332); c.lineTo(jx + 150, 392); c.stroke();
        c.lineWidth = 3; c.strokeStyle = '#7a5030'; c.beginPath(); c.moveTo(jx, 440); c.lineTo(jx + 70, 392); c.lineTo(jx + 140, 440); c.stroke();
        const hs = Math.max(0, Math.sin(t * 6)), hr = lerp(1.2, -.6, hs);
        herr(c, jx + 70, 540, 220, { farbe: '#d8c8a8', kopf: 'barett', kopfFarbe: '#6a4a3a', arme: 'vor', blick: -1, armV: [.3, lerp(-.5, -.95, hs)], gewand: 'hemd', hand: (g) => { g.save(); g.rotate(hr); linie(g, [[0, .02], [0, -.18]], '#6a4a2a', .022); g.fillStyle = '#4a4a50'; g.fillRect(-.05, -.2, .1, .045); g.restore(); } });
    });
}

// ---------- 5. Der Pugatschow-Aufstand, 1773 ----------
function gutshaus(c, x, y, s, t) {
    c.save(); c.translate(x, y); c.scale(s, s);
    c.fillStyle = verlauf(c, -150, 0, 150, 0, [[0, '#e6d49a'], [.6, '#f4e6b6'], [1, '#c6aa78']]); c.fillRect(-150, -110, 300, 110);
    vieleck(c, [[-160, -108], [0, -170], [160, -108]], '#c8706a'); vieleck(c, [[-52, -110], [0, -150], [52, -110]], '#f4e6b6');
    c.fillStyle = '#f6efe0'; [-40, -14, 14, 40].forEach(dx => c.fillRect(dx - 5, -108, 10, 108));
    [-120, -90, 90, 120].forEach(dx => { c.fillStyle = '#ff9a3a'; c.fillRect(dx - 10, -80, 20, 30); c.strokeStyle = '#8a6a4a'; c.lineWidth = 2; c.strokeRect(dx - 10, -80, 20, 30); });
    c.restore();
    [[-120, -40], [-90, -34], [90, -36], [120, -42], [-60, -118], [60, -112], [0, -150]].forEach(([dx, dy], i) => feuer(c, x + dx * s, y + dy * s - 60 * s * (i > 3 ? 0 : .0), 54 * s * (1 + .25 * Math.sin(i)), t + i * .3, i + 1));
}
function szenePugachev(c, t) {
    szene(c, (c) => {
        himmel(c, [[0, '#2e2250'], [.4, '#7a3a68'], [.7, '#e06a48'], [1, '#ffb868']], 400);
        puff(c, 300, 330, 380, '#ff9a3a', .75);
        [[120, 80, 1.6], [520, 60, 1.9], [860, 110, 1.5]].forEach(([x, y, s], i) => { c.save(); c.translate(((t * 4 * (i + 1) * .4) % 80), 0); wolke(c, x, y, s, '#8a5a7a', '#3a2848'); c.restore(); });
        c.fillStyle = '#4a2a4a'; c.beginPath(); c.moveTo(-10, 400); for (let x = -10; x <= B + 10; x += 16) c.lineTo(x, 368 - 20 * Math.sin(x / 170 + 1) - 8 * Math.sin(x / 50)); c.lineTo(B + 10, 400); c.closePath(); c.fill();
        boden(c, 396, '#4a2e48', '#1e1428');
        c.fillStyle = verlauf(c, 0, 396, 0, 470, [[0, 'rgba(255,140,60,.5)'], [1, 'rgba(255,140,60,0)']]); c.fillRect(0, 396, B, 74);
        gutshaus(c, 300, 392, 1.05, t);
        for (let i = 0; i < 3; i++) { const f = (t * .18 + i * .33) % 1; c.save(); c.globalAlpha = .6 * Math.sin(Math.PI * f); c.fillStyle = '#2a1a2e'; for (let k = 0; k < 6; k++) { c.beginPath(); c.arc(240 + i * 60 + f * 130 + Math.sin(k + f * 4) * 12, 290 - f * 230 - k * 6, 20 + f * 40 + k * 3, 0, 6.3); c.fill(); } c.restore(); }
        // Funken
        c.fillStyle = '#ffd27a'; const zf = zufall(7); for (let i = 0; i < 24; i++) { const f = (t * .3 + zf()) % 1; c.globalAlpha = 1 - f; c.fillRect(220 + zf(0, 180) + Math.sin(f * 6 + i) * 10, 330 - f * 220, 2, 2); } c.globalAlpha = 1;
        // Reiter und Fußvolk als Gegenlicht-Silhouetten
        const SI = '#241628', RIM = '#ff9a4a';
        const reiterS = (x, y, h, ph, flag, red) => {
            [[-2, -2, RIM]].forEach(([dx, dy, f]) => reiter(c, x + dx, y + dy, h, { silhouette: f, lauf: t * 4.4 + ph }, { silhouette: f }));
            reiter(c, x, y, h, { silhouette: SI, lauf: t * 4.4 + ph }, { silhouette: SI, arme: 'hoch' });
            if (flag) { const fx = x + h * .25, fy = y - h * 2.2; linie(c, [[fx, y - h * 1.1], [fx, fy]], SI, 3); c.beginPath(); for (let k = 0; k <= 8; k++) c.lineTo(fx + k * 9, fy + Math.sin(k * .8 - t * 6) * 4 + k * .5); for (let k = 8; k >= 0; k--) c.lineTo(fx + k * 9, fy + 40 + Math.sin(k * .8 - t * 6) * 4 + k * .5); c.closePath(); c.fillStyle = red ? '#9a1e1e' : SI; c.fill(); }
        };
        reiterS(780 + Math.sin(t) * 6, 520, 176, 0, true, true); reiterS(960, 500, 150, 1.7, true, false); reiterS(610, 506, 150, 3.1, false);
        for (let i = 0; i < 5; i++) {
            const x = 470 + i * 52 + (i % 2) * 8, h = 150 + (i % 3) * 12, y = 540 - (i % 2) * 8, fr = t * 3.6 + i;
            figur(c, x - 1.5, y - Math.abs(Math.sin(fr)) * 3 - 1.5, h, { silhouette: RIM, gewand: 'hemd', arme: 'hoch', gang: fr, blick: 1 });
            figur(c, x, y - Math.abs(Math.sin(fr)) * 3, h, { silhouette: SI, gewand: 'hemd', arme: 'hoch', gang: fr, blick: 1, hand: (g) => { linie(g, [[0, .04], [0, -.5]], SI, .018); [-.035, 0, .035].forEach(d => linie(g, [[d, -.5], [d, -.58]], SI, .012)); } });
        }
        // am Ende: kaltes Licht, die Glut erlischt
        const k = weich(11, 17, t); if (k > 0) { c.fillStyle = `rgba(96,112,150,${.5 * k})`; c.fillRect(0, 0, B, H); }
    });
}

// ---------- 6. Das Reich wächst, 1783 ----------
function szeneRossiya(c, t) {
    const A = { w: 4, o: 74, n: 59.5, s: 37.5 }, ort = kartenOrt(A);
    szene(c, (c) => {
        c.drawImage(ebene('ekaterina-karte', (e) => {
            karte(e, { ...A, land: '#f5e8c8', meer: '#bddbee', rand: '#a9845a', fluss: '#a9d0e6', strich: 1.6 });
            e.fillStyle = 'rgba(244,226,190,.25)'; e.fillRect(0, 0, B, H);
            const poly = (pts, f, rand, dash) => { e.beginPath(); pts.map(([a, b]) => ort(a, b)).forEach(([x, y], i) => i ? e.lineTo(x, y) : e.moveTo(x, y)); e.closePath(); e.fillStyle = f; e.fill(); e.strokeStyle = rand; e.lineWidth = 2; if (dash) e.setLineDash([8, 5]); e.stroke(); e.setLineDash([]); };
            poly([[28.5, 60.2], [32, 57], [32, 55], [31, 52], [34, 50.5], [37, 48.5], [38, 47.2], [40, 46.6], [47, 46], [50, 45], [74, 45], [74, 62], [28.5, 62]], 'rgba(240,184,196,.38)', '#b86a7a', true);
            poly([[20, 38], [22, 41], [26, 41.6], [29, 41.2], [36, 41.8], [42, 41.4], [46, 40], [46, 37.5], [20, 37.5]], 'rgba(188,223,205,.5)', '#6a9a82', true);
            poly([[14, 54], [18.5, 54.8], [21, 55.3], [21, 56], [24, 57], [28, 56.2], [31, 55], [32, 52], [31, 50.6], [29, 50], [26.5, 49.6], [24.5, 50.4], [22.5, 49], [19, 49.4], [16, 50.2], [14.5, 51.5], [14.3, 53]], 'rgba(203,191,228,.55)', '#8a7aa8', true);
            e.fillStyle = '#6a4a3a'; e.textAlign = 'center'; e.font = 'italic 800 26px "PT Serif"'; let [x, y] = ort(55, 56); e.fillText('Россия', x, y);
            e.font = 'italic 700 18px "PT Serif"'; e.fillStyle = '#5a8a72'; [x, y] = ort(33, 39.3); e.fillText('Османская империя', x, y);
            e.fillStyle = '#7a6a9a'; [x, y] = ort(17, 52.6); e.fillText('Польша', x, y);
            e.font = 'italic 600 16px "PT Serif"'; e.fillStyle = '#5a7aa0'; [x, y] = ort(33, 43.4); e.fillText('Чёрное море', x, y); [x, y] = ort(20.5, 59); e.fillText('Балтийское море', x, y);
        }), 0, 0);
        const krim = [[32.5, 45.4], [33.6, 46.0], [34.8, 45.9], [35.0, 45.4], [36.6, 45.4], [36.6, 45.0], [35.4, 44.8], [34.5, 44.6], [33.5, 44.4], [32.6, 45.2]].map(([a, b]) => ort(a, b));
        const ostpolen = [[21.0, 56.0], [24, 57], [28, 56.2], [31, 55], [32, 52], [31, 50.6], [29, 50], [26.5, 49.6], [24.5, 50.4], [23.5, 51.5], [23.5, 53], [21.5, 54.5]].map(([a, b]) => ort(a, b));
        const glow = (poly, f, lbl, lx, ly) => {
            if (f <= 0) return; c.save(); c.globalAlpha = f; c.beginPath(); poly.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.closePath();
            c.fillStyle = 'rgba(232,186,80,' + (.55 + .12 * Math.sin(t * 3)) + ')'; c.fill(); c.strokeStyle = P.goldD; c.lineWidth = 3; c.stroke();
            let cx = 0, cy = 0; poly.forEach(([x, y]) => { cx += x; cy += y; }); schein(c, cx / poly.length, cy / poly.length, 80, '#ffe08a', .55 * f);
            c.fillStyle = '#4a3418'; c.font = '800 26px "PT Serif"'; c.textAlign = 'center'; c.lineWidth = 5; c.strokeStyle = 'rgba(255,248,226,.92)'; c.strokeText(lbl, lx, ly); c.fillText(lbl, lx, ly); c.restore();
        };
        glow(krim, weich(1, 3, t), 'Крым 1783', ort(34, 47.6)[0] + 20, ort(34, 47.6)[1] - 6);
        glow(ostpolen, weich(5, 7.5, t), 'Польша 1772–1795', ort(38, 54.6)[0], ort(38, 54.6)[1]);
        c.save(); c.strokeStyle = P.goldD; c.lineWidth = 4.5; c.lineCap = 'round'; c.setLineDash([12, 8]); c.lineDashOffset = -t * 20;
        const pf = (p0, p1, f) => { if (f <= 0) return; c.globalAlpha = f; const [x0, y0] = p0, [x1, y1] = p1; c.beginPath(); c.moveTo(x0, y0); c.quadraticCurveTo((x0 + x1) / 2 - 20, (y0 + y1) / 2 - 20, x1, y1); c.stroke(); };
        pf(ort(44, 51), ort(36, 45.8), weich(.5, 2, t)); pf(ort(46, 56.4), ort(32.4, 55), weich(4, 6, t)); c.restore();
        // Medaillon mit Katharina im Profil
        c.save(); c.translate(900, 130); c.beginPath(); c.ellipse(0, 0, 78, 96, 0, 0, 6.3); c.fillStyle = verlauf(c, 0, -96, 0, 96, [[0, '#8fb0d6'], [1, '#d9b8d4']]); c.fill(); c.lineWidth = 11; c.strokeStyle = P.goldD; c.stroke(); c.lineWidth = 6; c.strokeStyle = P.gold; c.stroke(); c.lineWidth = 1.6; c.strokeStyle = P.goldL; c.stroke();
        c.save(); c.beginPath(); c.ellipse(0, 0, 70, 88, 0, 0, 6.3); c.clip();
        c.beginPath(); c.moveTo(-70, 88); c.lineTo(-56, 50); c.quadraticCurveTo(-30, 30, -20, 20); c.lineTo(-18, 6); c.quadraticCurveTo(-28, -10, -12, -34); c.quadraticCurveTo(10, -52, 30, -34); c.lineTo(34, -26); c.lineTo(42, -18); c.lineTo(34, -12); c.lineTo(38, -6); c.lineTo(32, 2); c.lineTo(34, 10); c.lineTo(28, 18); c.quadraticCurveTo(24, 26, 16, 28); c.lineTo(14, 38); c.quadraticCurveTo(22, 52, 46, 60); c.lineTo(70, 88); c.closePath(); c.fillStyle = '#f3d3c0'; c.fill(); c.strokeStyle = '#b88a7a'; c.lineWidth = 1.4; c.stroke();
        puff(c, -12, -44, 46, P.puder, 1); puff(c, -30, -26, 28, P.puder, 1); c.beginPath(); c.ellipse(-8, -40, 30, 20, .1, 0, 6.3); c.fillStyle = P.puder; c.fill(); c.strokeStyle = '#cbb8c8'; c.lineWidth = 1.2; c.stroke();
        c.strokeStyle = P.gold; c.lineWidth = 4; c.beginPath(); c.moveTo(-14, -52); c.quadraticCurveTo(10, -60, 26, -44); c.stroke(); kreis(c, 8, -57, 4, P.rot);
        c.fillStyle = '#fff'; for (let k = 0; k < 8; k++) { const a = k * .3; c.beginPath(); c.arc(-26 + a * 12, 60 + Math.sin(a * 3) * 2, 2.6, 0, 6.3); c.fill(); }
        c.restore(); c.restore();
    });
}

export default {
    id: 'ekaterina',
    plakat: { szene: 'voltaire', t: 4 },
    szenen: { printsessa: szenePrinzessin, perevorot: szenePerevorot, voltaire: szeneVoltaire, kolonisty: szeneKolonisty, pugachev: szenePugachev, rossiya: szeneRossiya },
};
