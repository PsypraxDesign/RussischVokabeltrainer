// Schlafzimmer in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/spalnya.py), der Rest aus static/raum3d_zimmer.js.
import { zimmer } from '/static/raum3d_zimmer.js';

const z = zimmer('spalnya');
export const vorab = z.vorab;
export default z.baue;
