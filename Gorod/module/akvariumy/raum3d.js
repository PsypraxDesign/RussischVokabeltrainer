// Aquaristikabteilung in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/akvariumy.py). Hier schwimmen die Tiere:
// je Art eine gemeinsame Form mit Farben je Eckpunkt, selbstleuchtend, ohne Licht und Schatten. Die Schwimmräume passen zu BECKEN im Blender-Skript.
import { zimmer } from '/static/raum3d_zimmer.js';

const UNTEN = 0.91, BECKEN = [[0.33, 1.52], [1.73, 2.92], [3.13, 4.32], [4.53, 5.72]];

const z = zimmer('akvariumy', (k, { THREE }) => {
    const farbe = new THREE.Color();
    // Teile [Geometrie, Farbe | (x, y) → Farbe] zu einer Form zusammenfügen
    function form(teile) {
        const P = [], C = [];
        teile.forEach(([geo, f]) => {
            const g = geo.index ? geo.toNonIndexed() : geo, p = g.attributes.position;
            for (let i = 0; i < p.count; i++) {
                const x = p.getX(i), y = p.getY(i), zz = p.getZ(i);
                farbe.set(typeof f === 'function' ? f(x, y) : f);
                const s = 0.82 + 0.34 * Math.max(-0.5, Math.min(0.5, y * 14));          // oben heller als unten
                P.push(x, y, zz); C.push(farbe.r * s, farbe.g * s, farbe.b * s);
            }
            if (g !== geo) g.dispose(); geo.dispose();
        });
        const g = new THREE.BufferGeometry();
        g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3));
        k.entsorge(g);
        return g;
    }
    const kugel = (sx, sy, sz, x = 0, y = 0, zz = 0, n = 10) => new THREE.SphereGeometry(1, n, Math.max(6, n - 3)).scale(sx, sy, sz).translate(x, y, zz);
    const flosse = (ecken) => { const g = new THREE.BufferGeometry(), p = []; for (let i = 1; i < ecken.length - 1; i++) p.push(ecken[0], ecken[i], ecken[i + 1]); g.setAttribute('position', new THREE.Float32BufferAttribute(p.flatMap(([x, y]) => [x, y, 0]), 3)); return g; };
    const augen = (x, y, zz, r) => [[kugel(r, r, r, x, y, zz, 8), '#ffffff'], [kugel(r, r, r, x, y, -zz, 8), '#ffffff'], [kugel(r * 0.55, r * 0.55, r * 0.55, x + r * 0.2, y, zz + r * 0.7, 6), '#111111'], [kugel(r * 0.55, r * 0.55, r * 0.55, x + r * 0.2, y, -zz - r * 0.7, 6), '#111111']];
    // Fische schauen nach +x, Länge 1 = l Meter
    const fisch = (l, h, koerper, schwanz, breit = 0.28) => [[kugel(l * 0.5, l * h, l * h * breit * 2, 0, 0, 0, 14), koerper], [flosse([[-l * 0.42, 0], [-l * 0.82, l * h * 1.2], [-l * 0.7, 0], [-l * 0.82, -l * h * 1.2]]), schwanz],
        [flosse([[-l * 0.18, l * h * 0.85], [-l * 0.14, l * h * 1.6], [l * 0.18, l * h * 0.85]]), schwanz], ...augen(l * 0.33, l * h * 0.2, l * h * breit * 1.55, l * 0.06)];
    const FORMEN = {
        zolotaya: () => fisch(0.17, 0.34, (x, y) => y > 0.012 ? '#ff7a14' : '#ffb41e', '#ffc23c', 0.34),
        gupi: () => [...fisch(0.085, 0.24, (x) => x < -0.008 ? '#3f8cff' : '#d9d2c0', '#ff7a2a'), [flosse([[-0.03, 0], [-0.085, 0.038], [-0.092, 0], [-0.085, -0.038]]), (x, y) => y > 0 ? '#ff4a6a' : '#ffb020']],
        neon: () => [[kugel(0.034, 0.0105, 0.007, 0, 0, 0, 12), (x, y) => y > 0.002 ? '#28d8ff' : x < 0.004 ? '#ff3048' : '#c8ccd0'], [flosse([[-0.03, 0], [-0.048, 0.012], [-0.044, 0], [-0.048, -0.012]]), '#dfe8f0'], ...augen(0.022, 0.002, 0.0055, 0.004)],
        skalyariya: () => { const streif = (x) => Math.abs(((x + 0.2) * 30) % 2 - 1) < 0.35 ? '#26262c' : '#e8e4d4'; return [[kugel(0.052, 0.058, 0.012, 0, 0, 0, 16), streif], [flosse([[-0.03, 0.045], [-0.075, 0.14], [0.012, 0.055]]), streif], [flosse([[-0.03, -0.045], [-0.075, -0.14], [0.012, -0.055]]), streif], [flosse([[-0.045, 0], [-0.085, 0.035], [-0.085, -0.035]]), '#d8d0b8'], ...augen(0.033, 0.012, 0.0095, 0.007)]; },
        som: () => [[kugel(0.075, 0.026, 0.03, 0, 0, 0, 14), (x, y) => y > 0 ? '#6a5236' : '#b49a70'], [flosse([[-0.065, 0], [-0.11, 0.028], [-0.105, -0.012]]), '#6a5236'], [flosse([[-0.02, 0.022], [0.005, 0.06], [0.022, 0.022]]), '#5a442c'],
            ...[[0.022, -0.012], [0.02, -0.03], [-0.022, -0.012], [-0.02, -0.03]].map(([zz, y]) => [new THREE.CylinderGeometry(0.0022, 0.0012, 0.05, 5).rotateZ(-1.2).translate(0.09, y * 0.7, zz * 0.8), '#d8c49a']), ...augen(0.045, 0.014, 0.022, 0.007)],
        kloun: () => fisch(0.12, 0.3, (x) => Math.abs(x - 0.02) < 0.009 || Math.abs(x + 0.031) < 0.008 ? '#ffffff' : '#ff6a10', '#ff6a10', 0.34),
        krevetka: () => [...[[0.028, 0, 0.012], [0.012, 0.006, 0.013], [-0.004, 0.006, 0.0115], [-0.018, 0.001, 0.01], [-0.029, -0.008, 0.008]].map(([x, y, r]) => [kugel(r * 1.2, r, r * 0.8, x, y, 0, 8), '#f0483a']),
            [flosse([[-0.033, -0.012], [-0.05, -0.012], [-0.044, -0.028]]), '#ff8a70'], ...[0.006, -0.006].map(zz => [new THREE.CylinderGeometry(0.0012, 0.0008, 0.05, 4).rotateZ(-0.9).translate(0.056, 0.022, zz), '#ff8a70']),
            ...[0.02, 0.006, -0.008].map(x => [new THREE.CylinderGeometry(0.0015, 0.0012, 0.018, 4).rotateZ(0.3).translate(x, -0.015, 0), '#ff8a70']), ...augen(0.036, 0.006, 0.008, 0.0042)],
        ulitka: () => [[kugel(0.03, 0.03, 0.016, -0.004, 0.012, 0, 12), (x, y) => Math.hypot(x + 0.004, y - 0.012) % 0.012 < 0.005 ? '#8a5a22' : '#e0a83c'], [kugel(0.042, 0.01, 0.012, 0.01, -0.014, 0, 10), '#c9c2a4'],
            ...[0.005, -0.005].map(zz => [new THREE.CylinderGeometry(0.0018, 0.0018, 0.026, 5).rotateZ(-0.5).translate(0.05, 0.002, zz), '#c9c2a4'])],
        puzyrki: () => [[kugel(0.009, 0.009, 0.009, 0, 0, 0, 8), '#e8faff']],
    };
    const mat = new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide, toneMapped: false, fog: false });
    k.entsorge(mat);

    // [Wort, Becken, Anzahl, Höhe von, bis, Tiefe z von, bis, Tempo m/s, Art der Bewegung, halbe Klickgröße x, y]
    const SCHWARM = [
        ['gupi', 0, 4, 1.34, 1.57, -4.42, -4.24, 0.07, 'schwimmt', 0.07, 0.04],
        ['neon', 0, 7, 1.36, 1.55, -4.36, -4.22, 0.09, 'schwarm', 0.045, 0.022],
        ['skalyariya', 0, 1, 1.16, 1.3, -4.34, -4.3, 0.035, 'schwimmt', 0.085, 0.13],
        ['som', 0, 1, UNTEN + 0.03, UNTEN + 0.03, -4.22, -4.22, 0.018, 'grund', 0.1, 0.045],
        ['ulitka', 0, 1, 1.02, 1.18, -4.54, -4.54, 0.006, 'kriecht', 0.05, 0.045],
        ['zolotaya', 1, 3, 1.14, 1.54, -4.4, -4.22, 0.055, 'schwimmt', 0.13, 0.065],
        ['kloun', 2, 2, 1.18, 1.52, -4.38, -4.24, 0.06, 'schwimmt', 0.09, 0.045],
        ['krevetka', 3, 4, UNTEN + 0.04, 1.3, -4.3, -4.2, 0.03, 'huepft', 0.055, 0.035],
        ['puzyrki', 0, 3, UNTEN, 1.62, -4.5, -4.5, 0.11, 'steigt', 0.02, 0.02],
        ['puzyrki', 1, 4, UNTEN, 1.62, -4.5, -4.5, 0.12, 'steigt', 0.02, 0.02],
        ['puzyrki', 2, 3, UNTEN, 1.62, -4.52, -4.52, 0.1, 'steigt', 0.02, 0.02],
    ];
    const worte = new Set((k.inhalt.woerter || []).map(w => w.id)), ziele = new Set(Object.keys((k.inhalt.auftrag || {}).ziele || {}));
    let saat = 41; const r = (a, b) => { saat = (saat * 16807) % 2147483647; return a + (b - a) * saat / 2147483647; };
    const tiere = [], geo = {};
    SCHWARM.forEach(([wort, b, n, y1, y2, z1, z2, v, art, hx, hy]) => {
        const [bx1, bx2] = BECKEN[b], x1 = bx1 + hx, x2 = bx2 - hx, g = geo[wort] || (geo[wort] = form(FORMEN[wort]()));
        const von = [(bx1 + bx2) / 2, -3.0];
        for (let i = 0; i < n; i++) {
            const m = new THREE.Mesh(g, mat);
            m.userData.einzeln = true; m.castShadow = false; k.szene.add(m);
            const t = { m, art, x1, x2, y1, y2, z: z1 + (z2 - z1) * (n > 1 ? i / (n - 1) : 0.5), v: v * r(0.8, 1.25), x: r(x1, x2), y: r(y1, y2), r: r(0, 1) < 0.5 ? -1 : 1, p: r(0, 6.3), hx, hy, box: k.quader(0, 0, 0, 0.01, 0.01, 0.01) };
            if (art === 'schwarm') { t.versatz = (i % 4) * 0.072 + r(0, 0.02); t.y = 1.38 + (i % 3) * 0.065 + r(0, 0.02); t.v = v; t.r = 1; }
            if (art === 'steigt') t.x = bx1 + (bx2 - bx1) * (b === 2 ? 0.88 : 0.08) + r(-0.015, 0.015);
            if (art === 'kriecht') t.x = x2 - 0.05;
            tiere.push(t);
            if (worte.has(wort)) { k.hotspot('hs-' + wort, t.box, von); k.beweglich('hs-' + wort); k.ding('hs-' + wort, t.box); }
            else { k.zone(wort, t.box); k.ding(wort, t.box); }
            if (ziele.has('ziel-u-' + wort)) k.ziel('ziel-u-' + wort, t.box, von);
        }
    });

    let zeit = 0;
    function stelle(t, dt) {
        const { m } = t;
        if (t.art === 'steigt') {
            t.y += t.v * dt; if (t.y > t.y2) t.y = t.y1;
            m.position.set(t.x + Math.sin(zeit * 4 + t.p) * 0.008, t.y, t.z);
        } else {
            t.x += t.r * t.v * dt;
            if (t.art !== 'schwarm') { if (t.x > t.x2) { t.x = t.x2; t.r = -1; } else if (t.x < t.x1) { t.x = t.x1; t.r = 1; } }
            let x = t.x, y = t.y;
            if (t.art === 'schwarm') {                              // alle gemeinsam hin und her, jeder mit seinem Versatz
                const w = t.x2 - t.x1 - 0.27, q = (zeit * t.v / w) % 2;
                x = t.x1 + t.versatz + w * (q < 1 ? q : 2 - q); t.r = q < 1 ? 1 : -1; y = t.y + Math.sin(zeit * 1.7 + t.p) * 0.012;
            } else if (t.art === 'schwimmt') y = (t.y1 + t.y2) / 2 + (t.y2 - t.y1) / 2 * Math.sin(zeit * 0.35 + t.p);
            else if (t.art === 'huepft') y = t.y1 + Math.abs(Math.sin(zeit * 0.5 + t.p)) ** 3 * (t.y2 - t.y1) * ((t.p % 2) / 2);
            else if (t.art === 'kriecht') y = (t.y1 + t.y2) / 2 + Math.sin(zeit * 0.08 + t.p) * (t.y2 - t.y1) / 2;
            m.position.set(x, y, t.z);
            const wende = Math.min(1, dt * 6), ziel = t.r > 0 ? 0 : Math.PI;
            m.rotation.y += (ziel - m.rotation.y) * wende;
            if (t.art === 'schwimmt' || t.art === 'schwarm') { m.rotation.y += Math.sin(zeit * 9 + t.p) * 0.012; }
        }
        const p = m.position;
        t.box.min.set(p.x - t.hx, p.y - t.hy, p.z - 0.04); t.box.max.set(p.x + t.hx, p.y + t.hy, p.z + 0.04);
    }
    tiere.forEach(t => { t.m.rotation.y = t.r > 0 ? 0 : Math.PI; stelle(t, 0); });
    let rest = 0;
    k.bewege((dt) => {                                             // 30 Bilder je Sekunde reichen den Fischen
        rest += dt;
        if (rest < 1 / 31) return true;
        const s = Math.min(rest, 0.1); rest = 0; zeit += s;
        tiere.forEach(t => stelle(t, s));
        k.fordere(1);
        return true;
    });
    return {};
});
export const vorab = z.vorab;
export default z.baue;
