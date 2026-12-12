// Flughafen in 3D – die Ankunftshalle: Wände, Fensterfront mit Rollfeld, Aufstellung, Klickflächen der 18 Wörter, Wege.
// Blick von oben: Norden = −z. Man kommt im Westen an und geht nach Osten: Passkontrolle (zwei Kabinen, dazwischen
// die Spur), dann die Halle mit dem Gepäckband und der Anzeigetafel, im Norden die Fensterfront mit dem Flugzeug,
// an der Südwand die Gepäckermittlung, im Osten der Zoll und dahinter der Ausgang.
// Westlich der Passkontrolle, durch eine Öffnung in der Wand, liegt der Abflugbereich (raum3d_abflug.js): Gates,
// Abflugtafel, Wartende, Lautsprecher-Durchsagen. Boden, Decke, Himmel und Schatten gehen über beide Hallen.
// Regel für das Gepäck: Koffer, Tasche und Rucksack sind Wörter der Stufen UND Gepäck. Deshalb zählt beim
// Hören & Zeigen jedes Stück für beides (vierter Wert von k.hotspot: „auch“).
// Regel für das Drumherum: Alles im Raum lässt sich antippen und hat einen Namen – Boden, Wände, Decke, Lampen,
// Fenster, Schilder, Möbel. Die Wörter stehen in werkzeuge/aeroport_inhalt.py (U → inhalt.umgebung), hier
// stehen nur die Flächen: k.zone('<id>', quader). Durchsichtiges (Fenster, Glas) lässt Wörter dahinter vor.

import { leute } from '/static/raum3d_leute.js';
import { dinge } from './raum3d_dinge.js';
import { abflug, XA } from './raum3d_abflug.js';

const X1 = -14, X2 = 14, Z1 = -8, Z2 = 8, H = 5.2;
const FENSTER = { x1: -7, x2: 9, y1: 0.5, y2: 4.4 };       // Fensterfront in der Nordwand
const KONTROLLE = -8;                                      // x der Passkontrolle
const ZOLL = 10;                                           // x der Zollwand
const BLAU = '#2b6f9e';

