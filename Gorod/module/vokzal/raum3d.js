// Bahnhof in 3D – die Bahnhofshalle: Wände mit Tor zum Bahnsteig und zwei Fenstern, Fahrkartenschalter an der Westwand,
// Abfahrtstafel an der Nordwand, Uhr unter der Decke, Bänke, Kiosk, Streckenkarte und Eingang im Süden.
// Blick von oben: Norden = −z. Der Bahnsteig mit Gleis, Zug und Himmel kommt aus raum3d_bahnsteig.js.
// Regel: Alles in der Halle lässt sich antippen und hat einen Namen – Wände, Decke, Lampen, Möbel, Schilder, Figuren.
// Die Wörter stehen in inhalt.umgebung, hier stehen nur die Flächen: k.zone('<id>', quader, opt).

import { leute } from '/static/raum3d_leute.js';
import { bahnsteig } from './raum3d_bahnsteig.js';
import { HX1, HX2, HZ1, HZ2, HH, WAND, TOR, FENSTER, FY1, FY2, TAFEL, GEH } from './raum3d_masse.js';

const DOR = { x1: -1.3, x2: 1.3, h: 2.95 };            // Eingangstür in der Südwand
const ZAHL = { x1: -10.75, x2: -10.6 };                 // Dicke der Kassenfront (Glasöffnung dort)

