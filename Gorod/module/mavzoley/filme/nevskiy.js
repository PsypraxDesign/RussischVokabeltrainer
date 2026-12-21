// Film „Alexander Newski“ (1240–1242) – Stil: Nowgoroder Ikone (Tempera auf Holz, Goldgrund, „Berglein“, Zinnober, flache Landschaft);
// die letzte Szene (1938) als Wochenschau in Schwarz-Weiß. Texte: werkzeuge/mavzoley/film_nevskiy.py (gleiche Szenen-ids).
import { B, H, kreis, linie, vieleck, figur, reiter, kirche, zinnenmauer, tanne, schiff, fahne, ebene, kamera, zufall, weich, rampe,
    dunkler, heller, verlauf, schein, schnee, schrift, vignette, wochenschau } from './pinsel.js';

const GOLD = '#e0b04a', OCKER = '#c8923a', ZINN = '#b8321f', LASUR = '#2f6f78', WEISS = '#f1e8d2', BRAUN = '#4a2e1c', GRAU = '#8f99a0';

// ---------- gemeinsame Teile ----------
function berglein(c, x, y, b, h, farbe) {          // gestufter Ikonen-Fels, Fuß (x, y)
    const s = [[0, 0], [0.16, -0.34], [0.3, -0.3], [0.44, -0.72], [0.58, -0.66], [0.74, -1], [0.88, -0.5], [1, 0]];
    vieleck(c, s.map(([u, v]) => [x + (u - 0.5) * b, y + v * h]), farbe, dunkler(farbe, 0.35), 2);
    vieleck(c, [[x - b * 0.06, y - h * 0.55], [x + b * 0.08, y - h * 0.95], [x + b * 0.16, y - h * 0.5]], heller(farbe, 0.18));
}
function nimbus(c, x, y, r) {                                  // Heiligenschein: durchscheinendes Gold mit Ring (liegt vor dem Kopf)
    c.save(); c.globalAlpha = 0.38; kreis(c, x, y, r, GOLD); c.restore(); c.lineWidth = 3; c.strokeStyle = dunkler(GOLD, 0.4); c.lineWidth = 2; c.beginPath(); c.arc(x, y, r * 0.82, 0, 7); c.stroke();
    c.strokeStyle = ZINN; c.lineWidth = 1.5; c.beginPath(); c.arc(x, y, r * 0.96, 0, 7); c.stroke();
}
function ikonenrand(c) {                                       // roter Rand mit Goldlinie, wie das Feld einer Ikone
    c.drawImage(ebene('nev-rand', e => {
        const z = zufall(5);
        e.fillStyle = ZINN; e.beginPath(); e.rect(0, 0, B, H); e.rect(26, 26, B - 52, H - 52); e.fill('evenodd');
        e.strokeStyle = GOLD; e.lineWidth = 2.4; e.strokeRect(34, 34, B - 68, H - 68);
        for (let i = 0; i < 900; i++) { e.globalAlpha = z(0.03, 0.1); e.fillStyle = z() < 0.5 ? '#3a1f0e' : '#ffe9b0'; e.fillRect(z(0, B), z(0, H), z(1, 6), z(0.6, 1.4)); }
        e.globalAlpha = 1;
        const g = e.createRadialGradient(B / 2, H / 2, H * 0.4, B / 2, H / 2, B * 0.65); g.addColorStop(0, 'rgba(60,30,10,0)'); g.addColorStop(1, 'rgba(60,30,10,.42)'); e.fillStyle = g; e.fillRect(0, 0, B, H);
    }), 0, 0);
}
function goldgrund(c, hy, farbe = GOLD) {                      // Goldhimmel mit Pinselstrichen (1,6 Bildbreiten, für Kamerafahrten)
    c.drawImage(ebene('nev-gold-' + farbe + hy, e => {
        e.fillStyle = verlauf(e, 0, 0, 0, hy, [[0, heller(farbe, 0.12)], [1, farbe]]); e.fillRect(0, 0, B * 1.6, hy + 2);
        const z = zufall(11); e.strokeStyle = 'rgba(120,70,10,.12)'; e.lineWidth = 1;
        for (let i = 0; i < 140; i++) { const x = z(0, B * 1.6), y = z(0, hy); e.beginPath(); e.moveTo(x, y); e.lineTo(x + z(20, 90), y + z(-3, 3)); e.stroke(); }
    }, B * 1.6, H), 0, 0);
}
function welle(c, y0, y1, t, farbe, hell, saat = 3) {          // flächig gemaltes Wasser mit weißen Kringeln
    c.fillStyle = verlauf(c, 0, y0, 0, y1, [[0, farbe], [1, dunkler(farbe, 0.3)]]); c.fillRect(0, y0, B, y1 - y0);
    const z = zufall(saat); c.strokeStyle = hell; c.lineWidth = 2; c.lineCap = 'round';
    for (let i = 0; i < 34; i++) { const x = (z(0, B) + t * 6 * (0.5 + z())) % B, y = z(y0 + 12, y1 - 6), w = z(16, 34); c.beginPath(); c.arc(x, y, w * 0.5, Math.PI * 1.1, Math.PI * 1.9); c.stroke(); }
}
const rus = (o = {}) => ({ gewand: 'kaftan', farbe: ZINN, farbe2: GOLD, kopf: 'helm', arme: 'vor', ...o });
const ritter = (o = {}) => ({ gewand: 'ruestung', farbe: GRAU, farbe2: '#3a3a42', kopf: 'helm', kopfFarbe: '#6a7480', umhang: WEISS, arme: 'vor', blick: -1, ...o });
function kreuzbanner(c, x, y, t) {                             // Banner des Ordens: weiß mit schwarzem Kreuz
    linie(c, [[x, y], [x, y - 120]], BRAUN, 3); fahne(c, x, y - 120, 56, 44, t, [WEISS], { mast: 0, wind: 1 });
    c.fillStyle = '#1b1b1f'; c.fillRect(x + 26, y - 118, 6, 38); c.fillRect(x + 14, y - 104, 30, 6);
}

