// Baustein „Verhör“ (Stufe dopros): Vorher bekommt man eine Geheimakte mit seiner Identität (je Feld eine zufällige Antwort),
// sie bleibt beim Verhör sichtbar („Deine Akte“). Wachen fragen, man antwortet, was in der Akte steht;
// im Kreuzverhör wird anders formuliert nachgefragt. Widersprüche werden angesprochen und dürfen verbessert werden – kein Neustart.
// Nutzt inhalt.dopros (werkzeuge/gorod_alltag/dopros.py): wachen, felder, abschnitte[{ru,de,schritte}], widerspruch, ruhe, ende, stempel, ziele.
// Schritte: sage · frage (merke = Feld) · pruefe (feld, antworten je Wert). Der Stand liegt in ctx.stand.verhoer und übersteht das Schließen.
(function () {
    const G = Gorod;

    Gorod.bausteine.dopros = {
        start(ctx) {
            const D = ctx.inhalt.dopros;
            const liste = D.abschnitte.flatMap((ab, a) => ab.schritte.map((s) => ({ ...s, ab: a })));
            const fragen = liste.filter(s => s.art !== 'sage').length;
            let laufend = true, st, lauf = 0;
            const q = (s) => ctx.tafel.querySelector(s);
            const stimme = (wer) => (D.wachen[wer] || {}).stimme || 'erzaehler';
            // Jede gemerkte Frage hat mehrere gute Antworten: eine davon gehört zur Identität
            const identitaet = (hat = {}) => { liste.filter(s => s.merke).forEach(s => { if (!s.antworten.some(o => o.wert === hat[s.merke])) hat[s.merke] = G.mischen(s.antworten.filter(o => o.wert))[0].wert; }); return hat; };
            const neuerStand = () => ({ i: 0, legende: identitaet(), nerv: 30, fehler: 0, widerspruch: 0, fertig: false });
            const merken = () => { ctx.stand.verhoer = st; ctx.speichern(); };

            // Schlagbaum im 3D-Raum: zu beim Verhör, auf nach dem Stempel
            const schranke = (auf, sofort) => { ctx.stand.schlagbaum_offen = auf; if (ctx.raum3d) ctx.raum3d.aktion('schranke', { auf, sofort }); };

            // Wert eines Legendenfelds -> der gesagte Satz
            const gesagt = (feld) => {
                const s = liste.find(x => x.merke === feld);
                return s && s.antworten.find(o => o.wert === st.legende[feld]);
            };

            function hinstellen() {
                if (ctx.raum3d && D.ort) ctx.raum3d.geheZu(D.ort);
            }

            // ---------------- Anfang
            function anfang() {
                lauf++; ctx.blaseWeg(); hinstellen();
                const alt = ctx.stand.verhoer;
                const weiter = alt && alt.i > 0 && !alt.fertig;
                ctx.tafel.innerHTML = `<header class="tafel-kopf"><h2>${G.esc(D.titel_de)} <span class="ru">${G.esc(D.titel)}</span></h2><p>${G.esc(D.text)}</p></header>
                  ${weiter ? '' : `<div class="dp-akte"><p><b>Das bist du.</b> Lies deine Akte in Ruhe und hör dir die Sätze an. Beim Verhör antwortest du genau das, was hier steht. Die Akte bleibt dabei offen.</p><dl id="dp-legende"></dl>
                    <button class="knopf-zweit klein" id="dp-andere">🎲 Andere Identität</button></div>`}
                  <div class="knopf-reihe">${weiter ? '<button class="knopf-zweit" id="dp-neu">Von vorn</button>' : ''}<button class="knopf-haupt" id="dp-los">${weiter ? 'Weiter verhören' : `${G.esc(D.knopf.ru)} <small>${G.esc(D.knopf.de)}</small>`} <span>→</span></button></div>
                  <p class="klein">Danach fragen die Wachen:</p><ol class="dp-plan">${D.abschnitte.map(a => `<li><span class="ru">${G.esc(a.ru)}</span> <small>${G.esc(a.de)}</small></li>`).join('')}</ol>`;
                q('#dp-los').addEventListener('click', () => { if (weiter) { st = alt; identitaet(st.legende); } merken(); brett(); });
                if (weiter) q('#dp-neu').addEventListener('click', () => { st = neuerStand(); merken(); anfang(); });
                else {
                    st = alt && alt.i === 0 && !alt.fertig ? alt : neuerStand(); identitaet(st.legende); legende();
                    q('#dp-andere').addEventListener('click', () => { Stimmen.stop(); st = neuerStand(); legende(); });
                }
            }

            // ---------------- Gerüst
            function brett() {
                ctx.tafel.innerHTML = `<header class="tafel-kopf dp-kopf"><h2 id="dp-ab"></h2><button class="knopf-zweit klein" id="dp-vorn">↻ Von vorn</button></header>
                  <div class="balken"><div id="balken-fuellung"></div></div>
                  <div class="dp-nerv" title="Wie nervös du wirkst"><span class="dp-nerv-wort" id="dp-nerv-wort"></span><span class="dp-nerv-balken"><i id="dp-nerv"></i></span></div>
                  <details class="dp-legende" open><summary>🗂️ <b>Deine Akte</b> – das sagst du den Wachen</summary><dl id="dp-legende"></dl></details>
                  <div class="gespraech dp-gespraech mit-de" id="gespraech"></div>
                  <div class="hinweis-karte" id="hinweis" hidden></div>
                  <div class="antworten dp-antworten" id="antworten"></div>`;
                q('#dp-vorn').addEventListener('click', () => { Stimmen.stop(); st = neuerStand(); merken(); anfang(); });
                legende(); nerv(0); schranke(!!st.fertig, true);
                schritt();
            }

            function legende(neu) {
                const box = q('#dp-legende');
                const zeilen = D.felder.filter(([id]) => st.legende[id]);
                box.innerHTML = '';
                zeilen.forEach(([id, name]) => {
                    const o = gesagt(id);
                    if (!o) return;
                    const dt = document.createElement('dt'); dt.textContent = name;
                    const dd = document.createElement('dd'); dd.className = id === neu ? 'dran' : ''; dt.className = dd.className;
                    dd.innerHTML = `<span class="ru"></span>`;
                    dd.firstChild.textContent = o.ru; dd.title = o.de;
                    G.satz(dd.firstChild, o.ru, { anker: dd, de: o.de });
                    dd.appendChild(G.hoerKnopf(o.ru, 'erzaehler'));
                    const de = document.createElement('small'); de.textContent = o.de; dd.appendChild(de);
                    box.append(dt, dd);
                    if (id === neu) box.scrollTop = dt.offsetTop - box.offsetTop - 44;
                });
            }

            function nerv(plus) {
                st.nerv = Math.max(0, Math.min(100, st.nerv + plus));
                const w = st.nerv < 35 ? ['Споко́йно', 'ruhig'] : st.nerv < 70 ? ['Немно́го не́рвно', 'etwas nervös'] : ['О́чень не́рвно', 'sehr nervös'];
                q('#dp-nerv').style.width = st.nerv + '%';
                q('#dp-nerv').className = st.nerv < 35 ? 'gut' : st.nerv < 70 ? 'mittel' : 'schlimm';
                q('#dp-nerv-wort').innerHTML = `<span class="ru">${w[0]}</span> <small>${w[1]}</small>`;
                q('.dp-nerv').classList.remove('zuckt'); void q('.dp-nerv').offsetWidth; if (plus > 0) q('.dp-nerv').classList.add('zuckt');
            }

            function zeile(wer, ru, de, art) {
                const box = q('#gespraech');
                const div = document.createElement('div');
                const name = wer === 'ich' ? 'Ich' : (D.wachen[wer] || {}).name || '';
                div.className = 'zeile ' + (wer === 'ich' ? 'ich' : 'sie') + (wer === 'lida' ? ' lida' : '') + (art ? ' ' + art : '');
                div.innerHTML = `<span class="zeile-wer">${G.esc(name)}</span><span class="zeile-text"><span class="zeile-ru"></span></span><span class="zeile-de"></span>`;
                const r = div.querySelector('.zeile-ru');
                r.textContent = ru; div.querySelector('.zeile-de').textContent = de;
                box.appendChild(div);
                G.satz(r, ru, { anker: div.querySelector('.zeile-text'), stimme: wer === 'ich' ? 'erzaehler' : stimme(wer), de });
                r.after(G.hoerKnopf(ru, wer === 'ich' ? 'erzaehler' : stimme(wer)));
                box.scrollTop = box.scrollHeight;
                return div;
            }

            // Eine Wache spricht: Zeile, Sprechblase am Kopf, Stimme
            async function spricht(wer, ru, de, art) {
                zeile(wer, ru, de, art);
                if (ctx.raum3d) {
                    ctx.blase(ru, null, { blase: { x: 0.5, y: 0.35 }, stimme: stimme(wer) }, de);
                    ctx.raum3d.blaseAn(ctx.buehne.querySelector('#blase'), D.wachen[wer].figur);
                }
                await ctx.sage(ru, stimme(wer));
            }

            async function schritt() {
                const meins = ++lauf;
                const s = liste[st.i];
                if (!s) return ende();
                const a = D.abschnitte[s.ab];
                q('#dp-ab').innerHTML = `<span class="ru">${G.esc(a.ru)}</span> <small>${G.esc(a.de)} · ${s.ab + 1}/${D.abschnitte.length}</small>`;
                q('#balken-fuellung').style.width = (liste.slice(0, st.i).filter(x => x.art !== 'sage').length / fragen * 100) + '%';
                q('#antworten').innerHTML = ''; q('#hinweis').hidden = true;
                if (s.art === 'sage') {
                    await Promise.all([spricht(s.wer, s.ru, s.de), G.pause(1400)]);
                    if (!laufend || meins !== lauf) return;
                    st.i++; return schritt();
                }
                spricht(s.wer, s.ru, s.de);
                legende(s.merke);                                      // beim ersten Fragen leuchtet die passende Zeile der Akte, im Kreuzverhör sucht man selbst
                optionen(s);
            }

            function optionen(s) {
                const box = q('#antworten');
                const alle = s.art === 'pruefe'
                    ? [...Object.entries(s.antworten).map(([wert, o]) => ({ ...o, wert, passt: wert === st.legende[s.feld] })), ...s.falsch]
                    : [...s.antworten.map(o => ({ ...o, passt: !s.merke || o.wert === st.legende[s.merke] })), ...s.falsch];
                G.mischen(alle).forEach((o, k) => {
                    const b = document.createElement('button');
                    b.type = 'button'; b.className = 'antwort'; b.style.animationDelay = (k * 0.06) + 's';
                    b.innerHTML = '<span class="ru"></span>';
                    b.firstChild.textContent = o.ru;
                    b.dataset.ok = o.passt ? '1' : '';                // für Prüfskripte
                    b.addEventListener('click', () => waehle(s, o, b));
                    box.appendChild(b);
                });
                box.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
            }

            // Nach einem Fehler: Hinweis und alle übrigen Antworten müssen ohne Suchen zu sehen sein
            const zeigAntworten = () => q('#antworten').scrollIntoView({ block: 'end', behavior: 'smooth' });

            async function waehle(s, o, knopf) {
                const h = q('#hinweis');
                if (o.hinweis) {                                        // falsches Russisch
                    st.fehler++; nerv(10); merken();
                    knopf.classList.add('daneben'); knopf.disabled = true;
                    h.innerHTML = G.hinweisHtml(o.hinweis, o.ru, o.de); h.hidden = false;
                    zeigAntworten();
                    return beruhigen();
                }
                if (!o.passt) {                                         // gutes Russisch, aber anders als vorhin
                    st.widerspruch++; nerv(22); merken();
                    knopf.classList.add('daneben'); knopf.disabled = true;
                    const feld = s.feld || s.merke, alt = gesagt(feld), name = (D.felder.find(x => x[0] === feld) || [])[1];
                    h.innerHTML = `<div class="hk-ueb"><span class="ru">${G.esc(o.ru)}</span> <b>${G.esc(o.de)}</b></div>
                      <div class="hk-text">Richtiges Russisch, aber in deiner Akte steht unter „${G.esc(name)}“ etwas anderes: <span class="ru">${G.esc(alt.ru)}</span> (${G.esc(alt.de)}) Such die Antwort, die dazu passt.</div>`;
                    h.hidden = false; zeigAntworten();
                    q('.dp-legende').open = true; legende(feld);
                    const w = s.merke ? D.wiederhole : D.widerspruch[s.wer];      // beim ersten Fragen kennt die Wache noch keine andere Angabe
                    await spricht(s.wer, w.ru, w.de, 'stopp');
                    return beruhigen();
                }
                const meins = ++lauf;
                h.hidden = true; q('#antworten').innerHTML = '';
                ctx.blaseWeg();
                zeile('ich', o.ru, o.de);
                legende();
                nerv(-6); st.i++; merken();
                await ctx.sage(o.ru, 'erzaehler');
                if (!laufend || meins !== lauf) return;
                if (o.echo) {
                    await Promise.all([spricht(s.wer, o.echo.ru, o.echo.de), G.pause(1200)]);
                    if (!laufend || meins !== lauf) return;
                }
                await G.pause(450);
                if (!laufend || meins !== lauf) return;
                schritt();
            }

            // Balken ganz voll: kein Rauswurf, sondern Tee
            async function beruhigen() {
                if (st.nerv < 100) return;
                st.nerv = 50; merken(); nerv(0);
                await spricht('lida', D.ruhe.ru, D.ruhe.de);
            }

            async function ende() {
                const meins = lauf;
                q('#balken-fuellung').style.width = '100%';
                q('#antworten').innerHTML = ''; q('#hinweis').hidden = true;
                for (const z of D.ende) {
                    if (z.auf) { if (ctx.raum3d && D.blick_auf) ctx.raum3d.geheZu(D.blick_auf); schranke(true); }
                    await Promise.all([spricht(z.wer, z.ru, z.de), G.pause(1400)]);
                    if (!laufend || meins !== lauf) return;
                }
                st.fertig = true; merken();
                const n = st.fehler + st.widerspruch, sterne = n <= 1 ? 3 : n <= 4 ? 2 : 1;
                const ziel = D.ziele.find(z => G.module.some(m => m.id === z.modul));
                const box = q('#antworten');
                box.innerHTML = `<div class="ergebnis">
                    <div class="dp-stempel"><span class="ru">${G.esc(D.stempel.ru)}</span><small>${G.esc(D.stempel.de)}</small></div>
                    <div class="sterne">${G.sterne(sterne)}</div>
                    <p><strong>Der Schlagbaum ist offen.</strong> Widersprüche: ${st.widerspruch} · falsche Formen: ${st.fehler}</p>
                    <div class="knopf-reihe"><button class="knopf-zweit" id="dp-wieder">↻ Neues Verhör</button>${ziel ? `<button class="knopf-haupt" id="dp-weiter">🚶 <span class="ru">${G.esc(ziel.ru)}</span> <small>${G.esc(ziel.de)}</small> <span>→</span></button>` : ''}</div></div>`;
                box.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
                q('#dp-wieder').addEventListener('click', () => { st = neuerStand(); merken(); anfang(); });
                if (ziel) q('#dp-weiter').addEventListener('click', () => G.oeffneModul(ziel.modul, ziel.satz, ziel.satz_de));
            }

            anfang();
            return () => { laufend = false; lauf++; ctx.blaseWeg(); };
        }
    };
})();
