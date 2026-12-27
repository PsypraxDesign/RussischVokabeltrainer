"""Schlachtfeld von Borodino (Modul borodino), 30 × 26 m, stark verdichtet: ein stiller Gedenkort im Spätsommer.
Norden: der Hügel der Rajewski-Batterie mit dem Hauptdenkmal, davor Bagrations Grab. Westen: Kanonen und Schanzkörbe. Osten: Regimentsdenkmäler.
Dahinter Kloster, Dorf, Fluss und das Feld. Kein Schlachtgeschehen."""
import math
import random

import bmesh
from mathutils import Vector

import eng
import kit
import stoffe
import werkstatt as w
from kit import bild, blatt, ding, gruppe, kiste, kugel, material, rohr, zone, zylinder

B, T = 30.0, 26.0
AUGEN = [(1.0, -13.4, 29.0, -0.6), (1.0, -24.0, 9.5, -13.4), (20.5, -24.0, 29.0, -13.4), (9.5, -24.0, 20.5, -21.6)]
RASTER = 1.3
MITTEL = 0.6
WELT = (0.72, 0.82, 1.02)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
GROB = {'h_gras': 0.5, 'bo_aussen': 0.05, 'bo_erde': 0.4}
ZUF = random.Random(1812)


def bau():
    stoffe.alles(); kit.tafel('borodino')
    material('bo_aussen', '#c9b566', 'gras', 2.4, laengs=False)                  # abgeerntetes Feld
    material('bo_erde', '#8f9a55', 'gras', 1.2, laengs=False)
    material('bo_granit', '#8a8581', 'korn', 0.5, glanz=0.35, rau=0.4)
    material('bo_dunkel', '#2e2c2e', 'korn', 0.5, glanz=0.6, rau=0.25)
    material('bo_weiss', '#f0ebdd', 'korn', 0.8, glanz=0.05, rau=0.85)
    material('bo_gold', '#e0b040', glanz=1.0, rau=0.2, metall=True)
    material('bo_bronze', '#5a4128', glanz=0.7, rau=0.35, metall=True)
    material('bo_wasser', '#4f86a8', glanz=1.0, rau=0.08)
    material('bo_tank', '#4c5a36', glanz=0.3, rau=0.55)
    kit.draussen(B, T, 9.0)
    boden(); huegel(); denkmal(); grab(); kanonen(); regimenter(); natur(); fleschen(); kloster(); dorf(); fluss(); panzer(); kleines(); himmel()
    w.sonne((-0.42, -0.66, -0.6), 3.6, (1.0, 0.9, 0.72))


def kacheln(mat, x1, z1, x2, z2, y, n):
    nx, nz = max(1, round((x2 - x1) / n)), max(1, round((z2 - z1) / n))
    for i in range(nx):
        for j in range(nz):
            w.flaeche(mat, x1 + (x2 - x1) * i / nx, z1 + (z2 - z1) * j / nz, x1 + (x2 - x1) * (i + 1) / nx, z1 + (z2 - z1) * (j + 1) / nz, y)


def buschel(x, z, h, mat='h_blatt', n=6, y=0.0):
    for i in range(n):
        blatt(x + 0.03 * math.sin(i), y, z + 0.03 * math.cos(i), i * 137.5, h * (0.6 + 0.4 * ZUF.random()), 0.025, hebung=2.0, bogen=1.2, mat=mat, teile=2)


def busch(x, y, z, r, mat='h_blatt', blaetter=50, mat2='h_blatt_dunkel'):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r * 0.68)
    for v in bm.verts:
        v.co *= 0.7 + 0.6 * ZUF.random()
        v.co += Vector((x, y, z))
    w.fertig(bm, mat2, scharf=80)
    for i in range(blaetter):
        h = 1 - 2 * (i + 0.5) / blaetter
        a = i * 2.39996
        q = math.sqrt(1 - h * h)
        p = Vector((math.sin(a) * q, h, math.cos(a) * q)) * r * (0.74 + 0.36 * ZUF.random())
        blatt(x + p.x, y + p.y, z + p.z, math.degrees(a) + ZUF.uniform(-40, 40), min(0.3, r * 0.44), min(0.17, r * 0.28), hebung=ZUF.uniform(-0.2, 0.7), bogen=0.6,
              mat=mat if i % 3 else mat2, teile=2)


