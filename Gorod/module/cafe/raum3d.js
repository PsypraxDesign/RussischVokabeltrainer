// Café in 3D (Modul cafe) – Café am Roten Platz, sonniger Nachmittag. Raum, Möbel und gebackenes Licht kommen als Blender-Modell
// (werkzeuge/cafe_blender/LIESMICH.md, Lagen dort verbindlich), ebenso alle Speisen (raum3d_speisen.js).
// Hier: Klickflächen, Wege, Standplätze, Kellnerin Natascha und ein Gast, Kreidetafel (Preise aus inhalt.json), Uhr, Aussicht – und das Auftischen.
// Regel: Alles lässt sich antippen und hat einen Namen – Wörter als k.hotspot('hs-<id>'), Drumherum als k.zone('<id>') (inhalt.umgebung).
import { ladeModelle, stelleAuf } from '/static/raum3d_modell.js';
import { leute } from '/static/raum3d_leute.js';
import { speisen } from './raum3d_speisen.js';

const X1 = 0, X2 = 7.2, Z1 = -6, Z2 = 0, H = 3.1, PI = Math.PI, TISCH_Y = 0.762;

let daten = null;
export async function vorab() { daten = daten || await ladeModelle('/module/cafe/modell/', ['cafe', 'speisen']); }

