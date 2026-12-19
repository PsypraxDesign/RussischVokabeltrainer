// Baustein „Mit Wera kochen“ (Küche, Stufe kochen)
// Speisekarte mit zwölf Gerichten → Zutaten und Geräte → „Zuschauen“ (Wera kocht und erklärt Schritt für Schritt)
// oder „Mitkochen“ (vor jedem Schritt eine Aufgabe, danach führt Wera den Schritt vor) → Servieren mit
// Beschreibung, Nährwertkarte, Kulturhinweis, Rezeptkarte und Sternen.
//
// Nutzt aus inhalt.json: kochen { gerichte[] } (Format: werkzeuge/kukhnya/rezepte_1.py), woerter[] (Namen von Zutaten und Geräten).
// Raum-Aktionen (nur im 3D-Raum, sonst malt der Baustein eine eigene kleine Bühne über das Bild):
//   gericht {id} | gericht null · kochen {tat, was, in, min?} → { dauer } | kochen null · servieren {id} · zeig {id} | zeig null ·
//   wecker {min, klingelt} · koechin {laune}
// Fragen (frage.art): zutat/geraet = Bilder zur Wahl oder (raum: true) im Raum antippen, übrige = russische Antworten.
// Stand: ctx.stand.kochen = { gerichte: { <id>: { sterne, zuschauen, bestes } }, de_an }
// Zum schnellen Testen: window.KochenTempo = 0.05 verkürzt alle Wartezeiten.

