// Maltafel der Notaufnahme: Röntgenbild, Schilder, Plakat mit Notrufnummern, Monitor, Rettungswagen.
const GROESSE = 1024;

const FELDER = {
    rentgen: [280, 340, (c, w, h) => {                       // Unterarm mit Hand: heller Knochen auf dunklem Grund, Bruch als feine Linie
        voll(c, w, h, '#0d1a26');
        const k = '#d6e4ee'; const knochen = (p, b) => { strich(c, 'rgba(214,228,238,.35)', b + 14, p); strich(c, k, b, p); };
        knochen([[w * 0.38, h * 0.98], [w * 0.44, h * 0.52]], 30); knochen([[w * 0.62, h * 0.98], [w * 0.57, h * 0.52]], 24);
        for (let i = 0; i < 8; i++) kreis(c, w * (0.4 + (i % 4) * 0.065), h * (0.48 - Math.floor(i / 4) * 0.055), 11, k);
        [[0.3, 0.16, 0.38, 0.37], [0.42, 0.08, 0.45, 0.36], [0.54, 0.06, 0.53, 0.36], [0.66, 0.11, 0.6, 0.37]].forEach(([a, b, x, y]) => { knochen([[x * w, y * h], [(x + a) / 2 * w, (y + b) / 2 * h]], 14); knochen([[(x + a) / 2 * w, (y + b) / 2 * h - 8], [a * w, b * h]], 10); });
        knochen([[w * 0.64, h * 0.47], [w * 0.8, h * 0.36]], 14); knochen([[w * 0.81, h * 0.33], [w * 0.86, h * 0.27]], 10);
        strich(c, '#0d1a26', 6, [[w * 0.33, h * 0.73], [w * 0.4, h * 0.7], [w * 0.44, h * 0.745], [w * 0.52, h * 0.715]]);
        schrift(c, 'СНИМОК · R', w * 0.24, 20, 18, '#9fb6c8', { font: 'Arial' });
    }],
    plakat: [240, 320, (c, w, h) => { voll(c, w, h, '#f7f3e6'); voll(c, w, 56, '#b23a34'); schrift(c, 'СКОРАЯ ПОМОЩЬ', w / 2, 29, 24, '#fff', { max: w - 16 });
        schrift(c, '103', w / 2, 118, 80, '#b23a34'); schrift(c, 'или 112', w / 2, 188, 40); schrift(c, 'Кто? Что? Где?', w / 2, 248, 28, '#23304a', { max: w - 20 }); schrift(c, 'Не кладите трубку первым', w / 2, 290, 17, '#555', { dick: 400, max: w - 16 }); }],
    tablichka: [360, 70, (c, w, h) => { voll(c, w, h, '#2f6f5e'); schrift(c, 'ПРИЁМНЫЙ ПОКОЙ', w / 2, h / 2, 34, '#f6f2e2', { max: w - 24 }); }],
    gipsschild: [260, 70, (c, w, h) => { voll(c, w, h, '#2f6f5e'); schrift(c, 'ТРАВМПУНКТ', w / 2, h / 2, 32, '#f6f2e2', { max: w - 20 }); }],
    monitor: [256, 180, (c, w, h) => { voll(c, w, h, '#0f1c1a'); strich(c, '#5fe08a', 3, [[0, 80], [40, 80], [52, 80], [60, 40], [68, 112], [76, 80], [130, 80], [142, 64], [156, 80], [196, 80], [204, 36], [212, 112], [220, 80], [w, 80]]);
        schrift(c, '♥ 72', 60, 140, 32, '#5fe08a'); schrift(c, '120/80', 188, 140, 28, '#f0c848'); }],
    plakatmyt: [200, 260, (c, w, h) => { voll(c, w, h, '#e8f1f6'); schrift(c, 'Мойте руки!', w / 2, 34, 24, '#1f4f8a', { max: w - 12 });
        c.fillStyle = '#eec3a2'; c.beginPath(); c.ellipse(80, 150, 34, 52, 0.5, 0, 7); c.fill(); c.beginPath(); c.ellipse(120, 150, 34, 52, -0.5, 0, 7); c.fill();
        const r = zufall(4); for (let i = 0; i < 26; i++) kreis(c, 50 + r() * 100, 100 + r() * 100, 5 + r() * 10, 'rgba(255,255,255,.85)'); schrift(c, '20 секунд', w / 2, 232, 22, '#333'); }],
    schrift_skoraya: [384, 62, (c, w, h) => { voll(c, w, h, '#ffffff'); schrift(c, 'СКОРАЯ ПОМОЩЬ', w / 2, h / 2, 40, '#c22f24', { max: w - 14, font: 'Arial', dick: 800 }); }],
    nummer: [100, 62, (c, w, h) => { voll(c, w, h, '#ffffff'); schrift(c, '103', w / 2, h / 2, 46, '#c22f24', { font: 'Arial', dick: 800 }); }],
    karteikarte: [130, 169, (c, w, h) => { voll(c, w, h, '#fbf8ee'); schrift(c, 'КАРТА ПАЦИЕНТА', w / 2, 18, 12, '#222', { max: w - 8 }); for (let i = 0; i < 9; i++) { c.fillStyle = '#8f8f8a'; c.fillRect(12, 36 + i * 13, i % 3 === 2 ? 60 : 104, 2); } }],
    bildschirm: [256, 176, (c, w, h) => { voll(c, w, h, '#dce7f2'); voll(c, w, 30, '#2f6f5e'); schrift(c, 'Регистрация', 12, 16, 18, '#fff', { mitte: false });
        const r = zufall(9); for (let i = 0; i < 7; i++) { c.fillStyle = '#5c6a7a'; c.fillRect(14, 46 + i * 17, 50 + r() * 170, 5); } }],
    kalender: [160, 200, (c, w, h) => { voll(c, w, h, '#fbf8ee'); voll(c, w, 46, '#2f6f5e'); schrift(c, 'ДЕКАБРЬ', w / 2, 25, 22, '#fff', { max: w - 10 }); schrift(c, '26', w / 2, 110, 78, '#222'); schrift(c, 'суббота', w / 2, 172, 22, '#666', { dick: 400 }); }],
};
