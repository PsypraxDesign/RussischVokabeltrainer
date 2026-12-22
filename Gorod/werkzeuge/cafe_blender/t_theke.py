"""Rote Theke mit Marmorplatte und Kuchenauslage, darauf Kaffeemaschine, Tasse, Tortenglocke, alte Kasse; dahinter der niedrige Schrank."""
import math

import speisen_formen as F
from kit import Z1, bild, dreh_bild, gruppe, rohr, scheibe
from werkstatt import dreh, kiste, kugel, polster, zylinder

TX1, TX2, TZ1, TZ2, TOP = 1.95, 5.85, -4.75, -4.15, 1.06
AX1, AX2, AY1, AY2 = 2.95, 4.75, 0.34, 0.93        # Öffnung der Auslage


def theke():
    R = 'c_theke'
    kiste('c_vert_d', TX1 + 0.03, 0, TZ1 + 0.03, TX2 - 0.03, 0.1, TZ2 - 0.03, r=0)
    kiste('c_marmor', TX1 - 0.04, TOP - 0.035, TZ1 - 0.04, TX2 + 0.04, TOP, TZ2 + 0.05, r=0.01, seg=2)
    kiste('messing', TX1 - 0.01, TOP - 0.062, TZ1 + 0.01, TX2 + 0.01, TOP - 0.036, TZ2 + 0.012, r=0.005)
    y2 = TOP - 0.063
    for a, b in ((TX1, AX1), (AX2, TX2)):
        kiste(R, a, 0.1, TZ1, b, y2, TZ2, r=0.004)
    kiste(R, AX1 - 0.001, 0.1, TZ1 + 0.001, AX2 + 0.001, AY1, TZ2 - 0.0005, r=0); kiste(R, AX1 - 0.001, AY2, TZ1 + 0.001, AX2 + 0.001, y2, TZ2 - 0.0005, r=0)
    kiste(R, AX1 - 0.001, AY1, TZ1 + 0.001, AX2 + 0.001, AY2, TZ1 + 0.03, r=0)
    kiste('c_lack', AX1, AY1, TZ1 + 0.03, AX2, AY2, TZ1 + 0.036, r=0)                                   # helle Rückwand
    kiste('c_marmor', AX1, AY1, TZ1 + 0.036, AX2, AY1 + 0.012, TZ2 - 0.004, r=0); kiste('glas', AX1, 0.642, TZ1 + 0.06, AX2, 0.65, TZ2 - 0.05, r=0.002)
    kiste('leuchte', AX1 + 0.05, AY2 - 0.014, TZ2 - 0.09, AX2 - 0.05, AY2 - 0.002, TZ2 - 0.06, r=0.003)
    for p in ((AX1 - 0.03, AY1 - 0.03, AX2 + 0.03, AY1), (AX1 - 0.03, AY2, AX2 + 0.03, AY2 + 0.03), (AX1 - 0.03, AY1, AX1, AY2), (AX2, AY1, AX2 + 0.03, AY2)):
        kiste('messing', p[0], p[1], TZ2 - 0.004, p[2], p[3], TZ2 + 0.014, r=0.004)
    for a, b in ((TX1 + 0.07, TX1 + 0.48), (TX1 + 0.53, AX1 - 0.07), (AX2 + 0.07, AX2 + 0.55), (AX2 + 0.6, TX2 - 0.07)):       # Felder
        kiste('messing', a, 0.2, TZ2 - 0.003, b, 0.9, TZ2 + 0.007, r=0.003); kiste(R, a + 0.014, 0.214, TZ2 - 0.002, b - 0.014, 0.886, TZ2 + 0.012, r=0.006)
    rohr('messing', [(TX1 + 0.06, 0.17, TZ2 + 0.1), (TX2 - 0.06, 0.17, TZ2 + 0.1)], 0.016, seg=10)        # Fußstange
    for x in (TX1 + 0.1, 2.9, 3.85, 4.8, TX2 - 0.1):
        rohr('messing', [(x, 0.17, TZ2), (x, 0.17, TZ2 + 0.1)], 0.009, seg=6)


def auslage():
    y0, y1, z = AY1 + 0.013, 0.651, -4.42
    for x, was in ((3.22, F.torte_rund), (3.66, F.pirog_rund), (4.1, F.beerentorte), (4.5, F.torte_rund)):
        scheibe('tellerrand', x, y0, z, 0.165); was(x, y0 + 0.009, z)
    for i in range(3):
        F.kruassan(3.16 + i * 0.15, y1 + 0.008, z + 0.02, 0.72, 35)
    for i in range(3):
        F.pirozhnoe(3.72 + i * 0.14, y1 + 0.002, z + 0.03, i)
    for i in range(3):
        F.bulochka(4.2 + i * 0.16, y1 + 0.002, z + 0.02)


