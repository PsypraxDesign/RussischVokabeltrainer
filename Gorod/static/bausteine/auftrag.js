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
        let deck = [], i = 0, richtig = 0, fehler = 0, hilfe = false, tipps = 0, gesperrt = false, laufend = true, letzte = [];

        // Nur die Ziele DIESER Stufe sind aktiv: ziel_muster (Regex) oder, ohne Muster, alle Ziele der Aufgaben samt falsch-Schlüsseln
        const alleZiele = Object.keys(A.ziele || {});
        const aktive = S.ziel_muster ? alleZiele.filter(id => new RegExp(S.ziel_muster).test(id))
            : stufe === 'kto' ? alleZiele.filter(id => /^ziel-k-/.test(id))                // alle Personen, nicht nur die der Aufgaben
            : stufe === 'poryadok' ? alleZiele.filter(id => !/^ziel-(k-|m\d)/.test(id))    // alle Orte zum Aufräumen
            : [...new Set(S.aufgaben.flatMap(a => [a.ziel, ...Object.keys(a.falsch || {}).filter(k => /^ziel-/.test(k))]))];
        ctx.zieleSetzen(aktive);
        const aktion = (daten) => { if (ctx.raum3d && stufe !== 'kto') { try { ctx.raum3d.aktion(stufe, daten); } catch (e) { /* Raum ohne Aktion */ } } };
        const T = {                                                    // Texte, die je Stufe anders heißen
            ergebnis: stufe === 'poryadok' ? 'auf Anhieb richtig aufgeräumt' : 'auf Anhieb gefunden',
            hin: stufe === 'kto' ? 'Hingehen und zeigen, wer es ist (zählt als Hilfe)' : 'Hingehen und zeigen, wo es ist (zählt als Hilfe)'
        };

        function mischen() {
            // Aufgaben der letzten Runde kommen zuletzt, damit „Noch eine Runde“ möglichst Neues bringt
            const neu = G.mischen(S.aufgaben.filter(a => !letzte.includes(a.id)));
            const alt = G.mischen(S.aufgaben.filter(a => letzte.includes(a.id)));
            return neu.concat(alt).slice(0, Math.min(S.runde || 8, S.aufgaben.length));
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
            G.satz(q('#frage'), a.ru, { box: q('#satz-gram'), de: a.de });   // Antippen = Erklärung holen: Übersetzung zuerst
            q('#satz-gram').hidden = true;
            q('#karte-box').innerHTML = stufe === 'poryadok' ? handHtml(a.ding) : karteHtml(a.karte);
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
        }

        // Erster Tipp: der allgemeine Hinweis. Ab dem zweiten: Rahmen und Pfeil am Ziel.
        function tipp() {
            const a = aktuelle();
            if (!a || gesperrt) return;
            hilfe = true; tipps++;
            q('#tipp').classList.add('benutzt');
            const h = q('#hinweis');
            h.textContent = '💡 ' + (a.hinweis || 'Schau dir den Satz noch einmal genau an.');
            h.hidden = false;
            h.classList.remove('auf'); void h.offsetWidth; h.classList.add('auf');
            if (tipps >= 2) ctx.markiere(a.ziel, 'tipp');         // beim zweiten Mal zeigt der Pfeil das Ziel
        }

        function treffer(a) {
            gesperrt = true;
            if (fehler === 0 && !hilfe) richtig++;
            ctx.entmarkiere('tipp');
            ctx.markiere(a.ziel, 'richtig');
            aktion({ ziel: a.ziel, ding: a.ding });
            const rm = q('#rueckmeldung');
            const name = nameVon(a.ziel);
            rm.className = 'rueckmeldung gut';
            rm.innerHTML = `<span class="auftrag-wo">✓ ${name ? `<strong>${G.esc(name.ru)}</strong> <span class="de">– ${G.esc(name.de)}</span>` : 'Richtig!'}</span>
                ${a.danach ? `<div class="auftrag-danach"><span class="ru" id="danach-ru"></span><span class="de">${G.esc(a.danach.de)}</span></div>` : ''}
                <div class="knopf-reihe auftrag-weiter"><button class="knopf-haupt" id="weiter">${i + 1 >= deck.length ? 'Ergebnis' : 'Weiter'} <span>→</span></button></div>`;
            if (a.danach) G.satz(rm.querySelector('#danach-ru'), a.danach.ru, { box: G.gramBox(rm), de: a.danach.de });
            rm.querySelector('#weiter').addEventListener('click', weiter);
            ctx.sage(a.danach ? a.danach.ru : 'Хорошо́!');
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
        };
    }

    Gorod.bausteine.platz = { ziele: true, start: auftrag };
    Gorod.bausteine.verstauen = { ziele: true, start: auftrag };
    Gorod.bausteine.kto = { ziele: true, start: auftrag };
    Gorod.bausteine.poryadok = { ziele: true, start: auftrag };
})();
