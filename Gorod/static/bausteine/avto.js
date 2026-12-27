// Baustein „Losfahren“ (Stufe avto): man sitzt am Steuer, die Straße zieht vorbei (gemalt, kein 3D – läuft auf jedem Rechner).
// Nutzt inhalt.avto = { titel, titel_de, knopf, text, landschaft: 'stadt'|'tundra', wagen: 'auto'|'jeep', start: 'garage'|…,
//   wer{}, worte{ id: [ru, de, satz, satz_de] }, schritte[], dinge[{ typ, s, seite }], ziel{ modul, knopf, de, satz, satz_de } }
// Schritte (m = Meter Fahrt davor): sage · tat (im Bild das Richtige antippen) · wahl (links/rechts/geradeaus) · frage · ankunft.
// Daten: werkzeuge/gorod_alltag/avto.py. Neue Gegend: Eintrag in LAND (Himmel, Boden, Dinge am Rand).
(function () {
    const G = Gorod;
    const STIMMEN = { papa: 'maennlich', navi: 'weiblich', mama: 'weiblich', fahrer: 'maennlich' };
    const PFEIL = { links: ['⬅', 'нале́во'], gerade: ['⬆', 'пря́мо'], rechts: ['➡', 'напра́во'] };
    const RICHTUNG_DE = { links: 'nach links', gerade: 'geradeaus', rechts: 'nach rechts' };
    const zufall = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

    // ---------------- Gegenden: Farben und was am Rand steht (alle 9 m je Seite) ----------------
    const LAND = {
        stadt: {
            himmel: ['#8fc3ea', '#e6f0f4'], boden: ['#79a35a', 'trava'], strasse: '#5b5e66', wolken: true,
            rand(i, seite) { const z = zufall(i * 2 + (seite > 0 ? 1 : 0)); return z < 0.42 ? 'dom' : z < 0.68 ? 'derevo' : z < 0.82 ? 'fonar' : z < 0.9 ? 'ostanovka' : null; },
        },
        tundra: {
            himmel: ['#0b1438', '#41507e'], boden: ['#dfe6ef', 'sneg'], strasse: '#77808f', wolken: false, polarlicht: true,
            rand(i, seite) { const z = zufall(i * 2 + (seite > 0 ? 1 : 0)); return z < 0.25 ? 'kamen' : z < 0.55 ? 'beryozka' : z < 0.75 ? 'stolb' : z < 0.8 ? 'olen' : z < 0.88 ? 'sopka' : null; },
        },
    };

    // Motorgeräusch, im Browser erzeugt (keine Tondatei): Zündtakt aus zwei Sägezähnen, Rasseln und Fahrtwind aus Rauschen.
    // Leerlauf im Stand, beim Fahren drei Gänge; der Geländewagen läuft tiefer und rauer. Leise genug, dass die Ansagen verständlich bleiben.
    function motorklang(jeep) {
        let ac = null, teile = null, laeuft = false, ab = 0, warTempo = -1;
        const erlaubt = () => !G.stand.motor_aus && Stimmen.darfTon();
        function baue() {
            if (teile) return true;
            const AC = window.AudioContext || window.webkitAudioContext;
            if (!AC) return false;
            ac = new AC();
            const laut = ac.createGain(), tief = ac.createBiquadFilter(), knurr = ac.createWaveShaper(), mess = ac.createAnalyser();
            laut.gain.value = 0; tief.type = 'lowpass'; tief.frequency.value = 420; tief.Q.value = 0.8;
            knurr.curve = Float32Array.from({ length: 257 }, (_, i) => Math.tanh((i / 128 - 1) * 2.2));
            const ton = (form, stark) => { const o = ac.createOscillator(), g = ac.createGain(); o.type = form; g.gain.value = stark; o.connect(g).connect(knurr); o.start(); return o; };
            const zuend = ton('sawtooth', 0.5), halb = ton('sawtooth', jeep ? 0.42 : 0.26), ober = ton('triangle', 0.3);
            const puffer = ac.createBuffer(1, ac.sampleRate * 2, ac.sampleRate), d = puffer.getChannelData(0);
            for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
            const rausch = ac.createBufferSource(); rausch.buffer = puffer; rausch.loop = true;
            const rassel = ac.createBiquadFilter(), rasselG = ac.createGain(), takt = ac.createGain(), wind = ac.createBiquadFilter(), windG = ac.createGain();
            rassel.type = 'bandpass'; rassel.frequency.value = jeep ? 900 : 1300; rassel.Q.value = 0.9; rasselG.gain.value = 0; takt.gain.value = jeep ? 0.16 : 0.07;
            zuend.connect(takt).connect(rasselG.gain);           // das Rasseln pulst im Zündtakt
            wind.type = 'bandpass'; wind.frequency.value = 500; wind.Q.value = 0.5; windG.gain.value = 0;
            rausch.connect(rassel).connect(rasselG).connect(laut); rausch.connect(wind).connect(windG).connect(laut); rausch.start();
            knurr.connect(tief).connect(laut); laut.connect(mess).connect(ac.destination);
            teile = { laut, tief, zuend, halb, ober, windG, mess };
            return true;
        }
        function dreh(drehzahl, tempo) {
            const f = drehzahl / 30, t = ac.currentTime;         // Vierzylinder: zwei Zündungen je Umdrehung
            teile.zuend.frequency.setTargetAtTime(f, t, 0.12); teile.halb.frequency.setTargetAtTime(f / 2, t, 0.12); teile.ober.frequency.setTargetAtTime(f * 3.01, t, 0.12);
            teile.tief.frequency.setTargetAtTime(300 + drehzahl * 0.22, t, 0.15);
            teile.windG.gain.setTargetAtTime(tempo / 16 * 0.32, t, 0.4);
            if (laeuft && t > ab) teile.laut.gain.setTargetAtTime(0.1 + tempo / 16 * 0.07, t, 0.15);
        }
        const leer = jeep ? 720 : 850;
        const aus = () => { if (laeuft && teile) teile.laut.gain.setTargetAtTime(0, ac.currentTime, 0.18); laeuft = false; warTempo = -1; };
        return {
            anlassen() {                                         // Anlasser: kurzes Orgeln, dann springt er an
                if (!erlaubt() || !baue()) return;
                ac.resume();
                const t = ac.currentTime, o = ac.createOscillator(), g = ac.createGain(), w = ac.createOscillator(), wg = ac.createGain(), fi = ac.createBiquadFilter();
                o.type = 'sawtooth'; o.frequency.value = jeep ? 74 : 96; w.type = 'square'; w.frequency.value = 9; wg.gain.value = 0.045; fi.type = 'lowpass'; fi.frequency.value = 900;
                g.gain.setValueAtTime(0.06, t); g.gain.setValueAtTime(0.06, t + 0.65); g.gain.linearRampToValueAtTime(0, t + 0.75);
                w.connect(wg).connect(g.gain); o.connect(fi).connect(g).connect(teile.laut.context.destination); o.start(t); w.start(t); o.stop(t + 0.78); w.stop(t + 0.74);
                teile.zuend.frequency.setValueAtTime(1900 / 30, t + 0.6); teile.halb.frequency.setValueAtTime(1900 / 60, t + 0.6);
                teile.laut.gain.setTargetAtTime(0.17, t + 0.6, 0.05); ab = t + 0.9; laeuft = true; warTempo = -1;
            },
            takt(an, tempo) {                                    // je Bild aufgerufen
                if (!an || !erlaubt()) { if (laeuft && (!an ? ac.currentTime > ab : true)) aus(); return; }
                if (!laeuft) { if (!baue()) return; ac.resume(); laeuft = true; ab = 0; warTempo = -1; }
                if (ac.currentTime < ab || (warTempo >= 0 && Math.abs(tempo - warTempo) < 0.05)) return;
                warTempo = tempo;
                const gang = tempo < 5 ? [0, 5] : tempo < 10 ? [3, 10] : [6, 17];
                dreh(tempo < 0.1 ? leer : leer + 250 + 1500 * (tempo - gang[0]) / (gang[1] - gang[0]), tempo);
            },
            aus,
            ruhe(ja) { if (ac) { if (ja) ac.suspend(); else ac.resume(); } },
            ende() { if (ac) { aus(); const a = ac; ac = teile = null; setTimeout(() => a.close(), 700); } },
            messen() { if (!teile) return { laut: 0, hz: 0, laeuft }; const d = new Float32Array(2048); teile.mess.getFloatTimeDomainData(d); return { laut: Math.sqrt(d.reduce((a, x) => a + x * x, 0) / d.length), spitze: Math.max(...d.map(Math.abs)), hz: teile.zuend.frequency.value, laeuft }; },
        };
    }

    function avto(ctx) {
        const F = ctx.inhalt.avto, L = LAND[F.landschaft] || LAND.stadt, jeep = F.wagen === 'jeep';
        const q = (s) => ctx.tafel.querySelector(s);
        const huelle = document.createElement('div');
        huelle.className = 'av-buehne';
        huelle.innerHTML = '<canvas></canvas><div class="av-schild" hidden></div>';
        const cv = huelle.querySelector('canvas'), c = cv.getContext('2d'), schild = huelle.querySelector('.av-schild');
        const klang = motorklang(ctx.inhalt.avto.wagen === 'jeep'), tonKnopf = document.createElement('button');
        tonKnopf.type = 'button'; tonKnopf.className = 'av-ton'; huelle.appendChild(tonKnopf);
        const tonText = () => { tonKnopf.textContent = G.stand.motor_aus ? '🔇 Motor aus' : '🔊 Motor'; tonKnopf.title = G.stand.motor_aus ? 'Motorgeräusch einschalten' : 'Motorgeräusch ausschalten'; };
        tonKnopf.addEventListener('click', () => { G.stand.motor_aus = !G.stand.motor_aus; G.speichern(); tonText(); tonKnopf.blur(); }); tonText();
        huelle.kurve = () => (bogen ? bogen.weg / bogen.LANG : null);
        huelle.klang = () => klang.messen();                     // für Prüfskripte
        const versteckt = () => klang.ruhe(document.hidden); document.addEventListener('visibilitychange', versteckt);

        let lauf = 0, nr = 0, fehler = 0;                    // lauf: macht alte Rückrufe ungültig
        let s = 0, ziel_s = 0, tempo = 0, lenk = 0, angekommen = null;
        let bogen = null, gier = 0, lkwAb = -1e9;            // bogen: läuft gerade eine Kurve; gier: Blickrichtung über alles (Himmel); lkwAb: hier zuletzt abgebogen
        let motor = false, gurt = false, tor = F.start === 'garage' ? 0 : 1, torZiel = tor, ampel = null, leute = 0, leuteWeg = 0, hinten = false, navi = null,
            amZiel = false, abbiegen = null, ansage = '', ansagen = () => {}, radMitte = 0;        // abbiegen(r): offene Kreuzung – Lenkrad, Gas und Pfeiltasten wählen die Richtung
        const DREH_VOLL = 1.25;                                 // Stellung II des Zündschlosses (Bogenmaß)
        let dreh = 0, drehZiel = 0, zug = null, vonSelbst = false, amSchloss = false, ruettelt = 0, schloss = { x: 0, y: 0 };
        let treffer = [], offen = null, raf = 0, letzt = 0, blink = null, schmutz = true;

        // Jede Frage nach der Richtung steht vor einer Kreuzung (fehlt sie in den Daten, kommt sie dazu); ABZWEIGE: wo es links oder rechts weitergeht
        const DINGE = F.dinge.slice(), ABZWEIGE = [], UEBER = 16;
        F.schritte.reduce((ort, S) => {
            const hier = ort + (S.m || 0);
            if (S.art !== 'wahl') return hier;
            let k = DINGE.find(d => d.typ === 'kreuzung' && d.s > hier && d.s < hier + 25);
            if (!k) DINGE.push(k = { typ: 'kreuzung', s: hier + 13, seite: 0 });
            if (S.richtung !== 'gerade') ABZWEIGE.push({ s: hier, K: k.s });
            return hier + UEBER;
        }, 0);
        const naechste = () => ABZWEIGE.find(a => a.K > s - 0.5 && s < a.s + UEBER - 0.01);

        // ================= Zeichnen =================
        let W = 1280; const H = 720, HOR = 270, F_ = 520, AUGE = 1.35, CAM = 1.7;
        // Beim Abbiegen schaut die Kamera schräg auf die Straßen: blick(X, z) rechnet aus dem Straßenraum in den Kameraraum.
        // Aufrecht Stehendes (Häuser, Laternen) bekommt über `fuss` seinen Fußpunkt in der Kamera und zeichnet sich von dort aus wie immer.
        let blick = null, fuss = null;
        const xx = (X, z) => W / 2 + F_ * (fuss ? fuss.x + X - fuss.X : X - CAM) / z;
        const yy = (Y, z) => HOR + F_ * (AUGE - Y) / z;
        const hit = (wort, x1, y1, x2, y2) => treffer.push([wort, Math.min(x1, x2), Math.min(y1, y2), Math.max(x1, x2), Math.max(y1, y2)]);
        const vieleck = (farbe, ...p) => { c.fillStyle = farbe; c.beginPath(); c.moveTo(p[0][0], p[0][1]); for (let i = 1; i < p.length; i++) c.lineTo(p[i][0], p[i][1]); c.fill(); };
        const rund = (farbe, x, y, w, h, r) => { c.fillStyle = farbe; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); };
        const kreis = (farbe, x, y, r) => { c.fillStyle = farbe; c.beginPath(); c.arc(x, y, Math.max(0, r), 0, 7); c.fill(); };
        const schrift = (t, x, y, g, farbe, gewicht = 800) => { c.fillStyle = farbe; c.font = `${gewicht} ${g}px Manrope, sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(t, x, y); };
        // Boden-Trapez zwischen den Tiefen z1 < z2 und den Breiten X1, X2
        const NAH = 2.2;
        function band(farbe, X1, X2, z1, z2) {
            const e = [[X1, z1], [X2, z1], [X2, z2], [X1, z2]].map(([X, z]) => (blick ? blick(X, z) : [X - CAM, z])), aus = [];
            for (let i = 0; i < 4; i++) {                       // alles hinter der Scheibe abschneiden
                const [ax, az] = e[i], [bx, bz] = e[(i + 1) % 4];
                if (az >= NAH) aus.push([ax, az]);
                if ((az >= NAH) !== (bz >= NAH)) { const t = (NAH - az) / (bz - az); aus.push([ax + (bx - ax) * t, NAH]); }
            }
            if (aus.length > 2) vieleck(farbe, ...aus.map(([x, z]) => [W / 2 + F_ * x / z, yy(0, z)]));
        }

        function himmel(zeit) {
            const g = c.createLinearGradient(0, 0, 0, HOR); g.addColorStop(0, L.himmel[0]); g.addColorStop(1, L.himmel[1]);
            c.fillStyle = g; c.fillRect(0, 0, W, HOR + 1); hit('nebo', 0, 0, W, HOR);
            const mal = W + 320, wickeln = (x) => ((x + 160) % mal + mal) % mal - 160;
            if (L.wolken) [[0.18, 90, 1], [0.55, 60, 0.7], [0.84, 130, 1.2]].forEach(([a, y, gr]) => {
                const x = wickeln(W * a - gier * F_);
                [[0, 0, 34], [36, 8, 26], [-36, 10, 24], [8, -16, 26]].forEach(([dx, dy, r]) => kreis('rgba(255,255,255,.88)', x + dx * gr, y + dy * gr, r * gr));
                hit('oblako', x - 62 * gr, y - 42 * gr, x + 62 * gr, y + 34 * gr);
            });
            if (L.polarlicht) for (let k = 0; k < 3; k++) {
                c.beginPath();
                for (let x = 0; x <= W; x += 40) { const y = 60 + k * 45 + Math.sin((x + gier * F_) / 170 + k * 2 + zeit / 1600) * 34; x ? c.lineTo(x, y) : c.moveTo(x, y); }
                c.strokeStyle = `rgba(${k === 1 ? '150,120,255' : '90,255,170'},.28)`; c.lineWidth = 26; c.stroke();
                hit('siyanie', 0, 40 + k * 45, W, 90 + k * 45);
            }
        }

        function strasse() {
            c.fillStyle = L.boden[0]; c.fillRect(0, HOR, W, H - HOR); hit(L.boden[1], 0, HOR, W, H);
            if (bogen) { hit('doroga', 0, HOR + 40, W, H); bogen.boden(); }
            else {
                gerade(s, 0, 120);
                for (let z = 2.2, z2; z < 100; z = z2) { z2 = z * 1.35; treffer.push(['doroga', xx(-3.5, z), yy(0, z2), xx(3.5, z), yy(0, z)]); }
            }
            if (F.landschaft === 'tundra') { const g = c.createLinearGradient(0, H, 0, HOR); g.addColorStop(0, 'rgba(255,238,180,.45)'); g.addColorStop(1, 'rgba(255,238,180,0)'); vieleck(g, [W / 2 - 560, H], [W / 2 + 420, H], [W / 2 + 60, HOR + 14], [W / 2 - 60, HOR + 14]); }
        }
        // Ein Stück gerade Straße im eigenen Raum: Gehweg, Fahrbahn, Randlinien, Mittelstreifen (ort = Straßenmeter bei z = 0)
        const GEHWEG = F.landschaft === 'tundra' ? '#c9d2df' : '#b9b3a6', LINIE = 'rgba(255,255,255,.75)';
        function gerade(ort, z1, z2) {
            band(GEHWEG, -4.7, 4.7, z1, z2); band(L.strasse, -3.5, 3.5, z1, z2);
            for (const X of [-3.3, 3.3]) band(LINIE, X - 0.07, X + 0.07, z1, z2);
            for (let z = z1 - (((ort + z1) % 6) + 6) % 6; z < Math.min(z2, 90); z += 6) band('#f2efe6', -0.08, 0.08, z, z + 2.6);
        }
        // Querstraße in der Tiefe z, mit Gehweg und Linien; mitte: die Fahrbahn der Kreuzung selbst bleibt frei
        function quer(z) {
            for (const [a, b] of [[-120, -3.5], [3.5, 120]]) band(GEHWEG, a, b, z - 4.7, z + 4.7);
            band(L.strasse, -120, 120, z - 3.5, z + 3.5);
            for (const [a, b] of [[-120, -4.7], [4.7, 120]]) for (const d of [-3.3, 3.3]) band(LINIE, a, b, z + d - 0.07, z + d + 0.07);
            for (let x = 6; x < 80; x += 6) { band('#f2efe6', x, x + 2.6, z - 0.08, z + 0.08); band('#f2efe6', -x - 2.6, -x, z - 0.08, z + 0.08); }
        }

        function mensch(x, y, e, h, farbe, wort) {
            c.fillStyle = '#33363d'; c.fillRect(x - e * 0.17, y - h * 0.42, e * 0.13, h * 0.42); c.fillRect(x + e * 0.04, y - h * 0.42, e * 0.13, h * 0.42);
            rund(farbe, x - e * 0.25, y - h * 0.8, e * 0.5, h * 0.42, e * 0.12); kreis('#e3b896', x, y - h * 0.89, e * 0.16);
            kreis('#222', x - e * 0.055, y - h * 0.9, e * 0.022); kreis('#222', x + e * 0.055, y - h * 0.9, e * 0.022);
            hit(wort, x - e * 0.3, y - h, x + e * 0.3, y);
        }

        // Fahrzeuge auf der Straße: entgegen (links), voraus (Lastwagen, rechts). X = Mitte in Metern
        function gegenauto(z, farbe) {
            const e = F_ / z, x = xx(-1.75, z), y = yy(0, z);
            c.fillStyle = '#16181c'; c.fillRect(x - e * 0.85, y - e * 0.45, e * 0.35, e * 0.45); c.fillRect(x + e * 0.5, y - e * 0.45, e * 0.35, e * 0.45);
            rund(farbe, x - e * 0.95, y - e * 1.05, e * 1.9, e * 0.8, e * 0.2); rund(farbe, x - e * 0.7, y - e * 1.6, e * 1.4, e * 0.65, e * 0.25);
            rund('#9fc4de', x - e * 0.58, y - e * 1.5, e * 1.16, e * 0.45, e * 0.12);
            kreis('#fff3b0', x - e * 0.65, y - e * 0.7, e * 0.14); kreis('#fff3b0', x + e * 0.65, y - e * 0.7, e * 0.14);
            hit('mashina', x - e * 0.95, y - e * 1.6, x + e * 0.95, y);
        }
        function lastwagen(z) {
            const e = F_ / z, x = xx(1.9, z), y = yy(0, z);
            c.fillStyle = '#16181c'; c.fillRect(x - e * 1.1, y - e * 0.6, e * 0.4, e * 0.6); c.fillRect(x + e * 0.7, y - e * 0.6, e * 0.4, e * 0.6);
            rund('#2f5f86', x - e * 1.2, y - e * 2.8, e * 2.4, e * 2.3, e * 0.12); c.strokeStyle = 'rgba(255,255,255,.45)'; c.lineWidth = Math.max(1, e * 0.05); c.beginPath(); c.moveTo(x, y - e * 2.75); c.lineTo(x, y - e * 0.55); c.stroke();
            if (e > 14) schrift('ХЛЕБ', x, y - e * 1.75, e * 0.55, '#ffe9a6');
            for (const dx of [-1.05, 0.75]) rund('#d93a2b', x + dx * e, y - e * 0.8, e * 0.3, e * 0.18, e * 0.05);
            hit('gruzovik', x - e * 1.2, y - e * 2.8, x + e * 1.2, y);
        }
        const autos = (ort) => [0, 1].map(k => [8 + (((k * 47 + 20 - s * 1.8) % 94) + 94) % 94, ['#c9a227', '#7a2f3f'][k]]).filter(([z]) => !DINGE.some(d => d.typ === 'kreuzung' && Math.abs(d.s - ort - z) < 6));
        function verkehr() {
            if (F.landschaft !== 'stadt' || tor < 1 || bogen) return;
            // Entgegenkommende Autos: nähern sich doppelt so schnell, wie man selbst fährt
            autos(s).sort((a, b) => b[0] - a[0]).forEach(([z, f]) => gegenauto(z, f));
        }
        function voraus() {                                   // nicht, wo vorn etwas zum Halten steht
            if (F.landschaft !== 'stadt' || tor < 1 || ampel === 'rot' || bogen) return;
            if (DINGE.some(d => (FLACH[d.typ] && d.typ !== 'kreuzung' || MITTIG[d.typ]) && d.s - s > 2 && d.s - s < 48)) return;
            const z = 20 + Math.max(0, 70 - (s - lkwAb) * 1.2);      // nach dem Abbiegen fährt ein anderer weit voraus, man holt ihn langsam ein
            lastwagen(z);
        }

        // ---------------- Dinge am Rand und auf der Straße, von fern nach nah
        const MALE = {
            dom(X, z, i) {
                const e = F_ / z, b = (4 + zufall(i) * 3) * e, h = (5 + zufall(i + 7) * 9) * e, x = xx(X + Math.sign(X) * 3, z), y = yy(0, z);
                rund(['#d9b48f', '#c9d3df', '#e3c5b5', '#cfd9c0', '#e6dcc3'][Math.floor(zufall(i + 3) * 5)], x - b / 2, y - h, b, h, 2);
                c.fillStyle = '#8c5a45'; c.fillRect(x - b / 2 - e * 0.2, y - h - e * 0.35, b + e * 0.4, e * 0.35);
                if (e > 7) for (let r = 0; r * 2.2 * e + 2 * e < h; r++) for (let k = 0; k < 3; k++) { c.fillStyle = zufall(i + r * 5 + k) > 0.75 ? '#ffe9a6' : '#57738f'; c.fillRect(x - b / 2 + b * (0.12 + k * 0.3), y - h + e * (0.6 + r * 2.2), b * 0.16, e * 1.2); }
                hit('dom', x - b / 2, y - h, x + b / 2, y);
            },
            derevo(X, z, i) {
                const e = F_ / z, x = xx(X, z), y = yy(0, z), h = (3 + zufall(i) * 1.5) * e;
                c.fillStyle = '#6a4a30'; c.fillRect(x - e * 0.13, y - h * 0.55, e * 0.26, h * 0.55);
                kreis('#3f7d3a', x, y - h * 0.72, e * 1.1); kreis('#4f9447', x - e * 0.55, y - h * 0.6, e * 0.75); kreis('#4f9447', x + e * 0.55, y - h * 0.62, e * 0.8);
                hit('derevo', x - e * 1.3, y - h * 0.72 - e * 1.1, x + e * 1.3, y);
            },
            fonar(X, z) {
                const e = F_ / z, x = xx(X, z), y = yy(0, z), h = 5 * e, n = -Math.sign(X);
                c.strokeStyle = '#3b4048'; c.lineWidth = Math.max(1, e * 0.12); c.beginPath(); c.moveTo(x, y); c.lineTo(x, y - h); c.lineTo(x + n * e, y - h - e * 0.2); c.stroke();
                kreis('#f4e6a8', x + n * e, y - h - e * 0.12, e * 0.22);
                hit('fonar', x - e * 0.4, y - h - e * 0.5, x + n * e * 1.3, y);
            },
            ostanovka(X, z) {
                const e = F_ / z, x = xx(X + Math.sign(X) * 0.6, z), y = yy(0, z);
                c.fillStyle = 'rgba(160,200,230,.6)'; c.fillRect(x - 1.5 * e, y - 2.4 * e, 3 * e, 1.7 * e);
                c.fillStyle = '#2f5f86'; c.fillRect(x - 1.7 * e, y - 2.7 * e, 3.4 * e, 0.3 * e); c.fillRect(x - 1.5 * e, y - 2.4 * e, 0.12 * e, 2.4 * e); c.fillRect(x + 1.38 * e, y - 2.4 * e, 0.12 * e, 2.4 * e);
                if (e > 9) schrift('А', x, y - 2 * e, e * 0.7, '#1d3f5e');
                hit('ostanovka', x - 1.7 * e, y - 2.7 * e, x + 1.7 * e, y);
                [[-0.75, '#8a3b5a', 1.7], [0.6, '#3d6f66', 1.55]].forEach(([dx, f, gross]) => mensch(x + dx * e, y, e, gross * e, f, 'passazhir'));
            },
            kamen(X, z, i) {
                const e = F_ / z, x = xx(X + Math.sign(X) * zufall(i) * 2, z), y = yy(0, z);
                vieleck('#6d7585', [x - e, y], [x - e * 0.5, y - e * 0.8], [x + e * 0.3, y - e], [x + e, y]); vieleck('#f4f7fb', [x - e * 0.5, y - e * 0.8], [x + e * 0.3, y - e], [x + e * 0.55, y - e * 0.6]);
                hit('kamen', x - e, y - e, x + e, y);
            },
            beryozka(X, z, i) {
                const e = F_ / z, x = xx(X + Math.sign(X) * zufall(i) * 1.5, z), y = yy(0, z);
                c.strokeStyle = '#4a4440'; c.lineWidth = Math.max(1, e * 0.08);
                for (const [dx, h] of [[-0.5, 1.2], [0, 1.6], [0.55, 1.1], [0.2, 0.9]]) { c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + dx * e * 0.4, y - h * e * 0.6, x + dx * e, y - h * e); c.stroke(); }
                hit('beryozka', x - e * 0.7, y - e * 1.6, x + e * 0.7, y);
            },
            stolb(X, z) {
                const e = F_ / z, x = xx(Math.sign(X) * 4.3, z), y = yy(0, z);
                c.fillStyle = '#c8452f'; c.fillRect(x - e * 0.08, y - e * 1.8, e * 0.16, e * 1.8); c.fillStyle = '#f4f4f4'; c.fillRect(x - e * 0.08, y - e * 1.3, e * 0.16, e * 0.3);
                hit('stolb', x - e * 0.4, y - e * 1.8, x + e * 0.4, y);
            },
            olen(X, z) {
                const e = F_ / z, x = xx(X + Math.sign(X) * 2, z), y = yy(0, z);
                c.strokeStyle = '#6b5341'; c.lineWidth = Math.max(1, e * 0.16); c.lineCap = 'round';
                for (const dx of [-0.6, -0.35, 0.35, 0.6]) { c.beginPath(); c.moveTo(x + dx * e, y); c.lineTo(x + dx * e, y - e * 0.9); c.stroke(); }
                rund('#8a6f58', x - e * 0.8, y - e * 1.5, e * 1.6, e * 0.7, e * 0.3); rund('#8a6f58', x + e * 0.45, y - e * 2.1, e * 0.45, e * 0.8, e * 0.2);
                c.lineWidth = Math.max(1, e * 0.07); for (const d of [-0.4, 0.35]) { c.beginPath(); c.moveTo(x + e * 0.65, y - e * 2.05); c.lineTo(x + e * (0.65 + d), y - e * 2.75); c.lineTo(x + e * (0.65 + d * 1.6), y - e * 2.5); c.stroke(); }
                hit('olen', x - e * 0.9, y - e * 2.8, x + e * 1.3, y);
            },
            sopka(X, z, i) {
                const e = F_ / z, x = xx(Math.sign(X) * (14 + zufall(i) * 8), z), y = yy(0, z);
                vieleck('#9aa6ba', [x - 9 * e, y], [x - 2 * e, y - 4.5 * e], [x + 3 * e, y - 3.5 * e], [x + 9 * e, y]); vieleck('#eef2f8', [x - 4.6 * e, y - 2.8 * e], [x - 2 * e, y - 4.5 * e], [x + 3 * e, y - 3.5 * e], [x + 4.5 * e, y - 2.7 * e]);
                hit('sopka', x - 7 * e, y - 4.5 * e, x + 7 * e, y);
            },
            svetofor(X, z) {
                const x = xx(4.1, z), y = yy(0, z), e = F_ / z * 1.45;
                c.fillStyle = '#3b4048'; c.fillRect(x - e * 0.09, y - e * 3.2, e * 0.18, e * 3.2);
                rund('#1d2126', x - e * 0.42, y - e * 4.6, e * 0.84, e * 1.9, e * 0.15);
                [['rot', '#ff3b2e'], ['gelb', '#ffc21f'], ['gruen', '#2fd65a']].forEach(([n, f], k) => kreis((ampel || 'gruen') === n ? f : '#3a3f46', x, y - e * (4.25 - k * 0.58), e * 0.25));
                hit('svetofor', x - e * 0.6, y - e * 4.7, x + e * 0.6, y);
            },
            znak60(X, z) {
                const x = xx(4.3, z), y = yy(0, z), e = F_ / z * 1.45;
                c.fillStyle = '#8b929b'; c.fillRect(x - e * 0.06, y - e * 2.4, e * 0.12, e * 2.4);
                kreis('#d93a2b', x, y - e * 3, e * 0.75); kreis('#fff', x, y - e * 3, e * 0.57); if (e > 5) schrift('60', x, y - e * 3, e * 0.68, '#16181c');
                hit('znak60', x - e * 0.8, y - e * 3.8, x + e * 0.8, y);
            },
            kreuzung(X, z) {
                quer(z);
                if (!blick && z > -1) hit('perekryostok', 0, yy(0, z + 3.5), W, yy(0, Math.max(NAH, z - 3.5)));
            },
            perekhod(X, z) {
                const a = Math.max(2.3, z - 1.4), b = z + 1.4;
                if (b <= a) return;
                for (let x0 = -3.1; x0 < 3.2; x0 += 0.95) band('#f4f1ea', x0, x0 + 0.5, a, b);
                if (!blick) hit('perekhod', xx(-3.5, a), yy(0, b), xx(3.5, a), yy(0, a));
                if (leuteWeg < 1) [[-1.4, '#c0533f'], [0.7, '#3d6fa8'], [2.2, '#6f8f4a']].forEach(([px, f], k) => {
                    const e = F_ / z, x = xx(px - leuteWeg * 7 - (leute ? (1 - leute) * 3 : 0), z), y = yy(0, z), h = (k === 1 ? 1.25 : 1.75) * e;
                    mensch(x, y, e, h, f, 'peshekhod');
                });
            },
            ukazatel(X, z, i, d) {
                const e = F_ / z, x = xx(5.6, z), y = yy(0, z), text = (d && d.text) || '';
                c.fillStyle = '#8b929b'; c.fillRect(x - 1.3 * e, y - e * 1.8, e * 0.12, e * 1.8); c.fillRect(x + 1.2 * e, y - e * 1.8, e * 0.12, e * 1.8);
                rund('#1f5f9e', x - 2.1 * e, y - e * 3, 4.2 * e, e * 1.3, e * 0.15);
                if (e > 6) schrift(text, x, y - e * 2.35, e * (text.length > 9 ? 0.4 : 0.65), '#fff');
                hit('ukazatel', x - 2.1 * e, y - e * 3, x + 2.1 * e, y);
            },
            rentiere(X, z) {                                  // ziehen über die Straße, dann ab nach links
                if (leuteWeg >= 1) return;
                [-1.6, 0.6, 2.4].forEach((px, k) => MALE.olen(px - 2 * Math.sign(px) - leuteWeg * 8, z + k * 0.7));
            },
            schlagbaum(X, z) {
                const e = F_ / z, y = yy(0, z), a = xx(-3.6, z), b = xx(3.9, z), h = y - e * 1.15;
                const hx = xx(5.4, z);
                rund('#2c4a7a', hx - e, y - e * 2.6, e * 2, e * 2.6, e * 0.1); c.fillStyle = '#ffe9a6'; c.fillRect(hx - e * 0.55, y - e * 2.1, e * 1.1, e * 0.8);
                vieleck('#eef2f8', [hx - e * 1.2, y - e * 2.6], [hx, y - e * 3.2], [hx + e * 1.2, y - e * 2.6]);
                hit('budka', hx - e * 1.2, y - e * 3.2, hx + e * 1.2, y);
                c.fillStyle = '#4a4f57'; c.fillRect(b - e * 0.15, y - e * 1.4, e * 0.3, e * 1.4);
                for (let i = 0; i < 10; i++) { c.fillStyle = i % 2 ? '#f4f4f4' : '#d93a2b'; c.fillRect(a + (b - a) * i / 10, h, (b - a) / 10 + 1, e * 0.24); }
                hit('shlagbaum', a, h - e * 0.15, b, h + e * 0.4);
            },
            // Am Ziel: groß und mittig vor der Scheibe, das Auto rollt darauf zu
            am_ziel_tanke(X, z) {
                const e = F_ / z, x = xx(0, z), y = yy(0, z);
                rund('#d8dde4', x + 3.6 * e, y - 3 * e, 4.4 * e, 3 * e, 2); c.fillStyle = '#57738f'; c.fillRect(x + 4 * e, y - 2.3 * e, 3.6 * e, 1.5 * e);
                if (e > 9) { rund('#20303f', x + 4.2 * e, y - 2.9 * e, 3.2 * e, 0.5 * e, 3); schrift('МАГАЗИН', x + 5.8 * e, y - 2.65 * e, e * 0.34, '#ffe9a6'); }
                c.fillStyle = '#eef0f2'; for (const dx of [-4.6, 4.2]) c.fillRect(x + dx * e, y - 2.9 * e, 0.4 * e, 2.9 * e);
                rund('#eef0f2', x - 5.6 * e, y - 3.15 * e, 11.2 * e, 0.3 * e, 2); rund('#1f8a5b', x - 5.6 * e, y - 3.8 * e, 11.2 * e, 0.7 * e, 0.1 * e);
                schrift('ЗАПРАВКА № 3', x, y - 3.45 * e, e * 0.52, '#fff');
                [[-3.4, '3'], [2.8, '4']].forEach(([dx, nr]) => {
                    rund('#9aa0a8', x + (dx - 0.35) * e, y - 0.18 * e, 1.3 * e, 0.18 * e, 2);
                    rund('#eef0f2', x + dx * e, y - 1.8 * e, 0.6 * e, 1.65 * e, 0.08 * e); rund('#1f8a5b', x + (dx - 0.03) * e, y - 2.25 * e, 0.66 * e, 0.5 * e, 0.08 * e);
                    kreis('#fff', x + (dx + 0.3) * e, y - 2 * e, 0.17 * e); schrift(nr, x + (dx + 0.3) * e, y - 2 * e, e * 0.26, '#1f8a5b');
                    c.fillStyle = '#1b2a22'; c.fillRect(x + (dx + 0.08) * e, y - 1.55 * e, 0.44 * e, 0.3 * e);
                });
                hit('zapravka', x - 5.6 * e, y - 3.8 * e, x + 8 * e, y);
            },
            am_ziel_haus(X, z) {
                const e = F_ / z, x = xx(0, z), y = yy(0, z);
                rund('#d9b48f', x - 6 * e, y - 4.6 * e, 12 * e, 4.6 * e, 2); vieleck('#8c5a45', [x - 6.5 * e, y - 4.5 * e], [x, y - 6.4 * e], [x + 6.5 * e, y - 4.5 * e]);
                for (const dx of [-5, -3.6, 2.8, 4.2]) { c.fillStyle = '#ffe9a6'; c.fillRect(x + dx * e, y - 3.4 * e, 0.9 * e, 1.2 * e); c.strokeStyle = '#8c5a45'; c.lineWidth = Math.max(1, e * 0.07); c.strokeRect(x + dx * e, y - 3.4 * e, 0.9 * e, 1.2 * e); }
                hit('dom', x - 6 * e, y - 6.4 * e, x + 6 * e, y);
                c.fillStyle = '#4b4f47'; c.fillRect(x - 2.1 * e, y - 2.7 * e, 4.2 * e, 2.7 * e);
                c.fillStyle = '#9fb0a0'; c.fillRect(x - 2.1 * e, y - 2.7 * e, 4.2 * e, 0.55 * e);        // hochgerolltes Tor
                c.fillStyle = '#6d716a'; c.fillRect(x - 1.5 * e, y - 1.3 * e, 1.1 * e, 0.16 * e); c.fillRect(x + 0.5 * e, y - 1.1 * e, 0.9 * e, 1.1 * e);
                hit('garazh', x - 2.1 * e, y - 2.7 * e, x + 2.1 * e, y);
                rund('#f3ead2', x - 1.3 * e, y - 3.45 * e, 2.6 * e, 0.6 * e, 3); schrift('ГАРАЖ № 7', x, y - 3.15 * e, e * 0.36, '#8a3b2f');
            },
            tserkov(X, z) {
                const e = F_ / z * 0.85, x = xx(-7.6, z), y = yy(0, z);
                c.fillStyle = '#f4f1ea'; c.fillRect(x - 2.2 * e, y - 4.2 * e, 4.4 * e, 4.2 * e); c.fillRect(x - 0.9 * e, y - 6 * e, 1.8 * e, 1.9 * e);
                const kuppel = (cx, fuss, r) => {                  // goldene Zwiebelkuppel mit Kreuz
                    c.fillStyle = '#d9a82c'; c.beginPath(); c.moveTo(cx - r * 0.6, fuss); c.bezierCurveTo(cx - r * 1.5, fuss - r, cx - r * 0.2, fuss - r * 1.4, cx, fuss - r * 2.1); c.bezierCurveTo(cx + r * 0.2, fuss - r * 1.4, cx + r * 1.5, fuss - r, cx + r * 0.6, fuss); c.fill();
                    c.strokeStyle = '#b98a18'; c.lineWidth = Math.max(1, r * 0.12); c.beginPath(); c.moveTo(cx, fuss - r * 2.1); c.lineTo(cx, fuss - r * 2.9); c.moveTo(cx - r * 0.3, fuss - r * 2.65); c.lineTo(cx + r * 0.3, fuss - r * 2.65); c.stroke();
                };
                kuppel(x, y - 6 * e, 0.95 * e); kuppel(x - 1.6 * e, y - 4.2 * e, 0.55 * e); kuppel(x + 1.6 * e, y - 4.2 * e, 0.55 * e);
                c.fillStyle = '#6a4a30'; c.beginPath(); c.roundRect(x - 0.6 * e, y - 1.8 * e, 1.2 * e, 1.8 * e, [0.6 * e, 0.6 * e, 0, 0]); c.fill();
                c.fillStyle = '#57738f'; for (const dx of [-1.6, 1.15, -0.25]) c.fillRect(x + dx * e, y - (dx === -0.25 ? 5.5 : 3.2) * e, 0.45 * e, 0.9 * e);
                hit('tserkov', x - 2.2 * e, y - 8.6 * e, x + 2.2 * e, y);
            },
            kiosk(X, z) {
                const e = F_ / z, x = xx(5.7, z), y = yy(0, z);
                rund('#2f7a5c', x - 1.4 * e, y - 2.6 * e, 2.8 * e, 2.6 * e, 0.12 * e); rund('#c9452f', x - 1.6 * e, y - 3.1 * e, 3.2 * e, 0.6 * e, 0.12 * e);
                c.fillStyle = '#ffe9a6'; c.fillRect(x - 1.05 * e, y - 1.9 * e, 2.1 * e, 1.1 * e);
                c.fillStyle = '#1d3f30'; c.fillRect(x - 1.15 * e, y - 0.82 * e, 2.3 * e, 0.14 * e);
                if (e > 6) schrift('КИОСК', x, y - 2.8 * e, 0.45 * e, '#fff');
                hit('kiosk', x - 1.6 * e, y - 3.1 * e, x + 1.6 * e, y);
            },
            zapravka(X, z) {
                const e = F_ / z, x = xx(9.5, z), y = yy(0, z);
                c.fillStyle = '#d8dde4'; c.fillRect(x - 4 * e, y - 2.4 * e, 3.2 * e, 2.4 * e);
                c.fillStyle = '#57738f'; c.fillRect(x - 3.7 * e, y - 1.9 * e, 2.6 * e, 1.3 * e);
                c.fillStyle = '#8b929b'; for (const dx of [-0.2, 3.2]) c.fillRect(x + dx * e, y - 3.6 * e, 0.22 * e, 3.6 * e);
                rund('#1f8a5b', x - 1 * e, y - 4.5 * e, 5 * e, 0.9 * e, 0.2 * e);
                if (e > 5) schrift('ЗАПРАВКА', x + 1.5 * e, y - 4.05 * e, e * 0.6, '#fff');
                for (const dx of [0.7, 2.2]) { rund('#e8ecf0', x + dx * e, y - 1.7 * e, 0.6 * e, 1.7 * e, 0.1 * e); c.fillStyle = '#1f8a5b'; c.fillRect(x + dx * e, y - 1.5 * e, 0.6 * e, 0.35 * e); }
                hit('zapravka', x - 4 * e, y - 4.5 * e, x + 4 * e, y);
            },
        };
        const FLACH = { kreuzung: 1, perekhod: 1 };
        const MITTIG = { rentiere: 1, schlagbaum: 1, am_ziel_tanke: 1, am_ziel_haus: 1 };       // stehen auf der Straße: Auto hält davor

        // Alles am Rand und auf der Straße ab Straßenmeter `ort`; `grenze`: nur Dinge bis bzw. ab hier (vor und hinter einer Abbiegung)
        function liste(ort, ab, von, bis) {
            const aus = [], i0 = Math.floor(ort / 9);
            for (let i = i0 - 1; i < i0 + 12; i++) for (const seite of [-1, 1]) {
                const z = i * 9 - ort + (seite > 0 ? 4 : 0), typ = L.rand(i, seite);
                if (typ && z > ab && !DINGE.some(d => (d.typ.startsWith('am_ziel') && Math.abs(d.s - (ort + z)) < 40 && ort + z > d.s - 12) || (d.typ === 'zapravka' && seite > 0 && Math.abs(d.s - (ort + z)) < 16) || (d.typ === 'kreuzung' && Math.abs(d.s - (ort + z)) < 8) || ((d.typ === 'tserkov' || d.typ === 'kiosk') && d.seite === seite && Math.abs(d.s - (ort + z)) < 14))) aus.push([z, typ, seite * 6.6, i * 2 + (seite > 0 ? 1 : 0)]);
            }
            DINGE.forEach(d => { if (d.s >= von && d.s <= bis) aus.push([d.s - ort, d.typ, d.seite * 4.2, 0, d]); });
            return aus;
        }
        const nahGrenze = (t) => (FLACH[t] ? -6 : MITTIG[t] ? 4 : 3.2);
        function dinge() {
            if (bogen) { bogen.dinge(); return; }
            const n = naechste(), l = liste(s, 4.5, lkwAb, n ? n.K + 14 : 1e9).filter(d => d[0] > nahGrenze(d[1]) && d[0] < 110);     // hinter einer Abbiegung liegt noch nicht die eigene Strecke
            l.filter(d => FLACH[d[1]]).forEach(([z, t, X]) => MALE[t](X, z));                // flach auf dem Boden: zuerst
            l.filter(d => !FLACH[d[1]]).sort((a, b) => b[0] - a[0]).forEach(([z, t, X, i, d]) => MALE[t](X, z, i, d));
        }

        // ---------------- Abbiegen: geradeaus an die Kreuzung, Viertelkreis, auf der Querstraße weiter.
        // Raum A = alte Straße (z = 0 beim Losfahren), Raum B = neue Straße (z = 0 am Ende der Kurve). Am Ende gilt wieder das gewöhnliche Bild.
        function biegeAb(richtung, K, weit) {
            const v = richtung === 'rechts' ? 1 : -1, R = v > 0 ? 5 : 8, spur = K - v * CAM, zAn = spur - R, NACH = 3, s0 = s, s1 = s + weit, gier0 = gier;
            const LANG = zAn + R * Math.PI / 2 + NACH, ex = CAM + v * (R + NACH);
            let cx = CAM, cz = 0, w = 0;
            const vonA = (X, z) => { const dx = X - cx, dz = z - cz, co = Math.cos(w), si = Math.sin(w); return [dx * co - dz * si, dx * si + dz * co]; };
            const vonB = (X, z) => vonA(ex + v * z, spur - v * (X - CAM));
            const kreuz = { s: s0 + K };
            return {
                LANG, weg: 0,
                stelle(weg) {                                    // Ort und Blickrichtung nach `weg` Metern
                    this.weg = weg;
                    const b = Math.max(0, Math.min(R * Math.PI / 2, weg - zAn)) / R, rest = Math.max(0, weg - zAn - R * Math.PI / 2);
                    w = v * b; cx = CAM + v * (R - R * Math.cos(b)) + v * rest; cz = Math.min(weg, zAn) + R * Math.sin(b);
                    gier = gier0 + w; s = s0 + weit * Math.min(1, weg / LANG);
                    return weg > zAn - 1.5 && weg < zAn + R * Math.PI / 2 - 1 ? v * 0.5 : 0;      // Lenkrad: früh einschlagen, früh zurück
                },
                boden() {
                    blick = vonA; gerade(s0, -40, 120); quer(K);
                    blick = vonB; band(L.strasse, -0.2, 0.2, 5, 90); for (let z = 6 - (s1 % 6); z < 90; z += 6) band('#f2efe6', -0.08, 0.08, z, z + 2.6);
                    blick = vonA; liste(s0, 0, -1e9, s0 + K + 14).filter(d => d[1] === 'perekhod').forEach(([z, t, X]) => MALE[t](X, z));
                    blick = null;
                },
                dinge() {
                    const alle = [];
                    const dazu = (l, raum) => l.forEach(([z, t, X, i, d]) => { if (FLACH[t]) return; const [x, tief] = raum(X, z); if (tief > nahGrenze(t) && tief < 110) alle.push([tief, t, X, i, d, x]); });
                    dazu(liste(s0, -20, -1e9, kreuz.s + 14), vonA);
                    dazu(liste(s1, 4.5, kreuz.s + 14, 1e9), vonB);
                    if (F.landschaft === 'stadt') {
                        for (const [raum, ort, plus] of [[vonA, s0, s - s0], [vonB, s1, 0]]) autos(ort).forEach(([z, f]) => { const [x, tief] = raum(-1.75, z + plus); if (tief > 3.2 && tief < 110 && !(raum === vonA && Math.abs(z + plus - K) < 9)) alle.push([tief, 'auto', -1.75, 0, f, x]); });
                    }
                    alle.sort((a, b) => b[0] - a[0]).forEach(([tief, t, X, i, d, x]) => { fuss = { x, X }; if (t === 'auto') gegenauto(tief, d); else MALE[t](X, tief, i, d); });
                    fuss = null;
                },
                fertig() { gier = gier0 + v * Math.PI / 2; s = s1; lkwAb = s1; },
            };
        }

        function garage() {                                   // Garage von innen: das Tor rollt nach oben
            if (tor >= 1 || s > 0.5) return;
            const x1 = W * 0.2, x2 = W * 0.8, y1 = 90, y2 = 540;
            c.fillStyle = '#4b4f47'; c.fillRect(0, 0, x1, H); c.fillRect(x2, 0, W - x2, H); c.fillRect(x1, 0, x2 - x1, y1);
            hit('garazh', 0, 0, x1, H); hit('garazh', x2, 0, W, H); hit('garazh', x1, 0, x2, y1);
            const unten = y2 - tor * (y2 - y1);
            c.fillStyle = '#9fb0a0'; c.fillRect(x1, y1, x2 - x1, unten - y1);
            c.strokeStyle = '#6f8173'; c.lineWidth = 3; for (let y = unten - 6; y > y1; y -= 44) { c.beginPath(); c.moveTo(x1, y); c.lineTo(x2, y); c.stroke(); }
            hit('vorota', x1, y1, x2, unten);
        }

        function cockpit(zeit) {
            const lack = jeep ? '#46583a' : '#2c3038', lack2 = jeep ? '#2f3d28' : '#1d2026', saeule = jeep ? 74 : 48;
            // Scheibenrahmen
            vieleck(lack2, [0, 0], [W, 0], [W, 30], [W / 2, 18], [0, 30]);
            vieleck(lack, [0, 0], [saeule, 0], [saeule + 70, 500], [0, 560]); vieleck(lack, [W, 0], [W - saeule, 0], [W - saeule - 70, 500], [W, 560]);
            hit('steklo', saeule + 72, 30, W - saeule - 72, 46);
            // Armaturenbrett
            c.fillStyle = lack; c.beginPath(); c.moveTo(0, 500); c.quadraticCurveTo(W / 2, 444, W, 500); c.lineTo(W, H); c.lineTo(0, H); c.fill();
            c.strokeStyle = 'rgba(255,255,255,.16)'; c.lineWidth = 3; c.beginPath(); c.moveTo(0, 501); c.quadraticCurveTo(W / 2, 445, W, 501); c.stroke();
            hit('panel', 0, 484, W, H);
            const lx = Math.max(250, W * 0.27);             // Fahrerplatz links
            // Lenkrad (ganz im Bild)
            const ly = 596;
            c.save(); c.translate(lx, ly); c.rotate(lenk * 1.3);
            c.strokeStyle = '#15171b'; c.lineWidth = 24; c.beginPath(); c.arc(0, 0, 110, 0, 7); c.stroke();
            c.lineWidth = 17; for (const a of [Math.PI, 0, Math.PI / 2]) { c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a) * 108, Math.sin(a) * 108); c.stroke(); }
            kreis('#2b2f36', 0, 0, 36); kreis('#c9ced6', 0, 0, 13); c.restore();
            hit('rul', lx - 124, ly - 124, lx + 124, H);
            // Instrumente, rechts neben dem Lenkrad
            rund(lack2, lx + 132, 488, 212, 108, 52);
            const tacho = (x, wert, max, text, zahlen) => {
                kreis('#eef1f3', x, 542, 50); c.strokeStyle = '#3a3f47'; c.lineWidth = 2;
                for (let k = 0; k <= 8; k++) { const a = Math.PI * (0.75 + 1.5 * k / 8); c.beginPath(); c.moveTo(x + Math.cos(a) * 43, 542 + Math.sin(a) * 43); c.lineTo(x + Math.cos(a) * 48, 542 + Math.sin(a) * 48); c.stroke(); }
                zahlen.forEach(([t, anteil]) => { const a = Math.PI * (0.75 + 1.5 * anteil); schrift(t, x + Math.cos(a) * 30, 538 + Math.sin(a) * 29, 14, '#16181c'); });
                const a = Math.PI * (0.75 + 1.5 * Math.min(1, wert / max)); c.strokeStyle = '#d93a2b'; c.lineWidth = 4; c.beginPath(); c.moveTo(x, 542); c.lineTo(x + Math.cos(a) * 38, 542 + Math.sin(a) * 38); c.stroke(); kreis('#3a3f47', x, 542, 5);
                schrift(text, x, 580, 14, '#16181c');
            };
            tacho(lx + 186, tempo * 3.6, 120, 'км/ч', [['0', 0], ['60', 0.5], ['120', 1]]);
            tacho(lx + 290, motor ? (F.start === 'garage' ? 0.06 : 0.95) : 0, 1, 'бензи́н', [['0', 0], ['½', 0.5], ['1', 1]]);
            if (motor && F.start === 'garage') kreis('#ffb020', lx + 238, 500, 8);
            hit('pribory', lx + 134, 490, lx + 342, 594);
            // Zündschloss mit Schlüssel: 0 = aus, I = an, II = Motor anlassen
            const kx = lx + 206, ky = 658;
            schloss = { x: kx, y: ky };
            rund(lack2, kx - 66, 604, 132, 112, 22);
            kreis('#5d646d', kx, ky, 46); kreis('#c3c9d0', kx, ky, 42); kreis('#8b929b', kx, ky, 33);
            [['0', 0], ['I', 0.6], ['II', DREH_VOLL]].forEach(([t, w]) => { const a = w - Math.PI / 2; schrift(t, kx + Math.cos(a) * 55, ky + Math.sin(a) * 49, 16, Math.abs(dreh - w) < 0.2 ? '#ffc928' : '#ffffff'); });
            c.save(); c.translate(kx, ky); c.rotate(dreh);
            c.fillStyle = 'rgba(0,0,0,.28)'; c.beginPath(); c.roundRect(-14, -36, 34, 76, 15); c.fill();
            rund('#d9ac4e', -17, -40, 34, 76, 15); rund('#f0cc78', -13, -36, 26, 68, 12); kreis('#8b929b', 0, -22, 7); rund('#b98a2f', -4, -8, 8, 34, 3);
            c.restore();
            if (offen && offen.ziel === 'klyuch' && !zug && dreh < 0.05) {            // gebogener Pfeil: in diese Richtung drehen
                const w = -1.2 + 0.25 * Math.sin(zeit / 260);
                c.strokeStyle = '#ffc928'; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.arc(kx, ky, 74, w - 0.5, w + 0.6); c.stroke(); c.lineCap = 'butt';
                const e = w + 0.6, ex = kx + Math.cos(e) * 74, ey = ky + Math.sin(e) * 74, tx = -Math.sin(e), ty = Math.cos(e), nx_ = Math.cos(e), ny_ = Math.sin(e);
                vieleck('#ffc928', [ex + tx * 20, ey + ty * 20], [ex + nx_ * 14, ey + ny_ * 14], [ex - nx_ * 14, ey - ny_ * 14]);
            }
            hit('klyuch', kx - 62, 606, kx + 62, 716);
            // Navi
            const nx = Math.min(W - 390, Math.max(W * 0.58, lx + 360));
            rund('#111318', nx, 496, 250, 140, 14); const nacht = F.landschaft === 'tundra';          // Navi im Nachtmodus
            rund(nacht ? (navi ? '#14301f' : '#16222f') : navi ? '#dff0e4' : '#cfe0ee', nx + 8, 504, 234, 124, 8);
            radMitte = lx;
            if (abbiegen) {
                // Das Navi sagt den Weg an: der Satz steht lesbar darin, ein Tipp liest ihn noch einmal vor
                const zeilen = []; ansage.split(' ').forEach(w => { const n = zeilen.length - 1; if (n >= 0 && (zeilen[n] + ' ' + w).length < 19) zeilen[n] += ' ' + w; else zeilen.push(w); });
                zeilen.forEach((t, i) => schrift(t, nx + 125, 566 + (i - (zeilen.length - 1) / 2) * 30, 24, nacht ? '#ffffff' : '#16324a'));
            } else if (navi) { schrift(navi[0], nx + 70, 564, 70, nacht ? '#6fc0ff' : '#1f5f9e'); schrift(navi[1], nx + 168, 564, 24, nacht ? '#d8e8f4' : '#20303f'); }
            else {
                c.strokeStyle = nacht ? '#46627c' : '#9bb4c8'; c.lineWidth = 6; c.beginPath(); c.moveTo(nx + 20, 610); c.lineTo(nx + 90, 570); c.lineTo(nx + 150, 590); c.lineTo(nx + 225, 525); c.stroke();
                kreis('#d93a2b', nx + 225, 525, 8); vieleck(nacht ? '#6fc0ff' : '#1f5f9e', [nx + 70, 583], [nx + 90, 558], [nx + 98, 590]);
            }
            hit('navigator', nx, 496, nx + 250, 636);
            // Pedale
            const px = nx + 262;
            rund('#15171b', px, 596, 56, 96, 10); rund('#15171b', px + 70, 588, 40, 112, 10);
            c.strokeStyle = 'rgba(255,255,255,.22)'; c.lineWidth = 3; for (let y = 610; y < 690; y += 16) { c.beginPath(); c.moveTo(px + 8, y); c.lineTo(px + 48, y); c.moveTo(px + 76, y); c.lineTo(px + 104, y); c.stroke(); }
            schrift('то́рмоз', px + 14, 708, 18, '#ffffff'); schrift('газ', px + 88, 708, 18, '#ffffff');
            hit('tormoz', px - 6, 586, px + 62, H); hit('gaz', px + 66, 578, px + 118, H);
            // Lüftungsschlitze (rechts) und Türgriff (links)
            const luft = Math.min(W - 112, px + 150);
            if (luft > px + 122) {
                rund('#111318', luft, 516, 96, 58, 12); c.strokeStyle = '#8b929b'; c.lineWidth = 4;
                for (let y = 528; y < 570; y += 12) { c.beginPath(); c.moveTo(luft + 10, y); c.lineTo(luft + 86, y); c.stroke(); }
                hit('ventilyatsiya', luft, 516, luft + 96, 574);
            }
            rund(lack2, 8, 626, 92, 52, 16); rund('#c9ced6', 24, 644, 62, 16, 8); hit('ruchka', 8, 626, 100, 678);
            // Sicherheitsgurt
            c.strokeStyle = '#8f2f2a'; c.lineWidth = 26; c.lineCap = 'butt';
            if (gurt) { c.beginPath(); c.moveTo(0, 318); c.lineTo(lx - 150, H); c.stroke(); hit('remen', 0, 330, 90, 470); }
            else { c.beginPath(); c.moveTo(38, 330); c.lineTo(52, 560); c.stroke(); rund('#c9ced6', 34, 554, 38, 50, 6); hit('remen', 14, 326, 96, 610); }
            // Rückspiegel
            const sx = W / 2 - 115;
            c.fillStyle = lack2; c.fillRect(W / 2 - 8, 18, 16, 30);
            rund('#111318', sx, 44, 230, 74, 18);
            c.save(); c.beginPath(); c.roundRect(sx + 9, 52, 212, 58, 10); c.clip();
            c.fillStyle = L.himmel[1]; c.fillRect(sx, 52, 230, 30); c.fillStyle = L.boden[0]; c.fillRect(sx, 80, 230, 32);
            vieleck(L.strasse, [W / 2 - 16, 80], [W / 2 + 16, 80], [W / 2 + 74, 110], [W / 2 - 74, 110]);
            c.fillStyle = '#f2efe6'; for (let k = 0; k < 4; k++) { const t = ((k + (s % 6) / 6) / 4); const y = 108 - t * 28; c.fillRect(W / 2 - 1 - (1 - t), y, 2 + (1 - t) * 3, 2 + (1 - t) * 4); }   // Mittellinie läuft nach hinten weg
            if (hinten) { rund('#c0533f', W / 2 - 4, 74, 54, 27, 8); rund('#9fc4de', W / 2 + 4, 77, 38, 10, 3); kreis('#fff3b0', W / 2 + 5, 93, 4); kreis('#fff3b0', W / 2 + 41, 93, 4); }
            c.restore();
            hit('zerkalo', sx, 44, sx + 230, 118);
            if (hinten) hit('mashina', W / 2 - 4, 74, W / 2 + 50, 101);
            const pendel = -lenk * 0.5 + (tempo ? Math.sin(zeit / 260) * 0.09 : 0), tx = sx + 40 + Math.sin(pendel) * 34, ty = 118 + Math.cos(pendel) * 34;
            c.strokeStyle = '#f4f4f4'; c.lineWidth = 6; c.beginPath(); c.moveTo(sx + 40, 112); c.lineTo(tx, ty); c.stroke();
            c.strokeStyle = '#1d2126'; c.lineWidth = 3; c.beginPath(); c.moveTo(sx + 40, 112); c.lineTo(tx, ty); c.stroke();
            kreis('#d93a2b', tx, ty + 14, 17); kreis('#f0c9a8', tx, ty + 10, 9); kreis('#222', tx - 3, ty + 9, 1.6); kreis('#222', tx + 3, ty + 9, 1.6); kreis('#ffd23f', tx, ty + 23, 4);       // kleine Matrjoschka
            hit('talisman', tx - 18, ty - 6, tx + 18, ty + 32);
        }

        function male(zeit) {
            treffer = [];
            c.setTransform(cv.height / H, 0, 0, cv.height / H, 0, 0);
            himmel(zeit); strasse(); dinge(); verkehr(); voraus(); garage();
            c.save(); if (ruettelt > 0) c.translate(Math.sin(zeit / 13) * 2.4 * ruettelt, Math.sin(zeit / 9) * 3 * ruettelt);      // der Anlasser rüttelt am Wagen
            cockpit(zeit); c.restore();
            if (blink) {                                       // zuletzt Angetipptes bzw. Gesuchtes
                const t = [...treffer].reverse().find(t => t[0] === blink.wort);
                if (t) { c.strokeStyle = `rgba(255,196,40,${0.55 + 0.45 * Math.sin(zeit / 110)})`; c.lineWidth = 6; c.beginPath(); c.roundRect(t[1] - 3, t[2] - 3, t[3] - t[1] + 6, t[4] - t[2] + 6, 12); c.stroke(); }
                if (zeit > blink.bis) { blink = null; schild.hidden = true; }
            }
        }

        // ================= Bewegung =================
        function bild(zeit) {
            raf = requestAnimationFrame(bild);
            const dt = Math.min(0.1, (zeit - letzt) / 1000 || 0.016);
            if (dt < 0.028) return;                             // 30 Bilder genügen
            letzt = zeit;
            const b = huelle.clientWidth, h = huelle.clientHeight;
            if (b && h) {
                const pix = Math.min(1.5, window.devicePixelRatio || 1), bw = Math.round(b * pix), bh = Math.round(h * pix);
                if (cv.width !== bw || cv.height !== bh) { cv.width = bw; cv.height = bh; W = H * bw / bh; schmutz = true; }
            }
            let lebt = false;
            const rest = ziel_s - s;
            let schlag = 0;
            if (bogen) {                                        // Abbiegen: nach gefahrenem Weg, nicht nach Straßenmetern
                const uebrig = bogen.LANG - bogen.weg;
                tempo = Math.min(5.5, Math.max(2.5, Math.min(tempo + 5 * dt, uebrig * 1.6)));
                schlag = bogen.stelle(Math.min(bogen.LANG, bogen.weg + tempo * dt)); lebt = true;
                if (bogen.weg >= bogen.LANG) { bogen.fertig(); bogen = null; ziel_s = s; tempo = 0; const f = angekommen; angekommen = null; if (f) f(); }
            } else if (rest > 0) {                                     // s trifft ziel_s genau (Math.min) – sonst bliebe ein Rest und niemand käme an
                tempo = Math.min(16, Math.max(3, Math.min(tempo + 7 * dt, rest * 1.3)));
                s = Math.min(ziel_s, s + tempo * dt); lebt = true;
                if (s >= ziel_s) { tempo = 0; const f = angekommen; angekommen = null; if (f) f(); }
            } else tempo = 0;
            klang.takt(motor && !amZiel, tempo);
            if (tor !== torZiel) { tor = Math.min(torZiel, tor + dt / 1.8); lebt = true; }
            if (Math.abs(lenk - schlag) > 0.002) { lenk += (schlag - lenk) * Math.min(1, dt * 5); lebt = true; }
            if (leute && leuteWeg > 0 && leuteWeg < 1) { leuteWeg += dt / 2.2; lebt = true; }
            if (!zug && Math.abs(dreh - drehZiel) > 0.004) {     // Schlüssel dreht sich bzw. federt zurück
                const w = Math.sign(drehZiel - dreh) * dt * 3.4; dreh = Math.abs(w) >= Math.abs(drehZiel - dreh) ? drehZiel : dreh + w; lebt = true;
                if (vonSelbst && dreh >= DREH_VOLL - 0.02) { vonSelbst = false; gedreht(); }
            }
            if (ruettelt > 0) { ruettelt = Math.max(0, ruettelt - dt / 0.9); lebt = true; }
            if (blink || abbiegen || L.polarlicht || (offen && offen.ziel === 'klyuch')) lebt = true;
            if (lebt || schmutz) { male(zeit); schmutz = false; }
        }

        // Für Prüfskripte: wo ist welches Wort (Punkt in Bildschirmkoordinaten des Canvas)?
        huelle.punkte = () => {
            const k = cv.getBoundingClientRect().height / H, aus = {};
            const oben = (x, y) => { const t = [...treffer].reverse().find(t => x >= t[1] && x <= t[3] && y >= t[2] && y <= t[4]); return t && t[0]; };
            treffer.forEach(t => { if (aus[t[0]]) return; for (let i = 0; i < 81; i++) { const x = t[1] + (t[3] - t[1]) * ((i % 9) + 0.5) / 9, y = t[2] + (t[4] - t[2]) * (Math.floor(i / 9) + 0.5) / 9; if (x > 0 && y > 0 && x < W && y < H && oben(x, y) === t[0]) { aus[t[0]] = { x: x * k, y: y * k }; return; } } });
            return aus;
        };

        // ================= Antippen =================
        const stelle = (e) => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.height * H, (e.clientY - r.top) / r.height * H]; };
        const worauf = (x, y) => [...treffer].reverse().find(t => x >= t[1] && x <= t[3] && y >= t[2] && y <= t[4]);
        // Zündschlüssel: ziehen (im Bogen oder einfach zur Seite) oder antippen – dann dreht er sich von selbst
        cv.style.touchAction = 'none';
        cv.addEventListener('pointerdown', (e) => {
            amSchloss = false;
            const [x, y] = stelle(e), t = worauf(x, y);
            if (!t || t[0] !== 'klyuch' || e.button > 0) return;
            amSchloss = true; vonSelbst = false; e.preventDefault();
            try { cv.setPointerCapture(e.pointerId); } catch (f) { /* Zeiger schon weg */ }
            zug = { x, y, von: dreh, w: Math.atan2(y - schloss.y, x - schloss.x), fern: Math.hypot(x - schloss.x, y - schloss.y) > 16, weit: 0, fertig: false };
        });
        cv.addEventListener('pointermove', (e) => {
            const [x, y] = stelle(e);
            if (!zug) { const t = worauf(x, y); cv.style.cursor = t && t[0] === 'klyuch' ? 'grab' : ''; return; }
            cv.style.cursor = 'grabbing';
            const weg = Math.hypot(x - zug.x, y - zug.y); zug.weit = Math.max(zug.weit, weg);
            let bogen = 0;
            if (zug.fern && Math.hypot(x - schloss.x, y - schloss.y) > 12) { bogen = Math.atan2(y - schloss.y, x - schloss.x) - zug.w; if (bogen > Math.PI) bogen -= 2 * Math.PI; if (bogen < -Math.PI) bogen += 2 * Math.PI; }
            dreh = Math.max(0, Math.min(DREH_VOLL, zug.von + Math.max(bogen, (x - zug.x) / 55))); schmutz = true;
            if (!zug.fertig && dreh >= DREH_VOLL - 0.12) { zug.fertig = true; gedreht(); }
        });
        const los = () => {
            if (!zug) return;
            const z = zug; zug = null; cv.style.cursor = ''; schmutz = true;
            if (z.fertig) return;                               // schon angelassen, der Schlüssel federt auf I zurück
            if (z.weit < 7) { drehZiel = DREH_VOLL; vonSelbst = true; return; }           // nur angetippt
            drehZiel = motor ? 0.6 : 0;
            if (offen && offen.ziel === 'klyuch') { const h = q('#av-hinweis'); h.innerHTML = G.hinweisHtml('Noch ein Stück weiter nach rechts, bis zur II. Oder tippe den Schlüssel einfach an, dann dreht er sich von selbst.', F.worte.klyuch[2], F.worte.klyuch[3]); h.hidden = false; }
        };
        cv.addEventListener('pointerup', los); cv.addEventListener('pointercancel', los);
        function gedreht() {                                    // Schlüssel ist auf II
            const an = offen && offen.ziel === 'klyuch';
            if (an) { ruettelt = 1; klang.anlassen(); offen.fertig(); } else tippe('klyuch', schloss.x, schloss.y);
            drehZiel = motor ? 0.6 : 0;
        }
        cv.addEventListener('click', (e) => {
            if (amSchloss) { amSchloss = false; return; }        // das Schloss hat eigene Zeiger-Ereignisse
            const [x, y] = stelle(e), t = worauf(x, y);
            if (!t) return;
            if (t[0] === 'klyuch') { drehZiel = DREH_VOLL; vonSelbst = true; return; }
            tippe(t[0], x, y);
        });
        function tippe(wort, x, y) {
            const w = F.worte[wort];
            if (abbiegen) {                                     // Kreuzung: auch im Bild lenken
                if (wort === 'rul') { abbiegen(x < radMitte ? 'links' : 'rechts'); return; }
                if (wort === 'gaz') { abbiegen('gerade'); return; }
                if (wort === 'navigator') { ansagen(); return; }
            }
            if (offen && offen.ziel) {                          // Auftrag: das Richtige im Bild antippen
                if (wort === offen.ziel) { offen.fertig(); return; }
                if (w) { fehler++; zeigeWort(wort, w, x, y); const h = q('#av-hinweis'); h.innerHTML = G.hinweisHtml(offen.hinweis, w[0], w[1]); h.hidden = false; }
                return;
            }
            if (w) zeigeWort(wort, w, x, y);
        }
        function zeigeWort(wort, w, x, y) {
            const r = cv.getBoundingClientRect(), k = r.height / H;
            blink = { wort, bis: performance.now() + 2600 };
            schild.innerHTML = `<span class="ru">${G.esc(w[0])}</span><span>${G.esc(w[1])}</span>`;
            schild.hidden = false;
            schild.style.left = Math.max(8, Math.min(r.width - 200, x * k - 80)) + 'px';
            schild.style.top = Math.max(8, y * k - 74) + 'px';
            ctx.sage(w[0], 'weiblich');
            const info = q('#av-wort');
            if (info) {
                info.hidden = false;
                info.innerHTML = `<div class="av-wort-de"><b>${G.esc(w[1])}</b><span class="ru">${G.esc(w[0])}</span></div><span class="ru av-bsp"></span><span class="de">${G.esc(w[3])}</span>`;
                G.satz(info.querySelector('.av-bsp'), w[2], { box: q('#av-gram'), de: w[3], stimme: 'weiblich' });
                info.querySelector('.av-bsp').after(G.hoerKnopf(w[2], 'weiblich'));
            }
        }

        // ================= Ablauf =================
        function start_zustand() {
            lauf++; nr = 0; fehler = 0; s = 0; ziel_s = 0; tempo = 0; lenk = 0; bogen = null; gier = 0; lkwAb = -1e9; angekommen = null; offen = null; navi = null; abbiegen = null;
            motor = false; amZiel = false; gurt = false; dreh = drehZiel = ruettelt = 0; zug = null; vonSelbst = false; tor = torZiel = F.start === 'garage' ? 0 : 1; ampel = null; leute = 0; leuteWeg = 0; hinten = false; schmutz = true;
        }
        function auswahl() {
            start_zustand();
            Stimmen.stop();
            ctx.tafel.innerHTML = `
              <header class="tafel-kopf"><h2><span class="ru">${F.titel}</span></h2><p>${F.titel_de}</p></header>
              <p class="klein">${F.text}</p>
              <div class="knopf-reihe"><button class="knopf-haupt av-los" id="av-los">🚗 <span class="ru">${F.knopf.ru}</span></button></div>
              <div class="av-wort" id="av-wort" hidden></div><div class="gram-box" id="av-gram" hidden></div>`;
            q('#av-los').addEventListener('click', fahre);
        }
        function fahre() {
            start_zustand();
            ctx.tafel.innerHTML = `
              <header class="tafel-kopf"><h2>🚗 <span class="ru">${F.titel}</span></h2><p id="av-nr"></p></header>
              <div class="pz-karte av-karte" id="av-karte"><div class="pz-wer" id="av-wer"></div><div class="pz-satz"><span class="ru" id="av-ru"></span></div><span class="de" id="av-de"></span></div>
              <div class="gram-box" id="av-gram" hidden></div>
              <div id="av-antworten" class="pz-antworten"></div>
              <div id="av-hinweis" class="pz-hinweis" hidden></div>
              <div class="knopf-reihe" id="av-tat"></div>
              <div class="av-wort" id="av-wort" hidden></div>
              <div class="knopf-reihe"><button class="knopf-zweit" id="av-neu">↩ Von vorn</button></div>`;
            q('#av-neu').addEventListener('click', auswahl);
            schritt();
        }
        function schritt() {
            const hier = lauf, S = F.schritte[nr];
            offen = null;
            if (S.hinten) hinten = true;
            if (S.ampel) ampel = S.ampel;
            if (S.leute || S.tiere) { leute = 1; leuteWeg = 0; }
            if (S.m) {
                ['#av-antworten', '#av-tat'].forEach(x => { q(x).innerHTML = ''; });
                q('#av-hinweis').hidden = true; q('#av-karte').classList.add('faehrt');
                ziel_s = s + S.m;
                angekommen = () => { if (hier === lauf) zeige(S); };
            } else zeige(S);
        }
        function zeige(S) {
            const hier = lauf, stimme = STIMMEN[S.wer] || 'weiblich', [wru, wde] = F.wer[S.wer] || ['', ''];
            const verdeckt = S.art === 'wahl';
            q('#av-nr').textContent = `${nr + 1} / ${F.schritte.length}`;
            q('#av-wer').innerHTML = `<span class="ru">${wru}</span> · ${wde}`;
            const k = q('#av-karte'); k.classList.remove('faehrt', 'neu'); void k.offsetWidth; k.classList.add('neu');
            const text = () => { G.satz(q('#av-ru'), S.ru, { box: q('#av-gram'), de: S.de, stimme }); q('#av-de').textContent = S.de; };
            q('#av-gram').hidden = true;
            text(); if (verdeckt) q('#av-de').textContent = '';         // Kreuzung: der Satz steht da, die Übersetzung auf Wunsch
            const alt = q('.av-karte .satz-hoer'); if (alt) alt.remove();
            q('.av-karte .pz-satz').prepend(G.hoerKnopf(S.ru, stimme));
            q('#av-antworten').innerHTML = ''; q('#av-tat').innerHTML = ''; q('#av-hinweis').hidden = true;
            navi = null; abbiegen = null; schmutz = true;
            q('#av-wort').hidden = true; schild.hidden = true;
            ctx.sage(S.ru, stimme);
            const knopf = (html, tat, klasse = 'knopf-haupt') => { const b = document.createElement('button'); b.className = klasse; b.innerHTML = html; b.addEventListener('click', () => { b.blur(); tat(b); }); q('#av-tat').appendChild(b); return b; };
            const weiter = () => { if (hier !== lauf) return; nr++; schritt(); };
            const fertig = () => {
                offen = null; q('#av-hinweis').hidden = true; q('#av-tat').innerHTML = '';
                knopf('Weiter <span>→</span>', weiter);
            };
            if (S.art === 'sage') knopf('Weiter <span>→</span>', weiter);
            else if (S.art === 'tat') {
                q('#av-tat').innerHTML = `<span class="klein">${S.ziel === 'klyuch' ? '🔑 Dreh den Zündschlüssel nach rechts: ziehen oder einfach antippen.' : '👆 Tippe im Auto auf das Richtige.'}</span>`;
                offen = { ziel: S.ziel, hinweis: S.hinweis, fertig: () => {
                    offen = null;
                    if (S.ziel === 'remen') gurt = true;
                    if (S.ziel === 'klyuch') motor = true;
                    if (S.tor) torZiel = 1;
                    if (S.ziel === 'gaz') { if (leute) leuteWeg = 1; ampel = ampel === 'rot' ? null : ampel; }
                    q('#av-hinweis').hidden = true; q('#av-tat').innerHTML = '';
                    blink = { wort: S.ziel, bis: performance.now() + 800 };
                    const nach = F.schritte[nr + 1];
                    if (leute && S.ziel === 'tormoz') { leuteWeg = 0.001; setTimeout(weiter, 2400); return; }   // erst die Leute vorbeilassen
                    if (S.ziel === 'gaz' && nach && nach.m) { setTimeout(weiter, S.tor ? 1900 : 250); return; }
                    fertig();
                } };
                knopf('💡 Wo?', () => { blink = { wort: S.ziel, bis: performance.now() + 2600 }; }, 'knopf-zweit');
            } else if (S.art === 'wahl') wahl(S, hier, knopf, text, weiter);
            else if (S.art === 'frage') {
                const box = q('#av-antworten');
                G.mischen(S.antworten.slice()).forEach(a => {
                    const zeile = document.createElement('div');
                    zeile.className = 'pz-antwort';
                    const b = document.createElement('button');
                    b.innerHTML = `<span class="ru">${G.esc(a.ru)}</span>`;
                    b.addEventListener('click', () => {
                        ctx.sage(a.ru, 'weiblich');
                        if (!a.ok) { fehler++; b.classList.add('falsch'); b.disabled = true; const h = q('#av-hinweis'); h.innerHTML = G.hinweisHtml(a.hinweis, a.ru, a.de); h.hidden = false; return; }
                        b.classList.add('richtig'); box.querySelectorAll('button').forEach(x => { x.disabled = true; });
                        const u = document.createElement('span'); u.className = 'de'; u.textContent = a.de; b.appendChild(u);
                        fertig();
                    });
                    zeile.appendChild(b); box.appendChild(zeile);
                });
            } else if (S.art === 'ankunft') {
                amZiel = true;                                  // Motor geht aus
                const st = ctx.stand.avto || (ctx.stand.avto = {});
                st[F.ziel.modul] = { fehler };
                G.speichern();
                if (G.module.some(m => m.id === F.ziel.modul)) knopf(`<span><span class="ru">${F.ziel.knopf.ru}</span> · ${F.ziel.knopf.de} →</span>`, () => {
                    Stimmen.stop();
                    if (F.ziel.modul !== ctx.modul.id) { G.oeffneModul(F.ziel.modul, F.ziel.satz, F.ziel.satz_de); return; }
                    ctx.sage(F.ziel.satz, 'weiblich'); G.toast(`${F.ziel.satz.replace(/́/g, '')} – ${F.ziel.satz_de}`); ctx.zuStufe('entdecken');       // Fahrt endet im selben Raum
                });
                knopf('Noch einmal fahren', auswahl, 'knopf-zweit');
            }
        }
        // Kreuzung: Ansage hören, Richtung wählen – mit den Knöpfen, im Bild (Lenkrad, Gas) oder mit den Pfeiltasten.
        // Falsch gewählt: Das Navi rechnet neu, der Satz erscheint mit Übersetzung, und man wählt einfach noch einmal.
        function wahl(S, hier, knopf, text, weiter) {
            const reihe = document.createElement('div'), h = q('#av-hinweis');
            reihe.className = 'av-richtungen';
            ansage = S.ru; ansagen = () => ctx.sage(S.ru, STIMMEN[S.wer] || 'weiblich');
            const auftrag = document.createElement('p'); auftrag.className = 'av-auftrag';
            auftrag.innerHTML = `<b>${S.wer === 'navi' ? 'Das Navi' : G.esc(F.wer[S.wer][1].split(',')[0])} sagt dir den Weg.</b> Lies oder hör den Satz oben: Wohin sollst du fahren?`;
            q('#av-antworten').appendChild(auftrag);
            const waehle = (r) => {
                const b = reihe.querySelector(`[data-r="${r}"]`), [zeichen, ru] = PFEIL[r];
                if (hier !== lauf || !b || b.disabled) return;
                const de = document.createElement('span'); de.className = 'de'; de.textContent = RICHTUNG_DE[r]; b.appendChild(de);
                b.disabled = true; schmutz = true;
                if (r !== S.richtung) {
                    fehler++; b.classList.add('falsch');
                    text();
                    const zeigen = q('#av-text'); if (zeigen) zeigen.remove();
                    h.innerHTML = G.hinweisHtml('Das war die andere Richtung – nicht schlimm, die Route wird neu berechnet: «Маршру́т перестро́ен». Lies den Satz oben und wähle noch einmal.', ru, RICHTUNG_DE[r]);
                    h.hidden = false;
                    Promise.resolve(ctx.sage('Маршру́т перестро́ен.', 'weiblich')).then(() => { if (hier === lauf && abbiegen === waehle) ctx.sage(S.ru, STIMMEN[S.wer] || 'weiblich'); });
                    return;
                }
                abbiegen = null; navi = [zeichen, ru]; h.hidden = true; text();
                q('#av-tat').innerHTML = '';
                reihe.querySelectorAll('button').forEach(x => { x.disabled = true; }); b.classList.add('richtig');
                const F2 = F.schritte[nr + 1], hierAb = r === 'gerade' ? null : naechste();
                if (hierAb) bogen = biegeAb(r, hierAb.K - s, UEBER); else ziel_s = s + UEBER;       // um die Ecke oder über die Kreuzung
                angekommen = () => { if (hier !== lauf) return; if (F2 && F2.art !== 'ankunft') { q('#av-tat').innerHTML = ''; knopf('Weiter <span>→</span>', weiter); } else weiter(); };
            };
            Object.entries(PFEIL).forEach(([r, [zeichen, ru]]) => {
                const b = document.createElement('button');
                b.dataset.r = r; b.innerHTML = `<span class="av-pf">${zeichen}</span><span class="ru">${ru}</span>`;
                b.addEventListener('click', () => { b.blur(); waehle(r); });
                reihe.appendChild(b);
            });
            q('#av-antworten').appendChild(reihe);
            const so = document.createElement('p'); so.className = 'klein av-so';
            so.innerHTML = '👆 Drück einen Pfeil. Oder lenk im Bild: <b>Lenkrad</b> links oder rechts antippen, <b>Gas</b> für geradeaus.';
            q('#av-antworten').appendChild(so);
            knopf('Übersetzung zeigen', (b) => { q('#av-de').textContent = S.de; b.remove(); }, 'knopf-zweit');
            q('#av-tat').lastElementChild.id = 'av-text';
            blink = null; abbiegen = waehle; schmutz = true;        // kein Nachleuchten aus dem Schritt davor (verriete die Lösung)
        }
        const taste = (e) => {
            const r = { ArrowLeft: 'links', ArrowUp: 'gerade', ArrowRight: 'rechts' }[e.key];
            if (r && abbiegen) { e.preventDefault(); abbiegen(r); }
        };
        window.addEventListener('keydown', taste);

        ctx.buehne.appendChild(huelle);
        auswahl();
        raf = requestAnimationFrame(bild);
        return () => { window.removeEventListener('keydown', taste); document.removeEventListener('visibilitychange', versteckt); klang.ende(); lauf++; cancelAnimationFrame(raf); huelle.remove(); Stimmen.stop(); };
    }
    Gorod.bausteine.avto = { start: avto };
})();
