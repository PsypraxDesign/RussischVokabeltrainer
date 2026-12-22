// Wohnzimmer – der Fernseher: laufendes Bild, Sendungs-Hüllen auf dem Lowboard. Gehäuse und Möbel kommen aus Blender (t_fernsehwand.py).
// Schnittstelle zum Baustein kino.js (art 'tv'): aktion('leinwand' | 'bild' | 'saal' | 'gesehen' | 'platz'); die Hüllen melden sich als Ziele „ziel-film-<id>“.
// Beim Entdecken läuft das Programm von selbst: Szenen der Sendungen (filme/<id>.js), stumm, klein gemalt (512 × 288, ≈ 12 Bilder/s),
// nur solange man zum Bildschirm schaut. Fehlende Sendungen werden übersprungen.
const TV = { x: 3.2, y: 1.5, z: -5.6, br: 2.2, ho: 1.24 };          // Mitte der Bildfläche an der Nordwand
export const STAND = { x: 3.2, z: -3.45, dreh: 0, neig: -0.13 };     // Blick leicht nach unten: Bildschirm und Hüllen im Bild, auch über der Knopfleiste

export function fernseher(k) {
    const { THREE, quader } = k;
    const filme = ((k.inhalt && k.inhalt.kino && k.inhalt.kino.filme) || []).slice(0, 8);
    const geladen = [];                                              // { film (inhalt), mal (Maler) }
    let pinselLeeren = null, stufeName = '', leinwandTex = null, aus = false;
    const gesehen = new Set(), daumen = {};                          // daumen: id → Standbild (Canvas 148 × 83)

    // ---------------- Bildschirm: Standby-Leinwand, dunkler Schirm
    const sb = document.createElement('canvas'); sb.width = 512; sb.height = 288;
    const sc = sb.getContext('2d'); sc.fillStyle = '#0a0b0d'; sc.fillRect(0, 0, 512, 288);
    const sbTex = new THREE.CanvasTexture(sb); sbTex.colorSpace = THREE.SRGBColorSpace; sbTex.minFilter = THREE.LinearFilter; sbTex.generateMipmaps = false;
    const dunkel = document.createElement('canvas'); dunkel.width = 64; dunkel.height = 36;
    { const c = dunkel.getContext('2d'), g = c.createLinearGradient(0, 0, 64, 36); g.addColorStop(0, '#16181c'); g.addColorStop(0.5, '#0b0c0f'); g.addColorStop(1, '#14161a'); c.fillStyle = g; c.fillRect(0, 0, 64, 36); }
    const dunkelTex = new THREE.CanvasTexture(dunkel); dunkelTex.colorSpace = THREE.SRGBColorSpace;
    const schirm = new THREE.MeshBasicMaterial({ map: sbTex });
    const setzeSchirm = (tex) => { if (schirm.map !== tex) { schirm.map = tex; schirm.needsUpdate = true; } k.fordere(1); };

    // ---------------- Hüllen (Sendungen) als gemalte Fläche
    const atlas = document.createElement('canvas'); atlas.width = 1280; atlas.height = 224;
    const ac = atlas.getContext('2d'), atlasTex = new THREE.CanvasTexture(atlas);
    atlasTex.colorSpace = THREE.SRGBColorSpace; atlasTex.anisotropy = 4;
    const hueller = {
        neu(id) { const i = filme.findIndex(f => f.id === id); if (i < 0) return; ac.save(); ac.translate(i * 160, 0); ac.beginPath(); ac.rect(0, 0, 160, 224); ac.clip(); hulle(ac, 160, 224, filme[i]); ac.restore(); atlasTex.needsUpdate = true; k.fordere(1); },
    };
    function hulle(c, w, h, f) {
        c.fillStyle = f.farbe || '#2b5fa8'; c.fillRect(0, 0, w, h);
        const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, 'rgba(255,255,255,.18)'); g.addColorStop(1, 'rgba(0,0,0,.4)'); c.fillStyle = g; c.fillRect(0, 0, w, h);
        c.fillStyle = '#10151d'; c.fillRect(6, 6, 148, 83);
        if (daumen[f.id]) c.drawImage(daumen[f.id], 6, 6, 148, 83); else { c.fillStyle = 'rgba(255,255,255,.25)'; c.font = '700 44px Manrope, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('▶', 80, 48); }
        c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 2; c.strokeRect(6, 6, 148, 83); c.strokeRect(2, 2, w - 4, h - 4);
        const titel = String(f.ru).replace(/\u0301/g, ''), worte = titel.split(' '), zeilen = [];
        c.font = '800 20px Manrope, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; let z = '';
        worte.forEach(wo => { if (!z || c.measureText(z + ' ' + wo).width < 140) z = z ? z + ' ' + wo : wo; else { zeilen.push(z); z = wo; } }); zeilen.push(z);
        c.fillStyle = '#fff'; zeilen.slice(0, 3).forEach((t, i) => c.fillText(t, 80, 118 + i * 23));
        c.font = '700 15px Manrope, sans-serif'; c.fillStyle = 'rgba(255,255,255,.8)'; c.fillText(String(f.jahr), 80, 206);
        if (gesehen.has(f.id)) { c.fillStyle = '#e9c06a'; c.beginPath(); c.arc(138, 106, 13, 0, 7); c.fill(); c.fillStyle = '#10151d'; c.font = '800 17px Manrope, sans-serif'; c.fillText('✓', 138, 107); }
    }

    {
        const n = filme.length, abst = 0.19, top = 0.551, z = -5.3, pos = [], uv = [], idx = [];
        const huellen = new THREE.MeshBasicMaterial({ map: atlasTex, color: 0xd8d2c8 }), kante = new THREE.MeshBasicMaterial({ color: 0x1b1c20 });
        filme.forEach((f, i) => {
            const x = TV.x + (i - (n - 1) / 2) * abst, u = i / 8, e = pos.length / 3;
            pos.push(x - 0.076, top + 0.003, z + 0.0095, x + 0.076, top + 0.003, z + 0.0095, x + 0.076, top + 0.215, z + 0.0095, x - 0.076, top + 0.215, z + 0.0095);
            uv.push(u, 0, u + 0.125, 0, u + 0.125, 1, u, 1); idx.push(e, e + 1, e + 2, e, e + 2, e + 3);
            const kasten = new THREE.Mesh(new THREE.BoxGeometry(0.158, 0.218, 0.018), kante); kasten.position.set(x, top + 0.109, z); k.fest.add(kasten);
            const box = quader(x - 0.095, top - 0.01, z - 0.06, x + 0.095, top + 0.26, z + 0.06);
            k.ziel('ziel-film-' + f.id, box, [TV.x, STAND.z]);
            hueller.neu(f.id);
        });
        k.zone('disk', quader(TV.x - n * abst / 2, top, z - 0.03, TV.x + n * abst / 2, top + 0.23, z + 0.03));
        const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
        const m = new THREE.Mesh(g, huellen); m.userData.einzeln = true; k.fest.add(m);
        const bs = new THREE.Mesh(new THREE.PlaneGeometry(TV.br, TV.ho), schirm); bs.position.set(TV.x, TV.y, TV.z + 0.0655); bs.userData.einzeln = true; k.fest.add(bs);
        k.entsorge(huellen, kante, g, bs.geometry, schirm, atlasTex);
    }

    // ---------------- Programm von selbst
    let wechsel = 0, szenenNr = 0, szenenT = 0, filmNr = 0, rest = 0;
    function naechsteSzene() {
        const ok = geladen.filter(g => !g.kaputt);
        if (!ok.length) return null;
        szenenNr++; szenenT = 0;
        if (szenenNr >= 3 || !ok[filmNr % ok.length]) { szenenNr = 0; filmNr = (filmNr + 1) % ok.length; wechsel = 0.3; if (pinselLeeren) try { pinselLeeren(); } catch (e) { /* egal */ } }
        const g = ok[filmNr % ok.length];
        const list = g.film.szenen || [];
        g.nr = ((g.nr ?? -1) + 1) % Math.max(1, list.length);
        g.szene = list[g.nr];
        return g;
    }
    let aktuell = null;
    function malStandby(dt) {
        if (wechsel > 0) {                                           // Sendungswechsel: kurzes Rauschen
            wechsel -= dt;
            sc.setTransform(1, 0, 0, 1, 0, 0); sc.fillStyle = '#1a1c20'; sc.fillRect(0, 0, 512, 288);
            for (let i = 0; i < 260; i++) { sc.fillStyle = Math.random() < 0.5 ? '#8d949b' : '#e6e9ec'; sc.fillRect(Math.random() * 512, Math.random() * 288, 8, 2); }
            sbTex.needsUpdate = true; return;
        }
        szenenT += dt;
        if (!aktuell || szenenT > 4.2) { aktuell = naechsteSzene(); if (wechsel > 0) return; }
        if (!aktuell) return;
        const g = aktuell, s = g.szene;
        try {
            sc.setTransform(0.5, 0, 0, 0.5, 0, 0); sc.globalAlpha = 1; sc.fillStyle = '#000'; sc.fillRect(0, 0, 1024, 576);
            g.mal.szenen[s.bild || s.id](sc, szenenT, s);
        } catch (e) { console.warn('Fernseher: Szene nicht gemalt', g.film.id, e.message); g.kaputt = true; aktuell = null; }
        sc.setTransform(1, 0, 0, 1, 0, 0);
        sbTex.needsUpdate = true;
    }

    // Sendungen nachladen (fehlende Dateien einfach auslassen), danach die Hüllen mit Standbild versehen
    (async () => {
        try { const P = await import('/module/gostinaya/filme/pinsel.js'); pinselLeeren = P.leeren || null; } catch (e) { /* noch nicht da */ }
        const t = document.createElement('canvas'); t.width = 512; t.height = 288; const tc = t.getContext('2d');
        for (const f of filme) {
            try {
                const m = await import(`/module/gostinaya/filme/${f.id}.js`); const mal = m.default;
                if (!mal || !mal.szenen) continue;
                geladen.push({ film: f, mal });
                if (mal.plakat && !aus) {
                    try {
                        tc.setTransform(0.5, 0, 0, 0.5, 0, 0); tc.fillStyle = '#10151d'; tc.fillRect(0, 0, 1024, 576); mal.szenen[mal.plakat.szene](tc, mal.plakat.t); tc.setTransform(1, 0, 0, 1, 0, 0);
                        const d = document.createElement('canvas'); d.width = 148; d.height = 83; d.getContext('2d').drawImage(t, 0, 0, 148, 83); daumen[f.id] = d;
                    } catch (e) { /* ohne Standbild */ }
                    hueller.neu(f.id);
                }
            } catch (e) { console.warn('Fernseher: Sendung noch nicht da:', f.id, e.message); }
        }
        if (pinselLeeren) try { pinselLeeren(); } catch (e) { /* egal */ }
        k.fordere(2);
    })();

    // ---------------- Saal-Stimmung: Ränder des Raums dunkler, solange eine Sendung läuft
    const schatten = document.createElement('div');
    schatten.style.cssText = 'position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity .9s;background:radial-gradient(ellipse 70% 62% at 50% 44%,rgba(0,0,0,0) 38%,rgba(4,6,18,.74) 100%)';
    k.huelle.appendChild(schatten);

    const sieht = (s) => { const dx = TV.x - s.x, dz = TV.z - s.z, l = Math.hypot(dx, dz) || 1; return (dx * -Math.sin(s.dreh) + dz * -Math.cos(s.dreh)) / l > 0.45; };
    return {
        jedesBild(dt, zeit, s) {
            if (leinwandTex || !(stufeName === '' || stufeName === 'entdecken' || stufeName === 'televizor')) return;
            if (!sieht(s)) return;
            rest += Math.min(dt, 0.25);
            if (rest > 0.083) { malStandby(rest); rest = 0; }
            k.fordere(1);
        },
        stufe(name) {
            stufeName = name;
            if (!leinwandTex) setzeSchirm(name === '' || name === 'entdecken' || name === 'televizor' ? sbTex : dunkelTex);
        },
        aktion(name, daten) {
            if (name === 'platz') return { ...STAND };
            if (name === 'leinwand') {
                if (leinwandTex) { leinwandTex.dispose(); leinwandTex = null; }
                if (daten) {
                    leinwandTex = new THREE.CanvasTexture(daten); leinwandTex.colorSpace = THREE.SRGBColorSpace; leinwandTex.minFilter = leinwandTex.magFilter = THREE.LinearFilter; leinwandTex.generateMipmaps = false;
                    setzeSchirm(leinwandTex);
                } else setzeSchirm(stufeName === 'televizor' || stufeName === 'entdecken' ? sbTex : dunkelTex);
                return true;
            }
            if (name === 'bild') { if (leinwandTex) leinwandTex.needsUpdate = true; k.fordere(1); return true; }
            if (name === 'saal') { schatten.style.opacity = daten && daten.dunkel ? '1' : '0'; return true; }
            if (name === 'gesehen') { (daten || []).forEach(id => { if (!gesehen.has(id)) { gesehen.add(id); try { hueller.neu(id); } catch (e) { /* egal */ } } }); k.fordere(1); return true; }
        },
        ende() { aus = true; schatten.remove(); sbTex.dispose(); dunkelTex.dispose(); if (leinwandTex) leinwandTex.dispose(); },
    };
}
