// Baustein „Durchsagen“ (Flughafen, Abflugbereich am Gate)
// Ein Gong, dann spricht die Ansagerin eine typische Durchsage: Verspätung, Boarding beginnt, Boarding endet,
// Gate-Wechsel, Annullierung, Ausruf eines Fluggasts, Gepäck nicht unbeaufsichtigt lassen …
// Der Text bleibt zuerst verdeckt – man hört zu und beantwortet die Frage. „Text zeigen“ zählt nicht als Hilfe, „Durchsage auf Deutsch“ schon.
// Ist die Frage gelöst, erscheint der Text (Wörter und Grammatik antippbar) und die Abflugtafel springt um:
// im 3D-Raum die Tafel über den Sitzreihen (ctx.raum3d.aktion('tafel', …)), ohne 3D eine Tafel über dem Bild.
//
// Dieselben Durchsagen laufen im 3D-Raum auch von selbst über die Lautsprecher, solange man im Abflugbereich
// steht (module/aeroport/raum3d.js). Gong, Lautsprecher-Band und Stimme kommen dafür von hier: Gorod.durchsage.
//
// Nutzt aus inhalt.json: durchsagen {
//   titel, titel_de, stufe_titel, stimme_ersatz [[aus, ein]] (so liest die Stimme „GD 105“: „Гэ-Дэ 105“),
//   fluege[] {id, nr, ziel, zeit, gate, status},
//   ansagen[] {id, flug?, ru, de, status? {text, zeit?, gate?}, fragen[] {text, de, richtig {text, de}, falsch [{text, hinweis}]}} }

