// Mausoleum in 3D – der Kinosaal (fiktive Zutat der App): Art déco der 1930er, dunkelrot und Messing.
// Leinwand 8 × 4,5 m hinter einem roten Samtvorhang auf einer niedrigen Bühne, 72 Sessel in zwei Blöcken mit Mittelgang,
// Vorführkabine über dem Eingang mit Projektor, 17 hinterleuchtete Filmplakate (zeitlich geordnet) mit Messingschildern.
// Schnittstelle zum Baustein kino.js: aktion('leinwand' | 'bild' | 'saal' | 'gesehen', …), siehe unten.

import { H, K, DURCH2, LW, BUEHNE, REIHEN, PLAKAT } from './raum3d_masse.js';

const OHNE = (s) => s.replace(/\u0301/g, '');            // ohne Betonungszeichen (Plakate, Schilder)
const KB = 1.32;                                          // Breite einer Wandbucht

export function kino(k, b, T, M) {
    const { THREE, quader, G } = k;
    const { nm, kst, zyl, flaeche, waagrecht, zone, wort, wand, schild, verbinde, lage } = b;
    const filme = (k.inhalt && k.inhalt.kino && k.inhalt.kino.filme) || [];
    let kegel = null;

    // ------------------------------------------------------------------ Boden, Decke, Wände
    waagrecht(M.teppich, K.x1, K.z1, K.x2, K.z2, 0, 2, 2);
    // Läufer im Mittelgang und Randstreifen: goldene Messingschiene
    kst(0.05, 0.01, K.z2 - K.z1 - 0.2, M.messing, -0.76, 0.0, (K.z1 + K.z2) / 2);
    kst(0.05, 0.01, K.z2 - K.z1 - 0.2, M.messing, 0.76, 0.0, (K.z1 + K.z2) / 2);
    waagrecht(M.kinodecke, K.x1, K.z1, K.x2, K.z2, K.h, 12.4, -(K.z2 - K.z1), true, 0.5, 1 + K.z1 / (K.z2 - K.z1));
    zone('potolok', K.x1, K.h, K.z1, K.x2, K.h + 0.3, K.z2);
    wand(M.kinowand, KB, K.h, K.x1, K.z1, K.x1, K.z2, 0, K.h, 1, 0);
    wand(M.kinowand, KB, K.h, K.x2, K.z1, K.x2, K.z2, 0, K.h, -1, 0);
    wand(M.kinowand, KB, K.h, K.x1, K.z1, K.x2, K.z1, 0, K.h, 0, 1);
    wand(M.kinowand, KB, K.h, K.x1, K.z2, DURCH2.x1, K.z2, 0, K.h, 0, -1);
    wand(M.kinowand, KB, K.h, DURCH2.x2, K.z2, K.x2, K.z2, 0, K.h, 0, -1);
    wand(M.kinowand, KB, K.h, DURCH2.x1, K.z2, DURCH2.x2, K.z2, DURCH2.h, K.h, 0, -1);
    [[DURCH2.x1, 1], [DURCH2.x2, -1]].forEach(([x, nx]) => flaeche(M.kinowand, 0.4, DURCH2.h, x, DURCH2.h / 2, K.z2 + 0.2, nx > 0 ? Math.PI / 2 : -Math.PI / 2, KB, K.h));
    zone('arka', DURCH2.x1, 0, K.z2, DURCH2.x2, DURCH2.h, K.z2 + 0.4, { durch: 40 });
    // Deckengesims mit Lichtvoute (goldenes Licht an der Kante)
    kst(K.x2 - K.x1, 0.16, 0.3, M.holzdunkel, 0, K.h - 0.16, K.z1 + 0.15); kst(K.x2 - K.x1, 0.16, 0.3, M.holzdunkel, 0, K.h - 0.16, K.z2 - 0.15);
    kst(0.3, 0.16, K.z2 - K.z1, M.holzdunkel, K.x1 + 0.15, K.h - 0.16, (K.z1 + K.z2) / 2); kst(0.3, 0.16, K.z2 - K.z1, M.holzdunkel, K.x2 - 0.15, K.h - 0.16, (K.z1 + K.z2) / 2);
    kst(K.x2 - K.x1 - 0.6, 0.03, 0.08, M.lichtGold, 0, K.h - 0.2, K.z1 + 0.34); kst(K.x2 - K.x1 - 0.6, 0.03, 0.08, M.lichtGold, 0, K.h - 0.2, K.z2 - 0.34);
    kst(0.08, 0.03, K.z2 - K.z1 - 0.6, M.lichtGold, K.x1 + 0.34, K.h - 0.2, (K.z1 + K.z2) / 2); kst(0.08, 0.03, K.z2 - K.z1 - 0.6, M.lichtGold, K.x2 - 0.34, K.h - 0.2, (K.z1 + K.z2) / 2);
    // Ausgangsschild über der Tür zur Halle; Eingangsschild auf der Hallenseite
    schild(T.schild('ВЫХОД', 1.6, 0.42, { px: 66, grund: '#0d5a2b', schrift: '#e4ffe8', rahmen: '#e4ffe8' }), 1.6, 0.42, 0, 3.7, K.z2 - 0.016, Math.PI);
    wort('hs-vykhod', quader(-0.8, 3.49, K.z2 - 0.12, 0.8, 3.91, K.z2), [0, -21.0]);
    schild(T.schild('ВХОД В КИНОЗАЛ', 3.0, 0.46, { px: 60 }), 3.0, 0.46, 0, 3.78, H.z1 + 0.016, 0);
    wort('hs-vkhod', quader(-1.5, 3.55, H.z1, 1.5, 4.01, H.z1 + 0.1), [0, -14.6]);
    // Samtvorhänge am Eingang (zurückgebunden)
    function portiere(x, spiegel) {
        const g = new THREE.PlaneGeometry(0.8, 3.5, 14, 4), p = g.attributes.position;
        for (let i = 0; i < p.count; i++) { const u = (p.getX(i) + 0.4) / 0.8, y = p.getY(i); p.setZ(i, Math.sin(u * 6 * Math.PI) * 0.06 + (1 - (y + 1.75) / 3.5) * 0.1); p.setX(i, p.getX(i) * (1 - 0.18 * (1 - (y + 1.75) / 3.5))); }
        g.computeVertexNormals();
        const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setX(i, uv.getX(i) * 3);
        const n = nm(g, M.vorhangDoppel, x, 1.9, K.z2 - 0.1); n.rotation.y = Math.PI;
        kst(0.1, 0.06, 0.06, M.messing, x - spiegel * 0.0, 1.15, K.z2 - 0.1);
        zone('portyera', x - 0.45, 0, K.z2 - 0.28, x + 0.45, 3.65, K.z2);
    }
    portiere(DURCH2.x1 - 0.5, 1); portiere(DURCH2.x2 + 0.5, -1);
    kst(3.5, 0.34, 0.12, M.samtrot, 0, 3.3, K.z2 - 0.1);
    zone('portyera', DURCH2.x1 - 0.9, 3.3, K.z2 - 0.28, DURCH2.x2 + 0.9, 3.65, K.z2);

    // ------------------------------------------------------------------ Sessel: 72 in zwei Blöcken
    {
        const teile = [
            [new THREE.BoxGeometry(0.52, 0.1, 0.5), lage(0, 0.44, 0.0)],                     // Sitzpolster
            [new THREE.BoxGeometry(0.52, 0.6, 0.1), lage(0, 0.78, 0.26, -0.12)],            // Lehne (leicht nach hinten)
            [new THREE.BoxGeometry(0.06, 0.06, 0.46), lage(-0.29, 0.66, 0.0)],              // Armlehnen
            [new THREE.BoxGeometry(0.06, 0.06, 0.46), lage(0.29, 0.66, 0.0)],
            [new THREE.BoxGeometry(0.05, 0.4, 0.05), lage(-0.29, 0.43, -0.12)],             // Stützen
            [new THREE.BoxGeometry(0.05, 0.4, 0.05), lage(0.29, 0.43, -0.12)],
            [new THREE.BoxGeometry(0.46, 0.38, 0.28), lage(0, 0.19, 0.12)],                 // Sockel
        ];
        const geo = verbinde(teile);
        const liste = [];
        for (let r = 0; r < REIHEN.anzahl; r++) for (let j = 0; j < REIHEN.sitze; j++) for (const sg of [-1, 1]) {
            liste.push({ x: sg * (REIHEN.x0 + 0.29 + j * REIHEN.teilung), y: 0, z: REIHEN.z0 + r * REIHEN.abstand });
        }
        k.instanzen(geo, M.sessel, liste, { schatten: false, spiegeln: false });
        for (const sg of [-1, 1]) {                                                         // ein Kasten je Block (wenige Rahmen beim Markieren)
            const x1 = REIHEN.x0, x2 = REIHEN.x0 + REIHEN.sitze * REIHEN.teilung;
            const za = REIHEN.z0 - 0.3, zb = REIHEN.z0 + (REIHEN.anzahl - 1) * REIHEN.abstand + 0.34;
            wort('hs-kreslo', quader(sg * x1, 0, za, sg * x2, 1.12, zb), [sg * 5.0, (za + zb) / 2]);
        }
        const xb = REIHEN.x0 + REIHEN.sitze * REIHEN.teilung;
        [-1, 1].forEach(sg => k.hindernis(sg * REIHEN.x0, REIHEN.z0 - 0.35, sg * xb, REIHEN.z0 + (REIHEN.anzahl - 1) * REIHEN.abstand + 0.38));
    }

    // ------------------------------------------------------------------ Bühne, Leinwand, Vorhang
    kst(BUEHNE.x2 - BUEHNE.x1, BUEHNE.h, BUEHNE.z2 - BUEHNE.z1, M.holzdunkel, 0, 0, (BUEHNE.z1 + BUEHNE.z2) / 2);
    waagrecht(M.teppichBuehne, BUEHNE.x1, BUEHNE.z1, BUEHNE.x2, BUEHNE.z2, BUEHNE.h + 0.002, 2, 2);
    kst(BUEHNE.x2 - BUEHNE.x1, 0.05, 0.05, M.messing, 0, BUEHNE.h - 0.02, BUEHNE.z2 + 0.0);
    zone('scena', BUEHNE.x1, 0, BUEHNE.z1, BUEHNE.x2, BUEHNE.h, BUEHNE.z2);
    k.hindernis(BUEHNE.x1 - 1, BUEHNE.z1, BUEHNE.x2 + 1, BUEHNE.z2);
    // Leinwand: etwas zum Publikum geneigt (oben vor, unten zurück), schwarzer Rahmen dahinter
    const mitteY = LW.y1 + LW.h / 2;
    const lwGruppe = new THREE.Group(); lwGruppe.position.set(0, mitteY, LW.z); lwGruppe.rotation.x = LW.kipp; k.szene.add(lwGruppe);
    const rahmen = new THREE.Mesh(new THREE.PlaneGeometry(LW.b + 0.5, LW.h + 0.5), M.schwarzLeer); rahmen.position.z = -0.03; rahmen.userData.einzeln = true; lwGruppe.add(rahmen);
    const lw = new THREE.Mesh(new THREE.PlaneGeometry(LW.b, LW.h), M.leinwand); lw.userData.einzeln = true; lwGruppe.add(lw);
    const ruheTex = k.bild('mav-ruhebild', 1024, 576, T.ruhebild, { aniso: 4 });
    ruheTex.minFilter = THREE.LinearFilter; ruheTex.generateMipmaps = false;
    M.leinwand.map = ruheTex;
    let aktuell = ruheTex;
    const lwBox = quader(-LW.b / 2, LW.y1, K.z1, LW.b / 2, LW.y1 + LW.h, LW.z + 0.5);
    wort('hs-ekran', lwBox, [0, -26.5]);
    k.beweglich('hs-ekran');

    // Vorhang: zwei Hälften mit Falten, an der Bühne; zu = Spalt in der Mitte, auf = zur Seite gerafft
    const VB = 5.0, VH = 4.95, VZ = -30.45, S_ZU = 0.7, S_AUF = 0.2;
    function falten(links) {
        const g = new THREE.PlaneGeometry(VB, VH, 56, 8), p = g.attributes.position, uv = g.attributes.uv;
        for (let i = 0; i < p.count; i++) {
            const u = (p.getX(i) + VB / 2) / VB, y = (p.getY(i) + VH / 2) / VH;
            p.setZ(i, Math.sin(u * 15 * Math.PI * 2) * 0.115 * (0.55 + 0.45 * y) + Math.sin(u * 7 + y * 2) * 0.03);
            p.setX(i, links ? u * VB : -(1 - u) * VB);                                  // links: 0 … VB (Außenkante bei 0); rechts: −VB … 0
            uv.setX(i, u * 10);
        }
        g.computeVertexNormals();
        return g;
    }
    const vL = new THREE.Mesh(falten(true), M.vorhang), vR = new THREE.Mesh(falten(false), M.vorhang);
    [vL, vR].forEach(v => { v.userData.einzeln = true; k.szene.add(v); });
    vL.position.set(-VB, LW.y1 + VH / 2, VZ); vR.position.set(VB, LW.y1 + VH / 2, VZ);
    // Querbehang (Lambrequin) mit Goldfransen und Strahlensonne darüber
    kst(2 * VB + 0.4, 0.55, 0.34, M.samtrot, 0, LW.y1 + VH - 0.2, VZ - 0.1);
    kst(2 * VB + 0.4, 0.06, 0.38, M.messing, 0, LW.y1 + VH - 0.28, VZ - 0.1);
    for (let i = 0; i < 40; i++) kst(0.05, 0.16, 0.05, M.messing, -VB - 0.15 + i * (2 * VB + 0.3) / 39, LW.y1 + VH - 0.44, VZ + 0.05);
    k.hotspot('hs-zanaves', quader(-VB - 0.2, LW.y1 + VH - 0.5, VZ - 0.3, VB + 0.2, LW.y1 + VH + 0.3, VZ + 0.1), [0, -26.5]);
    const sonne = nm(new THREE.PlaneGeometry(2 * VB, 1.05), M.sonne, 0, 6.275, K.z1 + 0.02); sonne.rotation.y = 0;
    zone('luchi', -VB, 5.8, K.z1, VB, 6.8, K.z1 + 0.2);
    // Säulen-Rahmen links und rechts der Bühne (Proszenium)
    [-1, 1].forEach(sg => { kst(0.6, K.h - 0.16, 0.34, M.holzdunkel, sg * (VB + 0.5), 0, K.z1 + 0.17); kst(0.07, K.h - 0.2, 0.36, M.messing, sg * (VB + 0.17), 0, K.z1 + 0.18); });
    zone('pilyastra', -VB - 0.8, 0.5, K.z1, -VB - 0.17, K.h - 0.16, K.z1 + 0.36); zone('pilyastra', VB + 0.17, 0.5, K.z1, VB + 0.8, K.h - 0.16, K.z1 + 0.36);

    // Klickflächen von Vorhang und Leinwand folgen dem Öffnen
    const zbL = quader(-VB, LW.y1, VZ - 0.2, -VB + VB * S_ZU, LW.y1 + VH, VZ + 0.2), zbR = quader(VB - VB * S_ZU, LW.y1, VZ - 0.2, VB, LW.y1 + VH, VZ + 0.2);
    k.hotspot('hs-zanaves', zbL, [0, -26.5]); k.hotspot('hs-zanaves', zbR, [0, -26.5]);
    k.beweglich('hs-zanaves');

    // ------------------------------------------------------------------ Vorführkabine über dem Eingang
    {
        const bx = 1.5, bz1 = K.z2, bz2 = K.z2 - 1.5, by1 = 3.55, by2 = 5.2, fx = 0.9, fy1 = 3.8, fy2 = 4.95;
        const z0 = bz2;                                                     // Vorderseite (Fenster) zeigt nach Norden
        kst(2 * bx, fy1 - by1, 0.1, M.wandDunkel, 0, by1, z0 + 0.05);       // Brüstung
        kst(2 * bx, by2 - fy2, 0.1, M.wandDunkel, 0, fy2, z0 + 0.05);
        [-1, 1].forEach(sg => kst(bx - fx, fy2 - fy1, 0.1, M.wandDunkel, sg * (fx + (bx - fx) / 2), fy1, z0 + 0.05));
        kst(0.05, 0.9, 0.12, M.messing, -fx, fy1, z0 + 0.06); kst(0.05, 0.9, 0.12, M.messing, fx, fy1, z0 + 0.06);
        kst(2 * fx, 0.05, 0.12, M.messing, 0, fy1, z0 + 0.06); kst(2 * fx, 0.05, 0.12, M.messing, 0, fy2 - 0.05, z0 + 0.06);
        [-1, 1].forEach(sg => kst(0.1, by2 - by1, bz1 - bz2, M.wandDunkel, sg * bx, by1, (bz1 + bz2) / 2));
        kst(2 * bx, 0.1, bz1 - bz2, M.wandDunkel, 0, by2 - 0.1, (bz1 + bz2) / 2);
        kst(2 * bx, 0.1, bz1 - bz2, M.wandDunkel, 0, by1, (bz1 + bz2) / 2);
        kst(2 * bx - 0.2, by2 - by1 - 0.2, 0.02, M.lichtBudka, 0, by1 + 0.1, K.z2 - 0.04);      // schwach beleuchtete Rückwand der Kabine
        const gl = nm(new THREE.PlaneGeometry(2 * fx - 0.1, fy2 - fy1 - 0.1), M.glasFenster, 0, (fy1 + fy2) / 2, z0 + 0.12); gl.rotation.y = Math.PI; gl.userData.einzeln = true; k.szene.add(gl);
        // Projektor: Gehäuse, zwei Filmspulen, Objektiv, Lampenhaus
        const px = 0, pz = z0 + 0.55, py = 4.1;
        kst(0.34, 0.34, 0.8, M.projektor, px, py - 0.17, pz);
        kst(0.3, 0.3, 0.3, M.projektor, px, py, pz + 0.45);
        const lensz = z0 + 0.2;
        const lens = nm(new THREE.CylinderGeometry(0.06, 0.09, 0.34, 16), M.messing, px, py - 0.09, lensz + 0.1); lens.rotation.x = Math.PI / 2;
        const sp1 = zyl(0.26, 0.05, M.spule, 0, 0, 0, 24); sp1.rotation.z = Math.PI / 2; sp1.position.set(px - 0.19, py + 0.42, pz + 0.12);
        const sp2 = zyl(0.26, 0.05, M.spule, 0, 0, 0, 24); sp2.rotation.z = Math.PI / 2; sp2.position.set(px - 0.19, py + 0.42, pz - 0.36);
        kst(0.12, 0.12, 0.05, M.lichtBudka, px, py - 0.05, lensz - 0.08);                                 // Lichtaustritt am Objektiv
        kst(0.4, 0.6, 0.5, M.projektor, px + 0.8, 3.55, pz + 0.1); kst(0.1, 0.55, 0.1, M.projektor, px, 3.55, pz);
        wort('hs-kinoproektor', quader(-0.45, 3.58, z0 + 0.1, 0.45, 4.7, K.z2 - 0.1), [0, -21.5]);
        zone('okno', -fx, fy1, z0, fx, fy2, z0 + 0.18, { durch: 3.5 });
        // Kabine als Ganzes: Brüstung, Rahmen, Seiten, Unterseite, Decke
        zone('kinobudka', -bx, by1, z0, bx, fy1, z0 + 0.1); zone('kinobudka', -bx, fy2, z0, bx, by2, z0 + 0.1);
        zone('kinobudka', -bx, fy1, z0, -fx, fy2, z0 + 0.1); zone('kinobudka', fx, fy1, z0, bx, fy2, z0 + 0.1);
        zone('kinobudka', -bx - 0.1, by1, z0, -bx + 0.1, by2, bz1); zone('kinobudka', bx - 0.1, by1, z0, bx + 0.1, by2, bz1);
        zone('kinobudka', -bx, by1 - 0.1, z0, bx, by1 + 0.1, bz1); zone('kinobudka', -bx, by2 - 0.1, z0, bx, by2, bz1);
        // Lichtkegel: Pyramide vom Objektiv zur Leinwand, nur im dunklen Saal; zum Ende hin schwarz (additiv = unsichtbar)
        const A = new THREE.Vector3(0, py - 0.09, lensz - 0.05), zielZ = LW.z + 0.15, L = A.z - zielZ;
        const ringe = [0, 0.18, 0.4, 0.7, 1];
        const pos = [], farben = [], idx = [];
        ringe.forEach((t, ri) => {
            const hb = 0.02 + (LW.b / 2) * t * 1.02, hh = 0.02 + (LW.h / 2) * t * 1.02, cy = A.y + (mitteY - A.y) * t, cz = A.z - L * t, f = 0.2 * Math.pow(1 - t, 3);
            [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([sx, sy]) => { pos.push(sx * hb, cy + sy * hh, cz); farben.push(f, f * 0.93, f * 0.78); });
        });
        for (let ri = 0; ri < ringe.length - 1; ri++) for (let e = 0; e < 4; e++) {
            const a = ri * 4 + e, b2 = ri * 4 + (e + 1) % 4, c2 = (ri + 1) * 4 + e, d2 = (ri + 1) * 4 + (e + 1) % 4;
            idx.push(a, b2, c2, b2, d2, c2);
        }
        const kg = new THREE.BufferGeometry();
        kg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); kg.setAttribute('color', new THREE.Float32BufferAttribute(farben, 3)); kg.setIndex(idx);
        kegel = new THREE.Mesh(kg, M.kegel); kegel.frustumCulled = false; kegel.visible = false; kegel.renderOrder = 3; kegel.userData.einzeln = true; k.szene.add(kegel);
    }

    // ------------------------------------------------------------------ Plakate, Messingschilder, Pilaster, Wandleuchten
    const KT = { b: 384, h: 540, sp: 4, ze: 5 };                                  // Plakatkachel im Atlas (4 Spalten × 5 Zeilen)
    const atlas = k.bild('mav-plakate', KT.b * KT.sp, KT.h * KT.ze, (c, w, h) => { c.fillStyle = '#1a1210'; c.fillRect(0, 0, w, h); }, { aniso: 8 });
    const schilderAtlas = k.bild('mav-plaketten', 512, 64 * 17, (c, w, h) => {
        filme.forEach((f, i) => {
            const y = i * 64, g = c.createLinearGradient(0, y, 0, y + 64); g.addColorStop(0, '#e0b867'); g.addColorStop(0.5, '#b8903c'); g.addColorStop(1, '#8a6a28');
            c.fillStyle = g; c.fillRect(0, y, w, 64);
            c.strokeStyle = '#5a4210'; c.lineWidth = 2; c.strokeRect(3, y + 3, w - 6, 58);
            c.fillStyle = '#2a1c08'; c.textAlign = 'center'; c.textBaseline = 'middle';
            const text = `${f.jahr}  ·  ${OHNE(f.ru)}`;
            let p = 30; do { c.font = `700 ${p}px "PT Serif", serif`; p -= 2; } while (c.measureText(text).width > w - 36 && p > 10);
            c.fillText(text, w / 2, y + 33);
        });
    });
    M.plakat.map = atlas; M.plakat.needsUpdate = true;
    M.plakette.map = schilderAtlas; M.plakette.needsUpdate = true;
    const plakatBoxen = [];
    const sterne = [];                                                              // Platz für „gesehen“: [{ x, y, z, ry }]
    filme.forEach((f, i) => {
        const west = i < 9, j = west ? i : i - 9;
        const z = PLAKAT.z0 - PLAKAT.teil * j, wx = west ? K.x1 : K.x2, nx = west ? 1 : -1, ry = west ? Math.PI / 2 : -Math.PI / 2;
        const px = wx + nx * 0.06;
        // Rahmen (Messing) und Lichtkasten
        const rahmen = kst(0.06, PLAKAT.h + 0.14, PLAKAT.b + 0.14, M.messing, wx + nx * 0.03, PLAKAT.y - PLAKAT.h / 2 - 0.07, z);
        // Plakat: Teil des Atlas
        const g = new THREE.PlaneGeometry(PLAKAT.b, PLAKAT.h), uv = g.attributes.uv;
        const col = i % KT.sp, row = Math.floor(i / KT.sp);
        for (let q = 0; q < uv.count; q++) uv.setXY(q, (col + uv.getX(q)) / KT.sp, 1 - (row + 1 - uv.getY(q)) / KT.ze);
        const pl = nm(g, M.plakat, px + nx * 0.02, PLAKAT.y, z); pl.rotation.y = ry;
        // Schild darunter
        const g2 = new THREE.PlaneGeometry(PLAKAT.b, 0.12), uv2 = g2.attributes.uv;
        for (let q = 0; q < uv2.count; q++) uv2.setXY(q, uv2.getX(q), 1 - (i + 1 - uv2.getY(q)) / 17);
        const ps = nm(g2, M.plakette, px + nx * 0.02, PLAKAT.y - PLAKAT.h / 2 - 0.2, z); ps.rotation.y = ry;
        kst(0.04, 0.14, PLAKAT.b + 0.02, M.messing, wx + nx * 0.02, PLAKAT.y - PLAKAT.h / 2 - 0.27, z);
        const x1 = Math.min(wx, wx + nx * 0.12), x2 = Math.max(wx, wx + nx * 0.12), zz = PLAKAT.b / 2 + 0.07;
        const box = quader(x1, PLAKAT.y - PLAKAT.h / 2 - 0.07, z - zz, x2, PLAKAT.y + PLAKAT.h / 2 + 0.07, z + zz);
        const von = [west ? -5.0 : 5.0, z];
        k.hotspot('hs-plakat', box, von);
        k.ziel('ziel-film-' + f.id, box, von);
        zone('tablichka', x1, PLAKAT.y - PLAKAT.h / 2 - 0.34, z - zz, x2, PLAKAT.y - PLAKAT.h / 2 - 0.08, z + zz);
        plakatBoxen.push(box);
        sterne.push({ id: f.id, x: px + nx * 0.035, y: PLAKAT.y + PLAKAT.h / 2 - 0.1, z: z + PLAKAT.b / 2 - 0.1, ry });
    });
    // Pilaster mit Wandleuchten zwischen den Plakaten
    {
        const lichter = [];
        for (const west of [true, false]) {
            const wx = west ? K.x1 : K.x2, nx = west ? 1 : -1, ry = west ? Math.PI / 2 : -Math.PI / 2;
            for (let j = 0; j <= 9; j++) {
                const z = PLAKAT.z0 - PLAKAT.teil * (j - 0.5);
                if (!west && j > 8) continue;
                kst(0.12, 5.3, 0.11, M.holzdunkel, wx + nx * 0.06, 0, z);
                kst(0.05, 5.3, 0.04, M.messing, wx + nx * 0.14, 0, z);
                zone('pilyastra', Math.min(wx, wx + nx * 0.16), 0, z - 0.07, Math.max(wx, wx + nx * 0.16), 5.3, z + 0.07);
                // Wandleuchte: Messingschild mit leuchtendem Schirm
                const sch = kst(0.1, 0.46, 0.2, M.messing, wx + nx * 0.18, 3.1, z); 
                const lampe = zyl(0.11, 0.36, M.lichtGold, wx + nx * 0.3, 3.15, z, 12, 0.07);
                zone('bra', Math.min(wx, wx + nx * 0.42), 3.0, z - 0.14, Math.max(wx, wx + nx * 0.42), 3.65, z + 0.14);
            }
        }
        k.fordere();
    }
    // Pendelleuchten (Art déco, Milchglasschale) an der Decke
    [-20.2, -23.6, -27.2, -29.4].forEach(z => {
        zyl(0.03, 1.15, M.messing, 0, K.h - 1.15, z, 8);
        const schale = zyl(0.62, 0.32, M.pendel, 0, K.h - 1.5, z, 28, 0.2); schale.scale.set(1, 1, 1);
        zyl(0.66, 0.05, M.messing, 0, K.h - 1.52, z, 28, 0.66);
        zone('lyustra', -0.7, K.h - 1.6, z - 0.7, 0.7, K.h - 0.5, z + 0.7);
    });

    // Wege und Grenzen im Kino: Gänge (Mittelgang, Seitengänge, vor den Sesseln)
    [[0, -18.5], [0, -21.0], [0, -23.5], [0, -26.0], [5.2, -18.5], [5.2, -22.0], [5.2, -26.0], [-5.2, -18.5], [-5.2, -22.0], [-5.2, -26.0],
        [3.0, -26.4], [-3.0, -26.4], [5.2, -28.6], [-5.2, -28.6], [0, -28.6], [3.0, -28.6], [-3.0, -28.6]].forEach(([x, z]) => k.wegpunkt(x, z));

    // ------------------------------------------------------------------ Saal hell / dunkel, Leinwand, Plakate
    let dunkel = 0, ziel = 0, laeuft = false;
    const L = { k: null, basis: 1, env: 1 };
    function wende() {
        const d = dunkel, e = d * d * (3 - 2 * d);                   // weich
        const c = 1 - 0.96 * e;
        if (L.k) L.k.intensity = L.basis * c;
        k.szene.environmentIntensity = L.env * (1 - 0.8 * e);
        M.plakat.color.setScalar(1.12 - 0.72 * e);
        M.plakette.color.setScalar(1 - 0.5 * e);
        M.lichtGold.color.setScalar(1.0 - 0.6 * e); M.pendel.color.setScalar(1.25 - 1.0 * e);
        M.lichtBudka.color.setScalar(0.4 + 2.2 * e);
        M.kegel.color.setScalar(e); kegel.visible = e > 0.02;
        const s = S_ZU + (S_AUF - S_ZU) * e;
        vL.scale.x = s; vR.scale.x = s;
        zbL.max.x = -VB + VB * s; zbR.min.x = VB - VB * s;
        const spalt = Math.min(VB - VB * s, LW.b / 2);
        lwBox.min.x = -spalt; lwBox.max.x = spalt;
        M.vorhang.color.setScalar(1 - 0.45 * e);
        k.fordere(1);
    }
    function ziehe(zielWert) {
        ziel = zielWert;
        if (laeuft) return;
        laeuft = true;
        k.bewege((dt) => {
            const rest = ziel - dunkel;
            if (Math.abs(rest) < 0.004) { dunkel = ziel; wende(); laeuft = false; return false; }
            dunkel += Math.sign(rest) * Math.min(Math.abs(rest), dt * 0.65);
            wende();
            return true;
        });
    }
    wende();
    const licht = (lichtK, basis, env) => { L.k = lichtK; L.basis = basis; L.env = env; wende(); };
    const gesehen = new Set();
    let sternMesh = null;
    function sterneZeigen() {
        if (!sternMesh) {
            const s = new THREE.Shape();
            for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? 0.032 : 0.075; s.lineTo(Math.cos(a) * q, Math.sin(a) * q); }
            s.closePath();
            sternMesh = new THREE.InstancedMesh(new THREE.ShapeGeometry(s), M.sternGold, Math.max(1, sterne.length));
            sternMesh.frustumCulled = false; sternMesh.userData.einzeln = true; k.szene.add(sternMesh);
        }
        const m = new THREE.Matrix4(), q = new THREE.Quaternion(), p = new THREE.Vector3(), sc = new THREE.Vector3();
        sterne.forEach((st, i) => {
            q.setFromEuler(new THREE.Euler(0, st.ry, 0));
            sc.setScalar(gesehen.has(st.id) ? 1 : 0.0001);
            m.compose(p.set(st.x, st.y, st.z), q, sc);
            sternMesh.setMatrixAt(i, m);
        });
        sternMesh.instanceMatrix.needsUpdate = true;
        k.fordere(1);
    }

    function setzeBild(t) {
        if (aktuell && aktuell !== ruheTex && aktuell !== t) aktuell.dispose();
        aktuell = t; M.leinwand.map = t; k.fordere(1);
    }

    // Plakate malen, sobald die Filme geladen sind (dynamischer Import: ein Fehler in einem Film hält den Raum nicht auf)
    (async () => {
        // jeden Film einzeln laden: ein Fehler in einem Film (noch in Arbeit) lässt nur sein Plakat ersetzt aussehen
        const FILME = (await Promise.all(filme.map(f => import(`./filme/${f.id}.js`).then(m => m.default, e => { console.warn('mavzoley: Film nicht geladen:', f.id, e.message); return null; })))).filter(Boolean);
        let leeren = null;
        try { const P = await import('./filme/pinsel.js'); leeren = P.leeren || (P.default && P.default.leeren) || null; } catch (e) { /* noch nicht da */ }
        const c = atlas.image.getContext('2d');
        const sc = document.createElement('canvas'); sc.width = 512; sc.height = 288;
        const sx = sc.getContext('2d');
        filme.forEach((f, i) => {
            const col = i % KT.sp, row = Math.floor(i / KT.sp), x0 = col * KT.b, y0 = row * KT.h;
            c.save(); c.translate(x0, y0); c.beginPath(); c.rect(0, 0, KT.b, KT.h); c.clip();
            // Grund und Rahmen (Art déco)
            const g = c.createLinearGradient(0, 0, 0, KT.h); g.addColorStop(0, '#2c0b0e'); g.addColorStop(1, '#14090a'); c.fillStyle = g; c.fillRect(0, 0, KT.b, KT.h);
            c.strokeStyle = '#c19a4a'; c.lineWidth = 5; c.strokeRect(8, 8, KT.b - 16, KT.h - 16); c.lineWidth = 1.5; c.strokeRect(17, 17, KT.b - 34, KT.h - 34);
            // Jahr
            c.fillStyle = '#e9c778'; c.textAlign = 'center'; c.textBaseline = 'middle';
            let p = 66; const jahr = String(f.jahr);
            do { c.font = `800 ${p}px "PT Serif", serif`; p -= 2; } while (c.measureText(jahr).width > KT.b - 70 && p > 14);
            c.fillText(jahr, KT.b / 2, 72);
            c.strokeStyle = '#c19a4a'; c.lineWidth = 2; c.beginPath(); c.moveTo(40, 118); c.lineTo(KT.b / 2 - 14, 118); c.moveTo(KT.b / 2 + 14, 118); c.lineTo(KT.b - 40, 118); c.stroke();
            c.save(); c.translate(KT.b / 2, 118); c.rotate(Math.PI / 4); c.fillStyle = '#c19a4a'; c.fillRect(-5, -5, 10, 10); c.restore();
            // Szene
            const film = FILME.find(x => x.id === f.id);
            sx.setTransform(1, 0, 0, 1, 0, 0); sx.clearRect(0, 0, 512, 288); sx.fillStyle = '#3a2420'; sx.fillRect(0, 0, 512, 288);
            sx.save(); sx.scale(0.5, 0.5);
            try {
                if (!film || !film.plakat) throw new Error('kein Plakat');
                film.szenen[film.plakat.szene](sx, film.plakat.t);
            } catch (e) {
                sx.restore(); sx.save(); sx.fillStyle = '#4a2a1c'; sx.fillRect(0, 0, 512, 288); sx.fillStyle = '#e9c778'; sx.font = '700 60px "PT Serif"'; sx.textAlign = 'center'; sx.fillText(jahr, 256, 170);
            }
            sx.restore();
            c.drawImage(sc, 24, 134, 336, 189);
            c.strokeStyle = '#c19a4a'; c.lineWidth = 3; c.strokeRect(24, 134, 336, 189);
            // Titel (ohne Betonungszeichen), bis zu drei Zeilen
            const titel = OHNE(f.ru), worte = titel.split(' ');
            let zeilen = [], zeile = '';
            let pt = 36; c.font = `700 ${pt}px "PT Serif", serif`;
            const passt = (t) => c.measureText(t).width <= KT.b - 64;
            worte.forEach(w => { if (!zeile || passt(zeile + ' ' + w)) zeile = zeile ? zeile + ' ' + w : w; else { zeilen.push(zeile); zeile = w; } });
            zeilen.push(zeile);
            while (zeilen.length > 3 || zeilen.some(z => !passt(z))) { pt -= 2; c.font = `700 ${pt}px "PT Serif", serif`; zeilen = []; zeile = ''; worte.forEach(w => { if (!zeile || passt(zeile + ' ' + w)) zeile = zeile ? zeile + ' ' + w : w; else { zeilen.push(zeile); zeile = w; } }); zeilen.push(zeile); if (pt < 16) break; }
            c.fillStyle = '#f3e3b8'; c.textBaseline = 'middle';
            const gesamt = zeilen.length * (pt + 8), yStart = 330 + (KT.h - 330 - 52 - gesamt) / 2 + (pt + 8) / 2;
            zeilen.forEach((z, q) => c.fillText(z, KT.b / 2, yStart + q * (pt + 8)));
            c.fillStyle = '#c19a4a'; c.font = '700 20px "PT Serif", serif'; c.fillText('★  К И Н О  ★', KT.b / 2, KT.h - 36);
            c.restore();
        });
        atlas.needsUpdate = true;
        k.fordere(1);
        if (leeren) { try { leeren(); } catch (e) { /* egal */ } }
    })();

    function aktion(name, daten) {
        if (name === 'leinwand') {
            if (daten) {
                const t = new THREE.CanvasTexture(daten);
                t.colorSpace = THREE.SRGBColorSpace; t.minFilter = THREE.LinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = false;
                setzeBild(t);
            } else setzeBild(ruheTex);
            return true;
        }
        if (name === 'bild') { if (aktuell && aktuell !== ruheTex) aktuell.needsUpdate = true; k.fordere(1); return true; }
        if (name === 'saal') { ziehe(daten && daten.dunkel ? 1 : 0); return true; }
        if (name === 'gesehen') { (daten || []).forEach(id => gesehen.add(id)); sterneZeigen(); return true; }
    }
    function stufe(name) { if (name !== 'kino' && ziel !== 0) ziehe(0); }
    function ende() { if (aktuell && aktuell !== ruheTex) aktuell.dispose(); }
    return { aktion, stufe, ende, licht };
}

