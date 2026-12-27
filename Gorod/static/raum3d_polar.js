// Polarnacht für die Orte bei Murmansk (kpp, prichal): Himmelskuppel mit Sternen und Polarlicht, Mond, fallender Schnee.

const zufall = (s) => () => { s = (s * 16807) % 2147483647; return s / 2147483647; };

function malNacht(c, w, h) {
    const g = c.createLinearGradient(0, 0, 0, h);
    [[0, '#060b1f'], [0.5, '#0e1b3d'], [0.82, '#1d3560'], [1, '#33527e']].forEach(([a, f]) => g.addColorStop(a, f)); c.fillStyle = g; c.fillRect(0, 0, w, h);
    const r = zufall(4711);
    for (let i = 0; i < 700; i++) { c.fillStyle = `rgba(255,255,255,${0.25 + r() * 0.7})`; const q = r() < 0.06 ? 2.2 : 1.1; c.fillRect(r() * w, r() * h * 0.82, q, q); }
}
// Ein Vorhang aus Polarlicht: viele senkrechte, weiche Streifen entlang einer Wellenlinie (nahtlos über den Bildrand)
function malLicht(c, w, h) {
    c.clearRect(0, 0, w, h);
    const r = zufall(99);
    [[0.64, 0.30, '110,255,170', 2, 0.0], [0.52, 0.22, '90,230,200', 3, 1.7], [0.74, 0.18, '170,130,255', 4, 3.1]].forEach(([mitte, hoch, farbe, wellen, versatz]) => {
        for (let x = 0; x < w; x += 3) {
            const a = x / w * Math.PI * 2, y = h * (mitte + 0.07 * Math.sin(a * wellen + versatz) + 0.03 * Math.sin(a * (wellen * 3) + versatz));
            const staerke = Math.max(0, 0.5 + 0.5 * Math.sin(a * (wellen + 3) + versatz * 2)) * (0.55 + r() * 0.45), oben = y - h * hoch * (0.6 + r() * 0.6);
            const v = c.createLinearGradient(0, oben, 0, y + 8);
            v.addColorStop(0, `rgba(${farbe},0)`); v.addColorStop(0.75, `rgba(${farbe},${0.34 * staerke})`); v.addColorStop(0.93, `rgba(${farbe},${0.62 * staerke})`); v.addColorStop(1, `rgba(${farbe},0)`);
            c.fillStyle = v; c.fillRect(x, oben, 3, y + 8 - oben);
        }
    });
}

// o: mitte [x,z], mond [x,y,z], radius des Mondes, flocken, Schneefeld x1,z1,x2,z2. Gibt { ende() } zurück.
export function polarnacht(k, THREE, o) {
    const [mx, mz] = o.mitte;
    const kuppel = (tex, radius, extra) => {
        const n = new THREE.Mesh(new THREE.SphereGeometry(radius, 48, 20, 0, Math.PI * 2, 0, Math.PI * 0.54), new THREE.MeshBasicMaterial({ map: tex, side: THREE.BackSide, toneMapped: false, fog: false, ...extra }));
        n.position.set(mx, -2, mz); n.userData.einzeln = true; k.entsorge(n.geometry); k.entsorge(n.material); k.szene.add(n);
        return n;
    };
    kuppel(k.bild('polarnacht', 1024, 512, malNacht), 72);
    const licht = kuppel(k.bild('polarlicht', 1024, 512, malLicht), 68, { transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });

    const mondGeo = new THREE.SphereGeometry(o.radius || 0.3, 20, 14), mondStoff = new THREE.MeshBasicMaterial({ color: 0xfdf6da, toneMapped: false, fog: false });
    const mond = new THREE.Mesh(mondGeo, mondStoff); mond.position.set(...o.mond); mond.userData.einzeln = true; k.entsorge(mondGeo); k.entsorge(mondStoff); k.szene.add(mond);

    // Schnee: ein einziges Punktnetz, fällt langsam und beginnt oben neu
    const N = o.flocken || 420, P = new Float32Array(N * 3), r = zufall(1234);
    for (let i = 0; i < N; i++) P.set([o.x1 + r() * (o.x2 - o.x1), r() * 5, o.z1 + r() * (o.z2 - o.z1)], i * 3);
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(P, 3));
    const flocke = k.bild('flocke', 32, 32, (c) => { const g = c.createRadialGradient(16, 16, 1, 16, 16, 15); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(0, 0, 32, 32); });
    const stoff = new THREE.PointsMaterial({ map: flocke, size: 0.045, transparent: true, depthWrite: false, opacity: 0.85 });
    const schnee = new THREE.Points(geo, stoff); schnee.userData.einzeln = true; schnee.frustumCulled = false; schnee.raycast = () => {};
    k.entsorge(geo); k.entsorge(stoff); k.szene.add(schnee);

    let rest = 0, lauf = true;
    k.bewege((dt, zeit) => {
        rest += dt;
        if (rest < 1 / 30) return lauf;
        for (let i = 0; i < N; i++) {
            const j = i * 3;
            P[j] += Math.sin(zeit * 0.6 + i) * 0.002; P[j + 1] -= rest * (0.22 + (i % 7) * 0.02);
            if (P[j + 1] < 0) P[j + 1] += 5;
        }
        geo.attributes.position.needsUpdate = true;
        licht.rotation.y += rest * 0.012;
        rest = 0; k.fordere(1);
        return lauf;
    });
    return { ende() { lauf = false; } };
}
