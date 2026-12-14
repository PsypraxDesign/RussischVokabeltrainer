// Baustein „Einkleiden“ (naryad) – Damen- und Herrenmode im GUM
// Man hört „Наде́ньте на манеке́н си́нее пла́тье и чёрные ту́фли.“ (oder den Anlass, zu dem jemand sich kleidet),
// sucht die Sachen im Raum, tippt sie an – sie erscheinen auf einer gezeichneten Papierpuppe in der Tafel (und, wenn der
// Raum es kann, auf der Schaufensterpuppe im 3D-Raum). „Гото́во“ prüft.
//
// Nutzt aus inhalt.json: naryad { titel, text, runde, figur: "f"|"m", puppe_ru, puppe_de,
//     teile{ <wort-id>: { art, farbe, akk, akk_de } },
//     aufgaben[{ id, ru, de, soll: [[wort-id, …Alternativen], …Gruppen], hinweis, falsch?{ <wort-id>: Erklärung },
//                danach?{ ru, de } }] }
// Schlüssel von `teile` = id eines Worts aus `woerter` (angetippt wird dessen Klickfläche `hotspot`).
// Raum: ctx.raum3d.aktion('naryad', { teile: [{ id, art, farbe }…], neu: id | null }) bei jeder Änderung (ganze Liste),
//       aktion('naryad', null) beim Verlassen, aktion('naryad_hin') = Knopf „Puppe ansehen“.
// Bestes Ergebnis: ctx.stand.naryad_bestes.
//
// Dieselbe Datei stellt die Kleidungszeichnungen bereit (Gorod.kleidung), die auch auftrag.js (Stufen kto, poryadok:
// das Ding „in der Hand“) benutzt:
//   Gorod.kleidung.ARTEN, .SLOTS, .slotsVon(art), .ersetze(liste, neu) → { liste, entfernt }
//   Gorod.kleidung.puppe(figur, liste, { neu }) → SVG-Text der Papierpuppe (liste = [{ id, art, farbe }…])
//   Gorod.kleidung.symbol(art, farbe, figur) → SVG-Text eines einzelnen Kleidungsstücks (ohne Körper)

