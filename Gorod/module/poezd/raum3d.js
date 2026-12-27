// Zug von innen in 3D – Wagen 7 (Купе́) und Wagen 6 (Speisewagen) samt den Übergängen 7|6 und 6|5.
// Wagen 5, 8 und 9 baut raum3d_klassen.js (Schnittstelle: klassen(k, { M, THREE })).
// Blick von oben: der Zug liegt entlang der x-Achse, Osten = +x, Norden = −z. Wagen 7: Abteile im Norden, Seitengang im Süden.
// Wände, Möbel und Kleinkram kommen als Modelle aus Blender, mit gebackenem Licht (werkzeuge/zug_blender/LIESMICH.md). Hier stehen nur
// die Klickflächen, Wege, Menschen, Schilder und alles Bewegliche. Wer etwas verschiebt, ändert beides: wagen<nr>.py und die Fläche hier.
// Regel: Alles lässt sich antippen und hat einen Namen. Die Wörter stehen in inhalt.umgebung, hier stehen nur die Flächen.

import { leute } from '/static/raum3d_leute.js';
import { ladeModelle, stelleAuf } from '/static/raum3d_modell.js';
import { klassen } from './raum3d_klassen.js';
import { Z2, H, GANG_Z, TAMBUR, UEBERGANG, LIEGE, W5, W6, W7, W8, W9, W7_TEILE, GEH, START } from './raum3d_masse.js';

const TW = 0.08;                                          // Wanddicke
const KUPE = W7_TEILE.kupe;                               // [[x1, x2] …] Abteil I … IV
const RUN = { x1: -11.7, x2: 1.55, z1: 2.55, z2: 3.15 }; // roter Läufer im Gang
const P_W = -11.76, P_O = 1.66;                          // Mitte der Trennwände zwischen Vorraum und Gang
const OEFF = { a: 2.3, b: 3.4, y2: 2.2 };                // Öffnung in diesen Trennwänden (z, bis zur Südwand)
const BX = [6.5, 8.5, 10.5];                             // Tischgruppen im Speisewagen (Mitte x)

const WAGEN = ['wagen9', 'wagen8', 'wagen7', 'wagen6', 'wagen5'];
let daten = null;
export async function vorab() { daten = daten || await ladeModelle('/module/poezd/modell/', WAGEN); }

