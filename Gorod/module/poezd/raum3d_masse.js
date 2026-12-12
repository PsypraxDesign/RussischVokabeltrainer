// Zug von innen in 3D – die gemeinsamen Maße aller Wagen (raum3d.js: Wagen 7 und 6, raum3d_klassen.js: Wagen 5, 8, 9).
// Blick von oben: der Zug liegt entlang der x-Achse, Osten = +x (Fahrtrichtung, dort wäre die Lok), Norden = −z.
// Innenraum jedes Wagens: z von Z1 (Nordwand innen) bis Z2 (Südwand innen), Boden y = 0, Decke y = H.
// In Abteilwagen (7 Kupé, 5 СВ) liegen die Abteile im Norden (z Z1 … GANG_Z), der Seitengang im Süden (GANG_Z … Z2).

export const Z1 = 0, Z2 = 3.4, H = 2.6;
export const GANG_Z = 2.2;                 // Trennwand Abteil | Seitengang (Wanddicke 0,08, Türen darin)
export const ABTEIL = 2.2;                 // Breite eines Abteils / einer Bucht in x
export const TAMBUR = 1.2;                 // Länge des Vorraums an jedem Wagenende
export const UEBERGANG = { z1: 1.2, z2: 2.2, h: 2.1 };   // Durchgang zwischen zwei Wagen (1 m lang, in der Stirnwand)

// Liegen (quer zum Wagen, entlang z): untere Liege Oberkante y 0,5, obere y 1,55; 0,65 breit, 1,9 lang
export const LIEGE = { unten: 0.5, oben: 1.55, breit: 0.65, lang: 1.9 };

// Wagen von West nach Ost (Innenraum in x). Zwischen zwei Wagen liegt 1 m Übergang.
export const W9 = { nr: 9, x1: -36, x2: -27 };   // сидя́чий ваго́н: Sitze 1–12 (3 Reihen zu 4), Westende ist zu
export const W8 = { nr: 8, x1: -26, x2: -14 };   // плацка́рт: 3 offene Buchten (Plätze 1–12) + Seitenplätze 49–54
export const W7 = { nr: 7, x1: -13, x2: 3 };     // купе́: 4 Abteile (Plätze 1–16), Schaffnerabteil, Titan, Toilette
export const W6 = { nr: 6, x1: 4, x2: 16 };      // ваго́н-рестора́н: Tische, Theke, Küche
export const W5 = { nr: 5, x1: 17, x2: 27 };     // СВ: 2 Abteile (Plätze 1–4, nur untere Liegen), Ostende ist zu

// Wagen 7 im Einzelnen (x):
export const W7_TEILE = {
    tamburWest: [-13, -11.8], toilette: [-11.8, -10.2],
    kupe: [[-3.6, -1.4], [-5.8, -3.6], [-8.0, -5.8], [-10.2, -8.0]],   // Abteil I … IV (I liegt am Schaffnerabteil)
    schaffner: [-1.4, 0.6], titan: [0.6, 1.4], tamburOst: [1.8, 3],
    tuerAussen: 2.4,                                                   // Außentür in der Südwand (Mitte x): Ein-/Ausstieg
};
// Platznummern im Kupé n (1 … 4): Ostseite unten 4n−3, Ostseite oben 4n−2, Westseite unten 4n−1, Westseite oben 4n.
// Das eigene Abteil des Spielers (Stufe „Gepäck verstauen“, Mitreisende) ist Abteil II: Plätze 5–8.

// Begehbar: ein Rechteck über den ganzen Zug; alles Feste (Abteilwände, Liegen, Tische) sperren die Baupläne.
export const GEH = { x1: -35.7, z1: 0.25, x2: 26.7, z2: 3.15 };
export const START = { x: 2.4, z: 1.7, dreh: Math.PI / 2, neig: 0 };   // im Vorraum von Wagen 7, Blick nach Westen in den Gang