(function () {
    const G = Gorod;

    // ------------------------------------------------------------------ Arten und Slots
    const SLOTS = {
        kleid: ['oben', 'unten'], anzug: ['jacke', 'unten'], rock: ['unten'], hose: ['unten'], jeans: ['unten'],
        pulli: ['oben'], bluse: ['oben'], hemd: ['oben'], sakko: ['jacke'], mantel: ['mantel'], jacke: ['mantel'],
        schal: ['hals'], krawatte: ['kragen'], guertel: ['taille'], muetze: ['kopf'], handschuhe: ['haende'],
        pumps: ['fuesse'], schuhe: ['fuesse'], stiefel: ['fuesse'], socken: ['socken'], tasche: ['tasche']
    };
    const ARTEN = Object.keys(SLOTS);
    const slotsVon = (art) => SLOTS[art] || [];
    // Zeichenreihenfolge von unten nach oben
    const Z = { socken: 0, rock: 1, hose: 1, jeans: 1, pumps: 2, schuhe: 2, stiefel: 2, pulli: 3, bluse: 3, hemd: 3, kleid: 3,
        guertel: 4, krawatte: 5, sakko: 6, mantel: 7, jacke: 7, schal: 8, muetze: 9, handschuhe: 10, tasche: 11 };

    // Ein neues Teil verdrängt alles, das einen seiner Slots belegt
    function ersetze(liste, neu) {
        const s = slotsVon(neu.art), bleibt = [], weg = [];
        liste.forEach(x => (slotsVon(x.art).some(z => s.includes(z)) ? weg : bleibt).push(x));
        return { liste: [...bleibt, neu], entfernt: weg };
    }

    // ------------------------------------------------------------------ Farben
    const hexZu = (c) => { c = String(c || '#888888').replace('#', ''); return [0, 2, 4].map(i => parseInt(c.substr(i, 2), 16) || 0); };
    const zuHex = (a) => '#' + a.map(v => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, '0')).join('');
    const dunkler = (c, f = 0.62) => zuHex(hexZu(c).map(v => v * f));
    const heller = (c, f = 0.35) => zuHex(hexZu(c).map(v => v + (255 - v) * f));
    const HAUT = '#f2dcc4', HAUT_RAND = '#c9ab8c', MESSING = '#c9a24a';
    const st = (c, f = 0.6, w = 1.4) => `fill="${c}" stroke="${dunkler(c, f)}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
    const r1 = (x) => Math.round(x * 10) / 10;

    // ------------------------------------------------------------------ Körper (Papierpuppe, Vorderansicht)
    // viewBox 0 0 200 360; Arme als dicke Striche vom Schulterpunkt zur Hand
    function geo(figur) {
        const g = figur === 'm'
            ? { sl: 60, sr: 140, wl: 76, wr: 124, hl: 72, hr: 128, fuss: 16 }
            : { sl: 66, sr: 134, wl: 80, wr: 120, hl: 66, hr: 134, fuss: 19 };
        g.figur = figur === 'm' ? 'm' : 'f';
        g.al = g.sl - 12; g.ar = g.sr + 12;               // Hand (x) links / rechts, y = 197
        g.fl = 100 - g.fuss; g.fr = 100 + g.fuss;         // Fußmitte links / rechts
        return g;
    }
    // Punkt auf dem Arm in Höhe y (seite −1 = links im Bild, +1 = rechts)
    function armX(g, seite, y) {
        const t = (y - 86) / 104;
        return seite < 0 ? g.sl + 5 - 17 * t : g.sr - 5 + 17 * t;
    }
    function koerper(g) {
        const a = (s) => `<line x1="${s < 0 ? g.sl + 5 : g.sr - 5}" y1="86" x2="${s < 0 ? g.al : g.ar}" y2="190" stroke="${HAUT_RAND}" stroke-width="16.5" stroke-linecap="round"/>
            <line x1="${s < 0 ? g.sl + 5 : g.sr - 5}" y1="86" x2="${s < 0 ? g.al : g.ar}" y2="190" stroke="${HAUT}" stroke-width="14" stroke-linecap="round"/>`;
        const bein = (s) => {
            const aussen = s < 0 ? g.hl + 3 : g.hr - 3, innen = s < 0 ? 99 : 101;
            const fussA = s < 0 ? g.fl - 10 : g.fr + 10, fussI = s < 0 ? g.fl + 10 : g.fr - 10;
            return `<path d="M${aussen} 196 L${innen} 196 L${s < 0 ? fussI : fussI} 332 L${fussA} 332 Z" ${st(HAUT, 0.82, 1.2)}/>
                <ellipse cx="${s < 0 ? g.fl : g.fr}" cy="338" rx="11.5" ry="7" ${st(HAUT, 0.82, 1.2)}/>`;
        };
        const haar = g.figur === 'f'
            ? `<path d="M77 36 Q75 6 100 6 Q125 6 123 36 Q126 58 118 70 L108 56 L92 56 L82 70 Q74 58 77 36Z" fill="#7a5338" stroke="#4e3322" stroke-width="1.4" stroke-linejoin="round"/>`
            : '';
        const haarVorn = g.figur === 'f'
            ? `<path d="M80 34 Q82 12 100 12 Q118 12 120 34 Q112 22 100 24 Q88 22 80 34Z" fill="#7a5338" stroke="#4e3322" stroke-width="1.2" stroke-linejoin="round"/>`
            : `<path d="M80 32 Q78 10 100 10 Q122 10 120 32 Q114 20 100 22 Q86 20 80 32Z" fill="#4a3a2e" stroke="#2e231b" stroke-width="1.2" stroke-linejoin="round"/>`;
        return `${haar}
            ${bein(-1)}${bein(1)}
            <path d="M92 66 L108 66 L110 76 L90 76Z" ${st(HAUT, 0.82, 1.2)}/>
            <path d="M92 70 Q${g.sl + 8} 72 ${g.sl + 4} 82 L${g.wl - 1} 172 L${g.hl} 204 Q100 212 ${g.hr} 204 L${g.wr + 1} 172 L${g.sr - 4} 82 Q${g.sr - 8} 72 108 70Z" ${st(HAUT, 0.82, 1.2)}/>
            ${a(-1)}${a(1)}
            <circle cx="${g.al}" cy="197" r="8" ${st(HAUT, 0.82, 1.2)}/><circle cx="${g.ar}" cy="197" r="8" ${st(HAUT, 0.82, 1.2)}/>
            <ellipse cx="100" cy="38" rx="19" ry="24" ${st(HAUT, 0.82, 1.2)}/>
            ${haarVorn}
            <circle cx="92.5" cy="40" r="1.7" fill="#4a3a2e"/><circle cx="107.5" cy="40" r="1.7" fill="#4a3a2e"/>
            <path d="M94 50 Q100 55 106 50" fill="none" stroke="#a5614c" stroke-width="1.5" stroke-linecap="round"/>`;
    }

    // ------------------------------------------------------------------ Kleidungsstücke
    // Ärmel: Strich entlang des Arms von der Schulter bis y, mit Bündchen
    function aermel(g, c, bis, breite, bund = true) {
        const eine = (s) => {
            const x1 = s < 0 ? g.sl + 5 : g.sr - 5, x2 = armX(g, s, bis), x3 = armX(g, s, bis - 7);
            return `<line x1="${x1}" y1="86" x2="${r1(x2)}" y2="${bis}" stroke="${dunkler(c)}" stroke-width="${breite + 2.8}" stroke-linecap="butt"/>
                <circle cx="${x1}" cy="86" r="${breite / 2 + 1.4}" fill="${dunkler(c)}"/>
                <line x1="${x1}" y1="86" x2="${r1(x2)}" y2="${bis}" stroke="${c}" stroke-width="${breite}" stroke-linecap="butt"/>
                <circle cx="${x1}" cy="86" r="${breite / 2}" fill="${c}"/>
                ${bund ? `<line x1="${r1(x3)}" y1="${bis - 7}" x2="${r1(x2)}" y2="${bis}" stroke="${dunkler(c, 0.8)}" stroke-width="${breite + 1.5}" stroke-linecap="butt"/>` : ''}`;
        };
        return eine(-1) + eine(1);
    }
    function rumpf(g, c, laenge, extra = '') {
        const d = `M${g.sl + 4} 80 Q${g.sl + 8} 72 92 70 H108 Q${g.sr - 8} 72 ${g.sr - 4} 80 L${g.wr + 1} 172 L${g.hr - 1} ${laenge} Q100 ${laenge + 6} ${g.hl + 1} ${laenge} L${g.wl - 1} 172 Z`;
        return `<path d="${d}" ${st(c)}/>${extra}`;
    }
    function saumBand(g, c, laenge) {
        return `<path d="M${g.hl + 1} ${laenge - 9} Q100 ${laenge - 3} ${g.hr - 1} ${laenge - 9} L${g.hr - 1} ${laenge} Q100 ${laenge + 6} ${g.hl + 1} ${laenge}Z" fill="${dunkler(c, 0.85)}" stroke="${dunkler(c)}" stroke-width="1" stroke-linejoin="round"/>`;
    }

    const TEIL = {
        pulli(c, g) {
            return aermel(g, c, 180, 17) + rumpf(g, c, 192, saumBand(g, c, 192) +
                `<path d="M88 71 Q100 86 112 71Z" fill="${HAUT}"/><path d="M86 70 Q100 90 114 70" fill="none" stroke="${dunkler(c, 0.8)}" stroke-width="5" stroke-linecap="round"/>
                 <path d="M${g.sl + 10} 100 Q${g.sl + 12} 130 ${g.wl + 2} 160" fill="none" stroke="${dunkler(c, 0.9)}" stroke-width="1" opacity=".5"/>`);
        },
        bluse(c, g) {
            const h = heller(c, 0.3);
            return aermel(g, c, 176, 15) + rumpf(g, c, 188,
                `<path d="M91 70 L100 98 L109 70Z" fill="${HAUT}"/>
                 <path d="M91 70 L100 98 L84 90 L82 76Z" fill="${h}" stroke="${dunkler(c)}" stroke-width="1.3" stroke-linejoin="round"/>
                 <path d="M109 70 L100 98 L116 90 L118 76Z" fill="${h}" stroke="${dunkler(c)}" stroke-width="1.3" stroke-linejoin="round"/>
                 <path d="M100 98 V186" stroke="${dunkler(c, 0.8)}" stroke-width="1" opacity=".6"/>
                 ${[112, 130, 148, 166].map(y => `<circle cx="100" cy="${y}" r="1.7" fill="${heller(c, 0.6)}" stroke="${dunkler(c, 0.7)}" stroke-width=".6"/>`).join('')}`);
        },
        hemd(c, g) {
            const h = heller(c, 0.22);
            return aermel(g, c, 182, 16) + rumpf(g, c, 198,
                `<path d="M92 70 L100 86 L108 70Z" fill="${HAUT}"/>
                 <path d="M91 68 L100 88 L84 92 L82 74Z" fill="${h}" stroke="${dunkler(c)}" stroke-width="1.3" stroke-linejoin="round"/>
                 <path d="M109 68 L100 88 L116 92 L118 74Z" fill="${h}" stroke="${dunkler(c)}" stroke-width="1.3" stroke-linejoin="round"/>
                 <path d="M100 88 V196" stroke="${dunkler(c, 0.75)}" stroke-width="1.1"/>
                 ${[104, 124, 144, 164, 184].map(y => `<circle cx="100" cy="${y}" r="1.8" fill="${heller(c, 0.7)}" stroke="${dunkler(c, 0.7)}" stroke-width=".6"/>`).join('')}
                 <path d="M${g.sl + 14} 112 h14 v13 q-7 4 -14 0Z" fill="none" stroke="${dunkler(c, 0.75)}" stroke-width="1.1"/>`);
        },
        kleid(c, g) {
            return aermel(g, c, 118, 17, false) +
                `<path d="M${g.sl + 4} 80 Q${g.sl + 8} 72 92 70 H108 Q${g.sr - 8} 72 ${g.sr - 4} 80 L${g.wr + 1} 168 L${g.hr + 14} 262 Q100 272 ${g.hl - 14} 262 L${g.wl - 1} 168 Z" ${st(c)}/>
                 <path d="M88 71 Q100 92 112 71Z" fill="${HAUT}"/><path d="M87 70 Q100 94 113 70" fill="none" stroke="${dunkler(c, 0.8)}" stroke-width="2.4" stroke-linecap="round"/>
                 <path d="M${g.wl - 1} 164 H${g.wr + 1} V176 H${g.wl - 1}Z" fill="${dunkler(c, 0.82)}" stroke="${dunkler(c)}" stroke-width="1"/>
                 <path d="M${g.wl + 6} 178 L${g.hl - 8} 262 M100 178 V268 M${g.wr - 6} 178 L${g.hr + 8} 262" stroke="${dunkler(c, 0.8)}" stroke-width="1" opacity=".5" fill="none"/>`;
        },
        rock(c, g) {
            return `<path d="M${g.wl - 2} 166 H${g.wr + 2} L${g.hr + 16} 262 Q100 272 ${g.hl - 16} 262Z" ${st(c)}/>
                <path d="M${g.wl - 2} 166 H${g.wr + 2} V178 H${g.wl - 2}Z" fill="${dunkler(c, 0.82)}" stroke="${dunkler(c)}" stroke-width="1"/>
                <path d="M${g.wl + 4} 180 L${g.hl - 10} 262 M92 180 L88 268 M108 180 L112 268 M${g.wr - 4} 180 L${g.hr + 10} 262" stroke="${dunkler(c, 0.8)}" stroke-width="1" opacity=".55" fill="none"/>`;
        },
        hose(c, g, jeans) {
            const d = `M${g.wl - 2} 168 H${g.wr + 2} L${g.hr} 196 L${g.hr - 2} 316 H107 L100 208 L93 316 H${g.hl + 2} L${g.hl} 196 Z`;
            const naht = jeans ? heller(c, 0.55) : dunkler(c, 0.8);
            return `<path d="${d}" ${st(c)}/>
                <path d="M${g.wl - 2} 168 H${g.wr + 2} V178 H${g.wl - 2}Z" fill="${dunkler(c, 0.85)}" stroke="${dunkler(c)}" stroke-width="1"/>
                <path d="M100 178 V208" stroke="${naht}" stroke-width="1.1" ${jeans ? 'stroke-dasharray="2 1.6"' : ''}/>
                ${jeans
                    ? `<path d="M${g.wl + 2} 178 Q${g.wl + 12} 196 ${g.wl + 24} 182 M${g.wr - 2} 178 Q${g.wr - 12} 196 ${g.wr - 24} 182" fill="none" stroke="${naht}" stroke-width="1.2" stroke-dasharray="2 1.6"/>
                       <path d="M${g.hl + 4} 200 L${g.hl + 6} 314 M${g.hr - 4} 200 L${g.hr - 6} 314" stroke="${naht}" stroke-width="1.1" stroke-dasharray="2 1.6" fill="none"/>
                       <circle cx="${g.wl + 5}" cy="180" r="1.7" fill="${MESSING}"/><circle cx="${g.wr - 5}" cy="180" r="1.7" fill="${MESSING}"/>
                       <path d="M${g.hl + 2} 306 H${g.hl + 21} M${g.hr - 2} 306 H${g.hr - 21}" stroke="${naht}" stroke-width="1.1" stroke-dasharray="2 1.6"/>`
                    : `<path d="M84 186 L${g.fl + 1} 312 M116 186 L${g.fr - 1} 312" stroke="${dunkler(c, 0.78)}" stroke-width="1" opacity=".6" fill="none"/>`}
                <circle cx="100" cy="173" r="2" fill="${jeans ? MESSING : heller(c, 0.5)}" stroke="${dunkler(c, 0.7)}" stroke-width=".6"/>`;
        },
        jeans(c, g) { return TEIL.hose(c, g, true); },
        sakko(c, g) {
            const l = dunkler(c, 0.8);
            const platte = (s) => {
                const x = (v) => (s < 0 ? v : 200 - v);
                return `<path d="M${x(g.sl + 4)} 80 Q${x(g.sl + 8)} 72 ${x(91)} 70 L${x(95)} 122 L${x(95)} 208 Q${x((g.hl + 95) / 2)} 214 ${x(g.hl - 2)} 206 L${x(g.wl - 2)} 172 Z" ${st(c)}/>
                    <path d="M${x(91)} 70 L${x(95)} 124 L${x(80)} 106 L${x(84)} 88 Z" fill="${l}" stroke="${dunkler(c, 0.5)}" stroke-width="1.2" stroke-linejoin="round"/>
                    <circle cx="${x(97)}" cy="152" r="2" fill="${dunkler(c, 0.7)}"/><circle cx="${x(97)}" cy="176" r="2" fill="${dunkler(c, 0.7)}"/>
                    <path d="M${x(g.sl + 17)} 132 L${x(g.sl + 29)} 130" stroke="${dunkler(c, 0.7)}" stroke-width="1.6" stroke-linecap="round"/>
                    <path d="M${x(g.wl + 2)} 190 h12" stroke="${dunkler(c, 0.7)}" stroke-width="1.4" stroke-linecap="round"/>`;
            };
            return aermel(g, c, 182, 19) + platte(-1) + platte(1);
        },
        mantel(c, g) {
            const l = dunkler(c, 0.8);
            const platte = (s) => {
                const x = (v) => (s < 0 ? v : 200 - v);
                return `<path d="M${x(g.sl + 2)} 80 Q${x(g.sl + 6)} 71 ${x(90)} 69 L${x(97)} 118 L${x(97)} 270 Q${x(80)} 276 ${x(g.hl - 12)} 268 L${x(g.wl - 4)} 172 Z" ${st(c)}/>
                    <path d="M${x(90)} 69 L${x(97)} 120 L${x(76)} 104 L${x(80)} 84 Z" fill="${l}" stroke="${dunkler(c, 0.5)}" stroke-width="1.2" stroke-linejoin="round"/>
                    ${[148, 176, 204].map(y => `<circle cx="${x(92)}" cy="${y}" r="2.3" fill="${dunkler(c, 0.65)}"/>`).join('')}
                    <path d="M${x(g.wl + 2)} 210 l12 4" stroke="${dunkler(c, 0.7)}" stroke-width="1.5" stroke-linecap="round"/>`;
            };
            return aermel(g, c, 192, 21) + platte(-1) + platte(1);
        },
        jacke(c, g) {
            const l = dunkler(c, 0.8);
            return aermel(g, c, 188, 20) +
                `<path d="M${g.sl + 2} 80 Q${g.sl + 6} 71 90 69 H110 Q${g.sr - 6} 71 ${g.sr - 2} 80 L${g.wr + 3} 172 L${g.hr + 2} 214 Q100 222 ${g.hl - 2} 214 L${g.wl - 3} 172 Z" ${st(c)}/>
                 <path d="M${g.hl - 1} 205 Q100 213 ${g.hr + 1} 205 L${g.hr + 2} 214 Q100 222 ${g.hl - 2} 214Z" fill="${l}" stroke="${dunkler(c, 0.55)}" stroke-width="1" stroke-linejoin="round"/>
                 <path d="M86 68 Q100 78 114 68 L113 82 Q100 92 87 82Z" fill="${l}" stroke="${dunkler(c, 0.5)}" stroke-width="1.2" stroke-linejoin="round"/>
                 <path d="M100 86 V208" stroke="${dunkler(c, 0.5)}" stroke-width="1.6"/>
                 <path d="M100 86 V208" stroke="${heller(c, 0.5)}" stroke-width="1" stroke-dasharray="1.6 1.6"/>
                 <path d="M${g.wl - 1} 176 l14 12 M${g.wr + 1} 176 l-14 12" stroke="${dunkler(c, 0.6)}" stroke-width="1.4" stroke-linecap="round" fill="none"/>`;
        },
        schal(c, g) {
            return `<path d="M96 88 L113 83 L119 152 L99 157 Z" ${st(c)}/>
                <path d="M97.5 134 L117.5 129 M98.2 142 L118.2 137" stroke="${dunkler(c, 0.75)}" stroke-width="3" fill="none"/>
                <path d="M99 157 L119 152 M102 157 l0 6 M108 156 l0 6 M114 154.5 l0 6" stroke="${dunkler(c, 0.7)}" stroke-width="1.4" stroke-linecap="round" fill="none"/>
                <path d="M79 64 Q100 82 121 64 L125 81 Q100 99 75 81 Z" ${st(c)}/>
                <path d="M76.5 72 Q100 90 123.5 72" stroke="${dunkler(c, 0.75)}" stroke-width="3" fill="none"/>`;
        },
        krawatte(c, g) {
            return `<path d="M94.5 73 H105.5 L104 87 H96 Z" ${st(c)}/>
                <path d="M96 87 H104 L109 152 L100 164 L91 152 Z" ${st(c)}/>
                <path d="M97 112 L104 108 M96 124 L106 119 M95.5 136 L107 130" stroke="${heller(c, 0.45)}" stroke-width="2" opacity=".75" fill="none"/>`;
        },
        guertel(c, g) {
            return `<path d="M${g.wl - 2} 169 H${g.wr + 2} V179 H${g.wl - 2}Z" ${st(c)}/>
                <path d="M${g.wl} 174 H${g.wr}" stroke="${heller(c, 0.4)}" stroke-width=".8" stroke-dasharray="2 2" opacity=".8"/>
                <rect x="92" y="166" width="16" height="16" rx="2" fill="none" stroke="${MESSING}" stroke-width="2.6"/>
                <path d="M96 174 H104" stroke="${MESSING}" stroke-width="2" stroke-linecap="round"/>`;
        },
        muetze(c, g) {
            return `<path d="M79 36 Q76 6 100 6 Q124 6 121 36 Q100 31 79 36Z" ${st(c)}/>
                <path d="M78.5 29 Q100 24 121.5 29 L121 40 Q100 35 79 40Z" fill="${dunkler(c, 0.85)}" stroke="${dunkler(c)}" stroke-width="1.2" stroke-linejoin="round"/>
                <path d="M86 28 V38 M93 26.5 V37 M100 26 V36.5 M107 26.5 V37 M114 28 V38" stroke="${dunkler(c, 0.7)}" stroke-width="1" opacity=".7"/>
                <circle cx="100" cy="5" r="6" ${st(heller(c, 0.25))}/>`;
        },
        handschuhe(c, g) {
            const eins = (x, s) => `<path d="M${x - 8} 181 h16 v8 h-16Z" fill="${dunkler(c, 0.85)}" stroke="${dunkler(c)}" stroke-width="1.2" stroke-linejoin="round"/>
                <path d="M${x - 8} 189 Q${x - 11} 205 ${x} 209 Q${x + 11} 205 ${x + 8} 189Z" ${st(c)}/>
                <ellipse cx="${x + s * 9}" cy="197" rx="3.4" ry="6.5" transform="rotate(${s * -22} ${x + s * 9} 197)" ${st(c)}/>
                <path d="M${x - 3} 192 V203 M${x + 3} 192 V203" stroke="${dunkler(c, 0.75)}" stroke-width="1" opacity=".6"/>`;
            return eins(g.al, 1) + eins(g.ar, -1);
        },
        pumps(c, g) {
            const eins = (x) => `<path d="M${x - 9.5} 328 Q${x} 326 ${x + 9.5} 328 L${x + 10} 340 Q${x + 4} 351 ${x} 354 Q${x - 4} 351 ${x - 10} 340Z" ${st(c)}/>
                <path d="M${x - 6} 328 Q${x} 340 ${x + 6} 328" fill="${HAUT}" stroke="${dunkler(c, 0.7)}" stroke-width="1"/>
                <path d="M${x - 8} 341 Q${x} 346 ${x + 8} 341" fill="none" stroke="${heller(c, 0.5)}" stroke-width="1" opacity=".7"/>`;
            return eins(g.fl) + eins(g.fr);
        },
        schuhe(c, g) {
            const eins = (x) => `<path d="M${x - 10} 326 H${x + 10} L${x + 11} 336 Q${x + 15} 340 ${x + 14} 346 Q${x} 352 ${x - 14} 346 Q${x - 15} 340 ${x - 11} 336Z" ${st(c)}/>
                <path d="M${x - 14} 347.5 Q${x} 354 ${x + 14} 347.5" fill="none" stroke="${dunkler(c, 0.45)}" stroke-width="2.6" stroke-linecap="round"/>
                <path d="M${x - 6} 330 h12 M${x - 6.5} 334 h13 M${x - 7} 338 h14" stroke="${heller(c, 0.55)}" stroke-width="1.1" opacity=".8"/>
                <path d="M${x - 5} 340 Q${x} 344 ${x + 5} 340" fill="none" stroke="${dunkler(c, 0.7)}" stroke-width="1"/>`;
            return eins(g.fl) + eins(g.fr);
        },
        stiefel(c, g) {
            const eins = (x) => `<path d="M${x - 11} 256 H${x + 11} L${x + 12} 334 Q${x + 16} 338 ${x + 15} 346 Q${x} 352 ${x - 15} 346 Q${x - 16} 338 ${x - 12} 334Z" ${st(c)}/>
                <path d="M${x - 11} 256 H${x + 11} V266 H${x - 11}Z" fill="${heller(c, 0.18)}" stroke="${dunkler(c)}" stroke-width="1.1" stroke-linejoin="round"/>
                <path d="M${x - 15} 347.5 Q${x} 354 ${x + 15} 347.5" fill="none" stroke="${dunkler(c, 0.45)}" stroke-width="2.6" stroke-linecap="round"/>
                <path d="M${x - 8} 272 Q${x - 7} 300 ${x - 8} 328" stroke="${heller(c, 0.35)}" stroke-width="1.6" fill="none" opacity=".55"/>`;
            return eins(g.fl) + eins(g.fr);
        },
        socken(c, g) {
            const eins = (x) => `<path d="M${x - 9} 298 H${x + 9} L${x + 10} 338 Q${x} 344 ${x - 10} 338Z" ${st(c)}/>
                <path d="M${x - 9} 301 H${x + 9} M${x - 9.2} 306 H${x + 9.2}" stroke="${dunkler(c, 0.7)}" stroke-width="1.8" opacity=".8"/>`;
            return eins(g.fl) + eins(g.fr);
        },
        tasche(c, g) {
            const x = g.al;
            return `<path d="M${x - 9} 212 Q${x} 184 ${x + 9} 212" fill="none" stroke="${dunkler(c, 0.7)}" stroke-width="3.6" stroke-linecap="round"/>
                <rect x="${x - 17}" y="210" width="34" height="28" rx="5" ${st(c)}/>
                <path d="M${x - 17} 218 Q${x} 232 ${x + 17} 218" fill="${dunkler(c, 0.9)}" stroke="${dunkler(c, 0.55)}" stroke-width="1.1"/>
                <circle cx="${x}" cy="226" r="2.6" fill="${MESSING}" stroke="${dunkler(MESSING, 0.7)}" stroke-width=".8"/>`;
        }
    };

    // ------------------------------------------------------------------ Zusammensetzen
    function zerlege(liste) {
        const t = [];
        liste.forEach(it => {
            if (it.art === 'anzug') { t.push({ ...it, art: 'hose', z: Z.hose }); t.push({ ...it, art: 'sakko', z: Z.sakko }); }
            else if (TEIL[it.art]) t.push({ ...it, z: Z[it.art] });
        });
        return t.sort((a, b) => a.z - b.z);
    }
    function teileSvg(g, liste, neu) {
        return zerlege(liste).map(t =>
            `<g class="kl-teil${neu && t.id === neu ? ' kl-neu' : ''}" data-id="${G.esc(t.id || t.art)}">${TEIL[t.art](t.farbe || '#888888', g)}</g>`).join('');
    }
    function puppe(figur, liste, o = {}) {
        const g = geo(figur);
        return `<svg class="kl-puppe" viewBox="0 0 200 362" role="img" aria-label="Papierpuppe">
            <ellipse cx="100" cy="352" rx="64" ry="7" fill="rgba(60,40,20,.16)"/>
            ${koerper(g)}${teileSvg(g, liste || [], o.neu)}</svg>`;
    }

    // Ausschnitt je Art (x, y, Breite, Höhe) für das einzelne Stück
    const AUSSCHNITT = {
        kleid: [46, 60, 108, 216], rock: [50, 158, 100, 118], hose: [62, 160, 76, 164], jeans: [62, 160, 76, 164],
        pulli: [36, 62, 128, 138], bluse: [38, 62, 124, 134], hemd: [36, 62, 128, 146], jacke: [34, 60, 132, 168],
        mantel: [30, 58, 140, 222], anzug: [32, 60, 136, 268], sakko: [34, 60, 132, 160],
        schal: [66, 58, 68, 112], krawatte: [82, 68, 36, 100], guertel: [66, 160, 68, 30], muetze: [70, 0, 60, 46],
        handschuhe: [28, 174, 144, 40], pumps: [56, 322, 88, 36], schuhe: [56, 320, 88, 36], stiefel: [56, 252, 88, 104],
        socken: [56, 294, 88, 52]
    };
    function symbol(art, farbe, figur) {
        const g = geo(figur);
        if (art === 'handschuhe') { g.al = 80; g.ar = 120; }        // zwei Handschuhe nebeneinander statt an den Armen
        const v = art === 'tasche' ? [g.al - 24, 180, 48, 62] : art === 'handschuhe' ? [54, 176, 92, 36] : (AUSSCHNITT[art] || [0, 0, 200, 362]);
        return `<svg class="kl-symbol" viewBox="${v.join(' ')}" role="img" aria-hidden="true">
            ${teileSvg(g, [{ id: art, art, farbe }], null)}</svg>`;
    }

    G.kleidung = { ARTEN, SLOTS, slotsVon, ersetze, puppe, symbol };

    // ------------------------------------------------------------------ Baustein
    function naryad(ctx) {
        const N = ctx.inhalt.naryad;
        const woerter = ctx.inhalt.woerter;
        const q = (s) => ctx.tafel.querySelector(s);
        const figur = N.figur === 'm' ? 'm' : 'f';
        const wortVon = (id) => woerter.find(w => w.id === id);
        const hsVon = (id) => { const w = wortVon(id); return w && w.hotspot; };
        const idZuHs = {};
        Object.keys(N.teile).forEach(id => { const h = hsVon(id); if (h) idZuHs[h] = id; });
        let deck = [], i = 0, richtig = 0, fehler = 0, hilfe = false, tipps = 0, fehlPruef = 0, gesperrt = false, laufend = true, letzte = [];
        let an = [];                                       // angezogene Teile: [{ id, art, farbe, akk, akk_de }]

        const raum = (daten) => { if (ctx.raum3d) { try { ctx.raum3d.aktion('naryad', daten); } catch (e) { /* Raum ohne Aktion */ } } };
        const raumListe = (neu) => raum({ teile: an.map(t => ({ id: t.id, art: t.art, farbe: t.farbe })), neu: neu || null });
        const aktuelle = () => deck[i];

        function mischen() {
            const neu = G.mischen(N.aufgaben.filter(a => !letzte.includes(a.id)));
            const alt = G.mischen(N.aufgaben.filter(a => letzte.includes(a.id)));
            return neu.concat(alt).slice(0, Math.min(N.runde || 6, N.aufgaben.length));
        }

        // Was fehlt (Gruppen ohne getragene Alternative), was ist zu viel (Teile in keiner Gruppe)?
        function stand() {
            const a = aktuelle(), tragen = new Set(an.map(t => t.id));
            const alle = new Set(a.soll.flat());
            return {
                fehlend: a.soll.filter(gr => !gr.some(id => tragen.has(id))),
                zuviel: an.filter(t => !alle.has(t.id))
            };
        }

        function aufbauen() {
            ctx.tafel.innerHTML = `
              <header class="tafel-kopf">
                <h2>${G.esc(N.titel)}</h2>
                <p>${G.esc(N.text || '')}</p>
              </header>
              <div class="hoer-buehne">
                <button class="hoer-knopf" id="nochmal" title="Nochmal hören">🔊</button>
                <div class="auftrag-satz"><div class="hoer-frage" id="frage">…</div></div>
              </div>
              <div class="gram-box" id="satz-gram" hidden></div>
              <div class="auftrag-knoepfe">
                <button class="hilfe-knopf" id="uebersetzen" title="Satz auf Deutsch zeigen (zählt als Hilfe)"><span class="flagge" aria-hidden="true"></span>Übersetzung</button>
                <button class="hilfe-knopf" id="tipp" title="Ein Tipp (zählt als Hilfe)">💡 Tipp</button>
                <button class="hilfe-knopf" id="hinfuehren" title="Hingehen und zeigen, was als Nächstes fehlt (zählt als Hilfe)">🧭 Hinführen</button>
                ${ctx.raum3d ? '<button class="hilfe-knopf" id="puppe-hin" title="Zur Schaufensterpuppe im Raum gehen">👀 Puppe ansehen</button>' : ''}
              </div>
              <div class="uebersetzung" id="uebersetzung"></div>
              <div class="hinweis-karte auftrag-tipp" id="hinweis" hidden></div>
              <div class="np-buehne">
                <div class="np-puppe" id="np-puppe"></div>
                <div class="np-liste">
                  <div class="np-kopf"><span class="ru">${G.esc(N.puppe_ru || 'На манеке́не')}</span><small>${G.esc(N.puppe_de || 'Auf der Schaufensterpuppe')}</small></div>
                  <div class="np-chips" id="np-chips"></div>
                  <p class="np-leer" id="np-leer">Noch nichts an. Tippe im Raum auf die Sachen – sie erscheinen hier.</p>
                  <button class="knopf-haupt" id="fertig" disabled>✓ Гото́во – fertig</button>
                </div>
              </div>
              <div class="balken"><div id="balken-fuellung"></div></div>
              <div class="rueckmeldung" id="rueckmeldung"></div>
              <div id="ergebnis"></div>`;
            q('#nochmal').addEventListener('click', () => sprich());
            q('#uebersetzen').addEventListener('click', uebersetzen);
            q('#tipp').addEventListener('click', tipp);
            q('#hinfuehren').addEventListener('click', hinfuehren);
            q('#fertig').addEventListener('click', pruefen);
            const ph = q('#puppe-hin');
            if (ph) ph.addEventListener('click', () => { try { ctx.raum3d.aktion('naryad_hin'); } catch (e) { /* Raum ohne Aktion */ } });
        }

        function sprich() {
            const a = aktuelle();
            if (!a) return;
            const knopf = q('#nochmal');
            knopf.classList.add('spricht');
            ctx.sage(a.ru).then(() => knopf.classList.remove('spricht'));
        }

        function zeichne(neu, markiere) {
            q('#np-puppe').innerHTML = G.kleidung.puppe(figur, an, { neu });
            const chips = q('#np-chips');
            chips.innerHTML = an.map(t => `<span class="np-chip ${markiere && markiere[t.id] ? markiere[t.id] : ''}" data-id="${G.esc(t.id)}" title="${G.esc(t.akk_de || '')}">
                <i class="np-farbe" style="background:${G.esc(t.farbe)}"></i>
                <span class="np-text"><span class="ru">${G.esc(t.akk)}</span><small>${G.esc(t.akk_de || '')}</small></span>
                ${gesperrt ? '' : `<button class="np-aus" title="Wieder ausziehen" aria-label="${G.esc(t.akk)} ausziehen">×</button>`}</span>`).join('');
            chips.querySelectorAll('.np-aus').forEach(b => b.addEventListener('click', () => ausziehen(b.closest('.np-chip').dataset.id)));
            q('#np-leer').hidden = an.length > 0;
            q('#fertig').disabled = gesperrt || !an.length;
        }

        function meldung(html, art = '') {
            const rm = q('#rueckmeldung');
            rm.className = 'rueckmeldung ' + art;
            rm.innerHTML = html;
        }

        function aufgabe() {
            const a = aktuelle();
            if (!a || !laufend) return;
            fehler = 0; hilfe = false; tipps = 0; fehlPruef = 0; gesperrt = false; an = [];
            ctx.entmarkiere('tipp'); ctx.entmarkiere('richtig'); ctx.entmarkiere('falsch');
            G.satz(q('#frage'), a.ru, { box: q('#satz-gram'), de: a.de });   // Antippen = Erklärung holen: Übersetzung zuerst
            q('#satz-gram').hidden = true;
            q('#uebersetzung').textContent = '';
            ['#uebersetzen', '#tipp', '#hinfuehren'].forEach(s => q(s).classList.remove('benutzt'));
            const h = q('#hinweis'); h.hidden = true; h.textContent = '';
            meldung('');
            q('#balken-fuellung').style.width = (i / deck.length * 100) + '%';
            zeichne(null);
            raumListe(null);
            sprich();
            const n = deck[i + 1];
            if (n) Stimmen.vorabladen(n.ru);
        }

        function uebersetzen() {
            const a = aktuelle();
            if (!a || gesperrt) return;
            hilfe = true;
            q('#uebersetzung').textContent = a.de;
            q('#uebersetzen').classList.add('benutzt');
        }

        function ersterFehlender() {
            const s = stand();
            return s.fehlend.length ? s.fehlend[0][0] : null;
        }

        function tipp() {
            const a = aktuelle();
            if (!a || gesperrt) return;
            hilfe = true; tipps++;
            q('#tipp').classList.add('benutzt');
            const h = q('#hinweis');
            h.textContent = '💡 ' + (a.hinweis || 'Hör den Satz noch einmal genau an.');
            h.hidden = false;
            h.classList.remove('auf'); void h.offsetWidth; h.classList.add('auf');
            if (tipps >= 2) { const id = ersterFehlender(); if (id) ctx.markiere(hsVon(id), 'tipp'); }
        }

        function hinfuehren() {
            const a = aktuelle();
            if (!a || gesperrt) return;
            hilfe = true;
            q('#hinfuehren').classList.add('benutzt');
            const id = ersterFehlender();
            if (id) { ctx.fuehreZu(hsVon(id)); return; }
            meldung('<span class="auftrag-wo">Es fehlt nichts mehr – schau, ob etwas zu viel ist, und tippe dann auf „Гото́во“.</span>', 'np-info');
        }

        function anziehen(id) {
            const t = N.teile[id];
            const schon = an.find(x => x.id === id);
            if (schon) {                                          // nur ansagen
                ctx.sage(t.akk);
                meldung(`<span class="auftrag-wo">Das hat die Puppe schon an: <strong>${G.esc(t.akk)}</strong> <span class="de">– ${G.esc(t.akk_de || '')}</span></span>`, 'np-info');
                return;
            }
            const neu = { id, art: t.art, farbe: t.farbe, akk: t.akk, akk_de: t.akk_de };
            const erg = G.kleidung.ersetze(an, neu);
            an = erg.liste;
            ctx.entmarkiere('tipp');
            zeichne(id);
            raumListe(id);
            ctx.sage(t.akk);
            const weg = erg.entfernt.map(x => `<strong>${G.esc(x.akk)}</strong>`).join(', ');
            meldung(`<span class="auftrag-wo">✓ Angezogen: <strong>${G.esc(t.akk)}</strong> <span class="de">– ${G.esc(t.akk_de || '')}</span>
                ${weg ? `<br><span class="klein">Dafür ist ${weg} wieder ausgezogen.</span>` : ''}</span>`, 'np-info');
        }

        function ausziehen(id) {
            if (gesperrt) return;
            const t = an.find(x => x.id === id);
            if (!t) return;
            an = an.filter(x => x.id !== id);
            zeichne(null);
            raumListe(null);
            meldung(`<span class="auftrag-wo">Ausgezogen: <strong>${G.esc(t.akk)}</strong> <span class="de">– ${G.esc(t.akk_de || '')}</span></span>`, 'np-info');
        }

        ctx.beiKlick = (hsId) => {
            if (gesperrt || !laufend || !aktuelle()) return;
            const id = idZuHs[hsId];
            if (id) { anziehen(id); return; }
            const w = woerter.find(x => x.hotspot === hsId);       // ein Wort der Stufen, aber nichts zum Anziehen
            if (w) {
                ctx.sage(w.ru);
                meldung(`<span class="auftrag-wo"><strong>${G.esc(w.ru)}</strong> <span class="de">– ${G.esc(w.de)}</span></span><span class="auftrag-erkl">Das kann man nicht anziehen. Such die Kleidung aus dem Satz.</span>`, 'np-info');
            }
        };

        function pruefen() {
            const a = aktuelle();
            if (!a || gesperrt || !an.length) return;
            const s = stand();
            if (!s.fehlend.length && !s.zuviel.length) { treffer(a); return; }
            fehler++;
            const markiere = {};
            s.zuviel.forEach(t => { markiere[t.id] = 'falsch'; });
            if (s.fehlend.length) fehlPruef++;
            const teile = [];
            s.zuviel.forEach(t => {
                const erkl = (a.falsch || {})[t.id] || 'Das gehört nicht zu dem, was du anziehen sollst.';
                teile.push(`<div class="np-fehl"><span class="auftrag-wo">Zu viel: <strong>${G.esc(t.akk)}</strong> <span class="de">– ${G.esc(t.akk_de || '')}</span></span><span class="auftrag-erkl">${G.esc(erkl)}</span></div>`);
            });
            if (s.fehlend.length) {
                if (fehlPruef < 2) {
                    const n = s.fehlend.length;
                    teile.push(`<div class="np-fehl"><span class="auftrag-wo">${n === 1 ? 'Es fehlt noch <strong>1 Teil</strong>.' : `Es fehlen noch <strong>${n} Teile</strong>.`}</span></div>`);
                } else {
                    s.fehlend.forEach(gr => {
                        const t = gr.map(id => N.teile[id]).filter(Boolean);
                        teile.push(`<div class="np-fehl"><span class="auftrag-wo">Es fehlt: <strong>${t.map(x => G.esc(x.akk)).join(' / ')}</strong> <span class="de">– ${G.esc(t.map(x => x.akk_de || '').join(' / '))}</span></span></div>`);
                    });
                }
            }
            zeichne(null, markiere);
            meldung(`${teile.join('')}<span class="klein np-nochmal">Hör den Satz noch einmal – oder nimm den 💡 Tipp.</span>`, 'schlecht');
            if (fehler >= 3) {                                    // wer dreimal danebenliegt, bekommt den Pfeil von selbst
                hilfe = true;
                const id = ersterFehlender();
                if (id) ctx.markiere(hsVon(id), 'tipp');
            }
        }

        function treffer(a) {
            gesperrt = true;
            if (fehler === 0 && !hilfe) richtig++;
            ctx.entmarkiere('tipp');
            zeichne(null, Object.fromEntries(an.map(t => [t.id, 'richtig'])));
            meldung(`<span class="auftrag-wo">✓ <strong>Richtig angezogen!</strong></span>
                ${a.danach ? `<div class="auftrag-danach"><span class="ru" id="danach-ru"></span><span class="de">${G.esc(a.danach.de)}</span></div>` : ''}
                <div class="knopf-reihe auftrag-weiter"><button class="knopf-haupt" id="weiter">${i + 1 >= deck.length ? 'Ergebnis' : 'Weiter'} <span>→</span></button></div>`, 'gut');
            const rm = q('#rueckmeldung');
            if (a.danach) G.satz(rm.querySelector('#danach-ru'), a.danach.ru, { box: G.gramBox(rm), de: a.danach.de });
            rm.querySelector('#weiter').addEventListener('click', weiter);
            ctx.sage(a.danach ? a.danach.ru : 'Хорошо́!');
        }

        function weiter() {
            if (!laufend) return;
            i++;
            if (i >= deck.length) ende(); else aufgabe();
        }

        function ende() {
            const n = deck.length;
            const sterne = richtig >= n * 0.85 ? 3 : richtig >= n * 0.6 ? 2 : 1;
            const bisher = ctx.stand.naryad_bestes || 0;
            ctx.stand.naryad_bestes = Math.max(bisher, richtig);
            ctx.speichern();
            ctx.entmarkiere('richtig'); ctx.entmarkiere('tipp');
            q('#balken-fuellung').style.width = '100%';
            meldung('');
            const naechste = ctx.modul.stufen[ctx.modul.stufen.indexOf('naryad') + 1];
            const titel = naechste && ((ctx.modul.stufen_titel || {})[naechste] || (G.STUFEN_TITEL || {})[naechste] || naechste);
            q('#ergebnis').innerHTML = `
              <div class="ergebnis">
                <div class="sterne">${G.sterne(sterne)}</div>
                <p><strong>${richtig} von ${n}</strong> auf Anhieb richtig angezogen.</p>
                ${bisher && bisher > richtig ? `<p class="klein">Bestes Ergebnis bisher: ${bisher} von ${n}</p>` : ''}
                <div class="knopf-reihe">
                  <button class="knopf-zweit" id="nochmal-runde">↻ Noch eine Runde</button>
                  ${naechste ? `<button class="knopf-haupt" id="naechste">Weiter: ${G.esc(titel)} <span>→</span></button>` : ''}
                </div>
              </div>`;
            q('.hoer-buehne').classList.add('fertig');
            q('#nochmal-runde').addEventListener('click', runde);
            const nk = q('#naechste');
            if (nk) nk.addEventListener('click', () => ctx.zuStufe(naechste));
            ctx.sage(sterne === 3 ? 'Отли́чно!' : 'Хорошо́!');
        }

        function runde() {
            if (deck.length) letzte = deck.map(a => a.id);
            deck = mischen();
            i = 0; richtig = 0;
            aufbauen();
            aufgabe();
        }

        runde();
        return () => {
            laufend = false;
            ctx.entmarkiere('tipp'); ctx.entmarkiere('richtig'); ctx.entmarkiere('falsch');
            raum(null);
        };
    }

    G.bausteine.naryad = { klickbar: true, start: naryad };
})();