export default function (k) {
    const { THREE } = k, q = k.quader;
    const modelle = stelleAuf(k, daten), teile = speisen(k, modelle.gruppe('speisen'));
    k.grenzen(0.3, -5.6, 6.9, -0.3);

    const AM_TISCH = [3.3, -0.95], AN_THEKE = [3.4, -3.5], AN_MASCHINE = [2.4, -3.4], AN_KASSE = [4.9, -3.5], AN_TAFEL = [1.5, -4.4], AM_FENSTER = [1.9, -2.9], AN_BANK = [4.85, -2.7], HINTEN = [3.1, -3.3], AN_TUER = [1.3, -1.0], GARDEROBE = [5.2, -1.15];
    const wort = (id, platz, ...boxen) => boxen.forEach(b => k.hotspot('hs-' + id, q(...b), platz));
    const name = (id, ...boxen) => boxen.forEach(b => k.zone(id, q(...b)));

    // ------------------------------------------------------------------ Großer Tisch (hier isst man)
    wort('stol', AM_TISCH, [2.72, 0.7, -2.83, 3.88, 0.763, -1.67], [3.05, 0, -2.5, 3.55, 0.5, -2.0]);
    name('skatert', [2.66, 0.5, -2.89, 3.94, 0.715, -1.61]);
    wort('tarelka', AM_TISCH, [3.175, 0.76, -2.045, 3.425, 0.79, -1.795]);
    wort('vilka', AM_TISCH, [3.112, 0.76, -2.02, 3.16, 0.785, -1.81]);
    wort('nozh', AM_TISCH, [3.44, 0.76, -2.03, 3.482, 0.785, -1.81]);
    wort('lozhka', AM_TISCH, [3.485, 0.76, -2.0, 3.53, 0.785, -1.81]);
    wort('salfetka', AM_TISCH, [2.98, 0.76, -2.02, 3.108, 0.87, -1.92]);
    const strauss = (x, z, y, s, platz) => { wort('vaza', platz, [x - 0.06 * s, y, z - 0.06 * s, x + 0.06 * s, y + 0.145 * s, z + 0.06 * s]); wort('tsvety', platz, [x - 0.12 * s, y + 0.145 * s, z - 0.12 * s, x + 0.12 * s, y + 0.34 * s, z + 0.12 * s]); };
    strauss(3.32, -2.38, 0.76, 1.1, AM_TISCH);
    name('saharnitsa', [3.05, 0.76, -2.5, 3.15, 0.86, -2.4], [1.21, 0.76, -3.45, 1.31, 0.86, -3.35], [5.87, 0.76, -1.67, 5.97, 0.86, -1.57]);
    const stuhl = (x, z, seite, platz) => {                                 // seite: wo die Lehne steht (w/o/n/s)
        const d = { w: [-0.29, -0.2, -0.15, 0.2], o: [0.15, -0.2, 0.29, 0.2], n: [-0.2, -0.29, 0.2, -0.15], s: [-0.2, 0.15, 0.2, 0.29] }[seite];
        wort('stul', platz, [x - 0.21, 0, z - 0.21, x + 0.21, 0.49, z + 0.21], [x + d[0], 0.45, z + d[1], x + d[2], 0.97, z + d[3]]);
        k.hindernis(x - 0.22, z - 0.22, x + 0.22, z + 0.22);
    };
    stuhl(2.5, -2.3, 'w', AM_TISCH); stuhl(4.1, -2.3, 'o', AM_TISCH);

    // ------------------------------------------------------------------ Tisch am Fenster, Tische an der Bank
    wort('stol', AM_FENSTER, [0.7, 0.5, -3.72, 1.54, 0.763, -2.88], [0.9, 0, -3.52, 1.34, 0.5, -3.08]);
    strauss(1.07, -3.3, 0.76, 0.85, AM_FENSTER); stuhl(1.12, -4.05, 'n', AM_FENSTER); stuhl(1.12, -2.55, 's', AM_FENSTER);
    [-3.6, -1.75].forEach((z, i) => { wort('stol', AN_BANK, [5.67, 0.7, z - 0.38, 6.43, 0.763, z + 0.38], [5.83, 0, z - 0.22, 6.27, 0.7, z + 0.22]); stuhl(5.35, z, 'w', i ? GARDEROBE : AN_BANK); });
    strauss(6.05, -1.75, 0.76, 0.85, AN_BANK);
    wort('chashka', AN_BANK, [6.08, 0.76, -3.54, 6.27, 0.85, -3.36]); wort('tarelka', AN_BANK, [6.05, 0.76, -3.86, 6.25, 0.785, -3.66]); name('pirozhnye', [6.09, 0.785, -3.85, 6.21, 0.86, -3.7]);
    name('gazeta', [5.76, 0.76, -3.73, 6.05, 0.775, -3.47]);
    name('divan', [6.56, 0, -4.77, 7.1, 0.48, -0.53], [6.95, 0.48, -4.77, X2, 1.16, -0.53]);
    name('posetitel', [6.6, 0.45, -3.85, 7.0, 1.55, -3.35], [6.2, 0, -3.78, 6.7, 0.6, -3.42]);

    // ------------------------------------------------------------------ Theke
    name('stoyka', [1.92, 0, -4.79, 5.89, 1.062, -4.1]);
    name('vitrina', [2.91, 0.3, -4.6, 4.79, 0.97, -4.08]);
    name('pirozhnye', [3.02, 0.352, -4.6, 4.7, 0.5, -4.06], [3.08, 0.65, -4.5, 4.62, 0.74, -4.06]);
    name('tort', [4.36, 1.06, -4.66, 4.74, 1.31, -4.28]);
    wort('kofemashina', AN_MASCHINE, [2.05, 1.06, -4.74, 2.81, 1.62, -4.24]);
    wort('chashka', AN_THEKE, [2.87, 1.06, -4.47, 3.1, 1.17, -4.25]);
    wort('kassa', AN_KASSE, [5.06, 1.06, -4.66, 5.58, 1.58, -4.22]);
    wort('ofitsiantka', AN_THEKE, [3.46, 1.0, -5.42, 4.04, 1.86, -4.95]);
    name('shkaf', [2.27, 0, Z1, 5.83, 1.24, -5.58]);

    // ------------------------------------------------------------------ Wand hinter der Theke
    wort('menue', AN_TAFEL, [0.53, 1.1, Z1, 2.11, 2.55, Z1 + 0.08]);
    wort('polka', AN_THEKE, [2.88, 1.78, Z1, 5.17, 2.003, Z1 + 0.29]);
    wort('chainik', AN_THEKE, [3.05, 2.0, Z1 + 0.02, 3.5, 2.26, Z1 + 0.27]);
    name('banka', [3.59, 2.0, Z1 + 0.05, 4.01, 2.16, Z1 + 0.22]);
    wort('tarelka', AN_THEKE, [4.11, 2.0, Z1 + 0.01, 4.63, 2.25, Z1 + 0.16]);
    name('stakan', [4.68, 2.0, Z1 + 0.07, 5.1, 2.13, Z1 + 0.22]);
    wort('chasy', AN_KASSE, [5.54, 2.08, Z1, 6.02, 2.56, Z1 + 0.09]);
    wort('lampa', AM_TISCH, [3.1, 2.1, -2.45, 3.5, 2.4, -2.05], [3.27, 2.4, -2.28, 3.33, H, -2.22]);
    [2.8, 3.75, 4.6].forEach(x => wort('lampa', HINTEN, [x - 0.2, 2.18, -4.65, x + 0.2, 2.48, -4.25], [x - 0.03, 2.48, -4.48, x + 0.03, H, -4.42]));
    name('dver', [6.1, 0, Z1 - 0.05, 7.08, 2.18, Z1 + 0.05], [-0.15, 0, -1.55, 0.06, 2.3, -0.45]);
    name('rastenie', [0.2, 0, -5.68, 0.65, 0.33, -5.22], [0.1, 0.33, -5.85, 0.85, 0.95, -5.05]);

    // ------------------------------------------------------------------ Fensterseite
    wort('okno', AM_FENSTER, [-0.3, 0.7, -4.7, 0.03, 2.6, -2.0]);
    name('zanaveska', [-0.09, 0.74, -4.58, 0.04, 1.34, -3.76], [-0.09, 0.74, -2.94, 0.04, 1.34, -2.12]);
    name('podokonnik', [-0.2, 0.66, -4.72, 0.22, 0.725, -1.98]);
    wort('tsvety', AM_FENSTER, [-0.02, 0.72, -3.73, 0.19, 1.14, -3.51], [-0.02, 0.72, -3.19, 0.19, 1.14, -2.97]);
    name('zont', [0.15, 0, -1.92, 0.42, 0.92, -1.68]);
    name('kovrik', [0.11, 0, -1.46, 0.75, 0.02, -0.54]);

    // ------------------------------------------------------------------ Süd- und Ostwand
    name('bufet', [2.27, 0, -0.45, 3.93, 0.905, 0.02]);
    name('samovar', [2.9, 0.9, -0.42, 3.3, 1.46, -0.08]);
    name('bubliki', [2.46, 0.9, -0.39, 2.78, 1.03, -0.07]);
    name('stakan', [3.42, 0.9, -0.35, 3.6, 1.01, -0.16]);
    name('pirozhnye', [3.61, 0.9, -0.33, 3.83, 0.99, -0.13]);
    name('plakat', [2.44, 1.55, -0.05, 3.76, 2.35, 0.03], ...[-4.5, -3.35, -1.4].map(z => [X2 - 0.05, 1.56, z - 0.29, X2 + 0.03, 2.34, z + 0.29]));
    name('bra', ...[-3.92, -2.4, -0.7].map(z => [X2 - 0.22, 1.9, z - 0.1, X2, 2.18, z + 0.1]));
    name('veshalka', [5.35, 0, -0.68, 5.86, 0.66, -0.16], [5.38, 1.55, -0.66, 5.84, 1.87, -0.2]);
    name('palto', [5.25, 0.66, -0.78, 5.68, 1.68, -0.38]); name('sharf', [5.68, 1.15, -0.62, 5.8, 1.7, -0.46]); name('shlyapa', [5.55, 1.74, -0.68, 5.88, 1.93, -0.14]);

    // ------------------------------------------------------------------ Hülle
    const VT = 1.03;
    name('potolok', [X1, H - 0.05, Z1, X2, H + 0.06, Z2]);
    name('plintus', [X1, 0, Z1 - 0.05, 6.1, 0.135, Z1 + 0.026], [X1, 0, Z2 - 0.026, X2, 0.135, Z2 + 0.05], [X2 - 0.026, 0, Z1, X2 + 0.05, 0.135, Z2], [X1 - 0.05, 0, Z1, X1 + 0.026, 0.135, -1.55], [X1 - 0.05, 0, -0.45, X1 + 0.026, 0.135, Z2]);
    name('oboi', [X1, VT, Z1 - 0.06, X2, H, Z1 + 0.005], [X1, VT, Z2 - 0.005, X2, H, Z2 + 0.06], [X2 - 0.005, VT, Z1, X2 + 0.06, H, Z2],
        [X1 - 0.06, VT, Z1, X1 + 0.005, H, -4.7], [X1 - 0.06, VT, -2.0, X1 + 0.005, H, -1.55], [X1 - 0.06, VT, -0.45, X1 + 0.005, H, Z2], [X1 - 0.06, 2.6, -4.7, X1 + 0.005, H, -2.0], [X1 - 0.06, 2.3, -1.55, X1 + 0.005, H, -0.45]);
    name('stena', [X1, 0.135, Z1 - 0.06, X2, VT, Z1 + 0.02], [X1, 0.135, Z2 - 0.02, X2, VT, Z2 + 0.06], [X2 - 0.02, 0.135, Z1, X2 + 0.06, VT, Z2], [X1 - 0.06, 0.135, Z1, X1 + 0.02, VT, -1.55], [X1 - 0.06, 0.135, -0.45, X1 + 0.02, VT, Z2]);

    // ------------------------------------------------------------------ Wege
    k.hindernis(2.7, -2.85, 3.9, -1.65); k.hindernis(0.68, -3.74, 1.56, -2.86); k.hindernis(5.66, -3.99, 6.44, -3.21); k.hindernis(5.66, -2.14, 6.44, -1.36);
    k.hindernis(1.9, -4.8, 5.9, -4.05); k.hindernis(6.5, -4.8, X2, -0.5); k.hindernis(2.25, Z1, 5.85, -5.55); k.hindernis(3.4, -5.45, 4.1, -4.9); k.hindernis(2.25, -0.46, 3.95, Z2);
    k.hindernis(5.25, -0.8, 5.9, -0.1); k.hindernis(0.1, -5.8, 0.75, -5.15); k.hindernis(0.12, -1.94, 0.44, -1.64);
    [[1.9, -1.0], [3.3, -1.0], [4.7, -1.0], [4.75, -2.7], [4.75, -3.55], [3.3, -3.5], [1.9, -3.5], [1.95, -2.3], [1.4, -4.8], [1.1, -1.2], [6.1, -4.5], [6.2, -5.3], [6.15, -1.05]].forEach(p => k.wegpunkt(...p));

    // ------------------------------------------------------------------ Menschen
    const { mensch, schaut } = leute(k);
    const natascha = mensch({ x: 3.75, z: -5.2, ry: 0, frau: true, haar: 0x5a2f1c, brauen: '#4a2618', oben: 0xb9422e, aermel: 0xb9422e, hose: 0x3a2320, latz: 0xfbf6ea, haube: 0xfbf6ea, arme: 'vor' });
    const gast = mensch({ x: 6.78, z: -3.6, ry: -PI / 2, haar: 0x8b8379, brauen: '#6d655c', oben: 0x56694f, hose: 0x4a4238, sitzt: true, beine: true, arme: 'vor' });

    // ------------------------------------------------------------------ Gemaltes: Kreidetafel, Uhr, Aussicht
    const flaeche = (geo, malB, malH) => {
        const c = document.createElement('canvas'); c.width = malB; c.height = malH;
        const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
        const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tex })); m.userData.einzeln = true; k.fest.add(m); k.entsorge(tex, m.material, geo);
        return { c: c.getContext('2d'), tex, m };
    };
    const tafel = flaeche(new THREE.PlaneGeometry(1.4, 1.26), 1024, 922);
    tafel.m.position.set(1.32, 1.83, Z1 + 0.009);
    const kreide = () => { malTafel(tafel.c, 1024, 922, k.inhalt || {}); tafel.tex.needsUpdate = true; k.fordere(2); };
    kreide(); if (document.fonts && document.fonts.load) Promise.all(['700 60px Caveat', '600 60px Caveat'].map(f => document.fonts.load(f, 'Меню'))).then(kreide, () => {});      // neu malen, sobald die Kreideschrift geladen ist
    const blatt = flaeche(new THREE.CircleGeometry(0.187, 36), 256, 256);
    blatt.m.position.set(5.78, 2.32, Z1 + 0.05);
    const aus = flaeche(new THREE.PlaneGeometry(19.5, 5.4), 3072, 851);         // steht 3 m draußen: beim Gehen verschiebt sich das Bild wie echt
    aus.m.position.set(-3.2, 1.75, -4.0); aus.m.rotation.y = PI / 2;
    aus.c.translate(870, 0); malPlatz(aus.c, 2048, 851, -870, 2202); aus.tex.needsUpdate = true;

    // ------------------------------------------------------------------ Auftischen: Getränk rechts, Essen auf den Teller, Dazu links
    const ORT = { getraenk: [3.62, TISCH_Y, -2.14], essen: [3.3, TISCH_Y + 0.0085, -1.92], maslo: [3.02, TISCH_Y, -2.17], dzhem: [3.13, TISCH_Y, -2.27] };
    const GETRAENKE = ['chai', 'kofe', 'kapuchino', 'sok', 'voda_gaz', 'voda'];
    const schattenBild = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 8, 32, 32, 32); g.addColorStop(0, 'rgba(50,28,12,.5)'); g.addColorStop(1, 'rgba(50,28,12,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
    const schattenMat = new THREE.MeshBasicMaterial({ map: schattenBild, transparent: true, depthWrite: false }), schattenGeo = new THREE.PlaneGeometry(1, 1);
    k.entsorge(schattenBild, schattenMat, schattenGeo);
    const BREIT = { getraenk: 0.21, essen: 0.24, maslo: 0.16, dzhem: 0.1 };
    Object.entries(teile).forEach(([id, g]) => {
        const s = new THREE.Mesh(schattenGeo, schattenMat); s.rotation.x = -PI / 2; s.position.y = 0.0012; s.userData.einzeln = true;
        s.scale.setScalar(BREIT[GETRAENKE.includes(id) ? 'getraenk' : BREIT[id] ? id : 'essen']); g.add(s);
    });
    let landung = [];
    function auftischen(id) {
        const g = teile[id]; if (!g) return;
        g.position.set(...(GETRAENKE.includes(id) ? ORT.getraenk : ORT[id] || ORT.essen)); g.visible = true;
        landung.push({ g, y: g.position.y, t: 0 }); g.position.y += 0.22; k.fordere(3);
    }
    function abraeumen() { landung = []; Object.values(teile).forEach(g => { g.visible = false; }); k.fordere(2); }

    let minute = -1;
    const start = { x: 3.3, z: -0.75, dreh: 0, neig: -0.1 }, amTisch = { x: 3.3, z: -0.98, dreh: 0, neig: -0.33 };
    return {
        start,
        umgebungVon: [3.3, 1.6, -3.0], umgebungStaerke: 1.7,
        boden: 'pol',
        orteHilfe: 'oben den <strong>Platz</strong> wählen',
        orte: [
            { ru: 'Кафе́', de: 'Café (Überblick)', ...start },
            { ru: 'Стол', de: 'gedeckter Tisch', x: 3.3, z: -1.2, dreh: 0, neig: -0.75 },
            { ru: 'Сто́йка', de: 'Theke', x: 3.6, z: -3.2, dreh: 0, neig: -0.12 },
            { ru: 'Меню́', de: 'Kreidetafel', x: 1.32, z: -4.3, dreh: 0, neig: 0.08 },
            { ru: 'Ка́сса', de: 'Kasse', x: 5.0, z: -3.3, dreh: -0.15, neig: -0.12 },
            { ru: 'Окно́', de: 'Fenster zum Roten Platz', x: 2.1, z: -3.2, dreh: PI / 2, neig: -0.06 },
            { ru: 'Дива́н', de: 'Sitzbank', x: 4.4, z: -3.3, dreh: -PI / 2 - 0.3, neig: -0.15 },
            { ru: 'Самова́р', de: 'Anrichte mit Samowar', x: 3.0, z: -1.45, dreh: PI, neig: -0.22 },
        ],
        stufen: { entdecken: start, hoeren: start, dialog: amTisch, bezahlen: { x: 4.9, z: -3.35, dreh: -0.12, neig: -0.12 } },
        figuren: { kellnerin: natascha.kopfPunkt },
        jedesBild(dt, zeit, s) {
            schaut([natascha, gast], dt, s);
            const jetzt = new Date();
            if (jetzt.getMinutes() !== minute) { minute = jetzt.getMinutes(); malUhr(blatt.c, 256, jetzt); blatt.tex.needsUpdate = true; k.fordere(1); }
            if (landung.length) {
                landung.forEach(l => { l.t = Math.min(1, l.t + Math.min(dt, 0.05) / 0.4); l.g.position.y = l.y + 0.22 * Math.pow(1 - l.t, 3); });
                landung = landung.filter(l => l.t < 1); k.fordere(2);
            }
        },
        stufe(n) { if (n !== 'dialog') abraeumen(); },
        aktion(n, d) { if (n === 'auftischen') auftischen(d && d.id); else if (n === 'abraeumen') abraeumen(); },
        fertig() { modelle.spiegelungen({ cafe: [3.6, 1.5, -3.2], speisen: [3.3, 1.3, -1.9] }, { weit: 16, kasten: { cafe: [[X1, 0, Z1], [X2, H, Z2]] } }); },
    };
}

