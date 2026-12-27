// Zug von innen in 3D – die drei Klassen: Wagen 9 (сидя́чий ваго́н), Wagen 8 (плацка́рт) und Wagen 5 (СВ)
// samt den Übergängen 9|8 und 8|7. Die Hauptdatei (raum3d.js: Wagen 7 und 6) ruft klassen(k, h) mit h = { M, THREE } auf,
// NACH ihren eigenen k.hotspot-Aufrufen (sonst trägt meine Fläche den Tipp-Pfeil des Wortes).
// Blick von oben: Zug entlang x, Osten = +x, Norden = −z; Innenraum z 0 … 3,4, Höhe 2,6, Boden y = 0.
// Wände, Möbel und Kleinkram sind Blender-Modelle (werkzeuge/zug_blender/wagen9.py, wagen8.py, wagen5.py) – hier stehen nur ihre Klickflächen und Sperren; Bewegliches (Menschen, Landschaft, Marke) hängt an
// je einer Gruppe pro Wagen, die die Hauptdatei ausblenden kann.
// Regel: Klickflächen kleiner Dinge ragen vor die der großen (sonst schluckt der größere Quader den Tipp).

import { H, UEBERGANG, W9, W8, W5 } from './raum3d_masse.js';

export function klassen(k, h) {
    const { THREE, netz, stoff, quader, bild } = k;
    const { mensch } = h.M;
    const PI = Math.PI, U = UEBERGANG;
    const ZIEL = (id, box, von) => { if (k.ziel) k.ziel(id, box, von); };
    const zufall = (s) => () => (s = (s * 16807) % 2147483647) / 2147483647;

    // ------------------------------------------------------------------ Bausteine
    const Q = (x1, y1, z1, x2, y2, z2) => quader(x1, y1, z1, x2, y2, z2);
    const Z = (id, x1, y1, z1, x2, y2, z2, opt) => k.zone(id, Q(x1, y1, z1, x2, y2, z2), opt);
    const HS = (id, x1, y1, z1, x2, y2, z2, von, auch) => k.hotspot(id, Q(x1, y1, z1, x2, y2, z2), von, auch);
    const blocke = (x1, z1, x2, z2) => k.hindernis(x1, z1, x2, z2);
    // Rechteck eines Plans aus einem Atlas (Spalte/Zeile von cols × rows Zellen)
    function atlasFlaeche(w, hh, col, row, cols, rows) {
        const g = new THREE.PlaneGeometry(w, hh), uv = g.attributes.uv;
        for (let i = 0; i < uv.count; i++) uv.setXY(i, (col + uv.getX(i)) / cols, 1 - (row + 1 - uv.getY(i)) / rows);
        return g;
    }
    // AABB eines Kastens, der an einer Figur hängt: d1 … d2 entlang der Blickrichtung, ±bt quer
    function figurBox(x, z, ry, d1, d2, bt, y1, y2) {
        const fx = Math.sin(ry), fz = Math.cos(ry), sx = fz, sz = -fx;
        const P = [[d1, -bt], [d1, bt], [d2, -bt], [d2, bt]].map(([d, t]) => [x + fx * d + sx * t, z + fz * d + sz * t]);
        const xs = P.map(p => p[0]), zs = P.map(p => p[1]);
        return Q(Math.min(...xs), y1, Math.min(...zs), Math.max(...xs), y2, Math.max(...zs));
    }

    // ------------------------------------------------------------------ Materialien (je Sorte nur einmal; Bildrate!)
    const stdMap = (map, rau = 0.85, f = 0.2) => new THREE.MeshStandardMaterial({ map, roughness: rau, emissive: new THREE.Color(f, f, f), emissiveMap: map });   // leicht selbstleuchtend

    // ------------------------------------------------------------------ gemalte Bilder
    const ZEIT = 12, LH = 6, LY = -1, X0 = -40;                                // Landschaft: 12 m Wiederholung, von y −1 bis 5
    const SCHILD_IDS = ['w9', 'w8', 'w5', 'zu', 'dienst', 'wc', 'tambur', 'vyhod', 'mesta'];
    const SCHILD_TEXT = {
        w9: ['СИДЯЧИЙ ВАГОН · ВАГОН 9', '#1f4e47', '#f4e7b0'], w8: ['ПЛАЦКАРТ · ВАГОН 8', '#1f4e47', '#f4e7b0'],
        w5: ['СВ · ВАГОН 5', '#3a1620', '#e9c46a'], zu: ['ПЕРЕХОД ЗАКРЫТ', '#8a2a22', '#ffffff'],
        dienst: ['СЛУЖЕБНЫЙ ВХОД', '#2a2d31', '#f2c14e'], wc: ['ТУАЛЕТ', '#2b5fa8', '#ffffff'],
        tambur: ['ТАМБУР', '#2a2d31', '#ffffff'], vyhod: ['ВЫХОД', '#2f6b4f', '#ffffff'], mesta: ['МЕСТА 1–12', '#2b5fa8', '#ffffff'],
    };
    const schilderBild = bild('pz-schilder', 1024, 1024, (c, w, hh) => {
        c.fillStyle = '#222'; c.fillRect(0, 0, w, hh);
        SCHILD_IDS.forEach((id, i) => {
            const [text, bg, fg] = SCHILD_TEXT[id], x = (i % 2) * 512, y = Math.floor(i / 2) * 128;
            c.fillStyle = bg; c.fillRect(x, y, 512, 128);
            c.strokeStyle = fg; c.lineWidth = 4; c.strokeRect(x + 6, y + 6, 500, 116);
            c.fillStyle = fg; c.textAlign = 'center'; c.textBaseline = 'middle';
            let p = 62;
            do { c.font = `800 ${p}px Manrope`; p -= 2; } while (c.measureText(text).width > 470 && p > 14);
            c.fillText(text, x + 256, y + 66);
        });
    });
    const nummernBild = bild('pz-nummern', 1024, 512, (c) => {
        for (let n = 1; n <= 64; n++) {
            const x = ((n - 1) % 8) * 128, y = Math.floor((n - 1) / 8) * 64;
            c.fillStyle = '#f7f3e6'; c.fillRect(x, y, 128, 64);
            c.strokeStyle = '#1d2a3a'; c.lineWidth = 4; c.strokeRect(x + 3, y + 3, 122, 58);
            c.fillStyle = '#1d2a3a'; c.font = '800 44px Manrope'; c.textAlign = 'center'; c.textBaseline = 'middle';
            c.fillText(String(n), x + 64, y + 34);
        }
    });
    // Landschaft vor dem Fenster: Himmel, Hügel, Fichten, Birken, Feld, Telegrafenmasten (nahtlos in x)
    const landBild = bild('pz-landschaft', 2048, 768, (c, w, hh) => {
        const r = zufall(11), py = (y) => (LY + LH - y) * (hh / LH);
        const wrap = (x, breite, fn) => { fn(x); if (x < breite) fn(x + w); if (x > w - breite) fn(x - w); };
        const himmel = c.createLinearGradient(0, 0, 0, py(1.0));
        himmel.addColorStop(0, '#5f9fd6'); himmel.addColorStop(0.55, '#a9cfe8'); himmel.addColorStop(1, '#e3eef0');
        c.fillStyle = himmel; c.fillRect(0, 0, w, hh);
        c.fillStyle = 'rgba(255,255,255,.72)';
        for (let i = 0; i < 9; i++) {
            const x = r() * w, y = py(2.7 + r() * 1.8), n = 3 + Math.floor(r() * 3), teile = [];
            for (let j = 0; j < n; j++) teile.push([j * 55 - n * 25, r() * 10 - 5, 70 + r() * 50, 16 + r() * 12]);
            wrap(x, 300, (xx) => teile.forEach(([dx, dy, rx, ry]) => { c.beginPath(); c.ellipse(xx + dx, y + dy, rx, ry, 0, 0, 7); c.fill(); }));
        }
        const huegel = (basis, amp, farbe, ph) => {                       // periodisch: ganze Schwingungen auf die Breite
            c.fillStyle = farbe; c.beginPath(); c.moveTo(0, py(0.8));
            for (let x = 0; x <= w; x += 16) c.lineTo(x, py(basis + amp * Math.sin(x / w * 2 * PI * 3 + ph) + amp * 0.5 * Math.sin(x / w * 2 * PI * 7 + ph * 2)));
            c.lineTo(w, py(0.8)); c.closePath(); c.fill();
        };
        huegel(1.45, 0.14, '#a3b9b4', 0.5);
        huegel(1.25, 0.1, '#7f9b8d', 2.1);
        const fichte = (x, basis, hoehe, breite, farbe) => {
            c.fillStyle = farbe;
            for (let i = 0; i < 3; i++) {
                const y1 = basis - hoehe * i * 0.3, y2 = y1 - hoehe * 0.52, bw = breite * (1 - i * 0.2);
                c.beginPath(); c.moveTo(x - bw / 2, y1); c.lineTo(x, y2); c.lineTo(x + bw / 2, y1); c.closePath(); c.fill();
            }
            c.fillRect(x - 2, basis, 4, 10);
        };
        for (let i = 0; i < 70; i++) { const x = r() * w, b = py(0.95 + r() * 0.15), hh2 = 70 + r() * 80, f = ['#355f40', '#2c5238', '#3f6e49'][i % 3]; wrap(x, 60, (xx) => fichte(xx, b, hh2, 40 + r() * 0, f)); }
        for (let i = 0; i < 30; i++) {
            const x = r() * w, b = py(0.85 + r() * 0.1), hoch = 150 + r() * 100, kr = 40 + r() * 20, g2 = ['#7fb04a', '#6a9a3e', '#8dbc55'][i % 3];
            wrap(x, 80, (xx) => {
                c.fillStyle = '#efece4'; c.fillRect(xx - 4, b - hoch, 8, hoch + 6);
                c.fillStyle = '#3a3a34'; for (let j = 0; j < 4; j++) c.fillRect(xx - 4, b - hoch * (0.2 + 0.2 * j), 8, 3);
                c.fillStyle = g2; c.beginPath(); c.ellipse(xx, b - hoch - 10, kr, kr * 0.85, 0, 0, 7); c.fill();
                c.beginPath(); c.ellipse(xx - 22, b - hoch + 20, kr * 0.6, kr * 0.5, 0, 0, 7); c.fill();
            });
        }
        const feld = c.createLinearGradient(0, py(0.95), 0, hh);
        feld.addColorStop(0, '#9bb552'); feld.addColorStop(0.5, '#c9b95f'); feld.addColorStop(1, '#8c7a3a');
        c.fillStyle = feld; c.fillRect(0, py(0.95), w, hh);
        c.strokeStyle = 'rgba(70,60,20,.28)'; c.lineWidth = 2;
        for (let i = 0; i < 14; i++) { const y = py(0.9 - i * 0.065); c.beginPath(); c.moveTo(0, y); c.lineTo(w, y + (i % 2 ? 4 : -4)); c.stroke(); }
        c.fillStyle = '#4a3a2a';
        for (let i = 0; i < 4; i++) {
            const x = 256 + i * 512;
            c.fillRect(x - 4, py(2.8), 8, hh - py(2.8));
            c.fillRect(x - 32, py(2.7), 64, 7);
        }
        c.strokeStyle = '#222'; c.lineWidth = 1.6;
        for (let i = -1; i < 4; i++) {
            [-26, 26].forEach(d => { const x0 = 256 + i * 512 + d; c.beginPath(); c.moveTo(x0, py(2.68)); c.quadraticCurveTo(x0 + 256, py(2.68) + 70, x0 + 512, py(2.68)); c.stroke(); });
        }
        c.fillStyle = '#3d5e2a';
        for (let i = 0; i < 26; i++) { const x = r() * w, y = py(0.35 + r() * 0.2), rr = 28 + r() * 30; wrap(x, 70, (xx) => { c.beginPath(); c.ellipse(xx, y, rr * 1.4, rr * 0.7, 0, 0, 7); c.fill(); }); }
    }, { kacheln: [1, 1] });

    landBild.userData.horizont = (LY + LH - 1.0) / LH;          // Anteil von oben: dort beginnt der Boden (für den Winter)
    const schildM = stdMap(schilderBild, 0.6, 0.55), nummerM = stdMap(nummernBild, 0.6, 0.5);
    const landMat = new THREE.MeshBasicMaterial({ map: landBild, color: new THREE.Color(1.1, 1.1, 1.1) });

    // ------------------------------------------------------------------ gemeinsame Teile
    const leute = [], gruppen = [], platzPunkt = {};
    function neueGruppe(w) {
        const g = new THREE.Group();
        k.szene.add(g);
        gruppen.push({ x1: w.x1, x2: w.x2, g });
        return g;
    }
    // Schild aus dem Atlas, flach an der Wand: (x, y, z) = Punkt auf der Wandfläche, (nx, nz) = Normale in den Raum, w = Breite (Seitenverhältnis 4:1)
    // art: 'hs-…' → Klickfläche eines Wortes (mit Standplatz von), sonst Drumherum «табли́чка»
    function schild(id, x, y, z, nx, nz, w, art, von) {
        const i = SCHILD_IDS.indexOf(id), hh = w / 4;
        const m = netz(atlasFlaeche(w, hh, i % 2, Math.floor(i / 2), 2, 8), schildM, x + nx * 0.012, y, z + nz * 0.012);
        m.rotation.y = Math.atan2(nx, nz); m.castShadow = false;
        const cx = x + nx * 0.015, cz = z + nz * 0.015, hx = nx ? 0.015 : w / 2, hz = nx ? w / 2 : 0.015;
        if (art) HS(art, cx - hx, y - hh / 2, cz - hz, cx + hx, y + hh / 2, cz + hz, von); else Z('tablichka', cx - hx, y - hh / 2, cz - hz, cx + hx, y + hh / 2, cz + hz);
    }
    // Platznummer (Zelle n des Zahlenatlas, 2:1) – Drumherum «но́мер»
    function nomer(n, x, y, z, nx, nz, w = 0.2) {
        const hh = w / 2, i = n - 1;
        const m = netz(atlasFlaeche(w, hh, i % 8, Math.floor(i / 8), 8, 8), nummerM, x + nx * 0.008, y, z + nz * 0.008);
        m.rotation.y = Math.atan2(nx, nz); m.castShadow = false;
        const cx = x + nx * 0.01, cz = z + nz * 0.01, hx = nx ? 0.01 : w / 2, hz = nx ? w / 2 : 0.01;
        Z('nomer', cx - hx, y - hh / 2, cz - hz, cx + hx, y + hh / 2, cz + hz);
    }
    const lampe = (x, z, l = 0.8, b = 0.16) => Z('lampa', x - l / 2, H - 0.06, z - b / 2, x + l / 2, H, z + b / 2);

    // Seitenwand mit Fensterlöchern (ohne Scheibe), Rahmen, Fensterbrett, Gardinen
    function seitenwand(nord, w, fenster, c) {
        const z1 = nord ? -0.1 : 3.4, z2 = nord ? 0 : 3.5;
        const inn = (d) => nord ? [0, d] : [3.4 - d, 3.4];
        const xa = w.x1 - 0.1, xb = w.x2 + 0.1, wy1 = c.wy1, wy2 = c.wy2;
        const f = fenster.slice().sort((a, b) => a.x - b.x);
        Z('stena', xa, 0, z1, xb, wy1, z2);
        Z('stena', xa, wy2, z1, xb, H, z2);
        let x0 = xa;
        f.forEach(({ x, b }) => {
            if (x - b / 2 - x0 > 0.001) Z('stena', x0, wy1, z1, x - b / 2, wy2, z2);
            x0 = x + b / 2;
        });
        if (xb - x0 > 0.001) Z('stena', x0, wy1, z1, xb, wy2, z2);
        const [sa, sb] = inn(0.07), [ja, jb] = inn(0.03), vz = nord ? [0.04, 0.09] : [3.31, 3.36];
        f.forEach(({ x, b }) => {
            const l = x - b / 2, r = x + b / 2;
            Z('okno', l - 0.03, wy1 - 0.03, sa, r + 0.03, wy1 + 0.01, sb);           // Fensterbrett
            Z('okno', l - 0.03, wy1 + 0.01, ja, l, wy2 + 0.03, jb);
            Z('okno', r, wy1 + 0.01, ja, r + 0.03, wy2 + 0.03, jb);
            Z('okno', l, wy2, ja, r, wy2 + 0.03, jb);
            [[l - 0.12, l + 0.12], [r - 0.12, r + 0.12]].forEach(([a, bb]) => Z('zanaveska', a, wy1 + 0.06, vz[0], bb, wy2 + 0.12, vz[1]));
        });
    }
    // Landschaft hinter dem Fenster (gemalt, 1,5 m hinter der Wand); wandert über die Textur
    function landschaft(w, g) {
        const xa = w.x1 - 9, xb = w.x2 + 9;                              // weit über den Wagen hinaus: schräge Blicke durchs Fenster gehen nicht ins Leere
        [[-1.55, false], [4.95, true]].forEach(([z, sued]) => {
            const geo = new THREE.PlaneGeometry(xb - xa, LH);
            if (sued) geo.rotateY(PI);
            geo.translate((xa + xb) / 2, LY + LH / 2, z);
            const p = geo.attributes.position, uv = geo.attributes.uv;
            for (let i = 0; i < uv.count; i++) uv.setXY(i, (p.getX(i) - X0) / ZEIT, (p.getY(i) - LY) / LH);
            const m = new THREE.Mesh(geo, landMat);
            m.userData.einzeln = true; m.castShadow = false; m.receiveShadow = false;
            g.add(m);
            Z('les', xa, LY, z - 0.05, xb, 1.8, z + 0.05);
            Z('nebo', xa, 1.8, z - 0.05, xb, LY + LH + 2, z + 0.05);
        });
    }
    // Stirnwand mit (offen) oder ohne Durchgang; die Innenfläche liegt bei xs
    function stirn(xs, ost, offen, c) {
        const xa = ost ? xs : xs - 0.1, xb = ost ? xs + 0.1 : xs;
        if (offen) {
            Z('stena', xa, 0, -0.1, xb, H, U.z1); Z('stena', xa, 0, U.z2, xb, H, 3.5);
            Z('stena', xa, U.h, U.z1, xb, H, U.z2);
            blocke(xa, -0.1, xb, U.z1); blocke(xa, U.z2, xb, 3.5);
        } else Z('stena', xa, 0, -0.1, xb, H, 3.5);
    }
    // Übergang (Faltenbalg) zwischen zwei Wagen, xs = Ostende des westlichen Wagens; die Stirnwände stehen bei xs … xs+0,1 und xs+0,9 … xs+1
    function uebergang(xs) {
        const a = xs + 0.1, b = xs + 0.9;
        Z('perekhod', a, 0, U.z1 - 0.1, b, 2.2, U.z1);
        Z('perekhod', a, 0, U.z2, b, 2.2, U.z2 + 0.1);
        Z('perekhod', a, U.h, U.z1, b, 2.2, U.z2);
        blocke(xs, -0.1, xs + 1, U.z1); blocke(xs, U.z2, xs + 1, 3.5);
        k.wegpunkt(xs + 0.5, 1.7);
    }
    // Außentür in der Seitenwand (geschlossen, mit Griff und Schild)
    function aussentuer(xc, nord, c) {
        const inn = (a, b) => nord ? [a, b] : [3.4 - b, 3.4 - a];
        const [za, zb] = inn(0, 0.05), [ha, hb] = inn(0.05, 0.09), [pa, pb] = inn(0, 0.06);
        Z('dver', xc - 0.45, 0, za, xc + 0.45, 2.05, zb);
        Z('dver', xc + 0.27, 0.95, ha, xc + 0.37, 1.02, hb);
        Z('poruchen', xc + 0.55, 0.3, pa, xc + 0.58, 1.5, pb);
        schild('vyhod', xc, 2.3, nord ? 0 : 3.4, 0, nord ? 1 : -1, 0.6);
    }
    const feuerloescher = (x, z, y, ry) => {                 // an der Wand: stehender Zylinder samt Halter
        Z('ognetushitel', x - 0.08, y, z - 0.08, x + 0.08, y + 0.52, z + 0.08);
    };
    const eimer = (x, z) => {
        Z('musor', x - 0.18, 0, z - 0.18, x + 0.18, 0.5, z + 0.18);
        blocke(x - 0.18, z - 0.18, x + 0.18, z + 0.18);
    };
    // Tasche / Rucksack / Koffer als Kasten mit Griff; id = Drumherum oder Wort
    function gepaeck(x, y, z, bx, bh, bz, id, wort) {
        if (!wort) Z(id, x - bx / 2, y, z - bz / 2, x + bx / 2, y + bh, z + bz / 2);
        if (wort) HS(wort, x - bx / 2, y, z - bz / 2, x + bx / 2, y + bh + 0.025, z + bz / 2);
        else Z(id, x - 0.06, y + bh, z - 0.015, x + 0.06, y + bh + 0.025, z + 0.015);
    }
    // Reisender: Figur + Klickkästen (Körper, Beine); art = 'passazhir' | 'passazhirka'
    function reisender(g, o, y0, art) {
        const p = mensch(o);
        g.add(p.g);
        leute.push(p);
        const b1 = figurBox(o.x, o.z, o.ry, -0.2, 0.27, 0.27, y0, y0 + 1.3), b2 = figurBox(o.x, o.z, o.ry, 0.27, 0.54, 0.22, 0, y0 + 0.17);
        k.zone(art, b1); k.zone(art, b2);
        return p;
    }

    // ================================================================== Wagenhülle
    function huelle(w, g, c) {
        Z('potolok', w.x1 - 0.1, H, -0.1, w.x2 + 0.1, H + 0.1, 3.5);
        seitenwand(true, w, c.fN, c); seitenwand(false, w, c.fS, c);
        landschaft(w, g);
        (c.lampen || []).forEach(([x, z, l, b]) => lampe(x, z, l, b));
        stirn(w.x1, false, c.westOffen, c); stirn(w.x2, true, c.ostOffen, c);
    }

    // ================================================================== Wagen 9 – сидя́чий ваго́н
    function wagen9() {
        const w = W9, g = neueGruppe(w);
        huelle(w, g, {
            wy1: 0.85, wy2: 1.85, westOffen: false, ostOffen: true,
            fN: [-29.1, -30.8, -32.5].map(x => ({ x, b: 1.3 })).concat([{ x: -34.0, b: 0.9 }]), fS: [-29.1, -30.8, -32.5].map(x => ({ x, b: 1.3 })).concat([{ x: -34.0, b: 0.9 }]),
            lampen: [[-29.0, 1.7, 0.9], [-30.7, 1.7, 0.9], [-32.4, 1.7, 0.9], [-34.1, 1.7, 0.9], [-27.6, 1.7, 0.5], [-35.4, 1.7, 0.5]],
        });
        // Läufer im Mittelgang
        // Trennwände zu den Vorräumen (mit Durchgang z 1,1 … 2,3)
        [-34.8, -28.2].forEach((x, i) => {
            Z('stena', x - 0.03, 0, 0, x + 0.03, H, 1.1); Z('stena', x - 0.03, 0, 2.3, x + 0.03, H, 3.4);
            Z('stena', x - 0.03, 2.1, 1.1, x + 0.03, H, 2.3);
            blocke(x - 0.03, 0, x + 0.03, 1.1); blocke(x - 0.03, 2.3, x + 0.03, 3.4);
        });
        schild('w9', -28.17, 2.35, 1.7, 1, 0, 1.1);                    // Vorraum: Wagennummer und Klasse
        schild('mesta', -28.23, 2.35, 1.7, -1, 0, 1.1);                // im Wagen: «Plätze 1–12»
        schild('tambur', -34.83, 2.35, 1.7, -1, 0, 1.0);
        // Außentüren der beiden Vorräume
        [-27.6, -35.4].forEach(x => { aussentuer(x, true); aussentuer(x, false); });
        // Westende geschlossen: Tür mit Schild
        Z('dver', -35.96, 0, 1.2, -36, 2.1, 2.2);
        Z('dver', -35.93, 0.95, 1.9, -35.96, 1.0, 2.1);
        schild('zu', -36, 2.35, 1.7, 1, 0, 0.9);
        // Feuerlöscher, Eimer
        feuerloescher(-34.7, 0.5, 0.75); eimer(-34.4, 3.1);

        // ---- Sitze: 3 Reihen zu 4 (je Reihe von Nord nach Süd: Fenster, Gang, Gang, Fenster), Reihe 1 im Osten, Blick nach Osten
        const ZS = [0.07, 0.63, 2.27, 2.83];
        let ersterSitz = true;
        for (const n of [3, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12]) {              // Sitz 3 zuerst: frei einsehbar, trägt den Tipp-Pfeil
            const row = Math.floor((n - 1) / 4), pos = (n - 1) % 4, cx = -29.0 - 1.7 * row, z0 = ZS[pos], z1 = z0 + 0.5, zm = (z0 + z1) / 2;
            const von = ersterSitz ? [-30.3, 1.7] : undefined; ersterSitz = false;
            HS('hs-kreslo', cx - 0.3, 0.46, z0, cx - 0.2, 1.1, z1, von);
            HS('hs-kreslo', cx - 0.2, 0, z0, cx + 0.25, 0.46, z1);
            // Klapptisch an der Lehne (nach Westen heruntergeklappt) samt Stütze
            Z('stol', cx - 0.8, 0.7, z0 + 0.04, cx - 0.3, 0.73, z1 - 0.04);
            Z('stol', cx - 0.79, 0, zm - 0.015, cx - 0.76, 0.7, zm + 0.015);
            nomer(n, cx - 0.3, 0.98, zm, -1, 0, 0.18);
            // Fenstersitze (pos 0 und 3): hoher Quader, damit die Sichtlinie über den Gangsitz davor hinweggeht
            const fenster = pos === 0 || pos === 3;
            ZIEL(`ziel-m9-${n}`, Q(cx - 0.3, fenster ? 0.5 : 0, z0, cx + 0.25, fenster ? 2.1 : 1.1, z1), [cx - 0.05, 1.7]);
            platzPunkt[`ziel-m9-${n}`] = new THREE.Vector3(cx - 0.05, 1.3, zm);
        }
        // Armlehnen: zwischen den Sitzen jedes Paares und am Gang
        for (let row = 0; row < 3; row++) {
            const cx = -29.0 - 1.7 * row;
            [[0.57, 0.63], [2.77, 2.83], [1.13, 1.19], [2.21, 2.27]].forEach(([a, b]) => Z('podlokotnik', cx - 0.15, 0.6, a, cx + 0.25, 0.66, b));
        }
        blocke(-33.3, -0.1, -28.75, 1.19); blocke(-33.3, 2.21, -28.75, 3.5);
        // Gepäckablagen über den Fenstern (Brett und Rand)
        [[0, 0.36], [3.04, 3.4]].forEach(([za, zb], i) => {
            Z('bagazhnaya_polka', -34.75, 1.95, za, -28.25, 2.0, zb);
            const lz = i ? [3.04, 3.06] : [0.34, 0.36];
            Z('bagazhnaya_polka', -34.75, 2.0, lz[0], -28.25, 2.1, lz[1]);
        });
        gepaeck(-30.6, 2.0, 0.17, 0.5, 0.28, 0.26, 'sumka');
        gepaeck(-32.1, 2.0, 0.17, 0.3, 0.4, 0.2, 'ryukzak');
        gepaeck(-29.7, 2.0, 3.24, 0.5, 0.3, 0.26, 'sumka');
        gepaeck(-33.9, 0, 0.5, 0.5, 0.3, 0.3, 'sumka');
        gepaeck(-33.7, 0, 0.95, 0.3, 0.42, 0.22, 'ryukzak');
        // Zeitung und Buch auf Klapptischen
        Z('gazeta', -29.75, 0.73, 2.4, -29.45, 0.745, 2.6);
        Z('kniga', -31.35, 0.73, 3.0, -31.2, 0.76, 3.2);
        // Reisende
        reisender(g, { x: -29.05, z: 0.88, ry: PI / 2, sitzt: true, beine: true, arme: 'vor', frau: true, oben: 0xb04a4a, hose: 0x2c3e50, haar: 0x6b3a1e }, 0.46, 'passazhirka');
        reisender(g, { x: -30.75, z: 2.52, ry: PI / 2, sitzt: true, beine: true, arme: 'vor', oben: 0x4a6a5a, hose: 0x2a2d31, haar: 0x2a1c14 }, 0.46, 'passazhir');
        reisender(g, { x: -32.45, z: 3.08, ry: PI / 2, sitzt: true, beine: true, arme: 'vor', oben: 0x7a5a3a, hose: 0x2c3e50, haar: 0x8a8a8a, muetze: 0x3a3a3a }, 0.46, 'passazhir');
        // Wege
        [-27.6, -28.2, -29.8, -32.0, -34.1, -34.8, -35.4].forEach(x => k.wegpunkt(x, 1.7));
        uebergang(W9.x2);
    }

    // ================================================================== Wagen 8 – плацка́рт
    const GM = 2.39;                                                   // Mitte des Gangs (z 1,9 … 2,88)
    function wagen8() {
        const w = W8, g = neueGruppe(w);
        const XB = (n) => -15.2 - 2.2 * (n - 1), XC = (n) => XB(n) - 1.1;
        huelle(w, g, {
            wy1: 0.9, wy2: 1.8, westOffen: true, ostOffen: true,
            fN: [1, 2, 3].map(n => ({ x: XC(n), b: 0.7 })), fS: [1, 2, 3].map(n => ({ x: XC(n), b: 0.7 })).concat([{ x: -23.3, b: 0.9 }]),
            lampen: [[-16.3, 0.95, 0.6], [-18.5, 0.95, 0.6], [-20.7, 0.95, 0.6], [-14.6, 1.7, 0.5], [-25.4, 1.7, 0.5],
                [-15.9, GM, 0.8], [-18.0, GM, 0.8], [-20.2, GM, 0.8], [-22.8, GM, 0.8], [-24.1, 3.1, 0.6]],
        });
        // Toilettenblock im Westen (geschlossen, Türen zum Gang)
        Z('stena', -24.8, 0, 0, -21.78, H, 1.9);
        schild('w8', -24.8, 1.75, 0.95, -1, 0, 1.2);
        [-24.1, -22.5].forEach(x => { Z('dver', x - 0.35, 0, 1.9, x + 0.35, 2.0, 1.94); Z('dver', x + 0.2, 0.95, 1.94, x + 0.28, 1.0, 1.98); schild('wc', x, 2.25, 1.9, 0, 1, 0.6); });
        blocke(-24.8, 0, -21.78, 1.9);
        Z('kryuchok', -23.33, 1.74, 1.9, -23.27, 1.78, 1.96);                  // Haken zwischen den Türen mit Jacke
        Z('kurtka', -23.55, 1.0, 1.94, -23.05, 1.72, 2.04);
        // Vorräume
        [-14.6, -25.4].forEach(x => { aussentuer(x, true); aussentuer(x, false); });
        // Feuerlöscher, Eimer, Koffer im freien Stück südlich vom Block
        feuerloescher(-22.4, 3.37, 0.75); eimer(-22.95, 3.1);
        gepaeck(-24.35, 0.05, 3.1, 0.46, 0.62, 0.26, null, 'hs-chemodan');
        // Schilder im östlichen Vorraum und über dem Gang (Wort «плацка́рт»; das Vorraum-Schild trägt den Pfeil), dann die Bucht
        schild('w8', -15.18, 1.75, 0.9, 1, 0, 1.4, 'hs-platskart', [-14.5, 1.1]);
        schild('w8', -17.38, 2.33, 2.35, 1, 0, 0.8, 'hs-platskart');
        // Buchten I (Osten) … III
        const unten = 0.5, oben = 1.55;
        for (let n = 1; n <= 3; n++) {
            const xb = XB(n), xa = xb - 2.2, xc = XC(n);
            // Trennwand zur Bucht im Osten (mit Konsole über dem Gang)
            if (n === 1) HS('hs-platskart', xb - 0.02, 0, 0, xb + 0.02, H, 1.9);
            else Z('stena', xb - 0.02, 0, 0, xb + 0.02, H, 1.9);
            Z('stena', xb - 0.02, 2.06, 1.9, xb + 0.02, H, 2.8);
            // Tischchen am Nordfenster (Bett) + Stütze, Steckdose
            Z('stol', xc - 0.39, 0.7, 0, xc + 0.39, 0.73, 0.5);
            Z('stol', xc - 0.02, 0, 0.46, xc + 0.02, 0.7, 0.5);
            Z('rozetka', xc + 0.25, 0.4, 0, xc + 0.33, 0.48, 0.03);
            // Liegen: Ostseite 4n−3 (unten), 4n−2 (oben); Westseite 4n−1, 4n–
            [[xb - 0.69, xb - 0.04, 4 * n - 3, 4 * n - 2], [xa + 0.04, xa + 0.69, 4 * n - 1, 4 * n]].forEach(([x1, x2, nu, no]) => {
                const xm = (x1 + x2) / 2;
                HS('hs-polka', x1, 0, 0.1, x2, unten, 1.9);
                nomer(nu, xm, unten - 0.07, 1.9, 0, 1);
                ZIEL(`ziel-m8-${nu}`, Q(x1, 0.15, 0.1, x2, 1.0, 1.9), [xm, GM]);
                platzPunkt[`ziel-m8-${nu}`] = new THREE.Vector3(xm, 1.0, 1.0);
                HS('hs-polka', x1, oben - 0.14, 0.1, x2, oben, 1.9);
                nomer(no, xm, oben - 0.07, 1.9, 0, 1);
                ZIEL(`ziel-m8-${no}`, Q(x1, 1.4, 0.1, x2, 2.05, 1.9), [xm, GM]);
                platzPunkt[`ziel-m8-${no}`] = new THREE.Vector3(xm, 2.05, 1.0);
                if ([2, 4, 6, 10].includes(no)) {                                                // Matratzenrolle am Fußende
                    Z('matras', xm - 0.31, oben, 1.6, xm + 0.31, oben + 0.2, 1.84);
                }
            });
            // Leiter zur oberen Liege am Gangende der Trennwand
            Z('lestnitsa', xb - 0.15, 0.5, 1.9, xb + 0.15, 1.5, 1.97);
            // Seitenplätze an der Südwand: unten zwei Sitze mit Klapptisch, oben eine Liege
            const so = 55 - 2 * n, su = so + 1;
            [[xa + 0.03, xc - 0.3], [xc + 0.3, xb - 0.03]].forEach(([x1, x2]) => {
                HS('hs-polka', x1, 0, 2.88, x2, 0.45, 3.4);
            });
            Z('stol', xc - 0.28, 0.69, 3.0, xc + 0.28, 0.72, 3.4);
            Z('stol', xc - 0.15, 0.2, 3.0, xc + 0.15, 0.69, 3.04);
            nomer(so, xc, 0.45, 3.0, 0, -1);
            HS('hs-polka', xa + 0.03, 1.41, 2.88, xb - 0.03, 1.55, 3.4);
            nomer(su, xc, 1.48, 2.88, 0, -1);
            ZIEL(`ziel-m8-${so}`, Q(xa + 0.03, 0.15, 2.88, xb - 0.03, 1.0, 3.4), [xc, GM]);
            ZIEL(`ziel-m8-${su}`, Q(xa + 0.03, 1.4, 2.88, xb - 0.03, 2.05, 3.4), [xc, GM]);
            platzPunkt[`ziel-m8-${so}`] = new THREE.Vector3(xc, 1.0, 3.1);
            platzPunkt[`ziel-m8-${su}`] = new THREE.Vector3(xc, 2.05, 3.1);
            // Gepäckablage über dem Gang
            Z('bagazhnaya_polka', xa + 0.02, 2.06, 1.92, xb - 0.02, 2.1, 2.78);
            Z('bagazhnaya_polka', xa + 0.02, 2.1, 2.76, xb - 0.02, 2.2, 2.8);
            blocke(xa, -0.1, xb, 1.9); blocke(xa, 2.88, xb, 3.5);
            // Fenster- und Gangwege
            k.wegpunkt(xc, GM);
        }
        // Leiter an der Westseite von Bucht III (am Toilettenblock)
        Z('lestnitsa', -21.95, 0.5, 1.9, -21.65, 1.5, 1.97);
        // Gegenstände der Reisenden und Tischchen
        Z('gazeta', -16.5, 0.73, 0.15, -16.2, 0.745, 0.35);
        Z('butylka', -18.745, 0.73, 0.105, -18.655, 0.95, 0.195);
        Z('stakan', -18.34, 0.73, 0.11, -18.26, 0.83, 0.19);
        Z('tarelka', -20.8, 0.73, 0.15, -20.6, 0.745, 0.35);
        gepaeck(-15.57, unten, 1.0, 0.47, 0.22, 0.7, null, 'hs-chemodan');
        gepaeck(-18.5, 2.1, 2.3, 0.5, 0.3, 0.3, 'sumka');
        gepaeck(-20.7, 2.1, 2.3, 0.32, 0.42, 0.22, 'ryukzak');
        // Reisende: sitzender Mann mit Buch (Platz 5), Frau am Seitenplatz (51), schlafende Gestalt oben (Platz 12)
        reisender(g, { x: -17.765, z: 1.45, ry: 0, podest: 0.03, sitzt: true, beine: true, arme: 'vor', oben: 0x3a6ea5, hose: 0x2c3e50, haar: 0x3a2a1c }, unten, 'passazhir');
        Z('kniga', -17.87, 0.68, 1.73, -17.66, 0.72, 1.9);
        reisender(g, { x: -19.2, z: 3.12, ry: PI, podest: -0.02, sitzt: true, beine: true, arme: 'unten', frau: true, oben: 0xc9a24a, hose: 0x4a3a5a, haar: 0x3a2418 }, 0.45, 'passazhirka');
        {
            const xm = -21.435, y = oben;
            const kopf = new THREE.Mesh(new THREE.SphereGeometry(0.1, 20, 14), stoff(0xe0b090, 0.6)); kopf.position.set(xm, y + 0.16, 0.5); kopf.userData.einzeln = true; g.add(kopf);
            const haar = new THREE.Mesh(new THREE.SphereGeometry(0.105, 20, 14, 0, PI * 2, 0, PI * 0.55), stoff(0x3a2a1c, 0.7)); haar.position.set(xm, y + 0.165, 0.49); haar.userData.einzeln = true; g.add(haar);   // Decke und Kissen: wagen8.py
            Z('passazhir', xm - 0.3, y + 0.08, 0.22, xm + 0.3, y + 0.42, 1.95);
        }
        // Wege
        k.wegpunkt(-14.6, 1.7); k.wegpunkt(-14.6, GM); k.wegpunkt(-24.4, GM); k.wegpunkt(-25.4, GM); k.wegpunkt(-25.4, 1.7);
        uebergang(W8.x2);
    }

    // ================================================================== Wagen 5 – СВ (Schlafwagen, 1. Klasse)
    const GS = 2.84;                                                   // Mitte des Seitengangs (z 2,28 … 3,4)
    function wagen5() {
        const w = W5, g = neueGruppe(w);
        huelle(w, g, {
            wy1: 0.9, wy2: 1.8, westOffen: true, ostOffen: false,
            fN: [19.7, 22.7].map(x => ({ x, b: 0.9 })), fS: [19.7, 22.7, 25.6].map(x => ({ x, b: 0.9 })),
            lampen: [[19.7, 1.1, 0.5], [22.7, 1.1, 0.5], [17.6, 1.7, 0.5], [18.8, GS, 0.7], [20.8, GS, 0.7], [22.8, GS, 0.7], [24.8, GS, 0.7], [26.2, GS, 0.7]],
        });
        // Läufer im Seitengang, Handlauf an der Südwand
        Z('poruchen', 17.4, 0.93, 3.33, 26.6, 0.97, 3.37);
        // Trennwand Abteile | Seitengang (z 2,2 … 2,28) mit offenen Schiebetüren in Abteil I und II
        // Wagennummer und Klasse am Eingang (Wort «спа́льный ваго́н»; trägt den Pfeil, daher vor den anderen Flächen)
        schild('w5', 18.16, 1.95, 1.1, -1, 0, 1.2, 'hs-sv', [17.4, 1.5]);
        const DX = [19.7, 22.7];
        const flaecheDe = (id, x1, y1, z1, x2, y2, z2) => (id.startsWith('hs-') ? HS : Z)(id, x1, y1, z1, x2, y2, z2);
        const wand2 = (x1, x2, id) => { flaecheDe(id, x1, 0, 2.2, x2, H, 2.28); };
        const quer = (x, id) => { flaecheDe(id, x - 0.04, 0, 0, x + 0.04, H, 2.2); blocke(x - 0.04, 0, x + 0.04, 2.2); };
        wand2(18.16, 19.3, 'hs-sv'); wand2(20.1, 21.2, 'hs-sv'); wand2(21.2, 22.3, 'stena'); wand2(23.1, 27.0, 'stena');
        [DX[0], DX[1]].forEach(x => Z('stena', x - 0.4, 2.0, 2.2, x + 0.4, H, 2.28));
        quer(18.2, 'hs-sv'); quer(21.2, 'stena'); quer(24.2, 'stena');
        blocke(18.16, 0, 24.24, 2.28);
        // Dienstteil im Osten: Toilettentür, Diensttür am Ostende
        Z('dver', 25.25, 0, 2.28, 25.95, 2.0, 2.32); Z('dver', 25.3, 0.95, 2.32, 25.38, 1.0, 2.36);
        schild('wc', 25.6, 2.25, 2.28, 0, 1, 0.6);
        Z('dver', 26.94, 0, 2.5, 27.0, 2.05, 3.2); Z('dver', 26.9, 0.95, 2.55, 26.94, 1.0, 2.65);
        schild('dienst', 27, 2.35, 2.85, -1, 0, 0.8);
        // Vorraum im Westen
        aussentuer(17.6, true); aussentuer(17.6, false);
        feuerloescher(26.6, 3.37, 0.75); eimer(26.45, 3.0);

        // ---- die beiden Abteile
        let nr = 1;
        [[18.2, 21.2, 19.7], [21.2, 24.2, 22.7]].forEach(([xw, xo, xc], ai) => {
            const ix1 = xw + 0.04, ix2 = xo - 0.04;
            // Liegen mit hoher Polsterlehne: West (1 bzw. 3), Ost (2 bzw. 4)
            [[ix1, 1], [ix2, -1]].forEach(([wx, s]) => {
                const n = nr++, a = wx, b = wx + s * 0.1, c1 = wx + s * 0.8, xm = wx + s * 0.45;
                HS('hs-polka', Math.min(b, c1), 0, 0.1, Math.max(b, c1), 0.5, 2.1);
                HS('hs-polka', Math.min(a, b), 0.5, 0.1, Math.max(a, b), 1.15, 2.1);
                nomer(n, b, 0.95, 1.8, s, 0);             // zum Raum hin
                ZIEL(`ziel-m5-${n}`, Q(Math.min(b, c1), 0.1, 0.1, Math.max(b, c1), 1.0, 2.1), [xc + 0.2 * s, GS]);   // vor der Tür, Blick schräg durch die Öffnung
                platzPunkt[`ziel-m5-${n}`] = new THREE.Vector3(xm, 1.15, 1.1);
            });
            // Tischchen am Fenster mit Tischdecke, Lampe, Vase, Gläsern
            Z('stol', xc - 0.45, 0.7, 0, xc + 0.45, 0.72, 0.45);
            Z('stol', xc - 0.02, 0, 0.4, xc + 0.02, 0.7, 0.44);
            Z('skatert', xc - 0.47, 0.72, 0, xc + 0.47, 0.735, 0.47);
            Z('skatert', xc - 0.47, 0.55, 0.45, xc + 0.47, 0.72, 0.47);
            Z('lampa', xc - 0.42, 0.735, 0.05, xc - 0.23, 1.03, 0.25);
            Z('tsvety', xc + 0.3, 0.735, 0.08, xc + 0.44, 1.06, 0.22);
            Z('stakan', xc - 0.18, 0.735, 0.16, xc - 0.1, 0.84, 0.24);
            if (ai === 1) {
                Z('butylka', xc - 0.01, 0.735, 0.17, xc + 0.05, 0.98, 0.23);
                Z('tarelka', xc + 0.09, 0.735, 0.19, xc + 0.27, 0.75, 0.37);
            }
            Z('rozetka', xc + 0.3, 0.4, 0, xc + 0.38, 0.48, 0.03);
            // Spiegel, Haken, Kleiderbügel, Gepäckablage über der Tür
            Z('zerkalo', xc + 0.5, 1.15, 2.18, xc + 1.0, 1.95, 2.2);
            Z('kryuchok', xc - 0.9, 1.84, 2.17, xc - 0.86, 1.88, 2.2); Z('kryuchok', xc - 0.6, 1.84, 2.17, xc - 0.56, 1.88, 2.2);
            if (ai === 1) {
                Z('veshalka', xc - 0.8, 1.72, 2.15, xc - 0.4, 1.76, 2.17);
                Z('kurtka', xc - 0.78, 1.1, 2.08, xc - 0.42, 1.72, 2.15);
            }
            Z('bagazhnaya_polka', xc - 0.5, 2.0, 1.5, xc + 0.5, 2.04, 2.2);
            Z('bagazhnaya_polka', xc - 0.5, 2.04, 1.5, xc + 0.5, 2.12, 1.54);
            // Schiebetür (offen, an die Wand geschoben)
            Z('dver', xc + 0.5, 0, 2.28, xc + 1.3, 2.0, 2.32); Z('dver', xc + 0.52, 0.95, 2.32, xc + 0.6, 1.0, 2.36);
            k.wegpunkt(xc, GS);
        });
        // Mitreisender in Abteil I (Platz 2, Ostseite), sitzt an der Bettkante und schaut zum Tischchen
        reisender(g, { x: 20.55, z: 1.2, ry: -PI / 2, podest: 0.03, sitzt: true, beine: true, arme: 'vor', oben: 0x7a8aa8, hose: 0x2a2d31, haar: 0x2a1c14, krawatte: 0x8f1d2b }, 0.5, 'passazhir');
        // Wege
        k.wegpunkt(17.6, 1.7); k.wegpunkt(17.6, GS); k.wegpunkt(25.6, GS);
    }

    wagen9(); wagen8(); wagen5();

    // ------------------------------------------------------------------ Platzmarke (Stufe „Platz finden“)
    let marke = null;
    function markeWeg() { if (marke) { marke.visible = false; k.fordere(); } }
    function markeAn(p) {
        if (!marke) {
            marke = new THREE.Group(); marke.userData.einzeln = true;
            const gelb = new THREE.MeshBasicMaterial({ color: 0xffc94a, toneMapped: false });
            const spitze = new THREE.Mesh(new THREE.ConeGeometry(0.1, 0.2, 10), gelb); spitze.rotation.x = PI; spitze.position.y = 0.1;
            const schaft = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.2, 8), gelb); schaft.position.y = 0.3;
            marke.add(spitze, schaft);
            marke.traverse(o => { o.castShadow = false; o.userData.einzeln = true; });
            k.szene.add(marke);
        }
        marke.position.copy(p); marke.position.y += 0.05; marke.visible = true;
        k.fordere();
    }

    // ------------------------------------------------------------------ wandernde Landschaft (~20 Bilder/s, nur wenn man in der Nähe ist)
    let nahe = true, rollt = true;
    const takt = setInterval(() => {
        if (!k.huelle.isConnected) { clearInterval(takt); return; }
        if (!rollt) return;
        landBild.offset.x += 3.0 * 0.05 / ZEIT;                        // ≈ 3 m/s Bewegung der Landschaft
        if (nahe) k.fordere(1);
    }, 50);

    return {
        orte: [
            { ru: 'Сидя́чий', de: 'Sitzwagen', x: -28.9, z: 1.7, dreh: PI / 2, neig: 0.03 },
            { ru: 'Плацка́рт', de: 'Großraum-Liegewagen', x: -14.9, z: GM, dreh: PI / 2, neig: 0.0 },
            { ru: 'СВ', de: 'Schlafwagen (1. Klasse)', x: 17.7, z: GS, dreh: -PI / 2, neig: 0.0 },
        ],
        figurenKoepfe: leute,
        gruppen,
        // Name des Bodens an dieser Stelle (oder null = die Hauptdatei sagt «пол»): Läufer, Vorraum, Übergang, Seitengang
        boden(x, z) {
            if (((x >= W9.x2 && x <= W8.x1) || (x >= W8.x2 && x <= W8.x2 + 1)) && z > 1.1 && z < 2.3) return 'perekhod';
            if ((x >= W9.x1 && x <= W9.x1 + 1.2) || (x >= W9.x2 - 1.2 && x <= W9.x2) || (x >= W8.x1 && x <= W8.x1 + 1.2) || (x >= W8.x2 - 1.2 && x <= W8.x2) || (x >= W5.x1 && x <= W5.x1 + 1.2)) return 'tambur';
            if (x >= -34.7 && x <= -28.3 && z >= 1.4 && z <= 2.0) return 'kovyor';
            if (x >= -24.5 && x <= -15.4 && z >= 2.0 && z <= 2.78) return 'kovyor';
            if (x >= W5.x1 + 1.2 && x <= W5.x2 && z >= 2.28) return (x >= 18.3 && x <= 26.5 && z >= 2.55 && z <= 3.15) ? 'kovyor' : 'koridor';
            return null;
        },
        // Stufe poezdka: Zug hält oder rollt, Tageszeit vor den Fenstern
        landschaftsBild: landBild,
        fahrt(r, licht) { rollt = r; landMat.color.set(licht).multiplyScalar(1.1); },
        // aktion('platz', { ziel }): leuchtende Marke über dem Platz (true, wenn er in Wagen 5, 8 oder 9 liegt); null räumt ab
        aktion(name, daten) {
            if (name !== 'platz') return false;
            const p = daten && daten.ziel && platzPunkt[daten.ziel];
            if (!p) { markeWeg(); return false; }
            markeAn(p);
            return true;
        },
        jedesBild(dt, zeit, s) { nahe = s.x < -8 || s.x > 12; },
        ende() { clearInterval(takt); },
    };
}
