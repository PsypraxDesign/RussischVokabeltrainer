// Город – begehbare Innenräume in 3D (three.js, lokal unter /static/vendor/).
// Ein Modul mit "grafik.raum3d" in modul.json bekommt statt des gezeichneten Bildes einen Raum, in dem
// man herumläuft. Der Raum selbst steht im Modul-Ordner (z. B. module/supermarket/raum3d.js) und wird
// mit den Werkzeugen von hier gebaut (`k`). Die Lernstufen merken davon nichts: Antippen, Markieren und
// die Sprechblase laufen über dieselben Aufrufe wie beim Bild (kern.js reicht sie hierher weiter).
//
// Was der Bauplan (export default function (k) { … }) liefert:
//   start:   { x, z, dreh, neig }            – wo man beim Hereinkommen steht
//   stufen:  { theke: ort, kasse: ort, … }   – wohin man zu Beginn einer Stufe geht
//   orte:    [{ ru, de, x, z, dreh, neig }]  – Abteilungen als Knöpfe über dem Bild
//   figuren: { <id aus reise.figuren>: Vector3 }  – Kopf der Figur, dort hängt die Sprechblase
//   stufe(name), korb(inhalt), aktion(name, daten) – optional, für eigene Bewegung im Raum
//   auskunft: [{ x, z, ry, kopfPunkt, stimme }] – Mitarbeiter, die man fragen kann, wo etwas steht (Texte: inhalt.auskunft)
//   sprecherOrte: { <figur-id>: ort } – wohin man geht, sobald diese Figur spricht (Stufen mit mehreren Schaltern)
//   boden:   id aus inhalt.umgebung (oder { ru, de }) – das Wort für den Boden; beim Entdecken zeigt ein Tipp darauf es an
//   orteHilfe: Text für die Hilfe („oben den <strong>Bereich</strong> wählen“), ende() zum Aufräumen eigener Zeitgeber
//
// Bildrate: Der Raum wird nur neu gezeichnet, wenn sich etwas bewegt. Reicht die Grafikkarte nicht,
// schaltet er selbst zurück (Spiegelung gröber → aus → weniger Bildpunkte) und merkt sich die Stufe.

