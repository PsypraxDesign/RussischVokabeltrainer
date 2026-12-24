// Damenmode im GUM in 3D – der Raum (ca. 17 × 13 m): Schaufenster zur GUM-Galerie im Süden, darüber ein Glasdach,
// Altrosa/Beere, Messing, heller Stein. Blick von oben: Norden = −z, Eingang im Süden, links (Westen) die Kabinen.
//   Nordwand (von links): Stange mit Kleidern, mit Röcken, mit Hosen · Ostwand: Mäntel und Jacken · Westwand: drei Umkleidekabinen
//   mit Standspiegel, vorn das Regal (Pullover, Schal, Handschuhe) · Mitte links: Rundständer mit Blusen · Mitte: Podium mit der
//   Schaufensterpuppe · Mitte rechts: Schuhpodest und Tisch mit Handtaschen · vorn rechts: die Kasse.
// Regel für die Ware: Ein Wort der Stufen (rotes Kleid, weißer Pullover …) steht nur an seiner Klickfläche; was sonst an Stangen und
// im Regal hängt, hat andere Farben und gehört zum benannten Drumherum (Ständer, Regal).
// Sieben Personen für „Wer ist das?“ (Stufe kto): Anna, Pjotr und Katja stehen immer da, die anderen vier nur in dieser Stufe.
// Sonderfälle: Die Puppe hat zwei Gesichter – beim Entdecken zählt ihr Rumpf als «жёлтое пла́тье» (Drumherum), sonst als манеке́н.

// Seit 24.12.2026 kommen Hülle, Möbel und Ware aus Blender (werkzeuge/mode_blender/, dort LIESMICH.md: verbindliche Lagen), mit gebackenem
// Licht. Hier stehen Klickflächen, Wege, Menschen, Puppe, Spiegel, Vorhang, Bildschirm. Die M.*-Möbel liefern nur noch ihre Maße.

import { mode } from '/static/raum3d_mode.js';
import { ladeModelle, stelleAuf, merke, nurTeile } from '/static/raum3d_modell.js';
import { ware } from './raum3d_ware.js';

const X1 = -8.5, X2 = 8.5, Z1 = -6.5, Z2 = 6.5, H = 4.6;
const IX1 = -8.44, IX2 = 8.44, IZ1 = -6.44, IZ2 = 6.275;        // Innenseiten der Wände
const SKX = 6.8, SKZ = 4.8, RISE = 1.7;                         // Glasdach (Oberlicht) in der Mitte der Decke

let daten = null;
export async function vorab() { daten = daten || await ladeModelle('/module/zhenskaya/modell/', ['damen_raum', 'damen_moebel']); }

