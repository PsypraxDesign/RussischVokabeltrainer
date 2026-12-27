// Zahnarzt in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/zubnoy.py), der Rest aus static/raum3d_zimmer.js.
import { zimmer } from '/static/raum3d_zimmer.js';

const z = zimmer('zubnoy');
export const vorab = z.vorab;
export default z.baue;