def kaffeemaschine():
    """x 2,08 … 2,78 · y 1,06 … 1,56; Vorderseite zeigt zu den Gästen."""
    y, a, b, z1, z2 = TOP, 2.08, 2.78, -4.72, -4.28
    kiste('c_silber', a, y + 0.03, z1, b, y + 0.12, z2, r=0.012, seg=2); kiste('dunkel', a + 0.03, y + 0.118, z1 + 0.2, b - 0.03, y + 0.127, z2 - 0.02, r=0.003)
    kiste('c_silber', a, y + 0.12, z1, b, y + 0.34, z1 + 0.2, r=0.01); kiste('c_theke', a - 0.012, y + 0.3, z1 - 0.005, b + 0.012, y + 0.47, z2 - 0.04, r=0.03, seg=3)
    kiste('messing', a - 0.016, y + 0.372, z1 + 0.03, b + 0.016, y + 0.384, z2 - 0.034, r=0.004)
    for x in (a + 0.09, b - 0.09):
        for z in (z1 + 0.06, z2 - 0.06):
            zylinder('dunkel', 0.022, 0.03, x, y, z, 10)
    for x in (a + 0.2, b - 0.2):                                                                        # Brühgruppen mit Siebträger
        dreh('chrom', [(0.036, 0), (0.042, 0.01), (0.042, 0.05), (0.034, 0.062)], x, y + 0.245, z2 - 0.13, 16)
        rohr('dunkel', [(x, y + 0.262, z2 - 0.1), (x, y + 0.25, z2 + 0.03)], 0.012, seg=8); rohr('chrom', [(x - 0.014, y + 0.245, z2 - 0.13), (x - 0.014, y + 0.215, z2 - 0.13)], 0.006, seg=6); rohr('chrom', [(x + 0.014, y + 0.245, z2 - 0.13), (x + 0.014, y + 0.215, z2 - 0.13)], 0.006, seg=6)
        dreh('porzellan', [(0.02, 0), (0.03, 0.02), (0.034, 0.05), (0.031, 0.05), (0.018, 0.008), (0, 0.006)], x, y + 0.128, z2 - 0.13, 14)
    for x in (a + 0.05, b - 0.05):                                                                      # Dampfrohre
        rohr('chrom', [(x, y + 0.32, z2 - 0.045), (x, y + 0.3, z2 - 0.01), (x, y + 0.16, z2 + 0.0)], 0.006, seg=6, rund=0.02)
    m = (a + b) / 2
    rohr('messing', [(m, y + 0.43, z2 - 0.04), (m, y + 0.43, z2 - 0.026)], 0.032, seg=18); rohr('weiss', [(m, y + 0.43, z2 - 0.03), (m, y + 0.43, z2 - 0.022)], 0.025, seg=18)
    for d in (-0.2, -0.13, 0.13, 0.2):
        rohr('leuchte' if d == 0.2 else 'messing', [(m + d, y + 0.43, z2 - 0.042), (m + d, y + 0.43, z2 - 0.028)], 0.012, seg=10)
    rohr('messing', [(a + 0.02, y + 0.51, z1 + 0.03), (b - 0.02, y + 0.51, z1 + 0.03), (b - 0.02, y + 0.51, z2 - 0.07), (a + 0.02, y + 0.51, z2 - 0.07), (a + 0.02, y + 0.51, z1 + 0.03)], 0.006, seg=6)
    for x in (a + 0.02, m, b - 0.02):
        rohr('messing', [(x, y + 0.465, z2 - 0.07), (x, y + 0.51, z2 - 0.07)], 0.005, seg=5)
    for i in range(5):
        for h in range(2):
            dreh('porzellan', [(0.03, 0), (0.026, 0.03), (0.018, 0.045), (0, 0.046)], a + 0.11 + i * 0.12, y + 0.471 + h * 0.024, z1 + 0.18 + 0.05 * (i % 2), 12)


def tasse(x, y, z, q=1.0, inhalt='s_kaffee', blick=0):
    """Gschel-Tasse mit Untertasse, Henkel nach Osten."""
    scheibe('tellerrand', x, y, z, 0.075 * q, seg=22)
    dreh_bild('gzhel', [(0.024 * q, 0.009), (0.036 * q, 0.026 * q), (0.043 * q, 0.07 * q)], x, y, z, 18, blick=blick)
    dreh('porzellan', [(0.043 * q, 0.07 * q), (0.0415 * q, 0.072 * q), (0.038 * q, 0.062 * q)], x, y, z, 18, offen=True); dreh(inhalt, [(0.0388 * q, 0.0615 * q), (0, 0.0618 * q)], x, y, z, 18)
    rohr('buch_blau', [(x + 0.04 * q, y + 0.06 * q, z), (x + 0.068 * q, y + 0.06 * q, z), (x + 0.064 * q, y + 0.03 * q, z), (x + 0.036 * q, y + 0.028 * q, z)], 0.0045 * q, seg=6, rund=0.015 * q)


