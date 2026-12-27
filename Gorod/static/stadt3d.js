// Город in 3D: Moskaus alte Mitte zum Herumlaufen (three.js, lokal unter /static/vendor/).
// Roter Platz mit Kreml und Basilius-Kathedrale; Café und Supermarkt liegen im Kaufhaus GUM.
// Über die Große Moskwa-Brücke geht es nach Samoskworetschje (Wohnhaus, Schule) und auf die
// Sperlingsberge zur Universität (MGU). Bahnhof und Flughafen erreicht man mit der Metro
// («Охо́тный Ряд»). Es gibt nur Fußgänger.
// Hinein geht es auf drei Wegen: aufs Haus (oder sein Schild, seinen goldenen Ring) klicken,
// in die Tür hineinlaufen oder vor der Tür Enter drücken. Oben steht, wo man ist
// („Вы на Кра́сной пло́щади“ – Präpositiv mit на/в), unten rechts eine kleine Karte.
// Neue Module bekommen ein einfaches Haus in ihrer Farbe in Kitai-Gorod.

(function () {
    const G = Gorod;
    let THREE = null;
    let P = null;               // Bauten am Roten Platz (stadt3d_platz.js), je Aufbau neu
    let beenden = null;
    // Je Aufbau neu gefüllt (baueStadt setzt sie zurück):
    let NACHT = [];             // was am Abend leuchtet: { m: Material, eig: Eigenschaft, tag, nacht }
    let FAHNEN = [];            // Fahnen, die im Wind wehen
    let zifferblatt = null;     // gemeinsames Zifferblatt aller Turmuhren (zeigt Moskauer Zeit)
    let bilder = {};            // einmal gemalte Texturen (Ziegel, Dachschuppen, Lichtschein)

    // ---------------- Stadtplan ----------------
    // Norden = −z (oben auf der Karte). Kreml im Westen, GUM im Osten, Basilius im Süden,
    // dahinter die Moskwa.
    const ORTE = [   // die erste passende Fläche gilt – Kleines vor Großem
        { x: [20, 48], z: [158, 202], wo: 'на Большо́м Москворе́цком мосту́', de: 'auf der Großen Moskwa-Brücke' },
        { x: [-36, 38], z: [-128, 95], wo: 'на Кра́сной пло́щади', de: 'auf dem Roten Platz' },
        { x: [-36, 62], z: [95, 158], wo: 'на Васи́льевском спу́ске', de: 'auf dem Wassiljewski-Hang' },
        { x: [-160, -36], z: [144, 158], wo: 'на Кремлёвской на́бережной', de: 'auf dem Kremlufer' },
        { x: [-160, 170], z: [-215, -128], wo: 'на Мане́жной пло́щади', de: 'auf dem Manegeplatz' },
        { x: [38, 170], z: [62, 158], wo: 'на Варва́рке', de: 'in der Warwarka-Straße' },
        { x: [38, 170], z: [-128, 62], wo: 'в Кита́й-го́роде', de: 'in Kitai-Gorod' },
        { x: [20, 48], z: [202, 262], wo: 'на Большо́й Орды́нке', de: 'in der Großen Ordynka' },
        { x: [-160, 170], z: [202, 262], wo: 'в Замоскворе́чье', de: 'in Samoskworetschje' },
        { x: [-160, 170], z: [262, 360], wo: 'на Воробьёвых гора́х', de: 'auf den Sperlingsbergen' },
    ];
    // Bauplätze; blick = wohin die Tür zeigt (n = −z, s = +z, o = +x, w = −x)
    const PLAETZE = {
        cafe: { x: 36.5, z: -60, blick: 'w' }, supermarket: { x: 36.5, z: 24, blick: 'w' },   // im GUM
        zhenskaya: { x: 36.5, z: -86, blick: 'w' }, muzhskaya: { x: 36.5, z: 50, blick: 'w' }, // Mode im GUM
        knizhny: { x: 36.5, z: -41, blick: 'w' }, zoomagazin: { x: 36.5, z: 3, blick: 'w' },   // Buchhandlung und Zoogeschäft im GUM
        bank: { x: 56, z: 63.5, blick: 's' },                                                  // Bankfiliale an der Südseite des GUM
        dom: { x: 6, z: 230, blick: 'o' }, shkola: { x: 64, z: 230, blick: 'w' },             // Samoskworetschje
        politsiya: { x: 122, z: -70, blick: 'w' }, poliklinika: { x: 122, z: 0, blick: 'w' }, // Kitai-Gorod, hinter dem GUM
        bolshoi: { x: 70, z: -178, blick: 's' },                                               // Theaterplatz, neben der Metro «Охо́тный Ряд»
        gostinitsa: { x: 122, z: 90, blick: 'w' },                                             // Hotel, ebenda
        vysotka: { x: 34, z: 318, blick: 'n' },                                                // Universität
    };
    const FREIE_PLAETZE = [
        { x: -80, z: -178, blick: 's' }];
    // Bahnhof und Flughafen liegen nicht in der Altstadt: hin geht es mit der Metro
    const METRO = { x: 0, z: -178, blick: 's' };
    const METRO_UNI = { x: -2, z: 272, blick: 's' };             // zweiter Eingang vor der Universität (Fahrt zum Bolschoi)
    const METRO_ZIELE = { vokzal: true, aeroport: true };       // stehen nicht in der Stadt – die Fahrt ist das Modul „metro“
    // Lenin-Mausoleum vor der Kremlmauer (unter dem Senatsturm): Eingang zum Modul „mavzoley“ (innen Kino der Geschichte)
    const MAUSOLEUM = { x: -27, z: -5, blick: 'o' };
    // Eingänge an Bauten, die schon in der Stadt stehen: nur Schwelle, Ring und Schild (Kreml durch den Erlöserturm, Basilius von Norden)
    const PFORTEN = {
        kreml: { x: -31.2, z: 88, blick: 'o', titel: { ru: 'вход в Кремль', de: 'Kreml · Kathedralenplatz, Palast, Pressesaal' }, farbe: '#a63d32' },
        khram: { x: 9.5, z: 105.4, blick: 'n', titel: { ru: 'храм Васи́лия Блаже́нного', de: 'Basilius-Kathedrale · Kirche und Staat' }, farbe: '#3f7a55' },
    };
    const GRENZE = { x: [-150, 160], z: [-205, 352] };
    const DREH = { s: 0, n: Math.PI, o: Math.PI / 2, w: -Math.PI / 2 };
    const KREML = { ost: -38, nord: -130, sued: 144, west: -240 };
    const FLUSS = { z: [160, 200], bruecke: [22.8, 45.2], wasser: -2.4 };
    const ZIEGEL = 0x9c4538;
    const GELB = 0xffb300;
    const START = { x: 2, z: -112, dreh: 0 };     // Nordende des Platzes, Blick auf Basilius

    // ---------------- Hilfen für Grafik ----------------
    const farbe = (c) => new THREE.Color(c);
    // Einfarbige Materialien gibt es je Farbe nur einmal – nur gleiche Materialien lassen sich später
    // zu einem Netz zusammenfassen (siehe verschmelze). Sie werden deshalb nie nachträglich verändert.
    function mat(c, extra) {
        if (extra) return new THREE.MeshLambertMaterial({ color: c, ...extra });
        return bilder['farbe ' + c] = bilder['farbe ' + c] || new THREE.MeshLambertMaterial({ color: c });
    }
    const gold = () => bilder.gold = bilder.gold || mat(0xd9a93a, { emissive: 0x3a2800 });
    // Fasst die festen Teile einer Gruppe je Material zu einem einzigen Netz zusammen: aus Hunderten
    // Zeichenaufrufen werden wenige – auf schwachen Rechnern der größte Zeitgewinn. Ausgenommen bleiben
    // Bewegliches und Anklickbares (userData.einzeln, samt allem darunter), Sprites, Punkte und Instanzen.
    // Netze mit mehreren Materialien (Hauswände, Mauern) werden nach ihren Materialgruppen aufgeteilt.
    // bereich(x, z): teilt die Stadt in Stücke – was hinter einem liegt, zeichnet die Grafikkarte dann gar nicht erst.
    function verschmelze(wurzel, bereich = null) {
        wurzel.updateMatrixWorld(true);
        const zurueck = new THREE.Matrix4().copy(wurzel.matrixWorld).invert(), m4 = new THREE.Matrix4();
        const FELDER = [['position', 3], ['normal', 3], ['uv', 2]];
        const sorten = new Map(), weg = [];
        (function sammle(o) {
            if (o !== wurzel && o.userData.einzeln) return;
            if (o.isMesh && !o.isInstancedMesh && !o.children.length && o.geometry.attributes.uv && o.geometry.attributes.normal) {
                const geo = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone();
                geo.applyMatrix4(m4.multiplyMatrices(zurueck, o.matrixWorld));
                const viele = Array.isArray(o.material);
                let stueck = '';
                if (bereich) { geo.computeBoundingBox(); const b = geo.boundingBox; stueck = bereich((b.min.x + b.max.x) / 2, (b.min.z + b.max.z) / 2); }
                (viele ? geo.groups : [{ start: 0, count: geo.attributes.position.count, materialIndex: 0 }]).forEach(gr => {
                    const m = viele ? o.material[gr.materialIndex] : o.material;
                    const k = `${m.uuid} ${+o.castShadow}${+o.receiveShadow}${stueck}`;
                    if (!sorten.has(k)) sorten.set(k, { m, wirft: o.castShadow, faengt: o.receiveShadow, teile: [] });
                    sorten.get(k).teile.push(FELDER.map(([name, n]) => geo.attributes[name].array.subarray(gr.start * n, (gr.start + gr.count) * n)));
                });
                weg.push(o);
                return;
            }
            o.children.slice().forEach(sammle);
        })(wurzel);
        weg.forEach(o => { o.removeFromParent(); o.geometry.dispose(); });
        sorten.forEach(({ m, wirft, faengt, teile }) => {
            // gleiche Ecken nur einmal: die Grafikkarte rechnet sie dann auch nur einmal
            const wo = new Map(), idx = [], neu = [[], [], []];
            teile.forEach(t => {
                wo.clear();
                for (let i = 0, zahl = t[0].length / 3; i < zahl; i++) {
                    let k = '';
                    FELDER.forEach(([, n], f) => { for (let c = 0; c < n; c++) k += (t[f][i * n + c] * 1000 | 0) + ','; });
                    let nr = wo.get(k);
                    if (nr === undefined) { nr = neu[0].length / 3; wo.set(k, nr); FELDER.forEach(([, n], f) => { for (let c = 0; c < n; c++) neu[f].push(t[f][i * n + c]); }); }
                    idx.push(nr);
                }
            });
            const geo = new THREE.BufferGeometry();
            FELDER.forEach(([name, n], f) => geo.setAttribute(name, new THREE.Float32BufferAttribute(neu[f], n)));
            geo.setIndex(idx);
            const netz = new THREE.Mesh(geo, m);
            netz.castShadow = wirft; netz.receiveShadow = faengt;
            wurzel.add(netz);
        });
    }
    // Merkt ein Material vor, das am Abend aufleuchtet (Fenster, Laternen, Sterne, Lichterketten)
    function leuchtet(m, nacht, tag = 0, eig = 'emissiveIntensity') {
        m[eig] = tag;
        NACHT.push({ m, eig, tag, nacht });
        return m;
    }
    function kiste(w, h, d, material, x = 0, y = 0, z = 0) {
        const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), material);
        m.position.set(x, y + h / 2, z);
        m.castShadow = true; m.receiveShadow = true;
        return m;
    }
    function zylinder(r, h, seiten, material, x = 0, y = 0, z = 0, rOben = r) {
        const m = new THREE.Mesh(new THREE.CylinderGeometry(rOben, r, h, seiten), material);
        m.position.set(x, y + h / 2, z);
        m.castShadow = true; m.receiveShadow = true;
        return m;
    }
    function kegel(r, h, seiten, material, x = 0, y = 0, z = 0) {
        const m = new THREE.Mesh(new THREE.ConeGeometry(r, h, seiten), material);
        m.position.set(x, y + h / 2, z);
        if (seiten === 4) m.rotation.y = Math.PI / 4;
        m.castShadow = true;
        return m;
    }
    // Zwiebelkuppel als Drehkörper (Höhe h, größter Radius r)
    // Profil: schmaler Hals, runder Bauch, lang ausgezogene Spitze
    const ZWIEBEL = [[0.55, 0], [0.7, 0.04], [0.88, 0.12], [0.99, 0.24], [1, 0.32], [0.95, 0.42], [0.82, 0.52], [0.62, 0.62],
        [0.42, 0.71], [0.26, 0.8], [0.15, 0.89], [0.08, 0.98], [0.04, 1.06], [0, 1.14]];
    function zwiebel(r, h, material, x = 0, y = 0, z = 0) {
        const m = new THREE.Mesh(new THREE.LatheGeometry(ZWIEBEL.map(([a, b]) => new THREE.Vector2(a * r, b * h)), 24), material);
        m.position.set(x, y, z); m.castShadow = true;
        return m;
    }
    function stern(r, c, leuchten) {
        const s = new THREE.Shape();
        for (let i = 0; i < 10; i++) {
            const w = Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.42 : r;
            if (i) s.lineTo(Math.cos(w) * rr, Math.sin(w) * rr); else s.moveTo(Math.cos(w) * rr, Math.sin(w) * rr);
        }
        const geo = new THREE.ExtrudeGeometry(s, { depth: r * 0.25, bevelEnabled: true, bevelThickness: r * 0.08, bevelSize: r * 0.06, bevelSegments: 1 });
        geo.center();
        const m = new THREE.Mesh(geo, leuchtet(mat(c, { emissive: leuchten }), 2.4, 1));
        m.userData.einzeln = true;      // dreht sich im Wind
        return m;
    }
    // Lässt ein bemaltes Material am Abend von selbst schimmern – wie angestrahlt, aber ohne Lichtquelle
    function strahlt(m, staerke = 0.22) { m.emissiveMap = m.map; m.emissive = farbe(0xffffff); return leuchtet(m, staerke); }
    // Weicher Lichtfleck (für Lichterketten, Sternenschein, Abendsonne und Laternenlicht am Boden)
    function scheinBild() {
        return bilder.schein = bilder.schein || leinwand(128, 128, (g) => {
            const v = g.createRadialGradient(64, 64, 0, 64, 64, 64);
            v.addColorStop(0, 'rgba(255,255,255,1)'); v.addColorStop(0.35, 'rgba(255,255,255,.55)'); v.addColorStop(1, 'rgba(255,255,255,0)');
            g.fillStyle = v; g.fillRect(0, 0, 128, 128);
        });
    }
    // Lichthof um einen Stern: am Tag unsichtbar, am Abend ein roter (oder goldener) Schein
    function lichthof(r, c) {
        const sp = new THREE.Sprite(leuchtet(new THREE.SpriteMaterial({ map: scheinBild(), color: c, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }), 0.85, 0, 'opacity'));
        sp.scale.set(r, r, 1);
        return sp;
    }
    function leinwand(w, h, malen) {
        const c = document.createElement('canvas');
        c.width = w; c.height = h;
        malen(c.getContext('2d'), w, h);
        const t = new THREE.CanvasTexture(c);
        t.colorSpace = THREE.SRGBColorSpace;
        t.anisotropy = 4;
        return t;
    }
    function wiederholt(t, x, y) {
        const k = t.clone(); k.needsUpdate = true;
        k.wrapS = k.wrapT = THREE.RepeatWrapping; k.repeat.set(x, y);
        return k;
    }
    // Fassade mit Fensterraster (optional Tür unten in der Mitte)
    function fassade(spalten, reihen, wand, glas = '#9fcde3', tuer = false, rahmen = '#fbf7ef') {
        const fenster = [];
        const t = leinwand(64 * spalten, 64 * reihen, (g, w, h) => {
            g.fillStyle = wand; g.fillRect(0, 0, w, h);
            for (let r = 0; r < reihen; r++) for (let s = 0; s < spalten; s++) {
                if (tuer && r === reihen - 1 && Math.abs(s - (spalten - 1) / 2) < 0.6) continue;
                const x = s * 64 + 14, y = r * 64 + 12;
                g.fillStyle = rahmen; g.fillRect(x - 3, y - 3, 42, 46);
                g.fillStyle = Math.random() < 0.18 ? '#ffe3a0' : glas; g.fillRect(x, y, 36, 40);
                g.fillStyle = 'rgba(255,255,255,.22)'; g.fillRect(x, y, 36, 5);       // Spiegelung oben
                g.fillStyle = rahmen; g.fillRect(x + 17, y, 2, 40);                   // Sprosse
                fenster.push([x, y]);
            }
            if (tuer) {
                const x = w / 2 - 26;
                g.fillStyle = '#5e3920'; g.fillRect(x, h - 58, 52, 58);
                g.fillStyle = '#d6a446'; g.fillRect(x + 40, h - 30, 5, 5);
            }
        });
        // Dasselbe Raster bei Nacht: etwa die Hälfte der Fenster ist erleuchtet
        t.userData.nacht = leinwand(64 * spalten, 64 * reihen, (g, w, h) => {
            g.fillStyle = '#000'; g.fillRect(0, 0, w, h);
            fenster.forEach(([x, y]) => {
                if (Math.random() > 0.5) return;
                g.fillStyle = ['#ffd98a', '#ffe9b8', '#f2bd62', '#ffdfa6'][Math.random() * 4 | 0]; g.fillRect(x, y, 36, 40);
                g.fillStyle = '#000'; g.fillRect(x + 17, y, 2, 40);
            });
        });
        return t;
    }
    // Wandmaterial; hat die Textur ein Nachtbild, leuchten die Fenster am Abend
    function wandMat(t) {
        const m = mat(0xffffff, { map: t });
        if (t.userData.nacht) { m.emissiveMap = t.userData.nacht; m.emissive = farbe(0xffffff); leuchtet(m, 1); }
        return m;
    }
    function wandKiste(w, h, d, vorn, seite, dach = '#6b7a86') {
        const s = wandMat(seite);
        const mats = [s, s, mat(dach), mat(dach), wandMat(vorn), s];
        const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mats);
        m.position.y = h / 2; m.castShadow = true; m.receiveShadow = true;
        return m;
    }
    function schildTextur(text, hinter, vorder, schrift = '700 72px "PT Serif", Georgia, serif') {
        return leinwand(512, 128, (g, w, h) => {
            g.fillStyle = hinter; g.fillRect(0, 0, w, h);
            g.fillStyle = vorder; g.font = schrift; g.textAlign = 'center'; g.textBaseline = 'middle';
            g.fillText(text, w / 2, h / 2 + 4, w - 30);
        });
    }
    function schild(text, w, h, hinter, vorder) {
        return new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat(0xffffff, { map: schildTextur(text, hinter, vorder) }));
    }
    function giebeldach(w, h, d, c) {
        const s = new THREE.Shape();
        s.moveTo(-w / 2, 0); s.lineTo(w / 2, 0); s.lineTo(0, h); s.lineTo(-w / 2, 0);
        const geo = new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: false });
        geo.translate(0, 0, -d / 2);
        const m = new THREE.Mesh(geo, mat(c)); m.castShadow = true;
        return m;
    }
    // Schwebendes Namensschild über dem Haus (dreht sich zur Kamera)
    function namensschild(ru, de, c, breite = 15) {
        const t = leinwand(512, 170, (g, w, h) => {
            g.fillStyle = c; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 28); g.fill();
            g.lineWidth = 6; g.strokeStyle = '#fbf7ef'; g.stroke();
            g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle';
            g.font = '700 70px "PT Serif", Georgia, serif'; g.fillText(ru, w / 2, 70, w - 40);
            g.font = '600 32px Manrope, "Segoe UI", sans-serif'; g.globalAlpha = 0.85; g.fillText(de, w / 2, 128, w - 40);
        });
        const m = new THREE.SpriteMaterial({ map: t, depthWrite: false });
        // Tiefe so rechnen, als hinge das Schild 7 m näher: sonst schneidet die Fassade es seitlich ab
        m.onBeforeCompile = (sh) => { sh.vertexShader = sh.vertexShader.replace('#include <logdepthbuf_vertex>', `#include <logdepthbuf_vertex>
            vec4 vorn = projectionMatrix * vec4(mvPosition.xy, min(mvPosition.z + 7.0, -1.0), 1.0);
            gl_Position.z = vorn.z / vorn.w * gl_Position.w;`); };
        const sp = new THREE.Sprite(m);
        sp.scale.set(breite, breite / 3, 1);
        return sp;
    }
    // Muster für Kuppeln und Zeltdächer (Basilius)
    function muster(art, a, b) {
        const t = leinwand(256, 256, (g, w, h) => {
            g.fillStyle = a; g.fillRect(0, 0, w, h); g.fillStyle = b;
            if (art === 'spirale') {
                for (let i = -8; i < 16; i++) { g.beginPath(); g.moveTo(i * 32, h); g.lineTo(i * 32 + 16, h); g.lineTo(i * 32 + 144, 0); g.lineTo(i * 32 + 128, 0); g.fill(); }
            } else if (art === 'zickzack') {
                for (let r = 0; r < 8; r++) {
                    g.beginPath();
                    for (let i = 0; i <= 16; i++) g.lineTo(i * 16, r * 32 + (i % 2 ? 0 : 14));
                    for (let i = 16; i >= 0; i--) g.lineTo(i * 16, r * 32 + 14 + (i % 2 ? 0 : 14));
                    g.fill();
                }
            } else if (art === 'rauten') {
                for (let r = 0; r < 8; r++) for (let i = 0; i < 9; i++) {
                    const cx = i * 32 + (r % 2) * 16, cy = r * 32 + 16;
                    g.beginPath(); g.moveTo(cx, cy - 13); g.lineTo(cx + 12, cy); g.lineTo(cx, cy + 13); g.lineTo(cx - 12, cy); g.fill();
                }
            } else {
                for (let i = 0; i < 16; i += 2) g.fillRect(i * 16, 0, 16, h);
            }
        });
        t.wrapS = t.wrapT = THREE.RepeatWrapping;
        return mat(0xffffff, { map: t });
    }
    // Pflaster: Steinreihen mit leicht schwankender Farbe
    function pflaster(grund, stein, breite = 32) {
        let saat = 11;
        const rnd = () => (saat = (saat * 16807) % 2147483647) / 2147483647;
        const [r, gr, b] = [1, 3, 5].map(i => parseInt(stein.slice(i, i + 2), 16));
        return leinwand(256, 256, (g) => {
            g.fillStyle = grund; g.fillRect(0, 0, 256, 256);
            for (let z = 0; z < 16; z++) for (let i = -1; i < 256 / breite; i++) {
                const f = 0.82 + rnd() * 0.3;
                g.fillStyle = `rgb(${r * f | 0},${gr * f | 0},${b * f | 0})`;
                g.beginPath(); g.roundRect(i * breite + (z % 2) * breite / 2 + 1.5, z * 16 + 1.5, breite - 3, 13, 4); g.fill();
            }
        });
    }
    // Kopfsteinpflaster des Roten Platzes, nahtlos kachelbar. Das Relief ist ins Bild gemalt statt
    // berechnet (die Sonne steht fest im Südosten): Kanten nach Osten und Süden hell, nach Westen und
    // Norden dunkel. Das kostet keine Rechenzeit – wichtig für schwache Grafikkarten.
    function kopfsteinBild() {
        let saat = 23;
        const rnd = () => (saat = (saat * 16807) % 2147483647) / 2147483647;
        const steine = [], B = 512 / 14, T = 512 / 24;
        for (let z = 0; z < 24; z++) for (let i = 0; i < 14; i++) steine.push([(i + (z % 2) * 0.5 + (rnd() - 0.5) * 0.1) * B, z * T, 0.84 + rnd() * 0.3, rnd()]);
        return leinwand(512, 512, (g) => {
            g.fillStyle = '#4b4a4a'; g.fillRect(0, 0, 512, 512);
            // jeder Stein auch um eine Kachelbreite versetzt: so passt der rechte Rand an den linken
            steine.forEach(([sx, y, hell, warm]) => [0, -512].forEach(dx => {
                const x = sx + dx;
                g.fillStyle = `rgb(${126 * hell + warm * 14 | 0},${121 * hell + warm * 5 | 0},${122 * hell - warm * 8 | 0})`;
                g.beginPath(); g.roundRect(x + 1.2, y + 1.2, B - 2.4, T - 2.4, 4); g.fill();
                g.fillStyle = 'rgba(255,248,232,.16)'; g.fillRect(x + B - 4, y + 4, 2, T - 8); g.fillRect(x + 5, y + T - 4, B - 10, 1.8);     // Lichtkanten
                g.fillStyle = 'rgba(0,0,0,.16)'; g.fillRect(x + 1.6, y + 4, 2, T - 8); g.fillRect(x + 5, y + 1.6, B - 10, 1.8);                 // Schattenkanten
            }));
        });
    }
    // Ziegelmauerwerk im Läuferverband; eine Kachel deckt 8 × 8 Einheiten
    function ziegelBild() {
        return bilder.ziegel = bilder.ziegel || leinwand(512, 512, (g) => maleZiegel(g, 512, 32));
    }
    function maleZiegel(g, hoehe, reihen) {
        let saat = 5;
        const rnd = () => (saat = (saat * 16807) % 2147483647) / 2147483647;
        g.fillStyle = '#87473a'; g.fillRect(0, 0, 512, hoehe);      // Fugen
        for (let r = 0; r < reihen; r++) for (let i = 0; i < 16; i++) {
            const f = 0.89 + rnd() * 0.2, x = i * 32 + (r % 2) * 16;
            g.fillStyle = `rgb(${Math.min(255, 172 * f) | 0},${76 * f | 0},${60 * f | 0})`;
            g.fillRect(x + 1, r * 16 + 1, 30, 14);
            if (x + 32 > 512) g.fillRect(x - 511, r * 16 + 1, 30, 14);
        }
    }
    // Ziegelmaterial für eine Fläche von w × h Einheiten (die Ziegel bleiben überall gleich groß)
    function ziegelMat(w, h) {
        const k = `ziegel ${w}×${h}`;
        return bilder[k] = bilder[k] || mat(0xffffff, { map: wiederholt(ziegelBild(), w / 8, h / 8) });
    }
    // Kremlmauer, 8 Einheiten breit und 12 hoch: Ziegel, heller Steingurt unter den Zinnen, unten dunkel verwittert
    function mauerBild() {
        return leinwand(512, 768, (g) => {
            maleZiegel(g, 768, 48);
            g.fillStyle = '#d8ccba'; g.fillRect(0, 58, 512, 9);
            g.fillStyle = 'rgba(40,10,5,.35)'; g.fillRect(0, 67, 512, 5);
            let v = g.createLinearGradient(0, 520, 0, 768);
            v.addColorStop(0, 'rgba(30,12,8,0)'); v.addColorStop(1, 'rgba(30,12,8,.5)');
            g.fillStyle = v; g.fillRect(0, 520, 512, 248);
            v = g.createLinearGradient(0, 0, 0, 60);
            v.addColorStop(0, 'rgba(255,220,190,.14)'); v.addColorStop(1, 'rgba(255,220,190,0)');
            g.fillStyle = v; g.fillRect(0, 0, 512, 60);
            // Regenstreifen unter dem Gurt
            [[40, 210], [150, 130], [233, 260], [322, 170], [415, 230], [478, 120]].forEach(([x, lang]) => {
                const s = g.createLinearGradient(0, 70, 0, 70 + lang);
                s.addColorStop(0, 'rgba(35,12,8,.3)'); s.addColorStop(1, 'rgba(35,12,8,0)');
                g.fillStyle = s; g.fillRect(x, 70, 9, lang);
            });
        });
    }
    // Grüne Dachschuppen der Kremltürme
    function schuppenMat() {
        if (bilder.schuppen) return bilder.schuppen;
        const t = leinwand(128, 128, (g) => {
            g.fillStyle = '#3f6b4a'; g.fillRect(0, 0, 128, 128);
            for (let r = 0; r < 8; r++) for (let i = -1; i < 4; i++) {
                const x = i * 32 + (r % 2) * 16 + 16, y = r * 16;
                g.fillStyle = (r + i) % 3 ? '#467553' : '#3a6345';
                g.beginPath(); g.moveTo(x - 15, y); g.lineTo(x + 15, y); g.lineTo(x + 15, y + 6); g.arc(x, y + 6, 15, 0, Math.PI); g.closePath(); g.fill();
                g.strokeStyle = 'rgba(20,45,28,.55)'; g.lineWidth = 2; g.beginPath(); g.arc(x, y + 6, 15, 0, Math.PI); g.stroke();
            }
        });
        t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(6, 4);
        return bilder.schuppen = mat(0xffffff, { map: t });
    }
    // Tor eines Kremlturms: dunkler Bogen in weißem Steinrahmen, darüber eine Ikone
    function torBild() {
        return leinwand(256, 384, (g, w, h) => {
            g.fillStyle = '#e9e2d4'; g.fillRect(0, 0, w, h);
            g.fillStyle = '#d2c8b6'; g.fillRect(0, 0, 26, h); g.fillRect(w - 26, 0, 26, h); g.fillRect(0, 0, w, 20);
            g.fillStyle = '#f7f2e8'; g.fillRect(6, 0, 6, h); g.fillRect(w - 20, 0, 6, h);
            g.fillStyle = '#b9ad98'; g.beginPath(); g.roundRect(48, 122, 160, 262, [80, 80, 0, 0]); g.fill();
            g.fillStyle = '#1c1412'; g.beginPath(); g.roundRect(62, 138, 132, 246, [66, 66, 0, 0]); g.fill();
            g.fillStyle = '#3a2a22'; g.fillRect(126, 204, 4, 180);
            g.fillStyle = '#c9a24a'; g.beginPath(); g.roundRect(98, 34, 60, 72, [30, 30, 4, 4]); g.fill();
            g.fillStyle = '#7a3b22'; g.beginPath(); g.roundRect(106, 42, 44, 58, [22, 22, 2, 2]); g.fill();
            g.fillStyle = '#e8c879'; g.beginPath(); g.arc(128, 62, 11, 0, 7); g.fill();
        });
    }
    // Die Turmuhren zeigen die Moskauer Zeit; ein Zifferblatt für alle, am Abend beleuchtet
    function stelleUhren() {
        if (!zifferblatt) return;
        const [std, min] = new Date().toLocaleTimeString('en-GB', { timeZone: 'Europe/Moscow', hour: '2-digit', minute: '2-digit' }).split(':').map(Number);
        if (min === zifferblatt.minute) return;
        zifferblatt.minute = min;
        const g = zifferblatt.g, m = 128;
        g.clearRect(0, 0, 256, 256);
        g.fillStyle = '#1d1d22'; g.beginPath(); g.arc(m, m, 122, 0, 7); g.fill();
        g.lineWidth = 10; g.strokeStyle = '#d9a93a'; g.stroke();
        g.fillStyle = '#d9a93a';
        for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; g.beginPath(); g.arc(m + Math.sin(a) * 98, m - Math.cos(a) * 98, i % 3 ? 6 : 11, 0, 7); g.fill(); }
        g.lineCap = 'round';
        const zeiger = (a, lang, breit) => { g.lineWidth = breit; g.beginPath(); g.moveTo(m, m); g.lineTo(m + Math.sin(a) * lang, m - Math.cos(a) * lang); g.stroke(); };
        zeiger((std % 12 + min / 60) * Math.PI / 6, 56, 13);
        zeiger(min * Math.PI / 30, 88, 8);
        g.beginPath(); g.arc(m, m, 9, 0, 7); g.fill();
        zifferblatt.t.needsUpdate = true;
    }
    // Zifferblätter auf allen vier Seiten eines quadratischen Turms
    function uhren(g, y, halb, r) {
        if (!zifferblatt) {
            const c = document.createElement('canvas'); c.width = c.height = 256;
            const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
            zifferblatt = { g: c.getContext('2d'), t, minute: -1, m: leuchtet(mat(0xffffff, { map: t, emissiveMap: t, emissive: 0xffffff }), 0.9) };
            stelleUhren();
        }
        const m = zifferblatt.m;
        [[0, 0, halb], [Math.PI, 0, -halb], [Math.PI / 2, halb, 0], [-Math.PI / 2, -halb, 0]].forEach(([dreh, x, z]) => {
            const u = new THREE.Mesh(new THREE.CircleGeometry(r, 32), m);
            u.position.set(x * 1.004, y, z * 1.004); u.rotation.y = dreh; g.add(u);
        });
    }
    function drehe(x, z, t) { return [x * Math.cos(t) + z * Math.sin(t), -x * Math.sin(t) + z * Math.cos(t)]; }

    // ---------------- Kreml ----------------
    function zinnenGeo() {      // Schwalbenschwanz-Zinne
        const s = new THREE.Shape();
        s.moveTo(-0.72, 0); s.lineTo(0.72, 0); s.lineTo(0.72, 1.9); s.lineTo(0.95, 2.3); s.quadraticCurveTo(0.95, 2.8, 0.62, 2.85); s.quadraticCurveTo(0.45, 2.2, 0, 2.15); s.quadraticCurveTo(-0.45, 2.2, -0.62, 2.85); s.quadraticCurveTo(-0.95, 2.8, -0.95, 2.3); s.lineTo(-0.72, 1.9); s.closePath();
        const geo = new THREE.ExtrudeGeometry(s, { depth: 0.9, bevelEnabled: false, curveSegments: 3 });
        geo.translate(0, 0, -0.45);
        return geo;
    }
    function kreml(szene, hindernisse, sterne) {
        const ziegel = mat(ZIEGEL);
        const { ost, nord, sued, west } = KREML;
        const zinnen = [], mauer = mauerBild(), sockel = mat(0xa39a8e);
        [[ost, nord, ost, sued], [west, sued, ost, sued], [west, nord, ost, nord], [west, nord, west, sued]].forEach(([x1, z1, x2, z2]) => {
            const lang = Math.hypot(x2 - x1, z2 - z1), w = Math.atan2(z2 - z1, x2 - x1);
            // Langseiten gemauert und am Abend sanft angestrahlt
            const bild = wiederholt(mauer, lang / 8, 1);
            const seite = leuchtet(mat(0xffffff, { map: bild, emissiveMap: bild, emissive: 0xffffff }), 0.3);
            const m = new THREE.Mesh(new THREE.BoxGeometry(lang, 12, 4), [ziegel, ziegel, ziegel, ziegel, seite, seite]);
            m.castShadow = m.receiveShadow = true;
            m.position.set((x1 + x2) / 2, 6, (z1 + z2) / 2); m.rotation.y = -w; szene.add(m);
            const fuss = kiste(lang, 1, 4.7, sockel); fuss.position.set((x1 + x2) / 2, 0.5, (z1 + z2) / 2); fuss.rotation.y = -w; szene.add(fuss);
            for (let t = 1.3; t < lang; t += 2.6) zinnen.push([x1 + Math.cos(w) * t, z1 + Math.sin(w) * t, -w]);
        });
        const inst = new THREE.InstancedMesh(zinnenGeo(), ziegel, zinnen.length);
        const d = new THREE.Object3D();
        zinnen.forEach(([x, z, r], i) => { d.position.set(x, 12, z); d.rotation.set(0, r, 0); d.updateMatrix(); inst.setMatrixAt(i, d.matrix); });
        inst.castShadow = true; szene.add(inst);
        hindernisse.push({ x: (west + ost) / 2 - 1, z: (nord + sued) / 2, w: ost - west + 6, d: sued - nord + 4 });
        [[ost, 88, 'spasskaja'], [ost, -95, 'nikolskaja'], [ost, -5, 'klein'],
            [ost, nord, 'rund'], [ost, sued, 'rund'], [west, nord, 'rund'], [west, sued, 'rund'],
            [-95, sued, 'klein'], [-145, sued, 'klein'], [-195, sued, 'stern'], [-100, nord, 'klein'], [-170, nord, 'stern'], [west, 0, 'stern']]
            .forEach(([x, z, art]) => { const t = P.turm(art, sterne); t.position.set(x, 0, z); szene.add(t); });

        // Senat: gelb, grüne Kuppel mit Fahne
        const senat = wandKiste(56, 16, 16, fassade(14, 3, '#e8c873', '#6d8597', false, '#fbf3df'), fassade(4, 3, '#e8c873', '#6d8597', false, '#fbf3df'), '#5d8a6a');
        senat.position.set(-80, 8, -10); szene.add(senat);
        szene.add(zylinder(6, 4, 24, mat(0xe8c873), -80, 16, -10));
        const kuppel = new THREE.Mesh(new THREE.SphereGeometry(6, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), mat(0x4f7d5c));
        kuppel.position.set(-80, 20, -10); szene.add(kuppel);
        szene.add(kiste(0.25, 9, 0.25, mat(0x8a8f94), -80, 25, -10));
        const fahne = new THREE.Mesh(new THREE.PlaneGeometry(4.5, 3, 14, 1), mat(0xffffff, {
            side: THREE.DoubleSide, map: leinwand(90, 60, (g) => { [['#ffffff', 0], ['#1c57a5', 20], ['#d52b1e', 40]].forEach(([c, y]) => { g.fillStyle = c; g.fillRect(0, y, 90, 20); }); })
        }));
        fahne.position.set(-77.7, 32.4, -10); fahne.userData.einzeln = true; fahne.userData.wort = 'flag'; szene.add(fahne); FAHNEN.push(fahne);

        // Glockenturm Iwan der Große und Kathedralen mit goldenen Kuppeln
        [[P.iwan(), -115, 60], [P.kathedrale(22, 18, 15), -90, 95], [P.kathedrale(18, 16, 13), -138, 92], [P.kathedrale(13, 13, 11), -78, 58]]
            .forEach(([g, x, z]) => { g.position.set(x, 0, z); szene.add(g); });
        // Großer Kremlpalast am Fluss
        const palast = wandKiste(70, 20, 22, fassade(18, 3, '#efe2c4', '#6d8597', false, '#fbf7ef'), fassade(6, 3, '#efe2c4', '#6d8597', false, '#fbf7ef'), '#5d8a6a');
        palast.position.set(-175, 10, 118); szene.add(palast);
    }

    // ---------------- GUM, Museum und Nachbarn ----------------
    // Eine Bucht der GUM-Fassade (9 Einheiten breit, 18 hoch): drei Geschosse mit Bogenfenstern,
    // Gesimse, Pilaster, Rustika im Erdgeschoss. Das Nachtbild zeigt dieselben Fenster erleuchtet.
    function gumTextur(buchten) {
        const male = (nacht) => leinwand(256, 512, (g, w, h) => {
            if (nacht) { g.fillStyle = '#000'; g.fillRect(0, 0, w, h); }
            else {
                g.fillStyle = '#ead8c0'; g.fillRect(0, 0, w, h);
                g.fillStyle = 'rgba(120,88,58,.2)'; for (let y = 356; y < h; y += 20) g.fillRect(0, y, w, 2);     // Rustika
                g.fillStyle = '#dcc5a8'; g.fillRect(0, 0, 16, h); g.fillRect(w - 16, 0, 16, h);                    // Pilaster
                g.fillStyle = 'rgba(255,255,255,.4)'; g.fillRect(3, 0, 3, h); g.fillRect(w - 13, 0, 3, h);
                g.fillStyle = 'rgba(90,60,30,.25)'; g.fillRect(13, 0, 3, h); g.fillRect(w - 3, 0, 3, h);
                [[0, 22], [166, 12], [338, 14]].forEach(([y, d]) => {                                              // Gesimse mit Schatten
                    g.fillStyle = '#f7eede'; g.fillRect(0, y, w, d);
                    g.fillStyle = 'rgba(90,60,30,.38)'; g.fillRect(0, y + d, w, 4);
                });
                g.fillStyle = '#c9ae8e'; for (let x = 3; x < w; x += 12) g.fillRect(x, 27, 6, 7);                  // Zahnschnitt
            }
            const bogen = (x, y, b, hh, glas, licht) => {
                if (nacht) {
                    if (!licht) return;
                    g.fillStyle = licht; g.beginPath(); g.roundRect(x, y, b, hh, [b / 2, b / 2, 0, 0]); g.fill();
                    g.fillStyle = '#000'; g.fillRect(x + b / 2 - 1, y, 3, hh); g.fillRect(x, y + b / 2, b, 3);
                    return;
                }
                g.fillStyle = '#f8f0e4'; g.beginPath(); g.roundRect(x - 6, y - 6, b + 12, hh + 8, [b / 2 + 6, b / 2 + 6, 0, 0]); g.fill();
                g.fillStyle = 'rgba(90,60,30,.3)'; g.beginPath(); g.roundRect(x - 1, y - 1, b + 2, hh + 1, [b / 2 + 1, b / 2 + 1, 0, 0]); g.fill();
                const v = g.createLinearGradient(x, y, x + b, y + hh);
                v.addColorStop(0, '#8fa8ba'); v.addColorStop(0.5, glas); v.addColorStop(1, '#3f5364');
                g.fillStyle = v; g.beginPath(); g.roundRect(x, y, b, hh, [b / 2, b / 2, 0, 0]); g.fill();
                g.fillStyle = '#f1e7d6'; g.fillRect(x + b / 2 - 1, y, 3, hh); g.fillRect(x, y + b / 2, b, 3);      // Sprossen
                g.fillStyle = '#e9dcc6'; g.fillRect(x + b / 2 - 5, y - 9, 10, 9);                                  // Schlussstein
                g.fillStyle = '#f7eede'; g.fillRect(x - 8, y + hh, b + 16, 5);                                     // Fensterbank
            };
            bogen(38, 58, 68, 96, '#6b8396', '#ffdc9c'); bogen(150, 58, 68, 96, '#6b8396', '');
            bogen(38, 204, 68, 120, '#6b8396', ''); bogen(150, 204, 68, 120, '#6b8396', '#ffe6b4');
            bogen(30, 376, 86, 136, '#4d6475', '#ffd487'); bogen(140, 376, 86, 136, '#4d6475', '#ffd487');       // Schaufenster
        });
        const tag = male(false), nacht = male(true);
        [tag, nacht].forEach(t => { t.wrapS = THREE.RepeatWrapping; t.repeat.set(buchten, 1); });
        return leuchtet(mat(0xffffff, { map: tag, emissiveMap: nacht, emissive: 0xffffff }), 1);
    }
    // Lichterketten: warme Punkte, die am Abend die Fassade nachzeichnen
    function lichterkette(punkte, groesse = 0.75) {
        const geo = new THREE.BufferGeometry();
        geo.setAttribute('position', new THREE.Float32BufferAttribute(punkte.flat(), 3));
        const p = new THREE.Points(geo, leuchtet(new THREE.PointsMaterial({
            map: scheinBild(), color: 0xffcf85, size: groesse, sizeAttenuation: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
        }), 1, 0, 'opacity'));
        p.raycast = () => {};      // Lichter fangen keine Klicks ab
        return p;
    }
    function kirchlein(wand, kuppel) {      // kleine Kirche (Kasaner Kathedrale, Kirchen an der Warwarka)
        const g = new THREE.Group();
        g.add(kiste(10, 9, 12, mat(wand)), kiste(10.4, 0.8, 12.4, mat(0xf1ece2), 0, 9, 0));
        g.add(zylinder(2.6, 4, 8, mat(0xf1ece2), 0, 9.8, 0), zwiebel(3, 5.5, mat(kuppel), 0, 13.8, 0));
        g.add(zylinder(0.15, 2.2, 6, gold(), 0, 19.6, 0));
        return g;
    }
    function altbau(w, h, d, wand) {
        const sp = (n) => Math.max(2, Math.round(n / 4));
        return wandKiste(w, h, d, fassade(sp(w), sp(h), wand), fassade(sp(d), sp(h), wand), '#7b6f68');
    }

    // ---------------- Gebäude der Module ----------------
    // Jeder Bauer liefert eine Gruppe mit der Tür bei (0, 0, tiefe/2) und die Maße
    const BAUER = {
        cafe: () => P.portal('КАФЕ', '#1f4e47', true),
        supermarket: () => P.portal('СУПЕРМАРКЕТ', '#3f8f5f', false),
        zhenskaya: (m) => P.portal('ЖЕНСКАЯ ОДЕЖДА', m.farbe || '#9b3d6b', false, { art: 'kleid', farben: [0xc8302a, 0x2b5fa8] }),
        muzhskaya: (m) => P.portal('МУЖСКАЯ ОДЕЖДА', m.farbe || '#2b4a6b', false, { art: 'anzug', farben: [0x4a4f57, 0x2b3f63] }),
        knizhny: (m) => P.portal('КНИГИ', m.farbe || '#7a3b2e', false, null, 'buch'),
        zoomagazin: (m) => P.portal('ЗООМАГАЗИН', m.farbe || '#2f7f86', false, null, 'zoo'),
        bank: (m) => P.portal('БАНК', m.farbe || '#2f6b4f', false, null, 'bank'),
        dom() {
            const g = new THREE.Group();
            g.add(wandKiste(22, 12, 16, fassade(5, 3, '#efe4cf', '#9fcde3', true), fassade(4, 3, '#efe4cf'), '#3e4855'));
            const dach = giebeldach(24, 7, 17, 0x3e4855); dach.position.y = 12; g.add(dach);
            g.add(kiste(1.6, 4, 1.6, mat(0x8a5a44), 6, 14, -2));                       // Schornstein
            g.add(kiste(9, 4.5, 10, mat(0xe9dcc2), 15.5, 0, 3), kiste(9.4, 0.4, 10.4, mat(0x3e4855), 15.5, 4.5, 3));
            g.add(kiste(6, 3.4, 0.2, mat(0xc9bda6), 15.5, 0, 8.05));                  // Garagentor
            const pool = new THREE.Mesh(new THREE.PlaneGeometry(9, 5), mat(0x4fb3e0));
            pool.rotation.x = -Math.PI / 2; pool.position.set(-17, 0.2, 2); g.add(pool);
            g.add(kiste(10, 0.15, 6, mat(0xcdbfa6), -17, 0, 2));
            return { g, breite: 22, tiefe: 16, hoehe: 19, extra: [{ x: 15.5, z: 3, w: 9, d: 10 }, { x: -17, z: 2, w: 10, d: 6 }] };
        },
        shkola() {
            const g = new THREE.Group();
            g.add(wandKiste(40, 12, 14, fassade(10, 2, '#f0c9a0', '#9fcde3', true), fassade(4, 2, '#f0c9a0'), '#a0523a'));
            g.add(kiste(10, 18, 10, mat(0xf0c9a0), 0, 0, 0));
            const dach = giebeldach(12, 5, 12, 0xa0523a); dach.position.y = 18; g.add(dach);
            const uhr = new THREE.Mesh(new THREE.CircleGeometry(2, 32), mat(0xffffff, { map: leinwand(128, 128, (c) => {
                c.fillStyle = '#fbf7ef'; c.beginPath(); c.arc(64, 64, 60, 0, 7); c.fill();
                c.lineWidth = 8; c.strokeStyle = '#a0523a'; c.stroke();
                c.lineCap = 'round'; c.strokeStyle = '#2a2a2a'; c.lineWidth = 7;
                c.beginPath(); c.moveTo(64, 64); c.lineTo(64, 24); c.moveTo(64, 64); c.lineTo(92, 74); c.stroke();
            }) }));
            uhr.position.set(0, 15, 5.02); g.add(uhr);
            const s = schild('ШКОЛА', 9, 1.8, '#1f4e47', '#e8c879'); s.position.set(0, 10.5, 7.02); g.add(s);
            for (let i = -1; i <= 1; i += 2) g.add(kiste(14, 1.2, 0.2, mat(0x3f8f5f), i * 13, 0, 12));   // Zaun
            return { g, breite: 40, tiefe: 14, hoehe: 23 };
        },
        politsiya() {    // gelbes Amtshaus mit weißen Pilastern, blaues Schild, Wappentafel, Streifenwagen
            const g = new THREE.Group(), weiss = mat(0xf6f1e4), blau = mat(0x1f4f8f);
            g.add(wandKiste(26, 12, 14, fassade(7, 2, '#ecc873', '#8fb6cc', true, '#f6f1e4'), fassade(4, 2, '#ecc873', '#8fb6cc', false, '#f6f1e4'), '#55616b'));
            [-12.4, -5.6, 5.6, 12.4].forEach(x => g.add(kiste(0.9, 12, 0.4, weiss, x, 0, 7.1)));
            g.add(kiste(27, 0.7, 15, weiss, 0, 11.8, 0), kiste(5.4, 0.35, 2.6, blau, 0, 4.7, 8.2));
            const s = schild('ПОЛИЦИЯ', 9, 1.7, '#1f4f8f', '#ffffff'); s.position.set(0, 6.6, 7.34); g.add(s); strahlt(s.material, 0.85);
            const auto = new THREE.Group();                                             // Streifenwagen: weiß mit blauem Streifen
            auto.add(kiste(2, 0.75, 4.6, weiss, 0, 0.4, 0), kiste(1.8, 0.65, 2.3, mat(0x33424f), 0, 1.15, -0.2), kiste(2.04, 0.22, 4.62, blau, 0, 0.72, 0), kiste(1.1, 0.18, 0.35, blau, 0, 1.8, -0.2));
            [[-0.9, 1.45], [0.9, 1.45], [-0.9, -1.45], [0.9, -1.45]].forEach(([x, z]) => { const r = zylinder(0.38, 0.24, 14, mat(0x23262a)); r.rotation.z = Math.PI / 2; r.position.set(x, 0.38, z); auto.add(r); });
            auto.position.set(8.6, 0, 11); auto.rotation.y = Math.PI / 2; g.add(auto);
            return { g, breite: 26, tiefe: 14, hoehe: 12.5, extra: [{ x: 8.6, z: 11, w: 4.8, d: 2.4 }] };
        },
        poliklinika() {  // heller Bau mit grünem Band und Kreuz, Vordach, Rettungswagen
            const g = new THREE.Group(), weiss = mat(0xf7f7f2), gruen = mat(0x2f8f7a), rot = mat(0xc8302a);
            g.add(wandKiste(30, 13, 14, fassade(8, 3, '#e6eeea', '#9fcde3', true, '#ffffff'), fassade(4, 3, '#e6eeea', '#9fcde3', false, '#ffffff'), '#5f7772'));
            g.add(kiste(30.3, 0.8, 14.3, gruen, 0, 12.4, 0), kiste(8, 0.35, 3, gruen, 0, 4.4, 8.4), kiste(0.3, 4.4, 0.3, weiss, -3.7, 0, 9.6), kiste(0.3, 4.4, 0.3, weiss, 3.7, 0, 9.6));
            const s = schild('ПОЛИКЛИНИКА', 11, 1.7, '#2f8f7a', '#ffffff'); s.position.set(0, 6.1, 7.1); g.add(s); strahlt(s.material, 0.85);
            g.add(kiste(0.9, 2.8, 0.3, gruen, -11.5, 8.4, 7.15), kiste(2.8, 0.9, 0.3, gruen, -11.5, 9.35, 7.15));
            const auto = new THREE.Group();                                             // Rettungswagen
            auto.add(kiste(2.2, 2, 4.2, weiss, 0, 0.45, -0.6), kiste(2.1, 1.1, 1.3, weiss, 0, 0.45, 2.1), kiste(1.9, 0.7, 0.9, mat(0x33424f), 0, 1.5, 1.7), kiste(2.24, 0.28, 5.4, rot, 0, 1.0, 0.03), kiste(1.2, 0.2, 0.35, mat(0x2b5fc8), 0, 2.45, 1.1));
            [[-1, 1.8], [1, 1.8], [-1, -1.7], [1, -1.7]].forEach(([x, z]) => { const r = zylinder(0.42, 0.26, 14, mat(0x23262a)); r.rotation.z = Math.PI / 2; r.position.set(x, 0.42, z); auto.add(r); });
            auto.position.set(10, 0, 11.4); auto.rotation.y = Math.PI / 2; g.add(auto);
            return { g, breite: 30, tiefe: 14, hoehe: 13.5, extra: [{ x: 10, z: 11.4, w: 5.8, d: 2.6 }] };
        },
        gostinitsa() {   // Hotel „Снежная сова“: taubenblaues Altmoskauer Haus, rotes Vordach mit Läufer, Eule im Rundschild, Taxi
            const g = new THREE.Group(), weiss = mat(0xf6f1e4), rot = mat(0x9c2f36), gruen = mat(0x3f6b57), schwarz = mat(0x23262a);
            g.add(wandKiste(28, 16, 14, fassade(8, 4, '#a9c0cf', '#dbe9ee', true, '#ffffff'), fassade(4, 4, '#a9c0cf', '#dbe9ee', false, '#ffffff'), '#4a5a66'));
            [-13.4, -7, 7, 13.4].forEach(x => g.add(kiste(0.9, 16, 0.4, weiss, x, 0, 7.1)));
            g.add(kiste(28.4, 0.35, 14.5, weiss, 0, 4.0, 0), kiste(29.2, 0.8, 15.2, weiss, 0, 15.8, 0), kiste(25, 1.8, 11, mat(0x4a5a66), 0, 16.6, 0));
            g.add(kiste(7.6, 0.4, 4, rot, 0, 4.4, 9), kiste(7.8, 0.14, 4.2, gold(), 0, 4.3, 9), kiste(3.2, 0.06, 6, rot, 0, 0.02, 10));          // Vordach, Läufer
            [-3.4, 3.4].forEach(x => {
                g.add(zylinder(0.13, 4.3, 10, gold(), x, 0, 10.6), zylinder(0.55, 0.8, 12, weiss, x * 1.5, 0, 8.6, 0.65), kegel(0.75, 2.6, 10, gruen, x * 1.5, 0.8, 8.6));
            });
            const s = schild('СНЕЖНАЯ СОВА', 12, 1.8, '#24384a', '#f5e3b0'); s.position.set(0, 6.3, 7.34); g.add(s);
            const s2 = schild('ГОСТИНИЦА', 7, 1.1, '#9c2f36', '#ffffff'); s2.position.set(0, 4.95, 11.2); g.add(s2);
            const eule = new THREE.Mesh(new THREE.CircleGeometry(1.7, 28), mat(0xffffff, { map: leinwand(128, 128, (c, w, h) => {
                c.fillStyle = '#24384a'; c.fillRect(0, 0, w, h);
                c.strokeStyle = '#d9a93a'; c.lineWidth = 6; c.beginPath(); c.arc(64, 64, 59, 0, 7); c.stroke();
                c.fillStyle = '#f7f7f2'; c.beginPath(); c.ellipse(64, 76, 28, 36, 0, 0, 7); c.fill(); c.beginPath(); c.arc(64, 46, 27, 0, 7); c.fill();
                c.fillStyle = '#c3ccd2'; for (let r = 0; r < 4; r++) for (let i = -2; i <= 2; i++) c.fillRect(62 + i * 9 + (r % 2) * 4, 76 + r * 8, 4, 3);
                [52, 76].forEach(x => { c.fillStyle = '#f2b632'; c.beginPath(); c.arc(x, 45, 8, 0, 7); c.fill(); c.fillStyle = '#1b1d21'; c.beginPath(); c.arc(x, 45, 4, 0, 7); c.fill(); });
                c.fillStyle = '#3a3f45'; c.beginPath(); c.moveTo(60, 52); c.lineTo(68, 52); c.lineTo(64, 61); c.fill();
            }) }));
            eule.position.set(0, 9.6, 7.4); g.add(eule);
            [s, s2, eule].forEach(x => strahlt(x.material, 0.85));      // abends beleuchtet
            const auto = new THREE.Group(), gelb = mat(0xf2c230);                       // Taxi
            auto.add(kiste(2, 0.75, 4.6, gelb, 0, 0.4, 0), kiste(1.8, 0.65, 2.3, mat(0x33424f), 0, 1.15, -0.2), kiste(1.84, 0.1, 2.34, gelb, 0, 1.78, -0.2), kiste(0.9, 0.26, 0.35, weiss, 0, 1.88, -0.2));
            [[-0.9, 1.45], [0.9, 1.45], [-0.9, -1.45], [0.9, -1.45]].forEach(([x, z]) => { const r = zylinder(0.38, 0.24, 14, schwarz); r.rotation.z = Math.PI / 2; r.position.set(x, 0.38, z); auto.add(r); });
            auto.position.set(9.4, 0, 11.4); auto.rotation.y = Math.PI / 2; g.add(auto);
            return { g, breite: 28, tiefe: 14, hoehe: 18.4, extra: [{ x: 9.4, z: 11.4, w: 4.8, d: 2.4 }] };
        },
        bolshoi() {      // Bolschoi-Theater: heller Säulenbau, acht Säulen, Giebel mit der Quadriga Apolls
            const g = new THREE.Group(), weiss = mat(0xf7f2e4), stein = mat(0xd8ceb8), bronze = mat(0x4a5a48);
            const creme = '#ecd9b0';
            g.add(wandKiste(34, 17, 14, fassade(7, 4, creme, '#8aa9bd', true, '#ffffff'), fassade(4, 4, creme, '#8aa9bd', false, '#ffffff'), '#7a7468'));
            g.add(kiste(34.6, 0.8, 14.6, weiss, 0, 16.7, 0), kiste(22, 5, 12, mat(0xecd9b0), 0, 17.5, -0.5), kiste(22.8, 0.7, 12.8, weiss, 0, 22.3, -0.5));
            [[1.0, 0, 13.6], [0.5, 0.35, 12.4], [0.1, 0.65, 11.2]].forEach(([, y, z]) => g.add(kiste(27, 0.36, 2.2, stein, 0, y, z - 1.6)));  // Freitreppe
            for (let i = 0; i < 8; i++) {                                                   // acht Säulen
                const x = -10.5 + i * 3;
                g.add(zylinder(0.72, 11.2, 14, weiss, x, 1.0, 9.4, 0.62), kiste(1.8, 0.45, 1.8, stein, x, 0.9, 9.4), kiste(1.7, 0.6, 1.7, stein, x, 12.2, 9.4));
            }
            g.add(kiste(25, 1.7, 4.2, weiss, 0, 12.8, 8.6));                              // Gebälk
            const giebel = (breite, hoch, tief, material, y, z) => {
                const f = new THREE.Shape(); f.moveTo(-breite / 2, 0); f.lineTo(breite / 2, 0); f.lineTo(0, hoch); f.closePath();
                const m = new THREE.Mesh(new THREE.ExtrudeGeometry(f, { depth: tief, bevelEnabled: false }), material);
                m.position.set(0, y, z - tief / 2); m.castShadow = true; return m;
            };
            g.add(giebel(25.6, 4.4, 4.4, weiss, 14.5, 8.6), giebel(21, 3.1, 0.2, stein, 14.85, 10.86));
            // Quadriga: vier Pferde vor dem Wagen, darin Apoll mit der Lyra
            const q = new THREE.Group();
            q.add(kiste(9.6, 0.8, 2.6, stein, 0, 0, -0.2));
            const rund = (r, x, y, z, sx = 1, sy = 1, sz = 1) => {
                const m = new THREE.Mesh(new THREE.SphereGeometry(r, 10, 8), bronze);
                m.position.set(x, y, z); m.scale.set(sx, sy, sz); m.castShadow = true; return m;
            };
            [-3.45, -1.25, 1.25, 3.45].forEach(x => {
                const p = new THREE.Group();                                   // ein steigendes Pferd
                p.add(rund(0.62, 0, 2.4, 0.3, 1, 1.05, 1.65));                  // Leib
                p.add(rund(0.52, 0, 2.6, 1.0, 1, 1.15, 1));                     // Brust
                const hals = zylinder(0.36, 1.5, 8, bronze, 0, 2.7, 1.1, 0.22); hals.rotation.x = 0.4; p.add(hals);
                p.add(rund(0.3, 0, 4.25, 1.85, 0.95, 1, 1.7));                  // Kopf
                [-0.14, 0.14].forEach(d => p.add(kegel(0.09, 0.4, 5, bronze, d, 4.45, 1.6)));
                [-0.3, 0.3].forEach(d => {
                    p.add(zylinder(0.11, 1.6, 6, bronze, d, 0.8, -0.4, 0.17));
                    const vorn = zylinder(0.09, 1.35, 6, bronze, d, 1.3 + (d > 0) * 0.5, 1.55 + (d > 0) * 0.2, 0.15);
                    vorn.rotation.x = -0.6 - (d > 0) * 0.5; p.add(vorn);
                });
                p.position.x = x; p.rotation.y = x * 0.11; q.add(p);              // die äußeren wenden sich nach außen
            });
            q.add(kiste(2.6, 1.3, 0.9, bronze, 0, 1.6, -1.2), zylinder(0.55, 2.4, 10, bronze, 0, 2.6, -1.3, 0.26), rund(0.38, 0, 5.4, -1.3));
            const lyra = new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.11, 8, 16, Math.PI), gold()); lyra.rotation.z = Math.PI; lyra.position.set(0.95, 4.9, -1.0); q.add(lyra);
            [-1.25, 1.25].forEach(x => { const r = new THREE.Mesh(new THREE.TorusGeometry(0.75, 0.13, 8, 20), bronze); r.rotation.y = Math.PI / 2; r.position.set(x, 1.55, -1.2); q.add(r); });
            q.position.set(0, 19.0, 9.2); g.add(q);
            g.add(kiste(10, 1.2, 3, weiss, 0, 17.9, 9.0));
            const s = schild('БОЛЬШОЙ ТЕАТР', 15, 1.5, '#f7f2e4', '#6e1a20'); s.position.set(0, 13.65, 10.75); g.add(s); strahlt(s.material, 0.9);
            [-9, -3, 3, 9].forEach(x => g.add(kiste(2.2, 3.6, 0.2, mat(0x5e3920), x, 1.0, 7.1)));   // Türen
            return { g, breite: 34, tiefe: 14, hoehe: 24.5, schildY: 31.5, extra: [{ x: 0, z: 10.4, w: 27, d: 5 }] };
        },
        vysotka() {      // Hauptgebäude der Lomonossow-Universität: gestuft, Spitze mit Stern
            const g = new THREE.Group();
            const sand = '#e2d3b5', glas = '#5f7a8c', rahmen = '#f3ebdc', hell = mat(0xe2d3b5);
            const block = (w, h, d, y, x = 0) => {
                const m = wandKiste(w, h, d, fassade(Math.round(w / 3), Math.round(h / 3.4), sand, glas, false, rahmen),
                    fassade(Math.round(d / 3), Math.round(h / 3.4), sand, glas, false, rahmen), '#b9a888');
                m.position.set(x, y + h / 2, 0); return m;
            };
            g.add(block(36, 62, 28, 0), block(28, 16, 22, 62), block(20, 12, 16, 78), block(12, 10, 11, 90));
            g.add(kegel(4.2, 32, 8, gold(), 0, 100, 0));
            const st = stern(2.6, 0xe6c04a, 0x5a4000); st.position.y = 135; g.add(st); g.userData.stern = st;
            uhren(g, 70, 11.02, 3.6);
            [-1, 1].forEach(sx => {
                g.add(block(40, 34, 20, 0, sx * 38), block(14, 48, 14, 0, sx * 62), block(9, 8, 9, 48, sx * 62));
                g.add(kegel(2.4, 12, 8, gold(), sx * 62, 56, 0));
                [-1, 1].forEach(sz => g.add(kiste(2, 6, 2, hell, sx * 16, 62, sz * 12), kegel(1, 3, 4, gold(), sx * 16, 68, sz * 12)));
            });
            // Säulenportal mit Treppe
            for (let i = -2.5; i <= 2.5; i++) g.add(zylinder(0.8, 14, 12, mat(0xf3ebdc), i * 3, 0.6, 16.5));
            g.add(kiste(20, 0.6, 8, mat(0xcfc6b4), 0, 0, 16), kiste(19, 2.4, 5, hell, 0, 14.6, 15.5), kiste(8, 9, 0.3, mat(0x5e3920), 0, 0, 14.1));
            const s = schild('МГУ', 8, 1.8, '#7c5ea8', '#ffffff'); s.position.set(0, 15.8, 18.02); g.add(s);
            return {
                g, breite: 36, tiefe: 36, hoehe: 136, schildY: 26, schildBreite: 18, schildVorn: true,
                extra: [{ x: -38, z: 0, w: 40, d: 20 }, { x: 38, z: 0, w: 40, d: 20 }, { x: -62, z: 0, w: 14, d: 14 }, { x: 62, z: 0, w: 14, d: 14 }],
            };
        },
    };
    function standardHaus(m) {
        const g = new THREE.Group();
        const c = m.farbe || '#c8553d';
        g.add(wandKiste(18, 10, 14, fassade(4, 2, '#efe4cf', '#9fcde3', true), fassade(3, 2, '#efe4cf'), c));
        const s = schild(m.titel.ru.replace(/́/g, '').toUpperCase(), 10, 1.8, c, '#ffffff'); s.position.set(0, 8.5, 7.02); g.add(s);
        return { g, breite: 18, tiefe: 14, hoehe: 10 };
    }
    function metroEingang() {     // Treppe nach unten, Pylon mit rotem М
        const g = new THREE.Group();
        const granit = mat(0x8d8a86);
        g.add(kiste(10.6, 1.1, 0.8, granit, 0, 0, -5.6), kiste(0.8, 1.1, 12, granit, -5, 0, 0), kiste(0.8, 1.1, 12, granit, 5, 0, 0));
        const treppe = new THREE.Mesh(new THREE.PlaneGeometry(9.2, 11), mat(0xffffff, {
            map: leinwand(128, 160, (c, w, h) => {
                const v = c.createLinearGradient(0, 0, 0, h); v.addColorStop(0, '#1b1d21'); v.addColorStop(1, '#6d6a66');
                c.fillStyle = v; c.fillRect(0, 0, w, h);
                c.fillStyle = 'rgba(255,255,255,.22)'; for (let y = 6; y < h; y += 10) c.fillRect(0, y, w, 2);
            }),
        }));
        treppe.rotation.x = -Math.PI / 2; treppe.position.set(0, 0.12, 0); g.add(treppe);
        const m = leinwand(256, 256, (c, w) => {
            c.fillStyle = '#ffffff'; c.beginPath(); c.arc(w / 2, w / 2, 124, 0, 7); c.fill();
            // Der Deckel des Zylinders liegt um 90° gedreht – das М daher gegengedreht zeichnen
            c.translate(w / 2, w / 2); c.rotate(-Math.PI / 2);
            c.fillStyle = '#d52b1e'; c.font = '900 190px "Arial Black", Arial, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle';
            c.fillText('М', 0, 12);
        });
        // Hoher Mast mit leuchtendem М: ragt über das Historische Museum und ist vom Roten Platz aus zu sehen
        const leuchtM = mat(0xffffff, { map: m, emissive: 0x555555 });
        const zeichen = new THREE.Mesh(new THREE.CylinderGeometry(3.6, 3.6, 0.6, 48), [mat(0xd52b1e, { emissive: 0x4a0a05 }), leuchtM, leuchtM]);
        // Der Mast steht seitlich, so dass das М vom Platz aus zwischen Museumstürmen und Tor hindurch zu sehen ist
        zeichen.rotation.x = Math.PI / 2; zeichen.position.set(16, 52, 2); g.add(zeichen);
        g.add(kiste(1, 48.4, 1, mat(0x5a5f66), 16, 0, 2), kiste(2.2, 1.2, 2.2, mat(0x5a5f66), 16, 0, 2));
        // kleines М in Augenhöhe direkt am Eingang
        const kleinM = new THREE.Mesh(new THREE.CylinderGeometry(1.4, 1.4, 0.3, 32), [mat(0xd52b1e), leuchtM, leuchtM]);
        kleinM.rotation.x = Math.PI / 2; kleinM.position.set(7.6, 6.5, 4.5); g.add(kleinM);
        g.add(kiste(0.4, 5.1, 0.4, mat(0x5a5f66), 7.6, 0, 4.3));
        // Großes Schild über dem Eingang: МЕТРО und der Stationsname, vorn und hinten lesbar
        const tafel = leinwand(1024, 256, (c, w, h) => {
            c.fillStyle = '#fbf7ef'; c.fillRect(0, 0, w, h);
            c.fillStyle = '#d52b1e'; c.fillRect(0, 0, w, 14); c.fillRect(0, h - 14, w, 14);
            c.beginPath(); c.arc(128, h / 2, 92, 0, 7); c.fill();
            c.fillStyle = '#fff'; c.font = '900 130px "Arial Black", Arial, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle';
            c.fillText('М', 128, h / 2 + 8);
            c.fillStyle = '#d52b1e'; c.font = '900 104px "Arial Black", Arial, sans-serif'; c.textAlign = 'left';
            c.fillText('МЕТРО', 256, 92, 720);
            c.fillStyle = '#1f2a44'; c.font = '700 64px "PT Serif", Georgia, serif';
            c.fillText('«Охотный Ряд»', 260, 190, 720);
        });
        const tafelMat = mat(0xffffff, { map: tafel, emissive: 0x3a3a3a }), rahmen = mat(0xd52b1e);
        const brett = new THREE.Mesh(new THREE.BoxGeometry(14, 3.5, 0.4), [rahmen, rahmen, rahmen, rahmen, tafelMat, tafelMat]);
        brett.position.set(0, 7.2, -5.6); brett.castShadow = true; g.add(brett);
        g.add(kiste(0.5, 9, 0.5, mat(0x5a5f66), -7.25, 0, -5.6), kiste(0.5, 9, 0.5, mat(0x5a5f66), 7.25, 0, -5.6));
        g.add(kiste(14.8, 0.35, 1.2, mat(0x5a5f66), 0, 9, -5.6));      // Dachleiste
        return { g, breite: 15.5, tiefe: 12, hoehe: 9, schildY: 16, extra: [{ x: 16, z: 2, w: 2.2, d: 2.2 }, { x: 7.6, z: 4.3, w: 0.5, d: 0.5 }] };
    }

    // Mausoleum, Figuren, Basilius, GUM-Schmuck und die übrigen Bauten am Platz: stadt3d_platz.js
    function boot() {
        const g = new THREE.Group();
        g.add(kiste(3.2, 0.9, 11, mat(0xf4f1ea), 0, -0.5, 0), kiste(3.3, 0.25, 11.1, mat(0x2b5fa8), 0, 0.15, 0));
        g.add(kiste(2.5, 1.1, 5.5, mat(0xbfe0ee), 0, 0.4, -0.5), kiste(2.7, 0.2, 6, mat(0xf4f1ea), 0, 1.5, -0.5));
        return g;
    }

    // ---------------- Start ----------------
    G.zeigeStadt3D = async function () {
        if (beenden) beenden();
        if (G.verlasseModul) G.verlasseModul();
        G.herkunft = '3d';
        G.ansicht('stadt3d');
        const inhalt = document.getElementById('inhalt');
        inhalt.innerHTML = `
          <section class="stadt3d" id="stadt3d">
            <div class="s3-laden" id="s3-laden"><span class="s3-kran">🏗️</span><span>Moskau wird gebaut …</span></div>
            <div class="s3-ort" id="s3-ort"><span class="ru"></span><span class="de"></span></div>
            <div class="s3-knoepfe">
              <button class="s3-knopf" id="s3-zeit-knopf" title="Abendstimmung ein/aus">🌙 Abend</button>
              <button class="s3-knopf" id="s3-hilfe-knopf" title="Steuerung">?</button>
            </div>
            <div class="s3-hilfe" id="s3-hilfe">
              <strong>So bewegst du dich</strong>
              <span><kbd>W</kbd> <kbd>↑</kbd> vorwärts · <kbd>S</kbd> <kbd>↓</kbd> rückwärts</span>
              <span><kbd>A</kbd> <kbd>D</kbd> <kbd>←</kbd> <kbd>→</kbd> drehen · <kbd>Shift</kbd> rennen</span>
              <span>Maus ziehen: umschauen (nach unten ziehen = hochschauen) · Mausrad: näher/weiter</span>
              <span><strong>Hineingehen:</strong> aufs Haus klicken, durch die Tür laufen oder <kbd>Enter</kbd></span>
              <span><strong>Wörter:</strong> alles antippen – Turm, Uhr, Kuppel, Pflaster, Tauben …</span>
              <span>Café, Supermarkt, Damen- und Herrenmode sind im GUM · 🚇 Metro zu Bahnhof und Flughafen · 🎞️ Geschichtskino im Mausoleum</span>
              <span class="klein">Goldene Ringe zeigen die Türen. · 🌙 oben rechts: der Platz am Abend, mit Lichtern.</span>
            </div>
            <div class="s3-tuer" id="s3-tuer" hidden></div>
            <div class="s3-wort" id="s3-wort" hidden></div>
            <div class="s3-steuer" aria-label="Steuerung">
              <button data-taste="vor">▲</button><button data-taste="links">◀</button><button data-taste="zurueck">▼</button><button data-taste="rechts">▶</button>
            </div>
            <canvas class="s3-karte" id="s3-karte" width="168" height="288"></canvas>
          </section>`;
        const buehne = document.getElementById('stadt3d');
        const kopf = document.querySelector('.kopf');
        buehne.style.top = kopf.getBoundingClientRect().bottom + 'px';

        try {
            THREE = THREE || await import('/static/vendor/three.module.min.js');
            await Promise.all([document.fonts.load('700 70px "PT Serif"'), document.fonts.load('600 32px Manrope')]).catch(() => {});
        } catch (e) {
            document.getElementById('s3-laden').innerHTML = `<span>3D konnte nicht starten: ${G.esc(e.message || e)}</span>`;
            return;
        }
        if (!document.getElementById('stadt3d')) return;     // inzwischen weggeklickt
        baueStadt(buehne);
    };

    function baueStadt(buehne) {
        const st = G.stand.stadt3d = G.stand.stadt3d || {};
        const renderer = new THREE.WebGLRenderer({ antialias: true });
        renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
        renderer.shadowMap.enabled = true;
        renderer.shadowMap.type = THREE.PCFSoftShadowMap;
        buehne.prepend(renderer.domElement);

        NACHT = []; FAHNEN = []; zifferblatt = null; bilder = {};
        P = G.platzBau(THREE, { mat, kiste, zylinder, stern, leinwand, leuchtet, strahlt, gold, lichthof, uhren, ziegelBild, schuppenMat, schild, lichterkette });

        const szene = new THREE.Scene();
        szene.background = farbe('#bfe3f2');
        szene.fog = new THREE.Fog('#d7ecf4', 190, 720);
        const kamera = new THREE.PerspectiveCamera(60, 1, 0.5, 1500);

        const himmelslicht = new THREE.HemisphereLight(0xffffff, 0x8aa070, 1.6);
        szene.add(himmelslicht);
        const sonne = new THREE.DirectionalLight(0xfff2d6, 2.2);
        sonne.castShadow = true;
        sonne.shadow.mapSize.set(2048, 2048);
        sonne.shadow.bias = -0.0004; sonne.shadow.normalBias = 0.4;
        Object.assign(sonne.shadow.camera, { left: -70, right: 70, top: 70, bottom: -70, near: 1, far: 300 });
        szene.add(sonne, sonne.target);
        // Das Himmelslicht ist nach Nordwesten gekippt: So liegen GUM und die Nordseite von Basilius nicht im Dunkeln.
        // (Eine zweite Lampe sähe ähnlich aus, kostete aber für jeden Bildpunkt Rechenzeit.)
        himmelslicht.position.set(-0.75, 1, -0.8);

        // Himmel: Kuppel mit Farbverlauf vom Horizont zum Zenit und Sonnenschein; wandert mit der Kamera
        // Die Farbe wird je Eckpunkt gerechnet (nicht je Bildpunkt) – das genügt für den weichen Verlauf und ist billig.
        const himmel = new THREE.Mesh(new THREE.SphereGeometry(1200, 48, 40), new THREE.ShaderMaterial({
            side: THREE.BackSide, depthWrite: false, fog: false,
            uniforms: { oben: { value: farbe(0) }, horizont: { value: farbe(0) }, glut: { value: farbe(0) }, sonne: { value: new THREE.Vector3(0, 1, 0) }, abend: { value: 0 } },
            vertexShader: `uniform vec3 oben, horizont, glut, sonne; uniform float abend; varying vec3 c;
                void main() {
                    vec3 d = normalize(position);
                    c = mix(horizont, oben, pow(clamp(d.y, 0.0, 1.0), mix(0.5, 0.42, abend)));
                    float s = max(dot(d, sonne), 0.0);
                    float tief = 1.0 - smoothstep(0.0, 0.45, d.y);                      // Abendrot nur nahe am Horizont
                    c += glut * pow(s, mix(10.0, 3.0, abend)) * mix(0.22, 0.85 * tief, abend);
                    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
                }`,
            fragmentShader: `varying vec3 c;
                void main() {
                    gl_FragColor = vec4(c, 1.0);
                    #include <colorspace_fragment>
                }`,
        }));
        himmel.raycast = () => {};
        himmel.renderOrder = 1;      // nach den Häusern zeichnen: so wird nur der sichtbare Himmel berechnet
        szene.add(himmel);
        // Die untergehende Sonne im Westen, hinter den Kremltürmen (nur am Abend zu sehen)
        const abendsonne = new THREE.Sprite(new THREE.SpriteMaterial({ map: scheinBild(), color: 0xffb060, transparent: true, opacity: 0, depthWrite: false, fog: false, blending: THREE.AdditiveBlending }));
        abendsonne.scale.set(190, 190, 1); abendsonne.position.set(-1000, 60, 200);
        himmel.add(abendsonne);
        // Sterne, die am Abend erscheinen
        const gestirne = new THREE.Points(new THREE.BufferGeometry(), new THREE.PointsMaterial({ color: 0xffffff, size: 1.8, sizeAttenuation: false, transparent: true, opacity: 0, fog: false, depthWrite: false }));
        {
            const p = [];
            for (let i = 0; i < 700; i++) {
                const w = Math.random() * Math.PI * 2, y = 0.12 + Math.random() * 0.88, q = Math.sqrt(1 - y * y);
                p.push(Math.sin(w) * q * 1100, y * 1100, Math.cos(w) * q * 1100);
            }
            gestirne.geometry.setAttribute('position', new THREE.Float32BufferAttribute(p, 3));
        }
        gestirne.raycast = () => {}; gestirne.frustumCulled = false;
        szene.add(gestirne);
        // Strahler, die am Abend Türme und Kathedrale von unten anleuchten (am Tag aus)
        const strahler = [];
        function strahlerAuf(x, z, zx, zy, zz, staerke, winkel = 0.6) {
            const l = new THREE.SpotLight(0xffe0bc, 0, 0, winkel, 0.8, 1.3);
            l.position.set(x, 0.6, z); l.target.position.set(zx, zy, zz); l.userData.nacht = staerke;
            szene.add(l, l.target); strahler.push(l);
        }

        const hindernisse = [], sterne = [], kleinZonen = [];
        const zone = (wort, x, z, r, y1, y2) => kleinZonen.push([wort, [x - r, x + r, y1, y2, z - r, z + r]]);
        // Boden: Wiese nördlich und südlich der Moskwa, darauf Pflaster
        const wiese = mat(0x8fbf6a);
        [[-700, FLUSS.z[0]], [FLUSS.z[1], 800]].forEach(([z1, z2]) => {
            const b = new THREE.Mesh(new THREE.PlaneGeometry(1400, z2 - z1), wiese);
            b.rotation.x = -Math.PI / 2; b.position.set(0, 0, (z1 + z2) / 2); b.receiveShadow = true; szene.add(b);
        });
        const kopfstein = pflaster('#3b3c40', '#5d5e63'), granitPlatten = pflaster('#9b968c', '#b9b3a7', 64), gehweg = pflaster('#a49f95', '#c3bdb1', 48);
        function flaeche(x1, x2, z1, z2, textur, kachel, y) {
            const f = new THREE.Mesh(new THREE.PlaneGeometry(x2 - x1, z2 - z1), mat(0xffffff, { map: wiederholt(textur, (x2 - x1) / kachel, (z2 - z1) / kachel) }));
            f.userData.einzeln = true; f.renderOrder = 0.5;      // Boden nach den Häusern: Verdecktes wird nicht umsonst berechnet
            f.rotation.x = -Math.PI / 2; f.position.set((x1 + x2) / 2, y, (z1 + z2) / 2); f.receiveShadow = true; szene.add(f);
        }
        // Roter Platz und Wassiljewski-Hang: Kopfstein mit gemaltem Relief. Ein zweites, über den ganzen
        // Platz gespanntes Bild (aoMap) dunkelt Flecken und die Ränder an den Mauern ab – im selben Zeichengang.
        {
            let saat = 31;
            const rnd = () => (saat = (saat * 16807) % 2147483647) / 2147483647;
            const flecken = leinwand(256, 1024, (g, w, h) => {
                g.fillStyle = '#d2d2d2'; g.fillRect(0, 0, w, h);
                for (let i = 0; i < 130; i++) {
                    const x = rnd() * w, y = rnd() * h, r = 14 + rnd() * 60, t = i % 3 ? '70,70,70' : '255,255,255';
                    const v = g.createRadialGradient(x, y, 0, x, y, r);
                    v.addColorStop(0, `rgba(${t},.34)`); v.addColorStop(1, `rgba(${t},0)`);
                    g.fillStyle = v; g.fillRect(x - r, y - r, r * 2, r * 2);
                }
                [[0, 30], [w, w - 30]].forEach(([x1, x2]) => {
                    const v = g.createLinearGradient(x1, 0, x2, 0); v.addColorStop(0, 'rgba(30,30,30,.75)'); v.addColorStop(1, 'rgba(30,30,30,0)');
                    g.fillStyle = v; g.fillRect(Math.min(x1, x2), 0, 30, h);
                });
            });
            flecken.colorSpace = THREE.NoColorSpace;
            const f = new THREE.Mesh(new THREE.PlaneGeometry(74, 288), mat(0xffffff, { map: wiederholt(kopfsteinBild(), 74 / 7, 288 / 7), aoMap: flecken, aoMapIntensity: 1 }));
            f.userData.einzeln = true; f.renderOrder = 0.5;
            f.rotation.x = -Math.PI / 2; f.position.set(1, 0.04, 16); f.receiveShadow = true; szene.add(f);
            // Weiße Paradelinien: drei lange Linien längs über den Platz, dazu Querstriche; stellenweise abgetreten
            const abrieb = leinwand(16, 256, (g) => {
                for (let y = 0; y < 256; y += 4) { g.fillStyle = `rgba(228,226,216,${0.2 + rnd() * 0.32})`; g.fillRect(0, y, 16, 4); }
            });
            const linienMat = new THREE.MeshLambertMaterial({ map: abrieb, transparent: true, depthWrite: false });
            const linie = (x, z, breit, lang) => {
                const l = new THREE.Mesh(new THREE.PlaneGeometry(breit, lang), linienMat);
                l.rotation.x = -Math.PI / 2;
                l.position.set(x, 0.07, z); l.receiveShadow = true; l.raycast = () => {}; szene.add(l);
            };
            [-13.8, 1, 15.8].forEach(x => linie(x, -10, 0.38, 188));
            for (let z = -104; z <= 84; z += 23.5) linie(1, z, 29.6, 0.3);
        }
        flaeche(33.2, 38.2, -102, 64, gehweg, 6, 0.06);           // Gehweg vor dem GUM
        flaeche(-160, 175, -235, -128, granitPlatten, 14, 0.03); // Manegeplatz
        flaeche(38, 175, -128, 160, gehweg, 12, 0.03);           // Kitai-Gorod und Warwarka
        flaeche(-250, -36, 146, 160, granitPlatten, 14, 0.03);   // Kremlufer
        flaeche(-160, 175, 200, 212, granitPlatten, 14, 0.03);   // Ufer gegenüber
        flaeche(20, 48, 212, 300, kopfstein, 8, 0.04);           // Große Ordynka
        flaeche(-14, 82, 262, 300, granitPlatten, 14, 0.03);     // Vorplatz der Universität

        // Moskwa mit Ufermauern, Brücke und Ausflugsboot
        const wasserTex = leinwand(128, 128, (g) => {
            g.fillStyle = '#3f7f9f'; g.fillRect(0, 0, 128, 128);
            g.strokeStyle = 'rgba(255,255,255,.18)'; g.lineWidth = 2;
            for (let i = 0; i < 14; i++) { const x = (i * 37) % 128, y = (i * 53) % 128; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 8, y - 4, x + 16, y); g.stroke(); }
        });
        wasserTex.wrapS = wasserTex.wrapT = THREE.RepeatWrapping; wasserTex.repeat.set(60, 2);
        const wasser = new THREE.Mesh(new THREE.PlaneGeometry(1400, FLUSS.z[1] - FLUSS.z[0]), mat(0xffffff, { map: wasserTex }));
        wasser.rotation.x = -Math.PI / 2; wasser.position.set(0, FLUSS.wasser, (FLUSS.z[0] + FLUSS.z[1]) / 2); szene.add(wasser);
        const granit = mat(0x8d8a86);
        FLUSS.z.forEach((z, i) => {
            szene.add(kiste(1400, 3, 1.2, granit, 0, -3, z + (i ? 0.6 : -0.6)));
            [[-700, FLUSS.bruecke[0] - 0.4], [FLUSS.bruecke[1] + 0.4, 700]].forEach(([a, b]) => szene.add(kiste(b - a, 1.1, 0.6, granit, (a + b) / 2, 0, z + (i ? 0.3 : -0.3))));
        });
        const bx = (FLUSS.bruecke[0] + FLUSS.bruecke[1]) / 2, bl = FLUSS.z[1] - FLUSS.z[0] + 6, bm = (FLUSS.z[0] + FLUSS.z[1]) / 2;
        szene.add(kiste(25, 0.8, bl, granit, bx, -0.76, bm));
        [FLUSS.bruecke[0] - 0.4, FLUSS.bruecke[1] + 0.4].forEach(x => szene.add(kiste(0.8, 1.2, bl - 2, granit, x, 0, bm)));
        [172, 188].forEach(z => szene.add(kiste(22, 1.9, 3, granit, bx, -2.7, z)));
        hindernisse.push({ x: (-700 + FLUSS.bruecke[0]) / 2, z: bm, w: 700 + FLUSS.bruecke[0], d: FLUSS.z[1] - FLUSS.z[0] });
        hindernisse.push({ x: (FLUSS.bruecke[1] + 700) / 2, z: bm, w: 700 - FLUSS.bruecke[1], d: FLUSS.z[1] - FLUSS.z[0] });
        const schiff = boot(); schiff.position.set(-300, FLUSS.wasser, 186); schiff.rotation.y = Math.PI / 2; schiff.userData.einzeln = true; schiff.userData.wort = 'teplokhod'; szene.add(schiff);

        // Kreml, Basilius, GUM, Museum, Tor, Kasaner Kathedrale, Minin und Poscharski
        kreml(szene, hindernisse, sterne);
        const bas = P.basilius(); bas.position.set(14, 0, 122); szene.add(bas);
        hindernisse.push({ x: 14, z: 122, w: 32, d: 32 }, { x: -3.6, z: 115, w: 5, d: 5 }, { x: 31.6, z: 127, w: 5, d: 5 });
        hindernisse.push({ x: KREML.ost + 5, z: 88, w: 9.4, d: 13.8 }, { x: KREML.ost + 4, z: -95, w: 7.6, d: 10.8 }, { x: KREML.ost + 2, z: -5, w: 6, d: 9.6 }, { x: KREML.ost, z: KREML.nord, w: 14.4, d: 14.4 }, { x: KREML.ost, z: KREML.sued, w: 14.4, d: 14.4 });      // Türme ragen aus der Mauer
        const kaufhaus = P.gum(gumTextur(18), gumTextur(4), ['cafe', 'supermarket', 'zhenskaya', 'muzhskaya', 'knizhny', 'zoomagazin'].map(id => PLAETZE[id].z + 19)); kaufhaus.position.set(54, 0, -19); szene.add(kaufhaus);
        hindernisse.push({ x: 54, z: -19, w: 32, d: 162 }, { x: 37, z: -19, w: 4, d: 16 });
        const gumName = namensschild('ГУМ', 'Kaufhaus · Café, Supermarkt, Mode, Bücher, Tiere, Bank', '#3f6b4a', 17);
        gumName.position.set(34, 47, -19); szene.add(gumName);
        const mus = P.museum(); mus.position.set(-13, 0, -140); szene.add(mus);
        hindernisse.push({ x: -13, z: -140, w: 40, d: 26 });
        const tor = P.auferstehungstor(); tor.position.set(16, 0, -138); szene.add(tor);
        hindernisse.push({ x: 9.6, z: -138, w: 2, d: 4 }, { x: 16, z: -137.2, w: 2.8, d: 5.4 }, { x: 22.4, z: -138, w: 2, d: 4 });
        const kasan = P.kasaner(); kasan.position.set(29, 0, -122); szene.add(kasan);
        hindernisse.push({ x: 29, z: -122, w: 10, d: 12 });
        [[95, 118, 0xf1ece2, 0xd9a93a], [132, 128, 0xe9c46a, 0x3f6b4a]].forEach(([x, z, w, k]) => {
            const c = kirchlein(w, k); c.position.set(x, 0, z); szene.add(c); hindernisse.push({ x, z, w: 10, d: 12 });
        });
        // Denkmal für Minin und Poscharski: Minin steht und weist zum Kreml, Poscharski sitzt mit Schild
        const denkmal = P.mininPoscharski(); denkmal.position.set(14, 0, 97); szene.add(denkmal);
        hindernisse.push({ x: 14, z: 97, w: 6.4, d: 4.8 });

        // Lobnoje Mesto: runde Steintribüne mit Brüstung, Treppe und Gittertor nach Westen
        const LOBNOJE = { x: 33, z: 76 };
        {
            const l = new THREE.Group(), kalk = mat(0xe9e3d6), kalkDunkel = mat(0xcfc7b6);
            l.add(zylinder(6.3, 0.5, 40, kalkDunkel), zylinder(6, 1.1, 40, kalk, 0, 0.5, 0));
            const ring = (innen, aussen, y1, y2, m) => {
                const k = new THREE.Mesh(new THREE.LatheGeometry([[aussen, y1], [aussen, y2], [innen, y2], [innen, y1], [aussen, y1]].map(([a, b]) => new THREE.Vector2(a, b)), 40), m);
                k.castShadow = k.receiveShadow = true; return k;
            };
            l.add(ring(5.3, 6, 1.6, 2.7, kalk), ring(5.2, 6.15, 2.7, 2.95, kalkDunkel));
            l.add(zylinder(1.5, 0.5, 24, kalkDunkel, 0, 1.6, 0), zylinder(1.2, 0.5, 24, kalk, 0, 2.1, 0));      // Podest in der Mitte
            for (let i = 0; i < 4; i++) l.add(kiste(1.1, 0.4 * (4 - i), 3.4, kalk, -6.4 - i * 1.05, 0, 0));      // Stufen
            l.add(kiste(0.5, 3.4, 0.5, kalk, -6.1, 0, -1.9), kiste(0.5, 3.4, 0.5, kalk, -6.1, 0, 1.9), kiste(0.25, 1.5, 3.3, mat(0x2a2d2f), -6.1, 1.6, 0));
            l.position.set(LOBNOJE.x, 0, LOBNOJE.z); szene.add(l);
            hindernisse.push({ x: LOBNOJE.x, z: LOBNOJE.z, w: 12.4, d: 12.4 }, { x: LOBNOJE.x - 8.3, z: LOBNOJE.z, w: 4.4, d: 3.4 });
        }

        // Strahler für den Abend: Basilius, Spasskaja-Turm, Mausoleum, Museum (bewusst nur vier – jeder kostet Rechenzeit)
        strahlerAuf(6, 88, 14, 24, 122, 400, 0.8);
        strahlerAuf(-14, 88, -38, 30, 88, 520, 0.55);
        strahlerAuf(-4, -5, -27, 6, -5, 260, 0.8);
        strahlerAuf(-13, -104, -13, 20, -140, 480, 0.8);

        // Altbauten am Rand: Kitai-Gorod, Manegeplatz, Samoskworetschje
        const PASTELL = ['#e9c46a', '#a8d5ba', '#e8b4a8', '#a9c4dd', '#efe2c4', '#d9a6c4', '#f2d0a4'];
        let n = 0;
        const altbauHin = (x, z, w, h, d) => { const a = altbau(w, h, d, PASTELL[n++ % PASTELL.length]); a.position.x = x; a.position.z = z; szene.add(a); hindernisse.push({ x, z, w, d }); };
        for (let z = -200; z <= 150; z += 30) altbauHin(178, z, 22, 14 + (n % 3) * 4, 26);
        for (let x = -150; x <= 170; x += 32) altbauHin(x, -224, 28, 16 + (n % 4) * 3, 20);
        [[-120, 225], [-86, 228], [-52, 222], [110, 226], [146, 222]].forEach(([x, z]) => altbauHin(x, z, 26, 12 + (n % 3) * 3, 18));

        // Namenstafeln an den historischen Gebäuden (antippen = vorlesen)
        const tafeln = [];
        function tafelAn(x, y, z, blick, ru, de, w = 4) {
            const t = leinwand(1024, 360, (c, cw, ch) => {
                const v = c.createLinearGradient(0, 0, 0, ch); v.addColorStop(0, '#3b342b'); v.addColorStop(1, '#251f19');
                c.fillStyle = v; c.fillRect(0, 0, cw, ch);
                c.strokeStyle = '#c9a24a'; c.lineWidth = 10; c.strokeRect(14, 14, cw - 28, ch - 28);
                c.lineWidth = 3; c.strokeRect(30, 30, cw - 60, ch - 60);
                c.fillStyle = '#e6c56c'; c.textAlign = 'center'; c.textBaseline = 'middle';
                c.font = '700 74px "PT Serif", Georgia, serif'; c.fillText(ru, cw / 2, 140, cw - 100);
                c.fillStyle = '#d8cdb4'; c.font = '600 42px Manrope, "Segoe UI", sans-serif'; c.fillText(de, cw / 2, 250, cw - 100);
            });
            const h = w * 360 / 1024, d = DREH[blick];
            const platte = new THREE.Mesh(new THREE.BoxGeometry(w, h, 0.12), [mat(0x8a6d2e), mat(0x8a6d2e), mat(0x8a6d2e), mat(0x8a6d2e), mat(0xffffff, { map: t, emissive: 0x1a1a1a }), mat(0x8a6d2e)]);
            platte.position.set(x + Math.sin(d) * 0.08, y, z + Math.cos(d) * 0.08); platte.rotation.y = d;
            platte.userData.tafel = { ru, de }; platte.userData.einzeln = true;      // bleibt einzeln anklickbar
            szene.add(platte); tafeln.push(platte);
        }
        tafelAn(3.8, 3, 105.95, 'n', 'Храм Васи́лия Блаже́нного', 'Basilius-Kathedrale · 1555–1561', 5.4);
        tafelAn(14, 2.98, 95.46, 'n', 'Па́мятник Ми́нину и Пожа́рскому', 'Denkmal für Minin und Poscharski · 1818', 3.4);
        tafelAn(LOBNOJE.x, 2.15, LOBNOJE.z - 6.05, 'n', 'Ло́бное ме́сто', 'Lobnoje Mesto · steinerne Tribüne für Bekanntmachungen, 16. Jh.', 3.2);
        tafelAn(37.35, 3.4, -32.5, 'w', 'ГУМ – Гла́вный универса́льный магази́н', 'Kaufhaus GUM · 1893', 5.4);
        szene.add(kiste(5.8, 0.7, 0.7, granit, -21, 0, -125.4)); hindernisse.push({ x: -21, z: -125.4, w: 5.8, d: 0.7 });
        tafelAn(-21, 1.66, -125.2, 's', 'Госуда́рственный истори́ческий музе́й', 'Historisches Museum · eröffnet 1883', 5.4);
        tafelAn(19.4, 7.75, -135.75, 's', 'Воскресе́нские воро́та', 'Auferstehungstor · 1680, wiederaufgebaut 1995', 3.6);
        tafelAn(29, 4.27, -115.9, 's', 'Каза́нский собо́р', 'Kasaner Kathedrale · 1636, wiederaufgebaut 1993', 2.9);
        tafelAn(-31.45, 3.6, 93, 'o', 'Спа́сская ба́шня', 'Erlöserturm · 1491', 2.9);
        tafelAn(-35.95, 4, -84, 'o', 'Нико́льская ба́шня', 'Nikolausturm · 1491', 3.6);
        tafelAn(-35.95, 4, 40, 'o', 'Моско́вский Кремль', 'Moskauer Kreml · Mauer 1485–1495', 4.6);
        tafelAn(-16.75, 1.52, 2.1, 'o', 'Мавзоле́й Ле́нина', 'Lenin-Mausoleum · 1930', 3.2);
        tafelAn(95, 3, 111.95, 'n', 'Це́рковь Варва́ры', 'Kirche der hl. Barbara · 1804', 4.2);
        tafelAn(132, 3, 121.95, 'n', 'Це́рковь Макси́ма Блаже́нного', 'Kirche des hl. Maximus · 1699', 4.6);
        szene.add(kiste(1, 3.6, 1, granit, 20.6, 0, 156.2));
        tafelAn(20.6, 2.4, 155.7, 'n', 'Большо́й Москворе́цкий мост', 'Große Moskwa-Brücke · 1938', 3.4);
        hindernisse.push({ x: 20.6, z: 156.2, w: 1, d: 1 });
        if (G.module.some(m => m.id === 'vysotka')) {
            const u = PLAETZE.vysotka;
            tafelAn(u.x - 12, 3.4, u.z - 14.02, 'n', 'МГУ и́мени Ломоно́сова', 'Lomonossow-Universität · Hauptgebäude 1953', 5.4);
        }

        // Gebäude der Module; Bahnhof und Flughafen erreicht man mit der Metro
        const haeuser = [];
        function stelle(platz, bau, eintrag) {
            const t = DREH[platz.blick];
            verschmelze(bau.g); bau.g.userData.einzeln = true;      // bleibt als Ganzes anklickbar
            bau.g.position.set(platz.x, 0, platz.z); bau.g.rotation.y = t; szene.add(bau.g);
            const [tx, tz] = drehe(0, bau.tiefe / 2 + 1.6, t);
            const tuer = { x: platz.x + tx, z: platz.z + tz };
            const quer = Math.abs(Math.sin(t)) > 0.5;
            hindernisse.push({ x: platz.x, z: platz.z, w: quer ? bau.tiefe : bau.breite, d: quer ? bau.breite : bau.tiefe });
            (bau.extra || []).forEach(e => {
                const [ex, ez] = drehe(e.x, e.z, t);
                hindernisse.push({ x: platz.x + ex, z: platz.z + ez, w: quer ? e.d : e.w, d: quer ? e.w : e.d });
            });
            const ring = new THREE.Mesh(new THREE.RingGeometry(1.3, 1.9, 40), new THREE.MeshBasicMaterial({ color: GELB, transparent: true, opacity: 0.8 }));
            ring.rotation.x = -Math.PI / 2; ring.position.set(tuer.x, 0.2, tuer.z); ring.userData.einzeln = true; szene.add(ring);
            const name = namensschild(eintrag.titel.ru, eintrag.titel.de, eintrag.farbe, bau.schildBreite);
            const ort = bau.schildVorn ? tuer : platz;
            name.position.set(ort.x, bau.schildY ?? bau.hoehe + 6, ort.z); szene.add(name);
            if (bau.g.userData.stern) sterne.push(bau.g.userData.stern);
            haeuser.push({ ...eintrag, tuer, ring, platz, w: quer ? bau.tiefe : bau.breite, d: quer ? bau.breite : bau.tiefe, gruppe: bau.g, name });
        }
        let frei = 0;
        G.module.forEach(m => {
            if (METRO_ZIELE[m.id] || m.in_stadt === false) return;     // in_stadt: false (Zug): kein Haus, kein freier Platz
            const platz = PLAETZE[m.id] || FREIE_PLAETZE[frei++];
            if (!platz) return;
            const bau = (BAUER[m.id] || (() => standardHaus(m)))(m);
            stelle(platz, bau, { m, titel: m.titel, farbe: m.farbe || '#c8553d' });
        });
        const metro = G.module.find(m => m.id === 'metro');
        if (metro) stelle(METRO, metroEingang(), { metro: true, m: metro, titel: { ru: 'метро́', de: 'Metro · Bahnhöfe & Flughafen' }, farbe: '#d52b1e' });
        if (metro) stelle(METRO_UNI, metroEingang(), { metro: true, m: metro, von: 'universitet', titel: { ru: 'метро́ «Университе́т»', de: 'Metro · zum Bolschoi-Theater' }, farbe: '#d52b1e' });
        stelle(MAUSOLEUM, P.mausoleum(), { m: G.module.find(m => m.id === 'mavzoley'), titel: { ru: 'мавзоле́й Ле́нина', de: 'Lenin-Mausoleum · Kino der Geschichte' }, farbe: '#7a2620' });
        Object.entries(PFORTEN).forEach(([id, o]) => {
            const m = G.module.find(x => x.id === id);
            if (!m) return;
            const g = new THREE.Group(); g.add(kiste(2.6, 0.12, 0.7, mat(0x8d8780)));
            stelle(o, { g, breite: 0.1, tiefe: 0.7, hoehe: 0, schildY: 6.2, schildVorn: true, schildBreite: 7.5 }, { m, titel: o.titel, farbe: o.farbe });
        });

        // Brunnen vor der Universität
        szene.add(kiste(30, 0.8, 10, granit, 34, 0, 281));
        const brunnen = new THREE.Mesh(new THREE.PlaneGeometry(28.4, 8.4), mat(0x6fb6d6, { emissive: 0x0a2a3a }));
        brunnen.rotation.x = -Math.PI / 2; brunnen.position.set(34, 0.7, 281); szene.add(brunnen);
        hindernisse.push({ x: 34, z: 281, w: 30, d: 10 });
        const fontaenen = [-10, -5, 0, 5, 10].map(dx => {
            const f = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.4, 4, 8), new THREE.MeshLambertMaterial({ color: 0xffffff, transparent: true, opacity: 0.7 }));
            f.position.set(34 + dx, 2.7, 281); f.userData.einzeln = true; szene.add(f); return f;
        });

        // Bäume und Laternen
        const stamm = mat(0x7a4a2b), krone = mat(0x4f8f46), krone2 = mat(0x5f9a4e), lampe = mat(0x3a3f44);
        const licht = leuchtet(mat(0xfff3c4, { emissive: 0xffdc96 }), 1.5, 0.4);     // Laternenglas: am Abend hell
        const lampenOrte = [];      // [x, z, Durchmesser des Lichtkreises am Boden]
        const istFrei = (x, z, r = 3) => !hindernisse.some(h => Math.abs(x - h.x) < h.w / 2 + r && Math.abs(z - h.z) < h.d / 2 + r)
            && !haeuser.some(h => Math.hypot(x - h.tuer.x, z - h.tuer.z) < 7);
        let saat = 7;
        const zufall = () => (saat = (saat * 16807) % 2147483647) / 2147483647;
        function baum(x, z, gr = 1, rund = false) {
            const b = new THREE.Group();
            b.add(kiste(0.5 * gr, 2.4 * gr, 0.5 * gr, stamm));
            const k = rund ? new THREE.Mesh(new THREE.SphereGeometry(2.2 * gr, 12, 10), krone) : new THREE.Mesh(new THREE.ConeGeometry(2.2 * gr, 5 * gr, 9), zufall() < 0.5 ? krone : krone2);
            k.position.y = (rund ? 3.8 : 4.4) * gr; k.castShadow = true; b.add(k);
            b.position.set(x, 0, z); szene.add(b); zone('derevo', x, z, 2.3 * gr, 0.3, 7.5 * gr);
        }
        // Wiesen und Gärten: Alexandergarten, Kremlinneres, Samoskworetschje, Sperlingsberge
        [[[-150, -45], [-205, -140], 26], [[-232, -48], [-124, 138], 34], [[75, 160], [-120, 55], 14], [[-150, 175], [212, 262], 30], [[-150, 175], [262, 352], 60]].forEach(([[x1, x2], [z1, z2], anzahl]) => {
            for (let i = 0, k = 0; i < anzahl * 8 && k < anzahl; i++) {
                const x = x1 + zufall() * (x2 - x1), z = z1 + zufall() * (z2 - z1);
                const imKreml = x < KREML.ost && z > KREML.nord && z < KREML.sued;
                if (!imKreml && !istFrei(x, z)) continue;
                if (imKreml && z > -124 && z < 140 && [[-80, -10, 32, 12], [-115, 60, 9, 9], [-90, 95, 15, 13], [-138, 92, 13, 12], [-78, 58, 10, 10], [-175, 118, 39, 15]]
                    .some(([bx, bz, hw, hd]) => Math.abs(x - bx) < hw && Math.abs(z - bz) < hd)) continue;
                if (z > 262 && z < 340 && x > -44 && x < 112) continue;      // Universität mit Vorplatz frei
                if (x > 76 && x < 122 && [-70, 0, 90].some(q => Math.abs(z - q) < 16)) continue;   // Blick auf Polizei, Poliklinik, Hotel frei
                if (x > 18 && x < 50 && z > 200 && z < 300) continue;        // Ordynka frei
                k++; baum(x, z, 0.8 + zufall() * 0.7, zufall() < 0.4);
            }
        });
        for (let z = 214; z < 300; z += 12) [-14, 82].forEach(x => { if (istFrei(x, z, 1)) baum(x, z, 0.9, true); });     // Allee vor der Universität
        function laterne(x, z) {
            const l = new THREE.Group();
            l.add(kiste(0.2, 5.5, 0.2, lampe));
            const kugel = new THREE.Mesh(new THREE.SphereGeometry(0.4, 10, 8), licht); kugel.position.y = 5.7; l.add(kugel);
            l.position.set(x, 0, z); szene.add(l); zone('fonar', x, z, 0.6, 0.1, 6.3);
            lampenOrte.push([x, z, 13]);
        }
        // Kandelaber auf dem Roten Platz: gusseiserner Mast, vier Arme, fünf Glaskugeln
        function kandelaber(x, z) {
            const l = P.kandelaber(licht);
            l.position.set(x, 0, z); szene.add(l); zone('fonar', x, z, 1.7, 0.1, 9);
            lampenOrte.push([x, z, 20]);
        }
        [-112, -73, -50.5, 11, 37, 63].forEach(z => { if (istFrei(31, z, 1)) kandelaber(31, z); });           // vor dem GUM
        [-112, -78, -46, 36, 64, 112, 128].forEach(z => kandelaber(-29.5, z));                                // vor der Kremlmauer
        // Blautannen an der Kremlmauer (Nekropole), mit Lücken für Mausoleum, Türme und Tafeln
        for (let z = -82; z <= 78; z += 7.5) {
            if (Math.abs(z + 5) < 33 || Math.abs(z - 40) < 5 || Math.abs(z + 86) < 5) continue;
            const t = P.tanne(0.85 + zufall() * 0.35); t.rotation.y = zufall() * 3;
            t.position.set(-33.6, 0, z); szene.add(t); zone('yel', -33.6, z, 2.7, 0.3, 11);
        }
        // Rasenstreifen vor der Mauer mit niedriger Granitkante
        const rasen = mat(0x6f9a58);
        [[-88, -37], [27, 79.5]].forEach(([z1, z2]) => szene.add(kiste(4.2, 0.16, z2 - z1, rasen, -34, 0, (z1 + z2) / 2), kiste(0.3, 0.32, z2 - z1, granit, -31.8, 0, (z1 + z2) / 2)));
        // Bänke und Blumenkübel vor dem GUM; Tauben auf dem Platz
        [-101, -51, -31.5, -6, 13.5, 37.5].forEach((z, i) => {
            const b = P.bank(); b.position.set(35.4, 0, z); b.rotation.y = -Math.PI / 2; szene.add(b); hindernisse.push({ x: 35.4, z, w: 1, d: 2.8 }); zone('skameyka', 35.4, z, 1.4, 0.1, 1.6);
            [-2.6, 2.6].forEach(q => { const k = P.blumenkuebel([0xc8302a, 0xe7a52c, 0xb54a86][(i + (q > 0)) % 3]); k.position.set(35.4, 0, z + q); szene.add(k); hindernisse.push({ x: 35.4, z: z + q, w: 2, d: 2 }); zone('tsvety', 35.4, z + q, 1.2, 0.07, 2); });
        });
        const vogelschar = P.tauben(Array.from({ length: 22 }, (_, i) => { const [x, z] = [[8, -84], [-6, 30], [18, 52]][i % 3]; return [x + (zufall() - 0.5) * 8, z + (zufall() - 0.5) * 8, zufall() * 6]; }));
        szene.add(vogelschar);
        for (let x = -150; x <= 170; x += 16) { if (x < 18 || x > 50) { laterne(x, 157); laterne(x, 203); } }
        for (let z = 162; z <= 198; z += 12) { laterne(FLUSS.bruecke[0] + 0.6, z); laterne(FLUSS.bruecke[1] - 0.6, z); }
        for (let x = -140; x <= 160; x += 28) if (istFrei(x, -168, 1)) laterne(x, -168);
        for (let z = 214; z <= 296; z += 14) { laterne(19, z); laterne(49, z); }

        // Lichtkreise der Laternen auf dem Pflaster (nur am Abend sichtbar)
        {
            const kreis = new THREE.PlaneGeometry(1, 1); kreis.rotateX(-Math.PI / 2);
            const kreise = new THREE.InstancedMesh(kreis, leuchtet(new THREE.MeshBasicMaterial({
                map: scheinBild(), color: 0xffb968, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
            }), 0.5, 0, 'opacity'), lampenOrte.length);
            const d = new THREE.Object3D();
            lampenOrte.forEach(([x, z, gr], i) => { d.position.set(x, 0.1, z); d.scale.set(gr, 1, gr); d.updateMatrix(); kreise.setMatrixAt(i, d.matrix); });
            kreise.raycast = () => {}; kreise.frustumCulled = false;
            szene.add(kreise);
        }

        // Wolken: weiche Bäusche statt Kugeln; am Abend färben sie sich rosa
        // Jede Wolke ist ein einziges Bild (drei gemalte Formen) – viele überlagerte Bäusche wären teuer.
        const wolken = [];
        const wolkenMats = [0, 1, 2].map(() => new THREE.SpriteMaterial({
            transparent: true, depthWrite: false, fog: false, opacity: 0.95,
            map: leinwand(256, 128, (g) => {
                const bausch = (x, y, r, a) => {
                    const v = g.createRadialGradient(x, y, 0, x, y, r);
                    v.addColorStop(0, `rgba(255,255,255,${a})`); v.addColorStop(0.55, `rgba(255,255,255,${a * 0.75})`); v.addColorStop(1, 'rgba(255,255,255,0)');
                    g.fillStyle = v; g.fillRect(x - r, y - r, r * 2, r * 2);
                };
                const n = 6 + Math.random() * 3 | 0;
                for (let k = 0; k < n; k++) {      // unten flach, oben aufgetürmt
                    const t = (k + 0.5) / n, hoch = Math.sin(t * Math.PI);
                    bausch(40 + t * 176, 86 - hoch * (14 + Math.random() * 22), 20 + hoch * (10 + Math.random() * 14), 0.85);
                }
                bausch(128, 90, 60, 0.5);
                let v = g.createLinearGradient(0, 80, 0, 106);        // leicht graue Unterseite …
                v.addColorStop(0, 'rgba(150,165,185,0)'); v.addColorStop(1, 'rgba(150,165,185,.4)');
                g.globalCompositeOperation = 'source-atop'; g.fillStyle = v; g.fillRect(0, 80, 256, 48);
                v = g.createLinearGradient(0, 92, 0, 112);            // … die nach unten weich ausläuft
                v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,1)');
                g.globalCompositeOperation = 'destination-out'; g.fillStyle = v; g.fillRect(0, 92, 256, 36);
            }),
        }));
        for (let i = 0; i < 14; i++) {
            const w = new THREE.Sprite(wolkenMats[i % 3]), gr = 70 + Math.random() * 60;
            w.scale.set(gr, gr / 2, 1);
            w.position.set(-300 + Math.random() * 600, 95 + Math.random() * 45, -250 + Math.random() * 650);
            w.userData.wort = 'oblako'; szene.add(w); wolken.push(w);
        }

        // Passanten: gehen auf festen Wegen hin und her und warten, wenn man im Weg steht
        const WEGE = [[[-12, -112], [-12, 86]], [[8, -118], [24, 86]], [[30, -95], [-8, 66]], [[-30, 140], [62, 150]], [[-14, -200], [-14, -158]],
            [[-120, -185], [140, -185]], [[30, 150], [30, 245]], [[38, 152], [40, 290]], [[-20, 296], [90, 296]], [[-120, 152], [-40, 152]],
            [[90, -110], [90, 110]], [[60, 70], [150, 90]]];
        const HEMDEN = [0x2b5fa8, 0xe2b43c, 0x3f8f5f, 0x7c5ea8, 0xc8553d, 0x8a5a44, 0xf2f2f2, 0x1f4e47, 0xd9a6c4];
        const leute = [];
        WEGE.forEach(([a, b], i) => {
            for (let k = 0; k < 2; k++) {
                const n = i * 2 + k, frau = n % 2 === 1;
                const f = P.figur({
                    frau, oben: HEMDEN[n % HEMDEN.length], hose: [0x2f3b52, 0x4a4238, 0x3a3f44][n % 3], kurz: n % 3 === 0,
                    rock: frau && n % 4 === 1 ? [0x8e3b4f, 0x2f5f6b, 0xc7893a][i % 3] : null, haar: [0x3b2618, 0x8a5a2c, 0xc79a54, 0x221a16, 0x9c9c9c][n % 5],
                    haut: [0xefc3a0, 0xe3ae88, 0xf4d0b4, 0xb98058][n % 4], hut: n % 5 === 2 ? 0xb8392b : null, tasche: n % 4 === 2 ? 0x3f6f8f : null,
                });
                f.userData.wort = 'prokhozhiy'; szene.add(f);
                leute.push({ f, a, b, t: (k * 0.5 + i * 0.13) % 1, richtung: k ? -1 : 1, tempo: 1.1 + ((i + k) % 4) * 0.25, lang: Math.hypot(b[0] - a[0], b[1] - a[1]) });
            }
        });

        // Spieler
        const ich = P.figur({ oben: 0xc8553d, hose: 0x2f3b52, hut: 0x2b5fa8, tasche: 0x2f6a5c });
        szene.add(ich);
        const neu = st.welt !== 'moskva';     // Spielstand aus der alten Stadt: am Roten Platz beginnen
        const s = { x: neu ? START.x : st.x, z: neu ? START.z : st.z, dreh: neu ? START.dreh : st.dreh ?? 0, tempo: 0 };
        let kameraAbstand = 1, blickDreh = 0, blickHoch = 0, ziehenY = 0, zeit = 0, letzterOrt, letzteTuer = null, laufendId = 0, pause = false, aus = false;
        const tasten = new Set();

        // Kollision mit Häusern und Stadtrand
        function schiebeRaus(r) {
            s.x = Math.max(GRENZE.x[0], Math.min(GRENZE.x[1], s.x));
            s.z = Math.max(GRENZE.z[0], Math.min(GRENZE.z[1], s.z));
            hindernisse.forEach(h => {
                const dx = s.x - h.x, dz = s.z - h.z, px = h.w / 2 + r - Math.abs(dx), pz = h.d / 2 + r - Math.abs(dz);
                if (px > 0 && pz > 0) {
                    if (px < pz) s.x += Math.sign(dx || 1) * px; else s.z += Math.sign(dz || 1) * pz;
                    s.tempo *= 0.3;
                }
            });
        }
        const ortHier = () => ORTE.find(o => s.x >= o.x[0] && s.x <= o.x[1] && s.z >= o.z[0] && s.z <= o.z[1]) || null;

        // Karte unten rechts (Norden oben)
        const karte = document.getElementById('s3-karte'), kg = karte.getContext('2d');
        const KX0 = -160, KX1 = 180, KZ0 = -230, KZ1 = 355;
        const KX = (x) => (x - KX0) / (KX1 - KX0) * karte.width, KZ = (z) => (z - KZ0) / (KZ1 - KZ0) * karte.height;
        const rechteck = (x1, z1, x2, z2, c) => { kg.fillStyle = c; kg.fillRect(KX(x1), KZ(z1), KX(x2) - KX(x1), KZ(z2) - KZ(z1)); };
        function zeichneKarte() {
            kg.clearRect(0, 0, karte.width, karte.height);
            rechteck(KX0, KZ0, KX1, KZ1, 'rgba(143,191,106,.94)');
            rechteck(-36, -128, 38, 160, '#6d6e72');
            rechteck(-160, -235, 175, -128, '#b1aca2'); rechteck(38, -128, 175, 160, '#bdb7ab');
            rechteck(20, 212, 48, 300, '#6d6e72'); rechteck(-14, 262, 82, 300, '#b1aca2');
            rechteck(KX0, FLUSS.z[0], KX1, FLUSS.z[1], '#4f8fb3');
            rechteck(FLUSS.bruecke[0], FLUSS.z[0], FLUSS.bruecke[1], FLUSS.z[1], '#a39d92');
            rechteck(KREML.west, KREML.nord, KREML.ost, KREML.sued, '#d79a8f');
            kg.strokeStyle = '#a8382e'; kg.lineWidth = 2.5; kg.strokeRect(KX(KREML.west), KZ(KREML.nord), KX(KREML.ost) - KX(KREML.west), KZ(KREML.sued) - KZ(KREML.nord));
            rechteck(38, -100, 70, 62, '#e3cdb2');                     // GUM
            rechteck(-33, -153, 7, -127, '#a63a2c');                   // Museum
            kg.fillStyle = '#e8b830'; kg.beginPath(); kg.arc(KX(14), KZ(122), 4, 0, 7); kg.fill();
            kg.fillStyle = '#c8302a'; kg.beginPath(); kg.arc(KX(14), KZ(122), 2, 0, 7); kg.fill();
            kg.fillStyle = '#efe9dc'; kg.beginPath(); kg.arc(KX(LOBNOJE.x), KZ(LOBNOJE.z), 2.6, 0, 7); kg.fill();      // Lobnoje Mesto
            haeuser.forEach(h => {
                if (h.metro) {
                    kg.fillStyle = '#d52b1e'; kg.beginPath(); kg.arc(KX(h.platz.x), KZ(h.platz.z), 6, 0, 7); kg.fill();
                    kg.fillStyle = '#fff'; kg.font = '900 9px Arial, sans-serif'; kg.textAlign = 'center'; kg.textBaseline = 'middle'; kg.fillText('М', KX(h.platz.x), KZ(h.platz.z) + 0.5);
                    return;
                }
                rechteck(h.platz.x - h.w / 2, h.platz.z - h.d / 2, h.platz.x + h.w / 2, h.platz.z + h.d / 2, h.farbe);
            });
            kg.save(); kg.translate(KX(s.x), KZ(s.z)); kg.rotate(-s.dreh + Math.PI);
            kg.fillStyle = '#fff'; kg.strokeStyle = '#c8302a'; kg.lineWidth = 2;
            kg.beginPath(); kg.moveTo(0, -8); kg.lineTo(5.5, 5.5); kg.lineTo(0, 2); kg.lineTo(-5.5, 5.5); kg.closePath(); kg.fill(); kg.stroke();
            kg.restore();
        }

        // ---------------- Eingaben ----------------
        const TASTEN = { KeyW: 'vor', ArrowUp: 'vor', KeyS: 'zurueck', ArrowDown: 'zurueck', KeyA: 'links', ArrowLeft: 'links', KeyD: 'rechts', ArrowRight: 'rechts', ShiftLeft: 'renn', ShiftRight: 'renn' };
        const imFeld = (e) => /^(INPUT|SELECT|TEXTAREA)$/.test((e.target || {}).tagName || '');
        function runter(e) {
            if (imFeld(e) || pause) return;
            if (TASTEN[e.code]) { tasten.add(TASTEN[e.code]); e.preventDefault(); }
            if (e.code === 'Enter' || e.code === 'NumpadEnter' || e.code === 'KeyE') { e.preventDefault(); eintreten(); }
        }
        function hoch(e) { if (TASTEN[e.code]) tasten.delete(TASTEN[e.code]); }
        addEventListener('keydown', runter); addEventListener('keyup', hoch);
        const loslassen = () => tasten.clear();
        addEventListener('blur', loslassen);

        // Ziehen = umschauen; kurzer Klick ohne Ziehen = auf ein Haus zeigen
        let ziehen = null, klickStart = null;
        const strahl = new THREE.Raycaster(), zeiger = new THREE.Vector2();
        // Bewegliches Kleinmobiliar meldet seine Zone selbst an (kleinZonen), die festen stehen in stadt3d_worte.js
        const zonen = kleinZonen.concat(G.stadtZonen);
        const zielObjekte = () => haeuser.flatMap(h => [h.gruppe, h.ring, h.name]);
        function treffer(e) {
            const r = renderer.domElement.getBoundingClientRect();
            zeiger.set((e.clientX - r.left) / r.width * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
            strahl.setFromCamera(zeiger, kamera);
            const t = strahl.intersectObjects(zielObjekte(), true)[0];
            if (!t) return null;
            const haus = haeuser.find(x => { let o = t.object; while (o) { if (o === x.gruppe || o === x.ring || o === x.name) return true; o = o.parent; } return false; });
            // Mausoleum: hinein geht es an der Tür, am Ring und am Schild; Stufen und Tribünen zeigen ihr Wort
            if (haus && haus.platz === MAUSOLEUM && t.object !== haus.ring && t.object !== haus.name && (Math.abs(t.point.z - MAUSOLEUM.z) > 3 || t.point.y > 3.2)) return null;
            return haus && Object.assign(haus, { weg: t.object.isSprite ? t.distance - 7 : t.distance });
        }
        // Was liegt sichtbar unter dem Zeiger? Bewegliches trägt sein Wort selbst (userData.wort), alles andere
        // finden die Zonen in stadt3d_worte.js über den getroffenen Punkt.
        function getroffen() {
            const t = strahl.intersectObjects(szene.children, true).find(x => {
                for (let o = x.object; o; o = o.parent) if (!o.visible || o === ich || o === himmel) return false;
                return !x.object.isSprite || x.object.userData.wort;
            });
            if (!t) return { wort: 'nebo', weg: Infinity };
            for (let o = t.object; o; o = o.parent) if (o.userData.wort || o.userData.tafel) return { wort: o.userData.wort, tafel: t.distance < 60 ? o.userData.tafel : null, weg: t.distance };
            if (t.object.material.userData && t.object.material.userData.wort) return { wort: t.object.material.userData.wort, weg: t.distance };      // Fensterglas
            const { x, y, z } = t.point, z2 = zonen.find(([, q]) => x >= q[0] && x <= q[1] && y >= q[2] && y <= q[3] && z >= q[4] && z <= q[5]);
            return { wort: z2 ? z2[0] : 'zdanie', weg: t.distance };
        }
        const wortBox = document.getElementById('s3-wort');
        function zeigeWort(id) {
            const w = G.stadtWorte[id];
            if (!w) return;
            st.woerter = st.woerter || [];
            if (!st.woerter.includes(id)) { st.woerter.push(id); speichern(); }
            const alle = Object.keys(G.stadtWorte).length, genus = { m: 'männlich · он', f: 'weiblich · она́', n: 'sächlich · оно́', pl: 'nur Mehrzahl · они́' }[w.genus];
            wortBox.innerHTML = `<button class="zu" title="Schließen">✕</button>
                <div class="kopfzeile"><span class="ru">${G.esc(w.ru)}</span></div>
                <div class="de">${G.esc(w.de)}</div><div class="genus">${genus}</div>
                <div class="satz"><span class="ru"></span></div><div class="gram"></div>
                <div class="s3-ganz">${G.satzErklaerung(w.satz, w.satz_de)}</div>
                <div class="hinweis">${G.esc(w.hinweis)}</div>
                <div class="zahl">${st.woerter.length} von ${alle} Wörtern in der Stadt entdeckt</div>`;
            wortBox.querySelector('.kopfzeile').append(G.hoerKnopf(w.ru));
            G.satz(wortBox.querySelector('.satz .ru'), w.satz, { box: wortBox.querySelector('.gram'), de: w.satz_de, knapp: true });
            wortBox.querySelector('.satz').append(G.hoerKnopf(w.satz));
            wortBox.querySelector('.zu').addEventListener('click', () => { wortBox.hidden = true; });
            wortBox.hidden = false;
            hilfe.classList.add('zu');
            Stimmen.sage(w.ru);
        }
        renderer.domElement.addEventListener('pointerdown', (e) => {
            ziehen = e.clientX; ziehenY = e.clientY; klickStart = { x: e.clientX, y: e.clientY };
            renderer.domElement.setPointerCapture(e.pointerId);
        });
        renderer.domElement.addEventListener('pointermove', (e) => {
            if (ziehen !== null) {
                // seitwärts ziehen = umschauen, nach unten ziehen = an Türmen und Kuppeln hochschauen
                blickDreh -= (e.clientX - ziehen) * 0.006; ziehen = e.clientX;
                blickHoch = Math.max(-3, Math.min(40, blickHoch + (e.clientY - ziehenY) * 0.12)); ziehenY = e.clientY;
                return;
            }
            renderer.domElement.classList.toggle('ueber-haus', !!treffer(e) || !!tafelTreffer());
        });
        // Tafel unter dem Zeiger (der Strahl ist durch treffer() schon gesetzt)
        function tafelTreffer() {
            const t = strahl.intersectObjects(tafeln, false)[0];
            return t && t.distance < 60 ? t.object.userData.tafel : null;
        }
        renderer.domElement.addEventListener('pointerup', (e) => {
            ziehen = null;
            if (pause || !klickStart || Math.hypot(e.clientX - klickStart.x, e.clientY - klickStart.y) > 6) return;
            const h = treffer(e);
            const was = getroffen();
            if (was.tafel) { wortBox.hidden = true; Stimmen.sage(was.tafel.ru); G.toast(`${was.tafel.ru.replace(/́/g, '')} – ${was.tafel.de}`); return; }
            // Eine Tür nur, wenn das Haus (oder sein Schild, sein Ring) wirklich vorn liegt – sonst das Wort davor
            if (h && was.weg >= h.weg - 0.5) eintreten(h); else zeigeWort(was.wort);
        });
        renderer.domElement.addEventListener('wheel', (e) => { kameraAbstand = Math.max(0.5, Math.min(2.2, kameraAbstand + e.deltaY * 0.001)); e.preventDefault(); }, { passive: false });
        buehne.querySelectorAll('.s3-steuer button').forEach(b => {
            const an = (e) => { e.preventDefault(); tasten.add(b.dataset.taste); };
            const ab = () => tasten.delete(b.dataset.taste);
            b.addEventListener('pointerdown', an); b.addEventListener('pointerup', ab); b.addEventListener('pointerleave', ab); b.addEventListener('pointercancel', ab);
        });
        // Knöpfe geben den Tastaturfokus sofort zurück – sonst löst Enter den Knopf aus statt die Tür
        const hilfe = document.getElementById('s3-hilfe');
        document.getElementById('s3-hilfe-knopf').addEventListener('click', (e) => { hilfe.classList.toggle('zu'); e.currentTarget.blur(); });

        // ---------------- Tag und Abend ----------------
        // abend läuft weich von 0 (Tag) nach 1 (Abend): Himmel, Licht, Nebel, Fenster, Laternen, Sterne
        const TAG = { oben: farbe('#3a86d8'), horizont: farbe('#cde5f1'), glut: farbe('#fff0cc'), himmel: farbe(0xffffff), boden: farbe(0xb8ab98), sonne: farbe(0xfff0d2), wolke: farbe(0xffffff) };
        const ABEND = { oben: farbe('#0a1233'), horizont: farbe('#474a80'), glut: farbe('#ff8438'), himmel: farbe('#8b9cdc'), boden: farbe('#3b3552'), sonne: farbe('#a9bcff'), wolke: farbe('#c08a9a') };
        const SONNE_TAG = new THREE.Vector3(40, 80, 30).normalize(), SONNE_ABEND = new THREE.Vector3(-1, 0.06, 0.2).normalize();
        let abendZiel = st.abend ? 1 : 0, abend = abendZiel;
        function stimmung(a) {
            const u = himmel.material.uniforms;
            ['oben', 'horizont', 'glut'].forEach(k => u[k].value.lerpColors(TAG[k], ABEND[k], a));
            u.sonne.value.lerpVectors(SONNE_TAG, SONNE_ABEND, a).normalize();
            u.abend.value = a;
            szene.fog.color.copy(u.horizont.value); szene.background.copy(u.horizont.value);
            himmelslicht.color.lerpColors(TAG.himmel, ABEND.himmel, a); himmelslicht.groundColor.lerpColors(TAG.boden, ABEND.boden, a);
            himmelslicht.intensity = 2.75 - a * 2.05;
            sonne.color.lerpColors(TAG.sonne, ABEND.sonne, a); sonne.intensity = 2.5 - a * 2.05;
            // Strahler und alles, was nur am Abend leuchtet, sind am Tag ganz abgeschaltet (kostet dann nichts)
            strahler.forEach(l => { l.visible = a > 0; l.intensity = l.userData.nacht * a; });
            NACHT.forEach(n => { n.m[n.eig] = n.tag + (n.nacht - n.tag) * a; if (n.eig === 'opacity') n.m.visible = n.m.opacity > 0.004; });
            gestirne.visible = a > 0; gestirne.material.opacity = a * a * 0.9;
            abendsonne.material.opacity = a * 0.9; abendsonne.visible = a > 0;
            wolkenMats.forEach(m => m.color.lerpColors(TAG.wolke, ABEND.wolke, a));
        }
        stimmung(abend);
        const zeitKnopf = document.getElementById('s3-zeit-knopf');
        const zeitText = () => { zeitKnopf.textContent = abendZiel ? '☀️ Tag' : '🌙 Abend'; };
        zeitText();
        zeitKnopf.addEventListener('click', (e) => {
            abendZiel = abendZiel ? 0 : 1; st.abend = !!abendZiel;
            zeitText(); e.currentTarget.blur(); speichern();
            const ru = abendZiel ? 'Ве́чер на Кра́сной пло́щади' : 'День на Кра́сной пло́щади';
            Stimmen.sage(ru + '.');
            G.toast(`${ru.replace(/́/g, '')} – ${abendZiel ? 'Abend' : 'Tag'} auf dem Roten Platz`);
        });
        setTimeout(() => hilfe.classList.add('zu'), 9000);

        function naechsteTuer() {
            let best = null, bd = 7;
            haeuser.forEach(h => { const d = Math.hypot(h.tuer.x - s.x, h.tuer.z - s.z); if (d < bd) { bd = d; best = h; } });
            return best;
        }
        let tritt = false;
        function eintreten(h = naechsteTuer()) {
            if (!h) { G.toast('Hier ist keine Tür. Geh zu einem goldenen Ring – oder klick auf ein Haus.'); return; }
            if (tritt || pause) return;
            if (!h.m) { G.toast('Hier ist gerade geschlossen – starte den Город-Server neu, dann geht die Tür auf.'); return; }
            tritt = true;
            speichern();
            buehne.classList.add('blende');
            setTimeout(() => { if (h.metro) G.metroStart = h.von || null; G.oeffneModul(h.m.id); }, 450);
        }
        const tuerBox = document.getElementById('s3-tuer');
        tuerBox.addEventListener('click', () => eintreten());

        function speichern() {
            Object.assign(st, { welt: 'moskva', x: +s.x.toFixed(1), z: +s.z.toFixed(1), dreh: +s.dreh.toFixed(2) });
            delete st.auto;
            G.speichern();
        }

        // ---------------- Bild für Bild ----------------
        function groesse() {
            const r = buehne.getBoundingClientRect();
            renderer.setSize(r.width, r.height, false);
            kamera.aspect = r.width / Math.max(1, r.height); kamera.updateProjectionMatrix();
        }
        addEventListener('resize', groesse); groesse();
        const uhr = new THREE.Clock();
        const kamPos = new THREE.Vector3(), blickZiel = new THREE.Vector3();
        let ersterFrame = true, druck = 0, uhrGestellt = 0, bildNr = 0, schaerfe = 1, taktSumme = -3, taktZahl = 0;      // die ersten Sekunden nach dem Aufbau zählen nicht

        function schritt() {
            laufendId = requestAnimationFrame(schritt);
            const echt = uhr.getDelta(), dt = Math.min(echt, 0.05);
            // Kommt der Rechner nicht mit (über zwei Sekunden unter 45 Bilder/s), etwas gröber zeichnen – lieber weich als ruckelig
            if (echt < 0.25) { taktSumme += echt; if (taktSumme > 0) taktZahl++; }
            if (taktSumme > 2) {
                if (taktZahl > 20 && taktSumme / taktZahl > 1 / 45 && schaerfe > 0.7 && !document.hidden) { schaerfe -= 0.1; renderer.setPixelRatio(Math.min(devicePixelRatio, 2) * schaerfe); groesse(); }
                taktSumme = taktZahl = 0;
            }
            zeit += dt;

            // Bewegung (zu Fuß; Shift = rennen)
            const vor = pause ? 0 : tasten.has('vor') ? 1 : tasten.has('zurueck') ? -1 : 0;
            const drehen = pause ? 0 : (tasten.has('links') ? 1 : 0) - (tasten.has('rechts') ? 1 : 0);
            s.tempo = vor * (tasten.has('renn') ? 14 : 6.5);
            s.dreh += drehen * dt * 2.6;
            s.x += Math.sin(s.dreh) * s.tempo * dt;
            s.z += Math.cos(s.dreh) * s.tempo * dt;
            schiebeRaus(0.6);
            ich.position.set(s.x, 0, s.z); ich.rotation.y = s.dreh;
            const schwung = s.tempo ? Math.sin(zeit * (Math.abs(s.tempo) > 7 ? 16 : 10)) * 0.5 : 0;
            ich.userData.beine[0].rotation.x = schwung; ich.userData.beine[1].rotation.x = -schwung;
            ich.userData.arme[0].rotation.x = -schwung * 0.8; ich.userData.arme[1].rotation.x = schwung * 0.8;
            ich.position.y = s.tempo ? Math.abs(Math.sin(zeit * 10)) * 0.08 : 0;
            if (s.tempo) blickDreh *= 0.96;     // beim Gehen dreht die Kamera langsam hinter die Figur zurück

            // In die Tür hineinlaufen: auf dem Ring stehen und weiter aufs Haus zugehen
            const nah = vor > 0 && naechsteTuer();
            if (nah && Math.hypot(nah.tuer.x - s.x, nah.tuer.z - s.z) < 2.6) {
                const zumHaus = Math.sin(s.dreh) * (nah.platz.x - nah.tuer.x) + Math.cos(s.dreh) * (nah.platz.z - nah.tuer.z);
                druck = zumHaus > 0 ? druck + dt : 0;
                if (druck > 0.3) { druck = 0; eintreten(nah); }
            } else druck = 0;

            // Kamera hinter der Figur, Blick etwas nach oben – so sieht man Türme und Schilder
            const abstand = 11 * kameraAbstand, hoehe = 6.5 * Math.max(0.8, kameraAbstand);
            const k = s.dreh + Math.PI + blickDreh;
            kamPos.set(s.x + Math.sin(k) * abstand, hoehe, s.z + Math.cos(k) * abstand);
            if (ersterFrame) { kamera.position.copy(kamPos); ersterFrame = false; } else kamera.position.lerp(kamPos, 1 - Math.pow(0.002, dt));
            if (s.tempo) blickHoch *= 0.97;     // beim Gehen senkt sich der Blick langsam wieder
            blickZiel.set(s.x + Math.sin(s.dreh) * 8, 5 + blickHoch, s.z + Math.cos(s.dreh) * 8);
            kamera.lookAt(blickZiel);
            sonne.position.set(s.x + 40, 80, s.z + 30); sonne.target.position.set(s.x, 0, s.z);
            himmel.position.copy(kamera.position); gestirne.position.copy(kamera.position);

            // Übergang zwischen Tag und Abend (gut zwei Sekunden), Uhren, Fahne
            if (abend !== abendZiel) {
                abend = abendZiel > abend ? Math.min(abendZiel, abend + dt / 2.4) : Math.max(abendZiel, abend - dt / 2.4);
                stimmung(abend * abend * (3 - 2 * abend));
            }
            if (zeit - uhrGestellt > 5) { uhrGestellt = zeit; stelleUhren(); }
            FAHNEN.forEach(f => {
                const p = f.geometry.attributes.position;
                for (let i = 0; i < p.count; i++) { const x = p.getX(i) + 2.25; p.setZ(i, Math.sin(x * 1.7 - zeit * 5) * 0.1 * x); }
                p.needsUpdate = true;
            });

            // Passanten
            leute.forEach(p => {
                const x = p.a[0] + (p.b[0] - p.a[0]) * p.t, z = p.a[1] + (p.b[1] - p.a[1]) * p.t;
                const weit = Math.hypot(x - s.x, z - s.z), wartet = weit < 1.8;
                p.f.visible = weit < 130;
                if (!wartet) p.t += p.richtung * p.tempo * dt / p.lang;
                if (p.t > 1) { p.t = 1; p.richtung = -1; }
                if (p.t < 0) { p.t = 0; p.richtung = 1; }
                p.f.position.set(x, wartet ? 0 : Math.abs(Math.sin(zeit * 8 + p.lang)) * 0.06, z);
                p.f.rotation.y = Math.atan2((p.b[0] - p.a[0]) * p.richtung, (p.b[1] - p.a[1]) * p.richtung);
                const sw = wartet ? 0 : Math.sin(zeit * 8 + p.lang) * 0.45;
                p.f.userData.beine[0].rotation.x = sw; p.f.userData.beine[1].rotation.x = -sw;
                p.f.userData.arme[0].rotation.x = -sw * 0.8; p.f.userData.arme[1].rotation.x = sw * 0.8;
            });
            vogelschar.userData.schritt(zeit, dt, s);
            // Sterne drehen sich langsam im Wind, Boot fährt, Wasser fließt, Brunnen sprudelt
            sterne.forEach((t, i) => { t.rotation.y = Math.sin(zeit * 0.3 + i) * 0.6; });
            schiff.position.x += dt * 6; if (schiff.position.x > 320) schiff.position.x = -320;
            wasserTex.offset.x = (wasserTex.offset.x + dt * 0.02) % 1;
            fontaenen.forEach((f, i) => { f.scale.y = 0.75 + Math.abs(Math.sin(zeit * 2 + i)) * 0.5; });
            wolken.forEach(c => { c.position.x += dt * 1.5; if (c.position.x > 340) c.position.x = -340; });
            haeuser.forEach(h => { h.ring.material.opacity = 0.55 + Math.sin(zeit * 4) * 0.3; h.ring.scale.setScalar(1 + Math.sin(zeit * 4) * 0.06); });

            // Anzeige: Ort und Tür
            const ort = ortHier();
            if (ort !== letzterOrt) {
                letzterOrt = ort;
                const box = document.getElementById('s3-ort');
                box.querySelector('.ru').textContent = ort ? `Вы ${ort.wo}` : 'Вы гуля́ете по Москве́';
                box.querySelector('.de').textContent = ort ? `Sie sind ${ort.de}` : 'Sie spazieren durch Moskau';
                box.classList.remove('neu'); void box.offsetWidth; box.classList.add('neu');
                if (!pause) Stimmen.sage(ort ? `Вы ${ort.wo}.` : 'Вы гуля́ете по Москве́.');
            }
            const tuer = pause ? null : naechsteTuer();
            if (tuer !== letzteTuer) {
                letzteTuer = tuer;
                tuerBox.hidden = !tuer;
                if (tuer) {
                    tuerBox.innerHTML = `<span class="ru">${G.esc(tuer.titel.ru)}</span><span class="de">${G.esc(tuer.titel.de)}</span><span class="los">${tuer.metro ? '⏎ Hinunter zur Metro' : '⏎ Hineingehen'}</span>`;
                    Stimmen.sage(`Э́то ${tuer.titel.ru}.`);
                }
            }
            zeichneKarte();
            if (bildNr++ % 3 === 0) renderer.shadowMap.needsUpdate = true;
            renderer.render(szene, kamera);
        }
        // Alles Feste der Stadt je Material zusammenfassen (Bewegliches und die Häuser der Module sind ausgenommen)
        himmel.userData.einzeln = true;
        // Bereiche: Kremlinneres, sonst Streifen von Nord nach Süd (Manegeplatz, Platz Nord/Mitte/Süd, Basilius, Fluss und dahinter)
        verschmelze(szene, (x, z) => (x < -48 ? 'K' : 'P') + [-112, -48, 20, 80, 145, 205].filter(g => z > g).length);
        renderer.shadowMap.autoUpdate = false;      // Schatten nur jedes dritte Bild neu (siehe schritt)
        document.getElementById('s3-laden').remove();
        G.stadt3dStelle = (o) => {      // Prüfwerkzeug: sofort hinstellen, ohne die Stadt neu zu bauen
            Object.assign(s, { x: o.x, z: o.z, dreh: o.dreh, tempo: 0 });
            blickDreh = 0; blickHoch = o.hoch || 0; kameraAbstand = o.abstand || 1; ersterFrame = true;
        };
        G.stadt3dTipp = (nx, ny) => {       // Prüfwerkzeug: welches Wort käme an dieser Bildstelle (−1 … 1)?
            kamera.updateMatrixWorld(); zeiger.set(nx, ny); strahl.setFromCamera(zeiger, kamera);
            const w = getroffen(); return w.tafel ? 'Tafel' : w.wort;
        };
        G.stadt3dMessen = (n = 60) => {      // Prüfwerkzeug: echte Bildzeit – nach jedem Bild auf die Grafikkarte warten
            const gl = renderer.getContext(), px = new Uint8Array(4), w = [];
            for (let i = 0; i < n + 6; i++) {
                const t = performance.now();
                if (!renderer.shadowMap.autoUpdate) renderer.shadowMap.needsUpdate = i % 3 === 0;
                renderer.render(szene, kamera); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px);
                if (i >= 6) w.push(performance.now() - t);
            }
            return { mittel: w.reduce((a, b) => a + b, 0) / n, max: Math.max(...w) };
        };
        G.stadt3dInfo = () => ({ aufrufe: renderer.info.render.calls, schaerfe: +schaerfe.toFixed(1), dreiecke: renderer.info.render.triangles, x: s.x, z: s.z });
        schritt();

        const speicherTakt = setInterval(() => { if (!pause) speichern(); }, 5000);
        beenden = () => {
            aus = true;
            cancelAnimationFrame(laufendId);
            clearInterval(speicherTakt);
            if (!pause) speichern();
            removeEventListener('keydown', runter); removeEventListener('keyup', hoch);
            removeEventListener('blur', loslassen); removeEventListener('resize', groesse);
            szene.traverse(o => {
                if (o.geometry) o.geometry.dispose();
                [].concat(o.material || []).forEach(m => { ['map', 'emissiveMap', 'aoMap'].forEach(k => { if (m[k]) m[k].dispose(); }); m.dispose(); });
            });
            renderer.dispose();
            renderer.forceContextLoss();      // Grafikspeicher sofort freigeben, nicht erst beim Aufräumen des Browsers
            renderer.domElement.remove();
            beenden = null;
        };
    }

    G.beende3D = () => { if (beenden) beenden(); };
})();
