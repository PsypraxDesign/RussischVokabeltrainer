// Flughafen in 3D – der Abflugbereich (Wartehalle an den Gates 5 und 6), westlich der Passkontrolle.
// Durch die Öffnung in der Westwand der Ankunftshalle kommt man hinein. Im Norden die Glasfront mit der
// Fluggastbrücke (телетра́п) zum zweiten Flugzeug, davor die Schalter der Gates; im Westen die Abflugtafel
// «ВЫЛЕТ», dazwischen Sitzreihen mit Wartenden und ihrem Gepäck, an der Südwand ein Kiosk.
// Lautsprecher hängen an den Wänden: Wer hier steht (beim Entdecken), hört ab und zu eine Durchsage – Gong,
// Stimme, Text zum Antippen (Gorod.durchsage aus static/bausteine/durchsage.js) –, und die Tafel springt um.
// Die Stufe „Durchsagen“ nutzt dieselbe Tafel: raum.aktion('tafel', { zustand, neu }).

export const XA = -34;                                  // Westwand des Abflugbereichs
const XW = -14.2;                                       // Westseite der Trennwand (Ostseite: x = −14)
const OEFF = { z1: -0.9, z2: 1.9, h: 2.7 };             // Öffnung in der Trennwand
const FA = { x1: -33, x2: -15, y1: 0.5, y2: 4.4 };      // Glasfront
const TUER = { x1: -28, x2: -26, h: 2.4 };              // Glastür zur Fluggastbrücke (Gate 5)

