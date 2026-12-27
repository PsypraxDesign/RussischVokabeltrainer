// Psychologisches Labor in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/psikhlab.py), der Rest aus static/raum3d_zimmer.js.
// Dazu für den Versuch „Metronom und Futter“: ein Pendel schwingt am Metronom, das Signallämpchen blinkt, das Messröhrchen füllt sich.
import { zimmer } from '/static/raum3d_zimmer.js';

const z = zimmer('psikhlab');
export const vorab = z.vorab;
export default function baue(k) {
    const raum = z.baue(k), aktion = raum.aktion, THREE = k.THREE;
    const stab = new THREE.Group(), gold = new THREE.MeshStandardMaterial({ color: 0xf0c040, emissive: 0x805500 });
    const arm = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.34, 8), gold);
    const gewicht = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.045, 0.04), gold);
    arm.position.y = 0.17; gewicht.position.y = 0.25; stab.add(arm, gewicht);
    stab.position.set(0.56, 0.8, -2.72); stab.visible = false;
    const saft = new THREE.Mesh(new THREE.CylinderGeometry(0.026, 0.026, 1, 12), new THREE.MeshStandardMaterial({ color: 0x66ccff, emissive: 0x115588 }));
    saft.visible = false;
    [stab, arm, gewicht, saft].forEach(o => { o.userData.einzeln = true; });
    k.szene.add(stab, saft);
    raum.aktion = (name, d) => {
        if (name === 'metronom') { stab.visible = !!d; stab.rotation.x = d * 0.4; k.fordere(2); return true; }
        if (name === 'speichel') { saft.visible = d > 0; saft.scale.y = Math.max(0.001, d * 0.055); saft.position.set(1.46, 0.475 + d * 0.0275, -3.43); k.fordere(2); return true; }
        if (name === null) { stab.visible = false; saft.visible = false; }
        return aktion(name, d);
    };
    return raum;
}