(function () {
    const G = Gorod;
    let THREE = null, offen = null, webgl = null;
    const FARBEN = { gewaehlt: 0xffc94a, richtig: 0x35c46a, falsch: 0xff5340, tipp: 0xffb300 };
    const AUGE = 1.62;

    function webglDa() {
        if (webgl === null) {
            try { webgl = !!document.createElement('canvas').getContext('webgl2'); } catch (e) { webgl = false; }
        }
        return webgl;
    }

    G.raum3d = {
        kann: (m) => !!(m && m.grafik && m.grafik.raum3d) && webglDa(),
        an: (m) => G.raum3d.kann(m) && !G.stand.raum3d_aus,
        offen: () => offen,
        schliesse() { if (offen) offen.ende(); offen = null; },
        // Baut den Raum in die Bildfläche des Moduls; null, wenn es nicht klappt (dann bleibt das Bild)
        async oeffne(m, box, inhalt) {
            G.raum3d.schliesse();
            box.classList.add('drei');
            const huelle = document.createElement('div');
            huelle.className = 'r3';
            const lad = m.grafik.raum3d_laden || {};          // { zeichen, text } – sonst der Einkaufswagen des ersten Raums
            huelle.innerHTML = `<div class="r3-laden"><span class="s3-kran">${G.esc(lad.zeichen || '🛒')}</span><span>${G.esc(lad.text || m.titel.de + ' wird eingeräumt …')}</span></div>`;
            box.prepend(huelle);
            try {
                THREE = THREE || await import('/static/vendor/three.module.min.js');
                const [plan] = await Promise.all([
                    import(`/module/${m.id}/${m.grafik.raum3d}`),
                    document.fonts.load('800 40px Manrope'), document.fonts.load('700 40px "PT Serif"'),
                ]);
                if (!huelle.isConnected) return null;
                await new Promise(r => requestAnimationFrame(r));      // „wird eingeräumt“ erst zeigen
                if (plan.vorab) await plan.vorab();                    // Modelle aus Dateien holen (Zug: raum3d_modell.js)
                if (!huelle.isConnected) return null;
                offen = baue(m, box, huelle, plan.default, inhalt);
                return offen;
            } catch (e) {
                console.error(e);
                huelle.remove();
                box.classList.remove('drei');
                G.toast(`3D konnte nicht starten (${e.message || e}) – es bleibt beim Bild.`, 'fehler');
                return null;
            }
        },
    };

    function baue(m, box, huelle, bauplan, inhalt) {
        const st = G.stand;
        let guete = Math.min(3, st.raum3d_guete || 0);       // 0 = alles an … 3 = sparsam
        const renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance' });
        renderer.toneMapping = THREE.ACESFilmicToneMapping;
        renderer.toneMappingExposure = 1;
        renderer.shadowMap.enabled = true;
        renderer.shadowMap.type = THREE.PCFSoftShadowMap;
        renderer.shadowMap.autoUpdate = false;                // der Raum steht still: Schatten nur einmal rechnen
        huelle.prepend(renderer.domElement);

        const szene = new THREE.Scene();
        szene.background = new THREE.Color(0x1c1c1c);
        const kamera = new THREE.PerspectiveCamera(62, 1, 0.06, 90);
        kamera.rotation.order = 'YXZ';
        kamera.layers.enable(1);                              // Ebene 1: Markierungen, Korb in der Hand – nicht im Spiegel
        szene.add(kamera);
        const fest = new THREE.Group();                       // alles Unbewegliche; wird am Ende zusammengefasst
        szene.add(fest);

        // ---------------- Werkzeuge für den Bauplan ----------------
        const bilder = {}, stoffe = {}, entsorgen = [];
        function bild(name, w, h, male, { kacheln, farbig = true, aniso = 8 } = {}) {
            if (bilder[name]) return bilder[name];
            const c = document.createElement('canvas');
            c.width = w; c.height = h;
            male(c.getContext('2d'), w, h);
            const t = new THREE.CanvasTexture(c);
            t.colorSpace = farbig ? THREE.SRGBColorSpace : THREE.NoColorSpace;
            t.anisotropy = Math.min(aniso, renderer.capabilities.getMaxAnisotropy());
            if (kacheln) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(kacheln[0], kacheln[1]); }
            return bilder[name] = t;
        }
        // Material: einfache (Farbe, Rauheit, Metall) gibt es je Sorte nur einmal – nur gleiche lassen sich zusammenfassen
        function stoff(farbe, rau = 0.7, metall = 0, extra) {
            if (extra) return new THREE.MeshStandardMaterial({ color: farbe, roughness: rau, metalness: metall, ...extra });
            const key = `${farbe} ${rau} ${metall}`;
            return stoffe[key] = stoffe[key] || new THREE.MeshStandardMaterial({ color: farbe, roughness: rau, metalness: metall });
        }
        function netz(geo, material, x = 0, y = 0, z = 0, eltern = fest) {
            const n = new THREE.Mesh(geo, material);
            n.position.set(x, y, z);
            n.castShadow = true; n.receiveShadow = true;
            if (eltern) eltern.add(n);
            return n;
        }
        // Kiste mit Fuß auf Höhe y (wie in der Stadt), Zylinder ebenso
        const kiste = (w, h, d, material, x = 0, y = 0, z = 0, eltern = fest) => netz(new THREE.BoxGeometry(w, h, d), material, x, y + h / 2, z, eltern);
        const zylinder = (r, h, material, x = 0, y = 0, z = 0, seiten = 16, rOben = r, eltern = fest) =>
            netz(new THREE.CylinderGeometry(rOben, r, h, seiten), material, x, y + h / 2, z, eltern);
        // Viele gleiche Dinge in einem Zeichenaufruf. liste: [{ x, y, z, ry, rx, rz, s | sx sy sz, farbe }]
        const hilf = new THREE.Object3D(), farbHilf = new THREE.Color();
        function instanzen(geo, material, liste, { schatten = true, spiegeln = true } = {}) {
            const n = new THREE.InstancedMesh(geo, material, liste.length);
            liste.forEach((p, i) => {
                if (p.m) n.setMatrixAt(i, p.m);                 // fertige Lage (z. B. Obst in einer schrägen Kiste)
                else {
                    hilf.position.set(p.x, p.y, p.z);
                    hilf.rotation.set(p.rx || 0, p.ry || 0, p.rz || 0, 'YXZ');
                    hilf.scale.set(p.sx || p.s || 1, p.sy || p.s || 1, p.sz || p.s || 1);
                    hilf.updateMatrix();
                    n.setMatrixAt(i, hilf.matrix);
                }
                if (p.farbe !== undefined) n.setColorAt(i, farbHilf.set(p.farbe));
            });
            n.instanceMatrix.needsUpdate = true;
            if (n.instanceColor) n.instanceColor.needsUpdate = true;
            n.castShadow = schatten; n.receiveShadow = true;
            n.frustumCulled = false;
            if (!spiegeln) n.layers.set(1);
            szene.add(n);
            return n;
        }

        // Klickflächen: Quader im Raum. hs = Klickfläche eines Wortes, name = benanntes Drumherum
        // (wird nur beim Entdecken angesagt), keins von beiden = verdeckt nur, was dahinter liegt.
        const flaechen = [], spots = {};
        const quader = (x1, y1, z1, x2, y2, z2) => new THREE.Box3(new THREE.Vector3(Math.min(x1, x2), Math.min(y1, y2), Math.min(z1, z2)), new THREE.Vector3(Math.max(x1, x2), Math.max(y1, y2), Math.max(z1, z2)));
        // von = [x, z]: Standplatz, von dem aus man das Ding gut sieht (für den Tipp)
        // auch = ['hs-…']: Wörter, für die diese Fläche beim Hören & Zeigen ebenfalls richtig ist
        // (der Koffer auf dem Band ist Gepäck – und ein Koffer)
        function hotspot(id, box, von, auch) {
            flaechen.push({ hs: id, box, auch });
            const sp = spots[id] = spots[id] || { boxen: [], rahmen: new THREE.Box3(), von };
            sp.boxen.push(box);
            sp.rahmen.union(box);
            if (von) sp.von = von;
        }
        // Ziel für die Auftrags-Stufen (Baustein mit `ziele: true`, z. B. „Platz finden“): id beginnt mit „ziel-“.
        // Zählt nur, solange die laufende Stufe Ziele verlangt, und geht dann Wörtern, Drumherum und Boden vor
        // (nur eine reine Sperre davor verdeckt es). In allen anderen Stufen gibt es das Ziel nicht.
        // Aufruf wie hotspot: ziel(id, quader, [x, z]) – Markieren und Tipp-Pfeil laufen über dieselbe id.
        function ziel(id, box, von) {
            if (!/^ziel-/.test(id)) console.warn('raum3d: Ziel-id muss mit "ziel-" beginnen:', id);
            flaechen.push({ hs: id, ziel: true, box });
            const sp = spots[id] = spots[id] || { boxen: [], rahmen: new THREE.Box3(), von };
            sp.ziel = true;
            sp.boxen.push(box);
            sp.rahmen.union(box);
            if (von) sp.von = von;
        }
        // Drumherum: name = { ru, de } oder die id eines Eintrags aus inhalt.umgebung (dann mit Wortkarte:
        // Genus, Beispielsatz, Hinweis). opt.durch = Reichweite in m: durchsichtig (Fenster, Glas, hängende
        // Wegweiser) – ein Wort der Stufen so weit dahinter geht vor. opt.statt = 'hs-…': außerhalb des
        // Entdeckens zählt die Fläche als dieses Wort (Glas der Passkabine → Passkontrolle).
        // opt.hinterGlas: dieses Drumherum sieht man durch ein Fenster (Fluggastbrücke draußen) – es geht dem Fenster
        // vor wie ein Wort der Stufen.
        const umgebung = (inhalt && inhalt.umgebung) || [];
        const nameVon = (name) => {
            if (typeof name !== 'string') return name;
            const u = umgebung.find(x => x.id === name);
            if (!u) console.warn('raum3d: Umgebungswort fehlt in inhalt.umgebung:', name);
            return u || null;
        };
        const zone = (name, box, opt = {}) => flaechen.push({ name: nameVon(name) || undefined, box, durch: opt.durch || 0, statt: opt.statt, hinter: !!opt.hinterGlas });
        const sperre = (box) => flaechen.push({ box });
        // Einzelstück einer Ware: wort = 'hs-…' oder id aus inhalt.umgebung. Die großen Flächen (hotspot/zone) bleiben der Fang für
        // Lücken; trifft der Strahl aber ein Einzelstück, gilt dessen Wort – so stimmt es auch schräg an der Grenze zweier Sorten.
        const stuecke = [], stueckFlaeche = {};
        const flaechenWort = (f) => f.hs || (f.name && f.name.id);
        // lage (Matrix4, ohne = Weltmaß): der Quader liegt gedreht im Raum, z. B. eine schräge Möhre
        const eigenStrahl = new THREE.Ray();
        const ding = (wort, box, lage) => {
            const f = stueckFlaeche[wort] = stueckFlaeche[wort] || flaechen.find(x => flaechenWort(x) === wort);
            if (f) stuecke.push({ f, box, lage: lage && lage.clone(), zurueck: lage && lage.clone().invert() }); else console.warn('raum3d: Einzelstück ohne Fläche:', wort);
        };
        // Menschen: Der Quader ist nur die grobe Vorauswahl. box.genau() nennt den Körper – daneben zählt, was dahinter liegt.
        const amKoerper = (box) => {
            const g = box.genau && box.genau();
            if (!g) return true;
            const t = strahl.intersectObject(g, true)[0];
            if (t) treffPunkt.copy(t.point);
            return !!t;
        };
        function einzelstueck(best, alle) {
            if (!stuecke.length || !best || !stueckFlaeche[flaechenWort(best)]) return null;
            let s = null, sd = Infinity;
            for (const x of stuecke) {
                const r = x.zurueck ? eigenStrahl.copy(strahl.ray).applyMatrix4(x.zurueck) : strahl.ray;
                if (!r.intersectBox(x.box, treffPunkt) || !amKoerper(x.box)) continue;
                if (x.lage) treffPunkt.applyMatrix4(x.lage);
                const d = treffPunkt.distanceTo(strahl.ray.origin);
                if (d < sd) { sd = d; s = x; }
            }
            // etwas anderes als Ware davor (Regalboden, Kiste, Mensch) verdeckt das Stück
            if (!s || alle.some(t => t.d < sd - 0.005 && !stueckFlaeche[flaechenWort(t.f)])) return null;
            // Wasser unter Bodenhöhe (Kanal, Fluss): sonst gewänne der gedachte Boden davor – dann zählt die Klickfläche, die bis zum Rand reicht
            if (strahl.ray.origin.y + strahl.ray.direction.y * sd < -0.05) {
                for (const t of alle) if (t.d < sd && flaechenWort(t.f) === flaechenWort(s.f)) sd = t.d;
            }
            return { f: s.f, d: sd };
        }

        // Wege: Hindernisse (Rechtecke am Boden), Wegpunkte für das Gehen um die Regale
        const hindernisse = [], wegpunkte = [];
        let grenzen = { x1: -10, x2: 10, z1: -10, z2: 10 };
        const hindernis = (x1, z1, x2, z2, mitSperre = 0) => {
            const h = { x1: Math.min(x1, x2), x2: Math.max(x1, x2), z1: Math.min(z1, z2), z2: Math.max(z1, z2) };
            hindernisse.push(h);
            if (mitSperre) sperre(quader(x1, 0, z1, x2, mitSperre, z2));
            return h;                                          // änderbar: Türen der Metro öffnen und schließen den Weg
        };
        const wegpunkt = (x, z) => wegpunkte.push({ x, z });

        const laeufer = [];                                    // Bewegungen: fn(dt, zeit) → false = fertig
        let bedarf = 3;
        const fordere = (n = 2) => { bedarf = Math.max(bedarf, n); };
        const bewege = (fn) => { laeufer.push(fn); fordere(); };

        // ---------------- Spiegelnder Boden ----------------
        // Der Raum wird ein zweites Mal von unten gezeichnet (klein und unscharf) und auf den Boden gelegt –
        // umso kräftiger, je flacher man hinschaut. Das macht den blanken Supermarktboden aus.
        let spiegel = null;
        function spiegelBoden(mesh, staerke = 0.55) {
            const ziel = new THREE.WebGLRenderTarget(512, 320, {
                type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter,
            });
            const u = { tSpiegel: { value: ziel.texture }, spiegelMatrix: { value: new THREE.Matrix4() }, spiegelStaerke: { value: staerke } };
            mesh.material.onBeforeCompile = (sh) => {
                Object.assign(sh.uniforms, u);
                sh.vertexShader = sh.vertexShader
                    .replace('#include <common>', '#include <common>\nuniform mat4 spiegelMatrix;\nvarying vec4 vSpiegel;')
                    .replace('#include <project_vertex>', '#include <project_vertex>\nvSpiegel = spiegelMatrix * modelMatrix * vec4(transformed, 1.0);');
                sh.fragmentShader = sh.fragmentShader
                    .replace('#include <common>', '#include <common>\nuniform sampler2D tSpiegel;\nuniform float spiegelStaerke;\nvarying vec4 vSpiegel;')
                    .replace('#include <opaque_fragment>', `
                        if (spiegelStaerke > 0.0) {
                            float flach = pow(1.0 - clamp(dot(normalize(vViewPosition), normal), 0.0, 1.0), 3.0);
                            vec2 sUv = vSpiegel.xy / vSpiegel.w;
                            // Fugen spiegeln nicht, Fliesen leicht uneben
                            float glanz = smoothstep(0.35, 0.6, diffuseColor.g);
                            vec3 sBild = texture2D(tSpiegel, sUv, 1.2 + 2.2 * (1.0 - flach)).rgb;
                            outgoingLight = mix(outgoingLight, sBild, glanz * spiegelStaerke * (0.07 + 0.93 * flach));
                        }
                        #include <opaque_fragment>`);
            };
            mesh.material.needsUpdate = true;
            spiegel = { mesh, ziel, u, staerke, kamera: new THREE.PerspectiveCamera(), bias: new THREE.Matrix4().set(0.5, 0, 0, 0.5, 0, 0.5, 0, 0.5, 0, 0, 0.5, 0.5, 0, 0, 0, 1) };
            entsorgen.push(ziel);
        }
        const v1 = new THREE.Vector3(), v2 = new THREE.Vector3();
        function zeichneSpiegel() {
            const sk = spiegel.kamera;
            sk.position.set(kamera.position.x, -kamera.position.y, kamera.position.z);
            v1.set(0, 0, -1).applyQuaternion(kamera.quaternion); v1.y = -v1.y;
            v2.set(0, 1, 0).applyQuaternion(kamera.quaternion); v2.y = -v2.y;
            sk.up.copy(v2);
            sk.lookAt(v1.add(sk.position));
            sk.projectionMatrix.copy(kamera.projectionMatrix);
            sk.projectionMatrixInverse.copy(kamera.projectionMatrixInverse);
            sk.updateMatrixWorld();
            spiegel.u.spiegelMatrix.value.copy(spiegel.bias).multiply(sk.projectionMatrix).multiply(sk.matrixWorldInverse);
            spiegel.mesh.visible = false;
            renderer.setRenderTarget(spiegel.ziel);
            renderer.render(szene, sk);
            renderer.setRenderTarget(null);
            spiegel.mesh.visible = true;
        }

        // ---------------- Bauen ----------------
        const k = {
            THREE, G, inhalt, szene, fest, kamera, renderer, bild, stoff, netz, kiste, zylinder, instanzen, quader,
            huelle,                                           // Fläche über dem Raum – für eigene Anzeigen des Bauplans (Durchsagen)
            hotspot, ziel, zone, ding, sperre, hindernis, wegpunkt, bewege, fordere, spiegelBoden,
            geheZu: (ort, sofort) => geheZu(ort, sofort),     // Bauplan führt oder versetzt den Besucher (Metro: einsteigen, umsteigen) – erst nach dem Aufbau
            // Klickflächen dieses Wortes bewegen sich (der Bauplan verschiebt die Quader selbst): Rahmen und Schild folgen
            beweglich: (id) => { if (spots[id]) spots[id].beweglich = true; },
            grenzen: (x1, z1, x2, z2) => { grenzen = { x1, z1, x2, z2 }; },
            entsorge: (...dinge) => entsorgen.push(...dinge),  // beim Schließen des Raums freigeben (alles mit dispose())
            schattenNeu: () => { renderer.shadowMap.needsUpdate = true; fordere(); },
        };
        const plan = bauplan(k) || {};
        // Wort für den Boden: id aus inhalt.umgebung oder { ru, de } – oder eine Funktion (x, z) → id, wenn der
        // Boden nicht überall gleich heißt (Bahnhof: in der Halle «пол», draußen «перро́н»)
        const bodenFest = plan.boden && typeof plan.boden !== 'function' ? nameVon(plan.boden) : null;
        const bodenNamen = {};
        const bodenName = (x, z) => {
            if (typeof plan.boden !== 'function') return bodenFest;
            const id = plan.boden(x, z);
            if (!id) return null;
            return id in bodenNamen ? bodenNamen[id] : (bodenNamen[id] = nameVon(id));
        };
        verschmelze(fest);
        renderer.shadowMap.needsUpdate = true;

        // Umgebungslicht aus dem Raum selbst: einmal rundum aufnehmen, daraus kommen das weiche Licht
        // von der Decke und die Spiegelungen auf Chrom, Glas und Verpackungen
        {
            const pm = new THREE.PMREMGenerator(renderer);
            const hilfslicht = new THREE.HemisphereLight(0xffffff, 0xb9b2a4, 2.2);
            szene.add(hilfslicht);
            if (spiegel) spiegel.u.spiegelStaerke.value = 0;      // der Spiegel ist noch leer
            const auge = plan.umgebungVon || [0, 1.9, 0];
            szene.position.set(-auge[0], -auge[1], -auge[2]);
            szene.updateMatrixWorld(true);
            const env = pm.fromScene(szene, 0.035, 0.1, 80);
            szene.position.set(0, 0, 0);
            szene.updateMatrixWorld(true);
            szene.remove(hilfslicht);
            szene.environment = env.texture;
            szene.environmentIntensity = plan.umgebungStaerke || 1;
            renderer.shadowMap.needsUpdate = true;
            entsorgen.push(env, pm);
        }
        if (plan.fertig) plan.fertig();                        // der Raum steht: z. B. Rundumbilder für Spiegelungen aufnehmen

        // ---------------- Bedienung über dem Bild ----------------
        const orte = plan.orte || [];
        const ui = document.createElement('div');
        ui.className = 'r3-ui';
        ui.innerHTML = `
          <div class="r3-orte">${orte.map((o, i) => `<button class="r3-ort" data-i="${i}" title="${G.esc(o.de)} – hingehen">${G.esc(o.ru)}</button>`).join('')}</div>
          <div class="r3-knoepfe">
            <button class="s3-knopf" id="r3-bild" title="Zum gezeichneten Bild wechseln">🖼️ Bild</button>
            <button class="s3-knopf" id="r3-hilfe-knopf" title="Steuerung">?</button>
          </div>
          <div class="s3-hilfe r3-hilfe${st.raum3d_hilfe ? ' zu' : ''}" id="r3-hilfe">
            <strong>So bewegst du dich</strong>
            <span>Auf den <strong>Boden</strong> tippen: dorthin gehen · ${plan.orteHilfe || 'oben die <strong>Abteilung</strong> wählen'}</span>
            <span><kbd>W</kbd> <kbd>↑</kbd> vor · <kbd>S</kbd> <kbd>↓</kbd> zurück · <kbd>A</kbd> <kbd>D</kbd> <kbd>←</kbd> <kbd>→</kbd> drehen</span>
            <span>Maus ziehen: umschauen · Mausrad: näher heran</span>
            <span class="klein">Dinge antippen wie im Bild.</span>
          </div>
          <div class="s3-steuer r3-steuer" aria-label="Steuerung">
            <button data-taste="vor">▲</button><button data-taste="links">◀</button><button data-taste="zurueck">▼</button><button data-taste="rechts">▶</button>
          </div>
          <div class="r3-schilder" id="r3-schilder"></div>`;
        huelle.appendChild(ui);
        const hilfe = ui.querySelector('#r3-hilfe');
        ui.querySelector('#r3-hilfe-knopf').addEventListener('click', (e) => { hilfe.classList.toggle('zu'); e.currentTarget.blur(); });
        if (!st.raum3d_hilfe) { st.raum3d_hilfe = true; G.speichern(); setTimeout(() => hilfe.classList.add('zu'), 10000); }
        ui.querySelector('#r3-bild').addEventListener('click', () => { st.raum3d_aus = true; G.speichern(); G.modulNeu(); });
        ui.querySelectorAll('.r3-ort').forEach(b => b.addEventListener('click', () => {
            const o = orte[+b.dataset.i];
            b.blur();
            frageZu(false);
            geheZu(o);
            Stimmen.sage(o.ru);
            G.toast(`${o.ru.replace(/́/g, '')} – ${o.de}`);
        }));

        // ---------------- Stand, Gehen ----------------
        const start = plan.start || { x: 0, z: 0, dreh: 0 };
        const s = { x: start.x, z: start.z, dreh: start.dreh || 0, neig: start.neig || 0, gang: 0, zoom: 62 };
        let weg = null, blickZiel = null, zoomZiel = 62;
        const tasten = new Set();
        const RADIUS = 0.3;
        function schiebeRaus(p = s, r = RADIUS) {
            p.x = Math.max(grenzen.x1 + r, Math.min(grenzen.x2 - r, p.x));
            p.z = Math.max(grenzen.z1 + r, Math.min(grenzen.z2 - r, p.z));
            for (const h of hindernisse) {
                if (p.x <= h.x1 - r || p.x >= h.x2 + r || p.z <= h.z1 - r || p.z >= h.z2 + r) continue;
                const dx1 = p.x - (h.x1 - r), dx2 = (h.x2 + r) - p.x, dz1 = p.z - (h.z1 - r), dz2 = (h.z2 + r) - p.z;
                const kl = Math.min(dx1, dx2, dz1, dz2);
                if (kl === dx1) p.x = h.x1 - r; else if (kl === dx2) p.x = h.x2 + r; else if (kl === dz1) p.z = h.z1 - r; else p.z = h.z2 + r;
            }
        }
        // Ist die Strecke frei? (Strecke gegen alle Hindernisse, um den Körper verbreitert)
        function frei(ax, az, bx, bz, r = RADIUS + 0.04) {
            const dx = bx - ax, dz = bz - az;
            for (const h of hindernisse) {
                let t0 = 0, t1 = 1, ok = true;
                for (const [p, d, lo, hi] of [[ax, dx, h.x1 - r, h.x2 + r], [az, dz, h.z1 - r, h.z2 + r]]) {
                    if (Math.abs(d) < 1e-9) { if (p <= lo || p >= hi) { ok = false; break; } continue; }
                    let a = (lo - p) / d, b = (hi - p) / d;
                    if (a > b) [a, b] = [b, a];
                    t0 = Math.max(t0, a); t1 = Math.min(t1, b);
                    if (t0 >= t1) { ok = false; break; }
                }
                if (ok) return false;
            }
            return true;
        }
        // Wer in einer Nische eingeklemmt steht (zwischen zwei Möbeln, dicht an der Wand), sieht mit dem vollen
        // Körpermaß keinen Wegpunkt frei – dann zählt für den ersten Schritt ein schmaleres Maß
        const startRadius = () => (wegpunkte.some(w => frei(s.x, s.z, w.x, w.z)) ? undefined : RADIUS - 0.06);
        // Kürzester Weg über die Wegpunkte (Dijkstra; es sind nur ein paar Dutzend)
        function findeWeg(zx, zz) {
            const ziel = { x: zx, z: zz };
            schiebeRaus(ziel, RADIUS + 0.06);
            if (frei(s.x, s.z, ziel.x, ziel.z)) return [ziel];
            const p = [{ x: s.x, z: s.z }, ...wegpunkte, ziel], n = p.length;
            const d = new Array(n).fill(Infinity), vor = new Array(n).fill(-1), fertig = new Array(n).fill(false);
            d[0] = 0;
            const rs = startRadius();
            for (;;) {
                let i = -1;
                for (let j = 0; j < n; j++) if (!fertig[j] && (i < 0 || d[j] < d[i])) i = j;
                if (i < 0 || d[i] === Infinity) break;
                if (i === n - 1) break;
                fertig[i] = true;
                for (let j = 0; j < n; j++) {
                    if (fertig[j]) continue;
                    const l = Math.hypot(p[i].x - p[j].x, p[i].z - p[j].z);
                    if (d[i] + l < d[j] && frei(p[i].x, p[i].z, p[j].x, p[j].z, i === 0 ? rs : undefined)) { d[j] = d[i] + l; vor[j] = i; }
                }
            }
            if (d[n - 1] === Infinity) return [ziel];
            const liste = [];
            for (let i = n - 1; i > 0; i = vor[i]) liste.unshift(p[i]);
            return liste;
        }
        const winkelNah = (a, ziel) => { let d = (ziel - a) % (Math.PI * 2); if (d > Math.PI) d -= Math.PI * 2; if (d < -Math.PI) d += Math.PI * 2; return d; };
        // ort: { x, z, dreh?, neig? } oder { x, z, auf: Vector3 } (am Ziel dorthin schauen)
        let tritte = 0;
        const tritt = () => { const n = Math.floor(s.gang / 1.3); if (n !== tritte) { tritte = n; if (G.klang) G.klang.tritt(s.z); } };      // hörbare Schritte (Klangspur mit `schritte`)
        function geheZu(ort, sofort = false) {
            let dreh = ort.dreh, neig = ort.neig || 0;
            if (ort.auf) {
                dreh = Math.atan2(-(ort.auf.x - ort.x), -(ort.auf.z - ort.z));
                neig = Math.atan2(ort.auf.y - AUGE, Math.hypot(ort.auf.x - ort.x, ort.auf.z - ort.z));
            }
            zoomZiel = 62;
            if (sofort) { s.x = ort.x; s.z = ort.z; if (dreh !== undefined) { s.dreh = dreh; s.neig = neig; } weg = null; blickZiel = null; fordere(); return; }
            weg = { punkte: findeWeg(ort.x, ort.z), dreh, neig };
            blickZiel = null;
            fordere();
        }

        // ---------------- Antippen ----------------
        const strahl = new THREE.Raycaster(), zeiger = new THREE.Vector2(), treffPunkt = new THREE.Vector3();
        let klickbar = false, stufe = '', zielModus = false, zielMenge = null;     // zielMenge: nur diese Ziel-ids sind aktiv (null = alle)
            // zielModus: die Stufe verlangt Ziele (k.ziel)
        function strahlAuf(e) {
            const r = renderer.domElement.getBoundingClientRect();
            zeiger.set((e.clientX - r.left) / r.width * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
            strahl.setFromCamera(zeiger, kamera);
        }
        // Vorderste Fläche unter dem Strahl. Beim Hören & Zeigen sagt benanntes Drumherum nichts – dort zählt
        // das Wort unmittelbar dahinter (Ware im Kühlregal → холоди́льник, Ware im Regal → по́лка), sonst
        // tippt man auf das Gesuchte und nichts geschieht. Sperren lassen nichts durch.
        function treffer() {
            let best = null, bd = Infinity;
            let zbest = null, zd = Infinity, sd = Infinity;      // Ziel (nur in Auftrags-Stufen) und nächste reine Sperre
            const alle = [];
            for (const f of flaechen) {
                if (f.ziel && (!zielModus || (zielMenge && !zielMenge.has(f.hs)))) continue;               // Ziele gibt es nur in Stufen, die sie verlangen
                if (!strahl.ray.intersectBox(f.box, treffPunkt) || !amKoerper(f.box)) continue;
                const d = treffPunkt.distanceTo(strahl.ray.origin);
                if (f.ziel) { if (d < zd) { zd = d; zbest = f; } continue; }
                alle.push({ f, d });
                if (d < bd) { bd = d; best = f; }
                if (!f.hs && !f.name && f.frag === undefined && !f.statt && d < sd) sd = d;
            }
            // Ziele gehen allem anderen vor – nur eine Sperre davor (Wand, Tür, Möbel) verdeckt sie
            const stueck = einzelstueck(best, alle);
            if (zbest && stueck && plan.zielVomStueck) {        // Haus-Zimmer: Ziel ist das angetippte Ding selbst, nicht der grobe Quader davor
                const id = 'ziel-u-' + flaechenWort(stueck.f).replace(/^hs-/, ''), f = flaechen.find(x => x.ziel && x.hs === id && (!zielMenge || zielMenge.has(id)));
                if (f) return { f, d: stueck.d };
            }
            if (zbest && zd <= sd) return { f: zbest, d: zd };
            if (stueck && (stufe !== 'hoeren' || stueck.f.hs)) return stueck;
            // Durchsichtiges: das Wort dahinter geht vor (das Flugzeug hinter dem Fenster), in jeder Stufe
            if (best && best.durch) {
                alle.sort((a, b) => a.d - b.d);
                for (const t of alle) {
                    if (t.f.durch) continue;
                    if ((t.f.hs || t.f.hinter) && t.d <= bd + best.durch) return t;
                    break;
                }
                return { f: best, d: bd };
            }
            if (best && best.name && !best.hs && stufe === 'hoeren') {
                alle.sort((a, b) => a.d - b.d);
                let wand = Infinity;                          // durch eine Wand hindurch zählt nichts (nur was bündig in ihr sitzt)
                for (const t of alle) {
                    if (t.d > bd + 1 || t.d > wand + 0.12) break;
                    if (t.f.hs) return t;
                    if (!t.f.name) break;
                    if (/^(stena|pereborka|peregorodka)/.test(t.f.name.id)) wand = Math.min(wand, t.d);
                }
            }
            return best && { f: best, d: bd };
        }
        function bodenPunkt() {
            const r = strahl.ray;
            if (r.direction.y > -0.02) return null;
            const t = -r.origin.y / r.direction.y;
            if (t > 40) return null;
            const x = r.origin.x + r.direction.x * t, z = r.origin.z + r.direction.z * t;
            // Bauplan mit bodenNurInnen: Boden gibt es nur im begehbaren Bereich – draußen liegt etwas anderes
            // tiefer (Bahnhof: das Gleis neben der Bahnsteigkante), das sonst nie antippbar wäre
            if (plan.bodenNurInnen && (x < grenzen.x1 || x > grenzen.x2 || z < grenzen.z1 || z > grenzen.z2)) return null;
            return { x, z, d: t };
        }
        function klick(e) {
            strahlAuf(e);
            const t = treffer(), b = bodenPunkt();
            if (t && (!b || t.d < b.d)) {
                if (t.f.ziel) { if (zielModus && raum.beiKlick) raum.beiKlick(t.f.hs, e); }
                else if (t.f.frag !== undefined) { if (fragbar()) frageAn(t.f.frag); }
                else if (t.f.hs && klickbar && raum.beiKlick) raum.beiKlick(t.f.hs, e, t.f.auch);
                else if (t.f.name && stufe === 'entdecken') nenne(t.f, strahl.ray.at(t.d, new THREE.Vector3()));
                else if (t.f.statt && klickbar && raum.beiKlick) raum.beiKlick(t.f.statt, e);
                return;
            }
            if (b) {
                frageZu(false); geheZu({ x: b.x, z: b.z });
                // Auch der Boden hat einen Namen: man geht hin – und liest, wie er heißt
                const bn = bodenName(b.x, b.z);
                if (bn && stufe === 'entdecken') nenne({ name: bn, boden: true }, new THREE.Vector3(b.x, 0.04, b.z));
            }
        }
        // Benanntes Drumherum (nicht im Wortschatz der Stufen): Name als Schild; die Stufe zeigt die Wortkarte
        // (raum.beiName) und sagt das Wort an. Große Flächen (Wand, Decke, Boden) tragen das Schild am Tipp.
        function nenne(f, punkt) {
            let p = punkt;
            if (f.box) {
                f.box.getSize(v2);
                if (Math.max(v2.x, v2.y, v2.z) <= 2.4) { p = f.box.getCenter(new THREE.Vector3()); p.y = f.box.max.y; }
            }
            schild('name', p, `<span class="ru">${G.esc(f.name.ru)}</span><span class="de">${G.esc(f.name.de)}</span>`, 'name', 3200);
            const still = raum.beiName && raum.beiName(f.name, !!f.boden) === 'still';
            if (!still) Stimmen.sage(f.name.ru);
        }

        let ziehen = null, gezogen = false;
        const leinwand = renderer.domElement;
        leinwand.addEventListener('pointerdown', (e) => {
            ziehen = { x: e.clientX, y: e.clientY }; gezogen = false;
            leinwand.setPointerCapture(e.pointerId);
            if (document.activeElement && document.activeElement !== document.body) document.activeElement.blur();
        });
        leinwand.addEventListener('pointermove', (e) => {
            if (ziehen) {
                const dx = e.clientX - ziehen.x, dy = e.clientY - ziehen.y;
                if (!gezogen && Math.hypot(dx, dy) < 5) return;
                gezogen = true; ziehen = { x: e.clientX, y: e.clientY };
                const f = s.zoom / 62 * 0.0045;
                s.dreh += dx * f; s.neig = Math.max(-1.15, Math.min(1.15, s.neig + dy * f));
                blickZiel = null; if (weg) { weg.dreh = undefined; }
                fordere();
                return;
            }
            strahlAuf(e);
            const t = treffer(), b = bodenPunkt();
            const vorn = t && (!b || t.d < b.d) ? t.f : null;
            leinwand.style.cursor = vorn && (vorn.frag !== undefined ? fragbar() : vorn.ziel ? zielModus : (vorn.hs && klickbar) || (vorn.name && stufe === 'entdecken')) ? 'pointer' : '';
        });
        leinwand.addEventListener('pointerup', (e) => { const war = ziehen; ziehen = null; if (war && !gezogen) klick(e); });
        leinwand.addEventListener('pointercancel', () => { ziehen = null; });
        leinwand.addEventListener('wheel', (e) => { zoomZiel = Math.max(24, Math.min(62, zoomZiel + e.deltaY * 0.03)); fordere(); e.preventDefault(); }, { passive: false });

        const TASTEN = { KeyW: 'vor', ArrowUp: 'vor', KeyS: 'zurueck', ArrowDown: 'zurueck', KeyA: 'links', ArrowLeft: 'links', KeyD: 'rechts', ArrowRight: 'rechts', ShiftLeft: 'renn', ShiftRight: 'renn' };
        const imFeld = (e) => /^(INPUT|SELECT|TEXTAREA)$/.test((e.target || {}).tagName || '');
        function runter(e) { if (!imFeld(e) && TASTEN[e.code] && !e.ctrlKey && !e.altKey && !e.metaKey) { tasten.add(TASTEN[e.code]); e.preventDefault(); } }
        function hoch(e) { if (TASTEN[e.code]) tasten.delete(TASTEN[e.code]); }
        const loslassen = () => tasten.clear();
        addEventListener('keydown', runter); addEventListener('keyup', hoch); addEventListener('blur', loslassen);
        ui.querySelectorAll('.r3-steuer button').forEach(b => {
            const an = (e) => { e.preventDefault(); tasten.add(b.dataset.taste); };
            const ab = () => tasten.delete(b.dataset.taste);
            b.addEventListener('pointerdown', an); b.addEventListener('pointerup', ab); b.addEventListener('pointerleave', ab); b.addEventListener('pointercancel', ab);
        });

        // ---------------- Markierungen (wie die Klassen der Klickflächen im Bild) ----------------
        const marken = [];                                    // { hs, klasse, gruppe, zeit }
        const kanten = new THREE.BoxGeometry(1, 1, 1);
        function rahmenFuer(box, farbe, tipp) {
            const g = new THREE.Group();
            const gr = box.getSize(new THREE.Vector3()).addScalar(0.05), mi = box.getCenter(new THREE.Vector3());
            const d = Math.max(0.012, Math.min(0.03, Math.max(gr.x, gr.y, gr.z) * 0.02));
            const linie = new THREE.MeshBasicMaterial({ color: farbe, depthTest: false, transparent: true, toneMapped: false });
            const fuell = new THREE.MeshBasicMaterial({ color: farbe, depthTest: false, transparent: true, opacity: 0.13, toneMapped: false, depthWrite: false });
            const f = new THREE.Mesh(kanten, fuell); f.scale.copy(gr); f.renderOrder = 20; g.add(f);
            [[1, 0, 0], [0, 1, 0], [0, 0, 1]].forEach(([ax, ay, az]) => {
                for (const a of [-1, 1]) for (const b of [-1, 1]) {
                    const st2 = new THREE.Mesh(kanten, linie);
                    st2.renderOrder = 21;
                    st2.scale.set(ax ? gr.x + d : d, ay ? gr.y + d : d, az ? gr.z + d : d);
                    st2.position.set(ax ? 0 : a * gr.x / 2, ay ? 0 : (ax ? a : b) * gr.y / 2, az ? 0 : b * gr.z / 2);
                    g.add(st2);
                }
            });
            if (tipp) {                                       // hüpfender Pfeil darüber
                const pfeil = new THREE.Group();
                const pm = new THREE.MeshBasicMaterial({ color: farbe, depthTest: false, transparent: true, toneMapped: false });
                const spitze = new THREE.Mesh(new THREE.ConeGeometry(0.11, 0.2, 14), pm); spitze.rotation.x = Math.PI; spitze.position.y = 0.1;
                const schaft = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.045, 0.22, 10), pm); schaft.position.y = 0.3;
                spitze.renderOrder = schaft.renderOrder = 22;
                pfeil.add(spitze, schaft);
                pfeil.position.y = gr.y / 2 + 0.06;
                g.add(pfeil); g.userData.pfeil = pfeil;
            }
            g.position.copy(mi);
            g.traverse(o => o.layers.set(1));
            g.userData.stoffe = [linie, fuell];
            return g;
        }
        function entferne(mk) {
            const i = marken.indexOf(mk);
            if (i < 0) return;
            marken.splice(i, 1);
            szene.remove(mk.gruppe);
            mk.gruppe.traverse(o => { if (o.material) o.material.dispose(); if (o.geometry && o.geometry !== kanten) o.geometry.dispose(); });
            schildWeg(mk.klasse + ' ' + mk.hs);
            fordere();
        }
        const wortVon = {};
        (inhalt.woerter || []).forEach(w => { wortVon[w.hotspot] = w; });
        // Besteht ein Ding aus vielen Teilen (Treppe, Regal), gäbe ein Rahmen je Teil ein Drahtgewirr: Was sich berührt, bekommt einen
        // gemeinsamen Rahmen; getrennte Stellen (zwei Regale) und Bewegliches behalten ihre eigenen.
        function sammelRahmen(sp) {
            const einzeln = sp.boxen.map(b => ({ box: b, teile: [b] }));
            if (sp.beweglich || einzeln.length < 4) return einzeln;
            const gruppen = [];
            for (const q of einzeln) {
                const neu = { box: q.box.clone(), teile: q.teile };
                for (let i = gruppen.length - 1; i >= 0; i--) {
                    if (!gruppen[i].teile.some(t => neu.teile.some(n => t.clone().expandByScalar(0.12).intersectsBox(n)))) continue;
                    neu.box.union(gruppen[i].box); neu.teile = neu.teile.concat(gruppen[i].teile); gruppen.splice(i, 1);
                }
                gruppen.push(neu);
            }
            return gruppen;
        }
        // opt.still: nicht von selbst hingehen (fuehreZu geht schon); opt.box: diese Fläche trägt den Pfeil
        function markiere(hs, klasse, dauer, opt = {}) {
            const sp = spots[hs];
            if (!sp) return;
            if (sp.ziel && (!zielModus || (zielMenge && !zielMenge.has(hs)))) return;     // inaktive Ziele gibt es nicht
            marken.filter(x => x.hs === hs && x.klasse === klasse).forEach(entferne);
            const gruppe = new THREE.Group();
            const pfeilAn = opt.box && sp.boxen.includes(opt.box) ? opt.box : sp.boxen[0];
            sammelRahmen(sp).forEach(q => gruppe.add(rahmenFuer(q.box, FARBEN[klasse] || FARBEN.gewaehlt, klasse === 'tipp' && q.teile.includes(pfeilAn))));
            szene.add(gruppe);
            const mk = { hs, klasse, gruppe, zeit: 0 };
            marken.push(mk);
            const w = wortVon[hs];
            if (w && klasse !== 'tipp') {
                sp.rahmen.getCenter(v1); v1.y = sp.rahmen.max.y;
                mk.schild = schild(klasse + ' ' + hs, v1.clone(), `<span class="ru">${G.esc(w.ru)}</span>`, klasse, 0);
                if (sp.beweglich) {                           // das Schild hängt am nächsten Stück und fährt mit
                    let nah = Infinity;
                    sp.boxen.forEach(b => { const d = b.distanceToPoint(kamera.position); if (d < nah) { nah = d; mk.schildBox = b; } });
                }
            }
            if (dauer) setTimeout(() => entferne(mk), dauer);
            if (klasse === 'tipp' && !opt.still) zeigeHin(sp);
            fordere();
        }
        function entmarkiere(klasse) { marken.filter(x => x.klasse === klasse).forEach(entferne); }
        // Tipp: steht das Gesuchte nicht gut sichtbar im Bild, geht man hin
        function zeigeHin(sp) {
            // Ziel ist die erste Fläche (sie trägt den Pfeil) – die Mitte aller Flächen läge bei Wörtern mit
            // mehreren Stellen (zwei Regale, zwei Korbstapel) irgendwo dazwischen am Boden
            const mitte = sp.boxen[0].getCenter(new THREE.Vector3());
            const p = mitte.clone().project(kamera);
            const nah = Math.hypot(mitte.x - s.x, mitte.z - s.z);
            let sichtbar = p.z < 1 && Math.abs(p.x) < 0.8 && Math.abs(p.y) < 0.8 && nah < 6;
            if (sichtbar) {
                strahl.set(kamera.position, mitte.clone().sub(kamera.position).normalize());
                const t = treffer();
                sichtbar = !!t && sp.boxen.includes(t.f.box);
            }
            if (!sichtbar && sp.von) geheZu({ x: sp.von[0], z: sp.von[1], auf: mitte });
        }

        // Hinführen (Knopf „🧭 Hinführen“ der Bausteine): geht zu einem Platz, von dem man das Gesuchte sieht, schaut
        // hin und setzt Rahmen und Pfeil. id = Wort ('hs-…'), Ziel ('ziel-…') oder Drumherum (id aus inhalt.umgebung,
        // auch der Boden). Standplätze: der gemeldete (von), Wegpunkte, Abteilungen, Ringe um das Gesuchte –
        // genommen wird der beste, von dem ein Tipp auf die Stelle auch wirklich das Gesuchte trifft.
        const fuehrBoxen = {};
        let reist = false;                                              // Ortswechsel vor dem Hinführen läuft noch (siehe angekommen)
        function fuehreZu(id, schonDort) {
            const erst = schonDort !== true && plan.vorFuehren && plan.vorFuehren(id);    // der Bauplan bringt den Besucher erst dorthin, wo es das gibt (Metrostation)
            if (erst) { reist = true; erst.then(() => { if (!aus) fuehreZu(id, true); }).finally(() => { reist = false; }); return true; }
            const sp = spots[id];
            const boxen = sp ? sp.boxen : flaechen.filter(f => f.name && !f.hs && !f.ziel && f.name.id === id).map(f => f.box);
            const passt = (f) => sp ? (f.hs === id || f.statt === id || (!!f.auch && f.auch.includes(id))) : (!!f.name && f.name.id === id);
            const rs0 = startRadius();
            const erreichbar = (p) => { let a = s; for (const q of findeWeg(p.x, p.z)) { if (!frei(a.x, a.z, q.x, q.z, a === s ? rs0 : undefined)) return false; a = q; } return true; };
            const kand = [];
            const dazu = (x, z, bonus = 0) => { const q = { x, z, bonus }; schiebeRaus(q, RADIUS + 0.06); kand.push(q); };
            entmarkiere('tipp');
            frageZu(false);
            const fest = (plan.ansicht || {})[String(id).replace(/^hs-/, '')];      // fester Aussichtspunkt: große Bauten sieht man nur von weitem
            if (fest && boxen.length) {
                geheZu(fest);
                if (sp) { markiere(id, 'tipp', 0, { still: true }); return true; }
                spots['~' + id] = { boxen: [boxen[0]], rahmen: boxen[0].clone() };
                markiere('~' + id, 'tipp', 12000, { still: true });
                return true;
            }
            // wer dicht an einer Wand steht, steht für die Wegsuche schon „im“ verbreiterten Hindernis – ein paar
            // Zentimeter abrücken, sonst gilt von hier aus nichts als erreichbar
            schiebeRaus(s, RADIUS + 0.06);
            const auge = new THREE.Vector3(), c = new THREE.Vector3();
            if (!boxen.length) {                              // Boden: eine Stelle suchen, die so heißt, davor treten, hinunterschauen
                const heisst = (x, z) => { const n = bodenName(x, z); return !!n && n.id === id; };
                let stellen = [];
                for (let x = grenzen.x1 + 0.2; x < grenzen.x2; x += 0.4) for (let z = grenzen.z1 + 0.2; z < grenzen.z2; z += 0.4) if (heisst(x, z)) stellen.push({ x, z, d: Math.hypot(x - s.x, z - s.z) });
                if (!stellen.length) return false;
                stellen.sort((a, b) => a.d - b.d);
                if (stellen.length > 60) stellen = stellen.filter((_, i) => i % Math.ceil(stellen.length / 60) === 0);
                dazu(s.x, s.z, 0.5); wegpunkte.forEach(q => dazu(q.x, q.z)); orte.forEach(o => dazu(o.x, o.z));
                const fest = kand.length, moegl = [];
                for (const st of stellen) {
                    kand.length = fest;
                    for (const r of [1.4, 2.2]) for (let i = 0; i < 8; i++) dazu(st.x + Math.cos(i * Math.PI / 4) * r, st.z + Math.sin(i * Math.PI / 4) * r);
                    const ziel = new THREE.Vector3(st.x, 0, st.z);
                    for (const q of kand) {
                        const flach = Math.hypot(st.x - q.x, st.z - q.z);
                        if (flach < 1 || flach > 4) continue;
                        auge.set(q.x, AUGE, q.z);
                        const weit = auge.distanceTo(ziel);
                        strahl.set(auge, ziel.clone().sub(auge).normalize());
                        const t = treffer();
                        if (t && t.d < weit - 0.05) continue;
                        moegl.push({ q: { x: q.x, z: q.z }, ziel, wert: Math.abs(flach - 1.8) + 0.12 * Math.hypot(q.x - s.x, q.z - s.z) - q.bonus });
                    }
                }
                moegl.sort((a, b) => a.wert - b.wert);
                const m = moegl.find(x => erreichbar(x.q));
                if (!m) return false;
                const box = quader(m.ziel.x - 0.3, 0, m.ziel.z - 0.3, m.ziel.x + 0.3, 0.03, m.ziel.z + 0.3);
                spots['~' + id] = { boxen: [box], rahmen: box.clone() };
                geheZu({ x: m.q.x, z: m.q.z, auf: m.ziel });
                markiere('~' + id, 'tipp', 12000, { still: true });
                return true;
            }
            if (sp && sp.von) dazu(sp.von[0], sp.von[1], 1.5);
            dazu(s.x, s.z, 0.5);
            wegpunkte.forEach(q => dazu(q.x, q.z)); orte.forEach(o => dazu(o.x, o.z));
            Object.values(plan.stufen || {}).forEach(o => dazu(o.x, o.z));
            const feste = kand.slice();
            boxen.forEach(b => {
                const c = b.getCenter(new THREE.Vector3());
                for (const r of [1.5, 2.4, 3.6]) for (let i = 0; i < 12; i++) dazu(c.x + Math.cos(i * Math.PI / 6) * r, c.z + Math.sin(i * Math.PI / 6) * r);
            });
            const moegl = [], not = [], fern = [];             // fern: nur von weitem zu sehen (Turmstern, Kuppelfenster auf großen Plätzen)
            const gr = new THREE.Vector3();
            for (const box of boxen) {
                box.getCenter(c); box.getSize(gr);
                const gross = Math.max(gr.x, gr.y, gr.z) > 1.6;
                for (const q of kand) {
                    const dh = Math.hypot(c.x - q.x, c.z - q.z);
                    // bei großen Flächen (Decke, Wand) nicht die ferne Mitte, sondern die Stelle rund 3 m voraus –
                    // und dazu die Stellen querab in drei Höhen (der Himmel ist nur durchs Fenster zu sehen)
                    const ziele = [dh > 3 ? box.clampPoint(new THREE.Vector3(q.x + (c.x - q.x) / dh * 3, c.y, q.z + (c.z - q.z) / dh * 3), new THREE.Vector3()) : c.clone()];
                    if (gross) {
                        for (const f of [0.15, 0.4, 0.7]) ziele.push(box.clampPoint(new THREE.Vector3(q.x, box.min.y + gr.y * f, q.z), new THREE.Vector3()));
                        // hoch oben (Himmel, Hallendach): weiter voraus schauen, sonst ginge der Blick senkrecht hinauf
                        if (dh > 1) for (const w of [8, 16]) ziele.push(box.clampPoint(new THREE.Vector3(q.x + (c.x - q.x) / dh * w, c.y, q.z + (c.z - q.z) / dh * w), new THREE.Vector3()));
                        for (let i = 0; i < 4; i++) ziele.push(box.clampPoint(new THREE.Vector3(q.x + Math.cos(i * Math.PI / 2) * 10, c.y, q.z + Math.sin(i * Math.PI / 2) * 10), new THREE.Vector3()));
                    }
                    else for (const f of [0.85, 0.15]) ziele[box.kopf && f > 0.5 ? 'unshift' : 'push'](new THREE.Vector3(c.x, box.min.y + gr.y * f, c.z));     // halb Verdecktes: oben, unten
                    auge.set(q.x, AUGE, q.z);
                    for (const ziel of ziele) {
                        ziel.lerp(c, 0.01);
                        const weit = auge.distanceTo(ziel), flach = Math.hypot(ziel.x - q.x, ziel.z - q.z);
                        if (flach < 0.7 || weit > (gross ? 90 : 9) || Math.abs(Math.atan2(ziel.y - AUGE, flach)) > 1.12) continue;
                        strahl.set(auge, ziel.clone().sub(auge).normalize());
                        const t = treffer(), bo = t && bodenPunkt();
                        if (!t || (bo && bo.d < t.d)) continue;                // der Boden davor ginge beim Antippen vor
                        const wert = Math.abs(Math.min(weit, 6) - 2.6) + 0.12 * Math.hypot(q.x - s.x, q.z - s.z) - q.bonus + (box.nebensache ? 1.2 : 0);      // Beine: lieber ins Gesicht schauen
                        if ((t.f.box === box || passt(t.f)) && t.d <= weit + 0.4) { (weit > 30 ? fern : moegl).push({ q, ziel, box, wert }); continue; }
                        if (weit > 30) continue;
                        // Liegt das Gesuchte bündig in einer Wand (Steckdose), trifft der Strahl zur Mitte die Wand zuerst –
                        // solche Plätze zählen, wenn es sonst keinen gibt; ebenso zur Not der nächste Platz überhaupt
                        const db = strahl.ray.intersectBox(box, treffPunkt) ? treffPunkt.distanceTo(auge) : Infinity;
                        not.push({ q, ziel, box, wert: wert + (db <= t.d + 0.08 ? 0 : 20 + weit) });
                    }
                }
            }
            moegl.sort((a, b) => a.wert - b.wert);
            not.sort((a, b) => a.wert - b.wert);
            // Nichts gefunden (riesige Hintergrundflächen wie Himmel und Gleisbett, die man nur an einer Lücke sieht):
            // von den festen Standplätzen aus rundum in sieben Höhen schauen, bis ein Tipp das Gesuchte träfe
            const faecher = () => {
                feste.sort((a, b) => Math.hypot(a.x - s.x, a.z - s.z) - Math.hypot(b.x - s.x, b.z - s.z));
                const richtung = new THREE.Vector3();
                for (const q of feste) {
                    if (!erreichbar(q)) continue;
                    auge.set(q.x, AUGE, q.z);
                    for (const n of [0, -0.35, 0.35, -0.7, 0.7, -1.0, 1.0]) for (let i = 0; i < 16; i++) {
                        const w = s.dreh + i * Math.PI / 8;
                        strahl.set(auge, richtung.set(-Math.sin(w) * Math.cos(n), Math.sin(n), -Math.cos(w) * Math.cos(n)));
                        const t = treffer(), bo = t && bodenPunkt();
                        if (t && t.d > 0.7 && passt(t.f) && !(bo && bo.d < t.d)) return { q, ziel: strahl.ray.at(t.d, new THREE.Vector3()), box: t.f.box };
                    }
                }
                return null;
            };
            const m = moegl.find(x => erreichbar(x.q)) || fern.sort((a, b) => a.wert - b.wert).find(x => erreichbar(x.q)) || faecher() || not.find(x => erreichbar(x.q));
            if (!m) return false;
            geheZu({ x: m.q.x, z: m.q.z, auf: m.ziel });
            if (sp) { markiere(id, 'tipp', 0, { still: true, box: m.box }); return true; }
            // Drumherum: kleiner Rahmen an der Stelle, auf die man schaut (nicht um die ganze Decke)
            const kl = new THREE.Box3().setFromCenterAndSize(m.ziel, new THREE.Vector3(0.7, 0.7, 0.7)).intersect(m.box);
            m.box.getSize(gr);
            const box = Math.max(gr.x, gr.y, gr.z) > 1.6 && !kl.isEmpty() ? kl : m.box;
            spots['~' + id] = { boxen: [box], rahmen: box.clone() };
            markiere('~' + id, 'tipp', 12000, { still: true });
            return true;
        }

        // ---------------- Schilder und Sprechblase (HTML über dem Bild, folgen dem Raum) ----------------
        const schilder = new Map(), schildBox = ui.querySelector('#r3-schilder');
        function schild(id, punkt, html, klasse, dauer) {
            schildWeg(id);
            const el = document.createElement('div');
            el.className = 'r3-schild ' + klasse;
            el.innerHTML = html;
            schildBox.appendChild(el);
            const e = { el, punkt, zeit: dauer ? setTimeout(() => schildWeg(id), dauer) : 0 };
            schilder.set(id, e);
            fordere();
            return e;
        }
        function schildWeg(id) {
            const e = schilder.get(id);
            if (!e) return;
            clearTimeout(e.zeit); e.el.remove(); schilder.delete(id);
        }
        let blase = null;                                     // { el, punkt }
        function aufSchirm(punkt, b, h) {
            v1.copy(punkt).project(kamera);
            return { x: (v1.x * 0.5 + 0.5) * b, y: (-v1.y * 0.5 + 0.5) * h, vorn: v1.z < 1 };
        }
        function legeUeberlagerungen() {
            const b = huelle.clientWidth, h = huelle.clientHeight;
            schilder.forEach(e => {
                const p = aufSchirm(e.punkt, b, h);
                e.el.style.display = p.vorn && !(e.weit && Math.hypot(e.punkt.x - s.x, e.punkt.z - s.z) > e.weit) ? '' : 'none';
                e.el.style.transform = `translate(calc(${p.x.toFixed(1)}px - 50%), calc(${p.y.toFixed(1)}px - 100% - 10px))`;
            });
            if (blase && blase.punkt) {
                const p = aufSchirm(blase.punkt, b, h);
                let x = p.vorn ? p.x : (p.x < b / 2 ? b * 0.94 : b * 0.06);
                x = Math.max(b * 0.06, Math.min(b * 0.94, x));
                // nie über den oberen Rand: lange Sätze brauchen mehr Platz als das feste Viertel, sonst fehlt die erste Zeile
                const oben = Math.min(h * 0.8, Math.max(h * 0.26, (blase.el.offsetHeight || 0) + 22));
                // … und nicht in den deutschen Untertitel der Geschichten hinein
                const ut = huelle.querySelector('.ge-titel') || (huelle.parentElement && huelle.parentElement.querySelector('.ge-titel'));
                const unten = ut && !ut.hidden && ut.offsetHeight ? Math.min(h * 0.86, ut.offsetTop - 16) : h * 0.86;
                const y = Math.max(oben, Math.min(unten, p.vorn ? p.y : h * 0.5));
                blase.el.style.left = x.toFixed(1) + 'px';
                blase.el.style.top = y.toFixed(1) + 'px';
                blase.el.classList.toggle('links', x > b * 0.52);
            }
        }

        // ---------------- Auskunft: Mitarbeiter nach einem Wort fragen ----------------
        // Der Bauplan meldet die Mitarbeiter (auskunft: [{ x, z, ry, kopfPunkt, stimme }]), die Texte stehen in
        // inhalt.auskunft. Antippen → hingehen → Wort wählen (keine Tastatur) → Antwort als Sprechblase:
        // Richtung von der Kundin aus gesehen (berechnet) + Platz des Wortes (aus dem Inhalt).
        const ausk = inhalt.auskunft, helfer = (ausk && plan.auskunft) || [];
        const FRAG_STUFEN = plan.auskunftStufen || ['entdecken', 'hoeren', 'einkaufen'];
        const fragbar = () => helfer.length > 0 && FRAG_STUFEN.includes(stufe);
        helfer.forEach((h, i) => flaechen.push({ frag: i, box: quader(h.x - 0.32, 0, h.z - 0.32, h.x + 0.32, 1.9, h.z + 0.32) }));
        const fragWoerter = ausk ? (inhalt.woerter || []).filter(w => ausk.orte[w.id] && spots[w.hotspot]) : [];
        const blaseEl = () => document.getElementById('blase'), blaseGram = () => document.getElementById('blase-gram');
        const gross = (t) => t.charAt(0).toUpperCase() + t.slice(1);
        let frage = null, redeZeit = 0;                       // frage: { i, h, ort, dreh, el } solange die Auswahl offen ist
        function fragezeichen() {                             // „?“ über den Köpfen: hier kann man fragen
            helfer.forEach((h, i) => {
                // nur in der Nähe (sonst scheinen sie durch die Regale) und nicht, solange man gerade jemanden fragt
                if (fragbar() && !frage) schild('frag ' + i, h.kopfPunkt.clone().setY(h.kopfPunkt.y - 0.06), '?', 'frag', 0).weit = 8;
                else schildWeg('frag ' + i);
            });
        }
        function rede(h, text) {                              // text: { ru, de }
            const b = blaseEl();
            if (!b) return;
            clearTimeout(redeZeit);
            b.innerHTML = '<span class="ru"></span>';
            b.dataset.de = text.de || '';
            G.satz(b.querySelector('.ru'), text.ru, { box: blaseGram(), stimme: h.stimme, de: text.de });
            if (G.blaseHoeren) G.blaseHoeren(b, text.ru, h.stimme);
            b.hidden = false;
            b.classList.remove('auf'); void b.offsetWidth; b.classList.add('auf');
            blase = { el: b, punkt: h.kopfPunkt };
            fordere();
        }
        function redeWeg() {
            clearTimeout(redeZeit);
            const b = blaseEl(), g = blaseGram();
            if (b && blase && blase.el === b) { b.hidden = true; if (g) g.hidden = true; blase = null; }
        }
        // Auswahl schließen; die Antwort bleibt noch eine Weile stehen, damit man sie unterwegs nachlesen kann
        function frageZu(sofort) {
            if (!frage) { if (sofort) redeWeg(); return; }
            frage.el.remove();
            frage = null;
            fragezeichen();
            if (sofort) redeWeg(); else { clearTimeout(redeZeit); redeZeit = setTimeout(redeWeg, 20000); }
        }
        function frageAn(i) {
            frageZu(true);
            const h = helfer[i];
            // Platz vor dem Mitarbeiter: auf der Seite, von der man kommt – von hinten gekommen, stellt man sich vor ihn
            let wx = s.x - h.x, wz = s.z - h.z;
            const vorn = { x: Math.sin(h.ry), z: Math.cos(h.ry) }, l = Math.hypot(wx, wz) || 1;
            if ((wx * vorn.x + wz * vorn.z) / l < 0.35) { wx = vorn.x; wz = vorn.z; } else { wx /= l; wz /= l; }
            const ort = { x: h.x + wx * 1.7, z: h.z + wz * 1.7 };
            schiebeRaus(ort, RADIUS + 0.06);
            const dreh = Math.atan2(-(h.x - ort.x), -(h.z - ort.z));
            geheZu({ x: ort.x, z: ort.z, auf: new THREE.Vector3(h.x, h.kopfPunkt.y - 0.25, h.z) });
            const el = document.createElement('div');
            el.className = 'r3-frage';
            el.innerHTML = `
              <button type="button" class="r3-frage-zu" title="Schließen" aria-label="Auswahl schließen">×</button>
              <div class="r3-frage-kopf"><span class="ru"></span><span class="de"></span></div>
              <div class="r3-frage-wahl"></div>
              <div class="r3-frage-nach" hidden>
                <button type="button" data-tat="nochmal">🔊 </button>
                <button type="button" data-tat="deutsch" title="Antwort auf Deutsch zeigen"><span class="flagge" aria-hidden="true"></span>Übersetzung</button>
                <button type="button" data-tat="weiter"></button>
                <button type="button" data-tat="danke" class="haupt"></button>
              </div>
              <p class="r3-frage-de" hidden></p>`;
            const teil = (q) => el.querySelector(q);
            const kopf = (ru, de) => { teil('.r3-frage-kopf .ru').textContent = ru; teil('.r3-frage-kopf .de').textContent = de; };
            const fragDe = (w) => ausk.frage.de.replace('{ist}', w.genus === 'pl' && w.de_zahl !== 'sg' ? 'sind' : 'ist').replace('{wort}', w ? w.de : '…');
            kopf(ausk.frage.ru.replace('{wort}', '…'), ausk.frage.de.replace('{ist}', 'ist').replace('{wort}', '…'));
            [['nochmal', ausk.nochmal], ['weiter', ausk.weiter], ['danke', ausk.dank]].forEach(([tat, t]) => {
                const k2 = teil(`[data-tat="${tat}"]`);
                k2.append(t.ru); k2.title = t.de;
            });
            const wahl = teil('.r3-frage-wahl');
            fragWoerter.forEach(w => {
                const k2 = document.createElement('button');
                k2.type = 'button'; k2.textContent = w.ru; k2.title = w.de;
                k2.addEventListener('click', () => antworte(w));
                wahl.appendChild(k2);
            });
            ui.appendChild(el);
            frage = { i, h, ort, dreh, el, antwort: null, nr: 0 };
            const hier = frage;
            fragezeichen();
            rede(h, ausk.gruss);
            Stimmen.sage(ausk.gruss.ru, h.stimme);

            async function antworte(w) {
                // Richtung: wo liegt die nächste Stelle des Wortes, vom Platz vor dem Mitarbeiter aus gesehen?
                let ziel = null, weit = Infinity;
                spots[w.hotspot].boxen.forEach(bx => { const c = bx.getCenter(new THREE.Vector3()), d = Math.hypot(c.x - ort.x, c.z - ort.z); if (d < weit) { weit = d; ziel = c; } });
                const vx = ziel.x - ort.x, vz = ziel.z - ort.z;
                const w2 = Math.atan2(-vx * Math.cos(dreh) + vz * Math.sin(dreh), -vx * Math.sin(dreh) - vz * Math.cos(dreh));    // > 0 = links
                const wo = weit < 3 ? 'nah' : Math.abs(w2) < 0.7 ? 'vorn' : Math.abs(w2) > 2.45 ? 'hinten' : w2 > 0 ? 'links' : 'rechts';
                const r = ausk.richtung[wo], p = ausk.orte[w.id];
                const antwort = { ru: `${gross(w.ru)}? ${r.ru} ${p.ru}`, de: `${gross(w.de)}? ${r.de} ${p.de}` };
                const text = ausk.frage.ru.replace('{wort}', w.ru), nr = ++hier.nr;
                hier.antwort = null;
                kopf(text, fragDe(w));
                wahl.hidden = true; teil('.r3-frage-nach').hidden = true; teil('.r3-frage-de').hidden = true;
                redeWeg();
                document.dispatchEvent(new CustomEvent('gorod-auskunft', { detail: { hotspot: w.hotspot } }));
                await Stimmen.sage(text);                     // die eigene Frage, mit der Erzählstimme
                if (frage !== hier || hier.nr !== nr) return;  // inzwischen weggegangen oder schon die nächste Frage
                hier.antwort = antwort;
                rede(h, antwort);
                teil('.r3-frage-nach').hidden = false;
                Stimmen.sage(antwort.ru, h.stimme);
            }
            teil('.r3-frage-zu').addEventListener('click', () => frageZu(true));
            teil('[data-tat="nochmal"]').addEventListener('click', () => { if (hier.antwort) Stimmen.sage(hier.antwort.ru, h.stimme); });
            teil('[data-tat="deutsch"]').addEventListener('click', () => { const d = teil('.r3-frage-de'); d.textContent = hier.antwort ? hier.antwort.de : ''; d.hidden = !d.hidden; });
            teil('[data-tat="weiter"]').addEventListener('click', () => {
                hier.nr++;
                kopf(ausk.frage.ru.replace('{wort}', '…'), ausk.frage.de.replace('{ist}', 'ist').replace('{wort}', '…'));
                wahl.hidden = false; teil('.r3-frage-nach').hidden = true; teil('.r3-frage-de').hidden = true;
            });
            teil('[data-tat="danke"]').addEventListener('click', async () => {
                frageZu(false);
                await Stimmen.sage(ausk.dank.ru);
                if (frage) return;
                rede(h, ausk.bitte);
                redeZeit = setTimeout(redeWeg, 2500);
                Stimmen.sage(ausk.bitte.ru, h.stimme);
            });
        }

        // ---------------- Bild für Bild ----------------
        let breite = 0, hoehe = 0;
        function groesse() {
            breite = huelle.clientWidth; hoehe = huelle.clientHeight;
            if (!breite || !hoehe) return;
            renderer.setPixelRatio(Math.min(devicePixelRatio, guete >= 3 ? 0.75 : guete >= 1 ? 1 : 1.5));
            renderer.setSize(breite, hoehe, false);
            kamera.aspect = breite / hoehe; kamera.updateProjectionMatrix();
            if (spiegel) {
                const f = guete === 0 ? 0.5 : 0.34;
                spiegel.ziel.setSize(Math.max(64, Math.round(breite * f)), Math.max(64, Math.round(hoehe * f)));
                spiegel.u.spiegelStaerke.value = guete >= 2 ? 0 : spiegel.staerke;
            }
            fordere(3);
        }
        const beobachter = new ResizeObserver(groesse);
        beobachter.observe(huelle);
        groesse();

        let laufId = 0, letzte = performance.now(), zeit = 0, aus = false;
        let langsam = 0, gemessen = 0, flott = 0;
        function schritt(jetzt) {
            laufId = requestAnimationFrame(schritt);
            const roh = (jetzt - letzte) / 1000;
            const dt = Math.max(0, Math.min(roh, 0.05));     // der erste Schritt nach dem Aufbau kann negativ sein (Bildzeit liegt vor „letzte“)
            letzte = jetzt; zeit += dt;
            let bewegt = false;

            const vor = (tasten.has('vor') ? 1 : 0) - (tasten.has('zurueck') ? 1 : 0);
            const drehen = (tasten.has('links') ? 1 : 0) - (tasten.has('rechts') ? 1 : 0);
            if (vor || drehen) {
                if (vor && frage) frageZu(false);
                weg = null; blickZiel = null;
                s.dreh += drehen * dt * 2.1;
                const v = vor * (tasten.has('renn') ? 4.6 : 2.4) * dt;
                s.x -= Math.sin(s.dreh) * v; s.z -= Math.cos(s.dreh) * v;
                s.gang += Math.abs(v); tritt();
                if (vor) s.neig *= Math.pow(0.2, dt);         // beim Gehen hebt sich der Blick wieder
                schiebeRaus();
                bewegt = true;
            } else if (weg) {
                const p = weg.punkte[0];
                const dx = p.x - s.x, dz = p.z - s.z, l = Math.hypot(dx, dz);
                const tempo = 3.1 * dt;
                const letzter = weg.punkte.length === 1;
                if (l <= tempo || l < 1e-6) {          // schon da: nie durch 0 teilen (sonst Standplatz NaN, leeres Bild)
                    s.x = p.x; s.z = p.z; weg.punkte.shift();
                    if (!weg.punkte.length) { if (weg.dreh !== undefined) blickZiel = { dreh: weg.dreh, neig: weg.neig }; weg = null; }
                } else {
                    s.x += dx / l * tempo; s.z += dz / l * tempo; s.gang += tempo; tritt();
                    // in Gehrichtung schauen; kurz vor dem Ziel schon zum Ziel drehen
                    const zielDreh = letzter && weg.dreh !== undefined && l < 1.3 ? weg.dreh : Math.atan2(-dx, -dz);
                    s.dreh += winkelNah(s.dreh, zielDreh) * Math.min(1, dt * 5);
                    s.neig += ((letzter && l < 1.3 ? weg.neig || 0 : 0) - s.neig) * Math.min(1, dt * 4);
                }
                bewegt = true;
            }
            if (blickZiel) {
                const dd = winkelNah(s.dreh, blickZiel.dreh), dn = blickZiel.neig - s.neig;
                s.dreh += dd * Math.min(1, dt * 6); s.neig += dn * Math.min(1, dt * 6);
                if (Math.abs(dd) < 0.002 && Math.abs(dn) < 0.002) blickZiel = null;
                bewegt = true;
            }
            if (Math.abs(zoomZiel - s.zoom) > 0.05) { s.zoom += (zoomZiel - s.zoom) * Math.min(1, dt * 9); kamera.fov = s.zoom; kamera.updateProjectionMatrix(); bewegt = true; }

            for (let i = laeufer.length - 1; i >= 0; i--) if (laeufer[i](dt, zeit) === false) laeufer.splice(i, 1);
            const pulst = marken.some(x => x.klasse === 'tipp');
            marken.forEach(mk => {
                mk.zeit += dt;
                if (spots[mk.hs].beweglich) {                 // Rahmen und Schild fahren mit (Gepäck auf dem Band)
                    mk.gruppe.children.forEach((g, i) => spots[mk.hs].boxen[i].getCenter(g.position));
                    if (mk.schild && mk.schildBox) { mk.schildBox.getCenter(mk.schild.punkt); mk.schild.punkt.y = mk.schildBox.max.y; }
                }
                if (mk.klasse !== 'tipp') return;
                const p = 1 + Math.sin(zeit * 7) * 0.035;
                mk.gruppe.children.forEach(g => { g.scale.setScalar(p); if (g.userData.pfeil) g.userData.pfeil.position.y += Math.cos(zeit * 9) * 0.004; });
            });

            if (!(bewegt || laeufer.length || pulst || bedarf > 0)) { gemessen = 0; return; }
            bedarf = Math.max(0, bedarf - 1);
            kamera.position.set(s.x, AUGE + Math.sin(s.gang * 6.5) * 0.016, s.z);
            kamera.rotation.set(s.neig, s.dreh, 0);
            kamera.updateMatrixWorld();
            if (plan.jedesBild) plan.jedesBild(dt, zeit, s);
            if (spiegel && guete < 2) zeichneSpiegel();
            renderer.render(szene, kamera);
            legeUeberlagerungen();

            // Reicht die Grafikkarte? Nur zählen, wenn mehrere Bilder nacheinander gezeichnet wurden
            if (bewegt && roh < 0.2) {
                gemessen++;
                if (gemessen > 12) {
                    if (roh > 0.024) langsam++; else flott++;
                    if (langsam > 45 && langsam > flott * 0.6 && guete < 3) {
                        guete++; st.raum3d_guete = guete; G.speichern();
                        langsam = 0; flott = 0; groesse();
                    } else if (langsam + flott > 400) { langsam = 0; flott = 0; }
                }
            } else gemessen = 0;
        }
        requestAnimationFrame(schritt);
        const lade = huelle.querySelector('.r3-laden');
        if (lade) lade.remove();

        // ---------------- Was der Kern sieht ----------------
        const raum = {
            beiKlick: null,
            beiName: null,           // (name, istBoden) – Drumherum wurde angetippt; 'still' = die Stufe sagt es selbst an
            markiere, entmarkiere,
            // Rahmen mit Pfeil um genau diese Stelle [x1, y1, z1, x2, y2, z2] – eins von mehreren gleichen Dingen (Porträt Puschkins)
            zeigeStelle(q, dauer = 12000) {
                const b = new THREE.Box3(new THREE.Vector3(q[0], q[1], q[2]), new THREE.Vector3(q[3], q[4], q[5]));
                spots['~stelle'] = { boxen: [b], rahmen: b };
                markiere('~stelle', 'tipp', dauer, { still: true });
            },
            // Auftrags-Stufe schaltet nur ihre Ziele ein (ids); alle anderen Ziele existieren dann nicht
            zieleSetzen(ids) { zielMenge = ids ? new Set(ids) : null; marken.slice().forEach(mk => { if (spots[mk.hs].ziel) entferne(mk); }); fordere(); },
            // Stufe beginnt: Antippen ein/aus, Standplatz der Stufe
            // ziele: die Stufe verlangt Ziele (Baustein-Eigenschaft `ziele: true`) – nur dann gibt es k.ziel-Flächen
            stufe(name, antippbar, ziele) {
                stufe = name; klickbar = !!antippbar; zielModus = !!ziele; zielMenge = Array.isArray(ziele) ? new Set(ziele) : null;
                frageZu(true);
                schilder.forEach((e, id) => schildWeg(id));
                marken.slice().forEach(entferne);
                fragezeichen();
                const o = plan.stufen && plan.stufen[name];
                if (o) geheZu(o);
                if (plan.stufe) plan.stufe(name);
                fordere();
            },
            // Sprechblase an den Kopf der Figur hängen (figurId aus reise.figuren / dialog.figuren)
            blaseAn(el, figurId) {
                const punkt = plan.figuren && plan.figuren[figurId];
                blase = { el, punkt: punkt || null };
                // Spricht jemand, zu dem man erst hingehen muss (vom Gepäckband zum Schalter), geht man hin
                const ort = plan.sprecherOrte && plan.sprecherOrte[figurId];
                if (ort && Math.hypot(ort.x - s.x, ort.z - s.z) > 1.5) geheZu(ort);
                fordere();
            },
            blaseWeg() { blase = null; },
            korb(inhaltKorb, liste) { if (plan.korb) { plan.korb(inhaltKorb, liste); fordere(); } },
            aktion(name, daten) { return plan.aktion ? plan.aktion(name, daten) : undefined; },
            geheZu,
            // Wartet, bis der Weg zu Ende ist (oder der Nutzer selbst steuert); nach `hoechstens` Sekunden steht man einfach dort
            async angekommen(ort, hoechstens = 7) {
                const bis = performance.now() + hoechstens * 1000;
                while (!aus && (weg || reist) && performance.now() < bis) await new Promise(r => setTimeout(r, 60));
                if (!aus && weg && ort) geheZu(ort, true);
            },
            fuehreZu,
            // für Tests und Messungen
            info: () => ({ aufrufe: renderer.info.render.calls, dreiecke: renderer.info.render.triangles, guete, x: s.x, z: s.z, dreh: s.dreh, neig: s.neig }),
            stelle(ort) { geheZu(ort, true); },
            // Prüfung „kommt das richtige Wort?“: Der Bauplan nennt sichtbare Dinge (plan.pruefPunkte → [{ x, y, z, r, soll, was }]);
            // zurück kommt, was davon gerade wirklich zu sehen ist (nichts Undurchsichtiges davor) und was ein Tipp darauf träfe.
            flaechen: () => flaechen.map(f => ({ wort: flaechenWort(f) || null, ziel: !!f.ziel, durch: f.durch || 0, min: f.box.min.toArray(), max: f.box.max.toArray() })),
            wegpunkte: () => wegpunkte.map(w => ({ ...w })),
            tippRichtig(weit = 4) {
                const punkte = plan.pruefPunkte ? plan.pruefPunkte() : [], erg = [], v = new THREE.Vector3(), B = 480, H = Math.max(1, Math.round(B / kamera.aspect));
                // Tiefenbild: was steht an jeder Bildstelle vorn? Durchsichtiges (Glas) zählt nicht
                const ziel = new THREE.WebGLRenderTarget(B, H), tiefe = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide }), weg = [];
                szene.traverseVisible(o => { if ((o.isMesh || o.isSprite) && [].concat(o.material).some(m => m.transparent)) weg.push(o); });
                const grund = szene.background, px = new Uint8Array(B * H * 4);
                weg.forEach(o => { o.visible = false; }); szene.overrideMaterial = tiefe; szene.background = null;
                renderer.setRenderTarget(ziel); renderer.clear(); renderer.render(szene, kamera); renderer.readRenderTargetPixels(ziel, 0, 0, B, H, px); renderer.setRenderTarget(null);
                weg.forEach(o => { o.visible = true; }); szene.overrideMaterial = null; szene.background = grund; ziel.dispose(); tiefe.dispose(); fordere(2);
                const { near, far } = kamera;
                for (const p of punkte) {
                    v.set(p.x, p.y, p.z);
                    if (v.distanceTo(kamera.position) > weit) continue;
                    const z = -v.clone().applyMatrix4(kamera.matrixWorldInverse).z; if (z < near) continue;
                    v.project(kamera); if (Math.abs(v.x) > 0.95 || Math.abs(v.y) > 0.95) continue;
                    const o = (Math.floor((v.y + 1) / 2 * H) * B + Math.floor((v.x + 1) / 2 * B)) * 4;
                    const d = (px[o] + px[o + 1] / 256 + px[o + 2] / 65536 + px[o + 3] / 16777216) / 255 * 255 / 256;
                    const vorn = near * far / (far - d * (far - near));
                    if (Math.abs(vorn - z) > p.r) continue;                                 // etwas anderes steht davor
                    strahl.setFromCamera(zeiger.set(v.x, v.y), kamera);
                    const t = treffer(), ist = t && (t.f.hs || (t.f.name && t.f.name.id));
                    erg.push({ was: p.was, soll: p.soll, ist: ist || null, ok: ist === p.soll, nx: +v.x.toFixed(2), ny: +v.y.toFixed(2) });
                }
                return erg;
            },
            // Was träfe ein Tipp an dieser Bildstelle (−1 … 1)? Für die Raster-Prüfung „kein Tipp ins Leere“
            // Prüfwerkzeug: echte Bildzeit in ms – nach jedem Bild wird auf die Grafikkarte gewartet
            messen(n = 40) {
                const gl = renderer.getContext(), px = new Uint8Array(4), w = [];
                for (let i = 0; i < n + 6; i++) {
                    const t = performance.now();
                    if (spiegel && guete < 2) zeichneSpiegel();
                    renderer.render(szene, kamera); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px);
                    if (i >= 6) w.push(performance.now() - t);
                }
                return { mittel: w.reduce((x, y) => x + y, 0) / n, max: Math.max(...w) };
            },
            tippTest(nx, ny) {
                zeiger.set(nx, ny); strahl.setFromCamera(zeiger, kamera);
                const t = treffer(), b = bodenPunkt();
                if (t && (!b || t.d < b.d)) return { hs: t.f.hs || null, name: t.f.name ? t.f.name.ru : null, frag: t.f.frag !== undefined, d: +t.d.toFixed(2) };
                const bn = b && bodenName(b.x, b.z);
                return b ? { boden: bn ? bn.ru : null } : null;
            },
            ende() {
                if (aus) return;
                aus = true;
                frageZu(true);
                cancelAnimationFrame(laufId);
                beobachter.disconnect();
                removeEventListener('keydown', runter); removeEventListener('keyup', hoch); removeEventListener('blur', loslassen);
                if (plan.ende) plan.ende();
                szene.traverse(o => {
                    if (o.geometry) o.geometry.dispose();
                    [].concat(o.material || []).forEach(mt => {
                        ['map', 'lightMap', 'emissiveMap', 'aoMap', 'roughnessMap', 'alphaMap', 'normalMap'].forEach(key => { if (mt[key]) mt[key].dispose(); });
                        mt.dispose();
                    });
                });
                entsorgen.forEach(x => x.dispose());
                renderer.dispose();
                renderer.forceContextLoss();
                huelle.remove();
                box.classList.remove('drei');
                if (offen === raum) offen = null;
            },
        };
        return raum;
    }

    // Fasst die festen Teile je Material zu einem Netz zusammen (wie in der Stadt): wenige Zeichenaufrufe.
    // Ausgenommen: userData.einzeln (samt allem darunter) und Instanzen.
    function verschmelze(wurzel) {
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
                (viele ? geo.groups : [{ start: 0, count: geo.attributes.position.count, materialIndex: 0 }]).forEach(gr => {
                    const mt = viele ? o.material[gr.materialIndex] : o.material;
                    const key = `${mt.uuid} ${+o.castShadow}${+o.receiveShadow}`;
                    if (!sorten.has(key)) sorten.set(key, { mt, wirft: o.castShadow, faengt: o.receiveShadow, teile: [] });
                    sorten.get(key).teile.push(FELDER.map(([name, n]) => geo.attributes[name].array.subarray(gr.start * n, (gr.start + gr.count) * n)));
                });
                weg.push(o);
                return;
            }
            o.children.slice().forEach(sammle);
        })(wurzel);
        weg.forEach(o => { o.removeFromParent(); o.geometry.dispose(); });
        sorten.forEach(({ mt, wirft, faengt, teile }) => {
            const geo = new THREE.BufferGeometry();
            FELDER.forEach(([name, n], f) => {
                const alle = new Float32Array(teile.reduce((sum, t) => sum + t[f].length, 0));
                let ab = 0;
                teile.forEach(t => { alle.set(t[f], ab); ab += t[f].length; });
                geo.setAttribute(name, new THREE.BufferAttribute(alle, n));
            });
            const n = new THREE.Mesh(geo, mt);
            n.castShadow = wirft; n.receiveShadow = faengt;
            wurzel.add(n);
        });
    }
})();