export default function (k) {
    const { THREE, kiste, zylinder, netz, stoff, quader } = k;
    const { mensch, schaut } = leute(k), D = dinge(k), S = D.stoffe;
    k.grenzen(XA, Z1, X2, Z2);
    const BX = (XA + X2) / 2, BW = X2 - XA;                 // Mitte und Breite von Boden und Decke (beide Hallen)
    k.szene.background = new THREE.Color(0xbfdcec);

    const weiss = stoff(0xf1efe9, 0.85), hellgrau = stoff(0xcfd2d6, 0.5, 0.1), alu = stoff(0xb9bdc2, 0.35, 0.9), kabine = stoff(0x33485e, 0.55), stein = stoff(0xe4e1da, 0.5);
    const glas = new THREE.MeshStandardMaterial({ color: 0xeaf6fa, transparent: true, opacity: 0.2, roughness: 0.04, metalness: 0.1, depthWrite: false });
    const scheibe = (w, h, d, x, y, z) => { const n = netz(new THREE.BoxGeometry(w, h, d), glas, x, y + h / 2, z); n.castShadow = false; return n; };
    const ohneSchatten = (n) => { n.castShadow = false; return n; };

    // ------------------------------------------------------------------ Boden, Wände, Decke
    const bodenBild = k.bild('aer-boden', 512, 512, (c) => {
        const toene = ['#dcd9d2', '#d6d3cb', '#dfdcd6', '#d9d6cf'];
        for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { c.fillStyle = toene[i * 2 + j]; c.fillRect(i * 256, j * 256, 256, 256); }
        for (let i = 0; i < 2200; i++) {
            c.globalAlpha = 0.08 + Math.random() * 0.2;
            c.fillStyle = ['#b9b5aa', '#f0eee8', '#a9a497', '#c9c5ba'][i % 4];
            c.beginPath(); c.arc(Math.random() * 512, Math.random() * 512, 0.6 + Math.random() * 2.4, 0, 7); c.fill();
        }
        c.globalAlpha = 1; c.fillStyle = '#93908a';
        [0, 256].forEach(p => { c.fillRect(p - 1.5, 0, 3, 512); c.fillRect(0, p - 1.5, 512, 3); });
        c.fillRect(510.5, 0, 1.5, 512); c.fillRect(0, 510.5, 512, 1.5);
    }, { kacheln: [BW / 1.6, (Z2 - Z1) / 1.6], aniso: 16 });
    const boden = new THREE.Mesh(new THREE.PlaneGeometry(BW, Z2 - Z1), new THREE.MeshStandardMaterial({ map: bodenBild, roughness: 0.5, envMapIntensity: 0.6 }));
    boden.position.x = BX; boden.rotation.x = -Math.PI / 2; boden.receiveShadow = true; boden.userData.einzeln = true;
    k.szene.add(boden);
    k.spiegelBoden(boden, 0.55);

    // Wand: Sockelleiste, helle Fläche, oben ein blaues Band
    const wandBild = k.bild('aer-wand', 32, 512, (c) => {
        const y = (h) => 512 - h / H * 512;
        c.fillStyle = '#f1efe9'; c.fillRect(0, 0, 32, 512);
        c.fillStyle = BLAU; c.fillRect(0, y(4.62), 32, y(4.5) - y(4.62));
        c.fillStyle = '#e4e1da'; c.fillRect(0, y(4.5), 32, 5);
        c.fillStyle = '#8f949a'; c.fillRect(0, y(0.14), 32, 512 - y(0.14));
    }, { kacheln: [1, 1] });
    const wandMat = new THREE.MeshStandardMaterial({ map: wandBild, roughness: 0.92 });
    // Wandstück von a nach b (am Boden), von y1 bis y2; sichtbar von rechts der Laufrichtung a → b
    function wand(ax, az, bx, bz, y1 = 0, y2 = H) {
        const l = Math.hypot(bx - ax, bz - az);
        const g = new THREE.PlaneGeometry(l, y2 - y1);
        const uv = g.attributes.uv;
        for (let i = 0; i < uv.count; i++) uv.setY(i, (y1 + uv.getY(i) * (y2 - y1)) / H);
        const n = netz(g, wandMat, (ax + bx) / 2, (y1 + y2) / 2, (az + bz) / 2);
        n.rotation.y = Math.atan2(-(bz - az), bx - ax);
        n.castShadow = false;
        return n;
    }
    const F = FENSTER, TUER = 2.7, TZ = 1.6;
    wand(X1, Z1, F.x1, Z1); wand(F.x1, Z1, F.x2, Z1, 0, F.y1); wand(F.x1, Z1, F.x2, Z1, F.y2, H); wand(F.x2, Z1, X2, Z1);     // Norden
    wand(X2, Z1, X2, -TZ); wand(X2, -TZ, X2, TZ, TUER, H); wand(X2, TZ, X2, Z2);                                              // Osten mit Ausgang
    wand(X2, Z2, X1, Z2);                                                                                                     // Süden
    // Westen: die Trennwand zum Abflug mit Öffnung baut raum3d_abflug.js
    // Die Wände sind Klickflächen («стена́») und verdecken zugleich, was dahinter liegt (das Flugzeug hinter der Nordwand)
    [quader(X1, 0, Z1 - 0.3, F.x1, H, Z1), quader(F.x2, 0, Z1 - 0.3, X2, H, Z1), quader(F.x1, 0, Z1 - 0.3, F.x2, F.y1 - 0.06, Z1), quader(F.x1, F.y2, Z1 - 0.3, F.x2, H, Z1),
        quader(X2, 0, Z1, X2 + 0.3, H, -TZ), quader(X2, 0, TZ, X2 + 0.3, H, Z2), quader(X2, TUER, -TZ, X2 + 0.3, H, TZ),
        quader(X1, 0, Z2, X2, H, Z2 + 0.3)].forEach(b => k.zone('stena', b));
    // Fenster: durchsichtig – das Flugzeug dahinter geht vor, sonst heißt die Fläche «окно́»
    k.zone('okno', quader(F.x1, F.y1 - 0.06, Z1 - 0.3, F.x2, F.y2, Z1 + 0.3), { durch: 80 });

    // Fensterfront: Pfosten und Riegel (ohne Scheibe – große durchsichtige Flächen kosten Bildrate)
    for (let x = F.x1; x <= F.x2 + 0.01; x += 2) ohneSchatten(kiste(0.1, F.y2 - F.y1, 0.18, alu, x, F.y1, Z1 + 0.02));
    [F.y1, 2.5, F.y2 - 0.08].forEach(y => ohneSchatten(kiste(F.x2 - F.x1, 0.08, 0.18, alu, (F.x1 + F.x2) / 2, y, Z1 + 0.02)));
    ohneSchatten(kiste(F.x2 - F.x1, 0.05, 0.34, stein, (F.x1 + F.x2) / 2, F.y1 - 0.05, Z1 + 0.15));

    // Draußen: Rollfeld, Himmel rundum, das Flugzeug
    const Y0 = -0.3;
    const betonBild = k.bild('aer-beton', 256, 256, (c) => {
        c.fillStyle = '#a3a7a8'; c.fillRect(0, 0, 256, 256);
        for (let i = 0; i < 900; i++) { c.globalAlpha = 0.1 + Math.random() * 0.2; c.fillStyle = i % 2 ? '#8d9192' : '#b6babb'; c.fillRect(Math.random() * 256, Math.random() * 256, 2 + Math.random() * 5, 1.5); }
        c.globalAlpha = 1; c.strokeStyle = '#7f8384'; c.lineWidth = 3; c.strokeRect(0, 0, 256, 256);
    }, { kacheln: [170 / 6, 72 / 6] });
    const feld = netz(new THREE.PlaneGeometry(170, 72), new THREE.MeshStandardMaterial({ map: betonBild, roughness: 0.95 }), -14, Y0, Z1 - 36);
    feld.rotation.x = -Math.PI / 2; feld.castShadow = false;
    const gelb = stoff(0xe9b92a, 0.7);
    ohneSchatten(kiste(130, 0.012, 0.3, gelb, 1, Y0, -19.5));
    ohneSchatten(kiste(0.3, 0.012, 22, gelb, 11.5, Y0, -30));
    const himmelBild = k.bild('aer-himmel', 2048, 512, (c) => {
        const g = c.createLinearGradient(0, 0, 0, 512);
        g.addColorStop(0, '#5fa3d6'); g.addColorStop(0.55, '#a9d2ea'); g.addColorStop(0.9, '#e2f0f5'); g.addColorStop(1, '#eef3ee');
        c.fillStyle = g; c.fillRect(0, 0, 2048, 512);
        // Wolken
        for (let i = 0; i < 26; i++) {
            const x = (i * 331) % 2048, y = 70 + (i * 97) % 260, b = 70 + (i * 53) % 110;
            c.fillStyle = `rgba(255,255,255,${0.5 + (i % 4) * 0.1})`;
            for (let j = 0; j < 5; j++) { c.beginPath(); c.ellipse(x + (j - 2) * b * 0.36, y + (j % 2) * 8, b * 0.42, 14 + (j % 3) * 7, 0, 0, 7); c.fill(); }
        }
        // Horizont: Wald, Hallen, ein Tower
        c.fillStyle = '#6f8f7a'; c.beginPath(); c.moveTo(0, 512);
        for (let x = 0; x <= 2048; x += 16) c.lineTo(x, 462 - Math.sin(x * 0.021) * 6 - Math.sin(x * 0.13) * 4 - ((x * 7) % 9));
        c.lineTo(2048, 512); c.fill();
        [[220, 150, 26, '#c9ccd0'], [640, 220, 20, '#b9bdc2'], [1180, 180, 30, '#d3d6d9'], [1620, 240, 22, '#bfc3c7']].forEach(([x, w, h, f]) => { c.fillStyle = f; c.fillRect(x, 478 - h, w, h); c.fillStyle = '#8f949a'; c.fillRect(x, 478 - h, w, 3); });
        c.fillStyle = '#c9ccd0'; c.fillRect(980, 400, 12, 78); c.fillStyle = '#2c3e50'; c.fillRect(968, 388, 36, 16);
        c.fillStyle = '#9ba2a0'; c.fillRect(0, 478, 2048, 34);
    }, { aniso: 4 });
    // Himmel rundum: Mitte zwischen beiden Hallen, groß genug für das zweite Flugzeug am Gate
    const himmel = new THREE.CylinderGeometry(72, 72, 50, 56, 1, true, Math.PI * 0.45, Math.PI * 1.1);
    const hm = netz(himmel, new THREE.MeshBasicMaterial({ map: himmelBild, side: THREE.BackSide, color: new THREE.Color(1.12, 1.12, 1.12) }), -9, Y0 + 25, Z1);
    hm.castShadow = false; hm.receiveShadow = false;
    const flieger = D.flugzeug(1.5, -30, Y0);
    flieger.forEach((b, i) => k.hotspot('hs-samolyot', b, i ? undefined : [1.5, -6.4]));

    // Decke mit Lichtbändern
    const deckeBild = k.bild('aer-decke', 128, 128, (c) => {
        c.fillStyle = '#e6e7e6'; c.fillRect(0, 0, 128, 128);
        c.fillStyle = '#d2d4d4'; for (let y = 0; y < 128; y += 16) c.fillRect(0, y, 128, 2);
        c.fillStyle = '#f6f6f4'; for (let y = 3; y < 128; y += 16) c.fillRect(0, y, 128, 1.5);
    }, { kacheln: [BW / 1.6, (Z2 - Z1) / 1.6] });
    const decke = netz(new THREE.PlaneGeometry(BW, Z2 - Z1), new THREE.MeshStandardMaterial({ map: deckeBild, roughness: 0.95 }), BX, H, 0);
    decke.rotation.x = Math.PI / 2; decke.castShadow = false;
    const lichtfeld = new THREE.MeshBasicMaterial({ color: new THREE.Color(7.0, 7.0, 6.8) });
    k.zone('potolok', quader(XA, H, Z1, X2, H + 0.3, Z2));
    for (let x = XA + 2; x <= 12.1; x += 4) for (let z = -6; z <= 6.1; z += 3) {
        const p = netz(new THREE.BoxGeometry(2.6, 0.012, 0.3), lichtfeld, x, H - 0.008, z); p.castShadow = false; p.receiveShadow = false;
        k.zone('lampa', quader(x - 1.36, H - 0.07, z - 0.24, x + 1.36, H, z + 0.24));      // etwas größer als das Lichtband: von unten sieht man es flach
    }

    const sonne = new THREE.DirectionalLight(0xfff6ea, 1.3);
    // Schatten über beide Hallen: Licht und Ziel um die Mitte verschoben (gleiche Richtung wie zuvor).
    // Die Schatten werden nur einmal gerechnet – die größere Karte kostet Speicher, keine Bildrate.
    sonne.position.set(BX + 3.5, 16, 5); sonne.target.position.set(BX, 0, 0);
    sonne.castShadow = true;
    sonne.shadow.mapSize.set(4096, 2048);
    sonne.shadow.bias = -0.0006; sonne.shadow.normalBias = 0.025; sonne.shadow.radius = 3;
    Object.assign(sonne.shadow.camera, { left: -BW / 2 - 2, right: BW / 2 + 2, top: 11, bottom: -11, near: 2, far: 30 });
    k.szene.add(sonne, sonne.target);

    // ------------------------------------------------------------------ Schilder
    function tafel(text, farbe, w, h, px = 64, fg = '#ffffff') {
        return k.bild(`aer-schild ${text} ${farbe}`, 512, Math.round(512 * h / w), (c, cw, ch) => {
            c.fillStyle = farbe; c.fillRect(0, 0, cw, ch);
            c.fillStyle = fg; c.textAlign = 'center'; c.textBaseline = 'middle';
            let p = Math.min(px, ch * 0.62);
            do { c.font = `800 ${p}px Manrope`; p -= 2; } while (c.measureText(text).width > cw - 44 && p > 12);
            c.fillText(text, cw / 2, ch / 2 + 2);
        });
    }
    // Schild an der Decke, von beiden Seiten lesbar. ry = 0: Schrift nach Süden und Norden; π/2: nach Osten und Westen
    function haengeschild(text, farbe, x, y, z, w, h = 0.46, ry = 0, fg) {
        const mat = new THREE.MeshStandardMaterial({ map: tafel(text, farbe, w, h, 64, fg), roughness: 0.6 });
        const b = netz(new THREE.BoxGeometry(w, h, 0.04), mat, x, y, z); b.rotation.y = ry; b.castShadow = false;
        [-w / 2 + 0.15, w / 2 - 0.15].forEach(d => ohneSchatten(kiste(0.01, H - y - h / 2, 0.01, alu, x + (ry ? 0 : d), y + h / 2, z + (ry ? d : 0))));
        return ry ? quader(x - 0.05, y - h / 2, z - w / 2, x + 0.05, y + h / 2, z + w / 2) : quader(x - w / 2, y - h / 2, z - 0.05, x + w / 2, y + h / 2, z + 0.05);
    }
    // Schild flach an einer Wand
    function wandschild(bild, w, h, x, y, z, ry, leuchtet) {
        const mat = leuchtet ? new THREE.MeshBasicMaterial({ map: bild, color: new THREE.Color(1.4, 1.4, 1.4) }) : new THREE.MeshStandardMaterial({ map: bild, roughness: 0.7 });
        const p = netz(new THREE.PlaneGeometry(w, h), mat, x, y, z); p.rotation.y = ry; p.castShadow = false;
        return p;
    }

    // ------------------------------------------------------------------ Passkontrolle
    // Zwei Kabinen, dazwischen die Spur (z −0,6 … 1,6). In der nördlichen sitzt der Grenzbeamte und schaut
    // durch die Scheibe auf die Spur; auf der Ablage vor ihm (сто́йка) liegt ein Pass.
    function kabinenhaus(z1, z2, spur, besetzt) {            // spur: +1 = Ablage nach Süden, −1 = nach Norden
        const x1 = KONTROLLE - 0.9, x2 = KONTROLLE + 0.9, zm = (z1 + z2) / 2, zs = spur > 0 ? z2 : z1;
        kiste(1.8, 1.1, z2 - z1, kabine, KONTROLLE, 0, zm);
        ohneSchatten(kiste(1.82, 0.08, z2 - z1 + 0.02, stoff(0xe9eef2, 0.5), KONTROLLE, 0.72, zm));
        kiste(1.92, 0.1, z2 - z1 + 0.12, kabine, KONTROLLE, 2.15, zm);
        [[x1 + 0.03, z1 + 0.03], [x2 - 0.03, z1 + 0.03], [x1 + 0.03, z2 - 0.03], [x2 - 0.03, z2 - 0.03]].forEach(([x, z]) => kiste(0.06, 1.05, 0.06, alu, x, 1.1, z));
        scheibe(1.7, 1.05, 0.012, KONTROLLE, 1.1, zs - spur * 0.03);
        [x1 + 0.03, x2 - 0.03].forEach(x => scheibe(0.012, 1.05, z2 - z1 - 0.1, x, 1.1, zm));
        // Rückwand zu, Ablage zur Spur, Anzeige oben: offen (grün) oder geschlossen (rot)
        kiste(1.8, 1.05, 0.05, kabine, KONTROLLE, 1.1, (spur > 0 ? z1 : z2) + spur * 0.025);
        kiste(1.3, 0.04, 0.3, stoff(0xe9eef2, 0.4), KONTROLLE, 1.08, zs + spur * 0.13);
        const an = new THREE.MeshBasicMaterial({ color: besetzt ? new THREE.Color(0.3, 2.6, 0.8) : new THREE.Color(2.8, 0.35, 0.3) });
        const lampe = netz(new THREE.BoxGeometry(0.5, 0.16, 0.05), an, KONTROLLE, 2.36, zs - spur * 0.1); lampe.castShadow = false;
        kiste(0.56, 0.22, 0.04, S.schwarz, KONTROLLE, 2.25, zs - spur * 0.13);
        k.hindernis(x1, Math.min(z1, zs + spur * 0.28), x2, Math.max(z2, zs + spur * 0.28));
        k.hotspot('hs-kontrol', quader(x1, 0, z1, x2, 1.1, z2));
        k.hotspot('hs-kontrol', quader(x1 - 0.06, 2.12, z1 - 0.06, x2 + 0.06, 2.48, z2 + 0.06));
        // Scheiben der besetzten Kabine: wer dahinter sitzt, geht vor; sonst «стекло́» (beim Hören: die Passkontrolle)
        if (besetzt) k.zone('steklo', quader(x1, 1.1, z1, x2, 2.12, z2), { durch: 2, statt: 'hs-kontrol' });
    }
    const SPUR = { z1: -0.6, z2: 1.6 };
    // das Schild zuerst: dorthin schaut man beim Tipp, die Kabinen stehen darunter
    k.hotspot('hs-kontrol', haengeschild('ПАСПОРТНЫЙ КОНТРОЛЬ', '#1d3557', KONTROLLE - 1.3, 2.95, 0.5, 4.4, 0.5, Math.PI / 2), [-13, 0.5]);
    kabinenhaus(SPUR.z1 - 2, SPUR.z1, 1, true);
    kabinenhaus(SPUR.z2, SPUR.z2 + 2, -1, false);
    k.hotspot('hs-kontrol', quader(KONTROLLE - 0.9, 1.1, SPUR.z2, KONTROLLE + 0.9, 2.15, SPUR.z2 + 2));       // die leere Kabine ganz
    // in der Kabine: Podest, Tisch mit Bildschirm
    kiste(1.6, 0.25, 1.8, S.dunkel, KONTROLLE, 0, SPUR.z1 - 1);
    kiste(0.34, 0.25, 0.03, S.schwarz, KONTROLLE - 0.6, 1.14, SPUR.z1 - 0.5).rotation.y = 0.7;
    kiste(0.05, 0.06, 0.05, S.schwarz, KONTROLLE - 0.6, 1.1, SPUR.z1 - 0.5);
    const grenzer = mensch({ x: KONTROLLE, z: SPUR.z1 - 0.72, podest: 0.25, sitzt: true, oben: 0x4a6b4c, hose: 0x3d5a40, kappe: { farbe: 0x3d5a40, band: 0x263a28 }, schulter: 0xd6a446, krawatte: 0x263a28,
        haar: 0x3a2a1e, brauen: '#3a2a1e', arme: 'vor' });
    k.hotspot('hs-pogranichnik', quader(KONTROLLE - 0.32, 1.12, SPUR.z1 - 0.98, KONTROLLE + 0.32, 1.76, SPUR.z1 - 0.3), [KONTROLLE, 0.7]);
    // der Pass auf der Ablage
    {
        const pass = new THREE.Group(); pass.position.set(KONTROLLE + 0.4, 1.121, SPUR.z1 + 0.13); pass.rotation.y = 0.3; k.fest.add(pass);
        kiste(0.13, 0.014, 0.18, stoff(0x7a1f2b, 0.5), 0, 0, 0, pass);
        ohneSchatten(zylinder(0.026, 0.004, stoff(0xe8c879, 0.35, 0.8), 0, 0.013, -0.02, 14, 0.026, pass));
        ohneSchatten(kiste(0.07, 0.003, 0.012, stoff(0xe8c879, 0.35, 0.8), 0, 0.013, 0.045, pass));
        k.hotspot('hs-pasport', quader(KONTROLLE + 0.24, 1.1, SPUR.z1 - 0.02, KONTROLLE + 0.56, 1.22, SPUR.z1 + 0.28), [KONTROLLE + 0.3, 0.75]);
    }
    // Trennwand links und rechts der Kabinen: unten zu, oben Glas
    [[Z1, SPUR.z1 - 2], [SPUR.z2 + 2, Z2]].forEach(([a, b]) => {
        kiste(0.1, 1.1, b - a, hellgrau, KONTROLLE, 0, (a + b) / 2);
        scheibe(0.012, 1.2, b - a, KONTROLLE, 1.1, (a + b) / 2);
        ohneSchatten(kiste(0.06, 0.05, b - a, alu, KONTROLLE, 2.3, (a + b) / 2));
        for (let z = a; z <= b + 0.01; z += (b - a) / 3) ohneSchatten(kiste(0.06, 1.25, 0.06, alu, KONTROLLE, 1.1, Math.max(a + 0.03, Math.min(b - 0.03, z))));
        k.hindernis(KONTROLLE - 0.08, a, KONTROLLE + 0.08, b);
        k.zone('peregorodka', quader(KONTROLLE - 0.07, 0, a, KONTROLLE + 0.07, 1.1, b));
        k.zone('steklo', quader(KONTROLLE - 0.04, 1.1, a, KONTROLLE + 0.04, 2.36, b), { durch: 10 });      // nur was nah dahinter steht, geht vor
    });
    // Wartelinie und Absperrbänder vor der Spur
    ohneSchatten(kiste(0.12, 0.004, SPUR.z2 - SPUR.z1 - 0.3, gelb, KONTROLLE - 1.75, 0, 0.5));
    k.zone('liniya', quader(KONTROLLE - 1.9, 0, SPUR.z1 + 0.15, KONTROLLE - 1.6, 0.02, SPUR.z2 - 0.15));
    [-0.85, 1.85].forEach(z => {
        [-11.3, -9.9].forEach(x => { zylinder(0.022, 0.95, S.chrom, x, 0, z, 10); zylinder(0.15, 0.03, S.dunkel, x, 0, z, 16); });
        ohneSchatten(kiste(1.4, 0.05, 0.008, stoff(0x2b6f9e, 0.6), -10.6, 0.86, z));
        k.hindernis(-11.4, z - 0.06, -9.8, z + 0.06);
        k.zone('ograzhdenie', quader(-11.46, 0, z - 0.1, -9.74, 0.97, z + 0.1));
    });
    // Begrüßung an der Nordwand des Ankunftsbereichs
    const willkommen = k.bild('aer-willkommen', 1024, 512, (c) => {
        const g = c.createLinearGradient(0, 0, 0, 512);
        g.addColorStop(0, '#1d3557'); g.addColorStop(0.6, '#3d6d9e'); g.addColorStop(1, '#e8b27a');
        c.fillStyle = g; c.fillRect(0, 0, 1024, 512);
        // Kremlmauer und Türme als Umriss
        c.fillStyle = '#8a2f28';
        c.fillRect(0, 400, 1024, 112);
        for (let x = 0; x < 1024; x += 26) c.fillRect(x, 388, 14, 14);
        [[150, 150], [470, 210], [820, 130]].forEach(([x, h]) => {
            c.fillRect(x - 34, 400 - h * 0.55, 68, h * 0.55);
            c.beginPath(); c.moveTo(x - 30, 400 - h * 0.55); c.lineTo(x, 400 - h); c.lineTo(x + 30, 400 - h * 0.55); c.fill();
            c.fillStyle = '#e8c879'; c.beginPath(); c.arc(x, 400 - h - 6, 7, 0, 7); c.fill(); c.fillStyle = '#8a2f28';
        });
        c.fillStyle = '#ffffff'; c.textAlign = 'center';
        c.font = '800 74px Manrope'; c.fillText('ДОБРО ПОЖАЛОВАТЬ', 512, 118);
        c.font = '800 96px Manrope'; c.fillText('В МОСКВУ!', 512, 222);
    });
    wandschild(willkommen, 4.4, 2.2, -11, 2.45, Z1 + 0.012, 0);
    k.zone('plakat', quader(-13.2, 1.35, Z1, -8.8, 3.55, Z1 + 0.05));
    wandschild(tafel('ПРИЛЁТ', BLAU, 3.0, 0.6, 96), 3.0, 0.6, -11, 3.0, Z2 - 0.012, Math.PI);
    k.zone('prilyot', quader(-12.5, 2.7, Z2 - 0.05, -9.5, 3.3, Z2));

    // ------------------------------------------------------------------ Gepäckband: eine Schleife um eine Insel
    const C = { x: 1.0, z: -2.0 }, L = 3.0, R = 1.15, B = 0.45, LANG = 4 * L + 2 * Math.PI * R, BY = 0.44;
    function bahn(s) {          // Punkt und Fahrtrichtung auf der Mittellinie des Bandes
        s = ((s % LANG) + LANG) % LANG;
        if (s < 2 * L) return { x: C.x - L + s, z: C.z + R, tx: 1, tz: 0 };
        s -= 2 * L;
        if (s < Math.PI * R) { const t = s / R; return { x: C.x + L + R * Math.sin(t), z: C.z + R * Math.cos(t), tx: Math.cos(t), tz: -Math.sin(t) }; }
        s -= Math.PI * R;
        if (s < 2 * L) return { x: C.x + L - s, z: C.z - R, tx: -1, tz: 0 };
        s -= 2 * L;
        const t = s / R;
        return { x: C.x - L - R * Math.sin(t), z: C.z - R * Math.cos(t), tx: -Math.cos(t), tz: Math.sin(t) };
    }
    // Streifen entlang der Schleife zwischen zwei Abständen von der Mittellinie (a außen positiv) und Höhen
    function streifen(a, ya, b, yb, mat, kachel = 1) {
        const N = 132, pos = [], uv = [], idx = [];
        for (let i = 0; i <= N; i++) {
            const s = i / N * LANG, p = bahn(i === N ? 0 : s), nx = -p.tz, nz = p.tx;
            pos.push(p.x + nx * a, ya, p.z + nz * a, p.x + nx * b, yb, p.z + nz * b);
            uv.push(0, s / kachel, 1, s / kachel);
            if (i < N) { const j = i * 2; idx.push(j, j + 1, j + 2, j + 1, j + 3, j + 2); }
        }
        const g = new THREE.BufferGeometry();
        g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
        g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
        g.setIndex(idx); g.computeVertexNormals();
        return netz(g, mat);
    }
    const KACHEL = LANG / Math.round(LANG / 0.24);
    const bandBild = k.bild('aer-band', 64, 64, (c) => {
        c.fillStyle = '#2c3034'; c.fillRect(0, 0, 64, 64);
        c.fillStyle = '#3a3f44'; c.fillRect(0, 4, 64, 50);
        c.fillStyle = '#15171a'; c.fillRect(0, 58, 64, 6);
        c.fillStyle = '#454b51'; c.fillRect(0, 6, 64, 3);
    }, { kacheln: [1, 1] });
    const bandMat = new THREE.MeshStandardMaterial({ map: bandBild, roughness: 0.8, side: THREE.DoubleSide });
    const blech = new THREE.MeshStandardMaterial({ color: 0xc2c5c9, roughness: 0.36, metalness: 1, side: THREE.DoubleSide });
    const band = streifen(B, BY, -B, BY, bandMat, KACHEL); band.castShadow = false; band.userData.einzeln = true;
    streifen(B + 0.06, 0, B + 0.06, BY + 0.07, blech); streifen(B + 0.06, BY + 0.07, B, BY + 0.07, blech); streifen(B, BY + 0.07, B, BY, blech);
    streifen(-B, BY, -B, BY + 0.2, blech);
    // Insel in der Mitte mit der Ausgabe, darauf die Nummer des Bandes
    const RI = R - B;
    kiste(2 * L, BY + 0.2, 2 * RI, S.stahl, C.x, 0, C.z);
    [-1, 1].forEach(s => zylinder(RI, BY + 0.2, S.stahl, C.x + s * L, 0, C.z, 24));
    kiste(1.5, 0.42, 0.9, S.dunkel, C.x + 0.4, BY + 0.2, C.z);
    zylinder(0.045, 1.5, alu, C.x - 2.2, BY + 0.2, C.z, 10);
    const nummer = k.bild('aer-nummer', 256, 256, (c) => {
        c.fillStyle = BLAU; c.fillRect(0, 0, 256, 256);
        c.fillStyle = '#fff'; c.textAlign = 'center'; c.font = '800 44px Manrope'; c.fillText('ЛЕНТА', 128, 62);
        c.font = '800 170px Manrope'; c.fillText('2', 128, 222);
    });
    netz(new THREE.BoxGeometry(0.62, 0.62, 0.05), new THREE.MeshStandardMaterial({ map: nummer, roughness: 0.6 }), C.x - 2.2, BY + 2.0, C.z).castShadow = false;
    // Klickflächen des Bandes: der Unterbau (das Gepäck darüber hat eigene Flächen, die mitfahren)
    k.hotspot('hs-lenta', quader(C.x - L, 0, C.z - R - B - 0.06, C.x + L, BY + 0.06, C.z + R + B + 0.06), [1, 1.5]);
    [-1, 1].forEach(s => k.hotspot('hs-lenta', quader(C.x + s * L, 0, C.z - R - B * 0.3, C.x + s * (L + R + B + 0.06), BY + 0.06, C.z + R + B * 0.3)));
    k.hotspot('hs-lenta', quader(C.x - L, BY, C.z - RI, C.x + L, BY + 0.21, C.z + RI));
    k.hotspot('hs-lenta', quader(C.x - 0.35, BY + 0.2, C.z - 0.45, C.x + 1.15, BY + 0.62, C.z + 0.45));           // Aufbau der Ausgabe
    k.hotspot('hs-lenta', quader(C.x - 2.51, BY + 1.69, C.z - 0.04, C.x - 1.89, BY + 2.31, C.z + 0.04));         // Schild «ЛЕНТА 2»
    k.hindernis(C.x - L - R - B - 0.08, C.z - R - B - 0.08, C.x + L + R + B + 0.08, C.z + R + B + 0.08);

    // Gepäck auf dem Band: fährt im Kreis. Keines sieht aus wie das der Reisenden – deren Gepäck kommt ja nicht an.
    const AUCH = { koffer: ['hs-chemodan'], tasche: ['hs-sumka'], rucksack: ['hs-ryukzak'] };
    const stuecke = [['koffer', 0x8a5a3a, true], ['tasche', 0x7c5ea8, true], ['rucksack', 0xe07b39, false], ['koffer', 0xd9c7a3, true], ['karton'],
        ['koffer', 0x2c3e50, false], ['tasche', 0x6b7a3a, false], ['koffer', 0xd86a8a, true]].map(([art, farbe, gross], i, alle) => {
        const g = new THREE.Group(); g.userData.einzeln = true; k.szene.add(g);
        const st = art === 'karton' ? D.karton(g) : D[art](farbe, gross, g);
        let hoch = st.h, r = Math.max(st.w, st.d) / 2;
        if (art === 'koffer') {         // Koffer liegen flach auf dem Band
            st.g.rotation.x = -Math.PI / 2; st.g.position.set(0, st.d / 2, st.h / 2 - 0.06);
            hoch = st.d + 0.02; r = st.h / 2 * 0.86;
        }
        g.traverse(n => { n.userData.einzeln = true; n.castShadow = false; });
        const box = quader(0, 0, 0, 1, 1, 1);
        k.hotspot('hs-bagazh', box, i ? undefined : [1, 1.5], AUCH[art]);
        return { g, box, r, hoch, s0: i * LANG / alle.length, dreh: art === 'koffer' ? Math.PI / 2 + (i % 3 - 1) * 0.25 : (i % 3 - 1) * 0.3 };
    });
    k.beweglich('hs-bagazh');
    let lauf = 0;
    function setzeBand() {
        stuecke.forEach(st => {
            const p = bahn(lauf + st.s0);
            st.g.position.set(p.x, BY + 0.004, p.z);
            st.g.rotation.y = Math.atan2(-p.tz, p.tx) + st.dreh;
            st.box.min.set(p.x - st.r, BY + 0.01, p.z - st.r); st.box.max.set(p.x + st.r, BY + st.hoch, p.z + st.r);
        });
        bandBild.offset.y = -((lauf / KACHEL) % 1);
    }
    setzeBand();
    // Das Band läuft immer (auch wenn man still steht): 25 Bilder in der Sekunde genügen dafür
    let zuletzt = performance.now();
    const bandUhr = setInterval(() => {
        const jetzt = performance.now(), dt = Math.min(0.1, (jetzt - zuletzt) / 1000);
        zuletzt = jetzt;
        if (document.hidden) return;
        lauf += dt * 0.32;
        setzeBand();
        k.fordere(1);
    }, 40);

    // Anzeigetafel über dem Band, von Süden und Norden lesbar
    const tablo = k.bild('aer-tablo', 1024, 400, (c) => {
        c.fillStyle = '#14181b'; c.fillRect(0, 0, 1024, 400);
        c.fillStyle = '#1f2529'; c.fillRect(0, 0, 1024, 62);
        c.textBaseline = 'middle';
        c.fillStyle = '#ffffff'; c.font = '800 40px Manrope'; c.textAlign = 'left'; c.fillText('ПРИЛЁТ', 28, 33);
        c.fillStyle = '#ffd166'; c.textAlign = 'right'; c.fillText('12:40', 996, 33);
        c.font = '700 20px Manrope'; c.fillStyle = '#8fa3b0'; c.textAlign = 'left';
        [['ВРЕМЯ', 28], ['РЕЙС', 150], ['ОТКУДА', 300], ['ЛЕНТА', 640], ['СТАТУС', 770]].forEach(([t, x]) => c.fillText(t, x, 84));
        const zeilen = [['10:45', 'GD 104', 'БЕРЛИН', '1', 'ПРИБЫЛ'], ['11:05', 'GD 218', 'ФРАНКФУРТ', '1', 'ПРИБЫЛ'], ['11:20', 'GD 305', 'ВЕНА', '2', 'ПРИБЫЛ'], ['11:35', 'GD 412', 'МЮНХЕН', '2', 'ПРИБЫЛ'],
            ['11:50', 'GD 527', 'ЦЮРИХ', '2', 'ПРИБЫЛ'], ['12:10', 'GD 630', 'ГАМБУРГ', '2', 'ПРИБЫЛ'], ['12:55', 'GD 741', 'СТАМБУЛ', '3', 'ОЖИДАЕТСЯ'], ['13:20', 'GD 856', 'ПЕКИН', '3', 'ЗАДЕРЖАН']];
        zeilen.forEach((z, i) => {
            const y = 120 + i * 35;
            if (i % 2) { c.fillStyle = '#1a1f23'; c.fillRect(0, y - 17, 1024, 35); }
            c.font = '700 26px Manrope'; c.fillStyle = '#ffd166';
            c.fillText(z[0], 28, y); c.fillText(z[1], 150, y); c.fillText(z[2], 300, y); c.fillText(z[3], 664, y);
            c.fillStyle = z[4] === 'ПРИБЫЛ' ? '#6fcf97' : z[4] === 'ЗАДЕРЖАН' ? '#ff8a5c' : '#9fcde3';
            c.fillText(z[4], 770, y);
        });
    });
    {
        const seite = stoff(0x1b1f22, 0.5), schirm = new THREE.MeshBasicMaterial({ map: tablo, color: new THREE.Color(1.25, 1.25, 1.25) });
        const t = netz(new THREE.BoxGeometry(4.3, 1.68, 0.14), [seite, seite, seite, seite, schirm, schirm], C.x, 3.35, C.z); t.castShadow = false;
        [-1.7, 1.7].forEach(d => ohneSchatten(kiste(0.03, H - 4.19, 0.03, alu, C.x + d, 4.19, C.z)));
        k.hotspot('hs-tablo', quader(C.x - 2.15, 2.51, C.z - 0.08, C.x + 2.15, 4.19, C.z + 0.08), [1, 3.4]);
    }

    // Gepäckwagen mit Koffer am Band (von Süden sieht man ihn von der Seite: links der Koffer, rechts der Griff)
    {
        const wx = 3.9, wz = 0.38;
        D.wagen(wx, wz, Math.PI / 2);
        const kf = D.koffer(0x1f8a8a, true); kf.g.position.set(wx - 0.08, 0.23, wz); kf.g.rotation.y = 0;
        k.hotspot('hs-chemodan', quader(wx - 0.34, 0.26, wz - 0.16, wx + 0.18, 1.1, wz + 0.16), [3.6, 2.7], ['hs-bagazh']);
        k.hotspot('hs-telezhka', quader(wx - 0.5, 0, wz - 0.31, wx + 0.42, 0.25, wz + 0.31), [3.6, 2.7]);
        k.hotspot('hs-telezhka', quader(wx + 0.3, 0.25, wz - 0.31, wx + 0.5, 1.12, wz + 0.31));
        k.hindernis(wx - 0.52, wz - 0.33, wx + 0.52, wz + 0.33);
        // Wagenreihe an der Südwand
        for (let i = 0; i < 6; i++) D.wagen(-6.3 + i * 0.36, 7.35, Math.PI / 2);
        k.hotspot('hs-telezhka', quader(-6.8, 0, 7.02, -3.95, 1.12, 7.68));
        k.hindernis(-6.85, 7.0, -3.9, 7.72);
    }

    // Passagierin am Band, in den Händen die Bordkarte; neben ihr Rucksack (liegt) und Tasche (steht)
    const dame = mensch({ x: -1.2, z: 0.55, ry: 0.6, frau: true, oben: 0xc8553d, hose: 0x3a3f44, haar: 0x7a4a2b, brauen: '#7a4a2b', arme: 'vor' });
    // Standplatz schräg hinter ihr: von vorn läge die Bordkarte vor der Mitte der Figur
    k.hotspot('hs-passazhirka', quader(-1.5, 0, 0.29, -0.9, 1.84, 0.81), [-2.7, 2.7]);
    k.hindernis(-1.52, 0.25, -0.88, 0.85);
    {
        const kx = -1.2 + Math.sin(0.6) * 0.37, kz = 0.55 + Math.cos(0.6) * 0.37;
        const karte = new THREE.Group(); karte.position.set(kx, 1.07, kz); karte.rotation.set(-0.75, 0.6, 0, 'YXZ'); k.fest.add(karte);
        const kartenBild = k.bild('aer-talon', 256, 112, (c) => {
            c.fillStyle = '#fbfbf8'; c.fillRect(0, 0, 256, 112);
            c.fillStyle = BLAU; c.fillRect(0, 0, 256, 26); c.fillRect(196, 26, 3, 86);
            c.fillStyle = '#fff'; c.font = '800 16px Manrope'; c.fillText('ПОСАДОЧНЫЙ ТАЛОН', 10, 19);
            c.fillStyle = '#1c1c1c'; c.font = '800 22px Manrope'; c.fillText('BER → MOW', 10, 58);
            c.font = '700 14px Manrope'; c.fillStyle = '#5a6a76'; c.fillText('GD 104 · 12A', 10, 84);
            for (let i = 0; i < 12; i++) { c.fillStyle = '#1c1c1c'; c.fillRect(206 + i * 4, 40, i % 3 ? 2 : 3, 56); }
        });
        const weissK = stoff(0xfbfbf8, 0.6);
        netz(new THREE.BoxGeometry(0.24, 0.105, 0.004), [weissK, weissK, weissK, weissK, new THREE.MeshStandardMaterial({ map: kartenBild, roughness: 0.6 }), weissK], 0, 0, 0, karte).castShadow = false;
        k.hotspot('hs-talon', quader(kx - 0.16, 0.98, kz - 0.14, kx + 0.16, 1.17, kz + 0.14), [-0.4, 2.7]);
    }
    {
        const rs = D.rucksack(0x3f8f5f, true); rs.g.rotation.set(-Math.PI / 2, 0.4, 0, 'YXZ'); rs.g.position.set(-2.25, 0.16, 1.2);
        k.hotspot('hs-ryukzak', quader(-2.56, 0, 0.72, -1.94, 0.36, 1.3), [-2.5, 3.3], ['hs-bagazh']);
        const ta = D.tasche(0xa0523a, true); ta.g.position.set(-3.05, 0, 1.0); ta.g.rotation.y = -0.2;
        k.hotspot('hs-sumka', quader(-3.4, 0, 0.78, -2.7, 0.48, 1.22), [-2.9, 3.3], ['hs-bagazh']);
        k.hindernis(-3.45, 0.68, -1.9, 1.34);
    }
    // noch ein Wartender, nördlich des Bandes
    const herr = mensch({ x: 4.9, z: -4.35, ry: 0.15, oben: 0x6a7a8a, hose: 0x2a2a30, haar: 0x2a2420, brauen: '#2a2420', hautFarbe: '#dcae8a', haut: 0xdcae8a, arme: 'unten' });
    k.hindernis(4.6, -4.65, 5.2, -4.05);
    k.zone('passazhir', quader(4.6, 0, -4.65, 5.2, 1.84, -4.05));

    // ------------------------------------------------------------------ Gepäckermittlung an der Südwand
    {
        const x1 = 3.2, x2 = 6.6, zv = 5.9, zh = 6.5;
        const front = k.bild('aer-rozysk-theke', 1024, 320, (c) => {
            c.fillStyle = '#eeeae1'; c.fillRect(0, 0, 1024, 320);
            c.fillStyle = BLAU; c.fillRect(0, 120, 1024, 30);
            c.fillStyle = '#d9d3c6'; c.fillRect(0, 0, 1024, 26);
            c.fillStyle = '#8f949a'; c.fillRect(0, 300, 1024, 20);
        });
        const mF = new THREE.MeshStandardMaterial({ map: front, roughness: 0.6 }), mS = stoff(0xeeeae1, 0.6);
        netz(new THREE.BoxGeometry(x2 - x1, 1.05, zh - zv), [mS, mS, mS, mS, mF, mF], (x1 + x2) / 2, 0.525, (zv + zh) / 2);
        kiste(x2 - x1 + 0.08, 0.04, zh - zv + 0.1, stoff(0xcfc8b8, 0.4), (x1 + x2) / 2, 1.05, (zv + zh) / 2);
        [x1, x2].forEach(x => kiste(0.06, 1.05, Z2 - zh, mS, x + (x === x1 ? 0.03 : -0.03), 0, (zh + Z2) / 2));
        // Bildschirm, Aufsteller
        kiste(0.42, 0.3, 0.03, S.schwarz, 5.9, 1.2, 6.3).rotation.y = 0.25;
        kiste(0.06, 0.12, 0.06, S.schwarz, 5.9, 1.09, 6.32);
        k.zone('monitor', quader(5.66, 1.08, 6.2, 6.14, 1.52, 6.42));
        kiste(0.2, 0.28, 0.02, stoff(0xf2c14e, 0.6), 3.7, 1.09, 6.05).rotation.x = -0.2;
        const schildBild = tafel('РОЗЫСК БАГАЖА', '#f2c14e', 3.2, 0.62, 86, '#2a211c');
        wandschild(schildBild, 3.2, 0.62, (x1 + x2) / 2, 2.7, Z2 - 0.012, Math.PI);
        k.hotspot('hs-rozysk', quader(x1 + 0.1, 2.39, Z2 - 0.08, x2 - 0.1, 3.01, Z2), [4.9, 3.4]);
        k.hotspot('hs-rozysk', quader(x1, 0, zv, x2, 1.1, zh));
        k.hindernis(x1 - 0.04, zv, x2 + 0.04, Z2);
    }
    const dame2 = mensch({ x: 4.7, z: 7.1, ry: Math.PI, frau: true, oben: 0x2b6f9e, hose: 0x22303c, halstuch: 0xc8553d, haar: 0x7a4a2b, brauen: '#7a4a2b', arme: 'vor', schild: true });
    k.hotspot('hs-sotrudnitsa', quader(4.38, 1.11, 6.84, 5.02, 1.98, 7.36), [4.7, 4.3]);

    // Sitzreihe, Uhr, Abfalleimer, Geldautomat: benanntes Drumherum (beim Entdecken mit Wortkarte)
    k.zone('kresla', D.bank(-2.6, 7.3, 8));
    k.hindernis(-2.65, 6.95, 2.1, 7.7);
    {
        const uhr = k.bild('aer-uhr', 256, 256, (c) => {
            c.fillStyle = '#fbfbf8'; c.beginPath(); c.arc(128, 128, 122, 0, 7); c.fill();
            c.strokeStyle = '#2c3e50'; c.lineWidth = 10; c.beginPath(); c.arc(128, 128, 120, 0, 7); c.stroke();
            for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; c.lineWidth = i % 3 ? 4 : 9; c.beginPath(); c.moveTo(128 + Math.sin(a) * 96, 128 - Math.cos(a) * 96); c.lineTo(128 + Math.sin(a) * 110, 128 - Math.cos(a) * 110); c.stroke(); }
            const zeiger = (a, l, b) => { c.lineWidth = b; c.lineCap = 'round'; c.beginPath(); c.moveTo(128, 128); c.lineTo(128 + Math.sin(a) * l, 128 - Math.cos(a) * l); c.stroke(); };
            zeiger((12 + 40 / 60) * Math.PI / 6, 60, 10); zeiger(40 * Math.PI / 30, 92, 6);
        });
        const u = netz(new THREE.CircleGeometry(0.46, 40), new THREE.MeshStandardMaterial({ map: uhr, roughness: 0.5 }), -0.3, 3.1, Z2 - 0.014); u.rotation.y = Math.PI; u.castShadow = false;
        k.zone('chasy', quader(-0.78, 2.62, Z2 - 0.06, 0.18, 3.58, Z2));
        zylinder(0.19, 0.72, S.stahl, 2.55, 0, 7.45, 16); zylinder(0.2, 0.05, S.dunkel, 2.55, 0.72, 7.45, 16);
        k.zone('urna', quader(2.34, 0, 7.24, 2.76, 0.78, 7.66));
        k.hindernis(2.3, 7.2, 2.8, 7.7);
        // Geldautomat
        kiste(0.72, 1.95, 0.5, stoff(0x24506e, 0.5), 8.3, 0, 7.72);
        const schirm = netz(new THREE.PlaneGeometry(0.4, 0.3), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.7, 1.25, 1.6) }), 8.3, 1.25, 7.465); schirm.rotation.y = Math.PI; schirm.castShadow = false;
        kiste(0.42, 0.04, 0.2, S.stahl, 8.3, 0.95, 7.4);
        wandschild(tafel('БАНКОМАТ', '#24506e', 0.72, 0.2, 60), 0.7, 0.2, 8.3, 1.74, 7.465, Math.PI);
        k.zone('bankomat', quader(7.94, 0, 7.3, 8.66, 1.95, Z2));
        k.hindernis(7.9, 7.3, 8.7, Z2);
    }
    // Wegweiser unter der Decke
    k.zone('ukazatel', haengeschild('ВЫДАЧА БАГАЖА', BLAU, -5.6, 3.3, 0.5, 2.8, 0.44, Math.PI / 2), { durch: 40 });
    k.zone('ukazatel', haengeschild('ТАМОЖНЯ · ВЫХОД  →', '#2f7d50', 7.2, 3.3, 0, 3.0, 0.44, Math.PI / 2), { durch: 40 });

    // ------------------------------------------------------------------ Zoll: Wand mit grünem Durchgang, dahinter der Ausgang
    const DZ = 2.2, DY = 3.0;        // halbe Breite und Höhe des Durchgangs
    [[Z1, -DZ], [DZ, Z2]].forEach(([a, b]) => { ohneSchatten(kiste(0.2, H, b - a, weiss, ZOLL, 0, (a + b) / 2)); k.hindernis(ZOLL - 0.12, a, ZOLL + 0.12, b); k.zone('stena', quader(ZOLL - 0.1, 0, a, ZOLL + 0.1, H, b)); });
    ohneSchatten(kiste(0.2, H - DY, 2 * DZ, weiss, ZOLL, DY, 0));
    k.zone('stena', quader(ZOLL - 0.1, DY, -DZ, ZOLL + 0.1, H, DZ));
    const gruen = stoff(0x2f7d50, 0.5);
    [-DZ, DZ].forEach(z => kiste(0.26, DY, 0.14, gruen, ZOLL, 0, z));
    kiste(0.26, 0.14, 2 * DZ + 0.14, gruen, ZOLL, DY - 0.07, 0);
    // der grüne Rahmen gehört zum Zoll
    [-DZ, DZ].forEach(z => k.hotspot('hs-tamozhnya', quader(ZOLL - 0.14, 0, z - 0.08, ZOLL + 0.14, DY, z + 0.08)));
    k.hotspot('hs-tamozhnya', quader(ZOLL - 0.14, DY - 0.15, -DZ, ZOLL + 0.14, DY + 0.01, DZ));
    const zollBild = k.bild('aer-zoll', 1024, 230, (c) => {
        c.fillStyle = '#2f7d50'; c.fillRect(0, 0, 1024, 230);
        c.fillStyle = '#ffffff'; c.textAlign = 'center'; c.textBaseline = 'middle';
        c.font = '800 104px Manrope'; c.fillText('ТАМОЖНЯ', 512, 84);
        c.font = '700 38px Manrope'; c.fillStyle = '#e4f3e9'; c.fillText('ЗЕЛЁНЫЙ КОРИДОР · НЕЧЕГО ДЕКЛАРИРОВАТЬ', 512, 178);
    });
    wandschild(zollBild, 4.2, 0.94, ZOLL - 0.105, DY + 0.62, 0, -Math.PI / 2);
    k.hotspot('hs-tamozhnya', quader(ZOLL - 0.2, DY + 0.15, -2.1, ZOLL - 0.1, DY + 1.09, 2.1), [6.6, 0]);
    // Kontrolltisch im Durchgang, der Zollbeamte daneben
    kiste(1.6, 0.05, 0.8, S.stahl, 11.3, 0.85, 1.25);
    [[10.56, 0.91], [12.04, 0.91], [10.56, 1.59], [12.04, 1.59]].forEach(([x, z]) => kiste(0.05, 0.85, 0.05, S.stahl, x, 0, z));
    kiste(1.5, 0.03, 0.7, S.stahl, 11.3, 0.25, 1.25);
    k.hotspot('hs-tamozhnya', quader(10.5, 0, 0.85, 12.1, 0.91, 1.65));
    k.hindernis(10.45, 0.82, 12.15, 1.68);
    const zoellner = mensch({ x: 11.0, z: -1.05, ry: -1.2, oben: 0x2c3e50, hose: 0x22303c, kappe: { farbe: 0x22303c, band: 0x141e27 }, schulter: 0xd6a446, krawatte: 0x141e27,
        hautFarbe: '#e8b994', haut: 0xe8b994, haar: 0x5e3920, brauen: '#5e3920', arme: 'unten' });
    k.hotspot('hs-tamozhennik', quader(10.7, 0, -1.35, 11.3, 1.98, -0.75), [8.6, -0.3]);
    k.hindernis(10.7, -1.35, 11.3, -0.75);
    // die eigene Handtasche liegt bei der Zollkontrolle auf dem Tisch
    const handtasche = new THREE.Group(); handtasche.userData.einzeln = true; handtasche.visible = false; k.szene.add(handtasche);
    {
        const t = D.tasche(0x6a4a3a, false, handtasche); t.g.position.set(11.05, 0.9, 1.2); t.g.rotation.y = 0.35;
        handtasche.traverse(n => { n.userData.einzeln = true; });
    }

    // Ausgang in der Ostwand: Glastür, Leuchtschild, draußen die Stadt
    [-TZ, TZ].forEach(z => kiste(0.24, TUER, 0.08, alu, X2 + 0.1, 0, z));
    kiste(0.24, 0.08, 2 * TZ, alu, X2 + 0.1, TUER - 0.04, 0);
    [[-TZ + 0.04, -0.03], [0.03, TZ - 0.04]].forEach(([a, b]) => {
        const gl = scheibe(0.012, TUER - 0.1, b - a, X2 + 0.1, 0, (a + b) / 2); gl.userData.einzeln = true;
        [a + 0.02, b - 0.02].forEach(z => ohneSchatten(kiste(0.03, TUER - 0.1, 0.035, alu, X2 + 0.1, 0, z)));
    });
    const exitBild = tafel('ВЫХОД', '#1f9a4e', 1.8, 0.44, 150);
    wandschild(exitBild, 1.8, 0.44, X2 - 0.03, TUER + 0.36, 0, -Math.PI / 2, true);
    k.hotspot('hs-vykhod', quader(X2 - 0.1, TUER + 0.12, -0.92, X2, TUER + 0.6, 0.92), [11.6, -0.1]);
    k.hotspot('hs-vykhod', quader(X2 - 0.02, 0, -TZ, X2 + 0.16, TUER, TZ));
    const stadt = k.bild('aer-stadt', 1024, 512, (c) => {
        const g = c.createLinearGradient(0, 0, 0, 512);
        g.addColorStop(0, '#7db9e0'); g.addColorStop(0.62, '#e2f0f5');
        c.fillStyle = g; c.fillRect(0, 0, 1024, 512);
        [[40, 150, 210, '#c9c2b4'], [210, 110, 260, '#b9b2a6'], [340, 170, 180, '#d3ccbe'], [560, 120, 240, '#bfb8ab'], [700, 190, 200, '#cdc6b8'], [900, 124, 250, '#b5aea2']].forEach(([x, w, h, f]) => {
            c.fillStyle = f; c.fillRect(x, 360 - h, w, h);
            c.fillStyle = 'rgba(70,90,110,.55)';
            for (let yy = 360 - h + 14; yy < 350; yy += 22) for (let xx = x + 10; xx < x + w - 12; xx += 20) c.fillRect(xx, yy, 10, 12);
        });
        c.fillStyle = '#6b8f5a'; for (let x = 0; x < 1024; x += 90) { c.beginPath(); c.arc(x + 30, 350, 34, 0, 7); c.fill(); }
        c.fillStyle = '#8a8d8f'; c.fillRect(0, 360, 1024, 152);
        c.fillStyle = '#f4f1e6'; for (let x = 0; x < 1024; x += 120) c.fillRect(x, 432, 64, 6);
        // Taxi
        c.fillStyle = '#f2c21a'; c.fillRect(380, 392, 250, 46); c.beginPath(); c.moveTo(420, 392); c.lineTo(452, 356); c.lineTo(566, 356); c.lineTo(596, 392); c.fill();
        c.fillStyle = '#2c3e50'; c.fillRect(458, 364, 48, 26); c.fillRect(514, 364, 46, 26);
        c.fillStyle = '#1c1c1e'; [430, 580].forEach(x => { c.beginPath(); c.arc(x, 440, 20, 0, 7); c.fill(); });
        c.fillStyle = '#1c1c1e'; c.font = '800 22px Manrope'; c.textAlign = 'center'; c.fillText('ТАКСИ', 506, 424);
    }, { aniso: 4 });
    const draussen = netz(new THREE.PlaneGeometry(10, 5), new THREE.MeshBasicMaterial({ map: stadt, color: new THREE.Color(1.2, 1.2, 1.15) }), X2 + 2.6, 2.3, 0);
    draussen.rotation.y = -Math.PI / 2; draussen.castShadow = false;
    const pflaster = netz(new THREE.PlaneGeometry(2.8, 10), stoff(0xb9b5aa, 0.85), X2 + 1.3, -0.01, 0); pflaster.rotation.x = -Math.PI / 2; pflaster.castShadow = false;

    // ------------------------------------------------------------------ Wege
    [[-12, 0.5], [-9.9, 0.5], [-8, 0.5], [-6.4, 0.5], [-4.6, 0.5], [-4.6, -4.4], [-5.8, -5.6], [1.5, -5.6], [6.6, -4.4], [6.6, 0.5], [1, 1.9], [-4.6, 3.6], [1, 3.8], [6.6, 3.6],
        [-2.2, 5.6], [4.9, 4.8], [8.6, 0], [8.6, -4.2], [8.6, 4.6], [10, 0], [10.6, -0.05], [12.3, -0.1], [12.6, -3.5], [12.6, 4],
        [-12, -4.5], [-12, 5], [-9.7, -2.6], [-9.7, 3.6]].forEach(([x, z]) => k.wegpunkt(x, z));

    // ------------------------------------------------------------------ Abflugbereich (Gates, Tafel, Durchsagen)
    const ab = abflug(k, { wand, tafel, wandschild, ohneSchatten, scheibe, alu, stein, lichtfeld, BLAU, H, Y0, Z1, Z2, X1, mensch, D, S });
    [[-12.6, 0.5], [-14.1, 0.5]].forEach(([x, z]) => k.wegpunkt(x, z));

    // ------------------------------------------------------------------ Was der Raum dem Grundgerüst meldet
    const ankunftLeute = [grenzer, dame, dame2, zoellner, herr], alleLeute = [...ankunftLeute, ...ab.leute];
    // Wer hinter der Trennwand steht, wird nicht gezeichnet – außer man sieht ihn durch die Öffnung
    // (jede Figur kostet rund 9 Zeichenaufrufe; die Grafikkarte prüft Verdecktes nicht von selbst)
    const durchOeffnung = (s, m) => {
        const dx = m.x - s.x;
        if (Math.abs(dx) < 1e-6) return true;
        const z = s.z + (m.z - s.z) * (X1 - 0.1 - s.x) / dx;
        return z > -1.4 && z < 2.4;
    };
    function verdecke(s) {
        const west = s.x < X1 - 0.1;
        ankunftLeute.forEach(m => { m.g.visible = !west || durchOeffnung(s, m); });
        ab.leute.forEach(m => { m.g.visible = west || durchOeffnung(s, m); });
    }
    const schalter = { x: 4.7, z: 4.75, dreh: Math.PI, neig: -0.02 };
    return {
        start: { x: -12.3, z: 0.5, dreh: -Math.PI / 2, neig: 0.02 },
        umgebungVon: [1, 2.2, 3],
        orteHilfe: 'oben den <strong>Bereich</strong> wählen',
        boden: 'pol',
        orte: [
            { ru: 'Па́спортный контро́ль', de: 'Passkontrolle', x: -11.9, z: 0.5, dreh: -Math.PI / 2, neig: 0.06 },
            { ru: 'Вы́дача багажа́', de: 'Gepäckausgabe', x: 1, z: 4.2, dreh: 0, neig: 0.1 },
            { ru: 'Ро́зыск багажа́', de: 'Gepäckermittlung', x: 4.9, z: 3.6, dreh: Math.PI, neig: 0.06 },
            { ru: 'Тамо́жня', de: 'Zoll', x: 5.9, z: 0.2, dreh: -Math.PI / 2, neig: 0.16 },
            { ru: 'Вы́ход', de: 'Ausgang', x: 11.4, z: -0.1, dreh: -Math.PI / 2, neig: 0.04 },
            ab.ort,
        ],
        stufen: {
            pass: { x: KONTROLLE, z: 0.72, dreh: 0, neig: -0.07 },
            gepaeck: { x: 1, z: 1.7, dreh: 0, neig: -0.12 },
            zoll: { x: 8.9, z: 0.1, dreh: -Math.PI / 2, neig: -0.04 },
            durchsagen: ab.stufeDurchsagen,
        },
        figuren: { pogranichnik: grenzer.kopfPunkt, sotrudnitsa: dame2.kopfPunkt, tamozhennik: zoellner.kopfPunkt },
        // beim Gepäck steht man erst am Band; spricht die Mitarbeiterin, geht man zu ihrem Schalter
        sprecherOrte: { sotrudnitsa: schalter },
        jedesBild(dt, _zeit, s) { verdecke(s); schaut(alleLeute, dt, s); ab.jedesBild(s); },
        stufe(name) { handtasche.visible = name === 'zoll'; ab.stufe(name); },
        aktion(name, daten) { return ab.aktion(name, daten); },
        ende() { clearInterval(bandUhr); ab.ende(); },
        teile: { stuecke, bahn },
    };
}
