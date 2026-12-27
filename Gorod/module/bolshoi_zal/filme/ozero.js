// Aufführung „Schwanensee“: Bühnenbilder (Park, See, Ballsaal) und Tänzer, alles gemalt. Texte: werkzeuge/bolschoi/film_ozero.py.
import { B, H, verlauf, kreis, vieleck, linie, schein, weich, lerp, zufall, mitAlpha } from './pinsel.js';
import { BODEN, buehne, spot, ballerina, prinz, zauberer, schwan, glitzer } from './tanz.js';

// ---------------- Prospekte ----------------
function park(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#8fc0e4'], [1, '#f6e7c8']]); e.fillRect(0, 0, B, 420);
    const z = zufall(11);
    for (let i = 0; i < 60; i++) kreis(e, z(0, B), z(220, 330), z(36, 80), i % 2 ? '#5f8f55' : '#72a362');
    e.fillStyle = '#f3efe4'; e.fillRect(352, 190, 320, 210); vieleck(e, [[332, 196], [512, 112], [692, 196]], '#d9cbb0');
    for (let i = 0; i < 6; i++) { e.fillStyle = '#fffaf0'; e.fillRect(372 + i * 54, 200, 16, 196); }
    e.fillStyle = '#7aa25c'; e.fillRect(0, 380, B, 40);
}
function seeNacht(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 300, [[0, '#0b1433'], [1, '#2c4a7c']]); e.fillRect(0, 0, B, 300);
    const z = zufall(5);
    for (let i = 0; i < 90; i++) kreis(e, z(0, B), z(30, 250), z(0.6, 2), '#eef3ff');
    schein(e, 750, 110, 150, '#cfe0ff', 0.5); kreis(e, 750, 110, 46, '#f4f2df');
    for (let i = 0; i < 34; i++) { const x = z(-20, B + 20), h = z(60, 150); vieleck(e, [[x - h * 0.26, 300], [x, 300 - h], [x + h * 0.26, 300]], '#0d1d26'); }
    e.fillStyle = verlauf(e, 0, 298, 0, 420, [[0, '#35598c'], [1, '#132544']]); e.fillRect(0, 298, B, 122);
    for (let i = 0; i < 70; i++) { const y = z(305, 395), x = z(0, B); linie(e, [[x, y], [x + z(12, 40), y]], mitAlpha('#cfe2ff', 0.3), 2); }
    for (let i = 0; i < 16; i++) { const y = 304 + i * 6; linie(e, [[750 - 30 + Math.sin(i * 2) * 14, y], [750 + 30 + Math.sin(i * 3) * 14, y]], mitAlpha('#f4f2df', 0.55), 2.5); }
}
function saal(e) {
    e.fillStyle = verlauf(e, 0, 0, 0, 420, [[0, '#4a1a24'], [1, '#9a4a2e']]); e.fillRect(0, 0, B, 420);
    for (let i = 0; i < 6; i++) {
        const x = 92 + i * 168;
        e.fillStyle = '#d9ac4e'; e.fillRect(x - 16, 60, 32, 350); e.fillStyle = '#f0d488'; e.fillRect(x - 9, 60, 8, 350); e.fillStyle = '#d9ac4e'; e.fillRect(x - 27, 54, 54, 20);
        if (i < 5 && i !== 3) { e.fillStyle = '#23182c'; e.beginPath(); e.moveTo(x + 40, 330); e.lineTo(x + 40, 170); e.arc(x + 84, 170, 44, Math.PI, 0); e.lineTo(x + 128, 330); e.fill(); e.strokeStyle = '#d9ac4e'; e.lineWidth = 6; e.stroke(); }
    }
    [256, 512, 768].forEach(x => { linie(e, [[x, 28], [x, 74]], '#d9ac4e', 3); schein(e, x, 92, 84, '#ffd98a', 0.55); for (let k = 0; k < 9; k++) { const a = k / 8 * Math.PI; kreis(e, x - Math.cos(a) * 44, 86 + Math.sin(a) * 18, 4, '#fff2c8'); } });
}
// hohes Fenster rechts im Saal (Fensterkreuz), dahinter Nacht
function fenster(c, t) {
    const x = 596, y = 120;
    c.fillStyle = '#16244a'; c.beginPath(); c.moveTo(x, 340); c.lineTo(x, y + 66); c.arc(x + 66, y + 66, 66, Math.PI, 0); c.lineTo(x + 132, 340); c.fill();
    ballerina(c, x + 66, 334, 178, { arme: [1.15 + Math.sin(t * 2.4) * 0.3, 1.15 - Math.sin(t * 2.4) * 0.3], schatten: false });
    c.strokeStyle = '#d9ac4e'; c.lineWidth = 8; c.beginPath(); c.moveTo(x, 340); c.lineTo(x, y + 66); c.arc(x + 66, y + 66, 66, Math.PI, 0); c.lineTo(x + 132, 340); c.closePath(); c.stroke();
    linie(c, [[x + 66, y], [x + 66, 340]], '#d9ac4e', 4); linie(c, [[x, 230], [x + 132, 230]], '#d9ac4e', 4);
}