def boden():
    kacheln('h_gras', 0, -T, B, 0, 0.0, 2.0)
    for x1, z1, x2, z2 in ((-18, -T - 20, B + 18, -T), (-18, 0, B + 18, 10), (B, -T, B + 18, 0), (-18, -T, 0, 0)):
        with ding('pole', frei=True, plus=0.001):
            kacheln('bo_aussen', x1, z1, x2, z2, -0.02, 8.0)
    for i in range(34):                                                          # Weg vom Eingang zum Hügel
        z = -0.3 - i * 0.36
        x = 15 + 0.5 * math.sin(i * 0.22)
        with ding('tropa', frei=True):
            kiste('h_pflaster', x - 0.75, 0.001, z - 0.165, x + 0.75, 0.02, z + 0.165, r=0.01)
    for i in range(170):
        x, z = ZUF.uniform(0.5, B - 0.5), ZUF.uniform(-T + 0.5, -0.5)
        if 13.4 < x < 16.8 and z > -13 or 9.5 < x < 20.5 and -21.6 < z < -12.4:
            continue
        with ding('trava', frei=True):
            buschel(x, z, ZUF.uniform(0.1, 0.19))
    for x, z in ((12.2, -3.4), (17.9, -5.1), (6.6, -7.9), (23.4, -3.2), (11.1, -10.6), (19.4, -10.9), (3.1, -12.2), (26.5, -12.8)):
        with ding('romashka', frei=True, plus=0.02):
            for k in range(9):
                dx, dz, h = ZUF.uniform(-0.35, 0.35), ZUF.uniform(-0.35, 0.35), ZUF.uniform(0.18, 0.34)
                rohr('h_blatt_dunkel', [(x + dx, 0, z + dz), (x + dx + 0.015, h, z + dz)], 0.006, seg=3)
                kugel('weiss', 0.05, x + dx + 0.015, h + 0.01, z + dz, sy=0.3, seg=8, ringe=4)
                kugel('gelb', 0.018, x + dx + 0.015, h + 0.03, z + dz, seg=5, ringe=3)


def huegel():
    """Der Hügel: flache Stufen aus Erde mit Gras, rundum Schanzkörbe."""
    with ding('kholm', von=(15, -11.0)):
        for rx, rz, y1, y2 in ((5.4, 4.4, 0.0, 0.26), (4.7, 3.8, 0.26, 0.5), (4.1, 3.2, 0.5, 0.72)):
            bm = bmesh.new()
            unten = [bm.verts.new((15 + rx * math.cos(a), y1, -17 + rz * math.sin(a))) for a in (i * math.pi / 14 for i in range(28))]
            oben = [bm.verts.new((15 + (rx - 0.5) * math.cos(a), y2, -17 + (rz - 0.5) * math.sin(a))) for a in (i * math.pi / 14 for i in range(28))]
            for i in range(28):
                bm.faces.new((unten[i], oben[i], oben[(i + 1) % 28], unten[(i + 1) % 28]))
            bm.faces.new(list(reversed(oben)))
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            w.fertig(bm, 'bo_erde', scharf=30)
    for i in range(9):                                                           # Schanzkörbe an der Südkante
        a = math.pi * (0.12 + 0.76 * i / 8)
        x, z = 15 + 5.5 * math.cos(a), -17 + 4.6 * math.sin(a)
        if abs(x - 15) < 1.5:
            continue
        with ding('korzina', von=(15, -10.6), plus=0.01):
            zylinder('h_korb', 0.34, 0.66, x, 0, z, 12, fase=0.02)
            for y in (0.16, 0.36, 0.56):
                w.dreh('h_holz_dunkel', [(0.35, y), (0.36, y + 0.03), (0.35, y + 0.06)], x, 0, z, 12, offen=True)
            for k in range(9):
                b = k * 2 * math.pi / 9
                rohr('h_holz', [(x + 0.355 * math.sin(b), 0, z + 0.355 * math.cos(b)), (x + 0.355 * math.sin(b), 0.76, z + 0.355 * math.cos(b))], 0.018, seg=4)
            zylinder('h_erde', 0.3, 0.03, x, 0.66, z, 12)


