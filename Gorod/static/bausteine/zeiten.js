// Baustein „Küchenuhr“ (Küche, Stufe zeiten)
// Eine Übersicht mit sechs kurzen Übungen (je eine Runde mit 7–8 Aufgaben, Sterne) und einer Merkkarte:
//   wecker  – Wera sagt „Яйцо́ ва́рится де́сять мину́т“, man stellt den Küchenwecker (Drehen, Ziehen oder ±-Knöpfe)
//   uhr     – Wanduhr lesen (ро́вно … без че́тверти … пятна́дцать мину́т пя́того) und nach Gehör stellen
//   menge   – мину́ту/мину́ты/мину́т und час/часа́/часо́в mit echten Kochzeiten
//   fertig  – „Wann ist das Essen fertig?“ (в пять часо́в / че́рез два часа́)
//   reihe   – снача́ла – пото́м – зате́м – в конце́ am Zeitstrahl, до/по́сле + Genitiv
//   dauer   – вари́ть де́сять мину́т ↔ свари́ть за де́сять мину́т, на / за / че́рез, полчаса́, полтора́ часа́
//
// Nutzt aus inhalt.json: zeiten { kochzeiten[], timer[], bruch[], bruch_aufgaben[], reihen[], reihe_marken[], doposle[], aspekt[], praep[], merk[] }
// (erzeugt von werkzeuge/kukhnya/zeiten.py). Zahlen, Uhrzeiten und Mengenformen berechnet der Baustein mit Zahlwort.
// 3D-Raum: ctx.raum3d.aktion('uhr', {h, m}) und aktion('wecker', {min, klingelt}) zeigen dasselbe an; beim Start geht man mit
// aktion('platz', {fuer: 'uhr'}) zur Uhr. Ohne 3D (ctx.raum3d == null) arbeitet alles nur in der Tafel.
// Bestes Ergebnis: ctx.stand.zeiten = { sterne: {<form>: n}, best: {<form>: richtig} }.
// Tests: Gorod.bausteine.zeiten.regeln (reine Funktionen) und Gorod.bausteine.zeiten._test (aktuelle Lösung, Setzen).

