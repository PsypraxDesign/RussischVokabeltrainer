// Herrenmode im GUM in 3D – die Hülle des Ladens: Boden, Wände, Eingangsfront mit Schaufenstern zur Galerie, Glasdach,
// Sonne, Lampen, Säulen, Schilder, Uhr. Alles gemalt (Kleiderkammer `static/raum3d_mode.js`), keine Bilddateien.
// Blick von oben: Norden = −z, Eingang in der Südwand (z = 6,5). Links vom Eingang (Westen) Kabinen und Spiegel,
// rechts (Osten) Kasse und Atelier. Maße der Halle: 17 × 13 m, Wandhöhe 4,6 m, darüber die Glastonne.

export const MASSE = { X1: -8.5, X2: 8.5, Z1: -6.5, Z2: 6.5, H: 4.6 };
export const INNEN = { x1: -8.44, x2: 8.44, z1: -6.44, z2: 6.275 };     // Innenseiten der Wände
export const TUER = [3.0, 5.0];                                          // Öffnung in der Südwand (x von … bis)

export function huelle(k, M, C) {
    const { THREE } = k, Q = k.quader, { X1, X2, Z1, Z2, H } = MASSE;
    const R = {};
    const keinSchatten = (g) => g.traverse(n => { if (n.isMesh) n.castShadow = false; });
    k.grenzen(INNEN.x1, INNEN.z1, INNEN.x2, INNEN.z2);

    // ------------------------------------------------------------------ Boden (Fischgrätparkett, spiegelt leicht)
    const boden = M.boden({ x1: X1, z1: Z1, x2: X2, z2: Z2, stil: 'herren' });
    k.spiegelBoden(boden.mesh, 0.34);

    // ------------------------------------------------------------------ Wände: Dunkelblau mit Nussholz-Täfelung
    const TAPETE = '#4268a2';
    const wN = M.wand({ x1: X1, z1: Z1, x2: X2, z2: Z1, H, stil: 'herren', farbe: TAPETE });
    const wO = M.wand({ x1: X2, z1: Z1, x2: X2, z2: Z2, H, stil: 'herren', farbe: TAPETE });
    const wW = M.wand({ x1: X1, z1: Z2, x2: X1, z2: Z1, H, stil: 'herren', farbe: TAPETE });
    k.zone('stena', wN.quader); k.zone('stena', wO.quader); k.zone('stena', wW.quader);

    // Südfront: Sandstein mit Rundbogen-Schaufenstern und der Tür; dahinter (gemalt) die Galerie der GUM-Passage
    const FENSTER = [[-8.1, -5.0], [-4.4, -1.4], [-0.8, 2.4], [5.6, 8.1]];
    const front = M.gumFront({ x1: X1, x2: X2, z: Z2, tuer: TUER, fenster: FENSTER, H });
    const zi = front.innen, za = front.aussen;
    front.pfeiler.forEach(b => k.zone('stena', b));
    front.ueberOeffnung.forEach(b => k.zone('stena', b));
    front.fenster.forEach(f => {
        k.zone('stena', Q(f.x1, 0, zi, f.x2, 0.7, za));                                  // Mauer unter dem Schaufenster
        k.zone('vitrina', Q(f.x1, 0.7, zi, f.x2, 2.0, za));                              // das Schaufenster selbst
        k.zone('vitrina', Q(f.x1, 2.0, zi, f.x2, f.quader.max.y, za), { durch: 14 });    // darüber sieht man hindurch auf die Galerie
    });
    // Galerie hinter dem Glas (gemaltes Bild) und das Glasdach der Passage
    // (breit genug, dass auch ein Blick schräg durch Tür und Fenster etwas trifft)
    k.zone('galereya', Q(-70, 0, Z2 + 8.1, 70, 10.0, Z2 + 8.4), { hinterGlas: true });
    k.zone('galereya', Q(-70, 0, Z2 + 0.3, -17, 10.0, Z2 + 8.1), { hinterGlas: true });
    k.zone('galereya', Q(17, 0, Z2 + 0.3, 70, 10.0, Z2 + 8.1), { hinterGlas: true });
    k.zone('steklo_kryshi', Q(-70, 10.0, Z2 + 0.3, 70, 10.4, Z2 + 8.4), { hinterGlas: true });
    R.front = front;

    // Offene Flügel der Eingangstür: zwei Holzflügel mit Glasfeld, in den Laden geschwenkt
    {
        const tex = k.bild('mu-tuerblatt', 128, 256, (c, w, h) => {
            c.fillStyle = '#4a2c18'; c.fillRect(0, 0, w, h);
            for (let i = 0; i < 90; i++) { c.globalAlpha = 0.2; c.fillStyle = i % 2 ? '#2e1a0c' : '#8a5e38'; c.fillRect(Math.random() * w, 0, 1, h); }
            c.globalAlpha = 1;
            const g = c.createLinearGradient(0, 0, w, h); g.addColorStop(0, '#b9d4de'); g.addColorStop(1, '#8fb0c0');
            c.fillStyle = g; c.fillRect(20, 24, w - 40, h - 96);
            c.strokeStyle = '#d3b062'; c.lineWidth = 5; c.strokeRect(20, 24, w - 40, h - 96);
            c.lineWidth = 3; c.beginPath(); c.moveTo(w / 2, 24); c.lineTo(w / 2, h - 72); c.moveTo(20, (h - 48) / 2); c.lineTo(w - 20, (h - 48) / 2); c.stroke();
            c.fillStyle = 'rgba(255,255,255,.35)'; c.beginPath(); c.moveTo(34, 40); c.lineTo(56, 40); c.lineTo(30, 150); c.lineTo(24, 150); c.fill();
            c.strokeStyle = '#d3b062'; c.lineWidth = 4; c.strokeRect(20, h - 62, w - 40, 38);
        });
        const mat = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.45 });
        const quaderTuer = [];
        [[TUER[0] + 0.07, 1], [TUER[1] - 0.07, -1]].forEach(([x]) => {
            const n = k.netz(new THREE.BoxGeometry(0.05, 3.1, 0.95), mat, x, 1.55, zi - 0.5);
            n.castShadow = true;
            quaderTuer.push(Q(x - 0.04, 0, zi - 0.98, x + 0.04, 3.1, zi - 0.02));
        });
        quaderTuer.forEach(b => k.zone('dver', b));
        R.tuerFluegel = quaderTuer;
        // Türgriffe
        const mes = k.stoff(0xc9a24a, 0.3, 0.9);
        [[TUER[0] + 0.1, -0.2], [TUER[1] - 0.1, -0.2]].forEach(([x, dz]) => k.kiste(0.03, 0.4, 0.03, mes, x, 1.0, zi - 0.9));
    }

    // ------------------------------------------------------------------ Glasdach über der Halle
    const dach = M.gumDecke({ x1: X1, x2: X2, z1: Z1, z2: Z2, H, rise: 1.7, abstand: 2.6, zugstangen: false });
    k.zone('steklo_kryshi', Q(X1, H, Z1, X2, H + 1.75, Z2));
    R.dach = dach;
    // Giebelfelder: die Halbscheiben über der Nord- und der Südwand schließen die Glastonne
    {
        const hw = (X2 - X1) / 2, rise = 1.7, sh = new THREE.Shape();
        sh.moveTo(-hw, 0);
        for (let i = 0; i <= 40; i++) { const th = Math.PI - i / 40 * Math.PI; sh.lineTo(hw * Math.cos(th), rise * Math.sin(th)); }
        const putz = k.stoff(0xefe8d8, 0.8);
        [[INNEN.z1 + 0.002, 0], [INNEN.z2 - 0.002, Math.PI]].forEach(([z, ry]) => {
            const n = k.netz(new THREE.ShapeGeometry(sh, 24), putz, 0, H - 0.2, z);
            n.rotation.y = ry; n.castShadow = false;
        });
    }

    // ------------------------------------------------------------------ Sonne (das einzige Licht; Himmel und Schatten dazu)
    const sonne = new THREE.DirectionalLight(0xfff2de, 1.15);
    sonne.position.set(1.5, 15, 2.5);
    sonne.castShadow = true;
    sonne.shadow.mapSize.set(2048, 2048);
    sonne.shadow.bias = -0.0006; sonne.shadow.normalBias = 0.03; sonne.shadow.radius = 3;
    Object.assign(sonne.shadow.camera, { left: -12, right: 12, top: 10, bottom: -10, near: 2, far: 30 });
    k.szene.add(sonne, sonne.target);

    // ------------------------------------------------------------------ Hängelampen (Messing, leuchtende Kugeln)
    [[-5, -2.4], [0, -2.4], [5, -2.4], [-5, 2.4], [0, 2.4], [5, 2.4]].forEach(([x, z]) => {
        const l = M.lampe({ x, z, typ: 'haenge', y: 3.25, decke: 5.9 });
        k.zone('lampa', Q(x - 0.24, 3.0, z - 0.24, x + 0.24, 3.52, z + 0.24));
    });

    // ------------------------------------------------------------------ Säulen am Eingang
    [[-4.6, 5.5], [6.4, 5.1]].forEach(([x, z]) => {
        const s = M.saeule({ x, z, r: 0.27, h: 4.4 });
        k.zone('kolonna', s.quader);
        C.hind(x - 0.45, z - 0.45, x + 0.45, z + 0.45);
    });

    // ------------------------------------------------------------------ Schilder
    {
        const v = M.schild('МУЖСКАЯ ОДЕЖДА', '#243a63', { x: (TUER[0] + TUER[1]) / 2, y: 3.95, z: zi - 0.03, ry: Math.PI, w: 3.4, h: 0.46, schrift: '#f3e9cf', rahmen: 'messing' });
        k.zone('vyveska', v.quader);
        const a = M.schild('АТЕЛЬЕ', '#243a63', { x: 6.4, y: 3.05, z: INNEN.z1 + 0.03, ry: 0, w: 1.8, h: 0.5, schrift: '#f3e9cf', rahmen: 'messing' });
        k.zone('vyveska', a.quader);
        R.schildAtelier = a;
        const r = M.schild('РАЗМЕРЫ\n46 · 48 · 50 · 52 · 54', '#f3e9cf', { x: -4.8, y: 2.75, z: INNEN.z1 + 0.03, ry: 0, w: 2.2, h: 0.62, schrift: '#243a63', rahmen: 'messing' });
        R.schildRazmer = r.quader;
        const pl = M.schild('НОВАЯ\nКОЛЛЕКЦИЯ\nОСЕНЬ – ЗИМА', '#7a1f3d', { x: INNEN.x1 + 0.03, y: 2.05, z: 1.6, ry: Math.PI / 2, w: 1.2, h: 1.6, schrift: '#f3e9cf', rahmen: 'messing' });
        k.zone('plakat', pl.quader);
    }

    // ------------------------------------------------------------------ Tafeln und Bilder: EIN gemeinsames Bild (Atlas, ein Zeichenaufruf) + Messingrahmen
    {
        const NAVY = '#243a63', CREME = '#f3e9cf';
        const atlas = k.bild('mu-atlas', 2048, 512, (c) => {
            const schild = (i, text) => {
                const x = (i % 4) * 512, y = Math.floor(i / 4) * 256;
                c.fillStyle = NAVY; c.fillRect(x, y, 512, 256);
                c.strokeStyle = '#d3b062'; c.lineWidth = 6; c.strokeRect(x + 14, y + 14, 484, 228);
                c.fillStyle = CREME; c.textAlign = 'center'; c.textBaseline = 'middle';
                let p = 120; do { c.font = `800 ${p}px Manrope`; p -= 4; } while (c.measureText(text).width > 440 && p > 20);
                c.fillText(text, x + 256, y + 132);
            };
            ['КОСТЮМЫ', 'БРЮКИ', 'РУБАШКИ', 'ПАЛЬТО', 'КАССА'].forEach((t, i) => schild(i, t));
            // 5: Krawattenmuster (schräge Streifen in Krawattenfarben)
            let x = 512, y = 256;
            c.fillStyle = '#efe4cc'; c.fillRect(x, y, 512, 256);
            ['#c8302a', '#243a63', '#3f7d4e', '#e8bd3c', '#7a1f3d', '#6d737c'].forEach((f, i) => {
                c.save(); c.beginPath(); c.rect(x + 14, y + 14, 484, 228); c.clip();
                c.fillStyle = f; for (let k2 = -2; k2 < 12; k2++) { if ((k2 + i) % 6) continue; c.beginPath(); c.moveTo(x + k2 * 56 + i * 9, y); c.lineTo(x + k2 * 56 + i * 9 + 22, y); c.lineTo(x + k2 * 56 + i * 9 - 130, y + 256); c.lineTo(x + k2 * 56 + i * 9 - 152, y + 256); c.fill(); }
                c.restore();
            });
            c.strokeStyle = '#7a1f3d'; c.lineWidth = 6; c.strokeRect(x + 14, y + 14, 484, 228);
            // 6: Ansicht von Moskau (Kreml, Basilius)
            x = 1024;
            const g = c.createLinearGradient(0, y, 0, y + 256); g.addColorStop(0, '#9cc3e2'); g.addColorStop(1, '#f6e6c4');
            c.fillStyle = g; c.fillRect(x, y, 512, 256);
            c.fillStyle = '#9a3a2a'; c.fillRect(x, y + 190, 512, 66);
            for (let i = 0; i < 18; i++) c.fillRect(x + i * 29, y + 180, 17, 14);
            c.fillStyle = '#b84a34'; c.fillRect(x + 300, y + 90, 40, 100); c.beginPath(); c.moveTo(x + 292, y + 94); c.lineTo(x + 320, y + 30); c.lineTo(x + 348, y + 94); c.fill();
            c.fillStyle = '#e8bd3c'; c.fillRect(x + 318, y + 14, 4, 20);
            [[110, 120, 38, '#2f8f5a'], [165, 105, 34, '#c8302a'], [60, 135, 30, '#e8bd3c'], [215, 130, 28, '#243a63']].forEach(([dx, dy, r, f]) => {
                c.fillStyle = '#e9d9b8'; c.fillRect(x + dx - r * 0.6, y + dy, r * 1.2, 190 - dy);
                c.fillStyle = f; c.beginPath(); c.ellipse(x + dx, y + dy, r * 0.75, r * 1.05, 0, 0, 7); c.fill();
            });
            c.strokeStyle = '#d3b062'; c.lineWidth = 6; c.strokeRect(x + 6, y + 6, 500, 244);
            // 7: Herrenfigur im Anzug (Plakat)
            x = 1536;
            c.fillStyle = '#7a1f3d'; c.fillRect(x, y, 512, 256);
            c.fillStyle = CREME; c.beginPath(); c.arc(x + 256, y + 60, 26, 0, 7); c.fill();
            c.fillStyle = '#26262c'; c.beginPath(); c.moveTo(x + 206, y + 98); c.lineTo(x + 306, y + 98); c.lineTo(x + 330, y + 240); c.lineTo(x + 182, y + 240); c.fill();
            c.fillStyle = CREME; c.beginPath(); c.moveTo(x + 242, y + 98); c.lineTo(x + 270, y + 98); c.lineTo(x + 256, y + 170); c.fill();
            c.fillStyle = '#c8302a'; c.beginPath(); c.moveTo(x + 250, y + 104); c.lineTo(x + 262, y + 104); c.lineTo(x + 266, y + 190); c.lineTo(x + 256, y + 204); c.lineTo(x + 246, y + 190); c.fill();
            c.fillStyle = CREME; c.font = '800 34px "PT Serif"'; c.textAlign = 'left'; c.fillText('ELEGANZ', x + 28, y + 60); c.fillText('1953', x + 380, y + 230);
            c.strokeStyle = '#d3b062'; c.lineWidth = 6; c.strokeRect(x + 10, y + 10, 492, 236);
        });
        const mat = new THREE.MeshStandardMaterial({ map: atlas, roughness: 0.6 });
        const mes = k.stoff(0xc9a24a, 0.3, 0.9);
        // i = Feld im Atlas, (x, y, z) Mitte, ry Blickrichtung (0 = nach Süden), w × h Meter, name = Drumherum-id oder { hs }
        const tafel = (i, x, y, z, ry, w, h, name) => {
            const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; k.fest.add(g);
            const geo = new THREE.PlaneGeometry(w, h), uv = geo.attributes.uv;
            for (let j = 0; j < uv.count; j++) uv.setXY(j, ((i % 4) + uv.getX(j)) / 4, 1 - (Math.floor(i / 4) + 1) / 2 + uv.getY(j) * 0.5);
            const pl = k.netz(geo, mat, 0, 0, 0.012, g); pl.castShadow = false;
            [[w + 0.06, 0.04, 0, h / 2 + 0.01], [w + 0.06, 0.04, 0, -h / 2 - 0.01], [0.04, h, w / 2 + 0.01, 0], [0.04, h, -w / 2 - 0.01, 0]].forEach(([bw, bh, dx, dy]) => k.kiste(bw, bh, 0.03, mes, dx, dy - bh / 2, 0.015, g));
            const q = Math.abs(Math.sin(ry)) > 0.5;
            const box = q ? Q(x - 0.05, y - h / 2, z - w / 2, x + 0.05, y + h / 2, z + w / 2) : Q(x - w / 2, y - h / 2, z - 0.05, x + w / 2, y + h / 2, z + 0.05);
            if (typeof name === 'string') k.zone(name, box); else k.hotspot(name.hs, box, name.von);
        };
        const N = INNEN.z1 + 0.03, E = INNEN.x2 - 0.03, Wx = INNEN.x1 + 0.03;
        tafel(0, -5.05, 3.45, N, 0, 1.7, 0.85, 'vyveska');
        tafel(1, -2.4, 3.0, N, 0, 1.2, 0.6, 'vyveska');
        tafel(2, 1.6, 2.85, N, 0, 1.5, 0.75, 'vyveska');
        tafel(6, 1.6, 3.85, N, 0, 2.2, 1.1, 'plakat');
        tafel(3, E, 3.0, 0.4, -Math.PI / 2, 1.2, 0.6, 'vyveska');
        tafel(4, E, 2.55, 3.6, -Math.PI / 2, 1.4, 0.7, { hs: 'hs-kassa', von: [5.9, 3.6] });
        tafel(5, E, 2.0, 1.9, -Math.PI / 2, 1.1, 0.55, 'plakat');
        tafel(6, E, 2.0, 5.3, -Math.PI / 2, 1.3, 0.65, 'plakat');
        tafel(7, Wx, 2.1, -0.5, Math.PI / 2, 0.8, 1.2, 'plakat');
        tafel(5, Wx, 2.0, 3.1, Math.PI / 2, 1.1, 0.55, 'plakat');
    }
    // ------------------------------------------------------------------ Uhr über der Kasse (Zeiger auf zehn nach zehn)
    {
        const gesicht = k.bild('mu-uhr', 256, 256, (c, w, h) => {
            c.fillStyle = '#f6f0e0'; c.beginPath(); c.arc(128, 128, 124, 0, 7); c.fill();
            c.strokeStyle = '#2a2018'; c.lineWidth = 4;
            for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; c.beginPath(); c.moveTo(128 + Math.sin(a) * 100, 128 - Math.cos(a) * 100); c.lineTo(128 + Math.sin(a) * 116, 128 - Math.cos(a) * 116); c.stroke(); }
            c.lineWidth = 9; c.lineCap = 'round';
            c.beginPath(); c.moveTo(128, 128); c.lineTo(128 + Math.sin(-1.05) * 62, 128 - Math.cos(-1.05) * 62); c.stroke();
            c.lineWidth = 6; c.beginPath(); c.moveTo(128, 128); c.lineTo(128 + Math.sin(1.05) * 92, 128 - Math.cos(1.05) * 92); c.stroke();
            c.fillStyle = '#2a2018'; c.beginPath(); c.arc(128, 128, 8, 0, 7); c.fill();
        });
        const rahmen = k.stoff(0xc9a24a, 0.3, 0.9);
        const x = INNEN.x2 - 0.06, y = 3.75, z = 3.6;
        const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = -Math.PI / 2; g.scale.setScalar(1.35); k.fest.add(g);
        const ring = k.netz(new THREE.CylinderGeometry(0.34, 0.34, 0.07, 36), rahmen, 0, 0, 0, g); ring.rotation.x = Math.PI / 2;
        const f = k.netz(new THREE.CircleGeometry(0.3, 36), new THREE.MeshStandardMaterial({ map: gesicht, roughness: 0.5 }), 0, 0, 0.038, g);
        f.castShadow = false;
        k.zone('chasy', Q(x - 0.1, y - 0.5, z - 0.5, x + 0.06, y + 0.5, z + 0.5));
    }
    return R;
}
