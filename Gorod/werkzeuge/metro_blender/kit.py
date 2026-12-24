"""Bauhelfer der Metro: Gewölbeschalen, Rippen, Bogenwände (alles in App-Koordinaten, Gleis entlang x)."""
import math

import bmesh
from mathutils import Vector

from werkstatt import fertig


def bogen(z1, z2, y0, y1, n=18):
    """Halbellipse von (z1, y0) nach (z2, y0) mit Scheitel y1: Punkte [(z, y)]."""
    m, r = (z1 + z2) / 2, (z2 - z1) / 2
    return [(m - r * math.cos(math.pi * i / n), y0 + (y1 - y0) * math.sin(math.pi * i / n)) for i in range(n + 1)]


def _innen(pts, d):
    """Profil um d zur Raummitte versetzt."""
    mz, my = sum(p[0] for p in pts) / len(pts), min(p[1] for p in pts)
    aus = []
    for i, p in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        tz, ty = b[0] - a[0], b[1] - a[1]
        l = math.hypot(tz, ty) or 1
        nz, ny = -ty / l, tz / l
        if nz * (mz - p[0]) + ny * (my - p[1]) < 0:
            nz, ny = -nz, -ny
        aus.append((p[0] + nz * d, p[1] + ny * d))
    return aus


def schale(mat, pts, x1, x2, nx=1, d=0.0, **kw):
    """Fläche entlang x über dem Profil, sichtbar von der Raummitte; d = nach innen versetzt."""
    pts = _innen(pts, d) if d else pts
    bm = bmesh.new()
    lage = bm.loops.layers.uv.new('bild')
    kach = kw.pop('kachel', 1.0)
    s = [0]
    for a, b in zip(pts, pts[1:]):
        s.append(s[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    v = [[bm.verts.new((x1 + (x2 - x1) * i / nx, y, z)) for z, y in pts] for i in range(nx + 1)]
    mz, my = sum(p[0] for p in pts) / len(pts), min(p[1] for p in pts)
    for i in range(nx):
        for j in range(len(pts) - 1):
            f = bm.faces.new((v[i][j], v[i + 1][j], v[i + 1][j + 1], v[i][j + 1]))
            f.normal_update()
            c = f.calc_center_median()
            for l, (a, b) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))):
                l[lage].uv = ((x1 + (x2 - x1) * a / nx) / kach, s[b] / kach)
            if f.normal.dot(Vector((0, my - 0.5 - c.y, mz - c.z))) < 0:
                f.normal_flip()
    return fertig(bm, mat, uv='fertig', scharf=kw.pop('scharf', 50), **kw)


def rippe(mat, pts, x1, x2, d, **kw):
    """Gurtbogen: Streifen von x1 bis x2, d m vor dem Gewölbe, mit Seitenflächen."""
    innen = _innen(pts, d)
    bm = bmesh.new()
    a = [[bm.verts.new((x, y, z)) for z, y in p] for x, p in ((x1, pts), (x1, innen), (x2, innen), (x2, pts))]
    for j in range(len(pts) - 1):
        for k in range(3):
            bm.faces.new((a[k][j], a[k + 1][j], a[k + 1][j + 1], a[k][j + 1]))
    bm.normal_update()
    mz, my = sum(p[0] for p in pts) / len(pts), min(p[1] for p in pts)
    for i, f in enumerate(bm.faces):
        c = f.calc_center_median()
        ziel = (Vector((0, my - 0.5 - c.y, mz - c.z)), Vector((1, 0, 0)))
        soll = [-ziel[1], ziel[0], ziel[1]][i % 3]
        if f.normal.dot(soll) < 0:
            f.normal_flip()
    for j in (0, len(pts) - 1):                                 # Fuß des Bogens schließen
        f = bm.faces.new([a[k][j] for k in range(4)]); f.normal_update()
        if f.normal.y > 0:
            f.normal_flip()
    return fertig(bm, mat, scharf=30, **kw)


