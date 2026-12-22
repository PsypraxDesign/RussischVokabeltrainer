// Wohnzimmer in 3D (Modul gostinaya, гости́ная) – dritte Tür aus dem Wohnhaus neben Küche und Bad.
// Raum, Möbel und gebackenes Licht kommen als Blender-Modell (werkzeuge/wohnzimmer_blender/LIESMICH.md, Lagen dort verbindlich).
// Hier: Klickflächen, Wege, Standplätze und alles Bewegte – Fernseher (raum3d_tv.js), Kaminfeuer, Standuhr, Winterabend vor dem Fenster.
// Regel: Alles lässt sich antippen und hat einen Namen – Wörter als k.hotspot('hs-<id>'), Drumherum als k.zone('<id>') (inhalt.umgebung).
import { ladeModelle, stelleAuf } from '/static/raum3d_modell.js';
import { fernseher, STAND } from './raum3d_tv.js';

const X1 = 0, X2 = 6.4, Z1 = -5.6, Z2 = 0, H = 2.75, PI = Math.PI;

let daten = null;
export async function vorab() { daten = daten || await ladeModelle('/module/gostinaya/modell/', ['wohnzimmer']); }

export default function (k) {
    const { THREE } = k, q = k.quader;
    const modelle = stelleAuf(k, daten);
    k.grenzen(0.3, -5.3, 6.1, -0.3);

    const VOR_TV = [3.2, -3.9], AM_SCHRANK = [1.2, -3.9], AM_FENSTER = [1.4, -2.9], AM_KLAVIER = [1.75, -0.75], AM_KAMIN = [4.35, -3.2],
        AM_TISCH = [3.2, -3.4], AM_SESSEL = [4.6, -2.3], AN_KOMMODE = [5.2, -4.4], HINTEN = [3.2, -0.5], AN_TUER = [5.0, -0.5];
    const wort = (id, platz, ...boxen) => boxen.forEach(b => k.hotspot('hs-' + id, q(...b), platz));
    const name = (id, ...boxen) => boxen.forEach(b => k.zone(id, q(...b)));

    // ------------------------------------------------------------------ Nordwand
    const tv = fernseher(k);
    wort('televizor', VOR_TV, [2.05, 0.83, Z1, 4.35, 2.17, Z1 + 0.08]);
    name('tumba', [1.88, 0, Z1, 4.52, 0.56, -5.12]);
    name('matryoshka', [4.01, 0.55, -5.38, 4.4, 0.79, -5.22]);
    wort('tsvetok', VOR_TV, [2.02, 0.55, -5.45, 2.27, 0.76, -5.21]);
    wort('knizhny_shkaf', AM_SCHRANK, [0.09, 0, Z1, 1.65, 2.16, -5.21]);
    for (const [y, h] of [[0.64, 0.33], [1.005, 0.33], [1.37, 0.33], [1.735, 0.35]]) wort('knigi', AM_SCHRANK, [0.16, y, -5.5, 1.58, y + h, -5.2]);
    name('globus', [1.16, 1.005, -5.5, 1.47, 1.32, -5.18]);
    name('vaza', [0.26, 1.47, -5.47, 0.4, 1.65, -5.18]);
    name('komod', [4.82, 0, Z1, 5.83, 0.865, -5.13]);
    wort('samovar', AN_KOMMODE, [5.0, 0.87, -5.52, 5.37, 1.42, -5.2]);
    wort('chashka', AN_KOMMODE, [5.38, 0.87, -5.38, 5.52, 0.95, -5.22], [5.53, 0.87, -5.5, 5.68, 0.95, -5.34]);
    name('podnos', [4.97, 0.86, -5.56, 5.73, 0.878, -5.19]);
    wort('kartina', AN_KOMMODE, [4.92, 1.45, Z1, 5.72, 2.11, Z1 + 0.05]);
    wort('tsvetok', AN_KOMMODE, [5.88, 0, -5.5, 6.32, 1.0, -5.05], [5.75, 1.0, Z1, 6.38, 1.85, -4.95]);

    // ------------------------------------------------------------------ Sitzgruppe
    wort('kovyor', AM_TISCH, [1.64, 0, -3.88, 4.76, 0.02, -1.39]);
    wort('divan', AM_TISCH, [2.08, 0, -2.07, 4.32, 0.5, -1.08], [2.1, 0.5, -1.55, 4.3, 0.87, -1.08], [2.08, 0.5, -2.07, 2.36, 0.65, -1.08], [4.04, 0.5, -1.43, 4.32, 0.65, -1.08]);
    wort('podushka', AM_TISCH, [2.27, 0.46, -1.82, 2.73, 0.89, -1.5], [3.55, 0.46, -1.82, 4.01, 0.88, -1.5], [3.22, 0.46, -1.82, 3.62, 0.83, -1.5]);
    wort('pled', AM_TISCH, [4.03, 0.6, -1.97, 4.33, 0.67, -1.43], [4.29, 0.19, -1.97, 4.34, 0.66, -1.43]);
    wort('zhurnalny_stolik', AM_TISCH, [2.63, 0.38, -3.02, 3.77, 0.435, -2.43], [2.7, 0, -2.97, 3.7, 0.38, -2.48]);
    wort('pult', AM_TISCH, [2.8, 0.43, -2.84, 2.96, 0.47, -2.6]);
    wort('gazeta', AM_TISCH, [3.02, 0.43, -2.93, 3.38, 0.455, -2.47]);
    wort('chashka', AM_TISCH, [3.47, 0.43, -2.83, 3.63, 0.51, -2.67]);
    wort('kreslo', AM_SESSEL, [4.8, 0, -1.97, 5.82, 0.62, -0.93], [5.0, 0.62, -1.5, 5.82, 1.02, -0.93]);
    wort('podushka', AM_SESSEL, [5.06, 0.47, -1.62, 5.44, 0.79, -1.22]);
    wort('torsher', AM_SESSEL, [5.83, 1.44, -1.84, 6.27, 1.8, -1.4], [5.89, 0, -1.78, 6.21, 1.44, -1.46]);

    // ------------------------------------------------------------------ Kamin und Ostwand
    wort('kamin', AM_KAMIN, [5.81, 0, -3.92, X2, 1.09, -3.6], [5.81, 0, -2.7, X2, 1.09, -2.38], [5.81, 0.78, -3.62, X2, 1.09, -2.68], [5.32, 0, -3.9, 5.86, 0.03, -2.4], [6.0, 1.15, -3.72, X2 + 0.05, H, -2.58], [6.3, 0.05, -3.6, X2, 0.8, -2.7]);
    name('ogon', [5.88, 0.1, -3.58, 6.3, 0.78, -2.72]);
    name('kaminnaya_polka', [5.76, 1.085, -3.99, X2, 1.155, -2.31]);
    wort('svechi', AM_KAMIN, [5.87, 1.15, -3.92, 5.99, 1.55, -3.8], [5.87, 1.15, -2.5, 5.99, 1.55, -2.38]);
    wort('fotografiya', AM_KAMIN, [5.86, 1.15, -3.61, 5.97, 1.38, -3.39], [5.86, 1.15, -2.94, 5.97, 1.37, -2.66]);
    name('vaza', [5.76, 1.15, -3.3, 6.0, 1.5, -3.0]);
    wort('kartina', AM_KAMIN, [5.95, 1.6, -3.67, 6.02, 2.36, -2.63]);
    name('drova', [5.82, 0, -4.6, 6.34, 0.66, -4.07]);
    name('kochergi', [6.02, 0, -2.26, 6.28, 0.77, -2.02]);
    wort('kot', AM_KAMIN, [4.72, 0, -3.35, 5.32, 0.28, -2.75]);
    wort('chasy', AM_SESSEL, [6.03, 0, -0.97, X2, 2.23, -0.38]);

    // ------------------------------------------------------------------ Westwand: Fenster und Klavier
    wort('pianino', AM_KLAVIER, [0.02, 0, -1.5, 0.46, 1.25, -0.03], [0.44, 0, -1.5, 0.78, 0.8, -0.03]);
    name('noty', [0.44, 0.88, -1.0, 0.52, 1.19, -0.53]);
    name('metronom', [0.15, 1.24, -1.31, 0.33, 1.47, -1.13]);
    wort('tsvetok', AM_KLAVIER, [0.08, 1.24, -0.48, 0.42, 1.6, -0.12]);
    name('banketka', [0.94, 0, -1.07, 1.34, 0.52, -0.46]);
    wort('kartina', AM_KLAVIER, [0, 1.57, -1.26, 0.05, 2.29, -0.27]);
    wort('okno', AM_FENSTER, [-0.3, 0.85, -3.83, 0.03, 2.33, -1.97]);
    name('podokonnik', [-0.2, 0.8, -3.86, 0.21, 0.86, -1.94]);
    wort('tsvetok', AM_FENSTER, [-0.02, 0.86, -3.6, 0.18, 1.32, -3.4], [-0.02, 0.86, -2.42, 0.18, 1.19, -2.22]);
    name('batareya', [0.02, 0, -3.55, 0.14, 0.72, -2.18]);
    wort('shtory', AM_FENSTER, [0.1, 0, -4.3, 0.25, 2.45, -3.66], [0.1, 0, -2.14, 0.25, 2.45, -1.54]);
    name('karniz', [0.0, 2.42, -4.42, 0.22, 2.52, -1.38]);

    // ------------------------------------------------------------------ Südwand: Tür, Fotos, Schalter
    name('dver', [4.6, 0, -0.06, 5.6, 2.14, 0.05]);
    name('vyklyuchatel', [4.42, 1.08, -0.03, 4.55, 1.21, 0.02]);
    wort('fotografiya', HINTEN, [2.25, 1.36, -0.04, 2.65, 1.84, 0.02], [2.91, 1.36, -0.04, 3.49, 1.84, 0.02], [3.75, 1.36, -0.04, 4.15, 1.84, 0.02]);
    name('rozetka', [6.36, 0.24, -4.97, X2 + 0.02, 0.37, -4.82]);
    wort('lyustra', HINTEN, [2.78, 2.15, -2.97, 3.62, 2.46, -2.13], [3.1, 2.46, -2.65, 3.3, H, -2.45]);

    // ------------------------------------------------------------------ Hülle: Fußleisten, Wände, Decke
    name('potolok', [X1, H - 0.03, Z1, X2, H + 0.06, Z2]);
    name('plintus', [X1, 0, Z1 - 0.05, X2, 0.115, Z1 + 0.025], [X1, 0, Z2 - 0.025, 4.6, 0.115, Z2 + 0.05], [5.6, 0, Z2 - 0.025, X2, 0.115, Z2 + 0.05], [X2 - 0.025, 0, Z1, X2 + 0.05, 0.115, Z2], [X1 - 0.05, 0, Z1, X1 + 0.025, 0.115, Z2]);
    const VT = 0.95;                                                      // bis hier weiße Vertäfelung, darüber Tapete
    name('oboi', [X1, 0.115, Z1 - 0.06, X2, H, Z1 + 0.005], [X1, VT, Z2 - 0.01, 4.6, H, Z2 + 0.06], [5.6, VT, Z2 - 0.01, X2, H, Z2 + 0.06], [4.6, 2.14, Z2 - 0.01, 5.6, H, Z2 + 0.06],
        [X2 - 0.01, VT, Z1, X2 + 0.06, H, Z2], [X1 - 0.06, VT, Z1, X1 + 0.01, H, -3.83], [X1 - 0.06, VT, -1.97, X1 + 0.01, H, Z2], [X1 - 0.06, 2.33, -3.83, X1 + 0.01, H, -1.97]);
    name('stena', [X1, 0.115, Z2 - 0.015, 4.6, VT, Z2 + 0.06], [5.6, 0.115, Z2 - 0.015, X2, VT, Z2 + 0.06], [X2 - 0.015, 0.115, Z1, X2 + 0.06, VT, Z2], [X1 - 0.06, 0.115, Z1, X1 + 0.015, VT, Z2]);

    // ------------------------------------------------------------------ Wege
    k.hindernis(0.09, Z1, 1.65, -5.21); k.hindernis(1.88, Z1, 4.52, -5.12); k.hindernis(4.82, Z1, 5.83, -5.13); k.hindernis(5.85, Z1, X2, -5.0);
    k.hindernis(2.1, -2.05, 4.32, -1.08); k.hindernis(2.65, -3.0, 3.75, -2.45); k.hindernis(4.85, -1.95, 5.8, -0.95); k.hindernis(5.88, -1.8, 6.4, -1.45);
    k.hindernis(5.35, -3.9, X2, -2.4); k.hindernis(5.82, -4.6, X2, -4.06); k.hindernis(6.0, -2.4, X2, -2.0); k.hindernis(4.75, -3.32, 5.35, -2.78);
    k.hindernis(6.03, -0.97, X2, -0.38); k.hindernis(X1, -1.5, 0.78, Z2); k.hindernis(0.95, -1.05, 1.33, -0.48);
    [[1.75, -0.5], [1.75, -2.3], [1.75, -3.6], [1.4, -4.6], [3.2, -4.4], [3.2, -0.6], [4.55, -0.6], [4.55, -2.3], [4.35, -3.6], [5.3, -4.5], [5.0, -2.35]].forEach(p => k.wegpunkt(...p));

    // ------------------------------------------------------------------ Bewegtes: gemalte Flächen, selbst leuchtend
    const flaeche = (br, ho, malB, malH, sichtbar) => {
        const c = document.createElement('canvas'); c.width = malB; c.height = malH;
        const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.generateMipmaps = false; tex.minFilter = THREE.LinearFilter;
        const m = new THREE.Mesh(new THREE.PlaneGeometry(br, ho), new THREE.MeshBasicMaterial({ map: tex, transparent: !!sichtbar, depthWrite: !sichtbar }));
        m.userData.einzeln = true; k.fest.add(m); k.entsorge(tex, m.material, m.geometry);
        return { c: c.getContext('2d'), tex, m };
    };

    // Winterabend vor dem Fenster (steht 1,3 m draußen: beim Gehen verschiebt sich das Bild wie echt)
    const aus = flaeche(5.6, 3.6, 1024, 660);
    aus.m.position.set(-1.5, 1.55, -2.9); aus.m.rotation.y = PI / 2;
    malAussicht(aus.c, 1024, 660); aus.tex.needsUpdate = true;

    // Kaminfeuer: Flammen über den Scheiten
    const feuer = flaeche(0.82, 0.56, 128, 96, true);
    feuer.m.position.set(6.0, 0.47, -3.15); feuer.m.rotation.y = -PI / 2;
    feuer.m.material.blending = THREE.AdditiveBlending;

    // Standuhr: Zifferblatt mit der wirklichen Uhrzeit, schwingendes Pendel
    const blatt = flaeche(0.345, 0.345, 192, 192);
    blatt.m.geometry.dispose(); blatt.m.geometry = new THREE.CircleGeometry(0.1725, 32); k.entsorge(blatt.m.geometry);
    blatt.m.position.set(6.066, 1.8, -0.675); blatt.m.rotation.y = -PI / 2;
    const gold = new THREE.MeshBasicMaterial({ color: 0xb98a3c }), pendel = new THREE.Group();
    const stab = new THREE.Mesh(new THREE.BoxGeometry(0.006, 0.58, 0.01), gold), linse = new THREE.Mesh(new THREE.CylinderGeometry(0.068, 0.068, 0.012, 24), new THREE.MeshBasicMaterial({ color: 0xd9ac54 }));
    stab.position.y = -0.29; linse.position.set(-0.006, -0.58, 0); linse.rotation.z = PI / 2;
    pendel.add(stab, linse); pendel.position.set(6.2, 1.42, -0.675); pendel.userData.einzeln = true; k.szene.add(pendel);
    k.entsorge(gold, stab.geometry, linse.geometry, linse.material);

    const ruhig = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    let minute = -1, rest = 1;
    const schaut = (s, x, z, eng) => { const dx = x - s.x, dz = z - s.z, l = Math.hypot(dx, dz) || 1; return (dx * -Math.sin(s.dreh) + dz * -Math.cos(s.dreh)) / l > eng; };
    function bewegt(dt, zeit, s) {
        const jetzt = new Date();
        if (jetzt.getMinutes() !== minute) { minute = jetzt.getMinutes(); malUhr(blatt.c, 192, jetzt); blatt.tex.needsUpdate = true; k.fordere(1); }
        if (ruhig && rest === 0) return;
        const feuerDa = schaut(s, 6.0, -3.15, 0.45), uhrDa = schaut(s, 6.2, -0.675, 0.5);
        if (!feuerDa && !uhrDa) return;
        rest += Math.min(dt, 0.2);
        if (rest < 0.06) return;                                          // ≈ 16 Bilder/s genügen dem Feuer und schonen die Grafikkarte
        rest = 0;
        if (feuerDa) { malFeuer(feuer.c, 128, 96, performance.now() / 1000); feuer.tex.needsUpdate = true; }
        if (uhrDa) pendel.rotation.x = 0.1 * Math.sin(performance.now() / 1000 * PI);
        k.fordere(1);
    }

    const start = { x: 3.2, z: -0.45, dreh: 0, neig: -0.1 };
    return {
        start,
        umgebungVon: [3.2, 1.6, -2.7], umgebungStaerke: 1.0,
        boden: 'pol',
        orteHilfe: 'oben den <strong>Platz</strong> wählen',
        orte: [
            { ru: 'Гости́ная', de: 'Wohnzimmer (Überblick)', ...start },
            { ru: 'Телеви́зор', de: 'Fernseher', ...STAND },
            { ru: 'Дива́н', de: 'Sofa und Couchtisch', x: 3.2, z: -4.35, dreh: PI, neig: -0.28 },
            { ru: 'Ками́н', de: 'Kamin', x: 4.1, z: -3.15, dreh: -PI / 2, neig: -0.2 },
            { ru: 'Пиани́но', de: 'Klavier und Fenster', x: 2.6, z: -2.25, dreh: PI / 2 + 0.38, neig: -0.12 },
            { ru: 'Кни́ги', de: 'Bücherschrank', x: 1.35, z: -3.7, dreh: 0.24, neig: -0.13 },
            { ru: 'Самова́р', de: 'Kommode mit Samowar', x: 5.2, z: -4.25, dreh: 0, neig: -0.2 },
        ],
        stufen: { entdecken: start, hoeren: start, televizor: { ...STAND } },
        figuren: {},
        jedesBild(dt, zeit, s) { tv.jedesBild(dt, zeit, s); bewegt(dt, zeit, s); },
        stufe: tv.stufe,
        aktion: tv.aktion,
        ende: tv.ende,
        fertig() { modelle.spiegelungen({ wohnzimmer: [3.2, 1.5, -3.2] }, { weit: 12, kasten: { wohnzimmer: [[X1, 0, Z1], [X2, H, Z2]] } }); },
    };
}

