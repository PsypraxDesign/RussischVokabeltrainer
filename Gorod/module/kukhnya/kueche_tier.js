// Küche in 3D – Kater Рыжик (schläft, atmet, Schwanzspitze), tickende Wanduhr, Küchenwecker mit Anzeige, Gäste am Tisch,
// gedeckter Tisch (Stufe „stol“). Wird von kueche_bau.js zusammengesetzt.
import { F, H, TISCH, PLATZ } from './kueche_masse.js';
import { sammler } from './kueche_sammler.js';
import { MODELL } from './kueche_geraete.js';
import { leute } from '/static/raum3d_leute.js';

export function tiere(B, M) {
    const { k, THREE, S, zone, hs } = B;
    const q = k.quader;
    const aus = {};

    // ============================================================ Kater Рыжик: schläft auf einem Kissen am Westfenster-Stuhl
    const KX = 2.12, KZ = -1.4;
    if (!B.modell) {                                        // Stuhl und Kissen: mit Blender-Modell aus t_tisch.py
    S.box(0.5, 0.04, 0.5, F.holzHell, KX, 0.4, KZ); [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => S.zyl(0.017, 0.4, F.holz, KX + a * 0.21, 0, KZ + b * 0.21, 6));
    S.box(0.04, 0.5, 0.5, F.holzHell, KX - 0.23, 0.44, KZ); S.zyl(0.2, 0.05, F.kobalt, KX, 0.44, KZ, 14);
    }
    const kater = new THREE.Group(); kater.position.set(KX, 0.49, KZ); kater.rotation.y = -0.4; kater.userData.einzeln = true; k.szene.add(kater);
    const Kp = sammler(k, { rau: 0.9, eltern: kater });
    const ORANGE = 0xd9792a, HELL = 0xf0c58a, WEISS = 0xf5eee0;
    Kp.kugel(0.15, ORANGE, 0, 0.1, 0, { sx: 1.25, sy: 0.7, sz: 0.95 }, 14, 10);                 // Körper (zusammengerollt)
    Kp.kugel(0.09, HELL, -0.04, 0.045, 0.1, { sx: 1.1, sy: 0.55, sz: 0.8 }, 10, 8);              // helle Brust
    Kp.kugel(0.075, ORANGE, 0.17, 0.09, 0.07, { sx: 1.0, sy: 0.9, sz: 1.0 }, 12, 9);             // Kopf
    Kp.kugel(0.04, HELL, 0.235, 0.075, 0.075, { sx: 0.8, sy: 0.55, sz: 0.9 }, 8, 6);             // Schnauze
    Kp.kugel(0.008, 0xd36a73, 0.267, 0.085, 0.075, undefined, 6, 5);                              // Nase
    [-1, 1].forEach(s => { Kp.geo(new THREE.ConeGeometry(0.03, 0.06, 4), ORANGE, 0.15, 0.17, 0.07 + s * 0.045, { rz: -0.15, rx: s * 0.2 }); Kp.geo(new THREE.ConeGeometry(0.018, 0.04, 4), 0xe9a0a0, 0.153, 0.168, 0.07 + s * 0.045, { rz: -0.15, rx: s * 0.2, sy: 0.9 }); });
    [-1, 1].forEach(s => Kp.geo(new THREE.CylinderGeometry(0.003, 0.003, 0.03, 4), F.schwarz, 0.2, 0.078, 0.075 + s * 0.03, { rx: Math.PI / 2 }));   // geschlossene Augen
    [[-0.02, 0.1], [0.04, 0.12], [-0.08, 0.06]].forEach(([x, z]) => Kp.box(0.015, 0.008, 0.12, 0xa8531a, x, 0.185, z * 0.2, { ry: 0.3 }));              // Streifen
    [-1, 1].forEach(s => Kp.kugel(0.03, HELL, 0.12, 0.025, 0.11 + s * 0.06, { sx: 1.4, sy: 0.6 }, 8, 6));   // Vorderpfoten
    Kp.fertig('kater');
    const schwanz = new THREE.Group(); schwanz.position.set(-0.02, 0.05, -0.13); kater.add(schwanz);
    { const Sw = sammler(k, { rau: 0.9, eltern: schwanz });
      for (let i = 0; i < 6; i++) { const a = i * 0.35; Sw.kugel(0.035 - i * 0.002, i === 5 ? WEISS : ORANGE, -0.03 - Math.sin(a) * 0.11, 0.0 + i * 0.002, -0.0 - (1 - Math.cos(a)) * 0.26 + 0.02, { sx: 1.3 }, 8, 6); }
      Sw.fertig('schwanz'); }
    zone('kot', q(KX - 0.22, 0.46, KZ - 0.28, KX + 0.32, 0.72, KZ + 0.3));
    zone('stul', q(KX - 0.26, 0.0, KZ - 0.26, KX + 0.26, 0.42, KZ + 0.26));
    aus.katerUpdate = (zeit) => {
        const a = 1 + Math.sin(zeit * 1.9) * 0.025;
        kater.scale.set(1, a, 1 + (a - 1) * 0.4);
        schwanz.rotation.y = Math.sin(zeit * 0.9) * 0.08 + Math.max(0, Math.sin(zeit * 0.31)) * Math.sin(zeit * 6) * 0.18;
        schwanz.rotation.z = Math.sin(zeit * 0.5) * 0.03;
    };

    // ============================================================ Wanduhr (Nordwand, rechts über dem Küchenhelfer-Bord)
    const UX = 5.62, UY = 2.28, UZ = -5.5 + 0.03;
    S.stab(0.245, 0.04, F.rot, UX, UY, UZ + 0.0, 'z', 24);              // Rand (rot, Chochloma-Stil)
    S.stab(0.25, 0.012, F.gold, UX, UY, UZ + 0.02, 'z', 24);
    const ug = new THREE.CircleGeometry(0.215, 28); const uhr = k.netz(ug, M.uhr, UX, UY, UZ + 0.026); uhr.castShadow = false;
    const zeiger = new THREE.Group(); zeiger.position.set(UX, UY, UZ + 0.034); zeiger.userData.einzeln = true; k.szene.add(zeiger);
    const Zs = sammler(k, { rau: 0.5, eltern: zeiger });
    const hStd = new THREE.Group(), hMin = new THREE.Group(), hSek = new THREE.Group(); zeiger.add(hStd, hMin, hSek);
    { const a = sammler(k, { eltern: hStd }); a.box(0.018, 0.115, 0.004, 0x17387a, 0, 0, 0); a.box(0.026, 0.03, 0.004, 0x17387a, 0, 0.07, 0); a.fertig('h'); }
    { const a = sammler(k, { eltern: hMin }); a.box(0.012, 0.17, 0.004, 0x17387a, 0, 0, 0.003); a.fertig('m'); }
    { const a = sammler(k, { eltern: hSek }); a.box(0.004, 0.19, 0.003, F.rot, 0, -0.04, 0.006); a.kugel(0.012, F.rot, 0, 0, 0.006, undefined, 8, 6); a.fertig('s'); }
    const uhrZeit = { h: 10, m: 10 }; let sek = 0;
    function zeigerSetzen() {
        hStd.rotation.z = -((uhrZeit.h % 12) + uhrZeit.m / 60) / 12 * Math.PI * 2;
        hMin.rotation.z = -uhrZeit.m / 60 * Math.PI * 2;
        hSek.rotation.z = -sek / 60 * Math.PI * 2;
    }
    zeigerSetzen();
    const sekTimer = setInterval(() => { sek = (sek + 1) % 60; zeigerSetzen(); k.fordere(1); }, 1000);
    hs('chasy', q(UX - 0.26, UY - 0.26, UZ - 0.03, UX + 0.26, UY + 0.26, UZ + 0.08), [5.3, -2.0]);
    aus.uhr = (h, m) => { uhrZeit.h = h; uhrZeit.m = m; zeigerSetzen(); k.fordere(2); };

    // ============================================================ Küchenwecker (große Anzeige) – beweglicher Teil des Weckers auf der Insel
    const wc = document.createElement('canvas'); wc.width = 128; wc.height = 64; const wcx = wc.getContext('2d');
    const wtex = new THREE.CanvasTexture(wc); wtex.colorSpace = THREE.SRGBColorSpace;
    const wecker = { min: 0, sek: 0, an: false, klingelt: false, t0: 0, aufb: 0 };
    function zeichneWecker(blink) {
        wcx.fillStyle = '#10241a'; wcx.fillRect(0, 0, 128, 64);
        const text = String(wecker.min).padStart(2, '0') + ':' + String(Math.max(0, Math.floor(wecker.sek))).padStart(2, '0');
        wcx.font = '700 40px "Courier New", monospace'; wcx.textAlign = 'center'; wcx.textBaseline = 'middle';
        wcx.fillStyle = blink ? '#ff5a4a' : '#7dffa0'; wcx.fillText(text, 64, 34);
        wtex.needsUpdate = true;
    }
    zeichneWecker(false);
    const wMesh = new THREE.Mesh(new THREE.PlaneGeometry(0.115, 0.057), new THREE.MeshBasicMaterial({ map: wtex, color: new THREE.Color(1.3, 1.3, 1.3), toneMapped: false }));
    wMesh.position.set(PLATZ.taymer.x - 0.0, 0.92 + 0.052, PLATZ.taymer.z + 0.0385 + 0.002); wMesh.castShadow = false; wMesh.userData.einzeln = true; k.szene.add(wMesh);
    const weckerGruppe = new THREE.Group(); weckerGruppe.position.set(PLATZ.taymer.x, 0.92, PLATZ.taymer.z); weckerGruppe.userData.einzeln = true;
    let piep = null;
    function beep() {
        try {
            if (!(window.Stimmen && Stimmen.darfTon && Stimmen.darfTon())) return;
            const ctx = piep || (piep = new (window.AudioContext || window.webkitAudioContext)());
            for (let i = 0; i < 3; i++) { const o = ctx.createOscillator(), g = ctx.createGain(); o.type = 'square'; o.frequency.value = 1700; g.gain.value = 0.0001; o.connect(g); g.connect(ctx.destination);
                const t = ctx.currentTime + i * 0.18; g.gain.setValueAtTime(0.05, t); g.gain.setValueAtTime(0.0001, t + 0.1); o.start(t); o.stop(t + 0.12); }
        } catch (e) { /* kein Ton */ }
    }
    aus.wecker = (min, klingelt) => {
        wecker.min = min || 0; wecker.sek = 0; wecker.klingelt = !!klingelt; wecker.t0 = 0; zeichneWecker(false);
        if (klingelt) { wecker.klingeltT = 0; beep(); }
        k.fordere(2);
    };
    aus.weckerUpdate = (dt, zeit) => {
        let rege = false;
        if (wecker.klingelt) {
            wecker.klingeltT = (wecker.klingeltT || 0) + dt; rege = true;
            const blink = Math.floor(wecker.klingeltT * 4) % 2 === 0; zeichneWecker(blink);
            wMesh.position.x = PLATZ.taymer.x + Math.sin(zeit * 55) * 0.003; wMesh.position.y = 0.972 + Math.abs(Math.sin(zeit * 40)) * 0.0015;
            if (Math.floor(wecker.klingeltT * 4) !== Math.floor((wecker.klingeltT - dt) * 4) && Math.floor(wecker.klingeltT * 4) % 6 === 0 && wecker.klingeltT < 5) beep();
            if (wecker.klingeltT > 6) { wecker.klingelt = false; wMesh.position.x = PLATZ.taymer.x; }
        }
        return rege;
    };
    aus.weckerZeit = () => wecker;

    // ============================================================ Gäste am Tisch
    const { mensch } = leute(k);
    const t = TISCH;
    const gast = {};
    function setzeGast(id, o) { const m = mensch(o); m.g.visible = false; gast[id] = m; }
    setzeGast('ded', { x: t.x + 0.78, z: t.z, ry: -Math.PI / 2, haut: 0xe3b79a, hautFarbe: '#e3b79a', brauen: '#b8b3a8', haar: 0xcfcac2, oben: 0x4a6a3a, aermel: 0x4a6a3a, hose: 0x3b3a3a, sitzt: true, beine: false, arme: 'vor', schuerze: undefined, frau: false });
    setzeGast('natasha', { x: t.x - 0.2, z: t.z - 0.7 + 0.02, ry: 0, haut: 0xf0c7a8, hautFarbe: '#f0c7a8', brauen: '#6a4a2a', haar: 0xb8782e, oben: 0x9a2f58, aermel: 0x9a2f58, hose: 0x2c3a52, sitzt: true, arme: 'vor', frau: true });
    setzeGast('sasha', { x: t.x - 0.2 + 0.0, z: t.z + 0.77 - 0.02, ry: Math.PI, haut: 0xf1c9aa, hautFarbe: '#f1c9aa', brauen: '#7a5a3a', haar: 0x8a5a2a, oben: 0x2f7fb8, aermel: 0x2f7fb8, hose: 0x3a4a6a, sitzt: true, arme: 'vor', frau: false });
    gast.sasha.g.scale.setScalar(0.74);
    // Sascha sitzt auf einem Kissen (damit er ans Brett kommt)
    const koepfe = [];
    aus.gaeste = (da) => {
        const liste = da || [];
        Object.keys(gast).forEach(id => { gast[id].g.visible = liste.includes(id); });
        k.fordere(2); k.schattenNeu && 0;
    };
    aus.gaestePunkte = { ded: gast.ded.kopfPunkt, natasha: gast.natasha.kopfPunkt, sasha: gast.sasha.kopfPunkt };
    aus.gaesteUpdate = (dt, s) => {
        Object.entries(gast).forEach(([id, m]) => {
            if (!m.g.visible) return;
            const dx = s.x - m.x, dz = s.z - m.z; let ziel = Math.atan2(dx, dz) - m.ry;
            while (ziel > Math.PI) ziel -= Math.PI * 2; while (ziel < -Math.PI) ziel += Math.PI * 2;
            ziel = Math.abs(ziel) > 1.6 ? 0 : Math.max(-1.0, Math.min(1.0, ziel));
            m.kopf.rotation.y += (ziel - m.kopf.rotation.y) * Math.min(1, dt * 4);
        });
    };
    aus.ende = () => clearInterval(sekTimer);
    return aus;
}
