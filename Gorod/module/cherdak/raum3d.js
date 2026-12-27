// Dachboden in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/cherdak.py), der Rest aus static/raum3d_zimmer.js.
// Dazu hier: der Sonnenstrahl vom Dachfenster und der Staub darin (beides steht still, kostet also keine Bildrate).
import { zimmer } from '/static/raum3d_zimmer.js';

const z = zimmer('cherdak', (k, { THREE }) => {
    // Dachfenster (wie LUKE in cherdak.py) → heller Fleck auf dem Teppich
    const dach = (x) => 1.15 + (1.85 / 2.8) * Math.min(x, 5.6 - x);
    const oben = [[3.6, -2.6], [4.5, -2.6], [4.5, -1.7], [3.6, -1.7]].map(([x, zz]) => new THREE.Vector3(x, dach(x) - 0.01, zz));
    const unten = [[2.2, -2.75], [3.4, -2.75], [3.4, -1.55], [2.2, -1.55]].map(([x, zz]) => new THREE.Vector3(x, 0.03, zz));
    const punkte = [], farben = [];
    for (let i = 0; i < 4; i++) {
        const j = (i + 1) % 4;
        [[oben[i], 0.1], [unten[i], 0], [unten[j], 0], [oben[i], 0.1], [unten[j], 0], [oben[j], 0.1]].forEach(([p, a]) => { punkte.push(p.x, p.y, p.z); farben.push(1, 0.84, 0.55, a); });
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(punkte, 3));
    g.setAttribute('color', new THREE.Float32BufferAttribute(farben, 4));
    const strahl = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.FrontSide, toneMapped: false }));
    strahl.userData.einzeln = true; k.szene.add(strahl);

    let s = 7;
    const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
    const staub = [], mitte = (l, t) => l[0].clone().lerp(l[2], t);
    for (let i = 0; i < 260; i++) {
        const h = r(), a = r(), b = r();
        const o = oben[0].clone().lerp(oben[1], a).lerp(oben[3].clone().lerp(oben[2], a), b);
        const u = unten[0].clone().lerp(unten[1], a).lerp(unten[3].clone().lerp(unten[2], a), b);
        const p = o.lerp(u, h * 0.92);
        staub.push(p.x, p.y, p.z);
    }
    const sg = new THREE.BufferGeometry();
    sg.setAttribute('position', new THREE.Float32BufferAttribute(staub, 3));
    const flocken = new THREE.Points(sg, new THREE.PointsMaterial({ color: 0xffe2a8, size: 0.009, transparent: true, opacity: 0.75, depthWrite: false, toneMapped: false }));
    flocken.userData.einzeln = true; k.szene.add(flocken);
    return {};
});
export const vorab = z.vorab;
export default z.baue;
