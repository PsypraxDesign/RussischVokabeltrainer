// Das Borodino-Museum in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/borodino_muzey.py), der Rest aus static/raum3d_zimmer.js.
import { zimmer } from '/static/raum3d_zimmer.js';

const z = zimmer('borodino_muzey');
export const vorab = z.vorab;
export default z.baue;