// ---------------------------------------------------------------- Malen
function malAussicht(c, w, h) {
    let s = 9; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; for (let i = 0; i < 5; i++) r();
    const g = c.createLinearGradient(0, 0, 0, h * 0.75); g.addColorStop(0, '#16264f'); g.addColorStop(0.55, '#3b538c'); g.addColorStop(1, '#a5849f'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.fillStyle = '#fff'; for (let i = 0; i < 70; i++) { c.globalAlpha = 0.3 + r() * 0.6; c.beginPath(); c.arc(r() * w, r() * h * 0.4, 0.8 + r() * 1.1, 0, 7); c.fill(); } c.globalAlpha = 1;
    c.fillStyle = '#f7ecd0'; c.beginPath(); c.arc(w * 0.66, h * 0.2, 24, 0, 7); c.fill();
    c.fillStyle = '#34466f'; for (let x = -20; x < w; x += 26) { const hh = 60 + r() * 70; c.beginPath(); c.moveTo(x - 22, h * 0.64); c.lineTo(x + 8, h * 0.64 - hh); c.lineTo(x + 38, h * 0.64); c.fill(); }
    const b = c.createLinearGradient(0, h * 0.58, 0, h); b.addColorStop(0, '#8f9fcb'); b.addColorStop(1, '#5a6da3'); c.fillStyle = b; c.beginPath(); c.moveTo(0, h * 0.62); c.quadraticCurveTo(w * 0.4, h * 0.57, w, h * 0.64); c.lineTo(w, h); c.lineTo(0, h); c.fill();
    [[0.3, 0.63, 1.15], [0.83, 0.64, 0.85]].forEach(([x, y, q]) => {            // Holzhäuser mit hellen Fenstern und Rauch
        const X = w * x, Y = h * y; c.fillStyle = '#3a2a2c'; c.fillRect(X - 70 * q, Y - 60 * q, 140 * q, 66 * q); c.fillStyle = '#c3cdea'; c.beginPath(); c.moveTo(X - 88 * q, Y - 54 * q); c.lineTo(X, Y - 122 * q); c.lineTo(X + 88 * q, Y - 54 * q); c.fill(); c.fillStyle = '#2f2226'; c.beginPath(); c.moveTo(X - 62 * q, Y - 54 * q); c.lineTo(X, Y - 102 * q); c.lineTo(X + 62 * q, Y - 54 * q); c.fill();
        [-46, -10, 26].forEach(d => { const l = c.createRadialGradient(X + (d + 10) * q, Y - 28 * q, 2, X + (d + 10) * q, Y - 28 * q, 46 * q); l.addColorStop(0, 'rgba(255,196,96,.5)'); l.addColorStop(1, 'rgba(255,196,96,0)'); c.fillStyle = l; c.fillRect(X + (d - 40) * q, Y - 78 * q, 100 * q, 100 * q); c.fillStyle = '#ffd27c'; c.fillRect(X + d * q, Y - 40 * q, 20 * q, 25 * q); c.fillStyle = '#6a4630'; c.fillRect(X + (d + 9) * q, Y - 40 * q, 2, 25 * q); c.fillRect(X + d * q, Y - 29 * q, 20 * q, 2); });
        for (let i = 0; i < 9; i++) { c.fillStyle = `rgba(200,205,226,${0.22 - i * 0.02})`; c.beginPath(); c.arc(X + 40 * q + i * 6, Y - 118 * q - i * 15, 8 + i * 3, 0, 7); c.fill(); }
    });
    for (const [x, top, bw] of [[0.1, 0.02, 20], [0.55, 0.1, 13], [0.95, 0.0, 22]]) {     // Birken mit Schnee auf den Zweigen
        const X = w * x, un = h * (0.74 + bw / 130); c.lineCap = 'round';
        for (let i = 0; i < 12; i++) { const y = h * top + 20 + i * 24, d = i % 2 ? 1 : -1, l = 40 + r() * 60; [['#2c2a3a', 3, 0], ['#dfe6f7', 2, -2.5]].forEach(([f, b2, o]) => { c.strokeStyle = f; c.lineWidth = b2; c.beginPath(); c.moveTo(X, y + 34 + o); c.quadraticCurveTo(X + d * l * 0.5, y + o, X + d * l, y + 14 + o); c.stroke(); }); }
        c.fillStyle = '#d5d9e8'; c.beginPath(); c.moveTo(X - bw * 0.3, h * top); c.lineTo(X + bw * 0.3, h * top); c.lineTo(X + bw * 0.55, un); c.lineTo(X - bw * 0.55, un); c.fill();
        c.fillStyle = '#2b2a38'; for (let i = 0; i < 18; i++) c.fillRect(X - bw * 0.4 + r() * bw * 0.4, h * top + r() * (un - h * top), bw * (0.25 + r() * 0.35), 3);
    }
    c.fillStyle = '#fff'; for (let i = 0; i < 260; i++) { c.globalAlpha = 0.35 + r() * 0.6; c.beginPath(); c.arc(r() * w, r() * h, 1 + r() * 2.2, 0, 7); c.fill(); } c.globalAlpha = 1;
}

function malFeuer(c, w, h, t) {
    c.globalCompositeOperation = 'source-over'; c.fillStyle = '#000'; c.fillRect(0, 0, w, h);
    c.globalCompositeOperation = 'lighter';
    const glut = c.createRadialGradient(w / 2, h, 4, w / 2, h, w * 0.5); glut.addColorStop(0, 'rgba(255,110,20,.7)'); glut.addColorStop(1, 'rgba(120,20,0,0)'); c.fillStyle = glut; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 11; i++) {
        const x = 16 + i * 9.6 + Math.sin(t * 2.3 + i * 1.9) * 3, mitte = 1 - Math.abs(i - 5) / 7, hh = h * mitte * (0.5 + 0.22 * Math.sin(t * 5.1 + i * 2.3) + 0.14 * Math.sin(t * 8.7 + i * 4.1)), b = 8 + mitte * 5, neigt = Math.sin(t * 3.7 + i) * 7;
        [[1, 'rgba(210,50,6,.55)'], [0.72, 'rgba(255,130,20,.6)'], [0.42, 'rgba(255,225,120,.7)']].forEach(([q, f]) => {
            c.fillStyle = f; c.beginPath(); c.moveTo(x - b * q, h); c.bezierCurveTo(x - b * q * 1.3, h - hh * q * 0.5, x + neigt * 0.3, h - hh * q * 0.6, x + neigt, h - hh * q); c.bezierCurveTo(x + b * q * 0.5 + neigt * 0.3, h - hh * q * 0.6, x + b * q * 1.3, h - hh * q * 0.45, x + b * q, h); c.fill();
        });
    }
    for (let i = 0; i < 6; i++) { const u = (t * (0.35 + i * 0.05) + i * 0.37) % 1; c.fillStyle = `rgba(255,190,90,${1 - u})`; c.fillRect(w * 0.3 + ((i * 41) % 50) + Math.sin(t * 3 + i) * 5, h * (0.8 - u * 0.75), 1.6, 1.6); }      // Funken
}

