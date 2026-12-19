// Baustein „Gesund essen“ (Küche, Stufe zdorovye) – einfache Ernährungslehre auf einer grünen Kreidetafel.
//
// Startseite = Nährstoff-Tafel mit acht Übungsformen:
//   karten      die Nährstoffe als Karten (белки́ … кало́рии): Wozu? Worin? Beispiele
//   wahl        Vera fragt, man wählt (wozu, sortieren, worin, mnogo, sravni) – Rundenmaschine Gorod.wahlrunde aus vkus.js
//   teller      Höhepunkt: Lebensmittel auf den Teller legen, fünf Balken (Eiweiß, Kohlenhydrate, Fett, Vitamine, Ballaststoffe) füllen sich
//   tag         Tagesplan: Frühstück, Mittag, Abend – ein Gericht je Mahlzeit, die Balken zeigen den ganzen Tag
//
// Inhalt: ctx.inhalt.zdorovye (werkzeuge/kukhnya/zdorovye.py): naehrstoffe[], teller_werte{id → {ru, de, portion, w[E,K,F,V,B], tags}}, gericht_werte{…}, meter[], mangel{}, ueber{}, formen[].
// Teller-Aufgabe: regal[ids], regeln {min{E,K,F,V,B}, max{…}, ohne[tags], muss[tags]}, max (Dinge auf dem Teller), ohne_gruende{tag → {ru,de}}, danach, tipp, skala.
// Fortschritt: ctx.stand.zdorovye_sterne[<form>], ctx.stand.zdorovye_karten[] (gelesene Karten).
// 3D (ctx.raum3d): zeig {id} beim Auflegen/Karte, koechin {laune}; ohne 3D läuft alles unverändert.

