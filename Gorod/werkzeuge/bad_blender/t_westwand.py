"""Teile-Skript „Westwand“ des Bades (Plan `t_westwand`): Stand-WC mit Spülkasten, Papierhalter, WC-Bürste, Waschmaschine mit
Waschpulver, Wandregal mit Handtüchern, Wäschekorb, Bademantel am Haken, Hausschuhe, Personenwaage, Treteimer.

Lagen verbindlich nach LIESMICH.md (Abschnitt t_westwand). Westwand bei x 0, Südwand bei z 0: Rückseiten sitzen 2–3 mm davor,
die Fliesen baut t_huelle. Eigene Materialien: bw_blau, bw_orange (Waschpulverkarton).
"""
import math

from werkstatt import *  # noqa: F403
from werkstatt import drehe

W = 0.003        # Abstand der Rückseiten zur Wand


def _stoffe():
    material('bw_blau', '#2a6db0', glanz=0.35, rau=0.4)            # Waschpulverkarton
    material('bw_orange', '#ee8a1f', glanz=0.3, rau=0.45)


def _dreh_x(mat, profil, x, y, z, seg=16, **kw):
    """Drehkörper mit waagrechter Achse nach Osten (+x): `profil` wie bei dreh(), Höhe = Weg nach Osten ab x."""
    ob = dreh(mat, profil, x, y, z, seg, **kw)
    return drehe(ob, (x, y, z), 'z', -90)


# ------------------------------------------------------------------ WC
def wc():
    cz = -1.75                                   # Mitte des WC in z (−1,95 … −1,55)
    bx = 0.48                                    # Mitte der Schüssel in x (Schüssel x 0,28 … 0,68)
    # Sockel und Rücken der Schüssel
    kiste('b_keramik', W, 0.002, cz - 0.12, 0.42, 0.18, cz + 0.12, r=0.01)
    kiste('b_keramik', 0.2, 0.18, cz - 0.17, 0.3, 0.41, cz + 0.17, r=0.012)
    # Schüssel: außen hoch, Rand, innen hinunter bis zum Wasser
    dreh('b_keramik', [(0.09, 0.12), (0.15, 0.2), (0.19, 0.3), (0.2, 0.41), (0.17, 0.42), (0.15, 0.415), (0.12, 0.32),
                       (0.07, 0.27), (0.0, 0.26)], bx, 0, cz, 22, offen=True, scharf=60)
    dreh('glas_blau', [(0.088, 0.29), (0.0, 0.29)], bx, 0, cz, 14, offen=True)
    # Sitzring (Brille) und Scharnierstreifen
    dreh('b_keramik', [(0.205, 0.421), (0.205, 0.445), (0.125, 0.445), (0.125, 0.421)], bx, 0, cz, 22, offen=True, scharf=60)
    dreh('b_keramik', [(0.125, 0.421), (0.205, 0.421)], bx, 0, cz, 22, offen=True)      # Unterseite des Rings (zeigt nach unten)
    kiste('b_keramik', 0.205, 0.423, cz - 0.15, 0.31, 0.442, cz + 0.15, r=0.006)
    for s in (-1, 1):                                                                    # Scharniere
        kiste('chrom', 0.215, 0.445, cz + s * 0.11 - 0.012, 0.245, 0.457, cz + s * 0.11 + 0.012, r=0.003)
    # Deckel hochgeklappt, lehnt am Spülkasten
    ob = dreh('b_keramik', [(0.19, 0.0), (0.19, 0.025), (0.17, 0.03), (0.0, 0.03)], 0.2, 0.62 - 0.0125, cz, 22, scharf=60)
    drehe(ob, (0.2, 0.62, cz), 'z', 90)
    # Spülkasten
    kiste('b_keramik', W, 0.4, cz - 0.17, 0.2, 0.8, cz + 0.17, r=0.01)
    kiste('b_keramik', W, 0.8, cz - 0.18, 0.205, 0.82, cz + 0.18, r=0.006)
    zylinder('chrom', 0.03, 0.012, 0.1, 0.82, cz, seg=14, fase=0.002)
    # Wasseranschluss
    rohr('chrom', [(W + 0.01, 0.4, cz - 0.1), (W + 0.01, 0.2, cz - 0.1), (0.07, 0.2, cz - 0.1)], 0.008, seg=6, rund=0.02)