export default function (k) {
    const { THREE, netz, stoff, quader, G } = k;
    const { mensch, schaut } = leute(k);
    k.grenzen(GEH.x1, GEH.z1, GEH.x2, GEH.z2);
    const modelle = stelleAuf(k, daten);

    // ------------------------------------------------------------------ Materialien (geteilt, nicht verändern)
    const dunkel = stoff(0x2b2f33, 0.6), chrom = stoff(0xd5d9dd, 0.25, 0.9), rot = stoff(0xc0392b, 0.5);

    // ------------------------------------------------------------------ Hilfsfunktionen
    const bx = (cx, y1, cz, w, h, d) => quader(cx - w / 2, y1, cz - d / 2, cx + w / 2, y1 + h, cz + d / 2);
    const zn = (id, box, opt) => k.zone(id, box, opt);
    const hs = (id, box, von, auch) => k.hotspot(id, box, von, auch);
    const hinder = (x1, z1, x2, z2) => k.hindernis(x1, z1, x2, z2);
    const gW7 = new THREE.Group(), gW6 = new THREE.Group();          // Bewegliches je Wagen (wird fern ausgeblendet)
    k.szene.add(gW7, gW6);

    // Wand entlang x (Nord-, Südwand, Trennwand) mit Löchern { a, b, y1, y2 }; zone = Name des Drumherums, sperre = auch Hindernis
    function wandX(zc, d, x1, x2, loecher = [], o = {}) {
        const za = zc - d / 2, zb = zc + d / 2, zone = o.zone || 'stena';
        const stueck = (a, b, y1, y2, sperrt) => {
            if (b - a < 0.01 || y2 - y1 < 0.01) return;
            zn(zone, quader(a, y1, za, b, y2, zb));
            if (o.sperre && sperrt) hinder(a, za, b, zb);
        };
        let x = x1;
        loecher.slice().sort((p, q) => p.a - q.a).forEach(l => {
            stueck(x, l.a, 0, H, true);
            stueck(l.a, l.b, 0, l.y1, true);
            stueck(l.a, l.b, l.y2, H, false);
            x = l.b;
        });
        stueck(x, x2, 0, H, true);
    }
    // Wand entlang z (Stirnwände, Abteilwände) mit Löchern in z
    function wandZ(xc, d, z1, z2, loecher = [], o = {}) {
        const xa = xc - d / 2, xb = xc + d / 2, zone = o.zone || 'stena';
        const stueck = (a, b, y1, y2, sperrt) => {
            if (b - a < 0.01 || y2 - y1 < 0.01) return;
            zn(zone, quader(xa, y1, a, xb, y2, b));
            if (o.sperre && sperrt) hinder(xa, a, xb, b);
        };
        let z = z1;
        loecher.slice().sort((p, q) => p.a - q.a).forEach(l => {
            stueck(z, l.a, 0, H, true);
            stueck(l.a, l.b, 0, l.y1, true);
            stueck(l.a, l.b, l.y2, H, false);
            z = l.b;
        });
        stueck(z, z2, 0, H, true);
    }

    // ------------------------------------------------------------------ Bilder
    // Schilder: ein Bild mit allen Zeilen, jedes Schild nimmt sich seine Zeile (ein Material, ein Zeichenaufruf)
    const SCH = [   // [Schlüssel, Text, Hintergrund, Schrift, Breite m, Höhe m]
        ['vagon7', 'ВАГОН 7 · КУПЕ', '#1f6b4a', '#ffffff', 0.9, 0.2],
        ['tualet', 'ТУАЛЕТ', '#2c3e50', '#ffffff', 0.5, 0.14],
        ['svobodno', 'СВОБОДНО', '#1f9a4e', '#ffffff', 0.34, 0.09],
        ['k1', '1 · 1–4', '#1d3557', '#ffd166', 0.34, 0.17],
        ['k2', '2 · 5–8', '#1d3557', '#ffd166', 0.34, 0.17],
        ['k3', '3 · 9–12', '#1d3557', '#ffd166', 0.34, 0.17],
        ['k4', '4 · 13–16', '#1d3557', '#ffd166', 0.34, 0.17],
        ['restoran', 'РЕСТОРАН', '#7a2f33', '#f2d9a0', 2.2, 0.34],
        ['vagon6', 'ВАГОН 6 · РЕСТОРАН', '#7a2f33', '#f2d9a0', 0.9, 0.2],
        ['kukhnya', 'КУХНЯ', '#3a3f45', '#ffffff', 0.5, 0.14],
        ['provodnik', 'ПРОВОДНИК', '#4a1a1c', '#f2d9a0', 0.6, 0.14],
        ['menyu', 'МЕНЮ', '#7a2f33', '#f2d9a0', 0.1, 0.035],
        ['vykhod', 'ВЫХОД', '#1f9a4e', '#ffffff', 0.4, 0.12],
    ];
    const schIdx = Object.fromEntries(SCH.map((s, i) => [s[0], i]));
    const schAtlas = k.bild('zug-schilder', 1024, 128 * SCH.length, (c) => {
        SCH.forEach(([, t, bg, fg, w, h], i) => {
            c.save();
            c.translate(0, i * 128);
            const sx = 8 / (w / h), lw = 1024 / sx;                   // das Zeilenbild (8 : 1) wird aufs Schild gestaucht – hier gegengleich gezeichnet
            c.scale(sx, 1);
            c.fillStyle = bg; c.fillRect(0, 0, lw, 128);
            c.strokeStyle = fg; c.globalAlpha = 0.55; c.lineWidth = 4; c.strokeRect(6, 6, lw - 12, 116); c.globalAlpha = 1;
            c.fillStyle = fg; c.textAlign = 'center'; c.textBaseline = 'middle';
            let p = 84;
            do { c.font = `800 ${p}px Manrope`; p -= 2; } while (c.measureText(t).width > lw - 40 && p > 14);
            c.fillText(t, lw / 2, 66);
            c.restore();
        });
    });
    const schMat = new THREE.MeshStandardMaterial({ map: schAtlas, roughness: 0.6 });
    // Schild an die Wand: ry 0 = Vorderseite nach Süden (+z), π = nach Norden, π/2 = nach Osten, −π/2 = nach Westen
    function schild(key, x, y, z, ry = 0) {
        const i = schIdx[key], [, , , , w, h] = SCH[i], n = SCH.length, pad = 3 / (128 * n);
        const g = new THREE.PlaneGeometry(w, h), uv = g.attributes.uv;
        for (let j = 0; j < uv.count; j++) uv.setY(j, 1 - (i + 1) / n + pad + uv.getY(j) * (1 / n - 2 * pad));
        const m = netz(g, schMat, x, y, z); m.rotation.y = ry; m.castShadow = false;
        return m;
    }
    // Platznummern 1 … 16 in einem Bild (4 × 4 Felder)
    const zahlAtlas = k.bild('zug-zahlen', 512, 512, (c) => {
        for (let nr = 1; nr <= 16; nr++) {
            const x = ((nr - 1) % 4) * 128, y = Math.floor((nr - 1) / 4) * 128;
            c.fillStyle = '#1d3557'; c.fillRect(x, y, 128, 128);
            c.strokeStyle = '#ffd166'; c.lineWidth = 6; c.strokeRect(x + 6, y + 6, 116, 116);
            c.fillStyle = '#ffffff'; c.font = '800 ' + (nr > 9 ? 66 : 84) + 'px Manrope'; c.textAlign = 'center'; c.textBaseline = 'middle';
            c.fillText(String(nr), x + 64, y + 68);
        }
    });
    const zahlMat = new THREE.MeshStandardMaterial({ map: zahlAtlas, roughness: 0.6 });
    function zahlPlatte(nr, x, y, z) {
        const g = new THREE.PlaneGeometry(0.1, 0.1), uv = g.attributes.uv;
        const sp = (nr - 1) % 4, zl = Math.floor((nr - 1) / 4);
        for (let j = 0; j < uv.count; j++) uv.setXY(j, (sp + uv.getX(j)) / 4, 1 - (zl + 1) / 4 + uv.getY(j) / 4);
        const m = netz(g, zahlMat, x, y, z); m.castShadow = false;
        return m;
    }

    // ------------------------------------------------------------------ Licht: eine Richtung von oben, der Rest kommt aus der Umgebung
    const sonne = new THREE.DirectionalLight(0xfff4e6, 0.9);
    sonne.position.set(-3, 12, 5);
    k.szene.add(sonne);

    // ------------------------------------------------------------------ Lampen
    function lampe(x, z, laenge = 0.6, breit = 0.12) {
        zn('lampa', bx(x, H - 0.07, z, laenge + 0.08, 0.07, breit + 0.08));
    }

    // ------------------------------------------------------------------ Fenster (nur Rahmen – dahinter die gemalte Landschaft)
    // seite 'N' (z = 0) oder 'S' (z = Z2); a … b in x, y1 … y2
    function fensterRahmen(seite, a, b, y1, y2) {
        const z0 = seite === 'N' ? 0 : Z2, s = seite === 'N' ? 1 : -1, t = 0.07, zm = z0 + s * t / 2, e = 0.05;
        const rand = (x1, ya, x2, yb, tief) => zn('okno', quader(x1, ya, Math.min(z0, z0 + s * tief), x2, yb, Math.max(z0, z0 + s * tief)));
        rand(a, y1, a + e, y2, t); rand(b - e, y1, b, y2, t); rand(a, y2 - e, b, y2, t);
        rand(a - 0.05, y1 - 0.03, b + 0.05, y1 + 0.02, t + 0.07);                   // Fensterbrett
        // Die Öffnung selbst ist durchsichtig: dahinter gehen Wald und Himmel vor
        zn('okno', seite === 'N' ? quader(a + e, y1, -0.1, b - e, y2 - e, 0) : quader(a + e, y1, Z2, b - e, y2 - e, Z2 + 0.1), { durch: 9 });
    }
    function vorhaenge(a, b, y1, y2) {          // zwei Gardinen am Nordfenster
        [[a - 0.14, a], [b, b + 0.14]].forEach(([x1, x2]) => {
            zn('zanaveska', quader(x1, y1, 0.07, x2, y2, 0.125));
        });
    }

    // ================================================================== WAGEN 7 – Hülle
    const x7a = W7.x1, x7b = W7.x2;
    zn('potolok', quader(x7a, H - 0.03, 0, x7b, H + 0.05, Z2));

    // Nordwand: Fenster der vier Abteile und des Schaffnerabteils
    const FN = [...KUPE.map(([a, b]) => { const c = (a + b) / 2; return [c - 0.5, c + 0.5]; }), [-0.9, 0.1]];
    wandX(-TW / 2, TW, x7a, x7b, FN.map(([a, b]) => ({ a, b, y1: 0.95, y2: 2.0 })));
    FN.forEach(([a, b]) => fensterRahmen('N', a, b, 0.95, 2.0));
    KUPE.forEach(([a, b]) => { const c = (a + b) / 2; vorhaenge(c - 0.5, c + 0.5, 0.85, 2.15); });
    // Südwand (Gangseite): Fenster, dazu die Außentür im östlichen Vorraum
    const FS = KUPE.map(([a, b]) => { const c = (a + b) / 2; return [c - 0.6, c + 0.6]; });
    wandX(Z2 + TW / 2, TW, x7a, x7b, [...FS.map(([a, b]) => ({ a, b, y1: 1.0, y2: 2.0 })), { a: 1.95, b: 2.85, y1: 0, y2: 2.05 }]);
    FS.forEach(([a, b]) => fensterRahmen('S', a, b, 1.0, 2.0));
    // Trennwand Abteile | Gang mit den Türöffnungen (bis zur Decke offen) und der Halbtür des Schaffnerabteils
    wandX(GANG_Z + TW / 2, TW, -11.8, 0.6, [
        ...KUPE.map(([a, b]) => { const c = (a + b) / 2; return { a: c - 0.7, b: c + 0.7, y1: 0, y2: H }; }),
        { a: -0.9, b: 0.1, y1: 1.0, y2: 2.05 },
        { a: -11.36, b: -10.64, y1: 0, y2: 2.0 },             // Tür zur Toilette (offen)
    ], { sperre: true });
    // Abteilwände zwischen den Abteilen, am Schaffnerabteil und an der Toilette
    [-10.2, -8.0, -5.8, -3.6, -1.4, 0.6].forEach(x => wandZ(x, TW, 0, GANG_Z, [], { sperre: true }));
    // Wände der Vorräume (mit breiter Öffnung zum Gang) und Stirnwände mit dem Übergang
    wandZ(P_W, TW, 0, Z2, [{ a: OEFF.a, b: OEFF.b, y1: 0, y2: OEFF.y2 }], { sperre: true });
    wandZ(P_O, TW, 0, Z2, [{ a: 0.75, b: OEFF.b, y1: 0, y2: OEFF.y2 }], { sperre: true });
    wandZ(x7a - TW / 2, TW, 0, Z2, [{ a: UEBERGANG.z1, b: UEBERGANG.z2, y1: 0, y2: UEBERGANG.h }], { sperre: true });
    wandZ(x7b + TW / 2, TW, 0, Z2, [{ a: UEBERGANG.z1, b: UEBERGANG.z2, y1: 0, y2: UEBERGANG.h }], { sperre: true });

    // Lampen
    [-10.9, -8.7, -6.5, -4.3, -2.1, 0.2].forEach(x => lampe(x, 2.84));
    KUPE.forEach(([a, b]) => lampe((a + b) / 2, 1.0, 0.5, 0.14));
    lampe(-0.4, 1.0, 0.5, 0.14); lampe(1.1, 1.2, 0.5, 0.14); lampe(2.4, 1.7); lampe(-12.4, 1.7);
    // Lautsprechergitter an der Decke im Gang (nur Gitter, Drumherum ist die Decke)
    {
        const gitter = k.bild('zug-gitter', 64, 64, (c) => {
            c.fillStyle = '#3a3f45'; c.fillRect(0, 0, 64, 64); c.fillStyle = '#1d2024';
            for (let y = 6; y < 60; y += 8) for (let x = 6; x < 60; x += 8) { c.beginPath(); c.arc(x, y, 2, 0, 7); c.fill(); }
        });
        [-7.6, -2.8].forEach(x => {
            const m = netz(new THREE.PlaneGeometry(0.32, 0.32), new THREE.MeshStandardMaterial({ map: gitter, roughness: 0.7 }), x, H - 0.01, 2.84);
            m.rotation.x = Math.PI / 2; m.castShadow = false; m.userData.einzeln = true;
        });
    }

    // ------------------------------------------------------------------ Gang: Handlauf, Koffer, Schilder
    zn('poruchen', quader(-11.7, 0.84, Z2 - 0.1, 1.55, 0.92, Z2 - 0.03));
    // Koffer im Gang vor Abteil II (steht an der Südwand)
    hs('hs-chemodan', quader(-3.92, 0, 3.17, -3.38, 0.76, 3.4), [-3.65, 2.7]);

    // ================================================================== WAGEN 7 – Abteile
    const LIEGEN = {};                                         // nr → { x (Mitte), top }
    [1, 0, 2, 3].forEach(i => {       // Abteil II zuerst: seine Flächen tragen bei den Wörtern den Tipp
        const [a, b] = KUPE[i];
        const c = (a + b) / 2, n0 = 4 * i, voll = i === 1;
        const OST = [b - 0.04 - LIEGE.breit, b - 0.04], WEST = [a + 0.04, a + 0.04 + LIEGE.breit];
        const zA = 0.04, zE = 0.04 + LIEGE.lang;
        [[n0 + 4, WEST, true], [n0 + 1, OST, false], [n0 + 2, OST, true], [n0 + 3, WEST, false]].forEach(([nr, xr, oben]) => {
            const xm = (xr[0] + xr[1]) / 2, top = oben ? LIEGE.oben : LIEGE.unten, ost = xr === OST;
            LIEGEN[nr] = { x: xm, top, zu: [c, 2.9] };
            if (!oben) hinder(xr[0], zA, xr[1], zE);
            // Matratze, aufgerollt am Türende (auf Platz 7 sitzt der Mitreisende, dort liegt sie ausgebreitet darunter)
            if (!(voll && nr === n0 + 3)) {
                zn('matras', quader(xm - 0.32, top, zE - 0.25, xm + 0.32, top + 0.19, zE - 0.03));
            }
            // Platznummer am Ende der Liege, zum Gang gewandt
            const py = oben ? top - 0.075 : 0.3, pz = oben ? zE + 0.034 : zE + 0.004;
            zahlPlatte(nr, xm, py, pz);
            zn('nomer', quader(xm - 0.055, py - 0.055, zE, xm + 0.055, py + 0.055, pz + 0.02));
            // Klickflächen
            hs('hs-polka', oben ? quader(xr[0], top - 0.18, zA, xr[1], top + 0.02, zE) : quader(xr[0], 0, zA, xr[1], top + 0.02, zE), voll && nr === n0 + 4 ? [c, 2.45] : undefined);
            k.ziel(`ziel-m7-${nr}`, oben ? quader(xr[0], 1.3, zA, xr[1], 2.05, zE) : quader(xr[0], 0, zA, xr[1], 1.05, zE), [c, 2.9]);
        });

        // Tischchen am Fenster (zwischen den Liegen)
        const tx1 = c - 0.41, tx2 = c + 0.41;
        hinder(tx1, 0, tx2, 0.47);
        hs('hs-stolik', quader(tx1, 0, 0, tx2, 0.75, 0.47), voll ? [c, 2.45] : undefined);
        // Gepäckablage über der Tür (die Öffnung ist bis zur Decke offen: man sieht sie vom Gang)
        zn('bagazhnaya_polka', quader(c - 0.7, 1.95, 1.58, c + 0.7, 2.1, 2.2));
        // Türrahmen, Schiebetür (zur Seite geschoben), Schild mit Abteil- und Platznummern
        [-0.7, 0.7].forEach(dx => { zn('dver', quader(c + dx - 0.025, 0, 2.28, c + dx + 0.025, H, 2.37)); });
        hinder(c + 0.4, 2.2, c + 1.02, 2.32);
        const panel = quader(c + 0.4, 0, 2.28, c + 1.02, 2.0, 2.34);
        const sx = a + 0.2, sKey = 'k' + (i + 1);
        schild(sKey, sx, 1.75, 2.285, 0);
        const sBox = quader(sx - 0.17, 1.665, 2.28, sx + 0.17, 1.835, 2.31);
        if (i === 0 || i === 2) { hs('hs-kupe', sBox, i === 0 ? [c, 2.9] : undefined); hs('hs-kupe', panel); }
        else { zn('nomer', sBox); zn('dver', panel); }
        // Leselampen über den oberen Liegen (nur im eigenen Abteil), Lampenkörper an der Nordwand
        if (voll) {
            [c - 0.78, c + 0.78].forEach(x => {
                zn('lampa', quader(x - 0.09, 1.88, 0, x + 0.09, 1.99, 0.07));
            });
        }
        // Spiegel an der Schiebetür von Abteil II
        if (voll) {
            zn('zerkalo', quader(c + 0.58, 0.88, 2.34, c + 0.84, 1.82, 2.37));
        }
    });

    // ------------------------------------------------------------------ Abteil II (x −5,8 … −3,6): voll ausgestattet
    {
        const [a, b] = KUPE[1], c = (a + b) / 2;
        const ostX = LIEGEN[5].x, westX = LIEGEN[7].x;
        // Bettwäsche-Paket auf Liege 5, Kissen und Decke auf Liege 7
        hs('hs-belyo', quader(ostX - 0.18, LIEGE.unten, 1.14, ostX + 0.18, LIEGE.unten + 0.17, 1.62), [c, 2.8]);
        hs('hs-podushka', quader(westX - 0.22, LIEGE.unten, 0.94, westX + 0.22, LIEGE.unten + 0.14, 1.26), [c, 2.45]);
        hs('hs-odeyalo', quader(westX - 0.26, LIEGE.unten, 1.49, westX + 0.26, LIEGE.unten + 0.12, 1.91), [c, 2.8]);
        // Trittleiter zur oberen Liege (am Türende der Liegen 5 und 6)
        hinder(-4.4, 1.98, -4.12, 2.06);
        zn('lestnitsa', quader(-4.41, 0, 1.99, -4.11, 1.64, 2.06));
        // Tischchen: Teeglas im Halter, Buch
        const px = c + 0.2;
        hs('hs-podstakannik', bx(px, 0.75, 0.2, 0.1, 0.15, 0.1), [c, 2.75]);
        zn('kniga', bx(c - 0.18, 0.75, 0.22, 0.13, 0.03, 0.19));
        // Steckdose an der Wand über dem Tischchen
        zn('rozetka', quader(c - 0.38, 0.76, 0, c - 0.22, 0.92, 0.06));
        // Kleiderbügel (oben) und Haken (darunter) an der Nordwand links vom Fenster
        zn('veshalka', quader(-5.78, 1.64, 0, -5.46, 1.84, 0.12));
        zn('kryuchok', quader(-5.65, 1.25, 0, -5.43, 1.4, 0.12));
        // Zweite Hakenleiste auf der Gangseite neben der Tür (zum Aufhängen im Vorbeigehen)
        zn('kryuchok', quader(a + 0.03, 1.25, 2.28, a + 0.37, 1.4, 2.4));
        // Netz an der Ostwand über Liege 5 (südlicher Teil, vom Gang gut zu sehen)
        zn('setka', quader(-3.77, 0.82, 1.1, -3.64, 1.32, 1.8));
        // Verstau-Ziele
        k.ziel('ziel-pod-polku', quader(-4.29, 0, 1.0, -3.64, 0.5, 1.94), [c, 2.7]);
        k.ziel('ziel-bagazhnaya-polka', quader(c - 0.7, 1.95, 1.58, c + 0.7, 2.5, 2.2), [c, 2.8]);
        k.ziel('ziel-kryuchok', quader(-5.6, 1.24, 0, -5.44, 1.4, 0.16), [c, 2.7]);
        k.ziel('ziel-veshalka', quader(-5.8, 1.62, 0, -5.46, 1.86, 0.2), [c, 2.7]);
        k.ziel('ziel-stolik', quader(c - 0.41, 0.7, 0, c + 0.41, 1.1, 0.47), [c, 2.7]);
        k.ziel('ziel-setka', quader(-3.8, 0.8, 1.05, -3.64, 1.34, 1.85), [c, 2.7]);
    }
    // Kleinkram in den anderen Abteilen (nur Drumherum)
    {
        const c4 = (KUPE[3][0] + KUPE[3][1]) / 2;
        // III: Tasche auf Liege 11 (Westseite unten)
        zn('sumka', quader(LIEGEN[11].x - 0.2, LIEGE.unten, 1.52, LIEGEN[11].x + 0.2, LIEGE.unten + 0.36, 1.72));
        // IV: Rucksack auf Liege 13, Zeitung auf dem Tischchen, Jacke an der Nordwand
        zn('ryukzak', quader(LIEGEN[13].x - 0.16, LIEGE.unten, 1.3, LIEGEN[13].x + 0.16, LIEGE.unten + 0.43, 1.5));
        zn('gazeta', bx(c4 - 0.12, 0.75, 0.22, 0.2, 0.03, 0.26));
        zn('kurtka', quader(c4 - 0.97, 1.0, 0.04, c4 - 0.59, 1.52, 0.16));
    }

    // ================================================================== WAGEN 7 – Schaffnerabteil, Titan, Toilette
    const SX = -0.4;
    let provodnitsa, sosed, sosedka;
    {
        // Halbtür: unten geschlossen, darauf eine Theke, darüber offen
        hinder(SX - 0.55, 2.2, SX + 0.55, 2.5);
        zn('stoyka', quader(SX - 0.55, 0, 2.28, SX + 0.55, 1.04, 2.5));
        // Tablett mit Teegläsern auf der Theke
        [SX + 0.12, SX + 0.28].forEach(x => {
            zn('stakan', bx(x, 1.055, 2.39, 0.08, 0.12, 0.08));
        });
        schild('provodnik', SX, 2.3, 2.285, 0);
        zn('tablichka', quader(SX - 0.3, 2.23, 2.28, SX + 0.3, 2.37, 2.31));
        provodnitsa = mensch({ x: SX, z: 1.8, ry: 0, frau: true, oben: 0x7a2f33, hose: 0x2a2a2e, haar: 0x6a4a2e, brauen: '#6a4a2e', kappe: { farbe: 0x7a2f33, band: 0x4a1a1c }, schulter: 0xd6a446, halstuch: 0xe9e4d6, arme: 'vor' });
        gW7.add(provodnitsa.g);
        hs('hs-provodnitsa', quader(SX - 0.3, 0.5, 1.55, SX + 0.3, 1.85, 2.05), [SX, 3.0]);

        // Titan im nördlichen Winkel hinter dem Schaffnerabteil
        hs('hs-titan', quader(0.76, 0.86, 0.06, 1.44, 2.05, 0.64), [1.13, 1.7]);
        hs('hs-titan', quader(0.75, 0, 0.02, 1.45, 0.86, 0.62));
        hinder(0.75, 0.02, 1.45, 0.64);

        // Toilette: offene Tür im Gang, Schild und Anzeige darüber, dahinter der Raum mit WC, Waschbecken, Spiegel
        schild('tualet', -11.0, 2.28, 2.29, 0);
        schild('svobodno', -11.0, 2.13, 2.29, 0);
        zn('tablichka', quader(-11.26, 2.08, 2.28, -10.74, 2.36, 2.31));
        hs('hs-tualet', quader(-11.26, 0, 0.03, -10.74, 0.9, 0.68), [-11.0, 2.9]);
        hinder(-11.3, 0, -10.7, 0.7);
        zn('dver', quader(-11.4, 0, 1.46, -11.35, 2.0, 2.18)); hinder(-11.42, 1.46, -11.34, 2.2);
        zn('rakovina', quader(-10.64, 0, 0.82, -10.24, 0.97, 1.32)); hinder(-10.66, 0.8, -10.2, 1.34);
        zn('mylo', quader(-10.37, 0.81, 1.21, -10.27, 0.86, 1.33));
        zn('zerkalo', quader(-10.28, 1.3, 0.84, -10.24, 1.95, 1.3));
        zn('bumaga', quader(-11.7, 0.73, 0.6, -11.55, 0.87, 0.83));
        zn('okno', quader(-11.32, 1.36, 0, -10.68, 1.96, 0.05));
        lampe(-11.0, 1.15, 0.5, 0.14);
        k.wegpunkt(-11.0, 2.9); k.wegpunkt(-11.0, 1.8);
    }

    // ================================================================== WAGEN 7 – Vorräume
    {
        // Östlicher Vorraum: Außentür, Notbremse, Feuerlöscher, Mülleimer, Wagenschild
        zn('dver', quader(1.92, 0, 3.3, 2.88, 2.1, 3.4));
        schild('vykhod', 2.4, 2.3, 3.395, Math.PI);
        zn('tablichka', quader(2.2, 2.24, 3.35, 2.6, 2.36, 3.4));
        schild('vagon7', 2.4, 2.05, 0.012, 0);
        zn('tablichka', quader(1.95, 1.94, 0, 2.85, 2.16, 0.05));
        hs('hs-stopkran', quader(2.2, 1.3, 0, 2.6, 1.62, 0.14), [2.4, 1.7]);
        zn('ognetushitel', quader(1.74, 0.5, 0.46, 1.9, 1.08, 0.64));
        zn('musor', quader(2.65, 0, 0.12, 2.99, 0.6, 0.44));
        // Westlicher Vorraum: Wagenschild
        schild('vagon7', -12.4, 2.05, 0.012, 0);
        zn('tablichka', quader(-12.85, 1.94, 0, -11.95, 2.16, 0.05));
    }

    // ================================================================== Mitreisende in Abteil II
    {
        const c = (KUPE[1][0] + KUPE[1][1]) / 2, ostX = LIEGEN[5].x, westX = LIEGEN[7].x;
        sosed = mensch({ x: westX + 0.03, z: 0.52, ry: Math.PI / 2, sitzt: true, beine: true, oben: 0x5d7f96, hose: 0x2a2f38, haar: 0x2a2420, brauen: '#2a2420', hautFarbe: '#dcae8a', haut: 0xdcae8a, arme: 'vor' });
        sosedka = mensch({ x: ostX - 0.02, z: 0.74, ry: -Math.PI / 2, sitzt: true, beine: true, frau: true, oben: 0xb5523b, hose: 0x3a3f44, haar: 0xd9b46a, brauen: '#b8914e', arme: 'vor' });
        gW7.add(sosed.g, sosedka.g);
        hs('hs-poputchik', quader(westX - 0.22, 0.45, 0.3, westX + 0.5, 1.5, 0.76), [c, 2.5]);
        zn('passazhirka', quader(ostX - 0.52, 0.45, 0.5, ostX + 0.22, 1.5, 0.96));
    }

    // ================================================================== Übergänge 7|6 und 6|5
    function uebergang(x1, x2) {
        const z1 = UEBERGANG.z1, z2 = UEBERGANG.z2, h = UEBERGANG.h;
        zn('perekhod', quader(x1, 0, z1 - 0.03, x2, h, z1));
        zn('perekhod', quader(x1, 0, z2, x2, h, z2 + 0.03));
        zn('perekhod', quader(x1, h, z1 - 0.03, x2, h + 0.04, z2 + 0.03));
        hinder(x1, -0.5, x2, z1 - 0.01);
        hinder(x1, z2 + 0.01, x2, Z2 + 0.5);
    }
    uebergang(W7.x2, W6.x1);
    uebergang(W6.x2, W5.x1);

    // ================================================================== WAGEN 6 – Speisewagen
    const x6a = W6.x1, x6b = W6.x2;
    zn('potolok', quader(x6a, H - 0.03, 0, x6b, H + 0.05, Z2));
    const FW = BX.map(cx => [cx - 0.5, cx + 0.5]);
    wandX(-TW / 2, TW, x6a, x6b, FW.map(([a, b]) => ({ a, b, y1: 0.95, y2: 2.0 })));
    FW.forEach(([a, b]) => { fensterRahmen('N', a, b, 0.95, 2.0); vorhaenge(a, b, 1.35, 2.1); });
    wandX(Z2 + TW / 2, TW, x6a, x6b, FW.map(([a, b]) => ({ a, b, y1: 0.95, y2: 2.0 })));
    FW.forEach(([a, b]) => fensterRahmen('S', a, b, 0.95, 2.0));
    wandZ(x6a - TW / 2 + 0.0, TW, 0, Z2, [{ a: UEBERGANG.z1, b: UEBERGANG.z2, y1: 0, y2: UEBERGANG.h }], { sperre: true });
    wandZ(x6b + TW / 2, TW, 0, Z2, [{ a: UEBERGANG.z1, b: UEBERGANG.z2, y1: 0, y2: UEBERGANG.h }], { sperre: true });
    [5.0, 7.1, 9.2, 11.3, 13.4, 15.4].forEach(x => lampe(x, 1.8));
    lampe(4.5, 0.4, 0.4, 0.1);

    // Tischgruppen: Tisch mit Decke, zwei Bänke, Geschirr, Blumen – nord = an der Nordwand, sonst an der Südwand
    const gast = [];
    function gruppe(cx, nord, o = {}) {
        const s = nord ? 1 : -1, zb = nord ? 0 : Z2, zm = zb + s * 0.4;
        zn('stol', quader(cx - 0.2, 0, zm - 0.2, cx + 0.2, 0.6, zm + 0.2));
        zn('skatert', quader(cx - 0.39, 0.6, zm - 0.41, cx + 0.39, 0.77, zm + 0.41));
        [-1, 1].forEach(sd => {
            zn('divan', quader(cx + sd * 0.4 - (sd > 0 ? 0 : 0.46), 0, zm - 0.4, cx + sd * 0.4 + (sd > 0 ? 0.46 : 0), 0.97, zm + 0.4));
            // Teller, Glas
            const px = cx + sd * 0.2;
            zn('tarelka', bx(px, 0.77, zm, 0.21, 0.04, 0.21));
            zn('stakan', bx(px, 0.77, zm + s * 0.25, 0.07, 0.1, 0.07));
        });
        hinder(cx - 0.88, nord ? 0 : Z2 - 0.82, cx + 0.88, nord ? 0.82 : Z2);
        if (o.menue) {
            schild('menyu', cx, 0.77 + 0.1, zm + s * 0.0075, nord ? 0 : Math.PI);
            hs('hs-menyu', quader(cx - 0.08, 0.77, zm - 0.04, cx + 0.08, 0.96, zm + 0.04), [cx, 1.9]);
        } else if (o.zeitung) {
            zn('gazeta', bx(cx, 0.77, zm, 0.2, 0.03, 0.28));
        } else {
            zn('tsvety', bx(cx, 0.77, zm, 0.12, 0.26, 0.1));
        }
        if (o.flasche) { zn('butylka', bx(cx, 0.77, zm + s * 0.28, 0.09, 0.24, 0.09)); }
        if (o.gast) {
            const p = mensch({ ...o.gast.o, x: cx + o.gast.sd * 0.65, z: zm, ry: o.gast.sd < 0 ? Math.PI / 2 : -Math.PI / 2, sitzt: true, beine: true, arme: 'vor' });
            gW6.add(p.g); gast.push(p);
            zn(o.gast.o.frau ? 'passazhirka' : 'passazhir', quader(cx + o.gast.sd * 0.65 - 0.3, 0.45, zm - 0.3, cx + o.gast.sd * 0.65 + 0.3, 1.5, zm + 0.3));
        }
    }
    gruppe(BX[0], true, { flasche: true });
    gruppe(BX[1], true, { gast: { sd: -1, o: { oben: 0x4f6b8a, hose: 0x2a2f38, haar: 0x2a2420, brauen: '#2a2420' } } });
    gruppe(BX[2], true, { menue: true });
    gruppe(BX[0], false, { gast: { sd: 1, o: { frau: true, oben: 0x2f8f83, hose: 0x2c3e50, haar: 0x3a2418, brauen: '#3a2418' } } });
    gruppe(BX[1], false, { zeitung: true });
    gruppe(BX[2], false, { flasche: true });

    // Theke an der Südwand mit Regal dahinter, der Kellner dahinter
    const KX = 13.0;
    let ofitsiant;
    {
        hinder(KX - 1.15, 2.3, KX + 1.15, 2.9);
        zn('stoyka', quader(KX - 1.15, 0, 2.3, KX + 1.15, 1.05, 2.9));
        [KX - 0.7, KX - 0.4, KX + 0.9].forEach(x => {
            zn('stakan', bx(x, 1.05, 2.6, 0.08, 0.1, 0.08));
        });
        // Regal mit Flaschen an der Südwand
        for (let i = 0; i < 7; i++) {
            const x = KX - 0.8 + i * 0.27, y = i % 2 ? 1.62 : 1.25;
            zn('butylka', bx(x, y + 0.03, Z2 - 0.08, 0.08, 0.24, 0.08));
        }
        schild('restoran', KX, 2.15, Z2 - 0.012, Math.PI);
        hs('hs-restoran', quader(KX - 1.1, 1.98, Z2 - 0.06, KX + 1.1, 2.32, Z2), [KX, 1.6]);
        ofitsiant = mensch({ x: KX - 0.05, z: 3.04, ry: Math.PI, oben: 0xf6f4ee, hose: 0x1c1c22, krawatte: 0x1c1c22, kragen: 0xffffff, haar: 0x2a2420, brauen: '#2a2420', arme: 'vor' });
        gW6.add(ofitsiant.g);
        hs('hs-ofitsiant', quader(KX - 0.3, 0.5, 2.82, KX + 0.2, 1.85, 3.3), [KX, 1.95]);
        // Schild am Eingang des Speisewagens (westlicher Vorraum)
        schild('vagon6', 4.6, 2.05, 0.012, 0);
        hs('hs-restoran', quader(4.15, 1.94, 0, 5.05, 2.16, 0.05));
    }
    // Küche: Wand mit Durchreiche, dahinter Herd und Tisch
    {
        const KA = 11.4, KB = 14.8, KZ = 1.14;
        wandX(KZ, TW, KA, KB, [{ a: 12.4, b: 13.6, y1: 0.95, y2: 1.75 }], { zone: 'kukhnya', sperre: true });
        wandZ(KA, TW, 0, KZ, [], { zone: 'kukhnya', sperre: true });
        wandZ(KB, TW, 0, KZ, [], { zone: 'kukhnya', sperre: true });
        zn('kukhnya', quader(12.4, 0.93, KZ + 0.04, 13.6, 1.0, KZ + 0.26));
        zn('tarelka', bx(12.8, 0.99, KZ + 0.15, 0.21, 0.04, 0.21));
        schild('kukhnya', 13.0, 1.95, KZ + TW / 2 + 0.012, 0);
        zn('tablichka', quader(12.75, 1.88, KZ + TW / 2, 13.25, 2.02, KZ + TW / 2 + 0.03));
        // Inneres: Edelstahltisch, Herd mit Töpfen, Abzugshaube
        zn('kukhnya', quader(12.25, 0, 0.15, 13.75, 0.88, 0.75));
        zn('kukhnya', quader(12.95, 0.88, 0.2, 13.65, 1.16, 0.7));
        zn('kukhnya', quader(12.8, 1.8, 0.03, 13.8, 2.3, 0.53));
        zn('kukhnya', quader(12.25, 0, 0.0, 14.75, 2.6, 0.12));       // Rückwand der Küche
    }
    // Mülleimer im östlichen Vorraum
    zn('musor', quader(15.33, 0, 2.78, 15.67, 0.6, 3.12));

    // ================================================================== Landschaft vor den Fenstern (zieht vorbei)
    const LX1 = x7a - 1, LX2 = 17.5, LB = LX2 - LX1;
    function landBild(name, seed, pal) {
        return k.bild(name, 1024, 512, (c, w, h) => {
            let sd = seed; const r = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
            const dup = (fn) => { fn(0); fn(-w); fn(w); };                 // nahtlos
            const g = c.createLinearGradient(0, 0, 0, 300); g.addColorStop(0, pal.himmel1); g.addColorStop(1, pal.himmel2);
            c.fillStyle = g; c.fillRect(0, 0, w, 300);
            for (let i = 0; i < 7; i++) {
                const x = r() * w, y = 40 + r() * 120, sc = 0.7 + r() * 0.9;
                dup(o => { c.fillStyle = 'rgba(255,255,255,.85)'; [[0, 0, 60, 18], [-44, 8, 40, 13], [46, 6, 44, 14], [8, -9, 38, 15]].forEach(([dx, dy, rx, ry]) => { c.beginPath(); c.ellipse(x + o + dx * sc, y + dy * sc, rx * sc, ry * sc, 0, 0, 7); c.fill(); }); });
            }
            c.fillStyle = pal.huegel; c.beginPath(); c.moveTo(0, h);
            for (let x = 0; x <= w; x += 8) c.lineTo(x, 262 + 16 * Math.sin(x / w * Math.PI * 4 + 1) + 9 * Math.sin(x / w * Math.PI * 10));
            c.lineTo(w, h); c.closePath(); c.fill();
            const f = c.createLinearGradient(0, 296, 0, 512); f.addColorStop(0, pal.feld1); f.addColorStop(0.45, pal.feld2); f.addColorStop(1, pal.feld3);
            c.fillStyle = f; c.fillRect(0, 300, w, 212);
            c.strokeStyle = 'rgba(0,0,0,.10)'; c.lineWidth = 3;
            for (let i = 0; i < 46; i++) { const x = r() * w, y = 310 + r() * 190; dup(o => { c.beginPath(); c.moveTo(x + o, y); c.lineTo(x + o + 40 + r() * 30, y + 5); c.stroke(); }); }
            // Häuser
            for (let i = 0; i < 4; i++) {
                const x = 80 + i * 250 + r() * 80;
                dup(o => {
                    c.fillStyle = '#e8dcc0'; c.fillRect(x + o, 282, 40, 24);
                    c.fillStyle = '#a63d2f'; c.beginPath(); c.moveTo(x + o - 6, 282); c.lineTo(x + o + 20, 262); c.lineTo(x + o + 46, 282); c.fill();
                    c.fillStyle = '#4a6a86'; c.fillRect(x + o + 8, 290, 8, 8);
                });
            }
            // Wald: Nadelbäume dunkel, Birken hell
            for (let i = 0; i < 90; i++) {
                const x = r() * w, hh = 40 + r() * 70, bw = 14 + r() * 14, birke = r() < 0.28;
                dup(o => {
                    if (birke) {
                        c.fillStyle = '#e9e6dc'; c.fillRect(x + o - 2, 302 - hh * 0.7, 4, hh * 0.7);
                        c.fillStyle = pal.birke; c.beginPath(); c.ellipse(x + o, 302 - hh * 0.8, bw * 0.8, hh * 0.38, 0, 0, 7); c.fill();
                    } else {
                        c.fillStyle = r() < 0.5 ? pal.baum1 : pal.baum2;
                        for (let t = 0; t < 3; t++) { c.beginPath(); c.moveTo(x + o - bw + t * 3, 302 - t * hh * 0.28); c.lineTo(x + o, 302 - hh + t * hh * 0.18); c.lineTo(x + o + bw - t * 3, 302 - t * hh * 0.28); c.fill(); }
                    }
                });
            }
            // Zaunpfähle vorn
            c.fillStyle = '#4a4036';
            for (let x = 0; x < w; x += 128) { c.fillRect(x + 8, 440, 9, 72); c.fillRect(x - 128 + 8, 440, 9, 72); }
            c.fillRect(0, 462, w, 6); c.fillRect(0, 488, w, 6);
        }, { kacheln: [LB / 10, 1] });
    }
    const palN = { himmel1: '#5da8e0', himmel2: '#cfe9f5', huegel: '#8fb3a8', feld1: '#b9c46a', feld2: '#86ac5a', feld3: '#5e8a40', baum1: '#2d5a3a', baum2: '#3a6e46', birke: '#7fb15a' };
    const palS = { himmel1: '#6aaee3', himmel2: '#dcecf2', huegel: '#9ab0b8', feld1: '#d9b95c', feld2: '#9aa85a', feld3: '#6e8a42', baum1: '#35603a', baum2: '#496f3a', birke: '#c9b24a' };
    const landN = landBild('zug-land-nord', 1234567, palN), landS = landBild('zug-land-sued', 7654321, palS);
    {
        const bauen = (tex, z, ry) => {
            const m = netz(new THREE.PlaneGeometry(LB, 5), new THREE.MeshBasicMaterial({ map: tex }), (LX1 + LX2) / 2, 2.5, z);
            m.rotation.y = ry; m.castShadow = false; m.receiveShadow = false; m.userData.einzeln = true;
        };
        bauen(landN, -1.5, 0);
        bauen(landS, Z2 + 1.5, Math.PI);
        [-1.5, Z2 + 1.5].forEach(z => {
            zn('les', quader(LX1, 0, z - 0.03, LX2, 2.25, z + 0.03), { hinterGlas: true });
            zn('nebo', quader(LX1, 2.25, z - 0.03, LX2, 5, z + 0.03), { hinterGlas: true });
        });
    }
    let pos = { x: START.x, z: START.z };
    let landZeit = performance.now();
    const landUhr = setInterval(() => {
        const jetzt = performance.now(), dt = Math.min(0.2, (jetzt - landZeit) / 1000);
        landZeit = jetzt;
        if (!rollt || document.hidden || pos.x < x7a - 1.5 || pos.x > 17.5) return;
        landN.offset.x += dt * 0.3;
        landS.offset.x -= dt * 0.3;
        k.fordere(1);
    }, 50);

    // ================================================================== Fahrt nach St. Petersburg (Stufe poezdka): Halt am Bahnsteig, Tageszeit
    let rollt = true;
    const LICHT = { tag: 0xffffff, morgen: 0xffdcc4, abend: 0xc89484, nacht: 0x39446a, polar: 0xc4d0f0 };
    // Winter (Fahrt nach Murmansk): die gemalte Landschaft wird verschneit übermalt, oben Polarnacht mit Polarlicht; das Sommerbild bleibt als Kopie
    const sommer = new Map();
    let winter = false;
    let polarbild = false;                                    // Polarlicht: der Himmel reicht tief herunter, damit man ihn durchs Kupéfenster sieht
    function jahreszeit(an, polar = false) {
        if (an === winter && polar === polarbild) return;
        winter = an; polarbild = polar;
        [landN, landS, kl.landschaftsBild].forEach(tex => {
            if (!tex) return;
            const cv = tex.image, c = cv.getContext('2d'), w = cv.width, h = cv.height, hz = an && polar ? h * 0.86 : (tex.userData.horizont || 0.58) * h;
            if (!sommer.has(tex)) { const q = document.createElement('canvas'); q.width = w; q.height = h; q.getContext('2d').drawImage(cv, 0, 0); sommer.set(tex, q); }
            c.clearRect(0, 0, w, h);
            c.save();
            c.filter = an ? 'saturate(0.15) brightness(1.15)' : 'none';
            c.drawImage(sommer.get(tex), 0, 0);
            c.filter = 'none';
            if (an) {
                const himmel = c.createLinearGradient(0, 0, 0, hz); himmel.addColorStop(0, 'rgba(8,14,46,.96)'); himmel.addColorStop(1, polar ? 'rgb(30,44,92)' : 'rgba(46,62,112,.72)');
                c.fillStyle = himmel; c.fillRect(0, 0, w, hz - h * 0.09);
                const rand = c.createLinearGradient(0, hz - h * 0.09, 0, hz); rand.addColorStop(0, polar ? 'rgb(30,44,92)' : 'rgba(46,62,112,.72)'); rand.addColorStop(1, polar ? 'rgb(58,76,128)' : 'rgba(46,62,112,.1)');
                c.fillStyle = rand; c.fillRect(0, hz - h * 0.09, w, h * 0.09);
                [['rgba(90,255,170,.34)', 0.28, 0], ['rgba(150,120,255,.30)', 0.42, 2.1], ['rgba(90,255,200,.22)', 0.55, 4]].forEach(([farbe, hoehe, phase]) => {
                    c.strokeStyle = farbe; c.lineWidth = h * 0.05; c.beginPath();
                    if (polar) { hoehe = 0.78 + hoehe * 0.14; c.strokeStyle = farbe.replace(/[\d.]+\)$/, '.75)'); }
                    for (let x = 0; x <= w; x += 8) { const y = hz * hoehe + Math.sin(x / w * Math.PI * 6 + phase) * h * 0.04; x ? c.lineTo(x, y) : c.moveTo(x, y); }
                    c.stroke();
                });
                const schnee = c.createLinearGradient(0, hz, 0, h); schnee.addColorStop(0, 'rgba(206,220,242,.55)'); schnee.addColorStop(1, 'rgba(244,248,255,.9)');
                c.fillStyle = schnee; c.fillRect(0, hz, w, h - hz);
                let sd = 99; const r = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
                // Winterwald: dunkle Tannen mit Schnee auf den Zweigen (nahtlos, die Textur wiederholt sich)
                const tanne = (x, fuss, hoch) => [-w, 0, w].forEach(o => {
                    for (let k = 0; k < 3; k++) {
                        const y = fuss - hoch * (0.12 + k * 0.26), b = hoch * (0.27 - k * 0.06), spitze = y - hoch * 0.4;
                        c.fillStyle = k % 2 ? '#1f3d38' : '#24463f'; c.beginPath(); c.moveTo(x + o - b, y); c.lineTo(x + o, spitze); c.lineTo(x + o + b, y); c.fill();
                        c.fillStyle = '#eef4fc'; c.beginPath(); c.moveTo(x + o - b * 0.45, spitze + (y - spitze) * 0.55); c.lineTo(x + o, spitze); c.lineTo(x + o + b * 0.45, spitze + (y - spitze) * 0.55); c.lineTo(x + o, spitze + (y - spitze) * 0.38); c.fill();
                    }
                });
                // auch unterhalb des Horizonts: durchs Kupéfenster blickt man leicht nach unten; hintere Reihen zuerst
                Array.from({ length: Math.round(w / (h * 0.04)) }, () => [r() * w, r(), r()]).sort((p, q) => p[1] - q[1])
                    .forEach(([x, tief, gr]) => tanne(x, hz + tief * h * (polar ? 0.1 : 0.2), h * (0.07 + gr * 0.1 + tief * 0.06) * (polar ? 0.55 : 1)));
                c.fillStyle = 'rgba(255,255,255,.85)';
                for (let i = 0; i < 260; i++) { c.beginPath(); c.arc(r() * w, r() * h, 1 + r() * 2.2, 0, 7); c.fill(); }
            }
            c.restore();
            tex.needsUpdate = true;
        });
    }
    const HALT_ORTE = {                                        // Standplätze der Stufe; alle mit Blick aus einem Fenster
        abteil: { x: -4.7, z: 2.95, dreh: 0, neig: -0.2 },           // von der Tür: Gesichter der Mitreisenden und das Fenster
        gang: { x: -2.5, z: 2.45, dreh: Math.PI, neig: 0.0 },
        sitz: { x: -29.1, z: 1.75, dreh: 0, neig: -0.05 },
        abteil_halt: { x: -4.7, z: 1.15, dreh: 0, neig: 0.02 },      // nah ans Fenster: Bahnhof und Schild
        sitz_halt: { x: -29.1, z: 1.1, dreh: 0, neig: -0.02 },
    };
    let haltOrt = '';
    const SX1 = W9.x1 - 9, SX2 = W5.x2 + 9, SL = SX2 - SX1, SH = 3;
    let stationName = '';
    const stationBild = k.bild('zug-station', 1024, 384, () => {}, { kacheln: [SL / 8, 1] });
    // Jeder Halt sieht anders aus. Die Mitte der Kachel (px 512 ± 140) ist das, was man durchs Fenster sieht: dort Schild, Uhr, Leute, Bank.
    // Die beiden Endbahnhöfe mit Uhrturm (Leningrader und Moskauer Bahnhof), Petersburg dazu mit Bahnsteighalle; Twer und Bologoje schlicht.
    const BAHNHOF = {
        'МОСКВА': { wand: '#e6d3a8', dach: '#5f7d6a', boden: '#9a9c9e', schild: '#7a1f2b', turm: true, leute: ['#8a3b3b', '#2f4f6f', '#4f6f3f'] },
        'ТВЕРЬ': { wand: '#b9d3c1', dach: '#7a6a5a', boden: '#a8a29a', schild: '#1f5c46', giebel: true, leute: ['#c07a2a', '#40406a'] },
        'БОЛОГОЕ': { wand: '#b5654a', dach: '#3d4246', boden: '#8f9196', schild: '#1d3557', ziegel: true, leute: ['#2e6e6a', '#7a4a7a'] },
        'ПЕТРОЗАВОДСК': { wand: '#d9c48f', dach: '#5a6a7a', boden: '#dfe6ee', schild: '#14365c', giebel: true, turm: true, leute: ['#5a3a2a', '#2f4f6f', '#7a3a3a'] },
        'КАНДАЛАКША': { wand: '#9fb3c4', dach: '#3d4a58', boden: '#e4ebf2', schild: '#1d3557', leute: ['#404a5a', '#8a3b3b'] },
        'МУРМАНСК': { wand: '#e0cfa8', dach: '#46586a', boden: '#e8eef5', schild: '#14365c', turm: true, leute: ['#4d6340', '#2f3f5f', '#8a5a32'] },
        'САНКТ-ПЕТЕРБУРГ': { wand: '#d8c9b4', dach: '#4a6076', boden: '#b4b2ad', schild: '#14365c', turm: true, halle: true, leute: ['#8a2f4a', '#2f3f5f', '#5a5a5a', '#a0682a'] },
    };
    function zeichneStation(name) {
        const c = stationBild.image.getContext('2d'), w = 1024, h = 384, py = (y) => h - y / SH * h, st = BAHNHOF[name] || BAHNHOF['ТВЕРЬ'];
        const feld = (x1, x2, y1, y2, farbe) => { c.fillStyle = farbe; c.fillRect(x1, py(y2), x2 - x1, py(y1) - py(y2)); };
        const dreieck = (x1, x2, y, spitze, farbe) => { c.fillStyle = farbe; c.beginPath(); c.moveTo(x1, py(y)); c.lineTo((x1 + x2) / 2, py(spitze)); c.lineTo(x2, py(y)); c.closePath(); c.fill(); };
        const fenster = (x, y1, y2, bogen) => {
            feld(x - 4, x + 32, y1 - 0.04, y2 + 0.04, '#f4efe2'); feld(x, x + 28, y1, y2, '#ffd98a');
            if (bogen) { c.fillStyle = '#ffd98a'; c.beginPath(); c.arc(x + 14, py(y2), 14, Math.PI, 0); c.fill(); }
        };
        c.clearRect(0, 0, w, h);
        // Gebäude
        const oben = st.ziegel ? 2.05 : 2.3;
        feld(150, 880, 0.8, oben, st.wand);
        if (st.ziegel) { c.fillStyle = 'rgba(255,255,255,.22)'; for (let y = 0.9; y < oben; y += 0.12) c.fillRect(150, py(y), 730, 2); }
        feld(130, 900, oben, oben + 0.14, st.dach);
        if (st.giebel) { dreieck(360, 664, oben + 0.14, 2.85, st.dach); dreieck(400, 624, oben + 0.14, 2.7, '#f4efe2'); }
        if (st.turm) {
            feld(468, 556, oben, 2.72, st.wand); dreieck(458, 566, 2.72, 2.98, st.dach);
            c.fillStyle = '#fff'; c.beginPath(); c.arc(512, py(2.52), 19, 0, 7); c.fill();
        }
        for (let x = 176; x < 860; x += 62) fenster(x, 1.15, st.ziegel ? 1.7 : 1.9, st.turm);
        if (st.halle) {                                       // Bahnsteighalle: Bogenträger und Glasdach
            c.strokeStyle = '#3c4a57'; c.lineWidth = 7;
            for (let x = -64; x < w; x += 256) {
                c.beginPath(); c.moveTo(x + 64, py(0.8)); c.lineTo(x + 64, py(2.2)); c.quadraticCurveTo(x + 192, py(3.45), x + 320, py(2.2)); c.stroke();
            }
            c.fillStyle = 'rgba(170,205,225,.55)'; c.fillRect(0, 0, w, py(2.72));
            c.lineWidth = 3; for (let x = 0; x < w; x += 64) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, py(2.72)); c.stroke(); }
            c.fillStyle = '#3c4a57'; c.fillRect(0, py(2.74), w, 6);
        }
        // Bahnsteig
        feld(0, w, 0, 0.82, st.boden); feld(0, w, 0.82, 0.86, '#d4d6d4'); feld(0, w, 0.62, 0.68, '#e8c23a');
        // Laternen, Uhr am Mast, Bank
        [200, 340, 830].forEach(x => { feld(x - 4, x + 4, 0.82, 2.15, '#2d3133'); c.fillStyle = '#ffe9a8'; c.beginPath(); c.arc(x, py(2.2), 13, 0, 7); c.fill(); });
        const uhr = (x, y) => {
            c.fillStyle = '#fff'; c.beginPath(); c.arc(x, py(y), 18, 0, 7); c.fill();
            c.strokeStyle = '#22262a'; c.lineWidth = 4; c.stroke();
            c.lineWidth = 3; c.beginPath(); c.moveTo(x, py(y) - 12); c.lineTo(x, py(y)); c.lineTo(x + 9, py(y) + 3); c.stroke();
        };
        feld(653, 659, 0.82, 1.8, '#2d3133'); uhr(656, 1.93);
        feld(440, 540, 1.02, 1.1, '#8a5a30'); feld(440, 540, 1.18, 1.28, '#8a5a30'); feld(448, 456, 0.82, 1.28, '#4a3018'); feld(524, 532, 0.82, 1.28, '#4a3018');
        // Wartende
        const mensch_ = (x, farbe, gross) => {
            feld(x - 10, x - 2, 0.72, 1.05, '#2a2d33'); feld(x + 2, x + 10, 0.72, 1.05, '#2a2d33');
            c.fillStyle = farbe; c.beginPath(); c.roundRect(x - 15, py(1.05 + gross * 0.45), 30, gross * 0.45 * 128, 9); c.fill();
            const ky = py(1.16 + gross * 0.45);
            c.fillStyle = '#e0b48c'; c.beginPath(); c.arc(x, ky, 12, 0, 7); c.fill();
            c.fillStyle = '#2a2320';                                             // Augen und Mund
            [-4, 4].forEach(dx => { c.beginPath(); c.arc(x + dx, ky - 2, 1.8, 0, 7); c.fill(); });
            c.strokeStyle = '#7a3a30'; c.lineWidth = 1.8; c.beginPath(); c.arc(x, ky + 2, 4.5, 0.35, Math.PI - 0.35); c.stroke();
        };
        st.leute.forEach((f, i) => mensch_([386, 639, 735, 295][i], f, i % 2 ? 0.85 : 1));
        feld(560, 578, 0.72, 0.95, '#6a4a2a');                 // Koffer
        if (winter) {                                          // Schnee auf Dach, Lampen und Bahnsteigkante
            feld(130, 900, oben + 0.14, oben + 0.21, '#f4f8ff'); feld(0, w, 0.86, 0.9, '#f4f8ff'); feld(440, 540, 1.28, 1.33, '#f4f8ff');
            [200, 340, 830].forEach(x => feld(x - 14, x + 14, 2.29, 2.33, '#f4f8ff'));
        }
        // Stationsschild: schmal genug für ein Fenster, lange Namen zweizeilig
        const zeilen = name.includes('-') ? [name.split('-')[0] + '-', name.split('-')[1]] : [name];
        const y1 = zeilen.length > 1 ? 1.28 : 1.34, y2 = 1.74;        // ganz unter dem Querholm des Kupéfensters (von der Kamera aus bei 1,78 m)
        feld(404, 620, y1, y2, st.schild);
        c.strokeStyle = '#fff'; c.lineWidth = 4; c.strokeRect(409, py(y2) + 5, 206, py(y1) - py(y2) - 10);
        c.fillStyle = '#fff'; c.textAlign = 'center'; c.textBaseline = 'middle';
        let p = zeilen.length > 1 ? 20 : 34; do { c.font = `800 ${p}px Manrope`; p -= 2; } while (Math.max(...zeilen.map(t => c.measureText(t).width)) > 188 && p > 16);
        zeilen.forEach((t, i) => c.fillText(t, 512, py((y1 + y2) / 2) + (i - (zeilen.length - 1) / 2) * 21));
        stationBild.needsUpdate = true;
    }
    const stationMat = new THREE.MeshBasicMaterial({ map: stationBild, alphaTest: 0.5 });
    const stationNetze = [[-1.45, 0], [Z2 + 1.45, Math.PI]].map(([z, ry]) => {
        const m = netz(new THREE.PlaneGeometry(SL, SH), stationMat, (SX1 + SX2) / 2, SH / 2, z);
        m.rotation.y = ry; m.castShadow = false; m.receiveShadow = false; m.userData.einzeln = true; m.visible = false;
        return m;
    });
    function halt(name) {
        stationName = name || '';
        if (stationName) zeichneStation(stationName);
        stationNetze.forEach(m => { m.visible = !!stationName; });
    }
    halt('');
    function reise(d) {
        const licht = LICHT[(d && d.licht) || 'tag'];
        rollt = !d || d.faehrt !== false;
        landN.userData.farbe = licht;
        k.szene.traverse(o => { const m = o.isMesh && o.material; if (m && m.map && (m.map === landN || m.map === landS)) m.color.set(licht); });
        stationMat.color.set(licht).lerp(new THREE.Color(0xffffff), 0.35);
        jahreszeit(!!(d && d.winter), !!d && d.licht === 'polar');
        halt(d && d.halt);
        if (kl.fahrt) kl.fahrt(rollt, licht);
        const ort = d && d.ort ? (d.ort === 'sitz' ? 'sitz' : 'abteil') + (d.halt ? '_halt' : '') : '';
        if (ort && d.halt) stationBild.offset.x = ((0.5 - (HALT_ORTE[ort].x - SX1) / 8) % 1 + 1) % 1;    // das Schild steht genau vor dem Fenster
        if (ort && ort !== haltOrt) k.geheZu(HALT_ORTE[ort], true);
        haltOrt = ort;
        k.fordere();
    }

    // ================================================================== Fahrplan-Aushang (marshrut) an der Südwand beim Titan
    const ds = Object.assign({ fluege: [], ansagen: [] }, (k.inhalt && k.inhalt.durchsagen) || {});
    let zustand = ds.fluege.map(f => ({ ...f })), markiert = null;
    const ohneAkzent = (t) => String(t || '').replace(/́/g, '').toUpperCase();
    const statusFarbe = (s = '') => (s.startsWith('ОПАЗДЫВАЕТ') ? '#ff8a5c' : s.startsWith('ОТМЕНЁН') ? '#ff6b5c' : s.startsWith('ПОСАДКА') || s.startsWith('ОТПРАВЛЯЕТСЯ') || s.startsWith('ПОДАЁТСЯ') ? '#6fcf97' : s.startsWith('ПУТЬ ИЗМЕНЁН') ? '#ffd166' : '#9fcde3');
    const aushang = k.bild('zug-marshrut', 1024, 420, () => {});
    function zeichneAushang() {
        const c = aushang.image.getContext('2d');
        c.fillStyle = '#14181b'; c.fillRect(0, 0, 1024, 420);
        c.fillStyle = '#1f2529'; c.fillRect(0, 0, 1024, 62);
        c.textBaseline = 'middle'; c.textAlign = 'left';
        c.fillStyle = '#ffffff'; c.font = '800 40px Manrope'; c.fillText(ohneAkzent(ds.titel || 'МАРШРУТ'), 26, 33);
        c.fillStyle = '#ffd166'; c.textAlign = 'right'; c.fillText('МОСКВА — КАЗАНЬ', 998, 33);
        c.textAlign = 'left'; c.font = '700 19px Manrope'; c.fillStyle = '#8fa3b0';
        const sp = (ds.spalten || ['Прибытие', '№', 'Станция', 'Стоянка', 'Примечание']).map(ohneAkzent);
        [26, 200, 285, 590, 700].forEach((x, i) => c.fillText(sp[i] || '', x, 84));
        zustand.forEach((f, i) => {
            const y = 128 + i * 46;
            if (f.id === markiert) { c.fillStyle = 'rgba(255,209,102,.18)'; c.fillRect(0, y - 21, 1024, 42); c.fillStyle = '#ffd166'; c.fillRect(0, y - 21, 7, 42); }
            else if (i % 2) { c.fillStyle = '#1a1f23'; c.fillRect(0, y - 21, 1024, 42); }
            c.font = '700 27px Manrope'; c.fillStyle = '#ffd166';
            c.fillText(f.zeit, 26, y); c.fillText(f.nr, 200, y);
            let p = 27; do { c.font = `700 ${p}px Manrope`; p--; } while (c.measureText(f.ziel).width > 290 && p > 15);
            c.fillText(f.ziel, 285, y);
            c.font = '700 27px Manrope'; c.fillText(String(f.gate), 600, y);
            c.fillStyle = statusFarbe(f.status);
            const st = (f.status || '') + (f.neu ? '  ' + f.neu : '');
            p = 27; do { c.font = `700 ${p}px Manrope`; p--; } while (c.measureText(st).width > 300 && p > 15);
            c.fillText(st, 700, y);
        });
        aushang.needsUpdate = true;
    }
    zeichneAushang();
    {
        const ax = 0.92, ay = 1.45, aw = 1.36, ah = aw * 420 / 1024;
        const m = netz(new THREE.PlaneGeometry(aw, ah), new THREE.MeshBasicMaterial({ map: aushang, color: new THREE.Color(1.25, 1.25, 1.25) }), ax, ay, Z2 - 0.032);
        m.rotation.y = Math.PI; m.castShadow = false; m.userData.einzeln = true;
        hs('hs-marshrut', quader(ax - aw / 2 - 0.04, ay - ah / 2 - 0.04, Z2 - 0.07, ax + aw / 2 + 0.04, ay + ah / 2 + 0.04, Z2), [1.13, 1.95]);
    }

    // ================================================================== Durchsagen aus den Wagenlautsprechern (beim Entdecken von selbst)
    const band = G.durchsage ? G.durchsage.band(k.huelle) : null;
    let stufe = '', laeuft = false, reihe = [], naechste = performance.now() + 10000;
    const ruhe = () => (Stimmen.ruhe ? Stimmen.ruhe() : 10000);
    if (band) band.beiZu = () => { naechste = performance.now() + 45000; };
    async function ansage() {
        if (!ds.ansagen.length) return;
        if (!reihe.length) {
            reihe = G.mischen(ds.ansagen);
            zustand = ds.fluege.map(f => ({ ...f })); markiert = null; zeichneAushang(); k.fordere();
        }
        const a = reihe.shift();
        laeuft = true;
        if (markiert) { markiert = null; zeichneAushang(); k.fordere(); }
        const ok = await G.durchsage.spiele(a, band, { stimmeErsatz: ds.stimme_ersatz });
        laeuft = false;
        if (!ok || !band.offen || !(stufe === 'entdecken' || stufe === '')) return;
        const id = G.durchsage.tafelNach(zustand, a);
        if (id) { markiert = id; zeichneAushang(); k.fordere(); }
        band.spaeterWeg(9000);
    }
    const uhrDurchsage = setInterval(() => {
        if (!band || laeuft || document.hidden) return;
        if (!(stufe === 'entdecken' || stufe === '')) return;
        const jetzt = performance.now();
        if (jetzt < naechste || ruhe() < 4000 || !Stimmen.darfTon()) return;
        naechste = jetzt + 40000 + Math.random() * 20000;
        ansage();
    }, 1000);

    // ================================================================== Gepäck verstauen und Platz zeigen
    const gVerstau = new THREE.Group();
    gW7.add(gVerstau);
    function baueDing(art) {
        const g = new THREE.Group();
        const B = (w, h, d, mat, x, y, z) => netz(new THREE.BoxGeometry(w, h, d), mat, x, y + h / 2, z, g);
        const Zy = (r, h, mat, x, y, z, seg = 10) => netz(new THREE.CylinderGeometry(r, r, h, seg), mat, x, y + h / 2, z, g);
        switch (art) {
            case 'chemodan':
                B(0.5, 0.66, 0.22, stoff(0x7a3f2a, 0.5), 0, 0, 0); B(0.22, 0.04, 0.04, dunkel, 0, 0.66, 0);
                [-0.1, 0.1].forEach(dx => B(0.05, 0.03, 0.015, chrom, dx, 0.5, 0.115));
                break;
            case 'ryukzak':
                B(0.3, 0.42, 0.18, stoff(0x2f5d8a, 0.8), 0, 0, 0); B(0.24, 0.16, 0.05, stoff(0x24486b, 0.8), 0, 0.05, 0.115);
                B(0.04, 0.3, 0.02, dunkel, -0.08, 0.1, -0.1); B(0.04, 0.3, 0.02, dunkel, 0.08, 0.1, -0.1);
                break;
            case 'kurtka':
                B(0.38, 0.55, 0.1, stoff(0x3f5a3a, 0.8), 0, 0, 0);
                [-0.25, 0.25].forEach(dx => B(0.11, 0.5, 0.09, stoff(0x3f5a3a, 0.8), dx, 0.02, 0));
                B(0.18, 0.05, 0.12, stoff(0x2f4630, 0.8), 0, 0.55, 0);
                break;
            case 'butylka':
                Zy(0.035, 0.2, stoff(0x2f6f4f, 0.2), 0, 0, 0, 8); Zy(0.015, 0.07, stoff(0x2f6f4f, 0.2), 0, 0.2, 0, 8); Zy(0.018, 0.02, rot, 0, 0.27, 0, 8);
                break;
            case 'telefon':
                B(0.07, 0.15, 0.012, dunkel, 0, 0, 0); B(0.06, 0.13, 0.004, stoff(0x4a7ab0, 0.3), 0, 0.01, 0.007);
                break;
            case 'polotentse':
                B(0.28, 0.55, 0.025, stoff(0xe8eef5, 0.9), 0, 0, 0); B(0.28, 0.06, 0.03, rot, 0, 0.15, 0);
                break;
            case 'sumka': {
                B(0.34, 0.24, 0.12, stoff(0xa13b2f, 0.6), 0, 0, 0);
                netz(new THREE.TorusGeometry(0.08, 0.012, 6, 12, Math.PI), dunkel, 0, 0.24, 0, g);
                break;
            }
            case 'zont':
                Zy(0.018, 0.75, dunkel, 0, 0, 0, 8); netz(new THREE.ConeGeometry(0.05, 0.35, 8), stoff(0x24365a, 0.7), 0, 0.55, 0, g);
                netz(new THREE.TorusGeometry(0.04, 0.01, 6, 10, Math.PI), dunkel, 0.04, 0.0, 0, g);
                break;
            default:
                B(0.3, 0.3, 0.2, dunkel, 0, 0, 0);
        }
        g.traverse(o => { o.userData.einzeln = true; });
        return g;
    }
    // Wohin das Ding kommt: steht (Fuß auf y), haengt (Oberkante auf y)
    const VERSTAU = {
        'ziel-pod-polku': { x: -4.5, z: 1.45, y: 0, modus: 'steht', s: 0.85, ry: Math.PI / 2 },
        'ziel-bagazhnaya-polka': { x: -4.7, z: 1.9, y: 2.04, modus: 'steht', s: 0.65, ry: 0 },
        'ziel-kryuchok': { x: -5.54, z: 0.1, y: 1.3, modus: 'haengt', s: 0.6, ry: 0 },
        'ziel-veshalka': { x: -5.62, z: 0.1, y: 1.7, modus: 'haengt', s: 0.5, ry: 0 },
        'ziel-stolik': { x: -4.7, z: 0.28, y: 0.75, modus: 'steht', s: 0.42, ry: 0.3 },
        'ziel-setka': { x: -3.72, z: 1.45, y: 0.88, modus: 'steht', s: 0.5, ry: Math.PI / 2 },
    };
    function raeumeAb() {
        gVerstau.children.slice().forEach(c => { gVerstau.remove(c); c.traverse(o => { if (o.geometry) o.geometry.dispose(); }); });
    }
    function zeige(ziel, art) {
        raeumeAb();
        const v = VERSTAU[ziel];
        if (!v || !art) { k.fordere(); return; }
        const d = baueDing(art);
        d.scale.setScalar(v.s);
        d.rotation.y = v.ry;
        const hoehe = new THREE.Box3().setFromObject(d).getSize(new THREE.Vector3()).y;
        d.position.set(v.x, v.modus === 'haengt' ? v.y - hoehe : v.y, v.z);
        gVerstau.add(d);
        k.fordere();
    }
    // Leuchtschild über dem gesuchten Platz
    const platzC = document.createElement('canvas'); platzC.width = 256; platzC.height = 128;
    const platzT = new THREE.CanvasTexture(platzC); platzT.colorSpace = THREE.SRGBColorSpace;
    const platzS = new THREE.Sprite(new THREE.SpriteMaterial({ map: platzT, depthTest: false, transparent: true, toneMapped: false }));
    platzS.scale.set(0.6, 0.3, 1); platzS.visible = false; platzS.renderOrder = 30;
    gW7.add(platzS);
    function zeigePlatz(nr) {
        const L = LIEGEN[nr];
        if (!L) { platzS.visible = false; return; }
        const c = platzC.getContext('2d');
        c.clearRect(0, 0, 256, 128);
        c.fillStyle = '#35c46a'; c.beginPath(); c.roundRect(8, 8, 240, 112, 24); c.fill();
        c.strokeStyle = '#ffffff'; c.lineWidth = 6; c.stroke();
        c.fillStyle = '#ffffff'; c.font = '800 80px Manrope'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(String(nr), 128, 68);
        platzT.needsUpdate = true;
        platzS.position.set(L.x, L.top + 0.5, 1.0);
        platzS.visible = true;
        k.fordere();
    }

    // ================================================================== Wagen 5, 8, 9 und Sichtbarkeit
    const kl = klassen(k, { M: { mensch, schaut }, THREE });
    const meine = [provodnitsa, sosed, sosedka, ofitsiant, ...gast];
    const gruppen = [{ x1: W7.x1, x2: W7.x2, g: gW7 }, { x1: W6.x1, x2: W6.x2, g: gW6 }, ...(kl.gruppen || [])];

    // „Aussteigen“ im östlichen Vorraum
    const knopf = document.createElement('button');
    knopf.className = 's3-knopf';
    knopf.textContent = '🚉 Aussteigen – на платфо́рму';
    Object.assign(knopf.style, { position: 'absolute', left: '50%', bottom: '22px', transform: 'translateX(-50%)', display: 'none', zIndex: 6 });
    knopf.addEventListener('click', () => { G.ankunft = 'bahnsteig'; G.oeffneModul('vokzal', 'Я выхожу́ на платфо́рму.', 'Ich steige auf den Bahnsteig aus.'); });
    k.huelle.appendChild(knopf);

    // Wegpunkte: Gang, Türen, Vorräume, Übergänge, Speisewagen
    [[3.5, 1.7], [2.4, 1.7], [2.4, 2.9], [1.66, 2.9], [0.8, 2.95], [-0.4, 3.0], [-1.6, 2.95], [-2.5, 2.9], [-4.7, 2.9], [-6.9, 2.9], [-9.1, 2.9], [-10.8, 2.9],
        [-11.76, 2.9], [-12.4, 2.9], [-12.4, 2.3], [-12.4, 1.7], [-13.5, 1.7], [1.13, 1.7],
        [4.5, 1.8], [5.2, 1.9], [6.5, 1.9], [8.5, 1.9], [10.5, 1.9], [12.0, 1.9], [13.0, 1.9], [14.5, 1.9], [15.5, 1.8], [16.5, 1.7]].forEach(([x, z]) => k.wegpunkt(x, z));

    const rand = (x1, x2) => (s) => Math.max(0, Math.max(x1 - s.x, 0, s.x - x2));

    return {
        start: { x: 2.2, z: 2.75, dreh: 1.55, neig: 0 },       // Vorraum, Blick schräg in den Gang (Läufer, Schaffnerin, Titan)
        umgebungVon: [-4.5, 1.9, 2.84],
        fertig() { WAGEN.forEach(w => { modelle.gruppe(w).visible = true; }); modelle.spiegelungen({ wagen9: [-30.5, 1.5, 1.7], wagen8: [-18.5, 1.5, 2.39], wagen7: [-4.7, 1.5, 2.75], wagen6: [9.5, 1.5, 1.7], wagen5: [21.2, 1.5, 2.84] }); },
        umgebungStaerke: 1.15,
        orteHilfe: 'oben den <strong>Wagen</strong> wählen',
        boden: (x, z) => {
            const fremd = kl.boden ? kl.boden(x, z) : null;      // Wagen 9, 8, 5: Läufer, Seitengang, Vorräume
            if (fremd) return fremd;
            const w = [W9, W8, W7, W6, W5];
            for (let i = 0; i < w.length - 1; i++) if (x > w[i].x2 && x < w[i + 1].x1) return 'perekhod';
            const v = w.find(q => x >= q.x1 && x <= q.x2);
            if (!v) return 'pol';
            if (x < v.x1 + TAMBUR || x > v.x2 - TAMBUR) return 'tambur';
            if (v === W7 && z > GANG_Z + TW && x > -11.8 && x < 1.62) return z >= RUN.z1 && z <= RUN.z2 ? 'kovyor' : 'koridor';
            return 'pol';
        },
        orte: [
            { ru: 'Вхо́д', de: 'Einstieg', x: 2.4, z: 1.7, dreh: Math.PI / 2, neig: 0 },
            { ru: 'Купе́', de: 'Abteil', x: -4.7, z: 3.0, dreh: 0, neig: 0.08 },
            { ru: 'Рестора́н', de: 'Speisewagen', x: 5.6, z: 1.9, dreh: -Math.PI / 2, neig: 0.05 },
            ...(kl.orte || []),
        ],
        stufen: {
            platz: { x: -4.7, z: 3.0, dreh: 0, neig: 0.1 },
            verstauen: { x: -4.7, z: 2.75, dreh: 0, neig: -0.05 },
            tee: { x: SX, z: 3.0, dreh: 0, neig: 0.05 },
            provodnitsa: { x: SX, z: 3.0, dreh: 0, neig: 0.05 },
            klasse: { x: SX, z: 3.0, dreh: 0, neig: 0.05 },
            sosedi: { x: -4.7, z: 2.6, auf: new THREE.Vector3(-5.2, 1.2, 0.55) },
            dialog: { x: 14.3, z: 1.7, auf: new THREE.Vector3(12.9, 1.3, 2.95) },
            durchsagen: { x: 1.13, z: 1.95, dreh: Math.PI, neig: 0.05 },
            poezdka: { x: -4.7, z: 2.95, dreh: 0, neig: -0.2 },
        },
        figuren: {
            provodnitsa: provodnitsa.kopfPunkt, sosed: sosed.kopfPunkt, sosedka: sosedka.kopfPunkt, ofitsiant: ofitsiant.kopfPunkt,
        },
        sprecherOrte: {
            provodnitsa: { x: SX, z: 3.0, dreh: 0, neig: 0.05 },
            sosed: { x: -4.7, z: 2.6, auf: new THREE.Vector3(-5.2, 1.2, 0.55) },
            sosedka: { x: -4.7, z: 2.6, auf: new THREE.Vector3(-4.2, 1.2, 0.8) },
            ofitsiant: { x: 14.3, z: 1.7, auf: new THREE.Vector3(12.9, 1.3, 2.95) },
        },
        jedesBild(dt, zeit, s) {
            pos = s;
            schaut([...meine, ...(kl.figurenKoepfe || [])], dt, s);
            gruppen.forEach(({ x1, x2, g }) => { g.visible = rand(x1, x2)(s) <= 12.5; });
            [W9, W8, W7, W6, W5].forEach((w, i) => { modelle.gruppe(WAGEN[i]).visible = rand(w.x1, w.x2)(s) <= 26; });   // weiter reicht kein Blick durch die Durchgänge
            knopf.style.display = stufe === 'entdecken' && s.x > 1.7 && s.x < 3.1 ? '' : 'none';
            if (kl.jedesBild) kl.jedesBild(dt, zeit, s);
        },
        stufe(name) {
            stufe = name;
            if (name === 'entdecken') naechste = Math.max(naechste, performance.now() + 8000);
            if (band && name !== 'entdecken' && (band.offen || laeuft)) {
                if (laeuft) { G.durchsage.abbrechen(); Stimmen.stop(); }
                band.weg();
            }
            if (name !== 'platz') platzS.visible = false;
            if (name !== 'verstauen') raeumeAb();
            knopf.style.display = name === 'entdecken' && pos.x > 1.7 && pos.x < 3.1 ? '' : 'none';
            if (kl.stufe) kl.stufe(name);
        },
        aktion(name, daten) {
            if (name === 'poezdka') { reise(daten); return true; }
            if (name === 'tafel') { zustand = daten.zustand.map(f => ({ ...f })); markiert = daten.neu; zeichneAushang(); k.fordere(); return true; }
            if (name === 'verstauen') { zeige(daten && daten.ziel, daten && daten.ding); return true; }
            if (name === 'platz') {
                const m = daten && /^ziel-m7-(\d+)$/.exec(daten.ziel || '');
                if (!daten || m) {
                    if (m) zeigePlatz(+m[1]); else { platzS.visible = false; k.fordere(); }
                    if (!daten && kl.aktion) kl.aktion(name, daten);
                    return true;
                }
                platzS.visible = false;
            }
            return kl.aktion ? kl.aktion(name, daten) : false;
        },
        ende() {
            clearInterval(landUhr); clearInterval(uhrDurchsage);
            if (band) { if (laeuft) Stimmen.stop(); band.ende(); }
            knopf.remove();
            raeumeAb();
            if (kl.ende) kl.ende();
        },
    };
}
