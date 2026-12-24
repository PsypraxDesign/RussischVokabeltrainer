// Herrenmode im GUM in 3D – der Laden eines Herrenausstatters: Fischgrätparkett, Nussholz, Dunkelblau, Messing, Clubsessel,
// Glasdach, Schaufenster zur Galerie, hinten links Kabinen und Spiegel, hinten rechts das Maßatelier, vorn rechts die Kasse.
// Blick von oben: Norden = −z, Eingang im Süden. Teile: raum3d_laden.js (Hülle), raum3d_ware.js (Ware, Möbel),
// raum3d_dinge.js (Kabinen, Kasse, Atelier, Menschen), raum3d_aktionen.js (was die Stufen im Raum auslösen).
// Seit 24.12.2026 kommen Hülle, Möbel und Ware aus Blender (werkzeuge/mode_blender/, dort LIESMICH.md: verbindliche Lagen), mit gebackenem
// Licht. Die Kleiderkammer `static/raum3d_mode.js` liefert Puppe, Spiegel, Vorhänge, bewegte Stücke – und für die Möbel nur noch die Maße.

import { mode } from '/static/raum3d_mode.js';
import { ladeModelle, stelleAuf, merke, nurTeile } from '/static/raum3d_modell.js';
import { leute } from '/static/raum3d_leute.js';
import { huelle, INNEN, MASSE } from './raum3d_laden.js';
import { ware } from './raum3d_ware.js';
import { dinge } from './raum3d_dinge.js';
import { aktionen } from './raum3d_aktionen.js';

let daten = null;
export async function vorab() { daten = daten || await ladeModelle('/module/muzhskaya/modell/', ['herren_raum', 'herren_moebel']); }

