"""Nordwand: Bücherschrank mit Büchern, Globus und Uhr, Lowboard mit Matrjoschkas, Fernseher (Gehäuse), Kommode mit Samowar, Zimmerpalme."""
import math
import random

from kit import bild_wand, blatt, dreh_bild
from werkstatt import dreh, drehe, kiste, kugel, rohr, zylinder

Z1 = -5.6
BUCH = ['buch_blau', 'buch_rot', 'w_plaid', 'w_senf', 'w_petrol', 'w_creme', 'tasche_gruen', 'w_rost']


def schrank():
    """x 0,12 … 1,62 · y 0 … 2,15 · z −5,6 … −5,24: unten zwei Türen, darüber vier Fächer."""
    x1, x2, zv, h = 0.12, 1.62, -5.24, 2.15
    N = 'w_nuss'
    kiste(N, x1 + 0.02, 0, Z1 + 0.02, x2 - 0.02, 0.08, zv - 0.03, r=0)
    kiste(N, x1, 0.08, Z1 + 0.005, x1 + 0.035, h - 0.05, zv, r=0.004); kiste(N, x2 - 0.035, 0.08, Z1 + 0.005, x2, h - 0.05, zv, r=0.004)
    kiste('w_nuss_dunkel', x1 + 0.03, 0.08, Z1 + 0.005, x2 - 0.03, h - 0.05, Z1 + 0.025, r=0)
    kiste(N, x1 - 0.025, h - 0.05, Z1 + 0.005, x2 + 0.025, h, zv + 0.025, r=0.012, seg=2)
    m = (x1 + x2) / 2
    kiste(N, x1 + 0.034, 0.08, Z1 + 0.02, x2 - 0.034, 0.11, zv - 0.002, r=0.002)
    kiste(N, x1 - 0.004, 0.6, Z1 + 0.02, x2 + 0.004, 0.635, zv + 0.012, r=0.006)
    for u, v in ((x1 + 0.038, m - 0.003), (m + 0.003, x2 - 0.038)):
        kiste(N, u, 0.115, zv - 0.022, v, 0.596, zv - 0.002, r=0.003); kiste('w_nuss_dunkel', u + 0.07, 0.185, zv - 0.004, v - 0.07, 0.526, zv + 0.006, r=0.005)
    for x in (m - 0.035, m + 0.035):
        kugel('messing', 0.014, x, 0.36, zv + 0.012, seg=10, ringe=6)
    boden = [0.635, 1.0, 1.365, 1.73]
    for y in boden[1:]:
        kiste(N, x1 + 0.034, y - 0.025, Z1 + 0.02, x2 - 0.034, y, zv - 0.012, r=0.002)
    z = random.Random(8)
    luecken = {1: (1.05, 1.58), 2: (0.16, 0.5)}                # Platz für Globus (Fach 2) und Uhr (Fach 3)
    for f, y in enumerate(boden):
        x = x1 + 0.045
        while x < x2 - 0.09:
            if f in luecken and luecken[f][0] - 0.04 < x < luecken[f][1]:
                x = luecken[f][1]
                continue
            d, hh, t = z.uniform(0.024, 0.052), z.uniform(0.21, 0.3), z.uniform(0.17, 0.22)
            mat = z.choice(BUCH)
            kiste(mat, x, y + 0.001, zv - 0.03 - t, x + d, y + hh, zv - 0.03, r=0.003)
            if z.random() < 0.6:
                for q in (0.2, 0.78):
                    kiste('messing', x + 0.002, y + hh * q, zv - 0.031, x + d - 0.002, y + hh * q + 0.008, zv - 0.0285, r=0)
            x += d + 0.0015
            if z.random() < 0.05:
                x += 0.05
    gx, gy, gz = 1.31, boden[1], -5.38                                                          # Globus
    dreh('w_nuss_dunkel', [(0.07, 0), (0.07, 0.012), (0.02, 0.025), (0.012, 0.05)], gx, gy + 0.001, gz, 14)
    prof = [(0.105 * math.sin(math.pi * i / 12), -0.105 * math.cos(math.pi * i / 12)) for i in range(13)]
    drehe(dreh_bild('globus', prof, gx, gy + 0.17, gz, 20, blick=-60), (gx, gy + 0.17, gz), 'z', -18)
    rohr('messing', [(gx + 0.118 * math.sin(a), gy + 0.17 + 0.118 * math.cos(a), gz) for a in [q * math.pi / 10 - 0.3 for q in range(11)]], 0.005, seg=6)
    ux, uy = 0.33, boden[2]                                                                       # Stapel liegender Bücher mit Vase
    for i, mat in enumerate(('buch_rot', 'w_senf', 'buch_blau')):
        kiste(mat, ux - 0.13 + i * 0.01, uy + 0.001 + i * 0.036, -5.5, ux + 0.13 - i * 0.012, uy + 0.034 + i * 0.036, -5.3, r=0.003)
    dreh_bild('gzhel', [(0.03, 0), (0.05, 0.03), (0.052, 0.07), (0.03, 0.12), (0.024, 0.14), (0.032, 0.155)], ux, uy + 0.11, -5.4, 14)


