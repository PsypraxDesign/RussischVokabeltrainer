// Lautsprecherklang für Durchsagen in einer großen Halle: Stimme und Gong klingen, als kämen sie aus den Trichtern über dem Bahnsteig.
// Kette: enger Frequenzbereich (Trichter) → leichte Verzerrung → Kompressor → direkt + versetzte Echos (mehrere Lautsprecher entlang des
// Bahnsteigs) + Nachhall der Halle. Der Direktanteil bleibt am lautesten, damit man jedes Wort versteht.
//
// Benutzt von Stimmen.sage(text, figur, { halle: true | 'wagen' }) und Gorod.durchsage.spiele(ansage, band, { halle: true }).
// Ohne WebAudio (oder solange der Browser den Ton sperrt) klingt alles wie sonst. Die Browser-Ersatzstimme lässt sich nicht umleiten.
window.Lautsprecher = (function () {
    // Regler je Ort: Anteile von Direktklang, Echos [Sekunden, Anteil] und Hall, Länge des Halls in Sekunden, Gesamtlautstärke.
    // halle = Trichter über dem Bahnsteig, wagen = kleiner Lautsprecher in der Decke des Zuges (eng, fast ohne Nachhall)
    const WERTE = { halle: { direkt: 0.8, echos: [[0.071, 0.30], [0.137, 0.20], [0.223, 0.12]], hall: 0.95, laenge: 2.1, laut: 0.48 },
        wagen: { direkt: 0.9, echos: [[0.017, 0.35], [0.031, 0.22]], hall: 0.3, laenge: 0.4, laut: 0.5 } };

    function hallbild(ctx, laenge) {                                     // Nachhall: Rauschen, das ausklingt und dabei dumpfer wird
        const n = Math.floor(ctx.sampleRate * laenge), b = ctx.createBuffer(2, n, ctx.sampleRate);
        for (let k = 0; k < 2; k++) {
            const d = b.getChannelData(k); let tief = 0;
            for (let i = 0; i < n; i++) {
                const t = i / n, weich = 0.25 + 0.6 * t;
                tief = weich * tief + (1 - weich) * (Math.random() * 2 - 1);
                d[i] = tief * Math.pow(10, -3 * t) * Math.min(1, i / (ctx.sampleRate * 0.012));
            }
        }
        return b;
    }

    function baue(ctx, ziel, ort = 'halle') {
        const W = WERTE[ort];
        const filter = (art, hz, q, db) => { const f = ctx.createBiquadFilter(); f.type = art; f.frequency.value = hz; if (q) f.Q.value = q; if (db) f.gain.value = db; return f; };
        const laut = (v) => { const g = ctx.createGain(); g.gain.value = v; return g; };
        const ein = laut(1), kruemmung = new Float32Array(1025);
        for (let i = 0; i < 1025; i++) kruemmung[i] = Math.tanh(2.2 * (i / 512 - 1)) / Math.tanh(2.2);
        const zerr = ctx.createWaveShaper(); zerr.curve = kruemmung; zerr.oversample = '2x';
        const dicht = ctx.createDynamicsCompressor();
        dicht.threshold.value = -20; dicht.ratio.value = 4; dicht.attack.value = 0.004; dicht.release.value = 0.16;
        const trichter = [filter('highpass', 460, 0.9), filter('highpass', 380, 0.7), filter('peaking', 1450, 1.6, 7), zerr, filter('peaking', 2500, 3, 6), filter('lowpass', 3300, 1), filter('lowpass', 3800, 0.7), dicht];
        trichter.reduce((a, b) => { a.connect(b); return b; }, ein);
        const aus = laut(W.laut); aus.connect(ziel);
        dicht.connect(laut(W.direkt)).connect(aus);
        W.echos.forEach(([s, v], i) => {                     // die Nachbar-Lautsprecher: später, leiser, dumpfer, mal links, mal rechts
            const d = ctx.createDelay(0.5), g = laut(v), p = ctx.createStereoPanner ? ctx.createStereoPanner() : laut(1); d.delayTime.value = s;
            if (p.pan) p.pan.value = i % 2 ? 0.6 : -0.6;
            dicht.connect(d).connect(filter('lowpass', 2600 - i * 500)).connect(g).connect(p).connect(aus);
        });
        const falte = ctx.createConvolver(); falte.buffer = hallbild(ctx, W.laenge);
        dicht.connect(falte).connect(laut(W.hall)).connect(aus);
        return ein;
    }

    let ctx = null, ein = {};
    const umgeleitet = new WeakSet();
    // Kontext anlegen und wecken – so früh wie möglich rufen, damit er zum Abspielen läuft
    function bereit() {
        try {
            if (!ctx) { ctx = new (window.AudioContext || window.webkitAudioContext)(); ein = { halle: baue(ctx, ctx.destination, 'halle'), wagen: baue(ctx, ctx.destination, 'wagen') }; }
            if (ctx.state === 'suspended') ctx.resume();
            return true;
        } catch (e) { ctx = null; return false; }
    }
    // Ein Audio-Element durch die Lautsprecher schicken; false = es klingt wie sonst (ein schlafender Kontext würde es verstummen lassen)
    function leite(audio, ort) {
        if (!bereit() || ctx.state !== 'running' || umgeleitet.has(audio)) return false;
        try { ctx.createMediaElementSource(audio).connect(ein[ort] || ein.halle); umgeleitet.add(audio); return true; } catch (e) { return false; }
    }
    return { baue, bereit, leite, get ctx() { return ctx; }, get eingang() { return ein.halle; } };
})();
