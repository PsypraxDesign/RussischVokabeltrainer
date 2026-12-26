"""Hörsaal 1 der Universität, hinter der Tür im Foyer: Tafelwand im Westen, ansteigende Reihen nach Osten, Fenster im Norden (Lagen: LIESMICH.md)."""
import math

import bmesh

from kit import bild, gruppe
from werkstatt import dreh, fertig, flaeche, kiste, kugel, polster, rohr, wand_x, wand_z, zylinder

X1, X2, Z1, Z2, H = 2.7, 15.0, -12.8, -5.5, 5.2
REIHEN, TIEF, HOCH, RX = 6, 1.05, 0.2, 8.0
ZA, ZB = -11.7, -6.9                                    # Bänke zwischen den Gängen
FENSTER = (5.2, 8.6, 12.0)
MITTE = -9.1


def bau():
    huelle(); tuer(); fenster(); reihen(); tafelwand(); pult(); lehrertisch(); technik(); kleinkram()


def huelle():
    flaeche('u_parkett', X1, Z1, RX + TIEF, Z2, 0)
    flaeche('u_decke', X1, Z1, X2, Z2, H, unten=True)
    kw = dict(oben='u_wand', unten='u_eiche', hoehe=1.2, leiste='u_eiche_d', sockel=False, h=H)
    wand_x(Z1 - 0.25, Z1, X1 - 0.2, X2 + 0.2, loecher=[(m - 1.0, m + 1.0, 1.7, 4.3) for m in FENSTER], innen=1, **kw)
    wand_x(Z2, Z2 + 0.19, X1 - 0.2, X2 + 0.2, loecher=[(4.1, 5.7, 0, 2.5)], innen=-1, **kw)
    wand_z(X1 - 0.2, X1, Z1, Z2, innen=1, **kw)
    wand_z(X2, X2 + 0.2, Z1, Z2, innen=-1, **kw)
    for z, s in ((Z1, 1), (Z2, -1)):
        kiste('u_stuck', X1, H - 0.28, z - s * 0.002, X2, H + 0.01, z + s * 0.16, r=0.03, seg=2)
    for x, s in ((X1, 1), (X2, -1)):
        kiste('u_stuck', x - s * 0.002, H - 0.278, Z1 + 0.16, x + s * 0.16, H + 0.008, Z2 - 0.16, r=0.03, seg=2)
    for x in (6.0, 9.4, 12.8):                           # Unterzüge
        kiste('u_stuck', x - 0.14, H - 0.24, Z1 + 0.16, x + 0.14, H + 0.009, Z2 - 0.16, r=0.02)
    for a, b in ((X1, 4.0), (5.8, RX)):
        kiste('u_eiche_d', a, 0, Z2 - 0.03, b, 0.14, Z2 + 0.002, r=0.006)
    kiste('u_eiche_d', X1 - 0.002, 0, Z1 + 0.03, X1 + 0.03, 0.14, Z2 - 0.031, r=0.006)
    kiste('u_eiche_d', X1, 0, Z1 - 0.002, RX, 0.14, Z1 + 0.029, r=0.006)


def tuer():
    """Beide Flügel stehen offen, in den Saal geschwenkt; Einfassung auf der Saalseite."""
    for a, b in ((3.98, 4.12), (5.68, 5.82)):
        kiste('u_eiche_d', a, 0, Z2 - 0.05, b, 2.48, Z2 + 0.195, r=0.012)
    kiste('u_eiche_d', 3.98, 2.46, Z2 - 0.052, 5.82, 2.62, Z2 + 0.197, r=0.012)
    for x, s in ((4.125, 1), (5.675, -1)):
        kiste('u_eiche', x, 0.012, Z2 - 0.84, x + s * 0.055, 2.45, Z2 - 0.06, r=0.005)
        for y1, y2 in ((0.18, 0.82), (1.02, 1.62), (1.74, 2.30)):
            for d in (0, 1):
                xx = x + s * 0.052 if d else x + s * 0.003
                r = s if d else -s
                kiste('u_eiche_d', xx, y1, Z2 - 0.73, xx + r * 0.014, y2, Z2 - 0.18, r=0.006)
        for r, xx in ((s, x + s * 0.055), (-s, x)):
            rohr('u_messing', [(xx, 0.92, Z2 - 0.775), (xx + r * 0.05, 0.92, Z2 - 0.775), (xx + r * 0.05, 1.14, Z2 - 0.775), (xx, 1.14, Z2 - 0.775)], 0.011, seg=8, rund=0.025)