// ---------- Szenen ----------
const szenen = {
    neva(c, t) {
        const hy = 262, f = weich(0, 14, t);
        kamera(c, { x: 512 - f * 24, y: 292, zoom: 1.02 + f * 0.08 }, () => {
            goldgrund(c, hy);
            c.drawImage(ebene('nev-neva-ufer', e => {
                e.fillStyle = '#d9c590'; e.fillRect(0, hy - 6, B, 100);
                berglein(e, 130, hy + 20, 260, 90, '#d8c08a'); berglein(e, 880, hy + 20, 300, 100, '#cdb27a');
                const z = zufall(7); for (let i = 0; i < 12; i++) tanne(e, 60 + i * 24 + z(0, 12), hy + 22 + z(0, 10), z(44, 64), z() < 0.5 ? '#3f5a3a' : '#2d4a34');
                kirche(e, 860, hy + 30, 96, { kuppeln: 1 });
            }), 0, 0);
            welle(c, hy + 36, H, t, LASUR, 'rgba(255,255,255,.75)', 4);
            // Schwedische Schiffe kommen von rechts, ziehen langsam nach links
            [[760, 360, 250], [930, 322, 200], [560, 416, 180]].forEach(([x, y, l], i) => {
                const k = 1 - weich(0, 14, t) * 0.12;
                schiff(c, x * k - t * (6 + i * 2), y + Math.sin(t * 0.9 + i) * 2, l, t + i, { art: 'ladya', segel: i % 2 ? WEISS : '#9db6c4', streif: '#2a4f9a', rumpf: '#5a3a24', blick: -1 });
            });
            c.fillStyle = '#d9c590'; c.beginPath(); c.moveTo(-60, 392); c.quadraticCurveTo(300, 384, 470, 430); c.quadraticCurveTo(560, 470, 600, H + 60); c.lineTo(-60, H + 60); c.closePath(); c.fill();
            c.strokeStyle = '#8a6a3a'; c.lineWidth = 2.5; c.stroke();
            // Das Heer der Rus am linken Ufer: Fußvolk mit Speeren, Alexander mit Banner
            for (let i = 0; i < 7; i++) {
                const x = 60 + i * 44 + Math.sin(t * 0.7 + i) * 2, y = 436 - (i % 2) * 22;
                linie(c, [[x + 12, y], [x + 16, y - 150]], BRAUN, 2.4);
                figur(c, x + f * 20, y, 104, rus({ farbe: [ZINN, OCKER, '#6a4a3a'][i % 3] }));
            }
            linie(c, [[330, 456], [330, 250]], BRAUN, 4); fahne(c, 330, 250, 100, 64, t, [ZINN], { mast: 0 });
            reiter(c, 300, 460, 122, { farbe: '#e8e0d0', blick: 1, lauf: t * 1.2 }, { gewand: 'ruestung', farbe: '#8a949a', farbe2: GOLD, kopf: 'helm', umhang: ZINN, arme: 'zeigt', decke: ZINN });
            nimbus(c, 297, 460 - 122 * 1.47, 22);
        });
        ikonenrand(c); vignette(c, 0.25, '#2a1608');
    },

    pskov(c, t) {
        const hy = 330;
        kamera(c, { x: 560 - weich(0, 14, t) * 70, y: 290, zoom: 1.05 }, () => {
            goldgrund(c, hy, '#e6c276');
            c.drawImage(ebene('nev-pskov-stadt', e => {
                e.fillStyle = '#d9c590'; e.fillRect(0, hy - 4, B, 260);
                berglein(e, 80, hy + 6, 240, 70, '#d2b982'); berglein(e, 980, hy + 6, 260, 80, '#cdb27a');
                zinnenmauer(e, 330, 940, hy + 36, 118, '#d8cdb4');
                e.fillStyle = '#3a2418'; e.beginPath(); e.moveTo(520, hy + 36); e.lineTo(520, hy - 38); e.arc(572, hy - 38, 52, Math.PI, 0); e.lineTo(624, hy + 36); e.closePath(); e.fill();
                kirche(e, 770, hy - 80, 190, { kuppeln: 3 });
                kirche(e, 400, hy - 70, 120, { kuppeln: 1 });
            }), 0, 0);
            c.fillStyle = '#d6bf8c'; c.fillRect(0, hy + 36, B, H - hy);
            // Ritter ziehen von links durch das Tor, ihr Banner mit dem schwarzen Kreuz voran
            const zug = weich(0, 12, t);
            for (let i = 0; i < 5; i++) {
                const x = -200 + i * 108 + zug * 560, y = 440 + (i % 2) * 18;
                reiter(c, x, y, 108, { farbe: ['#5a4a40', '#8a8f92', '#6a5a4a'][i % 3], blick: 1, lauf: t * 1.6 + i }, { ...ritter({ blick: 1 }), decke: WEISS });
            }
            kreuzbanner(c, -90 + zug * 560, 400, t);
            // Pskower Bürger vor der Mauer, klein und still
            for (let i = 0; i < 6; i++) figur(c, 640 + i * 34, 470 + (i % 2) * 10, 70, { gewand: 'kaftan', farbe: ['#8a6a4a', '#6a7a5a', '#7a4a3a'][i % 3], farbe2: GOLD, arme: 'unten', haar: '#4a3323' });
        });
        ikonenrand(c); vignette(c, 0.25, '#2a1608');
    },

    vozvrat(c, t) {
        const hy = 318, f = weich(0, 14, t);
        kamera(c, { x: 520 + f * 220, y: 296, zoom: 1.04 }, () => {
            goldgrund(c, hy);
            c.drawImage(ebene('nev-voz-stadt', e => {
                e.fillStyle = '#d9c590'; e.fillRect(0, hy - 4, B * 1.6, 260);
                [[90, 200], [480, 260], [900, 220], [1300, 240]].forEach(([x, b], i) => berglein(e, x, hy + 10, b, 56 + (i % 2) * 26, i % 2 ? '#cdb27a' : '#d8c08a'));
                kirche(e, 620, hy + 24, 220, { kuppeln: 5 }); kirche(e, 1020, hy + 24, 150, { kuppeln: 1 });
                const z = zufall(9); for (let i = 0; i < 8; i++) tanne(e, 20 + i * 26, hy + 30, z(40, 60), '#3f5a3a');
            }, B * 1.6, H), 0, 0);
            c.fillStyle = '#d3bb86'; c.fillRect(0, hy + 30, B * 1.6, H);
            // Nowgoroder warten am Tor und verneigen sich
            for (let i = 0; i < 11; i++) {
                const x = 700 + i * 46 + (i % 3) * 6, y = 440 + (i % 3) * 14, neig = i % 2 ? weich(4, 8, t) * 0.18 : 0;
                c.save(); c.translate(x, y); c.rotate(neig); c.translate(-x, -y);
                figur(c, x, y, 92, { gewand: i % 3 ? 'kaftan' : 'robe', farbe: ['#8a5a3a', '#4a6a5a', '#9a4a3a', '#6a5a7a'][i % 4], farbe2: GOLD, arme: i % 2 ? 'gefaltet' : 'unten', haar: i % 3 ? '#4a3323' : '#9a9a98', bart: i % 3 ? undefined : '#bdbdb6' });
                c.restore();
            }
            // Alexander und seine Reiter ziehen von links ein
            for (let i = 0; i < 4; i++) reiter(c, 90 + i * 120 + f * 360, 470 + (i % 2) * 10, 112, { farbe: ['#e8e0d0', '#6a4329', '#3a2a24', '#8a6a4a'][i], blick: 1, lauf: t * 1.4 + i }, rus({ kopf: 'helm', gewand: 'ruestung', farbe: '#8a949a', arme: 'zeigt' }));
            reiter(c, 450 + f * 360, 462, 126, { farbe: '#f0ead8', blick: 1, lauf: t * 1.4 + 9 }, { gewand: 'ruestung', farbe: '#8a949a', farbe2: GOLD, kopf: 'helm', umhang: ZINN, arme: 'zeigt', decke: ZINN });
            nimbus(c, 447 + f * 360, 462 - 126 * 1.47, 23);
        });
        ikonenrand(c); vignette(c, 0.25, '#2a1608');
    },

    led(c, t) {
        const hy = 300, vor = Math.sin(rampe(0, 10, t) * Math.PI) * 60 - rampe(7, 16, t) * 50;
        kamera(c, { x: 512, y: 300, zoom: 1.0 + weich(0, 14, t) * 0.06 }, () => {
            goldgrund(c, hy, '#e9d8b0');
            c.drawImage(ebene('nev-led-eis', e => {
                e.fillStyle = verlauf(e, 0, hy, 0, H, [[0, '#e9f1f4'], [1, '#b6cdd8']]); e.fillRect(0, hy, B, H - hy);
                berglein(e, 150, hy + 4, 280, 64, '#cdb78a'); berglein(e, 880, hy + 4, 300, 74, '#c7ad7e');
                const z = zufall(21); for (let i = 0; i < 9; i++) tanne(e, 30 + i * 22, hy + 8, z(36, 56), '#3f5a3a'); for (let i = 0; i < 9; i++) tanne(e, 800 + i * 24, hy + 8, z(36, 56), '#3f5a3a');
                e.strokeStyle = 'rgba(70,110,130,.5)'; e.lineWidth = 1.3;
                for (let i = 0; i < 24; i++) { let x = z(0, B), y = z(hy + 14, H); e.beginPath(); e.moveTo(x, y); for (let k = 0; k < 4; k++) { x += z(-40, 40); y += z(-6, 10); e.lineTo(x, y); } e.stroke(); }
            }), 0, 0);
            // Reihen der Russen von links, Alexander hinten, Bogenschützen davor
            for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) {
                const x = 50 + i * 56 + r * 28 + vor * 0.5, y = 410 + r * 34, h = 100 - r * 10;
                linie(c, [[x + 14, y], [x + 18, y - h * 1.9]], BRAUN, 2.2);
                figur(c, x, y, h, rus({ farbe: [ZINN, OCKER, '#6a4a3a'][i % 3] }));
            }
            // Ritter greifen in keilförmiger Ordnung an, die Reihen drehen sich nach einiger Zeit zurück
            [[0, 0], [1, -1], [1, 1], [2, 0]].forEach(([r, d], i) => {
                const x = 780 - r * 84 - vor, y = 424 + d * 40 + r * 4;
                reiter(c, x, y, 100, { farbe: ['#8a8f92', '#5a4a40', '#a8a8a0'][i % 3], blick: -1, lauf: t * 1.8 + i }, ritter({ decke: WEISS }));
            });
            kreuzbanner(c, 860 - vor, 470, t);
            linie(c, [[360, 432], [360, 240]], BRAUN, 4); fahne(c, 360, 240, 96, 60, t, [ZINN], { mast: 0 });
            reiter(c, 330, 440, 116, { farbe: '#f0ead8', blick: 1, lauf: t * 1.2 }, { gewand: 'ruestung', farbe: '#8a949a', farbe2: GOLD, kopf: 'helm', umhang: ZINN, arme: 'zeigt', decke: ZINN });
            nimbus(c, 327, 440 - 116 * 1.47, 21);
            // Atemnebel und Schnee in Wolken
            schnee(c, t, { n: 50, saat: 5, wind: 8, gr: 0.8 });
            const g = c.createRadialGradient(560, 410, 10, 560, 410, 210); g.addColorStop(0, 'rgba(255,255,255,.18)'); g.addColorStop(1, 'rgba(255,255,255,0)');
            c.fillStyle = g; c.fillRect(300, 280, 520, 260);
        });
        ikonenrand(c); vignette(c, 0.25, '#2a1608');
    },

    orda(c, t) {
        const hy = 300, f = weich(0, 14, t);
        kamera(c, { x: 540 + f * 200, y: 298, zoom: 1.04 }, () => {
            goldgrund(c, hy, '#e8bf72');
            c.drawImage(ebene('nev-orda-steppe', e => {
                e.fillStyle = verlauf(e, 0, hy, 0, H, [[0, '#e6d6a0'], [1, '#bfa66a']]); e.fillRect(0, hy, B * 1.6, H - hy);
                berglein(e, 260, hy + 4, 200, 38, '#d3bd88'); berglein(e, 1100, hy + 4, 240, 44, '#cdb27a');
                const z = zufall(31); e.strokeStyle = 'rgba(90,70,20,.5)'; e.lineWidth = 1.4;
                for (let i = 0; i < 70; i++) { const x = z(0, B * 1.6), y = z(hy + 30, H); e.beginPath(); e.moveTo(x, y); e.quadraticCurveTo(x + 3, y - 12, x + 9, y - 18); e.stroke(); }
                // Zelt (Jurte) des Khans mit rotem Fähnchen
                e.save(); e.translate(-180, 0);
                e.fillStyle = '#efe6cf'; e.beginPath(); e.arc(1060, hy + 94, 112, Math.PI, 0); e.lineTo(1172, hy + 94); e.lineTo(948, hy + 94); e.closePath(); e.fill();
                e.strokeStyle = '#6a4a2a'; e.lineWidth = 3; e.stroke(); e.fillStyle = ZINN; e.fillRect(1000, hy + 40, 120, 8); e.fillRect(980, hy + 66, 160, 8);
                e.fillStyle = '#3a2418'; e.beginPath(); e.arc(1060, hy + 94, 34, Math.PI, 0); e.fill();
                linie(e, [[1060, hy - 18], [1060, hy - 70]], BRAUN, 3); vieleck(e, [[1060, hy - 70], [1100, hy - 60], [1060, hy - 50]], ZINN);
                e.restore();
            }, B * 1.6, H), 0, 0);
            // Reiter des Khans warten vor dem Zelt
            for (let i = 0; i < 3; i++) reiter(c, 1010 + i * 70, 430 + i * 10, 96, { farbe: ['#5a4430', '#7a5a3a', '#3a2c20'][i], blick: -1, lauf: 0.5 + i * 0.3 }, { gewand: 'kaftan', farbe: ['#3a5a7a', '#7a4a3a', '#5a6a4a'][i], farbe2: GOLD, kopf: 'helm', arme: 'unten', blick: -1 });
            // Alexander reitet mit zwei Begleitern von links hin
            const ax = 220 + f * 560;
            [[-110, 18], [-190, 30]].forEach(([d, dy], i) => reiter(c, ax + d, 464 + dy * 0.2, 100, { farbe: ['#6a4329', '#3a2a24'][i], blick: 1, lauf: t * 1.5 + i + 2 }, rus({ gewand: 'kaftan', arme: 'zeigt', kopf: 'helm' })));
            reiter(c, ax, 462, 120, { farbe: '#f0ead8', blick: 1, lauf: t * 1.5 }, { gewand: 'ruestung', farbe: '#8a949a', farbe2: GOLD, kopf: 'helm', umhang: ZINN, arme: 'unten', decke: ZINN });
            nimbus(c, ax - 3, 462 - 120 * 1.47, 21);
        });
        ikonenrand(c); vignette(c, 0.25, '#2a1608');
    },

    kino(c, t) {
        const hy = 330;
        c.fillStyle = '#d8d8d6'; c.fillRect(0, 0, B, H);
        kamera(c, { x: 512, y: 300, zoom: 1.0 + weich(0, 14, t) * 0.05 }, () => {
            c.fillStyle = verlauf(c, 0, 0, 0, hy, [[0, '#6c6c6c'], [1, '#e2e2e0']]); c.fillRect(0, 0, B, hy + 2);
            c.fillStyle = verlauf(c, 0, hy, 0, H, [[0, '#f4f4f4'], [1, '#bdbdbd']]); c.fillRect(0, hy, B, H - hy);
            const z = zufall(41); c.fillStyle = '#2c2c2c'; for (let i = 0; i < 40; i++) tanne(c, z(0, B), hy + z(0, 10), z(40, 90), i % 2 ? '#2a2a2a' : '#3a3a3a');
            // Sonne als blasse Scheibe hinter dem Dunst, Ritter marschieren als schwarze Silhouetten
            kreis(c, 760, 150, 46, '#f4f4f2'); schein(c, 760, 150, 220, '#ffffff', 0.5);
            const a = weich(0, 14, t) * 260;
            for (let i = 0; i < 9; i++) {
                const x = -80 + i * 82 + a * 0.6, y = 440 + (i % 3) * 16, h = 108 - (i % 3) * 8;
                reiter(c, x, y, h, { silhouette: '#161616', blick: 1, lauf: t * 1.7 + i }, { silhouette: '#161616', gewand: 'ruestung', kopf: 'helm', blick: 1 });
                linie(c, [[x + 10, y - h * 0.9], [x + 16, y - h * 2.1]], '#161616', 2.2);
            }
            // Filmtitel
            c.save(); c.globalAlpha = weich(4, 7, t) * 0.92;
            schrift(c, 'АЛЕКСАНДР НЕВСКИЙ', 512, 120, 54, '#161616', { sperr: 4 });
            schrift(c, 'Эйзенштейн · 1938', 512, 172, 28, '#2a2a2a', { sperr: 2 });
            c.restore();
        });
        wochenschau(c, t); vignette(c, 0.45, '#000000');
    },
};

export default { id: 'nevskiy', plakat: { szene: 'led', t: 5 }, szenen };
