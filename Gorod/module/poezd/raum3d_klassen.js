// Zug von innen in 3D – die drei Klassen: Wagen 9 (сидя́чий ваго́н), Wagen 8 (плацка́рт) und Wagen 5 (СВ)
// samt den Übergängen 9|8 und 8|7. Die Hauptdatei (raum3d.js: Wagen 7 und 6) ruft klassen(k, h) mit h = { M, THREE } auf,
// NACH ihren eigenen k.hotspot-Aufrufen (sonst trägt meine Fläche den Tipp-Pfeil des Wortes).
// Blick von oben: Zug entlang x, Osten = +x, Norden = −z; Innenraum z 0 … 3,4, Höhe 2,6, Boden y = 0.
// Alles Feste geht ins Gerüst (wird je Material verschmolzen); Bewegliches (Menschen, Landschaft, Marke) hängt an
// je einer Gruppe pro Wagen, die die Hauptdatei ausblenden kann.
// Regeln: keine Lichtquellen (Leuchten sind selbstleuchtendes Material, Wände leicht selbstleuchtend), keine Bilddateien,
// Klickflächen kleiner Dinge ragen vor die der großen (sonst schluckt der größere Quader den Tipp).

import { H, UEBERGANG, W9, W8, W5 } from './raum3d_masse.js';

