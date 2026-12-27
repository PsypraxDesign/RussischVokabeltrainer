// Aufführung „Der Nussknacker“: Weihnachtszimmer, Nacht, Winterwald, Reich der Süßigkeiten. Texte: werkzeuge/bolschoi/film_nuss.py.
import { B, H, verlauf, kreis, vieleck, linie, schein, weich, lerp, zufall } from './pinsel.js';
import { BODEN, buehne, spot, ballerina, prinz, zauberer, glitzer } from './tanz.js';

function baum(c, x, y, h, t, leuchtend = true) {
    c.fillStyle = '#5a3a22'; c.fillRect(x - h * 0.04, y - h * 0.1, h * 0.08, h * 0.1);
    for (let i = 0; i < 4; i++) { const b = h * (0.34 - i * 0.06), yy = y - h * 0.08 - i * h * 0.2; vieleck(c, [[x - b, yy], [x, yy - h * 0.36], [x + b, yy]], i % 2 ? '#2f6a46' : '#27593b'); }
    const z = zufall(4);
    for (let i = 0; i < 46; i++) {
        const u = z(0.05, 0.95), px = x + z(-1, 1) * h * 0.3 * (1 - u), py = y - h * 0.1 - u * h * 0.82;
        const f = ['#e8c34a', '#d0453c', '#4f86c6', '#f2f2f2'][i % 4];
        kreis(c, px, py, h * 0.014, f); if (leuchtend && i % 3 === 0) schein(c, px, py, h * 0.05, f, 0.25 + 0.2 * Math.sin(t * 3 + i));
    }
    vieleck(c, [[x, y - h * 1.08], [x + h * 0.025, y - h * 1.0], [x + h * 0.08, y - h * 0.99], [x + h * 0.035, y - h * 0.95], [x + h * 0.05, y - h * 0.88], [x, y - h * 0.93], [x - h * 0.05, y - h * 0.88], [x - h * 0.035, y - h * 0.95], [x - h * 0.08, y - h * 0.99], [x - h * 0.025, y - h * 1.0]], '#f4d35e');
}
function zimmer(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#5a2a30'], [1, '#8a4a38']]); e.fillRect(0, 0, B, 420);
    for (let x = 100; x < B; x += 64) linie(e, [[x, 0], [x, 400]], 'rgba(255,220,160,.12)', 10);
    const fenster = (x) => { e.fillStyle = '#16244a'; e.fillRect(x, 80, 150, 220); const z = zufall(x); for (let i = 0; i < 40; i++) kreis(e, x + z(4, 146), 84 + z(0, 210), z(1, 2.6), '#fff'); e.strokeStyle = '#e8d5ac'; e.lineWidth = 9; e.strokeRect(x, 80, 150, 220); linie(e, [[x + 75, 80], [x + 75, 300]], '#e8d5ac', 6); linie(e, [[x, 180], [x + 150, 180]], '#e8d5ac', 6); vieleck(e, [[x - 14, 66], [x + 46, 66], [x + 8, 200], [x - 14, 340]], '#9c2f36'); vieleck(e, [[x + 164, 66], [x + 104, 66], [x + 142, 200], [x + 164, 340]], '#9c2f36'); };
    fenster(150); fenster(724);
}
// Nussknacker: rote Uniform, hoher Hut, breiter Mund; (x, y) Füße
function knacker(c, x, y, h, { auf = 0, grad = 0, arm = 0 } = {}) {
    c.save(); c.translate(x, y); c.rotate(grad); c.scale(h, h);
    [-1, 1].forEach(s => { linie(c, [[s * 0.07, -0.36], [s * 0.07, -0.06]], '#22365a', 0.09); linie(c, [[s * 0.07, -0.05], [s * 0.1, -0.01]], '#16121a', 0.08); });
    c.fillStyle = '#b8282e'; c.fillRect(-0.14, -0.66, 0.28, 0.32); c.fillStyle = '#e0b64c'; c.fillRect(-0.14, -0.42, 0.28, 0.04);
    [-0.6, -0.54, -0.48].forEach(yy => kreis(c, 0, yy, 0.018, '#e0b64c'));
    [-1, 1].forEach(s => linie(c, [[s * 0.15, -0.62], [s * (0.2 + arm * 0.12), -0.42 - arm * 0.3]], '#b8282e', 0.07));
    c.fillStyle = '#f0c8a4'; c.fillRect(-0.11, -0.86, 0.22, 0.2);
    [-1, 1].forEach(s => kreis(c, s * 0.045, -0.79, 0.02, '#20160f'));
    c.fillStyle = '#f7f4ee'; c.fillRect(-0.09, -0.73 + auf * 0.02, 0.18, 0.04); c.fillStyle = '#7a1a1e'; c.fillRect(-0.07, -0.735, 0.14, 0.012 + auf * 0.02);
    c.fillStyle = '#16121a'; c.fillRect(-0.13, -1.08, 0.26, 0.22); c.fillStyle = '#e0b64c'; c.fillRect(-0.13, -0.9, 0.26, 0.04); kreis(c, 0, -1.1, 0.04, '#d0453c');
    c.restore();
}
function maus(c, x, y, g, { blick = 1, krone = false, t = 0 } = {}) {
    c.save(); c.translate(x, y - Math.abs(Math.sin(t * 6 + x)) * g * 0.06); c.scale(blick * g, g);
    linie(c, [[-0.3, -0.2], [-0.62, -0.1], [-0.72, -0.34]], '#8d8792', 0.05);
    kreis(c, -0.05, -0.34, 0.3, '#8d8792', 0.34); kreis(c, 0.2, -0.66, 0.2, '#9a949f'); [0.06, 0.3].forEach(dx => { kreis(c, dx, -0.86, 0.1, '#9a949f'); kreis(c, dx, -0.86, 0.06, '#d8a8b0'); });
    vieleck(c, [[0.32, -0.74], [0.56, -0.62], [0.32, -0.54]], '#9a949f'); kreis(c, 0.55, -0.62, 0.035, '#2a1c20'); kreis(c, 0.25, -0.7, 0.035, '#c92a2a');
    [-0.2, 0.1].forEach(dx => linie(c, [[dx, -0.08], [dx + 0.04, 0]], '#6d6872', 0.07));
    linie(c, [[0.05, -0.45], [0.34, -0.34]], '#8d8792', 0.07);
    if (krone) vieleck(c, [[0.04, -0.9], [0, -1.12], [0.1, -0.98], [0.18, -1.16], [0.26, -0.98], [0.36, -1.12], [0.32, -0.9]], '#e8c34a');
    c.restore();
}
const mascha = (c, x, y, h, o) => ballerina(c, x, y, h, { tutu: '#fbeaf0', mieder: '#f2c4d4', haar: '#c9964a', krone: null, ...o });
const pate = (c, x, y, h, arme) => prinz(c, x, y, h, { wams: '#2a2432', hose: '#2a2432', haar: '#d9d6d0', umhang: '#3a2a52', arme, besatz: '#8d8792' });
function winter(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#24426e'], [1, '#a8c4e0']]); e.fillRect(0, 0, B, 420);
    const z = zufall(9);
    for (let i = 0; i < 40; i++) { const x = z(-20, B + 20), h = z(90, 230); vieleck(e, [[x - h * 0.24, 400], [x, 400 - h], [x + h * 0.24, 400]], i % 2 ? '#3f6a78' : '#55828c'); vieleck(e, [[x - h * 0.08, 400 - h * 0.66], [x, 400 - h], [x + h * 0.08, 400 - h * 0.66]], '#eef4fa'); }
    e.fillStyle = '#e8f0f8'; e.fillRect(0, 390, B, 30);
}
function schloss(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#f6b8c8'], [1, '#ffe6b8']]); e.fillRect(0, 0, B, 420);
    [[220, 190], [380, 270], [512, 330], [650, 270], [804, 190]].forEach(([x, h], i) => {
        e.fillStyle = ['#f4d9a0', '#f7c6d4', '#fff0d0', '#cfe8d8', '#e6d0f0'][i]; e.fillRect(x - 46, 400 - h, 92, h);
        e.beginPath(); e.moveTo(x - 56, 400 - h); e.quadraticCurveTo(x - 30, 400 - h - 60, x, 400 - h - 76); e.quadraticCurveTo(x + 30, 400 - h - 60, x + 56, 400 - h); e.fillStyle = i % 2 ? '#d86a8a' : '#e09a48'; e.fill();
        for (let k = 0; k < 6; k++) kreis(e, x - 40 + k * 16, 400 - h + 6, 9, '#fff8f0');
    });
    [110, 914].forEach(x => { linie(e, [[x, 200], [x, 400]], '#fff', 12); for (let k = 0; k < 9; k++) linie(e, [[x - 6, 210 + k * 22], [x + 6, 198 + k * 22]], '#d0453c', 5); kreis(e, x, 170, 44, '#f7c6d4'); kreis(e, x, 170, 28, '#e8829e'); kreis(e, x, 170, 12, '#fff0d0'); });
}
function schnee(c, t, n = 70) { const z = zufall(2); for (let i = 0; i < n; i++) { const x = (z(0, B) + Math.sin(t + i) * 16), y = (z(0, 430) + t * z(16, 40)) % 430; kreis(c, x, y, z(1.5, 3.5), '#ffffff'); } }

