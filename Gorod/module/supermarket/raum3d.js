// Supermarkt in 3D – der Raum: Wände, Decke, Licht, Aufstellung, Klickflächen der 23 Wörter, Wege.
// Blick von oben: Norden = −z. Eingang im Süden, links (Westen) Obst und Gemüse, in der Mitte zwei
// Regalreihen mit Kopfregalen (Tee, Saft, Wasser, Eier) und der Brotstand, hinten das Kühlregal,
// hinten rechts die Theke, vorn rechts die Kasse mit dem Ausgang.
// Regel für die Ware: Was ein Wort der Stufen ist (сок, вода́, молоко́ …), steht nur an seiner Klickfläche –
// sonst tippt man beim Hören richtig und bekommt nichts. Alles andere ist benanntes Drumherum (NAMEN).

import { ladeModelle, stelleAuf } from '/static/raum3d_modell.js';
import { waren } from './raum3d_waren.js';
import { moebel } from './raum3d_moebel.js';

const X1 = -11, X2 = 11, Z1 = -8, Z2 = 8, H = 3.5;

// Drumherum: Ware ohne Stufe und Einrichtung haben Wortkarten (inhalt.umgebung, Quelle werkzeuge/supermarket_umgebung.py); zwei Sorten teilen sich eine.
const KARTE = { shokolad2: 'shokolad', yogurt2: 'yogurt' };
const OHNE = new Set(['sok', 'sok2', 'sok3', 'sok4', 'chay', 'chay2', 'chay3', 'voda', 'voda5', 'yaytsa', 'moloko', 'moloko2', 'apfel', 'apfelgruen', 'banane', 'zitrone', 'tomate', 'gurke']);     // Wörter der Stufen
const name = (sorte) => (OHNE.has(sorte) ? null : KARTE[sorte] || sorte);
// wie hoch gestapelt wird
const STAPEL = { goroshek: 2, kukuruza: 2, sgushchenka: 2, tvorog: 3, maslo_s: 4, syrok: 4, yaytsa: 3, pechenye: 3, chay: 2, sosiski: 3, yogurt: 2, yogurt2: 2, smetana: 2, zhvachka: 4, batonchik: 3 };

let daten = null;
export async function vorab() { daten = daten || await ladeModelle('/module/supermarket/modell/', ['markt_halle', 'markt_regale', 'markt_tresen']); }

const LAMPEN = [-8.4, -5.2, -2.2, 0.9, 4.1, 8.3].flatMap(x => [-5.2, -1.7, 1.8, 5.5].map(z => [x, z]));      // wie werkzeuge/markt_blender/raum.py

