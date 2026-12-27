// Garten in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/sad.py), der Rest aus static/raum3d_zimmer.js.
import { zimmer } from '/static/raum3d_zimmer.js';

const z = zimmer('sad');
export const vorab = z.vorab;
export default z.baue;
