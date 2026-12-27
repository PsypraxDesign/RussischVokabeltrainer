// Mitmach-Versuche im psychologischen Labor (Übungsart „versuch“ in uebung.js): Der Lernende ist selbst Versuchsperson.
// Keine Bewertung der Person, nichts wird gespeichert. Gorod.versuche[name](box, ctx, fertig, raum) zeichnet in box;
// fertig() blendet „Weiter“ ein. aus() in der Rückgabe hält laufende Zeitgeber an.
(function () {
    const stil = document.createElement('style');
    stil.textContent = `.vs{display:flex;flex-direction:column;gap:12px}.vs-buehne{position:relative;border:1.5px solid var(--grau-hell);border-radius:16px;background:#fbf8ef;padding:12px;min-height:150px;display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:10px}
.vs canvas{width:100%;max-width:460px;border-radius:10px}.vs-gross{font-family:var(--schrift-ru);font-size:46px;font-weight:700}.vs-satz .ru{font-family:var(--schrift-ru);font-size:20px;font-weight:700;display:block}.vs-satz .de{display:block;font-size:15px;opacity:.75}
.vs-reihe{display:flex;gap:8px;flex-wrap:wrap;justify-content:center}.vs-knopf{min-height:42px;padding:6px 14px;border:1.5px solid var(--grau-hell);border-bottom-width:3px;border-radius:12px;background:var(--papier);font-family:var(--schrift-ru);font-size:19px;font-weight:700;color:var(--tinte);cursor:pointer}
.vs-knopf.an{background:#dcefe4;border-color:var(--malachit)}.vs-knopf:disabled{opacity:.5;cursor:default}.vs-blase{display:flex;align-items:center;gap:8px;background:#fff;border:1.5px solid var(--grau-hell);border-radius:14px;padding:6px 12px;animation:rein .3s both}`;
    document.head.appendChild(stil);

    const el = (html) => { const d = document.createElement('div'); d.innerHTML = html.trim(); return d.firstChild; };

    // Gerüst: Satz (russisch antippbar, deutsch darunter), Bühne, Knopfreihe; Zeitgeber werden gesammelt
    function geruest(box) {
        const G = Gorod, w = el('<div class="vs"><div class="vs-satz"></div><div class="gram-box" hidden></div><div class="vs-buehne"></div><div class="vs-reihe"></div></div>');
        box.appendChild(w);
        const uhren = new Set();
        let lebt = true;
        const g = {
            w, G, buehne: w.querySelector('.vs-buehne'), reihe: w.querySelector('.vs-reihe'), lebt: () => lebt,
            nach(ms, fn) { const t = setTimeout(() => { uhren.delete(t); if (lebt && w.isConnected) fn(); }, ms); uhren.add(t); return t; },
            sage(ru, de, stumm) {
                const s = w.querySelector('.vs-satz');
                s.innerHTML = `<span class="ru"></span><span class="de">${G.esc(de)}</span>`;
                G.satz(s.querySelector('.ru'), ru, { box: w.querySelector('.gram-box'), de });
                w.querySelector('.gram-box').hidden = true;
                s.querySelector('.ru').prepend(G.hoerKnopf(ru, 'erzaehler'));
                if (!stumm) Stimmen.sage(ru);
            },
            knopf(text, fn, titel) {
                const b = el(`<button class="vs-knopf">${G.esc(text)}</button>`);
                if (titel) b.title = titel;
                b.addEventListener('click', () => fn(b));
                g.reihe.appendChild(b);
                return b;
            },
            leer() { g.reihe.innerHTML = ''; g.buehne.innerHTML = ''; },
            aus() { lebt = false; uhren.forEach(clearTimeout); uhren.clear(); },
        };
        return g;
    }

    // 1. Würfe zählen: während man zählt, läuft ein Gorilla durch das Bild
    function wuerfe(box, ctx, fertig) {
        const g = geruest(box);
        const WUERFE = 11, DAUER = 1100;
        const c = el('<canvas width="460" height="240"></canvas>'), x = c.getContext('2d');
        const orte = [[90, 150], [230, 100], [370, 155]];
        const folge = [0];
        for (let i = 0; i < WUERFE; i++) folge.push((folge[i] + 1 + (i * 7 + 3) % 2) % 3);
        const mensch = (px, py, f) => { x.fillStyle = f; x.beginPath(); x.ellipse(px, py + 34, 18, 34, 0, 0, 7); x.fill(); x.fillStyle = '#eec3a2'; x.beginPath(); x.arc(px, py - 12, 14, 0, 7); x.fill(); };
        const gorilla = (px, py) => { x.fillStyle = '#33333a'; x.beginPath(); x.ellipse(px, py + 30, 27, 36, 0, 0, 7); x.fill(); x.beginPath(); x.arc(px, py - 14, 19, 0, 7); x.fill(); x.fillStyle = '#85808a'; x.beginPath(); x.ellipse(px, py - 8, 11, 10, 0, 0, 7); x.fill(); x.fillStyle = '#111'; [-5, 5].forEach(d => { x.beginPath(); x.arc(px + d, py - 17, 2.4, 0, 7); x.fill(); }); };
        function male(t) {
            x.fillStyle = '#e8e2d2'; x.fillRect(0, 0, 460, 240); x.fillStyle = '#c9b48c'; x.fillRect(0, 205, 460, 35);
            if (t !== null) { const q = (t / (WUERFE * DAUER) - 0.25) / 0.6; if (q > 0 && q < 1) gorilla(-40 + q * 540, 142); }
            orte.forEach(([px, py], i) => mensch(px, py, ['#f4f0e6', '#f4f0e6', '#f4f0e6'][i]));
            if (t === null) return;
            const k = Math.min(WUERFE - 1, Math.floor(t / DAUER)), p = Math.min(1, t / DAUER - k), a = orte[folge[k]], b = orte[folge[k + 1]];
            x.fillStyle = '#d0473b'; x.beginPath(); x.arc(a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p - Math.sin(p * Math.PI) * 55, 11, 0, 7); x.fill();
        }
        g.buehne.appendChild(c); male(null);
        g.sage('Счита́йте, ско́лько раз бро́сят мяч.', 'Zählen Sie, wie oft der Ball geworfen wird.', true);
        const film = (danach) => {
            const start = performance.now();
            const bild = (jetzt) => {
                if (!g.lebt() || !c.isConnected) return;
                const t = jetzt - start;
                male(Math.min(t, WUERFE * DAUER - 1));
                if (t < WUERFE * DAUER) requestAnimationFrame(bild); else danach();
            };
            requestAnimationFrame(bild);
        };
        const frage = () => {
            g.reihe.innerHTML = '';
            g.sage('Ско́лько бы́ло броско́в?', 'Wie viele Würfe waren es?');
            [9, 10, 11, 12, 13].forEach(n => g.knopf(String(n), () => {
                g.reihe.innerHTML = '';
                g.sage('А вы заме́тили гори́ллу?', 'Und haben Sie den Gorilla bemerkt?');
                const antworte = (ja) => {
                    g.reihe.innerHTML = '';
                    g.sage(ja ? 'Отли́чно. Мно́гие её не замеча́ют.' : 'Мно́гие её не замеча́ют. Посмотри́те ещё раз!',
                        `${ja ? 'Sehr gut. Viele bemerken ihn nicht.' : 'Viele bemerken ihn nicht. Schauen Sie noch einmal hin!'} (${n === WUERFE ? 'Ihre Zahl stimmt' : 'Es waren 11 Würfe'}.)`);
                    g.knopf('Ещё раз', () => film(() => {}), 'Noch einmal ansehen');
                    fertig();
                };
                g.knopf('Да, заме́тил(а)', () => antworte(true), 'Ja, bemerkt');
                g.knopf('Нет', () => antworte(false), 'Nein');
            }));
        };
        const los = g.knopf('Нача́ть', () => { los.remove(); Stimmen.stop(); film(frage); }, 'Los');
        return g;
    }

    // 2. Silben merken, Ablenkung, wiedererkennen
    function silben(box, ctx, fertig) {
        const g = geruest(box);
        const ALLE = ['ДЭК', 'ЗУФ', 'МИВ', 'РОХ', 'ТЫЖ', 'ГАЦ', 'НЭП', 'ЛУШ', 'ФИЦ', 'БОЖ', 'ВЭГ', 'ХЮМ'];
        const misch = g.G.mischen(ALLE), gezeigt = misch.slice(0, 6);
        g.sage('Запо́мните э́ти сло́ги.', 'Merken Sie sich diese Silben.', true);
        const zeige = (i) => {
            if (i >= gezeigt.length) return ablenkung(0);
            g.buehne.innerHTML = `<span class="vs-gross">${gezeigt[i]}</span>`;
            g.nach(1800, () => zeige(i + 1));
        };
        const RECHNEN = [['3 + 4', 7, [6, 8]], ['9 − 5', 4, [3, 5]], ['6 + 7', 13, [12, 14]]];
        const ablenkung = (i) => {
            g.leer();
            if (i >= RECHNEN.length) return frage();
            const [aufgabe, richtig, falsch] = RECHNEN[i];
            g.sage('А тепе́рь посчита́йте.', 'Und jetzt rechnen Sie.', i > 0);
            g.buehne.innerHTML = `<span class="vs-gross">${aufgabe}</span>`;
            g.G.mischen([richtig, ...falsch]).forEach(n => g.knopf(String(n), (b) => { if (n === richtig) ablenkung(i + 1); else b.disabled = true; }));
        };
        const frage = () => {
            g.sage('Каки́е сло́ги вы ви́дели? Вы́берите шесть.', 'Welche Silben haben Sie gesehen? Wählen Sie sechs.');
            const wahl = new Set();
            ALLE.forEach(s => g.knopf(s, (b) => {
                if (wahl.has(s)) wahl.delete(s); else if (wahl.size < 6) wahl.add(s);
                b.classList.toggle('an', wahl.has(s));
                if (wahl.size === 6) zeigen.hidden = false;
            }));
            const zeigen = g.knopf('Гото́во', () => {
                const n = [...wahl].filter(s => gezeigt.includes(s)).length;
                g.leer();
                g.buehne.innerHTML = `<span class="vs-gross">${gezeigt.join(' ')}</span>`;
                g.sage('Э́ббингауз обнару́жил: мы забыва́ем быстре́е всего́ в нача́ле.', `Ebbinghaus fand heraus: Am schnellsten vergessen wir am Anfang. (Sie haben ${n} der 6 wiedererkannt – das ist nur ein Spiel, kein Test.)`);
                fertig();
            }, 'Fertig');
            zeigen.hidden = true;
        };
        const los = g.knopf('Нача́ть', () => { los.remove(); zeige(0); }, 'Los');
        return g;
    }

    // 3. Pawlows Versuch am Modell: Metronom + Futter, später nur das Metronom
    function signal(box, ctx, fertig, raum) {
        const g = geruest(box);
        let paare = 0, takt = false, futter = false;
        g.buehne.innerHTML = '<span class="vs-gross" id="vs-takt">🔔</span><span class="vs-gross" id="vs-hund">🐕</span><span class="vs-gross" id="vs-tropfen">🧪</span>';
        const feld = (id) => g.buehne.querySelector('#vs-' + id);
        feld('takt').textContent = '⏱️';
        const tick = (n) => { for (let i = 0; i < n; i++) g.nach(i * 450, () => { feld('takt').style.transform = `rotate(${i % 2 ? 18 : -18}deg)`; raum('metronom', i % 2 ? 1 : -1); }); g.nach(n * 450, () => { feld('takt').style.transform = ''; raum('metronom', 0); }); };
        const speichel = (menge) => { feld('tropfen').textContent = '🧪' + '💧'.repeat(menge); raum('speichel', menge); };
        g.sage('Снача́ла нажми́те «Метроно́м», пото́м «Еда́».', 'Drücken Sie zuerst „Metronom“, dann „Futter“.', true);
        const m = g.knopf('Метроно́м', () => {
            tick(5);
            if (paare >= 3) {
                m.disabled = true; e.disabled = true;
                g.nach(1800, () => { speichel(3); g.sage('Еды́ нет, а слюна́ течёт!', 'Es gibt kein Futter, und trotzdem fließt Speichel!'); });
                g.nach(5200, () => { g.sage('Метроно́м стал сигна́лом. Э́то усло́вный рефле́кс.', 'Das Metronom ist zum Signal geworden. Das ist ein bedingter Reflex.'); fertig(); });
                return;
            }
            takt = true; speichel(0); feld('hund').textContent = '🐕';
            g.sage('Метроно́м стучи́т. Тепе́рь да́йте еду́.', 'Das Metronom tickt. Geben Sie jetzt das Futter.', paare > 0);
        }, 'Metronom');
        const e = g.knopf('Еда́', () => {
            futter = true; feld('hund').textContent = '🐕🍲'; speichel(3);
            if (!takt) { g.sage('Соба́ка ви́дит еду́, и течёт слюна́. Э́то безусло́вный рефле́кс.', 'Der Hund sieht Futter, und Speichel fließt. Das ist ein unbedingter Reflex.'); return; }
            takt = false; paare++;
            if (paare < 3) g.sage(paare === 1 ? 'Хорошо́. Ещё раз: метроно́м, пото́м еда́.' : 'И ещё оди́н раз.', paare === 1 ? 'Gut. Noch einmal: Metronom, dann Futter.' : 'Und noch ein Mal.', true);
            else g.sage('А тепе́рь то́лько метроно́м. Нажми́те!', 'Und jetzt nur das Metronom. Drücken Sie!');
        }, 'Futter');
        return g;
    }

    // 4. Linienlänge: drei andere antworten zuerst, und zwar falsch
    function linie(box, ctx, fertig) {
        const g = geruest(box);
        const bild = (l, t) => `<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:190px;gap:6px"><div style="width:8px;height:${l}px;background:#1d1d1f;border-radius:4px"></div><b>${t}</b></div>`;
        g.buehne.innerHTML = `<div style="display:flex;gap:34px;align-items:flex-end">${bild(110, '●')}<div style="width:2px;height:170px;background:#bbb"></div>${bild(75, 'А')}${bild(110, 'Б')}${bild(145, 'В')}</div>`;
        g.sage('Кака́я ли́ния тако́й же длины́?', 'Welche Linie ist genauso lang?', true);
        const antworten = () => {
            g.reihe.innerHTML = '';
            ['А', 'Б', 'В'].forEach(t => g.knopf(t, () => {
                g.reihe.innerHTML = '';
                g.sage(t === 'Б' ? 'Вы сказа́ли то, что ви́дели.' : t === 'В' ? 'Вы согласи́лись с гру́ппой. Так быва́ет ча́сто.' : 'Интере́сно! Посмотри́те ещё раз на ли́нии.',
                    t === 'Б' ? 'Sie haben gesagt, was Sie sehen.' : t === 'В' ? 'Sie haben der Gruppe zugestimmt. Das kommt oft vor.' : 'Interessant! Schauen Sie noch einmal auf die Linien.');
                g.nach(3200, () => g.sage('В о́пыте А́ша лю́ди соглаша́лись с гру́ппой приме́рно в тре́ти слу́чаев.', 'Bei Asch schlossen sich die Leute in etwa einem Drittel der Fälle der Gruppe an.'));
                fertig();
            }));
        };
        const stimmen = [['Пе́рвый', 'maennlich'], ['Втора́я', 'weiblich'], ['Тре́тий', 'maennlich']];
        const reden = (i) => {
            if (i >= stimmen.length) { g.sage('А вы как ду́маете?', 'Und was meinen Sie?'); return antworten(); }
            const [wer, stimme] = stimmen[i], satz = i === 2 ? 'Коне́чно, ли́ния В.' : 'Ли́ния В.';
            const b = el(`<div class="vs-blase"><small>${wer}:</small><b>${satz}</b><small>${i === 2 ? 'Natürlich Linie В.' : 'Linie В.'}</small></div>`);
            b.prepend(g.G.hoerKnopf(satz, stimme));
            g.reihe.appendChild(b);
            Stimmen.sage(satz, stimme);
            g.nach(2000, () => reden(i + 1));
        };
        const los = g.knopf('Послу́шать други́х', () => { los.remove(); reden(0); }, 'Die anderen anhören');
        return g;
    }

    // 5. Zeigarnik: vier Aufgaben, zwei werden unterbrochen
    function puzzle(box, ctx, fertig) {
        const g = geruest(box);
        const AUF = [
            { name: 'слова́', de: 'Wörter', sep: '', frage: 'Собери́те сло́во из трёх сло́гов.', teile: ['ко', 'ро', 'ва'], ganz: true },
            { name: 'чи́сла', de: 'Zahlen', frage: 'По поря́дку, пожа́луйста!', teile: ['2', '5', '7', '9'], ganz: false },
            { name: 'дни', de: 'Wochentage', frage: 'Дни по поря́дку!', teile: ['понеде́льник', 'вто́рник', 'среда́'], ganz: true },
            { name: 'бу́квы', de: 'Buchstaben', frage: 'Бу́квы по алфави́ту!', teile: ['А', 'Б', 'В', 'Г', 'Д'], ganz: false },
        ];
        const DE = { 'Собери́те сло́во из трёх сло́гов.': 'Setzen Sie das Wort aus drei Silben zusammen.', 'По поря́дку, пожа́луйста!': 'Der Reihe nach, bitte!', 'Дни по поря́дку!': 'Die Tage der Reihe nach!', 'Бу́квы по алфави́ту!': 'Die Buchstaben nach dem Alphabet!' };
        const aufgabe = (i) => {
            g.leer();
            if (i >= AUF.length) return frage();
            const a = AUF[i];
            g.sage(a.frage, DE[a.frage], true);
            const ziel = el('<span class="vs-gross"></span>');
            g.buehne.appendChild(ziel);
            let n = 0;
            const halt = a.ganz ? a.teile.length : a.teile.length - 1;
            g.G.mischen(a.teile.map((t, k) => ({ t, k }))).forEach(({ t, k }) => g.knopf(t, (b) => {
                if (k !== n) return;
                b.disabled = true; n++;
                ziel.textContent += (ziel.textContent ? (a.sep !== undefined ? a.sep : ' ') : '') + t;
                if (n === halt) {
                    g.reihe.innerHTML = '';
                    g.sage(a.ganz ? 'Гото́во! Да́льше.' : 'Стоп! Да́льше друго́е зада́ние.', a.ganz ? 'Fertig! Weiter.' : 'Stopp! Weiter mit der nächsten Aufgabe.');
                    g.nach(2200, () => aufgabe(i + 1));
                }
            }));
        };
        const frage = () => {
            g.sage('Каки́е зада́ния вы по́мните лу́чше всего́? Вы́берите два.', 'An welche Aufgaben erinnern Sie sich am besten? Wählen Sie zwei.');
            const wahl = new Set();
            AUF.forEach((a, i) => g.knopf(a.name, (b) => {
                if (wahl.has(i)) wahl.delete(i); else if (wahl.size < 2) wahl.add(i);
                b.classList.toggle('an', wahl.has(i));
                if (wahl.size === 2) g.nach(400, ergebnis);
            }, a.de));
            let fertigGezeigt = false;
            const ergebnis = () => {
                if (fertigGezeigt || wahl.size !== 2) return;
                fertigGezeigt = true;
                g.reihe.innerHTML = '';
                g.buehne.innerHTML = '<span>Unterbrochen waren: <b>чи́сла</b> (Zahlen) und <b>бу́квы</b> (Buchstaben).</span>';
                g.sage('Зейга́рник нашла́: пре́рванное по́мнят лу́чше. Но по́здние о́пыты э́то не всегда́ подтвержда́ют.', 'Seigarnik fand: Unterbrochenes behält man besser. Spätere Versuche bestätigen das aber nicht immer.');
                fertig();
            };
        };
        const los = g.knopf('Нача́ть', () => { los.remove(); aufgabe(0); }, 'Los');
        g.sage('Четы́ре ма́леньких зада́ния.', 'Vier kleine Aufgaben.', true);
        return g;
    }

    Gorod.versuche = { wuerfe, silben, signal, linie, puzzle };
})();
