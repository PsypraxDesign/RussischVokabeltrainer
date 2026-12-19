// Mausoleum in 3D – gemeinsame Maße. Blick von oben: Norden = −z, man betritt das Haus im Süden und geht nach Norden.
// Drei Bereiche hintereinander auf der Achse x = 0:
//   Vestibül  z   0 … −6,3   (Tür im Süden, Durchgang im Norden, Wappen darüber)
//   Trauerhalle  z −6,7 … −16,8   (Sarkophag in der Mitte, Stufenpyramide als Decke)
//   Kinosaal  z −17,2 … −31,5   (Leinwand im Norden, Sitzreihen, Plakate an den Seitenwänden)

export const V = { x1: -5.5, x2: 5.5, z1: -6.3, z2: 0, h: 7.0 };                 // Vestibül (Innenmaße)
export const H = { x1: -5.5, x2: 5.5, z1: -16.8, z2: -6.7, h: 5.0, spitze: 7.45 };    // Trauerhalle; h = Wandhöhe, danach Stufenpyramide
export const K = { x1: -6.2, x2: 6.2, z1: -31.5, z2: -17.2, h: 6.8 };            // Kinosaal
export const WAND = 0.4;                                                          // Dicke der Trennwände

export const TUER = { x1: -1.4, x2: 1.4, h: 3.7 };                                // Haustür (Südwand des Vestibüls)
export const DURCH1 = { x1: -1.8, x2: 1.8, h: 3.8 };                              // Vestibül → Trauerhalle
export const DURCH2 = { x1: -1.6, x2: 1.6, h: 3.3 };                              // Trauerhalle → Kinosaal

// Stufen der Deckenpyramide (Einzug von der Wand, Höhe der Unterkante)
export const STUFEN = [{ d: 1.3, y: 5.0 }, { d: 2.6, y: 5.9 }, { d: 3.9, y: 6.8 }, { d: 4.4, y: 7.45 }];

// Sarkophag
export const SARK = { x: 0, z: -11.8 };
export const SEIL = { x1: -2.6, x2: 2.6, z1: -13.9, z2: -9.7 };                    // Absperrung (Pfosten auf dem Rechteck)

// Kino
export const LW = { b: 8, h: 4.5, y1: 0.55, z: -31.1, kipp: 0.16 };               // Leinwand: Breite, Höhe, Unterkante, Mitte (z), Neigung
export const BUEHNE = { x1: -5.3, x2: 5.3, z1: -31.5, z2: -30.0, h: 0.5 };
export const REIHEN = { z0: -24.8, abstand: 0.95, anzahl: 6, sitze: 6, teilung: 0.58, x0: 0.75 };    // Reihe 1 am vordersten (z0), x0 = Innenkante des Blocks
export const PLAKAT = { b: 0.95, h: 1.34, y: 2.0, z0: -18.9, teil: 1.32 };        // Plakate: Breite, Höhe, Mitte (y), erstes z, Abstand
export const KINO_STAND = { x: 0, z: -25.9, dreh: 0, neig: 0.125 };               // Standplatz „kino“ (62°, Bild 16:10)