export default function (k) {
    const { THREE, netz, quader } = k;
    const modelle = stelleAuf(k, daten), PI = Math.PI;
    const W = waren(k), M = moebel(k, W);
    const zone = (id, ...boxen) => boxen.forEach(b => k.zone(id, quader(...b)));
    k.grenzen(X1, Z1, X2, Z2);

    // ------------------------------------------------------------------ Aussicht und Glas (Boden, Wände, Decke, Schilder: Modell)
    // Draußen: die Galerie des GUM (gemaltes Bild hinter Glas), davor ein Stück Steinboden
    const galerie = k.bild('sup-galerie', 2048, 512, (c) => {
        const g = c.createLinearGradient(0, 0, 0, 512);
        g.addColorStop(0, '#dff0f7'); g.addColorStop(0.16, '#f6efdc'); g.addColorStop(1, '#e6d6b4');
        c.fillStyle = g; c.fillRect(0, 0, 2048, 512);
        c.strokeStyle = 'rgba(120,140,150,.5)'; c.lineWidth = 3;
        for (let x = 0; x < 2048; x += 64) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x + 30, 70); c.stroke(); }
        c.fillStyle = '#cdb98c'; c.fillRect(0, 76, 2048, 14); c.fillRect(0, 250, 2048, 16);
        for (let i = 0; i < 9; i++) {
            const x = 40 + i * 228;
            c.fillStyle = '#d9c9a0'; c.fillRect(x - 26, 90, 22, 422);
            // oberes Geschoss: Bogenfenster; unten: Schaufenster mit warmem Licht
            [[110, 120, '#9bb7c4'], [290, 190, '#5a4636']].forEach(([y, h, f], stock) => {
                c.fillStyle = f; c.beginPath(); c.moveTo(x, y + h); c.lineTo(x, y + 44); c.quadraticCurveTo(x + 88, y - 34, x + 176, y + 44); c.lineTo(x + 176, y + h); c.fill();
                if (stock) {
                    const w = c.createRadialGradient(x + 88, y + 90, 8, x + 88, y + 90, 120);
                    w.addColorStop(0, 'rgba(255,214,140,.95)'); w.addColorStop(1, 'rgba(255,190,110,0)');
                    c.fillStyle = w; c.fillRect(x, y, 176, h);
                }
                c.strokeStyle = '#f3ead2'; c.lineWidth = 5; c.beginPath(); c.moveTo(x + 88, y - 2); c.lineTo(x + 88, y + h); c.moveTo(x, y + 62); c.lineTo(x + 176, y + 62); c.stroke();
            });
        }
        c.fillStyle = '#b9ae98'; c.fillRect(0, 482, 2048, 30);
        // ein paar Spaziergänger
        [[200, '#3e4855'], [520, '#8a2f28'], [610, '#2f5d4f'], [1010, '#3a3a52'], [1330, '#7a5a3a'], [1700, '#2c3e50'], [1790, '#a0523a']].forEach(([x, f]) => {
            c.fillStyle = f; c.beginPath(); c.ellipse(x, 430, 17, 52, 0, 0, 7); c.fill();
            c.fillStyle = '#e8c4a4'; c.beginPath(); c.arc(x, 366, 12, 0, 7); c.fill();
        });
    }, { aniso: 4 });
    const draussen = netz(new THREE.PlaneGeometry(22, 5.5), new THREE.MeshBasicMaterial({ map: galerie, color: new THREE.Color(1.25, 1.2, 1.1) }), 2.5, 2.2, Z2 + 2.4);
    draussen.rotation.y = Math.PI; draussen.castShadow = false;
    const stein = netz(new THREE.PlaneGeometry(22, 2.6), new THREE.MeshBasicMaterial({ color: 0xcfc3aa }), 2.5, -0.01, Z2 + 1.25); stein.rotation.x = -PI / 2; stein.castShadow = false;

    // Glas von Eingang, Schaufenster und Ausgang
    const glas = new THREE.MeshBasicMaterial({ color: 0xeaf6fb, transparent: true, opacity: 0.1, depthWrite: false });
    [[-3.3, -0.7, 0.02, 2.45], [0.2, 5.4, 0.9, 2.6], [5.9, 8.5, 0.02, 2.45]].forEach(([a, b, u, o]) => {
        const s = netz(new THREE.PlaneGeometry(b - a, o - u), glas, (a + b) / 2, (u + o) / 2, Z2 + 0.05); s.rotation.y = PI; s.castShadow = false;
    });
    // Klickflächen der Halle (Lagen: werkzeuge/markt_blender/t_markthalle.py)
    zone('stena', [X1, 0, Z1, X2, H, Z1 + 0.02], [X1, 0, Z2 - 0.02, X2, H, Z2], [X1, 0, Z1, X1 + 0.02, H, Z2], [X2 - 0.02, 0, Z1, X2, H, Z2]);
    zone('potolok', [X1, 3.41, Z1, X2, H, Z2]);
    zone('plintus', [1.42, 0, Z1, 3.57, 0.14, Z1 + 0.04], [X2 - 0.04, 0, Z1, X2, 0.14, Z2], [X1, 0, 5.12, X1 + 0.04, 0.14, Z2], [X1, 0, Z2 - 0.04, -3.38, 0.14, Z2],
        [-0.62, 0, Z2 - 0.04, 5.82, 0.14, Z2], [8.58, 0, Z2 - 0.04, X2, 0.14, Z2]);
    zone('dver', [-3.38, 0, 7.95, -0.62, 2.54, 8.09], [5.82, 0, 7.95, 8.58, 2.54, 8.09]);
    zone('vkhod', [-2.55, 2.56, 7.9, -1.45, 2.88, 8]);
    zone('vykhod', [6.65, 2.56, 7.9, 7.75, 2.88, 8]);
    zone('okno', [0.08, 0.86, 7.87, 5.52, 2.67, 8.09]);
    zone('vyveska', [-9.17, 2.38, 1.56, -6.63, 2.86, 1.64], [-3.07, 2.38, 2.86, -1.33, 2.86, 2.94], [-4.37, 2.38, -6.04, -2.83, 2.86, -5.96], [5.53, 2.38, -4.94, 8.07, 2.86, -4.86],
        [5.78, 2.38, 1.16, 7.22, 2.86, 1.24], [X1, 2.58, -3.11, X1 + 0.04, 3.0, 2.11], [-4.81, 2.58, Z1, -0.39, 3.0, Z1 + 0.04], [3.99, 2.58, Z1, 9.61, 3.0, Z1 + 0.04],
        [X2 - 0.04, 2.58, 1.19, X2, 3.0, 5.61], [-8.61, 2.58, Z2 - 0.04, -4.59, 3.0, Z2], [1.1, 1.75, 3.08, 2.1, 2.05, 3.11]);
    zone('plakat', [10.94, 1.26, -4.53, X2, 2.5, -3.57], [10.94, 1.26, -1.38, X2, 2.5, -0.42], [-7.08, 1.26, 7.94, -6.12, 2.5, Z2]);
    [[10.55, 7.55], [-10.55, 7.55], [10.55, -7.55], [-10.55, -7.55]].forEach(([x, z]) => {
        zone('rastenie', [x - 0.34, 0, z - 0.34, x + 0.34, 1.75, z + 0.34]); k.hindernis(x - 0.3, z - 0.3, x + 0.3, z + 0.3);
    });
    LAMPEN.forEach(([x, z]) => zone('lampa', [x - 0.2, 2.84, z - 0.2, x + 0.2, 3.42, z + 0.2]));
    zone('ventilyatsiya', [-6.44, 3.39, -3.11, -5.86, 3.5, -2.59], [2.86, 3.39, 2.69, 3.44, 3.5, 3.21], [6.86, 3.39, -3.11, 7.44, 3.5, -2.59]);
    zone('gromkogovoritel', [-1.66, 3.39, 5.44, -1.34, 3.5, 5.76], [8.44, 3.39, 0.29, 8.76, 3.5, 0.61]);

    // ------------------------------------------------------------------ Ware in die Fächer
    // sorten: was nebeneinander im Fach steht (teilt die Länge gleichmäßig)
    function fuelle(fa, sorten, extra = {}) {
        const n = sorten.length;
        sorten.forEach((sorte, i) => {
            if (!sorte) return;
            const lang = fa.lang / n - 0.02, a = i * fa.lang / n + 0.01;
            const o = [fa.o[0] + fa.entlang[0] * a, fa.o[1], fa.o[2] + fa.entlang[1] * a];
            const m = W.masse(sorte);
            W.fach(sorte, o, lang, fa.entlang, fa.hinein, { tiefe: fa.tiefe, stapel: STAPEL[sorte] || 1, reihen: m.d < 0.03 ? 6 : 3, ...extra });
            const nm = name(sorte);
            if (nm) {       // Klickfläche des Namens: so hoch wie der Stapel und so tief wie die Reihen – auch schräg von oben trifft man die Ware
                const reihen = Math.max(1, Math.min(extra.reihen || (m.d < 0.03 ? 6 : 3), Math.floor(fa.tiefe / (m.d + 0.004)))), tief = Math.min(fa.tiefe, 0.012 + reihen * (m.d + 0.004));
                const e = [o[0] + fa.entlang[0] * lang - fa.hinein[0] * 0.03, o[2] + fa.entlang[1] * lang - fa.hinein[1] * 0.03];
                const h2 = [o[0] + fa.hinein[0] * tief, o[2] + fa.hinein[1] * tief];
                k.zone(nm, quader(Math.min(o[0], e[0], h2[0]), o[1], Math.min(o[2], e[1], h2[1]), Math.max(o[0], e[0], h2[0]), o[1] + m.h * (STAPEL[sorte] || 1), Math.max(o[2], e[1], h2[1])));
            }
        });
    }
    // Regalseite aus einem Vorrat füllen: je Boden und Hälfte eines Feldes eine Sorte, reihum versetzt
    function fuelleSeite(seite, vorrat, felder, nurNiedrig) {
        seite.forEach((fa, ebene) => {
            const sorten = [];
            for (let i = 0; i < felder * 2; i++) {
                let s = vorrat[(i + ebene * 3) % vorrat.length];
                // hohe Flaschen passen nur ganz unten und ganz oben
                if (W.masse(s).h > 0.3 && ebene > 0 && ebene < 4) s = nurNiedrig[(i + ebene) % nurNiedrig.length];
                sorten.push(s);
            }
            fuelle(fa, sorten);
        });
    }

    // Regal A (Westen) und B (Osten), dazwischen der Mittelgang
    const A = M.gondel(-3.7, -4.4, 2.6), B = M.gondel(-0.7, -4.4, 2.6);
    fuelleSeite(A.west, ['grechka', 'ris', 'makarony', 'muka', 'sahar', 'sol', 'maslo_p'], 5, ['grechka', 'ris', 'sol']);
    fuelleSeite(A.ost, ['goroshek', 'kukuruza', 'sgushchenka', 'varenye', 'myod', 'ogurtsy_m', 'kofe'], 5, ['goroshek']);
    fuelleSeite(B.west, ['pechenye', 'konfety', 'pryaniki', 'shokolad', 'shokolad2', 'kofe'], 5, ['pechenye']);
    fuelleSeite(B.ost, ['kvas', 'limonad', 'mors', 'kompot', 'limonad', 'kvas', 'mors'], 5, ['mors', 'kompot']);
    // Kopfregale: hier stehen die Wörter der Stufen
    fuelle(A.kopf[0], ['sok', 'sok2']); fuelle(A.kopf[1], ['sok3', 'sok4']);
    fuelle(A.kopf[2], ['chay']); fuelle(A.kopf[3], ['chay2', 'chay3']); fuelle(A.kopf[4], ['chay', 'chay2']);
    fuelle(B.kopf[0], ['voda5'], { reihen: 2 }); fuelle(B.kopf[1], ['voda']); fuelle(B.kopf[2], ['voda']);
    fuelle(B.kopf[3], ['yaytsa']); fuelle(B.kopf[4], ['yaytsa'], { stapel: 2 });
    [A, B].forEach(g => {
        // Regal ist nur, was man als Regal sieht: Böden mit Preisleiste, Rückwand, Sockel, Kranz, Stirnseiten. Ein Quader um das
        // ganze Regal finge schräge Blicke auf die Ware ab („полка“ statt „варенье“).
        const regal = (x1, y1, z1, x2, y2, z2, von) => k.hotspot('hs-polka', quader(g.x + x1, y1, z1, g.x + x2, y2, z2), von);
        regal(-0.03, 0, g.z1, 0.03, 1.98, g.z2, [-2.2, -1]);
        [0.14, 0.5, 0.85, 1.19, 1.51].forEach(y => regal(-0.51, y - 0.03, g.z1, 0.51, y, g.z2));
        regal(-0.51, 0, g.z1, 0.51, 0.12, g.z2); regal(-0.525, 1.87, g.z1 - 0.045, 0.525, 1.98, g.z2);
        regal(-0.525, 0, g.z1 - 0.045, 0.525, 1.98, g.z1 + 0.02); regal(-0.51, 0, g.z2 - 0.02, 0.51, 1.98, g.z2);
        k.hotspot('hs-polka', quader(g.x - 0.5, 0, g.z2, g.x + 0.5, 1.98, g.z2 + 0.485));      // Kopfregal rund um die Ware
    });
    const kopfBox = (g, y1, y2) => quader(g.x - 0.5, y1, g.z2, g.x + 0.5, y2, g.z2 + 0.53);
    k.hotspot('hs-sok', kopfBox(A, 0.13, 0.82), [-3.7, 5.6]);
    k.hotspot('hs-chay', kopfBox(A, 0.84, 1.86), [-3.7, 5.6]);
    k.hotspot('hs-voda', kopfBox(B, 0.13, 1.17), [-1.2, 5.6]);
    k.hotspot('hs-yaytsa', kopfBox(B, 1.18, 1.86), [-1.2, 5.6]);

    // Brotstand
    const brot = M.brotstand(0.9, 2.3, 2.45);
    brot.forEach((b, i) => {
        const n = i === 1 ? 4 : 5;
        for (let j = 0; j < n; j++) {
            const x = b.x1 + (j + 0.5) * (b.x2 - b.x1) / n;
            for (let r = 0; r < 2; r++) {
                const sorte = i === 1 ? 'baton' : 'laib', z = b.z - 0.12 + r * 0.24, y = b.y + (b.z - z) * Math.tan(0.3) + (i === 1 ? 0.012 : 0);
                W.lege(sorte, { x: x + (W.zufall() - 0.5) * 0.02, y, z, rx: 0.3, ry: i === 1 ? 0 : (W.zufall() - 0.5) * 0.12 });
            }
        }
    });
    k.hotspot('hs-khleb', quader(0.83, 0, 2.43, 2.37, 2.13, 3.1), [1.6, 5.4]);

    // Kühlregal an der Nordwand: vier Einheiten
    const kuehl = M.kuehlregal(-6.6, 1.4, Z1);
    const KUEHLPLAN = [      // je Boden (unten → oben): vier Einheiten, je Einheit eine oder zwei Sorten
        [['ryazhenka'], ['moloko'], ['kefir'], ['kefir']],
        [['smetana'], ['moloko2'], ['kefir', 'ryazhenka'], ['sosiski']],
        [['yogurt', 'yogurt2'], ['moloko'], ['smetana', 'yogurt'], ['sosiski', 'tvorog']],
        [['tvorog', 'syrok'], ['moloko2'], ['tvorog', 'maslo_s'], ['smetana']],
        [['maslo_s', 'sosiski'], ['moloko'], ['syrok', 'yogurt2'], ['ryazhenka']],
    ];
    kuehl.faecher.forEach((fa, ebene) => {
        KUEHLPLAN[ebene].forEach((sorten, einheit) => {
            const teil = { ...fa, o: [fa.o[0] + einheit * 2 + 0.02, fa.o[1], fa.o[2]], lang: 1.9 };
            fuelle(teil, sorten, { luecke: 0.04 });
        });
    });
    k.hotspot('hs-moloko', quader(-4.57, 0.34, Z1 + 0.06, -2.63, 1.97, Z1 + 0.7), [-3.6, -5.0]);
    // der Kühlschrank selbst: Rückwand, Sockel, Haube (die Ware davor hat eigene Flächen)
    k.hotspot('hs-kholodilnik', quader(-6.62, 0, Z1, 1.42, 2.2, Z1 + 0.12), [-1.6, -4.9]);
    k.hotspot('hs-kholodilnik', quader(-6.62, 0, Z1, 1.42, 0.34, Z1 + 0.88));
    k.hotspot('hs-kholodilnik', quader(-6.62, 1.99, Z1, 1.42, 2.2, Z1 + 0.76));

    // Tiefkühltruhen
    [M.truhe(2.6, 3.7, -3.8, -1.35), M.truhe(2.6, 3.7, -1.25, 1.2)].forEach((t, nr) => {
        const sorten = nr ? ['morozhenoe', 'ovoshchi_z'] : ['pelmeni', 'vareniki'];
        sorten.forEach((sorte, i) => {
            const m = W.masse(sorte), z1 = t.z1 + 0.1 + i * (t.z2 - t.z1 - 0.2) / 2, z2 = z1 + (t.z2 - t.z1 - 0.2) / 2 - 0.04;
            const flach = true;
            const lz = flach ? m.h : m.d, lx = m.w, hoch = flach ? m.d : m.h;
            for (let x = t.x1 + 0.1 + lx / 2; x < t.x2 - 0.08 - lx / 2 + 0.001; x += lx + 0.02) for (let z = z1 + lz / 2 + 0.02; z < z2 - lz / 2 + 0.03; z += lz + 0.015) for (let s = 0; s < 3; s++) {
                if (s === 2 && W.zufall() < 0.5) continue;
                W.lege(sorte, flach ? { x, y: t.boden + m.d / 2 + s * hoch, z: z + m.h / 2, rx: -Math.PI / 2, ry: (W.zufall() - 0.5) * 0.08 } : { x, y: t.boden + s * hoch, z, ry: (W.zufall() - 0.5) * 0.1 });
            }
            k.zone(name(sorte), quader(t.x1 + 0.06, 0.38, z1, t.x2 - 0.06, 0.8, z2));
        });
        // die Truhe als Wanne: ein voller Quader verdeckte die Ware darin
        zone('truhe', [t.x1, 0, t.z1, t.x2, 0.38, t.z2], [t.x1, 0, t.z1, t.x1 + 0.05, 0.79, t.z2], [t.x2 - 0.05, 0, t.z1, t.x2, 0.79, t.z2], [t.x1, 0, t.z1, t.x2, 0.79, t.z1 + 0.05], [t.x1, 0, t.z2 - 0.05, t.x2, 0.79, t.z2]);
    });

    // ------------------------------------------------------------------ Obst und Gemüse
    const gruenRot = [0xffffff, 0xffe0d8, 0xfff0c0];
    const OBST = [   // unten (stufe 0) vor allem die Wörter der Stufen, oben und an den Enden das Übrige
        { z: -5.5, stufe: 0, sorte: 'kartoffel', name: 'КАРТОФЕЛЬ', preis: '45 ₽/кг', opt: { rund: false, lagen: 3 } },
        { z: -4.5, stufe: 0, sorte: 'zwiebel', name: 'ЛУК', preis: '39 ₽/кг', opt: { lagen: 3 } },
        { z: -3.5, stufe: 0, sorte: 'moehre', name: 'МОРКОВЬ', preis: '49 ₽/кг', opt: { rund: false, lagen: 3, eng: 0.5 } },
        { z: -2.5, stufe: 0, sorte: 'kohl', name: 'КАПУСТА', preis: '35 ₽/кг', opt: { lagen: 1, eng: 1.02 } },
        { z: -1.25, stufe: 0, sorte: 'apfel', hs: 'hs-yabloki', name: 'ЯБЛОКИ', preis: '30 ₽/шт', opt: { lagen: 3 } },
        { z: -0.25, stufe: 0, sorte: 'banane', hs: 'hs-banany', name: 'БАНАНЫ', preis: '25 ₽/шт', opt: { rund: false, lagen: 2, eng: 0.62, streu: 0.15 } },
        { z: 0.75, stufe: 0, sorte: 'zitrone', hs: 'hs-limony', name: 'ЛИМОНЫ', preis: '45 ₽/шт', opt: { rund: false, lagen: 3, eng: 0.8 } },
        { z: 1.75, stufe: 0, sorte: 'tomate', hs: 'hs-pomidory', name: 'ПОМИДОРЫ', preis: '40 ₽/шт', opt: { lagen: 3 } },
        { z: 2.75, stufe: 0, sorte: 'gurke', hs: 'hs-ogurtsy', name: 'ОГУРЦЫ', preis: '35 ₽/шт', opt: { rund: false, lagen: 3, eng: 0.36 } },
        { z: 3.75, stufe: 0, sorte: 'paprika', name: 'ПЕРЕЦ', preis: '199 ₽/кг', opt: { lagen: 2, farben: [0xd8281c, 0xf2c21a, 0x3f9a2f, 0xf07a1a] } },
        { z: 4.5, stufe: 1, sorte: 'paprika', opt: { lagen: 2, farben: [0xd8281c, 0xf2c21a, 0xf07a1a] } },
        { z: -5.5, stufe: 1, sorte: 'kartoffel', opt: { rund: false, lagen: 2 } },
        { z: -4.5, stufe: 1, sorte: 'zwiebel', opt: { lagen: 2 } },
        { z: -3.5, stufe: 1, sorte: 'orange', name: 'АПЕЛЬСИНЫ', preis: '129 ₽/кг', opt: { lagen: 3 } },
        { z: -2.5, stufe: 1, sorte: 'orange', opt: { lagen: 3 } },
        { z: -1.25, stufe: 1, sorte: 'apfelgruen', hs: 'hs-yabloki', opt: { lagen: 3, farben: gruenRot } },
        { z: -0.25, stufe: 1, sorte: 'birne', name: 'ГРУШИ', preis: '159 ₽/кг', opt: { lagen: 2 } },
        { z: 0.75, stufe: 1, sorte: 'birne', opt: { lagen: 2 } },
        { z: 1.75, stufe: 1, sorte: 'orange', opt: { lagen: 3 } },
        { z: 2.75, stufe: 1, sorte: 'kohl', opt: { lagen: 1, eng: 1.02 } },
        { z: 3.75, stufe: 1, sorte: 'moehre', opt: { rund: false, lagen: 3, eng: 0.5 } },
    ];
    M.obstregal(X1, -6.1, 5.1, OBST).forEach(p => {
        // oben reicht die Fläche bis über das Schild an der Rückwand; unten hängt das Schild am Sockel und
        // bekommt eine eigene Fläche knapp vor der Sperre – wer das Schild antippt, meint die Ware
        const box = p.stufe ? quader(X1 + 0.06, 0.96, p.z - 0.48, X1 + 0.66, 1.58, p.z + 0.48) : quader(X1 + 0.36, 0.46, p.z - 0.48, X1 + 1.0, 0.94, p.z + 0.48);
        const boxen = [box];
        if (p.name && !p.stufe) boxen.push(quader(X1 + 0.9, 0.17, p.z - 0.23, X1 + 1.02, 0.43, p.z + 0.23));
        boxen.forEach((b, i) => {
            if (p.hs) k.hotspot(p.hs, b, i ? undefined : [-7.6, p.z]);
            else if (name(p.sorte)) k.zone(name(p.sorte), b);
        });
    });
    zone('yashchik', [X1, 0, -6.12, X1 + 1.0, 0.46, 5.12]);
    zone('tsennik', ...[-3.5, -0.25].map(z => [X1 + 0.02, 1.58, z - 0.26, X1 + 0.26, 1.86, z + 0.26]), ...[5.45, 6.7, 7.8].map(x => [x - 0.14, 1.1, -6.14, x + 0.14, 1.24, -5.5]));
    // Wassermelonen in einer großen Holzkiste
    {
        const [x, z] = [-9.2, 6.6];
        W.haufen('melone', M.lage(x, 0.14, z, 0, 0), 1.2, 1.0, { lagen: 2, rund: false, streu: 0.1 });
        k.hindernis(x - 0.67, z - 0.57, x + 0.67, z + 0.57);
        k.zone('melone', quader(x - 0.66, 0, z - 0.56, x + 0.66, 0.9, z + 0.56));
    }

    // ------------------------------------------------------------------ Theke
    const th = M.theke(3.9, 9.7, -5.5);
    const deck = M.lage((th.x1 + th.x2) / 2, th.deckY, th.zv - 0.38, 0, th.deckNeig);
    const ds = new THREE.Vector3(1, 1, 1), dq = new THREE.Quaternion(), dp = new THREE.Vector3(), de = new THREE.Euler();
    // Ware auf die geneigte Auslage legen (x im Raum, t = Abstand von der Mitte der Auslage nach vorn)
    function aufDeck(sorte, x, t, ry = 0, rz = 0, hoch = 0) {
        const m = W.masse(sorte);
        dp.set(x - (th.x1 + th.x2) / 2, 0.012 - m.unten + hoch, t);
        W.lege(sorte, { m: new THREE.Matrix4().compose(dp, dq.setFromEuler(de.set(0, ry, rz, 'YXZ')), ds).premultiply(deck) });
    }
    // Käse
    // eine Reihe quer über die Auslage
    function reihe(sorte, x1, x2, t, dreh = 0.25, luft = 0.035) {
        const m = W.masse(sorte);
        for (let x = x1 + m.w / 2; x < x2 - m.w / 2 + 0.001; x += m.w + luft) aufDeck(sorte, x, t + (W.zufall() - 0.5) * 0.02, (W.zufall() - 0.5) * dreh);
    }
    // Käse: hinten die Laibe, davor Keile und Stücke
    reihe('kaeselaib', 4.92, 6.12, -0.19, 0.5); aufDeck('kaeselaib', 5.1, -0.19, 0.4, 0, W.masse('kaeselaib').h);
    reihe('kaesekeil', 4.92, 6.12, 0.03, 0.9, 0.05); reihe('kaeseblock', 4.92, 6.12, 0.22, 0.2);
    // Wurst: dicke Kochwurst mit Anschnitt, dünne Salami
    for (let i = 0; i < 5; i++) {
        const x = 6.42 + (i % 2) * 0.03, t = -0.25 + i * 0.118;
        aufDeck('wurst', x, t, 0.02 * i);
        if (i > 1) aufDeck('wurstschnitt', x + 0.15, t - 0.003 * i, 0.02 * i);
    }
    for (let i = 0; i < 3; i++) aufDeck('wurst', 6.43, -0.19 + i * 0.118, 0.03, 0, 0.085);
    for (let i = 0; i < 8; i++) aufDeck('salami', 6.98 + (i % 2) * 0.05, -0.27 + i * 0.072, 0.06 * (i % 3 - 1));
    for (let i = 0; i < 5; i++) aufDeck('salami', 7.0, -0.2 + i * 0.075, 0, 0, 0.045);
    // Schinken, jeder mit Anschnitt
    [[7.58, -0.14, 0.2], [8.0, -0.16, -0.15], [7.62, 0.14, Math.PI - 0.3], [8.02, 0.15, Math.PI + 0.2]].forEach(([x, t, ry]) => {
        aufDeck('schinken', x, t, ry); aufDeck('schinkenschnitt', x + 0.1 * Math.cos(ry), t - 0.1 * Math.sin(ry), ry);
    });
    k.hotspot('hs-syr', quader(4.86, 0.86, th.zv - 0.74, 6.14, 1.28, th.zv - 0.02), [5.6, -3.4]);
    k.hotspot('hs-kolbasa', quader(6.2, 0.86, th.zv - 0.74, 7.28, 1.28, th.zv - 0.02), [6.7, -3.4]);
    k.hotspot('hs-vetchina', quader(7.36, 0.86, th.zv - 0.74, 8.24, 1.28, th.zv - 0.02), [7.7, -3.4]);
    // Sperre: der Unterbau ganz, die Vitrine darüber nur knapp hinter und unter den Flächen der Ware –
    // eine Sperre bis 1,3 m und bis zur Vorderkante lag vor ihnen und schluckte jeden Tipp auf Käse, Wurst und Schinken
    // Theke und Arbeitswand (Lagen: werkzeuge/markt_blender/t_tresen.py). Die Vitrine darüber nur knapp hinter und unter den Flächen der Ware,
    // sonst läge sie vor ihnen und schluckte jeden Tipp auf Käse, Wurst und Schinken.
    zone('prilavok', [3.88, 0, -6.5, 9.73, 0.86, -5.445], [3.88, 0.86, -6.5, 9.73, 1.27, -5.53], [3.87, 0, -8, 9.73, 0.9, -7.46], [6.0, 0, -7.32, 7.2, 0.1, -6.52]);
    zone('olivki', [4.06, 0.86, -6.12, 4.76, 1.28, -5.52]);
    zone('nozh', [8.42, 0.86, -5.94, 8.94, 1.28, -5.52], [7.44, 0.9, -7.88, 7.66, 1.22, -7.68]);
    zone('tarelki', [9.1, 0.86, -5.95, 9.45, 1.28, -5.52]);
    zone('banka', [4.0, 1.27, -8, 5.55, 1.65, -7.8], [9.2, 1.27, -8, 9.88, 1.62, -7.8]);
    zone('doska', [4.17, 0.9, -7.98, 4.53, 1.27, -7.82], [5.74, 0.9, -7.98, 6.27, 1.45, -7.82]);
    zone('bumaga', [7.87, 0.9, -7.85, 8.43, 1.08, -7.68]);
    zone('slayser', [8.66, 0.9, -7.91, 9.15, 1.33, -7.5]);
    zone('kolbaski', [3.98, 1.74, -7.99, 9.62, 2.18, -7.7]);
    zone('plitka', [3.57, 0, -8, 10.03, 2.54, -7.94]);
    M.waage(8.72, 1.32, th.zh + 0.28);
    k.hotspot('hs-vesy', quader(8.52, 1.3, th.zh + 0.08, 9.08, 1.84, th.zh + 0.46), [8.5, -3.4]);
    // hinter der Theke: Würste an der Stange
    for (let i = 0; i < 16; i++) W.lege('salami', { x: 4.4 + i * 0.3 + (i % 2) * 0.05, y: 1.95, z: Z1 + 0.2, rz: Math.PI / 2, ry: i });
    const verk = M.mensch({ x: 6.6, z: th.zh - 0.42, podest: 0.1, frau: true, oben: 0xffffff, kragen: 0xb8392b, schuerze: 0xfafafa, haar: 0x8a4a2a, brauen: '#6a3a1e', muetze: 0xffffff, arme: 'vor', hose: 0x3a3a42 });
    k.hotspot('hs-prodavshchitsa', quader(6.28, 1.3, th.zh - 0.62, 6.92, 1.98, th.zh - 0.2), [6.6, -3.4]);

    // ------------------------------------------------------------------ Kasse
    const ka = M.kasse(6.7, 7.5, 1.6, 5.4, true);
    M.kasse(8.9, 9.7, 1.6, 5.4, false);
    const kassierer = M.mensch({ x: 8.02, z: 3.75, ry: -Math.PI / 2, sitzt: true, oben: 0x3f8f5f, aermel: 0xf4f4f0, haar: 0x221a16, brauen: '#221a16', hautFarbe: '#e2b48e', haut: 0xe2b48e, arme: 'vor', schild: true });
    k.hindernis(6.7, 1.6, 9.7, 5.4);
    ka.kram.forEach((fa, i) => fuelle(fa, i === 1 ? ['batonchik', 'zhvachka'] : ['zhvachka', 'batonchik'], { reihen: 2 }));
    k.hotspot('hs-kassa', quader(6.66, 0, 1.56, 7.54, 0.93, 5.44), [5.9, 3.6]);
    k.hotspot('hs-kassa', quader(8.86, 0, 1.56, 9.74, 0.93, 5.44));                                     // die geschlossene Kasse daneben
    zone('ekran', [7.3, 0.9, ka.zs + 0.26, 7.52, 1.62, ka.zs + 0.74], [9.5, 0.9, ka.zs + 0.26, 9.72, 1.62, ka.zs + 0.74]);
    zone('lenta', [6.76, 0.88, 1.72, 7.44, 0.95, 3.5], [8.96, 0.88, 1.72, 9.64, 0.95, 3.5]);
    zone('terminal', [6.68, 0.93, ka.zs + 0.3, 6.92, 1.24, ka.zs + 0.56], [8.88, 0.93, ka.zs + 0.3, 9.12, 1.24, ka.zs + 0.56]);
    zone('peregorodka', [8.57, 0, 2.38, 8.67, 1.2, 5.02]);
    zone('stul', [7.75, 0, 3.45, 8.35, 1.05, 4.05]);
    k.hotspot('hs-kassir', quader(7.72, 0.5, 3.45, 8.32, 1.48, 4.05), [5.9, 3.8]);
    k.hotspot('hs-paket', M.tueten(7.1, 5.62), [5.9, 5.2]);
    k.hindernis(6.85, 5.4, 7.35, 5.9);
    // Wagen: eine Reihe am Eingang, einer vor der Kasse; Körbe am Eingang und an der Kasse
    for (let i = 0; i < 6; i++) M.wagen(1.2 + i * 0.34, 7.3, Math.PI / 2);
    k.hindernis(0.7, 6.95, 3.5, 7.75);
    k.hotspot('hs-telezhka', quader(4.9, 0, 5.1, 5.5, 1.14, 6.1), [3.6, 4.6]);
    k.hotspot('hs-telezhka', quader(0.72, 0, 6.98, 3.48, 1.14, 7.66));
    const meinWagen = M.wagen(5.2, 5.6, 0.12);
    k.hindernis(4.9, 5.1, 5.5, 6.1);
    k.hotspot('hs-korzina', M.korbstapel(5.45, 2.2), [3.9, 3.0]);
    k.hindernis(5.25, 1.9, 5.65, 2.5);
    k.hotspot('hs-korzina', M.korbstapel(-0.3, 7.45, 8));
    k.hindernis(-0.5, 7.15, -0.1, 7.75);

    // Kunden
    const oma = M.mensch({ x: -8.9, z: -3.9, ry: -Math.PI / 2, frau: true, tuch: 0x9a2f3a, oben: 0x5a6a8a, hose: 0x3a3a42, hautFarbe: '#e6b99a', brauen: '#8a7a6a', arme: 'vor' });
    M.korb(-9.18, 0.86, -3.9, 0, k.szene, true);
    k.hindernis(-9.2, -4.2, -8.6, -3.6);
    zone('pokupatelnitsa', [-9.12, 0, -4.18, -8.62, 1.72, -3.62]);
    const mann = M.mensch({ x: 0.5, z: -6.55, ry: Math.PI, oben: 0x2f4a6a, hose: 0x2a2a30, haar: 0x3a2a1e, hautFarbe: '#dcae8a', haut: 0xdcae8a, brauen: '#3a2a1e', arme: 'unten' });
    k.hindernis(0.2, -6.85, 0.8, -6.25);
    zone('pokupatel', [0.28, 0, -6.76, 0.72, 1.5, -6.34], [0.36, 1.5, -6.7, 0.64, 1.8, -6.4]);

    // Mitarbeiter, die man fragen kann, wo etwas steht (grüne Weste, Namensschild). Texte: inhalt.auskunft.
    // Sie stehen so, dass sie weder einen Weg noch den Blick vom Tipp-Standplatz auf ein Wort verstellen.
    const helfer = [
        { x: -2.9, z: 4.8, ry: 0.43, frau: true, haar: 0x2a1c14, brauen: '#2a1c14', hautFarbe: '#e8bfa0', stimme: 'weiblich' },      // am Eingang
        { x: -6.4, z: -3.0, ry: Math.PI / 2, haar: 0x6a4a2a, brauen: '#5a3e22', hautFarbe: '#e2b48e', haut: 0xe2b48e, stimme: 'maennlich' },   // bei Obst und Gemüse
        { x: 2.6, z: -6.3, ry: 0, frau: true, haar: 0xb8863a, brauen: '#8a6428', hautFarbe: '#ecc4a6', stimme: 'weiblich' },          // zwischen Kühlregal und Theke
    ].map(o => {
        const p = M.mensch({ oben: 0x3f8f5f, aermel: 0xf4f4f0, hose: 0x2a2a30, arme: 'unten', schild: true, ...o });
        k.hindernis(o.x - 0.3, o.z - 0.3, o.x + 0.3, o.z + 0.3);
        return Object.assign(p, { stimme: o.stimme });
    });

    const anzahl = W.einraeumen();

    // Jede Packung und Frucht einzeln antippbar: Wort je Sorte, Lage als Matrix
    const STUFENWORT = { sok: 'sok', chay: 'chay', voda: 'voda', yaytsa: 'yaytsa', moloko: 'moloko', apfel: 'yabloki', banane: 'banany', zitrone: 'limony', tomate: 'pomidory', gurke: 'ogurtsy', laib: 'khleb', baton: 'khleb', kaese: 'syr', wurst: 'kolbasa', salami: 'kolbasa', schinken: 'vetchina' };
    function jedesStueck(tu) {
        const ids = new Set((k.inhalt.umgebung || []).map(u => u.id)), lage = new THREE.Matrix4(), q = new THREE.Quaternion(), eins = new THREE.Vector3(1, 1, 1);
        Object.entries(W.alle()).forEach(([sorte, liste]) => {
            const nm = name(sorte), hs = Object.keys(STUFENWORT).find(x => sorte.startsWith(x) && !(x === 'baton' && sorte === 'batonchik'));
            const wort = ids.has(nm) ? nm : hs && 'hs-' + STUFENWORT[hs];
            if (!wort) return;
            const m = W.masse(sorte);
            liste.forEach(p => {
                if (p.grund) return;
                if (p.m) lage.copy(p.m); else lage.compose(new THREE.Vector3(p.x, p.y, p.z), q.setFromEuler(new THREE.Euler(p.rx || 0, p.ry || 0, p.rz || 0, 'YXZ')), eins);
                tu(sorte, wort === 'hs-kolbasa' && lage.elements[13] > 1.5 ? 'kolbaski' : wort, m, lage);       // was an der Stange hängt, heißt колба́ски
            });
        });
    }
    jedesStueck((sorte, wort, m, lage) => k.ding(wort, new THREE.Box3(new THREE.Vector3(-m.w / 2, m.unten, -m.d / 2), new THREE.Vector3(m.w / 2, m.unten + m.h, m.d / 2)), lage));

    // ------------------------------------------------------------------ Wege (Punkte, über die man um die Regale geht)
    [[-8.0, 5.4], [-5.2, 5.6], [-2.2, 5.6], [0.4, 5.6], [3.0, 5.2], [4.3, 4.6], [-5.2, 3.8], [-2.2, 3.8], [0.36, 3.7], [2.7, 3.9], [4.3, 3.0],
        [-5.2, -1], [-5.2, -5.4], [-2.2, -1], [-2.2, -5.4], [0.36, 1.9], [1.2, 1.6], [1.2, -1.5], [1.2, -4.7], [2.9, 1.9], [4.6, 1.2], [4.6, -2], [4.6, -4.6], [3.0, -4.65],
        [6.6, -4.2], [9.3, -4.2], [6.15, 0.8], [6.15, 3.8], [6.15, 6.4], [8.0, 6.6], [10.35, 0.8], [10.35, 3.5], [10.35, 6.2],
        [-7.2, 1.0], [-8.6, 3.5], [-8.6, -1.5], [-7.4, -5.6], [-9.4, -6.4]].forEach(([x, z]) => k.wegpunkt(x, z));

    // ------------------------------------------------------------------ Bewegtes: Korb in der Hand, Ware auf dem Kassenband
    const SORTE = { yabloki: 'apfel', banany: 'banane', limony: 'zitrone', pomidory: 'tomate', ogurtsy: 'gurke', chay: 'chay', sok: 'sok', voda: 'voda',
        khleb: 'laib', yaytsa: 'yaytsa', moloko: 'moloko', syr: 'kaeseblock', kolbasa: 'wurst', vetchina: 'schinken' };
    const stueck = (sorte, eltern, ebene) => {
        const n = W.einzeln(sorte); n.userData.einzeln = true; n.castShadow = false;
        if (ebene) n.layers.set(ebene);
        eltern.add(n);
        return n;
    };
    // Korb: hängt vor der Kamera, unten rechts – wie am Arm getragen
    const hand = M.korb(0.37, -0.43, -0.8, 0.5, k.kamera, true);
    hand.rotation.x = 0.16; hand.scale.setScalar(0.74); hand.visible = false;
    hand.traverse(n => { n.layers.set(1); n.castShadow = false; });
    const imKorb = new THREE.Group(); hand.add(imKorb);
    function korb(inhaltKorb) {
        imKorb.clear();
        let platz = 0;
        Object.entries(inhaltKorb || {}).forEach(([ware, n]) => {
            const sorte = SORTE[ware];
            if (!sorte || !n) return;
            const m = W.masse(sorte), klein = m.h < 0.11 && m.w < 0.12;
            for (let i = 0; i < Math.min(n, klein ? 4 : 2); i++) {
                const s = stueck(sorte, imKorb, 1), p = klein ? platz + (i > 1 ? 1 : 0) : platz + i;
                s.position.set((p % 2 ? 0.07 : -0.07) + (klein ? (i % 2) * 0.05 - 0.025 : 0), 0.014 - m.unten + (klein && i > 1 ? 0.0 : 0), -0.15 + Math.floor(p / 2) * 0.1 + (klein ? 0.02 * i : 0));
                s.rotation.y = (W.zufall() - 0.5) * 0.8;
                if (m.h > 0.24) { s.rotation.set(-Math.PI / 2, 0, (W.zufall() - 0.5) * 0.3); s.position.y = 0.014 + m.d / 2 + i * m.d; s.position.z += m.h / 2 - 0.05; }       // Hohes liegt flach, Etikett nach oben
            }
            platz += klein ? 1 : Math.min(n, 2);
        });
    }
    // Kasse: jede Ware fährt auf dem Band zum Scanner, das Licht blitzt, dann rutscht sie in die Packmulde
    const band = new THREE.Group(); band.userData.einzeln = true; k.szene.add(band);
    const laserFarbe = ka.laser.material.color.clone();
    function scannen({ nr = 0, text = '', liste = [] }) {
        const p = liste.find(x => x.text === text);
        const sorte = p ? SORTE[p.ware] : /сыр/.test(text) ? 'kaeseblock' : /колбас/.test(text) ? 'wurst' : /ветчин/.test(text) ? 'schinken' : 'paeckchen';
        if (!sorte) return;
        const m = W.masse(sorte), s = stueck(sorte, band), xm = (ka.x1 + ka.x2) / 2;
        const z0 = ka.z1 + 0.35, zs = ka.zs, z1 = ka.zs + 0.45 + (nr % 3) * 0.22, x1 = xm - 0.2 + (Math.floor(nr / 3) % 3) * 0.2, y = ka.y - m.unten;
        s.rotation.y = -Math.PI / 2 + (W.zufall() - 0.5) * 0.5;
        s.position.set(xm, y, z0);
        let t = 0;
        k.bewege((dt) => {
            t += dt;
            const a = Math.min(1, t / 0.42), b = Math.max(0, Math.min(1, (t - 0.5) / 0.4));
            s.position.z = b > 0 ? zs + (z1 - zs) * (1 - (1 - b) * (1 - b)) : z0 + (zs - z0) * a;
            s.position.x = xm + (x1 - xm) * b;
            ka.bandBild.offset.y -= a < 1 ? dt * 3 : 0;
            const blitz = t > 0.4 && t < 0.56;
            ka.laser.material.color.copy(laserFarbe).multiplyScalar(blitz ? 4 : 1);
            ka.laser.scale.x = blitz ? 1.8 : 1;
            return t < 0.95;
        });
    }

    // ------------------------------------------------------------------ Was der Raum dem Grundgerüst meldet
    const leute = [verk, kassierer, oma, mann, ...helfer];
    // ------------------------------------------------------------------ Durchsagen aus den Lautsprechern (wie im Bahnhof)
    // Beim Entdecken: die erste nach 12 s, dann alle 40–65 s, nur wenn gerade niemand spricht. Texte: inhalt.durchsagen.
    const D = window.Gorod && window.Gorod.durchsage, ansagen = (k.inhalt && k.inhalt.durchsagen && k.inhalt.durchsagen.ansagen) || [];
    const lautband = D && ansagen.length ? D.band(k.huelle) : null;
    let stufeJetzt = '', spricht = false, reihum = [], naechste = performance.now() + 12000;
    const entdeckt = () => stufeJetzt === 'entdecken' || stufeJetzt === '';
    if (lautband) lautband.beiZu = () => { naechste = performance.now() + 60000; };
    async function ansage() {
        if (!reihum.length) reihum = window.Gorod.mischen(ansagen);
        spricht = true;
        const ok = await D.spiele(reihum.shift(), lautband);
        spricht = false;
        naechste = performance.now() + 40000 + Math.random() * 25000;
        if (ok && lautband.offen && entdeckt()) lautband.spaeterWeg(9000);
    }
    const uhrDurchsage = lautband && setInterval(() => {
        if (spricht || document.hidden || !entdeckt() || performance.now() < naechste || Stimmen.ruhe() < 4000 || !Stimmen.darfTon()) return;
        ansage();
    }, 1000);
    function durchsageWeg() {
        if (!lautband || !(lautband.offen || spricht)) return;
        if (spricht) { D.abbrechen(); Stimmen.stop(); }
        lautband.weg();
    }

    return {
        anzahl,
        start: { x: -1.9, z: 7.0, dreh: -0.1, neig: -0.04 },
        umgebungVon: [1.4, 1.9, 4.6], umgebungStaerke: 1.6,
        boden: 'pol',
        orte: [
            { ru: 'О́вощи и фру́кты', de: 'Obst und Gemüse', x: -7.3, z: 0.75, dreh: Math.PI / 2, neig: -0.2 },
            { ru: 'Проду́кты', de: 'Lebensmittel', x: -1.9, z: 7.0, dreh: -0.1, neig: -0.04 },
            { ru: 'Молоко́', de: 'Milch', x: -3.1, z: -4.95, dreh: 0.1, neig: -0.08 },
            { ru: 'Сыры́ и колба́сы', de: 'Käse und Wurst', x: 6.6, z: -3.2, dreh: 0, neig: -0.12 },
            { ru: 'Ка́сса', de: 'Kasse', x: 2.7, z: 3.9, dreh: -Math.PI / 2, neig: -0.1 },
        ],
        stufen: {
            theke: { x: 6.6, z: -3.95, dreh: 0, neig: -0.05 },
            kasse: { x: 5.95, z: 3.75, dreh: -Math.PI / 2, neig: -0.12 },
        },
        figuren: { prodavshchitsa: verk.kopfPunkt, kassir: kassierer.kopfPunkt },
        auskunft: helfer,
        // Für werkzeuge/raum_pruefen.js: jede Packung und Frucht mit dem Wort, das beim Antippen kommen muss (Mitte und Oberkante)
        pruefPunkte() {
            const punkte = [], v = new THREE.Vector3();
            jedesStueck((sorte, soll, m, lage) => [0.5, 0.97].forEach(h => {
                v.set(0, m.unten + m.h * h, 0).applyMatrix4(lage);
                punkte.push({ x: v.x, y: v.y, z: v.z, r: Math.max(m.w, m.d) * 0.55 + 0.01, soll, was: sorte });
            }));
            return punkte;
        },
        jedesBild(dt, _zeit, s) {
            M.schaut(leute, dt, s);
        },
        korb,
        aktion(name, daten) { if (name === 'scannen') scannen(daten || {}); },
        ende() { clearInterval(uhrDurchsage); durchsageWeg(); if (lautband) lautband.ende(); },
        stufe(name) {
            if (name === 'entdecken' && stufeJetzt !== name) naechste = Math.max(naechste, performance.now() + 12000);
            stufeJetzt = name;
            if (name !== 'entdecken') durchsageWeg();
            hand.visible = name === 'einkaufen'; if (name !== 'einkaufen') imKorb.clear(); band.clear();
        },
        fertig() { const kasten = [[X1, 0, Z1], [X2, H, Z2]]; modelle.spiegelungen({ markt_halle: [0.9, 1.6, 1.0], markt_regale: [-2.2, 1.6, -1.0], markt_tresen: [5.4, 1.5, 0.2] }, { weit: 30, kasten: { markt_halle: kasten, markt_regale: kasten, markt_tresen: kasten } }); },
        teile: { ka, meinWagen, W, M },
    };
}
