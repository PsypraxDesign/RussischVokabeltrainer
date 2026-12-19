// Lenin-Mausoleum in 3D (Modul mavzoley): Vestibül → Trauerhalle → Kinosaal, alles ebenerdig, Norden = −z.
//   Vestibül:     grauer Granit, Bronzetür mit Tageslicht, Staatswappen als Relief, Ehrenwache im langen Mantel
//   Trauerhalle:  schwarzer Labradorit, rote Smalta-Fahnenbänder, Stufenpyramide als Decke, Glassarkophag auf Sockel
//   Kinosaal:     Art déco der 1930er, Leinwand mit Samtvorhang, 72 Sessel, 17 hinterleuchtete Filmplakate
// Teile: raum3d_masse.js (Maße), raum3d_stoffe.js (gemalte Oberflächen), raum3d_bau.js (Bauhelfer),
//        raum3d_vorraum.js (Vestibül + Halle), raum3d_kino.js (Kino, Leinwand, Plakate).
// Schnittstelle zum Baustein kino.js: stufen.kino, aktion('leinwand' | 'bild' | 'saal' | 'gesehen').

import { leute } from '/static/raum3d_leute.js';
import { V, H, K, DURCH1, DURCH2, TUER, KINO_STAND } from './raum3d_masse.js';
import { stoffe } from './raum3d_stoffe.js';
import { bau } from './raum3d_bau.js';
import { vorraum } from './raum3d_vorraum.js';
import { kino } from './raum3d_kino.js';