def denkmal():
    x, z, y = 15.0, -18.2, 0.72
    with ding('pamyatnik', von=(15, -11.5)):
        for h, r, dy in ((0.3, 1.25, 0.0), (0.28, 0.98, 0.3), (0.9, 0.7, 0.58)):
            kiste('bo_granit', x - r, y + dy, z - r, x + r, y + dy + h, z + r, r=0.03)
        w.dreh('bo_dunkel', [(0.62, 0.0), (0.56, 0.12), (0.4, 0.3), (0.26, 3.1), (0.36, 3.2), (0.36, 3.3), (0.2, 3.42)], x, y + 1.48, z, 8, scharf=30)
    with ding('doska', von=(15, -12.0), frei=True):
        bild('doska', (x - 0.55, y + 0.68, z + 0.712), (x + 0.55, y + 0.68, z + 0.712), (x + 0.55, y + 1.38, z + 0.712), (x - 0.55, y + 1.38, z + 0.712))
    with ding('kupol', von=(15, -11.0), frei=True, plus=0.05):
        w.dreh('bo_gold', [(0.2, 0.0), (0.3, 0.14), (0.31, 0.28), (0.22, 0.45), (0.09, 0.56), (0.03, 0.66)], x, y + 4.9, z, 16)
    with ding('krest', von=(15, -11.0), frei=True, plus=0.05):
        kiste('bo_gold', x - 0.03, y + 5.55, z - 0.03, x + 0.03, y + 6.15, z + 0.03, r=0.004)
        kiste('bo_gold', x - 0.2, y + 5.88, z - 0.025, x + 0.2, y + 5.94, z + 0.025, r=0.004)


def kranz(x, y, z, r=0.3):
    with ding('venok', von=(15, -11.5), frei=True, plus=0.03):
        pts = [(x + r * math.sin(a), y + r + r * math.cos(a), z) for a in (i * math.pi / 8 for i in range(17))]
        rohr('h_blatt_dunkel', pts, 0.06, seg=7)
        for i in range(16):
            a = i * math.pi / 8
            kugel('h_rot' if i % 2 else 'weiss', 0.045, x + r * math.sin(a), y + r + r * math.cos(a), z + 0.06, seg=7, ringe=5)
    with ding('lenta', von=(15, -11.5), frei=True, plus=0.02):
        for s in (-1, 1):
            blatt(x + s * 0.05, y + 0.06, z + 0.09, 90 - s * 40, 0.4, 0.09, hebung=-0.1, bogen=0.3, mat='h_rot', teile=3)


