"""Teppich, Sofa mit Kissen und Wolldecke, Couchtisch mit Fernbedienung, Programmzeitung, Tasse; Sessel und Stehlampe."""
import math

from kit import bild, gruppe
from werkstatt import dreh, kiste, polster, rohr, vorhang, zylinder


def teppich():
    x1, z1, x2, z2 = 1.7, -3.87, 4.7, -1.4
    bild('teppich', (x1, 0.012, z2), (x2, 0.012, z2), (x2, 0.012, z1), (x1, 0.012, z1))
    kiste('w_plaid', x1, 0, z1, x2, 0.0095, z2, r=0)
    for x, s in ((x1, -1), (x2, 1)):                                              # Fransen
        for i in range(48):
            z = z1 + (z2 - z1) * (i + 0.5) / 48
            kiste('w_creme', x, 0.0005, z - 0.009, x + s * 0.055, 0.006, z + 0.009, r=0)


def sofa():
    """x 2,1 … 4,3 · z −2,05 … −1,1, Blick nach Norden, Lehne bis y 0,86."""
    P = 'w_petrol'
    x1, x2 = 2.1, 4.3
    for x in (x1 + 0.12, x2 - 0.12):
        for z in (-1.95, -1.2):
            dreh('w_nuss_dunkel', [(0.018, 0), (0.028, 0.12)], x, 0, z, 10)
    polster(P, x1 + 0.02, 0.12, -2.0, x2 - 0.02, 0.32, -1.12, r=0.03, wulst=0.0, fein=2)
    polster(P, x1 + 0.12, 0.28, -1.36, x2 - 0.12, 0.84, -1.1, r=0.09, wulst=0.012, fein=4)
    for a, b in ((x1, x1 + 0.23), (x2 - 0.23, x2)):
        polster(P, a, 0.14, -2.05, b, 0.63, -1.11, r=0.09, wulst=0.012, fein=4)
    b = (x2 - x1 - 0.46) / 3
    for i in range(3):
        u = x1 + 0.23 + i * b
        polster(P, u + 0.004, 0.3, -2.03, u + b - 0.004, 0.47, -1.36, r=0.055, wulst=0.018, fein=4)
        with gruppe((u, 0.46, -1.4), -10, 'x'):
            polster(P, u + 0.008, 0.45, -1.52, u + b - 0.008, 0.86, -1.35, r=0.07, wulst=0.025, fein=4)
    for x, y, mat, r, k in ((2.5, 0.66, 'w_senf', 14, 0.2), (3.78, 0.65, 'w_rost', -12, 0.2), (3.42, 0.63, 'w_creme', 9, 0.17)):          # Kissen
        with gruppe((x, y, -1.66), r):
            with gruppe((x, y, -1.66), -20, 'x'):
                polster(mat, x - k, y - k, -1.72, x + k, y + k, -1.59, r=0.064, wulst=0.012, fein=5, ohne=())
    # Wolldecke über der östlichen Armlehne
    polster('w_plaid', x2 - 0.25, 0.6, -1.95, x2 + 0.01, 0.655, -1.45, r=0.024, wulst=0.004, fein=3)
    polster('w_plaid', x2 - 0.004, 0.26, -1.95, x2 + 0.022, 0.64, -1.45, r=0.012, wulst=0.003, fein=2)
    for y in (0.34, 0.42):
        kiste('w_creme', x2 + 0.0, y, -1.952, x2 + 0.026, y + 0.022, -1.448, r=0)
    for i in range(20):
        z = -1.94 + 0.48 * i / 19
        kiste('w_creme', x2 + 0.004, 0.2, z - 0.005, x2 + 0.014, 0.27, z + 0.005, r=0)


