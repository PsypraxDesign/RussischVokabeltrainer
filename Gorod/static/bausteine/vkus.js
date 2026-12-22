// Baustein „Wie schmeckt das?“ (Küche, Stufe vkus) – und die gemeinsame Rundenmaschine der Küchen-Stufen vkus und zdorovye.
//
// Startseite = „Degustationsbrett“: neun Übungsformen als Teller mit Sternen.
//   probe        Probierteller: Speisen antippen, Vera sagt, wie sie schmecken (Adjektiv, Satz, Gegensatz)
//   wahl         Vera fragt, man wählt (Geschmack, Endung, вкусный/вкусно, Steigerung, Meinung, zubereitet) – Rundenmaschine Gorod.wahlrunde
//   paare        Gegensatzpaare verbinden
//   bauen        Ein Gericht beschreiben: aus Wörtern einen Satz bauen
//
// Inhalt: ctx.inhalt.vkus (werkzeuge/kukhnya/vkus.py). Fortschritt: ctx.stand.vkus_sterne[<form>], ctx.stand.vkus_probiert[].
// Im 3D-Raum (ctx.raum3d): Vera hält das Gefragte hoch (zeig), schaut froh/ratlos (koechin), serviert das beschriebene Gericht (servieren).
// Ohne 3D läuft alles unverändert. Dieselbe Datei liefert für zdorovye.js: Gorod.kuche (bild, glyph, vera, sterne …) und Gorod.wahlrunde.

