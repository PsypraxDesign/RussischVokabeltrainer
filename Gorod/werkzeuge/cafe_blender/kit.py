"""Bauhelfer des Cafés: dieselben wie im Wohnzimmer (Bilder von der Maltafel, Schläuche, Blätter, Gruppen) – mit eigener Tafel –
dazu Wände, Tischdecke, Bugholzstuhl, Kuchenstücke."""
import importlib.util
import json
import math
from pathlib import Path

import bmesh
from mathutils import Vector

from werkstatt import dreh, fertig, kiste, rohr

HIER = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('wkit', HIER.parent / 'wohnzimmer_blender' / 'kit.py')
_k = importlib.util.module_from_spec(_s); _s.loader.exec_module(_k)
_k.ATLAS = json.loads((HIER / 'atlas.json').read_text(encoding='utf-8')); _k.N = _k.ATLAS['groesse']
uv, schlauch, gruppe, blatt = _k.uv, _k.schlauch, _k.gruppe, _k.blatt


def bild(*a, mat='c_bilder', **kw):
    return _k.bild(*a, mat=mat, **kw)


def bild_wand(*a, rahmen='c_vert_d', **kw):
    alt = _k.bild
    _k.bild = lambda *x, **y: alt(*x, mat='c_bilder', **y)
    try:
        return _k.bild_wand(*a, rahmen=rahmen, **kw)
    finally:
        _k.bild = alt


def dreh_bild(*a, **kw):
    kw.setdefault('mat', 'c_glasur')
    return _k.dreh_bild(*a, **kw)


X1, X2, Z1, Z2, H = 0.0, 7.2, -6.0, 0.0, 3.1


def wandstueck(mat, wand, a1, a2, y1, y2):
    p = {'N': lambda a, y: (a, y, Z1), 'S': lambda a, y: (a, y, Z2), 'W': lambda a, y: (X1, y, a), 'O': lambda a, y: (X2, y, a)}[wand]
    n = Vector({'N': (0, 0, 1), 'S': (0, 0, -1), 'W': (1, 0, 0), 'O': (-1, 0, 0)}[wand])
    bm = bmesh.new()
    e = [Vector(p(*q)) for q in ((a1, y1), (a2, y1), (a2, y2), (a1, y2))]
    if (e[1] - e[0]).cross(e[2] - e[1]).dot(n) < 0:
        e.reverse()
    bm.faces.new([bm.verts.new(q) for q in e])
    fertig(bm, mat)


def auf(mat, wand, a1, a2, y1, y2, d1, d2, r=0.004, **kw):
    """Quader auf der Wand: d = Abstand von der Wandfläche in den Raum."""
    if wand == 'N':
        return kiste(mat, a1, y1, Z1 + d1, a2, y2, Z1 + d2, r=r, **kw)
    if wand == 'S':
        return kiste(mat, a1, y1, Z2 - d1, a2, y2, Z2 - d2, r=r, **kw)
    if wand == 'W':
        return kiste(mat, X1 + d1, y1, a1, X1 + d2, y2, a2, r=r, **kw)
    return kiste(mat, X2 - d1, y1, a1, X2 - d2, y2, a2, r=r, **kw)


