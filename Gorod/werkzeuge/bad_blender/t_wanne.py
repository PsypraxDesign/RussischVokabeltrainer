"""Teile-Skript „Wanne“ des Bades (Plan `bad`): Einbauwanne in der Nordwestecke mit Armatur, Handbrause, Wannenbrett samt
Shampoo, Duschgel, Waschlappen, Badeente und Badematte.

Lagen (App-Koordinaten, Meter; siehe LIESMICH.md):
  Wanne x 0 … 1,7, z −3,4 … −2,65, Rand oben y 0,58 (8 cm breit), Innenbecken gerundet, Boden y 0,12, Schürze vorn und am Ostende gefliest.
  Armatur x 0,75 … 0,95, y 0,7 … 0,85, z −3,4 … −3,28; Handbrause im Halter x 0,4 … 0,55, y 1,05 … 1,35; Schlauch dazwischen.
  Wannenbrett x 1,1 … 1,35, y 0,59 … 0,62, z −3,38 … −2,67 mit Shampoo (z −3,27 … −3,17), Duschgel (z −3,12 … −3,02),
  Waschlappen (z −2,95 … −2,78). Badeente auf dem Rand x 0,25 … 0,36, z −2,73 … −2,65. Badematte x 0,35 … 1,25, z −2,6 … −2,05.
"""
import math

import bmesh
from mathutils import Matrix

from werkstatt import *  # noqa: F403
from werkstatt import drehe, fertig, material, P

# Wanne
XA, XB = 0.0, 1.7
ZA, ZB = -3.4, -2.65           # Nord, Süd
RAND = 0.58                    # Oberkante des Rands
BODEN = 0.12                   # Boden des Innenbeckens
BREIT = 0.08                   # Randbreite
CX, CZ = (XA + XB) / 2, (ZA + ZB) / 2


def _stoffe():
    """Zwei eigene Materialien: Duschgel (Tube) und Schnabel der Ente."""
    material('bw_gel', '#2a9ed6', glanz=0.7, rau=0.25)
    material('bw_orange', '#e8761f', glanz=0.6, rau=0.3)


# ------------------------------------------------------------------ Hilfen
def _ellipsoid(mat, x, y, z, rx, ry, rz, seg=12, ringe=6):
    """Gestreckte Kugel (Mitte x, y, z; Halbachsen rx, ry, rz)."""
    ob = kugel(mat, 1.0, x, y, z, seg=seg, ringe=ringe)                          # noqa: F405
    m = P(x, y, z)
    ob.data.transform(Matrix.Translation(m) @ Matrix.Diagonal((rx, rz, ry, 1.0)) @ Matrix.Translation(-m))
    return ob


def _ring(bm, xa, xb, za, zb, rc, y):
    """Abgerundetes Rechteck als 16 Punkte (je Ecke 4), gegen den Uhrzeigersinn von oben, in App-Koordinaten."""
    pts = []
    for i, (ex, ez) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        mx = (xb - rc) if ex > 0 else (xa + rc)
        mz = (zb - rc) if ez > 0 else (za + rc)
        for j in range(4):
            w = math.radians(90 * i + 30 * j)
            pts.append(bm.verts.new((mx + rc * math.cos(w), y, mz + rc * math.sin(w))))
    return pts


