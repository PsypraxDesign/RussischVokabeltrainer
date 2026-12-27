// Baustein „Kino“ (Lenin-Mausoleum): gemalte Kurzfilme zur russischen Geschichte mit Sprecher und Untertiteln.
//
// Ein Film ist eine Folge von Szenen. Jede Szene malt eine Funktion (c, t) auf einen Canvas mit 1024 × 576 Punkten
// (module/<id>/filme/<film>.js, Werkzeuge in pinsel.js); die Texte dazu stehen in inhalt.json. Der Sprecher liest den
// russischen Satz, darunter steht das Untertitelband: Русский und/oder Deutsch, jedes Wort antippbar (hält den Film an).
// Nach dem Film kommen Fragen. Im 3D-Raum hängt der Canvas als Leinwand im Saal, sonst liegt er über dem Bild;
// „Großes Bild“ legt ihn über das ganze Fenster.
//
// Nutzt aus inhalt.json: kino { titel, titel_de, filme[] {id, jahr, ru, de, szenen[] {id, ru, de, jahr?, info?},
//   fragen[] {text, de, erkl?, richtig {text, de}, falsch[] {text, de, hinweis}}} }
// Im 3D-Raum (plan.aktion): 'leinwand' (canvas | null), 'bild' (neues Bild auf dem Canvas), 'saal' {dunkel},
//   'gesehen' [ids], 'platz' → Standplatz vor der Leinwand; Plakate melden sich als Ziel „ziel-film-<id>“.

// Fernsehen im Wohnhaus (kino.art: 'tv'): derselbe Baustein, aber Sendungen mit Uhrzeit statt Jahr, Senderbild statt Startband,
//   Gespräche mit mehreren Stimmen. Szene zusätzlich: wer? {ru, de} (Name vor dem Untertitel), stimme? ('weiblich' | 'maennlich'),
//   bild? (gemalte Szene, wenn mehrere Sätze im selben Bild spielen – die Zeit läuft dann durch),
//   teile? [{ru, de, erkl}] erklärt den ganzen Satz Stück für Stück (Pflicht im Fernsehen). Die Malfunktion bekommt als
//   drittes die Szene: male(c, t, szene). Ein Film darf titel(c, t) und schluss(c, t) selbst malen; film.farbe färbt das Titelbild.
// Theater im Bolschoi (kino.art: 'teatr'): wie Fernsehen (Stimmen, teile), aber der Vorhang geht auf; film.musik (Datei in
//   module/<id>/) läuft leise mit, hält bei Pause an.

