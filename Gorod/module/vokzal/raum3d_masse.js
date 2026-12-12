// Bahnhof in 3D – die gemeinsamen Maße von Halle (raum3d.js) und Bahnsteig (raum3d_bahnsteig.js).
// Blick von oben: Norden = −z. Die Halle liegt im Süden (z 0 … 12), nördlich davor der Bahnsteig (z −6 … −0,3),
// dahinter Gleis 1 mit dem Zug (Mitte z = −7,75). Boden der Halle und Oberkante des Bahnsteigs: y = 0.

export const HX1 = -12, HX2 = 12, HZ1 = 0, HZ2 = 12, HH = 6.4;      // Halle innen (Wandflächen), Höhe
export const WAND = 0.3;                                             // Dicke der Nordwand: z von −0,3 bis 0
export const TOR = { x1: -3, x2: 3, h: 3.4 };                        // Öffnung in der Nordwand zum Bahnsteig
export const FENSTER = [{ x1: -10.6, x2: -8 }, { x1: -7, x2: -4.4 }]; // zwei Fenster in der Nordwand (Westteil)
export const FY1 = 1.0, FY2 = 4.4;                                   // Fenster: Unter- und Oberkante
export const TAFEL = { x1: 4.2, x2: 10.8, y1: 1.7, y2: 4.7 };        // Abfahrtstafel innen an der Nordwand (Ostteil)

export const PX1 = -20, PX2 = 20, PZ1 = -6, PZ2 = -0.3;              // Bahnsteig (Kante zum Gleis bei z = −6)
export const DACH = 4.3;                                             // Unterkante des Bahnsteigdachs
export const GLEIS_Y = -1.1;                                         // Oberkante Schotterbett
export const ZUG_Z = -7.75;                                          // Mitte von Gleis 1; Wagenkasten 3,1 m breit (z −9,3 … −6,2)
export const WAGEN = { x1: -9, x2: 7, tuer: 1.5 };                   // Wagen 7 (grün), offene Tür: Mitte x = 1,5
export const LOK = { x1: 7.6, x2: 18.6 };                            // Lokomotive (rot), Spitze nach Osten
export const WAGEN2 = { x1: -25.6, x2: -9.6 };                       // Wagen 8 (ragt nach Westen über den Bahnsteig hinaus)

// Begehbar: ein Rechteck über alles; was außerhalb des Gebäudes liegt, sperrt raum3d.js mit Hindernissen
export const GEH = { x1: -19.6, z1: -5.55, x2: 19.6, z2: 11.6 };