// ---------------------------------------------------------------- Malen
function malTafel(c, w, h, inhalt) {
    c.fillStyle = '#26332e'; c.fillRect(0, 0, w, h);
    let s = 5; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; for (let i = 0; i < 5; i++) r();
    for (let i = 0; i < 26; i++) { c.fillStyle = `rgba(230,240,232,${0.012 + r() * 0.02})`; c.save(); c.translate(r() * w, r() * h); c.rotate(-0.25 + r() * 0.3); c.fillRect(-180, -26, 360, 52); c.restore(); }      // gewischte Kreide
    const schrift = '"Caveat", "Segoe Print", cursive', kreide = '#f3efe4';
    const mal = () => {
        c.textBaseline = 'alphabetic'; c.fillStyle = kreide; c.textAlign = 'center'; c.font = `700 104px ${schrift}`; c.fillText('Меню', w / 2, 104);
        c.strokeStyle = '#e9b04a'; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.moveTo(w / 2 - 150, 128); c.quadraticCurveTo(w / 2, 144, w / 2 + 150, 124); c.stroke();
        const kurz = (ru) => ru.replace(/\u0301/g, '').replace(/^минеральная /, '').replace(/^./, z => z.toUpperCase());
        const spalte = (arten, x, b) => {
            let y = 200;
            arten.forEach(art => {
                const kopf = ((inhalt.arten || {})[art] || {}).ru; if (!kopf) return;
                c.textAlign = 'left'; c.fillStyle = '#e9b04a'; c.font = `700 56px ${schrift}`; c.fillText(kopf.replace(/\u0301/g, ''), x, y, b); y += 58;
                (inhalt.menue || []).filter(p => p.art === art).forEach(p => {
                    c.fillStyle = kreide; c.font = `600 45px ${schrift}`; c.textAlign = 'right'; c.fillText(`${p.preis} ₽`, x + b, y); c.textAlign = 'left'; c.fillText(kurz(p.ru), x, y, b - 142); y += 55;
                });
                y += 26;
            });
        };
        spalte(['getraenk', 'extra'], 34, 392); spalte(['essen'], 466, 528);
        c.strokeStyle = 'rgba(243,239,228,.35)'; c.lineWidth = 3; c.setLineDash([3, 14]); c.beginPath(); c.moveTo(446, 170); c.lineTo(446, h - 40); c.stroke(); c.setLineDash([]);
        c.strokeStyle = kreide; c.lineWidth = 5; c.beginPath(); c.arc(820, 800, 46, 0.1, Math.PI - 0.1); c.lineTo(866, 800); c.stroke(); c.beginPath(); c.arc(876, 814, 17, -1.4, 1.5); c.stroke();      // kleine Tasse
        [-18, 6].forEach(d => { c.beginPath(); c.moveTo(818 + d, 782); c.bezierCurveTo(804 + d, 766, 834 + d, 754, 818 + d, 736); c.stroke(); });
    };
    mal();
}

