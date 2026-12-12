// Bahnhof in 3D – der Bahnsteig: Platte, Dach mit Pfosten und Laternen, Fassade der Halle, Gleise, der Zug
// (Wagen 7 mit offener Tür, Wagen 8, Lok), Schaffnerin, Bänke, Gepäck, Signal, Himmel und Gelände.
// Blick von oben: Norden = −z. Der Bauplan der Halle (raum3d.js) ruft bahnsteig(k, h) auf und meldet seine
// Klickflächen vorher an: Ein Wort trägt den Pfeil auf seiner ersten Fläche, deshalb hier nur dort einen
// Standplatz angeben, wo das Wort auf dem Bahnsteig seine erste Fläche hat.
// Regel: kein Tipp ins Leere – Himmel, Gelände und Schotter sind große Quader mit Namen (Drumherum).

import { TOR, FENSTER, FY1, FY2, PX1, PX2, PZ1, PZ2, DACH, GLEIS_Y, ZUG_Z, WAGEN, LOK, WAGEN2 } from './raum3d_masse.js';

export function bahnsteig(k, h) {
    const { THREE, kiste, zylinder, netz, stoff, quader, instanzen } = k;
    const { mensch, tafel, wandschild, ohneSchatten, holzbank, lautsprecher, urne, koffer, creme } = h;
    const hinder = (b) => k.hindernis(b.min.x, b.min.z, b.max.x, b.max.z);     // Fußabdruck eines Quaders als Hindernis
    const blick = (x, z, tx, tz) => Math.atan2(-(tx - x), -(tz - z));          // dreh, um von (x, z) auf (tx, tz) zu schauen
    const ZM = (PZ1 + PZ2) / 2;                                                // Mitte des Bahnsteigs (z)
    const WB = 3.1, WZ = ZUG_Z, ZS = WZ + WB / 2, ZN = WZ - WB / 2;            // Zugbreite; Südseite z −6,2, Nordseite z −9,3
    const WBODEN = 0.1, WHOCH = 2.8;                                           // Wagenboden 0,1; Wand bis 2,9; Dachbogen darüber

    // ------------------------------------------------------------------ Materialien (je Farbe nur einmal)
    const beton = stoff(0x6f6a62, 0.9), gelb = stoff(0xf2c14e, 0.5), stahl = stoff(0x9aa0a6, 0.4, 0.6), dunkelGruen = stoff(0x1f4e47, 0.5, 0.3);
    const dachMat = stoff(0xd7dbe0, 0.6, 0.2), gruen = stoff(0x2f6b4f, 0.6), zugGelb = stoff(0xe2b43c, 0.5), grau = stoff(0x9aa0a4, 0.6, 0.2);
    const rot = stoff(0xb8392b, 0.5), hellgrau = stoff(0xd9dde0, 0.5), dunkel = stoff(0x2a2d31, 0.7), schwarz = stoff(0x161618, 0.55);
    const scheibe = stoff(0x27414f, 0.35, 0.1), vorhang = stoff(0xeadfc4, 0.9), silber = stoff(0xc9ccd0, 0.25, 0.9), tee = stoff(0xc0762a, 0.2);
    const gummi = stoff(0x1a1a1c, 0.9), holz = stoff(0x5b4a3a, 0.9), weiss = stoff(0xf7f5ee, 0.7), taube = stoff(0x8e949a, 0.8);
    const wiese = stoff(0x7b8a5c, 0.95), rotLampe = stoff(0x5a2a24, 0.5), schuerze = stoff(0x2a2d31, 0.8), blauFenster = stoff(0x1c3a5c, 0.3, 0.1);
    const gitter = stoff(0x4a4f55, 0.7), tuerRot = stoff(0x7a1f1a, 0.6), innenBeige = stoff(0xd9ccb0, 0.8), sockel = stoff(0x5b5750, 0.9), abdeckung = stoff(0xb8b2a4, 0.7);
    const lampe = new THREE.MeshBasicMaterial({ color: 0xfff3c4 }), gruenLampe = new THREE.MeshBasicMaterial({ color: 0x3ddc84 });

    // ------------------------------------------------------------------ Bahnsteig: Platte, Kante, Körper
    const plattenBild = k.bild('vok-platte', 256, 256, (c) => {
        c.fillStyle = '#b9b3a7'; c.fillRect(0, 0, 256, 256);
        for (let i = 0; i < 500; i++) { c.globalAlpha = 0.05 + Math.random() * 0.12; c.fillStyle = i % 2 ? '#9d978b' : '#d2cdc2'; c.fillRect(Math.random() * 256, Math.random() * 256, 2 + Math.random() * 4, 1.5); }
        c.globalAlpha = 1; c.fillStyle = '#8f897e'; [0, 254].forEach(p => { c.fillRect(p, 0, 2, 256); c.fillRect(0, p, 256, 2); });
    }, { kacheln: [(PX2 - PX1) / 2, (PZ2 - PZ1) / 2] });
    const platte = new THREE.Mesh(new THREE.PlaneGeometry(PX2 - PX1, PZ2 - PZ1), new THREE.MeshStandardMaterial({ map: plattenBild, roughness: 0.85 }));
    platte.rotation.x = -Math.PI / 2; platte.position.set(0, 0.002, ZM); platte.receiveShadow = true; platte.userData.einzeln = true;
    k.szene.add(platte);
    kiste(PX2 - PX1, 0.004, 0.4, gelb, 0, 0, -5.8);                            // gelbe Kante zum Gleis
    kiste(PX2 - PX1, 1.1, PZ2 - PZ1, beton, 0, -1.1, ZM);                       // Körper des Bahnsteigs

    // ------------------------------------------------------------------ Gleise, Schotter, Schwellen
    const schotterBild = k.bild('vok-schotter', 256, 256, (c) => {
        c.fillStyle = '#8d877c'; c.fillRect(0, 0, 256, 256);
        for (let i = 0; i < 1400; i++) { c.globalAlpha = 0.15 + Math.random() * 0.35; c.fillStyle = ['#6f695f', '#a9a397', '#5d574e', '#b8b2a5'][i % 4]; c.beginPath(); c.arc(Math.random() * 256, Math.random() * 256, 0.8 + Math.random() * 1.8, 0, 7); c.fill(); }
        c.globalAlpha = 1;
    }, { kacheln: [30, 2] });
    const schotter = new THREE.Mesh(new THREE.PlaneGeometry(120, 8), new THREE.MeshStandardMaterial({ map: schotterBild, roughness: 0.95 }));
    schotter.rotation.x = -Math.PI / 2; schotter.position.set(0, GLEIS_Y + 0.002, -10); schotter.receiveShadow = true; schotter.userData.einzeln = true;
    k.szene.add(schotter);
    const gelaende = netz(new THREE.PlaneGeometry(160, 160), wiese, 0, -1.15, -6);
    gelaende.rotation.x = -Math.PI / 2; gelaende.castShadow = false;
    const GLEISE = [ZUG_Z, -12];                                               // Mitte von Gleis 1 und Gleis 2
    const schwellen = [];
    GLEISE.forEach(zc => {
        [-0.76, 0.76].forEach(d => kiste(120, 0.15, 0.07, stahl, 0, GLEIS_Y, zc + d));
        for (let x = -60; x <= 60; x += 0.6) schwellen.push({ x, y: GLEIS_Y + 0.04, z: zc });
    });
    instanzen(new THREE.BoxGeometry(0.26, 0.08, 2.2), holz, schwellen, { schatten: false });

    // ------------------------------------------------------------------ Dach, Pfosten, Laternen
    ohneSchatten(kiste(PX2 - PX1, 0.2, 6.0, dachMat, 0, DACH, -3.3));          // Dach z −6,3 … −0,3
    k.zone('naves', quader(PX1, DACH, PZ1 - 0.3, PX2, DACH + 0.2, PZ2));
    [-17, -11, -5, 5, 11, 17].forEach(x => {
        kiste(0.2, DACH, 0.2, dunkelGruen, x, 0, -3.4);
        k.zone('stolb', quader(x - 0.12, 0, -3.52, x + 0.12, DACH, -3.28));
        k.hindernis(x - 0.1, -3.5, x + 0.1, -3.3);
    });
    [-17, -5, 11].forEach(x => {                                               // jede zweite Pfosten-Position: Laterne
        kiste(0.04, 0.04, 0.5, stahl, x, 3.9, -3.25);
        ohneSchatten(netz(new THREE.SphereGeometry(0.14, 12, 8), lampe, x, 3.75, -3.0));
        k.zone('fonar', quader(x - 0.16, 3.6, -3.14, x + 0.16, 3.92, -2.84));
    });

    // ------------------------------------------------------------------ Fassade der Halle zum Bahnsteig (Außenseite bei z = −0,3)
    const FZ = -0.32;
    const fassade = (x1, x2, y1, y2) => kiste(x2 - x1, y2 - y1, 0.04, creme, (x1 + x2) / 2, y1, FZ);
    const W = FENSTER;
    fassade(-12.6, W[0].x1, 0, 7); fassade(W[0].x2, W[1].x1, 0, 7); fassade(W[1].x2, TOR.x1, 0, 7);
    fassade(TOR.x2, 12.6, 0, 7); fassade(TOR.x1, TOR.x2, TOR.h, 7);
    W.forEach(f => {
        fassade(f.x1, f.x2, 0, FY1); fassade(f.x1, f.x2, FY2, 7);
        kiste(f.x2 - f.x1, FY2 - FY1, 0.03, scheibe, (f.x1 + f.x2) / 2, FY1, FZ + 0.01);
    });
    [4.5, 6.6].forEach(y => kiste(25.2, 0.12, 0.05, weiss, 0, y, FZ - 0.01));   // weiße Bänder
    k.zone('stena', quader(-12.6, 4.5, -0.3, 12.6, 7, 0));
    wandschild(tafel('ВОКЗАЛ', '#1f4e47', 6, 0.65, 160, '#e2b43c'), 6, 0.65, 0, 3.875, -0.345, Math.PI);
    k.hotspot('hs-vokzal', quader(-3, 3.55, -0.36, 3, 4.2, -0.28));            // erste Fläche liegt in der Halle: kein Standplatz
    // Mauern neben der Halle (Höhe 1,6, Dicke 0,3): dunkler Sockel, Wandfarbe, Abdeckplatte
    [-16.3, 16.3].forEach(x => {
        kiste(7.4, 0.15, 0.3, sockel, x, 0, -0.15);
        kiste(7.4, 1.35, 0.3, creme, x, 0.15, -0.15);
        kiste(7.5, 0.1, 0.36, abdeckung, x, 1.5, -0.15);
    });
    k.zone('stena', quader(-20, 0, -0.3, -12.6, 1.6, 0));
    k.zone('stena', quader(12.6, 0, -0.3, 20, 1.6, 0));

    // ------------------------------------------------------------------ Schilder, Gleis, Bahnsteigkante
    k.hotspot('hs-put', quader(-4.7, 2.95, -5.35, -3.3, 3.45, -5.25), [-4, -2.5]);
    k.hotspot('hs-put', quader(18.6, -1.3, -9.6, 60, -0.95, -6.0), [-4, -2.5]);
    k.hotspot('hs-put', quader(-60, -1.3, -9.6, -25.6, -0.95, -6.0), [-4, -2.5]);
    const putBild = k.bild('vok-put', 256, 96, (c) => {
        c.fillStyle = '#2b5fa8'; c.fillRect(0, 0, 256, 96);                    // blauer Rand
        c.fillStyle = '#ffffff'; c.fillRect(8, 8, 240, 80);                    // weißes Feld
        c.fillStyle = '#2b5fa8'; c.font = '800 52px Manrope'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('1 ПУТЬ', 128, 50);
    });
    wandschild(putBild, 1.4, 0.5, -4.0, 3.2, -5.3, 0, true);
    wandschild(putBild, 1.4, 0.5, -4.0, 3.2, -5.3, Math.PI, true);
    const platzBild = tafel('ПЛАТФОРМА 1', '#2b5fa8', 1.8, 0.5, 96);
    wandschild(platzBild, 1.8, 0.5, 9, 3.2, -3.0, 0);
    wandschild(platzBild, 1.8, 0.5, 9, 3.2, -3.0, Math.PI);
    // Das Hängeschild ist die erste Fläche des Wortes «Bahnsteig» – es trägt den Pfeil, daher zuerst angemeldet
    k.hotspot('hs-platforma', quader(8.1, 2.95, -3.05, 9.9, 3.45, -2.95), [9, -0.6]);
    k.hotspot('hs-platforma', quader(PX1, GLEIS_Y, -6.0, PX2, 0.02, -5.5));

    // ------------------------------------------------------------------ Wagen (Kasten, Bogen, Schürze, Streifen, Fenster, Drehgestelle)
    function wagenKasten(x1, x2) {
        const L = x2 - x1, xc = (x1 + x2) / 2;
        kiste(L, WHOCH, WB, gruen, xc, WBODEN, WZ);
        kiste(L - 0.2, 0.45, WB + 0.06, schuerze, xc, 0, WZ);                  // dunkle Schürze unter dem Kasten
        const bogen = new THREE.CylinderGeometry(WB / 2, WB / 2, L, 12, 1, true, 0, Math.PI);
        bogen.rotateZ(Math.PI / 2); bogen.scale(1, 0.387, 1);                  // flacher Bogen, 0,6 hoch
        netz(bogen, grau, xc, WBODEN + WHOCH, WZ);
        return xc;
    }
    function fensterReihe(xs, ohne, statt) {                                   // Fenster zum Bahnsteig: dunkle Scheiben, helle Vorhänge
        xs.forEach(xc => {
            kiste(0.8, 1.0, 0.012, scheibe, xc, 1.2, ZS + 0.006);
            if (!ohne.includes(xc)) [-0.34, 0.34].forEach(d => kiste(0.12, 1.0, 0.02, vorhang, xc + d, 1.2, ZS + 0.01));
            k.zone('okno', quader(xc - 0.4, 1.2, ZS, xc + 0.4, 2.2, ZS + 0.05), { statt });
        });
    }
    function drehgestell(bx, zc, statt) {
        kiste(1.5, 0.2, 1.9, dunkel, bx, -0.28, zc);
        [-0.6, 0.6].forEach(ax => [-0.76, 0.76].forEach(dz => {
            const rad = new THREE.CylinderGeometry(0.4, 0.4, 0.12, 12);
            rad.rotateX(Math.PI / 2);
            netz(rad, gummi, bx + ax, -0.55, zc + dz);
        }));
        k.zone('koleso', quader(bx - 0.95, -0.96, zc - 0.92, bx + 0.95, -0.14, zc + 0.92), { statt });
    }
    // Nummernschild: weißes Feld, dunkelgrüne Ziffer, Unterkante y 2,3
    const nummerBild = (n) => k.bild('vok-nr-' + n, 128, 128, (c) => {
        c.fillStyle = '#ffffff'; c.fillRect(0, 0, 128, 128);
        c.fillStyle = '#1f4e47'; c.font = '800 104px Manrope'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(n, 64, 70);
    });
    function wagen(w, nummer, nummerX, fenster, ohne) {
        const { x1, x2 } = w;
        wagenKasten(x1, x2);
        const streifen = w.tuer !== undefined ? [[x1 + 0.05, w.tuer - 0.5], [w.tuer + 0.5, x2 - 0.05]] : [[x1 + 0.05, x2 - 0.05]];
        streifen.forEach(([a, b]) => {
            kiste(b - a, 0.2, 0.02, zugGelb, (a + b) / 2, 1.0, ZS + 0.01);
            kiste(b - a, 0.2, 0.02, zugGelb, (a + b) / 2, 1.0, ZN - 0.01);
        });
        fensterReihe(fenster, ohne, 'hs-vagon');
        if (w.tuer !== undefined) {
            const t = w.tuer;
            kiste(0.9, 2.0, 0.008, innenBeige, t, 0.1, ZS + 0.004);            // Innenwand hinter der Öffnung, hellbeige
            kiste(0.9, 0.03, 0.4, innenBeige, t, 0.1, ZS + 0.2);               // heller Boden innen
            kiste(0.9, 0.1, 0.2, dunkel, t, 0, ZS + 0.5);                      // Trittstufe
            kiste(0.04, 1.8, 0.04, silber, t + 0.4, 0.2, ZS + 0.12);           // Haltestange
            kiste(0.08, 2.0, 0.04, gruen, t - 0.52, 0.1, ZS + 0.02);           // Türflügel daneben
            k.zone('dver', quader(t - 0.45, 0.1, ZS, t + 0.45, 2.1, ZS + 0.05), { statt: 'hs-vagon' });
        }
        wandschild(nummerBild(nummer), 0.5, 0.5, nummerX, 2.55, ZS + 0.01, 0);  // Unterkante y 2,3
        k.zone('nomer', quader(nummerX - 0.25, 2.3, ZS, nummerX + 0.25, 2.8, ZS + 0.05), { statt: 'hs-vagon' });
        [w.x1 + 2.2, w.x2 - 2.2].forEach(bx => drehgestell(bx, WZ, 'hs-vagon'));
        k.hotspot('hs-vagon', quader(x1, WBODEN, ZN, x2, 3.5, ZS), [-2.5, -3.0], ['hs-poezd']);
    }
    // Wagen 7: offene Tür bei x = 1,5; Wagen 8 (westlich, Tür geschlossen)
    wagen(WAGEN, '7', 0.8, [-7.9, -6.3, -4.7, -3.1, -1.5, 0.1, 3.3, 4.9], [-1.5]);
    wagen(WAGEN2, '8', -11.5, [-24.8, -23.2, -21.6, -20.0, -18.4, -16.8, -15.2, -13.6], []);
    kiste(0.6, 0.5, 0.5, dunkel, -9.3, 0.9, WZ);                               // Kupplung
    k.hotspot('hs-vagon', quader(-9.6, 0.4, WZ - 0.25, -9.0, 1.4, WZ + 0.25), [-2.5, -3.0], ['hs-poezd']);

    // Tischchen mit Teeglas (im Glashalter) am Fenster bei x = −1,5, nach außen ragend bis z = −6,05
    {
        const tx = -1.5, tz = ZS + 0.075;
        kiste(0.5, 0.03, 0.15, holz, tx, 0.97, tz);
        ohneSchatten(netz(new THREE.CylinderGeometry(0.045, 0.045, 0.11, 12, 1, true), silber, tx, 1.055, tz));
        zylinder(0.036, 0.16, tee, tx, 1.0, tz, 12, 0.034);
        netz(new THREE.TorusGeometry(0.035, 0.007, 6, 10, Math.PI), silber, tx + 0.045, 1.07, tz).rotation.z = -Math.PI / 2;
        k.hotspot('hs-podstakannik', quader(tx - 0.25, 0.95, ZS, tx + 0.25, 1.4, -6.05), [-1.5, -5.0]);
    }

    // ------------------------------------------------------------------ Lokomotive (rot), Spitze nach Osten
    const profil = new THREE.Shape();
    profil.moveTo(LOK.x1, 0.1); profil.lineTo(17.0, 0.1); profil.lineTo(LOK.x2, 0.5); profil.lineTo(LOK.x2, 2.4);
    profil.lineTo(17.0, 3.3); profil.lineTo(LOK.x1, 3.3); profil.closePath();
    const lokKoerper = new THREE.ExtrudeGeometry(profil, { depth: WB, bevelEnabled: false });
    lokKoerper.translate(0, 0, -WB / 2);
    netz(lokKoerper, rot, 0, 0, WZ);
    kiste(11.0, 0.4, WB + 0.06, schuerze, 13.1, 0.1, WZ);                      // dunkle Schürze unten
    kiste(9.2, 0.2, 0.02, hellgrau, 12.4, 1.0, WZ + WB / 2 + 0.01);            // heller Zierstreifen beiderseits
    kiste(9.2, 0.2, 0.02, hellgrau, 12.4, 1.0, WZ - WB / 2 - 0.01);
    // Bahnsteigseite (z = −6,2): zwei Führerstand-Seitenfenster, Lüftungsgitter, Führerstandstür
    [8.6, 17.0].forEach(x => {
        kiste(0.9, 0.7, 0.02, blauFenster, x, 2.0, ZS + 0.015);
        k.zone('okno', quader(x - 0.45, 2.0, ZS, x + 0.45, 2.7, ZS + 0.05), { statt: 'hs-poezd' });
    });
    [10.0, 11.8, 13.6, 14.9].forEach(x => kiste(1.2, 0.6, 0.02, gitter, x, 2.0, ZS + 0.015));
    kiste(0.7, 1.9, 0.02, tuerRot, 16.0, 0.5, ZS + 0.015);
    kiste(0.5, 0.03, 0.03, silber, 16.0, 1.5, ZS + 0.04);                       // Griffstange
    // Stirnseite Osten (x = 18,6): Frontscheibe oben, zwei Scheinwerfer unten, einer oben, Puffer, Schild
    kiste(0.03, 0.7, 1.4, scheibe, LOK.x2, 1.2, WZ);
    [-0.7, 0.7].forEach(d => { const l = ohneSchatten(netz(new THREE.CylinderGeometry(0.16, 0.16, 0.03, 12), lampe, LOK.x2 + 0.02, 0.95, WZ + d)); l.rotation.z = Math.PI / 2; });
    { const l = ohneSchatten(netz(new THREE.CylinderGeometry(0.16, 0.16, 0.03, 12), lampe, LOK.x2 + 0.02, 2.2, WZ)); l.rotation.z = Math.PI / 2; }
    [-1.0, 1.0].forEach(d => { const p = netz(new THREE.CylinderGeometry(0.07, 0.07, 0.25, 8), dunkel, LOK.x2 + 0.12, 0.45, WZ + d); p.rotation.z = Math.PI / 2; });
    wandschild(tafel('ЧС2-104', '#1d3557', 0.7, 0.22, 96, '#f2c14e'), 0.7, 0.22, LOK.x2 + 0.01, 0.62, WZ, Math.PI / 2);
    k.zone('okno', quader(LOK.x2 - 0.02, 1.2, WZ - 0.7, LOK.x2 + 0.08, 1.9, WZ + 0.7), { statt: 'hs-poezd' });
    // Dach: zwei Stromabnehmer, flache Aufbauten
    [10.0, 14.5].forEach(sx => {
        kiste(0.9, 0.1, 0.9, dunkel, sx, 3.3, WZ);
        [-0.35, 0.35].forEach(d => kiste(0.05, 0.9, 0.05, dunkel, sx + d, 3.4, WZ));
        kiste(0.12, 0.05, 1.5, schwarz, sx, 4.3, WZ);
    });
    kiste(1.4, 0.12, 2.2, hellgrau, 8.6, 3.3, WZ);
    kiste(1.4, 0.12, 2.2, hellgrau, 16.8, 3.3, WZ);
    kiste(0.6, 0.5, 0.5, dunkel, 7.3, 0.9, WZ);                                // Kupplung zu Wagen 7
    k.hotspot('hs-poezd', quader(LOK.x1, 0.1, WZ - WB / 2, LOK.x2, 4.4, WZ + WB / 2), [5.5, -1.2]);
    k.hotspot('hs-poezd', quader(7.0, 0.4, WZ - 0.25, 7.6, 1.4, WZ + 0.25));
    // Drei Radsätze je Seite, sichtbar unter dem Kasten
    {
        const zone = quader(8.2, -0.96, WZ - 0.9, 17.0, 0.1, WZ + 0.9);
        [9.0, 12.6, 16.2].forEach(bx => {
            kiste(0.3, 0.1, WB - 0.2, dunkel, bx, -0.5, WZ);                   // Achse
            [-0.76, 0.76].forEach(dz => {
                const rad = new THREE.CylinderGeometry(0.55, 0.55, 0.12, 12);
                rad.rotateX(Math.PI / 2);
                netz(rad, gummi, bx, -0.4, WZ + dz);
            });
        });
        k.zone('koleso', zone, { statt: 'hs-poezd' });
    }

    // ------------------------------------------------------------------ Schaffnerin am Wagen 7 (schaut zum Tor)
    const schaffnerin = mensch({ x: 2.7, z: -5.2, ry: 0, frau: true, oben: 0x1d3557, hose: 0x1d3557, haar: 0x3a2418, brauen: '#3a2418', halstuch: 0xc8553d, kappe: { farbe: 0x1d3557, band: 0xc8553d }, schulter: 0xd6a446, arme: 'vor' });
    k.hotspot('hs-provodnitsa', quader(2.2, 0, -5.5, 3.2, 1.95, -4.9), [1.2, -2.6]);
    k.hindernis(2.2, -5.5, 3.2, -4.9);

    // ------------------------------------------------------------------ Wartende, Bänke, Gepäck
    const mann = mensch({ x: -13.0, z: -3.6, ry: Math.PI, oben: 0x5f7a8a, hose: 0x2f3a46, haar: 0x3a2a1e, brauen: '#3a2a1e', arme: 'unten' });
    k.hotspot('hs-passazhir', quader(-13.35, 0, -3.95, -12.65, 1.85, -3.25));  // erste Fläche liegt in der Halle
    k.hindernis(-13.35, -3.95, -12.65, -3.25);
    const kofferMann = koffer('#b03a48', -11.6, -3.4, 0.2);
    k.zone('chemodan', kofferMann); hinder(kofferMann);
    const frau = mensch({ x: 10.0, z: -1.3, ry: Math.PI, frau: true, sitzt: true, beine: true, oben: 0xb5485a, hose: 0x3d3f47, haar: 0x8a5a32, brauen: '#8a5a32', arme: 'unten' });
    k.zone('passazhirka', quader(9.72, 0.3, -1.92, 10.28, 1.42, -1.02));
    k.hindernis(9.7, -1.92, 10.3, -1.0);
    const bank1 = holzbank(-11, -1.3, 2.4, 0);
    k.hotspot('hs-skameyka', bank1); hinder(bank1);                            // erste Fläche liegt in der Halle
    const bank2 = holzbank(10, -1.3, 2.4, 0);
    k.hotspot('hs-skameyka', bank2); hinder(bank2);
    kiste(0.5, 0.3, 0.22, stoff(0x2c3e50, 0.75), 11.7, 0, -1.6);               // Tasche neben der Frau
    k.zone('sumka', quader(11.45, 0, -1.71, 11.95, 0.32, -1.49));
    k.hindernis(11.45, -1.71, 11.95, -1.49);
    const KX = 15.6, KZ = -2.4;                                                // Gepäckkarren mit zwei Koffern
    kiste(1.4, 0.06, 0.8, stahl, KX, 0.2, KZ);
    [-0.6, 0.6].forEach(dx => [-0.35, 0.35].forEach(dz => { const r = netz(new THREE.CylinderGeometry(0.08, 0.08, 0.05, 10), gummi, KX + dx, 0.08, KZ + dz); r.rotation.z = Math.PI / 2; }));
    kiste(0.5, 0.45, 0.25, stoff(0x3a6fa8, 0.42), KX - 0.3, 0.26, KZ);
    kiste(0.4, 0.36, 0.22, stoff(0xb03a48, 0.42), KX + 0.25, 0.26, KZ + 0.05);
    kiste(0.04, 0.85, 0.04, silber, KX - 0.7, 0.2, KZ);
    kiste(0.04, 0.04, 0.6, silber, KX - 0.7, 1.05, KZ);
    k.zone('telezhka', quader(KX - 0.75, 0, KZ - 0.45, KX + 0.75, 1.1, KZ + 0.45));
    k.hindernis(KX - 0.75, KZ - 0.45, KX + 0.75, KZ + 0.45);
    const abfall = urne(-15.5, -1.0);
    k.zone('urna', abfall); hinder(abfall);
    [-11, 5].forEach(x => k.zone('gromkogovoritel', lautsprecher(x, 3.6, -3.2, 0)));
    [[15.2, -3.6], [16.2, -4.4], [14.4, -4.9]].forEach(([x, z]) => {           // Tauben
        netz(new THREE.SphereGeometry(0.1, 10, 8), taube, x, 0.08, z).scale.set(1, 0.75, 1.5);
        netz(new THREE.SphereGeometry(0.05, 8, 6), taube, x, 0.14, z + 0.13);
        k.zone('golub', quader(x - 0.15, 0, z - 0.15, x + 0.15, 0.2, z + 0.15));
    });

    // ------------------------------------------------------------------ Signal (светофо́р) am Ostende
    zylinder(0.07, 3.6, stahl, 21.2, -1.1, -5.0, 10);
    kiste(0.3, 1.0, 0.45, schwarz, 21.2, 2.6, -5.0);
    ohneSchatten(netz(new THREE.SphereGeometry(0.1, 10, 8), rotLampe, 21.2, 3.3, -4.74));
    ohneSchatten(netz(new THREE.SphereGeometry(0.1, 10, 8), gruenLampe, 21.2, 2.9, -4.74));
    k.hotspot('hs-svetofor', quader(20.9, -1.1, -5.25, 21.5, 3.7, -4.75), [17.5, -3]);

    // ------------------------------------------------------------------ Himmel rundum, Klickflächen draußen
    const himmelBild = k.bild('vok-himmel', 2048, 512, (c) => {
        const g = c.createLinearGradient(0, 0, 0, 512);
        g.addColorStop(0, '#5a9fd6'); g.addColorStop(0.6, '#b4d9ec'); g.addColorStop(1, '#eef3ee');
        c.fillStyle = g; c.fillRect(0, 0, 2048, 512);
        for (let i = 0; i < 22; i++) {
            const x = (i * 397) % 2048, y = 60 + (i * 89) % 220, b = 80 + (i * 61) % 110;
            c.fillStyle = `rgba(255,255,255,${0.5 + (i % 4) * 0.1})`;
            for (let j = 0; j < 5; j++) { c.beginPath(); c.ellipse(x + (j - 2) * b * 0.36, y + (j % 2) * 8, b * 0.42, 14 + (j % 3) * 7, 0, 0, 7); c.fill(); }
        }
        c.fillStyle = '#6f8f7a'; c.beginPath(); c.moveTo(0, 512);
        for (let x = 0; x <= 2048; x += 16) c.lineTo(x, 470 - Math.sin(x * 0.017) * 5 - ((x * 7) % 13) * 0.6);
        c.lineTo(2048, 512); c.fill();
        // Bäume am Horizont
        for (let i = 0; i < 60; i++) {
            const x = (i * 36 + (i * 17) % 19) % 2048, r = 12 + (i * 13) % 10;
            c.fillStyle = i % 2 ? '#4f7a5a' : '#5e8a66';
            c.beginPath(); c.arc(x, 476 - r * 0.6, r, 0, 7); c.fill();
            c.fillRect(x - 2, 476 - r * 0.6, 4, r * 0.6 + 2);
        }
        // Stadt: Wohnblöcke mit Fenstern, Türme
        const bloecke = [[60, 150, 70], [250, 110, 96], [420, 170, 58], [640, 120, 110], [800, 150, 64], [990, 100, 124], [1140, 200, 72], [1390, 130, 102], [1560, 170, 60], [1780, 120, 118], [1940, 110, 80]];
        bloecke.forEach(([x, w, hh]) => {
            c.fillStyle = '#a9a295'; c.fillRect(x, 478 - hh, w, hh);
            c.fillStyle = '#c9c2b6'; c.fillRect(x, 478 - hh, w, 3);
            c.fillStyle = '#e4dccd';
            for (let wx = x + 10; wx < x + w - 10; wx += 16) for (let wy = 478 - hh + 12; wy < 468; wy += 18) c.fillRect(wx, wy, 7, 9);
        });
        c.fillStyle = '#8f949a'; c.fillRect(1020, 300, 14, 178); c.beginPath(); c.moveTo(1008, 300); c.lineTo(1027, 262); c.lineTo(1046, 300); c.fill();
        c.fillStyle = '#9ba2a0'; c.fillRect(0, 478, 2048, 34);
    }, { aniso: 4 });
    const himmel = netz(new THREE.CylinderGeometry(70, 70, 70, 64, 1, true), new THREE.MeshBasicMaterial({ map: himmelBild, side: THREE.BackSide }), 0, 25, -6);
    himmel.castShadow = false; himmel.receiveShadow = false;
    // Himmel: große Quader weit weg (Norden, Westen, Osten, Süden über der Halle, oben)
    k.zone('nebo', quader(-90, -5, -75, 90, 80, -70));
    k.zone('nebo', quader(-90, -5, -70, -70, 80, 35));
    k.zone('nebo', quader(70, -5, -70, 90, 80, 35));
    k.zone('nebo', quader(-70, 1.6, -0.3, -12.6, 80, 35));
    k.zone('nebo', quader(12.6, 1.6, -0.3, 70, 80, 35));
    k.zone('nebo', quader(-12.6, 7, -0.3, 12.6, 80, 35));
    k.zone('nebo', quader(-90, 60, -75, 90, 62, 35));
    // Gelände und Schotter bis zum Horizont; Gleis 2 mit Schienen
    k.zone('relsy', quader(-90, -3, -75, 90, -1.12, 35));
    k.zone('relsy', quader(-60, -1.12, -14, 60, -0.9, -10));
    k.zone('relsy', quader(-90, -1.12, -0.3, -12.6, 0, 35));
    k.zone('relsy', quader(12.6, -1.12, -0.3, 90, 0, 35));

    // ------------------------------------------------------------------ Gehen
    [-18, -14, -10, -6, -2, 2, 6, 14, 18].forEach(x => k.wegpunkt(x, -1.7));
    [-18, -14, -10, -6, -2, 2, 6, 10, 14, 18].forEach(x => k.wegpunkt(x, -4.6));

    // ------------------------------------------------------------------ Einsteigen (Modul `poezd`)
    // Knopf unten Mitte, solange man beim Entdecken oder in der Stufe „Im Zug“ näher als 4 m an der offenen Tür von Wagen 7 (x 1,5, z ≈ −6) steht.
    // Er erscheint nur, wenn es das Modul gibt; Klick → Zug von innen. Läuft über das jedesBild/stufe/ende dieses Bauplans.
    const einsteigen = (() => {
        const G = k.G;
        if (!G || !G.module || !G.module.some(m => m.id === 'poezd')) return null;
        const knopf = document.createElement('button');
        knopf.type = 'button';
        knopf.className = 'r3-einsteigen';
        knopf.hidden = true;
        knopf.title = 'In den Zug einsteigen';
        knopf.innerHTML = '🚆 Einsteigen – <span class="ru">в ваго́н</span>';
        knopf.addEventListener('click', () => {
            knopf.hidden = true; knopf.blur();
            G.oeffneModul('poezd', 'Я сажу́сь в по́езд.', 'Ich steige in den Zug.');
        });
        k.huelle.appendChild(knopf);
        return knopf;
    })();
    let aktStufe = '', letzterStand = null;
    function zeigeEinsteigen() {
        if (!einsteigen) return;
        const nah = !!letzterStand && (aktStufe === 'entdecken' || aktStufe === 'zug') && Math.hypot(letzterStand.x - 1.5, letzterStand.z + 6) < 4;
        if (einsteigen.hidden === nah) einsteigen.hidden = !nah;
    }

    return {
        leute: [schaffnerin, mann, frau],
        figuren: { provodnitsa: schaffnerin.kopfPunkt },
        orte: [
            { ru: 'Платфо́рма', de: 'Bahnsteig', x: 6, z: -2.4, dreh: 0, neig: 0.02 },
            { ru: 'По́езд', de: 'Zug', x: 2.0, z: -3.0, dreh: blick(2.0, -3.0, 1.5, -6.2), neig: -0.03 },
        ],
        stufen: {
            zug: { x: 2.0, z: -3.0, dreh: blick(2.0, -3.0, 2.7, -5.2), neig: -0.03 },
            wege: { x: -6, z: -2.2, dreh: -Math.PI / 2 - 0.5, neig: 0 },
        },
        jedesBild(dt, zeit, s) { letzterStand = s; zeigeEinsteigen(); },
        stufe(name) { aktStufe = name; zeigeEinsteigen(); },
        ende() { if (einsteigen) einsteigen.remove(); },
    };
}
