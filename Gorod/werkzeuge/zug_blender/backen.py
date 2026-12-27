"""Baut einen Wagen, backt sein Licht und schreibt die Modelldatei für die App (läuft in Blender).

  blender -b --factory-startup -P werkzeuge/zug_blender/backen.py -- <wagen> [--entwurf | --ohne-licht] [--ziel <ordner>]
                                                                     [--blend <datei.blend>]
  <wagen> = 5 … 9 (lädt wagen<nr>.py und ruft bau() auf) – oder ein Name: dann kommt der Bauplan aus werkzeuge/bahnhof_blender/<name>.py
            und das Ergebnis nach module/vokzal/modell/<name>.zug (Küche: werkzeuge/kueche_blender/ → module/kukhnya/modell/)
  --bilder <datei.png> "x,y,z>x,y,z" …   nur ansehen: rendert je Standpunkt (Auge > Ziel, App-Koordinaten) ein Bild, schreibt kein Modell
  --schnell     mit --bilder: kleinere, körnigere Bilder in rund einem Viertel der Zeit
  --entwurf     kleines, körniges Licht, ohne Aussortieren (rund 10 s) – zum Ausprobieren
  --ohne-licht  nur die Formen prüfen und schreiben, altes Lichtbild bleibt

Ergebnis in module/poezd/modell/: wagen<nr>.zug (Formen) und wagen<nr>_licht.webp (gebackenes Licht).
Format .zug (liest static/raum3d_modell.js): uint32 Kopflänge, Kopf (JSON, auf 4 Bytes aufgefüllt), dann die Felder je Material.
"""
import importlib
import json
import math
import os
import struct
import sys
import time
from pathlib import Path

import bpy
import numpy as np

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))

args = sys.argv[sys.argv.index('--') + 1:]
NR = args[0]
BAHNHOF = not NR.isdigit()                                      # Name statt Nummer: Bahnhof oder Küche
WERKSTAETTEN = {'kueche_blender': 'kukhnya', 'bad_blender': 'vannaya', 'wohnzimmer_blender': 'gostinaya', 'cafe_blender': 'cafe', 'markt_blender': 'supermarket', 'schule_blender': 'shkola', 'bahnhof_blender': 'vokzal',
                'metro_blender': 'metro', 'haus_blender': 'dom', 'uni_blender': 'vysotka', 'mode_blender': 'zhenskaya' if NR.startswith('damen') else 'muzhskaya'}   # Ordner der Pläne → Modul
# Teile gleichen Namens (t_huelle in Küche und Bad): Ordner mit WERKSTATT=bad_blender fest wählen, sonst der erste mit <NR>.py
ORDNER = (os.environ.get('WERKSTATT') or next((o for o in WERKSTAETTEN if (HIER.parent / o / f'{NR}.py').exists()), 'bahnhof_blender')) if BAHNHOF else None
MODELL = HIER.parents[1] / 'module' / (WERKSTAETTEN[ORDNER] if BAHNHOF else 'poezd') / 'modell'
NAME = NR if BAHNHOF else f'wagen{NR}'
if BAHNHOF:
    sys.path.insert(0, str(HIER.parent / ORDNER))


def wert(name, sonst=None):
    return args[args.index(name) + 1] if name in args else sonst


ENTWURF, OHNE = '--entwurf' in args, '--ohne-licht' in args
ZIEL = Path(wert('--ziel', MODELL))
GROESSE, PROBEN = (1024, 24) if ENTWURF else (2048, 224)
HELL = 0.8
LICHT_MAX = 2.0                                                 # hellster darstellbarer Wert des Lichtbilds
t0 = time.time()
FERTIG = ZIEL / f'{NAME}_licht.webp'                              # Schutz: ein Entwurf überschreibt kein endgültiges Licht (27.12.2026)
if ENTWURF and '--trotzdem' not in args and FERTIG.exists():
    if bpy.data.images.load(str(FERTIG)).size[0] >= 2048:
        sys.exit(f'ABBRUCH: {NAME} hat schon endgültiges Licht. Nur Klickflächen: --nur-flaechen · Vorschau: --ziel <ordner> · bewusst ersetzen: --trotzdem (danach haus_backen.js)')


def sag(*a):
    print(f'[{time.time() - t0:5.1f}s]', *a, flush=True)


