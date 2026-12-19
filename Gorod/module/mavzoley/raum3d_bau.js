// Mausoleum in 3D – Bauhelfer: Flächen, Kisten, Zylinder, Wandstücke mit Klickfläche, Schilder.
// Alles ohne Schattenwurf (es gibt keine Sonne im Haus); gleiche Materialien werden am Ende zusammengefasst.

export function bau(k, T) {
    const { THREE, netz, stoff, quader } = k;

    // Netz ohne Schatten
    const nm = (geo, mat, x = 0, y = 0, z = 0, eltern) => {
        const n = netz(geo, mat, x, y, z, eltern);
        n.castShadow = false; n.receiveShadow = false;
        return n;
    };
    // Kiste mit Fuß auf y; Zylinder / Kegelstumpf ebenso
    const kst = (w, h, d, mat, x, y, z, eltern) => nm(new THREE.BoxGeometry(w, h, d), mat, x, y + h / 2, z, eltern);
    const zyl = (r, h, mat, x, y, z, seiten = 16, rOben = r, eltern) => nm(new THREE.CylinderGeometry(rOben, r, h, seiten), mat, x, y + h / 2, z, eltern);

    // Senkrechte Fläche: b × h, Mitte (cx, cy, cz), Blickrichtung ry (0 = +z, π = −z, π/2 = +x, −π/2 = −x).
    // Textur: eine Kachel ist tb × th Meter, senkrecht absolut ab dem Boden (y), damit Wandstücke aneinanderpassen.
    function flaeche(mat, b, h, cx, cy, cz, ry, tb = 1, th = 1, u0 = 0) {
        const g = new THREE.PlaneGeometry(b, h), uv = g.attributes.uv, v0 = (cy - h / 2) / th;
        for (let i = 0; i < uv.count; i++) uv.setXY(i, u0 + uv.getX(i) * b / tb, v0 + uv.getY(i) * h / th);
        const n = nm(g, mat, cx, cy, cz);
        n.rotation.y = ry;
        return n;
    }
    // Boden (Normale nach oben) bzw. Decke (nach unten): Rechteck x1..x2, z1..z2 bei Höhe y
    function waagrecht(mat, x1, z1, x2, z2, y, tb, th, runter = false, u0 = 0, v0 = 0) {
        const w = Math.abs(x2 - x1), d = Math.abs(z2 - z1);
        const g = new THREE.PlaneGeometry(w, d), uv = g.attributes.uv;
        const cx = (x1 + x2) / 2, cz = (z1 + z2) / 2, vz = runter ? 1 : -1;      // Welt-z = cz + vz·(lokales y)
        for (let i = 0; i < uv.count; i++) uv.setXY(i, u0 + (cx + (uv.getX(i) - 0.5) * w) / tb, v0 + (cz + vz * (uv.getY(i) - 0.5) * d) / th);
        const n = nm(g, mat, (x1 + x2) / 2, y, (z1 + z2) / 2);
        n.rotation.x = runter ? Math.PI / 2 : -Math.PI / 2;
        return n;
    }
    // Klickfläche
    const zone = (id, x1, y1, z1, x2, y2, z2, opt) => k.zone(id, quader(x1, y1, z1, x2, y2, z2), opt);
    const wort = (id, box, von) => k.hotspot(id, box, von);                 // Wort der Stufen: Klickfläche (Quader) + Standplatz

    // Wandstück in der senkrechten Ebene von (x1, z1) nach (x2, z2), Höhe y1..y2, sichtbare Seite zeigt nach (nx, nz) (Einheitsachse).
    // Meldet die Wand als Klickfläche (id, Standard 'stena'), t = Wanddicke hinter der Fläche.
    function wand(mat, tb, th, x1, z1, x2, z2, y1, y2, nx, nz, id = 'stena', t = 0.4) {
        const b = Math.hypot(x2 - x1, z2 - z1);
        if (b < 0.01 || y2 - y1 < 0.01) return null;
        const cx = (x1 + x2) / 2, cz = (z1 + z2) / 2;
        const n = flaeche(mat, b, y2 - y1, cx, (y1 + y2) / 2, cz, Math.atan2(nx, nz), tb, th, Math.min(x1, x2, z1, z2) / tb);
        const xa = Math.min(x1, x2), xb = Math.max(x1, x2), za = Math.min(z1, z2), zb = Math.max(z1, z2);
        if (id) {
            if (nz) zone(id, xa, y1, nz > 0 ? za - t : za, xb, y2, nz > 0 ? za : za + t);
            else zone(id, nx > 0 ? xa - t : xa, y1, za, nx > 0 ? xa : xa + t, y2, zb);
        }
        return n;
    }

    // Schild (Canvas-Textur) flach an einer Wand. leuchtet = ungelenkt hell (Basismaterial)
    function schild(tex, b, h, cx, cy, cz, ry, leuchtet = true, hell = 1.15) {
        const mat = leuchtet ? new THREE.MeshBasicMaterial({ map: tex, color: new THREE.Color(hell, hell, hell) }) : new THREE.MeshStandardMaterial({ map: tex, roughness: 0.5, metalness: 0.3 });
        const p = nm(new THREE.PlaneGeometry(b, h), mat, cx, cy, cz);
        p.rotation.y = ry;
        return p;
    }

    // Kleine Geometrie-Verbindung (mehrere Geometrien → eine), für Instanzen und Gruppen gleichen Materials
    function verbinde(teile) {
        const geos = teile.map(([geo, m4]) => { const g = geo.index ? geo.toNonIndexed() : geo.clone(); if (m4) g.applyMatrix4(m4); return g; });
        const ganz = new THREE.BufferGeometry();
        [['position', 3], ['normal', 3], ['uv', 2]].forEach(([name, je]) => {
            const alle = new Float32Array(geos.reduce((s, g) => s + g.attributes[name].array.length, 0));
            let ab = 0;
            geos.forEach(g => { alle.set(g.attributes[name].array, ab); ab += g.attributes[name].array.length; });
            ganz.setAttribute(name, new THREE.BufferAttribute(alle, je));
        });
        geos.forEach(g => g.dispose());
        return ganz;
    }
    const lage = (x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, sx = 1, sy = 1, sz = 1) =>
        new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz, 'YXZ')), new THREE.Vector3(sx, sy, sz));

    return { nm, kst, zyl, flaeche, waagrecht, zone, wort, wand, schild, verbinde, lage, stoff };
}