export function klassen(k, h) {
    const { THREE, kiste, netz, stoff, quader, bild } = k;
    const { mensch } = h.M;
    const PI = Math.PI, U = UEBERGANG;
    const ZIEL = (id, box, von) => { if (k.ziel) k.ziel(id, box, von); };
    const zufall = (s) => () => (s = (s * 16807) % 2147483647) / 2147483647;

    // ------------------------------------------------------------------ Bausteine
    const mm = (a, b) => [Math.min(a, b), Math.max(a, b)];
    const B = (mat, x1, y1, z1, x2, y2, z2) => {                  // Quader von … bis … (Fuß auf y1)
        const [ax, bx] = mm(x1, x2), [ay, by] = mm(y1, y2), [az, bz] = mm(z1, z2);
        return kiste(bx - ax, by - ay, bz - az, mat, (ax + bx) / 2, ay, (az + bz) / 2);
    };
    const Q = (x1, y1, z1, x2, y2, z2) => quader(x1, y1, z1, x2, y2, z2);
    const Z = (id, x1, y1, z1, x2, y2, z2, opt) => k.zone(id, Q(x1, y1, z1, x2, y2, z2), opt);
    const T = (mat, x1, y1, z1, x2, y2, z2, id, opt) => { const m = B(mat, x1, y1, z1, x2, y2, z2); if (id) Z(id, x1, y1, z1, x2, y2, z2, opt); return m; };
    const HS = (id, x1, y1, z1, x2, y2, z2, von, auch) => k.hotspot(id, Q(x1, y1, z1, x2, y2, z2), von, auch);
    const blocke = (x1, z1, x2, z2) => k.hindernis(x1, z1, x2, z2);
    // Walze (Achse x oder z), Mitte (x, y, z)
    const rolle = (mat, r, len, x, y, z, achse, seiten = 10) => {
        const m = netz(new THREE.CylinderGeometry(r, r, len, seiten), mat, x, y, z);
        if (achse === 'x') m.rotation.z = PI / 2; else if (achse === 'z') m.rotation.x = PI / 2;
        return m;
    };
    // Waagrechte Fläche (Boden) mit Kachelung: su/sv = Wiederholungen je Meter
    function flaeche(mat, x1, x2, z1, z2, y, su, sv) {
        const g = new THREE.PlaneGeometry(x2 - x1, z2 - z1);
        g.rotateX(-PI / 2);
        const uv = g.attributes.uv, p = g.attributes.position;
        for (let i = 0; i < uv.count; i++) uv.setXY(i, (p.getX(i) + (x2 - x1) / 2) * su, (p.getZ(i) + (z2 - z1) / 2) * sv);
        const n = netz(g, mat, (x1 + x2) / 2, y, (z1 + z2) / 2);
        n.castShadow = false;
        return n;
    }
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
    const col = (c, f) => new THREE.Color(c).multiplyScalar(f);
    const leucht = (c, rau = 0.85, f = 0.22) => stoff(c, rau, 0, { emissive: col(c, f) });   // leicht selbstleuchtend: hell auch ohne Lichtquelle
    const stdMap = (map, rau = 0.85, f = 0.2) => new THREE.MeshStandardMaterial({ map, roughness: rau, emissive: new THREE.Color(f, f, f), emissiveMap: map });
    const wandHell = leucht(0xe6dcc3), wandHolz = leucht(0x9a7048, 0.7, 0.14), holzDunkel = leucht(0x4a2c1c, 0.55, 0.1);
    const deckeM = leucht(0xf2eee3, 0.9, 0.35);
    const rahmen = stoff(0xf3efe6, 0.6), stahl = stoff(0x9aa0a6, 0.4, 0.6), dunkel = stoff(0x2a2d31, 0.7), schwarz = stoff(0x161618, 0.55);
    const gummi = stoff(0x2a2a2d, 0.9), weiss = stoff(0xf7f5ee, 0.7), rot = stoff(0xb8392b, 0.5), messing = stoff(0xc9a45c, 0.35, 0.85);
    const holzMitte = stoff(0x8a5a3a, 0.7), glasM = stoff(0xcfe3ea, 0.15, 0.1), blumen = stoff(0xd2384b, 0.7), papier = stoff(0xe9e4d4, 0.9);
    const polster9 = leucht(0x2f4a78, 0.8, 0.1), skai8 = leucht(0x7a3a2c, 0.65, 0.12), polster5 = leucht(0x9b1b30, 0.75, 0.12);
    const skaterM = leucht(0xf4efe0, 0.9, 0.25), tuerM = leucht(0x6b2b24, 0.6, 0.1);
    const vorhangBlau = leucht(0x5d7ea8, 0.95, 0.15), vorhangHell = leucht(0xd9b88a, 0.95, 0.18), vorhangRot = leucht(0x8f1d2b, 0.9, 0.15);
    const bagBraun = stoff(0x6b4a32, 0.8), bagGruen = stoff(0x3d6b4a, 0.8), decke8 = stoff(0x5a7a9a, 0.9);
    const lampMat = new THREE.MeshBasicMaterial({ color: 0xfff3c4 });

    // ------------------------------------------------------------------ gemalte Bilder
    const ZEIT = 12, LH = 6, LY = -1, X0 = -40;                                // Landschaft: 12 m Wiederholung, von y −1 bis 5
    const lino = bild('pz-lino', 256, 256, (c, w, hh) => {
        const r = zufall(7);
        c.fillStyle = '#7d8b8c'; c.fillRect(0, 0, w, hh);
        for (let i = 0; i < 700; i++) { c.globalAlpha = 0.08 + r() * 0.18; c.fillStyle = r() < 0.5 ? '#5f6d6e' : '#a3b0b0'; c.fillRect(r() * w, r() * hh, 2 + r() * 4, 2 + r() * 3); }
        c.globalAlpha = 1; c.strokeStyle = 'rgba(40,50,52,.35)'; c.lineWidth = 2; c.strokeRect(1, 1, w - 2, hh - 2);
    }, { kacheln: [1, 1] });
    const parkett = bild('pz-parkett', 256, 256, (c, w, hh) => {
        const r = zufall(5), t = ['#6b4528', '#7a5230', '#5d3a20', '#82583a'];
        for (let i = 0; i < 4; i++) {
            const v = i * 64, vers = (i % 2) * 80;
            for (let x = -80 + vers; x < w; x += 160) { c.fillStyle = t[Math.floor(r() * 4)]; c.fillRect(x, v, 160, 64); c.strokeStyle = 'rgba(30,15,5,.55)'; c.lineWidth = 2; c.strokeRect(x, v, 160, 64); }
        }
    }, { kacheln: [1, 1] });
    const laeuferBild = (name, grund, rand) => bild(name, 256, 128, (c, w, hh) => {
        c.fillStyle = grund; c.fillRect(0, 0, w, hh);
        c.fillStyle = rand; c.fillRect(0, 6, w, 10); c.fillRect(0, hh - 16, w, 10);
        c.strokeStyle = rand; c.lineWidth = 3;
        for (let x = 32; x < w; x += 64) { c.beginPath(); c.moveTo(x, 32); c.lineTo(x + 24, hh / 2); c.lineTo(x, hh - 32); c.lineTo(x - 24, hh / 2); c.closePath(); c.stroke(); }
    }, { kacheln: [1, 1] });
    const faltung = bild('pz-faltung', 128, 128, (c, w, hh) => {
        for (let i = 0; i < 16; i++) { c.fillStyle = i % 2 ? '#26282b' : '#3a3d41'; c.fillRect(i * 8, 0, 8, hh); }
        c.fillStyle = 'rgba(0,0,0,.35)'; for (let i = 0; i < 16; i++) c.fillRect(i * 8 + 7, 0, 1, hh);
    });
    const streifen = bild('pz-matratze', 64, 64, (c) => {
        for (let i = 0; i < 8; i++) { c.fillStyle = i % 2 ? '#f4f1ea' : '#3b5f94'; c.fillRect(0, i * 8, 64, 8); }
    });
    const spiegelBild = bild('pz-spiegel', 64, 128, (c, w, hh) => {
        const g = c.createLinearGradient(0, 0, w, hh);
        g.addColorStop(0, '#e8f2f6'); g.addColorStop(0.5, '#a9c3cf'); g.addColorStop(1, '#dbe9ee');
        c.fillStyle = g; c.fillRect(0, 0, w, hh);
    });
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

    const bodenLino = stdMap(lino, 0.9, 0.12), bodenParkett = stdMap(parkett, 0.6, 0.12);
    const laeuferGrau = stdMap(laeuferBild('pz-laeufer-grau', '#4c5560', '#c9ced4'), 0.9, 0.12);
    const laeuferRot = stdMap(laeuferBild('pz-laeufer-rot', '#7a1626', '#e0b85a'), 0.9, 0.14);
    const faltM = stdMap(faltung, 0.95, 0.1), schildM = stdMap(schilderBild, 0.6, 0.55), nummerM = stdMap(nummernBild, 0.6, 0.5);
    const matrazM = stdMap(streifen, 0.9, 0.15), spiegelM = new THREE.MeshStandardMaterial({ map: spiegelBild, roughness: 0.15, metalness: 0.5, emissive: new THREE.Color(0.25, 0.25, 0.25), emissiveMap: spiegelBild });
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
    const lampe = (x, z, l = 0.8, b = 0.16) => T(lampMat, x - l / 2, H - 0.06, z - b / 2, x + l / 2, H, z + b / 2, 'lampa');

    // Seitenwand mit Fensterlöchern (ohne Scheibe), Rahmen, Fensterbrett, Gardinen
    function seitenwand(nord, w, fenster, c) {
        const z1 = nord ? -0.1 : 3.4, z2 = nord ? 0 : 3.5;
        const inn = (d) => nord ? [0, d] : [3.4 - d, 3.4];
        const xa = w.x1 - 0.1, xb = w.x2 + 0.1, wy1 = c.wy1, wy2 = c.wy2;
        const f = fenster.slice().sort((a, b) => a.x - b.x);
        T(c.sockel, xa, 0, z1, xb, wy1, z2, 'stena');
        T(c.wand, xa, wy2, z1, xb, H, z2, 'stena');
        let x0 = xa;
        f.forEach(({ x, b }) => {
            if (x - b / 2 - x0 > 0.001) T(c.wand, x0, wy1, z1, x - b / 2, wy2, z2, 'stena');
            x0 = x + b / 2;
        });
        if (xb - x0 > 0.001) T(c.wand, x0, wy1, z1, xb, wy2, z2, 'stena');
        const [sa, sb] = inn(0.07), [ja, jb] = inn(0.03), vz = nord ? [0.04, 0.09] : [3.31, 3.36];
        f.forEach(({ x, b }) => {
            const l = x - b / 2, r = x + b / 2;
            T(rahmen, l - 0.03, wy1 - 0.03, sa, r + 0.03, wy1 + 0.01, sb, 'okno');           // Fensterbrett
            T(rahmen, l - 0.03, wy1 + 0.01, ja, l, wy2 + 0.03, jb, 'okno');
            T(rahmen, r, wy1 + 0.01, ja, r + 0.03, wy2 + 0.03, jb, 'okno');
            T(rahmen, l, wy2, ja, r, wy2 + 0.03, jb, 'okno');
            [[l - 0.12, l + 0.12], [r - 0.12, r + 0.12]].forEach(([a, bb]) => T(c.vorhang, a, wy1 + 0.06, vz[0], bb, wy2 + 0.12, vz[1], 'zanaveska'));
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
            T(c.wand, xa, 0, -0.1, xb, H, U.z1, 'stena'); T(c.wand, xa, 0, U.z2, xb, H, 3.5, 'stena');
            T(c.wand, xa, U.h, U.z1, xb, H, U.z2, 'stena');
            blocke(xa, -0.1, xb, U.z1); blocke(xa, U.z2, xb, 3.5);
        } else T(c.wand, xa, 0, -0.1, xb, H, 3.5, 'stena');
    }
    // Übergang (Faltenbalg) zwischen zwei Wagen, xs = Ostende des westlichen Wagens; die Stirnwände stehen bei xs … xs+0,1 und xs+0,9 … xs+1
    function uebergang(xs) {
        const a = xs + 0.1, b = xs + 0.9;
        T(faltM, a, 0, U.z1 - 0.1, b, 2.2, U.z1, 'perekhod');
        T(faltM, a, 0, U.z2, b, 2.2, U.z2 + 0.1, 'perekhod');
        T(faltM, a, U.h, U.z1, b, 2.2, U.z2, 'perekhod');
        B(stahl, xs, -0.04, U.z1 - 0.1, xs + 1, 0, U.z2 + 0.1);
        B(gummi, xs + 0.49, -0.035, U.z1, xs + 0.51, 0.002, U.z2);
        blocke(xs, -0.1, xs + 1, U.z1); blocke(xs, U.z2, xs + 1, 3.5);
        k.wegpunkt(xs + 0.5, 1.7);
    }
    // Außentür in der Seitenwand (geschlossen, mit Griff und Schild)
    function aussentuer(xc, nord, c) {
        const inn = (a, b) => nord ? [a, b] : [3.4 - b, 3.4 - a];
        const [za, zb] = inn(0, 0.05), [ha, hb] = inn(0.05, 0.09), [pa, pb] = inn(0, 0.06);
        T(tuerM, xc - 0.45, 0, za, xc + 0.45, 2.05, zb, 'dver');
        T(messing, xc + 0.27, 0.95, ha, xc + 0.37, 1.02, hb, 'dver');
        T(stahl, xc + 0.55, 0.3, pa, xc + 0.58, 1.5, pb, 'poruchen');
        schild('vyhod', xc, 2.3, nord ? 0 : 3.4, 0, nord ? 1 : -1, 0.6);
    }
    const feuerloescher = (x, z, y, ry) => {                 // an der Wand: stehender Zylinder samt Halter
        const m = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.45, 10), rot);
        m.position.set(x, y + 0.225, z); m.castShadow = true; m.receiveShadow = true; k.fest.add(m);
        B(schwarz, x - 0.03, y + 0.45, z - 0.03, x + 0.03, y + 0.52, z + 0.03);
        Z('ognetushitel', x - 0.08, y, z - 0.08, x + 0.08, y + 0.52, z + 0.08);
    };
    const eimer = (x, z) => {
        k.zylinder(0.17, 0.5, dunkel, x, 0, z, 10);
        Z('musor', x - 0.18, 0, z - 0.18, x + 0.18, 0.5, z + 0.18);
        blocke(x - 0.18, z - 0.18, x + 0.18, z + 0.18);
    };
    // Tasche / Rucksack / Koffer als Kasten mit Griff; id = Drumherum oder Wort
    function gepaeck(mat, x, y, z, bx, bh, bz, id, wort) {
        T(mat, x - bx / 2, y, z - bz / 2, x + bx / 2, y + bh, z + bz / 2, wort ? null : id);
        B(dunkel, x - 0.06, y + bh, z - 0.015, x + 0.06, y + bh + 0.025, z + 0.015);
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
        flaeche(c.boden, w.x1 - 0.1, w.x2 + 0.1, -0.1, 3.5, 0, 1, 1);
        T(deckeM, w.x1 - 0.1, H, -0.1, w.x2 + 0.1, H + 0.1, 3.5, 'potolok');
        seitenwand(true, w, c.fN, c); seitenwand(false, w, c.fS, c);
        landschaft(w, g);
        (c.lampen || []).forEach(([x, z, l, b]) => lampe(x, z, l, b));
        stirn(w.x1, false, c.westOffen, c); stirn(w.x2, true, c.ostOffen, c);
    }

    // ================================================================== Wagen 9 – сидя́чий ваго́н
    function wagen9() {
        const w = W9, g = neueGruppe(w);
        huelle(w, g, {
            boden: bodenLino, wand: wandHell, sockel: wandHolz, vorhang: vorhangBlau, wy1: 0.85, wy2: 1.85, westOffen: false, ostOffen: true,
            fN: [-29.1, -30.8, -32.5].map(x => ({ x, b: 1.3 })).concat([{ x: -34.0, b: 0.9 }]), fS: [-29.1, -30.8, -32.5].map(x => ({ x, b: 1.3 })).concat([{ x: -34.0, b: 0.9 }]),
            lampen: [[-29.0, 1.7, 0.9], [-30.7, 1.7, 0.9], [-32.4, 1.7, 0.9], [-34.1, 1.7, 0.9], [-27.6, 1.7, 0.5], [-35.4, 1.7, 0.5]],
        });
        // Läufer im Mittelgang
        flaeche(laeuferGrau, -34.7, -28.3, 1.4, 2.0, 0.006, 0.5, 1 / 0.6);
        // Trennwände zu den Vorräumen (mit Durchgang z 1,1 … 2,3)
        [-34.8, -28.2].forEach((x, i) => {
            T(wandHell, x - 0.03, 0, 0, x + 0.03, H, 1.1, 'stena'); T(wandHell, x - 0.03, 0, 2.3, x + 0.03, H, 3.4, 'stena');
            T(wandHell, x - 0.03, 2.1, 1.1, x + 0.03, H, 2.3, 'stena');
            blocke(x - 0.03, 0, x + 0.03, 1.1); blocke(x - 0.03, 2.3, x + 0.03, 3.4);
        });
        schild('w9', -28.17, 2.35, 1.7, 1, 0, 1.1);                    // Vorraum: Wagennummer und Klasse
        schild('mesta', -28.23, 2.35, 1.7, -1, 0, 1.1);                // im Wagen: «Plätze 1–12»
        schild('tambur', -34.83, 2.35, 1.7, -1, 0, 1.0);
        // Außentüren der beiden Vorräume
        [-27.6, -35.4].forEach(x => { aussentuer(x, true); aussentuer(x, false); });
        // Westende geschlossen: Tür mit Schild
        T(tuerM, -35.96, 0, 1.2, -36, 2.1, 2.2, 'dver');
        T(messing, -35.93, 0.95, 1.9, -35.96, 1.0, 2.1, 'dver');
        schild('zu', -36, 2.35, 1.7, 1, 0, 0.9);
        // Feuerlöscher, Eimer
        feuerloescher(-34.7, 0.5, 0.75); eimer(-34.4, 3.1);

        // ---- Sitze: 3 Reihen zu 4 (je Reihe von Nord nach Süd: Fenster, Gang, Gang, Fenster), Reihe 1 im Osten, Blick nach Osten
        const ZS = [0.07, 0.63, 2.27, 2.83];
        let ersterSitz = true;
        for (const n of [3, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12]) {              // Sitz 3 zuerst: frei einsehbar, trägt den Tipp-Pfeil
            const row = Math.floor((n - 1) / 4), pos = (n - 1) % 4, cx = -29.0 - 1.7 * row, z0 = ZS[pos], z1 = z0 + 0.5, zm = (z0 + z1) / 2;
            B(dunkel, cx - 0.15, 0, z0 + 0.1, cx + 0.2, 0.34, z1 - 0.1);
            B(polster9, cx - 0.2, 0.34, z0, cx + 0.25, 0.46, z1);
            B(polster9, cx - 0.3, 0.46, z0, cx - 0.2, 1.1, z1);
            B(polster9, cx - 0.31, 1.0, zm - 0.12, cx - 0.2, 1.12, zm + 0.12);                       // Kopfstütze
            const von = ersterSitz ? [-30.3, 1.7] : undefined; ersterSitz = false;
            HS('hs-kreslo', cx - 0.3, 0.46, z0, cx - 0.2, 1.1, z1, von);
            HS('hs-kreslo', cx - 0.2, 0, z0, cx + 0.25, 0.46, z1);
            // Klapptisch an der Lehne (nach Westen heruntergeklappt) samt Stütze
            T(holzMitte, cx - 0.8, 0.7, z0 + 0.04, cx - 0.3, 0.73, z1 - 0.04, 'stol');
            T(stahl, cx - 0.79, 0, zm - 0.015, cx - 0.76, 0.7, zm + 0.015, 'stol');
            nomer(n, cx - 0.3, 0.98, zm, -1, 0, 0.18);
            // Fenstersitze (pos 0 und 3): hoher Quader, damit die Sichtlinie über den Gangsitz davor hinweggeht
            const fenster = pos === 0 || pos === 3;
            ZIEL(`ziel-m9-${n}`, Q(cx - 0.3, fenster ? 0.5 : 0, z0, cx + 0.25, fenster ? 2.1 : 1.1, z1), [cx - 0.05, 1.7]);
            platzPunkt[`ziel-m9-${n}`] = new THREE.Vector3(cx - 0.05, 1.3, zm);
        }
        // Armlehnen: zwischen den Sitzen jedes Paares und am Gang
        for (let row = 0; row < 3; row++) {
            const cx = -29.0 - 1.7 * row;
            [[0.57, 0.63], [2.77, 2.83], [1.13, 1.19], [2.21, 2.27]].forEach(([a, b]) => T(holzMitte, cx - 0.15, 0.6, a, cx + 0.25, 0.66, b, 'podlokotnik'));
        }
        blocke(-33.3, -0.1, -28.75, 1.19); blocke(-33.3, 2.21, -28.75, 3.5);
        // Gepäckablagen über den Fenstern (Brett und Rand)
        [[0, 0.36], [3.04, 3.4]].forEach(([za, zb], i) => {
            T(wandHolz, -34.75, 1.95, za, -28.25, 2.0, zb, 'bagazhnaya_polka');
            const lz = i ? [3.04, 3.06] : [0.34, 0.36];
            T(wandHolz, -34.75, 2.0, lz[0], -28.25, 2.1, lz[1], 'bagazhnaya_polka');
        });
        gepaeck(bagBraun, -30.6, 2.0, 0.17, 0.5, 0.28, 0.26, 'sumka');
        gepaeck(polster9, -32.1, 2.0, 0.17, 0.3, 0.4, 0.2, 'ryukzak');
        gepaeck(bagGruen, -29.7, 2.0, 3.24, 0.5, 0.3, 0.26, 'sumka');
        gepaeck(bagBraun, -33.9, 0, 0.5, 0.5, 0.3, 0.3, 'sumka');
        gepaeck(polster9, -33.7, 0, 0.95, 0.3, 0.42, 0.22, 'ryukzak');
        // Zeitung und Buch auf Klapptischen
        T(papier, -29.75, 0.73, 2.4, -29.45, 0.745, 2.6, 'gazeta');
        T(skai8, -31.35, 0.73, 3.0, -31.2, 0.76, 3.2, 'kniga');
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
            boden: bodenLino, wand: wandHell, sockel: wandHolz, vorhang: vorhangHell, wy1: 0.9, wy2: 1.8, westOffen: true, ostOffen: true,
            fN: [1, 2, 3].map(n => ({ x: XC(n), b: 0.7 })), fS: [1, 2, 3].map(n => ({ x: XC(n), b: 0.7 })).concat([{ x: -23.3, b: 0.9 }]),
            lampen: [[-16.3, 0.95, 0.6], [-18.5, 0.95, 0.6], [-20.7, 0.95, 0.6], [-14.6, 1.7, 0.5], [-25.4, 1.7, 0.5],
                [-15.9, GM, 0.8], [-18.0, GM, 0.8], [-20.2, GM, 0.8], [-22.8, GM, 0.8], [-24.1, 3.1, 0.6]],
        });
        // Toilettenblock im Westen (geschlossen, Türen zum Gang)
        T(wandHell, -24.8, 0, 0, -21.78, H, 1.9, 'stena');
        schild('w8', -24.8, 1.75, 0.95, -1, 0, 1.2);
        [-24.1, -22.5].forEach(x => { T(tuerM, x - 0.35, 0, 1.9, x + 0.35, 2.0, 1.94, 'dver'); T(messing, x + 0.2, 0.95, 1.94, x + 0.28, 1.0, 1.98, 'dver'); schild('wc', x, 2.25, 1.9, 0, 1, 0.6); });
        blocke(-24.8, 0, -21.78, 1.9);
        T(messing, -23.33, 1.74, 1.9, -23.27, 1.78, 1.96, 'kryuchok');                  // Haken zwischen den Türen mit Jacke
        T(decke8, -23.55, 1.0, 1.94, -23.05, 1.72, 2.04, 'kurtka');
        // Vorräume
        [-14.6, -25.4].forEach(x => { aussentuer(x, true); aussentuer(x, false); });
        // Feuerlöscher, Eimer, Koffer im freien Stück südlich vom Block
        feuerloescher(-22.4, 3.37, 0.75); eimer(-22.95, 3.1);
        gepaeck(bagBraun, -24.35, 0.05, 3.1, 0.46, 0.62, 0.26, null, 'hs-chemodan');
        [-24.45, -24.25].forEach(x => B(dunkel, x - 0.03, 0, 3.02, x + 0.03, 0.05, 3.08));
        // Schilder im östlichen Vorraum und über dem Gang (Wort «плацка́рт»; das Vorraum-Schild trägt den Pfeil), dann die Bucht
        schild('w8', -15.18, 1.75, 0.9, 1, 0, 1.4, 'hs-platskart', [-14.5, 1.1]);
        schild('w8', -17.38, 2.33, 2.35, 1, 0, 0.8, 'hs-platskart');
        // Buchten I (Osten) … III
        const unten = 0.5, oben = 1.55;
        for (let n = 1; n <= 3; n++) {
            const xb = XB(n), xa = xb - 2.2, xc = XC(n);
            // Trennwand zur Bucht im Osten (mit Konsole über dem Gang)
            if (n === 1) HS('hs-platskart', xb - 0.02, 0, 0, xb + 0.02, H, 1.9);
            else T(wandHell, xb - 0.02, 0, 0, xb + 0.02, H, 1.9, 'stena');
            T(wandHell, xb - 0.02, 2.06, 1.9, xb + 0.02, H, 2.8, 'stena');
            // Tischchen am Nordfenster (Bett) + Stütze, Steckdose
            T(holzMitte, xc - 0.39, 0.7, 0, xc + 0.39, 0.73, 0.5, 'stol');
            T(holzMitte, xc - 0.02, 0, 0.46, xc + 0.02, 0.7, 0.5, 'stol');
            T(weiss, xc + 0.25, 0.4, 0, xc + 0.33, 0.48, 0.03, 'rozetka');
            // Liegen: Ostseite 4n−3 (unten), 4n−2 (oben); Westseite 4n−1, 4n–
            [[xb - 0.69, xb - 0.04, 4 * n - 3, 4 * n - 2], [xa + 0.04, xa + 0.69, 4 * n - 1, 4 * n]].forEach(([x1, x2, nu, no]) => {
                const xm = (x1 + x2) / 2;
                B(dunkel, x1 + 0.03, 0, 0.15, x2 - 0.03, 0.36, 1.85);
                B(skai8, x1, 0.36, 0.1, x2, unten, 1.9);
                HS('hs-polka', x1, 0, 0.1, x2, unten, 1.9);
                nomer(nu, xm, unten - 0.07, 1.9, 0, 1);
                ZIEL(`ziel-m8-${nu}`, Q(x1, 0.15, 0.1, x2, 1.0, 1.9), [xm, GM]);
                platzPunkt[`ziel-m8-${nu}`] = new THREE.Vector3(xm, 1.0, 1.0);
                B(skai8, x1, oben - 0.14, 0.1, x2, oben, 1.9);
                HS('hs-polka', x1, oben - 0.14, 0.1, x2, oben, 1.9);
                nomer(no, xm, oben - 0.07, 1.9, 0, 1);
                ZIEL(`ziel-m8-${no}`, Q(x1, 1.4, 0.1, x2, 2.05, 1.9), [xm, GM]);
                platzPunkt[`ziel-m8-${no}`] = new THREE.Vector3(xm, 2.05, 1.0);
                if ([2, 4, 6, 10].includes(no)) {                                                // Matratzenrolle am Fußende
                    rolle(matrazM, 0.1, 0.6, xm, oben + 0.1, 1.72, 'x');
                    Z('matras', xm - 0.31, oben, 1.6, xm + 0.31, oben + 0.2, 1.84);
                }
            });
            // Leiter zur oberen Liege am Gangende der Trennwand
            B(stahl, xb - 0.15, 0.5, 1.9, xb - 0.12, 1.5, 1.95); B(stahl, xb + 0.12, 0.5, 1.9, xb + 0.15, 1.5, 1.95);
            [0.75, 1.0, 1.25].forEach(y => B(stahl, xb - 0.15, y, 1.9, xb + 0.15, y + 0.03, 1.97));
            Z('lestnitsa', xb - 0.15, 0.5, 1.9, xb + 0.15, 1.5, 1.97);
            // Seitenplätze an der Südwand: unten zwei Sitze mit Klapptisch, oben eine Liege
            const so = 55 - 2 * n, su = so + 1;
            [[xa + 0.03, xc - 0.3], [xc + 0.3, xb - 0.03]].forEach(([x1, x2]) => {
                B(dunkel, x1 + 0.03, 0, 2.91, x2 - 0.03, 0.3, 3.37); B(skai8, x1, 0.3, 2.88, x2, 0.45, 3.4);
                HS('hs-polka', x1, 0, 2.88, x2, 0.45, 3.4);
            });
            T(holzMitte, xc - 0.28, 0.69, 3.0, xc + 0.28, 0.72, 3.4, 'stol');
            T(holzMitte, xc - 0.15, 0.2, 3.0, xc + 0.15, 0.69, 3.04, 'stol');
            nomer(so, xc, 0.45, 3.0, 0, -1);
            B(skai8, xa + 0.03, 1.41, 2.88, xb - 0.03, 1.55, 3.4);
            HS('hs-polka', xa + 0.03, 1.41, 2.88, xb - 0.03, 1.55, 3.4);
            nomer(su, xc, 1.48, 2.88, 0, -1);
            ZIEL(`ziel-m8-${so}`, Q(xa + 0.03, 0.15, 2.88, xb - 0.03, 1.0, 3.4), [xc, GM]);
            ZIEL(`ziel-m8-${su}`, Q(xa + 0.03, 1.4, 2.88, xb - 0.03, 2.05, 3.4), [xc, GM]);
            platzPunkt[`ziel-m8-${so}`] = new THREE.Vector3(xc, 1.0, 3.1);
            platzPunkt[`ziel-m8-${su}`] = new THREE.Vector3(xc, 2.05, 3.1);
            // Gepäckablage über dem Gang
            T(wandHolz, xa + 0.02, 2.06, 1.92, xb - 0.02, 2.1, 2.78, 'bagazhnaya_polka');
            T(wandHolz, xa + 0.02, 2.1, 2.76, xb - 0.02, 2.2, 2.8, 'bagazhnaya_polka');
            blocke(xa, -0.1, xb, 1.9); blocke(xa, 2.88, xb, 3.5);
            // Fenster- und Gangwege
            k.wegpunkt(xc, GM);
        }
        // Leiter an der Westseite von Bucht III (am Toilettenblock)
        B(stahl, -21.95, 0.5, 1.9, -21.92, 1.5, 1.95); B(stahl, -21.68, 0.5, 1.9, -21.65, 1.5, 1.95);
        [0.75, 1.0, 1.25].forEach(y => B(stahl, -21.95, y, 1.9, -21.65, y + 0.03, 1.97));
        Z('lestnitsa', -21.95, 0.5, 1.9, -21.65, 1.5, 1.97);
        // Gegenstände der Reisenden und Tischchen
        T(papier, -16.5, 0.73, 0.15, -16.2, 0.745, 0.35, 'gazeta');
        rolle(glasM, 0.035, 0.22, -18.7, 0.84, 0.15, 'y'); Z('butylka', -18.745, 0.73, 0.105, -18.655, 0.95, 0.195);
        k.zylinder(0.04, 0.1, glasM, -18.3, 0.73, 0.15, 8); Z('stakan', -18.34, 0.73, 0.11, -18.26, 0.83, 0.19);
        k.zylinder(0.1, 0.015, weiss, -20.7, 0.73, 0.25, 12); Z('tarelka', -20.8, 0.73, 0.15, -20.6, 0.745, 0.35);
        gepaeck(bagBraun, -15.57, unten, 1.0, 0.47, 0.22, 0.7, null, 'hs-chemodan');
        gepaeck(bagGruen, -18.5, 2.1, 2.3, 0.5, 0.3, 0.3, 'sumka');
        gepaeck(polster9, -20.7, 2.1, 2.3, 0.32, 0.42, 0.22, 'ryukzak');
        // Reisende: sitzender Mann mit Buch (Platz 5), Frau am Seitenplatz (51), schlafende Gestalt oben (Platz 12)
        reisender(g, { x: -17.765, z: 1.45, ry: 0, podest: 0.03, sitzt: true, beine: true, arme: 'vor', oben: 0x3a6ea5, hose: 0x2c3e50, haar: 0x3a2a1c }, unten, 'passazhir');
        T(skai8, -17.87, 0.68, 1.73, -17.66, 0.72, 1.9, 'kniga');
        reisender(g, { x: -19.2, z: 3.12, ry: PI, podest: -0.02, sitzt: true, beine: true, arme: 'unten', frau: true, oben: 0xc9a24a, hose: 0x4a3a5a, haar: 0x3a2418 }, 0.45, 'passazhirka');
        {
            const xm = -21.435, y = oben;
            const koerper = new THREE.CapsuleGeometry(0.15, 1.0, 3, 8); koerper.rotateX(PI / 2); koerper.scale(1, 0.75, 1);
            const decke = new THREE.Mesh(koerper, decke8); decke.position.set(xm, y + 0.12, 1.3); decke.userData.einzeln = true; g.add(decke);
            const kopf = new THREE.Mesh(new THREE.SphereGeometry(0.1, 12, 8), stoff(0xe0b090, 0.6)); kopf.position.set(xm, y + 0.16, 0.5); kopf.userData.einzeln = true; g.add(kopf);
            const haar = new THREE.Mesh(new THREE.SphereGeometry(0.105, 12, 8, 0, PI * 2, 0, PI * 0.55), stoff(0x3a2a1c, 0.7)); haar.position.set(xm, y + 0.165, 0.49); haar.userData.einzeln = true; g.add(haar);
            const kissen = new THREE.Mesh(new THREE.BoxGeometry(0.45, 0.1, 0.34), weiss); kissen.position.set(xm, y + 0.05, 0.42); kissen.userData.einzeln = true; g.add(kissen);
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
            boden: bodenParkett, wand: wandHell, sockel: holzDunkel, vorhang: vorhangRot, wy1: 0.9, wy2: 1.8, westOffen: true, ostOffen: false,
            fN: [19.7, 22.7].map(x => ({ x, b: 0.9 })), fS: [19.7, 22.7, 25.6].map(x => ({ x, b: 0.9 })),
            lampen: [[19.7, 1.1, 0.5], [22.7, 1.1, 0.5], [17.6, 1.7, 0.5], [18.8, GS, 0.7], [20.8, GS, 0.7], [22.8, GS, 0.7], [24.8, GS, 0.7], [26.2, GS, 0.7]],
        });
        // Läufer im Seitengang, Handlauf an der Südwand
        flaeche(laeuferRot, 18.3, 26.5, 2.55, 3.15, 0.006, 0.5, 1 / 0.6);
        T(messing, 17.4, 0.93, 3.33, 26.6, 0.97, 3.37, 'poruchen');
        // Trennwand Abteile | Seitengang (z 2,2 … 2,28) mit offenen Schiebetüren in Abteil I und II
        // Wagennummer und Klasse am Eingang (Wort «спа́льный ваго́н»; trägt den Pfeil, daher vor den anderen Flächen)
        schild('w5', 18.16, 1.95, 1.1, -1, 0, 1.2, 'hs-sv', [17.4, 1.5]);
        const DX = [19.7, 22.7];
        const flaecheDe = (id, x1, y1, z1, x2, y2, z2) => (id.startsWith('hs-') ? HS : Z)(id, x1, y1, z1, x2, y2, z2);
        const wand2 = (x1, x2, id) => { T(holzDunkel, x1, 0, 2.2, x2, 1.0, 2.28); T(wandHell, x1, 1.0, 2.2, x2, H, 2.28); flaecheDe(id, x1, 0, 2.2, x2, H, 2.28); };
        const quer = (x, id) => { T(holzDunkel, x - 0.04, 0, 0, x + 0.04, 1.0, 2.2); T(wandHell, x - 0.04, 1.0, 0, x + 0.04, H, 2.2); flaecheDe(id, x - 0.04, 0, 0, x + 0.04, H, 2.2); blocke(x - 0.04, 0, x + 0.04, 2.2); };
        wand2(18.16, 19.3, 'hs-sv'); wand2(20.1, 21.2, 'hs-sv'); wand2(21.2, 22.3, 'stena'); wand2(23.1, 27.0, 'stena');
        [DX[0], DX[1]].forEach(x => T(wandHell, x - 0.4, 2.0, 2.2, x + 0.4, H, 2.28, 'stena'));
        quer(18.2, 'hs-sv'); quer(21.2, 'stena'); quer(24.2, 'stena');
        blocke(18.16, 0, 24.24, 2.28);
        // Dienstteil im Osten: Toilettentür, Diensttür am Ostende
        T(tuerM, 25.25, 0, 2.28, 25.95, 2.0, 2.32, 'dver'); T(messing, 25.3, 0.95, 2.32, 25.38, 1.0, 2.36, 'dver');
        schild('wc', 25.6, 2.25, 2.28, 0, 1, 0.6);
        T(tuerM, 26.94, 0, 2.5, 27.0, 2.05, 3.2, 'dver'); T(messing, 26.9, 0.95, 2.55, 26.94, 1.0, 2.65, 'dver');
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
                B(holzDunkel, b, 0, 0.14, wx + s * 0.78, 0.34, 2.06);
                B(polster5, b, 0.34, 0.1, c1, 0.5, 2.1);
                B(polster5, a, 0.5, 0.1, b, 1.15, 2.1);
                HS('hs-polka', Math.min(b, c1), 0, 0.1, Math.max(b, c1), 0.5, 2.1);
                HS('hs-polka', Math.min(a, b), 0.5, 0.1, Math.max(a, b), 1.15, 2.1);
                nomer(n, b, 0.95, 1.8, -s, 0);
                ZIEL(`ziel-m5-${n}`, Q(Math.min(b, c1), 0.1, 0.1, Math.max(b, c1), 1.0, 2.1), [xc + 0.2 * s, GS]);   // vor der Tür, Blick schräg durch die Öffnung
                platzPunkt[`ziel-m5-${n}`] = new THREE.Vector3(xm, 1.15, 1.1);
            });
            // Tischchen am Fenster mit Tischdecke, Lampe, Vase, Gläsern
            T(holzMitte, xc - 0.45, 0.7, 0, xc + 0.45, 0.72, 0.45, 'stol');
            T(holzMitte, xc - 0.02, 0, 0.4, xc + 0.02, 0.7, 0.44, 'stol');
            T(skaterM, xc - 0.47, 0.72, 0, xc + 0.47, 0.735, 0.47, 'skatert');
            T(skaterM, xc - 0.47, 0.55, 0.45, xc + 0.47, 0.72, 0.47, 'skatert');
            B(messing, xc - 0.335, 0.735, 0.14, xc - 0.315, 0.9, 0.16);
            netz(new THREE.CylinderGeometry(0.06, 0.09, 0.12, 8), lampMat, xc - 0.325, 0.96, 0.15);
            Z('lampa', xc - 0.42, 0.735, 0.05, xc - 0.23, 1.03, 0.25);
            k.zylinder(0.04, 0.16, glasM, xc + 0.37, 0.735, 0.15, 8);
            netz(new THREE.SphereGeometry(0.07, 8, 6), blumen, xc + 0.37, 0.98, 0.15);
            Z('tsvety', xc + 0.3, 0.735, 0.08, xc + 0.44, 1.06, 0.22);
            k.zylinder(0.035, 0.1, glasM, xc - 0.14, 0.735, 0.2, 8); Z('stakan', xc - 0.18, 0.735, 0.16, xc - 0.1, 0.84, 0.24);
            if (ai === 1) {
                k.zylinder(0.03, 0.24, glasM, xc + 0.02, 0.735, 0.2, 8); Z('butylka', xc - 0.01, 0.735, 0.17, xc + 0.05, 0.98, 0.23);
                k.zylinder(0.09, 0.015, weiss, xc + 0.18, 0.735, 0.28, 12); Z('tarelka', xc + 0.09, 0.735, 0.19, xc + 0.27, 0.75, 0.37);
            }
            T(weiss, xc + 0.3, 0.4, 0, xc + 0.38, 0.48, 0.03, 'rozetka');
            // Spiegel, Haken, Kleiderbügel, Gepäckablage über der Tür
            T(spiegelM, xc + 0.5, 1.15, 2.18, xc + 1.0, 1.95, 2.2, 'zerkalo');
            T(messing, xc - 0.9, 1.84, 2.17, xc - 0.86, 1.88, 2.2, 'kryuchok'); T(messing, xc - 0.6, 1.84, 2.17, xc - 0.56, 1.88, 2.2, 'kryuchok');
            if (ai === 1) {
                T(holzMitte, xc - 0.8, 1.72, 2.15, xc - 0.4, 1.76, 2.17, 'veshalka');
                T(decke8, xc - 0.78, 1.1, 2.08, xc - 0.42, 1.72, 2.15, 'kurtka');
            }
            T(holzDunkel, xc - 0.5, 2.0, 1.5, xc + 0.5, 2.04, 2.2, 'bagazhnaya_polka');
            T(holzDunkel, xc - 0.5, 2.04, 1.5, xc + 0.5, 2.12, 1.54, 'bagazhnaya_polka');
            // Schiebetür (offen, an die Wand geschoben)
            T(holzDunkel, xc + 0.5, 0, 2.28, xc + 1.3, 2.0, 2.32, 'dver'); T(messing, xc + 0.52, 0.95, 2.32, xc + 0.6, 1.0, 2.36, 'dver');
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
    let nahe = true;
    const takt = setInterval(() => {
        if (!k.huelle.isConnected) { clearInterval(takt); return; }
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
            if (x >= W5.x1 + 1.2 && x <= W5.x2 && z >= 2.28) return (x >= 18.3 && x <= 26.5 && z >= 2.55 && z <= 3.15) ? 'kovyor' : 'koridor';
            return null;
        },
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