# ------------------------------------------------------------------ Wanne
def wanne():
    """Keramikschale: Randfläche, Außenband (0,03 m), Innenbecken mit Rundung; darunter gefliester Sockel vorn und am Ostende."""
    bm = bmesh.new()
    innen = [(0.0, RAND), (0.012, RAND - 0.014), (0.022, 0.46), (0.042, 0.34), (0.078, 0.215), (0.112, 0.145), (0.125, BODEN)]
    top = _ring(bm, XA + BREIT, XB - BREIT, ZA + BREIT, ZB - BREIT, 0.17, RAND)
    aussen_o = _ring(bm, XA, XB, ZA, ZB, 0.05, RAND)
    aussen_u = _ring(bm, XA, XB, ZA, ZB, 0.05, RAND - 0.03)
    rim, band, becken = [], [], []
    n = 16
    for i in range(n):
        j = (i + 1) % n
        rim.append(bm.faces.new((top[i], top[j], aussen_o[j], aussen_o[i])))
        band.append(bm.faces.new((aussen_o[i], aussen_o[j], aussen_u[j], aussen_u[i])))
    ringe = [top]
    for ins, y in innen[1:]:
        ringe.append(_ring(bm, XA + BREIT + ins, XB - BREIT - ins, ZA + BREIT + ins, ZB - BREIT - ins, max(0.17 - ins, 0.04), y))
    for a, b in zip(ringe, ringe[1:]):
        for i in range(n):
            j = (i + 1) % n
            becken.append(bm.faces.new((a[i], a[j], b[j], b[i])))
    boden = bm.faces.new(ringe[-1])
    bm.normal_update()
    for f in rim + [boden]:                                   # nach oben
        if f.normal.y < 0:
            f.normal_flip()
    for f in becken:                                          # zur Beckenmitte hin
        c = f.calc_center_median()
        if f.normal.dot((CX - c.x, 0.3, CZ - c.z)) < 0:
            f.normal_flip()
    for f in band:                                            # nach außen
        c = f.calc_center_median()
        if f.normal.dot((c.x - CX, 0, c.z - CZ)) < 0:
            f.normal_flip()
    fertig(bm, 'b_keramik', scharf=60)

    # Schürze: Fliesen vorn (Süd) und am Ostende; Streifen Meeresgrün als Borte
    kiste('b_wandfliese', XA, 0.002, ZB - 0.034, 1.698, RAND - 0.02, ZB - 0.004, r=0)           # noqa: F405
    kiste('b_wandfliese', 1.668, 0.004, ZA, 1.699, RAND - 0.02, ZB - 0.002, r=0)                   # noqa: F405
    kiste('b_borte', 0.002, 0.46, ZB - 0.03, 1.696, 0.48, ZB, r=0)                              # noqa: F405
    kiste('b_borte', 1.672, 0.462, ZA + 0.003, 1.702, 0.478, ZB - 0.04, r=0)                        # noqa: F405
    # Ablauf mit Sieb am Fußende (Ost)
    zylinder('chrom', 0.03, 0.008, 1.35, BODEN - 0.002, CZ, seg=12, fase=0.002)                  # noqa: F405
    zylinder('dunkel', 0.019, 0.0058, 1.35, BODEN + 0.0015, CZ, seg=10, fase=0.001)                        # noqa: F405


# ------------------------------------------------------------------ Armatur und Handbrause
def armatur():
    """Wandarmatur (x 0,75 … 0,95, y 0,7 … 0,85): zwei Rosetten mit Hebeln, Auslauf mit Umsteller."""
    for x in (0.775, 0.925):
        rohr('chrom', [(x, 0.775, ZA + 0.001), (x, 0.775, ZA + 0.016)], 0.025, seg=12)                   # noqa: F405
        rohr('chrom', [(x, 0.775, ZA + 0.016), (x, 0.775, ZA + 0.06)], 0.0085, seg=8)                    # noqa: F405
        kiste('chrom', x - 0.008, 0.772, ZA + 0.052, x + 0.008, 0.85, ZA + 0.07, r=0.003)                # noqa: F405
    rohr('chrom', [(0.85, 0.80, ZA + 0.001), (0.85, 0.80, ZA + 0.07), (0.85, 0.712, ZA + 0.113)], 0.012, seg=10, rund=0.03)  # noqa: F405
    kugel('chrom', 0.012, 0.85, 0.713, ZA + 0.114, sy=0.6, seg=8, ringe=4)                               # noqa: F405
    zylinder('chrom', 0.009, 0.016, 0.85, 0.806, ZA + 0.045, seg=8, fase=0.002)                         # noqa: F405  Umsteller


