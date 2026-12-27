"""Werkzeuge nur fürs Wohnzimmer: Bilder von der Maltafel, umwickelte Drehkörper, Schläuche mit wechselnder Dicke, Gruppen drehen."""
import json
import math
from pathlib import Path

import bmesh
from mathutils import Vector

import werkstatt as w
from werkstatt import fertig, kiste

ATLAS = json.loads((Path(__file__).resolve().parent / 'atlas.json').read_text(encoding='utf-8'))
N = ATLAS['groesse']


def uv(feld, u, v):
    """u, v = 0 … 1 im Feld, v von unten."""
    x, y, b, h = ATLAS[feld]
    return (x + 1.5 + u * (b - 3)) / N, 1 - (y + 1.5 + (1 - v) * (h - 3)) / N


def bild(feld, lu, ru, ro, lo, mat='w_bilder', drehung=0):
    """Bild auf ein Viereck: Ecken links unten, rechts unten, rechts oben, links oben – so gesehen, wie man davorsteht."""
    bm = bmesh.new()
    lage = bm.loops.layers.uv.new('bild')
    f = bm.faces.new([bm.verts.new(p) for p in (lu, ru, ro, lo)])
    ecken = [(0, 0), (1, 0), (1, 1), (0, 1)]
    for l, (u, v) in zip(f.loops, ecken[drehung:] + ecken[:drehung]):
        l[lage].uv = uv(feld, u, v)
    return fertig(bm, mat, uv='fertig')


def bild_wand(feld, wand, a, y, breit, hoch, d, rahmen='messing', rand=0.045):
    """Gerahmtes Bild an der Wand; wand N/O/S/W, a = Mitte entlang der Wand, y = Mitte, d = Lage der Wandfläche (x oder z)."""
    b, h = breit / 2, hoch / 2
    t, s = 0.03, {'N': 1, 'S': -1, 'W': 1, 'O': -1}[wand]

    def k(mat, a1, a2, y1, y2, t1, t2, r):
        if wand in 'NS':
            kiste(mat, a1, y1, d + s * t1, a2, y2, d + s * t2, r=r)
        else:
            kiste(mat, d + s * t1, y1, a1, d + s * t2, y2, a2, r=r)
    k(rahmen, a - b - rand, a + b + rand, y + h, y + h + rand, 0, t, 0.006)
    k(rahmen, a - b - rand, a + b + rand, y - h - rand, y - h, 0, t, 0.006)
    k(rahmen, a - b - rand, a - b, y - h, y + h, 0, t, 0.006)
    k(rahmen, a + b, a + b + rand, y - h, y + h, 0, t, 0.006)
    q = d + s * 0.014
    P = {'N': lambda u, v: (a + u, y + v, q), 'S': lambda u, v: (a - u, y + v, q),
         'W': lambda u, v: (q, y + v, a - u), 'O': lambda u, v: (q, y + v, a + u)}[wand]
    bild(feld, P(-b, -h), P(b, -h), P(b, h), P(-b, h))


def dreh_bild(feld, profil, x, y, z, seg=20, blick=0.0, mat='w_glasur'):
    """Drehkörper (profil wie dreh()), das Feld läuft einmal herum; Bildmitte zeigt nach Süden, blick = Grad (90 = Osten)."""
    bm = bmesh.new()
    lage = bm.loops.layers.uv.new('bild')
    h0, h1 = profil[0][1], profil[-1][1]
    ringe = []
    for r, h in profil:
        ringe.append([bm.verts.new((x + max(r, 0.0004) * math.sin(2 * math.pi * (i / seg - 0.5) + math.radians(blick)), y + h,
                                    z + max(r, 0.0004) * math.cos(2 * math.pi * (i / seg - 0.5) + math.radians(blick)))) for i in range(seg)])
    for (a, b, pa, pb) in zip(ringe, ringe[1:], profil, profil[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            f = bm.faces.new((a[i], a[j], b[j], b[i]))
            for l, (u, h) in zip(f.loops, ((i, pa[1]), (i + 1, pa[1]), (i + 1, pb[1]), (i, pb[1]))):
                l[lage].uv = uv(feld, u / seg, (h - h0) / (h1 - h0))
    return fertig(bm, mat, uv='fertig', scharf=60)


def schlauch(mat, punkte, seg=12, flach=1.0, **kw):
    """Weicher Schlauch durch [(x, y, z, r) …]; flach staucht die Höhe des Querschnitts."""
    bm = bmesh.new()
    ringe, vor = [], None
    pts = [Vector(p[:3]) for p in punkte]
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        seite = t.cross(Vector((0, 1, 0))).normalized() if abs(t.y) < 0.95 else Vector((1, 0, 0))
        if vor is not None:                                      # springt der Querschnitt (fast senkrechter Verlauf), den vorigen mitführen
            mit = vor - t * vor.dot(t)
            if mit.length > 0.1 and seite.dot(mit.normalized()) < 0.5:
                seite = mit.normalized()
        vor = seite
        hoch = seite.cross(t).normalized()
        r = punkte[i][3]
        ringe.append([bm.verts.new(p + seite * math.cos(2 * math.pi * k / seg) * r + hoch * math.sin(2 * math.pi * k / seg) * r * flach) for k in range(seg)])
    for a, b in zip(ringe, ringe[1:]):
        for k in range(seg):
            bm.faces.new((a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]))
    bm.faces.new(ringe[0]); bm.faces.new(ringe[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return fertig(bm, mat, scharf=80, **kw)


class gruppe:
    """with gruppe((x, y, z), grad): alles darin Gebaute wird danach um den Punkt gedreht (Drehsinn wie in three.js)."""

    def __init__(self, mitte, grad, achse='y'):
        self.mitte, self.grad, self.achse = mitte, grad, achse

    def __enter__(self):
        self.n = [len(q) for q in (w.TEILE, w.LEUCHTEN, w.PROXYS)]

    def __exit__(self, *_):
        for q, n in zip((w.TEILE, w.LEUCHTEN, w.PROXYS), self.n):
            for o in q[n:]:
                w.drehe(o, self.mitte, self.achse, self.grad)


def blatt(x, y, z, richtung, laenge, breit, hebung=0.5, bogen=0.6, mat='w_blatt', teile=4):
    """Gebogenes Blatt vom Punkt aus; richtung = Grad (0 Süden, 90 Osten), hebung = Anstieg am Ansatz."""
    bm = bmesh.new()
    a = math.radians(richtung)
    vor, quer = Vector((math.sin(a), 0, math.cos(a))), Vector((math.cos(a), 0, -math.sin(a)))
    reihen = []
    for i in range(teile + 1):
        t = i / teile
        p = Vector((x, y, z)) + vor * laenge * t + Vector((0, laenge * (hebung * t - bogen * t * t), 0))
        b = breit * math.sin(math.pi * min(1, 0.12 + 0.88 * t)) / 2 + 0.001
        reihen.append([bm.verts.new(p - quer * b), bm.verts.new(p - Vector((0, b * 0.25, 0))), bm.verts.new(p + quer * b)])
    for p, q in zip(reihen, reihen[1:]):
        for k in (0, 1):
            bm.faces.new((p[k], q[k], q[k + 1], p[k + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return fertig(bm, mat, scharf=80)