(function () {
    const G = Gorod;
    const B = 1024, H = 576;
    const ohneAkzent = (t) => String(t).replace(/́/g, '');
    const ruhig = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

    // ---------------- Vorspann, Titel und Schluss (gemalt wie die Szenen) ----------------
    function zeile(c, text, y, groesse, farbe, font, breite = 900) {
        c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = farbe;
        c.font = font.replace('#', groesse);
        const w = c.measureText(text).width;
        if (w > breite) c.font = font.replace('#', Math.floor(groesse * breite / w));
        c.fillText(text, B / 2, y);
    }
    function countdown(c, t) {                      // Startband: Zeiger läuft um, 3 – 2 – 1
        const n = Math.max(1, 3 - Math.floor(t / 0.8)), f = (t / 0.8) % 1;
        c.fillStyle = '#b9b09a'; c.fillRect(0, 0, B, H);
        c.beginPath(); c.moveTo(B / 2, H / 2); c.arc(B / 2, H / 2, 700, -Math.PI / 2, -Math.PI / 2 + f * Math.PI * 2); c.closePath(); c.fillStyle = '#8f8772'; c.fill();
        c.strokeStyle = '#2b261f'; c.lineWidth = 3;
        c.beginPath(); c.moveTo(0, H / 2); c.lineTo(B, H / 2); c.moveTo(B / 2, 0); c.lineTo(B / 2, H); c.stroke();
        [150, 172].forEach(r => { c.beginPath(); c.arc(B / 2, H / 2, r, 0, Math.PI * 2); c.lineWidth = 5; c.stroke(); });
        zeile(c, String(n), H / 2 + 10, 230, '#2b261f', '800 #px "Playfair Display"');
    }
    function vorhangAuf(c, t) {                     // Theater: der rote Vorhang teilt sich
        const f = Math.max(0, Math.min(1, (t - 0.7) / 1.6)), auf = f * f * (3 - 2 * f);
        c.fillStyle = '#0d0708'; c.fillRect(0, 0, B, H);
        [-1, 1].forEach(s => {
            const br = B / 2 * (1 - auf * 0.9), x0 = s < 0 ? 0 : B - br;
            for (let i = 0; i < 9; i++) {
                const x = x0 + br * i / 9, g = c.createLinearGradient(x, 0, x + br / 9, 0);
                g.addColorStop(0, '#4a060c'); g.addColorStop(0.5, '#a3131e'); g.addColorStop(1, '#4a060c');
                c.fillStyle = g; c.fillRect(x, 0, br / 9 + 1, H);
            }
            c.fillStyle = '#d9ac4e'; c.fillRect(x0, H - 24, br, 10);
        });
        c.fillStyle = '#6e0a12'; c.fillRect(0, 0, B, 46);
        for (let i = 0; i < 12; i++) { c.beginPath(); c.arc(i * B / 11, 46, 46, 0, Math.PI); c.fill(); }
    }
    function titelbild(c, t, film) {
        const auf = Math.min(1, t / 0.9), sanft = 1 - (1 - auf) * (1 - auf);
        c.fillStyle = '#17100e'; c.fillRect(0, 0, B, H);
        const g = c.createRadialGradient(B / 2, H * 0.45, 40, B / 2, H * 0.45, 560); g.addColorStop(0, '#6d1f18'); g.addColorStop(1, '#17100e');
        c.globalAlpha = sanft; c.fillStyle = g; c.fillRect(0, 0, B, H);
        c.strokeStyle = '#d6a446'; c.lineWidth = 3; c.strokeRect(26, 26, B - 52, H - 52); c.lineWidth = 1; c.strokeRect(36, 36, B - 72, H - 72);
        zeile(c, ohneAkzent(film.jahr), 165 - (1 - sanft) * 14, /\d/.test(film.jahr) ? 132 : 88, '#e9c06a', '800 #px "Playfair Display"');
        const b = 210 * sanft; c.fillStyle = '#d6a446'; c.fillRect(B / 2 - b, 246, b * 2, 2);
        zeile(c, ohneAkzent(film.ru), 306, 58, '#fbf3e2', '700 #px "PT Serif"');
        c.globalAlpha = Math.max(0, Math.min(1, (t - 0.6) / 0.8));
        zeile(c, film.de, 368, 28, '#cdbfa9', '600 #px Manrope');
        c.globalAlpha = 1;
    }
    function senderbild(c, t) {                     // Fernseher geht an: Rauschen, dann Farbbalken
        if (t < 0.45) {
            let s = 1 + Math.floor(t * 24) * 7919;
            c.fillStyle = '#15171a'; c.fillRect(0, 0, B, H);
            for (let i = 0; i < 900; i++) { s = (s * 16807) % 2147483647; const x = s % B; s = (s * 16807) % 2147483647; c.fillStyle = s % 3 ? '#8d949b' : '#e6e9ec'; c.fillRect(x, s % H, 14, 4); }
            return;
        }
        ['#e9e9e4', '#dccb3a', '#35b7c4', '#3aa757', '#b54aa6', '#c23b32', '#2f58b8'].forEach((f, i) => { c.fillStyle = f; c.fillRect(i * B / 7, 0, B / 7 + 1, H * 0.72); });
        c.fillStyle = '#17191d'; c.fillRect(0, H * 0.72, B, H * 0.28);
        zeile(c, 'ТВ «ГОРОД»', H * 0.86, 64, '#f3ead9', '800 #px Manrope');
    }
    function tvTitel(c, t, film) {
        const auf = Math.min(1, t / 0.8), sanft = 1 - (1 - auf) * (1 - auf), farbe = film.farbe || '#2b5fa8';
        c.fillStyle = '#10151d'; c.fillRect(0, 0, B, H);
        c.save(); c.globalAlpha = 0.9; c.fillStyle = farbe; c.beginPath(); c.moveTo(0, H * 0.2); c.lineTo(B * sanft, H * 0.12); c.lineTo(B * sanft, H * 0.8); c.lineTo(0, H * 0.88); c.fill(); c.restore();
        c.globalAlpha = sanft;
        zeile(c, film.jahr, 190, 54, '#ffe6a8', '800 #px Manrope');
        zeile(c, ohneAkzent(film.ru), 290, 84, '#ffffff', '800 #px "Playfair Display"');
        zeile(c, film.de, 374, 30, '#f3ead9', '600 #px Manrope');
        c.globalAlpha = 1;
    }
    function schluss(c, t) {
        c.fillStyle = '#17100e'; c.fillRect(0, 0, B, H);
        c.globalAlpha = Math.min(1, t / 0.7);
        zeile(c, 'Конец', H * 0.42, 110, '#e9c06a', '800 #px "Playfair Display"');
        c.globalAlpha = 1;
    }

    // ---------------- Untertitelband ----------------
    // Wahl Русский/Deutsch gilt für alle Filme und wird im Spielstand gemerkt; ab Werk beides.
    function untertitel(tat, wort = { eng: 'Saal', lang: 'Zurück in den Saal' }) {
        const el = document.createElement('div');
        el.className = 'kn-band';
        el.hidden = true;
        el.innerHTML = `
          <div class="gram-box kn-gram" hidden></div>
          <div class="kn-text"><span class="kn-wer" hidden></span><span class="ru"></span><span class="de"></span></div>
          <div class="kn-leiste">
            <button type="button" data-tat="zurueck" title="Vorige Szene">⏮</button>
            <button type="button" data-tat="pause" class="kn-pause" title="Anhalten">⏸</button>
            <button type="button" data-tat="vor" title="Nächste Szene">⏭</button>
            <button type="button" data-tat="nochmal" title="Diese Szene noch einmal">🔁</button>
            <span class="kn-lauf" aria-hidden="true"></span>
            <button type="button" data-tat="ru" class="kn-sprache" title="Russische Untertitel ein- oder ausblenden"><span class="flagge ru" aria-hidden="true"></span>Русский</button>
            <button type="button" data-tat="de" class="kn-sprache" title="Deutsche Untertitel ein- oder ausblenden"><span class="flagge" aria-hidden="true"></span>Deutsch</button>
            <button type="button" data-tat="gross" title="Großes Bild">⛶ <span class="kn-wort">Groß</span></button>
            <button type="button" data-tat="ende" title="Film beenden">✕</button>
          </div>`;
        const q = (s) => el.querySelector(s);
        const wahl = () => { const w = G.stand.kino_untertitel || {}; return { ru: w.ru !== false, de: w.de !== false }; };
        function zeichne() {
            const w = wahl();
            ['ru', 'de'].forEach(s => {
                q('.kn-text .' + s).hidden = !w[s];
                const k = q(`[data-tat="${s}"]`); k.classList.toggle('an', w[s]); k.setAttribute('aria-pressed', w[s]);
            });
            q('.kn-text').hidden = !w.ru && !w.de;
            if (!w.ru) q('.kn-gram').hidden = true;
        }
        el.addEventListener('click', (e) => {
            const k = e.target.closest('[data-tat]');
            if (!k || !el.contains(k) || !k.closest('.kn-leiste')) return;
            k.blur();
            const was = k.dataset.tat;
            if (was === 'ru' || was === 'de') {
                const w = wahl(); w[was] = !w[was];
                G.stand.kino_untertitel = w; G.speichern(); zeichne();
            } else tat(was);
        });
        // Wort antippen hält den Film an (Einfangphase: bevor das Wort selbst spricht)
        q('.kn-text .ru').addEventListener('click', () => tat('wort'), true);
        return {
            el,
            zeige(s) {
                const ru = q('.kn-text .ru'); ru.innerHTML = '';
                G.satz(ru, s.ru, { box: q('.kn-gram'), de: s.de, teile: s.teile, knapp: () => !document.body.classList.contains('kino-gross') });      // sonst steht der ganze Satz schon in der Tafel
                q('.kn-gram').hidden = true;
                q('.kn-text .de').textContent = s.de;
                q('.kn-wer').hidden = !s.wer; q('.kn-wer').textContent = s.wer ? s.wer.ru : ''; q('.kn-wer').title = s.wer ? s.wer.de : '';
                zeichne();
                const t = q('.kn-text'); t.classList.remove('auf'); void t.offsetWidth; t.classList.add('auf');
            },
            leer() { q('.kn-text').hidden = true; this.gramZu(); },
            gramZu() { const b = q('.kn-gram'); if (b._aktiv) b._aktiv.classList.remove('aktiv'); b._aktiv = null; b.hidden = true; },
            pause(an) { const k = q('.kn-pause'); k.textContent = an ? '▶' : '⏸'; k.title = an ? 'Weiter' : 'Anhalten'; k.classList.toggle('an', an); },
            lauf(n, i, f) {                          // ein Strich je Szene, der laufende füllt sich
                const l = q('.kn-lauf');
                if (l.childElementCount !== n) l.innerHTML = '<i><b></b></i>'.repeat(n);
                [...l.children].forEach((x, k) => { x.firstChild.style.transform = `scaleX(${k < i ? 1 : k === i ? f : 0})`; });
            },
            gross(an) { const k = q('[data-tat="gross"]'); k.classList.toggle('an', an); k.title = an ? wort.lang : 'Großes Bild'; q('.kn-wort').textContent = an ? wort.eng : 'Groß'; },
        };
    }

    // ---------------- Die Stufe ----------------
    Gorod.bausteine.kino = {
        ziele: true,            // Plakate im Saal sind Auftrags-Ziele („ziel-film-<id>“)
        start(ctx) {
            const kino = ctx.inhalt.kino, raum = ctx.raum3d, urok = kino.art === 'urok', teatr = kino.art === 'teatr', tv = urok || teatr || kino.art === 'tv';
            let musik = null;                        // Theater: leise Musik zum Stück
            const musikAus = () => { if (musik) { musik.pause(); musik = null; } };
            const W = teatr ? { viele: 'Alle Stücke', zaehler: 'Stücke gesehen', fragen: 'Fragen zum Stück', kaputt: 'Dieses Stück fällt heute aus.', gleich: 'Die Vorstellung beginnt gleich mit dieser Szene.', alle: 'Du hast den ganzen Spielplan gesehen!', info: 'Dazu' }
                : urok ? { viele: 'Alle Stunden', zaehler: 'Stunden mitgemacht', fragen: 'Fragen zur Stunde', kaputt: 'Diese Stunde fällt gerade aus.', gleich: 'Die Stunde beginnt gleich mit dieser Szene.', alle: 'Du hast alle Stunden mitgemacht!', info: 'Erklärung' }
                : tv ? { viele: 'Alle Sendungen', zaehler: 'Sendungen gesehen', fragen: 'Fragen zur Sendung', kaputt: 'Diese Sendung lässt sich gerade nicht abspielen.', gleich: 'Die Sendung beginnt gleich mit dieser Szene.', alle: 'Du hast das ganze Programm gesehen!', info: 'Dazu' }
                : { viele: 'Alle Filme', zaehler: 'Filmen gesehen', fragen: 'Fragen zum Film', kaputt: 'Dieser Film lässt sich gerade nicht abspielen.', gleich: 'Der Film beginnt gleich mit dieser Szene.', alle: 'Du hast alle Filme gesehen – über tausend Jahre Geschichte!', info: 'Hintergrund' };
            const q = (s) => ctx.tafel.querySelector(s);
            const stand = () => (ctx.stand.kino = ctx.stand.kino || {});      // { <film>: {gesehen, sterne} }
            const gesehenIds = () => kino.filme.filter(f => (stand()[f.id] || {}).gesehen).map(f => f.id);
            let aus = false, lauf = null, bildId = 0, gemalt = null, pinsel = null;

            // Leinwand: ein Canvas, den der Saal als Bild zeigt (oder der über dem gezeichneten Bild liegt)
            const leinwand = document.createElement('canvas'); leinwand.width = B; leinwand.height = H;
            const c = leinwand.getContext('2d');
            const letztes = document.createElement('canvas'); letztes.width = B; letztes.height = H;      // für die Überblendung
            const flaeche = document.createElement('div'); flaeche.className = 'kn-flaeche'; flaeche.hidden = true;
            const band = untertitel((was) => bedienen(was), urok ? { eng: 'Klasse', lang: 'Zurück in die Klasse' } : teatr ? undefined : tv ? { eng: 'Zimmer', lang: 'Zurück ins Zimmer' } : undefined);
            ctx.buehne.append(flaeche, band.el);
            const voll = document.createElement('div'); voll.className = 'kn-voll'; voll.hidden = true;
            document.body.appendChild(voll);
            let gross = false;

            const bereit = Promise.all([
                import(`/module/${ctx.modul.id}/filme/index.js`), import(`/module/${ctx.modul.id}/filme/pinsel.js`),
                ...['800 40px "Playfair Display"', '700 40px "PT Serif"', '600 28px Manrope'].map(f => document.fonts.load(f, 'Жя9').catch(() => {})),
            ]).then(([f, p]) => { gemalt = f; pinsel = p; });

            function grossSetzen(an) {
                gross = an;
                document.body.classList.toggle('kino-gross', an);
                voll.hidden = !an;
                if (an) { voll.append(leinwand, band.el); } else { ctx.buehne.append(band.el); if (!raum) flaeche.append(leinwand); }
                band.gross(an);
            }
            const beiTaste = (e) => {
                if (!lauf) return;
                if (e.key === 'Escape' && gross) { grossSetzen(false); e.preventDefault(); }
                if (e.key === ' ' && !/^(BUTTON|SELECT|INPUT)$/.test((document.activeElement || {}).tagName)) { bedienen('pause'); e.preventDefault(); }
            };
            addEventListener('keydown', beiTaste);

            // ---------------- Programm (Zeitleiste) ----------------
            function programm() {
                beenden();
                const gesehen = new Set(gesehenIds()), naechster = kino.filme.find(f => !gesehen.has(f.id)) || kino.filme[0];
                ctx.tafel.innerHTML = `
                  <header class="tafel-kopf">
                    <h2>${G.esc(kino.titel)}</h2>
                    <p>${G.esc(kino.titel_de)}: ${kino.text ? G.esc(kino.text) : `${kino.filme.length} kurze Filme von der Kiewer Rus bis heute.${raum ? ' Wähle hier oder tippe im Saal auf ein Plakat.' : ''}`}</p>
                  </header>
                  <button class="knopf-haupt kn-start" id="kn-start"><b class="kn-dreieck">▶</b><b class="kn-start-text">${G.esc(naechster.jahr)} · <i class="ru">${G.esc(naechster.ru)}</i></b></button>
                  <ol class="kn-programm">${kino.filme.map(f => `
                    <li class="${gesehen.has(f.id) ? 'gesehen' : ''} ${f === naechster ? 'naechster' : ''}"><button type="button" data-film="${f.id}">
                      <span class="kn-jahr">${G.esc(f.jahr)}</span>
                      <span class="kn-titel"><span class="ru">${G.esc(f.ru)}</span><span class="de">${G.esc(f.de)}</span></span>
                      <span class="kn-stand">${gesehen.has(f.id) ? sternchen((stand()[f.id] || {}).sterne) : '▶'}</span>
                    </button></li>`).join('')}</ol>
                  <div class="kn-zaehler">${gesehen.size} von ${kino.filme.length} ${W.zaehler}</div>`;
                q('#kn-start').addEventListener('click', () => filmStart(naechster.id));
                ctx.tafel.querySelectorAll('[data-film]').forEach(b => b.addEventListener('click', () => filmStart(b.dataset.film)));
                const li = q('.naechster'), ol = q('.kn-programm');
                if (li && ol) ol.scrollTop = Math.max(0, li.offsetTop - ol.offsetTop - 90);
                ctx.zieleSetzen(kino.filme.map(f => 'ziel-film-' + f.id));
                if (raum) raum.aktion('gesehen', [...gesehen]);
            }
            const sternchen = (n) => (n ? '★'.repeat(n) + '☆'.repeat(3 - n) : '✓');
            ctx.beiKlick = (hs) => { if (!lauf && hs.startsWith('ziel-film-')) filmStart(hs.slice(10)); };

            // ---------------- Film läuft ----------------
            async function filmStart(id) {
                const film = kino.filme.find(f => f.id === id);
                if (!film) return;
                beenden();
                const l = lauf = { film, i: 0, t: 0, pause: false, stimme: false, folge: [], warSchon: false };
                tafelFilm(film);
                ctx.zieleSetzen([]);
                const platz = raum && raum.aktion('platz');
                if (platz) raum.geheZu(platz);
                try { await bereit; } catch (e) { console.error(e); }
                if (platz && !aus && lauf === l) await raum.angekommen(platz);      // sonst liefe der Vorspann, während man noch geht
                if (aus || lauf !== l) return;
                const bilder = gemalt && gemalt.film(id);
                if (!bilder) { G.toast(W.kaputt, 'fehler'); programm(); return; }
                // Vorspann und Titel laufen wie Szenen mit; zurück geht es bis zum Titel
                l.folge = [
                    { art: 'vorspann', male: gemalt.vorspann || (teatr ? vorhangAuf : tv ? senderbild : countdown), dauer: ruhig() ? 0.1 : teatr ? 2.6 : tv ? 1.3 : 2.4 },
                    { art: 'titel', male: bilder.titel || ((k, t) => (gemalt.titel || (tv && !teatr ? tvTitel : titelbild))(k, t, film)), ru: film.ru, de: film.de, min: 3.2 },
                    ...film.szenen.map((s, n) => ({ ...s, art: 'szene', n, male: bilder.szenen[s.bild || s.id] || (() => {}) })),
                    { art: 'schluss', male: bilder.schluss || gemalt.schluss || schluss, dauer: 1.8 },
                ];
                if (!raum) { flaeche.hidden = false; flaeche.append(leinwand); } else raum.aktion('leinwand', leinwand);
                if (raum) raum.aktion('saal', { dunkel: true });
                ctx.buehne.classList.add('kino-laeuft');
                band.el.hidden = false; band.leer(); band.pause(false);
                c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.fillStyle = '#000'; c.fillRect(0, 0, B, H);
                if (film.musik) { musik = new Audio(`/module/${ctx.modul.id}/${film.musik}`); musik.loop = true; musik.volume = 0.22; musik.play().catch(() => {}); }
                szene(l.wunsch || 0);
                let vorher = performance.now(), gemaltUm = 0;
                const schritt = (jetzt) => {
                    if (lauf !== l) return;
                    bildId = requestAnimationFrame(schritt);
                    const dt = Math.min(0.1, (jetzt - vorher) / 1000); vorher = jetzt;
                    if (!l.pause) l.t += dt;
                    // Im Saal genügen 20 Bilder je Sekunde (jedes wandert neu auf die Grafikkarte), im großen Bild 30
                    if (jetzt - gemaltUm >= (raum && !gross ? 48 : 31) && !(l.pause && l.gezeigt)) { gemaltUm = jetzt; male(); l.gezeigt = l.pause; }
                    const s = l.folge[l.i];
                    if (!l.pause && l.t >= ende(s) && !l.stimme) weiter(1);
                };
                bildId = requestAnimationFrame(schritt);
            }
            // Wie lange eine Szene mindestens steht: Lesezeit; die Stimme hält sie offen, danach kurzer Nachlauf
            const ende = (s) => s.dauer || Math.max(s.min || (tv ? 3.2 : 5.5), (tv ? 1.6 : 2.4) + ohneAkzent(s.ru || '').length * 0.07, (lauf.fertigUm || 0) + (s.wer ? 0.8 : 1.4));

            function male() {
                const l = lauf, s = l.folge[l.i], t = ruhig() && s.art === 'szene' ? 5 : l.t + (l.davor || 0);
                c.save();
                try { s.male(c, t, s); } catch (e) { if (!s.kaputt) { s.kaputt = true; console.error('Kino, Szene', l.film.id, s.id, e); } }
                c.restore();
                c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
                const blende = l.ueber ? 1 - l.t / (teatr ? 0.35 : 0.9) : 0;      // auf der Bühne kurz: das Bild soll zum Satz passen
                if (blende > 0) { c.globalAlpha = blende; c.drawImage(letztes, 0, 0); c.globalAlpha = 1; }
                if (raum && !gross) raum.aktion('bild');
                const szenen = l.film.szenen.length, i = s.art === 'szene' ? s.n : s.art === 'schluss' ? szenen : -1;
                band.lauf(szenen, i, Math.min(1, l.t / ende(s)));
            }

            function szene(i) {
                const l = lauf;
                // Gespräch im selben Bild: keine Überblendung, die gemalte Zeit läuft durch
                const alt = l.folge[l.i], neu = l.folge[i], gleich = l.i !== i && neu.art === 'szene' && alt.art === 'szene' && (alt.bild || alt.id) === (neu.bild || neu.id);
                l.davor = gleich && i > l.i ? (l.davor || 0) + l.t : l.i === i ? l.davor : 0;
                if (gleich) l.ueber = false;
                else if (l.i !== i) { letztes.getContext('2d').drawImage(leinwand, 0, 0); l.ueber = !ruhig(); if (pinsel) pinsel.leeren(); } else l.ueber = false;
                l.i = i; l.t = 0; l.fertigUm = 0; l.gezeigt = false;
                const s = l.folge[i];
                if (s.art === 'szene') band.zeige(s); else band.leer();      // der Titel steht schon groß im Bild
                if (s.art === 'szene') tafelSzene(s);
                if (raum) raum.aktion('spricht', s.art === 'szene' && s.wer ? s.wer.ru : null);      // Unterricht: wer gerade redet, bewegt sich
                const n = l.folge[i + 1]; if (n && n.ru) Stimmen.vorabladen(n.ru);
                sprich();
            }
            async function sprich() {
                const l = lauf, s = l.folge[l.i], nr = l.nr = (l.nr || 0) + 1;
                if (!s.ru) { l.stimme = false; Stimmen.stop(); return; }
                l.stimme = true;
                await G.pause(l.t < 0.2 ? 500 : 0);
                if (lauf !== l || l.nr !== nr) return;
                if (l.pause) { l.stimme = false; l.offen = true; return; }
                await ctx.sage(s.ru, s.stimme);
                if (lauf !== l || l.nr !== nr) return;
                l.stimme = false;
                if (l.pause) l.offen = true; else l.fertigUm = l.t;
            }
            function weiter(n) {
                const l = lauf, j = l.i + n;
                if (j >= l.folge.length) { fertig(); return; }
                szene(Math.max(Math.min(1, l.i), j));
            }
            function bedienen(was) {
                const l = lauf;
                if (!l || !l.folge.length) return;
                const pause = (an) => {
                    if (l.pause === an) return;
                    l.pause = an; l.gezeigt = false; band.pause(an); ctx.buehne.classList.toggle('kino-pause', an);
                    if (!an) musikWeg(l.film);      // läuft die Aufführung weiter, verstummt das Video
                    if (musik) { if (an) musik.pause(); else musik.play().catch(() => {}); }
                };
                if (was === 'wort') { const sprach = l.stimme; pause(true); if (sprach) l.offen = true; return; }
                if (was === 'pause') {
                    if (!l.pause) { const sprach = l.stimme; pause(true); if (sprach) l.offen = true; Stimmen.stop(); return; }
                    band.gramZu(); pause(false);
                    if (l.offen) { l.offen = false; sprich(); } else Stimmen.stop();      // angefangener Satz beginnt von vorn
                    return;
                }
                if (was === 'ende') { programm(); return; }
                if (was === 'gross') { grossSetzen(!gross); l.gezeigt = false; return; }
                l.offen = false; pause(false);
                if (was === 'vor') weiter(1);
                if (was === 'zurueck') weiter(l.t > 3 && l.i > 1 ? 0 : -1);
                if (was === 'nochmal') szene(l.i);
            }

            // Rechte Tafel während des Films: Szenenfolge und Hintergrund zur laufenden Szene
            function tafelFilm(film) {
                ctx.tafel.innerHTML = `
                  <header class="tafel-kopf kn-kopf">
                    <span class="kn-jahr">${G.esc(film.jahr)}</span>
                    <h2>${G.esc(film.ru)}</h2>
                    <p>${G.esc(film.de)}</p>
                  </header>
                  ${film.video ? '<div class="kn-video" id="kn-video"><button type="button" class="knopf-zweit" id="kn-musik">🎧 Musik anhören (YouTube, braucht Internet)</button></div>' : ''}
                  <ol class="kn-szenen">${film.szenen.map((s, n) => `<li><button type="button" data-n="${n}"><span class="ru">${G.esc(s.ru)}</span></button></li>`).join('')}</ol>
                  <div class="kn-info" id="kn-info"><p class="klein">Gleich geht es los. Ein Satz in der Liste oder ein Wort im Untertitel hält an und wird erklärt.</p></div>
                  <div class="knopf-reihe">
                    <button class="knopf-zweit" id="kn-liste">☰ ${W.viele}</button>
                    <button class="knopf-zweit" id="kn-fragen">Zu den Fragen →</button>
                  </div>`;
                q('#kn-liste').addEventListener('click', programm);
                if (film.video) q('#kn-musik').addEventListener('click', () => musikZeigen(film.video));
                q('#kn-fragen').addEventListener('click', () => { if (lauf) fertig(); });
                ctx.tafel.querySelectorAll('.kn-szenen button').forEach(b => b.addEventListener('click', () => {
                    if (!lauf) return;
                    if (!lauf.folge.length) { lauf.wunsch = 2 + Number(b.dataset.n); G.toast(W.gleich); return; }      // noch auf dem Weg in den Saal
                    satzHalt(2 + Number(b.dataset.n));
                }));
            }
            // Geschützte Werke: die Aufnahme kommt als eingebettetes Video vom Kanal des Orchesters oder Hauses.
            // Erst der Klick lädt etwas von YouTube; die stumme Aufführung hält so lange an.
            function musikZeigen(v) {
                const l = lauf;
                if (l && !l.pause) bedienen('wort');
                Stimmen.stop();
                q('#kn-video').innerHTML = `<iframe title="${G.esc(v.titel)}" src="https://www.youtube-nocookie.com/embed/${encodeURIComponent(v.id)}?autoplay=1&rel=0" allow="autoplay; encrypted-media; fullscreen" referrerpolicy="strict-origin-when-cross-origin" style="width:100%;aspect-ratio:16/9;border:0;border-radius:10px"></iframe>
                    <p class="klein">${G.esc(v.titel)} · Kanal: ${G.esc(v.kanal)} (YouTube)</p>`;
            }
            function musikWeg(film) {
                const kasten = q('#kn-video');
                if (!kasten || !kasten.querySelector('iframe')) return;
                kasten.innerHTML = '<button type="button" class="knopf-zweit" id="kn-musik">🎧 Musik anhören (YouTube, braucht Internet)</button>';
                q('#kn-musik').addEventListener('click', () => musikZeigen(film.video));
            }
            // Satz aus der Liste: Bild und Erklärung dazu, einmal vorlesen – und stehen bleiben, bis man ▶ drückt
            function satzHalt(i) {
                const l = lauf;
                Stimmen.stop();
                l.pause = true; band.pause(true); ctx.buehne.classList.add('kino-pause');
                if (musik) musik.pause();
                szene(i);
                l.nr++;                                  // die Stimme des Ablaufs schweigt, hier spricht nur der angetippte Satz
                l.stimme = false; l.offen = true;        // ▶ liest den Satz von vorn und spielt dann weiter
                l.t = 5; l.ueber = false; l.gezeigt = false;      // Standbild mitten aus der Szene, nicht ihr leerer Anfang
                const s = l.folge[i];
                ctx.sage(s.ru, s.stimme);
            }
            // Namen im Untertitel: Antippen zeigt in der Tafel, wer das war (Szenenfeld `personen`: stamm, name, text)
            let aktSzene = null;
            band.el.addEventListener('click', (e) => {
                const w = e.target.closest('.kn-text .ru .wort');
                const info = q('#kn-info');
                if (!w || !info || !aktSzene || !aktSzene.personen) return;
                const wort = w.textContent.replace(/\u0301/g, '').toLowerCase();
                const p = aktSzene.personen.find(x => wort.startsWith(x.stamm.toLowerCase()));
                if (!p) return;
                info.innerHTML = `<div class="kn-info-kopf"><b>${G.esc(p.name)}</b><span>${G.esc(p.jahre || '')}</span></div><p>${G.esc(p.text)}</p>`;
                info.classList.remove('rein'); void info.offsetWidth; info.classList.add('rein');
            });
            function tafelSzene(s) {
                aktSzene = s;
                const info = q('#kn-info');
                if (!info) return;
                info.innerHTML = `<div class="kn-info-kopf">${s.jahr ? `<b>${G.esc(s.jahr)}</b>` : ''}<span>Der ganze Satz</span></div>${G.satzErklaerung(s.ru, s.de, s.teile, s.info, W.info)}`;
                info.classList.remove('rein'); void info.offsetWidth; info.classList.add('rein');
                ctx.tafel.querySelectorAll('.kn-szenen li').forEach((li, n) => {
                    li.classList.toggle('jetzt', n === s.n);
                    if (n <= s.n) li.classList.add('war');
                    if (n === s.n) { const ol = li.parentElement; if (li.offsetTop < ol.scrollTop || li.offsetTop + li.offsetHeight > ol.scrollTop + ol.clientHeight) ol.scrollTop = li.offsetTop - ol.clientHeight / 2; }
                });
            }

            function beenden() {
                const lief = lauf;
                lauf = null;
                musikAus();
                cancelAnimationFrame(bildId);
                if (gross) grossSetzen(false);
                if (!lief) return;
                Stimmen.stop();
                band.el.hidden = true; band.gramZu();
                flaeche.hidden = true;
                ctx.buehne.classList.remove('kino-laeuft', 'kino-pause');
                if (raum) { raum.aktion('leinwand', null); raum.aktion('spricht', null); raum.aktion('saal', { dunkel: false }); }
                if (pinsel) pinsel.leeren();
            }

            // ---------------- Fragen zum Film ----------------
            function fertig() {
                const film = lauf.film;
                beenden();
                const e = stand()[film.id] = stand()[film.id] || {};
                e.gesehen = true; ctx.speichern();
                if (raum) raum.aktion('gesehen', gesehenIds());
                const deck = film.fragen.map(f => ({ ...f }));
                let i = 0, richtig = 0;
                if (!deck.length) { ergebnis(); return; }
                ctx.tafel.innerHTML = `
                  <header class="tafel-kopf kn-kopf">
                    <span class="kn-jahr">${G.esc(film.jahr)}</span>
                    <h2>${G.esc(film.ru)}</h2>
                    <p>${deck.length} ${W.fragen}</p>
                  </header>
                  <div class="wo-frage">
                    <button class="hoer-knopf klein" id="kn-hoer" title="Frage nochmal hören">🔊</button>
                    <div><div class="fp-frage" id="kn-frage"></div></div>
                  </div>
                  <div class="hilfe-zeile">
                    <button class="hilfe-knopf" id="kn-deutsch" title="Frage auf Deutsch (zählt als Hilfe)"><span class="flagge" aria-hidden="true"></span>Frage auf Deutsch</button>
                    <span class="uebersetzung" id="kn-ueb"></span>
                  </div>
                  <div class="balken"><div id="balken-fuellung"></div></div>
                  <div class="wo-optionen kn-optionen" id="kn-opt"></div>
                  <div class="rueckmeldung" id="kn-rueck"></div>
                  <div id="kn-danach"></div>`;
                let hilfe = false;
                q('#kn-hoer').addEventListener('click', () => ctx.sage(deck[i].text));
                q('#kn-deutsch').addEventListener('click', (ev) => { hilfe = true; q('#kn-ueb').textContent = `„${deck[i].de}“`; ev.currentTarget.classList.add('benutzt'); });
                function frage() {
                    const f = deck[i];
                    hilfe = false;
                    q('#kn-deutsch').classList.remove('benutzt');
                    q('#kn-ueb').textContent = ''; q('#kn-danach').innerHTML = '';
                    q('#kn-rueck').className = 'rueckmeldung'; q('#kn-rueck').innerHTML = '';
                    G.satz(q('#kn-frage'), f.text, { de: f.de });
                    const box = q('#kn-opt'); box.innerHTML = '';
                    G.mischen([{ ...f.richtig, ok: true }, ...f.falsch]).forEach((o, n) => {
                        const b = document.createElement('button');
                        b.className = 'antwort wo-option';
                        b.style.animationDelay = (n * 0.05) + 's';
                        b.innerHTML = `<span class="ru">${G.esc(o.text)}</span>`;
                        b.addEventListener('click', () => waehle(o, b, f));
                        box.appendChild(b);
                    });
                    ctx.sage(f.text);
                }
                function waehle(o, knopf, f) {
                    const rm = q('#kn-rueck');
                    if (!o.ok) {
                        hilfe = true;
                        knopf.classList.add('daneben'); knopf.disabled = true;
                        rm.className = 'rueckmeldung schlecht';
                        rm.innerHTML = G.hinweisHtml(o.hinweis, o.text, o.de);
                        return;
                    }
                    if (!hilfe) richtig++;
                    ctx.tafel.querySelectorAll('.wo-option').forEach(b => { b.disabled = true; });
                    knopf.classList.add('treffer');
                    rm.className = 'rueckmeldung gut';
                    rm.innerHTML = `✓ <strong></strong><br><b class="kn-ok-de">${G.esc(o.de)}</b>${f.erkl ? `<br><span class="klein">${G.esc(f.erkl)}</span>` : ''}`;
                    G.satz(rm.querySelector('strong'), o.text, { box: G.gramBox(rm), de: o.de });
                    ctx.sage(o.text);
                    i++;
                    q('#balken-fuellung').style.width = (i / deck.length * 100) + '%';
                    q('#kn-danach').innerHTML = `<button class="knopf-haupt" id="kn-weiter">${i < deck.length ? 'Nächste Frage' : 'Ergebnis'} <span>→</span></button>`;
                    q('#kn-weiter').addEventListener('click', () => { Stimmen.stop(); if (i < deck.length) frage(); else ergebnis(); });
                }
                function ergebnis() {
                    const sterne = !deck.length || richtig === deck.length ? 3 : richtig >= deck.length - 1 ? 2 : 1;
                    e.sterne = Math.max(e.sterne || 0, sterne); ctx.speichern();
                    const n = kino.filme[kino.filme.indexOf(film) + 1], alle = gesehenIds().length === kino.filme.length;
                    ctx.tafel.innerHTML = `
                      <header class="tafel-kopf kn-kopf"><span class="kn-jahr">${G.esc(film.jahr)}</span><h2>${G.esc(film.ru)}</h2><p>${G.esc(film.de)}</p></header>
                      <div class="ergebnis">
                        <div class="sterne">${G.sterne(sterne)}</div>
                        ${deck.length ? `<p><strong>${richtig} von ${deck.length}</strong> auf Anhieb richtig.</p>` : ''}
                        ${alle ? `<p>${W.alle}</p>` : ''}
                      </div>
                      ${n ? `<button class="knopf-haupt kn-start" id="kn-naechster"><b class="kn-dreieck">▶</b><b class="kn-start-text">${G.esc(n.jahr)} · <i class="ru">${G.esc(n.ru)}</i></b></button>` : ''}
                      <div class="knopf-reihe">
                        <button class="knopf-zweit" id="kn-wieder">↻ Nochmal sehen</button>
                        <button class="knopf-zweit" id="kn-liste">☰ ${W.viele}</button>
                      </div>`;
                    if (n) q('#kn-naechster').addEventListener('click', () => filmStart(n.id));
                    q('#kn-wieder').addEventListener('click', () => filmStart(film.id));
                    q('#kn-liste').addEventListener('click', programm);
                    ctx.zieleSetzen(kino.filme.map(f => 'ziel-film-' + f.id));
                    ctx.sage(sterne === 3 ? 'Отли́чно!' : 'Хорошо́!');
                }
                if (deck.length) frage();
            }

            programm();
            return () => {
                beenden();
                aus = true;
                removeEventListener('keydown', beiTaste);
                band.el.remove(); flaeche.remove(); voll.remove();
            };
        }
    };
    Gorod.bausteine.urok = Gorod.bausteine.kino;           // laufender Unterricht an der Schultafel (kino.art: 'urok')
    Gorod.bausteine.televizor = Gorod.bausteine.kino;      // Fernseher im Wohnzimmer
    Gorod.bausteine.spektakl = Gorod.bausteine.kino;       // Aufführung im Bolschoi
})();
