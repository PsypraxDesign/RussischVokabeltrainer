// Küche in 3D – Hülle (Wände, Fenster, Decke, Boden), Einbauküche, Kochinsel, Kühlschrank, Backofen, Esstisch.
// Alles Einfarbige geht in die Sammler S (matt) und G (glänzend) = je ein Zeichenaufruf; Texturen als eigene Netze.
// B = { k, THREE, S, G, M, F, imHaus, zone, hs, hind } aus kueche_bau.js. Gibt zurück, was Vera, Tisch und Stufen brauchen.

import { X1, X2, Z1, Z2, H, TOP, FENSTER_N, FENSTER_O, INSEL, HERD, TISCH, F } from './kueche_masse.js';

export function moebel(B) {
    const { k, THREE, S, G, M, imHaus, zone, hind } = B;
    const q = k.quader;
    const cx = (X1 + X2) / 2, cz = (Z1 + Z2) / 2;
    const aus = {};                                                    // was die Stufen brauchen
    const flach = (geo, mat, x, y, z) => { const n = k.netz(geo, mat, x, y, z); n.castShadow = false; return n; };
    // Garten hinter den Fenstern (gemaltes Bild)
    function garten() {
        const gn = new THREE.PlaneGeometry(8, 4.6); flach(gn, M.garten, 4.1, 1.55, Z1 - 1.5);
        const go = new THREE.PlaneGeometry(8, 4.6); go.rotateY(-Math.PI / 2); flach(go, M.garten, X2 + 1.5, 1.55, -2.5);
    }
    // Lagen der vier Stühle (Tisch, Gäste, Handtuch über der Lehne)
    const t0 = TISCH;
    aus.stuehle = { w: { x: t0.x - 0.88, z: t0.z }, e: { x: t0.x + 0.78, z: t0.z }, n: { x: t0.x - 0.2, z: t0.z - 0.7 }, s: { x: t0.x - 0.2, z: t0.z + 0.77 } };
    // Ofentür (beweglich): Scharnier unten bei y 1,0, beim Backen öffnet sie sich nach vorn
    function ofenTuer() {
        const tuer = new THREE.Group(); tuer.position.set(6.2, 1.0, Z1 + 0.6 + 0.012); tuer.userData.einzeln = true; k.szene.add(tuer);
        const D = B.mini(tuer);
        D.box(0.54, 0.52, 0.03, F.creme, 0, -0.01, 0.0, {}); D.box(0.4, 0.3, 0.012, 0x15161a, 0, 0.1, 0.02);
        D.box(0.5, 0.03, 0.03, F.stahl, 0, 0.42, 0.04); D.box(0.03, 0.03, 0.04, F.stahl, -0.2, 0.42, 0.02); D.box(0.03, 0.03, 0.04, F.stahl, 0.2, 0.42, 0.02);
        D.fertig();
        aus.ofenTuer = tuer;
    }
    // Bemalte Flächen an der Westwand: drei Gschel-Teller und ein Bild
    function wandbilder() {
        [[-1.75, 1.95, 0.17], [-0.75, 1.95, 0.17], [-1.25, 1.35, 0.14]].forEach(([z, y, r]) => {
            const g = new THREE.CircleGeometry(r, 20); g.rotateY(Math.PI / 2); flach(g, M.teller, X1 + 0.012, y, z);
        });
        const bildG = new THREE.PlaneGeometry(0.46, 0.35); bildG.rotateY(Math.PI / 2); flach(bildG, M.bild, X1 + 0.03, 1.62, -1.25);
    }
    // Mit Blender-Modell (werkzeuge/kueche_blender, geladen in raum3d.js) steht alles Feste schon da: hier nur Garten, Ofentür, Bemaltes
    if (B.modell) { garten(); ofenTuer(); wandbilder(); return aus; }

    // ===================================================================== Hülle (nur ohne Wohnhaus)
    if (!imHaus) {
        const bg = new THREE.PlaneGeometry(X2 - X1, Z2 - Z1); bg.rotateX(-Math.PI / 2);
        flach(bg, M.boden, cx, 0, cz).receiveShadow = true;
        const dg = new THREE.PlaneGeometry(X2 - X1, Z2 - Z1); dg.rotateX(Math.PI / 2);
        flach(dg, k.stoff(0xf3eddd, 0.95), cx, H, cz);
        const wand = k.stoff(0xf1eadb, 0.95);
        const W = (x1, y1, z1, x2, y2, z2) => k.kiste(x2 - x1, y2 - y1, z2 - z1, wand, (x1 + x2) / 2, y1, (z1 + z2) / 2);
        // Nordwand mit Fenster, Ostwand mit Fenster, West- und Südwand (Türblätter davor)
        W(X1 - 0.12, 0, Z1 - 0.12, FENSTER_N.x1, H, Z1); W(FENSTER_N.x2, 0, Z1 - 0.12, X2 + 0.12, H, Z1);
        W(FENSTER_N.x1, 0, Z1 - 0.12, FENSTER_N.x2, FENSTER_N.y1, Z1); W(FENSTER_N.x1, FENSTER_N.y2, Z1 - 0.12, FENSTER_N.x2, H, Z1);
        W(X2, 0, Z1 - 0.12, X2 + 0.12, H, FENSTER_O.z1); W(X2, 0, FENSTER_O.z1, X2 + 0.12, FENSTER_O.y1, FENSTER_O.z2);
        W(X2, FENSTER_O.y2, FENSTER_O.z1, X2 + 0.12, H, FENSTER_O.z2); W(X2, 0, FENSTER_O.z2, X2 + 0.12, H, Z2 + 0.12);
        W(X1 - 0.12, 0, Z1, X1, H, Z2 + 0.12); W(X1 - 0.12, 0, Z2, X2 + 0.12, H, Z2 + 0.12);
        garten();
        // Fensterrahmen weiß, Kreuz, Fensterbänke
        const rahmen = (x1, x2, y1, y2, z, dir) => {
            const t = 0.05, w = x2 - x1, h = y2 - y1;
            if (dir === 'n') {
                S.box(w, t, 0.06, F.weiss, (x1 + x2) / 2, y1, z); S.box(w, t, 0.06, F.weiss, (x1 + x2) / 2, y2 - t, z);
                S.box(t, h, 0.06, F.weiss, x1 + t / 2, y1, z); S.box(t, h, 0.06, F.weiss, x2 - t / 2, y1, z);
                S.box(0.035, h, 0.04, F.weiss, (x1 + x2) / 2, y1, z); S.box(w, 0.035, 0.04, F.weiss, (x1 + x2) / 2, y1 + h * 0.62, z);
            } else {
                S.box(0.06, t, w, F.weiss, z, y1, (x1 + x2) / 2); S.box(0.06, t, w, F.weiss, z, y2 - t, (x1 + x2) / 2);
                S.box(0.06, h, t, F.weiss, z, y1, x1 + t / 2); S.box(0.06, h, t, F.weiss, z, y1, x2 - t / 2);
                S.box(0.04, h, 0.035, F.weiss, z, y1, (x1 + x2) / 2); S.box(0.04, 0.035, w, F.weiss, z, y1 + h * 0.62, (x1 + x2) / 2);
            }
        };
        rahmen(FENSTER_N.x1, FENSTER_N.x2, FENSTER_N.y1, FENSTER_N.y2, Z1 - 0.03, 'n');
        rahmen(FENSTER_O.z1, FENSTER_O.z2, FENSTER_O.y1, FENSTER_O.y2, X2 + 0.03, 'o');
        // Türblätter (geschlossen): weiß, zwei Füllungen, Messinggriff
        const tuer = (dir, a, breite) => {
            const h = 2.1, t = 0.045;
            if (dir === 'w') {
                const z = a;
                S.box(t, h, breite, F.weiss, X1 + t / 2, 0, z); S.box(0.02, h * 0.38, breite * 0.7, F.cremeDunkel, X1 + t + 0.01, 0.12, z); S.box(0.02, h * 0.38, breite * 0.7, F.cremeDunkel, X1 + t + 0.01, 1.1, z);
                G.kugel(0.03, F.gold, X1 + t + 0.04, 1.0, z + breite * 0.38, { sx: 1, sy: 1, sz: 1 });
            } else {
                const x = a;
                S.box(breite, h, t, F.weiss, x, 0, Z2 - t / 2); S.box(breite * 0.7, h * 0.38, 0.02, F.cremeDunkel, x, 0.12, Z2 - t - 0.01); S.box(breite * 0.7, h * 0.38, 0.02, F.cremeDunkel, x, 1.1, Z2 - t - 0.01);
                G.kugel(0.03, F.gold, x + breite * 0.38, 1.0, Z2 - t - 0.04);
            }
        };
        tuer('w', 0.2, 1.0); tuer('s', 2.6, 1.0);
        // Balken unter der Decke
        [-4.6, -2.6, -0.6].forEach(z => S.box(X2 - X1, 0.13, 0.14, F.holzDunkel, cx, H - 0.13, z));
    }
    // Fensterbank, Gardinen, Sockelleisten gehören zur Küche selbst (auch im Haus)
    S.box(2.0, 0.04, 0.2, F.holzHell, 4.1, 0.985, Z1 + 0.1);                                    // Bank Nord
    S.box(0.2, 0.04, 1.9, F.holzHell, X2 - 0.1, 0.985, -2.5);                                    // Bank Ost
    // Gardine Nord: Kappe in der oberen Hälfte, blaue Borte unten
    for (let i = 0; i < 7; i++) {
        const x = 3.2 + 0.14 + i * 0.253;
        S.box(0.25, 0.62, 0.025, F.weiss, x, 1.66, Z1 + 0.07 + (i % 2) * 0.02);
        S.box(0.25, 0.06, 0.03, F.kobalt, x, 1.62, Z1 + 0.07 + (i % 2) * 0.02);
    }
    S.stab(0.014, 2.0, F.holzDunkel, 4.1, 2.28, Z1 + 0.09, 'x', 6);
    // Gardinen Ost: zwei Schals
    [[-3.58, -3.3], [-1.7, -1.42]].forEach(([za, zb]) => {
        for (let i = 0; i < 3; i++) { const z = za + (zb - za) * (i + 0.5) / 3; S.box(0.024, 1.35, (zb - za) / 3, F.weiss, X2 - 0.08 - (i % 2) * 0.02, 0.98, z, { ton: -0.02 * i }); S.box(0.03, 0.05, (zb - za) / 3, F.kobalt, X2 - 0.08 - (i % 2) * 0.02, 0.98, z); }
    });
    S.stab(0.014, 2.2, F.holzDunkel, X2 - 0.09, 2.36, -2.5, 'z', 6);
    // Sockelleisten (sichtbare Stücke)
    S.box(0.014, 0.09, 1.5, F.holzHell, X1 + 0.007, 0, -1.15); S.box(3.4, 0.09, 0.014, F.holzHell, 4.8, 0, Z2 - 0.007);
    S.box(0.014, 0.09, 2.2, F.holzHell, X2 - 0.007, 0, -0.5);

    // ===================================================================== Einbauküche
    // Tür-/Schubladenfront auf einer Fläche: dir = Richtung, nach der sie zeigt; a = Lage entlang der Fläche, b = Ebene
    function front(Sx, dir, a, b, y, w, h, farbe, knopf = F.creme) {
        const nx = dir === 'e' ? 1 : dir === 'w' ? -1 : 0, nz = dir === 's' ? 1 : dir === 'n' ? -1 : 0;
        const dim = (ww, hh, tt) => (nx ? [tt, hh, ww] : [ww, hh, tt]);
        const pt = (off, da = 0) => (nx ? [b + nx * off, a + da] : [a + da, b + nz * off]);
        let p = pt(0.012); Sx.box(...dim(w, h, 0.024), farbe, p[0], y, p[1]);
        p = pt(0.027); Sx.box(...dim(w - 0.11, h - 0.11, 0.014), farbe, p[0], y + 0.055, p[1], { ton: -0.07 });
        p = pt(0.045, w * 0.38 * (dir === 'n' || dir === 'e' ? -1 : 1));
        if (h > 0.3) Sx.kugel(0.016, knopf, p[0], y + h * 0.7, p[1], undefined, 8, 6); else Sx.kugel(0.016, knopf, p[0] - (nx ? 0 : 0), y + h * 0.5, p[1], undefined, 8, 6);
    }
    const sockel = (x1, z1, x2, z2) => S.box(Math.abs(x2 - x1) - 0.04, 0.09, Math.abs(z2 - z1) - 0.04, F.holzDunkel, (x1 + x2) / 2, 0, (z1 + z2) / 2);
    const platte = (x1, z1, x2, z2, ueber = 0.02) => k.kiste(x2 - x1 + ueber, 0.05, z2 - z1 + ueber, M.holz, (x1 + x2) / 2, 0.87, (z1 + z2) / 2);

    // ---- Nordzeile x 3,1 … 5,9 (unter dem Fenster die Spüle)
    sockel(3.1, Z1, 5.9, Z1 + 0.6);
    S.box(0.5, 0.78, 0.58, F.creme, 3.35, 0.09, Z1 + 0.3); S.box(0.96, 0.55, 0.58, F.creme, 4.08, 0.09, Z1 + 0.3); S.box(1.34, 0.78, 0.58, F.creme, 5.23, 0.09, Z1 + 0.3);
    [[3.325, 0.45], [4.075, 0.5], [4.575, 0.5]].forEach(([x, w]) => front(S, 's', x, Z1 + 0.6, 0.12, w - 0.02, 0.74, F.creme, F.kobalt));
    [[5.05, 1.1], [5.35, 1.1], [5.65, 1.1]].forEach(([x]) => { front(S, 's', x, Z1 + 0.6, 0.62, 0.28, 0.24, F.creme, F.kobalt); front(S, 's', x, Z1 + 0.6, 0.12, 0.28, 0.48, F.creme, F.kobalt); });
    // Arbeitsplatte links und rechts der Spüle (Öffnung x 3,6 … 4,56, z −5,34 … −4,98)
    platte(3.1, Z1, 3.6, Z1 + 0.6); platte(4.56, Z1, 5.9, Z1 + 0.6);
    platte(3.6, Z1, 4.56, -5.34); platte(3.6, -4.98, 4.56, Z1 + 0.6);
    // Becken aus Edelstahl
    G.box(0.96, 0.012, 0.36, F.stahl, 4.08, 0.7, -5.16); G.box(0.012, 0.18, 0.36, F.stahl, 3.6 + 0.006, 0.7, -5.16); G.box(0.012, 0.18, 0.36, F.stahl, 4.56 - 0.006, 0.7, -5.16);
    G.box(0.96, 0.18, 0.012, F.stahl, 4.08, 0.7, -5.34 + 0.006); G.box(0.96, 0.18, 0.012, F.stahl, 4.08, 0.7, -4.98 - 0.006);
    G.zyl(0.025, 0.012, F.stahlDunkel, 4.08, 0.71, -5.16, 12);
    // Wasserhahn: Standrohr, Bogen, Auslauf, Hebel
    G.zyl(0.018, 0.26, F.stahl, 4.08, 0.92, Z1 + 0.08, 10); G.stab(0.014, 0.17, F.stahl, 4.08, 1.17, Z1 + 0.165, 'z', 10);
    G.zyl(0.014, 0.1, F.stahl, 4.08, 1.08, Z1 + 0.245, 10); G.stab(0.01, 0.09, F.stahlDunkel, 4.17, 1.12, Z1 + 0.08, 'x', 8);
    G.kugel(0.02, F.stahl, 4.08, 1.17, Z1 + 0.08);
    // Schwamm, Spülmittel
    S.box(0.1, 0.04, 0.07, F.gelb, 4.7, 0.92, -5.3); S.box(0.1, 0.012, 0.07, F.gruen, 4.7, 0.96, -5.3);
    S.zyl(0.03, 0.17, F.blau, 4.0, 0.92, -5.4, 10); S.zyl(0.014, 0.04, F.weiss, 4.0, 1.09, -5.4, 8);
    // Handtuch (rot-weiß) an der Tür links der Spüle
    S.box(0.24, 0.5, 0.012, F.weiss, 3.3, 0.38, Z1 + 0.62); S.box(0.24, 0.06, 0.014, F.rot, 3.3, 0.8, Z1 + 0.62); S.box(0.24, 0.05, 0.014, F.rot, 3.3, 0.55, Z1 + 0.62); S.box(0.24, 0.05, 0.014, F.rot, 3.3, 0.42, Z1 + 0.62);
    S.stab(0.012, 0.28, F.stahl, 3.3, 0.81, Z1 + 0.625, 'x', 8);

    // ---- Westzeile z −4,2 … −2,0 (x 1,7 … 2,3)
    sockel(X1, -4.2, X1 + 0.6, -2.0);
    S.box(0.58, 0.78, 2.2, F.creme, X1 + 0.29, 0.09, -3.1);
    [[-3.85, 0.55], [-3.3, 0.55], [-2.75, 0.55], [-2.25, 0.5]].forEach(([z, w]) => front(S, 'e', z, X1 + 0.6, 0.12, w - 0.02, 0.74, F.creme, F.kobalt));
    platte(X1, -4.2, X1 + 0.6, -2.0);
    // Fliesenspiegel West (Gschel) und Rand
    const fliese = (w, h, x, y, z, ry) => {
        const g = new THREE.PlaneGeometry(w, h), uv = g.attributes.uv;
        for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * w / 0.3, uv.getY(i) * h / 0.3);
        const n = flach(g, M.fliese, x, y, z); n.rotation.y = ry || 0; return n;
    };
    fliese(2.2, 0.62, X1 + 0.004, 0.92 + 0.31, -3.1, Math.PI / 2);
    S.box(0.014, 0.025, 2.2, F.kobalt, X1 + 0.007, 1.54, -3.1); S.box(0.014, 0.02, 2.2, F.kobalt, X1 + 0.007, 0.92, -3.1);
    // Fliesenspiegel Nord (links, rechts vom Fenster, unter dem Fenster) und Ost
    fliese(0.1, 0.6, 3.15, 1.22, Z1 + 0.004); fliese(0.9, 0.62, 5.45, 1.23, Z1 + 0.004); fliese(1.8, 0.08, 4.1, 0.96, Z1 + 0.004);
    S.box(1.0, 0.025, 0.014, F.kobalt, 5.45, 1.55, Z1 + 0.007);
    fliese(1.5, 0.6, X2 - 0.004, 1.22, -4.15, -Math.PI / 2); S.box(0.014, 0.025, 1.5, F.kobalt, X2 - 0.007, 1.54, -4.15);
    // Gschel-Teller und Bild an der freien Westwand (Rahmen und Ringe: hier oder im Blender-Modell)
    wandbilder();
    [[-1.75, 1.95, 0.17], [-0.75, 1.95, 0.17], [-1.25, 1.35, 0.14]].forEach(([z, y, r]) => S.stab(r + 0.012, 0.012, F.weiss, X1 + 0.006, y, z, 'x', 16));
    S.box(0.03, 0.4, 0.51, F.holz, X1 + 0.015, 1.42, -1.25); S.box(0.02, 0.4 - 0.08, 0.51 - 0.08, F.weiss, X1 + 0.012, 1.46, -1.25);
    // Steckdosen
    [[X1 + 0.012, 1.1, -3.4, 'w'], [4.7, 1.12, Z1 + 0.012, 'n'], [X2 - 0.012, 1.1, -4.5, 'o']].forEach(([x, y, z, d]) => {
        if (d === 'w') S.box(0.014, 0.08, 0.08, F.weiss, x, y, z); else if (d === 'n') S.box(0.08, 0.08, 0.014, F.weiss, x, y, z); else S.box(0.014, 0.08, 0.08, F.weiss, x, y, z);
    });
    // Offene Regale West (Vorräte): zwei Bretter mit Konsolen
    [1.6, 2.02].forEach(y => {
        S.box(0.34, 0.03, 2.1, F.holz, X1 + 0.17, y, -3.1); S.box(0.34, 0.025, 0.03, F.kobalt, X1 + 0.17, y + 0.03, -2.06);
        [-4.1, -3.1, -2.1].forEach(z => S.box(0.3, 0.03, 0.03, F.kobaltDunkel, X1 + 0.15, y - 0.1, z, { rz: 0 }));
    });

    // ---- Ostzeile z −4,9 … −3,4 (x 5,9 … 6,5) + Backofenturm in der Nordostecke
    sockel(5.9, -4.9, X2, -3.4);
    S.box(0.58, 0.78, 1.5, F.creme, 6.2, 0.09, -4.15);
    [[-4.5, 0.74], [-3.75, 0.74]].forEach(([z, w]) => front(S, 'w', z, 5.9, 0.12, w - 0.02, 0.74, F.creme, F.kobalt));
    platte(5.9, -4.9, X2, -3.4);
    // Ost-Regale (Teller, Gläser, Gläser)
    [1.5, 1.95].forEach(y => { S.box(0.36, 0.03, 1.45, F.holz, X2 - 0.18, y, -4.15); S.box(0.025, 0.12, 1.45, F.kobalt, X2 - 0.34, y + 0.03, -4.15); [-4.85, -4.15, -3.45].forEach(z => S.box(0.3, 0.03, 0.03, F.kobaltDunkel, X2 - 0.16, y - 0.1, z)); });
    // Backofenturm (hoch eingebaut): Korpus, Ofenöffnung, Bedienleiste, Schublade
    S.box(0.6, 2.16, 0.6, F.creme, 6.2, 0, Z1 + 0.3);
    const OFEN = { x: 6.2, y: 1.0, z: Z1 + 0.6, w: 0.5, h: 0.5 };
    S.box(0.6, 0.12, 0.012, F.cremeDunkel, 6.2, 0.98, OFEN.z + 0.006); S.box(0.04, 0.5, 0.012, F.cremeDunkel, 5.93, 1.0, OFEN.z + 0.006); S.box(0.04, 0.5, 0.012, F.cremeDunkel, 6.47, 1.0, OFEN.z + 0.006);
    S.box(0.5, 0.5, 0.01, 0x0d0d10, 6.2, 1.0, OFEN.z - 0.0); // dunkle Öffnung (Tiefe)
    S.box(0.5, 0.5, 0.3, 0x1c1b1d, 6.2, 1.0, Z1 + 0.43);
    front(S, 's', 6.2, OFEN.z, 0.12, 0.54, 0.8, F.creme, F.kobalt);
    S.box(0.54, 0.26, 0.02, F.stahlDunkel, 6.2, 1.56, OFEN.z + 0.01);
    [-0.18, -0.06, 0.06, 0.18].forEach(dx => G.stab(0.022, 0.03, F.stahl, 6.2 + dx, 1.64, OFEN.z + 0.04, 'z', 10));
    S.box(0.54, 0.4, 0.02, F.creme, 6.2, 1.8, OFEN.z + 0.01); S.box(0.5, 0.2, 0.01, F.kobalt, 6.2, 1.9, OFEN.z + 0.025);
    ofenTuer();
    const glut = new THREE.Mesh(new THREE.PlaneGeometry(0.46, 0.46), new THREE.MeshBasicMaterial({ color: new THREE.Color(3.4, 1.4, 0.3) }));
    glut.position.set(6.2, 1.25, Z1 + 0.5 + 0.0); glut.visible = false; glut.userData.einzeln = true; k.szene.add(glut);
    aus.ofenGlut = glut;

    // ===================================================================== Kühlschrank (offen, Tür nach Norden aufgeschwenkt)
    {
        const fx1 = X1, fx2 = X1 + 0.7, fz1 = Z1, fz2 = Z1 + 0.7;
        S.box(0.04, 1.95, 0.7, F.weiss, fx1 + 0.02, 0.0, fz1 + 0.35);                           // Rückwand
        S.box(0.7, 1.95, 0.04, F.weiss, fx1 + 0.35, 0, fz1 + 0.02); S.box(0.7, 1.95, 0.04, F.weiss, fx1 + 0.35, 0, fz2 - 0.02);   // Seiten
        S.box(0.7, 0.08, 0.7, F.weiss, fx1 + 0.35, 1.87, fz1 + 0.35); S.box(0.7, 0.1, 0.7, F.weiss, fx1 + 0.35, 0, fz1 + 0.35);
        S.box(0.02, 1.76, 0.62, 0xf1f6fa, fx1 + 0.06, 0.1, fz1 + 0.35, { ton: 0.03 });                                       // Innenwand hell
        const bretter = [0.5, 0.86, 1.22, 1.56];
        bretter.forEach(y => { G.box(0.62, 0.012, 0.62, 0xc9e0ea, fx1 + 0.37, y, fz1 + 0.35); G.box(0.62, 0.025, 0.008, F.stahl, fx1 + 0.37, y + 0.012, fz2 - 0.07); });
        G.box(0.5, 0.2, 0.55, 0xbfd8e2, fx1 + 0.37, 0.12, fz1 + 0.35);                                                       // Gemüseschublade
        G.box(0.5, 0.03, 0.55, F.stahl, fx1 + 0.37, 0.32, fz1 + 0.35);
        B.licht(fx1 + 0.37, 1.83, fz1 + 0.35, 0.5, 0.02, 0.5);
        // Tür: Scharnier an der Nordkante, ~80° geöffnet; Innenseite mit Fächern
        const tw = new THREE.Group(); tw.position.set(fx2, 0, fz1 + 0.01); tw.rotation.y = 80 * Math.PI / 180; tw.userData.einzeln = true; k.szene.add(tw);
        const D = B.mini(tw);
        D.box(0.04, 1.9, 0.7, F.weiss, 0, 0.02, 0.35 + 0.0, {}); // Türblatt (z nach +z von der Scharnierachse)
        [0.45, 0.85, 1.25].forEach(y => { D.box(0.1, 0.02, 0.62, F.stahl, -0.07, y, 0.35); D.box(0.1, 0.06, 0.012, 0xcfe3ec, -0.07, y + 0.02, 0.66); });
        D.box(0.03, 0.5, 0.04, F.stahl, 0.03, 1.1, 0.62); D.fertig();
        aus.kuehlTuer = tw;
        // Namensschild und Magnete an der Südseite
        S.box(0.2, 0.05, 0.012, F.stahl, fx1 + 0.35, 1.7, fz2 + 0.006);
        [[0.18, 1.45, F.rot], [0.34, 1.32, F.kobalt], [0.5, 1.5, F.gelb], [0.27, 1.12, F.gruen]].forEach(([dx, y, f]) => S.kugel(0.022, f, fx1 + dx, y, fz2 + 0.016, { sz: 0.5 }, 8, 6));
        S.box(0.2, 0.14, 0.004, 0xf6f1e3, fx1 + 0.3, 1.33, fz2 + 0.004); S.box(0.12, 0.09, 0.004, 0xd9c28a, fx1 + 0.5, 1.12, fz2 + 0.004, { rz: 0.1 });
        S.box(0.17, 0.11, 0.004, F.blauHell, fx1 + 0.17, 0.9, fz2 + 0.004, { rz: -0.05 });
    }
    // Gemüsekiste (Kartoffeln, Rüben, Möhren, Zwiebeln) am Boden neben dem Kühlschrank
    S.box(0.66, 0.03, 0.5, F.holz, 2.05, 0, -4.55); [[-0.33, 0], [0.33, 0]].forEach(([dx]) => S.box(0.03, 0.26, 0.5, F.holz, 2.05 + dx, 0, -4.55)); [-0.25, 0.25].forEach(dz => S.box(0.66, 0.26, 0.03, F.holz, 2.05, 0, -4.55 + dz));
    S.box(0.03, 0.26, 0.5, F.holz, 2.05, 0, -4.55);  // Trenner
    S.box(0.66, 0.03, 0.03, F.holz, 2.05, 0.13, -4.55, {});
    // ===================================================================== Kochinsel
    {
        const { x1, x2, z1, z2 } = INSEL, mx = (x1 + x2) / 2, mz = (z1 + z2) / 2, len = x2 - x1;
        S.box(len - 0.1, 0.09, 0.9, F.holzDunkel, mx, 0, mz);
        S.box(len, 0.79, 1.0, F.kobalt, mx, 0.09, mz, { ton: -0.12 });
        const FK = 0x2b58a8;
        for (let i = 0; i < 4; i++) {
            const x = x1 + (i + 0.5) * len / 4;
            front(S, 's', x, z2, 0.62, len / 4 - 0.03, 0.24, FK, F.gold); front(S, 's', x, z2, 0.12, len / 4 - 0.03, 0.47, FK, F.creme);
        }
        for (let i = 0; i < 3; i++) { const x = x1 + (i + 0.5) * len / 3; front(S, 'n', x, z1, 0.12, len / 3 - 0.03, 0.74, FK, F.creme); }
        front(S, 'w', mz, x1, 0.12, 0.92, 0.74, FK, F.creme); front(S, 'e', mz, x2, 0.12, 0.92, 0.74, FK, F.creme);
        k.kiste(len + 0.1, 0.05, 1.1, M.holz, mx, 0.87, mz);
        // Kochfeld (Keramik), vier Kochzonen, Knebel an der Vorderkante
        const hx = HERD.x, hz = HERD.z;
        S.box(0.62, 0.008, 0.54, 0x17181b, hx, TOP, hz);
        [[-0.16, -0.14, 0.085], [0.2, -0.14, 0.1], [-0.16, 0.13, 0.065], [0.2, 0.13, 0.075]].forEach(([dx, dz, r]) => { S.zyl(r, 0.004, 0x3b3c42, hx + dx, TOP + 0.008, hz + dz, 24); S.zyl(r - 0.012, 0.004, 0x222327, hx + dx, TOP + 0.011, hz + dz, 24); });
        [-0.2, -0.07, 0.07, 0.2].forEach(dx => G.zyl(0.016, 0.022, F.stahl, hx + dx, TOP + 0.008, hz + 0.23, 10));
        // Dunstabzugshaube: Haube, Kamin, blaues Band; Hängelampen
        S.zyl(0.62, 0.22, F.creme, hx, 1.84, hz, 4, 0.2, { ry: Math.PI / 4 }); S.zyl(0.64, 0.035, F.kobalt, hx, 1.84, hz, 4, 0.64, { ry: Math.PI / 4 });
        S.box(0.3, 0.7, 0.3, F.creme, hx, 2.0, hz); G.box(0.84, 0.01, 0.84, F.stahl, hx, 1.835, hz);
        B.licht(hx, 1.82, hz, 0.4, 0.012, 0.4);
        [3.45, 5.15].forEach(x => {
            S.zyl(0.006, 0.78, F.schwarz, x, 1.98, hz, 6); S.zyl(0.2, 0.17, F.kobalt, x, 1.8, hz, 16, 0.045); S.zyl(0.2, 0.022, F.weiss, x, 1.8, hz, 16);
            B.licht(x, 1.74, hz, 0.12, 0.12, 0.12, 'kugel');
        });
        // Läufer vor der Insel (dort steht Vera)
        const lg = new THREE.PlaneGeometry(0.72, 2.3); lg.rotateX(-Math.PI / 2); lg.rotateY(Math.PI / 2);
        flach(lg, M.laeufer, 4.3, 0.006, -3.58).receiveShadow = true;
    }
    // Pfeil-/Sonnenfleck-freie Dekoration: Kräuterbündel unter der Decke, Zöpfe
    S.stab(0.012, 0.9, F.holzDunkel, 3.4, 2.12, -4.6, 'x', 6);
    [3.1, 3.4, 3.7].forEach((x, i) => { S.zyl(0.003, 0.22, F.gruen, x, 1.9, -4.6, 4); S.kugel(0.04, [F.gruen, 0xb38a3a, F.rot][i], x, 1.84, -4.6, { sy: 1.6 }, 8, 6); });

    // ===================================================================== Esstisch mit vier Stühlen
    {
        const t = TISCH, x1 = t.x - t.w / 2, z1 = t.z - t.d / 2;
        k.kiste(t.w, 0.045, t.d, M.holz, t.x, t.h - 0.045, t.z);
        k.kiste(t.w + 0.06, 0.006, t.d + 0.06, M.karo, t.x, t.h + 0.0, t.z);
        [[1, 0], [-1, 0]].forEach(([s]) => k.kiste(0.006, 0.16, t.d + 0.06, M.karo, t.x + s * (t.w / 2 + 0.03), t.h - 0.16, t.z));
        [[0, 1], [0, -1]].forEach(([, s]) => k.kiste(t.w + 0.06, 0.16, 0.006, M.karo, t.x, t.h - 0.16, t.z + s * (t.d / 2 + 0.03)));
        [[x1 + 0.1, z1 + 0.1], [x1 + t.w - 0.1, z1 + 0.1], [x1 + 0.1, z1 + t.d - 0.1], [x1 + t.w - 0.1, z1 + t.d - 0.1]].forEach(([x, z]) => { S.zyl(0.034, 0.72, F.holz, x, 0, z, 10, 0.026); S.kugel(0.04, F.holz, x, 0.52, z, { sy: 0.8 }, 8, 6); });
        S.box(t.w - 0.2, 0.04, 0.03, F.holzDunkel, t.x, 0.2, t.z);
        const stuhl = (x, z, ry) => {
            const o = { ry };
            const P = (dx, dz) => [x + dx * Math.cos(ry) + dz * Math.sin(ry), z - dx * Math.sin(ry) + dz * Math.cos(ry)];
            let p = P(0, 0);
            S.box(0.4, 0.04, 0.4, F.holzHell, p[0], 0.44, p[1], o); S.zyl(0.2, 0.03, F.rot, p[0], 0.48, p[1], 16);
            [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => { p = P(a * 0.17, b * 0.17); S.zyl(0.016, 0.44, F.holz, p[0], 0, p[1], 6); });
            [-1, 1].forEach(a => { p = P(a * 0.17, -0.17); S.zyl(0.016, 0.46, F.holz, p[0], 0.46, p[1], 6); });
            p = P(0, -0.185); S.box(0.4, 0.05, 0.03, F.holz, p[0], 0.86, p[1], o);
            [-0.1, 0, 0.1].forEach(a => { p = P(a, -0.185); S.box(0.03, 0.26, 0.016, F.holz, p[0], 0.58, p[1], o); });
        };
        stuhl(t.x - 0.88, t.z, Math.PI / 2); stuhl(t.x + 0.78, t.z, -Math.PI / 2); stuhl(t.x - 0.2, t.z - 0.7, 0); stuhl(t.x - 0.2, t.z + 0.77, Math.PI);
    }
    // Mülleimer (Tretimer) und Korb am Boden bei der Westtür
    S.zyl(0.15, 0.4, F.stahl, 2.0, 0, -1.85, 14); G.zyl(0.155, 0.03, F.stahlDunkel, 2.0, 0.4, -1.85, 14); S.box(0.1, 0.02, 0.07, F.stahlDunkel, 2.0, 0.02, -1.62);
    S.zyl(0.2, 0.26, 0xb8884a, 2.1, 0, -0.85, 14, 0.24); S.zyl(0.25, 0.02, 0x8a6030, 2.1, 0.26, -0.85, 14); S.box(0.3, 0.01, 0.24, F.weiss, 2.1, 0.27, -0.85, { ry: 0.3 }); S.box(0.18, 0.12, 0.02, F.rot, 2.1, 0.28, -0.78, { ry: 0.2 });
    return aus;
}
