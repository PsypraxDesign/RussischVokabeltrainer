// Küche in 3D – Küchengeräte als eigene gemalte Modelle (Töpfe, Geschirr, Besteck, Samowar …) und die Werkzeuge in Veras Hand.
// Jedes Modell: Fuß/Mitte bei y 0, Blick (Vorderseite) nach +z; P ist ein Sammler-Proxy `S.ort(x, y, z, ry, s)`.
import { F } from './kueche_masse.js';

const W = 0xf2eee3, STAHL = F.stahl, MESSING = 0xc9a14a, KUPFER = 0xb8693a;

export const MODELL = {
    // ---- Töpfe und Schüsseln (offen: man sieht in sie hinein)
    kastryulya(P) {
        P.drehkoerper([[0, 0], [0.108, 0], [0.115, 0.012], [0.115, 0.158], [0.108, 0.16], [0.105, 0.15], [0.105, 0.016], [0, 0.016]], W, 0, 0, 0, 22);
        P.drehkoerper([[0.1162, 0.135], [0.1162, 0.16]], F.kobalt, 0, 0, 0, 22);
        P.drehkoerper([[0.1162, 0.015], [0.1162, 0.028]], F.kobalt, 0, 0, 0, 22);
        [-1, 1].forEach(s => { P.box(0.04, 0.02, 0.03, F.schwarz, s * 0.13, 0.115, 0); P.stab(0.006, 0.05, F.schwarz, s * 0.125, 0.125, 0, 'x', 6); });
    },
    skovoroda(P) {
        P.drehkoerper([[0, 0], [0.105, 0], [0.138, 0.04], [0.14, 0.052], [0.132, 0.052], [0.1, 0.014], [0, 0.014]], 0x2e2d31, 0, 0, 0, 22);
        P.box(0.03, 0.018, 0.22, 0x2e2d31, 0, 0.034, -0.25); P.box(0.036, 0.026, 0.11, F.holzDunkel, 0, 0.03, -0.3);
    },
    miska(P) {
        P.drehkoerper([[0, 0], [0.07, 0], [0.13, 0.03], [0.16, 0.085], [0.153, 0.085], [0.124, 0.042], [0.065, 0.014], [0, 0.014]], 0xf4efe0, 0, 0, 0, 22);
        P.drehkoerper([[0.1607, 0.07], [0.16, 0.085]], F.kobalt, 0, 0, 0, 22);
        P.zyl(0.06, 0.012, F.kobalt, 0, 0, 0, 14);
    },
    doska(P) {
        P.box(0.5, 0.026, 0.34, 0xdcb680, 0, 0, 0); P.box(0.5, 0.004, 0.012, 0xb48a52, 0, 0.026, 0.164); P.box(0.5, 0.004, 0.012, 0xb48a52, 0, 0.026, -0.164);
        P.box(0.1, 0.026, 0.05, 0xcda46b, 0.4, 0, 0, {}); P.zyl(0.014, 0.028, 0x8a6a40, -0.205, 0, 0, 10);
    },
    durshlag(P) {
        P.drehkoerper([[0, 0.02], [0.1, 0.02], [0.142, 0.11], [0.137, 0.11], [0.098, 0.028], [0, 0.028]], W, 0, 0, 0, 20);
        P.drehkoerper([[0.1425, 0.1], [0.1425, 0.11]], F.kobalt, 0, 0, 0, 20);
        [0, 2.1, 4.2].forEach(a => P.box(0.035, 0.022, 0.035, F.kobaltDunkel, Math.cos(a) * 0.06, 0, Math.sin(a) * 0.06));
        [-1, 1].forEach(s => P.box(0.05, 0.015, 0.025, F.kobaltDunkel, s * 0.16, 0.09, 0));
        for (let i = 0; i < 18; i++) { const a = i * 2.4, r = 0.015 + (i % 6) * 0.015; P.box(0.01, 0.002, 0.01, 0x7d8ea8, Math.cos(a) * r, 0.0285 + r * 0.8, Math.sin(a) * r); }
    },
    vesy(P) {
        P.box(0.22, 0.07, 0.17, F.creme, 0, 0, 0); P.zyl(0.03, 0.05, STAHL, 0, 0.07, 0, 10);
        P.drehkoerper([[0, 0.118], [0.06, 0.118], [0.095, 0.138], [0.09, 0.138], [0.06, 0.124], [0, 0.124]], STAHL, 0, 0, 0, 20);
        P.box(0.09, 0.05, 0.004, 0xfbf9f2, 0, 0.012, 0.087); P.box(0.004, 0.034, 0.005, F.rot, 0.01, 0.02, 0.089, { rz: -0.5 });
        P.box(0.22, 0.012, 0.004, F.kobalt, 0, 0.005, 0.086);
    },
    taymer(P) {
        P.box(0.17, 0.095, 0.075, F.rot, 0, 0, 0); P.box(0.17, 0.012, 0.075, F.rotDunkel, 0, 0.095, 0);
        P.box(0.126, 0.058, 0.004, 0x111418, 0, 0.022, 0.0385); P.zyl(0.016, 0.014, F.weiss, 0.06, 0.0, 0.0385, 10, 0.016, { rx: Math.PI / 2 });
    },
    mikrovolnovka(P) {
        P.box(0.46, 0.27, 0.34, 0xe3e6e8, 0, 0, 0); P.box(0.3, 0.19, 0.006, 0x14171b, -0.06, 0.04, 0.171); P.box(0.3, 0.012, 0.007, STAHL, -0.06, 0.04, 0.172);
        P.box(0.095, 0.21, 0.006, STAHL, 0.168, 0.03, 0.171); P.zyl(0.018, 0.012, F.schwarz, 0.168, 0.14, 0.174, 10, 0.018, { rx: Math.PI / 2 });
        P.box(0.07, 0.03, 0.004, 0x233c2a, 0.168, 0.19, 0.175); [0.04, 0.08].forEach(y => P.box(0.05, 0.02, 0.006, F.schwarz, 0.168, y, 0.175));
        [-0.2, 0.2].forEach(x => { P.box(0.03, 0.012, 0.03, F.schwarz, x, -0.0, 0.14); P.box(0.03, 0.012, 0.03, F.schwarz, x, -0.0, -0.14); });
    },
    chainik(P, THREE) {
        P.drehkoerper([[0, 0], [0.075, 0], [0.09, 0.03], [0.095, 0.08], [0.075, 0.13], [0.045, 0.15], [0.035, 0.155], [0.03, 0.15]], F.kobalt, 0, 0, 0, 18);
        P.drehkoerper([[0.0953, 0.06], [0.0953, 0.09]], F.weiss, 0, 0, 0, 18);
        P.zyl(0.035, 0.012, STAHL, 0, 0.15, 0, 12); P.kugel(0.018, F.schwarz, 0, 0.17, 0, undefined, 8, 6);
        P.zyl(0.02, 0.13, F.kobalt, 0.115, 0.06, 0, 10, 0.011, { rz: -0.9 }); P.stab(0.008, 0.012, F.stahl, 0.15, 0.115, 0, 'y', 8);
        P.geo(new THREE.TorusGeometry(0.075, 0.01, 6, 12, Math.PI), F.schwarz, 0, 0.1, 0, { rz: 0, rx: 0 });
    },
    // Tulaer Samowar: Sockel auf Kugelfüßen, schmaler Hals, kantiger (facettierter) Kessel mit Zierbändern und Medaillen,
    // seitliche Griffe mit Holz, Hahn mit Schlüssel nach vorn (+z), Deckel mit zwei Knäufen, Krone, darauf das Teekännchen.
    // Pm = Sammler für blankes Metall (glänzt); fehlt er, wird alles mit P gemalt.
    samovar(P, THREE, Pm) {
        const M = Pm || P, GOLD = 0xdcb04c, HELL = 0xf3d98a, DUNKEL = 0xa87c2c, HOLZ = 0x3a2416, T = Math.PI / 12;
        const kantig = (g) => { g.computeVertexNormals(); return g; };          // flache Facetten: jede fängt das Licht anders
        // Sockel
        [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => M.kugel(0.02, GOLD, a * 0.078, 0.02, b * 0.078, undefined, 8, 6));
        M.box(0.2, 0.022, 0.2, GOLD, 0, 0.032, 0); M.box(0.17, 0.012, 0.17, DUNKEL, 0, 0.054, 0);
        // Hals
        M.drehkoerper([[0.07, 0.066], [0.076, 0.074], [0.05, 0.088], [0.04, 0.108], [0.046, 0.124], [0.074, 0.134], [0.08, 0.142], [0.07, 0.15]], GOLD, 0, 0, 0, 16);
        // Kessel, zwölfkantig (eine Fläche zeigt nach vorn)
        kantig(M.drehkoerper([[0.07, 0.15], [0.108, 0.172], [0.136, 0.215], [0.15, 0.27], [0.152, 0.325], [0.142, 0.372], [0.118, 0.408], [0.1, 0.418]], GOLD, 0, 0, 0, 12, { ry: T }));
        // Zierbänder
        M.drehkoerper([[0.139, 0.208], [0.143, 0.214], [0.139, 0.22]], HELL, 0, 0, 0, 24);
        M.drehkoerper([[0.146, 0.366], [0.15, 0.372], [0.144, 0.378]], HELL, 0, 0, 0, 24);
        M.drehkoerper([[0.1, 0.416], [0.11, 0.422], [0.11, 0.432], [0.094, 0.44]], DUNKEL, 0, 0, 0, 20);
        // Medaillen vorn
        [[-0.034, 0.3], [0, 0.312], [0.034, 0.3]].forEach(([x, y]) => M.zyl(0.014, 0.004, HELL, x, y, 0.1465, 10, 0.014, { rx: Math.PI / 2 }));
        // Deckel mit zwei Knäufen
        M.drehkoerper([[0.094, 0.44], [0.084, 0.456], [0.056, 0.466], [0.044, 0.468]], GOLD, 0, 0, 0, 18);
        [-1, 1].forEach(s => { M.zyl(0.006, 0.014, GOLD, s * 0.066, 0.458, 0, 6); P.kugel(0.012, HOLZ, s * 0.066, 0.48, 0, { sy: 0.8 }, 8, 6); });
        // Rohr und Krone (Konforka)
        M.zyl(0.04, 0.034, DUNKEL, 0, 0.466, 0, 14);
        M.drehkoerper([[0.04, 0.5], [0.058, 0.506], [0.066, 0.52], [0.06, 0.53], [0.05, 0.53]], GOLD, 0, 0, 0, 16);
        // Griffe: zwei Halter, dazwischen der Holzgriff
        [-1, 1].forEach(s => {
            [0.305, 0.375].forEach(y => { M.stab(0.008, 0.075, GOLD, s * 0.172, y, 0, 'x', 6); M.kugel(0.012, HELL, s * 0.208, y, 0, undefined, 6, 5); });
            P.zyl(0.014, 0.058, HOLZ, s * 0.208, 0.311, 0, 8);
        });
        // Hahn: Rohr nach vorn, Auslauf nach unten, darüber der verzierte Schlüssel
        M.stab(0.014, 0.085, GOLD, 0, 0.205, 0.165, 'z', 8); M.zyl(0.019, 0.012, HELL, 0, 0.199, 0.128, 10, 0.019, { rx: Math.PI / 2 });
        M.zyl(0.009, 0.04, GOLD, 0, 0.168, 0.2, 8, 0.012);
        M.zyl(0.013, 0.034, DUNKEL, 0, 0.2, 0.178, 8, 0.01);
        if (THREE) M.geo(new THREE.TorusGeometry(0.02, 0.005, 6, 14), HELL, 0, 0.256, 0.178);
        else M.box(0.05, 0.04, 0.008, HELL, 0, 0.234, 0.178);
        M.kugel(0.008, HELL, 0, 0.282, 0.178, undefined, 6, 5);
        // Teekännchen oben (Gschel)
        P.drehkoerper([[0, 0], [0.04, 0], [0.055, 0.03], [0.05, 0.07], [0.03, 0.09], [0.02, 0.095]], F.weiss, 0, 0.53, 0, 14);
        P.drehkoerper([[0.0555, 0.03], [0.0555, 0.05]], F.kobalt, 0, 0.53, 0, 14); P.kugel(0.012, F.kobalt, 0, 0.63, 0, undefined, 6, 5);
        P.zyl(0.014, 0.05, F.weiss, 0, 0.55, 0.06, 8, 0.01, { rx: 0.9 });
    },
    // ---- Geschirr und Besteck (liegt flach / steht)
    teller(P, THREE, r = 0.11) {
        P.drehkoerper([[0, 0], [r * 0.6, 0], [r, 0.02], [r, 0.024], [r * 0.95, 0.024], [r * 0.6, 0.006], [0, 0.006]], F.weiss, 0, 0, 0, 20);
        P.drehkoerper([[r * 0.97, 0.018], [r * 0.97, 0.024]], F.kobalt, 0, 0, 0, 20);
    },
    tellerRack(P) {
        P.box(0.3, 0.02, 0.3, F.holz, 0, 0, 0); [-0.14, 0.14].forEach(z => P.box(0.3, 0.07, 0.016, F.holz, 0, 0.02, z));
        [-0.09, -0.03, 0.03, 0.09].forEach(z => { P.zyl(0.115, 0.012, F.weiss, 0, 0.14, z, 18, 0.115, { rx: Math.PI / 2 }); P.zyl(0.119, 0.004, F.kobalt, 0, 0.14, z - 0.007, 18, 0.119, { rx: Math.PI / 2 }); });
    },
    stakan(P) {       // гранёный стака́н: kantiges Trinkglas mit glattem Rand, offen, darin roter Mors (im Messinghalter sah es wie ein Honigglas aus)
        const GLAS = 0xcfe6f0;
        P.drehkoerper([[0.026, 0], [0.028, 0.004], [0.0345, 0.086]], GLAS, 0, 0, 0, 12).computeVertexNormals();      // flache Facetten
        P.drehkoerper([[0.0345, 0.086], [0.0362, 0.089], [0.0362, 0.11], [0.0335, 0.11], [0.0325, 0.074]], 0xe4f2f8, 0, 0, 0, 16);   // Rand, innen bis zum Getränk
        P.drehkoerper([[0.0325, 0.074], [0, 0.074]], 0xb3263c, 0, 0, 0, 16);
    },
    chashka(P, THREE) {
        P.drehkoerper([[0, 0.008], [0.03, 0.008], [0.04, 0.03], [0.045, 0.07], [0.042, 0.07], [0.036, 0.03], [0, 0.012]], F.weiss, 0, 0, 0, 14);
        P.drehkoerper([[0.0452, 0.045], [0.0452, 0.06]], F.kobalt, 0, 0, 0, 14); P.drehkoerper([[0, 0], [0.075, 0], [0.085, 0.012], [0.08, 0.012], [0.07, 0.004], [0, 0.004]], F.weiss, 0, 0, 0, 16);
        P.geo(new THREE.TorusGeometry(0.02, 0.005, 5, 10, Math.PI), F.weiss, 0.045, 0.045, 0, { rz: -Math.PI / 2 });
    },
    salfetka(P) {
        P.box(0.12, 0.07, 0.04, F.kobalt, 0, 0, 0); [0, 1, 2, 3].forEach(i => P.box(0.1, 0.07, 0.003, F.weiss, 0, 0.0, -0.016 + i * 0.011, { rx: 0.0, ry: 0.0 }));
        [0, 1, 2].forEach(i => P.box(0.1, 0.05, 0.003, F.weiss, 0, 0.07, -0.01 + i * 0.01, { rx: -0.25 }));
    },
    // ---- Besteck, flach liegend (für den gedeckten Tisch), Spitze nach +z
    gabel(P) {
        P.box(0.022, 0.004, 0.09, STAHL, 0, 0, -0.05); P.box(0.032, 0.004, 0.05, STAHL, 0, 0, 0.02);
        [-0.012, -0.004, 0.004, 0.012].forEach(x => P.box(0.005, 0.004, 0.05, STAHL, x, 0, 0.07));
    },
    loeffel(P) {
        P.box(0.02, 0.004, 0.1, STAHL, 0, 0, -0.06); P.kugel(0.03, STAHL, 0, 0.0, 0.035, { sy: 0.18, sz: 1.3 }, 10, 6);
    },
    messer(P) {
        P.box(0.018, 0.012, 0.1, F.stahlDunkel, 0, 0, -0.07); P.box(0.02, 0.004, 0.1, STAHL, 0, 0, 0.03); P.box(0.003, 0.006, 0.1, 0xe3e6e8, -0.008, 0.002, 0.03);
    },
    // ---- Wandzeug (an der Schiene) – aufgehängt, Griff oben
    kryshka(P) {
        P.drehkoerper([[0, 0.02], [0.05, 0.02], [0.1, 0.0], [0.115, 0.0], [0.115, 0.01], [0.1, 0.012], [0.05, 0.03], [0, 0.04]], W, 0, 0, 0, 20);
        P.drehkoerper([[0.1155, 0.0], [0.1155, 0.01]], F.kobalt, 0, 0, 0, 20); P.zyl(0.012, 0.025, F.schwarz, 0, 0.04, 0, 8, 0.016);
    },
    polovnik(P) {   // Schöpfkelle: Griff nach oben, Schale unten
        P.stab(0.007, 0.3, STAHL, 0, 0.19, 0, 'y', 6); P.box(0.014, 0.014, 0.014, STAHL, 0, 0.34, 0);
        P.drehkoerper([[0, 0], [0.025, 0.003], [0.045, 0.02], [0.05, 0.045], [0.044, 0.045], [0.04, 0.025], [0.02, 0.01], [0, 0.008]], STAHL, 0, 0.0, 0, 14);
    },
    venchik(P, THREE) {
        P.stab(0.009, 0.15, F.holz, 0, 0.26, 0, 'y', 8);
        for (let i = 0; i < 5; i++) { P.geo(new THREE.TorusGeometry(0.03, 0.0028, 4, 12), STAHL, 0, 0.1, 0, { ry: i * Math.PI / 5, sy: 2.4 }); }
        P.zyl(0.012, 0.03, STAHL, 0, 0.17, 0, 8);
    },
    lopatka(P) {
        P.stab(0.008, 0.2, F.holz, 0, 0.25, 0, 'y', 6); P.box(0.075, 0.12, 0.004, F.holzDunkel, 0, 0.02, 0);
        for (let i = 0; i < 3; i++) P.box(0.008, 0.07, 0.006, F.schwarz, -0.02 + i * 0.02, 0.04, 0);
    },
    tyorka(P) {
        P.box(0.1, 0.24, 0.012, STAHL, 0, 0.0, 0, { rx: 0.0 }); P.box(0.1, 0.02, 0.02, F.holzDunkel, 0, 0.24, 0); P.box(0.014, 0.05, 0.018, F.holzDunkel, 0, 0.255, 0);
        for (let r = 0; r < 6; r++) for (let c = 0; c < 3; c++) P.box(0.018, 0.012, 0.006, 0x40464c, -0.03 + c * 0.03, 0.03 + r * 0.032, 0.006, { rz: 0.6 });
        P.box(0.1, 0.012, 0.03, F.stahlDunkel, 0, -0.004, -0.01);
    },
    skalka(P) {
        P.stab(0.03, 0.34, F.holzHell, 0, 0.03, 0, 'z', 14); [-1, 1].forEach(s => P.stab(0.013, 0.08, F.holz, 0, 0.03, s * 0.2, 'z', 8));
    },
    nozh(P) {       // liegendes Messer auf dem Brett, Spitze nach +x
        P.box(0.11, 0.022, 0.026, F.holzDunkel, -0.08, 0, 0, {}); P.box(0.17, 0.004, 0.034, 0xdfe3e6, 0.06, 0.008, 0);
        P.box(0.17, 0.003, 0.004, F.stahl, 0.06, 0.012, 0.015);
    },
};

