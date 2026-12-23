// Klassenzimmer in 3D (Modul shkola). Raum, Möbel und gebackenes Licht kommen als Blender-Modell
// (werkzeuge/schule_blender/LIESMICH.md, Lagen dort verbindlich). Hier: Klickflächen, Wege, Standplätze, Menschen und alles Bewegte –
// Wandtafel mit laufendem Unterricht (raum3d_tafel.js), Uhr, Schulhof vor den Fenstern.
// Regel: Alles lässt sich antippen und hat einen Namen – Wörter als k.hotspot('hs-<id>'), Drumherum als k.zone('<id>') (inhalt.umgebung).
import { ladeModelle, stelleAuf } from '/static/raum3d_modell.js';
import { leute } from '/static/raum3d_leute.js';
import { wandtafel, TAFEL, STAND } from './raum3d_tafel.js';

const X1 = -4.6, X2 = 4.6, Z1 = -3.8, Z2 = 3.8, H = 3.3, PI = Math.PI;
const SPALTEN = [-2.7, -0.75, 1.25], REIHEN = [-0.7, 0.7, 2.1], FENSTER = [-2.2, 0, 2.2];

let daten = null;
export async function vorab() { daten = daten || await ladeModelle('/module/shkola/modell/', ['schule']); }

export default function (k) {
    const { THREE } = k, q = k.quader;
    const modelle = stelleAuf(k, daten);
    k.grenzen(-4.2, -3.3, 4.3, 3.5);

    const VOR_TAFEL = [0.25, -1.7], AM_PULT = [3.3, -1.45], AN_KARTE = [3.2, -1.3], AN_TUER = [3.4, 2.4], AM_FENSTER = [-3.75, 0], AM_SCHRANK = [-3.4, 3.1], AN_GARDEROBE = [0.2, 3.05],
        AN_BANK = [1.25, -1.35], AN_ZEITUNG = [2.2, 2.6], UEBERBLICK = [2.6, 2.9];
    const wort = (id, platz, ...boxen) => boxen.forEach(b => k.hotspot('hs-' + id, q(...b), platz));
    const name = (id, ...boxen) => boxen.forEach(b => k.zone(id, q(...b)));

    // ------------------------------------------------------------------ Tafelwand
    wort('doska', VOR_TAFEL, [-2.22, 0.84, Z1 - 0.02, 2.72, 2.53, -3.7]);
    wort('mel', VOR_TAFEL, [-0.98, 0.79, -3.76, -0.4, 0.89, -3.58]);
    name('gubka', [1.05, 0.79, -3.76, 1.35, 0.91, -3.58]);
    name('chasy', [2.95, 2.45, Z1, 3.35, 2.85, -3.7]);
    wort('zvonok', AM_PULT, [3.72, 2.34, Z1, 3.98, 2.68, -3.66]);
    name('alfavit', [-2.2, 2.9, Z1, 2.7, 3.16, -3.75]);
    name('lampa', [-1.17, 2.6, Z1, 1.67, 2.72, -3.25]);
    name('kalendar', [3.31, 1.45, Z1, 3.69, 1.92, -3.76]);
    name('risunok', [-4.18, 1.46, Z1, -2.76, 2.54, -3.76]);
    name('tsvetok', [-4.54, 0, -3.74, -3.86, 1.45, -3.06]);

    // ------------------------------------------------------------------ Lehrertisch
    name('stol_uchitelya', [2.75, 0, -2.75, 4.15, 0.755, -2.1]);
    wort('globus', AM_PULT, [3.74, 0.75, -2.62, 4.08, 1.21, -2.29]);
    wort('zhurnal', AM_PULT, [3.04, 0.75, -2.56, 3.34, 0.79, -2.2]);
    wort('ruchki', AM_PULT, [3.44, 0.75, -2.69, 3.56, 0.95, -2.57]);
    name('yabloko', [3.41, 0.75, -2.28, 3.53, 0.87, -2.16]);
    name('vaza', [2.78, 0.75, -2.75, 3.08, 1.15, -2.45]);
    name('stul', [3.22, 0, -3.41, 3.68, 0.98, -2.92]);

    // ------------------------------------------------------------------ Schulbänke
    SPALTEN.forEach((x, i) => REIHEN.forEach((z, j) => {
        const platz = [x === -2.7 ? -1.72 : x === -0.75 ? 0.25 : 2.4, z];
        wort('parta', platz, [x - 0.6, 0.02, z - 0.25, x + 0.6, 0.68, z + 0.25]);
        name('stul', ...[-0.3, 0.3].map(d => [x + d - 0.19, 0, z + 0.27, x + d + 0.19, 0.84, z + 0.7]));
    }));
    wort('uchebniki', AN_BANK, [0.67, 0.655, -0.91, 0.91, 0.77, -0.63]);
    wort('tetradi', AN_BANK, [0.93, 0.655, -0.89, 1.14, 0.72, -0.63]);
    wort('karandashi', AN_BANK, [1.15, 0.655, -0.91, 1.28, 0.88, -0.79]);
    wort('ruchki', AN_BANK, [1.31, 0.655, -0.94, 1.49, 0.71, -0.7]);
    wort('lineyka', AN_BANK, [1.03, 0.655, -0.62, 1.37, 0.69, -0.53]);
    wort('lastik', AN_BANK, [1.39, 0.655, -0.64, 1.5, 0.71, -0.56]);
    wort('ryukzak', [2.7, -0.4], [1.85, 0, -0.7, 2.24, 0.45, -0.33]);

    // ------------------------------------------------------------------ Ostwand
    wort('karta', AN_KARTE, [4.5, 1.27, -2.97, X2 + 0.02, 2.88, -0.83]);
    name('dver', [4.5, 0, 1.84, X2 + 0.08, 2.63, 3.06]);
    name('ruchka_dveri', [4.46, 0.94, 1.98, X2, 1.13, 2.16]);
    name('portret', [4.54, 1.87, -0.76, X2, 2.41, -0.3], [4.54, 1.87, -0.26, X2, 2.41, 0.2], [4.54, 1.87, 0.24, X2, 2.41, 0.7]);
    name('pravila', [4.54, 1.24, -0.43, X2, 1.81, 0.37]);
    name('raspisanie', [4.54, 1.37, 1.05, X2, 1.95, 1.73]);
    name('vyklyuchatel', [4.55, 1.27, 1.72, X2, 1.41, 1.83]);
    name('risunok', [4.54, 1.46, 3.14, X2, 1.78, 3.62]);

    // ------------------------------------------------------------------ Westwand: Fenster
    FENSTER.forEach(z => {
        // Das mittlere Fenster gibt den Blick frei (Baum, Schulhof): dort zählt nur der Rahmen als Fenster
        if (z) wort('okno', [AM_FENSTER[0], z], [-4.85, 0.95, z - 0.85, -4.6, 2.75, z + 0.85]);
        else wort('okno', AM_FENSTER, [-4.85, 0.95, -0.85, -4.6, 2.75, -0.7], [-4.85, 0.95, 0.7, -4.6, 2.75, 0.85], [-4.85, 0.95, -0.7, -4.6, 1.08, 0.7], [-4.85, 2.3, -0.7, -4.6, 2.75, 0.7], [-4.85, 0.95, -0.06, -4.6, 2.75, 0.06]);
        name('podokonnik', [-4.82, 0.88, z - 0.92, -4.35, 0.955, z + 0.92]);
        name('batareya', [X1, 0, z - 0.67, -4.44, 0.79, z + 0.78]);
        name('zanaveska', [-4.58, 0.96, z - 1.03, -4.42, 2.92, z - 0.59], [-4.58, 0.96, z + 0.59, -4.42, 2.92, z + 1.03]);
        name('tsvetok', [-4.77, 0.95, z - 0.51, -4.49, 1.3, z - 0.21], [-4.77, 0.95, z + 0.24, -4.49, 1.28, z + 0.52]);
    });

    [[0.475, 1.15], [0.585, 0.85], [0.31, 1.1], [0.76, 1.05], [0.2, 0.9], [0.86, 0.9]].forEach(([u, g]) => {              // Birken aus malHof
        const z = 11 - 22 * u, y = 1 + 1.77 * g; name('derevo', [-7.75, y - 1.3 * g, z - 0.95 * g, -7.65, y + 1.3 * g, z + 0.95 * g], [-7.75, 0, z - 0.12, -7.65, y, z + 0.12]);
    });
    name('dvor', [-7.85, -1.4, -11, -7.72, 4.9, 11]);

    // ------------------------------------------------------------------ Südwand
    name('shkaf', [-4.32, 0, 3.38, -2.47, 2.11, Z2]);
    name('knigi', ...[[0.09, 0.48], [0.53, 0.92], [0.97, 1.36], [1.41, 1.7], [1.74, 2.04]].map(([u, o]) => [-4.24, u, 3.35, -2.55, o, 3.7]));
    name('kubok', [-4.15, 2.11, 3.5, -3.89, 2.37, 3.66]);
    name('korobka', [-3.73, 2.11, 3.43, -3.27, 2.33, 3.75]);
    name('veshalka', [-1.8, 1.5, 3.55, 0.6, 1.73, Z2]);
    name('kurtka', ...[-1.56, -1.08, -0.6, -0.12, 0.36].map(x => [x - 0.22, 0.88, 3.6, x + 0.22, 1.51, Z2]));
    name('shapka', [-1.43, 1.72, 3.55, -1.17, 1.92, Z2], [0.07, 1.72, 3.55, 0.33, 1.92, Z2]);
    name('sharf', [-0.92, 0.95, 3.57, -0.77, 1.55, Z2]);
    name('skameyka', [-1.8, 0, 3.38, 0.6, 0.38, 3.78]);
    name('meshok', ...[-1.48, -1.02, -0.2, 0.23].map(x => [x - 0.1, 0.05, 3.34, x + 0.1, 0.36, 3.46]));
    name('korzina', [4.14, 0, 1.43, 4.47, 0.4, 1.76]);
    name('stengazeta', [1.06, 1.17, 3.75, 2.34, 2.08, Z2]);
    name('tsifry', [-1.74, 2.4, 3.75, 0.54, 3.06, Z2]);
    name('risunok', [2.44, 1.14, 3.75, 4.49, 2.07, Z2], [1.09, 2.14, 3.75, 2.36, 2.58, Z2], [-4.13, 2.53, 3.75, -2.72, 2.96, Z2]);

    // ------------------------------------------------------------------ Hülle
    for (const x of [-2.7, 0, 2.7]) for (const z of [-1.5, 1.7]) name('lampa', [x - 0.17, 2.56, z - 0.17, x + 0.17, H, z + 0.17]);
    name('potolok', [X1, H - 0.02, Z1, X2, H + 0.06, Z2]);
    name('plintus', [X1, 0, Z1 - 0.05, X2, 0.11, Z1 + 0.03], [X1, 0, Z2 - 0.03, X2, 0.11, Z2 + 0.05], [X2 - 0.03, 0, Z1, X2 + 0.05, 0.11, Z2], [X1 - 0.05, 0, Z1, X1 + 0.03, 0.11, Z2]);
    name('stena', [X1, 0.1, Z1 - 0.06, X2, H, Z1 + 0.01], [X1, 0.1, Z2 - 0.01, X2, H, Z2 + 0.06], [X2 - 0.01, 0.1, Z1, X2 + 0.06, H, Z2],
        [X1 - 0.3, 0.1, Z1, X1 + 0.01, 0.95, Z2], [X1 - 0.3, 2.75, Z1, X1 + 0.01, H, Z2], ...[[Z1, -3.05], [-1.35, -0.85], [0.85, 1.35], [3.05, Z2]].map(([a, b]) => [X1 - 0.3, 0.95, a, X1 + 0.01, 2.75, b]));

    // ------------------------------------------------------------------ Wege
    SPALTEN.forEach(x => k.hindernis(x - 0.6, -0.95, x + 0.6, 2.8));
    k.hindernis(2.75, -3.4, 4.15, -2.1); k.hindernis(1.84, -3.4, 2.26, -2.95); k.hindernis(-4.3, 3.35, -2.5, Z2); k.hindernis(-1.8, 3.35, 0.6, Z2); k.hindernis(1.86, -0.63, 2.24, -0.37); k.hindernis(4.15, 1.45, 4.45, 1.75); k.hindernis(-4.54, -3.74, -3.86, -3.06);
    [[0.25, -1.7], [0.25, 0], [0.25, 1.4], [0.25, 3.05], [-1.72, -1.6], [-1.72, 0], [-1.72, 1.4], [-1.72, 3.05], [-3.75, -1.6], [-3.75, 0], [-3.75, 1.4], [-3.6, 3.05], [2.7, -1.5], [2.7, 0], [2.7, 1.4], [2.7, 3.05], [3.6, 0.6], [1.5, -2.4], [-1.7, -2.6]].forEach(p => k.wegpunkt(...p));

    // ------------------------------------------------------------------ Menschen: Lehrerin und Kinder
    const { mensch, schaut } = leute(k);
    const lehrerin = mensch({ x: 2.05, z: -3.15, ry: -0.25, frau: true, haar: 0x6b4128, brauen: '#5a3822', oben: 0x2f5d73, aermel: 0x2f5d73, hose: 0x2b2f3a, kragen: 0xf6f1e6, arme: 'vor' });
    wort('uchitelnitsa', VOR_TAFEL, [1.75, 0, -3.4, 2.35, 1.84, -2.8]);
    const KIND = 0.8, kinder = [
        { x: -0.45, z: -0.22, name: 'Миша', o: { haar: 0x8a5a2c, brauen: '#6d4520', oben: 0xf4f1ea, hose: 0x2f3b52, krawatte: 0xb6402f } },
        { x: 1.55, z: -0.22, name: 'Маша', o: { frau: true, haar: 0xd9ae5f, brauen: '#a47c3a', oben: 0xf4f1ea, hose: 0x374a6b, halstuch: 0xc8452f } },
        { x: -3.0, z: -0.22, name: 'Петя', o: { haar: 0x2f221a, brauen: '#2a1c14', oben: 0x6f8fb2, hose: 0x2f3b52 } },
        { x: 0.95, z: 1.18, name: 'Аня', o: { frau: true, haar: 0x5a2f1c, brauen: '#4a2618', oben: 0xd98a94, hose: 0x374a6b } },
        { x: -2.4, z: 1.18, name: '', o: { frau: true, haar: 0x3a2418, brauen: '#2a1a10', oben: 0x7aa37a, hose: 0x374a6b } },
        { x: -1.05, z: 2.58, name: '', o: { haar: 0xb5622e, brauen: '#8a4a22', oben: 0xe0b04a, hose: 0x2f3b52 } },
    ].map(p => {
        const m = mensch({ x: p.x, z: p.z, ry: PI, sitzt: true, beine: true, arme: 'vor', ...p.o });
        m.g.scale.setScalar(KIND); m.g.position.y = 0.05; m.kopfPunkt.y = 0.05 + (m.y + 0.2) * KIND;
        wort(p.o.frau ? 'uchenitsa' : 'uchenik', [p.x < -2 ? -1.72 : p.x < 0 ? 0.25 : 2.5, p.z], [p.x - 0.2, 0.44, p.z - 0.18, p.x + 0.2, 1.24, p.z + 0.17]);
        // Arm, der sich meldet, wenn das Kind an der Reihe ist
        const arm = new THREE.Group(), stoff = k.stoff(p.o.oben, 0.8);
        const a = new THREE.Mesh(new THREE.CapsuleGeometry(0.036, 0.36, 3, 8), stoff), h = new THREE.Mesh(new THREE.SphereGeometry(0.042, 10, 8), k.stoff(0xe9bc9c, 0.6));
        a.position.y = 0.2; h.position.y = 0.44; arm.add(a, h); arm.traverse(n => { n.userData.einzeln = true; });
        arm.position.set(p.x + 0.17, 0.86, p.z); arm.rotation.z = -0.12; arm.visible = false; k.szene.add(arm); k.entsorge(a.geometry, h.geometry);
        return { ...m, name: p.name, arm, fuss: 0.05 };
    });
    const ohne = (s) => String(s || '').replace(/\u0301/g, '');
    let redet = null, redezeit = 0;
    function spricht(wer) {
        const n = ohne(wer), kind = kinder.find(p => p.name && n.startsWith(p.name));
        kinder.forEach(p => { p.arm.visible = p === kind; p.g.position.y = p.fuss; });
        redet = kind || (n ? lehrerin : null); redezeit = 0; k.fordere(2);
    }

    // ------------------------------------------------------------------ Gemaltes: Tafel, Uhr, Schulhof
    const tafel = wandtafel(k, spricht);
    const flaeche = (geo, malB, malH) => {
        const c = document.createElement('canvas'); c.width = malB; c.height = malH;
        const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
        const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tex })); m.userData.einzeln = true; k.fest.add(m); k.entsorge(tex, m.material, geo);
        return { c: c.getContext('2d'), tex, m };
    };
    const blatt = flaeche(new THREE.CircleGeometry(0.182, 36), 256, 256); blatt.m.position.set(3.15, 2.65, -3.735);
    const aus = flaeche(new THREE.PlaneGeometry(22, 6.2), 2048, 577);           // steht 3 m draußen: beim Gehen verschiebt sich das Bild wie echt
    aus.m.position.set(-7.7, 1.75, 0); aus.m.rotation.y = PI / 2; malHof(aus.c, 2048, 577); aus.tex.needsUpdate = true;
    let minute = -1;

    // Schulklingel: rüttelt, solange es läutet
    const glocke = new THREE.Mesh(new THREE.SphereGeometry(0.03, 10, 8), k.stoff(0xd8b04a, 0.3, 0.8)); glocke.position.set(3.85, 2.42, -3.7); glocke.userData.einzeln = true; k.szene.add(glocke); k.entsorge(glocke.geometry);
    let laeutet = 0;

    const start = { x: 3.3, z: 3.0, dreh: 0.62, neig: -0.1 };
    return {
        start,
        umgebungVon: [0, 1.6, 0], umgebungStaerke: 1.2,
        boden: 'pol',
        orteHilfe: 'oben den <strong>Platz</strong> wählen',
        orte: [
            { ru: 'Класс', de: 'Klassenzimmer (Überblick)', ...start },
            { ru: 'Доска́', de: 'Tafel', ...STAND },
            { ru: 'Стол', de: 'Lehrertisch', x: 3.3, z: -1.2, dreh: 0, neig: -0.3 },
            { ru: 'Ка́рта', de: 'Landkarte', x: 2.6, z: -1.7, dreh: -PI / 2, neig: 0.05 },
            { ru: 'Па́рта', de: 'Schulsachen', x: 1.25, z: -1.4, dreh: PI, neig: -0.8 },
            { ru: 'Окно́', de: 'Fenster zum Schulhof', x: -3.0, z: -1.7, dreh: PI / 2, neig: -0.05 },
            { ru: 'Шкаф', de: 'Bücherschrank', x: -3.4, z: 2.95, dreh: PI, neig: -0.1 },
            { ru: 'Ве́шалка', de: 'Garderobe und Wandzeitung', x: 0.25, z: 1.7, dreh: PI, neig: -0.1 },
        ],
        stufen: { entdecken: start, hoeren: start, einkaufen: { x: 1.4, z: -1.6, dreh: PI, neig: -0.6 }, urok: { ...STAND }, unterricht: { x: 0.9, z: -0.9, dreh: -0.25, neig: -0.02 }, rechnen: { ...STAND }, literatur: { x: 0.25, z: 0.3, dreh: 0, neig: -0.05 }, stundenplan: { ...STAND } },
        figuren: { uchitelnitsa: lehrerin.kopfPunkt },
        jedesBild(dt, zeit, s) {
            schaut([lehrerin], dt, s);
            tafel.jedesBild(dt, s);
            const jetzt = new Date();
            if (jetzt.getMinutes() !== minute) { minute = jetzt.getMinutes(); malUhr(blatt.c, 256, jetzt); blatt.tex.needsUpdate = true; k.fordere(1); }
            if (redet && redezeit < 2.4) {                                      // wer spricht, wippt kurz
                redezeit += Math.min(dt, 0.1);
                const w = Math.max(0, 1 - redezeit / 2.4); redet.g.rotation.z = Math.sin(redezeit * 9) * 0.012 * w;
                if (redet.arm) redet.arm.rotation.z = -0.12 + Math.sin(redezeit * 7) * 0.12 * w;
                k.fordere(1);
            }
            if (laeutet > 0) { laeutet = Math.max(0, laeutet - dt); glocke.position.x = 3.85 + (laeutet ? Math.sin(performance.now() / 14) * 0.02 : 0); k.fordere(1); }
        },
        stufe(n) { tafel.stufe(n); },
        aktion(n, d) {
            if (n === 'platz') return { ...STAND };
            if (n === 'leinwand') { tafel.leinwand(d); return true; }
            if (n === 'bild') { tafel.bild(); return true; }
            if (n === 'spricht') { spricht(d); return true; }
            if (n === 'klingeln') { laeutet = 1.4; k.fordere(2); return true; }
        },
        fertig() { modelle.spiegelungen({ schule: [0.3, 1.6, 0.4] }, { weit: 16, kasten: { schule: [[X1, 0, Z1], [X2, H, Z2]] } }); },
        ende() { tafel.ende(); },
    };
}

