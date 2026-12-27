// Baustein „Übungen“ (Stufe uprazhneniya, Zimmer des Wohnhauses): Grammatik und Wortschatz passend zum Zimmer, ohne Tastatur.
// inhalt.uebungen = [{ id, titel, zeichen, art, regel (HTML), runde?, aufgaben }]
//   art 'luecke': { text (Lücke = …), de, richtig { text, erkl }, falsch [{ text, de, hinweis }], blick? }   – richtig.de/satz ergeben sich
//   art 'bauen':  { ru, de, dazu? [falsche Wörter], auch? [andere richtige Reihenfolgen], erkl }                – Satz aus Wortkärtchen legen
//   art 'paare':  { paare: [[russisch, deutsch], …] (4–6), titel? }                                              – Paare finden
// Rückmeldung: Übersetzung zuerst, dann der ganze Satz (antippbar), dann der Grund.

(function () {
    const flach = (s) => s.toLowerCase().replace(/\u0301/g, '').replace(/ё/g, 'е').replace(/[^а-я -]/g, ' ').replace(/ - /g, ' ').split(/\s+/).filter(Boolean).join(' ');
    Gorod.bausteine.uprazhneniya = {
        start(ctx) {
            const G = Gorod, alle = ctx.inhalt.uebungen || [], q = (s) => ctx.tafel.querySelector(s), stand = ctx.stand.uebungen = ctx.stand.uebungen || {};
            const worte = new Set((ctx.inhalt.woerter || []).map(w => w.id));
            let U = null, deck = [], i = 0, gut = 0, hilfe = false, laufend = true;

            function auswahl() {
                stoppe(); Stimmen.stop(); ctx.entmarkiere('tipp');
                ctx.tafel.innerHTML = `<header class="tafel-kopf"><h2>Übungen</h2><p>Passend zu diesem Zimmer. Alles zum Antippen.</p></header><div class="ge-karten">${alle.map((x, n) => `${x.gruppe && x.gruppe !== (alle[n - 1] || {}).gruppe ? `<h3 class="ge-gruppe">${G.esc(x.gruppe)}</h3>` : ''}<button class="ge-karte" data-n="${n}" style="animation-delay:${n * 0.07}s">
                    <span class="ge-zeichen" aria-hidden="true">${x.zeichen}</span><span class="ge-text"><span class="ge-titel-de">${G.esc(x.titel)}</span><span class="ge-thema">${{ luecke: 'Lücken füllen', bauen: 'Sätze bauen', paare: 'Paare finden', versuch: 'Selbst ausprobieren' }[x.art]}</span></span><span class="ge-sterne">${stand[x.id] ? '★'.repeat(stand[x.id]) : ''}</span></button>`).join('')}</div>`;
                ctx.tafel.querySelectorAll('.ge-karte').forEach(b => b.addEventListener('click', () => beginne(alle[+b.dataset.n])));
            }
            let halt = null;                                       // laufender Mitmach-Versuch (versuch.js)
            const stoppe = () => { if (halt) { halt.aus(); halt = null; } };
            function beginne(u) {
                stoppe();
                U = u; deck = G.mischen(u.aufgaben).slice(0, u.runde || 8); i = 0; gut = 0;
                if (stand[u.id]) return aufgabe();
                aufbau(`<div class="wege-merk ks-merk">${u.regel}<div class="knopf-reihe"><button class="knopf-haupt" id="los">Los geht’s <span>→</span></button></div></div>`);
                q('#los').addEventListener('click', aufgabe);
            }
            function aufbau(innen) {
                ctx.tafel.innerHTML = `<header class="tafel-kopf ge-kopf"><button class="knopf-zweit klein" id="ub-alle">← Alle Übungen</button><h2>${G.esc(U.titel)}</h2></header>
                  <div class="hilfe-zeile"><button class="hilfe-knopf" id="ub-regel" title="Die Regel (zählt nicht als Hilfe)">📋 Regel</button></div><div class="wege-merk ks-merk" id="ub-karte" hidden>${U.regel}</div>
                  <div class="balken"><div id="balken-fuellung" style="width:${deck.length ? i / deck.length * 100 : 0}%"></div></div>${innen}<div class="rueckmeldung" id="rueckmeldung"></div>`;
                q('#ub-alle').addEventListener('click', auswahl);
                if (q('#los')) q('.hilfe-zeile').hidden = true;
                q('#ub-regel').addEventListener('click', () => { q('#ub-karte').hidden = !q('#ub-karte').hidden; });
            }
            function geloest(ru, de, erkl) {
                const rm = q('#rueckmeldung'); rm.className = 'rueckmeldung gut';
                rm.innerHTML = `<div class="ge-richtig"><b>${G.esc(de)}</b></div><div class="ub-loesung"><span class="ru"></span></div><div class="hk-text">${G.esc(erkl || '')}</div><div class="knopf-reihe"><button class="knopf-haupt" id="weiter">${i + 1 >= deck.length ? 'Ergebnis' : 'Weiter'} <span>→</span></button></div>`;
                rm.querySelector('.ub-loesung').prepend(G.hoerKnopf(ru, 'erzaehler'));
                G.satz(rm.querySelector('.ub-loesung .ru'), ru, { box: G.gramBox(rm), de });
                ctx.sage(ru); if (!hilfe) gut++;
                q('#weiter').addEventListener('click', () => { i++; aufgabe(); });
                rm.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
            }
            function schlecht(text, ru, de) { hilfe = true; const rm = q('#rueckmeldung'); rm.className = 'rueckmeldung schlecht'; rm.innerHTML = G.hinweisHtml(text, ru, de); }
            function aufgabe() {
                if (!laufend) return;
                ctx.entmarkiere('tipp');
                if (i >= deck.length) return ende();
                hilfe = false; ({ luecke, bauen, paare, versuch })[U.art](deck[i]);
                const b = deck[i].blick; if (b) ctx.fuehreZu(worte.has(b) ? 'hs-' + b : b);
            }
            const deutschZeile = (de) => `<div class="uebersetzung ge-ueb">${G.esc(de)}</div>`;

            function luecke(a) {
                aufbau(`<div class="fp-frage ub-satz" id="frage"></div>${deutschZeile(a.de)}<div class="wo-optionen" id="optionen"></div>`);
                const [vor, nach] = a.text.split('…'), el = q('#frage');
                const s1 = document.createElement('span'), l = document.createElement('span'), s2 = document.createElement('span'), box = document.createElement('div'); box.className = 'gram-box'; box.hidden = true; l.className = 'luecke'; l.textContent = '?';
                el.append(s1, l, s2); el.after(box);
                if (vor.trim()) G.satz(s1, vor, { box, de: a.de }); else s1.textContent = vor;
                if (nach && /[а-я]/i.test(nach)) G.satz(s2, nach, { box, de: a.de }); else s2.textContent = nach || '';
                G.mischen([{ ...a.richtig, ok: true }, ...a.falsch]).forEach((o, k) => {
                    const b = document.createElement('button'); b.className = 'antwort wo-option'; b.style.animationDelay = (k * 0.05) + 's'; b.innerHTML = `<span class="ru">${G.esc(o.text)}</span>`;
                    b.addEventListener('click', () => {
                        if (!o.ok) { b.disabled = true; b.classList.add('daneben'); schlecht(o.hinweis, o.text, o.de); ctx.sage(o.text); return; }
                        ctx.tafel.querySelectorAll('.wo-option').forEach(x => { x.disabled = true; }); b.classList.add('treffer'); l.textContent = o.text; l.classList.add('gefuellt');
                        geloest(a.text.replace('…', o.text), a.de, o.erkl);
                    });
                    q('#optionen').appendChild(b);
                });
            }

            function bauen(a) {
                const teile = a.ru.replace(/[.!?…,:«»]/g, ' ').replace(/ [–—] /g, ' ').split(/\s+/).filter(Boolean), gelegt = [];
                const richtig = [a.ru, ...(a.auch || [])].map(flach);
                aufbau(`${deutschZeile(a.de)}<div class="ub-zeile" id="zeile" aria-label="Dein Satz"></div><div class="ub-vorrat" id="vorrat"></div><div class="knopf-reihe"><button class="knopf-zweit klein" id="ub-hilfe">💡 Nächstes Wort</button></div>`);
                const klein = (w, k) => (k === 0 && !/^[А-ЯЁ].*[А-ЯЁ]/.test(w) && !(a.namen || []).includes(w) ? w.charAt(0).toLowerCase() + w.slice(1) : w);
                const karten = G.mischen([...teile.map(klein), ...(a.dazu || [])]).map(w => { const b = document.createElement('button'); b.className = 'ub-wort ru'; b.textContent = w; return b; });
                const pruefe = () => {
                    if (gelegt.length < teile.length) return;
                    const satz = flach(gelegt.map(b => b.textContent).join(' '));
                    if (richtig.includes(satz)) { karten.forEach(b => { b.disabled = true; }); q('#zeile').classList.add('gut'); q('#ub-hilfe').hidden = true; geloest(a.ru, a.de, a.erkl); } else {
                        let n = 0; const soll = flach(a.ru).split(' '), ist = satz.split(' '); while (soll[n] === ist[n]) n++;
                        const fremd = gelegt.find(b => (a.dazu || []).includes(b.textContent));
                        schlecht(fremd ? `„${fremd.textContent}“ passt nicht in diesen Satz. ${a.erkl || ''}` : `Bis zum ${n + 1}. Wort noch nicht ganz: Tippe Wörter in deinem Satz an, um sie zurückzulegen.`, gelegt.map(b => b.textContent).join(' '), '');
                    }
                };
                const leg = (b) => { gelegt.push(b); q('#zeile').appendChild(b); ctx.sage(b.textContent); pruefe(); };
                karten.forEach(b => { q('#vorrat').appendChild(b); b.addEventListener('click', () => { const n = gelegt.indexOf(b); if (n < 0) { if (gelegt.length < teile.length) leg(b); } else { gelegt.splice(n, 1); q('#vorrat').appendChild(b); q('#rueckmeldung').className = 'rueckmeldung'; q('#rueckmeldung').innerHTML = ''; } }); });
                q('#ub-hilfe').addEventListener('click', () => {
                    hilfe = true; const soll = teile.map(klein); let n = 0; while (n < gelegt.length && flach(gelegt[n].textContent) === flach(soll[n])) n++;
                    gelegt.splice(n).forEach(b => q('#vorrat').appendChild(b));
                    const b = karten.find(x => !gelegt.includes(x) && flach(x.textContent) === flach(soll[n] || '')); if (b) leg(b);
                });
            }

            function paare(a) {
                let wahl = null, offen = a.paare.length;
                aufbau(`<p class="klein">${G.esc(a.titel || 'Was gehört zusammen?')}</p><div class="ub-paare"><div id="links"></div><div id="rechts"></div></div>`);
                const karte = (text, n, wo) => { const b = document.createElement('button'); b.className = 'antwort ub-paar' + (wo === '#links' ? ' ru' : ''); b.textContent = text; b.dataset.n = n; b.dataset.wo = wo; b.addEventListener('click', () => tippe(b)); q(wo).appendChild(b); };
                G.mischen(a.paare.map((p, n) => [p[0], n])).forEach(([t, n]) => karte(t, n, '#links')); G.mischen(a.paare.map((p, n) => [p[1], n])).forEach(([t, n]) => karte(t, n, '#rechts'));
                function tippe(b) {
                    if (b.dataset.wo === '#links') ctx.sage(b.textContent);
                    if (!wahl || wahl.dataset.wo === b.dataset.wo) { if (wahl) wahl.classList.remove('gewaehlt'); wahl = b; b.classList.add('gewaehlt'); return; }
                    const w = wahl; wahl = null; w.classList.remove('gewaehlt');
                    if (w.dataset.n === b.dataset.n) {
                        [w, b].forEach(x => { x.disabled = true; x.classList.add('treffer'); });
                        if (--offen === 0) { const rm = q('#rueckmeldung'); rm.className = 'rueckmeldung gut'; if (!hilfe) gut++; rm.innerHTML = `<div class="knopf-reihe"><button class="knopf-haupt" id="weiter">${i + 1 >= deck.length ? 'Ergebnis' : 'Weiter'} <span>→</span></button></div>`; q('#weiter').addEventListener('click', () => { i++; aufgabe(); }); } else { q('#rueckmeldung').className = 'rueckmeldung'; q('#rueckmeldung').innerHTML = ''; }
                    } else { [w, b].forEach(x => { x.classList.add('daneben'); setTimeout(() => x.classList.remove('daneben'), 600); }); const l = w.dataset.wo === '#links' ? w : b, p = a.paare[+l.dataset.n]; schlecht('Das passt nicht zusammen.', p[0], p[1]); }
                }
            }

            // Mitmach-Versuch: keine Wertung, nichts wird gespeichert
            function versuch(a) {
                stoppe();
                aufbau('<div id="vs-box"></div>');
                q('.balken').hidden = true;
                const box = q('#vs-box'), raum = (name, d) => { if (ctx.raum3d) try { ctx.raum3d.aktion(name, d); } catch (e) { /* Raum ohne Aktion */ } };
                halt = G.versuche[a.versuch](box, ctx, () => {
                    if (q('#ub-fertig')) return;
                    const d = document.createElement('div'); d.className = 'knopf-reihe';
                    d.innerHTML = '<button class="knopf-zweit" id="ub-nochmal">↻ Noch einmal</button><button class="knopf-haupt" id="ub-fertig">Alle Übungen <span>→</span></button>';
                    box.after(d);
                    q('#ub-nochmal').addEventListener('click', () => beginne(U)); q('#ub-fertig').addEventListener('click', auswahl);
                }, raum);
            }

            function ende() {
                const n = deck.length, sterne = gut >= n * 0.85 ? 3 : gut >= n * 0.5 ? 2 : 1; stand[U.id] = Math.max(stand[U.id] || 0, sterne); ctx.speichern();
                const naechste = alle[alle.indexOf(U) + 1];
                aufbau(`<div class="ergebnis"><div class="sterne">${G.sterne(sterne)}</div><p><strong>${gut} von ${n}</strong> auf Anhieb richtig.</p><div class="knopf-reihe"><button class="knopf-zweit" id="ub-nochmal">↻ Noch eine Runde</button><button class="knopf-haupt" id="ub-next">${naechste ? G.esc(naechste.titel) : 'Alle Übungen'} <span>→</span></button></div></div>`);
                q('#ub-nochmal').addEventListener('click', () => beginne(U)); q('#ub-next').addEventListener('click', () => (naechste ? beginne(naechste) : auswahl()));
                ctx.sage(sterne === 3 ? 'Отли́чно!' : 'Хорошо́!');
            }
            auswahl();
            return () => { laufend = false; stoppe(); Stimmen.stop(); ctx.entmarkiere('tipp'); };
        }
    };
})();