export default function (k) {
    const modelle = stelleAuf(k, daten), nurMasse = merke(k);
    const { THREE, quader: Q, netz, stoff } = k;
    const M = mode(k), Wr = ware(k);
    const inhalt = k.inhalt;
    const hsVon = (wortId) => ((inhalt.woerter || []).find(w => w.id === wortId) || {}).hotspot;
    k.grenzen(IX1, IZ1, IX2, IZ2);
    const hind = (x1, z1, x2, z2) => k.hindernis(x1, z1, x2, z2);
    const zone = (id, box, opt) => k.zone(id, box, opt);
    const PI = Math.PI;

    // ------------------------------------------------------------------ Licht: nur die Sonne durch das Glasdach
    const sonne = new THREE.DirectionalLight(0xfff9f0, 1.25);
    sonne.position.set(2.5, 14, 4.5);
    sonne.castShadow = true;
    sonne.shadow.mapSize.set(2048, 2048);
    sonne.shadow.bias = -0.0006; sonne.shadow.normalBias = 0.025; sonne.shadow.radius = 3;
    Object.assign(sonne.shadow.camera, { left: -13, right: 13, top: 11, bottom: -11, near: 2, far: 26 });
    k.szene.add(sonne, sonne.target);

    // ------------------------------------------------------------------ Boden, Wände, Decke, Schaufenster
    const boden = M.boden({ x1: X1, z1: Z1, x2: X2, z2: Z2, stil: 'damen' });
    const wN = M.wand({ x1: X1, z1: Z1, x2: X2, z2: Z1, H, stil: 'damen', oeffnungen: [[14.7, 15.9, 2.3]] });
    const wE = M.wand({ x1: X2, z1: Z1, x2: X2, z2: Z2, H, stil: 'damen' });
    const wW = M.wand({ x1: X1, z1: Z2, x2: X1, z2: Z1, H, stil: 'damen' });
    const front = M.gumFront({ x1: X1, x2: X2, z: Z2, tuer: [-1.5, 1.5], fenster: [[-7.8, -2.6], [2.6, 7.8]], H, band: 'ЖЕНСКАЯ ОДЕЖДА', bandFarbe: '#efe3c8', bandSchrift: '#8a2a4c' });
    [wN, wE, wW].forEach(w => zone('stena', w.quader));
    front.pfeiler.forEach(b => zone('stena', b));
    front.ueberOeffnung.forEach(b => zone('stena', b));
    front.fenster.forEach(f => zone('stena', Q(f.x1, 0, front.innen - 0.0, f.x2, 0.7, front.aussen)));
    zone('vyveska', Q(-3, 3.76, front.innen - 0.05, 3, 4.2, front.innen + 0.07));
    // draußen: die Galerie des GUM, durch Tür und Fenster zu sehen
    zone('galereya', Q(-60, 0, front.aussen + 0.02, 60, 40, 60), { hinterGlas: true });
    // Decke: flacher Ring aus Stuck rund um das Oberlicht; darüber die Glastonne
    const deckenBild = k.bild('dm-decke', 256, 256, (c) => {
        c.fillStyle = '#f1e9dc'; c.fillRect(0, 0, 256, 256);
        c.strokeStyle = '#d9cbb4'; c.lineWidth = 3; c.strokeRect(10, 10, 236, 236);
        c.strokeStyle = '#e6d9c3'; c.lineWidth = 2; c.strokeRect(26, 26, 204, 204);
        c.fillStyle = '#d9cbb4'; c.beginPath(); c.arc(128, 128, 14, 0, 7); c.fill();
        c.fillStyle = '#f1e9dc'; c.beginPath(); c.arc(128, 128, 9, 0, 7); c.fill();
    }, { kacheln: [1, 1] });
    const deckeMat = (rx, rz) => { const t = deckenBild.clone(); t.needsUpdate = true; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, rz); return new THREE.MeshStandardMaterial({ map: t, roughness: 0.9 }); };
    const ring = [[X1, Z1, SKX * -1, Z2], [SKX, Z1, X2, Z2], [-SKX, Z1, SKX, -SKZ], [-SKX, SKZ, SKX, Z2]];
    ring.forEach(([a, b, c, d]) => {
        const g = new THREE.BoxGeometry(c - a, 0.16, d - b);
        const n = netz(g, deckeMat((c - a) / 1.2, (d - b) / 1.2), (a + c) / 2, H - 0.08, (b + d) / 2); n.castShadow = false;
        zone('potolok', Q(a, H - 0.2, b, c, H, d));
    });
    const decke = M.gumDecke({ x1: -SKX, x2: SKX, z1: -SKZ, z2: SKZ, H, rise: RISE, abstand: 2.4 });
    {   // Giebelwände an den Schmalseiten des Oberlichts
        const pts = [];
        for (let i = 0; i <= 30; i++) { const th = PI - i / 30 * PI; pts.push(new THREE.Vector2(SKX * Math.cos(th), H + RISE * Math.sin(th))); }
        [-SKZ, SKZ].forEach(z => {
            const sh = new THREE.Shape(pts);
            const n = netz(new THREE.ShapeGeometry(sh), new THREE.MeshStandardMaterial({ color: 0xf3ece0, roughness: 0.9, side: THREE.DoubleSide }), 0, 0, z); n.castShadow = false;
        });
    }
    zone('steklo_kryshi', Q(-SKX - 0.4, H, -SKZ - 0.05, SKX + 0.4, 60, SKZ + 0.05));
    zone('steklo_kryshi', Q(-60, H, -60, 60, 80, 60), {});      // alles darüber (nur zu sehen, wenn man steil hinaufschaut)

    // ------------------------------------------------------------------ Lampen (hängen im Oberlicht), Säulen
    const archY = (x) => H + RISE * Math.sqrt(Math.max(0, 1 - (x / SKX) ** 2));
    [[-3.6, -2.6], [3.6, -2.6], [-3.6, 3.0], [3.6, 3.0]].forEach(([x, z]) => {
        // Die Lampe soll mit der Unterkante der Kugel bei 3,33 m hängen – unabhängig davon, wie M.lampe y deutet
        const lg = new THREE.Group(); k.fest.add(lg);
        M.lampe({ x, z, typ: 'haenge', y: 3.55, decke: archY(x) - 0.05, eltern: lg });
        lg.updateMatrixWorld(true);
        lg.position.y += 3.33 - new THREE.Box3().setFromObject(lg).min.y;
        zone('lampa', Q(x - 0.24, 3.28, z - 0.24, x + 0.24, 3.85, z + 0.24));
    });
    [[-5.6, 5.85], [5.6, 5.85]].forEach(([x, z]) => {
        const s = M.saeule({ x, z, r: 0.26, h: H - 0.1, stil: 'weiss' });
        hind(x - 0.45, z - 0.45, x + 0.45, z + 0.45);
        zone('kolonna', s.quader);
    });

    // ------------------------------------------------------------------ Kleiderstangen an der Nordwand
    const RZ = IZ1 + 0.3;                                      // Stange: 0,3 m vor der Wand
    const staenge = [
        { x1: -5.7, x2: -1.9, y: 1.86 }, { x1: -1.0, x2: 1.6, y: 1.72 }, { x1: 2.0, x2: 5.6, y: 1.72 },
    ];
    const nZone = (id, x1, x2, y, vonX) => Q(x1, y - 1.25, RZ - 0.34, x2, y + 0.18, RZ + 0.34);
    hind(-5.8, IZ1, 5.7, IZ1 + 0.88);
    const hvon = (x) => [x, -3.8];
    k.hotspot('hs-plate-krasnoe', nZone('', -5.62, -4.68, 1.86), hvon(-5.1));
    k.hotspot('hs-plate-sinee', nZone('', -4.62, -3.68, 1.86), hvon(-4.1));
    zone('stoyka', nZone('', -3.62, -1.95, 1.86));
    k.hotspot('hs-yubka-chernaya', nZone('', -0.97, -0.13, 1.72), hvon(-0.5));
    k.hotspot('hs-yubka-krasnaya', nZone('', -0.07, 0.77, 1.72), hvon(0.4));
    zone('stoyka', nZone('', 0.83, 1.6, 1.72));
    k.hotspot('hs-bryuki-sinie', nZone('', 2.03, 3.17, 1.72), hvon(2.6));
    k.hotspot('hs-bryuki-chernye', nZone('', 3.23, 4.32, 1.72), hvon(3.8));
    zone('stoyka', nZone('', 4.38, 5.65, 1.72));
    // die Stangen selbst (Halter, Kopfstück) und die Lücken zwischen den Gruppen: Ständer
    zone('stoyka', Q(-5.8, 1.5, IZ1, -5.62, 2.0, RZ + 0.3));
    zone('stoyka', Q(-1.95, 1.5, IZ1, -0.97, 2.0, RZ + 0.3));
    zone('stoyka', Q(1.6, 1.4, IZ1, 2.03, 1.9, RZ + 0.3));
    zone('stoyka', Q(5.65, 1.4, IZ1, 5.8, 1.9, RZ + 0.3));

    // Größenschild über den Kleidern, Schilder über den Stangen
    k.hotspot('hs-razmer', Q(-5.2, 2.64, IZ1, -2.8, 3.07, IZ1 + 0.1), [-4.5, -2.0]);
    // Plakate, Uhr, Bildschirm, Personaltür
    const pl1 = Wr.plakat({ x: -1.45, y: 3.05, z: IZ1 + 0.03, w: 0.95, h: 1.31, farbe: '#e7a7b8', kleid: '#8a2a4c', text: 'ОСЕНЬ–ЗИМА', nr: 1 });
    const pl2 = Wr.plakat({ x: 0.3, y: 3.05, z: IZ1 + 0.03, w: 0.95, h: 1.31, farbe: '#b6c7e0', kleid: '#2b5fa8', text: 'НОВИНКИ', nr: 2 });
    const pl3 = Wr.plakat({ x: -6.6, y: 2.75, z: IZ1 + 0.03, w: 0.95, h: 1.31, farbe: '#d8c28a', kleid: '#3f7d4e', text: 'ГУМ', nr: 3 });
    [pl1, pl2, pl3].forEach(p => zone('plakat', p.quader));
    const uhr = Wr.uhr({ x: 3.8, y: 3.2, z: IZ1 + 0.03, r: 0.38 });
    zone('chasy', uhr.quader);
    const tuer = Wr.tuer({ x: 6.8, z: IZ1 + 0.03 });
    zone('dver', tuer.quader);
    const tv = Wr.bildschirm({ x: IX2 - 0.04, y: 3.4, z: -2.8, ry: -PI / 2, w: 1.6, h: 0.9 });
    zone('ekran', tv.quader);
    // leerer Bügel am Haken bei den Kabinen
    {
        const hx = -6.55, hy = 1.55;
        const haken = netz(new THREE.CylinderGeometry(0.012, 0.012, 0.09, 10), stoff(0xc9a24a, 0.3, 0.85), hx, hy, IZ1 + 0.05); haken.rotation.x = PI / 2;
        netz(new THREE.SphereGeometry(0.022, 10, 8), stoff(0xc9a24a, 0.3, 0.85), hx, hy, IZ1 + 0.1);
        M.kleiderbuegel({ x: hx, y: hy - 0.02, z: IZ1 + 0.1, ry: 0.0 });
        zone('kryuchok', Q(hx - 0.06, hy - 0.05, IZ1, hx + 0.06, hy + 0.06, IZ1 + 0.14));
        k.hotspot('hs-veshalka', Q(hx - 0.26, hy - 0.42, IZ1 + 0.04, hx + 0.26, hy - 0.06, IZ1 + 0.2), [-5.6, -3.6]);
    }

    // ------------------------------------------------------------------ Ostwand: Mäntel und Jacken
    const EX = IX2 - 0.3;
    M.stange({ x1: EX, z1: -5.5, x2: EX, z2: -2.0, y: 1.92 });
    const oben = 1.92 + 0.013;
    hind(IX2 - 0.95, -5.6, IX2, -1.9);
    const eZone = (a, b) => Q(EX - 0.34, oben - 1.35, a, EX + 0.34, oben + 0.18, b);
    k.hotspot('hs-palto', eZone(-5.42, -4.38), [5.6, -4.6]);
    k.hotspot('hs-kurtka', eZone(-4.32, -3.28), [5.6, -3.4]);
    zone('stoyka', eZone(-3.22, -2.05));
    zone('stoyka', Q(IX2 - 0.34, 1.5, -5.6, IX2, 2.1, -5.42));
    zone('stoyka', Q(IX2 - 0.34, 1.5, -2.15, IX2, 2.1, -1.9));
    zone('stoyka', Q(IX2 - 0.34, 1.5, -4.4, IX2 - 0.1, 2.1, -4.3));
    // Ecke mit Sessel, Teppich, Tischchen und Zeitschriften
    const tep = M.teppich({ x: 7.0, z: 1.3, w: 2.2, d: 1.9, farbe: '#7a1f3d', muster: 'orient' });
    zone('kovyor', Q(5.9, 0, 0.35, 8.1, 0.03, 2.25));
    const sessel = M.sessel({ x: 7.75, z: 1.3, ry: -PI / 2, farbe: '#8a2a4c' });
    zone('kreslo', sessel.quader);
    const tischchen = M.tisch({ x: 6.65, z: 1.3, w: 0.55, rund: true, h: 0.5, platte: 'holz' });
    zone('stol', tischchen.quader);
    const heft = Wr.zeitschriften({ x: 6.65, y: 0.5, z: 1.3 });
    zone('zhurnal', heft.quader);
    hind(6.3, 0.4, IX2, 2.2);

    // ------------------------------------------------------------------ Westwand: Kabinen, Standspiegel, Regal
    const kab = [-5.75, -4.6, -3.45].map(z => M.kabine({ x: -7.89, z, ry: PI / 2, farbe: '#8a2a4c', holz: '#6b4528' }));
    kab.forEach((kb) => {
        k.hotspot('hs-primerochnaya', kb.quaderKabine, [-5.0, -4.6]);
        zone('zanaveska', kb.quaderVorhang);
    });
    hind(-8.5, -6.4, -7.3, -2.8);
    const spiegel = M.spiegelfigur({ x: -8.1, z: -2.1, ry: PI / 2, breite: 0.9, hoehe: 2.0, frau: true });
    k.hotspot('hs-zerkalo', spiegel.quader, [-5.6, -2.1]);
    hind(-8.5, -2.65, -7.7, -1.55);
    // Regal: Pullover, Schal, Handschuhe
    const regal = M.wandregal({ x1: IX1, z1: 4.9, x2: IX1, z2: 0.5, faecher: 4, hoehe: 2.1, tiefe: 0.42, farbe: '#9a6a40' });
    hind(-8.5, 0.4, -7.95, 5.0);
    const fach = (ebene, feld) => regal.faecher.find(f => f.ebene === ebene && f.feld === feld);
    const ablage = (art, farbe, e, f, o = {}) => {
        const fa = fach(e, f);
        const mx = (fa.x1 + fa.x2) / 2 + fa.vorn[0] * fa.tiefe / 2, mz = (fa.z1 + fa.z2) / 2 + fa.vorn[1] * fa.tiefe / 2;
        const st = M.stueck(art, farbe, { lage: o.lage || 'gefaltet', x: mx + (o.dx || 0), y: fa.y + (o.dy || 0), z: mz + (o.dz || 0), ry: PI / 2 + (o.ry || 0) });
        return { mx, mz, h: st.userData.h || 0.1, fa };
    };
    const stapel = (art, farbe, e, f, n, o = {}) => { let y = 0, a; for (let i = 0; i < n; i++) { a = ablage(art, farbe, e, f, { ...o, dy: y, ry: (i % 2 ? 0.06 : -0.04) + (o.ry || 0) }); y += a.h; } return { ...a, hoehe: y }; };
    const regalBox = (a, e, f, hoehe) => Q(a.mx - 0.2, a.fa.y, a.mz - 0.37, a.mx + 0.22, a.fa.y + Math.max(hoehe, 0.28), a.mz + 0.37);
    {
        const rot = stapel('pulli', 'rot', 2, 1, 3), weiss = stapel('pulli', 'weiss', 2, 2, 3);
        k.hotspot('hs-sviter-krasnyy', regalBox(rot, 2, 1, rot.hoehe), [-5.6, 2.3]);
        k.hotspot('hs-sviter-belyy', regalBox(weiss, 2, 2, weiss.hoehe), [-5.6, 2.0]);
        const schal = stapel('schal', 'tuerkis', 1, 2, 3, { lage: 'gefaltet' });
        k.hotspot('hs-sharf', regalBox(schal, 1, 2, schal.hoehe), [-5.4, 2.0]);
        const handschuhe = ablage('handschuhe', 'violett', 1, 3, { lage: 'liegend', s: 1.5 });
        k.hotspot('hs-perchatki', regalBox(handschuhe, 1, 3, 0.1), [-5.4, 1.4]);
        // Regal: Rückwand, Bretter und Pfosten – das Wort «по́лка»
        const fx = IX1 + 0.42;        // Tiefe wie im Modell (t_damen_moebel.py)
        k.hotspot('hs-polka', Q(IX1, 0, 0.45, IX1 + 0.12, 2.15, 4.95), [-5.4, 2.7]);
        for (let e = 0; e < 4; e++) { const fa = fach(e, 0); k.hotspot('hs-polka', Q(IX1, fa.y - 0.05, 0.45, fx, fa.y, 4.95)); }
        k.hotspot('hs-polka', Q(IX1, 2.08, 0.45, fx, 2.18, 4.95));
        for (let f = 0; f <= 5; f++) { const zz = 4.9 - 4.4 * f / 5; k.hotspot('hs-polka', Q(IX1, 0, zz - 0.03, fx, 2.1, zz + 0.03)); }
        k.hotspot('hs-polka', Q(IX1, 0, 0.45, fx, 0.12, 4.95));
    }

    // ------------------------------------------------------------------ Rundständer mit Blusen
    {
        const rx = -3.6, rz = 0.6;
        const r = M.rundstaender(rx, rz, { y: 1.5, r: 0.46, schild: 'БЛУЗКИ' });
        hind(rx - 0.75, rz - 0.75, rx + 0.75, rz + 0.75);
        k.hotspot('hs-bluzka', Q(rx - 0.75, 0.62, rz - 0.75, rx + 0.75, 1.72, rz + 0.75), [rx + 1.6, rz + 1.6]);
        zone('stoyka', Q(rx - 0.1, 0, rz - 0.1, rx + 0.1, 0.62, rz + 0.1));
        zone('stoyka', Q(rx - 0.3, 0, rz - 0.3, rx + 0.3, 0.1, rz + 0.3));
        zone('stoyka', Q(rx - 0.75, 1.72, rz - 0.75, rx + 0.75, 2.0, rz + 0.75));
        zone('stoyka', Q(rx - 0.75, 0, rz - 0.75, rx + 0.75, 0.62, rz + 0.75));
    }

    // ------------------------------------------------------------------ Podium mit der Schaufensterpuppe
    const PX = 0.3, PZ = 0.1, PH = 0.22;
    const podium = M.podium({ x: PX, z: PZ, r: 0.78, h: PH, farbe: '#f8f3ea', rand: 'stein' });
    zone('podium', podium.quader);
    hind(PX - 0.85, PZ - 0.85, PX + 0.85, PZ + 0.85);
    const GELB = [{ art: 'kleid', farbe: 'gelb' }];
    const puppe = M.puppe({ x: PX, z: PZ, ry: 0, frau: true, podest: PH, kleidung: GELB });
    // Die ganze Puppe ist das Wort манеке́н; ihr Kleid (beim Entdecken «жёлтое пла́тье») liegt als etwas größere Fläche davor:
    // beim Entdecken zählt es als eigenes Drumherum, beim Hören & Zeigen geht das Wort dahinter vor (die Regel des Gerüsts).
    k.hotspot('hs-maneken', Q(PX - 0.42, PH, PZ - 0.42, PX + 0.42, PH + 1.95, PZ + 0.42), [PX + 0.3, PZ + 2.6]);
    zone('zhyoltoe_plate', Q(PX - 0.45, PH + 0.55, PZ - 0.45, PX + 0.45, PH + 1.42, PZ + 0.45));

    // ------------------------------------------------------------------ Schuhpodest und Tisch mit Handtaschen
    const SX = 3.9, SZ = -1.2;
    const sp = M.podium({ x: SX, z: SZ, w: 2.7, d: 1.1, h: 0.2, farbe: '#f8f3ea', rand: 'stein' });
    zone('podium', sp.quader);
    hind(SX - 1.45, SZ - 0.65, SX + 1.45, SZ + 0.65);
    k.hotspot('hs-tufli', Q(SX - 1.2, 0.2, SZ - 0.38, SX - 0.15, 0.5, SZ + 0.42), [SX - 0.6, SZ + 2.4]);
    k.hotspot('hs-sapogi', Q(SX + 0.05, 0.2, SZ - 0.38, SX + 1.28, 0.78, SZ + 0.42), [SX + 0.6, SZ + 2.4]);
    const preis1 = Wr.preisschild({ x: SX - 0.6, y: 0.2, z: SZ + 0.46, ry: 0, preis: '3 900 ₽' });
    zone('tsennik', preis1.quader);
    const sch = Wr.schachteln({ x: SX + 1.62, z: SZ + 0.5, ry: -0.2, n: 3 });
    zone('korobka', sch.quader);
    const TX = 6.2, TZ = -1.2;
    const tt = M.tisch({ x: TX, z: TZ, w: 1.0, rund: true, h: 0.82, platte: 'marmor' });
    zone('stol', tt.quader);
    hind(TX - 0.6, TZ - 0.6, TX + 0.6, TZ + 0.6);
    k.hotspot('hs-sumka', Q(TX - 0.5, 0.84, TZ - 0.5, TX + 0.5, 1.3, TZ + 0.5), [TX - 0.8, TZ + 2.4]);
    const preis2 = Wr.preisschild({ x: TX + 0.28, y: 0.84, z: TZ + 0.28, ry: -0.5, preis: '5 200 ₽' });
    zone('tsennik', preis2.quader);

    // ------------------------------------------------------------------ Vitrine mit Hüten, Pflanzen, Beratungspult
    {
        const vit = M.vitrine({ x: 2.05, z: IZ2 - 0.32, ry: PI, w: 0.95, d: 0.5, h: 1.9, faecher: 3 });
        hind(1.55, IZ2 - 0.6, 2.55, IZ2);
        zone('vitrina', Q(1.57, 0, IZ2 - 0.6, 2.53, 0.2, IZ2 - 0.05));
        zone('vitrina', Q(1.57, 1.8, IZ2 - 0.6, 2.53, 1.95, IZ2 - 0.05));
        zone('vitrina', Q(1.57, 0, IZ2 - 0.1, 2.53, 1.95, IZ2));
        [[0, 0.86, 0xcdb48c, 0x8a2a4c, 0.0], [1, 1.34, 0x26262c, 0xc8302a, 0.0]].forEach(([i, y, f, b], j) => {
            Wr.hut({ x: 2.05 + (j ? 0.04 : -0.04), y, z: IZ2 - 0.32, farbe: f, band: b, schief: j ? 0.1 : 0 });
        });
        zone('shlyapa', Q(1.6, 0.82, IZ2 - 0.58, 2.5, 1.02, IZ2 - 0.12));
        zone('shlyapa', Q(1.6, 1.3, IZ2 - 0.58, 2.5, 1.5, IZ2 - 0.12));
    }
    [[-7.6, 5.6]].forEach(([x, z]) => {
        const p = M.pflanze({ x, z, h: 1.5 });
        hind(x - 0.35, z - 0.35, x + 0.35, z + 0.35);
        zone('tsvetok', Q(x - 0.4, 0, z - 0.4, x + 0.4, 1.7, z + 0.4));
    });
    const pult = Wr.pult({ x: 3.7, z: 4.75, ry: PI });
    zone('konsultant', pult.quader);
    hind(3.05, 4.4, 4.35, 5.1);

    // Läufer vor dem Eingang
    M.teppich({ x: 0, z: 5.55, w: 2.6, d: 1.4, farbe: '#8a2a4c', muster: 'streifen' });
    zone('kovyor', Q(-1.3, 0, 4.85, 1.3, 0.03, 6.25));

    // ------------------------------------------------------------------ Kasse
    const kasse = M.kasse({ x: 7.2, z: 3.8, ry: -PI / 2, w: 1.8, d: 0.7 });
    hind(6.8, 2.85, IX2, 4.75);
    k.hotspot('hs-kassa', kasse.quader, [5.3, 3.8]);
    zone('ekran', kasse.quaderGeraet);
    zone('paket_m', kasse.quaderTueten);
    zone('stol', kasse.quaderTerminal);
    {   // Vase mit Blumen links auf dem Tresen
        const vx = kasse.g.position.x + 0.12, vz = kasse.g.position.z + 0.78, vy = kasse.oben;
        const vase = netz(new THREE.CylinderGeometry(0.04, 0.06, 0.2, 14), stoff(0xf2ead6, 0.35, 0.05), vx, vy + 0.1, vz);
        [[0, 0.26, 0, 0xe7a7b8], [-0.06, 0.22, 0.02, 0xc8302a], [0.06, 0.23, -0.02, 0xf4f1ea], [0.02, 0.2, 0.06, 0xe7a7b8]].forEach(([dx, dy, dz, f]) => netz(new THREE.SphereGeometry(0.04, 8, 6), stoff(f, 0.7), vx + dx, vy + dy + 0.12, vz + dz));
        netz(new THREE.CylinderGeometry(0.004, 0.004, 0.2, 5), stoff(0x3d7a42, 0.8), vx, vy + 0.25, vz);
        zone('tsvetok', Q(vx - 0.12, vy, vz - 0.12, vx + 0.12, vy + 0.4, vz + 0.12));
    }
    // Papiertüten neben dem Platz der Kunden
    // ------------------------------------------------------------------ Was das Modell zusätzlich zeigt: Schilder, Schachteln, Hüte, Blumen, Wandleuchten
    [[-3.8, 1.04], [0.3, 0.94], [3.8, 0.94]].forEach(([x, w]) => zone('vyveska', Q(x - w / 2, 2.15, IZ1 + 0.5, x + w / 2, 2.46, IZ1 + 0.64)));
    zone('vyveska', Q(IX2 - 0.64, 2.2, -4.44, IX2 - 0.5, 2.53, -3.06));
    [[-5.8, -4.72], [-2.95, -2.0], [-1.05, -0.55], [1.08, 1.55], [2.05, 2.45], [4.75, 5.6]].forEach(([a, b]) => zone('korobka', Q(a, 2.16, IZ1, b, 2.52, IZ1 + 0.52)));
    zone('korobka', Q(IX2 - 0.52, 2.22, -5.5, IX2, 2.42, -4.65)); zone('korobka', Q(IX2 - 0.52, 2.22, -2.8, IX2, 2.42, -2.0));
    [[-4.1, IZ1 + 0.26], [2.8, IZ1 + 0.3]].forEach(([x, z]) => zone('shlyapa', Q(x - 0.24, 2.16, z - 0.24, x + 0.24, 2.31, z + 0.24)));
    [[-6.9, 'shlyapa'], [-6.2, 'korobka'], [-4.4, 'tsvetok'], [-3.4, 'shlyapa'], [3.4, 'korobka'], [4.5, 'tsvetok'], [6.9, 'shlyapa']].forEach(([x, id]) => zone(id, Q(x - 0.24, 0.7, 6.13, x + 0.24, 1.2, 6.6)));
    [[IX2 - 0.2, -0.75], [IX2 - 0.2, 2.6], [IX1 + 0.2, 0.1], [IX1 + 0.2, 5.3]].forEach(([x, z]) => zone('lampa', Q(x - 0.2, 2.2, z - 0.2, x + 0.2, 2.5, z + 0.2)));
    zone('tsvetok', Q(3.1, 0.99, 4.6, 3.46, 1.35, 4.95));
    zone('tsvetok', Q(IX1 + 0.08, 1.63, 2.5, IX1 + 0.42, 2.06, 2.9));                                       // Vase im Regal

    // Hülle, Möbel und Ware zeigt das Modell; aus der Kleiderkammer bleiben Puppe, Spiegel, Vorhänge, Bildschirm und die Passage draußen
    kab.forEach(kb => nurTeile(kb.g, n => n.userData.einzeln));
    nurTeile(front.g, n => n.position.z > 1);
    nurMasse([puppe.g, spiegel.g, front.g, tv.g, ...kab.map(kb => kb.g)], [boden.mesh]);

    // ------------------------------------------------------------------ Personen
    const haare = { braun: 0x5a3a22, blond: 0xd9b55b, rot: 0xb5472a, grau: 0xbdbdbd, dunkel: 0x22180f, schwarz: 0x1a1410 };
    const person = (o) => M.person(o);
    const BEERE = '#8a2a4c';
    // Verkäuferin (Beere-Bluse, schwarzer Rock) und Kassiererin – beide sprechen
    const verk = person({ x: -5.3, z: -0.7, ry: 1.2, frau: true, haar: haare.braun, brauen: '#4a2c1a', kleidung: [{ art: 'kleid', farbe: BEERE }] });
    hind(-5.6, -1.0, -5.0, -0.4);
    const kassierin = person({ x: kasse.verkaeufer.x + 0.2, z: kasse.verkaeufer.z, ry: -PI / 2, frau: true, haar: haare.schwarz, brauen: '#1a1410', kleidung: [{ art: 'kleid', farbe: 'schwarz' }] });
    // die zwei, die man fragen kann (Auskunft): Berater am Pult und eine Beraterin im Raum
    const helfer1 = person({ x: 3.7, z: 5.4, ry: PI, haar: haare.dunkel, brauen: '#22180f', kleidung: [{ art: 'hemd', farbe: 'weiss' }] });
    helfer1.stimme = 'maennlich';
    const helfer2 = person({ x: -4.9, z: 4.6, ry: 0.5, frau: true, haar: haare.blond, brauen: '#8a6428', kleidung: [{ art: 'kleid', farbe: BEERE }] });
    helfer2.stimme = 'weiblich';
    hind(3.4, 5.1, 4.0, 5.7); hind(-5.2, 4.3, -4.6, 4.9);
    // Wer ist das? – genau nach Tabelle
    const PERS = {
        anna: { x: -2.0, z: -4.5, ry: 0.5, frau: true, haar: haare.braun, brauen: '#4a2c1a', kleidung: [{ art: 'kleid', farbe: 'rot' }, { art: 'schuhe', farbe: 'schwarz' }], immer: true },
        olga: { x: 6.55, z: -1.9, ry: -1.0, frau: true, haar: haare.blond, brauen: '#8a6428', kleidung: [{ art: 'mantel', farbe: 'blau' }, { art: 'muetze', farbe: 'rot' }] },
        lena: { x: 5.2, z: 2.8, ry: -0.6, frau: true, haar: haare.rot, brauen: '#7a2f14', kleidung: [{ art: 'mantel', farbe: 'blau' }, { art: 'schal', farbe: 'weiss' }] },
        vera: { x: -6.5, z: 2.4, ry: 1.0, frau: true, haar: haare.grau, brauen: '#8a8a8a', hautFarbe: '#e0b392', haut: 0xe0b392, kleidung: [{ art: 'rock', farbe: 'schwarz' }, { art: 'pulli', farbe: 'gruen' }] },
        katya: { x: 1.9, z: 1.2, ry: -0.5, frau: true, kind: true, haar: haare.blond, brauen: '#8a6428', kleidung: [{ art: 'kleid', farbe: 'gelb' }, { art: 'muetze', farbe: 'weiss' }], immer: true },
        ivan: { x: 2.4, z: -2.0, ry: 0.5, haar: haare.dunkel, brauen: '#22180f', kleidung: [{ art: 'hose', farbe: 'grau' }, { art: 'pulli', farbe: 'gruen' }] },
        petr: { x: -2.4, z: 4.1, ry: 2.7, haar: haare.grau, brauen: '#8a8a8a', hautFarbe: '#e0b392', haut: 0xe0b392, kleidung: [{ art: 'anzug', farbe: 'grau' }, { art: 'krawatte', farbe: 'rot' }], immer: true },
    };
    const leute = [verk, kassierin, helfer1, helfer2], nurKto = [];
    const ZIEL_VON = { anna: [-0.6, -2.4], olga: [4.4, -1.9], lena: [3.6, 2.2], vera: [-4.4, 2.6], katya: [1.0, 3.4], ivan: [1.6, -0.1], petr: [-1.4, 2.4] };
    const imRaum = {};
    // Die vier von „Wer ist das?“ stehen nicht im gebackenen Licht: weiche Schattenscheibe unter den Füßen
    const fleck = k.bild('dm-schatten', 64, 64, (c) => { const g = c.createRadialGradient(32, 32, 4, 32, 32, 32); g.addColorStop(0, 'rgba(70,40,35,.5)'); g.addColorStop(1, 'rgba(70,40,35,0)'); c.clearRect(0, 0, 64, 64); c.fillStyle = g; c.fillRect(0, 0, 64, 64); });
    const fleckMat = new THREE.MeshBasicMaterial({ map: fleck, transparent: true, depthWrite: false });
    const schatten = (g) => { const n = new THREE.Mesh(new THREE.PlaneGeometry(0.95, 0.95), fleckMat); n.rotation.x = -PI / 2; n.position.y = 0.006; n.userData.einzeln = true; g.add(n); };
    Object.entries(PERS).forEach(([id, o]) => {
        const p = person(o);
        imRaum[id] = p; leute.push(p);
        if (!o.immer) { nurKto.push(p); p.g.visible = false; schatten(p.g); }
        const b = p.quader.clone().expandByScalar(0.06);
        k.ziel(`ziel-k-${id}`, b, ZIEL_VON[id]);
        if (o.immer) zone({ anna: 'pokupatelnitsa', petr: 'pokupatel', katya: 'devochka' }[id], b);
        if (o.immer) hind(o.x - 0.28, o.z - 0.28, o.x + 0.28, o.z + 0.28);
    });
    // die beiden, die sprechen
    k.hotspot('hs-prodavshchitsa', verk.quader, [-2.8, -0.6]);
    k.hotspot('hs-kassir', kassierin.quader, [5.2, 3.8]);

    // ------------------------------------------------------------------ Fußboden, Wegpunkte
    const frei = (x, z) => ![[-8.5, -6.45, -7.2, -2.6], [-8.5, 0.3, -7.8, 5.1], [-5.9, -6.45, 5.8, -5.3], [6.7, 0.2, 8.5, 4.9], [7.4, -5.7, 8.5, -0.3],
        [-4.5, -0.3, -2.7, 1.5], [-0.8, -0.8, 1.4, 1.0], [2.3, -2.1, 5.5, -0.3], [5.4, -1.9, 7.0, -0.5], [2.9, 4.2, 4.5, 6.3], [-7.2, 4.5, -5.7, 6.3], [5.6, 4.6, 7.6, 6.3],
        [-5.6, -3.4, -4.6, -2.4], [-2.2, 2.0, -1.0, 3.2], [1.1, 0.6, 2.7, 1.8]].some(([a, b, c, d]) => x > a && x < c && z > b && z < d);
    for (let x = -7.2; x <= 7.3; x += 1.5) for (let z = -4.8; z <= 5.4; z += 1.5) if (frei(x, z)) k.wegpunkt(+x.toFixed(2), +z.toFixed(2));
    [[-2.0, 5.5], [0.0, 5.4], [1.8, 5.4], [-0.4, -4.5], [2.4, -4.0], [-4.2, -4.5], [-6.4, -1.0], [-6.2, 1.2], [-6.5, 3.8], [5.2, 2.4], [5.1, 4.5]].forEach(([x, z]) => k.wegpunkt(x, z));

    // ------------------------------------------------------------------ Bewegtes: Puppe einkleiden, Vorhang, Spiegel, Tresen, Kasse
    const farbHex = (f) => (M.FARBEN && M.FARBEN[f]) || f;
    const funken = (box, farbe) => {      // Ein leuchtender Punkt fliegt vom angetippten Teil zur Puppe
        const m = new THREE.Mesh(new THREE.SphereGeometry(0.06, 10, 8), new THREE.MeshBasicMaterial({ color: new THREE.Color(farbHex(farbe)).multiplyScalar(1.6), transparent: true, toneMapped: false }));
        m.userData.einzeln = true; m.castShadow = false; k.szene.add(m);
        const von = box.getCenter(new THREE.Vector3()), nach = new THREE.Vector3(PX, PH + 1.2, PZ);
        let t = 0;
        k.bewege((dt) => {
            t += dt / 0.55;
            const e = Math.min(1, t);
            m.position.lerpVectors(von, nach, e); m.position.y += Math.sin(e * PI) * 0.9;
            m.scale.setScalar(1 + Math.sin(e * PI) * 1.2 - e * 0.6); m.material.opacity = 1 - Math.max(0, e - 0.7) / 0.3;
            if (e >= 1) { k.szene.remove(m); m.geometry.dispose(); m.material.dispose(); return false; }
        });
    };
    function naryad(daten) {
        if (daten === null || daten === undefined) { puppe.zieheAn(GELB, true); k.fordere(); return true; }
        puppe.zieheAn((daten.teile || []).map(t => ({ art: t.art, farbe: t.farbe })));
        if (daten.neu) {
            const t = (daten.teile || []).find(x => x.id === daten.neu), hs = hsVon(daten.neu), raum = Gorod.raum3d.offen();
            if (raum && hs) raum.markiere(hs, 'richtig', 900, { still: true });
            if (t && quellen[hs]) funken(quellen[hs], t.farbe);
        }
        k.fordere();
        return true;
    }
    // Quellen für die Funken: die Klickflächen der Kleidungswörter (nur die erste Fläche)
    const quellen = {
        'hs-plate-krasnoe': nZone('', -5.62, -4.68, 1.86), 'hs-plate-sinee': nZone('', -4.62, -3.68, 1.86),
        'hs-yubka-chernaya': nZone('', -0.97, -0.13, 1.72), 'hs-yubka-krasnaya': nZone('', -0.07, 0.77, 1.72),
        'hs-bryuki-sinie': nZone('', 2.03, 3.17, 1.72), 'hs-bryuki-chernye': nZone('', 3.23, 4.32, 1.72),
        'hs-palto': eZone(-5.42, -4.38), 'hs-kurtka': eZone(-4.32, -3.28), 'hs-bluzka': Q(-4.3, 0.6, -0.1, -2.9, 1.7, 1.3),
        'hs-sviter-krasnyy': Q(-8.0, 1.1, 3.8, -7.7, 1.4, 4.1), 'hs-sviter-belyy': Q(-8.0, 1.1, 3.3, -7.7, 1.4, 3.6),
        'hs-sharf': Q(-8.0, 0.6, 2.5, -7.7, 0.9, 2.8), 'hs-perchatki': Q(-8.0, 0.6, 2.0, -7.7, 0.7, 2.3),
        'hs-tufli': Q(SX - 1.2, 0.2, SZ - 0.38, SX, 0.5, SZ + 0.42), 'hs-sapogi': Q(SX + 0.05, 0.2, SZ - 0.38, SX + 1.28, 0.7, SZ + 0.42),
        'hs-sumka': Q(TX - 0.3, 0.84, TZ - 0.3, TX + 0.3, 1.1, TZ + 0.3),
    };

    // Kabine 2 ist die der Kundin: Vorhang zu (Schuhe schauen darunter hervor) / auf
    const kabine = kab[1];
    const fuesse = M.stueck('pumps', 'schwarz', { lage: 'stehend', x: kabine.innen.x + 0.2, y: 0.09, z: kabine.innen.z + 0.12, ry: PI / 2 + 0.2, einzeln: true });
    fuesse.visible = false;
    let anprobe = null;
    const zeigeSpiegel = (a, passt) => { if (!a) return; spiegel.zeige({ art: a.art, farbe: a.farbe, passt: passt === false ? undefined : a.passt, kurz: a.art === 'kleid' || a.art === 'rock' ? !!a.kurz : false }); };
    // Stück auf dem Ladentisch (Umtausch) und Ware beim Scannen
    let aufTresen = null;
    const tresenAb = () => { if (aufTresen) { aufTresen.removeFromParent(); aufTresen = null; k.schattenNeu(); k.fordere(); } };
    const legeAuf = (art, farbe) => {
        tresenAb();
        const lage = ['kleid', 'rock', 'hose', 'jeans', 'pulli', 'bluse', 'hemd', 'jacke', 'mantel', 'schal'].includes(art) ? 'gefaltet' : undefined;
        aufTresen = M.stueck(art, farbe, { lage, einzeln: true, x: kasse.g.position.x - 0.0, y: kasse.oben, z: kasse.g.position.z - 0.35, ry: PI / 2 });
        k.schattenNeu(); k.fordere();
    };
    const scanBand = new THREE.Group(); scanBand.userData.einzeln = true; k.szene.add(scanBand);
    const laserM = new THREE.MeshBasicMaterial({ color: new THREE.Color(1.2, 0.2, 0.15), transparent: true, opacity: 0.0, toneMapped: false });
    const laser = new THREE.Mesh(new THREE.BoxGeometry(0.28, 0.003, 0.012), laserM); laser.userData.einzeln = true; laser.castShadow = false;
    laser.position.set(kasse.g.position.x - 0.05, kasse.oben + 0.012, kasse.g.position.z); laser.rotation.y = PI / 2; k.szene.add(laser);
    function scannen({ nr = 0, text = '', liste = [] } = {}) {
        const p = liste.find(x => x.text === text), tt2 = p && (inhalt.naryad && inhalt.naryad.teile[p.ware]);
        const art = tt2 ? tt2.art : 'tasche', farbe = tt2 ? tt2.farbe : 'beige';
        const lage = ['kleid', 'rock', 'hose', 'jeans', 'pulli', 'bluse', 'hemd', 'jacke', 'mantel', 'schal'].includes(art) ? 'gefaltet' : undefined;
        const s = M.stueck(art, farbe, { lage, einzeln: true, x: kasse.g.position.x - 0.3, y: kasse.oben, z: kasse.g.position.z - 0.65, ry: PI / 2 });
        scanBand.add(s); s.castShadow = false;
        const x0 = kasse.g.position.x - 0.3, z0 = kasse.g.position.z - 0.65, zS = kasse.g.position.z, x1 = kasse.g.position.x + 0.1, z1 = kasse.g.position.z + 0.5 + (nr % 3) * 0.1;
        let t = 0;
        k.bewege((dt) => {
            t += dt;
            const a = Math.min(1, t / 0.5), b = Math.max(0, Math.min(1, (t - 0.55) / 0.45));
            s.position.x = x0 + (x1 - x0) * b;
            s.position.z = b > 0 ? zS + (z1 - zS) * b : z0 + (zS - z0) * a;
            s.position.y = kasse.oben + Math.sin(b * PI) * 0.12;
            laserM.opacity = t > 0.45 && t < 0.62 ? 1 : 0;
            if (t > 1.05) { s.position.set(x1 - 0.15 + (nr % 3) * 0.12, kasse.oben, z1); return false; }
        });
    }
    const scanAb = () => { scanBand.clear(); laserM.opacity = 0; };

    // Einkäufe in der Hand: Papiertüte unten rechts, die Stücke schauen heraus
    const tuete = Wr.tuete();
    tuete.position.set(0.46, -0.5, -0.95); tuete.rotation.set(0.12, -0.35, 0.05); tuete.scale.setScalar(0.55);
    tuete.visible = false; k.kamera.add(tuete);
    const imBeutel = new THREE.Group(); imBeutel.position.set(0, 0.2, 0); tuete.add(imBeutel);
    function korb(inhaltKorb) {
        imBeutel.children.slice().forEach(c => { c.removeFromParent(); });
        const ids = Object.keys(inhaltKorb || {}).filter(id => inhaltKorb[id] > 0 && inhalt.naryad.teile[id]).slice(0, 4);
        ids.forEach((id, i) => {
            const t = inhalt.naryad.teile[id];
            const lage = ['kleid', 'rock', 'hose', 'jeans', 'pulli', 'bluse', 'hemd', 'jacke', 'mantel', 'schal'].includes(t.art) ? 'gefaltet' : undefined;
            const st = M.stueck(t.art, t.farbe, { lage, einzeln: true, x: (i % 2 ? 0.06 : -0.06), y: 0.2 + i * 0.03, z: (i < 2 ? -0.03 : 0.04), ry: (i - 1.5) * 0.3, s: 0.7, eltern: imBeutel });
            st.traverse(o => { o.layers.set(1); o.castShadow = false; });
        });
    }

    // ------------------------------------------------------------------ Was der Raum dem Grundgerüst meldet
    return {
        start: { x: 0.4, z: 5.3, dreh: 0, neig: -0.04 },
        umgebungVon: [0, 2.0, 1.0], umgebungStaerke: 0.5,        // Menschen und Bewegtes passend zum gebackenen Licht
        boden: 'pol',
        orte: [
            { ru: 'Пла́тья', de: 'Kleider', x: -4.2, z: -3.0, dreh: 0.05, neig: -0.1 },
            { ru: 'Пальто́', de: 'Mäntel', x: 5.0, z: -3.0, dreh: -PI / 2, neig: -0.08 },
            { ru: 'Приме́рочные', de: 'Umkleidekabinen', x: -3.6, z: -2.6, dreh: PI / 2, neig: -0.06 },
            { ru: 'По́лка', de: 'Regal', x: -5.2, z: 2.6, dreh: PI / 2, neig: -0.05 },
            { ru: 'Ту́фли и су́мки', de: 'Schuhe und Taschen', x: 4.8, z: 1.6, dreh: -0.1, neig: -0.15 },
            { ru: 'Ка́сса', de: 'Kasse', x: 5.0, z: 3.8, dreh: -PI / 2, neig: -0.1 },
        ],
        stufen: {
            kto: { x: 0.3, z: 4.7, dreh: 0, neig: -0.04 },
            naryad: { x: 0.3, z: 3.5, dreh: 0, neig: -0.08 },
            theke: { x: -2.2, z: -1.7, dreh: 1.2, neig: -0.05 },
            kasse: { x: 5.0, z: 3.8, dreh: -PI / 2, neig: -0.1 },
            vozvrat: { x: 5.0, z: 3.8, dreh: -PI / 2, neig: -0.1 },
        },
        figuren: { prodavshchitsa: verk.kopfPunkt, kassir: kassierin.kopfPunkt },
        auskunft: [helfer1, helfer2],
        jedesBild(dt, _zeit, s) {
            leute.forEach(p => {
                if (!p.g.visible) return;
                const dx = s.x - p.x, dz = s.z - p.z, nah = Math.hypot(dx, dz) < 6;
                let ziel = nah ? Math.atan2(dx, dz) - p.ry : 0;
                while (ziel > PI) ziel -= PI * 2;
                while (ziel < -PI) ziel += PI * 2;
                ziel = Math.abs(ziel) > 1.7 ? 0 : Math.max(-1.05, Math.min(1.05, ziel));
                p.kopf.rotation.y += (ziel - p.kopf.rotation.y) * Math.min(1, dt * 4);
            });
        },
        korb,
        stufe(name) {
            nurKto.forEach(p => { p.g.visible = name === 'kto'; });
            if (name !== 'naryad') puppe.zieheAn(GELB, true);
            tuete.visible = name === 'einkaufen';
            if (name !== 'einkaufen') imBeutel.clear();
            if (name !== 'theke') { kabine.vorhang(false, true); fuesse.visible = false; spiegel.weg(); }
            if (name !== 'vozvrat') tresenAb();
            if (name !== 'kasse') scanAb();
            k.schattenNeu(); k.fordere();
        },
        aktion(name, daten) {
            switch (name) {
                case 'naryad': return naryad(daten);
                case 'naryad_hin': { const r = Gorod.raum3d.offen(); if (r) r.fuehreZu('hs-maneken'); return true; }
                case 'vorhang_zu': kabine.vorhang(false); fuesse.visible = true; spiegel.weg(); k.schattenNeu(); k.fordere(); return true;
                case 'vorhang_auf': kabine.vorhang(true); fuesse.visible = false; k.schattenNeu(); k.fordere(); return true;
                case 'spiegel': anprobe = daten && daten.wer && daten.wer.anprobe; zeigeSpiegel(anprobe); return true;
                case 'spiegel_passt': anprobe = (daten && daten.wer && daten.wer.anprobe) || anprobe; zeigeSpiegel(anprobe, false); return true;
                case 'spiegel_weg': spiegel.weg(); return true;
                case 'tresen': { const z = daten && daten.wer && daten.wer.zurueck; if (z) legeAuf(z.art, z.farbe); return true; }
                case 'tresen_weg': tresenAb(); return true;
                case 'scannen': scannen(daten || {}); return true;
                default: return false;
            }
        },
        // Prüfpunkte für „kommt das richtige Wort?“ (raum_pruefen.js --woerter): sichtbare Stellen des Modells, Drumherum mit seiner id
        pruefPunkte() {
            return [['plate_krasnoe', -5.38, 1.4, -5.95], ['plate_krasnoe', -4.85, 1.3, -6.0], ['plate_sinee', -4.36, 1.4, -5.95], ['yubka_chernaya', -0.73, 1.2, -5.95], ['yubka_krasnaya', 0.17, 1.35, -5.95], ['bryuki_sinie', 2.27, 1.1, -5.95], ['bryuki_chernye', 3.47, 1.1, -5.95], ['palto', 7.95, 1.3, -5.1], ['kurtka', 7.95, 1.5, -4.05], ['bluzka', -3.6, 1.2, 1.1], ['bluzka', -3.1, 1.2, 0.6], ['sviter_krasnyy', -8.06, 1.28, 3.78], ['sviter_krasnyy', -8.06, 1.24, 3.4], ['sviter_belyy', -8.06, 1.28, 2.89], ['sviter_belyy', -8.06, 1.24, 2.5], ['sharf', -8.06, 0.74, 2.9], ['sharf', -8.06, 0.74, 2.5], ['perchatki', -8.2, 0.65, 1.8], ['tufli', 2.9, 0.27, -1.06], ['tufli', 3.28, 0.27, -1.0], ['sapogi', 4.26, 0.5, -1.1], ['sapogi', 4.82, 0.5, -1.08], ['sumka', 5.98, 0.95, -1.15], ['sumka', 6.36, 0.95, -1.05], ['razmer', -4.0, 2.86, -6.38], ['zerkalo', -7.95, 1.2, -2.1], ['veshalka', -6.55, 1.36, -6.34], ['zhyoltoe_plate', 0.3, 1.3, 0.35], ['vyveska', -3.8, 2.3, -5.84], ['vyveska', 3.8, 2.3, -5.84], ['vyveska', 0, 3.99, 6.2], ['plakat', -1.45, 3.05, -6.4], ['plakat', -6.6, 2.75, -6.4], ['chasy', 3.8, 3.2, -6.36], ['ekran', 8.3, 3.4, -2.8], ['korobka', -5.5, 2.27, -6.0], ['korobka', 5.52, 0.2, -0.6], ['shlyapa', -6.9, 1.06, 6.25], ['tsvetok', -7.6, 1.0, 5.6], ['tsvetok', -4.4, 1.1, 6.3], ['kreslo', 7.75, 0.7, 1.3], ['zhurnal', 6.65, 0.53, 1.3], ['lampa', -3.6, 3.5, -2.3], ['lampa', 8.25, 2.42, 2.6], ['kolonna', -5.6, 2, 5.6], ['kassa', 6.85, 0.6, 3.8], ['tsennik', 3.3, 0.33, -0.72]]
                .map(([soll, x, y, z]) => ({ x, y, z, r: 0.12, soll: (k.inhalt.woerter.find(w => w.id === soll) || {}).hotspot || soll, was: soll }));
        },
        ende() { tuete.removeFromParent(); },
        fertig() { const kasten = [[X1, 0, Z1], [X2, H, Z2]]; modelle.spiegelungen({ damen_raum: [0.4, 1.6, 1.8], damen_moebel: [0.4, 1.5, 1.8] }, { weit: 40, kasten: { damen_raum: kasten, damen_moebel: kasten } }); },
        teile: { M, puppe, spiegel, kabine, kasse, kab },
    };
}
