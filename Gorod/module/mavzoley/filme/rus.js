// Film „Die Kiewer Rus“ (862) – Stil: altrussische Buchmalerei auf Pergament (Zinnober, Gold, Grün), flache Farben mit dunkler Tuschelinie.
import { B, H, himmel, kreis, linie, vieleck, figur, menge, reiter, schiff, birke, isba, fahne, rauch, schein, sonne, pergament, ebene, kamera, karte, kartenOrt,
    zufall, weich, rampe, lerp, klemm, misch, dunkler, heller, mitAlpha, verlauf, schrift } from './pinsel.js';

const ZIN = '#b8321e', GOLD = '#d9a93c', GRUEN = '#4f7a3a', TINTE = '#3a2616', HOLZ = '#9a6a3c';

// ---------- gemeinsame Teile ----------
function papier() { }      // die Pergamentflecken sind im Rahmenbild (buchrahmen) mit enthalten
function buchrahmen(c) {
    c.drawImage(ebene('rus-rahmen', e => {
        { const z = zufall(11); e.fillStyle = 'rgba(236,196,110,.16)'; e.fillRect(0, 0, B, H);
          for (let i = 0; i < 700; i++) { e.globalAlpha = z(0.03, 0.09); kreis(e, z(0, B), z(0, H), z(1, 14), z() < 0.55 ? '#8a6a35' : '#fff6da'); }
          e.globalAlpha = 1; const g = e.createRadialGradient(B / 2, H / 2, H * 0.4, B / 2, H / 2, B * 0.62); g.addColorStop(0, 'rgba(90,60,20,0)'); g.addColorStop(1, 'rgba(90,60,20,.4)'); e.fillStyle = g; e.fillRect(0, 0, B, H); }
        e.fillStyle = ZIN; e.beginPath(); e.rect(0, 0, B, H); e.rect(18, 18, B - 36, H - 36); e.fill('evenodd');
        e.strokeStyle = GOLD; e.lineWidth = 3; e.strokeRect(18, 18, B - 36, H - 36); e.lineWidth = 1.5; e.strokeRect(5, 5, B - 10, H - 10);
        for (let x = 40; x < B - 30; x += 22) [12, H - 12].forEach(y => vieleck(e, [[x, y - 4.5], [x + 4.5, y], [x, y + 4.5], [x - 4.5, y]], GOLD));
        for (let y = 40; y < H - 30; y += 22) [12, B - 12].forEach(x => vieleck(e, [[x, y - 4.5], [x + 4.5, y], [x, y + 4.5], [x - 4.5, y]], GOLD));
        [[12, 12], [B - 12, 12], [12, H - 12], [B - 12, H - 12]].forEach(([x, y]) => { kreis(e, x, y, 11, GOLD); kreis(e, x, y, 6, ZIN); kreis(e, x, y, 2.5, '#f0dca0'); });
    }), 0, 0);
}
// Fluss in Buchmalerei: Wellenbögen in Reihen
function flussL(c, y, t, { oben = '#5c9494', unten = '#2f5f6a', helle = '#d6ebdd' } = {}) {
    c.fillStyle = verlauf(c, 0, y, 0, H, [[0, oben], [1, unten]]); c.fillRect(0, y, B, H - y);
    c.strokeStyle = helle; c.lineCap = 'round';
    for (let r = 0; r < 9; r++) {
        const yy = y + 8 + r * r * 3.1 + r * 5, sz = 12 + r * 5, off = (t * (7 + r * 4) + (r % 2) * sz) % (sz * 2);
        c.globalAlpha = 0.2 + 0.035 * r; c.lineWidth = 1 + r * 0.25; c.beginPath();
        for (let x = -sz * 2; x < B + sz; x += sz * 2) { c.moveTo(x + off, yy); c.quadraticCurveTo(x + off + sz / 2, yy + sz * 0.38, x + off + sz, yy); }
        c.stroke();
    }
    c.globalAlpha = 1;
}
// Hügelband mit Tuschelinie
function huegelL(c, y, hub, saat, farbe, versatz = 0, weite = 1, unten = H) {
    const z = zufall(saat), p1 = z(0, 6), p2 = z(0, 6);
    c.beginPath(); c.moveTo(-10, unten);
    for (let x = -10; x <= B + 10; x += 12) { const u = (x + versatz) / (150 * weite); c.lineTo(x, y - hub * (0.6 * Math.sin(u + p1) + 0.4 * Math.sin(u * 2.1 + p2))); }
    c.lineTo(B + 10, unten); c.closePath(); c.fillStyle = farbe; c.fill(); c.strokeStyle = mitAlpha(TINTE, 0.55); c.lineWidth = 2; c.stroke();
}
function palisade(c, x1, x2, y, h, farbe = HOLZ) {
    for (let x = x1, i = 0; x < x2; x += 9, i++) {
        c.beginPath(); c.moveTo(x, y); c.lineTo(x, y - h - (i % 3) * 2); c.lineTo(x + 4.5, y - h - 10); c.lineTo(x + 9, y - h - (i % 3) * 2); c.lineTo(x + 9, y); c.closePath();
        c.fillStyle = i % 2 ? farbe : dunkler(farbe, 0.15); c.fill(); c.strokeStyle = mitAlpha(TINTE, 0.5); c.lineWidth = 1; c.stroke();
    }
}
function holzturm(c, x, y, b, h) {      // Fußmitte (x, y)
    c.fillStyle = HOLZ; c.fillRect(x - b / 2, y - h, b, h);
    c.strokeStyle = mitAlpha(TINTE, 0.5); c.lineWidth = 1; c.beginPath(); for (let i = 1; i < h / 8; i++) { c.moveTo(x - b / 2, y - i * 8); c.lineTo(x + b / 2, y - i * 8); } c.stroke();
    vieleck(c, [[x - b * 0.62, y - h], [x + b * 0.62, y - h], [x + b * 0.5, y - h - 8], [x - b * 0.5, y - h - 8]], dunkler(HOLZ, 0.2));
    vieleck(c, [[x - b * 0.55, y - h - 8], [x, y - h - b * 0.95], [x + b * 0.55, y - h - 8]], ZIN, mitAlpha(TINTE, 0.6), 1.5);
    c.fillStyle = '#2a1a10'; c.fillRect(x - b * 0.1, y - h * 0.7, b * 0.2, h * 0.22);
    kreis(c, x, y - h - b * 0.95 - 3, 3, GOLD);
}
function halle(c, x, y, b) {            // große Fürstenhalle mit Schnitzdach
    c.fillStyle = dunkler(HOLZ, 0.1); c.fillRect(x - b / 2, y - b * 0.28, b, b * 0.28);
    c.strokeStyle = mitAlpha(TINTE, 0.5); c.lineWidth = 1; c.beginPath(); for (let i = 1; i < 6; i++) { c.moveTo(x - b / 2, y - b * 0.28 + i * b * 0.047); c.lineTo(x + b / 2, y - b * 0.28 + i * b * 0.047); } c.stroke();
    vieleck(c, [[x - b * 0.6, y - b * 0.26], [x - b * 0.1, y - b * 0.62], [x + b * 0.1, y - b * 0.62], [x + b * 0.6, y - b * 0.26]], ZIN, mitAlpha(TINTE, 0.6), 2);
    for (let i = 0; i < 5; i++) linie(c, [[x - b * 0.5 + i * b * 0.125, y - b * 0.3], [x - b * 0.08 + i * b * 0.04, y - b * 0.59]], mitAlpha(GOLD, 0.7), 1.2);
    for (let i = -1; i <= 1; i++) { c.fillStyle = '#2a1a10'; c.beginPath(); c.roundRect(x + i * b * 0.25 - b * 0.03, y - b * 0.18, b * 0.06, b * 0.12, [b * 0.03, b * 0.03, 0, 0]); c.fill(); }
}
function bord(c, x, y, l, t, fn) {      // Figuren im Boot: unterhalb der Reling abgeschnitten, schaukeln mit dem Boot (wie schiff())
    c.save(); c.translate(x, y + Math.sin(t * 1.3 + l) * l * 0.008); c.rotate(Math.sin(t * 0.9 + l) * 0.015);
    const q = (p0, cp, p1, s) => [(1 - s) * (1 - s) * p0[0] + 2 * s * (1 - s) * cp[0] + s * s * p1[0], (1 - s) * (1 - s) * p0[1] + 2 * s * (1 - s) * cp[1] + s * s * p1[1]];
    c.beginPath(); c.moveTo(0.54 * l, -3 * l);
    for (let s = 0; s <= 1.001; s += 0.1) { const p = q([0.54, -0.22], [0.3, -0.06], [0, -0.065], s); c.lineTo(p[0] * l, p[1] * l); }
    for (let s = 0.1; s <= 1.001; s += 0.1) { const p = q([0, -0.065], [-0.3, -0.06], [-0.5, -0.17], s); c.lineTo(p[0] * l, p[1] * l); }
    c.lineTo(-0.5 * l, -3 * l); c.closePath(); c.clip(); fn(c); c.restore();
}
const ladyaOpt = (extra = {}) => ({ art: 'ladya', segel: '#efe2bd', streif: ZIN, rumpf: '#7b4a26', ...extra });
function vogel(c, x, y, s, t, p = 0) { const f = Math.sin(t * 5 + p) * 0.5; c.strokeStyle = TINTE; c.lineWidth = 1.6; c.beginPath(); c.moveTo(x - s, y - s * f); c.quadraticCurveTo(x - s * 0.4, y - s * 0.5, x, y); c.quadraticCurveTo(x + s * 0.4, y - s * 0.5, x + s, y - s * f); c.stroke(); }
function etikett(c, text, x, y, g, farbe = TINTE) {
    c.font = `700 ${g}px "PT Serif"`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
    c.strokeStyle = 'rgba(244,230,190,.92)'; c.lineWidth = g * 0.28; c.strokeText(text, x, y); c.fillStyle = farbe; c.fillText(text, x, y);
}

