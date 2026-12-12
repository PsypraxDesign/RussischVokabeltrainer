// Zug von innen in 3D – Wagen 7 (Купе́) und Wagen 6 (Speisewagen) samt den Übergängen 7|6 und 6|5.
// Wagen 5, 8 und 9 baut raum3d_klassen.js (Schnittstelle: klassen(k, { M, THREE })).
// Blick von oben: der Zug liegt entlang der x-Achse, Osten = +x, Norden = −z. Wagen 7: Abteile im Norden, Seitengang im Süden.
// Regel: Alles lässt sich antippen und hat einen Namen. Die Wörter stehen in inhalt.umgebung, hier stehen nur die Flächen.

import { leute } from '/static/raum3d_leute.js';
import { klassen } from './raum3d_klassen.js';
import { Z2, H, GANG_Z, TAMBUR, UEBERGANG, LIEGE, W5, W6, W7, W8, W9, W7_TEILE, GEH, START } from './raum3d_masse.js';

const TW = 0.08;                                          // Wanddicke
const KUPE = W7_TEILE.kupe;                               // [[x1, x2] …] Abteil I … IV
const RUN = { x1: -11.7, x2: 1.55, z1: 2.55, z2: 3.15 }; // roter Läufer im Gang
const P_W = -11.76, P_O = 1.66;                          // Mitte der Trennwände zwischen Vorraum und Gang
const OEFF = { a: 2.3, b: 3.4, y2: 2.2 };                // Öffnung in diesen Trennwänden (z, bis zur Südwand)
const BX = [6.5, 8.5, 10.5];                             // Tischgruppen im Speisewagen (Mitte x)

