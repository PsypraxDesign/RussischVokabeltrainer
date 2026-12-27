// Gemeinsamer Bauplan für die Zimmer des Wohnhauses (Schlafzimmer … Garten). Ein Zimmer-Modul braucht nur:
//   import { zimmer } from '/static/raum3d_zimmer.js';
//   const z = zimmer('spalnya');                       // oder zimmer('spalnya', (k, h) => ({ jedesBild(dt, zeit, s) {…}, aktion(name, d) {…}, ende() {…} }))
//   export const vorab = z.vorab; export default z.baue;
// Modell, Licht, Klickflächen und Hindernisse: module/dom/modell/<id>.zug|.json|_licht.webp (werkzeuge/haus_blender/LIESMICH.md).
// Standplätze und Figuren: inhalt.raum (werkzeuge/haus/<id>.py): { start, orte, figuren: { mama: { x, z, ry, sitzt, … } }, himmel? }.
//
// Aktionen (Baustein „Geschichten“): figuren { mama: { x, z, ry, sitzt, arme, podest, weg } | null } stellt Figuren um (null = Ausgangslage),
//   schau 'mama' führt vor die Figur · licht 'nacht' | 'abend' | 'morgen' | null färbt den Raum ein.
import { ladeModelle, stelleAuf } from '/static/raum3d_modell.js';
import { leute } from '/static/raum3d_leute.js';

const PI = Math.PI;
const FARBE = (f) => (typeof f === 'string' ? parseInt(f.slice(1), 16) : f);
const LICHT = { nacht: 'rgba(10,16,52,.58)', abend: 'rgba(120,52,20,.26)', morgen: 'rgba(255,196,120,.16)' };

