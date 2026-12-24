"""Ein Abschnitt (4,8 m) des Metrowagens: eine Tür je Seite in der Mitte, daneben halbe Sitzbänke. Vier Abschnitte = ein Wagen.
Boden y = 0 (wie der Bahnsteig), Gleismitte z = 0, Türöffnung x = −0,75 … 0,75, Bahnsteigseite z = −1,35. Türblätter, Scheiben und Bildschirme baut die App."""
import math

import stoffe
import werkstatt as w
from werkstatt import dreh, flaeche, flaechenlicht, kiste, polster, rohr

L = 2.4
AUGEN = [(-2.3, -0.75, 2.3, 0.75), (-2.3, -4.0, 2.3, -1.8)]
RASTER = 0.6
GROESSE = 1536
SCHAU = 4.8
GROB = dict(w_unten=0.3, w_blech=0.6, w_blau=0.6, w_schwarz=0.4)


def wand(s):
    z = lambda v: v * s                                         # s = −1 Bahnsteigseite, +1 Gegenseite
    ti, ta = 1.24, 1.35                                         # innen, außen
    for v in (-1, 1):
        a = lambda *q: (q[0] * v, q[1], z(q[2]), q[3] * v, q[4], z(q[5]))
        # innen: Brüstung, Pfosten, Sturz
        kiste('w_innen', *a(0.75, 0, ti, L, 0.92, ti + 0.02), r=0)
        kiste('w_innen', *a(0.75, 0.92, ti, 0.98, 1.98, ti + 0.02), r=0)
        kiste('w_innen', *a(2.33, 0.92, ti, L, 1.98, ti + 0.02), r=0)
        kiste('w_innen', *a(0.75, 1.96, ti, L, 2.02, ti + 0.02), r=0)
        # Fensterleibung
        kiste('w_grau', *a(0.95, 0.88, ti - 0.012, 2.36, 0.94, ta), r=0.006); kiste('w_grau', *a(0.95, 1.95, ti - 0.012, 2.36, 1.99, ta), r=0.006)
        kiste('w_grau', *a(0.95, 0.9, ti - 0.012, 1.0, 1.98, ta), r=0.006); kiste('w_grau', *a(2.31, 0.9, ti - 0.012, 2.36, 1.98, ta), r=0.006)
        # Türrahmen mit Lichtleiste
        kiste('w_grau', *a(0.745, 0, ti - 0.03, 0.83, 2.0, ta + 0.012), r=0.012)
        kiste('licht_kalt', *a(0.79, 0.35, ti - 0.036, 0.81, 1.8, ti - 0.029), r=0)
        # außen
        kiste('w_blech', *a(0.80, -0.32, ta - 0.02, L, 0.9, ta), r=0)
        kiste('w_schwarz', *a(0.83, 0.88, ta - 0.02, 0.97, 1.99, ta + 0.002), r=0); kiste('w_schwarz', *a(2.34, 0.88, ta - 0.02, L, 1.99, ta + 0.002), r=0)
        kiste('w_blau', *a(0.80, 1.99, ta - 0.02, L, 2.34, ta), r=0)
        kiste('w_blau', *a(0.80, 0.02, ta, L, 0.2, ta + 0.004), r=0)
    kiste('w_blech', -0.8, -0.32, z(ta - 0.02), 0.8, -0.03, z(ta), r=0)
    kiste('w_blau', -0.8, 2.0, z(ta - 0.02), 0.8, 2.34, z(ta), r=0)
    kiste('stahl', -0.75, -0.035, z(ti - 0.03), 0.75, 0.004, z(ta + 0.03), r=0.004)                    # Trittkante
    kiste('w_grau', -0.83, 1.95, z(ti - 0.03), 0.83, 2.0, z(ta), r=0.006)
    kiste('w_innen', -L, 2.0, z(1.10), L, 2.2, z(1.30), r=0.0)                                        # Voute über Fenstern und Türen
    w.drehe(kiste('w_schwarz', -0.62, 1.985, z(1.075), 0.62, 2.165, z(1.10), r=0.006), (0, 2.0, z(1.09)), 'x', -s * 14)   # Gehäuse des Bildschirms


def dach():
    pts = [(1.36, 2.34), (1.30, 2.48), (1.05, 2.58), (0.5, 2.62)]
    for s in (-1, 1):
        for (z1, y1), (z2, y2) in zip(pts, pts[1:]):
            kiste('w_grau', -L, min(y1, y2) - 0.03, s * z2, L, max(y1, y2), s * z1, r=0)
    kiste('w_grau', -L, 2.58, -0.5, L, 2.62, 0.5, r=0)