export default function (k) {
    const { THREE, G, stoff } = k;
    const { mensch } = leute(k);
    k.grenzen(K.x1, K.z1, K.x2, 0);

    const T = stoffe(k);
    const std = (o) => new THREE.MeshStandardMaterial(o);
    const basis = (o) => new THREE.MeshBasicMaterial(o);
    // Bronzetür: zwei Reihen mit je drei vertieften Füllungen, Messingleisten
    const tuerBild = k.bild('mav-tuer', 256, 676, (c, w, h) => {
        const g = c.createLinearGradient(0, 0, w, 0); g.addColorStop(0, '#5b4326'); g.addColorStop(0.5, '#7b5b33'); g.addColorStop(1, '#4f391f');
        c.fillStyle = g; c.fillRect(0, 0, w, h);
        for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) {
            const x = 20 + j * 118, y = 24 + i * 214, bw = 98, bh = 190;
            c.fillStyle = '#3d2c17'; c.fillRect(x, y, bw, bh);
            c.strokeStyle = '#d4ae62'; c.lineWidth = 4; c.strokeRect(x + 2, y + 2, bw - 4, bh - 4);
            c.strokeStyle = 'rgba(0,0,0,.55)'; c.lineWidth = 2; c.strokeRect(x + 10, y + 10, bw - 20, bh - 20);
            c.fillStyle = 'rgba(212,174,98,.55)'; c.beginPath(); c.arc(x + bw / 2, y + bh / 2, 20, 0, 7); c.fill();
            c.fillStyle = '#3d2c17'; c.beginPath(); c.arc(x + bw / 2, y + bh / 2, 12, 0, 7); c.fill();
        }
        c.fillStyle = '#d4ae62'; c.fillRect(0, 0, 8, h); c.fillRect(w - 8, 0, 8, h); c.fillRect(0, 0, w, 8); c.fillRect(0, h - 8, w, 8);
    });

    const M = {
        labra: std({ map: T.labra, roughness: 0.34, metalness: 0.12 }),
        granit: std({ map: T.granit, roughness: 0.45 }),
        marmor: std({ map: T.marmor, roughness: 0.28 }),
        hallenboden: std({ map: T.hallenboden, roughness: 0.2, metalness: 0.15 }),
        vboden: std({ map: T.vestibuelboden, roughness: 0.28 }),
        teppich: std({ map: T.teppich, roughness: 0.95 }),
        teppichBuehne: std({ color: 0x4a2a18, roughness: 0.6 }),
        kinowand: std({ map: T.kinowand, roughness: 0.85 }),
        kinodecke: std({ map: T.kinodecke, roughness: 0.9 }),
        messing: stoff(0xc19a4a, 0.32, 0.9), bronze: stoff(0x5a3d22, 0.4, 0.8),
        rot: stoff(0xa31c20, 0.25, 0.1), smalta: std({ color: 0xb01e24, roughness: 0.14, metalness: 0.1 }),
        schwarz: stoff(0x0b0c0f, 0.25, 0.2), holz: stoff(0x4a2a18, 0.5), holzdunkel: stoff(0x2e1a10, 0.55),
        stahl: stoff(0x9aa0a6, 0.35, 0.8), stahlDunkel: stoff(0x23262b, 0.5, 0.5), projektor: stoff(0x7b838c, 0.4, 0.6), spule: stoff(0x3c4148, 0.5, 0.6), leder: stoff(0x1e1a16, 0.6), mantel: stoff(0x59634f, 0.9),
        samtrot: stoff(0x6e1216, 0.9), anzug: stoff(0x23262d, 0.8), weissHemd: stoff(0xe8e4da, 0.8), decke: stoff(0x5f1a1c, 0.9),
        kissen: stoff(0xd9d4c5, 0.8), haut: stoff(0xd2b19a, 0.6), bart: stoff(0x7a5a3a, 0.8), haar: stoff(0x6a4a2a, 0.8),
        seil: stoff(0xa31c20, 0.85), tannen: stoff(0x2c5a34, 0.9), rotBlume: stoff(0xc4161c, 0.7), wandDunkel: stoff(0x4a1f1c, 0.7),
        sessel: std({ color: 0x8a1a20, roughness: 0.85 }),
        glas: std({ color: 0xcfe6ee, roughness: 0.04, metalness: 0, transparent: true, opacity: 0.14, depthWrite: false }),
        glasFenster: std({ color: 0xb8d0d8, roughness: 0.05, transparent: true, opacity: 0.12, depthWrite: false }),
        licht: basis({ color: new THREE.Color(0.85, 0.5, 0.2) }), lichtGold: basis({ color: new THREE.Color(1.05, 0.72, 0.34) }),
        pendel: basis({ color: new THREE.Color(1.25, 1.1, 0.85) }), lichtBudka: basis({ color: new THREE.Color(1.0, 0.95, 0.8) }),
        wappen: std({ map: T.wappen, roughness: 0.5, metalness: 0.35 }),
        stern: basis({ map: T.hallenstern, color: new THREE.Color(1.15, 1.1, 1.0) }),
        platz: basis({ map: T.platz }), tuerBild,
        vorhang: std({ map: T.samt, roughness: 0.9, side: THREE.DoubleSide }),
        leinwand: basis({ toneMapped: false }), schwarzLeer: basis({ color: 0x050505 }),
        sonne: basis({ map: T.sonne, color: new THREE.Color(1.1, 1.0, 0.9) }),
        plakat: basis({ color: new THREE.Color(1.12, 1.12, 1.12) }), plakette: std({ roughness: 0.4, metalness: 0.5 }),
        kegel: basis({ vertexColors: true, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, side: THREE.FrontSide, color: 0x000000 }),
        sternGold: basis({ color: new THREE.Color(1.6, 1.2, 0.3), side: THREE.DoubleSide }),
    };
    M.vorhangDoppel = M.vorhang;
    T.samt.repeat.set(1, 1);

    const b = bau(k, T);
    const vr = vorraum(k, b, T, M, mensch);
    const ki = kino(k, b, T, M);

    // ------------------------------------------------------------------ Licht: drei Punktlichter (je Bereich eins)
    const lichtV = new THREE.PointLight(0xffe0b0, 60, 13, 2); lichtV.position.set(0, 4.8, -3.1);
    const lichtH = new THREE.SpotLight(0xff9c78, 230, 16, 1.05, 0.8, 2); lichtH.position.set(0, 5.3, -11.8); lichtH.target.position.set(0, 0.6, -11.8);
    const lichtK = new THREE.PointLight(0xffd9a0, 95, 21, 2); lichtK.position.set(0, 5.0, -24.0);
    const grund = new THREE.AmbientLight(0xffe6cc, 0.9);
    k.szene.add(lichtV, lichtH, lichtH.target, lichtK, grund);
    const ENV = 0.7;
    ki.licht(lichtK, 95, ENV);

    // ------------------------------------------------------------------ Wände um die schmalen Teile des Hauses (Grenzen und Durchgänge)
    k.hindernis(-8, -17.2, V.x1, 2); k.hindernis(V.x2, -17.2, 8, 2);
    k.hindernis(-8, -6.75, DURCH1.x1, -6.25); k.hindernis(DURCH1.x2, -6.75, 8, -6.25);
    k.hindernis(-8, -17.25, DURCH2.x1, -16.75); k.hindernis(DURCH2.x2, -17.25, 8, -16.75);

    // ------------------------------------------------------------------ Knopf „hinaus auf den Roten Platz“ (nahe der Tür)
    const hinaus = document.createElement('button');
    hinaus.type = 'button'; hinaus.className = 'r3-einsteigen'; hinaus.hidden = true;
    hinaus.title = 'Das Mausoleum verlassen';
    hinaus.innerHTML = '🚪 На Кра́сную пло́щадь – <span class="ru">hinaus</span>';
    hinaus.addEventListener('click', () => { hinaus.hidden = true; hinaus.blur(); G.zeigeStadt3D(); });
    k.huelle.appendChild(hinaus);
    let nahTuer = false;
    const pruefeTuer = (s) => {
        const nah = s.z > -4.4 && Math.abs(s.x) < 4.5;
        if (nah !== nahTuer) { nahTuer = nah; hinaus.hidden = !nah; }
    };

    return {
        start: { x: 0, z: -1.3, dreh: 0, neig: 0.15 },
        umgebungVon: [0, 2.4, -11.5], umgebungStaerke: ENV,
        orteHilfe: 'oben den <strong>Bereich</strong> wählen',
        boden: (x, z) => (z < K.z2 ? 'kovyor' : 'pol'),
        orte: [
            { ru: 'Вестибю́ль', de: 'Vorhalle', x: 0, z: -1.3, dreh: 0, neig: 0.15 },
            { ru: 'Тра́урный зал', de: 'Trauerhalle', x: 0, z: -8.3, dreh: 0, neig: 0.1 },
            { ru: 'Кинозал', de: 'Kinosaal', x: 0, z: -18.6, dreh: 0, neig: 0.04 },
            { ru: 'Экра́н', de: 'Leinwand', ...KINO_STAND },
            { ru: 'Плака́ты', de: 'Plakatwand', x: 4.9, z: -24.0, dreh: -Math.PI / 2, neig: 0.0 },
        ],
        stufen: { kino: { ...KINO_STAND } },
        figuren: {},
        jedesBild(dt, zeit, s) { pruefeTuer(s); },
        stufe(name) { ki.stufe(name); },
        aktion(name, daten) { if (name === 'platz') return { ...KINO_STAND }; return ki.aktion(name, daten); },
        ende() { hinaus.remove(); ki.ende(); },
    };
}
