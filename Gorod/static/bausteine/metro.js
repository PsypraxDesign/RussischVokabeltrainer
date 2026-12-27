// Baustein „Fahrt“ (Modul metro): einsteigen und losfahren, Ansagen hören, umsteigen, am Ziel ins Gebäude (Bahnhof, Flughafen).
//
// Nutzt inhalt.fahrt { ziele[{ id, ru, zusatz, de, icon, ankunft(_de), satz(_de), linien[{ farbe, nr, halte[{ st, ru, info{ru,de} }] }] }], texte{} }
// (werkzeuge/metro/fahrt.py). Im 3D-Raum fährt der Zug wirklich (raum3d.aktion, siehe Kopf von module/metro/raum3d.js); im gezeichneten Bild
// läuft dieselbe Fahrt als Linienplan mit Ansagen.
// Der Zug steht zu Beginn mit offenen Türen da: hineingehen, antippen oder „Einsteigen“ drücken – und er fährt ab. Alle Knöpfe der Lage
// stehen auch groß im Raum (aktion „knoepfe“). Man kann überall aussteigen und sich umsehen: Der Zug wartet, bis man wieder einsteigt.
(function () {
    const G = Gorod;
    const ohne = (t) => t.replace(/́/g, '');

    function fahrt(ctx) {
        const F = ctx.inhalt.fahrt, T = F.texte, R = ctx.raum3d;
        const q = (s) => ctx.tafel.querySelector(s);
        let nr = 0;                                              // jede neue Fahrt (und das Ende der Stufe) macht die alte ungültig
        const ziele = F.ziele.filter(z => G.module.some(m => m.id === z.id));

        // Raum-Befehl; ohne Raum vergeht nur etwas Zeit
        const raum = (name, daten, ersatz = 700) => (R ? Promise.resolve(R.aktion(name, daten)) : G.pause(ersatz));
        const drin = () => (R ? R.aktion('drin') : null);

        function text(name, h) {                                 // h = Halt; auf Deutsch steht der Name in lateinischer Schrift
            const t = T[name];
            return { ru: t.ru.replace('{st}', h ? h.ru : ''), de: t.de.replace('{st}', h ? h.de.replace(/ \(.*/, '') : '') };
        }

        // Aus dem Gebäude oder dem Stadteingang mitgebracht: an welcher Station man in die Metro kommt
        const herkunft = G.metroStart || ({ vysotka: 'universitet', bolshoi: 'teatralnaya' })[G.metroVon] || null;
        G.metroStart = G.metroVon = null;
        let hierSt = 'okhotny';                                  // Station, an der man vor der Fahrt steht
        const abSt = (z) => z.ab || 'okhotny';
        let einstieg = null;                                     // solange ein Zug wartet: hineingehen (Knopf oder Tipp auf Zug, Wagen, Tür)
        const imRaum = (liste) => { if (R) R.aktion('knoepfe', liste); };

        // ---------------- Vor dem Zug ----------------
        const linienBild = (z) => z.linien.map((l, i) => `${i ? '<span class="metro-um">переса́дка</span>' : ''}<span class="metro-chip" style="--linie:${l.farbe}">${l.nr}</span>`).join('');
        function auswahl() {
            const hier = ++nr;
            ctx.tafel.innerHTML = `
              <header class="tafel-kopf metro-kopf"><span class="metro-m">М</span><div><h2>${T.wohin.ru}</h2><p class="metro-frage">${T.wohin.de}</p></div></header>
              <p class="metro-los">${R ? 'Geh in den Wagen, dann fährt der Zug los. Oder drück auf <strong>Einsteigen</strong>.' : 'Drück auf dein Ziel, dann fährt der Zug los.'}</p>
              <div class="metro-ziele">${[...ziele].sort((a, b) => (abSt(b) === hierSt) - (abSt(a) === hierSt)).map(z => {
                  const n = z.linien.flatMap(l => l.halte).filter(h => h.st).length - z.linien.length;
                  return `<button class="metro-ziel" data-ziel="${z.id}">
                    <span class="metro-icon">${z.icon}</span>
                    <span class="metro-text"><span class="ru">${z.ru}</span><span class="zusatz">${z.zusatz}</span><span class="de">${z.de} · ${n} Halte${abSt(z) !== hierSt ? ` · ab ${z.ab_name ? ohne(z.ab_name) : 'Охотный Ряд'}` : ''}</span></span>
                    <span class="metro-linien">${linienBild(z)}</span></button>`;
              }).join('')}</div>
              <p class="klein metro-hinweis">Unterwegs hältst du an echten Moskauer Stationen. An jeder kannst du aussteigen und dich umsehen – der Zug wartet auf dich.</p>`;
            ctx.tafel.querySelectorAll('.metro-ziel').forEach(b => b.addEventListener('click', () => fahre(ziele.find(z => z.id === b.dataset.ziel))));
            if (!R || !ziele.length) return;
            // Der Zug an diesem Gleis (rote Linie) fährt zu den Bahnhöfen; zum Flughafen geht es vom Nachbarbahnhof aus
            const dieser = ziele.find(z => abSt(z) === hierSt) || ziele[0];
            imRaum(ziele.filter(z => abSt(z) === hierSt).map(z => ({ text: `${z.icon} Einsteigen – <span class="ru">${z.richtung}</span>`, titel: z.de, haupt: z === dieser, tat: () => fahre(z) })));
            einstieg = () => fahre(dieser);
            if (G.metroLos) { G.metroLos = false; fahre(dieser); return; }
            (async () => { while (hier === nr) { if (drin()) { fahre(dieser); return; } await G.pause(120); } })();
        }

        // ---------------- Fahrt ----------------
        async function fahre(z) {
            const hier = ++nr;
            const gilt = () => hier === nr;
            einstieg = null; imRaum(null);
            // alle Halte hintereinander; am Umsteigebahnhof beginnt die neue Linie
            const halte = [];
            z.linien.forEach((l, i) => l.halte.forEach((h, j) => {
                if (i && !j) { halte[halte.length - 1].um = l; return; }
                halte.push({ ...h, farbe: l.farbe });
            }));
            const n = halte.length;
            // zu Fuß von Station zu Station (Übergang): schwarz blenden, neue Station, Ansage
            const geheNach = async (st, zug, t) => { sprich(t); await raum('stelle', { st, zug }); hierSt = st; };
            const naechster = (i) => halte.findIndex((h, j) => j > i && h.st);
            let schnell = false, i = 0;

            ctx.tafel.innerHTML = `
              <header class="tafel-kopf metro-kopf"><span class="metro-chip gross" id="mf-chip"></span><div><h2 id="mf-ort"></h2><p id="mf-lage"></p></div></header>
              <div class="metro-ansage" id="mf-ansage"><div class="metro-satz"><span class="ru" id="mf-ru"></span></div><span class="de" id="mf-de"></span></div>
              <div class="gram-box" id="mf-gram" hidden></div>
              <div class="metro-tat" id="mf-tat"></div>
              <ol class="metro-plan" id="mf-plan">${halte.map((h, j) => `<li data-i="${j}" class="${h.st ? '' : 'durch'}" style="--linie:${h.farbe};--weiter:${(h.um || h).farbe}"><span class="punkt"></span>
                  <span class="name">${h.st ? h.ru : 'ещё ста́нции'}</span>${h.um ? `<span class="metro-um">переса́дка <span class="metro-chip klein" style="--linie:${h.um.farbe}">${h.um.nr}</span></span>` : ''}</li>`).join('')}</ol>
              <div class="metro-info" id="mf-info" hidden><span class="ru" id="mf-info-ru"></span><span class="de" id="mf-info-de"></span></div>
              <div class="gram-box" id="mf-info-gram" hidden></div>
              <div class="knopf-reihe metro-unten"><button class="knopf-zweit" id="mf-anders">↩ Anderes Ziel</button><button class="knopf-zweit" id="mf-schnell">⏩ Schneller ankommen</button></div>`;
            q('#mf-anders').addEventListener('click', () => { Stimmen.stop(); if (R) R.stufe('fahrt', true, false); auswahl(); });
            q('#mf-schnell').addEventListener('click', () => { schnell = true; q('#mf-schnell').disabled = true; Stimmen.stop(); weckAlle(); });

            // Schnell: wartende Schritte sofort beenden
            const wecker = new Set();
            const weckAlle = () => wecker.forEach(f => f());
            const oderSchnell = (p) => (schnell ? Promise.resolve() : new Promise(r => { const f = () => { wecker.delete(f); r(); }; wecker.add(f); Promise.resolve(p).then(f, f); }));
            const warte = (ms) => oderSchnell(G.pause(ms));

            // Ansagen kommen aus dem Lautsprecher: ort true = auf dem Bahnsteig (Halle), 'wagen' = im Zug, false = klare Stimme.
            // Der Knopf 🔊 neben dem Text liest immer klar vor.
            function sprich(t, ort = true, max = 9000) {
                if (R) R.aktion('still');                        // Bahnsteig-Durchsage weicht der Ansage zur Fahrt
                G.satz(q('#mf-ru'), t.ru, { box: q('#mf-gram'), de: t.de });
                q('#mf-gram').hidden = true;
                q('#mf-de').textContent = t.de;
                const alt = q('.metro-satz .satz-hoer'); if (alt) alt.remove();
                q('.metro-satz').prepend(G.hoerKnopf(t.ru));
                const a = q('#mf-ansage'); a.classList.remove('neu'); void a.offsetWidth; a.classList.add('neu');
                return oderSchnell(Promise.race([ctx.sage(t.ru, 'weiblich', { halle: R ? ort : false }), G.pause(max)]));
            }
            function zeigeInfo(h) {
                const b = q('#mf-info'); q('#mf-info-gram').hidden = true;
                b.hidden = !h.info; if (!h.info) return;
                G.satz(q('#mf-info-ru'), h.info.ru, { box: q('#mf-info-gram'), de: h.info.de });
                const alt = b.querySelector('.satz-hoer'); if (alt) alt.remove();
                b.prepend(G.hoerKnopf(h.info.ru));
                q('#mf-info-de').textContent = h.info.de;
            }
            // Knöpfe der Lage: [{ text, tat, haupt }] – null räumt ab
            function knoepfe(liste) {
                const b = q('#mf-tat'); b.innerHTML = '';
                (liste || []).forEach(l => {
                    const e = document.createElement('button');
                    e.className = l.haupt ? 'knopf-haupt' : 'knopf-zweit'; e.innerHTML = l.text; e.title = l.titel || '';
                    e.addEventListener('click', () => { e.blur(); l.tat(); }); b.appendChild(e);
                });
                imRaum(liste);
                if (!liste) einstieg = null;
            }
            function stand(faehrt) {
                const h = halte[i], l = z.linien.find(x => x.farbe === (h.um && umgestiegen ? h.um.farbe : h.farbe));
                q('#mf-chip').textContent = l.nr; q('#mf-chip').style.setProperty('--linie', l.farbe);
                const nx = halte[naechster(i)];
                q('#mf-ort').textContent = faehrt && nx ? nx.ru : h.ru; if (q('#mf-ort').textContent.includes('́')) G.betonungMalen && G.betonungMalen(q('#mf-ort'));
                q('#mf-lage').textContent = `${(faehrt && nx ? nx : h).de} · ${faehrt ? 'nächste Station' : 'du bist hier'}`;
                ctx.tafel.querySelectorAll('#mf-plan li').forEach(e => {
                    const j = +e.dataset.i;
                    e.classList.toggle('war', j < i); e.classList.toggle('hier', j === i); e.classList.toggle('faehrt', j === i && !!faehrt); e.classList.toggle('kommt', !!faehrt && j === naechster(i));
                });
                const da = q('#mf-plan li.hier'); if (da) { const p = q('#mf-plan'); p.scrollTop = da.offsetTop - p.offsetTop - 60; }
            }
            let umgestiegen = false;
            function plan(zug) {                                 // Linienplan auf den Bildschirmen im Zug
                if (!R) return;
                const l = z.linien[umgestiegen || (halte[i].um && zug === 'B') ? z.linien.length - 1 : 0];
                const nx = naechster(i), name = halte[nx], jetzt = l.halte.findIndex(h => h.ru === halte[i].ru && h.st);
                raum('plan', { zug, halte: l.halte.map(h => ({ ru: h.ru, farbe: l.farbe })), hier: jetzt, naechste: name ? l.halte.findIndex((h, j) => j > jetzt && h.st) : -1,
                    zeile: name ? `Следующая станция: ${ohne(name.ru)}` : `Станция ${ohne(halte[i].ru)}` });
            }
            // Wartet, bis der Besucher im Zug sitzt (Knopf oder selbst hineingelaufen); ohne Raum: bis zum Knopf
            async function einsteigen(gleis, knopf) {
                if (schnell) return;
                let ja = false;
                knoepfe([{ text: `${knopf} <span>→</span>`, haupt: true, titel: 'In den Wagen gehen', tat: () => { if (R) raum('rein', { gleis }); else ja = true; } }]);
                einstieg = () => { if (R) raum('rein', { gleis }); };
                while (gilt() && !schnell && !ja && !(R && drin() === gleis)) await G.pause(120);
                if (!gilt()) return;
                knoepfe(null);
                if (R && !schnell) await oderSchnell(G.pause(1300));                       // ganz hineingehen lassen, bevor die Türen schließen
            }

            // ---- zur ersten Station: Охо́тный Ряд oder der Übergang nebenan
            stand(false); zeigeInfo(halte[0]);
            q('#mf-de').textContent = '';
            if (z.davor) {                                       // erst zum Übergang (Rückweg vom Theater)
                if (hierSt !== z.davor.st) { await raum('stelle', { st: z.davor.st, zug: false }); hierSt = z.davor.st; if (!gilt()) return; }
                sprich(z.davor);
                let los = false;
                knoepfe([{ text: `🚶 ${z.davor.knopf} <span>→</span>`, haupt: true, tat: () => { los = true; } }]);
                while (gilt() && !schnell && !los) await G.pause(120);
                if (!gilt()) return;
                knoepfe(null);
                await raum('stelle', { st: halte[0].st, zug: true }); hierSt = halte[0].st; await warte(R ? 1200 : 1800); if (!gilt()) return;
            } else if (halte[0].st !== hierSt) {
                await geheNach(halte[0].st, true, z.anfahrt || text('uebergang', halte[0])); await warte(R ? 1200 : 1800); if (!gilt()) return;
            }
            plan('A');
            if (!schnell) await oderSchnell(raum('rein', { gleis: 'A' })); if (!gilt()) return;

            // ---- von Station zu Station
            while (i < n - 1) {
                if (schnell) break;
                const ziel = naechster(i), h = halte[ziel], durch = ziel > i + 1;
                const rede = sprich(text('ab', h), 'wagen'); await warte(1500); if (!gilt()) return;     // Türen schließen, während die Ansage läuft
                if (schnell) break;
                if (R && !drin()) { await einsteigen('A', 'Wieder einsteigen'); if (!gilt()) return; continue; }     // zwischendurch hinausgelaufen
                await raum('ab', {}, 400); if (!gilt()) return;
                if (halte[i].um) umgestiegen = true;
                stand(true); q('#mf-info').hidden = true;
                if (durch) {                                     // Strecke mit Stationen, die es hier nicht gibt
                    await rede; await warte(1500); if (!gilt()) return;
                    if (!schnell) { await sprich(halte[i + 1].info, 'wagen'); await warte(900); } if (!gilt()) return;
                }
                if (schnell) break;
                if (!R) await warte(1800); else await oderSchnell(raum('halt', { st: h.st }));
                if (!gilt()) return;
                if (schnell) break;
                i = ziel; stand(false); zeigeInfo(h); plan('A');
                if (i === n - 1) break;
                if (h.um) {
                    await sprich(text('umsteigen', h)); if (!gilt()) return;
                    if (schnell) break;
                    const u = { bereit: false };
                    knoepfe([{ text: '🚶 Umsteigen <span>→</span>', haupt: true, titel: 'Aussteigen und hinüber zum anderen Gleis', tat: () => { u.bereit = true; } }]);
                    while (gilt() && !schnell && !u.bereit && !(R && !drin())) await G.pause(120);
                    if (!gilt()) return;
                    if (schnell) break;
                    knoepfe(null);
                    const rede = sprich(text('drueben'));
                    if (drin()) await oderSchnell(raum('raus')); if (!gilt()) return;
                    raum('weg'); await warte(R ? 2500 : 600); if (!gilt()) return;
                    await rede; await warte(R ? 9000 : 0); if (!gilt()) return;     // Zeit für eine Durchsage auf dem Bahnsteig
                    plan('B');
                    const kommt = raum('kommt', { gleis: 'B' }, 1500);
                    await sprich(text('zug_kommt')); await oderSchnell(kommt); if (!gilt()) return;
                    if (schnell) break;
                    sprich(text('zug_da'));
                    await einsteigen('B', 'In die gelbe Linie einsteigen'); if (!gilt()) return; umgestiegen = true; stand(false);
                    continue;
                }
                // Halt: kurz stehen; wer aussteigt, sieht sich um, der Zug wartet
                const an = sprich(text('an', h)); let bleib = false;
                knoepfe([{ text: '👀 Aussteigen und umsehen', titel: 'Der Zug wartet auf dich', tat: () => { bleib = true; raum('raus'); if (!R) knoepfe(null); } }]);
                await an; if (!gilt()) return;
                for (let t = 0; t < 45 && gilt() && !schnell && !bleib && !(R && !drin()); t++) await G.pause(100);
                if (!gilt()) return;
                if (!schnell && R && (bleib || !drin())) {
                    while (gilt() && !schnell && drin()) await G.pause(120);
                    await einsteigen('A', 'Weiterfahren'); if (!gilt()) return;
                }
                knoepfe(null);
            }
            // ---- am Ziel
            if (schnell) { knoepfe(null); i = n - 1; umgestiegen = z.linien.length > 1; await raum('sprung', { st: halte[i].st }, 200); if (!gilt()) return; stand(false); zeigeInfo(halte[i]); plan('A'); }
            schnell = false; q('#mf-schnell').hidden = true;
            sprich({ ru: `${text('an', halte[i]).ru} ${z.ankunft}`, de: `${text('an', halte[i]).de} ${z.ankunft_de}` });
            const hinaus = async () => {
                knoepfe(null); Stimmen.stop();
                if (drin()) await Promise.race([raum('raus'), G.pause(5000)]);
                if (gilt()) { nr++; G.oeffneModul(z.id, z.satz, z.satz_de); }
            };
            const ausgang = () => knoepfe([{ text: `${z.icon} Aussteigen und hinaus <span>→</span>`, haupt: true, titel: z.de, tat: hinaus }]);
            if (!z.danach) { ausgang(); return; }
            // erst noch zu Fuß zur Nachbarstation, dort geht es hinaus
            const d = z.danach;
            knoepfe([{ text: `🚶 ${d.knopf} <span>→</span>`, haupt: true, titel: 'Aussteigen und zu Fuß weiter', tat: async () => {
                knoepfe(null);
                if (drin()) await Promise.race([raum('raus'), G.pause(5000)]);
                if (!gilt()) return;
                await geheNach(d.st, false, d); if (!gilt()) return;
                q('#mf-ort').textContent = d.name; q('#mf-lage').textContent = 'du bist hier';
                zeigeInfo(d);
                sprich({ ru: z.ankunft, de: z.ankunft_de });
                ausgang();
            } }]);
        }

        // Im Wagen und auf dem Bahnsteig kann man auch hier alles antippen: Name als kleine Meldung
        ctx.beiKlick = (hs) => {
            const w = ctx.inhalt.woerter.find(x => x.hotspot === hs); if (!w) return;
            if (einstieg && !drin() && ['hs-poezd', 'hs-vagon', 'hs-dver', 'hs-okno', 'hs-sidenye', 'hs-poruchen'].includes(hs)) { G.toast(`${ohne(w.ru)} – ${w.de}`); einstieg(); return; }
            ctx.markiere(hs, 'gewaehlt', 1500); G.toast(`${ohne(w.ru)} – ${w.de}`);
            if (Stimmen.ruhe() > 300) ctx.sage(w.ru);
        };
        // wer aus der Universität oder dem Theater kommt, steht gleich an der richtigen Station
        (async () => {
            if (herkunft) { hierSt = herkunft; await raum('stelle', { st: herkunft, zug: herkunft !== 'teatralnaya' }, 100); }
            auswahl();
        })();
        return () => { nr++; ctx.entmarkiere('gewaehlt'); };
    }
    Gorod.bausteine.fahrt = { klickbar: true, start: fahrt };
})();
