// Baustein „Fälle am Bahnhof“ – welcher Fall nach welcher Wendung?
// Sechs Schritte (von … nach, Gleis, Uhrzeit, Verspätung, Wagen und Platz, an der Kasse) und
// „Alles gemischt“. Jeder Schritt hat eine Regelkarte; dann ein Satz mit Lücke, darüber was man
// am Bahnhof sieht oder hört (Zeile der Abfahrtstafel, Fahrkarte, Uhr, Schild, Durchsage) und
// eine Leiste mit den sechs Fällen, in der nach der Lösung der gebrauchte Fall aufleuchtet.
// Die Rückmeldung beginnt mit der Übersetzung, dann der ganze Satz (antippbar), dann der Grund
// („Genitiv, denn: woher?“). Falsche Formen erklärt Gorod.hinweisHtml.
//
// Nutzt aus inhalt.json: kasus { titel, schritte[{id, titel, info, runde?}], aufgaben[] } –
// erzeugt von werkzeuge/vokzal_kasus.py.
// Aufgabe: schritt, text (Lücke = …), de, vor? {text, de}, anzeige? {art: tafel|ticket|uhr|schild, …},
//          richtig {text, de, satz, erklaerung}, falsch [{text, de, hinweis}]

(function () {
    const FAELLE = [
        { id: 'Nominativ', kurz: 'Nom.', frage: 'wer? was?' },
        { id: 'Genitiv', kurz: 'Gen.', frage: 'woher? bis? ohne?' },
        { id: 'Dativ', kurz: 'Dat.', frage: 'wem? gemäß?' },
        { id: 'Akkusativ', kurz: 'Akk.', frage: 'wohin? wann? wie viel?' },
        { id: 'Instrumental', kurz: 'Instr.', frage: 'womit? mit wem?' },
        { id: 'Präpositiv', kurz: 'Präp.', frage: 'wo?' },
    ];
    const ZEICHEN = { richtung: '🧭', gleis: '🛤️', zeit: '🕒', spaet: '⏳', wagen: '🚃', kasse: '🎫', alles: '🚉' };

    // Der Fall, den die Erklärung zuerst nennt („Akkusativ, denn …“, „Zahl + Genitiv …“)
    function fallVon(erklaerung) {
        let best = null, pos = Infinity;
        FAELLE.forEach(f => { const n = erklaerung.indexOf(f.id); if (n >= 0 && n < pos) { pos = n; best = f.id; } });
        return best;
    }

    function uhrSvg(zeit) {
        const [h, m] = zeit.split(':').map(Number);
        const wm = m * 6, wh = (h % 12) * 30 + m / 2;
        const striche = Array.from({ length: 12 }, (_, i) =>
            `<line x1="0" y1="-40" x2="0" y2="${i % 3 ? -35 : -31}" transform="rotate(${i * 30})" stroke="#1f2a2c" stroke-width="${i % 3 ? 2 : 3.5}"/>`).join('');
        return `<svg viewBox="-50 -50 100 100" class="ks-uhr" aria-hidden="true">
            <circle r="46" fill="#fbf7ef" stroke="#1f4e47" stroke-width="5"/>${striche}
            <line x1="0" y1="6" x2="0" y2="-22" transform="rotate(${wh})" stroke="#1f2a2c" stroke-width="5" stroke-linecap="round"/>
            <line x1="0" y1="8" x2="0" y2="-34" transform="rotate(${wm})" stroke="#1f2a2c" stroke-width="3" stroke-linecap="round"/>
            <circle r="3.5" fill="#b8392b"/></svg>`;
    }

    function anzeigeHtml(a) {
        const G = Gorod, e = G.esc;
        if (!a) return '';
        if (a.art === 'tafel') {
            const spaet = /ОПАЗДЫВАЕТ/.test(a.status);
            return `<div class="abfahrt-tafel ks-tafel">
                <div class="at-kopf">ОТПРАВЛЕНИЕ <span class="at-de">Abfahrt</span></div>
                <div class="at-zeile at-spalten"><span>Вре́мя</span><span>По́езд</span><span>Куда́</span><span class="weg">Путь</span><span>Примеча́ние</span></div>
                <div class="at-zeile markiert${spaet ? ' spaet' : ''}"><span>${e(a.zeit)}</span><span>${e(a.nr)}</span>
                  <span class="fb">${e(a.ziel)}</span><span class="weg">${e(String(a.weg))}</span><span class="status">${e(a.status)}</span></div>
              </div>`;
        }
        if (a.art === 'ticket') return `<div class="ks-ticket">
                <div class="ks-ticket-kopf">РЖД · ПРОЕЗДНОЙ ДОКУМЕНТ</div>
                <div class="ks-ticket-weg">${e(a.von)} <span>→</span> ${e(a.bis)}</div>
                <div class="ks-ticket-felder">
                  <div><small>Да́та</small>${e(a.datum)}</div><div><small>Отправле́ние</small>${e(a.zeit)}</div>
                  <div class="hell"><small>Ваго́н</small>${e(a.wagen)}</div><div><small>Ме́сто</small>${e(a.platz)}</div>
                </div></div>`;
        if (a.art === 'uhr') return `<div class="ks-uhrkasten">${uhrSvg(a.zeit)}<div class="ks-digital">${e(a.zeit)}</div></div>`;
        if (a.art === 'schild') return `<div class="ks-schild">${a.zeilen.map(z => `<div>${e(z)}</div>`).join('')}</div>`;
        return '';
    }

    Gorod.bausteine.kasus = {
        start(ctx) {
            const G = Gorod;
            const daten = ctx.inhalt.kasus || {};
            const alle = daten.aufgaben || [];
            const STUFEN = daten.schritte || [];
            const q = (s) => ctx.tafel.querySelector(s);
            let deck = [], i = 0, richtig = 0, fehlversuch = false, laufend = true, stufe = 0, stufeInfo = false;

            if (!alle.length || !STUFEN.length) {
                ctx.tafel.innerHTML = '<p>Für dieses Gebäude gibt es noch keine Übungen zu den Fällen.</p>';
                return;
            }

            const buehne = document.createElement('div');
            buehne.className = 'ks-buehne';
            ctx.buehne.appendChild(buehne);

            function szene(f) {
                const S = STUFEN[stufe];
                buehne.innerHTML = `
                  <div class="ks-karte">
                    <div class="ks-kopfzeile"><span class="ks-zeichen">${ZEICHEN[f.schritt] || '🚉'}</span>
                      <span>${G.esc((STUFEN.find(s => s.id === f.schritt) || S).titel)}</span></div>
                    ${f.vor ? `<div class="ks-durchsage"><span class="ks-laut" aria-hidden="true">📢</span><span class="ks-vor-text"></span></div>` : ''}
                    ${anzeigeHtml(f.anzeige)}
                    <div class="ks-faelle">${FAELLE.map(x => `
                      <div class="ks-fall" data-fall="${x.id}"><b>${x.id}</b><small>${x.frage}</small></div>`).join('')}
                    </div>
                  </div>`;
                const vt = buehne.querySelector('.ks-vor-text');
                if (vt) G.satz(vt, f.vor.text, { de: f.vor.de });
            }

            function sterneVon(n) { return ((ctx.stand.kasus_stufen || {})[n]) || 0; }

            function aufbauen() {
                const S = STUFEN[stufe];
                ctx.tafel.innerHTML = `
                  <header class="tafel-kopf">
                    <h2>${G.esc(daten.titel || 'Fälle am Bahnhof')}</h2>
                    <div class="wege-stufen" role="tablist">${STUFEN.map((s, n) => `
                      <button class="wege-stufe${n === stufe ? ' aktiv' : ''}" data-n="${n}" title="${G.esc(s.titel)}">
                        <span class="nr">${n + 1}</span><span class="st">${'★'.repeat(sterneVon(n))}</span></button>`).join('')}
                    </div>
                    <p class="wege-stufe-titel">Schritt ${stufe + 1}: <strong>${G.esc(S.titel)}</strong></p>
                  </header>
                  <div class="hilfe-zeile">
                    <button class="hilfe-knopf" id="merk" title="Die Regel zu diesem Schritt (zählt nicht als Hilfe)">📋 Regel</button>
                  </div>
                  <div class="wege-merk ks-merk" id="merkkarte" hidden>
                    ${S.info}
                    <button class="knopf-zweit klein" id="merk-zu">${stufeInfo ? 'Los geht’s ↓' : 'Alles klar – zur Aufgabe ↓'}</button>
                  </div>
                  <div class="wo-frage">
                    <button class="hoer-knopf klein" id="nochmal" title="Nochmal hören">🔊</button>
                    <div><div class="wege-vor" id="vor"></div><div class="fp-frage" id="frage"></div></div>
                  </div>
                  <div class="hilfe-zeile">
                    <button class="hilfe-knopf" id="uebersetzen" title="Satz auf Deutsch (zählt als Hilfe)"><span class="flagge" aria-hidden="true"></span>Übersetzung</button>
                    <span class="uebersetzung" id="uebersetzung"></span>
                  </div>
                  <div class="balken"><div id="balken-fuellung"></div></div>
                  <div class="wo-optionen" id="optionen"></div>
                  <div class="rueckmeldung" id="rueckmeldung"></div>
                  <div id="danach"></div>`;
                const merk = q('#merkkarte');
                if (stufeInfo) merk.hidden = false;      // neuer Schritt: erst die Regel zeigen
                q('#merk').addEventListener('click', () => { merk.hidden = !merk.hidden; });
                q('#merk-zu').addEventListener('click', () => { merk.hidden = true; q('.wo-frage').scrollIntoView({ block: 'nearest', behavior: 'smooth' }); });
                ctx.tafel.querySelectorAll('.wege-stufe').forEach(b => b.addEventListener('click', () => stufeWaehlen(+b.dataset.n)));
                q('#nochmal').addEventListener('click', () => {
                    const f = deck[i]; if (!f) return;
                    if (q('#frage').dataset.geloest) ctx.sage(f.richtig.satz);
                    else if (f.vor) ctx.sage(f.vor.text, 'weiblich');
                    else ctx.toast('Erst die Lücke füllen – dann wird der ganze Satz vorgelesen.');
                });
                q('#uebersetzen').addEventListener('click', () => {
                    const f = deck[i]; if (!f) return;
                    fehlversuch = true;
                    q('#uebersetzung').textContent = (f.vor ? `„${f.vor.de}“ – ` : '') + `„${f.de}“`;
                    q('#uebersetzen').classList.add('benutzt');
                });
            }

            function stufeWaehlen(n) {
                stufeInfo = n !== ctx.stand.kasus_stufe || !sterneVon(n);
                stufe = n;
                ctx.stand.kasus_stufe = n;
                ctx.speichern();
                neueRunde();
            }

            function neueRunde() {
                // Je Satzmuster ein Stapel; reihum ziehen, damit eine Runde nicht achtmal denselben Satz bringt
                const S = STUFEN[stufe];
                const pool = alle.filter(f => S.id === 'alles' || f.schritt === S.id);
                const stapel = {};
                G.mischen(pool).forEach(f => { const k = S.id === 'alles' ? f.schritt + '|' + f.text : f.text; (stapel[k] = stapel[k] || []).push(f); });
                let schluessel = G.mischen(Object.keys(stapel));
                if (S.id === 'alles') {      // gemischt: die Schritte abwechseln
                    const nach = {};
                    schluessel.forEach(k => { const s = k.split('|')[0]; (nach[s] = nach[s] || []).push(k); });
                    const reihen = G.mischen(Object.values(nach));
                    schluessel = [];
                    for (let n = 0; reihen.some(r => r.length); n++) { const r = reihen[n % reihen.length]; if (r.length) schluessel.push(r.shift()); }
                }
                const ziel = Math.min(S.runde || 8, pool.length);
                deck = [];
                for (let n = 0; deck.length < ziel && n < 500; n++) {
                    const l = stapel[schluessel[n % schluessel.length]];
                    if (l.length) deck.push(l.shift());
                }
                i = 0; richtig = 0;
                aufbauen();
                frage();
            }

            // Satz mit Lücke: … wird zu einem Kästchen
            function lueckeSetzen(el) {
                const gang = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
                while (gang.nextNode()) {
                    const k = gang.currentNode, n = k.nodeValue.indexOf('…');
                    if (n < 0) continue;
                    const rest = k.splitText(n);
                    rest.nodeValue = rest.nodeValue.slice(1);
                    const l = document.createElement('span');
                    l.className = 'luecke'; l.textContent = '?';
                    rest.before(l);
                    break;
                }
            }

            function frage() {
                const f = deck[i];
                if (!f || !laufend) return;
                fehlversuch = false;
                szene(f);
                q('#vor').textContent = f.vor ? `— ${f.vor.text}` : '';
                delete q('#frage').dataset.geloest;
                G.satz(q('#frage'), f.text, { de: f.de });
                lueckeSetzen(q('#frage'));
                q('#uebersetzung').textContent = '';
                q('#uebersetzen').classList.remove('benutzt');
                q('#rueckmeldung').className = 'rueckmeldung';
                q('#rueckmeldung').innerHTML = '';
                q('#danach').innerHTML = '';
                const box = q('#optionen');
                box.innerHTML = '';
                G.mischen([{ ...f.richtig, ok: true }, ...f.falsch]).forEach((o, n) => {
                    const b = document.createElement('button');
                    b.className = 'antwort wo-option';
                    b.style.animationDelay = (n * 0.05) + 's';
                    b.innerHTML = `<span class="ru">${G.esc(o.text)}</span>`;
                    b.addEventListener('click', () => waehle(o, b, f));
                    box.appendChild(b);
                });
                if (f.vor) ctx.sage(f.vor.text, 'weiblich');
            }

            function waehle(o, knopf, f) {
                if (!laufend || knopf.disabled) return;
                const rm = q('#rueckmeldung');
                if (o.ok) {
                    if (!fehlversuch) richtig++;
                    ctx.tafel.querySelectorAll('.wo-option').forEach(b => { b.disabled = true; });
                    knopf.classList.add('treffer');
                    const l = q('#frage .luecke');
                    if (l) { l.textContent = f.richtig.text; l.classList.add('gefuellt'); }
                    q('#frage').dataset.geloest = '1';
                    const fall = fallVon(f.richtig.erklaerung);
                    buehne.querySelectorAll('.ks-fall').forEach(el => el.classList.toggle('an', el.dataset.fall === fall));
                    rm.className = 'rueckmeldung gut';
                    rm.innerHTML = `<div class="gb-ueb">✓ ${G.esc(f.de)}</div><strong class="ks-satz"></strong>
                      <div class="ks-grund">${fall ? `<span class="ks-fallmarke">${G.esc(fall)}</span>` : ''}${G.esc(f.richtig.erklaerung)}</div>`;
                    G.satz(rm.querySelector('.ks-satz'), f.richtig.satz, { box: G.gramBox(rm), de: f.de });
                    ctx.sage(f.richtig.satz);
                    q('#danach').innerHTML = `<button class="knopf-haupt" id="weiter">${i + 1 < deck.length ? 'Weiter' : 'Ergebnis'} <span>→</span></button>`;
                    q('#weiter').addEventListener('click', () => {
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
                rm.innerHTML = G.hinweisHtml(o.hinweis, o.text, o.de);
            }

            function ende() {
                const n = deck.length;
                const sterne = richtig >= n - 1 ? 3 : richtig >= Math.ceil(n * 0.6) ? 2 : 1;
                ctx.stand.kasus_stufen = { ...(ctx.stand.kasus_stufen || {}), [stufe]: Math.max(sterneVon(stufe), sterne) };
                ctx.speichern();
                q('#optionen').innerHTML = '';
                q('#rueckmeldung').className = 'rueckmeldung';
                q('#rueckmeldung').innerHTML = '';
                q('.wo-frage').classList.add('fertig');
                buehne.innerHTML = '';
                const naechste = STUFEN[stufe + 1];
                q('#danach').innerHTML = `
                  <div class="ergebnis">
                    <div class="sterne">${G.sterne(sterne)}</div>
                    <p><strong>${richtig} von ${n}</strong> auf Anhieb richtig.</p>
                    ${sterne < 2 ? '<p class="klein">Tipp: Diesen Schritt noch einmal üben, bevor es weitergeht.</p>' : ''}
                    <div class="knopf-reihe">
                      <button class="knopf-zweit" id="nochmal-runde">↻ Nochmal</button>
                      ${naechste ? `<button class="knopf-haupt" id="naechste">Schritt ${stufe + 2}: ${G.esc(naechste.titel)} <span>→</span></button>`
                                 : '<button class="knopf-haupt" id="karte">Zur Karte</button>'}
                    </div>
                  </div>`;
                q('#nochmal-runde').addEventListener('click', () => { stufeInfo = false; neueRunde(); });
                if (naechste) q('#naechste').addEventListener('click', () => stufeWaehlen(stufe + 1));
                else q('#karte').addEventListener('click', () => document.getElementById('zur-karte').click());
                ctx.tafel.querySelectorAll('.wege-stufe .st')[stufe].textContent = '★'.repeat(sterneVon(stufe));
                ctx.sage(sterne === 3 ? 'Отли́чно!' : 'Хорошо́!');
            }

            // Einstieg: zuletzt gewählter Schritt, sonst der erste noch nicht geschaffte
            const gemerkt = ctx.stand.kasus_stufe;
            stufe = gemerkt !== undefined && STUFEN[gemerkt] ? gemerkt : Math.max(0, STUFEN.findIndex((s, n) => sterneVon(n) < 2));
            stufeInfo = !sterneVon(stufe);
            neueRunde();
            return () => { laufend = false; buehne.remove(); };
        }
    };
})();