export default function (k) {
    const { THREE, kiste, zylinder, netz, stoff, quader, G } = k;
    const { mensch, schaut } = leute(k);
    k.grenzen(GEH.x1, GEH.z1, GEH.x2, GEH.z2);

    // ------------------------------------------------------------------ Materialien (geteilt, nicht verändern)
    const creme = stoff(0xefe4cf, 0.85), alu = stoff(0xb9bdc2, 0.35, 0.9), holz = stoff(0x8a5a3a, 0.7);
    const stein = stoff(0xd3c7ad, 0.7), stahl = stoff(0x9aa0a6, 0.4, 0.7), dunkel = stoff(0x2b2f33, 0.6);
    const eisen = stoff(0x2b2f33, 0.5, 0.6), messing = stoff(0xc9a45c, 0.35, 0.85), gehaeuse = stoff(0x2c3e50, 0.5, 0.3);
    const gruen = stoff(0x1f4e47, 0.6), rot = stoff(0xb8392b, 0.6), weiss = stoff(0xfbfbf8, 0.6);
    const ohneSchatten = (n) => { n.castShadow = false; return n; };

    // ------------------------------------------------------------------ Hilfsfunktionen
    // Welt-Lage eines Punktes (lx entlang der Länge, lz quer; th = Drehung; Sitz/Front zeigt bei th 0 nach −z)
    const welt = (cx, cz, th, lx, lz) => ({ x: cx + lx * Math.cos(th) + lz * Math.sin(th), z: cz - lx * Math.sin(th) + lz * Math.cos(th) });
    // achsenparallele Hülle eines gedrehten Quaders (Halbmaße hx entlang der Drehachse, hz quer)
    function gedrehteHuelle(cx, cz, th, hx, hz, y1, y2) {
        const ex = Math.abs(hx * Math.cos(th)) + Math.abs(hz * Math.sin(th)), ez = Math.abs(hx * Math.sin(th)) + Math.abs(hz * Math.cos(th));
        return quader(cx - ex, y1, cz - ez, cx + ex, y2, cz + ez);
    }
    // Schild mit Schrift (wie im Flughafen): Canvas-Textur, Schrift passt sich der Breite an
    function tafel(text, farbe, w, h, px = 64, fg = '#ffffff') {
        return k.bild(`vok-schild ${text} ${farbe} ${fg} ${w}x${h} ${px}`, 512, Math.round(512 * h / w), (c, cw, ch) => {
            c.fillStyle = farbe; c.fillRect(0, 0, cw, ch);
            c.fillStyle = fg; c.textAlign = 'center'; c.textBaseline = 'middle';
            let p = Math.min(px, ch * 0.62);
            do { c.font = `800 ${p}px Manrope`; p -= 2; } while (c.measureText(text).width > cw - 44 && p > 12);
            c.fillText(text, cw / 2, ch / 2 + 2);
        });
    }
    // Fläche flach an einer Wand (Vorderseite = Blickrichtung ry)
    function wandschild(bild, w, h, x, y, z, ry, leuchtet) {
        const mat = leuchtet ? new THREE.MeshBasicMaterial({ map: bild, color: new THREE.Color(1.4, 1.4, 1.4) }) : new THREE.MeshStandardMaterial({ map: bild, roughness: 0.7 });
        const p = netz(new THREE.PlaneGeometry(w, h), mat, x, y, z); p.rotation.y = ry; p.castShadow = false;
        return p;
    }
    // Holzbank: Mitte (x, z), Länge entlang der Drehung; Sitzfläche zeigt bei ry 0 nach Norden. Meldet nichts an.
    function holzbank(x, z, laenge, ry = 0) {
        const teil = (mat, lx, y, lz, w, h, d) => { const p = welt(x, z, ry, lx, lz); const m = kiste(w, h, d, mat, p.x, y, p.z); m.rotation.y = ry; return m; };
        teil(holz, 0, 0.40, 0, laenge, 0.05, 0.46);                                 // Sitz (0,45 hoch)
        teil(holz, 0, 0.45, 0.2, laenge, 0.5, 0.05);                                // Lehne bis 0,95, hinten
        [-1, 1].forEach(s => teil(eisen, s * (laenge / 2 - 0.05), 0, 0, 0.05, 0.4, 0.42));   // Eisenfüße
        return gedrehteHuelle(x, z, ry, laenge / 2, 0.25, 0, 0.95);
    }
    // Stehender Koffer, Griff oben, Rollen unten. Meldet nichts an.
    function koffer(farbe, x, z, ry = 0) {
        const mat = stoff(farbe, 0.5);
        const k1 = kiste(0.45, 0.6, 0.25, mat, x, 0.06, z); k1.rotation.y = ry;
        [-0.17, 0.17].forEach(lx => [-0.08, 0.08].forEach(lz => { const q = welt(x, z, ry, lx, lz); zylinder(0.025, 0.06, dunkel, q.x, 0, q.z, 8); }));
        const g = kiste(0.22, 0.03, 0.03, dunkel, x, 0.66, z); g.rotation.y = ry;
        return gedrehteHuelle(x, z, ry, 0.225, 0.125, 0, 0.69);
    }
    // Abfalleimer: Zylinder r 0,19, Höhe 0,72, Deckel. Meldet nichts an.
    function urne(x, z) {
        zylinder(0.19, 0.72, stahl, x, 0, z, 16);
        zylinder(0.2, 0.05, dunkel, x, 0.72, z, 16);
        return quader(x - 0.2, 0, z - 0.2, x + 0.2, 0.77, z + 0.2);
    }
    // Wandlautsprecher (Vorderseite +z lokal, bei ry π/2 nach Osten). Meldet nichts an.
    const lautBild = k.bild('vok-lautsprecher', 64, 64, (c) => {
        c.fillStyle = '#3a3f45'; c.fillRect(0, 0, 64, 64);
        c.fillStyle = '#22262a';
        for (let y = 6; y < 60; y += 6) for (let x = 6; x < 60; x += 6) { c.beginPath(); c.arc(x, y, 1.6, 0, 7); c.fill(); }
    });
    const lautMat = new THREE.MeshStandardMaterial({ map: lautBild, roughness: 0.6 });
    function lautsprecher(x, y, z, ry) {
        const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.set(0, ry, 0, 'YXZ'); k.fest.add(g);
        const b = netz(new THREE.BoxGeometry(0.36, 0.48, 0.24), [gehaeuse, gehaeuse, gehaeuse, gehaeuse, lautMat, gehaeuse], 0, 0, 0, g);
        b.rotation.x = 0.3; b.castShadow = false;
        ohneSchatten(kiste(0.06, 0.06, 0.14, alu, 0, 0.1, -0.16, g));
        return quader(x - 0.26, y - 0.26, z - 0.26, x + 0.26, y + 0.26, z + 0.26);
    }
    // Wandstück in der Ebene: laenge entlang der Wand, y1 … y2; Textur mit Sockel und grünem Band
    const wandBild = k.bild('vok-wand', 32, 512, (c) => {
        const y = (m) => 512 - m / HH * 512;
        c.fillStyle = '#efe4cf'; c.fillRect(0, 0, 32, 512);
        c.fillStyle = '#1f4e47'; c.fillRect(0, y(5.85), 32, y(5.6) - y(5.85));
        c.fillStyle = '#e8c879'; c.fillRect(0, y(5.6), 32, 3);
        c.fillStyle = '#8f949a'; c.fillRect(0, y(0.14), 32, 512 - y(0.14));
    }, { kacheln: [1, 1] });
    const wandMat = new THREE.MeshStandardMaterial({ map: wandBild, roughness: 0.92 });
    function wandplatte(laenge, y1, y2, x, z, ry) {
        const g = new THREE.PlaneGeometry(laenge, y2 - y1), uv = g.attributes.uv;
        for (let i = 0; i < uv.count; i++) uv.setY(i, (y1 + uv.getY(i) * (y2 - y1)) / HH);
        const n = netz(g, wandMat, x, (y1 + y2) / 2, z);
        n.rotation.y = ry; n.castShadow = false;
        return n;
    }

    // ------------------------------------------------------------------ Boden, Decke, Sonne
    const bodenBild = k.bild('vok-boden', 256, 256, (c) => {
        c.fillStyle = '#efe4cf'; c.fillRect(0, 0, 256, 256);
        c.fillStyle = '#d6c5a0'; c.fillRect(0, 0, 128, 128); c.fillRect(128, 128, 128, 128);
        c.fillStyle = '#a89878'; c.fillRect(0, 0, 256, 2); c.fillRect(0, 0, 2, 256); c.fillRect(0, 127, 256, 2); c.fillRect(127, 0, 2, 256);
    }, { kacheln: [24 / 1.2, 12.3 / 1.2], aniso: 16 });
    const boden = new THREE.Mesh(new THREE.PlaneGeometry(24, 12.3), new THREE.MeshStandardMaterial({ map: bodenBild, roughness: 0.45, envMapIntensity: 0.6 }));
    boden.position.set(0, 0, (HZ1 - WAND + HZ2) / 2); boden.rotation.x = -Math.PI / 2; boden.receiveShadow = true; boden.userData.einzeln = true;
    k.szene.add(boden);
    k.spiegelBoden(boden, 0.4);

    const deckeBild = k.bild('vok-decke', 128, 128, (c) => {
        c.fillStyle = '#f4efe3'; c.fillRect(0, 0, 128, 128);
        c.strokeStyle = '#d9cdb2'; c.lineWidth = 3; c.strokeRect(6, 6, 116, 116);
    }, { kacheln: [24 / 1.6, 12 / 1.6] });
    const decke = netz(new THREE.PlaneGeometry(24, 12), new THREE.MeshStandardMaterial({ map: deckeBild, roughness: 0.95 }), 0, HH, 6);
    decke.rotation.x = Math.PI / 2; decke.castShadow = false;
    k.zone('potolok', quader(HX1, HH, HZ1, HX2, HH + 0.3, HZ2));

    // Die einzige Lichtquelle: Sonne über Halle und Bahnsteig
    const sonne = new THREE.DirectionalLight(0xfff6ea, 1.3);
    sonne.position.set(3.5, 16, 3); sonne.target.position.set(0, 0, 2);
    sonne.castShadow = true;
    sonne.shadow.mapSize.set(4096, 2048);
    sonne.shadow.bias = -0.0006; sonne.shadow.normalBias = 0.025; sonne.shadow.radius = 3;
    Object.assign(sonne.shadow.camera, { left: -23, right: 23, top: 13, bottom: -13, near: 2, far: 40 });
    k.szene.add(sonne, sonne.target);

    // ------------------------------------------------------------------ Wände
    const [F1, F2] = FENSTER;
    // Nordwand (innen, z = 0): Stücke zwischen Fenstern, Tor und Tafel. Die Löcher (Fenster, Tor) melden eigene Flächen.
    const NORD = [[HX1, 0, F1.x1, HH], [F1.x1, 0, F1.x2, FY1], [F1.x1, FY2, F1.x2, HH], [F1.x2, 0, F2.x1, HH],
        [F2.x1, 0, F2.x2, FY1], [F2.x1, FY2, F2.x2, HH], [F2.x2, 0, TOR.x1, HH], [TOR.x1, TOR.h, TOR.x2, HH], [TOR.x2, 0, HX2, HH]];
    NORD.forEach(([x1, y1, x2, y2]) => {
        wandplatte(x2 - x1, y1, y2, (x1 + x2) / 2, HZ1, 0);
        k.zone('stena', quader(x1, y1, HZ1 - WAND, x2, y2, HZ1));
    });
    // Südwand mit Tür, Westwand, Ostwand
    const SUED = [[HX1, 0, DOR.x1, HH], [DOR.x2, 0, HX2, HH], [DOR.x1, DOR.h, DOR.x2, HH]];
    SUED.forEach(([x1, y1, x2, y2]) => {
        wandplatte(x2 - x1, y1, y2, (x1 + x2) / 2, HZ2, Math.PI);
        k.zone('stena', quader(x1, y1, HZ2, x2, y2, HZ2 + WAND));
    });
    wandplatte(HZ2 - HZ1, 0, HH, HX1, (HZ1 + HZ2) / 2, Math.PI / 2);
    k.zone('stena', quader(HX1 - WAND, 0, HZ1 - WAND, HX1, HH, HZ2 + WAND));
    wandplatte(HZ2 - HZ1, 0, HH, HX2, (HZ1 + HZ2) / 2, -Math.PI / 2);
    k.zone('stena', quader(HX2, 0, HZ1 - WAND, HX2 + WAND, HH, HZ2 + WAND));
    // Südwand: Eingangstür mit Glas, Leuchtschild «ВЫХОД В ГОРОД» darüber
    kiste(1.25, DOR.h - 0.05, 0.06, stoff(0x6a4a2e, 0.6), -0.65, 0, HZ2 - 0.04);
    kiste(1.25, DOR.h - 0.05, 0.06, stoff(0x6a4a2e, 0.6), 0.65, 0, HZ2 - 0.04);
    // Glasfelder im oberen Teil jedes Flügels (hellblau, nicht durchsichtig), Messinggriffe, Rahmen
    const glasTuer = stoff(0x8fc7de, 0.25);
    [-0.65, 0.65].forEach(x => ohneSchatten(kiste(1.0, 1.1, 0.02, glasTuer, x, 1.6, 11.91)));
    [-0.1, 0.1].forEach(x => ohneSchatten(kiste(0.03, 0.45, 0.04, messing, x, 0.95, 11.92)));
    ohneSchatten(kiste(0.08, DOR.h + 0.08, 0.1, alu, DOR.x1 - 0.04, 0, 11.95));
    ohneSchatten(kiste(0.08, DOR.h + 0.08, 0.1, alu, DOR.x2 + 0.04, 0, 11.95));
    ohneSchatten(kiste(DOR.x2 - DOR.x1 + 0.16, 0.08, 0.1, alu, 0, DOR.h, 11.95));
    k.zone('dver', quader(DOR.x1 - 0.06, 0, HZ2 - 0.1, DOR.x2 + 0.06, DOR.h + 0.08, HZ2));
    wandschild(tafel('ВЫХОД В ГОРОД', '#1f9a4e', 3.0, 0.45, 80), 3.0, 0.45, 0, 3.2, HZ2 - 0.012, Math.PI, true);
    k.zone('vykhod', quader(-1.5, 2.95, HZ2 - 0.1, 1.5, 3.45, HZ2));

    // Fenster der Nordwand: nur Rahmen und Sprossen (keine Scheibe). Die Öffnung ist durchsichtig: der Zug dahinter geht vor.
    FENSTER.forEach(W => {
        const cx = (W.x1 + W.x2) / 2, w = W.x2 - W.x1, h = FY2 - FY1;
        ohneSchatten(kiste(0.08, h, 0.12, alu, W.x1 + 0.04, FY1, 0.06));
        ohneSchatten(kiste(0.08, h, 0.12, alu, W.x2 - 0.04, FY1, 0.06));
        ohneSchatten(kiste(w, 0.08, 0.12, alu, cx, FY2 - 0.08, 0.06));
        ohneSchatten(kiste(w, 0.08, 0.12, alu, cx, FY1, 0.06));
        ohneSchatten(kiste(0.05, h, 0.1, alu, cx, FY1, 0.06));
        ohneSchatten(kiste(w, 0.08, 0.25, creme, cx, FY1 - 0.08, 0.12));              // helle Fensterbank
        ohneSchatten(kiste(w, 0.06, 0.1, alu, cx, 2.15, 0.06));                        // zwei waagrechte Sprossen
        ohneSchatten(kiste(w, 0.06, 0.1, alu, cx, 3.3, 0.06));
        k.zone('okno', quader(W.x1, FY1 - 0.1, -WAND, W.x2, FY2, 0.15), { durch: 40 });
    });

    // Tor zum Bahnsteig: Pfosten und Sturz; die Öffnung selbst ist durchsichtig (der Bahnsteig dahinter geht vor)
    [-3.1, 3.1].forEach(x => { kiste(0.2, TOR.h + 0.2, 0.3, stein, x, 0, 0.1); k.hindernis(x - 0.1, -0.05, x + 0.1, 0.25); });
    kiste(6.6, 0.2, 0.3, stein, 0, TOR.h, 0.1);
    k.zone('arka', quader(TOR.x1, 0, -WAND, TOR.x2, TOR.h, 0), { durch: 40 });
    k.zone('arka', quader(-3.2, 0, -0.05, -3.0, 3.6, 0.25));
    k.zone('arka', quader(3.0, 0, -0.05, 3.2, 3.6, 0.25));
    k.zone('arka', quader(-3.3, TOR.h, -0.05, 3.3, 3.6, 0.25));
    // Wegweiser «К ПОЕЗДАМ» über dem Tor, zwischen Sturz und ВОКЗАЛ-Schild
    wandschild(tafel('К ПОЕЗДАМ', '#1d3557', 2.8, 0.5, 80), 2.8, 0.5, 0, 3.85, 0.012, 0);
    k.zone('ukazatel', quader(-1.4, 3.6, 0, 1.4, 4.1, 0.1));

    // ------------------------------------------------------------------ Schild ВОКЗАЛ über dem Tor
    const vokzalBild = k.bild('vok-vokzal', 1024, 154, (c, w, h) => {
        c.fillStyle = '#1f4e47'; c.fillRect(0, 0, w, h);
        c.strokeStyle = '#e8c879'; c.lineWidth = 16; c.strokeRect(8, 8, w - 16, h - 16);
        c.lineWidth = 3; c.strokeRect(34, 32, w - 68, h - 64);
        c.fillStyle = '#e8c879'; c.textAlign = 'center'; c.textBaseline = 'middle';
        c.font = '700 104px "PT Serif", serif'; c.fillText('ВОКЗАЛ', w / 2, h / 2 + 4);
    });
    wandschild(vokzalBild, 6.0, 0.9, 0, 4.95, 0.012, 0);
    k.hotspot('hs-vokzal', quader(-3, 4.5, 0, 3, 5.4, 0.1), [0, 5.5]);

    // ------------------------------------------------------------------ Abfahrtstafel an der Nordwand (Ostteil), wird neu gezeichnet
    const TB = { x: (TAFEL.x1 + TAFEL.x2) / 2, y: (TAFEL.y1 + TAFEL.y2) / 2 };
    const tafelBild = k.bild('vok-raspisanie', 1024, 464, () => {});
    const ds = Object.assign({ fluege: [], ansagen: [] }, (k.inhalt && k.inhalt.durchsagen) || {});
    let zustand = ds.fluege.map(f => ({ ...f })), markiert = null;
    function statusFarbe(s = '') {
        if (s.startsWith('ОПАЗДЫВАЕТ')) return '#ff8a5c';
        if (s.startsWith('ОТМЕНЁН')) return '#ff6b5c';
        if (s.startsWith('ПОСАДКА') || s.startsWith('ОТПРАВЛЯЕТСЯ') || s.startsWith('ПОДАЁТСЯ')) return '#6fcf97';
        if (s.startsWith('ПУТЬ ИЗМЕНЁН')) return '#ffd166';
        return '#9fcde3';
    }
    function zeichneTafel() {
        const c = tafelBild.image.getContext('2d');
        c.fillStyle = '#14181b'; c.fillRect(0, 0, 1024, 464);
        c.fillStyle = '#1f2529'; c.fillRect(0, 0, 1024, 60);
        c.textBaseline = 'middle'; c.textAlign = 'left';
        c.fillStyle = '#ffffff'; c.font = '800 40px Manrope'; c.fillText('ОТПРАВЛЕНИЕ', 26, 32);
        c.fillStyle = '#ffd166'; c.textAlign = 'right'; c.fillText('08:05', 998, 32);
        c.textAlign = 'left'; c.font = '700 19px Manrope'; c.fillStyle = '#8fa3b0';
        [['ВРЕМЯ', 26], ['ПОЕЗД', 150], ['КУДА', 300], ['ПУТЬ', 600], ['ПРИМЕЧАНИЕ', 700]].forEach(([t, x]) => c.fillText(t, x, 80));
        zustand.forEach((f, i) => {
            const y = 116 + i * 38;
            if (f.id === markiert) { c.fillStyle = 'rgba(255,209,102,.18)'; c.fillRect(0, y - 19, 1024, 38); c.fillStyle = '#ffd166'; c.fillRect(0, y - 19, 7, 38); }
            else if (i % 2) { c.fillStyle = '#1a1f23'; c.fillRect(0, y - 19, 1024, 38); }
            c.font = '700 27px Manrope'; c.fillStyle = '#ffd166';
            c.fillText(f.zeit, 26, y); c.fillText(f.nr, 150, y); c.fillText(f.ziel, 300, y); c.fillText(String(f.gate), 618, y);
            c.fillStyle = statusFarbe(f.status);
            const st = (f.status || '') + (f.neu ? '  ' + f.neu : '');
            let p = 27;
            do { c.font = `700 ${p}px Manrope`; p--; } while (c.measureText(st).width > 300 && p > 15);
            c.fillText(st, 700, y);
        });
        tafelBild.needsUpdate = true;
    }
    zeichneTafel();
    {
        const rahmen = stoff(0x1b1f22, 0.5);
        kiste(6.8, 3.2, 0.14, rahmen, TB.x, TAFEL.y1 - 0.1, 0.07);
        const schirm = netz(new THREE.PlaneGeometry(TAFEL.x2 - TAFEL.x1 - 0.2, TAFEL.y2 - TAFEL.y1 - 0.2), new THREE.MeshBasicMaterial({ map: tafelBild, color: new THREE.Color(1.25, 1.25, 1.25) }), TB.x, TB.y, 0.152);
        schirm.castShadow = false; schirm.userData.einzeln = true;
        k.hotspot('hs-raspisanie', quader(TAFEL.x1, TAFEL.y1, 0, TAFEL.x2, TAFEL.y2, 0.15), [7.5, 5.2]);
    }

    // ------------------------------------------------------------------ Fahrkartenschalter an der Westwand
    // Hohler Einbau (x −12 … −10,6, z 3 … 9, Höhe 3): die Kassiererin sitzt drin. Fenster 1 offen, Fenster 2 mit Schild «ЗАКРЫТО».
    let kassirin;
    {
        kiste(0.1, 3.0, 6.0, creme, -11.9, 0, 6);                      // Rückwand innen hell, damit sich die Kassiererin abhebt
        kiste(1.1, 3.0, 0.1, holz, -11.25, 0, 2.95);                   // Seiten
        kiste(1.1, 3.0, 0.1, holz, -11.25, 0, 9.05);
        kiste(1.2, 0.1, 6.2, holz, -11.3, 2.9, 6);                     // Dach
        // Front (x −10,75 … −10,6) mit der Öffnung von Fenster 1 (z 4 … 5,6, y 1,05 … 2,1)
        kiste(0.15, 3.0, 1.0, holz, -10.675, 0, 3.5);
        kiste(0.15, 1.05, 1.6, holz, -10.675, 0, 4.8);
        kiste(0.15, 0.9, 1.6, holz, -10.675, 2.1, 4.8);
        kiste(0.15, 3.0, 3.4, holz, -10.675, 0, 7.3);
        ohneSchatten(kiste(0.05, 1.05, 1.6, stoff(0xa67c52, 0.7), -10.575, 1.05, 7.2));   // Klappe von Fenster 2
        kiste(0.4, 0.05, 1.6, holz, -10.4, 1.0, 4.8);                  // Ablagebretter
        kiste(0.4, 0.05, 1.6, holz, -10.4, 1.0, 7.2);
        // Gliederung der Front: Kanten, Thekenkante, helle Füllungen (2 cm vor der Front, X = Mitte der Lage)
        const X = -10.5875, leiste = stoff(0x5a3a24, 0.7), fuellung = stoff(0xa67c52, 0.7);
        ohneSchatten(kiste(0.025, 3.0, 0.08, leiste, X, 0, 3.04));
        ohneSchatten(kiste(0.025, 3.0, 0.08, leiste, X, 0, 8.96));
        ohneSchatten(kiste(0.025, 0.08, 6.0, leiste, X, 2.92, 6.0));
        ohneSchatten(kiste(0.02, 1.6, 0.7, fuellung, X, 1.2, 3.5));
        ohneSchatten(kiste(0.02, 0.8, 0.6, fuellung, X, 0.2, 5.9));
        ohneSchatten(kiste(0.02, 0.8, 0.6, fuellung, X, 0.2, 8.5));
        ohneSchatten(kiste(0.02, 0.4, 0.9, dunkel, X, 0.3, 4.8));                   // Sprechgitter unter dem Fenster
        // Messingrahmen um das offene Schalterfenster (liegt in der Glasöffnung: dort geht das Fenster vor)
        const MX = -10.53;
        ohneSchatten(kiste(0.06, 0.07, 1.6, messing, MX, 1.05, 4.8));
        ohneSchatten(kiste(0.06, 0.07, 1.6, messing, MX, 2.03, 4.8));
        ohneSchatten(kiste(0.06, 1.05, 0.07, messing, MX, 1.05, 4.04));
        ohneSchatten(kiste(0.06, 1.05, 0.07, messing, MX, 1.05, 5.53));
        wandschild(tafel('КАССА 1', '#b8392b', 1.3, 0.42, 80), 1.3, 0.42, -10.5, 2.5, 4.8, Math.PI / 2);
        wandschild(tafel('КАССА 2', '#b8392b', 1.3, 0.42, 80), 1.3, 0.42, -10.5, 2.5, 7.2, Math.PI / 2);
        wandschild(tafel('ЗАКРЫТО', '#4a4f57', 1.2, 0.3, 64), 1.2, 0.3, -10.52, 1.6, 7.2, Math.PI / 2);
        k.zone('okoshko', quader(ZAHL.x1, 1.05, 4.0, -10.48, 2.1, 5.6), { durch: 1.5, statt: 'hs-kassa' });
        // Fahrkarte auf dem Ablagebrett von Fenster 1
        kiste(0.16, 0.006, 0.22, weiss, -10.36, 1.05, 4.8).rotation.y = 0.15;
        kiste(0.16, 0.007, 0.05, rot, -10.36, 1.054, 4.8).rotation.y = 0.15;
        // Kassiererin hinter Fenster 1, auf einem Stuhl, schaut nach Osten
        kassirin = mensch({ x: -11.3, z: 4.8, ry: Math.PI / 2, sitzt: true, frau: true, oben: 0x7c5ea8, haar: 0xd9b46a, brauen: '#b8914e', arme: 'vor' });
        kiste(0.42, 0.45, 0.42, holz, -11.3, 0, 4.8);
        // Klickflächen: Schalter-Front (ohne Öffnung), Fahrkarte, Kassiererin, Scheibe (zählt als Kasse)
        k.hotspot('hs-kassa', quader(-10.9, 0, 3.0, -10.2, 3.0, 4.0), [-9.4, 6.5]);
        k.hotspot('hs-kassa', quader(-10.9, 0, 4.0, -10.2, 1.05, 5.6));
        k.hotspot('hs-kassa', quader(-10.9, 2.1, 4.0, -10.2, 3.0, 5.6));
        k.hotspot('hs-kassa', quader(-10.9, 0, 5.6, -10.2, 3.0, 9.0));
        k.hotspot('hs-kassa', quader(-11.9, 2.9, 2.9, -10.2, 3.05, 9.1));
        k.hotspot('hs-kassa', quader(-11.9, 0, 2.9, -10.2, 3.0, 3.0));
        k.hotspot('hs-kassa', quader(-11.9, 0, 9.0, -10.2, 3.0, 9.1));
        k.hotspot('hs-bilet', quader(-10.5, 1.05, 4.62, -10.22, 1.2, 4.94), [-9.5, 4.8]);
        k.hotspot('hs-kassirsha', quader(-11.5, 0.5, 4.4, -10.9, 1.55, 5.2), [-9.5, 4.8]);
        k.hindernis(-12, 2.9, -10.2, 9.1);
    }

    // ------------------------------------------------------------------ Uhr unter der Decke (Mitte, zwei Zifferblätter)
    {
        const uhrBild = k.bild('vok-uhr', 256, 256, (c) => {
            c.fillStyle = '#fbfbf8'; c.beginPath(); c.arc(128, 128, 126, 0, 7); c.fill();
            c.strokeStyle = '#2c3e50'; c.lineWidth = 6; c.beginPath(); c.arc(128, 128, 122, 0, 7); c.stroke();
            for (let i = 0; i < 12; i++) {
                const a = i * Math.PI / 6; c.lineWidth = i % 3 ? 4 : 9;
                c.beginPath(); c.moveTo(128 + Math.sin(a) * 100, 128 - Math.cos(a) * 100); c.lineTo(128 + Math.sin(a) * 114, 128 - Math.cos(a) * 114); c.stroke();
            }
            const zeiger = (a, l, b) => { c.lineWidth = b; c.lineCap = 'round'; c.beginPath(); c.moveTo(128, 128); c.lineTo(128 + Math.sin(a) * l, 128 - Math.cos(a) * l); c.stroke(); };
            zeiger((8 + 5 / 60) * Math.PI / 6, 62, 11); zeiger(5 * Math.PI / 30, 92, 6);
        });
        const uhrMat = new THREE.MeshStandardMaterial({ map: uhrBild, roughness: 0.5 });
        const ring = netz(new THREE.CylinderGeometry(0.56, 0.56, 0.1, 40), gehaeuse, 0, 4.7, 6); ring.rotation.x = Math.PI / 2;
        netz(new THREE.CircleGeometry(0.5, 40), uhrMat, 0, 4.7, 6.053).castShadow = false;
        netz(new THREE.CircleGeometry(0.5, 40), uhrMat, 0, 4.7, 5.947).rotation.y = Math.PI;
        zylinder(0.025, HH - 5.25, stahl, 0, 5.25, 6);
        k.hotspot('hs-chasy', quader(-0.6, 4.1, 5.9, 0.6, 5.3, 6.1), [0, 8.6]);
        k.hotspot('hs-chasy', quader(-0.03, 5.3, 5.97, 0.03, HH, 6.03));
    }

    // ------------------------------------------------------------------ Kronleuchter (Messingring, leuchtende Kugeln – keine Lichtquelle)
    const kerzen = new THREE.MeshBasicMaterial({ color: new THREE.Color(3.2, 2.9, 2.2) });
    [[-6, 3], [0, 3], [6, 3], [-6, 9], [0, 9], [6, 9]].forEach(([x, z]) => {
        const r = netz(new THREE.TorusGeometry(0.5, 0.03, 8, 28), messing, x, 5.25, z); r.rotation.x = Math.PI / 2;
        zylinder(0.02, HH - 5.25, messing, x, 5.25, z, 6);
        for (let i = 0; i < 10; i++) {
            const a = i / 10 * Math.PI * 2;
            ohneSchatten(netz(new THREE.SphereGeometry(0.065, 8, 6), kerzen, x + Math.cos(a) * 0.5, 5.25, z + Math.sin(a) * 0.5));
        }
        k.zone('lyustra', quader(x - 0.6, 5.0, z - 0.6, x + 0.6, HH, z + 0.6));
    });

    // ------------------------------------------------------------------ Säulen, Pflanzen
    [[-5, 4], [5, 4], [-5, 8], [5, 8]].forEach(([x, z]) => {
        zylinder(0.36, 0.12, stein, x, 0, z, 20);
        zylinder(0.3, HH - 0.12, creme, x, 0.12, z, 20);
        k.zone('kolonna', quader(x - 0.36, 0, z - 0.36, x + 0.36, HH, z + 0.36));
        k.hindernis(x - 0.36, z - 0.36, x + 0.36, z + 0.36);
    });
    const topf = stoff(0xd9d3c6, 0.6), blatt = stoff(0x3f7f4a, 0.85), blatt2 = stoff(0x5a9a5a, 0.85);
    [[-10.8, 11.0], [11.1, 11.1]].forEach(([x, z]) => {
        zylinder(0.28, 0.55, topf, x, 0, z, 16);
        for (let i = 0; i < 7; i++) {
            const a = i * 0.9, r = 0.12 + (i % 3) * 0.06;
            netz(new THREE.SphereGeometry(0.24, 8, 6), i % 2 ? blatt : blatt2, x + Math.cos(a) * r, 0.85 + (i % 4) * 0.22, z + Math.sin(a) * r).scale.set(1, 1.6, 1);
        }
        k.zone('rastenie', quader(x - 0.42, 0, z - 0.42, x + 0.42, 1.7, z + 0.42));
        k.hindernis(x - 0.34, z - 0.34, x + 0.34, z + 0.34);
    });

    // ------------------------------------------------------------------ Lautsprecher, Abfalleimer, Schilder, Plakat, Karte
    [[-7.5, 4.9, 0, 0], [-11.8, 4.2, 10.0, Math.PI / 2], [11.8, 4.2, 6.2, -Math.PI / 2]].forEach(([x, y, z, ry]) => {
        k.zone('gromkogovoritel', lautsprecher(x, y, z, ry));
    });
    [[-2.5, 10.6], [10.9, 10.9]].forEach(([x, z]) => { const b = urne(x, z); k.zone('urna', b); k.hindernis(b.min.x, b.min.z, b.max.x, b.max.z); });

    const plakatBild = k.bild('vok-plakat', 512, 704, (c, w, h) => {
        c.fillStyle = '#2b6f9e'; c.fillRect(0, 0, w, h);
        c.fillStyle = '#fbfbf8'; c.fillRect(0, 430, w, 274);
        c.fillStyle = '#1d3557'; c.fillRect(70, 300, 372, 140);
        c.fillStyle = '#c8553d'; c.fillRect(70, 300, 372, 30);
        c.fillStyle = '#fbfbf8'; for (let i = 0; i < 4; i++) c.fillRect(100 + i * 85, 340, 60, 40);
        c.fillStyle = '#ffffff'; c.font = '800 58px Manrope'; c.textAlign = 'center'; c.textBaseline = 'middle';
        c.fillText('ДАЛЬНИЕ', w / 2, 120); c.fillText('ПОЕЗДА', w / 2, 190);
        c.fillStyle = '#1d3557'; c.font = '800 44px Manrope'; c.fillText('ОТ ВОКЗАЛА', w / 2, 500);
    });
    wandschild(plakatBild, 0.8, 1.1, -11.985, 2.3, 1.5, Math.PI / 2);
    k.zone('plakat', quader(-12.0, 1.75, 1.1, -11.94, 2.85, 1.9));

    wandschild(tafel('ЗАЛ ОЖИДАНИЯ', '#1f4e47', 2.6, 0.45, 70), 2.6, 0.45, 11.985, 2.9, 8.0, -Math.PI / 2);
    k.zone('zal_ozhidaniya', quader(11.9, 2.67, 6.7, 11.98, 3.13, 9.3));

    // Streckenkarte an der Südwand (stilisiert: Umriss, Linien, Städte nach Länge/Breite)
    const karteBild = k.bild('vok-karte', 1024, 614, (c, w, h) => {
        const px = (lon) => ((lon - 18) / 164 * 0.94 + 0.03) * w, py = (lat) => ((78 - lat) / 38 * 0.84 + 0.08) * h;
        c.fillStyle = '#dbe9f2'; c.fillRect(0, 0, w, h);
        const umriss = [[28, 69.5], [40, 68], [60, 69.5], [66, 72], [80, 73], [100, 77], [120, 76], [140, 72], [160, 69], [180, 69], [180, 65],
            [170, 60], [160, 59.5], [142, 59], [135, 54], [141, 52], [138, 47], [131, 43], [134, 47], [120, 53], [107, 50], [97, 50], [88, 49],
            [80, 51], [70, 55], [60, 51], [50, 51], [47, 46], [48, 42], [40, 43], [38, 47], [32, 46], [28, 47], [28, 52], [24, 54], [21, 55],
            [21, 58], [28, 60], [30, 62], [34, 66]];
        c.beginPath(); umriss.forEach(([lo, la], i) => (i ? c.lineTo(px(lo), py(la)) : c.moveTo(px(lo), py(la)))); c.closePath();
        c.fillStyle = '#efe6d2'; c.fill(); c.strokeStyle = '#9a8f7a'; c.lineWidth = 3; c.stroke();
        const orte = { 'МОСКВА': [37.6, 55.8], 'С.-ПЕТЕРБУРГ': [30.3, 59.9], 'КАЗАНЬ': [49.1, 55.8], 'СОЧИ': [39.7, 43.6],
            'ЕКАТЕРИНБУРГ': [60.6, 56.8], 'ВЛАДИВОСТОК': [131.9, 43.1] };
        const linien = [['МОСКВА', 'С.-ПЕТЕРБУРГ'], ['МОСКВА', 'КАЗАНЬ'], ['КАЗАНЬ', 'ЕКАТЕРИНБУРГ'], ['ЕКАТЕРИНБУРГ', 'ВЛАДИВОСТОК'], ['МОСКВА', 'СОЧИ']];
        c.strokeStyle = '#c8553d'; c.lineWidth = 4; c.setLineDash([14, 8]);
        linien.forEach(([a, b]) => { c.beginPath(); c.moveTo(px(orte[a][0]), py(orte[a][1])); c.lineTo(px(orte[b][0]), py(orte[b][1])); c.stroke(); });
        c.setLineDash([]);
        c.textBaseline = 'middle'; c.textAlign = 'left';
        Object.entries(orte).forEach(([name, [lo, la]]) => {
            c.fillStyle = '#1d3557'; c.beginPath(); c.arc(px(lo), py(la), 9, 0, 7); c.fill();
            c.font = '700 26px Manrope'; c.fillStyle = '#1c1c1c'; c.fillText(name, px(lo) + 14, py(la) - 4);
        });
        c.font = '800 34px Manrope'; c.fillStyle = '#1d3557'; c.fillText('ПОЕЗДА ИЗ МОСКВЫ', 24, 40);
    });
    wandschild(karteBild, 4.0, 2.4, -5.5, 2.2, HZ2 - 0.015, Math.PI);
    k.zone('karta', quader(-7.5, 1.0, HZ2 - 0.1, -3.5, 3.4, HZ2 - 0.02));

    // ------------------------------------------------------------------ Kiosk an der Ostwand: Theke, Regal, Samowar, Verkäuferin
    let verkaeuferinRef = null;
    {
        kiste(0.6, 1.05, 2.6, holz, 10.7, 0, 3.3);                                  // Theke (x 10,4 … 11,0)
        kiste(0.66, 0.04, 2.7, stoff(0xd9d3c6, 0.4), 10.7, 1.05, 3.3);              // Thekenplatte
        kiste(0.3, 1.9, 2.6, holz, 11.65, 0, 3.3);                                  // Regal an der Ostwand
        const farben = [0xc8553d, 0x2b6f9e, 0xf2c14e, 0x2f8f83, 0xe9e7e1, 0x8a3b3b];
        for (let i = 0; i < 9; i++) ohneSchatten(zylinder(0.035, 0.24, stoff(farben[i % 6], 0.3), 11.65, 1.0 + (i % 3) * 0.3, 2.3 + i * 0.2, 8));
        // Samowar: Messingkörper, Hals und Deckelknopf (ca. 0,45 hoch)
        zylinder(0.17, 0.32, messing, 10.7, 1.05, 3.6, 20);
        zylinder(0.07, 0.1, messing, 10.7, 1.37, 3.6, 12);
        netz(new THREE.SphereGeometry(0.05, 10, 8), messing, 10.7, 1.52, 3.6);
        k.zone('samovar', quader(10.55, 1.05, 3.45, 10.85, 1.55, 3.75));
        const schild = tafel('ЧАЙ · ПИРОЖКИ', '#7a4a2b', 2.4, 0.42, 70, '#fbe9c8');
        wandschild(schild, 2.4, 0.42, 11.985, 2.7, 3.3, -Math.PI / 2);
        k.zone('kiosk', quader(11.9, 2.48, 2.1, 11.98, 2.92, 4.5));                  // Schild «ЧАЙ · ПИРОЖКИ»
        k.zone('kiosk', quader(11.0, 0, 2.0, 11.5, 1.1, 4.6));                       // Raum hinter der Theke (Füße, Boden)
        k.zone('kiosk', quader(10.4, 0, 2.0, 11.0, 1.1, 4.6));
        k.zone('kiosk', quader(11.5, 0, 2.0, 11.95, 1.95, 4.6));
        k.hindernis(10.4, 2.0, 11.9, 4.6);
        const verkaeuferin = mensch({ x: 11.25, z: 3.2, ry: -Math.PI / 2, frau: true, oben: 0xf4f1e6, schuerze: 0x7a4a2b, hose: 0x2a2f38, haar: 0x3a2418, brauen: '#3a2418', arme: 'vor' });
        k.zone('prodavshchitsa', quader(11.05, 0, 2.8, 11.45, 1.9, 3.6));
        verkaeuferinRef = verkaeuferin;
    }

    // ------------------------------------------------------------------ Bänke im Wartebereich (Ostteil) und Reisende
    const baenke = [holzbank(7.5, 9.5, 3.0, 0), holzbank(7.5, 6.6, 3.0, 0), holzbank(3.0, 9.5, 3.0, 0)];
    baenke.forEach((b, i) => {
        k.hotspot('hs-skameyka', b, i ? undefined : [7.5, 10.9]);
        k.hindernis(b.min.x, b.min.z, b.max.x, b.max.z);
    });
    {   // Bank längs der Ostwand unter dem Schild «ЗАЛ ОЖИДАНИЯ», Sitz nach Westen
        const b = holzbank(11.4, 8.0, 3.0, Math.PI / 2);
        k.hotspot('hs-skameyka', b);
        k.hindernis(b.min.x, b.min.z, b.max.x, b.max.z);
    }
    const pass1 = mensch({ x: 6.6, z: 9.5, ry: Math.PI, frau: true, sitzt: true, beine: true, oben: 0xa0523a, hose: 0x3a3f44, haar: 0x7a4a2b, brauen: '#7a4a2b', arme: 'vor' });
    const pass2 = mensch({ x: 8.4, z: 9.5, ry: Math.PI, frau: true, sitzt: true, beine: true, oben: 0x2f8f83, hose: 0x2c3e50, haar: 0x3a2418, brauen: '#3a2418', arme: 'vor' });
    k.zone('passazhirka', quader(6.3, 0, 9.2, 6.9, 1.4, 9.8));
    k.zone('passazhirka', quader(8.1, 0, 9.2, 8.7, 1.4, 9.8));
    const tasche = kiste(0.36, 0.28, 0.16, stoff(0x6a4a3a, 0.6), 5.4, 0, 9.5);
    k.zone('sumka', quader(5.22, 0, 9.42, 5.58, 0.3, 9.58));
    k.hindernis(5.2, 9.4, 5.6, 9.6);

    // Fahrgast (Mann, blaues Oberteil) schaut zur Tafel, neben ihm der rote Koffer
    const fahrgast = mensch({ x: 3.6, z: 4.6, ry: Math.PI, oben: 0x5d7f96, hose: 0x2a2f38, haar: 0x2a2420, brauen: '#2a2420', hautFarbe: '#dcae8a', haut: 0xdcae8a, arme: 'unten' });
    k.hotspot('hs-passazhir', quader(3.2, 0, 4.2, 4.0, 1.85, 5.0), [1.6, 6.6]);
    k.hindernis(3.3, 4.3, 3.9, 4.9);
    {
        const kb = koffer(0xc8553d, 3.6, 5.5, 0);
        k.zone('chemodan', kb);
        k.hindernis(kb.min.x, kb.min.z, kb.max.x, kb.max.z);
    }

    // ------------------------------------------------------------------ Wege
    // Gehen: Grenzen (GEH) und außerhalb der Halle sperren; Wegpunkte in den freien Gängen, Tor nach Norden
    k.hindernis(-21, -0.45, TOR.x1, 0.15);
    k.hindernis(TOR.x2, -0.45, 21, 0.15);
    k.hindernis(-21, 0.15, HX1, 12.5);
    k.hindernis(HX2, 0.15, 21, 12.5);
    [[0, 10.3], [-9, 1.5], [-5, 1.5], [-1, 1.5], [3, 1.5], [7, 1.5], [9.5, 1.5], [-9, 5.5], [-6.5, 5.5], [-2, 5.5], [2, 5.5],
        [7.5, 5.2], [9.5, 3.8], [-9, 8.5], [-2, 8.0], [1.0, 7.0], [3.0, 10.9], [7.5, 10.9], [9.5, 8.0], [-6, 10.9], [-9.5, 9.8],
        [1.0, 10.9], [0, 1.5], [0, -1.5]].forEach(([x, z]) => k.wegpunkt(x, z));

    // ------------------------------------------------------------------ Bahnsteig (von raum3d_bahnsteig.js)
    const bs = bahnsteig(k, { mensch, tafel, wandschild, ohneSchatten, holzbank, lautsprecher, urne, koffer, creme, alu });
    const alleLeute = [kassirin, fahrgast, pass1, pass2, verkaeuferinRef, ...bs.leute];

    // ------------------------------------------------------------------ Durchsagen aus den Lautsprechern
    // Beim Entdecken in der Halle (auch im Bahnhof überall): erste nach ca. 8 s, dann alle 35–55 s, nur wenn gerade niemand spricht.
    const band = G.durchsage ? G.durchsage.band(k.huelle) : null;
    let stufe = '', laeuft = false, reihe = [], naechste = performance.now() + 8000;
    const ruhe = () => (Stimmen.ruhe ? Stimmen.ruhe() : 10000);
    if (band) band.beiZu = () => { naechste = performance.now() + 40000; };
    async function ansage() {
        if (!ds.ansagen.length) return;
        if (!reihe.length) {
            reihe = G.mischen(ds.ansagen);
            zustand = ds.fluege.map(f => ({ ...f })); markiert = null; zeichneTafel(); k.fordere();
        }
        const a = reihe.shift();
        laeuft = true;
        if (markiert) { markiert = null; zeichneTafel(); k.fordere(); }
        const ok = await G.durchsage.spiele(a, band, { stimmeErsatz: ds.stimme_ersatz });
        laeuft = false;
        if (!ok || !band.offen || !(stufe === 'entdecken' || stufe === '')) return;
        const id = G.durchsage.tafelNach(zustand, a);
        if (id) { markiert = id; zeichneTafel(); k.fordere(); }
        band.spaeterWeg(9000);
    }
    const uhrDurchsage = setInterval(() => {
        if (!band || laeuft || document.hidden) return;
        if (!(stufe === 'entdecken' || stufe === '')) return;
        const jetzt = performance.now();
        if (jetzt < naechste || ruhe() < 4000 || !Stimmen.darfTon()) return;
        naechste = jetzt + 35000 + Math.random() * 20000;
        ansage();
    }, 1000);

    return {
        // Wer aus dem Zug aussteigt (Modul poezd setzt Gorod.ankunft), steht auf dem Bahnsteig vor der Wagentür
        start: (() => {
            const amZug = window.Gorod && window.Gorod.ankunft === 'bahnsteig';
            if (amZug) delete window.Gorod.ankunft;
            return amZug ? { x: 1.5, z: -3.4, dreh: 0, neig: 0 } : { x: 0, z: 10.3, dreh: 0, neig: 0.05 };
        })(),
        umgebungVon: [0, 2.2, 6],
        orteHilfe: 'oben den <strong>Bereich</strong> wählen',
        boden: (x, z) => (z < -0.3 ? 'perron' : 'pol'),
        bodenNurInnen: true,
        orte: [
            { ru: 'Ка́сса', de: 'Fahrkartenschalter', x: -9.5, z: 4.8, dreh: Math.PI / 2, neig: 0.05 },
            { ru: 'Расписа́ние', de: 'Fahrplan', x: 7.5, z: 5.2, dreh: 0, neig: 0.22 },
            { ru: 'Зал ожида́ния', de: 'Wartesaal', x: 7.5, z: 10.8, dreh: Math.PI, neig: 0.05 },
            ...bs.orte,
        ],
        stufen: {
            fahrkarte: { x: -9.5, z: 4.8, dreh: Math.PI / 2, neig: -0.12 },
            fahrplan: { x: 7.5, z: 5.2, dreh: 0, neig: 0.22 },
            durchsagen: { x: 7.5, z: 5.2, dreh: 0, neig: 0.22 },
            ...bs.stufen,
        },
        figuren: { kassirsha: kassirin.kopfPunkt, ...bs.figuren },
        jedesBild(dt, zeit, s) { schaut(alleLeute, dt, s); bs.jedesBild(dt, zeit, s); },
        stufe(name) {
            const alt = stufe;
            stufe = name;
            if (name === 'entdecken' && alt !== 'entdecken') naechste = Math.max(naechste, performance.now() + 8000);
            if (band && name !== 'entdecken' && (band.offen || laeuft)) {
                if (laeuft) { G.durchsage.abbrechen(); Stimmen.stop(); }
                band.weg();
            }
            bs.stufe(name);
        },
        aktion(name, daten) {
            if (name === 'tafel') { zustand = daten.zustand.map(f => ({ ...f })); markiert = daten.neu; zeichneTafel(); k.fordere(); return true; }
        },
        ende() {
            clearInterval(uhrDurchsage);
            if (band) { if (laeuft) Stimmen.stop(); band.ende(); }
            bs.ende();
        },
    };
}
