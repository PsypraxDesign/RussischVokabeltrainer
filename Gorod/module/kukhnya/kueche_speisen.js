// Küche in 3D – Hülle um module/kukhnya/speisen3d.js (Agent F). Fehlt die Datei oder eine id, springen schlichte
// Ersatzkörper ein, damit nie etwas abstürzt. `top-level await`: der Bauplan lädt dieses Modul asynchron.

let modul = null;
try { modul = await import('./speisen3d.js'); } catch (e) { modul = null; }

// Farbe der Zutaten (auch für Späne, Dampf, Topfinhalt, Ersatzkörper)
export const ZUTAT_FARBE = {
    svyokla: 0x7a1f3d, kapusta: 0xa9c98a, kartofel: 0xd2b078, morkov: 0xe8731c, luk: 0xd4a24a, chesnok: 0xf1ead8, pomidor: 0xd8301f,
    ogurets: 0x4f8a3a, solyony_ogurets: 0x7a9a3a, goroshek: 0x6fae3c, ukrop: 0x4f9a3f, griby: 0xa8805a, yabloko: 0xc43a2a, limon: 0xe8d03a,
    yagody: 0xa51e3a, yaytso: 0xf3ead2, moloko: 0xf6f4ee, smetana: 0xf3efe0, tvorog: 0xf5f0e0, kvas: 0x6a3d1a, maslo: 0xf2da6a,
    rast_maslo: 0xd8b02a, mayonez: 0xf3ecd0, muka: 0xf4efe2, grechka: 0x8a5a2c, sakhar: 0xf8f8f4, sol: 0xf2f2f0, perets: 0x2a2a2a,
    lavr: 0x6a8a3a, tomat_pasta: 0xb02a18, myaso: 0xc0504a, farsh: 0xc86a62, kolbasa: 0xb0453a, khleb: 0xc89050, myod: 0xe0a020,
    varenye: 0x8a1f3a, drozhzhi: 0xd8c9a0, testo: 0xf0e2c0, voda: 0xbfe0f0, ryba: 0xd9a08a, kuritsa: 0xe3b27a, syr: 0xf0c85a,
};
const GERICHT_FARBE = {
    borshch: 0xa3262e, shchi: 0xc8d27a, okroshka: 0xe9e2b8, pelmeni: 0xe8d7b0, bliny: 0xe3a64a, syrniki: 0xe0a960, olivye: 0xeee4c4,
    vinegret: 0xa5264a, kotlety: 0xa8603a, kasha: 0x9a6a3a, pirozhki: 0xd8903c, kompot: 0xb02a3a,
};

export function speisenHuelle(k) {
    const { THREE } = k;
    let echt = null;
    try { echt = modul && modul.speisen ? modul.speisen(k) : null; } catch (e) { console.warn('speisen3d:', e); echt = null; }

    const stoffe = new Map();
    const mat = (f) => { if (!stoffe.has(f)) stoffe.set(f, new THREE.MeshStandardMaterial({ color: f, roughness: 0.7 })); return stoffe.get(f); };
    const farbe = (id) => ZUTAT_FARBE[id] ?? 0xb9a98a;

    function hatNetze(g) { let n = 0; g.traverse(o => { if (o.isMesh) n++; }); return n > 0; }
    function sicher(fn, ersatz) {
        return (id) => {
            if (echt && typeof echt[fn] === 'function') {
                try { const g = echt[fn](id); if (g && hatNetze(g)) return g; } catch (e) { console.warn(`speisen3d.${fn}(${id}):`, e); }
            }
            return ersatz(id);
        };
    }
    const huelle = (f, w, h, d, y = 0) => { const g = new THREE.Group(); const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat(f)); m.position.y = y + h / 2; g.add(m); return g; };
    const ersatzDing = (id) => {
        const g = new THREE.Group(), f = farbe(id);
        const m = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.05, 0.11, 10), mat(f)); m.position.y = 0.055; g.add(m);
        const d = new THREE.Mesh(new THREE.CylinderGeometry(0.046, 0.046, 0.02, 10), mat(0xe9e2d0)); d.position.y = 0.12; g.add(d);
        return g;
    };
    const ersatzGeschnitten = (id) => {
        const g = new THREE.Group(), f = farbe(id), m = mat(f);
        for (let i = 0; i < 10; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.012, 0.03), m); b.position.set(Math.cos(i * 2.4) * 0.05 * (i % 3 + 1) / 2, 0.006 + (i % 3) * 0.01, Math.sin(i * 2.4) * 0.05 * (i % 3 + 1) / 2); b.rotation.y = i; g.add(b); }
        return g;
    };
    const ersatzGericht = (id) => {
        const g = new THREE.Group();
        const t = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.09, 0.025, 16), mat(0xf4f0e6)); t.position.y = 0.0125; g.add(t);
        const h = new THREE.Mesh(new THREE.SphereGeometry(0.095, 12, 6, 0, 7, 0, 1.5), mat(GERICHT_FARBE[id] ?? 0xc89050)); h.position.y = 0.03; h.scale.y = 0.55; g.add(h);
        return g;
    };
    return {
        echt: !!echt,
        ding: sicher('ding', ersatzDing),
        geschnitten: sicher('geschnitten', ersatzGeschnitten),
        gericht: sicher('gericht', ersatzGericht),
        farbe(id) {
            if (echt && typeof echt.farbe === 'function') { try { const f = echt.farbe(id); if (f !== undefined && f !== null) return f; } catch (e) { /* Ersatz */ } }
            return GERICHT_FARBE[id] ?? farbe(id);
        },
        huelle,
    };
}
