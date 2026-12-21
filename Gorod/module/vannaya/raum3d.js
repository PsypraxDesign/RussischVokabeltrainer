// Bad in 3D (Modul vannaya, ва́нная) – zweite Tür aus dem Wohnhaus neben der Küche.
// Alles Sichtbare samt gebackenem Licht kommt als Blender-Modell (werkzeuge/bad_blender/LIESMICH.md, Lagen dort verbindlich).
// Hier stehen nur Klickflächen, Wege und Standplätze. Wer ein Ding im Teile-Skript verschiebt, ändert die Fläche hier mit.
// Regel: Alles lässt sich antippen und hat einen Namen – Wörter als k.hotspot('hs-<id>'), Drumherum als k.zone('<id>') (inhalt.umgebung).
import { ladeModelle, stelleAuf } from '/static/raum3d_modell.js';

const X1 = 0, X2 = 3.8, Z1 = -3.4, Z2 = 0, H = 2.6;
const PI = Math.PI;

let daten = null;
export async function vorab() { daten = daten || await ladeModelle('/module/vannaya/modell/', ['bad']); }

export default function (k) {
    const q = k.quader;
    const modelle = stelleAuf(k, daten);
    k.grenzen(0.28, -3.12, 3.52, -0.28);

    // Standplätze, von denen man die Dinge sieht
    const AN_WANNE = [1.0, -1.6], AN_DUSCHE = [2.2, -1.7], AM_WASCHTISCH = [2.7, -1.4], AN_WC = [1.5, -1.5], AM_KORB = [1.5, -1.0];
    // Jedes Wort ist auch Ziel der Stufe „Morgenroutine“ (ziel-u-<id>, Baustein auftrag.js, Inhalt werkzeuge/vannaya/utro.py)
    const wort = (id, platz, ...boxen) => boxen.forEach(b => { k.hotspot('hs-' + id, q(...b), platz); k.ziel('ziel-u-' + id, q(...b), platz); });
    const name = (id, ...boxen) => boxen.forEach(b => k.zone(id, q(...b)));

    // ------------------------------------------------------------------ Wanne (Nordwand West)
    wort('vanna', AN_WANNE, [X1, 0, Z1, 1.7, 0.63, -2.65]);
    wort('kran', AN_WANNE, [0.72, 0.68, Z1, 0.98, 0.88, -3.26], [0.36, 1.02, Z1, 0.58, 1.38, -3.3]);
    wort('shampun', AN_WANNE, [1.15, 0.62, -3.29, 1.29, 0.86, -3.15]);
    wort('gel_dlya_dusha', AN_WANNE, [1.15, 0.62, -3.14, 1.29, 0.84, -3.0]);
    wort('mochalka', AN_WANNE, [1.1, 0.62, -2.97, 1.34, 0.7, -2.76]);
    name('utochka', [0.23, 0.58, -2.75, 0.38, 0.7, -2.63]);
    name('kovrik', [0.35, 0, -2.6, 1.25, 0.03, -2.05], [2.75, 0, -2.0, 3.2, 0.03, -0.8]);
    k.ziel('ziel-u-kovrik', q(0.35, 0, -2.6, 1.25, 0.03, -2.05), AN_WANNE);     // Matte vor der Wanne: falsches Ziel beim Abtrocknen

    // ------------------------------------------------------------------ Dusche und Handtuchheizkörper
    wort('dush', AN_DUSCHE, [2.73, 0, Z1, X2, 2.2, -2.4]);
    wort('polotentse', AN_DUSCHE, [1.88, 0.68, -3.36, 2.52, 1.32, -3.22]);
    name('polotentsesushitel', [1.83, 0.28, Z1, 2.57, 1.42, -3.28]);

    // ------------------------------------------------------------------ Waschtisch (Ostwand)
    name('shkafchik', [3.25, 0.1, -2.35, X2, 0.82, -0.45]);
    name('stoleshnitsa', [3.23, 0.82, -2.37, X2, 0.87, -0.43]);
    wort('rakovina', AM_WASCHTISCH, [3.28, 0.8, -2.06, 3.72, 0.89, -1.64], [3.28, 0.8, -1.16, 3.72, 0.89, -0.74]);
    wort('kran', AM_WASCHTISCH, [3.64, 0.86, -1.92, X2, 1.1, -1.78], [3.64, 0.86, -1.02, X2, 1.1, -0.88]);
    wort('zerkalo', AM_WASCHTISCH, [3.76, 1.03, -2.27, X2, 1.87, -0.53]);
    name('podsvetka', [3.68, 1.87, -2.17, X2, 1.96, -0.63]);
    name('polochka', [3.64, 0.96, -2.12, X2, 1.005, -0.68]);
    wort('polotentse', AM_WASCHTISCH, [3.68, 0.83, -0.32, X2, 1.47, -0.18]);
    wort('fen', AM_WASCHTISCH, [3.6, 1.48, -0.42, X2, 1.8, -0.18]);
    name('rozetka', [3.76, 1.08, -0.4, X2, 1.2, -0.28]);
    // Kleinkram: Mitte, er (Norden), sie (Süden), Ablage
    wort('zubnaya_shchyotka', AM_WASCHTISCH, [3.55, 0.86, -1.57, 3.69, 1.08, -1.43]);
    wort('zubnaya_pasta', AM_WASCHTISCH, [3.28, 0.86, -1.52, 3.5, 0.92, -1.42]);
    wort('mylo', AM_WASCHTISCH, [3.54, 0.86, -1.33, 3.7, 0.92, -1.21]);
    wort('britva', AM_WASCHTISCH, [3.49, 0.86, -2.25, 3.59, 1.05, -2.15]);
    wort('pena_dlya_britya', AM_WASCHTISCH, [3.63, 0.86, -2.33, 3.73, 1.06, -2.23]);
    wort('raschyoska', AM_WASCHTISCH, [3.28, 0.86, -2.26, 3.47, 0.9, -2.18]);
    wort('odekolon', AM_WASCHTISCH, [3.69, 1.0, -1.99, 3.79, 1.16, -1.91]);
    wort('dezodorant', AM_WASCHTISCH, [3.69, 1.0, -1.83, 3.79, 1.17, -1.75]);
    wort('kosmetichka', AM_WASCHTISCH, [3.29, 0.86, -0.71, 3.51, 0.99, -0.49]);
    wort('shchyotka_dlya_volos', AM_WASCHTISCH, [3.54, 0.86, -0.65, 3.78, 0.92, -0.55]);
    wort('dukhi', AM_WASCHTISCH, [3.69, 1.0, -0.99, 3.79, 1.14, -0.91]);
    wort('krem', AM_WASCHTISCH, [3.69, 1.0, -1.13, 3.79, 1.07, -1.03]);
    wort('pomada', AM_WASCHTISCH, [3.71, 1.0, -0.83, 3.77, 1.09, -0.785]);
    wort('tush', AM_WASCHTISCH, [3.71, 1.0, -0.775, 3.77, 1.14, -0.72]);
    wort('nozhnitsy', AM_WASCHTISCH, [3.68, 1.0, -1.41, X2, 1.03, -1.29]);
    name('vatnye_diski', [3.69, 1.0, -1.61, 3.79, 1.12, -1.51]);
    wort('tapochki', AM_WASCHTISCH, [2.83, 0, -1.49, 3.09, 0.09, -1.18]);
    name('musornoe_vedro', [3.48, 0, -0.4, 3.77, 0.37, -0.1]);

    // ------------------------------------------------------------------ Westwand und Südwand
    wort('unitaz', AN_WC, [X1, 0, -1.97, 0.7, 0.84, -1.53]);
    wort('tualetnaya_bumaga', AN_WC, [X1, 0.6, -1.42, 0.16, 0.82, -1.18]);
    name('yorshik', [0.06, 0, -1.14, 0.22, 0.42, -0.98]);
    wort('stiralnaya_mashina', AM_KORB, [X1, 0, -0.64, 0.62, 0.86, Z2]);
    name('poroshok', [0.13, 0.85, -0.47, 0.37, 1.12, -0.28]);
    name('polka', [X1, 1.44, -0.64, 0.34, 1.47, -0.06], [X1, 1.64, -0.64, 0.34, 1.67, -0.06]);
    wort('polotentse', AM_KORB, [X1, 1.47, -0.57, 0.32, 1.63, -0.13], [X1, 1.67, -0.57, 0.32, 1.82, -0.13]);
    name('korzina', [0.78, 0, -0.44, 1.22, 0.57, Z2]);
    wort('khalat', AM_KORB, [1.43, 0.73, -0.16, 1.87, 1.77, Z2]);
    wort('vesy', AM_KORB, [1.93, 0, -0.44, 2.29, 0.06, -0.1]);

    // ------------------------------------------------------------------ Hülle: Fenster, Tür, Decke, Wände (Fliesen bis 1,5 m, darüber Putz)
    name('okno', [0.4, 1.33, -3.62, 1.5, 2.17, Z1 + 0.02]);
    name('podokonnik', [0.4, 1.33, -3.42, 1.5, 1.37, -3.2]);
    name('tsvetok', [1.2, 1.36, -3.39, 1.4, 1.72, -3.2]);
    name('dver', [2.6, 0, -0.08, 3.4, 2.05, 0.1]);
    name('lampa', [1.68, 2.48, -1.92, 2.12, H, -1.48]);
    name('ventilyatsiya', [2.13, 2.23, -3.42, 2.47, 2.47, -3.36]);
    name('potolok', [X1, H - 0.03, Z1, X2, H + 0.05, Z2]);
    const F = 1.52;                                                       // Oberkante Fliesen + Bordüre
    name('plitka', [X1, 0, Z1 - 0.06, X2, 1.33, Z1 + 0.02], [X1, 1.33, Z1 - 0.06, 0.4, F, Z1 + 0.02], [1.5, 1.33, Z1 - 0.06, X2, F, Z1 + 0.02],
        [X2 - 0.04, 0, Z1, X2 + 0.06, F, Z2], [X1 - 0.06, 0, Z1, X1 + 0.04, F, Z2],
        [X1, 0, Z2 - 0.04, 2.6, F, Z2 + 0.06], [3.4, 0, Z2 - 0.04, X2, F, Z2 + 0.06]);
    name('stena', [X1, F, Z1 - 0.06, 0.4, H, Z1 + 0.02], [1.5, F, Z1 - 0.06, X2, H, Z1 + 0.02], [0.4, 2.17, Z1 - 0.06, 1.5, H, Z1 + 0.02],
        [X2 - 0.04, F, Z1, X2 + 0.06, H, Z2], [X1 - 0.06, F, Z1, X1 + 0.04, H, Z2],
        [X1, F, Z2 - 0.04, 2.6, H, Z2 + 0.06], [3.4, F, Z2 - 0.04, X2, H, Z2 + 0.06], [2.6, 2.05, Z2 - 0.04, 3.4, H, Z2 + 0.06]);

    // ------------------------------------------------------------------ Wege: was man nicht betreten kann
    k.hindernis(X1, Z1, 1.72, -2.63);                                     // Wanne
    k.hindernis(2.7, Z1, 2.8, -2.53);                                     // Glaswand der Dusche
    k.hindernis(1.83, Z1, 2.57, -3.2);                                    // Heizkörper
    k.hindernis(3.22, -2.37, X2, -0.43);                                  // Waschtisch
    k.hindernis(X1, -1.99, 0.72, -1.5);                                   // WC
    k.hindernis(X1, -0.66, 0.64, Z2);                                     // Waschmaschine
    k.hindernis(0.76, -0.46, 1.24, Z2);                                   // Wäschekorb
    k.hindernis(3.46, -0.42, X2, -0.08);                                  // Mülleimer

    const start = { x: 1.9, z: -0.45, dreh: 0, neig: -0.12 };
    return {
        start,
        umgebungVon: [1.9, 1.6, -1.7], umgebungStaerke: 1.1,
        boden: 'pol',
        orteHilfe: 'oben den <strong>Platz</strong> wählen',
        orte: [
            { ru: 'Ва́нная', de: 'Bad (Überblick)', ...start },
            { ru: 'Ва́нна', de: 'Badewanne', x: 1.0, z: -1.55, dreh: 0, neig: -0.28 },
            { ru: 'Душ', de: 'Dusche', x: 2.15, z: -1.7, dreh: -0.55, neig: -0.05 },
            { ru: 'Ра́ковина', de: 'Waschtisch', x: 2.65, z: -1.4, dreh: -PI / 2, neig: -0.22 },
            { ru: 'Унита́з', de: 'Toilette und Waschmaschine', x: 1.6, z: -1.2, dreh: PI / 2 + 0.2, neig: -0.25 },
        ],
        stufen: { entdecken: start, hoeren: start },
        figuren: {},
        fertig() { modelle.spiegelungen({ bad: [1.9, 1.5, -1.5] }, { weit: 8, kasten: { bad: [[X1, 0, Z1], [X2, H, Z2]] } }); },
    };
}