function landkarte(name, A, tiefe = 2) {      // Land mit Bäumchen und Hügeln, darüber Meere und Flüsse (die Bäumchen im Meer verdeckt das Meer)
    const l = ebene(name + '-land', e => {
        e.scale(tiefe, tiefe); e.fillStyle = '#e6d19c'; e.fillRect(0, 0, B, H); const z = zufall(31);
        for (let i = 0; i < 520; i++) {
            const x = z(0, B), y = z(0, H), g = z(5, 9), w = z() < 0.78;
            if (w) { [0, 1].forEach(k => vieleck(e, [[x - g * 0.55, y - g * 0.2 * k], [x, y - g * (1.5 - 0.4 * k)], [x + g * 0.55, y - g * 0.2 * k]], k ? '#4f7a3a' : '#5f8a44')); e.fillStyle = '#5a3c20'; e.fillRect(x - 0.7, y, 1.4, g * 0.4); }
            else { e.beginPath(); e.arc(x, y, g * 1.3, Math.PI, 0); e.fillStyle = '#c9ae72'; e.fill(); e.strokeStyle = 'rgba(90,60,30,.6)'; e.lineWidth = 1; e.stroke(); }
        }
    }, B * tiefe, H * tiefe);
    const m = ebene(name + '-meer', e => { e.scale(tiefe, tiefe); karte(e, { ...A, land: 'rgba(0,0,0,0)', meer: '#a8c4b2', rand: '#7a5a2e', fluss: '#5f929a', strich: 1.7 });
        e.strokeStyle = 'rgba(70,110,110,.3)'; e.lineWidth = 1; const z = zufall(8); for (let i = 0; i < 400; i++) { const x = z(0, B), y = z(0, H); e.beginPath(); e.moveTo(x, y); e.quadraticCurveTo(x + 5, y - 3, x + 10, y); e.stroke(); } }, B * tiefe, H * tiefe);
    return (c) => { c.fillStyle = '#a8c4b2'; c.fillRect(-B, -H, B * 3, H * 3); c.drawImage(l, 0, 0, B, H); c.drawImage(m, 0, 0, B, H); };
}

