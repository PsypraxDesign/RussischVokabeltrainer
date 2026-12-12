// Supermarkt in 3D – die Einrichtung: Regale, Kühlregal, Truhen, Obstregal, Brotstand, Theke, Kasse,
// Einkaufswagen, Körbe, Menschen. Jede Funktion stellt ihr Möbel in den Raum und gibt zurück, wo Ware
// hingehört (Fächer: Anfang der Vorderkante, Länge, Richtung).

import { leute } from '/static/raum3d_leute.js';

export function moebel(k, W) {
    const { THREE, kiste, zylinder, netz, stoff, fest } = k;
    const weiss = stoff(0xf0f0ec, 0.5), hellgrau = stoff(0xcfd2d6, 0.5, 0.1), grau = stoff(0x8f949a, 0.5, 0.25), dunkel = stoff(0x34373c, 0.65);
    const chrom = stoff(0xe2e4e6, 0.16, 1), stahl = stoff(0xc2c5c9, 0.34, 1), schwarz = stoff(0x161618, 0.55), gummi = stoff(0x1a1a1c, 0.9);
    const rot = stoff(0xc8302a, 0.45), gruen = stoff(0x3f8f5f, 0.5);
    const glas = new THREE.MeshStandardMaterial({ color: 0xeaf6fa, transparent: true, opacity: 0.2, roughness: 0.04, metalness: 0.1, depthWrite: false });
    const leuchte = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.6, 2.7, 2.9) });
    const innenHell = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.6, emissive: 0xdcecff, emissiveIntensity: 0.45 });

    const holzBild = k.bild('sup-holz', 256, 256, (c) => {
        const g = c.createLinearGradient(0, 0, 256, 0);
        ['#b98a52', '#c79a62', '#b28248', '#c49458', '#b98a52'].forEach((f, i) => g.addColorStop(i / 4, f));
        c.fillStyle = g; c.fillRect(0, 0, 256, 256);
        for (let i = 0; i < 140; i++) { c.globalAlpha = 0.12 + Math.random() * 0.2; c.fillStyle = i % 2 ? '#7a5228' : '#e2c08c'; c.fillRect(Math.random() * 256, 0, 1 + Math.random() * 2, 256); }
        c.globalAlpha = 0.5; c.fillStyle = '#6a4420';
        for (let y = 0; y < 256; y += 64) c.fillRect(0, y, 256, 2);
        c.globalAlpha = 1;
    }, { kacheln: [1, 1] });
    const holz = new THREE.MeshStandardMaterial({ map: holzBild, roughness: 0.72 });
    const holzDunkel = new THREE.MeshStandardMaterial({ map: holzBild, roughness: 0.7, color: 0x8a6a4a });

    // Preisleiste an der Regalkante: weiße Schildchen mit Preis, ab und zu ein gelbes Angebot
    const preisBild = k.bild('sup-preise', 1024, 32, (c) => {
        c.fillStyle = '#d9dcdf'; c.fillRect(0, 0, 1024, 32);
        const preise = ['89', '149', '65', '120', '54', '99', '210', '75', '39', '135', '180', '59', '95', '249', '45', '110'];
        preise.forEach((p, i) => {
            const x = i * 64 + 5, akt = i % 5 === 3;
            c.fillStyle = akt ? '#ffd83a' : '#ffffff'; c.fillRect(x, 3, 54, 26);
            c.fillStyle = akt ? '#c8201a' : '#1c1c1c'; c.font = '800 19px Manrope'; c.textAlign = 'right'; c.textBaseline = 'middle';
            c.fillText(p, x + 40, 17); c.font = '700 11px Manrope'; c.fillText('₽', x + 51, 14);
            c.fillStyle = '#9aa0a6'; c.fillRect(x + 4, 7, 12, 1.5); c.fillRect(x + 4, 11, 9, 1.5);
        });
    }, { kacheln: [1, 1] });
    const preisMat = new THREE.MeshStandardMaterial({ map: preisBild, roughness: 0.6 });
    // Leiste der Länge l; blick: wohin sie zeigt (Drehung um y)
    function preisleiste(l, x, y, z, ry, h = 0.034) {
        const g = new THREE.PlaneGeometry(l, h);
        const uv = g.attributes.uv;
        for (let i = 0; i < uv.count; i++) uv.setX(i, uv.getX(i) * l / 1.92);
        const n = netz(g, preisMat, x, y, z);
        n.rotation.y = ry; n.castShadow = false;
        return n;
    }
    const lochBild = k.bild('sup-lochwand', 64, 64, (c) => {
        c.fillStyle = '#e9e9e4'; c.fillRect(0, 0, 64, 64);
        c.fillStyle = '#c4c4be';
        for (let y = 4; y < 64; y += 8) for (let x = 4; x < 64; x += 8) { c.beginPath(); c.arc(x, y, 1.3, 0, 7); c.fill(); }
    }, { kacheln: [6, 12] });
    const lochwand = new THREE.MeshStandardMaterial({ map: lochBild, roughness: 0.7 });

    // ------------------------------------------------------------------ Gondelregal (zwei Seiten, Kopf nach Süden)
    const EBENEN = [0.14, 0.5, 0.85, 1.19, 1.51];
    function gondel(x, z1, z2) {
        const L = z2 - z1, zm = (z1 + z2) / 2;
        kiste(1.0, 0.13, L, dunkel, x, 0, zm);
        kiste(0.05, 1.74, L, lochwand, x, 0.13, zm);
        kiste(0.34, 0.03, L, weiss, x, 1.87, zm);
        kiste(1.0, 1.9, 0.03, weiss, x, 0, z1 - 0.015);                      // Abschlusswand im Norden
        const n = Math.round(L / 1.4);
        for (let i = 0; i <= n; i++) kiste(0.12, 1.74, 0.035, grau, x, 0.13, z1 + i * L / n);
        const west = [], ost = [], kopf = [];
        EBENEN.forEach((y) => {
            [-1, 1].forEach(s => {
                kiste(0.455, 0.025, L, weiss, x + s * 0.2725, y - 0.025, zm);
                preisleiste(L, x + s * 0.502, y - 0.012, zm, s * Math.PI / 2);
            });
            west.push({ o: [x - 0.5, y, z1 + 0.03], lang: L - 0.06, entlang: [0, 1], hinein: [1, 0], tiefe: 0.42 });
            ost.push({ o: [x + 0.5, y, z2 - 0.03], lang: L - 0.06, entlang: [0, -1], hinein: [-1, 0], tiefe: 0.42 });
        });
        // Kopfregal nach Süden
        kiste(1.0, 0.13, 0.5, dunkel, x, 0, z2 + 0.25);
        kiste(1.0, 1.77, 0.03, lochwand, x, 0.13, z2 + 0.015);
        [-1, 1].forEach(s => kiste(0.03, 1.9, 0.5, weiss, x + s * 0.485, 0, z2 + 0.25));
        EBENEN.forEach((y) => {
            kiste(0.94, 0.025, 0.46, weiss, x, y - 0.025, z2 + 0.26);
            preisleiste(0.94, x, y - 0.012, z2 + 0.492, 0);
            kopf.push({ o: [x - 0.46, y, z2 + 0.49], lang: 0.92, entlang: [1, 0], hinein: [0, -1], tiefe: 0.4 });
        });
        k.hindernis(x - 0.52, z1 - 0.04, x + 0.52, z2 + 0.52, 1.9);
        return { west, ost, kopf, x, z1, z2 };
    }

    // ------------------------------------------------------------------ Kühlregal an der Nordwand (offen, mit Lichtleisten)
    const KUEHL = [[0.36, 0.62], [0.72, 0.5], [1.05, 0.46], [1.36, 0.42], [1.66, 0.38]];      // Höhe, Tiefe je Boden
    function kuehlregal(x1, x2, zw) {
        const L = x2 - x1, xm = (x1 + x2) / 2;
        const ohne = (n) => { n.castShadow = false; return n; };       // innen ist es hell: nichts wirft Schatten hinein
        kiste(L, 0.34, 0.86, weiss, xm, 0, zw + 0.43);
        ohne(kiste(L, 0.1, 0.02, dunkel, xm, 0.02, zw + 0.865));
        ohne(kiste(L, 1.78, 0.04, innenHell, xm, 0.34, zw + 0.03));
        ohne(kiste(L, 0.2, 0.74, weiss, xm, 2.0, zw + 0.37));
        ohne(kiste(L, 0.16, 0.02, gruen, xm, 2.02, zw + 0.75));
        ohne(netz(new THREE.BoxGeometry(L - 0.1, 0.02, 0.05), leuchte, xm, 1.985, zw + 0.66));
        const n = Math.round(L / 2);
        for (let i = 0; i <= n; i++) {
            const x = x1 + i * L / n;
            ohne(kiste(0.04, 2.2, 0.86, weiss, x, 0, zw + 0.43));
        }
        const faecher = [];
        KUEHL.forEach(([y, t], i) => {
            ohne(kiste(L - 0.04, 0.02, t, i ? weiss : hellgrau, xm, y - 0.02, zw + 0.05 + t / 2));
            preisleiste(L - 0.04, xm, y - 0.008, zw + 0.052 + t, 0, 0.03).castShadow = false;
            if (i) ohne(netz(new THREE.BoxGeometry(L - 0.1, 0.012, 0.025), leuchte, xm, y - 0.03, zw + t));
            faecher.push({ o: [x1 + 0.04, y, zw + 0.05 + t], lang: L - 0.08, entlang: [1, 0], hinein: [0, -1], tiefe: t - 0.04 });
        });
        k.hindernis(x1 - 0.02, zw, x2 + 0.02, zw + 0.88);
        return { faecher, x1, x2, zw };
    }

    // ------------------------------------------------------------------ Tiefkühltruhe (Schiebedeckel aus Glas)
    function truhe(x1, x2, z1, z2) {
        const w = x2 - x1, l = z2 - z1, xm = (x1 + x2) / 2, zm = (z1 + z2) / 2;
        kiste(w, 0.1, l, dunkel, xm, 0, zm);
        kiste(w, 0.66, 0.05, weiss, xm, 0.1, z1 + 0.025); kiste(w, 0.66, 0.05, weiss, xm, 0.1, z2 - 0.025);
        kiste(0.05, 0.66, l, weiss, x1 + 0.025, 0.1, zm); kiste(0.05, 0.66, l, weiss, x2 - 0.025, 0.1, zm);
        kiste(w - 0.1, 0.03, l - 0.1, innenHell, xm, 0.36, zm).castShadow = false;
        [[x1, x1 + 0.06], [x2 - 0.06, x2]].forEach(([a, b]) => kiste(b - a, 0.04, l, stahl, (a + b) / 2, 0.76, zm));
        [z1 + 0.03, zm, z2 - 0.03].forEach(z => kiste(w, 0.04, 0.06, stahl, xm, 0.76, z));
        const deckel = netz(new THREE.BoxGeometry(w - 0.1, 0.008, l - 0.1), glas, xm, 0.795, zm);
        deckel.castShadow = false; deckel.userData.einzeln = true;
        preisleiste(l, x1 - 0.002, 0.62, zm, -Math.PI / 2); preisleiste(l, x2 + 0.002, 0.62, zm, Math.PI / 2);
        k.hindernis(x1, z1, x2, z2, 0.8);
        return { x1, x2, z1, z2, boden: 0.39 };
    }

    // ------------------------------------------------------------------ Holzkiste; m = Lage (Matrix4)
    const kistenGeo = (() => {
        const teile = [], w = 0.94, d = 0.56, h = 0.15, s = 0.014;
        const brett = (bw, bh, bd, x, y, z) => { const g = new THREE.BoxGeometry(bw, bh, bd); g.translate(x, y, z); teile.push(g); };
        brett(w, s, d, 0, s / 2, 0);
        [-1, 1].forEach(q => { brett(w, h, s, 0, h / 2, q * (d / 2 - s / 2)); brett(s, h, d, q * (w / 2 - s / 2), h / 2, 0); });
        return W.vereine(teile);
    })();
    function holzkiste(m, material = holz) {
        const n = new THREE.Mesh(kistenGeo, material);
        n.applyMatrix4(m);
        n.castShadow = true; n.receiveShadow = true;
        fest.add(n);
        return n;
    }
    const lage = (x, y, z, ry, neig) => { const o = new THREE.Object3D(); o.position.set(x, y, z); o.rotation.set(neig, ry, 0, 'YXZ'); o.updateMatrix(); return o.matrix.clone(); };

    // Kleines Kreideschild: Name und Preis (ein Bild für alle, 4 × 8 Felder)
    const tafelTexte = [];
    const tafelBild = () => k.bild('sup-tafeln', 1024, 1024, (c) => {
        c.fillStyle = '#1c2420'; c.fillRect(0, 0, 1024, 1024);
        tafelTexte.forEach(([name, preis], i) => {
            const x = (i % 4) * 256, y = Math.floor(i / 4) * 128;
            c.strokeStyle = '#c9a26b'; c.lineWidth = 8; c.strokeRect(x + 4, y + 4, 248, 120);
            c.fillStyle = '#f6f2e6'; c.textAlign = 'center'; c.textBaseline = 'alphabetic';
            let px = 46; do { c.font = `700 ${px}px Caveat, Manrope`; px -= 2; } while (c.measureText(name).width > 226 && px > 14);
            c.fillText(name, x + 128, y + 56);
            c.fillStyle = '#ffd86a'; c.font = '700 42px Caveat, Manrope'; c.fillText(preis, x + 128, y + 104);
        });
    });
    const tafelMat = new THREE.MeshStandardMaterial({ roughness: 0.8 });
    function kreideschild(name, preis, x, y, z, ry, breit = 0.3) {
        const i = tafelTexte.push([name, preis]) - 1;
        const g = new THREE.BoxGeometry(breit, breit / 2, 0.012);
        const uv = g.attributes.uv, u0 = (i % 4) / 4, v1 = 1 - Math.floor(i / 4) / 8;
        for (let j = 0; j < uv.count; j++) {
            const vorn = j >= 16 && j < 20;            // Vorderseite (+z); der Rest zeigt ein Stück dunkle Tafel
            uv.setXY(j, vorn ? u0 + uv.getX(j) / 4 : u0 + 0.02, vorn ? v1 - 1 / 8 + uv.getY(j) / 8 : v1 - 0.06);
        }
        const n = netz(g, tafelMat, x, y, z);
        n.rotation.y = ry; n.castShadow = false;
        return n;
    }
    const tafelnFertig = () => { tafelMat.map = tafelBild(); tafelMat.needsUpdate = true; };

    // ------------------------------------------------------------------ Obst- und Gemüseregal an der Westwand
    // plaetze: [{ z, stufe (0 unten, 1 oben), sorte, name, preis, opt }] – jede Kiste 1 m breit
    function obstregal(xw, z1, z2, plaetze) {
        const L = z2 - z1, zm = (z1 + z2) / 2;
        kiste(0.98, 0.46, L, holzDunkel, xw + 0.49, 0, zm);
        kiste(0.6, 0.5, L, holzDunkel, xw + 0.3, 0.46, zm);
        kiste(0.06, 2.3, L, holzDunkel, xw + 0.03, 0, zm);
        kiste(0.5, 0.05, L, holzDunkel, xw + 0.25, 2.3, zm);
        const licht = netz(new THREE.BoxGeometry(0.06, 0.02, L - 0.2), leuchte, xw + 0.42, 2.285, zm); licht.castShadow = false;
        const kisten = [];
        plaetze.forEach(p => {
            const oben = p.stufe === 1;
            const m = lage(xw + (oben ? 0.36 : 0.66), oben ? 1.02 : 0.5, p.z, Math.PI / 2, oben ? 0.42 : 0.2);
            holzkiste(m);
            if (p.sorte) W.haufen(p.sorte, m, 0.9, 0.52, p.opt || {});
            if (p.name) kreideschild(p.name, p.preis, xw + (oben ? 0.07 : 0.987), oben ? 1.46 : 0.3, p.z, Math.PI / 2, oben ? 0.34 : 0.4);
            kisten.push({ ...p, x: xw + (oben ? 0.36 : 0.66), y: oben ? 1.02 : 0.5 });
        });
        k.hindernis(xw, z1, xw + 1.0, z2);
        return kisten;
    }
    // Inseltisch mit flachen Kisten (plaetze: [{ x, z, sorte, name, preis, opt }])
    function obsttisch(x1, x2, z1, z2, plaetze) {
        const xm = (x1 + x2) / 2, zm = (z1 + z2) / 2;
        kiste(x2 - x1, 0.06, z2 - z1, holz, xm, 0.72, zm);
        kiste(x2 - x1 - 0.1, 0.62, z2 - z1 - 0.1, holzDunkel, xm, 0.1, zm);
        kiste(x2 - x1 - 0.2, 0.1, z2 - z1 - 0.2, dunkel, xm, 0, zm);
        plaetze.forEach(p => {
            const m = lage(p.x, 0.78, p.z, p.ry || 0, 0);
            holzkiste(m);
            W.haufen(p.sorte, m, 0.9, 0.52, p.opt || {});
            if (p.name) kreideschild(p.name, p.preis, p.x, 1.02, p.z + (p.ry ? 0 : 0.0), p.blick ?? Math.PI / 2, 0.26);
        });
        k.hindernis(x1, z1, x2, z2, 0.8);
    }

    // ------------------------------------------------------------------ Brotstand (Holz, schräge Böden, nach Süden)
    function brotstand(x1, x2, z) {
        const w = x2 - x1, xm = (x1 + x2) / 2;
        [x1 + 0.02, x2 - 0.02].forEach(x => kiste(0.04, 1.75, 0.6, holz, x, 0, z + 0.3));
        kiste(w, 1.75, 0.03, holz, xm, 0, z + 0.015);
        kiste(w, 0.3, 0.6, holzDunkel, xm, 0, z + 0.3);
        const boeden = [];
        [0.42, 0.82, 1.2].forEach(y => {
            const b = kiste(w - 0.08, 0.025, 0.52, holz, xm, y, z + 0.31); b.rotation.x = 0.3;
            const lippe = kiste(w - 0.08, 0.07, 0.02, holz, xm, y - 0.07, z + 0.57);
            lippe.castShadow = false;
            boeden.push({ y: y + 0.02, z: z + 0.31, x1: x1 + 0.08, x2: x2 - 0.08 });
        });
        k.hindernis(x1, z, x2, z + 0.62, 1.75);
        return boeden;
    }

    // ------------------------------------------------------------------ Theke für Käse und Wurst (Blick nach Süden)
    function theke(x1, x2, zv) {            // zv = Vorderkante
        const L = x2 - x1, xm = (x1 + x2) / 2, zh = zv - 1.0;
        kiste(L, 0.84, 0.94, weiss, xm, 0, zv - 0.5);
        kiste(L, 0.74, 0.03, rot, xm, 0.1, zv - 0.015);
        kiste(L + 0.02, 0.1, 0.04, stahl, xm, 0, zv - 0.01);
        kiste(L, 0.035, 0.05, stahl, xm, 0.84, zv - 0.03);
        // Auslage: weiße, leicht nach vorn geneigte Fläche, von oben beleuchtet
        const deck = kiste(L - 0.06, 0.02, 0.66, innenHell, xm, 0.87, zv - 0.38); deck.rotation.x = 0.1; deck.castShadow = false;
        const stuetzen = [x1 + 0.02, x2 - 0.02];
        for (let x = x1 + 1.5; x < x2 - 0.5; x += 1.5) stuetzen.push(x);
        stuetzen.forEach(x => { kiste(0.03, 0.44, 0.03, stahl, x, 0.84, zv - 0.04).castShadow = false; });
        const scheibe = netz(new THREE.BoxGeometry(L - 0.02, 0.5, 0.008), glas, xm, 1.08, zv - 0.1);
        scheibe.rotation.x = -0.26; scheibe.castShadow = false; scheibe.userData.einzeln = true;
        const oben = netz(new THREE.BoxGeometry(L - 0.02, 0.008, 0.32), glas, xm, 1.3, zv - 0.31);
        oben.castShadow = false; oben.userData.einzeln = true;
        [x1 + 0.004, x2 - 0.004].forEach(x => { const s = netz(new THREE.BoxGeometry(0.008, 0.44, 0.72), glas, x, 1.07, zv - 0.4); s.castShadow = false; s.userData.einzeln = true; });
        kiste(1.0, 0.03, 0.5, stahl, x2 - 0.9, 1.29, zh + 0.25).castShadow = false;       // Ablage hinten (für die Waage)
        kiste(1.0, 0.45, 0.03, stahl, x2 - 0.9, 0.84, zh + 0.5).castShadow = false;
        kiste(L, 0.05, 0.025, stahl, xm, 0.46, zv + 0.012).castShadow = false;           // Stoßleiste
        netz(new THREE.BoxGeometry(L - 0.2, 0.014, 0.03), leuchte, xm, 1.275, zv - 0.5).castShadow = false;
        k.hindernis(x1 - 0.4, zh - 1.6, x2 + 0.4, zv);
        return { x1, x2, zv, zh, deckY: 0.89, deckNeig: 0.1 };
    }
    // Waage mit Anzeige zum Kunden
    function waage(x, y, z) {
        kiste(0.3, 0.07, 0.28, stahl, x, y, z);
        kiste(0.32, 0.012, 0.3, chrom, x, y + 0.075, z);
        kiste(0.03, 0.3, 0.03, stahl, x + 0.1, y + 0.07, z - 0.1);
        const kopf = kiste(0.22, 0.13, 0.04, dunkel, x + 0.1, y + 0.36, z - 0.1);
        const bildschirm = k.bild('sup-waage', 256, 128, (c) => {
            c.fillStyle = '#0c1410'; c.fillRect(0, 0, 256, 128);
            c.fillStyle = '#6fe08a'; c.font = '700 44px Manrope'; c.textAlign = 'right'; c.textBaseline = 'middle';
            c.fillText('0,200', 196, 40); c.font = '700 20px Manrope'; c.fillText('кг', 240, 46);
            c.font = '700 34px Manrope'; c.fillText('240,00', 196, 96); c.font = '700 20px Manrope'; c.fillText('₽', 236, 100);
            c.textAlign = 'left'; c.font = '600 13px Manrope'; c.fillStyle = '#4a9a5e'; c.fillText('МАССА', 12, 22); c.fillText('СТОИМОСТЬ', 12, 78);
        });
        const anzeige = netz(new THREE.PlaneGeometry(0.2, 0.1), new THREE.MeshBasicMaterial({ map: bildschirm }), x + 0.1, y + 0.425, z - 0.078);
        anzeige.castShadow = false;
        return kopf;
    }

    // ------------------------------------------------------------------ Kasse: Band, Scanner, Bildschirm, Stuhl
    function kasse(x1, x2, z1, z2, offen) {        // Kunde geht westlich vorbei (x < x1), die Kasse sitzt östlich
        const w = x2 - x1, xm = (x1 + x2) / 2, L = z2 - z1;
        kiste(w, 0.84, L, hellgrau, xm, 0, (z1 + z2) / 2);
        kiste(w + 0.02, 0.1, L + 0.02, dunkel, xm, 0, (z1 + z2) / 2);
        kiste(w + 0.04, 0.035, L + 0.04, stahl, xm, 0.84, (z1 + z2) / 2);
        const bandLang = L * 0.5;
        const bandBild = k.bild('sup-band', 64, 64, (c) => {
            c.fillStyle = '#1d1d20'; c.fillRect(0, 0, 64, 64);
            c.fillStyle = '#2a2a2e'; for (let y = 0; y < 64; y += 8) c.fillRect(0, y, 64, 1.5);
        }, { kacheln: [1, bandLang / 0.3] });
        const band = netz(new THREE.BoxGeometry(w - 0.16, 0.012, bandLang), new THREE.MeshStandardMaterial({ map: bandBild, roughness: 0.85 }), xm, 0.882, z1 + 0.1 + bandLang / 2);
        band.castShadow = false; band.userData.einzeln = true;
        // Scanner: Glasplatte im Stahlrahmen, rotes Licht
        const zs = z1 + 0.1 + bandLang + 0.3;
        kiste(w - 0.2, 0.01, 0.42, schwarz, xm, 0.876, zs).castShadow = false;
        const laser = netz(new THREE.BoxGeometry(0.3, 0.004, 0.02), new THREE.MeshBasicMaterial({ color: new THREE.Color(3, 0.15, 0.1) }), xm, 0.889, zs);
        laser.castShadow = false; laser.userData.einzeln = true;
        // Packmulde am Ende, leicht vertieft
        const zp = (zs + 0.25 + z2) / 2;
        kiste(w - 0.1, 0.006, z2 - zs - 0.3, chrom, xm, 0.878, zp).castShadow = false;
        // Bildschirm der Kasse (zur Kassiererin) und Preisanzeige (zum Kunden)
        kiste(0.05, 0.5, 0.05, dunkel, x2 - 0.06, 0.875, zs + 0.5);
        const schirm = kiste(0.04, 0.26, 0.36, dunkel, x2 - 0.06, 1.3, zs + 0.5);
        const anzeigeBild = k.bild('sup-kasse-' + (offen ? 'an' : 'aus'), 256, 128, (c) => {
            c.fillStyle = '#0c1410'; c.fillRect(0, 0, 256, 128);
            if (!offen) return;
            c.fillStyle = '#6fe08a'; c.font = '700 26px Manrope'; c.textAlign = 'left'; c.textBaseline = 'middle';
            c.fillText('ИТОГО', 16, 40); c.textAlign = 'right'; c.font = '700 46px Manrope'; c.fillText('0,00 ₽', 240, 88);
        });
        const anzeige = netz(new THREE.PlaneGeometry(0.32, 0.16), new THREE.MeshBasicMaterial({ map: anzeigeBild }), x2 - 0.081, 1.43, zs + 0.5);
        anzeige.rotation.y = -Math.PI / 2; anzeige.castShadow = false;
        // Kartenterminal auf einem Arm an der Kundenseite
        kiste(0.03, 0.22, 0.03, dunkel, x1 + 0.08, 0.875, zs + 0.42);
        const term = kiste(0.09, 0.03, 0.16, schwarz, x1 + 0.08, 1.09, zs + 0.42); term.rotation.z = 0.5;
        // Trennstäbe auf dem Band
        [0.5, 1.1].forEach((d, i) => { const st2 = kiste(w - 0.2, 0.035, 0.035, i ? gruen : rot, xm, 0.888, z1 + d); st2.castShadow = false; });
        // Nummernleuchte
        zylinder(0.02, 1.25, stahl, x2 - 0.08, 0.875, z1 + 0.12, 8);
        const lampe = netz(new THREE.BoxGeometry(0.24, 0.24, 0.06), new THREE.MeshBasicMaterial({ color: offen ? new THREE.Color(0.25, 1.9, 0.5) : new THREE.Color(1.6, 0.16, 0.12) }), x2 - 0.08, 2.24, z1 + 0.12);
        lampe.castShadow = false;
        // Regal mit Kleinkram an der Kundenseite
        const kram = [];
        [0.36, 0.56, 0.74].forEach(y => {
            kiste(0.14, 0.015, bandLang - 0.3, weiss, x1 - 0.07, y, z1 + 0.25 + (bandLang - 0.3) / 2).castShadow = false;
            kram.push({ o: [x1 - 0.14, y + 0.015, z1 + 0.25], lang: bandLang - 0.3, entlang: [0, 1], hinein: [1, 0], tiefe: 0.12 });
        });
        return { band, bandBild, laser, schirm, zs, zp, x1, x2, z1, z2, kram, y: 0.888 };
    }
    function stuhl(x, z, ry) {
        const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; fest.add(g);
        zylinder(0.03, 0.42, chrom, 0, 0.06, 0, 8, 0.03, g);
        for (let i = 0; i < 5; i++) { const b = kiste(0.3, 0.03, 0.04, dunkel, 0, 0.03, 0, g); b.rotation.y = i * 1.257; b.position.x = Math.sin(i * 1.257 + Math.PI / 2) * 0.15; b.position.z = Math.cos(i * 1.257 + Math.PI / 2) * 0.15; }
        kiste(0.44, 0.07, 0.44, schwarz, 0, 0.48, 0, g);
        kiste(0.42, 0.42, 0.06, schwarz, 0, 0.62, -0.22, g);
    }
    // Tütenhalter: weiße Tüten mit grünem Aufdruck, hängen am Ende der Kasse
    function tueten(x, z) {
        const bild = k.bild('sup-tuete', 256, 256, (c) => {
            c.fillStyle = '#fbfbf8'; c.fillRect(0, 0, 256, 256);
            c.fillStyle = '#3f8f5f'; c.font = '800 44px Manrope'; c.textAlign = 'center'; c.fillText('ГОРОД', 128, 150);
            c.font = '700 20px Manrope'; c.fillText('супермаркет', 128, 182);
            c.beginPath(); c.ellipse(128, 86, 34, 17, -0.6, 0, 7); c.fill();
            c.strokeStyle = '#d9d9d2'; c.lineWidth = 2; c.strokeRect(1, 1, 254, 254);
        });
        const mat = new THREE.MeshStandardMaterial({ map: bild, roughness: 0.5 });
        kiste(0.04, 0.9, 0.04, stahl, x, 0, z);
        kiste(0.3, 0.02, 0.04, stahl, x, 0.9, z);
        for (let i = 0; i < 7; i++) {
            const t = netz(new THREE.BoxGeometry(0.34, 0.42, 0.006), mat, x - 0.03 - i * 0.012, 0.66 - i * 0.004, z + 0.03 + i * 0.012);
            t.rotation.y = -Math.PI / 2 + 0.25; t.rotation.z = (i - 3) * 0.01;
        }
        return k.quader(x - 0.24, 0.42, z - 0.16, x + 0.2, 0.94, z + 0.26);
    }

    // ------------------------------------------------------------------ Einkaufswagen und Körbe
    const gitterBild = k.bild('sup-gitter', 64, 64, (c) => {
        c.clearRect(0, 0, 64, 64);
        c.strokeStyle = '#ffffff'; c.lineWidth = 14;
        c.strokeRect(0, 0, 64, 64);
    }, { kacheln: [1, 1] });
    gitterBild.generateMipmaps = false; gitterBild.minFilter = THREE.LinearFilter;      // sonst zerfällt das Gitter in der Ferne zu Punkten
    const gitter = new THREE.MeshStandardMaterial({ map: gitterBild, alphaTest: 0.35, roughness: 0.2, metalness: 1, color: 0xe6e8ea, side: THREE.DoubleSide });
    const gitterRot = new THREE.MeshStandardMaterial({ map: gitterBild, alphaTest: 0.35, roughness: 0.4, color: 0xd0342c, side: THREE.DoubleSide });
    // Viereck aus vier Ecken, das Gitterbild in Maschen der Weite m gekachelt
    function wand(a, b, c2, d, m = 0.045) {
        const lu = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]) / m, lv = Math.hypot(d[0] - a[0], d[1] - a[1], d[2] - a[2]) / m;
        return W.ausFlaechen([[[a, b, c2, d], [[0, 0], [lu, 0], [lu, lv], [0, lv]]]]);
    }
    function korbForm(wo, lo, wu, lu, h, m) {       // offener Korb: oben wo × lo, unten wu × lu
        const o = (sx, sz) => [sx * wo / 2, h, sz * lo / 2], u = (sx, sz) => [sx * wu / 2, 0, sz * lu / 2];
        return W.vereine([
            wand(u(-1, 1), u(1, 1), o(1, 1), o(-1, 1), m), wand(u(1, -1), u(-1, -1), o(-1, -1), o(1, -1), m),
            wand(u(1, 1), u(1, -1), o(1, -1), o(1, 1), m), wand(u(-1, -1), u(-1, 1), o(-1, 1), o(-1, -1), m),
            wand(u(-1, -1), u(1, -1), u(1, 1), u(-1, 1), m),
        ]);
    }
    const wagenKorb = korbForm(0.56, 0.9, 0.44, 0.7, 0.46, 0.05);
    function wagen(x, z, ry, eltern = fest) {
        const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; eltern.add(g);
        const kb = netz(wagenKorb, gitter, 0, 0.52, 0, g);
        // Rand oben, Gestell, Griff
        [[0.56, 0.02, 0, 0.45], [0.56, 0.02, 0, -0.45]].forEach(([bw, bd, bx, bz]) => kiste(bw, 0.02, bd, chrom, bx, 0.97, bz, g));
        [-0.28, 0.28].forEach(bx => kiste(0.02, 0.02, 0.9, chrom, bx, 0.97, 0, g));
        [-0.2, 0.2].forEach(bx => { kiste(0.025, 0.025, 0.86, chrom, bx, 0.17, 0.02, g); const st2 = kiste(0.025, 0.42, 0.025, chrom, bx, 0.17, -0.36, g); st2.rotation.x = 0.25; });
        kiste(0.44, 0.02, 0.025, chrom, 0, 0.2, 0.4, g);
        [-0.26, 0.26].forEach(bx => { const st2 = kiste(0.022, 0.2, 0.022, chrom, bx, 0.95, -0.5, g); st2.rotation.x = 0.5; });
        const griff = netz(new THREE.CylinderGeometry(0.018, 0.018, 0.6, 10), rot, 0, 1.11, -0.555, g); griff.rotation.z = Math.PI / 2;
        [[-0.2, 0.38], [0.2, 0.38], [-0.2, -0.38], [0.2, -0.38]].forEach(([bx, bz]) => {
            const r = netz(new THREE.CylinderGeometry(0.055, 0.055, 0.03, 12), gummi, bx, 0.055, bz, g); r.rotation.z = Math.PI / 2;
            kiste(0.03, 0.08, 0.03, grau, bx, 0.09, bz, g);
        });
        return { g, kb };
    }
    const tragKorb = korbForm(0.3, 0.44, 0.24, 0.36, 0.2, 0.03);
    function korb(x, y, z, ry = 0, eltern = fest, einzeln = false) {
        const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; eltern.add(g);
        if (einzeln) g.userData.einzeln = true;
        netz(tragKorb, gitterRot, 0, 0, 0, g);
        [[0.31, 0.022, 0, 0.225], [0.31, 0.022, 0, -0.225]].forEach(([bw, bd, bx, bz]) => kiste(bw, 0.022, bd, rot, bx, 0.19, bz, g));
        [-0.155, 0.155].forEach(bx => kiste(0.022, 0.022, 0.47, rot, bx, 0.19, 0, g));
        kiste(0.25, 0.012, 0.37, rot, 0, 0, 0, g);
        return g;
    }
    function korbstapel(x, z, n = 7) {
        kiste(0.36, 0.1, 0.5, dunkel, x, 0, z);
        for (let i = 0; i < n; i++) korb(x, 0.1 + i * 0.075, z);
        // Griffe des obersten Korbs
        [-0.07, 0.07].forEach(d => { const b = netz(new THREE.TorusGeometry(0.11, 0.008, 6, 14, Math.PI), schwarz, x, 0.3 + (n - 1) * 0.075, z + d); b.rotation.x = d > 0 ? 0.9 : -0.9; });
        return k.quader(x - 0.2, 0, z - 0.27, x + 0.2, 0.36 + (n - 1) * 0.075, z + 0.27);
    }

    // Menschen: gemeinsam mit den anderen 3D-Räumen (static/raum3d_leute.js)
    const { mensch } = leute(k);

    return { gondel, kuehlregal, truhe, obstregal, obsttisch, brotstand, theke, waage, kasse, stuhl, tueten, wagen, korb, korbstapel, mensch, holzkiste, lage, kreideschild, tafelnFertig, preisleiste,
        stoffe: { weiss, hellgrau, grau, dunkel, chrom, stahl, schwarz, rot, gruen, glas, leuchte, holz, holzDunkel, innenHell }, EBENEN, KUEHL };
}
