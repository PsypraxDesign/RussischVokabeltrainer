// Modelle aus Blender für die 3D-Räume (zuerst: Zug). Formen und gebackenes Licht schreibt werkzeuge/zug_blender/backen.py.
//   import { ladeModelle, stelleAuf } from '/static/raum3d_modell.js';
//   const daten = await ladeModelle('/module/poezd/modell/', ['wagen7', …]);     // im Vorlauf des Bauplans (export vorab)
//   const modelle = stelleAuf(k, daten);  … im Rückgabewert: fertig() { modelle.spiegelungen(); }
// Alles Licht steckt schon im Lichtbild: Die Flächen rechnen zur Laufzeit keine Lampen und keine Schatten mehr –
// das sieht besser aus und kostet die schwache Grafikkarte weniger als vorher. Blankes (Chrom, Lack, Glas, Boden)
// spiegelt ein kleines Rundumbild des eigenen Wagens.

const teil = async (antwort, was) => { const a = await antwort; if (!a.ok) throw new Error(`${was} fehlt (${a.status})`); return a; };

async function bildLaden(url) {
    const b = new Image();
    b.decoding = 'async'; b.src = url;
    await b.decode();
    return b;
}

// Holt Formen, Lichtbilder und Oberflächenbilder; nichts davon hängt an einem Raum (bleibt für das nächste Öffnen liegen)
export async function ladeModelle(basis, namen) {
    const bilder = {};
    const modelle = await Promise.all(namen.map(async (name) => {
        const puffer = await (await teil(fetch(basis + name + '.zug', { cache: 'no-cache' }), name)).arrayBuffer();
        const laenge = new DataView(puffer).getUint32(0, true);
        const kopf = JSON.parse(new TextDecoder().decode(new Uint8Array(puffer, 4, laenge)));
        kopf.teile.forEach(t => { if (t.tex) bilder[t.tex] = bilder[t.tex] || bildLaden(`${basis}t_${t.tex}.webp`); });
        return { name, kopf, puffer, ab: 4 + laenge, licht: await bildLaden(basis + kopf.licht) };
    }));
    for (const t of Object.keys(bilder)) bilder[t] = await bilder[t];
    return { modelle, bilder };
}