export default {
    id: 'nuss',
    plakat: { szene: 'boy', t: 4 },
    szenen: {
        elka(c, t) {
            buehne(c, 'weihnacht', zimmer); baum(c, 512, 420, 340, t);
            const x = lerp(130, 300, weich(0, 5, t));
            mascha(c, x, BODEN - 6, 180, { arme: [0.4 + Math.sin(t * 2) * 0.4, 0.4 - Math.sin(t * 2) * 0.4] });
            prinz(c, lerp(900, 730, weich(0, 5, t)), BODEN - 8, 176, { wams: '#4f8a5c', arme: [-0.6, 0.3 + Math.sin(t * 3) * 0.3], blick: -1 });
            schnee(c, t, 0);
        },
        podarok(c, t) {
            buehne(c, 'weihnacht', zimmer); baum(c, 820, 420, 320, t);
            const reich = weich(0.8, 3, t);
            spot(c, 440);
            pate(c, 340, BODEN - 8, 246, [-1.0, -0.5 + reich * 0.6]);
            knacker(c, lerp(404, 486, reich), 360 - reich * 6, 82);
            mascha(c, 560, BODEN - 8 - Math.max(0, Math.sin((t - 3) * 3)) * 16 * (t > 3 ? 1 : 0), 190, { blick: -1, arme: [-0.8, lerp(-0.6, 0.35, reich)] });
        },
        brat(c, t) {
            buehne(c, 'weihnacht', zimmer); baum(c, 850, 420, 300, t);
            const fall = weich(1.2, 2.2, t);
            prinz(c, 300 - weich(2.5, 5, t) * 70, BODEN - 8, 186, { wams: '#4f8a5c', arme: [-0.4, 0.6 - fall] });
            knacker(c, 440, lerp(330, 432, fall), 96, { grad: fall * 1.45 });
            spot(c, 620, BODEN - 8, 130);
            mascha(c, 610, BODEN - 4, 168 - weich(2.2, 3.4, t) * 22, { blick: -1, arme: [-0.3, t > 2.4 ? 1.2 + Math.sin(t * 5) * 0.08 : -0.8] });
        },
        noch(c, t) {
            buehne(c, 'weihnacht', zimmer); baum(c, 700, 420, 330, t);
            c.fillStyle = 'rgba(8,10,40,.52)'; c.fillRect(0, 0, B, H);
            kreis(c, 512, 120, 46, '#f4efd8');
            const z = 12 * Math.PI / 6; linie(c, [[512, 120], [512 + Math.sin(z) * 26, 120 - Math.cos(z) * 26]], '#2a2118', 6); linie(c, [[512, 120], [512, 82]], '#2a2118', 4);
            const x = lerp(220, 560, weich(0.5, 7, t));
            spot(c, x, BODEN - 8, 120, '#dfe8ff', 0.3);
            ballerina(c, x, BODEN - 8, 190, { tutu: '#f4f6ff', haar: '#c9964a', krone: null, arme: [0.1, 0.1 + Math.sin(t * 1.6) * 0.2] });
            knacker(c, 640, 424, 90);
        },
        myshi(c, t) {
            buehne(c, 'weihnacht', zimmer); baum(c, 512, 420, 340 + weich(0, 6, t) * 70, t, false);
            c.fillStyle = 'rgba(8,10,40,.45)'; c.fillRect(0, 0, B, H);
            const rein = weich(0, 5, t);
            [0, 1, 2].forEach(i => maus(c, lerp(-60, 170 + i * 92, rein), 440 - i % 2 * 26, 96, { t }));
            [0, 1].forEach(i => maus(c, lerp(1080, 800 - i * 96, rein), 438 - i % 2 * 30, 92, { blick: -1, t }));
            maus(c, lerp(1100, 660, weich(2, 6, t)), BODEN - 4, 164, { blick: -1, krone: true, t });
            mascha(c, 380, 420, 150, { arme: [1.1, 1.1] });
        },
        boy(c, t) {
            buehne(c, 'weihnacht', zimmer);
            c.fillStyle = 'rgba(8,10,40,.4)'; c.fillRect(0, 0, B, H);
            const stoss = Math.sin(t * 2.4) * 34;
            [0, 1, 2].forEach(i => knacker(c, 150 + i * 78 + stoss * 0.6, 436 - i % 2 * 22, 92, { arm: 0.5 + 0.5 * Math.sin(t * 5 + i) }));
            knacker(c, 420 + stoss, BODEN - 4, 190, { arm: 1, grad: Math.sin(t * 2.4) * 0.08 });
            linie(c, [[452 + stoss, 340], [530 + stoss, 296]], '#e8ecf4', 8);
            maus(c, 620 + stoss, BODEN - 4, 180, { blick: -1, krone: true, t });
            [0, 1].forEach(i => maus(c, 790 + i * 82 + stoss * 0.6, 434 - i % 2 * 24, 92, { blick: -1, t }));
            if (Math.sin(t * 2.4) > 0.8) glitzer(c, 530 + stoss, 300, 60, t, 12, 3);
        },
        tufelka(c, t) {
            buehne(c, 'weihnacht', zimmer);
            c.fillStyle = 'rgba(8,10,40,.4)'; c.fillRect(0, 0, B, H);
            const flug = weich(1.0, 2.2, t), fall = weich(2.3, 3.4, t);
            knacker(c, 500, BODEN - 4, 170, { arm: 0.3 });
            c.save(); c.translate(700, BODEN - 4); c.rotate(fall * 1.5); maus(c, 0, 0, 180, { blick: -1, krone: true, t: t * (1 - fall) }); c.restore();
            mascha(c, 230, BODEN - 8, 210, { arme: [-0.8, lerp(1.4, 0.1, flug)] });
            if (t > 0.6 && fall < 0.6) { const x = lerp(280, 700, flug), y = lerp(290, 320, flug) - Math.sin(flug * Math.PI) * 130; c.save(); c.translate(x, y); c.rotate(t * 9); vieleck(c, [[-20, -6], [12, -8], [24, 4], [-20, 8]], '#e85a82'); c.restore(); }
        },
        prints(c, t) {
            buehne(c, 'weihnacht', zimmer); baum(c, 860, 420, 320, t);
            const v = weich(0.6, 3, t);
            spot(c, 470, BODEN - 8, 190);
            if (v < 1) { c.save(); c.globalAlpha = 1 - v; knacker(c, 440, BODEN - 4, 190); c.restore(); }
            if (v > 0) { c.save(); c.globalAlpha = v; prinz(c, 440, BODEN - 8, 240, { wams: '#c22e36', krone: '#e0b64c', arme: [-0.9, 0.2], knie: t > 5 }); c.restore(); }
            if (t > 0.4 && t < 4.5) glitzer(c, 440, 300, 130, t, 36);
            mascha(c, 600, BODEN - 8, 206, { blick: -1, arme: [-0.6 + weich(5, 6.5, t) * 0.8, 0.1] });
        },
        sneg(c, t) {
            buehne(c, 'winter', winter, { boden: ['#e8f0f8', '#9ab4d0'] });
            const x = lerp(200, 780, weich(0, 10, t)), y = 250 - Math.sin(t * 1.2) * 30;
            c.save(); c.translate(x, y);                                   // Schlitten in Schwanenform
            vieleck(c, [[-110, 0], [80, 0], [110, -30], [96, 26], [-90, 30]], '#f7f4ee'); linie(c, [[90, -10], [130, -70], [112, -96]], '#f7f4ee', 18); kreis(c, 118, -100, 14, '#f7f4ee');
            linie(c, [[-110, 40], [100, 40], [132, 18]], '#e0b64c', 6);
            mascha(c, -40, 4, 130, { schatten: false, arme: [0.3, 0.7] }); prinz(c, 36, 4, 140, { wams: '#c22e36', krone: '#e0b64c', arme: [-0.3, 0.5] });
            c.restore();
            glitzer(c, x - 150, y + 20, 70, t, 20, 8, '#ffffff'); schnee(c, t, 110);
        },
        slasti(c, t) {
            buehne(c, 'schloss', schloss, { boden: ['#d89aa8', '#8a4a62'] });
            const x = 512 + Math.sin(t * 0.9) * 120;
            spot(c, x, BODEN - 8, 180);
            [150, 250, 790, 880].forEach((px, i) => ballerina(c, px, 430, 140, { tutu: ['#ffd8a8', '#c8e8d0', '#d8c8f0', '#ffc8d8'][i], arme: [0.3 + Math.sin(t * 2.4 + i) * 0.5, 0.3 - Math.sin(t * 2.4 + i) * 0.5], blick: i < 2 ? 1 : -1 }));
            ballerina(c, x, BODEN - 8 - Math.abs(Math.sin(t * 4)) * 6, 240, { tutu: '#f4d0e8', mieder: '#d86aa0', krone: '#f4d35e', arme: [0.3 + Math.sin(t * 2) * 0.6, 0.3 + Math.cos(t * 2) * 0.6], arabeske: Math.max(0, Math.sin(t * 0.8)), blick: Math.cos(t * 0.9) > 0 ? 1 : -1 });
            glitzer(c, x, 260, 150, t, 16, 12);
        },
        utro(c, t) {
            buehne(c, 'weihnacht', zimmer); baum(c, 560, 424, 350, t);
            const hell = weich(0, 4, t);
            c.fillStyle = `rgba(255,214,150,${0.22 * hell})`; c.fillRect(0, 0, B, 430);
            const auf = weich(2.5, 4, t);
            c.save(); c.translate(420, BODEN - 4); c.rotate((1 - auf) * -1.35); mascha(c, 0, 0, 180, { schatten: false, arme: [-0.6, -0.4 + auf * 0.6] }); c.restore();
            knacker(c, 486, lerp(430, 392, auf), 76, { grad: (1 - auf) * -1.3 });
            if (t > 4) glitzer(c, 486, 360, 60, t, 10, 4);
        },
    },
};