def tortenglocke():
    x, y, z = 4.55, TOP, -4.47
    dreh('messing', [(0.09, 0), (0.09, 0.01), (0.025, 0.03), (0.02, 0.1), (0.04, 0.12)], x, y, z, 20); dreh('c_marmor', [(0.15, 0.12), (0.17, 0.125), (0.17, 0.138), (0.0, 0.139)], x, y, z, 28)
    F.torte_rund(x, y + 0.14, z, 0.85)
    for i in range(5):
        a = i * 1.257; kugel('s_marmelade', 0.013, x + 0.08 * math.sin(a), y + 0.14 + 0.093, z + 0.08 * math.cos(a), seg=8, ringe=5)


def kasse():
    """Alte Registrierkasse x 5,08 … 5,52 · y 1,06 … 1,58, Tasten zu den Gästen."""
    x, y, z, M = 5.3, TOP, -4.45, 'messing'
    kiste('c_vert', x - 0.22, y, z - 0.18, x + 0.22, y + 0.13, z + 0.2, r=0.008, seg=2); kiste('c_vert_d', x - 0.18, y + 0.025, z + 0.198, x + 0.18, y + 0.108, z + 0.207, r=0.003); kugel(M, 0.014, x, y + 0.067, z + 0.217, seg=10, ringe=6)
    kiste(M, x - 0.2, y + 0.13, z - 0.17, x + 0.2, y + 0.37, z - 0.02, r=0.02, seg=3)
    for i in range(3):                                                                                  # Tastenstufen
        kiste(M, x - 0.185 + 0.002 * i, y + 0.129 - 0.001 * i, z - 0.03 - 0.003 * i, x + 0.185 - 0.002 * i, y + 0.17 + 0.05 * (2 - i), z + 0.03 + 0.05 * i, r=0.008)
        for j in range(8):
            u = x - 0.154 + j * 0.044; h = y + 0.17 + 0.05 * (2 - i); w = z + 0.008 + 0.05 * i
            zylinder('dunkel', 0.004, 0.016, u, h - 0.002, w, 4); zylinder('weiss' if (i + j) % 4 else 'c_theke', 0.014, 0.007, u, h + 0.013, w, 9)
    kiste(M, x - 0.13, y + 0.365, z - 0.15, x + 0.13, y + 0.5, z - 0.05, r=0.02, seg=3); bild('kassenschild', (x - 0.09, y + 0.385, z - 0.0485), (x + 0.09, y + 0.385, z - 0.0485), (x + 0.09, y + 0.485, z - 0.0485), (x - 0.09, y + 0.485, z - 0.0485))
    rohr(M, [(x + 0.2, y + 0.22, z - 0.09), (x + 0.245, y + 0.22, z - 0.09), (x + 0.25, y + 0.36, z - 0.02)], 0.008, rund=0.02); kugel('c_theke', 0.02, x + 0.25, y + 0.375, z - 0.012, seg=12, ringe=8)


def schrank():
    """Niedriger Schrank hinter der Theke: x 2,3 … 5,8 · y 0 … 0,92 · z bis −5,6."""
    kiste('c_vert', 2.3, 0.0, Z1 + 0.045, 5.8, 0.88, -5.62, r=0.004); kiste('c_marmor', 2.28, 0.88, Z1 + 0.042, 5.82, 0.915, -5.59, r=0.008)
    for i in range(6):
        u = 2.32 + i * 0.58; kiste('c_vert_d', u + 0.03, 0.12, -5.622, u + 0.55, 0.84, -5.608, r=0.006); kugel('messing', 0.013, u + (0.5 if i % 2 == 0 else 0.08), 0.5, -5.6, seg=8, ringe=5)
    for i, x in enumerate((2.55, 2.68)):
        for j in range(5):
            dreh('porzellan', [(0.06, 0), (0.1, 0.012), (0.098, 0.015), (0.0, 0.006)], x + 0.12 * i, 0.916 + j * 0.011, -5.8, 18)
    dreh('dunkel', [(0.055, 0), (0.06, 0.01), (0.05, 0.16), (0.055, 0.17)], 5.2, 0.916, -5.8, 14); dreh('glas_braun', [(0.05, 0.17), (0.085, 0.28), (0.085, 0.31), (0, 0.312)], 5.2, 0.916, -5.8, 14)      # Kaffeemühle
    for i, m in enumerate(('buch_rot', 'c_schirm', 'messing')):
        zylinder(m, 0.05, 0.15, 5.42 + i * 0.115, 0.916, -5.8, 16); zylinder('dunkel', 0.052, 0.014, 5.42 + i * 0.115, 1.067, -5.8, 16)


def bau():
    theke(); auslage(); kaffeemaschine(); tasse(2.98, TOP + 0.001, -4.36, 1.25); tortenglocke(); kasse(); schrank()
