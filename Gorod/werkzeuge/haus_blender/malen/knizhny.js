// Maltafel der Buchhandlung „Кот учёный“: Schilder, Buchumschläge, Zeitschriften, Ansichtskarten, Landkarte, aufgeschlagenes Buch, drei Dichterbildnisse.
const GROESSE = 1024;

function schild(text, breit, grund = '#2f4a3c', tinte = '#f4ead0') {
    return [breit, 58, (c, w, h) => { voll(c, w, h, grund); c.strokeStyle = '#c9a85a'; c.lineWidth = 4; c.strokeRect(4, 4, w - 8, h - 8); schrift(c, text, w / 2, h / 2 + 1, 31, tinte, { font: 'Georgia, serif', max: w - 26 }); }];
}
// Umschlag: Grund, Titel (ein bis zwei Zeilen) und ein kleines Bild
function umschlag(grund, tinte, zeilen, motiv, b = 96, hh = 128) {
    return [b, hh, (c, w, h) => {
        voll(c, w, h, grund);
        c.fillStyle = 'rgba(0,0,0,.22)'; c.fillRect(0, 0, 6, h);
        c.strokeStyle = tinte; c.lineWidth = 2; c.strokeRect(10, 6, w - 16, h - 12);
        zeilen.forEach((z, i) => schrift(c, z, w / 2 + 3, 24 + i * 19, 16, tinte, { font: 'Georgia, serif', max: w - 22 }));
        motiv && motiv(c, w / 2 + 3, h * 0.7, w * 0.3);
    }];
}
const stern = (f) => (c, x, y, r) => { const p = []; for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, s = i % 2 ? r * 0.42 : r; p.push([x + s * Math.cos(a), y + s * Math.sin(a)]); } form(c, f, p); };
const katze = (f, auge = '#f2c53d') => (c, x, y, r) => {
    c.fillStyle = f; c.beginPath(); c.ellipse(x, y + r * 0.35, r * 0.75, r * 0.8, 0, 0, 7); c.fill();
    kreis(c, x, y - r * 0.5, r * 0.52, f); form(c, f, [[x - r * 0.5, y - r * 0.65], [x - r * 0.45, y - r * 1.25], [x - r * 0.1, y - r * 0.95]]); form(c, f, [[x + r * 0.5, y - r * 0.65], [x + r * 0.45, y - r * 1.25], [x + r * 0.1, y - r * 0.95]]);
    kreis(c, x - r * 0.2, y - r * 0.55, r * 0.11, auge); kreis(c, x + r * 0.2, y - r * 0.55, r * 0.11, auge);
    strich(c, f, r * 0.2, [[x + r * 0.6, y + r * 0.9], [x + r * 1.1, y + r * 0.6], [x + r, y - r * 0.1]]);
};
const baeumchen = (c, x, y, r) => { strich(c, '#6a4628', r * 0.2, [[x, y + r], [x, y]]); kreis(c, x, y - r * 0.15, r * 0.7, '#4f8a3f'); kreis(c, x - r * 0.45, y + r * 0.15, r * 0.45, '#5f9a48'); kreis(c, x + r * 0.45, y + r * 0.15, r * 0.45, '#46793a'); };
const rose = (c, x, y, r) => blume(c, x, y, r, '#f3d0d0', '#b8323c');
const haeuschen = (c, x, y, r) => { c.fillStyle = '#f0e2c4'; c.fillRect(x - r * 0.8, y - r * 0.2, r * 1.6, r); form(c, '#a8402f', [[x - r, y - r * 0.2], [x, y - r], [x + r, y - r * 0.2]]); c.fillStyle = '#4a6a8a'; c.fillRect(x - r * 0.5, y + r * 0.1, r * 0.35, r * 0.35); c.fillRect(x + r * 0.15, y + r * 0.1, r * 0.35, r * 0.35); };
const globus = (c, x, y, r) => { kreis(c, x, y, r, '#5b93c4'); c.fillStyle = '#7fae55'; c.beginPath(); c.ellipse(x - r * 0.25, y - r * 0.2, r * 0.45, r * 0.3, 0.5, 0, 7); c.fill(); c.beginPath(); c.ellipse(x + r * 0.35, y + r * 0.3, r * 0.3, r * 0.42, -0.3, 0, 7); c.fill(); };
const zahlen = (c, x, y, r) => schrift(c, '2+2', x, y, r * 0.9, '#f6f2e2', { font: 'Georgia, serif' });
const abc = (c, x, y, r) => { schrift(c, 'АБВ', x, y, r * 0.85, '#d8433a', { font: 'Georgia, serif' }); };

