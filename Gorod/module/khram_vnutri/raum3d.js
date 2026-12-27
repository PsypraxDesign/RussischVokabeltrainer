// In der Kathedrale in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/khram_vnutri.py), der Rest aus static/raum3d_zimmer.js.
// Hier nur: der Priester bekommt Gewand (Rýassa), Bart und Brustkreuz – die gemeinsamen Figuren kennen nur Hemd und Hose.
import { zimmer } from '/static/raum3d_zimmer.js';

const z = zimmer('khram_vnutri', (k, { koepfe, THREE }) => {
    const stoff = k.stoff(0x23232a, 0.85), gold = k.stoff(0xd9ae5c, 0.3, 0.9), haar = k.stoff(0x4a3a2c, 0.75);
    const fertig = new WeakSet();
    function kleide(g) {
        const teil = (geo, mat, x, y, z0, eltern = g) => { const n = new THREE.Mesh(geo, mat); n.position.set(x, y, z0); n.userData.einzeln = true; eltern.add(n); return n; };
        const rock = new THREE.CylinderGeometry(0.17, 0.27, 1.02, 22, 1, true); rock.scale(1, 1, 0.68);
        teil(rock, stoff, 0, 0.55, 0);
        teil(new THREE.TorusGeometry(0.11, 0.006, 6, 24, Math.PI), gold, 0, 1.38, 0.108).rotation.z = Math.PI;
        teil(new THREE.BoxGeometry(0.022, 0.13, 0.012), gold, 0, 1.215, 0.12);
        teil(new THREE.BoxGeometry(0.08, 0.022, 0.012), gold, 0, 1.24, 0.121);
        const kopf = g.children.find(c => c.isGroup);
        if (kopf) { const bart = new THREE.SphereGeometry(0.075, 16, 12); bart.scale(0.95, 1.15, 0.55); teil(bart, haar, 0, -0.105, 0.07, kopf); }
        k.fordere(2);
    }
    return {
        jedesBild() {                                   // die Figur wird erst beim ersten Stellen gebaut: dann einmal einkleiden
            const p = koepfe.svyashchennik;
            if (!p) return;
            k.szene.children.forEach(g => {
                if (g.isGroup && g.visible && !fertig.has(g) && Math.abs(g.position.x - p.x) < 0.01 && Math.abs(g.position.z - p.z) < 0.01) { fertig.add(g); kleide(g); }
            });
        },
    };
});
export const vorab = z.vorab;
export default z.baue;