def lowboard():
    """x 1,9 … 4,5 · y 0 … 0,55 · z −5,6 … −5,14; darauf stellt die App die Hüllen (x 2,44 … 3,96)."""
    x1, x2, zv = 1.9, 4.5, -5.14
    kiste('w_nuss', x1, 0.12, Z1 + 0.025, x2, 0.52, zv - 0.012, r=0.006)
    kiste('w_nuss', x1 - 0.015, 0.52, Z1 + 0.022, x2 + 0.015, 0.55, zv, r=0.008, seg=2)
    for x in (x1 + 0.12, x2 - 0.12):
        for z in (Z1 + 0.1, zv - 0.07):
            dreh('messing', [(0.012, 0), (0.02, 0.12)], x, 0, z, 10)
    n, b = 4, (x2 - x1 - 0.03) / 4
    for i in range(n):
        u = x1 + 0.015 + i * b
        kiste('w_nuss_dunkel' if i in (1, 2) else 'w_nuss', u + 0.004, 0.135, zv - 0.016, u + b - 0.004, 0.508, zv + 0.002, r=0.004)
        if i in (1, 2):                                                                        # Lamellen vor den Geräten
            for k in range(9):
                y = 0.155 + k * 0.039
                kiste('w_nuss', u + 0.02, y, zv - 0.002, u + b - 0.02, y + 0.02, zv + 0.008, r=0.003)
        else:
            kiste('messing', u + b / 2 - 0.08, 0.46, zv, u + b / 2 + 0.08, 0.472, zv + 0.02, r=0.004)
    for x, s, bl in ((4.09, 1.0, -12), (4.24, 0.76, 4), (4.35, 0.56, 14)):                       # Matrjoschkas
        dreh_bild('matr', [(0.05 * s, 0), (0.064 * s, 0.02 * s), (0.07 * s, 0.07 * s), (0.062 * s, 0.115 * s), (0.043 * s, 0.145 * s), (0.044 * s, 0.17 * s), (0.041 * s, 0.195 * s), (0.026 * s, 0.218 * s), (0.0, 0.226 * s)], x, 0.551, -5.3, 18, blick=bl)
    x, y, z = 2.14, 0.551, -5.33                                                                # kleiner Topf mit Sukkulente
    dreh('w_ton', [(0.05, 0), (0.066, 0.085), (0.072, 0.085), (0.072, 0.105), (0.06, 0.105), (0.058, 0.092), (0, 0.092)], x, y, z, 14)
    for ring, (l, hb, k) in enumerate(((0.1, 0.45, 8), (0.075, 1.0, 7), (0.05, 1.8, 5))):
        for i in range(k):
            blatt(x, y + 0.09 + ring * 0.01, z, i * 360 / k + ring * 25, l, 0.035, hebung=hb, bogen=0.35, teile=3)


def fernseher():
    """Gehäuse: x 2,06 … 4,34 · y 0,84 … 2,16 · z −5,6 … −5,54; die Bildfläche (2,2 × 1,24, Mitte 3,2 / 1,5) setzt die App bei z −5,535."""
    kiste('dunkel', 2.7, 1.2, Z1, 3.7, 1.8, Z1 + 0.03, r=0)
    kiste('w_klavier', 2.06, 0.84, Z1 + 0.025, 4.34, 2.16, Z1 + 0.062, r=0.008, seg=2)
    kiste('stahl', 3.12, 0.853, Z1 + 0.06, 3.28, 0.862, Z1 + 0.066, r=0)