export function zimmer(id, eigenes) {
    let daten = null, plan = null;
    return {
        async vorab() {
            const [d, p] = await Promise.all([daten || ladeModelle('/module/dom/modell/', [id]), fetch(`/module/dom/modell/${id}.json`, { cache: 'no-cache' }).then(r => r.json())]);
            daten = d; plan = p;
        },
        baue(k) {
            const { THREE, inhalt } = k, R = inhalt.raum || {}, [x1, , z1, x2, h, z2] = plan.raum;
            const modelle = stelleAuf(k, daten), { mensch, schaut } = leute(k);
            const worte = new Set((inhalt.woerter || []).map(w => w.id));
            const marke = (w) => (worte.has(w) ? 'hs-' + w : w);
            const A = inhalt.auftrag || {}, ziele = new Set(Object.keys(A.ziele || {}));
            const G = R.grenzen || [x1 + 0.3, z1 + 0.3, x2 - 0.3, z2 - 0.3];
            k.grenzen(...G);

            // ---------------- Wege: Raster freier Punkte, das zusammenhängt
            const hind = plan.hindernisse.concat(R.hindernisse || []);
            const sperren = hind.map(q => k.hindernis(...q));      // änderbar: eine Schranke, die aufgeht, gibt den Weg frei
            const kaesten = [];                                    // [wort, Quader] aller Klickflächen des Modells, für bewegliche Teile
            const frei = (x, z, r) => !hind.some(q => x > q[0] - r && x < q[2] + r && z > q[1] - r && z < q[3] + r);
            let punkte = [], SCHRITT = R.raster || 0.75;            // R.raster: große Plätze mit weiterem Netz (Kreml: 3 m)
            for (const eng of [0.36, 0.3]) for (let zuViel = true; zuViel; SCHRITT *= zuViel ? 1.1 : 1) {      // höchstens 90 Punkte: in großen Sälen das Netz gleichmäßig weiter, nicht eine Seite weglassen
                if (punkte.length > 14 && punkte.length <= 90) break;
                punkte = [];
                const n = Math.max(2, Math.round((G[2] - G[0]) / SCHRITT)), m = Math.max(2, Math.round((G[3] - G[1]) / SCHRITT));
                for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) {
                    const x = G[0] + (G[2] - G[0]) * i / n, z = G[1] + (G[3] - G[1]) * j / m;
                    if (frei(x, z, eng) && !punkte.some(p => Math.hypot(p[0] - x, p[1] - z) < 0.3)) punkte.push([x, z]);
                }
                zuViel = punkte.length > 90;
            }
            (R.wegpunkte || []).forEach(p => punkte.push(p));
            punkte.slice(0, 90).forEach(p => k.wegpunkt(...p));

            // ---------------- Klickflächen
            const platz = (b) => {                              // ein Standplatz gut einen Meter davor
                const mx = (b[0] + b[3]) / 2, mz = (b[2] + b[5]) / 2;
                const weit = Math.max(1.1, ((b[1] + b[4]) / 2 - 1.65) * 1.2);     // Hohes braucht Abstand, sonst schaut man nur nach oben
                let best = null, wert = Infinity;
                punkte.forEach(([x, z]) => {
                    const dx = Math.max(b[0] - x, 0, x - b[3]), dz = Math.max(b[2] - z, 0, z - b[5]), d = Math.hypot(dx, dz), w = Math.abs(d - weit) + 0.15 * Math.hypot(x - mx, z - mz);
                    if (w < wert) { wert = w; best = [x, z]; }
                });
                return best || undefined;
            };
            // Flächen dicht unter der Bodenebene (Feld, Wasser draußen): anheben, sonst antwortet dort der gedachte Boden statt ihres Wortes
            const heb = (b) => { if (b[4] > -0.05 && b[4] <= 0 && b[4] - b[1] < 0.05) b[4] = 0.001; };
            plan.flaechen.forEach(f => heb(f.box)); (plan.stuecke || []).forEach(([, ...b], i) => { heb(b); plan.stuecke[i] = [plan.stuecke[i][0], ...b]; });
            plan.flaechen.forEach(f => {
                const box = k.quader(...f.box), von = f.von || platz(f.box), z = 'ziel-u-' + f.wort;
                kaesten.push([f.wort, box]);
                if (worte.has(f.wort)) k.hotspot('hs-' + f.wort, box, von);
                else k.zone(f.wort, box, { durch: f.durch || 0 });
                if (ziele.has(z)) k.ziel(z, box, von);
            });

            (plan.stuecke || []).forEach(([w, ...b]) => { const q = k.quader(...b); kaesten.push([w, q]); k.ding(marke(w), q); });      // jedes Bauteil einzeln: der Tipp trifft das Ding selbst

            // ---------------- Aussicht vor den Fenstern (1,6 m draußen), im Garten eine Himmelskuppel
            // je Wand ein Bild, seitlich gespiegelt weit über das Fenster hinaus: sonst schaut man schräg daran vorbei ins Schwarze
            const waende = new Set();
            (plan.aussicht || []).forEach((f, i) => {
                if (waende.has(f.wand + f.art)) return;
                waende.add(f.wand + f.art);
                const alle = plan.aussicht.filter(q => q.wand === f.wand && q.art === f.art), RAND = 8, HOCH = 2;
                const a1 = Math.min(...alle.map(q => q.a[0])) - RAND, a2 = Math.max(...alle.map(q => q.a[1])) + RAND, am = (f.a[0] + f.a[1]) / 2;
                const b = (f.a[1] - f.a[0]) + 4.2, ho = (f.y[1] - f.y[0]) + 2.8, w = 1024, hh = Math.round(w * ho / b);
                const tex = k.bild(`aussicht-${f.art}-${i}`, w, hh, (c) => malAussicht(c, w, hh, f.art, i + 3));
                tex.wrapS = THREE.MirroredRepeatWrapping; tex.wrapT = THREE.ClampToEdgeWrapping; tex.needsUpdate = true;
                const geo = new THREE.PlaneGeometry(a2 - a1, ho + 2 * HOCH), uv = geo.attributes.uv, dreht = f.wand === 'S' || f.wand === 'W' ? -1 : 1;      // von innen gesehen läuft a dort von rechts nach links
                for (let j = 0; j < uv.count; j++) uv.setXY(j, 0.5 + ((uv.getX(j) - 0.5) * (a2 - a1) + dreht * ((a1 + a2) / 2 - am)) / b, 0.5 + (uv.getY(j) - 0.5) * (ho + 2 * HOCH) / ho);
                const n = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tex, toneMapped: false })), y = f.ort[1], d = 1.6, m = (a1 + a2) / 2;
                const x = f.wand === 'N' || f.wand === 'S' ? m : f.ort[0], z = f.wand === 'N' || f.wand === 'S' ? f.ort[2] : m;
                n.position.set(x + ({ W: -d, O: d }[f.wand] || 0), y + 0.25, z + ({ N: -d, S: d }[f.wand] || 0));
                n.rotation.y = { N: 0, S: PI, W: PI / 2, O: -PI / 2 }[f.wand];
                n.userData.einzeln = true; k.szene.add(n);
            });
            if (R.himmel) {
                const tex = k.bild('himmel', 1024, 512, (c) => (R.himmelArt === 'weisse_nacht' ? malWeisseNacht : malHimmel)(c, 1024, 512));
                const n = new THREE.Mesh(new THREE.SphereGeometry(R.himmel === 'weit' ? 85 : 70, 32, 16, 0, PI * 2, 0, PI * 0.56), new THREE.MeshBasicMaterial({ map: tex, side: THREE.BackSide, toneMapped: false, fog: false }));
                n.position.set((x1 + x2) / 2, -2, (z1 + z2) / 2); n.userData.einzeln = true; k.szene.add(n);
                // 'weit' (lange Straße): die Kuppel wandert mit, sonst schneidet die Kamera (far 90) ein dunkles Loch hinein
                if (R.himmel === 'weit') n.onBeforeRender = (r, s, kamera) => { n.position.x = kamera.position.x; n.position.z = kamera.position.z; n.updateMatrixWorld(); };
            }

            // ---------------- Figuren: je Haltung einmal gebaut, wandern in den Geschichten; weicher Schatten unter den Füßen
            const figuren = {}, koepfe = {}, sichtbar = [];      // o.weg: erst eine Geschichte holt die Figur herein
            const schattenBild = k.bild('fusschatten', 64, 64, (c) => { const g = c.createRadialGradient(32, 32, 3, 32, 32, 32); g.addColorStop(0, 'rgba(20,14,8,.5)'); g.addColorStop(1, 'rgba(20,14,8,0)'); c.fillStyle = g; c.fillRect(0, 0, 64, 64); });
            const schattenMat = new THREE.MeshBasicMaterial({ map: schattenBild, transparent: true, depthWrite: false });
            Object.entries(R.figuren || {}).forEach(([name, o]) => {
                const f = figuren[name] = { grund: o, arten: {}, box: k.quader(0, 0, 0, 0.01, 0.01, 0.01), beine: k.quader(0, 0, 0, 0.01, 0.01, 0.01) };
                f.box.genau = f.beine.genau = () => f.jetzt && f.jetzt.g;
                f.beine.nebensache = true; f.box.kopf = true;          // Hinführen schaut ins Gesicht
                f.schatten = new THREE.Mesh(new THREE.PlaneGeometry(0.85, 0.7), schattenMat); f.schatten.rotation.x = -PI / 2; f.schatten.userData.einzeln = true; k.szene.add(f.schatten);
                koepfe[name] = new THREE.Vector3();
                const wort = o.wort || name;                    // antippbar wie jedes andere Ding: Wort der Stufen oder Drumherum
                if (o.weg) return stelle(name);                 // nur in Geschichten zu sehen
                if (worte.has(wort)) { k.hotspot('hs-' + wort, f.box, [o.x, o.z + 1.2]); k.hotspot('hs-' + wort, f.beine, [o.x, o.z + 1.2]); k.beweglich('hs-' + wort); } else { k.zone(wort, f.box); k.zone(wort, f.beine); }
                k.ding(marke(wort), f.box); k.ding(marke(wort), f.beine);
                if (ziele.has('ziel-u-' + wort)) k.ziel('ziel-u-' + wort, f.box, [o.x, o.z + 1.2]);
            });
            function stelle(name, dazu) {
                const f = figuren[name];
                if (!f) return;
                const o = { ...f.grund, ...(dazu || {}) }, art = `${!!o.sitzt}|${o.arme || ''}`, s = o.gross || 1;
                Object.values(f.arten).forEach(m => { m.g.visible = false; });
                const weg = !!o.weg;
                f.schatten.visible = !weg && !o.podest;
                if (weg) { f.box.makeEmpty(); f.beine.makeEmpty(); f.jetzt = null; return; }
                if (!f.arten[art]) {
                    const w = { ...o, x: 0, z: 0, ry: 0, podest: 0 };
                    ['oben', 'aermel', 'hose', 'haar', 'haut', 'tuch', 'schuerze', 'latz', 'kragen', 'krawatte', 'halstuch', 'muetze'].forEach(q => { if (w[q] !== undefined) w[q] = FARBE(w[q]); });
                    f.arten[art] = mensch(w);
                }
                const m = f.arten[art], tief = o.sitzt ? 0.36 * s : 0, y = (o.podest || 0);
                m.g.visible = true; m.g.position.set(o.x, y, o.z); m.g.rotation.y = o.ry || 0; m.g.scale.setScalar(s);
                m.x = o.x; m.z = o.z; m.ry = o.ry || 0;
                f.jetzt = m; f.schatten.position.set(o.x + (o.sitzt ? Math.sin(o.ry || 0) * 0.25 : 0), 0.015, o.z + (o.sitzt ? Math.cos(o.ry || 0) * 0.25 : 0));
                // zwei Quader, eng am Körper: Rumpf mit Kopf, und Beine (im Sitzen nach vorn) – daneben bleibt alles antippbar
                const hoch = 1.72 * s - tief + y, S = Math.sin(o.ry || 0), C = Math.cos(o.ry || 0), q = (b, br, v1, v2, y1, y2) => {
                    const e = [[-br, v1], [br, v1], [-br, v2], [br, v2]].map(([a, v]) => [o.x + (a * C + v * S) * s, o.z + (-a * S + v * C) * s]);
                    b.min.set(Math.min(...e.map(p => p[0])), y1, Math.min(...e.map(p => p[1]))); b.max.set(Math.max(...e.map(p => p[0])), y2, Math.max(...e.map(p => p[1])));
                };
                const huefte = y + (o.sitzt ? 0.46 : 0.86) * s;
                q(f.box, 0.24, -0.13, o.arme === 'vor' ? 0.34 : 0.13, huefte, hoch); q(f.beine, 0.17, -0.12, o.sitzt ? 0.6 : 0.16, y, huefte + (o.sitzt ? 0.17 * s : 0));
                koepfe[name].set(o.x, hoch + 0.14, o.z);
                k.fordere(2);
            }
            const alle = (lagen) => {
                Object.keys(figuren).forEach(n => stelle(n, lagen && lagen[n]));
                sichtbar.length = 0; Object.values(figuren).forEach(f => { if (f.jetzt) sichtbar.push(f.jetzt); });
            };
            alle(null);

            // ---------------- Lichtstimmung der Geschichten
            const schleier = document.createElement('div');
            schleier.className = 'zi-licht'; k.huelle.prepend(schleier);
            const canvas = k.renderer.domElement; canvas.after(schleier);
            const licht = (art) => { schleier.style.background = LICHT[art] || 'transparent'; };

            // Wer spricht, kommt ins Bild: ein freier Platz gut zwei Meter vor dem Gesicht, ohne Möbel oder andere Figuren dazwischen
            const strahl = new THREE.Ray(), hilf = new THREE.Vector3(), traf = new THREE.Vector3();
            function schauAuf(name) {
                const f = figuren[name];
                if (!f || !f.jetzt) return false;
                const m = f.jetzt, kopf = koepfe[name].clone(); kopf.y -= 0.3;
                const sperren = (plan.stuecke || []).map(([, ...b]) => k.quader(...b)).concat(Object.values(figuren).filter(q => q !== f && q.jetzt).map(q => q.box));
                let best = null, wert = Infinity;
                const ring = R.raster ? Array.from({ length: 16 }, (_, i) => [m.x + Math.sin(i * PI / 8) * 2.4, m.z + Math.cos(i * PI / 8) * 2.4]).filter(([x, z]) => frei(x, z, 0.36) && x > G[0] && x < G[2] && z > G[1] && z < G[3]) : [];
                punkte.concat(ring).forEach(([x, z]) => {
                    const dx = x - m.x, dz = z - m.z, d = Math.hypot(dx, dz);
                    if (d < 1.15) return;
                    let w = Math.abs(d - 2.1) + 1.1 * (1 - (dx * Math.sin(m.ry) + dz * Math.cos(m.ry)) / d);
                    hilf.set(x, 1.65, z); strahl.origin.copy(hilf); strahl.direction.copy(kopf).sub(hilf); const weit = strahl.direction.length(); strahl.direction.normalize();
                    if (sperren.some(b => strahl.intersectBox(b, traf) && traf.distanceTo(hilf) < weit - 0.3)) w += 3;
                    if (w < wert) { wert = w; best = [x, z]; }
                });
                if (best) k.geheZu({ x: best[0], z: best[1], auf: kopf });
                return !!best;
            }

            const mehr = (eigenes && eigenes(k, { plan, modelle, stelle, koepfe, sperren, kaesten, THREE })) || {};
            const start = R.start, grund = R.boden || 'pol', fl = R.boeden || [];
            // R.boeden = [[wort, x1, z1, x2, z2], …]: mehrere Böden (Rasen, Weg, Pflaster), der erste passende gilt
            const boden = fl.length ? (x, z) => (fl.find(q => x >= q[1] && x <= q[3] && z >= q[2] && z <= q[4]) || [grund])[0] : grund;
            return {
                start, boden, orte: R.orte || [], orteHilfe: 'oben den <strong>Platz</strong> wählen',
                ansicht: Object.fromEntries(Object.entries(R.ansicht || {}).map(([w, o]) => [w, typeof o === 'number' ? R.orte[o] : o])),      // wort → Aussichtspunkt fürs Hinführen
                zielVomStueck: true,                             // Aufträge: das angetippte Ding selbst entscheidet (raum3d.js, treffer)
                stufen: { entdecken: start, hoeren: start, ...(mehr.stufen || {}) }, figuren: koepfe,
                umgebungVon: [(x1 + x2) / 2, 1.6, (z1 + z2) / 2], umgebungStaerke: R.helligkeit || 1.0,
                stufe(name) { alle(null); licht(null); if (mehr.stufe) mehr.stufe(name); },
                aktion(name, d) {
                    if (name === 'figuren') { alle(d); if (mehr.figuren) mehr.figuren(d); return true; }
                    if (name === 'schau') return schauAuf(d);
                    if (name === 'licht') { licht(d); return true; }
                    return mehr.aktion ? mehr.aktion(name, d) : undefined;
                },
                jedesBild(dt, zeit, s) { schaut(sichtbar, dt, s); if (mehr.jedesBild) mehr.jedesBild(dt, zeit, s); },
                // Stellen auf den Dingen aus dem Modell: raum_pruefen.js --woerter fragt, ob dort das richtige Wort kommt
                pruefPunkte: () => (plan.pruef || []).map(([x, y, z, w]) => ({ x, y, z, r: 0.05, was: w, soll: marke(w) })),
                ende() { if (mehr.ende) mehr.ende(); schleier.remove(); },
                fertig() {
                    const sp = R.spiegel || [(x1 + x2) / 2, Math.min(1.5, h / 2), (z1 + z2) / 2];
                    modelle.spiegelungen({ [id]: sp }, { weit: R.himmel ? 80 : 14, kasten: R.himmel ? {} : { [id]: [[x1, 0, z1], [x2, h, z2]] } });
                    if (mehr.fertig) mehr.fertig();
                },
            };
        },
    };
}

