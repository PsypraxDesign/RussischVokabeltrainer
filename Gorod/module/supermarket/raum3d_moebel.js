// Supermarkt in 3D – die Einrichtung. Gebäude und Möbel stehen im Blender-Modell (werkzeuge/markt_blender/LIESMICH.md, Lagen dort verbindlich).
// Hier nur, was beweglich, durchsichtig oder leuchtend beschriftet ist (Glas, Kassenband, Anzeigen, Einkaufswagen, Körbe, Menschen), dazu die
// Hindernisse und die Fächer für die Ware (Anfang der Vorderkante, Länge, Richtung).

import { leute } from '/static/raum3d_leute.js';

export function moebel(k, W) {
    const { THREE, kiste, netz, stoff, fest } = k;
    const chrom = stoff(0xe2e4e6, 0.16, 1), schwarz = stoff(0x161618, 0.55), gummi = stoff(0x1a1a1c, 0.9), grau = stoff(0x8f949a, 0.5, 0.25);
    const rot = stoff(0xb8372c, 0.45), gruen = stoff(0x2f6b4f, 0.5);
    const glas = new THREE.MeshBasicMaterial({ color: 0xf2fbff, transparent: true, opacity: 0.12, depthWrite: false });
    const scheibe = (geo, x, y, z, rx = 0) => { const n = netz(geo, glas, x, y, z); n.rotation.x = rx; n.castShadow = false; n.userData.einzeln = true; return n; };

    // ------------------------------------------------------------------ Gondelregal (zwei Seiten, Kopf nach Süden)
    const EBENEN = [0.14, 0.5, 0.85, 1.19, 1.51];
    function gondel(x, z1, z2) {
        const L = z2 - z1, west = [], ost = [], kopf = [];
        EBENEN.forEach((y) => {
            west.push({ o: [x - 0.5, y, z1 + 0.03], lang: L - 0.06, entlang: [0, 1], hinein: [1, 0], tiefe: 0.42 });
            ost.push({ o: [x + 0.5, y, z2 - 0.03], lang: L - 0.06, entlang: [0, -1], hinein: [-1, 0], tiefe: 0.42 });
            kopf.push({ o: [x - 0.46, y, z2 + 0.49], lang: 0.92, entlang: [1, 0], hinein: [0, -1], tiefe: 0.4 });
        });
        k.hindernis(x - 0.52, z1 - 0.04, x + 0.52, z2 + 0.52);
        return { west, ost, kopf, x, z1, z2 };
    }
    // ------------------------------------------------------------------ Kühlregal an der Nordwand
    const KUEHL = [[0.36, 0.62], [0.72, 0.5], [1.05, 0.46], [1.36, 0.42], [1.66, 0.38]];      // Höhe, Tiefe je Boden
    function kuehlregal(x1, x2, zw) {
        const L = x2 - x1;
        k.hindernis(x1 - 0.02, zw, x2 + 0.02, zw + 0.88);
        return { faecher: KUEHL.map(([y, t]) => ({ o: [x1 + 0.04, y, zw + 0.05 + t], lang: L - 0.08, entlang: [1, 0], hinein: [0, -1], tiefe: t - 0.04 })), x1, x2, zw };
    }
    // ------------------------------------------------------------------ Tiefkühltruhe: Schiebedeckel aus Glas
    function truhe(x1, x2, z1, z2) {
        scheibe(new THREE.BoxGeometry(x2 - x1 - 0.1, 0.008, z2 - z1 - 0.1), (x1 + x2) / 2, 0.795, (z1 + z2) / 2);
        k.hindernis(x1, z1, x2, z2);
        return { x1, x2, z1, z2, boden: 0.39 };
    }
    const lage = (x, y, z, ry, neig) => { const o = new THREE.Object3D(); o.position.set(x, y, z); o.rotation.set(neig, ry, 0, 'YXZ'); o.updateMatrix(); return o.matrix.clone(); };

    // ------------------------------------------------------------------ Obst- und Gemüseregal an der Westwand
    // plaetze: [{ z, stufe (0 unten, 1 oben), sorte, name, opt }] – jede Kiste 1 m breit; Kisten und Schilder stehen im Modell
    function obstregal(xw, z1, z2, plaetze) {
        k.hindernis(xw, z1, xw + 1.0, z2);
        return plaetze.map(p => {
            const oben = p.stufe === 1, x = xw + (oben ? 0.36 : 0.66), y = oben ? 1.02 : 0.5;
            if (p.sorte) W.haufen(p.sorte, lage(x, y, p.z, Math.PI / 2, oben ? 0.42 : 0.2), 0.9, 0.52, p.opt || {});
            return { ...p, x, y };
        });
    }
    // ------------------------------------------------------------------ Brotstand (schräge Böden, nach Süden)
    function brotstand(x1, x2, z) {
        k.hindernis(x1, z, x2, z + 0.62);
        return [0.42, 0.82, 1.2].map(y => ({ y: y + 0.02, z: z + 0.31, x1: x1 + 0.08, x2: x2 - 0.08 }));
    }
    // ------------------------------------------------------------------ Theke für Käse und Wurst: Glas der Auslage
    function theke(x1, x2, zv) {            // zv = Vorderkante
        const L = x2 - x1, xm = (x1 + x2) / 2, zh = zv - 1.0;
        scheibe(new THREE.BoxGeometry(L - 0.02, 0.5, 0.008), xm, 1.08, zv - 0.1, -0.26);
        scheibe(new THREE.BoxGeometry(L - 0.02, 0.008, 0.32), xm, 1.3, zv - 0.31);
        k.hindernis(x1 - 0.4, zh - 1.6, x2 + 0.4, zv);
        return { x1, x2, zv, zh, deckY: 0.89, deckNeig: 0.1 };
    }
    function waage(x, y, z) {                // nur die Anzeige zum Kunden
        const bildschirm = k.bild('sup-waage', 256, 128, (c) => {
            c.fillStyle = '#0c1410'; c.fillRect(0, 0, 256, 128);
            c.fillStyle = '#6fe08a'; c.font = '700 44px Manrope'; c.textAlign = 'right'; c.textBaseline = 'middle';
            c.fillText('0,200', 196, 40); c.font = '700 20px Manrope'; c.fillText('кг', 240, 46);
            c.font = '700 34px Manrope'; c.fillText('240,00', 196, 96); c.font = '700 20px Manrope'; c.fillText('₽', 236, 100);
            c.textAlign = 'left'; c.font = '600 13px Manrope'; c.fillStyle = '#4a9a5e'; c.fillText('МАССА', 12, 22); c.fillText('СТОИМОСТЬ', 12, 78);
        });
        netz(new THREE.PlaneGeometry(0.2, 0.1), new THREE.MeshBasicMaterial({ map: bildschirm }), x + 0.1, y + 0.425, z - 0.078).castShadow = false;
    }

    // ------------------------------------------------------------------ Kasse: Band, Scannerlicht, Anzeige, Nummernleuchte
    function kasse(x1, x2, z1, z2, offen) {        // Kunde geht westlich vorbei (x < x1), die Kasse sitzt östlich
        const w = x2 - x1, xm = (x1 + x2) / 2, L = z2 - z1, bandLang = L * 0.5;
        const bandBild = k.bild('sup-band', 64, 64, (c) => {
            c.fillStyle = '#1d1d20'; c.fillRect(0, 0, 64, 64);
            c.fillStyle = '#2a2a2e'; for (let y = 0; y < 64; y += 8) c.fillRect(0, y, 64, 1.5);
        }, { kacheln: [1, bandLang / 0.3] });
        const band = netz(new THREE.BoxGeometry(w - 0.16, 0.012, bandLang), new THREE.MeshStandardMaterial({ map: bandBild, roughness: 0.85 }), xm, 0.882, z1 + 0.1 + bandLang / 2);
        band.castShadow = false; band.userData.einzeln = true;
        const zs = z1 + 0.1 + bandLang + 0.3;
        const laser = netz(new THREE.BoxGeometry(0.3, 0.004, 0.02), new THREE.MeshBasicMaterial({ color: new THREE.Color(3, 0.15, 0.1) }), xm, 0.889, zs);
        laser.castShadow = false; laser.userData.einzeln = true;
        const zp = (zs + 0.25 + z2) / 2;
        const anzeigeBild = k.bild('sup-kasse-' + (offen ? 'an' : 'aus'), 256, 128, (c) => {
            c.fillStyle = '#0c1410'; c.fillRect(0, 0, 256, 128);
            if (!offen) return;
            c.fillStyle = '#6fe08a'; c.font = '700 26px Manrope'; c.textAlign = 'left'; c.textBaseline = 'middle';
            c.fillText('ИТОГО', 16, 40); c.textAlign = 'right'; c.font = '700 46px Manrope'; c.fillText('0,00 ₽', 240, 88);
        });
        const anzeige = netz(new THREE.PlaneGeometry(0.32, 0.16), new THREE.MeshBasicMaterial({ map: anzeigeBild }), x2 - 0.081, 1.43, zs + 0.5);
        anzeige.rotation.y = -Math.PI / 2; anzeige.castShadow = false;
        netz(new THREE.BoxGeometry(0.24, 0.24, 0.06), new THREE.MeshBasicMaterial({ color: offen ? new THREE.Color(0.25, 1.5, 0.5) : new THREE.Color(1.4, 0.16, 0.12) }), x2 - 0.08, 2.24, z1 + 0.12).castShadow = false;
        const kram = [0.36, 0.56, 0.74].map(y => ({ o: [x1 - 0.14, y + 0.015, z1 + 0.25], lang: bandLang - 0.3, entlang: [0, 1], hinein: [1, 0], tiefe: 0.12 }));
        return { band, bandBild, laser, zs, zp, x1, x2, z1, z2, kram, y: 0.888 };
    }
    const tueten = (x, z) => k.quader(x - 0.24, 0.42, z - 0.16, x + 0.2, 0.94, z + 0.26);

    // ------------------------------------------------------------------ Einkaufswagen und Körbe
    const gitterBild = k.bild('sup-gitter', 64, 64, (c) => {
        c.clearRect(0, 0, 64, 64);
        c.strokeStyle = '#ffffff'; c.lineWidth = 14;
        c.strokeRect(0, 0, 64, 64);
    }, { kacheln: [1, 1] });
    gitterBild.generateMipmaps = false; gitterBild.minFilter = THREE.LinearFilter;      // sonst zerfällt das Gitter in der Ferne zu Punkten
    const gitter = new THREE.MeshStandardMaterial({ map: gitterBild, alphaTest: 0.35, roughness: 0.2, metalness: 1, color: 0xe6e8ea, side: THREE.DoubleSide });
    const gitterRot = new THREE.MeshStandardMaterial({ map: gitterBild, alphaTest: 0.35, roughness: 0.4, color: 0xd0342c, side: THREE.DoubleSide });
    // Viereck aus vier Ecken, das Gitterbild in Maschen der Weite m gekachelt
    function wand(a, b, c2, d, m = 0.045) {
        const lu = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]) / m, lv = Math.hypot(d[0] - a[0], d[1] - a[1], d[2] - a[2]) / m;
        return W.ausFlaechen([[[a, b, c2, d], [[0, 0], [lu, 0], [lu, lv], [0, lv]]]]);
    }
    function korbForm(wo, lo, wu, lu, h, m) {       // offener Korb: oben wo × lo, unten wu × lu
        const o = (sx, sz) => [sx * wo / 2, h, sz * lo / 2], u = (sx, sz) => [sx * wu / 2, 0, sz * lu / 2];
        return W.vereine([
            wand(u(-1, 1), u(1, 1), o(1, 1), o(-1, 1), m), wand(u(1, -1), u(-1, -1), o(-1, -1), o(1, -1), m),
            wand(u(1, 1), u(1, -1), o(1, -1), o(1, 1), m), wand(u(-1, -1), u(-1, 1), o(-1, 1), o(-1, -1), m),
            wand(u(-1, -1), u(1, -1), u(1, 1), u(-1, 1), m),
        ]);
    }
    const wagenKorb = korbForm(0.56, 0.9, 0.44, 0.7, 0.46, 0.05);
    function wagen(x, z, ry, eltern = fest) {
        const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; eltern.add(g);
        const kb = netz(wagenKorb, gitter, 0, 0.52, 0, g);
        // Rand oben, Gestell, Griff
        [[0.56, 0.02, 0, 0.45], [0.56, 0.02, 0, -0.45]].forEach(([bw, bd, bx, bz]) => kiste(bw, 0.02, bd, chrom, bx, 0.97, bz, g));
        [-0.28, 0.28].forEach(bx => kiste(0.02, 0.02, 0.9, chrom, bx, 0.97, 0, g));
        [-0.2, 0.2].forEach(bx => { kiste(0.025, 0.025, 0.86, chrom, bx, 0.17, 0.02, g); const st2 = kiste(0.025, 0.42, 0.025, chrom, bx, 0.17, -0.36, g); st2.rotation.x = 0.25; });
        kiste(0.44, 0.02, 0.025, chrom, 0, 0.2, 0.4, g);
        [-0.26, 0.26].forEach(bx => { const st2 = kiste(0.022, 0.2, 0.022, chrom, bx, 0.95, -0.5, g); st2.rotation.x = 0.5; });
        const griff = netz(new THREE.CylinderGeometry(0.018, 0.018, 0.6, 10), rot, 0, 1.11, -0.555, g); griff.rotation.z = Math.PI / 2;
        [[-0.2, 0.38], [0.2, 0.38], [-0.2, -0.38], [0.2, -0.38]].forEach(([bx, bz]) => {
            const r = netz(new THREE.CylinderGeometry(0.055, 0.055, 0.03, 12), gummi, bx, 0.055, bz, g); r.rotation.z = Math.PI / 2;
            kiste(0.03, 0.08, 0.03, grau, bx, 0.09, bz, g);
        });
        return { g, kb };
    }
    const tragKorb = korbForm(0.3, 0.44, 0.24, 0.36, 0.2, 0.03);
    function korb(x, y, z, ry = 0, eltern = fest, einzeln = false) {
        const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; eltern.add(g);
        if (einzeln) g.userData.einzeln = true;
        netz(tragKorb, gitterRot, 0, 0, 0, g);
        [[0.31, 0.022, 0, 0.225], [0.31, 0.022, 0, -0.225]].forEach(([bw, bd, bx, bz]) => kiste(bw, 0.022, bd, rot, bx, 0.19, bz, g));
        [-0.155, 0.155].forEach(bx => kiste(0.022, 0.022, 0.47, rot, bx, 0.19, 0, g));
        kiste(0.25, 0.012, 0.37, rot, 0, 0, 0, g);
        return g;
    }
    function korbstapel(x, z, n = 7) {         // der Sockel (0,1 m hoch) steht im Modell
        for (let i = 0; i < n; i++) korb(x, 0.1 + i * 0.075, z);
        [-0.07, 0.07].forEach(d => { const b = netz(new THREE.TorusGeometry(0.11, 0.008, 6, 14, Math.PI), schwarz, x, 0.3 + (n - 1) * 0.075, z + d); b.rotation.x = d > 0 ? 0.9 : -0.9; });
        return k.quader(x - 0.2, 0, z - 0.27, x + 0.2, 0.36 + (n - 1) * 0.075, z + 0.27);
    }

    // Menschen: gemeinsam mit den anderen 3D-Räumen (static/raum3d_leute.js)
    const { mensch, schaut } = leute(k);
    return { gondel, kuehlregal, truhe, obstregal, brotstand, theke, waage, kasse, tueten, wagen, korb, korbstapel, mensch, schaut, lage };
}
