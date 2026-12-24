"""Арба́тская (blaue Linie, 1953): niedrige rote Marmorsockel, hohes weißes Gewölbe mit Stuck, schwere Bronzeleuchter."""
from station import *  # noqa: F403


def rosette(S, pts, j, x, r=0.3, mat='b_decke'):
    """Stuckblüte auf dem Gewölbe."""
    z, y = pts[j]
    mz, my = -9 if -12 < z < -6 else z, 2.0
    from mathutils import Vector
    n = Vector((0, my - y, mz - z)).normalized()
    a, b = Vector((1, 0, 0)), n.cross(Vector((1, 0, 0)))
    m = Vector((x, y, z)) + n * 0.02
    for i in range(8):
        t = 2 * math.pi * i / 8
        p = m + (a * math.cos(t) + b * math.sin(t)) * r * 0.62
        kugel(mat, r * 0.27, p.x, p.y, p.z, 0.8, 7, 5)
    kugel('gold', r * 0.24, m.x, m.y, m.z, 0.8, 8, 5)


def deko(S):
    gurte(S, xs=((-3.0, -2.5), (2.5, 3.0)), d=0.16)
    for j in (4, 20):
        K.laengs('b_decke', S.mitte, j, X1, X2, 0.2, 0.1)
    for j, x in ((8, -1.25), (8, 1.25), (16, -1.25), (16, 1.25)):
        rosette(S, S.mitte, j, x)
    for s in (0, 1):
        for zz, b in ((sp(-4.4, s), -1 if s else 1), (sp(-6.0, s), 1 if s else -1)):
            for x1, x2 in ((X1, -1.57), (1.57, X2)):
                kiste('b_band', x1, 0.34, zz - 0.045, x2, 1.15, zz + 0.045, r=0.006)
            for x in (-2.3, 2.3):                               # Stuckbündel über dem Marmor
                for i in range(5):
                    kugel('b_decke', 0.11 - 0.012 * abs(i - 2), x + (i - 2) * 0.13, 1.75 + 0.16 * math.cos((i - 2) * 0.8), zz + b * 0.03, 1.2, 8, 6)
                dreh('gold', [(0.03, 0), (0.07, 0.05), (0.05, 0.1)], x, 1.5, zz + b * 0.05, 8)
    leuchter(S, 0, -9, 3.95, 5.5, r=0.85, arme=12, watt=190)
    seitenlicht(S, leuchter, y=3.6, r=0.4, arme=6, watt=110)


S = Stil(boden=('#a89c92', 'schach', 1.2), streifen=('#5a2a26', 'granit', 0.6), pfeiler=('#faf6ec', None, 1), sockel=('#6f2822', 'marmor', 1.0), band=('#8f3a30', 'marmor', 1.0),
         wand=('#f7f1e4', 'fliese', 0.6), decke=('#fcf8ee', None, 1), scheitel_m=5.6, deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