function zeitschrift(name, grund, motiv, unter) {
    return [92, 122, (c, w, h) => {
        voll(c, w, h, grund); c.fillStyle = '#fff'; c.fillRect(0, 0, w, 30);
        schrift(c, name, w / 2, 16, 19, '#b8323c', { max: w - 8 });
        motiv(c, w / 2, h * 0.58, w * 0.27);
        c.fillStyle = 'rgba(255,255,255,.9)'; c.fillRect(6, h - 26, w - 12, 18); schrift(c, unter, w / 2, h - 17, 11, '#23304a', { max: w - 18 });
    }];
}

// Stilisierte Bildnisse, frei gemalt
function bildnis(art) {
    return [128, 165, (c, w, h) => {
        voll(c, w, h, art.grund);
        const x = w / 2, y = h * 0.42, r = w * 0.21;
        if (art.hinten) { c.fillStyle = art.haar; c.beginPath(); c.ellipse(x, y + r * 0.2, r * 1.3, r * 1.45, 0, 0, 7); c.fill(); }
        c.fillStyle = art.kleid; c.beginPath(); c.ellipse(x, h * 1.02, w * 0.42, h * 0.32, 0, 0, 7); c.fill();
        c.fillStyle = art.haut; c.fillRect(x - r * 0.33, y + r * 0.6, r * 0.66, r * 1.0); c.beginPath(); c.ellipse(x, y, r, r * 1.22, 0, 0, 7); c.fill();
        if (art.kragen) { form(c, '#f7f3e8', [[x - r * 0.75, y + r * 1.55], [x - r * 0.05, y + r * 1.75], [x - r * 0.45, y + r * 2.25]]); form(c, '#f7f3e8', [[x + r * 0.75, y + r * 1.55], [x + r * 0.05, y + r * 1.75], [x + r * 0.45, y + r * 2.25]]); }
        c.fillStyle = art.haar;
        if (art.locken) { for (let i = 0; i < 11; i++) { const a = Math.PI * (0.98 + i * 0.104); kreis(c, x + r * 1.02 * Math.cos(a), y + r * 1.15 * Math.sin(a), r * 0.34, art.haar); } [-1, 1].forEach(s => { for (let i = 0; i < 4; i++) kreis(c, x + s * r * (0.96 - i * 0.04), y + r * (0.05 + i * 0.24), r * 0.2, art.haar); }); }
        else if (art.pony) { c.beginPath(); c.ellipse(x, y - r * 0.62, r * 1.1, r * 0.82, 0, Math.PI, 0); c.fill(); c.fillRect(x - r * 0.98, y - r * 0.68, r * 1.96, r * 0.36); [-1, 1].forEach(s => c.fillRect(x + s * r * 1.04 - r * 0.14, y - r * 0.6, r * 0.28, r * 1.35)); }
        else { c.beginPath(); c.ellipse(x, y - r * 0.6, r * 1.06, r * 0.8, 0, Math.PI, 0); c.fill(); }
        [-1, 1].forEach(s => { kreis(c, x + s * r * 0.38, y - r * 0.02, r * 0.1, '#33241a'); strich(c, art.haar, r * 0.08, [[x + s * r * 0.18, y - r * 0.27], [x + s * r * 0.55, y - r * 0.3]]); });
        strich(c, '#a9745c', r * 0.09, [[x, y], [x - r * 0.1, y + r * 0.45], [x + r * 0.06, y + r * 0.5]]);
        c.strokeStyle = '#9c4038'; c.lineWidth = r * 0.1; c.beginPath(); c.arc(x, y + r * 0.55, r * 0.26, 0.4, Math.PI - 0.4); c.stroke();
        if (art.bart) { c.fillStyle = art.haar; c.beginPath(); c.moveTo(x - r * 0.5, y + r * 0.72); c.quadraticCurveTo(x, y + r * 0.62, x + r * 0.5, y + r * 0.72); c.quadraticCurveTo(x, y + r * 1.75, x - r * 0.5, y + r * 0.72); c.fill(); strich(c, art.haar, r * 0.14, [[x - r * 0.42, y + r * 0.66], [x, y + r * 0.58], [x + r * 0.42, y + r * 0.66]]); }
        if (art.zwicker) { c.strokeStyle = '#2a2a30'; c.lineWidth = r * 0.07; [-1, 1].forEach(s => { c.beginPath(); c.arc(x + s * r * 0.36, y, r * 0.24, 0, 7); c.stroke(); }); strich(c, '#2a2a30', r * 0.06, [[x - r * 0.12, y], [x + r * 0.12, y]]); strich(c, '#2a2a30', r * 0.04, [[x + r * 0.6, y], [x + r * 0.9, y + r * 1.6]]); }
        c.fillStyle = 'rgba(20,14,8,.75)'; c.fillRect(0, h - 22, w, 22); schrift(c, art.name, w / 2, h - 11, 15, '#f4ead0', { font: 'Georgia, serif', max: w - 10 });
    }];
}