def handbrause():
    """Handbrause im Wandhalter (x 0,4 … 0,55, y 1,05 … 1,35) mit Schlauch zur Armatur."""
    x, z = 0.475, ZA + 0.05
    kiste('chrom', x - 0.026, 1.16, ZA, x + 0.026, 1.23, ZA + 0.012, r=0.003)                       # noqa: F405  Wandplatte
    kiste('chrom', x - 0.02, 1.17, ZA + 0.012, x + 0.02, 1.22, z - 0.012, r=0.003)                     # noqa: F405  Schale
    rohr('chrom', [(x, 1.06, z), (x, 1.27, z)], 0.014, seg=10)                                       # noqa: F405  Griff
    kiste('chrom', x - 0.024, 1.205, z - 0.019, x + 0.024, 1.215, z + 0.019, r=0.002)                  # noqa: F405  Klemme
    kopf = dreh('chrom', [(0.016, 0.0), (0.03, 0.012), (0.06, 0.03), (0.06, 0.04), (0.0, 0.04)],
                x, 1.27, z, seg=16, scharf=50)                                                        # noqa: F405
    platte = dreh('dunkel', [(0.046, 0.0409), (0.0, 0.0409)], x, 1.27, z, seg=12)                     # noqa: F405  Düsenfeld
    for o in (kopf, platte):
        drehe(o, (x, 1.27, z), 'x', -22)
    rohr('stahl', [(x, 1.062, z), (x, 0.98, z - 0.005), (0.58, 0.9, z - 0.01), (0.74, 0.9, ZA + 0.04), (0.85, 0.823, ZA + 0.045)],
         0.0075, seg=6, rund=0.07)                                                                    # noqa: F405  Schlauch
    zylinder('chrom', 0.011, 0.018, x, 1.054, z, seg=8, fase=0.002)                                  # noqa: F405  Tülle am Griff


# ------------------------------------------------------------------ Wannenbrett und Kleinkram darauf
def wannenbrett():
    kiste('b_eiche', 1.1, 0.59, ZA + 0.02, 1.35, 0.62, ZB - 0.02, r=0.004)                            # noqa: F405
    for z1, z2 in ((ZA + 0.02, ZA + 0.07), (ZB - 0.07, ZB - 0.02)):                                   # Auflage auf dem Rand
        kiste('b_eiche', 1.12, RAND - 0.001, z1, 1.33, 0.595, z2, r=0)                                # noqa: F405


def shampoo():
    """Shampooflasche (grün) mit weißem Etikett und Klappkappe: x 1,17 … 1,27, y 0,62 … 0,84, z −3,27 … −3,17."""
    x, y, z, r, h = 1.22, 0.621, -3.22, 0.049, 0.219
    dreh('glas_gruen', [(r * 0.9, 0), (r, 0.008), (r, h * 0.62), (r * 0.78, h * 0.76), (r * 0.32, h * 0.84), (r * 0.32, h * 0.88)],
         x, y, z, seg=14, scharf=50)                                                                 # noqa: F405
    dreh('weiss', [(r * 0.38, h * 0.87), (r * 0.38, h * 0.995), (r * 0.3, h), (0, h)], x, y, z, seg=10)   # noqa: F405  Kappe
    dreh('weiss', [(r * 1.012, h * 0.15), (r * 1.016, h * 0.16), (r * 1.016, h * 0.5), (r * 1.012, h * 0.51)], x, y, z, seg=14)  # noqa: F405
    dreh('b_borte', [(r * 1.018, h * 0.26), (r * 1.022, h * 0.265), (r * 1.022, h * 0.32), (r * 1.018, h * 0.325)], x, y, z, seg=14)  # noqa: F405


