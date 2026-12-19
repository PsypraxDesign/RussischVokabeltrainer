// Küche in 3D – alle Speisen, Zutaten und Küchengeräte als kleine gemalte Modelle (Agent F).
//   const sp = speisen(k);      // k.THREE genügt
//   sp.ding(id)        – Gerät / Zutat / Zusatz in natürlicher Größe (Meter), Fuß y = 0, Mitte x/z = 0
//   sp.geschnitten(id) – die Zutat zerteilt (fehlt eine Form, kommt ding(id))
//   sp.gericht(id)     – fertiges Gericht samt Teller/Schüssel
//   sp.farbe(id)       – Farbe (Zahl) des gekochten Inhalts im Topf
//   sp.ids             – { ding: […], geschnitten: […], gericht: […] }
// Jede Gruppe: höchstens 3 Netze (matt, glänzend, Metall – nur ein Bild für alle: ein Farbfeld plus gemalte
// Etiketten), meist unter 500 Dreiecken. Farben stehen als Felder im Bild (UV), keine Vertexfarben –
// so überleben sie auch das Verschmelzen in raum3d.js. Frontseite der Dinge = +z, Blick des Zuschauers von +z.
// Alles ist in Zentimetern gebaut und am Ende mit 0,01 skaliert.

const DEG = Math.PI / 180;
const AW = 1024, PZ = 8, PSP = 128;                // Farbfeld: 8-Pixel-Felder, 128 je Zeile, 16 Zeilen
const LX0 = 0, LY0 = 128, LW = 256, LH = 128;      // Etiketten: 256 × 128, 4 Spalten

// ---------------------------------------------------------------- Etiketten (Text ohne Betonung)
// g: Farbverlauf · fg: Schrift · band: Streifen unten · sym: Zeichen · sx: Stauchung (um Zylinder gewickelt)
const LAB = {
    muka: { t: 'МУКА', u: 'пшеничная', g: ['#fbf8ee', '#efe6cf'], fg: '#8a2a1e', band: '#b8392b', sym: 'aehre' },
    sahar: { t: 'САХАР', u: 'песок', g: ['#ffffff', '#e4ecf6'], fg: '#1d4f9a', band: '#2b5fa8', sym: 'kristall' },
    sol: { t: 'СОЛЬ', u: 'поваренная', g: ['#eef4fa', '#c9daec'], fg: '#274f86', band: '#3a6fb5', sym: 'kristall' },
    grechka: { t: 'ГРЕЧКА', u: 'ядрица', g: ['#a8733a', '#7a4f22'], fg: '#fff3d6', band: '#f3e2b8', sym: 'korn' },
    ris: { t: 'РИС', u: 'круглозёрный', g: ['#ffffff', '#dfe6ee'], fg: '#1d3f78', band: '#2b5fa8', sym: 'korn' },
    makarony: { t: 'МАКАРОНЫ', u: 'рожки', g: ['#ffd84a', '#f2b318'], fg: '#1d3f78', band: '#1d3f78', sym: null },
    moloko: { t: 'МОЛОКО', u: '3,2 %', g: ['#ffffff', '#e4eefb'], fg: '#1d4f9a', band: '#2a66b8', sym: 'tropfen' },
    smetana: { t: 'СМЕТАНА', u: '20 %', g: ['#ffffff', '#eef2f8'], fg: '#c0303a', band: '#c8303a', sym: null, sx: 0.5 },
    tvorog: { t: 'ТВОРОГ', u: '9 %', g: ['#ffffff', '#e2eef8'], fg: '#1d6a8a', band: '#2f8fb8', sym: 'tropfen' },
    kvas: { t: 'КВАС', u: 'хлебный', g: ['#f3d48a', '#c98a2a'], fg: '#5a2408', band: '#6a2f0e', sym: 'aehre', sx: 0.5 },
    maslo: { t: 'МАСЛО', u: 'сливочное', g: ['#fff3b8', '#f0d36a'], fg: '#7a5200', band: '#2f7d3a', sym: null },
    rastmaslo: { t: 'МАСЛО', u: 'подсолнечное', g: ['#ffe680', '#f0b92a'], fg: '#2f5a1c', band: '#2f7d3a', sym: 'sonne', sx: 0.5 },
    mayonez: { t: 'МАЙОНЕЗ', u: 'провансаль', g: ['#fffbe8', '#f6e8a8'], fg: '#c0303a', band: '#c0303a', sym: null },
    varenye: { t: 'ВАРЕНЬЕ', u: 'клубничное', g: ['#fff3e4', '#ffe2c8'], fg: '#a0182c', band: '#c8243a', sym: 'beere', sx: 0.5 },
    myod: { t: 'МЁД', u: 'цветочный', g: ['#fff4d0', '#f6dc8c'], fg: '#7a4a00', band: '#c9820e', sym: null, sx: 0.5 },
    tomat: { t: 'ТОМАТ', u: 'паста', g: ['#e8473a', '#b32a22'], fg: '#ffffff', band: '#fff3d0', sym: 'tomate', sx: 0.5 },
    drozhzhi: { t: 'ДРОЖЖИ', u: 'свежие', g: ['#fff6e4', '#f0e0bc'], fg: '#8a2a1e', band: '#d8a020', sym: null },
    sok: { t: 'СОК', u: 'апельсиновый', g: ['#ffb238', '#f07a1a'], fg: '#ffffff', band: '#ffffff', sym: 'orange' },
    voda: { t: 'ВОДА', u: 'питьевая', g: ['#e9f6fd', '#bfe2f5'], fg: '#145a9e', band: '#1f6fc0', sym: 'tropfen', sx: 0.5 },
    limonad: { t: 'ЛИМОНАД', u: 'газированный', g: ['#fff07a', '#b8dc3a'], fg: '#2f6a22', band: '#2f8f3a', sym: 'zitrone', sx: 0.5 },
    chipsy: { t: 'ЧИПСЫ', u: 'солёные', g: ['#e8473a', '#a82018'], fg: '#ffe680', band: '#ffd23c', sym: null },
    yogurt: { t: 'ЙОГУРТ', u: 'клубника', g: ['#fff0f3', '#ffc6d2'], fg: '#b8244a', band: '#e04a6a', sym: 'beere', sx: 0.5 },
    shokolad: { t: 'ШОКОЛАД', u: 'молочный', g: ['#3a6fc8', '#1f4696'], fg: '#ffffff', band: '#d6a446', sym: null },
    kofe: { t: 'КОФЕ', u: 'молотый', g: ['#3a2418', '#1c0f08'], fg: '#f0d9a0', band: '#c8963a', sym: null },
    chay: { t: 'ЧАЙ', u: 'чёрный', g: ['#1f5c44', '#113526'], fg: '#f0e2b0', band: '#d9b65c', sym: null },
    perets: { t: 'ПЕРЕЦ', u: 'чёрный', g: ['#3a3a3e', '#1c1c20'], fg: '#ffffff', band: '#c8402a', sym: null, sx: 0.5 },
    konfety: { t: 'КОНФЕТЫ', u: 'ассорти', g: ['#d8344a', '#9a1630'], fg: '#ffe2a8', band: '#ffe2a8', sym: null },
    goroshek: { t: 'ГОРОШЕК', u: 'зелёный', g: ['#5fae4a', '#2f7a2c'], fg: '#ffffff', band: '#fff6c8', sym: null, sx: 0.5 },
};
const LABNAMEN = Object.keys(LAB);

