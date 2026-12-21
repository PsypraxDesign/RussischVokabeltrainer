// Küche in 3D (Modul kukhnya) – eigene Hülle um kueche_bau.js: baut die Küche allein (ohne Wohnhaus).
// Wände, Einbauküche, Insel, Kühlschrank, Tisch und das gebackene Licht kommen als Blender-Modell (werkzeuge/kueche_blender/LIESMICH.md).
// Fehlt das Modell, baut kueche_moebel.js die alte JS-Fassung. Vera, Vorräte, Aktionen: siehe kueche_bau.js und die Teile kueche_*.js.
import { baueKueche } from './kueche_bau.js';
import { ladeModelle, stelleAuf } from '/static/raum3d_modell.js';
import { X1, X2, Z1, Z2, H } from './kueche_masse.js';

let daten = null;
export async function vorab() {
    if (daten) return;
    try { daten = await ladeModelle('/module/kukhnya/modell/', ['kueche']); }
    catch (e) { console.warn('Küche: Blender-Modell fehlt, baue die JS-Fassung', e); daten = null; }
}

export default function (k) {
    const modelle = daten ? stelleAuf(k, daten) : null;
    const kueche = baueKueche(k, { imHaus: false, modell: !!modelle });
    return {
        start: { x: 4.3, z: -0.9, dreh: 0, neig: -0.08 },
        umgebungVon: [4.1, 1.9, -2.2], umgebungStaerke: 1.15,
        boden: 'pol',
        orteHilfe: 'oben den <strong>Ort</strong> wählen',
        orte: kueche.orte,
        stufen: kueche.stufen,
        figuren: kueche.figuren,
        stufe: kueche.stufe,
        aktion: kueche.aktion,
        jedesBild: kueche.jedesBild,
        ende: kueche.ende,
        fertig() { if (modelle) modelle.spiegelungen({ kueche: [4.3, 1.5, -1.6] }, { weit: 12, kasten: { kueche: [[X1, 0, Z1], [X2, H, Z2]] } }); },
    };
}
