// Город – Menschen für die 3D-Räume (Supermarkt, Flughafen …). Einbinden im Bauplan eines Moduls:
//   import { leute } from '/static/raum3d_leute.js';   const { mensch } = leute(k);
// Eine Figur steht mit dem Gesicht nach +z; ihr Kopf ist eine eigene Gruppe und kann sich zum Besucher drehen.
// Je Material ein Netz für den Körper und eins für den Kopf – rund 9 Zeichenaufrufe je Figur.

export function leute(k) {
    const { THREE, netz, stoff } = k;

    function gesicht(haut, brauen, frau) {
        return k.bild(`gesicht-${haut}-${brauen}-${frau}`, 256, 128, (c) => {
            c.fillStyle = haut; c.fillRect(0, 0, 256, 128);
            const x = 64, y = 62;
            c.fillStyle = 'rgba(214,120,110,.28)'; [-19, 19].forEach(d => { c.beginPath(); c.ellipse(x + d, y + 12, 8, 5, 0, 0, 7); c.fill(); });
            [-11, 11].forEach(d => {
                c.fillStyle = '#fff'; c.beginPath(); c.ellipse(x + d, y - 6, 5.5, 3.4, 0, 0, 7); c.fill();
                c.fillStyle = '#3a2a1e'; c.beginPath(); c.arc(x + d, y - 6, 2.6, 0, 7); c.fill();
                c.strokeStyle = brauen; c.lineWidth = frau ? 1.8 : 2.6; c.lineCap = 'round';
                c.beginPath(); c.moveTo(x + d - 6, y - 13); c.quadraticCurveTo(x + d, y - 16, x + d + 6, y - 13); c.stroke();
                if (frau) { c.strokeStyle = '#2a1c14'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(x + d - 5.5, y - 7.5); c.quadraticCurveTo(x + d, y - 11, x + d + 5.5, y - 7.5); c.stroke(); }
            });
            c.strokeStyle = 'rgba(120,70,50,.45)'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(x - 1, y - 2); c.quadraticCurveTo(x - 3.5, y + 7, x + 2, y + 8); c.stroke();
            c.strokeStyle = frau ? '#b84a4a' : '#9a5a4a'; c.lineWidth = frau ? 2.8 : 2; c.beginPath(); c.moveTo(x - 7, y + 17); c.quadraticCurveTo(x, y + 22, x + 7, y + 17); c.stroke();
        });
    }

    // o: { x, z, ry, haut, hautFarbe, brauen, haar, oben, aermel, hose, frau, muetze, tuch, sitzt, arme: 'vor' | 'unten',
    //      schuerze, kragen, schild, podest, beine (mit sitzt),
    //      haube: farbe (weißes Häubchen der Bedienung, dazu ein hoher Dutt), latz: farbe (Schürze mit Latz und Trägern),
    //      kappe: { farbe, band } (Dienstmütze mit Schirm), schulter: farbe (Schulterstücke), krawatte: farbe, halstuch: farbe }
    function mensch(o) {
        const g = new THREE.Group(); g.position.set(o.x, o.podest || 0, o.z); g.rotation.y = o.ry || 0; g.userData.einzeln = true;
        k.szene.add(g);
        const haut = stoff(o.haut || 0xe9bc9c, 0.6), kleid = stoff(o.oben ?? 0xffffff, 0.8), aermel = stoff(o.aermel ?? o.oben ?? 0xffffff, 0.8), hose = stoff(o.hose ?? 0x2c3e50, 0.8), haar = stoff(o.haar ?? 0x4a2c1a, 0.7);
        const teil = (geo, mat, x, y, z) => netz(geo, mat, x, y, z, g);
        const tief = o.sitzt ? -0.36 : 0;
        if (!o.sitzt) {
            [-0.09, 0.09].forEach(x => {
                teil(new THREE.CapsuleGeometry(0.072, 0.66, 3, 10), hose, x, 0.47, 0);
                teil(new THREE.BoxGeometry(0.1, 0.07, 0.25), stoff(0x1c1c1e, 0.5), x, 0.035, 0.04);
            });
        } else {
            [-0.1, 0.1].forEach(x => { const b = teil(new THREE.CapsuleGeometry(0.075, 0.36, 3, 10), hose, x, 0.55, 0.2); b.rotation.x = Math.PI / 2; });
            // beine: Unterschenkel und Schuhe dazu (wer auf einer Bank sitzt; hinter einem Tisch braucht man sie nicht)
            if (o.beine) [-0.1, 0.1].forEach(x => {
                teil(new THREE.CapsuleGeometry(0.066, 0.36, 3, 10), hose, x, 0.29, 0.43);
                teil(new THREE.BoxGeometry(0.1, 0.07, 0.25), stoff(0x1c1c1e, 0.5), x, 0.035, 0.5);
            });
        }
        const rumpf = new THREE.LatheGeometry([[0.001, 0.84], [0.155, 0.85], [0.168, 0.96], [0.148, 1.07], [0.172, 1.24], [0.192, 1.36], [0.13, 1.42], [0.058, 1.45], [0.05, 1.5]].map(([r, y]) => new THREE.Vector2(r, y)), 16);
        rumpf.scale(1, 1, 0.62);
        teil(rumpf, kleid, 0, tief, 0);
        if (o.schuerze !== undefined) teil(new THREE.BoxGeometry(0.3, 0.52, 0.02), stoff(o.schuerze, 0.8), 0, 1.02 + tief, 0.105);
        if (o.latz !== undefined) {
            const mat = stoff(o.latz, 0.8), rock = new THREE.CylinderGeometry(0.178, 0.215, 0.36, 18, 1, true, -1.15, 2.3); rock.scale(1, 1, 0.68);
            teil(rock, mat, 0, 0.88 + tief, 0.004);
            const bund = new THREE.CylinderGeometry(0.16, 0.162, 0.035, 18, 1, true); bund.scale(1, 1, 0.66); teil(bund, mat, 0, 1.065 + tief, 0);
            const latz = teil(new THREE.BoxGeometry(0.17, 0.19, 0.012), mat, 0, 1.17 + tief, 0.109); latz.rotation.x = 0.07;
            [-1, 1].forEach(s => { const tr = teil(new THREE.BoxGeometry(0.03, 0.18, 0.012), mat, s * 0.078, 1.335 + tief, 0.101); tr.rotation.x = -0.32; tr.rotation.z = s * 0.06; });
        }
        if (o.kragen !== undefined) { [-1, 1].forEach(s => { const kr = teil(new THREE.BoxGeometry(0.03, 0.2, 0.012), stoff(o.kragen, 0.7), s * 0.035, 1.33 + tief, 0.108); kr.rotation.z = s * 0.35; }); }
        if (o.krawatte !== undefined) teil(new THREE.BoxGeometry(0.036, 0.24, 0.01), stoff(o.krawatte, 0.7), 0, 1.25 + tief, 0.113);
        if (o.halstuch !== undefined) { const t = new THREE.SphereGeometry(0.05, 10, 8); t.scale(1.5, 0.7, 0.7); teil(t, stoff(o.halstuch, 0.7), 0, 1.4 + tief, 0.07); }
        if (o.schulter !== undefined) [-1, 1].forEach(s => { const sch = teil(new THREE.BoxGeometry(0.1, 0.014, 0.055), stoff(o.schulter, 0.5, 0.3), s * 0.15, 1.385 + tief, 0); sch.rotation.z = -s * 0.28; });
        if (o.schild) teil(new THREE.BoxGeometry(0.07, 0.035, 0.01), stoff(0xffffff, 0.5), -0.09, 1.3 + tief, 0.11);
        // Arme
        [-1, 1].forEach(s => {
            const vor = o.arme === 'vor';
            const ob = teil(new THREE.CapsuleGeometry(0.046, 0.24, 3, 8), aermel, s * 0.215, 1.22 + tief, vor ? 0.03 : 0);
            ob.rotation.x = vor ? -0.35 : 0; ob.rotation.z = s * 0.1;
            const un = teil(new THREE.CapsuleGeometry(0.04, 0.22, 3, 8), aermel, s * (vor ? 0.2 : 0.235), (vor ? 1.07 : 0.93) + tief, vor ? 0.19 : 0);
            un.rotation.x = vor ? -1.25 : 0; un.rotation.z = vor ? -s * 0.2 : s * 0.05;
            teil(new THREE.SphereGeometry(0.046, 10, 8), haut, s * (vor ? 0.17 : 0.24), (vor ? 1.03 : 0.77) + tief, vor ? 0.33 : 0);
        });
        // Kopf: eigene Gruppe, damit er sich zum Besucher drehen kann
        const kopf = new THREE.Group(); kopf.position.set(0, 1.585 + tief, 0); g.add(kopf);
        const kg = new THREE.SphereGeometry(0.105, 24, 18); kg.scale(0.93, 1.12, 1);
        netz(kg, new THREE.MeshStandardMaterial({ map: gesicht(o.hautFarbe || '#e9bc9c', o.brauen || '#4a2c1a', !!o.frau), roughness: 0.62 }), 0, 0, 0, kopf);
        netz(new THREE.CylinderGeometry(0.045, 0.05, 0.1, 10), haut, 0, -0.11, 0, kopf);
        [-1, 1].forEach(s => netz(new THREE.SphereGeometry(0.022, 8, 6), haut, s * 0.098, -0.005, 0, kopf));
        if (!o.tuch) {
            const hg = new THREE.SphereGeometry(0.112, 20, 12, 0, Math.PI * 2, 0, Math.PI * 0.52); hg.scale(0.95, 1.1, 1.03);
            const h = netz(hg, haar, 0, 0.012, -0.012, kopf); h.rotation.x = -0.42;
            if (o.frau) { const zopf = new THREE.SphereGeometry(0.1, 14, 10); zopf.scale(1, 1.25, 0.7); netz(zopf, haar, 0, -0.04, -0.07, kopf); netz(new THREE.SphereGeometry(0.05, 10, 8), haar, 0, 0.06, -0.125, kopf); }
        } else {
            const tg = new THREE.SphereGeometry(0.118, 20, 14, 0, Math.PI * 2, 0, Math.PI * 0.62); tg.scale(0.98, 1.12, 1.06);
            const t = netz(tg, stoff(o.tuch, 0.85), 0, 0.01, -0.012, kopf); t.rotation.x = -0.32;
            netz(new THREE.SphereGeometry(0.035, 8, 6), stoff(o.tuch, 0.85), 0, -0.12, 0.085, kopf);
        }
        if (o.muetze !== undefined) netz(new THREE.CylinderGeometry(0.1, 0.104, 0.075, 18), stoff(o.muetze, 0.7), 0, 0.115, -0.008, kopf);
        if (o.haube !== undefined) {
            const mat = stoff(o.haube, 0.75), band = netz(new THREE.TorusGeometry(0.107, 0.012, 6, 20, Math.PI), mat, 0, 0.022, -0.012, kopf); band.scale.set(1, 1.03, 1.6); band.rotation.x = -0.22;
            for (let i = 0; i < 9; i++) { const a = Math.PI * (0.2 + 0.075 * i); netz(new THREE.SphereGeometry(0.019, 7, 5), mat, Math.cos(a) * 0.114, 0.03 + Math.sin(a) * 0.114, -0.026, kopf); }
            const dutt = new THREE.SphereGeometry(0.058, 14, 10); dutt.scale(1.1, 0.85, 1); netz(dutt, haar, 0, 0.15, -0.055, kopf);
        }
        if (o.kappe) {          // Dienstmütze: Band, breiter Deckel, schwarzer Schirm, Abzeichen
            const tuchK = stoff(o.kappe.farbe, 0.75), band = stoff(o.kappe.band ?? o.kappe.farbe, 0.6);
            netz(new THREE.CylinderGeometry(0.106, 0.104, 0.04, 20), band, 0, 0.095, -0.006, kopf);
            const deckel = netz(new THREE.CylinderGeometry(0.135, 0.108, 0.05, 20), tuchK, 0, 0.138, -0.012, kopf); deckel.rotation.x = -0.1;
            const schirm = netz(new THREE.CylinderGeometry(0.1, 0.1, 0.008, 18, 1, false, -Math.PI / 2 + 0.25, Math.PI - 0.5), stoff(0x141416, 0.3), 0, 0.074, 0.045, kopf);
            schirm.rotation.x = 0.28;
            netz(new THREE.SphereGeometry(0.016, 8, 6), stoff(0xd6a446, 0.35, 0.8), 0, 0.118, 0.1, kopf);
        }
        [g, kopf].forEach(gruppe => {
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
        });
        g.traverse(n => { n.userData.einzeln = true; });
        const hoehe = 1.585 + tief + (o.podest || 0);
        return { g, kopf, kopfPunkt: new THREE.Vector3(o.x, hoehe + 0.2, o.z), ry: o.ry || 0, x: o.x, z: o.z, y: hoehe };
    }

    // Köpfe drehen sich zum Besucher, wenn er in der Nähe ist (im jedesBild des Bauplans aufrufen)
    function schaut(liste, dt, s) {
        liste.forEach(p => {
            const dx = s.x - p.x, dz = s.z - p.z, nah = Math.hypot(dx, dz) < 5.5;
            let ziel = nah ? Math.atan2(dx, dz) - p.ry : 0;
            while (ziel > Math.PI) ziel -= Math.PI * 2;
            while (ziel < -Math.PI) ziel += Math.PI * 2;
            ziel = Math.abs(ziel) > 1.7 ? 0 : Math.max(-1.05, Math.min(1.05, ziel));
            p.kopf.rotation.y += (ziel - p.kopf.rotation.y) * Math.min(1, dt * 4);
        });
    }

    return { mensch, schaut };
}
