// Pier in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/prichal.py). Hier: Polarnacht-Himmel und der Knopf ins Boot.
import { zimmer } from '/static/raum3d_zimmer.js';
import { polarnacht } from '/static/raum3d_polar.js';

const z = zimmer('prichal', (k, { THREE }) => {
    const himmel = polarnacht(k, THREE, { mitte: [6, -12], mond: [2.9, 5.3, -34.3], radius: 0.6, flocken: 600, x1: -1, x2: 13, z1: -28, z2: 1 });
    const b = document.createElement('button');
    b.className = 's3-knopf av-raumknopf';
    b.innerHTML = '🌊 <span class="ru">В ло́дку</span>';
    b.title = 'Durch die Luke ins U-Boot steigen';
    b.addEventListener('click', () => { b.blur(); window.Gorod.oeffneModul('podlodka', 'Мы вхо́дим в люк.', 'Wir gehen durch die Luke ins Boot.'); });
    k.huelle.appendChild(b);
    return { ende() { himmel.ende(); b.remove(); } };
});
export const vorab = z.vorab;
export default z.baue;