def grab():
    x, z = 15.0, -15.2
    with ding('mogila', von=(15, -11.6)):
        kiste('bo_granit', x - 0.95, 0.72, z - 0.6, x + 0.95, 0.82, z + 0.6, r=0.02)
        kiste('bo_dunkel', x - 0.75, 0.82, z - 0.42, x + 0.75, 1.02, z + 0.42, r=0.03)
        kiste('bo_gold', x - 0.02, 1.021, z - 0.3, x + 0.02, 1.028, z + 0.2, r=0); kiste('bo_gold', x - 0.18, 1.021, z - 0.17, x + 0.18, 1.028, z - 0.13, r=0)
    with ding('nadpis', von=(15, -12.0), frei=True, plus=0.02):
        bild('grab', (x - 0.7, 0.83, z + 0.427), (x + 0.7, 0.83, z + 0.427), (x + 0.7, 1.01, z + 0.427), (x - 0.7, 1.01, z + 0.427))
    with ding('tsep', von=(15, -11.6), frei=True, plus=0.02):
        ecken = [(x - 1.35, z - 0.85), (x + 1.35, z - 0.85), (x + 1.35, z + 0.95), (x - 1.35, z + 0.95)]
        for i, (px, pz) in enumerate(ecken):
            zylinder('bo_dunkel', 0.05, 0.62, px, 0.6, pz, 8); kugel('bo_dunkel', 0.07, px, 1.25, pz, seg=8, ringe=5)
            qx, qz = ecken[(i + 1) % 4]
            rohr('bo_dunkel', [(px, 1.14, pz), ((px + qx) / 2, 0.98, (pz + qz) / 2), (qx, 1.14, qz)], 0.022, seg=5, rund=0.3)
    kranz(x - 0.75, 0.72, -14.45)


def kanone(x, z, ry):
    with gruppe((x, 0, z), ry):
        with ding('koleso', von=(x, z + 2.4), plus=0.002):
            for s in (-0.52, 0.52):
                rohr('h_holz_dunkel', [(x + s, 0.48 + 0.46 * math.sin(a), z + 0.46 * math.cos(a)) for a in (i * math.pi / 10 for i in range(21))], 0.04, seg=6)
                for i in range(6):
                    a = i * math.pi / 3
                    rohr('h_holz', [(x + s, 0.48, z), (x + s, 0.48 + 0.44 * math.sin(a), z + 0.44 * math.cos(a))], 0.028, seg=5)
                rohr('bo_dunkel', [(x + s - 0.07, 0.48, z), (x + s + 0.07, 0.48, z)], 0.08, seg=10)
        with ding('lafet', von=(x, z + 2.4), plus=0.002):
            for s in (-0.2, 0.2):
                rohr('h_bo_lafette', [(x + s, 0.62, z + 0.25), (x + s, 0.45, z - 0.2), (x + s * 0.6, 0.06, z - 1.25)], 0.075, seg=6, rund=0.1)
            rohr('bo_dunkel', [(x - 0.55, 0.48, z), (x + 0.55, 0.48, z)], 0.045, seg=8)
        with ding('pushka', von=(x, z + 2.4), frei=True, plus=0.002):
            rohr('bo_bronze', [(x, 0.7, z - 0.45), (x, 0.82, z + 0.95)], 0.15, seg=14)
            rohr('bo_bronze', [(x, 0.816, z + 0.9), (x, 0.829, z + 1.05)], 0.175, seg=14)
            rohr('dunkel', [(x, 0.829, z + 1.051), (x, 0.831, z + 1.07)], 0.09, seg=12)
            kugel('bo_bronze', 0.12, x, 0.69, z - 0.52, seg=10, ringe=7)


def kugelhaufen(x, z):
    with ding('yadro', von=(x, z + 2.0), frei=True, plus=0.01):
        for n, y in ((3, 0.11), (2, 0.27), (1, 0.43)):
            for i in range(n):
                for j in range(n):
                    kugel('bo_dunkel', 0.11, x + (i - (n - 1) / 2) * 0.21, y, z + (j - (n - 1) / 2) * 0.21, seg=10, ringe=7)


def kanonen():
    material('h_bo_lafette', '#5d7046', 'holz', 0.5, glanz=0.2, rau=0.6)
    kanone(6.4, -13.0, 8); kanone(8.6, -15.6, 14); kanone(21.6, -15.4, -14)
    kugelhaufen(4.9, -12.2); kugelhaufen(22.9, -13.6)


