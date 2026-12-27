// Der Newski-Prospekt in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/nevskiy.py), der Rest aus static/raum3d_zimmer.js.
import { zimmer } from '/static/raum3d_zimmer.js';

// Zurück in den Zug: Die Zugfahrt (Modul poezd) erkennt daran, dass es Richtung Moskau geht.
const z = zimmer('nevskiy', () => {
    const merke = (e) => {
        if (e.target.closest && e.target.closest('[data-nebenan="poezd"]') && window.Gorod) {
            window.Gorod.ankunft = { modul: 'poezd', stufe: 'poezdka', von: 'nevskiy' };
        }
    };
    document.addEventListener('click', merke, true);
    return { ende() { document.removeEventListener('click', merke, true); } };
});
export const vorab = z.vorab;
export default z.baue;
