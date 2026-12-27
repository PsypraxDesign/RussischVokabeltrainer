// Baustein „Auftrag“ (Zug: Platz finden, Gepäck verstauen; Mode: Wer ist das?, Aufräumen)
// Ein russischer Satz wird vorgelesen („Ваш ваго́н – седьмо́й, ме́сто пя́тое.“), man geht durch den Zug
// und tippt das Ziel an (Liege, Sitz, Gepäckablage, Haken …). Ziele sind Klickflächen mit id „ziel-…“
// (3D-Raum: k.ziel, Bild: <g class="hotspot ziel">); sie zählen nur in dieser Stufe (ziele: true).
//
// Nutzt aus inhalt.json: auftrag { ziele{ <id>: {ru, de} }, <stufe>{ titel, text, runde, aufgaben[] } }
// Aufgabe: id, ru, de, ziel, karte? { poezd, wagen, mesto, klasse, ziel_ort } (nur platz: Fahrkarte als Hilfe),
//          ding? (verstauen: Text; poryadok: { wort, art, farbe } = das Kleidungsstück in der Hand),
//          danach? { ru, de }, hinweis, falsch? { wagen, seite, hoehe, <ziel-id> }
// Damenmode „kto“ (Wer ist das?): eine Person antippen, Ziele ziel-k-<id>, nur diese sind aktiv (ohne ziel_muster).
// Herrenmode „poryadok“ (Aufräumen): „Пове́сьте пальто́ на ве́шалку.“ – der Ort wird angetippt; in der Tafel zeigt eine
// kleine Zeichnung (Gorod.kleidung.symbol aus naryad.js), was man in der Hand hält.
// Falsch getippt: Name des Angetippten + Erklärung. Bei „platz“ erkennt der Baustein aus der id
// (ziel-m<wagen>-<nr>: ungerade = unten, gerade = oben; Wagen 9 Sitze, Wagen 5 nur unten) selbst, ob der Wagen,
// die Höhe (richtiges Abteil, aber unten/oben vertauscht) oder die Seite nicht stimmt; falsch[<ziel-id>] geht vor.
// 3D-Raum: ctx.raum3d.aktion('platz' | 'verstauen' | 'poryadok', { ziel, ding }) beim Treffer; null räumt ab.
//          poryadok meldet zu Beginn jeder Aufgabe außerdem { hand: ding }. „kto“ braucht keine Raum-Aktion.
// Küche (module/kukhnya): „produkty“ (Zutaten holen, Ziele ziel-z-<wort>) und „stol“ (Tisch decken, Ziele ziel-t-<ort>).
//   Aufgabe: schwer? (1–4, die Runde steigt an), dann? { ziel, ru, de, hinweis, falsch? } = zweiter Teil „… und dann …“ (erst nach dem ersten Treffer),
//            stol: ding { wort } = das Ding in der Hand (Tafel zeigt Gorod.speise(wort)).
//            folgen? [[aufgaben-id, …], …] = feste Abläufe (Mittagstisch, Teetisch) statt gemischter Runde; sie wechseln sich ab.
//   produkty: nach Hilfe (Tipp, Übersetzung, Hinführen) zeigt die Tafel ein Bild des Gesuchten, nach dem Treffer, was Wera in der Hand hält.
//   3D-Raum: produkty → raum3d.aktion('zeig', { id: <wort> }) (null = Hände leer), stol → raum3d.aktion('tisch', { ziel, ding: <wort> }) (null = abräumen).
//   Gezeichnetes Bild: stol blendet die Gruppe #tisch-detail (Tischplatte von oben) ein und legt das Ding als kleines Bild auf die Zone.
// Bestes Ergebnis: ctx.stand.auftrag_bestes[<stufe>] (ctx.stand gehört schon zum Modul).

