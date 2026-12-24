"""Ostende der Station, Anschluss bei x = 0: Rolltreppen in der Mittelhalle, Stirnwände, Tunnelmünder. Westende = dasselbe, um 180° gedreht.
Weiß gebacken: Die App färbt `b_pfeiler` und `b_wand` in den Farben der Station. Stufen und Handläufe bewegt die App."""
import math

import kit as K
import stoffe
import werkstatt as w
from station import KAMPF, sp
from werkstatt import dreh, flaeche, flaechenlicht, kiste, kugel, rohr

AUGEN = [(-8.0, -16.2, -0.6, -1.8)]
RASTER = 1.3
GROESSE = 1024
N = 12.0                                                         # Länge der sichtbaren Schräge (waagrecht)
STEIG = math.tan(math.radians(30))


def stirn(mat, z1, z2, loch, oben):
    """Wand in der Ebene x = 0 (Blick nach −x) mit rundbogigem Loch loch = (za, zb, y_unten, yk, ys)."""
    import bmesh
    za, zb, yu, yk, ys = loch
    n = 16
    bogen = [((za + zb) / 2 - (zb - za) / 2 * math.cos(math.pi * i / n), yk + (ys - yk) * math.sin(math.pi * i / n)) for i in range(n + 1)]
    bm = bmesh.new()

    def feld(*p):
        f = bm.faces.new([bm.verts.new((0, y, z)) for z, y in p]); f.normal_update()
        if f.normal.x > 0:
            f.normal_flip()
    feld((z1, yu), (za, yu), (za, yk), (za, oben), (z1, oben)); feld((zb, yu), (z2, yu), (z2, oben), (zb, oben), (zb, yk))
    for p, q in zip(bogen, bogen[1:]):
        feld(p, q, (q[0], oben), (p[0], oben))
    w.fertig(bm, mat)
    return bogen


def bau():
    stoffe.alles()
    w.material('b_pfeiler', '#ffffff', 'marmor', 1.6, glanz=0.5, rau=0.2, laengs=False); w.material('b_wand', '#ffffff', 'fliese', 0.6, glanz=0.3, rau=0.3, laengs=False)
    w.material('b_decke', '#f8f5ee'); w.material('b_sockel', '#4a4a4f', 'granit', 0.6, glanz=0.6, rau=0.2)
    # Mitte: Bogen, dahinter der Schrägschacht mit drei Rolltreppen
    stirn('b_pfeiler', -12.0, -6.0, (-11.4, -6.6, 0, 2.6, 4.4), 5.7)
    prof = [(-11.4, 0.0)] + K.bogen(-11.4, -6.6, 2.6, 4.4, 16) + [(-6.6, 0.0)]
    s = K.schale('b_decke', prof, 0, N, 3)
    for v in s.data.vertices:                                   # Schacht steigt mit den Treppen an
        v.co.z += max(0.0, v.co.x - 1.4) * STEIG
    flaeche('b_sockel', 0, -11.4, 1.5, -6.6, 0.0)
    for z in (-10.85, -9.45, -8.05):
        for k in (-0.02, 0.86):
            zz = z + k
            pts = [(0.35, 0.0, zz), (0.35, 0.86, zz), (1.5, 0.86, zz), (N, 0.86 + (N - 1.5) * STEIG, zz)]
            rohr('w_schwarz', [(0.42, 0.55, zz), (0.35, 0.9, zz), (1.55, 0.9, zz), (N, 0.9 + (N - 1.55) * STEIG, zz)], 0.035, 8, rund=0.14)
            for i in range(9):                                  # Holzwange aus schrägen Feldern
                x1 = 0.42 + (N - 0.42) * i / 9; x2 = 0.42 + (N - 0.42) * (i + 1) / 9
                y = lambda x: max(0.0, x - 1.5) * STEIG
                import bmesh
                bm = bmesh.new()
                q = [(x1, y(x1) - 0.35, 0), (x2, y(x2) - 0.35, 0), (x2, y(x2) + 0.86, 0), (x1, y(x1) + 0.86, 0)]
                for d in (-0.05, 0.05):
                    f = bm.faces.new([bm.verts.new((a, b, zz + d)) for a, b, _ in q]); f.normal_update()
                    if f.normal.z * d < 0:
                        f.normal_flip()
                w.fertig(bm, 'eiche')
    y = lambda x: max(0.0, x - 1.5) * STEIG                      # Holzdeckel zwischen den Treppen und an den Schachtwänden
    import bmesh
    for z1, z2 in ((-11.41, -10.87), (-9.99, -9.47), (-8.59, -8.07), (-7.19, -6.59)):
        xs = [0.42, 1.5, 4.0, 6.5, N]
        for x1, x2 in zip(xs, xs[1:]):
            bm = bmesh.new()
            f = bm.faces.new([bm.verts.new(q) for q in ((x1, y(x1) + 0.82, z1), (x1, y(x1) + 0.82, z2), (x2, y(x2) + 0.82, z2), (x2, y(x2) + 0.82, z1))]); f.normal_update()
            if f.normal.y < 0:
                f.normal_flip()
            w.fertig(bm, 'eiche')
        kiste('eiche', 0.40, 0, z1, 0.44, 0.82, z2, r=0)
    kiste('b_decke', N, -0.5, -11.6, N + 0.05, 10.5, -6.4, r=0)      # Ende des Schachts
    for z in (-9.73, -8.33):                                    # Lampen zwischen den Treppen
        for x in (2.4, 5.0, 7.6, 10.2):
            y = 0.86 + (x - 1.5) * STEIG
            rohr('bronze', [(x, y - 0.2, z), (x, y + 0.55, z)], 0.03, 8)
            kugel('licht', 0.15, x, y + 0.7, z, 1, 12, 8)
            flaechenlicht(x, y + 1.0, z, 0.5, 0.5, (0, 1, 0), 45, (1, 0.93, 0.82)); flaechenlicht(x, y + 0.5, z, 0.4, 0.4, (0, -1, 0), 25, (1, 0.93, 0.82))
    # Seitenschiffe und Tunnelmünder
    for s_ in (0, 1):
        z1, z2 = sorted((sp(-6.0, s_), sp(-1.5, s_)))
        kiste('b_wand', 0.0, -0.3, z1, 0.12, 4.6, z2, r=0)
        kiste('b_sockel', -0.03, 0, z1, 0.0, 0.34, z2, r=0)
        a, b = sorted((sp(-1.5, s_), sp(2.4, s_)))
        zt = sp(0.0, s_)
        stirn('b_wand', a, b, (zt - 1.45, zt + 2.0 if s_ == 0 else zt + 1.45, -1.16, 1.2, 3.1) if s_ == 0 else (zt - 2.0, zt + 1.45, -1.16, 1.2, 3.1), 4.6)
        flaechenlicht(-3, 3.5, sp(-2.9, s_), 1.5, 1.5, (0.2, -1, 0), 90, (1, 0.95, 0.88))
    flaechenlicht(-3, 4.2, -9, 1.5, 1.5, (0.3, -1, 0), 170, (1, 0.95, 0.88))