def fenster():
    for m in FENSTER:
        a, b = m - 1.0, m + 1.0
        kiste('u_himmel', a - 0.7, 1.2, Z1 - 0.40, b + 0.7, 4.8, Z1 - 0.38, r=0)
        for x1, x2 in ((a, a + 0.08), (m - 0.035, m + 0.035), (b - 0.08, b)):
            kiste('u_stuck', x1, 1.71, Z1 - 0.18, x2, 4.29, Z1 - 0.10, r=0.008)
        for y1, y2 in ((1.7, 1.79), (3.35, 3.42), (4.22, 4.3)):
            kiste('u_stuck', a + 0.079, y1, Z1 - 0.175, b - 0.079, y2, Z1 - 0.105, r=0.008)
        kiste('u_stufe', a - 0.08, 1.64, Z1 - 0.11, b + 0.08, 1.706, Z1 + 0.14, r=0.014, seg=2)


def reihen():
    for i in range(REIHEN):
        x, y = RX + TIEF * i, HOCH * i
        if i:
            kiste('u_parkett', x, y - HOCH, Z1 + 0.001, X2, y, Z2 - 0.001, r=0)
            for a, b in ((Z1 + 0.03, ZA - 0.03), (ZB + 0.03, Z2 - 0.03)):
                kiste('u_messing', x - 0.006, y - 0.03, a, x + 0.03, y + 0.005, b, r=0.003)
        kiste('u_eiche', x, y + 0.64, ZA, x + 0.42, y + 0.67, ZB, r=0.008, seg=2)              # Tischplatte
        kiste('u_eiche_d', x + 0.03, y + 0.002, ZA + 0.02, x + 0.07, y + 0.64, ZB - 0.02, r=0.004)
        for k in range(4):
            a = ZA + 0.09 + k * 1.17
            kiste('u_eiche', x + 0.018, y + 0.10, a, x + 0.034, y + 0.56, a + 1.09, r=0.008)
        for z in (ZA + 0.02, MITTE - 0.2, ZB - 0.06):
            kiste('u_eiche_d', x + 0.069, y + 0.002, z, x + 0.36, y + 0.64, z + 0.04, r=0.004)
            kiste('u_eiche_d', x + 0.60, y + 0.002, z, x + 0.96, y + 0.42, z + 0.04, r=0.004)
        kiste('u_eiche', x + 0.55, y + 0.42, ZA, x + 0.96, y + 0.455, ZB, r=0.012, seg=2)      # Sitzbank
        kiste('u_eiche', x + 0.965, y + 0.50, ZA, x + 0.995, y + 0.88, ZB, r=0.012, seg=2)     # Lehne
        for z in (ZA + 0.05, MITTE, ZB - 0.09):
            kiste('u_eiche_d', x + 0.945, y + 0.40, z, x + 0.966, y + 0.84, z + 0.04, r=0.003)