export default function (k) {
    const { THREE, kiste, zylinder, netz, stoff, quader, G } = k;
    const { mensch, schaut } = leute(k);
    k.grenzen(GEH.x1, GEH.z1, GEH.x2, GEH.z2);

    // ------------------------------------------------------------------ Materialien (geteilt, nicht verändern)
    const wand = stoff(0xe9e4d6, 0.88), holz = stoff(0x9a6a40, 0.7), holzDunkel = stoff(0x5a3a24, 0.7);
    const alu = stoff(0xb9bdc2, 0.35, 0.9), dunkel = stoff(0x2b2f33, 0.6), chrom = stoff(0xd5d9dd, 0.25, 0.9);
    const blau = stoff(0x3b5b86, 0.85), matt = stoff(0x9aa3b5, 0.9), weiss = stoff(0xf4f4ef, 0.8), rot = stoff(0xc0392b, 0.5);
    const gruenTuer = stoff(0x1f6b4a, 0.6), glas = stoff(0xb7d4e0, 0.2), vorhangMat = stoff(0x9a4a3a, 0.9);
    const polster = stoff(0x8a2f2f, 0.9), stahl = stoff(0x9aa0a6, 0.4, 0.7), gelb = stoff(0xe2c044, 0.5);
    const papier = stoff(0xdcd8c8, 0.9), tee = stoff(0x8a4b1f, 0.3), spiegelMat = stoff(0xcfe3ee, 0.1, 0.9);
    const leuchte = new THREE.MeshBasicMaterial({ color: new THREE.Color(3.2, 3.0, 2.4) });

    // ------------------------------------------------------------------ Hilfsfunktionen
    const bx = (cx, y1, cz, w, h, d) => quader(cx - w / 2, y1, cz - d / 2, cx + w / 2, y1 + h, cz + d / 2);
    const zn = (id, box, opt) => k.zone(id, box, opt);
    const hs = (id, box, von, auch) => k.hotspot(id, box, von, auch);
    const hinder = (x1, z1, x2, z2) => k.hindernis(x1, z1, x2, z2);
    const gW7 = new THREE.Group(), gW6 = new THREE.Group();          // Bewegliches je Wagen (wird fern ausgeblendet)
    k.szene.add(gW7, gW6);

    // Platte (Boden oder Decke); die Bildkacheln sind tile Meter groß
    function platte(x1, x2, z1, z2, y, mat, tile = 1, nachUnten = false) {
        const g = new THREE.PlaneGeometry(x2 - x1, z2 - z1), uv = g.attributes.uv;
        for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * (x2 - x1) / tile, uv.getY(i) * (z2 - z1) / tile);
        g.rotateX(nachUnten ? Math.PI / 2 : -Math.PI / 2);
        const n = netz(g, mat, (x1 + x2) / 2, y, (z1 + z2) / 2);
        n.castShadow = false;
        return n;
    }
    // Wandstück als Kiste: unten (bis 0,9) Holzdekor, darüber heller Kunststoff
    function wandKasten(x1, y1, z1, x2, y2, z2) {
        const teil = (ya, yb, mat) => { if (yb - ya > 0.005) kiste(x2 - x1, yb - ya, z2 - z1, mat, (x1 + x2) / 2, ya, (z1 + z2) / 2); };
        teil(y1, Math.min(y2, 0.9), holz);
        teil(Math.max(y1, 0.9), y2, wand);
    }
    // Wand entlang x (Nord-, Südwand, Trennwand) mit Löchern { a, b, y1, y2 }; zone = Name des Drumherums, sperre = auch Hindernis
    function wandX(zc, d, x1, x2, loecher = [], o = {}) {
        const za = zc - d / 2, zb = zc + d / 2, zone = o.zone || 'stena';
        const stueck = (a, b, y1, y2, sperrt) => {
            if (b - a < 0.01 || y2 - y1 < 0.01) return;
            wandKasten(a, y1, za, b, y2, zb);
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
            wandKasten(xa, y1, a, xb, y2, b);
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
    const linoBild = k.bild('zug-lino', 256, 256, (c) => {
        c.fillStyle = '#6d746b'; c.fillRect(0, 0, 256, 256);
        let sd = 7; const r = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
        for (let i = 0; i < 1000; i++) { c.fillStyle = r() < 0.5 ? 'rgba(255,255,255,.07)' : 'rgba(0,0,0,.09)'; c.fillRect(r() * 256, r() * 256, 2 + r() * 3, 1 + r() * 2); }
    }, { kacheln: [1, 1] });
    const linoMat = new THREE.MeshStandardMaterial({ map: linoBild, roughness: 0.6 });
    const laeuferBild = k.bild('zug-laeufer', 128, 128, (c) => {
        c.fillStyle = '#a3262a'; c.fillRect(0, 0, 128, 128);
        c.fillStyle = '#e1b94f'; c.fillRect(0, 6, 128, 5); c.fillRect(0, 117, 128, 5);
        c.fillStyle = '#7a1a1e'; c.fillRect(0, 14, 128, 2); c.fillRect(0, 112, 128, 2);
        c.fillStyle = '#e1b94f'; c.beginPath(); c.moveTo(64, 34); c.lineTo(84, 64); c.lineTo(64, 94); c.lineTo(44, 64); c.closePath(); c.fill();
        c.fillStyle = '#7a1a1e'; c.beginPath(); c.moveTo(64, 46); c.lineTo(75, 64); c.lineTo(64, 82); c.lineTo(53, 64); c.closePath(); c.fill();
    }, { kacheln: [1, 1] });
    const laeuferMat = new THREE.MeshStandardMaterial({ map: laeuferBild, roughness: 0.9 });
    const deckeBild = k.bild('zug-decke', 64, 64, (c) => { c.fillStyle = '#f2eee2'; c.fillRect(0, 0, 64, 64); c.fillStyle = '#e1dccd'; c.fillRect(0, 0, 64, 2); c.fillRect(0, 0, 2, 64); }, { kacheln: [1, 1] });
    const deckeMat = new THREE.MeshStandardMaterial({ map: deckeBild, roughness: 0.95 });
    const balgBild = k.bild('zug-balg', 64, 64, (c) => {
        c.fillStyle = '#2b2d31'; c.fillRect(0, 0, 64, 64);
        for (let x = 0; x < 64; x += 8) { c.fillStyle = '#1a1b1e'; c.fillRect(x, 0, 3, 64); c.fillStyle = '#3a3d42'; c.fillRect(x + 3, 0, 2, 64); }
    }, { kacheln: [1, 1] });
    const balgMat = new THREE.MeshStandardMaterial({ map: balgBild, roughness: 0.9 });
    const skatertBild = k.bild('zug-skatert', 128, 128, (c) => {
        c.fillStyle = '#f3efe6'; c.fillRect(0, 0, 128, 128);
        c.fillStyle = '#b8392b';
        for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) if ((x + y) % 2 === 0) c.fillRect(x * 32, y * 32, 32, 32);
    }, { kacheln: [1, 1] });
    const skatertMat = new THREE.MeshStandardMaterial({ map: skatertBild, roughness: 0.95 });
    const netzBild = k.bild('zug-netz', 64, 64, (c) => {
        c.fillStyle = '#d9cfb4'; c.fillRect(0, 0, 64, 64);
        c.strokeStyle = '#8a7a58'; c.lineWidth = 3;
        for (let i = -64; i < 128; i += 12) { c.beginPath(); c.moveTo(i, 0); c.lineTo(i + 64, 64); c.stroke(); c.beginPath(); c.moveTo(i + 64, 0); c.lineTo(i, 64); c.stroke(); }
    }, { kacheln: [1, 1] });
    const netzMat = new THREE.MeshStandardMaterial({ map: netzBild, roughness: 0.9 });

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
        kiste(laenge, 0.03, breit, leuchte, x, H - 0.03, z);
        zn('lampa', bx(x, H - 0.07, z, laenge + 0.08, 0.07, breit + 0.08));
    }

    // ------------------------------------------------------------------ Fenster (nur Rahmen – dahinter die gemalte Landschaft)
    // seite 'N' (z = 0) oder 'S' (z = Z2); a … b in x, y1 … y2
    function fensterRahmen(seite, a, b, y1, y2) {
        const z0 = seite === 'N' ? 0 : Z2, s = seite === 'N' ? 1 : -1, t = 0.07, zm = z0 + s * t / 2, e = 0.05;
        const teile = [
            kiste(e, y2 - y1, t, alu, a + e / 2, y1, zm), kiste(e, y2 - y1, t, alu, b - e / 2, y1, zm),
            kiste(b - a, e, t, alu, (a + b) / 2, y2 - e, zm),
            kiste(b - a + 0.1, 0.05, t + 0.07, wand, (a + b) / 2, y1 - 0.03, z0 + s * (t + 0.07) / 2),     // Fensterbrett
        ];
        teile.forEach(m => {
            const bb = new THREE.Box3().setFromObject(m);
            zn('okno', quader(bb.min.x, bb.min.y, bb.min.z, bb.max.x, bb.max.y, bb.max.z));
        });
        // Die Öffnung selbst ist durchsichtig: dahinter gehen Wald und Himmel vor
        zn('okno', seite === 'N' ? quader(a + e, y1, -0.1, b - e, y2 - e, 0) : quader(a + e, y1, Z2, b - e, y2 - e, Z2 + 0.1), { durch: 9 });
    }
    function vorhaenge(a, b, y1, y2) {          // zwei Gardinen am Nordfenster
        [[a - 0.14, a], [b, b + 0.14]].forEach(([x1, x2]) => {
            kiste(x2 - x1, y2 - y1, 0.05, vorhangMat, (x1 + x2) / 2, y1, 0.095);
            zn('zanaveska', quader(x1, y1, 0.07, x2, y2, 0.125));
        });
    }

    // ================================================================== WAGEN 7 – Hülle
    const x7a = W7.x1, x7b = W7.x2;
    platte(x7a, x7b, 0, Z2, 0, linoMat, 1);
    {   // Läufer im Gang
        const g = new THREE.PlaneGeometry(RUN.x2 - RUN.x1, RUN.z2 - RUN.z1), uv = g.attributes.uv;
        for (let i = 0; i < uv.count; i++) uv.setX(i, uv.getX(i) * (RUN.x2 - RUN.x1) / 0.6);
        g.rotateX(-Math.PI / 2);
        netz(g, laeuferMat, (RUN.x1 + RUN.x2) / 2, 0.006, (RUN.z1 + RUN.z2) / 2).castShadow = false;
    }
    platte(x7a, x7b, 0, Z2, H, deckeMat, 1.2, true);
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
    {
        const rail = netz(new THREE.CylinderGeometry(0.02, 0.02, 13.2, 8), alu, -5.05, 0.88, Z2 - 0.07);
        rail.rotation.z = Math.PI / 2;
        for (let x = -11.2; x <= 1.2; x += 1.6) kiste(0.04, 0.05, 0.06, alu, x, 0.86, Z2 - 0.03);
        zn('poruchen', quader(-11.7, 0.84, Z2 - 0.1, 1.55, 0.92, Z2 - 0.03));
    }
    // Koffer im Gang vor Abteil II (steht an der Südwand)
    {
        const mat = stoff(0x7a3f2a, 0.5);
        kiste(0.5, 0.66, 0.21, mat, -3.65, 0.05, 3.29);
        [-0.17, 0.17].forEach(dx => zylinder(0.025, 0.05, dunkel, -3.65 + dx, 0, 3.3, 8));
        kiste(0.22, 0.04, 0.04, dunkel, -3.65, 0.71, 3.29);
        [-0.1, 0.1].forEach(dx => kiste(0.05, 0.03, 0.015, chrom, -3.65 + dx, 0.5, 3.185));
        hs('hs-chemodan', quader(-3.92, 0, 3.17, -3.38, 0.76, 3.4), [-3.65, 2.7]);
    }

    // ================================================================== WAGEN 7 – Abteile
    const LIEGEN = {};                                         // nr → { x (Mitte), top }
    [1, 0, 2, 3].forEach(i => {       // Abteil II zuerst: seine Flächen tragen bei den Wörtern den Tipp
        const [a, b] = KUPE[i];
        const c = (a + b) / 2, n0 = 4 * i, voll = i === 1;
        const OST = [b - 0.04 - LIEGE.breit, b - 0.04], WEST = [a + 0.04, a + 0.04 + LIEGE.breit];
        const zA = 0.04, zE = 0.04 + LIEGE.lang, zM = (zA + zE) / 2;
        [[n0 + 4, WEST, true], [n0 + 1, OST, false], [n0 + 2, OST, true], [n0 + 3, WEST, false]].forEach(([nr, xr, oben]) => {
            const xm = (xr[0] + xr[1]) / 2, top = oben ? LIEGE.oben : LIEGE.unten, ost = xr === OST;
            LIEGEN[nr] = { x: xm, top, zu: [c, 2.9] };
            if (!oben) {
                kiste(LIEGE.breit, top - 0.06, LIEGE.lang, holz, xm, 0, zM);                  // Kasten unter der Liege
                kiste(LIEGE.breit, 0.06, LIEGE.lang, blau, xm, top - 0.06, zM);
                hinder(xr[0], zA, xr[1], zE);
            } else {
                kiste(LIEGE.breit, 0.05, LIEGE.lang, blau, xm, top - 0.05, zM);
                kiste(0.04, 0.16, LIEGE.lang, holz, ost ? xr[0] + 0.02 : xr[1] - 0.02, top - 0.16, zM);   // Rand an der Gangseite
                kiste(LIEGE.breit, 0.14, 0.03, holz, xm, top - 0.14, zE + 0.015);
            }
            // Matratze, aufgerollt am Türende (auf Platz 7 sitzt der Mitreisende, dort liegt sie ausgebreitet darunter)
            if (!(voll && nr === n0 + 3)) {
                const r = netz(new THREE.CylinderGeometry(0.09, 0.09, 0.6, 10), matt, xm, top + 0.09, zE - 0.14);
                r.rotation.z = Math.PI / 2;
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
        kiste(0.82, 0.03, 0.45, stoff(0xd9c9a8, 0.6), c, 0.72, 0.225);
        zylinder(0.025, 0.72, alu, c, 0, 0.38, 8);
        kiste(0.16, 0.02, 0.16, alu, c, 0, 0.38);
        hinder(tx1, 0, tx2, 0.47);
        hs('hs-stolik', quader(tx1, 0, 0, tx2, 0.75, 0.47), voll ? [c, 2.45] : undefined);
        // Gepäckablage über der Tür (die Öffnung ist bis zur Decke offen: man sieht sie vom Gang)
        kiste(1.4, 0.04, 0.6, holz, c, 2.0, 1.9);
        kiste(1.4, 0.1, 0.03, holz, c, 2.0, 2.185);
        zn('bagazhnaya_polka', quader(c - 0.7, 1.95, 1.58, c + 0.7, 2.1, 2.2));
        // Türrahmen, Schiebetür (zur Seite geschoben), Schild mit Abteil- und Platznummern
        [-0.7, 0.7].forEach(dx => { kiste(0.05, H, 0.12, alu, c + dx, 0, 2.31); zn('dver', quader(c + dx - 0.025, 0, 2.28, c + dx + 0.025, H, 2.37)); });
        kiste(0.62, 2.0, 0.04, holz, c + 0.71, 0, 2.30);
        kiste(0.3, 0.5, 0.01, glas, c + 0.71, 1.25, 2.325);
        kiste(0.03, 0.14, 0.04, alu, c + 0.5, 0.95, 2.33);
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
                kiste(0.14, 0.05, 0.05, leuchte, x, 1.92, 0.025);
                zn('lampa', quader(x - 0.09, 1.88, 0, x + 0.09, 1.99, 0.07));
            });
        }
        // Spiegel an der Schiebetür von Abteil II
        if (voll) {
            kiste(0.26, 0.9, 0.012, spiegelMat, c + 0.71, 0.9, 2.346);
            zn('zerkalo', quader(c + 0.58, 0.88, 2.34, c + 0.84, 1.82, 2.37));
        }
    });

    // ------------------------------------------------------------------ Abteil II (x −5,8 … −3,6): voll ausgestattet
    {
        const [a, b] = KUPE[1], c = (a + b) / 2;
        const ostX = LIEGEN[5].x, westX = LIEGEN[7].x;
        // Bettwäsche-Paket auf Liege 5, Kissen und Decke auf Liege 7
        kiste(0.34, 0.12, 0.46, weiss, ostX, LIEGE.unten, 1.38);
        kiste(0.34, 0.03, 0.08, stoff(0x3b6ea5, 0.7), ostX, LIEGE.unten + 0.12, 1.38);
        hs('hs-belyo', quader(ostX - 0.18, LIEGE.unten, 1.14, ostX + 0.18, LIEGE.unten + 0.17, 1.62), [c, 2.8]);
        kiste(0.4, 0.11, 0.3, weiss, westX, LIEGE.unten, 1.1);
        hs('hs-podushka', quader(westX - 0.22, LIEGE.unten, 0.94, westX + 0.22, LIEGE.unten + 0.14, 1.26), [c, 2.45]);
        kiste(0.5, 0.09, 0.4, stoff(0x6a7d8c, 0.9), westX, LIEGE.unten, 1.7);
        kiste(0.5, 0.012, 0.06, stoff(0xc9b27a, 0.8), westX, LIEGE.unten + 0.09, 1.7);
        hs('hs-odeyalo', quader(westX - 0.26, LIEGE.unten, 1.49, westX + 0.26, LIEGE.unten + 0.12, 1.91), [c, 2.8]);
        // Trittleiter zur oberen Liege (am Türende der Liegen 5 und 6)
        [-4.38, -4.14].forEach(x => kiste(0.03, 1.6, 0.03, alu, x, 0, 2.02));
        [0.45, 0.8, 1.15, 1.5].forEach(y => kiste(0.24, 0.025, 0.03, alu, -4.26, y, 2.02));
        hinder(-4.4, 1.98, -4.12, 2.06);
        zn('lestnitsa', quader(-4.41, 0, 1.99, -4.11, 1.64, 2.06));
        // Tischchen: Teeglas im Halter, Buch
        const px = c + 0.2;
        zylinder(0.04, 0.02, chrom, px, 0.75, 0.2, 10);
        zylinder(0.043, 0.07, chrom, px, 0.77, 0.2, 10, 0.036);
        zylinder(0.03, 0.11, tee, px, 0.77, 0.2, 10);
        kiste(0.012, 0.01, 0.1, chrom, px + 0.045, 0.85, 0.2);
        hs('hs-podstakannik', bx(px, 0.75, 0.2, 0.1, 0.15, 0.1), [c, 2.75]);
        kiste(0.13, 0.025, 0.19, stoff(0x2a4a7a, 0.7), c - 0.18, 0.75, 0.22);
        zn('kniga', bx(c - 0.18, 0.75, 0.22, 0.13, 0.03, 0.19));
        // Steckdose an der Wand über dem Tischchen
        kiste(0.12, 0.12, 0.03, weiss, c - 0.3, 0.78, 0.015);
        kiste(0.05, 0.05, 0.012, dunkel, c - 0.3, 0.815, 0.036);
        zn('rozetka', quader(c - 0.38, 0.76, 0, c - 0.22, 0.92, 0.06));
        // Kleiderbügel (oben) und Haken (darunter) an der Nordwand links vom Fenster
        kiste(0.3, 0.025, 0.03, alu, -5.62, 1.7, 0.05);
        kiste(0.02, 0.07, 0.02, alu, -5.62, 1.73, 0.05);
        zn('veshalka', quader(-5.78, 1.64, 0, -5.46, 1.84, 0.12));
        kiste(0.18, 0.05, 0.02, holz, -5.54, 1.3, 0.01);
        [-5.6, -5.48].forEach(x => kiste(0.025, 0.025, 0.07, alu, x, 1.31, 0.055));
        zn('kryuchok', quader(-5.65, 1.25, 0, -5.43, 1.4, 0.12));
        // Zweite Hakenleiste auf der Gangseite neben der Tür (zum Aufhängen im Vorbeigehen)
        kiste(0.3, 0.05, 0.03, holz, a + 0.2, 1.3, 2.295);
        [-0.09, 0.09].forEach(dx => kiste(0.025, 0.025, 0.07, alu, a + 0.2 + dx, 1.31, 2.34));
        zn('kryuchok', quader(a + 0.03, 1.25, 2.28, a + 0.37, 1.4, 2.4));
        // Netz an der Ostwand über Liege 5 (südlicher Teil, vom Gang gut zu sehen)
        netz(new THREE.BoxGeometry(0.07, 0.5, 0.7), netzMat, -3.675, 1.07, 1.45);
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
        const [a3] = KUPE[2], c3 = (KUPE[2][0] + KUPE[2][1]) / 2, c4 = (KUPE[3][0] + KUPE[3][1]) / 2;
        // III: Tasche auf Liege 11 (Westseite unten)
        kiste(0.36, 0.28, 0.16, stoff(0xa13b2f, 0.6), LIEGEN[11].x, LIEGE.unten, 1.62);
        zn('sumka', quader(LIEGEN[11].x - 0.2, LIEGE.unten, 1.52, LIEGEN[11].x + 0.2, LIEGE.unten + 0.36, 1.72));
        // IV: Rucksack auf Liege 13, Zeitung auf dem Tischchen, Jacke an der Nordwand
        kiste(0.3, 0.4, 0.18, stoff(0x2f5d8a, 0.8), LIEGEN[13].x, LIEGE.unten, 1.4);
        zn('ryukzak', quader(LIEGEN[13].x - 0.16, LIEGE.unten, 1.3, LIEGEN[13].x + 0.16, LIEGE.unten + 0.43, 1.5));
        kiste(0.2, 0.012, 0.26, papier, c4 - 0.12, 0.75, 0.22);
        zn('gazeta', bx(c4 - 0.12, 0.75, 0.22, 0.2, 0.03, 0.26));
        kiste(0.03, 0.03, 0.07, alu, c4 - 0.78, 1.5, 0.035);
        kiste(0.34, 0.5, 0.08, stoff(0x3f5a3a, 0.8), c4 - 0.78, 1.0, 0.1);
        zn('kurtka', quader(c4 - 0.97, 1.0, 0.04, c4 - 0.59, 1.52, 0.16));
        void a3; void c3;
    }

    // ================================================================== WAGEN 7 – Schaffnerabteil, Titan, Toilette
    const SX = -0.4;
    let provodnitsa, sosed, sosedka;
    {
        // Halbtür: unten geschlossen, darauf eine Theke, darüber offen
        kiste(1.0, 1.0, 0.04, holzDunkel, SX, 0, 2.30);
        kiste(0.03, 0.12, 0.04, alu, SX + 0.4, 0.8, 2.335);
        kiste(1.1, 0.04, 0.22, holz, SX, 1.0, 2.39);
        hinder(SX - 0.55, 2.2, SX + 0.55, 2.5);
        zn('stoyka', quader(SX - 0.55, 0, 2.28, SX + 0.55, 1.04, 2.5));
        // Tablett mit Teegläsern auf der Theke
        kiste(0.34, 0.015, 0.16, alu, SX + 0.2, 1.04, 2.39);
        [SX + 0.12, SX + 0.28].forEach(x => {
            zylinder(0.035, 0.02, chrom, x, 1.055, 2.39, 10);
            zylinder(0.03, 0.09, tee, x, 1.075, 2.39, 10);
            zn('stakan', bx(x, 1.055, 2.39, 0.08, 0.12, 0.08));
        });
        schild('provodnik', SX, 2.3, 2.285, 0);
        zn('tablichka', quader(SX - 0.3, 2.23, 2.28, SX + 0.3, 2.37, 2.31));
        provodnitsa = mensch({ x: SX, z: 1.8, ry: 0, frau: true, oben: 0x7a2f33, hose: 0x2a2a2e, haar: 0x6a4a2e, brauen: '#6a4a2e', kappe: { farbe: 0x7a2f33, band: 0x4a1a1c }, schulter: 0xd6a446, halstuch: 0xe9e4d6, arme: 'vor' });
        gW7.add(provodnitsa.g);
        hs('hs-provodnitsa', quader(SX - 0.3, 0.5, 1.55, SX + 0.3, 1.85, 2.05), [SX, 3.0]);

        // Titan im nördlichen Winkel hinter dem Schaffnerabteil
        kiste(0.7, 0.86, 0.6, holz, 1.1, 0, 0.32);
        kiste(0.7, 0.03, 0.62, holzDunkel, 1.1, 0.86, 0.32);
        zylinder(0.2, 0.95, chrom, 1.1, 0.89, 0.34, 14);
        netz(new THREE.SphereGeometry(0.2, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2), chrom, 1.1, 1.84, 0.34);
        const hahn = netz(new THREE.CylinderGeometry(0.018, 0.018, 0.14, 8), chrom, 1.1, 1.05, 0.5); hahn.rotation.x = Math.PI / 2;
        kiste(0.03, 0.08, 0.03, rot, 1.1, 1.06, 0.58);
        kiste(0.2, 0.02, 0.12, chrom, 1.1, 0.89, 0.5);
        const ring = netz(new THREE.CylinderGeometry(0.052, 0.052, 0.02, 14), dunkel, 1.1, 1.55, 0.545); ring.rotation.x = Math.PI / 2;
        const skala = netz(new THREE.CylinderGeometry(0.042, 0.042, 0.012, 14), weiss, 1.1, 1.55, 0.553); skala.rotation.x = Math.PI / 2;
        kiste(0.006, 0.035, 0.004, rot, 1.1, 1.55, 0.561);
        hs('hs-titan', quader(0.76, 0.86, 0.06, 1.44, 2.05, 0.64), [1.13, 1.7]);
        hs('hs-titan', quader(0.75, 0, 0.02, 1.45, 0.86, 0.62));
        hinder(0.75, 0.02, 1.45, 0.64);

        // Toilette: Tür im Gang mit Schild und Anzeige
        kiste(0.76, 2.05, 0.04, stoff(0xcfd3d8, 0.5), -11.0, 0, 2.30);
        kiste(0.03, 0.14, 0.04, alu, -10.7, 0.95, 2.335);
        schild('tualet', -11.0, 1.75, 2.325, 0);
        schild('svobodno', -11.0, 1.5, 2.325, 0);
        hs('hs-tualet', quader(-11.38, 0, 2.28, -10.62, 2.05, 2.36), [-11.0, 2.9]);
    }

    // ================================================================== WAGEN 7 – Vorräume
    {
        // Östlicher Vorraum: Außentür, Notbremse, Feuerlöscher, Mülleimer, Wagenschild
        kiste(0.9, 2.05, 0.06, gruenTuer, 2.4, 0, 3.37);
        kiste(0.5, 0.6, 0.01, glas, 2.4, 1.2, 3.335);
        kiste(0.04, 0.18, 0.05, alu, 2.75, 0.95, 3.325);
        [-0.46, 0.46].forEach(dx => kiste(0.04, 2.1, 0.08, alu, 2.4 + dx, 0, 3.35));
        zn('dver', quader(1.92, 0, 3.3, 2.88, 2.1, 3.4));
        schild('vykhod', 2.4, 2.3, 3.395, Math.PI);
        zn('tablichka', quader(2.2, 2.24, 3.35, 2.6, 2.36, 3.4));
        schild('vagon7', 2.4, 2.05, 0.012, 0);
        zn('tablichka', quader(1.95, 1.94, 0, 2.85, 2.16, 0.05));
        kiste(0.36, 0.26, 0.02, gelb, 2.4, 1.32, 0.01);
        kiste(0.3, 0.16, 0.07, rot, 2.4, 1.37, 0.055);
        kiste(0.26, 0.035, 0.05, rot, 2.4, 1.53, 0.045);
        hs('hs-stopkran', quader(2.2, 1.3, 0, 2.6, 1.62, 0.14), [2.4, 1.7]);
        zylinder(0.07, 0.42, rot, 1.82, 0.55, 0.55, 10);
        zylinder(0.03, 0.08, dunkel, 1.82, 0.97, 0.55, 8);
        kiste(0.03, 0.04, 0.14, dunkel, 1.72, 0.9, 0.55);
        zn('ognetushitel', quader(1.74, 0.5, 0.46, 1.9, 1.08, 0.64));
        zylinder(0.15, 0.55, stahl, 2.82, 0, 0.28, 12);
        zylinder(0.16, 0.04, dunkel, 2.82, 0.55, 0.28, 12);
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
        platte(x1, x2, z1, z2, 0.002, linoMat, 1);
        kiste(x2 - x1, h, 0.03, balgMat, (x1 + x2) / 2, 0, z1 - 0.015);
        kiste(x2 - x1, h, 0.03, balgMat, (x1 + x2) / 2, 0, z2 + 0.015);
        kiste(x2 - x1, 0.03, z2 - z1 + 0.06, balgMat, (x1 + x2) / 2, h, (z1 + z2) / 2);
        zn('perekhod', quader(x1, 0, z1 - 0.03, x2, h, z1));
        zn('perekhod', quader(x1, 0, z2, x2, h, z2 + 0.03));
        zn('perekhod', quader(x1, h, z1 - 0.03, x2, h + 0.04, z2 + 0.03));
        hinder(x1, -0.5, x2, z1 - 0.01);
        hinder(x1, z2 + 0.01, x2, Z2 + 0.5);
        kiste(x2 - x1, 0.012, z2 - z1, dunkel, (x1 + x2) / 2, 0.002, (z1 + z2) / 2);   // Übergangsblech
    }
    uebergang(W7.x2, W6.x1);
    uebergang(W6.x2, W5.x1);

    // ================================================================== WAGEN 6 – Speisewagen
    const x6a = W6.x1, x6b = W6.x2;
    platte(x6a, x6b, 0, Z2, 0, linoMat, 1);
    platte(x6a, x6b, 0, Z2, H, deckeMat, 1.2, true);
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
        zylinder(0.05, 0.62, stahl, cx, 0, zm, 8);
        kiste(0.3, 0.02, 0.3, stahl, cx, 0, zm);
        kiste(0.78, 0.16, 0.82, skatertMat, cx, 0.6, zm);
        zn('stol', quader(cx - 0.2, 0, zm - 0.2, cx + 0.2, 0.6, zm + 0.2));
        zn('skatert', quader(cx - 0.39, 0.6, zm - 0.41, cx + 0.39, 0.77, zm + 0.41));
        [-1, 1].forEach(sd => {
            const bxm = cx + sd * 0.625;
            kiste(0.45, 0.38, 0.78, holz, bxm, 0, zm);
            kiste(0.43, 0.07, 0.76, polster, bxm, 0.38, zm);
            kiste(0.08, 0.5, 0.76, polster, cx + sd * 0.81, 0.45, zm);
            zn('divan', quader(cx + sd * 0.4 - (sd > 0 ? 0 : 0.46), 0, zm - 0.4, cx + sd * 0.4 + (sd > 0 ? 0.46 : 0), 0.97, zm + 0.4));
            // Teller, Glas
            const px = cx + sd * 0.2;
            zylinder(0.1, 0.015, weiss, px, 0.77, zm, 10);
            zn('tarelka', bx(px, 0.77, zm, 0.21, 0.04, 0.21));
            zylinder(0.03, 0.09, glas, px, 0.77, zm + s * 0.25, 8);
            zn('stakan', bx(px, 0.77, zm + s * 0.25, 0.07, 0.1, 0.07));
        });
        hinder(cx - 0.88, nord ? 0 : Z2 - 0.82, cx + 0.88, nord ? 0.82 : Z2);
        if (o.menue) {
            const m = kiste(0.12, 0.17, 0.012, stoff(0x7a2f33, 0.6), cx, 0.77, zm); m.rotation.y = nord ? 0 : Math.PI;
            schild('menyu', cx, 0.77 + 0.1, zm + s * 0.0075, nord ? 0 : Math.PI);
            hs('hs-menyu', quader(cx - 0.08, 0.77, zm - 0.04, cx + 0.08, 0.96, zm + 0.04), [cx, 1.9]);
        } else if (o.zeitung) {
            kiste(0.2, 0.012, 0.28, papier, cx, 0.77, zm); zn('gazeta', bx(cx, 0.77, zm, 0.2, 0.03, 0.28));
        } else {
            zylinder(0.035, 0.1, stoff(0x3a6ea5, 0.5), cx, 0.77, zm, 8);
            [[0, 0.16], [0.03, 0.14], [-0.03, 0.15]].forEach(([dx, hh], j) => netz(new THREE.SphereGeometry(0.03, 6, 5), j % 2 ? rot : gelb, cx + dx, 0.77 + 0.1 + hh * 0.5, zm));
            zn('tsvety', bx(cx, 0.77, zm, 0.12, 0.26, 0.1));
        }
        if (o.flasche) { zylinder(0.04, 0.22, stoff(0x2f6f4f, 0.2), cx + 0.0, 0.77, zm + s * 0.28, 8); zn('butylka', bx(cx, 0.77, zm + s * 0.28, 0.09, 0.24, 0.09)); }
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
        kiste(2.2, 1.0, 0.5, holz, KX, 0, 2.6);
        kiste(2.3, 0.05, 0.58, holzDunkel, KX, 1.0, 2.6);
        kiste(2.0, 0.04, 0.02, chrom, KX, 0.15, 2.34);
        hinder(KX - 1.15, 2.3, KX + 1.15, 2.9);
        zn('stoyka', quader(KX - 1.15, 0, 2.3, KX + 1.15, 1.05, 2.9));
        [KX - 0.7, KX - 0.4, KX + 0.9].forEach(x => {
            zylinder(0.035, 0.09, glas, x, 1.05, 2.6, 8);
            zn('stakan', bx(x, 1.05, 2.6, 0.08, 0.1, 0.08));
        });
        // Regal mit Flaschen an der Südwand
        [1.25, 1.62].forEach(y => kiste(1.9, 0.03, 0.14, holz, KX, y, Z2 - 0.07));
        for (let i = 0; i < 7; i++) {
            const x = KX - 0.8 + i * 0.27, y = i % 2 ? 1.62 : 1.25;
            zylinder(0.035, 0.22, stoff(i % 3 === 0 ? 0x2f6f4f : i % 3 === 1 ? 0x7a3f2a : 0x3a6ea5, 0.25), x, y + 0.03, Z2 - 0.08, 8);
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
        kiste(1.2, 0.04, 0.22, chrom, 13.0, 0.95, KZ + 0.15);
        zn('kukhnya', quader(12.4, 0.93, KZ + 0.04, 13.6, 1.0, KZ + 0.26));
        zylinder(0.1, 0.015, weiss, 12.8, 0.99, KZ + 0.15, 10);
        zylinder(0.07, 0.01, stoff(0xb5522a, 0.5), 12.8, 1.005, KZ + 0.15, 10);
        zn('tarelka', bx(12.8, 0.99, KZ + 0.15, 0.21, 0.04, 0.21));
        schild('kukhnya', 13.0, 1.95, KZ + TW / 2 + 0.012, 0);
        zn('tablichka', quader(12.75, 1.88, KZ + TW / 2, 13.25, 2.02, KZ + TW / 2 + 0.03));
        // Inneres: Edelstahltisch, Herd mit Töpfen, Abzugshaube
        kiste(1.5, 0.88, 0.6, stahl, 13.0, 0, 0.45);
        kiste(0.7, 0.08, 0.5, dunkel, 13.3, 0.88, 0.45);
        zylinder(0.12, 0.2, chrom, 13.15, 0.96, 0.4, 10);
        zylinder(0.1, 0.16, chrom, 13.45, 0.96, 0.5, 10);
        kiste(1.0, 0.5, 0.5, stahl, 13.3, 1.8, 0.28);
        zn('kukhnya', quader(12.25, 0, 0.15, 13.75, 0.88, 0.75));
        zn('kukhnya', quader(12.95, 0.88, 0.2, 13.65, 1.16, 0.7));
        zn('kukhnya', quader(12.8, 1.8, 0.03, 13.8, 2.3, 0.53));
        zn('kukhnya', quader(12.25, 0, 0.0, 14.75, 2.6, 0.12));       // Rückwand der Küche
    }
    // Mülleimer im östlichen Vorraum
    zylinder(0.15, 0.55, stahl, 15.5, 0, 2.95, 12);
    zylinder(0.16, 0.04, dunkel, 15.5, 0.55, 2.95, 12);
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
        if (document.hidden || pos.x < x7a - 1.5 || pos.x > 17.5) return;
        landN.offset.x += dt * 0.3;
        landS.offset.x -= dt * 0.3;
        k.fordere(1);
    }, 50);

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
        kiste(aw + 0.08, ah + 0.08, 0.03, dunkel, ax, ay - ah / 2 - 0.04, Z2 - 0.015);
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
