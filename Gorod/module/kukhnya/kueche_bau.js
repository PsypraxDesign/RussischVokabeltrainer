// Küche in 3D (Modul kukhnya) – baut die helle russische Landhausküche mit Kochinsel, Kühlschrank, Samowar und der Hausfrau Vera.
//   baueKueche(k, { imHaus, modell })  →  { figuren, aktion(name, daten), stufe(name), jedesBild(dt, zeit, s), ende(), platz(fuer), stufen, orte }
// imHaus: das Wohnhaus baut Wände, Boden, Decke, Fenster, Türen, Licht selbst; hier entstehen dann nur Möbel, Fliesen, Vera usw.
// modell: Hülle und Möbel kommen als Blender-Modell mit gebackenem Licht (werkzeuge/kueche_blender, geladen in raum3d.js);
//         hier entstehen dann nur Bewegliches, Vorräte, Geräte, Vera, Kater, Uhr und alle Klickflächen.
// Teile: kueche_masse (Maße), kueche_sammler (Vertexfarben-Netz), kueche_stoffe (Texturen), kueche_speisen (Hülle zu speisen3d),
//        kueche_geraete (Modelle), kueche_moebel (Hülle + Einbauten), kueche_vorrat (Wörter + Plätze), kueche_effekte, kueche_koechin (Vera),
//        kueche_tier (Kater, Uhr, Wecker, Gäste).

import { X1, X2, Z1, Z2, H, INSEL, HERD, TISCH, PLATZ, F } from './kueche_masse.js';
import { sammler } from './kueche_sammler.js';
import { stoffe } from './kueche_stoffe.js';
import { speisenHuelle } from './kueche_speisen.js';
import { MODELL, werkzeuge } from './kueche_geraete.js';
import { moebel } from './kueche_moebel.js';
import { vorrat } from './kueche_vorrat.js';
import { effekte } from './kueche_effekte.js';
import { koechin } from './kueche_koechin.js';
import { tiere } from './kueche_tier.js';

