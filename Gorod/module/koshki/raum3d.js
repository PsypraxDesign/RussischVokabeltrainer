// Katzenkeller der Eremitage in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/koshki.py), der Rest aus static/raum3d_zimmer.js.
import { zimmer } from '/static/raum3d_zimmer.js';

const z = zimmer('koshki');
export const vorab = z.vorab;
export default z.baue;
