// Maltafel der erfundenen Bank „Ла́сточка“: Schilder, Kurstafel, Wartenummern, Bildschirme, Geld, Papiere, Plakate.
const GROESSE = 1024;
const BLAU = '#1d4466', HELL = '#f4f1e6';

function schild(text, breit, grund = BLAU, tinte = '#ffffff') {
    return [breit, 54, (c, w, h) => { voll(c, w, h, grund); schrift(c, text, w / 2, h / 2 + 1, 30, tinte, { font: 'Arial, sans-serif', max: w - 22 }); }];
}
function schwalbe(c, x, y, r, f) {
    c.fillStyle = f; c.beginPath(); c.moveTo(x - r * 1.3, y - r * 0.6); c.quadraticCurveTo(x - r * 0.3, y - r * 0.55, x, y - r * 0.1); c.quadraticCurveTo(x + r * 0.3, y - r * 0.55, x + r * 1.3, y - r * 0.6);
    c.quadraticCurveTo(x + r * 0.55, y - r * 0.1, x + r * 0.2, y + r * 0.2); c.lineTo(x + r * 0.45, y + r * 0.9); c.lineTo(x, y + r * 0.45); c.lineTo(x - r * 0.45, y + r * 0.9); c.lineTo(x - r * 0.2, y + r * 0.2);
    c.quadraticCurveTo(x - r * 0.55, y - r * 0.1, x - r * 1.3, y - r * 0.6); c.fill();
}
function schein(betrag, grund, tinte) {
    return [150, 66, (c, w, h) => { voll(c, w, h, grund); c.strokeStyle = tinte; c.lineWidth = 3; c.strokeRect(6, 6, w - 12, h - 12); kreis(c, w * 0.72, h / 2, h * 0.27, 'rgba(255,255,255,.55)'); schwalbe(c, w * 0.72, h / 2, h * 0.18, tinte);
        schrift(c, String(betrag), w * 0.3, h * 0.45, 30, tinte, { font: 'Arial, sans-serif' }); schrift(c, 'рублей', w * 0.3, h * 0.78, 12, tinte); }];
}
function papier(titel, breit, hoch, extra) {
    return [breit, hoch, (c, w, h) => {
        voll(c, w, h, '#fbf9f1'); schrift(c, titel, w / 2, 16, 15, '#1d2a3a', { font: 'Arial, sans-serif', max: w - 12 }); strich(c, BLAU, 3, [[10, 28], [w - 10, 28]]);
        for (let y = 42; y < h - 40; y += 13) strich(c, '#9aa4ae', 2, [[12, y], [w - 12 - (y * 7 % 34), y]]);
        extra && extra(c, w, h);
    }];
}