// geteilt: gemeinsames Fach { } für Oberflächenbilder, wenn mehrere Modelle nacheinander dieselben Bilder brauchen (Metro)
export function stelleAuf(k, daten, geteilt = {}) {
    const { THREE, szene, renderer } = k;
    const oberflaechen = geteilt, wagen = [];
    const aniso = Math.min(8, renderer.capabilities.getMaxAnisotropy());
    const textur = (bild) => { const t = new THREE.Texture(bild); t.colorSpace = THREE.SRGBColorSpace; t.needsUpdate = true; return t; };
    const oberflaeche = (name) => {
        if (!oberflaechen[name]) {
            const t = oberflaechen[name] = textur(daten.bilder[name]);
            t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = aniso;
        }
        return oberflaechen[name];
    };
    const leer = new THREE.CubeTexture();

    // Spiegelung: flach angesehen stark, von vorn schwach (Metall immer); in dunklen Ecken spiegelt nichts
    // Mit Kasten (große Halle) trifft der gespiegelte Strahl die richtige Stelle der Wände, sonst gilt das Bild als unendlich fern
    function spiegelnd(mat, t, rundum, kasten) {
        const u = { tRund: rundum, ...kasten, rArt: { value: new THREE.Vector3(0, t.rau, t.metall ? 1 : 0) } };
        mat.userData.an = () => { u.rArt.value.x = t.glanz; };
        mat.onBeforeCompile = (sh) => {
            Object.assign(sh.uniforms, u);
            sh.vertexShader = sh.vertexShader
                .replace('#include <common>', '#include <common>\nvarying vec3 vOrt;\nvarying vec3 vNorm;')
                .replace('#include <project_vertex>', '#include <project_vertex>\nmat4 zurWelt = modelMatrix;\n#ifdef USE_INSTANCING\nzurWelt = modelMatrix * instanceMatrix;\n#endif\nvOrt = (zurWelt * vec4(transformed, 1.0)).xyz;\nvNorm = mat3(zurWelt) * normal;');
            sh.fragmentShader = sh.fragmentShader
                .replace('#include <common>', '#include <common>\nuniform samplerCube tRund;\nuniform vec3 rArt;\nuniform vec3 rVon;\nuniform vec3 rBis;\nuniform vec3 rAuge;\nvarying vec3 vOrt;\nvarying vec3 vNorm;')
                .replace('#include <opaque_fragment>', `
                    if (rArt.x > 0.0) {
                        vec3 nn = normalize(vNorm), zum = normalize(cameraPosition - vOrt);
                        if (dot(nn, zum) < 0.0) nn = -nn;
                        float schraeg = 1.0 - clamp(dot(nn, zum), 0.0, 1.0);
                        float fr = mix(0.04 + 0.55 * schraeg * schraeg * schraeg * schraeg * schraeg, 1.0, rArt.z) * rArt.x;
                        vec3 strahl = reflect(-zum, nn);
                        if (rBis.y > rVon.y) {
                            vec3 weit = max((rBis - vOrt) / strahl, (rVon - vOrt) / strahl);
                            strahl = vOrt + strahl * max(0.0, min(weit.x, min(weit.y, weit.z))) - rAuge;
                        }
                        vec3 rund = textureCube(tRund, strahl, rArt.y * 6.0).rgb;
                        float hell = clamp(dot(reflectedLight.indirectDiffuse / max(diffuseColor.rgb, vec3(0.02)), vec3(0.45)), 0.0, 1.0);
                        rund *= mix(vec3(1.0), diffuseColor.rgb, rArt.z) * (0.25 + 0.75 * hell);
                        outgoingLight = mix(outgoingLight, rund, fr * mix(1.0, 0.75, rArt.z));
                    }
                    #include <opaque_fragment>`);
        };
        mat.customProgramCacheKey = () => 'zugmodell';
    }

    daten.modelle.forEach(({ name, kopf, puffer, ab, licht }) => {
        const g = new THREE.Group();
        g.name = name; g.userData.einzeln = true;
        g.position.fromArray(kopf.mitte); g.scale.setScalar(kopf.halb);
        const lichtbild = textur(licht);
        lichtbild.channel = 1; lichtbild.generateMipmaps = false; lichtbild.minFilter = THREE.LinearFilter;   // ohne Mipmaps: sonst laufen die Inseln ineinander
        const rundum = { value: leer }, kasten = { rVon: { value: new THREE.Vector3() }, rBis: { value: new THREE.Vector3() }, rAuge: { value: new THREE.Vector3() } };
        const mats = [];
        kopf.teile.forEach(t => {
            const geo = new THREE.BufferGeometry(), feld = (Art, wo, n) => new Art(puffer, ab + wo, n);
            geo.setAttribute('position', new THREE.BufferAttribute(feld(Int16Array, t.pos, t.punkte * 4), 4, true));
            geo.setAttribute('normal', new THREE.BufferAttribute(feld(Int8Array, t.nor, t.punkte * 4), 4, true));
            geo.setAttribute('uv', new THREE.BufferAttribute(feld(Float32Array, t.uv, t.punkte * 2), 2));
            if (!t.leuchtet) geo.setAttribute('uv1', new THREE.BufferAttribute(feld(Uint16Array, t.uv1, t.punkte * 2), 2, true));
            geo.setIndex(new THREE.BufferAttribute(t.klein ? feld(Uint16Array, t.idx, t.ecken) : feld(Uint32Array, t.idx, t.ecken), 1));
            const farbe = new THREE.Color().setRGB(...t.farbe);
            let mat;
            if (t.leuchtet) mat = new THREE.MeshBasicMaterial({ color: farbe.multiplyScalar(t.leuchtet) });
            else {
                mat = new THREE.MeshBasicMaterial({ color: farbe, map: t.tex ? oberflaeche(t.tex) : null, lightMap: lichtbild, lightMapIntensity: kopf.lichtMax * Math.PI });
                if (t.glanz > 0) { spiegelnd(mat, t, rundum, kasten); mats.push(mat); }
            }
            if (t.doppel) mat.side = THREE.DoubleSide;
            const n = new THREE.Mesh(geo, mat);
            n.name = t.name; n.matrixAutoUpdate = false;
            g.add(n);
        });
        szene.add(g);
        wagen.push({ name, g, mats, rundum, kasten, kopf });
    });

    return {
        gruppe: (name) => (wagen.find(q => q.name === name) || {}).g,
        kasten: (name) => (wagen.find(q => q.name === name) || {}).kasten,      // Spiegelkasten (rVon, rBis, rAuge) – fährt mit, wenn sich das Modell bewegt
        // Rundumbilder aufnehmen, wenn der Raum fertig steht; augen = { wagen7: [x, y, z], … }
        // weit = Sichtweite der Aufnahme; kasten = { halle: [[x1, y1, z1], [x2, y2, z2]] } für große Räume (dann auch schärfer)
        // vor(name) = vor jeder Aufnahme: ein- und ausblenden, was nicht zugleich zu sehen ist (Universität: Foyer oder Etage)
        spiegelungen(augen = {}, { weit = 40, kasten = {}, vor = null } = {}) {
            const ziele = [];
            wagen.forEach(q => {
                const ziel = new THREE.WebGLCubeRenderTarget(kasten[q.name] ? 256 : 128, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter });
                const kam = new THREE.CubeCamera(0.05, weit, ziel);
                kam.position.fromArray(augen[q.name] || q.kopf.mitte);
                if (kasten[q.name]) { q.kasten.rVon.value.fromArray(kasten[q.name][0]); q.kasten.rBis.value.fromArray(kasten[q.name][1]); q.kasten.rAuge.value.copy(kam.position); }
                kam.updateMatrixWorld();
                if (vor) vor(q.name);
                kam.update(renderer, szene);
                ziele.push([q, ziel]);
            });
            ziele.forEach(([q, ziel]) => { q.rundum.value = ziel.texture; q.mats.forEach(m => m.userData.an()); });
            k.entsorge(...ziele.map(z => z[1]));
            k.fordere(3);
        },
    };
}