function malUhr(c, n, d) {
    const r = n / 2;
    c.fillStyle = '#f5ecd6'; c.fillRect(0, 0, n, n); c.strokeStyle = '#8a6a30'; c.lineWidth = 3; c.beginPath(); c.arc(r, r, r * 0.93, 0, 7); c.stroke(); c.beginPath(); c.arc(r, r, r * 0.58, 0, 7); c.stroke();
    c.fillStyle = '#2a2018'; c.font = `700 ${n * 0.115}px "Playfair Display", Georgia, serif`; c.textAlign = 'center'; c.textBaseline = 'middle';
    ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'].forEach((z, i) => { const a = i * Math.PI / 6; c.save(); c.translate(r + Math.sin(a) * r * 0.75, r - Math.cos(a) * r * 0.75); c.rotate(a); c.fillText(z, 0, 0); c.restore(); });
    c.strokeStyle = '#1a140e'; c.lineCap = 'round';
    [[(d.getHours() % 12 + d.getMinutes() / 60) * Math.PI / 6, 0.45, 7], [d.getMinutes() * Math.PI / 30, 0.7, 4]].forEach(([a, l, b]) => { c.lineWidth = b; c.beginPath(); c.moveTo(r, r); c.lineTo(r + Math.sin(a) * r * l, r - Math.cos(a) * r * l); c.stroke(); });
    c.fillStyle = '#b98a3c'; c.beginPath(); c.arc(r, r, 7, 0, 7); c.fill();
}