def papierhalter():
    zm = -1.3
    for s in (-1, 1):                            # zwei Seitenarme
        kiste('chrom', W, 0.66, zm + s * 0.092 - 0.006, 0.13, 0.79, zm + s * 0.092 + 0.006, r=0.004, seg=2)
    rohr('stahl', [(0.075, 0.71, zm - 0.098), (0.075, 0.71, zm + 0.098)], 0.007, seg=6)
    rohr('papier', [(0.075, 0.71, zm - 0.082), (0.075, 0.71, zm + 0.082)], 0.054, seg=16)
    kiste('papier', 0.1295, 0.61, zm - 0.075, 0.1315, 0.711, zm + 0.075, r=0)        # Papierende hängt herab


def wc_buerste():
    cx, cz = 0.14, -1.06
    dreh('b_keramik', [(0.045, 0.002), (0.058, 0.012), (0.06, 0.27), (0.056, 0.29), (0.0, 0.29)], cx, 0, cz, 14)
    dreh('dunkel', [(0.03, 0.288), (0.04, 0.31), (0.04, 0.34), (0.025, 0.36), (0.0, 0.365)], cx, 0, cz, 10, scharf=60)   # Bürstenkopf
    rohr('glas_blau', [(cx, 0.34, cz), (cx, 0.4, cz)], 0.012, seg=8)


# ------------------------------------------------------------------ Waschmaschine
def waschmaschine():
    f = 0.575                                    # Vorderseite des Gehäuses; Tür steht bis x 0,6 vor
    zm, ym = -0.32, 0.38                         # Mitte des Bullauges
    kiste('weiss', W, 0.002, -0.62, f, 0.85, -0.02, r=0.01)
    kiste('stahl', f - 0.01, 0.002, -0.6, f + 0.003, 0.04, -0.04, r=0)                       # Sockelblende
    # Tür: Ring, Glas, dunkler Trommelgrund
    _dreh_x('chrom', [(0.225, 0.0), (0.235, 0.005), (0.235, 0.02), (0.22, 0.025), (0.19, 0.025), (0.185, 0.02), (0.185, 0.006)],
            f, ym, zm, 24, offen=True, scharf=60)
    _dreh_x('glas_blau', [(0.186, 0.012), (0.18, 0.02), (0.14, 0.034), (0.07, 0.042), (0.0, 0.044)], f, ym, zm, 22, offen=True, scharf=60)
    _dreh_x('dunkel', [(0.186, 0.0), (0.0, 0.0)], f + 0.0015, ym, zm, 20, offen=True)
    # Bedienblende
    kiste('dunkel', f, 0.715, -0.585, f + 0.004, 0.83, -0.055, r=0)
    kiste('stahl', f + 0.0035, 0.74, -0.57, f + 0.007, 0.81, -0.43, r=0.002)         # Einspülfach
    _dreh_x('chrom', [(0.03, 0.0), (0.033, 0.004), (0.033, 0.022), (0.029, 0.025), (0.0, 0.025)], f + 0.004, 0.77, -0.28, 18, scharf=60)
    kiste('rot', f + 0.0285, 0.775, -0.284, f + 0.0295, 0.8, -0.276, r=0)            # Markierung am Knopf
    kiste('b_lampe', f + 0.0035, 0.755, -0.16, f + 0.0055, 0.785, -0.09, r=0)        # Anzeige
    for z in (-0.2, -0.16):
        kiste('weiss', f + 0.0035, 0.735, z - 0.012, f + 0.0075, 0.75, z + 0.012, r=0.002)


