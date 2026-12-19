// Küche in 3D – Vera, die Hausfrau (хозя́йка, 45): eigene bewegliche Figur mit Schulter-/Ellbogen-Gelenken (Zwei-Knochen-IK),
// Kopf mit wechselndem Gesicht, Hochsteckfrisur, blauer Schürze. Jede Handlung („tat“) zeigt sie mit Werkzeug in der Hand,
// Zutat, die wandert, und Topfinhalt, der die Farbe wechselt. Koordinaten der Posen: Vera-lokal (x = ihre linke Seite bei Blick
// nach vorn, y oben, z nach vorn), Standort bei der Insel: Blick nach Süden.
import { F, PLATZ, TISCH, VERA_Z } from './kueche_masse.js';
import { sammler } from './kueche_sammler.js';
import { MODELL } from './kueche_geraete.js';
import { ZUTAT_FARBE } from './kueche_speisen.js';

const L1 = 0.28, L2 = 0.33;                              // Oberarm, Unterarm bis Handmitte
const HUEFTE = 0.88, SCHULTER_Y = 0.5, SCHULTER_X = 0.2; // Hüfte (Weltmaß), Schulter relativ zur Hüfte
const HAUT = 0xe6b592, BLUSE = 0xf4efe4, HAAR = 0x6b4528, SCHUERZE = 0x2150a6, ROCK = 0x6d3b45;
const ease = (x) => x * x * (3 - 2 * x), clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const sm = (a, b, x) => ease(clamp((x - a) / (b - a)));

