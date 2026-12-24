"""Kopf des Zuges, Anschluss bei x = 0, Nase nach +x (Fahrtrichtung); dahinter die Wand zum Führerstand. Hinten dieselbe Form, um 180° gedreht."""
import math

import bmesh

import stoffe
import werkstatt as w
from werkstatt import fertig, flaeche, flaechenlicht, kiste, rohr

AUGEN = [(-3.0, -0.7, -0.4, 0.7), (-1.0, -4.0, 6.0, -1.9), (4.0, -1.0, 7.0, 1.5)]
RASTER = 0.8
GROESSE = 512


def ring(x, hb, y1, y2, r, n=6):
    """Abgerundetes Rechteck in der Ebene x."""
    aus = []
    for cz, cy, a0 in ((hb - r, y2 - r, 0), (-hb + r, y2 - r, 90), (-hb + r, y1 + r, 180), (hb - r, y1 + r, 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            aus.append((x, cy + r * math.sin(a), cz + r * math.cos(a)))
    return aus


def haut(mat, ringe, deckel=False):
    bm = bmesh.new()
    v = [[bm.verts.new(p) for p in r] for r in ringe]
    n = len(ringe[0])
    for a, b in zip(v, v[1:]):
        for i in range(n):
            bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    if deckel:
        bm.faces.new(v[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if deckel is False:
        bm.normal_update()
        f = bm.faces[0] if False else next(iter(bm.faces))
        c = f.calc_center_median()
        if f.normal.y * (c.y - 1) + f.normal.z * c.z < 0:
            bmesh.ops.reverse_faces(bm, faces=list(bm.faces))
    return fertig(bm, mat, scharf=50)


def bau():
    stoffe.alles()
    haut('w_blau', [ring(0, 1.35, -0.32, 2.6, 0.3), ring(0.5, 1.35, -0.34, 2.6, 0.32), ring(0.95, 1.31, -0.36, 2.52, 0.36)])
    haut('w_schwarz', [ring(0.95, 1.31, -0.36, 2.52, 0.36), ring(1.3, 1.2, -0.3, 2.3, 0.42), ring(1.5, 1.0, -0.1, 1.95, 0.42)], deckel=True)
    haut('w_blech', [ring(0.9, 1.36, -0.42, 0.35, 0.16), ring(1.36, 1.24, -0.42, 0.33, 0.18), ring(1.6, 1.0, -0.36, 0.28, 0.2)], deckel=True)
    for s in (-1, 1):
        rohr('licht_kalt', [(1.42, 0.62, s * 1.02), (1.52, 0.5, s * 0.7)], 0.045, 8)
        rohr('w_rot', [(1.36, 2.02, s * 0.95), (1.42, 2.06, s * 0.7)], 0.025, 6)
        flaechenlicht(2.6, 3.6, s * 3.0, 3, 1.5, (0, -0.7, -s), 90, (1, 0.97, 0.92))
        flaechenlicht(1.0, 1.1, s * 4.2, 4, 2, (0, 0, -s), 150, (1, 0.97, 0.92))
    flaechenlicht(6.0, 2.0, 0, 3, 3, (-1, 0, 0), 170, (1, 0.97, 0.92))
    kiste('w_unten', 0, -0.8, -1.1, 1.2, -0.3, 1.1, r=0.05)
    # Wand zum Führerstand, vom Fahrgastraum aus gesehen
    kiste('w_innen', -0.06, 0, -1.26, 0.0, 2.22, 1.26, r=0)
    kiste('w_grau', -0.075, 0.0, -0.42, -0.05, 2.0, 0.42, r=0.01); kiste('w_schwarz', -0.085, 1.0, -0.26, -0.07, 1.75, 0.26, r=0.006)
    kiste('stahl', -0.12, 0.98, 0.31, -0.07, 1.02, 0.37, r=0.006)
    for z in (-0.62, 0.62):
        flaechenlicht(-2.4, 2.15, z, 4.6, 0.18, (0, -1, 0), 34, (0.98, 0.99, 1.0))
    P = w.PROXYS
    kiste('w_innen', -5, -0.3, -1.35, -0.01, 0, 1.35, r=0, liste=P); kiste('w_innen', -5, 2.2, -1.35, -0.01, 2.6, 1.35, r=0, liste=P)
