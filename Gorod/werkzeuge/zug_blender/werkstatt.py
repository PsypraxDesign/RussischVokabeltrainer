"""Werkstatt für die Zug-Modelle (läuft in Blender, siehe LIESMICH.md).

Alle Maße in App-Koordinaten wie in module/poezd/raum3d_masse.js: x = Osten, y = oben, z = Süden (Meter).
Die Bauteile landen nach Material getrennt in einer Liste; backen.py fügt sie zusammen, backt das Licht
und schreibt die Modelldatei. Farben als '#rrggbb'.
"""
import math
import random

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector

H = 2.6          # Deckenhöhe
Z2 = 3.4         # Innenraum z 0 … 3,4
zufall = random.Random(5)

TEILE = []       # Objekte, die gebacken und ausgegeben werden
LEUCHTEN = []    # selbstleuchtende Flächen: ausgegeben, aber ohne gebackenes Licht
PROXYS = []      # nur fürs Backen (Schatten der Menschen), nicht ausgegeben
MAT = {}         # Name → Beschreibung (steht auch in der Modelldatei)


def P(x, y, z):
    """App → Blender"""
    return Vector((x, -z, y))


# ------------------------------------------------------------------ Materialien
def lin(hexfarbe):
    c = [int(hexfarbe[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]


def material(name, farbe, tex=None, kachel=1.0, glanz=0.0, rau=0.5, metall=False, doppel=False, leuchtet=0.0, laengs=True):
    """glanz 0 … 1 = Stärke der Spiegelung, rau 0 … 1 = wie verschwommen; tex = Name aus texturen.py (die Farbe
    multipliziert sich darauf); kachel = Meter je Bildkachel; laengs = Maserung läuft entlang der längsten Kante;
    doppel = beidseitig sichtbar."""
    MAT[name] = dict(farbe=lin(farbe), tex=tex, kachel=kachel, glanz=glanz, rau=rau, metall=metall, doppel=doppel,
                     leuchtet=leuchtet, laengs=laengs)
    return name


def alles():
    m = material
    m('wand', '#ece6d6', 'korn', 0.5, glanz=0.35, rau=0.75)             # heller Kunststoff
    m('wand_warm', '#e6dcc4', 'korn', 0.5, glanz=0.3, rau=0.8)
    m('decke', '#f1eee6', 'korn', 0.5, glanz=0.2, rau=0.8)
    m('kunststoff', '#e9e7e0', glanz=0.5, rau=0.4)                      # Rahmen, Schalter
    m('kunststoff_grau', '#8d949a', glanz=0.5, rau=0.45)
    m('holz', '#c98d58', 'holz', 1.1, glanz=0.5, rau=0.45)              # Buche/Kirsche, Furnier
    m('holz_hell', '#e3bd8a', 'holz', 1.1, glanz=0.5, rau=0.45)
    m('holz_dunkel', '#6f3f25', 'holz', 1.1, glanz=0.7, rau=0.3)        # Mahagoni, lackiert
    m('lino', '#8b938c', 'lino', 0.8, glanz=0.55, rau=0.4, laengs=False)
    m('parkett', '#a8714a', 'parkett', 1.2, glanz=0.6, rau=0.35, laengs=False)
    m('alu', '#c3c7cb', metall=True, glanz=0.75, rau=0.45)
    m('chrom', '#e2e5e8', metall=True, glanz=1.0, rau=0.12)
    m('stahl', '#a9afb5', metall=True, glanz=0.8, rau=0.4)
    m('messing', '#d9ae5c', metall=True, glanz=0.95, rau=0.22)
    m('dunkel', '#2b2e33', glanz=0.4, rau=0.5)
    m('gummi', '#232427', glanz=0.15, rau=0.9)
    m('balg', '#34363b', glanz=0.15, rau=0.8)
    m('weiss', '#f5f3ec', glanz=0.4, rau=0.4)
    m('porzellan', '#fbfaf6', glanz=0.9, rau=0.12)
    m('waesche', '#f3f2ee', 'gewebe', 0.12)                             # Bettwäsche
    m('papier', '#e4dfcf')
    m('rot', '#c22f24', glanz=0.7, rau=0.25)                            # lackiert: Feuerlöscher, Notbremse
    m('gelb', '#e6bd3a', glanz=0.5, rau=0.4)
    m('glas', '#c9dde2', glanz=1.0, rau=0.08)
    m('glas_gruen', '#2f6f4c', glanz=1.0, rau=0.08)
    m('glas_braun', '#6e3a20', glanz=1.0, rau=0.08)
    m('glas_blau', '#2f5f95', glanz=1.0, rau=0.08)
    m('tee', '#8f4512', glanz=0.9, rau=0.1)
    m('spiegel', '#e8eef0', metall=True, glanz=1.0, rau=0.02)
    m('leuchte', '#fff3da', leuchtet=2.6)
    m('scheibe_hell', '#dcebf2', leuchtet=1.0)
    m('koffer', '#8a3b26', glanz=0.6, rau=0.35)
    m('tasche_braun', '#7a5336', 'leder', 0.35, glanz=0.35, rau=0.5)
    m('tasche_gruen', '#3d6b4a', 'gewebe', 0.2)
    m('tasche_rot', '#a13b2f', 'leder', 0.35, glanz=0.35, rau=0.5)
    m('rucksack_blau', '#2f5d8a', 'gewebe', 0.2)
    m('buch_blau', '#2a4a7a', 'leder', 0.2, glanz=0.2)
    m('buch_rot', '#8a2f2a', 'leder', 0.2, glanz=0.2)
    m('zeitung', '#ffffff', 'zeitung', 1.0, laengs=False)
    m('matratze', '#ffffff', 'matratze', 0.25)
    m('tuer', '#2f7a58', 'korn', 0.5, glanz=0.5, rau=0.4)
    m('proxy', '#8a7a70')


# ------------------------------------------------------------------ Netz fertigstellen
def fertig(bm, mat, uv=None, liste=None, scharf=40, kachel=None):
    """bmesh in App-Koordinaten → Objekt. Ohne uv='fertig' legt sich das Bild von allen Seiten auf (Meter/kachel)."""
    beschr = MAT[mat]
    bm.normal_update()
    lage = bm.loops.layers.uv.get('bild') or bm.loops.layers.uv.new('bild')
    if uv != 'fertig':
        kk = kachel or beschr['kachel']
        co = np.array([v.co[:] for v in bm.verts])
        spanne = co.max(0) - co.min(0)
        L = int(np.argmax(spanne)) if beschr['laengs'] else 0
        vu, vv = (zufall.random() * 7, zufall.random() * 7) if beschr['laengs'] else (0, 0)
        for f in bm.faces:
            n = [abs(c) for c in f.normal]
            a = n.index(max(n))
            achsen = {0: [2, 1], 1: [0, 2], 2: [0, 1]}[a]
            if L in achsen and achsen[0] != L:                  # U läuft entlang der Maserung
                achsen = achsen[::-1]
            for l in f.loops:
                c = l.vert.co
                l[lage].uv = (c[achsen[0]] / kk + vu, c[achsen[1]] / kk + vv)
    for v in bm.verts:
        v.co = P(*v.co)
    me = bpy.data.meshes.new(mat)
    bm.to_mesh(me)
    bm.free()
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    me.set_sharp_from_angle(angle=math.radians(scharf))
    ob = bpy.data.objects.new(mat, me)
    bpy.context.scene.collection.objects.link(ob)
    ob['mat'] = mat
    (liste if liste is not None else (LEUCHTEN if beschr['leuchtet'] else TEILE)).append(ob)
    return ob


def drehe(ob, mitte, achse='y', grad=0.0):
    """Objekt um einen Punkt (App-Koordinaten) drehen; Winkel in Grad, Drehsinn wie in three.js."""
    if not grad:
        return ob
    m = P(*mitte)
    a = {'x': P(1, 0, 0), 'y': P(0, 1, 0), 'z': P(0, 0, 1)}[achse]
    ob.data.transform(Matrix.Translation(m) @ Matrix.Rotation(math.radians(grad), 4, a) @ Matrix.Translation(-m))
    return ob


# ------------------------------------------------------------------ Grundformen
def kiste(mat, x1, y1, z1, x2, y2, z2, r=0.008, seg=1, **kw):
    """Quader von … bis … mit gefasten Kanten (r = Fase in m, 0 = scharf; seg 2–3 = richtig rund)."""
    x1, x2 = sorted((x1, x2)); y1, y2 = sorted((y1, y2)); z1, z2 = sorted((z1, z2))
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    d = (x2 - x1, y2 - y1, z2 - z1)
    for v in bm.verts:
        v.co = Vector(((x1 + x2) / 2 + v.co.x * d[0], (y1 + y2) / 2 + v.co.y * d[1], (z1 + z2) / 2 + v.co.z * d[2]))
    r = min(r, min(d) * 0.45)
    if r > 0.0004:
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=r, segments=seg, profile=0.5, affect='EDGES', clamp_overlap=True)
    return fertig(bm, mat, **kw)


def polster(mat, x1, y1, z1, x2, y2, z2, r=0.035, wulst=0.012, rippen=0, achse='x', tief=0.012, fein=3, ohne=('-y',), **kw):
    """Weiches Kissen: stark gerundete Kanten, leicht gewölbte Flächen. ohne = unsichtbare Seiten weglassen ('-y' = unten, '+x' …).
    rippen = Anzahl abgesteppter Bahnen entlang `achse` (Nähte `tief` m tief)."""
    lo = np.array([min(x1, x2), min(y1, y2), min(z1, z2)], float)
    hi = np.array([max(x1, x2), max(y1, y2), max(z1, z2)], float)
    r = min(r, (hi - lo).min() * 0.49)
    A = 'xyz'.index(achse)

    def stufen(i):
        a, b = lo[i], hi[i]
        rand = [0, 0.3 * r, r]
        n = rippen * 3 if rippen and i == A else max(1, fein)
        mitte = list(np.linspace(a + r, b - r, n + 1))[1:-1] if b - a > 2.2 * r else []
        return np.array([a + q for q in rand] + mitte + [b - q for q in reversed(rand)])
    S = [stufen(i) for i in range(3)]
    bm = bmesh.new()
    cache = {}

    def punkt(p):
        key = tuple(round(c, 6) for c in p)
        if key in cache:
            return cache[key]
        p = np.array(p, float)
        q = np.clip(p, lo + r, hi - r)
        d = p - q
        l = np.linalg.norm(d)
        n = d / l if l > 1e-9 else np.zeros(3)
        u = (p - (lo + hi) / 2) / ((hi - lo) / 2)               # −1 … 1
        f = 1.0
        for i in range(3):
            if abs(n[i]) < 0.75:
                f *= max(0.0, 1 - abs(u[i]) ** 4)
        h = wulst * f
        if rippen and abs(n[A]) < 0.5:
            t = (u[A] + 1) / 2 * rippen
            h += tief * (abs(math.sin(math.pi * t)) ** 0.45 - 1) * (1 if f > 0.02 else 0.4)
        v = bm.verts.new(Vector(q + n * (r + h)))
        cache[key] = v
        return v
    for i in range(3):
        j, k = [(1, 2), (2, 0), (0, 1)][i]
        for seite, wert in ((0, lo[i]), (1, hi[i])):
            if '-+'[seite] + 'xyz'[i] in ohne:
                continue
            for a in range(len(S[j]) - 1):
                for b in range(len(S[k]) - 1):
                    ecken = []
                    for da, db in ((0, 0), (1, 0), (1, 1), (0, 1)):
                        p = [0, 0, 0]
                        p[i], p[j], p[k] = wert, S[j][a + da], S[k][b + db]
                        ecken.append(punkt(p))
                    if seite == 0:
                        ecken.reverse()
                    if len(set(ecken)) == 4:
                        bm.faces.new(ecken)
    kw.setdefault('scharf', 80)
    return fertig(bm, mat, **kw)


def dreh(mat, profil, x, y, z, seg=16, offen=False, **kw):
    """Drehkörper um die senkrechte Achse: profil = [(Radius, Höhe über y) …] von unten nach oben (Außenseite).
    Ringe an den Enden bekommen einen Deckel, außer bei offen=True (Schüssel, Becken, Brille)."""
    bm = bmesh.new()
    ringe = []
    for r, h in profil:
        if r < 1e-5:
            ringe.append([bm.verts.new((x, y + h, z))])
        else:
            ringe.append([bm.verts.new((x + r * math.sin(2 * math.pi * i / seg), y + h, z + r * math.cos(2 * math.pi * i / seg))) for i in range(seg)])
    for a, b in zip(ringe, ringe[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            e = list(dict.fromkeys([a[i % len(a)], a[j % len(a)], b[j % len(b)], b[i % len(b)]]))
            if len(e) > 2:
                bm.faces.new(e)
    if len(ringe[0]) > 1 and not offen:
        bm.faces.new(list(reversed(ringe[0])))
    if len(ringe[-1]) > 1 and not offen:
        bm.faces.new(ringe[-1])
    return fertig(bm, mat, **kw)


def zylinder(mat, r, h, x, y, z, seg=16, fase=0.004, **kw):
    """Stehender Zylinder, Fuß auf y, Kanten gefast."""
    f = min(fase, r * 0.4, h * 0.4)
    return dreh(mat, [(r - f, 0), (r, f), (r, h - f), (r - f, h)], x, y, z, seg, **kw)


def rohr(mat, punkte, r, seg=8, rund=0.0, **kw):
    """Rohr durch die Punkte [(x, y, z) …]; rund = Biegeradius an den Ecken."""
    pts = [Vector(p) for p in punkte]
    if rund and len(pts) > 2:
        neu = [pts[0]]
        for a, b, c in zip(pts, pts[1:], pts[2:]):
            d1, d2 = (a - b), (c - b)
            t = min(rund, d1.length * 0.49, d2.length * 0.49)
            p1, p2 = b + d1.normalized() * t, b + d2.normalized() * t
            for s in (0, 0.25, 0.5, 0.75, 1):
                neu.append((1 - s) ** 2 * p1 + 2 * s * (1 - s) * b + s * s * p2)
        pts = neu + [pts[-1]]
    bm = bmesh.new()
    n = (pts[1] - pts[0]).normalized().orthogonal().normalized()
    ringe = []
    for i, p in enumerate(pts):
        t = Vector((0, 0, 0))
        if i + 1 < len(pts):
            t += (pts[i + 1] - p).normalized()
        if i:
            t += (p - pts[i - 1]).normalized()
        t.normalize()
        n = (n - t * n.dot(t)).normalized()
        b = t.cross(n)
        ringe.append([bm.verts.new(p + (n * math.cos(2 * math.pi * k / seg) + b * math.sin(2 * math.pi * k / seg)) * r) for k in range(seg)])
    for a, b in zip(ringe, ringe[1:]):
        for k in range(seg):
            bm.faces.new((a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]))
    bm.faces.new(list(reversed(ringe[0])))
    bm.faces.new(ringe[-1])
    return fertig(bm, mat, **kw)


def kugel(mat, r, x, y, z, sy=1.0, seg=14, ringe=8, **kw):
    """Kugel (Mitte x, y, z), sy staucht die Höhe."""
    prof = [(r * math.sin(math.pi * i / ringe), -r * sy * math.cos(math.pi * i / ringe)) for i in range(ringe + 1)]
    return dreh(mat, prof, x, y, z, seg, scharf=80, **kw)


def rolle(mat, r, laenge, x, y, z, achse='x', windungen=3, seg=20):
    """Aufgerollte Matratze: Walze mit weichen Enden und sichtbaren Lagen an den Stirnseiten. Mitte x, y, z."""
    bm = bmesh.new()
    halb, d = laenge / 2, r / windungen
    prof = [(0, -halb + 0.012)]
    for i in range(windungen):                                  # jede Lage eine kleine Wulst
        prof += [(max(0.004, i * d + d * 0.1), -halb + 0.012), (i * d + d * 0.5, -halb), (i * d + d * 0.9, -halb + 0.012)]
    prof += [(r, -halb + 0.03)]
    ringe = []
    for rr, h in prof + [(a, -b) for a, b in reversed(prof)]:
        p = [(h, 0, 0)] if rr < 1e-5 else [(h, rr * math.cos(2 * math.pi * i / seg), rr * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
        ringe.append([bm.verts.new((x + a, y + b, z + c) if achse == 'x' else (x - c, y + b, z + a)) for a, b, c in p])
    for a, b in zip(ringe, ringe[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            e = list(dict.fromkeys([a[i % len(a)], a[j % len(a)], b[j % len(b)], b[i % len(b)]]))
            if len(e) > 2:
                bm.faces.new(e)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return fertig(bm, mat, scharf=60)


def flaeche(mat, x1, z1, x2, z2, y, laengs='x', unten=False, **kw):
    """Waagrechte Fläche (Boden); unten = zeigt nach unten (Decke)."""
    bm = bmesh.new()
    lage = bm.loops.layers.uv.new('bild')
    kk = MAT[mat]['kachel']
    e = [(x1, y, z2), (x2, y, z2), (x2, y, z1), (x1, y, z1)]
    if unten:
        e.reverse()
    f = bm.faces.new([bm.verts.new(p) for p in e])
    for l in f.loops:
        c = l.vert.co
        l[lage].uv = (c.x / kk, c.z / kk) if laengs == 'x' else (c.z / kk, c.x / kk)
    return fertig(bm, mat, uv='fertig', **kw)


def laeufer(mat, x1, z1, x2, z2, y=0.0, dicke=0.008, kachel_laengs=0.6):
    """Teppichläufer entlang x: das Bild geht quer genau einmal über die Breite, Ränder leicht abgeschrägt."""
    bm = bmesh.new()
    lage = bm.loops.layers.uv.new('bild')
    q = [(z1, 0), (z1 + 0.006, dicke), (z2 - 0.006, dicke), (z2, 0)]
    n = max(1, int((x2 - x1) / 1.5))
    reihen = [[bm.verts.new((x1 + (x2 - x1) * i / n, y + h, z)) for z, h in q] for i in range(n + 1)]
    for a, b in zip(reihen, reihen[1:]):
        for i in range(3):
            f = bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
            for l in f.loops:
                l[lage].uv = (l.vert.co.x / kachel_laengs, 1 - (l.vert.co.z - z1) / (z2 - z1))
    return fertig(bm, mat, uv='fertig')


def vorhang(mat, x1, x2, y1, y2, z, tiefe=0.03, falten=4, gerafft=0.0, zu=0, ebene='x'):
    """Vorhang mit Falten in der Ebene x (an der Nord-/Südwand) oder 'z' (dann sind x1, x2 z-Werte und z der x-Wert).
    gerafft 0 … 0.7 = etwas unter halber Höhe zusammengebunden; zu = −1 zur kleineren, +1 zur größeren Kante, 0 zur Mitte.
    Das Material braucht doppel=True; einseitige Stoffe bekommen dafür von selbst eine beidseitige Fassung."""
    if not MAT[mat]['doppel']:
        MAT.setdefault(mat + '_beids', {**MAT[mat], 'doppel': True}); mat += '_beids'
    bm = bmesh.new()
    nu, nv = falten * 8, 12 if gerafft else 4
    gitter = []
    for j in range(nv + 1):
        v = j / nv
        eng = gerafft * math.exp(-((v - 0.38) / 0.18) ** 2) if gerafft else 0
        reihe = []
        for i in range(nu + 1):
            u = i / nu
            anker = {-1: 0.0, 0: 0.5, 1: 1.0}[zu]
            uu = anker + (u - anker) * (1 - eng)
            t = tiefe * (0.75 + 0.25 * math.sin(u * 9 + 1)) * (1 - 0.35 * eng)
            a, c = x1 + (x2 - x1) * uu, z + t * 0.5 * math.sin(u * falten * 2 * math.pi)
            reihe.append(bm.verts.new((a, y1 + (y2 - y1) * v, c) if ebene == 'x' else (c, y1 + (y2 - y1) * v, a)))
        gitter.append(reihe)
    for a, b in zip(gitter, gitter[1:]):
        for i in range(nu):
            bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]) if ebene == 'x' else (a[i + 1], a[i], b[i], b[i + 1]))
    if ebene == 'x' and z > 1.7:                             # Südwand: Vorderseite (bekommt das Licht) zum Raum, nicht zum Fenster
        bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    return fertig(bm, mat, scharf=85)


def rahmen(mat, x1, y1, x2, y2, z_innen, z_aussen, breit=0.05, rund=0.07, ebene='x'):
    """Rahmen mit gerundeter Öffnung (Fenster, Spiegel, Bild). Außenmaß x1 … x2, y1 … y2; z_innen = Vorderkante im Raum,
    z_aussen = hintere Kante (Laibung). ebene 'z': x1, x2 sind z-Werte, z_* sind x-Werte."""
    ia, ib, ja, jb = x1 + breit, x2 - breit, y1 + breit, y2 - breit
    innen, aussen = [], []
    for cx, cy, w0, ex, ey in ((ib - rund, jb - rund, 0, x2, y2), (ia + rund, jb - rund, 90, x1, y2),
                               (ia + rund, ja + rund, 180, x1, y1), (ib - rund, ja + rund, 270, x2, y1)):
        for k in range(7):
            w = math.radians(w0 + 15 * k)
            a, b = cx + rund * math.cos(w), cy + rund * math.sin(w)
            innen.append((a, b))
            seitlich = (k < 3) == (w0 in (0, 180))               # zuerst auf die senkrechte, dann auf die waagrechte Kante (oder umgekehrt)
            aussen.append((ex, ey) if k == 3 else (ex, b) if seitlich else (a, ey))
    s = 1 if z_aussen > z_innen else -1
    f = 0.008
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    bm = bmesh.new()

    def ring(pkt, z, einw=0.0):
        out = []
        for a, b in pkt:
            a2, b2 = a + (einw if a < mx else -einw), b + (einw if b < my else -einw)
            out.append(bm.verts.new((a2, b2, z) if ebene == 'x' else (z, b2, a2)))
        return out
    R = [ring(aussen, z_aussen), ring(aussen, z_innen + s * f), ring(aussen, z_innen, f), ring(innen, z_innen, -f), ring(innen, z_innen + s * f), ring(innen, z_aussen)]
    n = len(innen)
    for a, b in zip(R, R[1:]):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()                                          # die Vorderseite (bei z_innen) muss in den Raum zeigen
    ax = 2 if ebene == 'x' else 0
    if sum(g.normal[ax] * g.calc_area() for g in bm.faces if abs(g.normal[ax]) > 0.9) * -s < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return fertig(bm, mat, scharf=50)


# ------------------------------------------------------------------ Licht (nur fürs Backen)
HIMMEL = (0.80, 0.90, 1.0)
WARM = (1.0, 0.86, 0.66)


def flaechenlicht(x, y, z, breit, hoch, richtung, watt, farbe):
    """Unsichtbare leuchtende Fläche; richtung = wohin sie scheint (App-Koordinaten)."""
    li = bpy.data.lights.new('licht', 'AREA')
    li.shape = 'RECTANGLE'; li.size = breit; li.size_y = hoch; li.energy = watt; li.color = farbe
    ob = bpy.data.objects.new('licht', li)
    ob.location = P(x, y, z)
    ob.rotation_euler = P(*richtung).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.collection.objects.link(ob)
    return ob


def sonne(richtung=(-0.45, -0.62, -0.64), staerke=7.0, farbe=(1.0, 0.90, 0.74)):
    """Sonne von Süden: scheint durch die Südfenster (richtung = wohin das Licht läuft, App-Koordinaten)."""
    li = bpy.data.lights.new('sonne', 'SUN')
    li.energy = staerke; li.color = farbe; li.angle = math.radians(1.2)
    ob = bpy.data.objects.new('sonne', li)
    ob.rotation_euler = P(*richtung).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.collection.objects.link(ob)


# ------------------------------------------------------------------ Wagenteile
def fenster(seite, a, b, y1, y2, mat='kunststoff', brett='kunststoff', klappe=True, licht=1.0):
    """Fenster in der Nord- ('N', z = 0) oder Südwand ('S', z = 3,4): Rahmen mit runden Ecken, Fensterbrett, Oberlicht.
    Das Wandloch muss genau a … b, y1 … y2 sein. Bringt sein Tageslicht fürs Backen selbst mit."""
    s, z0 = (1, 0.0) if seite == 'N' else (-1, Z2)
    e = 0.015
    rahmen(mat, a - e, y1 - e, b + e, y2 + e, z0 + s * 0.035, z0 - s * 0.10, breit=0.055 + e, rund=0.07)
    rahmen('gummi', a + 0.045, y1 + 0.045, b - 0.045, y2 - 0.045, z0 - s * 0.045, z0 - s * 0.07, breit=0.018, rund=0.06)
    if klappe:                                                   # Oberlicht: Querholm und zwei Griffe
        yk = y2 - 0.30
        kiste(mat, a + 0.05, yk - 0.018, z0 - s * 0.055, b - 0.05, yk + 0.018, z0 + s * 0.012, r=0.006)
        for x in (a + (b - a) * 0.3, a + (b - a) * 0.7):
            kiste('alu', x - 0.035, yk + 0.02, z0 - s * 0.01, x + 0.035, yk + 0.036, z0 + s * 0.02, r=0.005)
    kiste(brett, a - 0.05, y1 - 0.03, z0 - s * 0.01, b + 0.05, y1 + 0.004, z0 + s * 0.12, r=0.012, seg=2)
    flaechenlicht((a + b) / 2, (y1 + y2) / 2, z0 - s * 0.11, (b - a) - 0.12, (y2 - y1) - 0.12, (0, -0.12, s), 42 * (b - a) * (y2 - y1) * licht, HIMMEL)


def lampe(x, z, l=0.6, b=0.14, watt=9.0):
    """Deckenleuchte: flaches Gehäuse mit leuchtender, gewölbter Abdeckung."""
    kiste('kunststoff', x - l / 2 - 0.025, H - 0.03, z - b / 2 - 0.025, x + l / 2 + 0.025, H + 0.002, z + b / 2 + 0.025, r=0.012, seg=2)
    polster('leuchte', x - l / 2, H - 0.05, z - b / 2, x + l / 2, H - 0.012, z + b / 2, r=0.018, wulst=0.0, fein=2)
    flaechenlicht(x, H - 0.06, z, l, b, (0, -1, 0), watt, WARM)


def wand_x(z1, z2, x1, x2, loecher=(), oben='wand', unten='holz', hoehe=0.9, leiste='alu', sockel=True, innen=None, h=H):
    """Wand entlang x von z1 bis z2 (Dicke) mit Löchern [(a, b, y1, y2) …]; bis `hoehe` Material `unten` (None = keins),
    darüber `oben`. innen: +1 / −1 / 0 = Seite (Süd/Nord/beide) mit Zierleiste und Fußleiste; None = keine."""
    _wand(0, z1, z2, x1, x2, loecher, oben, unten, hoehe, leiste, sockel, innen, h)


def wand_z(x1, x2, z1, z2, loecher=(), oben='wand', unten='holz', hoehe=0.9, leiste='alu', sockel=True, innen=None, h=H):
    """Wand entlang z von x1 bis x2 (Dicke); Löcher [(za, zb, y1, y2) …]; innen: +1 = Ostseite, −1 = Westseite, 0 = beide."""
    _wand(2, x1, x2, z1, z2, loecher, oben, unten, hoehe, leiste, sockel, innen, h)


def _wand(achse, d1, d2, a1, a2, loecher, oben, unten, hoehe, leiste, sockel, innen, h):
    d1, d2 = sorted((d1, d2))

    def k(mat, a, b, ya, yb, da=d1, db=d2, r=0.0):
        if b - a < 0.004 or yb - ya < 0.004:
            return
        if achse == 0:
            kiste(mat, a, ya, da, b, yb, db, r=r)
        else:
            kiste(mat, da, ya, a, db, yb, b, r=r)

    def stueck(a, b, ya, yb):
        if unten and ya < hoehe:
            k(unten, a, b, ya, min(yb, hoehe))
        k(oben, a, b, max(ya, hoehe) if unten else ya, yb)
    seiten = [] if innen is None else ([1, -1] if innen == 0 else [innen])
    x, frei = a1, []                                            # frei: (a, b, Fußleiste möglich, Zierleiste möglich)
    for la, lb, ya, yb in sorted(loecher):
        stueck(x, la, 0, h); frei.append((x, la, True, True))
        stueck(la, lb, 0, ya); stueck(la, lb, yb, h)
        frei.append((la, lb, ya > 0.1, ya >= hoehe))
        x = lb
    stueck(x, a2, 0, h); frei.append((x, a2, True, True))
    for i, (mat, ya, yb, dick) in ((2, ('dunkel', 0, 0.07, 0.012)), (3, (leiste, hoehe - 0.012, hoehe + 0.012, 0.009))):
        if (i == 2 and not sockel) or (i == 3 and not (leiste and unten)):
            continue
        lauf = []
        for f in frei:
            if f[1] - f[0] < 1e-6:
                continue
            if f[i]:
                if lauf and abs(lauf[-1][1] - f[0]) < 1e-6:
                    lauf[-1][1] = f[1]
                else:
                    lauf.append([f[0], f[1]])
        for a, b in lauf:
            for s in seiten:
                w = d2 if s > 0 else d1
                k(mat, a, b, ya, yb, *sorted((w - s * 0.002, w + s * dick)), r=0.004)


def uebergang(x1, x2, z1=1.2, z2=2.2, h=2.1):
    """Faltenbalg zwischen zwei Wagen: echte Falten an Wänden und Decke, Blech am Boden."""
    n = 9
    for i in range(n):
        a, b = x1 + (x2 - x1) * i / n, x1 + (x2 - x1) * (i + 1) / n
        kiste('balg', a + 0.006, 0, z1 - 0.06, b - 0.006, h + 0.05, z1 - 0.002, r=0.025, seg=2)
        kiste('balg', a + 0.006, 0, z2 + 0.002, b - 0.006, h + 0.05, z2 + 0.06, r=0.025, seg=2)
        kiste('balg', a + 0.006, h, z1 - 0.06, b - 0.006, h + 0.07, z2 + 0.06, r=0.025, seg=2)
    kiste('gummi', x1, 0, z1 - 0.08, x2, h + 0.1, z1 - 0.05, r=0)
    kiste('gummi', x1, 0, z2 + 0.05, x2, h + 0.1, z2 + 0.08, r=0)
    kiste('gummi', x1, h + 0.055, z1 - 0.08, x2, h + 0.1, z2 + 0.08, r=0)
    m = (x1 + x2) / 2
    kiste('gummi', x1, -0.03, z1 - 0.06, x2, 0.0, z2 + 0.06, r=0)
    kiste('stahl', x1 - 0.02, -0.02, z1, m + 0.04, 0.006, z2, r=0.004)
    kiste('stahl', m + 0.05, -0.02, z1, x2 + 0.02, 0.004, z2, r=0.004)
    flaechenlicht(m, h - 0.05, (z1 + z2) / 2, 0.5, 0.6, (0, -1, 0), 4.0, WARM)


def aussentuer(xm, seite, mat='tuer', griff='alu', scheibe=True, b=0.9, h=2.05):
    """Geschlossene Außentür in der Nord-/Südwand: Blatt mit Sicke, helle Scheibe (kein Wandloch nötig), Griff."""
    s, z0 = (1, 0.0) if seite == 'N' else (-1, Z2)
    for x1, y1, x2, y2 in ((xm - b / 2 - 0.05, 0, xm - b / 2, h), (xm + b / 2, 0, xm + b / 2 + 0.05, h), (xm - b / 2 - 0.05, h, xm + b / 2 + 0.05, h + 0.05)):
        kiste('alu', x1, y1, z0, x2, y2, z0 + s * 0.06, r=0.01)
    kiste(mat, xm - b / 2, 0, z0, xm + b / 2, h, z0 + s * 0.045, r=0.006)
    kiste(mat, xm - b / 2 + 0.12, 0.2, z0 + s * 0.03, xm + b / 2 - 0.12, 0.85, z0 + s * 0.058, r=0.014, seg=2)
    if scheibe:
        rahmen('gummi', xm - 0.27, 1.12, xm + 0.27, 1.85, z0 + s * 0.058, z0 + s * 0.03, breit=0.03, rund=0.07)
        kiste('scheibe_hell', xm - 0.245, 1.145, z0 + s * 0.04, xm + 0.245, 1.825, z0 + s * 0.048, r=0)
        flaechenlicht(xm, 1.48, z0 + s * 0.07, 0.4, 0.6, (0, -0.1, s), 9, HIMMEL)
    gx = xm + b / 2 - 0.09
    rohr(griff, [(gx, 0.94, z0 + s * 0.045), (gx, 0.94, z0 + s * 0.085), (gx - 0.12, 0.94, z0 + s * 0.085)], 0.011, rund=0.02)
    kiste(griff, gx - 0.03, 0.86, z0 + s * 0.04, gx + 0.03, 1.02, z0 + s * 0.052, r=0.005)


def feuerloescher(x, z, y=0.5, ry=0):
    """Feuerlöscher, Mitte (x, z), Fuß auf y, 52 cm hoch; ry = Grad (0: Griff nach Süden, Schlauch nach Osten)."""
    for o in [dreh('rot', [(0.055, 0), (0.07, 0.012), (0.07, 0.34), (0.062, 0.385), (0.035, 0.42), (0.02, 0.43)], x, y, z, 18, scharf=50),
              zylinder('dunkel', 0.02, 0.05, x, y + 0.43, z, 10),
              kiste('dunkel', x - 0.012, y + 0.475, z - 0.02, x + 0.012, y + 0.49, z + 0.075, r=0.004),
              kiste('rot', x - 0.01, y + 0.5, z - 0.02, x + 0.01, y + 0.515, z + 0.085, r=0.004),
              dreh('weiss', [(0.0705, 0.12), (0.0712, 0.122), (0.0712, 0.26), (0.0705, 0.262)], x, y, z, 18),
              rohr('gummi', [(x + 0.02, y + 0.45, z), (x + 0.075, y + 0.43, z), (x + 0.085, y + 0.2, z), (x + 0.075, y + 0.08, z)], 0.009, rund=0.05)]:
        drehe(o, (x, y, z), 'y', ry)


def muelleimer(x, z, r=0.15, h=0.55, mat='stahl'):
    dreh(mat, [(r * 0.86, 0), (r * 0.9, 0.01), (r, h - 0.03), (r, h - 0.01)], x, 0, z, 20)
    dreh('dunkel', [(r * 1.02, h - 0.03), (r * 1.04, h - 0.015), (r * 1.02, h), (r * 0.75, h + 0.035), (r * 0.3, h + 0.045), (0, h + 0.046)], x, 0, z, 20, scharf=60)


def person(x, z, ry=0, sitz=None):
    """Schattengeber für einen Menschen (wird NICHT ausgegeben – die Figur baut die App). ry in Radiant wie in three.js;
    sitz = Sitzhöhe, None = steht."""
    fx, fz = math.sin(ry), math.cos(ry)
    o = (sitz if sitz is not None else 0.85) + 0.02
    dreh('proxy', [(0.12, 0), (0.17, 0.05), (0.19, 0.4), (0.07, 0.56)], x, o, z, 10, liste=PROXYS)
    kugel('proxy', 0.12, x, o + 0.72, z, liste=PROXYS, seg=8, ringe=6)
    for s in (-0.09, 0.09):
        hx, hz = x + fz * s, z - fx * s
        if sitz is None:
            rohr('proxy', [(hx, 0.02, hz), (hx, 0.9, hz)], 0.07, liste=PROXYS)
        else:
            kx, kz = hx + fx * 0.42, hz + fz * 0.42
            rohr('proxy', [(hx, sitz + 0.07, hz), (kx, sitz + 0.07, kz), (kx, 0.02, kz)], 0.065, liste=PROXYS)


# ------------------------------------------------------------------ Kleinkram, der in mehreren Wagen steht
def teeglas(x, y, z, ry=0):
    """Teeglas im Metallhalter (подстака́нник), Fuß auf y, 12 cm hoch; Henkel zeigt bei ry = 0 nach Osten."""
    for o in [dreh('chrom', [(0.036, 0), (0.038, 0.006), (0.03, 0.014), (0.033, 0.02), (0.034, 0.07), (0.036, 0.074)], x, y, z, 18),
              dreh('tee', [(0.029, 0.07), (0.0305, 0.072), (0.0312, 0.098), (0.0, 0.098)], x, y, z, 16),
              dreh('glas', [(0.0312, 0.098), (0.0322, 0.1), (0.0325, 0.122), (0.0305, 0.123), (0.0302, 0.1)], x, y, z, 16),
              rohr('chrom', [(x + 0.032, y + 0.066, z), (x + 0.066, y + 0.066, z), (x + 0.062, y + 0.024, z), (x + 0.032, y + 0.022, z)], 0.0042, seg=6, rund=0.02)]:
        drehe(o, (x, y, z), 'y', ry)


def wasserglas(x, y, z, r=0.032, h=0.1):
    dreh('glas', [(r * 0.8, 0), (r * 0.84, 0.004), (r, h), (r * 0.93, h), (r * 0.78, 0.012), (0, 0.012)], x, y, z, 14)


def flasche(x, y, z, mat='glas_gruen', r=0.036, h=0.24, etikett='weiss', kappe='rot'):
    dreh(mat, [(r * 0.9, 0), (r, 0.006), (r, h * 0.55), (r * 0.85, h * 0.66), (r * 0.36, h * 0.8), (r * 0.34, h * 0.94)], x, y, z, 14, scharf=50)
    dreh(kappe, [(r * 0.4, h * 0.93), (r * 0.4, h), (0, h)], x, y, z, 10)
    if etikett:
        dreh(etikett, [(r * 1.01, h * 0.16), (r * 1.015, h * 0.165), (r * 1.015, h * 0.46), (r * 1.01, h * 0.465)], x, y, z, 14)


def teller(x, y, z, r=0.1):
    dreh('porzellan', [(r * 0.55, 0), (r * 0.6, 0.003), (r, 0.014), (r * 0.985, 0.017), (r * 0.62, 0.007), (0, 0.006)], x, y, z, 24, scharf=60)


def koffer(x, y, z, b=0.5, h=0.64, t=0.21, mat='koffer', ry=0):
    """Rollkoffer: gerundete Schale mit Rillen, Griff, Rollen; Mitte x/z, Fuß auf y; Breite entlang x."""
    obs = [polster(mat, x - b / 2, y + 0.04, z - t / 2, x + b / 2, y + h, z + t / 2, r=0.045, wulst=0.004, rippen=6, achse='x', tief=0.006),
           kiste('dunkel', x - b / 2 - 0.006, y + 0.05, z - 0.006, x + b / 2 + 0.006, y + h + 0.006, z + 0.006, r=0.002),
           rohr('dunkel', [(x - 0.09, y + h - 0.01, z), (x - 0.09, y + h + 0.035, z), (x + 0.09, y + h + 0.035, z), (x + 0.09, y + h - 0.01, z)], 0.009, rund=0.02)]
    for dx in (-b / 2 + 0.06, b / 2 - 0.06):
        for dz in (-t / 2 + 0.04, t / 2 - 0.04):
            obs.append(rohr('gummi', [(x + dx - 0.012, y + 0.024, z + dz), (x + dx + 0.012, y + 0.024, z + dz)], 0.024, seg=12))
            obs.append(kiste('dunkel', x + dx - 0.02, y + 0.03, z + dz - 0.02, x + dx + 0.02, y + 0.06, z + dz + 0.02, r=0.004))
    for o in obs:
        drehe(o, (x, y, z), 'y', ry)


def tasche(x, y, z, b=0.42, h=0.26, t=0.22, mat='tasche_braun', ry=0):
    """Reisetasche mit zwei Henkeln, Mitte x/z, Fuß auf y; Breite entlang x."""
    obs = [polster(mat, x - b / 2, y, z - t / 2, x + b / 2, y + h, z + t / 2, r=0.06, wulst=0.015),
           kiste('dunkel', x - b / 2 + 0.05, y + h + 0.002, z - 0.008, x + b / 2 - 0.05, y + h + 0.016, z + 0.008, r=0.003)]
    for dz in (-t * 0.32, t * 0.32):
        obs.append(rohr('dunkel', [(x - b * 0.2, y + h * 0.75, z + dz * 1.5), (x - b * 0.17, y + h + 0.06, z + dz * 0.7), (x + b * 0.17, y + h + 0.06, z + dz * 0.7), (x + b * 0.2, y + h * 0.75, z + dz * 1.5)], 0.008, seg=6, rund=0.05))
    for o in obs:
        drehe(o, (x, y, z), 'y', ry)


def rucksack(x, y, z, b=0.3, h=0.42, t=0.18, mat='rucksack_blau', ry=0):
    """Rucksack, Mitte x/z, Fuß auf y; Vortasche zeigt bei ry = 0 nach Süden."""
    for o in [polster(mat, x - b / 2, y, z - t / 2, x + b / 2, y + h, z + t / 2, r=0.07, wulst=0.01),
              polster(mat, x - b * 0.38, y + 0.04, z + t / 2 - 0.02, x + b * 0.38, y + h * 0.5, z + t / 2 + 0.05, r=0.03, wulst=0.006),
              kiste('dunkel', x - b * 0.3, y + h * 0.44, z + t / 2 + 0.045, x + b * 0.3, y + h * 0.455, z + t / 2 + 0.056, r=0.003),
              rohr('dunkel', [(x - 0.04, y + h - 0.02, z - t * 0.2), (x - 0.03, y + h + 0.04, z - t * 0.2), (x + 0.03, y + h + 0.04, z - t * 0.2), (x + 0.04, y + h - 0.02, z - t * 0.2)], 0.007, seg=6, rund=0.02)]:
        drehe(o, (x, y, z), 'y', ry)


def buch(x, y, z, b=0.13, t=0.19, d=0.025, mat='buch_blau', ry=0):
    """Geschlossenes Buch, liegt flach, Mitte x/z, unten auf y."""
    for o in [kiste('papier', x - b / 2 + 0.003, y + 0.003, z - t / 2 + 0.004, x + b / 2 - 0.004, y + d - 0.003, z + t / 2 - 0.004, r=0),
              kiste(mat, x - b / 2, y, z - t / 2, x + b / 2, y + 0.003, z + t / 2, r=0.001),
              kiste(mat, x - b / 2, y + d - 0.003, z - t / 2, x + b / 2, y + d, z + t / 2, r=0.001),
              kiste(mat, x - b / 2 - 0.002, y, z - t / 2, x - b / 2 + 0.003, y + d, z + t / 2, r=0.001)]:
        drehe(o, (x, y, z), 'y', ry)


def zeitung(x, y, z, b=0.2, t=0.28, ry=0):
    """Gefaltete Zeitung, liegt flach; das Bild geht genau einmal über die Fläche."""
    bm = bmesh.new()
    lage = bm.loops.layers.uv.new('bild')
    d = 0.012

    def V(a, h, c):
        return bm.verts.new((x + a * b / 2, y + h, z + c * t / 2))
    o = [V(-1, d, 1), V(1, d * 0.8, 1), V(1, d * 0.8, -1), V(-1, d, -1)]
    u = [V(-1, 0, 1), V(1, 0, 1), V(1, 0, -1), V(-1, 0, -1)]
    f = bm.faces.new(o)
    for l, w in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        l[lage].uv = w
    for i in range(4):
        j = (i + 1) % 4
        f = bm.faces.new((u[i], u[j], o[j], o[i]))
        for l in f.loops:
            l[lage].uv = (0.02, 0.02)
    return drehe(fertig(bm, 'zeitung', uv='fertig'), (x, y, z), 'y', ry)
