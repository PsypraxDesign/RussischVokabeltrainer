// Herrenmode in 3D – was die Stufen im Raum auslösen: Aufräumen (Stück in der Hand, am Ziel aufgehängt/abgelegt),
// Einkleiden (Puppe), Anprobe (Vorhang, Spiegel), Maßatelier (Maßband, Stoffballen rollt aus), Scannen an der Kasse.
// Alle Aktionen sind „best effort“: ein Fehler hier darf das Gespräch der Stufe nie stören (die Bausteine fangen ihn ab).

export function aktionen(k, M, C, R, L) {
    const { THREE } = k;
    const Q = k.quader;
    const raum = () => (window.Gorod && Gorod.raum3d && Gorod.raum3d.offen()) || null;
    const schau = (ort) => { const r = raum(); if (r) r.geheZu(ort); };
    const weg = (g) => { if (!g) return; g.traverse(o => { if (o.geometry) o.geometry.dispose(); }); g.removeFromParent(); };
    const V = (x, y, z) => new THREE.Vector3(x, y, z);
    const A = {};

    // ------------------------------------------------------------------ Aufräumen
    let hand = null, abgelegt = [], belegt = {};
    const rodY = R.mantelstange.y;
    function ablegen(ziel, ding) {
        const { art, farbe } = ding;
        const n = belegt[ziel] = (belegt[ziel] || 0);
        belegt[ziel]++;
        const sz = (o) => M.stueck(art, farbe, { einzeln: true, ...o });
        let g = null;
        switch (ziel) {
            case 'ziel-veshalka': {
                const s = R.mantelstange.frei[n % 3];
                g = sz({ lage: 'buegel', x: s, y: rodY + 0.013, z: R.mantelstange.z, ry: 0.55 });
                break;
            }
            case 'ziel-kryuchok': {
                const h = R.haken[n % 2];
                if (art === 'muetze') {                                    // Mütze: Krempe zum Raum, Kopfteil an der Wand
                    g = sz({ lage: 'stehend', x: h.x + 0.1, y: h.y - 0.12, z: h.z });
                    g.rotation.set(0, 0, Math.PI / 2);
                } else {                                                   // Schal: hängt senkrecht an der Wand
                    g = sz({ lage: 'liegend', x: h.x + 0.03, y: h.y - 0.2, z: h.z });
                    g.rotation.order = 'YXZ'; g.rotation.set(Math.PI / 2, Math.PI / 2, 0);
                }
                break;
            }
            case 'ziel-polka': {
                const e = art === 'jeans' ? 0 : art === 'pulli' ? 1 : (n % 2);
                const f = R.regalFrei[e], hoehe = (belegt['polka' + e] = belegt['polka' + e] || 0);
                g = sz({ lage: 'gefaltet', x: f.x, y: f.y + hoehe, z: f.z, ry: 0.05 });
                belegt['polka' + e] += g.userData.h;
                break;
            }
            case 'ziel-stol': {
                const p = R.tischFrei[n % R.tischFrei.length];
                g = sz({ lage: 'liegend', x: p.x, y: R.tisch.y, z: p.z, ry: 0.6 * n });
                break;
            }
            case 'ziel-stul': {
                const hoehe = (belegt.stulh = belegt.stulh || 0);
                g = sz({ lage: 'gefaltet', x: R.stuhl.x, y: R.stuhl.y + hoehe, z: R.stuhl.z, ry: R.stuhl.ry });
                belegt.stulh += g.userData.h;
                break;
            }
            case 'ziel-korobka': {
                g = sz({ lage: 'liegend', x: R.korobka.x + (n % 2 ? 0.06 : -0.06), y: R.korobka.y + 0.01 * n, z: R.korobka.z, ry: Math.PI / 2 + 0.2 * n });
                break;
            }
            case 'ziel-yashchik': {
                const kst = R.kasten, z = kst.z1 + (n % 2 ? 0.7 : 0.2) * (kst.z2 - kst.z1) + 0.1;
                g = sz({ lage: art === 'schal' ? 'liegend' : 'gefaltet', x: kst.x, y: kst.y, z, ry: Math.PI / 2 });
                break;
            }
            case 'ziel-obuv': {
                const p = R.schuhFrei[n % R.schuhFrei.length];
                g = sz({ lage: 'stehend', x: p.x, y: p.y, z: p.z });
                g.rotation.order = 'YXZ'; g.rotation.set(p.rx, p.ry, 0);
                break;
            }
            case 'ziel-pol': {
                g = sz({ lage: 'stehend', x: -7.1 + 0.4 * (n % 3), y: 0.01, z: -3.0 - 0.1 * (n % 2), ry: 1.1 });
                break;
            }
            case 'ziel-stoyka': {
                const p = R.staender.frei[n % R.staender.frei.length];
                g = sz({ lage: 'buegel', x: p.x, y: p.y, z: p.z, ry: p.ry });
                break;
            }
            case 'ziel-maneken': {
                const liste = (belegt.puppe = (belegt.puppe || [])).concat([{ art, farbe }]);
                belegt.puppe = liste;
                R.puppe.zieheAn(R.puppeStandard.concat(liste));
                return;
            }
        }
        if (g) abgelegt.push(g);
        k.schattenNeu(); k.fordere();
    }
    function handWeg() { weg(hand); hand = null; }
    function raeumeAuf() {
        handWeg();
        abgelegt.forEach(weg); abgelegt = []; belegt = {};
        R.puppe.zieheAn(R.puppeStandard, true);
        k.schattenNeu(); k.fordere();
    }
    A.poryadok = (d) => {
        if (!d) { raeumeAuf(); return; }
        if (d.hand) { handWeg(); hand = M.handStueck(d.hand.art, d.hand.farbe, { x: 0.42, y: -0.3, z: -0.8 }); hand.traverse(o => { o.castShadow = false; }); k.fordere(); }
        if (d.ziel && d.ding) { handWeg(); ablegen(d.ziel, d.ding); }
    };

    // ------------------------------------------------------------------ Einkleiden
    A.naryad = (d) => {
        if (!d) { R.puppe.zieheAn(R.puppeStandard); k.fordere(); return; }
        R.puppe.zieheAn((d.teile || []).map(t => ({ art: t.art, farbe: t.farbe })));
        k.fordere();
    };
    A.naryad_hin = () => schau({ x: -1.3, z: 3.5, auf: V(-2.5, 1.05, 1.1) });

    // ------------------------------------------------------------------ Anprobe: Vorhang und Spiegel
    const kab = R.kabine[1];
    let vorhangOffen = true;
    A.vorhang_zu = () => { vorhangOffen = false; kab.vorhang(false); schau({ x: -5.3, z: -2.9, auf: V(-7.6, 1.3, -4.7) }); };
    A.vorhang_auf = () => { vorhangOffen = true; kab.vorhang(true); };
    const anprobe = (d, passt) => {
        const a = d && d.wer && d.wer.anprobe;
        if (!a) return;
        R.spiegel.zeige({ art: a.art, farbe: a.farbe, passt: passt ? undefined : a.passt });
        schau({ x: -5.3, z: -2.7, auf: V(-8.0, 1.35, -2.7) });
    };
    A.spiegel = (d) => anprobe(d, false);
    A.spiegel_passt = (d) => anprobe(d, true);
    A.spiegel_weg = () => { R.spiegel.weg(); k.fordere(); };

    // ------------------------------------------------------------------ Maßatelier: Maßband und Stoffballen
    const Tz = R.zuschneidetisch, P = R.portnoy;
    let band = null, tuch = null, rolle = null;
    function ateleWeg() { weg(band); band = null; weg(tuch); tuch = null; weg(rolle && rolle.g); rolle = null; }
    A.massband = () => {
        weg(band);
        const tex = k.bild('mu-massband', 512, 32, () => {});
        const geo = new THREE.PlaneGeometry(1, 0.05); geo.translate(0.5, 0, 0);
        band = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: tex, roughness: 0.6, side: THREE.DoubleSide }));
        band.rotation.x = -Math.PI / 2;
        band.userData.einzeln = true; band.castShadow = false;
        band.position.set(P.x - 0.17, 1.02, P.z + 0.33);
        k.szene.add(band);
        let t = 0;
        const mein = band;
        k.bewege((dt) => {
            t += dt;
            if (band !== mein) return false;
            const lang = t < 0.7 ? t / 0.7 : t < 2.6 ? 1 : Math.max(0, 1 - (t - 2.6) / 0.6);
            band.scale.x = Math.max(0.001, lang * 0.95);
            band.rotation.z = Math.sin(t * 2.2) * 0.12;                // das Band wandert über den Körper
            band.position.y = 1.02 + Math.sin(t * 1.4) * 0.09;
            if (t > 3.2) { weg(band); band = null; return false; }
        });
    };
    A.stoff = (d) => {
        const farbe = d && d.wer && d.wer.stoff;
        if (!farbe) return;
        ateleWeg();
        const x0 = Tz.x - 1.15, y = Tz.y;
        rolle = M.stoffballen(farbe, { x: x0, y, z: Tz.z, ry: Math.PI / 2, l: 0.95, r: 0.1, liegend: true, muster: 'tweed', einzeln: true });
        const geo = new THREE.PlaneGeometry(1, 0.93); geo.rotateX(-Math.PI / 2); geo.translate(0.5, 0, 0);
        tuch = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: new THREE.Color(farbe), roughness: 0.95 }));
        tuch.position.set(x0, y + 0.008, Tz.z); tuch.scale.x = 0.001; tuch.userData.einzeln = true; tuch.castShadow = false; tuch.receiveShadow = true;
        k.szene.add(tuch);
        const mein = tuch, laenge = 2.2;
        let t = 0;
        k.bewege((dt) => {
            t += dt;
            if (tuch !== mein) return false;
            const a = Math.min(1, t / 1.8), e = a * a * (3 - 2 * a);
            tuch.scale.x = Math.max(0.001, e * laenge);
            rolle.g.rotation.order = 'YXZ'; rolle.g.rotation.x = -e * laenge / 0.1;
            k.schattenNeu();
            if (a >= 1) return false;
        });
        k.fordere();
    };

    // ------------------------------------------------------------------ Kasse: scannen
    const KLEIDUNG = { 'костюм': 'anzug', 'галстук': 'krawatte', 'куртка': 'jacke', 'шапка': 'muetze', 'брюки': 'hose', 'рубашка': 'hemd', 'пальто': 'mantel', 'шарф': 'schal', 'джинсы': 'jeans', 'ремень': 'guertel', 'свитер': 'pulli', 'ботинки': 'schuhe', 'носки': 'socken' };
    const FARBE = [[/сер/, 'grau'], [/син/, 'blau'], [/ч[её]рн/, 'schwarz'], [/корич/, 'braun'], [/бел/, 'weiss'], [/беж/, 'beige'], [/красн/, 'rot'], [/зел[её]н/, 'gruen'], [/голуб/, 'hellblau']];
    const LAGE = { anzug: 'gefaltet', jacke: 'gefaltet', hose: 'gefaltet', hemd: 'gefaltet', mantel: 'gefaltet', jeans: 'gefaltet', pulli: 'gefaltet', schal: 'liegend', krawatte: 'liegend', guertel: 'liegend', socken: 'liegend', muetze: 'stehend', schuhe: 'stehend' };
    const ka = R.kasse;
    let scanner = null, scanLaeufer = [];
    function scannen({ nr = 0, text = '' }) {
        const plain = String(text).normalize('NFD').replace(/[̀-ͯ]/g, m => (m === '̆' ? m : '')).replace(/́/g, '');
        const w = plain.split(/[\s,]+/);
        const art = KLEIDUNG[w[0]] || 'pulli';
        const f = FARBE.find(([re]) => re.test(w[1] || '')) || [0, 'grau'];
        const cx = ka.quader.getCenter(V(0, 0, 0));
        const y = ka.oben;
        if (!scanner) {
            scanner = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 0.07), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.1, 0.6, 0.2) }));
            scanner.rotation.x = -Math.PI / 2; scanner.position.set(cx.x + 0.05, y + 0.004, 3.7);
            scanner.userData.einzeln = true; scanner.castShadow = false; k.szene.add(scanner);
        }
        const x = cx.x + 0.05, zA = 4.4, zS = 3.7, zB = 2.9;
        const s = M.stueck(art, f[1], { lage: LAGE[art], einzeln: true, x, y, z: zA, ry: -Math.PI / 2 });
        s.scale.setScalar(0.8);
        let t = 0;
        k.bewege((dt) => {
            t += dt;
            const a = Math.min(1, t / 0.5), b = Math.max(0, Math.min(1, (t - 0.55) / 0.5));
            s.position.z = t < 0.55 ? zA + (zS - zA) * a : zS + (zB - zS) * b;
            s.position.y = y + (b > 0.7 ? -(b - 0.7) * 0.8 : 0);
            const blitz = t > 0.45 && t < 0.62;
            scanner.material.color.setRGB(blitz ? 0.5 : 0.1, blitz ? 3 : 0.6, blitz ? 0.9 : 0.2);
            k.schattenNeu();
            if (t > 1.1) { weg(s); scanner.material.color.setRGB(0.1, 0.6, 0.2); return false; }
        });
    }
    A.scannen = (d) => scannen(d || {});

    // ------------------------------------------------------------------ Verteiler
    const ALLES = ['vorhang_auf', 'spiegel_weg'];
    A.dispatch = (name, daten) => {
        if (A[name] && name !== 'dispatch') { A[name](daten); return true; }
        return false;
    };
    A.zuruecksetzen = () => {
        raeumeAuf(); ateleWeg();
        kab.vorhang(true, true); R.spiegel.weg();
        k.schattenNeu(); k.fordere();
    };
    return A;
}