def bank(s, v):
    """Halbe Sitzbank: drei Schalen von x = 0,98 bis 2,4, Rücken an der Wand."""
    n, x0 = 3, 0.99
    b = (L - x0) / n
    for i in range(n):
        x1, x2 = x0 + b * i + 0.012, x0 + b * (i + 1) - 0.012
        x1, x2 = sorted((x1 * v, x2 * v))
        polster('w_sitz', x1, 0.40, s * 0.80, x2, 0.47, s * 1.17, r=0.03, wulst=0.006, fein=2)
        w.drehe(polster('w_sitz', x1, 0.47, s * 1.15, x2, 0.90, s * 1.215, r=0.03, wulst=0.006, fein=2, ohne=()), ((x1 + x2) / 2, 0.47, s * 1.18), 'x', s * 5)
    x1, x2 = sorted((x0 * v, L * v))
    kiste('w_sitz_d', x1, 0.33, s * 0.84, x2, 0.40, s * 1.24, r=0)
    kiste('w_grau', x1, 0.0, s * 1.06, x2, 0.33, s * 1.24, r=0)
    # Glastrennwand (Rahmen) und Griffstangen an der Tür
    x = 0.93 * v
    kiste('w_grau', x - 0.012, 0.0, s * 0.80, x + 0.012, 0.86, s * 1.24, r=0.006)
    rohr('w_griff', [(x, 0.0, s * 0.80), (x, 2.05, s * 0.80), (x, 2.12, s * 0.9)], 0.017, 8, rund=0.05)


def bau():
    stoffe.alles()
    flaeche('w_boden', -L, -1.27, L, 1.27, 0.0)
    kiste('w_griff', -0.75, 0.0, -1.12, 0.75, 0.003, -1.04, r=0); kiste('w_griff', -0.75, 0.0, 1.04, 0.75, 0.003, 1.12, r=0)
    for s in (-1, 1):
        wand(s)
        for v in (-1, 1):
            bank(s, v)
    flaeche('w_innen', -L, -1.12, L, 1.12, 2.2, unten=True)
    for z in (-0.62, 0.62):
        kiste('w_grau', -L, 2.18, z - 0.13, L, 2.21, z + 0.13, r=0)
        kiste('licht_kalt', -L, 2.168, z - 0.09, L, 2.182, z + 0.09, r=0)
        flaechenlicht(0, 2.15, z, 2 * L, 0.18, (0, -1, 0), 34, (0.98, 0.99, 1.0))
    kiste('w_grau', -L, 2.17, -0.2, L, 2.2, 0.2, r=0.01)                                                # Lüftungskanal
    for i in range(24):
        kiste('w_schwarz', -L + 0.2 * i + 0.05, 2.165, -0.13, -L + 0.2 * i + 0.1, 2.172, 0.13, r=0)
    for z in (-0.42, 0.42):                                     # Deckengriffe
        rohr('w_griff', [(-L, 1.98, z), (L, 1.98, z)], 0.015, 7)
        for x in (-2.0, -1.2, 1.2, 2.0):
            rohr('w_griff', [(x, 2.17, z), (x, 1.98, z)], 0.012, 6)
        for x in (-2.2, -1.6, -1.0, 1.0, 1.6, 2.2):              # Halteschlaufen
            kiste('w_sitz_d', x - 0.02, 1.84, z - 0.006, x + 0.02, 1.98, z + 0.006, r=0.004)
            rohr('w_griff', [(x - 0.055, 1.83, z), (x + 0.055, 1.83, z), (x + 0.04, 1.75, z), (x - 0.04, 1.75, z), (x - 0.055, 1.83, z)], 0.008, 6)
    rohr('w_griff', [(0, 0, 0), (0, 2.17, 0)], 0.019, 10)         # Stange in der Türmitte
    dreh('w_grau', [(0.05, 0), (0.045, 0.02), (0.02, 0.03)], 0, 0, 0, 12)
    dach()
    import kit
    kit.entflimmern(w.TEILE, -L, L)
    kiste('w_unten', -L, -0.75, -1.18, L, -0.3, 1.18, r=0)
    for s in (-1, 1):
        flaechenlicht(0, 3.6, s * 3.4, 4.8, 1.5, (0, -0.7, -s), 90, (1, 0.97, 0.92))
        flaechenlicht(0, 1.1, s * 4.2, 4.8, 2.0, (0, 0, -s), 150, (1, 0.97, 0.92))                     # Licht der Station auf die Außenhaut
    for v in (-1, 1):                                           # Nachbarabschnitte
        P = w.PROXYS
        kiste('w_innen', v * L, -0.3, -1.35, v * 7, 0, 1.35, r=0, liste=P); kiste('w_innen', v * L, 2.2, -1.35, v * 7, 2.6, 1.35, r=0, liste=P)
        for s in (-1, 1):
            kiste('w_innen', v * L, 0, s * 1.24, v * 7, 0.9, s * 1.35, r=0, liste=P)
        for z in (-0.62, 0.62):
            flaechenlicht(v * 4.8, 2.15, z, 4.8, 0.18, (0, -1, 0), 34, (0.98, 0.99, 1.0))