def kommode():
    """x 4,85 … 5,8 · y 0 … 0,86 · z −5,6 … −5,16; darauf Tablett mit Samowar, Teekanne, zwei Tassen."""
    x1, x2, zv = 4.85, 5.8, -5.16
    kiste('w_nuss', x1, 0.09, Z1 + 0.025, x2, 0.83, zv - 0.01, r=0.005); kiste('w_nuss_dunkel', x1 - 0.015, 0.83, Z1 + 0.022, x2 + 0.015, 0.86, zv + 0.012, r=0.009, seg=2)
    for x in (x1 + 0.05, x2 - 0.05):
        for z in (Z1 + 0.08, zv - 0.055):
            dreh('w_nuss_dunkel', [(0.018, 0), (0.032, 0.05), (0.028, 0.09)], x, 0, z, 10)
    for i in range(3):
        y = 0.115 + i * 0.236
        kiste('w_nuss', x1 + 0.03, y, zv - 0.014, x2 - 0.03, y + 0.222, zv + 0.004, r=0.005)
        kiste('w_nuss_dunkel', x1 + 0.055, y + 0.025, zv + 0.002, x2 - 0.055, y + 0.197, zv + 0.008, r=0.004)
        for x in (5.09, 5.56):
            rohr('messing', [(x - 0.045, y + 0.115, zv + 0.006), (x - 0.04, y + 0.1, zv + 0.024), (x + 0.04, y + 0.1, zv + 0.024), (x + 0.045, y + 0.115, zv + 0.006)], 0.005, seg=6)
    # Tablett
    x, y, z = 5.32, 0.861, -5.38
    kiste('rot', 4.98, y, -5.55, 5.72, y + 0.012, -5.2, r=0.005); kiste('messing', 4.99, y + 0.011, -5.54, 5.71, y + 0.014, -5.21, r=0)
    y += 0.0145
    # Samowar (x 5,03 … 5,35)
    sx = 5.18
    kiste('messing', sx - 0.075, y, z - 0.075, sx + 0.075, y + 0.02, z + 0.075, r=0.006)
    dreh('messing', [(0.055, 0.018), (0.035, 0.035), (0.03, 0.06), (0.06, 0.09), (0.092, 0.14), (0.108, 0.21), (0.106, 0.28), (0.112, 0.285), (0.112, 0.3), (0.095, 0.315), (0.055, 0.345), (0.05, 0.36), (0.05, 0.385), (0.066, 0.39), (0.066, 0.4)], sx, y, z, 22, scharf=45)
    for s in (-1, 1):
        rohr('messing', [(sx + s * 0.1, y + 0.19, z), (sx + s * 0.15, y + 0.19, z), (sx + s * 0.15, y + 0.26, z), (sx + s * 0.1, y + 0.26, z)], 0.007, rund=0.03)
    rohr('messing', [(sx, y + 0.12, z + 0.07), (sx, y + 0.12, z + 0.15), (sx, y + 0.095, z + 0.15)], 0.009, rund=0.02); kiste('messing', sx - 0.02, y + 0.13, z + 0.115, sx + 0.02, y + 0.145, z + 0.121, r=0.002)
    dreh_bild('gzhel', [(0.032, 0), (0.05, 0.015), (0.058, 0.045), (0.05, 0.075), (0.03, 0.09)], sx, y + 0.4, z, 16)       # Teekännchen obenauf
    dreh_bild('gzhel', [(0.03, 0), (0.014, 0.014), (0.006, 0.02), (0.009, 0.03), (0.0, 0.036)], sx, y + 0.49, z, 12)
    rohr('porzellan', [(sx + 0.052, y + 0.44, z), (sx + 0.075, y + 0.46, z), (sx + 0.088, y + 0.49, z)], 0.008, seg=7)
    rohr('porzellan', [(sx - 0.05, y + 0.425, z), (sx - 0.085, y + 0.43, z), (sx - 0.085, y + 0.47, z), (sx - 0.045, y + 0.475, z)], 0.005, seg=6, rund=0.02)
    for cx, cz in ((5.45, -5.3), (5.6, -5.42)):                                                # Tassen mit Untertasse
        dreh('porzellan', [(0.03, 0), (0.062, 0.01), (0.06, 0.013), (0.03, 0.006), (0, 0.006)], cx, y, cz, 18)
        dreh_bild('gzhel', [(0.02, 0), (0.034, 0.02), (0.04, 0.055)], cx, y + 0.007, cz, 16); dreh('tee', [(0.036, 0), (0, 0.0006)], cx, y + 0.053, cz, 14)
        rohr('porzellan', [(cx + 0.036, y + 0.05, cz), (cx + 0.06, y + 0.045, cz), (cx + 0.055, y + 0.022, cz), (cx + 0.031, y + 0.024, cz)], 0.004, seg=6, rund=0.012)
    bild_wand('still', 'N', 5.32, 1.78, 0.7, 0.56, Z1)


def palme():
    """Ecke Nordost: Übertopf und Palme, Mitte x 6,1 · z −5,24, bis y 1,95."""
    x, z = 6.09, -5.27
    dreh('w_creme', [(0.12, 0), (0.165, 0.32), (0.175, 0.33), (0.175, 0.36), (0.155, 0.36), (0.15, 0.33), (0, 0.33)], x, 0, z, 18)
    for i, (dx, dz, h) in enumerate(((0.0, 0.0, 1.35), (-0.04, 0.03, 1.05), (0.03, 0.04, 0.8))):
        rohr('w_rinde', [(x + dx, 0.32, z + dz), (x + dx * 2, 0.32 + h * 0.5, z + dz * 2), (x + dx * 2.5, h, z + dz * 2.5)], 0.012, seg=6)
        for k in range(8):
            w = k * 45 + i * 20
            l = 0.42 - 0.05 * (k % 3)
            wx, wz = math.sin(math.radians(w)), math.cos(math.radians(w))
            weit = min(l, (6.37 - x) / wx if wx > 0.05 else 9, (-5.56 - z) / wz if wz < -0.05 else 9)     # nicht durch die Wand
            blatt(x + dx * 2.5, h, z + dz * 2.5, w, max(0.16, weit), 0.075, hebung=1.0 + 0.25 * (k % 2), bogen=1.0, teile=5)


def bau():
    schrank(); lowboard(); fernseher(); kommode(); palme()
