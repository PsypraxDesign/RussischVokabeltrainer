"""Teile-Skript „Lokomotive“: rote Elektrolok im Stil der ЧС2 (Tscheburaschka), Spitze nach Osten.

Maße wie in module/vokzal/raum3d_bahnsteig.js (Abschnitt Lokomotive) und raum3d_masse.js (LOK): x 7,6 … 18,6, Mitte z −7,75,
Südseite (Bahnsteigseite) z −6,2, Kasten y 0,35 … 3,3, Gleisbett y −1,1. Die Lok hat an beiden Enden einen Führerstand (spiegelbildlich um x = 13,1).
Der Kasten ist ein Netz aus Ringen (Höhenstufen NIV, Umriss im Grundriss mit gerundeten Enden); Scheiben, Zierstreifen und Dach sind
Zellen dieses Netzes (kein Material liegt auf einem anderen). Die Nummer ЧС2-104 bleibt in der App: Hinter ihr nur die Pufferbohle.
"""
import math

import bmesh
from mathutils import Vector

from werkstatt import *  # noqa: F403
from werkstatt import fertig

Z0 = -7.75                    # Mitte des Gleises
HB = 1.55                     # halbe Kastenbreite
ZS = Z0 + HB                  # Südseite (Bahnsteig)
XM = 13.1                     # Mitte der Lok (Spiegelachse)
X0 = 17.2                     # hier beginnt die Rundung des Führerstands
EXP = 2.6                     # Form der Rundung im Grundriss (2 = Ellipse, größer = eckiger)

# Höhenstufen: (y, x der Front östlich, halbe Breite)
NIV = [(0.35, 18.48, HB), (0.70, 18.52, HB), (1.00, 18.53, HB), (1.15, 18.53, HB), (1.60, 18.48, HB), (1.90, 18.43, HB),
       (2.20, 18.37, HB), (2.45, 18.30, HB), (2.70, 18.20, HB), (2.95, 18.00, 1.47), (3.15, 17.70, 1.20), (3.30, 17.45, 0.80)]
U = [-1, -0.97, -0.92, -0.85, -0.76, -0.62, -0.46, -0.24, -0.03, 0.03, 0.24, 0.46, 0.62, 0.76, 0.85, 0.92, 0.97, 1]   # Stellen quer über die Front (−1 Nord … +1 Süd)
GLAS_ZELLEN = [i for i in range(len(U) - 1) if (U[i] >= 0.03 and U[i + 1] <= 0.46) or (U[i] >= -0.46 and U[i + 1] <= -0.03)]  # Scheiben beiderseits der Mittelstrebe
ACHSEN_O = [14.0, 15.2, 16.4]  # Radsätze des östlichen Drehgestells (das westliche ist gespiegelt)


def spieg(x, s):
    """x auf der Seite s (+1 Osten, −1 Westen) – Spiegelung um die Lokmitte."""
    return XM + s * (x - XM)


def stufe(y):
    """Front-x und halbe Breite bei Höhe y (zwischen den Höhenstufen geradlinig)."""
    for (y1, x1, w1), (y2, x2, w2) in zip(NIV, NIV[1:]):
        if y <= y2:
            t = (y - y1) / (y2 - y1)
            return x1 + (x2 - x1) * t, w1 + (w2 - w1) * t
    return NIV[-1][1], NIV[-1][2]


def nase_x(y, dz):
    """Front-x (östlich) bei Höhe y und Seitenabstand dz von der Mitte."""
    xf, w = stufe(y)
    u = min(1.0, abs(dz) / w)
    return X0 + (xf - X0) * (1 - u ** EXP) ** (1 / EXP)


def quad(bm, pts, soll):
    """Fläche aus Eckpunkten; zeigt die Fläche nicht Richtung `soll`, wird sie gewendet."""
    f = bm.faces.new(pts)
    f.normal_update()
    if f.normal.dot(Vector(soll)) < 0:
        f.normal_flip()
    return f


def flach(mat, pts, soll, mitte=None):
    """Ebenes Vieleck als Fächer (Stern, Scheibe) – nur für sternförmig konvexe Umrisse um `mitte`."""
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in pts]
    c = bm.verts.new(mitte or tuple(sum(p[i] for p in pts) / len(pts) for i in range(3)))
    for a, b in zip(vs, vs[1:] + vs[:1]):
        quad(bm, (c, a, b), soll)
    return fertig(bm, mat, scharf=80)