export function speisen(k) {
    const THREE = k.THREE;
    const S = 0.01;

    // ---------------------------------------------------------------- Bild: Farbfeld oben, Etiketten darunter
    const cv = document.createElement('canvas');
    cv.width = AW; cv.height = AW;
    const cx = cv.getContext('2d');
    cx.fillStyle = '#ffffff'; cx.fillRect(0, 0, AW, AW);
    const tex = new THREE.CanvasTexture(cv);
    tex.colorSpace = THREE.SRGBColorSpace;
    tex.anisotropy = 4;
    const pal = new Map();
    function farbUV(c) {
        let i = pal.get(c);
        if (i === undefined) {
            i = pal.size; pal.set(c, i);
            cx.fillStyle = '#' + c.toString(16).padStart(6, '0');
            cx.fillRect((i % PSP) * PZ, Math.floor(i / PSP) * PZ, PZ, PZ);
            tex.needsUpdate = true;
        }
        return [((i % PSP) * PZ + PZ / 2) / AW, 1 - (Math.floor(i / PSP) * PZ + PZ / 2) / AW];
    }
    farbUV(0xffffff);
    const SYM = {
        aehre(c, x, y, r) { c.strokeStyle = c.fillStyle; c.lineWidth = r * 0.12; c.beginPath(); c.moveTo(x, y + r); c.lineTo(x, y - r * 0.6); c.stroke(); for (let i = 0; i < 4; i++) for (const s of [-1, 1]) { c.beginPath(); c.ellipse(x + s * r * 0.28, y - r * 0.4 + i * r * 0.32, r * 0.14, r * 0.26, s * 0.5, 0, 7); c.fill(); } },
        tropfen(c, x, y, r) { c.beginPath(); c.moveTo(x, y - r); c.quadraticCurveTo(x + r * 0.9, y + r * 0.2, x, y + r); c.quadraticCurveTo(x - r * 0.9, y + r * 0.2, x, y - r); c.fill(); },
        sonne(c, x, y, r) { c.beginPath(); c.arc(x, y, r * 0.42, 0, 7); c.fill(); for (let i = 0; i < 12; i++) { c.save(); c.translate(x, y); c.rotate(i * Math.PI / 6); c.beginPath(); c.ellipse(0, -r * 0.75, r * 0.12, r * 0.25, 0, 0, 7); c.fill(); c.restore(); } },
        tomate(c, x, y, r) { c.beginPath(); c.arc(x, y + r * 0.1, r * 0.8, 0, 7); c.fill(); c.fillStyle = '#3a8f2a'; c.fillRect(x - r * 0.3, y - r * 0.8, r * 0.6, r * 0.25); },
        orange(c, x, y, r) { c.beginPath(); c.arc(x, y, r * 0.8, 0, 7); c.fill(); c.fillStyle = '#3a8f2a'; c.beginPath(); c.ellipse(x + r * 0.3, y - r * 0.85, r * 0.4, r * 0.18, -0.5, 0, 7); c.fill(); },
        zitrone(c, x, y, r) { c.beginPath(); c.ellipse(x, y, r * 0.95, r * 0.6, -0.4, 0, 7); c.fill(); },
        beere(c, x, y, r) { c.beginPath(); c.moveTo(x - r * 0.8, y - r * 0.5); c.quadraticCurveTo(x, y - r * 0.9, x + r * 0.8, y - r * 0.5); c.quadraticCurveTo(x + r * 0.5, y + r * 0.6, x, y + r); c.quadraticCurveTo(x - r * 0.5, y + r * 0.6, x - r * 0.8, y - r * 0.5); c.fill(); c.fillStyle = '#3a8f2a'; c.fillRect(x - r * 0.45, y - r * 0.75, r * 0.9, r * 0.25); },
        kristall(c, x, y, r) { c.beginPath(); c.moveTo(x, y - r); c.lineTo(x + r * 0.8, y); c.lineTo(x, y + r); c.lineTo(x - r * 0.8, y); c.fill(); },
        korn(c, x, y, r) { for (let i = 0; i < 5; i++) { c.beginPath(); c.ellipse(x + (i - 2) * r * 0.4, y + (i % 2) * r * 0.4 - r * 0.2, r * 0.18, r * 0.3, 0.5, 0, 7); c.fill(); } },
    };
    LABNAMEN.forEach((n, i) => {
        const L = LAB[n], x = LX0 + (i % 4) * LW, y = LY0 + Math.floor(i / 4) * LH;
        cx.save();
        cx.beginPath(); cx.rect(x, y, LW, LH); cx.clip();
        const gr = cx.createLinearGradient(0, y, 0, y + LH);
        gr.addColorStop(0, L.g[0]); gr.addColorStop(1, L.g[1]);
        cx.fillStyle = gr; cx.fillRect(x, y, LW, LH);
        cx.fillStyle = L.band; cx.fillRect(x, y + LH - 24, LW, 24);
        cx.fillStyle = L.band; cx.fillRect(x, y, LW, 8);
        cx.translate(x + LW / 2, y); cx.scale(L.sx || 1, 1);
        cx.fillStyle = L.fg; cx.textAlign = 'center'; cx.textBaseline = 'middle';
        const umwickelt = !!L.sx, sym = umwickelt ? null : L.sym;       // um eine Flasche gewickelt: nur Text, schmal
        let fs = 58; cx.font = `800 ${fs}px Manrope, "PT Serif", Arial, sans-serif`;
        const maxB = umwickelt ? 62 / L.sx : (sym ? 150 : 225);
        while (cx.measureText(L.t).width > maxB && fs > 16) { fs -= 2; cx.font = `800 ${fs}px Manrope, "PT Serif", Arial, sans-serif`; }
        const sy = sym ? 22 : 0;
        cx.fillText(L.t, sy ? 20 : 0, 50);
        let fu = 24; cx.font = `700 ${fu}px Manrope, "PT Serif", Arial, sans-serif`;
        while (cx.measureText(L.u).width > maxB && fu > 12) { fu -= 2; cx.font = `700 ${fu}px Manrope, "PT Serif", Arial, sans-serif`; }
        cx.fillText(L.u, sy ? 20 : 0, 88);
        if (sym) { cx.fillStyle = L.fg; SYM[sym](cx, -84, 52, 30); }
        cx.restore();
    });
    tex.needsUpdate = true;
    const lab = {};
    LABNAMEN.forEach((n, i) => {
        const x = LX0 + (i % 4) * LW, y = LY0 + Math.floor(i / 4) * LH, e = 2;
        lab[n] = [(x + e) / AW, 1 - (y + LH - e) / AW, (x + LW - e) / AW, 1 - (y + e) / AW];     // u0 v0 u1 v1
    });

    const mat = {
        m: new THREE.MeshStandardMaterial({ map: tex, roughness: 0.85, side: THREE.DoubleSide }),
        g: new THREE.MeshStandardMaterial({ map: tex, roughness: 0.24, side: THREE.DoubleSide }),
        x: new THREE.MeshStandardMaterial({ map: tex, roughness: 0.38, metalness: 0.3, side: THREE.DoubleSide }),
    };

    // ---------------------------------------------------------------- Geometrien (einmal gebaut, wiederverwendet)
    const cache = {};
    const geo = (key, make) => cache[key] || (cache[key] = make());
    const kugGeo = (seg) => geo('kug' + seg, () => new THREE.SphereGeometry(1, seg, Math.max(3, Math.round(seg * 0.7))));
    const kisGeo = () => geo('kis', () => new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0));
    const zylGeo = (seg, ratio, offen) => geo(`zyl${seg}_${ratio}_${offen}`, () => (ratio === 0
        ? new THREE.ConeGeometry(1, 1, seg, 1, !!offen) : new THREE.CylinderGeometry(ratio, 1, 1, seg, 1, !!offen)).translate(0, 0.5, 0));
    const ringGeo = (t, rad, seg, arc) => geo(`ring${t}_${rad}_${seg}_${arc}`, () => new THREE.TorusGeometry(1, t, rad, seg, arc).rotateX(Math.PI / 2));

    const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), EU = new THREE.Euler(), V = new THREE.Vector3(), SC = new THREE.Vector3();

    function neuerBau() {
        const B = { m: leer(), g: leer(), x: leer() };
        let vor = null;
        function leer() { return { pos: [], nor: [], uv: [] }; }
        const bau = {
            // ganzes Modell hinlegen: rot in Grad, hub = Anhebung in cm (damit es auf dem Tisch liegt)
            lage(rot, hub = 0) { EU.set(rot[0] * DEG, rot[1] * DEG, rot[2] * DEG, 'YXZ'); vor = new THREE.Matrix4().makeRotationFromEuler(EU).premultiply(new THREE.Matrix4().makeTranslation(0, hub * S, 0)); },
            tri: () => (B.m.pos.length + B.g.pos.length + B.x.pos.length) / 9,
            teil(bk, g0, farbe, o = {}) {
                const p = o.p || [0, 0, 0], rot = o.rot || [0, 0, 0];
                let s = o.s === undefined ? 1 : o.s; if (typeof s === 'number') s = [s, s, s];
                const g = g0.clone();
                const [u, v] = farbUV(farbe), uva = g.attributes.uv;
                for (let i = 0; i < uva.count; i++) {
                    let mach = false;
                    if (o.lab) {
                        const L = lab[o.lab];
                        if (o.art === 'box' ? Math.floor(i / 4) === 4 : i < o.n) {
                            uva.setXY(i, L[0] + uva.getX(i) * (L[2] - L[0]), L[1] + uva.getY(i) * (L[3] - L[1])); mach = true;
                        }
                    }
                    if (!mach) uva.setXY(i, u, v);
                }
                const ng = g.index ? g.toNonIndexed() : g;
                EU.set(rot[0] * DEG, rot[1] * DEG, rot[2] * DEG, 'YXZ');
                M4.compose(V.set(p[0] * S, p[1] * S, p[2] * S), Q.setFromEuler(EU), SC.set(s[0] * S, s[1] * S, s[2] * S));
                if (vor) M4.premultiply(vor);
                ng.applyMatrix4(M4);
                const A = B[bk];
                const pa = ng.attributes.position.array, na = ng.attributes.normal.array, ua = ng.attributes.uv.array;
                for (let i = 0; i < pa.length; i++) { A.pos.push(pa[i]); A.nor.push(na[i]); }
                for (let i = 0; i < ua.length; i++) A.uv.push(ua[i]);
            },
            // Kugel/Ellipsoid, p = Mitte, s = Halbachsen
            kug(bk, c, p, s, seg = 8, o) { this.teil(bk, kugGeo(seg), c, { p, s, ...o }); },
            // Quader, p = Mitte der Unterseite, s = [Breite, Höhe, Tiefe]
            kis(bk, c, p, s, o) { this.teil(bk, kisGeo(), c, { p, s, ...o }); },
            // Zylinder/Kegelstumpf, p = Mitte der Unterseite
            zyl(bk, c, p, r, h, o = {}) { const r2 = o.oben === undefined ? r : o.oben; this.teil(bk, zylGeo(o.seg || 12, r2 / r, o.offen), c, { p, s: [r, h, r], ...o }); },
            kegel(bk, c, p, r, h, o = {}) { this.teil(bk, zylGeo(o.seg || 8, 0, false), c, { p, s: [r, h, r], ...o }); },
            // Drehkörper aus [[r, y], …] (unten nach oben außen; Oberseiten von außen nach innen), p = Fuß
            dreh(bk, c, profil, p, o = {}) {
                const g = new THREE.LatheGeometry(profil.map(([r, y]) => new THREE.Vector2(r, y)), o.seg || 12);
                this.teil(bk, g, c, { p, ...o });
                g.dispose();
            },
            // liegender Ring (Torus), p = Mitte; arc in Bogenmaß; Aufstellen mit rot
            ring(bk, c, R, t, p, o = {}) { const m = o.s || [1, 1, 1]; this.teil(bk, ringGeo(+(t / R).toFixed(3), o.rad || 5, o.seg || 12, o.arc || Math.PI * 2), c, { p, ...o, s: [R * m[0], R * m[1], R * m[2]] }); },
            // Dreieck-/Vieleck-Prisma: pts = [[x, y], …] in der xy-Ebene, Tiefe nach +z, p = Mitte der Rückseite
            prisma(bk, c, pts, tiefe, p, o = {}) {
                const sh = new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(x, y)));
                const g = new THREE.ExtrudeGeometry(sh, { depth: tiefe, bevelEnabled: false });
                this.teil(bk, g, c, { p, ...o }); g.dispose();
            },
            // Etikett als dünne Platte (Vorderseite +z), p = Mitte der Unterkante
            etikett(name, p, [w, h], o = {}) { this.teil('m', kisGeo(), 0xffffff, { p, s: [w, h, 0.12], lab: name, art: 'box', ...o }); },
            // Etikett rund um eine Dose/Flasche (offener Mantel, etwas dicker als der Körper)
            band(name, p, r, h, o = {}) {
                const seg = o.seg || 14;
                this.teil('m', zylGeo(seg, (o.oben || r) / r, true), 0xffffff, { p, s: [r, h, r], lab: name, art: 'zyl', n: (seg + 1) * 2, rot: [0, 180, 0], ...o });
            },
        };
        bau.fertig = () => {
            const grp = new THREE.Group();
            let n = 0;
            for (const bk of ['m', 'g', 'x']) {
                const A = B[bk];
                if (!A.pos.length) continue;
                const geo = new THREE.BufferGeometry();
                geo.setAttribute('position', new THREE.Float32BufferAttribute(A.pos, 3));
                geo.setAttribute('normal', new THREE.Float32BufferAttribute(A.nor, 3));
                geo.setAttribute('uv', new THREE.Float32BufferAttribute(A.uv, 2));
                const me = new THREE.Mesh(geo, mat[bk]);
                me.castShadow = me.receiveShadow = true;
                grp.add(me);
                n += A.pos.length / 9;
            }
            grp.userData.dreiecke = Math.round(n);
            return grp;
        };
        return bau;
    }

    // ---------------------------------------------------------------- Farben
    const C = {
        weiss: 0xf6f3ee, creme: 0xf0e4c4, kobalt: 0x2d59a8, kobaltD: 0x1d3f82, stahl: 0xc4cad1, stahlD: 0x8f979f, dunkel: 0x2b2b30, holz: 0xc08c58, holzD: 0x8c5e34,
        holzH: 0xdcb07a, rot: 0xc8382e, gruen: 0x4f8f3a, gruenH: 0x7ab648, gruenD: 0x2f6a28, gelb: 0xf2c230, orange: 0xe8821e, schmand: 0xfdfbf4,
        dill: 0x5aa23c, dillH: 0x86c04a, magenta: 0x7e1a45, messing: 0xd9a63c, messingD: 0xa87a22, glas: 0xcfe6ee,
    };

    // ---------------------------------------------------------------- Bausteine für mehrere Modelle
    const hoeheTeller = (r, rr) => 0.9 + 1.5 * (rr - 7 * r / 12.5) / (r - 0.4 - 7 * r / 12.5);
    function teller(b, r = 12.5, c = C.weiss, band = C.kobalt, p = [0, 0, 0], o = {}) {
        const k1 = r / 12.5;
        const sg = o.seg || 12;
        b.dreh('g', c, [[0, 0], [6 * k1, 0], [r - 0.6, 2.2], [r - 0.3, 2.5], [7 * k1, 0.9], [0, 0.9]], p, { seg: sg });
        if (band) b.dreh('g', band, [[r - 0.9, hoeheTeller(r, r - 0.9) + 0.08], [r - 2.4, hoeheTeller(r, r - 2.4) + 0.08]], p, { seg: sg });
    }
    function schuessel(b, r, h, c = C.weiss, band = C.kobalt, p = [0, 0, 0]) {
        b.dreh('g', c, [[0, 0], [r * 0.42, 0], [r * 0.9, h * 0.6], [r, h], [r - 0.4, h + 0.1], [r * 0.82, h * 0.62], [r * 0.4, 1], [0, 1]], p, { seg: 12 });
        const wr = (y) => r * 0.9 + r * 0.1 * (y - h * 0.6) / (h * 0.4);
        if (band) b.dreh('g', band, [[wr(h - 0.1) + 0.06, h - 0.1], [wr(h - 1.7) + 0.06, h - 1.7]], p, { seg: 12 });
    }
    // Inhalt einer Schüssel: Oberfläche auf Höhe y, Radius r, leichte Wölbung
    const flaeche = (b, c, r, y, p = [0, 0, 0], wolb = 0.3, bk = 'g') => b.dreh(bk, c, [[r, y], [r * 0.55, y + wolb * 0.8], [0, y + wolb]], p, { seg: 14 });
    function dillzweig(b, p, rot = [0, 0, 0], n = 6, l = 5) {
        b.zyl('m', C.dillH, p, 0.12, l, { seg: 4, rot });
        EU.set(rot[0] * DEG, rot[1] * DEG, rot[2] * DEG, 'YXZ');
        for (let i = 0; i < n; i++) {
            V.set(Math.sin(i * 2.4) * 0.8, l * (0.35 + 0.65 * i / n), Math.cos(i * 2.4) * 0.8).applyEuler(EU);
            b.kegel('m', i % 2 ? C.dill : C.dillH, [p[0] + V.x, p[1] + V.y, p[2] + V.z], 0.55, 1.8, { seg: 3, rot: [rot[0] + 20 * Math.cos(i * 2.4), rot[1], rot[2] - 25 * Math.sin(i * 2.4)] });
        }
    }
    function loeffel(b, p, rot, c = C.stahl, laenge = 15) {
        b.zyl('x', c, p, 0.4, laenge, { seg: 5, rot });
        EU.set(rot[0] * DEG, rot[1] * DEG, rot[2] * DEG, 'YXZ');
        V.set(0, laenge, 0).applyEuler(EU);
        b.kug('x', c, [p[0] + V.x, p[1] + V.y, p[2] + V.z], [2.2, 3.4, 0.7], 7, { rot });
    }
    const zufall = (n) => { let x = n * 9301 + 49297; return () => { x = (x * 9301 + 49297) % 233280; return x / 233280; }; };

    // ================================================================ GERÄTE
    const D = {};
    D.kholodilnik = b => {
        b.kis('g', 0xf1f4f7, [0, 4, 0], [60, 166, 62]);
        b.kis('m', C.dunkel, [0, 0, 0], [56, 4, 56]);
        b.kis('m', 0x9aa3ad, [0, 60, 31.05], [60, 0.8, 0.3]);                  // Fuge zwischen den Türen
        b.kis('x', C.stahl, [-22, 108, 32.5], [2.4, 42, 3]);
        b.kis('x', C.stahl, [-22, 18, 32.5], [2.4, 34, 3]);
        b.kis('m', C.rot, [14, 130, 31.1], [8, 6, 0.3]);                        // Magnet
        b.kis('m', 0xf2d36a, [20, 136, 31.1], [6, 5, 0.3]);
    };
    D.plita = b => {
        b.kis('g', C.weiss, [0, 0, 0], [60, 85, 60]);
        b.kis('x', C.dunkel, [0, 85, 0], [60, 2, 60]);
        [[-15, -15, 8], [15, -15, 6], [-15, 15, 6], [15, 15, 8]].forEach(([x, z, r]) => { b.zyl('x', 0x4a4a50, [x, 87, z], r, 0.8, { seg: 10 }); b.zyl('x', C.dunkel, [x, 87.8, z], r * 0.45, 0.4, { seg: 10 }); });
        for (let i = 0; i < 4; i++) b.zyl('m', C.dunkel, [-18 + i * 12, 78, 30], 2.2, 2.6, { seg: 8, rot: [90, 0, 0] });
        b.kis('g', 0x24262c, [0, 12, 30.1], [48, 50, 0.6]);
        b.kis('x', C.stahl, [0, 66, 32], [44, 1.8, 1.8]);
    };
    D.dukhovka = b => {
        b.kis('g', C.dunkel, [0, 0, 0], [60, 58, 55]);
        b.kis('g', 0x14151a, [0, 8, 27.6], [46, 32, 0.8]);
        b.kis('m', 0x3a3a3f, [0, 44, 27.6], [54, 10, 0.8]);
        b.kis('x', C.stahl, [0, 41, 29.2], [46, 1.8, 2]);
        for (let i = 0; i < 4; i++) b.zyl('x', C.stahl, [-16 + i * 10.7, 49, 28.2], 1.9, 1.6, { seg: 8, rot: [90, 0, 0] });
        b.kis('g', 0x7a1f1a, [18, 50.5, 28.2], [8, 2, 0.4]);
    };
    D.mikrovolnovka = b => {
        b.kis('g', 0xe9ebee, [0, 0, 0], [46, 27, 34]);
        b.kis('g', 0x1a1c22, [-5, 3.5, 17.05], [30, 20, 0.5]);
        b.kis('m', C.dunkel, [18, 3, 17.05], [9, 21, 0.5]);
        for (let i = 0; i < 4; i++) b.kis('m', 0xd9dce0, [18, 5 + i * 5, 17.4], [6.5, 3, 0.5]);
        b.kis('m', 0x6fd0ff, [18, 22.5, 17.4], [6, 1.6, 0.3]);
        b.kis('m', C.dunkel, [-17, -0.5, -12], [3, 0.8, 3]);
    };
    D.rakovina = b => {
        b.kis('m', C.holzH, [0, 0, 0], [56, 80, 50]);
        b.kis('x', C.stahl, [0, 80, 0], [56, 2, 50]);
        b.kis('x', 0x7a838c, [-8, 80.9, 0], [32, 1.4, 38]);
        b.kis('x', 0x5d646b, [-8, 82, 0], [28, 0.4, 34]);
        b.zyl('x', C.stahl, [18, 82, -14], 1.4, 20, { seg: 8 });
        b.zyl('x', C.stahl, [18, 100, -14], 1.2, 12, { seg: 8, rot: [-90, 0, 0] });
        b.kis('x', C.stahl, [18, 101, -2], [2, 1.2, 4]);
        b.kis('m', C.holzD, [0, 0, 25.1], [30, 1.4, 0.3]);
    };
    D.chainik = b => {                 // Wasserkessel (Emaille, Kobalt mit weißen Tupfen)
        b.dreh('g', C.kobalt, [[0, 0], [10, 0], [11.5, 1], [12, 5], [10.5, 12], [8, 14], [5.5, 14.2], [0, 14.2]], [0, 0, 0], { seg: 14 });
        b.kug('g', C.weiss, [5, 7, 10.5], [2.1, 2.1, 0.6], 6); b.kug('g', C.weiss, [-6, 5, 10], [1.6, 1.6, 0.6], 6); b.kug('g', C.weiss, [0, 10, 11], [1.8, 1.8, 0.6], 6);
        b.dreh('g', C.kobaltD, [[0, 14], [4.5, 14.2], [5, 15.5], [0, 17]], [0, 0, 0], { seg: 10 });
        b.kug('g', C.stahl, [0, 17.4, 0], [1.6, 1.4, 1.6], 6);
        b.zyl('g', C.kobalt, [10, 6, 0], 2.4, 11, { seg: 7, oben: 1.3, rot: [0, 0, -52] });                 // Tülle
        b.ring('x', C.stahlD, 8, 0.8, [0, 14, 0], { arc: Math.PI, rot: [0, 0, 90], seg: 10 });
    };
    D.kastryulya = b => {
        b.dreh('x', C.stahl, [[0, 0], [10, 0], [11, 0.5], [11, 12], [10.4, 12.4], [10.4, 1.2], [0, 1.2]], [0, 0, 0], { seg: 16 });
        b.kis('x', C.stahlD, [-13, 8, 0], [5, 1.4, 2.6]); b.kis('x', C.stahlD, [13, 8, 0], [5, 1.4, 2.6]);
        flaeche(b, 0xd8e4ec, 10.2, 9.5, [0, 0, 0], 0);
    };
    D.kryshka = b => {
        b.dreh('x', C.stahl, [[0, 4.2], [4, 3.6], [11.5, 1.2], [11.8, 0], [11.4, 0], [10.8, 1.1], [3, 3.2], [0, 3.6]], [0, 0, 0], { seg: 16 });
        b.zyl('g', C.dunkel, [0, 3.6, 0], 0.8, 1.6, { seg: 6 });
        b.kug('g', C.dunkel, [0, 5.6, 0], [1.9, 1.3, 1.9], 6);
    };
    D.skovoroda = b => {
        b.dreh('x', 0x34353a, [[0, 0], [10.5, 0], [13, 4.5], [12.6, 4.8], [10, 1.2], [0, 1.2]], [0, 0, 0], { seg: 16 });
        b.kis('x', 0x34353a, [-13.5, 2.6, 0], [4, 1.2, 3.4]);
        b.zyl('m', C.holzD, [-14, 3.2, 0], 1.5, 20, { seg: 7, oben: 1.25, rot: [0, 0, 90] });
        b.ring('m', C.dunkel, 0.7, 0.2, [-33.5, 3.2, 0], { rot: [0, 90, 0], rad: 3, seg: 6 });
    };
    D.nozh = b => {
        b.prisma('x', C.stahl, [[0, 0], [21, 0], [22, 1.2], [20, 3.8], [0, 4]], 0.2, [0, 0, 0.1], { rot: [0, 0, 0] }, 0);
        b.kis('m', C.holzD, [-6, 0, 0], [12, 3.2, 2.4]);
        b.kis('x', C.stahl, [-3, 1.4, 1.25], [0.9, 0.3, 0.3]); b.kis('x', C.stahl, [-9, 1.4, 1.25], [0.9, 0.3, 0.3]);
    };
    D.doska = b => {
        b.kis('m', C.holzH, [0, 0, 0], [40, 2, 26]);
        b.kis('m', C.holzD, [12, 2, 6], [9, 0.1, 0.3]); b.kis('m', C.holzD, [-12, 2, -4], [14, 0.1, 0.3]);
        b.zyl('m', C.holzD, [-16, 0, -8], 2, 2.1, { seg: 8 });
        b.kis('m', 0xd3a56a, [0, 0, -8.5], [40, 2.05, 0.6]); b.kis('m', 0xc9985e, [0, 0, 9], [40, 2.05, 0.7]);
    };
    D.tyorka = b => {
        b.prisma('x', C.stahl, [[-6, 0], [6, 0], [3, 22], [-3, 22]], 7, [0, 0, -3.5]);
        b.zyl('x', C.dunkel, [0, 22, 0], 1, 4, { seg: 6, rot: [0, 0, 90] });
        b.ring('m', C.dunkel, 3.5, 0.6, [0, 25, 0], { rot: [90, 0, 0], seg: 10 });
        for (let i = 0; i < 4; i++) b.kis('m', C.stahlD, [-3.6 + i * 2.4, 6 + i * 0, 3.52], [1, 1, 0.1], { rot: [0, 0, 0] });
        for (let i = 0; i < 3; i++) b.kis('m', 0x5a6068, [0, 4 + i * 5, 3.6], [4, 1.1, 0.1]);
    };
    D.lozhka = b => {
        b.lage([-90, 18, 0], 0.6);
        b.zyl('x', C.stahl, [0, 0, 0], 0.6, 17, { seg: 6, oben: 1.2 });
        b.kug('x', C.stahl, [0, 20.5, 0.2], [2.8, 4.4, 0.7], 8);
        b.kug('x', 0xe9edf0, [0, 20.6, 0.75], [2.1, 3.6, 0.3], 7);
    };
    D.vilka = b => {
        b.lage([-90, -14, 0], 0.4);
        b.zyl('x', C.stahl, [0, 0, 0], 0.55, 12, { seg: 6, oben: 1 });
        b.kis('x', C.stahl, [0, 11, 0], [4, 5, 0.6]);
        for (let i = 0; i < 4; i++) b.kis('x', C.stahl, [-1.5 + i * 1, 15, 0], [0.7, 7, 0.6]);
    };
    D.tarelka = b => teller(b, 12.5);
    D.miska = b => schuessel(b, 11, 8, C.weiss, C.kobalt);
    D.polovnik = b => {                  // Schöpfkelle, liegt auf dem Tisch
        b.zyl('x', C.stahl, [0, 2, 0], 0.55, 27, { seg: 6, rot: [0, 0, -84] });
        b.kug('x', C.stahl, [-0.3, 2, 0], [1.3, 1.3, 0.8], 5);
        b.dreh('x', C.stahl, [[0, 0], [1.6, 0], [3.8, 1.8], [5, 4.6], [4.6, 4.8], [3.4, 2.4], [0, 2]], [30, 2.2, 0], { seg: 10 });
        b.dreh('x', 0xe9edf0, [[3.6, 3.7], [0, 2.6]], [30, 2.2, 0], { seg: 10 });
    };
    D.venchik = b => {
        b.zyl('m', C.holzD, [0, 0, 0], 1, 14, { seg: 7, oben: 0.8 });
        b.zyl('x', C.stahl, [0, 14, 0], 1.1, 3, { seg: 7 });
        for (let i = 0; i < 4; i++) b.ring('x', C.stahl, 1, 0.07, [0, 24.5, 0], { rad: 3, seg: 10, rot: [90, i * 45, 0], s: [3, 3, 7] });
    };
    D.skalka = b => {
        b.zyl('m', C.holzH, [15, 3.5, 0], 3.5, 30, { seg: 12, rot: [0, 0, 90] });
        b.zyl('m', C.holz, [-15, 3.5, 0], 1.6, 8, { seg: 8, rot: [0, 0, 90] });
        b.zyl('m', C.holz, [15, 3.5, 0], 1.6, 8, { seg: 8, rot: [0, 0, -90] });
        b.kug('m', C.holz, [-23.4, 3.5, 0], [1, 1.7, 1.7], 6); b.kug('m', C.holz, [23.4, 3.5, 0], [1, 1.7, 1.7], 6);
        b.ring('m', C.holzD, 3.55, 0.3, [0, 3.5, 0], { rot: [0, 0, 90], rad: 3, seg: 10 });
        b.zyl('m', 0xfaf7ee, [-4, 0, 5], 0.2, 0.2, { seg: 3 });
    };
    D.durshlag = b => {
        b.dreh('x', C.stahl, [[0, 0], [3.5, 0], [4.5, 1.4], [6, 1.6], [15.5, 12], [15, 12.4], [5.4, 3.6], [0, 3.6]], [0, 0, 0], { seg: 14 });
        for (let i = 0; i < 12; i++) { const a = i * 2.4, rr = 3 + (i % 4) * 2.7; b.kug('m', 0x5d646b, [Math.cos(a) * (rr + 1.5), 4 + rr * 0.8, Math.sin(a) * (rr + 1.5)], [0.5, 0.5, 0.5], 4); }
        b.kis('x', C.stahlD, [-18, 10, 0], [5.4, 1.2, 2.6]); b.kis('x', C.stahlD, [18, 10, 0], [5.4, 1.2, 2.6]);
    };
    D.lopatka = b => {                   // Pfannenwender, liegt
        b.kis('x', C.stahl, [11, 0.6, 0], [10, 0.4, 8.5]);
        for (let i = 0; i < 3; i++) b.kis('m', 0x4a5058, [11.5, 1.02, -2.4 + i * 2.4], [7, 0.1, 0.6]);
        b.kis('x', C.stahl, [4.6, 0.6, 0], [6, 0.4, 2], { rot: [0, 0, 8] });
        b.zyl('m', C.dunkel, [4, 1.8, 0], 1.1, 17, { seg: 7, oben: 0.9, rot: [0, 0, 90] });
        b.kug('m', C.dunkel, [-13.3, 1.8, 0], [0.9, 1, 1], 5);
    };
    D.stakan = b => {                // Teeglas, facettiert, mit Wasser
        b.dreh('g', 0x7cbde6, [[0, 0], [2.8, 0], [3.5, 1], [3.74, 6.6]], [0, 0, 0], { seg: 8 });
        b.dreh('g', 0xdcecf2, [[3.74, 6.6], [3.92, 9.4], [3.55, 9.4], [3.45, 6.8]], [0, 0, 0], { seg: 8 });
        b.dreh('g', 0x58a6d8, [[3.5, 6.8], [0, 6.8]], [0, 0, 0], { seg: 8 });
        b.dreh('g', 0xeaf6fb, [[0, 1.2], [2.6, 1.2]], [0, 0, 0], { seg: 8 });
    };
    D.chashka = b => {
        b.dreh('g', C.weiss, [[0, 0], [3, 0], [3.6, 0.5], [5.2, 7.5], [5.4, 7.6], [4.9, 7.6], [3.4, 1.4], [0, 1.2]], [0, 0, 0], { seg: 12 });
        b.dreh('g', 0x6a3a1c, [[4.8, 6.4], [0, 6.5]], [0, 0, 0], { seg: 12 });
        b.dreh('g', C.kobalt, [[5.25, 6.2], [4.45, 3.8]], [0, 0, 0], { seg: 12 });
        b.ring('g', C.weiss, 2.3, 0.55, [5.9, 4.3, 0], { arc: Math.PI * 1.35, rot: [0, 0, 90], rad: 4, seg: 8 });
        teller(b, 7.5, C.weiss, C.kobalt, [0, -1.5, 0]);
    };
    D.vesy = b => {
        b.kis('g', 0xe9ecf0, [0, 0, 0], [22, 7, 16]);
        b.kis('x', C.stahl, [0, 7, 0], [4, 5, 4]);
        b.dreh('x', C.stahl, [[0, 12], [7, 12], [8, 12.4], [8, 13.5], [7.4, 13.5], [7, 12.8], [0, 12.8]], [0, 0, 0], { seg: 14 });
        b.dreh('g', 0xffffff, [[4, 0], [0, 0]], [0, 3.6, 8.05], { seg: 12, rot: [90, 0, 0] });
        b.kis('m', 0x22222a, [0, 3.6, 8.15], [0.3, 2.9, 0.2], { rot: [0, 0, 30] });
        for (let i = 0; i < 8; i++) { const a = i * 0.7 - 1.2; b.kis('m', C.dunkel, [Math.sin(a) * 3.6, 3.6 + Math.cos(a) * 3.6, 8.12], [0.2, 0.7, 0.1], { rot: [0, 0, -a / DEG] }); }
        b.kis('m', C.dunkel, [-8, 2.6, 8.05], [3, 2.2, 0.2]);
    };
    D.taymer = b => {                // Küchenwecker in Tomatenform
        b.kug('g', C.rot, [0, 4.8, 0], [5.4, 4.8, 3.6], 12);
        b.dreh('g', 0xffffff, [[3.6, 0], [0, 0]], [0, 4.8, 3.55], { seg: 12, rot: [90, 0, 0] });
        b.kis('m', C.dunkel, [0, 4.8, 3.62], [0.35, 2.8, 0.15], { rot: [0, 0, 40] });
        for (let i = 0; i < 6; i++) { const a = i * 1.05; b.kis('m', C.dunkel, [Math.sin(a) * 3.1, 4.8 + Math.cos(a) * 3.1, 3.6], [0.25, 0.6, 0.1], { rot: [0, 0, -a / DEG] }); }
        b.kegel('m', C.gruenD, [0, 9, 0], 2, 1.6, { seg: 5 });
        b.zyl('m', C.dunkel, [0, 0, 0], 4, 0.6, { seg: 10, oben: 3.2 });
    };
    D.chasy = b => {                 // Uhr auf kleinem Fuß, steht aufrecht
        b.kis('m', C.holzD, [0, 0, 0], [16, 1.2, 6]);
        b.kis('m', C.holzD, [0, 1.2, 0], [5, 2.2, 3]);
        b.zyl('m', 0xf4f1e8, [0, 13.5, -1.5], 12, 3, { seg: 16, rot: [90, 0, 0] });
        b.ring('m', C.holzD, 12, 1.1, [0, 13.5, 1.5], { rot: [90, 0, 0], rad: 5, seg: 16 });
        for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; b.kis('m', C.dunkel, [Math.sin(a) * 9.4, 13.5 + Math.cos(a) * 9.4, 1.55], [i % 3 ? 0.5 : 0.9, i % 3 ? 1.2 : 2.2, 0.2], { rot: [0, 0, -i * 30] }); }
        b.kis('m', C.dunkel, [0, 13.5, 1.7], [0.9, 6.5, 0.2], { rot: [0, 0, 20] });
        b.kis('m', C.dunkel, [0, 13.5, 1.85], [0.6, 9, 0.2], { rot: [0, 0, -75] });
        b.kug('m', C.rot, [0, 13.5, 2.0], [0.9, 0.9, 0.4], 5);
    };
    D.salfetka = b => {
        b.kis('m', C.weiss, [0, 0, 0], [16, 0.6, 16], { rot: [0, 15, 0] });
        b.kis('m', 0xf3ece0, [1, 0.6, 1], [16, 0.6, 16], { rot: [0, 28, 0] });
        b.kis('m', C.rot, [1, 1.2, 1], [8, 0.1, 8], { rot: [0, 28, 0] });
        b.kis('m', C.weiss, [3, 1.2, 0], [16, 0.5, 16], { rot: [0, 42, 0] });
        b.kis('m', 0xe8c4c0, [3, 1.7, 0], [3, 0.1, 3], { rot: [0, 42, 0] });
    };
    D.stol = b => {
        b.kis('m', C.holzH, [0, 72, 0], [100, 4, 70]);
        [[-46, -31], [46, -31], [-46, 31], [46, 31]].forEach(([x, z]) => b.kis('m', C.holz, [x - 2, 0, z - 2], [4, 72, 4]));
        b.kis('m', C.holz, [0, 64, -31], [92, 5, 2]); b.kis('m', C.holz, [0, 64, 31], [92, 5, 2]);
        b.kis('m', C.rot, [0, 76.05, 0], [60, 0.1, 40]);
    };
    D.samovar = b => {
        const M = C.messing;
        b.dreh('x', M, [[0, 0], [8, 0], [6, 2.4], [5.5, 6], [12.5, 15], [14.5, 24], [14, 32], [8, 38], [0, 38]], [0, 4, 0], { seg: 12 });
        b.kis('x', M, [0, 0, 0], [20, 4, 20], { rot: [0, 45, 0] });
        b.dreh('x', C.messingD, [[0, 0], [9.6, 1.2], [4, 4.2], [0, 4.4]], [0, 42, 0], { seg: 12 });
        b.zyl('x', M, [0, 38, 0], 3.6, 12, { seg: 8, oben: 2.8 });
        b.kug('x', M, [0, 53, 0], [3.6, 2.4, 3.6], 6);
        b.zyl('x', M, [14.5, 17, 0], 1.3, 6, { seg: 6, rot: [0, 0, -90] });
        b.kug('g', C.dunkel, [20.5, 17.4, 0], [1.4, 3.2, 1.4], 5);
        b.ring('x', M, 4, 0.8, [-14, 28, 0], { arc: Math.PI * 2, rot: [90, 90, 0], rad: 3, seg: 7 });
        b.ring('x', M, 4, 0.8, [14, 28, 0], { arc: Math.PI * 2, rot: [90, 90, 0], rad: 3, seg: 7 });
        b.zyl('x', M, [-13, 22, 0], 1.4, 1.8, { seg: 6 });
        b.kug('g', C.dunkel, [9, 21, 3], [0.1, 0.1, 0.1], 3);
        // Teekännchen oben
        b.dreh('g', C.rot, [[0, 0], [5.2, 3], [4.6, 7], [0, 8]], [0, 55.5, 0], { seg: 9 });
        b.kug('g', C.gelb, [0, 64.6, 0], [1.2, 0.9, 1.2], 6);
        b.kug('g', C.gelb, [3, 59.5, 3.9], [1.5, 1.5, 0.3], 5); b.kug('g', C.gelb, [-3, 60, 3.9], [1.2, 1.2, 0.3], 5);
    };

    // ================================================================ ZUTATEN
    D.svyokla = b => {
        const bete = (x, z, r, wink) => {
            b.kug('g', 0x8a1f48, [x, r * 0.95, z], [r, r * 0.92, r], 9);
            b.kegel('g', 0x6e1638, [x, r * 0.5, z], r * 0.55, r * 0.5, { seg: 5, rot: [180, 0, 0] });
            b.kug('g', 0xa8335e, [x - r * 0.35, r * 1.35, z + r * 0.55], [r * 0.3, r * 0.22, r * 0.2], 4);
            for (let i = 0; i < 2; i++) {          // lange rote Stiele mit grünen, rot geaderten Blättern
                const a = wink + i * 2.6, t = 24, ax = t * Math.sin(a), az = -t * Math.cos(a), L = 13 + i * 2;
                const top = [x, r * 1.8, z];
                b.zyl('m', 0xb01e3e, top, 0.55, L, { seg: 4, oben: 0.35, rot: [ax, 0, az] });
                EU.set(ax * DEG, 0, az * DEG, 'YXZ'); V.set(0, L, 0).applyEuler(EU);
                b.kug('m', i ? 0x2f7a2c : 0x3f8a32, [top[0] + V.x * 1.02, top[1] + V.y * 1.02 + 1, top[2] + V.z * 1.02], [3, 0.3, 5.4], 5, { rot: [ax * 1.5, a / DEG, az * 0.5] });
                b.kis('m', 0xa01a38, [top[0] + V.x * 1.02, top[1] + V.y * 1.02 + 1.1, top[2] + V.z * 1.02], [0.3, 0.1, 9.6], { rot: [ax * 1.5, a / DEG, az * 0.5] });
            }
        };
        bete(-5, 0, 5, 0.2); bete(5.5, 1.5, 4.2, 1.4);
    };
    D.kapusta = b => {
        b.kug('m', 0xd8eaa8, [0, 10, 0], [10.5, 10, 10.5], 12);
        for (let i = 0; i < 6; i++) { const a = i * 1.05; b.kug('m', i % 2 ? 0xa9d46e : 0xbfe08a, [Math.cos(a) * 7.8, 10.5 + (i % 3) * 0.5, Math.sin(a) * 7.8], [6, 8.6, 1.4], 6, { rot: [0, -a / DEG + 90, 12 * (i % 2 ? 1 : -1)] }); }
        b.kug('m', 0x8fc255, [0, 17, 0], [5, 3, 5], 7);
        b.kug('m', 0xe8f2c0, [0, 19.2, 0], [1.6, 1, 1.6], 5);
        b.kis('m', 0xe8f2c0, [0, 0, 0], [3, 1.4, 3]);
    };
    D.kartofel = b => {
        const knolle = (x, z, s, ry, f) => {
            b.kug('m', f, [x, 3.6 * s, z], [5.5 * s, 3.8 * s, 4.3 * s], 8, { rot: [0, ry, 0] });
            for (let i = 0; i < 3; i++) b.kug('m', 0x7a5a38, [x + Math.cos(ry * DEG + i * 2) * 4.2 * s, 4.4 * s + (i % 2), z - Math.sin(ry * DEG + i * 2) * 3.4 * s], [0.5, 0.35, 0.5], 4);
        };
        knolle(-5, 3, 1, 20, 0xc79a5e); knolle(5.5, 4, 0.85, 80, 0xd0a56a); knolle(0, -4.5, 0.95, 140, 0xbf9054);
    };
    D.morkov = b => {
        [[-5, 0, 12, 20], [5.5, -1, -10, 17]].forEach(([x, z, ry, l]) => {
            const p = [x, 2.4, z + l / 2];
            b.kegel('g', 0xf08a1c, p, 2.4, l, { seg: 8, rot: [-90, ry, 0] });
            b.kug('g', 0xe87a10, [p[0], p[1], p[2] + 0.2], [2.4, 2.4, 1], 7);
            for (let i = 0; i < 4; i++) b.kis('m', 0xc86a10, [p[0] - Math.sin(ry * DEG) * (4 + i * 4) - 0, 2.4, p[2] - Math.cos(ry * DEG) * (4 + i * 4)], [4.2 - i * 0.6, 0.2, 0.3], { rot: [0, ry, 0] });
            for (let i = 0; i < 4; i++) b.kegel('m', i % 2 ? 0x4f9a36 : 0x6bb444, [p[0], 3.4, p[2] + 0.5], 0.55, 12, { seg: 3, rot: [58, ry + (i - 1.5) * 22, (i - 1.5) * 8] });
        });
    };
    D.luk = b => {
        const z = (x, zz, s) => {
            b.dreh('m', 0xd29a3e, [[0, 0], [1, 0], [3, 0.4], [5, 2.8], [5.4, 5], [4, 7.4], [1.6, 9.4], [0.3, 10.5], [0, 10.6]], [x, 0, zz], { seg: 10, s: [s, s, s] });
            b.dreh('m', 0xb67a28, [[0.3, 10.4], [0.5, 12], [0, 12.4]], [x, 0, zz], { seg: 4, s: [s, s, s] });
            for (let i = 0; i < 6; i++) b.kis('m', 0xb67a28, [x + Math.cos(i) * 1.2 * s, 0, zz + Math.sin(i) * 1.2 * s], [0.15, 0.7, 0.15], { rot: [20 * Math.sin(i), 0, 20 * Math.cos(i)] });
            b.kug('m', 0xe6b868, [x - 1.4 * s, 5.4 * s, zz + 3.6 * s], [0.9 * s, 3.6 * s, 0.4 * s], 4, { rot: [20, 0, 0] });
        };
        z(-4.5, 0, 1); z(4.8, 1.5, 0.82);
    };
    D.chesnok = b => {
        b.dreh('m', 0xf5eddc, [[0, 0], [1.2, 0], [3.8, 0.8], [4.8, 3.2], [4.2, 5.6], [2, 7.2], [0.5, 8.6], [0, 9]], [0, 0, 0], { seg: 8 });
        for (let i = 0; i < 6; i++) b.kis('m', 0xd9c9ad, [Math.cos(i * 1.047) * 2.2, 0.8, Math.sin(i * 1.047) * 2.2], [0.1, 5.8, 0.1], { rot: [0, 0, 0] });
        b.kegel('m', 0xe5d6b8, [0, 8.6, 0], 0.5, 3.2, { seg: 4 });
        for (let i = 0; i < 6; i++) b.kis('m', 0xdccaa6, [Math.cos(i) * 0.9, -0.2, Math.sin(i) * 0.9], [0.1, 0.9, 0.1]);
        // zwei einzelne Zehen
        b.dreh('m', 0xf3ead2, [[0, 0], [1.1, 0.2], [1.6, 2], [1.3, 3.6], [0.5, 4.8], [0, 5.2]], [8, 0, 3], { seg: 6, rot: [0, 0, 60] });
        b.dreh('m', 0xf3ead2, [[0, 0], [1.1, 0.2], [1.6, 2], [1.3, 3.6], [0.5, 4.8], [0, 5.2]], [9.5, 1, -2], { seg: 6, rot: [0, 40, -80] });
    };
    D.pomidor = b => {
        const t = (x, z, r, f) => {
            b.kug('g', f, [x, r * 0.88, z], [r, r * 0.82, r], 10);
            b.kug('g', 0x3f8f2a, [x, r * 1.66, z], [r * 0.5, r * 0.12, r * 0.5], 5);
            for (let i = 0; i < 5; i++) b.kegel('m', 0x3f8f2a, [x, r * 1.66, z], r * 0.12, r * 0.8, { seg: 3, rot: [90 - 12, i * 72, 0] });
            b.zyl('m', 0x2f6a22, [x, r * 1.7, z], 0.3, 1.2, { seg: 4 });
        };
        t(-4.4, 0, 4.4, 0xd8281c); t(5, 1.5, 3.8, 0xe23a1e);
    };
    D.ogurets = b => {
        [[-4, 1, 14], [5, -2, -10]].forEach(([x, z, ry]) => {
            const ex = Math.sin(ry * DEG), ez = Math.cos(ry * DEG);
            b.kug('g', 0x2f7a2a, [x, 2.5, z], [2.5, 2.4, 10.5], 8, { rot: [0, ry, 0] });
            b.kug('g', 0x8cc05a, [x + ex * 9, 2.5, z + ez * 9], [2.1, 2, 2], 5, { rot: [0, ry, 0] });
            b.kug('g', 0x8cc05a, [x - ex * 9, 2.5, z - ez * 9], [2.1, 2, 2], 5, { rot: [0, ry, 0] });
            b.zyl('m', 0x5a7a2a, [x + ex * 10.5, 2.5, z + ez * 10.5], 0.4, 1, { seg: 4, rot: [90, ry, 0] });
            for (let j = 0; j < 5; j++) b.kug('m', 0xb8d88a, [x + ex * (j - 2) * 3.2 + Math.cos(j * 2) * 2.2 * ez, 2.5 + Math.sin(j * 2) * 2.2, z + ez * (j - 2) * 3.2 - Math.cos(j * 2) * 2.2 * ex], [0.3, 0.3, 0.3], 3);
        });
    };
    D.solyony_ogurets = b => {        // Einmachglas mit Salzgurken, Dill und Lake
        b.dreh('g', 0xe2e8b0, [[0, 0], [6, 0], [6.8, 1], [6.8, 16], [6.2, 17.5], [5.2, 19], [5.2, 20], [0, 20]], [0, 0, 0], { seg: 12 });
        for (let i = 0; i < 5; i++) { const a = i * 1.26 + 0.3; b.zyl('g', i % 2 ? 0x6f8a2c : 0x58741e, [Math.cos(a) * 4.7, 2.6 + (i % 3) * 1.6, Math.sin(a) * 4.7], 2.7, 12 + (i % 2) * 1.5, { seg: 6 }); }
        for (let i = 0; i < 6; i++) b.kug('g', 0x2f3c10, [Math.cos(i * 2.1) * 6.7, 4 + i * 2.2, Math.sin(i * 2.1) * 6.7], [0.5, 0.5, 0.25], 3, { rot: [0, -i * 120, 0] });
        dillzweig(b, [1, 5, 1], [0, 0, 0], 4, 9);
        b.zyl('x', C.messing, [0, 19.6, 0], 5.8, 2.2, { seg: 12, oben: 5.5 });
        b.ring('x', C.messingD, 5.8, 0.25, [0, 20.9, 0], { seg: 12, rad: 3 });
        b.kug('m', 0xffffff, [-3.6, 15, 5.6], [0.8, 3, 0.25], 3);
    };
    D.goroshek = b => {
        b.kug('g', 0x4f9a36, [0, 3.2, 0], [13, 2.6, 3.6], 9);
        b.kug('g', 0x3f8a2c, [0, 4.7, 0], [12.4, 1, 3.3], 8);
        for (let i = 0; i < 5; i++) b.kug('g', 0x8fcf5a, [-7 + i * 3.6, 5.8, 0.4], [1.9, 1.9, 1.9], 5);
        for (let i = 0; i < 3; i++) b.kug('g', 0x8fcf5a, [-3 + i * 4, 1.4, 6.5 + i * 0.4], [1.6, 1.6, 1.6], 5);
        b.kug('g', 0x3f8a2c, [12.5, 3.4, 0], [3, 0.3, 1.6], 5);
    };
    D.ukrop = b => {
        for (let i = 0; i < 6; i++) dillzweig(b, [(i - 2.5) * 1.1, 0, 0], [0, 0, (i - 2.5) * 9], 8, 22 + (i % 3) * 2);
        b.ring('m', C.rot, 2, 0.4, [0, 4, 0], { seg: 8, rad: 3 });
    };
    D.griby = b => {
        const g = (x, z, sc, f) => {
            b.dreh('g', 0xf0e2c0, [[0, 0], [2.4, 0], [3.8, 6], [0, 7]], [x, 0, z], { seg: 6, s: [sc, sc, sc] });
            b.dreh('g', f, [[0, 6.2], [4.2, 6.8], [7.2, 9.4], [7.6, 12], [5.6, 14.2], [0, 14.8]], [x, 0, z], { seg: 8, s: [sc, sc, sc] });
            b.dreh('g', 0xe8d8a0, [[6.8, 8.6], [3.6, 6.4]], [x, 0, z], { seg: 8, s: [sc, sc, sc] });
        };
        g(-5.5, 0, 1, 0x8a5a2c); g(5.5, 2, 0.8, 0x9a6a38); g(0, -6.5, 0.7, 0x7a4a24);
    };
    D.yabloko = b => {
        const a = (x, z, f, f2) => {
            b.dreh('g', f, [[0, 0.3], [2.4, 0.2], [4.6, 1.6], [5.6, 4.2], [5.2, 7], [3.2, 8.2], [1.2, 7.6], [0, 7.2]], [x, 0, z], { seg: 10 });
            b.kug('g', f2, [x + 2.6, 4.4, z + 3.2], [2.6, 2.4, 2], 6, { rot: [10, 30, 0] });
            b.zyl('m', C.holzD, [x, 6.8, z], 0.28, 2.6, { seg: 4, rot: [0, 0, 10] });
            b.kug('m', 0x4f9a36, [x + 2.2, 8.6, z], [2.1, 0.2, 1], 5, { rot: [0, 20, -18] });
        };
        a(-5.2, 0, 0xb8261e, 0xd8483a); a(5.2, 1.5, 0x86b83c, 0xb8d850);
    };
    D.limon = b => {
        const l = (x, z, ry) => {
            b.kug('g', 0xf6d322, [x, 3.2, z], [4.4, 3.4, 3.4], 10, { rot: [0, ry, 0] });
            b.kug('g', 0xf6d322, [x + Math.cos(ry * DEG) * 4.8, 3.2, z - Math.sin(ry * DEG) * 4.8], [0.9, 0.9, 0.9], 5);
            b.kug('g', 0xf0c818, [x - Math.cos(ry * DEG) * 4.6, 3.2, z + Math.sin(ry * DEG) * 4.6], [0.8, 0.8, 0.8], 5);
        };
        l(-4, 1, 20); l(5, -2, -30);
        b.kug('m', 0x4f9a36, [0, 7.4, 5], [3.2, 0.2, 1.7], 5, { rot: [0, 30, -20] });
    };
    D.yagody = b => {
        b.kis('m', C.holzH, [0, 0, 0], [20, 5, 14]);
        b.kis('m', 0xdcc08a, [0, 4.9, 0], [18.6, 0.1, 12.6]);
        const e = zufall(7);
        for (let i = 0; i < 6; i++) b.kug('g', 0xc8182c, [-6 + (i % 3) * 5.2, 7.4 + (i > 2) * 2, -2.5 + (i > 2) * 3.4], [2.4, 2.8, 2.4], 6);
        for (let i = 0; i < 5; i++) b.kug('g', 0x2a3a8a, [-7 + i * 3.2 + e(), 7.3, 3.6], [1.3, 1.3, 1.3], 5);
        for (let i = 0; i < 4; i++) b.kug('g', 0xd8203a, [-4 + i * 3, 9.4, 1.5], [1.1, 1.1, 1.1], 5);
        b.kug('m', 0x3f8f2a, [2, 10.6, -2], [1.5, 0.2, 0.8], 5);
    };
    D.yaytso = b => {
        const ei = (x, z, f, ry) => b.dreh('g', f, [[0, 0], [3, 1.4], [3.8, 3.4], [3.5, 5.6], [2.4, 7.2], [0, 8.2]], [x, 0, z], { seg: 8, rot: [0, ry, 0] });
        ei(-4.6, 1, 0xf6efe0, 0); ei(0.2, 2.5, 0xdfb48a, 0); ei(4.8, 0.4, 0xf6efe0, 0);
        ei(-2, -4.4, 0xe3bd92, 0);
        b.kis('m', 0xb9a98a, [0, -0.5, -0.5], [16, 0.5, 14]);
    };
    D.moloko = b => {              // Tetra-Pak mit Giebel
        b.kis('m', 0xffffff, [0, 0, 0], [7, 18, 7]);
        b.prisma('m', 0xffffff, [[-3.5, 0], [3.5, 0], [0, 4]], 7, [0, 18, -3.5]);
        b.kis('m', 0xdfeafa, [-3.5, 22, 0], [7, 0.8, 0.8], { p: [0, 22, -0.4] });
        b.kis('m', 0x2a66b8, [0, 0, 3.52], [7, 3.5, 0.05]);
        b.kis('m', 0xffffff, [0, 0, 0], [0.1, 0.1, 0.1]);
        b.etikett('moloko', [0, 5, 3.58], [6.4, 3.2], {});
        b.kis('m', 0x2a66b8, [0, 12, 3.52], [7, 0.5, 0.05]);
        b.kug('g', 0xffffff, [0, 21.5, 0], [0.1, 0.1, 0.1], 3);
        b.zyl('g', 0x2a66b8, [-1.6, 19.5, 1.6], 1, 1.6, { seg: 8, rot: [30, 0, 0] });
    };
    D.smetana = b => {
        b.zyl('m', 0xfafafa, [-5, 0, 0], 5.6, 8.5, { seg: 14, oben: 6.2 });
        b.band('smetana', [-5, 1.5, 0], 5.9, 5.2, { oben: 6.06, seg: 14 });
        b.zyl('g', 0xc0303a, [-5, 8.5, 0], 6.4, 0.9, { seg: 14 });
        b.kug('g', C.schmand, [5, 1.4, 3], [4.8, 1.5, 4.8], 8);
        b.kug('g', C.schmand, [5, 2.9, 3], [2.8, 1.3, 2.8], 7);
        b.kegel('g', C.schmand, [5, 3.8, 3], 1, 1.4, { seg: 6 });
        loeffel(b, [8, 3, 7], [75, 40, 0], C.stahl, 12);
    };
    D.tvorog = b => {
        b.kis('m', 0xf0f6fb, [-6, 0, 0], [8, 11, 5.4]);
        b.prisma('m', 0xdfeaf4, [[0, 0], [8, 0], [4, 1.8]], 5.4, [-10, 11, -2.7]);
        b.etikett('tvorog', [-6, 3, 2.78], [7.2, 3.6]);
        b.kis('m', 0x2f8fb8, [-6, 8, 2.78], [8, 1, 0.05]);
        schuessel(b, 6.5, 4.5, C.weiss, C.kobalt, [8.5, 0, 0]);
        const e = zufall(5);
        b.dreh('g', 0xfdfdf8, [[5.3, 3], [3, 4.2], [0, 5.4]], [8.5, 0, 0], { seg: 10 });
        for (let i = 0; i < 5; i++) { const a = i * 2.4 + e(), rr = 0.5 + (i % 3) * 1.3; b.kug('m', 0xf3f2e4, [8.5 + Math.cos(a) * rr, 5.4 + (4 - rr) * 0.15, Math.sin(a) * rr], [1.1, 0.8, 1.1], 5); }
    };
    D.kvas = b => {
        b.dreh('g', 0xb86a1c, [[0, 0], [3.4, 0], [4.2, 0.8], [4.2, 23], [3.4, 26], [2, 28], [1.9, 29], [0, 29]], [0, 0, 0], { seg: 12 });
        b.dreh('g', 0x7a3f10, [[3.4, 23], [4.3, 23.4]], [0, 0, 0], { seg: 12 });
        b.zyl('g', 0xf8f8f8, [0, 29, 0], 2.3, 2.1, { seg: 10 });
        b.zyl('g', 0xf8f8f8, [0, 30.9, 0], 2.4, 0.4, { seg: 10 });
        b.band('kvas', [0, 5, 0], 4.3, 14, { seg: 14 });
        b.dreh('g', 0xd89a40, [[4.15, 24], [4.15, 21.5]], [0, 0, 0], { seg: 12 });
        b.kug('g', 0xf3e0a8, [-2, 22.5, 3.6], [0.5, 0.5, 0.2], 3);
    };
    D.maslo = b => {
        b.kis('m', 0xf1f1ec, [-4, 0, 0], [12, 4.6, 6.4]);          // Butterpackung
        b.kis('m', 0xe0e0d8, [-4, 4.6, 0], [12, 0.15, 6.4]);
        b.etikett('maslo', [-4, 0.5, 3.26], [11, 3.6]);
        b.kis('g', 0xf3d870, [10, 0, 2], [9, 4.2, 5.4], { rot: [0, -14, 0] });      // angeschnittenes Stück
        b.kis('g', 0xf8e69a, [10, 4.2, 2], [9, 0.12, 5.4], { rot: [0, -14, 0] });
        b.kis('g', 0xf6df80, [3, 0, 11], [4.4, 3.4, 0.8], { rot: [0, 18, 0] });
        b.kis('g', 0xf3d870, [8.4, 0, 11.4], [4.4, 3.4, 0.8], { rot: [0, -6, 0] });
        b.kis('x', C.stahl, [14, 0.3, 8], [1.8, 0.3, 7], { rot: [0, 30, 0] });
        b.kis('m', 0x7a5a38, [17, 0.3, 4], [1.8, 1, 5], { rot: [0, 30, 0] });
    };
    D.rast_maslo = b => {
        b.dreh('g', 0xf0b820, [[0, 0], [4.2, 0], [5, 1], [5, 20], [4, 23], [2.2, 25.5], [2.1, 28], [0, 28]], [0, 0, 0], { seg: 12 });
        b.dreh('g', 0xffd84a, [[4.6, 18], [0, 18]], [0, 0, 0], { seg: 6, s: [0.2, 0.2, 0.2] });
        b.zyl('g', C.gruenD, [0, 27, 0], 2.4, 3, { seg: 10 });
        b.zyl('g', C.gruen, [0, 30, 0], 2.7, 0.5, { seg: 10 });
        b.band('rastmaslo', [0, 3, 0], 5.1, 13, { seg: 14 });
        b.kug('g', 0xfff0a0, [-3, 21, 3.6], [0.7, 2.6, 0.3], 3);
    };
    D.mayonez = b => {              // Standbeutel
        b.kis('g', 0xfff3c0, [0, 0, 0], [12, 15, 4.4]);
        b.prisma('g', 0xfff3c0, [[-6, 0], [6, 0], [3, 5], [-3, 5]], 4.4, [0, 15, -2.2]);
        b.zyl('g', 0xc0303a, [0, 20, 0], 1.7, 2.6, { seg: 10 });
        b.kis('g', 0xf0e0a0, [0, 19.5, 0], [12.4, 0.7, 1.2]);
        b.etikett('mayonez', [0, 4, 2.28], [10.4, 5.2], {});
        b.kis('g', 0xc0303a, [0, 11.5, 2.24], [12, 3, 0.05]);
        b.kug('g', 0xfff8dc, [14, 1.2, 2], [4, 1.3, 3.4], 8);
        b.kug('g', 0xfff8dc, [14, 2.6, 2], [2.4, 1.1, 2], 7);
    };
    D.muka = b => {
        b.kis('m', 0xf3ead6, [-4, 0, 0], [14, 22, 6.8]);
        b.kis('m', 0xe4d8bc, [-4, 22, 0], [14, 1.6, 5]);
        b.kis('m', 0xcdbf9e, [-4, 22, 0], [14, 0.3, 5.2]);
        b.etikett('muka', [-4, 8, 3.45], [11, 5.5]);
        const e = zufall(2);
        b.kug('m', 0xfaf7ee, [11, 1.4, 4], [5.5, 1.5, 4.4], 8);
        b.kug('m', 0xfaf7ee, [11, 2, 4], [3, 1, 2.4], 6);
        for (let i = 0; i < 6; i++) b.kug('m', 0xfaf7ee, [6 + i * 2.2, 0.3, 8 + e() * 2], [0.5, 0.3, 0.5], 3);
    };
    D.grechka = b => {
        b.kis('m', 0xb98a52, [-4, 0, 0], [12, 20, 5.6]);
        b.kis('m', 0xa0763f, [-4, 20, 0], [12, 1.4, 4.2]);
        b.etikett('grechka', [-4, 7, 2.88], [10, 5]);
        const e = zufall(9);
        b.kug('m', 0x7a4a22, [10, 1.3, 3], [5.2, 1.4, 4.6], 8);
        for (let i = 0; i < 14; i++) { const a = e() * 6.28, r = 1 + e() * 4.3; b.kegel('m', i % 3 ? 0x8a5a2a : 0x5a3a16, [10 + Math.cos(a) * r, 1.6 + (4.6 - r) * 0.22, 3 + Math.sin(a) * r * 0.9], 0.45, 0.8, { seg: 3, rot: [e() * 60, e() * 360, e() * 60] }); }
    };
    D.sakhar = b => {
        b.kis('m', 0xffffff, [-4, 0, 0], [12, 18, 6]);
        b.kis('m', 0xe3ebf4, [-4, 18, 0], [12, 1.4, 4.4]);
        b.etikett('sahar', [-4, 7, 3.05], [10, 5]);
        for (let i = 0; i < 7; i++) b.kis('m', 0xfdfdfd, [8 + (i % 3) * 1.65, (i > 2 ? 1.5 : 0), 2 + (i % 2) * 0.3 + (i > 4 ? 2 : 0)], [1.5, 1.5, 1.5], { rot: [0, i * 13, 0] });
        b.kug('m', 0xffffff, [12, 0.8, 7], [3.4, 0.9, 2.8], 7);
    };
    D.sol = b => {
        b.kis('m', 0xdce8f4, [-4, 0, 0], [12, 18, 5.4]);
        b.kis('m', 0xc2d4ea, [-4, 18, 0], [12, 1.4, 4]);
        b.etikett('sol', [-4, 7, 2.78], [10, 5]);
        b.dreh('g', 0xd8c9a0, [[0, 0], [4, 0], [4.6, 1], [4.4, 5.5], [5.2, 6.5], [0, 6.5]], [10, 0, 2], { seg: 10 });
        b.kug('m', 0xffffff, [10, 6.8, 2], [3.6, 1.1, 3.6], 7);
        for (let i = 0; i < 6; i++) b.kug('m', 0xffffff, [6 + i * 1.3, 0.3, 7 + (i % 2)], [0.35, 0.3, 0.35], 3);
    };
    D.perets = b => {              // Pfeffermühle
        b.dreh('m', C.holzD, [[0, 0], [3.6, 0], [4.2, 0.8], [3, 7], [2.6, 9], [3.2, 12], [3.9, 14.5], [3.2, 16], [0, 16.4]], [0, 0, 0], { seg: 12 });
        b.zyl('x', C.stahl, [0, 16, 0], 1.3, 3.2, { seg: 8 });
        b.kug('x', C.dunkel, [0, 19.6, 0], [2.4, 1.5, 2.4], 8);
        b.kis('x', C.stahl, [0, 3.6, 3.6], [1.6, 0.8, 0.3]);
        const e = zufall(11);
        for (let i = 0; i < 9; i++) b.kug('m', 0x232326, [8 + e() * 7, 0.8, -3 + e() * 8], [0.75, 0.75, 0.75], 4);
    };
    D.lavr = b => {
        const blatt = (x, z, ry, rz, f) => {
            b.kug('m', f, [x, 2.2, z], [3.1, 0.35, 7.8], 8, { rot: [0, ry, rz] });
            b.kis('m', 0xb8c070, [x, 2.5, z], [0.35, 0.1, 13.4], { rot: [0, ry, rz], p: [x, 2.55, z] });
        };
        blatt(-3, 0, 14, 6, 0x6a8a2c); blatt(3.5, 0.5, -20, -10, 0x7a9638); blatt(0, 1, 70, 2, 0x5a7a22);
        b.zyl('m', 0x6a5a28, [-3, 2.2, 7], 0.4, 3, { seg: 4, rot: [80, 14, 0] });
        b.kug('m', 0x9a7a3a, [8, 1.2, -4], [2.2, 0.4, 3.8], 6, { rot: [0, 40, 0] });
    };
    D.tomat_pasta = b => {
        b.dreh('x', 0xd92c20, [[0, 0], [2.2, 0], [2.8, 0.8], [2.9, 16], [2.2, 16.3], [0, 16.3]], [-4, 0, 0], { seg: 10 });
        b.kis('x', 0xc8c8cc, [-4, 15, 0], [6, 2.4, 0.7], {});
        b.kis('x', 0xb8b8bc, [-4, 17.1, 0], [5.8, 0.2, 0.6]);
        b.zyl('g', 0xf8f8f8, [-4, 0, 0], 1.9, 2.6, { seg: 8 });
        b.band('tomat', [-4, 3.4, 0], 2.9, 10, { seg: 10, oben: 2.88 });
        b.kug('g', 0xd92c20, [6, 1.4, 4], [3.4, 1.5, 3.2], 8);
        b.kug('g', 0xe83a22, [6, 2.7, 4], [2, 1, 2], 6);
    };
    D.myaso = b => {
        b.kug('g', 0xb8283a, [0, 4.4, 0], [10.5, 4.2, 6.5], 9, { rot: [0, 18, 0] });
        b.kug('g', 0xa8222f, [-3, 6.2, 1], [6, 2.6, 4], 7, { rot: [0, 40, 0] });
        b.kug('g', 0xf3e6dc, [3, 6.8, -1.5], [6.4, 1.6, 3.4], 7, { rot: [0, -12, 0] });
        b.kug('g', 0xe8d4c8, [-5, 3.4, 5.8], [4, 1.2, 1], 5, { rot: [0, 18, 0] });
        for (let i = 0; i < 3; i++) b.kug('g', 0xf0e0d4, [-3 + i * 4, 5 + (i % 2), 5.9 - (i % 2)], [0.5, 2.6, 0.3], 4, { rot: [0, 18, i * 8] });
        b.ring('m', 0xe8d9a8, 5.5, 0.35, [0, 2.6, 0], { rot: [90, 18, 0], rad: 3, seg: 14, s: [1.1, 1.1, 0.7] });
        b.kis('m', 0xe6d6b0, [0, -0.3, 0], [24, 0.4, 18]);
    };
    D.farsh = b => {
        b.kis('m', 0xf2f2ee, [0, 0, 0], [24, 2.4, 17]);
        b.kis('m', 0xe3e3de, [0, 2.4, 0], [22.4, 0.4, 15.4]);
        [[8.5, 0xd86e80], [6.2, 0xe28090], [3.8, 0xd86e80]].forEach(([r, f], i) => b.ring('m', f, r, 1.8, [0, 4.6 + i * 1.5, 0], { rad: 4, seg: 12 }));
        b.kug('m', 0xe28090, [0, 8.6, 0], [3.4, 1.6, 3.4], 6);
        const e = zufall(4);
        for (let i = 0; i < 4; i++) b.kug('m', 0xd86e80, [-9 + e() * 18, 3.2, 5.5 + e() * 2.5], [1.6, 1, 1.1], 5);
    };
    D.kolbasa = b => {
        b.zyl('g', 0xb04840, [-9, 4.3, 2], 3.1, 22, { seg: 10, rot: [0, 0, -90] });
        b.kug('g', 0xa83e38, [-9.4, 4.3, 2], [1.4, 3.1, 3.1], 6);
        b.kug('g', 0xa83e38, [12.6, 4.3, 2], [1.4, 3.1, 3.1], 6);
        b.ring('m', 0xd8c08a, 3.2, 0.25, [-6, 4.3, 2], { rot: [0, 0, 90], rad: 3, seg: 10 });
        for (let i = 0; i < 3; i++) {
            b.zyl('g', 0xd97a7a, [-4 + i * 4.6, 0, 11 - i * 0.6], 3.1, 0.7, { seg: 10, rot: [-18 + i * 3, 0, 0] });
            b.kug('m', 0xf3e0d0, [-4 + i * 4.6 + 1, 0.95, 11 - i * 0.6], [0.6, 0.15, 0.6], 3);
        }
    };
    D.khleb = b => {
        b.kis('m', 0x7a4a24, [0, 0, 0], [26, 6.5, 11]);
        b.kug('m', 0x8c5a2c, [0, 6.2, 0], [13, 3.6, 5.5], 10);
        for (let i = 0; i < 3; i++) b.kis('m', 0x5a2e12, [-7 + i * 7, 9.5, 0], [1.6, 0.35, 7.4], { rot: [0, 8, 0] });
        b.kis('m', 0x5a3416, [-3, 0, 14], [10, 8, 1.6], { rot: [0, 8, 0] });
        b.kis('m', 0xb08050, [-3, 0.5, 15.2], [8.8, 6.9, 0.2], { rot: [0, 8, 0] });
        b.kis('m', 0x5a3416, [10, 0, 13], [9.4, 7.6, 1.6], { rot: [0, -18, 0] });
        b.kis('m', 0xa87848, [10, 0.5, 14.2], [8.2, 6.5, 0.2], { rot: [0, -18, 0] });
    };
    D.myod = b => {
        b.dreh('g', 0xe09a14, [[0, 0], [5.6, 0], [6.4, 1], [6.4, 11], [5.4, 12.6], [4.6, 13.4], [0, 13.4]], [0, 0, 0], { seg: 14 });
        b.dreh('g', 0xf6b830, [[6.1, 3], [6.1, 10]], [0, 0, 0], { seg: 14 });
        b.zyl('m', 0xf0e0b0, [0, 13.2, 0], 5.2, 2, { seg: 14 });
        b.zyl('x', C.messing, [0, 14.8, 0], 5.3, 0.9, { seg: 14 });
        b.band('myod', [0, 3, 0], 6.45, 8, { oben: 6.3, seg: 14 });
        b.zyl('m', C.holzH, [10, 0, 0], 0.5, 14, { seg: 5, rot: [0, 0, 70], p: [8, 1, 3] });
        b.kug('m', C.holzH, [8.3, 5.5, 3], [1.3, 1.9, 1.3], 8, { rot: [0, 0, 70] });
        b.kug('g', 0xe8a418, [-8, 0.5, 7], [4.2, 0.4, 3.4], 7);
        b.kug('g', 0xf0b02a, [6, 0.5, 8], [1.8, 0.35, 1.6], 6);
    };
    D.varenye = b => {
        b.dreh('g', 0xb41c30, [[0, 0], [5.4, 0], [6.2, 1], [6.2, 9], [5.2, 10.6], [0, 10.6]], [0, 0, 0], { seg: 12 });
        b.dreh('m', 0xd8c8a0, [[5, 10.6], [6.4, 10.8], [7.6, 8.6], [5.6, 8.4]], [0, 0, 0], { seg: 12 });       // Stoffdeckel mit Band
        b.dreh('m', 0xd83a3a, [[0, 12.4], [3.2, 12], [5.2, 11.2], [6.6, 10.2], [7.4, 8.6]], [0, 0, 0], { seg: 12 });
        b.ring('m', 0xc8b878, 6.5, 0.3, [0, 10.2, 0], { rad: 3, seg: 12 });
        b.band('varenye', [0, 1.5, 0], 6.3, 7, { oben: 6.25, seg: 12 });
        for (let i = 0; i < 2; i++) b.kug('g', 0xc8182c, [9 + i * 2.8, 1.4, 4 - i * 1.8], [1.5, 1.7, 1.5], 5);
    };
    D.drozhzhi = b => {
        b.kis('m', 0xece0c2, [-3, 0, 0], [10, 3, 5]);
        b.kis('m', 0xf4f1e8, [-3, 3, 0], [10.4, 0.4, 5.2]);
        b.kis('m', 0xf6f0e0, [-3, 0, 2.52], [10, 3, 0.05]);
        b.etikett('drozhzhi', [-3, 0.4, 2.62], [8.4, 2.4]);
        b.kis('m', 0xe6d8b0, [8, 0, 0], [4.4, 3, 4], { rot: [0, 20, 0] });
        b.kis('m', 0xdccc9a, [10, 0, 4.6], [3, 2, 2.5], { rot: [0, -30, 0] });
        for (let i = 0; i < 5; i++) b.kug('m', 0xe6d6a8, [4 + i * 1.8, 0.4, 6.6 + (i % 2)], [0.7, 0.4, 0.7], 4);
    };
    // ---------------------------------------------------------------- Zusätze
    D.ryba = b => {
        b.kug('g', 0x6a8aa0, [0, 5, 0], [15, 4.6, 3.2], 10);
        b.kug('g', 0xd8e2ea, [-1, 3.2, 1.8], [12, 2.6, 1.6], 8);
        b.kug('g', 0x9fb7c6, [0, 7, 0.4], [11, 1.6, 2.6], 8);
        b.kegel('g', 0x5a7890, [-15.4, 5, 0], 3.4, 6.5, { seg: 8, rot: [0, 0, 90] });
        b.prisma('g', 0x5a7890, [[0, 0], [8, 6], [8, -6]], 0.5, [-20, 5, -0.2], { rot: [0, 0, 0], s: [1, 0.55, 1] });
        b.prisma('g', 0x5a7890, [[-5, 0], [3, 0], [0, 3.6]], 0.4, [-1, 8.4, -0.2]);
        b.prisma('g', 0x7a98ac, [[0, 0], [5, 0], [0, -3]], 0.4, [9, 0.8, 1.4]);
        b.kug('g', 0xffffff, [11.5, 5.7, 2.9], [1.1, 1.1, 0.4], 5); b.kug('g', C.dunkel, [11.6, 5.7, 3.2], [0.55, 0.55, 0.2], 5);
        b.kug('g', 0xc03030, [9, 4.6, 2.7], [0.4, 2.2, 0.2], 4);
        for (let i = 0; i < 4; i++) b.kug('m', 0x4a6a80, [-4 + i * 3.6, 6.4 + (i % 2) * 0.4, 2.6], [0.35, 1, 0.1], 3);
    };
    D.kuritsa = b => {
        b.kug('g', 0xc47a30, [0, 8.4, 0], [14, 8.6, 9], 10);
        b.kug('g', 0xd89040, [0, 11.8, 0], [10, 4.4, 6.4], 8);
        [-1, 1].forEach(s => {
            b.kug('g', 0xb86a24, [s * 9.5, 5, 5.6], [3.4, 3.6, 3.4], 7);
            b.zyl('g', 0xb86a24, [s * 9.5, 2, 6], 1.5, 3.6, { seg: 6, rot: [-20, 0, 0] });
            b.kug('g', 0xf0e0c8, [s * 9.5, 0.8, 8.5], [1.4, 1, 1.3], 5);
            b.kug('g', 0xd89040, [s * 13.8, 11, 0], [1.4, 4.6, 2.8], 6, { rot: [0, 0, s * 25] });
        });
        b.kug('g', 0xc47a30, [0, 9.4, -7.8], [3, 3, 2.6], 6);
        b.kug('g', 0xe8b060, [0, 12.8, 4], [4, 1.6, 3], 6);
    };
    D.syr = b => {
        b.prisma('g', 0xf3c038, [[-9, 0], [9, -6.5], [9, 6.5]], 8, [0, 0, 0], { rot: [-90, 0, 0] });
        b.kis('g', 0xe2a82c, [9, 0, 0], [0.4, 8, 13]);
        b.kis('g', 0xfbd868, [-9, 8, 0], [0.1, 0.1, 0.1]);
        [[-1, 0.5, 1.3], [3, -2.2, 1.0], [5.6, 2.6, 1.2], [6.8, -0.4, 0.9], [0.8, 2.6, 0.9]].forEach(([x, z, r]) => b.zyl('m', 0xd9a520, [x, 8, z], r, 0.2, { seg: 8 }));
        b.prisma('g', 0xf6c848, [[-6, 0], [6, -4.4], [6, 4.4]], 1.4, [2, 0, 15], { rot: [-90, 12, 0] });
        b.prisma('g', 0xf3c038, [[-6, 0], [6, -4.4], [6, 4.4]], 1.4, [-5, 0, 12], { rot: [-90, 40, 0] });
    };
    D.orekhi = b => {
        const nuss = (x, z, ry) => {                  // Walnuss mit Naht
            b.kug('m', 0xc4a068, [x, 2.9, z], [3.1, 2.9, 2.6], 7, { rot: [0, ry, 0] });
            b.ring('m', 0x7a5a2c, 3.1, 0.3, [x, 2.9, z], { rad: 3, seg: 8, rot: [90, ry, 0], s: [1, 1, 0.93] });
        };
        nuss(-5, 1, 20); nuss(0.5, 5.4, -30);
        b.dreh('m', 0x9a7040, [[0, 0], [3.2, 1.6], [4.6, 3.8], [3.4, 2], [0, 1.4]], [7, 0, -1], { seg: 7 });
        b.kug('g', 0xedd8a8, [6.4, 3.1, -1.2], [2.1, 1.3, 1.8], 5);
        b.kug('g', 0xe6cc94, [8.2, 3.2, -0.6], [1.9, 1.2, 1.6], 5);
        for (let i = 0; i < 3; i++) b.kug('g', 0xa8662c, [-6 + i * 3, 1.4, 9 + (i % 2)], [1.25, 1.35, 1.25], 5);
        b.kug('m', 0xd8b878, [3, 1.2, 10], [2.8, 1.2, 2.2], 5, { rot: [0, 10, 0] });
    };
    D.ris = b => {
        b.kis('m', 0xffffff, [-4, 0, 0], [12, 20, 5.4]);
        b.kis('m', 0xe3ebf4, [-4, 20, 0], [12, 1.4, 4]);
        b.etikett('ris', [-4, 7.5, 2.78], [10, 5]);
        b.kug('m', 0xfdfcf4, [10, 1.4, 3], [5, 1.5, 4.4], 8);
        const e = zufall(21);
        for (let i = 0; i < 12; i++) { const a = e() * 6.28, r = 0.5 + e() * 5; b.kug('m', 0xfffef8, [10 + Math.cos(a) * r, 1.4 + (5 - r) * 0.2, 3 + Math.sin(a) * r * 0.85], [0.55, 0.28, 0.28], 3, { rot: [0, e() * 360, 0] }); }
    };
    D.makarony = b => {
        b.kis('m', 0xffd84a, [-5, 0, 0], [11, 18, 4]);
        b.kis('g', 0xf6e6b0, [-5, 6, 2.02], [8, 9, 0.1]);
        b.kis('m', 0xe6a418, [-5, 18, 0], [11, 1.2, 3]);
        b.etikett('makarony', [-5, 1, 2.1], [10, 4.4], {});
        for (let i = 0; i < 5; i++) b.ring('g', 0xf0c850, 2, 0.8, [9 + (i % 3) * 3.2, 0.8, 1 + Math.floor(i / 3) * 4.4], { arc: Math.PI * 1.2, rad: 4, seg: 6, rot: [0, i * 70, 0] });
    };
    D.banan = b => {
        const ban = (x, z, ry) => {
            b.ring('g', 0xf5d63a, 11, 2, [x, 2, z], { arc: Math.PI * 0.62, rad: 5, seg: 10, rot: [0, ry, 0] });
        };
        ban(-5, -4, 0); ban(-4, 1, 6); ban(-3, 6, 12);
        b.zyl('m', 0x7a8a30, [-5.4, 0, -4.8], 1.4, 3, { seg: 5, rot: [0, 0, 20] });
        b.kug('m', 0x4a3a1a, [-4.6, 2, 15.5], [0.9, 0.9, 0.9], 4);
    };
    D.apelsin = b => {
        const o = (x, z, r) => {
            b.kug('g', 0xf08a14, [x, r, z], [r, r * 0.95, r], 11);
            b.kug('m', 0x3a7a22, [x, r * 1.9, z], [0.6, 0.2, 0.6], 4);
        };
        o(-4.6, 0, 4.4); o(4.6, 1, 4);
        b.kug('m', 0x4f9a36, [-1, 9.2, 0], [2.4, 0.2, 1.2], 5, { rot: [0, 30, -20] });
        b.kug('g', 0xf59a22, [0, 1.2, 8], [3.2, 1.2, 3.2], 8, { p: [0, 0, 0] });
        b.dreh('g', 0xffc65a, [[3.1, 2.4], [0, 2.6]], [0, 0, 8], { seg: 8 });
        for (let i = 0; i < 4; i++) b.kis('m', 0xf5e2b0, [0, 2.6, 8], [0.1, 0.15, 3.1], { rot: [0, i * 45, 0], p: [0, 2.64, 8] });
    };
    D.shokolad = b => {
        b.kis('m', 0x4a2214, [0, 0, 0], [8, 0.8, 17]);
        for (let x = 0; x < 3; x++) for (let z = 0; z < 6; z++) b.kis('g', 0x5e2c1a, [-2.4 + x * 2.4, 0.8, -7 + z * 2.8], [2.1, 0.5, 2.5]);
        b.kis('m', 0x3a6fc8, [0, -0.01, 8.8], [8.6, 0.6, 6]);
        b.kis('x', 0xe8e8ee, [0, 0.55, 6.2], [8.4, 0.12, 4.8]);
        b.etikett('shokolad', [0, 0.8, 9.2], [7.4, 3.7], { rot: [-90, 0, 0], p: [0, 0.7, 11.6] });
        b.kis('g', 0x3a6fc8, [0, 0, -9], [8.2, 0.5, 4.6]);
    };
    D.tort = b => {
        teller(b, 14, C.weiss, C.kobalt, [0, 0, 0]);
        b.zyl('g', 0x6a3a1c, [0, 1, 0], 9.4, 4.6, { seg: 12 });
        b.zyl('g', 0xfff0d0, [0, 3.4, 0], 9.7, 1.3, { seg: 12 });
        b.zyl('g', 0xfff0d0, [0, 7, 0], 9.7, 1.3, { seg: 12 });
        b.zyl('g', 0x4a2214, [0, 8.4, 0], 9.5, 1.1, { seg: 12 });
        b.ring('g', 0xfff0d0, 8.2, 0.7, [0, 9.7, 0], { rad: 3, seg: 12 });
        for (let i = 0; i < 5; i++) b.kug('g', 0xc8182c, [Math.cos(i * 1.257) * 6, 10.6, Math.sin(i * 1.257) * 6], [1.3, 1.5, 1.3], 5);
        b.zyl('m', 0xf0d85a, [0, 9.7, 0], 0.4, 5, { seg: 4 });
        b.kug('g', 0xff9a20, [0, 15.2, 0], [0.5, 0.9, 0.5], 4);
    };
    D.konfety = b => {
        const bon = (x, z, ry, f, f2) => {
            b.kug('g', f, [x, 1.6, z], [3, 1.6, 1.8], 7, { rot: [0, ry, 0] });
            [-1, 1].forEach(s => b.kegel('g', f2, [x + Math.cos(ry * DEG) * s * 3, 1.6, z - Math.sin(ry * DEG) * s * 3], 1.5, 3, { seg: 5, rot: [0, ry, -s * 90] }));
        };
        bon(-4.6, 0, 10, 0xd8344a, 0xffe2a8); bon(2, 2, -30, 0x3a6fc8, 0xe8f0ff); bon(5, -3.6, 50, 0xf2b318, 0xfff3c0);
        bon(-2, -4.6, -10, 0x2f8f3a, 0xd8f0d0); bon(-1, 5.6, 80, 0xc03a9a, 0xffe0f4);
    };
    D.chay = b => {                   // Teeglas im Henkelhalter
        b.dreh('x', C.stahl, [[0, 0], [3.8, 0.5], [4, 3], [4.1, 7.6], [3.4, 7.2], [3.5, 3], [0, 0.8]], [0, 0, 0], { seg: 10 });
        b.dreh('g', 0xd89a40, [[3.3, 8.2], [3.5, 3.4], [0, 3.2]], [0, 0, 0], { seg: 10 });
        b.dreh('g', 0xe3a640, [[3.4, 8.2], [0, 8.2]], [0, 0, 0], { seg: 10 });
        b.dreh('g', 0xe9cf9a, [[3.5, 9.3], [3.7, 9.9], [3.4, 9.9], [3.4, 8.9]], [0, 0, 0], { seg: 10 });
        b.ring('x', C.stahl, 3.8, 0.5, [4.6, 4, 0], { arc: Math.PI, rot: [0, 0, -90], rad: 3, seg: 8 });
        b.kug('g', 0xf5d63a, [-2.4, 8.4, 0], [1.2, 1.2, 0.18], 6, { rot: [0, 0, 10] });
        b.zyl('x', C.stahl, [0.8, 2.5, 0.8], 0.25, 9, { seg: 4, rot: [-8, 0, 12] });
        teller(b, 7.5, C.weiss, C.kobalt, [0, -1.4, 0], { seg: 12 });
    };
    D.kofe = b => {
        b.dreh('g', C.weiss, [[0, 0], [2.8, 0], [3.3, 0.5], [4.8, 6.5], [4.9, 6.7], [4.5, 6.7], [3.1, 1.2], [0, 1]], [0, 0, 0], { seg: 12 });
        b.dreh('g', 0x2a1408, [[4.4, 5.8], [0, 5.9]], [0, 0, 0], { seg: 12 });
        b.dreh('g', 0xc8a070, [[3.2, 5.95], [1, 6]], [-0.6, 0, 0.4], { seg: 8 });
        b.ring('g', C.weiss, 2.2, 0.5, [5.4, 3.8, 0], { arc: Math.PI * 1.3, rot: [0, 0, 90], rad: 4, seg: 8 });
        teller(b, 7.5, C.weiss, C.kobalt, [0, -1.4, 0]);
        for (let i = 0; i < 3; i++) b.kug('g', 0x3a2010, [-6 + i * 1.6, -0.5, 9 + (i % 2) * 1.2], [0.8, 0.55, 0.55], 5, { rot: [0, 40 * i, 0] });
        b.kis('x', C.stahl, [6, -1.2, 5], [0.6, 0.3, 7], { rot: [0, 20, 0], p: [8, -0.6, 8] });
    };
    D.sok = b => {
        b.kis('m', 0xf79a28, [-5, 0, 0], [7, 18, 5]);
        b.prisma('m', 0xf79a28, [[-3.5, 0], [3.5, 0], [0, 3.4]], 5, [-5, 18, -2.5]);
        b.etikett('sok', [-5, 4, 2.58], [6.2, 3.1]);
        b.zyl('m', 0xf8f8f8, [-5, 21.4, 0], 0.5, 1, { seg: 6 });
        b.zyl('m', 0xe8f0f8, [-3, 20, 0], 0.25, 12, { seg: 4, rot: [0, 0, 24] });
        b.dreh('g', 0xe6e8ee, [[0, 0], [3, 0], [3.7, 10], [3.4, 10], [3, 1], [0, 1]], [7, 0, 4], { seg: 10 });
        b.dreh('g', 0xff9a1c, [[3.4, 7.6], [0, 7.6]], [7, 0, 4], { seg: 10 });
        b.kug('g', 0xf5a02a, [10.4, 10.2, 4], [2.2, 2.2, 0.35], 9, { rot: [0, 0, 20] });
        b.kug('g', 0xffd080, [10.4, 10.2, 4.05], [1.7, 1.7, 0.2], 7);
    };
    D.voda = b => {
        b.dreh('g', 0xbfe2f2, [[0, 0], [3, 0], [3.7, 0.8], [3.7, 16], [3, 19], [1.9, 21], [1.8, 22.4], [0, 22.4]], [0, 0, 0], { seg: 12 });
        b.dreh('g', 0x9fd0e8, [[3.65, 12], [3.65, 1], [0, 1]], [0, 0, 0], { seg: 12 });
        b.zyl('g', 0x2a78d0, [0, 22.2, 0], 2.1, 1.8, { seg: 10 });
        b.band('voda', [0, 6, 0], 3.78, 8, { seg: 14 });
    };
    D.morozhenoe = b => {
        b.kegel('m', 0xd8a458, [0, 0, 0], 3.8, 13, { seg: 10, rot: [180, 0, 0], p: [0, 13, 0] });
        for (let i = 0; i < 5; i++) b.kis('m', 0xb8823a, [0, 0, 0], [0.12, 11.5, 0.12], { rot: [0, i * 36, 0], p: [Math.cos(i * 1.2) * 1.4, 1, Math.sin(i * 1.2) * 1.4] });
        b.kug('g', 0xfff0c8, [0, 15.2, 0], [4.6, 4.2, 4.6], 10);
        b.ring('g', 0xfff0c8, 4.2, 0.8, [0, 13.4, 0], { rad: 4, seg: 10 });
        b.kug('g', 0xf59ab0, [0.4, 19.6, 0], [4.2, 3.8, 4.2], 10);
        b.ring('g', 0xf59ab0, 3.8, 0.7, [0.4, 18, 0], { rad: 4, seg: 10 });
        b.kug('g', 0xc8182c, [0.6, 24, 0], [1.1, 1.1, 1.1], 6);
        b.zyl('m', 0x3a8a2a, [0.6, 24.8, 0], 0.15, 1.8, { seg: 3 });
    };
    D.salat = b => {
        schuessel(b, 13, 8, C.weiss, C.kobalt);
        const e = zufall(31);
        for (let i = 0; i < 6; i++) { const a = i * 1.1 + e(), r = 2.5 + (i % 3) * 3.2; b.kug('m', i % 2 ? 0x7ab648 : 0x5a9a38, [Math.cos(a) * r, 8 + (i % 3) * 1, Math.sin(a) * r], [4.4, 0.6, 3], 6, { rot: [e() * 40, a / DEG, e() * 40] }); }
        for (let i = 0; i < 2; i++) b.kug('g', 0xe03a22, [Math.cos(i * 3 + 0.5) * 4.6, 8.6, Math.sin(i * 3 + 0.5) * 4.6], [2.1, 1.1, 1.6], 5, { rot: [0, i * 60, 20] });
        for (let i = 0; i < 3; i++) b.zyl('g', i % 2 ? 0xa8d27a : 0x8abe5a, [Math.cos(i * 2 + 1) * 6.5, 9, Math.sin(i * 2 + 1) * 6.5], 1.8, 0.35, { seg: 8, rot: [20, i * 20, 10] });
    };
    D.sup = b => {
        schuessel(b, 11.5, 6.6, C.weiss, C.kobalt);
        flaeche(b, 0xe8b838, 10, 5.2, [0, 0, 0], 0.15);
        for (let i = 0; i < 5; i++) b.zyl('g', 0xf08a1c, [Math.cos(i * 2.2) * 4.6, 5.3, Math.sin(i * 2.2) * 4.6], 1.3, 0.4, { seg: 8 });
        for (let i = 0; i < 4; i++) b.kug('g', 0xf3dc9a, [Math.cos(i * 1.7 + 0.5) * 6.6, 5.4, Math.sin(i * 1.7 + 0.5) * 6.6], [2.6, 0.5, 0.5], 4, { rot: [0, i * 40, 0] });
        b.kug('m', 0x4f9a36, [-1, 5.6, 1], [1.4, 0.2, 0.8], 5, { rot: [0, 30, 0] });
        b.kug('m', 0x4f9a36, [2, 5.6, -3], [1.4, 0.2, 0.8], 5, { rot: [0, 80, 0] });
    };
    D.sousiski = b => {
        [[-4, -5, 0], [-1, 0, 6], [2, 5, -5]].forEach(([x, z, ry]) => {
            b.zyl('g', 0xe6968a, [x - 8, 0, z], 1.8, 16, { seg: 8, rot: [0, ry, 90], p: [x - 8, 1.8, z] });
            b.kug('g', 0xdc8a7e, [x - 8.4, 1.8, z], [1.1, 1.8, 1.8], 6);
            b.kug('g', 0xdc8a7e, [x + 8.4, 1.8, z], [1.1, 1.8, 1.8], 6);
        });
        b.kug('g', 0xe6b020, [-3, 3.6, 3], [4, 0.5, 0.5], 4, { rot: [0, 40, 0], p: [-3, 3.9, 3] });
        b.kug('g', 0xc82a1c, [3, 3.8, -1], [3.6, 0.5, 0.5], 4, { rot: [0, -20, 0] });
    };
    D.chipsy = b => {
        b.kis('g', 0xd8382a, [-3, 0, 0], [16, 24, 4]);
        b.kis('x', 0xe8c040, [-3, 24, 0], [16.6, 2.2, 3.4]);
        b.kis('x', 0xc89a28, [-3, 0, 0], [16.6, 2, 3.4]);
        b.etikett('chipsy', [-3, 10, 2.08], [13, 6.5]);
        b.kug('g', 0xffe680, [-3, 17, 2.1], [3.6, 3.6, 0.3], 8);
        for (let i = 0; i < 5; i++) b.zyl('g', 0xf0c040, [10 + (i % 3) * 3, 0.3 + (i > 2) * 0.5, 4 + (i % 2) * 3 - (i > 2) * 2], 3, 0.3, { seg: 8, rot: [8 * i, i * 50, 12 - 7 * i] });
    };
    D.limonad = b => {
        b.dreh('g', 0xcfeaa0, [[0, 0], [3.2, 0], [3.9, 0.8], [3.9, 17], [3.2, 20], [2, 22], [1.9, 23.6], [0, 23.6]], [0, 0, 0], { seg: 12 });
        b.dreh('g', 0xe8f27a, [[3.85, 14], [3.85, 1], [0, 1]], [0, 0, 0], { seg: 12 });
        b.zyl('g', 0x2f8f3a, [0, 23.4, 0], 2.2, 1.8, { seg: 10 });
        b.band('limonad', [0, 5, 0], 3.98, 8, { seg: 14 });
        b.kug('g', 0xf6d322, [-9, 1.2, 4], [4, 1.2, 4], 8, { p: [-9, 0, 4] });
        b.kug('g', 0xfff3a0, [-9, 1.3, 4], [3.2, 1.05, 3.2], 8);
        for (let i = 0; i < 4; i++) b.kis('m', 0xf6e870, [-9, 2.4, 4], [0.1, 0.1, 3.4], { rot: [0, i * 45, 0] });
    };
    D.yogurt = b => {
        b.zyl('m', 0xffd0d8, [0, 0, 0], 3.4, 8.4, { seg: 14, oben: 3.9 });
        b.band('yogurt', [0, 0.8, 0], 3.5, 6.2, { oben: 3.84, seg: 14 });
        b.zyl('x', 0xe8e8ee, [0, 8.4, 0], 4.2, 0.4, { seg: 14 });
        b.kug('x', 0xd8d8e0, [0.5, 8.9, 0.6], [3.4, 0.2, 3.4], 6, { rot: [10, 0, 14] });
        b.kug('g', 0xf8f0f2, [8, 1.2, 3], [3.4, 1.2, 3.4], 8);
        b.kug('g', 0xe04a6a, [8, 2.4, 3], [1.1, 0.7, 1.1], 5);
        loeffel(b, [12, 1.6, 4], [80, 25, 0], C.stahl, 11);
    };
    D.fasol = b => {
        b.dreh('m', C.holzH, [[0, 0], [5, 0], [6.4, 1.4], [9.6, 4.2], [9.2, 4.6], [6, 2], [0, 1.6]], [0, 0, 0], { seg: 10 });
        const e = zufall(41);
        for (let i = 0; i < 11; i++) { const a = e() * 6.28, r = e() * 5.2; b.kug('g', i % 4 ? 0xa8283a : 0xe8d0c8, [Math.cos(a) * r, 2.6 + e() * 1.2, Math.sin(a) * r], [1.5, 1.05, 0.95], 5, { rot: [e() * 60, e() * 360, e() * 40] }); }
        for (let i = 0; i < 3; i++) b.kug('g', 0xf0e4d0, [11 + i * 2.4, 0.7, 1 + (i % 2) * 2.2 - 3], [1.4, 1, 0.9], 5, { rot: [0, i * 80, 0] });
        b.kug('g', 0xa8283a, [11, 0.6, 5], [1.5, 1, 0.95], 5, { rot: [0, 40, 0] });
    };
    D.testo = b => {
        b.kis('m', C.holzH, [0, 0, 0], [34, 2, 26]);
        b.kug('m', 0xf3e6c4, [-2, 6.2, 0], [9.6, 5.4, 8.8], 10);
        b.kug('m', 0xf7ecd0, [3, 7.6, 2], [6, 3.6, 5.6], 8);
        b.kug('m', 0xfaf7ee, [11, 2.1, 6], [4.6, 0.5, 3.6], 7);
        const e = zufall(5);
        for (let i = 0; i < 9; i++) b.kug('m', 0xfcfaf2, [-14 + e() * 28, 2.2, -10 + e() * 20], [0.9, 0.2, 0.9], 3);
        b.zyl('m', C.holzH, [-12, 2.2, 10], 1.6, 15, { seg: 8, rot: [0, 0, 90], p: [-6, 3.8, 9] });
    };

    // ================================================================ GESCHNITTEN
    const Gs = {};
    Gs.svyokla = b => {
        b.dreh('g', 0x6e1a3c, [[0, 0], [2.6, 0.2], [4.2, 1.8], [4.5, 3.4], [0, 3.4]], [-5, 0, 0], { seg: 10 });   // halbe Rote Bete: Schnittfläche oben
        b.dreh('g', 0x9c2c5c, [[4.5, 3.45], [0, 3.45]], [-5, 0, 0], { seg: 10 });
        [3.6, 2.4, 1.2].forEach((r, i) => b.dreh('g', i % 2 ? 0xb8467a : 0xe0a0c0, [[r, 3.5], [r - 0.45, 3.5]], [-5, 0, 0], { seg: 10 }));
        for (let i = 0; i < 6; i++) b.kis('g', i % 2 ? 0xa02a62 : 0x8a1f4a, [4 + (i % 3) * 2.8, 0, -3 + Math.floor(i / 3) * 3], [2.2, 2.2, 2.2], { rot: [0, i * 21, 0] });
        for (let i = 0; i < 2; i++) { b.zyl('g', 0x8a1f4a, [-3 + i * 3.4, 0, 8], 3.5, 0.7, { seg: 10 }); b.dreh('g', 0xb8467a, [[3.1, 0.75], [0, 0.75]], [-3 + i * 3.4, 0, 8], { seg: 10 }); }
    };
    Gs.kartofel = b => {
        for (let i = 0; i < 9; i++) b.kis('g', i % 2 ? 0xf4e4a0 : 0xf0d98a, [-6 + (i % 3) * 3.4, (i > 5 ? 2.5 : 0), -3 + Math.floor(i / 3) * 3.2 - (i > 5 ? 3.2 : 0)], [2.8, 2.5, 2.8], { rot: [0, i * 17, 0] });
        b.kug('m', 0xc79a5e, [8, 0.4, 2], [3.4, 0.5, 2.6], 6, { rot: [0, 30, 0] });
    };
    Gs.morkov = b => {
        for (let i = 0; i < 12; i++) b.zyl('g', i % 3 ? 0xf08a1c : 0xe87a10, [-9 + (i % 6) * 3.4 + (i > 5 ? 1.6 : 0), 0, (i > 5 ? 3.4 : -3.4)], 1.9, 0.7, { seg: 8, rot: [(i % 4) * 6, 0, 0] });
        b.zyl('g', 0xf08a1c, [0, 0, 10], 2, 0.8, { seg: 8, rot: [90, 0, 0], p: [0, 2, 10] });
    };
    Gs.luk = b => {
        b.dreh('m', 0xd29a3e, [[0, 0], [2.6, 0.2], [4.6, 1.8], [4.8, 3.2], [0, 3.2]], [-4.5, 0, 0], { seg: 10 });
        b.dreh('g', 0xfaf2d8, [[4.8, 3.25], [0, 3.25]], [-4.5, 0, 0], { seg: 10 });
        [3.8, 2.6, 1.4].forEach(r => b.dreh('g', 0xe0d0a0, [[r, 3.3], [r - 0.35, 3.3]], [-4.5, 0, 0], { seg: 10 }));
        for (let i = 0; i < 3; i++) b.dreh('g', 0xf4ecd0, [[3.4 - i * 0.6, 0.2], [3.0 - i * 0.6, 0.2]], [6, 0, 5 + i * 0.4], { seg: 10 });
        for (let i = 0; i < 6; i++) b.kis('g', i % 2 ? 0xf8f0d8 : 0xf0e6c4, [3 + (i % 3) * 2.2, 0, -5 + Math.floor(i / 3) * 2.4], [1.6, 1.4, 1.6], { rot: [0, i * 30, 0] });
    };
    Gs.ogurets = b => {
        for (let i = 0; i < 6; i++) { const x = -8 + (i % 3) * 5.6, z = -2 + Math.floor(i / 3) * 5.6; b.zyl('g', 0x3f7a2e, [x, 0, z], 2.6, 0.6, { seg: 9 }); b.dreh('g', 0xcce4a0, [[2.3, 0.65], [0, 0.65]], [x, 0, z], { seg: 9 }); b.dreh('g', 0xeef8d0, [[1.0, 0.68], [0, 0.68]], [x, 0, z], { seg: 6 }); }
        b.zyl('g', 0xd8eaa8, [9, 0.5, 4], 2.4, 0.4, { seg: 9, rot: [20, 0, 10] });
    };
    Gs.pomidor = b => {
        b.kug('g', 0xd8281c, [-5, 4.4, 0], [4.4, 3.6, 4.4], 10, { rot: [0, 0, 0] });
        b.zyl('g', 0xf09a6a, [-5, 1.5, 0], 3.6, 0.2, { seg: 10, rot: [90, 0, 0], p: [-5, 3.5, 4.1] });
        for (let i = 0; i < 6; i++) b.kug('g', 0xfff0a8, [-5 + Math.cos(i) * 1.5, 3.7 + Math.sin(i) * 1.4, 4.4], [0.45, 0.8, 0.2], 4, { rot: [0, 0, i * 40] });
        for (let i = 0; i < 4; i++) b.prisma('g', 0xe03a22, [[0, 0], [3.4, 0], [1.7, 3.8]], 1.6, [3 + i * 3, 0, -4 + (i % 2) * 6], { rot: [0, 12 * i, 0] });
        b.kug('g', 0xf09a6a, [6, 1, 6], [2.3, 0.5, 2.3], 7);
    };
    Gs.yabloko = b => {
        b.dreh('g', 0xc8302a, [[0, 0], [2.8, 0.2], [4.6, 1.8], [5, 3.4], [0, 3.4]], [-5, 0, 0], { seg: 10 });
        b.dreh('g', 0xf8f0d0, [[4.7, 3.45], [0, 3.45]], [-5, 0, 0], { seg: 10 });
        b.kug('g', 0xd8c890, [-5, 3.5, 0], [1.5, 0.3, 2.6], 6);
        for (let i = 0; i < 2; i++) b.kug('g', 0x5a3414, [-5 + (i ? 0.8 : -0.8), 3.7, 0], [0.4, 0.2, 0.6], 4);
        for (let i = 0; i < 3; i++) {
            const x = 3 + i * 3.2, z = -3 + (i % 2) * 2;
            b.prisma('g', 0xf8f0d0, [[0, 0], [1.6, 0], [2.4, 3], [2, 6], [0, 7.4]], 1.6, [x, 0, z + 7.4], { rot: [-90, 0, 0] });
            b.kis('g', 0xc8302a, [x - 0.15, 0, z + 3.7], [0.3, 1.6, 7.4]);
        }
    };
    Gs.limon = b => {
        b.zyl('g', 0xf6d322, [-4, 0, 0], 4.4, 0.9, { seg: 14, oben: 4.4 });
        b.zyl('g', 0xfff3a8, [-4, 0.9, 0], 3.9, 0.1, { seg: 14 });
        for (let i = 0; i < 8; i++) b.kis('m', 0xf8e888, [-4, 1.0, 0], [0.1, 0.1, 3.8], { rot: [0, i * 22.5, 0] });
        b.zyl('g', 0xf6d322, [5, 0, -2], 4, 0.9, { seg: 14 });
        b.zyl('g', 0xfff3a8, [5, 0.9, -2], 3.5, 0.1, { seg: 14 });
        b.prisma('g', 0xfff0a0, [[0, 0], [4, 0], [2, 5.2]], 1.4, [2, 0, 6], { rot: [0, 20, 0] });
        b.kis('m', 0xf8e888, [2, 0.8, 6], [0.1, 0.1, 1], {});
    };
    Gs.kapusta = b => {
        const e = zufall(61);
        for (let i = 0; i < 14; i++) { const a = e() * 6.28, r = e() * 8; b.kis('m', i % 3 ? 0xe2f0b2 : 0xc8e290, [Math.cos(a) * r - 2, i * 0.15, Math.sin(a) * r * 0.9], [7 + e() * 4, 0.35, 0.8], { rot: [0, e() * 180, e() * 10] }); }
    };
    Gs.chesnok = b => {
        for (let i = 0; i < 5; i++) b.dreh('m', 0xf8efd6, [[0, 0], [1.3, 0.3], [1.6, 2], [1.2, 3.8], [0, 5]], [-6 + i * 2.8, 0, (i % 2) * 3.4 - 1], { seg: 6, rot: [0, i * 40, 82] });
        for (let i = 0; i < 3; i++) b.kug('m', 0xe8d8b8, [4 + i * 2.6, 0.2, -5 + (i % 2) * 3], [1.8, 0.2, 1.1], 4, { rot: [0, i * 50, 0] });
        for (let i = 0; i < 4; i++) b.kis('g', 0xfaf2de, [7 + (i % 2) * 1.6, 0, 3 + Math.floor(i / 2) * 1.6], [1, 0.8, 1]);
    };
    Gs.ukrop = b => {
        const e = zufall(71);
        for (let i = 0; i < 18; i++) b.kug('m', i % 2 ? 0x5aa23c : 0x86c04a, [-5 + e() * 10, 0.4 + (i % 4) * 0.5, -3 + e() * 6], [1.1 + e(), 0.4, 0.4], 4, { rot: [0, e() * 180, e() * 30] });
    };
    Gs.griby = b => {
        const pilz = [[-3, 0], [-3.5, 1.2], [-2.6, 3], [0, 4], [2.6, 3], [3.5, 1.2], [3, 0], [1.1, 0], [1.3, -4], [-1.3, -4], [-1.1, 0]];
        for (let i = 0; i < 4; i++) {
            const x = -7 + (i % 2) * 6, z = -4 + Math.floor(i / 2) * 9;
            b.prisma('g', 0x8a5a2c, pilz, 0.6, [x, 0.7, z], { rot: [-90, i * 22, 0] });
            b.prisma('g', 0xf3e6c8, pilz.map(([px, py]) => [px * 0.86, py * 0.86 - (py < 0 ? 0 : 0)]), 0.6, [x, 0.74, z], { rot: [-90, i * 22, 0] });
        }
        b.dreh('g', 0xf0e2c0, [[0, 0], [1.6, 0], [2.2, 3], [0, 3.6]], [8, 0, 4], { seg: 6 });
        b.dreh('g', 0x8a5a2c, [[0, 3], [3.4, 3.6], [3.6, 5.2], [2, 6.4], [0, 6.6]], [8, 0, 4], { seg: 7 });
    };
    Gs.myaso = b => {
        for (let i = 0; i < 7; i++) b.kis('g', i % 3 ? 0xb8283a : 0xa8222f, [-7 + (i % 4) * 4.2, (i > 3) * 2.2, -3 + (i > 3) * 5], [3.4, 2.2, 3.4], { rot: [0, i * 25, 0] });
        b.kis('g', 0xf3e6dc, [-6, 0, 8], [3, 1.6, 2.6], { rot: [0, 10, 0] });
        b.kis('g', 0xf3e6dc, [-2, 0, 8.4], [3, 1.6, 2.6], { rot: [0, -10, 0] });
    };
    Gs.kolbasa = b => {
        for (let i = 0; i < 7; i++) {
            const x = -8 + (i % 4) * 4.8, z = (i < 4 ? -3 : 3);
            b.zyl('g', 0xd97a7a, [x, (i % 3 ? 0 : 0.7), z], 3.1, 0.7, { seg: 9 });
            b.kug('m', 0xf3e0d0, [x + Math.cos(i) * 1.2, 0.75 + (i % 3 ? 0 : 0.7), z + Math.sin(i) * 1.1], [0.5, 0.1, 0.5], 3);
        }
    };
    Gs.khleb = b => {
        for (let i = 0; i < 4; i++) {
            b.kis('m', 0x5a3416, [-6 + i * 4, 0, i * 0.4], [1.4, 9, 9.4], { rot: [0, 0, -(3 + i)] });
            b.kis('m', 0xb08050, [-5.3 + i * 4, 0.3, 0.4 + i * 0.4], [0.2, 8.2, 8.4], { rot: [0, 0, -(3 + i)] });
        }
        b.kis('m', 0x5a3416, [8, 0, 6], [9, 1.4, 9.4], { rot: [0, 30, 0] });
        b.kis('m', 0xb08050, [8, 1.4, 6], [8.2, 0.15, 8.6], { rot: [0, 30, 0] });
    };
    Gs.yaytso = b => {
        [[-5, 0, 10], [5, 1, -14]].forEach(([x, z, ry]) => {
            b.dreh('g', 0xf6efe0, [[0, 0], [1.2, 0.3], [2.3, 1.3], [2.6, 2.7], [0, 2.7]], [x, 0, z], { seg: 8, rot: [0, ry, 0], s: [1, 1, 1.4] });
            b.dreh('g', 0xfdfaf0, [[2.6, 2.75], [0, 2.75]], [x, 0, z], { seg: 8, rot: [0, ry, 0], s: [1, 1, 1.4] });
            b.kug('g', 0xfaaa00, [x, 2.9, z], [1.4, 0.9, 1.5], 6, { rot: [0, ry, 0] });
        });
        for (let i = 0; i < 3; i++) { b.zyl('g', 0xfdfaf0, [-4 + i * 4, 0, 9], 2.3, 0.7, { seg: 8 }); b.dreh('g', 0xfaaa00, [[1.2, 0.75], [0, 0.75]], [-4 + i * 4, 0, 9], { seg: 6 }); }
    };
    Gs.syr = b => {
        for (let i = 0; i < 4; i++) {
            b.kis('g', i % 2 ? 0xf6c848 : 0xf3c038, [-6 + i * 1.5, 0 + i * 0.6, 0], [9, 0.55, 9], { rot: [0, i * 8 - 12, 0] });
            b.zyl('m', 0xd8a828, [-3 + i * 1.5, 0.6 + i * 0.6, 1], 0.7, 0.1, { seg: 6 });
        }
        b.kis('g', 0xf8d058, [-8, 0, 10], [8, 0.5, 5], { rot: [0, 4, 0] });
    };
    Gs.kuritsa = b => {
        b.kug('g', 0xe8b060, [-4, 3, 0], [9, 3, 5], 8, { rot: [0, 10, 0] });
        b.kug('g', 0xd89040, [8, 2.4, 3], [4, 2, 3], 7, { rot: [0, 40, 0] });
        b.zyl('g', 0xc47a30, [-4, 1.5, 9], 1.6, 8, { seg: 6, rot: [0, 0, 80], p: [-8, 1.8, 9] });
        b.kug('g', 0xf0e0c8, [-8.6, 1.8, 9], [1.3, 1.2, 1.2], 5);
        b.kug('g', 0xc47a30, [0, 1.6, 9], [3.3, 1.9, 2.8], 7, { rot: [0, 10, 0] });
        b.kug('g', 0xe8b060, [4, 1, -8], [5, 1, 3], 6, { rot: [0, -20, 0] });
    };
    Gs.ryba = b => {
        b.kug('g', 0xf6b8a0, [0, 1.2, 0], [14, 1.3, 4.2], 9);
        b.kug('g', 0xf09a82, [0, 2.2, 0], [12, 0.6, 2.6], 8);
        for (let i = 0; i < 4; i++) b.kis('m', 0xfad0bc, [-8 + i * 4.8, 2.3, 0], [0.25, 0.1, 4], { rot: [0, 0, 0] });
        b.kug('g', 0xf6b8a0, [2, 1.4, 8], [6, 1, 2.4], 7, { rot: [0, 15, 0] });
        b.kug('g', 0xe8e4c0, [-6, 0.8, 8], [1.6, 0.7, 1.6], 5);
    };
    Gs.testo = D.testo;
    Gs.banan = b => {
        for (let i = 0; i < 6; i++) b.zyl('g', 0xf8e47a, [-8 + i * 3.4, 0, (i % 2) * 2], 2, 0.9, { seg: 10 });
        b.ring('g', 0xf5d63a, 8, 1.5, [0, 1.5, 8], { arc: Math.PI * 0.5, rad: 4, seg: 8, rot: [0, 150, 0] });
    };
    Gs.apelsin = b => {
        b.kug('g', 0xf59a22, [-5, 2.6, 0], [4.8, 2.6, 4.8], 10, { p: undefined });
        b.dreh('g', 0xffc65a, [[4.7, 2.7], [0, 3]], [-5, 0, 0], { seg: 10 });
        for (let i = 0; i < 8; i++) b.kis('m', 0xf5e2b0, [-5, 3.0, 0], [0.1, 0.12, 4.6], { rot: [0, i * 22.5, 0], p: [-5, 3.02, 0] });
        for (let i = 0; i < 3; i++) b.prisma('g', 0xffa52a, [[0, 0], [3.6, 0], [1.8, 5.6]], 1.8, [5 + i * 2.2, 0, -4 + i * 3], { rot: [0, i * 20, 0] });
    };
    Gs.goroshek = D.goroshek;

    // ================================================================ GERICHTE
    const R = {};
    R.borshch = b => {
        schuessel(b, 11, 7.4, C.weiss, C.kobalt);
        flaeche(b, 0x9a1a34, 9.9, 5.8, [0, 0, 0], 0.2);
        [[5.4, 0.5, 0x6e1a3c], [-3, -5, 0xb8283a], [-4.6, 3.4, 0x6e1a3c]].forEach(([x, z, f]) => b.kug('g', f, [x, 6.1, z], [1.3, 0.5, 1.1], 4));
        [[4, 3.8], [-1.5, 6], [1.5, -6]].forEach(([x, z]) => b.kug('g', 0xf0b25a, [x, 6.1, z], [0.8, 0.4, 0.8], 4));
        b.kug('g', C.schmand, [0, 6.6, 0], [3.4, 1.4, 3.4], 7);
        b.kug('g', C.schmand, [0, 7.8, 0], [2, 1.1, 2], 6);
        b.kegel('g', C.schmand, [0, 8.5, 0], 0.8, 1.3, { seg: 5 });
        dillzweig(b, [3.4, 6.3, 2.6], [75, 30, 0], 4, 4); dillzweig(b, [-2.6, 6.3, 3.4], [75, -40, 0], 4, 4);
    };
    R.shchi = b => {
        schuessel(b, 11, 7.4, C.weiss, C.kobalt);
        flaeche(b, 0xd8d070, 9.9, 5.8, [0, 0, 0], 0.15);
        for (let i = 0; i < 5; i++) { const a = i * 2.4, r = 2.6 + (i % 3) * 2.2; b.kug('g', i % 2 ? 0xb8d86a : 0x8fc050, [Math.cos(a) * r, 6.1, Math.sin(a) * r], [2.3, 0.4, 0.9], 4, { rot: [0, i * 50, 0] }); }
        for (let i = 0; i < 2; i++) b.zyl('g', 0xf08a1c, [Math.cos(i * 3 + 1) * 5, 6, Math.sin(i * 3 + 1) * 5], 1, 0.4, { seg: 6 });
        b.kug('g', 0xf0d890, [-3.4, 6.3, -3], [1.4, 0.9, 1.4], 4);
        b.kug('g', C.schmand, [1, 6.5, 0], [2.8, 1.1, 2.8], 7);
        b.kug('g', C.schmand, [1, 7.4, 0], [1.5, 0.8, 1.5], 5);
        dillzweig(b, [-2, 6, 3.5], [78, 10, 0], 4, 4);
    };
    R.okroshka = b => {
        schuessel(b, 11.5, 7.6, C.weiss, C.kobalt);
        flaeche(b, 0xf0eed0, 10.3, 6, [0, 0, 0], 0.1);
        const e = zufall(101), w = [0x8ab74a, 0xe8283a, 0xf0a0a0, 0xa8d27a, 0xf8f4d8, 0x3f8f2a];
        for (let i = 0; i < 12; i++) { const a = e() * 6.28, r = e() * 8.4; b.kis('g', w[i % 6], [Math.cos(a) * r, 5.9, Math.sin(a) * r], [1.2, 1, 1.2], { rot: [0, e() * 90, 0] }); }
        b.kug('g', 0xfaf2da, [3.5, 6.3, 2], [2.4, 1.1, 1.9], 6, { rot: [0, 20, 0] });
        b.kug('g', 0xfaa010, [3.5, 6.9, 2], [1.1, 0.5, 1], 5);
        b.kug('g', C.schmand, [-3, 6.5, -1], [2.8, 1.1, 2.8], 6);
        dillzweig(b, [-1, 6, 5], [78, 10, 0], 4, 3.6);
    };
    function pelmen(b, x, z, ry, y = 1.5) {
        b.kug('g', 0xf6e4b0, [x, y + 0.1, z], [3, 1.25, 2.2], 7, { rot: [0, ry, 0] });
        b.ring('g', 0xf0d890, 2.7, 0.55, [x, y - 0.3, z], { arc: Math.PI, rot: [0, ry + 90, 0], rad: 4, seg: 7 });
    }
    R.pelmeni = b => {
        teller(b, 14.5, C.weiss, C.kobalt);
        for (let i = 0; i < 5; i++) {
            const a = i * 1.26, x = Math.cos(a) * 5.6, z = Math.sin(a) * 5.4, ry = -a / DEG + 90;
            b.kug('g', 0xf3dfa8, [x, 2.1, z], [3.5, 1.6, 2.5], 6, { rot: [0, ry, 0] });
            b.kis('g', 0xe8cf90, [x, 3.3, z], [5.2, 0.5, 0.6], { rot: [0, ry + 90, 0] });
        }
        b.kug('g', C.schmand, [0, 2.6, 0], [3.8, 1.5, 3.8], 7);
        b.kug('g', C.schmand, [0, 4, 0], [2, 1, 2], 5);
        dillzweig(b, [0.4, 4.4, 0.4], [20, 30, 0], 4, 4.4);
        for (let i = 0; i < 4; i++) b.kug('m', 0x2a2a2e, [Math.cos(i * 2 + 1) * 2.4, 5.1, Math.sin(i * 2 + 1) * 2.4], [0.25, 0.2, 0.25], 3);
    };
    R.bliny = b => {
        teller(b, 15, C.weiss, C.kobalt);
        for (let i = 0; i < 5; i++) b.zyl('g', i % 2 ? 0xe8b058 : 0xdca246, [Math.sin(i * 2) * 0.7, 1.1 + i * 0.55, Math.cos(i * 2) * 0.7], 10.4 - i * 0.1, 0.6, { seg: 14 });
        b.kug('m', 0xb8782a, [-3, 4.1, 2], [1.8, 0.1, 1.2], 4);
        b.kis('g', 0xf6d658, [-0.6, 3.9, -0.4], [4.2, 1.4, 3.2], { rot: [0, 18, 0] });
        b.kis('g', 0xfae88a, [-0.6, 5.3, -0.4], [3.6, 0.12, 2.7], { rot: [0, 18, 0] });
        b.kug('g', 0xf6d658, [1.4, 4, 1.9], [3.2, 0.2, 2.4], 6);
        b.kug('g', 0xc8182c, [12, 1.6, 5], [2.8, 1.7, 2.8], 7);
        b.kug('g', 0xb41c30, [12, 2.8, 5], [1.6, 0.7, 1.6], 5);
    };
    R.syrniki = b => {
        teller(b, 14.5, C.weiss, C.kobalt);
        const sy = (x, y, z, ry) => {
            b.zyl('g', 0xe0a548, [x, y, z], 4.2, 1.8, { seg: 10, oben: 3.8, rot: [0, ry, 0] });
            b.kug('g', 0xecb860, [x, y + 1.8, z], [3.8, 0.35, 3.8], 6);
        };
        sy(-4.6, 0.9, 0, 0); sy(4.2, 0.9, 1.4, 20); sy(-0.4, 0.9, 6.2, 40); sy(-1, 3.1, 1.2, 10);
        b.kug('g', 0xfffaf0, [-1, 5.7, 1.2], [2.2, 1, 2.2], 7);
        b.kug('g', 0xc8182c, [2.4, 5.2, 0.4], [1.9, 0.8, 1.9], 6);
        b.kug('g', 0xc8182c, [10.5, 1.4, -1], [2.8, 1.4, 2.8], 6);
        b.kug('g', 0x3f8f2a, [-3, 5.2, -2], [1.6, 0.15, 0.8], 4, { rot: [0, 30, 0] });
    };
    R.olivye = b => {
        schuessel(b, 11, 6.4, C.weiss, C.kobalt);
        b.kug('g', 0xf4ecd0, [0, 6.6, 0], [9.6, 3.2, 9.6], 8);
        const e = zufall(111), w = [0xf08a1c, 0xe89aa0, 0x8fcf5a, 0xf3e8a8, 0x6f9a2c, 0xfaf6e8];
        for (let i = 0; i < 18; i++) {
            const a = e() * 6.28, r = Math.sqrt(e()) * 8.4, y = 6.6 + Math.sqrt(Math.max(0, 1 - (r / 9.6) * (r / 9.6))) * 3.1;
            if (i % 5 === 4) b.kug('g', 0x8fcf5a, [Math.cos(a) * r, y, Math.sin(a) * r], [0.9, 0.9, 0.9], 4);
            else b.kis('g', w[i % 6], [Math.cos(a) * r, y - 0.5, Math.sin(a) * r], [1.5, 1.4, 1.5], { rot: [e() * 40, e() * 90, e() * 40] });
        }
        dillzweig(b, [0, 9.4, 0], [10, 20, 0], 4, 4.5);
    };
    R.vinegret = b => {
        schuessel(b, 11, 6.4, C.weiss, C.kobalt);
        b.kug('g', 0x8a1f4a, [0, 6.6, 0], [9.6, 3, 9.6], 8);
        const e = zufall(121), w = [0x7e1a45, 0x9c2c5c, 0x6a1438, 0xf08a1c, 0xf3e8a8, 0xe3d89a];
        for (let i = 0; i < 18; i++) {
            const a = e() * 6.28, r = Math.sqrt(e()) * 8.6, y = 6.6 + Math.sqrt(Math.max(0, 1 - (r / 9.6) * (r / 9.6))) * 3;
            if (i % 7 === 6) b.kug('g', 0x8fcf5a, [Math.cos(a) * r, y, Math.sin(a) * r], [0.85, 0.85, 0.85], 4);
            else b.kis('g', w[i % 6], [Math.cos(a) * r, y - 0.5, Math.sin(a) * r], [1.5, 1.4, 1.5], { rot: [e() * 40, e() * 90, e() * 40] });
        }
        dillzweig(b, [3, 9.2, 2], [14, 40, 0], 4, 4);
    };
    R.kotlety = b => {
        teller(b, 15, C.weiss, C.kobalt);
        [[-6, -3.4, 12], [1.8, -5.4, -8], [5, 2.2, 22]].forEach(([x, z, ry], i) => {
            b.kug('g', i % 2 ? 0xc88a3a : 0xb8702c, [x, 2.6, z], [5.6, 1.9, 3.8], 8, { rot: [0, ry, 0] });
        });
        b.kug('g', 0xf8efd0, [-6, 2.6, 6], [5, 2.8, 4.2], 7);
        b.kug('g', 0xf6d658, [-6, 5.1, 6], [1.6, 0.7, 1.4], 4);
        dillzweig(b, [-6, 4.9, 6], [20, 30, 0], 4, 4);
        for (let i = 0; i < 3; i++) { b.zyl('g', 0x3f7a2e, [8 + i * 1.5, 0.9 + i * 0.5, 6 - i * 0.8], 2.5, 0.35, { seg: 8, rot: [16, 0, 4] }); }
    };
    R.kasha = b => {
        schuessel(b, 10.5, 7, C.weiss, C.kobalt);
        b.kug('g', 0x7a4a22, [0, 6, 0], [9.2, 4.2, 9.2], 8);
        const e = zufall(131);
        for (let i = 0; i < 12; i++) { const a = e() * 6.28, r = Math.sqrt(e()) * 8.6, y = 6 + Math.sqrt(Math.max(0, 1 - (r / 9.2) * (r / 9.2))) * 4.2; b.kegel('m', i % 3 ? 0x8a5a2a : 0x5e3a16, [Math.cos(a) * r, y - 0.2, Math.sin(a) * r], 0.55, 0.9, { seg: 3, rot: [e() * 360, e() * 360, 0] }); }
        b.kug('g', 0xf6d658, [0, 10.2, 0], [2.8, 1, 2.8], 6);
        b.kug('g', 0xf0c840, [0.6, 10.1, 0.6], [3.6, 0.2, 3.6], 6);
        dillzweig(b, [3, 9, 3], [70, 20, 0], 4, 3.4);
    };
    R.pirozhki = b => {
        teller(b, 16, C.weiss, C.kobalt);
        const p = (x, z, ry) => {
            b.kug('g', 0xc8802c, [x, 2.8, z], [6.4, 2.8, 3.6], 8, { rot: [0, ry, 0] });
            b.kis('m', 0xb8702c, [x, 4.9, z], [8, 0.3, 0.8], { rot: [0, ry, 0] });
        };
        p(-5.8, -3.8, 10); p(5, -4.4, -12); p(-4, 4.4, 160);
        b.kug('g', 0xd89a3c, [6.4, 1.6, 3.6], [5.2, 2.4, 3.2], 7, { rot: [0, 30, 0] });
        b.kug('g', 0xf0dcb0, [6.4, 3.2, 3.6], [3.8, 0.6, 2.2], 6, { rot: [0, 30, 0] });
        b.kug('g', 0x8fb850, [6.2, 3.7, 3.8], [2.4, 0.7, 1.4], 6, { rot: [0, 30, 0] });
    };
    R.kompot = b => {                 // Kompott im Glas: rote Flüssigkeit, Früchte drücken sich an die Wand
        b.dreh('g', 0x9a1c34, [[0, 0], [4.4, 0], [5.2, 13.2]], [0, 0, 0], { seg: 12 });
        b.dreh('g', 0xe4eef2, [[5.2, 13.2], [5.55, 16.6], [5.1, 16.6], [4.9, 13.4]], [0, 0, 0], { seg: 12 });
        b.dreh('g', 0xb42a44, [[4.9, 13.4], [0, 13.4]], [0, 0, 0], { seg: 12 });
        [[0, 3.8, 0xc8182c], [2.1, 7.8, 0xe8a43a], [4.2, 11, 0xc8182c], [1, 5.8, 0xf2d36a], [3.1, 9.4, 0xa81428]].forEach(([a, y, f]) => b.kug('g', f, [Math.cos(a * 1.6) * (4.45 + y * 0.055), y, Math.sin(a * 1.6) * (4.45 + y * 0.055)], [1.9, 1.5, 1.9], 5));
        b.kug('g', 0xf2d36a, [4.6, 14.6, 1], [2.4, 2.4, 0.5], 7, { rot: [0, 0, 30] });
        b.kug('g', 0xc8182c, [-1.8, 13.8, 1], [1.2, 1.2, 1.2], 4);
        b.zyl('m', 0xe83a60, [1, 8, 1], 0.3, 9, { seg: 4, rot: [0, 0, -10] });
        teller(b, 9, C.weiss, C.kobalt, [0, -1.2, 0], { seg: 12 });
    };

    // ================================================================ Zugriff
    const FARBE = {
        borshch: 0x9a1a34, shchi: 0xd8d070, okroshka: 0xf0eed0, pelmeni: 0xe9dcae, bliny: 0xf5e2a8, syrniki: 0xf0dcb0, olivye: 0xf4ecd0, vinegret: 0x8a1f4a,
        kotlety: 0xc08850, kasha: 0x7a4a22, pirozhki: 0xe8c48a, kompot: 0x9a1c34,
        svyokla: 0x6e1a3c, kapusta: 0xd8eaa8, kartofel: 0xf0e0a0, morkov: 0xf08a1c, luk: 0xf0e8c0, chesnok: 0xf5eddc, pomidor: 0xd8281c, ogurets: 0x77b04a, goroshek: 0x8fcf5a,
        ukrop: 0x6aa83c, griby: 0xc8a064, moloko: 0xfffaf0, smetana: 0xfdfbf4, tvorog: 0xf6f4ea, kvas: 0xb86a1c, maslo: 0xf3d870, rast_maslo: 0xf0b820, mayonez: 0xfff3c0,
        muka: 0xfaf7ee, sakhar: 0xffffff, sol: 0xffffff, myaso: 0xb8283a, farsh: 0xe28090, kolbasa: 0xd97a7a, voda: 0xbfe2f2, chay: 0xd89a40, kofe: 0x2a1408, sok: 0xff9a1c,
        yaytso: 0xf6efe0, grechka: 0x7a4a22, ris: 0xfdfcf4, yabloko: 0xf8f0d0, limon: 0xf6d322, sup: 0xe8b838, testo: 0xf3e6c4,
    };
    const ids = (T) => Object.keys(T);
    function bauen(T, id, fallback) {
        const b = neuerBau();
        (T[id] || fallback || ((bb) => teller(bb, 12.5)))(b);
        const grp = b.fertig();
        grp.name = id;
        return grp;
    }
    return {
        ding: (id) => bauen(D[id] ? D : (R[id] ? R : D), id),
        geschnitten: (id) => bauen(Gs[id] ? Gs : D, id),
        gericht: (id) => bauen(R[id] ? R : D, id),
        farbe: (id) => (FARBE[id] === undefined ? 0xd9c7a5 : FARBE[id]),
        ids: { ding: ids(D), geschnitten: ids(Gs), gericht: ids(R) },
        material: mat,
    };
}
