// Baustein „Geschichten“ (Stufe istoriya, Zimmer des Wohnhauses): kleine Geschichten, die IM 3D-Raum spielen.
// Satz für Satz: Figuren stehen, sitzen, wandern; der Blick geht zu dem Ding, um das es geht; wer spricht, bekommt eine Sprechblase,
// der Erzähler einen Untertitel im Bild. Danach drei Schritte: Fragen → Reihenfolge → fertig (Sterne).
// Regeln des Nutzers: Tipp auf einen Satz liest genau diesen und hält an · Übersetzung zuerst, dann jedes Stück des Satzes.
//
// inhalt.geschichten = [{ id, ru, de, zeichen, thema, szenen: [{ ru, de, wer?, blick?, figuren?, licht?, teile? }],
//   fragen: [{ ru, de, richtig: { ru, de }, falsch: [{ ru, de, hinweis }] }], ordnen: [Szenen-Nummern ab 1, in richtiger Folge] }]
// ort = Standplatz statt blick: Nummer aus inhalt.raum.orte oder { x, z, dreh, neig, zeige?: [x1, y1, z1, x2, y2, z2] } – für Großes (Kathedrale, Turm), vor dem man sonst nur Wand sieht
// gruppe (optional): Zwischenüberschrift in der Auswahl; Geschichten derselben Gruppe stehen beieinander (Psychologische Fakultät).
// wer = Figur aus inhalt.raum.figuren (ihre stimme und name dort) · blick = Wort-id oder Drumherum-id · figuren/licht gelten bis zur nächsten Angabe.