function seite(c, x, y, zeilen, breit) { zeilen.forEach((z, i) => schrift(c, z, x, y + i * 19, 14, '#33261c', { font: 'Georgia, serif', max: breit })); }

function karte(grund, motiv, wort) {
    return [92, 66, (c, w, h) => { voll(c, w, h, '#fbf6ea'); c.fillStyle = grund; c.fillRect(5, 5, w - 10, h - 10); motiv(c, w / 2, h / 2 - 3, h * 0.27); schrift(c, wort, w / 2, h - 12, 11, '#fff', { max: w - 14 }); }];
}
const kuppeln = (c, x, y, r) => { [[-1, 0.2, '#3f8a5a'], [0, -0.4, '#c8423a'], [1, 0.2, '#3a6ab0']].forEach(([s, dy, f]) => { c.fillStyle = '#e8d4b0'; c.fillRect(x + s * r - r * 0.25, y + dy * r, r * 0.5, r * 1.6 - dy * r); c.fillStyle = f; c.beginPath(); c.ellipse(x + s * r, y + dy * r - r * 0.15, r * 0.42, r * 0.5, 0, 0, 7); c.fill(); strich(c, '#d8b24a', 2, [[x + s * r, y + dy * r - r * 0.6], [x + s * r, y + dy * r - r * 0.95]]); }); };

