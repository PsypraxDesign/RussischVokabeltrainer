// Arbeitszimmer in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/kabinet.py), der Rest aus static/raum3d_zimmer.js.
// Dazu: Geschichten dürfen den Blick selbst setzen (Figurenlage mit kamera: [x, z, ziel_x, ziel_y, ziel_z]),
// und Barsik kann sich auf das Schachbrett setzen (dedushka.katze = true).
import { zimmer } from '/static/raum3d_zimmer.js';

const z = zimmer('kabinet');
export const vorab = z.vorab;

function katze(k) {
    const { THREE } = k, g = new THREE.Group();
    const fell = new THREE.MeshStandardMaterial({ color: 0xd98a42, roughness: 0.85 }), hell = new THREE.MeshStandardMaterial({ color: 0xf2d9b4, roughness: 0.85 });
    const dunkel = new THREE.MeshStandardMaterial({ color: 0x2a1d14, roughness: 0.5 });
    const teil = (geo, mat, x, y, zz, sx = 1, sy = 1, sz = 1, rx = 0, rz = 0) => {
        const m = new THREE.Mesh(geo, mat); m.position.set(x, y, zz); m.scale.set(sx, sy, sz); m.rotation.set(rx, 0, rz); m.userData.einzeln = true; g.add(m); return m;
    };
    const ku = (r) => new THREE.SphereGeometry(r, 18, 12);
    teil(ku(0.11), fell, 0, 0.11, -0.03, 1, 1.05, 1.15);                       // Hinterteil
    teil(ku(0.085), fell, 0, 0.19, 0.02, 1, 1.25, 0.95);                       // Brust
    teil(ku(0.055), hell, 0, 0.17, 0.075, 1, 1.3, 0.6);
    teil(ku(0.082), fell, 0, 0.335, 0.05);                                     // Kopf
    teil(ku(0.036), hell, 0, 0.31, 0.118, 1.2, 0.85, 0.8);
    teil(ku(0.01), dunkel, 0, 0.325, 0.152);
    [-1, 1].forEach(s => {
        teil(new THREE.ConeGeometry(0.034, 0.07, 10), fell, s * 0.048, 0.412, 0.042, 1, 1, 0.7, 0, -s * 0.3);
        teil(ku(0.011), dunkel, s * 0.032, 0.35, 0.125, 1, 0.45, 0.6);           // zugekniffene Augen
    });
    teil(new THREE.CapsuleGeometry(0.026, 0.13, 6, 10), fell, -0.045, 0.085, 0.085);      // Vorderbein
    teil(new THREE.CapsuleGeometry(0.026, 0.09, 6, 10), fell, 0.052, 0.235, 0.115, 1, 1, 1, -0.75, 0.2);   // Pfote am Maul: er wäscht sich
    teil(ku(0.032), hell, 0.035, 0.29, 0.145, 1, 0.9, 0.8);
    const bahn = new THREE.CatmullRomCurve3([[0.05, 0.05, -0.13], [0.16, 0.035, -0.05], [0.17, 0.03, 0.08], [0.07, 0.03, 0.15]].map(p => new THREE.Vector3(...p)));
    teil(new THREE.TubeGeometry(bahn, 24, 0.026, 10), fell, 0, 0, 0);
    teil(ku(0.026), hell, 0.07, 0.03, 0.15);
    return g;
}

export default function baue(k) {
    const raum = z.baue(k), aktion = raum.aktion, THREE = k.THREE;
    const barsik = katze(k), box = k.quader(0, 0, 0, 0.01, 0.01, 0.01);
    barsik.position.set(1.32, 0.615, -2.8); barsik.visible = false; k.szene.add(barsik);
    box.makeEmpty(); k.zone('kot', box); k.ding('kot', box);                // antippbar wie jedes Ding
    let fest = false;                                   // fester Blick: „wer spricht“ dreht dann nicht weg
    raum.aktion = (name, d) => {
        if (name === 'schau' && fest) return true;
        const erg = aktion(name, d);
        if (name === 'figuren') {
            const lagen = d ? Object.values(d).filter(Boolean) : [];
            barsik.visible = lagen.some(f => f.katze);
            if (barsik.visible) { box.min.set(1.14, 0.62, -2.97); box.max.set(1.5, 1.07, -2.63); } else box.makeEmpty();
            const c = lagen.map(f => f.kamera).find(Boolean);
            fest = !!c;
            if (c) k.geheZu({ x: c[0], z: c[1], auf: new THREE.Vector3(c[2], c[3], c[4]) });
            k.fordere(2);
        }
        return erg;
    };

    return raum;
}
