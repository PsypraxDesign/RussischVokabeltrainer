// Küche in 3D (Modul kukhnya) – eigene Hülle um kueche_bau.js: baut die Küche allein (ohne Wohnhaus).
// Die Küche selbst, Vera, Vorräte und alle Aktionen: siehe kueche_bau.js und die Teile kueche_*.js.
import { baueKueche } from './kueche_bau.js';

export default function (k) {
    const kueche = baueKueche(k, { imHaus: false });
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
    };
}
