// Baustein „Fahrt nach St. Petersburg“ (Modul poezd, Stufe poezdka): Zug wählen, Szene für Szene mitfahren – zuhören, antworten,
// an den Halten auf den Bahnsteig schauen, in Petersburg in die Stadt (Modul nevskiy, sobald es das gibt).
// Nutzt inhalt.poezdka { titel, titel_de, text, halte[], halte_ru{}, wer{}, zuege[{ id, ru, de, icon, wagen, hin[], zurueck[] }] }
// (werkzeuge/petersburg/poezdka.py). Im 3D-Raum: ctx.raum3d.aktion('poezdka', { ort, licht, halt, faehrt }) bzw. null = zurück.
// Zurück aus Petersburg: Setzt das Modul nevskiy beim Verlassen G.ankunft = { von: 'nevskiy' }, ist die Rückfahrt vorgewählt.
(function () {
    const G = Gorod;
    const STIMMEN = { erzaehler: 'weiblich', provodnitsa: 'weiblich', sosed: 'maennlich', durchsage: 'weiblich', agent: 'maennlich' };

    function poezdka(ctx) {
        const F = ctx.inhalt.poezdka, R = ctx.raum3d;
        const q = (s) => ctx.tafel.querySelector(s);
        const ausPetersburg = G.ankunft === 'nevskiy' || !!(G.ankunft && G.ankunft.von === 'nevskiy');
        if (ausPetersburg) delete G.ankunft;
        let nr = 0, rueck = ausPetersburg;                    // jede neue Fahrt macht die alte ungültig
        const raum = (daten) => { if (R) R.aktion('poezdka', daten); };

        const zugKnopf = z => `
                <button class="pz-zug${z.ziel ? ' pz-auftrag' : ''}" data-zug="${z.id}"><span class="pz-icon">${z.icon}</span>
                  <span><span class="ru">${z.ru}</span><span class="de">${z.de}</span></span></button>`;

        function auswahl() {
            nr++;
            Stimmen.stop(); raum(null);
            ctx.tafel.innerHTML = `
              <header class="tafel-kopf"><h2><span class="ru">${F.titel}</span></h2><p>${F.titel_de}</p></header>
              <p class="klein">${F.text}</p>
              <h3 class="pz-ziel"><span class="ru">В Санкт-Петербу́рг</span> · nach Sankt Petersburg</h3>
              <div class="pz-richtung" role="group" aria-label="Richtung">
                <button data-r="hin" class="${rueck ? '' : 'an'}"><span class="ru">Москва́ → Петербу́рг</span><span>Hinfahrt</span></button>
                <button data-r="zurueck" class="${rueck ? 'an' : ''}"><span class="ru">Петербу́рг → Москва́</span><span>Rückfahrt</span></button>
              </div>
              <div class="pz-zuege">${F.zuege.filter(z => !z.ziel).map(zugKnopf).join('')}</div>
              <h3 class="pz-ziel"><span class="ru">В Му́рманск</span> · geheime Mission</h3>
              <div class="pz-zuege">${F.zuege.filter(z => z.ziel).map(zugKnopf).join('')}</div>`;
            ctx.tafel.querySelectorAll('[data-r]').forEach(b => b.addEventListener('click', () => { rueck = b.dataset.r === 'zurueck'; auswahl(); }));
            ctx.tafel.querySelectorAll('[data-zug]').forEach(b => b.addEventListener('click', () => fahre(F.zuege.find(z => z.id === b.dataset.zug))));
        }

        function fahre(z) {
            if (z.ziel) rueck = false;                        // eigene Strecke: nur hin, eigenes Ziel
            const hier = ++nr, liste = rueck ? z.zurueck : z.hin;
            const halte = z.halte || (rueck ? [...F.halte].reverse() : F.halte);
            let i = 0, fehler = 0, halt = '', licht = 'tag', ort = z.wagen === 9 ? 'sitz' : 'abteil', weit = 0;
            ctx.tafel.innerHTML = `
              <header class="tafel-kopf"><h2>${z.icon} <span class="ru">${z.ru}</span></h2><p>${z.ziel ? 'Nach Murmansk' : rueck ? 'Rückfahrt nach Moskau' : 'Nach Sankt Petersburg'}</p></header>
              <ol class="pz-strecke">${halte.map(h => `<li data-h="${h}"><span class="punkt"></span><span class="ru">${F.halte_ru[h].ru}</span></li>`).join('')}</ol>
              <div class="pz-karte" id="pz-karte">
                <div class="pz-wer" id="pz-wer"></div>
                <div class="pz-satz"><span class="ru" id="pz-ru"></span></div>
                <span class="de" id="pz-de"></span>
              </div>
              <div class="gram-box" id="pz-gram" hidden></div>
              <div class="pz-antworten" id="pz-antworten"></div>
              <div id="pz-hinweis" class="pz-hinweis" hidden></div>
              <div class="knopf-reihe pz-tat" id="pz-tat"></div>
              <div class="pz-bahnsteig" id="pz-bahnsteig" hidden><span class="klein">Am Bahnsteig:</span></div>
              <div class="pz-bahnsteig" id="pz-draussen" hidden><span class="klein">Draußen:</span></div>
              <div class="knopf-reihe"><button class="knopf-zweit" id="pz-neu">↩ Andere Fahrt</button></div>`;
            q('#pz-neu').addEventListener('click', auswahl);

            [['bahnsteig', '#pz-bahnsteig'], ['draussen', '#pz-draussen']].forEach(([liste_, box_]) => (z[liste_] || F[liste_]).forEach(([ru, de, satz]) => {
                const b = document.createElement('button');
                b.className = 'pz-wort'; b.innerHTML = `<span class="ru">${G.esc(ru)}</span>`; b.title = de;
                b.addEventListener('click', () => { G.toast(`${ru.replace(/́/g, '')} – ${de}`); ctx.sage(ru + '. ' + satz, 'weiblich'); });
                q(box_).appendChild(b);
            }));
            function knopf(text, tat, haupt = true) {
                const b = document.createElement('button');
                b.className = haupt ? 'knopf-haupt' : 'knopf-zweit';
                b.innerHTML = text;
                b.addEventListener('click', () => { b.blur(); tat(); });
                q('#pz-tat').appendChild(b);
            }
            function strecke() {
                const jetzt = halte.indexOf(halt);
                if (jetzt > weit) weit = jetzt;
                ctx.tafel.querySelectorAll('.pz-strecke li').forEach((li, j) => {
                    li.classList.toggle('war', j < weit || (j === weit && !halt));
                    li.classList.toggle('hier', j === jetzt);
                });
            }
            function szene() {
                if (hier !== nr) return;
                const s = liste[i], stimme = STIMMEN[s.wer] || 'weiblich';
                if (s.ort) ort = s.ort;
                if (s.licht) licht = s.licht;
                if (s.halt !== undefined) halt = s.halt;
                raum({ ort, licht, winter: !!z.winter, faehrt: !halt, halt: halt && F.halte_ru[halt].ru.replace(/́/g, '').toUpperCase() });
                strecke();
                q('#pz-bahnsteig').hidden = !halt;
                q('#pz-draussen').hidden = !!halt;
                const [wru, wde] = F.wer[s.wer] || ['', ''];
                q('#pz-wer').innerHTML = `${wru ? `<span class="ru">${wru}</span> · ` : ''}${wde}<span class="pz-nr">${i + 1} / ${liste.length}</span>`;
                G.satz(q('#pz-ru'), s.ru, { box: q('#pz-gram'), de: s.de, stimme });
                q('#pz-gram').hidden = true;
                q('#pz-de').textContent = s.de;
                const alt = q('.pz-satz .satz-hoer'); if (alt) alt.remove();
                q('.pz-satz').prepend(G.hoerKnopf(s.ru, stimme));
                const k = q('#pz-karte'); k.classList.remove('neu'); void k.offsetWidth; k.classList.add('neu');
                q('#pz-hinweis').hidden = true;
                q('#pz-tat').innerHTML = '';
                const box = q('#pz-antworten');
                box.innerHTML = '';
                ctx.sage(s.ru, stimme, s.wer === 'durchsage' ? { halle: 'wagen' } : undefined);
                if (s.art === 'frage') {
                    G.mischen(s.antworten.slice()).forEach(a => {
                        const zeile = document.createElement('div');
                        zeile.className = 'pz-antwort';
                        const b = document.createElement('button');
                        b.innerHTML = `<span class="ru">${G.esc(a.ru)}</span>`;
                        b.addEventListener('click', () => {
                            const h = q('#pz-hinweis');
                            if (!a.ok) {
                                fehler++;
                                b.classList.add('falsch'); b.disabled = true;
                                h.innerHTML = G.hinweisHtml(a.hinweis, a.ru, a.de);
                                h.hidden = false;
                                ctx.sage(a.ru, 'weiblich');
                                return;
                            }
                            h.hidden = true;
                            b.classList.add('richtig');
                            box.querySelectorAll('button').forEach(x => { x.disabled = true; });
                            const u = document.createElement('span'); u.className = 'de'; u.textContent = a.de; b.appendChild(u);
                            ctx.sage(a.ru, 'weiblich');
                            knopf('Weiter <span>→</span>', weiter);
                        });
                        zeile.appendChild(b);
                        box.appendChild(zeile);
                    });
                } else if (s.art === 'ankunft') {
                    ankunft();
                } else {
                    knopf('Weiter <span>→</span>', weiter);
                }
            }
            function weiter() { i++; szene(); }
            function ankunft() {
                const st = ctx.stand.poezdka || (ctx.stand.poezdka = {});
                st[`${z.id}-${rueck ? 'zurueck' : 'hin'}`] = { fehler };
                G.speichern();
                if (z.ziel) {
                    if (G.module.some(m => m.id === z.ziel.modul)) knopf(`<span class="ru">${z.ziel.ru}</span> · ${z.ziel.de} <span>→</span>`, () => { Stimmen.stop(); G.oeffneModul(z.ziel.modul, z.ziel.satz, z.ziel.satz_de, z.ziel.stufe); });
                    knopf('↩ Zurück nach Moskau', auswahl, false);
                    return;
                }
                if (!rueck && G.module.some(m => m.id === 'nevskiy')) {
                    knopf('<span class="ru">Вы́йти в го́род</span> <span>→</span>', () => { Stimmen.stop(); G.oeffneModul('nevskiy', 'Я выхожу́ в го́род.', 'Ich gehe in die Stadt.'); });
                } else if (rueck) {
                    knopf('🚉 Aussteigen', () => { Stimmen.stop(); G.ankunft = 'bahnsteig'; G.oeffneModul('vokzal', 'Я выхожу́ на платфо́рму.', 'Ich steige auf den Bahnsteig aus.'); });
                }
                knopf(rueck ? 'Noch eine Fahrt' : '↩ Zurück nach Moskau', () => { rueck = !rueck; auswahl(); }, false);
            }
            szene();
        }

        auswahl();
        return () => { nr++; Stimmen.stop(); raum(null); };
    }
    Gorod.bausteine.poezdka = { start: poezdka };
})();