export function abflug(k, h) {
    const { THREE, kiste, zylinder, netz, stoff, quader, G } = k;
    const { wand, tafel, wandschild, ohneSchatten, scheibe, alu, stein, lichtfeld, BLAU, H, Y0, Z1, Z2, X1, mensch, D, S } = h;
    const ds = k.inhalt.durchsagen;

    // ------------------------------------------------------------------ Wände
    // Trennwand zur Ankunftshalle: zwei Seiten, dazwischen 20 cm; die Öffnung mit Aluminiumrahmen
    wand(X1, Z2, X1, OEFF.z2); wand(X1, OEFF.z2, X1, OEFF.z1, OEFF.h, H); wand(X1, OEFF.z1, X1, Z1);        // Ostseite
    wand(XW, Z1, XW, OEFF.z1); wand(XW, OEFF.z1, XW, OEFF.z2, OEFF.h, H); wand(XW, OEFF.z2, XW, Z2);        // Westseite
    [OEFF.z1, OEFF.z2].forEach(z => ohneSchatten(kiste(0.26, OEFF.h, 0.08, alu, (X1 + XW) / 2, 0, z)));
    ohneSchatten(kiste(0.26, 0.08, OEFF.z2 - OEFF.z1 + 0.08, alu, (X1 + XW) / 2, OEFF.h - 0.08, (OEFF.z1 + OEFF.z2) / 2));
    ohneSchatten(kiste(0.2, 0.012, OEFF.z2 - OEFF.z1, stein, (X1 + XW) / 2, 0, (OEFF.z1 + OEFF.z2) / 2));
    k.hindernis(XW - 0.02, Z1, X1 + 0.02, OEFF.z1);
    k.hindernis(XW - 0.02, OEFF.z2, X1 + 0.02, Z2);
    [quader(XW, 0, Z1, X1, H, OEFF.z1), quader(XW, 0, OEFF.z2, X1, H, Z2), quader(XW, OEFF.h, OEFF.z1, X1, H, OEFF.z2)].forEach(b => k.zone('stena', b));
    // der Rahmen der Öffnung: «прохо́д»
    [OEFF.z1, OEFF.z2].forEach(z => k.zone('prokhod', quader(XW - 0.04, 0, z - 0.06, X1 + 0.04, OEFF.h, z + 0.06)));
    k.zone('prokhod', quader(XW - 0.04, OEFF.h - 0.1, OEFF.z1, X1 + 0.04, OEFF.h + 0.02, OEFF.z2));
    // Schilder über der Öffnung: von der Ankunft aus «ВЫЛЕТ», vom Abflug aus «ПРИЛЁТ»
    wandschild(tafel('ВЫЛЕТ  ·  ВЫХОДЫ 1–6', BLAU, 3.4, 0.56, 80), 3.4, 0.56, X1 + 0.012, 3.25, 0.5, Math.PI / 2);
    k.zone('vylet', quader(X1, 2.97, 0.5 - 1.7, X1 + 0.05, 3.53, 0.5 + 1.7));
    wandschild(tafel('ПРИЛЁТ', BLAU, 2.4, 0.5, 80), 2.4, 0.5, XW - 0.012, 3.25, 0.5, -Math.PI / 2);
    k.zone('prilyot', quader(XW - 0.05, 3.0, 0.5 - 1.2, XW, 3.5, 0.5 + 1.2));

    // Nordwand: Glasfront mit der Tür zur Fluggastbrücke
    wand(XA, Z1, FA.x1, Z1);
    [[FA.x1, TUER.x1], [TUER.x2, FA.x2]].forEach(([a, b]) => {
        wand(a, Z1, b, Z1, 0, FA.y1); wand(a, Z1, b, Z1, FA.y2, H);
        for (let x = a; x <= b + 0.01; x += (b - a) / Math.round((b - a) / 2.2)) ohneSchatten(kiste(0.1, FA.y2 - FA.y1, 0.18, alu, x, FA.y1, Z1 + 0.02));
        [FA.y1, 2.5, FA.y2 - 0.08].forEach(y => ohneSchatten(kiste(b - a, 0.08, 0.18, alu, (a + b) / 2, y, Z1 + 0.02)));
        ohneSchatten(kiste(b - a, 0.05, 0.34, stein, (a + b) / 2, FA.y1 - 0.05, Z1 + 0.15));
        k.zone('stena', quader(a, 0, Z1 - 0.3, b, FA.y1 - 0.06, Z1));
        k.zone('stena', quader(a, FA.y2, Z1 - 0.3, b, H, Z1));
        k.zone('okno', quader(a, FA.y1 - 0.06, Z1 - 0.3, b, FA.y2, Z1 + 0.3), { durch: 80 });
    });
    wand(TUER.x1, Z1, TUER.x2, Z1, TUER.h, H);
    wand(FA.x2, Z1, XW, Z1);
    // Westwand, Südwand
    wand(XA, Z2, XA, Z1);
    wand(XW, Z2, XA, Z2);
    [quader(XA, 0, Z1 - 0.3, FA.x1, H, Z1), quader(TUER.x1, TUER.h, Z1 - 0.3, TUER.x2, H, Z1), quader(FA.x2, 0, Z1 - 0.3, XW, H, Z1),
        quader(XA - 0.3, 0, Z1, XA, H, Z2), quader(XA, 0, Z2, XW, H, Z2 + 0.3)].forEach(b => k.zone('stena', b));

    // Glastür (zwei Flügel) und darüber die Nummer des Gates
    {
        const tx = (TUER.x1 + TUER.x2) / 2;
        [TUER.x1, TUER.x2].forEach(x => kiste(0.1, TUER.h, 0.2, alu, x + (x === TUER.x1 ? 0.05 : -0.05), 0, Z1 + 0.02));
        kiste(TUER.x2 - TUER.x1, 0.1, 0.2, alu, tx, TUER.h - 0.1, Z1 + 0.02);
        [[TUER.x1 + 0.1, tx - 0.01], [tx + 0.01, TUER.x2 - 0.1]].forEach(([a, b]) => {
            scheibe(b - a, TUER.h - 0.12, 0.012, (a + b) / 2, 0, Z1 + 0.03);
            [a + 0.025, b - 0.025].forEach(x => ohneSchatten(kiste(0.05, TUER.h - 0.12, 0.04, alu, x, 0, Z1 + 0.03)));
            ohneSchatten(kiste(0.03, 0.5, 0.05, S.chrom, x0(a, b), 0.85, Z1 + 0.08));
        });
        k.zone('dver', quader(TUER.x1, 0, Z1 - 0.1, TUER.x2, TUER.h, Z1 + 0.12));
        wandschild(tafel('ВЫХОД 5', BLAU, 1.9, 0.62, 110), 1.9, 0.62, tx, 3.3, Z1 + 0.012, 0);
        k.hotspot('hs-gate', quader(tx - 0.95, 2.99, Z1, tx + 0.95, 3.61, Z1 + 0.05), [tx, -4.6]);
    }
    function x0(a, b) { return a < (TUER.x1 + TUER.x2) / 2 ? b - 0.12 : a + 0.12; }

    // Boden der Öffnung und Decke: kommen aus dem Bauplan (eine Fläche über beide Hallen)

    // ------------------------------------------------------------------ Draußen: das zweite Flugzeug an der Fluggastbrücke
    const PX = -36.6, PZ = -24;                          // Rumpfmitte; die vordere Tür liegt bei x = PX + 9,6 = −27 (Tür des Gates)
    D.flugzeug(PX, PZ, Y0).forEach(b => k.hotspot('hs-samolyot', b));
    {
        const grau = stoff(0xa7adb3, 0.55, 0.3), innen = stoff(0xe9e7e1, 0.8), teppich = stoff(0x3b4a5c, 0.95);
        const zS = Z1 - 0.12, zN = PZ + 1.95, hoch = 2.32;                 // Südende an der Halle, Nordende an der Flugzeugtür
        const lang = Math.hypot(zS - zN, hoch), a = Math.atan2(hoch, zS - zN);
        const g = new THREE.Group();
        g.position.set(-27, hoch / 2, (zS + zN) / 2); g.rotation.x = a; k.fest.add(g);
        kiste(2.4, 0.12, lang, grau, 0, -0.12, 0, g);
        kiste(2.2, 0.012, lang, teppich, 0, 0, 0, g);
        [-1, 1].forEach(s => {
            kiste(0.1, 2.5, lang, grau, s * 1.15, 0, 0, g);
            kiste(0.012, 2.4, lang, innen, s * 1.094, 0, 0, g);
            kiste(0.02, 0.26, lang, D.stoffe.blau, s * 1.21, 1.6, 0, g);
            for (let z = -lang / 2 + 1; z < lang / 2; z += 2.2) kiste(0.03, 0.06, 0.06, grau, s * 1.21, 0.3, z, g);
        });
        kiste(2.4, 0.12, lang, grau, 0, 2.5, 0, g);
        for (let z = -lang / 2 + 1.2; z < lang / 2 - 0.5; z += 2.4) netz(new THREE.BoxGeometry(1.2, 0.012, 0.3), lichtfeld, 0, 2.49, z, g).castShadow = false;
        g.traverse(n => { n.castShadow = false; });
        // Stütze mit Fahrwerk kurz vor dem Flugzeug
        const zS2 = zN + 2.2, yS = hoch * (1 - (zS2 - zN) / (zS - zN));
        zylinder(0.16, yS - Y0 - 0.1, grau, -27, Y0, zS2, 12);
        kiste(1.8, 0.5, 0.9, S.dunkel, -27, Y0, zS2);
        [-0.6, 0.6].forEach(x => { const r = netz(new THREE.CylinderGeometry(0.28, 0.28, 0.24, 14), S.gummi, -27 + x, Y0 + 0.28, zS2); r.rotation.z = Math.PI / 2; r.castShadow = false; });
        // Klickflächen in Stufen entlang der Steigung; man sieht sie durch die Scheiben
        const N = 4;
        for (let i = 0; i < N; i++) {
            const za = zS - (zS - zN) * i / N, zb = zS - (zS - zN) * (i + 1) / N;
            const ya = hoch * i / N;
            k.zone('teletrap', quader(-28.25, ya - 0.2, zb, -25.75, ya + hoch / N + 2.7, za), { hinterGlas: true });
        }
        k.zone('teletrap', quader(-28.4, Y0, zS2 - 0.5, -25.6, yS, zS2 + 0.5), { hinterGlas: true });
    }

    // ------------------------------------------------------------------ Schalter der Gates (5 mit Mitarbeiter, 6 leer)
    function gateSchalter(x, nr, zeile, besetzt) {
        const zv = -6.35, zh = -6.95;
        const front = stoff(0x24506e, 0.55), platte = stoff(0xe9eef2, 0.4);
        kiste(1.6, 1.05, zv - zh, front, x, 0, (zv + zh) / 2);
        kiste(1.68, 0.05, 0.7, platte, x, 1.05, (zv + zh) / 2);
        kiste(0.36, 0.26, 0.03, S.schwarz, x - 0.4, 1.12, zh + 0.12).rotation.y = Math.PI;
        k.hindernis(x - 0.84, zh - 0.05, x + 0.84, zv + 0.03);
        // Anzeige auf der Säule: Nummer, Flug, Ziel
        const bildA = k.bild(`aer-gate-${nr}`, 512, 320, (c) => {
            c.fillStyle = '#14181b'; c.fillRect(0, 0, 512, 320);
            c.fillStyle = BLAU; c.fillRect(0, 0, 150, 320);
            c.fillStyle = '#fff'; c.textAlign = 'center'; c.textBaseline = 'middle';
            c.font = '800 34px Manrope'; c.fillText('ВЫХОД', 75, 70);
            c.font = '800 150px Manrope'; c.fillText(String(nr), 75, 196);
            c.textAlign = 'left'; c.fillStyle = '#ffd166';
            c.font = '800 44px Manrope'; c.fillText(zeile[0], 180, 72);
            c.font = '800 58px Manrope'; c.fillText(zeile[1], 180, 160);
            c.font = '700 40px Manrope'; c.fillStyle = '#9fcde3'; c.fillText(zeile[2], 180, 250);
        });
        const sx = x + 1.25;
        zylinder(0.06, 2.1, alu, sx, 0, zv - 0.2, 10);
        zylinder(0.22, 0.04, S.dunkel, sx, 0, zv - 0.2, 16);
        const schirm = new THREE.MeshBasicMaterial({ map: bildA, color: new THREE.Color(1.2, 1.2, 1.2) }), seite = stoff(0x1b1f22, 0.5);
        netz(new THREE.BoxGeometry(1.0, 0.62, 0.08), [seite, seite, seite, seite, schirm, seite], sx, 2.35, zv - 0.2).castShadow = false;
        k.hotspot('hs-gate', quader(sx - 0.5, 2.04, zv - 0.26, sx + 0.5, 2.66, zv - 0.14));
        k.hotspot('hs-gate', quader(x - 0.84, 0, zh, x + 0.84, 1.1, zv));
        k.hotspot('hs-gate', quader(sx - 0.24, 0, zv - 0.44, sx + 0.24, 2.04, zv + 0.04));      // Säule mit Fuß
        k.hindernis(sx - 0.24, zv - 0.44, sx + 0.24, zv + 0.04);
        if (besetzt) {
            const m = mensch({ x, z: -7.35, ry: 0, oben: 0x2b6f9e, hose: 0x22303c, krawatte: 0x1d3557, schild: true, haar: 0x3a2a1e, brauen: '#3a2a1e', arme: 'vor' });
            k.zone('sotrudnik', quader(x - 0.3, 1.08, -7.62, x + 0.3, 1.98, -7.08));
            k.hindernis(x - 0.35, Z1, x + 0.35, -7.0);
            return m;
        }
        return null;
    }
    const agent = gateSchalter(-30.2, 5, ['GD 307', 'ВЕНА', '13:20'], true);
    gateSchalter(-19.4, 6, ['GD 528', 'ЦЮРИХ', '14:10'], false);

    // ------------------------------------------------------------------ Sitzreihen mit Wartenden und Gepäck
    const sitze = [[-32.4, -3.6, 8], [-25.4, -3.6, 8], [-32.4, 3.4, 8], [-25.4, 3.4, 8], [-32.4, 5.6, 8], [-25.4, 5.6, 6]];
    sitze.forEach(([x1, z, n]) => {
        k.zone('kresla', D.bank(x1, z, n));
        k.hindernis(x1 - 0.05, z - 0.36, x1 + n * 0.58 + 0.05, z + 0.4);
    });
    const platz = (reihe, i) => ({ x: sitze[reihe][0] + (i + 0.5) * 0.58, z: sitze[reihe][1] + 0.08 });
    const sitzend = (reihe, i, o) => {
        const p = platz(reihe, i);
        const m = mensch({ x: p.x, z: p.z, ry: Math.PI, sitzt: true, beine: true, podest: -0.02, arme: 'vor', ...o });
        return { m, box: quader(p.x - 0.28, 0.3, p.z - 0.62, p.x + 0.28, 1.42, p.z + 0.28) };
    };
    const w1 = sitzend(0, 2, { frau: true, oben: 0x2f8f83, hose: 0x2a2f38, haar: 0x2a1d16, brauen: '#2a1d16' });
    k.hotspot('hs-passazhirka', w1.box);
    const w2 = sitzend(1, 5, { frau: true, oben: 0xd9a441, hose: 0x3d3f47, haar: 0xb07a46, brauen: '#8a5a32', halstuch: 0x2b6f9e });
    k.hotspot('hs-passazhirka', w2.box);
    const m1 = sitzend(2, 4, { oben: 0x5a6b4a, hose: 0x2a2a30, haar: 0x1e1a18, brauen: '#1e1a18', hautFarbe: '#c99a78', haut: 0xc99a78 });
    k.zone('passazhir', m1.box);
    const m2 = sitzend(3, 1, { oben: 0x8a3b3b, hose: 0x23262c, haar: 0x9a9a9a, brauen: '#7a7a7a' });
    k.zone('passazhir', m2.box);
    // Gepäck neben den Sitzen und am Schalter (zählt beim Hören auch als бага́ж)
    {
        const p1 = platz(0, 3);
        const kf = D.koffer(0x3a6fa8, true); kf.g.position.set(p1.x, 0, p1.z - 0.72); kf.g.rotation.y = 0.2;
        k.hotspot('hs-chemodan', quader(p1.x - 0.3, 0, p1.z - 0.95, p1.x + 0.3, 0.9, p1.z - 0.49), undefined, ['hs-bagazh']);
        k.hindernis(p1.x - 0.3, p1.z - 0.95, p1.x + 0.3, p1.z - 0.49);
        const p2 = platz(1, 6);
        const ta = D.tasche(0x2c3e50, true); ta.g.position.set(p2.x, 0, p2.z - 0.75); ta.g.rotation.y = 0.15;
        k.hotspot('hs-sumka', quader(p2.x - 0.36, 0, p2.z - 0.98, p2.x + 0.36, 0.48, p2.z - 0.52), undefined, ['hs-bagazh']);
        k.hindernis(p2.x - 0.36, p2.z - 0.98, p2.x + 0.36, p2.z - 0.52);
        const p3 = platz(2, 3);
        const rs = D.rucksack(0xc8553d, true); rs.g.position.set(p3.x, 0.44, p3.z - 0.04); rs.g.rotation.y = Math.PI;
        k.hotspot('hs-ryukzak', quader(p3.x - 0.24, 0.42, p3.z - 0.25, p3.x + 0.24, 1.02, p3.z + 0.18), undefined, ['hs-bagazh']);
        const p4 = platz(3, 2);
        const kf2 = D.koffer(0xb03a48, false); kf2.g.position.set(p4.x + 0.02, 0, p4.z - 0.7); kf2.g.rotation.y = -0.3;
        k.hotspot('hs-chemodan', quader(p4.x - 0.24, 0, p4.z - 0.88, p4.x + 0.28, 0.7, p4.z - 0.5), undefined, ['hs-bagazh']);
        k.hindernis(p4.x - 0.24, p4.z - 0.88, p4.x + 0.28, p4.z - 0.5);
    }
    // in der Schlange am Gate 5: ein Reisender mit Rucksack auf dem Rücken
    const reisender = mensch({ x: -30.2, z: -5.2, ry: Math.PI, oben: 0x34495e, hose: 0x5a4a3a, haar: 0x6a4a2a, brauen: '#6a4a2a', arme: 'unten' });
    {
        const rs = D.rucksack(0x3f8f5f, false); rs.g.position.set(-30.2, 0.92, -5.0);        // Träger zum Rücken (−z)
        k.zone('passazhir', quader(-30.5, 0, -5.45, -29.9, 1.84, -5.12));
        k.hotspot('hs-ryukzak', quader(-30.42, 0.9, -5.13, -29.98, 1.4, -4.8), undefined, ['hs-bagazh']);
        k.hindernis(-30.5, -5.5, -29.9, -4.75);
    }

    // ------------------------------------------------------------------ Abflugtafel an der Westwand (wird neu gezeichnet)
    const TB = { w: 5.6, h: 2.3, y: 3.0 };
    const tafelBild = k.bild('aer-vylet', 1024, 420, () => {});
    let zustand = G.durchsage ? G.durchsage.tafelStart(ds) : ds.fluege.map(f => ({ ...f })), markiert = null;
    const FARBE = { 'ПО РАСПИСАНИЮ': '#9fcde3', 'ЗАДЕРЖАН': '#ff8a5c', 'ОТМЕНЁН': '#ff6b5c', 'ПОСАДКА': '#6fcf97', 'ПОСАДКА ЗАКАНЧИВАЕТСЯ': '#6fcf97', 'ВЫХОД ИЗМЕНЁН': '#ffd166' };
    function zeichneTafel() {
        const c = tafelBild.image.getContext('2d');
        c.fillStyle = '#14181b'; c.fillRect(0, 0, 1024, 420);
        c.fillStyle = '#1f2529'; c.fillRect(0, 0, 1024, 60);
        c.textBaseline = 'middle'; c.textAlign = 'left';
        c.fillStyle = '#ffffff'; c.font = '800 40px Manrope'; c.fillText('ВЫЛЕТ', 26, 32);
        c.fillStyle = '#ffd166'; c.textAlign = 'right'; c.fillText('12:40', 998, 32);
        c.textAlign = 'left'; c.font = '700 19px Manrope'; c.fillStyle = '#8fa3b0';
        [['ВРЕМЯ', 26], ['РЕЙС', 126], ['КУДА', 262], ['ВЫХОД', 516], ['СТАТУС', 616]].forEach(([t, x]) => c.fillText(t, x, 80));
        zustand.forEach((f, i) => {
            const y = 116 + i * 38;
            if (f.id === markiert) { c.fillStyle = 'rgba(255,209,102,.18)'; c.fillRect(0, y - 19, 1024, 38); c.fillStyle = '#ffd166'; c.fillRect(0, y - 19, 7, 38); }
            else if (i % 2) { c.fillStyle = '#1a1f23'; c.fillRect(0, y - 19, 1024, 38); }
            c.font = '700 27px Manrope'; c.fillStyle = '#ffd166';
            c.fillText(f.zeit, 26, y); c.fillText(f.nr, 126, y); c.fillText(f.ziel, 262, y); c.fillText(String(f.gate), 548, y);
            c.fillStyle = FARBE[f.status] || '#9fcde3';
            let st = f.status + (f.neu ? '  ' + f.neu : '');
            let p = 27;
            do { c.font = `700 ${p}px Manrope`; p--; } while (c.measureText(st).width > 392 && p > 15);
            c.fillText(st, 616, y);
        });
        tafelBild.needsUpdate = true;
    }
    zeichneTafel();
    {
        const rahmen = stoff(0x1b1f22, 0.5);
        kiste(0.12, TB.h + 0.16, TB.w + 0.16, rahmen, XA + 0.06, TB.y - TB.h / 2 - 0.08, 0);
        const schirm = netz(new THREE.PlaneGeometry(TB.w, TB.h), new THREE.MeshBasicMaterial({ map: tafelBild, color: new THREE.Color(1.25, 1.25, 1.25) }), XA + 0.125, TB.y, 0);
        schirm.rotation.y = Math.PI / 2; schirm.castShadow = false; schirm.userData.einzeln = true;
        k.hotspot('hs-tablo', quader(XA, TB.y - TB.h / 2 - 0.08, -TB.w / 2 - 0.08, XA + 0.14, TB.y + TB.h / 2 + 0.08, TB.w / 2 + 0.08));
    }

    // ------------------------------------------------------------------ Lautsprecher an den Wänden
    const lautBild = k.bild('aer-lautsprecher', 64, 64, (c) => {
        c.fillStyle = '#3a3f45'; c.fillRect(0, 0, 64, 64);
        c.fillStyle = '#22262a';
        for (let y = 6; y < 60; y += 6) for (let x = 6; x < 60; x += 6) { c.beginPath(); c.arc(x, y, 1.6, 0, 7); c.fill(); }
    });
    const lautMat = new THREE.MeshStandardMaterial({ map: lautBild, roughness: 0.6 }), gehaeuse = stoff(0xe4e1da, 0.5);
    // (x, z an der Wand, Blickrichtung ry: 0 = nach Süden, π/2 = nach Osten …)
    const LAUT = [[XA + 0.16, -4.0, Math.PI / 2], [XA + 0.16, 4.0, Math.PI / 2], [-24, Z2 - 0.16, Math.PI], [XW - 0.16, -4.0, -Math.PI / 2], [X1 + 0.16, 4.6, Math.PI / 2]];
    LAUT.forEach(([x, z, ry], i) => {
        const g = new THREE.Group(); g.position.set(x, 4.05, z); g.rotation.set(0, ry, 0, 'YXZ'); k.fest.add(g);
        const b = netz(new THREE.BoxGeometry(0.36, 0.48, 0.24), [gehaeuse, gehaeuse, gehaeuse, gehaeuse, lautMat, gehaeuse], 0, 0, 0, g);
        b.rotation.x = 0.3; b.castShadow = false;
        ohneSchatten(kiste(0.06, 0.06, 0.14, alu, 0, 0.1, -0.16, g));
        const p = new THREE.Vector3(x, 4.05, z);
        k.hotspot('hs-gromkogovoritel', quader(p.x - 0.26, p.y - 0.28, p.z - 0.26, p.x + 0.26, p.y + 0.28, p.z + 0.26), i ? undefined : [-30, 0.5]);
    });

    // ------------------------------------------------------------------ Kiosk, Pflanzen, Uhr, Plakat, Abfalleimer
    {
        const x1 = -20.2, x2 = -16.6, zv = 6.7;
        const front = k.bild('aer-kiosk', 512, 160, (c) => {
            c.fillStyle = '#7a4a2b'; c.fillRect(0, 0, 512, 160);
            c.fillStyle = '#8f5a36'; for (let x = 0; x < 512; x += 32) c.fillRect(x, 0, 16, 160);
            c.fillStyle = '#5a3420'; c.fillRect(0, 0, 512, 14);
        });
        const mF = new THREE.MeshStandardMaterial({ map: front, roughness: 0.7 }), holz = stoff(0x7a4a2b, 0.7);
        netz(new THREE.BoxGeometry(x2 - x1, 1.05, 0.6), [holz, holz, holz, holz, holz, mF], (x1 + x2) / 2, 0.525, zv + 0.3);
        kiste(x2 - x1 + 0.08, 0.04, 0.7, stoff(0xd9d3c6, 0.4), (x1 + x2) / 2, 1.05, zv + 0.3);
        // Regal an der Wand: Zeitungen und Flaschen
        kiste(x2 - x1, 1.9, 0.35, holz, (x1 + x2) / 2, 0, Z2 - 0.18);
        const farben = [0xc8553d, 0x2b6f9e, 0xf2c14e, 0x2f8f83, 0xe9e7e1, 0x8a3b3b];
        for (let i = 0; i < 12; i++) ohneSchatten(kiste(0.22, 0.3, 0.03, stoff(farben[i % 6], 0.7), x1 + 0.25 + i * 0.28, 1.02 + (i % 2) * 0.42, Z2 - 0.37));
        for (let i = 0; i < 9; i++) ohneSchatten(zylinder(0.035, 0.24, stoff(farben[(i + 2) % 6], 0.3), x1 + 0.4 + i * 0.36, 1.9, Z2 - 0.18, 8));
        // Kaffeemaschine und Becher
        kiste(0.42, 0.5, 0.36, S.stahl, x1 + 0.5, 1.09, zv + 0.32);
        for (let i = 0; i < 3; i++) ohneSchatten(zylinder(0.045, 0.11, stoff(0xf4f1e6, 0.6), x2 - 0.5 - i * 0.14, 1.09, zv + 0.25, 10));
        const schild = tafel('КОФЕ  ·  ГАЗЕТЫ', '#7a4a2b', 3.2, 0.5, 80, '#fbe9c8');
        wandschild(schild, 3.2, 0.5, (x1 + x2) / 2, 2.6, Z2 - 0.012, Math.PI);
        // Theke und Wandregal getrennt melden: dazwischen steht die Verkäuferin – ein Kasten über alles verdeckte sie
        k.zone('kiosk', quader(x1, 0, zv, x2, 1.6, zv + 0.62));
        k.zone('kiosk', quader(x1, 0, Z2 - 0.4, x2, 2.2, Z2));
        k.zone('kiosk', quader(x1 + 0.2, 2.35, Z2 - 0.05, x2 - 0.2, 2.85, Z2));
        k.hindernis(x1 - 0.04, zv - 0.02, x2 + 0.04, Z2);
    }
    const verkaeuferin = mensch({ x: -18.0, z: 7.45, ry: Math.PI, frau: true, oben: 0xf4f1e6, schuerze: 0x7a4a2b, hose: 0x2a2f38, haar: 0x3a2418, brauen: '#3a2418', arme: 'vor' });
    k.zone('prodavshchitsa', quader(-18.3, 1.08, 7.31, -17.7, 1.98, 7.62));      // hinter der Theke

    const topf = stoff(0xd9d3c6, 0.6), blatt = stoff(0x3f7f4a, 0.85), blatt2 = stoff(0x5a9a5a, 0.85);
    [[-33.4, -7.3], [-15.0, -7.3], [-33.4, 7.3], [-15.0, 7.3]].forEach(([x, z]) => {
        zylinder(0.28, 0.55, topf, x, 0, z, 16);
        for (let i = 0; i < 7; i++) {
            const a = i * 0.9, r = 0.12 + (i % 3) * 0.06;
            const b = netz(new THREE.SphereGeometry(0.24, 8, 6), i % 2 ? blatt : blatt2, x + Math.cos(a) * r, 0.85 + (i % 4) * 0.22, z + Math.sin(a) * r);
            b.scale.set(1, 1.6, 1);
        }
        k.zone('rastenie', quader(x - 0.42, 0, z - 0.42, x + 0.42, 1.7, z + 0.42));
        k.hindernis(x - 0.34, z - 0.34, x + 0.34, z + 0.34);
    });
    {
        const uhr = k.bild('aer-uhr', 256, 256, () => {});          // dieselbe Uhr wie in der Ankunftshalle (12:40)
        const u = netz(new THREE.CircleGeometry(0.46, 40), new THREE.MeshStandardMaterial({ map: uhr, roughness: 0.5 }), -28.5, 3.4, Z2 - 0.014); u.rotation.y = Math.PI; u.castShadow = false;
        k.zone('chasy', quader(-28.98, 2.92, Z2 - 0.06, -28.02, 3.88, Z2));
        const plakat = k.bild('aer-plakat-bagazh', 512, 640, (c) => {
            c.fillStyle = '#f2c14e'; c.fillRect(0, 0, 512, 640);
            c.fillStyle = '#2a211c'; c.fillRect(18, 18, 476, 604);
            c.fillStyle = '#f2c14e'; c.fillRect(30, 30, 452, 580);
            // Koffer mit Ausrufezeichen
            c.fillStyle = '#2a211c'; c.fillRect(176, 150, 160, 190); c.fillRect(220, 118, 72, 16); c.fillRect(220, 118, 14, 40); c.fillRect(278, 118, 14, 40);
            c.fillStyle = '#f2c14e'; c.font = '800 150px Manrope'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('!', 256, 250);
            c.fillStyle = '#2a211c'; c.font = '800 46px Manrope';
            ['НЕ ОСТАВЛЯЙТЕ', 'БАГАЖ', 'БЕЗ ПРИСМОТРА'].forEach((t, i) => c.fillText(t, 256, 420 + i * 58));
        });
        wandschild(plakat, 1.4, 1.75, -22.0, 2.3, Z2 - 0.012, Math.PI);
        k.zone('plakat', quader(-22.7, 1.42, Z2 - 0.05, -21.3, 3.18, Z2));
        zylinder(0.19, 0.72, S.stahl, -23.4, 0, 7.45, 16); zylinder(0.2, 0.05, S.dunkel, -23.4, 0.72, 7.45, 16);
        k.zone('urna', quader(-23.61, 0, 7.24, -23.19, 0.78, 7.66));
        k.hindernis(-23.65, 7.2, -23.15, 7.7);
    }

    // ------------------------------------------------------------------ Wege
    [[-15.6, 0.5], [-17.5, 0.5], [-20, 0.5], [-24, 0.5], [-27, 0.5], [-30, 0.5], [-33, 0.5], [-26.6, -2.2], [-26.6, -5.3], [-22, -5.4], [-17.2, -5.3],
        [-33.3, -5.4], [-33.3, 2.4], [-33.3, 4.6], [-33.3, 6.6], [-20.2, 4.5], [-17.2, 4.5], [-16, 5.8], [-26.6, 2.3], [-26.6, 4.5], [-26.6, 6.7]].forEach(([x, z]) => k.wegpunkt(x, z));

    // ------------------------------------------------------------------ Durchsagen aus dem Lautsprecher
    // Beim Entdecken im Abflugbereich: nach ein paar Sekunden die erste, dann alle 35–55 Sekunden eine –
    // nur wenn gerade niemand spricht. Danach springt die Tafel um.
    const band = G.durchsage ? G.durchsage.band(k.huelle) : null;
    let pos = null, stufe = '', drin = false, naechste = 0, laeuft = false, reihe = [];
    const ruhe = () => (Stimmen.ruhe ? Stimmen.ruhe() : 10000);
    if (band) band.beiZu = () => { naechste = performance.now() + 40000; };
    async function ansage() {
        if (!reihe.length) {
            reihe = G.mischen(ds.ansagen);
            zustand = G.durchsage.tafelStart(ds); markiert = null; zeichneTafel(); k.fordere();
        }
        const a = reihe.shift();
        laeuft = true;
        // Markierung der vorigen Durchsage weg – sonst gehört „Rauchen verboten“ scheinbar zum markierten Flug
        if (markiert) { markiert = null; zeichneTafel(); k.fordere(); }
        const ok = await G.durchsage.spiele(a, band, { stimmeErsatz: ds.stimme_ersatz });
        laeuft = false;
        // abgebrochen (Stufe gewechselt, Band geschlossen): die Tafel bleibt, wie sie ist
        if (!ok || !band.offen || !(stufe === 'entdecken' || stufe === '')) return;
        const id = G.durchsage.tafelNach(zustand, a);
        if (id) { markiert = id; zeichneTafel(); k.fordere(); }
        band.spaeterWeg(9000);
    }
    const uhrDurchsage = setInterval(() => {
        if (!band || !pos || laeuft || document.hidden) return;
        const jetzt = performance.now();
        const istDrin = pos.x < XW - 0.4;
        if (istDrin && !drin) naechste = Math.max(naechste, jetzt + 5000);
        drin = istDrin;
        if (!drin || !(stufe === 'entdecken' || stufe === '')) return;
        if (jetzt < naechste || ruhe() < 4000 || !Stimmen.darfTon()) return;
        naechste = jetzt + 35000 + Math.random() * 20000;
        ansage();
    }, 1000);

    return {
        leute: [agent, reisender, verkaeuferin, w1.m, w2.m, m1.m, m2.m],
        ort: { ru: 'Вы́лет', de: 'Abflug', x: -22, z: 0.5, dreh: Math.PI / 2, neig: 0.08 },
        stufeDurchsagen: { x: -27.4, z: 0.5, dreh: Math.PI / 2, neig: 0.17 },
        jedesBild(s) { pos = s; },
        stufe(name) {
            stufe = name;
            if (band && name !== 'entdecken' && (band.offen || laeuft)) {
                if (laeuft) { G.durchsage.abbrechen(); Stimmen.stop(); }
                band.weg();
            }
        },
        aktion(name, daten) {
            if (name === 'tafel') { zustand = daten.zustand.map(f => ({ ...f })); markiert = daten.neu; zeichneTafel(); k.fordere(); return true; }
        },
        ende() { clearInterval(uhrDurchsage); if (band) { if (laeuft) Stimmen.stop(); band.ende(); } },
    };
}
