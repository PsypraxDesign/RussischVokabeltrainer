// Zuschauerraum des Bolschoi: Raum aus Blender (werkzeuge/haus_blender/bolshoi_zal.py); die Bühne zeigt in der Stufe
// „Aufführung“ das gemalte Stück als Fläche hinter dem Vorhang (Texte: inhalt.json → kino).
import { zimmer } from '/static/raum3d_zimmer.js';

const BUEHNE = { x: 7.5, y: 3.55, z: -12.93, b: 8.0, h: 4.5 };       // Bühnenöffnung aus dem Raumbauplan
const PLATZ = { x: 7.5, z: -7.7, dreh: 0, neig: 0.27 };              // von hier sieht man die ganze Bühne

const z = zimmer('bolshoi_zal', (k, { THREE }) => {
    let flaeche = null, textur = null, dunkel = null, voll = false;
    function zeige(leinwand) {
        if (textur) { textur.dispose(); textur = null; }
        if (flaeche) flaeche.visible = !!leinwand;
        if (!leinwand) return;
        textur = new THREE.CanvasTexture(leinwand);
        textur.colorSpace = THREE.SRGBColorSpace; textur.generateMipmaps = false; textur.minFilter = textur.magFilter = THREE.LinearFilter;
        if (!flaeche) {
            flaeche = new THREE.Mesh(new THREE.PlaneGeometry(BUEHNE.b, BUEHNE.h), new THREE.MeshBasicMaterial({ toneMapped: false }));
            flaeche.position.set(BUEHNE.x, BUEHNE.y, BUEHNE.z); flaeche.userData.einzeln = true;
            k.szene.add(flaeche);
        }
        flaeche.material.map = textur; flaeche.material.needsUpdate = true;
    }
    function licht(an) {                                   // Saal abdunkeln: ein weicher Schleier, die Bühne bleibt hell
        if (!dunkel) {
            dunkel = document.createElement('div');
            dunkel.style.cssText = 'position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity 1.2s;background:radial-gradient(ellipse 52% 46% at 50% 44%,rgba(4,1,4,0) 62%,rgba(4,1,4,.72) 100%)';
            k.huelle.appendChild(dunkel);
        }
        dunkel.style.opacity = an ? '1' : '0';
    }
    // Probe auf der Bühne (Geschichten): Steht Lena oben, hängt hinter ihr ein Prospekt statt des dunklen Samts.
    let prospekt = null, offen = false;
    function buehneOffen(an) {
        if (an === offen) return;
        offen = an;
        if (an && !prospekt) prospekt = maleProspekt();
        zeige(an ? prospekt : null); k.fordere(2);
    }
    function maleProspekt() {                              // Waldsee im Mondlicht, gemalt für die Probe zu „Schwanensee“
        const l = document.createElement('canvas'); l.width = 1024; l.height = 576;
        const c = l.getContext('2d'), verlauf = (y1, y2, a, b) => { const g = c.createLinearGradient(0, y1, 0, y2); g.addColorStop(0, a); g.addColorStop(1, b); return g; };
        c.fillStyle = verlauf(0, 430, '#16244e', '#5b7fb4'); c.fillRect(0, 0, 1024, 576);
        c.fillStyle = '#f2eed8'; c.beginPath(); c.arc(780, 130, 48, 0, 7); c.fill();
        for (let i = 0; i < 46; i++) { const x = i * 23 - 10, h = 70 + (i * 37) % 80; c.fillStyle = i % 2 ? '#14303a' : '#1b3d44'; c.beginPath(); c.moveTo(x - 30, 380); c.lineTo(x, 380 - h); c.lineTo(x + 30, 380); c.fill(); }
        c.fillStyle = verlauf(380, 480, '#2c4d7c', '#16284a'); c.fillRect(0, 378, 1024, 100);
        c.strokeStyle = 'rgba(230,236,250,.35)'; c.lineWidth = 3;
        for (let i = 0; i < 26; i++) { const x = (i * 173) % 1000, y = 392 + (i * 29) % 70; c.beginPath(); c.moveTo(x, y); c.lineTo(x + 30 + (i % 4) * 10, y); c.stroke(); }
        c.fillStyle = verlauf(470, 576, '#24303c', '#10141c'); c.fillRect(0, 470, 1024, 106);
        return l;
    }
    return {
        figuren(d) { buehneOffen(!!(d && d.lena && d.lena.podest && !d.lena.weg)); },
        stufe() { buehneOffen(false); },
        stufen: { spektakl: { ...PLATZ } },
        aktion(name, d) {
            if (name === 'platz') return PLATZ;                 // kino.js führt selbst hin
            if (name === 'leinwand') zeige(d);
            else if (name === 'bild') { if (textur) { textur.needsUpdate = true; k.fordere(); } return true; }
            else if (name === 'saal') licht(d && d.dunkel);
            else if (name !== 'gesehen' && name !== 'spricht') return false;
            k.fordere(); return true;
        },
        ende() { if (textur) textur.dispose(); if (dunkel) dunkel.remove(); },
    };
});
export const vorab = z.vorab;
export default z.baue;