// ---------- Szenen ----------
const szenen = {
    reka(c, t) {
        kamera(c, { x: 512, y: 288, zoom: 1.05 + t * 0.003 }, () => {
            c.drawImage(ebene('rus-reka-fern', e => {
                e.translate(100, 0); himmel(e, '#f6e3a6', '#ecc47a', 330); e.fillStyle = '#f6e3a6'; e.fillRect(-100, 0, 100, 330); e.fillStyle = '#ecc47a'; e.fillRect(B, 0, 100, 330);
                sonne(e, 760, 120, 44, '#e5ab3a'); e.strokeStyle = mitAlpha(ZIN, 0.7); e.lineWidth = 3; e.beginPath(); e.arc(760, 120, 56, 0, 7); e.stroke();
                huegelL(e, 290, 50, 3, '#8fae62', 0, 1.5);
                [[600, 275, 46], [655, 270, 54], [708, 276, 44], [820, 262, 40]].forEach(([x, y, b], i) => isba(e, x, y, b, { farbe: HOLZ, dach: i % 2 ? ZIN : '#6a4a2a', licht: GOLD }));
                palisade(e, 570, 740, 282, 14);
            }, B + 200), -100 - t * 0.7, 0);
            rauch(c, 656 - t * 0.7, 236, t, { farbe: '#6a5a46', hoehe: 90, breite: 7, n: 8, alpha: 0.35, wind: 25 });
            c.drawImage(ebene('rus-reka-nah', e => {
                e.translate(100, 0); huegelL(e, 335, 38, 5, GRUEN, 0, 1.1, 345); e.fillStyle = GRUEN; e.fillRect(-100, 335, B + 200, 12);
                birke(e, 70, 340, 250, '#7a9a44', 0, 2); birke(e, 140, 330, 190, '#8fae4a', 0, 5); birke(e, 960, 336, 230, '#7a9a44', 0, 7);
                vieleck(e, [[-100, 330], [210, 330], [150, 360], [-100, 380]], GRUEN, mitAlpha(TINTE, 0.5), 2);
            }, B + 200, 400), -100 - t * 2, 0);
            flussL(c, 345, t);
            schiff(c, 880 - t * 9, 372, 150, t, ladyaOpt({ blick: -1, rumpf: '#6a4327' }));
            schiff(c, 520 + t * 14, 410, 230, t + 2, ladyaOpt());
            schiff(c, 90 + t * 24, 450, 340, t + 5, ladyaOpt({ streif: GOLD }));
            [[300, 160, 0], [340, 140, 1.4], [820, 190, 2.3]].forEach(([x, y, p]) => vogel(c, x + t * 16, y + Math.sin(t + p) * 6, 9, t, p));
        });
        papier(c); buchrahmen(c);
    },

    put(c, t) {
        const A = { w: 5, o: 66, n: 61, s: 39.5 }, ort = kartenOrt(A);
        const malKarte = landkarte('rus-k2', A);
        const P = [[31.3, 58.5], [30.9, 56.3], [32, 54.8], [30.3, 53.9], [30.6, 51.5], [30.5, 50.4], [32.5, 49.2], [35, 48.5], [35.1, 47.8], [33.4, 46.8], [32.3, 46.5], [31.2, 44.2], [29.8, 42.4], [28.97, 41.1]].map(([a, b]) => ort(a, b));
        const len = [0]; for (let i = 1; i < P.length; i++) len.push(len[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
        const ges = len[len.length - 1], s = weich(0.2, 9.5, t) * ges;
        const an = (d) => { let i = 1; while (i < P.length - 1 && len[i] < d) i++; const f = klemm((d - len[i - 1]) / (len[i] - len[i - 1])); return [lerp(P[i - 1][0], P[i][0], f), lerp(P[i - 1][1], P[i][1], f), i]; };
        const kopf = an(s), zoom = 1.9;
        kamera(c, { x: klemm(kopf[0], B / 2 / zoom, B - B / 2 / zoom), y: klemm(kopf[1] + 40, H / 2 / zoom, H - H / 2 / zoom + 130), zoom }, () => {
            malKarte(c);
            c.setLineDash([3, 6]); linie(c, P, mitAlpha(ZIN, 0.45), 2, false); c.setLineDash([]);
            const teil = P.filter((_, i) => len[i] < s); teil.push([kopf[0], kopf[1]]);
            linie(c, teil, ZIN, 3.4); linie(c, teil, GOLD, 1.2);
            [['Новгород', 0, -12], ['Киев', 5, -11], ['Константинополь', 13, 12]].forEach(([n, i, dy]) => {
                const [x, y] = P[i], da = klemm((s - len[i] + 40) / 40);
                kreis(c, x, y, 5.2, TINTE); kreis(c, x, y, 3.8, i === 5 ? GOLD : ZIN); etikett(c, n, x, y + dy, 11, TINTE);
                if (da > 0 && s >= len[i] - 1) { c.globalAlpha = 0.5 * (1 - klemm((s - len[i]) / 90)); kreis(c, x, y, 5 + (s - len[i]) * 0.35, mitAlpha(GOLD, 0.5)); c.globalAlpha = 1; }
            });
            etikett(c, 'Днепр', P[8][0] + 22, P[8][1] - 2, 10, '#2c5560');
            etikett(c, 'Чёрное море', ort(34, 44.2)[0], ort(34, 44.2)[1], 11, '#2c5560');
            schiff(c, kopf[0], kopf[1] + 2, 34, t, ladyaOpt({ blick: P[kopf[2]][0] < P[kopf[2] - 1][0] ? -1 : 1 }));
        });
        // Kompassrose
        c.save(); c.translate(940, 92); c.globalAlpha = 0.9; kreis(c, 0, 0, 30, 'rgba(240,222,170,.8)');
        c.strokeStyle = TINTE; c.lineWidth = 1.5; c.beginPath(); c.arc(0, 0, 28, 0, 7); c.stroke();
        vieleck(c, [[0, -34], [6, 0], [0, 34], [-6, 0]], ZIN, TINTE, 1); vieleck(c, [[-34, 0], [0, -6], [34, 0], [0, 6]], GOLD, TINTE, 1); c.restore();
        papier(c); buchrahmen(c);
    },

    rurik(c, t) {
        const f = weich(0, 10, t);
        kamera(c, { x: 512 + f * 34, y: 300 - f * 14, zoom: 1.04 + f * 0.12 }, () => {
            c.drawImage(ebene('rus-rurik-bg', e => {
                himmel(e, '#f4d98c', '#eab76a', 400); sonne(e, 330, 120, 40, '#d9622a');
                huegelL(e, 300, 40, 8, '#86a65a', 0, 1.6);
                huegelL(e, 345, 30, 4, GRUEN, 40, 1.2, 380);
                palisade(e, 60, 430, 322, 52); holzturm(e, 95, 328, 44, 80); holzturm(e, 395, 328, 44, 80);
                halle(e, 245, 250, 150); isba(e, 140, 262, 50, { farbe: HOLZ, dach: '#6a4a2a', licht: GOLD }); isba(e, 345, 262, 56, { farbe: HOLZ, dach: ZIN, licht: GOLD });
                e.fillStyle = '#21140c'; e.beginPath(); e.roundRect(220, 276, 50, 48, [25, 25, 0, 0]); e.fill();
                vieleck(e, [[0, 350], [520, 330], [560, 372], [0, 400]], GRUEN, mitAlpha(TINTE, 0.5), 2);
            }), 0, 0);
            rauch(c, 140, 232, t, { farbe: '#7a6a56', hoehe: 80, breite: 6, n: 7, alpha: 0.35, wind: 20 });
            flussL(c, 372, t, { oben: '#6aa09c', unten: '#2f5f6a' });
            c.drawImage(ebene('rus-rurik-ufer', e => {
                e.beginPath(); e.moveTo(0, 366); e.quadraticCurveTo(300, 358, 520, 372); e.quadraticCurveTo(560, 400, 470, 424); e.quadraticCurveTo(250, 444, 0, 436); e.closePath();
                e.fillStyle = verlauf(e, 0, 360, 0, 440, [[0, '#7fa04c'], [1, '#5a8040']]); e.fill(); e.strokeStyle = mitAlpha(TINTE, 0.6); e.lineWidth = 2.2; e.stroke();
                e.beginPath(); e.moveTo(10, 436); e.quadraticCurveTo(250, 444, 470, 424); e.lineTo(470, 432); e.quadraticCurveTo(250, 452, 10, 444); e.fillStyle = '#6a4a2a'; e.fill();
            }), 0, 0);
            menge(c, { x1: 50, x2: 450, y: 408, h: 82, n: 8, reihen: 1, saat: 4, t, stil: (i) => ({ farbe: [ZIN, '#6a8a4a', '#c9a24a', '#8a5a3a'][i % 4], farbe2: '#efe2bd', arme: i % 3 === 0 ? 'hoch' : i % 3 === 1 ? 'unten' : 'zeigt', haar: ['#6a4a2a', '#c9a060', '#3a2a1c'][i % 3], bart: i % 2 ? ['#6a4a2a', '#c9a060'][i % 2] : undefined, blick: 1 }), wippen: 0.012 });
            figur(c, 420, 414, 98, { gewand: 'kaftan', farbe: '#7a2a2a', farbe2: GOLD, bart: '#8a6a3a', kopf: 'pelz', arme: 'gefaltet', blick: 1 });
            const bx = 800 - f * 130;
            schiff(c, bx, 452, 400, t, ladyaOpt());
            bord(c, bx, 452, 400, t, (g) => {
                figur(g, 400 * 0.3, -400 * 0.07, 122, { gewand: 'ruestung', farbe: '#7c8a92', farbe2: GOLD, kopf: 'helm', umhang: ZIN, arme: 'zeigt', bart: '#c9a060', blick: -1 });
                [[-0.02, '#a05a2a'], [0.08, '#5a7a8a'], [0.17, '#8a4a30']].forEach(([d, fa], i) => figur(g, 400 * d, -400 * 0.07, 106, { gewand: 'ruestung', farbe: fa, farbe2: GOLD, kopf: 'helm', arme: i === 1 ? 'hoch' : 'unten', bart: '#7a5a3a', blick: -1 }));
            });
        });
        papier(c); buchrahmen(c);
    },

    oleg(c, t) {
        const f = weich(0, 12, t), glut = weich(5, 8, t);
        kamera(c, { x: 500 + f * 40, y: 288 - f * 10, zoom: 1.0 + f * 0.2 }, () => {
            c.drawImage(ebene('rus-oleg-bg', e => {
                himmel(e, '#f3d58c', '#e9b468', 330);
                huegelL(e, 270, 34, 3, '#9ab36a', 0, 1.8, 380);
                e.fillStyle = '#5c9494'; e.fillRect(0, 312, 460, 100);
                e.beginPath(); e.moveTo(-10, 420); e.bezierCurveTo(200, 412, 380, 390, 470, 350); e.bezierCurveTo(520, 318, 540, 285, 590, 262); e.lineTo(1100, 238); e.lineTo(1100, 600); e.lineTo(-10, 600); e.closePath();
                e.fillStyle = verlauf(e, 0, 240, 0, 560, [[0, '#7fa04c'], [1, '#4f7a38']]); e.fill(); e.strokeStyle = mitAlpha(TINTE, 0.6); e.lineWidth = 2.5; e.stroke();
                palisade(e, 590, 1080, 250, 56); holzturm(e, 650, 258, 52, 92); holzturm(e, 920, 244, 52, 88);
                halle(e, 790, 200, 190); isba(e, 1000, 210, 60, { farbe: HOLZ, dach: '#6a4a2a', licht: GOLD }); isba(e, 700, 214, 54, { farbe: HOLZ, dach: ZIN, licht: GOLD });
                e.fillStyle = '#21140c'; e.beginPath(); e.roundRect(728, 218, 44, 40, [22, 22, 0, 0]); e.fill();
                const w = [[-20, 545], [150, 508], [300, 465], [430, 405], [540, 335], [640, 290], [750, 262]];
                for (let i = 0; i < w.length - 1; i++) linie(e, [w[i], w[i + 1]], '#cfae6e', 46 - i * 6);
                linie(e, w, mitAlpha(TINTE, 0.18), 1.5);
            }), 0, 0);
            flussL(c, 330, t, { oben: '#5c9494', unten: '#3a6a74' }); // Fluss nur links sichtbar: Land darüber
            c.drawImage(ebene('rus-oleg-land', e => {
                e.beginPath(); e.moveTo(-10, 420); e.bezierCurveTo(200, 412, 380, 390, 470, 350); e.bezierCurveTo(520, 318, 540, 285, 590, 262); e.lineTo(1100, 238); e.lineTo(1100, 600); e.lineTo(-10, 600); e.closePath();
                e.fillStyle = verlauf(e, 0, 240, 0, 560, [[0, '#7fa04c'], [1, '#4f7a38']]); e.fill(); e.strokeStyle = mitAlpha(TINTE, 0.6); e.lineWidth = 2.5; e.stroke();
                const w = [[-20, 545], [150, 508], [300, 465], [430, 405], [540, 335], [640, 290], [750, 262]];
                for (let i = 0; i < w.length - 1; i++) linie(e, [w[i], w[i + 1]], '#cfae6e', 46 - i * 6);
                const z = zufall(9); for (let i = 0; i < 90; i++) { const x = z(0, B), y = z(300, 580); e.strokeStyle = 'rgba(40,70,30,.5)'; e.lineWidth = 1.3; e.beginPath(); e.moveTo(x, y); e.lineTo(x - 2, y - 7); e.moveTo(x, y); e.lineTo(x + 3, y - 6); e.stroke(); }
            }), 0, 0);
            schiff(c, 130, 372, 170, t, ladyaOpt()); schiff(c, 320 + t * 3, 352, 110, t + 1, ladyaOpt({ streif: GOLD }));
            // Der Zug zieht den Weg hinauf; Oleg an der Spitze
            const w = [[-20, 545], [150, 508], [300, 465], [430, 405], [540, 335], [640, 290], [750, 262]];
            const wg = (u) => { const k = u * (w.length - 1), i = Math.min(w.length - 2, Math.floor(k)), g = k - i; return [lerp(w[i][0], w[i + 1][0], g), lerp(w[i][1], w[i + 1][1], g)]; };
            const lauf = (u, h, mensch, o = {}) => { const [x, y] = wg(u); reiter(c, x, y, h, { lauf: t * 4 + u * 9, ...o }, { gewand: 'ruestung', farbe: '#7c8a92', farbe2: GOLD, kopf: 'helm', arme: 'unten', bart: '#7a5a3a', ...mensch }); };
            const ox = 0.42 + f * 0.2, tr = [[ox - 0.34, 78, '#6a4a30'], [ox - 0.24, 70, '#8a6a40'], [ox - 0.14, 62, '#5a3a24']];
            tr.forEach(([u, h, fa], i) => {
                const [x, y] = wg(u);
                linie(c, [[x + 6, y - h * 0.9], [x + 6, y - h * 3.1]], '#5a4632', 3); fahne(c, x + 6, y - h * 3.1, h * 0.7, h * 0.46, t + i, [i % 2 ? GOLD : ZIN], { mast: 0 });
                lauf(u, h, {}, { farbe: fa });
            });
            lauf(ox, 62, { umhang: ZIN, arme: 'zeigt', bart: '#c9a060' }, { farbe: '#efe9dc' });
            c.globalAlpha = glut; schein(c, 800, 190, 330, '#ffd27a', 0.55); c.globalAlpha = 1;
            fahne(c, 922, 136, 54, 34, t, [ZIN, GOLD], { mast: 56 });
            [[650, 160], [800, 120], [980, 150]].forEach(([x, y], i) => rauch(c, x, y, t + i, { farbe: '#7a6a56', hoehe: 70, breite: 5, n: 6, alpha: 0.3, wind: 16, saat: i + 3 }));
        });
        papier(c); buchrahmen(c);
    },

    torg(c, t) {
        const f = weich(0, 12, t);
        const pelz = (x, y, l, fa, sw) => {
            c.beginPath(); c.moveTo(x - 9, y); c.quadraticCurveTo(x - 24 + sw * 0.5, y + l * 0.3, x - 25 + sw, y + l * 0.66); c.lineTo(x - 30 + sw, y + l * 0.9); c.lineTo(x - 17 + sw, y + l * 0.8);
            c.lineTo(x - 7 + sw, y + l * 0.72); c.lineTo(x - 3 + sw, y + l * 1.02); c.lineTo(x + 5 + sw, y + l * 0.72); c.lineTo(x + 15 + sw, y + l * 0.8); c.lineTo(x + 29 + sw, y + l * 0.9); c.lineTo(x + 24 + sw, y + l * 0.66);
            c.quadraticCurveTo(x + 22 + sw * 0.5, y + l * 0.3, x + 9, y); c.closePath(); c.fillStyle = fa; c.fill(); c.strokeStyle = mitAlpha(TINTE, 0.7); c.lineWidth = 1.4; c.stroke();
            c.fillStyle = heller(fa, 0.18); c.beginPath(); c.ellipse(x + sw * 0.4, y + l * 0.4, 5, l * 0.3, 0, 0, 7); c.fill();
        };
        const krug = (x, y, g, fa) => {
            c.beginPath(); c.moveTo(x - g * 0.22, y - g); c.bezierCurveTo(x - g * 0.22, y - g * 0.86, x - g * 0.6, y - g * 0.78, x - g * 0.56, y - g * 0.42); c.bezierCurveTo(x - g * 0.52, y - g * 0.1, x - g * 0.3, y, x, y);
            c.bezierCurveTo(x + g * 0.3, y, x + g * 0.52, y - g * 0.1, x + g * 0.56, y - g * 0.42); c.bezierCurveTo(x + g * 0.6, y - g * 0.78, x + g * 0.22, y - g * 0.86, x + g * 0.22, y - g); c.closePath();
            c.fillStyle = verlauf(c, x - g * 0.55, 0, x + g * 0.55, 0, [[0, dunkler(fa, 0.3)], [0.4, heller(fa, 0.15)], [1, dunkler(fa, 0.4)]]); c.fill(); c.strokeStyle = mitAlpha(TINTE, 0.7); c.lineWidth = 1.5; c.stroke();
            kreis(c, x, y - g * 1.0, g * 0.26, '#c28a3e', g * 0.08); linie(c, [[x - g * 0.55, y - g * 0.55], [x + g * 0.55, y - g * 0.55]], GOLD, 2); linie(c, [[x - g * 0.5, y - g * 0.3], [x + g * 0.5, y - g * 0.3]], ZIN, 2);
        };
        const wachs = (x, y, n) => { for (let i = 0; i < n; i++) { const yy = y - i * 13; c.fillStyle = i % 2 ? '#e0b040' : '#d8a634'; c.beginPath(); c.ellipse(x, yy, 46, 12, 0, 0, 7); c.fill(); c.fillRect(x - 46, yy - 13, 92, 13); c.fillStyle = '#f0cc66'; c.beginPath(); c.ellipse(x, yy - 13, 46, 12, 0, 0, 7); c.fill(); c.strokeStyle = mitAlpha(TINTE, 0.5); c.lineWidth = 1.2; c.stroke(); } };
        kamera(c, { x: 512 - f * 10, y: 300, zoom: 1.0 + f * 0.1 }, () => {
            c.drawImage(ebene('rus-torg-bg', e => {
                himmel(e, '#f4dc98', '#ebc27c', 280);
                huegelL(e, 235, 30, 5, '#8fae62', 100, 1.4, 330);
                palisade(e, 600, 1010, 252, 40); holzturm(e, 660, 258, 40, 62); holzturm(e, 950, 252, 40, 58); halle(e, 800, 220, 120);
                e.fillStyle = '#5c9494'; e.fillRect(0, 262, B, 80); e.strokeStyle = mitAlpha('#d6ebdd', 0.5); e.lineWidth = 1.2;
                for (let i = 0; i < 24; i++) { e.beginPath(); e.arc(20 + i * 44, 290 + (i % 3) * 14, 10, 0.2, Math.PI - 0.2); e.stroke(); }
                e.fillStyle = verlauf(e, 0, 335, 0, 580, [[0, '#c9ad76'], [1, '#a98a58']]); e.fillRect(0, 335, B, 250); e.strokeStyle = mitAlpha(TINTE, 0.5); e.lineWidth = 2; e.beginPath(); e.moveTo(0, 335); e.lineTo(B, 335); e.stroke();
                const z = zufall(5); for (let i = 0; i < 160; i++) { e.globalAlpha = 0.25; e.fillStyle = z() < 0.5 ? '#7a5a30' : '#e8d4a0'; e.fillRect(z(0, B), z(340, 580), z(2, 8), 1.5); } e.globalAlpha = 1;
            }), 0, 0);
            schiff(c, 170, 322, 180, t, ladyaOpt({ rumpf: '#6a4327' })); schiff(c, 420, 328, 150, t + 3, ladyaOpt({ blick: -1 }));
            // Pelze an der Stange
            linie(c, [[90, 168], [560, 168]], dunkler(HOLZ, 0.3), 6);
            [140, 195, 250, 305, 360, 415, 470, 525].forEach((x, i) => pelz(x, 170, 84 + (i % 3) * 12, ['#6b4a30', '#a08060', '#3a2c22', '#8a5a34', '#c9b090'][i % 5], Math.sin(t * 1.6 + i) * 3));
            // Händler hinter dem Tisch
            const arm = Math.sin(t * 1.4) * 0.05;
            figur(c, 640, 420, 232, { gewand: 'hemd', farbe: '#a0392a', farbe2: GOLD, bart: '#6a4a2a', haar: '#6a4a2a', kopf: 'pelz', armV: [0.33, -0.66 + arm * 2], armH: [0.2, -0.5], blick: -1, hand: (g) => { g.fillStyle = '#6b4a30'; g.beginPath(); g.ellipse(0.02, 0.02, 0.06, 0.1, 0.3, 0, 7); g.fill(); } });
            // Tisch mit Waren
            c.drawImage(ebene('rus-torg-tisch', e => {
                e.fillStyle = '#9a6a3c'; e.fillRect(100, 398, 840, 18); e.fillStyle = dunkler('#9a6a3c', 0.3); e.fillRect(100, 412, 840, 4);
                e.fillStyle = ZIN; e.fillRect(110, 416, 820, 80); e.strokeStyle = GOLD; e.lineWidth = 3; e.strokeRect(120, 424, 800, 64);
                for (let x = 140; x < 920; x += 36) vieleck(e, [[x, 456 - 10], [x + 8, 456], [x, 456 + 10], [x - 8, 456]], GOLD);
                e.fillStyle = dunkler(HOLZ, 0.15); e.fillRect(84, 100, 14, 400); e.fillRect(942, 100, 14, 400);
                e.beginPath(); e.moveTo(60, 56); e.lineTo(980, 56); e.lineTo(996, 142); for (let x = 996; x > 44; x -= 38) e.quadraticCurveTo(x - 9.5, 170, x - 19, 142); e.closePath(); e.fillStyle = '#f0e4c0'; e.fill(); e.strokeStyle = mitAlpha(TINTE, 0.65); e.lineWidth = 2.5; e.stroke();
                e.save(); e.clip(); for (let x = 44, i = 0; x < 1000; x += 38, i++) if (i % 2 === 0) { e.fillStyle = ZIN; e.fillRect(x, 50, 38, 130); } e.restore();
            }), 0, 0);
            [150, 188].forEach((x, i) => { c.fillStyle = ['#6b4a30', '#8a5a34'][i]; c.beginPath(); c.ellipse(x + 20, 392 - i * 14, 50, 14, 0, 0, 7); c.fill(); c.strokeStyle = mitAlpha(TINTE, 0.6); c.stroke(); });
            krug(350, 398, 78, '#b0763e'); krug(420, 398, 64, '#9a6a38'); krug(486, 398, 74, '#b88046');
            wachs(590, 392, 3);
            // Waage
            linie(c, [[810, 398], [810, 250]], '#5a4632', 6); const wa = Math.sin(t * 1.1) * 0.1 - 0.06;
            c.save(); c.translate(810, 252); c.rotate(wa); linie(c, [[-58, 0], [58, 0]], '#7a5a32', 5); kreis(c, 0, 0, 6, GOLD);
            [[-58, '#e6b84a'], [58, '#d8c07a']].forEach(([x, fa]) => { c.save(); c.translate(x, 0); c.rotate(-wa); linie(c, [[0, 0], [-22, 52]], '#5a4632', 1.4); linie(c, [[0, 0], [22, 52]], '#5a4632', 1.4); c.beginPath(); c.ellipse(0, 54, 26, 7, 0, 0, 7); c.fillStyle = fa; c.fill(); c.strokeStyle = TINTE; c.lineWidth = 1.2; c.stroke(); c.restore(); });
            c.restore();
            // Käufer vorn: Grieche mit Pelz in der Hand
            figur(c, 215, 520, 300, { gewand: 'robe', farbe: '#3f6a8a', farbe2: GOLD, haut: '#d8a680', haar: '#2a1a14', bart: '#2a1a14', bartKurz: true, kopf: 'barett', kopfFarbe: '#e6d6a0', armV: [0.3, -0.78 + Math.sin(t * 1.4) * 0.03], armH: [-0.12, -0.44], blick: 1 });
        });
        papier(c); buchrahmen(c);
    },

    nasledie(c, t) {
        const A = { w: 8, o: 68, n: 63, s: 43 }, ort = kartenOrt(A);
        const malKarte = landkarte('rus-k3', A);
        const k = ort(30.5, 50.4), ziele = [['Беларусь', ort(26.5, 53.6), -0.5], ['Россия', ort(40, 57.5), 0], ['Украина', ort(33.5, 47.6), 0.5]];
        const z = 1.3 - weich(0, 8, t) * 0.25;
        kamera(c, { x: klemm(lerp(k[0], B / 2, 0.35), B / 2 / z, B - B / 2 / z), y: klemm(lerp(k[1], H / 2, 0.35), H / 2 / z, H - H / 2 / z), zoom: z }, () => {
            malKarte(c);
            c.globalAlpha = weich(0.3, 3, t); schein(c, k[0], k[1] - 30, 300, '#f3c451', 0.5); c.globalAlpha = 1;
            ziele.forEach(([n, [x, y], u], i) => {
                const f = weich(1.2 + i * 1.5, 3.2 + i * 1.5, t), ctrl = [lerp(k[0], x, 0.5), Math.min(k[1], y) - 70 - i * 6];
                c.save(); c.beginPath(); c.moveTo(k[0], k[1]); c.quadraticCurveTo(ctrl[0], ctrl[1], x, y); const L = 420; c.setLineDash([L, L]); c.lineDashOffset = L * (1 - f);
                c.strokeStyle = ZIN; c.lineWidth = 4.5; c.lineCap = 'round'; c.stroke(); c.strokeStyle = GOLD; c.lineWidth = 1.6; c.stroke(); c.restore();
                if (f > 0.95) { const a = weich(0, 1, t - (2.9 + i * 1.5)); c.globalAlpha = a; kreis(c, x, y, 7, TINTE); kreis(c, x, y, 5, GOLD); etikett(c, n, x, y - 22, 25, ZIN); c.globalAlpha = 1; }
            });
            kreis(c, k[0], k[1], 9, TINTE); kreis(c, k[0], k[1], 6.5, GOLD); kreis(c, k[0], k[1], 3, ZIN);
            etikett(c, 'Киев', k[0] - 30, k[1] + 6, 20, TINTE);
        });
        papier(c); buchrahmen(c);
    },
};

export default { id: 'rus', plakat: { szene: 'rurik', t: 7 }, szenen };
