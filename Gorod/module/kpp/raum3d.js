// Kontrollposten in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/kpp.py). Hier: Polarnacht-Himmel und der Weg zu Fuß zum Boot.
import { zimmer } from '/static/raum3d_zimmer.js';
import { polarnacht } from '/static/raum3d_polar.js';
import { loese } from '/static/raum3d_modell.js';

const z = zimmer('kpp', (k, { THREE, modelle, kaesten, sperren }) => {
    // Schlagbaum: Der Balken kommt aus dem gebackenen Modell heraus und dreht sich am Pfosten hoch (Verhör bestanden, Auftrag „Подними́те шлагба́ум!“)
    const X = 6.6, Y = 1, balken = loese(k, modelle.gruppe('kpp'), [3.33, 0.94, -6.06, 6.452, 1.06, -5.94], [X, Y, -6]);
    const flaechen = kaesten.filter(([w, b]) => w === 'shlagbaum' && b.min.y > 0.93 && b.max.y < 1.07 && b.max.x < 6.46).map(([, b]) => [b, b.clone()]);
    const weg = sperren.find(h => h.x1 > 3.2 && h.x1 < 3.4 && h.x2 > 6.4 && h.x2 < 6.5), zuX = weg && weg.x2;
    let offen = false, dreht = false;
    function schranke(auf, sofort) {
        if (auf !== offen) {
            offen = auf;
            if (weg) weg.x2 = auf ? 3.45 : zuX;                                  // offen: man kann hindurchgehen, nur die Stütze bleibt
            flaechen.forEach(([b, zu]) => {                                      // die Klickflächen stehen mit auf
                b.copy(zu);
                if (auf) { b.min.set(X + zu.min.y - Y, Y + X - zu.max.x, zu.min.z); b.max.set(X + zu.max.y - Y, Y + X - zu.min.x, zu.max.z); }
            });
        }
        const ziel = auf ? -Math.PI / 2 : 0;
        if (sofort) { balken.rotation.z = ziel; k.fordere(2); return; }
        if (dreht) return;
        dreht = true; let t = 0;
        k.bewege((dt) => {
            const nach = offen ? -Math.PI / 2 : 0, rest = nach - balken.rotation.z;
            t = Math.min(1, t + dt * 1.6);                                       // sanft anlaufen, am Ende auslaufen
            balken.rotation.z += Math.sign(rest) * Math.min(Math.abs(rest), dt * (0.12 + 0.75 * t * Math.min(1, Math.abs(rest) * 2.2)));
            k.fordere(2);
            if (Math.abs(rest) < 0.004) { balken.rotation.z = nach; dreht = false; return false; }
        });
    }
    const himmel = polarnacht(k, THREE, { mitte: [5, -6], mond: [5.8, 3.9, -13.05], x1: -1, x2: 11, z1: -14, z2: 1 });
    const b = document.createElement('button');
    b.className = 's3-knopf av-raumknopf';
    b.innerHTML = '🚶 <span class="ru">Пешко́м к ло́дке</span>';
    b.title = 'Zu Fuß zum U-Boot gehen';
    b.addEventListener('click', () => { b.blur(); window.Gorod.oeffneModul('prichal', 'Мы идём пешко́м к ло́дке.', 'Wir gehen zu Fuß zum Boot.'); });
    k.huelle.appendChild(b);
    return {
        stufe(name) { if (name !== 'dopros') schranke(false, true); },         // Geschichten und Aufträge beginnen mit geschlossener Schranke
        aktion(name, d) {
            if (name === 'schranke') { schranke(!!d.auf, d.sofort); return true; }
            if (name === 'zadaniya') { schranke(!!d && d.ziel === 'ziel-u-shlagbaum'); return true; }
        },
        ende() { himmel.ende(); b.remove(); },
    };
});
export const vorab = z.vorab;
export default z.baue;