export function baueKueche(k, { imHaus = false, modell = false } = {}) {
    const { THREE } = k, q = k.quader;
    const sp = speisenHuelle(k);
    const { M } = stoffe(k);
    const S = sammler(k, { rau: 0.78 }), G = sammler(k, { rau: 0.3, metall: 0.55 });
    const B = {
        k, THREE, S, G, M, F, imHaus, modell, sp,
        zone: (id, box, opt) => k.zone(id, box, opt),
        hs: (id, box, von, auch) => k.hotspot('hs-' + id, box, von, auch),
        mini: (g) => sammler(k, { eltern: g }),
        licht(x, y, z, w, h, d, form) {                                      // leuchtende Fläche (Lampe, Kühlschrankleuchte)
            const g = form === 'kugel' ? new THREE.SphereGeometry(w / 2, 10, 8) : new THREE.BoxGeometry(w, h, d);
            const n = k.netz(g, M.licht, x, y, z); n.castShadow = false; n.receiveShadow = false; return n;
        },
        ofen: {},
    };
    // Lichter und Grenzen nur, wenn die Küche allein steht
    if (!imHaus) {
        k.grenzen(X1, Z1, X2, Z2);
        k.szene.background = new THREE.Color(0xdcd2c0);
        const sonne = new THREE.DirectionalLight(0xfff0d6, 1.5);
        sonne.position.set(11, 7.5, -2.0); sonne.target.position.set(4.3, 0.2, -2.6);
        sonne.castShadow = true; sonne.shadow.mapSize.set(2048, 2048); sonne.shadow.bias = -0.0006; sonne.shadow.normalBias = 0.03; sonne.shadow.radius = 3;
        Object.assign(sonne.shadow.camera, { left: -5, right: 5, top: 4, bottom: -4, near: 3, far: 18 });
        k.szene.add(sonne, sonne.target);
    }
    // ---------------------------------------------------------- Aufbau
    const aus = moebel(B);                                                   // Hülle, Einbauten, Esstisch
    // Ofen-Teile für Veras Backen
    const glut = new THREE.Mesh(new THREE.PlaneGeometry(0.44, 0.44), new THREE.MeshBasicMaterial({ color: new THREE.Color(3.4, 1.2, 0.25) }));
    glut.position.set(6.2, 1.25, Z1 + 0.55); glut.visible = false; glut.userData.einzeln = true; k.szene.add(glut);
    const lampe = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.03, 0.01), new THREE.MeshBasicMaterial({ color: new THREE.Color(4, 0.6, 0.4) }));
    lampe.position.set(6.45, 1.64, Z1 + 0.62); lampe.visible = false; lampe.userData.einzeln = true; k.szene.add(lampe);
    B.ofen = { tuer: aus.ofenTuer, glut, lampe };
    const voll = vorrat(B);
    const nozhMesh = new THREE.Group(); nozhMesh.userData.einzeln = true; k.szene.add(nozhMesh);
    { const Q = sammler(k, { eltern: nozhMesh }); MODELL.nozh(Q.ort(0, 0, 0), THREE); Q.fertig('nozh'); nozhMesh.position.set(PLATZ.doska.x + 0.07, 0.946, PLATZ.doska.z + 0.05); }
    B.messerBrett = nozhMesh;
    const E = effekte(B);
    const W = werkzeuge(k, (o) => sammler(k, { rau: 0.6, ...o }));
    const vera = koechin(B, W, E, voll.lage);
    const T = tiere(B, M);
    // Stufe „produkty“ / Tisch: Ziele
    // ------------------------------------------------------------------ gedeckter Tisch (Stufe stol)
    const t = TISCH, th = t.h + 0.006;
    const ZIELE = {
        tarelka: [5.12, th + 0.02, -0.27, 0.13], sleva: [5.12, th, -0.5, 0.1], sprava: [5.12, th, -0.04, 0.1], blyudtse: [5.34, th + 0.01, -0.5, 0.085], za: [5.33, th, -0.2, 0.09],
        seredina: [5.58, th, -0.27, 0.13], ryadom: [5.36, th, 0.02, 0.09], stul: [4.58, 0.5, -0.27, 0.22],
    };
    Object.entries(ZIELE).forEach(([id, [x, y, z, r]]) => {
        const hoch = id === 'stul' ? 0.45 : 0.09;       // Stuhl: Sitz und Lehne
        k.ziel('ziel-t-' + id, q(x - r, y, z - r, x + r, y + hoch, z + r), [4.0, -0.3]);
    });
    // Grundgedeck: in „Tisch decken“ stehen nur Teller und Untertasse schon da – alles andere legt man selbst hin, und es bleibt liegen
    // (die Abläufe in werkzeuge/kukhnya/stol.py sind darauf abgestimmt: kein zweites Glas, nichts doppelt). Bei „Gäste zum Essen“ ist für jeden Gast gedeckt
    let tischListe = [], tischNetz = null, grund = null, gedeckt = [];
    const GEDECK = { ded: [5.98, -0.27, -1, 0], natasha: [5.3, -0.5, 0, 1], sasha: [5.3, -0.04, 0, -1] };       // Mitte des Tellers, Richtung zur Tischmitte
    function serviette(Q, x, y, z, ry) {
        Q.box(0.14, 0.006, 0.14, 0xf4efe4, x, y, z, { ry }); Q.box(0.14, 0.003, 0.07, 0xe3ddcf, x, y + 0.006, z - 0.035, { ry }); Q.box(0.05, 0.004, 0.012, F.rot, x, y + 0.009, z);
    }
    function baueTisch() {
        if (tischNetz) { tischNetz.removeFromParent(); tischNetz.traverse(o => o.geometry && o.geometry.dispose()); tischNetz.material.dispose(); tischNetz = null; }
        if (!tischListe.length && !grund && !gedeckt.length) { k.fordere(2); return; }
        const Q = sammler(k, { rau: 0.6 });
        if (grund) {
            MODELL.teller(Q.ort(ZIELE.tarelka[0], th, ZIELE.tarelka[2], 0), THREE, 0.115);
            // Untertasse / kleiner Teller (блю́дце): zum Tee für Tasse und Löffel, mittags für das Brot
            Q.drehkoerper([[0, 0], [0.05, 0], [0.078, 0.012], [0.073, 0.013], [0.048, 0.004], [0, 0.004]], F.weiss, ZIELE.blyudtse[0], th, ZIELE.blyudtse[2], 18);
            Q.drehkoerper([[0.0785, 0.008], [0.0785, 0.013]], F.kobalt, ZIELE.blyudtse[0], th, ZIELE.blyudtse[2], 18);
        }
        gedeckt.forEach(id => {
            const [x, z, rx, rz] = GEDECK[id] || []; if (x === undefined) return;
            MODELL.teller(Q.ort(x, th, z, 0), THREE, 0.1);
            MODELL.loeffel(Q.ort(x + rz * 0.14, th + 0.004, z - rx * 0.14, rx ? Math.PI / 2 : 0));
            MODELL.stakan(Q.ort(x + rx * 0.13 - rz * 0.12, th, z + rz * 0.08 + rx * 0.12, 0), THREE);
        });
        // Mehreres am selben Platz liegt nebeneinander: rechts vom Teller erst das Messer, dann der Löffel; in der Mitte reihum
        const NEBEN = { sprava: [[0, -0.06], [0, -0.005], [0, 0.05]], seredina: [[0, 0], [0.2, 0.03], [0.0, 0.24], [0.2, -0.17]] };
        const schon = {};
        tischListe.forEach(({ ziel, ding }) => {
            const z = ZIELE[ziel]; if (!z) return;
            const nr = schon[ziel] = (schon[ziel] || 0) + 1, [vx, vz] = (NEBEN[ziel] || [])[nr - 1] || [0, 0];
            const x = z[0] + vx, y = ziel === 'stul' ? 0.485 : ziel === 'tarelka' ? th + 0.01 : th, zz = z[2] + vz;
            switch (ding) {
                case 'tarelka': MODELL.teller(Q.ort(x, y, zz, 0), THREE, 0.115); break;
                case 'vilka': MODELL.gabel(Q.ort(x, y + 0.004, zz, Math.PI / 2)); break;
                case 'lozhka': if (ziel === 'blyudtse') MODELL.loeffel(Q.ort(x + 0.015, th + 0.013, zz + 0.06, Math.PI / 2, 0.55));      // der kleine Löffel, am Rand neben der Tasse
                    else MODELL.loeffel(Q.ort(x, y + 0.004, zz, Math.PI / 2)); break;
                case 'nozh': MODELL.messer(Q.ort(x, y + 0.004, zz, Math.PI / 2)); break;
                case 'stakan': MODELL.stakan(Q.ort(x, y, zz, 0), THREE); break;
                case 'chashka': MODELL.chashka(Q.ort(x, y, zz, 0), THREE); break;
                case 'salfetka': serviette(Q, x, y, zz, 0.3); break;
                case 'miska': MODELL.miska(Q.ort(x, y, zz, 0, 0.6), THREE); break;
                case 'chainik': MODELL.chainik(Q.ort(x, y, zz, 0), THREE); break;
                case 'samovar': MODELL.samovar(Q.ort(x, y, zz, -Math.PI / 2, 0.75), THREE); break;       // Hahn zum Gedeck
                case 'khleb': if (ziel === 'blyudtse') { try { Q.gruppe(sp.ding(ding), x, th + 0.006, zz, 0.4, 0.42); } catch (e) { Q.box(0.09, 0.04, 0.06, 0x9a6a3a, x, th + 0.006, zz); } break; }
                    try { Q.gruppe(sp.ding(ding), x, y, zz, 0, 1); } catch (e) { /* ohne Modell */ } break;
                case 'butylka': Q.zyl(0.036, 0.17, 0x4f7f4a, x, y, zz, 14); Q.zyl(0.036, 0.05, 0x4f7f4a, x, y + 0.17, zz, 14, 0.013); Q.zyl(0.013, 0.05, 0x4f7f4a, x, y + 0.22, zz, 10); Q.zyl(0.016, 0.02, F.rot, x, y + 0.265, zz, 10); Q.zyl(0.0368, 0.07, F.creme, x, y + 0.06, zz, 14); break;
                case 'polotentse': case 'fartuk': {
                    if (ziel !== 'stul') { Q.box(0.26, 0.035, 0.2, ding === 'fartuk' ? F.kobalt : F.weiss, x, y, zz, { ry: 0.2 }); break; }
                    // hängt über der Lehne des Stuhls an der Westseite (Lehnenholm bei x 4.435, Oberkante 0.91)
                    const lx = TISCH.x - 0.88 - 0.185, fb = ding === 'fartuk' ? F.kobalt : F.weiss, br = ding === 'fartuk' ? 0.3 : 0.22;
                    Q.box(0.012, 0.34, br, fb, lx + 0.024, 0.585, zz); Q.box(0.012, 0.22, br, fb, lx - 0.024, 0.705, zz); Q.box(0.06, 0.012, br, fb, lx, 0.915, zz);
                    if (ding === 'fartuk') { Q.box(0.006, 0.1, 0.12, F.weiss, lx + 0.032, 0.64, zz); Q.box(0.006, 0.02, br, F.rot, lx + 0.032, 0.86, zz); }
                    else [0.61, 0.65].forEach(h => Q.box(0.006, 0.018, br, F.rot, lx + 0.032, h, zz));
                    break;
                }
                default: { try { Q.gruppe(sp.ding(ding), x, y, zz, 0, 1); } catch (e) { Q.zyl(0.04, 0.08, F.blau, x, y, zz, 10); } }
            }
        });
        tischNetz = Q.fertig('tisch'); tischNetz.castShadow = false; k.fordere(2);
    }
    // ------------------------------------------------------------------ Dinge in der Küche wieder auf Anfang
    function alles0() { vera.kochen(null); vera.gericht(null); tischListe = []; baueTisch(); T.gaeste([]); servier(null); zeigDing(null); }
    // servierter Teller (Aktion servieren)
    let servG = null;
    function servier(id) {
        if (servG) { servG.removeFromParent(); servG = null; }
        E.dampfQuelle('servA', 0, 0, 0, 0);
        if (!id) { k.fordere(2); return; }
        servG = new THREE.Group(); servG.userData.einzeln = true; k.szene.add(servG);
        const Q = sammler(k, { eltern: servG }); MODELL.teller(Q.ort(0, 0, 0, 0, 1.2), THREE); Q.fertig('s');
        const d = sp.gericht(id); d.traverse(o => { if (o.isMesh) { o.castShadow = false; o.userData.einzeln = true; } }); d.position.y = 0.013; d.scale.setScalar(1.05); servG.add(d);
        servG.position.set(HERD.x, 0.92, -2.33);
        E.dampfQuelle('servA', HERD.x, 1.0, -2.33, 4, 0.14); vera.servierenAn(id); k.fordere(2);
    }
    // schwebendes Ding (Aktion zeig)
    let zeigG = null;
    function zeigDing(id) {
        if (zeigG) { zeigG.removeFromParent(); zeigG = null; }
        if (!id) { vera.zeig(null); k.fordere(2); return; }
        vera.zeig(id); k.fordere(2);
    }

    // ------------------------------------------------------------------ Klickflächen: Drumherum (Namen)
    const zone = B.zone;
    const h = (id, ...a) => zone(id, q(...a));
    // Hülle
    h('stena', X1 - 0.06, 0, Z1 - 0.1, 3.2, 2.7, Z1 + 0.04); h('stena', 5.0, 0, Z1 - 0.1, X2 + 0.1, 2.7, Z1 + 0.04); h('stena', 3.2, 0, Z1 - 0.1, 5.0, 1.0, Z1 + 0.04); h('stena', 3.2, 2.2, Z1 - 0.1, 5.0, 2.7, Z1 + 0.04);
    h('stena', X2 - 0.04, 0, Z1, X2 + 0.1, 2.7, -3.4); h('stena', X2 - 0.04, 0, -1.6, X2 + 0.1, 2.7, Z2); h('stena', X2 - 0.04, 0, -3.4, X2 + 0.1, 1.0, -1.6); h('stena', X2 - 0.04, 2.2, -3.4, X2 + 0.1, 2.7, -1.6);
    h('stena', X1 - 0.1, 0, Z1, X1 + 0.04, 2.7, Z2); h('stena', X1, 0, Z2 - 0.04, X2, 2.7, Z2 + 0.1);
    h('potolok', X1, 2.64, Z1, X2, 2.72, Z2);
    zone('okno', q(3.2, 1.0, Z1 - 0.1, 5.0, 2.2, Z1 + 0.06), { durch: 0 }); zone('okno', q(X2 - 0.06, 1.0, -3.4, X2 + 0.1, 2.2, -1.6), { durch: 0 });
    h('dver', X1 - 0.02, 0, -0.3, X1 + 0.1, 2.1, 0.7); h('dver', 2.1, 0, Z2 - 0.1, 3.1, 2.1, Z2 + 0.02);
    h('podokonnik', 3.1, 0.96, Z1, 5.1, 1.03, Z1 + 0.2); h('podokonnik', X2 - 0.2, 0.96, -3.5, X2, 1.03, -1.5);
    h('zanaveska', 3.2, 1.6, Z1 + 0.04, 5.0, 2.3, Z1 + 0.12); h('zanaveska', X2 - 0.14, 0.95, -3.62, X2 - 0.04, 2.38, -3.28); h('zanaveska', X2 - 0.14, 0.95, -1.72, X2 - 0.04, 2.38, -1.38);
    // Möbel
    const fronten = [[3.1, 0.1, -4.92, 5.9, 0.62, -4.86], [2.28, 0.1, -4.2, 2.34, 0.86, -2.0], [5.86, 0.1, -4.9, 5.92, 0.86, -3.4], [5.9, 0.1, -4.92, 6.5, 0.95, -4.86],
        [INSEL.x1, 0.1, -2.14, INSEL.x2, 0.6, -2.06], [INSEL.x1 + 0.1, 0.1, -3.14, INSEL.x2 - 0.1, 0.6, -3.08], [INSEL.x1 - 0.04, 0.1, -3.0, INSEL.x1 + 0.04, 0.8, -2.2], [INSEL.x2 - 0.04, 0.1, -3.0, INSEL.x2 + 0.04, 0.8, -2.2],
        [6.04, 0.05, -3.4, 6.12, 0.76, -1.6]];
    fronten.forEach(b => h('shkafchik', ...b));
    h('yashchik', INSEL.x1, 0.6, -2.14, INSEL.x2, 0.88, -2.06); h('yashchik', 5.0, 0.6, -4.92, 5.9, 0.88, -4.86);
    // Arbeitsplatten
    [[3.1, 0.88, Z1, 3.6, 0.93, -4.88], [4.56, 0.88, Z1, 5.9, 0.93, -4.88], [3.6, 0.88, Z1, 4.56, 0.93, -5.34], [3.6, 0.88, -4.98, 4.56, 0.93, -4.88], [X1, 0.88, -4.2, 2.3, 0.93, -2.0], [5.9, 0.88, -4.9, X2, 0.93, -3.4],
        [INSEL.x1 - 0.05, 0.88, -3.15, INSEL.x2 + 0.05, 0.93, -2.05], [6.08, 0.77, -3.4, 6.5, 0.815, -1.6]].forEach(b => h('stoleshnitsa', ...b));
    h('vytyazhka', HERD.x - 0.44, 1.8, HERD.z - 0.44, HERD.x + 0.44, 2.0, HERD.z + 0.44); h('vytyazhka', HERD.x - 0.16, 2.0, HERD.z - 0.16, HERD.x + 0.16, 2.7, HERD.z + 0.16);
    [3.45, 5.15].forEach(x => h('lampa', x - 0.21, 1.7, HERD.z - 0.21, x + 0.21, 2.7, HERD.z + 0.21));
    h('polka', X1, 1.57, -4.15, X1 + 0.36, 1.66, -2.05); h('polka', X1, 1.99, -4.15, X1 + 0.36, 2.08, -2.05); h('polka', X2 - 0.38, 1.49, -4.9, X2, 1.58, -3.4); h('polka', X2 - 0.38, 1.94, -4.9, X2, 2.03, -3.4);
    h('plitka', X1, 0.92, -4.2, X1 + 0.05, 1.56, -2.0); h('plitka', 5.0, 0.92, Z1, 5.9, 1.57, Z1 + 0.05); h('plitka', 3.1, 0.92, Z1, 3.2, 1.5, Z1 + 0.05); h('plitka', X2 - 0.05, 0.92, -4.9, X2, 1.54, -3.4);
    h('rozetka', X1, 1.06, -3.46, X1 + 0.07, 1.18, -3.34); h('rozetka', 4.66, 1.08, Z1, 4.78, 1.2, Z1 + 0.07); h('rozetka', X2 - 0.07, 1.06, -4.54, X2, 1.18, -4.42);
    h('kran', 4.0, 0.92, Z1 + 0.02, 4.16, 1.27, -5.18); h('gubka', 4.64, 0.92, -5.35, 4.78, 0.98, -5.25); h('polotentse', 3.18, 0.36, -4.89, 3.42, 0.86, -4.86);
    h('magnit', X1 + 0.02, 0.85, -4.84, X1 + 0.7, 1.58, -4.77); h('magnit', X1 + 0.02, 0.85, -4.9, X1 + 0.7, 1.58, -4.8);
    h('kovrik', 3.18, 0, -3.97, 5.42, 0.02, -3.2);
    h('musornoe_vedro', 1.84, 0, -1.99, 2.16, 0.42, -1.69);
    // Tisch
    const tt = TISCH;
    h('skatert', tt.x - tt.w / 2 - 0.04, tt.h - 0.16, tt.z - tt.d / 2 - 0.04, tt.x + tt.w / 2 + 0.04, tt.h + 0.01, tt.z + tt.d / 2 + 0.04);
    Object.values(aus.stuehle).forEach(({ x, z }) => h('stul', x - 0.22, 0, z - 0.22, x + 0.22, 0.95, z + 0.22));
    // Vera: beweglich
    B.vera = q(4.0, 0, -3.6, 4.6, 1.8, -3.1); zone('khozyayka', B.vera);
    B.fartuk = q(4.16, 0.45, -3.3, 4.44, 1.36, -3.1); zone('fartuk', B.fartuk);
    // ------------------------------------------------------------------ Wege
    k.hindernis(INSEL.x1 + 0.15, -3.1, INSEL.x2 - 0.1, -2.1);
    k.hindernis(3.1, Z1, 5.9, -4.9); k.hindernis(5.9, Z1, X2, -4.9); k.hindernis(5.9, -4.9, X2, -3.4); k.hindernis(6.1, -3.4, X2, -1.6);
    k.hindernis(X1, -4.2, 2.2, -2.0); k.hindernis(X1, Z1, 2.4, -4.8); k.hindernis(2.4, Z1, 3.1, -5.36);
    k.hindernis(1.72, -4.8, 2.38, -4.3); k.hindernis(1.88, -1.65, 2.32, -1.15); k.hindernis(1.85, -2.0, 2.15, -1.7);
    k.hindernis(tt.x - tt.w / 2 - 0.02, tt.z - tt.d / 2 - 0.02, tt.x + tt.w / 2 + 0.02, tt.z + tt.d / 2 + 0.02);
    Object.values(aus.stuehle).forEach(({ x, z }) => k.hindernis(x - 0.2, z - 0.2, x + 0.2, z + 0.2));
    [[2.73, -1.8], [2.73, -4.1], [2.73, -2.95], [3.0, -4.35], [5.8, -1.7], [3.5, -1.5], [5.3, -1.5], [4.3, -1.5], [2.5, -0.8], [4.4, -0.2], [3.3, 0.35]].forEach(([x, z]) => k.wegpunkt(x, z));

    // ------------------------------------------------------------------ Orte (Knöpfe über dem Bild) und Stufen
    const orte = [
        { ru: 'Ку́хня', de: 'Küche (Überblick)', x: 3.8, z: -0.5, dreh: -0.15, neig: -0.05 },
        { ru: 'Плита́', de: 'Herd und Insel', ...vera.platz('kochen') },
        { ru: 'Холоди́льник', de: 'Kühlschrank', x: 3.15, z: -3.8, dreh: Math.PI / 2 + 0.25, neig: 0.0 },
        { ru: 'Мо́йка', de: 'Spüle', x: 4.1, z: -3.9, dreh: 0, neig: 0.0 },
        { ru: 'Стол', de: 'Esstisch', ...vera.platz('tisch') },
    ];
    const stufen = {
        entdecken: { x: 4.3, z: -0.9, dreh: 0, neig: -0.08 }, hoeren: { x: 4.3, z: -0.9, dreh: 0, neig: -0.08 },
        kochen: vera.platz('kochen'), zeiten: vera.platz('uhr'), produkty: vera.platz('produkty'), stol: vera.platz('tisch'), obed: vera.platz('obed'), vkus: vera.platz('kochen'), zdorovye: vera.platz('kochen'),
    };

    // ------------------------------------------------------------------ Zeitgeber (≈ 28 Bilder/s) für Vera, Kater, Dampf – nur wenn sich etwas bewegt
    const viewer = new THREE.Vector3(4.3, 1.6, -0.9);
    let letzte = performance.now(), idle = 0, zeitT = 0, aktiv = true;
    const timer = setInterval(() => {
        if (!aktiv) return;
        const jetzt = performance.now(), dt = Math.min(0.1, (jetzt - letzte) / 1000); letzte = jetzt; zeitT += dt;
        const arbeit = vera.update(dt, zeitT);
        const effekt = E.update(dt, zeitT);
        const wecker = T.weckerUpdate(dt, zeitT);
        idle += dt;
        if (arbeit || effekt || wecker || idle > 0.12) { idle = 0; T.katerUpdate(zeitT); k.fordere(1); }
    }, 36);
    // sichtbar rendern: ein einziges Bild nach jedem Zeitgeberschlag genügt (fordere(1))

    const figuren = { khozyayka: vera.kopfPunkt, ...T.gaestePunkte, ich: new THREE.Vector3(4.3, 1.9, -0.9) };
    function aktion(name, d) {
        switch (name) {
            case 'gericht': vera.gericht(d && d.id); servier(null); return;
            case 'kochen': return vera.kochen(d);
            case 'servieren': servier(d && d.id); return;
            case 'zeig': if (d && d.id) return vera.zeig(d.id); return vera.zeig(null);
            case 'uhr': T.uhr(d.h, d.m); return;
            case 'wecker': T.wecker(d && d.min, d && d.klingelt); return;
            case 'koechin': vera.laune(d && d.laune); return;
            case 'tisch':
                if (!d) { tischListe = []; baueTisch(); return; }
                {
                    // der Baustein meldet { ziel: 'ziel-t-sleva', ding: 'vilka' | { wort: 'vilka' } }
                    const ziel = String(d.ziel || '').replace(/^ziel-t-/, ''), ding = d.ding && d.ding.wort || d.ding;
                    tischListe = tischListe.filter(x => x.ziel !== ziel); tischListe.push({ ziel, ding }); baueTisch(); return;
                }
            case 'gaeste': T.gaeste(d && d.da); gedeckt = (d && d.da || []).slice(); baueTisch(); return;
            case 'platz': return vera.platz(d && d.fuer);
        }
    }
    S.fertig('kueche-matt'); G.fertig('kueche-glanz');
    return {
        figuren, aktion, orte, stufen, platz: vera.platz,
        stufe(name) { grund = name === 'stol'; gedeckt = []; tischListe = []; baueTisch(); if (name === 'entdecken' || name === 'hoeren') alles0(); },
        jedesBild(dt, zeit, s) { viewer.set(s.x, 1.6, s.z); vera.viewer.copy(viewer); T.gaesteUpdate(dt, s); },
        ende() { aktiv = false; clearInterval(timer); T.ende(); vera.ende(); },
    };
}
