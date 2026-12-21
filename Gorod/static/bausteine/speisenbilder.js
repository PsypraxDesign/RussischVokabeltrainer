// Küche – gemalte Bilder aller Geräte, Zutaten, Gerichte und Zusätze (Agent F).
//   Gorod.speise(id)        → SVG-Text (viewBox 0 0 100 100, ohne Schrift); unbekannte id → neutraler Teller
//   Gorod.speise.alle       → Liste aller ids
//   Gorod.speise.art(id)    → 'geraet' | 'zutat' | 'gericht' | 'zusatz'
// Einheitlicher gemalter Stil: weiche Verläufe, Glanzlichter, ein sanfter Bodenschatten, keine Umrisslinien.
// Jeder Aufruf vergibt neue Verlaufs-ids (viele Bilder stehen gleichzeitig auf einer Seite).
(function () {
    const G = window.Gorod = window.Gorod || {};
    let zaehler = 0;

    function maler() {
        const n = ++zaehler;
        let i = 0;
        const defs = [];
        const nid = () => `sp${n}_${++i}`;
        const stops = (a) => a.map((s, j) => Array.isArray(s)
            ? `<stop offset="${s[0]}" stop-color="${s[1]}"${s[2] != null ? ` stop-opacity="${s[2]}"` : ''}/>`
            : `<stop offset="${a.length < 2 ? 0 : +(j / (a.length - 1)).toFixed(3)}" stop-color="${s}"/>`).join('');
        const m = {
            defs,
            lin(a, d = 'v') {
                const q = nid(), [x1, y1, x2, y2] = { v: [0, 0, 0, 1], h: [0, 0, 1, 0], d: [0, 0, 1, 1], e: [1, 0, 0, 1], u: [0, 1, 0, 0] }[d];
                defs.push(`<linearGradient id="${q}" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}">${stops(a)}</linearGradient>`);
                return `url(#${q})`;
            },
            rad(a, cx = 0.38, cy = 0.3, r = 0.78) {
                const q = nid();
                defs.push(`<radialGradient id="${q}" cx="${cx}" cy="${cy}" r="${r}" fx="${cx}" fy="${cy}">${stops(a)}</radialGradient>`);
                return `url(#${q})`;
            },
            e: (cx, cy, rx, ry, f, ex = '') => `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="${f}" ${ex}/>`,
            c: (cx, cy, r, f, ex = '') => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${f}" ${ex}/>`,
            r: (x, y, w, h, f, rx = 0, ex = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${f}" ${ex}/>`,
            p: (d, f, ex = '') => `<path d="${d}" fill="${f}" ${ex}/>`,
            li: (x1, y1, x2, y2, c, w = 1, op = 1) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${c}" stroke-width="${w}" stroke-linecap="round" opacity="${op}"/>`,
            st: (d, c, w = 1, op = 1) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" opacity="${op}"/>`,
            g: (inh, tr) => `<g transform="${tr}">${inh}</g>`,
            gl: (cx, cy, rx, ry, rot = -30, op = 0.5) => `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="#fff" opacity="${op}" transform="rotate(${rot} ${cx} ${cy})"/>`,
            // weicher Bodenschatten
            sch(cx, cy, rx, ry) {
                return m.e(cx, cy, rx, ry == null ? rx * 0.2 : ry, m.rad([[0, '#3a2a1a', 0.42], [0.6, '#3a2a1a', 0.18], [1, '#3a2a1a', 0]], 0.5, 0.5, 0.5));
            },
            kug(cx, cy, r, c1, c2, c3) {
                return m.c(cx, cy, r, m.rad(c3 ? [c1, c2, c3] : [c1, c2])) + m.gl(cx - r * 0.34, cy - r * 0.4, r * 0.3, r * 0.17, -35, 0.5);
            },
            kugE(cx, cy, rx, ry, c1, c2, rot = 0, c3) {
                return `<g transform="rotate(${rot} ${cx} ${cy})">${m.e(cx, cy, rx, ry, m.rad(c3 ? [c1, c2, c3] : [c1, c2]))}${m.gl(cx - rx * 0.3, cy - ry * 0.4, rx * 0.3, ry * 0.17, -20, 0.45)}</g>`;
            },
            // Teller schräg von oben
            teller(cx, cy, rx, band = '#2d59a8') {
                const ry = rx * 0.4;
                return m.e(cx, cy + rx * 0.05, rx, ry, m.rad([[0, '#000', 0.0], [1, '#000', 0]])) +
                    m.e(cx, cy + 1.2, rx, ry, '#c9ced6') +
                    m.e(cx, cy, rx, ry, m.lin(['#ffffff', '#e9edf2'])) +
                    (band ? m.e(cx, cy, rx * 0.86, ry * 0.86, 'none', `stroke="${band}" stroke-width="${rx * 0.07}" opacity=".95"`) : '') +
                    m.e(cx, cy + ry * 0.04, rx * 0.66, ry * 0.66, m.lin(['#e8ecf1', '#fbfcfd']));
            },
            // Schüssel von der Seite/oben: Rand-Ellipse bei (cx, cy), Tiefe h
            schuessel(cx, cy, rx, h, inhalt, band = '#2d59a8') {
                const ry = rx * 0.3;
                return m.p(`M${cx - rx} ${cy} Q${cx - rx * 0.92} ${cy + h * 1.05} ${cx} ${cy + h} Q${cx + rx * 0.92} ${cy + h * 1.05} ${cx + rx} ${cy}Z`, m.lin(['#ffffff', '#e4e9ef', '#bcc6d2'], 'h')) +
                    (band ? m.p(`M${cx - rx * 0.97} ${cy + h * 0.3} Q${cx} ${cy + h * 0.3 + ry * 1.4} ${cx + rx * 0.97} ${cy + h * 0.3} L${cx + rx * 0.93} ${cy + h * 0.52} Q${cx} ${cy + h * 0.52 + ry * 1.5} ${cx - rx * 0.93} ${cy + h * 0.52}Z`, band, 'opacity=".95"') : '') +
                    m.e(cx, cy, rx, ry, m.lin(['#dfe4ea', '#ffffff'])) +
                    m.e(cx, cy + ry * 0.12, rx * 0.9, ry * 0.82, inhalt) +
                    m.e(cx - rx * 0.25, cy - ry * 0.2, rx * 0.35, ry * 0.2, '#fff', 'opacity=".18"');
            },
            dill(x, y, rot = 0, s = 1) {
                let t = m.st(`M0 0 L0 -14`, '#6aa83c', 0.9);
                for (let j = 0; j < 6; j++) {
                    const yy = -3 - j * 2.1, l = 4 + (j % 2) * 1.4;
                    t += m.li(0, yy, -l, yy - 3, '#5aa23c', 0.7) + m.li(0, yy, l, yy - 3, '#86c04a', 0.7) + m.li(0, yy, 0, yy - 3.6, '#6bb040', 0.7);
                }
                return `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})">${t}</g>`;
            },
            // Löffel (Silber) von (x,y) Richtung rot
            loeffel(x, y, rot, s = 1) {
                return `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})">${m.r(-1.2, 0, 2.4, 22, m.lin(['#aeb6c0', '#f4f7fa', '#9aa4af'], 'h'), 1.2)}${m.e(0, -4, 4.6, 6.4, m.lin(['#f3f6f9', '#aab3bd'], 'd'))}${m.e(-1, -5, 2.2, 3.6, '#fff', 'opacity=".55"')}</g>`;
            },
        };
        return m;
    }

    const K = '#2d59a8', KD = '#1d3f82';
    const B = {};                   // id → (m) => SVG-Inhalt
    const ART = {};
    const reg = (art, ids) => ids.split(' ').forEach(i => { ART[i] = art; });
    reg('geraet', 'kholodilnik plita dukhovka mikrovolnovka rakovina chainik kastryulya skovoroda kryshka nozh doska tyorka lozhka vilka tarelka miska polovnik venchik skalka durshlag stakan chashka vesy taymer chasy salfetka stol samovar butylka fartuk polotentse');
    reg('zutat', 'svyokla kapusta kartofel morkov luk chesnok pomidor ogurets solyony_ogurets goroshek ukrop griby yabloko limon yagody yaytso moloko smetana tvorog kvas maslo rast_maslo mayonez muka grechka sakhar sol perets lavr tomat_pasta myaso farsh kolbasa khleb myod varenye drozhzhi');
    reg('gericht', 'borshch shchi okroshka pelmeni bliny syrniki olivye vinegret kotlety kasha pirozhki kompot');
    reg('zusatz', 'ryba kuritsa syr orekhi ris makarony banan apelsin shokolad tort konfety chay kofe sok voda morozhenoe salat sup sousiski chipsy limonad yogurt fasol testo');

    // ================================================================ GERÄTE
    B.kholodilnik = m => m.sch(50, 93, 28) +
        m.r(28, 90, 6, 3, '#555c66', 1) + m.r(66, 90, 6, 3, '#555c66', 1) +
        m.r(28, 6, 44, 84, m.lin(['#fbfcfd', '#e3e8ee', '#c4ccd6'], 'h'), 3.5) +
        m.r(28, 6, 44, 84, 'none', 3.5, 'stroke="#aab5c1" stroke-width=".7"') +
        m.r(28.5, 36, 43, 1.6, '#9aa6b3') +
        m.r(33, 14, 3.2, 16, m.lin(['#8d97a3', '#f1f4f7', '#8d97a3'], 'h'), 1.6) + m.r(33, 44, 3.2, 28, m.lin(['#8d97a3', '#f1f4f7', '#8d97a3'], 'h'), 1.6) +
        m.r(50, 14, 11, 7, '#c8382e', 1.2) + m.r(56, 22, 9, 6, '#f2c230', 1.2) + m.r(31, 7.5, 38, 4, '#fff', 2, 'opacity=".5"');

    B.plita = m => m.sch(50, 92, 32) +
        m.r(22, 44, 56, 46, m.lin(['#ffffff', '#e8ecf0', '#cfd6de'], 'h'), 2) +
        m.p('M20 34 L80 34 L84 24 L16 24Z', m.lin(['#4a4c52', '#26272b'])) +
        m.r(20, 34, 60, 10, m.lin(['#2c2d31', '#1a1b1e']), 1.5) +
        m.e(34, 29, 9, 3, '#0f1012') + m.e(34, 28.4, 7, 2.2, '#3a3c42') + m.e(66, 29, 9, 3, '#0f1012') + m.e(66, 28.4, 7, 2.2, '#3a3c42') +
        [30, 42, 54, 66].map(x => m.c(x, 39.5, 2.2, m.rad(['#f4f6f8', '#8a929c']))).join('') +
        m.r(27, 52, 46, 28, m.lin(['#383b44', '#12131a']), 3) + m.p('M29 54 L50 54 L40 78 L29 78Z', '#fff', 'opacity=".12"') +
        m.r(25, 49, 50, 2.6, m.lin(['#9aa4af', '#f4f7fa', '#9aa4af']), 1.3) + m.r(22, 82, 56, 7, '#c3cad3', 2);

    B.dukhovka = m => m.sch(50, 90, 36) +
        m.r(14, 14, 72, 74, m.lin(['#3b3d44', '#1d1e23'], 'd'), 5) +
        m.r(14, 14, 72, 74, 'none', 5, 'stroke="#52555e" stroke-width=".8"') +
        m.r(20, 20, 60, 12, '#2a2b30', 3) + [28, 40, 52, 64].map(x => m.c(x, 26, 3.4, m.rad(['#f4f6f8', '#7c8591']))).join('') + m.r(68, 23.5, 8, 5, '#d8382a', 1) + m.r(69, 24.5, 6, 1.2, '#ffb0a8', .6) +
        m.r(22, 38, 56, 44, m.lin(['#10121a', '#05060a']), 4) + m.p('M26 40 L52 40 L36 80 L26 80Z', '#7aa8d8', 'opacity=".16"') +
        m.r(22, 40, 56, 2.2, '#6c7480', 1, 'opacity=".4"') + m.r(26, 33.5, 48, 3, m.lin(['#a8b1bc', '#f6f8fa', '#8a939e']), 1.5) +
        m.e(36, 78, 8, 1.6, '#ff9a3a', 'opacity=".35"');

    B.mikrovolnovka = m => m.sch(50, 80, 42) +
        m.r(8, 30, 84, 48, m.lin(['#f6f8fa', '#dde2e8', '#c3cad3']), 5) +
        m.r(14, 36, 52, 36, m.lin(['#2a2d36', '#0c0d12']), 3.5) + m.p('M17 38 L44 38 L30 70 L17 70Z', '#8fb8e8', 'opacity=".18"') +
        m.e(40, 66, 15, 3.4, '#b8c2cc', 'opacity=".5"') + m.e(40, 65, 12, 2.4, '#e6ecf2', 'opacity=".4"') +
        m.r(70, 36, 18, 36, '#cdd3db', 3) + m.r(72, 38, 14, 7, '#0b1a22', 1.4) + m.r(73, 39.4, 8, 3.6, '#6fe0ff', .8) +
        [0, 1, 2, 3].map(j => m.r(73, 48 + j * 5.2, 12, 3.6, m.lin(['#f8fafc', '#b4bcc6']), 1.5)).join('') + m.r(72, 31.5, 18, 2, '#fff', 1, 'opacity=".6"') +
        m.r(14, 78, 6, 2.6, '#555c66', 1) + m.r(80, 78, 6, 2.6, '#555c66', 1);

    B.rakovina = m => m.sch(50, 91, 38) +
        m.r(16, 52, 68, 38, m.lin(['#e2b676', '#bf8a4c']), 2) + m.r(48.5, 56, 1.2, 32, '#8a5e30', .6, 'opacity=".6"') + m.c(44, 70, 1.6, '#e8d8b0') + m.c(55, 70, 1.6, '#e8d8b0') +
        m.p('M12 52 L88 52 L84 40 L16 40Z', m.lin(['#d4dae1', '#a4adb8'])) +
        m.p('M20 46 L66 46 L64 41 L22 41Z', m.lin(['#4c535c', '#8a929c'])) + m.e(43, 44.5, 22, 2.6, m.lin(['#59616b', '#2e343b'])) +
        m.st('M72 41 L72 20 Q72 12 62 12 L56 12 L56 18', m.lin(['#8d97a3', '#f4f7fa', '#8d97a3'], 'h'), 4.2) + m.c(72, 41, 3.2, '#9aa4af') +
        m.st('M72 41 L72 20 Q72 12 62 12 L56 12 L56 18', '#fff', 1, .55);

    B.chainik = m => m.sch(48, 90, 34) +
        m.p('M72 56 Q88 38 92 30 Q94 28 91 29 Q84 33 70 46Z', m.lin([K, KD], 'd')) +
        m.st('M26 54 Q18 20 52 18 Q72 20 70 50', m.lin(['#8d97a3', '#f1f4f7', '#8d97a3'], 'h'), 3.4) +
        m.p('M18 70 Q14 48 30 40 Q50 34 70 42 Q86 52 80 72 Q74 90 50 90 Q26 90 18 70Z', m.rad(['#5a8ae0', K, KD], 0.32, 0.3, 0.9)) +
        m.e(50, 40, 20, 6, m.lin([K, KD])) + m.p('M34 40 Q40 22 50 22 Q60 22 66 40Z', m.rad(['#5a8ae0', K, KD], 0.35, 0.25, 0.9)) + m.c(50, 21, 4.2, m.lin(['#f4f7fa', '#8d97a3'])) +
        [[34, 64, 4.4], [50, 76, 3.6], [62, 62, 4.8], [44, 52, 3.4], [70, 76, 2.8]].map(([x, y, r]) => m.e(x, y, r, r * 0.9, '#fff', 'opacity=".92"')).join('') +
        m.gl(30, 58, 5, 11, 12, 0.35);

    B.kastryulya = m => m.sch(50, 90, 40) +
        m.r(4, 44, 12, 6, m.lin(['#6a727c', '#323840']), 3) + m.r(84, 44, 12, 6, m.lin(['#6a727c', '#323840']), 3) +
        m.p('M17 40 L17 82 Q17 88 24 88 L76 88 Q83 88 83 82 L83 40Z', m.lin(['#8e97a2', '#f3f6f9', '#b9c1cb', '#6f7782'], 'h')) +
        m.e(50, 40, 33, 9.5, m.lin(['#dfe4ea', '#9aa3ae'])) + m.e(50, 41.5, 30, 7.6, m.lin(['#3a3f47', '#6a737e'])) + m.e(50, 43.5, 26, 5.2, m.lin(['#8fb8d8', '#5a8fb8'])) +
        m.e(42, 42, 8, 1.6, '#fff', 'opacity=".5"') + m.r(20, 52, 4, 30, '#fff', 2, 'opacity=".35"');

    B.kryshka = m => m.sch(50, 84, 42) +
        m.e(50, 70, 42, 10, m.lin(['#c8cfd8', '#6f7782'])) +
        m.p('M10 70 Q12 38 50 36 Q88 38 90 70 Q50 82 10 70Z', m.lin(['#c9d0d9', '#f7f9fb', '#9aa3ae'], 'd')) +
        m.p('M14 66 Q16 44 40 40 Q24 46 24 66Z', '#fff', 'opacity=".45"') +
        m.st('M10 70 Q50 82 90 70', '#6f7782', 1.2, .7) +
        m.r(46, 22, 8, 12, m.lin(['#2a2c30', '#555a62'], 'h'), 3) + m.e(50, 22, 9, 4, m.lin(['#6a6e76', '#25272b'])) + m.e(47, 21, 3, 1.2, '#fff', 'opacity=".5"');

    B.skovoroda = m => m.sch(46, 82, 40) +
        m.g(m.r(70, 55, 28, 7, m.lin(['#d3a06a', '#8a5a30']), 3.5) + m.r(66, 54, 8, 9, m.lin(['#4a4d54', '#1e2024']), 2), 'rotate(-12 70 58)') +
        m.p('M8 56 Q8 76 46 78 Q82 76 82 56Z', m.lin(['#2c2e34', '#0c0d10'], 'h')) +
        m.e(45, 56, 37, 15, m.lin(['#3a3d44', '#15161a'])) + m.e(45, 57, 33, 12.5, m.lin(['#16171b', '#2a2c32'])) +
        m.e(34, 54.5, 14, 2.6, '#fff', 'opacity=".14"') + m.e(45, 56, 37, 15, 'none', 'stroke="#6a6f78" stroke-width="1"');

    B.nozh = m => m.sch(50, 80, 38) + m.g(
        m.p('M-40 -4 L26 -6 Q38 -4 42 6 L-40 6Z', m.lin(['#f5f8fb', '#b9c2cc', '#7e8893'])) +
        m.p('M-40 -4 L26 -6 Q38 -4 42 6 L36 6 Q28 -2 -40 -1Z', '#fff', 'opacity=".5"') +
        m.p('M-40 6 L42 6', 'none', 'stroke="#6a737e" stroke-width=".8"') +
        m.r(-68, -5, 30, 11, m.lin(['#b8844a', '#5a3416']), 4.5) +
        [-62, -54, -46].map(x => m.c(x, 0.5, 1.4, '#e8e0d0')).join('') + m.r(-40, -6, 4, 13, m.lin(['#c8cfd8', '#7a838e']), 1),
        'translate(56 54) rotate(-16) scale(.74)');

    B.doska = m => m.sch(48, 80, 42) +
        m.p('M8 66 L22 40 L90 40 L82 70Z', m.lin(['#e2b676', '#c08c50'], 'd')) +
        m.p('M8 66 L82 70 L82 76 L8 72Z', m.lin(['#b8823f', '#7a5028'])) + m.p('M82 70 L90 40 L90 45 L82 76Z', '#9a6a36') +
        m.st('M24 48 L70 49', '#a8743a', 0.9, .5) + m.st('M18 56 L66 58', '#a8743a', 0.9, .45) + m.st('M14 62 L74 64', '#a8743a', 0.9, .4) +
        m.e(26, 52, 4.4, 2, '#7a5028', 'opacity=".75"') + m.p('M14 68 Q44 72 78 68 L78 69 Q44 74 14 70Z', '#fff', 'opacity=".3"') +
        m.e(64, 52, 9, 3.4, m.rad(['#f06a4a', '#c8281c'])) + m.e(64, 51, 6, 2, '#ffc0a8', 'opacity=".6"');

    B.tyorka = m => m.sch(50, 90, 28) +
        m.p('M28 88 L72 88 L58 22 L42 22Z', m.lin(['#8a929c', '#f6f8fa', '#8a929c'], 'h')) +
        m.p('M72 88 L80 84 L62 20 L58 22Z', m.lin(['#5a626c', '#8a929c'])) +
        Array.from({ length: 12 }, (_, j) => { const row = Math.floor(j / 3), col = j % 3, y = 78 - row * 15, hw = (y - 22) * 0.2; return m.e(50 + (col - 1) * hw * 0.55, y, 2.2, 1.4, '#3c434b'); }).join('') +
        m.st('M44 22 Q50 4 56 22', m.lin(['#2a2c30', '#6a6e76'], 'h'), 3.6) + m.p('M33 80 L44 80 L40 26 L42 24Z', '#fff', 'opacity=".25"');

    B.lozhka = m => m.sch(50, 86, 36) + m.g(
        m.p('M-8 -4.4 Q-12 -2 -8 2 L14 3.4 L44 2.4 Q47 0 44 -2.4 L14 -3.4Z', m.lin(['#e8edf2', '#6f7a86']), 'stroke="#6f7a86" stroke-width=".7"') +
        m.e(-22, 0, 22, 12.4, m.lin(['#eef2f6', '#7f8995'], 'd'), 'stroke="#6f7a86" stroke-width=".9"') + m.e(-23, 0, 18, 8.8, m.lin(['#808b97', '#d8dee5'], 'd')) + m.e(-30, -3, 8, 2.8, '#fff', 'opacity=".6"'),
        'translate(54 50) rotate(-28)');

    B.vilka = m => m.sch(50, 86, 36) + m.g(
        m.p('M-2 -3 L44 -1.8 Q46 0 44 1.8 L-2 3Z', m.lin(['#e8edf2', '#6f7a86']), 'stroke="#6f7a86" stroke-width=".7"') +
        m.p('M-30 -9 Q-34 -9 -34 -7 L-34 7 Q-34 9 -30 9 L-12 9 L-2 3 L-2 -3 L-12 -9Z', m.lin(['#eef2f6', '#7f8995'], 'd'), 'stroke="#6f7a86" stroke-width=".7"') +
        [-7.2, -2.4, 2.4, 7.2].map(y => m.r(-62, y - 1.5, 32, 3, m.lin(['#eef2f6', '#7f8995']), 1.5, 'stroke="#6f7a86" stroke-width=".5"')).join('') + m.e(-20, -3, 9, 2, '#fff', 'opacity=".5"'),
        'translate(60 50) rotate(-28) scale(.86)');

    B.tarelka = m => m.sch(50, 78, 44) + m.teller(50, 56, 42) +
        [0, 1, 2, 3, 4, 5, 6, 7].map(j => { const a = j * Math.PI / 4; return m.e(50 + Math.cos(a) * 18, 56 + Math.sin(a) * 7.2, 2.3, 1.2, K, 'opacity=".8"'); }).join('') +
        m.e(50, 56, 5.6, 2.2, K, 'opacity=".8"') + m.e(36, 47, 18, 2.4, '#fff', 'opacity=".5"');

    B.miska = m => m.sch(50, 86, 42) + m.schuessel(50, 40, 40, 40, m.lin(['#cfd8e2', '#f2f5f8']), K) + m.e(50, 40, 40, 12, 'none', 'stroke="#fff" stroke-width="1" opacity=".6"');

    B.polovnik = m => m.sch(50, 86, 38) + m.g(
        m.st('M-50 0 Q-12 -1 16 -3', m.lin(['#6f7a86', '#e8edf2', '#6f7a86'], 'h'), 3.6) + m.c(-51, 0, 3.4, 'none', 'stroke="#6f7a86" stroke-width="1.8"') +
        m.p('M8 -3 Q8 -17 30 -17 Q52 -17 52 -3 Q52 15 30 16 Q8 15 8 -3Z', m.lin(['#f6f8fb', '#7f8995'], 'd'), 'stroke="#6f7a86" stroke-width=".8"') + m.e(30, -3, 19, 6.4, m.lin(['#59626d', '#bcc4cd'])) + m.e(24, -4.4, 9, 1.8, '#fff', 'opacity=".5"'),
        'translate(52 56) rotate(-20) scale(.8)');

    B.venchik = m => m.sch(50, 90, 24) +
        m.r(45, 54, 10, 34, m.lin(['#7a4a24', '#d09a60', '#7a4a24'], 'h'), 4) +
        m.r(44, 48, 12, 9, m.lin(['#8d97a3', '#f1f4f7', '#8d97a3'], 'h'), 3) +
        [0, 1, 2, 3, 4].map(j => m.e(50, 26, 4 + j * 4.4, 24, 'none', `stroke="${j % 2 ? '#c3cad3' : '#f4f7fa'}" stroke-width="1.5"`)).join('') + m.e(50, 26, 20, 24, 'none', 'stroke="#8d97a3" stroke-width=".6" opacity=".5"');

    B.skalka = m => m.sch(50, 78, 44) + m.g(
        m.r(-42, -8, 84, 16, m.lin(['#f3d2a0', '#d9a468', '#a8743a']), 7) + m.r(-70, -4.4, 30, 8.8, m.lin(['#e6bd86', '#a8743a']), 4.4) + m.r(40, -4.4, 30, 8.8, m.lin(['#e6bd86', '#a8743a']), 4.4) +
        m.r(-38, -6.6, 76, 3, '#fff', 1.5, 'opacity=".35"'),
        'translate(50 56) rotate(-14) scale(.7)');

    B.durshlag = m => m.sch(50, 90, 36) +
        m.r(4, 44, 14, 5, m.lin(['#c3cad3', '#6a727c']), 2.5) + m.r(82, 44, 14, 5, m.lin(['#c3cad3', '#6a727c']), 2.5) + m.r(36, 80, 28, 8, m.lin(['#a8b1bb', '#5a626c']), 2) +
        m.p('M12 38 Q16 84 50 86 Q84 84 88 38Z', m.lin(['#8e97a2', '#f3f6f9', '#8a929c'], 'h')) + m.e(50, 38, 38, 11, m.lin(['#dde2e8', '#7a838e'])) + m.e(50, 39.5, 34, 8.6, '#4a5058') +
        [[28, 56], [40, 62], [50, 68], [60, 62], [72, 56], [34, 70], [50, 78], [66, 70], [24, 46], [76, 46], [44, 52], [58, 52], [38, 44], [62, 44]].map(([x, y]) => m.e(x, y, 1.4, 1.8, '#3a4048')).join('');

    B.lopatka = m => m.sch(50, 86, 36) + m.g(
        m.r(-60, -3, 44, 6, m.lin(['#4a4c52', '#14151a']), 3) + m.p('M-16 -2 L-6 -3.6 L-6 3.6 L-16 2Z', m.lin(['#c3cad3', '#6a727c'])) +
        m.p('M-6 -3.6 L32 -14 L32 14 L-6 3.6Z', m.lin(['#f6f8fb', '#7f8995'], 'd'), 'stroke="#6f7a86" stroke-width=".7"') + [-8, -2.7, 2.7, 8].map(y => m.r(10, y - 0.9, 20, 1.8, '#4f5660', 0.9)).join('') + m.p('M-4 -3 L30 -12 L30 -9 L-4 -1Z', '#fff', 'opacity=".5"'),
        'translate(50 54) rotate(-22) scale(.78)');

    B.stakan = m => m.sch(50, 90, 26) +
        m.p('M26 14 L74 14 L68 86 Q50 91 32 86Z', m.lin(['#d4e8f0', '#f6fbfd', '#bcd6e2'], 'h'), 'opacity=".95"') +
        m.p('M28.4 40 L71.6 40 L68 86 Q50 91 32 86Z', m.lin(['#86c8ee', '#4fa2d6']), 'opacity=".9"') + m.e(50, 40, 21.6, 3.4, '#a8dcf6') +
        m.e(50, 14, 24, 4, m.lin(['#e8f3f8', '#b0cfdc'])) + m.e(50, 14.4, 21, 2.8, '#c6e2ee') +
        m.p('M34 18 L38 18 L40 84 L36 84Z', '#fff', 'opacity=".6"') + m.p('M60 18 L62 18 L58 84 L56 84Z', '#fff', 'opacity=".25"') +
        m.st('M42 20 L44 86', '#fff', 0.5, .4) + m.st('M52 20 L52 88', '#fff', 0.5, .3) + m.e(42, 62, 3, 3, '#fff', 'opacity=".35"') + m.e(58, 52, 2, 2, '#fff', 'opacity=".3"');

    B.chashka = m => m.sch(50, 88, 40) + m.teller(50, 74, 38, K) +
        m.st('M70 46 Q90 44 88 58 Q86 70 68 66', m.lin(['#fff', '#cfd6de'], 'h'), 5.2) +
        m.p('M24 38 Q24 72 50 74 Q76 72 76 38Z', m.lin(['#cfd6de', '#ffffff', '#c3ccd6'], 'h')) +
        m.p('M25 52 Q50 62 75 52 L75.6 59 Q50 69 24.6 59Z', K) +
        m.e(50, 38, 26, 7.6, m.lin(['#e4e9ef', '#ffffff'])) + m.e(50, 39.4, 23, 5.8, m.lin(['#8a4a26', '#4a2412'])) + m.e(42, 38, 8, 1.6, '#e0a070', 'opacity=".6"') +
        m.e(44, 36, 5, 1, '#fff', 'opacity=".5"');

    B.vesy = m => m.sch(50, 90, 42) +
        m.p('M10 62 L20 48 L80 48 L90 62 L90 82 Q90 88 84 88 L16 88 Q10 88 10 82Z', m.lin(['#fbfcfd', '#dfe4ea', '#bcc5d0'])) +
        m.p('M10 62 L20 48 L80 48 L90 62Z', m.lin(['#ffffff', '#e8ecf0'])) +
        m.c(50, 73, 11.5, m.lin(['#ffffff', '#cfd6de'])) + m.c(50, 73, 9, '#fff') + [0, 1, 2, 3, 4, 5, 6, 7].map(j => { const a = j * 0.75 - 2.6; return m.li(50 + Math.sin(a) * 7, 73 - Math.cos(a) * 7, 50 + Math.sin(a) * 8.6, 73 - Math.cos(a) * 8.6, '#3a4048', 0.9); }).join('') + m.li(50, 73, 56, 66, '#d8382a', 1.4) + m.c(50, 73, 1.4, '#3a4048') +
        m.r(46, 36, 8, 14, m.lin(['#8d97a3', '#f1f4f7', '#8d97a3'], 'h'), 2) +
        m.e(50, 32, 36, 9.5, m.lin(['#6a737e', '#c3cad3'])) + m.e(50, 30, 36, 9.5, m.lin(['#dde2e8', '#98a1ac'])) + m.e(50, 29.6, 31, 7, m.lin(['#a8b1bb', '#e8edf2'])) + m.e(38, 28, 11, 1.8, '#fff', 'opacity=".55"') +
        m.r(14, 58, 11, 5, '#2a2c30', 1.4) + m.r(15, 59, 7, 2.4, '#8fe0a8', .6);

    B.taymer = m => m.sch(50, 91, 32) +
        m.p('M30 88 L70 88 L66 82 L34 82Z', m.lin(['#3a3c42', '#18191c'])) +
        m.p('M14 52 Q14 20 50 18 Q86 20 86 52 Q86 84 50 84 Q14 84 14 52Z', m.rad(['#ff7a62', '#d8281c', '#8f1008'], 0.34, 0.28, 0.92)) +
        m.p('M42 18 Q38 8 46 10 Q50 14 50 18 Q50 12 58 8 Q62 12 56 18Z', m.lin(['#6bbf4a', '#2f7a2c'])) +
        m.c(50, 53, 24, m.rad(['#ffffff', '#e8ecf0'], .5, .4, .8)) + m.c(50, 53, 24, 'none', 'stroke="#9aa4af" stroke-width="1"') +
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map(j => { const a = j * Math.PI / 6; return m.li(50 + Math.sin(a) * 19, 53 - Math.cos(a) * 19, 50 + Math.sin(a) * 22, 53 - Math.cos(a) * 22, '#3a4048', j % 3 ? 1 : 1.8); }).join('') +
        m.li(50, 53, 62, 44, '#c8281c', 2.2) + m.c(50, 53, 2.6, '#3a4048') + m.gl(30, 36, 10, 5, -50, 0.5);

    B.chasy = m => m.sch(50, 92, 30) + m.r(34, 84, 32, 6, m.lin(['#a8743a', '#5a3416']), 2) +
        m.c(50, 48, 42, m.lin(['#c88a50', '#7a4a24'], 'd')) + m.c(50, 48, 36, m.rad(['#ffffff', '#f0ece0'], .5, .4, .8)) + m.c(50, 48, 36, 'none', 'stroke="#8a5a2c" stroke-width="1"') +
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map(j => { const a = j * Math.PI / 6; return m.li(50 + Math.sin(a) * 28.5, 48 - Math.cos(a) * 28.5, 50 + Math.sin(a) * 33, 48 - Math.cos(a) * 33, '#2a2c30', j % 3 ? 1.6 : 3); }).join('') +
        m.li(50, 48, 42, 29, '#2a2c30', 3.2) + m.li(50, 48, 72, 53, '#2a2c30', 2.2) + m.li(50, 48, 50, 76, '#c8281c', 0.9) + m.c(50, 48, 3, '#c8281c') + m.gl(32, 26, 14, 5, -40, 0.28);

    B.salfetka = m => m.sch(50, 84, 38) +
        m.g(m.r(-28, -28, 56, 56, m.lin(['#ffffff', '#e8e0d4']), 2) + m.r(-28, -28, 56, 56, 'none', 2, 'stroke="#d8cfc0" stroke-width=".8"'), 'translate(46 62) rotate(-14) scale(1 .52)') +
        m.g(m.r(-28, -28, 56, 56, m.lin(['#fffdf8', '#efe6d8']), 2) + m.r(-23, -23, 46, 46, 'none', 1, 'stroke="#c8382e" stroke-width="2.4"') + m.r(-17, -17, 34, 34, 'none', 1, 'stroke="#c8382e" stroke-width=".9" stroke-dasharray="2 2"') +
            m.c(0, 0, 6, '#c8382e') + [0, 1, 2, 3, 4, 5].map(j => m.e(Math.cos(j * 1.05) * 9, Math.sin(j * 1.05) * 9, 2.6, 1.4, '#c8382e', `transform="rotate(${j * 60} ${Math.cos(j * 1.05) * 9} ${Math.sin(j * 1.05) * 9})"`)).join(''),
        'translate(52 52) rotate(18) scale(1 .52)') +
        m.p('M24 58 L24 64 L52 76 L52 71Z', '#d8d0c0');

    // Dinge für „Tisch decken“, die keine Küchenwörter mit eigenem Bild waren
    B.butylka = m => m.sch(50, 92, 20) +
        m.p('M38 90 L38 44 Q38 34 45 28 L45 12 L55 12 L55 28 Q62 34 62 44 L62 90 Q50 94 38 90Z', m.lin(['#3f7a46', '#7fb884', '#2f6238'], 'h')) +
        m.r(44, 6, 12, 8, '#c8382e', 2) + m.r(38.5, 52, 23, 22, m.lin(['#fffdf6', '#ece2cc']), 1.5) +
        m.st('M42 60 L58 60', '#2d59a8', 1.6) + m.st('M42 66 L54 66', '#9aa4af', 1) +
        m.p('M41 40 L43.5 40 L43.5 86 L41 86Z', '#fff', 'opacity=".4"');
    B.fartuk = m => m.sch(50, 92, 30) +
        m.st('M38 18 Q50 2 62 18', '#c8382e', 3) +
        m.p('M36 18 L64 18 L66 40 L80 46 L76 90 Q50 96 24 90 L20 46 L34 40Z', m.lin(['#3d6cc0', '#2d59a8', '#1d3f82'], 'h')) +
        m.st('M20 46 L8 52', '#c8382e', 3) + m.st('M80 46 L92 52', '#c8382e', 3) +
        m.r(38, 56, 24, 18, '#f6f3ea', 3) + m.st('M38 61 L62 61', '#c8382e', 1.4) +
        m.st('M36 18 L64 18', '#f6f3ea', 2.4) + m.st('M25 86 Q50 92 75 86', '#f6f3ea', 2);
    B.polotentse = m => m.sch(50, 92, 28) +
        m.r(22, 12, 56, 5, m.lin(['#c9a15a', '#8f6a2a']), 2.5) +
        m.p('M28 15 L72 15 L72 84 L28 84Z', m.lin(['#ffffff', '#f1ece0', '#ddd5c4'], 'h')) +
        m.r(28, 62, 44, 4, '#c8382e') + m.r(28, 70, 44, 2, '#c8382e') + m.r(28, 26, 44, 2, '#c8382e') +
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map(j => m.st(`M${30 + j * 4} 84 L${30 + j * 4} 90`, '#d8cfc0', 1)).join('') +
        m.st('M50 15 L50 84', '#e6dfd0', 1, .7);

    B.stol = m => m.sch(50, 92, 40) +
        [[22, 60, 4, 30], [74, 60, 4, 30], [14, 54, 4, 36], [82, 54, 4, 36]].map(([x, y, w, h]) => m.r(x, y, w, h, m.lin(['#e2b676', '#a8743a'], 'h'), 1)).join('') +
        m.p('M8 52 L92 52 L84 30 L16 30Z', m.lin(['#f0cd94', '#cf9a5a'])) + m.p('M8 52 L92 52 L92 58 L8 58Z', m.lin(['#c08c50', '#8a5a30'])) +
        m.p('M24 49 L76 49 L72 36 L28 36Z', m.lin(['#e2483a', '#b8281c'])) + m.p('M24 49 L76 49 L76 54 L24 54Z', '#a01c12') +
        [0, 1, 2, 3, 4, 5, 6].map(j => m.li(30 + j * 7, 36, 26 + j * 8, 49, '#fff', 0.8, 0.5)).join('') + m.e(50, 42, 8, 3.4, '#fff', 'opacity=".9"') + m.e(50, 41.4, 6.4, 2.4, '#d8e4f4');

    B.samovar = m => m.sch(50, 92, 32) +
        m.r(36, 84, 28, 6, m.lin(['#c9972e', '#7a5418']), 2) + m.r(40, 80, 20, 5, m.lin(['#d8a83c', '#8a6420']), 2) +
        m.st('M18 54 Q6 54 8 44', m.lin(['#e8c060', '#8a6420'], 'h'), 3.4) + m.st('M82 54 Q94 54 92 44', m.lin(['#e8c060', '#8a6420'], 'h'), 3.4) +
        m.p('M38 80 Q22 74 20 58 Q20 40 34 32 L66 32 Q80 40 80 58 Q78 74 62 80Z', m.lin(['#a8741c', '#f6d878', '#e0b040', '#7a5014'], 'h')) +
        m.p('M30 38 Q26 48 26 60 Q28 70 36 76 Q30 60 30 38Z', '#fff', 'opacity=".28"') +
        m.p('M32 32 L68 32 L64 24 L36 24Z', m.lin(['#c9972e', '#f0cc68', '#8a6420'], 'h')) + m.r(40, 12, 20, 13, m.lin(['#a8741c', '#f6d878', '#7a5014'], 'h'), 3) + m.e(50, 12, 10, 3, m.lin(['#f6d878', '#a8741c'])) +
        m.p('M38 12 Q36 2 50 2 Q64 2 62 12Z', m.lin(['#ff7a62', '#c8281c'], 'd')) + m.c(50, 2.4, 2.2, '#f2c230') +
        m.p('M78 56 L90 54 L90 60 L78 62Z', m.lin(['#f6d878', '#8a6420'])) + m.c(92, 54, 3.4, '#2a2c30') +
        m.e(50, 56, 14, 4.2, 'none', 'stroke="#8a6420" stroke-width="1.2" opacity=".6"') + m.c(34, 58, 2, '#8a6420', 'opacity=".7"');

    // ================================================================ ZUTATEN
    const blatt = (m, x, y, l, rot, c1, c2) => m.g(m.p(`M0 0 Q${l * 0.35} ${-l * 0.28} ${l} 0 Q${l * 0.35} ${l * 0.28} 0 0Z`, m.lin([c1, c2], 'd')) + m.li(0, 0, l * 0.9, 0, '#a01a38', 0.8, 0.6), `translate(${x} ${y}) rotate(${rot})`);

    B.svyokla = m => m.sch(50, 92, 40) +
        m.st('M40 44 Q36 24 22 12', '#b01e3e', 2.2) + m.st('M44 42 Q46 22 46 6', '#b01e3e', 2.2) + m.st('M54 46 Q60 26 76 14', '#b01e3e', 2.2) +
        blatt(m, 22, 14, 18, -150, '#4f9a36', '#276a22') + blatt(m, 46, 7, 17, -88, '#5fae44', '#2f7a2c') + blatt(m, 76, 15, 18, -30, '#4f9a36', '#276a22') +
        m.p('M22 62 Q22 44 44 44 Q66 44 66 62 Q66 82 44 84 Q22 82 22 62Z', m.rad(['#d8468a', '#8a1f58', '#4a0a2c'], 0.34, 0.28, 0.95)) +
        m.p('M44 84 Q46 92 50 95', 'none', 'stroke="#5a1236" stroke-width="2" stroke-linecap="round"') + m.p('M68 66 Q68 56 78 56 Q88 58 86 68 Q84 80 76 80 Q68 78 68 66Z', m.rad(['#d8468a', '#8a1f58', '#4a0a2c'], 0.34, 0.28, 0.95)) +
        m.gl(32, 54, 5, 9, 18, 0.45) + m.e(44, 46, 5, 2, '#a02a68');

    B.kapusta = m => m.sch(50, 90, 36) +
        m.p('M10 56 Q8 34 24 22 Q50 8 76 22 Q92 36 90 58 Q86 82 50 88 Q14 82 10 56Z', m.rad(['#d6ecaa', '#8fc454', '#4f8f2c'], 0.4, 0.3, 0.95)) +
        m.p('M50 20 Q30 40 32 80 Q18 60 22 40 Q30 26 50 20Z', '#a8d472', 'opacity=".7"') + m.p('M50 20 Q70 40 68 80 Q82 60 78 40 Q70 26 50 20Z', '#a8d472', 'opacity=".7"') +
        m.st('M50 22 L50 86', '#e8f6c8', 1.8, .8) + m.st('M50 40 Q38 44 32 54', '#e8f6c8', 1, .7) + m.st('M50 40 Q62 44 68 54', '#e8f6c8', 1, .7) + m.st('M50 58 Q40 62 36 72', '#e8f6c8', 1, .6) + m.st('M50 58 Q60 62 64 72', '#e8f6c8', 1, .6) +
        m.gl(30, 38, 12, 6, -45, 0.35);

    B.kartofel = m => m.sch(50, 90, 40) +
        m.kugE(34, 60, 26, 19, '#e6c58a', '#a87838', -12, '#7a5222') + m.kugE(68, 56, 24, 18, '#dcb87a', '#9a6a30', 18, '#6e4a1e') + m.kugE(52, 74, 22, 14, '#e2c084', '#a07030', 4, '#74501e') +
        [[26, 56], [40, 66], [64, 50], [76, 62], [46, 76], [58, 74]].map(([x, y]) => m.e(x, y, 1.8, 1, '#6a4818', 'opacity=".8"')).join('');

    B.morkov = m => m.sch(50, 90, 40) +
        m.g(m.p('M-34 -7 Q-34 -2 -30 -1 L28 6 Q34 6 36 0 Q34 -6 28 -7Z', m.lin(['#ffa84a', '#e86a10', '#b8440a'])) + [-18, -6, 6, 18].map(x => m.li(x, -4, x + 1, 3, '#b8440a', 0.9, 0.55)).join(''), 'translate(46 66) rotate(-22) scale(1.05)') +
        m.g(m.p('M-34 -7 Q-34 -2 -30 -1 L28 6 Q34 6 36 0 Q34 -6 28 -7Z', m.lin(['#ffa84a', '#e86a10', '#b8440a'])) + [-18, -6, 6, 18].map(x => m.li(x, -4, x + 1, 3, '#b8440a', 0.9, 0.55)).join(''), 'translate(54 82) rotate(-10) scale(.95)') +
        [[-30, 20], [-14, 8], [2, 0], [-22, 30]].map(([a, b]) => m.g(m.p('M0 0 Q4 -12 0 -24 Q-6 -12 0 0Z', '#4f9a36'), `translate(80 50) rotate(${a + 60})`)).join('') +
        blatt(m, 76, 46, 22, -60, '#6bbf4a', '#2f7a2c') + blatt(m, 78, 48, 20, -20, '#5aae3c', '#2a6a24');

    B.luk = m => m.sch(50, 90, 36) +
        m.st('M50 18 Q48 8 54 2', '#d8c07a', 2) +
        m.p('M50 18 Q64 28 76 48 Q82 72 62 82 Q50 86 38 82 Q18 72 24 48 Q36 28 50 18Z', m.rad(['#f0c470', '#c8873a', '#8f5a1e'], 0.36, 0.3, 0.95)) +
        m.st('M50 20 Q40 50 44 84', '#8f5a1e', 1, .4) + m.st('M50 20 Q58 50 56 84', '#8f5a1e', 1, .4) + m.st('M50 20 Q32 46 34 78', '#8f5a1e', 1, .35) + m.st('M50 20 Q68 46 66 78', '#8f5a1e', 1, .35) +
        m.p('M42 82 L38 90 M48 84 L48 92 M54 84 L58 92', 'none', 'stroke="#b8a070" stroke-width="1" stroke-linecap="round"') + m.gl(36, 46, 5, 12, 16, 0.4);

    B.chesnok = m => m.sch(50, 90, 36) +
        m.st('M50 24 Q50 12 54 4', '#e8dcc0', 2.4) +
        m.p('M50 22 Q70 26 80 50 Q86 72 66 82 L34 82 Q14 72 20 50 Q30 26 50 22Z', m.rad(['#ffffff', '#efe4cc', '#c8b690'], 0.38, 0.3, 0.95)) +
        m.st('M50 22 Q38 50 40 82', '#c8b690', 1.1, .8) + m.st('M50 22 Q62 50 60 82', '#c8b690', 1.1, .8) + m.st('M50 22 Q28 50 28 76', '#c8b690', 1.1, .6) + m.st('M50 22 Q72 50 72 76', '#c8b690', 1.1, .6) +
        m.st('M44 84 L42 91 M50 84 L50 92 M56 84 L58 91', '#b8a880', 1, .8) + m.gl(32, 44, 5, 11, 20, 0.5) +
        m.p('M78 70 Q92 66 94 80 Q92 90 80 88 Q72 80 78 70Z', m.rad(['#fffaf0', '#e8dcc0', '#c0ae88'])) ;

    B.pomidor = m => m.sch(50, 90, 38) +
        m.kug(34, 62, 24, '#ff8070', '#d8281c', '#8a1208') + m.kug(70, 58, 19, '#ff8a78', '#e0301e', '#901a0c') +
        m.p('M34 40 L30 33 L36 36 L38 30 L40 37 L46 34 L40 41Z', '#3f8f2a') + m.p('M70 40 L67 34 L72 37 L74 32 L76 38 L81 36 L76 42Z', '#3f8f2a') + m.li(34, 38, 34, 32, '#2f6a22', 1.6);

    B.ogurets = m => m.sch(50, 88, 42) +
        m.g(m.p('M-40 0 Q-42 -9 -30 -10 L30 -10 Q42 -9 42 0 Q42 9 30 10 L-30 10 Q-42 9 -40 0Z', m.lin(['#5fae44', '#2f7a2a', '#1c5a1c'])) + m.p('M-34 -4 L36 -4', 'none', 'stroke="#a8d27a" stroke-width="2" stroke-linecap="round" opacity=".55"') +
            [-24, -10, 6, 20, 32].map((x, j) => m.e(x, (j % 2 ? 4 : -2), 1, 0.8, '#bfe090', 'opacity=".85"')).join('') + m.e(40, 0, 4, 6, '#9cc870') + m.p('M-34 -6 Q-10 -9 20 -7', 'none', 'stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".4"'), 'translate(50 56) rotate(-24) scale(.98)') +
        m.e(80, 80, 12, 6, m.lin(['#c8e8a0', '#8cc05a'])) + m.e(80, 79, 10, 4.6, '#e8f6c8') + m.e(80, 79, 4, 2, '#fff8d8') + m.e(80, 80, 12, 6, 'none', 'stroke="#2f7a2a" stroke-width="1.6"');

    B.solyony_ogurets = m => m.sch(50, 92, 30) +
        m.p('M24 28 Q22 30 22 36 L22 84 Q22 90 30 90 L70 90 Q78 90 78 84 L78 36 Q78 30 76 28Z', m.lin(['#d8e8b0', '#eef6d0', '#c8dc98'], 'h'), 'opacity=".95"') +
        [[32, 58, 4.8], [44, 64, 5], [56, 60, 5], [68, 66, 4.6], [38, 74, 4.6]].map(([x, y, w], j) => m.p(`M${x - w} ${y - 24 + j * 2} Q${x - w} ${y - 30 + j * 2} ${x} ${y - 30 + j * 2} Q${x + w} ${y - 30 + j * 2} ${x + w} ${y - 24 + j * 2} L${x + w} ${y + 16} Q${x + w} ${y + 22} ${x} ${y + 22} Q${x - w} ${y + 22} ${x - w} ${y + 16}Z`, m.lin(['#8aa43c', '#58741e', '#3a5214'], 'h'))).join('') +
        m.dill(60, 62, 18, 1.2) + m.dill(40, 84, -10, 1) + [[34, 44], [60, 48], [50, 52], [72, 56]].map(([x, y]) => m.c(x, y, 1, '#3a4a14')).join('') +
        m.r(20, 20, 60, 10, m.lin(['#f6d878', '#c9972e', '#8a6420'], 'h'), 3) + m.r(21, 18, 58, 4, m.lin(['#f6d878', '#8a6420']), 2) +
        m.p('M27 36 L30 36 L30 84 L27 84Z', '#fff', 'opacity=".5"') + m.p('M70 40 L72 40 L72 80 L70 80Z', '#fff', 'opacity=".25"');

    B.goroshek = m => m.sch(50, 80, 44) +
        m.p('M6 56 Q16 28 50 26 Q84 28 94 56 Q80 66 50 66 Q20 66 6 56Z', m.lin(['#6bbf4a', '#2f7a2c'])) + m.p('M10 56 Q22 34 50 32 Q78 34 90 56 Q78 62 50 62 Q22 62 10 56Z', m.lin(['#3f8a2c', '#7ac05a'])) +
        [0, 1, 2, 3, 4, 5].map(j => m.kug(22 + j * 11.2, 50 - Math.sin(j * 0.52) * 7 + 4, 6.2, '#d8f4a0', '#79c23c', '#3f8a2c')).join('') +
        m.kug(26, 78, 6, '#d8f4a0', '#79c23c', '#3f8a2c') + m.kug(42, 82, 6, '#d8f4a0', '#79c23c', '#3f8a2c') + m.kug(76, 76, 6, '#d8f4a0', '#79c23c', '#3f8a2c') + m.kug(60, 84, 5, '#d8f4a0', '#79c23c', '#3f8a2c') +
        m.st('M90 54 Q98 50 98 42', '#3f8a2c', 2);

    B.ukrop = m => {
        const D = { a: '', b: '', c: '', st: '' };
        [[-34, 52], [-14, 66], [6, 70], [24, 62], [40, 50]].forEach(([a, L]) => {
            const tx = 50 + Math.sin(a * Math.PI / 180) * L, ty = 86 - Math.cos(a * Math.PI / 180) * L;
            D.st += `M50 86L${tx.toFixed(1)} ${ty.toFixed(1)}`;
            for (let q = 0; q < 16; q++) {
                const f = 0.3 + q / 22, bx = 50 + (tx - 50) * f, by = 86 + (ty - 86) * f, l = 4 + (q % 4) * 1.2 + f * 5, k = 'abc'[q % 3];
                D[k] += `M${bx.toFixed(1)} ${by.toFixed(1)}l${-l.toFixed(1)} ${(-l * 0.8).toFixed(1)}M${bx.toFixed(1)} ${by.toFixed(1)}l${l.toFixed(1)} ${(-l * 0.8).toFixed(1)}M${bx.toFixed(1)} ${by.toFixed(1)}l${((q % 2 ? -1 : 1) * l * 0.3).toFixed(1)} ${(-l).toFixed(1)}`;
            }
        });
        return m.sch(50, 92, 22) + m.st(D.st, '#5a9a38', 1.4) + m.st(D.a, '#7ab840', 0.8) + m.st(D.b, '#5aa23c', 0.8) + m.st(D.c, '#96c850', 0.8) +
            m.e(50, 85, 6, 2.6, '#c8382e') + m.e(50, 85, 6, 2.6, 'none', 'stroke="#e8d8b0" stroke-width=".8"');
    };

    B.griby = m => m.sch(50, 90, 40) +
        m.p('M20 88 Q12 68 18 50 L40 50 Q46 68 40 88Z', m.lin(['#c8a874', '#f8ecd0', '#d8c090'], 'h')) +
        m.p('M-2 52 Q-4 24 28 18 Q56 18 62 40 Q64 54 34 54Z', m.rad(['#e0a868', '#8f5a2a', '#5a3414'], 0.36, 0.3, 0.95), 'transform="translate(2 4)"') + m.e(26, 28, 12, 3.4, '#fff', 'opacity=".3"') + m.p('M2 56 Q30 62 62 54 Q50 60 32 60 Q14 60 2 56Z', '#e8d8a0') +
        m.p('M62 90 Q56 74 60 62 L80 62 Q84 74 80 90Z', m.lin(['#c8a874', '#f8ecd0', '#d8c090'], 'h')) +
        m.p('M46 66 Q44 44 68 40 Q92 40 98 56 Q100 68 76 68Z', m.rad(['#d89a58', '#9a6a38', '#5a3414'], 0.36, 0.3, 0.95)) + m.e(68, 47, 9, 2.6, '#fff', 'opacity=".28"') + m.p('M46 68 Q70 74 98 66 Q86 72 72 72 Q56 72 46 68Z', '#e8d8a0');

    B.yabloko = m => m.sch(50, 90, 40) +
        m.p('M50 32 Q22 22 14 48 Q10 80 36 90 Q46 92 50 88 Q54 92 64 90 Q90 80 86 48 Q78 22 50 32Z', m.rad(['#ff8a70', '#d8301c', '#8a1208'], 0.34, 0.3, 0.95)) +
        m.p('M50 32 Q40 20 38 38 Q46 42 50 40Z', 'none') + m.st('M50 34 Q48 20 54 12', '#6a4a24', 2.6) + blatt(m, 52, 20, 16, -30, '#7ac05a', '#2f7a2c') +
        m.p('M62 44 Q76 50 76 66 Q70 56 62 52Z', '#f6c040', 'opacity=".45"') + m.gl(30, 54, 5, 12, 18, 0.5) + m.e(50, 34, 6, 2.4, '#5a1208', 'opacity=".5"');

    B.limon = m => m.sch(50, 88, 40) +
        m.p('M10 56 Q8 40 22 36 Q36 30 52 32 Q74 32 88 44 Q96 52 92 56 Q96 60 88 68 Q72 82 50 80 Q26 80 16 70 Q8 66 10 56Z', m.rad(['#fff6a0', '#f4d020', '#c8a410'], 0.36, 0.3, 0.95)) +
        m.c(9, 56, 3, '#e8c014') + m.c(93, 56, 3, '#e8c014') + blatt(m, 60, 36, 22, -50, '#6bbf4a', '#2f7a2c') + m.gl(30, 46, 10, 4, -20, 0.5) +
        [[26, 62], [48, 70], [66, 64], [38, 50], [74, 50], [58, 54]].map(([x, y]) => m.e(x, y, 0.8, 0.6, '#c8a410', 'opacity=".5"')).join('') +
        m.e(58, 84, 16, 5, '#f4d020') + m.e(58, 83.6, 13, 3.6, '#fff6b0') + [0, 1, 2, 3, 4, 5].map(j => m.li(58, 83.6, 58 + Math.cos(j * 1.05) * 12, 83.6 + Math.sin(j * 1.05) * 3.2, '#f4e060', 0.8, 0.8)).join('');

    B.yagody = m => m.sch(50, 90, 40) +
        m.p('M8 58 L92 58 L86 88 Q50 94 14 88Z', m.lin(['#e8c890', '#b8884a'], 'h')) + [0, 1, 2, 3, 4].map(j => m.li(12 + j * 2, 64 + j * 5, 90 - j * 2, 64 + j * 5, '#9a6a30', 0.8, 0.5)).join('') +
        [[24, 54], [40, 50], [58, 52], [74, 54], [32, 60], [66, 62]].map(([x, y], j) => m.kug(x, y, 6.4 - (j % 2), '#2a3a8a', '#1a2260', '#0c1038')).join('').slice(0, 0) +
        [[22, 52, 8], [40, 46, 9], [60, 50, 9], [78, 52, 8]].map(([x, y, r]) => m.p(`M${x - r} ${y - r * 0.4} Q${x} ${y - r * 1.1} ${x + r} ${y - r * 0.4} Q${x + r * 0.6} ${y + r} ${x} ${y + r * 1.3} Q${x - r * 0.6} ${y + r} ${x - r} ${y - r * 0.4}Z`, m.rad(['#ff7a70', '#d8182c', '#8a0a18'], 0.35, 0.3, 0.95)) + m.p(`M${x - r * 0.7} ${y - r * 0.5} L${x} ${y - r * 0.9} L${x + r * 0.7} ${y - r * 0.5} L${x} ${y - r * 0.2}Z`, '#3f8f2a')).join('') +
        [[30, 66], [50, 62], [68, 66], [44, 72]].map(([x, y]) => m.kug(x, y, 5, '#6a7ad0', '#2a3a8a', '#0c1038')).join('') + [[32, 54], [52, 58], [70, 60]].map(([x, y]) => m.kug(x, y, 3.2, '#ff8a90', '#c8182c', '#780a14')).join('');

    B.yaytso = m => m.sch(50, 90, 42) +
        m.kugE(30, 66, 17, 21, '#ffffff', '#ece4d4', -12, '#c8bca4') + m.kugE(70, 66, 17, 21, '#fff6ea', '#e0c8a0', 12, '#b8a07a') + m.kugE(50, 56, 18, 23, '#f6d6b0', '#d89c64', 0, '#a06a34') + m.gl(44, 42, 5, 9, 12, 0.5);

    B.moloko = m => m.sch(46, 90, 34) +
        m.p('M14 36 L52 36 L52 88 L14 88Z', m.lin(['#ffffff', '#e4ecf6'], 'h')) + m.p('M52 36 L66 30 L66 82 L52 88Z', m.lin(['#cfdced', '#a8bcd6'])) +
        m.p('M14 36 L26 12 L58 12 L66 30 L52 36Z', m.lin(['#ffffff', '#dbe6f4'], 'd')) + m.p('M26 12 L58 12 L56 8 L28 8Z', m.lin(['#e4ecf6', '#b8cae0'])) +
        m.r(14, 50, 38, 24, '#2a66b8') + m.c(33, 62, 8, '#fff') + m.p('M33 54 Q40 62 33 68 Q26 62 33 54Z', '#2a66b8') + m.r(14, 76, 38, 3, '#48a0e0') +
        m.r(14, 52, 38, 2, '#fff', 0, 'opacity=".4"') + m.p('M60 78 L60 66 Q60 62 72 62 L88 62 L90 78 Q90 90 76 90 Q62 90 60 78Z', m.lin(['#d4e8f0', '#f6fbfd'], 'h'), 'opacity=".95"') + m.e(75, 62, 15, 3, '#fff') +
        m.p('M62 70 L88 70 L88 78 Q86 88 76 88 Q64 88 62 78Z', '#fff', 'opacity=".95"') + m.e(75, 70, 13, 2.2, '#f0f6fc');

    B.smetana = m => m.sch(50, 90, 38) +
        m.p('M22 44 L78 44 L74 84 Q50 92 26 84Z', m.lin(['#ffffff', '#e8eef4', '#c9d3de'], 'h')) + m.p('M24 58 L76 58 L75 74 Q50 82 25 74Z', m.lin(['#d8404a', '#a8182a'])) +
        m.e(50, 44, 28, 7, m.lin(['#e0e6ee', '#ffffff'])) + m.e(50, 44, 24.5, 5.4, m.lin(['#fdfbf4', '#efe8d4'])) +
        m.p('M30 44 Q30 30 50 28 Q70 30 70 44 Q50 50 30 44Z', m.rad(['#ffffff', '#f6f1e0', '#d8d0b8'], 0.4, 0.3, 0.9)) + m.p('M40 30 Q44 18 50 14 Q56 18 58 30Z', m.rad(['#ffffff', '#f0ead8'], .4, .3, .9)) + m.c(50, 14, 2, '#fff') +
        m.p('M28 48 L32 48 L33 78 L29 76Z', '#fff', 'opacity=".5"') + m.e(40, 38, 6, 2, '#fff', 'opacity=".7"');

    B.tvorog = m => m.sch(50, 90, 40) +
        m.p('M8 40 L36 40 L36 82 L8 82Z', m.lin(['#ffffff', '#dfeaf4'], 'h')) + m.p('M36 40 L46 36 L46 78 L36 82Z', m.lin(['#c3d3e4', '#9ab4cc'])) + m.p('M8 40 L16 32 L46 32 L46 36 L36 40Z', m.lin(['#f4f8fc', '#d4e2f0'])) +
        m.r(8, 52, 28, 16, '#2f8fb8') + m.p('M16 60 Q22 50 28 60 Q22 66 16 60Z', '#fff') + m.r(8, 70, 28, 2.4, '#7fd0e8') +
        m.schuessel(70, 64, 26, 22, m.lin(['#ffffff', '#ece8d8']), K) +
        [[62, 62, 4.4], [72, 60, 5], [80, 63, 4], [66, 66, 4.2], [76, 67, 3.6], [70, 56, 3.4]].map(([x, y, r], j) => m.e(x, y, r, r * 0.7, m.rad(['#ffffff', '#ece8d2']))).join('');

    B.kvas = m => m.sch(50, 92, 28) +
        m.p('M36 92 Q30 90 30 84 L30 34 Q30 24 38 18 L42 12 L58 12 L62 18 Q70 24 70 34 L70 84 Q70 90 64 92Z', m.lin(['#8a4a10', '#e0903a', '#f6c070', '#b86a1c', '#6a3408'], 'h')) +
        m.r(42, 4, 16, 10, m.lin(['#ffffff', '#dfe4ea'], 'h'), 2) + m.r(42, 10, 16, 1.2, '#b8c0ca') + m.r(30, 40, 40, 34, m.lin(['#f6d48a', '#e0a040'], 'h')) + m.r(30, 40, 40, 3.4, '#c8381c') + m.r(30, 70.6, 40, 3.4, '#c8381c') +
        m.li(50, 70, 50, 44, '#6a3408', 1.4) + [0, 1, 2, 3, 4].map(q => m.e(46.6, 50 + q * 4.4, 1.8, 3.4, '#8a4a14', `transform="rotate(-26 46.6 ${50 + q * 4.4})"`) + m.e(53.4, 50 + q * 4.4, 1.8, 3.4, '#8a4a14', `transform="rotate(26 53.4 ${50 + q * 4.4})"`)).join('') + m.e(50, 44, 1.6, 3.4, '#8a4a14') +
        m.p('M33 30 L36 30 L36 86 L33 86Z', '#fff', 'opacity=".4"');

    B.maslo = m => m.sch(50, 88, 42) +
        m.p('M10 48 L62 48 L62 76 L10 76Z', m.lin(['#fff6c4', '#f3d870', '#dcb434'])) + m.p('M62 48 L86 38 L86 66 L62 76Z', m.lin(['#e8c444', '#b88a14'])) + m.p('M10 48 L34 38 L86 38 L62 48Z', m.lin(['#fffbe0', '#f8e890'])) +
        m.p('M10 48 L34 38 L56 38 L40 48 L40 76 L10 76Z', m.lin(['#ffffff', '#c8d0da'])) + m.p('M10 48 L34 38 L56 38 L40 48Z', m.lin(['#ffffff', '#e4e8ee'])) + m.p('M40 48 L56 38 L56 40 L40 50Z', '#9aa4af', 'opacity=".5"') +
        m.p('M10 58 L40 58 L40 64 L10 64Z', '#c9972e') + m.p('M10 58 L40 58 L40 60 L10 60Z', '#f0cc68') + m.p('M18 66 L32 66 L25 73Z', '#f6c830') +
        m.p('M50 80 L62 76 L90 76 L80 80Z', m.lin(['#fffbe0', '#f8e890'])) + m.p('M50 80 L80 80 L80 90 L50 90Z', m.lin(['#f8e27a', '#e0b838'])) + m.p('M80 80 L90 76 L90 86 L80 90Z', m.lin(['#e8c444', '#b88a14']));

    B.rast_maslo = m => m.sch(50, 92, 26) +
        m.p('M36 92 Q30 90 30 84 L30 44 Q30 34 38 28 Q42 24 42 14 L58 14 Q58 24 62 28 Q70 34 70 44 L70 84 Q70 90 64 92Z', m.lin(['#c8860c', '#ffd84a', '#ffee90', '#f0b018', '#a86a06'], 'h')) +
        m.r(41, 4, 18, 12, m.lin(['#2f7d3a', '#5ab058', '#2f7d3a'], 'h'), 2.4) + m.r(40, 12, 20, 3, '#1f5a2a', 1) +
        m.r(30, 48, 40, 30, m.lin(['#fff6c0', '#f6dc70'], 'h')) + m.c(50, 63, 8, '#8a5a1c') + [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(j => m.e(50 + Math.cos(j * 0.628) * 11.4, 63 + Math.sin(j * 0.628) * 11.4, 4, 2, '#f6b820', `transform="rotate(${j * 36} ${50 + Math.cos(j * 0.628) * 11.4} ${63 + Math.sin(j * 0.628) * 11.4})"`)).join('') + m.c(50, 63, 5.4, '#6a4010') +
        m.p('M33 36 L36 36 L36 88 L33 88Z', '#fff', 'opacity=".45"');

    B.mayonez = m => m.sch(50, 90, 36) +
        m.p('M24 38 L76 38 L80 84 Q80 90 72 90 L28 90 Q20 90 20 84Z', m.lin(['#fffbe0', '#f6eab0', '#e8d890'], 'h')) +
        m.p('M24 38 Q32 24 40 22 L60 22 Q68 24 76 38Z', m.lin(['#fffdf0', '#eadfa0'])) + m.r(40, 8, 20, 16, m.lin(['#e04a3a', '#a8281a'], 'h'), 3) + m.r(38, 6, 24, 5, m.lin(['#e8584a', '#b8301f']), 2) +
        m.r(20, 54, 60, 24, '#c8303a') + m.p('M20 54 L80 54 L80 58 L20 58Z', '#fff', 'opacity=".4"') + m.e(50, 66, 18, 8, '#fff6d8') + m.e(50, 66, 14, 5, '#f6e070') +
        m.p('M30 44 L34 44 L34 86 L30 86Z', '#fff', 'opacity=".5"');

    B.muka = m => m.sch(46, 90, 34) +
        m.p('M20 18 L66 18 L66 86 L20 86Z', m.lin(['#fffdf6', '#f0e6d0', '#d8cbb0'], 'h')) + m.p('M20 14 L66 14 L66 22 L20 22Z', m.lin(['#e8dcc0', '#c8b890'])) + m.li(22, 18, 64, 18, '#b8a880', 1, .8) +
        m.r(20, 46, 46, 22, m.lin(['#cf4a3a', '#a2281c'])) + [0, 1, 2].map(j => m.g(m.st('M0 10 L0 -10', '#f6d878', 1.2) + [0, 1, 2, 3, 4].map(q => m.e(-2.4, -8 + q * 3.6, 1.2, 2.4, '#f6d878', 'transform="rotate(-24 -2.4 ' + (-8 + q * 3.6) + ')"') + m.e(2.4, -8 + q * 3.6, 1.2, 2.4, '#f6d878', 'transform="rotate(24 2.4 ' + (-8 + q * 3.6) + ')"')).join(''), `translate(${34 + j * 9} 57) scale(.8)`)).join('') +
        m.e(78, 84, 18, 6, '#fff') + m.e(78, 80, 14, 7, m.rad(['#ffffff', '#ece4d0'], .4, .3, .9)) + m.p('M24 22 L27 22 L27 84 L24 84Z', '#fff', 'opacity=".5"');

    B.grechka = m => m.sch(46, 90, 34) +
        m.p('M20 18 L66 18 L66 86 L20 86Z', m.lin(['#c8935a', '#a8723a', '#7a4f22'], 'h')) + m.p('M20 14 L66 14 L66 22 L20 22Z', m.lin(['#a8723a', '#7a4f22'])) + m.li(22, 18, 64, 18, '#5e3a18', 1, .6) +
        m.r(20, 44, 46, 26, m.lin(['#f6e8c4', '#e0cc98'])) + [0, 1, 2, 3, 4].map(j => m.g(m.p('M0 0 L3 -7 L-3 -7Z', '#6a4020') , `translate(${28 + j * 8} ${58 + (j % 2) * 4}) rotate(${j * 20 - 30})`)).join('') + m.p('M28 76 L58 76', 'none', 'stroke="#8a5a2a" stroke-width="2" stroke-linecap="round"') +
        m.p('M62 86 Q64 70 80 68 Q96 70 98 86 Q80 92 62 86Z', m.rad(['#a8743a', '#6a4018', '#3a220a'], .4, .3, .9)) + [[72, 78], [80, 74], [88, 78], [76, 84], [86, 84], [82, 80]].map(([x, y], j) => m.g(m.p('M0 0 L2.4 -5 L-2.4 -5Z', j % 2 ? '#8a5a2a' : '#5a3410'), `translate(${x} ${y}) rotate(${j * 50})`)).join('');

    B.sakhar = m => m.sch(46, 90, 34) +
        m.p('M20 18 L66 18 L66 86 L20 86Z', m.lin(['#ffffff', '#edf2f8', '#cfd9e6'], 'h')) + m.p('M20 14 L66 14 L66 22 L20 22Z', m.lin(['#e4ebf4', '#b8c8dc'])) +
        m.r(20, 46, 46, 22, '#2b5fa8') + m.p('M43 50 L50 57 L43 64 L36 57Z', '#fff') + m.p('M43 52 L47 57 L43 62 L39 57Z', '#8fb8f0') + m.r(20, 70, 46, 2.6, '#8fb8f0') +
        [[74, 84], [86, 82], [80, 74], [92, 74], [84, 66]].map(([x, y]) => m.p(`M${x - 6} ${y} L${x} ${y - 3} L${x + 6} ${y} L${x} ${y + 3}Z`, '#ffffff') + m.p(`M${x - 6} ${y} L${x} ${y + 3} L${x} ${y + 9} L${x - 6} ${y + 6}Z`, '#dbe4ee') + m.p(`M${x} ${y + 3} L${x + 6} ${y} L${x + 6} ${y + 6} L${x} ${y + 9}Z`, '#c3cfdd')).join('').slice(0, 0) +
        [[78, 78], [90, 80], [84, 68]].map(([x, y]) => m.p(`M${x - 6} ${y} L${x} ${y - 3} L${x + 6} ${y} L${x} ${y + 3}Z`, '#ffffff') + m.p(`M${x - 6} ${y} L${x} ${y + 3} L${x} ${y + 9} L${x - 6} ${y + 6}Z`, '#dbe4ee') + m.p(`M${x} ${y + 3} L${x + 6} ${y} L${x + 6} ${y + 6} L${x} ${y + 9}Z`, '#c3cfdd')).join('') + m.p('M24 22 L27 22 L27 84 L24 84Z', '#fff', 'opacity=".6"');

    B.sol = m => m.sch(50, 90, 36) +
        m.p('M18 20 L58 20 L58 86 L18 86Z', m.lin(['#f4f8fc', '#dce8f4', '#b8cce4'], 'h')) + m.p('M18 16 L58 16 L58 24 L18 24Z', m.lin(['#dce8f4', '#a8c0dc'])) +
        m.r(18, 44, 40, 22, '#3a6fb5') + m.p('M38 48 L45 55 L38 62 L31 55Z', '#fff') + m.r(18, 68, 40, 2.4, '#8fb8f0') +
        m.p('M62 86 L66 56 Q66 50 78 50 Q90 50 90 56 L92 86Z', m.lin(['#c8a070', '#f0d8a8', '#a8784a'], 'h')) + m.e(78, 50, 12, 3.4, m.lin(['#a8784a', '#e8cc98'])) + m.e(78, 49, 8, 2, '#fff') + m.e(78, 86, 14, 3.4, '#a8784a') +
        m.p('M62 86 Q70 76 78 78 Q86 76 94 86 Q78 92 62 86Z', '#fff') + m.p('M22 28 L25 28 L25 82 L22 82Z', '#fff', 'opacity=".6"');

    B.perets = m => m.sch(50, 92, 22) +
        m.p('M38 90 Q34 88 36 80 Q42 62 40 48 Q38 38 44 32 L56 32 Q62 38 60 48 Q58 62 64 80 Q66 88 62 90Z', m.lin(['#4a2a12', '#a8702f', '#6a3c18'], 'h')) +
        m.r(44, 22, 12, 12, m.lin(['#8d97a3', '#f1f4f7', '#8d97a3'], 'h'), 2) + m.c(50, 16, 8, m.rad(['#5a5a62', '#1c1c20'], .35, .3, .9)) + m.r(40, 62, 20, 3, '#c9972e', 1) + m.p('M42 38 L45 38 L44 82 L41 84Z', '#fff', 'opacity=".3"') +
        [[74, 86], [82, 82], [88, 88], [78, 90], [92, 80]].map(([x, y]) => m.kug(x, y, 3.2, '#5a5a62', '#16161a')).join('');

    B.lavr = m => m.sch(50, 88, 40) +
        m.g(m.p('M0 0 Q14 -16 44 0 Q14 16 0 0Z', m.lin(['#8fb858', '#4a7a22', '#2f5a14'], 'd')) + m.st('M0 0 L40 0', '#c8d890', 1.2, .9) + [8, 16, 24, 32].map(x => m.st(`M${x} 0 L${x + 6} -6 M${x} 0 L${x + 6} 6`, '#a8c870', 0.7, .7)).join(''), 'translate(14 62) rotate(-24)') +
        m.g(m.p('M0 0 Q14 -16 44 0 Q14 16 0 0Z', m.lin(['#a8c868', '#5a8a2a', '#3a6a1c'], 'd')) + m.st('M0 0 L40 0', '#d0dc9c', 1.2, .9) + [8, 16, 24, 32].map(x => m.st(`M${x} 0 L${x + 6} -6 M${x} 0 L${x + 6} 6`, '#b8d080', 0.7, .7)).join(''), 'translate(30 78) rotate(-6)') +
        m.g(m.p('M0 0 Q14 -16 44 0 Q14 16 0 0Z', m.lin(['#c8c070', '#8a8a30', '#6a6a20'], 'd')) + m.st('M0 0 L40 0', '#e8e0a0', 1.2, .9), 'translate(34 44) rotate(-48) scale(.85)');

    B.tomat_pasta = m => m.sch(50, 90, 38) +
        m.p('M24 58 L74 38 L80 50 L30 72Z', m.lin(['#f0f0f0', '#cfd6de'])) +
        m.g(m.p('M0 -9 L44 -7 Q50 -6 50 0 Q50 6 44 7 L0 9Z', m.lin(['#ff6a50', '#d8281c', '#8a1208'])) + m.r(-8, -9, 10, 18, m.lin(['#ffffff', '#d8dee6']), 2) + m.p('M44 -7 L56 -7 L56 7 L44 7Z', m.lin(['#c8cfd8', '#8a939e'])) + m.li(47, -5, 55, -5, '#6a737e', 1) + m.li(47, 0, 55, 0, '#6a737e', 1) + m.li(47, 5, 55, 5, '#6a737e', 1) +
            m.e(22, 0, 7, 5.6, '#ffe8d0') + m.p('M22 -8 L20 -10 L24 -9 L26 -10 L24 -6Z', '#3f8f2a'), 'translate(24 62) rotate(-24)') +
        m.kug(74, 76, 12, '#ff8070', '#d8281c', '#8a1208') + m.p('M74 66 L71 62 L76 64 L78 60 L79 65 L84 64 L80 68Z', '#3f8f2a');

    B.myaso = m => m.sch(50, 88, 42) +
        m.p('M10 60 Q8 42 28 36 Q54 28 76 36 Q94 44 90 62 Q86 82 54 84 Q22 84 10 60Z', m.rad(['#e8586a', '#b8283a', '#6e0e1c'], 0.35, 0.3, 0.95)) +
        m.p('M14 54 Q18 38 40 36 Q60 32 80 38 Q70 48 50 50 Q28 54 14 54Z', '#f6e8dc') + m.p('M20 52 Q26 42 46 40 Q64 38 76 40 Q62 46 44 48 Q30 50 20 52Z', '#fffaf2', 'opacity=".7"') +
        m.st('M26 66 Q40 60 52 70', '#f6cdd0', 1.8, .75) + m.st('M54 62 Q66 56 80 64', '#f6cdd0', 1.6, .7) + m.st('M34 74 Q50 70 66 76', '#f6cdd0', 1.4, .6) +
        m.gl(36, 48, 12, 3, -10, 0.45) + m.st('M24 40 Q50 94 82 40', '#e8d9a8', 1.6, .9);

    B.farsh = m => m.sch(50, 88, 42) +
        m.p('M6 62 L94 62 L88 82 Q50 90 12 82Z', m.lin(['#fafafa', '#d4d8de'])) + m.e(50, 62, 44, 10, m.lin(['#ffffff', '#e4e8ee'])) +
        m.p('M18 62 Q16 38 50 30 Q84 38 82 62 Q50 72 18 62Z', m.rad(['#f6a0ae', '#d8687c', '#a8384c'], 0.4, 0.28, 0.9)) +
        [[30, 52, 8], [46, 44, 9], [62, 50, 8], [38, 60, 7], [54, 58, 8], [70, 58, 6], [26, 60, 5], [50, 38, 6]].map(([x, y, r]) => m.p(`M${x - r} ${y} Q${x - r * 0.2} ${y - r * 0.8} ${x + r} ${y - r * 0.2}`, 'none', 'stroke="#f8c0ca" stroke-width="2.6" stroke-linecap="round" opacity=".75"') + m.p(`M${x - r} ${y + 2} Q${x} ${y + r * 0.4} ${x + r} ${y + 1}`, 'none', 'stroke="#b84a60" stroke-width="2" stroke-linecap="round" opacity=".5"')).join('');

    B.kolbasa = m => m.sch(50, 90, 42) +
        m.g(m.p('M-34 -9 Q-40 -9 -40 0 Q-40 9 -34 9 L34 9 Q40 9 40 0 Q40 -9 34 -9Z', m.lin(['#e8786a', '#b04840', '#6e2420'])) + m.p('M-30 -6 L30 -6', 'none', 'stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".35"') + m.r(-38, -9, 3, 18, '#6a2a20', 1) + m.r(-6, -9.4, 3, 18.8, '#d8c08a', 1) + m.li(-5, -10, -1, -14, '#c8a870', 1.2), 'translate(50 32) rotate(-6)') +
        [[26, 68, 14], [52, 72, 14], [76, 66, 13]].map(([x, y, r], j) => m.e(x, y, r, r * 0.55, m.rad(['#f6a0a0', '#d97a7a', '#b04e52'], 0.4, 0.35, 0.9)) + [0, 1, 2, 3, 4].map(q => m.c(x + Math.cos(q * 1.9 + j) * r * 0.5, y + Math.sin(q * 1.9 + j) * r * 0.25, 1.2, '#fbe8dc')).join('') + m.e(x, y + 2, r, r * 0.55, 'none', 'stroke="#a04048" stroke-width="1.2" opacity=".5"')).join('');

    B.khleb = m => m.sch(50, 90, 44) +
        m.p('M8 60 Q8 36 30 32 L72 32 Q94 36 94 60 L94 82 Q94 86 88 86 L14 86 Q8 86 8 82Z', m.lin(['#a8663a', '#7a4620', '#4a2810'])) +
        m.p('M12 56 Q14 38 32 35 L70 35 Q86 38 90 56 Q50 62 12 56Z', m.lin(['#c88a52', '#8a5226'])) + [0, 1, 2, 3].map(j => m.st(`M${24 + j * 16} 40 L${30 + j * 16} 54`, '#6a3a18', 2.6, .8)).join('') +
        m.gl(34, 42, 14, 3, -6, 0.4) +
        m.p('M60 54 L98 54 L98 90 L60 90Z', m.lin(['#6a3a18', '#4a2810']), 'transform="translate(-14 4)"').slice(0, 0) +
        m.p('M70 70 L86 66 L90 88 L74 92Z', m.lin(['#5a3416', '#3a2008'])) + m.p('M72 71 L85 68 L88 86 L75 89Z', m.lin(['#e8c890', '#c89a5a'])) + [[78, 74], [82, 78], [76, 82], [84, 83]].map(([x, y]) => m.c(x, y, 0.9, '#a87840')).join('');

    B.myod = m => m.sch(46, 90, 34) +
        m.p('M20 30 Q16 34 16 42 L16 84 Q16 90 24 90 L68 90 Q76 90 76 84 L76 42 Q76 34 72 30Z', m.lin(['#c8780a', '#ffc83a', '#f6a41c', '#a8620a'], 'h')) +
        m.r(16, 54, 60, 26, m.lin(['#fff6d0', '#f6e090'], 'h')) + [0, 1, 2, 3, 4, 5].map(j => m.p(`M${46 + Math.cos(j * 1.047) * 10} ${67 + Math.sin(j * 1.047) * 10} l4 -2 l4 2 l0 4 l-4 2 l-4 -2Z`, '#f0a41c')).join('').slice(0, 0) +
        [0, 1, 2].map(j => [0, 1].map(q => `<path d="M${34 + j * 12 + (q ? 6 : 0)} ${58 + q * 10} l6 -3.4 l6 3.4 l0 6.8 l-6 3.4 l-6 -3.4Z" fill="#e89a14"/>`).join('')).join('') +
        m.r(14, 22, 64, 10, m.lin(['#f4e8c8', '#cdbb90']), 3) + m.r(14, 26, 64, 2, '#c8a860') + m.p('M20 38 L23 38 L23 84 L20 84Z', '#fff', 'opacity=".45"') +
        m.g(m.r(-24, -2, 34, 4, m.lin(['#e8c08a', '#a8743a']), 2) + m.e(14, 0, 8, 7, m.lin(['#e8c08a', '#a8743a'])) + m.li(10, -6, 10, -12, '#f0a41c', 1.6), 'translate(70 30) rotate(-38)');

    B.varenye = m => m.sch(46, 90, 34) +
        m.p('M22 36 Q18 40 18 48 L18 84 Q18 90 26 90 L66 90 Q74 90 74 84 L74 48 Q74 40 70 36Z', m.lin(['#a8142a', '#e8384c', '#c8203a', '#780a1a'], 'h')) +
        m.p('M16 30 Q14 18 46 16 Q78 18 76 30 L72 40 Q46 46 20 40Z', m.lin(['#f4eedd', '#d8cca8'])) + [0, 1, 2, 3, 4, 5].map(j => m.p(`M${22 + j * 9} 22 l5 0 l0 5 l-5 0Z`, '#d84a4a', 'opacity=".85"')).join('') +
        m.st('M18 38 Q46 46 74 38', '#c8b878', 2.6) + m.p('M20 22 Q26 14 46 14 L46 20 Q30 22 24 28Z', '#fff', 'opacity=".5"') +
        m.r(20, 54, 52, 18, m.lin(['#fff3e4', '#ffe2c8'])) + m.p('M40 56 Q46 62 52 56 Q56 66 46 70 Q36 66 40 56Z', '#c8243a') + m.p('M24 46 L27 46 L27 84 L24 84Z', '#fff', 'opacity=".4"') +
        [[82, 82, 6], [92, 76, 5.4]].map(([x, y, r]) => m.kug(x, y, r, '#ff8a90', '#c8182c', '#780a14')).join('');

    B.drozhzhi = m => m.sch(50, 86, 42) +
        m.p('M12 56 L56 56 L56 82 L12 82Z', m.lin(['#fffaf0', '#ece0c0'])) + m.p('M56 56 L74 48 L74 74 L56 82Z', m.lin(['#d8c898', '#b8a470'])) + m.p('M12 56 L30 48 L74 48 L56 56Z', m.lin(['#fffdf6', '#f4eacc'])) +
        m.r(12, 62, 44, 14, '#d8382a') + m.p('M28 66 Q34 62 40 66 Q34 72 28 66Z', '#f6d878') + m.r(12, 77, 44, 2, '#f6d878') +
        m.p('M62 82 L94 78 L96 90 L66 92Z', m.lin(['#f4e8c4', '#d8c48c'])) + m.p('M62 82 L94 78 L94 80 L62 84Z', '#fff', 'opacity=".5"') + [[72, 86], [80, 84], [88, 86]].map(([x, y]) => m.c(x, y, 1, '#c8b078')).join('');

    // ================================================================ ZUSÄTZE
    B.ryba = m => m.sch(50, 84, 42) + m.g(
        m.p('M-46 0 L-62 -16 Q-58 0 -62 16Z', m.lin(['#6a8aa0', '#3a5a74'])) +
        m.p('M-46 0 Q-30 -22 0 -20 Q32 -20 48 -2 Q32 18 0 20 Q-30 20 -46 0Z', m.lin(['#2f4a64', '#7fa0b8', '#dfe8ee', '#ffffff'])) +
        m.p('M-34 -4 Q-10 -12 30 -4 Q-10 -6 -34 -4Z', '#14283c', 'opacity=".5"') + [0, 1, 2, 3, 4, 5].map(j => m.st(`M${-30 + j * 11} -14 Q${-26 + j * 11} -6 ${-30 + j * 11} -1`, '#14283c', 1.4, .55)).join('') +
        m.p('M-8 -19 L4 -30 L14 -19Z', m.lin(['#5a7a94', '#2f4a64'])) + m.p('M-2 18 L8 28 L16 18Z', '#5a7a94') + m.c(34, -4, 3.2, '#fff') + m.c(35, -4, 1.8, '#14181c') + m.p('M26 -14 Q22 0 26 14', 'none', 'stroke="#9ab0c0" stroke-width="1.4"') +
        m.p('M-20 -12 Q0 -16 30 -10', 'none', 'stroke="#fff" stroke-width="1.6" opacity=".45" stroke-linecap="round"'), 'translate(54 54) rotate(-12) scale(.85)');

    B.kuritsa = m => m.sch(50, 90, 42) +
        m.p('M6 56 Q4 40 20 36 Q40 30 62 36 Q82 40 86 58 Q84 78 56 82 Q22 84 6 56Z', m.rad(['#f6b868', '#c8742a', '#7a3a10'], 0.36, 0.28, 0.95)) +
        m.p('M62 34 Q80 26 90 40 Q86 50 70 48Z', m.rad(['#e8a050', '#a85a1e'])) + m.kugE(24, 76, 16, 9, '#f0a858', '#a85a1e', -20, '#6a3410') + m.kugE(62, 82, 16, 8, '#f0a858', '#a85a1e', 14, '#6a3410') +
        m.p('M10 82 L4 92 L12 90 L16 82Z', '#f4e6c8') + m.p('M70 86 L82 94 L86 88 L76 82Z', '#f4e6c8') + m.kugE(40, 54, 26, 12, '#ffd89a', '#d89040', -6, '#8a4a1a') + m.gl(34, 46, 16, 4, -8, 0.45) +
        [[28, 44], [48, 42], [60, 52], [36, 60]].map(([x, y]) => m.e(x, y, 2, 1.2, '#7a3a10', 'opacity=".4"')).join('');

    B.syr = m => m.sch(50, 88, 42) +
        m.p('M8 64 L58 40 L94 54 L94 78 L8 78Z', m.lin(['#ffe27a', '#f6b81c'])) + m.p('M8 64 L58 40 L94 54 L44 70Z', m.lin(['#fff2a8', '#ffd84a'])) + m.p('M44 70 L94 54 L94 78 L44 86Z', m.lin(['#f6c030', '#d89a0c'])) + m.p('M8 64 L44 70 L44 86 L8 78Z', m.lin(['#f8cc40', '#e0a014'])) +
        [[28, 62, 4], [50, 54, 3.2], [66, 52, 2.4], [74, 60, 3.4], [58, 62, 2.6]].map(([x, y, r]) => m.e(x, y, r * 1.5, r * 0.7, '#d89a0c') + m.e(x, y - 0.4, r * 1.2, r * 0.5, '#a87008', 'opacity=".5"')).join('') + [[22, 76, 4.2], [34, 80, 3]].map(([x, y, r]) => m.c(x, y, r, '#c88a0a', 'opacity=".7"')).join('');

    B.orekhi = m => m.sch(50, 88, 42) +
        m.kugE(30, 62, 20, 17, '#e0be86', '#a87a3e', -12, '#6a4a1e') + m.st('M30 46 Q36 62 30 78', '#7a5a2a', 1.4, .8) + m.st('M18 54 Q26 52 32 56 M20 70 Q28 66 36 70', '#8a6a34', 1, .6) +
        m.kugE(62, 52, 18, 15, '#ead09a', '#b0844a', 14, '#6a4a1e') + m.st('M62 38 Q68 52 62 66', '#7a5a2a', 1.4, .8) +
        m.p('M52 76 Q60 66 78 68 Q92 72 90 82 Q80 90 60 88 Q50 84 52 76Z', m.lin(['#a87a40', '#6a4a1e'])) + m.p('M58 78 Q68 72 82 74 Q80 82 66 84 Q58 84 58 78Z', m.rad(['#fff0cc', '#e0c488', '#b8905a'])) + m.st('M64 78 Q72 76 78 78', '#a87a40', 1, .6) +
        [[14, 82], [26, 86], [40, 84]].map(([x, y]) => m.kug(x, y, 5, '#d89a5a', '#8a4a18', '#4a2408') + m.e(x, y + 3.4, 2.8, 1.2, '#e8d0a0')).join('');

    B.ris = m => m.sch(46, 90, 34) +
        m.p('M20 18 L66 18 L66 86 L20 86Z', m.lin(['#ffffff', '#eef2f8', '#d0d9e6'], 'h')) + m.p('M20 14 L66 14 L66 22 L20 22Z', m.lin(['#e4ebf4', '#b8c8dc'])) +
        m.r(20, 44, 46, 26, '#2b5fa8') + [0, 1, 2, 3, 4].map(j => m.e(31 + j * 6, 57 + (j % 2) * 4 - 2, 1.8, 4.2, '#fff', `transform="rotate(${j * 18 - 36} ${31 + j * 6} 57)"`)).join('') + m.r(20, 72, 46, 2.6, '#8fb8f0') +
        m.p('M62 86 Q64 70 80 68 Q96 70 98 86 Q80 92 62 86Z', m.rad(['#ffffff', '#eceae0', '#c8c4b0'], .4, .3, .9)) + [[72, 80], [80, 76], [88, 80], [78, 84]].map(([x, y], j) => m.e(x, y, 1.2, 2.8, '#fffef8', `transform="rotate(${j * 40} ${x} ${y})"`)).join('') + m.p('M24 22 L27 22 L27 84 L24 84Z', '#fff', 'opacity=".6"');

    B.makarony = m => m.sch(46, 90, 34) +
        m.p('M18 14 L62 14 L62 86 L18 86Z', m.lin(['#ffe36a', '#f6c030', '#d89a10'], 'h')) + m.r(26, 24, 28, 38, m.lin(['#fff3c8', '#f6dc90']), 3, 'opacity=".95"') +
        [[34, 32], [44, 30], [38, 42], [48, 44], [34, 52], [46, 54]].map(([x, y], j) => m.st(`M${x - 4} ${y + 3} Q${x - 4} ${y - 4} ${x + 2} ${y - 4} Q${x + 6} ${y - 4} ${x + 6} ${y + 2}`, '#f0b028', 3.6, .95)).join('') +
        m.r(18, 68, 44, 12, '#1d3f78') + m.r(18, 66, 44, 2.4, '#fff') + m.p('M22 22 L25 22 L25 84 L22 84Z', '#fff', 'opacity=".5"') +
        [[70, 80, 20], [82, 70, -30], [88, 86, 70], [76, 62, 10]].map(([x, y, r]) => m.g(m.st('M-7 4 Q-7 -6 0 -6 Q7 -6 7 3', m.lin(['#ffe27a', '#d89a10']), 5.4), `translate(${x} ${y}) rotate(${r}) scale(.9)`)).join('');

    B.banan = m => {
        const ban = (dx, dy, r, c) => m.g(m.p('M6 38 Q22 100 76 72 Q96 60 94 28 L84 28 Q82 50 64 58 Q36 68 22 44Z', m.lin(c)) + m.p('M14 50 Q32 88 70 66 Q84 58 88 40', 'none', 'stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".4"') + m.p('M94 28 L96 18 L88 20 L84 28Z', '#6a5a28') + m.p('M6 38 L10 46 L2 44Z', '#3a2a10'), `translate(${dx + 8} ${dy + 8}) rotate(${r} 50 50) scale(.84)`);
        return m.sch(50, 88, 42) + ban(-2, -8, -8, ['#fff27a', '#f0c418', '#b88a08']) + ban(0, -2, 0, ['#fff27a', '#f4cc18', '#c89a0c']) + ban(2, 8, 8, ['#ffee70', '#f2c010', '#b88808']);
    };

    B.apelsin = m => m.sch(50, 90, 38) +
        m.kug(36, 58, 26, '#ffc060', '#f08a14', '#b8540a') + m.kug(72, 66, 20, '#ffc868', '#ee8412', '#b04e08') + blatt(m, 44, 36, 18, -40, '#6bbf4a', '#2f7a2c') + m.c(38, 34, 1.8, '#4a8a2a') +
        [[26, 50], [40, 70], [52, 54], [30, 64], [66, 60], [78, 74]].map(([x, y]) => m.c(x, y, 0.6, '#c8680a', 'opacity=".6"')).join('') +
        m.e(18, 86, 12, 5, '#ffa828') + m.e(18, 85.6, 10, 3.8, '#ffd070') + [0, 1, 2, 3, 4, 5].map(j => m.li(18, 85.6, 18 + Math.cos(j * 1.05) * 9, 85.6 + Math.sin(j * 1.05) * 2.8, '#ffe8b0', 0.7)).join('');

    B.shokolad = m => m.sch(50, 88, 42) +
        m.p('M30 76 L90 66 L92 88 L32 96Z', m.lin(['#5a96f0', '#1f4696'])) + m.p('M30 76 L58 72 L60 94 L32 96Z', m.lin(['#eef0f4', '#a8aab6'])) + m.p('M38 80 L84 73 L84 78 L38 85Z', '#f6d878') + m.p('M32 78 L88 70 L88 72 L32 80Z', '#fff', 'opacity=".4"') +
        m.g(m.r(-36, -26, 72, 56, m.lin(['#6a2c18', '#2e1208']), 3) + [0, 1, 2, 3].map(x => [0, 1, 2].map(y => m.r(-32 + x * 17.2, -22 + y * 17, 15, 14.6, m.lin(['#8a4228', '#4a1e10']), 2)).join('')).join('') + [0, 1, 2, 3].map(x => [0, 1, 2].map(y => m.r(-30 + x * 17.2, -20.6 + y * 17, 11, 2.2, '#fff', 1, 'opacity=".22"')).join('')).join(''), 'translate(46 38) rotate(-8) scale(.8)');

    B.tort = m => m.sch(50, 90, 42) + m.teller(50, 82, 44) +
        m.p('M20 74 L20 52 Q20 46 50 46 Q80 46 80 52 L80 74 Q50 84 20 74Z', m.lin(['#a8623a', '#6a3a1c', '#4a2410'], 'h')) +
        m.p('M20 60 Q50 68 80 60 L80 64 Q50 72 20 64Z', '#fff0d0') + m.p('M20 51 Q50 58 80 51 L80 55 Q50 62 20 55Z', '#fff0d0').slice(0, 0) +
        m.e(50, 48, 30, 8, m.lin(['#5a3418', '#3a2010'])) + m.e(50, 48, 30, 8, 'none', 'stroke="#fff0d0" stroke-width="2.6"') +
        [0, 1, 2, 3, 4, 5].map(j => m.kug(50 + Math.cos(j * 1.05) * 20, 48 + Math.sin(j * 1.05) * 5.2, 3.4, '#ff7a80', '#c8182c', '#780a14')).join('') +
        m.r(48.6, 30, 2.8, 16, m.lin(['#ffe27a', '#f0b020'], 'h'), 1) + m.p('M50 22 Q46 28 50 31 Q54 28 50 22Z', m.rad(['#fff6a0', '#ff9a20'])) + m.p('M24 56 L27 56 L28 74 L25 72Z', '#fff', 'opacity=".25"');

    B.konfety = m => m.sch(50, 86, 42) +
        [[28, 40, '#ff6a80', '#c8182c', '#ffe2a8', -20], [64, 34, '#6aa0f0', '#1f4696', '#e8f0ff', 14], [50, 62, '#ffd860', '#d89a0c', '#fff3c0', -6], [76, 66, '#6ac878', '#1f7a2a', '#d8f0d0', 24], [22, 72, '#ee80d0', '#9a1a7a', '#ffe0f4', 10]].map(([x, y, c1, c2, c3, r]) =>
            m.g(m.p('M-23 0 L-12 -8 L-12 8Z', c3, 'opacity=".95"') + m.p('M23 0 L12 -8 L12 8Z', c3, 'opacity=".95"') + m.e(0, 0, 13, 8.6, m.rad([c1, c2], 0.35, 0.3, 0.9)) + m.gl(-4, -3.4, 5, 1.8, -10, 0.5), `translate(${x} ${y}) rotate(${r}) scale(.9)`)).join('');

    B.chay = m => m.sch(50, 90, 38) + m.teller(50, 82, 40, K) +
        m.st('M70 40 Q92 38 90 56 Q88 72 68 68', m.lin(['#f4f7fa', '#98a1ac'], 'h'), 5) +
        m.p('M30 28 L70 28 L66 84 Q50 90 34 84Z', m.lin(['#a8b1bb', '#f6f9fb', '#8a939e'], 'h')) +
        m.p('M33 36 L67 36 L64 80 Q50 86 36 80Z', m.lin(['#ffc070', '#d8801c', '#8a4410'], 'h')) + m.p('M30 28 L70 28 L69 36 L31 36Z', m.lin(['#e8ecf1', '#b8c0ca'])) +
        m.p('M33 44 L67 44 L66 50 L34 50Z', '#fff', 'opacity=".18"') + m.e(50, 36, 17, 3, '#ffd490') +
        m.e(44, 36, 8, 3, '#f6d34a') + m.e(44, 36, 5, 1.8, '#fff6c0') + m.g(m.r(-1, -16, 2, 30, m.lin(['#f4f7fa', '#98a1ac'], 'h'), 1) , 'translate(60 30) rotate(24)') + m.p('M36 38 L38 38 L39 80 L37 78Z', '#fff', 'opacity=".5"');

    B.kofe = m => m.sch(50, 90, 40) + m.teller(50, 78, 42, K) +
        m.st('M72 44 Q94 42 92 58 Q90 72 70 66', m.lin(['#fff', '#cfd6de'], 'h'), 5.4) +
        m.p('M24 38 Q24 74 50 76 Q76 74 76 38Z', m.lin(['#cfd6de', '#ffffff', '#c3ccd6'], 'h')) + m.e(50, 38, 26, 7.6, m.lin(['#e4e9ef', '#ffffff'])) + m.e(50, 39.4, 23, 5.8, m.lin(['#4a2812', '#1c0e06'])) +
        m.e(44, 38.4, 10, 2.2, '#c8a070', 'opacity=".7"') + m.e(40, 37.6, 4, 1, '#e8d0a8') + m.p('M24 54 Q50 64 76 54 L76 60 Q50 70 24 60Z', '#8a5a2c', 'opacity=".9"') +
        [[16, 86], [24, 90], [84, 88]].map(([x, y], j) => m.g(m.e(0, 0, 3.6, 2.4, m.rad(['#8a5a30', '#2a1408'])) + m.st('M-3 0 Q0 -1 3 0', '#1a0a04', 0.8), `translate(${x} ${y}) rotate(${j * 40})`)).join('') +
        m.st('M42 28 Q38 20 44 12 Q48 6 44 2', '#fff', 2.4, .5) + m.st('M54 28 Q50 20 56 12', '#fff', 2.4, .35);

    B.sok = m => m.sch(46, 90, 36) +
        m.p('M10 36 L44 36 L44 88 L10 88Z', m.lin(['#ffc060', '#f08a1c'], 'h')) + m.p('M44 36 L58 30 L58 82 L44 88Z', m.lin(['#d8741a', '#a84e0a'])) + m.p('M10 36 L20 14 L54 14 L58 30 L44 36Z', m.lin(['#ffd488', '#f6a040'], 'd')) + m.r(22, 10, 24, 5, m.lin(['#ffe0a8', '#e8a040']), 2) +
        m.c(27, 62, 10, '#f06a14') + m.c(27, 62, 8, m.rad(['#ffd070', '#f08a14'])) + [0, 1, 2, 3, 4, 5].map(j => m.li(27, 62, 27 + Math.cos(j * 1.05) * 8, 62 + Math.sin(j * 1.05) * 8, '#fff2c8', 0.8, 0.8)).join('') + m.p('M12 40 L18 40 L18 52 L12 52Z', '#fff', 'opacity=".25"') +
        m.st('M40 14 L50 -2', '#e8f2f8', 2.4).slice(0, 0) + m.p('M62 50 L90 50 L88 86 Q76 92 64 86Z', m.lin(['#d4e8f0', '#f6fbfd', '#c0d8e4'], 'h'), 'opacity=".95"') + m.p('M64 58 L88 58 L87 84 Q76 90 65 84Z', m.lin(['#ffb838', '#f0861a'])) + m.e(76, 50, 14, 3, '#f6fbfd') + m.e(76, 58, 12, 2.4, '#ffc860') + m.p('M82 44 Q92 40 92 50 Q86 54 82 50Z', m.rad(['#ffd070', '#f08a14']));

    B.voda = m => m.sch(50, 92, 24) +
        m.p('M38 92 Q32 90 32 84 L32 46 Q32 36 40 30 Q44 26 44 16 L56 16 Q56 26 60 30 Q68 36 68 46 L68 84 Q68 90 62 92Z', m.lin(['#a8d8f0', '#e8f6fd', '#bfe4f6', '#8cc4e4'], 'h'), 'opacity=".97"') +
        m.p('M32.4 52 L67.6 52 L68 84 Q68 90 62 92 L38 92 Q32 90 32 84Z', m.lin(['#7ac0ea', '#4a9ad4']), 'opacity=".5"') +
        m.r(44, 6, 12, 12, m.lin(['#2a78d0', '#6aa8f0', '#1f5aa8'], 'h'), 2.4) + m.r(43.4, 12, 13.2, 2, '#1a4a90') +
        m.r(32, 54, 36, 22, m.lin(['#ffffff', '#e0f0fa'], 'h')) + m.r(32, 54, 36, 4, '#1f6fc0') + m.p('M50 60 Q56 68 50 74 Q44 68 50 60Z', '#1f6fc0') + m.r(32, 72, 36, 4, '#1f6fc0') +
        m.p('M36 36 L39 36 L39 86 L36 86Z', '#fff', 'opacity=".65"') + m.p('M44 20 L47 20 L45 30 Z', '#fff', 'opacity=".5"');

    B.morozhenoe = m => m.sch(50, 92, 22) +
        m.p('M32 50 L50 92 L68 50Z', m.lin(['#f0c47a', '#d8a050', '#a8742a'], 'h')) + [0, 1, 2, 3].map(j => m.li(34 + j * 4.4, 54 + j * 4, 66 - j * 4.4, 54 + j * 4, '#a8742a', 1, .7)).join('') + [0, 1, 2].map(j => m.li(40 + j * 6, 52, 48 + j * 1, 88, '#a8742a', 0.8, 0.45)).join('') +
        m.p('M28 50 Q24 40 34 34 Q36 22 50 22 Q64 22 66 34 Q76 40 72 50 Q50 58 28 50Z', m.rad(['#fffaf0', '#f0e0b8', '#c8aa78'], 0.38, 0.3, 0.9)) +
        m.p('M32 36 Q30 26 44 20 Q56 12 66 22 Q74 30 68 38 Q50 44 32 36Z', m.rad(['#ffc0d0', '#f06a90', '#b83060'], 0.38, 0.3, 0.9)) + m.kug(50, 14, 5, '#ff7a80', '#c8182c', '#780a14') + m.st('M50 10 Q52 4 58 2', '#3f8f2a', 1.4) +
        m.gl(40, 26, 6, 2.6, -30, 0.55);

    B.salat = m => m.sch(50, 88, 42) + m.schuessel(50, 44, 42, 38, m.lin(['#6a9a38', '#3f7a2a']), K) +
        [[26, 44, -20, '#9ad25a'], [40, 38, 14, '#6fb040'], [58, 40, -10, '#8fc850'], [72, 44, 24, '#5fa038'], [48, 46, 80, '#b0dc70'], [34, 48, 30, '#7ec04a']].map(([x, y, r, c]) => m.e(x, y, 12, 5, c, `transform="rotate(${r} ${x} ${y})"`) + m.li(x - 8, y, x + 8, y, '#e8f6c8', 0.8, 0.6) ).join('') +
        [[36, 42], [62, 46]].map(([x, y]) => m.p(`M${x - 7} ${y} Q${x} ${y - 9} ${x + 7} ${y} Q${x} ${y + 3} ${x - 7} ${y}Z`, m.rad(['#ff7a68', '#d8281c']))).join('') +
        [[48, 36], [54, 50], [28, 50]].map(([x, y]) => m.e(x, y, 4.4, 2.4, '#bfe090') + m.e(x, y, 3, 1.4, '#e8f6c8')).join('') + m.e(70, 40, 3, 2, '#f6d34a');

    B.sup = m => m.sch(50, 88, 42) + m.schuessel(50, 46, 42, 34, m.lin(['#ffd04a', '#e8a418']), K) +
        [[32, 48, 3.4, '#f08a1c'], [54, 42, 3.2, '#f08a1c'], [66, 50, 3, '#f08a1c'], [44, 54, 3.2, '#f08a1c']].map(([x, y, r, c]) => m.e(x, y, r, r * 0.6, c) + m.e(x, y, r * 0.4, r * 0.2, '#ffd890')).join('') +
        [[40, 44, 14], [58, 50, -10], [30, 52, 20], [70, 44, 8]].map(([x, y, r]) => m.st(`M${x - 6} ${y} Q${x} ${y - 4} ${x + 6} ${y}`, '#f6e8b0', 1.8, .9)).join('') +
        m.p('M36 38 l3 -3 l3 3 l-3 3Z', '#5aae3c') + m.p('M60 46 l3 -3 l3 3 l-3 3Z', '#5aae3c') + m.e(36, 44, 12, 1.6, '#fff', 'opacity=".25"');

    B.sousiski = m => m.sch(50, 86, 40) +
        [[50, 38, -8], [50, 55, 0], [50, 72, 6]].map(([x, y, r]) => m.g(m.p('M-30 -8 Q-38 -8 -38 0 Q-38 8 -30 8 L30 8 Q38 8 38 0 Q38 -8 30 -8Z', m.lin(['#ffb0a0', '#e07a70', '#b04e48'])) + m.p('M-28 -4.6 L26 -4.6', 'none', 'stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".4"') + m.e(-36, 0, 2, 7, '#b04e48', 'opacity=".5"') + m.e(36, 0, 2, 7, '#b04e48', 'opacity=".5"'), `translate(${x} ${y}) rotate(${r})`)).join('') +
        m.e(84, 86, 7, 3, '#e6b020');

    B.chipsy = m => m.sch(50, 90, 40) +
        m.p('M18 22 L66 22 L70 86 Q70 90 64 90 L22 90 Q16 90 16 86Z', m.lin(['#ff6a50', '#d8281c', '#a01408'], 'h')) +
        m.p('M16 14 L68 14 L68 24 L16 24Z', m.lin(['#ffe27a', '#d8a820'])) + [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map(j => m.li(18 + j * 5, 14, 18 + j * 5, 24, '#a87c10', 0.8, 0.6)).join('') +
        m.c(42, 54, 15, m.rad(['#fff6a0', '#f6c830'])) + m.e(42, 54, 11, 8, m.rad(['#ffe680', '#e8a010']), 'transform="rotate(-14 42 54)"') + m.st('M34 54 Q38 48 42 54 Q46 60 50 54', '#c87a08', 1.4, .8) +
        m.p('M22 28 L25 28 L26 84 L23 84Z', '#fff', 'opacity=".35"') +
        [[78, 80, 20], [90, 70, -30], [84, 88, 60]].map(([x, y, r]) => m.g(m.e(0, 0, 9, 7, m.rad(['#fff0a0', '#e8aa20'])) + m.st('M-6 0 Q-2 -3 2 0 Q5 3 7 0', '#c87a08', 1, .8), `translate(${x} ${y}) rotate(${r})`)).join('');

    B.limonad = m => m.sch(50, 92, 24) +
        m.p('M38 92 Q32 90 32 84 L32 44 Q32 34 40 28 Q44 24 44 14 L56 14 Q56 24 60 28 Q68 34 68 44 L68 84 Q68 90 62 92Z', m.lin(['#a8d870', '#e8f6a8', '#c8e87a', '#88b844'], 'h')) +
        m.r(44, 4, 12, 12, m.lin(['#2f8f3a', '#5ab058', '#1f6a2a'], 'h'), 2.4) + m.r(32, 50, 36, 26, m.lin(['#fff880', '#e8dc30'], 'h')) + m.e(50, 63, 9, 6, '#f6d322') + m.e(50, 63, 7, 4.4, '#fff6a8') + [0, 1, 2, 3, 4, 5].map(j => m.li(50, 63, 50 + Math.cos(j * 1.05) * 6, 63 + Math.sin(j * 1.05) * 4.2, '#f6e060', 0.7)).join('') + m.r(32, 50, 36, 3, '#2f8f3a') + m.r(32, 73, 36, 3, '#2f8f3a') +
        m.p('M36 34 L39 34 L39 86 L36 86Z', '#fff', 'opacity=".6"') + [[44, 28], [54, 22], [60, 34]].map(([x, y]) => m.c(x, y, 1.2, '#fff', 'opacity=".5"')).join('');

    B.yogurt = m => m.sch(46, 90, 32) +
        m.p('M20 38 L72 38 L66 86 Q46 92 26 86Z', m.lin(['#ffe4ea', '#ffc0cc', '#e88aa0'], 'h')) + m.p('M22 52 L70 52 L68 76 Q46 84 24 76Z', m.lin(['#fff0f3', '#ffd0da'])) + m.p('M22 52 L70 52 L70 56 L22 56Z', '#e04a6a') +
        m.p('M34 58 Q46 54 58 60 Q58 72 46 76 Q34 72 34 58Z', m.rad(['#ff8090', '#d8284a'], .4, .3, .9)) + m.p('M42 56 l3 -3 l3 3 l3 -2 l-2 4 l-8 0Z', '#3f8f2a') +
        m.e(46, 38, 26, 6.4, m.lin(['#e8e8ee', '#b8bac6'])) + m.e(46, 38.4, 24, 5, '#f0f2f6') + m.p('M60 36 Q74 26 78 34 Q72 42 62 40Z', m.lin(['#f4f4f8', '#a8aab8'])) + m.p('M26 44 L29 44 L30 82 L27 80Z', '#fff', 'opacity=".5"') +
        m.loeffel(80, 70, 70, 0.8) + m.kug(82, 54, 7, '#ffffff', '#f6e8ec').slice(0, 0);

    B.fasol = m => m.sch(50, 88, 42) +
        m.p('M10 52 L90 52 Q86 84 50 86 Q14 84 10 52Z', m.lin(['#e2b676', '#a8743a'], 'h')) + m.e(50, 52, 40, 11, m.lin(['#b8884a', '#e8c890'])) + m.e(50, 53, 36, 8.4, m.lin(['#8a5a2a', '#c89a5a'])) +
        [[28, 52], [38, 49], [48, 51], [58, 49], [68, 52], [34, 56], [44, 55], [54, 56], [64, 55], [42, 51], [60, 52], [50, 48]].map(([x, y], j) => m.g(m.e(0, 0, 6.2, 3.6, m.rad(j % 3 ? ['#e0646a', '#a8283a', '#5a0e18'] : ['#fff0e0', '#e0c8b0']), '') + m.st('M-3 -0.4 Q0 -1.6 3 -0.4', '#fff', 0.8, 0.5), `translate(${x} ${y}) rotate(${j * 37 % 60 - 30})`)).join('') +
        [[18, 80, 10], [88, 74, -20], [76, 88, 40]].map(([x, y, r], j) => m.g(m.e(0, 0, 6.4, 3.8, m.rad(j % 2 ? ['#ff8a90', '#a8283a', '#5a0e18'] : ['#fff0e0', '#d8c0a8'])), `translate(${x} ${y}) rotate(${r})`)).join('');

    B.testo = m => m.sch(50, 88, 42) +
        m.p('M8 70 L18 52 L92 52 L84 74Z', m.lin(['#f0cd94', '#c08c50'])) + m.p('M8 70 L84 74 L84 80 L8 76Z', m.lin(['#b8823f', '#7a5028'])) +
        m.p('M22 62 Q16 40 36 32 Q54 24 72 34 Q88 44 80 62 Q60 72 22 62Z', m.rad(['#fffdf4', '#f0e2bc', '#c8b484'], 0.38, 0.28, 0.95)) + m.gl(40, 40, 12, 4, -20, 0.5) +
        [[26, 58], [40, 66], [60, 66], [76, 58], [56, 46], [34, 48]].map(([x, y]) => m.e(x, y, 4.6, 1.6, '#fff', 'opacity=".75"')).join('') + m.st('M30 52 Q46 44 66 50', '#d8c8a0', 1.2, .6) + m.p('M80 36 L92 30', 'none', 'stroke="#e0b878" stroke-width="5" stroke-linecap="round"');

    // ================================================================ GERICHTE
    const ZUSATZ = { dill: (m, x, y, r, s) => m.dill(x, y, r, s) };
    B.borshch = m => m.sch(50, 90, 44) + m.teller(50, 82, 44, K) + m.schuessel(50, 44, 36, 36, m.rad(['#d8405a', '#a01c3a', '#6a0e28'], .45, .4, .8), K) +
        [[38, 42, 3.4, '#7a1a44'], [60, 46, 3, '#c8283e'], [44, 52, 2.6, '#f0b25a'], [66, 42, 2.4, '#f0d890']].map(([x, y, r, c]) => m.e(x, y, r, r * 0.55, c)).join('') +
        m.kugE(50, 40, 10, 5, '#ffffff', '#efe8d4', 0, '#cfc6aa') + m.kugE(50, 35, 6, 3.4, '#ffffff', '#f0ead8') + m.dill(36, 46, -60, 0.5) + m.dill(62, 50, 60, 0.5) + m.e(46, 40, 3, 1, '#fff', 'opacity=".7"');

    B.shchi = m => m.sch(50, 90, 44) + m.teller(50, 82, 44, K) + m.schuessel(50, 44, 36, 36, m.rad(['#f0e290', '#d8c060', '#a89030'], .45, .4, .8), K) +
        [[34, 46, 14], [46, 50, -20], [60, 44, 30], [68, 50, 0], [40, 40, 50]].map(([x, y, r], j) => m.e(x, y, 7, 2.2, j % 2 ? '#bfe08a' : '#98c85a', `transform="rotate(${r} ${x} ${y})"`)).join('') +
        [[54, 46], [30, 40]].map(([x, y]) => m.e(x, y, 2.8, 1.6, '#f08a1c')).join('') + m.kugE(48, 44, 7, 3.4, '#ffffff', '#efe8d4') + m.dill(60, 40, 40, 0.5);

    B.okroshka = m => m.sch(50, 90, 44) + m.teller(50, 82, 44, K) + m.schuessel(50, 44, 36, 36, m.rad(['#fffbe8', '#f0e8c8', '#d8cca0'], .45, .4, .8), K) +
        [[34, 42, '#8ab74a'], [44, 48, '#e8283a'], [58, 40, '#f0a0a0'], [66, 48, '#a8d27a'], [50, 44, '#3f8f2a'], [38, 50, '#f8f4d8'], [60, 52, '#e8283a'], [30, 46, '#3f8f2a'], [70, 42, '#8ab74a']].map(([x, y, c]) => m.r(x - 2, y - 1.5, 4, 3, c, 0.8)).join('') +
        m.kugE(54, 44, 8, 4.4, '#ffffff', '#f4ecd0') + m.e(54, 44, 3.6, 2, '#f6a010') + m.kugE(40, 44, 7, 3.4, '#ffffff', '#efe8d4') + m.dill(58, 38, 30, 0.5) + m.dill(34, 40, -30, 0.5);

    B.pelmeni = m => m.sch(50, 88, 46) + m.teller(50, 62, 46, K) +
        [[30, 58], [42, 52], [56, 54], [68, 58], [36, 66], [50, 68], [64, 68], [44, 60], [58, 61]].map(([x, y], j) => m.g(m.p('M-8 0 Q-9 -9 0 -9 Q9 -9 8 0 Q6 6 0 6 Q-6 6 -8 0Z', m.rad(['#fffaf0', '#f0dca8', '#c8aa6c'], .4, .3, .9)) + m.p('M-8 0 Q0 -3 8 0', 'none', 'stroke="#d8bc7c" stroke-width="1.6" stroke-linecap="round"') + m.e(-2, -5.4, 3, 1.2, '#fff', 'opacity=".6"'), `translate(${x} ${y}) rotate(${(j * 47) % 50 - 25})`)).join('') +
        m.kugE(50, 56, 7, 3.6, '#ffffff', '#efe8d4') + m.dill(50, 56, 20, 0.45) + m.kug(74, 54, 1, '#222', '#222').slice(0, 0) + [[40, 62], [58, 58], [48, 64]].map(([x, y]) => m.c(x, y, 0.7, '#2a2a2e')).join('') + m.e(78, 66, 5, 2.4, '#f6d658') ;

    B.bliny = m => m.sch(50, 88, 46) + m.teller(50, 66, 46, K) +
        [0, 1, 2, 3, 4].map(j => m.p(`M14 ${60 - j * 4} Q14 ${52 - j * 4} 50 ${50 - j * 4} Q86 ${52 - j * 4} 86 ${60 - j * 4} L86 ${63 - j * 4} Q86 ${72 - j * 4} 50 ${74 - j * 4} Q14 ${72 - j * 4} 14 ${63 - j * 4}Z`, m.lin(j % 2 ? ['#e8b058', '#c8802c'] : ['#f0c068', '#d89038']))).join('') +
        m.e(50, 40, 36, 12, m.rad(['#f6cc78', '#e0a040', '#b87820'], .4, .35, .85)) + [[36, 38, 4], [60, 42, 3.4], [48, 34, 3], [68, 36, 2.6], [30, 44, 2.4], [52, 46, 3]].map(([x, y, r]) => m.e(x, y, r, r * 0.5, '#b8782a', 'opacity=".65"')).join('') +
        m.g(m.r(-9, -5, 18, 10, m.lin(['#fffbd0', '#f6d658']), 1.6) + m.r(-9, -5, 18, 3, '#fff', 1, 'opacity=".7"'), 'translate(50 36) rotate(-8)') + m.e(50, 40, 12, 3, '#f6d658', 'opacity=".5"') + m.gl(34, 32, 12, 2.4, -10, .4);

    B.syrniki = m => m.sch(50, 88, 46) + m.teller(50, 64, 46, K) +
        [[32, 62, 0], [66, 62, 0], [49, 70, 0], [42, 48, 1], [58, 50, 1]].map(([x, y, h]) => m.p(`M${x - 15} ${y} Q${x - 15} ${y - 10} ${x} ${y - 10} Q${x + 15} ${y - 10} ${x + 15} ${y} L${x + 15} ${y + 4} Q${x + 15} ${y + 11} ${x} ${y + 11} Q${x - 15} ${y + 11} ${x - 15} ${y + 4}Z`, m.lin(['#e8b058', '#c07a2a', '#8a5016'])) + m.e(x, y - 2, 13, 7, m.rad(['#f6cc78', '#dca040', '#b87820'], .4, .3, .9)) + m.e(x - 3, y - 5, 5, 1.6, '#fff', 'opacity=".35"')).join('') +
        m.kugE(50, 40, 8, 4, '#ffffff', '#efe8d4') + m.kugE(68, 46, 6, 3, '#ff7a80', '#b8182c') + m.kug(84, 70, 5, '#ff7a80', '#b8182c', '#780a14') + m.p('M44 30 l3 -2 l1 3Z', '#3f8f2a');

    B.olivye = m => m.sch(50, 90, 44) + m.teller(50, 82, 44, K) + m.schuessel(50, 46, 38, 34, '#f4ecd0', K) +
        m.p('M16 46 Q16 24 50 22 Q84 24 84 46 Q50 56 16 46Z', m.rad(['#fffaee', '#f0e4c0', '#c8bc94'], .4, .3, .9)) +
        Array.from({ length: 22 }, (_, j) => { const a = j * 2.4, r = 6 + (j * 7) % 26, x = 50 + Math.cos(a) * r, y = 38 + Math.sin(a) * r * 0.28; const c = ['#f08a1c', '#e8909c', '#8fcf5a', '#f3e8a8', '#6f9a2c', '#fffaf0'][j % 6]; return j % 5 === 4 ? m.kug(x, y, 2.2, '#c8f09a', '#5aa83a') : m.r(x - 2, y - 1.6, 4, 3.2, c, 0.8); }).join('') + m.dill(52, 34, 10, 0.5) + m.gl(34, 30, 8, 2, -10, 0.35);

    B.vinegret = m => m.sch(50, 90, 44) + m.teller(50, 82, 44, K) + m.schuessel(50, 46, 38, 34, '#8a1f4a', K) +
        m.p('M16 46 Q16 24 50 22 Q84 24 84 46 Q50 56 16 46Z', m.rad(['#c04a7a', '#8a1f4a', '#4a0a28'], .4, .3, .9)) +
        Array.from({ length: 26 }, (_, j) => { const a = j * 2.4, r = 4 + (j * 7) % 28, x = 50 + Math.cos(a) * r, y = 38 + Math.sin(a) * r * 0.28; const c = ['#7e1a45', '#a8326a', '#5a1030', '#f08a1c', '#f3e8a8', '#e3d89a', '#9c2c5c'][j % 7]; return j % 8 === 7 ? m.kug(x, y, 2, '#c8f09a', '#5aa83a') : m.r(x - 2.2, y - 1.6, 4.4, 3.2, c, 0.8); }).join('') + m.dill(60, 34, 24, 0.5) + m.gl(34, 30, 8, 2, -10, 0.3);

    B.kotlety = m => m.sch(50, 88, 46) + m.teller(50, 64, 46, K) +
        [[32, 56, -8], [60, 52, 10], [50, 70, 4]].map(([x, y, r]) => m.g(m.p('M-16 0 Q-17 -10 0 -11 Q17 -10 16 0 Q16 10 0 11 Q-17 10 -16 0Z', m.rad(['#f0b060', '#c07a2a', '#7a4410'], .38, .3, .9)) + [0, 1, 2, 3, 4, 5].map(q => m.c(-9 + q * 3.6, -3 + (q % 3) * 3, 0.9, '#8a5016', 'opacity=".5"')).join('') + m.e(-4, -6, 8, 1.8, '#fff', 'opacity=".3"'), `translate(${x} ${y}) rotate(${r})`)).join('') +
        m.p('M62 66 Q60 54 74 52 Q90 52 90 64 Q86 74 74 74 Q64 74 62 66Z', m.rad(['#ffffff', '#f4ecd4', '#d8ceae'], .4, .3, .9)).slice(0, 0) + m.kugE(80, 68, 12, 8, '#ffffff', '#efe6cc', 0, '#cfc4a0') + m.e(80, 64, 3.4, 1.8, '#f6d658') + m.dill(80, 64, 0, 0.5) +
        m.e(20, 74, 6, 3, '#bfe090') + m.e(20, 74, 4, 1.8, '#e8f6c8') + m.e(28, 80, 6, 3, '#bfe090') + m.e(28, 80, 4, 1.8, '#e8f6c8');

    B.kasha = m => m.sch(50, 90, 44) + m.teller(50, 82, 44, K) + m.schuessel(50, 46, 38, 34, '#8a5a2a', K) +
        m.p('M16 46 Q16 24 50 22 Q84 24 84 46 Q50 56 16 46Z', m.rad(['#b8803c', '#8a5a2a', '#4a2c10'], .4, .3, .9)) +
        Array.from({ length: 30 }, (_, j) => { const a = j * 2.4, r = 3 + (j * 9) % 28, x = 50 + Math.cos(a) * r, y = 38 + Math.sin(a) * r * 0.28; return m.g(m.p('M0 0 L2 -3.6 L-2 -3.6Z', j % 3 ? '#a8723a' : '#4a2c10'), `translate(${x} ${y}) rotate(${j * 50})`); }).join('') +
        m.e(50, 32, 8, 3.6, m.rad(['#fff6a0', '#f0c030'])) + m.e(50, 31, 5, 2, '#fffbd0', 'opacity=".8"') + m.dill(60, 38, 30, 0.5) + m.loeffel(88, 72, 60, 0.7);

    B.pirozhki = m => m.sch(50, 88, 46) + m.teller(50, 66, 46, K) +
        [[28, 62, -14], [52, 56, 6], [70, 66, 18]].map(([x, y, r]) => m.g(m.p('M-18 2 Q-20 -10 0 -12 Q20 -10 18 2 Q16 12 0 12 Q-18 12 -18 2Z', m.rad(['#f0b868', '#c8782a', '#7a4010'], .38, .3, .9)) + m.p('M-14 -2 Q0 -6 14 -2', 'none', 'stroke="#b8681c" stroke-width="2.4" stroke-linecap="round"') + m.e(-4, -7, 8, 1.8, '#fff', 'opacity=".4"'), `translate(${x} ${y}) rotate(${r})`)).join('') +
        m.g(m.p('M-18 2 Q-20 -10 0 -12 Q20 -10 18 2 Q16 12 0 12 Q-18 12 -18 2Z', m.rad(['#e8a858', '#b8681c'])) + m.p('M-10 -2 Q0 -8 10 -2 Q4 6 -10 -2Z', '#f6e6b8') + m.p('M-7 -2 Q0 -5 7 -2 Q2 3 -7 -2Z', '#8fb850'), 'translate(44 74) rotate(160)');

    B.kompot = m => m.sch(50, 92, 30) +
        m.p('M24 90 L28 22 L72 22 L76 90 Q50 98 24 90Z', m.lin(['#a8142a', '#e03a5a', '#b81a38', '#7a0a1e'], 'h')) +
        m.p('M28 22 L72 22 L73 34 L27 34Z', m.lin(['#f4f9fb', '#d4e4ea'])) + m.e(50, 22, 22, 4.6, m.lin(['#f0f6f8', '#bcd0d8'])) + m.e(50, 23, 19.6, 3.4, '#c8244a') +
        [[34, 76, 4.6, '#ff6a78'], [50, 80, 4.2, '#f6b040'], [64, 70, 4, '#ff6a78'], [40, 60, 3.6, '#f2d36a'], [58, 52, 3.4, '#e83a4a'], [36, 44, 3, '#f6b040']].map(([x, y, r, c]) => m.kug(x, y, r, c, '#a8142a', '#780a18')).join('') +
        m.g(m.e(0, 0, 8, 8, '#f6d34a') + m.e(0, 0, 6, 6, '#fff6c0'), 'translate(76 28) scale(1 .35)').slice(0, 0) + m.p('M30 28 L34 28 L36 84 L32 84Z', '#fff', 'opacity=".5"') + m.p('M66 36 L68 36 L69 76 L67 76Z', '#fff', 'opacity=".25"') +
        m.st('M58 10 L52 24', '#ff7a98', 2.2) + m.kug(74, 20, 5, '#f6e070', '#d8a820');

    // ================================================================ Zugriff
    function neutral(m) { return m.sch(50, 82, 42) + m.teller(50, 60, 44, K); }
    function speise(id) {
        const m = maler();
        let inh;
        try { inh = (B[id] || neutral)(m); } catch (e) { console.error('speise', id, e); inh = neutral(maler()); }
        return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img"><defs>${m.defs.join('')}</defs>${inh}</svg>`;
    }
    speise.alle = Object.keys(ART);
    speise.art = (id) => ART[id] || null;
    G.speise = speise;
})();