const wippe = (t, k = 0) => Math.sin(t * 2.1 + k);
function reihe(c, t, y, h, xs) { xs.forEach((x, i) => ballerina(c, x + Math.sin(t * 0.7 + i) * 8, y - Math.abs(Math.sin(t * 2.1 + i * 0.5)) * 6, h, { arme: [0.15 + wippe(t, i * 0.6) * 0.55, 0.15 + wippe(t, i * 0.6) * 0.55], blick: x < B / 2 ? 1 : -1, federn: '#ffffff' })); }

export default {
    id: 'ozero',
    plakat: { szene: 'ozero', t: 6 },
    szenen: {
        prazdnik(c, t) {
            buehne(c, 'park', park);
            [[150, '#b8473f'], [250, '#c98a3f'], [774, '#4f8a5c'], [874, '#7a5a96']].forEach(([x, f], i) => prinz(c, x, 432, 190, { wams: f, arme: [-0.4 + wippe(t, i) * 0.5, 0.5 + wippe(t, i + 2) * 0.6], sprung: Math.max(0, wippe(t, i * 1.7)) * 0.35, blick: i < 2 ? 1 : -1 }));
            const x = 512 + Math.sin(t * 0.9) * 110;
            spot(c, x);
            prinz(c, x, BODEN - 8, 236, { wams: '#f4f0e6', krone: '#e0b64c', arme: [0.3 + wippe(t) * 0.3, 0.9], sprung: Math.max(0, Math.sin(t * 1.8)) * 0.8, blick: Math.cos(t * 0.9) > 0 ? 1 : -1 });
        },
        mat(c, t) {
            buehne(c, 'park', park);
            spot(c, 390); spot(c, 650);
            // Königin in langer Robe
            c.save(); vieleck(c, [[345, 438], [368, 300], [392, 262], [412, 300], [452, 438]], '#8a1f3a'); linie(c, [[350, 434], [448, 434]], '#e0b64c', 8); c.restore();
            const hebt = weich(0.4, 1.6, t);
            prinz(c, 394, 368, 170, { wams: '#8a1f3a', hose: '#8a1f3a', haar: '#8a8288', krone: '#e0b64c', arme: [-1.1, lerp(-1, 0.35, hebt) + wippe(t) * 0.08] });
            prinz(c, 648, BODEN - 8, 236, { wams: '#f4f0e6', krone: '#e0b64c', blick: -1, arme: [-1.2, -1.15 + weich(2, 3.4, t) * 0.5] });
        },
        lebedi(c, t) {
            buehne(c, 'see', seeNacht);
            for (let i = 0; i < 7; i++) schwan(c, 330 + t * 62 - Math.abs(i - 3) * 62 + i * 6, 96 + Math.abs(i - 3) * 30 + Math.sin(t * 2 + i) * 6, 70, { fluegel: Math.sin(t * 5.4 + i * 0.7) });
            spot(c, 250);
            prinz(c, 250, BODEN - 8, 232, { umhang: '#7a2430', arme: [-1.0, weich(0.5, 2, t) * 1.45 - 0.9] });
        },
        ozero(c, t) {
            buehne(c, 'see', seeNacht, { boden: ['#2f4358', '#121c28'] });
            for (let i = 0; i < 6; i++) { const x = ((i * 190 + t * 24) % 1180) - 80, y = 330 + (i % 3) * 22; schwan(c, x, y + Math.sin(t * 1.5 + i) * 3, 56 + (i % 3) * 10); }
            const x = lerp(110, 470, weich(0, 9, t));
            spot(c, x);
            prinz(c, x, BODEN - 6 - Math.abs(Math.sin(t * 4)) * 5 * (t < 9 ? 1 : 0), 224, { umhang: '#7a2430', arme: [-0.9 + wippe(t * 2) * 0.3, -0.9 - wippe(t * 2) * 0.3] });
        },
        odetta(c, t) {
            buehne(c, 'see', seeNacht, { boden: ['#2f4358', '#121c28'] });
            const v = weich(1.0, 3.0, t);
            for (let i = 0; i < 4; i++) schwan(c, 130 + i * 74 + Math.sin(t + i) * 8, 340 + (i % 2) * 20, 48);
            spot(c, 560, BODEN - 10, 170, '#dfeaff', 0.3);
            if (v < 1) { c.save(); c.globalAlpha = 1 - v; schwan(c, 560, 420, 130, { blick: -1 }); c.restore(); }
            if (v > 0) { c.save(); c.globalAlpha = v; ballerina(c, 560, BODEN - 8 - Math.abs(Math.sin(t * 1.3)) * 4, 250, { arme: [0.1 + wippe(t) * 0.7, 0.1 + wippe(t) * 0.7], federn: '#ffffff', arabeske: weich(4, 6, t) * (0.7 + 0.3 * Math.sin(t)), blick: -1 }); c.restore(); }
            if (t > 0.8 && t < 4.5) glitzer(c, 560, 320, 130, t);
            prinz(c, 860, BODEN - 8, 222, { umhang: '#7a2430', blick: -1, arme: [-1.0, -0.6 + weich(2.5, 4, t) * 0.8] });
        },
        klyatva(c, t) {
            buehne(c, 'see', seeNacht, { boden: ['#2f4358', '#121c28'] });
            reihe(c, t, 392, 130, [120, 208, 816, 904]);
            spot(c, 512, BODEN - 8, 190);
            prinz(c, 438, BODEN - 4, 248, { knie: true, umhang: '#7a2430', arme: [-0.2, 0.75 + wippe(t) * 0.05] });
            ballerina(c, 596, BODEN - 8, 244, { blick: -1, federn: '#ffffff', arme: [-0.9, 0.25 + wippe(t) * 0.12] });
        },
        bal(c, t) {
            buehne(c, 'saal', saal, { boden: ['#8a5a30', '#3a2414'] });
            const herein = weich(0, 3.5, t);
            prinz(c, 190, BODEN - 8, 232, { wams: '#f4f0e6', krone: '#e0b64c', arme: [-0.9, -0.5 + herein * 0.6] });
            zauberer(c, lerp(1120, 760, herein), BODEN - 6, 270, { auf: 0.2 + weich(4, 6, t) * 0.6, blick: -1, t });
            const x = lerp(1010, 520, weich(1, 6, t));
            spot(c, x);
            ballerina(c, x, BODEN - 8, 244, { tutu: '#17121c', mieder: '#17121c', krone: '#c23b32', federn: '#3a2a44', blick: -1, arme: [0.4 + wippe(t * 1.4) * 0.6, 0.4 - wippe(t * 1.4) * 0.6], arabeske: Math.max(0, Math.sin((t - 6) * 1.2)) * (t > 6 ? 1 : 0) });
        },
        obman(c, t) {
            buehne(c, 'saal', saal, { boden: ['#8a5a30', '#3a2414'] });
            fenster(c, t);
            spot(c, 330, BODEN - 8, 180);
            prinz(c, 250, BODEN - 4, 240, { knie: true, wams: '#f4f0e6', krone: '#e0b64c', arme: [-0.2, 0.7] });
            ballerina(c, 410, BODEN - 8, 238, { tutu: '#17121c', mieder: '#17121c', krone: '#c23b32', blick: -1, arme: [0.9 + wippe(t) * 0.1, 0.1] });
            zauberer(c, 880, BODEN - 6, 252, { auf: weich(3, 4.5, t), blick: -1, t });
        },
        prosti(c, t) {
            buehne(c, 'see', seeNacht, { boden: ['#2f4358', '#121c28'] });
            reihe(c, t * 0.6, 392, 126, [140, 232, 792, 884]);
            const x = lerp(80, 440, weich(0, 3.4, t)), da = t > 3.4;
            spot(c, 530, BODEN - 8, 190, '#dfeaff', 0.25);
            prinz(c, x, BODEN - 5, 236, { knie: da, umhang: '#7a2430', arme: da ? [-0.3, 0.45 + wippe(t) * 0.08] : [-0.8 + wippe(t * 3) * 0.6, -0.8 - wippe(t * 3) * 0.6] });
            ballerina(c, 610, BODEN - 8, 240, { blick: -1, federn: '#ffffff', arme: [-1.2, -1.2 + weich(5, 7, t) * 1.3] });
        },
        final(c, t) {
            buehne(c, 'see', seeNacht, { boden: ['#2f4358', '#121c28'] });
            const tag = weich(3, 8, t);
            if (tag > 0) { c.save(); c.globalAlpha = tag * 0.4; c.fillStyle = verlauf(c, 0, 0, 0, H, [[0, '#ffd9a0'], [0.7, '#ffb0a0'], [1, 'rgba(255,176,160,0)']]); c.fillRect(0, 0, B, H); c.restore(); }
            const weg = weich(3.5, 7, t);
            if (weg < 1) { c.save(); c.globalAlpha = 1 - weg; zauberer(c, 850, BODEN - 6, 260 * (1 - weg * 0.5), { auf: 1 - weich(2.5, 6, t), blick: -1, t }); c.restore(); }
            reihe(c, t, 388, 124, [130, 222, 724]);
            spot(c, 480, BODEN - 8, 210, '#fff2cf', 0.2 + tag * 0.2);
            prinz(c, 430, BODEN - 6, 246, { wams: '#f4f0e6', krone: '#e0b64c', arme: [-0.4, lerp(-1, 0.55, weich(4, 6, t))] });
            ballerina(c, 560, BODEN - 8 - weich(4, 6, t) * 10, 244, { blick: -1, arme: [lerp(-0.8, 0.9, weich(4, 6.5, t)), lerp(-0.8, 0.3, weich(4, 6.5, t))], arabeske: weich(6, 8, t) * 0.8 });
            if (t > 5) glitzer(c, 500, 230, 220, t, 34, 9);
        },
    },
};