(function () {
    const STUFE = 'istoriya';
    // Kreml, Kathedrale: dieselbe Stufe heißt „Lektionen“ (modul.json, stufen_titel)
    Gorod.bausteine[STUFE] = {
        start(ctx) {
            const G = Gorod, alle = ctx.inhalt.geschichten || [], F = (ctx.inhalt.raum || {}).figuren || {};
            const worte = new Set((ctx.inhalt.woerter || []).map(w => w.id)), q = (s) => ctx.tafel.querySelector(s);
            const NAME = ((ctx.modul || {}).stufen_titel || {}).istoriya || 'Geschichten';
            const stand = ctx.stand.geschichten = ctx.stand.geschichten || {};
            let laufend = true, lauf = 0, g = null, i = 0, spielt = false, deutsch = ctx.stand.geschichte_deutsch !== false;

            const titel = document.createElement('div');       // Untertitel im Bild
            titel.className = 'ge-titel'; titel.hidden = true; ctx.buehne.appendChild(titel);
            const raum = (name, d) => { if (ctx.raum3d) try { return ctx.raum3d.aktion(name, d); } catch (e) { /* Raum ohne Aktion */ } return undefined; };
            const figurZu = (wort) => Object.keys(F).find(n => (F[n].wort || n) === wort);
            const stimmeVon = (s) => (s.wer && F[s.wer] ? F[s.wer].stimme : null) || 'erzaehler';
            const halt = () => { lauf++; spielt = false; Stimmen.stop(); const p = q('#ge-spiel'); if (p) { p.textContent = '▶'; p.title = 'Weiter erzählen'; } };
            const bildWeg = () => { titel.hidden = true; ctx.blaseWeg(); ctx.entmarkiere('gewaehlt'); raum('figuren', null); raum('licht', null); };

            // Belege und Einordnung einer Lektion: { hinweis?: 'deutscher Satz', quellen?: [[Titel, Adresse]] }
            const quellen = (x) => (x.hinweis || x.quellen ? `<div class="ge-quellen">${x.hinweis ? `<p>${G.esc(x.hinweis)}</p>` : ''}${(x.quellen || []).length ? `<p><strong>Quellen:</strong> ${x.quellen.map(([t, u]) => `<a href="${G.esc(u)}" target="_blank" rel="noopener">${G.esc(t)}</a>`).join(' · ')}</p>` : ''}</div>` : '');

            // ---------------- Auswahl
            function auswahl() {
                halt(); g = null; bildWeg();
                ctx.tafel.innerHTML = `<header class="tafel-kopf"><h2>${NAME}</h2><p>Sie spielen hier im Raum. Zuhören, mitlesen, Fragen beantworten.</p></header>
                  <div class="ge-karten">${alle.map((x, n) => `${x.gruppe && x.gruppe !== (alle[n - 1] || {}).gruppe ? `<h3 class="ge-gruppe">${G.esc(x.gruppe)}</h3>` : ''}<button class="ge-karte" data-n="${n}" style="animation-delay:${n * 0.07}s">
                    <span class="ge-zeichen" aria-hidden="true">${x.zeichen}</span><span class="ge-text"><span class="ru">${G.esc(x.ru)}</span><span class="de">${G.esc(x.de)}</span><span class="ge-thema">${G.esc(x.thema || '')}</span></span>
                    <span class="ge-sterne">${stand[x.id] ? '★'.repeat(stand[x.id]) : ''}</span></button>`).join('')}</div>`;
                ctx.tafel.querySelectorAll('.ge-karte').forEach(b => b.addEventListener('click', () => oeffne(+b.dataset.n)));
            }

            // ---------------- Erzählen
            function oeffne(n) {
                g = alle[n]; i = 0;
                ctx.tafel.innerHTML = `<header class="tafel-kopf ge-kopf"><button class="knopf-zweit klein" id="ge-alle">← Alle ${NAME}</button><h2>${G.esc(g.ru)}</h2><p>${G.esc(g.de)}</p></header>
                  <div class="ge-leiste"><button id="ge-zur" title="Satz zurück">◀</button><button id="ge-spiel" class="gross" title="Weiter erzählen">▶</button><button id="ge-vor" title="Satz weiter">▶▏</button>
                    <button id="ge-deutsch" class="${deutsch ? 'an' : ''}" title="Deutsch im Bild ein- und ausblenden"><span class="flagge" aria-hidden="true"></span>Deutsch</button></div>
                  <div class="balken"><div id="balken-fuellung"></div></div>
                  <ol class="ge-saetze">${g.szenen.map((s, k) => `<li data-k="${k}"><button class="ge-nr" title="Diesen Satz vorlesen">${k + 1}</button><div><span class="ge-wer">${s.wer && F[s.wer] ? G.esc(F[s.wer].name || '') : ''}</span><span class="ru"></span></div></li>`).join('')}</ol>
                  <div class="ge-erkl" id="ge-erkl"></div>${quellen(g)}
                  <div class="knopf-reihe"><button class="knopf-haupt" id="ge-fragen">Zu den Fragen <span>→</span></button></div>`;
                q('#ge-alle').addEventListener('click', auswahl);
                q('#ge-spiel').addEventListener('click', () => (spielt ? halt() : erzaehle()));
                q('#ge-zur').addEventListener('click', () => einer(Math.max(0, i - 1)));
                q('#ge-vor').addEventListener('click', () => einer(Math.min(g.szenen.length - 1, i + 1)));
                q('#ge-deutsch').addEventListener('click', () => { deutsch = !deutsch; ctx.stand.geschichte_deutsch = deutsch; ctx.speichern(); q('#ge-deutsch').classList.toggle('an', deutsch); zeige(i, true); });
                q('#ge-fragen').addEventListener('click', fragen);
                ctx.tafel.querySelectorAll('.ge-saetze li').forEach(li => {
                    const k = +li.dataset.k; li.querySelector('.ru').textContent = g.szenen[k].ru;
                    li.addEventListener('click', () => einer(k));
                });
                erzaehle();
            }
            // Figuren und Licht gelten weiter, bis eine Szene sie ändert: beim Springen alles bis hierher aufsammeln
            function lageBis(k) {
                let fig = null, licht = null;
                g.szenen.slice(0, k + 1).forEach(s => { if (s.figuren !== undefined) fig = s.figuren && { ...(fig || {}), ...s.figuren }; if (s.licht !== undefined) licht = s.licht; });
                return { fig, licht };
            }
            function zeige(k, still) {
                const s = g.szenen[k]; i = k;
                q('#balken-fuellung').style.width = ((k + 1) / g.szenen.length * 100) + '%';
                ctx.tafel.querySelectorAll('.ge-saetze li').forEach((li, n) => { li.classList.toggle('jetzt', n === k); li.classList.toggle('war', n < k); });
                const li = ctx.tafel.querySelector('.ge-saetze li.jetzt'), ol = q('.ge-saetze'); ol.scrollTop = li.offsetTop - ol.offsetTop - ol.clientHeight / 2 + li.clientHeight / 2;
                q('#ge-erkl').innerHTML = G.satzErklaerung(s.ru, s.de, s.teile);
                if (!still) {
                    const l = lageBis(k); raum('figuren', l.fig); raum('licht', l.licht);
                    ctx.entmarkiere('gewaehlt'); ctx.entmarkiere('tipp');
                    if (s.wer && !s.blick && s.ort === undefined && ctx.raum3d) raum('schau', s.wer);       // wer spricht, kommt ins Bild
                    if (s.ort !== undefined && ctx.raum3d) {
                        const R = ctx.inhalt.raum || {}, o = typeof s.ort === 'number' ? (R.orte || [])[s.ort] : s.ort;
                        ctx.raum3d.geheZu(o && o.x !== undefined ? o : R.start);
                        if (o && o.zeige) ctx.raum3d.zeigeStelle(o.zeige);      // eins von mehreren gleichen Dingen einrahmen
                    } else if (s.blick && figurZu(s.blick) && raum('schau', figurZu(s.blick)) === true) {      // Blick auf einen Menschen: vors Gesicht, nicht vor die Beine
                    } else if (s.blick) { const id = worte.has(s.blick) ? 'hs-' + s.blick : s.blick; ctx.fuehreZu(id); setTimeout(() => { if (laufend) ctx.entmarkiere('tipp'); }, 2600); }
                }
                ctx.blaseWeg();
                const spricht = s.wer && F[s.wer];
                titel.hidden = false;
                titel.innerHTML = `${spricht ? `<span class="ge-name">${G.esc(F[s.wer].name || '')}</span>` : ''}<span class="ru">${G.esc(s.ru)}</span>${deutsch ? `<span class="de">${G.esc(s.de)}</span>` : ''}`;
                titel.prepend(G.hoerKnopf(s.ru, stimmeVon(s)));
                titel.classList.toggle('spricht', !!(spricht && ctx.raum3d));     // Russisch steht dann in der Sprechblase, unten nur Name und Deutsch
                if (spricht && ctx.raum3d) {                     // Sprechblase am Kopf: nur kurz, der Text steht im Untertitel
                    ctx.blase(s.ru, null, { blase: { x: 0.5, y: 0.35 }, stimme: stimmeVon(s) }, s.de);
                    ctx.raum3d.blaseAn(ctx.buehne.querySelector('#blase'), s.wer);
                }
            }
            async function erzaehle() {
                const meins = ++lauf; spielt = true;
                const p = q('#ge-spiel'); p.textContent = '⏸'; p.title = 'Anhalten';
                if (i >= g.szenen.length - 1) i = 0;
                for (let k = i; k < g.szenen.length; k++) {
                    if (!laufend || meins !== lauf) return;
                    const s = g.szenen[k]; zeige(k);
                    const n = g.szenen[k + 1]; if (n) Stimmen.vorabladen(n.ru, stimmeVon(n));
                    await Promise.all([ctx.sage(s.ru, stimmeVon(s)), G.pause(1500 + s.ru.length * 28)]);
                    if (!laufend || meins !== lauf) return;
                    await G.pause(650);
                }
                if (laufend && meins === lauf) { halt(); q('#ge-fragen').classList.add('winkt'); }
            }
            function einer(k) { halt(); zeige(k); const s = g.szenen[k]; ctx.sage(s.ru, stimmeVon(s)); }

            // ---------------- Fragen zum Text
            function fragen() {
                halt(); bildWeg();
                const deck = g.fragen; let n = 0, gut = 0;
                const naechste = () => {
                    if (n >= deck.length) return ordnen(gut, deck.length);
                    const f = deck[n]; let daneben = false;
                    ctx.tafel.innerHTML = `<header class="tafel-kopf"><button class="knopf-zweit klein" id="ge-text">← Geschichte nochmal</button><h2>Was hast du verstanden?</h2></header>
                      <div class="wo-frage"><button class="hoer-knopf klein" id="nochmal" title="Nochmal hören">🔊</button><div class="fp-frage" id="frage"></div></div>
                      <div class="uebersetzung ge-ueb">${G.esc(f.de)}</div>
                      <div class="balken"><div id="balken-fuellung" style="width:${n / deck.length * 100}%"></div></div>
                      <div class="wo-optionen" id="optionen"></div><div class="rueckmeldung" id="rueckmeldung"></div>`;
                    q('#ge-text').addEventListener('click', () => oeffne(alle.indexOf(g)));
                    G.satz(q('#frage'), f.ru, { de: f.de });
                    q('#nochmal').addEventListener('click', () => ctx.sage(f.ru)); ctx.sage(f.ru);
                    G.mischen([{ ...f.richtig, ok: true }, ...f.falsch]).forEach((o, k) => {
                        const b = document.createElement('button'); b.className = 'antwort wo-option'; b.style.animationDelay = (k * 0.05) + 's'; b.innerHTML = `<span class="ru">${G.esc(o.ru)}</span>`;
                        b.addEventListener('click', () => {
                            const rm = q('#rueckmeldung');
                            if (!o.ok) { daneben = true; b.disabled = true; b.classList.add('daneben'); rm.className = 'rueckmeldung schlecht'; rm.innerHTML = G.hinweisHtml(o.hinweis, o.ru, o.de); return; }
                            if (!daneben) gut++;
                            ctx.tafel.querySelectorAll('.wo-option').forEach(x => { x.disabled = true; }); b.classList.add('treffer');
                            rm.className = 'rueckmeldung gut'; rm.innerHTML = `<div class="ge-richtig"><b>${G.esc(o.de)}</b></div><div class="ru" id="ge-antwort"></div><div class="knopf-reihe"><button class="knopf-haupt" id="weiter">Weiter <span>→</span></button></div>`;
                            G.satz(q('#ge-antwort'), o.ru, { box: G.gramBox(rm), de: o.de }); ctx.sage(o.ru);
                            q('#weiter').addEventListener('click', () => { n++; naechste(); });
                        });
                        q('#optionen').appendChild(b);
                    });
                };
                naechste();
            }

            // ---------------- Nacherzählen: Sätze in die richtige Reihenfolge tippen
            function ordnen(gut, von) {
                const folge = (g.ordnen || []).map(n => g.szenen[n - 1]).filter(Boolean);
                if (folge.length < 3) return fertig(gut, von);
                let n = 0, daneben = 0;
                ctx.tafel.innerHTML = `<header class="tafel-kopf"><h2>Wie war das noch?</h2><p>Tippe die Sätze in der Reihenfolge an, in der es passiert ist.</p></header>
                  <ol class="ge-folge" id="ge-folge"></ol><div class="ge-stapel" id="ge-stapel"></div><div class="rueckmeldung" id="rueckmeldung"></div>`;
                let mix; do { mix = G.mischen(folge); } while (mix.every((s, k) => s === folge[k]));
                mix.forEach(s => {
                    const b = document.createElement('button'); b.className = 'antwort ge-satz'; b.innerHTML = `<span class="ru">${G.esc(s.ru)}</span><span class="de">${G.esc(s.de)}</span>`;
                    b.addEventListener('click', () => {
                        const rm = q('#rueckmeldung');
                        if (s !== folge[n]) { daneben++; b.classList.add('daneben'); setTimeout(() => b.classList.remove('daneben'), 700); rm.className = 'rueckmeldung schlecht'; rm.innerHTML = `<div class="hk-text">${n ? `Nach „${G.esc(folge[n - 1].de)}“ passiert erst noch etwas anderes.` : 'Damit fängt es nicht an.'}</div>`; ctx.sage(s.ru, stimmeVon(s)); return; }
                        n++; rm.className = 'rueckmeldung'; rm.innerHTML = '';
                        const li = document.createElement('li'); li.innerHTML = `<span class="ru">${G.esc(s.ru)}</span>`; li.addEventListener('click', () => ctx.sage(s.ru, stimmeVon(s))); q('#ge-folge').appendChild(li); b.remove();
                        ctx.sage(s.ru, stimmeVon(s));
                        if (n === folge.length) setTimeout(() => { if (laufend && q('#ge-folge')) { const w = document.createElement('div'); w.className = 'knopf-reihe'; w.innerHTML = '<button class="knopf-haupt">Ergebnis <span>→</span></button>'; w.firstChild.addEventListener('click', () => fertig(gut + (daneben ? 0 : 1), von + 1)); q('#ge-stapel').replaceWith(w); } }, 500);
                    });
                    q('#ge-stapel').appendChild(b);
                });
            }
            function fertig(gut, von) {
                const sterne = gut >= von * 0.85 ? 3 : gut >= von * 0.5 ? 2 : 1;
                stand[g.id] = Math.max(stand[g.id] || 0, sterne); ctx.speichern();
                const naechste = alle[alle.indexOf(g) + 1];
                ctx.tafel.innerHTML = `<header class="tafel-kopf"><h2>${G.esc(g.ru)}</h2><p>${G.esc(g.de)}</p></header><div class="ergebnis"><div class="sterne">${G.sterne(sterne)}</div><p><strong>${gut} von ${von}</strong> auf Anhieb richtig.</p>${quellen(g)}
                  <div class="knopf-reihe"><button class="knopf-zweit" id="ge-wieder">↻ Nochmal hören</button>${naechste ? `<button class="knopf-haupt" id="ge-next">${naechste.zeichen} ${G.esc(naechste.de)} <span>→</span></button>` : `<button class="knopf-haupt" id="ge-next">Alle ${NAME} <span>→</span></button>`}</div></div>`;
                q('#ge-wieder').addEventListener('click', () => oeffne(alle.indexOf(g)));
                q('#ge-next').addEventListener('click', () => (naechste ? oeffne(alle.indexOf(naechste)) : auswahl()));
                ctx.sage(sterne === 3 ? 'Отли́чно!' : 'Хорошо́!');
            }

            auswahl();
            return () => { laufend = false; halt(); bildWeg(); titel.remove(); };
        }
    };
})();
