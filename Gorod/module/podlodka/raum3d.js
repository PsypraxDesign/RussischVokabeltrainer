// U-Boot in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/podlodka.py), der Rest aus static/raum3d_zimmer.js.
import { zimmer } from '/static/raum3d_zimmer.js';

const z = zimmer('podlodka');
export const vorab = z.vorab;
export default z.baue;