def volle_kerne():
    """Windows schiebt Hintergrundprogramme auf die Sparkerne (dann dauert das Backen 5-mal so lang): für diesen Lauf abschalten,
    dafür mit niedriger Priorität – der Rechner bleibt bedienbar."""
    try:
        import ctypes
        k = ctypes.windll.kernel32
        ich = ctypes.c_void_p(-1)
        k.SetPriorityClass(ich, 0x4000)                         # niedriger als normal
        stand = (ctypes.c_ulong * 3)(1, 1, 0)                   # ProcessPowerThrottling: Drosselung aus
        k.SetProcessInformation(ich, 4, stand, 12)
    except Exception as e:  # noqa: BLE001  (nur Tempo, kein Muss)
        sag('Kerne:', e)


volle_kerne()
bpy.ops.wm.read_factory_settings(use_empty=True)
szene = bpy.context.scene
import werkstatt as w  # noqa: E402  (erst nach dem Leeren der Szene)

w.alles()
if BAHNHOF:
    importlib.import_module('stoffe').alles()
plan = importlib.import_module(NAME)
plan.bau()
sag(f'{len(w.TEILE)} Teile gebaut')
FLAECHEN_FERTIG = plan.FLAECHEN() if hasattr(plan, 'FLAECHEN') else None      # vor dem Zusammenfügen messen
if '--nur-flaechen' in args:                                    # nur die Klickflächen neu (Modell und Licht bleiben): kein Backen
    (ZIEL / f'{NAME}.json').write_text(json.dumps(FLAECHEN_FERTIG, ensure_ascii=False), encoding='utf-8')
    sag('nur Klickflächen geschrieben'); sys.exit(0)
if not ENTWURF:
    PROBEN = getattr(plan, 'PROBEN', 100 if ORDNER == 'haus_blender' else PROBEN)      # Haus-Zimmer: halbe Zeit, nach dem Entrauschen kein Unterschied
    GROESSE = getattr(plan, 'GROESSE', GROESSE)              # kleine, wiederholte Teile (Metro: ein Joch) brauchen kein 2048er Lichtbild

# ------------------------------------------------------------------ Materialien (zum Backen genügt die reine Farbe)
bilder = {}
BLMAT = {}
benutzt = {o['mat'] for o in w.TEILE + w.LEUCHTEN + w.PROXYS}
for name, b in w.MAT.items():
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n, li = m.node_tree.nodes, m.node_tree.links
    n.clear()
    aus, bsdf = n.new('ShaderNodeOutputMaterial'), n.new('ShaderNodeBsdfDiffuse')
    li.new(bsdf.outputs[0], aus.inputs[0])
    bsdf.inputs[0].default_value = (*b['farbe'], 1)
    if b['tex'] and name in benutzt:
        if b['tex'] not in bilder:
            bilder[b['tex']] = bpy.data.images.load(str(MODELL / f"t_{b['tex']}.webp"))
        tex, uv, mal = n.new('ShaderNodeTexImage'), n.new('ShaderNodeUVMap'), n.new('ShaderNodeMix')
        tex.image = bilder[b['tex']]; uv.uv_map = 'bild'
        mal.data_type = 'RGBA'; mal.blend_type = 'MULTIPLY'; mal.inputs[0].default_value = 1
        mal.inputs[7].default_value = (*b['farbe'], 1)
        li.new(uv.outputs[0], tex.inputs[0]); li.new(tex.outputs[0], mal.inputs[6]); li.new(mal.outputs[2], bsdf.inputs[0])
    BLMAT[name] = m


def verbinde(obs, name):
    if not obs:
        return None
    for o in obs:
        o.data.materials.clear(); o.data.materials.append(BLMAT[o['mat']])
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    if len(obs) > 1:
        bpy.ops.object.join()
    obs[0].name = name
    return obs[0]


wagen = verbinde(w.TEILE, 'wagen')
leuchten = verbinde(w.LEUCHTEN, 'leuchten')
proxys = verbinde(w.PROXYS, 'proxys')
if leuchten:
    leuchten.hide_render = True                                 # das Licht kommt von den Flächenlichtern

