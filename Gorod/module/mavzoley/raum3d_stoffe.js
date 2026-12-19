// Mausoleum in 3D – gemalte Oberflächen (alles Canvas, keine Bilddateien):
// Labradorit, Granit, Marmor, Samt, Kinoteppich, Wappen, Schilder, Plakat-Atlas, Leinwand-Ruhebild.
// Aufruf: const T = stoffe(k);  T.labra, T.granit … sind Canvas-Texturen (kachelbar, 1 Einheit = 1 Kachel).

const PUNKT = (s) => s.replace(/\u0301/g, '');            // ohne Betonungszeichen (Schilder, Plakate)

// Zufall mit Startwert, damit jedes Mal dasselbe Muster entsteht
export function zufall(start) {
    let a = start | 0;
    return () => {
        a = (a + 0x6D2B79F5) | 0;
        let t = Math.imul(a ^ (a >>> 15), 1 | a);
        t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
        return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
}

// Etwas malen, das an den Kachelrändern auf der Gegenseite weitergeht
function kachelnd(w, h, x, y, r, fn) {
    for (const dx of [-w, 0, w]) for (const dy of [-h, 0, h]) {
        if (x + dx + r > 0 && x + dx - r < w && y + dy + r > 0 && y + dy - r < h) fn(x + dx, y + dy);
    }
}

export function stoffe(k) {
    const { bild } = k;
    const T = {};
    const kacheln = { kacheln: [1, 1] };

    // ---------------------------------------------------------------- Labradorit: fast schwarz, mit blauem Schimmer
    T.labra = bild('mav-labra', 512, 512, (c, w, h) => {
        const r = zufall(11);
        c.fillStyle = '#161b25'; c.fillRect(0, 0, w, h);
        for (let i = 0; i < 220; i++) {                                   // wolkige Töne
            const x = r() * w, y = r() * h, rad = 30 + r() * 90;
            kachelnd(w, h, x, y, rad, (px, py) => {
                const g = c.createRadialGradient(px, py, 0, px, py, rad);
                g.addColorStop(0, `rgba(${34 + r() * 16},${40 + r() * 20},${58 + r() * 26},.30)`); g.addColorStop(1, 'rgba(20,24,34,0)');
                c.fillStyle = g; c.fillRect(px - rad, py - rad, rad * 2, rad * 2);
            });
        }
        for (let i = 0; i < 90; i++) {                                    // Schillerflecken (Labradorisieren): weiche, flache Lichtinseln
            const x = r() * w, y = r() * h, rad = 16 + r() * 48, a = r() * Math.PI, fl = 0.28 + r() * 0.3;
            const farbe = r() < 0.72 ? [48, 112 + r() * 70, 214] : [58, 190, 182];
            kachelnd(w, h, x, y, rad, (px, py) => {
                c.save(); c.translate(px, py); c.rotate(a); c.scale(1, fl);
                const g = c.createRadialGradient(0, 0, 0, 0, 0, rad);
                g.addColorStop(0, `rgba(${farbe[0]},${farbe[1]},${farbe[2]},${0.16 + r() * 0.26})`); g.addColorStop(1, `rgba(${farbe[0]},${farbe[1]},${farbe[2]},0)`);
                c.fillStyle = g; c.beginPath(); c.arc(0, 0, rad, 0, 7); c.fill(); c.restore();
            });
        }
        for (let i = 0; i < 520; i++) {                                   // helle Körner
            const x = r() * w, y = r() * h;
            c.fillStyle = `rgba(${150 + r() * 80},${160 + r() * 80},${190 + r() * 60},${0.07 + r() * 0.2})`; c.fillRect(x, y, 1 + r() * 1.6, 1 + r() * 1.2);
        }
        c.strokeStyle = 'rgba(0,0,0,.65)'; c.lineWidth = 3; c.strokeRect(0, 0, w, h);          // Plattenfuge
    }, kacheln);

    // ---------------------------------------------------------------- polierter Hallenboden: schwarz mit grauen Adern
    T.hallenboden = bild('mav-hallenboden', 512, 512, (c, w, h) => {
        const r = zufall(23);
        c.fillStyle = '#14161b'; c.fillRect(0, 0, w, h);
        for (let i = 0; i < 90; i++) {
            const x = r() * w, y = r() * h, rad = 40 + r() * 100;
            kachelnd(w, h, x, y, rad, (px, py) => {
                const g = c.createRadialGradient(px, py, 0, px, py, rad);
                g.addColorStop(0, `rgba(${40 + r() * 20},${44 + r() * 20},${54 + r() * 22},.32)`); g.addColorStop(1, 'rgba(0,0,0,0)');
                c.fillStyle = g; c.fillRect(px - rad, py - rad, rad * 2, rad * 2);
            });
        }
        for (let i = 0; i < 12; i++) {                                    // feine graue Adern
            let x = r() * w, y = r() * h, a = r() * 6.28;
            c.strokeStyle = `rgba(150,158,176,${0.09 + r() * 0.12})`; c.lineWidth = 0.8 + r() * 1.2;
            c.beginPath(); c.moveTo(x, y);
            for (let s = 0; s < 14; s++) { a += (r() - 0.5) * 0.9; x += Math.cos(a) * 24; y += Math.sin(a) * 24; c.lineTo(x, y); }
            c.stroke();
        }
        c.strokeStyle = 'rgba(0,0,0,.8)'; c.lineWidth = 4; c.strokeRect(0, 0, w, h);
        c.strokeStyle = 'rgba(120,126,140,.28)'; c.lineWidth = 1.2; c.strokeRect(3, 3, w - 6, h - 6);
    }, kacheln);

    // ---------------------------------------------------------------- Granit (Vestibül): kühles Grau mit Sprenkeln
    T.granit = bild('mav-granit', 512, 512, (c, w, h) => {
        const r = zufall(31);
        c.fillStyle = '#6b6e72'; c.fillRect(0, 0, w, h);
        for (let i = 0; i < 160; i++) {
            const x = r() * w, y = r() * h, rad = 20 + r() * 70;
            kachelnd(w, h, x, y, rad, (px, py) => {
                const g = c.createRadialGradient(px, py, 0, px, py, rad), v = 90 + r() * 40;
                g.addColorStop(0, `rgba(${v},${v},${v + 6},.22)`); g.addColorStop(1, 'rgba(0,0,0,0)');
                c.fillStyle = g; c.fillRect(px - rad, py - rad, rad * 2, rad * 2);
            });
        }
        for (let i = 0; i < 1800; i++) {                                   // Körner: hell, dunkel, rosa
            const x = r() * w, y = r() * h, t = r();
            c.fillStyle = t < 0.4 ? `rgba(20,22,26,${0.2 + r() * 0.4})` : t < 0.8 ? `rgba(220,222,226,${0.2 + r() * 0.35})` : `rgba(200,150,140,${0.2 + r() * 0.3})`;
            c.fillRect(x, y, 1 + r() * 2, 1 + r() * 1.6);
        }
        c.strokeStyle = 'rgba(30,32,36,.75)'; c.lineWidth = 3; c.strokeRect(0, 0, w, h);
        c.strokeStyle = 'rgba(180,184,190,.25)'; c.lineWidth = 1; c.strokeRect(3, 3, w - 6, h - 6);
    }, kacheln);

    // ---------------------------------------------------------------- Marmor (Vestibülboden, Portal): hell mit grauen Adern
    T.marmor = bild('mav-marmor', 512, 512, (c, w, h) => {
        const r = zufall(41);
        c.fillStyle = '#d9d6cf'; c.fillRect(0, 0, w, h);
        for (let i = 0; i < 80; i++) {
            const x = r() * w, y = r() * h, rad = 40 + r() * 100;
            kachelnd(w, h, x, y, rad, (px, py) => {
                const g = c.createRadialGradient(px, py, 0, px, py, rad), v = 200 + r() * 40;
                g.addColorStop(0, `rgba(${v},${v - 2},${v - 8},.45)`); g.addColorStop(1, 'rgba(255,255,255,0)');
                c.fillStyle = g; c.fillRect(px - rad, py - rad, rad * 2, rad * 2);
            });
        }
        for (let i = 0; i < 10; i++) {
            let x = r() * w, y = r() * h, a = r() * 6.28;
            c.strokeStyle = `rgba(110,114,124,${0.18 + r() * 0.25})`; c.lineWidth = 0.7 + r() * 1.6; c.lineCap = 'round';
            c.beginPath(); c.moveTo(x, y);
            for (let s = 0; s < 18; s++) { a += (r() - 0.5) * 1.0; x += Math.cos(a) * 22; y += Math.sin(a) * 22; c.lineTo(x, y); }
            c.stroke();
        }
        c.strokeStyle = 'rgba(70,72,78,.7)'; c.lineWidth = 3; c.strokeRect(0, 0, w, h);
    }, kacheln);

    // ---------------------------------------------------------------- Vestibülboden: heller Marmor mit dunklem Rautenband (ein Bild für 11 × 6,3 m)
    T.vestibuelboden = bild('mav-vboden', 1024, 586, (c, w, h) => {
        const r = zufall(43);
        c.fillStyle = '#cfcbc3'; c.fillRect(0, 0, w, h);
        for (let i = 0; i < 160; i++) {
            const x = r() * w, y = r() * h, rad = 40 + r() * 110;
            const g = c.createRadialGradient(x, y, 0, x, y, rad), v = 190 + r() * 50;
            g.addColorStop(0, `rgba(${v},${v - 2},${v - 8},.4)`); g.addColorStop(1, 'rgba(255,255,255,0)');
            c.fillStyle = g; c.fillRect(x - rad, y - rad, rad * 2, rad * 2);
        }
        for (let i = 0; i < 30; i++) {
            let x = r() * w, y = r() * h, a = r() * 6.28;
            c.strokeStyle = `rgba(110,114,124,${0.15 + r() * 0.25})`; c.lineWidth = 0.8 + r() * 1.6; c.lineCap = 'round';
            c.beginPath(); c.moveTo(x, y);
            for (let s = 0; s < 22; s++) { a += (r() - 0.5) * 1.0; x += Math.cos(a) * 24; y += Math.sin(a) * 24; c.lineTo(x, y); }
            c.stroke();
        }
        const m = w / 11;                                                   // 1 m = 93 Bildpunkte
        c.strokeStyle = 'rgba(60,62,68,.45)'; c.lineWidth = 2;                // Plattenfugen alle 1,4 m
        for (let x = 0; x <= w; x += m * 1.4) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, h); c.stroke(); }
        for (let y = 0; y <= h; y += m * 1.4) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); }
        // dunkler Läufer in der Mitte von der Tür zum Durchgang: Granitband mit Rautenreihe
        const cx = w / 2, bw = m * 3.0;
        c.fillStyle = '#3a3d44'; c.fillRect(cx - bw / 2, 0, bw, h);
        c.fillStyle = '#8c1f1f'; c.fillRect(cx - bw / 2 + 10, 0, 7, h); c.fillRect(cx + bw / 2 - 17, 0, 7, h);
        c.strokeStyle = '#b9965a'; c.lineWidth = 2.5; c.strokeRect(cx - bw / 2 + 24, -3, bw - 48, h + 6);
        for (let y = 24; y < h; y += 56) {
            c.fillStyle = '#b9965a'; c.beginPath(); c.moveTo(cx, y - 18); c.lineTo(cx + 18, y); c.lineTo(cx, y + 18); c.lineTo(cx - 18, y); c.closePath(); c.fill();
            c.fillStyle = '#7a1a1a'; c.beginPath(); c.moveTo(cx, y - 10); c.lineTo(cx + 10, y); c.lineTo(cx, y + 10); c.lineTo(cx - 10, y); c.closePath(); c.fill();
        }
        c.strokeStyle = 'rgba(40,40,46,.9)'; c.lineWidth = 10; c.strokeRect(0, 0, w, h);
    }, kacheln);

    // ---------------------------------------------------------------- Samt (Vorhang): dunkelrot, senkrechte Falten
    T.samt = bild('mav-samt', 256, 64, (c, w, h) => {
        const g = c.createLinearGradient(0, 0, w, 0);
        const n = 8;
        for (let i = 0; i <= n; i++) {
            const t = i / n, hell = (i % 2 === 0);
            g.addColorStop(t, hell ? '#a8201f' : '#5a0c10');
        }
        c.fillStyle = g; c.fillRect(0, 0, w, h);
        for (let i = 0; i < 400; i++) { c.fillStyle = `rgba(255,${120 + Math.random() * 60},${110 + Math.random() * 40},${Math.random() * 0.05})`; c.fillRect(Math.random() * w, Math.random() * h, 1, 1); }
    }, kacheln);

    // ---------------------------------------------------------------- Kinoteppich: Burgunder mit goldenem Art-déco-Muster
    T.teppich = bild('mav-teppich', 512, 512, (c, w, h) => {
        c.fillStyle = '#4d0f14'; c.fillRect(0, 0, w, h);
        const r = zufall(61);
        for (let i = 0; i < 4000; i++) { c.fillStyle = `rgba(${90 + r() * 60},20,24,${0.12 + r() * 0.2})`; c.fillRect(r() * w, r() * h, 2, 2); }
        c.strokeStyle = '#b8903c'; c.lineWidth = 2.4;
        const s = 128;
        for (let y = 0; y < h; y += s) for (let x = 0; x < w; x += s) {          // Fächer-Muster
            for (let a = 1; a <= 4; a++) { c.beginPath(); c.arc(x + s / 2, y + s, a * 14 + 4, Math.PI, 0); c.stroke(); }
            c.beginPath(); c.arc(x, y, 18, 0, Math.PI / 2); c.stroke(); c.beginPath(); c.arc(x + s, y, 18, Math.PI / 2, Math.PI); c.stroke();
            c.fillStyle = '#b8903c'; c.beginPath(); c.arc(x + s / 2, y + s * 0.42, 3.4, 0, 7); c.fill();
        }
    }, kacheln);

    // ---------------------------------------------------------------- Kinowand (eine Bucht: 1,32 m breit, 6,8 m hoch)
    T.kinowand = bild('mav-kinowand', 256, 1280, (c, w, h) => {
        const m = h / 6.8;
        const y = (v) => h - v * m;
        c.fillStyle = '#4a0e12'; c.fillRect(0, 0, w, h);                                // Samtbespannung
        for (let yy = y(4.4); yy < y(0.95); yy += 10) {
            for (let xx = 0; xx < w; xx += 20) {
                c.strokeStyle = 'rgba(140,40,40,.18)'; c.lineWidth = 1;
                c.beginPath(); c.moveTo(xx, yy); c.lineTo(xx + 10, yy + 5); c.lineTo(xx + 20, yy); c.stroke();
                c.beginPath(); c.moveTo(xx, yy + 10); c.lineTo(xx + 10, yy + 5); c.stroke();
            }
        }
        const holz = c.createLinearGradient(0, 0, w, 0); holz.addColorStop(0, '#3a1f12'); holz.addColorStop(0.5, '#5b3320'); holz.addColorStop(1, '#3a1f12');
        c.fillStyle = holz; c.fillRect(0, y(0.95), w, 0.95 * m);                          // Holzsockel
        c.fillStyle = '#b8903c'; c.fillRect(0, y(0.97), w, 5); c.fillRect(0, y(0.12), w, 3);
        c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 2; c.strokeRect(14, y(0.84), w - 28, 0.62 * m);
        c.fillStyle = '#2e0709'; c.fillRect(0, y(5.3), w, 0.9 * m);                         // Fries (dunkler) …
        c.fillStyle = '#b8903c'; c.fillRect(0, y(4.45), w, 4); c.fillRect(0, y(5.3), w, 4);
        c.strokeStyle = '#b8903c'; c.lineWidth = 2.2;                                     // … mit goldener Zickzacklinie
        c.beginPath(); for (let xx = 0; xx <= w; xx += 32) { c.lineTo(xx, y(4.87) + (xx / 32 % 2 ? 12 : -12)); } c.stroke();
        c.fillStyle = '#3a0a0e'; c.fillRect(0, 0, w, y(5.3));                              // Wandstück darüber
    }, kacheln);

    // ---------------------------------------------------------------- Decke des Kinosaals (12,4 × 14,3 m)
    T.kinodecke = bild('mav-kinodecke', 1024, 1184, (c, w, h) => {
        c.fillStyle = '#2a0a0d'; c.fillRect(0, 0, w, h);
        const gold = '#c19a4a';
        c.strokeStyle = gold; c.lineWidth = 5;
        for (let i = 0; i < 4; i++) {                                                      // Rahmen nach innen gestuft
            const d = 40 + i * 46; c.strokeStyle = i % 2 ? '#7a5a22' : gold; c.lineWidth = i % 2 ? 3 : 6;
            c.strokeRect(d, d, w - 2 * d, h - 2 * d);
        }
        c.strokeStyle = gold; c.lineWidth = 3;
        const cx = w / 2, cy = h / 2;
        for (let a = 0; a < 16; a++) {                                                      // Sonne in der Mitte
            const t = a / 16 * Math.PI * 2; c.beginPath(); c.moveTo(cx + Math.cos(t) * 70, cy + Math.sin(t) * 70); c.lineTo(cx + Math.cos(t) * 190, cy + Math.sin(t) * 190); c.stroke();
        }
        c.beginPath(); c.arc(cx, cy, 62, 0, 7); c.stroke(); c.beginPath(); c.arc(cx, cy, 200, 0, 7); c.stroke();
        for (const yy of [cy - 330, cy + 330]) { c.beginPath(); c.arc(cx, yy, 70, 0, 7); c.stroke(); c.beginPath(); c.arc(cx, yy, 36, 0, 7); c.stroke(); }
    });

    // ---------------------------------------------------------------- Deckenspiegel der Trauerhalle: Stern im Kranz
    T.hallenstern = bild('mav-hallenstern', 640, 525, (c, w, h) => {
        const g = c.createRadialGradient(w / 2, h / 2, 10, w / 2, h / 2, w * 0.7);
        g.addColorStop(0, '#fff0cf'); g.addColorStop(0.55, '#f0cf93'); g.addColorStop(1, '#c79150');
        c.fillStyle = g; c.fillRect(0, 0, w, h);
        c.strokeStyle = 'rgba(120,60,20,.5)'; c.lineWidth = 3; c.strokeRect(8, 8, w - 16, h - 16);
        // roter Stern mit goldener Fassung
        const stern = (rad, innen, rot) => {
            c.beginPath();
            for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? innen : rad; c.lineTo(w / 2 + Math.cos(a) * q, h / 2 + Math.sin(a) * q); }
            c.closePath(); c.fillStyle = rot; c.fill();
        };
        c.shadowColor = 'rgba(0,0,0,.4)'; c.shadowBlur = 14;
        stern(205, 84, '#c9983c'); c.shadowBlur = 0;
        stern(184, 74, '#b5181e');
        c.strokeStyle = 'rgba(255,200,170,.45)'; c.lineWidth = 2;                                // Kanten
        for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + i * Math.PI * 2 / 5; c.beginPath(); c.moveTo(w / 2, h / 2); c.lineTo(w / 2 + Math.cos(a) * 184, h / 2 + Math.sin(a) * 184); c.stroke(); }
        const kranz = (s) => { for (let i = 0; i < 14; i++) { const a = Math.PI * 0.66 + i * 0.12 * s, x = w / 2 + s * Math.cos(a) * 236 * -1, y = h / 2 + Math.sin(a) * 236; c.fillStyle = '#9d7430'; c.beginPath(); c.ellipse(x, y, 11, 5, a * s, 0, 7); c.fill(); } };
        c.globalAlpha = 0.0; kranz(1); kranz(-1); c.globalAlpha = 1;
    });

    // ---------------------------------------------------------------- Staatswappen der UdSSR (Relief, Medaillon 512 × 512)
    T.wappen = bild('mav-wappen', 512, 512, (c, w, h) => {
        const cx = w / 2, cy = h / 2;
        const gold = (x0, y0, x1, y1) => { const g = c.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, '#fbe6a5'); g.addColorStop(0.5, '#cf9d45'); g.addColorStop(1, '#7c5518'); return g; };
        // Grund: dunkles Rot mit Strahlen der aufgehenden Sonne
        const grund = c.createRadialGradient(cx, cy + 90, 20, cx, cy + 90, 300);
        grund.addColorStop(0, '#b32424'); grund.addColorStop(1, '#5f0e12');
        c.fillStyle = grund; c.fillRect(0, 0, w, h);
        c.save(); c.translate(cx, cy + 96);
        for (let i = 0; i < 17; i++) {
            const a = Math.PI + (i + 0.5) * Math.PI / 17, b = Math.PI / 52;
            c.fillStyle = i % 2 ? 'rgba(255,214,140,.55)' : 'rgba(255,214,140,.30)';
            c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 330, a - b, a + b); c.closePath(); c.fill();
        }
        c.restore();
        // Ähren links und rechts (gold)
        const aehre = (s) => {
            for (let i = 0; i < 17; i++) {
                const t = i / 16, a = Math.PI * (0.62 + 0.62 * t), px = cx + s * Math.cos(a) * -170 * 1, py = cy + 25 + Math.sin(a) * 190 - 20;
                const x = cx + s * (-Math.cos(a)) * 175, y = cy + 10 + Math.sin(a) * 185 * 0.98;
                c.save(); c.translate(x, y); c.rotate(s * (a - Math.PI / 2) * -1 + (s > 0 ? 0.2 : -0.2));
                c.fillStyle = gold(-12, -22, 12, 22);
                for (const q of [-1, 1]) { c.beginPath(); c.ellipse(q * 9, 0, 6.5, 19, q * 0.35, 0, 7); c.fill(); }
                c.beginPath(); c.ellipse(0, -16, 6, 15, 0, 0, 7); c.fill();
                c.restore();
            }
        };
        aehre(1); aehre(-1);
        // Globus mit Gitternetz
        const gl = c.createRadialGradient(cx - 40, cy - 30, 10, cx, cy, 130);
        gl.addColorStop(0, '#6b9bd0'); gl.addColorStop(1, '#1d3a64');
        c.fillStyle = gl; c.beginPath(); c.arc(cx, cy + 10, 124, 0, 7); c.fill();
        c.strokeStyle = 'rgba(245,214,140,.8)'; c.lineWidth = 2.4;
        c.beginPath(); c.arc(cx, cy + 10, 124, 0, 7); c.stroke();
        for (const e of [0.35, 0.7]) { c.beginPath(); c.ellipse(cx, cy + 10, 124 * e, 124, 0, 0, 7); c.stroke(); }
        for (const dy of [-64, 0, 64]) { c.beginPath(); c.ellipse(cx, cy + 10 + dy, Math.sqrt(124 * 124 - dy * dy), 14, 0, 0, 7); c.stroke(); }
        // Hammer und Sichel (golden)
        c.save(); c.translate(cx, cy + 12);
        c.shadowColor = 'rgba(0,0,0,.55)'; c.shadowBlur = 8; c.shadowOffsetY = 4;
        c.fillStyle = gold(-60, -80, 60, 80);
        c.save(); c.rotate(0.62);                                   // Hammer: Stiel + Kopf
        c.fillRect(-9, -100, 18, 205); c.fillRect(-42, -100, 84, 40); c.restore();
        c.strokeStyle = gold(-90, 90, 90, -90); c.lineWidth = 22; c.lineCap = 'round';   // Sichel: Bogen + Griff
        c.beginPath(); c.arc(-4, 4, 84, Math.PI * 0.18, Math.PI * 1.55); c.stroke();
        c.lineWidth = 13; c.beginPath(); c.moveTo(-60, 90); c.lineTo(-110, 130); c.stroke();
        c.restore();
        // Band mit Schleifen (rot) unten
        c.fillStyle = '#c4161c'; c.strokeStyle = '#e9c070'; c.lineWidth = 3;
        c.beginPath(); c.moveTo(cx - 190, cy + 190); c.quadraticCurveTo(cx, cy + 250, cx + 190, cy + 190); c.lineTo(cx + 190, cy + 224); c.quadraticCurveTo(cx, cy + 288, cx - 190, cy + 224); c.closePath(); c.fill(); c.stroke();
        // roter Stern oben
        c.save(); c.translate(cx, 62); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 10;
        for (const [rad, innen, f] of [[56, 23, gold(-50, -50, 50, 50)], [46, 19, '#cf1a20']]) {
            c.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? innen : rad; c.lineTo(Math.cos(a) * q, Math.sin(a) * q); }
            c.closePath(); c.fillStyle = f; c.fill();
        }
        c.restore();
        // Rand
        c.lineWidth = 16; c.strokeStyle = gold(0, 0, w, h); c.beginPath(); c.arc(cx, cy, 246, 0, 7); c.stroke();
        c.lineWidth = 2; c.strokeStyle = 'rgba(60,30,0,.55)'; c.beginPath(); c.arc(cx, cy, 236, 0, 7); c.stroke();
    });

    // ---------------------------------------------------------------- Schild (Messingbuchstaben auf dunklem Grund)
    T.schild = (text, w, h, { grund = '#1b1b1f', schrift = '#e9c778', rahmen = '#b8903c', px = 70, leuchtet = false } = {}) =>
        bild(`mav-schild ${text} ${w}x${h} ${grund} ${schrift} ${px}`, 512, Math.round(512 * h / w), (c, cw, ch) => {
            c.fillStyle = grund; c.fillRect(0, 0, cw, ch);
            c.strokeStyle = rahmen; c.lineWidth = 6; c.strokeRect(7, 7, cw - 14, ch - 14);
            c.lineWidth = 1.6; c.strokeRect(16, 16, cw - 32, ch - 32);
            c.fillStyle = schrift; c.textAlign = 'center'; c.textBaseline = 'middle';
            let p = Math.min(px, ch * 0.5);
            do { c.font = `700 ${p}px "PT Serif", serif`; p -= 2; } while (c.measureText(text).width > cw - 64 && p > 12);
            if (leuchtet) { c.shadowColor = schrift; c.shadowBlur = 14; }
            c.fillText(text, cw / 2, ch / 2 + 3);
        });

    // ---------------------------------------------------------------- Roter Platz hinter der Tür (Tageslicht)
    T.platz = bild('mav-platz', 512, 640, (c, w, h) => {
        const himmel = c.createLinearGradient(0, 0, 0, h);
        himmel.addColorStop(0, '#8fb8e0'); himmel.addColorStop(0.55, '#d6e6f2'); himmel.addColorStop(1, '#f4ecd8');
        c.fillStyle = himmel; c.fillRect(0, 0, w, h);
        c.fillStyle = 'rgba(255,255,255,.9)'; for (const [x, y, r] of [[120, 120, 44], [180, 108, 36], [360, 190, 40], [310, 200, 30]]) { c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
        // Kremlmauer mit Zinnen und Turm
        c.fillStyle = '#9d3a2a'; c.fillRect(0, 390, w, 70);
        for (let x = 0; x < w; x += 28) c.fillRect(x + 4, 376, 16, 16);
        c.fillStyle = '#b6483a'; c.fillRect(300, 250, 70, 150); c.fillRect(310, 228, 50, 30);
        c.fillStyle = '#4c8a64'; c.beginPath(); c.moveTo(300, 250); c.lineTo(335, 130); c.lineTo(370, 250); c.closePath(); c.fill();
        c.fillStyle = '#f0c850'; c.fillRect(331, 108, 8, 28); c.fillStyle = '#d91f26'; c.beginPath();
        for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? 7 : 17; c.lineTo(335 + Math.cos(a) * q, 104 + Math.sin(a) * q); } c.fill();
        // Pflaster
        c.fillStyle = '#b8a48c'; c.fillRect(0, 460, w, h - 460);
        c.strokeStyle = 'rgba(80,60,46,.28)'; c.lineWidth = 2;
        for (let i = 0; i < 14; i++) { c.beginPath(); c.moveTo(w / 2 + (i - 7) * 8, 460); c.lineTo((i - 7) * 70 + w / 2, h); c.stroke(); }
        for (let y = 470; y < h; y += 14 + (y - 460) * 0.09) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); }
    });

    // ---------------------------------------------------------------- Strahlensonne über dem Vorhang (Art déco, 10 × 1,05 m)
    T.sonne = bild('mav-sonne', 1024, 108, (c, w, h) => {
        c.fillStyle = '#2c0a0d'; c.fillRect(0, 0, w, h);
        c.save(); c.translate(w / 2, h + 20);
        for (let i = 0; i < 41; i++) {
            const a = Math.PI + (i + 0.5) * Math.PI / 41, d = Math.PI / 120;
            c.fillStyle = i % 2 ? '#c19a4a' : '#8a6a28';
            c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 900, a - d * (i % 2 ? 1.4 : 0.8), a + d * (i % 2 ? 1.4 : 0.8)); c.closePath(); c.fill();
        }
        c.restore();
        const g = c.createRadialGradient(w / 2, h + 20, 4, w / 2, h + 20, 70); g.addColorStop(0, '#fff0c0'); g.addColorStop(1, 'rgba(255,220,140,0)');
        c.fillStyle = g; c.fillRect(0, 0, w, h);
        c.strokeStyle = '#c19a4a'; c.lineWidth = 4; c.strokeRect(2, 2, w - 4, h - 4);
    }, kacheln);

    // ---------------------------------------------------------------- Ruhebild der Leinwand: «КИНОТЕАТР ИСТОРИИ»
    T.ruhebild = (c) => {
        const w = 1024, h = 576;
        const g = c.createRadialGradient(w / 2, h * 0.5, 40, w / 2, h * 0.5, w * 0.7);
        g.addColorStop(0, '#fff3d6'); g.addColorStop(0.35, '#f2d99a'); g.addColorStop(1, '#6a4515');
        c.fillStyle = g; c.fillRect(0, 0, w, h);
        c.save(); c.translate(w / 2, h * 0.92);
        for (let i = 0; i < 25; i++) {                                         // Sonnenstrahlen
            const a = Math.PI + (i + 0.5) * Math.PI / 25, b = Math.PI / 90;
            c.fillStyle = i % 2 ? 'rgba(255,255,255,.18)' : 'rgba(110,60,10,.12)';
            c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 900, a - b, a + b); c.closePath(); c.fill();
        }
        c.restore();
        c.strokeStyle = 'rgba(90,50,10,.8)'; c.lineWidth = 6; c.strokeRect(34, 34, w - 68, h - 68);
        c.lineWidth = 2; c.strokeRect(50, 50, w - 100, h - 100);
        // Schrift in der Mitte gestapelt: auch durch den Spalt des geschlossenen Vorhangs lesbar
        c.fillStyle = '#4a1a10'; c.textAlign = 'center'; c.textBaseline = 'middle';
        c.font = '700 104px "PT Serif", serif'; c.fillText('КИНО', w / 2, h * 0.215);
        c.fillText('ТЕАТР', w / 2, h * 0.4);
        c.font = '700 70px "PT Serif", serif'; c.fillText('ИСТОРИИ', w / 2, h * 0.58);
        c.fillStyle = '#7a1a1a'; c.beginPath();
        for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? 15 : 37; c.lineTo(w / 2 + Math.cos(a) * q, h * 0.80 + Math.sin(a) * q); }
        c.closePath(); c.fill();
    };

    return T;
}

export { PUNKT };