export function koechin(B, W, E, lage) {
    const { k, THREE, sp } = B;
    const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
    const R0 = new THREE.Group(); R0.userData.einzeln = true; k.szene.add(R0);
    R0.position.set(4.3, 0, VERA_Z);
    const dyn = new THREE.Group(); dyn.userData.einzeln = true; k.szene.add(dyn);          // bewegliche Dinge der Handlung

    // ----------------------------------------------------------- Gesicht (vier Laune × Augen offen/zu)
    const gesichter = {};
    function gesicht(laune, zu) {
        const name = `kk-vera-${laune}-${zu ? 1 : 0}`;
        return k.bild(name, 256, 128, (c) => {
            c.fillStyle = '#e8b894'; c.fillRect(0, 0, 256, 128);
            const x = 64, y = 62;
            c.fillStyle = 'rgba(205,110,100,.26)'; [-21, 21].forEach(d => { c.beginPath(); c.ellipse(x + d, y + 12, 9, 6, 0, 0, 7); c.fill(); });
            c.strokeStyle = 'rgba(140,85,60,.22)'; c.lineWidth = 1.2;      // Lachfalten
            [-1, 1].forEach(s => { c.beginPath(); c.moveTo(x + s * 22, y - 8); c.lineTo(x + s * 27, y - 10); c.moveTo(x + s * 22, y - 5); c.lineTo(x + s * 28, y - 5); c.moveTo(x + s * 13, y + 11); c.quadraticCurveTo(x + s * 17, y + 17, x + s * 12, y + 24); c.stroke(); });
            const brau = laune === 'denkt' ? [[-20, 3], [0, -4]] : laune === 'nein' ? [[-3, 3], [3, -3]] : laune === 'froh' ? [[-3, -3], [-3, -3]] : [[0, 0], [0, 0]];
            [-1, 1].forEach((s, i) => {
                const ex = x + s * 11, ey = y - 6;
                if (zu || laune === 'froh') {
                    c.strokeStyle = '#3a2418'; c.lineWidth = 2.2; c.lineCap = 'round'; c.beginPath();
                    if (laune === 'froh') { c.moveTo(ex - 6, ey + 1); c.quadraticCurveTo(ex, ey - 6, ex + 6, ey + 1); } else { c.moveTo(ex - 6, ey - 1); c.quadraticCurveTo(ex, ey + 3, ex + 6, ey - 1); }
                    c.stroke();
                } else {
                    c.fillStyle = '#fff'; c.beginPath(); c.ellipse(ex, ey, 6, 3.7, 0, 0, 7); c.fill();
                    c.fillStyle = '#5a3a22'; c.beginPath(); c.arc(ex + (laune === 'denkt' ? 1.5 : 0), ey + (laune === 'denkt' ? -1.2 : 0), 3, 0, 7); c.fill();
                    c.fillStyle = '#1c120c'; c.beginPath(); c.arc(ex + (laune === 'denkt' ? 1.5 : 0), ey + (laune === 'denkt' ? -1.2 : 0), 1.4, 0, 7); c.fill();
                    c.fillStyle = '#fff'; c.beginPath(); c.arc(ex - 1, ey - 1.4, 0.9, 0, 7); c.fill();
                    c.strokeStyle = '#2a1c14'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(ex - 6, ey - 0.5); c.quadraticCurveTo(ex, ey - 5, ex + 6, ey - 0.5); c.stroke();
                }
                const [dy, rot] = [brau[i][0] ? 0 : 0, 0];
                c.strokeStyle = '#5a3a22'; c.lineWidth = 2.1; c.lineCap = 'round'; c.beginPath();
                const bx = ex, by = ey - 11 + (laune === 'denkt' && s > 0 ? -5 : 0) + (laune === 'froh' ? -2 : 0) + (laune === 'nein' ? 2 : 0);
                const tilt = laune === 'nein' ? -s * 3.2 : laune === 'denkt' && s > 0 ? s * 1.5 : 0;
                c.moveTo(bx - 7, by + (tilt > 0 ? -tilt : 0)); c.quadraticCurveTo(bx, by - 3, bx + 7, by + (tilt > 0 ? 0 : tilt)); c.stroke();
            });
            c.strokeStyle = 'rgba(120,70,50,.5)'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(x - 1, y - 2); c.quadraticCurveTo(x - 4, y + 7, x + 2, y + 8); c.stroke();
            c.fillStyle = 'rgba(110,60,45,.35)'; [-3, 3].forEach(d => { c.beginPath(); c.arc(x + d, y + 8.5, 1.1, 0, 7); c.fill(); });
            // Mund
            if (laune === 'froh') {
                c.fillStyle = '#8f2d34'; c.beginPath(); c.moveTo(x - 10, y + 15); c.quadraticCurveTo(x, y + 28, x + 10, y + 15); c.quadraticCurveTo(x, y + 18, x - 10, y + 15); c.fill();
                c.fillStyle = '#fbf6ea'; c.beginPath(); c.moveTo(x - 8, y + 16); c.quadraticCurveTo(x, y + 19.5, x + 8, y + 16); c.quadraticCurveTo(x, y + 17.5, x - 8, y + 16); c.fill();
            } else if (laune === 'nein') {
                c.strokeStyle = '#a2453f'; c.lineWidth = 2.6; c.lineCap = 'round'; c.beginPath(); c.moveTo(x - 7, y + 21); c.quadraticCurveTo(x, y + 14, x + 7, y + 21); c.stroke();
            } else if (laune === 'denkt') {
                c.strokeStyle = '#a2453f'; c.lineWidth = 2.4; c.lineCap = 'round'; c.beginPath(); c.moveTo(x - 4, y + 19); c.quadraticCurveTo(x + 3, y + 21, x + 8, y + 16); c.stroke();
            } else {
                c.strokeStyle = '#b04a48'; c.lineWidth = 2.8; c.lineCap = 'round'; c.beginPath(); c.moveTo(x - 8, y + 17); c.quadraticCurveTo(x, y + 23, x + 8, y + 17); c.stroke();
            }
        });
    }
    ['ok', 'froh', 'denkt', 'nein'].forEach(l => { gesichter[l] = [gesicht(l, false), gesicht(l, true)]; });
    const gesichtMat = new THREE.MeshStandardMaterial({ map: gesichter.ok[0], roughness: 0.6 });

    // ----------------------------------------------------------- Körper
    const huefte = new THREE.Group(); huefte.position.set(0, HUEFTE, 0); R0.add(huefte);
    // unten: Rock, Beine, Schuhe (starr am Boden)
    {
        const U = sammler(k, { rau: 0.85, eltern: R0 });
        const rock = U.drehkoerper([[0.1, 0.9], [0.17, 0.9], [0.185, 0.8], [0.225, 0.62], [0.265, 0.46], [0.275, 0.41], [0.268, 0.405], [0.2, 0.42]], ROCK, 0, 0, 0, 22, { sz: 0.82 });
        const pos = rock.attributes.position, col = rock.attributes.color, c = new THREE.Color();
        for (let i = 0; i < pos.count; i++) {
            const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
            if (z > 0.02 && Math.abs(x) < 0.2 + (0.9 - y) * 0.25) c.set(y < 0.45 ? 0xf4efe4 : SCHUERZE); else if (y < 0.44) c.set(0x8a4a52); else c.set(ROCK);
            col.setXYZ(i, c.r, c.g, c.b);
        }
        [-1, 1].forEach(s => { U.zyl(0.045, 0.42, 0xcbb8a2, s * 0.09, 0.04, 0, 8, 0.04); U.box(0.09, 0.07, 0.23, 0x4a2c20, s * 0.09, 0, 0.05); });
        U.fertig('vera-unten');
        const O = sammler(k, { rau: 0.8, eltern: huefte });
        const rumpf = O.drehkoerper([[0.001, -0.06], [0.158, -0.04], [0.17, 0.06], [0.152, 0.17], [0.18, 0.3], [0.2, 0.42], [0.17, 0.5], [0.09, 0.55], [0.055, 0.57], [0.05, 0.64]].map(([r, y]) => [r, y]), BLUSE, 0, 0, 0, 22, { sz: 0.7 });
        const p2 = rumpf.attributes.position, c2 = rumpf.attributes.color;
        for (let i = 0; i < p2.count; i++) {
            const x = p2.getX(i), y = p2.getY(i) + HUEFTE, z = p2.getZ(i);
            if (z > 0.02 && Math.abs(x) < 0.115 && y < 1.37) c.set(SCHUERZE); else if (y < 1.0) c.set(SCHUERZE === 0 ? 0 : 0x2a4f9c); else c.set(BLUSE);
            c2.setXYZ(i, c.r, c.g, c.b);
        }
        [-1, 1].forEach(s => { O.box(0.022, 0.2, 0.012, SCHUERZE, s * 0.075, 0.44, 0.075, { rz: -s * 0.35, rx: 0.1 }); O.box(0.115, 0.012, 0.012, 0xf4efe4, s * 0.0, 0.47, 0.1); });
        O.zyl(0.06, 0.022, 0xb8302a, 0, 0.56, 0, 14, 0.062);                     // rote Stickerei am Kragen
        O.box(0.2, 0.014, 0.02, 0xf4efe4, 0, 0.12, 0.112); O.box(0.07, 0.07, 0.014, 0x2a4f9c, 0.0, 0.2, 0.113, { ton: -0.05 });   // Schürzentasche
        O.fertig('vera-oben');
    }
    // Kopf
    const kopf = new THREE.Group(); kopf.position.set(0, 0.65, 0); huefte.add(kopf);
    {
        const kg = new THREE.SphereGeometry(0.105, 24, 18); kg.scale(0.93, 1.12, 1);
        const kn = new THREE.Mesh(kg, gesichtMat); kn.position.set(0, 0.06, 0.005); kn.castShadow = false; kn.userData.einzeln = true; kopf.add(kn);
        const Hs = sammler(k, { rau: 0.75, eltern: kopf });
        Hs.geo(new THREE.SphereGeometry(0.112, 20, 12, 0, Math.PI * 2, 0, Math.PI * 0.55), HAAR, 0, 0.074, -0.014, { rx: -0.45, sx: 0.96, sy: 1.1, sz: 1.04 });
        Hs.kugel(0.058, HAAR, 0, 0.15, -0.105, { sy: 0.85 }, 12, 8); Hs.kugel(0.04, HAAR, 0, 0.17, -0.13, { ton: 0.1 }, 10, 7);
        Hs.zyl(0.052, 0.014, F.kobalt, 0, 0.115, -0.1, 14, 0.052, { rx: 0.9 });
        [-1, 1].forEach(s => { Hs.kugel(0.022, HAUT, s * 0.098, 0.055, 0, undefined, 8, 6); Hs.kugel(0.036, HAAR, s * 0.088, 0.1, 0.0, { sy: 1.2, sz: 0.6 }, 8, 6); });
        for (let i = 0; i < 4; i++) Hs.box(0.012, 0.075, 0.006, 0xb9aea0, -0.04 + i * 0.026, 0.115, 0.085, { rx: -0.35, rz: (i - 1.5) * 0.12 });   // graue Strähnen an der Stirn
        Hs.zyl(0.043, 0.09, HAUT, 0, -0.08, 0, 10, 0.05);                                                    // Hals
        Hs.fertig('vera-haar');
    }
    // Arme
    const arme = [-1, 1].map((s) => {
        const schulter = new THREE.Group(); schulter.position.set(s * SCHULTER_X, SCHULTER_Y, 0); huefte.add(schulter);
        const ellbogen = new THREE.Group(); ellbogen.position.set(0, -L1, 0); schulter.add(ellbogen);
        const griff = new THREE.Group(); griff.position.set(0, -L2, 0); ellbogen.add(griff);
        const A = sammler(k, { rau: 0.8, eltern: schulter });
        A.geo(new THREE.CapsuleGeometry(0.046, 0.2, 4, 10), BLUSE, 0, -0.14, 0); A.kugel(0.058, BLUSE, 0, 0, 0, undefined, 10, 7); A.kugel(0.045, BLUSE, 0, -L1, 0, undefined, 10, 7);
        A.fertig('vera-oberarm');
        const Bu = sammler(k, { rau: 0.7, eltern: ellbogen });
        Bu.zyl(0.047, 0.07, BLUSE, 0, -0.065, 0, 12, 0.044); Bu.zyl(0.0485, 0.012, 0xb8302a, 0, -0.07, 0, 12, 0.0485);
        Bu.zyl(0.03, 0.3, HAUT, 0, -0.3, 0, 10, 0.036);
        Bu.kugel(0.036, HAUT, 0, -0.325, 0.004, { sx: 0.95, sy: 1.25, sz: 0.72 }, 10, 8); Bu.kugel(0.014, HAUT, s * -0.03, -0.31, 0.022, undefined, 6, 5);
        Bu.fertig('vera-unterarm');
        return { seite: s, schulter, ellbogen, griff, tool: null, ziel: V(-s * 0.13, 0.98, 0.2), soll: V(-s * 0.13, 0.98, 0.2), toolDir: null, toolRoll: 0 };
    });
    const R = arme[0], Lh = arme[1];       // arme[0]: seite −1 = ihre rechte Hand (−x)
    const kopfPunkt = V(0, 1.85, VERA_Z);

    // ----------------------------------------------------------- Zustand
    const Z = {
        lean: 0.12, twist: 0, sway: 0, kn: 0, ky: 0, kr: 0,                 // Körper und Kopf (geglättet)
        sLean: 0.12, sTwist: 0, sSway: 0, sKn: 0, sKy: 0, sKr: 0,           // Soll
        laune: 'ok', launeZiel: 'ok', basis: 'ok', erzwingeZu: false, blinzel: 0, nextBlink: 2, schau: true,
        x: 4.3, z: VERA_Z, ry: 0, sx: 4.3, sz: VERA_Z, sry: 0, weg: [], geht: 0,
        gericht: null, fort: 0, mix: new THREE.Color(0xcfe3ee), inhalt: {}, viewer: V(4.3, 1.6, -0.9), idleT: 0, bob: 0,
    };
    const run = { aktiv: false, fn: null, t0: 0, walk: 0, act: 0, obj: {}, bleibt: [], tat: null, endet: false };

    // ----------------------------------------------------------- Hilfen
    const tmp = V(), tmp2 = V(), qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), qc = new THREE.Quaternion();
    const welt = (v) => R0.localToWorld(v.clone());
    function neu(art, id, haelt, name) {
        const g = new THREE.Group(); g.userData.einzeln = true;
        const m = sp[art](id); m.traverse(o => { if (o.isMesh) { o.castShadow = false; o.receiveShadow = false; o.userData.einzeln = true; } });
        g.add(m); (haelt || dyn).add(g);
        if (name) run.obj[name] = g;
        return g;
    }
    function weg(g) { if (g && g.parent) g.parent.remove(g); }
    function abraeumen(auch) {
        Object.values(run.obj).forEach(weg); run.obj = {};
        if (auch) { run.bleibt.forEach(weg); run.bleibt = []; }
    }
    function werkzeug(a, name, dir, roll = 0) {
        if (a.tool && a.tool !== W[name]) { a.tool.visible = false; a.griff.remove(a.tool); a.tool = null; }
        if (name && W[name]) { if (a.tool !== W[name]) { a.griff.add(W[name]); a.tool = W[name]; } a.tool.visible = true; a.toolDir = dir ? dir.clone().normalize() : V(0, -1, 0); a.toolRoll = roll; }
        else { a.tool = null; a.toolDir = null; }
    }
    function werkzeugWeg() { arme.forEach(a => werkzeug(a, null)); }
    const farbeVon = (id) => ZUTAT_FARBE[id] ?? 0xb9a98a;
    const lok = (name, y = 0.92) => V(PLATZ[name].x - Z.x, y, PLATZ[name].z - Z.z);        // nur bei Blick nach Süden
    function palmVor(spitze, dir, laenge) { return spitze.clone().addScaledVector(dir.clone().normalize(), -laenge); }   // Handmitte aus Werkzeugspitze
    const hand = (a, v) => a.soll.copy(v);
    const kopfZu = (n, y, r = 0) => { Z.sKn = n; Z.sKy = y; Z.sKr = r; };

    // Zweiknochen-IK: Handmitte `ziel` (Vera-lokal) → Schulter-/Ellbogen-Drehungen
    const S_ = V(), T_ = V(), E_ = V(), u_ = V(), p_ = V(), pv_ = V(), qs = new THREE.Quaternion();
    function loese(a) {
        S_.copy(a.schulter.position);
        R0.localToWorld(T_.copy(a.ziel)); huefte.worldToLocal(T_);
        const d0 = T_.distanceTo(S_), d = clamp(d0, 0.12, L1 + L2 - 0.004);
        u_.copy(T_).sub(S_).normalize(); T_.copy(S_).addScaledVector(u_, d);
        const cosA = clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1), ang = Math.acos(cosA);
        pv_.set(a.seite * 0.45, -0.7, -0.35);                         // Ellbogen zeigt nach unten, hinten, nach außen
        p_.copy(pv_).addScaledVector(u_, -pv_.dot(u_)).normalize();
        E_.copy(S_).addScaledVector(u_, L1 * Math.cos(ang)).addScaledVector(p_, L1 * Math.sin(ang));
        tmp.copy(E_).sub(S_).normalize();
        a.schulter.quaternion.setFromUnitVectors(V(0, -1, 0), tmp);
        // Unterarm: Richtung zum Ziel im Oberarm-System
        tmp2.copy(T_).sub(E_).normalize().applyQuaternion(qs.copy(a.schulter.quaternion).invert());
        a.ellbogen.quaternion.setFromUnitVectors(V(0, -1, 0), tmp2);
    }
    const root_q = new THREE.Quaternion(), fq = new THREE.Quaternion();
    function richteWerkzeug(a) {
        if (!a.tool || !a.toolDir) return;
        qc.setFromUnitVectors(V(0, -1, 0), a.toolDir);
        if (a.toolRoll) { qa.setFromAxisAngle(a.toolDir, a.toolRoll); qc.premultiply(qa); }
        R0.getWorldQuaternion(root_q); a.ellbogen.getWorldQuaternion(fq);
        a.griff.quaternion.copy(fq.invert()).multiply(root_q).multiply(qc);
    }

    // ----------------------------------------------------------- Standorte
    const STAT = {
        doska: [PLATZ.doska.x, VERA_Z, 0], kastryulya: [PLATZ.kastryulya.x, VERA_Z, 0], skovoroda: [PLATZ.skovoroda.x, VERA_Z, 0], miska: [PLATZ.miska.x, VERA_Z, 0], durshlag: [PLATZ.durshlag.x, VERA_Z, 0],
        rakovina: [4.08, -4.52, Math.PI], dukhovka: [5.72, -4.45, 2.32], kholodilnik: [2.74, -5.05, -Math.PI / 2], stol: [5.2, -1.3, 0], tarelka: [4.3, VERA_Z, 0], chainik: [2.82, -2.55, -Math.PI / 2],
    };
    function wegZu(ziel) {
        const w = [];
        const hinten = (z) => z < -3.0, vorn = (z) => z > -2.0;
        if ((hinten(Z.z) && vorn(ziel[1])) || (vorn(Z.z) && hinten(ziel[1]))) { w.push([5.95, hinten(Z.z) ? -3.3 : -1.8]); w.push([5.95, hinten(Z.z) ? -1.8 : -3.3]); }
        w.push([ziel[0], ziel[1]]);
        return w;
    }
    function gehe(ziel) {
        Z.weg = wegZu(ziel).map(([x, z]) => ({ x, z })); Z.sry = ziel[2];
        let l = 0, a = { x: Z.x, z: Z.z }; Z.weg.forEach(p => { l += Math.hypot(p.x - a.x, p.z - a.z); a = p; });
        return l;
    }

    // ----------------------------------------------------------- Inhalte der Töpfe
    function endfarbe() { return Z.gericht ? sp.farbe(Z.gericht) : null; }
    function fuelle(gefaess, plus, zutatId, fort = 0, neuMix) {
        const g = Z.inhalt[gefaess] = Z.inhalt[gefaess] || { level: 0, fort: 0, mix: new THREE.Color(0xcfe3ee) };
        if (zutatId) g.mix.lerp(new THREE.Color(farbeVon(zutatId)), 0.4);
        if (neuMix !== undefined) g.mix.set(neuMix);
        g.level = clamp(g.level + plus, 0, gefaess === 'skovoroda' ? 1 : 0.9); g.fort = clamp(g.fort + fort);
        const f = new THREE.Color().copy(g.mix), e = endfarbe(); if (e !== null) f.lerp(new THREE.Color(e), g.fort * 0.85);
        E.inhalt(gefaess, g.level, f.getHex());
        return g;
    }
    const bild = (a, b, x) => a + (b - a) * x;

    // ----------------------------------------------------------- Handlungen
    // Jede: (c) => { dauer (s), pos (Standort), fn(p, t, c) } – fn setzt die Zielhaltung in jedem Bild
    const REST = { R: V(-0.13, 0.98, 0.2), L: V(0.13, 0.98, 0.2) };
    const TATEN = {};
    const zutatId = (d) => (d.was && d.was[0]) || null;
    const gefId = (d, std) => (d.in && PLATZ[d.in] ? d.in : std);
    function ruheArme() { hand(R, REST.R); hand(Lh, REST.L); werkzeugWeg(); }

    TATEN.zeig = (d) => ({ dauer: 2.8, ort: null, fn(p, t) {
        const id = zutatId(d); if (!run.obj.ding && id) { const g = neu('ding', id, R.griff, 'ding'); g.position.set(0, -0.06, 0.03); g.scale.setScalar(1.3); }
        const h = sm(0, 0.35, p);
        hand(R, V(-0.17, bild(1.0, 1.46, h), bild(0.2, 0.36, h))); hand(Lh, V(0.2, bild(0.98, 1.22, h), 0.28));
        if (run.obj.ding) { run.obj.ding.rotation.y = t * 1.4; run.obj.ding.rotation.x = 0.25; }
        Z.sLean = 0.04; kopfZu(0.05, Math.sin(t * 0.8) * 0.15, 0); Z.sSway = 0; Z.launeZiel = 'froh';
    } });

    TATEN.waschen = (d) => ({ dauer: 3.0, ort: STAT.rakovina, fn(p, t) {
        const id = zutatId(d); if (!run.obj.ding && id) { const g = neu('ding', id, R.griff, 'ding'); g.position.set(0, -0.05, 0.03); }
        const bx = 0, bz = 0.58;
        hand(R, V(-0.05, 0.98 + Math.sin(t * 7) * 0.012, bz - 0.02)); hand(Lh, V(0.06 + Math.sin(t * 6) * 0.04, 0.97, bz + Math.cos(t * 6) * 0.04));
        Z.sLean = 0.42; kopfZu(0.45, 0, 0);
        if (p > 0.05 && p < 0.95) { for (let i = 0; i < 2; i++) E.teilchen(4.08 + (Math.random() - 0.5) * 0.01, 1.07, -5.25, 0, -0.2, 0.15, 0xbfe0f0, 0.012, 0.5, 1, 0.8); }
        if (run.obj.ding) run.obj.ding.rotation.z = Math.sin(t * 6) * 0.3;
    } });

    TATEN.schaelen = (d) => ({ dauer: 3.4, ort: STAT[gefId(d, 'doska')], fn(p, t) {
        const id = zutatId(d); if (!run.obj.ding && id) { const g = neu('ding', id, Lh.griff, 'ding'); g.position.set(0, -0.04, 0.04); }
        const dir = V(0.5, -0.12, 0.85);
        werkzeug(R, 'messer', dir);
        const sp_ = 0.5 + 0.5 * Math.sin(t * 5);
        hand(Lh, V(0.1, 1.1, 0.4)); hand(R, V(-0.07 + sp_ * 0.0, 1.14 - sp_ * 0.03, 0.34 + sp_ * 0.08));
        if (run.obj.ding) { run.obj.ding.rotation.x = t * 1.3; run.obj.ding.rotation.y = 0.5; run.obj.ding.scale.setScalar(1 - p * 0.18); }
        Z.sLean = 0.28; kopfZu(0.3, 0.1, 0);
        if (p > 0.05 && p < 0.95 && Math.random() < 0.3) { const w = welt(V(0.06, 1.12, 0.45)); E.teilchen(w.x, w.y, w.z, (Math.random() - 0.5) * 0.1, 0.1, (Math.random() - 0.5) * 0.1, farbeVon(id), 0.012, 0.8, 1); }
    } });

    TATEN.schneiden = (d) => ({ dauer: 3.8, ort: STAT[gefId(d, 'doska')], fn(p, t) {
        const id = zutatId(d), BZ = 0.53 + (lok('doska').z - 0.53 + (0.53)) * 0, bx = lok('doska').x;
        if (!run.obj.ganz && id) {
            const g = neu('ding', id, dyn, 'ganz'); g.position.set(Z.x + bx, 0.946, PLATZ.doska.z);
            const s = neu('geschnitten', id, dyn, 'stuecke'); s.position.set(Z.x + bx - 0.14, 0.946, PLATZ.doska.z + 0.0); s.scale.setScalar(0.01);
        }
        const dirK = V(0, -0.74, 0.67); werkzeug(R, 'messer', dirK);
        const takt = (t * 2.7) % 1, hub = takt < 0.45 ? sm(0, 0.45, takt) : 1 - sm(0.45, 1, takt);   // 0 = oben, 1 = unten
        const cutX = bild(-0.1, 0.07, p);
        const spitze = V(bx + cutX, 0.95 + (1 - hub) * 0.1, 0.53 + 0.0);
        hand(R, palmVor(spitze, dirK, 0.34)); hand(Lh, V(bx + cutX + 0.1, 1.04 + hub * 0.0, 0.5));
        Z.sLean = 0.42; Z.sTwist = -0.08; kopfZu(0.4, 0.04, 0);
        if (run.obj.ganz) { const sc = clamp(1.0 - p * 0.9, 0.12, 1); run.obj.ganz.scale.set(sc, 1, 1); run.obj.ganz.position.x = Z.x + bx + 0.14 - sc * 0.1; run.obj.stuecke.scale.setScalar(0.25 + 0.75 * p); }
    } });

    TATEN.reiben = (d) => ({ dauer: 3.6, ort: STAT[gefId(d, 'miska')], fn(p, t) {
        const id = zutatId(d); if (!run.obj.ding && id) { const g = neu('ding', id, R.griff, 'ding'); g.position.set(0, -0.05, 0.05); }
        const dirG = V(0, -0.88, 0.47);
        werkzeug(Lh, 'tyorka', dirG);
        const oben = V(0.02, 1.2, 0.43); hand(Lh, oben);
        const mitte = oben.clone().addScaledVector(dirG.clone().normalize(), 0.22).add(V(-0.02, 0.03, 0.06));
        const h = Math.sin(t * 7.5) * 0.09; hand(R, mitte.clone().addScaledVector(dirG.clone().normalize(), h));
        Z.sLean = 0.4; kopfZu(0.38, 0, 0);
        if (p > 0.05 && p < 0.95 && Math.random() < 0.55) E.teilchen(Z.x + 0.02 + (Math.random() - 0.5) * 0.1, 1.0, Z.z + 0.72, 0, -0.1, 0.0, farbeVon(id), 0.01, 0.6, 1, 0.93);
        if (!run.fuellt && p > 0.5) { run.fuellt = true; fuelle('miska', 0.3, id); }
    } });

    function giessenTat(d) {
        const gname = gefId(d, 'kastryulya');
        return { dauer: 3.2, ort: STAT[gname], fn(p, t) {
            werkzeug(R, 'kanne', V(0, -1, 0));
            const kippe = sm(0.12, 0.4, p) * (1 - sm(0.8, 1, p));
            const ziel = lok(gname, 0.92);
            hand(R, V(ziel.x - 0.02, bild(1.1, 1.2, kippe), ziel.z - 0.24 + 0.05 * (1 - kippe)));
            hand(Lh, V(ziel.x + 0.17, 1.0, ziel.z - 0.02));
            Z.sLean = 0.34; kopfZu(0.3, 0, 0);
            if (R.tool) { R.tool.userData.kippe = kippe; }
            if (kippe > 0.55 && p < 0.88) { const w = R.tool.localToWorld(V(0, 0.0, 0.2)); for (let i = 0; i < 2; i++) E.teilchen(w.x, w.y, w.z, 0, -0.3, 0.12, (d.was && d.was[0] === 'moloko') ? 0xf4f2ea : 0xbfe0f0, 0.012, 0.6, 1, 0.94); }
            if (!run.fuellt && p > 0.6) { run.fuellt = true; fuelle(gname === 'doska' ? 'miska' : gname, gname === 'miska' ? 0.5 : 0.45, d.was && d.was[0] !== 'moloko' ? null : 'moloko'); if (d.was && d.was[0] === 'moloko') fuelle(gname, 0, 'moloko', 0, 0xf4f2ea); }
        } };
    }
    TATEN.giessen = giessenTat;

    TATEN.geben = (d) => ({ dauer: 3.0, ort: STAT[gefId(d, 'kastryulya')], fn(p, t) {
        const id = zutatId(d), gname = gefId(d, 'kastryulya'), ziel = lok(gname, 1.0);
        if (!run.obj.stuecke && id) { const s = neu('geschnitten', id, R.griff, 'stuecke'); s.position.set(0, -0.05, 0.03); s.scale.setScalar(0.6); }
        const schiebe = sm(0.0, 0.3, p), hin = sm(0.3, 0.62, p), zurueck = sm(0.78, 1, p);
        const from = V(0, 1.02, 0.5), ueber = V(ziel.x, 1.2, ziel.z - 0.03);
        const pos = from.clone().lerp(V(0, 1.3, 0.35), schiebe * (1 - hin)).lerp(ueber, hin).lerp(REST.R, zurueck);
        hand(R, pos); hand(Lh, V(-0.08 + ziel.x * 0.5, 1.0, 0.45) .lerp(REST.L, zurueck));
        Z.sLean = 0.3 + hin * 0.12; kopfZu(0.34, 0, 0);
        if (run.obj.stuecke) { run.obj.stuecke.rotation.x = hin * 1.2 * (1 - sm(0.62, 0.7, p)); if (p > 0.64) run.obj.stuecke.visible = false; }
        if (!run.fuellt && p > 0.64) { run.fuellt = true; const w = welt(V(ziel.x, 1.0, ziel.z)); for (let i = 0; i < 8; i++) E.teilchen(w.x, w.y, w.z, (Math.random() - 0.5) * 0.3, 0.3, (Math.random() - 0.5) * 0.3, farbeVon(id), 0.014, 0.6, 1, 0.93); fuelle(gname === 'doska' ? 'miska' : gname, 0.12, id); }
    } });

    function ruehrenTat(d, schnell = 1, schluck = false) {
        const gname = gefId(d, 'kastryulya'), dirL = V(0.0, -0.9, 0.38);
        return { dauer: 3.4, ort: STAT[gname] || STAT.kastryulya, fn(p, t) {
            werkzeug(R, schluck ? 'venchik' : 'loeffel', dirL);
            const ziel = lok(gname === 'doska' ? 'kastryulya' : gname, 0.99), w = t * 5 * schnell;
            const spitze = V(ziel.x + Math.cos(w) * 0.04, 0.99, ziel.z + Math.sin(w) * 0.04);
            hand(R, palmVor(spitze, dirL, 0.32));
            hand(Lh, V(ziel.x + 0.15, 1.03, ziel.z - 0.02));
            Z.sLean = 0.36; kopfZu(0.36, 0, 0);
            if (!run.fuellt && p > 0.2) { run.fuellt = true; fuelle(gname, 0, null, 0.18); }
        } };
    }
    TATEN.ruehren = (d) => ruehrenTat(d, 1);
    TATEN.schlagen = (d) => { const g = gefId(d, 'miska'); const o = ruehrenTat({ ...d, in: g }, 2.8, true); const f = o.fn; o.fn = (p, t) => { f(p, t); if (!run.fuellt2 && p > 0.3) { run.fuellt2 = true; fuelle(g, 0, null, 0.3); } }; return o; };

    TATEN.kochen = (d) => { const gname = gefId(d, 'kastryulya'); const o = ruehrenTat({ ...d, in: gname }, 0.5); const f = o.fn; o.dauer = 3.4; o.fn = (p, t) => { f(p, t); E.ringe[gname === 'skovoroda' ? 'skovoroda' : 'kastryulya'].visible = true; kochDampf(gname, 1); if (!run.fuellt3) { run.fuellt3 = true; fuelle(gname, 0, null, 0.3); } }; return o; };
    function kochDampf(gname, st) {
        const n = gname === 'skovoroda' ? 'skovoroda' : 'kastryulya', P_ = PLATZ[n];
        E.dampfQuelle(n, P_.x, 1.08, P_.z, 5 * st, 0.12); const g = E.gefaesse[n]; if (g) g.blasen = st;
    }

    TATEN.braten = (d) => { const gname = 'skovoroda'; return { dauer: 3.6, ort: STAT.skovoroda, fn(p, t) {
        const id = zutatId(d);
        if (!run.obj.stuecke && id) { const s = neu('geschnitten', id, dyn, 'stuecke'); s.position.set(PLATZ.skovoroda.x, 0.94, PLATZ.skovoroda.z); s.scale.setScalar(0.7); }
        const dirL = V(0, -0.85, 0.5); werkzeug(R, 'lopatka', dirL);
        const flip = Math.sin(t * 3.4), spitze = V(Z.x * 0 + (PLATZ.skovoroda.x - Z.x) + flip * 0.05, 0.96 + Math.max(0, flip) * 0.13, 0.61 + flip * 0.03);
        hand(R, palmVor(spitze, dirL, 0.26)); hand(Lh, V(0.05, 0.99, 0.32));
        Z.sLean = 0.32; kopfZu(0.32, 0, 0);
        E.ringe.skovoroda.visible = true; E.dampfQuelle('skovoroda', PLATZ.skovoroda.x, 1.0, PLATZ.skovoroda.z, 3, 0.1);
        if (run.obj.stuecke) { run.obj.stuecke.position.y = 0.94 + Math.max(0, flip) * 0.14; run.obj.stuecke.rotation.z = Math.max(0, flip) * 3.14 * (t % 1.85 > 1.7 ? 1 : 0.4); }
        if (Math.random() < 0.35) E.teilchen(PLATZ.skovoroda.x + (Math.random() - 0.5) * 0.14, 0.96, PLATZ.skovoroda.z + (Math.random() - 0.5) * 0.14, (Math.random() - 0.5) * 0.3, 0.6, (Math.random() - 0.5) * 0.3, 0xf2d27a, 0.006, 0.4, 1.5, 0.93);
        if (!run.fuellt) { run.fuellt = true; fuelle('skovoroda', 0.5, id, 0.4); }
    } }; };

    TATEN.abschmecken = (d) => { const gname = gefId(d, 'kastryulya'); return { dauer: 3.2, ort: STAT[gname] || STAT.kastryulya, fn(p, t) {
        const dirL = V(0, -0.85, 0.5); werkzeug(R, 'loeffel', dirL);
        const ziel = lok(gname === 'doska' ? 'kastryulya' : gname, 0.99);
        const tauchen = 1 - sm(0.25, 0.4, p), mund = sm(0.45, 0.72, p) * (1 - sm(0.9, 1, p));
        const imTopf = palmVor(V(ziel.x, 0.99, ziel.z), dirL, 0.3), amMund = V(-0.02, 1.43, 0.2);
        hand(R, imTopf.clone().lerp(V(-0.06, 1.2, 0.34), sm(0.25, 0.45, p)).lerp(amMund, mund)); hand(Lh, V(-0.0, 1.2, 0.22).lerp(REST.L, tauchen).lerp(V(0.03, 1.2, 0.28), mund));
        Z.sLean = bild(0.34, 0.02, mund); kopfZu(bild(0.34, -0.1, mund), 0, bild(0, 0.1, mund));
        Z.launeZiel = p > 0.78 ? (d.laune || 'froh') : 'ok'; Z.erzwingeZu = mund > 0.6 && p < 0.8;
        if (mund > 0.2) { const g = E.gefaesse[gname === 'doska' ? 'kastryulya' : gname]; }
    } }; };

    TATEN.salzen = (d) => ({ dauer: 2.8, ort: STAT[gefId(d, 'kastryulya')] || STAT.kastryulya, fn(p, t) {
        const gname = gefId(d, 'kastryulya'), ziel = lok(gname === 'doska' ? 'kastryulya' : gname, 1.0);
        werkzeug(Lh, 'salzfass', V(0, -1, 0.3));
        const holen = 1 - sm(0.1, 0.38, p), streu = sm(0.38, 0.55, p) * (1 - sm(0.88, 1, p));
        hand(Lh, V(0.14, 1.05, 0.34));
        const an = V(0.12, 1.07, 0.34), ueber = V(ziel.x - 0.02, 1.24, ziel.z - 0.02 + Math.sin(t * 9) * 0.01);
        hand(R, REST.R.clone().lerp(an, sm(0, 0.15, p)).lerp(ueber, sm(0.3, 0.45, p)).lerp(REST.R, sm(0.9, 1, p)));
        Z.sLean = 0.26; kopfZu(0.4, 0.0, 0);
        if (streu > 0.5 && Math.random() < 0.8) { const w = welt(V(ziel.x - 0.02, 1.2, ziel.z - 0.02)); E.teilchen(w.x, w.y, w.z, (Math.random() - 0.5) * 0.08, 0, (Math.random() - 0.5) * 0.08, 0xffffff, 0.007, 0.5, 1, 0.94); }
    } });

    TATEN.kneten = (d) => ({ dauer: 3.8, ort: STAT[gefId(d, 'doska')], fn(p, t) {
        const bx = lok('doska').x;
        if (!run.obj.teig) { const g = new THREE.Group(); const m = new THREE.Mesh(new THREE.SphereGeometry(0.1, 14, 10), new THREE.MeshStandardMaterial({ color: 0xf0e2c0, roughness: 0.9 })); m.userData.einzeln = true; g.add(m); g.userData.einzeln = true; dyn.add(g); run.obj.teig = g; g.position.set(Z.x + bx, 0.946, PLATZ.doska.z); }
        const w = t * 5.2, druck = 0.5 + 0.5 * Math.sin(w);
        hand(R, V(-0.07 + bx, 0.99 + (1 - druck) * 0.09, 0.5 + Math.sin(w) * 0.04)); hand(Lh, V(0.07 + bx, 0.99 + druck * 0.09, 0.5 - Math.sin(w) * 0.04));
        const dg = run.obj.teig; dg.scale.set(1.0 + (druck) * 0.15, 0.55 + (1 - druck) * 0.2, 1.0 - druck * 0.05); dg.position.y = 0.946 + 0.055 * dg.scale.y; dg.rotation.y = Math.sin(w * 0.5) * 0.4;
        Z.sLean = 0.42; Z.sSway = Math.sin(w) * 0.03; kopfZu(0.4, 0, 0);
        if (Math.random() < 0.18) E.teilchen(Z.x + bx + (Math.random() - 0.5) * 0.2, 0.97, PLATZ.doska.z + (Math.random() - 0.5) * 0.12, 0, 0.15, 0, 0xf4efe2, 0.008, 0.9, 0.2, 0.946);
    } });

    TATEN.formen = (d) => ({ dauer: 3.8, ort: STAT[gefId(d, 'doska')], fn(p, t) {
        const bx = lok('doska').x, n = 8;
        if (!run.obj.reihe) { const g = new THREE.Group(); g.userData.einzeln = true; const mt = new THREE.MeshStandardMaterial({ color: 0xf0e2c0, roughness: 0.9 }); for (let i = 0; i < n; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.03, 10, 7), mt); m.scale.set(1, 0.7, 1); m.position.set(-0.18 + (i % 4) * 0.12 + Math.floor(i / 4) * 0.02, 0.03, -0.05 + Math.floor(i / 4) * 0.12); m.userData.einzeln = true; m.visible = false; g.add(m); } dyn.add(g); g.position.set(Z.x + bx + 0.02, 0.946, PLATZ.doska.z - 0.01); run.obj.reihe = g; }
        const fertig = Math.floor(p * n), g = run.obj.reihe; g.children.forEach((m, i) => { m.visible = i < fertig; });
        const cur = Math.min(n - 1, fertig), cx = -0.18 + (cur % 4) * 0.12 + Math.floor(cur / 4) * 0.02, cz = 0.53 - 0.05 + Math.floor(cur / 4) * 0.12;
        const w = t * 6;
        hand(R, V(cx - 0.02 + bx + 0.0, 1.0 + Math.abs(Math.sin(w)) * 0.03, cz - 0.02)); hand(Lh, V(cx + 0.04 + bx, 1.0 + Math.abs(Math.cos(w)) * 0.03, cz + 0.0));
        Z.sLean = 0.44; kopfZu(0.42, 0, 0);
    } });

    TATEN.ziehen_lassen = (d) => { const gname = gefId(d, 'kastryulya'); return { dauer: 3.0, ort: STAT[gname] || STAT.kastryulya, fn(p, t) {
        const ziel = lok(gname === 'doska' ? 'kastryulya' : gname, 1.08);
        if (!run.deckel) { run.deckel = true; const g = new THREE.Group(); g.userData.einzeln = true; const Q = sammler(k, { eltern: g }); MODELL.kryshka(Q.ort(0, 0, 0, 0, 1), THREE); Q.fertig('deckel'); dyn.add(g); run.bleibt.push(g); run.deckelG = g; g.visible = false; }
        const auf = sm(0.15, 0.45, p), tuch = sm(0.5, 0.9, p);
        const dg = run.deckelG; dg.visible = p > 0.12; dg.position.set(Z.x + ziel.x, bild(1.3, 1.07, auf) , Z.z + ziel.z); dg.rotation.x = 0;
        if (p < 0.45) { hand(R, V(ziel.x - 0.1, bild(1.3, 1.1, auf), ziel.z - 0.1)); hand(Lh, V(ziel.x + 0.15, 1.03, ziel.z)); }
        else { werkzeug(Lh, 'tuch', V(0, -1, 0.2)); hand(R, V(-0.1 + Math.sin(t * 6) * 0.04, 1.0, 0.25)); hand(Lh, V(0.05 + Math.cos(t * 6) * 0.04, 1.0, 0.27)); }
        Z.sLean = bild(0.3, 0.05, tuch); kopfZu(bild(0.3, 0, tuch), bild(0, -0.9, sm(0.7, 0.95, p)), 0);
    } }; };

    TATEN.kuehlen = (d) => ({ dauer: 3.4, ort: STAT.kholodilnik, fn(p, t) {
        const id = zutatId(d);
        if (!run.obj.teller) { const g = new THREE.Group(); g.userData.einzeln = true; const Q = sammler(k, { eltern: g }); MODELL.teller(Q.ort(0, 0, 0), THREE); Q.fertig('t'); dyn.add(g); run.obj.teller = g; run.bleibt.push(g); if (id) { const it = neu('geschnitten', id, g, 'x'); it.position.y = 0.024; it.scale.setScalar(0.8); run.bleibt.push(it); } }
        const hin = sm(0.15, 0.6, p), zurueck = sm(0.75, 1, p);
        // Vera-lokal: nach vorn = Westen. Ablage auf dem dritten Brett (x 2,1 | z −5,05 | y 0,88)
        const von = V(0, 1.05, 0.34), ziel = V(0.0, 1.6, 0.62);
        const pos = von.clone().lerp(ziel, hin);
        hand(R, pos.clone().add(V(-0.1, 0.08 * (1 - hin), 0)).lerp(REST.R, zurueck)); hand(Lh, pos.clone().add(V(0.1, 0.08 * (1 - hin), 0)).lerp(REST.L, zurueck));
        const g = run.obj.teller; const w = welt(V(0, 0, 0)); const ab = sm(0.55, 0.62, p);
        const tw = welt(pos.clone().add(V(0, -0.1 * (1 - ab), 0)));
        g.position.copy(ab > 0.99 || p > 0.62 ? V(2.1, 1.572, -5.0) : tw);
        Z.sLean = 0.35; kopfZu(0.2, 0, 0);
    } });

    TATEN.backen = (d) => ({ dauer: 4.6, ort: STAT.dukhovka, fn(p, t, c) {
        const id = zutatId(d);
        R0.updateMatrixWorld(true);
        const lw = (x, y, z) => R0.worldToLocal(V(x, y, z));
        if (!run.obj.blech) {
            const g = new THREE.Group(); g.userData.einzeln = true; const Q = sammler(k, { eltern: g });
            Q.box(0.4, 0.015, 0.34, F.stahlDunkel, 0, 0, 0); Q.box(0.4, 0.04, 0.012, F.stahlDunkel, 0, 0, 0.17); Q.box(0.4, 0.04, 0.012, F.stahlDunkel, 0, 0, -0.17);
            Q.fertig('blech'); dyn.add(g); run.obj.blech = g; const it = neu('ding', id || 'testo', g, 'x'); it.position.y = 0.015; g.visible = false;
        }
        const th = Math.atan2(0.42, 0), auf = sm(0.04, 0.26, p) * (1 - sm(0.72, 0.9, p)), w = auf * 1.45;
        B.ofen && (B.ofen.tuer.rotation.x = w);
        const handle = lw(6.2, 1.0 + 0.42 * Math.cos(w), -4.888 + 0.42 * Math.sin(w) + 0.04);
        const koerper = lw(R0.position.x, 1.02, R0.position.z).add(V(0, 0, 0)); koerper.set(0, 1.02, 0.4);
        const innen = lw(6.2, 1.04, -5.12);
        const rein = sm(0.42, 0.62, p), nimm = sm(0.26, 0.36, p);
        const tray = koerper.clone().lerp(innen, rein);
        const mitTray = p > 0.28 && p < 0.66;
        if (mitTray) { hand(R, tray.clone().add(V(-0.15, 0.0, 0.0))); hand(Lh, tray.clone().add(V(0.15, 0.0, 0.0))); }
        else { hand(R, handle); hand(Lh, p < 0.28 ? REST.L : p > 0.66 ? REST.L : REST.L); }
        const bg = run.obj.blech; bg.visible = p > 0.28 && p < 0.99;
        bg.position.copy(p < 0.62 ? R0.localToWorld(tray.clone().add(V(0, -0.02, 0))) : V(6.2, 1.04, -5.12)); bg.rotation.y = Z.ry;
        Z.sLean = 0.2 + auf * 0.1; kopfZu(0.2, 0, 0);
        if (B.ofen) { B.ofen.glut.visible = p > 0.62 && auf > 0.1; B.ofen.lampe.visible = p > 0.85; }
    } });

    TATEN.servieren = (d) => ({ dauer: 3.6, ort: STAT.tarelka, fn(p, t) {
        const id = Z.gericht || zutatId(d);
        if (!run.obj.teller) {
            const g = new THREE.Group(); g.userData.einzeln = true; const Q = sammler(k, { eltern: g }); MODELL.teller(Q.ort(0, 0, 0, 0, 1.15), THREE); Q.fertig('serv'); dyn.add(g); run.obj.teller = g;
            if (id) { const it = neu('gericht', id, g, 'x'); it.position.y = 0.01; it.scale.setScalar(0.95); }
        }
        const heb = sm(0, 0.3, p), schieb = sm(0.35, 0.62, p), geh = sm(0.7, 1, p);
        const hoch = V(0, bild(1.0, 1.18, heb), bild(0.5, 0.48, heb));
        const pos = hoch.clone().lerp(V(0, 0.99, 0.64), schieb);
        hand(R, pos.clone().add(V(-0.13, 0.0, 0)).lerp(V(-0.13, 1.05, 0.15), geh)); hand(Lh, pos.clone().add(V(0.13, 0.0, 0)).lerp(V(0.2, 1.2, 0.2), geh));
        const sx = Z.x, g = run.obj.teller;
        if (schieb < 0.999) g.position.copy(welt(pos.clone().add(V(0, -0.075, 0)))); else g.position.set(sx + 0.0, 0.92, PLATZ.kastryulya.z + 0.1 + sm(0.62, 1, p) * 0.3);
        Z.sLean = bild(0.2, 0.48, schieb) * (1 - geh * 0.9); kopfZu(bild(0.15, 0.3, schieb), 0, 0); Z.launeZiel = p > 0.65 ? 'froh' : 'ok';
        E.dampfQuelle('serv', g.position.x, 1.0, g.position.z, p > 0.15 ? 4 : 0, 0.1);
        if (p > 0.99) { run.bleibt.push(g); delete run.obj.teller; }
    } });

    // ----------------------------------------------------------- Ablauf
    function kochen(d) {
        if (!d) { zurRuhe(); return { dauer: 0 }; }
        abraeumen(false); run.fuellt = run.fuellt2 = run.fuellt3 = false; werkzeugWeg(); beruhige();
        const bau = (TATEN[d.tat] || TATEN.zeig)(d);
        const ort = bau.ort || [Z.x, Z.z, Z.ry];
        const laenge = bau.ort ? gehe(ort) : 0;
        const walk = bau.ort ? Math.min(1.7, laenge / 1.3 + 0.3) : 0;
        let dauer = clamp(walk + bau.dauer, 2.5, 6.0), act = dauer - walk;
        if (bau.ort && laenge < 0.05) { Z.sry = ort[2]; }
        Object.assign(run, { aktiv: true, fn: bau.fn, t0: performance.now() / 1000, walk, act, tat: d.tat, endet: false, pos: ort });
        if (!bau.ort) { Z.weg = []; }
        return { dauer };
    }
    function beruhige() { E.dampfQuelle('serv', 0, 0, 0, 0); Object.values(E.ringe).forEach(r => { r.visible = false; }); ['kastryulya', 'skovoroda'].forEach(n => { E.dampfQuelle(n, 0, 0, 0, 0); if (E.gefaesse[n]) E.gefaesse[n].blasen = 0; }); }
    function zurRuhe() { run.aktiv = false; abraeumen(false); werkzeugWeg(); beruhige(); Z.sLean = 0.12; Z.sSway = 0; Z.sTwist = 0; kopfZu(0, 0, 0); Z.launeZiel = 'ok'; Z.weg = []; }
    function gericht(id) {
        abraeumen(true); run.aktiv = false; werkzeugWeg(); beruhige(); E.leer(); Z.inhalt = {}; Z.gericht = id || null; Z.fort = 0;
        if (B.ofen) { B.ofen.glut.visible = false; B.ofen.lampe.visible = false; B.ofen.tuer.rotation.x = 0; }
        Z.sLean = 0.12; Z.launeZiel = 'ok';
        if (Z.deckelAuf) Z.deckelAuf = false;
    }

    // ----------------------------------------------------------- Bild für Bild
    const viewer = V(4.3, 1.6, -0.9);
    function update(dt, zeit) {
        const jetzt = performance.now() / 1000;
        // Laufen
        let geht = false;
        if (Z.weg.length) {
            const p = Z.weg[0], dx = p.x - Z.x, dz = p.z - Z.z, l = Math.hypot(dx, dz), v = 1.5 * dt;
            geht = true;
            if (l <= v) { Z.x = p.x; Z.z = p.z; Z.weg.shift(); } else { Z.x += dx / l * v; Z.z += dz / l * v; Z.sry = Math.atan2(dx, dz); }
        } else if (run.pos) Z.sry = run.pos[2];
        let dr = Z.sry - Z.ry; while (dr > Math.PI) dr -= Math.PI * 2; while (dr < -Math.PI) dr += Math.PI * 2;
        Z.ry += dr * Math.min(1, dt * 6);
        Z.bob = geht ? Math.abs(Math.sin(zeit * 9)) * 0.012 : 0;
        R0.position.set(Z.x, Z.bob, Z.z); R0.rotation.y = Z.ry;
        // Handlung oder Ruhe
        const parkt = !Z.weg.length;
        Z.sSway = 0; Z.sTwist = 0; Z.sKr = 0; Z.sKn = 0; Z.sKy = 0; Z.launeZiel = Z.basis; Z.erzwingeZu = false;
        if (run.aktiv) {
            const t = jetzt - run.t0 - run.walk;
            if (t >= 0 && parkt) { const tt = Math.min(t, run.act); const p = clamp(tt / run.act); run.fn(p, tt); if (t >= run.act) run.endet = true; }
            else { hand(R, REST.R); hand(Lh, REST.L); Z.sLean = 0.12; kopfZu(0, 0, 0); }
        } else {
            const t = zeit; hand(R, V(-0.13 + Math.sin(t * 0.6) * 0.01, 0.98, 0.2)); hand(Lh, V(0.13 + Math.cos(t * 0.5) * 0.01, 0.98 + Math.sin(t * 0.8) * 0.004, 0.2));
            Z.sLean = 0.12 + Math.sin(t * 1.1) * 0.01; Z.sTwist = Math.sin(t * 0.3) * 0.03;
        }
        // Blick zum Betrachter (wenn nichts anderes verlangt: kopfZu setzt ky ≠ 0 → Vorrang)
        tmp.copy(viewer); R0.worldToLocal(tmp);
        const zuMir = clamp(Math.atan2(tmp.x, tmp.z), -1.0, 1.0);
        const frei = Math.abs(Z.sKy) < 0.001;
        const ky = frei ? zuMir * (run.aktiv && !run.endet ? 0.3 : 0.8) : Z.sKy;
        // Glätten
        const a = 1 - Math.exp(-dt * 11), b = 1 - Math.exp(-dt * 7);
        arme.forEach(h => h.ziel.lerp(h.soll, a * (run.aktiv ? 1 : 0.6)));
        Z.lean += (Z.sLean - Z.lean) * b; Z.twist += (Z.sTwist - Z.twist) * b; Z.sway += (Z.sSway - Z.sway) * b;
        Z.kn += (Z.sKn - Z.kn) * b; Z.ky += (ky - Z.ky) * b; Z.kr += (Z.sKr - Z.kr) * b;
        huefte.rotation.set(Z.lean + Math.sin(zeit * 1.7) * 0.004, Z.twist, Z.sway);
        kopf.rotation.set(Z.kn - Z.lean * 0.7, Z.ky - Z.twist * 0.6, Z.kr);
        // Gesicht
        Z.nextBlink -= dt; if (Z.nextBlink < 0) { Z.blinzel = 0.14; Z.nextBlink = 2.5 + Math.random() * 3; }
        Z.blinzel = Math.max(0, Z.blinzel - dt);
        if (Z.launeZiel !== Z.laune) Z.laune = Z.launeZiel;
        const zu = Z.blinzel > 0 || Z.erzwingeZu;
        gesichtMat.map = gesichter[Z.laune][zu ? 1 : 0];
        // Arme
        R0.updateMatrixWorld(true);
        arme.forEach(loese); huefte.updateMatrixWorld(true);
        arme.forEach(h => { h.ellbogen.updateMatrixWorld(true); richteWerkzeug(h); });
        // Kippen der Kanne
        if (R.tool && R.tool === W.kanne) { R.tool.rotation.x = 0; const kp = R.tool.userData.kippe || 0; R.griff.quaternion.multiply(qa.setFromAxisAngle(V(1, 0, 0), kp * 1.1)); }
        // Zonen/Punkte für Sprechblase und Antippen
        kopf.getWorldPosition(kopfPunkt); kopfPunkt.y += 0.2;
        if (B.vera) { B.vera.min.set(Z.x - 0.27, 0, Z.z - 0.22); B.vera.max.set(Z.x + 0.27, 1.8, Z.z + 0.28); }
        if (B.fartuk) { B.fartuk.min.set(Z.x - 0.14, 0.45, Z.z + 0.04); B.fartuk.max.set(Z.x + 0.14, 1.36, Z.z + 0.32); }
        if (B.messerBrett) B.messerBrett.visible = !(R.tool === W.messer || (run.aktiv && run.obj.ganz));
        return run.aktiv && !run.endet || geht || Z.weg.length > 0;
    }
    function platz(fuer) {
        const P = {
            kochen: { x: 4.3, z: -1.15, dreh: 0, neig: -0.1 }, uhr: { x: 5.3, z: -1.7, dreh: -0.2, neig: 0.12 }, tisch: { x: 3.95, z: -0.27, dreh: -Math.PI / 2, neig: -0.52 },
            produkty: { x: 3.4, z: -2.0, dreh: 0.4, neig: 0.0 }, wecker: { x: 5.1, z: -1.4, dreh: 0.1, neig: -0.35 }, zeiten: { x: 4.3, z: -1.2, dreh: 0, neig: -0.05 },
            obed: { x: 3.55, z: -0.25, dreh: -Math.PI / 2, neig: -0.2 }, vkus: { x: 4.3, z: -1.15, dreh: 0, neig: -0.1 }, zdorovye: { x: 4.3, z: -1.15, dreh: 0, neig: -0.1 },
        };
        return P[fuer] || P.kochen;
    }
    return {
        wurzel: R0, kopfPunkt, update, kochen, gericht, platz, viewer, Z, run,
        laune(l) { Z.basis = l || 'ok'; Z.launeZiel = Z.basis; Z.laune = Z.basis; },
        zeig(id) { return id ? kochen({ tat: 'zeig', was: [id] }) : (zurRuhe(), { dauer: 0 }); },
        servierenAn(id) { Z.gericht = id; },
        ende() { abraeumen(true); },
    };
}
