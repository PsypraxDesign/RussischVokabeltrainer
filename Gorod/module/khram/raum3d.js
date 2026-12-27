// Die Basilius-Kathedrale in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/khram.py), der Rest aus static/raum3d_zimmer.js.
import { zimmer } from '/static/raum3d_zimmer.js';

const z = zimmer('khram');
export const vorab = z.vorab;
export default z.baue;