(function () {
    const G = Gorod;
    const RUNDE = 8;

    // ---------------- Gong: drei aufsteigende Glockentöne wie im Terminal ----------------
    let eigenerKontext = null;
    function gong(halle = false) {                               // halle: durch die Lautsprecher der Halle (static/lautsprecher.js)
        if (!Stimmen.darfTon()) return G.pause(200);
        try {
            const L = halle && window.Lautsprecher && Lautsprecher.bereit() ? Lautsprecher : null;
            const tonKontext = L ? L.ctx : eigenerKontext = eigenerKontext || new (window.AudioContext || window.webkitAudioContext)();
            if (tonKontext.state === 'suspended') tonKontext.resume();
            const t0 = tonKontext.currentTime + 0.05;
            [[523.25, 0], [659.25, 0.38], [783.99, 0.76]].forEach(([hz, ab]) => {
                [[1, 0.15], [2.0, 0.035], [3.01, 0.012]].forEach(([teil, laut]) => {     // Grundton + Obertöne: Glocke statt Piep
                    const o = tonKontext.createOscillator(), g = tonKontext.createGain();
                    o.type = 'sine'; o.frequency.value = hz * teil;
                    const t = t0 + ab;
                    g.gain.setValueAtTime(0.0001, t);
                    g.gain.exponentialRampToValueAtTime(laut, t + 0.012);
                    g.gain.exponentialRampToValueAtTime(0.0001, t + 1.7 / teil);
                    o.connect(g).connect(L ? L.eingang : tonKontext.destination);
                    o.start(t); o.stop(t + 1.8);
                });
            });
        } catch (e) { /* ohne Ton weiter */ }
        return G.pause(1450);
    }

    // So liest die Stimme den Text: „GD 105“ → „Гэ-Дэ 105“
    function fuerStimme(text, ersatz) {
        let t = text;
        (ersatz || []).forEach(([aus, ein]) => { t = t.split(aus).join(ein); });
        return t;
    }

    // ---------------- Lautsprecher-Band über dem Bild ----------------
    // Zeigt die laufende Durchsage: Lautsprecher mit Schallwellen, solange gesprochen wird; der Text ist
    // antippbar (Wörter, Grammatik) oder – in der Stufe – erst verdeckt. Knöpfe: nochmal, Deutsch, schließen.
    function band(eltern, { schliessbar = true } = {}) {
        const el = document.createElement('div');
        el.className = 'ds-band';
        el.hidden = true;
        el.innerHTML = `
          <div class="gram-box ds-gram" hidden></div>
          <div class="ds-zeile">
            <div class="ds-laut" aria-hidden="true"><span class="ds-horn">📢</span><i></i><i></i><i></i></div>
            <div class="ds-text">
              <span class="ds-kopf">Объявле́ние <span>· Durchsage</span></span>
              <span class="ru"></span>
              <span class="ds-verdeckt">🎧 Hör genau hin <span class="ds-pegel"><b></b><b></b><b></b><b></b><b></b></span></span>
              <span class="de"></span>
            </div>
            <div class="ds-knoepfe">
              <button type="button" data-tat="nochmal" title="Nochmal hören">🔁</button>
              <button type="button" class="ds-sprache" data-tat="ru" title="Russischen Text ein- oder ausblenden"><span class="flagge ru" aria-hidden="true"></span>Русский</button>
              <button type="button" class="ds-sprache" data-tat="de" title="Deutsche Übersetzung ein- oder ausblenden"><span class="flagge" aria-hidden="true"></span>Deutsch</button>
              ${schliessbar ? '<button type="button" data-tat="zu" title="Schließen">×</button>' : ''}
            </div>
          </div>`;
        eltern.appendChild(el);
        const q = (s) => el.querySelector(s);
        let jetzt = null, ersatz = null, wegZeit = 0;
        // Was das Band zeigt: Russisch und/oder Deutsch – gemerkt im Spielstand, ab Werk beides.
        // Verdeckt (Stufe „Durchsagen“ vor der Antwort) gilt die Wahl nicht: dort zeigt ein Schalter den Text nur
        // für diese Durchsage; nur der deutsche zählt als Hilfe (beiHilfe).
        const wahl = () => {
            const w = G.stand.durchsage_anzeige;
            return { ru: !w || w.ru !== false, de: !w || w.de !== false };
        };
        let verdeckt = false, jetztZeigen = { ru: false, de: false };
        function zeichne() {
            const z = verdeckt ? jetztZeigen : wahl();
            q('.ru').hidden = !z.ru;
            q('.de').hidden = !z.de;
            q('[data-tat="ru"]').classList.toggle('an', z.ru);
            q('[data-tat="de"]').classList.toggle('an', z.de);
            q('[data-tat="ru"]').setAttribute('aria-pressed', z.ru);
            q('[data-tat="de"]').setAttribute('aria-pressed', z.de);
            el.classList.toggle('stumm', !z.ru && !z.de);
            if (!z.ru) q('.ds-gram').hidden = true;
        }
        const b = {
            el,
            zeige(a, { verdeckt: v = false, stimmeErsatz } = {}) {
                clearTimeout(wegZeit);
                jetzt = a; ersatz = stimmeErsatz;
                G.satz(q('.ru'), a.ru, { box: q('.ds-gram'), stimme: 'weiblich', de: a.de });   // antippbar erst, wenn der Text aufgedeckt ist
                q('.ds-gram').hidden = true;
                q('.de').textContent = a.de;
                verdeckt = v; jetztZeigen = { ru: false, de: false };
                zeichne();
                el.hidden = false;
                el.classList.remove('auf'); void el.offsetWidth; el.classList.add('auf');
            },
            aufdecken() { verdeckt = false; zeichne(); },
            // in der Stufe: Knöpfe „Text zeigen“ / „Durchsage auf Deutsch“
            zeigeJetzt(sprache) { if (verdeckt) { jetztZeigen[sprache] = true; zeichne(); } },
            spricht(an) { el.classList.toggle('spricht', !!an); },
            spaeterWeg(ms) { clearTimeout(wegZeit); wegZeit = setTimeout(() => b.weg(), ms); },
            weg() { clearTimeout(wegZeit); el.hidden = true; q('.ds-gram').hidden = true; el.classList.remove('spricht'); jetzt = null; },
            ende() { clearTimeout(wegZeit); el.remove(); },
            get offen() { return !el.hidden; },
            beiNochmal: null,
            beiHilfe: null,      // (sprache) – Stufe: Text vor der Antwort gezeigt, zählt als Hilfe
        };
        q('[data-tat="nochmal"]').addEventListener('click', async (e) => {
            e.currentTarget.blur();
            if (!jetzt) return;
            if (b.beiNochmal) b.beiNochmal();
            clearTimeout(wegZeit);
            b.spricht(true);
            await Stimmen.sage(fuerStimme(jetzt.ru, ersatz), 'weiblich', { halle: b.halle });
            b.spricht(false);
        });
        ['ru', 'de'].forEach(sprache => q(`[data-tat="${sprache}"]`).addEventListener('click', (e) => {
            e.currentTarget.blur();
            if (verdeckt) {
                jetztZeigen[sprache] = !jetztZeigen[sprache];
                if (jetztZeigen[sprache] && b.beiHilfe) b.beiHilfe(sprache);
            } else {
                const w = wahl();
                w[sprache] = !w[sprache];
                G.stand.durchsage_anzeige = w;
                G.speichern();
            }
            zeichne();
        }));
        const zu = q('[data-tat="zu"]');
        if (zu) zu.addEventListener('click', () => { Stimmen.stop(); b.weg(); if (b.beiZu) b.beiZu(); });
        return b;
    }

    // Eine Durchsage abspielen: Band zeigen, Gong, Stimme der Ansagerin. Löst auf, wenn sie zu Ende ist
    // (oder abgebrochen wurde: dann mit false).
    let laufNr = 0;
    async function spiele(a, b, opt = {}) {
        const nr = ++laufNr;
        b.halle = !!opt.halle;                                   // auch beim Wiederholen
        b.zeige(a, opt);
        b.spricht(true);
        await gong(b.halle);
        if (nr !== laufNr || !b.offen) { b.spricht(false); return false; }
        await Stimmen.sage(fuerStimme(a.ru, opt.stimmeErsatz), 'weiblich', { halle: b.halle });
        if (nr === laufNr) b.spricht(false);
        return nr === laufNr;
    }
    const abbrechen = () => { laufNr++; };

    // Zustand der Abflugtafel nach einer Durchsage
    function tafelNach(zustand, a) {
        const f = a.status && zustand.find(x => x.id === a.flug);
        if (!f) return null;
        if (a.status.text) f.status = a.status.text;
        if (a.status.zeit) f.neu = a.status.zeit;
        if (a.status.gate) f.gate = a.status.gate;
        return f.id;
    }
    const tafelStart = (ds) => ds.fluege.map(f => ({ ...f }));

    G.durchsage = { gong, band, spiele, abbrechen, fuerStimme, tafelNach, tafelStart };

    // ---------------- Die Stufe ----------------
    const KLASSE = { 'ЗАДЕРЖАН': 'spaet', 'ОТМЕНЁН': 'aus', 'ПОСАДКА': 'los', 'ПОСАДКА ЗАКАНЧИВАЕТСЯ': 'los', 'ВЫХОД ИЗМЕНЁН': 'neu' };
    const baustein = {
        start(ctx) {
            const ds = ctx.inhalt.durchsagen;
            const raum = ctx.raum3d;
            const ersatz = ds.stimme_ersatz;
            let deck, i, richtig, fehlversuch, laufend = true, zustand = tafelStart(ds);
            const q = (s) => ctx.tafel.querySelector(s);

            // Abflugtafel: im 3D-Raum hängt sie über den Sitzreihen, ohne 3D liegt sie über dem Bild
            let tafelEl = null;
            if (!raum) {
                tafelEl = document.createElement('div');
                tafelEl.className = 'fahrplan-buehne ds-buehne';
                ctx.buehne.appendChild(tafelEl);
            }
            function zeigeTafel(neu) {
                if (raum) { raum.aktion('tafel', { zustand, neu }); return; }
                tafelEl.innerHTML = `
                  <div class="abfahrt-tafel">
                    <div class="at-kopf"><span>${G.esc(ds.titel)}</span><span class="at-de">${G.esc(ds.titel_de)}</span></div>
                    <div class="at-zeile at-spalten">${(ds.spalten || ['Вре́мя', 'Рейс', 'Куда́', 'Вы́ход', 'Ста́тус']).map(t => `<span>${G.esc(t)}</span>`).join('')}</div>
                    ${zustand.map(f => `<div class="at-zeile ${(ds.klassen && ds.klassen[f.status]) || KLASSE[f.status] || ''} ${f.id === neu ? 'markiert' : ''}">
                        <span class="fb">${G.esc(f.zeit)}</span><span class="fb">${G.esc(f.nr)}</span><span class="fb ziel">${G.esc(f.ziel)}</span>
                        <span class="fb weg">${f.gate}</span><span class="fb status">${G.esc(f.status)}${f.neu ? ' · ' + G.esc(f.neu) : ''}</span></div>`).join('')}
                  </div>`;
            }
            const lautsprecher = band(ctx.buehne, { schliessbar: false });

            function aufbauen() {
                ctx.tafel.innerHTML = `
                  <header class="tafel-kopf">
                    <h2>${G.esc(ds.stufe_titel || 'Durchsagen')}</h2>
                    <p>Hör die Durchsage aus dem Lautsprecher und beantworte die Frage.</p>
                  </header>
                  <div class="wo-frage">
                    <button class="hoer-knopf klein" id="nochmal" title="Durchsage nochmal hören">🔁</button>
                    <div><div class="fp-frage" id="frage"></div></div>
                  </div>
                  <div class="hilfe-zeile">
                    <button class="hilfe-knopf" id="text-zeigen" title="Text der Durchsage zeigen">📝 Text zeigen</button>
                    <button class="hilfe-knopf" id="durchsage-de" title="Die Durchsage auf Deutsch (zählt als Hilfe)"><span class="flagge" aria-hidden="true"></span>Durchsage auf Deutsch</button>
                    <button class="hilfe-knopf" id="uebersetzen" title="Frage auf Deutsch (zählt als Hilfe)"><span class="flagge" aria-hidden="true"></span>Frage auf Deutsch</button>
                    <span class="uebersetzung" id="uebersetzung"></span>
                  </div>
                  <div class="balken"><div id="balken-fuellung"></div></div>
                  <div class="wo-optionen" id="optionen"></div>
                  <div class="rueckmeldung" id="rueckmeldung"></div>
                  <div id="danach"></div>`;
                q('#nochmal').addEventListener('click', async () => {
                    const a = deck[i];
                    if (!a) return;
                    lautsprecher.spricht(true);
                    await Stimmen.sage(G.durchsage.fuerStimme(a.ru, ersatz), 'weiblich');
                    lautsprecher.spricht(false);
                });
                // „Durchsage auf Deutsch“ (und der Deutsch-Schalter im Band) zählt vor der Antwort als Hilfe; der russische Text nicht (Wunsch des Nutzers)
                const KNOPF = { ru: '#text-zeigen', de: '#durchsage-de' };
                lautsprecher.beiHilfe = (sprache) => {
                    if (!deck[i]) return;
                    if (sprache === 'de') fehlversuch = true;
                    q(KNOPF[sprache]).classList.add('benutzt');
                };
                Object.entries(KNOPF).forEach(([sprache, sel]) => q(sel).addEventListener('click', () => {
                    if (!deck[i] || q('#rueckmeldung').classList.contains('gut')) return;
                    lautsprecher.zeigeJetzt(sprache);
                    lautsprecher.beiHilfe(sprache);
                }));
                q('#uebersetzen').addEventListener('click', () => {
                    const a = deck[i];
                    if (!a || !a.frage) return;
                    fehlversuch = true;      // mit Hilfe zählt nicht als „auf Anhieb“
                    q('#uebersetzung').textContent = `„${a.frage.de}“`;
                    q('#uebersetzen').classList.add('benutzt');
                });
            }

            // Eine Runde: verschiedene Durchsagen, je eine ihrer Fragen
            function neueRunde() {
                deck = G.mischen(ds.ansagen).slice(0, RUNDE).map(a => ({ ...a, frage: G.mischen(a.fragen)[0] }));
                i = 0; richtig = 0;
                zustand = tafelStart(ds);
                zeigeTafel(null);
                aufbauen();
                frage();
            }

            async function frage() {
                const a = deck[i];
                if (!a || !laufend) return;
                fehlversuch = false;
                const nr = i;
                q('#frage').innerHTML = '<span class="ds-lauscht">Durchsage läuft …</span>';
                q('#uebersetzung').textContent = '';
                q('#uebersetzen').classList.remove('benutzt');
                q('#text-zeigen').classList.remove('benutzt');
                q('#durchsage-de').classList.remove('benutzt');
                q('#rueckmeldung').className = 'rueckmeldung';
                q('#rueckmeldung').innerHTML = '';
                q('#danach').innerHTML = '';
                q('#optionen').innerHTML = '';
                q('#nochmal').disabled = true;
                zeigeTafel(null);      // Markierung der vorigen Durchsage weg (nicht jede betrifft einen Flug)
                await G.pause(400);
                if (!laufend || i !== nr) return;
                await spiele(a, lautsprecher, { verdeckt: true, stimmeErsatz: ersatz });
                if (!laufend || i !== nr) return;
                q('#nochmal').disabled = false;
                const f = a.frage;
                G.satz(q('#frage'), f.text, { de: f.de });
                const box = q('#optionen');
                G.mischen([{ ...f.richtig, ok: true }, ...f.falsch]).forEach((o, n) => {
                    const b = document.createElement('button');
                    b.className = 'antwort wo-option';
                    b.style.animationDelay = (n * 0.05) + 's';
                    b.innerHTML = `<span class="ru">${G.esc(o.text)}</span>`;
                    b.addEventListener('click', () => waehle(o, b, a));
                    box.appendChild(b);
                });
                await G.pause(350);
                if (laufend && i === nr) ctx.sage(G.durchsage.fuerStimme(f.text, ersatz));
            }

            function waehle(o, knopf, a) {
                if (!laufend || knopf.disabled) return;
                const rm = q('#rueckmeldung');
                if (o.ok) {
                    if (!fehlversuch) richtig++;
                    ctx.tafel.querySelectorAll('.wo-option').forEach(b => { b.disabled = true; });
                    knopf.classList.add('treffer');
                    rm.className = 'rueckmeldung gut';
                    rm.innerHTML = `✓ <strong></strong><br><span class="klein">${G.esc(o.de || '')}</span>`;
                    G.satz(rm.querySelector('strong'), o.text, { box: G.gramBox(rm), de: o.de });
                    ctx.sage(o.text);
                    // jetzt darf man nachlesen, was gesagt wurde – und die Tafel springt um
                    lautsprecher.aufdecken();
                    const neu = tafelNach(zustand, a);
                    if (neu) zeigeTafel(neu);
                    q('#danach').innerHTML = `<button class="knopf-haupt" id="weiter">${i + 1 < deck.length ? 'Nächste Durchsage' : 'Ergebnis'} <span>→</span></button>`;
                    q('#weiter').addEventListener('click', () => {
                        Stimmen.stop();
                        i++;
                        q('#balken-fuellung').style.width = (i / deck.length * 100) + '%';
                        if (i >= deck.length) ende(); else frage();
                    });
                    return;
                }
                fehlversuch = true;
                knopf.classList.add('daneben');
                knopf.disabled = true;
                rm.className = 'rueckmeldung schlecht';
                rm.innerHTML = Gorod.hinweisHtml(o.hinweis, o.text, o.de);
            }

            function ende() {
                const sterne = richtig >= 7 ? 3 : richtig >= 5 ? 2 : 1;
                ctx.stand.durchsagen_bestes = Math.max(ctx.stand.durchsagen_bestes || 0, richtig);
                ctx.speichern();
                lautsprecher.weg();
                q('#optionen').innerHTML = '';
                q('#rueckmeldung').className = 'rueckmeldung';
                q('#rueckmeldung').innerHTML = '';
                q('.wo-frage').classList.add('fertig');
                q('#frage').textContent = '';
                const weiter = ctx.modul.stufen[ctx.modul.stufen.indexOf(ctx.stufe) + 1];
                q('#danach').innerHTML = `
                  <div class="ergebnis">
                    <div class="sterne">${G.sterne(sterne)}</div>
                    <p><strong>${richtig} von ${deck.length}</strong> auf Anhieb verstanden.</p>
                    <div class="knopf-reihe">
                      <button class="knopf-zweit" id="nochmal-runde">↻ Nochmal</button>
                      ${weiter
                          ? `<button class="knopf-haupt" id="weiter-stufe">Weiter <span>→</span></button>`
                          : '<button class="knopf-haupt" id="karte">Zur Karte</button>'}
                    </div>
                  </div>`;
                q('#nochmal-runde').addEventListener('click', neueRunde);
                const karte = q('#karte');
                if (karte) karte.addEventListener('click', () => document.getElementById('zur-karte').click());
                const ws = q('#weiter-stufe');
                if (ws) ws.addEventListener('click', () => ctx.zuStufe(weiter));
                ctx.sage(sterne === 3 ? 'Отли́чно!' : 'Хорошо́!');
            }

            neueRunde();
            return () => {
                laufend = false;
                abbrechen();
                lautsprecher.ende();
                if (tafelEl) tafelEl.remove();
                if (raum) raum.aktion('tafel', { zustand: tafelStart(ds), neu: null });
            };
        }
    };
    Gorod.bausteine.durchsagen = baustein;
})();