const FELDER = {
    laden: schild('КОТ УЧЁНЫЙ · КНИГИ', 470, '#5a2830'),
    proza: schild('ПРОЗА', 200),
    poeziya: schild('ПОЭЗИЯ', 200),
    slovari: schild('СЛОВАРИ И УЧЕБНИКИ', 300),
    detyam: schild('ДЕТЯМ', 190, '#c8632f', '#fff8ea'),
    karty: schild('КАРТЫ И ПУТЕВОДИТЕЛИ', 340),
    novinki: schild('НОВИНКИ', 210, '#b23a34', '#fff8ea'),
    kassa: schild('КАССА', 170),
    kants: schild('КАНЦТОВАРЫ', 250),
    zhurnaly: schild('ЖУРНАЛЫ', 210),

    u_roman: umschlag('#7a2b34', '#f2dfb0', ['РОМАН', 'о любви'], rose),
    u_stikhi: umschlag('#2c4a72', '#f4ead0', ['СТИХИ', 'о природе'], baeumchen),
    u_pushkin: umschlag('#3f6b52', '#f2e2b0', ['А. С.', 'ПУШКИН'], stern('#f2e2b0')),
    u_chekhov: umschlag('#9a6a2c', '#fbf0d4', ['А. П. ЧЕХОВ', 'Рассказы'], haeuschen),
    u_koshki: umschlag('#e8b04a', '#3a2418', ['НАШИ', 'КОШКИ'], katze('#3a2a20')),
    u_slovar: umschlag('#23456a', '#f4ead0', ['СЛОВАРЬ', 'русский –', 'немецкий']),
    u_uchebnik: umschlag('#3d7a5a', '#fbf4e0', ['МАТЕМАТИКА', 'учебник'], zahlen),
    u_azbuka: umschlag('#f4ead0', '#2c4a72', ['АЗБУКА'], abc),
    u_skazki: umschlag('#4a3a7a', '#f6e6b0', ['СКАЗКИ'], (c, x, y, r) => { stern('#f6e6b0')(c, x + r * 0.6, y - r * 0.8, r * 0.35); katze('#e88a3a', '#2a4a2a')(c, x - r * 0.15, y + r * 0.1, r * 0.85); }),
    u_atlas: umschlag('#27607a', '#f4ead0', ['АТЛАС', 'МИРА'], globus),
    u_gid: umschlag('#b8432f', '#fff4e0', ['МОСКВА', 'путеводитель'], kuppeln),
    u_kuhnya: umschlag('#e9dcc0', '#8a3a24', ['РУССКАЯ', 'КУХНЯ'], (c, x, y, r) => { kreis(c, x, y, r, '#8a3a24'); kreis(c, x, y, r * 0.8, '#c8463a'); kreis(c, x, y, r * 0.3, '#fbf4e0'); }),
    u_oblozhka: umschlag('#1f5a58', '#f6e2a8', ['ДОМ У', 'РЕКИ'], (c, x, y, r) => { c.fillStyle = '#4f8ab8'; c.fillRect(x - r * 1.3, y + r * 0.6, r * 2.6, r * 0.5); haeuschen(c, x, y - r * 0.1, r * 0.8); }, 128, 170),

    z_nauka: zeitschrift('НАУКА', '#2f4f74', globus, 'Космос рядом'),
    z_sad: zeitschrift('НАШ САД', '#a8c88a', rose, 'Розы весной'),
    z_murzik: zeitschrift('МУРЗИК', '#f2c85a', katze('#4a3020'), 'Для детей'),
    z_puteshestviya: zeitschrift('ПУТЬ', '#7fb4d8', baeumchen, 'На Байкал'),
    z_dom: zeitschrift('УЮТ', '#e8c0a8', haeuschen, 'Наш дом'),

    k_moskva: karte('#6a9ac8', kuppeln, 'МОСКВА'),
    k_kot: karte('#d8943a', katze('#2f2018'), 'ПРИВЕТ!'),
    k_les: karte('#8ab89a', baeumchen, 'ЛЕТО'),
    k_roza: karte('#c87a86', rose, 'С ПРАЗДНИКОМ'),

    karta: [384, 256, (c, w, h) => {
        voll(c, w, h, '#bcd8e8'); const r = zufall(12);
        form(c, '#e8dcb0', [[20, 70], [60, 40], [130, 55], [180, 30], [260, 45], [330, 35], [370, 70], [350, 120], [365, 170], [320, 160], [290, 200], [230, 180], [170, 200], [120, 170], [80, 190], [60, 150], [25, 130]]);
        for (let i = 0; i < 36; i++) { c.fillStyle = 'rgba(120,150,80,.35)'; c.beginPath(); c.ellipse(60 + r() * 270, 70 + r() * 90, 6 + r() * 16, 4 + r() * 8, r() * 3, 0, 7); c.fill(); }
        strich(c, '#5b93c4', 3, [[100, 70], [105, 110], [125, 140], [118, 175]]); strich(c, '#5b93c4', 3, [[220, 50], [210, 100], [225, 150], [215, 182]]);
        kreis(c, 92, 100, 6, '#b8323c'); schrift(c, 'Москва', 92, 118, 15, '#33261c', {});
        kreis(c, 74, 78, 4, '#33261c'); schrift(c, 'Санкт-Петербург', 96, 64, 12, '#33261c');
        kreis(c, 262, 160, 4, '#33261c'); schrift(c, 'озеро Байкал', 262, 144, 12, '#33261c');
        c.fillStyle = '#5b93c4'; c.beginPath(); c.ellipse(262, 172, 7, 20, 0.7, 0, 7); c.fill();
        schrift(c, 'РОССИЯ', w / 2 + 20, 100, 30, 'rgba(90,60,40,.75)', { font: 'Georgia, serif' });
        schrift(c, 'КАРТА', w / 2, h - 20, 20, '#23304a', {});
        c.strokeStyle = '#8a6a3a'; c.lineWidth = 6; c.strokeRect(3, 3, w - 6, h - 6);
    }],
    seiten: [384, 240, (c, w, h) => {
        voll(c, w, h, '#f6efdc'); for (let i = 0; i < 22; i++) { c.fillStyle = `rgba(120,90,50,${(i / 22 * 0.35).toFixed(3)})`; c.fillRect(w / 2 - 22 + i, 0, 1, h); c.fillRect(w / 2 + 21 - i, 0, 1, h); }
        schrift(c, 'А. С. Пушкин', 96, 24, 13, '#8a5a3a', { font: 'Georgia, serif' });
        seite(c, 96, 58, ['У лукоморья', 'дуб зелёный;', 'Златая цепь', 'на дубе том:', 'И днём и ночью', 'кот учёный', 'Всё ходит по цепи', 'кругом.'], 166);
        baeumchen(c, 288, 112, 62); strich(c, '#d8b24a', 4, [[238, 140], [262, 162], [300, 170], [340, 140]]); katze('#2f2620')(c, 250, 176, 26);
        schrift(c, '44', 96, h - 16, 12, '#8a6a4a'); schrift(c, '45', 288, h - 16, 12, '#8a6a4a');
    }],
    teppich: [300, 256, (c, w, h) => {
        voll(c, w, h, '#f0c86a'); c.fillStyle = '#c8502f'; c.fillRect(14, 14, w - 28, h - 28); c.fillStyle = '#4f86a8'; c.fillRect(30, 30, w - 60, h - 60);
        const l = 'АБВГДЕЖЗИКЛМ'; for (let i = 0; i < 12; i++) { const x = 68 + (i % 4) * 55, y = 72 + Math.floor(i / 4) * 56; kreis(c, x, y, 21, ['#f6efdc', '#f0c86a', '#e8988a'][i % 3]); schrift(c, l[i], x, y + 1, 24, '#3a2a40', {}); }
    }],
    pushkin: bildnis({ grund: '#c8b48a', haar: '#3a2418', haut: '#d8a880', kleid: '#2a2a32', locken: true, kragen: true, name: 'А. С. Пушкин' }),
    chekhov: bildnis({ grund: '#b8c0b4', haar: '#5a3e28', haut: '#e4b896', kleid: '#4a4038', bart: true, zwicker: true, kragen: true, name: 'А. П. Чехов' }),
    akhmatova: bildnis({ grund: '#b4bcc8', haar: '#1e1a1c', haut: '#ecc6a8', kleid: '#5a2a3a', pony: true, hinten: true, name: 'А. А. Ахматова' }),
    kalender: [110, 150, (c, w, h) => { voll(c, w, h, '#fbf6ea'); c.fillStyle = '#b23a34'; c.fillRect(0, 0, w, 34); schrift(c, 'ДЕКАБРЬ', w / 2, 18, 17, '#fff', {}); for (let i = 0; i < 31; i++) schrift(c, String(i + 1), 14 + (i % 7) * 13.6, 50 + Math.floor(i / 7) * 19, 10, i % 7 === 6 ? '#b23a34' : '#333'); }],
    plakat: [190, 256, (c, w, h) => { voll(c, w, h, '#f2e4c0'); schrift(c, 'ЧИТАЙ!', w / 2, 34, 40, '#b23a34', {}); baeumchen(c, w / 2, 110, 44); katze('#2f2620')(c, w / 2, 168, 30); schrift(c, 'Книга – лучший друг', w / 2, h - 24, 16, '#2c4a72', { font: 'Georgia, serif', max: w - 16 }); }],
};
// alles kleiner auf die Tafel legen (gezeichnet wird in den Maßen oben)
for (const id in FELDER) { const [b, h, f] = FELDER[id], k = 0.95; FELDER[id] = [Math.round(b * k), Math.round(h * k), (c) => { c.scale(k, k); f(c, b, h); }]; }