// Werkzeuge in Veras Hand: Griff bei y 0 (Handmitte), Arbeitsende nach −y. Je eine Gruppe mit einem Netz, unsichtbar bis gebraucht.
export function werkzeuge(k, S0) {
    const { THREE } = k, T = {};
    const mach = (name, f) => {
        const g = new THREE.Group(); g.visible = false; g.userData.einzeln = true;
        const sm = S0({ eltern: g }); f(sm); sm.fertig(name);
        T[name] = g;
    };
    mach('messer', (Q) => {
        Q.box(0.022, 0.1, 0.028, F.holzDunkel, 0, -0.06, 0); Q.box(0.026, 0.012, 0.03, F.stahl, 0, 0.0, 0);
        Q.box(0.004, 0.17, 0.034, 0xe9ecee, 0, -0.245, 0.0); Q.box(0.003, 0.17, 0.004, 0xb0b6bc, 0, -0.245, 0.018); Q.geo(new THREE.ConeGeometry(0.017, 0.05, 3), 0xe9ecee, 0, -0.355, 0, { sz: 0.02 / 0.017, sx: 0.12 });
    });
    mach('loeffel', (Q) => {
        Q.stab(0.009, 0.24, F.holzHell, 0, -0.1, 0, 'y', 8); Q.kugel(0.036, F.holz, 0, -0.245, 0.0, { sy: 0.45, sx: 0.8, sz: 1 }, 10, 7);
    });
    mach('venchik', (Q) => {
        Q.stab(0.01, 0.12, F.holzHell, 0, -0.04, 0, 'y', 8);
        for (let i = 0; i < 5; i++) Q.geo(new THREE.TorusGeometry(0.032, 0.003, 4, 12), F.stahl, 0, -0.17, 0, { ry: i * Math.PI / 5, sy: 2.6 });
    });
    mach('lopatka', (Q) => { Q.stab(0.008, 0.18, F.holz, 0, -0.07, 0, 'y', 6); Q.box(0.075, 0.12, 0.004, F.holzDunkel, 0, -0.22, 0.0); });
    mach('polovnik', (Q) => {
        Q.stab(0.007, 0.26, F.stahl, 0, -0.1, 0, 'y', 6);
        Q.drehkoerper([[0, 0], [0.025, 0.003], [0.045, 0.02], [0.05, 0.045], [0.044, 0.045], [0.04, 0.025], [0.02, 0.01], [0, 0.008]], F.stahl, 0, -0.27, 0, 14, { rx: Math.PI });
    });
    mach('skalka', (Q) => { Q.stab(0.03, 0.34, F.holzHell, 0, -0.03, 0, 'x', 14); [-1, 1].forEach(s => Q.stab(0.013, 0.08, F.holz, s * 0.2, -0.03, 0, 'x', 8)); });
    mach('tyorka', (Q) => {
        Q.box(0.1, 0.24, 0.012, F.stahl, 0, -0.22, 0); Q.box(0.012, 0.05, 0.02, F.holzDunkel, 0, -0.01, 0);
        for (let r = 0; r < 6; r++) for (let c = 0; c < 3; c++) Q.box(0.018, 0.012, 0.006, 0x40464c, -0.03 + c * 0.03, -0.1 - r * 0.032, 0.006, { rz: 0.6 });
    });
    mach('kanne', (Q) => {   // Gießkrug: Griff an der Hand, Körper seitlich nach vorn
        Q.drehkoerper([[0, 0], [0.055, 0], [0.065, 0.04], [0.06, 0.14], [0.05, 0.17], [0.058, 0.185]], F.weiss, 0, -0.15, 0.1, 16, {});
        Q.drehkoerper([[0.0655, 0.06], [0.0655, 0.09]], F.kobalt, 0, -0.15, 0.1, 16, {});
        Q.geo(new THREE.TorusGeometry(0.05, 0.008, 6, 12, Math.PI), F.weiss, 0, -0.09, 0.05, { rx: Math.PI / 2, rz: Math.PI / 2 });
        Q.geo(new THREE.ConeGeometry(0.022, 0.07, 6), F.weiss, 0, 0.0, 0.17, { rx: Math.PI / 2 });
    });
    mach('salzfass', (Q) => { Q.box(0.07, 0.05, 0.07, F.holz, 0, -0.04, 0.0); Q.box(0.075, 0.012, 0.075, F.holzDunkel, 0, 0.0, 0.0); });
    mach('tuch', (Q) => { Q.box(0.2, 0.2, 0.01, F.weiss, 0, -0.1, 0); Q.box(0.2, 0.025, 0.012, F.rot, 0, -0.17, 0); Q.box(0.2, 0.025, 0.012, F.rot, 0, -0.07, 0); });
    return T;
}
