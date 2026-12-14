// Herrenmode in 3D – die Ware und ihre Möbel: Anzüge, Hosen, Holzregal (Hemden, Pullover, Jeans), Warentisch (Krawatten,
// Gürtel, Socken, Schal, Mütze), Mantelständer, Schuhregal, Puppen, Kommode, Stuhl, Sitzecke. Meldet die Klickflächen
// (Wörter, Drumherum, Ziele für „Aufräumen“) und liefert in R die freien Plätze, auf die der Raum Aufgeräumtes legt.
// Regel: Was ein Wort der Stufen ist (Anzug, Hose, Hemd …), steht nur an seiner Klickfläche; die Fläche des Wortes ragt
// ein Stück vor die Fläche des Möbels (Drumherum), damit sie zuerst getroffen wird.

import { INNEN } from './raum3d_laden.js';

export function ware(k, M, C) {
    const { THREE } = k, Q = k.quader, R = {};
    const hs = (id, box, von) => k.hotspot(id, box, von);
    const zn = (id, box, opt) => k.zone(id, box, opt);
    const zl = (id, box, von) => k.ziel(id, box, von);
    const holz = k.stoff(0x5b3a22, 0.5), holzHell = k.stoff(0x8a5a35, 0.5), messing = k.stoff(0xc9a24a, 0.3, 0.9);
    const Z0 = INNEN.z1;                     // Innenseite der Nordwand
    const tmp = (g, order = 'YXZ') => { g.rotation.order = order; return g; };

    // ------------------------------------------------------------------ Nordwand: Anzüge und Hosen auf Wandstangen
    const rodY = 1.65, zRod = Z0 + 0.28;
    const rack = (x1, x2, art, farben, wort, von) => {
        M.stange({ x1, z1: zRod, x2, z2: zRod, y: rodY });
        M.kleiderreihe(art, farben, { x1: x1 + 0.15, x2: x2 - 0.15, y: rodY, z: zRod, abstand: 0.2 });
        hs(wort, Q(x1, 0.4, Z0, x2, rodY - 0.02, zRod + 0.42), von);
        zn('veshalka', Q(x1, rodY - 0.03, zRod - 0.3, x2, rodY + 0.1, zRod + 0.1));
        C.hind(x1 - 0.05, Z0, x2 + 0.05, zRod + 0.42);
    };
    rack(-6.3, -3.8, 'anzug', ['grau', 'blau', 'schwarz'], 'hs-kostyum', [-5.0, -3.0]);
    rack(-3.5, -1.3, 'hose', ['schwarz', 'grau', 'blau', 'beige'], 'hs-bryuki', [-2.4, -3.0]);

    // ------------------------------------------------------------------ großes Holzregal: Hemden oben, Pullover Mitte, Jeans unten
    const regal = M.wandregal({ x1: -0.4, z1: Z0, x2: 3.6, z2: Z0, faecher: 3, hoehe: 2.1, tiefe: 0.42, felder: 4 });
    const farbenReihe = { 2: ['weiss', 'hellblau', 'weiss', 'hellblau'], 1: ['gruen', 'grau', 'gruen', 'grau'], 0: ['blau', 'blau', 'blau', 'blau'] };
    const artReihe = { 2: 'hemd', 1: 'pulli', 0: 'jeans' };
    R.regalFrei = {};
    regal.faecher.forEach((f) => {
        const mx = (f.x1 + f.x2) / 2, mz = (f.z1 + f.z2) / 2 + f.vorn[1] * 0.16;
        if (f.ebene < 2 && f.feld === 3) { R.regalFrei[f.ebene] = { x: mx, y: f.y, z: mz }; return; }     // dieses Fach bleibt frei (zum Einräumen)
        let y = f.y;
        const n = f.ebene === 2 ? 5 : 4;
        for (let i = 0; i < n; i++) {
            const s = M.stueck(artReihe[f.ebene], farbenReihe[f.ebene][f.feld], { lage: 'gefaltet', x: mx, y, z: mz, ry: (i % 2 ? 0.05 : -0.04) });
            y += s.userData.h;
        }
    });
    const rg = regal.quader;
    const zRand = rg.max.z;
    [2, 1, 0].forEach(e => {
        const ys = regal.faecher.filter(f => f.ebene === e)[0].y;
        const hoch = e === 2 ? 0.55 : 0.6;
        hs(e === 2 ? 'hs-rubashka' : e === 1 ? 'hs-sviter' : 'hs-dzhinsy', Q(rg.min.x + 0.02, ys, Z0, rg.max.x - 0.02, ys + hoch, zRand + 0.03), [1.6, -3.2]);
    });
    zn('polka', rg);
    zl('ziel-polka', rg, [1.6, -3.2]);
    C.hind(rg.min.x, Z0, rg.max.x, zRand + 0.02);
    R.regal = regal;

    // ------------------------------------------------------------------ Warentisch in der Mitte
    const T = { x: 0.7, z: 0.4, w: 2.2, d: 1.0, h: 0.85 };
    const tisch = M.tisch({ x: T.x, z: T.z, w: T.w, d: T.d, h: T.h, platte: 'holz', farbe: '#6b4528' });
    zn('stol', tisch.quader); zl('ziel-stol', tisch.quader, [0.7, 2.4]);
    C.hind(T.x - T.w / 2, T.z - T.d / 2, T.x + T.w / 2, T.z + T.d / 2);
    const ty = T.h;
    // Krawattenständer: Mittelstange, Messingscheibe, Krawatten rundum (zwei Haken bleiben frei)
    {
        const sx = -0.15, sz = 0.35, hoehe = 0.52;
        k.zylinder(0.13, 0.03, holz, sx, ty, sz, 20);
        k.zylinder(0.012, hoehe, messing, sx, ty + 0.03, sz, 8);
        k.zylinder(0.17, 0.014, messing, sx, ty + hoehe, sz, 24);
        const cols = ['rot', 'blau', 'gruen', 'rot', 'blau', 'schwarz'];
        R.staender = { x: sx, z: sz, y: ty + hoehe, r: 0.15, frei: [] };
        for (let i = 0; i < 8; i++) {
            const a = i * Math.PI / 4;
            const px = sx + Math.sin(a) * 0.15, pz = sz + Math.cos(a) * 0.15;
            if (i < 6) M.stueck('krawatte', cols[i], { lage: 'buegel', x: px, y: ty + hoehe - 0.0, z: pz, ry: a });
            else R.staender.frei.push({ x: px, y: ty + hoehe, z: pz, ry: a });
        }
        const box = Q(sx - 0.3, ty, sz - 0.3, sx + 0.3, ty + hoehe + 0.06, sz + 0.3);
        hs('hs-galstuk', box, [0.7, 2.4]); zl('ziel-stoyka', box, [0.7, 2.4]);
        zn('stoyka', Q(sx - 0.16, ty, sz - 0.16, sx + 0.16, ty + 0.05, sz + 0.16));
    }
    // Gürtel (aufgerollt) – 3 Stück
    {
        [[0.25, 0.1, 0.2], [0.5, 0.3, -0.5], [0.3, 0.62, 0.9]].forEach(([x, z, ry]) => M.stueck('guertel', 'braun', { lage: 'liegend', x: T.x - 0.4 + x - 0.25 + 0.25, y: ty, z: T.z - 0.5 + z, ry }));
        hs('hs-remen', Q(T.x - 0.55, ty, T.z - 0.5, T.x - 0.05, ty + 0.12, T.z + 0.5), [0.7, 2.4]);
    }
    // Schachtel mit Socken
    {
        const bx = T.x + 0.5, bz = T.z - 0.22;
        const kiste = M.kiste({ x: bx, z: bz, w: 0.44, d: 0.32, h: 0.12, y: ty, farbe: '#b98c52' });
        [-0.1, 0.1].forEach((dx) => M.stueck('socken', 'schwarz', { lage: 'liegend', x: bx + dx, y: ty + 0.02, z: bz, ry: Math.PI / 2 }));
        const box = Q(bx - 0.23, ty, bz - 0.17, bx + 0.23, ty + 0.13, bz + 0.17);
        zn('korobka', box); zl('ziel-korobka', box, [0.7, 2.4]);
        hs('hs-noski', Q(bx - 0.19, ty + 0.1, bz - 0.14, bx + 0.19, ty + 0.17, bz + 0.14), [0.7, 2.4]);
        R.korobka = { x: bx, y: ty + 0.03, z: bz };
    }
    // Schal und Mütze
    M.stueck('schal', 'rot', { lage: 'liegend', x: T.x + 0.45, y: ty, z: T.z + 0.3, ry: 0.35 });
    hs('hs-sharf', Q(T.x + 0.15, ty, T.z + 0.05, T.x + 0.75, ty + 0.08, T.z + 0.5), [0.7, 2.4]);
    M.stueck('muetze', 'grau', { lage: 'stehend', x: T.x + 0.85, y: ty, z: T.z + 0.18, ry: 0.3 });
    hs('hs-shapka', Q(T.x + 0.68, ty, T.z - 0.02, T.x + 1.02, ty + 0.2, T.z + 0.38), [0.7, 2.4]);
    // Preisschild (steht an der Tischkante)
    {
        const pl = k.kiste(0.2, 0.1, 0.012, messing, T.x - 0.45, ty + 0.012, T.z + 0.43);
        pl.rotation.x = -0.25;
        zn('tsennik', Q(T.x - 0.56, ty, T.z + 0.38, T.x - 0.34, ty + 0.13, T.z + 0.48));
    }
    R.tischFrei = [{ x: T.x - 0.55, z: T.z - 0.38 }, { x: T.x - 0.35, z: T.z + 0.2 }, { x: T.x + 0.2, z: T.z + 0.38 }, { x: T.x + 0.15, z: T.z - 0.15 }];
    R.tisch = { ...T, y: ty };

    // ------------------------------------------------------------------ Puppen: Sakko-Büste und Einkleid-Puppe auf dem Podium
    {
        const b = M.puppe({ x: -4.9, z: 1.9, ry: 0.4, frau: false, kopflos: true, kleidung: [{ art: 'sakko', farbe: 'braun' }] });
        hs('hs-pidzhak', b.quader, [-3.7, 3.7]);
        C.hind(-5.25, 1.55, -4.55, 2.25);
        R.bueste = b;
        const pod = M.podium({ x: -2.5, z: 1.1, r: 0.7, h: 0.22 });
        zn('podium', pod.quader);
        C.hind(-3.25, 0.35, -1.75, 1.85);
        const standard = [{ art: 'anzug', farbe: 'blau' }, { art: 'krawatte', farbe: 'rot' }];
        const p = M.puppe({ x: -2.5, z: 1.1, ry: 0.3, frau: false, podest: 0.22, kleidung: standard });
        zn('maneken', p.quader); zl('ziel-maneken', p.quader, [-2.0, 3.5]);
        R.puppe = p; R.puppeStandard = standard;
    }

    // ------------------------------------------------------------------ Mantelständer (freistehend) mit Mänteln und Jacken
    {
        const x1 = 4.6, x2 = 7.1, z = 0.4, y = rodY;
        M.stange({ x1, z1: z, x2, z2: z, y, stehend: true });
        M.kleiderreihe('mantel', ['beige', 'grau', 'schwarz', 'braun'], { x1: x1 + 0.2, x2: 5.75, y, z, abstand: 0.2 });
        M.kleiderreihe('jacke', ['braun', 'gruen', 'schwarz', 'blau'], { x1: 5.9, x2: 6.55, y, z, abstand: 0.2 });
        hs('hs-palto', Q(x1 + 0.05, 0.4, z - 0.32, 5.82, y - 0.02, z + 0.32), [5.4, 2.3]);
        hs('hs-kurtka', Q(5.82, 0.55, z - 0.32, 6.62, y - 0.02, z + 0.32), [5.4, 2.3]);
        zn('veshalka', Q(x1 - 0.05, y - 0.05, z - 0.08, x2 + 0.05, y + 0.14, z + 0.08));
        zn('veshalka', Q(x1 - 0.08, 0, z - 0.3, x1 + 0.08, y + 0.1, z + 0.3));
        zn('veshalka', Q(x2 - 0.08, 0, z - 0.3, x2 + 0.08, y + 0.1, z + 0.3));
        zl('ziel-veshalka', Q(x1 - 0.1, 0, z - 0.34, x2 + 0.1, y + 0.15, z + 0.34), [5.4, 2.3]);
        C.hind(x1 - 0.1, z - 0.34, x2 + 0.1, z + 0.34);
        R.mantelstange = { frei: [6.72, 6.84, 6.96], y, z };
    }

    // ------------------------------------------------------------------ Schuhregal an der Ostwand
    {
        const sr = M.schuhregal({ x: INNEN.x2, z: 0.4, ry: -Math.PI / 2, w: 1.4, hoehe: 1.3, reihen: 4 });
        const farben = ['schwarz', 'braun', 'schwarz', 'schwarz', 'braun', 'schwarz', 'braun', 'schwarz', 'schwarz', 'braun'];
        R.schuhFrei = [];
        sr.plaetze.forEach((p, i) => {
            const frei = i % 3 === 2 && i > 5;
            if (frei || i >= 13) { R.schuhFrei.push(p); return; }
            const s = M.stueck('schuhe', farben[i % farben.length], { lage: 'stehend', x: p.x, y: p.y, z: p.z });
            tmp(s).rotation.set(p.rx, p.ry, 0);
        });
        const b = sr.quader;
        hs('hs-botinki', Q(b.min.x - 0.04, b.min.y + 0.1, b.min.z + 0.05, b.max.x, b.max.y - 0.08, b.max.z - 0.05), [6.3, 1.9]);
        zn('polka_obuvi', b); zl('ziel-obuv', b, [6.3, 1.9]);
        C.hind(b.min.x, b.min.z, b.max.x, b.max.z);
        R.schuhregal = sr;
    }

    // ------------------------------------------------------------------ Kommode an der Westwand (oberste Schublade steht offen)
    {
        const cx = INNEN.x1 + 0.3, cz = 1.7, g = new THREE.Group();
        g.position.set(cx, 0, cz); g.rotation.y = Math.PI / 2; k.fest.add(g);
        const kb = (w, h, d, mat, x, y, z) => k.kiste(w, h, d, mat, x, y, z, g);
        const dunkel = holz;
        kb(1.3, 0.82, 0.55, holz, 0, 0, 0);
        kb(1.3, 0.04, 0.2, holzHell, 0, 0.82, -0.17);             // Deckplatte nur hinten
        kb(1.3, 0.04, 0.12, holzHell, 0, 0.82, 0.25);
        for (let i = 0; i < 2; i++) {                                // zwei geschlossene Schubladen (unten)
            kb(1.2, 0.24, 0.02, holzHell, 0, 0.04 + i * 0.26, 0.285);
            kb(0.14, 0.03, 0.03, messing, 0, 0.14 + i * 0.26, 0.31);
        }
        // oberste Schublade: 0,22 m herausgezogen, oben offen
        const dz = 0.22;
        kb(1.2, 0.22, 0.02, holzHell, 0, 0.56, 0.285 + dz);
        kb(0.14, 0.03, 0.03, messing, 0, 0.66, 0.31 + dz);
        kb(1.2, 0.02, 0.5 + dz, dunkel, 0, 0.58, 0.02 + dz / 2 - 0.0);
        kb(0.02, 0.18, 0.5 + dz, holzHell, -0.59, 0.58, 0.02 + dz / 2);
        kb(0.02, 0.18, 0.5 + dz, holzHell, 0.59, 0.58, 0.02 + dz / 2);
        kb(1.2, 0.18, 0.02, holzHell, 0, 0.58, -0.23);
        const box = Q(cx - 0.3, 0, cz - 0.68, cx + 0.3 + dz, 0.86, cz + 0.68);
        zn('yashchik', box); zl('ziel-yashchik', box, [-5.8, 1.7]);
        C.hind(cx - 0.3, cz - 0.68, cx + 0.3 + dz, cz + 0.68);
        // Platz im offenen Kasten (Welt): x = cx + 0,3 .. , Länge entlang z
        R.kasten = { x: cx + 0.12, y: 0.61, z1: cz - 0.38, z2: cz + 0.38 };
    }

    // ------------------------------------------------------------------ Stuhl neben dem Spiegel
    {
        const sx = -7.3, sz = -1.35, g = new THREE.Group();
        g.position.set(sx, 0, sz); g.rotation.y = Math.PI / 2 - 0.25; k.fest.add(g);
        const kb = (w, h, d, mat, x, y, z) => k.kiste(w, h, d, mat, x, y, z, g);
        kb(0.44, 0.04, 0.44, holzHell, 0, 0.44, 0);
        [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => kb(0.04, 0.44, 0.04, holz, a * 0.19, 0, b * 0.19));
        [-1, 1].forEach(a => kb(0.04, 0.5, 0.04, holz, a * 0.19, 0.48, -0.19));
        [0.62, 0.8].forEach(y => kb(0.4, 0.07, 0.03, holzHell, 0, y, -0.19));
        const box = Q(sx - 0.28, 0, sz - 0.28, sx + 0.28, 1.0, sz + 0.28);
        zn('stul', box); zl('ziel-stul', box, [-5.6, -1.2]);
        C.hind(sx - 0.28, sz - 0.28, sx + 0.28, sz + 0.28);
        R.stuhl = { x: sx, y: 0.46, z: sz, ry: Math.PI / 2 - 0.25 };
    }

    // ------------------------------------------------------------------ Haken an der Westwand neben den Kabinen
    {
        const hz = -3.55, hx = INNEN.x1;
        k.kiste(0.03, 0.1, 0.7, holz, hx + 0.015, 1.65, hz);                       // Leiste
        const haken = [];
        [-0.22, 0.22].forEach(dz => {
            k.zylinder(0.009, 0.1, messing, hx + 0.08, 1.67, hz + dz, 6).rotation.z = Math.PI / 2;
            k.netz(new THREE.SphereGeometry(0.02, 8, 6), messing, hx + 0.13, 1.68, hz + dz);
            haken.push({ x: hx + 0.11, y: 1.68, z: hz + dz });
        });
        const box = Q(hx, 1.45, hz - 0.4, hx + 0.3, 1.95, hz + 0.4);
        zn('kryuchok', box); zl('ziel-kryuchok', box, [-6.2, -3.0]);
        R.haken = haken;
    }
    // Garderobenständer vor den Kabinen
    {
        const h = M.hutstaender({ x: -8.0, z: -0.2, h: 1.8, arme: 6 });
        zn('stoyka', h.quader);
        C.hind(-8.28, -0.48, -7.72, 0.08);
    }

    // ------------------------------------------------------------------ Sitzecke vorn links: zwei Clubsessel, Tischchen, Teppich, Pflanze
    {
        const sA = M.sessel({ x: -7.6, z: 4.6, ry: Math.PI / 2 + 0.15, farbe: '#7a1f3d' }), sB = M.sessel({ x: -5.7, z: 4.7, ry: -Math.PI / 2 + 0.1, farbe: '#7a1f3d' });
        zn('kreslo', sA.quader); zn('kreslo', sB.quader);
        const t = M.tisch({ x: -6.65, z: 4.65, w: 0.55, h: 0.5, rund: true, platte: 'marmor' });
        zn('stol', t.quader);
        M.teppich({ x: -6.65, z: 4.65, w: 3.0, d: 2.0, muster: 'orient', farbe: '#7a1f3d' });
        // Zimmerpflanze: Keramiktopf und Blätter (je ein Material)
        {
            const px = -8.0, pz = 5.85, topf = k.stoff(0xefe8d8, 0.8), blatt = k.stoff(0x3d7a42, 0.8);
            k.zylinder(0.22, 0.4, topf, px, 0, pz, 20, 0.17).castShadow = false;
            const teile = [];
            for (let i = 0; i < 9; i++) {
                const a = i * 2.4, r = 0.1 + (i % 3) * 0.09, h = 0.75 + (i * 37 % 10) * 0.07;
                const g = new THREE.SphereGeometry(0.15, 10, 8); g.scale(1, 2.3, 0.5);
                const n = k.netz(g, blatt, px + Math.cos(a) * r, h, pz + Math.sin(a) * r);
                n.rotation.y = -a; n.rotation.z = Math.cos(a) * 0.35; n.rotation.x = Math.sin(a) * 0.35;
            }
            zn('tsvetok', Q(px - 0.45, 0, pz - 0.45, px + 0.45, 1.55, pz + 0.45));
        }
        C.hind(-8.0, 4.15, -7.2, 5.05); C.hind(-6.1, 4.25, -5.3, 5.15); C.hind(-6.95, 4.35, -6.35, 4.95); C.hind(-8.3, 5.55, -7.7, 6.15);
        R.teppich = { x1: -8.15, x2: -5.15, z1: 3.65, z2: 5.65 };
    }
    // ------------------------------------------------------------------ zweite Sitzecke vor den Hosen: zwei Clubsessel, Tischchen mit Zeitschriften, Teppich
    {
        const cx = -2.3, cz = -4.1;
        M.teppich({ x: cx, z: cz, w: 2.9, d: 1.9, muster: 'orient', farbe: '#7a1f3d' });
        const sA = M.sessel({ x: cx - 0.9, z: cz, ry: Math.PI / 2, farbe: '#7a1f3d' }), sB = M.sessel({ x: cx + 0.9, z: cz, ry: -Math.PI / 2, farbe: '#7a1f3d' });
        zn('kreslo', sA.quader); zn('kreslo', sB.quader);
        const t = M.tisch({ x: cx, z: cz, w: 0.55, h: 0.5, rund: true, platte: 'marmor' });
        zn('stol', t.quader);
        C.hind(cx - 1.35, cz - 0.45, cx - 0.5, cz + 0.45); C.hind(cx + 0.5, cz - 0.45, cx + 1.35, cz + 0.45); C.hind(cx - 0.32, cz - 0.32, cx + 0.32, cz + 0.32);
        R.teppich2 = { x1: cx - 1.45, x2: cx + 1.45, z1: cz - 0.95, z2: cz + 0.95 };
    }
    return R;
}