// ---------------------------------------------------------------- Malen: Sommergarten, Straße, Himmel, Abend
function zufall(s) { const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; for (let i = 0; i < 6; i++) r(); return r; }
const kreis = (c, x, y, r, f) => { c.fillStyle = f; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); };
function wolken(c, w, h, r, n, hoch) {      // weiche Bäusche: unten flach und bläulich, oben aufgetürmt; kleiner zum Horizont hin
    const bausch = (x, y, q, f, a) => [-w, 0, w].forEach(d => {      // am Bildrand auf der anderen Seite weiter (Kuppel ohne Naht)
        if (x + d + q < 0 || x + d - q > w) return;
        const v = c.createRadialGradient(x + d, y, 0, x + d, y, q);
        [[0, a], [0.5, a * 0.8], [0.8, a * 0.25], [1, 0]].forEach(([t, b]) => v.addColorStop(t, `rgba(${f},${b})`)); c.fillStyle = v; c.fillRect(x + d - q, y - q, q * 2, q * 2);
    });
    for (let i = 0; i < n; i++) {
        const hoehe = r(), x = (i + 0.2 + r() * 0.6) / n * w, y = h * (0.08 + hoehe * hoch), g = (1.25 - hoehe * 0.75) * (20 + r() * 16), m = 7 + Math.floor(r() * 4), teile = [];
        for (let k = 0; k < m; k++) { const t = (k + 0.5) / m, auf = Math.sin(t * Math.PI); teile.push([x + (t - 0.5) * g * 5.2, y - auf * g * (0.35 + r() * 0.75), g * (0.5 + auf * (0.45 + r() * 0.45))]); }
        teile.forEach(([a, b, q]) => bausch(a, b + q * 0.32, q, '168,190,214', 0.55));
        teile.forEach(([a, b, q]) => bausch(a, b, q * 0.95, '255,255,255', 0.85));
    }
}
function malAussicht(c, w, h, art, saat) {
    const r = zufall(saat * 71 + 5), abend = art === 'abend', g = c.createLinearGradient(0, 0, 0, h * 0.75);
    (abend ? ['#33406f', '#c9807a', '#f3c08a'] : ['#6fb0e2', '#b7dbf0', '#eaf4f2']).forEach((f, i) => g.addColorStop(i / 2, f)); c.fillStyle = g; c.fillRect(0, 0, w, h);
    if (!abend) wolken(c, w, h, r, art === 'himmel' ? 9 : 4, art === 'himmel' ? 0.7 : 0.3);
    if (art === 'himmel') {                                    // unterm Dach: nur Wipfel und Dächer ganz unten
        for (let i = 0; i < 22; i++) kreis(c, r() * w, h * (0.97 + r() * 0.06), 26 + r() * 40, ['#4f8748', '#5f9a52', '#447a42'][i % 3]);
        return;
    }
    const D = abend ? ['#3d4a4a', '#46524a', '#38443f'] : ['#7fae6c', '#6da05f', '#8bb877'];
    for (let i = 0; i < 26; i++) kreis(c, r() * w, h * (0.56 + r() * 0.05), 26 + r() * 40, D[i % 3]);              // Waldrand
    const w2 = c.createLinearGradient(0, h * 0.58, 0, h); (abend ? ['#5a6248', '#3c4634'] : ['#a5cb72', '#6fa04c']).forEach((f, i) => w2.addColorStop(i, f)); c.fillStyle = w2; c.fillRect(0, h * 0.6, w, h);
    if (art === 'strasse') {
        c.fillStyle = '#8e8f93'; c.fillRect(0, h * 0.74, w, h * 0.1); c.fillStyle = '#eceadf'; for (let x = 0; x < w; x += 90) c.fillRect(x, h * 0.785, 46, 5); c.fillStyle = '#cfc8b8'; c.fillRect(0, h * 0.84, w, h * 0.035);
        [['#d98c5f', '#7c3a30'], ['#e8d39a', '#5c4a44'], ['#a9c3cf', '#8a3b2f']].forEach(([wa, da], i) => { const x = w * (0.18 + i * 0.32), y = h * 0.72, q = 120; c.fillStyle = wa; c.fillRect(x - q * 0.6, y - q * 0.75, q * 1.2, q * 0.75); c.fillStyle = da; c.beginPath(); c.moveTo(x - q * 0.75, y - q * 0.72); c.lineTo(x, y - q * 1.35); c.lineTo(x + q * 0.75, y - q * 0.72); c.fill(); c.fillStyle = '#fbf4dc'; [-0.4, 0.12].forEach(d => { c.fillRect(x + d * q, y - q * 0.55, q * 0.28, q * 0.3); }); });
    } else {
        c.fillStyle = abend ? '#6a5a4c' : '#d9b98a'; for (let x = 0; x < w; x += 26) { c.fillRect(x, h * 0.6, 19, h * 0.09); c.beginPath(); c.moveTo(x, h * 0.6); c.lineTo(x + 9.5, h * 0.585); c.lineTo(x + 19, h * 0.6); c.fill(); } c.fillRect(0, h * 0.625, w, 7);
        [[0.16, 0.8, 190], [0.83, 0.77, 170]].forEach(([x, y, q]) => { c.fillStyle = '#6a4a34'; c.fillRect(x * w - q * 0.05, y * h - q * 0.6, q * 0.1, q * 0.6); for (let i = 0; i < 14; i++) kreis(c, x * w + (r() - 0.5) * q * 0.8, y * h - q * (0.6 + r() * 0.6), q * (0.14 + r() * 0.1), abend ? '#3a4a38' : ['#4f8f48', '#5fa052', '#6fae5c'][i % 3]); if (!abend) for (let i = 0; i < 12; i++) kreis(c, x * w + (r() - 0.5) * q * 0.95, y * h - q * (0.55 + r() * 0.6), 6, '#d8433a'); });
        if (!abend) for (let i = 0; i < 120; i++) kreis(c, r() * w, h * (0.78 + r() * 0.22), 3 + r() * 4, ['#fff', '#f2c94c', '#e88a9a', '#b98ad8'][i % 4]);
    }
}
function malWeisseNacht(c, w, h) {      // weiße Nacht: blasses Blau oben, rosa-goldener Horizont (liegt bei etwa 0,89 h)
    const g = c.createLinearGradient(0, 0, 0, h);
    [[0, '#7d92c2'], [0.45, '#a7b3d5'], [0.64, '#cfc0d8'], [0.77, '#eebdb6'], [0.87, '#f9d29a'], [1, '#e9cbb4']].forEach(([a, f]) => g.addColorStop(a, f)); c.fillStyle = g; c.fillRect(0, 0, w, h);
    const r = zufall(91);
    for (let i = 0; i < 34; i++) {      // lange, flache Wolkenstreifen, unten von der Sonne angestrahlt
        const x = r() * w, y = h * (0.45 + r() * 0.37), breit = 40 + r() * 120, farbe = y > h * 0.68 ? '255,176,140' : '226,170,196';
        [-w, 0, w].forEach(d => { c.save(); c.translate(x + d, y); c.scale(breit, breit * (0.05 + (i % 3) * 0.02)); const v = c.createRadialGradient(0, 0, 0, 0, 0, 1); v.addColorStop(0, `rgba(${farbe},0.75)`); v.addColorStop(1, `rgba(${farbe},0)`); c.fillStyle = v; c.fillRect(-1, -1, 2, 2); c.restore(); });
    }
}
function malHimmel(c, w, h) {
    const g = c.createLinearGradient(0, 0, 0, h); [['0', '#4f94d6'], ['0.55', '#9ccaea'], ['0.86', '#e2f0f2'], ['1', '#dcead6']].forEach(([a, f]) => g.addColorStop(+a, f)); c.fillStyle = g; c.fillRect(0, 0, w, h);
    wolken(c, w, h, zufall(77), 12, 0.6);
}
