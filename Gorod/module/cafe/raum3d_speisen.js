// Café – die Speisekarte als Modelle: alle fünfzehn Posten liegen in einem Blender-Modell nebeneinander (werkzeuge/cafe_blender/speisen.py,
// Abstand 0,6 m, Standfläche y = 0,78). Hier wird es nach diesen Plätzen aufgeteilt; jedes Teil lässt sich einzeln zeigen und hinstellen.
export const SPEISEN = ['chai', 'kofe', 'kapuchino', 'sok', 'voda_gaz', 'voda', 'bliny', 'syrniki', 'kruassan', 'buterbrod_vetchina', 'buterbrod_salyami', 'pirog', 'tort', 'maslo', 'dzhem'];
const ABSTAND = 0.6, BODEN = 0.78;

export function speisen(k, gruppe) {
    const { THREE } = k, teile = {};
    SPEISEN.forEach(id => { const g = new THREE.Group(); g.visible = false; g.userData.einzeln = true; k.szene.add(g); teile[id] = g; });
    gruppe.updateMatrixWorld(true);
    const p = new THREE.Vector3();
    gruppe.children.forEach(netz => {
        const pos = netz.geometry.attributes.position, idx = netz.geometry.index, listen = SPEISEN.map(() => []);
        for (let i = 0; i < idx.count; i += 3) {
            p.fromBufferAttribute(pos, idx.getX(i)).applyMatrix4(gruppe.matrixWorld);
            const n = Math.max(0, Math.min(SPEISEN.length - 1, Math.round(p.x / ABSTAND)));
            listen[n].push(idx.getX(i), idx.getX(i + 1), idx.getX(i + 2));
        }
        listen.forEach((l, n) => {
            if (!l.length) return;
            const geo = new THREE.BufferGeometry();                        // teilt sich die Punkte, hat aber eine eigene Flächenliste
            Object.entries(netz.geometry.attributes).forEach(([name, a]) => geo.setAttribute(name, a));
            geo.setIndex(l);
            const m = new THREE.Mesh(geo, netz.material);
            m.matrixAutoUpdate = false; m.frustumCulled = false; m.userData.einzeln = true;
            m.matrix.copy(gruppe.matrixWorld).premultiply(new THREE.Matrix4().makeTranslation(-n * ABSTAND, -BODEN, 0));
            teile[SPEISEN[n]].add(m); k.entsorge(geo);
        });
    });
    gruppe.visible = false;
    return teile;
}
