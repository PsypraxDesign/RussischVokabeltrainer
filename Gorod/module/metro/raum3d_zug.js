// Der Metrozug: drei Wagen aus je vier gebackenen Abschnitten (4,8 m), zwei Köpfe, dazu alles Bewegliche – Türblätter, Scheiben, Bildschirme.
// Eigene Koordinaten des Zuges: Gleismitte z = 0, Bahnsteigseite z = −1,35, Fahrtrichtung +x, Mitte des mittleren Wagens x = 0.
import { reihe } from '/static/raum3d_modell.js';

export const ABSCHNITT = 4.8, WAGEN = 19.2;
export const TUEREN = [-7.2, -2.4, 2.4, 7.2];                    // Türmitten des mittleren Wagens
const ALLE = Array.from({ length: 12 }, (_, i) => (i - 5.5) * ABSCHNITT);
export const ENDE = 6 * ABSCHNITT;                               // Zugende (Ansatz des Kopfes)

export function zugbau(k, vorlagen) {
    const { THREE } = k;
    const M = (x, y, z, ry = 0) => new THREE.Matrix4().makeRotationY(ry).setPosition(x, y, z);

    // ---- Türblatt: Bild mit ausgesparter Scheibe
    const blattBild = k.bild('metro-blatt', 256, 640, (c, w, h) => {
        c.clearRect(0, 0, w, h);
        const v = c.createLinearGradient(0, 0, w, 0); v.addColorStop(0, '#cfd6dc'); v.addColorStop(0.5, '#eef2f5'); v.addColorStop(1, '#d3dae0');
        c.fillStyle = v; c.fillRect(0, 0, w, h);
        c.fillStyle = '#1f4f9c'; c.fillRect(0, h - 66, w, 58);
        c.fillStyle = '#14171c'; c.beginPath(); c.roundRect(20, 34, w - 40, 372, 22); c.fill();
        c.globalCompositeOperation = 'destination-out'; c.beginPath(); c.roundRect(32, 46, w - 64, 348, 14); c.fill();
        c.globalCompositeOperation = 'source-over';
        c.fillStyle = '#f0b41e'; c.fillRect(0, 0, 7, h); c.fillRect(w - 7, 0, 7, h);
    });
    const blattMat = new THREE.MeshBasicMaterial({ map: blattBild, alphaTest: 0.5, color: 0xd9d9d9 });
    const kante = new THREE.MeshBasicMaterial({ color: 0x9aa3aa });
    const blattGeo = new THREE.BoxGeometry(0.745, 1.97, 0.035);
    const glas = new THREE.MeshBasicMaterial({ color: 0x9fc0cf, transparent: true, opacity: 0.13, side: THREE.DoubleSide, depthWrite: false });
    const glasTuer = new THREE.PlaneGeometry(0.6, 1.1), glasFenster = new THREE.PlaneGeometry(1.32, 1.03);

    return function zug(id, farbe) {
        const g = new THREE.Group(); g.userData.einzeln = true; g.name = id; k.szene.add(g);
        g.add(reihe(k, vorlagen.wagen, ALLE.map(x => M(x, 0, 0))));
        g.add(reihe(k, vorlagen.kopf, [M(ENDE, 0, 0), M(-ENDE, 0, 0, Math.PI)]));

        // Türen: 12 Abschnitte × 2 Seiten × 2 Blätter; nur die Bahnsteigseite geht auf
        const n = ALLE.length * 4;
        const blaetter = new THREE.InstancedMesh(blattGeo, [kante, kante, kante, kante, blattMat, blattMat], n);
        const scheiben = new THREE.InstancedMesh(glasTuer, glas, n);
        const fenster = new THREE.InstancedMesh(glasFenster, glas, ALLE.length * 4);
        [blaetter, scheiben, fenster].forEach(m => { m.frustumCulled = false; g.add(m); });
        scheiben.renderOrder = fenster.renderOrder = 2;
        let offen = -1;
        function tuer(p) {                                       // 0 zu … 1 offen: erst nach außen, dann zur Seite
            if (p === offen) return;
            offen = p;
            const raus = Math.min(1, p * 5) * 0.075, seite = Math.max(0, (p - 0.12) / 0.88) * 0.735;
            let i = 0;
            ALLE.forEach(x => [-1, 1].forEach(s => [-1, 1].forEach(v => {
                const auf = s < 0, xx = x + v * (0.374 + (auf ? seite : 0)), z = s * (1.305 + (auf ? raus : 0));
                blaetter.setMatrixAt(i, M(xx, 0.99, z)); scheiben.setMatrixAt(i, M(xx, 1.29, z)); i++;
            })));
            blaetter.instanceMatrix.needsUpdate = scheiben.instanceMatrix.needsUpdate = true;
        }
        tuer(0);
        { let i = 0; ALLE.forEach(x => [-1, 1].forEach(s => [-1, 1].forEach(v => fenster.setMatrixAt(i++, M(x + v * 1.655, 1.445, s * 1.31))))); }

        // Bildschirme über den Türen: Linienplan, wird neu gemalt (schirm.male)
        const c = document.createElement('canvas'); c.width = 1280; c.height = 176;
        const bild = new THREE.CanvasTexture(c); bild.colorSpace = THREE.SRGBColorSpace; bild.anisotropy = 8;
        const schirme = new THREE.InstancedMesh(new THREE.PlaneGeometry(1.2, 0.165), new THREE.MeshBasicMaterial({ map: bild, toneMapped: false }), ALLE.length * 2);
        schirme.frustumCulled = false; g.add(schirme);
        { let i = 0; const r = 14 * Math.PI / 180;
          ALLE.forEach(x => [-1, 1].forEach(s => schirme.setMatrixAt(i++, new THREE.Matrix4().makeTranslation(x, 2.0, s * 1.09)
              .multiply(new THREE.Matrix4().makeRotationX(-s * r)).multiply(new THREE.Matrix4().makeTranslation(0, 0.075, -s * 0.024)).multiply(new THREE.Matrix4().makeRotationY(s > 0 ? Math.PI : 0))))); }
        // Linienpläne an der Wand neben den Türen (über den Sitzen, zwischen Tür und Fenster ist kein Platz: an der Stirnwand)
        return {
            g, tuer, id, farbe,
            get auf() { return offen; },
            male(fn) { fn(c.getContext('2d'), c.width, c.height); bild.needsUpdate = true; k.fordere(2); },
            entsorge() { bild.dispose(); },
        };
    };
}

