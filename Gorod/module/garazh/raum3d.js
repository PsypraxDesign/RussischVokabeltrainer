// Garage und Hof in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/garazh.py), der Rest aus static/raum3d_zimmer.js.
// Dazu der Knopf „Пое́хали!“ am Auto: er öffnet die Stufe „Losfahren“ (static/bausteine/avto.js).
import { zimmer } from '/static/raum3d_zimmer.js';

const z = zimmer('garazh', (k) => {
    const b = document.createElement('button');
    b.className = 's3-knopf av-raumknopf';
    b.innerHTML = '🚗 <span class="ru">Пое́хали!</span>';
    b.title = 'Ins Auto steigen und zur Tankstelle fahren';
    b.addEventListener('click', () => { b.blur(); const s = document.querySelector('.stufen button[data-stufe="avto"]'); if (s) s.click(); });
    k.huelle.appendChild(b);
    return { ende() { b.remove(); } };
});
export const vorab = z.vorab;
export default z.baue;
