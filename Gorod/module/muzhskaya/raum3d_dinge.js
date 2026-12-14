// Herrenmode in 3D – Kabinen mit Vorhang, Standspiegel, Kasse, Maßatelier und die Menschen im Laden.
// Gesprächspartner (Verkäufer, Kassiererin, Schneider) und zwei Verkaufsberater zum Fragen (Auskunft) stehen hier,
// dazu ein Kunde. Die Klickflächen der Wörter und des Drumherums werden gleich mit gemeldet.

import { INNEN } from './raum3d_laden.js';

export function dinge(k, M, C, mensch, L) {
    const { THREE } = k, Q = k.quader, R = {};
    const hs = (id, box, von) => k.hotspot(id, box, von);
    const zn = (id, box, opt) => k.zone(id, box, opt);
    const holz = k.stoff(0x5b3a22, 0.5), holzHell = k.stoff(0xa07a52, 0.5), messing = k.stoff(0xc9a24a, 0.3, 0.9);

    // ------------------------------------------------------------------ Umkleidekabinen an der Westwand, Öffnung nach Osten
    const kabA = M.kabine({ x: INNEN.x1 + 0.55, z: -5.85, ry: Math.PI / 2, farbe: '#243a63', seite: 1 });
    const kabB = M.kabine({ x: INNEN.x1 + 0.55, z: -4.7, ry: Math.PI / 2, farbe: '#243a63', seite: -1 });
    [kabA, kabB].forEach((kb, i) => {
        hs('hs-primerochnaya', kb.quaderKabine, [-5.6, i ? -3.4 : -4.4]);
        zn('zanaveska', kb.quaderVorhang);
        C.hind(kb.quaderKabine.min.x, kb.quaderKabine.min.z, kb.quaderKabine.max.x, kb.quaderKabine.max.z);
    });
    hs('hs-razmer', L.schildRazmer, [-4.8, -2.4]);     // Schild über den Kabinen
    R.kabine = [kabA, kabB];

    // ------------------------------------------------------------------ Standspiegel
    const spiegel = M.spiegelfigur({ x: INNEN.x1 + 0.24, z: -2.7, ry: Math.PI / 2, breite: 0.85, hoehe: 1.95, frau: false });
    hs('hs-zerkalo', spiegel.quader, [-5.8, -2.7]);
    C.hind(INNEN.x1, -3.2, INNEN.x1 + 0.55, -2.2);
    R.spiegel = spiegel;

    // ------------------------------------------------------------------ Kasse an der Ostwand
    const ka = M.kasse({ x: INNEN.x2 - 0.9, z: 3.6, ry: -Math.PI / 2, w: 1.8, d: 0.7 });
    hs('hs-kassa', ka.quader, [5.9, 3.6]);
    hs('hs-kassa', ka.quaderTerminal);
    zn('ekran', ka.quaderGeraet);
    zn('paket_m', ka.quaderTueten);
    C.hind(ka.quader.min.x, ka.quader.min.z, ka.quader.max.x, ka.quader.max.z);
    R.kasse = ka;
    // Verkäuferin und Kasse
    const kassirsha = mensch({ x: ka.verkaeufer.x, z: ka.verkaeufer.z, ry: ka.verkaeufer.ry, frau: true, oben: 0x7a1f3d, aermel: 0x7a1f3d, hose: 0x2a2a30, haar: 0x3a2518, brauen: '#3a2518', hautFarbe: '#e8bfa0', haut: 0xe8bfa0, arme: 'vor' });
    hs('hs-kassirsha', Q(kassirsha.x - 0.3, 0.55, kassirsha.z - 0.28, kassirsha.x + 0.3, 1.85, kassirsha.z + 0.28), [5.9, 3.8]);
    R.kassirsha = kassirsha;

    // ------------------------------------------------------------------ Maßatelier in der Nordostecke
    const Ax = 6.35, Az = -4.3;                    // Zuschneidetisch
    {
        const regal = M.wandregal({ x1: 4.6, z1: INNEN.z1, x2: 8.3, z2: INNEN.z1, faecher: 3, hoehe: 2.2, tiefe: 0.45, felder: 3 });
        zn('polka', regal.quader);
        // Stoffballen: wenige Vorlagen, die Reihen sind Klone (teilen Geometrie und Material)
        const protos = [M.stoffballen('#6d737c', { muster: 'tweed', l: 0.45, r: 0.085, x: 0, z: 0 }), M.stoffballen('#2b5fa8', { muster: 'streifen', l: 0.45, r: 0.085, x: 0, z: 0 })];
        protos.forEach(p => p.g.removeFromParent());
        const ballen = [];
        regal.faecher.forEach((f) => {
            const mx = (f.x1 + f.x2) / 2, mz = (f.z1 + f.z2) / 2 + f.vorn[1] * 0.2;
            for (let i = 0; i < 3; i++) {
                const c = protos[(i + f.ebene + f.feld) % 2].g.clone();
                c.position.set(f.x1 + (i + 0.6) * (f.x2 - f.x1) / 3.1, f.y, mz);
                c.rotation.y = i * 1.1;
                k.fest.add(c);
                ballen.push(c);
            }
        });
        const rb = regal.quader;
        zn('tkan', Q(rb.min.x + 0.03, 0.12, INNEN.z1, rb.max.x - 0.03, 2.1, rb.max.z + 0.03));
        C.hind(rb.min.x, INNEN.z1, rb.max.x, rb.max.z);
        R.atelierRegal = regal;

        const tisch = M.tisch({ x: Ax, z: Az, w: 2.6, d: 1.1, h: 0.92, platte: 'holz', farbe: '#a07a52', beine: 'holz' });
        zn('stol', tisch.quader);
        C.hind(Ax - 1.3, Az - 0.55, Ax + 1.3, Az + 0.55);
        R.zuschneidetisch = { x: Ax, z: Az, w: 2.6, d: 1.1, y: 0.92 };
        // Schere
        {
            const chrom = k.stoff(0xc8ccd0, 0.25, 0.9), schwarz = chrom;
            const sx = Ax - 0.9, sz = Az + 0.25, y = 0.93;
            const g = new THREE.Group(); g.position.set(sx, y, sz); g.rotation.y = 0.6; k.fest.add(g);
            [0.09, -0.09].forEach(a => { const b = k.kiste(0.014, 0.006, 0.26, chrom, 0, 0, 0.12, g); b.rotation.y = a; });
            [0.12, -0.12].forEach(a => { const t = k.netz(new THREE.TorusGeometry(0.036, 0.007, 6, 14), schwarz, a * 0.62, 0.012, -0.065, g); t.rotation.x = Math.PI / 2; });
            zn('nozhnitsy', Q(sx - 0.14, y - 0.01, sz - 0.12, sx + 0.14, y + 0.04, sz + 0.28));
        }
        // Maßband (liegt auf dem Tisch)
        {
            const band = k.bild('mu-massband', 512, 32, (c, w, h) => {
                c.fillStyle = '#f2c230'; c.fillRect(0, 0, w, h);
                c.fillStyle = '#2a2a2a'; c.font = '700 14px Manrope';
                for (let i = 0; i < 40; i++) { c.fillRect(i * 12.8, 0, 1.5, i % 5 === 0 ? 18 : 9); if (i % 5 === 0) c.fillText(String(i * 2), i * 12.8 + 3, 29); }
            });
            const m = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 0.045), new THREE.MeshStandardMaterial({ map: band, roughness: 0.6, side: THREE.DoubleSide }));
            m.rotation.x = -Math.PI / 2; m.position.set(Ax + 0.15, 0.925, Az - 0.35); m.rotation.z = 0.08;
            m.receiveShadow = true; k.fest.add(m);
            zn('santimetr', Q(Ax - 0.4, 0.92, Az - 0.42, Ax + 0.7, 0.95, Az - 0.28));
        }
        // Garnrollen (eine Instanz-Zeichnung mit Farben) – liegen neben der Nähmaschine
        {
            const geo = new THREE.CylinderGeometry(0.03, 0.03, 0.055, 12);
            const cols = [0xc8302a, 0x2b5fa8, 0xe8bd3c, 0x3f7d4e, 0xf4f1ea, 0x26262c];
            const liste = cols.map((f, i) => ({ x: INNEN.x2 - 0.5 + (i % 3) * 0.1, y: 0.78 + 0.0275, z: -4.13 + Math.floor(i / 3) * 0.075, farbe: f }));
            k.instanzen(geo, new THREE.MeshStandardMaterial({ roughness: 0.6 }), liste);
            zn('nitki', Q(INNEN.x2 - 0.56, 0.78, -4.19, INNEN.x2 - 0.24, 0.87, -4.02));
        }
        // Nähmaschine auf dem Tritt-Tisch an der Ostwand
        const nm = M.naehmaschine({ x: INNEN.x2 - 0.35, z: -3.55, ry: -Math.PI / 2, untergestell: true });
        zn('shveynaya_mashina', nm.quader);
        C.hind(INNEN.x2 - 0.7, -4.2, INNEN.x2, -3.2);
        // Schneiderbüste
        const bs = M.schneiderpuppe({ x: 4.95, z: -3.55, ry: 0.5 });
        zn('byust', bs.quader);
        C.hind(4.65, -3.85, 5.25, -3.25);
        R.nahtisch = nm;
    }
    // Schneider hinter dem Tisch (Schürze, Maßband um den Hals)
    const portnoy = mensch({ x: Ax, z: -5.62, ry: 0, oben: 0xe9e4d6, aermel: 0xe9e4d6, hose: 0x2f2f36, haar: 0x9a9a9a, brauen: '#8a8a8a', hautFarbe: '#e2b48e', haut: 0xe2b48e, arme: 'vor' });
    zn('portnoy', Q(portnoy.x - 0.3, 0.0, portnoy.z - 0.28, portnoy.x + 0.3, 1.85, portnoy.z + 0.28));
    C.hind(portnoy.x - 0.32, portnoy.z - 0.32, portnoy.x + 0.32, portnoy.z + 0.32);
    R.portnoy = portnoy;

    // ------------------------------------------------------------------ Verkäufer (Gesprächspartner) und zwei Verkaufsberater (Auskunft)
    const prodavets = mensch({ x: -6.5, z: -4.1, ry: 1.0, oben: 0xf4f1ea, aermel: 0xf4f1ea, hose: 0x2a2a30, haar: 0x2a1c14, brauen: '#2a1c14', hautFarbe: '#e2b48e', haut: 0xe2b48e, arme: 'vor' });
    hs('hs-prodavets', Q(prodavets.x - 0.3, 0, prodavets.z - 0.28, prodavets.x + 0.3, 1.85, prodavets.z + 0.28), [-4.4, -2.4]);
    C.hind(prodavets.x - 0.32, prodavets.z - 0.32, prodavets.x + 0.32, prodavets.z + 0.32);
    R.prodavets = prodavets;
    const helfer = [
        { x: 0.0, z: -3.0, ry: 0.3, haar: 0x6a4a2a, brauen: '#5a3e22', hautFarbe: '#e2b48e', haut: 0xe2b48e, stimme: 'maennlich' },          // vorn an der Tür
        { x: 3.6, z: -2.9, ry: -0.5, frau: true, haar: 0xb8863a, brauen: '#8a6428', hautFarbe: '#e8bfa0', haut: 0xe8bfa0, stimme: 'weiblich' },             // beim Regal
    ].map(o => {
        const p = mensch({ oben: 0x4a4a52, aermel: 0x4a4a52, hose: 0x2a2a30, arme: 'unten', ...o });
        C.hind(o.x - 0.3, o.z - 0.3, o.x + 0.3, o.z + 0.3);
        return Object.assign(p, { stimme: o.stimme });
    });
    R.helfer = helfer;
    // ein Kunde, der in der Mitte stöbert
    const kunde = mensch({ x: 5.0, z: -1.3, ry: -1.7, oben: 0x3f7d4e, aermel: 0x3f7d4e, hose: 0x2b5fa8, haar: 0x3a2a1e, brauen: '#3a2a1e', hautFarbe: '#dcae8a', haut: 0xdcae8a, arme: 'unten' });
    zn('pokupatel', Q(kunde.x - 0.3, 0, kunde.z - 0.28, kunde.x + 0.3, 1.8, kunde.z + 0.28));
    C.hind(kunde.x - 0.32, kunde.z - 0.32, kunde.x + 0.32, kunde.z + 0.32);
    R.kunde = kunde;
    R.leute = [prodavets, kassirsha, portnoy, ...helfer, kunde];
    return R;
}