def scheibe(feld, x, y, z, r, mat='c_glasur', seg=28, profil=None):
    """Teller mit Bild von oben: Drehkörper, das Feld liegt darauf wie von oben gesehen. profil = [(Radius, Höhe)] von innen nach außen."""
    profil = profil or [(0.0, 0.007), (0.6, 0.008), (0.68, 0.0105), (0.97, 0.017), (1.0, 0.0165), (0.62, 0.002), (0.56, 0.0)]
    bm = bmesh.new(); lage = bm.loops.layers.uv.new('bild')
    ringe = [[bm.verts.new((x + q * r * math.sin(2 * math.pi * i / seg), y + h, z + q * r * math.cos(2 * math.pi * i / seg))) for i in range(seg)] if q else [bm.verts.new((x, y + h, z))] for q, h in profil]
    for a, b in zip(ringe, ringe[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            bm.faces.new((a[0], b[i], b[j]) if len(a) == 1 else (a[i], b[i], b[j], a[j]))
    for f in bm.faces:
        for l in f.loops:
            c = l.vert.co
            l[lage].uv = uv(feld, 0.5 + (c.x - x) / (2.02 * r), 0.5 - (c.z - z) / (2.02 * r))
    return fertig(bm, mat, uv='fertig', scharf=60)


def tischtuch(x, z, r, y=0.76, tief=0.24, falten=14, borte=True):
    """Runde Tischdecke: flache Platte, weich fallender Rand in Falten, unten gestickte Borte."""
    seg = falten * 6
    bm = bmesh.new(); ringe = []
    stufen = [(0, 0), (r * 0.6, 0), (r - 0.012, 0), (r, -0.006), (r + 0.006, -0.02)] + [(r + 0.008 + 0.012 * t, -0.02 - (tief - 0.07) * t) for t in (0.3, 0.65, 1.0)]
    B = bmesh.new() if borte else None
    lage = B.loops.layers.uv.new('bild') if borte else None

    def ring(q, rr, h, t):
        return [q.verts.new((x + (rr + 0.032 * t * math.cos(falten * 2 * math.pi * i / seg)) * math.sin(2 * math.pi * i / seg), y + h,
                             z + (rr + 0.032 * t * math.cos(falten * 2 * math.pi * i / seg)) * math.cos(2 * math.pi * i / seg))) for i in range(seg)]
    for n, (rr, h) in enumerate(stufen):
        ringe.append([bm.verts.new((x, y, z))] if rr == 0 else ring(bm, rr, h, max(0, (n - 4) / 3 * 0.8)))
    for a, b in zip(ringe, ringe[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            bm.faces.new((a[0], b[i], b[j]) if len(a) == 1 else (a[i], b[i], b[j], a[j]))
    if borte:
        o, u = ring(B, stufen[-1][0], stufen[-1][1], 0.8), ring(B, stufen[-1][0] + 0.004, -tief, 1.0)
        n = 3
        for i in range(seg):
            j = (i + 1) % seg
            f = B.faces.new((o[i], u[i], u[j], o[j]))
            a, e = (i * n / seg) % 1, ((i * n / seg) % 1) + n / seg
            for l, (p, q) in zip(f.loops, ((a, 1), (a, 0), (e, 0), (e, 1))):
                l[lage].uv = uv('spitze', min(p, 1), q)
        fertig(B, 'c_borte', uv='fertig', scharf=80)
    return fertig(bm, 'c_tuch', scharf=70)


def stuhl(x, z, grad):
    """Bugholzstuhl; bei grad = 0 blickt man nach Süden (Lehne im Norden)."""
    S = 'c_stuhl'
    with gruppe((x, 0, z), grad):
        dreh(S, [(0.19, 0), (0.205, 0.012), (0.205, 0.028), (0.195, 0.036), (0.15, 0.03), (0, 0.027)], x, 0.445, z, 24)
        for sx in (-1, 1):
            rohr(S, [(x + sx * 0.13, 0.45, z + 0.12), (x + sx * 0.155, 0.22, z + 0.15), (x + sx * 0.18, 0.0, z + 0.185)], 0.015, seg=6)
        ring = [(x + 0.145 * math.sin(a), 0.24, z + 0.145 * math.cos(a)) for a in [i * math.pi / 7 for i in range(15)]]
        rohr(S, ring, 0.009, seg=4)
        # Hinterbeine und Lehne aus einem Stück, innen ein zweiter Bogen
        def bogen(b, oben, unten_z, fuss):
            p = [(x - b, 0.45, z + unten_z)] + [(x - b * math.cos(a) * 1.0, oben - 0.2 + 0.2 * math.sin(a), z - 0.235 - 0.02 * math.sin(a)) for a in [i * math.pi / 7 for i in range(8)]] + [(x + b, 0.45, z + unten_z)]
            return [(x - fuss, 0, z - 0.21), *p, (x + fuss, 0, z - 0.21)] if fuss else p
        rohr(S, bogen(0.175, 0.95, -0.165, 0.19), 0.0145, seg=6)
        rohr(S, bogen(0.105, 0.84, -0.17, 0), 0.0105, seg=5)


def keil(mat, r, grad, y1, y2, x, z, dreh_grad=0, seg=6, r1=0.0, **kw):
    """Kuchenstück: Spitze bei (x, z), öffnet sich bei dreh_grad = 0 nach Süden."""
    bm = bmesh.new()
    a0 = math.radians(dreh_grad - grad / 2)
    pts = [(x + r1 * math.sin(math.radians(dreh_grad)), z + r1 * math.cos(math.radians(dreh_grad)))] + [(x + r * math.sin(a0 + math.radians(grad) * i / seg), z + r * math.cos(a0 + math.radians(grad) * i / seg)) for i in range(seg + 1)]
    u, o = [bm.verts.new((px, y1, pz)) for px, pz in pts], [bm.verts.new((px, y2, pz)) for px, pz in pts]
    bm.faces.new(u); bm.faces.new(o)
    for i in range(len(pts)):
        j = (i + 1) % len(pts)
        bm.faces.new((u[i], u[j], o[j], o[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return fertig(bm, mat, scharf=35, **kw)
