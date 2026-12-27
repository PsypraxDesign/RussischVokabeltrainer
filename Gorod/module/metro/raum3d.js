// Moskauer Metro in 3D: Station, Züge, Tunnel. Alles Sichtbare samt Licht kommt aus Blender (werkzeuge/metro_blender/LIESMICH.md: verbindliche
// Lagen); hier stehen die Bewegung, die Wege, die Klickflächen und die Menschen.
//
// Die Fahrt: Der Zug, in dem man sitzt, steht still auf Gleis A – Tunnel und Station ziehen vorbei (`off` = Lage der Station in x).
// Umsteigen: Alles ist um 180° um (0, −9) drehsymmetrisch. Steigt man in den Zug auf Gleis B, dreht drehe() nach dem Schließen der Türen
// Besucher, Züge und Menschen gemeinsam um – zu sehen ist davon nichts, und die Fahrt geht wieder auf Gleis A weiter.
//
// Befehle der Stufe „Fahrt“ (static/bausteine/metro.js) über raum3d.aktion(name, daten), alle liefern ein Promise:
//   stelle {st, zug} · kommt {gleis} · weg · rein {gleis} · raus · ab {gleis} · halt {st} · sprung {st} · plan {…} (Bildschirme im Zug)
//   sofort: still (Bahnsteig-Durchsage abbrechen) · drin → 'A' | 'B' | null · knoepfe [{ text, titel, haupt, tat }] | null (große Knöpfe unten im Raum, z. B. „Einsteigen“)
import { ladeModelle, stelleAuf, reihe } from '/static/raum3d_modell.js';
import { leute } from '/static/raum3d_leute.js';
import { mode } from '/static/raum3d_mode.js';
import { zugbau, maleLinie, TUEREN, ENDE, ABSCHNITT } from './raum3d_zug.js';
import { klang } from './raum3d_klang.js';

const PI = Math.PI, BASIS = '/module/metro/modell/';
const JOCHE = Array.from({ length: 12 }, (_, i) => -33 + 6 * i);
const HALB = 36;                                                 // halbe Länge der Station
// Name am Gleis, Bauart (für die Wege) und Farben des Stationsendes (wie in werkzeuge/metro_blender/st_<id>.py)
const STATIONEN = {
    okhotny: ['Охотный Ряд', 'p', '#ebe7df', '#f0ece3', '#e42313'], lubyanka: ['Лубянка', 'p', '#f4f2ee', '#f3f0ea', '#e42313'],
    chistye: ['Чистые пруды', 's', '#8796a6', '#e6eaec', '#e42313'], krasnye: ['Красные Ворота', 'p', '#a03c30', '#f2ead9', '#e42313'],
    komsomol: ['Комсомольская', 's', '#dcb795', '#f3e6cb', '#e42313'],
    universitet: ['Университет', 'p', '#f1eee8', '#e9e2d2', '#e42313'], vorobyovy: ['Воробьёвы горы', 's', '#e8e6e1', '#dfe4e6', '#e42313'],
    teatralnaya: ['Театральная', 'p', '#efeae0', '#ece7db', '#2e9a47'],
    revolution: ['Площадь Революции', 'p', '#8c2f27', '#eee6d8', '#0072ba'], arbat: ['Арбатская', 'p', '#faf6ec', '#f7f1e4', '#0072ba'],
    smolensk: ['Смоленская', 'p', '#f6f3ee', '#f5f2ea', '#0072ba'], kiev: ['Киевская', 'p', '#f2eee6', '#f6f0e2', '#0072ba'],
    pobeda: ['Парк Победы', 'p', '#b3b6ba', '#d9dbdd', '#0072ba'],
    minsk: ['Минская', 's', '#2f5f94', '#e4e8eb', '#f2c200'], solntsevo: ['Солнцево', 's', '#f7f5f0', '#faf8f3', '#f2c200'],
    vnukovo: ['Аэропорт Внуково', 's', '#8c9299', '#a9afb5', '#f2c200'],
};

let daten = null;
const stationsDaten = {};
export async function vorab() {
    const holeStation = async () => { stationsDaten.okhotny = stationsDaten.okhotny || await ladeModelle(BASIS, ['st_okhotny']); };
    const holeRest = async () => { daten = daten || await ladeModelle(BASIS, ['m_wagen', 'm_kopf', 'm_tunnel', 'm_ende']); };
    await Promise.all([holeStation(), holeRest()]);
}