def waschpulver():
    x1, x2, z1, z2, y0 = 0.15, 0.35, -0.45, -0.3, 0.852
    kiste('bw_blau', x1, y0, z1, x2, 1.09, z2, r=0.004)
    kiste('bw_orange', x1 + 0.02, 1.088, z1 + 0.012, x2 - 0.02, 1.1, z2 - 0.012, r=0.002)    # Klappe
    kiste('bw_orange', x2 - 0.001, 0.9, z1 + 0.01, x2 + 0.002, 1.05, z2 - 0.01, r=0)           # Etikett vorn
    kiste('weiss', x2 + 0.0015, 0.94, z1 + 0.025, x2 + 0.0035, 1.0, z2 - 0.025, r=0)           # Streifen
    kiste('bw_orange', x1 + 0.03, 0.9, z2 - 0.001, x2 - 0.03, 1.0, z2 + 0.0015, r=0)           # Streifen Seite


# ------------------------------------------------------------------ Regal mit Handtüchern
def regal():
    z1, z2 = -0.62, -0.08
    kiste('b_eiche', W, 1.45, z1, 0.32, 1.47, z2, r=0.003)                          # unterer Boden
    kiste('b_eiche', W, 1.64, z1 + 0.02, 0.32, 1.66, z2 - 0.02, r=0.003)            # mittlerer Boden
    kiste('b_eiche', W, 1.83, z1, 0.32, 1.85, z2, r=0.003)                          # Deckel
    for z in (z1, z2 - 0.02):
        kiste('b_eiche', W, 1.47, z, 0.32, 1.83, z + 0.02, r=0.003)                 # Seiten
    farben = ['b_frottee_weiss', 'b_frottee_blau', 'b_frottee_rosa', 'b_frottee_weiss']
    for y0, n, tief in ((1.472, 4, 0.148), (1.662, 4, 0.138)):
        d = tief / n
        for i in range(n):
            vor = 0.3 if i % 2 == 0 else 0.292
            kiste(farben[(i + (1 if y0 > 1.6 else 0)) % 4], 0.02, y0 + i * d, -0.56 if i % 2 else -0.55, vor, y0 + (i + 1) * d - 0.002,
                  -0.15 if i % 2 else -0.16, r=0.01)


# ------------------------------------------------------------------ Wäschekorb
def waeschekorb():
    cx, cz = 1.0, -0.22
    prof = [(0.17, 0.002), (0.18, 0.012)]
    for i in range(6):                                     # Flechtbänder
        h = 0.06 + i * 0.07
        prof += [(0.188 + 0.0015 * i + 0.003, h), (0.188 + 0.0015 * i - 0.002, h + 0.035)]
    prof += [(0.2, 0.49), (0.198, 0.49)]
    dreh('b_korb', prof[:-1], cx, 0, cz, 18, scharf=70)
    dreh('b_korb', [(0.206, 0.482), (0.206, 0.5), (0.19, 0.525), (0.1, 0.543), (0.0, 0.55)], cx, 0, cz, 18, scharf=60)
    zylinder('b_korb', 0.03, 0.014, cx, 0.546, cz, seg=10, fase=0.003)
    for s in (-1, 1):                                      # Griffe
        rohr('b_korb', [(cx + s * 0.195, 0.32, cz - 0.05), (cx + s * 0.213, 0.32, cz - 0.05), (cx + s * 0.213, 0.32, cz + 0.05),
                        (cx + s * 0.195, 0.32, cz + 0.05)], 0.009, seg=6, rund=0.02)