// Ein Stück des fertigen Modells beweglich machen (Schlagbaum): alle Dreiecke im Quader [x1,y1,z1,x2,y2,z2] kommen aus der Gruppe heraus
// in eine neue, die sich um `angel` [x,y,z] dreht. Das gebackene Licht bleibt am Stück. Gibt die Gruppe zurück (rotation setzen, k.fordere).
export function loese(k, gruppe, quader, angel) {
    const { THREE } = k, p = new THREE.Vector3(), box = k.quader(...quader), g = new THREE.Group(), innen = new THREE.Group();
    gruppe.updateMatrix();
    g.position.fromArray(angel); g.userData.einzeln = true; g.add(innen);
    innen.position.copy(gruppe.position).sub(g.position); innen.scale.copy(gruppe.scale);
    gruppe.children.forEach(n => {
        const pos = n.geometry.attributes.position, idx = n.geometry.index.array, drin = [], rest = [];
        const in_ = (i) => box.containsPoint(p.fromBufferAttribute(pos, i).applyMatrix4(gruppe.matrix));
        for (let i = 0; i < idx.length; i += 3) (in_(idx[i]) && in_(idx[i + 1]) && in_(idx[i + 2]) ? drin : rest).push(idx[i], idx[i + 1], idx[i + 2]);
        if (!drin.length) return;
        const geo = new THREE.BufferGeometry();
        Object.entries(n.geometry.attributes).forEach(([name, a]) => geo.setAttribute(name, a));
        geo.setIndex(drin); n.geometry.setIndex(rest);
        const m = new THREE.Mesh(geo, n.material); m.name = n.name; m.frustumCulled = false; innen.add(m); k.entsorge(geo);
    });
    k.szene.add(g);
    return g;
}

// Dasselbe Modell viele Male (Metro: ein Joch → Station, ein Abschnitt → Zug): neue Gruppe mit einem Zeichenaufruf je Material.
// lagen = [Matrix4 …] in Weltmaß; die Vorlage selbst nimmt man danach aus dem Raum. netz.setzeLagen(lagen) ändert sie später.
export function reihe(k, vorlage, lagen, hoechstens = lagen.length) {
    const { THREE } = k, g = new THREE.Group();
    vorlage.updateMatrix();
    const P = vorlage.matrix.clone(), Pz = P.clone().invert(), m = new THREE.Matrix4();
    g.userData.einzeln = true;
    const innen = new THREE.Group(); innen.applyMatrix4(P); g.add(innen);
    const netze = vorlage.children.map(n => {
        const i = new THREE.InstancedMesh(n.geometry, n.material, hoechstens);
        i.name = n.name; i.frustumCulled = false; innen.add(i);
        return i;
    });
    g.userData.setzeLagen = (liste) => netze.forEach(i => {
        i.count = Math.min(liste.length, hoechstens);
        for (let a = 0; a < i.count; a++) i.setMatrixAt(a, m.copy(Pz).multiply(liste[a]).multiply(P));
        i.instanceMatrix.needsUpdate = true;
    });
    g.userData.setzeLagen(lagen);
    return g;
}

// Steht ein Raum aus Blender da, liefern die gezeichneten Möbel (raum3d_mode.js) nur noch ihre Maße: vorher merken, was schon im
// Raum ist, danach alles Neue wieder herausnehmen – außer dem Genannten. Beispiel: const nurMasse = merke(k); … nurMasse([puppe.g]);
export function merke(k) {
    const da = new Set([...k.fest.children, ...k.szene.children]);
    return (behalten = [], auchWeg = []) => {
        auchWeg.forEach(n => n.removeFromParent());           // was nicht in k.fest liegt (Boden, Puppen)
        k.fest.children.filter(n => !da.has(n) && !behalten.includes(n)).forEach(n => n.removeFromParent());
        k.szene.children.filter(n => n.isInstancedMesh && !da.has(n)).forEach(n => n.removeFromParent());
    };
}
// Von einer Gruppe nur die Teile behalten, für die pruefe(teil) gilt (Kabine: der Vorhang · Front: die Passage draußen)
export const nurTeile = (g, pruefe) => { g.children.filter(n => !pruefe(n)).forEach(n => n.removeFromParent()); return g; };