export default function (k) {
    const modelle = stelleAuf(k, daten), nurMasse = merke(k);
    const M = mode(k), { mensch, schaut } = leute(k);
    const hinder = [];
    const C = { hind(x1, z1, x2, z2) { hinder.push([x1, z1, x2, z2]); k.hindernis(x1, z1, x2, z2); } };

    const L = huelle(k, M, C);
    const W = ware(k, M, C);
    const menschen = new Set();
    const D = dinge(k, M, C, (o) => { const vor = new Set(k.fest.children), p = mensch(o); k.fest.children.forEach(n => { if (!vor.has(n)) menschen.add(n); }); return p; }, L);
    D.kabine.forEach(kb => nurTeile(kb.g, n => n.userData.einzeln));
    nurTeile(L.front.g, n => n.position.z > 1);
    nurMasse([W.puppe.g, D.spiegel.g, L.front.g, ...D.kabine.map(kb => kb.g), ...menschen], [L.boden.mesh, W.bueste.g]);
    // Was das Modell zusätzlich zeigt: Bord mit Hüten über den Stangen, Wandleuchten
    k.zone('polka', k.quader(-6.42, 1.9, INNEN.z1, -1.18, 2.4, INNEN.z1 + 0.6));
    [[INNEN.x2 - 0.2, -1.55], [INNEN.x1 + 0.2, 2.35], [INNEN.x1 + 0.2, 5.6]].forEach(([x, z]) => k.zone('lampa', k.quader(x - 0.2, 2.2, z - 0.2, x + 0.2, 2.5, z + 0.2)));
    k.zone('lampa', k.quader(-7.3, 2.62, INNEN.z1, -6.9, 2.94, INNEN.z1 + 0.36));
    k.zone('korobka', k.quader(8.0, 1.33, -0.2, 8.44, 1.47, 1.0));
    const R = { ...W, ...D };
    const A = aktionen(k, M, C, R, L);

    // ------------------------------------------------------------------ Wege: ein Raster von Punkten, die frei stehen
    const nah = (x, z, r) => hinder.some(([a, b, c, d]) => x > a - r && x < c + r && z > b - r && z < d + r);
    for (let x = INNEN.x1 + 0.7; x <= INNEN.x2 - 0.5; x += 1.5) for (let z = INNEN.z1 + 0.7; z <= INNEN.z2 - 0.5; z += 1.5) {
        if (!nah(x, z, 0.5)) k.wegpunkt(+x.toFixed(2), +z.toFixed(2));
    }
    // Zugänge zu Nischen
    [[-6.5, -4.7], [-6.5, -3.4], [-6.1, -2.7], [5.9, 3.6], [6.35, -2.8], [-4.4, -2.4], [1.0, 2.4]].forEach(([x, z]) => { if (!nah(x, z, 0.3)) k.wegpunkt(x, z); });

    // Boden: auf dem Teppich der Sitzecke heißt er «ковёр»
    const T = R.teppich, T2 = R.teppich2;
    const boden = (x, z) => ((x > T.x1 && x < T.x2 && z > T.z1 && z < T.z2) || (x > T2.x1 && x < T2.x2 && z > T2.z1 && z < T2.z2) ? 'kovyor' : 'pol');
    // Ziel «пол» für Aufräumen: Fläche vor dem Spiegel
    k.ziel('ziel-pol', k.quader(-7.6, 0, -3.5, -6.4, 0.05, -2.6), [-5.2, -3.0]);

    const leutchen = [R.prodavets, R.kassirsha, R.portnoy, ...R.helfer, R.kunde];
    const V = (x, y, z) => new k.THREE.Vector3(x, y, z);
    const STAND = {
        theke: { x: -3.6, z: -2.1, dreh: 0.7, neig: -0.05 },
        anprobe: { x: -4.3, z: -2.4, dreh: 1.4, neig: -0.05 },
        kasse: { x: 5.85, z: 3.7, dreh: -Math.PI / 2, neig: -0.1 },
        atele: { x: 6.3, z: -2.3, dreh: 0.0, neig: 0.0 },
        naryad: { x: -1.3, z: 3.5, dreh: 0, neig: -0.05, auf: V(-2.5, 1.05, 1.1) },
        poryadok: { x: 1.0, z: 3.4, dreh: 0.1, neig: -0.05 },
    };
    let stufeJetzt = '';
    return {
        start: { x: 0.0, z: 5.0, dreh: 0.35, neig: -0.06 },
        umgebungVon: [0, 1.9, 0], umgebungStaerke: 0.5,        // Menschen und Bewegtes passend zum gebackenen Licht
        boden,
        orte: [
            { ru: 'Костю́мы', de: 'Anzüge', x: -3.2, z: -0.8, dreh: 0.3, neig: -0.05 },
            { ru: 'Приме́рочные', de: 'Umkleidekabinen und Spiegel', x: -4.6, z: -2.6, dreh: 1.35, neig: -0.05 },
            { ru: 'Стол', de: 'Warentisch', x: 0.7, z: 2.9, dreh: 0.0, neig: -0.35 },
            { ru: 'Пальто́ и о́бувь', de: 'Mäntel und Schuhe', x: 5.4, z: 2.3, dreh: -0.5, neig: -0.05 },
            { ru: 'Ка́сса', de: 'Kasse', x: 5.5, z: 3.7, dreh: -Math.PI / 2, neig: -0.1 },
            { ru: 'Ателье́', de: 'Maßatelier', x: 6.2, z: -2.2, dreh: 0.15, neig: -0.05 },
        ],
        stufen: STAND,
        figuren: { prodavets: R.prodavets.kopfPunkt, kassirsha: R.kassirsha.kopfPunkt, portnoy: R.portnoy.kopfPunkt },
        // wer spricht, bei dem steht man: der Verkäufer in der Anprobe nahe den Kabinen und dem Spiegel
        get sprecherOrte() { return { prodavets: stufeJetzt === 'anprobe' ? STAND.anprobe : STAND.theke, kassirsha: STAND.kasse, portnoy: STAND.atele }; },
        auskunft: R.helfer,
        orteHilfe: 'oben den <strong>Bereich</strong> wählen (Anzüge, Kabinen, Kasse, Atelier …)',
        jedesBild(dt, _zeit, s) { schaut(leutchen, dt, s); },
        aktion(name, daten) { return A.dispatch(name, daten); },
        fertig() {
            const kasten = [[MASSE.X1, 0, MASSE.Z1], [MASSE.X2, MASSE.H, MASSE.Z2]];
            modelle.spiegelungen({ herren_raum: [-0.6, 1.6, 2.4], herren_moebel: [-0.6, 1.5, 2.4] }, { weit: 40, kasten: { herren_raum: kasten, herren_moebel: kasten } });
        },
        // Prüfpunkte für „kommt das richtige Wort?“ (raum_pruefen.js --woerter): sichtbare Stellen des Modells, Drumherum mit seiner id
        pruefPunkte() {
            return [['kostyum', -6.04, 1.2, -5.9], ['kostyum', -5.16, 1.2, -5.9], ['bryuki', -3.26, 1.0, -5.9], ['bryuki', -1.8, 1.0, -6.0], ['rubashka', 0.1, 1.6, -6.05], ['rubashka', 3.1, 1.6, -6.05], ['sviter', 0.1, 0.95, -6.05], ['dzhinsy', 0.1, 0.25, -6.05], ['palto', 4.94, 1.1, 0.55], ['kurtka', 6.1, 1.3, 0.55], ['botinki', 8.15, 0.62, 0.4], ['galstuk', -0.15, 1.15, 0.52], ['remen', 0.45, 0.87, 0.55], ['noski', 1.05, 0.92, 0.18], ['sharf', 1.15, 0.88, 0.7], ['shapka', 1.55, 0.95, 0.58], ['pidzhak', -4.85, 1.2, 2.0], ['razmer', -4.8, 2.62, -6.38], ['zerkalo', -8.1, 1.2, -2.7], ['kassa', 7.2, 0.6, 3.6], ['vyveska', -5.05, 3.45, -6.38], ['vyveska', -2.4, 2.75, -6.38], ['vyveska', 1.6, 2.62, -6.38], ['plakat', 1.6, 3.52, -6.38], ['plakat', -8.38, 2.1, 1.6], ['chasy', 8.35, 3.6, 3.6], ['tkan', 5.2, 0.95, -6.0], ['santimetr', 6.5, 0.925, -4.65], ['nozhnitsy', 5.45, 0.93, -4.05], ['nitki', 8.04, 0.81, -4.1], ['shveynaya_mashina', 8.1, 0.98, -3.5], ['byust', 4.95, 1.2, -3.45], ['yashchik', -7.7, 0.65, 1.7], ['stul', -7.3, 0.8, -1.5], ['kryuchok', -8.38, 1.69, -3.55], ['kreslo', -7.6, 0.7, 4.6], ['kreslo', -1.4, 0.7, -4.1], ['tsvetok', -8.0, 1.0, 5.85], ['lampa', 0, 3.2, 2.4], ['polka', -4.2, 2.2, -6.1], ['kolonna', -4.6, 2, 5.25], ['tsennik', 0.25, 0.97, 0.83], ['polka_obuvi', 8.2, 1.31, 0.4]]
                .map(([soll, x, y, z]) => ({ x, y, z, r: 0.12, soll: (k.inhalt.woerter.find(w => w.id === soll) || {}).hotspot || soll, was: soll }));
        },
        stufe(name) { stufeJetzt = name; A.zuruecksetzen(); },
    };
}