def tafelwand():
    a, b, w = MITTE - 1.8, MITTE + 1.8, X1
    kiste('u_eiche_d', w - 0.002, 0.96, a - 0.07, w + 0.045, 2.68, b + 0.07, r=0.01)
    bild('kreide', (w + 0.049, 1.03, b), (w + 0.049, 1.03, a), (w + 0.049, 2.61, a), (w + 0.049, 2.61, b))
    kiste('u_eiche', w + 0.044, 0.95, a, w + 0.15, 0.975, b, r=0.004)                          # Ablage
    for i, z in enumerate((-8.35, -8.27, -8.16)):
        kiste('u_papier', w + 0.085, 0.976, z, w + 0.099, 0.990, z + 0.07, r=0.004)            # Kreide
    kiste('u_buch_r', w + 0.065, 0.976, -9.75, w + 0.135, 1.022, -9.59, r=0.01)                 # Schwamm
    rohr('u_stuck', [(w + 0.09, 4.50, MITTE - 1.32), (w + 0.09, 4.50, MITTE + 1.32)], 0.055, seg=14)      # Leinwand
    bild('folie', (w + 0.075, 2.98, MITTE + 1.25), (w + 0.075, 2.98, MITTE - 1.25), (w + 0.075, 4.44, MITTE - 1.25), (w + 0.075, 4.44, MITTE + 1.25))
    kiste('u_papier', w + 0.045, 2.94, MITTE - 1.28, w + 0.073, 4.47, MITTE + 1.28, r=0.002)
    rohr('u_dunkel', [(w + 0.07, 2.925, MITTE - 1.3), (w + 0.07, 2.925, MITTE + 1.3)], 0.017, seg=8)
    kiste('u_eiche_d', w - 0.002, 1.44, -7.03, w + 0.025, 2.30, -5.69, r=0.006)                 # Tabelle
    bild('tabelle', (w + 0.029, 1.48, -5.73), (w + 0.029, 1.48, -6.99), (w + 0.029, 2.26, -6.99), (w + 0.029, 2.26, -5.73))
    kiste('u_eiche', w + 0.031, 0.06, -12.5, w + 0.50, 1.08, -11.35, r=0.008)                    # Schrank mit Globus
    kiste('u_eiche_d', w + 0.04, 0.0, -12.47, w + 0.47, 0.06, -11.38, r=0)
    for z1, z2 in ((-12.46, -11.94), (-11.91, -11.39)):
        kiste('u_eiche_d', w + 0.498, 0.12, z1, w + 0.514, 1.02, z2, r=0.006)
    for z in (-11.98, -11.87):
        kugel('u_messing', 0.016, w + 0.525, 0.6, z, seg=10, ringe=6)
    globus(w + 0.27, 1.08, -11.92)


def globus(x, y, z):
    dreh('u_eiche_d', [(0.11, 0), (0.115, 0.015), (0.04, 0.035), (0.015, 0.05), (0.015, 0.11)], x, y, z, 18)
    kugel('u_meer', 0.17, x, y + 0.31, z, seg=26, ringe=16)
    for la, lo, r in ((20, 60, .10), (45, 90, .12), (5, 20, .08), (-15, 30, .06), (50, 130, .09), (30, 110, .08), (-25, 135, .05), (55, 40, .07), (40, -100, .10), (-10, -60, .08), (60, 170, .06)):
        a, b = math.radians(la), math.radians(lo)                                              # Kontinente: flache Kappen
        kugel('u_blatt', r, x + (0.176 - r) * math.cos(a) * math.sin(b), y + 0.31 + (0.176 - r) * math.sin(a), z + (0.176 - r) * math.cos(a) * math.cos(b), seg=14, ringe=10)
    bogen = [(x, y + 0.31 + 0.195 * math.cos(t), z + 0.195 * math.sin(t)) for t in [math.pi * i / 16 for i in range(17)]]
    rohr('u_messing', bogen, 0.007, seg=6)


def pult():
    """Rednerpult (ка́федра): der Professor steht westlich davon und schaut nach Osten."""
    x, z = 4.35, -7.65
    kiste('u_eiche_d', x - 0.22, 0, z - 0.36, x + 0.24, 0.08, z + 0.36, r=0.006)
    kiste('u_eiche', x + 0.12, 0.08, z - 0.33, x + 0.20, 1.10, z + 0.33, r=0.006)
    for s in (-1, 1):
        kiste('u_eiche', x - 0.18, 0.08, z + s * 0.33, x + 0.121, 1.02, z + s * 0.29, r=0.006)
    kiste('u_eiche_d', x + 0.198, 0.22, z - 0.25, x + 0.214, 0.96, z + 0.25, r=0.008)
    kiste('u_messing', x + 0.212, 0.50, z - 0.09, x + 0.219, 0.68, z + 0.09, r=0.003)
    with gruppe((x, 1.08, z), 9, 'z'):
        kiste('u_eiche', x - 0.24, 1.06, z - 0.38, x + 0.24, 1.095, z + 0.38, r=0.008, seg=2)
        kiste('u_papier', x - 0.13, 1.096, z - 0.15, x + 0.08, 1.104, z + 0.15, r=0)
    dreh('u_dunkel', [(0.035, 0), (0.035, 0.015), (0.012, 0.02)], x + 0.14, 1.12, z + 0.24, 14)
    rohr('u_dunkel', [(x + 0.14, 1.13, z + 0.24), (x + 0.14, 1.33, z + 0.24), (x + 0.03, 1.42, z + 0.17)], 0.007, seg=8, rund=0.08)
    kugel('u_dunkel', 0.032, x + 0.01, 1.435, z + 0.155, seg=14, ringe=9)


