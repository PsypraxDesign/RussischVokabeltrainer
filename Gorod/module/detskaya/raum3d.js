// Kinderzimmer in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/detskaya.py), der Rest aus static/raum3d_zimmer.js.
// Dazu: Geschichten dürfen den Blick selbst setzen – eine Figurenlage mit kamera: [x, z, ziel_x, ziel_y, ziel_z].
import { zimmer } from '/static/raum3d_zimmer.js';

const z = zimmer('detskaya');
export const vorab = z.vorab;
export default function baue(k) {
    const raum = z.baue(k), aktion = raum.aktion;
    let fest = false;                                   // fester Blick: „wer spricht“ dreht dann nicht weg
    raum.aktion = (name, d) => {
        if (name === 'schau' && fest) return true;
        const erg = aktion(name, d);
        if (name === 'figuren') {
            const c = d && Object.values(d).map(f => f && f.kamera).find(Boolean);
            fest = !!c;
            if (c) k.geheZu({ x: c[0], z: c[1], auf: new k.THREE.Vector3(c[2], c[3], c[4]) });
        }
        return erg;
    };
    return raum;
}
