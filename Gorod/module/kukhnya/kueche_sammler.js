// Küche in 3D – Sammler: viele einfarbige Formen (Vertexfarben) zu EINEM Netz zusammenfassen = ein Zeichenaufruf.
// Das Gerüst (static/raum3d.js) verschmilzt nur Texturen/Einzelfarben, keine Vertexfarben – darum hier selbst.
// Fuß-Konvention wie k.kiste: box/zyl stehen mit dem Fuß auf Höhe y.

export function sammler(k, { rau = 0.75, metall = 0, eltern = null } = {}) {
    const { THREE } = k;
    const teile = [];
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), eu = new THREE.Euler(), pos = new THREE.Vector3(), sk = new THREE.Vector3(), c = new THREE.Color();
    let dreiecke = 0;

    // geo: BufferGeometry (Mitte im Ursprung), o: { ry, rx, rz, s | sx sy sz, ton (± Helligkeit) }
    function geo(g0, farbe, x = 0, y = 0, z = 0, o = {}) {
        const g = g0.index ? g0.toNonIndexed() : g0.clone();
        eu.set(o.rx || 0, o.ry || 0, o.rz || 0, 'YXZ'); q.setFromEuler(eu);
        pos.set(x, y, z); sk.set(o.sx || o.s || 1, o.sy || o.s || 1, o.sz || o.s || 1);
        g.applyMatrix4(m4.compose(pos, q, sk));
        const n = g.attributes.position.count, arr = new Float32Array(n * 3), f = 1 + (o.ton || 0);
        c.set(farbe);
        for (let i = 0; i < n; i++) { arr[i * 3] = c.r * f; arr[i * 3 + 1] = c.g * f; arr[i * 3 + 2] = c.b * f; }
        g.setAttribute('color', new THREE.BufferAttribute(arr, 3));
        g.deleteAttribute('uv');
        teile.push(g); dreiecke += n / 3;
        return g;
    }
    const box = (w, h, d, farbe, x = 0, y = 0, z = 0, o) => geo(new THREE.BoxGeometry(w, h, d), farbe, x, y + h / 2, z, o);
    const zyl = (r, h, farbe, x = 0, y = 0, z = 0, seiten = 12, rOben = r, o) => geo(new THREE.CylinderGeometry(rOben, r, h, seiten), farbe, x, y + h / 2, z, o);
    const kugel = (r, farbe, x = 0, y = 0, z = 0, o, w = 12, h = 8) => geo(new THREE.SphereGeometry(r, w, h), farbe, x, y, z, o);
    // Stab: Mitte bei (x, y, z), Achse 'x' | 'y' | 'z' (Fuß-Konvention gilt hier NICHT)
    const stab = (r, laenge, farbe, x = 0, y = 0, z = 0, achse = 'x', seiten = 8, rOben = r) =>
        geo(new THREE.CylinderGeometry(rOben, r, laenge, seiten), farbe, x, y, z, achse === 'x' ? { rz: Math.PI / 2 } : achse === 'z' ? { rx: Math.PI / 2 } : {});
    // Drehkörper: profil = [[r, y], …] von unten nach oben
    const drehkoerper = (profil, farbe, x = 0, y = 0, z = 0, seiten = 14, o) => geo(new THREE.LatheGeometry(profil.map(([r, h]) => new THREE.Vector2(r, h)), seiten), farbe, x, y, z, o);

    // Fremde Gruppe (Speisen-Modelle) einfügen: Matrizen einrechnen, Farbe aus Vertexfarbe oder Material
    const bemalt = new Map();          // Material mit Bild (Speisen, Etiketten) → Teile; behalten ihre Bildkoordinaten, je Material ein Netz
    function gruppe(gr, x = 0, y = 0, z = 0, ry = 0, s = 1) {
        const w = new THREE.Group(); w.position.set(x, y, z); w.rotation.y = ry; w.scale.setScalar(s);
        w.add(gr); w.updateMatrixWorld(true);
        gr.traverse(o => {
            if (!o.isMesh || !o.geometry.attributes.position) return;
            const g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone();
            g.applyMatrix4(o.matrixWorld);
            if (!g.attributes.normal) g.computeVertexNormals();
            const n = g.attributes.position.count, stoff = [].concat(o.material)[0];
            if (stoff && stoff.map && g.attributes.uv) {
                if (!bemalt.has(stoff)) bemalt.set(stoff, []);
                bemalt.get(stoff).push(g); dreiecke += n / 3;
                return;
            }
            if (!g.attributes.color) {
                const arr = new Float32Array(n * 3), mt = [].concat(o.material)[0];
                c.copy(mt && mt.color ? mt.color : c.set(0xcccccc));
                for (let i = 0; i < n; i++) { arr[i * 3] = c.r; arr[i * 3 + 1] = c.g; arr[i * 3 + 2] = c.b; }
                g.setAttribute('color', new THREE.BufferAttribute(arr, 3));
            }
            g.deleteAttribute('uv');
            teile.push(g); dreiecke += n / 3;
        });
        w.remove(gr);
    }

    function fertig(name) {
        const verbinde = (liste, felder) => {
            const aus = new THREE.BufferGeometry();
            felder.forEach(([nm, je]) => {
                const arr = new Float32Array(liste.reduce((s, t) => s + t.attributes[nm].count * je, 0));
                let ab = 0;
                liste.forEach(t => { const a = t.attributes[nm]; for (let i = 0; i < a.count * je; i++) arr[ab + i] = a.array[i]; ab += a.count * je; });
                aus.setAttribute(nm, new THREE.BufferAttribute(arr, je));
            });
            liste.forEach(t => t.dispose());
            return aus;
        };
        const gesamt = verbinde(teile, [['position', 3], ['normal', 3], ['color', 3]]);
        const mt = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: rau, metalness: metall });
        let netz;
        if (eltern) { netz = new THREE.Mesh(gesamt, mt); netz.castShadow = false; netz.receiveShadow = true; eltern.add(netz); }
        else netz = k.netz(gesamt, mt, 0, 0, 0);
        netz.userData.einzeln = true; netz.userData.name = name;
        bemalt.forEach((liste, stoff) => {          // hängen am Netz und verschwinden mit ihm
            const b = new THREE.Mesh(verbinde(liste, [['position', 3], ['normal', 3], ['uv', 2]]), stoff);
            b.castShadow = netz.castShadow; b.receiveShadow = true; b.userData.einzeln = true; netz.add(b);
        });
        bemalt.clear();
        return netz;
    }
    // Zeichnet in verschobener/gedrehter/skalierter Lage (Modelle, die an mehreren Stellen stehen): ry um die senkrechte Achse
    function ort(x0, y0, z0, ry0 = 0, s0 = 1) {
        const co = Math.cos(ry0), si = Math.sin(ry0);
        const P = (px, py, pz) => [x0 + (px * co + pz * si) * s0, y0 + py * s0, z0 + (-px * si + pz * co) * s0];
        const O = (o = {}) => ({ ...o, ry: (o.ry || 0) + ry0, s: undefined, sx: (o.sx || o.s || 1) * s0, sy: (o.sy || o.s || 1) * s0, sz: (o.sz || o.s || 1) * s0 });
        return {
            geo: (g, f, px, py, pz, o) => { const p = P(px, py, pz); return geo(g, f, p[0], p[1], p[2], O(o)); },
            box: (w, h, d, f, px, py, pz, o) => { const p = P(px, py, pz); return box(w * s0, h * s0, d * s0, f, p[0], p[1], p[2], { ...(o || {}), ry: ((o && o.ry) || 0) + ry0 }); },
            zyl: (r, h, f, px, py, pz, sei, ro, o) => { const p = P(px, py, pz); return zyl(r * s0, h * s0, f, p[0], p[1], p[2], sei, (ro === undefined ? r : ro) * s0, { ...(o || {}), ry: ((o && o.ry) || 0) + ry0 }); },
            stab: (r, l, f, px, py, pz, ac, sei, ro) => {
                const p = P(px, py, pz);
                const g = new THREE.CylinderGeometry((ro === undefined ? r : ro) * s0, r * s0, l * s0, sei || 8);
                const o = ac === 'x' ? { rz: Math.PI / 2 } : ac === 'z' ? { rx: Math.PI / 2 } : {};
                return geo(g, f, p[0], p[1], p[2], { ...o, ry: ry0 });
            },
            kugel: (r, f, px, py, pz, o, w, h) => { const p = P(px, py, pz); return geo(new THREE.SphereGeometry(r * s0, w || 12, h || 8), f, p[0], p[1], p[2], { ...(o || {}), ry: ((o && o.ry) || 0) + ry0 }); },
            drehkoerper: (profil, f, px, py, pz, sei, o) => { const p = P(px, py, pz); return geo(new THREE.LatheGeometry(profil.map(([r, h]) => new THREE.Vector2(r * s0, h * s0)), sei || 14), f, p[0], p[1], p[2], { ...(o || {}), ry: ((o && o.ry) || 0) + ry0 }); },
        };
    }
    return { geo, box, zyl, stab, kugel, drehkoerper, gruppe, fertig, ort, get dreiecke() { return dreiecke; } };
}