def laengs(mat, pts, i, x1, x2, b, d, **kw):
    """Längsrippe am Profilpunkt i: Breite b entlang des Bogens, d vor der Fläche."""
    n = len(pts) - 1
    s = [pts[max(0, i - 1)], pts[i], pts[min(n, i + 1)]]
    tz, ty = s[2][0] - s[0][0], s[2][1] - s[0][1]
    l = math.hypot(tz, ty); tz, ty = tz / l * b / 2, ty / l * b / 2
    p, q = (s[1][0] - tz, s[1][1] - ty), (s[1][0] + tz, s[1][1] + ty)
    mz, my = sum(k[0] for k in pts) / len(pts), min(k[1] for k in pts)
    nz, ny = -ty, tz
    if nz * (mz - s[1][0]) + ny * (my - s[1][1]) < 0:
        nz, ny = -nz, -ny
    ln = math.hypot(nz, ny); nz, ny = nz / ln * d, ny / ln * d
    bm = bmesh.new()
    r = [(p[0], p[1]), (p[0] + nz, p[1] + ny), (q[0] + nz, q[1] + ny), (q[0], q[1])]
    v = [[bm.verts.new((x, y, z)) for z, y in r] for x in (x1, x2)]
    for k in range(3):
        bm.faces.new((v[0][k], v[1][k], v[1][k + 1], v[0][k + 1]))
    bm.normal_update()
    mitte = Vector(((x1 + x2) / 2, s[1][1] - ny * 2, s[1][0] - nz * 2))
    for f in bm.faces:
        if f.normal.dot(f.calc_center_median() - mitte) < 0:
            f.normal_flip()
    return fertig(bm, mat, scharf=30, **kw)


def bogenwand(mat, x1, x2, a, b, yk, ys, oben, z1, z2, laibung=None, n=12):
    """Wand von x1 bis x2 (z1 … z2 dick) mit Durchgang a … b: gerade bis yk, Bogen bis ys (yk == ys: gerader Sturz)."""
    if ys - yk > 0.01:
        kurve = [((a + b) / 2 - (b - a) / 2 * math.cos(math.pi * i / n), yk + (ys - yk) * math.sin(math.pi * i / n)) for i in range(n + 1)]
    else:
        kurve = [(a, ys), (b, ys)]
    for z, blick in ((max(z1, z2), 1), (min(z1, z2), -1)):
        bm = bmesh.new()

        def feld(*p):
            f = bm.faces.new([bm.verts.new((x, y, z)) for x, y in p])
            f.normal_update()
            if f.normal.z * blick < 0:
                f.normal_flip()
        feld((x1, 0), (a, 0), (a, kurve[0][1]), (a, oben), (x1, oben))
        feld((b, 0), (x2, 0), (x2, oben), (b, oben), (b, kurve[-1][1]))
        for p, q in zip(kurve, kurve[1:]):
            feld(p, q, (q[0], oben), (p[0], oben))
        fertig(bm, mat)
    bm = bmesh.new()
    rand = [(a, 0)] + kurve + [(b, 0)]
    for p, q in zip(rand, rand[1:]):
        if abs(p[0] - q[0]) + abs(p[1] - q[1]) < 1e-5:
            continue
        f = bm.faces.new([bm.verts.new((x, y, z)) for (x, y), z in ((p, z1), (q, z1), (q, z2), (p, z2))])
        f.normal_update()
        c = f.calc_center_median()
        if f.normal.dot(Vector(((a + b) / 2 - c.x, 1.2 - c.y, 0))) < 0:
            f.normal_flip()
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    fertig(bm, laibung or mat, scharf=35)
    return kurve


def entflimmern(teile, x1, x2):
    """Jedes Teil um 0 bis 3,6 mm schrumpfen, jedes anders (keine deckungsgleichen Flächen); an den Nähten x1/x2 bleibt es bündig."""
    for i, o in enumerate(teile):
        if 2 * len(o.data.edges) != sum(len(f.vertices) for f in o.data.polygons):
            continue                                            # offene Flächen (Bögen, Gewölbe) stoßen an andere: geschrumpft klaffte dort ein Spalt
        v = o.data.vertices
        lo, hi = [min(p.co[a] for p in v) for a in range(3)], [max(p.co[a] for p in v) for a in range(3)]
        e = (i * 3 % 5) * 0.0009
        f = [1 - e / (hi[a] - lo[a]) if hi[a] - lo[a] > 0.012 else 1 for a in range(3)]
        if lo[0] < x1 + 0.004 or hi[0] > x2 - 0.004:
            f[0] = 1
        for p in v:
            for a in range(3):
                m = (lo[a] + hi[a]) / 2
                p.co[a] = m + (p.co[a] - m) * f[a]