def tisch():
    """x 2,65 … 3,75 · y 0 … 0,43 · z −3,0 … −2,45."""
    x1, x2, z1, z2 = 2.65, 3.75, -3.0, -2.45
    kiste('w_eiche', x1, 0.395, z1, x2, 0.43, z2, r=0.014, seg=3)
    kiste('w_eiche', x1 + 0.08, 0.13, z1 + 0.06, x2 - 0.08, 0.15, z2 - 0.06, r=0.005)
    for x in (x1 + 0.08, x2 - 0.08):
        for z in (z1 + 0.07, z2 - 0.07):
            dreh('w_nuss_dunkel', [(0.014, 0), (0.024, 0.396)], x, 0, z, 10)
    y = 0.431
    with gruppe((2.88, y, -2.72), 14):                                            # Fernbedienung x 2,85 … 2,91
        kiste('dunkel', 2.853, y, -2.82, 2.907, y + 0.02, -2.62, r=0.007, seg=2)
        zylinder('rot', 0.007, 0.004, 2.866, y + 0.019, -2.805, 8, fase=0)
        dreh('stahl', [(0.017, 0), (0.017, 0.003), (0.009, 0.0035)], 2.88, y + 0.0195, -2.77, 14)
        for i in range(4):
            for j in range(3):
                kiste('weiss', 2.8625 + j * 0.0135, y + 0.018, -2.738 + i * 0.022, 2.8705 + j * 0.0135, y + 0.0225, -2.725 + i * 0.022, r=0)
    with gruppe((3.2, y, -2.7), -7):                                              # Programmzeitung
        for i in range(3):
            kiste('papier', 3.052 + i * 0.002, y + i * 0.0035, -2.908 + i * 0.002, 3.348 - i * 0.001, y + 0.003 + i * 0.0035, -2.492, r=0)
        bild('zeitung', (3.054, y + 0.0118, -2.493), (3.348, y + 0.0118, -2.493), (3.348, y + 0.0118, -2.906), (3.054, y + 0.0118, -2.906))
    cx, cz = 3.55, -2.75                                                          # Tasse Tee mit Untertasse, Schälchen mit Bonbons
    dreh('porzellan', [(0.035, 0), (0.07, 0.011), (0.068, 0.014), (0.034, 0.006), (0, 0.006)], cx, y, cz, 20)
    dreh('porzellan', [(0.022, 0.006), (0.038, 0.03), (0.042, 0.068), (0.039, 0.068), (0.036, 0.058)], cx, y, cz, 18, offen=True); dreh('tee', [(0.0375, 0), (0, 0.0006)], cx, y + 0.06, cz, 16)
    rohr('porzellan', [(cx + 0.038, y + 0.06, cz), (cx + 0.066, y + 0.055, cz), (cx + 0.06, y + 0.026, cz), (cx + 0.034, y + 0.03, cz)], 0.0045, seg=6, rund=0.013)


def sessel():
    """Mitte x 5,3 · z −1,45, zum Fernseher gedreht; belegt x 4,8 … 5,82 · z −1,97 … −0,93 · y 0 … 1,0."""
    R, x, z = 'w_rost', 5.3, -1.45
    with gruppe((x, 0, z), 27):                                                   # Blick nach Norden, dann 27° nach Westen
        for dx in (-0.33, 0.33):
            for dz in (-0.32, 0.32):
                dreh('w_nuss_dunkel', [(0.016, 0), (0.027, 0.14)], x + dx, 0, z + dz, 10)
        polster(R, x - 0.39, 0.14, z - 0.4, x + 0.39, 0.32, z + 0.38, r=0.03, wulst=0.0, fein=2)
        with gruppe((x, 0.3, z + 0.3), -9, 'x'):
            polster(R, x - 0.36, 0.28, z + 0.18, x + 0.36, 0.99, z + 0.37, r=0.085, wulst=0.02, fein=5)
        for s in (-1, 1):
            polster(R, x + s * 0.31 - 0.1, 0.16, z - 0.42, x + s * 0.31 + 0.1, 0.6, z + 0.36, r=0.08, wulst=0.01, fein=4)
        polster(R, x - 0.215, 0.3, z - 0.42, x + 0.215, 0.47, z + 0.2, r=0.055, wulst=0.022, fein=4)
        with gruppe((x, 0.6, z + 0.12), -22, 'x'):
            polster('w_senf', x - 0.17, 0.46, z + 0.04, x + 0.17, 0.76, z + 0.16, r=0.059, wulst=0.012, fein=5, ohne=())


def stehlampe():
    """Mitte x 6,05 · z −1,62, bis y 1,8."""
    x, z = 6.05, -1.62
    dreh('messing', [(0.15, 0), (0.155, 0.012), (0.14, 0.026), (0.03, 0.04), (0.012, 0.07)], x, 0, z, 22)
    rohr('messing', [(x, 0.06, z), (x, 1.74, z)], 0.011, seg=10)
    dreh('w_schirm', [(0.215, 0), (0.135, 0.3)], x, 1.46, z, 26, offen=True)
    dreh('w_creme', [(0.219, 0), (0.215, 0.018)], x, 1.455, z, 26, offen=True); dreh('w_creme', [(0.14, 0), (0.137, 0.014)], x, 1.75, z, 26, offen=True)
    rohr('messing', [(x - 0.09, 1.47, z + 0.13), (x - 0.09, 1.33, z + 0.13)], 0.002, seg=4)


def bau():
    teppich(); sofa(); tisch(); sessel(); stehlampe()