(function () {
    const U = '\u0301';
    const gross = (t) => t.charAt(0).toUpperCase() + t.slice(1);
    const klein = (t) => t.charAt(0).toLowerCase() + t.slice(1);
    const zufall = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
    const wahl = (liste) => liste[Math.floor(Math.random() * liste.length)];
    const mm = (m) => (m < 10 ? '0' : '') + m;
    const reduziert = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

    // =====================================================================================================
    // Reine Regeln (ohne Oberfläche, von außen prüfbar)
    // =====================================================================================================
    const Z = {};
    Z.zw = (n) => Zahlwort.zahlwort(n);
    // weibliche Zahl: одна́ / две; im Akkusativ одну́ (одну́ мину́ту)
    Z.zwFem = (n, akk) => Z.zw(n).replace(/оди\u0301н$/, akk ? 'одну\u0301' : 'одна\u0301').replace(/(^|\s)два$/, '$1две');
    Z.minForm = (n) => Zahlwort.form(n, 'мину\u0301ту', 'мину\u0301ты', 'мину\u0301т');
    Z.stdForm = (n) => Zahlwort.form(n, 'час', 'часа\u0301', 'часо\u0301в');
    Z.minAkk = (n) => `${Z.zwFem(n, true)} ${Z.minForm(n)}`;                       // «пять мину́т», «одну́ мину́ту»
    Z.stdAkk = (n) => (n === 1 ? 'час' : `${Z.zw(n)} ${Z.stdForm(n)}`);            // «два часа́», «час»
    Z.stdNom = Z.stdAkk;                                                             // «Сейча́с три часа́» – gleiche Form
    Z.vStd = (n) => `в ${Z.stdAkk(n)}`;                                              // «в час», «в пять часо́в»
    Z.klasse = (n) => { const z = n % 100, e = n % 10; return z >= 11 && z <= 14 ? 'viele' : e === 1 ? 'eins' : e >= 2 && e <= 4 ? 'wenige' : 'viele'; };
    Z.dauerAkk = (n, art) => (art === 'std' ? Z.stdAkk(n) : Z.minAkk(n));
    Z.formen = (art) => (art === 'std' ? ['час', 'часа\u0301', 'часо\u0301в'] : ['мину\u0301ту', 'мину\u0301ты', 'мину\u0301т']);
    Z.richtigeForm = (n, art) => Zahlwort.form(n, ...Z.formen(art));
    Z.budet = (rod) => (rod === 'pl' ? 'бу\u0301дут' : 'бу\u0301дет');
    Z.gotov = (rod) => ({ m: 'гото\u0301в', f: 'гото\u0301ва', n: 'гото\u0301во', pl: 'гото\u0301вы' }[rod]);

    // ---- Uhrzeiten ----
    const NAECHSTE = (h) => (h % 12) + 1;
    const GEN_MIN = { 5: 'пяти\u0301', 10: 'десяти\u0301', 15: 'че\u0301тверти', 20: 'двадцати\u0301', 25: 'двадцати\u0301 пяти\u0301' };
    Z.ordGen = (n) => Zahlwort.ordinal(n, 'gen');
    Z.nomH = (n) => (n === 1 ? 'час' : Z.zw(n));
    Z.variante = (m) => (m === 0 ? 'rovno' : m === 30 ? 'polovina' : m === 15 || m === 45 ? 'chetvert' : m >= 40 && m !== 45 ? 'bez' : 'minuty');
    // Zeit ohne „Сейча́с“. digital: 15 Minuten als «пятна́дцать мину́т пя́того»; rovno: «ро́вно» davor
    Z.zeitRu = (h, m, { digital = false, rovno = false } = {}) => {
        const nh = NAECHSTE(h);
        if (m === 0) return `${rovno ? 'ро\u0301вно ' : ''}${Z.stdNom(h)}`;
        if (m === 30) return `полови\u0301на ${Z.ordGen(nh)}`;
        if (m === 15) return digital ? `пятна\u0301дцать мину\u0301т ${Z.ordGen(nh)}` : `че\u0301тверть ${Z.ordGen(nh)}`;
        if (m === 45) return `без че\u0301тверти ${Z.nomH(nh)}`;
        if (m > 30 && m < 60 && m !== 35) return `без ${GEN_MIN[60 - m]} ${Z.nomH(nh)}`;
        return `${Z.zw(m)} ${Z.minForm(m)} ${Z.ordGen(nh)}`;
    };
    Z.zeitSatz = (h, m, opt) => `Сейча\u0301с ${Z.zeitRu(h, m, opt)}.`;
    Z.zeitZiffern = (h, m) => `${h}:${mm(m)} Uhr`;
    Z.zeitDe = (h, m) => {
        const nh = NAECHSTE(h);
        if (m === 0) return `Es ist genau ${h} Uhr.`;
        const wort = m === 15 ? `Viertel nach ${h}` : m === 30 ? `halb ${nh}` : m === 45 ? `Viertel vor ${nh}`
            : m < 30 || m === 35 ? `${m} Minuten nach ${h}` : `${60 - m} Minuten vor ${nh}`;
        return `Es ist ${wort} (${Z.zeitZiffern(h, m)}).`;
    };
    // Minuten, die auf der jeweiligen Stufe vorkommen (1: nur volle Stunden … 5: alles)
    Z.POOL = { 1: [0], 2: [0, 30], 3: [0, 15, 30, 45], 4: [0, 5, 10, 15, 20, 25, 30, 45], 5: [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55] };
    Z.NEU = { 1: [0], 2: [30], 3: [15, 45], 4: [5, 10, 20, 25], 5: [35, 40, 50, 55] };
    Z.TIPP = {
        rovno: 'ро\u0301вно + Stundenzahl: 1 → час, 2–4 → часа\u0301, 5–12 → часо\u0301в. „ро\u0301вно три часа\u0301“ = genau 3 Uhr.',
        polovina: 'полови\u0301на + die NÄCHSTE Stunde (Genitiv) – genau wie im Deutschen: „halb fünf“ = 4:30, russisch „полови\u0301на пя\u0301того“.',
        chetvert: 'че\u0301тверть + nächste Stunde (Genitiv): „че\u0301тверть пя\u0301того“ = 4:15 (Viertel nach vier). „без че\u0301тверти пять“ = 4:45 (Viertel vor fünf).',
        minuty: 'N мину\u0301т + nächste Stunde (Genitiv): „пять мину\u0301т пя\u0301того“ = 4:05 – die fünfte Stunde hat vor 5 Minuten begonnen.',
        bez: 'без + Minuten bis zur vollen Stunde (Genitiv) + nächste Stunde: „без десяти\u0301 пять“ = 10 Minuten vor 5 = 4:50.'
    };
    Z.naechsteStunde = NAECHSTE;

    // =====================================================================================================
    // Töne
    // =====================================================================================================
    function klingeln() {
        if (!(window.Stimmen && Stimmen.darfTon && Stimmen.darfTon())) return;
        try {
            const ac = klingeln.ac || (klingeln.ac = new (window.AudioContext || window.webkitAudioContext)());
            const t0 = ac.currentTime + 0.02;
            for (let i = 0; i < 10; i++) {
                const t = t0 + i * 0.11;
                [2093, 2637].forEach((f, k) => {
                    const o = ac.createOscillator(), g = ac.createGain();
                    o.type = 'sine'; o.frequency.value = f;
                    g.gain.setValueAtTime(0.0001, t);
                    g.gain.exponentialRampToValueAtTime(k ? 0.05 : 0.09, t + 0.008);
                    g.gain.exponentialRampToValueAtTime(0.0001, t + 0.1);
                    o.connect(g); g.connect(ac.destination);
                    o.start(t); o.stop(t + 0.12);
                });
            }
        } catch (e) { /* kein Ton – nicht schlimm */ }
    }

    // =====================================================================================================
    // Bilder: Wanduhr und Küchenwecker (gemalt, mit Bewegung)
    // =====================================================================================================
    let idZaehler = 0;
    const kreis = (cx, cy, r, w) => [cx + r * Math.sin(w * Math.PI / 180), cy - r * Math.cos(w * Math.PI / 180)];
    // Zeiger gleiten auf kürzestem Weg zum Ziel (Winkel wächst weiter, springt nie zurück)
    const naher = (alt, ziel) => alt + (((ziel - alt) % 360 + 540) % 360 - 180);

    // Gemeinsamer Zeiger-Eingabe-Helfer: liefert den Winkel (0–360, oben = 0) des Zeigers im SVG
    function winkelImSvg(svg, e, cx, cy) {
        const pt = svg.createSVGPoint();
        pt.x = e.clientX; pt.y = e.clientY;
        const p = pt.matrixTransform(svg.getScreenCTM().inverse());
        const w = Math.atan2(p.x - cx, -(p.y - cy)) * 180 / Math.PI;
        return (w + 360) % 360;
    }

    // ---- Wanduhr ----
    function uhrBauen({ klein = false, anfassbar = false, beiAenderung = null, h = 12, m = 0, titel = 'Wanduhr' } = {}) {
        const id = 'zu' + (++idZaehler);
        const el = document.createElement('div');
        el.className = 'zt-uhr' + (klein ? ' klein' : '') + (anfassbar ? ' anfassbar' : '');
        let marken = '', zahlen = '';
        for (let i = 0; i < 60; i++) {
            const gross5 = i % 5 === 0;
            const [x1, y1] = kreis(100, 100, gross5 ? 69 : 73, i * 6), [x2, y2] = kreis(100, 100, 78, i * 6);
            marken += `<line x1="${x1.toFixed(2)}" y1="${y1.toFixed(2)}" x2="${x2.toFixed(2)}" y2="${y2.toFixed(2)}" class="${gross5 ? 'stunde' : 'minute'}"/>`;
        }
        for (let i = 1; i <= 12; i++) {
            if (klein && i % 3) continue;
            const [x, y] = kreis(100, 100, 56, i * 30);
            zahlen += `<text x="${x.toFixed(2)}" y="${(y + (klein ? 8 : 6)).toFixed(2)}" class="zahl" text-anchor="middle">${i}</text>`;
        }
        // Ornament: zwölf Gschel-Tropfen zwischen den Strichen und dem Rahmen
        let tropfen = '';
        for (let i = 0; i < 12; i++) { const [x, y] = kreis(100, 100, 82.5, i * 30 + 15); tropfen += `<circle cx="${x.toFixed(2)}" cy="${y.toFixed(2)}" r="1.5" class="tropfen"/>`; }
        el.innerHTML = `
          <svg viewBox="0 0 200 200" role="img" aria-label="${titel}">
            <defs>
              <radialGradient id="${id}-f" cx="38%" cy="32%" r="80%"><stop offset="0" stop-color="#fffdf7"/><stop offset="1" stop-color="#efe3cb"/></radialGradient>
              <linearGradient id="${id}-r" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8a5a35"/><stop offset=".5" stop-color="#5e3920"/><stop offset="1" stop-color="#3f2413"/></linearGradient>
              <linearGradient id="${id}-m" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f0cf84"/><stop offset="1" stop-color="#a97a28"/></linearGradient>
            </defs>
            <circle cx="100" cy="100" r="98" fill="url(#${id}-r)"/>
            <circle cx="100" cy="100" r="90" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="1.2"/>
            <circle cx="100" cy="100" r="88" fill="url(#${id}-m)"/>
            <circle cx="100" cy="100" r="85" fill="url(#${id}-f)"/>
            <circle cx="100" cy="100" r="85" fill="none" stroke="rgba(94,57,32,.35)" stroke-width="1"/>
            ${tropfen}
            ${marken}
            <circle cx="100" cy="100" r="66" fill="none" stroke="#2b5fa8" stroke-width=".8" stroke-dasharray="1.5 3.2" opacity=".55"/>
            ${zahlen}
            <g class="zeiger zh"><path d="M100 110 C94 104 94 94 97 86 L100 58 L103 86 C106 94 106 104 100 110Z" class="hand"/></g>
            <g class="zeiger zm"><path d="M100 112 L97.6 100 L99 34 L100 28 L101 34 L102.4 100Z" class="hand"/><circle cx="100" cy="30" r="5.6" class="griff"/></g>
            <circle cx="100" cy="100" r="6.2" fill="url(#${id}-m)" stroke="#6f4d17" stroke-width=".8"/><circle cx="100" cy="100" r="2" fill="#2a211c"/>
          </svg>`;
        const svg = el.querySelector('svg'), zh = el.querySelector('.zh'), zm = el.querySelector('.zm');
        let aH = 0, aM = 0, H = h, M = m, gesperrt = false;
        const api = {
            el,
            lies: () => ({ h: H, m: M }),
            setze(h2, m2, glatt = true) {
                H = ((h2 - 1) % 12 + 12) % 12 + 1; M = m2;
                el.classList.toggle('sprung', !glatt || reduziert());
                aM = naher(aM, M * 6);
                aH = naher(aH, (H % 12) * 30 + M * 0.5);
                zm.style.transform = `rotate(${aM}deg)`;
                zh.style.transform = `rotate(${aH}deg)`;
            },
            sperre(b) { gesperrt = b; el.classList.toggle('gesperrt', b); },
            // Stunde ±1, Minuten ±n (mit Übertrag)
            schiebe(dh, dm) {
                let m3 = M + dm, h3 = H + dh;
                while (m3 >= 60) { m3 -= 60; h3++; }
                while (m3 < 0) { m3 += 60; h3--; }
                api.setze(h3, m3); if (beiAenderung) beiAenderung(H, M);
            }
        };
        api.setze(h, m, false);
        if (anfassbar) {
            let zieht = false;
            const ziehe = (e, erst) => {
                if (!zieht || gesperrt) return;
                const roh = winkelImSvg(svg, e, 100, 100) / 6;                   // 0 … 60 (Minuten)
                let m2 = Math.round(roh) % 60;
                const naechste5 = Math.round(roh / 5) * 5;
                if (Math.abs(roh - naechste5) < 1.1) m2 = naechste5 % 60;         // Magnet auf die Fünfer
                let h2 = H;
                if (!erst && M >= 45 && m2 <= 14) h2++;                          // über die Zwölf hinaus: nächste Stunde
                else if (!erst && M <= 14 && m2 >= 45) h2--;
                if (m2 !== M || h2 !== H) { api.setze(h2, m2); el.classList.add('zieht'); if (beiAenderung) beiAenderung(H, M); }
            };
            svg.addEventListener('pointerdown', (e) => { if (gesperrt) return; zieht = true; svg.setPointerCapture(e.pointerId); el.classList.add('zieht'); ziehe(e, true); });
            svg.addEventListener('pointermove', (e) => ziehe(e, false));
            const ende = () => { zieht = false; el.classList.remove('zieht'); };
            svg.addEventListener('pointerup', ende); svg.addEventListener('pointercancel', ende);
        }
        return api;
    }

    // ---- Küchenwecker (Eieruhr) ----
    function weckerBauen({ beiAenderung = null, min = 0 } = {}) {
        const id = 'zw' + (++idZaehler);
        const el = document.createElement('div');
        el.className = 'zt-wecker';
        let marken = '', zahlen = '';
        for (let i = 0; i < 60; i++) {
            const f = i % 5 === 0;
            const [x1, y1] = kreis(120, 140, f ? 66 : 71, i * 6), [x2, y2] = kreis(120, 140, 76, i * 6);
            marken += `<line x1="${x1.toFixed(2)}" y1="${y1.toFixed(2)}" x2="${x2.toFixed(2)}" y2="${y2.toFixed(2)}" class="${f ? 'stunde' : 'minute'}"/>`;
        }
        for (let i = 1; i <= 12; i++) {
            const [x, y] = kreis(120, 140, 54, i * 30);
            zahlen += `<text x="${x.toFixed(2)}" y="${(y + 5).toFixed(2)}" class="zahl" text-anchor="middle">${i * 5}</text>`;
        }
        el.innerHTML = `
          <svg viewBox="0 0 240 262" role="img" aria-label="Küchenwecker">
            <defs>
              <radialGradient id="${id}-k" cx="35%" cy="28%" r="85%"><stop offset="0" stop-color="#ea7a62"/><stop offset=".55" stop-color="#c8553d"/><stop offset="1" stop-color="#8f2f20"/></radialGradient>
              <radialGradient id="${id}-f" cx="38%" cy="30%" r="85%"><stop offset="0" stop-color="#fffdf7"/><stop offset="1" stop-color="#eee0c5"/></radialGradient>
              <linearGradient id="${id}-m" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4d68c"/><stop offset="1" stop-color="#a97a28"/></linearGradient>
            </defs>
            <ellipse cx="120" cy="254" rx="84" ry="7" fill="rgba(42,33,28,.18)"/>
            <g class="wellen">
              <path d="M34 82 q-12 10 -14 30" /><path d="M22 66 q-20 18 -22 50" />
              <path d="M206 82 q12 10 14 30" /><path d="M218 66 q20 18 22 50" />
            </g>
            <g class="koerper">
              <path d="M62 226 l-12 26 q-2 5 4 5 h14 l10 -22Z" fill="url(#${id}-m)" stroke="#6f4d17" stroke-width="1"/>
              <path d="M178 226 l12 26 q2 5 -4 5 h-14 l-10 -22Z" fill="url(#${id}-m)" stroke="#6f4d17" stroke-width="1"/>
              <path d="M52 66 C52 42 66 28 80 28 C94 28 108 42 108 66 Z" fill="url(#${id}-m)" stroke="#6f4d17" stroke-width="1.2" transform="rotate(-20 80 66)"/>
              <path d="M132 66 C132 42 146 28 160 28 C174 28 188 42 188 66 Z" fill="url(#${id}-m)" stroke="#6f4d17" stroke-width="1.2" transform="rotate(20 160 66)"/>
              <g class="hammer"><line x1="120" y1="56" x2="120" y2="26" stroke="#4a4038" stroke-width="3" stroke-linecap="round"/><circle cx="120" cy="22" r="6.5" fill="url(#${id}-m)" stroke="#6f4d17" stroke-width="1"/></g>
              <circle cx="120" cy="150" r="100" fill="url(#${id}-k)" stroke="#7a2718" stroke-width="2"/>
              <path d="M50 108 A82 82 0 0 1 110 58" fill="none" stroke="rgba(255,255,255,.4)" stroke-width="7" stroke-linecap="round"/>
              <circle cx="120" cy="150" r="91" fill="none" stroke="url(#${id}-m)" stroke-width="5"/>
              <circle cx="120" cy="150" r="85" fill="url(#${id}-f)"/>
              <g transform="translate(0 10)">
                <circle cx="120" cy="140" r="80" fill="none" stroke="#2b5fa8" stroke-width=".8" stroke-dasharray="1.5 3.2" opacity=".5"/>
                <path class="keil" d=""/>
                ${marken}${zahlen}
                <g class="zeiger"><line x1="120" y1="152" x2="120" y2="70" stroke="#2a211c" stroke-width="3.2" stroke-linecap="round"/><circle cx="120" cy="70" r="6.5" class="griff"/></g>
                <circle cx="120" cy="140" r="8.5" fill="url(#${id}-m)" stroke="#6f4d17" stroke-width="1"/><circle cx="120" cy="140" r="3" fill="#2a211c"/>
              </g>
            </g>
          </svg>
          <div class="zt-dzinn" aria-hidden="true">Дзинь-дзинь!</div>`;
        const svg = el.querySelector('svg'), keil = el.querySelector('.keil'), zeiger = el.querySelector('.zeiger');
        // Der innere Teil ist um 10 nach unten verschoben (translate); Mittelpunkt der Zeiger für die Eingabe: (120, 150)
        let M = min, a = 0, gesperrt = false;
        const api = {
            el,
            lies: () => M,
            setze(neu, glatt = true) {
                M = Math.max(0, Math.min(60, Math.round(neu)));
                el.classList.toggle('sprung', !glatt || reduziert());
                a = M * 6;                                    // 60 = volle Runde (kein Zurückdrehen über oben)
                zeiger.style.transform = `rotate(${a}deg)`;
                keil.setAttribute('d', keilPfad(M));
            },
            klingelt(an) { el.classList.toggle('klingelt', !!an); },
            sperre(b) { gesperrt = b; el.classList.toggle('gesperrt', b); }
        };
        function keilPfad(m) {
            if (m <= 0) return '';
            if (m >= 60) return 'M120 140 m-77 0 a77 77 0 1 0 154 0 a77 77 0 1 0 -154 0Z';
            const [x, y] = kreis(120, 140, 77, m * 6);
            return `M120 140 L120 63 A77 77 0 ${m > 30 ? 1 : 0} 1 ${x.toFixed(2)} ${y.toFixed(2)}Z`;
        }
        api.setze(min, false);
        let zieht = false;
        const ziehe = (e, erst) => {
            if (!zieht || gesperrt) return;
            const roh = winkelImSvg(svg, e, 120, 150) / 6;
            let m2 = Math.round(roh) % 60;
            if (!erst) { if (M >= 45 && m2 <= 15) m2 = 60; else if (M <= 15 && m2 >= 45) m2 = 0; }   // an den Enden stehen bleiben
            else if (m2 === 0 && M === 60) m2 = 60;
            if (m2 !== M) { api.setze(m2); el.classList.add('zieht'); if (beiAenderung) beiAenderung(M); }
        };
        svg.addEventListener('pointerdown', (e) => { if (gesperrt) return; zieht = true; svg.setPointerCapture(e.pointerId); el.classList.add('zieht'); ziehe(e, true); });
        svg.addEventListener('pointermove', (e) => ziehe(e, false));
        const ende = () => { zieht = false; el.classList.remove('zieht'); };
        svg.addEventListener('pointerup', ende); svg.addEventListener('pointercancel', ende);
        api.schiebe = (d) => { api.setze(M + d); if (beiAenderung) beiAenderung(M); };
        return api;
    }

    // ---- kleine Bilder für die Übersicht ----
    const symbole = {
        wecker: () => `<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="36" r="20" fill="#c8553d" stroke="#7a2718" stroke-width="1.5"/><circle cx="32" cy="36" r="15" fill="#fbf7ef"/><path d="M32 36 V24 M32 36 L40 40" stroke="#2a211c" stroke-width="2.2" stroke-linecap="round"/><path d="M14 18 a9 9 0 0 1 16 -3 z" fill="#d6a446"/><path d="M50 18 a9 9 0 0 0 -16 -3 z" fill="#d6a446"/><path d="M20 54 l-3 6 M44 54 l3 6" stroke="#a97a28" stroke-width="3" stroke-linecap="round"/></svg>`,
        uhr: () => `<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="28" fill="#5e3920"/><circle cx="32" cy="32" r="24" fill="#d6a446"/><circle cx="32" cy="32" r="21.5" fill="#fbf7ef"/><path d="M32 32 L32 17 M32 32 L42 38" stroke="#2a211c" stroke-width="2.6" stroke-linecap="round"/><circle cx="32" cy="32" r="2.2" fill="#a97a28"/><g stroke="#2b5fa8" stroke-width="2" stroke-linecap="round"><path d="M32 12v3M32 49v3M12 32h3M49 32h3"/></g></svg>`,
        menge: () => `<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M18 8h28M18 56h28" stroke="#5e3920" stroke-width="4" stroke-linecap="round"/><path d="M20 10c0 14 12 14 12 22s-12 8-12 22M44 10c0 14-12 14-12 22s12 8 12 22" fill="none" stroke="#2b5fa8" stroke-width="2.4"/><path d="M24 48c3-6 13-6 16 0z" fill="#d6a446"/><path d="M26 15h12c-1 4-5 6-6 8-1-2-5-4-6-8z" fill="#d6a446"/></svg>`,
        fertig: () => (window.Gorod && typeof Gorod.speise === 'function' && Gorod.speise('borshch')) || symbole.uhr(),
        reihe: () => `<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M10 32h44" stroke="#2b5fa8" stroke-width="3" stroke-linecap="round"/><path d="M48 24l8 8-8 8" fill="none" stroke="#2b5fa8" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><circle cx="14" cy="32" r="7" fill="#c8553d"/><circle cx="32" cy="32" r="7" fill="#d6a446"/><circle cx="50" cy="32" r="0" fill="#1f4e47"/><text x="14" y="36" font-size="9" text-anchor="middle" fill="#fff" font-weight="700">1</text><text x="32" y="36" font-size="9" text-anchor="middle" fill="#fff" font-weight="700">2</text></svg>`,
        dauer: () => `<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="37" r="20" fill="#fbf7ef" stroke="#1f4e47" stroke-width="3"/><path d="M32 37 V24" stroke="#2a211c" stroke-width="2.4" stroke-linecap="round"/><path d="M32 37 L32 17 A20 20 0 0 1 49 47Z" fill="#c8553d" opacity=".55"/><rect x="28" y="8" width="8" height="6" rx="1.5" fill="#1f4e47"/><path d="M48 14l4 -4" stroke="#1f4e47" stroke-width="3" stroke-linecap="round"/></svg>`,
        merk: () => `<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="12" y="8" width="40" height="48" rx="4" fill="#fbf7ef" stroke="#a97a28" stroke-width="2.4"/><path d="M20 20h24M20 29h24M20 38h16" stroke="#2b5fa8" stroke-width="2.4" stroke-linecap="round"/><circle cx="46" cy="46" r="7" fill="#c8553d"/><path d="M46 42v4l3 2" stroke="#fff" stroke-width="1.8" stroke-linecap="round" fill="none"/></svg>`
    };

    // =====================================================================================================
    // Baustein
    // =====================================================================================================
    const FORMEN = [
        { id: 'wecker', nr: 1, titel: 'Wecker stellen', ru: 'Поста\u0301вь та\u0301ймер', text: 'Wera sagt, wie lange etwas kocht – du stellst den Küchenwecker.', runde: 7 },
        { id: 'uhr', nr: 2, titel: 'Wie spät ist es?', ru: 'Кото\u0301рый час?', text: 'Die Wanduhr lesen und nach Gehör stellen: von „genau drei“ bis „ohne Viertel fünf“.', runde: 8 },
        { id: 'menge', nr: 3, titel: 'Minuten und Stunden', ru: 'Мину\u0301ты и часы\u0301', text: 'мину\u0301ту, мину\u0301ты oder мину\u0301т? Die Zahl entscheidet.', runde: 8 },
        { id: 'fertig', nr: 4, titel: 'Wann ist es fertig?', ru: 'Когда\u0301 гото\u0301во?', text: 'Jetzt ist es drei Uhr, der Borschtsch kocht zwei Stunden: в … часо\u0301в, че\u0301рез …', runde: 7 },
        { id: 'reihe', nr: 5, titel: 'Der Reihe nach', ru: 'Снача\u0301ла – пото\u0301м', text: 'Zeitstrahl: снача\u0301ла, пото\u0301м, зате\u0301м, в конце\u0301 – und до / по\u0301сле.', runde: 7 },
        { id: 'dauer', nr: 6, titel: 'Wie lange? In wie viel Zeit?', ru: 'Ско\u0301лько вре\u0301мени?', text: 'вари\u0301ть де\u0301сять мину\u0301т, свари\u0301ть за …, на …, че\u0301рез …, полчаса\u0301.', runde: 7 }
    ];

    Gorod.bausteine.zeiten = {
        regeln: Z,
        _test: {},
        start(ctx) {
            const G = Gorod;
            const D = ctx.inhalt.zeiten;
            const stimme = 'weiblich';
            const R = ctx.raum3d || null;
            const T = Gorod.bausteine.zeiten._test;
            const q = (s) => ctx.tafel.querySelector(s);
            let laufend = true, aufraeumenAufgabe = null, token = 0;
            const speise = (id) => (typeof G.speise === 'function' ? G.speise(id) : '') || '';
            const zeiten = ctx.stand.zeiten = ctx.stand.zeiten || { sterne: {}, best: {} };
            zeiten.sterne = zeiten.sterne || {}; zeiten.best = zeiten.best || {};

            // ---------- 3D-Spiegelung ----------
            const r3 = (name, daten) => { try { return R ? R.aktion(name, daten) : undefined; } catch (e) { console.warn('Raum-Aktion', name, e); return undefined; } };
            let zuletzt = {}, wartend = {}, letzte = {};
            function spiegel(name, daten) {                       // höchstens ~12 Aufrufe je Sekunde (Ziehen); am Ende gilt der letzte Wert
                if (!R) return;
                letzte[name] = daten;
                const jetzt = performance.now();
                if (!wartend[name] && jetzt - (zuletzt[name] || 0) > 80) { zuletzt[name] = jetzt; r3(name, daten); return; }
                if (wartend[name]) return;
                wartend[name] = setTimeout(() => { wartend[name] = null; zuletzt[name] = performance.now(); if (laufend) r3(name, letzte[name]); }, 90);
            }
            const spiegelUhr = (h, m) => spiegel('uhr', { h, m });
            const spiegelWecker = (min, klingelt = false) => spiegel('wecker', { min, klingelt });
            function realeUhr() { const d = new Date(); r3('uhr', { h: d.getHours() % 12 || 12, m: d.getMinutes() }); }
            function platzUhr() { if (!R) return; const ort = r3('platz', { fuer: 'uhr' }); if (ort && R.geheZu) R.geheZu(ort); }

            // ---------- kleine Bausteine der Oberfläche ----------
            const rm = (t) => { t = t || ''; return t; };
            function speiseKarte(id, chip, icon) {
                const s = id ? speise(id) : (icon ? symbole[icon]() : '');
                return `<div class="zt-gericht">${s ? `<div class="zt-speise">${s}</div>` : ''}${chip ? `<div class="zt-chip">${G.esc(chip)}</div>` : ''}</div>`;
            }
            // Zeile mit Wera: Frage (antippbare Wörter), Hören, Hilfen
            function kopfZeile(host, f) {
                host.innerHTML = `
                  <div class="wo-frage zt-vera">
                    <button type="button" class="hoer-knopf klein zt-nochmal" title="Nochmal hören">🔊</button>
                    <div><div class="fp-frage zt-frage"></div><p class="gram-tipp" hidden>Antippen: jedes Wort erklärt sich</p></div>
                  </div>
                  <div class="gram-box zt-gram" hidden></div>
                  <div class="hilfe-zeile">
                    ${f.versteckt ? '<button type="button" class="hilfe-knopf zt-text" title="Den russischen Text zeigen">Text zeigen</button>' : ''}
                    ${f.deSichtbar ? '' : '<button type="button" class="hilfe-knopf zt-ueb" title="Auf Deutsch (zählt als Hilfe)"><span class="flagge" aria-hidden="true"></span>Übersetzung</button>'}
                    <span class="uebersetzung zt-uebtext"></span>
                  </div>`;
                const frageEl = host.querySelector('.zt-frage'), box = host.querySelector('.zt-gram'), uebText = host.querySelector('.zt-uebtext');
                let hilfe = false, textDa = !f.versteckt;
                const zeigeText = () => {
                    textDa = true;
                    G.satz(frageEl, f.ru, { box, de: f.de, stimme });
                };
                if (f.versteckt) frageEl.innerHTML = '<span class="zt-hoer">🔊 Hör gut zu …</span>'; else zeigeText();
                if (f.deSichtbar) uebText.innerHTML = `„${G.esc(f.de)}“`;
                const sprich = () => ctx.sage(f.sprich || f.ru, stimme);
                host.querySelector('.zt-nochmal').addEventListener('click', sprich);
                const bt = host.querySelector('.zt-text');
                if (bt) bt.addEventListener('click', () => { zeigeText(); bt.classList.add('benutzt'); });   // Text lesen zählt nicht als Hilfe (Wunsch des Nutzers)
                const bu = host.querySelector('.zt-ueb');
                if (bu) bu.addEventListener('click', () => {
                    hilfe = true; bu.classList.add('benutzt');
                    uebText.innerHTML = (f.versteckt && !textDa ? `${G.esc(f.ru)}<br>` : '') + `„${G.esc(f.de)}“`;
                });
                return { box, frageEl, hilfe: () => hilfe, zeigeText, sprich };
            }
            // grüne Auflösung: Satz mit antippbaren Wörtern, Übersetzung zuerst, Merke
            function loesungZeigen(rmEl, f) {
                rmEl.className = 'zt-rm rueckmeldung gut';
                rmEl.innerHTML = `✓ <strong class="zt-loesung"></strong>
                  <div class="zt-de">„${G.esc(f.loesungDe)}“</div>
                  ${f.merke ? `<div class="zt-merke">${f.merke}</div>` : ''}
                  <div class="gram-box zt-gram2" hidden></div>`;
                G.satz(rmEl.querySelector('.zt-loesung'), f.loesungRu, { box: rmEl.querySelector('.zt-gram2'), de: f.loesungDe, stimme });
            }
            // Regelkarte zu мину́та / час: drei Chips, der zutreffende leuchtet
            function regelChips(art, n) {
                const formen = Z.formen(art);
                const aktiv = Zahlwort.form(n, 0, 1, 2);
                const reihe = [['1', 'eins', '1, 21, 31 …'], ['2', 'wenige', '2–4, 22–24 …'], ['3', 'viele', '5–20, 25–30 … (11–14 immer!)']];
                return `<div class="zt-regel">${[0, 1, 2].map(i => `<div class="zt-rchip${i === aktiv ? ' an' : ''}"><b class="ru">${formen[i]}</b><small>${reihe[i][2]}</small></div>`).join('')}</div>`;
            }

            // =====================================================================================
            // Aufgabenarten
            // =====================================================================================
            // ---- Auswahl: Frage + Antwortknöpfe ----
            // f: { vorspann (HTML) | bauVorspann(el), ru, de, sprich?, versteckt?, deSichtbar?, optionen[{ru,de,ok,hinweis}], loesungRu, loesungDe, merke? }
            function wahlAufgabe(host, f, fertig) {
                host.innerHTML = `<div class="zt-vorspann"></div><div class="zt-kopf-ort"></div>
                  <div class="wo-optionen zt-optionen"></div><div class="rueckmeldung zt-rm"></div>`;
                const vor = host.querySelector('.zt-vorspann');
                if (f.vorspann) vor.innerHTML = f.vorspann;
                const kopf = kopfZeile(host.querySelector('.zt-kopf-ort'), f);
                const box = host.querySelector('.zt-optionen'), rmEl = host.querySelector('.zt-rm');
                let fehler = 0, fertigGemeldet = false;
                const reihe = G.mischen(f.optionen);
                reihe.forEach((o, n) => {
                    const b = document.createElement('button');
                    b.type = 'button';
                    b.className = 'antwort wo-option';
                    b.style.animationDelay = (n * 0.05) + 's';
                    b.dataset.ok = o.ok ? '1' : '0';
                    b.innerHTML = `<span class="ru">${G.esc(o.ru)}</span>`;
                    b.addEventListener('click', () => {
                        if (fertigGemeldet || b.disabled) return;
                        if (o.ok) {
                            fertigGemeldet = true;
                            host.querySelectorAll('.zt-optionen .antwort').forEach(x => { x.disabled = true; });
                            b.classList.add('treffer');
                            if (f.nachher) f.nachher();
                            loesungZeigen(rmEl, f);
                            ctx.sage(f.loesungRu, stimme);
                            fertig(fehler === 0 && !kopf.hilfe());
                        } else {
                            fehler++;
                            b.classList.add('daneben'); b.disabled = true;
                            rmEl.className = 'zt-rm rueckmeldung schlecht';
                            rmEl.innerHTML = G.hinweisHtml(o.hinweis, o.ru, o.de);
                        }
                    });
                    box.appendChild(b);
                });
                T.aktuell = { art: 'wahl', meta: f.meta, klick: () => host.querySelector('.zt-optionen .antwort[data-ok="1"]').click(), falsch: () => { const x = host.querySelector('.zt-optionen .antwort[data-ok="0"]:not(:disabled)'); if (x) x.click(); } };
                if (f.start) f.start();
                kopf.sprich();
            }

            // ---- Einstellen: Wecker oder Wanduhr ----
            // f: { widget: 'wecker'|'uhr', start, ru, de, sprich?, versteckt, ziel, pruefe(wert) → null | Hinweis, loesungRu, loesungDe, merke?, anweisung }
            function stellAufgabe(host, f, fertig) {
                host.innerHTML = `<div class="zt-buehne"><div class="zt-widget"></div><div class="zt-ziffer" aria-live="polite"></div></div>
                  <div class="zt-regler"></div>
                  <div class="zt-anweisung">${f.anweisung}</div>
                  <div class="zt-kopf-ort"></div>
                  <div class="zt-aktionen"><button type="button" class="knopf-haupt zt-fertig">Passt so <span>✓</span></button><button type="button" class="knopf-zweit zt-zeig" hidden>Zeig es mir</button></div>
                  <div class="rueckmeldung zt-rm"></div>`;
                const ort = host.querySelector('.zt-widget'), ziffer = host.querySelector('.zt-ziffer'), regler = host.querySelector('.zt-regler');
                const kopf = kopfZeile(host.querySelector('.zt-kopf-ort'), f);
                const rmEl = host.querySelector('.zt-rm'), bFertig = host.querySelector('.zt-fertig'), bZeig = host.querySelector('.zt-zeig');
                let fehler = 0, zeigHilfe = false, aus = false, w, lies, setze;
                const anzeige = () => {
                    if (f.widget === 'wecker') { const m = w.lies(); ziffer.innerHTML = `<b>${m}</b> ${m === 1 ? 'Minute' : 'Minuten'}`; spiegelWecker(m, false); }
                    else { const { h, m } = w.lies(); ziffer.innerHTML = `<b>${h}:${mm(m)}</b> Uhr`; spiegelUhr(h, m); }
                };
                if (f.widget === 'wecker') {
                    w = weckerBauen({ beiAenderung: anzeige, min: f.start });
                    regler.innerHTML = [-5, -1, 1, 5].map(d => `<button type="button" class="zt-pm" data-d="${d}">${d > 0 ? '+' : '−'}${Math.abs(d)}</button>`).join('');
                    regler.querySelectorAll('.zt-pm').forEach(b => b.addEventListener('click', () => { if (!aus) w.schiebe(+b.dataset.d); }));
                    lies = () => w.lies(); setze = (v) => { w.setze(v); anzeige(); };
                } else {
                    w = uhrBauen({ anfassbar: true, beiAenderung: anzeige, h: f.start.h, m: f.start.m });
                    regler.innerHTML = `<div class="zt-gruppe"><span>Stunde</span><button type="button" class="zt-pm" data-h="-1">−</button><button type="button" class="zt-pm" data-h="1">+</button></div>
                      <div class="zt-gruppe"><span>Minuten</span><button type="button" class="zt-pm" data-m="-5">−5</button><button type="button" class="zt-pm" data-m="5">+5</button></div>`;
                    regler.querySelectorAll('.zt-pm').forEach(b => b.addEventListener('click', () => { if (!aus) w.schiebe(+(b.dataset.h || 0), +(b.dataset.m || 0)); }));
                    lies = () => w.lies(); setze = (v) => { w.setze(v.h, v.m); anzeige(); };
                }
                ort.appendChild(w.el);
                anzeige();
                function geschafft(mitHilfe) {
                    aus = true; w.sperre(true);
                    bFertig.hidden = true; bZeig.hidden = true;
                    regler.querySelectorAll('button').forEach(b => { b.disabled = true; });
                    if (f.widget === 'wecker') { w.klingelt(true); spiegelWecker(w.lies(), true); klingeln(); setTimeout(() => { if (laufend) { w.klingelt(false); spiegelWecker(w.lies(), false); } }, 2600); }
                    loesungZeigen(rmEl, f);
                    ctx.sage(f.loesungRu, stimme);
                    fertig(!mitHilfe && fehler === 0 && !kopf.hilfe());
                }
                bFertig.addEventListener('click', () => {
                    if (aus) return;
                    const h = f.pruefe(lies());
                    if (!h) { geschafft(false); return; }
                    fehler++;
                    rmEl.className = 'zt-rm rueckmeldung schlecht';
                    rmEl.innerHTML = h;
                    ort.classList.remove('wackeln'); void ort.offsetWidth; ort.classList.add('wackeln');
                    if (fehler >= 2) bZeig.hidden = false;
                });
                bZeig.addEventListener('click', () => { if (aus) return; setze(f.ziel); zeigHilfe = true; geschafft(true); });
                T.aktuell = { art: 'stell', widget: f.widget, ziel: f.ziel, ru: f.ru, setze: (v) => setze(v), klick: () => { setze(f.ziel); bFertig.click(); }, falsch: () => { setze(f.falschWert); bFertig.click(); } };
                aufraeumenAufgabe = () => { if (f.widget === 'wecker') { spiegelWecker(0, false); } };
                kopf.sprich();
            }

            // ---- Reihenfolge am Zeitstrahl ----
            function ordnenAufgabe(host, reihe, fertig) {
                const marken = D.reihe_marken, markenDe = ['Zuerst', 'Dann', 'Danach', 'Zum Schluss'];
                const satzRu = (i, s) => `${marken[i]} я ${s.ru}.`;
                const satzDe = (i, s) => `${markenDe[i]} ${s.de.replace(/^ich (\S+)/, '$1 ich')}.`;
                host.innerHTML = `<div class="zt-vorspann">${speiseKarte(reihe.bild, reihe.titel)}</div>
                  <div class="wo-frage zt-vera"><button type="button" class="hoer-knopf klein zt-nochmal" title="Nochmal hören">🔊</button>
                    <div><div class="fp-frage zt-frage"></div></div></div>
                  <div class="gram-box zt-gram" hidden></div>
                  <div class="zt-strahl">${marken.map((m, i) => `<div class="zt-slot" data-i="${i}"><span class="zt-punkt">${i + 1}</span><div class="zt-slottext"><b class="ru zt-marke">${m}</b><span class="zt-satz ru"></span></div></div>`).join('')}</div>
                  <div class="zt-karten"></div>
                  <div class="rueckmeldung zt-rm"></div>`;
                const box = host.querySelector('.zt-gram'), rmEl = host.querySelector('.zt-rm'), karten = host.querySelector('.zt-karten');
                const frage = 'Что снача\u0301ла? Что пото\u0301м?';
                G.satz(host.querySelector('.zt-frage'), frage, { box, de: 'Was zuerst? Was dann? Tippe die Schritte der Reihe nach an.', stimme });
                host.querySelector('.zt-nochmal').addEventListener('click', () => ctx.sage(frage, stimme));
                let n = 0, fehler = 0;
                const folge = reihe.schritte;
                G.mischen(folge.map((s, i) => i)).forEach(idx => {
                    const s = folge[idx];
                    const b = document.createElement('button');
                    b.type = 'button'; b.className = 'zt-karte'; b.dataset.i = idx;
                    b.innerHTML = `<span class="ru">${G.esc(s.ru)}</span><small>${G.esc(s.de)}</small>`;
                    b.addEventListener('click', () => {
                        if (b.disabled) return;
                        if (+b.dataset.i === n) {
                            const slot = host.querySelector(`.zt-slot[data-i="${n}"]`);
                            b.disabled = true; b.classList.add('weg');
                            slot.classList.add('voll');
                            const satz = slot.querySelector('.zt-satz');
                            G.satz(satz, satzRu(n, s).slice(marken[n].length + 1), { box, de: satzDe(n, s), stimme });
                            ctx.sage(satzRu(n, s), stimme);
                            rmEl.className = 'zt-rm rueckmeldung'; rmEl.innerHTML = '';
                            n++;
                            if (n === folge.length) {
                                const alles = folge.map((st, i) => satzRu(i, st)).join(' ');
                                rmEl.className = 'zt-rm rueckmeldung gut';
                                rmEl.innerHTML = `✓ <strong>${G.esc(reihe.titel)}: Das ist die richtige Reihenfolge.</strong><div class="zt-de">снача\u0301ла = zuerst · пото\u0301м = dann · зате\u0301м = danach · в конце\u0301 = zum Schluss</div>`;
                                setTimeout(() => { if (laufend) ctx.sage(alles, stimme); }, 900);
                                fertig(fehler === 0);
                            }
                        } else {
                            fehler++;
                            b.classList.remove('wackeln'); void b.offsetWidth; b.classList.add('wackeln');
                            const soll = folge[n];
                            rmEl.className = 'zt-rm rueckmeldung schlecht';
                            rmEl.innerHTML = G.hinweisHtml(`Jetzt passt ein anderer Schritt: ${soll.de}. ${soll.warum}`, satzRu(n, folge[+b.dataset.i]), satzDe(n, folge[+b.dataset.i]));
                        }
                    });
                    karten.appendChild(b);
                });
                T.aktuell = { art: 'ordnen', klick: () => { const b = karten.querySelector(`.zt-karte[data-i="${n}"]`); if (b) b.click(); }, falsch: () => { const b = [...karten.querySelectorAll('.zt-karte:not(:disabled)')].find(x => +x.dataset.i !== n); if (b) b.click(); }, alle: () => { while (n < folge.length) karten.querySelector(`.zt-karte[data-i="${n}"]`).click(); } };
                ctx.sage(frage, stimme);
            }

            // =====================================================================================
            // Aufgaben erzeugen
            // =====================================================================================
            const deMin = (n) => `${n} ${n === 1 ? 'Minute' : 'Minuten'}`;
            const deStd = (n) => `${n} ${n === 1 ? 'Stunde' : 'Stunden'}`;
            const SPEZIAL = { 15: ['че\u0301тверть часа\u0301', 'eine Viertelstunde'], 30: ['полчаса\u0301', 'eine halbe Stunde'], 45: ['три че\u0301тверти часа\u0301', 'eine Dreiviertelstunde'], 60: ['час', 'eine Stunde'] };
            const dauerDe = (n, art) => (art === 'std' ? deStd(n) : deMin(n));
            const kochMin = () => D.kochzeiten.filter(k => k.min);
            const kochStd = () => D.kochzeiten.filter(k => k.std);

            // ---- 1. Wecker stellen ----
            function weckerSpecs() {
                const gerichte = G.mischen(kochMin()).slice(0, 4).map(k => {
                    const n = wahl(k.min);
                    return { speise: k.speise, ru: `${k.subj} ${k.verb} ${Z.minAkk(n)}.`, de: `${k.de[0]} ${k.de[1]} ${deMin(n)}.`, n, chip: deMin(n), gesagt: Z.minAkk(n), gesagtDe: deMin(n) };
                });
                const ns = G.mischen([wahl([21, 22, 31]), wahl([15, 30, 45, 60]), wahl([1, 2, 3, 4, 5, 10, 12])]);
                const timer = ns.map(n => {
                    const t = wahl(D.timer), sp = SPEZIAL[n];
                    const x = sp ? sp[0] : Z.minAkk(n), xd = sp ? sp[1] : deMin(n);
                    return { speise: null, ru: t.ru.replace('{x}', x), de: t.de.replace('{x}', xd), n, chip: deMin(n), gesagt: x, gesagtDe: sp ? `${xd} = ${deMin(n)}` : deMin(n) };
                });
                return G.mischen([...gerichte, ...timer]).slice(0, 7);
            }
            function weckerTask(s) {
                return (host, fertig) => stellAufgabe(host, {
                    widget: 'wecker', start: 0, versteckt: true, ru: s.ru, de: s.de, ziel: s.n, falschWert: s.n === 5 ? 10 : 5,
                    anweisung: 'Hör zu und stell den Wecker auf die richtige Zeit. Ziehe am roten Zeiger oder nimm die Knöpfe.',
                    pruefe: (wert) => {
                        if (wert === s.n) return null;
                        const diff = wert === 0 ? 'Der Wecker steht noch auf 0.' : `Du hast ${deMin(wert)} gestellt.`;
                        return G.hinweisHtml(`${diff} Wera sagt: „${s.gesagt}“ – das sind ${s.gesagtDe}. Hör noch einmal genau hin.`, s.ru, s.de);
                    },
                    loesungRu: s.ru, loesungDe: s.de, merke: s.n === 1 || s.n === 2 || s.n > 20 ? regelChips('min', s.n) : ''
                }, fertig);
            }

            // ---- 2. Uhr ----
            const STUFEN_UHR = [1, 1, 2, 2, 3, 3, 4, 5];
            const ARTEN_UHR = ['lesen', 'stellen', 'lesen', 'stellen', 'lesen', 'stellen', 'lesen', 'stellen'];
            function uhrZeit(level, ohne) {
                for (let i = 0; i < 50; i++) {
                    const h = zufall(1, 12), m = wahl(Z.NEU[level]);
                    if (!ohne || h !== ohne.h || m !== ohne.m) return { h, m };
                }
                return { h: 3, m: Z.NEU[level][0] };
            }
            // eine Schreibweise je Aufgabe, damit die Form die Lösung nicht verrät
            function zeitOpt(level) {
                return { digital: level >= 4, rovno: Math.random() < 0.6 };
            }
            function uhrLesen(level) {
                const { h, m } = uhrZeit(level);
                const opt = zeitOpt(level);
                const pool = Z.POOL[level];
                const cand = [];
                const add = (h2, m2) => { if (!cand.some(c => c.h === h2 && c.m === m2) && !(h2 === h && m2 === m)) cand.push({ h: h2, m: m2 }); };
                const andere = pool.filter(x => x !== m);
                if (andere.length) add(h, wahl(andere));
                add(Math.random() < .5 ? NAECHSTE(h) : ((h + 10) % 12) + 1, m);
                if (andere.length) add(NAECHSTE(h), wahl(andere));
                for (let i = 0; cand.length < 3 && i < 60; i++) add(zufall(1, 12), wahl(pool));
                const falsch = cand.slice(0, 3);
                const tipp = Z.TIPP[Z.variante(m)];
                const optionen = [{ ru: Z.zeitSatz(h, m, opt), de: Z.zeitDe(h, m), ok: true }].concat(falsch.map(c => {
                    return {
                        ru: Z.zeitSatz(c.h, c.m, opt), de: Z.zeitDe(c.h, c.m),
                        hinweis: `Das heißt ${Z.zeitZiffern(c.h, c.m)}. Die Uhr zeigt aber ${Z.zeitZiffern(h, m)}. ${tipp}`
                    };
                }));
                return (host, fertig) => {
                    let uhr;
                    wahlAufgabe(host, {
                        vorspann: '<div class="zt-wand"></div>',
                        ru: 'Кото\u0301рый час?', de: 'Wie spät ist es?', deSichtbar: true,
                        optionen, loesungRu: Z.zeitSatz(h, m, opt), loesungDe: Z.zeitDe(h, m), merke: `<b>Merke:</b> ${G.esc(tipp)}`, meta: { h, m },
                        start: () => {
                            uhr = uhrBauen({ h: 12, m: 0 });
                            host.querySelector('.zt-wand').appendChild(uhr.el);
                            setTimeout(() => { if (laufend) { uhr.setze(h, m); spiegelUhr(h, m); } }, 60);
                        }
                    }, fertig);
                };
            }
            function uhrStellen(level) {
                const { h, m } = uhrZeit(level);
                const opt = zeitOpt(level);
                const ru = Z.zeitSatz(h, m, opt), de = Z.zeitDe(h, m);
                const tipp = Z.TIPP[Z.variante(m)];
                const start = { h: wahl([12, 1, 2, 3, 6, 9].filter(x => x !== h)), m: 0 };
                return (host, fertig) => stellAufgabe(host, {
                    widget: 'uhr', start, versteckt: true, ru, de, ziel: { h, m }, falschWert: { h: NAECHSTE(h), m: m },
                    anweisung: 'Hör zu und stell die Uhr: Ziehe den langen Zeiger oder nimm die Knöpfe.',
                    pruefe: (w) => {
                        if (w.h === h && w.m === m) return null;
                        const was = w.m === m ? 'Die Minuten stimmen, die Stunde nicht.' : w.h === h ? 'Die Stunde stimmt, die Minuten nicht.' : 'Das ist noch nicht die Zeit, die Wera sagt.';
                        return G.hinweisHtml(`${was} Du hast ${Z.zeitZiffern(w.h, w.m)} gestellt, „${ru}“ heißt ${Z.zeitZiffern(h, m)}. ${tipp}`, ru, de);
                    },
                    loesungRu: ru, loesungDe: de, merke: `<b>Merke:</b> ${G.esc(tipp)}`
                }, fertig);
            }

            // ---- 3. Minuten und Stunden ----
            function mengeTask(klasse) {
                const kand = { min1: [1, 21, 31, 41], min2: [2, 3, 4, 22, 23, 24, 32], min5: [5, 6, 7, 8, 9, 10, 15, 20, 25, 30, 40, 45, 50], min11: [11, 12, 13, 14], std1: [1], std2: [2, 3, 4], std5: [5, 6, 8] }[klasse];
                const art = klasse.startsWith('std') ? 'std' : 'min';
                const n = wahl(kand);
                const liste = art === 'std' ? kochStd() : kochMin();
                const passende = liste.filter(k => (k.min || k.std).includes(n));
                let rahmenRu, rahmenDe, sp = null;
                const dauerRu = Z.dauerAkk(n, art);
                if (passende.length && Math.random() < 0.85) {
                    const k = wahl(passende); sp = k.speise;
                    rahmenRu = `${k.subj} ${k.verb} …`; rahmenDe = `${k.de[0]} ${k.de[1]} ${dauerDe(n, art)}.`;
                    var voll = `${k.subj} ${k.verb} ${dauerRu}.`;
                } else {
                    const t = wahl(D.timer);
                    rahmenRu = t.ru.replace(/\{x\}\.?/, '…'); rahmenDe = t.de.replace('{x}', dauerDe(n, art));
                    var voll = t.ru.replace('{x}', dauerRu);
                }
                const richtig = Z.richtigeForm(n, art), formen = Z.formen(art);
                const wozu = ['Zahlen auf 1 (1, 21, 31 …, nicht 11)', 'Zahlen auf 2, 3, 4 (nicht 12–14)', 'Zahlen ab 5 und 11–14, 20, 30 …'];
                const klassenRegel = { eins: 'Endet die Zahl auf 1 (nicht auf 11), steht die Einzahl.', wenige: 'Endet die Zahl auf 2, 3 oder 4 (nicht auf 12–14), steht der Genitiv Singular.', viele: 'Ab 5, bei 11–14 und bei Zahlen auf 0 oder 5–9 steht der Genitiv Plural.' }[Z.klasse(n)];
                const zahlTeil = art === 'std' ? (n === 1 ? '' : Z.zw(n) + ' ') : Z.zwFem(n, true) + ' ';
                const optionen = formen.map((fo, i) => {
                    const ru = zahlTeil + fo;
                    if (fo === richtig) return { ru, de: dauerDe(n, art), ok: true };
                    return {
                        ru, de: dauerDe(n, art),
                        hinweis: `Akkusativ, denn wie lange? Danach bestimmt die Zahl die Form: bei ${n} heißt es „${zahlTeil + richtig}“. ${klassenRegel} „${fo}“ passt zu ${wozu[i]}.`
                    };
                });
                if (art === 'std' && n === 1) optionen[0].ru = formen[0];       // «час» – ohne оди́н
                return (host, fertig) => wahlAufgabe(host, {
                    vorspann: speiseKarte(sp, dauerDe(n, art), 'wecker'),
                    ru: rahmenRu, de: rahmenDe, sprich: rahmenRu.replace('…', ''),
                    optionen, loesungRu: voll, loesungDe: rahmenDe.replace('…', ''), merke: regelChips(art, n), meta: { n, art }
                }, fertig);
            }

            // ---- 4. Wann ist es fertig? ----
            function fertigTask(art) {
                if (art === 'vchas') {
                    const k = wahl(kochStd()), now = zufall(1, 12), dur = wahl(k.std), r = ((now - 1 + dur) % 12) + 1;
                    const sub = `${k.subj} ${Z.budet(k.rod)} ${Z.gotov(k.rod)}`;
                    const frage = `Сейча\u0301с ${Z.stdNom(now)}. ${k.subj} ${k.verb} ${Z.stdAkk(dur)}. Когда\u0301 ${Z.budet(k.rod)} ${Z.gotov(k.rod)} ${klein(k.subj)}?`;
                    const frageDe = `Jetzt ist es ${now} Uhr. ${k.de[0]} ${k.de[1]} ${deStd(dur)}. Wann ${k.de[2]} es fertig?`;
                    const satz = (x) => `${sub} ${Z.vStd(x)}.`;
                    const de = (x) => `${k.de[0]} ${k.de[2]} um ${x} Uhr fertig.`;
                    const wrongT = [];
                    const plus1 = (r % 12) + 1, minus = ((now - 1 - dur + 24) % 12) + 1;
                    [plus1, minus, ((r + 10) % 12) + 1, dur === r ? 0 : dur].forEach(x => { if (x && x !== r && !wrongT.includes(x)) wrongT.push(x); });
                    for (let i = 1; wrongT.length < 3 && i < 12; i++) { const x = ((r + i * 2) % 12) + 1; if (x !== r && !wrongT.includes(x)) wrongT.push(x); }
                    const optionen = [{ ru: satz(r), de: de(r), ok: true }];
                    const falschForm = r === 1 ? null : (r <= 4 ? 'часо\u0301в' : 'часа\u0301');
                    const wf = falschForm ? { ru: `${sub} в ${Z.zw(r)} ${falschForm}.`, de: de(r), hinweis: `Akkusativ, denn в + Uhrzeit (wann?). Danach bestimmt die Zahl die Form: 1 → час, 2–4 → часа\u0301, ab 5 → часо\u0301в. Bei ${r} heißt es „в ${Z.stdAkk(r)}“.` } : null;
                    const nWrong = wf ? 2 : 3;
                    wrongT.slice(0, nWrong).forEach(x => optionen.push({ ru: satz(x), de: de(x), hinweis: x === minus ? `Die Kochzeit wird zur Uhrzeit dazugezählt: ${now} + ${dur} = ${r}, nicht abgezogen.` : `Rechne nach: ${now} Uhr + ${deStd(dur)} = ${r} Uhr, nicht ${x} Uhr.` }));
                    if (wf) optionen.push(wf);
                    return (host, fertig) => {
                        wahlAufgabe(host, {
                            vorspann: `<div class="zt-paar"><div class="zt-wand klein"></div>${speiseKarte(k.speise, `Kochzeit: ${deStd(dur)}`)}</div>`,
                            ru: frage, de: frageDe, optionen, loesungRu: satz(r), loesungDe: de(r), meta: { art: 'vchas', now, dur, r },
                            merke: `<b>Merke:</b> ${now} + ${dur} = ${r} → „${Z.vStd(r)}“. в + Uhrzeit: час · часа\u0301 · часо\u0301в.`,
                            start: () => { const u = uhrBauen({ klein: true, h: now, m: 0 }); host.querySelector('.zt-wand').appendChild(u.el); spiegelUhr(now, 0); }
                        }, fertig);
                    };
                }
                if (art === 'diff') {
                    const k = wahl(kochStd()), now = zufall(1, 12), dur = wahl(k.std), r = ((now - 1 + dur) % 12) + 1;
                    const sub = `${k.subj} ${Z.budet(k.rod)} ${Z.gotov(k.rod)}`;
                    const frage = `Сейча\u0301с ${Z.stdNom(now)}. ${k.subj} ${Z.budet(k.rod)} ${Z.gotov(k.rod)} ${Z.vStd(r)}. Че\u0301рез ско\u0301лько вре\u0301мени?`;
                    const frageDe = `Jetzt ist es ${now} Uhr. ${k.de[0]} ${k.de[2]} um ${r} Uhr fertig. In wie viel Zeit?`;
                    const satz = (x) => `${sub} че\u0301рез ${Z.stdAkk(x)}.`;
                    const de = (x) => `${k.de[0]} ${k.de[2]} in ${deStd(x)} fertig.`;
                    const zahlen = [];
                    [dur + 1, dur > 1 ? dur - 1 : dur + 2, dur + 2].forEach(x => { if (x !== dur && !zahlen.includes(x) && x >= 1) zahlen.push(x); });
                    const optionen = [{ ru: satz(dur), de: de(dur), ok: true }];
                    const falschForm = dur === 1 ? null : (dur <= 4 ? 'часо\u0301в' : 'часа\u0301');
                    zahlen.slice(0, falschForm ? 2 : 3).forEach(x => optionen.push({ ru: satz(x), de: de(x), hinweis: `Von ${now} bis ${r} Uhr sind es ${deStd(dur)}, nicht ${deStd(x)}.` }));
                    if (falschForm) optionen.push({ ru: `${sub} че\u0301рез ${Z.zw(dur)} ${falschForm}.`, de: de(dur), hinweis: `Akkusativ, denn че\u0301рез + Dauer (nach wie viel Zeit?). Danach bestimmt die Zahl die Form: 1 → час, 2–4 → часа\u0301, ab 5 → часо\u0301в. Bei ${dur} heißt es „че\u0301рез ${Z.stdAkk(dur)}“.` });
                    return (host, fertig) => wahlAufgabe(host, {
                        vorspann: `<div class="zt-paar"><div class="zt-wand klein" data-t="jetzt"></div><div class="zt-pfeil" aria-hidden="true">→</div><div class="zt-wand klein" data-t="fertig"></div></div>`,
                        ru: frage, de: frageDe, optionen, loesungRu: satz(dur), loesungDe: de(dur), meta: { art: 'diff', now, dur, r },
                        merke: `<b>Merke:</b> че\u0301рез + Akkusativ = „in …“ ab jetzt: че\u0301рез ${Z.stdAkk(dur)}.${regelChips('std', dur)}`,
                        start: () => {
                            host.querySelector('[data-t="jetzt"]').appendChild(uhrBauen({ klein: true, h: now, m: 0 }).el);
                            host.querySelector('[data-t="fertig"]').appendChild(uhrBauen({ klein: true, h: r, m: 0 }).el);
                            spiegelUhr(now, 0);
                        }
                    }, fertig);
                }
                // 'cherez': Dauer gegeben, „Wann fertig?“ → че́рез …
                const k = wahl(D.kochzeiten), a2 = k.min ? 'min' : 'std', n = wahl(k.min || k.std);
                const sub = `${k.subj} ${Z.budet(k.rod)} ${Z.gotov(k.rod)}`;
                const frage = `${k.subj} ${k.verb} ${Z.dauerAkk(n, a2)}. Когда\u0301 ${Z.budet(k.rod)} ${Z.gotov(k.rod)} ${klein(k.subj)}?`;
                const frageDe = `${k.de[0]} ${k.de[1]} ${dauerDe(n, a2)}. Wann ${k.de[2]} es fertig?`;
                const satz = (x, fo) => `${sub} че\u0301рез ${fo || Z.dauerAkk(x, a2)}.`;
                const de = (x) => `${k.de[0]} ${k.de[2]} in ${dauerDe(x, a2)} fertig.`;
                const formen = Z.formen(a2), richtig = Z.richtigeForm(n, a2);
                const zahlTeil = a2 === 'std' ? (n === 1 ? '' : Z.zw(n) + ' ') : Z.zwFem(n, true) + ' ';
                const optionen = [{ ru: satz(n), de: de(n), ok: true }];
                const wozu = ['Zahlen auf 1', 'Zahlen auf 2, 3, 4', 'Zahlen ab 5 und 11–14'];
                formen.forEach((fo, i) => { if (fo !== richtig && !(a2 === 'std' && n === 1 && fo === formen[0])) optionen.push({ ru: satz(n, zahlTeil + fo), de: de(n), hinweis: `Akkusativ, denn че\u0301рез + Dauer (nach wie viel Zeit?). Danach bestimmt die Zahl die Form: bei ${n} heißt es „${zahlTeil + richtig}“; „${fo}“ passt zu ${wozu[i]}.` }); });
                const n2 = n + (n < 10 ? (n === 1 ? 2 : 1) + (Z.klasse(n + 1) === Z.klasse(n) ? 0 : 1) : 5);
                optionen.push({ ru: satz(n2), de: de(n2), hinweis: `${k.de[0]} ${k.de[1]} ${dauerDe(n, a2)} – nicht ${dauerDe(n2, a2)}.` });
                return (host, fertig) => wahlAufgabe(host, {
                    vorspann: speiseKarte(k.speise, `Kochzeit: ${dauerDe(n, a2)}`),
                    ru: frage, de: frageDe, optionen: optionen.slice(0, 4), loesungRu: satz(n), loesungDe: de(n), meta: { art: 'cherez', n, a2 },
                    merke: `<b>Merke:</b> че\u0301рез + Akkusativ = „in …“ ab jetzt.${regelChips(a2, n)}`
                }, fertig);
            }

            // ---- 5. Reihenfolge und до / по́сле ----
            function doposleTask(d) {
                const erst = d.zuerst === 'a';
                const prep = erst ? 'до' : 'по\u0301сле', anders = erst ? 'по\u0301сле' : 'до';
                const deP = erst ? 'vor' : 'nach', deA = erst ? 'nach' : 'vor';
                const satz = (p, w) => `${d.a} ${p} ${w}.`;
                const deSatz = (p) => `${d.a_de} ${p} ${d.e_dat}.`;
                const optionen = [
                    { ru: satz(prep, d.gen), de: deSatz(deP), ok: true },
                    { ru: satz(anders, d.gen), de: deSatz(deA), hinweis: `Auf dem Zeitstrahl kommt „${d.a_kurz}“ ${erst ? 'zuerst' : 'danach'}: ${erst ? 'vor' : 'nach'} dem ${d.e_kurz}. Also „${prep}“, nicht „${anders}“.` },
                    { ru: satz(prep, d.e), de: deSatz(deP), hinweis: `Genitiv, denn ${prep === 'до' ? 'до чего\u0301? (vor was?)' : 'по\u0301сле чего\u0301? (nach was?)'}: ${d.e} → ${d.gen}. „${d.e}“ ist der Nominativ.` },
                    { ru: satz(anders, d.e), de: deSatz(deA), hinweis: `Zwei Fehler: Auf dem Zeitstrahl kommt „${d.a_kurz}“ ${erst ? 'zuerst' : 'danach'} („${prep}“), und der Fall stimmt nicht: Genitiv, denn ${anders} чего\u0301? – ${d.e} → ${d.gen}.` }
                ];
                const reihe = erst ? [d.a_kurz, d.e_kurz] : [d.e_kurz, d.a_kurz];
                return (host, fertig) => wahlAufgabe(host, {
                    vorspann: `<div class="zt-leiste"><div class="zt-ereignis"><span class="zt-punkt">1</span>${G.esc(reihe[0])}</div><div class="zt-linie"></div><div class="zt-ereignis"><span class="zt-punkt">2</span>${G.esc(reihe[1])}</div></div><p class="zt-leiste-text">Zuerst: ${G.esc(reihe[0])} – danach: ${G.esc(reihe[1])}</p>`,
                    ru: `${d.a} …`, de: `${d.a_de} … ${d.e_dat}.`, deSichtbar: true, sprich: d.a,
                    optionen, loesungRu: satz(prep, d.gen), loesungDe: deSatz(deP),
                    merke: `<b>Merke:</b> до / по\u0301сле + Genitiv: ${d.e} → <b class="ru">${prep} ${d.gen}</b>.`
                }, fertig);
            }

            // ---- 6. Dauer und Ergebnis, Präpositionen, Bruchteile ----
            function aspektTask(a, art) {
                const dauer = art === 'dauer';
                const frage = dauer ? `Ско\u0301лько вре\u0301мени ты ${a.ipf} ${a.obj}?` : `За ско\u0301лько вре\u0301мени ты ${a.pf} ${a.obj}?`;
                const frageDe = dauer ? `Wie lange hast du ${a.de_obj} ${a.de_ipf}? (Es geht um die Dauer.)` : `In wie viel Zeit hast du ${a.de_obj} ${a.de_pf}? (Es geht um das Ergebnis.)`;
                const s = (v, mit) => `Я ${v} ${a.obj} ${mit}${a.zeit}.`;
                const optionen = dauer ? [
                    { ru: s(a.ipf, ''), de: `Ich habe ${a.de_obj} ${a.de_zeit} lang ${a.de_ipf}.`, ok: true },
                    { ru: s(a.ipf, 'за '), de: `Ich habe ${a.de_obj} in ${a.de_zeit} ${a.de_ipf}.`, hinweis: `за + Zeit sagt, in welcher Zeit etwas FERTIG wurde – dazu braucht man das vollendete Verb (${a.pf}). Hier wird aber nach der Dauer gefragt („Wie lange?“): ${a.ipf} ohne за.` },
                    { ru: s(a.pf, ''), de: `Ich habe ${a.de_obj} ${a.de_zeit} lang ${a.de_pf}.`, hinweis: `${a.pf} (vollendet) meldet ein Ergebnis („fertig“). Für „wie lange?“ nimmt man das unvollendete ${a.ipf}.` },
                    { ru: s(a.ipf, 'на '), de: `Ich habe ${a.de_obj} für ${a.de_zeit} ${a.de_ipf}.`, hinweis: `на + Zeit heißt „für …“ und nennt eine geplante oder eingestellte Dauer (поста\u0301вить на …). Die Dauer einer vergangenen Handlung sagt man ohne Präposition.` }
                ] : [
                    { ru: s(a.pf, 'за '), de: `Ich habe ${a.de_obj} in ${a.de_zeit} ${a.de_pf}.`, ok: true },
                    { ru: s(a.ipf, 'за '), de: `Ich habe ${a.de_obj} in ${a.de_zeit} ${a.de_ipf}.`, hinweis: `за + Zeit („in … fertig“) verlangt das vollendete Verb: ${a.pf}. ${a.ipf} beschreibt nur den Vorgang, nicht das Ergebnis.` },
                    { ru: s(a.pf, ''), de: `Ich habe ${a.de_obj} ${a.de_zeit} lang ${a.de_pf}.`, hinweis: `Auf „За ско\u0301лько вре\u0301мени?“ antwortet man mit за + Zeit. Ohne за klingt ${a.pf} mit einer Zeitangabe falsch.` },
                    { ru: s(a.pf, 'на '), de: `Ich habe ${a.de_obj} für ${a.de_zeit} ${a.de_pf}.`, hinweis: `на + Zeit heißt „für …“ (geplante Dauer). „In wie viel Zeit fertig?“ fragt man mit за.` }
                ];
                const loes = optionen[0];
                return (host, fertig) => wahlAufgabe(host, {
                    ru: frage, de: frageDe, deSichtbar: true,
                    optionen, loesungRu: loes.ru, loesungDe: loes.de,
                    merke: dauer ? `<b>Merke:</b> Wie lange? → <b class="ru">${a.ipf} … ${a.zeit}</b> (unvollendet, ohne за).` : `<b>Merke:</b> In wie viel Zeit fertig? → <b class="ru">${a.pf} … за ${a.zeit}</b> (vollendet + за).`
                }, fertig);
            }
            const PREP_DE = { 'за': 'innerhalb von', 'на': 'für', 'че\u0301рез': 'nach' };
            const PREP_ERKL = {
                'за': 'Akkusativ, denn за + Zeitdauer: In welcher Zeit wurde etwas geschafft? (die ganze Arbeit, meist mit vollendetem Verb)',
                'на': 'Akkusativ, denn на + Zeitdauer: Für wie lange ist etwas gedacht oder eingestellt? (Timer, kurze Abwesenheit)',
                'че\u0301рез': 'Akkusativ, denn че\u0301рез + Zeitdauer: Nach wie viel Zeit – gerechnet ab jetzt – passiert etwas?'
            };
            function praepTask(p) {
                const art = p.art;
                const zeitRu = p.fest || Z.dauerAkk(p.n, art);
                const zeitDe = p.fest ? p.fest_de : dauerDe(p.n, art);
                const mit = (pr, zr) => p.tpl.replace('{x}', `${pr} ${zr}`);
                const optionen = [];
                ['за', 'на', 'че\u0301рез'].forEach(pr => {
                    if (pr === p.prep) optionen.push({ ru: mit(pr, zeitRu), de: p.de, ok: true });
                    else optionen.push({ ru: mit(pr, zeitRu), de: `${PREP_DE[pr]} ${zeitDe}`, hinweis: `„${pr} …“ heißt „${PREP_DE[pr]} …“. ${PREP_ERKL[pr]} Gemeint ist hier: ${p.de} Richtig: ${p.prep}. ${p.erkl}` });
                });
                if (!p.fest) {
                    const richtig = Z.richtigeForm(p.n, art), formen = Z.formen(art);
                    const falsch = formen.find(x => x !== richtig && !(art === 'std' && p.n === 1 && x === formen[0]));
                    const zahlTeil = art === 'std' ? (p.n === 1 ? '' : Z.zw(p.n) + ' ') : Z.zwFem(p.n, true) + ' ';
                    if (falsch) optionen.push({ ru: mit(p.prep, zahlTeil + falsch), de: p.de, hinweis: `Akkusativ, denn ${p.prep} + Zeitdauer. ${p.prep} stimmt, aber nach ${p.n} braucht man „${zahlTeil + richtig}“: ${Z.klasse(p.n) === 'eins' ? 'Zahlen auf 1 → Einzahl' : Z.klasse(p.n) === 'wenige' ? 'Zahlen auf 2–4 → Genitiv Singular' : 'ab 5 → Genitiv Plural'}.` });
                }
                return (host, fertig) => wahlAufgabe(host, {
                    ru: p.tpl.replace('{x}', '…'), de: p.de, deSichtbar: true,
                    sprich: p.tpl.replace(' {x}', '').replace('{x}', ''),
                    optionen, loesungRu: mit(p.prep, zeitRu), loesungDe: p.de,
                    merke: `<b>Merke:</b> ${G.esc(p.erkl)}`
                }, fertig);
            }
            function bruchTask(a) {
                const b = D.bruch.find(x => x.min === a.min);
                const idx = D.bruch.indexOf(b);
                const nachbarn = D.bruch.filter(x => x !== b).sort((x, y) => Math.abs(x.min - a.min) - Math.abs(y.min - a.min));
                const falsche = nachbarn.slice(0, 3);
                const s = (x) => `${a.ru} ${x.ru}.`, de = (x) => `${a.de} ${x.de}.`;
                const optionen = [{ ru: s(b), de: de(b), ok: true }].concat(falsche.map(x => ({ ru: s(x), de: de(x), hinweis: `„${x.ru}“ sind ${x.min} Minuten (${x.de}). Hier sind es ${a.min} Minuten.` })));
                const tafel = D.bruch.map(x => `<span><b class="ru">${x.ru}</b> = ${x.min}</span>`).join(' · ');
                return (host, fertig) => wahlAufgabe(host, {
                    vorspann: speiseKarte(null, `${a.min} Minuten`, 'wecker'),
                    ru: `${a.ru} …`, de: `${a.de} ${b.de}.`, sprich: a.ru, deSichtbar: false,
                    optionen, loesungRu: s(b), loesungDe: de(b),
                    merke: `<b>Merke:</b> ${tafel}<br><small>полчаса\u0301 = „halbe Stunde“, полтора\u0301 часа\u0301 = „anderthalb Stunden“ – bei Zahlen ab 2 steht часа\u0301 / часо\u0301в wie gewohnt.</small>`
                }, fertig);
            }

            // =====================================================================================
            // Runden
            // =====================================================================================
            function aufgabenFuer(form) {
                if (form === 'wecker') return weckerSpecs().map(weckerTask);
                if (form === 'uhr') return STUFEN_UHR.map((lv, i) => (ARTEN_UHR[i] === 'lesen' ? uhrLesen(lv) : uhrStellen(lv)));
                if (form === 'menge') return G.mischen(['min1', 'min2', 'min5', 'min11', 'std1', 'std2', 'std5', wahl(['min1', 'min2', 'min11', 'std2'])]).map(mengeTask);
                if (form === 'fertig') return G.mischen(['vchas', 'vchas', 'vchas', 'diff', 'diff', 'cherez', 'cherez']).map(fertigTask);
                if (form === 'reihe') {
                    const r = G.mischen(D.reihen), d = G.mischen(D.doposle);
                    const ordnen = (rr) => (host, fertig) => ordnenAufgabe(host, rr, fertig);
                    return [ordnen(r[0]), doposleTask(d[0]), doposleTask(d[1]), ordnen(r[1]), doposleTask(d[2]), doposleTask(d[3]), ordnen(r[2])];
                }
                if (form === 'dauer') {
                    const as = G.mischen(D.aspekt), arten = G.mischen(['dauer', 'ergebnis', wahl(['dauer', 'ergebnis'])]);
                    const ps = G.mischen(D.praep), bs = G.mischen(D.bruch_aufgaben);
                    return [bruchTask(bs[0]), aspektTask(as[0], arten[0]), praepTask(ps[0]), aspektTask(as[1], arten[1]), bruchTask(bs[1]), praepTask(ps[1]), aspektTask(as[2], arten[2])];
                }
                return [];
            }

            function zeigeUebersicht() {
                token++;
                if (aufraeumenAufgabe) { aufraeumenAufgabe(); aufraeumenAufgabe = null; }
                T.aktuell = null; T.form = null;
                const gesamt = FORMEN.reduce((s, f) => s + (zeiten.sterne[f.id] || 0), 0);
                const weiter = ctx.modul.stufen[ctx.modul.stufen.indexOf(ctx.stufe) + 1];
                ctx.tafel.innerHTML = `
                  <header class="tafel-kopf">
                    <h2>Küchenuhr</h2>
                    <p>${G.esc(D.text || '')}</p>
                  </header>
                  <div class="zt-gruss"><div class="zt-avatar" aria-hidden="true">В</div><div><div class="fp-frage zt-gruss-satz"></div></div></div>
                  <div class="gram-box zt-gram" hidden></div>
                  <div class="zt-kapitel">${FORMEN.map(f => `
                    <button type="button" class="zt-kachel" data-form="${f.id}">
                      <span class="zt-bild">${(symbole[f.id] || symbole.uhr)()}</span>
                      <span class="zt-text"><b>${f.nr}. ${G.esc(f.titel)}</b><span class="ru">${f.ru}</span><small>${G.esc(f.text)}</small></span>
                      <span class="zt-sterne sterne">${G.sterne(zeiten.sterne[f.id] || 0)}</span>
                    </button>`).join('')}
                    <button type="button" class="zt-kachel merk" data-form="merk">
                      <span class="zt-bild">${symbole.merk()}</span>
                      <span class="zt-text"><b>Merkkarte: Kochzeiten</b><span class="ru">Ско\u0301лько вари\u0301ть?</span><small>Wie lange kocht was? Antippen = vorlesen.</small></span>
                    </button>
                  </div>
                  <p class="zt-summe">${gesamt} von ${FORMEN.length * 3} Sternen</p>
                  ${weiter ? `<div class="knopf-reihe"><button type="button" class="knopf-zweit zt-weiter-stufe">Weiter: ${G.esc((G.STUFEN_TITEL || {})[weiter] || weiter)} <span>→</span></button></div>` : ''}`;
                G.satz(q('.zt-gruss-satz'), 'Посмотри\u0301 на часы\u0301! Вре\u0301мя идёт.', { box: q('.zt-gram'), de: 'Schau auf die Uhr! Die Zeit läuft.', stimme });
                ctx.tafel.querySelectorAll('.zt-kachel').forEach(b => b.addEventListener('click', () => (b.dataset.form === 'merk' ? zeigeMerkkarte() : starteRunde(b.dataset.form))));
                const ws = q('.zt-weiter-stufe');
                if (ws) ws.addEventListener('click', () => ctx.zuStufe(weiter));
                r3('wecker', { min: 0, klingelt: false });
                realeUhr();
            }

            function kopfLeiste(titel, unter) {
                return `<header class="tafel-kopf zt-kopf"><button type="button" class="knopf-zweit zt-zurueck" title="Zurück zur Übersicht der Küchenuhr">← Küchenuhr</button><h2>${G.esc(titel)}</h2>${unter ? `<p>${G.esc(unter)}</p>` : ''}</header>`;
            }

            function starteRunde(formId) {
                const form = FORMEN.find(f => f.id === formId);
                const mein = ++token;
                T.form = formId;
                const aufgaben = aufgabenFuer(formId);
                let i = 0, richtig = 0;
                ctx.tafel.innerHTML = `${kopfLeiste(form.titel, form.text)}
                  <div class="balken"><div id="zt-balken"></div></div>
                  <div class="zt-aufgabe"></div>
                  <div class="zt-danach"></div>`;
                q('.zt-zurueck').addEventListener('click', zeigeUebersicht);
                if (formId === 'wecker' || formId === 'uhr' || formId === 'fertig') platzUhr();
                const ort = q('.zt-aufgabe'), danach = q('.zt-danach'), balken = q('#zt-balken');
                function naechste() {
                    if (!laufend || mein !== token) return;
                    if (i >= aufgaben.length) { ende(); return; }
                    danach.innerHTML = ''; ort.innerHTML = '';
                    ort.classList.remove('rein'); void ort.offsetWidth; ort.classList.add('rein');
                    if (aufraeumenAufgabe) { aufraeumenAufgabe(); aufraeumenAufgabe = null; }
                    balken.style.width = (i / aufgaben.length * 100) + '%';
                    aufgaben[i](ort, (ok) => {
                        if (mein !== token) return;
                        if (ok) richtig++;
                        T.ergebnisse = (T.ergebnisse || []).concat([ok]);
                        danach.innerHTML = `<button type="button" class="knopf-haupt zt-weiter">${i + 1 < aufgaben.length ? 'Weiter' : 'Ergebnis'} <span>→</span></button>`;
                        danach.querySelector('.zt-weiter').addEventListener('click', () => { i++; naechste(); });
                        danach.scrollIntoView && danach.scrollIntoView({ block: 'nearest', behavior: reduziert() ? 'auto' : 'smooth' });
                    });
                }
                function ende() {
                    T.aktuell = null;
                    if (aufraeumenAufgabe) { aufraeumenAufgabe(); aufraeumenAufgabe = null; }
                    const n = aufgaben.length;
                    const sterne = richtig >= Math.ceil(n * 0.85) ? 3 : richtig >= Math.ceil(n * 0.6) ? 2 : 1;
                    zeiten.sterne[formId] = Math.max(zeiten.sterne[formId] || 0, sterne);
                    zeiten.best[formId] = Math.max(zeiten.best[formId] || 0, richtig);
                    ctx.speichern();
                    balken.style.width = '100%';
                    ort.innerHTML = '';
                    danach.innerHTML = `<div class="ergebnis">
                        <div class="sterne">${G.sterne(sterne)}</div>
                        <p><strong>${richtig} von ${n}</strong> auf Anhieb richtig.</p>
                        <p class="klein">${sterne === 3 ? 'Молоде\u0301ц! Wera ist zufrieden.' : 'Übung macht die Meisterin – noch einmal?'}</p>
                        <div class="knopf-reihe"><button type="button" class="knopf-zweit zt-nochmal-runde">↻ Nochmal</button><button type="button" class="knopf-haupt zt-uebersicht">Übersicht <span>→</span></button></div>
                      </div>`;
                    danach.querySelector('.zt-nochmal-runde').addEventListener('click', () => starteRunde(formId));
                    danach.querySelector('.zt-uebersicht').addEventListener('click', zeigeUebersicht);
                    ctx.sage(sterne === 3 ? 'Молоде\u0301ц!' : 'Хорошо\u0301!', stimme);
                }
                naechste();
            }

            function zeigeMerkkarte() {
                token++; T.form = 'merk'; T.aktuell = null;
                ctx.tafel.innerHTML = `${kopfLeiste('Merkkarte: Kochzeiten', 'Richtwerte – ungefähr. Tippe eine Zeile an: Wera liest sie vor.')}
                  <div class="zt-merk">${D.merk.map((m, i) => `
                    <div class="zt-zeile" data-i="${i}" role="button" tabindex="0" title="Vorlesen">
                      <span class="zt-speise klein">${speise(m.speise)}</span>
                      <span class="zt-zeile-text"><b>${G.esc(m.name)}</b><span class="ru zt-ru"></span><span class="zt-ru-de">${G.esc(m.ru_de)}</span></span>
                      <span class="zt-zeit">${G.esc(m.zeit)}</span>
                    </div>`).join('')}</div>
                  <div class="gram-box zt-gram" hidden></div>`;
                q('.zt-zurueck').addEventListener('click', zeigeUebersicht);
                const box = q('.zt-gram');
                ctx.tafel.querySelectorAll('.zt-zeile').forEach(z => {
                    const m = D.merk[+z.dataset.i];
                    G.satz(z.querySelector('.zt-ru'), m.ru, { box, de: m.ru_de, stimme });
                    const sag = (e) => { if (e.target.closest('.wort')) return; ctx.sage(m.ru, stimme); z.classList.add('liest'); setTimeout(() => z.classList.remove('liest'), 1400); };
                    z.addEventListener('click', sag);
                    z.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); sag(e); } });
                });
            }

            // Tests: Runde direkt starten
            T.starteRunde = starteRunde;
            T.uebersicht = zeigeUebersicht;
            T.merk = zeigeMerkkarte;
            T.stand = zeiten;

            zeigeUebersicht();
            platzUhr();
            return () => {
                laufend = false; token++;
                if (aufraeumenAufgabe) { try { aufraeumenAufgabe(); } catch (e) { /* weg */ } }
                r3('wecker', { min: 0, klingelt: false });
                realeUhr();
                T.aktuell = null;
            };
        }
    };
})();