// Linienplan auf dem Bildschirm: Halte mit Namen, der nächste blinkt nicht, sondern ist groß; daneben der Text
export function maleLinie(c, w, h, { halte, hier, naechste, zeile }) {
    const ohne = (t) => t.replace(/́/g, '');
    c.fillStyle = '#0d1420'; c.fillRect(0, 0, w, h);
    c.textBaseline = 'middle';
    if (!halte) { c.fillStyle = '#fff'; c.font = '800 70px Manrope, sans-serif'; c.textAlign = 'center'; c.fillText('Московское метро', w / 2, h / 2); return; }
    c.textAlign = 'left'; c.fillStyle = '#ffd34d'; c.font = '700 42px "PT Serif", serif';
    c.fillText(ohne(zeile || ''), 40, 36);
    const x = (i) => 90 + (w - 180) * i / Math.max(1, halte.length - 1), y = 96;
    halte.forEach((hl, i) => {
        if (i) { c.strokeStyle = hl.farbe; c.lineWidth = 12; c.beginPath(); c.moveTo(x(i - 1), y); c.lineTo(x(i), y); c.stroke(); }
    });
    halte.forEach((hl, i) => {
        if (hl.ru === '…') { c.fillStyle = '#cfd6df'; [-14, 0, 14].forEach(d => { c.beginPath(); c.arc(x(i) + d, y, 3.5, 0, 7); c.fill(); }); return; }
        c.beginPath(); c.arc(x(i), y, i === naechste ? 17 : 12, 0, 7); c.fillStyle = i <= hier ? hl.farbe : '#ffffff'; c.fill();
        c.lineWidth = 5; c.strokeStyle = i === naechste ? '#ffd34d' : '#ffffff'; c.stroke();
        c.fillStyle = i === naechste ? '#ffd34d' : i <= hier ? '#8e9aab' : '#ffffff';
        let gr = i === naechste ? 28 : 23; const platz = (w - 180) / Math.max(1, halte.length - 1) - 10, t = ohne(hl.ru);
        c.textAlign = 'center';
        do { c.font = `700 ${gr}px Manrope, sans-serif`; gr--; } while (gr > 13 && c.measureText(t).width > platz);
        c.fillText(t, Math.max(c.measureText(t).width / 2 + 8, Math.min(w - c.measureText(t).width / 2 - 8, x(i))), 146);
    });
}