(function () {
    const G = Gorod;
    const esc = G.esc;
    const MIX = ['E', 'K', 'F', 'V', 'B'];

    G.bausteine.zdorovye = {
        start(ctx) {
            const KU = G.kuche;
            const T = ctx.tafel;
            if (!KU || !G.wahlrunde) { T.innerHTML = '<p>Die Küchen-Bausteine (vkus.js) fehlen.</p>'; return; }
            const Z = ctx.inhalt.zdorovye;
            const WORT_IDS = new Set((ctx.inhalt.woerter || []).map(w => w.id));
            let laufend = true, lauf = null;
            T.classList.add('zd-tafel');

            const naechste = () => {
                const s = ctx.modul.stufen[ctx.modul.stufen.indexOf('zdorovye') + 1];
                return s ? { id: s, titel: (ctx.modul.stufen_titel || {})[s] || (G.STUFEN_TITEL || {})[s] || s } : null;
            };
            const beende = () => { if (lauf && lauf.stop) lauf.stop(); lauf = null; KU.aktion(ctx, 'zeig', null); };
            const zeigeDing = (id) => KU.aktion(ctx, 'zeig', WORT_IDS.has(id) ? { id } : null);

            // Kleine Nährwert-Anzeige (fünf Säulen) für Regal und Mahlzeiten
            const pips = (w) => `<span class="zd-pips" aria-hidden="true">${w.map((v, k) => `<i style="--h:${v};--c:${Z.meter[k].farbe}"></i>`).join('')}</span>`;

            // Fünf Balken (Zellen), die sich füllen; Ziel-Marken aus den Regeln
            function meterBauen(host, skala, regeln) {
                host.innerHTML = Z.meter.map((m, k) => {
                    const mn = (regeln.min || {})[m.k], mx = (regeln.max || {})[m.k];
                    const cells = Array.from({ length: skala }, (_, c) =>
                        `<i class="${mn !== undefined && c < mn ? 'soll' : ''}${mx !== undefined && c >= mx ? ' zuviel' : ''}" style="--d:${c * 28}ms"></i>`).join('');
                    return `<div class="zd-zeile" style="--mf:${m.farbe}" data-k="${m.k}">
                        <span class="zd-lab"><span class="ru">${esc(m.ru)}</span><small>${esc(m.de)}</small></span>
                        <span class="zd-zellen" style="--n:${skala}">${cells}</span>
                        <span class="zd-ziel">${mn !== undefined ? '≥ ' + mn : ''}${mx !== undefined ? '≤ ' + mx : ''}</span></div>`;
                }).join('');
                const zeilen = [...host.querySelectorAll('.zd-zeile')];
                return {
                    setze(werte) {
                        zeilen.forEach((z, k) => {
                            const v = werte[k];
                            z.querySelectorAll('.zd-zellen i').forEach((c, n) => c.classList.toggle('an', n < v));
                            const mn = (regeln.min || {})[MIX[k]], mx = (regeln.max || {})[MIX[k]];
                            z.classList.toggle('erfuellt', (mn !== undefined || mx !== undefined) && (mn === undefined || v >= mn) && (mx === undefined || v <= mx));
                            z.classList.toggle('uebervoll', mx !== undefined && v > mx);
                            z.dataset.v = v;
                        });
                    }
                };
            }
            const summe = (liste, tab) => liste.reduce((s, id) => s.map((x, k) => x + tab[id].w[k]), [0, 0, 0, 0, 0]);

            // Probleme gegen die Regeln: [{ru, de}]
            function probleme(werte, regeln, tags) {
                const p = [];
                MIX.forEach((kz, k) => {
                    const mn = (regeln.min || {})[kz], mx = (regeln.max || {})[kz];
                    if (mn !== undefined && werte[k] < mn) p.push(Z.mangel[kz]);
                    if (mx !== undefined && werte[k] > mx) p.push(Z.ueber[kz]);
                });
                (regeln.muss || []).forEach(m => { if (!tags.includes(m)) p.push(m === 'meat' ? { ru: 'Нет мя́са!', de: 'Kein Fleisch – das möchte Opa aber.' } : { ru: 'Чего́-то нет!', de: 'Etwas fehlt noch.' }); });
                return p;
            }

            // ---------- Startseite: die Nährstoff-Tafel
            function menue() {
                beende();
                KU.laune(ctx, 'ok');
                const stern = ctx.stand.zdorovye_sterne || {};
                const nx = naechste();
                T.innerHTML = `<div class="zd zd-menue">
                  <header class="tafel-kopf"><h2>${esc(Z.titel)}</h2><p>${esc(Z.text)}</p></header>
                  <div class="zd-vera"><div class="zd-vera-bild">${KU.vera()}</div>
                    <div class="zd-blase"><span class="ru" id="zd-gruss"></span><button class="zd-hoer" type="button" title="Anhören">🔊</button></div></div>
                  <div class="gram-box" id="zd-gruss-box" hidden></div>
                  <div class="zd-reihen">${Z.formen.map((f, n) => `
                    <button class="zd-feld" type="button" data-id="${f.id}" title="${esc(f.text)}" style="--fc:${['#c8553d', '#d98a2b', '#e2c14d', '#4f9d52', '#6f86ad', '#8c6a3f', '#3f8fd0', '#e0762e'][n % 8]}">
                      <span class="zd-kreis">${KU.bild(f.symbol)}</span>
                      <span class="zd-fname"><span class="ru">${esc(f.titel_ru)}</span><small>${esc(f.titel_de)}</small></span>
                      ${KU.sterneHtml(f.art === 'karten' ? kartenSterne(f) : (stern[f.id] || 0))}
                    </button>`).join('')}</div>
                  ${nx ? `<div class="knopf-reihe zd-weiter"><button class="knopf-zweit" id="zd-naechste" type="button">Weiter: ${esc(nx.titel)} <span>→</span></button></div>` : ''}
                </div>`;
                G.satz(T.querySelector('#zd-gruss'), Z.vera.ru, { box: T.querySelector('#zd-gruss-box'), de: Z.vera.de });
                T.querySelector('.zd-hoer').addEventListener('click', () => KU.sprich(ctx, Z.vera.ru));
                T.querySelectorAll('.zd-feld').forEach(b => b.addEventListener('click', () => oeffne(Z.formen.find(f => f.id === b.dataset.id))));
                const n = T.querySelector('#zd-naechste');
                if (n) n.addEventListener('click', () => ctx.zuStufe(nx.id));
            }

            function oeffne(f) {
                beende();
                if (f.art === 'karten') karten(f);
                else if (f.art === 'wahl') {
                    T.innerHTML = '<div class="zd zd-runde"></div>';
                    const nx = naechste();
                    lauf = G.wahlrunde(ctx, { wurzel: T.firstChild, form: f, stand: 'zdorovye_sterne', zurueck: menue, weiter: nx ? { titel: nx.titel, los: () => ctx.zuStufe(nx.id) } : null });
                } else if (f.art === 'teller') teller(f);
                else if (f.art === 'tag') tag(f);
            }

            // ---------- Nährstoff-Karten
            const kartenSterne = (f) => {
                const n = (ctx.stand.zdorovye_karten || []).length;
                return n >= Z.naehrstoffe.length ? 3 : n >= 5 ? 2 : n >= 2 ? 1 : 0;
            };
            function karten(f) {
                const N = Z.naehrstoffe;
                const gelesen = new Set(ctx.stand.zdorovye_karten || []);
                let jetzt = -1;
                T.innerHTML = `<div class="zd zd-karten">
                  ${KU.kopf(f.titel_ru, f.titel_de, '<span id="zd-zaehl"></span>')}
                  <div class="balken wk-balken"><div class="wk-balken-f" id="zd-balken"></div></div>
                  <div class="zd-kartengitter">${N.map(n => `<button class="zd-nk" type="button" data-id="${n.id}" style="--nf:${n.farbe}" title="${esc(n.de)}">
                      <span class="zd-nk-kreis">${KU.glyph(n.symbol)}</span><span class="zd-nk-ru ru">${esc(n.ru)}</span></button>`).join('')}</div>
                  <div class="zd-detail" id="zd-detail"><div class="zd-leer"><p>Tippe auf eine Karte: Was ist das, wozu braucht man es, worin steckt es?</p></div></div>
                  <div class="gram-box" id="zd-box" hidden></div>
                </div>`;
                T.querySelector('.ku-zurueck').addEventListener('click', menue);
                const D = T.querySelector('#zd-detail');
                const zaehle = () => {
                    T.querySelector('#zd-zaehl').textContent = `${gelesen.size} / ${N.length}`;
                    T.querySelector('#zd-balken').style.width = (gelesen.size / N.length * 100) + '%';
                };
                function zeige(k) {
                    jetzt = (k + N.length) % N.length;
                    const n = N[jetzt];
                    gelesen.add(n.id);
                    ctx.stand.zdorovye_karten = [...gelesen]; ctx.speichern();
                    T.querySelectorAll('.zd-nk').forEach(b => { b.classList.toggle('jetzt', b.dataset.id === n.id); if (b.dataset.id === n.id) b.classList.add('gelesen'); });
                    D.innerHTML = `<div class="zd-karte" style="--nf:${n.farbe}">
                        <button class="zd-pfeil l" type="button" aria-label="Vorige">‹</button><button class="zd-pfeil r" type="button" aria-label="Nächste">›</button>
                        <div class="zd-karte-kopf"><span class="zd-gross-kreis">${KU.glyph(n.symbol)}</span>
                          <div><div class="zd-name ru" id="zd-name"></div><div class="gb-ueb zd-ueb">${esc(n.de)}</div></div></div>
                        <div class="zd-satzblock"><small>Wozu?</small><div class="ru" id="zd-wozu"></div><div class="zd-de">${esc(n.wozu.de)}</div></div>
                        <div class="zd-satzblock"><small>Worin?</small><div class="ru" id="zd-worin"></div><div class="zd-de">${esc(n.worin.de)}</div>
                          <div class="zd-bsp">${n.bsp.map(b => `<span class="zd-bsp-teller">${KU.bild(b)}<small>${esc(((Z.teller_werte[b] || Z.lebensmittel[b] || {}).de) || '')}</small></span>`).join('')}</div></div>
                      </div>`;
                    const box = T.querySelector('#zd-box');
                    G.satz(D.querySelector('#zd-name'), n.ru, { box, de: n.de });
                    G.satz(D.querySelector('#zd-wozu'), n.wozu.ru, { box, de: n.wozu.de });
                    G.satz(D.querySelector('#zd-worin'), n.worin.ru, { box, de: n.worin.de });
                    D.querySelector('.l').addEventListener('click', () => zeige(jetzt - 1));
                    D.querySelector('.r').addEventListener('click', () => zeige(jetzt + 1));
                    zeigeDing(n.bsp[0]);
                    KU.laune(ctx, 'froh');
                    KU.sprich(ctx, `${n.ru}. ${n.wozu.ru} ${n.worin.ru}`);
                    zaehle();
                    if (gelesen.size === N.length) KU.sterneBest(ctx, 'zdorovye_sterne', f.id, 3);
                }
                T.querySelectorAll('.zd-nk').forEach(b => b.addEventListener('click', () => zeige(N.findIndex(n => n.id === b.dataset.id))));
                zaehle();
            }

            // ---------- Teller zusammenstellen
            function teller(f) {
                const aufgaben = G.mischen(f.aufgaben).slice(0, f.runde || 4);
                const TW = Z.teller_werte;
                let i = 0, punkte = 0, t = null, platte = [], versuche = 0, unerlaubt = 0, gesperrt = false, tipps = 0;
                const POS = { 1: [[50, 52]], 2: [[33, 54], [67, 48]], 3: [[50, 27], [29, 66], [71, 66]], 4: [[31, 31], [69, 31], [31, 69], [69, 69]], 5: [[50, 22], [24, 43], [76, 43], [33, 76], [67, 76]] };
                const GROESSE = { 1: 58, 2: 46, 3: 40, 4: 36, 5: 32 };
                T.innerHTML = `<div class="zd zd-teller"><div class="zd-kopfzone"></div><div class="zd-arbeit"></div><div class="zd-ende"></div></div>`;
                const W = T.querySelector('.zd-arbeit'), q = (s) => W.querySelector(s);
                T.querySelector('.zd-kopfzone').innerHTML = KU.kopf(f.titel_ru, f.titel_de, '<span id="zd-zaehl"></span>') + '<div class="balken wk-balken"><div class="wk-balken-f" id="zd-balken"></div></div>';
                T.querySelector('.ku-zurueck').addEventListener('click', menue);
                let anzeige = null;

                function aufgabe() {
                    t = aufgaben[i]; platte = []; versuche = 0; unerlaubt = 0; gesperrt = false; tipps = 0;
                    T.querySelector('#zd-zaehl').textContent = `${i + 1} / ${aufgaben.length}`;
                    T.querySelector('#zd-balken').style.width = (i / aufgaben.length * 100) + '%';
                    W.innerHTML = `
                      <div class="zd-auftrag"><div class="zd-vera-bild klein">${KU.vera()}</div>
                        <div class="zd-sprech"><div class="zd-aufg-titel ru">${esc(t.titel.ru)}</div>
                          <div class="zd-person"><span class="ru" id="zd-person"></span></div>
                          <div class="gb-ueb zd-ueb">${esc(t.person.de)}</div></div></div>
                      <div class="gram-box" id="zd-pbox" hidden></div>
                      <div class="zd-buehne">
                        <div class="zd-platte" id="zd-platte"><div class="zd-platte-grund"></div><div class="zd-leer-hinweis">Таре́лка пуста́<small>Der Teller ist leer</small></div></div>
                        <div class="zd-meter" id="zd-meter"></div>
                      </div>
                      <div class="zd-regal-titel">Im Regal <small>(tippen = auf den Teller / wieder herunter)</small></div>
                      <div class="zd-regal" id="zd-regal">${t.regal.map(id => `<button class="zd-ware" type="button" data-id="${id}" title="${esc(TW[id].de)} – ${esc(TW[id].portion)}">
                          ${KU.bild(id)}<span class="ru">${esc(TW[id].ru)}</span><small>${esc(TW[id].de)}</small>${pips(TW[id].w)}</button>`).join('')}</div>
                      <div class="zd-legende">${Z.meter.map(m => `<span style="--mf:${m.farbe}"><i></i>${esc(m.de)}</span>`).join('')}</div>
                      <div class="zd-knoepfe">
                        <button class="hilfe-knopf zd-tipp" type="button">💡 Tipp</button>
                        <button class="hilfe-knopf zd-leeren" type="button">Teller leeren</button>
                        <button class="knopf-haupt zd-probe" type="button">Ве́ра, попро́буй! <span>→</span></button>
                      </div>
                      <div class="hinweis-karte zd-tippkarte" hidden></div>
                      <div class="rueckmeldung zd-rm"></div>`;
                    G.satz(q('#zd-person'), t.person.ru, { box: q('#zd-pbox'), de: t.person.de });
                    anzeige = meterBauen(q('#zd-meter'), t.skala || 10, t.regeln);
                    anzeige.setze([0, 0, 0, 0, 0]);
                    q('#zd-regal').querySelectorAll('.zd-ware').forEach(b => b.addEventListener('click', () => lege(b.dataset.id, b)));
                    q('.zd-tipp').addEventListener('click', tipp);
                    q('.zd-leeren').addEventListener('click', leeren);
                    q('.zd-probe').addEventListener('click', probiere);
                    KU.aktion(ctx, 'zeig', null);
                    KU.laune(ctx, 'denkt');
                    KU.sprich(ctx, t.person.ru);
                }

                function zeichne() {
                    const host = q('#zd-platte');
                    const n = platte.length, pos = POS[n] || [], gr = GROESSE[n] || 30;
                    host.querySelector('.zd-leer-hinweis').hidden = n > 0;
                    // vorhandene Dinge verschieben, neue anlegen, fehlende entfernen
                    const da = new Map([...host.querySelectorAll('.zd-ding')].map(e => [e.dataset.id, e]));
                    da.forEach((e, id) => { if (!platte.includes(id)) { e.classList.add('weg'); setTimeout(() => e.remove(), 260); da.delete(id); } });
                    platte.forEach((id, k) => {
                        let e = da.get(id);
                        if (!e) {
                            e = document.createElement('button');
                            e.type = 'button'; e.className = 'zd-ding neu'; e.dataset.id = id; e.title = TW[id].de + ' – antippen = wieder herunternehmen';
                            e.innerHTML = KU.bild(id);
                            e.addEventListener('click', () => entferne(id));
                            host.appendChild(e);
                        }
                        e.style.left = pos[k][0] + '%'; e.style.top = pos[k][1] + '%'; e.style.width = e.style.height = gr + '%';
                    });
                    q('#zd-regal').querySelectorAll('.zd-ware').forEach(b => b.classList.toggle('liegt', platte.includes(b.dataset.id)));
                    anzeige.setze(summe(platte, TW));
                }

                const meldung = (art, ru, de) => {
                    const rm = q('.zd-rm');
                    rm.className = 'rueckmeldung zd-rm ' + art;
                    rm.innerHTML = `<div class="zd-fehl">${ru ? `<span class="ru">${esc(ru)}</span>` : ''}<b>${esc(de)}</b></div>`;
                    rm.classList.remove('wackel'); void rm.offsetWidth; rm.classList.add('wackel');
                };

                function lege(id, btn) {
                    if (gesperrt) return;
                    if (platte.includes(id)) return entferne(id);
                    const tags = TW[id].tags;
                    const verbot = (t.regeln.ohne || []).find(x => tags.includes(x));
                    if (verbot) {
                        unerlaubt++;
                        btn.classList.add('nein'); setTimeout(() => btn.classList.remove('nein'), 700);
                        const g = t.ohne_gruende[verbot] || (Z.gruende || {})[verbot] || { ru: 'Нельзя́!', de: 'Das geht nicht.' };
                        meldung('schlecht', g.ru, g.de);
                        KU.laune(ctx, 'nein'); KU.sprich(ctx, g.ru);
                        return;
                    }
                    if (platte.length >= t.max) {
                        btn.classList.add('nein'); setTimeout(() => btn.classList.remove('nein'), 700);
                        meldung('schlecht', 'Таре́лка по́лная!', `Der Teller ist voll (höchstens ${t.max} Dinge). Nimm erst etwas herunter.`);
                        return;
                    }
                    platte.push(id);
                    q('.zd-rm').className = 'rueckmeldung zd-rm'; q('.zd-rm').innerHTML = '';
                    zeigeDing(id);
                    zeichne();
                }
                function entferne(id) {
                    if (gesperrt) return;
                    platte = platte.filter(x => x !== id);
                    zeichne();
                }
                function leeren() { if (gesperrt) return; platte = []; zeichne(); q('.zd-rm').className = 'rueckmeldung zd-rm'; q('.zd-rm').innerHTML = ''; }

                function tipp() {
                    if (gesperrt) return;
                    tipps++;
                    const k = q('.zd-tippkarte');
                    k.hidden = false; k.textContent = '💡 ' + (t.tipp || 'Schau dir die Balken an.');
                    k.classList.remove('auf'); void k.offsetWidth; k.classList.add('auf');
                    q('.zd-tipp').classList.add('benutzt');
                }

                function probiere() {
                    if (gesperrt) return;
                    const werte = summe(platte, TW);
                    const tags = platte.flatMap(id => TW[id].tags);
                    versuche++;
                    const p = platte.length < 2 ? [{ ru: 'Ма́ло еды́!', de: 'Zu wenig auf dem Teller – nimm mehr Dinge.' }] : probleme(werte, t.regeln, tags);
                    const rm = q('.zd-rm');
                    if (p.length) {
                        rm.className = 'rueckmeldung zd-rm schlecht';
                        rm.innerHTML = `<div class="zd-vera-zeile"><div class="zd-vera-bild klein">${KU.vera()}</div><div class="zd-rm-liste">${p.map(x => `<div class="zd-fehl"><span class="ru">${esc(x.ru)}</span><b>${esc(x.de)}</b></div>`).join('')}</div></div>
                          <div class="klein">Schau auf die Balken: Bis zur Markierung füllen oder darunter bleiben.</div>`;
                        rm.classList.remove('wackel'); void rm.offsetWidth; rm.classList.add('wackel');
                        KU.laune(ctx, 'nein'); KU.sprich(ctx, p[0].ru);
                        return;
                    }
                    gesperrt = true;
                    punkte += (versuche === 1 && unerlaubt === 0 && !tipps) ? 2 : 1;
                    rm.className = 'rueckmeldung zd-rm gut';
                    rm.innerHTML = `<div class="zd-vera-zeile"><div class="zd-vera-bild klein">${KU.vera()}</div><div class="zd-rm-liste">
                        <div class="gb-ueb wk-ueb">${esc(t.danach.de)}</div><div class="wk-danach"><span class="ru"></span></div></div></div>
                      <div class="knopf-reihe wk-weiter-reihe"><button class="knopf-haupt" id="zd-weiter" type="button">${i + 1 >= aufgaben.length ? 'Ergebnis' : 'Weiter'} <span>→</span></button></div>`;
                    G.satz(rm.querySelector('.wk-danach .ru'), t.danach.ru, { box: G.gramBox(rm), de: t.danach.de });
                    rm.querySelector('#zd-weiter').addEventListener('click', () => { i++; if (i >= aufgaben.length) ende(); else aufgabe(); });
                    q('#zd-platte').classList.add('fertig');
                    q('#zd-meter').classList.add('fertig');
                    KU.laune(ctx, 'froh'); KU.sprich(ctx, t.danach.ru);
                }

                function ende() {
                    const n = aufgaben.length, max = n * 2;
                    const sterne = punkte >= max * 0.85 ? 3 : punkte >= max * 0.6 ? 2 : 1;
                    const bisher = (ctx.stand.zdorovye_sterne || {})[f.id] || 0;
                    KU.sterneBest(ctx, 'zdorovye_sterne', f.id, sterne);
                    W.hidden = true; T.querySelector('#zd-balken').style.width = '100%';
                    KU.aktion(ctx, 'zeig', null); KU.laune(ctx, 'froh');
                    T.querySelector('.zd-ende').innerHTML = `<div class="ergebnis wk-ergebnis"><div class="sterne">${G.sterne(sterne)}</div>
                      <p><strong>${aufgaben.length} Teller</strong> gefüllt – ${punkte >= max ? 'alle auf Anhieb!' : `${punkte} von ${max} Punkten.`}</p>
                      ${bisher > sterne ? `<p class="klein">Bestes Ergebnis bisher: ${bisher} von 3 Sternen</p>` : ''}
                      <div class="knopf-reihe wk-ende-knoepfe"><button class="knopf-zweit" id="zd-nochmal" type="button">↻ Noch eine Runde</button><button class="knopf-zweit" id="zd-uebersicht" type="button">Übersicht</button></div></div>`;
                    T.querySelector('#zd-nochmal').addEventListener('click', () => teller(f));
                    T.querySelector('#zd-uebersicht').addEventListener('click', menue);
                    KU.sprich(ctx, sterne === 3 ? 'Отли́чно!' : 'Хорошо́!');
                }
                aufgabe();
            }

            // ---------- Tagesplan
            function tag(f) {
                const aufgaben = G.mischen(f.aufgaben);
                const GW = Z.gericht_werte;
                let i = 0, punkte = 0, t = null, wahl = {}, versuche = 0, gesperrt = false;
                T.innerHTML = `<div class="zd zd-tag"><div class="zd-kopfzone"></div><div class="zd-arbeit"></div><div class="zd-ende"></div></div>`;
                const W = T.querySelector('.zd-arbeit'), q = (s) => W.querySelector(s);
                T.querySelector('.zd-kopfzone').innerHTML = KU.kopf(f.titel_ru, f.titel_de, '<span id="zd-zaehl"></span>') + '<div class="balken wk-balken"><div class="wk-balken-f" id="zd-balken"></div></div>';
                T.querySelector('.ku-zurueck').addEventListener('click', menue);
                let anzeige = null;

                function aufgabe() {
                    t = aufgaben[i]; wahl = {}; versuche = 0; gesperrt = false;
                    T.querySelector('#zd-zaehl').textContent = `${i + 1} / ${aufgaben.length}`;
                    T.querySelector('#zd-balken').style.width = (i / aufgaben.length * 100) + '%';
                    const ohne = t.regeln.ohne || [];
                    W.innerHTML = `
                      <div class="zd-auftrag"><div class="zd-vera-bild klein">${KU.vera()}</div>
                        <div class="zd-sprech"><div class="zd-aufg-titel ru">${esc(t.titel.ru)}</div>
                          <div class="zd-person"><span class="ru" id="zd-person"></span></div>
                          <div class="gb-ueb zd-ueb">${esc(t.person.de)}</div></div></div>
                      <div class="gram-box" id="zd-pbox" hidden></div>
                      <div class="zd-tagmeter" id="zd-meter"></div>
                      <div class="zd-tagplan">${Z.tag_slots.map(s => `
                        <div class="zd-slot" data-s="${s.id}"><div class="zd-slot-kopf"><span class="ru">${esc(s.ru)}</span><small>${esc(s.de)}</small></div>
                          <div class="zd-gerichte">${t.slots[s.id].map(g => {
                              const verbot = ohne.find(x => GW[g].tags.includes(x));
                              return `<button class="zd-gericht${verbot ? ' fleisch' : ''}" type="button" data-s="${s.id}" data-g="${g}" title="${esc(GW[g].de)}">
                                ${KU.bild(GW[g].bild)}<span class="zd-gtext"><span class="ru">${esc(GW[g].ru)}</span><small>${esc(GW[g].de)}</small></span>${pips(GW[g].w)}</button>`;
                          }).join('')}</div></div>`).join('')}</div>
                      <div class="zd-legende">${Z.meter.map(m => `<span style="--mf:${m.farbe}"><i></i>${esc(m.de)}</span>`).join('')}</div>
                      <div class="zd-knoepfe"><button class="hilfe-knopf zd-tipp" type="button">💡 Tipp</button>
                        <button class="knopf-haupt zd-probe" type="button">Ве́ра, попро́буй! <span>→</span></button></div>
                      <div class="hinweis-karte zd-tippkarte" hidden></div>
                      <div class="rueckmeldung zd-rm"></div>`;
                    G.satz(q('#zd-person'), t.person.ru, { box: q('#zd-pbox'), de: t.person.de });
                    anzeige = meterBauen(q('#zd-meter'), t.skala || 9, t.regeln);
                    anzeige.setze([0, 0, 0, 0, 0]);
                    W.querySelectorAll('.zd-gericht').forEach(b => b.addEventListener('click', () => nimm(b)));
                    q('.zd-tipp').addEventListener('click', () => { const k = q('.zd-tippkarte'); k.hidden = false; k.textContent = '💡 ' + t.tipp; k.classList.remove('auf'); void k.offsetWidth; k.classList.add('auf'); });
                    q('.zd-probe').addEventListener('click', probiere);
                    KU.aktion(ctx, 'zeig', null); KU.laune(ctx, 'denkt'); KU.sprich(ctx, t.person.ru);
                }

                function aktualisiere() {
                    W.querySelectorAll('.zd-gericht').forEach(b => b.classList.toggle('gewaehlt', wahl[b.dataset.s] === b.dataset.g));
                    const ids = Object.values(wahl);
                    anzeige.setze(ids.reduce((s, g) => s.map((x, k) => x + GW[g].w[k]), [0, 0, 0, 0, 0]));
                }
                function nimm(b) {
                    if (gesperrt) return;
                    const s = b.dataset.s, g = b.dataset.g;
                    const ohne = t.regeln.ohne || [];
                    const verbot = ohne.find(x => GW[g].tags.includes(x));
                    if (verbot) {
                        b.classList.add('nein'); setTimeout(() => b.classList.remove('nein'), 700);
                        const gr = t.ohne_gruende[verbot] || { ru: 'Нельзя́!', de: 'Das geht nicht.' };
                        const rm = q('.zd-rm'); rm.className = 'rueckmeldung zd-rm schlecht wackel';
                        rm.innerHTML = `<div class="zd-fehl"><span class="ru">${esc(gr.ru)}</span><b>${esc(gr.de)}</b></div>`;
                        KU.laune(ctx, 'nein'); KU.sprich(ctx, gr.ru);
                        return;
                    }
                    wahl[s] = wahl[s] === g ? undefined : g;
                    if (wahl[s] === undefined) delete wahl[s];
                    q('.zd-rm').className = 'rueckmeldung zd-rm'; q('.zd-rm').innerHTML = '';
                    aktualisiere();
                }
                function probiere() {
                    if (gesperrt) return;
                    const rm = q('.zd-rm');
                    const slots = Z.tag_slots;
                    if (slots.some(s => !wahl[s.id])) {
                        rm.className = 'rueckmeldung zd-rm schlecht wackel';
                        rm.innerHTML = '<div class="zd-fehl"><span class="ru">Ещё не всё!</span><b>Wähle zu jeder Mahlzeit ein Gericht.</b></div>';
                        return;
                    }
                    versuche++;
                    const ids = Object.values(wahl);
                    const werte = ids.reduce((s, g) => s.map((x, k) => x + GW[g].w[k]), [0, 0, 0, 0, 0]);
                    const p = probleme(werte, t.regeln, ids.flatMap(g => GW[g].tags));
                    if (p.length) {
                        rm.className = 'rueckmeldung zd-rm schlecht wackel';
                        rm.innerHTML = `<div class="zd-vera-zeile"><div class="zd-vera-bild klein">${KU.vera()}</div><div class="zd-rm-liste">${p.map(x => `<div class="zd-fehl"><span class="ru">${esc(x.ru)}</span><b>${esc(x.de)}</b></div>`).join('')}</div></div>
                          <div class="klein">Tausche ein Gericht aus, bis die Balken die Markierung erreichen.</div>`;
                        KU.laune(ctx, 'nein'); KU.sprich(ctx, p[0].ru);
                        return;
                    }
                    gesperrt = true;
                    punkte += versuche === 1 ? 2 : 1;
                    rm.className = 'rueckmeldung zd-rm gut';
                    rm.innerHTML = `<div class="zd-vera-zeile"><div class="zd-vera-bild klein">${KU.vera()}</div><div class="zd-rm-liste">
                        <div class="gb-ueb wk-ueb">${esc(t.danach.de)}</div><div class="wk-danach"><span class="ru"></span></div></div></div>
                      <div class="knopf-reihe wk-weiter-reihe"><button class="knopf-haupt" id="zd-weiter" type="button">${i + 1 >= aufgaben.length ? 'Ergebnis' : 'Weiter'} <span>→</span></button></div>`;
                    G.satz(rm.querySelector('.wk-danach .ru'), t.danach.ru, { box: G.gramBox(rm), de: t.danach.de });
                    rm.querySelector('#zd-weiter').addEventListener('click', () => { i++; if (i >= aufgaben.length) ende(); else aufgabe(); });
                    q('#zd-meter').classList.add('fertig');
                    KU.laune(ctx, 'froh'); KU.sprich(ctx, t.danach.ru);
                }
                function ende() {
                    const n = aufgaben.length, max = n * 2;
                    const sterne = punkte >= max * 0.85 ? 3 : punkte >= max * 0.6 ? 2 : 1;
                    const bisher = (ctx.stand.zdorovye_sterne || {})[f.id] || 0;
                    KU.sterneBest(ctx, 'zdorovye_sterne', f.id, sterne);
                    W.hidden = true; T.querySelector('#zd-balken').style.width = '100%';
                    KU.laune(ctx, 'froh');
                    const nx = naechste();
                    T.querySelector('.zd-ende').innerHTML = `<div class="ergebnis wk-ergebnis"><div class="sterne">${G.sterne(sterne)}</div>
                      <p><strong>${n} Tage</strong> geplant – ${punkte >= max ? 'alle auf Anhieb!' : `${punkte} von ${max} Punkten.`}</p>
                      ${bisher > sterne ? `<p class="klein">Bestes Ergebnis bisher: ${bisher} von 3 Sternen</p>` : ''}
                      <div class="knopf-reihe wk-ende-knoepfe"><button class="knopf-zweit" id="zd-nochmal" type="button">↻ Noch einmal</button><button class="knopf-zweit" id="zd-uebersicht" type="button">Übersicht</button>
                      ${nx ? `<button class="knopf-haupt" id="zd-naechste2" type="button">Weiter: ${esc(nx.titel)} <span>→</span></button>` : ''}</div></div>`;
                    T.querySelector('#zd-nochmal').addEventListener('click', () => tag(f));
                    T.querySelector('#zd-uebersicht').addEventListener('click', menue);
                    const n2 = T.querySelector('#zd-naechste2'); if (n2) n2.addEventListener('click', () => ctx.zuStufe(nx.id));
                    KU.sprich(ctx, sterne === 3 ? 'Отли́чно!' : 'Хорошо́!');
                }
                aufgabe();
            }

            menue();
            return () => { laufend = false; beende(); T.classList.remove('zd-tafel'); KU.laune(ctx, 'ok'); };
        }
    };
})();