function malUhr(c, n, d) {
    const r = n / 2;
    c.fillStyle = '#fbf5e4'; c.fillRect(0, 0, n, n); c.fillStyle = '#2a2018'; c.font = `700 ${n * 0.13}px "Playfair Display", Georgia, serif`; c.textAlign = 'center'; c.textBaseline = 'middle';
    for (let i = 0; i < 60; i++) { const a = i * Math.PI / 30, g = i % 5 === 0; c.strokeStyle = '#2a2018'; c.lineWidth = g ? 4 : 1.5; c.beginPath(); c.moveTo(r + Math.sin(a) * r * 0.95, r - Math.cos(a) * r * 0.95); c.lineTo(r + Math.sin(a) * r * (g ? 0.87 : 0.91), r - Math.cos(a) * r * (g ? 0.87 : 0.91)); c.stroke(); }
    for (let i = 1; i < 13; i++) { const a = i * Math.PI / 6; c.fillText(i, r + Math.sin(a) * r * 0.71, r - Math.cos(a) * r * 0.71); }
    c.strokeStyle = '#1a140e'; c.lineCap = 'round';
    [[(d.getHours() % 12 + d.getMinutes() / 60) * Math.PI / 6, 0.46, 9], [d.getMinutes() * Math.PI / 30, 0.72, 5]].forEach(([a, l, b]) => { c.lineWidth = b; c.beginPath(); c.moveTo(r, r); c.lineTo(r + Math.sin(a) * r * l, r - Math.cos(a) * r * l); c.stroke(); });
    c.fillStyle = '#b3382a'; c.beginPath(); c.arc(r, r, 9, 0, 7); c.fill();
}