def lehrertisch():
    x1, x2, z1, z2 = 4.0, 4.7, -11.4, -9.9
    kiste('u_eiche', x1, 0.73, z1, x2, 0.765, z2, r=0.01, seg=2)
    kiste('u_eiche_d', x2 - 0.10, 0.25, z1 + 0.08, x2 - 0.07, 0.73, z2 - 0.08, r=0.004)
    for x in (x1 + 0.05, x2 - 0.11):
        for z in (z1 + 0.05, z2 - 0.11):
            kiste('u_eiche_d', x, 0, z, x + 0.06, 0.73, z + 0.06, r=0.004)
    kiste('u_stahl', 4.18, 0.766, -10.85, 4.42, 0.782, -10.5, r=0.004)                         # Notebook, Bildschirm nach Westen
    with gruppe((4.42, 0.78, -10.675), -14, 'z'):
        kiste('u_stahl', 4.415, 0.782, -10.85, 4.427, 1.02, -10.5, r=0.003)
        bild('laptop', (4.412, 0.80, -10.84), (4.412, 0.80, -10.51), (4.412, 1.01, -10.51), (4.412, 1.01, -10.84))
    for y, mat, d in ((0.766, 'u_buch_b', 0), (0.803, 'u_buch_r', 0.01)):
        kiste(mat, 4.25 + d, y, -10.28, 4.45 + d, y + 0.035, -10.0, r=0.003)
    dreh('u_stahl', [(0.026, 0), (0.028, 0.004), (0.034, 0.11), (0.031, 0.11), (0.026, 0.012), (0, 0.012)], 4.5, 0.766, -11.1, 16)


def technik():
    rohr('u_dunkel', [(7.3, H, MITTE), (7.3, 4.12, MITTE)], 0.016, seg=8)
    kiste('u_papier', 7.1, 3.96, MITTE - 0.17, 7.5, 4.10, MITTE + 0.17, r=0.02, seg=2)
    rohr('u_dunkel', [(7.105, 4.03, MITTE + 0.06), (7.07, 4.03, MITTE + 0.06)], 0.045, seg=18)
    for x in (4.4, 7.4, 10.5, 13.2):
        for z in (-11.1, -7.2):
            rohr('u_messing', [(x, H, z), (x, 4.42, z)], 0.010, seg=6)
            dreh('u_messing', [(0.03, 0), (0.055, 0.02), (0.02, 0.05)], x, 4.40, z, 14)
            kugel('u_kugel', 0.17, x, 4.25, z, seg=18, ringe=11)


# (Reihe, z) der Studierenden – dieselbe Liste wie in ../universitet/flaechen.py (SITZE)
SITZE = [(0, -8.0), (0, -10.3), (1, -7.4), (1, -9.2), (2, -8.5), (2, -10.9), (3, -9.8)]


def kleinkram():
    for n, (i, z) in enumerate(SITZE):
        x, y = RX + TIEF * i, HOCH * i + 0.67
        kiste('u_papier', x + 0.08, y + 0.001, z - 0.16, x + 0.29, y + 0.009, z - 0.004, r=0); kiste('u_papier', x + 0.08, y + 0.001, z + 0.004, x + 0.29, y + 0.009, z + 0.16, r=0)
        rohr('u_buch_b', [(x + 0.10, y + 0.014, z + 0.05), (x + 0.22, y + 0.014, z + 0.10)], 0.004, seg=6)
        kiste('u_buch_r' if n % 2 else 'u_buch_b', x + 0.07, y, z + 0.24, x + 0.30, y + 0.03, z + 0.41, r=0.003)
    polster('u_mantel1', 8.18, 0.0, -6.78, 8.42, 0.42, -6.46, r=0.07, wulst=0.01)               # Rucksack im Gang
    polster('u_mantel1', 8.09, 0.05, -6.73, 8.20, 0.23, -6.51, r=0.03, wulst=0.006)
    rohr('u_dunkel', [(8.30, 0.40, -6.67), (8.30, 0.48, -6.64), (8.30, 0.48, -6.60), (8.30, 0.40, -6.57)], 0.009, seg=6, rund=0.02)
