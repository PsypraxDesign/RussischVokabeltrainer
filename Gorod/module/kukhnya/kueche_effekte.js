// Küche in 3D – bewegte Effekte: Teilchen (Späne, Salz, Wasser, Mehl), Dampf, Topfinhalt, Herdglut.
// Alles in wenigen Instanzen-Netzen (je ein Zeichenaufruf), per update(dt) bewegt.
import { PLATZ } from './kueche_masse.js';

export function effekte(B) {
    const { k, THREE } = B;
    const wurzel = new THREE.Group(); wurzel.userData.einzeln = true; k.szene.add(wurzel);
    const hilf = new THREE.Object3D(), farbe = new THREE.Color();

    // ------------------------------------------------------------ Teilchen
    const N = 70, P = [];
    const tg = new THREE.BoxGeometry(1, 1, 1);
    const tm = new THREE.InstancedMesh(tg, new THREE.MeshStandardMaterial({ roughness: 0.8 }), N);
    tm.instanceMatrix.setUsage(THREE.DynamicDrawUsage); tm.frustumCulled = false; tm.castShadow = false; tm.receiveShadow = false; tm.userData.einzeln = true;
    for (let i = 0; i < N; i++) { P.push({ a: false, x: 0, y: 0, z: 0, vx: 0, vy: 0, vz: 0, t: 0, max: 1, s: 0.01, g: 1, boden: 0 }); hilf.position.set(0, -9, 0); hilf.scale.setScalar(0); hilf.updateMatrix(); tm.setMatrixAt(i, hilf.matrix); tm.setColorAt(i, farbe.set(0xffffff)); }
    wurzel.add(tm);
    let naechste = 0;
    function teilchen(x, y, z, vx, vy, vz, f, s = 0.012, max = 1, g = 1, boden = 0.93) {
        const p = P[naechste]; naechste = (naechste + 1) % N;
        Object.assign(p, { a: true, x, y, z, vx, vy, vz, t: 0, max, s, g, boden });
        const i = P.indexOf(p); tm.setColorAt(i, farbe.set(f)); tm.instanceColor.needsUpdate = true;
    }
    // ------------------------------------------------------------ Dampf
    const D = 18, dampf = [];
    const dm = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 7, 5), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.2, depthWrite: false }), D);
    dm.instanceMatrix.setUsage(THREE.DynamicDrawUsage); dm.frustumCulled = false; dm.userData.einzeln = true; dm.castShadow = false; dm.receiveShadow = false; dm.renderOrder = 5;
    for (let i = 0; i < D; i++) { dampf.push({ a: false, x: 0, y: 0, z: 0, t: 0, max: 2, r: 0.03, dx: 0 }); hilf.position.set(0, -9, 0); hilf.scale.setScalar(0); hilf.updateMatrix(); dm.setMatrixAt(i, hilf.matrix); }
    wurzel.add(dm);
    const quellen = new Map();            // name → { x, y, z, rate (je s), breite, rest }
    let dnext = 0;
    function dampfQuelle(name, x, y, z, rate, breite = 0.06) { if (!rate) { quellen.delete(name); return; } const q = quellen.get(name) || { rest: 0 }; Object.assign(q, { x, y, z, rate, breite }); quellen.set(name, q); }
    // ------------------------------------------------------------ Topfinhalt (Scheibe), Herdglut (Ring)
    const gefaesse = {};
    function gefaess(name, x, z, r, hoeheMax, boden = 0.93) {
        const mt = new THREE.MeshStandardMaterial({ color: 0xcfe3ee, roughness: 0.35 });
        const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.006, 22), mt); m.position.set(x, boden, z); m.visible = false; m.userData.einzeln = true; m.castShadow = false;
        wurzel.add(m);
        const f = { m, mt, x, z, r, hoeheMax, boden, level: 0, ziel: 0, farbe: new THREE.Color(0xcfe3ee), zielFarbe: new THREE.Color(0xcfe3ee), blasen: 0, schaum: 0 };
        gefaesse[name] = f; return f;
    }
    gefaess('kastryulya', PLATZ.kastryulya.x, PLATZ.kastryulya.z, 0.095, 0.1, 0.92);
    gefaess('skovoroda', PLATZ.skovoroda.x, PLATZ.skovoroda.z, 0.115, 0.012, 0.93);
    gefaess('miska', PLATZ.miska.x, PLATZ.miska.z, 0.13, 0.06, 0.93);
    const ringe = {};
    [['kastryulya', PLATZ.kastryulya.x, PLATZ.kastryulya.z, 0.115, 0.14], ['skovoroda', PLATZ.skovoroda.x, PLATZ.skovoroda.z, 0.14, 0.17]].forEach(([n, x, z, r1, r2]) => {
        const m = new THREE.Mesh(new THREE.RingGeometry(r1, r2, 24), new THREE.MeshBasicMaterial({ color: new THREE.Color(3.0, 0.9, 0.25), side: THREE.DoubleSide }));
        m.rotation.x = -Math.PI / 2; m.position.set(x, 0.934, z); m.visible = false; m.userData.einzeln = true; wurzel.add(m); ringe[n] = m;
    });

    function update(dt, zeit) {
        let rege = false;
        for (let i = 0; i < N; i++) {
            const p = P[i];
            if (!p.a) continue;
            rege = true;
            p.t += dt; p.vy -= 9.8 * p.g * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
            if (p.y < p.boden) { p.y = p.boden; p.vx *= 0.2; p.vz *= 0.2; p.vy = 0; if (p.t > p.max * 0.5) p.t = p.max; }
            if (p.t >= p.max) { p.a = false; hilf.position.set(0, -9, 0); hilf.scale.setScalar(0); }
            else { hilf.position.set(p.x, p.y, p.z); hilf.scale.setScalar(p.s * (p.t > p.max * 0.8 ? (p.max - p.t) / (p.max * 0.2) : 1)); }
            hilf.rotation.set(p.t * 5, p.t * 3, 0); hilf.updateMatrix(); tm.setMatrixAt(i, hilf.matrix);
        }
        if (rege) tm.instanceMatrix.needsUpdate = true;
        // Dampf erzeugen
        quellen.forEach(q => {
            q.rest += q.rate * dt;
            while (q.rest >= 1) {
                q.rest -= 1;
                const d = dampf[dnext]; dnext = (dnext + 1) % D;
                Object.assign(d, { a: true, x: q.x + (Math.random() - 0.5) * q.breite, y: q.y, z: q.z + (Math.random() - 0.5) * q.breite, t: 0, max: 1.6 + Math.random() * 0.8, r: 0.025, dx: (Math.random() - 0.5) * 0.04 });
            }
        });
        let dreg = false;
        for (let i = 0; i < D; i++) {
            const d = dampf[i];
            if (!d.a) continue;
            dreg = true;
            d.t += dt; d.y += (0.16 + d.t * 0.04) * dt; d.x += d.dx * dt;
            const f = d.t / d.max;
            if (f >= 1) { d.a = false; hilf.position.set(0, -9, 0); hilf.scale.setScalar(0); }
            else { hilf.position.set(d.x, d.y, d.z); hilf.scale.setScalar(d.r * (1 + f * 2.6) * Math.min(1, f * 6) * (1 - f * 0.4)); }
            hilf.rotation.set(0, 0, 0); hilf.updateMatrix(); dm.setMatrixAt(i, hilf.matrix);
        }
        if (dreg) dm.instanceMatrix.needsUpdate = true;
        // Inhalt der Gefäße: Höhe und Farbe nähern sich dem Ziel
        Object.values(gefaesse).forEach(f => {
            f.level += (f.ziel - f.level) * Math.min(1, dt * 3);
            f.farbe.lerp(f.zielFarbe, Math.min(1, dt * 2.2));
            f.mt.color.copy(f.farbe);
            f.m.visible = f.level > 0.02;
            f.m.position.y = f.boden + 0.014 + f.level * f.hoeheMax + (f.blasen ? Math.sin(zeit * 17 + f.x * 9) * 0.0025 * f.blasen : 0);
        });
        return rege || dreg || quellen.size > 0;
    }
    return {
        wurzel, teilchen, dampfQuelle, gefaesse, ringe, update,
        aktiv: () => P.some(p => p.a) || quellen.size > 0 || dampf.some(d => d.a),
        // Inhalt setzen: level 0..1, Farbe (Hex), sofort? (ohne Übergang)
        inhalt(name, level, f, sofort) {
            const g = gefaesse[name]; if (!g) return;
            g.ziel = level; if (f !== undefined) g.zielFarbe.set(f);
            if (sofort) { g.level = level; g.farbe.copy(g.zielFarbe); }
        },
        leer() { Object.values(gefaesse).forEach(g => { g.ziel = 0; g.level = 0; g.blasen = 0; g.m.visible = false; g.farbe.set(0xcfe3ee); g.zielFarbe.set(0xcfe3ee); }); },
    };
}
