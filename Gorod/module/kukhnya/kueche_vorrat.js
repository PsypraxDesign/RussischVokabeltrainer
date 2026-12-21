// Küche in 3D – Vorräte und Geräte an ihren festen Plätzen, mit Klickflächen (Wörter), Zielen (Stufe „produkty“)
// und Drumherum-Namen. Jedes Wort hat genau einen Platz. Zutaten kommen als Modelle aus speisen3d (Hülle),
// Geräte aus kueche_geraete.js. Rückgabe: lage (id → Weltpunkt, woher Zutaten fliegen) und Tisch-Plätze.

import { PLATZ, F, TISCH, INSEL, HERD } from './kueche_masse.js';
import { MODELL } from './kueche_geraete.js';

const ZUTATEN = ['svyokla', 'kapusta', 'kartofel', 'morkov', 'luk', 'chesnok', 'pomidor', 'ogurets', 'solyony_ogurets', 'goroshek', 'ukrop', 'griby', 'yabloko', 'limon', 'yagody', 'yaytso', 'moloko', 'smetana', 'tvorog', 'kvas', 'maslo', 'rast_maslo', 'mayonez', 'muka', 'grechka', 'sakhar', 'sol', 'perets', 'lavr', 'tomat_pasta', 'myaso', 'farsh', 'kolbasa', 'khleb', 'myod', 'varenye', 'drozhzhi'];