// Blick aus dem GUM nach Westen: links Basilius und Spasski-Turm, in der Mitte Mauer, Mausoleum und Senatskuppel, rechts der Nikolski-Turm
function malPlatz(c, w, h, l, re) {                 // l … re: sichtbarer Bereich (das Bild ragt links und rechts über 0 … w hinaus)
    const Y = h * 0.62, g = c.createLinearGradient(0, 0, 0, Y); g.addColorStop(0, '#5f9fd4'); g.addColorStop(0.7, '#b9d9ea'); g.addColorStop(1, '#f3e6c8'); c.fillStyle = g; c.fillRect(l, 0, re - l, h);
    for (let i = 0; i < 26; i++) { const x = l + i * 46, b = 40 + (i * 37) % 30, hh = 46 + (i * 53) % 62; c.fillStyle = ['#d8b98a', '#c9a283', '#b9c0b4', '#d9c9a4'][i % 4]; c.fillRect(x, Y - hh, b + 12, hh + 6); c.fillStyle = ['#7c5a48', '#5f7a6c', '#8a4a3a'][i % 3]; c.fillRect(x - 2, Y - hh - 7, b + 16, 8); c.fillStyle = 'rgba(70,80,92,.5)'; for (let j = 0; j < 3; j++) for (let m = 0; m * 20 < hh - 26; m++) c.fillRect(x + 8 + j * 15, Y - hh + 10 + m * 20, 7, 11); }      // Häuser jenseits der Moskwa
    let s = 11; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; for (let i = 0; i < 5; i++) r();
    for (let i = 0; i < 9; i++) { const x = l + r() * (re - l), y = h * (0.06 + r() * 0.26); for (let j = 0; j < 7; j++) { c.fillStyle = 'rgba(255,252,244,.5)'; c.beginPath(); c.ellipse(x + (j - 3) * 26, y + Math.sin(j * 2) * 8, 34, 15, 0, 0, 7); c.fill(); } }
    for (let i = 0; i < 78; i++) { c.fillStyle = ['#4f7a4a', '#5f8a52', '#41693f'][i % 3]; c.beginPath(); c.arc(w * 0.24 + i * w * 0.0112, Y - 92 - r() * 26, 22 + r() * 16, 0, 7); c.fill(); }      // Bäume hinter der Mauer
    c.fillStyle = '#e6c36a'; c.fillRect(w * 0.5, Y - 178, w * 0.17, 100); c.fillStyle = '#f6efdc'; for (let i = 0; i < 12; i++) c.fillRect(w * 0.5 + 8 + i * 29, Y - 166, 12, 30);
    c.fillStyle = '#3f7a5c'; c.beginPath(); c.ellipse(w * 0.585, Y - 178, 62, 50, 0, Math.PI, 0); c.fill(); c.fillStyle = '#f1e3b8'; c.fillRect(w * 0.585 - 62, Y - 182, 124, 9); c.strokeStyle = '#555'; c.lineWidth = 3; c.beginPath(); c.moveTo(w * 0.585, Y - 226); c.lineTo(w * 0.585, Y - 268); c.stroke();
    ['#fff', '#2b4fa8', '#c8302a'].forEach((f, i) => { c.fillStyle = f; c.fillRect(w * 0.585 + 2, Y - 268 + i * 7, 32, 7); });
    c.fillStyle = '#a5452f'; c.fillRect(w * 0.23, Y - 84, re - w * 0.23, 88); c.fillStyle = '#8d3624'; c.fillRect(w * 0.23, Y - 84, re - w * 0.23, 7);                                     // Kremlmauer mit Schwalbenschwänzen
    for (let x = w * 0.23; x < re; x += 21) { c.fillStyle = '#a5452f'; c.beginPath(); c.moveTo(x, Y - 82); c.lineTo(x, Y - 104); c.lineTo(x + 6.5, Y - 97); c.lineTo(x + 13, Y - 104); c.lineTo(x + 13, Y - 82); c.fill(); }
    const turm = (x, q, dach) => {
        c.fillStyle = '#ad4a33'; c.fillRect(x - 44 * q, Y - 220 * q, 88 * q, 222 * q); c.fillStyle = '#8d3624'; c.fillRect(x + 18 * q, Y - 220 * q, 26 * q, 222 * q); c.fillStyle = '#f0e2cb'; c.fillRect(x - 48 * q, Y - 224 * q, 96 * q, 8 * q); c.fillRect(x - 47 * q, Y - 120 * q, 94 * q, 5 * q);
        c.fillStyle = '#ad4a33'; c.fillRect(x - 30 * q, Y - 300 * q, 60 * q, 78 * q); c.fillStyle = '#f0e2cb'; c.fillRect(x - 33 * q, Y - 304 * q, 66 * q, 6 * q); c.fillStyle = '#16161a'; c.beginPath(); c.arc(x, Y - 264 * q, 25 * q, 0, 7); c.fill(); c.strokeStyle = '#e6b23c'; c.lineWidth = 4 * q; c.stroke(); c.beginPath(); c.moveTo(x, Y - 264 * q); c.lineTo(x, Y - 281 * q); c.moveTo(x, Y - 264 * q); c.lineTo(x + 12 * q, Y - 258 * q); c.stroke();
        c.fillStyle = '#ad4a33'; c.fillRect(x - 20 * q, Y - 340 * q, 40 * q, 38 * q); c.fillStyle = dach; c.beginPath(); c.moveTo(x - 24 * q, Y - 338 * q); c.lineTo(x, Y - 428 * q); c.lineTo(x + 24 * q, Y - 338 * q); c.fill();
        c.fillStyle = '#c8302a'; c.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, d = (i % 2 ? 5 : 12) * q; c.lineTo(x + Math.cos(a) * d, Y - 437 * q + Math.sin(a) * d); } c.fill(); c.fillStyle = '#3a1c14'; c.beginPath(); c.arc(x, Y - 38 * q, 15 * q, Math.PI, 0); c.rect(x - 15 * q, Y - 38 * q, 30 * q, 40 * q); c.fill();
    };
    turm(w * 0.3, 1, '#35705a'); turm(w * 0.93, 0.82, '#35705a');
    [[0, 128, 16], [16, 104, 18], [34, 80, 18], [52, 54, 18], [70, 34, 12]].forEach(([y, b, d], i) => { c.fillStyle = i % 2 ? '#3a2220' : '#7c2f28'; c.fillRect(w * 0.6 - b, Y - y - d + 2, b * 2, d); }); c.fillStyle = '#efe0cf'; c.font = '700 11px Georgia'; c.textAlign = 'center'; c.fillText('ЛЕНИН', w * 0.6, Y - 4);
    [0.4, 0.44, 0.49, 0.71, 0.75, 0.8, 0.85].forEach(x => { c.fillStyle = '#35604a'; c.beginPath(); c.moveTo(w * x - 17, Y + 4); c.lineTo(w * x, Y - 74); c.lineTo(w * x + 17, Y + 4); c.fill(); });                         // Blautannen
    basilius(c, w * 0.145, Y + 6, 1.55);
    const p = c.createLinearGradient(0, Y, 0, h); p.addColorStop(0, '#a49a8c'); p.addColorStop(1, '#7f766b'); c.fillStyle = p; c.fillRect(l, Y + 3, re - l, h - Y);                          // Pflaster
    for (let j = 0; j < 26; j++) { const y = Y + 5 + Math.pow(j / 26, 1.7) * (h - Y), d = 6 + j * 1.6; for (let x = l + (j % 2) * d; x < re; x += d * 2) { c.fillStyle = r() < 0.5 ? 'rgba(60,50,44,.16)' : 'rgba(240,230,212,.12)'; c.fillRect(x, y, d * 1.8, 2 + j * 0.35); } }
    for (let i = 0; i < 46; i++) {                                                                                                                                                  // Spaziergänger
        const x = l + r() * (re - l), t = r(), y = Y + 14 + t * 90, q = 0.55 + t * 0.95; c.fillStyle = 'rgba(40,30,24,.25)'; c.beginPath(); c.ellipse(x + 12 * q, y, 17 * q, 3 * q, 0, 0, 7); c.fill();
        c.fillStyle = ['#2f3b52', '#4a3a32', '#59616a'][i % 3]; c.fillRect(x - 5 * q, y - 17 * q, 4 * q, 17 * q); c.fillRect(x + 1 * q, y - 17 * q, 4 * q, 17 * q); c.fillStyle = ['#b8432f', '#2f6358', '#d6ab55', '#3f5c7d', '#efe6d4', '#7a4a6a'][i % 6]; c.beginPath(); c.roundRect(x - 7 * q, y - 39 * q, 14 * q, 25 * q, 5 * q); c.fill(); c.fillStyle = '#e6bb9a'; c.beginPath(); c.arc(x, y - 45 * q, 5 * q, 0, 7); c.fill(); c.fillStyle = ['#4a2c1a', '#2a1c14', '#b98a50'][i % 3]; c.beginPath(); c.arc(x, y - 46.5 * q, 5.2 * q, Math.PI, 0); c.fill();
    }
}