export default function (k) {
    const { THREE, szene, quader: q, G } = k;
    const M4 = (x, y, z, ry = 0) => new THREE.Matrix4().makeRotationY(ry).setPosition(x, y, z);
    const texturen = {}, ton = klang(G);
    szene.background = new THREE.Color(0x07080a);

    // ================================================================== Feste Teile aus den Modellen
    const grund = stelleAuf(k, daten, texturen);
    const vorlagen = { wagen: grund.gruppe('m_wagen'), kopf: grund.gruppe('m_kopf'), tunnel: grund.gruppe('m_tunnel'), ende: grund.gruppe('m_ende') };
    const neuerZug = zugbau(k, vorlagen);
    let A = neuerZug('zug1'), B = neuerZug('zug2');              // A steht immer auf Gleis A (Fahrtrichtung +x), B auf Gleis B (−x)
    const tunnel = reihe(k, vorlagen.tunnel, [], 64); szene.add(tunnel);

    const station = new THREE.Group(); station.userData.einzeln = true; szene.add(station);     // fährt mit `off`
    const ende = reihe(k, vorlagen.ende, [M4(HALB, 0, 0), M4(-HALB, 0, -18, PI)]); station.add(ende);
    const endFarben = {};
    ende.traverse(n => { if (n.isInstancedMesh && /^b_(pfeiler|wand)/.test(n.name)) endFarben[n.name.slice(0, 5)] = (endFarben[n.name.slice(0, 5)] || []).concat(n.material); });
    Object.values(vorlagen).forEach(v => v.removeFromParent());

    // ---- Schilder: Stationsname an den Gleiswänden, Ausgang, Uhren
    const flaeche = (b, h) => new THREE.PlaneGeometry(b, h);
    function schildTafel(b, h, pxB, pxH, lagen) {
        const c = document.createElement('canvas'); c.width = pxB; c.height = pxH;
        const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
        const n = new THREE.InstancedMesh(flaeche(b, h), new THREE.MeshBasicMaterial({ map: t }), lagen.length);
        lagen.forEach((m, i) => n.setMatrixAt(i, m)); n.frustumCulled = false; station.add(n);
        return { male(fn) { fn(c.getContext('2d'), pxB, pxH); t.needsUpdate = true; } };
    }
    const NAMEN_X = [-27, -15, -3, 9, 21, 33].map(x => x - 1.5);
    const namen = schildTafel(3.6, 0.6, 1536, 256, NAMEN_X.flatMap(x => [M4(x, 1.37, 2.285, PI), M4(-x, 1.37, -20.285, 0)]));
    const ausgang = schildTafel(3.0, 0.5, 1024, 170, [M4(34.4, 3.35, -9, -PI / 2), M4(-34.4, 3.35, -9, PI / 2)]);
    const rueck = new THREE.InstancedMesh(new THREE.BoxGeometry(0.06, 0.56, 3.06), new THREE.MeshBasicMaterial({ color: 0x23262c }), 2);
    [M4(34.45, 3.35, -9), M4(-34.45, 3.35, -9)].forEach((m, i) => rueck.setMatrixAt(i, m)); rueck.frustumCulled = false; station.add(rueck);
    const uhr = schildTafel(1.3, 0.36, 512, 142, [M4(35.94, 3.42, 0.2, -PI / 2), M4(-35.94, 3.42, -18.2, PI / 2)]);
    ausgang.male((c, w, h) => {
        c.fillStyle = '#1d4f9c'; c.fillRect(0, 0, w, h); c.fillStyle = '#fff'; c.textAlign = 'center'; c.textBaseline = 'middle';
        c.font = '800 88px Manrope, sans-serif'; c.fillText('↑  Выход в город', w / 2, h / 2 + 4);
    });
    let uhrAlt = -1, seitAbfahrt = 47;
    function maleUhr() {
        const d = new Date(), sek = Math.floor(seitAbfahrt); if (sek === uhrAlt) return; uhrAlt = sek;
        const zwei = (n) => String(n).padStart(2, '0');
        uhr.male((c, w, h) => {
            c.fillStyle = '#101010'; c.fillRect(0, 0, w, h); c.fillStyle = '#ffb52e'; c.font = '700 92px Consolas, monospace'; c.textAlign = 'center'; c.textBaseline = 'middle';
            c.fillText(`${zwei(d.getHours())}:${zwei(d.getMinutes())}`, w * 0.3, h / 2 + 4); c.fillStyle = '#7fdc6a'; c.font = '700 66px Consolas, monospace';
            c.fillText(`${Math.floor(sek / 60)}:${zwei(sek % 60)}`, w * 0.79, h / 2 + 6);
        });
    }

    // ---- Rolltreppen: Stufen und Handlauf laufen (hinauf, hinauf, hinunter)
    const STEIG = Math.tan(PI / 6), LAENGE = 11.6, ABST = 0.4, JE = Math.floor(LAENGE / ABST);
    const stufenNetz = new THREE.InstancedMesh(new THREE.BoxGeometry(ABST - 0.012, 0.5, 0.86), new THREE.MeshBasicMaterial({ color: 0xffffff }), JE * 6);
    stufenNetz.frustumCulled = false; station.add(stufenNetz);
    { const f = new THREE.Color(); for (let i = 0; i < JE * 6; i++) stufenNetz.setColorAt(i, f.set(i % 2 ? 0x55585d : 0x494c51)); }
    const TREPPEN = [[-10.43, 1], [-9.03, 1], [-7.63, -1]], mS = new THREE.Matrix4(), mE = [M4(HALB, 0, 0), M4(-HALB, 0, -18, PI)];
    let lauf = 0;
    function stelleStufen() {
        let i = 0;
        mE.forEach(E => TREPPEN.forEach(([z, r]) => {
            for (let j = 0; j < JE; j++) {
                const x = 0.4 + (((j * ABST + r * lauf) % LAENGE) + LAENGE) % LAENGE;
                stufenNetz.setMatrixAt(i++, mS.makeTranslation(x, Math.max(0, x - 1.5) * STEIG - 0.24, z).premultiply(E));
            }
        }));
        stufenNetz.instanceMatrix.needsUpdate = true;
    }
    stelleStufen();

    // ================================================================== Stationen: beim ersten Mal laden, dann behalten
    const gebaut = {};
    let hier = null;                                             // id der sichtbaren Station
    let off = 0;
    function baueStation(id) {
        if (gebaut[id]) return gebaut[id];
        const modell = stelleAuf(k, stationsDaten[id], texturen), name = 'st_' + id, vorlage = modell.gruppe(name);
        const g = reihe(k, vorlage, JOCHE.map(x => M4(x, 0, 0)));
        vorlage.removeFromParent();
        // Rundumbild abseits aufnehmen, während die Fahrt weitergeht
        const FERN = 4000; g.position.x = FERN; szene.add(g); g.updateMatrixWorld(true);
        modell.spiegelungen({ [name]: [FERN, 1.7, -9] }, { weit: 45, kasten: { [name]: [[FERN - HALB, -1.2, -20.3], [FERN + HALB, 4.9, 2.3]] } });
        g.position.x = 0; g.visible = false; station.add(g);
        return gebaut[id] = { g, kasten: modell.kasten(name) };
    }
    // Fehlt eine Station (Netz weg), sieht sie eben aus wie Охо́тный Ряд – die Fahrt geht weiter
    const lade = async (id) => {
        try { stationsDaten[id] = stationsDaten[id] || await ladeModelle(BASIS, ['st_' + id]); } catch (e) { console.error(e); gebaut[id] = gebaut.okhotny; }
        if (!tot) baueStation(id);
    };
    function setzeOff(x) {
        off = x; station.position.x = x;
        const t = gebaut[hier]; if (!t) return;
        t.kasten.rVon.value.x = x - HALB; t.kasten.rBis.value.x = x + HALB; t.kasten.rAuge.value.x = x;
    }
    function zeige(id) {
        if (hier && gebaut[hier]) gebaut[hier].g.visible = false;
        hier = id; baueStation(id).g.visible = true;
        const [name, , pfeiler, wand, linie] = STATIONEN[id];
        (endFarben.b_pfe || []).forEach(m => m.color.set(pfeiler)); (endFarben.b_wan || []).forEach(m => m.color.set(wand));
        namen.male((c, w, h) => {
            c.fillStyle = '#f7f5ef'; c.fillRect(0, 0, w, h); c.fillStyle = linie; c.fillRect(0, h - 34, w, 34);
            c.fillStyle = '#1b1d22'; c.textAlign = 'center'; c.textBaseline = 'middle'; let gr = 150;
            do { c.font = `800 ${gr}px Manrope, sans-serif`; gr -= 4; } while (c.measureText(name).width > w - 80);
            c.fillText(name, w / 2, (h - 34) / 2 + 6);
        });
        setzeOff(off); verteileLeute(id); wege();
    }

    // ================================================================== Menschen
    const M = mode(k);
    const { mensch } = leute(k);
    const LEUTE = [
        { x: -7.6, z: -3.3, ry: 0.2, frau: true, haar: 0x6b3a22, kleidung: [{ art: 'mantel', farbe: '#a8453e' }, { art: 'hose', farbe: '#2b2f3a' }, { art: 'stiefel', farbe: '#2a211d' }, { art: 'tasche', farbe: '#5a3b2a' }] },
        { x: 6.9, z: -3.2, ry: -0.3, haar: 0x2a1c14, kleidung: [{ art: 'jacke', farbe: '#3c5a78' }, { art: 'jeans', farbe: '#33445e' }, { art: 'schuhe', farbe: '#2a2320' }] },
        { x: 13.2, z: -8.0, ry: 2.2, frau: true, haar: 0xc9a066, brauen: '#a8824e', kleidung: [{ art: 'kleid', farbe: '#2f6b5e' }, { art: 'schal', farbe: '#e2c27a' }, { art: 'pumps', farbe: '#2a211d' }] },
        { x: -14.4, z: -9.8, ry: -1.0, haar: 0x55504a, kleidung: [{ art: 'mantel', farbe: '#4a4a4f' }, { art: 'hose', farbe: '#26282e' }, { art: 'muetze', farbe: '#2e2e33' }, { art: 'schuhe', farbe: '#1c1a19' }] },
        { x: 3.8, z: -14.7, ry: 2.9, frau: true, haar: 0x2a1c14, kleidung: [{ art: 'pulli', farbe: '#d9b13f' }, { art: 'rock', farbe: '#4a3a5e' }, { art: 'stiefel', farbe: '#33261f' }] },
        { x: -3.4, z: -14.6, ry: 3.4, haar: 0x6b4a2a, kleidung: [{ art: 'pulli', farbe: '#7a8a5c' }, { art: 'jeans', farbe: '#2d3b52' }, { art: 'schuhe', farbe: '#5a4636' }] },
    ].map(o => { const p = M.person({ ...o, x: 0, z: 0 }); p.g.removeFromParent(); station.add(p.g); return { ...p, o, box: q(0, 0, 0, 0.1, 0.1, 0.1) }; });
    let gedreht = false;                                         // nach dem Umsteigen steht alles um 180° gedreht
    const spiegle = (x, z) => (gedreht ? [-x, -18 - z] : [x, z]);
    function verteileLeute(id) {
        const nr = Object.keys(STATIONEN).indexOf(id);
        LEUTE.forEach((p, i) => {
            const da = !nr || (i + nr) % 3 !== 0, [x, z] = spiegle(p.o.x + (nr ? ((nr * 5 + i * 7) % 5 - 2) * 0.6 : 0), p.o.z);
            p.g.visible = da; p.g.position.set(x, 0, z); p.g.rotation.y = p.o.ry + (gedreht ? PI : 0);
            p.box.min.set(x - 0.3, da ? 0 : -500, z - 0.3); p.box.max.set(x + 0.3, da ? 1.8 : -499, z + 0.3);
            if (p.weg) { p.weg.x1 = da ? x - 0.22 : 1e6; p.weg.x2 = da ? x + 0.22 : 1e6 + 1; p.weg.z1 = z - 0.22; p.weg.z2 = z + 0.22; }
        });
    }
    // Fahrgäste sitzen in beiden Zügen: [Zug, x, Seite, Aussehen]
    const SITZENDE = [
        [0, -4.35, 1, { frau: true, oben: 0xb5523b, hose: 0x3a3f44, haar: 0xd9b46a, brauen: '#b8914e' }], [0, 1.25, 1, { oben: 0x5d7f96, hose: 0x2a2f38, haar: 0x2a2420, brauen: '#2a2420', hautFarbe: '#dcae8a', haut: 0xdcae8a }],
        [0, 5.65, -1, { frau: true, oben: 0x6d5a8c, hose: 0x24262c, haar: 0x4a2c1a }],
        [1, -5.1, 1, { oben: 0x4e6b4a, hose: 0x33363d, haar: 0x77706a, brauen: '#66605a' }], [1, 4.0, 1, { frau: true, oben: 0xd08a3e, hose: 0x2c3e50, haar: 0x33211a }],
    ];
    const gaeste = SITZENDE.map(([z, x, s, o]) => {
        const p = mensch({ ...o, x, z: s * 0.99, ry: s > 0 ? PI : 0, sitzt: true, beine: true, arme: 'vor' });
        p.g.removeFromParent(); (z ? B : A).g.add(p.g);
        return { x, s, zug: z ? B : A };
    });

    // ================================================================== Wege
    // Hindernisse, die es nur zeitweise gibt, liegen sonst weit weg (x = 1e6)
    function schaltbar(liste) {
        const h = liste.map(l => { const x = k.hindernis(...l); return { x, x1: x.x1, x2: x.x2 }; });
        return (an) => h.forEach(e => { e.x.x1 = an ? e.x1 : 1e6; e.x.x2 = an ? e.x2 : 1e6 + 1; });
    }
    const beide = (liste) => [liste, liste.map(([x1, z1, x2, z2]) => [-x1, -18 - z1, -x2, -18 - z2])];
    const ALLE_TUEREN = Array.from({ length: 12 }, (_, i) => (i - 5.5) * ABSCHNITT);
    const wandZug = [[-34.9, -1.55, -28.7, 3], [28.7, -1.55, 34.9, 3]], tuerZug = [];
    ALLE_TUEREN.forEach((d, i) => {
        tuerZug.push([d - 0.78, -1.42, d + 0.78, -1.2]);
        wandZug.push([d - 0.02, -0.02, d + 0.02, 0.02]);
        const bis = i < 11 ? d + ABSCHNITT - 0.75 : ENDE;
        wandZug.push([d + 0.75, -1.42, bis, -1.2]);
        if (!i) wandZug.push([-ENDE, -1.42, d - 0.75, -1.2]);
        [-1, 1].forEach(s => { wandZug.push([d + 0.9, s * 0.78, i < 11 ? d + ABSCHNITT - 0.9 : ENDE, s * 1.3]); if (!i) wandZug.push([-ENDE, s * 0.78, d - 0.9, s * 1.3]); });
    });
    const waende = beide(wandZug).map(schaltbar), tueren = beide(tuerZug).map(schaltbar);
    const PYLON = Array.from({ length: 13 }, (_, i) => -36 + 6 * i);
    const pylone = schaltbar([-6.0, -13.6].flatMap(z => PYLON.map(x => [Math.max(-36, x - 1.4), z, Math.min(36, x + 1.4), z + 1.6])));
    const saeulen = schaltbar([-5.2, -12.8].flatMap(z => JOCHE.flatMap(x => [-1.5, 1.5].map(d => [x + d - 0.42, z - 0.42, x + d + 0.42, z + 0.42]))));
    const baenke = schaltbar(JOCHE.flatMap(x => [[x + 1.69, -6.56, x + 2.97, -6.0], [x - 2.97, -12.0, x - 1.69, -11.44]]));
    LEUTE.forEach(p => { p.weg = k.hindernis(1e6, -1, 1e6 + 1, 0); });
    JOCHE.forEach(x => [-3.2, -9, -14.8].forEach(z => k.wegpunkt(x, z)));
    [[0, -0], [1, 1]].forEach(([b]) => {
        const p = (x, z) => (b ? k.wegpunkt(-x, -18 - z) : k.wegpunkt(x, z));
        TUEREN.forEach(d => { p(d, -2.2); p(d, -0.55); p(d, 0.55); });
        [-4.8, 0, 4.8].forEach(x => p(x, 0));
    });
    const steht = (zug, x) => zug.g.visible && Math.abs(x) < 0.01;
    let xA = 0, xB = 0, faehrt = false;                          // Lage der Züge auf ihrem Gleis (0 = hält), faehrt: Zug A mit Besucher unterwegs
    function wege() {
        const a = steht(A, xA), b = steht(B, xB);
        k.grenzen(-35.2, b && !faehrt ? -19.5 : -16.25, 35.2, a ? 1.5 : -1.75);
        if (faehrt) k.grenzen(-28.6, -1.2, 28.6, 1.5);
        waende[0](a); tueren[0](a && A.auf < 0.9); waende[1](b && !faehrt); tueren[1](b && !faehrt && B.auf < 0.9);
        const typ = STATIONEN[hier][1];
        pylone(!faehrt && typ === 'p'); saeulen(!faehrt && typ === 's'); baenke(!faehrt && ['okhotny', 'lubyanka', 'pobeda', 'universitet', 'teatralnaya'].includes(hier));
        flaechenStand();
    }

    // ================================================================== Klickflächen
    // Jede Fläche weiß, wann sie gilt; sonst liegt sie weit unter dem Boden.
    const gruppen = [];
    const TIEF = 5000;
    function gruppe(gilt) { const g = { gilt, boxen: [], an: true }; gruppen.push(g); return (b) => { g.boxen.push(b); return b; }; }
    function flaechenStand() {
        gruppen.forEach(g => { const an = !!g.gilt(); if (an === g.an) return; g.an = an; g.boxen.forEach(b => { b.min.y += an ? TIEF : -TIEF; b.max.y += an ? TIEF : -TIEF; }); });
    }
    const sp = (z, s) => (s ? -18 - z : z);
    const wort = (halter, id, von, ...b) => b.forEach(x => k.hotspot('hs-' + id, halter(q(...x)), von));
    const name = (halter, id, ...b) => b.forEach(x => k.zone(id, halter(q(...x))));

    // ---- Zug auf Gleis A
    const imZug = gruppe(() => steht(A, xA)), tuerZu = gruppe(() => steht(A, xA) && A.auf < 0.5), tuerAuf = gruppe(() => steht(A, xA) && A.auf >= 0.5);
    const VOR = [-2.4, -2.9], DRIN = [0, 0];
    TUEREN.concat(ALLE_TUEREN.filter(d => !TUEREN.includes(d))).forEach(d => {
        wort(tuerAuf, 'dver', VOR, [d - 1.49, 0, -1.43, d - 0.74, 1.98, -1.35], [d + 0.74, 0, -1.43, d + 1.49, 1.98, -1.35]);
        wort(tuerZu, 'dver', VOR, [d - 0.75, 0, -1.36, d + 0.75, 1.98, -1.25]);
        wort(imZug, 'dver', DRIN, [d - 0.75, 0, 1.25, d + 0.75, 1.98, 1.36]);
        name(imZug, 'porog', [d - 0.75, -0.04, -1.36, d + 0.75, 0.012, -1.02], [d - 0.75, -0.04, 1.02, d + 0.75, 0.012, 1.25]);
        [-1, 1].forEach(s => {
            wort(imZug, 'skhema', DRIN, [d - 0.62, 1.98, s * 1.03, d + 0.62, 2.19, s * 1.12]);
            [-1, 1].forEach(v => {
                wort(imZug, 'okno', DRIN, [d + v * 0.97, 0.92, s * 1.22, d + v * 2.35, 1.97, s * 1.37]);
                wort(imZug, 'sidenye', DRIN, [d + v * 0.98, 0.33, s * 0.78, d + v * 2.4, 0.91, s * 1.22]);
                wort(imZug, 'poruchen', DRIN, [d + v * 0.93 - 0.022, 0, s * 0.8 - 0.022, d + v * 0.93 + 0.022, 2.08, s * 0.8 + 0.022]);
                name(imZug, 'peregorodka', [d + v * 0.915, 0, s * 0.82, d + v * 0.945, 0.86, s * 1.24]);
                [1.0, 1.6, 2.2].forEach(x => name(imZug, 'petlya', [d + v * x - 0.06, 1.74, s * 0.42 - 0.03, d + v * x + 0.06, 1.94, s * 0.42 + 0.03]));
            });
        });
        wort(imZug, 'poruchen', DRIN, [d - 0.025, 0, -0.025, d + 0.025, 2.17, 0.025]);
        wort(imZug, 'vagon', VOR, [d + 0.75, -0.32, -1.37, d + 4.05, 0.9, -1.33]);
    });
    wort(imZug, 'vagon', VOR, [-ENDE, 1.99, -1.37, ENDE, 2.34, -1.33], [-ENDE, -0.32, -1.37, -27.15, 0.9, -1.33], [-ENDE, -0.32, -1.37, ENDE, -0.04, -1.33]);
    [-1, 1].forEach(s => {
        wort(imZug, 'poruchen', DRIN, [-ENDE, 1.955, s * 0.42 - 0.025, ENDE, 2.005, s * 0.42 + 0.025]);
        name(imZug, 'svet', [-ENDE, 2.15, s * 0.62 - 0.11, ENDE, 2.21, s * 0.62 + 0.11]);
        name(imZug, 'stena', [-ENDE, 1.97, s * 1.1, ENDE, 2.21, s * 1.26]);
        ALLE_TUEREN.forEach(d => name(imZug, 'stena', ...[-1, 1].flatMap(v => [[d + v * 0.76, 0, s * 1.23, d + v * 2.4, 0.92, s * 1.3], [d + v * 0.76, 0.9, s * 1.25, d + v * 2.4, 1.98, s * 1.32]])));
    });
    name(imZug, 'ventilyatsiya', [-ENDE, 2.15, -0.21, ENDE, 2.21, 0.21]);
    name(imZug, 'potolok', [-ENDE, 2.2, -1.2, ENDE, 2.26, 1.2]);
    name(imZug, 'krysha', [-ENDE, 2.34, -1.36, ENDE, 2.64, 1.36]);
    name(imZug, 'kabina', [ENDE - 0.12, 0, -1.24, ENDE, 2.2, 1.24], [-ENDE, 0, -1.24, -ENDE + 0.12, 2.2, 1.24]);
    wort(imZug, 'poezd', [30.5, -3.4], [ENDE, -0.75, -1.37, ENDE + 1.6, 2.6, 1.37], [-ENDE - 1.6, -0.75, -1.37, -ENDE, 2.6, 1.37]);
    [-1, 1].forEach(v => name(imZug, 'fary', [v * (ENDE + 1.38), 0.42, -1.1, v * (ENDE + 1.68), 0.68, -0.62], [v * (ENDE + 1.38), 0.42, 0.62, v * (ENDE + 1.68), 0.68, 1.1]));
    gaeste.forEach(p => wort(gruppe(() => steht(A, xA) && p.zug === A), 'passazhir', DRIN, [p.x - 0.2, 0.45, p.s * 0.82, p.x + 0.2, 1.36, p.s * 1.12], [p.x - 0.14, 0, p.s * 0.42, p.x + 0.14, 0.56, p.s * 0.84]));

    // ---- Station (nur, solange sie steht)
    const inSt = gruppe(() => !faehrt && !off), inOkh = gruppe(() => !faehrt && !off && ['okhotny', 'universitet', 'teatralnaya'].includes(hier)),
        inTeatr = gruppe(() => !faehrt && !off && hier === 'teatralnaya'), inBruecke = gruppe(() => !faehrt && !off && hier === 'vorobyovy'), gleisB = gruppe(() => !faehrt && !off && !steht(B, xB));
    LEUTE.forEach(p => { k.hotspot('hs-passazhir', p.box, null); });
    k.beweglich('hs-passazhir');
    NAMEN_X.forEach(x => wort(inSt, 'nazvanie', null, [x - 1.8, 1.07, 2.24, x + 1.8, 1.67, 2.3], [-x - 1.8, 1.07, -20.3, -x + 1.8, 1.67, -20.24]));
    const bogen = (z1, z2, scheitel) => Array.from({ length: 8 }, (_, i) => {
        const p = (t) => [(z1 + z2) / 2 - (z2 - z1) / 2 * Math.cos(PI * t), 2.9 + (scheitel - 2.9) * Math.sin(PI * t)], [a, b] = [p(i / 8), p((i + 1) / 8)];
        return [-HALB, Math.min(a[1], b[1]) - 0.02, a[0], HALB, Math.max(a[1], b[1]) + 0.12, b[0]];
    });
    name(inSt, 'potolok', ...bogen(-12, -6, 5.0), ...bogen(-4.4, 2.3, 4.4), ...bogen(-20.3, -13.6, 4.4));
    [0, 1].forEach(s => {
        name(inSt, 'stena', [-HALB, -1.15, sp(2.29, s), HALB, 2.92, sp(2.4, s)]);
        const e = s ? -1 : 1;
        wort(inSt, 'tonnel', [e * 31, sp(-3.4, s)], [e * HALB, -1.15, sp(-1.45, s), e * (HALB + 1), 3.1, sp(2.0, s)]);
        name(inSt, 'stena', [e * (HALB - 0.02), 0, sp(-6, s), e * (HALB + 0.1), 4.4, sp(-1.5, s)], [-e * (HALB - 0.02), 0, sp(-6, s), -e * (HALB + 0.1), 4.4, sp(-1.5, s)]);
        wort(inSt, 'tonnel', null, [-e * HALB, -1.15, sp(-2.0, s), -e * (HALB + 1), 3.1, sp(1.45, s)]);
        [-1, 1].forEach(v => name(inSt, 'stena', [v * (HALB + 1.02), -1.15, sp(-2.2, s), v * (HALB + 1.2), 3.2, sp(2.4, s)]));     // hinter den Tunnelmündungen: kein Spalt ins Leere
        name(inSt, 'stena', [HALB - 0.02, 3.1, sp(-1.5, s), HALB + 0.1, 4.4, sp(2.3, s)], [-HALB + 0.02, 3.1, sp(-1.5, s), -HALB - 0.1, 4.4, sp(2.3, s)]);
        wort(inSt, 'chasy', [e * 31, sp(-3.4, s)], [e * (HALB - 0.12), 3.23, sp(-0.47, s), e * (HALB - 0.02), 3.61, sp(0.87, s)]);
        const am = [e * 32.4, -9];
        wort(inSt, 'vykhod', [e * 29.5, -9], [e * 34.38, 3.08, -10.52, e * 34.5, 3.62, -7.48]);
        // Rolltreppen: Treppenkörper in Stücken, dahinter der Schacht
        for (let i = 0; i < 9; i++) wort(inSt, 'eskalator', am, [e * (HALB + 0.35 + i * 1.3), Math.max(0, i * 1.3 - 1.2) * STEIG - 0.4, -11.4, e * (HALB + 0.35 + (i + 1) * 1.3), Math.max(0, i * 1.3 - 0.4) * STEIG + 0.88, -6.6]);
        [2.4, 5.0].forEach(x => [-9.73, -8.33].forEach(z => wort(inSt, 'lampa', am, [e * (HALB + x - 0.17), 0.86 + (x - 1.5) * STEIG, sp(z, s) - 0.17, e * (HALB + x + 0.17), 1.75 + (x - 1.5) * STEIG, sp(z, s) + 0.17])));
        name(inSt, 'stena', [e * HALB, 0, -12, e * (HALB + 0.2), 5.6, -11.4], [e * HALB, 0, -6.6, e * (HALB + 0.2), 5.6, -6], [e * HALB, 0, -11.5, e * (HALB + 12), 12, -11.4], [e * HALB, 0, -6.6, e * (HALB + 12), 12, -6.5],
            [e * (HALB + 11.9), 0, -12, e * (HALB + 12.2), 12, -6]);
        name(inSt, 'potolok', [e * HALB, 4.3, -11.4, e * (HALB + 0.3), 5.6, -6.6], ...[0, 1, 2, 3, 4].map(i => [e * (HALB + i * 2.4), 4.35 + Math.max(0, i * 2.4 - 1.4) * STEIG, -11.4, e * (HALB + (i + 1) * 2.4), 4.6 + ((i + 1) * 2.4 - 1.4) * STEIG, -6.6]));
    });
    // Gleis B liegt frei: Schienen, Schwellen, Stromschiene
    wort(gleisB, 'relsy', [3, -14.9], [-HALB, -1.08, -17.3, HALB, -0.9, -17.18], [-HALB, -1.08, -18.82, HALB, -0.9, -18.7]);
    name(gleisB, 'kontaktny_rels', [-HALB, -0.97, -19.58, HALB, -0.83, -19.4]);
    name(gleisB, 'shpaly', [-HALB, -1.25, -20.3, HALB, -1.06, -16.5]);
    name(gleisB, 'kray', [-HALB, -1.15, -16.52, HALB, 0, -16.3]);
    // Охо́тный Ряд: Pfeiler, Bögen, Bänke, Lampen
    [0, 1].forEach(s => {
        const [z1, z2] = [sp(-4.4, s), sp(-6.0, s)];
        PYLON.forEach(x => name(inOkh, 'pilon', [Math.max(-HALB, x - 1.4), 0, z1, Math.min(HALB, x + 1.4), 2.72, z2]));
        JOCHE.forEach(x => name(inOkh, 'arka', [x - 1.6, 2.42, z1, x + 1.6, 2.72, z2], [x - 1.6, 2.1, z1, x - 1.2, 2.42, z2], [x + 1.2, 2.1, z1, x + 1.6, 2.42, z2]));
        name(inOkh, 'karniz', [-HALB, 2.72, z1 + (s ? -0.08 : 0.08), HALB, 2.92, z2 + (s ? 0.08 : -0.08)]);
        JOCHE.forEach(x => wort(inOkh, 'lampa', null, [x - 0.21, 3.29, sp(-2.9, s) - 0.21, x + 0.21, 3.75, sp(-2.9, s) + 0.21]));
    });
    JOCHE.forEach(x => {
        wort(inOkh, 'skameyka', null, [x + 1.69, 0, -6.57, x + 2.97, 0.46, -6.08], [x - 2.97, 0, -11.92, x - 1.69, 0.46, -11.43]);
        wort(inOkh, 'lampa', null, [x - 0.26, 3.49, -9.26, x + 0.26, 4.05, -8.74]);
    });
    // Театра́льная: Porzellanfiguren über den Bögen · Воробьёвы го́ры: Säulen und Fenster zum Fluss
    // Die erste Fläche trägt den Pfeil beim Hinführen (plan.ansicht), deshalb die Joche von der Mitte aus
    const NAH = [...JOCHE].sort((a, b) => Math.abs(a + 3) - Math.abs(b + 3));
    [-0.72, 0.72, -2.2, 2.2].forEach(d => NAH.forEach(x => [-6.3, -11.84].forEach(z => name(inTeatr, 'figura', [x + d - 0.22, 2.96, z, x + d + 0.22, 3.75, z + 0.14]))));
    NAH.forEach(x => [-5.2, -12.8].forEach(z => [-1.5, 1.5].forEach(d => name(inBruecke, 'kolonna', [x + d - 0.38, 0, z - 0.38, x + d + 0.38, 2.6, z + 0.38]))));
    NAH.forEach(x => [-2.05, 0.05].forEach(d => [1, 0].forEach(s => {
        wort(inBruecke, 'okno', null, [x + d, 2.2, sp(2.22, s), x + d + 2, 2.8, sp(2.29, s)]);
        name(inBruecke, 'reka', [x + d, 1.82, sp(2.22, s), x + d + 2, 2.19, sp(2.29, s)]);
    })));
    const boden = (x, z) => {
        if (z > -1.5 || z < -16.5) return faehrt || steht(z > -1.5 ? A : B, z > -1.5 ? xA : xB) ? 'pol' : null;
        const t = z > -9 ? z : -18 - z;                          // Abstand von der Bahnsteigkante, für beide Seiten gleich
        if (t > -2.05) return 'kray';
        if (t > -2.35) return 'liniya';
        return t > -6.55 ? 'platforma' : 'pol';
    };

    // ================================================================== Bewegung
    let v = 0, weg = 0, bremst = false, tempoZiel = 0, tot = false, wo = null;    // weg = gefahrene Meter (für die Lage der Tunnelstücke), wo = Stand des Besuchers
    const VMAX = 16, WERTE = { an: 2.0, brems: 1.7 };
    const wartende = [];                                         // { wenn(), dann } – von der Bildschleife geprüft
    const bis = (wenn) => new Promise(dann => wartende.push({ wenn, dann }));
    const pause = (s) => { let t = 0; return bis((dt) => (t += dt) >= s); };

    const lagen = [];
    function stelleTunnel() {
        lagen.length = 0;
        const phase = ((off % 6) + 6) % 6, sicht = station.visible;
        for (let i = -11; i <= 13; i++) {
            const x = i * 6 + 3 + phase;
            if (sicht && x > off - HALB && x < off + HALB) continue;
            lagen.push(M4(x, 0, 0)); if (sicht && !faehrt) lagen.push(M4(x, 0, -18, PI));
        }
        tunnel.userData.setzeLagen(lagen);
    }
    function lageZug(zug, gleis, x) { zug.g.position.set(gleis ? -x : x, 0, gleis ? -18 : 0); zug.g.rotation.y = gleis ? PI : 0; }

    function tuerBewegung(zug, auf) {
        ton.tuer();
        const von = Math.max(0, zug.auf), id = lauf_id; let t = 0;
        return new Promise(fertig => k.bewege((dt) => {
            if (id !== lauf_id) { fertig(); return false; }          // inzwischen woanders (Stufe gewechselt, gesprungen)
            t = Math.min(1, t + dt / 1.5); const e = t * t * (3 - 2 * t);
            zug.tuer(auf ? von + (1 - von) * e : von * (1 - e));
            if (t < 1 && !tot) return true;
            zug.tuer(auf ? 1 : 0); wege(); fertig(); return false;
        }));
    }
    const imInneren = (p) => (Math.abs(p.x) > ENDE ? null : p.z > -1.3 && steht(A, xA) ? 'A' : p.z < -16.7 && steht(B, xB) ? 'B' : null);
    const drin = () => (wo ? imInneren(wo) : null);

    // Große Knöpfe unten im Raum, wie „Einsteigen“ am Bahnhof
    const knopfleiste = document.createElement('div');
    knopfleiste.className = 'metro-knoepfe'; k.huelle.appendChild(knopfleiste);
    function knoepfe(liste) {
        knopfleiste.innerHTML = '';
        (liste || []).forEach(l => {
            const b = document.createElement('button');
            b.type = 'button'; b.className = 'metro-knopf' + (l.haupt ? ' haupt' : ''); b.innerHTML = l.text; b.title = l.titel || '';
            b.addEventListener('click', () => { b.blur(); l.tat(); }); knopfleiste.appendChild(b);
        });
    }
    // Beim Entdecken: zur Stufe „Fahren“; wer schon im Wagen steht, fährt gleich ab
    const losfahren = [{ text: '🚇 Losfahren – <span class="ru">пое́хали!</span>', titel: 'Mit der Metro fahren', haupt: true, tat: () => {
        const b = document.querySelector('.stufen button[data-stufe="fahrt"]'); if (!b) return;
        k.G.metroLos = !!drin(); b.click();
    } }];

    let lauf_id = 0;                                             // zählt mit jedem Sprung: ältere Bewegungen brechen ab
    // Der Tunnel-Vorhang: kurz schwarz (Ortswechsel ohne Fahrt)
    const vorhang = document.createElement('div');
    vorhang.className = 'metro-vorhang'; k.huelle.appendChild(vorhang);
    const blende = (an) => { vorhang.classList.toggle('zu', an); return new Promise(r => setTimeout(r, 380)); };

    function ruhe() { v = 0; faehrt = false; bremst = false; tempoZiel = 0; station.visible = true; setzeOff(0); }
    // Grundstellung für „Entdecken“ und „Hören“: Охо́тный Ряд, der Zug steht mit offenen Türen da
    function grundstellung(id = 'okhotny', zugDa = true) {
        lauf_id++; ruhe(); gedreht = false; wartende.length = 0;
        A.g.visible = zugDa; B.g.visible = false; xA = xB = 0; lageZug(A, 0, 0); lageZug(B, 1, 0); A.tuer(zugDa ? 1 : 0); B.tuer(0);
        zeige(id); stelleTunnel(); k.fordere(3);
    }

    // Umsteigen: der Besucher sitzt in Zug B – die ganze Welt um (0, −9) drehen
    function drehe() {
        [A, B] = [B, A]; [xA, xB] = [xB, xA]; gedreht = !gedreht;
        lageZug(A, 0, xA); lageZug(B, 1, xB); verteileLeute(hier);
        k.geheZu({ x: -wo.x, z: -18 - wo.z, dreh: wo.dreh + PI, neig: wo.neig }, true);
        wege();
    }

    const befehle = {
        async stelle({ st, zug = false }) {                      // Ortswechsel zu Fuß (Übergang): schwarz, neue Station, man steht auf dem Bahnsteig
            durchsageWeg();                                     // die Durchsage der alten Station gilt nicht mehr
            await Promise.all([blende(true), lade(st)]); if (tot) return;
            grundstellung(st, zug); k.geheZu(zug ? { x: -2.4, z: -3.9, dreh: PI + 0.18, neig: -0.03 } : { x: -3, z: -7.6, dreh: PI + 0.5, neig: 0.02 }, true);
            await pause(0.15); await blende(false);
        },
        async kommt({ gleis = 'A' }) {
            const b = gleis === 'B' ? 1 : 0, zug = b ? B : A, id = lauf_id; let x = -135, t = 0;
            zug.tuer(0); zug.g.visible = true; seitAbfahrt = Math.max(seitAbfahrt, 95);
            if (b) xB = x; else xA = x; lageZug(zug, b, x); wege();
            await new Promise(fertig => k.bewege((dt) => {
                if (tot || id !== lauf_id) { fertig(); return false; }
                const tempo = Math.min(14, Math.sqrt(2 * 1.5 * Math.max(0, -x)) + 0.05); t += dt;
                x = Math.min(0, x + tempo * dt); if (x > -0.02) x = 0;
                if (b) xB = x; else xA = x; lageZug(zug, b, x); ton.tempo(tempo / VMAX, false);
                if (x < 0) return true;
                ton.tempo(0, false); fertig(); return false;
            }));
            if (tot || id !== lauf_id) return;
            wege(); await pause(0.4); await tuerBewegung(zug, true);
        },
        async weg() {                                            // Zug A fährt ohne uns weiter
            if (!A.g.visible) return;
            const id = lauf_id; ton.signal(); await pause(0.7); await tuerBewegung(A, false); let x = 0.02, tempo = 0;
            xA = x; wege(); seitAbfahrt = 0;
            await new Promise(fertig => k.bewege((dt) => {
                if (tot || id !== lauf_id) { fertig(); return false; }
                tempo = Math.min(14, tempo + 1.8 * dt); x += tempo * dt; xA = x; lageZug(A, 0, x); ton.tempo(tempo / VMAX, false);
                if (x < 140) return true;
                A.g.visible = false; ton.tempo(0, false); wege(); fertig(); return false;
            }));
        },
        async rein({ gleis = 'A' } = {}) {                       // hineingehen und stehen bleiben, Blick aus dem Fenster in Fahrtrichtung
            const b = gleis === 'B', tuerX = TUEREN.map(x => (b ? -x : x)).sort((p, r) => Math.abs(p - wo.x) - Math.abs(r - wo.x))[0];
            const x = tuerX + (tuerX > 0 ? -1.25 : 1.25);
            k.geheZu({ x, z: b ? -18 : 0, dreh: (b ? PI : 0) - 0.75, neig: 0 });
            let t = 0; await bis((dt) => drin() === gleis && Math.hypot(wo.x - x, wo.z - (b ? -18 : 0)) < 0.25 || (t += dt) > 14);
            if (drin() !== gleis && !tot) { k.geheZu({ x, z: b ? -18 : 0, dreh: (b ? PI : 0) - 0.75, neig: 0 }, true); await pause(0.1); }
        },
        async raus() {
            const d = TUEREN.slice().sort((p, r) => Math.abs(p - wo.x) - Math.abs(r - wo.x))[0], joch = JOCHE.slice().sort((p, r) => Math.abs(p - d) - Math.abs(r - d))[0];
            k.geheZu({ x: joch, z: -8.2, dreh: 0.9, neig: 0.08 });
            let t = 0; await bis((dt) => wo.z < -7 || (t += dt) > 14);
        },
        async ab() {                                             // Türen zu und los; sitzt man in Zug B, wird vorher unbemerkt gedreht
            const id = lauf_id, zug = drin() === 'B' ? B : A;
            ton.signal(); await pause(0.7); await tuerBewegung(zug, false); if (tot || id !== lauf_id) return;
            if (zug === B) drehe();
            B.g.visible = false; faehrt = true; tempoZiel = VMAX; weg = 0; wege();
            await pause(1.2);
        },
        async halt({ st }) {                                     // nächste Station laden, im Tunnel vor den Zug setzen, bremsen, Türen auf
            const id = lauf_id;
            await lade(st); await bis(() => off < -112 || id !== lauf_id); if (tot || id !== lauf_id) return;
            zeige(st); setzeOff(114 + (((off % 6) + 6) % 6)); station.visible = true; bremst = true;
            await bis(() => !bremst || id !== lauf_id); if (tot || id !== lauf_id) return;
            await pause(0.3); await tuerBewegung(A, true);
        },
        async sprung({ st }) {                                   // „Schneller ankommen“ und die Strecke zwischen zwei entfernten Stationen
            const war = faehrt;
            await Promise.all([blende(true), lade(st)]); if (tot) return;
            const inB = drin() === 'B'; lauf_id++; wartende.length = 0; ruhe(); if (inB) drehe();
            A.g.visible = true; B.g.visible = false; xA = 0; lageZug(A, 0, 0); A.tuer(1); zeige(st); stelleTunnel();
            if (!drin() || war) k.geheZu({ x: -1.15, z: 0, dreh: -0.75, neig: 0 }, true);
            ton.tempo(0, true); await pause(0.2); await blende(false);
        },
        async plan(d) { (d.zug === 'B' ? B : A).male((c, w, h) => maleLinie(c, w, h, d)); },
    };

    k.bewege((dt, zeit) => {
        if (tot) return false;
        if (faehrt) {
            let zielV = tempoZiel;
            if (bremst) zielV = Math.min(VMAX, Math.sqrt(2 * WERTE.brems * Math.max(0, off)) + 0.04);
            v += Math.max(-4 * dt, Math.min(WERTE.an * dt, zielV - v));
            const ds = v * dt; weg += ds; setzeOff(off - ds);
            if (bremst && off < 0.03) { setzeOff(0); v = 0; bremst = false; faehrt = false; seitAbfahrt = 20; wege(); }
            else if (!bremst && station.visible && off < -100) station.visible = false;
            if (!bremst && off < -606) off += 480;               // Lage nur modulo 6 wichtig, solange keine Station zu sehen ist
            stelleTunnel(); ton.tempo(v / VMAX, true);
        }
        seitAbfahrt += dt;
        if (station.visible && !faehrt && wo && Math.abs(wo.x) > 6) { lauf += dt * 0.75; stelleStufen(); }
        if (station.visible && !faehrt) maleUhr();
        for (let i = wartende.length - 1; i >= 0; i--) { const w = wartende[i]; if (w.wenn(dt)) { wartende.splice(i, 1); w.dann(); } }
        return true;
    });

    // Grundplan auf den Bildschirmen, solange keine Fahrt läuft
    const ruhigerPlan = (c, w, h) => maleLinie(c, w, h, { halte: ['Охотный Ряд', 'Лубянка', 'Чистые пруды', 'Красные Ворота', 'Комсомольская'].map(ru => ({ ru, farbe: '#e42313' })), hier: 0, naechste: 1, zeile: 'Следующая станция: Лубянка' });
    // ------------------------------------------------------------------ Durchsagen auf dem Bahnsteig (Gong, Stimme, antippbarer Text)
    // Texte: inhalt.durchsagen (werkzeuge/metro/durchsagen.py). Zuerst die der Station, dann allgemeine; nur wenn gerade niemand spricht.
    // Beim Fahren nur, solange man auf dem Bahnsteig steht; wer aussteigt, hört nach kurzer Zeit eine.
    const DS = k.G.durchsage, ansagen = (k.inhalt && k.inhalt.durchsagen && k.inhalt.durchsagen.ansagen) || [];
    const lautband = DS && ansagen.length ? DS.band(k.huelle) : null;
    let stufeJetzt = '', spricht = false, reihum = [], naechste = performance.now() + 5000, zuletztSt = null, warDrin = false;
    if (window.Lautsprecher && Stimmen.darfTon()) Lautsprecher.bereit();      // Klangkette wecken, bevor die erste Ansage kommt
    if (lautband) lautband.beiZu = () => { naechste = performance.now() + 60000; };
    const hoerbar = () => station.visible && !faehrt && (stufeJetzt === 'entdecken' || (stufeJetzt === 'fahrt' && !drin()));
    function durchsageWeg() {
        if (!lautband || !(lautband.offen || spricht)) return;
        if (spricht) { DS.abbrechen(); Stimmen.stop(); }
        naechste = performance.now() + 12000;
        lautband.weg();
    }
    async function durchsage() {
        let a = zuletztSt !== hier && ansagen.find(x => x.st === hier);
        zuletztSt = hier;
        if (!a) { if (!reihum.length) reihum = k.G.mischen(ansagen.filter(x => !x.st)); a = reihum.shift(); }
        spricht = true;
        const ok = await DS.spiele(a, lautband, { halle: true });
        spricht = false;
        if (!ok) return;                                         // unterbrochen: durchsageWeg() oder stufe() haben die Uhr schon gestellt
        naechste = performance.now() + 20000 + Math.random() * 15000;
        if (lautband.offen) lautband.spaeterWeg(9000);
    }
    const uhrDurchsage = lautband && setInterval(() => {
        const d = !!drin();
        if (warDrin && !d) naechste = Math.min(naechste, performance.now() + 2500);
        warDrin = d;
        if (stufeJetzt === 'fahrt' && d && lautband.offen) durchsageWeg();
        if (spricht || document.hidden || !hoerbar() || performance.now() < naechste || Stimmen.ruhe() < 900 || !Stimmen.darfTon()) return;
        durchsage();
    }, 400);

    const start = { x: -9, z: -8.6, dreh: PI + 0.72, neig: 0.02 };
    grundstellung();
    A.male(ruhigerPlan); B.male(ruhigerPlan);

    // Manches gibt es nur auf bestimmten Stationen: beim Hinführen fährt man zuerst dorthin
    const PYLONSTATIONEN = ['okhotny', 'universitet', 'teatralnaya'];
    const NUR_AUF = { kolonna: ['vorobyovy'], reka: ['vorobyovy'], figura: ['teatralnaya'], pilon: PYLONSTATIONEN, arka: PYLONSTATIONEN, karniz: PYLONSTATIONEN, skameyka: PYLONSTATIONEN };
    const vorFuehren = (id) => {
        const wo_ = NUR_AUF[String(id).replace(/^hs-/, '')];
        return wo_ && !faehrt && !wo_.includes(hier) ? befehle.stelle({ st: wo_[0], zug: A.g.visible }) : null;
    };
    const ansicht = {
        figura: { x: -3.72, z: -9, auf: { x: -3.72, y: 3.35, z: -6.23 } },
        kolonna: { x: -4.5, z: -9, auf: { x: -4.5, y: 1.3, z: -5.2 } },
        reka: { x: -2.6, z: -14.6, auf: { x: -3.4, y: 2.0, z: -20.22 } },
    };

    return {
        ansicht, vorFuehren,
        start, umgebungVon: [0, 1.8, -9], umgebungStaerke: 0.55,
        boden, bodenNurInnen: true,
        orteHilfe: 'oben den <strong>Platz</strong> wählen',
        orte: [
            { ru: 'Платфо́рма', de: 'Bahnsteig', x: -3, z: -3.4, dreh: PI + 0.7, neig: -0.02 },
            { ru: 'Ваго́н', de: 'im Wagen', x: 0, z: 0, dreh: -PI / 2, neig: -0.05 },
            { ru: 'Зал', de: 'Mittelhalle', x: -9, z: -9, dreh: -PI / 2, neig: 0.05 },
            { ru: 'Эскала́тор', de: 'Rolltreppe und Ausgang', x: 30.5, z: -9, dreh: -PI / 2, neig: 0.08 },
            { ru: 'Второ́й путь', de: 'das andere Gleis', x: 3, z: -14.6, dreh: 0.5, neig: -0.3 },
        ],
        stufen: { entdecken: start, hoeren: start, fahrt: { x: -2.4, z: -3.9, dreh: PI + 0.18, neig: -0.03 } },
        stufe(n) { durchsageWeg(); stufeJetzt = n; zuletztSt = null; naechste = performance.now() + (n === 'fahrt' ? 1500 : 6000); vorhang.classList.remove('zu'); grundstellung(); A.male(ruhigerPlan); ton.tempo(0, false); k.geheZu(this.stufen[n] || start, true); knoepfe(n === 'entdecken' ? losfahren : null); },
        figuren: {},
        aktion(n, d) { if (n === 'drin') return drin(); if (n === 'knoepfe') return knoepfe(d); if (n === 'still') return durchsageWeg(); if (n === 'stand') return { off, v, hier, faehrt, bremst, gedreht, xA, xB, auf: A.auf }; return befehle[n] ? befehle[n](d || {}) : undefined; },
        jedesBild(dt, zeit, s) {
            wo = s;
            if (faehrt && v > 0.5) {                             // der Wagen schwankt leicht
                const a = v / VMAX;
                k.kamera.position.y += Math.sin(zeit * 11) * 0.003 * a; k.kamera.rotation.z = Math.sin(zeit * 2.3) * 0.0035 * a; k.kamera.updateMatrixWorld();
            } else k.kamera.rotation.z = 0;
        },
        fertig() {
            grund.spiegelungen({ m_wagen: [1.2, 1.25, 0], m_kopf: [ENDE + 3, 1.4, -2.6], m_tunnel: [0, 1.4, 0], m_ende: [33, 1.8, -9] }, { weit: 45, kasten: { m_wagen: [[-ENDE, 0, -1.24], [ENDE, 2.2, 1.24]] } });
            k.fordere(3);
        },
        ende() { tot = true; clearInterval(uhrDurchsage); durchsageWeg(); if (lautband) lautband.ende(); knopfleiste.remove(); ton.ende(); A.entsorge(); B.entsorge(); wartende.splice(0).forEach(w => w.dann()); },
        pruefPunkte() {
            const p = [];
            const dazu = (was, soll, x, y, z, r = 0.12) => p.push({ was, soll, x, y, z, r });
            TUEREN.forEach(d => {
                [-1, 1].forEach(s => {
                    dazu('Bildschirm', 'hs-skhema', d, 2.08, s * 1.07); dazu('Türstange', 'hs-poruchen', d + 0.93, 1.3, s * 0.8, 0.05);
                    dazu('Schlaufe', 'petlya', d + 1.6, 1.79, s * 0.42, 0.05); dazu('Trennwand', 'peregorodka', d + 0.93, 0.5, s * 1.0, 0.05);
                    [1.2, 1.7, 2.1].forEach(x => { dazu('Sitz', 'hs-sidenye', d + x, 0.47, s * 0.95); dazu('Lehne', 'hs-sidenye', d + x, 0.7, s * 1.17); });
                });
                dazu('Tür innen', 'hs-dver', d + 0.3, 0.4, 1.29); dazu('Tür außen', 'hs-dver', d + 1.1, 0.4, -1.39); dazu('Stange', 'hs-poruchen', d, 1.2, 0, 0.05);
                dazu('Seitenwand', 'hs-vagon', d + 1.7, 0.5, -1.35); dazu('Lüftung', 'ventilyatsiya', d + 1, 2.17, 0); dazu('Lampe Wagen', 'svet', d, 2.17, 0.62);
            });
            JOCHE.forEach(x => {
                dazu('Kugellampe', 'hs-lampa', x, 3.75, -9, 0.3); dazu('Kugellampe Seite', 'hs-lampa', x, 3.5, -2.9, 0.25); dazu('Bank', 'hs-skameyka', x + 2.33, 0.44, -6.33); dazu('Bank', 'hs-skameyka', x - 2.33, 0.44, -11.67);
                dazu('Pfeiler', 'pilon', x + 2.4, 1.5, -4.4); dazu('Pfeiler', 'pilon', x + 2.4, 1.5, -6); dazu('Pfeiler innen', 'pilon', x + 1.6, 1.2, -5.2); dazu('Bogen', 'arka', x, 2.7, -5.2);
                dazu('Schiene', 'hs-relsy', x, -0.93, -17.24, 0.1); dazu('Schwelle', 'shpaly', x + 0.375, -1.07, -18, 0.12); dazu('Stromschiene', 'kontaktny_rels', x, -0.86, -19.48);
                dazu('Gewölbe', 'potolok', x + 1.5, 4.3, -11.0, 0.3); dazu('Gleiswand', 'stena', x, 2.2, -20.3);
            });
            NAMEN_X.forEach(x => dazu('Stationsname', 'hs-nazvanie', -x, 1.37, -20.28));
            dazu('Ausgang', 'hs-vykhod', 34.4, 3.35, -9); dazu('Uhr', 'hs-chasy', 35.94, 3.42, 0.2); dazu('Uhr', 'hs-chasy', -35.94, 3.42, -18.2);
            LEUTE.forEach(l => dazu('Fahrgast', 'hs-passazhir', l.g.position.x, 1.1, l.g.position.z, 0.3));
            return p;
        },
    };
}