export function vorrat(B) {
    const { k, THREE, S, G, sp, hs, zone } = B;
    const q = k.quader, lage = {};
    const bigBox = (cx, y, cz, w, h, d) => q(cx - w / 2, y, cz - d / 2, cx + w / 2, y + h, cz + d / 2);
    const mind = (b, m = 0.12) => {                          // mindestens m breit/hoch – kleine Dinge sollen sich antippen lassen
        const c = b.getCenter(new THREE.Vector3()), g = b.getSize(new THREE.Vector3());
        ['x', 'y', 'z'].forEach(a => { if (g[a] < m) { const d = (m - g[a]) / 2; b.min[a] -= d; b.max[a] += d; } });
        return b;
    };
    function reg(id, box, von, auch) {
        mind(box, 0.11);
        hs(id, box, von, auch);
        if (ZUTATEN.includes(id)) k.ziel('ziel-z-' + id, box.clone(), von);
        const c = box.getCenter(new THREE.Vector3()); lage[id] = c;
    }
    // Zutat (Modell aus speisen3d) hinstellen; liefert die Weltbox
    const huellen = new Map();
    function modellBox(id) {
        if (!huellen.has(id)) { const g = sp.ding(id); g.updateMatrixWorld(true); huellen.set(id, new THREE.Box3().setFromObject(g)); }
        return huellen.get(id);
    }
    function zutat(id, x, y, z, o = {}) {
        const s = o.s || 1, g = sp.ding(id);
        const bb = modellBox(id);
        const yb = o.haengt ? y - bb.max.y * s : y;
        S.gruppe(g, x, yb, z, o.ry || 0, s);
        const w = new THREE.Box3();
        const co = Math.cos(o.ry || 0), si = Math.sin(o.ry || 0);
        [bb.min, bb.max].forEach(p => [bb.min, bb.max].forEach(p2 => [bb.min, bb.max].forEach(p3 => {
            const px = p.x * s, pz = p3.z * s;
            w.expandByPoint(new THREE.Vector3(x + px * co + pz * si, yb + p2.y * s, z - px * si + pz * co));
        })));
        return w;
    }
    function zutatReg(id, x, y, z, o = {}) { reg(id, zutat(id, x, y, z, o), o.von); }
    // mehrere gleiche Stücke (Haufen) – eine Klickfläche für alle
    function haufen(id, liste, von, o = {}) {
        const ges = new THREE.Box3();
        liste.forEach(([x, y, z, ry]) => ges.union(zutat(id, x, y, z, { ry: ry || 0, s: o.s })));
        reg(id, ges, von);
    }
    // eigenes Gerät (kueche_geraete.js) + Klickfläche
    function geraet(id, x, y, z, ry, w, h, d, o = {}) {
        MODELL[o.modell || id](S.ort(x, y, z, ry || 0, o.s || 1), THREE, o.metall ? G.ort(x, y, z, ry || 0, o.s || 1) : o.r);   // metall: blanke Teile in den glänzenden Sammler
        if (o.zone) return bigBox(x, y, z, w, h, d);
        const b = bigBox(x, y, z, w, h, d); hs(id, mind(b, 0.12), o.von); lage[id] = b.getCenter(new THREE.Vector3());
        return b;
    }

    // =============================================================== Kühlschrank (innen), Boden: x ≈ 2,1
    const KV = [2.85, -4.88];                                // vor der offenen Tür – von weiter südlich verdeckt die Seitenwand das vordere Fach
    [[1.572, [['mayonez', -5.36], ['smetana', -5.2]]],
     [1.232, [['kvas', -5.36], ['moloko', -5.18], ['yaytso', -4.98]]],
     [0.872, [['tvorog', -5.36], ['maslo', -5.2], ['solyony_ogurets', -5.03]]],
     [0.512, [['myaso', -5.33], ['kolbasa', -5.17], ['farsh', -5.0]]]].forEach(([y, liste]) => liste.forEach(([id, z]) => zutatReg(id, 2.08, y, z, { von: KV, ry: id === 'kolbasa' ? Math.PI / 2 : 0 })));
    // Kühlschrank-Wörter: nur die Hülle, nicht der Innenraum (sonst verdeckt sie die Vorräte)
    [[1.7, 0, -5.5, 1.76, 1.95, -4.8], [1.7, 0, -5.5, 2.4, 1.95, -5.46], [1.7, 0, -4.84, 2.4, 1.95, -4.8], [1.7, 1.87, -5.5, 2.4, 1.95, -4.8], [1.7, 0, -5.5, 2.4, 0.1, -4.8],
     [2.4, 0.02, -5.5, 3.08, 1.9, -5.34]].forEach(b => hs('kholodilnik', q(...b), KV));
    // Die Hülle verdeckt, was drinnen liegt: Ziele („Zutaten holen“) gehen sonst jedem Wort vor und ließen sich durch die
    // Seitenwand antippen – der Rahmen schwebte dann vor der Wand. Knapp innerhalb der Wortflächen, damit diese vorn bleiben.
    [[1.71, 0, -5.49, 1.75, 1.95, -4.81], [1.71, 0, -5.49, 2.39, 1.95, -5.47], [1.71, 0, -4.83, 2.39, 1.95, -4.81], [1.71, 1.88, -5.49, 2.39, 1.94, -4.81], [1.71, 0.01, -5.49, 2.39, 0.09, -4.81]].forEach(b => k.sperre(q(...b)));
    lage.kholodilnik = new THREE.Vector3(2.1, 1.0, -5.1);

    // =============================================================== Gemüsekiste am Boden, Korb, Kohl
    const KISTE = [3.0, -4.5];
    haufen('kartofel', [[1.86, 0.04, -4.69, 0.2], [1.95, 0.04, -4.66, 1.1], [1.88, 0.04, -4.74, 2.0], [1.92, 0.1, -4.7, 0.5]], KISTE);
    haufen('svyokla', [[2.22, 0.04, -4.68, 0], [2.3, 0.04, -4.66, 1], [2.25, 0.04, -4.74, 2]], KISTE);
    haufen('morkov', [[1.86, 0.04, -4.42, 0.2], [1.94, 0.05, -4.44, 1.2], [1.88, 0.1, -4.43, 2.2]], KISTE);
    haufen('luk', [[2.22, 0.04, -4.42, 0], [2.3, 0.04, -4.44, 1], [2.25, 0.04, -4.38, 2], [2.27, 0.1, -4.42, 3]], KISTE);
    zutatReg('kapusta', 3.3, 0.92, -5.22, { von: [3.6, -4.3] });

    // =============================================================== Fensterbank Nord: Dill im Glas
    S.zyl(0.04, 0.12, 0xd6e8ee, 3.55, 1.025, -5.4, 10, 0.045);
    zutatReg('ukrop', 3.55, 1.03, -5.4, { von: [3.9, -3.7] });
    // Gewürzbord an der Westwand (Vorräte in Gläsern, Säcken, Dosen)
    [['grechka', -4.0], ['muka', -3.6], ['sakhar', -3.2], ['goroshek', -2.8]].forEach(([id, z]) => zutatReg(id, 1.87, 2.05, z, { von: [2.9, -3.0] }));
    [['lavr', -4.0], ['drozhzhi', -3.7], ['tomat_pasta', -3.4], ['myod', -3.05], ['varenye', -2.7]].forEach(([id, z]) => zutatReg(id, 1.87, 1.63, z, { von: [2.9, -3.0] }));
    // Arbeitsplatte West: Beeren, Mikrowelle, Wasserkessel
    zutatReg('yagody', 2.0, 0.92, -3.37, { von: [2.9, -3.0] });
    hs('kholodilnik', q(2.4, 0.02, -5.5, 3.1, 1.92, -5.3), [2.8, -4.2]);
    reg('plita', q(3.78, 0.9, -2.95, 4.82, 0.96, -2.25), [4.3, -1.5]);
    reg('rakovina', q(3.62, 0.8, -5.34, 4.54, 0.93, -4.98), [4.1, -3.9]);
    reg('dukhovka', q(5.93, 0.74, -4.94, 6.47, 1.28, -4.84), [5.9, -3.7]);
    geraet('mikrovolnovka', 2.0, 0.92, -3.85, Math.PI / 2, 0.34, 0.27, 0.46, { von: [2.9, -3.7] });
    geraet('chainik', 2.0, 0.92, -2.55, Math.PI / 2, 0.24, 0.19, 0.24, { von: [2.9, -2.9] });
    // =============================================================== Nordzeile (rechts der Spüle)
    S.box(0.24, 0.016, 0.15, F.holz, 4.85, 0.92, -5.2);                            // Besteckbrett
    { const o = S.ort(4.8, 0.936, -5.2, 0.0); MODELL.loeffel(o); const o2 = S.ort(4.9, 0.936, -5.2, 0.0); MODELL.gabel(o2);
      hs('lozhka', mind(q(4.75, 0.93, -5.33, 4.84, 0.96, -5.1), 0.1), [4.6, -3.9]); hs('vilka', mind(q(4.85, 0.93, -5.33, 4.95, 0.96, -5.1), 0.1), [4.6, -3.9]); lage.lozhka = new THREE.Vector3(4.8, 0.95, -5.2); lage.vilka = new THREE.Vector3(4.9, 0.95, -5.2); }
    // Tomaten in der Schüssel, Gurken auf dem Teller
    MODELL.miska(S.ort(5.17, 0.92, -5.2, 0, 0.8), THREE);
    haufen('pomidor', [[5.12, 0.945, -5.17, 0], [5.22, 0.945, -5.2, 1], [5.16, 0.945, -5.26, 2], [5.17, 1.0, -5.2, 0.5]], [5.0, -3.9]);
    MODELL.teller(S.ort(5.58, 0.92, -5.17, 0, 1.2), THREE);
    haufen('ogurets', [[5.55, 0.95, -5.17, 0.4], [5.62, 0.95, -5.2, 0.1], [5.58, 0.99, -5.16, 0.8]], [5.0, -3.9]);

    // =============================================================== Ostzeile (Gewürze, Rollholz, Brot) und Regale
    zutatReg('rast_maslo', 6.2, 0.92, -4.78, { von: [5.3, -3.9] });
    zutatReg('sol', 6.2, 0.92, -4.58, { von: [5.3, -3.9] });
    zutatReg('perets', 6.2, 0.92, -4.4, { von: [5.3, -3.9] });
    { const b = geraet('skalka', 6.2, 0.92, -4.02, 0, 0.12, 0.08, 0.4, { von: [5.3, -3.9] }); }
    S.box(0.34, 0.02, 0.28, F.holzHell, 6.22, 0.92, -3.62);
    zutatReg('khleb', 6.22, 0.94, -3.62, { von: [5.3, -3.9] });
    // Teller im Ständer, Teegläser
    geraet('tarelka', 6.3, 1.53, -4.5, 0, 0.3, 0.26, 0.3, { modell: 'tellerRack', von: [5.4, -3.9] });
    [-3.95, -3.84, -3.73].forEach((z, i) => { MODELL.stakan(S.ort(6.3, 1.53, z, 0), THREE); });
    hs('stakan', mind(q(6.2, 1.53, -4.0, 6.4, 1.64, -3.68), 0.1), [5.4, -3.9]); lage.stakan = new THREE.Vector3(6.3, 1.58, -3.84);
    // Einmachgläser und Flaschen oben (Drumherum)
    [[-4.72, 0xa51e3a], [-4.57, F.gelb], [-4.42, F.gruen]].forEach(([z, f]) => { S.zyl(0.045, 0.13, 0xd6e8ee, 6.3, 1.98, z, 10); S.zyl(0.04, 0.1, f, 6.3, 1.985, z, 10); S.zyl(0.048, 0.016, F.rot, 6.3, 2.11, z, 10); });
    zone('banka', q(6.2, 1.98, -4.8, 6.4, 2.13, -4.34));
    [[-3.92, 0x4a6a2a], [-3.78, 0x6a4a2a]].forEach(([z, f]) => { S.zyl(0.03, 0.2, f, 6.3, 1.98, z, 10, 0.034); S.zyl(0.011, 0.07, f, 6.3, 2.18, z, 8, 0.016); S.zyl(0.014, 0.014, F.gold, 6.3, 2.25, z, 8); });
    zone('butylka', q(6.22, 1.98, -4.0, 6.38, 2.27, -3.7));

    // =============================================================== Anrichte unter dem Ostfenster: Samowar, Tassen, Pilzkorb, Obstschale
    if (!B.modell) {                                        // mit Blender-Modell steht die Anrichte schon (t_zeilen.py)
    S.box(0.4, 0.78, 1.8, F.kobalt, 6.3, 0, -2.5, { ton: -0.1 });
    for (let i = 0; i < 3; i++) { const z = -3.4 + (i + 0.5) * 0.6; S.box(0.026, 0.62, 0.52, F.kobalt, 6.1 - 0.013, 0.08, z, { ton: 0.0 }); S.box(0.014, 0.5, 0.42, F.kobalt, 6.1 - 0.03, 0.14, z, { ton: -0.08 }); S.kugel(0.018, F.gold, 6.1 - 0.045, 0.45, z + 0.17, undefined, 8, 6); }
    k.kiste(0.46, 0.04, 1.86, B.M.holz, 6.28, 0.78, -2.5);
    }
    geraet('samovar', 6.3, 0.82, -3.1, -Math.PI / 2, 0.44, 0.66, 0.46, { von: [5.4, -3.0], metall: true });      // Hahn zeigt in den Raum
    [-2.8, -2.66].forEach(z => MODELL.chashka(S.ort(6.3, 0.82, z, 0), THREE));
    hs('chashka', mind(q(6.2, 0.82, -2.88, 6.4, 0.9, -2.58), 0.1), [5.4, -2.9]); lage.chashka = new THREE.Vector3(6.3, 0.86, -2.73);
    S.drehkoerper([[0, 0], [0.12, 0], [0.14, 0.1], [0.13, 0.15], [0.12, 0.15], [0.1, 0.1], [0, 0.02]].map(([r, y]) => [r, y]), 0xb8884a, 6.3, 0.82, -2.35, 14);
    zutatReg('griby', 6.3, 0.9, -2.35, { von: [5.4, -2.5] });
    MODELL.miska(S.ort(6.3, 0.82, -1.95, 0, 0.8), THREE);
    zutatReg('yabloko', 6.26, 0.86, -1.98, { von: [5.4, -1.8] });
    zutatReg('limon', 6.34, 0.86, -1.92, { von: [5.4, -1.8] });
    zone('korzina', q(1.9, 0, -1.2, 2.3, 0.4, -0.7));

    // =============================================================== Wandschiene Nord (Küchenhelfer)
    S.stab(0.01, 0.95, F.stahl, 5.5, 1.72, -5.46, 'x', 8);
    [[5.2, 'kryshka'], [5.4, 'tyorka'], [5.56, 'polovnik'], [5.7, 'venchik'], [5.85, 'lopatka']].forEach(([x, id]) => {
        S.stab(0.003, 0.05, F.stahl, x, 1.7, -5.46, 'y', 4);
        if (id === 'kryshka') S.drehkoerper([[0, 0.02], [0.05, 0.02], [0.1, 0.0], [0.115, 0.0], [0.115, 0.01], [0.1, 0.012], [0.05, 0.03], [0, 0.04]], 0xf2eee3, x, 1.5, -5.4, 20, { rx: Math.PI / 2 });
        else MODELL[id](S.ort(x, { tyorka: 1.44, polovnik: 1.375, venchik: 1.385, lopatka: 1.38 }[id], -5.43, 0), THREE);
    });
    hs('kryshka', mind(q(5.07, 1.5, -5.5, 5.33, 1.7, -5.36), 0.1), [5.2, -3.9]); lage.kryshka = new THREE.Vector3(5.2, 1.6, -5.43);
    hs('tyorka', q(5.34, 1.43, -5.5, 5.48, 1.7, -5.38), [5.2, -3.9]); lage.tyorka = new THREE.Vector3(5.41, 1.55, -5.43);
    hs('polovnik', q(5.5, 1.35, -5.5, 5.62, 1.72, -5.38), [5.2, -3.9]); lage.polovnik = new THREE.Vector3(5.56, 1.5, -5.43);
    hs('venchik', q(5.64, 1.43, -5.5, 5.76, 1.72, -5.38), [5.2, -3.9]); lage.venchik = new THREE.Vector3(5.7, 1.55, -5.43);
    hs('lopatka', q(5.79, 1.39, -5.5, 5.91, 1.72, -5.38), [5.2, -3.9]); lage.lopatka = new THREE.Vector3(5.85, 1.55, -5.43);
    // Knoblauchzopf an der Westwand (hängt am Nagel)
    S.stab(0.004, 0.55, F.holz, 1.74, 1.42, -1.96, 'y', 5);
    [0, 1, 2, 3, 4].forEach(i => zutat('chesnok', 1.8 + (i % 2) * 0.03, 1.64 - i * 0.1, -1.96 + (i % 2) * 0.03, { ry: i, s: 1 }));
    { const b = new THREE.Box3(); for (let i = 0; i < 5; i++) b.union(q(1.74, 1.64 - i * 0.1, -2.04, 1.9, 1.74 - i * 0.1, -1.88)); reg('chesnok', b, [2.8, -1.4]); }
    zone('kartina', q(1.7, 1.4, -1.5, 1.77, 1.85, -1.0)); zone('kartina', q(1.7, 1.77, -1.95, 1.77, 2.12, -1.55)); zone('kartina', q(1.7, 1.77, -0.95, 1.77, 2.12, -0.55)); zone('kartina', q(1.7, 1.22, -1.4, 1.77, 1.5, -1.1));

    // =============================================================== Kochinsel: Arbeitsgeräte (feste Plätze, Gefäße bleiben stehen)
    const I = PLATZ;
    geraet('kastryulya', I.kastryulya.x, 0.92, I.kastryulya.z, 0, 0.3, 0.18, 0.26, { von: [4.3, -1.0] });
    geraet('skovoroda', I.skovoroda.x, 0.92, I.skovoroda.z, 0, 0.3, 0.07, 0.5, { von: [4.3, -1.0] });
    geraet('miska', I.miska.x, 0.92, I.miska.z, 0, 0.34, 0.1, 0.34, { von: [4.3, -1.0] });
    geraet('doska', I.doska.x, 0.92, I.doska.z, 0, 0.52, 0.03, 0.36, { von: [4.0, -1.0] });
    geraet('durshlag', I.durshlag.x, 0.92, I.durshlag.z, 0, 0.34, 0.12, 0.3, { von: [4.0, -1.0] });
    geraet('vesy', I.vesy.x, 0.92, I.vesy.z, 0, 0.24, 0.14, 0.19, { von: [4.9, -1.2] });
    // Küchenwecker mit Anzeige (Anzeigefläche ist beweglich, siehe kueche_tier.js)
    geraet('taymer', I.taymer.x, 0.92, I.taymer.z, 0, 0.18, 0.11, 0.08, { von: [4.9, -1.2] });
    // Messer auf dem Brett (liegt dort, bis Vera es nimmt)
    const nozhBox = bigBox(I.doska.x + 0.07, 0.945, I.doska.z + 0.05, 0.22, 0.04, 0.05);
    hs('nozh', mind(nozhBox, 0.12), [4.0, -1.0]); lage.nozh = nozhBox.getCenter(new THREE.Vector3());

    // =============================================================== Esstisch und Zubehör
    const t = TISCH;
    hs('stol', q(t.x - t.w / 2, 0.0, t.z - t.d / 2, t.x + t.w / 2, t.h - 0.02, t.z + t.d / 2), [4.0, -0.4]);
    hs('stol', q(t.x - t.w / 2 - 0.03, t.h - 0.02, t.z - t.d / 2 - 0.03, t.x + t.w / 2 + 0.03, t.h + 0.005, t.z + t.d / 2 + 0.03), [4.0, -0.4]);
    lage.stol = new THREE.Vector3(t.x, t.h, t.z);
    // Serviettenhalter, Blumen
    geraet('salfetka', 5.85, t.h + 0.006, -0.1, 0, 0.14, 0.17, 0.08, { von: [4.3, -0.5] });
    S.drehkoerper([[0, 0], [0.04, 0], [0.055, 0.06], [0.04, 0.14], [0.03, 0.16]], F.kobalt, 5.92, t.h + 0.006, -0.46, 12);
    S.drehkoerper([[0.0555, 0.045], [0.0555, 0.075]], F.weiss, 5.92, t.h + 0.006, -0.46, 12);
    for (let i = 0; i < 11; i++) {
        const a = i * 2.4, r = 0.03 + (i % 3) * 0.015, bl = i % 3 === 0 ? 0x4f7fd0 : 0xf4f1e6;
        S.stab(0.003, 0.2 + (i % 4) * 0.03, F.gruen, 5.92 + Math.cos(a) * r * 0.6, t.h + 0.2, -0.46 + Math.sin(a) * r * 0.6, 'y', 4);
        S.kugel(i % 3 === 0 ? 0.03 : 0.026, bl, 5.92 + Math.cos(a) * r, t.h + 0.3 + (i % 4) * 0.02, -0.46 + Math.sin(a) * r, { sy: 0.45 }, 8, 5);
        if (i % 3 !== 0) S.kugel(0.012, F.gelb, 5.92 + Math.cos(a) * r, t.h + 0.312 + (i % 4) * 0.02, -0.46 + Math.sin(a) * r, undefined, 6, 4);
    }
    zone('tsvetok', q(5.82, t.h + 0.1, -0.58, 6.02, t.h + 0.4, -0.34));
    // Streu auf dem Tisch (Zuckerdose = Gschel, damit der Tisch nicht leer aussieht) – kein eigenes Wort
    S.drehkoerper([[0, 0], [0.04, 0], [0.05, 0.04], [0.045, 0.08], [0.02, 0.085]], F.weiss, 5.85, t.h + 0.006, 0.0, 12); S.drehkoerper([[0.0505, 0.02], [0.0505, 0.05]], F.kobalt, 5.85, t.h + 0.006, 0.0, 12);

    return { lage };
}
