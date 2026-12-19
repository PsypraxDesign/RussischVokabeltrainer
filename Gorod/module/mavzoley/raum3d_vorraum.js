// Mausoleum in 3D – Vestibül (Granit, Bronzetür, Wappen, Wache) und Trauerhalle (Labradorit, rote Fahnenbänder,
// Stufenpyramide als Decke, Glassarkophag auf schwarzem Sockel, Absperrseil).
// Alles meldet seine Klickflächen selbst: Wörter der Stufen als hotspot('hs-…'), Drumherum als zone('<id>').

import { V, H, TUER, DURCH1, DURCH2, SARK, SEIL } from './raum3d_masse.js';

export function vorraum(k, b, T, M, mensch) {
    const { THREE, quader } = k;
    const { nm, kst, zyl, flaeche, waagrecht, zone, wort, wand, schild, verbinde, lage } = b;
    const leute = [];
    const kugel = (r, mat, x, y, z, sx = 1, sy = 1, sz = 1, seg = 12) => { const g = new THREE.SphereGeometry(r, seg, Math.max(6, seg - 4)); g.scale(sx, sy, sz); return nm(g, mat, x, y, z); };

    // =====================================================================================================  VESTIBÜL
    const tb = 1.6;                                                  // Granitkachel (m)
    k.szene.userData.vestibuel = V;
    // Boden (ein Bild für den ganzen Raum) und Decke
    waagrecht(M.vboden, V.x1, V.z1, V.x2, V.z2, 0, 11, 6.3, false, 0.5, 1.0);
    waagrecht(M.labra, V.x1, V.z1, V.x2, V.z2, V.h, 2.2, 2.2, true);
    zone('potolok', V.x1, V.h, V.z1, V.x2, V.h + 0.3, V.z2);

    // Wände: Südwand mit Tür, Nordwand mit Durchgang, Seitenwände
    wand(M.granit, tb, tb, V.x1, 0, TUER.x1, 0, 0, V.h, 0, -1);
    wand(M.granit, tb, tb, TUER.x2, 0, V.x2, 0, 0, V.h, 0, -1);
    wand(M.granit, tb, tb, TUER.x1, 0, TUER.x2, 0, TUER.h, V.h, 0, -1);
    wand(M.granit, tb, tb, V.x1, V.z1, DURCH1.x1, V.z1, 0, V.h, 0, 1);
    wand(M.granit, tb, tb, DURCH1.x2, V.z1, V.x2, V.z1, 0, V.h, 0, 1);
    wand(M.granit, tb, tb, DURCH1.x1, V.z1, DURCH1.x2, V.z1, DURCH1.h, V.h, 0, 1);
    wand(M.granit, tb, tb, V.x1, V.z1, V.x1, V.z2, 0, V.h, 1, 0);
    wand(M.granit, tb, tb, V.x2, V.z1, V.x2, V.z2, 0, V.h, -1, 0);
    // Leibungen (Tiefe der Wand) der beiden Öffnungen
    [[TUER.x1, 1, TUER.h, 0, 0.4, M.granit], [TUER.x2, -1, TUER.h, 0, 0.4, M.granit]].forEach(([x, nx, h, z1, z2, m]) => flaeche(m, z2 - z1, h, x, h / 2, (z1 + z2) / 2, nx > 0 ? Math.PI / 2 : -Math.PI / 2, tb, tb));
    [[DURCH1.x1, 1], [DURCH1.x2, -1]].forEach(([x, nx]) => flaeche(M.marmor, 0.4, DURCH1.h, x, DURCH1.h / 2, V.z1 - 0.2, nx > 0 ? Math.PI / 2 : -Math.PI / 2, 1.6, 1.6));
    waagrecht(M.marmor, DURCH1.x1, V.z1 - 0.4, DURCH1.x2, V.z1, DURCH1.h, 1.6, 1.6, true);

    // Sockel, Pilaster und Gesims aus schwarzem Labradorit; dünne goldene Linie am Gesims
    const sockelH = 0.55;
    [[V.x1 + 0.05, -3.15, 0.1, 6.3], [V.x2 - 0.05, -3.15, 0.1, 6.3]].forEach(([x, z, d, l]) => kst(d, sockelH, l, M.labra, x, 0, z));
    [[-3.45, 4.1], [3.45, 4.1]].forEach(([x, l]) => { kst(l, sockelH, 0.1, M.labra, x, 0, -0.05); kst(l, sockelH, 0.1, M.labra, x, 0, V.z1 + 0.05); });
    [-1.25, -3.15, -5.05].forEach(z => [V.x1 + 0.1, V.x2 - 0.1].forEach(x => kst(0.2, V.h - 0.8, 0.5, M.labra, x, sockelH, z)));
    kst(11, 0.5, 0.2, M.labra, 0, V.h - 0.5, -0.1); kst(11, 0.5, 0.2, M.labra, 0, V.h - 0.5, V.z1 + 0.1);
    kst(0.2, 0.5, 6.3, M.labra, V.x1 + 0.1, V.h - 0.5, -3.15); kst(0.2, 0.5, 6.3, M.labra, V.x2 - 0.1, V.h - 0.5, -3.15);
    kst(11, 0.04, 0.22, M.messing, 0, V.h - 0.52, -0.11); kst(11, 0.04, 0.22, M.messing, 0, V.h - 0.52, V.z1 + 0.11);
    kst(0.22, 0.04, 6.3, M.messing, V.x1 + 0.11, V.h - 0.52, -3.15); kst(0.22, 0.04, 6.3, M.messing, V.x2 - 0.11, V.h - 0.52, -3.15);

    // Portal zur Trauerhalle: weißer Marmorrahmen
    kst(0.36, DURCH1.h + 0.36, 0.14, M.marmor, DURCH1.x1 - 0.18, 0, V.z1 + 0.07);
    kst(0.36, DURCH1.h + 0.36, 0.14, M.marmor, DURCH1.x2 + 0.18, 0, V.z1 + 0.07);
    kst(DURCH1.x2 - DURCH1.x1 + 0.72, 0.36, 0.14, M.marmor, 0, DURCH1.h, V.z1 + 0.07);
    zone('mramor', DURCH1.x1 - 0.36, 0, V.z1, DURCH1.x1, DURCH1.h + 0.36, V.z1 + 0.14);
    zone('mramor', DURCH1.x2, 0, V.z1, DURCH1.x2 + 0.36, DURCH1.h + 0.36, V.z1 + 0.14);
    zone('mramor', DURCH1.x1, DURCH1.h, V.z1, DURCH1.x2, DURCH1.h + 0.36, V.z1 + 0.14);
    zone('arka', DURCH1.x1, 0, V.z1 - 0.4, DURCH1.x2, DURCH1.h, V.z1, { durch: 40 });

    // Wappen als Relief über dem Durchgang, Messingschild «ТРАУРНЫЙ ЗАЛ» darunter
    const wappen = nm(new THREE.CircleGeometry(1.0, 56), M.wappen, 0, 5.5, V.z1 + 0.04);
    wappen.castShadow = false;
    nm(new THREE.TorusGeometry(1.03, 0.055, 8, 56), M.messing, 0, 5.5, V.z1 + 0.05);
    wort('hs-gerb', quader(-1.1, 4.4, V.z1, 1.1, 6.6, V.z1 + 0.14), [0, -2.8]);
    schild(T.schild('ТРАУРНЫЙ ЗАЛ', 3.2, 0.5, { px: 66 }), 3.2, 0.5, 0, 4.42, V.z1 + 0.016, 0);
    wort('hs-zal', quader(-1.6, 4.17, V.z1, 1.6, 4.67, V.z1 + 0.1), [0, -2.4]);

    // Granitwand: die beiden Wandstücke neben der Tür sind das Wort «гранит»
    wort('hs-granit', quader(V.x1, 0.9, -0.14, TUER.x1 - 0.1, 6.4, 0), [-2.6, -2.8]);
    wort('hs-granit', quader(TUER.x2 + 0.1, 0.9, -0.14, V.x2, 6.4, 0), [2.6, -2.8]);

    // Haustür (innen gesehen): zwei Bronzeflügel, weit geöffnet; Marmorschwelle; dahinter der Rote Platz im Tageslicht
    const tuerSeite = new THREE.MeshStandardMaterial({ map: M.tuerBild, roughness: 0.38, metalness: 0.75 });
    [[-1, TUER.x1], [1, TUER.x2]].forEach(([s, x]) => {
        const xm = x - s * 0.0 + (s < 0 ? 0.07 : -0.07), zm = -0.12 - 0.7;
        const g = new THREE.BoxGeometry(0.14, TUER.h - 0.05, 1.4);
        const f = nm(g, [tuerSeite, tuerSeite, M.bronze, M.bronze, M.bronze, M.bronze], xm, (TUER.h - 0.05) / 2, zm);
        wort('hs-dver', quader(xm - 0.07, 0, zm - 0.7, xm + 0.07, TUER.h - 0.05, zm + 0.7), [0, -2.6]);
        k.hindernis(xm - 0.12, zm - 0.7, xm + 0.12, zm + 0.7);
        const gx = xm + (s < 0 ? 0.1 : -0.1);
        kst(0.04, 0.45, 0.04, M.messing, gx, 0.85, zm - 0.58);
        zone('ruchka', gx - 0.1, 0.75, zm - 0.68, gx + 0.1, 1.4, zm - 0.48);
    });
    kst(2.8, 0.07, 0.8, M.marmor, 0, 0, 0.0);
    zone('porog', TUER.x1, 0, -0.4, TUER.x2, 0.07, 0.4);
    const draussen = nm(new THREE.PlaneGeometry(3.4, 4.25), M.platz, 0, 2.125, 0.62); draussen.rotation.y = Math.PI;
    zone('ploshchad', TUER.x1 - 0.1, 0, 0.4, TUER.x2 + 0.1, 4.3, 0.7);
    schild(T.schild('ВЫХОД', 1.8, 0.5, { px: 70 }), 1.8, 0.5, 0, 4.4, -0.016, Math.PI);
    wort('hs-vykhod', quader(-0.9, 4.15, -0.12, 0.9, 4.65, 0), [0, -3.2]);

    // Kronleuchter: Messingring an Ketten, zwölf Birnen
    const ring = nm(new THREE.TorusGeometry(1.15, 0.06, 8, 40), M.messing, 0, 4.9, -3.15); ring.rotation.x = Math.PI / 2;
    const ring2 = nm(new THREE.TorusGeometry(0.62, 0.04, 8, 32), M.messing, 0, 5.1, -3.15); ring2.rotation.x = Math.PI / 2;
    [0, 2.1, 4.2].forEach(a => kst(0.03, V.h - 4.95, 0.03, M.messing, Math.cos(a) * 1.15, 4.95, -3.15 + Math.sin(a) * 1.15));
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; kugel(0.1, M.licht, Math.cos(a) * 1.15, 4.84, -3.15 + Math.sin(a) * 1.15, 1, 1.3, 1, 10); }
    for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; kugel(0.08, M.licht, Math.cos(a) * 0.62, 5.04, -3.15 + Math.sin(a) * 0.62, 1, 1.3, 1, 10); }
    zone('lyustra', -1.3, 4.7, -4.45, 1.3, 5.3, -1.85);
    // Wandleuchten
    [-1, 1].forEach(s => [-2.15, -4.15].forEach(z => {
        const x = s * (V.x2 - 0.2);
        kst(0.1, 0.5, 0.1, M.messing, x, 3.1, z);
        zyl(0.2, 0.34, M.licht, x - s * 0.1, 3.4, z, 14, 0.09);
        zone('svetilnik', Math.min(x - s * 0.34, x + s * 0.1), 3.0, z - 0.25, Math.max(x - s * 0.34, x + s * 0.1), 3.9, z + 0.25);
    }));

    // Wache: zwei Soldaten der Ehrenwache im langen Mantel, links und rechts vom Durchgang, blicken nach Süden
    function wache(x, z, ry) {
        const m = mensch({ x, z, ry, oben: 0x59634f, aermel: 0x59634f, hose: 0x2a2d28, haar: 0x3a2b1f, hautFarbe: '#dcae8a', haut: 0xdcae8a, brauen: '#3a2b1f',
            arme: 'vor', kappe: { farbe: 0x59634f, band: 0xa8191d }, schulter: 0xc9a54a, kragen: 0xa8191d });
        // Langer Mantel: weit ausgestellter Rock bis kurz über die Stiefel
        const rock = new THREE.LatheGeometry([[0.2, 1.0], [0.215, 0.85], [0.245, 0.55], [0.275, 0.3], [0.285, 0.14]].map(([r, y]) => new THREE.Vector2(r, y)), 18);
        rock.scale(1, 1, 0.78);
        const mr = new THREE.Mesh(rock, M.mantel); mr.userData.einzeln = true; m.g.add(mr);
        const gurt = new THREE.Mesh(new THREE.CylinderGeometry(0.19, 0.19, 0.06, 16), M.leder); gurt.position.set(0, 1.02, 0); gurt.scale.set(1, 1, 0.78); gurt.userData.einzeln = true; m.g.add(gurt);
        // Gewehr mit aufgepflanztem Bajonett, senkrecht in der rechten Hand
        const rx = -0.17, rz = 0.34;
        const schaft = new THREE.Mesh(new THREE.CylinderGeometry(0.016, 0.022, 1.15, 8), M.holz); schaft.position.set(rx, 0.78, rz); schaft.userData.einzeln = true; m.g.add(schaft);
        const lauf = new THREE.Mesh(new THREE.CylinderGeometry(0.01, 0.012, 0.52, 8), M.stahl); lauf.position.set(rx, 1.6, rz); lauf.userData.einzeln = true; m.g.add(lauf);
        const stich = new THREE.Mesh(new THREE.ConeGeometry(0.015, 0.34, 6), M.stahl); stich.position.set(rx, 2.03, rz); stich.userData.einzeln = true; m.g.add(stich);
        // lokal (rx, rz) in Weltkoordinaten
        const c = Math.cos(ry), s = Math.sin(ry), wx = x + rx * c + rz * s, wz = z - rx * s + rz * c;
        leute.push(m);
        wort('hs-chasovoy', quader(x - 0.27, 0, z - 0.24, x + 0.27, 1.9, z + 0.24), [x, z + 3.2]);
        zone('vintovka', wx - 0.07, 0.2, wz - 0.07, wx + 0.07, 2.2, wz + 0.07);
        k.hindernis(x - 0.35, z - 0.3, x + 0.35, z + 0.3);
        return m;
    }
    wache(-2.7, -5.6, 0); wache(2.7, -5.6, 0);

    // =====================================================================================================  TRAUERHALLE
    const hb = 2.0;
    waagrecht(M.hallenboden, H.x1, H.z1, H.x2, H.z2, 0, 2, 2);
    // Wände
    wand(M.labra, hb, hb, H.x1, H.z1, H.x1, H.z2, 0, H.h, 1, 0);
    wand(M.labra, hb, hb, H.x2, H.z1, H.x2, H.z2, 0, H.h, -1, 0);
    wand(M.labra, hb, hb, H.x1, H.z2, DURCH1.x1, H.z2, 0, H.h, 0, -1);
    wand(M.labra, hb, hb, DURCH1.x2, H.z2, H.x2, H.z2, 0, H.h, 0, -1);
    wand(M.labra, hb, hb, DURCH1.x1, H.z2, DURCH1.x2, H.z2, DURCH1.h, H.h, 0, -1);
    wand(M.labra, hb, hb, H.x1, H.z1, DURCH2.x1, H.z1, 0, H.h, 0, 1);
    wand(M.labra, hb, hb, DURCH2.x2, H.z1, H.x2, H.z1, 0, H.h, 0, 1);
    wand(M.labra, hb, hb, DURCH2.x1, H.z1, DURCH2.x2, H.z1, DURCH2.h, H.h, 0, 1);
    [[DURCH1.x1, 1], [DURCH1.x2, -1]].forEach(([x, nx]) => flaeche(M.labra, 0.4, DURCH1.h, x, DURCH1.h / 2, H.z2 + 0.2, nx > 0 ? Math.PI / 2 : -Math.PI / 2, hb, hb));
    [[DURCH2.x1, 1], [DURCH2.x2, -1]].forEach(([x, nx]) => flaeche(M.labra, 0.4, DURCH2.h, x, DURCH2.h / 2, H.z1 - 0.2, nx > 0 ? Math.PI / 2 : -Math.PI / 2, hb, hb));
    waagrecht(M.labra, DURCH1.x1, H.z2, DURCH1.x2, H.z2 + 0.4, DURCH1.h, 2, 2, true);
    waagrecht(M.labra, DURCH2.x1, H.z1 - 0.4, DURCH2.x2, H.z1, DURCH2.h, 2, 2, true);
    // Sockelleiste aus rotem Porphyr rundum
    const leiste = (x1, z1, x2, z2) => kst(Math.max(Math.abs(x2 - x1), 0.08), 0.2, Math.max(Math.abs(z2 - z1), 0.08), M.rot, (x1 + x2) / 2, 0, (z1 + z2) / 2);
    leiste(H.x1, H.z1, H.x1 + 0.08, H.z2); leiste(H.x2 - 0.08, H.z1, H.x2, H.z2);
    leiste(H.x1, H.z2 - 0.08, DURCH1.x1, H.z2); leiste(DURCH1.x2, H.z2 - 0.08, H.x2, H.z2);
    leiste(H.x1, H.z1, DURCH2.x1, H.z1 + 0.08); leiste(DURCH2.x2, H.z1, H.x2, H.z1 + 0.08);

    // Rote Fahnenbänder (gezackte Smalta-Bänder, wie gesenkte Trauerfahnen) auf allen vier Wänden
    function band(laenge, mx, my, mz, ry, hoehe = 1.15, zahn = 0.5, tiefe = 0.2) {
        const s = new THREE.Shape(), n = Math.round(laenge / zahn), dz = laenge / n, hh = hoehe / 2;
        s.moveTo(-laenge / 2, hh);
        for (let i = 0; i < n; i++) { s.lineTo(-laenge / 2 + i * dz + dz / 2, hh - tiefe); s.lineTo(-laenge / 2 + (i + 1) * dz, hh); }
        s.lineTo(laenge / 2 - 0.35, 0); s.lineTo(laenge / 2, -hh);
        for (let i = n; i > 0; i--) { s.lineTo(-laenge / 2 + i * dz - dz / 2, -hh + tiefe); s.lineTo(-laenge / 2 + (i - 1) * dz, -hh); }
        s.lineTo(-laenge / 2 + 0.35, 0); s.lineTo(-laenge / 2, hh);
        const g = new THREE.ShapeGeometry(s);
        const n2 = nm(g, M.smalta, mx, my, mz); n2.rotation.y = ry;
        // dünne Goldeinfassung
        const rand = nm(new THREE.PlaneGeometry(laenge + 0.12, 0.05), M.messing, mx, my - hh - 0.08, mz);
        rand.rotation.y = ry;
        return n2;
    }
    const BH = 2.75;
    band(8.6, H.x1 + 0.02, BH, (H.z1 + H.z2) / 2, Math.PI / 2);
    band(8.6, H.x2 - 0.02, BH, (H.z1 + H.z2) / 2, -Math.PI / 2);
    band(2.7, -3.85, BH, H.z2 - 0.02, Math.PI); band(2.7, 3.85, BH, H.z2 - 0.02, Math.PI);
    band(2.7, -3.85, BH, H.z1 + 0.02, 0); band(2.7, 3.85, BH, H.z1 + 0.02, 0);
    wort('hs-znamya', quader(H.x1, BH - 0.62, H.z1 + 1.2, H.x1 + 0.14, BH + 0.62, H.z2 - 1.2), [-2.8, -11.8]);
    wort('hs-znamya', quader(H.x2 - 0.14, BH - 0.62, H.z1 + 1.2, H.x2, BH + 0.62, H.z2 - 1.2), [2.8, -11.8]);
    [-3.85, 3.85].forEach(x => {
        wort('hs-znamya', quader(x - 1.35, BH - 0.62, H.z2 - 0.14, x + 1.35, BH + 0.62, H.z2), [x * 0.4, -9.0]);
        wort('hs-znamya', quader(x - 1.35, BH - 0.62, H.z1, x + 1.35, BH + 0.62, H.z1 + 0.14), [x * 0.4, -14.6]);
    });

    // Decke: Stufenpyramide (drei Ringe, Steigungen nach innen, warm leuchtende Deckenvouten, Deckenspiegel mit rotem Stern)
    const D = [0, 1.0, 2.0, 3.0], Y = [5.0, 5.85, 6.7, 7.45];
    for (let i = 0; i < 3; i++) {
        const x1 = H.x1 + D[i], x2 = H.x2 - D[i], z1 = H.z1 + D[i], z2 = H.z2 - D[i];
        const xi1 = H.x1 + D[i + 1], xi2 = H.x2 - D[i + 1], zi1 = H.z1 + D[i + 1], zi2 = H.z2 - D[i + 1], y = Y[i];
        [[x1, z1, x2, zi1], [x1, zi2, x2, z2], [x1, zi1, xi1, zi2], [xi2, zi1, x2, zi2]].forEach(([a, b1, c1, d1]) => {
            waagrecht(M.labra, a, b1, c1, d1, y, 2, 2, true);
            zone('potolok', a, y, b1, c1, y + 0.25, d1);
        });
        // Steigung zur nächsten Stufe: nach innen gerichtete Flächen
        const h2 = Y[i + 1] - y;
        flaeche(M.labra, xi2 - xi1, h2, (xi1 + xi2) / 2, y + h2 / 2, zi1, 0, 2, 2);
        flaeche(M.labra, xi2 - xi1, h2, (xi1 + xi2) / 2, y + h2 / 2, zi2, Math.PI, 2, 2);
        flaeche(M.labra, zi2 - zi1, h2, xi1, y + h2 / 2, (zi1 + zi2) / 2, Math.PI / 2, 2, 2);
        flaeche(M.labra, zi2 - zi1, h2, xi2, y + h2 / 2, (zi1 + zi2) / 2, -Math.PI / 2, 2, 2);
        zone('potolok', xi1, y, zi1 - 0.2, xi2, y + h2, zi1); zone('potolok', xi1, y, zi2, xi2, y + h2, zi2 + 0.2);
        zone('potolok', xi1 - 0.2, y, zi1, xi1, y + h2, zi2); zone('potolok', xi2, y, zi1, xi2 + 0.2, y + h2, zi2);
        // Lichtband unter der Kante
        kst(xi2 - xi1 + 0.3, 0.03, 0.14, M.licht, (xi1 + xi2) / 2, y - 0.03, zi1 - 0.1);
        kst(xi2 - xi1 + 0.3, 0.03, 0.14, M.licht, (xi1 + xi2) / 2, y - 0.03, zi2 + 0.1);
        kst(0.14, 0.03, zi2 - zi1, M.licht, xi1 - 0.1, y - 0.03, (zi1 + zi2) / 2);
        kst(0.14, 0.03, zi2 - zi1, M.licht, xi2 + 0.1, y - 0.03, (zi1 + zi2) / 2);
        zone('svetilnik', xi1 - 0.2, y - 0.12, zi1 - 0.2, xi2 + 0.2, y, zi1);
        zone('svetilnik', xi1 - 0.2, y - 0.12, zi2, xi2 + 0.2, y, zi2 + 0.2);
        zone('svetilnik', xi1 - 0.2, y - 0.12, zi1, xi1, y, zi2);
        zone('svetilnik', xi2, y - 0.12, zi1, xi2 + 0.2, y, zi2);
    }
    {
        const sx1 = H.x1 + D[3], sx2 = H.x2 - D[3], sz1 = H.z1 + D[3], sz2 = H.z2 - D[3];
        waagrecht(M.stern, sx1, sz1, sx2, sz2, Y[3], sx2 - sx1, -(sz2 - sz1), true, 0.5, 1 + sz1 / (sz2 - sz1));
        wort('hs-zvezda', quader(sx1, Y[3] - 0.15, sz1, sx2, Y[3] + 0.1, sz2), [0, -8.0]);
    }

    // ---- Sarkophag: Stufe, schwarzer Sockel mit rotem Porphyrband, Glassarg, liegende Gestalt, Namensschild
    const sx = SARK.x, sz = SARK.z;
    kst(3.7, 0.2, 2.6, M.labra, sx, 0, sz);
    kst(2.9, 0.78, 1.9, M.schwarz, sx, 0.2, sz);
    kst(2.96, 0.12, 1.96, M.smalta, sx, 0.3, sz);
    kst(3.0, 0.07, 2.0, M.schwarz, sx, 0.98, sz);
    kst(0.8, 0.2, 0.012, M.messing, sx, 0.52, sz + 0.956);
    schild(T.schild('В. И. ЛЕНИН', 0.78, 0.18, { px: 60, grund: '#2a2118', schrift: '#e9c778' }), 0.78, 0.18, sx, 0.62, sz + 0.96, 0, false);
    zone('nadpis', sx - 0.42, 0.5, sz + 0.94, sx + 0.42, 0.75, sz + 1.0);
    zone('postament', sx - 1.85, 0, sz - 1.3, sx + 1.85, 0.2, sz + 1.3);
    zone('postament', sx - 1.5, 0.2, sz - 1.0, sx + 1.5, 1.05, sz + 1.0);
    wort('hs-sarkofag', quader(sx - 1.5, 0.2, sz - 1.0, sx + 1.5, 1.05, sz + 1.0), [sx, sz + 3.2]);
    k.hindernis(sx - 1.95, sz - 1.4, sx + 1.95, sz + 1.4);
    // Glassarg (leicht schräge Wände) mit Messingkanten
    const gg = new THREE.BoxGeometry(2.4, 0.64, 1.2), gp = gg.attributes.position;
    for (let i = 0; i < gp.count; i++) if (gp.getY(i) > 0) { gp.setX(i, gp.getX(i) * 0.82); gp.setZ(i, gp.getZ(i) * 0.7); }
    gg.computeVertexNormals();
    const glas = nm(gg, M.glas, sx, 1.05 + 0.32, sz, k.szene); glas.userData.einzeln = true; glas.renderOrder = 2;
    [-1, 1].forEach(sa => [-1, 1].forEach(sb => kst(0.04, 0.64, 0.04, M.messing, sx + sa * 1.2 - sa * 0.03, 1.05, sz + sb * 0.6 - sb * 0.03)));
    kst(2.46, 0.04, 0.04, M.messing, sx, 1.05, sz - 0.6); kst(2.46, 0.04, 0.04, M.messing, sx, 1.05, sz + 0.6);
    kst(0.04, 0.04, 1.26, M.messing, sx - 1.2, 1.05, sz); kst(0.04, 0.04, 1.26, M.messing, sx + 1.2, 1.05, sz);
    zone('steklo', sx - 1.25, 1.05, sz - 0.65, sx + 1.25, 1.7, sz + 0.65, { durch: 1.3 });
    wort('hs-sarkofag', quader(sx - 1.0, 1.05, sz - 0.45, sx + 1.0, 1.55, sz + 0.45), [sx, sz + 3.2]);
    // die Gestalt: schlicht und würdevoll – dunkler Anzug, Decke bis zur Brust, Kopf auf einem Kissen
    kst(2.0, 0.05, 0.84, M.samtrot, sx, 1.05, sz);
    kst(0.36, 0.11, 0.44, M.kissen, sx - 0.82, 1.1, sz);
    kugel(0.105, M.haut, sx - 0.82, 1.28, sz, 1.1, 0.95, 0.88, 16);
    kugel(0.055, M.bart, sx - 0.9, 1.22, sz + 0.0, 1.0, 1.2, 0.9, 10);
    kugel(0.1, M.haar, sx - 0.77, 1.31, sz, 1.1, 0.7, 0.92, 12);
    kst(0.64, 0.17, 0.46, M.anzug, sx - 0.4, 1.1, sz);
    kst(0.5, 0.05, 0.4, M.weissHemd, sx - 0.5, 1.275, sz);
    [-1, 1].forEach(q => { kst(0.62, 0.1, 0.1, M.anzug, sx - 0.18, 1.1, sz + q * 0.29); kugel(0.052, M.haut, sx + 0.16, 1.17, sz + q * 0.29, 1, 0.8, 1, 8); });
    kst(1.0, 0.15, 0.5, M.decke, sx + 0.42, 1.1, sz);
    kst(0.22, 0.1, 0.42, M.anzug, sx + 1.02, 1.1, sz);

    // Seil mit Messingpfosten
    const P = [[SEIL.x1, SEIL.z2], [0, SEIL.z2], [SEIL.x2, SEIL.z2], [SEIL.x2, sz], [SEIL.x2, SEIL.z1], [0, SEIL.z1], [SEIL.x1, SEIL.z1], [SEIL.x1, sz]];
    P.forEach(([x, z]) => {
        zyl(0.17, 0.04, M.schwarz, x, 0, z, 16); zyl(0.035, 0.9, M.messing, x, 0.04, z, 10); kugel(0.06, M.messing, x, 0.97, z, 1, 1, 1, 10);
        zone('stoyka', x - 0.15, 0, z - 0.15, x + 0.15, 1.05, z + 0.15);
    });
    const seilTeile = [];
    P.forEach(([x1, z1], i) => {
        const [x2, z2] = P[(i + 1) % P.length];
        const kurve = new THREE.QuadraticBezierCurve3(new THREE.Vector3(x1, 0.88, z1), new THREE.Vector3((x1 + x2) / 2, 0.66, (z1 + z2) / 2), new THREE.Vector3(x2, 0.88, z2));
        seilTeile.push([new THREE.TubeGeometry(kurve, 10, 0.022, 6, false), null]);
        zone('verevka', Math.min(x1, x2) - 0.04, 0.68, Math.min(z1, z2) - 0.04, Math.max(x1, x2) + 0.04, 0.9, Math.max(z1, z2) + 0.04);
    });
    nm(b.verbinde(seilTeile), M.seil);
    k.hindernis(SEIL.x1 - 0.2, SEIL.z1 - 0.2, SEIL.x2 + 0.2, SEIL.z2 + 0.2);

    // Kranz an den Sockel gelehnt, Blumen in den Ecken der Stufe
    {
        const kg = new THREE.Group(); kg.position.set(sx + 0.9, 0.47, sz + 1.14); kg.rotation.x = -0.22; k.fest.add(kg);
        nm(new THREE.TorusGeometry(0.34, 0.07, 8, 28), M.tannen, 0, 0, 0, kg);
        for (let i = 0; i < 10; i++) { const a = i / 10 * 6.28; const bl = new THREE.Mesh(new THREE.SphereGeometry(0.045, 6, 5), M.rotBlume); bl.position.set(Math.cos(a) * 0.34, Math.sin(a) * 0.34, 0.05); kg.add(bl); }
        const band = new THREE.Mesh(new THREE.PlaneGeometry(0.16, 0.5), M.rotBlume); band.position.set(0, -0.5, 0.06); band.rotation.z = 0.1; kg.add(band);
        zone('venok', sx + 0.9 - 0.42, 0, sz + 1.0, sx + 0.9 + 0.42, 0.9, sz + 1.3);
        [[-1.55, -1.3], [1.55, -1.3], [-1.55, 1.3], [1.55, 1.3]].forEach(([dx, dz]) => {
            const x = sx + dx * 1.09, z = sz + dz * 1.0;
            zyl(0.16, 0.34, M.schwarz, x, 0, z, 12, 0.13);
            for (let i = 0; i < 12; i++) { const a = i * 2.4, r = 0.03 + (i % 4) * 0.025; kugel(0.055, M.rotBlume, x + Math.cos(a) * r, 0.42 + (i % 3) * 0.05, z + Math.sin(a) * r, 1, 1, 1, 6); }
            zone('tsvety', x - 0.2, 0, z - 0.2, x + 0.2, 0.62, z + 0.2);
        });
    }

    // Wachen in der Halle: an den Stirnseiten des Sarkophags, blicken zu ihm hin
    wache(sx - 3.55, sz, Math.PI / 2); wache(sx + 3.55, sz, -Math.PI / 2);

    // Wege
    [[0, -1.2], [0, -3.1], [0, -5.0], [-3.6, -3.1], [3.6, -3.1], [-3.8, -1.3], [3.8, -1.3], [0, -6.5], [0, -8.0], [-3.9, -8.0], [3.9, -8.0], [-4.5, -11.8], [4.5, -11.8],
        [-3.9, -15.3], [3.9, -15.3], [0, -15.3], [0, -17.0]].forEach(([x, z]) => k.wegpunkt(x, z));

    return { leute };
}