def adler(x, y, z):
    with ding('oryol', frei=True, plus=0.04):
        kugel('bo_bronze', 0.16, x, y + 0.16, z, sy=1.3, seg=10, ringe=8)
        kugel('bo_bronze', 0.085, x, y + 0.44, z + 0.04, seg=9, ringe=6)
        rohr('bo_gold', [(x, y + 0.43, z + 0.11), (x, y + 0.4, z + 0.18)], 0.022, seg=5)
        for s in (-1, 1):
            for k in range(4):
                rohr('bo_bronze', [(x + s * 0.11, y + 0.25 - k * 0.02, z), (x + s * (0.38 - k * 0.02), y + 0.5 - k * 0.09, z - 0.02), (x + s * (0.56 - k * 0.04), y + 0.56 - k * 0.14, z - 0.03)], 0.034, seg=6, rund=0.1)


def regimenter():
    for x, z, h, feld in ((23.6, -8.4, 2.5, 'regiment1'), (6.2, -20.6, 2.9, 'regiment2'), (25.4, -20.2, 2.2, 'regiment1')):
        with ding('obelisk', von=(x, z + 2.6)):
            kiste('bo_granit', x - 0.7, 0, z - 0.7, x + 0.7, 0.3, z + 0.7, r=0.03)
            kiste('bo_granit', x - 0.48, 0.3, z - 0.48, x + 0.48, 1.0, z + 0.48, r=0.03)
            w.dreh('bo_dunkel' if h < 2.6 else 'bo_granit', [(0.42, 0.0), (0.24, h - 1.0), (0.32, h - 0.92), (0.32, h - 0.82), (0.05, h - 0.72)], x, 1.0, z, 4, scharf=20)
        with ding('doska', von=(x, z + 2.6), frei=True):
            bild(feld, (x - 0.38, 0.45, z + 0.482), (x + 0.38, 0.45, z + 0.482), (x + 0.38, 0.9, z + 0.482), (x - 0.38, 0.9, z + 0.482))
        adler(x, h + 0.28, z)
    kranz(23.6, 0.3, -7.66, 0.24)


def birke(x, z, h, k=1.0):
    with ding('bereza', frei=True):
        rohr('weiss', [(x, 0, z), (x + 0.07, h * 0.4, z), (x - 0.04, h * 0.75, z + 0.03), (x + 0.02, h, z)], 0.11 * k, seg=8, rund=0.3)
        for i in range(8):
            y = 0.35 + i * h * 0.09
            rohr('dunkel', [(x - 0.09 * k, y, z + 0.075 * k), (x + 0.04, y + 0.015, z + 0.11 * k)], 0.012, seg=4)
    with ding('list', frei=True, plus=-0.12):
        for dx, dy, dz, r in ((0, 0.15, 0, 0.75), (-0.55, -0.45, 0.2, 0.5), (0.6, -0.4, 0.1, 0.5), (0.1, 0.8, 0, 0.45)):
            busch(x + dx * k, h + dy * k, z + dz * k, r * k * 1.18, blaetter=54, mat2='h_blatt')
        for dx, dy, dz, r in ((-0.35, 0.45, -0.1, 0.42), (0.4, 0.4, 0.15, 0.4), (0.0, -0.45, -0.1, 0.45)):
            busch(x + dx * k, h + dy * k, z + dz * k, r * k, blaetter=22, mat2='h_blatt')


def natur():
    for x, z, h, k in ((2.2, -5.4, 3.9, 1.0), (27.6, -5.9, 4.2, 1.05), (2.6, -18.0, 3.6, 0.95), (27.4, -16.6, 3.8, 1.0), (10.3, -23.4, 4.0, 1.0), (20.2, -23.6, 3.5, 0.9), (5.4, -2.0, 3.3, 0.85), (24.8, -1.8, 3.4, 0.9)):
        birke(x, z, h, k)
    for x, z, r in ((0.6, -9.0, 0.7), (29.3, -10.5, 0.8), (0.8, -22.5, 0.9), (29.0, -23.0, 0.8), (7.8, -25.2, 0.75), (23.0, -25.2, 0.85), (17.4, -25.4, 0.7), (0.7, -2.4, 0.6), (29.4, -2.2, 0.6)):
        with ding('kust', frei=True):
            busch(x, r * 0.7, z, r, blaetter=40)