# Normalen nach Flächengröße gewichten: flache Seiten bleiben flach, nur die Fasen laufen weich um die Kante
bpy.ops.object.select_all(action='DESELECT')
wagen.select_set(True)
bpy.context.view_layer.objects.active = wagen
mod = wagen.modifiers.new('n', 'WEIGHTED_NORMAL')
mod.mode = 'FACE_AREA'; mod.weight = 50; mod.keep_sharp = True
bpy.ops.object.modifier_apply(modifier='n')

me = wagen.data
me.calc_loop_triangles()
sag(f'{len(me.loop_triangles)} Dreiecke, {len(me.vertices)} Punkte')

# ------------------------------------------------------------------ Deckungsgleiche Flächen flimmern und backen schwarz: melden
def pruefe_flimmern():
    import bmesh
    from mathutils.bvhtree import BVHTree
    bm = bmesh.new(); bm.from_mesh(wagen.data); bm.faces.ensure_lookup_table()
    baum = BVHTree.FromBMesh(bm)
    namen = [m.name.split('.')[0] for m in wagen.data.materials]
    funde = {}
    for f in bm.faces:
        if f.calc_area() < 0.0004:
            continue
        c = f.calc_center_median()
        if f.normal.z < -0.9 and c.z < 0.3 or abs(f.normal.z) > 0.9 and c.z < 0.001:
            continue                                            # Unterseiten am Boden sieht niemand
        for p in [c] + [v.co.lerp(c, 0.3) for v in f.verts]:
            for _, n, i, _ in baum.find_nearest_range(p, 0.0004):
                g = bm.faces[i]
                if i != f.index and n.dot(f.normal) > 0.999 and not set(g.verts) & set(f.verts):
                    paar = tuple(sorted((namen[f.material_index], namen[g.material_index])))
                    achse = '+-'[n[max(range(3), key=lambda q: abs(n[q]))] < 0] + 'xzy'[max(range(3), key=lambda q: abs(n[q]))]
                    funde.setdefault((*paar, achse), {})[tuple(round(v, 2) for v in (p.x, p.z, -p.y))] = 1
    bm.free()
    for paar, orte in sorted(funde.items(), key=lambda q: -len(q[1]))[:25]:
        sag('FLIMMERN', f'{paar[0]} auf {paar[1]}, Seite {paar[2]} (Blender: y = −z der App): {len(orte)}×, z. B. x/y/z', list(orte)[::max(1, len(orte) // 4)][:4])


pruefe_flimmern()


# ------------------------------------------------------------------ Nur ansehen: schnelle Bilder eines Teils oder eines ganzen Plans
def bilder_machen():
    ziel = Path(wert('--bilder')).resolve()
    blicke = [a for a in args if '>' in a]
    for name, m in BLMAT.items():                               # Metall und Lack dürfen in der Vorschau glänzen, Leuchten leuchten
        b, n, li = w.MAT[name], m.node_tree.nodes, m.node_tree.links
        aus = next(x for x in n if x.type == 'OUTPUT_MATERIAL')
        matt = next(x for x in n if x.type == 'BSDF_DIFFUSE')
        if b['leuchtet']:
            e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = (*b['farbe'], 1); e.inputs[1].default_value = b['leuchtet']
            li.new(e.outputs[0], aus.inputs[0])
        elif b['glanz']:
            g, mix = n.new('ShaderNodeBsdfGlossy'), n.new('ShaderNodeMixShader')
            g.inputs[0].default_value = (*(b['farbe'] if b['metall'] else (1, 1, 1)), 1); g.inputs['Roughness'].default_value = max(0.08, b['rau'])
            mix.inputs[0].default_value = 0.7 * b['glanz'] if b['metall'] else 0.07 * b['glanz']
            li.new(matt.outputs[0], mix.inputs[1]); li.new(g.outputs[0], mix.inputs[2]); li.new(mix.outputs[0], aus.inputs[0])
        m.use_backface_culling = True
        if not b.get('doppel'):                                 # wie in der App: von hinten gesehen ist die Fläche weg
            ein = aus.inputs[0].links[0].from_socket
            geo, klar, wahl = n.new('ShaderNodeNewGeometry'), n.new('ShaderNodeBsdfTransparent'), n.new('ShaderNodeMixShader')
            li.new(geo.outputs['Backfacing'], wahl.inputs[0]); li.new(ein, wahl.inputs[1]); li.new(klar.outputs[0], wahl.inputs[2]); li.new(wahl.outputs[0], aus.inputs[0])
    r, c = szene.render, szene.cycles
    r.engine = 'CYCLES'; c.device = 'CPU'; c.samples = 40; c.use_denoising = True; c.max_bounces = 4
    r.threads_mode = 'FIXED'; r.threads = 5
    r.resolution_x, r.resolution_y = 960, 600
    if '--schnell' in args:                                     # Zwischenstand: rund ein Viertel der Zeit
        c.samples = 16; r.resolution_x, r.resolution_y = 720, 450
    r.image_settings.file_format = 'PNG'
    welt = bpy.data.worlds.new('schau'); szene.world = welt; welt.use_nodes = True
    welt.node_tree.nodes['Background'].inputs[0].default_value = (0.85, 0.92, 1, 1)
    welt.node_tree.nodes['Background'].inputs[1].default_value = 0.8
    szene.view_settings.view_transform = 'Standard'
    if leuchten:
        leuchten.hide_render = False; leuchten.visible_shadow = False   # Himmel und Kugeln schatten auch im Schaubild nicht
    schritt = getattr(plan, 'SCHAU', 0)                         # wiederholtes Stück (Metro: ein Joch): in der Vorschau aneinanderreihen
    if schritt:
        if proxys:
            proxys.hide_render = True
        c.samples = 20; r.resolution_x, r.resolution_y = 720, 450
        for v in (-2, -1, 1):
            for ob in [wagen, leuchten] + [q for q in szene.objects if q.type == 'LIGHT' and abs(q.location.x) < schritt / 2]:
                if ob:
                    kopie = ob.copy(); szene.collection.objects.link(kopie); kopie.location.x += v * schritt
    kam = bpy.data.objects.new('k', bpy.data.cameras.new('k')); szene.collection.objects.link(kam); szene.camera = kam
    kam.data.angle = math.radians(62)
    for i, b in enumerate(blicke):
        auge, zielpunkt = (w.P(*map(float, q.split(','))) for q in b.split('>'))
        kam.location = auge
        kam.rotation_euler = (zielpunkt - auge).to_track_quat('-Z', 'Y').to_euler()
        r.filepath = str(ziel.with_name(f'{ziel.stem}_{i + 1}.png'))
        bpy.ops.render.render(write_still=True)
        sag('Bild', r.filepath)


# ------------------------------------------------------------------ Falsch herum gebaute Flächen: in der App unsichtbar (Loch)
def suche_rueckseiten():
    """Blickstrahlen von den Standpunkten: Trifft einer zuerst eine Rückseite, sieht man dort in der App hindurch."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    m = wagen.data
    baum = BVHTree.FromPolygons([v.co[:] for v in m.vertices], [p.vertices[:] for p in m.polygons])
    zweiseitig = {i for i, q in enumerate(m.materials) if w.MAT[q.name.split('.')[0]]['doppel']}
    treffer, strahlen = {}, 0
    for x1, z1, x2, z2 in plan.AUGEN:
        for i in range(3):
            for j in range(3):
                auge = Vector((x1 + (x2 - x1) * (0.05 + 0.45 * i), -(z1 + (z2 - z1) * (0.05 + 0.45 * j)), 1.62))
                hier, davor = {}, strahlen
                for q in range(2500):                           # gleichmäßig über die Kugel (Goldener Winkel)
                    h = 1 - 2 * (q + 0.5) / 2500; r = math.sqrt(1 - h * h); a = q * 2.399963
                    ort_, n, nr, _ = baum.ray_cast(auge, Vector((r * math.cos(a), r * math.sin(a), h)))
                    strahlen += 1
                    if nr is not None and m.polygons[nr].normal.dot(Vector((r * math.cos(a), r * math.sin(a), h))) > 1e-4 and m.polygons[nr].material_index not in zweiseitig:
                        hier.setdefault(m.materials[m.polygons[nr].material_index].name, []).append((round(ort_.x, 1), round(ort_.z, 1), round(-ort_.y, 1)))
                if sum(map(len, hier.values())) < 0.4 * (strahlen - davor):   # sonst steckt der Standpunkt in einem Möbel
                    for name, orte in hier.items():
                        treffer.setdefault(name, []).extend(orte)
    for name, orte in sorted(treffer.items(), key=lambda t: -len(t[1])):
        if len(orte) > 2:
            sag('LOCH', f'{name}: {len(orte)} von {strahlen} Blicken treffen eine Rückseite, z. B. x/y/z', orte[::max(1, len(orte) // 4)][:4])


suche_rueckseiten()
if wert('--bilder'):
    zahl = {}
    for t in me.loop_triangles:
        zahl[t.material_index] = zahl.get(t.material_index, 0) + 1
    sag('Dreiecke je Material:', ', '.join(f'{me.materials[i].name} {n}' for i, n in sorted(zahl.items(), key=lambda q: -q[1])))
    co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    sag('Ausmaße x/y/z:', np.round(np.stack([co[:, 0], co[:, 2], -co[:, 1]], 1).min(0), 2), '…', np.round(np.stack([co[:, 0], co[:, 2], -co[:, 1]], 1).max(0), 2))
    bilder_machen()
    sys.stdout.flush()
    os._exit(0)


# ------------------------------------------------------------------ Was man von keinem Standpunkt aus sieht, kommt nicht in die Datei
def trenne_verdecktes():
    """Rückseiten, Unterseiten, Innereien: Sie werfen beim Backen weiter Schatten (Netz ›verdeckt‹), kosten aber weder Dreiecke noch Lichtbild.
    AUGEN im Wagen-Skript = begehbare Rechtecke (x1, z1, x2, z2) in App-Koordinaten."""
    import bmesh
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    augen = []
    for x1, z1, x2, z2 in plan.AUGEN:
        nx, nz = max(1, math.ceil((x2 - x1) / RASTER)), max(1, math.ceil((z2 - z1) / (RASTER * 0.9)))
        for i in range(nx + 1):
            for j in range(nz + 1):
                augen.append(Vector((x1 + (x2 - x1) * i / nx, -(z1 + (z2 - z1) * j / nz), AUGENHOEHE)))
    bm = bmesh.new(); bm.from_mesh(wagen.data); bm.faces.ensure_lookup_table()
    baum = BVHTree.FromBMesh(bm)
    doppelt = {i for i, m in enumerate(wagen.data.materials) if w.MAT[m.name.split('.')[0]]['doppel']}
    sicht = np.zeros(len(bm.faces), bool)
    for f in bm.faces:
        n, c = f.normal, f.calc_center_median()
        punkte = [c + n * 0.002] + [v.co.lerp(c, 0.12) + n * 0.002 for v in f.verts]
        if f.calc_area() > 0.05:                                # große Flächen dichter abtasten
            punkte += [a.co.lerp(b.co, t).lerp(c, s) + n * 0.002 for a, b in ((e.verts[0], e.verts[1]) for e in f.edges) for t in (0.25, 0.5, 0.75) for s in (0.1, 0.5)]
        for a in sorted(augen, key=lambda a: (a - c).length_squared):
            if f.material_index not in doppelt and (a - c).dot(n) <= 0:
                continue
            hinten = f.material_index in doppelt and (a - c).dot(n) < 0
            for p in punkte:
                if hinten:                                       # beidseitig und von hinten gesehen: Punkt auf die Seite des Auges
                    p = p - n * 0.004
                r = a - p
                l = r.length
                if baum.ray_cast(p, r / l, l)[0] is None:
                    sicht[f.index] = True
                    break
            if sicht[f.index]:
                break
    halten = sicht.copy()                                       # Nachbarn mitnehmen: keine Löcher an den Rändern
    for f in bm.faces:
        if sicht[f.index]:
            for v in f.verts:
                for g in v.link_faces:
                    halten[g.index] = True
    bm.free()
    if halten.all():
        return
    wagen.data.polygons.foreach_set('select', ~halten)
    wagen.data.update()
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_mode(type='FACE')
    bpy.ops.object.mode_set(mode='OBJECT')
    wagen.data.polygons.foreach_set('select', ~halten)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.separate(type='SELECTED')
    bpy.ops.object.mode_set(mode='OBJECT')
    sag(f'{int((~halten).sum())} von {len(halten)} Flächen sind nie zu sehen')


RASTER = getattr(plan, 'RASTER', 0.45)                        # Abstand der Standpunkte in m
AUGENHOEHE = 1.62                                               # wie AUGE in static/raum3d.js
if not ENTWURF:                                                 # braucht rund 30 s, im Entwurf nicht nötig
    trenne_verdecktes()
bpy.ops.object.select_all(action='DESELECT')
wagen.select_set(True)
bpy.context.view_layer.objects.active = wagen
me = wagen.data

# ------------------------------------------------------------------ zweite Abwicklung fürs Licht
licht_uv = me.uv_layers.new(name='licht')
me.uv_layers.active = licht_uv
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.0, area_weight=0.0, correct_aspect=False, scale_to_bounds=False)
bpy.ops.uv.select_all(action='SELECT')
bpy.ops.uv.average_islands_scale()
grob = getattr(plan, 'GROB', {})                                # große ferne Flächen (Gelände, Schotter): weniger Platz im Lichtbild
if grob:
    bpy.ops.object.mode_set(mode='OBJECT')
    me = wagen.data; licht_uv = me.uv_layers['licht']
    u = np.empty(len(me.loops) * 2, np.float32); licht_uv.uv.foreach_get('vector', u); u = u.reshape(-1, 2)
    for p in me.polygons:
        f = grob.get(me.materials[p.material_index].name.split('.')[0])
        if f:
            u[p.loop_start:p.loop_start + p.loop_total] *= f
    licht_uv.uv.foreach_set('vector', u.ravel())
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT')
bpy.ops.uv.pack_islands(rotate=True, rotate_method='AXIS_ALIGNED', margin_method='ADD', margin=2.8 / GROESSE if hasattr(plan, 'GROESSE') else 1.6 / 2048, shape_method='AABB')
bpy.ops.object.mode_set(mode='OBJECT')
sag('Abwicklung fertig')


# ------------------------------------------------------------------ Licht backen
def backe():
    szene.render.engine = 'CYCLES'
    szene.render.threads_mode = 'FIXED'; szene.render.threads = max(4, (os.cpu_count() or 8) - 4)
    c = szene.cycles
    c.device = 'CPU'; c.samples = PROBEN; c.use_adaptive_sampling = False
    c.max_bounces = 8; c.diffuse_bounces = 6; c.sample_clamp_indirect = 6.0
    welt = bpy.data.worlds.new('welt'); szene.world = welt      # dunkle Nacht: alles Licht kommt von Sonne, Fenstern, Lampen
    welt.use_nodes = True
    welt.node_tree.nodes['Background'].inputs[0].default_value = (*getattr(plan, 'WELT', (0, 0, 0)), 1)   # draußen (Bahnhof): Himmelslicht
    bild = bpy.data.images.new('licht', GROESSE, GROESSE, alpha=False, float_buffer=True)
    bild.colorspace_settings.name = 'Non-Color'
    for m in BLMAT.values():
        k = m.node_tree.nodes.new('ShaderNodeTexImage')
        k.image = bild
        m.node_tree.nodes.active = k
    szene.render.bake.use_pass_direct = True
    szene.render.bake.use_pass_indirect = True
    szene.render.bake.use_pass_color = False
    szene.render.bake.margin = 24                               # weit auffüllen: sonst zieht das Glätten Schwarz in die Ränder
    szene.render.bake.margin_type = 'EXTEND'
    bpy.ops.object.select_all(action='DESELECT')
    wagen.select_set(True)
    bpy.context.view_layer.objects.active = wagen
    bpy.ops.object.bake(type='DIFFUSE', uv_layer='licht')
    sag('Licht gebacken')

    # Körnung glätten (OpenImageDenoise über den Compositor)
    szene.use_nodes = True
    nt = szene.node_tree
    nt.nodes.clear()
    q, d, o = nt.nodes.new('CompositorNodeImage'), nt.nodes.new('CompositorNodeDenoise'), nt.nodes.new('CompositorNodeComposite')
    q.image = bild
    nt.links.new(q.outputs[0], d.inputs[0]); nt.links.new(d.outputs[0], o.inputs[0])
    r = szene.render
    r.resolution_x = r.resolution_y = GROESSE; r.resolution_percentage = 100
    r.use_compositing = True
    szene.view_settings.view_transform = 'Raw'
    r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_depth = '16'
    roh = Path(bpy.app.tempdir) / 'licht.exr'
    r.filepath = str(roh)
    kam = bpy.data.objects.new('k', bpy.data.cameras.new('k'))
    szene.collection.objects.link(kam); szene.camera = kam
    for ob in szene.objects:                                    # für den Durchlauf durch den Compositor nichts zeichnen
        ob.hide_render = True
    c.samples = 1
    bpy.ops.render.render(write_still=True)
    fertig = bpy.data.images.load(str(roh))
    a = np.empty(GROESSE * GROESSE * 4, np.float32)
    fertig.pixels.foreach_get(a)
    a = np.clip(a.reshape(GROESSE, GROESSE, 4)[..., :3], 0, None)
    sag(f'geglättet; Mittel {a.mean():.2f}, 99 % unter {np.percentile(a, 99):.2f}')

    mittel = getattr(plan, 'MITTEL', 0)                         # gewünschter Median statt fester Belichtung (Metro: 13 Stationen gleich hell)
    hell = mittel / float(np.median(a[a > 0.03])) if mittel else HELL
    if mittel:
        sag(f'Belichtung {hell:.2f}')
        # Unter Rippen und Leisten ist das Lichtbild schwarz; an deren Rand liefe das als gestrichelte Linie ins Sichtbare. Den Saum des
        # Schwarzen (4 Bildpunkte) deshalb mit dem Licht der Nachbarn füllen – was tiefer darunter liegt, sieht niemand.
        dunkel = a.max(axis=2) < 0.05 * mittel / hell
        for d in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            dunkel = dunkel | np.roll(a.max(axis=2) < 0.05 * mittel / hell, d, (0, 1))
        for _ in range(4):
            summe, zahl = np.zeros_like(a), np.zeros(dunkel.shape, np.float32)
            for d in ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                n = np.roll(~dunkel, d, (0, 1)); summe += np.roll(a, d, (0, 1)) * n[..., None]; zahl += n
            neu = dunkel & (zahl > 0)
            a[neu] = summe[neu] / zahl[neu][:, None]
            dunkel = dunkel & ~neu
    a = a * hell                                                # Belichtung; über 1 sanft begrenzen, damit Wände am Fenster nicht ausbrennen
    a = np.where(a > 0.6, 0.6 + (a - 0.6) / (1 + (a - 0.6) * 1.1), a)
    v = np.clip(a / LICHT_MAX, 0, 1)
    v = np.where(v <= 0.0031308, v * 12.92, 1.055 * np.power(np.maximum(v, 1e-9), 1 / 2.4) - 0.055)   # sRGB: feine Stufen im Dunkeln
    aus = bpy.data.images.new('licht_aus', GROESSE, GROESSE, alpha=False)
    aus.colorspace_settings.name = 'sRGB'
    px = np.ones((GROESSE, GROESSE, 4), np.float32); px[..., :3] = v
    aus.pixels.foreach_set(px.ravel())
    aus.file_format = 'WEBP'
    ziel = ZIEL / f'{NAME}_licht.webp'
    aus.filepath_raw = str(ziel)
    aus.save(quality=92)
    sag(f'{ziel.name}: {ziel.stat().st_size // 1024} KB')


# ------------------------------------------------------------------ Modelldatei
def felder(ob, mit_licht):
    """Je Material: Punkte (App-Koordinaten), Normalen, Bild- und Licht-Abwicklung, Reihenfolge – doppelte Punkte zusammengelegt."""
    m = ob.data
    m.calc_loop_triangles()
    n_l = len(m.loops)
    lv = np.empty(n_l, np.int32); m.loops.foreach_get('vertex_index', lv)
    co = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get('co', co); co = co.reshape(-1, 3)[lv]
    no = np.empty(n_l * 3, np.float32); m.corner_normals.foreach_get('vector', no); no = no.reshape(-1, 3)

    def uv(name):
        u = np.empty(n_l * 2, np.float32); m.uv_layers[name].uv.foreach_get('vector', u); return u.reshape(-1, 2)
    uv0, uv1 = uv('bild'), uv('licht') if mit_licht else np.zeros((n_l, 2), np.float32)
    tri = np.empty(len(m.loop_triangles) * 3, np.int32); m.loop_triangles.foreach_get('loops', tri); tri = tri.reshape(-1, 3)
    mi = np.empty(len(m.loop_triangles), np.int32); m.loop_triangles.foreach_get('material_index', mi)
    co = np.stack([co[:, 0], co[:, 2], -co[:, 1]], 1)           # Blender → App
    no = np.stack([no[:, 0], no[:, 2], -no[:, 1]], 1)
    for i, slot in enumerate(m.materials):
        t = tri[mi == i]
        if not len(t):
            continue
        ecken = t.ravel()
        schluessel = np.concatenate([np.round(co[ecken] * 5000), np.round(no[ecken] * 100), np.round(uv0[ecken] * 4000), np.round(uv1[ecken] * 16000)], 1).astype(np.int32)
        _, erst, inv = np.unique(schluessel, axis=0, return_index=True, return_inverse=True)
        e = ecken[erst]
        yield slot.name.split('.')[0], co[e], no[e], uv0[e], uv1[e], inv.ravel().astype(np.uint32)


def schreibe():
    je = {}
    for ob, mit in ((wagen, True), (leuchten, False)):
        if ob:
            for name, *f in felder(ob, mit):
                je.setdefault(name, []).append(f)
    alle = np.concatenate([f[0] for fs in je.values() for f in fs])
    lo, hi = alle.min(0), alle.max(0)
    mitte, halb = (lo + hi) / 2, float((hi - lo).max() / 2)
    kopf = dict(mitte=[float(v) for v in mitte], halb=halb, licht=f'{NAME}_licht.webp', lichtMax=LICHT_MAX, teile=[])
    puffer, ab, dreiecke = [], 0, 0

    def dazu(a):
        nonlocal ab
        b = a.tobytes(); b += b'\0' * (-len(b) % 4)
        puffer.append(b); wo = ab; ab += len(b)
        return wo
    for name, fs in je.items():
        co, no, u0, u1, idx, n = [], [], [], [], [], 0
        for c, nn, a, b, i in fs:
            co.append(c); no.append(nn); u0.append(a); u1.append(b); idx.append(i + n); n += len(c)
        co, no, u0, u1, idx = (np.concatenate(x) for x in (co, no, u0, u1, idx))
        u0 = u0 - np.floor(u0.min(0))
        pos = np.zeros((n, 4), np.int16); pos[:, :3] = np.round((co - mitte) / halb * 32767)
        nor = np.zeros((n, 4), np.int8); nor[:, :3] = np.round(np.clip(no, -1, 1) * 127)
        klein = n < 65536
        kopf['teile'].append(dict(name=name, **w.MAT[name], punkte=n, ecken=len(idx), klein=klein, pos=dazu(pos), nor=dazu(nor),
                                  uv=dazu(u0.astype(np.float32)), uv1=dazu(np.round(np.clip(u1, 0, 1) * 65535).astype(np.uint16)),
                                  idx=dazu(idx.astype(np.uint16 if klein else np.uint32))))
        dreiecke += len(idx) // 3
    j = json.dumps(kopf, ensure_ascii=True, separators=(',', ':')).encode()
    j += b' ' * (-len(j) % 4)
    ziel = ZIEL / f'{NAME}.zug'
    ziel.write_bytes(struct.pack('<I', len(j)) + j + b''.join(puffer))
    gross = sorted(((t['ecken'] // 3, t['name']) for t in kopf['teile']), reverse=True)[:6]
    sag('größte Posten:', ', '.join(f'{n} {d}' for d, n in gross))
    sag(f'{ziel.name}: {ziel.stat().st_size // 1024} KB, {len(kopf["teile"])} Materialien, {dreiecke} Dreiecke')


ZIEL.mkdir(parents=True, exist_ok=True)
schreibe()
if hasattr(plan, 'FLAECHEN'):                                   # Wohnhaus: Klickflächen und Hindernisse aus dem Modell (haus_blender/kit.py)
    (ZIEL / f'{NAME}.json').write_text(json.dumps(FLAECHEN_FERTIG, ensure_ascii=False), encoding='utf-8')
if wert('--blend'):
    bpy.ops.wm.save_as_mainfile(filepath=str(Path(wert('--blend')).resolve()))
if not OHNE:
    backe()
sag('fertig')
