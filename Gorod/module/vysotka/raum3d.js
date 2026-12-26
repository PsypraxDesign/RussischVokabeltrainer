// Universität: Foyer, Hörsaal und Aufzug. Alles Feste samt Licht kommt aus Blender (werkzeuge/uni_blender/LIESMICH.md: verbindliche Lagen),
// Klickflächen, Wege und Menschen aus flaechen.json (Quelle: werkzeuge/universitet/flaechen.py).
//
// Stufe „Aufzug“ (static/bausteine/aufzug.js) steuert die Kabine hinter der linken Aufzugtür über raum3d.aktion(name, daten):
//   aufzug {cfg} → true (der Raum kann es) · etage n (was hinter der Tür liegt) · anzeige {n, pfeil} · tuer auf? → Promise
// Etage 1 ist das Foyer selbst; für alle anderen steht an derselben Stelle der Flur „etage“, sein Schild malt schildMalen().
import { ladeModelle, stelleAuf } from '/static/raum3d_modell.js';
import { leute } from '/static/raum3d_leute.js';

const PI = Math.PI, M = -5.7, TUER = 0.45;                         // Mitte der linken Aufzugtür, Weg eines Türblatts
let daten = null, plan = null;
export async function vorab() {
    const [d, p] = await Promise.all([daten || ladeModelle('/module/vysotka/modell/', ['foyer', 'hoersaal', 'kabine', 'tueren', 'etage']), fetch('/module/vysotka/flaechen.json', { cache: 'no-cache' }).then(r => r.json())]);
    daten = d; plan = p;
}