def turm(x, z, h, r):
    with ding('monastyr', frei=True):
        zylinder('bo_weiss', r, h, x, 0, z, 8)
        w.dreh('h_rot', [(r + 0.15, 0.0), (0.08, r * 1.3)], x, h, z, 8, scharf=20)


def kloster():
    """Spaso-Borodinski-Kloster in der Ferne (Nordwesten): weiße Mauer, Ecktürme, Kirche mit goldener Kuppel."""
    with ding('monastyr', frei=True):
        kiste('bo_weiss', -6.0, 0, -34.2, 7.0, 1.7, -33.8, r=0.02)
        kiste('h_rot', -6.05, 1.7, -34.25, 7.05, 1.85, -33.75, r=0.01)
        kiste('bo_weiss', -2.4, 0, -37.6, 2.4, 3.9, -35.4, r=0.03)
        for x in (-1.6, 0.0, 1.6):
            kiste('dunkel', x - 0.2, 2.2, -35.41, x + 0.2, 3.2, -35.38, r=0)
        zylinder('bo_weiss', 0.95, 1.5, 0, 3.9, -36.5, 12)
    for x in (-6.0, 7.0):
        turm(x, -34.0, 2.6, 0.75)
    with ding('monastyr', frei=True):
        w.dreh('bo_gold', [(0.95, 0.0), (1.25, 0.45), (1.2, 0.95), (0.75, 1.5), (0.25, 1.85), (0.06, 2.2)], 0, 5.4, -36.5, 18)
        kiste('bo_gold', -0.05, 7.55, -36.55, 0.05, 8.5, -36.45, r=0); kiste('bo_gold', -0.3, 8.05, -36.54, 0.3, 8.14, -36.46, r=0)


def haus(x, z, b, mat):
    with ding('derevnya', frei=True):
        kiste(mat, x, 0, z - 2.2, x + b, 2.0, z, r=0.02)
        for k, (y, e) in enumerate(((2.0, 0.25), (2.3, -0.2), (2.6, -0.65))):
            kiste('h_holz_dunkel', x - 0.15, y, z - 2.2 - e, x + b + 0.15, y + 0.3, z + e, r=0.02)
        for fx in (x + 0.35, x + b - 0.9):
            kiste('weiss', fx - 0.07, 0.75, z, fx + 0.62, 1.5, z + 0.03, r=0.01)
            kiste('h_blau', fx, 0.82, z + 0.03, fx + 0.55, 1.43, z + 0.045, r=0)
            kiste('weiss', fx + 0.25, 0.82, z + 0.045, fx + 0.3, 1.43, z + 0.055, r=0)


def dorf():
    haus(21.0, -31.0, 3.2, 'h_holz'); haus(25.6, -29.8, 2.8, 'h_brett'); haus(30.4, -31.6, 3.0, 'h_holz')
    for x, z, s in ((18.6, -27.6, 1.0), (32.4, -13.0, 1.1), (31.6, -20.4, 0.9), (-2.8, -14.0, 1.0), (-3.4, -19.0, 0.8)):
        with ding('stog', frei=True):
            w.dreh('h_korb', [(0.95 * s, 0.0), (1.05 * s, 0.55 * s), (0.8 * s, 1.2 * s), (0.35 * s, 1.75 * s), (0.02, 2.0 * s)], x, 0, z, 16, scharf=80)
            rohr('h_holz_dunkel', [(x, 1.9 * s, z), (x, 2.35 * s, z)], 0.03, seg=5)


def fluss():
    """Die Kolotscha: ein schmaler Fluss im Norden mit einer Holzbrücke."""
    with ding('reka', frei=True):
        for i in range(24):
            x = -9 + i * 2.0
            z = -28.0 + 0.8 * math.sin(i * 0.5)
            w.flaeche('bo_wasser', x, z - 0.9, x + 2.05, z + 0.9, -0.005 + 0.0006 * (i % 2))
    with ding('most', frei=True):
        kiste('h_brett', 13.6, 0.16, -29.4, 16.4, 0.26, -26.0, r=0.01)
        for x in (13.7, 16.3):
            for z in (-29.2, -27.7, -26.2):
                kiste('h_holz_dunkel', x - 0.06, 0, z - 0.06, x + 0.06, 0.95, z + 0.06, r=0.01)
            kiste('h_holz_dunkel', x - 0.05, 0.86, -29.3, x + 0.05, 0.94, -26.1, r=0.01)


