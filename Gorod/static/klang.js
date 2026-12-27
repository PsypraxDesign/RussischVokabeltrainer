// Hintergrundgeräusche eines Moduls (seit 20.12.2026): Fahrgeräusch im Zug, Stimmengewirr und Vorbeifahrten im Bahnhof.
// modul.json, in "grafik":
//   "klang": { "titel": "Fahrgeräusch", "datei": "klang/fahrt.ogg", "laut": 0.35 }                 eine Schleife
//   "klang": { "titel": "…", "spuren": [ { "datei", "laut", … }, … ] }                             mehrere Spuren
// Je Spur: ohne "pause" eine nahtlose Schleife; "tempo": [1, 0.93] legt sie mehrfach übereinander (kurze Aufnahme,
// die Wiederholung fällt dann nicht auf). Mit "pause": [60, 120] erklingt sie einzeln, dazwischen so viele Sekunden Ruhe,
// das erste Mal nach "erstmals" Sekunden, nie mitten in gesprochene Sätze hinein.
// "bereich": { "z_ab" | "z_bis", "sonst" }: nur dort im 3D-Raum voll zu hören, anderswo mit dem Anteil "sonst".
// "erstmals" bei einer Schleife: sie blendet erst nach so vielen Sekunden ein. "pause": [ab 9000, …] = nur ein einziges Mal.
// "schritte": <Zahl der Tritte in der Datei, Raster 0,55 s> – klingt nur beim Gehen im 3D-Raum, je Tritt ein anderer (werkzeuge/klang_schritte.py).
// "datei" mit führendem "/" gehört einem anderen Modul ("/module/kpp/klang/wind.ogg").
// Alles läuft über die Stufen hinweg, wird leise, sobald eine Stimme spricht, schweigt bei verdecktem Fenster
// und lässt sich am Knopf neben dem Titel abschalten.
(function () {
    const G = window.Gorod;
    const LEISE = 0.28;          // Anteil der Lautstärke, solange jemand spricht
    const NACHLAUF = 700;        // ms nach dem letzten Wort, bis es wieder lauter wird
    const STILLE_DAVOR = 3000;   // ms ohne Stimme, bevor ein einzelnes Geräusch beginnt
    let ctx = null;
    let jetzt = null;            // { id, spuren: [{ s, url, ton, gain, ziel, quellen, naechste }], takt, gestartet }
    const puffer = new Map();    // url → Promise<AudioBuffer>

    function kontext() {
        if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
        return ctx;
    }

    function lade(url) {
        if (!puffer.has(url)) {
            const p = fetch(url).then(r => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.arrayBuffer(); })
                .then(b => kontext().decodeAudioData(b));
            p.catch(() => puffer.delete(url));       // beim nächsten Mal neu versuchen
            puffer.set(url, p);
        }
        return puffer.get(url);
    }

    // Anteil nach dem Standort im 3D-Raum; beim gezeichneten Bild zählt jede Spur voll
    function anteil(b) {
        const raum = b && G.raum3d && G.raum3d.offen();
        if (!raum) return 1;
        const z = raum.info().z;
        return (b.z_ab === undefined || z >= b.z_ab) && (b.z_bis === undefined || z <= b.z_bis) ? 1 : b.sonst;
    }

    function spiele(sp, tempo, schleife) {
        const q = ctx.createBufferSource();
        q.buffer = sp.ton;
        q.loop = schleife;
        q.playbackRate.value = tempo;
        q.connect(sp.gain);
        sp.quellen.push(q);
        q.onended = () => { sp.quellen = sp.quellen.filter(x => x !== q); };
        // Mehrere Lagen derselben Schleife beginnen an verschiedenen Stellen
        q.start(0, schleife ? (sp.quellen.length - 1) * sp.ton.duration / 2 : 0);
    }

    function regle(k) {
        const ruhe = Stimmen.ruhe();
        const spricht = ruhe < NACHLAUF;
        k.spuren.forEach(sp => {
            if (!sp.ton) return;
            const wartet = !sp.s.pause && sp.s.erstmals && ctx.currentTime < sp.naechste;
            const ziel = wartet ? 0 : sp.s.laut * anteil(sp.s.bereich) * (spricht ? LEISE : 1);
            if (ziel !== sp.ziel) {
                sp.ziel = ziel;
                sp.gain.gain.setTargetAtTime(ziel, ctx.currentTime, spricht ? 0.08 : 0.6);
            }
            // ctx.currentTime steht bei verdecktem Fenster still: Pausen laufen dann nicht weiter
            if (sp.s.pause && !sp.quellen.length && ctx.currentTime >= sp.naechste && ruhe > STILLE_DAVOR) {
                const [von, bis] = sp.s.pause;
                spiele(sp, 1, false);
                sp.naechste = ctx.currentTime + sp.ton.duration + von + Math.random() * (bis - von);
            }
        });
    }

    function los(k) {
        if (k.gestartet) return;
        k.gestartet = true;
        kontext();
        if (!document.hidden) ctx.resume();
        k.takt = setInterval(() => regle(k), 100);
        k.spuren.forEach(async sp => {
            try {
                const ton = await lade(sp.url);
                if (jetzt !== k) return;             // inzwischen ausgestiegen oder abgeschaltet
                sp.gain = ctx.createGain();
                sp.gain.gain.value = 0;
                sp.gain.connect(ctx.destination);
                sp.ton = ton;
                sp.naechste = ctx.currentTime + (sp.s.erstmals || 0);
                if (!sp.s.pause && !sp.s.schritte) (sp.s.tempo || [1]).forEach(t => spiele(sp, t, true));
            } catch (e) {
                console.warn('[Klang]', sp.url, e.message);   // ohne dieses Geräusch weiter
            }
        });
    }

    // Ein Schritt im 3D-Raum: der nächste Tritt aus der Aufnahme, leicht verstimmt, damit es nie gleich klingt
    let trittNr = 0, trittZeit = 0;
    function tritt() {
        const k = jetzt, sp = k && k.spuren.filter(x => x.s.schritte && x.ton).sort((a, b) => anteil(b.s.bereich) - anteil(a.s.bereich))[0];      // mehrere Böden: die Spur, die hier am lautesten ist
        if (!sp || !anteil(sp.s.bereich) || ctx.state !== 'running' || ctx.currentTime - trittZeit < 0.24) return;
        trittZeit = ctx.currentTime; trittNr = (trittNr + 1 + Math.floor(Math.random() * (sp.s.schritte - 2))) % sp.s.schritte;
        const q = ctx.createBufferSource();
        q.buffer = sp.ton; q.playbackRate.value = 0.93 + Math.random() * 0.14; q.connect(sp.gain);
        q.start(0, trittNr * 0.55, 0.53); sp.tritte = (sp.tritte || 0) + 1;
    }

    function aus() {
        const k = jetzt;
        jetzt = null;
        if (!k) return;
        clearInterval(k.takt);
        k.spuren.forEach(sp => {
            if (!sp.gain) return;
            sp.gain.gain.cancelScheduledValues(ctx.currentTime);
            sp.gain.gain.setTargetAtTime(0, ctx.currentTime, 0.15);
            sp.quellen.forEach(q => q.stop(ctx.currentTime + 1));
        });
    }

    function an(m) {
        const kl = m.grafik.klang;
        if (!kl || G.stand.klang_aus) return aus();
        if (jetzt && jetzt.id === m.id) return;      // läuft schon: beim Neuaufbau nicht von vorn
        aus();
        const k = jetzt = {
            id: m.id,
            spuren: (kl.spuren || [kl]).map(s => ({ s: { ...s, laut: s.laut || 0.35 }, url: s.datei[0] === '/' ? s.datei : `/module/${m.id}/${s.datei}`, quellen: [] })),
        };
        if (Stimmen.darfTon()) los(k);               // sonst startet es der erste Klick (unten)
    }

    // Ton erst nach dem ersten Klick (Autoplay-Sperre)
    document.addEventListener('click', () => {
        if (!jetzt) return;
        if (!jetzt.gestartet) los(jetzt);
        else if (ctx.state === 'suspended' && !document.hidden) ctx.resume();
    });
    document.addEventListener('visibilitychange', () => {
        if (!ctx) return;
        if (document.hidden) ctx.suspend(); else if (jetzt) ctx.resume();
    });

    // Knopf neben dem Modultitel
    function knopfHtml(m) {
        return m.grafik.klang ? '<button type="button" class="nebenan klang-knopf" id="klang-knopf"></button>' : '';
    }
    function knopf(m) {
        const b = document.getElementById('klang-knopf');
        if (!b) return;
        const zeige = () => {
            const still = !!G.stand.klang_aus;
            const name = m.grafik.klang.titel || 'Geräusch';
            b.textContent = `${still ? '🔇' : '🔊'} ${name}`;
            b.title = `${name} ${still ? 'einschalten' : 'ausschalten'}`;
            b.setAttribute('aria-pressed', String(!still));
        };
        b.addEventListener('click', () => {
            G.stand.klang_aus = !G.stand.klang_aus;
            G.speichern();
            zeige();
            an(m);
            b.blur();
        });
        zeige();
    }

    G.klang = {
        an, aus, knopfHtml, knopf, tritt,
        // für Tests: je Spur Anzahl klingender Quellen, Ziel- und Ist-Lautstärke
        zustand: () => ({
            id: jetzt && jetzt.id, laeuft: !!(jetzt && ctx && ctx.state === 'running'), zeit: ctx && +ctx.currentTime.toFixed(1),
            spuren: jetzt ? jetzt.spuren.map(sp => ({ datei: sp.url.split('/').pop(), tritte: sp.tritte, n: sp.quellen.length, ziel: sp.ziel && +sp.ziel.toFixed(3), ist: sp.gain && +sp.gain.gain.value.toFixed(3) })) : [],
        }),
    };
})();