(function () {
    const PLATZ = /^ziel-m(\d+)-(\d+)$/;

    // Wagen und Platz aus der Ziel-id; hoehe: 'unten' | 'oben' | null (Wagen 9: Sitze, Wagen 5: nur untere Liegen)
    function platzVon(id) {
        const m = PLATZ.exec(id || '');
        if (!m) return null;
        const wagen = +m[1], nr = +m[2];
        const hoehe = wagen === 9 || wagen === 5 ? null : (nr % 2 ? 'unten' : 'oben');
        // Paar = Liegen übereinander (4n−3/4n−2 Ostseite, 4n−1/4n Westseite; Seitenplätze 49–54: je zwei)
        const paar = nr >= 49 ? 'seite' + Math.ceil((nr - 48) / 2) : Math.ceil(nr / 2);
        return { wagen, nr, hoehe, paar };
    }

    function erklaerung(stufe, a, getippt) {
        const f = a.falsch || {};
        if (f[getippt]) return f[getippt];
        if (stufe === 'platz') {
            const z = platzVon(a.ziel), g = platzVon(getippt);
            if (z && g) {
                if (g.wagen !== z.wagen && f.wagen) return f.wagen;
                if (g.wagen === z.wagen && z.hoehe && g.hoehe && g.hoehe !== z.hoehe && g.paar === z.paar && f.hoehe) return f.hoehe;
                if (g.wagen === z.wagen && f.seite) return f.seite;
            }
        }
        return a.hinweis || '';
    }

    function auftrag(ctx) {
        const G = Gorod;
        const stufe = ctx.stufe;
        const A = ctx.inhalt.auftrag;
        const S = A[stufe];
        const q = (s) => ctx.tafel.querySelector(s);
        const nameVon = (id) => (A.ziele && A.ziele[id]) || null;
        let deck = [], i = 0, richtig = 0, fehler = 0, hilfe = false, tipps = 0, gesperrt = false, laufend = true, letzte = [], zaehlt = false;

        // Nur die Ziele DIESER Stufe sind aktiv: ziel_muster (Regex) oder, ohne Muster, alle Ziele der Aufgaben samt falsch-Schlüsseln
        const alleZiele = Object.keys(A.ziele || {});
        const aktive = S.ziel_muster ? alleZiele.filter(id => new RegExp(S.ziel_muster).test(id))
            : stufe === 'kto' ? alleZiele.filter(id => /^ziel-k-/.test(id))                // alle Personen, nicht nur die der Aufgaben
            : stufe === 'poryadok' ? alleZiele.filter(id => !/^ziel-(k-|m\d)/.test(id))    // alle Orte zum Aufräumen
            : [...new Set(S.aufgaben.flatMap(a => [a.ziel, ...Object.keys(a.falsch || {}).filter(k => /^ziel-/.test(k))]))];
        ctx.zieleSetzen(aktive);
        const wortVon = (ziel) => String(ziel || '').replace(/^ziel-z-/, '');       // produkty: ziel-z-<wort>
        const aktion = (daten) => {
            if (stufe === 'stol') svgTisch(daten);
            if (ctx.raum3d && stufe !== 'kto') {
                let name = stufe, d = daten;
                if (stufe === 'produkty') { name = 'zeig'; d = daten && daten.ziel ? { id: wortVon(daten.ziel) } : null; }
                else if (stufe === 'stol') { name = 'tisch'; d = daten && daten.ziel ? { ziel: daten.ziel, ding: daten.ding && daten.ding.wort } : null; }
                try { ctx.raum3d.aktion(name, d); } catch (e) { /* Raum ohne Aktion */ }
            }
        };
        const T = {                                                    // Texte, die je Stufe anders heißen
            ergebnis: stufe === 'poryadok' ? 'auf Anhieb richtig aufgeräumt' : stufe === 'stol' ? 'auf Anhieb richtig gedeckt' : 'auf Anhieb gefunden',
            hin: stufe === 'kto' ? 'Hingehen und zeigen, wer es ist (zählt als Hilfe)'
                : stufe === 'stol' ? 'Hingehen und zeigen, wohin es gehört (zählt als Hilfe)' : 'Hingehen und zeigen, wo es ist (zählt als Hilfe)'
        };

        // Küche, gezeichnetes Bild: Tischplatte von oben (nur in „Tisch decken“) und die Dinge, die man abgelegt hat
        const svgEl = ctx.svg && ctx.svg.getElementById ? ctx.svg : null;
        const tischBild = svgEl && stufe === 'stol' ? svgEl.getElementById('tisch-detail') : null;
        let abgelegt = {};
        if (tischBild) tischBild.removeAttribute('display');
        function svgTisch(daten) {
            if (!tischBild) return;
            if (daten === null) abgelegt = {};                                             // abräumen
            else if (daten && daten.ziel && daten.ding && svgEl.getElementById(daten.ziel)) abgelegt[daten.ziel] = (abgelegt[daten.ziel] || []).concat([daten.ding.wort]);
            else return;
            tischBild.querySelectorAll('.tisch-ding').forEach(e => e.remove());
            Object.keys(abgelegt).forEach(zid => {
                const zone = svgEl.getElementById(zid);
                if (!zone) return;
                const b = zone.getBBox();
                if (!(b.width > 8 && b.height > 8)) return;                                // Bild ist ausgeblendet (3D-Raum)
                abgelegt[zid].forEach((wort, k) => {
                    const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
                    g.setAttribute('class', 'tisch-ding'); g.setAttribute('pointer-events', 'none');
                    const gr = Math.min(52, b.width - 8, b.height - 8), mx = b.x + b.width / 2, my = b.y + b.height / 2;
                    const dx = abgelegt[zid].length > 1 ? (k - (abgelegt[zid].length - 1) / 2) * Math.min(26, gr * .6) : 0;
                    let bildSvg = '';
                    try { bildSvg = (typeof G.speise === 'function' && G.speise(wort)) || ''; } catch (e) { bildSvg = ''; }
                    const doc = bildSvg ? new DOMParser().parseFromString(bildSvg, 'image/svg+xml').documentElement : null;
                    if (doc && doc.nodeName === 'svg') {
                        const el = document.importNode(doc, true);
                        el.setAttribute('x', mx - gr / 2 + dx); el.setAttribute('y', my - gr / 2); el.setAttribute('width', gr); el.setAttribute('height', gr);
                        g.appendChild(el);
                    } else {
                        const c = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
                        c.setAttribute('cx', mx + dx); c.setAttribute('cy', my); c.setAttribute('r', gr / 3); c.setAttribute('fill', '#2c5f9e'); c.setAttribute('opacity', '.7');
                        g.appendChild(c);
                    }
                    tischBild.appendChild(g);
                });
            });
        }

        // Bild von Ding/Zutat in der Tafel (Gorod.speise von Agent F; ohne sie ein schlichter Teller)
        function speiseBild(wort, titel) {
            let b = '';
            try { b = (typeof G.speise === 'function' && G.speise(wort)) || ''; } catch (e) { b = ''; }
            if (!b) b = '<svg viewBox="0 0 100 100"><ellipse cx="50" cy="58" rx="40" ry="32" fill="#fff" stroke="#c9b99a" stroke-width="3"/><ellipse cx="50" cy="56" rx="27" ry="20" fill="#f1e6d0"/></svg>';
            b = b.replace('<svg ', '<svg style="width:100%;height:100%" aria-hidden="true" ');
            return `<div class="in-der-hand" aria-label="${G.esc(titel)}"><span class="ih-titel">${G.esc(titel)}</span><span style="display:inline-block;width:84px;height:84px">${b}</span></div>`;
        }
        function gesuchtZeigen() {                               // produkty: erst nach Hilfe ein Bild des Gesuchten
            if (stufe !== 'produkty') return;
            const a = aktuelle();
            if (a && !gesperrt) q('#karte-box').innerHTML = speiseBild(wortVon(a.ziel), 'Gesucht');
        }

        function mischen() {
            // folgen (Küche „Tisch decken“): feste Abläufe statt Zufall – was liegt, bleibt liegen, also muss die Reihenfolge stimmen.
            // Die Abläufe wechseln sich ab, auch über den Besuch hinaus (ctx.stand.auftrag_folge).
            if (S.folgen && S.folgen.length) {
                const merk = ctx.stand.auftrag_folge = ctx.stand.auftrag_folge || {};
                const nr = (merk[stufe] || 0) % S.folgen.length;
                merk[stufe] = nr + 1;
                ctx.speichern();
                return S.folgen[nr].map(id => S.aufgaben.find(a => a.id === id)).filter(Boolean);
            }
            // Aufgaben der letzten Runde kommen zuletzt, damit „Noch eine Runde“ möglichst Neues bringt
            const neu = G.mischen(S.aufgaben.filter(a => !letzte.includes(a.id)));
            const alt = G.mischen(S.aufgaben.filter(a => letzte.includes(a.id)));
            // mit `schwer` (Küche): die Runde steigt an – gleich schwere bleiben in zufälliger Reihenfolge (stabile Sortierung)
            return neu.concat(alt).slice(0, Math.min(S.runde || 8, S.aufgaben.length)).sort((x, y) => (x.schwer || 0) - (y.schwer || 0));
        }

        function karteHtml(k) {
            if (!k) return '';
            const feld = (lbl, wert, klasse = '') => (wert === undefined || wert === null || wert === '') ? ''
                : `<div class="${klasse}"><dt>${lbl}</dt><dd>${G.esc(wert)}</dd></div>`;
            return `<div class="fahrkarte auftrag-karte" aria-label="Deine Fahrkarte">
                <div class="fk-kopf"><span>ПРОЕЗДНО́Й ДОКУМЕ́НТ</span><small>Fahrkarte</small></div>
                <dl class="fk-felder">
                  ${feld('По́езд', k.poezd)}${feld('Ваго́н', k.wagen, 'gross')}${feld('Ме́сто', k.mesto, 'gross')}${feld('Класс', k.klasse)}
                  ${feld('Куда́', k.ziel_ort, 'breit')}
                </dl></div>`;
        }

        // poryadok: kleine Zeichnung des Kleidungsstücks in der Hand (dieselben Zeichnungen wie bei „Einkleiden“)
        function handHtml(d) {
            if (!d || typeof d !== 'object' || !Gorod.kleidung) return '';
            const figur = S.figur || (ctx.inhalt.naryad && ctx.inhalt.naryad.figur) || 'm';
            return `<div class="in-der-hand" aria-label="Das hast du in der Hand"><span class="ih-titel">In deiner Hand</span>${Gorod.kleidung.symbol(d.art, d.farbe, figur)}</div>`;
        }

        function aufbauen() {
            ctx.tafel.innerHTML = `
              <header class="tafel-kopf">
                <h2>${G.esc(S.titel)}</h2>
                <p>${G.esc(S.text || '')}</p>
              </header>
              <div id="karte-box"></div>
              <div class="hoer-buehne">
                <button class="hoer-knopf" id="nochmal" title="Nochmal hören">🔊</button>
                <div class="auftrag-satz"><div class="hoer-frage" id="frage">…</div></div>
              </div>
              <div class="gram-box" id="satz-gram" hidden></div>
              <div class="auftrag-knoepfe">
                <button class="hilfe-knopf" id="uebersetzen" title="Satz auf Deutsch zeigen (zählt als Hilfe)"><span class="flagge" aria-hidden="true"></span>Übersetzung</button>
                <button class="hilfe-knopf" id="tipp" title="Ein Tipp (zählt als Hilfe)">💡 Tipp</button>
                <button class="hilfe-knopf" id="hinfuehren" title="${T.hin}">🧭 Hinführen</button>
              </div>
              <div class="uebersetzung" id="uebersetzung"></div>
              <div class="hinweis-karte auftrag-tipp" id="hinweis" hidden></div>
              <div class="balken"><div id="balken-fuellung"></div></div>
              <div class="rueckmeldung" id="rueckmeldung"></div>
              <div id="ergebnis"></div>`;
            q('#nochmal').addEventListener('click', () => sprich());
            q('#uebersetzen').addEventListener('click', uebersetzen);
            q('#tipp').addEventListener('click', tipp);
            q('#hinfuehren').addEventListener('click', () => {      // niemand soll suchen müssen: hingehen, Pfeil ans Ziel
                const a = aktuelle();
                if (!a || gesperrt) return;
                hilfe = true;
                gesuchtZeigen();
                ctx.fuehreZu(a.ziel);
                q('#hinfuehren').classList.add('benutzt');
            });
        }

        const aktuelle = () => deck[i];

        function sprich() {
            const a = aktuelle();
            if (!a) return;
            const knopf = q('#nochmal');
            knopf.classList.add('spricht');
            ctx.sage(a.ru).then(() => knopf.classList.remove('spricht'));
        }

        function aufgabe() {
            const a = aktuelle();
            if (!a || !laufend) return;
            fehler = 0; hilfe = false; tipps = 0; gesperrt = false;
            ctx.entmarkiere('tipp'); ctx.entmarkiere('richtig'); ctx.entmarkiere('falsch');
            if (stufe === 'platz') aktion(null);                // der gefundene Platz des Vorgängers leuchtet nicht mehr
            if (stufe === 'poryadok') aktion({ hand: a.ding });  // das Kleidungsstück liegt in der Hand
            if (stufe === 'produkty') aktion(null);              // Wera hat die Hände wieder frei
            G.satz(q('#frage'), a.ru, { box: q('#satz-gram'), de: a.de });   // Antippen = Erklärung holen: Übersetzung zuerst
            q('#satz-gram').hidden = true;
            q('#karte-box').innerHTML = stufe === 'poryadok' ? handHtml(a.ding)
                : stufe === 'stol' && a.ding && a.ding.wort ? speiseBild(a.ding.wort, 'In deiner Hand') : karteHtml(a.karte);
            q('#uebersetzung').textContent = '';
            q('#uebersetzen').classList.remove('benutzt');
            q('#tipp').classList.remove('benutzt');
            q('#hinfuehren').classList.remove('benutzt');
            const h = q('#hinweis'); h.hidden = true; h.textContent = '';
            const rm = q('#rueckmeldung'); rm.className = 'rueckmeldung'; rm.innerHTML = '';
            q('#balken-fuellung').style.width = (i / deck.length * 100) + '%';
            sprich();
            const n = deck[i + 1];
            if (n) Stimmen.vorabladen(n.ru);
        }

        function uebersetzen() {
            const a = aktuelle();
            if (!a || gesperrt) return;
            hilfe = true;
            q('#uebersetzung').textContent = a.de;
            q('#uebersetzen').classList.add('benutzt');
            gesuchtZeigen();
        }

        // Erster Tipp: der allgemeine Hinweis. Ab dem zweiten: Rahmen und Pfeil am Ziel.
        function tipp() {
            const a = aktuelle();
            if (!a || gesperrt) return;
            hilfe = true; tipps++;
            q('#tipp').classList.add('benutzt');
            gesuchtZeigen();
            const h = q('#hinweis');
            h.textContent = '💡 ' + (a.hinweis || 'Schau dir den Satz noch einmal genau an.');
            h.hidden = false;
            h.classList.remove('auf'); void h.offsetWidth; h.classList.add('auf');
            if (tipps >= 2) ctx.markiere(a.ziel, 'tipp');         // beim zweiten Mal zeigt der Pfeil das Ziel
        }

        function treffer(a) {
            gesperrt = true;
            const danach = a.dann && !a._zweite ? null : a.danach;       // Weras Schlusswort erst nach dem zweiten Teil
            const sauber = fehler === 0 && !hilfe;
            if (a._zweite) { if (!sauber && zaehlt) { richtig--; zaehlt = false; } }      // „… und dann …“: ein Fehler im zweiten Teil nimmt den Punkt zurück
            else { zaehlt = sauber; if (sauber) richtig++; }
            ctx.entmarkiere('tipp');
            ctx.markiere(a.ziel, 'richtig');
            aktion({ ziel: a.ziel, ding: a.ding });
            if (stufe === 'produkty') q('#karte-box').innerHTML = speiseBild(wortVon(a.ziel), 'Wera hält');
            const rm = q('#rueckmeldung');
            const name = nameVon(a.ziel);
            rm.className = 'rueckmeldung gut';
            rm.innerHTML = `<span class="auftrag-wo">✓ ${name ? `<strong>${G.esc(name.ru)}</strong> <span class="de">– ${G.esc(name.de)}</span>` : 'Richtig!'}</span>
                ${danach ? `<div class="auftrag-danach"><span class="ru" id="danach-ru"></span><span class="de">${G.esc(danach.de)}</span></div>` : ''}
                <div class="knopf-reihe auftrag-weiter"><button class="knopf-haupt" id="weiter">${i + 1 >= deck.length && !(a.dann && !a._zweite) ? 'Ergebnis' : 'Weiter'} <span>→</span></button></div>`;
            if (danach) G.satz(rm.querySelector('#danach-ru'), danach.ru, { box: G.gramBox(rm), de: danach.de });
            rm.querySelector('#weiter').addEventListener('click', weiter);
            ctx.sage(danach ? danach.ru : 'Хорошо́!');
        }

        function daneben(a, id) {
            fehler++;
            ctx.markiere(id, 'falsch', 900);
            const name = nameVon(id);
            const erkl = erklaerung(stufe, a, id);
            const rm = q('#rueckmeldung');
            rm.className = 'rueckmeldung schlecht';
            rm.innerHTML = `${name ? `<span class="auftrag-wo">Das ist <strong>${G.esc(name.ru)}</strong> <span class="de">– ${G.esc(name.de)}</span></span>` : '<span class="auftrag-wo">Das ist nicht das Gesuchte.</span>'}
                ${erkl ? `<span class="auftrag-erkl">${G.esc(erkl)}</span>` : ''}
                <span class="klein auftrag-nochmal"><br>Hör den Satz noch einmal – oder nimm den 💡 Tipp.</span>`;
            if (name) ctx.sage(name.ru);
            if (fehler >= 3) {                                    // wer dreimal danebenliegt, bekommt den Pfeil von selbst
                hilfe = true;
                ctx.markiere(a.ziel, 'tipp');
                const k = rm.querySelector('.auftrag-nochmal');
                if (k) k.innerHTML = '<br>Der goldene Rahmen mit dem Pfeil zeigt dir das Ziel.';
            }
        }

        ctx.beiKlick = (hsId) => {
            if (gesperrt || !laufend || !/^ziel-/.test(hsId || '')) return;
            const a = aktuelle();
            if (!a) return;
            if (hsId === a.ziel) treffer(a); else daneben(a, hsId);
        };

        function weiter() {
            if (!laufend) return;
            ctx.entmarkiere('richtig');
            const a = aktuelle();
            if (a && a.dann && !a._zweite) {                       // zweiter Teil derselben Aufgabe („… und dann …“)
                deck[i] = { ...a, ...a.dann, dann: null, _zweite: true, danach: a.danach };
                aufgabe();
                return;
            }
            i++;
            if (i >= deck.length) ende(); else aufgabe();
        }

        function ende() {
            const n = deck.length;
            const sterne = richtig >= n * 0.85 ? 3 : richtig >= n * 0.6 ? 2 : 1;
            ctx.stand.auftrag_bestes = ctx.stand.auftrag_bestes || {};
            const bisher = ctx.stand.auftrag_bestes[stufe] || 0;
            ctx.stand.auftrag_bestes[stufe] = Math.max(bisher, richtig);
            ctx.speichern();
            ctx.entmarkiere('richtig'); ctx.entmarkiere('tipp');
            q('#balken-fuellung').style.width = '100%';
            q('#rueckmeldung').className = 'rueckmeldung'; q('#rueckmeldung').innerHTML = '';
            const naechste = ctx.modul.stufen[ctx.modul.stufen.indexOf(stufe) + 1];
            const titel = naechste && ((ctx.modul.stufen_titel || {})[naechste] || (Gorod.STUFEN_TITEL || {})[naechste] || naechste);
            q('#ergebnis').innerHTML = `
              <div class="ergebnis">
                <div class="sterne">${G.sterne(sterne)}</div>
                <p><strong>${richtig} von ${n}</strong> ${T.ergebnis}.</p>
                ${bisher && bisher > richtig ? `<p class="klein">Bestes Ergebnis bisher: ${bisher} von ${n}</p>` : ''}
                <div class="knopf-reihe">
                  <button class="knopf-zweit" id="nochmal-runde">↻ Noch eine Runde</button>
                  ${naechste ? `<button class="knopf-haupt" id="naechste">Weiter: ${G.esc(titel)} <span>→</span></button>` : ''}
                </div>
              </div>`;
            q('.hoer-buehne').classList.add('fertig');
            q('#nochmal-runde').addEventListener('click', runde);
            const nk = q('#naechste');
            if (nk) nk.addEventListener('click', () => ctx.zuStufe(naechste));
            ctx.sage(sterne === 3 ? 'Отли́чно!' : 'Хорошо́!');
        }

        function runde() {
            if (deck.length) letzte = deck.map(a => a.id);
            deck = mischen();
            i = 0; richtig = 0;
            aktion(null);                                          // verstautes Gepäck der letzten Runde wegräumen
            aufbauen();
            aufgabe();
        }

        runde();
        return () => {
            laufend = false;
            ctx.entmarkiere('tipp'); ctx.entmarkiere('richtig'); ctx.entmarkiere('falsch');
            aktion(null);
            if (tischBild) { tischBild.setAttribute('display', 'none'); tischBild.querySelectorAll('.tisch-ding').forEach(e => e.remove()); }
        };
    }

    Gorod.bausteine.platz = { ziele: true, start: auftrag };
    Gorod.bausteine.verstauen = { ziele: true, start: auftrag };
    Gorod.bausteine.kto = { ziele: true, start: auftrag };
    Gorod.bausteine.poryadok = { ziele: true, start: auftrag };
    Gorod.bausteine.produkty = { ziele: true, start: auftrag };     // Küche: Zutaten holen
    Gorod.bausteine.stol = { ziele: true, start: auftrag };         // Küche: Tisch decken
    Gorod.bausteine.zadaniya = { ziele: true, start: auftrag };     // Zimmer des Wohnhauses: Aufträge im Raum (Ziele ziel-u-<wort>)
    Gorod.bausteine.utro = { ziele: true, start: auftrag };         // Bad: Morgenroutine (Ziele ziel-u-<wort>, drei feste Abläufe я/он/она)
})();
