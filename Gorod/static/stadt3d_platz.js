// Bauten und Menschen auf dem Roten Platz (seit 24.12.2026), benutzt von stadt3d.js.
//   const P = Gorod.platzBau(THREE, werkzeug);   werkzeug = Helfer und Materialien aus stadt3d.js
// Alles ist aus einfachen Formen mit echtem Relief gebaut (Fensterrahmen, Gesimse, Ziergiebel). Damit die
// schwache Grafikkarte mitkommt, gelten drei Regeln: wenige geteilte Materialien (alles gleiche wird später zu
// EINEM Netz verschmolzen), keine zusätzlichen Lichtquellen, Kleinkram wirft keinen Schatten.
// Maße in Metern; Vorderseite jedes Baus nach +z, außer es steht anders dabei.

Gorod.platzBau = function (THREE, W) {
    const { mat, kiste, zylinder, stern, leinwand, leuchtet, strahlt, gold, lichthof, uhren, ziegelBild, schuppenMat, schild, lichterkette } = W;
    const PI = Math.PI, merk = {};
    const einmal = (k, f) => merk[k] = merk[k] || f();
    const V2 = (p) => p.map(([a, b]) => new THREE.Vector2(a, b));

    // ---------------- Materialien ----------------
    const M = {
        weiss: () => mat(0xf0e8da), hell: () => mat(0xe0d5c2), stein: () => mat(0xbdb4a6), dunkel: () => mat(0x2a2320), gruen: () => mat(0x3f7050),
        kreml: () => einmal('kreml', () => leuchtet(mat(0xffffff, { map: gekachelt(ziegelBild()), emissiveMap: gekachelt(ziegelBild()), emissive: 0xffffff }), 0.2)),
        rot: () => einmal('rot', () => strahlt(mat(0xffe2d4, { map: gekachelt(ziegelBild()) }), 0.2)),      // Basilius, Museum
        dach: () => einmal('dach', () => { const m = schuppenMat().clone(); m.map = gekachelt(m.map); m.map.repeat.set(2, 2); return m; }),
        glas: () => einmal('glas', () => fensterglas(mat(0x4d6272, {}))),
        glasWarm: () => einmal('glasWarm', () => fensterglas(leuchtet(mat(0x566a78, { emissive: 0xffc874 }), 0.95))),
    };
    function fensterglas(m) { m.userData.wort = 'okno'; return m; }      // antippen → окно́
    function gekachelt(t) { const k = t.clone(); k.wrapS = k.wrapT = THREE.RepeatWrapping; k.repeat.set(1, 1); k.needsUpdate = true; return k; }

    // ---------------- Formen ----------------
    function netz(geo, m, x = 0, y = 0, z = 0, ry = 0, schatten = true) {
        const n = new THREE.Mesh(geo, m);
        n.position.set(x, y, z); n.rotation.y = ry; n.castShadow = schatten; n.receiveShadow = true;
        return n;
    }
    const masst = (n, x, y = x, z = x) => { n.scale.set(x, y, z); return n; };
    const klein = (w, h, d, m, x, y, z, ry = 0) => { const k = kiste(w, h, d, m, x, y, z); k.rotation.y = ry; k.castShadow = false; return k; };
    // Quader, dessen Bild überall gleich groß ist (1 Kachel = 8 m)
    function block(w, h, d, m, x = 0, y = 0, z = 0) {
        const k = kiste(w, h, d, m, x, y, z), uv = k.geometry.attributes.uv;
        [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]].forEach(([a, b], f) => { for (let i = f * 4; i < f * 4 + 4; i++) uv.setXY(i, uv.getX(i) * a / 8, uv.getY(i) * b / 8); });
        return k;
    }
    // Kantiger Drehkörper: profil = [[Abstand Mitte–Seitenfläche, Höhe], …], n Seiten, eine Seite zeigt nach +z
    function prismaGeo(profil, n) {
        const pos = [], uv = [], f = 1 / Math.cos(PI / n), kante = 2 * Math.tan(PI / n);
        let v0 = 0;
        for (let j = 1; j < profil.length; j++) {
            const [r1, y1] = profil[j - 1], [r2, y2] = profil[j], v1 = v0 + Math.hypot(r2 - r1, y2 - y1) / 8;
            for (let i = 0; i < n; i++) {
                const a = (i * 2 - 1) * PI / n, b = (i * 2 + 1) * PI / n;
                const p = (r, w, y) => [Math.sin(w) * r * f, y, Math.cos(w) * r * f];
                const u = (r, s) => (i * kante * r + s * kante * r / 2) / 8;
                const A = [p(r1, a, y1), [u(r1, -1), v0]], B = [p(r1, b, y1), [u(r1, 1), v0]], C = [p(r2, b, y2), [u(r2, 1), v1]], D = [p(r2, a, y2), [u(r2, -1), v1]];
                (r1 > 1e-4 ? [A, B, C] : []).concat(r2 > 1e-4 ? [A, C, D] : []).forEach(([q, t]) => { pos.push(...q); uv.push(...t); });
            }
            v0 = v1;
        }
        const g = new THREE.BufferGeometry();
        g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
        g.computeVertexNormals();
        return g;
    }
    const prisma = (profil, n, m, x = 0, y = 0, z = 0, schatten = true) => netz(prismaGeo(profil, n), m, x, y, z, 0, schatten);
    // Gesims: vorspringendes, gestuftes Band um einen n-eckigen Körper
    const gesims = (r, n, m, x, y, z, h = 0.6, vor = 0.35) => prisma([[r, 0], [r + vor * 0.5, h * 0.25], [r + vor * 0.5, h * 0.5], [r + vor, h * 0.7], [r + vor, h], [r - 0.05, h + 0.02]], n, m, x, y, z, false);
    const drehGeo = (profil, seg) => new THREE.LatheGeometry(V2(profil), seg);

    // Bogenform (rund oder als russischer Kielbogen), unten offen
    function bogenForm(b, h, kiel) {
        const s = new THREE.Shape(), r = b / 2;
        s.moveTo(-r, 0); s.lineTo(r, 0); s.lineTo(r, h - r);
        if (kiel) { s.bezierCurveTo(r, h - r * 0.35, r * 0.35, h - r * 0.1, 0, h + r * 0.45); s.bezierCurveTo(-r * 0.35, h - r * 0.1, -r, h - r * 0.35, -r, h - r); }
        else s.absarc(0, h - r, r, 0, PI, false);
        s.closePath();
        return s;
    }
    const rahmenGeo = (b, h, dick, tief, kiel) => einmal(`r${b}/${h}/${dick}/${tief}/${kiel}`, () => {
        const s = bogenForm(b + dick * 2, h + dick, kiel), loch = bogenForm(b, h, kiel);
        s.holes.push(new THREE.Path(loch.getPoints(4).reverse()));
        // Rückseite und Standfläche liegen an der Wand: weglassen
        const g = new THREE.ExtrudeGeometry(s, { depth: tief, bevelEnabled: false, curveSegments: 4 }), p = g.attributes.position, n = g.attributes.normal, u = g.attributes.uv, P = [], N = [], U = [];
        for (let i = 0; i < p.count; i += 3) {
            if (n.getZ(i) < -0.9 || n.getY(i) < -0.99 && Math.abs(p.getY(i)) < 1e-4) continue;
            for (let k = i; k < i + 3; k++) { P.push(p.getX(k), p.getY(k), p.getZ(k)); N.push(n.getX(k), n.getY(k), n.getZ(k)); U.push(u.getX(k), u.getY(k)); }
        }
        const f = new THREE.BufferGeometry();
        f.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); f.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); f.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
        return f;
    });
    const scheibenGeo = (b, h, kiel) => einmal(`s${b}/${h}/${kiel}`, () => new THREE.ShapeGeometry(bogenForm(b, h, kiel), 5));
    // Fenster/Nische: vorspringender Rahmen mit dunkler Fläche; (x, y, z) = Mitte unten auf der Wand, ry = Blickrichtung
    function fenster(g, x, y, z, ry, b, h, { rahmen = M.weiss(), glas = M.glas(), dick = 0.18, tief = 0.2, kiel = false, bank = true } = {}) {
        const s = Math.sin(ry), c = Math.cos(ry);
        g.add(netz(rahmenGeo(b, h, dick, tief, kiel), rahmen, x, y, z, ry, false), netz(scheibenGeo(b, h, kiel), glas, x + s * 0.04, y, z + c * 0.04, ry, false));
        if (bank) g.add(klein(b + dick * 3, 0.16, tief + 0.12, rahmen, x + s * tief / 2, y - 0.14, z + c * tief / 2, ry));
    }
    // an jede Seite eines n-Ecks (Seitenabstand r) etwas setzen: f(x, z, Blickrichtung, Nummer)
    const rundum = (n, r, f, x0 = 0, z0 = 0) => { for (let i = 0; i < n; i++) { const w = i * 2 * PI / n; f(x0 + Math.sin(w) * r, z0 + Math.cos(w) * r, w, i); } };
    // Kokoschnik: gestufter Ziergiebel in Kielform
    function kokoschnik(g, x, y, z, ry, b, { aussen = M.weiss(), innen = M.rot(), tief = 0.35 } = {}) {
        g.add(netz(rahmenGeo(b * 0.66, b * 0.52, b * 0.17, tief, true), aussen, x, y, z, ry, false), netz(scheibenGeo(b * 0.67, b * 0.53, true), innen, x + Math.sin(ry) * tief * 0.45, y, z + Math.cos(ry) * tief * 0.45, ry, false));
    }
    const kranz = (g, n, r, y, b, opt, x0 = 0, z0 = 0, versatz = 0) => { for (let i = 0; i < n; i++) { const w = versatz + i * 2 * PI / n; kokoschnik(g, x0 + Math.sin(w) * r, y, z0 + Math.cos(w) * r, w, b, opt); } };
    // Kreuz mit Knauf und schrägem Fußbalken
    function kreuz(g, x, y, z, s) {
        const m = gold();
        g.add(netz(new THREE.SphereGeometry(s * 0.15, 10, 8), m, x, y + s * 0.08, z, 0, false));
        g.add(klein(s * 0.08, s * 1.05, s * 0.08, m, x, y + s * 0.1, z), klein(s * 0.52, s * 0.08, s * 0.08, m, x, y + s * 0.76, z), klein(s * 0.26, s * 0.07, s * 0.07, m, x, y + s * 0.95, z));
        const f = klein(s * 0.34, s * 0.07, s * 0.07, m, x, y + s * 0.34, z); f.rotation.z = -0.4; g.add(f);
    }
    // Achteckiges Zeltdach, leicht geschweift, mit Goldgraten und kleinen Gauben
    function zelt(g, r, h, n, m, x, y, z, { grate = null, gauben = 0 } = {}) {
        const p = [[r * 1.12, 0], [r * 0.93, h * 0.06], [r * 0.7, h * 0.27], [r * 0.4, h * 0.58], [r * 0.16, h * 0.86], [r * 0.09, h]];
        g.add(prisma(p, n, m, x, y, z));
        const f = 1 / Math.cos(PI / n);
        if (grate) for (let i = 0; i < n; i++) {
            const w = (i * 2 + 1) * PI / n;
            for (let j = 1; j < p.length; j++) {
                const [r1, y1] = p[j - 1], [r2, y2] = p[j];
                const k = stab([x + Math.sin(w) * r1 * f, y + y1, z + Math.cos(w) * r1 * f], [x + Math.sin(w) * r2 * f, y + y2, z + Math.cos(w) * r2 * f], 0.09, 0.09, grate, 4);
                k.castShadow = false; g.add(k);
            }
        }
        const rBei = (t) => { for (let j = 1; j < p.length; j++) if (t * h <= p[j][1]) { const q = (t * h - p[j - 1][1]) / (p[j][1] - p[j - 1][1]); return p[j - 1][0] + (p[j][0] - p[j - 1][0]) * q; } return p[p.length - 1][0]; };
        for (let k = 0; k < gauben; k++) {
            const t = 0.16 + k * 0.27, b = r * (0.42 - k * 0.1), rr = rBei(t);
            rundum(4, 1, (dx, dz, w) => {
                const a = w + (k % 2) * PI / 4 * (n === 8 ? 1 : 0), s = Math.sin(a), c = Math.cos(a);
                g.add(klein(b, b * 0.9, b * 0.9, M.weiss(), x + s * (rr - b * 0.32), y + t * h, z + c * (rr - b * 0.32), a), netz(prismaGeo([[b * 0.62, 0], [0, b * 0.95]], 4), m, x + s * (rr - b * 0.32), y + t * h + b * 0.9, z + c * (rr - b * 0.32), a, false));
                g.add(masst(netz(scheibenGeo(1, 1.5, false), M.dunkel(), x + s * (rr + b * 0.14), y + t * h + b * 0.12, z + c * (rr + b * 0.14), a, false), b * 0.5));
            });
        }
    }
    // Verjüngter Stab zwischen zwei Punkten
    function stab(a, b, r1, r2, m, seg = 8) {
        const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), l = A.distanceTo(B);
        const n = new THREE.Mesh(new THREE.CylinderGeometry(r2, r1, l, seg), m);
        n.position.copy(A).add(B).multiplyScalar(0.5); n.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.sub(A).normalize());
        n.castShadow = n.receiveShadow = true;
        return n;
    }

    // ---------------- Zwiebelkuppeln ----------------
    const PROFIL = new THREE.SplineCurve(V2([[0.56, 0], [0.72, 0.04], [0.9, 0.12], [1, 0.25], [0.99, 0.35], [0.9, 0.46], [0.74, 0.56], [0.53, 0.66], [0.34, 0.75], [0.2, 0.84], [0.11, 0.93], [0.05, 1.03], [0.02, 1.14]]));
    const bauch = (t) => { const p = PROFIL.getPointAt(t); return [p.x, p.y]; };
    // art: 'glatt' | 'rippen' (Melone) | 'drall' (gedreht) | 'zapfen' (Pyramidenspitzen, jede Reihe versetzt) | 'zickzack'
    function kuppel(r, h, art, a, b, n = 10, drall = 0) {
        const farben = art === 'glatt' ? null : einmal(`k${a}${b}`, () => strahlt(mat(0xffffff, { map: leinwand(8, 4, (g) => { g.fillStyle = a; g.fillRect(0, 0, 4, 4); g.fillStyle = b; g.fillRect(4, 0, 4, 4); }) }), 0.4));
        if (farben) { farben.map.magFilter = farben.map.minFilter = THREE.NearestFilter; farben.map.generateMipmaps = false; }
        const pos = [], uv = [], P = (u, t, f) => { const [pr, py] = bauch(Math.min(1, Math.max(0, t))), w = u * 2 * PI; return [Math.sin(w) * pr * r * f, py * h, Math.cos(w) * pr * r * f]; };
        const drei = (p, q, s, c) => { pos.push(...p, ...q, ...s); for (let i = 0; i < 3; i++) uv.push(c ? 0.75 : 0.25, 0.5); };
        const g = new THREE.BufferGeometry();
        if (art === 'zapfen') {
            const reihen = 15;
            for (let j = -1; j < reihen; j++) for (let i = 0; i < n; i++) {
                const u = (i + (j & 1) * 0.5) / n, t = (j + 1) / reihen, hoch = 1 / reihen, m = 0.5 / n;
                const o = P(u, t + hoch, 1), un = P(u, t - hoch, 1), l = P(u - m, t, 1), re = P(u + m, t, 1), s = P(u, t, 1.13);
                [[un, re], [re, o], [o, l], [l, un]].forEach(([p, q]) => drei(p, q, s, j & 1));
            }
        } else {
            const je = art === 'glatt' ? 3 : 6, N = n * je, H = art === 'zickzack' ? 28 : 20;
            const f = (i, j) => {
                const t = j / H, q = (i % je) / je, buckel = art === 'glatt' ? 0 : Math.sin(PI * q) * 0.13 * Math.sin(PI * Math.min(1, t * 1.05 + 0.03));
                return P(i / N + drall * t, t, 1 + buckel);
            };
            for (let j = 0; j < H; j++) for (let i = 0; i < N; i++) {
                const A = f(i, j), B = f(i + 1, j), C = f(i + 1, j + 1), D = f(i, j + 1), q = i % je;
                const c = art === 'zickzack' ? (Math.floor((j + (q < je / 2 ? q : je - 1 - q)) / 3) & 1) : (Math.floor(i / je) & 1);
                drei(A, B, C, c); drei(A, C, D, c);
            }
        }
        g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
        g.computeVertexNormals();
        if (art !== 'zapfen') glaetten(g);
        return netz(g, farben || a);
    }
    // weiche Normalen: gleiche Punkte mitteln
    function glaetten(g) {
        const p = g.attributes.position, n = g.attributes.normal, summe = new Map(), k = (i) => `${p.getX(i).toFixed(3)},${p.getY(i).toFixed(3)},${p.getZ(i).toFixed(3)}`;
        for (let i = 0; i < p.count; i++) { const s = summe.get(k(i)) || [0, 0, 0]; s[0] += n.getX(i); s[1] += n.getY(i); s[2] += n.getZ(i); summe.set(k(i), s); }
        for (let i = 0; i < p.count; i++) { const [x, y, z] = summe.get(k(i)), l = Math.hypot(x, y, z) || 1; n.setXYZ(i, x / l, y / l, z / l); }
    }
    const goldKuppel = (r, h, n = 8) => kuppel(r, h, 'glatt', gold(), null, n);
    // Tambour mit schmalen Fenstern, oben ein Fries
    function tambour(g, r, h, x, y, z, n = 8) {
        g.add(prisma([[r, 0], [r, h]], n, M.weiss(), x, y, z));
        rundum(n, r, (px, pz, w) => fenster(g, px, y + h * 0.18, pz, w, r * 0.28, h * 0.55, { rahmen: M.rot(), glas: M.dunkel(), dick: r * 0.07, tief: 0.08, bank: false }), x, z);
        g.add(gesims(r, n, M.hell(), x, y + h - 0.35, z, 0.35, 0.2));
    }

    // ---------------- Kreml ----------------
    // Weiße Spitztürmchen auf den Ecken
    const fialen = (g, halb, y, s) => [-1, 1].forEach(a => [-1, 1].forEach(b => {
        const x = a * halb, z = b * halb;
        g.add(prisma([[s * 0.5, 0], [s * 0.5, s * 1.7], [s * 0.72, s * 1.8], [s * 0.72, s * 2.05], [s * 0.42, s * 2.1], [s * 0.1, s * 4.1], [0, s * 4.2]], 4, M.weiss(), x, y, z));
        g.add(netz(new THREE.SphereGeometry(s * 0.17, 8, 6), gold(), x, y + s * 4.25, z, 0, false));
    }));
    // Reihe schmaler weißer Spitzbögen an allen vier Seiten
    function blendbogen(g, halb, y, h, anzahl, m = M.weiss()) {
        const b = halb * 2 / anzahl;
        rundum(4, halb, (x, z, w) => { for (let i = 0; i < anzahl; i++) { const q = (i + 0.5) * b - halb; g.add(netz(rahmenGeo(b * 0.62, h, b * 0.19, 0.22, true), m, x + Math.cos(w) * q, y, z - Math.sin(w) * q, w, false)); } });
    }
    // Zinnen rings um eine quadratische Plattform
    function zinnen(g, halb, y, anzahl, m, s = 1) {
        rundum(4, halb, (x, z, w) => { for (let i = 0; i < anzahl; i++) { const q = (i + 0.5) * 2 * halb / anzahl - halb; g.add(klein(halb * 1.25 / anzahl, 1.1 * s, 0.4, m, x + Math.cos(w) * q, y, z - Math.sin(w) * q, w)); } });
    }
    function torFluegel(g, x, y, z, ry, b, h) {       // Tor: Steinrahmen, Bronzeflügel mit Beschlag
        fenster(g, x, y, z, ry, b, h, { rahmen: M.weiss(), glas: M.dunkel(), dick: 0.55, tief: 0.5, bank: false });
        const s = Math.sin(ry), c = Math.cos(ry), holz = mat(0x5a3a26);
        [-1, 1].forEach(q => { g.add(klein(b / 2 - 0.12, h * 0.62, 0.12, holz, x + c * q * b / 4 + s * 0.12, y, z - s * q * b / 4 + c * 0.12, ry)); for (let i = 1; i < 4; i++) g.add(klein(b / 2 - 0.3, 0.12, 0.05, gold(), x + c * q * b / 4 + s * 0.2, y + h * 0.15 * i, z - s * q * b / 4 + c * 0.2, ry)); });
    }
    // Rubinstern mit Kugel und Lichthof
    function spitze(g, y, r, sterne) {
        g.add(prisma([[0.28, 0], [0.12, 0.8], [0.12, 1.2]], 8, gold(), 0, y - 0.4, 0, false), netz(new THREE.SphereGeometry(0.42, 12, 8), gold(), 0, y + 0.7, 0, 0, false));
        const st = stern(r, 0xd62a1e, 0x7a0a05); st.position.y = y + r + 1; st.userData.wort = 'zvezda'; g.add(st); sterne.push(st);
        const hof = lichthof(r * 7, 0xff3a22); hof.position.y = st.position.y; g.add(hof);
    }
    // Türme; das Tor zeigt nach +x (zum Platz)
    function turm(art, sterne) {
        const g = new THREE.Group(), Z = M.kreml(), w = M.weiss(), dach = M.dach();
        if (art === 'rund') {
            g.add(prisma([[7.2, 0], [6.6, 3], [6.1, 20], [6.9, 21.4], [6.9, 24.4], [6, 24.5]], 16, Z), gesims(6.15, 16, w, 0, 12.5, 0, 0.5, 0.2), gesims(6.9, 16, w, 0, 21.3, 0, 0.45, 0.2));
            rundum(16, 6.55, (x, z, a) => g.add(klein(1.5, 1.6, 0.6, Z, x, 24.4, z, a)));
            rundum(8, 6.35, (x, z, a) => fenster(g, x, 9, z, a, 0.6, 1.8, { glas: M.dunkel(), dick: 0.2 }));
            g.add(prisma([[4.4, 24.4], [4.4, 28.5]], 8, Z), gesims(4.4, 8, w, 0, 28.2, 0));
            rundum(8, 4.4, (x, z, a) => fenster(g, x, 25.4, z, a, 1, 2.2, { glas: M.dunkel(), dick: 0.2, bank: false }));
            zelt(g, 4.5, 11, 8, dach, 0, 28.8, 0, { gauben: 1 });
            g.add(prisma([[0.7, 0], [0.7, 2]], 8, w, 0, 39.6, 0), prisma([[1, 0], [0.1, 3]], 8, dach, 0, 41.6, 0), klein(0.9, 0.5, 0.05, gold(), 0.45, 45, 0), klein(0.08, 1.4, 0.08, gold(), 0, 44.4, 0));
        } else if (art === 'klein') {
            g.add(block(9.4, 1.6, 9.4, M.stein()), block(9, 17, 9, Z), prisma([[4.5, 0], [5, 0.9], [5, 3]], 4, Z, 0, 16, 0), gesims(4.5, 4, w, 0, 11.5, 0, 0.45, 0.2));
            blendbogen(g, 4.5, 12.3, 2.8, 6);
            rundum(4, 4.5, (x, z, a) => fenster(g, x, 6, z, a, 0.8, 2, { glas: M.dunkel() }));
            zinnen(g, 4.75, 19, 6, Z); fialen(g, 4.6, 19, 0.6);
            g.add(block(6.4, 3.4, 6.4, Z, 0, 19, 0), gesims(3.2, 4, w, 0, 22.2, 0));
            rundum(4, 3.2, (x, z, a) => fenster(g, x, 19.9, z, a, 1.1, 1.9, { glas: M.dunkel(), bank: false }));
            zelt(g, 3.3, 9, 4, dach, 0, 22.8, 0, { gauben: 1 });
            g.add(prisma([[0.55, 0], [0.55, 1.5]], 8, w, 0, 31.6, 0), prisma([[0.8, 0], [0.05, 2.2]], 8, dach, 0, 33.1, 0), klein(0.07, 1.2, 0.07, gold(), 0, 35.2, 0), klein(0.8, 0.42, 0.05, gold(), 0.4, 35.7, 0));
        } else if (art === 'spasskaja') {
            const b = 6.5;
            g.add(block(13.6, 1.8, 13.6, M.stein()), block(13, 22, 13, Z), gesims(b, 4, w, 0, 15.2, 0, 0.6, 0.3));
            [-1, 1].forEach(p => [-1, 1].forEach(q => g.add(klein(0.9, 13.4, 0.9, Z, p * b, 1.8, q * b))));      // Ecklisenen
            rundum(4, b, (x, z, a, i) => { if (i !== 1) [-3, 3].forEach(q => fenster(g, x + Math.cos(a) * q, 8, z - Math.sin(a) * q, a, 1, 2.4, { glas: M.dunkel(), dick: 0.28 })); });
            blendbogen(g, b, 16, 4.4, 9);
            g.add(gesims(b, 4, w, 0, 21.4, 0, 1, 0.55));
            blendbogen(g, b + 0.15, 22.4, 1, 13); fialen(g, b - 0.2, 22.4, 1.15);
            // Vorwerk mit dem Tor zum Platz
            g.add(block(2.8, 12, 7, Z, b + 1.4, 0, 0), block(3.1, 1.2, 7.4, M.stein(), b + 1.4, 0, 0), klein(3.1, 0.5, 7.4, w, b + 1.4, 11.2, 0));
            for (let i = 0; i < 6; i++) g.add(klein(0.5, 1.2, 0.75, Z, b + 2.5, 11.7, -3 + i * 1.2));
            torFluegel(g, b + 2.8, 0, 0, PI / 2, 3.6, 6.4);
            fenster(g, b + 2.8, 7.9, 0, PI / 2, 1.5, 2.3, { rahmen: gold(), glas: mat(0x9a3f2a), dick: 0.22, bank: false });     // Ikone über dem Tor
            // Uhrgeschoss
            g.add(block(10.4, 12, 10.4, Z, 0, 23, 0));
            [-1, 1].forEach(p => [-1, 1].forEach(q => g.add(prisma([[0.5, 0], [0.5, 11]], 8, w, p * 5.2, 23, q * 5.2, false))));
            uhren(g, 28.6, 5.45, 3.3);
            rundum(4, 5.2, (x, z, a) => {
                const ring = netz(new THREE.TorusGeometry(3.4, 0.2, 6, 28), gold(), x * 1.055, 28.6, z * 1.055, a, false); g.add(ring);
                kokoschnik(g, x, 32.4, z, a, 5, { innen: M.kreml(), tief: 0.4 });
            });
            g.add(gesims(5.2, 4, w, 0, 34.4, 0, 0.8, 0.45)); fialen(g, 4.9, 35.2, 0.75);
            // Glockenstube: offene Bögen, darin die Glocken
            glockenstube(g, 3.9, 6.4, 35.2, 5);
            kranz(g, 8, 3.7, 41.9, 2, { innen: M.kreml(), tief: 0.3 });
            zelt(g, 3.7, 13, 8, dach, 0, 42.2, 0, { grate: gold(), gauben: 2 });
            spitze(g, 55.4, 2.1, sterne);
        } else {      // Nikolskaja (Tor, neugotisch weiß) und die Sterntürme im Hintergrund
            const nik = art === 'nikolskaja', b = 5;
            g.add(block(10.6, 1.6, 10.6, M.stein()), block(10, 19, 10, Z), gesims(b, 4, w, 0, 12.6, 0, 0.5, 0.25));
            blendbogen(g, b, 13.4, 4, 7);
            g.add(gesims(b, 4, w, 0, 18.4, 0, 1, 0.5)); blendbogen(g, b + 0.1, 19.4, 0.9, 11); fialen(g, b - 0.2, 19.4, 1);
            if (nik) {
                g.add(block(2.2, 10.5, 6, Z, b + 1.1, 0, 0), klein(2.5, 0.5, 6.4, w, b + 1.1, 10, 0));
                for (let i = 0; i < 5; i++) g.add(klein(0.5, 1.1, 0.75, Z, b + 1.9, 10.5, -2.5 + i * 1.25));
                torFluegel(g, b + 2.2, 0, 0, PI / 2, 3.2, 5.6);
                fenster(g, b + 2.2, 7, 0, PI / 2, 1.3, 2, { rahmen: gold(), glas: mat(0x35557a), dick: 0.2, bank: false });
            }
            g.add(prisma([[3.9, 0], [3.7, 9]], 8, w, 0, 19.4, 0));
            rundum(8, 3.82, (x, z, a) => { fenster(g, x, 20.6, z, a, 1.3, 5.6, { rahmen: M.hell(), glas: nik ? M.kreml() : M.dunkel(), dick: 0.25, kiel: true, bank: false }); });
            g.add(gesims(3.7, 8, w, 0, 28.2, 0, 0.7, 0.4));
            kranz(g, 8, 3.7, 28.9, 2.3, { innen: M.hell(), tief: 0.3 });
            glockenstube(g, 2.9, 4, 28.9, 0);
            zelt(g, 2.9, 12, 8, nik ? einmal('silber', () => mat(0xdfe2df)) : dach, 0, 33.2, 0, { grate: nik ? w : null, gauben: 1 });
            spitze(g, 45.4, 1.8, sterne);
        }
        return g;
    }
    function glockenstube(g, r, h, y, glocken) {
        const w = M.weiss();
        g.add(prisma([[r * 0.55, 0], [r * 0.55, h]], 8, M.dunkel(), 0, y, 0, false), gesims(r, 8, w, 0, y + h - 0.5, 0, 0.7, 0.35), prisma([[r, 0], [r, h * 0.16], [r * 0.6, h * 0.17]], 8, w, 0, y, 0));
        rundum(8, r - 0.2, (x, z, a) => g.add(netz(rahmenGeo(r * 0.56, h * 0.68, r * 0.14, 0.35, false), w, x, y + h * 0.14, z, a, false)));
        rundum(8, r - 0.15, (x, z, a) => g.add(klein(r * 0.83, h * 0.14, 0.3, w, x, y + h * 0.86, z, a)));
        for (let i = 0; i < 8; i++) { const a = (i * 2 + 1) * PI / 8, k = r / Math.cos(PI / 8) - 0.18; g.add(netz(new THREE.CylinderGeometry(0.22, 0.26, h, 6), w, Math.sin(a) * k, y + h / 2, Math.cos(a) * k, 0, true)); }
        for (let i = 0; i < glocken; i++) { const a = i * PI / 2; g.add(netz(drehGeo([[0.5, 0], [0.36, 0.25], [0.28, 0.7], [0.12, 0.85], [0, 0.88]], 10), gold(), Math.sin(a) * r * 0.76, y + h * 0.46, Math.cos(a) * r * 0.76, 0, false)); }
    }
    // Glockenturm Iwan der Große
    function iwan() {
        const g = new THREE.Group(), w = M.weiss();
        [[6, 0, 21], [4.9, 21, 14], [3.9, 35, 11]].forEach(([r, y, h]) => {
            g.add(prisma([[r, 0], [r * 0.95, h]], 8, w, 0, y, 0), gesims(r * 0.95, 8, M.hell(), 0, y + h - 0.8, 0, 0.8, 0.4));
            rundum(8, r * 0.96, (x, z, a) => fenster(g, x, y + h * 0.58, z, a, r * 0.36, h * 0.28, { rahmen: M.hell(), glas: M.dunkel(), bank: false }));
        });
        kranz(g, 8, 3.6, 46, 2.4, { innen: M.hell() });
        g.add(prisma([[2.7, 0], [2.7, 7]], 16, w, 0, 46, 0));
        [49.4, 50.8, 52.2].forEach(y => g.add(prisma([[2.76, 0], [2.76, 0.8]], 16, gold(), 0, y, 0, false)));
        const k = goldKuppel(3.5, 7.4, 10); k.position.y = 53; g.add(k); kreuz(g, 0, 61.4, 0, 2.4);
        return g;
    }
    function kathedrale(w, d, h) {
        const g = new THREE.Group(), weiss = M.weiss();
        g.add(kiste(w, h, d, weiss), klein(w + 0.7, 0.6, d + 0.7, M.hell(), 0, h * 0.55, 0));
        const n = Math.round(w / 5);
        [[0, d / 2, 0, w], [PI, -d / 2, 0, w], [PI / 2, 0, w / 2, d], [-PI / 2, 0, -w / 2, d]].forEach(([a, z, x, lang]) => {
            for (let i = 0; i < n; i++) { const q = ((i + 0.5) / n - 0.5) * lang, px = x + Math.cos(a) * q, pz = z - Math.sin(a) * q; kokoschnik(g, px, h - 0.1, pz, a, lang / n * 0.96, { innen: M.hell(), tief: 0.25 }); fenster(g, px, h * 0.62, pz, a, 0.7, h * 0.26, { rahmen: M.hell(), glas: M.dunkel() }); }
        });
        [[0, 0, 1], [-1, -1, 0.75], [1, -1, 0.75], [-1, 1, 0.75], [1, 1, 0.75]].forEach(([sx, sz, f]) => {
            const x = sx * w * 0.28, z = sz * d * 0.28; tambour(g, 2.1 * f, 5.4 * f, x, h, z);
            const k = goldKuppel(2.7 * f, 5.6 * f); k.position.set(x, h + 5.4 * f, z); g.add(k); kreuz(g, x, h + 5.4 * f + 6.35 * f, z, 1.6 * f);
        });
        return g;
    }

    // ---------------- Basilius-Kathedrale ----------------
    // Acht Kapellen um das hohe Zelt, auf einer Galerie mit Bögen; jede Kuppel in eigener Form
    function basilius() {
        const g = new THREE.Group(), R = M.rot(), w = M.weiss(), gruen = einmal('basDach', () => mat(0x4c8260));
        const bunt = (a, b) => einmal('bunt' + a, () => strahlt(mat(0xffffff, { map: leinwand(128, 128, (c) => {
            c.fillStyle = '#f0e6d2'; c.fillRect(0, 0, 128, 128);
            c.fillStyle = a; [[32, 32], [96, 96]].forEach(([x, y]) => { for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(x + Math.cos(i * PI / 3) * 14, y + Math.sin(i * PI / 3) * 14, 11, 7, i * PI / 3, 0, 7); c.fill(); } });
            c.fillStyle = b; [[96, 32], [32, 96]].forEach(([x, y]) => { c.beginPath(); c.moveTo(x, y - 22); c.lineTo(x + 18, y); c.lineTo(x, y + 22); c.lineTo(x - 18, y); c.fill(); });
            c.fillStyle = '#e0ac34'; [[32, 32], [96, 32], [32, 96], [96, 96]].forEach(([x, y]) => { c.beginPath(); c.arc(x, y, 6, 0, 7); c.fill(); });
        }) }), 0.25));
        const blume = bunt('#2f7a8a', '#b8412f'), blume2 = bunt('#3c8a55', '#d08a2a');
        // Galerie: Bogenreihe, darüber bemalte Brüstung und grünes Pultdach
        g.add(block(31, 7, 31, R), kiste(32, 0.7, 32, M.stein()), klein(31.8, 0.4, 31.8, w, 0, 4.3, 0), klein(32, 0.45, 32, w, 0, 6.8, 0));
        rundum(4, 15.5, (x, z, a) => {
            for (let i = 0; i < 9; i++) {
                const q = (i - 4) * 3.4, px = x + Math.cos(a) * q, pz = z - Math.sin(a) * q;
                fenster(g, px, 0.7, pz, a, 2, 3.2, { glas: i % 2 ? M.dunkel() : M.rot(), dick: 0.3, tief: 0.35, bank: false });
                g.add(klein(2.4, 1.5, 0.14, i % 2 ? blume : blume2, px, 5, pz, a), klein(0.5, 6.4, 0.5, w, px + Math.cos(a) * 1.7, 0.6, pz - Math.sin(a) * 1.7, a));
            }
        });
        g.add(prisma([[16.3, 0], [12.4, 2.2], [12.2, 2.2]], 4, gruen, 0, 7.2, 0));
        // Turm einer Kapelle: Achteck mit Blendbögen, zwei Kränze Kokoschniki, Tambour, Kuppel
        const kapelle = (x, z, r, y1, tr, th, kr, kh, dach) => {
            g.add(prisma([[r, 6], [r, y1]], 8, R, x, 0, z), gesims(r, 8, w, x, y1 * 0.62 + 2, z, 0.45, 0.25), gesims(r, 8, w, x, y1 - 0.6, z, 0.7, 0.4));
            for (let i = 0; i < 8; i++) { const a = (i * 2 + 1) * PI / 8, k = r / Math.cos(PI / 8); g.add(klein(0.42, y1 - 8, 0.42, w, x + Math.sin(a) * k, 7.4, z + Math.cos(a) * k, a)); }
            rundum(8, r, (px, pz, a) => { fenster(g, px, y1 * 0.62 + 2.9, pz, a, r * 0.32, (y1 * 0.38 - 4.4), { glas: M.dunkel(), dick: r * 0.09, tief: 0.22 }); fenster(g, px, 9, pz, a, r * 0.4, y1 * 0.62 - 8.2, { glas: R, dick: r * 0.09, tief: 0.18, bank: false }); }, x, z);
            kranz(g, 8, r - 0.25, y1 + 0.1, r * 0.8, {}, x, z); kranz(g, 8, r * 0.76, y1 + r * 0.4, r * 0.64, { innen: gruen }, x, z, PI / 8);
            g.add(prisma([[r * 0.93, 0], [r * 0.72, r * 0.45], [tr, r * 0.85]], 8, R, x, y1, z));
            const yt = y1 + r * 0.7; tambour(g, tr, th, x, yt, z);
            const k = kuppel(kr, kh, ...dach); k.position.set(x, yt + th, z); g.add(k); kreuz(g, x, yt + th + kh * 1.13, z, kr * 0.62);
        };
        const GROSS = [['drall', '#b93a2c', '#2f7d4a', 14, 0.35], ['zickzack', '#dfa92e', '#2f7d4a', 12], ['drall', '#2a62ad', '#f2ede2', 16, -0.42], ['zapfen', '#2f7d4a', '#dfa92e', 16]];
        const KLEIN = [['rippen', '#dfa92e', '#b93a2c', 12], ['drall', '#2f7d4a', '#e3b03a', 12, 0.3], ['zapfen', '#b93a2c', '#efe6d4', 14], ['zickzack', '#2a62ad', '#e9e2d2', 10]];
        for (let i = 0; i < 4; i++) {
            const a = i * PI / 2, b = a + PI / 4;
            kapelle(Math.sin(a) * 10.6, Math.cos(a) * 10.6, 3.7, 20.5, 2.1, 3.4, 3.5, 7, GROSS[i]);
            kapelle(Math.sin(b) * 11.6, Math.cos(b) * 11.6, 2.6, 14.6, 1.45, 2.6, 2.5, 5.2, KLEIN[i]);
        }
        // Mittelturm mit dem steilen Zeltdach
        g.add(prisma([[5.6, 6], [5.6, 25.5]], 8, R), gesims(5.6, 8, w, 0, 18.6, 0, 0.5, 0.3), gesims(5.6, 8, w, 0, 24.7, 0, 0.8, 0.5));
        rundum(8, 5.6, (x, z, a) => { fenster(g, x, 19.8, z, a, 1.3, 3.6, { glas: M.dunkel(), dick: 0.32, tief: 0.25 }); fenster(g, x, 13, z, a, 1.8, 4.4, { glas: R, dick: 0.3, tief: 0.2, bank: false }); });
        kranz(g, 8, 5.4, 25.6, 4.1, {}); kranz(g, 8, 4.7, 27.7, 3.2, { innen: gruen }, 0, 0, PI / 8); kranz(g, 8, 4.35, 29.4, 2.8, {});
        g.add(prisma([[5.4, 0], [4.7, 2.2], [4.3, 5]], 8, R, 0, 25.5, 0), gesims(4.3, 8, w, 0, 30.2, 0, 0.6, 0.3));
        const zm = einmal('basZelt', () => strahlt(mat(0xffffff, { map: leinwand(256, 256, (c) => {
            c.fillStyle = '#b5483a'; c.fillRect(0, 0, 256, 256);
            for (let r = 0; r < 4; r++) for (let i = 0; i < 4; i++) { const x = i * 64 + (r % 2) * 32, y = r * 64 + 32; [0, 256].forEach(d => { c.fillStyle = '#f2e9d8'; c.beginPath(); for (let k = 0; k < 16; k++) { const l = k % 2 ? 11 : 27; c.lineTo(x + d + Math.sin(k * PI / 8) * l, y - Math.cos(k * PI / 8) * l); } c.fill(); c.fillStyle = r % 2 ? '#2f7d4a' : '#dfa92e'; c.beginPath(); c.arc(x + d, y, 8, 0, 7); c.fill(); }); }
        }) }), 0.35));
        zm.map.wrapS = zm.map.wrapT = THREE.RepeatWrapping; zm.map.repeat.set(2.4, 2.4);
        zelt(g, 4.1, 15, 8, zm, 0, 30.6, 0, { grate: einmal('grat', () => mat(0x3c8a55)), gauben: 2 });
        tambour(g, 0.95, 2.2, 0, 45, 0);
        const mk = goldKuppel(1.9, 3.8, 10); mk.position.y = 47.2; g.add(mk); kreuz(g, 0, 51.4, 0, 1.9);
        // Glockenturm und zwei überdachte Treppen
        g.add(block(5.4, 12, 5.4, R, 12.4, 0, -12.4 + 0.2), gesims(2.7, 4, w, 12.4, 11.6, -12.2, 0.6, 0.35));
        const gt = new THREE.Group(); glockenstube(gt, 2.5, 4.4, 0, 4); gt.position.set(12.4, 12.2, -12.2); g.add(gt);
        zelt(g, 2.5, 7.4, 8, gruen, 12.4, 16.8, -12.2, { grate: w, gauben: 1 });
        const gk = goldKuppel(0.75, 1.6, 8); gk.position.set(12.4, 24.1, -12.2); g.add(gk); kreuz(g, 12.4, 25.9, -12.2, 1);
        [[-17.6, -7], [17.6, 5]].forEach(([x, z]) => {
            g.add(block(4.6, 1.4, 4.6, M.stein(), x, 0, z));
            [-1, 1].forEach(p => [-1, 1].forEach(q => g.add(netz(drehGeo([[0.4, 0], [0.4, 0.3], [0.25, 0.4], [0.48, 1.4], [0.25, 2.4], [0.42, 2.6], [0.42, 3]], 8), w, x + p * 1.8, 1.4, z + q * 1.8))));
            g.add(klein(4.8, 0.8, 4.8, R, x, 4.4, z), klein(5.1, 0.3, 5.1, w, x, 5.2, z));
            rundum(4, 2.4, (px, pz, a) => { kokoschnik(g, px, 5.5, pz, a, 2.6, { innen: blume }); }, x, z);
            zelt(g, 2.3, 5, 4, zm, x, 5.5, z, { grate: w }); kreuz(g, x, 10.4, z, 0.8);
        });
        return g;
    }

    // ---------------- GUM ----------------
    // Fassade nach Westen (−x). Gemalte Fenster (textur aus stadt3d.js) bekommen hier Rahmen, Pilaster und Gesimse aus Stein.
    function gum(lang, kurz, tueren) {
        const g = new THREE.Group(), L = 162, B = 32, H = 18, X = -B / 2;
        const putz = einmal('gumPutz', () => leuchtet(mat(0xf0e2cc, { emissive: 0xe8a860 }), 0.2)), licht = einmal('gumLicht', () => leuchtet(mat(0xfaf1e0, { emissive: 0xffc076 }), 0.32)), schiefer = mat(0x77858a), dach = mat(0x9aa3a6);
        const k = new THREE.Mesh(new THREE.BoxGeometry(B, H, L), [lang, lang, dach, dach, kurz, kurz]);
        k.position.y = H / 2; k.castShadow = k.receiveShadow = true; g.add(k);
        const frei = (z) => Math.abs(z) > 9.2 && !tueren.some(t => Math.abs(z - t) < 5.4);
        for (let i = 0; i <= 18; i++) {
            const z = -L / 2 + i * 9;
            if (frei(z)) g.add(klein(0.55, 4.9, 1.1, putz, X - 0.2, 0.9, z));
            if (Math.abs(z) > 8.5) { g.add(klein(0.45, 11.4, 0.9, putz, X - 0.15, 6, z), klein(0.65, 0.4, 1.2, licht, X - 0.2, 11.4, z), klein(0.65, 0.5, 1.2, licht, X - 0.2, 16.8, z)); }
        }
        const bogen = (b, h, y, z, m = licht) => g.add(netz(rahmenGeo(b, h, 0.24, 0.32, false), m, X, y, z, -PI / 2, false), klein(0.5, 0.18, b + 0.8, m, X - 0.18, y - 0.18, z), klein(0.5, 0.55, 0.35, m, X - 0.2, y + h - 0.12, z));
        for (let i = 0; i < 18; i++) [-1.95, 1.95].forEach(q => {
            const z = -L / 2 + 4.5 + i * 9 + q;
            if (Math.abs(z) < 8.8) return;
            bogen(2.39, 3.37, 12.6, z);
            if (!tueren.some(t => Math.abs(z - t) < 6.6)) bogen(2.39, 4.2, 6.6, z);
            if (!tueren.some(t => Math.abs(z - t) < 6.8)) bogen(3.02, 4.6, 0.2, z);
        });
        // Gesimse mit Zahnschnitt, Attika mit Balustern
        [[5.7, 0.35, 0.5], [11.85, 0.35, 0.5]].forEach(([y, h, t]) => g.add(klein(t, h, L, licht, X - t / 2 + 0.05, y, 0)));
        g.add(kiste(1.4, 0.5, L + 1, licht, X - 0.5, H - 0.3, 0), klein(0.9, 0.35, L + 0.6, putz, X - 0.3, H - 0.65, 0), klein(0.5, 1, L, putz, X - 0.05, H + 0.2, 0), klein(0.7, 0.2, L, licht, X - 0.05, H + 1.2, 0), klein(0.6, 0.9, L, mat(0xb9a68c), X - 0.02, 0, 0));
        for (let z = -L / 2 + 0.5; z < L / 2; z += 1) g.add(klein(0.35, 0.3, 0.42, licht, X - 0.72, H - 0.62, z));
        // Glasdächer der drei Passagen mit Sprossen
        const glas = new THREE.MeshLambertMaterial({ color: 0xa9c6d2, side: THREE.DoubleSide });
        [-9, 0, 9].forEach(x => {
            const v = new THREE.Mesh(new THREE.CylinderGeometry(3.6, 3.6, L - 8, 16, 1, true, -PI / 2, PI), glas);
            v.rotation.x = -PI / 2; v.position.set(x, H, 0); g.add(v);
            if (x < 5) for (let z = -72; z <= 72; z += 6) g.add(netz(new THREE.TorusGeometry(3.65, 0.09, 4, 12, PI), licht, x, H, z, 0, false));
        });
        // Dachtürmchen: Fensterpaar, Kranzgesims, steiles geschweiftes Walmdach mit Goldspitze
        const tuermchen = (x, y, z, b, h, hd) => {
            g.add(kiste(b, h, b, putz, x, y, z), gesims(b / 2, 4, licht, x, y + h - 0.4, z, 0.6, 0.4));
            rundum(4, b / 2, (px, pz, a) => { [-1, 1].forEach(q => fenster(g, px + Math.cos(a) * q * b * 0.22, y + h * 0.3, pz - Math.sin(a) * q * b * 0.22, a, b * 0.22, h * 0.48, { rahmen: licht, glas: M.glasWarm(), dick: 0.14 })); kokoschnik(g, px, y + h + 0.2, pz, a, b * 0.62, { aussen: licht, innen: putz, tief: 0.2 }); }, x, z);
            g.add(prisma([[b * 0.56, 0], [b * 0.42, hd * 0.2], [b * 0.27, hd * 0.6], [b * 0.17, hd]], 4, schiefer, x, y + h + 0.2, z), klein(b * 0.42, 0.25, b * 0.42, licht, x, y + h + hd + 0.2, z), klein(0.1, 1.9, 0.1, gold(), x, y + h + hd + 0.4, z), netz(new THREE.SphereGeometry(0.24, 8, 6), gold(), x, y + h + hd + 1, z, 0, false));
        };
        for (let z = -81; z <= 81; z += 27) if (z) tuermchen(X + 2.2, H + 0.2, Math.sign(z) * Math.min(78.6, Math.abs(z)), 4.4, 5.2, 6.4);
        // Hauptportal: vorspringender Mittelbau, hoher Bogen, darüber Bogenfenster, Kielgiebel zwischen zwei Türmen
        g.add(kiste(4, 24, 16.4, putz, X - 1, 0, 0));
        const F = X - 3;
        [-8, -4.9, 4.9, 8].forEach(z => g.add(klein(0.5, 23, 0.8, licht, F - 0.15, 0.4, z)));
        [[12.2, 0.5], [17.6, 0.4], [23.6, 0.8]].forEach(([y, h]) => g.add(klein(0.9, h, 17.2, licht, F - 0.2, y, 0)));
        g.add(netz(rahmenGeo(6.6, 10.4, 0.8, 0.7, false), licht, F, 0, 0, -PI / 2, false), netz(scheibenGeo(6.6, 10.4, false), M.dunkel(), F - 0.05, 0, 0, -PI / 2, false));
        const halle = einmal('gumHalle', () => { const m = leuchtet(mat(0xffffff, { map: passage() }), 0.75, 0.35); m.emissiveMap = m.map; m.emissive = new THREE.Color(0xffffff); return m; });
        g.add(netz(new THREE.PlaneGeometry(6.2, 8), halle, F - 0.1, 4, 0, -PI / 2, false));
        [-2.05, 0, 2.05].forEach(z => g.add(klein(0.14, 7, 0.16, mat(0x6b4a2a), F - 0.16, 0, z)));
        g.add(klein(0.2, 0.2, 6.4, mat(0x6b4a2a), F - 0.18, 3.4, 0), klein(0.2, 0.2, 6.4, mat(0x6b4a2a), F - 0.18, 7, 0));
        [-3.2, 0, 3.2].forEach(z => fenster(g, F, 18.4, z, -PI / 2, 1.9, 4.4, { rahmen: licht, glas: M.glasWarm(), dick: 0.25 }));
        [-6.45, 6.45].forEach(z => [1.2, 13.2, 18.6].forEach((y, i) => fenster(g, F, y, z, -PI / 2, 1.5, i ? 3.6 : 5, { rahmen: licht, glas: M.glasWarm(), dick: 0.22 })));
        const s = netz(new THREE.PlaneGeometry(6.6, 2.5), mat(0xffffff, { map: leinwand(528, 200, (c) => { c.fillStyle = '#2f5d48'; c.fillRect(0, 0, 528, 200); c.fillStyle = '#f3e2b0'; c.font = '700 168px "PT Serif", Georgia, serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('ГУМ', 264, 108); }) }), 0, 0, 0, 0, false); s.position.set(F - 0.3, 15.1, 0); s.rotation.y = -PI / 2; g.add(s, klein(0.2, 2.9, 7, gold(), F - 0.12, 13.65, 0));
        kokoschnik(g, F - 0.1, 24.4, 0, -PI / 2, 7.4, { aussen: licht, innen: putz, tief: 0.9 });
        g.add(netz(new THREE.CircleGeometry(1.1, 20), gold(), F - 0.75, 26, 0, -PI / 2, false));
        [-6, 6].forEach(z => tuermchen(X - 0.9, 24.4, z, 4.2, 5.6, 9));
        // Lichterketten an Gesimsen, Pilastern und am Portal – nicht quer durch die Eingänge
        const lichter = [], xl = X - 0.75;
        const kette = (x, y, z) => { if (y > 11.6 ? Math.abs(z) > 8.6 : frei(z) && !tueren.some(t => Math.abs(z - t) < 5.8)) lichter.push([x, y, z]); };
        for (let z = -L / 2; z <= L / 2; z += 0.9) [6.2, 12.4, H + 1.5].forEach(y => kette(y > H ? xl - 0.1 : xl, y, z));
        for (let z = -L / 2; z <= L / 2; z += 9) for (let y = 1.2; y < H; y += 0.9) kette(xl, y, z);
        for (let y = 0.6; y <= 24; y += 0.9) [-8.4, 8.4].forEach(z => lichter.push([F - 0.35, y, z]));
        for (let a = 0; a <= PI; a += 0.12) lichter.push([F - 0.85, 7.1 + Math.sin(a) * 3.8, Math.cos(a) * 3.8]);
        g.add(lichterkette(lichter));
        return g;
    }
    // Blick in die Passage: Glastonne, Galerien, Brücken, Lichter
    const passage = () => leinwand(256, 330, (c, w, h) => {
        c.fillStyle = '#c9a877'; c.fillRect(0, 0, w, h);
        const v = c.createRadialGradient(128, 120, 4, 128, 120, 150); v.addColorStop(0, '#fff6df'); v.addColorStop(0.5, '#e8c994'); v.addColorStop(1, '#8a6238'); c.fillStyle = v; c.fillRect(0, 0, w, h);
        c.strokeStyle = 'rgba(120,150,165,.9)'; c.lineWidth = 3; for (let i = 1; i < 6; i++) { c.beginPath(); c.arc(128, 120, i * 21, PI, 0); c.stroke(); }
        for (let i = 0; i < 9; i++) { const a = PI + i * PI / 8; c.beginPath(); c.moveTo(128, 120); c.lineTo(128 + Math.cos(a) * 125, 120 + Math.sin(a) * 125); c.stroke(); }
        [[0, -1], [w, 1]].forEach(([x, s]) => [150, 205, 262].forEach((y, i) => { c.fillStyle = '#f4e6cb'; c.beginPath(); c.moveTo(x, y); c.lineTo(128 + s * 16, 122 + i * 7); c.lineTo(128 + s * 16, 126 + i * 7); c.lineTo(x, y + 14); c.fill(); }));
        c.fillStyle = '#b99566'; c.beginPath(); c.moveTo(0, h); c.lineTo(118, 146); c.lineTo(138, 146); c.lineTo(w, h); c.fill();
        c.fillStyle = 'rgba(255,240,200,.95)'; for (let i = 0; i < 24; i++) { const t = (i % 12 + 1) / 12, s = i < 12 ? -1 : 1; c.beginPath(); c.arc(128 + s * (12 + 100 * t * t), 118 - 18 * t, 1 + 3.4 * t, 0, 7); c.fill(); }
    });
    // Ladeneingang im GUM: Bogenportal mit Glastür, Schriftband und gestreifter Markise. Tür nach +z
    function portal(text, c, terrasse, puppen, laden) {
        const g = new THREE.Group(), stein = mat(0xf0e2cc), licht = mat(0xfaf1e0), messing = mat(0x8c6a35);
        // Blick in den Laden: Café mit Theke, Supermarkt mit Regalen, Mode mit Kleiderstangen
        const art = laden ? laden : terrasse ? 'cafe' : puppen ? 'mode' : 'markt';
        const innen = einmal('laden' + art, () => { const m = leuchtet(mat(0xffffff, { map: leinwand(256, 256, (k, w, h) => {
            const v = k.createLinearGradient(0, 0, 0, h); v.addColorStop(0, '#fff0cf'); v.addColorStop(0.6, '#e2bd86'); v.addColorStop(1, '#8a6238'); k.fillStyle = v; k.fillRect(0, 0, w, h);
            const rund = (x, y, r, c) => { k.fillStyle = c; k.beginPath(); k.arc(x, y, r, 0, 7); k.fill(); }, eck = (x, y, b, t, c) => { k.fillStyle = c; k.fillRect(x, y, b, t); };
            if (art === 'markt') for (let r = 0; r < 4; r++) for (let i = 0; i < 11; i++) { const c = ['#c4513a', '#5f8f56', '#4e7aa8', '#e0a93a', '#f3e6cc', '#8f5a9a'][(i * 5 + r * 2) % 6]; if (r % 2) rund(17 + i * 22, 86 + r * 42, 9, c); else eck(8 + i * 22, 72 + r * 42, 16, 24, c); if (!i) eck(4, 97 + r * 42, 248, 5, '#7a7f84'); }
            else if (art === 'buch') for (let r = 0; r < 4; r++) { eck(6, 98 + r * 40, 244, 6, '#6b4526'); for (let i = 0; i < 22; i++) { const h = 20 + (i * 7 + r * 5) % 11; eck(9 + i * 11, 98 + r * 40 - h, 9, h, ['#8f2f2a', '#2f5b7a', '#d9a441', '#3f6f5a', '#efe2cc', '#5a3f6b'][(i * 5 + r * 3) % 6]); } }
            else if (art === 'bank') { eck(0, 170, 256, 86, '#5a4a3a'); eck(0, 162, 256, 9, '#c9b58f'); [0, 1, 2].forEach(i => { const x = 14 + i * 80; eck(x, 88, 68, 74, '#bcd6dc'); eck(x, 84, 68, 5, '#8c6a35'); rund(x + 34, 122, 10, '#e8c9a8'); eck(x + 20, 132, 28, 30, '#2f4a6b'); eck(x + 18, 58, 32, 18, '#1d3b2e'); eck(x + 23, 64, 22, 5, '#7fe0a0'); }); }
            else if (art === 'zoo') { for (let r = 0; r < 2; r++) for (let i = 0; i < 3; i++) { const x = 10 + i * 82, y = 70 + r * 74; eck(x, y, 72, 52, '#3f9fb5'); eck(x, y + 43, 72, 9, '#d8c08a'); [0, 1, 2].forEach(f => { const X = x + 14 + f * 21, Y = y + 13 + (f * 13 + i * 7) % 24, F = ['#f08a2c', '#f6d04a', '#e2523f'][(f + i) % 3]; rund(X, Y, 5, F); eck(X - 9, Y - 3, 5, 6, F); }); eck(x + 8 + i * 6, y + 20, 3, 24, '#3f8f4f'); eck(x - 2, y - 4, 76, 5, '#33424f'); } eck(0, 214, 256, 42, '#8a5a34'); }
            else if (art === 'mode') [92, 176].forEach((y, r) => { eck(10, y - 16, 236, 4, '#5a4a3a'); for (let i = 0; i < 8; i++) { const x = 28 + i * 29, c = ['#9b3d5b', '#2f5f8b', '#d9a441', '#efe2cc', '#3f6f5a'][(i * 2 + r) % 5]; k.fillStyle = c; k.beginPath(); k.moveTo(x - 5, y - 10); k.lineTo(x + 5, y - 10); k.lineTo(x + 13, y + 50); k.lineTo(x - 13, y + 50); k.fill(); } });
            else { eck(0, 168, 256, 88, '#7a4a2a'); eck(0, 160, 256, 9, '#c99a5f'); eck(20, 84, 216, 5, '#7a4a2a'); eck(20, 126, 216, 5, '#7a4a2a'); for (let i = 0; i < 9; i++) { eck(28 + i * 24, 64, 12, 20, i % 2 ? '#f6efe0' : '#6f8f6a'); rund(34 + i * 24, 118, 8, i % 3 ? '#f6efe0' : '#b5553c'); } [60, 128, 196].forEach(x => { rund(x, 148, 13, '#d99a52'); rund(x, 143, 5, '#c4362a'); }); }
            [40, 100, 160, 220].forEach(x => rund(x, 28, 10, '#fffbe8'));
        }) }), 0.8, 0.3); m.emissiveMap = m.map; m.emissive = new THREE.Color(0xffffff); return m; });
        g.add(kiste(1.7, 8.6, 2.6, stein, -4.15, 0, 0), kiste(1.7, 8.6, 2.6, stein, 4.15, 0, 0), kiste(10, 2.6, 2.6, stein, 0, 8.6, 0));
        [-4.15, 4.15].forEach(x => g.add(klein(2, 0.8, 2.9, licht, x, 0, 0), klein(1, 6.6, 0.16, licht, x, 1.2, 1.32), klein(2, 0.4, 2.9, licht, x, 8.2, 0)));
        g.add(klein(10.6, 0.45, 3.2, licht, 0, 11, 0), klein(6.6, 8.6, 0.2, M.dunkel(), 0, 0, -0.9), netz(new THREE.PlaneGeometry(6.4, 6.6), innen, 0, 3.4, -0.75, 0, false));
        [-3.2, -1.15, 1.15, 3.2].forEach(x => g.add(klein(0.16, 6.8, 0.16, messing, x, 0, -0.6)));      // Glastür und Schaufenster
        [[0.1, 0.25], [4.6, 0.2], [6.7, 0.25]].forEach(([y, h]) => g.add(klein(6.5, h, 0.16, messing, 0, y, -0.6)));
        g.add(klein(0.1, 1.2, 0.12, gold(), -0.22, 2, -0.45), klein(0.1, 1.2, 0.12, gold(), 0.22, 2, -0.45), klein(0.08, 4.5, 0.14, messing, 0, 0.1, -0.6));
        const s = schild(text, 8.6, 1.7, c, '#ffffff'); s.position.set(0, 9.9, 1.36); g.add(s, klein(9, 2, 0.08, gold(), 0, 8.9, 1.28));
        for (let i = 0; i < 9; i++) { const m = klein(0.93, 0.12, 2.3, i % 2 ? mat(0xfaf3e6) : mat(c), -3.72 + i * 0.93, 7.9, 2.3); m.rotation.x = 0.34; m.castShadow = true; g.add(m, klein(0.93, 0.45, 0.06, i % 2 ? mat(0xfaf3e6) : mat(c), -3.72 + i * 0.93, 7.1, 3.4)); }
        if (terrasse) [-7.6, 7.6].forEach(x => {
            const holz = mat(0x6b4526), tuch = mat(0xfaf3e6);
            g.add(zylinder(0.75, 0.08, 16, holz, x, 1, 5.2), zylinder(0.07, 3.4, 6, holz, x, 0, 5.2), netz(prismaGeo([[2.1, 0], [2.1, 0.25], [0.05, 1.1]], 8), tuch, x, 3.1, 5.2));
            [-1.25, 1.25].forEach(q => { g.add(klein(0.6, 0.08, 0.6, holz, x + q, 0.6, 5.2), klein(0.08, 0.8, 0.6, holz, x + q * 1.22, 0.65, 5.2)); [-0.22, 0.22].forEach(a => [-0.22, 0.22].forEach(b => g.add(klein(0.06, 0.6, 0.06, holz, x + q + a, 0, 5.2 + b)))); });
            g.add(zylinder(0.09, 0.14, 8, tuch, x + 0.3, 1.08, 5));
        });
        if (puppen) puppen.farben.forEach((f, i) => { const p = puppe(puppen.art, f); p.position.set(i ? 6.4 : -6.4, 0, 0.9); p.rotation.y = i ? -0.3 : 0.3; g.add(p); });
        return { g, breite: 10, tiefe: 3, hoehe: 11.4, schildY: 13.6, schildVorn: true, schildBreite: 8.5 };
    }
    function puppe(art, c) {        // Schaufensterpuppe auf Sockel
        const g = new THREE.Group(), haut = mat(0xece2d4), stoff = mat(c);
        g.add(zylinder(0.7, 0.35, 20, mat(0x8a8f94)));
        if (art === 'kleid') g.add(netz(drehGeo([[0.8, 0.9], [0.62, 1.4], [0.42, 2], [0.24, 2.45], [0.34, 2.95], [0.3, 3.2], [0.1, 3.32]], 16), stoff), stab([-0.15, 0.35, 0], [-0.13, 1.1, 0], 0.09, 0.12, haut), stab([0.15, 0.35, 0], [0.13, 1.1, 0], 0.09, 0.12, haut), stab([0.3, 3.1, 0], [0.5, 2.3, 0.15], 0.09, 0.07, haut), stab([-0.3, 3.1, 0], [-0.42, 2.3, -0.1], 0.09, 0.07, haut));
        else {
            const hose = mat(0x2c3444), rumpf = netz(drehGeo([[0.36, 1.75], [0.34, 2.2], [0.42, 2.9], [0.36, 3.15], [0.12, 3.3]], 16), stoff); rumpf.scale.z = 0.68;
            g.add(rumpf, stab([-0.18, 0.35, 0], [-0.17, 1.85, 0], 0.13, 0.17, hose), stab([0.18, 0.35, 0], [0.17, 1.85, 0], 0.13, 0.17, hose), stab([0.42, 3.05, 0], [0.5, 1.95, 0.05], 0.12, 0.1, stoff), stab([-0.42, 3.05, 0], [-0.5, 1.95, 0.05], 0.12, 0.1, stoff), klein(0.1, 0.75, 0.05, mat(0xb8392b), 0, 2.4, 0.28));
        }
        const kopf = netz(new THREE.SphereGeometry(0.24, 14, 10), haut, 0, 3.62, 0); kopf.scale.y = 1.2; g.add(kopf, zylinder(0.09, 0.25, 8, haut, 0, 3.22, 0));
        return g;
    }

    // ---------------- Historisches Museum, Auferstehungstor, Kasaner Kathedrale ----------------
    function museum() {     // Front nach Süden (+z)
        const g = new THREE.Group(), R = M.rot(), w = M.weiss(), silber = einmal('mSilber', () => mat(0xcfd6d8));
        g.add(block(36, 19, 20, R), kiste(36.6, 1.1, 20.6, M.stein()));
        [6.4, 12.8, 18.4].forEach(y => g.add(klein(36.7, 0.45, 20.7, w, 0, y, 0)));
        for (let i = 0; i < 9; i++) { const x = (i - 4) * 3.1; if (Math.abs(x) > 1.6) fenster(g, x, 1.8, 10, 0, 1.4, 3.4, { glas: M.glasWarm() }); if (Math.abs(x) < 6.5) { fenster(g, x, 7.8, 10, 0, 1.5, 3.8, { glas: M.glasWarm() }); fenster(g, x, 14, 10, 0, 1.3, 3.2, { glas: M.glas() }); } kokoschnik(g, x, 18.8, 10, 0, 2.9, {}); }
        [-1, 1].forEach(s => { for (let i = 0; i < 5; i++) { const z = (i - 2) * 3.6; [[1.8, 3.4], [7.8, 3.8], [14, 3.2]].forEach(([y, h]) => fenster(g, s * 18, y, z, s * PI / 2, 1.4, h, { glas: i % 2 ? M.glas() : M.glasWarm() })); kokoschnik(g, s * 18, 18.8, z, s * PI / 2, 3.2, {}); } });
        g.add(masst(prisma([[9.6, 0], [2.5, 6.5]], 4, silber, 0, 18.9, -0.5), 1.85, 1, 1));
        const t = (x, z, b, h, hd, adler) => {
            g.add(block(b, h, b, R, x, 0, z), gesims(b / 2, 4, w, x, h - 0.6, z, 0.8, 0.4), gesims(b / 2, 4, w, x, h * 0.62, z, 0.5, 0.25), gesims(b / 2, 4, w, x, 6.4, z, 0.45, 0.2), gesims(b / 2, 4, w, x, 12.8, z, 0.45, 0.2));
            rundum(4, b / 2, (px, pz, a) => {
                if (a > 3 && a < 3.3) return;
                fenster(g, px, 2.2, pz, a, b * 0.3, 3.2, { glas: M.glasWarm() }); fenster(g, px, 8, pz, a, b * 0.34, 3.6, { glas: M.glas() });
                fenster(g, px, h * 0.62 + 1, pz, a, b * 0.36, h * 0.38 - 2.6, { glas: M.dunkel(), dick: 0.26 }); kokoschnik(g, px, h + 0.1, pz, a, b * 0.72, {});
            }, x, z);
            fialeKlein(x, z, b / 2, h + 0.1);
            zelt(g, b * 0.43, hd, 8, silber, x, h + 0.4, z, { grate: w, gauben: 1 });
            g.add(klein(0.12, 2, 0.12, gold(), x, h + hd, z), netz(new THREE.SphereGeometry(0.3, 8, 6), gold(), x, h + hd + 0.7, z, 0, false));
            if (adler) [-1, 1].forEach(s => { const f = klein(0.9, 0.35, 0.1, gold(), x + s * 0.42, h + hd + 1.8, z); f.rotation.z = s * 0.6; g.add(f); });
        };
        const fialeKlein = (x, z, r, y) => [-1, 1].forEach(a => [-1, 1].forEach(b => g.add(prisma([[0.3, 0], [0.3, 1], [0.42, 1.1], [0, 2.6]], 4, w, x + a * r, y, z + b * r, false))));
        t(-17, 8, 6, 21, 9); t(17, 8, 6, 21, 9); t(-9.6, 9, 4.8, 27, 13, true); t(9.6, 9, 4.8, 27, 13, true); t(-15, -8, 5, 22, 9); t(15, -8, 5, 22, 9);
        // Eingang mit Vorhalle und Freitreppe
        g.add(block(6.4, 5.4, 1.8, R, 0, 0, 10.9), klein(6.8, 0.4, 2.1, w, 0, 5.2, 10.9));
        kokoschnik(g, 0, 5.6, 11.4, 0, 5.4, { tief: 0.45 }); torFluegel(g, 0, 0.45, 11.8, 0, 2.2, 3.8);
        g.add(klein(7, 0.45, 1.6, M.stein(), 0, 0, 12.4));
        return g;
    }
    // Auferstehungstor: zwei Durchfahrten, dazwischen die Iwerskaja-Kapelle. Breite 14,8, Front +z
    function auferstehungstor() {
        const g = new THREE.Group(), R = M.rot(), w = M.weiss();
        [[-6.4, 2], [0, 2.8], [6.4, 2]].forEach(([x, b]) => { g.add(block(b, 11, 4, R, x, 0, 0), klein(b + 0.3, 1, 4.3, M.stein(), x, 0, 0)); [-1, 1].forEach(s => g.add(klein(0.35, 9.6, 0.3, w, x + s * (b / 2 - 0.2), 1, 2.05))); });
        g.add(block(14.8, 4.4, 4, R, 0, 6.8, 0));
        [-3.4, 3.4].forEach(x => {
            [0, PI].forEach(a => g.add(netz(rahmenGeo(4, 6.8, 0.4, 0.3, false), w, x, 0, a ? -2 : 2, a, false)));
            const ecke = (s) => { const f = new THREE.Shape(); f.moveTo(s * 2, 4.8); f.lineTo(s * 2, 6.85); f.lineTo(0, 6.85); f.absarc(0, 4.8, 2, PI / 2, s > 0 ? 0 : PI, s > 0); return netz(new THREE.ExtrudeGeometry(f, { depth: 4, bevelEnabled: false, curveSegments: 6 }), mat(0xb0503e), x, 0, -2, 0, false); };
            g.add(ecke(1), ecke(-1));
        });
        g.add(klein(15.2, 0.5, 4.5, w, 0, 7.4 + 1.2, 0), klein(15.4, 0.7, 4.7, w, 0, 11, 0));
        for (let i = 0; i < 7; i++) fenster(g, (i - 3) * 2.05, 9.2, 2, 0, 0.8, 1.5, { glas: M.dunkel(), dick: 0.16 });
        [-3.7, 3.7].forEach(x => {
            g.add(block(5.4, 5.4, 3.6, R, x, 11.6, 0), klein(5.8, 0.5, 4, w, x, 16.8, 0));
            [-1.35, 1.35].forEach(q => [0, PI].forEach(a => fenster(g, x + q, 12.6, a ? -1.8 : 1.8, a, 1.1, 2.9, { glas: M.dunkel(), dick: 0.25 })));
            [-1.35, 1.35].forEach(q => kokoschnik(g, x + q, 17.2, 1.8, 0, 2.4, {}));
            zelt(g, 1.9, 8, 8, M.dach(), x, 17.2, 0, { gauben: 1 });
            [-1, 1].forEach(s => g.add(klein(0.55, 0.22, 0.08, gold(), x + s * 0.26, 26.4, 0))); g.add(klein(0.1, 1.8, 0.1, gold(), x, 25, 0));
        });
        // Kapelle der Gottesmutter von Iwerien: grün, blaues Sternendach
        g.add(klein(2.6, 4.2, 1.4, mat(0x3f7f68), 0, 0, 2.7), klein(2.9, 0.3, 1.7, gold(), 0, 4.2, 2.7)); fenster(g, 0, 0.5, 3.4, 0, 1.1, 2.6, { rahmen: gold(), glas: M.glasWarm(), dick: 0.14 });
        const k = kuppel(0.75, 1.5, 'rippen', '#2a62ad', '#3a78c4', 10); k.position.set(0, 4.5, 2.7); g.add(k); kreuz(g, 0, 6.2, 2.7, 0.7);
        return g;
    }
    // Kasaner Kathedrale: rot-weiß, Pyramide aus Kokoschniki, Goldkuppel, Zeltglockenturm. 10 × 12, Front +z
    function kasaner() {
        const g = new THREE.Group(), R = M.rot(), w = M.weiss(), gr = M.gruen();
        g.add(block(10, 5, 12, R), klein(10.4, 0.8, 12.4, M.stein(), 0, 0, 0), klein(10.5, 0.4, 12.5, w, 0, 4.8, 0), prisma([[5.2, 0], [3.7, 1.4]], 4, gr, 0, 5.2, 0), block(7.4, 8.6, 7.4, R, 0, 0, -0.6), klein(7.8, 0.4, 7.8, w, 0, 8.4, -0.6));
        rundum(4, 1, (sx, sz, a) => { const x = sx * 5, z = sz * 6, n = Math.abs(sx) > 0.5 ? 4 : 3; for (let i = 0; i < n; i++) { const q = (i - (n - 1) / 2) * 2.9; if (a === 0 && i === 1) { torFluegel(g, x, 0, z, 0, 1.6, 2.9); continue; } if (a === 0) continue; fenster(g, x + Math.cos(a) * q, 1.4, z - Math.sin(a) * q, a, 1.1, 2.3, { glas: M.glasWarm(), kiel: true }); } });
        [[4, 3.7, 8.8, 2.4, 3], [4, 3, 10.2, 2.6, 2], [4, 2.3, 11.5, 2.2, 1.8]].forEach(([, r, y, b, n], j) => {
            g.add(block(r * 2, 1.5, r * 2, R, 0, y - 0.2, -0.6));
            rundum(4, r, (x, z, a) => { for (let i = 0; i < n; i++) { const q = n < 2 ? 0 : (i - (Math.ceil(n) - 1) / 2) * b; kokoschnik(g, x + Math.cos(a) * q, y, z - 0.6 - Math.sin(a) * q, a, b * 0.98, { innen: j % 2 ? gr : R, tief: 0.25 }); } });
        });
        tambour(g, 1.5, 3.4, 0, 12.6, -0.6); const k = goldKuppel(2.1, 4.2, 10); k.position.set(0, 16, -0.6); g.add(k); kreuz(g, 0, 20.7, -0.6, 1.5);
        const gt = new THREE.Group(); gt.add(block(3, 7.6, 3, R), gesims(1.5, 4, w, 0, 7.2, 0, 0.5, 0.25)); glockenstube(gt, 1.4, 2.8, 7.6, 4); zelt(gt, 1.4, 4.6, 8, gr, 0, 10.5, 0, { grate: w });
        const k2 = goldKuppel(0.5, 1.1); k2.position.y = 15; gt.add(k2); kreuz(gt, 0, 16.2, 0, 0.8); gt.position.set(-3.4, 0, -4.4); g.add(gt);
        return g;
    }

    // ---------------- Lenin-Mausoleum ----------------
    // Stufen aus rotem Granit mit dunklen Labradorit-Bändern, Pfeilerhalle obenauf, Treppen zur Tribüne
    function mausoleum() {
        const g = new THREE.Group();
        const granit = (k, grund, punkte) => einmal(k, () => mat(0xffffff, { map: gekachelt(leinwand(256, 256, (c) => {
            c.fillStyle = grund; c.fillRect(0, 0, 256, 256);
            for (let i = 0; i < 2600; i++) { c.fillStyle = punkte[i % punkte.length]; c.fillRect(Math.random() * 256, Math.random() * 256, 1.6, 1.6); }
            c.fillStyle = 'rgba(0,0,0,.32)'; for (let y = 0; y < 256; y += 64) { c.fillRect(0, y, 256, 1.6); for (let x = 0; x < 256; x += 64) c.fillRect(x + (y / 64 % 2) * 32, y, 1.6, 64); }
            const v = c.createLinearGradient(0, 0, 256, 256); v.addColorStop(0, 'rgba(255,255,255,.1)'); v.addColorStop(0.5, 'rgba(255,255,255,0)'); v.addColorStop(1, 'rgba(255,255,255,.08)'); c.fillStyle = v; c.fillRect(0, 0, 256, 256);
        })) }));
        const rot = granit('gRot', '#8a3830', ['#a85046', '#6b2822', '#b8685c', '#4e1c18']), dunkel = granit('gDunkel', '#2b2a30', ['#45454f', '#1a191d', '#5a6272']), grau = granit('gGrau', '#97908c', ['#aaa39e', '#807974', '#bdb6b0']);
        // [Breite, Tiefe, Höhe, Material]
        let y = 0;
        [[24, 18, 0.7, dunkel], [23.4, 17.4, 2.7, rot], [23.8, 17.8, 0.28, dunkel], [19.6, 14.4, 1.9, rot], [20, 14.8, 0.28, dunkel], [16, 11.6, 1.6, rot], [16.4, 12, 0.26, dunkel], [12.8, 9.2, 1.4, rot], [13.2, 9.6, 0.24, dunkel], [10.2, 7.2, 0.7, rot]]
            .forEach(([w, d, h, m]) => { g.add(block(w, h, d, m, 0, y, 0)); y += h; });
        for (let i = 0; i < 6; i++) for (let j = 0; j < 4; j++) if (i === 0 || i === 5 || j === 0 || j === 3) g.add(klein(0.5, 1.9, 0.5, dunkel, (i - 2.5) * 1.7, y, (j - 1.5) * 1.85));
        g.add(block(7.6, 1.8, 4.6, rot, 0, y, 0), block(10, 0.45, 7, dunkel, 0, y + 1.9, 0), block(9.4, 0.5, 6.4, rot, 0, y + 2.35, 0), block(8, 0.35, 5.2, dunkel, 0, y + 2.85, 0));
        // Mittelblock mit der Inschrift über dem Eingang
        g.add(block(8.4, 3.5, 1.2, dunkel, 0, 2.9, 8.4), klein(8.8, 0.25, 1.5, rot, 0, 6.4, 8.4));
        const s = schild('ЛЕНИН', 7.2, 1.8, '#1b1a1e', '#b4483c'); s.position.set(0, 4.75, 9.02); g.add(s);
        const bronze = mat(0x9a7040), innen = einmal('mInnen', () => leuchtet(mat(0xffc27a, { emissive: 0xff9a3c }), 1.3, 0.55));
        g.add(klein(4.4, 0.4, 0.7, dunkel, 0, 2.7, 9.1), klein(0.7, 2.8, 0.7, dunkel, -1.85, 0, 9.1), klein(0.7, 2.8, 0.7, dunkel, 1.85, 0, 9.1), klein(3, 2.7, 0.08, innen, 0, 0, 9.03), klein(4.6, 0.16, 1.3, grau, 0, 0, 9.7));
        [-1, 1].forEach(q => { const f = klein(1.3, 2.55, 0.1, bronze, q * 1.42, 0.1, 9.9, PI / 2 - q * 0.22); g.add(f); });
        // Treppen zur Tribüne beiderseits des Mittelblocks
        [-1, 1].forEach(q => { for (let i = 0; i < 8; i++) g.add(klein(0.62, 3.4 - i * 0.42, 1.5, grau, q * (4.9 + i * 0.62), 0, 9.2)); g.add(klein(5.4, 0.9, 0.35, rot, q * 7.1, 0, 10.05)); });
        // Zuschauertribünen, davor Blumen; Absperrung aus Messingpfosten mit Ketten
        [-1, 1].forEach(q => {
            for (let j = 0; j < 5; j++) g.add(block(16, 0.62 * (5 - j), 1.7, grau, q * 21, 0, -3.4 + j * 1.7));
            const beet = klein(15.6, 0.35, 0.9, mat(0x47743f), q * 21, 0, 5.6); g.add(beet);
            for (let k = 0; k < 26; k++) g.add(netz(einmal('bluete', () => new THREE.IcosahedronGeometry(0.2, 0)), mat(k % 3 ? 0xc8302a : 0xf0e4d0), q * 21 - 7.5 + k * 0.6, 0.45, 5.45 + (k % 2) * 0.35, k, false));
            for (let k = 0; k < 4; k++) { const x = q * (3.6 + k * 2.6); g.add(netz(drehGeo([[0.24, 0], [0.22, 0.08], [0.06, 0.12], [0.06, 1], [0.12, 1.06], [0, 1.18]], 8), gold(), x, 0, 11.8, 0, false)); if (k) for (let i = 0; i < 4; i++) { const p = (t) => [x - q * 2.6 * t, 0.95 - Math.sin(PI * t) * 0.3, 11.8]; const st = stab(p(i / 4), p((i + 1) / 4), 0.035, 0.035, mat(0x8c2b28), 4); st.castShadow = false; g.add(st); } }
        });
        return { g, breite: 24, tiefe: 18, hoehe: 13.4, schildY: 18, schildBreite: 12, extra: [{ x: -21, z: 0.6, w: 16.4, d: 10.6 }, { x: 21, z: 0.6, w: 16.4, d: 10.6 }, { x: -7.2, z: 9.6, w: 5.6, d: 1.4 }, { x: 7.2, z: 9.6, w: 5.6, d: 1.4 }] };
    }

    // ---------------- Minin und Poscharski ----------------
    function mininPoscharski() {     // Front nach Norden (−z); Minin steht und weist zum Kreml (−x), Poscharski sitzt mit Schild
        const g = new THREE.Group(), stein = mat(0xa8705c), hell = mat(0x9a9590), B = einmal('bronze', () => mat(0x5f7a66, { emissive: 0x0c100c })), relief = mat(0x4d6353);
        g.add(kiste(6.4, 0.35, 4.8, hell), kiste(5.6, 0.45, 4, hell, 0, 0.35, 0), block(4.6, 2.8, 3, stein, 0, 0.8, 0), klein(5, 0.35, 3.4, stein, 0, 3.6, 0), klein(4.9, 0.3, 3.3, stein, 0, 0.8, 0));
        [-1, 1].forEach(s => { g.add(klein(3.6, 1.1, 0.1, relief, 0, 1.2, s * 1.52)); for (let i = 0; i < 9; i++) g.add(netz(einmal('rf', () => new THREE.CapsuleGeometry(0.11, 0.45, 2, 6)), B, -1.5 + i * 0.375, 1.68 + (i % 3) * 0.05, s * 1.6, 0, false)); });
        const kugel = (r, x, y, z) => netz(new THREE.SphereGeometry(r, 12, 10), B, x, y, z);
        const Y = 3.95;
        // Minin: Standbein, Spielbein, kurzer Kittel, Umhang, erhobener Arm
        const mx = -0.6;
        g.add(stab([mx - 0.25, Y, 0.1], [mx - 0.18, Y + 1.5, 0.05], 0.15, 0.24, B), stab([mx + 0.35, Y, -0.35], [mx + 0.18, Y + 1.5, -0.05], 0.15, 0.24, B), klein(0.3, 0.16, 0.55, B, mx - 0.27, Y, 0), klein(0.3, 0.16, 0.55, B, mx + 0.36, Y, -0.45));
        const kittel = netz(drehGeo([[0.52, 1.15], [0.42, 1.6], [0.34, 1.95], [0.46, 2.6], [0.42, 2.85], [0.14, 3.02]], 14), B, mx, Y, 0); kittel.scale.z = 0.75; g.add(kittel);
        g.add(stab([mx, Y + 2.95, 0], [mx, Y + 3.2, 0], 0.13, 0.12, B), kugel(0.27, mx, Y + 3.42, -0.03), kugel(0.17, mx, Y + 3.26, -0.17));
        g.add(stab([mx - 0.4, Y + 2.8, 0], [mx - 1.05, Y + 3.25, -0.12], 0.16, 0.12, B), stab([mx - 1.05, Y + 3.25, -0.12], [mx - 1.65, Y + 3.95, -0.2], 0.12, 0.08, B), kugel(0.12, mx - 1.7, Y + 4.03, -0.2));      // weist zum Kreml
        g.add(stab([mx + 0.42, Y + 2.78, 0], [mx + 0.85, Y + 2.15, -0.2], 0.15, 0.12, B), stab([mx + 0.85, Y + 2.15, -0.2], [mx + 1.05, Y + 1.75, -0.55], 0.11, 0.08, B));
        const mantel = netz(new THREE.LatheGeometry(V2([[0.8, 0.25], [0.62, 1.2], [0.5, 2.3], [0.42, 2.85]]), 10, -PI / 2, PI), einmal('bronze2', () => mat(0x5f7a66, { emissive: 0x0c100c, side: THREE.DoubleSide })), mx, Y, 0.16); g.add(mantel);
        // Poscharski: sitzt, ein Bein vorgestreckt, Schwert und runder Schild
        const px = 1.05;
        g.add(klein(1.15, 1.05, 1.1, B, px, Y, 0.35));
        const rumpf = netz(drehGeo([[0.46, 0], [0.36, 0.5], [0.45, 1.1], [0.4, 1.35], [0.13, 1.5]], 14), B, px, Y + 1, 0.25); rumpf.scale.z = 0.75; g.add(rumpf);
        g.add(kugel(0.26, px, Y + 2.85, 0.18), kugel(0.16, px, Y + 2.7, 0.04), stab([px, Y + 2.4, 0.22], [px, Y + 2.7, 0.2], 0.13, 0.12, B));
        g.add(stab([px - 0.22, Y + 1.05, 0.2], [px - 0.3, Y + 0.98, -0.75], 0.24, 0.18, B), stab([px - 0.3, Y + 0.98, -0.75], [px - 0.35, Y + 0.08, -0.95], 0.17, 0.12, B), stab([px + 0.24, Y + 1.05, 0.2], [px + 0.4, Y + 0.9, -0.6], 0.24, 0.18, B), stab([px + 0.4, Y + 0.9, -0.6], [px + 0.5, Y + 0.08, -0.45], 0.17, 0.12, B));
        g.add(stab([px - 0.4, Y + 2.25, 0.2], [px - 0.62, Y + 1.7, -0.25], 0.15, 0.11, B), stab([px - 0.62, Y + 1.7, -0.25], [px - 0.42, Y + 1.8, -0.6], 0.11, 0.08, B), stab([px + 0.4, Y + 2.25, 0.2], [px + 0.72, Y + 1.6, 0], 0.15, 0.11, B));
        g.add(stab([px - 0.42, Y + 0.05, -0.72], [px - 0.42, Y + 2.15, -0.6], 0.03, 0.05, B, 6), klein(0.4, 0.07, 0.08, B, px - 0.42, Y + 1.65, -0.63));
        const sch = netz(drehGeo([[0, 0.14], [0.35, 0.1], [0.66, 0], [0.7, -0.04], [0.64, -0.06]], 20), B, px + 0.98, Y + 0.75, -0.1); sch.rotation.set(0, 0, -PI / 2 + 0.25); g.add(sch);
        return g;
    }

    // ---------------- Bänke, Blumen, Tannen, Laternen ----------------
    function bank() {      // Sitzfläche nach +z
        const g = new THREE.Group(), holz = mat(0x8a5a34), eisen = mat(0x2f3438);
        for (let i = 0; i < 4; i++) g.add(klein(2.6, 0.07, 0.13, holz, 0, 0.62, -0.18 + i * 0.17));
        for (let i = 0; i < 3; i++) g.add(klein(2.6, 0.14, 0.06, holz, 0, 0.85 + i * 0.2, -0.32 - i * 0.05));
        [-1.05, 1.05].forEach(x => g.add(klein(0.09, 0.62, 0.6, eisen, x, 0, 0.05), klein(0.09, 0.85, 0.08, eisen, x, 0.6, -0.38), klein(0.09, 0.07, 0.62, eisen, x, 0.95, 0.02)));
        return g;
    }
    function blumenkuebel(c) {
        const g = new THREE.Group();
        g.add(netz(drehGeo([[0.75, 0], [0.8, 0.12], [0.7, 0.2], [1.05, 0.85], [1.12, 0.95], [1, 0.98], [0.95, 0.85], [0, 0.85]], 16), mat(0xcfc6b8)), masst(netz(new THREE.SphereGeometry(0.95, 12, 6, 0, PI * 2, 0, PI / 2), mat(0x47743f), 0, 0.85, 0), 1, 0.7, 1));
        for (let i = 0; i < 26; i++) { const a = i * 2.4, r = 0.92 * Math.sqrt(i / 26); g.add(masst(netz(einmal('bluete', () => new THREE.IcosahedronGeometry(0.2, 0)), mat(i % 4 ? c : 0xf6ead2), Math.sin(a) * r, 0.9 + Math.sqrt(1 - r * r) * 0.66, Math.cos(a) * r, i, false), 0.85)); }
        return g;
    }
    // Blautanne: Astkränze mit gezacktem Rand
    function tanne(gr) {
        const g = new THREE.Group(), n = 7;
        g.add(zylinder(0.2 * gr, 1.1 * gr, 6, mat(0x6a4a34)));
        for (let j = 0; j < n; j++) {
            const r = (1.95 - j * 0.26) * gr, y = (0.6 + j * 0.92) * gr, h = (2 - j * 0.1) * gr, pos = [], uv = [], Z = 18;
            for (let i = 0; i < Z; i++) {
                const p = (k) => { const w = (k + j * 0.5) * 2 * PI / Z, q = k % 2 ? 0.74 : 1; return [Math.sin(w) * r * q, k % 2 ? 0.24 * gr : 0, Math.cos(w) * r * q]; };
                pos.push(...p(i), ...p(i + 1), 0, h, 0, ...p(i + 1), ...p(i), 0, 0.5 * gr, 0); uv.push(...Array(12).fill(0));
            }
            const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.computeVertexNormals();
            g.add(netz(geo, mat(j % 2 ? 0x6b9398 : 0x5a8288), 0, y, 0));
        }
        return g;
    }
    // Kandelaber: gusseiserner Mast, geschwungene Arme, fünf Glaskugeln
    function kandelaber(licht) {
        const g = new THREE.Group(), e = mat(0x2c3634);
        g.add(netz(prismaGeo([[0.62, 0], [0.62, 0.3], [0.5, 0.35], [0.46, 1.1], [0.55, 1.2], [0.2, 1.4], [0.16, 3.2], [0.24, 3.3], [0.13, 3.45], [0.1, 6.6], [0.2, 6.7], [0.08, 6.9], [0.07, 7.6]], 8), e));
        rundum(4, 1.15, (x, z) => {
            g.add(stab([0, 6.2, 0], [x * 0.65, 5.95, z * 0.65], 0.06, 0.06, e, 5), stab([x * 0.65, 5.95, z * 0.65], [x, 6.35, z], 0.06, 0.05, e, 5), netz(prismaGeo([[0.1, 0], [0.2, 0.18]], 6), e, x, 6.3, z, 0, false));
            g.add(netz(einmal('kugel', () => new THREE.SphereGeometry(0.36, 12, 8)), licht, x, 6.8, z, 0, false));
        });
        g.add(netz(einmal('kugel2', () => new THREE.SphereGeometry(0.44, 12, 8)), licht, 0, 7.95, 0, 0, false), netz(prismaGeo([[0.1, 0], [0, 0.35]], 6), gold(), 0, 8.38, 0, 0, false));
        return g;
    }

    // ---------------- Menschen und Tauben ----------------
    // Ein Material für alle: Farben stecken in den Eckpunkten, jeder Mensch besteht aus fünf Netzen (Rumpf, Beine, Arme)
    const bunt = () => einmal('leute', () => new THREE.MeshLambertMaterial({ vertexColors: true }));
    function vereine(teile) {       // [[Geometrie, Farbe, Lage (Matrix4 oder [x, y, z, sx, sy, sz])], …]
        const pos = [], nor = [], col = [];
        teile.forEach(([geo, c, l]) => {
            const g = geo.index ? geo.toNonIndexed() : geo.clone(), f = new THREE.Color(c);
            if (l) g.applyMatrix4(l.isMatrix4 ? l : new THREE.Matrix4().compose(new THREE.Vector3(l[0], l[1], l[2]), new THREE.Quaternion(), new THREE.Vector3(l[3] ?? 1, l[4] ?? l[3] ?? 1, l[5] ?? l[3] ?? 1)));
            pos.push(...g.attributes.position.array); nor.push(...g.attributes.normal.array);
            for (let i = 0; i < g.attributes.position.count; i++) col.push(f.r, f.g, f.b);
        });
        const g = new THREE.BufferGeometry();
        g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
        return g;
    }
    // o: { frau, oben, hose, rock, haar, haut, hut, tasche }
    function figur(o = {}) {
        const g = new THREE.Group(), kugel = (r) => new THREE.SphereGeometry(r, 14, 10);
        const { frau = false, oben = 0xc8553d, hose = 0x2c3e50, rock = null, haar = 0x5a3a22, haut = 0xefc3a0, hut = null, tasche = null } = o, schuh = 0x33291f;
        const s = frau ? 0.24 : 0.29;
        const t = [
            [drehGeo(rock ? [[0.42, 0.72], [0.36, 0.95], [0.26, 1.22], [0.2, 1.38], [0.25, 1.62], [s, 1.8], [s * 0.8, 1.9], [0.09, 1.97]] : [[0.24, 0.98], [0.26, 1.1], [frau ? 0.2 : 0.25, 1.36], [s + 0.01, 1.65], [s, 1.8], [s * 0.78, 1.9], [0.09, 1.97]], 14), rock || oben, [0, 0, 0, 1, 1, 0.68]],
            [new THREE.CylinderGeometry(0.085, 0.095, 0.16, 8), haut, [0, 2, 0]],
            [kugel(0.19), haut, [0, 2.2, 0, 1, 1.18, 1.04]], [kugel(0.035), haut, [0, 2.18, 0.2]],
            [kugel(0.022), 0x2a211c, [-0.07, 2.24, 0.183]], [kugel(0.022), 0x2a211c, [0.07, 2.24, 0.183]], [new THREE.BoxGeometry(0.09, 0.015, 0.02), 0xa8584a, [0, 2.1, 0.185]],
            [new THREE.SphereGeometry(0.21, 14, 8, 0, PI * 2, 0, PI * 0.5), haar, [0, 2.25, -0.025, 1, 1.05, 1.06]], [kugel(0.19), haar, [0, 2.2, -0.055, 1.04, 1.12, 0.95]],
        ];
        if (rock) t.push([drehGeo([[0.255, 1.6], [s + 0.012, 1.8], [s * 0.8, 1.91]], 14), oben, [0, 0, 0, 1, 1, 0.7]]);
        else t.push([drehGeo([[0.262, 1.02], [0.268, 1.08]], 14), 0x4a3423, [0, 0, 0, 1, 1, 0.7]]);
        if (frau) t.push([kugel(0.18), haar, [0, 1.98, -0.1, 0.95, 1.25, 0.55]]);
        if (hut !== null) t.push([new THREE.SphereGeometry(0.225, 14, 6, 0, PI * 2, 0, PI * 0.5), hut, [0, 2.28, 0]], [new THREE.CylinderGeometry(0.2, 0.2, 0.025, 14), hut, [0, 2.29, 0.13]]);
        if (tasche !== null) t.push([new THREE.BoxGeometry(0.34, 0.46, 0.17), tasche, [0, 1.55, -0.27]], [new THREE.BoxGeometry(0.24, 0.18, 0.06), 0x2f3438, [0, 1.42, -0.37]]);      // Rucksack
        const teil = (geo, x, y) => { const n = netz(geo, bunt(), x, y, 0, 0, !x || Math.abs(x) < 0.2); n.receiveShadow = false; g.add(n); return n; };
        teil(vereine(t), 0, 0);
        const bein = vereine([[new THREE.CylinderGeometry(0.125, 0.085, 0.94, 8), rock ? haut : hose, [0, -0.47, 0]], [new THREE.BoxGeometry(0.15, 0.1, 0.32), schuh, [0, -0.95, 0.06]]]);
        const arm = vereine([[new THREE.CylinderGeometry(0.085, 0.07, 0.42, 8), oben, [0, -0.2, 0]], [new THREE.CylinderGeometry(0.065, 0.05, 0.36, 8), o.kurz ? haut : oben, [0, -0.56, 0.02]], [kugel(0.065), haut, [0, -0.78, 0.03]]]);
        g.userData.beine = [teil(bein, -0.125, 1), teil(bein, 0.125, 1)];
        g.userData.arme = [teil(arm, -s - 0.05, 1.8), teil(arm, s + 0.05, 1.8)];
        g.userData.arme[0].rotation.z = -0.1; g.userData.arme[1].rotation.z = 0.1;
        g.userData.einzeln = true;
        return g;
    }
    function tauben(orte) {     // [[x, z, dreh], …] – ein Netz für alle
        const k = (r) => new THREE.SphereGeometry(r, 8, 6);
        const geo = vereine([[k(0.16), 0x7d8590, [0, 0.26, 0, 0.85, 0.8, 1.45]], [k(0.09), 0x4f6a66, [0, 0.4, 0.17, 0.9, 1.3, 0.9]], [k(0.075), 0x6b7480, [0, 0.52, 0.21]], [new THREE.ConeGeometry(0.025, 0.09, 5).rotateX(PI / 2), 0x3a3530, [0, 0.51, 0.31]],
            [new THREE.BoxGeometry(0.13, 0.03, 0.24), 0x4b525c, [0, 0.28, -0.3]], [new THREE.CylinderGeometry(0.012, 0.012, 0.15, 4), 0xc0604a, [-0.05, 0.075, 0]], [new THREE.CylinderGeometry(0.012, 0.012, 0.15, 4), 0xc0604a, [0.05, 0.075, 0]]]);
        const n = new THREE.InstancedMesh(geo, bunt(), orte.length), d = new THREE.Object3D();
        n.userData.wort = 'golub'; n.castShadow = true; n.frustumCulled = false;
        const zustand = orte.map(([x, z, w]) => ({ x, z, w, y: 0, flieht: 0 }));
        n.userData.schritt = (zeit, dt, s) => {      // picken; wer zu nahe kommt, scheucht sie auf – sie flattern ein Stück weiter
            zustand.forEach((t, i) => {
                if (!t.flieht && Math.hypot(t.x - s.x, t.z - s.z) < 3.2) { t.flieht = 1.5; t.w = Math.atan2(t.x - s.x, t.z - s.z) + (i % 5 - 2) * 0.25; }
                if (t.flieht) { t.flieht = Math.max(0, t.flieht - dt); const v = dt * 6; const nx = t.x + Math.sin(t.w) * v, nz = t.z + Math.cos(t.w) * v; if (nx > -18 && nx < 27) t.x = nx; else t.w += PI; if (nz > -95 && nz < 68) t.z = nz; else t.w += PI; t.y = Math.sin(PI * t.flieht / 1.5) * 1.8; }
                d.position.set(t.x, t.y, t.z); d.rotation.set(t.flieht ? -0.2 : Math.max(0, Math.sin(zeit * 3 + i * 1.7)) * 0.5, t.w, t.flieht ? Math.sin(zeit * 40 + i) * 0.3 : 0); d.scale.setScalar(1.15); d.updateMatrix(); n.setMatrixAt(i, d.matrix);
            });
            n.instanceMatrix.needsUpdate = true;
        };
        n.userData.schritt(0, 0, { x: 999, z: 999 });
        return n;
    }

    return { turm, iwan, kathedrale, basilius, gum, portal, museum, auferstehungstor, kasaner, mausoleum, mininPoscharski, bank, blumenkuebel, tanne, kandelaber, figur, tauben };
};