const FELDER = {
    name: [430, 80, (c, w, h) => { voll(c, w, h, BLAU); schwalbe(c, 50, h / 2 - 2, 26, '#fff'); schrift(c, 'ЛАСТОЧКА БАНК', w / 2 + 34, h / 2 + 2, 38, '#ffffff', { font: 'Arial, sans-serif', max: w - 110 }); strich(c, '#e8b84a', 5, [[0, h - 3], [w, h - 3]]); }],
    kassa: schild('КАССА', 150),
    scheta: schild('СЧЕТА И КАРТЫ', 250),
    okno1: schild('ОКНО 1', 130, '#e8b84a', '#1d2a3a'),
    okno2: schild('ОКНО 2', 130, '#e8b84a', '#1d2a3a'),
    bankomat: schild('БАНКОМАТ', 200),
    kons: schild('КОНСУЛЬТАНТ', 250),
    talony: schild('ВОЗЬМИТЕ ТАЛОН', 270, '#e8b84a', '#1d2a3a'),
    kurs: [256, 180, (c, w, h) => {
        voll(c, w, h, '#101a24'); schrift(c, 'КУРС ВАЛЮТ', w / 2, 20, 22, '#ffd66a', { font: 'Arial, sans-serif' });
        const z = [['', 'покупка', 'продажа'], ['€ евро', '90,00', '95,00'], ['$ доллар', '80,00', '85,00'], ['¥ юань', '11,00', '12,00']];
        z.forEach((r, i) => r.forEach((t, k) => schrift(c, t, [52, 146, 214][k], 52 + i * 27, i ? 19 : 13, i ? '#9ef0a0' : '#8fb8d8', { font: 'Consolas, monospace', max: 90 })));
        schrift(c, 'учебные цифры – не настоящий курс', w / 2, h - 14, 11, '#8a98a6', { max: w - 16 });
    }],
    tablo: [230, 82, (c, w, h) => { voll(c, w, h, '#101a24'); schrift(c, 'А 018', 68, 34, 34, '#ff8a4a', { font: 'Consolas, monospace' }); schrift(c, '→ окно 1', 168, 36, 22, '#9ef0a0', { font: 'Consolas, monospace' }); schrift(c, 'следующий: А 019', w / 2, 68, 14, '#8fb8d8'); }],
    bildschirm: [192, 144, (c, w, h) => { voll(c, w, h, '#d8ecf8'); c.fillStyle = BLAU; c.fillRect(0, 0, w, 30); schrift(c, 'ЛАСТОЧКА', w / 2, 16, 17, '#fff'); schrift(c, 'Вставьте карту', w / 2, 56, 18, '#1d2a3a'); ['Наличные', 'Баланс', 'Перевод', 'Выход'].forEach((t, i) => { const x = 10 + (i % 2) * 92, y = 78 + Math.floor(i / 2) * 30; c.fillStyle = i === 3 ? '#b8463a' : '#3a7a5a'; c.fillRect(x, y, 80, 24); schrift(c, t, x + 40, y + 13, 12, '#fff'); }); }],
    monitor: [180, 116, (c, w, h) => { voll(c, w, h, '#e8eef2'); c.fillStyle = BLAU; c.fillRect(0, 0, w, 20); schrift(c, 'Счёт клиента', w / 2, 11, 12, '#fff'); for (let i = 0; i < 5; i++) { strich(c, '#8a98a6', 4, [[14, 36 + i * 15], [96, 36 + i * 15]]); strich(c, i % 2 ? '#3a7a5a' : '#b8463a', 4, [[128, 36 + i * 15], [164, 36 + i * 15]]); } }],
    r100: schein(100, '#d8c49a', '#6a4a2a'),
    r1000: schein(1000, '#a8d0c4', '#1d5a52'),
    r5000: schein(5000, '#e8b8a0', '#8a3a24'),
    chek: [70, 130, (c, w, h) => { voll(c, w, h, '#fdfcf6'); schrift(c, 'КВИТАНЦИЯ', w / 2, 14, 10, '#222', { max: w - 6 }); for (let y = 30; y < 100; y += 9) strich(c, '#777', 2, [[8, y], [w - 8 - (y * 5 % 20), y]]); schrift(c, 'ИТОГО 500 ₽', w / 2, 114, 9, '#222'); }],
    talon: [70, 90, (c, w, h) => { voll(c, w, h, '#fdfcf6'); schrift(c, 'ТАЛОН', w / 2, 16, 14, '#222'); schrift(c, 'А 018', w / 2, 46, 24, '#222', { font: 'Consolas, monospace' }); schrift(c, 'ждите', w / 2, 72, 12, '#444'); }],
    schyot: papier('ВЫПИСКА ПО СЧЁТУ', 160, 200, (c, w, h) => schrift(c, 'Остаток: 12 400 ₽', w / 2, h - 20, 14, '#1d2a3a', { max: w - 16 })),
    perevod: papier('ПЕРЕВОД', 160, 200, (c, w, h) => { schrift(c, 'Кому: ______', 66, h - 36, 13, '#1d2a3a'); schrift(c, 'Сумма: ______', 70, h - 16, 13, '#1d2a3a'); }),
    dogovor: papier('ДОГОВОР', 160, 200, (c, w, h) => { schrift(c, 'Подпись:', 40, h - 22, 13, '#1d2a3a'); strich(c, '#23408a', 2.5, [[74, h - 20], [86, h - 30], [92, h - 14], [104, h - 28], [114, h - 18], [126, h - 24], [146, h - 20]]); }),
    pasport: [90, 126, (c, w, h) => { voll(c, w, h, '#7a2b34'); schrift(c, 'ПАСПОРТ', w / 2, 24, 15, '#e8c46a', { max: w - 10 }); c.strokeStyle = '#e8c46a'; c.lineWidth = 2; c.beginPath(); c.arc(w / 2, h / 2 + 4, 20, 0, 7); c.stroke(); schwalbe(c, w / 2, h / 2 + 4, 13, '#e8c46a'); }],
    karte: [130, 82, (c, w, h) => { voll(c, w, h, '#2a7a8a'); schwalbe(c, w - 30, 24, 15, '#fff'); c.fillStyle = '#e8c46a'; c.fillRect(14, 28, 24, 18); schrift(c, 'ЛАСТОЧКА', 46, 14, 14, '#fff'); schrift(c, '0000 0000 0000 0000', w / 2, 62, 11, '#fff', { font: 'Consolas, monospace', max: w - 16 }); }],
    pinplakat: [190, 250, (c, w, h) => { voll(c, w, h, '#fbf3d8'); c.fillStyle = '#b8323c'; c.fillRect(0, 0, w, 50); schrift(c, 'ВНИМАНИЕ!', w / 2, 27, 26, '#fff', { max: w - 16 }); ['Никому', 'не говорите', 'ПИН-КОД!'].forEach((t, i) => schrift(c, t, w / 2, 86 + i * 34, i === 2 ? 30 : 24, i === 2 ? '#b8323c' : '#1d2a3a', { max: w - 16 })); c.strokeStyle = '#1d2a3a'; c.lineWidth = 6; c.strokeRect(w / 2 - 22, 188, 44, 36); c.beginPath(); c.arc(w / 2, 188, 15, Math.PI, 0); c.stroke(); schrift(c, 'Даже сотруднику банка', w / 2, h - 10, 11, '#444', { max: w - 10 }); }],
    vklad: [190, 250, (c, w, h) => { verlauf(c, w, h, '#2a6a8a', '#7ac0c8'); schrift(c, 'КОПИ НА МЕЧТУ', w / 2, 34, 24, '#fff', { max: w - 14 }); c.fillStyle = '#f2a8b0'; c.beginPath(); c.ellipse(w / 2, 140, 58, 44, 0, 0, 7); c.fill(); kreis(c, w / 2 + 52, 132, 22, '#f2a8b0'); kreis(c, w / 2 + 68, 136, 10, '#e88892'); kreis(c, w / 2 + 52, 124, 3, '#33222a'); form(c, '#f2a8b0', [[w / 2 + 36, 112], [w / 2 + 46, 90], [w / 2 + 58, 112]]); [-34, -12, 14, 34].forEach(dx => { c.fillStyle = '#e88892'; c.fillRect(w / 2 + dx - 6, 172, 13, 20); }); c.fillStyle = '#7a3a44'; c.fillRect(w / 2 - 14, 98, 28, 5); kreis(c, w / 2, 76, 16, '#f2c53d'); schrift(c, '₽', w / 2, 77, 18, '#8a5a10'); schrift(c, 'Вклад «Копилка»', w / 2, h - 24, 17, '#fff', { max: w - 14 }); }],
    flyer: [80, 112, (c, w, h) => { voll(c, w, h, '#fff'); c.fillStyle = '#e8b84a'; c.fillRect(0, 0, w, 40); schwalbe(c, w / 2, 20, 12, BLAU); schrift(c, 'КАРТЫ', w / 2, 56, 14, BLAU); for (let y = 70; y < 104; y += 9) strich(c, '#aab4bc', 2, [[10, y], [w - 10, y]]); }],
    flyer2: [80, 112, (c, w, h) => { voll(c, w, h, '#fff'); c.fillStyle = '#3a7a5a'; c.fillRect(0, 0, w, 40); schrift(c, '₽', w / 2, 22, 26, '#fff'); schrift(c, 'ВКЛАДЫ', w / 2, 56, 13, '#1d4a36'); for (let y = 70; y < 104; y += 9) strich(c, '#aab4bc', 2, [[10, y], [w - 10, y]]); }],
    kalender: [100, 140, (c, w, h) => { voll(c, w, h, '#fbf6ea'); c.fillStyle = BLAU; c.fillRect(0, 0, w, 32); schrift(c, 'ДЕКАБРЬ', w / 2, 17, 15, '#fff'); for (let i = 0; i < 31; i++) schrift(c, String(i + 1), 12 + (i % 7) * 12.6, 46 + Math.floor(i / 7) * 18, 9, i % 7 === 6 ? '#b23a34' : '#333'); }],
};
// alles etwas kleiner auf die Tafel legen (gezeichnet wird in den Maßen oben)
for (const id in FELDER) { const [b, h, f] = FELDER[id], k = 0.9; FELDER[id] = [Math.round(b * k), Math.round(h * k), (c) => { c.scale(k, k); f(c, b, h); }]; }
