// Küche in 3D – gemeinsame Maße und Farben (Norden = −z, Westen = −x, Boden y = 0).
// Raum: x 1,7 … 6,5, z −5,5 … 0,8, Höhe 2,7 (Innenkanten). Fenster Nord x 3,2…5,0 und Ost z −3,4…−1,6 (je y 1,0…2,2).
// Türen: West z −0,3…0,7 (Diele), Süd x 2,1…3,1 (Esszimmer).

export const X1 = 1.7, X2 = 6.5, Z1 = -5.5, Z2 = 0.8, H = 2.7;
export const TOP = 0.92;                                   // Oberkante der Arbeitsplatten
export const FENSTER_N = { x1: 3.2, x2: 5.0, y1: 1.0, y2: 2.2 };
export const FENSTER_O = { z1: -3.4, z2: -1.6, y1: 1.0, y2: 2.2 };
export const TUER_W = { z1: -0.3, z2: 0.7, h: 2.1 };
export const TUER_S = { x1: 2.1, x2: 3.1, h: 2.1 };

// Kochinsel: Längsseite entlang x, Kochfeld-Mitte (4,3 | −2,6); Vera steht dahinter (Norden)
export const INSEL = { x1: 3.1, x2: 5.5, z1: -3.1, z2: -2.1 };
export const HERD = { x: 4.3, z: -2.6 };
export const VERA_Z = -3.35;                               // Vera hinter der Insel
export const TISCH = { x: 5.5, z: -0.27, w: 1.25, d: 0.8, h: 0.76 };

// Arbeitsplätze auf der Insel (Mitte der Gefäße)
export const PLATZ = {
    doska: { x: 3.75, z: -2.82 }, kastryulya: { x: 4.14, z: -2.76 }, skovoroda: { x: 4.5, z: -2.74 },
    miska: { x: 5.0, z: -2.8 }, durshlag: { x: 3.33, z: -2.78 }, vesy: { x: 5.3, z: -2.34 }, taymer: { x: 5.36, z: -2.8 },
};

export const F = {
    weiss: 0xf4f0e6, creme: 0xe9dfc8, cremeDunkel: 0xd9cdb0, holz: 0xb88a55, holzHell: 0xd2a96f, holzDunkel: 0x7a5233,
    kobalt: 0x1f4a9a, kobaltDunkel: 0x17387a, blau: 0x6f98d4, blauHell: 0xaac3e8, rot: 0xc2321f, rotDunkel: 0x8f2316,
    stahl: 0xb7bdc3, stahlDunkel: 0x6b7279, schwarz: 0x26272a, gold: 0xd4a84a, gruen: 0x5f8f4a, gelb: 0xe8c44a,
};