export default function (k) {
    const { THREE, szene } = k;
    const modelle = stelleAuf(k, daten), { mensch, schaut } = leute(k);
    const g = Object.fromEntries(['foyer', 'hoersaal', 'kabine', 'tueren', 'etage'].map(n => [n, modelle.gruppe(n)]));
    const unten = [], saal = [];
    plan.figuren.forEach(o => (o.saal ? saal : unten).push(mensch(o)));
    plan.flaechen.forEach(f => (f.wort.startsWith('hs-') ? k.hotspot(f.wort, k.quader(...f.box), f.von || undefined) : k.zone(f.wort, k.quader(...f.box))));
    k.grenzen(...plan.grenzen);
    plan.hindernisse.forEach(h => k.hindernis(...h));
    k.hindernis(...plan.aufzugtuer);
    [[0, 4.2], [-0.1, 3.9], [0, 2.1], [0, -2.6], [-1.9, -1.9], [1.9, -1.9], [-1.9, 1.3], [1.9, 1.3], [-4.6, -1.9], [4.6, -1.9], [-4.6, 1.5], [4.6, 1.5], [-4.4, 4.2], [2.2, 4.2], [5.8, 4.2], [3.4, 4.2],
        [4.9, -4.3], [4.9, -5.2], [4.9, -6.8], [6.6, -7.0], [6.6, -9.1], [6.6, -11.8], [5.2, -9.1], [5.2, -12.1], [3.7, -12.0], [3.5, -9.3], [3.05, -7.6], [3.4, -6.4],
        [M, -6.35], [M, -5.8]].forEach(w => k.wegpunkt(...w));

    // ================================================================== Aufzug
    const blaetter = [];
    g.tueren.children.forEach(n => { const s = /_l$/.test(n.name) ? -1 : 1; blaetter.push([n, s]); });
    let offen = 0, lauf = 0, etage = 1, imLift = false, cfg = {};
    const stelleTuer = (w) => {
        offen = w;
        blaetter.forEach(([n, s]) => { n.matrix.makeTranslation(s * w * TUER / g.tueren.scale.x, 0, 0); n.matrixWorldNeedsUpdate = true; });
        k.fordere(2);
    };
    function tuer(auf) {
        const nr = ++lauf, von = offen, zu = auf ? 1 : 0;
        if (imLift) k.geheZu({ ...plan.kabine, z: auf ? -5.8 : plan.kabine.z });            // geht die Tür auf, tritt man einen Schritt vor
        if (von === zu) return Promise.resolve();
        return new Promise(fertig => {
            const t0 = performance.now(), schritt = () => {
                if (nr !== lauf) return fertig();
                const t = Math.min(1, (performance.now() - t0) / 650), e = t * t * (3 - 2 * t);
                stelleTuer(von + (zu - von) * e);
                if (t < 1) requestAnimationFrame(schritt); else fertig();
            };
            schritt();
        });
    }
    const leinwand = (b, h) => { const c = document.createElement('canvas'); c.width = b; c.height = h; return c; };
    const tafel = (c, breit, hoch, x, y, z) => {
        const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
        const n = new THREE.Mesh(new THREE.PlaneGeometry(breit, hoch), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false }));
        n.position.set(x, y, z); n.rotation.y = PI; n.userData.einzeln = true; szene.add(n);
        k.entsorge(tex);
        return { n, tex, c: c.getContext('2d') };
    };
    const schild = tafel(leinwand(1200, 560), 2.4, 1.12, M, 2.05, -2.036), anzeige = tafel(leinwand(256, 176), 0.21, 0.145, -5.1, 1.89, -5.4165);
    function schrift(c, t, x, y, px, max, farbe) {
        do { c.font = `700 ${px}px Georgia, "Times New Roman", serif`; px -= 2; } while (c.measureText(t).width > max && px > 12);
        c.fillStyle = farbe; c.textAlign = 'center'; c.fillText(t, x, y);
    }
    function schildMalen(n) {
        const c = schild.c, z = (cfg.ziele || []).find(q => q.n === n) || { schild: '', zeichen: '', farbe: '#5b3f8c' };
        c.fillStyle = '#fdf9ec'; c.fillRect(0, 0, 1200, 560);
        c.fillStyle = z.farbe; c.fillRect(0, 0, 380, 560);
        schrift(c, String(n), 190, 330, 300, 340, '#fff'); schrift(c, 'этаж', 190, 460, 92, 320, '#fff');
        c.font = '150px "Segoe UI Emoji"'; c.textAlign = 'center'; c.fillText(z.zeichen, 790, 200);
        const w = z.schild.split(' ');
        w.forEach((t, i) => schrift(c, t, 790, (w.length > 1 ? 340 : 400) + i * 130, 116, 760, '#2a2118'));
        schild.tex.needsUpdate = true;
    }
    function anzeigeMalen(n, pfeil) {
        const c = anzeige.c;
        c.fillStyle = '#120d08'; c.fillRect(0, 0, 256, 176);
        c.fillStyle = '#ffb43a'; c.textAlign = 'center'; c.font = '800 130px "Segoe UI", Arial'; c.fillText(String(n), pfeil ? 158 : 128, 134);
        if (pfeil) { c.font = '700 64px "Segoe UI", Arial'; c.fillText(pfeil, 42, 112); }
        anzeige.tex.needsUpdate = true; k.fordere(1);
    }
    anzeigeMalen(1, '');

    // ================================================================== Was ist zu sehen? (Foyer oder Etage; der Hörsaal nur, wenn die Tür im Blick liegt)
    const zeige = (l, an) => l.forEach(m => { m.g.visible = an; });
    function sicht(foyer, hoersaal, kabine, flur) {
        g.foyer.visible = foyer; zeige(unten, foyer);
        g.hoersaal.visible = hoersaal; zeige(saal, hoersaal);
        g.kabine.visible = anzeige.n.visible = kabine; g.etage.visible = schild.n.visible = flur;
    }
    const tuerImBlick = (s) => [4.0, 4.9, 5.8].some(x => {
        const dx = x - s.x, dz = -5.2 - s.z;
        if (Math.hypot(dx, dz) < 1.8) return true;
        let w = Math.atan2(-dx, -dz) - s.dreh; w = Math.atan2(Math.sin(w), Math.cos(w));
        return Math.abs(w) < 1.0;
    });
    function sichtFuer(s) {
        if (imLift) return sicht(etage === 1, false, true, etage !== 1);
        const drin = s.z < -5.2, tuerDa = tuerImBlick(s);
        sicht(!drin || tuerDa, drin || tuerDa, false, false);
    }

    return {
        start: plan.start, boden: plan.boden, orte: plan.orte, orteHilfe: 'oben den <strong>Platz</strong> wählen',
        stufen: { entdecken: plan.start, hoeren: plan.start }, figuren: {},
        umgebungVon: [0, 1.9, 0], umgebungStaerke: 0.9,
        stufe(name) {
            const vorher = imLift;
            imLift = name === 'aufzug'; lauf++; etage = 1; stelleTuer(0); anzeigeMalen(1, '');
            k.huelle.closest('.r3').classList.toggle('im-lift', imLift);                   // Platz-Knöpfe weg: aus der Kabine führt kein Weg
            if (imLift) k.geheZu(plan.kabine, true); else if (vorher) k.geheZu(plan.start, true);
        },
        aktion(name, d) {
            if (name === 'aufzug') { cfg = d || {}; return true; }
            if (name === 'etage') { etage = d; if (d !== 1) schildMalen(d); k.fordere(2); }
            if (name === 'anzeige') anzeigeMalen(d.n, d.pfeil);
            if (name === 'tuer') return tuer(d);
            return undefined;
        },
        jedesBild(dt, zeit, s) { sichtFuer(s); schaut(menschen(), dt, s); },
        fertig() {
            stelleTuer(0);
            modelle.spiegelungen({ foyer: plan.spiegel.auge, hoersaal: [6.2, 2.0, -9.1], kabine: [M, 1.6, -6.2], tueren: [M, 1.6, -3.6], etage: [M, 1.6, -3.5] }, {
                kasten: { foyer: [plan.spiegel.von, plan.spiegel.bis], hoersaal: [[2.7, 0, -12.8], [15, 5.2, -5.5]] },
                vor: (n) => (n === 'etage' ? sicht(false, false, true, true) : n === 'kabine' ? sicht(true, false, true, false) : sicht(true, true, false, false)),
            });
        },
    };
    function menschen() { return g.hoersaal.visible ? (g.foyer.visible ? unten.concat(saal) : saal) : (g.foyer.visible ? unten : []); }
}