(function () {
    const G = Gorod;
    const KU = G.kuche = G.kuche || {};
    const esc = G.esc;
    const STIMME = 'weiblich';

    // ------------------------------------------------------------------ gemeinsame Helfer
    // Gemaltes Speisebild (Gorod.speise(id) von speisenbilder.js; fehlt es, ein schlichter Teller)
    KU.bild = function (id, klasse = '') {
        let svg = '';
        try { svg = (typeof G.speise === 'function' && G.speise(id)) || ''; } catch (e) { svg = ''; }
        if (!svg) svg = '<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="40" fill="#efe4cf"/><circle cx="50" cy="50" r="28" fill="#dccaa4"/></svg>';
        return `<span class="kb ${klasse}" role="img" aria-label="${esc(id)}">${svg}</span>`;
    };

    // Nährstoff-Zeichen (gemalt, einfarbig auf Farbscheibe)
    const GLYPHEN = {
        belok: '<circle cx="12" cy="30" r="6"/><circle cx="24" cy="16" r="6"/><circle cx="36" cy="30" r="6"/><path d="M16 26l5-6M28 20l5 6" fill="none"/>',
        uglevody: '<path d="M24 8l13 7.5v15L24 38 11 30.5v-15z" fill="none"/><path d="M24 8v-4M37 30.5l4 2.3M11 30.5l-4 2.3" fill="none"/><circle cx="24" cy="23" r="3.5"/>',
        zhir: '<path d="M24 6c8 10 13 16 13 23a13 13 0 0 1-26 0c0-7 5-13 13-23z"/><path d="M17 31a7 7 0 0 0 6 6" fill="none" class="aus"/>',
        vitaminy: '<circle cx="24" cy="24" r="7"/><path d="M24 5v8M24 35v8M5 24h8M35 24h8M10.5 10.5l5.7 5.7M31.8 31.8l5.7 5.7M37.5 10.5l-5.7 5.7M16.2 31.8l-5.7 5.7" fill="none"/>',
        mineraly: '<path d="M24 5l14 12-14 26L10 17z"/><path d="M10 17h28M24 5l-5 12 5 26 5-26z" fill="none" class="aus"/>',
        kletchatka: '<path d="M24 42V18" fill="none"/><path d="M24 20c-6 0-8-5-8-9 6 0 8 4 8 9zM24 20c6 0 8-5 8-9-6 0-8 4-8 9zM24 29c-6 0-8-5-8-9 6 0 8 4 8 9zM24 29c6 0 8-5 8-9-6 0-8 4-8 9zM24 38c-6 0-8-5-8-9 6 0 8 4 8 9zM24 38c6 0 8-5 8-9-6 0-8 4-8 9z"/>',
        voda: '<path d="M17 7c5 7 8 11 8 16a8 8 0 0 1-16 0c0-5 3-9 8-16z"/><path d="M33 20c4 5 6 8 6 12a6 6 0 0 1-12 0c0-4 2-7 6-12z"/>',
        kalorii: '<path d="M24 4c2 8 11 12 11 24a11 11 0 0 1-22 0c0-6 3-9 5-12 1 4 3 5 4 5 0-6-2-10 2-17z"/><path d="M24 40a5 5 0 0 1-5-5c0-4 3-5 5-9 2 4 5 5 5 9a5 5 0 0 1-5 5z" class="aus"/>',
    };
    KU.glyph = (key) => `<svg class="kg" viewBox="0 0 48 48" aria-hidden="true">${GLYPHEN[key] || ''}</svg>`;

    // Wera als kleines Bildnis: rotes Kopftuch mit weißen Tupfen, blaue Schürze
    KU.vera = function () {
        return `<svg class="kvera" viewBox="0 0 64 64" role="img" aria-label="Wera">
          <path d="M8 64c2-14 12-20 24-20s22 6 24 20z" fill="#2b5fa8"/><path d="M24 46l8 12 8-12z" fill="#fbf7ef"/>
          <ellipse cx="32" cy="29" rx="14" ry="16" fill="#f1c9a5"/>
          <path d="M16 28c-2-14 8-22 16-22s18 8 16 22c-2-7-6-11-16-11S18 21 16 28z" fill="#c8402f"/>
          <path d="M12 30c-1-8 3-14 8-18l3 10-9 12zM52 30c1-8-3-14-8-18l-3 10 9 12z" fill="#b2352a"/>
          <g fill="#fbf7ef"><circle cx="24" cy="12" r="1.7"/><circle cx="33" cy="9" r="1.7"/><circle cx="42" cy="13" r="1.7"/><circle cx="19" cy="20" r="1.5"/><circle cx="46" cy="21" r="1.5"/><circle cx="30" cy="17" r="1.5"/></g>
          <circle cx="26" cy="30" r="1.7" fill="#4a342a"/><circle cx="38" cy="30" r="1.7" fill="#4a342a"/>
          <circle cx="22.5" cy="35" r="3" fill="#e9967f" opacity=".55"/><circle cx="41.5" cy="35" r="3" fill="#e9967f" opacity=".55"/>
          <path d="M27 38c2 3 8 3 10 0" fill="none" stroke="#9c4a3a" stroke-width="1.8" stroke-linecap="round"/>
        </svg>`;
    };

    // Aktion im 3D-Raum – fehlt der Raum oder die Aktion, passiert einfach nichts
    KU.aktion = function (ctx, name, daten) {
        try { if (ctx.raum3d && ctx.raum3d.aktion) return ctx.raum3d.aktion(name, daten); } catch (e) { /* Raum kennt die Aktion nicht */ }
    };
    KU.laune = (ctx, laune) => KU.aktion(ctx, 'koechin', { laune });

    KU.sternAnzahl = (richtig, n) => (richtig >= n * 0.85 ? 3 : richtig >= n * 0.6 ? 2 : 1);
    KU.sterneHtml = (n) => `<span class="ku-sterne" aria-label="${n} von 3 Sternen">${[0, 1, 2].map(i => `<i class="${i < n ? 'an' : 'aus'}">★</i>`).join('')}</span>`;
    KU.sterneBest = function (ctx, schluessel, form, n) {
        const s = (ctx.stand[schluessel] = ctx.stand[schluessel] || {});
        if ((s[form] || 0) < n) { s[form] = n; ctx.speichern(); }
        return s[form];
    };
    KU.kopf = (titelRu, titelDe, rechts = '') => `<div class="ku-leiste"><button class="ku-zurueck" type="button" title="Zurück zur Übersicht">← Übersicht</button>
        <div class="ku-titel"><span class="ru">${esc(titelRu)}</span><small>${esc(titelDe)}</small></div><span class="ku-zaehler">${rechts}</span></div>`;
    KU.hoerKnopf = (text) => G.hoerKnopf(text, STIMME);       // 🔊 in Weras Sprechblasen
    KU.sprich = (ctx, text) => { try { return ctx.sage(text, STIMME); } catch (e) { return Promise.resolve(); } };
    KU.vorab = (text) => { try { Stimmen.vorabladen(text); } catch (e) { /* ohne Vorladen */ } };

    // ------------------------------------------------------------------ Rundenmaschine „Vera fragt – du wählst“
    // o: { wurzel, form {id, titel_ru, titel_de, runde, aufgaben[]}, stand (Schlüssel in ctx.stand), fest?: Reihenfolge der Optionen beibehalten,
    //      zurueck(), weiter? {titel, los()} }
    // Aufgabe: bild[], vorgabe?, kontext[{ru,de}], frage{ru,de}, optionen[{ru,de,ok?,hinweis?,bild?,symbol?,farbe?}], danach{ru,de}, tipp, zeig?, laune?
    G.wahlrunde = function (ctx, o) {
        const aufg = o.form.aufgaben;
        const w = o.wurzel;
        const q = (s) => w.querySelector(s);
        let deck = [], i = 0, richtig = 0, fehler = 0, hilfe = false, tipps = 0, gesperrt = false, laufend = true, letzte = [], a = null, opts = [];

        function mischen() {
            const neu = G.mischen(aufg.filter(x => !letzte.includes(x.id)));
            const alt = G.mischen(aufg.filter(x => letzte.includes(x.id)));
            return neu.concat(alt).slice(0, Math.min(o.form.runde || 8, aufg.length));
        }

        function aufbauen() {
            w.innerHTML = `
              ${KU.kopf(o.form.titel_ru, o.form.titel_de, '<span class="wk-zaehler"></span>')}
              <div class="balken wk-balken"><div class="wk-balken-f"></div></div>
              <div class="wk-arbeit">
                <div class="wk-karte">
                  <div class="wk-bilder"></div>
                  <div class="wk-vorgabe" hidden></div>
                  <div class="wk-kontext"></div>
                  <div class="wk-frage">
                    <button class="hoer-knopf klein wk-hoer" type="button" title="Nochmal hören">🔊</button>
                    <div class="wk-frage-ru"></div>
                  </div>
                  <div class="gram-box wk-gram" hidden></div>
                  <div class="wk-uebs" hidden></div>
                </div>
                <div class="wk-optionen antworten"></div>
                <div class="wk-hilfen">
                  <button class="hilfe-knopf wk-b-ueb" type="button" title="Auf Deutsch zeigen (zählt als Hilfe)"><span class="flagge" aria-hidden="true"></span>Übersetzung</button>
                  <button class="hilfe-knopf wk-b-tipp" type="button" title="Ein Tipp (zählt als Hilfe)">💡 Tipp</button>
                </div>
                <div class="hinweis-karte wk-tipp" hidden></div>
                <div class="rueckmeldung wk-rm"></div>
              </div>
              <div class="wk-ende"></div>`;
            q('.ku-zurueck').addEventListener('click', () => o.zurueck());
            q('.wk-hoer').addEventListener('click', sprich);
            q('.wk-b-ueb').addEventListener('click', uebersetzen);
            q('.wk-b-tipp').addEventListener('click', tipp);
        }

        function sprich() {
            if (!a) return;
            const k = q('.wk-hoer');
            k.classList.add('spricht');
            KU.sprich(ctx, a.frage.ru.replace(/…/g, ' ')).then(() => k.classList.remove('spricht'));
        }

        function aufgabe() {
            a = deck[i];
            if (!a || !laufend) return;
            fehler = 0; hilfe = false; tipps = 0; gesperrt = false;
            q('.wk-zaehler').textContent = `${i + 1} / ${deck.length}`;
            q('.wk-karte').dataset.aufgabe = a.id;
            q('.wk-balken-f').style.width = (i / deck.length * 100) + '%';
            const b = q('.wk-bilder');
            b.innerHTML = a.bild.map(x => `<span class="wk-teller">${KU.bild(x)}</span>`).join(a.bild.length > 1 ? '<span class="wk-gegen" aria-hidden="true">↔</span>' : '');
            b.hidden = !a.bild.length;
            const vg = q('.wk-vorgabe'); vg.hidden = !a.vorgabe; vg.textContent = a.vorgabe || '';
            const kx = q('.wk-kontext');
            kx.innerHTML = (a.kontext || []).map(() => '<div class="wk-ktx"><span class="ru"></span></div>').join('');
            kx.querySelectorAll('.ru').forEach((el, n) => G.satz(el, a.kontext[n].ru, { box: q('.wk-gram'), de: a.kontext[n].de }));
            G.satz(q('.wk-frage-ru'), a.frage.ru, { box: q('.wk-gram'), de: a.frage.de });
            q('.wk-gram').hidden = true;
            const u = q('.wk-uebs'); u.hidden = true; u.textContent = '';
            q('.wk-b-ueb').classList.remove('benutzt'); q('.wk-b-tipp').classList.remove('benutzt');
            const t = q('.wk-tipp'); t.hidden = true; t.textContent = '';
            const rm = q('.wk-rm'); rm.className = 'rueckmeldung wk-rm'; rm.innerHTML = '';
            opts = o.fest ? a.optionen.slice() : G.mischen(a.optionen);
            const lst = q('.wk-optionen');
            lst.classList.remove('mit-de');
            lst.classList.toggle('wk-bildopt', opts.some(x => x.bild));
            lst.classList.toggle('wk-liste', !opts.some(x => x.bild) && opts.some(x => x.ru.length > 17));
            lst.innerHTML = opts.map((x, k) => `<button class="antwort wk-opt" type="button" data-k="${k}"${x.farbe ? ` style="--of:${x.farbe}"` : ''}>
                ${x.bild ? `<span class="wk-o-bild">${KU.bild(x.bild)}</span>` : ''}${x.symbol ? `<span class="wk-o-sym">${KU.glyph(x.symbol)}</span>` : ''}
                <span class="wk-o-text"><span class="ru">${esc(x.ru)}</span><span class="de">${esc(x.de)}</span></span></button>`).join('');
            lst.querySelectorAll('.wk-opt').forEach(btn => btn.addEventListener('click', () => waehle(+btn.dataset.k, btn)));
            KU.aktion(ctx, 'zeig', a.zeig ? { id: a.zeig } : null);
            KU.laune(ctx, a.laune || 'denkt');
            sprich();
            const n = deck[i + 1];
            if (n) KU.vorab(n.frage.ru.replace(/…/g, ' '));
        }

        function uebersetzen() {
            if (!a || gesperrt) return;
            hilfe = true;
            const u = q('.wk-uebs'); u.hidden = false;
            u.innerHTML = (a.kontext || []).map(k => `<div class="wk-uebs-k">${esc(k.de)}</div>`).join('') + `<div>${esc(a.frage.de)}</div>`;
            q('.wk-optionen').classList.add('mit-de');
            q('.wk-b-ueb').classList.add('benutzt');
        }

        // Erster Tipp: der Hinweis. Zweiter: eine falsche Antwort wird ausgegraut.
        function tipp() {
            if (!a || gesperrt) return;
            hilfe = true; tipps++;
            q('.wk-b-tipp').classList.add('benutzt');
            const h = q('.wk-tipp');
            h.hidden = false; h.textContent = '💡 ' + a.tipp;
            h.classList.remove('auf'); void h.offsetWidth; h.classList.add('auf');
            if (tipps >= 2) {
                const weg = [...w.querySelectorAll('.wk-opt:not(.daneben):not(.weg)')].find(b => !opts[+b.dataset.k].ok);
                if (weg) { weg.classList.add('weg'); weg.disabled = true; }
            }
        }

        function waehle(k, btn) {
            if (gesperrt || btn.classList.contains('daneben')) return;
            const x = opts[k];
            if (x.ok) treffer(x, btn); else daneben(x, btn);
        }

        function treffer(x, btn) {
            gesperrt = true;
            if (!fehler && !hilfe) richtig++;
            btn.classList.add('treffer');
            w.querySelectorAll('.wk-opt').forEach(b => { if (b !== btn) b.classList.add('still'); b.disabled = true; });
            // Lücke im Satz füllen: der ganze Satz steht dann da
            if (/…/.test(a.frage.ru)) G.satz(q('.wk-frage-ru'), a.danach.ru, { box: q('.wk-gram'), de: a.danach.de });
            const rm = q('.wk-rm');
            rm.className = 'rueckmeldung wk-rm gut';
            rm.innerHTML = `<div class="wk-gut"><span class="wk-haken">✓</span><div>
                <div class="gb-ueb wk-ueb">${esc(a.danach.de)}</div>
                <div class="wk-danach"><span class="ru"></span></div></div></div>
              <div class="knopf-reihe wk-weiter-reihe"><button class="knopf-haupt wk-weiter" type="button">${i + 1 >= deck.length ? 'Ergebnis' : 'Weiter'} <span>→</span></button></div>`;
            G.satz(rm.querySelector('.wk-danach .ru'), a.danach.ru, { box: G.gramBox(rm), de: a.danach.de });
            rm.querySelector('.wk-weiter').addEventListener('click', weiter);
            KU.laune(ctx, 'froh');
            KU.sprich(ctx, a.danach.ru);
        }

        function daneben(x, btn) {
            fehler++;
            btn.classList.add('daneben'); btn.disabled = true;
            const rm = q('.wk-rm');
            rm.className = 'rueckmeldung wk-rm schlecht';
            rm.innerHTML = G.hinweisHtml(x.hinweis, x.ru, x.de) + `<div class="klein wk-nochmal">${fehler >= 2 ? 'Nimm den 💡 Tipp – oder hör die Frage noch einmal.' : 'Versuch es noch einmal.'}</div>`;
            rm.classList.remove('wackel'); void rm.offsetWidth; rm.classList.add('wackel');
            KU.laune(ctx, 'nein');
        }

        function weiter() {
            if (!laufend) return;
            i++;
            if (i >= deck.length) ende(); else aufgabe();
        }

        function ende() {
            const n = deck.length;
            const sterne = KU.sternAnzahl(richtig, n);
            const bisher = (ctx.stand[o.stand] || {})[o.form.id] || 0;
            KU.sterneBest(ctx, o.stand, o.form.id, sterne);
            q('.wk-arbeit').hidden = true;
            q('.wk-balken-f').style.width = '100%';
            KU.aktion(ctx, 'zeig', null);
            KU.laune(ctx, sterne >= 2 ? 'froh' : 'ok');
            q('.wk-ende').innerHTML = `<div class="ergebnis wk-ergebnis">
                <div class="sterne">${G.sterne(sterne)}</div>
                <p><strong>${richtig} von ${n}</strong> auf Anhieb richtig.</p>
                ${bisher > sterne ? `<p class="klein">Bestes Ergebnis bisher: ${bisher} von 3 Sternen</p>` : ''}
                <div class="knopf-reihe wk-ende-knoepfe">
                  <button class="knopf-zweit" id="wk-nochmal" type="button">↻ Noch eine Runde</button>
                  <button class="knopf-zweit" id="wk-uebersicht" type="button">Übersicht</button>
                  ${o.weiter ? `<button class="knopf-haupt" id="wk-weiter-stufe" type="button">Weiter: ${esc(o.weiter.titel)} <span>→</span></button>` : ''}
                </div></div>`;
            q('#wk-nochmal').addEventListener('click', runde);
            q('#wk-uebersicht').addEventListener('click', () => o.zurueck());
            const ws = q('#wk-weiter-stufe'); if (ws) ws.addEventListener('click', () => o.weiter.los());
            KU.sprich(ctx, sterne === 3 ? 'Отли́чно!' : 'Хорошо́!');
        }

        function runde() {
            if (deck.length) letzte = deck.map(x => x.id);
            deck = mischen(); i = 0; richtig = 0;
            aufbauen(); aufgabe();
        }

        runde();
        return { stop() { laufend = false; KU.aktion(ctx, 'zeig', null); } };
    };

    // ------------------------------------------------------------------ Baustein vkus
    G.bausteine.vkus = {
        start(ctx) {
            const V = ctx.inhalt.vkus;
            const T = ctx.tafel;
            let laufend = true, lauf = null;
            T.classList.add('vk-tafel');

            const naechste = () => {
                const s = ctx.modul.stufen[ctx.modul.stufen.indexOf('vkus') + 1];
                return s ? { id: s, titel: (ctx.modul.stufen_titel || {})[s] || (G.STUFEN_TITEL || {})[s] || s } : null;
            };
            const beende = () => { if (lauf && lauf.stop) lauf.stop(); lauf = null; KU.aktion(ctx, 'zeig', null); };

            // ---------- Startseite: das Degustationsbrett
            function menue() {
                beende();
                KU.laune(ctx, 'ok');
                const stern = ctx.stand.vkus_sterne || {};
                const nx = naechste();
                T.innerHTML = `<div class="vk vk-menue">
                  <header class="tafel-kopf"><h2>${esc(V.titel)}</h2><p>${esc(V.text)}</p></header>
                  <div class="vk-vera"><div class="vk-vera-bild">${KU.vera()}</div>
                    <div class="vk-blase"><span class="ru" id="vk-gruss"></span></div>
                    <div class="gram-box" id="vk-gruss-box" hidden></div></div>
                  <div class="vk-brett">${V.formen.map(f => `
                    <button class="vk-teller" type="button" data-id="${f.id}" title="${esc(f.text)}">
                      <span class="vk-rand"><span class="vk-spiegel">${KU.bild(f.symbol)}</span></span>
                      <span class="vk-name ru">${esc(f.titel_ru)}</span><span class="vk-name-de">${esc(f.titel_de)}</span>
                      ${KU.sterneHtml(f.art === 'probe' ? probeSterne() : (stern[f.id] || 0))}
                    </button>`).join('')}</div>
                  ${nx ? `<div class="knopf-reihe vk-weiter"><button class="knopf-zweit" id="vk-naechste" type="button">Weiter: ${esc(nx.titel)} <span>→</span></button></div>` : ''}
                </div>`;
                const g = T.querySelector('#vk-gruss');
                G.satz(g, V.vera.ru, { box: T.querySelector('#vk-gruss-box'), de: V.vera.de });
                g.after(KU.hoerKnopf(V.vera.ru));
                T.querySelectorAll('.vk-teller').forEach(b => b.addEventListener('click', () => oeffne(V.formen.find(f => f.id === b.dataset.id))));
                const n = T.querySelector('#vk-naechste');
                if (n) n.addEventListener('click', () => ctx.zuStufe(nx.id));
            }

            function oeffne(f) {
                beende();
                if (f.art === 'probe') probe(f);
                else if (f.art === 'wahl') {
                    T.innerHTML = '<div class="vk vk-runde"></div>';
                    const nx = naechste();
                    lauf = G.wahlrunde(ctx, { wurzel: T.firstChild, form: f, stand: 'vkus_sterne', fest: f.id === 'endung', zurueck: menue,
                        weiter: nx ? { titel: nx.titel, los: () => ctx.zuStufe(nx.id) } : null });
                } else if (f.art === 'paare') paare(f);
                else if (f.art === 'bauen') bauen(f);
            }

            // ---------- Probierteller
            const probeSterne = () => {
                const n = (ctx.stand.vkus_probiert || []).length, alle = (V.formen.find(f => f.art === 'probe') || { karten: [] }).karten.length;
                return n >= alle ? 3 : n >= alle * 0.6 ? 2 : n >= 5 ? 1 : 0;
            };

            function probe(f) {
                const K = f.karten;
                const gesehen = new Set(ctx.stand.vkus_probiert || []);
                let aktuell = -1;
                T.innerHTML = `<div class="vk vk-probe">
                  ${KU.kopf(f.titel_ru, f.titel_de, '<span id="vk-zaehl"></span>')}
                  <div class="balken wk-balken"><div class="wk-balken-f" id="vk-balken"></div></div>
                  <div class="vk-detail" id="vk-detail"></div>
                  <div class="gram-box" id="vk-box" hidden></div>
                  <div class="vk-gitter">${K.map(k => `<button class="vk-kachel${gesehen.has(k.id) ? ' probiert' : ''}" type="button" data-id="${k.id}" title="${esc(k.de)}">
                      <span class="vk-kachel-teller">${KU.bild(k.bild)}</span><span class="vk-kachel-ru ru">${esc(k.ru)}</span></button>`).join('')}</div>
                </div>`;
                const D = T.querySelector('#vk-detail');
                const zaehle = () => {
                    T.querySelector('#vk-zaehl').textContent = `${gesehen.size} / ${K.length} probiert`;
                    T.querySelector('#vk-balken').style.width = (gesehen.size / K.length * 100) + '%';
                };
                function zeige(n) {
                    aktuell = (n + K.length) % K.length;
                    const k = K[aktuell];
                    gesehen.add(k.id);
                    ctx.stand.vkus_probiert = [...gesehen]; ctx.speichern();
                    T.querySelectorAll('.vk-kachel').forEach(b => { b.classList.toggle('jetzt', b.dataset.id === k.id); if (b.dataset.id === k.id) b.classList.add('probiert'); });
                    D.innerHTML = `<div class="vk-karte" style="animation:none">
                        <button class="vk-pfeil l" type="button" aria-label="Vorige">‹</button>
                        <div class="vk-gross">${KU.bild(k.bild, 'gross')}</div>
                        <div class="vk-text">
                          <div class="vk-adj ru" id="vk-adj"></div>
                          <div class="gb-ueb vk-ueb">${esc(k.de)}</div>
                          <div class="vk-satz"><span class="ru" id="vk-satz"></span></div>
                          <div class="vk-satz-de">${esc(k.satz.de)}</div>
                          <div class="vk-gegen"><small>Gegenteil</small><button class="vk-gegen-b ru" type="button">${esc(k.gegen.ru)}</button><span class="de">${esc(k.gegen.de)}</span></div>
                        </div>
                        <button class="vk-pfeil r" type="button" aria-label="Nächste">›</button></div>`;
                    G.satz(D.querySelector('#vk-adj'), k.ru, { box: T.querySelector('#vk-box'), de: k.de });
                    G.satz(D.querySelector('#vk-satz'), k.satz.ru, { box: T.querySelector('#vk-box'), de: k.satz.de });
                    D.querySelector('.l').addEventListener('click', () => zeige(aktuell - 1));
                    D.querySelector('.r').addEventListener('click', () => zeige(aktuell + 1));
                    D.querySelector('.vk-gegen-b').addEventListener('click', () => KU.sprich(ctx, k.gegen.ru));
                    KU.aktion(ctx, 'zeig', k.zeig ? { id: k.zeig } : null);
                    KU.laune(ctx, k.laune || 'froh');
                    KU.sprich(ctx, `${k.ru}. ${k.satz.ru}`);
                    zaehle();
                    if (gesehen.size === K.length) { KU.sterneBest(ctx, 'vkus_sterne', f.id, 3); }
                }
                D.innerHTML = `<div class="vk-leer">${KU.vera()}<p>Tippe auf eine Speise: Wera sagt dir, wie sie schmeckt.</p></div>`;
                T.querySelectorAll('.vk-kachel').forEach(b => b.addEventListener('click', () => zeige(K.findIndex(k => k.id === b.dataset.id))));
                T.querySelector('.ku-zurueck').addEventListener('click', menue);
                zaehle();
            }

            // ---------- Gegensätze verbinden
            function paare(f) {
                const FARBEN = ['#2b5fa8', '#c8553d', '#4f9d52', '#d6a446', '#8a5aa8', '#2f8f8f'];
                let pool = G.mischen(f.paare).slice(0, f.runde || 5), fertig = 0, treffer = 0, fehl = 0, wahl = null, gesperrt = false;
                const links = G.mischen(pool.map((p, n) => ({ n, ru: p.ru, de: p.de })));
                const rechts = G.mischen(pool.map((p, n) => ({ n, ru: p.ru2, de: p.de2 })));
                const erst = new Set(pool.map((p, n) => n));      // noch nie falsch verbunden
                T.innerHTML = `<div class="vk vk-paare">
                  ${KU.kopf(f.titel_ru, f.titel_de, `<span id="vk-zaehl">0 / ${pool.length}</span>`)}
                  <div class="balken wk-balken"><div class="wk-balken-f" id="vk-balken"></div></div>
                  <p class="vk-anleitung">Tippe ein Wort an – und dann sein Gegenteil.</p>
                  <div class="vk-zwei">
                    <div class="vk-spalte" id="vk-l">${links.map(x => `<button class="vk-wort" type="button" data-s="l" data-n="${x.n}"><span class="ru">${esc(x.ru)}</span><small>${esc(x.de)}</small></button>`).join('')}</div>
                    <div class="vk-mitte" aria-hidden="true">↔</div>
                    <div class="vk-spalte" id="vk-r">${rechts.map(x => `<button class="vk-wort" type="button" data-s="r" data-n="${x.n}"><span class="ru">${esc(x.ru)}</span><small>${esc(x.de)}</small></button>`).join('')}</div>
                  </div>
                  <div class="rueckmeldung vk-rm"></div>
                  <div class="vk-ende"></div>
                </div>`;
                const rm = T.querySelector('.vk-rm');
                T.querySelector('.ku-zurueck').addEventListener('click', menue);
                const alle = () => [...T.querySelectorAll('.vk-wort')];
                alle().forEach(b => b.addEventListener('click', () => tippe(b)));
                function tippe(b) {
                    if (gesperrt || b.classList.contains('fest')) return;
                    if (wahl && wahl.dataset.s === b.dataset.s) { wahl.classList.remove('gewaehlt'); wahl = (wahl === b) ? null : b; if (wahl) wahl.classList.add('gewaehlt'); if (wahl) KU.sprich(ctx, b.querySelector('.ru').textContent); return; }
                    if (!wahl) { wahl = b; b.classList.add('gewaehlt'); KU.sprich(ctx, b.querySelector('.ru').textContent); return; }
                    const l = wahl.dataset.s === 'l' ? wahl : b, r = wahl.dataset.s === 'l' ? b : wahl;
                    const erster = wahl; wahl = null; erster.classList.remove('gewaehlt');
                    if (l.dataset.n === r.dataset.n) {
                        const n = +l.dataset.n, p = pool[n], farbe = FARBEN[fertig % FARBEN.length];
                        [l, r].forEach(x => { x.classList.add('fest'); x.style.setProperty('--pf', farbe); x.disabled = true; });
                        fertig++; if (erst.has(n)) treffer++;
                        T.querySelector('#vk-zaehl').textContent = `${fertig} / ${pool.length}`;
                        T.querySelector('#vk-balken').style.width = (fertig / pool.length * 100) + '%';
                        rm.className = 'rueckmeldung vk-rm gut';
                        rm.innerHTML = `<div class="gb-ueb wk-ueb">${esc(p.satz_de)}</div><div class="vk-satz"><span class="ru"></span></div>`;
                        G.satz(rm.querySelector('.ru'), p.satz, { box: G.gramBox(rm), de: p.satz_de });
                        KU.laune(ctx, 'froh'); KU.sprich(ctx, p.satz);
                        if (fertig === pool.length) setTimeout(ende, 900);
                    } else {
                        fehl++; erst.delete(+l.dataset.n); erst.delete(+r.dataset.n);
                        const pl = pool[+l.dataset.n], pr = pool[+r.dataset.n];
                        [l, r].forEach(x => { x.classList.add('falsch'); setTimeout(() => x.classList.remove('falsch'), 650); });
                        const a = l.querySelector('.ru').textContent, b2 = r.querySelector('.ru').textContent;
                        rm.className = 'rueckmeldung vk-rm schlecht';
                        rm.innerHTML = G.hinweisHtml(`Das sind keine Gegensätze: ${a} heißt „${pl.de}“ und ${b2} heißt „${pr.de2}“. Suche das Wort, das das Gegenteil von ${a} bedeutet.`, `${a} ↔ ${b2}`, null);
                        KU.laune(ctx, 'nein');
                    }
                }
                function ende() {
                    const n = pool.length;
                    const sterne = treffer >= n ? 3 : treffer >= n * 0.6 ? 2 : 1;
                    const bisher = (ctx.stand.vkus_sterne || {})[f.id] || 0;
                    KU.sterneBest(ctx, 'vkus_sterne', f.id, sterne);
                    const nx = naechste();
                    T.querySelector('.vk-ende').innerHTML = `<div class="ergebnis wk-ergebnis"><div class="sterne">${G.sterne(sterne)}</div>
                      <p><strong>${treffer} von ${n}</strong> Paaren gleich richtig.</p>${bisher > sterne ? `<p class="klein">Bestes Ergebnis bisher: ${bisher} von 3 Sternen</p>` : ''}
                      <div class="knopf-reihe wk-ende-knoepfe"><button class="knopf-zweit" id="vk-nochmal" type="button">↻ Noch eine Runde</button><button class="knopf-zweit" id="vk-uebersicht" type="button">Übersicht</button></div></div>`;
                    T.querySelector('#vk-nochmal').addEventListener('click', () => paare(f));
                    T.querySelector('#vk-uebersicht').addEventListener('click', menue);
                    KU.sprich(ctx, sterne === 3 ? 'Отли́чно!' : 'Хорошо́!');
                }
            }

            // ---------- Ein Gericht beschreiben
            function bauen(f) {
                const gerichte = G.mischen(f.gerichte).slice(0, f.runde || 5);
                let i = 0, punkte = 0, fehl = 0, belegt = [], gesperrt = false;
                const verb = (g) => (g.nomen.genus === 'pl' ? 'sind' : 'ist');
                const kurzDe = (c) => c.de.split(',')[0].replace(/\s*\(.*\)/, '');
                T.innerHTML = `<div class="vk vk-bauen">
                  ${KU.kopf(f.titel_ru, f.titel_de, '<span id="vk-zaehl"></span>')}
                  <div class="balken wk-balken"><div class="wk-balken-f" id="vk-balken"></div></div>
                  <div class="vk-arbeit"></div><div class="vk-ende"></div></div>`;
                T.querySelector('.ku-zurueck').addEventListener('click', menue);
                const A = T.querySelector('.vk-arbeit');

                function gericht() {
                    const g = gerichte[i];
                    belegt = []; gesperrt = false; fehl = 0;
                    T.querySelector('#vk-zaehl').textContent = `${i + 1} / ${gerichte.length}`;
                    T.querySelector('#vk-balken').style.width = (i / gerichte.length * 100) + '%';
                    const chips = G.mischen(g.chips);
                    A.innerHTML = `
                      <div class="vk-bau-kopf"><div class="vk-schale">${KU.bild(g.bild, 'gross')}</div>
                        <div class="vk-bau-satz"><span class="vk-nomen ru" id="vk-nomen"></span>
                          <span class="vk-luecke" data-n="0"></span><span class="vk-komma">,</span> <span class="vk-luecke" data-n="1"></span> <span class="vk-wort-u ru">и о́чень</span> <span class="vk-luecke" data-n="2"></span><span class="vk-punkt">.</span></div></div>
                      <div class="gram-box" id="vk-box" hidden></div>
                      <p class="vk-anleitung">Wähle drei Wörter, die zu <strong>${esc(g.nomen.de.replace(/^(Der|Die|Das) /, ''))}</strong> passen. Das dritte steht nach «и о́чень».</p>
                      <div class="vk-vorrat">${chips.map((c, k) => `<button class="vk-chip" type="button" data-k="${k}"><span class="ru">${esc(c.ru)}</span><small>${esc(c.de)}</small></button>`).join('')}</div>
                      <div class="rueckmeldung vk-rm"></div>`;
                    G.satz(A.querySelector('#vk-nomen'), g.nomen.ru + ' –', { box: A.querySelector('#vk-box'), de: g.nomen.de });
                    const rm = A.querySelector('.vk-rm');
                    A.querySelectorAll('.vk-chip').forEach(b => b.addEventListener('click', () => waehle(g, chips[+b.dataset.k], b, rm)));
                    KU.aktion(ctx, 'zeig', null);
                    KU.laune(ctx, 'denkt');
                    KU.sprich(ctx, g.nomen.ru + '. Опиши́ э́то блю́до!');
                }

                function waehle(g, c, b, rm) {
                    if (gesperrt || b.classList.contains('benutzt') || b.classList.contains('weg')) return;
                    if (!c.ok) {
                        fehl++;
                        b.classList.add('falsch'); setTimeout(() => b.classList.remove('falsch'), 650);
                        rm.className = 'rueckmeldung vk-rm schlecht';
                        rm.innerHTML = G.hinweisHtml(c.hinweis, c.ru, c.de);
                        KU.laune(ctx, 'nein');
                        return;
                    }
                    const n = belegt.length;
                    belegt.push(c);
                    b.classList.add('benutzt'); b.disabled = true;
                    const l = A.querySelector(`.vk-luecke[data-n="${n}"]`);
                    l.textContent = c.ru; l.classList.add('voll'); l.classList.remove('neu'); void l.offsetWidth; l.classList.add('neu');
                    rm.className = 'rueckmeldung vk-rm'; rm.innerHTML = '';
                    KU.sprich(ctx, c.ru);
                    if (belegt.length === 3) fertigSatz(g, rm);
                }

                function fertigSatz(g, rm) {
                    gesperrt = true;
                    if (!fehl) punkte++;
                    const [a, b2, c] = belegt;
                    const ru = `${g.nomen.ru} – ${a.ru}, ${b2.ru} и о́чень ${c.ru}.`;
                    const de = `${g.nomen.de} ${verb(g)} ${kurzDe(a)}, ${kurzDe(b2)} und sehr ${kurzDe(c)}.`;
                    A.querySelectorAll('.vk-chip:not(.benutzt)').forEach(x => x.classList.add('weg'));
                    rm.className = 'rueckmeldung vk-rm gut';
                    rm.innerHTML = `<div class="gb-ueb wk-ueb">${esc(de)}</div><div class="vk-satz"><span class="ru" id="vk-fertig"></span></div>
                       <div class="vk-vera-zeile"><div class="vk-vera-bild klein">${KU.vera()}</div><div class="vk-blase"><span class="ru" id="vk-react"></span><div class="de">${esc(g.reaktion.de)}</div></div></div>
                       <div class="knopf-reihe"><button class="knopf-haupt" id="vk-weiter" type="button">${i + 1 >= gerichte.length ? 'Ergebnis' : 'Weiter'} <span>→</span></button></div>`;
                    G.satz(rm.querySelector('#vk-fertig'), ru, { box: G.gramBox(rm), de });
                    G.satz(rm.querySelector('#vk-react'), g.reaktion.ru, { box: G.gramBox(rm), de: g.reaktion.de });
                    rm.querySelector('#vk-react').after(KU.hoerKnopf(g.reaktion.ru));
                    rm.querySelector('#vk-fertig').after(KU.hoerKnopf(ru));
                    rm.querySelector('#vk-weiter').addEventListener('click', () => { i++; if (i >= gerichte.length) ende(); else gericht(); });
                    KU.laune(ctx, 'froh');
                    if (/^(borshch|shchi|okroshka|pelmeni|bliny|syrniki|olivye|vinegret|kotlety|kasha|pirozhki|kompot)$/.test(g.id)) KU.aktion(ctx, 'servieren', { id: g.id });
                    KU.sprich(ctx, `${ru} ${g.reaktion.ru}`);
                }

                function ende() {
                    const n = gerichte.length;
                    const sterne = KU.sternAnzahl(punkte, n);
                    const bisher = (ctx.stand.vkus_sterne || {})[f.id] || 0;
                    KU.sterneBest(ctx, 'vkus_sterne', f.id, sterne);
                    KU.aktion(ctx, 'servieren', null);
                    A.hidden = true; T.querySelector('#vk-balken').style.width = '100%';
                    T.querySelector('.vk-ende').innerHTML = `<div class="ergebnis wk-ergebnis"><div class="sterne">${G.sterne(sterne)}</div>
                      <p><strong>${punkte} von ${n}</strong> Sätzen ohne Fehlgriff.</p>${bisher > sterne ? `<p class="klein">Bestes Ergebnis bisher: ${bisher} von 3 Sternen</p>` : ''}
                      <div class="knopf-reihe wk-ende-knoepfe"><button class="knopf-zweit" id="vk-nochmal" type="button">↻ Noch eine Runde</button><button class="knopf-zweit" id="vk-uebersicht" type="button">Übersicht</button></div></div>`;
                    T.querySelector('#vk-nochmal').addEventListener('click', () => bauen(f));
                    T.querySelector('#vk-uebersicht').addEventListener('click', menue);
                    KU.sprich(ctx, sterne === 3 ? 'Отли́чно!' : 'Хорошо́!');
                }
                gericht();
            }

            menue();
            return () => { laufend = false; beende(); T.classList.remove('vk-tafel'); KU.laune(ctx, 'ok'); };
        }
    };
})();
