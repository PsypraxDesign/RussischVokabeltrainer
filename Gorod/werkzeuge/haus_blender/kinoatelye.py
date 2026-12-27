"""Filmatelier in Petersburg (Modul kinoatelye), 11 × 9 × 4,4 m: hinten das Deck des Panzerkreuzers als Filmkulisse (Turm, Schornstein, Mast,
Reling, Back mit Borschtsch), links die Treppenkulisse vor gemalter Hafenstadt, vorn Kamera, Scheinwerfer, Regiestuhl und Klappe, rechts der Schneidetisch."""
import math

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, gruppe, kiste, kugel, material, rohr, schlauch, zylinder

AUGEN = [(0.3, -8.8, 10.7, -0.3)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
B, T, H = 11.0, 9.0, 4.4


def bau():
    stoffe.alles(); kit.tafel('kinoatelye')
    material('ka_wand', '#8d8076', 'ziegel', 1.0, laengs=False)
    material('ka_deck', '#c9a574', 'bretter', 1.0, glanz=0.2, rau=0.6, laengs=False)
    material('ka_stahl', '#8b959b', 'korn', 0.6, glanz=0.45, rau=0.4)
    material('ka_rost', '#6d4636', 'korn', 0.4, glanz=0.2, rau=0.7)
    material('ka_schwarz', '#2a2a2c', glanz=0.45, rau=0.35)
    material('ka_rot', '#c22a22', 'gewebe', 0.05, doppel=True)
    r = Raum(B, T, H, waende='ka_wand', boden='h_dielen', boden_laengs='z', decke=None, leiste=None, stuck=False,
             tueren=[('S', 5.0, 6.1, 2.2)], fensterlicht=0.0)
    kit.zone('potolok', 0, H - 0.02, -T, B, H + 0.1, 0)
    kit.flaeche('ka_schwarz', 0, -T, B, 0, H, unten=True)
    r.schalter('S', 6.75); r.steckdose('S', 7.3)
    kulisse_hinten(r); deck(); turm(); schornstein(); mast(); reling(); back(); deckskram()
    treppe(r)
    aufnahme(); schneidetisch(r); vorfuehrung(r); traverse()
    r.bild('plakat', 'S', 3.3, 1.95, 1.0, 1.4, wort='plakat', rahmen='h_holz_dunkel', rand=0.05)
    r.bild('eisenstein', 'S', 8.6, 1.9, 0.72, 0.88, wort='portret', rahmen='h_holz_dunkel', rand=0.05)
    aufhellung(r, 60, (1.0, 0.95, 0.88))
    kit.flaechenlicht(5.6, 3.9, -4.2, 2.0, 0.6, (0.0, -0.55, -0.83), 130, (1.0, 0.92, 0.8))      # Scheinwerfer auf die Kulisse
    kit.flaechenlicht(1.9, 3.6, -3.2, 0.7, 0.7, (-0.6, -0.65, -0.45), 45, (1.0, 0.88, 0.7))
    kit.flaechenlicht(9.0, 3.4, -2.4, 0.7, 0.7, (0.4, -0.8, -0.3), 30, (0.95, 0.97, 1.0))


def kulisse_hinten(r):
    with ding('dekoratsiya', von=(5.6, -5.6), frei=True):
        bild('meer', (1.7, 0.05, -8.93), (10.2, 0.05, -8.93), (10.2, 3.55, -8.93), (1.7, 3.55, -8.93))
    for x in (1.66, 10.2):
        with ding('dekoratsiya', von=(5.6, -5.6), frei=True):
            kiste('h_brett', x, 0, -8.97, x + 0.07, 3.62, -8.9, r=0)


def deck():
    with ding('paluba', von=(5.6, -3.6), frei=True):
        kiste('ka_deck', 2.5, 0.002, -8.9, 9.3, 0.028, -4.75, r=0)
        kiste('h_holz_dunkel', 2.5, 0.002, -4.752, 9.3, 0.04, -4.7, r=0.006)


def turm():
    cx, cz = 3.9, -7.6
    with ding('bashnya', von=(4.4, -5.6)):
        dreh('ka_stahl', [(0.95, 0), (0.95, 0.95), (0.86, 1.14), (0.5, 1.26), (0, 1.3)], cx, 0.028, cz, 30, scharf=35)
        zylinder('ka_stahl', 1.02, 0.09, cx, 0.028, cz, 30)
        for i in range(18):
            a = i / 18 * math.tau
            kugel('ka_rost', 0.022, cx + 0.95 * math.cos(a), 0.9, cz + 0.95 * math.sin(a), seg=6, ringe=4)
        kiste('ka_schwarz', cx - 0.25, 1.24, cz - 0.2, cx + 0.05, 1.31, cz + 0.1, r=0.02)
    for dx in (-0.24, 0.2):
        with ding('pushka', von=(4.6, -5.4), frei=True):
            a, b = (cx + dx, 0.72, cz + 0.82), (cx + dx + 0.5, 0.86, cz + 2.05)
            m = tuple((p + q) / 2 for p, q in zip(a, b))
            rohr('ka_stahl', [a, m], 0.11, seg=14); rohr('ka_stahl', [m, b], 0.082, seg=14)
            d = [q - p for p, q in zip(a, b)]
            rohr('ka_schwarz', [b, tuple(q + v * 0.05 for q, v in zip(b, d))], 0.095, seg=14)
            kugel('ka_stahl', 0.17, a[0], a[1], a[2] - 0.02, seg=14, ringe=8)


def schornstein():
    x, z = 8.2, -8.2
    with ding('truba', von=(7.6, -6.0)):
        zylinder('ka_stahl', 0.46, 3.4, x, 0.028, z, 26)
        for y in (0.5, 1.7, 2.9):
            zylinder('ka_rost', 0.478, 0.05, x, y, z, 26)
        zylinder('ka_schwarz', 0.49, 0.45, x, 3.35, z, 26)
    with ding('lestnichka', von=(7.6, -6.4), frei=True):
        for s in (-0.13, 0.13):
            rohr('ka_schwarz', [(x + s, 0.1, z + 0.5), (x + s, 3.2, z + 0.5)], 0.015, seg=6)
        for i in range(12):
            rohr('ka_schwarz', [(x - 0.13, 0.3 + i * 0.25, z + 0.5), (x + 0.13, 0.3 + i * 0.25, z + 0.5)], 0.011, seg=5)


def mast():
    x, z = 6.3, -8.35
    with ding('machta', von=(6.3, -6.2), frei=True):
        rohr('h_holz', [(x, 0, z), (x, 4.2, z)], 0.07, seg=14)
        rohr('h_holz', [(x - 0.7, 3.1, z), (x + 0.7, 3.1, z)], 0.028, seg=8)
        kugel('messing', 0.06, x, 4.24, z, seg=10, ringe=6)
    with ding('flag', von=(6.3, -6.2), frei=True):
        for i in range(6):                                                      # wehende Fahne in Falten
            a, b = x + 0.08 + i * 0.17, x + 0.08 + (i + 1) * 0.17
            za, zb = z + 0.07 * math.sin(i * 1.2), z + 0.07 * math.sin((i + 1) * 1.2)
            y = 4.06 - i * 0.012
            bm_quad('ka_rot', (a, y - 0.62, za), (b, y - 0.632, zb), (b, y - 0.012, zb), (a, y, za))


def bm_quad(mat, *ecken):
    import bmesh
    bm = bmesh.new()
    bm.faces.new([bm.verts.new(p) for p in ecken])
    w.fertig(bm, mat)


def reling():
    z = -4.82
    for a, b, rz in ((2.62, 4.7, (3.4, -3.6)), (6.9, 9.2, (7.8, -3.6))):
        with ding('perila', von=rz, frei=True):
            for i in range(5):
                x = a + (b - a) * i / 4
                rohr('ka_schwarz', [(x, 0.03, z), (x, 0.95, z)], 0.018, seg=7); kugel('messing', 0.028, x, 0.97, z, seg=8, ringe=5)
            rohr('h_holz', [(a, 0.94, z), (b, 0.94, z)], 0.03, seg=8)
        with ding('perila', von=rz, frei=True):
            for y in (0.36, 0.64):
                rohr('ka_schwarz', [(a, y, z), (b, y, z)], 0.008, seg=5)
    with ding('krug', von=(3.2, -3.8), frei=True):                               # Rettungsring
        cx, cy = 3.2, 0.62
        punkte = [(cx + 0.27 * math.cos(i / 24 * math.tau), cy + 0.27 * math.sin(i / 24 * math.tau), z + 0.06) for i in range(25)]
        for i in range(6):
            rohr('weiss' if i % 2 else 'ka_rot', punkte[i * 4:i * 4 + 5], 0.065, seg=12)


def back():
    """Die Back der Matrosen mit dem Borschtsch."""
    x1, x2, z1, z2 = 6.35, 7.95, -6.25, -5.55
    kit.tisch('h_brett', x1, z1, x2, z2, y=0.76, wort='stol', von=(6.2, -4.3))
    for z, rz in ((z1 - 0.25, -6.9), (z2 + 0.24, -4.6)):
        with ding('skameyka', von=(6.0, rz)):
            kiste('h_brett', x1 + 0.05, 0.4, z - 0.13, x2 - 0.05, 0.45, z + 0.13, r=0.008)
            for x in (x1 + 0.18, x2 - 0.24):
                kiste('h_holz_dunkel', x, 0.03, z - 0.1, x + 0.06, 0.4, z + 0.1, r=0)
    with ding('kastryulya', von=(6.3, -4.3), frei=True):
        dreh('alu', [(0.15, 0), (0.17, 0.02), (0.17, 0.26), (0.185, 0.275), (0.16, 0.275), (0.155, 0.22), (0, 0.22)], 6.68, 0.762, -6.02, 22)
        for s in (-1, 1):
            rohr('alu', [(6.68 + s * 0.17, 0.98, -6.06), (6.68 + s * 0.23, 0.99, -6.02), (6.68 + s * 0.17, 0.98, -5.98)], 0.01, seg=6, rund=0.02)
        zylinder('ka_rot', 0.152, 0.008, 6.68, 0.98, -6.02, 22)
    for x, z in ((6.85, -5.72), (7.55, -5.74)):
        with ding('borshch', von=(6.6, -4.3), frei=True):
            dreh('porzellan', [(0.07, 0), (0.135, 0.05), (0.145, 0.062), (0.125, 0.06), (0.07, 0.02), (0, 0.02)], x, 0.762, z, 22)
            zylinder('ka_rot', 0.108, 0.006, x, 0.8, z, 20); kugel('weiss', 0.026, x + 0.02, 0.808, z, sy=0.45, seg=8, ringe=5)
            for i in range(3):
                kugel('h_blatt', 0.008, x - 0.03 + i * 0.02, 0.809, z + 0.03, sy=0.4, seg=6, ringe=4)
        with ding('lozhka', von=(6.6, -4.3), frei=True):
            rohr('alu', [(x + 0.23, 0.772, z + 0.12), (x + 0.26, 0.772, z - 0.09)], 0.014, seg=6)
            kugel('alu', 0.048, x + 0.265, 0.775, z - 0.13, sy=0.35, seg=8, ringe=5)
    with ding('khleb', von=(7.6, -4.3), frei=True):
        w.polster('h_leder', 7.1, 0.762, -6.12, 7.42, 0.86, -5.92, r=0.045, wulst=0.01)
        kiste('h_karton', 7.45, 0.762, -6.1, 7.48, 0.85, -5.93, r=0.008)


def deckskram():
    for x, z in ((2.95, -5.35), (3.4, -5.7)):
        with ding('bochka', von=(3.4, -4.0)):
            dreh('h_holz', [(0.21, 0), (0.26, 0.2), (0.275, 0.36), (0.26, 0.52), (0.21, 0.72)], x, 0.028, z, 20)
            for y in (0.1, 0.56):
                zylinder('ka_schwarz', 0.262, 0.035, x, y, z, 20)
    with ding('kanat', von=(4.6, -4.0), frei=True):
        for i in range(5):
            rr = 0.34 - i * 0.022
            rohr('h_korb', [(4.75 + rr * math.cos(k / 20 * math.tau), 0.055 + i * 0.042, -5.5 + rr * math.sin(k / 20 * math.tau)) for k in range(21)], 0.027, seg=7)
    with ding('yakor', von=(8.0, -4.0)):
        x, z = 8.85, -5.35
        rohr('ka_schwarz', [(x, 0.12, z), (x, 1.3, z - 0.2)], 0.055, seg=10)
        rohr('ka_schwarz', [(x - 0.3, 1.05, z - 0.16), (x + 0.3, 1.05, z - 0.16)], 0.033, seg=8)
        rohr('ka_schwarz', [(x + 0.085 * math.cos(k / 12 * math.tau), 1.4 + 0.085 * math.sin(k / 12 * math.tau), z - 0.21) for k in range(13)], 0.022, seg=6)
        bogen = [(x + 0.45 * math.sin(a), 0.55 - 0.45 * math.cos(a), z) for a in (-1.25, -0.85, -0.45, 0, 0.45, 0.85, 1.25)]
        rohr('ka_schwarz', bogen, 0.05, seg=10)
        for s in (-1, 1):
            schlauch('ka_schwarz', [(x + s * 0.42, 0.4, z, 0.1), (x + s * 0.44, 0.55, z, 0.012)], seg=8, flach=0.4)
    with ding('brezent', von=(8.2, -4.2), frei=True):
        w.polster('h_grau', 8.35, 0.03, -7.1, 9.2, 0.28, -6.25, r=0.11, wulst=0.05)
        w.polster('h_grau', 8.45, 0.24, -6.95, 9.1, 0.42, -6.4, r=0.08, wulst=0.035)
    with ding('kolokol', von=(5.4, -6.2), frei=True):
        x, z = 5.35, -8.35
        rohr('ka_schwarz', [(x, 0.03, z), (x, 1.75, z), (x + 0.3, 1.75, z)], 0.028, seg=8, rund=0.08)
        dreh('messing', [(0.17, 0), (0.15, 0.03), (0.11, 0.1), (0.095, 0.22), (0.05, 0.28), (0, 0.29)], x + 0.3, 1.4, z, 22)
        rohr('messing', [(x + 0.3, 1.68, z), (x + 0.3, 1.75, z)], 0.014, seg=6); kugel('ka_schwarz', 0.028, x + 0.3, 1.39, z, seg=8, ringe=5)


def treppe(r):
    """Treppenkulisse an der Westwand: zehn Stufen nach Norden, dahinter die gemalte Hafenstadt."""
    with ding('dekoratsiya', von=(3.0, -4.6), frei=True):
        bild('stadt', (0.02, 0.05, -2.6), (0.02, 0.05, -6.9), (0.02, 3.6, -6.9), (0.02, 3.6, -2.6))
    for i in range(10):
        z2, y = -2.9 - i * 0.33, 0.16 * (i + 1)
        with ding('lestnitsa', von=(2.9, -3.6)):
            kiste('h_creme', 0.12, 0, z2 - 0.33, 1.75, y - 0.035, z2, r=0)
            kiste('h_weissholz', 0.1, y - 0.033, z2 - 0.34, 1.78, y, z2 + 0.012, r=0.006)
    with ding('perila', von=(2.9, -3.6), frei=True, kasten=False):
        a, b = (1.72, 1.05, -2.95), (1.72, 2.5, -5.95)
        rohr('h_weissholz', [a, b], 0.045, seg=8)
        for i in range(6):
            t = i / 5
            x, y, z = (p + (q - p) * t for p, q in zip(a, b))
            rohr('h_weissholz', [(x, y - 0.9, z), (x, y, z)], 0.028, seg=7)
    for i in range(8):
        t = i / 8
        kit.zone('perila', 1.66, 0.95 + 1.45 * t, -3.33 - 3.0 * t, 1.78, 1.2 + 1.45 * t, -2.95 - 3.0 * t, stueck=True, von=(2.9, -3.6))


def scheinwerfer(x, z, ry, y=1.75, rz=None):
    with ding('prozhektor', von=rz, frei=True):
        with gruppe((x, 0, z), ry):
            schlauch('ka_schwarz', [(x, y, z + 0.14, 0.11), (x, y, z, 0.15), (x, y, z - 0.18, 0.2)], seg=18)
            zylinder_vorn(x, y, z - 0.19)
            for s in (-1, 1):
                kiste('ka_schwarz', x + s * 0.21, y - 0.02, z - 0.19, x + s * 0.21 + s * 0.02, y + 0.18, z - 0.03, r=0)
    with ding('shtativ', von=rz):
        rohr('alu', [(x, 0.35, z), (x, y - 0.14, z)], 0.022, seg=8)
        for k in range(3):
            a = k * math.tau / 3 + 0.4
            rohr('alu', [(x, 0.45, z), (x + 0.32 * math.cos(a), 0.0, z + 0.32 * math.sin(a))], 0.018, seg=6)


def zylinder_vorn(x, y, z):
    rohr('h_schirm', [(x, y, z), (x, y, z - 0.015)], 0.17, seg=18)


def aufnahme():
    scheinwerfer(2.5, -3.4, -35, 2.0, (3.3, -2.4))
    scheinwerfer(8.6, -3.7, 35, 1.85, (7.8, -2.6))
    x, z = 4.6, -3.35
    with ding('kamera', von=(4.6, -1.7), frei=True):                             # Holzkamera mit Kurbel
        kiste('h_holz_dunkel', x - 0.14, 1.34, z - 0.2, x + 0.14, 1.68, z + 0.2, r=0.015, seg=2)
        for dz in (-0.09, 0.12):
            rohr('ka_schwarz', [(x - 0.04, 1.82, z + dz), (x + 0.04, 1.82, z + dz)], 0.135, seg=20)
            rohr('messing', [(x - 0.05, 1.82, z + dz), (x + 0.05, 1.82, z + dz)], 0.025, seg=8)
        schlauch('ka_schwarz', [(x, 1.52, z - 0.2, 0.06), (x, 1.52, z - 0.3, 0.07), (x, 1.52, z - 0.38, 0.095)], seg=16)
        kiste('ka_schwarz', x - 0.05, 1.56, z + 0.2, x + 0.05, 1.63, z + 0.3, r=0.01)
        rohr('messing', [(x + 0.14, 1.48, z), (x + 0.2, 1.48, z), (x + 0.2, 1.39, z + 0.03), (x + 0.26, 1.39, z + 0.03)], 0.012, seg=7, rund=0.02)
    with ding('shtativ', von=(4.6, -1.7)):
        kiste('ka_schwarz', x - 0.08, 1.28, z - 0.08, x + 0.08, 1.34, z + 0.08, r=0.01)
        for k in range(3):
            a = k * math.tau / 3 - 0.5
            rohr('h_holz', [(x + 0.04 * math.cos(a), 1.29, z + 0.04 * math.sin(a)), (x + 0.44 * math.cos(a), 0.0, z + 0.44 * math.sin(a))], 0.027, seg=7)
    with ding('kreslo', von=(6.6, -1.2)):                                        # Regiestuhl
        cx, cz = 6.7, -2.55
        for s in (-1, 1):
            rohr('h_holz', [(cx + s * 0.27, 0, cz - 0.2), (cx + s * 0.27, 0.55, cz + 0.2)], 0.022, seg=7)
            rohr('h_holz', [(cx + s * 0.27, 0, cz + 0.2), (cx + s * 0.27, 0.55, cz - 0.2)], 0.022, seg=7)
            rohr('h_holz', [(cx + s * 0.27, 0.52, cz + 0.2), (cx + s * 0.27, 1.05, cz + 0.22)], 0.022, seg=7)
            kiste('h_holz', cx + s * 0.27 - 0.03, 0.72, cz - 0.22, cx + s * 0.27 + 0.03, 0.75, cz + 0.22, r=0.008)
        kiste('h_blau', cx - 0.27, 0.5, cz - 0.19, cx + 0.27, 0.53, cz + 0.2, r=0.008)
        kiste('h_blau', cx - 0.29, 0.82, cz + 0.19, cx + 0.29, 1.03, cz + 0.22, r=0.008)
    with ding('rupor', von=(3.6, -0.9), frei=True):
        schlauch('alu', [(2.18, 0.5, -0.98, 0.022), (2.4, 0.53, -1.02, 0.05), (2.64, 0.57, -1.06, 0.115)], seg=16)
        rohr('ka_rot', [(2.595, 0.563, -1.052), (2.625, 0.567, -1.057)], 0.108, seg=16)
    kit.tisch('h_holz', 3.05, -2.25, 3.85, -1.75, y=0.78, wort='stol', von=(3.4, -0.8))
    with ding('khlopushka', von=(3.4, -0.8), frei=True):
        kiste('ka_schwarz', 3.2, 0.782, -2.02, 3.58, 1.05, -1.985, r=0.004)
        bild('klappe', (3.21, 0.79, -1.983), (3.57, 0.79, -1.983), (3.57, 1.045, -1.983), (3.21, 1.045, -1.983))
        with gruppe((3.39, 0, -2.0), 0):
            kiste('weiss', 3.2, 1.08, -2.02, 3.58, 1.115, -1.985, r=0.004)
            for i in range(4):
                kiste('ka_schwarz', 3.24 + i * 0.095, 1.079, -2.022, 3.285 + i * 0.095, 1.116, -1.983, r=0)
    with ding('yashchik', von=(5.2, -0.9)):
        kiste('h_brett', 2.1, 0, -1.3, 2.75, 0.45, -0.75, r=0.012)
        for y in (0.04, 0.38):
            kiste('h_holz_dunkel', 2.09, y, -1.31, 2.76, y + 0.035, -0.74, r=0)


def schneidetisch(r):
    x1, x2, z1, z2 = 9.75, 10.85, -4.6, -2.9
    kit.tisch('h_holz_dunkel', x1, z1, x2, z2, y=0.8, wort='montazhny_stol', von=(8.7, -3.7))
    for z in (-4.25, -3.3):
        with ding('katushka', von=(8.7, -3.6), frei=True):
            for y in (0.815, 0.87):
                zylinder('alu', 0.2, 0.008, 10.3, y, z, 24)
            zylinder('ka_schwarz', 0.13, 0.047, 10.3, 0.823, z, 22); zylinder('messing', 0.03, 0.07, 10.3, 0.815, z, 10)
    with ding('plyonka', von=(8.7, -3.7), frei=True):
        bild('film', (10.12, 0.806, -3.48), (10.12, 0.806, -4.08), (10.02, 0.806, -4.08), (10.02, 0.806, -3.48))
    for i, z in enumerate((-4.35, -3.95, -3.55, -3.15)):                        # Streifen hängen zum Aussuchen an der Leine
        with ding('plyonka', von=(8.7, -3.7), frei=True):
            h = 1.15 - 0.2 * (i % 2)
            bild('film_haengt', (10.93, 1.95 - h, z - 0.06), (10.93, 1.95 - h, z + 0.05), (10.93, 1.94, z + 0.05), (10.93, 1.94, z - 0.06))
            kiste('h_holz', 10.915, 1.93, z - 0.03, 10.945, 1.99, z + 0.02, r=0)
    with ding('verevka', von=(8.7, -3.7), frei=True):
        rohr('dunkel', [(10.94, 1.99, -4.6), (10.94, 1.97, -2.9)], 0.006, seg=5)
    with ding('nozhnitsy', von=(8.7, -3.7), frei=True):
        for s in (-1, 1):
            rohr('alu', [(9.93, 0.812, -4.42 + s * 0.05), (10.1, 0.812, -4.42 - s * 0.025)], 0.009, seg=5)
            rohr('ka_schwarz', [(9.93 + 0.042 * math.cos(k / 10 * math.tau) - 0.03, 0.812, -4.42 + s * 0.072 + 0.034 * math.sin(k / 10 * math.tau)) for k in range(11)], 0.01, seg=5)
    kit.tischlampe(10.6, 0.8, -3.0, hoch=0.45, wort='lampa', watt=8)
    kit.stuhl('h_holz', 9.3, -3.75, ry=90, wort='stul', von=(8.4, -2.8))
    hoehen = kit.regal('h_eiche', 9.9, 0, -5.75, 10.95, 1.9, -4.8, boeden=3, wort='polka', offen='-x', von=(8.9, -5.0))
    for i, y in enumerate(hoehen[:3]):
        for k in range(3):
            with ding('korobka', von=(8.9, -5.0), frei=True):
                z = -5.55 + k * 0.29 + 0.02 * (i % 2)
                rohr('ka_stahl', [(10.2, y + 0.135, z), (10.29, y + 0.135, z)], 0.132, seg=20)
                kiste('h_papier', 10.197, y + 0.11, z - 0.06, 10.2, y + 0.16, z + 0.06, r=0)


def vorfuehrung(r):
    with ding('ekran', von=(2.2, -1.5), frei=True):
        kiste('weiss', 0.03, 1.0, -2.2, 0.05, 2.5, -0.45, r=0)
        for y in (0.96, 2.5):
            rohr('ka_schwarz', [(0.05, y, -2.26), (0.05, y, -0.39)], 0.022, seg=8)
    kit.tisch('h_holz', 8.7, -1.55, 9.6, -0.95, y=0.82, wort='stol', von=(8.0, -0.9))
    with ding('proektor', von=(8.0, -0.9), frei=True):
        kiste('ka_schwarz', 8.95, 0.86, -1.38, 9.35, 1.1, -1.14, r=0.025, seg=2)
        for x in (9.02, 9.3):
            rohr('ka_stahl', [(x, 1.27, -1.29), (x, 1.27, -1.25)], 0.15, seg=20); kiste('ka_schwarz', x - 0.02, 1.08, -1.28, x + 0.02, 1.27, -1.26, r=0)
        rohr('messing', [(8.95, 0.98, -1.26), (8.83, 0.98, -1.26)], 0.055, seg=14)


def traverse():
    for z in (-3.2, -6.4):
        with ding('balka', von=(5.6, z + 2.2), frei=True):
            for y in (3.92, 4.14):
                rohr('ka_schwarz', [(0.1, y, z), (B - 0.1, y, z)], 0.028, seg=8)
            for i in range(22):
                a = 0.2 + i * 0.49
                rohr('ka_schwarz', [(a, 3.92, z), (a + 0.245, 4.14, z), (a + 0.49, 3.92, z)], 0.012, seg=5)
    for x, z, ry in ((3.2, -3.2, -15), (5.6, -3.2, 0), (8.0, -3.2, 15), (4.4, -6.4, -10), (7.0, -6.4, 10)):
        with ding('lyustra', von=(x, z + 2.3), frei=True):
            rohr('ka_schwarz', [(x, 3.92, z), (x, 3.62, z)], 0.018, seg=6)
            with gruppe((x, 0, z), ry):
                schlauch('ka_schwarz', [(x, 3.6, z + 0.08, 0.11), (x, 3.52, z - 0.06, 0.15), (x, 3.4, z - 0.2, 0.19)], seg=16)
                rohr('h_schirm', [(x, 3.4, z - 0.2), (x, 3.39, z - 0.212)], 0.165, seg=16)