def fleschen():
    """Eine der Bagration-Schanzen: ein flacher Erdwall in Pfeilform."""
    with ding('flesh', von=(5.5, -6.0)):
        for (x1, z1), (x2, z2) in (((2.6, -9.0), (4.4, -10.8)), ((4.4, -10.8), (6.2, -9.0))):
            rohr('bo_erde', [(x1, 0.0, z1), ((x1 + x2) / 2, 0.02, (z1 + z2) / 2), (x2, 0.0, z2)], 0.34, seg=10, rund=0.05)


def panzer():
    """Denkmal für die Kämpfe von 1941: ein Panzer auf einem Sockel."""
    x, z = 26.2, -23.0
    with ding('postament', von=(24.0, -20.0)):
        kiste('bo_granit', x - 1.5, 0, z - 0.95, x + 1.5, 0.75, z + 0.95, r=0.04)
    with ding('tank', von=(24.0, -20.0), frei=True):
        for s in (-0.62, 0.62):
            kiste('bo_dunkel', x - 1.25, 0.75, z + s - 0.17, x + 1.25, 1.12, z + s + 0.17, r=0.12, seg=2)
            for i in range(5):
                kugel('bo_tank', 0.14, x - 0.9 + i * 0.45, 0.92, z + s + (0.15 if s > 0 else -0.15), seg=10, ringe=6)
        kiste('bo_tank', x - 1.15, 1.05, z - 0.62, x + 1.15, 1.42, z + 0.62, r=0.1, seg=2)
        w.dreh('bo_tank', [(0.5, 0.0), (0.46, 0.24), (0.34, 0.36), (0.0, 0.38)], x - 0.1, 1.42, z, 14, scharf=30)
        rohr('bo_tank', [(x - 0.5, 1.62, z), (x - 1.85, 1.66, z)], 0.07, seg=10)
        kugel('h_rot', 0.07, x + 0.2, 1.62, z + 0.44, sy=1, seg=6, ringe=4)