# ------------------------------------------------------------------ Kasten
def koerper():
    ring = []
    for y, xf, w in NIV:
        o = [(X0 + (xf - X0) * (1 - abs(u) ** EXP) ** (1 / EXP), y, Z0 + w * u) for u in U]
        ring.append(o + [(2 * XM - x, yy, z) for x, yy, z in reversed(o)])
    M = len(ring[0])
    bms = {n: bmesh.new() for n in ('lack_rot', 'lack_creme', 'glas_dunkel', 'dach_grau')}
    zeile = {2: 'lack_creme', 10: 'dach_grau'}
    for j in range(len(NIV) - 1):
        for i in range(M):
            a, b = ring[j][i], ring[j][(i + 1) % M]
            c, d = ring[j + 1][(i + 1) % M], ring[j + 1][i]
            mat = zeile.get(j, 'lack_rot')
            if j in (4, 5, 6) and (i in GLAS_ZELLEN or i - M // 2 in GLAS_ZELLEN):
                mat = 'glas_dunkel'
            bm = bms[mat]
            mx, my, mz = [(a[k] + b[k] + c[k] + d[k]) / 4 for k in range(3)]
            cx = min(max(mx, X0), 2 * XM - X0)
            soll = (mx - cx, max(0.0, my - 2.6) * 4, mz - Z0)
            quad(bm, [bm.verts.new(p) for p in (a, b, c, d)], soll)
    quad(bms['dach_grau'], [bms['dach_grau'].verts.new(p) for p in ring[-1]], (0, 1, 0))      # Dachdeckel
    for n, bm in bms.items():
        fertig(bm, n, scharf=55)


def sonnenblende(s):
    """Schirm über der Frontscheibe, folgt der Rundung des Führerstands."""
    bm = bmesh.new()
    ks = [k for k in range(len(U)) if abs(U[k]) <= 0.86]
    y = 2.70
    inn, aus = [], []
    for k in ks:
        dz = U[k] * HB
        x = nase_x(y, dz)
        tx = nase_x(y, U[min(k + 1, len(U) - 1)] * HB) - nase_x(y, U[max(k - 1, 0)] * HB)
        tz = (U[min(k + 1, len(U) - 1)] - U[max(k - 1, 0)]) * HB
        l = math.hypot(tx, tz) or 1
        nx, nz = tz / l, -tx / l                                   # senkrecht zur Umrisslinie, nach außen
        if nx < 0:
            nx, nz = -nx, -nz
        inn.append((x, Z0 + dz)); aus.append((x + nx * 0.15, Z0 + dz + nz * 0.15))

    def V(p, h):
        return bm.verts.new((spieg(p[0], s), h, p[1]))
    io = [V(p, 2.735) for p in inn]; ao = [V(p, 2.745) for p in aus]
    au = [V(p, 2.705) for p in aus]; iu = [V(p, 2.69) for p in inn]
    for k in range(len(ks) - 1):
        quad(bm, (io[k], io[k + 1], ao[k + 1], ao[k]), (0, 1, 0))
        quad(bm, (ao[k], ao[k + 1], au[k + 1], au[k]), (s, 0, 0))
        quad(bm, (au[k], au[k + 1], iu[k + 1], iu[k]), (0, -1, 0))
    for r, sg in ((0, -1), (len(ks) - 1, 1)):
        quad(bm, (io[r], ao[r], au[r], iu[r]), (0, 0, sg))
    fertig(bm, 'lack_rot', scharf=60)


# ------------------------------------------------------------------ Enden
def stern(s):
    """Roter Stern mit Silberrand auf der Front, unter der Scheibe."""
    yc = 1.37
    for r_a, mat, dx in ((0.19, 'chrom', 0.004), (0.15, 'rot', 0.009)):
        pts = []
        for k in range(10):
            r = r_a if k % 2 == 0 else r_a * 0.42
            ang = math.radians(90 + k * 36)
            dz, y = r * math.cos(ang), yc + r * math.sin(ang)
            pts.append((spieg(nase_x(y, dz) + dx, s), y, Z0 + dz))
        flach(mat, pts, (s, 0, 0), mitte=(spieg(nase_x(yc, 0) + dx, s), yc, Z0))


def scheinwerfer(s, dz):
    """Großer Scheinwerfer: Messinggehäuse mit Glaskuppe, zeigt nach vorn (x)."""
    y = 0.88
    x = spieg(nase_x(y, abs(dz)) - 0.012, s)
    grad = -90 * s
    drehe(dreh('messing', [(0.17, 0), (0.17, 0.04), (0.145, 0.065), (0.0, 0.065)], x, y, Z0 + dz, 14), (x, y, Z0 + dz), 'z', grad)
    drehe(dreh('lampenglas', [(0.125, 0.055), (0.12, 0.075), (0.08, 0.105), (0.0, 0.115)], x, y, Z0 + dz, 14), (x, y, Z0 + dz), 'z', grad)


def ende(s):
    """Pufferbohle, Puffer, Haken, Schienenräumer, Leuchten, Stern, Schirm – an der östlichen (s = 1) oder westlichen Spitze."""
    xb = 18.56
    kiste('fahrwerk', spieg(17.6, s), 0.12, Z0 - 1.5, spieg(xb, s), 0.80, Z0 + 1.5, r=0.03)          # Pufferbohle
    # Rahmen um das Nummernschild der App (Schild x = 18,61, 0,7 × 0,22 auf y 0,62, nur im Osten)
    if s > 0:
        for (x1, y1, z1, x2, y2, z2) in ((18.57, 0.50, Z0 - 0.39, 18.63, 0.53, Z0 + 0.39), (18.57, 0.71, Z0 - 0.39, 18.63, 0.74, Z0 + 0.39),
                                         (18.57, 0.53, Z0 - 0.39, 18.63, 0.71, Z0 - 0.365), (18.57, 0.53, Z0 + 0.365, 18.63, 0.71, Z0 + 0.39)):
            kiste('chrom', x1, y1, z1, x2, y2, z2, r=0)
    for dz in (-1.0, 1.0):                                                                              # Puffer
        x = spieg(xb - 0.02, s)
        drehe(dreh('fahrwerk', [(0.055, 0), (0.055, 0.2), (0.0, 0.2)], x, 0.46, Z0 + dz, 6), (x, 0.46, Z0 + dz), 'z', -90 * s)
        x = spieg(xb + 0.18, s)
        drehe(dreh('chrom', [(0.125, 0), (0.125, 0.035), (0.0, 0.035)], x, 0.46, Z0 + dz, 10), (x, 0.46, Z0 + dz), 'z', -90 * s)
    kiste('fahrwerk', spieg(xb - 0.02, s), 0.40, Z0 - 0.07, spieg(xb + 0.25, s), 0.54, Z0 + 0.07, r=0)   # Kupplungshaken
    kiste('fahrwerk', spieg(xb + 0.16, s), 0.30, Z0 - 0.06, spieg(xb + 0.22, s), 0.50, Z0 + 0.06, r=0)
    kiste('fahrwerk', spieg(18.42, s), -0.48, Z0 - 0.75, spieg(18.46, s), 0.12, Z0 + 0.75, r=0)       # Schienenräumer
    kiste('fahrwerk', spieg(18.30, s), -0.50, Z0 - 0.72, spieg(18.44, s), -0.44, Z0 + 0.72, r=0)
    for dz in (-1.32, 1.32):                                                                            # rote Schlussleuchten an der Bohle
        x = spieg(xb, s)
        drehe(dreh('rot', [(0.065, 0), (0.065, 0.025), (0.0, 0.025)], x, 0.62, Z0 + dz, 8), (x, 0.62, Z0 + dz), 'z', -90 * s)
    scheinwerfer(s, -0.70)
    scheinwerfer(s, 0.70)
    stern(s)
    sonnenblende(s)


# ------------------------------------------------------------------ Südseite
def sued(mat, x1, x2, y1, y2, ab=0.002, dick=0.004):
    kiste(mat, x1, y1, ZS + ab, x2, y2, ZS + ab + dick, r=0)


def seitenfenster(x1, x2):
    sued('dunkel', x1 - 0.03, x2 + 0.03, 1.72, 2.58, 0.002, 0.003)
    sued('glas_dunkel', x1, x2, 1.75, 2.55, 0.005, 0.003)


def tuer(x1, x2, links):
    """Führerstandstür mit Fensterchen, Messing-Handstangen, Griff und zwei Tritten."""
    for (a, b, c, d) in ((x1, x2, 0.50, 0.53), (x1, x2, 2.40, 2.43), (x1, x1 + 0.03, 0.53, 2.40), (x2 - 0.03, x2, 0.53, 2.40)):
        sued('dunkel', a, b, c, d)
    sued('dunkel', x1 + 0.17, x2 - 0.17, 1.58, 2.22)
    sued('glas_dunkel', x1 + 0.2, x2 - 0.2, 1.61, 2.19, 0.006, 0.003)
    gx = x2 - 0.09 if links else x1 + 0.09
    kiste('messing', gx - 0.03, 1.22, ZS + 0.002, gx + 0.03, 1.28, ZS + 0.04, r=0)                      # Türgriff
    for x in (x1 - 0.07, x2 + 0.07):                                                                   # Handstangen
        rohr('messing', [(x, 0.62, ZS + 0.002), (x, 0.62, ZS + 0.08), (x, 2.2, ZS + 0.08), (x, 2.2, ZS + 0.002)], 0.014, seg=6)
    for y, t in ((0.12, 0.24), (0.29, 0.20)):                                                          # Tritte
        kiste('fahrwerk', x1 - 0.02, y, ZS - 0.01, x2 + 0.02, y + 0.03, ZS + t, r=0)
    for x in (x1, x2 - 0.03):
        kiste('fahrwerk', x, 0.13, ZS - 0.005, x + 0.03, 0.31, ZS + 0.16, r=0)


def gitter(x1, x2):
    """Lüftungsgitter mit Lamellen."""
    sued('dunkel', x1, x2, 1.75, 2.58, 0.002, 0.004)
    for k in range(8):
        y = 1.80 + k * 0.095
        kiste('lack_rot', x1 + 0.04, y, ZS + 0.006, x2 - 0.04, y + 0.045, ZS + 0.03, r=0)


def suedseite():
    for s in (1, -1):
        a, b = sorted((spieg(16.55, s), spieg(17.45, s)))
        seitenfenster(a, b)
        a, b = sorted((spieg(15.55, s), spieg(16.35, s)))
        tuer(a, b, links=s > 0)
    for c in (XM - 1.5, XM, XM + 1.5):
        gitter(c - 0.65, c + 0.65)


# ------------------------------------------------------------------ Fahrwerk
def rad(x, yc, z, sicht):
    """Rad um die z-Achse; sichtbare (Süd-)Räder mit roten Speichen, Nabe und Achslager."""
    r = 0.5
    if sicht:
        prof = [(0.0, -0.035), (r - 0.07, -0.035), (r - 0.07, -0.055), (r, -0.055), (r, 0.055), (r - 0.07, 0.055), (r - 0.07, 0.035), (0.0, 0.035)]
        seg = 16
    else:
        prof = [(0.0, -0.05), (r, -0.05), (r, 0.05), (0.0, 0.05)]
        seg = 10
    drehe(dreh('fahrwerk', prof, x, yc, z, seg), (x, yc, z), 'x', 90)
    if not sicht:
        return
    for k in range(5):                                                                                # zehn Speichen aus fünf Balken
        o = kiste('lack_rot', x - (r - 0.1), yc - 0.03, z + 0.036 + 0.002 * k, x + (r - 0.1), yc + 0.03, z + 0.040 + 0.002 * k, r=0)
        drehe(o, (x, yc, z), 'z', k * 36)
    drehe(dreh('chrom', [(0.1, -0.075), (0.1, 0.075), (0.0, 0.075)], x, yc, z, 8), (x, yc, z), 'x', 90)   # Nabe
    kiste('dunkel', x - 0.13, yc - 0.1, z + 0.07, x + 0.13, yc + 0.1, z + 0.17, r=0)                    # Achslager


def fahrwerk():
    yc = -0.42
    achsen = ACHSEN_O + [2 * XM - a for a in ACHSEN_O]
    for x in achsen:
        rad(x, yc, Z0 + 0.76, True)
        rad(x, yc, Z0 - 0.76, False)
        kiste('dunkel', x - 0.06, yc - 0.06, Z0 - 0.78, x + 0.06, yc + 0.06, Z0 + 0.78, r=0)         # Achse
    for s in (1, -1):
        a, b = sorted((spieg(13.75, s), spieg(16.75, s)))
        kiste('fahrwerk', a, -0.50, Z0 + 0.86, b, -0.27, Z0 + 0.94, r=0)                               # Drehgestellrahmen außen (Süd)
        kiste('fahrwerk', a, -0.50, Z0 - 0.94, b, -0.27, Z0 - 0.86, r=0)                               # … und Nord
        for x1, x2 in ((16.8, 17.15), (13.35, 13.65)):                                                  # Sandkästen (Süd)
            a, b = sorted((spieg(x1, s), spieg(x2, s)))
            kiste('fahrwerk', a, -0.30, Z0 + 0.84, b, 0.06, Z0 + 1.10, r=0)
        a, b = sorted((spieg(14.0, s), spieg(16.4, s)))
        kiste('fahrwerk', a - 0.05, -0.32, Z0 - 0.7, b + 0.05, -0.22, Z0 + 0.7, r=0)                  # Querträger
    kiste('fahrwerk', 7.8, 0.10, Z0 - 1.40, 18.35, 0.38, Z0 + 1.40, r=0)                                # Rahmen unter dem Kasten


# ------------------------------------------------------------------ Dach
def stromabnehmer(x, oben):
    """Scherenstromabnehmer auf vier Isolatoren; oben = hochgefahren."""
    for dx in (-0.45, 0.45):
        for dz in (-0.45, 0.45):
            kiste('lack_creme', x + dx - 0.04, 3.3, Z0 + dz - 0.04, x + dx + 0.04, 3.52, Z0 + dz + 0.04, r=0)
    kiste('dunkel', x - 0.62, 3.52, Z0 - 0.58, x + 0.62, 3.58, Z0 + 0.58, r=0)
    ht = 4.22 if oben else 3.7
    for dz in (-0.4, 0.4):
        rohr('dunkel', [(x - 0.55, 3.6, Z0 + dz - 0.015), (x + 0.5, ht, Z0 + dz - 0.015)], 0.026, seg=6)
        rohr('dunkel', [(x + 0.55, 3.6, Z0 + dz + 0.015), (x - 0.5, ht, Z0 + dz + 0.015)], 0.026, seg=6)
    kiste('dunkel', x - 0.55, ht - 0.03, Z0 - 0.5, x - 0.45, ht + 0.03, Z0 + 0.5, r=0)
    kiste('dunkel', x + 0.45, ht - 0.03, Z0 - 0.5, x + 0.55, ht + 0.03, Z0 + 0.5, r=0)
    kiste('chrom', x - 0.08, ht + 0.03, Z0 - 0.78, x + 0.08, ht + 0.08, Z0 + 0.78, r=0)                # Schleifstück
    for dz in (-0.78, 0.78):
        kiste('chrom', x - 0.05, ht + 0.05, Z0 + dz - 0.02, x + 0.05, ht + 0.14, Z0 + dz + 0.02, r=0)  # Hörner


def dach():
    stromabnehmer(10.0, True)
    stromabnehmer(14.5, False)
    rohr('dunkel', [(10.0, 3.62, Z0), (10.0, 3.8, Z0), (12.0, 3.8, Z0), (14.5, 3.8, Z0), (14.5, 3.62, Z0)], 0.025, seg=6)   # Dachleitung
    for x in (11.2, 13.3):
        kiste('lack_creme', x - 0.04, 3.3, Z0 - 0.04, x + 0.04, 3.8, Z0 + 0.04, r=0)
    kiste('dach_grau', 11.5, 3.3, Z0 - 0.4, 12.6, 3.55, Z0 + 0.4, r=0)                                  # Hauptschalter


def bau():
    koerper()
    ende(1)
    ende(-1)
    suedseite()
    fahrwerk()
    dach()
    kiste('fahrwerk', 7.55, 0.50, Z0 - 0.12, 7.9, 0.74, Z0 + 0.12, r=0)                                 # Kupplung zu Wagen 7