def duschgel():
    """Duschgel-Tube, steht auf der Kappe: x 1,17 … 1,27, y 0,62 … 0,82, z −3,12 … −3,02."""
    x, y, z, r = 1.22, 0.621, -3.07, 0.049
    dreh('weiss', [(0.03, 0.0), (0.033, 0.004), (0.033, 0.028), (0.03, 0.03), (0.0, 0.03)], x, y, z, seg=12)  # noqa: F405  Kappe unten
    dreh('bw_gel', [(0.033, 0.029), (0.045, 0.05), (r, 0.075), (r, 0.145), (0.04, 0.18), (0.012, 0.196)],
         x, y, z, seg=14, scharf=50)                                                                 # noqa: F405
    kiste('bw_gel', x - r, y + 0.185, z - 0.005, x + r, y + 0.199, z + 0.005, r=0.001)               # noqa: F405  Schweißnaht oben
    dreh('weiss', [(r * 1.012, 0.085), (r * 1.016, 0.09), (r * 1.016, 0.135), (r * 1.012, 0.14)], x, y, z, seg=14)  # noqa: F405


def waschlappen():
    """Gefalteter rosa Waschlappen: x 1,12 … 1,32, y 0,62 … 0,68, z −2,95 … −2,78; oben ein zweiter, schräg gelegt."""
    polster('b_frottee_rosa', 1.12, 0.6205, -2.95, 1.32, 0.652, -2.78, r=0.012, wulst=0.006, fein=2)  # noqa: F405
    ob = polster('b_frottee_rosa', 1.15, 0.65, -2.93, 1.29, 0.68, -2.80, r=0.011, wulst=0.005, fein=2)  # noqa: F405
    drehe(ob, (1.22, 0.65, -2.865), 'y', 9)
    kiste('b_borte', 1.123, 0.6225, -2.952, 1.317, 0.634, -2.948, r=0)                               # noqa: F405  Webkante vorn (Nord)
    kiste('b_borte', 1.123, 0.6225, -2.782, 1.317, 0.634, -2.778, r=0)                               # noqa: F405  hinten (Süd)


# ------------------------------------------------------------------ Badeente
def badeente():
    """Gelbe Badeente auf dem Wannenrand, schaut nach Osten: x 0,25 … 0,36, y 0,58 … 0,68, z −2,73 … −2,65."""
    z = -2.69
    _ellipsoid('gelb', 0.286, 0.6115, z, 0.036, 0.031, 0.04)                  # Körper
    _ellipsoid('gelb', 0.258, 0.642, z, 0.012, 0.016, 0.014, seg=8, ringe=4)    # Schwanz
    _ellipsoid('gelb', 0.31, 0.64, z, 0.017, 0.016, 0.027, seg=8, ringe=4)      # Hals
    _ellipsoid('gelb', 0.327, 0.658, z, 0.022, 0.022, 0.022, seg=12, ringe=6)   # Kopf
    _ellipsoid('bw_orange', 0.3465, 0.651, z, 0.0135, 0.0065, 0.015, seg=8, ringe=4)  # Schnabel
    for s in (-1, 1):
        _ellipsoid('dunkel', 0.337, 0.6665, z + s * 0.0195, 0.0035, 0.0045, 0.0035, seg=6, ringe=3)  # Augen
        _ellipsoid('gelb', 0.283, 0.617, z + s * 0.0315, 0.022, 0.016, 0.0075, seg=8, ringe=4)       # Flügel


# ------------------------------------------------------------------ Badematte
def badematte():
    """Blaue Frotteematte x 0,35 … 1,25, z −2,6 … −2,05 mit weißen Streifen."""
    kiste('b_frottee_blau', 0.35, 0.0, -2.6, 1.25, 0.012, -2.05, r=0.003)                              # noqa: F405
    for z1 in (-2.56, -2.1):
        kiste('b_frottee_weiss', 0.39, 0.0115, z1, 1.21, 0.0125, z1 + 0.012, r=0)                       # noqa: F405


def bau():
    _stoffe()
    wanne()
    armatur()
    handbrause()
    wannenbrett()
    shampoo()
    duschgel()
    waschlappen()
    badeente()
    badematte()