# ------------------------------------------------------------------ Bademantel
def bademantel():
    mx, z0 = 1.65, -0.14
    m = 'b_frottee_weiss'
    # Rumpf und Ärmel (Rückseite an der Südwand z 0)
    polster(m, 1.5, 0.75, z0 + 0.02, 1.8, 1.69, -W, r=0.03, wulst=0.01, fein=1, ohne=('-y', '+z'))
    for s in (-1, 1):
        a = 1.45 if s < 0 else 1.78
        polster(m, a, 0.78, z0 + 0.04, a + 0.07, 1.6, -0.02, r=0.025, wulst=0.008, fein=1, ohne=('-y', '+z'))
    polster(m, 1.54, 1.52, z0, 1.76, 1.69, -0.045, r=0.03, wulst=0.01, fein=1, ohne=('+z',))           # Schalkragen
    # Gürtel mit Knoten und Enden
    kiste('b_frottee_blau', 1.495, 1.19, z0 + 0.012, 1.805, 1.25, -0.01, r=0.006)
    kiste('b_frottee_blau', 1.62, 1.17, z0, 1.68, 1.27, z0 + 0.03, r=0.01)
    kiste('b_frottee_blau', 1.595, 0.93, z0 + 0.002, 1.635, 1.2, z0 + 0.024, r=0.006)
    kiste('b_frottee_blau', 1.665, 0.9, z0 + 0.002, 1.705, 1.2, z0 + 0.024, r=0.006)
    # Revers (Schalkragen-Kante) als blaue Paspel
    for s_, a_ in ((-1, 8), (1, -8)):
        ob = kiste('b_frottee_blau', mx + s_ * 0.075 - 0.008, 1.22, -0.138, mx + s_ * 0.075 + 0.008, 1.7, -0.128, r=0.004)
        drehe(ob, (mx + s_ * 0.075, 1.46, -0.133), 'z', a_)
    # Haken und Aufhänger
    kiste('chrom', 1.63, 1.715, -0.008, 1.67, 1.755, -W, r=0.003)
    rohr('chrom', [(mx, 1.73, -0.005), (mx, 1.73, -0.065)], 0.006, seg=6)
    kugel('chrom', 0.011, mx, 1.73, -0.07, seg=8, ringe=5)
    rohr(m, [(1.62, 1.68, -0.035), (1.625, 1.752, -0.035), (1.675, 1.752, -0.035), (1.68, 1.68, -0.035)], 0.006, seg=6, rund=0.015)


# ------------------------------------------------------------------ Hausschuhe, Waage, Eimer
def hausschuhe():
    for z1 in (-1.47, -1.315):
        z2 = z1 + 0.115
        kiste('weiss', 2.85, 0.013, z1, 3.07, 0.026, z2, r=0.006)
        kiste('b_frottee_rosa', 2.855, 0.026, z1 + 0.008, 2.93, 0.031, z2 - 0.008, r=0)
        polster('b_frottee_rosa', 2.92, 0.027, z1, 3.07, 0.078, z2, r=0.033, wulst=0.006, fein=1, ohne=('-y',))


def waage():
    kiste('weiss', 1.95, 0.002, -0.42, 2.27, 0.04, -0.12, r=0.01)
    kiste('dunkel', 1.97, 0.04, -0.4, 2.25, 0.05, -0.14, r=0.003)
    kiste('b_lampe', 2.18, 0.0505, -0.31, 2.24, 0.0525, -0.23, r=0)                     # Anzeige


def treteimer():
    cx, cz = 3.635, -0.25
    dreh('chrom', [(0.1, 0.002), (0.108, 0.01), (0.115, 0.022), (0.115, 0.29), (0.118, 0.3), (0.0, 0.3)], cx, 0, cz, 18, scharf=60)
    dreh('dunkel', [(0.12, 0.295), (0.12, 0.31), (0.108, 0.33), (0.06, 0.345), (0.0, 0.35)], cx, 0, cz, 18, scharf=60)
    kiste('chrom', 3.5, 0.003, cz - 0.045, 3.545, 0.018, cz + 0.045, r=0.003)             # Pedal


# ------------------------------------------------------------------ Bauplan
def bau():
    _stoffe()
    wc()
    papierhalter()
    wc_buerste()
    waschmaschine()
    waschpulver()
    regal()
    waeschekorb()
    bademantel()
    hausschuhe()
    waage()
    treteimer()
