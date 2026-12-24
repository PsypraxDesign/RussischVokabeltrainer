// Geräusche der Metro, vollständig berechnet (WebAudio): Rollen und Pfeifen je nach Tempo, Türsignal, Druckluft.
// Leiser, solange jemand spricht; aus mit dem Knopf neben „Fahrgeräusch“ (stand.klang_aus).
export function klang(G) {
    let ctx = null, rollen, pfeifen, hoch, band, haupt, noise;
    function an() {
        if (ctx || !Stimmen.darfTon() || G.stand.klang_aus) return !!ctx;
        ctx = new (window.AudioContext || window.webkitAudioContext)();
        noise = ctx.createBuffer(1, ctx.sampleRate * 3, ctx.sampleRate);
        const d = noise.getChannelData(0); let b = 0;
        for (let i = 0; i < d.length; i++) { b = 0.97 * b + 0.03 * (Math.random() * 2 - 1); d[i] = b * 9 + (Math.random() * 2 - 1) * 0.08; }
        haupt = ctx.createGain(); haupt.gain.value = 0.5; haupt.connect(ctx.destination);
        const q = ctx.createBufferSource(); q.buffer = noise; q.loop = true;
        band = ctx.createBiquadFilter(); band.type = 'lowpass'; band.frequency.value = 200;
        rollen = ctx.createGain(); rollen.gain.value = 0; q.connect(band).connect(rollen).connect(haupt); q.start();
        hoch = ctx.createOscillator(); hoch.type = 'triangle'; hoch.frequency.value = 80;
        pfeifen = ctx.createGain(); pfeifen.gain.value = 0; hoch.connect(pfeifen).connect(haupt); hoch.start();
        return true;
    }
    let letzte = 0;
    return {
        tempo(v, innen) {                                       // v = 0 … 1
            if (!an()) return;
            const jetzt = ctx.currentTime; if (jetzt - letzte < 0.05) return; letzte = jetzt;
            const leise = G.stand.klang_aus || document.hidden ? 0 : Stimmen.ruhe() < 600 ? 0.3 : 1;
            haupt.gain.setTargetAtTime(0.5 * leise, jetzt, 0.12);
            band.frequency.setTargetAtTime(130 + 700 * v, jetzt, 0.1);
            const stoss = v > 0.05 ? 1 + 0.35 * Math.max(0, Math.sin(jetzt * 9 * v)) ** 8 : 1;
            rollen.gain.setTargetAtTime((innen ? 0.32 : 0.22) * Math.sqrt(v) * stoss, jetzt, 0.05);
            hoch.frequency.setTargetAtTime(90 + 620 * v, jetzt, 0.08);
            pfeifen.gain.setTargetAtTime(0.022 * Math.min(1, v * 3) * (1 - 0.5 * v), jetzt, 0.1);
        },
        signal() {                                              // vor dem Schließen: zwei Töne
            if (!an() || G.stand.klang_aus) return;
            [[880, 0], [698, 0.28]].forEach(([f, t]) => {
                const o = ctx.createOscillator(), g = ctx.createGain(), a = ctx.currentTime + t;
                o.frequency.value = f; g.gain.setValueAtTime(0, a); g.gain.linearRampToValueAtTime(0.12, a + 0.02); g.gain.exponentialRampToValueAtTime(0.001, a + 0.5);
                o.connect(g).connect(haupt); o.start(a); o.stop(a + 0.55);
            });
        },
        tuer() {
            if (!an() || G.stand.klang_aus) return;
            const q = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain(), a = ctx.currentTime;
            q.buffer = noise; f.type = 'highpass'; f.frequency.value = 1800;
            g.gain.setValueAtTime(0.5, a); g.gain.exponentialRampToValueAtTime(0.001, a + 0.7);
            q.connect(f).connect(g).connect(haupt); q.start(a, Math.random()); q.stop(a + 0.8);
        },
        ende() { if (ctx) ctx.close(); ctx = null; },
    };
}
