// Flughafen in 3D – die Dinge: Gepäckstücke, Gepäckwagen, Sitzreihe, Flugzeug. Alles aus einfachen Körpern,
// keine Bilddateien. Gepäck steht mit dem Fuß auf y = 0 um den Ursprung seiner Gruppe.

export function dinge(k) {
    const { THREE, kiste, netz, stoff, fest } = k;
    const stahl = stoff(0xc2c5c9, 0.34, 1), chrom = stoff(0xe2e4e6, 0.16, 1), schwarz = stoff(0x161618, 0.55), gummi = stoff(0x1a1a1c, 0.9), dunkel = stoff(0x34373c, 0.65);
    const dunkler = (farbe, f = 0.7) => new THREE.Color(farbe).multiplyScalar(f).getHex();

    // Fasst die Netze einer Gruppe je Material zusammen (ein Gepäckstück = 2–3 Zeichenaufrufe)
    function verbinde(gruppe) {
        const sorten = new Map();
        gruppe.children.slice().forEach(n => {
            if (!n.isMesh) return;
            n.updateMatrix();
            const geo = (n.geometry.index ? n.geometry.toNonIndexed() : n.geometry.clone()).applyMatrix4(n.matrix);
            if (!sorten.has(n.material)) sorten.set(n.material, []);
            sorten.get(n.material).push(geo);
            gruppe.remove(n); n.geometry.dispose();
        });
        sorten.forEach((geos, mat) => {
            const ganz = new THREE.BufferGeometry();
            [['position', 3], ['normal', 3], ['uv', 2]].forEach(([name, je]) => {
                const alle = new Float32Array(geos.reduce((sum, x) => sum + x.attributes[name].array.length, 0));
                let ab = 0;
                geos.forEach(x => { alle.set(x.attributes[name].array, ab); ab += x.attributes[name].array.length; });
                ganz.setAttribute(name, new THREE.BufferAttribute(alle, je));
            });
            geos.forEach(x => x.dispose());
            netz(ganz, mat, 0, 0, 0, gruppe);
        });
        return gruppe;
    }

    // ------------------------------------------------------------------ Gepäck
    // Jede Funktion gibt { g, w, h, d } zurück (Breite, Höhe, Tiefe im Stand)
    function koffer(farbe, gross, eltern = fest) {
        const w = gross ? 0.5 : 0.4, h = gross ? 0.74 : 0.56, d = gross ? 0.29 : 0.23;
        const g = new THREE.Group(); eltern.add(g);
        const m = stoff(farbe, 0.42), rille = stoff(dunkler(farbe), 0.5);
        kiste(w, h, d, m, 0, 0.05, 0, g);
        [-0.3, 0, 0.3].forEach(f => kiste(0.035, h - 0.1, d + 0.014, rille, f * w, 0.1, 0, g));
        kiste(w + 0.012, 0.03, d + 0.012, rille, 0, 0.05 + h * 0.5, 0, g);            // Reißverschluss rundum
        [-0.07, 0.07].forEach(x => kiste(0.014, 0.05, 0.02, schwarz, x, 0.05 + h, 0, g));
        kiste(0.17, 0.018, 0.03, schwarz, 0, 0.1 + h, 0, g);
        [-1, 1].forEach(s => { const r = netz(new THREE.CylinderGeometry(0.035, 0.035, 0.04, 10), gummi, s * (w / 2 - 0.06), 0.035, 0, g); r.rotation.x = Math.PI / 2; });
        verbinde(g);
        return { g, w, h: h + 0.12, d };
    }
    function tasche(farbe, gross, eltern = fest) {
        const l = gross ? 0.62 : 0.46, r = gross ? 0.19 : 0.15, hoch = r * 1.7;
        const g = new THREE.Group(); eltern.add(g);
        const m = stoff(farbe, 0.75), band = stoff(dunkler(farbe, 0.6), 0.7);
        const koerper = new THREE.CapsuleGeometry(r, l - 2 * r, 6, 14); koerper.rotateZ(Math.PI / 2); koerper.scale(1, 0.85, 1);
        netz(koerper, m, 0, hoch / 2, 0, g);
        [-1, 1].forEach(s => {
            const ring = new THREE.CylinderGeometry(r * 1.015, r * 1.015, 0.035, 14, 1, true); ring.rotateZ(Math.PI / 2); ring.scale(1, 0.85, 1);
            netz(ring, band, s * l * 0.22, hoch / 2, 0, g);
            const griff = netz(new THREE.TorusGeometry(l * 0.2, 0.012, 6, 14, Math.PI), band, 0, hoch - 0.03, s * 0.05, g);
            griff.rotation.x = s * 0.25;
        });
        verbinde(g);
        return { g, w: l, h: hoch + 0.14, d: 2 * r };
    }
    function rucksack(farbe, gross, eltern = fest) {
        const r = gross ? 0.2 : 0.16, hoch = gross ? 0.54 : 0.42;
        const g = new THREE.Group(); eltern.add(g);
        const m = stoff(farbe, 0.8), fach = stoff(dunkler(farbe), 0.8);
        const koerper = new THREE.CapsuleGeometry(r, hoch - 2 * r, 6, 14); koerper.scale(1, 1, 0.72);
        netz(koerper, m, 0, hoch / 2, 0, g);
        const vorn = new THREE.SphereGeometry(r * 0.66, 12, 10); vorn.scale(1, 0.8, 0.5);
        netz(vorn, fach, 0, hoch * 0.36, r * 0.7, g);
        kiste(r * 1.3, 0.02, 0.02, fach, 0, hoch * 0.68, r * 0.71, g);
        const schlaufe = netz(new THREE.TorusGeometry(0.035, 0.009, 6, 12), dunkel, 0, hoch + 0.02, 0, g); schlaufe.rotation.y = Math.PI / 2;
        [-0.075, 0.075].forEach(x => kiste(0.045, hoch * 0.72, 0.02, dunkel, x, hoch * 0.14, -r * 0.74, g));
        verbinde(g);
        return { g, w: 2 * r, h: hoch + 0.05, d: r * 1.5 };
    }
    function karton(eltern = fest) {
        const g = new THREE.Group(); eltern.add(g);
        kiste(0.52, 0.36, 0.4, stoff(0xb98a56, 0.85), 0, 0, 0, g);
        kiste(0.524, 0.364, 0.06, stoff(0xd9c9a0, 0.5), 0, 0, 0, g);
        kiste(0.2, 0.002, 0.14, stoff(0xf4f4f0, 0.6), 0.1, 0.362, 0.1, g);
        verbinde(g);
        return { g, w: 0.52, h: 0.37, d: 0.4 };
    }

    // ------------------------------------------------------------------ Gepäckwagen (Ladefläche nach −z, Griff bei +z)
    const blau = stoff(0x2b6f9e, 0.45), gelb = stoff(0xf2c14e, 0.5);
    function wagen(x, z, ry, eltern = fest) {
        const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; eltern.add(g);
        kiste(0.56, 0.03, 0.82, stahl, 0, 0.2, -0.04, g);
        kiste(0.56, 0.09, 0.03, stahl, 0, 0.2, -0.45, g);
        [-0.26, 0.26].forEach(bx => { kiste(0.03, 0.88, 0.03, stahl, bx, 0.2, 0.38, g); kiste(0.03, 0.03, 0.8, stahl, bx, 0.17, -0.04, g); });
        kiste(0.5, 0.3, 0.014, gelb, 0, 0.56, 0.38, g);
        kiste(0.52, 0.02, 0.2, stahl, 0, 0.94, 0.29, g);
        kiste(0.52, 0.1, 0.014, stahl, 0, 0.94, 0.19, g);
        const griff = netz(new THREE.CylinderGeometry(0.02, 0.02, 0.6, 10), blau, 0, 1.07, 0.42, g); griff.rotation.z = Math.PI / 2;
        [-0.27, 0.27].forEach(bx => kiste(0.025, 0.025, 0.08, stahl, bx, 1.06, 0.38, g));
        [[-0.24, 0.36], [0.24, 0.36], [0, -0.4]].forEach(([bx, bz]) => {
            const r = netz(new THREE.CylinderGeometry(0.06, 0.06, 0.035, 12), gummi, bx, 0.06, bz, g); r.rotation.z = Math.PI / 2;
            kiste(0.03, 0.1, 0.03, dunkel, bx, 0.09, bz, g);
        });
        return g;
    }

    // ------------------------------------------------------------------ Sitzreihe (Blick nach −z), x1 = linkes Ende
    const sitz = stoff(0x2f3b4a, 0.6);
    function bank(x1, z, n) {
        const b = 0.58, l = n * b;
        kiste(l, 0.06, 0.08, stahl, x1 + l / 2, 0.3, z);
        [x1 + 0.2, x1 + l - 0.2].forEach(x => { kiste(0.06, 0.3, 0.06, stahl, x, 0, z); kiste(0.06, 0.03, 0.56, stahl, x, 0, z); });
        for (let i = 0; i < n; i++) {
            const x = x1 + (i + 0.5) * b;
            kiste(0.52, 0.06, 0.5, sitz, x, 0.38, z - 0.02);
            const lehne = kiste(0.52, 0.46, 0.05, sitz, x, 0.46, z + 0.25); lehne.rotation.x = 0.16;
        }
        for (let i = 0; i <= n; i++) kiste(0.04, 0.03, 0.4, chrom, x1 + i * b, 0.6, z);
        return k.quader(x1, 0, z - 0.3, x1 + l, 0.95, z + 0.34);
    }

    // ------------------------------------------------------------------ Flugzeug: Rumpf längs x, Nase nach +x; y0 = Rollfeld
    function flugzeug(cx, cz, y0) {
        const weiss = stoff(0xf7f7f5, 0.35), hellgrau = stoff(0xd9dde0, 0.4), grau = stoff(0x9ea3a8, 0.5), fenster = stoff(0x1d3040, 0.2), reifen = stoff(0x222224, 0.9);
        const R = 1.9, yc = y0 + 3.5;
        const teil = (geo, mat, x, y, z) => { const n = netz(geo, mat, cx + x, yc + y, cz + z); n.castShadow = false; return n; };
        const rumpf = new THREE.CylinderGeometry(R, R, 24, 28, 1, true); rumpf.rotateZ(Math.PI / 2);
        teil(rumpf, weiss, 0, 0, 0);
        const nase = new THREE.SphereGeometry(R, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2); nase.rotateZ(-Math.PI / 2); nase.scale(2.2, 1, 1);
        teil(nase, weiss, 12, 0, 0);
        const heck = new THREE.CylinderGeometry(0.42, R, 9, 28, 1, true); heck.rotateZ(Math.PI / 2);
        teil(heck, weiss, -16.5, 0.38, 0).rotation.z = -0.085;
        teil(new THREE.SphereGeometry(0.42, 12, 8), weiss, -21, 0.76, 0);
        // Fensterreihe und blauer Streifen auf der Seite zur Halle, Cockpit
        for (let x = -10.4; x <= 10.2; x += 0.72) teil(new THREE.BoxGeometry(0.3, 0.4, 0.1), fenster, x, 0.42, R - 0.075);
        teil(new THREE.BoxGeometry(27, 0.3, 0.1), blau, -1, -0.32, R - 0.07);
        [-9.2, 9.6].forEach(x => teil(new THREE.BoxGeometry(0.85, 1.9, 0.06), hellgrau, x, 0.1, R - 0.06));
        teil(new THREE.BoxGeometry(1.0, 0.5, 3.24), fenster, 13.75, 0.62, 0);
        // Seitenleitwerk (blau, mit Namen), Höhenleitwerk
        const flosse = new THREE.Shape();
        [[-13.5, 1.5], [-19.6, 1.2], [-21.2, 7.6], [-19.2, 7.6]].forEach(([x, y], i) => (i ? flosse.lineTo(x, y) : flosse.moveTo(x, y)));
        const fl = new THREE.ExtrudeGeometry(flosse, { depth: 0.3, bevelEnabled: false }); fl.translate(0, 0, -0.15);
        teil(fl, blau, 0, 0, 0);
        const name = k.bild('aer-leitwerk', 512, 220, (c) => {
            c.fillStyle = '#2b6f9e'; c.fillRect(0, 0, 512, 220);
            c.fillStyle = '#ffffff'; c.font = '800 120px Manrope'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('ГОРОД', 256, 116);
        });
        const schrift = teil(new THREE.PlaneGeometry(2.7, 1.16), new THREE.MeshStandardMaterial({ map: name, roughness: 0.4 }), -18.8, 4.8, 0.16);
        schrift.receiveShadow = false;
        [-1, 1].forEach(s => {
            const hl = teil(new THREE.BoxGeometry(3.0, 0.18, 5.6), weiss, -19.2, 0.9, s * 3.1); hl.rotation.y = -s * 0.4;
            // Tragfläche: die Wurzel sitzt am Rumpf, die Spitze liegt weiter hinten
            const fl2 = teil(new THREE.BoxGeometry(4.4, 0.32, 15), hellgrau, -2.06, -1.05, s * 7.85); fl2.rotation.y = -s * 0.42; fl2.rotation.x = s * 0.05;
            const tw = new THREE.CylinderGeometry(0.95, 0.85, 3.6, 20); tw.rotateZ(Math.PI / 2);
            teil(tw, weiss, 0.1, -2.25, s * 5.3);
            const ein = new THREE.CylinderGeometry(0.8, 0.8, 0.1, 20); ein.rotateZ(Math.PI / 2);
            teil(ein, fenster, 1.88, -2.25, s * 5.3);
            teil(new THREE.BoxGeometry(2.2, 0.7, 0.25), hellgrau, -0.3, -1.45, s * 5.3);
            // Hauptfahrwerk
            teil(new THREE.BoxGeometry(0.2, 1.9, 0.2), grau, -1.8, -2.5, s * 2.4);
            [-0.3, 0.3].forEach(dz => { const rad = new THREE.CylinderGeometry(0.55, 0.55, 0.32, 16); rad.rotateX(Math.PI / 2); teil(rad, reifen, -1.8, -3.5 + 0.55, s * 2.4 + dz); });
        });
        teil(new THREE.BoxGeometry(0.16, 1.9, 0.16), grau, 9.5, -2.5, 0);
        [-0.2, 0.2].forEach(dz => { const rad = new THREE.CylinderGeometry(0.42, 0.42, 0.22, 16); rad.rotateX(Math.PI / 2); teil(rad, reifen, 9.5, -3.5 + 0.42, dz); });
        return [k.quader(cx - 16, yc - 2.1, cz - 2.2, cx + 16.2, yc + 2.1, cz + 2.2), k.quader(cx - 21.4, yc + 1.2, cz - 3, cx - 13.6, yc + 7.7, cz + 3)];
    }

    return { koffer, tasche, rucksack, karton, wagen, bank, flugzeug, verbinde, stoffe: { stahl, chrom, schwarz, gummi, dunkel, blau, gelb } };
}