// Basilius-Kathedrale: Türme mit bunten Zwiebeln (dieselben Funktionen wie auf dem Plakat, werkzeuge/cafe_blender/malen.js)
function zwiebel(c, x, y, b, hh, f1, f2, art) {
    c.save(); c.beginPath(); c.moveTo(x - b * 0.62, y); c.bezierCurveTo(x - b * 1.35, y - hh * 0.36, x - b * 0.5, y - hh * 0.66, x, y - hh); c.bezierCurveTo(x + b * 0.5, y - hh * 0.66, x + b * 1.35, y - hh * 0.36, x + b * 0.62, y); c.closePath();
    c.fillStyle = f1; c.fill(); c.clip(); c.strokeStyle = f2; c.fillStyle = f2; c.lineWidth = b * 0.26;
    if (art === 'dreh') for (let i = -5; i < 7; i++) { c.beginPath(); c.moveTo(x + i * b * 0.5 - b, y + 4); c.quadraticCurveTo(x + i * b * 0.5, y - hh * 0.5, x + i * b * 0.5 + b * 0.7, y - hh); c.stroke(); }
    else if (art === 'streif') for (let i = -2; i < 3; i++) { c.beginPath(); c.moveTo(x + i * b * 0.52, y); c.quadraticCurveTo(x + i * b * 0.75, y - hh * 0.4, x, y - hh); c.stroke(); }
    else for (let j = 0; j < 7; j++) for (let i = -3; i < 4; i++) { c.beginPath(); c.arc(x + (i + (j % 2) / 2) * b * 0.48, y - j * hh * 0.13 - 3, b * 0.12, 0, 7); c.fill(); }
    c.restore(); c.strokeStyle = '#e6b23c'; c.lineWidth = Math.max(1.5, b * 0.08); c.beginPath(); c.moveTo(x, y - hh * 0.97); c.lineTo(x, y - hh * 1.26); c.moveTo(x - b * 0.16, y - hh * 1.16); c.lineTo(x + b * 0.16, y - hh * 1.16); c.stroke();
}
function basilius(c, x, y, s) {
    const turm = (d, br, ho, f) => { c.fillStyle = f; c.fillRect(x + d * s - br * s / 2, y - ho * s, br * s, ho * s); c.fillStyle = '#f0e4cf'; for (let k = 0; k < 3; k++) c.fillRect(x + d * s - br * s * 0.56, y - ho * s * (0.45 + k * 0.25), br * s * 1.12, 3 * s); c.fillStyle = '#5b2a20'; c.fillRect(x + d * s - 3 * s, y - ho * s * 0.86, 6 * s, 13 * s); };
    turm(-34, 26, 118, '#a8432f'); turm(38, 26, 112, '#b04a34'); zwiebel(c, x - 34 * s, y - 118 * s, 17 * s, 36 * s, '#3c7f58', '#e3b94a', 'streif'); zwiebel(c, x + 38 * s, y - 112 * s, 17 * s, 36 * s, '#2f5fa6', '#f1f1ea', 'streif');
    turm(0, 34, 150, '#b54e37'); c.fillStyle = '#b54e37'; c.beginPath(); c.moveTo(x - 19 * s, y - 148 * s); c.lineTo(x, y - 232 * s); c.lineTo(x + 19 * s, y - 148 * s); c.fill(); c.strokeStyle = '#efdcc0'; c.lineWidth = 2 * s; [-9, 0, 9].forEach(q => { c.beginPath(); c.moveTo(x + q * s, y - 150 * s); c.lineTo(x + q * 0.2 * s, y - 220 * s); c.stroke(); }); zwiebel(c, x, y - 228 * s, 7 * s, 18 * s, '#e6b23c', '#e6b23c', 'streif');
    turm(-66, 26, 82, '#b54e37'); turm(66, 26, 78, '#a8432f'); turm(-18, 24, 84, '#c05a40'); turm(22, 24, 80, '#b54e37');
    zwiebel(c, x - 66 * s, y - 82 * s, 18 * s, 38 * s, '#d8a12e', '#2f7a58', 'dreh'); zwiebel(c, x + 66 * s, y - 78 * s, 18 * s, 38 * s, '#c33b2e', '#f1ead8', 'dreh'); zwiebel(c, x - 18 * s, y - 84 * s, 15 * s, 32 * s, '#2f5fa6', '#e9c14c', 'punkt'); zwiebel(c, x + 22 * s, y - 80 * s, 15 * s, 32 * s, '#3c8a5c', '#c33b2e', 'punkt');
    c.fillStyle = '#a03f2c'; c.fillRect(x - 86 * s, y - 34 * s, 172 * s, 34 * s); c.fillStyle = '#f0e4cf'; c.fillRect(x - 88 * s, y - 37 * s, 176 * s, 5 * s); for (let i = 0; i < 9; i++) { c.fillStyle = '#4b241b'; c.beginPath(); c.arc(x + (-76 + i * 19) * s, y - 15 * s, 6 * s, Math.PI, 0); c.rect(x + (-82 + i * 19) * s, y - 15 * s, 12 * s, 15 * s); c.fill(); }
}
