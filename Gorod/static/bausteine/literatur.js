// Baustein „Literatur“ (Schule, уро́к литерату́ры)
// Über dem Bild liegt ein aufgeschlagenes Buch: links eine Zeichnung, rechts der Text.
// Die Lehrerin liest Satz für Satz vor (die Sätze erscheinen nacheinander). Ein Tipp irgendwo auf einen Satz – auch auf
// ein Wort darin oder auf 🔊 – hält das an und liest genau diesen Satz, beliebig oft (Wunsch des Nutzers, 22.12.2026).
// Ein Tipp auf ein Wort öffnet dazu dessen Erklärung. Danach Fragen zum Text.
//
// Nutzt aus inhalt.json: literatur { stimme, texte[] }
// Text:  id, titel, autor, jahr, bild (prestuplenie | karamazovy | karenina | voina | otcy | geroi | master), hinweis,
//        zeilen [{ru, de}], fragen [{text, de, zeile?, richtig {text, de}, falsch [{text, hinweis}]}]

(function () {
    // Kleine Zeichnungen fürs Buch (viewBox 0 0 200 200)
    const BILDER = {
        // Petersburger Dachkammer: gelbe Wände, schräge Decke, Fenster mit Kuppel, Kerze, Beil an der Wand
        prestuplenie: `<rect width="200" height="200" fill="#d9c27a"/><path d="M0 0 H200 V40 L0 95 Z" fill="#b89b55"/>
            <rect x="120" y="58" width="56" height="62" fill="#9fb3c4" stroke="#6b5530" stroke-width="5"/>
            <path d="M126 120 V104 Q140 92 154 104 V120Z" fill="#5d6f7c"/><path d="M140 80 Q132 90 134 98 H146 Q148 90 140 80Z" fill="#c9a42c"/>
            <path d="M148 58 V120 M120 89 H176" stroke="#6b5530" stroke-width="3"/>
            <rect y="160" width="200" height="40" fill="#7a5a36"/><rect x="20" y="128" width="70" height="34" rx="3" fill="#6b4a2b"/><rect x="24" y="118" width="62" height="12" rx="4" fill="#a7a08a"/>
            <rect x="150" y="140" width="6" height="22" fill="#efe6cc"/><path d="M153 131 q-5 6 0 9 q5 -3 0 -9Z" fill="#f2b33d"/>
            <g transform="rotate(-20 60 70)"><rect x="57" y="52" width="6" height="52" rx="2" fill="#8a5a3a"/><path d="M52 52 H72 Q76 62 72 70 H63 V52Z" fill="#8f979c"/></g>`,
        // drei Brüder vor dem Kloster
        karamazovy: `<rect width="200" height="200" fill="#e9e4d6"/><rect y="160" width="200" height="40" fill="#9db37a"/>
            <rect x="60" y="70" width="80" height="92" fill="#f4efe2" stroke="#c9bfa6" stroke-width="2"/><rect x="68" y="124" width="20" height="38" rx="10" fill="#7a4a2b"/><rect x="112" y="92" width="12" height="16" rx="6" fill="#9fb3c4"/>
            <rect x="94" y="44" width="12" height="28" fill="#f4efe2" stroke="#c9bfa6" stroke-width="1.5"/><path d="M100 22 Q86 36 92 46 H108 Q114 36 100 22Z" fill="#3f6fa8"/><path d="M100 8 V22 M95 13 H105" stroke="#c9a42c" stroke-width="2"/>
            <g><circle cx="30" cy="132" r="9" fill="#f2c7a6"/><rect x="21" y="141" width="18" height="34" rx="6" fill="#a63d3d"/></g>
            <g><circle cx="170" cy="130" r="9" fill="#f2c7a6"/><rect x="161" y="139" width="18" height="36" rx="6" fill="#3d4f63"/><rect x="164" y="125" width="12" height="3" fill="#2a2a2a"/></g>
            <g><circle cx="106" cy="138" r="8" fill="#f2c7a6"/><path d="M98 134 Q106 124 114 134Z" fill="#2a2a2a"/><path d="M95 180 L99 147 H113 L117 180Z" fill="#2a2a2a"/></g>`,
        // Bahnsteig im Schnee, Dampflok, Frau mit rotem Täschchen
        karenina: `<rect width="200" height="200" fill="#dfe6ec"/><rect y="150" width="200" height="50" fill="#f6f7f9"/><rect y="146" width="200" height="6" fill="#8a9097"/>
            <g fill="#2f3438"><rect x="70" y="96" width="110" height="46" rx="6"/><rect x="150" y="76" width="30" height="30"/><rect x="82" y="72" width="14" height="26"/>
            <circle cx="96" cy="146" r="12"/><circle cx="130" cy="146" r="12"/><circle cx="164" cy="146" r="12"/></g>
            <circle cx="72" cy="119" r="7" fill="#f2d046"/><path d="M89 70 Q80 50 96 44 Q92 30 112 30 Q120 16 140 24" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".85"/>
            <g><circle cx="34" cy="104" r="8" fill="#f2c7a6"/><path d="M24 98 Q34 86 44 98Z" fill="#2a2a2a"/><path d="M22 150 L28 114 H40 L46 150Z" fill="#3d3550"/><rect x="42" y="128" width="9" height="8" rx="2" fill="#c8382d"/></g>
            <g fill="#fff"><circle cx="20" cy="30" r="2"/><circle cx="60" cy="50" r="2"/><circle cx="40" cy="70" r="1.6"/><circle cx="180" cy="40" r="2"/><circle cx="150" cy="60" r="1.6"/></g>`,
        // Moskau brennt 1812
        voina: `<rect width="200" height="200" fill="#3b2a2e"/><path d="M0 40 Q40 10 90 30 Q130 0 200 30 V90 H0Z" fill="#6a4a4a" opacity=".7"/>
            <g fill="#f08a2c"><path d="M14 124 Q20 92 30 108 Q36 84 46 106 Q52 94 58 124Z"/><path d="M116 124 Q124 84 134 106 Q142 76 150 104 Q158 90 166 124Z"/><path d="M62 124 Q70 100 76 112 Q82 98 88 124Z"/></g>
            <g fill="#f6d046"><path d="M24 124 Q30 104 36 114 Q40 104 46 124Z"/><path d="M128 124 Q134 100 142 112 Q148 100 154 124Z"/></g>
            <g fill="#2a1e1e"><rect x="0" y="122" width="200" height="78"/><rect x="30" y="98" width="22" height="26"/><path d="M41 74 Q30 88 34 98 H48 Q52 88 41 74Z"/>
            <rect x="88" y="82" width="26" height="42"/><path d="M101 52 Q86 70 91 82 H111 Q116 70 101 52Z"/><rect x="146" y="102" width="20" height="22"/><path d="M156 82 Q146 94 149 102 H163 Q166 94 156 82Z"/></g>
            <g fill="#f2b33d"><rect x="22" y="138" width="8" height="10"/><rect x="60" y="142" width="8" height="10"/><rect x="104" y="138" width="8" height="10"/><rect x="160" y="142" width="8" height="10"/></g>`,
        // Gutshaus, Birke, Frosch
        otcy: `<rect width="200" height="200" fill="#e3f0f4"/><rect y="140" width="200" height="60" fill="#8fbf6a"/>
            <rect x="70" y="86" width="100" height="56" fill="#f2e6c9"/><path d="M62 88 L120 58 L178 88Z" fill="#7e9b6e"/>
            <g fill="#fbfbfb"><rect x="98" y="94" width="6" height="48"/><rect x="112" y="94" width="6" height="48"/><rect x="126" y="94" width="6" height="48"/><rect x="140" y="94" width="6" height="48"/></g>
            <rect x="80" y="100" width="10" height="14" fill="#6fa8d6"/><rect x="152" y="100" width="10" height="14" fill="#6fa8d6"/>
            <rect x="30" y="50" width="8" height="96" fill="#f6f6f2"/><g fill="#2a2a2a"><rect x="30" y="70" width="5" height="2"/><rect x="33" y="96" width="5" height="2"/><rect x="30" y="120" width="5" height="2"/></g>
            <circle cx="34" cy="48" r="22" fill="#9dc46a"/><circle cx="20" cy="66" r="14" fill="#8fbf5a"/><circle cx="48" cy="64" r="14" fill="#8fbf5a"/>
            <g><ellipse cx="150" cy="178" rx="20" ry="11" fill="#4f9a3e"/><circle cx="141" cy="168" r="5" fill="#4f9a3e"/><circle cx="159" cy="168" r="5" fill="#4f9a3e"/>
            <circle cx="141" cy="167" r="2.2" fill="#fff"/><circle cx="159" cy="167" r="2.2" fill="#fff"/><circle cx="141" cy="167" r="1" fill="#2a2a2a"/><circle cx="159" cy="167" r="1" fill="#2a2a2a"/>
            <path d="M143 182 Q150 186 157 182" stroke="#2f6b2a" stroke-width="2" fill="none"/></g>`,
        // Kaukasus mit Reiter
        geroi: `<rect width="200" height="200" fill="#f4e3c8"/><circle cx="160" cy="44" r="16" fill="#f6c25a"/>
            <path d="M0 130 L46 52 L78 104 L112 36 L156 110 L176 80 L200 120 V200 H0Z" fill="#7d8aa3"/>
            <path d="M46 52 L36 70 L46 66 L56 70Z M112 36 L98 60 L112 54 L126 60Z M176 80 L169 92 L178 89 L184 94Z" fill="#fbfbfb"/>
            <path d="M0 150 Q60 130 120 148 T200 140 V200 H0Z" fill="#6f9a5a"/>
            <g fill="#2a2a2a"><path d="M70 168 Q74 154 92 154 Q108 154 112 160 L120 152 L124 156 L116 168 Z"/><rect x="74" y="166" width="4" height="16"/><rect x="84" y="166" width="4" height="16"/><rect x="102" y="166" width="4" height="16"/><rect x="110" y="166" width="4" height="16"/>
            <rect x="88" y="136" width="10" height="20" rx="3"/><circle cx="93" cy="131" r="6"/><rect x="86" y="124" width="14" height="4"/></g>
            <path d="M70 160 Q62 164 64 174" stroke="#2a2a2a" stroke-width="4" fill="none"/>`,
        // Mondnacht über Moskau, schwarzer Kater, fliegende Manuskriptseiten
        master: `<rect width="200" height="200" fill="#1f2a44"/><circle cx="140" cy="56" r="30" fill="#f6efc9"/><circle cx="150" cy="50" r="5" fill="#e6dcae"/>
            <g fill="#fff"><circle cx="30" cy="30" r="1.5"/><circle cx="70" cy="18" r="1.2"/><circle cx="96" cy="44" r="1.5"/><circle cx="182" cy="110" r="1.2"/><circle cx="20" cy="80" r="1.2"/></g>
            <g fill="#141b2e"><rect y="150" width="200" height="50"/><rect x="0" y="128" width="40" height="24"/><rect x="150" y="120" width="50" height="32"/><path d="M64 150 V112 H84 V150Z"/><path d="M74 86 Q62 102 66 112 H82 Q86 102 74 86Z"/></g>
            <g fill="#0b0b0b"><ellipse cx="118" cy="146" rx="22" ry="16"/><circle cx="134" cy="124" r="13"/><path d="M124 116 L126 102 L133 113Z M136 112 L144 102 L144 117Z"/></g>
            <path d="M98 150 Q82 146 86 130" stroke="#0b0b0b" stroke-width="6" fill="none" stroke-linecap="round"/>
            <circle cx="130" cy="122" r="2.6" fill="#f2c14e"/><circle cx="139" cy="122" r="2.6" fill="#f2c14e"/>
            <g fill="#fbf6ea" stroke="#c9bfa6" stroke-width="1"><rect x="30" y="56" width="18" height="24" transform="rotate(-18 39 68)"/><rect x="52" y="34" width="16" height="22" transform="rotate(14 60 45)"/><rect x="88" y="72" width="16" height="22" transform="rotate(-8 96 83)"/></g>`
    };

    // Zeilen mit mehreren Sätzen teilen, damit jeder Satz für sich antippbar ist – nur wenn die Übersetzung gleich viele hat.
    // z = Nummer der Zeile im Inhalt (darauf verweisen die Fragen)
    const teile = (t) => t.split(/(?<=[.!?…]»?)\s+(?=[«„–]?\s?\p{Lu})/u);
    const saetzeVon = (text) => text.zeilen.flatMap((zeile, z) => {
        const ru = teile(zeile.ru), de = teile(zeile.de);
        return ru.length === de.length ? ru.map((r, k) => ({ ru: r, de: de[k], z })) : [{ ...zeile, z }];
    });

    Gorod.bausteine.literatur = {
        start(ctx) {
            const G = Gorod;
            const daten = ctx.inhalt.literatur;
            const stimme = daten.stimme || 'weiblich';
            let text, saetze, i, richtig, fehlversuch, laufend = true, liestToken = 0;
            const q = (s) => ctx.tafel.querySelector(s);

            const buehne = document.createElement('div');
            buehne.className = 'buch-buehne';
            ctx.buehne.appendChild(buehne);

            function waehleText(weiter) {
                const n = daten.texte.length;
                ctx.stand.literatur_nr = ((ctx.stand.literatur_nr || 0) + (weiter ? 1 : 0)) % n;
                ctx.speichern();
                return daten.texte[ctx.stand.literatur_nr];
            }

            function buch() {
                buehne.innerHTML = `
                  <div class="buch">
                    <div class="buch-seite links"><svg viewBox="0 0 200 200" aria-hidden="true">${BILDER[text.bild] || ''}</svg></div>
                    <div class="buch-seite rechts">
                      <div class="buch-kopf"><span class="buch-autor">${G.esc(text.autor)}</span><span class="buch-titel">${G.esc(text.titel)}</span>${text.titel_de ? `<span class="buch-titel-de">${G.esc(text.titel_de)}</span>` : ''}</div>
                      <div class="buch-text">${saetze.map((s, n) => `
                        <div class="buch-zeile" data-n="${n}" data-z="${s.z}"><button type="button" class="satz-hoer" title="Diesen Satz vorlesen" aria-label="Diesen Satz vorlesen">🔊</button><span class="buch-satz"><span class="ru"></span><span class="de">${G.esc(s.de)}</span></span></div>`).join('')}</div>
                    </div>
                  </div>`;
                // Einfangphase: Wörter im Satz stoppen den Klick (kern.js), der Satz soll trotzdem vorgelesen werden
                buehne.querySelectorAll('.buch-zeile').forEach(b => b.addEventListener('click', () => satzLesen(b), true));
            }

            async function satzLesen(b) {
                const token = ++liestToken;           // hält das Vorlesen des ganzen Textes an
                buehne.querySelectorAll('.buch-zeile').forEach(x => { x.classList.remove('liest'); x.classList.add('da'); });
                b.classList.add('offen', 'liest');
                await ctx.sage(saetze[b.dataset.n].ru, stimme);
                if (token === liestToken) b.classList.remove('liest');
            }

            async function vorlesen() {
                const token = ++liestToken;
                const zeilen = [...buehne.querySelectorAll('.buch-zeile')];
                for (const z of zeilen) {
                    if (token !== liestToken || !laufend) return;
                    zeilen.forEach(x => x.classList.remove('liest'));
                    z.classList.add('da', 'liest');
                    z.scrollIntoView({ block: 'nearest', behavior: 'smooth' });   // lange Texte: Buchseite scrollt mit
                    await ctx.sage(saetze[z.dataset.n].ru, stimme);
                    if (token !== liestToken) return;
                    await G.pause(350);
                }
                if (token === liestToken) zeilen.forEach(x => x.classList.remove('liest'));
            }

            // ---------- Phase 1: lesen ----------
            function lesen(weiter) {
                text = waehleText(weiter);
                saetze = saetzeVon(text);
                buch();
                ctx.tafel.innerHTML = `
                  <header class="tafel-kopf">
                    <h2>Literatur</h2>
                    <p>Мари́я Ива́новна liest vor. Tippe auf einen Satz: Sie liest genau diesen Satz vor, so oft du willst, und du siehst die Übersetzung. Das angetippte Wort wird hier erklärt.</p>
                  </header>
                  <div class="lit-karte">
                    <div class="lit-titel">${G.esc(text.titel)}</div>${text.titel_de ? `<div class="lit-titel-de">${G.esc(text.titel_de)}</div>` : ''}
                    <div class="lit-autor">${G.esc(text.autor)}${text.jahr ? ` · ${G.esc(String(text.jahr))}` : ''}</div>
                    ${text.hinweis ? `<div class="wk-hinweis">💡 ${G.esc(text.hinweis)}</div>` : ''}
                  </div>
                  <div class="gram-box buch-gram" hidden></div>
                  <div class="knopf-reihe">
                    <button class="knopf-zweit" id="vorlesen">▶ Ganzen Text vorlesen</button>
                    <button class="knopf-haupt" id="zu-fragen">Fragen zum Text <span>→</span></button>
                  </div>`;
                // Wörter und Grammatik der Buchzeilen erklärt das Feld rechts in der Tafel
                const buchBox = q('.buch-gram');
                buehne.querySelectorAll('.buch-zeile').forEach(b => G.satz(b.querySelector('.ru'), saetze[b.dataset.n].ru, { box: buchBox, stimme, de: saetze[b.dataset.n].de, stumm: true }));
                q('#vorlesen').addEventListener('click', () => vorlesen());
                q('#zu-fragen').addEventListener('click', () => fragenStart());
                vorlesen();
            }

            // ---------- Phase 2: Fragen ----------
            function fragenStart() {
                liestToken++;
                buehne.querySelectorAll('.buch-zeile').forEach(x => x.classList.add('da'));
                buehne.querySelectorAll('.buch-zeile').forEach(x => x.classList.remove('liest'));
                i = 0; richtig = 0;
                ctx.tafel.innerHTML = `
                  <header class="tafel-kopf">
                    <h2>${G.esc(text.titel)}</h2>
                    <p>Fragen zum Text – der Text bleibt im Buch stehen.</p>
                  </header>
                  <div class="wo-frage">
                    <button class="hoer-knopf klein" id="nochmal" title="Nochmal hören">🔊</button>
                    <div><div class="fp-frage" id="frage"></div></div>
                  </div>
                  <div class="hilfe-zeile">
                    <button class="hilfe-knopf" id="uebersetzen" title="Frage auf Deutsch (zählt als Hilfe)"><span class="flagge" aria-hidden="true"></span>Übersetzung</button>
                    <span class="uebersetzung" id="uebersetzung"></span>
                  </div>
                  <div class="balken"><div id="balken-fuellung"></div></div>
                  <div class="wo-optionen" id="optionen"></div>
                  <div class="rueckmeldung" id="rueckmeldung"></div>
                  <div id="danach"></div>`;
                q('#nochmal').addEventListener('click', () => { const f = text.fragen[i]; if (f) ctx.sage(f.text, stimme); });
                q('#uebersetzen').addEventListener('click', () => {
                    const f = text.fragen[i]; if (!f) return;
                    fehlversuch = true;
                    q('#uebersetzung').textContent = `„${f.de}“`;
                    q('#uebersetzen').classList.add('benutzt');
                });
                frage();
            }

            function frage() {
                const f = text.fragen[i];
                if (!f || !laufend) return;
                fehlversuch = false;
                buehne.querySelectorAll('.buch-zeile').forEach(x => x.classList.remove('liest'));
                G.satz(q('#frage'), f.text, { stimme, de: f.de });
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
                ctx.sage(f.text, stimme);
            }

            function waehle(o, knopf, f) {
                if (!laufend || knopf.disabled) return;
                const rm = q('#rueckmeldung');
                if (o.ok) {
                    if (!fehlversuch) richtig++;
                    ctx.tafel.querySelectorAll('.wo-option').forEach(b => { b.disabled = true; });
                    knopf.classList.add('treffer');
                    if (f.zeile !== undefined) {
                        const zeile = [...buehne.querySelectorAll(`.buch-zeile[data-z="${f.zeile}"]`)];
                        zeile.forEach(z => z.classList.add('liest'));
                        if (zeile[0]) zeile[0].scrollIntoView({ block: 'nearest', behavior: 'smooth' });
                    }
                    rm.className = 'rueckmeldung gut';
                    rm.innerHTML = `✓ <strong></strong><br><span class="klein">${G.esc(o.de || '')}</span>`;
                    G.satz(rm.querySelector('strong'), o.text, { box: G.gramBox(rm), de: o.de });
                    ctx.sage(o.text, stimme);
                    q('#danach').innerHTML = `<button class="knopf-haupt" id="weiter">${i + 1 < text.fragen.length ? 'Weiter' : 'Ergebnis'} <span>→</span></button>`;
                    q('#weiter').addEventListener('click', () => {
                        i++;
                        q('#balken-fuellung').style.width = (i / text.fragen.length * 100) + '%';
                        if (i >= text.fragen.length) ende(); else frage();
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
                const n = text.fragen.length;
                const sterne = richtig === n ? 3 : richtig >= n - 1 ? 2 : 1;
                ctx.stand.literatur_gelesen = [...new Set([...(ctx.stand.literatur_gelesen || []), text.id])];
                ctx.speichern();
                q('#optionen').innerHTML = '';
                q('#rueckmeldung').className = 'rueckmeldung';
                q('#rueckmeldung').innerHTML = '';
                q('.wo-frage').classList.add('fertig');
                q('#danach').innerHTML = `
                  <div class="ergebnis">
                    <div class="sterne">${G.sterne(sterne)}</div>
                    <p><strong>${richtig} von ${n}</strong> auf Anhieb richtig.</p>
                    <p class="klein">Gelesen: ${daten.texte.filter(t => (ctx.stand.literatur_gelesen || []).includes(t.id)).length} von ${daten.texte.length} Texten.</p>
                    <div class="knopf-reihe">
                      <button class="knopf-zweit" id="nochmal-text">↻ Noch einmal</button>
                      <button class="knopf-haupt" id="naechster">Nächster Text <span>→</span></button>
                    </div>
                  </div>`;
                q('#nochmal-text').addEventListener('click', () => lesen(false));
                q('#naechster').addEventListener('click', () => lesen(true));
                ctx.sage(sterne === 3 ? 'Отли́чно! Пять!' : 'Хорошо́!', stimme);
            }

            lesen(false);
            return () => { laufend = false; liestToken++; buehne.remove(); };
        }
    };
})();