def kleines():
    with ding('ukazatel', von=(12.2, -6.0), frei=True):
        kiste('h_holz_dunkel', 10.93, 0, -8.67, 11.07, 2.0, -8.53, r=0.02)
        for y, feld in ((1.72, 'weiser1'), (1.36, 'weiser2')):
            kiste('h_eiche', 10.35, y, -8.54, 11.65, y + 0.28, -8.49, r=0.01)
            bild(feld, (10.4, y + 0.02, -8.487), (11.6, y + 0.02, -8.487), (11.6, y + 0.26, -8.487), (10.4, y + 0.26, -8.487))
    with ding('karta', von=(19.0, -5.4)):
        for x in (18.6, 20.4):
            kiste('h_holz_dunkel', x - 0.05, 0, -7.25, x + 0.05, 1.0, -7.15, r=0.01)
        kiste('h_holz', 18.45, 0.92, -7.28, 20.55, 2.2, -7.18, r=0.02)
        bild('karta', (18.52, 0.98, -7.176), (20.48, 0.98, -7.176), (20.48, 2.14, -7.176), (18.52, 2.14, -7.176))
    with ding('skameyka', von=(9.6, -5.4)):
        x1, x2, z = 8.0, 9.8, -7.0
        for i in range(3):
            kiste('h_eiche', x1, 0.44, z - 0.22 + i * 0.16, x2, 0.49, z - 0.22 + i * 0.16 + 0.13, r=0.012)
        for y in (0.66, 0.84):
            kiste('h_eiche', x1, y, z - 0.3, x2, y + 0.12, z - 0.26, r=0.012)
        for x in (x1 + 0.1, x2 - 0.16):
            kiste('bo_dunkel', x, 0, z - 0.3, x + 0.06, 0.96, z - 0.24, r=0.008); kiste('bo_dunkel', x, 0, z + 0.16, x + 0.06, 0.44, z + 0.22, r=0.008)
    with ding('urna', von=(9.6, -5.4)):
        zylinder('bo_dunkel', 0.17, 0.62, 10.4, 0, -7.0, 14, fase=0.02)
    with ding('ryukzak', von=(9.6, -5.4), frei=True):
        kiste('h_blau', 8.15, 0.49, -7.12, 8.55, 0.88, -6.88, r=0.1, seg=2); kiste('h_rost', 8.2, 0.53, -6.89, 8.5, 0.7, -6.85, r=0.03)
    with ding('termos', von=(9.6, -5.4), frei=True, plus=0.03):
        zylinder('h_rot', 0.07, 0.28, 9.45, 0.49, -6.95, 10, fase=0.02); zylinder('chrom', 0.045, 0.06, 9.45, 0.77, -6.95, 10)
    for x in (13.1, 16.9):
        with ding('fonar', frei=False):
            rohr('bo_dunkel', [(x, 0, -10.2), (x, 2.4, -10.2)], 0.05, seg=8)
            kiste('bo_dunkel', x - 0.16, 2.4, -10.36, x + 0.16, 2.46, -10.04, r=0.01)
            kiste('h_creme', x - 0.11, 2.46, -10.31, x + 0.11, 2.74, -10.09, r=0.02)
            w.dreh('bo_dunkel', [(0.2, 0.0), (0.02, 0.18)], x, 2.74, -10.2, 4, scharf=20)
    for x, y, z, ry in ((13.3, 2.82, -10.2, 0), (15.0, 0.0, -2.9, 40), (22.0, 0.0, -6.4, -60), (8.2, 0.0, -4.4, 120)):
        with ding('vorona', frei=True, plus=0.04):
            with gruppe((x, y, z), ry):
                kugel('dunkel', 0.1, x, y + 0.14, z, sy=0.85, seg=10, ringe=7)
                kugel('dunkel', 0.06, x, y + 0.25, z + 0.09, seg=8, ringe=5)
                rohr('h_grau', [(x, y + 0.25, z + 0.14), (x, y + 0.23, z + 0.2)], 0.016, seg=5)
                blatt(x, y + 0.15, z - 0.07, 180, 0.2, 0.09, hebung=-0.1, bogen=0.2, mat='dunkel', teile=2)
                for s in (-0.03, 0.03):
                    rohr('h_grau', [(x + s, y, z), (x + s, y + 0.08, z)], 0.008, seg=4)


def himmel():
    for x, y, z, s in ((-4, 9.5, -38, 1.5), (13, 11.5, -40, 1.8), (30, 9.0, -36, 1.3), (44, 10.5, -14, 1.5), (-15, 10.0, -12, 1.4)):
        with ding('oblako', frei=True, plus=0.05):
            for dx, dy, r in ((0, 0, 1.0), (1.0, -0.15, 0.75), (-1.05, -0.2, 0.7), (0.35, 0.35, 0.7)):
                if abs(x) > 40 or x < -10:
                    kugel('weiss', r * s, x, y + dy * s, z + dx * s, sy=0.55, seg=12, ringe=8)
                else:
                    kugel('weiss', r * s, x + dx * s, y + dy * s, z, sy=0.55, seg=12, ringe=8)
    zone('nebo', -20, 15.0, -48, 50, 15.2, 12)
    zone('nebo', -20, -0.1, -48, 50, 15, -46); zone('nebo', 48, -0.1, -48, 50, 15, 12); zone('nebo', -20, -0.1, 10.5, 50, 15, 12); zone('nebo', -20, -0.1, -48, -18.5, 15, 12)
