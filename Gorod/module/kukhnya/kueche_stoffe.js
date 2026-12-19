// Küche in 3D – gemalte Oberflächen (Canvas): Dielen, Gschel-Fliesen, Arbeitsplatte, Putz, Garten, Läufer, Tischdecke, Uhr.
import { X1, X2, Z1, Z2 } from './kueche_masse.js';

export function stoffe(k) {
    const { THREE, bild } = k;
    const zufall = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
    const T = {}, M = {};

    // ---- Dielen (1 m × 1 m: sechs Bohlen, Stöße versetzt)
    const dielen = (name, kacheln) => bild(name, 512, 512, (c, w, h) => {
        const n = 6, bh = h / n;
        for (let i = 0; i < n; i++) {
            let x = -zufall() * 200;
            while (x < w) {
                const len = 220 + zufall() * 220, t = 0.93 + zufall() * 0.12;
                c.fillStyle = `rgb(${Math.round(222 * t)},${Math.round(190 * t)},${Math.round(142 * t)})`;
                c.fillRect(x, i * bh, len, bh);
                for (let j = 0; j < 7; j++) {
                    c.strokeStyle = `rgba(150,105,60,${0.1 + zufall() * 0.12})`; c.lineWidth = 1 + zufall();
                    const y = i * bh + 4 + zufall() * (bh - 8);
                    c.beginPath(); c.moveTo(x, y); c.bezierCurveTo(x + len * 0.3, y + zufall() * 5 - 2.5, x + len * 0.6, y + zufall() * 5 - 2.5, x + len, y); c.stroke();
                }
                c.fillStyle = 'rgba(90,60,30,.55)'; c.fillRect(x, i * bh, 2, bh);
                x += len;
            }
            c.fillStyle = 'rgba(90,60,30,.5)'; c.fillRect(0, i * bh, w, 2);
            c.fillStyle = 'rgba(255,240,210,.18)'; c.fillRect(0, i * bh + 2, w, 2);
        }
    }, { kacheln });
    T.boden = dielen('kk-boden', [(X2 - X1), (Z2 - Z1)]);

    // ---- Gschel-Fliesen: Textur = 2 × 2 Fliesen à 15 cm (zwei Muster, zwei Drehungen)
    function petal(c, x, y, len, wid, ang, tief = '#17428f', hell = '#5b86cf') {
        c.save(); c.translate(x, y); c.rotate(ang);
        const g = c.createLinearGradient(0, 0, 0, -len); g.addColorStop(0, tief); g.addColorStop(0.55, hell); g.addColorStop(1, '#dfe9f8');
        c.fillStyle = g; c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(wid, -len * 0.25, wid * 0.8, -len * 0.85, 0, -len); c.bezierCurveTo(-wid * 0.8, -len * 0.85, -wid, -len * 0.25, 0, 0); c.fill();
        c.strokeStyle = tief; c.lineWidth = 1.1; c.stroke();
        c.restore();
    }
    function kachelA(c, x0, y0, s, drehung) {       // Rose mit Blättern und Eckfächern
        c.save(); c.translate(x0 + s / 2, y0 + s / 2); c.rotate(drehung);
        for (let i = 0; i < 4; i++) { c.save(); c.rotate(i * Math.PI / 2 + Math.PI / 4); petal(c, 0, 0, s * 0.46, s * 0.1, 0, '#1b4592', '#7aa0d8'); c.restore(); }
        for (let i = 0; i < 6; i++) petal(c, 0, 0, s * 0.27, s * 0.095, i * Math.PI / 3);
        c.fillStyle = '#17428f'; c.beginPath(); c.arc(0, 0, s * 0.045, 0, 7); c.fill();
        c.fillStyle = '#e8eefa'; c.beginPath(); c.arc(0, 0, s * 0.02, 0, 7); c.fill();
        for (let i = 0; i < 4; i++) {
            c.save(); c.rotate(i * Math.PI / 2); c.translate(s * 0.4, s * 0.4);
            for (let j = 0; j < 3; j++) petal(c, 0, 0, s * 0.15, s * 0.04, Math.PI * 0.75 + (j - 1) * 0.5, '#1f4c9a', '#8fb0e0');
            c.restore();
        }
        c.restore();
    }
    function kachelB(c, x0, y0, s, drehung) {       // Raute mit Tüpfeln und Vierblatt
        c.save(); c.translate(x0 + s / 2, y0 + s / 2); c.rotate(drehung);
        c.strokeStyle = '#1b4592'; c.lineWidth = 2.2; c.beginPath(); c.moveTo(0, -s * 0.4); c.lineTo(s * 0.4, 0); c.lineTo(0, s * 0.4); c.lineTo(-s * 0.4, 0); c.closePath(); c.stroke();
        c.lineWidth = 1; c.beginPath(); c.moveTo(0, -s * 0.34); c.lineTo(s * 0.34, 0); c.lineTo(0, s * 0.34); c.lineTo(-s * 0.34, 0); c.closePath(); c.stroke();
        for (let i = 0; i < 4; i++) { c.save(); c.rotate(i * Math.PI / 2); petal(c, 0, 0, s * 0.24, s * 0.085, 0, '#1b4592', '#6f98d4'); c.restore(); }
        for (let i = 0; i < 4; i++) { c.save(); c.rotate(i * Math.PI / 2 + Math.PI / 4); c.fillStyle = '#2a5aae'; for (let j = 0; j < 3; j++) { c.beginPath(); c.arc(0, -s * 0.31 - j * s * 0.045, 2.2 - j * 0.4, 0, 7); c.fill(); } c.restore(); }
        for (let i = 0; i < 4; i++) { c.save(); c.rotate(i * Math.PI / 2); c.translate(s * 0.4, s * 0.4); petal(c, 0, 0, s * 0.18, s * 0.05, Math.PI * 0.75, '#1f4c9a', '#9db8e4'); c.restore(); }
        c.restore();
    }
    T.fliese = bild('kk-fliese', 256, 256, (c, w, h) => {
        const s = w / 2;
        const bilder = [[kachelA, 0], [kachelB, Math.PI / 4], [kachelB, 0], [kachelA, Math.PI / 2]];
        bilder.forEach(([f, d], i) => {
            const x = (i % 2) * s, y = Math.floor(i / 2) * s;
            const g = c.createLinearGradient(x, y, x + s, y + s); g.addColorStop(0, '#fbfcfe'); g.addColorStop(1, '#e9eef6');
            c.fillStyle = g; c.fillRect(x, y, s, s);
            f(c, x, y, s, d);
            c.strokeStyle = 'rgba(255,255,255,.9)'; c.lineWidth = 2; c.strokeRect(x + 2, y + 2, s - 4, s - 4);
        });
        c.fillStyle = '#b9c0cb'; c.fillRect(0, s - 1.5, w, 3); c.fillRect(s - 1.5, 0, 3, h); c.fillRect(0, 0, w, 1.5); c.fillRect(0, 0, 1.5, h); c.fillRect(0, h - 1.5, w, 1.5); c.fillRect(w - 1.5, 0, 1.5, h);
    }, { kacheln: [1, 1] });

    // ---- Holz der Arbeitsplatten und des Tisches
    T.holz = bild('kk-holz', 512, 256, (c, w, h) => {
        c.fillStyle = '#c0925c'; c.fillRect(0, 0, w, h);
        for (let i = 0; i < 4; i++) {
            const t = 0.9 + zufall() * 0.2;
            c.fillStyle = `rgb(${Math.round(192 * t)},${Math.round(146 * t)},${Math.round(92 * t)})`; c.fillRect(0, i * h / 4, w, h / 4);
            for (let j = 0; j < 22; j++) {
                const y = i * h / 4 + zufall() * h / 4;
                c.strokeStyle = `rgba(110,70,30,${0.08 + zufall() * 0.14})`; c.lineWidth = 0.6 + zufall() * 1.4;
                c.beginPath(); c.moveTo(0, y); c.bezierCurveTo(w * 0.3, y + zufall() * 6 - 3, w * 0.7, y + zufall() * 6 - 3, w, y); c.stroke();
            }
            c.fillStyle = 'rgba(70,45,20,.5)'; c.fillRect(0, i * h / 4, w, 1.5);
        }
    });
    // ---- Putz (leicht körnig, gebrochenes Weiß)
    T.putz = bild('kk-putz', 256, 256, (c, w, h) => {
        c.fillStyle = '#f0e9d8'; c.fillRect(0, 0, w, h);
        for (let i = 0; i < 2600; i++) { c.fillStyle = zufall() > 0.5 ? 'rgba(210,196,166,.28)' : 'rgba(255,252,242,.35)'; c.fillRect(zufall() * w, zufall() * h, 1 + zufall() * 2, 1 + zufall() * 2); }
    });
    // ---- Garten vor den Fenstern
    T.garten = bild('kk-garten', 1024, 512, (c, w, h) => {
        const g = c.createLinearGradient(0, 0, 0, h * 0.62); g.addColorStop(0, '#8cc4ec'); g.addColorStop(1, '#eaf5fb');
        c.fillStyle = g; c.fillRect(0, 0, w, h);
        c.fillStyle = 'rgba(255,255,255,.85)';
        [[150, 90, 90], [420, 60, 70], [760, 110, 100], [940, 55, 60]].forEach(([x, y, r]) => { for (let i = 0; i < 5; i++) { c.beginPath(); c.ellipse(x + i * r * 0.35 - r * 0.7, y + (i % 2) * 10, r * 0.5, r * 0.25, 0, 0, 7); c.fill(); } });
        c.fillStyle = '#86b46a'; c.beginPath(); c.moveTo(0, h * 0.62); for (let x = 0; x <= w; x += 40) c.lineTo(x, h * 0.55 + Math.sin(x * 0.011) * 20); c.lineTo(w, h * 0.7); c.lineTo(0, h * 0.7); c.fill();
        c.fillStyle = '#6fa055'; c.fillRect(0, h * 0.64, w, h * 0.4);
        for (let i = 0; i < 700; i++) { c.fillStyle = ['#5a8f45', '#7fb060', '#4f843d'][i % 3]; c.fillRect(zufall() * w, h * 0.64 + zufall() * h * 0.36, 2, 5 + zufall() * 6); }
        for (let i = 0; i < 90; i++) { c.fillStyle = ['#fff', '#f2d64a', '#e7706a'][i % 3]; c.beginPath(); c.arc(zufall() * w, h * 0.7 + zufall() * h * 0.28, 2 + zufall() * 2, 0, 7); c.fill(); }
        // Birken
        [[90, 1.0], [250, 0.8], [610, 1.1], [860, 0.9], [980, 0.7]].forEach(([x, sk]) => {
            const th = 40 * sk, top = h * 0.12;
            c.fillStyle = '#f2efe6'; c.fillRect(x - th / 2, top + 40, th, h * 0.62 - top);
            c.fillStyle = '#2a2a2a'; for (let j = 0; j < 14; j++) c.fillRect(x - th / 2 + zufall() * 4, top + 60 + j * 30 * sk + zufall() * 8, th * (0.3 + zufall() * 0.5), 3 + zufall() * 3);
            for (let j = 0; j < 22; j++) { c.fillStyle = ['rgba(120,180,80,.85)', 'rgba(150,200,100,.85)', 'rgba(95,155,70,.85)'][j % 3]; c.beginPath(); c.ellipse(x + (zufall() - 0.5) * 150 * sk, top + zufall() * 170 * sk, 26 * sk, 20 * sk, zufall(), 0, 7); c.fill(); }
        });
        // Holzzaun und Beet
        c.fillStyle = '#9b7348'; for (let x = 0; x < w; x += 48) c.fillRect(x, h * 0.64, 36, 70);
        c.fillStyle = '#7a5733'; c.fillRect(0, h * 0.66, w, 8); c.fillRect(0, h * 0.74, w, 8);
    });
    // ---- Läufer (rot-weiß-blau gewebt)
    T.laeufer = bild('kk-laeufer', 256, 512, (c, w, h) => {
        c.fillStyle = '#efe4cb'; c.fillRect(0, 0, w, h);
        c.fillStyle = '#b5301f'; c.fillRect(0, 0, w, 30); c.fillRect(0, h - 30, w, 30); c.fillRect(0, 0, 30, h); c.fillRect(w - 30, 0, 30, h);
        c.fillStyle = '#1f4a9a'; c.fillRect(34, 34, w - 68, 6); c.fillRect(34, h - 40, w - 68, 6); c.fillRect(34, 34, 6, h - 68); c.fillRect(w - 40, 34, 6, h - 68);
        for (let i = 0; i < 5; i++) {
            const y = 90 + i * 80;
            c.fillStyle = i % 2 ? '#1f4a9a' : '#b5301f'; c.beginPath(); c.moveTo(w / 2, y - 34); c.lineTo(w / 2 + 52, y); c.lineTo(w / 2, y + 34); c.lineTo(w / 2 - 52, y); c.fill();
            c.fillStyle = '#efe4cb'; c.beginPath(); c.moveTo(w / 2, y - 16); c.lineTo(w / 2 + 24, y); c.lineTo(w / 2, y + 16); c.lineTo(w / 2 - 24, y); c.fill();
        }
        for (let y = 0; y < h; y += 3) { c.fillStyle = 'rgba(0,0,0,.05)'; c.fillRect(0, y, w, 1); }
    });
    // ---- Tischdecke (rot-weiß kariert) – Kacheln so, dass ein Karo 4 cm misst
    T.karo = bild('kk-karo', 128, 128, (c, w, h) => {
        c.fillStyle = '#f6f1e6'; c.fillRect(0, 0, w, h);
        c.fillStyle = 'rgba(194,50,31,.42)'; c.fillRect(0, 0, w, h / 2); c.fillRect(0, 0, w / 2, h);
        c.fillStyle = 'rgba(194,50,31,.34)'; c.fillRect(0, 0, w / 2, h / 2);
    }, { kacheln: [8, 5] });
    // ---- Zifferblatt der Wanduhr
    T.uhr = bild('kk-uhr', 256, 256, (c, w, h) => {
        c.fillStyle = '#fbf7ec'; c.beginPath(); c.arc(128, 128, 126, 0, 7); c.fill();
        c.strokeStyle = '#1f4a9a'; c.lineWidth = 5; c.beginPath(); c.arc(128, 128, 112, 0, 7); c.stroke();
        for (let i = 0; i < 60; i++) {
            const a = i * Math.PI / 30, l = i % 5 ? 6 : 14;
            c.strokeStyle = i % 5 ? '#4a6aa8' : '#1f3f86'; c.lineWidth = i % 5 ? 1.5 : 3.5;
            c.beginPath(); c.moveTo(128 + Math.sin(a) * 105, 128 - Math.cos(a) * 105); c.lineTo(128 + Math.sin(a) * (105 - l), 128 - Math.cos(a) * (105 - l)); c.stroke();
        }
        c.fillStyle = '#17387a'; c.font = '800 26px Manrope'; c.textAlign = 'center'; c.textBaseline = 'middle';
        for (let i = 1; i <= 12; i++) { const a = i * Math.PI / 6; c.fillText(String(i), 128 + Math.sin(a) * 80, 130 - Math.cos(a) * 80); }
        for (let i = 0; i < 8; i++) { c.save(); c.translate(128, 128); c.rotate(i * Math.PI / 4 + 0.39); c.fillStyle = 'rgba(194,50,31,.6)'; c.beginPath(); c.ellipse(0, -48, 5, 11, 0, 0, 7); c.fill(); c.restore(); }
    });
    // ---- Kachelmuster als Wandbild (Gschel-Teller) für die Kachelwand: ein Teller mit Rose
    T.teller = bild('kk-teller', 256, 256, (c, w, h) => {
        c.fillStyle = '#f7f9fc'; c.beginPath(); c.arc(128, 128, 126, 0, 7); c.fill();
        c.strokeStyle = '#1b4592'; c.lineWidth = 6; c.beginPath(); c.arc(128, 128, 118, 0, 7); c.stroke();
        c.lineWidth = 2; c.beginPath(); c.arc(128, 128, 100, 0, 7); c.stroke();
        c.save(); c.translate(128, 128);
        for (let i = 0; i < 12; i++) { c.save(); c.rotate(i * Math.PI / 6); petal(c, 0, -104, 22, 6, 0, '#1b4592', '#7aa0d8'); c.restore(); }
        for (let i = 0; i < 5; i++) { c.save(); c.rotate(i * Math.PI * 2 / 5 + 0.3); petal(c, 0, 0, 86, 26, 0, '#1b4592', '#8fb0e0'); c.restore(); }
        for (let i = 0; i < 5; i++) { c.save(); c.rotate(i * Math.PI * 2 / 5 + 0.3 + Math.PI / 5); petal(c, 0, 0, 52, 17, 0, '#17428f', '#5b86cf'); c.restore(); }
        c.fillStyle = '#17428f'; c.beginPath(); c.arc(0, 0, 11, 0, 7); c.fill(); c.fillStyle = '#e8eefa'; c.beginPath(); c.arc(0, 0, 5, 0, 7); c.fill();
        c.restore();
    });
    // ---- Bild an der Wand: Birkenallee
    T.bild = bild('kk-bild', 256, 192, (c, w, h) => {
        const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#f4d98e'); g.addColorStop(0.6, '#f0b872'); g.addColorStop(1, '#8aa05a');
        c.fillStyle = g; c.fillRect(0, 0, w, h);
        c.fillStyle = '#6f8f4a'; c.fillRect(0, h * 0.7, w, h * 0.3);
        for (let i = 0; i < 6; i++) { const x = 30 + i * 40, th = 8 + i % 3 * 3; c.fillStyle = '#f4f0e4'; c.fillRect(x, 10, th, h * 0.75); c.fillStyle = '#333'; for (let j = 0; j < 6; j++) c.fillRect(x + 1, 30 + j * 20 + i * 3, th * 0.6, 3); }
        for (let i = 0; i < 40; i++) { c.fillStyle = ['rgba(240,200,70,.8)', 'rgba(220,150,50,.8)'][i % 2]; c.beginPath(); c.ellipse(zufall() * w, zufall() * h * 0.5, 14, 9, zufall(), 0, 7); c.fill(); }
    });

    // ---- Materialien
    const std = (o) => new THREE.MeshStandardMaterial(o);
    M.boden = std({ map: T.boden, roughness: 0.62 });
    M.fliese = std({ map: T.fliese, roughness: 0.2 });
    M.holz = std({ map: T.holz, roughness: 0.5 });
    M.putz = std({ map: T.putz, roughness: 0.95 });
    M.garten = new THREE.MeshBasicMaterial({ map: T.garten, color: new THREE.Color(1.15, 1.15, 1.1) });
    M.laeufer = std({ map: T.laeufer, roughness: 0.95 });
    M.karo = std({ map: T.karo, roughness: 0.95 });
    M.uhr = std({ map: T.uhr, roughness: 0.4 });
    M.teller = std({ map: T.teller, roughness: 0.3 });
    M.bild = std({ map: T.bild, roughness: 0.6 });
    M.licht = new THREE.MeshBasicMaterial({ color: new THREE.Color(7, 6.4, 5.2) });
    M.lichtGelb = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.2, 1.5, 0.7) });
    return { T, M, petal, zufall };
}