// ---------------------------------------------------------------- Malen
function malUhr(c, n, zeit) {
    const m = n / 2, r = m * 0.97; c.fillStyle = '#fbf8ee'; c.beginPath(); c.arc(m, m, r, 0, 7); c.fill();
    c.fillStyle = '#23303a'; c.font = `700 ${n * 0.13}px Manrope, sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle';
    for (let i = 1; i <= 12; i++) { const w = i * Math.PI / 6; c.fillText(i, m + Math.sin(w) * r * 0.78, m - Math.cos(w) * r * 0.78); }
    const z = (w, l, b, f) => { c.strokeStyle = f; c.lineWidth = b; c.lineCap = 'round'; c.beginPath(); c.moveTo(m, m); c.lineTo(m + Math.sin(w) * l * r, m - Math.cos(w) * l * r); c.stroke(); };
    const h = zeit.getHours() % 12, min = zeit.getMinutes(); z((h + min / 60) * Math.PI / 6, 0.5, n * 0.035, '#23303a'); z(min * Math.PI / 30, 0.72, n * 0.022, '#c8452f');
    c.fillStyle = '#23303a'; c.beginPath(); c.arc(m, m, n * 0.03, 0, 7); c.fill();
}

// Schulhof an einem Septembermorgen: Himmel, Wohnhäuser, Birken mit ersten gelben Blättern, Zaun, Klettergerüst
function malHof(c, w, h) {
    let s = 11; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
    const Y = h * 0.62, g = c.createLinearGradient(0, 0, 0, Y); g.addColorStop(0, '#7fb8e6'); g.addColorStop(1, '#e9f3f6'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.fillStyle = 'rgba(255,255,255,.75)'; for (let i = 0; i < 9; i++) { const x = r() * w, y = 30 + r() * 120; for (let j = 0; j < 6; j++) { c.beginPath(); c.ellipse(x + j * 26 - 60, y + r() * 12, 34, 14 + r() * 8, 0, 0, 7); c.fill(); } }
    for (let x = -20, i = 0; x < w; i++) {                                                                       // Wohnhäuser
        const b = 170 + r() * 120, ho = 120 + r() * 90; c.fillStyle = ['#d9c7a8', '#c9b49a', '#dcd3c2', '#c7a58b'][i % 4]; c.fillRect(x, Y - ho, b, ho + 6); c.fillStyle = 'rgba(90,70,60,.35)'; c.fillRect(x, Y - ho, b, 7);
        for (let a = x + 14; a < x + b - 18; a += 28) for (let y = Y - ho + 20; y < Y - 18; y += 30) { c.fillStyle = r() < 0.2 ? '#f6e3a8' : '#7f99aa'; c.fillRect(a, y, 13, 17); } x += b + 12 + r() * 40;
    }
    const wiese = c.createLinearGradient(0, Y, 0, h); wiese.addColorStop(0, '#93b265'); wiese.addColorStop(1, '#6f9550'); c.fillStyle = wiese; c.fillRect(0, Y, w, h - Y);
    c.fillStyle = '#c9b48d'; c.beginPath(); c.moveTo(0, Y + 80); c.quadraticCurveTo(w / 2, Y + 40, w, Y + 84); c.lineTo(w, Y + 128); c.quadraticCurveTo(w / 2, Y + 78, 0, Y + 124); c.fill();
    c.strokeStyle = '#4f7a6c'; c.lineWidth = 3; for (let x = 0; x < w; x += 15) { c.beginPath(); c.moveTo(x, Y + 14); c.lineTo(x, Y - 26); c.stroke(); } c.lineWidth = 4; [Y - 20, Y + 4].forEach(y => { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); });
    const geruest = (x) => { c.lineWidth = 6; [['#c8452f', 0], ['#3a6ea5', 60], ['#edb53a', 120]].forEach(([f, d]) => { c.strokeStyle = f; c.beginPath(); c.moveTo(x + d, Y + 74); c.lineTo(x + d, Y - 8); c.lineTo(x + d + 60, Y - 8); c.lineTo(x + d + 60, Y + 74); c.stroke(); }); c.strokeStyle = '#8b8f94'; c.lineWidth = 3; for (let y = Y + 8; y < Y + 70; y += 16) { c.beginPath(); c.moveTo(x, y); c.lineTo(x + 60, y); c.stroke(); } };
    geruest(w * 0.36); geruest(w * 0.67);
    const birke = (x, q) => {
        c.fillStyle = 'rgba(50,70,40,.3)'; c.beginPath(); c.ellipse(x + 30 * q, Y + 96, 90 * q, 10, 0, 0, 7); c.fill();
        c.fillStyle = '#f1efe8'; c.beginPath(); c.moveTo(x - 9 * q, Y + 96); c.lineTo(x - 4 * q, Y - 230 * q); c.lineTo(x + 4 * q, Y - 230 * q); c.lineTo(x + 9 * q, Y + 96); c.fill();
        c.fillStyle = '#3a3835'; for (let i = 0; i < 24; i++) c.fillRect(x - 8 * q + r() * 9 * q, Y + 90 - r() * 300 * q, 7 * q, 2.5 * q);
        for (let i = 0; i < 520; i++) { const a = r() * 7, d = Math.sqrt(r()); c.fillStyle = ['#8fae45', '#b9bd4b', '#e2c04a', '#7d9f42', '#eccb5a'][Math.floor(r() * 5)]; c.beginPath(); c.ellipse(x + Math.cos(a) * d * 92 * q, Y - 165 * q + Math.sin(a) * d * 125 * q, 7 * q, 4.4 * q, r() * 3, 0, 7); c.fill(); }
    };
    [[0.2, 0.9], [0.31, 1.1], [0.475, 1.15], [0.585, 0.85], [0.76, 1.05], [0.86, 0.9]].forEach(([x, q]) => birke(w * x, q));
    c.fillStyle = '#e2b93f'; for (let i = 0; i < 260; i++) { c.beginPath(); c.ellipse(r() * w, Y + 60 + r() * (h - Y - 60), 4, 2, r() * 3, 0, 7); c.fill(); }
}