(function () {
    'use strict';
    const G = Gorod;
    const STIMME = 'weiblich';
    const FRAGEN = {
        zutat: { label: 'Zutat', de: 'Hol die richtige Zutat.' },
        geraet: { label: 'Gerät', de: 'Hol das richtige Gerät.' },
        verb: { label: 'Verb', de: 'Welches Verb passt?' },
        zeit: { label: 'Zeit', de: 'Wie lange?' },
        reihenfolge: { label: 'Reihenfolge', de: 'Was kommt jetzt?' },
        fall: { label: 'Fall', de: 'Welche Endung passt?' }
    };
    // Sekunden, die eine Handlung dauert, wenn der Raum keine Dauer meldet (oder es keinen Raum gibt)
    const DAUER = { zeig: 2.6, waschen: 3, schaelen: 3.4, schneiden: 3.6, reiben: 3.4, giessen: 3, geben: 2.8, ruehren: 3.2, kochen: 3.4, braten: 3.4,
        backen: 3.4, abschmecken: 3, kneten: 3.4, schlagen: 3.2, salzen: 2.6, ziehen_lassen: 2.8, kuehlen: 2.8, formen: 3.4, servieren: 3 };
    const MALEN = { // Bühne ohne 3D: Animationsklasse je Handlung
        zeig: 'zeigen', waschen: 'wasser', schaelen: 'schaelen', schneiden: 'hacken', reiben: 'reiben', giessen: 'giessen', geben: 'rein', ruehren: 'ruehren',
        kochen: 'dampf', braten: 'dampf zischt', backen: 'dampf', abschmecken: 'probe', kneten: 'kneten', schlagen: 'ruehren', salzen: 'salz',
        ziehen_lassen: 'ruhe', kuehlen: 'kuehl', formen: 'kneten', servieren: 'zeigen'
    };
    const tempo = () => (typeof window.KochenTempo === 'number' ? window.KochenTempo : 1);
    const warte = (ms) => G.pause(Math.max(0, ms * tempo()));
    const gross = (t) => t.charAt(0).toUpperCase() + t.slice(1);
    const sprichText = (t) => String(t || '').replace(/\s*\[[^\]]*\]/g, '').replace(/_{2,}/g, '…');

    // Bild einer Zutat / eines Geräts / Gerichts (Agent F: Gorod.speise); ohne die Datei ein schlichter Teller
    const TELLER = '<svg viewBox="0 0 100 100" aria-hidden="true"><ellipse cx="50" cy="58" rx="40" ry="32" fill="#fff" stroke="#c9b99a" stroke-width="3"/><ellipse cx="50" cy="56" rx="27" ry="20" fill="#f1e6d0"/></svg>';
    function bild(id) {
        let s = '';
        try { if (typeof G.speise === 'function') s = G.speise(id) || ''; } catch (e) { s = ''; }
        return `<span class="kb-bild" data-bild="${G.esc(id)}">${s || TELLER}</span>`;
    }
    const minText = (min) => (min >= 60 ? `${Math.floor(min / 60)} Std.${min % 60 ? ' ' + (min % 60) + ' Min.' : ''}` : `${min} Min.`);
    const schwerText = ['', 'leicht', 'mittel', 'anspruchsvoll'];

    // Vera, gemalt (kleines Gesicht für Hinweise und Bühne)
    const VERA = `<svg class="kb-vera-svg" viewBox="0 0 64 80" aria-hidden="true">
        <path d="M8 80c0-18 10-28 24-28s24 10 24 28z" fill="#2b5fa8"/><path d="M22 52h20l-2 12H24z" fill="#fbf7ef"/>
        <circle cx="32" cy="30" r="15" fill="#f2c9a0"/><path d="M15 29c0-12 8-19 17-19s17 7 17 19c-4-8-10-11-17-11s-13 3-17 11z" fill="#c8553d"/>
        <circle cx="21" cy="21" r="1.6" fill="#fff"/><circle cx="32" cy="15" r="1.6" fill="#fff"/><circle cx="43" cy="21" r="1.6" fill="#fff"/>
        <circle cx="26.5" cy="31" r="1.7" fill="#2a211c"/><circle cx="37.5" cy="31" r="1.7" fill="#2a211c"/>
        <path d="M26 38c3 3 9 3 12 0" stroke="#9c3f2c" stroke-width="1.8" fill="none" stroke-linecap="round"/></svg>`;

    function start(ctx) {
        const daten = ctx.inhalt.kochen || { gerichte: [] };
        const gerichte = daten.gerichte || [];
        const stand = (ctx.stand.kochen = ctx.stand.kochen || {});
        stand.gerichte = stand.gerichte || {};
        const dish = (id) => gerichte.find(g => g.id === id);
        const woerter = {}, nachHs = {};
        [].concat(ctx.inhalt.woerter || [], ctx.inhalt.umgebung || []).forEach(w => {
            woerter[w.id] = w;
            if (w.hotspot) nachHs[w.hotspot] = w;
        });
        const wort = (id) => woerter[id] || { id, ru: id, de: '' };
        const q = (s) => ctx.tafel.querySelector(s);
        let laufend = true, tok = 0, buehne = null, wartend = null;
        let gespeichertDe = stand.de_an !== false;

        const raum = (name, d) => { if (!ctx.raum3d) return undefined; try { return ctx.raum3d.aktion(name, d); } catch (e) { return undefined; } };
        const imRaum = () => !!ctx.raum3d;
        const sage = (t) => ctx.sage(sprichText(t), STIMME);
        const speichern = () => { try { ctx.speichern(); } catch (e) { /* nichts */ } };
        // Im gezeichneten Bild gibt es Klickflächen nur für Wörter, die im Bild stehen
        const imBild = (id) => !!(ctx.svg && ctx.svg.querySelector('#' + CSS.escape(wort(id).hotspot || 'hs-' + id)));
        const hsVon = (id) => wort(id).hotspot || 'hs-' + id;

        // ---------- Bühne ohne 3D-Raum ----------
        function buehneBauen() {
            if (imRaum()) return;
            buehne = document.createElement('div');
            buehne.className = 'kb-buehne aus';
            buehne.innerHTML = `<div class="kb-wand"></div><div class="kb-tresen"></div>
              <div class="kb-vera">${VERA}<span class="kb-vera-name ru">Ве́ра</span></div>
              <div class="kb-geraet"></div><div class="kb-dinge"></div>
              <div class="kb-dampf"><i></i><i></i><i></i><i></i></div><div class="kb-tat"></div>`;
            ctx.buehne.appendChild(buehne);
        }
        function buehneZeige(an) { if (buehne) buehne.classList.toggle('aus', !an); }
        function buehneTat(a, schritt) {
            if (!buehne) return;
            buehne.className = 'kb-buehne ' + (MALEN[a.tat] || '');
            buehne.querySelector('.kb-geraet').innerHTML = bild(a.in);
            buehne.querySelector('.kb-dinge').innerHTML = (a.was || []).slice(0, 4).map((id, i) => `<span style="--i:${i}">${bild(id)}</span>`).join('');
            buehne.querySelector('.kb-tat').textContent = schritt || '';
        }
        function buehneServiert(id) {
            if (!buehne) return;
            buehne.className = 'kb-buehne dampf zeigen';
            buehne.querySelector('.kb-geraet').innerHTML = bild(id);
            buehne.querySelector('.kb-dinge').innerHTML = '';
            buehne.querySelector('.kb-tat').textContent = 'Прия́тного аппети́та!';
        }

        // ---------- Küchenwecker (Zeitraffer) ----------
        const weckerHtml = `<div class="kb-wecker" id="wecker" hidden>
            <div class="kb-w-uhr"><span class="kb-w-zahl" id="wecker-zahl">00:00</span></div>
            <div class="kb-w-text"><strong class="ru">Ку́хонный та́ймер</strong><span id="wecker-text"></span></div></div>`;
        function zeitText(n) { return `${n} ${Zahlwort.form(n, 'мину́та', 'мину́ты', 'мину́т')}`; }
        function vergangen(n) {
            let w = Zahlwort.zahlwort(n);
            const eins = n % 10 === 1 && n % 100 !== 11;
            if (eins) w = w.replace(/оди́н$/, 'одна́');
            if (n % 10 === 2 && n % 100 !== 12) w = w.replace(/(^|\s)два$/, '$1две');
            return `${eins ? 'Прошла́' : 'Прошло́'} ${w} ${Zahlwort.form(n, 'мину́та', 'мину́ты', 'мину́т')}.`;
        }
        // Wartezeit als Zeitraffer: der Wecker läuft in 2–3 Sekunden herunter
        function zeitraffer(min, gueltig) {
            const box = q('#wecker');
            if (!box || !min) return Promise.resolve();
            box.hidden = false;
            box.classList.remove('klingelt');
            q('#wecker-text').textContent = `${zeitText(min)} – im Zeitraffer`;
            raum('wecker', { min, klingelt: false });
            const gesamt = 2600 * tempo(), t0 = performance.now();
            let letzteAnzeige = -1;
            return new Promise(fertig => {
                const schritt = (jetzt) => {
                    if (!box.isConnected || !gueltig()) { fertig(); return; }
                    const p = Math.min(1, (jetzt - t0) / Math.max(1, gesamt));
                    const rest = Math.round(min * 60 * (1 - p));
                    box.style.setProperty('--p', p.toFixed(3));
                    q('#wecker-zahl').textContent = `${String(Math.floor(rest / 60)).padStart(2, '0')}:${String(rest % 60).padStart(2, '0')}`;
                    if (Math.floor(p * 5) !== letzteAnzeige) { letzteAnzeige = Math.floor(p * 5); raum('wecker', { min: Math.max(1, Math.ceil(min * (1 - p))), klingelt: false }); }
                    if (p < 1) { requestAnimationFrame(schritt); return; }
                    box.classList.add('klingelt');
                    raum('wecker', { min: 0, klingelt: true });
                    ctx.sage(vergangen(min), STIMME);
                    q('#wecker-text').textContent = vergangen(min);
                    warte(1100).then(fertig);
                };
                requestAnimationFrame(schritt);
            });
        }

        // ---------- Handlung vorführen (Raum oder Bühne) ----------
        // Wera führt den Schritt vor und spricht ihn; gibt zurück, wenn alles (auch die Wartezeit) vorbei ist
        // halt: Pause nach dem Satz, bevor der Wecker läuft (danach spricht Wera ja wieder)
        async function vorfuehren(s, gueltig, halt, mitSprache = true) {
            const a = s.aktion || {};
            const r = raum('kochen', { tat: a.tat, was: a.was || [], in: a.in, min: a.min });
            const dauer = (r && typeof r.dauer === 'number' ? r.dauer : DAUER[a.tat] || 3) * 1000;
            buehneTat(a, '');
            buehneZeige(true);
            if (imRaum()) { raum('koechin', { laune: 'froh' }); }
            const gesprochen = mitSprache ? Promise.resolve(sage(s.ru)) : Promise.resolve();
            await Promise.all([gesprochen, warte(Math.max(dauer, 1000 + s.ru.length * 38))]);
            if (!gueltig()) return;
            if (!a.min) return;
            if (halt) await halt();
            if (gueltig()) await zeitraffer(a.min, gueltig);
        }

        // ---------- Gemeinsame Bausteine der Oberfläche ----------
        function satzHtml(id, klasse = '') { return `<span class="kb-satz ru ${klasse}" id="${id}"></span>`; }
        function zeigeSatz(el, ru, de) {
            const box = el.parentElement.querySelector('.gram-box') || (() => { const b = document.createElement('div'); b.className = 'gram-box'; b.hidden = true; el.after(b); return b; })();
            G.satz(el, ru, { box, stimme: STIMME, de });
        }
        function deSchalter(wo) {
            return `<button class="hilfe-knopf kb-de-knopf ${gespeichertDe ? 'benutzt' : ''}" data-de-schalter title="Deutsche Übersetzung ein- oder ausblenden"><span class="flagge" aria-hidden="true"></span>Deutsch ${gespeichertDe ? 'an' : 'aus'}</button>`;
        }
        function deSchalterBinden(wurzel) {
            const knopf = wurzel.querySelector('[data-de-schalter]');
            if (!knopf) return;
            knopf.addEventListener('click', () => {
                gespeichertDe = !gespeichertDe;
                stand.de_an = gespeichertDe;
                speichern();
                ctx.tafel.classList.toggle('kb-ohne-de', !gespeichertDe);
                knopf.classList.toggle('benutzt', gespeichertDe);
                knopf.lastChild.textContent = `Deutsch ${gespeichertDe ? 'an' : 'aus'}`;
            });
            ctx.tafel.classList.toggle('kb-ohne-de', !gespeichertDe);
        }
        function sterneVon(id) { return (stand.gerichte[id] || {}).sterne || 0; }
        function leiste(g, aktiv, bis, anklickbar, frei = bis) {
            return `<ol class="kb-leiste" aria-label="Schritte">${g.schritte.map((s, i) =>
                `<li><button type="button" data-schritt="${i}" class="${i === aktiv ? 'jetzt' : i < bis ? 'fertig' : ''}" ${anklickbar && i <= frei ? '' : 'disabled'} aria-label="Schritt ${i + 1}">${i + 1}</button></li>`).join('')}</ol>`;
        }
        function schrittInfo(s) { return s.info ? `<div class="kb-info"><b>Gut zu wissen</b><span>${G.esc(s.info)}</span></div>` : ''; }

        function aufraeumenAnsicht() {
            tok++;
            Stimmen.stop();
            ctx.entmarkiere('tipp'); ctx.entmarkiere('falsch'); ctx.entmarkiere('richtig');
            ctx.beiKlick = null;
            if (buehne) buehne.className = 'kb-buehne aus';
            window.scrollTo(0, 0);
        }

        // ============================================================ 1. Speisekarte
        function zeigeKarte(erstes) {
            aufraeumenAnsicht();
            raum('gericht', null); raum('kochen', null); raum('zeig', null);
            ctx.stufeMarkieren && ctx.stufeMarkieren('kochen');
            const karten = gerichte.map(g => {
                const n = sterneVon(g.id);
                return `<button class="kb-gericht" data-id="${G.esc(g.id)}">
                  <span class="kb-g-bild">${bild(g.id)}</span>
                  <span class="kb-g-ru ru">${G.esc(g.ru)}</span>
                  <span class="kb-g-de">${G.esc(g.de)}</span>
                  <span class="kb-g-meta"><span class="kb-dauer">${minText(g.minuten)}</span>
                    <span class="kb-schwer s${g.schwer}" title="${schwerText[g.schwer] || ''}" aria-label="${schwerText[g.schwer] || ''}"><i></i><i></i><i></i></span></span>
                  <span class="kb-g-sterne" aria-label="${n} von 3 Sternen">${[0, 1, 2].map(i => `<b class="${i < n ? 'an' : ''}">★</b>`).join('')}</span>
                </button>`;
            }).join('');
            ctx.tafel.innerHTML = `
              <header class="tafel-kopf kb-kopf">
                <h2>Mit Wera kochen</h2>
                <p>Such dir ein Gericht aus der Speisekarte aus – Wera kocht, du schaust zu oder hilfst mit.</p>
              </header>
              <div class="kb-karte">
                <div class="kb-karte-kopf"><span class="kb-orn"></span><span class="ru kb-menu">Меню́</span><span class="kb-orn"></span></div>
                <div class="wo-frage kb-frage-zeile"><button class="hoer-knopf klein" id="kb-hoeren" title="Nochmal hören">🔊</button>
                  <div><div class="fp-frage ru" id="kb-karte-frage"></div></div></div>
                <div class="gram-box" id="kb-karte-gram" hidden></div>
                <div class="kb-gerichte">${karten}</div>
              </div>`;
            const frage = 'Что мы гото́вим сего́дня?';
            G.satz(q('#kb-karte-frage'), frage, { box: q('#kb-karte-gram'), stimme: STIMME, de: 'Was kochen wir heute?' });
            q('#kb-hoeren').addEventListener('click', () => sage('Приве́т! Я Ве́ра. ' + frage));
            ctx.tafel.querySelectorAll('.kb-gericht').forEach(b => b.addEventListener('click', () => zeigeGericht(dish(b.dataset.id))));
            if (erstes) sage('Приве́т! Я Ве́ра. ' + frage);
        }

        // ============================================================ 2. Gericht: Zutaten und Geräte
        function zeigeGericht(g) {
            aufraeumenAnsicht();
            raum('gericht', { id: g.id });
            const zut = (g.zutaten || []).map(z => ({ id: z.id, menge: z.menge, menge_de: z.menge_de, w: wort(z.id) }));
            const kartenZutat = zut.map(z => `<div class="kb-zutat" data-id="${G.esc(z.id)}">
                <button class="kb-z-knopf" title="Anhören und im Raum zeigen"><span class="kb-z-bild">${bild(z.id)}</span>
                <span class="kb-z-ru ru">${G.esc(z.w.ru)}</span><span class="kb-z-de">${G.esc(z.w.de)}</span></button>
                <span class="kb-z-menge"><b class="ru">${G.esc(z.menge)}</b><i>${G.esc(z.menge_de)}</i></span></div>`).join('');
            const weitere = (g.weitere || []).map(w => `<div class="kb-zutat weitere"><button class="kb-z-knopf" data-sprich="${G.esc(w.ru)}"><span class="kb-z-bild">${bild(w.bild)}</span>
                <span class="kb-z-ru ru">${G.esc(w.ru)}</span><span class="kb-z-de">${G.esc(w.de)}</span></button>
                <span class="kb-z-menge"><b class="ru">${G.esc(w.menge)}</b><i>${G.esc(w.menge_de)}</i></span></div>`).join('');
            const geraete = (g.geraete || []).map(id => `<button class="kb-geraet-chip" data-id="${G.esc(id)}" title="${G.esc(wort(id).de)}">${bild(id)}<span class="ru">${G.esc(wort(id).ru)}</span></button>`).join('');
            const n = sterneVon(g.id);
            ctx.tafel.innerHTML = `
              <header class="tafel-kopf kb-kopf">
                <h2><span class="ru">${G.esc(g.ru)}</span></h2>
                <p>${G.esc(g.de)}</p>
              </header>
              <div class="kb-gkopf">
                <span class="kb-g-bild gross">${bild(g.id)}</span>
                <div class="kb-chips">
                  <span class="kb-chip">${minText(g.minuten)}</span><span class="kb-chip">${g.personen} Portionen</span>
                  <span class="kb-chip schwer-${g.schwer}">${schwerText[g.schwer]}</span>
                  ${n ? `<span class="kb-chip sterne">${[0, 1, 2].map(i => `<b class="${i < n ? 'an' : ''}">★</b>`).join('')}</span>` : ''}
                </div>
              </div>
              <div class="wo-frage kb-frage-zeile"><button class="hoer-knopf klein" id="kb-hoeren" title="Nochmal hören">🔊</button>
                <div><div class="fp-frage ru" id="kb-satz"></div></div></div>
              <div class="gram-box" id="kb-gram" hidden></div>
              <h3 class="kb-ueber">Zutaten <small class="ru">проду́кты</small></h3>
              <div class="kb-zutaten">${kartenZutat}${weitere}</div>
              <h3 class="kb-ueber">Geräte <small class="ru">посу́да</small></h3>
              <div class="kb-geraete">${geraete}</div>
              <div class="kb-modus">
                <button class="knopf-haupt" id="kb-zu"><span class="kb-m-text"><b>Zuschauen</b><small>Wera kocht und erklärt jeden Schritt</small></span><span>→</span></button>
                <button class="knopf-haupt kb-mit" id="kb-mit"><span class="kb-m-text"><b>Mitkochen</b><small>Vor jedem Schritt eine Aufgabe</small></span><span>→</span></button>
              </div>
              <div class="knopf-reihe"><button class="knopf-zweit" id="kb-zurueck">← Speisekarte</button></div>`;
            G.satz(q('#kb-satz'), g.satz, { box: q('#kb-gram'), stimme: STIMME, de: g.satz_de });
            q('#kb-hoeren').addEventListener('click', () => sage(g.satz));
            ctx.tafel.querySelectorAll('.kb-zutat:not(.weitere) .kb-z-knopf').forEach(b => b.addEventListener('click', () => {
                const id = b.closest('.kb-zutat').dataset.id;
                ctx.tafel.querySelectorAll('.kb-zutat.offen').forEach(e => e.classList.remove('offen'));
                b.closest('.kb-zutat').classList.add('offen');
                raum('zeig', { id });
                sage(wort(id).ru);
            }));
            ctx.tafel.querySelectorAll('.kb-zutat.weitere .kb-z-knopf').forEach(b => b.addEventListener('click', () => sage(b.dataset.sprich)));
            ctx.tafel.querySelectorAll('.kb-geraet-chip').forEach(b => b.addEventListener('click', () => { raum('zeig', { id: b.dataset.id }); sage(wort(b.dataset.id).ru); }));
            q('#kb-zu').addEventListener('click', () => zuschauen(g));
            q('#kb-mit').addEventListener('click', () => mitkochen(g));
            q('#kb-zurueck').addEventListener('click', () => zeigeKarte());
            sage(g.satz);
        }

        // ============================================================ 3. Zuschauen
        function zuschauen(g, ab = 0) {
            aufraeumenAnsicht();
            raum('zeig', null);
            raum('gericht', { id: g.id });
            let idx = ab, weiterGeht = null;
            const n = g.schritte.length;
            ctx.tafel.innerHTML = `
              <header class="tafel-kopf kb-kopf"><h2><span class="ru">${G.esc(g.ru)}</span></h2><p>Zuschauen – Wera kocht Schritt für Schritt.</p></header>
              <div class="kb-leiste-box" id="kb-leiste"></div>
              <div class="kb-schritt" id="kb-schritt"></div>
              ${weckerHtml}
              <div class="kb-steuer">
                <button class="kb-st-knopf" id="kb-zur" title="Voriger Schritt" aria-label="Voriger Schritt">⏮</button>
                <button class="kb-st-knopf gross kb-weiter-pille" id="kb-pause" disabled>Wera kocht …</button>
                <button class="kb-st-knopf" id="kb-vor" title="Nächster Schritt" aria-label="Nächster Schritt">⏭</button>
                <button class="kb-st-knopf" id="kb-nochmal" title="Diesen Schritt wiederholen" aria-label="Wiederholen">↻</button>
                ${deSchalter()}
              </div>
              <div class="balken"><div id="balken-fuellung"></div></div>
              <div class="knopf-reihe"><button class="knopf-zweit" id="kb-zurueck">← Zutaten</button><button class="knopf-zweit" id="kb-mitstatt">Lieber mitkochen</button></div>`;
            deSchalterBinden(ctx.tafel);
            const gueltigFuer = (t) => () => laufend && t === tok;
            const fertigAnzeige = () => { q('#balken-fuellung').style.width = (idx / n * 100) + '%'; };

            function zeigeSchritt() {
                const s = g.schritte[idx];
                q('#kb-leiste').innerHTML = leiste(g, idx, idx, true, n);
                q('#kb-leiste').querySelectorAll('button').forEach(b => b.addEventListener('click', () => springe(+b.dataset.schritt)));
                q('#kb-schritt').innerHTML = `
                  <div class="kb-s-kopf"><span class="kb-s-nr">Schritt ${idx + 1} <i>von ${n}</i></span><span class="kb-s-tat">${G.esc(FRAGEN_TAT(s.aktion.tat))}</span></div>
                  <div class="wo-frage kb-frage-zeile"><button class="hoer-knopf klein" id="kb-hoeren" title="Nochmal hören">🔊</button>
                    <div><div class="fp-frage ru kb-gross" id="kb-s-ru"></div></div></div>
                  <div class="gram-box" id="kb-s-gram" hidden></div>
                  <p class="kb-s-de" id="kb-s-de">${G.esc(s.de)}</p>
                  ${schrittInfo(s)}`;
                G.satz(q('#kb-s-ru'), s.ru, { box: q('#kb-s-gram'), stimme: STIMME, de: s.de });
                q('#kb-hoeren').addEventListener('click', () => sage(s.ru));
                q('#wecker').hidden = true;
                fertigAnzeige();
            }
            // Nach jedem Satz hält Wera an (Wunsch des Nutzers, 19.12.2026) – weiter geht es erst mit dem Knopf
            function pause(text) {
                const k = q('#kb-pause');
                k.disabled = false; k.textContent = text + ' ▶'; k.classList.add('pausiert');
                k.focus({ preventScroll: true });
                return new Promise(fertig => {
                    weiterGeht = () => {
                        weiterGeht = null;
                        k.disabled = true; k.textContent = 'Wera kocht …'; k.classList.remove('pausiert');
                        fertig();
                    };
                });
            }
            async function spiele(i) {
                const t = ++tok, gueltig = gueltigFuer(t);
                Stimmen.stop();
                if (weiterGeht) weiterGeht();                          // alte Pause auflösen (ist nicht mehr gültig)
                idx = Math.max(0, Math.min(n - 1, i));
                zeigeSchritt();
                const s = g.schritte[idx];
                const nxt = g.schritte[idx + 1];
                if (nxt && Stimmen.vorabladen) { try { Stimmen.vorabladen(sprichText(nxt.ru)); } catch (e) { /* nichts */ } }
                await vorfuehren(s, gueltig, () => pause('Weiter'));
                if (!gueltig()) return;
                await pause(idx + 1 < n ? 'Weiter' : 'Servieren');
                if (!gueltig()) return;
                Stimmen.stop();
                if (idx + 1 < n) spiele(idx + 1);
                else ende();
            }
            function springe(i) { spiele(i); }
            function ende() {
                q('#balken-fuellung').style.width = '100%';
                const alt = stand.gerichte[g.id] || {};
                stand.gerichte[g.id] = { ...alt, zuschauen: true, sterne: Math.max(alt.sterne || 0, 1) };
                speichern();
                zeigeServieren(g, { art: 'zu' });
            }
            q('#kb-pause').addEventListener('click', () => { if (weiterGeht) weiterGeht(); });
            q('#kb-vor').addEventListener('click', () => { if (idx + 1 < n) spiele(idx + 1); else { tok++; ende(); } });
            q('#kb-zur').addEventListener('click', () => spiele(idx - 1));
            q('#kb-nochmal').addEventListener('click', () => spiele(idx));
            q('#kb-zurueck').addEventListener('click', () => zeigeGericht(g));
            q('#kb-mitstatt').addEventListener('click', () => mitkochen(g));
            spiele(ab);
        }
        function FRAGEN_TAT(tat) {
            return ({ zeig: 'Zeigen', waschen: 'Waschen', schaelen: 'Schälen', schneiden: 'Schneiden', reiben: 'Reiben', giessen: 'Gießen', geben: 'Dazugeben',
                ruehren: 'Rühren', kochen: 'Kochen', braten: 'Braten', backen: 'Backen', abschmecken: 'Abschmecken', kneten: 'Kneten', schlagen: 'Schlagen',
                salzen: 'Salzen', ziehen_lassen: 'Ruhen lassen', kuehlen: 'Kühlen', formen: 'Formen', servieren: 'Servieren' })[tat] || '';
        }

        // ============================================================ 4. Mitkochen
        function mitkochen(g) {
            aufraeumenAnsicht();
            raum('zeig', null);
            raum('gericht', { id: g.id });
            const n = g.schritte.length;
            let idx = 0, richtig = 0, fehler, hilfe, tipps, gesperrt, offen;
            ctx.tafel.innerHTML = `
              <header class="tafel-kopf kb-kopf"><h2><span class="ru">${G.esc(g.ru)}</span></h2><p>Mitkochen – erst die Aufgabe, dann kocht Wera den Schritt vor.</p></header>
              <div class="kb-leiste-box" id="kb-leiste"></div>
              <div id="kb-aufgabe"></div>
              ${weckerHtml}
              <div class="balken"><div id="balken-fuellung"></div></div>
              <div class="knopf-reihe"><button class="knopf-zweit" id="kb-zurueck">← Zutaten</button>${deSchalter()}</div>`;
            deSchalterBinden(ctx.tafel);
            q('#kb-zurueck').addEventListener('click', () => zeigeGericht(g));

            function ausserdem(f) { return f.raum && (imRaum() || imBild(f.richtig.id)); }

            function aufgabe() {
                const t = ++tok, gueltig = () => laufend && t === tok;
                Stimmen.stop();
                ctx.entmarkiere('tipp'); ctx.entmarkiere('falsch'); ctx.entmarkiere('richtig');
                ctx.beiKlick = null;
                buehneZeige(false);
                q('#wecker').hidden = true;
                const s = g.schritte[idx], f = s.frage;
                fehler = 0; hilfe = false; tipps = 0; gesperrt = false;
                q('#kb-leiste').innerHTML = leiste(g, idx, idx, false);
                q('#balken-fuellung').style.width = (idx / n * 100) + '%';
                if (!f) { vorfuehrenMitWeiter(s, t); return; }
                const bildArt = f.art === 'zutat' || f.art === 'geraet';
                const imRaumSuchen = bildArt && ausserdem(f);
                const luecke = /_{2,}/.test(f.text);
                const grund = (f.text.match(/\s*\[([^\]]+)\]\s*$/) || [])[1];
                const text = f.text.replace(/\s*\[[^\]]*\]\s*$/, '');
                offen = { f, s, imRaumSuchen, text };
                const alleOpt = G.mischen([f.richtig].concat(f.falsch));
                const zeigeDe = f.art === 'verb' || f.art === 'fall';
                q('#kb-aufgabe').innerHTML = `
                  <div class="kb-frage-karte kb-art-${f.art}">
                    <div class="kb-f-kopf"><span class="kb-f-art">${FRAGEN[f.art].label}</span><span class="kb-f-de">${FRAGEN[f.art].de}</span><span class="kb-f-nr">${idx + 1}/${n}</span></div>
                    <div class="wo-frage kb-frage-zeile"><button class="hoer-knopf klein" id="kb-hoeren" title="Nochmal hören">🔊</button>
                      <div><div class="fp-frage ru kb-gross" id="kb-f-ru">${luecke ? '<span class="kb-t1"></span><span class="kb-luecke" id="kb-luecke"></span><span class="kb-t2"></span>' : ''}</div>
                      ${grund ? `<div class="kb-grund">Grundform: <b class="ru">${G.esc(grund)}</b></div>` : ''}</div></div>
                    <div class="gram-box" id="kb-f-gram" hidden></div>
                    ${zeigeDe ? `<p class="kb-f-satzde">${G.esc(f.de)}</p>` : ''}
                    <div class="hilfe-zeile">
                      <button class="hilfe-knopf" id="kb-uebersetzen" title="Auf Deutsch (zählt als Hilfe)"><span class="flagge" aria-hidden="true"></span>Übersetzung</button>
                      <button class="hilfe-knopf" id="kb-tipp" title="Ein Tipp (zählt als Hilfe)">💡 Tipp</button>
                      ${imRaumSuchen ? '<button class="hilfe-knopf" id="kb-hinfuehren" title="Hingehen und zeigen (zählt als Hilfe)">🧭 Hinführen</button>' : ''}
                    </div>
                    <div class="uebersetzung" id="kb-uebersetzung"></div>
                    <div class="hinweis-karte auftrag-tipp" id="kb-hinweis" hidden></div>
                    ${imRaumSuchen ? '<p class="kb-raum-hinweis">Tippe im Raum auf das, was Wera braucht.</p>'
                        : `<div class="kb-optionen ${bildArt ? 'bilder' : f.art === 'zeit' ? 'zahlen' : ''}" id="kb-optionen"></div>`}
                  </div>
                  <div class="rueckmeldung" id="kb-rueck"></div>
                  <div id="kb-danach"></div>`;
                if (luecke) {
                    const [a, b] = text.split(/_{2,}/);
                    const quelle = (el, txt) => { el.textContent = txt; };
                    quelle(q('.kb-t1'), a); quelle(q('.kb-t2'), b);
                    q('#kb-luecke').textContent = '\u00a0\u00a0\u00a0\u00a0\u00a0\u00a0';
                    q('#kb-f-ru').dataset.voll = '';
                    // die Teile sind antippbar wie jeder Satz
                    [q('.kb-t1'), q('.kb-t2')].forEach(el => { const tx = el.textContent; if (tx.trim()) G.satz(el, tx, { box: q('#kb-f-gram'), stimme: STIMME, de: f.de }); });
                } else {
                    G.satz(q('#kb-f-ru'), text, { box: q('#kb-f-gram'), stimme: STIMME, de: f.de });
                }
                q('#kb-hoeren').addEventListener('click', () => { const k = q('#kb-hoeren'); k.classList.add('spricht'); sage(text.replace(/_{2,}/g, '…')).then(() => k.classList.remove('spricht')); });
                q('#kb-uebersetzen').addEventListener('click', () => {
                    if (gesperrt) return;
                    hilfe = true;
                    q('#kb-uebersetzung').innerHTML = `„${G.esc(f.de)}“`;
                    q('#kb-uebersetzen').classList.add('benutzt');
                });
                q('#kb-tipp').addEventListener('click', tipp);
                const hf = q('#kb-hinfuehren');
                if (hf) hf.addEventListener('click', () => { if (gesperrt) return; hilfe = true; ctx.fuehreZu(hsVon(f.richtig.id)); hf.classList.add('benutzt'); });
                if (imRaumSuchen) {
                    ctx.beiKlick = (hsId) => {
                        if (gesperrt || !laufend) return;
                        const w = nachHs[hsId];
                        if (!w) { daneben({ id: null }, hsId); return; }
                        if (w.id === f.richtig.id) treffer(f.richtig, null, hsId); else daneben({ id: w.id }, hsId);
                    };
                } else {
                    alleOpt.forEach((o, i) => {
                        const b = document.createElement('button');
                        b.type = 'button';
                        b.className = 'antwort wo-option' + (bildArt ? ' kb-o-bild' : '');
                        b.style.animationDelay = (i * 0.06) + 's';
                        if (bildArt) {
                            const w = wort(o.id);
                            b.innerHTML = `${bild(o.id)}<span class="ru kb-o-name">${G.esc(w.ru)}</span>`;
                        } else b.innerHTML = `<span class="ru">${G.esc(o.ru)}</span>`;
                        b.addEventListener('click', () => { if (o === f.richtig) treffer(o, b); else daneben(o, null, b); });
                        b._o = o;
                        q('#kb-optionen').appendChild(b);
                    });
                }
                sage(text.replace(/_{2,}/g, '…'));
                if (imRaumSuchen) raum('koechin', { laune: 'denkt' });
            }

            function tipp() {
                if (gesperrt || !offen) return;
                const { f, s, imRaumSuchen } = offen;
                hilfe = true; tipps++;
                q('#kb-tipp').classList.add('benutzt');
                const h = q('#kb-hinweis');
                if (tipps === 1) {
                    h.textContent = '💡 ' + (f.art === 'verb' || f.art === 'fall' ? 'Lies den deutschen Satz noch einmal genau.' : 'So sagt Wera es auf Deutsch: „' + s.de + '“');
                } else if (imRaumSuchen) {
                    h.textContent = '💡 Der goldene Rahmen zeigt dir, wo es ist.';
                    ctx.markiere(hsVon(f.richtig.id), 'tipp');
                } else {
                    const weg = Array.from(ctx.tafel.querySelectorAll('.kb-optionen .antwort:not(.daneben):not(.weg)')).find(b => b._o !== f.richtig);
                    if (weg) { weg.classList.add('daneben', 'weg'); weg.disabled = true; }
                    h.textContent = '💡 Eine falsche Antwort ist weg.';
                }
                h.hidden = false;
                h.classList.remove('auf'); void h.offsetWidth; h.classList.add('auf');
            }

            function treffer(o, knopf, hsId) {
                if (gesperrt) return;
                gesperrt = true;
                const { f, s, text, imRaumSuchen } = offen;
                if (fehler === 0 && !hilfe) richtig++;
                ctx.entmarkiere('tipp');
                const bildArt = f.art === 'zutat' || f.art === 'geraet';
                ctx.tafel.querySelectorAll('.kb-optionen .antwort').forEach(b => { b.disabled = true; });
                if (knopf) knopf.classList.add('treffer');
                if (imRaumSuchen) ctx.markiere(hsId || hsVon(f.richtig.id), 'richtig');
                ctx.beiKlick = null;
                raum('koechin', { laune: 'froh' });
                const rm = q('#kb-rueck');
                rm.className = 'rueckmeldung gut';
                let was;
                if (bildArt) { const w = wort(o.id); was = `<strong class="ru">${G.esc(w.ru)}</strong> <span class="de">– ${G.esc(w.de)}</span>`; }
                else if (f.art === 'verb' || f.art === 'fall') {
                    const voll = text.replace(/_{2,}/, o.ru);
                    q('#kb-luecke').textContent = o.ru;
                    q('#kb-luecke').classList.add('gefuellt');
                    was = `<strong class="ru kb-voll"></strong> <span class="de">– ${G.esc(f.de)}</span>`;
                    rm.innerHTML = `✓ <span class="auftrag-wo">${was}</span><div class="gram-box" hidden></div>`;
                    G.satz(rm.querySelector('.kb-voll'), voll, { box: rm.querySelector('.gram-box'), stimme: STIMME, de: f.de });
                    was = null;
                } else was = `<strong class="ru">${G.esc(o.ru)}</strong> <span class="de">– ${G.esc(o.de)}</span>`;
                if (was) rm.innerHTML = `✓ <span class="auftrag-wo">${was}</span>`;
                vorfuehrenMitWeiter(s, tok);
            }

            function daneben(o, hsId, knopf) {
                if (gesperrt) return;
                fehler++;
                const { f } = offen;
                const rm = q('#kb-rueck');
                rm.className = 'rueckmeldung schlecht';
                if (knopf) { knopf.classList.add('daneben'); knopf.disabled = true; }
                if (hsId) ctx.markiere(hsId, 'falsch', 900);
                const bildArt = f.art === 'zutat' || f.art === 'geraet';
                if (bildArt) {
                    const w = o.id ? wort(o.id) : null;
                    const hinw = o.hinweis || (f.falsch.find(x => x.id === o.id) || {}).hinweis
                        || `Hör noch einmal genau hin. Gesucht ist: „${f.de}“`;
                    rm.innerHTML = w
                        ? G.hinweisHtml(hinw, w.ru, w.de)
                        : `<div class="hk-text">Das ist nicht das Gesuchte. Hör noch einmal genau hin: „${G.esc(f.de)}“</div>`;
                    if (w) sage(w.ru);
                } else {
                    rm.innerHTML = G.hinweisHtml(o.hinweis, o.ru, o.de);
                }
                if (fehler >= 3 && !knopf && offen.imRaumSuchen) { hilfe = true; ctx.markiere(hsVon(f.richtig.id), 'tipp'); }
            }

            // Nach der Lösung führt Wera den Schritt vor, danach „Weiter“
            async function vorfuehrenMitWeiter(s, t) {
                const gueltig = () => laufend && t === tok;
                const dn = q('#kb-danach');
                dn.innerHTML = `<div class="kb-vorfuehren"><div class="kb-v-kopf">${VERA}<span>Wera kocht vor</span></div>
                    <div class="wo-frage kb-frage-zeile"><div><div class="fp-frage ru kb-gross" id="kb-v-ru"></div></div></div>
                    <div class="gram-box" id="kb-v-gram" hidden></div>
                    <p class="kb-s-de">${G.esc(s.de)}</p>${schrittInfo(s)}</div>
                    <div class="knopf-reihe kb-weiter"><button class="knopf-haupt" id="kb-weiter" disabled>${idx + 1 >= n ? 'Fertig – servieren' : 'Weiter'} <span>→</span></button></div>`;
                G.satz(q('#kb-v-ru'), s.ru, { box: q('#kb-v-gram'), stimme: STIMME, de: s.de });
                let weiterGeht = null;                                 // Pause vor dem Wecker
                q('#kb-weiter').addEventListener('click', () => { if (weiterGeht) weiterGeht(); else weiter(); });
                const pause = () => new Promise(fertig => {
                    const k = q('#kb-weiter');
                    if (!k) { fertig(); return; }
                    const alt = k.innerHTML;
                    k.innerHTML = 'Weiter <span>→</span>'; k.disabled = false; k.focus({ preventScroll: true });
                    weiterGeht = () => { weiterGeht = null; k.disabled = true; k.innerHTML = alt; fertig(); };
                });
                dn.scrollIntoView && dn.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
                await vorfuehren(s, gueltig, pause);
                if (!gueltig()) return;
                const w = q('#kb-weiter');
                if (w) { w.disabled = false; w.focus && w.focus({ preventScroll: true }); }
            }

            function weiter() {
                if (!laufend) return;
                idx++;
                if (idx >= n) { ende(); return; }
                aufgabe();
            }
            function ende() {
                const sterne = richtig >= n * 0.85 ? 3 : richtig >= n * 0.6 ? 2 : 1;
                const alt = stand.gerichte[g.id] || {};
                stand.gerichte[g.id] = { ...alt, sterne: Math.max(alt.sterne || 0, sterne), bestes: Math.max(alt.bestes || 0, richtig), zuschauen: alt.zuschauen };
                speichern();
                zeigeServieren(g, { art: 'mit', richtig, n, sterne });
            }
            aufgabe();
        }

        // ============================================================ 5. Servieren
        function zeigeServieren(g, erg) {
            aufraeumenAnsicht();
            raum('kochen', null);
            raum('servieren', { id: g.id });
            raum('koechin', { laune: 'froh' });
            buehneServiert(g.id);
            buehneZeige(true);
            const nr = g.naehr || {};
            const sterne = erg.art === 'mit' ? erg.sterne : 1;
            const portion = nr.portion_g ? Math.round(nr.kcal * nr.portion_g / 100 / 5) * 5 : null;
            const balken = (ru, de, wert) => `<div class="kb-nr-zeile" data-sprich="${G.esc(ru)}"><span class="kb-nr-name"><b class="ru">${ru}</b><i>${de}</i></span>
                <span class="kb-nr-bahn"><span style="width:${Math.min(100, Math.round(wert / 30 * 100))}%"></span></span><span class="kb-nr-wert">${wert}\u00a0g</span></div>`;
            const weiter = ctx.modul.stufen[ctx.modul.stufen.indexOf(ctx.stufe) + 1];
            const weiterTitel = weiter && ((ctx.modul.stufen_titel || {})[weiter] || (G.STUFEN_TITEL || {})[weiter] || weiter);
            const zutatenRez = (g.zutaten || []).map(z => `<li><span class="ru">${G.esc(wort(z.id).ru)}</span> <b class="ru">${G.esc(z.menge)}</b><i>${G.esc(z.menge_de)}</i></li>`).join('')
                + (g.weitere || []).map(w => `<li><span class="ru">${G.esc(w.ru)}</span> <b class="ru">${G.esc(w.menge)}</b><i>${G.esc(w.menge_de)}</i></li>`).join('');
            ctx.tafel.innerHTML = `
              <header class="tafel-kopf kb-kopf"><h2><span class="ru">Гото́во!</span></h2><p>${G.esc(g.de)} ist fertig.</p></header>
              <div class="kb-serviert">
                <span class="kb-g-bild riesig dampfend">${bild(g.id)}<i class="kb-dampf-s"></i><i class="kb-dampf-s"></i><i class="kb-dampf-s"></i></span>
                <div class="ergebnis kb-erg">
                  <div class="sterne">${G.sterne(sterne)}</div>
                  <p>${erg.art === 'mit' ? `<strong>${erg.richtig} von ${erg.n}</strong> Aufgaben auf Anhieb gelöst.` : 'Du hast Wera beim Kochen zugeschaut.'}</p>
                  ${erg.art === 'zu' ? '<p class="klein">Beim Mitkochen gibt es bis zu drei Sterne.</p>' : ''}
                </div>
              </div>
              <div class="kb-karte-weiss">
                <div class="wo-frage kb-frage-zeile"><button class="hoer-knopf klein" id="kb-hoeren" title="Nochmal hören">🔊</button>
                  <div><div class="fp-frage ru" id="kb-text"></div></div></div>
                <div class="gram-box" id="kb-text-gram" hidden></div>
                <p class="kb-s-de">${G.esc(g.text_de)}</p>
                <div class="kb-adj">${(g.adjektive || []).map(a => `<button class="kb-adj-chip" data-ru="${G.esc(a.ru)}"><b class="ru">${G.esc(a.ru)}</b><i>${G.esc(a.de)}</i></button>`).join('')}</div>
              </div>
              <h3 class="kb-ueber">Nährwerte <small class="ru">пита́тельность</small></h3>
              <div class="kb-naehr">
                <div class="kb-nr-kopf"><div><b class="kb-kcal">${nr.kcal}</b> <span class="ru">ккал</span><small>ungefähr, je ${G.esc(nr.bezug || '100 g')}</small></div>
                  ${portion ? `<div class="kb-portion">Eine Portion (ca. ${nr.portion_g}\u00a0g)<br><b>≈ ${portion} kcal</b></div>` : ''}</div>
                ${balken('белки́', 'Eiweiß', nr.eiweiss)}${balken('жиры́', 'Fett', nr.fett)}${balken('углево́ды', 'Kohlenhydrate', nr.kohlenhydrate)}
                <div class="kb-fakt"><span class="ru" id="kb-fakt"></span><i>${G.esc(nr.fakt_de || '')}</i></div>
                <div class="gram-box" id="kb-fakt-gram" hidden></div>
              </div>
              <div class="kb-kultur"><b>Gut zu wissen</b><p>${G.esc(g.herkunft || '')}</p></div>
              ${g.vegetarisch ? `<div class="kb-veg"><b>Vegetarisch?</b><p><span class="ru" id="kb-veg-ru"></span><i>${G.esc(g.vegetarisch.de)}</i></p><div class="gram-box" id="kb-veg-gram" hidden></div></div>` : ''}
              <button class="knopf-zweit kb-rez-knopf" id="kb-rezept-knopf">Rezeptkarte zum Nachlesen</button>
              <div class="kb-rezept" id="kb-rezept" hidden>
                <div class="kb-rez-kopf"><span class="ru">Реце́пт</span><b class="ru">${G.esc(g.ru)}</b></div>
                <p class="kb-rez-meta">${minText(g.minuten)} · ${g.personen} Portionen · ${schwerText[g.schwer]}</p>
                <h4>Zutaten</h4><ul class="kb-rez-zutaten">${zutatenRez}</ul>
                <h4>Zubereitung</h4><ol class="kb-rez-schritte">${g.schritte.map(s => `<li><span class="ru">${G.esc(s.ru)}</span><i>${G.esc(s.de)}</i></li>`).join('')}</ol>
              </div>
              <div class="knopf-reihe kb-ende">
                <button class="knopf-zweit" id="kb-andere">Anderes Gericht</button>
                <button class="knopf-zweit" id="kb-nochmal-g">↻ Nochmal</button>
              </div>
              ${weiter ? `<div class="knopf-reihe"><button class="knopf-haupt" id="kb-weiter-stufe">Weiter: ${G.esc(weiterTitel)} <span>→</span></button></div>` : ''}`;
            G.satz(q('#kb-text'), g.text, { box: q('#kb-text-gram'), stimme: STIMME, de: g.text_de });
            if (nr.fakt_ru) G.satz(q('#kb-fakt'), nr.fakt_ru, { box: q('#kb-fakt-gram'), stimme: STIMME, de: nr.fakt_de });
            if (g.vegetarisch) G.satz(q('#kb-veg-ru'), g.vegetarisch.ru, { box: q('#kb-veg-gram'), stimme: STIMME, de: g.vegetarisch.de.split(':').pop().trim() });
            q('#kb-hoeren').addEventListener('click', () => sage(g.text));
            ctx.tafel.querySelectorAll('.kb-adj-chip').forEach(b => b.addEventListener('click', () => sage(b.dataset.ru)));
            ctx.tafel.querySelectorAll('.kb-nr-zeile').forEach(z => z.addEventListener('click', () => sage(z.dataset.sprich)));
            q('#kb-rezept-knopf').addEventListener('click', () => {
                const r = q('#kb-rezept');
                r.hidden = !r.hidden;
                q('#kb-rezept-knopf').textContent = r.hidden ? 'Rezeptkarte zum Nachlesen' : 'Rezeptkarte schließen';
                if (!r.hidden) r.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
            });
            q('#kb-andere').addEventListener('click', () => zeigeKarte());
            q('#kb-nochmal-g').addEventListener('click', () => zeigeGericht(g));
            const ws = q('#kb-weiter-stufe');
            if (ws) ws.addEventListener('click', () => ctx.zuStufe(weiter));
            sage('Гото́во! Прия́тного аппети́та!');
        }

        buehneBauen();
        zeigeKarte(true);
        return () => {
            laufend = false; tok++;
            ctx.beiKlick = null;
            ctx.entmarkiere('tipp'); ctx.entmarkiere('falsch'); ctx.entmarkiere('richtig');
            raum('kochen', null); raum('zeig', null); raum('gericht', null);
            if (buehne) { buehne.remove(); buehne = null; }
            ctx.tafel.classList.remove('kb-ohne-de');
        };
    }

    G.bausteine.kochen = { klickbar: true, start };
})();
