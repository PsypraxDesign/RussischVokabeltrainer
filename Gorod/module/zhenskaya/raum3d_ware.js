// Damenmode im GUM in 3D – kleine gemalte Dinge: Uhr, Plakate, Bildschirm, Preisschilder, Hüte, Zeitschriften, Schachteln,
// Beratungspult, Personaltür, Tüte in der Hand. Alles aus Canvas-Bildern und einfachen Körpern (keine Bilddateien, kein Licht).
// Jede Funktion legt ihre Netze in k.fest (werden verschmolzen) und gibt { g, quader } zurück; Klickflächen meldet der Raum.

export function ware(k) {
    const { THREE, netz, stoff, bild } = k;
    const PI = Math.PI;
    const W = {};
    const holz = (f = 0x6b4528) => stoff(f, 0.55, 0);
    const messing = stoff(0xc9a24a, 0.32, 0.85);
    const quad = (w, h, d) => new THREE.BoxGeometry(w, h, d);
    const gruppe = (x, y, z, ry = 0, eltern = k.fest) => { const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; eltern.add(g); return g; };
    const box = (g, w, h, d, mat, x, y, z) => { const n = netz(quad(w, h, d), mat, x, y + h / 2, z, g); return n; };   // Fuß auf y
    const bq = (x1, y1, z1, x2, y2, z2) => k.quader(x1, y1, z1, x2, y2, z2);

    // ------------------------------------------------------------------ Wanduhr (Ziffernblatt gemalt, 10:10)
    W.uhr = ({ x, y, z, ry = 0, r = 0.3 }) => {
        const tex = bild('dm-uhr', 256, 256, (c) => {
            c.fillStyle = '#f6efdc'; c.beginPath(); c.arc(128, 128, 126, 0, 7); c.fill();
            c.strokeStyle = '#c9a24a'; c.lineWidth = 10; c.beginPath(); c.arc(128, 128, 120, 0, 7); c.stroke();
            c.strokeStyle = '#3a2a22'; c.lineWidth = 4;
            for (let i = 0; i < 12; i++) { const a = i * PI / 6; c.beginPath(); c.moveTo(128 + Math.sin(a) * 100, 128 - Math.cos(a) * 100); c.lineTo(128 + Math.sin(a) * 112, 128 - Math.cos(a) * 112); c.stroke(); }
            c.fillStyle = '#3a2a22'; c.font = '700 26px "PT Serif"'; c.textAlign = 'center'; c.textBaseline = 'middle';
            [['XII', 0], ['III', 3], ['VI', 6], ['IX', 9]].forEach(([t, h]) => c.fillText(t, 128 + Math.sin(h * PI / 6) * 78, 128 - Math.cos(h * PI / 6) * 78));
            c.lineCap = 'round';
            c.lineWidth = 9; c.beginPath(); c.moveTo(128, 128); c.lineTo(128 + Math.sin(-1.05) * 62, 128 - Math.cos(-1.05) * 62); c.stroke();
            c.lineWidth = 6; c.beginPath(); c.moveTo(128, 128); c.lineTo(128 + Math.sin(1.05) * 88, 128 - Math.cos(1.05) * 88); c.stroke();
            c.fillStyle = '#c9a24a'; c.beginPath(); c.arc(128, 128, 8, 0, 7); c.fill();
        });
        const g = gruppe(x, y, z, ry);
        const rand = netz(new THREE.CylinderGeometry(r + 0.03, r + 0.03, 0.05, 36), messing, 0, 0, 0, g); rand.rotation.x = PI / 2;
        const flaeche = netz(new THREE.CircleGeometry(r, 36), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.4 }), 0, 0, 0.027, g);
        flaeche.castShadow = false;
        return { g, quader: bq(x - r - 0.04, y - r - 0.04, z - 0.05, x + r + 0.04, y + r + 0.04, z + 0.08) };
    };

    // ------------------------------------------------------------------ Plakat (Modezeichnung) – Wand, Mitte (x, y)
    W.plakat = ({ x, y, z, ry = 0, w = 1.1, h = 1.5, farbe = '#e7a7b8', kleid = '#8a2a4c', text = 'ОСЕНЬ–ЗИМА', nr = 0 }) => {
        const tex = bild(`dm-plakat ${farbe} ${kleid} ${text} ${nr}`, 256, Math.round(256 * h / w), (c, cw, ch) => {
            c.fillStyle = farbe; c.fillRect(0, 0, cw, ch);
            const gr = c.createLinearGradient(0, 0, 0, ch); gr.addColorStop(0, 'rgba(255,255,255,.35)'); gr.addColorStop(1, 'rgba(0,0,0,.12)'); c.fillStyle = gr; c.fillRect(0, 0, cw, ch);
            // Figur: Kopf, Hals, Kleid mit Schwung
            c.fillStyle = '#f0d3bd'; c.beginPath(); c.ellipse(cw / 2, ch * 0.3, 15, 19, 0, 0, 7); c.fill();
            c.fillRect(cw / 2 - 5, ch * 0.33, 10, 18);
            c.fillStyle = '#3a2418'; c.beginPath(); c.ellipse(cw / 2, ch * 0.285, 18, 17, 0, PI, 0); c.fill(); c.fillRect(cw / 2 - 18, ch * 0.285, 7, 28);
            c.fillStyle = kleid; c.beginPath();
            c.moveTo(cw / 2 - 20, ch * 0.37); c.lineTo(cw / 2 + 20, ch * 0.37); c.lineTo(cw / 2 + 24, ch * 0.5);
            c.quadraticCurveTo(cw / 2 + 70, ch * 0.7, cw / 2 + 64, ch * 0.9); c.lineTo(cw / 2 - 64, ch * 0.9);
            c.quadraticCurveTo(cw / 2 - 70, ch * 0.7, cw / 2 - 24, ch * 0.5); c.closePath(); c.fill();
            c.fillStyle = 'rgba(255,255,255,.18)'; c.beginPath(); c.moveTo(cw / 2 - 4, ch * 0.5); c.quadraticCurveTo(cw / 2 + 20, ch * 0.7, cw / 2 + 30, ch * 0.9); c.lineTo(cw / 2 + 6, ch * 0.9); c.closePath(); c.fill();
            c.fillStyle = '#26262c'; c.fillRect(cw / 2 - 26, ch * 0.9, 20, 6); c.fillRect(cw / 2 + 6, ch * 0.9, 20, 6);
            c.fillStyle = '#fff'; c.textAlign = 'center'; c.font = '800 22px "PT Serif"'; c.fillText(text, cw / 2, 34);
            c.font = '700 13px Manrope'; c.fillText('ГУМ · ЖЕНСКАЯ ОДЕЖДА', cw / 2, ch - 14);
        });
        const g = gruppe(x, y, z, ry);
        netz(quad(w + 0.07, h + 0.07, 0.03), messing, 0, 0, 0, g);
        const p = netz(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.6 }), 0, 0, 0.017, g); p.castShadow = false;
        return { g, quader: bq(x - w / 2 - 0.05, y - h / 2 - 0.05, z - 0.04, x + w / 2 + 0.05, y + h / 2 + 0.05, z + 0.08) };
    };

    // ------------------------------------------------------------------ Bildschirm an der Wand: Modenschau (gemalt, leuchtet)
    W.bildschirm = ({ x, y, z, ry = 0, w = 1.5, h = 0.85 }) => {
        const tex = bild('dm-modenschau', 512, 290, (c, cw, ch) => {
            const gr = c.createLinearGradient(0, 0, cw, ch); gr.addColorStop(0, '#3a1a3c'); gr.addColorStop(1, '#6b2a4c'); c.fillStyle = gr; c.fillRect(0, 0, cw, ch);
            c.fillStyle = 'rgba(255,255,255,.12)'; c.beginPath(); c.moveTo(cw * 0.2, ch); c.lineTo(cw * 0.42, ch * 0.45); c.lineTo(cw * 0.58, ch * 0.45); c.lineTo(cw * 0.8, ch); c.fill();   // Laufsteg
            [[0.28, '#c8302a', 0.9], [0.5, '#2b5fa8', 1.1], [0.72, '#f4f1ea', 0.9]].forEach(([fx, f, s]) => {
                const px = cw * fx, py = ch * 0.4, k2 = s;
                c.fillStyle = '#f0d3bd'; c.beginPath(); c.arc(px, py, 9 * k2, 0, 7); c.fill();
                c.fillStyle = f; c.beginPath(); c.moveTo(px - 11 * k2, py + 12 * k2); c.lineTo(px + 11 * k2, py + 12 * k2); c.lineTo(px + 30 * k2, py + 100 * k2); c.lineTo(px - 30 * k2, py + 100 * k2); c.fill();
                c.fillStyle = '#26262c'; c.fillRect(px - 14 * k2, py + 100 * k2, 10 * k2, 40 * k2); c.fillRect(px + 4 * k2, py + 100 * k2, 10 * k2, 40 * k2);
            });
            c.fillStyle = '#fff'; c.font = '800 34px Manrope'; c.textAlign = 'left'; c.fillText('FASHION SHOW', 24, 48);
            c.fillStyle = '#ffd24a'; c.font = '700 20px Manrope'; c.fillText('ГУМ · Осень 2026', 24, 76);
        });
        const g = gruppe(x, y, z, ry);
        netz(quad(w + 0.1, h + 0.1, 0.07), stoff(0x151517, 0.35, 0.2), 0, 0, 0, g);
        const s = netz(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, color: new THREE.Color(1.15, 1.15, 1.15) }), 0, 0, 0.038, g); s.castShadow = false;
        return { g, quader: bq(x - w / 2 - 0.06, y - h / 2 - 0.06, z - 0.05, x + w / 2 + 0.06, y + h / 2 + 0.06, z + 0.1) };
    };

    // ------------------------------------------------------------------ Preisschild auf kleinem Ständer (Karte mit Preis)
    W.preisschild = ({ x, y, z, ry = 0, preis = '2 400 ₽', name = 'ГУМ' }) => {
        const tex = bild(`dm-preis ${preis} ${name}`, 128, 90, (c, w, h) => {
            c.fillStyle = '#f6efdc'; c.fillRect(0, 0, w, h); c.strokeStyle = '#c9a24a'; c.lineWidth = 4; c.strokeRect(3, 3, w - 6, h - 6);
            c.fillStyle = '#8a2a4c'; c.textAlign = 'center'; c.font = '700 15px "PT Serif"'; c.fillText(name, w / 2, 26);
            c.fillStyle = '#26262c'; c.font = '800 28px Manrope'; c.fillText(preis, w / 2, 66);
        });
        const g = gruppe(x, y, z, ry);
        box(g, 0.012, 0.07, 0.012, messing, 0, 0, 0);
        const k1 = netz(quad(0.2, 0.14, 0.012), [messing, messing, messing, messing, new THREE.MeshStandardMaterial({ map: tex, roughness: 0.5 }), messing], 0, 0.14, 0.0, g);
        k1.rotation.x = -0.2; k1.castShadow = false;
        return { g, quader: bq(x - 0.12, y, z - 0.07, x + 0.12, y + 0.24, z + 0.07) };
    };

    // ------------------------------------------------------------------ Hut (Krempe + Kopfteil + Band)
    W.hut = ({ x, y, z, ry = 0, farbe = 0xcdb48c, band = 0x8a2a4c, schief = 0 }) => {
        const g = gruppe(x, y, z, ry);
        const krempe = netz(new THREE.CylinderGeometry(0.22, 0.22, 0.012, 28), stoff(farbe, 0.9), 0, 0.006, 0, g);
        const kopf = netz(new THREE.CylinderGeometry(0.1, 0.12, 0.12, 22), stoff(farbe, 0.9), 0, 0.072, 0, g);
        const deckel = netz(new THREE.CylinderGeometry(0.1, 0.1, 0.008, 22), stoff(farbe, 0.9), 0, 0.134, 0, g);
        const bd = netz(new THREE.CylinderGeometry(0.1235, 0.123, 0.03, 22, 1, true), stoff(band, 0.7), 0, 0.045, 0, g);
        g.rotation.x = schief;
        return { g, quader: bq(x - 0.23, y, z - 0.23, x + 0.23, y + 0.15, z + 0.23) };
    };

    // ------------------------------------------------------------------ Zeitschriften (flacher Stapel, gemalte Titel)
    W.zeitschriften = ({ x, y, z, ry = 0 }) => {
        const g = gruppe(x, y, z, ry);
        const titel = [['MODA', '#c8302a'], ['ELLE', '#2b5fa8'], ['ГУМ', '#8a2a4c']];
        titel.forEach(([t, f], i) => {
            const tex = bild(`dm-heft ${t} ${f}`, 96, 128, (c, w, h) => {
                c.fillStyle = f; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(255,255,255,.2)'; c.beginPath(); c.ellipse(w / 2, h * 0.62, 26, 40, 0, 0, 7); c.fill();
                c.fillStyle = '#fff'; c.textAlign = 'center'; c.font = '800 24px "PT Serif"'; c.fillText(t, w / 2, 28);
                c.fillStyle = '#f0d3bd'; c.beginPath(); c.arc(w / 2, h * 0.5, 14, 0, 7); c.fill();
            });
            const m = netz(quad(0.21, 0.012, 0.28), [stoff(0xf2ead6, 0.7), stoff(0xf2ead6, 0.7), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.5 }), stoff(0xf2ead6, 0.7), stoff(0xf2ead6, 0.7), stoff(0xf2ead6, 0.7)], i * 0.03 - 0.03, 0.006 + i * 0.012, i * 0.01, g);
            m.rotation.y = (i - 1) * 0.25; m.castShadow = false;
        });
        return { g, quader: bq(x - 0.2, y, z - 0.2, x + 0.2, y + 0.05, z + 0.2) };
    };

    // ------------------------------------------------------------------ Schuhschachtel (Deckel, Aufschrift) – Stapel
    W.schachteln = ({ x, y = 0, z, ry = 0, n = 3 }) => {
        const g = gruppe(x, y, z, ry);
        const tex = bild('dm-schachtel', 128, 64, (c, w, h) => {
            c.fillStyle = '#f2ead6'; c.fillRect(0, 0, w, h); c.fillStyle = '#8a2a4c'; c.fillRect(0, 0, w, 14); c.fillRect(0, h - 14, w, 14);
            c.fillStyle = '#8a2a4c'; c.textAlign = 'center'; c.font = '700 22px "PT Serif"'; c.fillText('ГУМ', w / 2, 41);
        });
        const seite = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.6 }), rest = stoff(0xe9dfc8, 0.7);
        for (let i = 0; i < n; i++) {
            const b = netz(quad(0.34, 0.12, 0.2), [seite, seite, rest, rest, seite, seite], 0.01 * (i % 2), 0.06 + i * 0.12, 0, g);
            b.rotation.y = (i - 1) * 0.12;
            const d2 = netz(quad(0.355, 0.03, 0.215), stoff(0x8a2a4c, 0.6), 0.01 * (i % 2), 0.135 + i * 0.12, 0, g); d2.rotation.y = (i - 1) * 0.12;
        }
        return { g, quader: bq(x - 0.24, y, z - 0.2, x + 0.24, y + 0.12 * n + 0.03, z + 0.2) };
    };

    // ------------------------------------------------------------------ Beratungspult mit Schild (der Konsultant steht dahinter)
    W.pult = ({ x, z, ry = 0 }) => {
        const g = gruppe(x, 0, z, ry);
        box(g, 1.1, 0.95, 0.5, holz(0x4a2e1c), 0, 0, 0);
        box(g, 1.2, 0.04, 0.58, stoff(0xefe9df, 0.3, 0.02), 0, 0.95, 0.0);
        box(g, 1.12, 0.012, 0.52, messing, 0, 0.1, 0);
        const tex = bild('dm-pultschild', 256, 64, (c, w, h) => {
            c.fillStyle = '#8a2a4c'; c.fillRect(0, 0, w, h); c.strokeStyle = '#d3b062'; c.lineWidth = 3; c.strokeRect(4, 4, w - 8, h - 8);
            c.fillStyle = '#f3e9cf'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = '800 28px Manrope'; c.fillText('КОНСУЛЬТАНТ', w / 2, h / 2 + 2);
        });
        const s = netz(quad(0.62, 0.16, 0.02), [messing, messing, messing, messing, new THREE.MeshStandardMaterial({ map: tex, roughness: 0.5 }), messing], 0, 1.17, 0.18, g);
        s.rotation.x = -0.35; s.castShadow = false;
        box(g, 0.02, 0.2, 0.02, messing, -0.22, 0.99, 0.18); box(g, 0.02, 0.2, 0.02, messing, 0.22, 0.99, 0.18);
        const welt = (dx, dz) => new THREE.Vector3(dx, 0, dz).applyAxisAngle(new THREE.Vector3(0, 1, 0), ry);
        const a = welt(-0.62, -0.32), b = welt(0.62, 0.34);
        return { g, quader: bq(Math.min(x + a.x, x + b.x), 0, Math.min(z + a.z, z + b.z), Math.max(x + a.x, x + b.x), 1.3, Math.max(z + a.z, z + b.z)) };
    };

    // ------------------------------------------------------------------ Personaltür (Holz, Messinggriff, Schild)
    W.tuer = ({ x, z, ry = 0, w = 1.1, h = 2.25 }) => {
        const g = gruppe(x, 0, z, ry);
        box(g, w, h, 0.05, holz(0x7a4e2d), 0, 0, 0);
        [[-0.25, 1.65, 0.34, 0.56], [0.25, 1.65, 0.34, 0.56], [-0.25, 0.7, 0.34, 0.7], [0.25, 0.7, 0.34, 0.7]].forEach(([dx, y0, bw, bh]) => {
            const f = box(g, bw, bh, 0.012, holz(0x6a4226), dx, y0 - bh / 2 + 0.18 * 0, 0.03); f.position.y = y0 - 0.3 + bh / 2 - 0.0;
        });
        box(g, 0.03, 0.03, 0.06, messing, w / 2 - 0.12, 1.0, 0.05);
        const s = new THREE.Mesh(quad(0.34, 0.1, 0.01), [messing, messing, messing, messing, new THREE.MeshStandardMaterial({ map: bild('dm-personal', 128, 40, (c, ww, hh) => { c.fillStyle = '#26262c'; c.fillRect(0, 0, ww, hh); c.fillStyle = '#f3e9cf'; c.font = '700 20px Manrope'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('ПЕРСОНАЛ', ww / 2, hh / 2 + 1); }), roughness: 0.5 }), messing]);
        s.position.set(0, 1.7, 0.035); s.castShadow = false; g.add(s);
        const welt = (dx, dz) => new THREE.Vector3(dx, 0, dz).applyAxisAngle(new THREE.Vector3(0, 1, 0), ry);
        const a = welt(-w / 2, -0.04), b = welt(w / 2, 0.1);
        return { g, quader: bq(Math.min(x + a.x, x + b.x), 0, Math.min(z + a.z, z + b.z), Math.max(x + a.x, x + b.x), h, Math.max(z + a.z, z + b.z)) };
    };

    // ------------------------------------------------------------------ Papiertüte „ГУМ“ in der Hand (an der Kamera) mit Henkeln
    W.tuete = () => {
        const tex = bild('dm-handtuete', 128, 160, (c, w, h) => {
            c.fillStyle = '#f2ead6'; c.fillRect(0, 0, w, h); c.fillStyle = '#8a2a4c'; c.fillRect(0, h - 26, w, 26);
            c.strokeStyle = '#c9a24a'; c.lineWidth = 3; c.strokeRect(14, 22, w - 28, h - 66);
            c.fillStyle = '#8a2a4c'; c.font = '800 34px "PT Serif"'; c.textAlign = 'center'; c.fillText('ГУМ', w / 2, 88);
        });
        const m = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.6 }), r = stoff(0xe9dfc8, 0.7);
        const g = new THREE.Group();
        const b = new THREE.Mesh(quad(0.32, 0.4, 0.17), [m, m, r, r, m, m]); b.position.y = 0.2; g.add(b);
        const h1 = new THREE.Mesh(new THREE.TorusGeometry(0.085, 0.006, 6, 18, PI), stoff(0x8a2a4c, 0.6)); h1.position.set(0, 0.4, 0); g.add(h1);
        g.traverse(o => { o.castShadow = false; o.layers.set(1); });
        return g;
    };

    return W;
}
