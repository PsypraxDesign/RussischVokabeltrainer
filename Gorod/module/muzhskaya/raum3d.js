// Herrenmode im GUM in 3D – der Laden eines Herrenausstatters: Fischgrätparkett, Nussholz, Dunkelblau, Messing, Clubsessel,
// Glasdach, Schaufenster zur Galerie, hinten links Kabinen und Spiegel, hinten rechts das Maßatelier, vorn rechts die Kasse.
// Blick von oben: Norden = −z, Eingang im Süden. Teile: raum3d_laden.js (Hülle), raum3d_ware.js (Ware, Möbel),
// raum3d_dinge.js (Kabinen, Kasse, Atelier, Menschen), raum3d_aktionen.js (was die Stufen im Raum auslösen).
// Kleidung, Puppen, Möbel liefert die Kleiderkammer `static/raum3d_mode.js`; alles ist gemalt, keine Bilddateien.

import { mode } from '/static/raum3d_mode.js';
import { leute } from '/static/raum3d_leute.js';
import { huelle, INNEN } from './raum3d_laden.js';
import { ware } from './raum3d_ware.js';
import { dinge } from './raum3d_dinge.js';
import { aktionen } from './raum3d_aktionen.js';

export default function (k) {
    const M = mode(k), { mensch, schaut } = leute(k);
    const hinder = [];
    const C = { hind(x1, z1, x2, z2) { hinder.push([x1, z1, x2, z2]); k.hindernis(x1, z1, x2, z2); } };

    const L = huelle(k, M, C);
    const W = ware(k, M, C);
    const D = dinge(k, M, C, (o) => mensch(o), L);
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
        umgebungVon: [0, 1.9, 0],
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
        stufe(name) { stufeJetzt = name; A.zuruecksetzen(); },
    };
}
