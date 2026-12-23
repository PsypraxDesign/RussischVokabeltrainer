// Klassenzimmer – die Wandtafel mit laufendem Unterricht. Rahmen und Kreideleiste kommen aus Blender, die Schreibfläche malt die App.
// Schnittstelle zum Baustein kino.js (art 'urok'): aktion('leinwand' | 'bild' | 'saal' | 'gesehen' | 'platz' | 'spricht').
// Beim Entdecken schreibt die Lehrerin von selbst weiter: Szenen der Stunden (filme/<id>.js), stumm; steht das Tafelbild, wird nicht neu gemalt.
export const TAFEL = { x: 0.25, y: 1.67875, z: -3.735, br: 2.84, ho: 1.5975 };
export const STAND = { x: 0.25, z: -0.85, dreh: 0, neig: -0.17 };

export function wandtafel(k, wechsel) {
    const { THREE } = k, B = 1024, H = 576;
    const filme = (k.inhalt && k.inhalt.kino && k.inhalt.kino.filme) || [];
    const eigen = document.createElement('canvas'); eigen.width = B; eigen.height = H;
    const c = eigen.getContext('2d'); c.fillStyle = '#2f5a48'; c.fillRect(0, 0, B, H);
    const textur = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.minFilter = t.magFilter = THREE.LinearFilter; t.generateMipmaps = false; return t; };
    const eigenTex = textur(eigen), mat = new THREE.MeshBasicMaterial({ map: eigenTex, color: 0xe9e6dc });
    const geo = new THREE.PlaneGeometry(TAFEL.br, TAFEL.ho), netz = new THREE.Mesh(geo, mat);
    netz.position.set(TAFEL.x, TAFEL.y, TAFEL.z); netz.userData.einzeln = true; k.fest.add(netz); k.entsorge(eigenTex, mat, geo);
    let leinwand = null, stufe = '', index = null, folge = [], nr = -1, t = 0, rest = 0, aus = false;
    const zeige = (tex) => { mat.map = tex; mat.needsUpdate = true; k.fordere(2); };

    Promise.all([import('/module/shkola/filme/index.js'), document.fonts ? document.fonts.load('700 40px "PT Serif"', 'Жя') : null]).then(([m]) => {
        if (aus) return;
        index = m;
        filme.forEach(f => {
            const b = m.film(f.id); if (!b) return;
            folge.push({ male: (x, s) => m.titel(x, s, f), dauer: 5 });
            f.szenen.slice(0, 7).forEach(s => { const male = b.szenen[s.bild || s.id]; if (male) folge.push({ male: (x, z) => male(x, z, s), dauer: 6.5, wer: s.wer && s.wer.ru }); });
        });
        malen(); k.fordere(2);
    }).catch(e => console.warn('Tafel: Stunden nicht geladen:', e.message));

    function malen() {
        const s = folge[nr];
        c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.save();
        try { if (s) s.male(c, t); else if (index) index.titel(c, 9, filme[0] || { jahr: '', ru: 'Уро́к', de: 'Unterricht' }); } catch (e) { console.warn('Tafel: Szene nicht gemalt', e.message); if (s) s.dauer = 0; }
        c.restore(); eigenTex.needsUpdate = true;
    }
    const sieht = (s) => { const dx = TAFEL.x - s.x, dz = TAFEL.z - s.z, l = Math.hypot(dx, dz) || 1; return (dx * -Math.sin(s.dreh) + dz * -Math.cos(s.dreh)) / l > 0.4; };
    return {
        jedesBild(dt, s) {
            if (leinwand || !folge.length || !(stufe === '' || stufe === 'entdecken' || stufe === 'urok') || !sieht(s)) return;
            rest += Math.min(dt, 0.25);
            if (rest < 0.09) return;                         // ≈ 11 Bilder/s, solange geschrieben wird
            t += rest; rest = 0;
            if (nr < 0 || t > folge[nr].dauer) { nr = (nr + 1) % folge.length; t = 0; wechsel(folge[nr].wer || null); }
            else if (t > 4.2) return;                        // fertig geschrieben: Tafelbild steht
            malen(); k.fordere(1);
        },
        stufe(n) { stufe = n; if (!leinwand && !(n === '' || n === 'entdecken' || n === 'urok')) wechsel(null); },
        leinwand(cv) {
            if (leinwand) { leinwand.dispose(); leinwand = null; }
            if (cv) leinwand = textur(cv);
            zeige(leinwand || eigenTex);
        },
        bild() { if (leinwand) leinwand.needsUpdate = true; k.fordere(1); },
        ende() { aus = true; if (leinwand) leinwand.dispose(); },
    };
}
