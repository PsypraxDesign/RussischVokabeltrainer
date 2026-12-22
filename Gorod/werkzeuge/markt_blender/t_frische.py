"""Frischeabteilung: Obst- und Gemüseregal an der Westwand, Melonenkiste, Brotstand.
Maße wie module/supermarket/raum3d_moebel.js (holzkiste, lage, obstregal, brotstand) und die Aufrufe in raum3d.js (OBST):
Jede Holzkiste liegt genau wie dort – Obst, Gemüse, Melonen und Brote zeichnet die App hinein."""
import math

import bmesh

from kit import schild
from raum import X1
from werkstatt import PROXYS, drehe, fertig, kiste

# (z, Stufe, Kreideschild) – wie die Liste OBST in raum3d.js
OBST = [(-5.5, 0, 'kartofel'), (-4.5, 0, 'luk'), (-3.5, 0, 'morkov'), (-2.5, 0, 'kapusta'), (-1.25, 0, 'yabloki'), (-0.25, 0, 'banany'),
        (0.75, 0, 'limony'), (1.75, 0, 'pomidory'), (2.75, 0, 'ogurtsy'), (3.75, 0, 'perets'),
        (4.5, 1, None), (-5.5, 1, None), (-4.5, 1, None), (-3.5, 1, 'apelsiny'), (-2.5, 1, None), (-1.25, 1, None), (-0.25, 1, 'grushi'),
        (0.75, 1, None), (1.75, 1, None), (2.75, 1, None), (3.75, 1, None)]
# Stufe → Abstand von der Wand, Höhe, Neigung (rad) der Kiste
STUFEN = {0: (0.66, 0.5, 0.2), 1: (0.36, 1.02, 0.42)}
RZ1, RZ2 = -6.1, 5.1
FELDER = (-6.04, -5.0, -4.0, -3.0, -1.875, -0.75, 0.25, 1.25, 2.25, 3.25, 4.25, 5.04)       # Grenzen zwischen den Plätzen


def schatten(*a):
    return kiste('proxy', *a, r=0, liste=PROXYS)


def prisma(mat, punkte, x1, x2):
    """Profil [(z, y) …] entlang x von x1 bis x2 ausziehen (Seitenwangen)."""
    bm = bmesh.new()
    a = [bm.verts.new((x1, y, z)) for z, y in punkte]
    b = [bm.verts.new((x2, y, z)) for z, y in punkte]
    n = len(punkte)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(a)
    bm.faces.new(list(reversed(b)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return fertig(bm, mat)


def schildchen(feld, x, y, z, breit, hoch, blick):
    """Kreideschild mit hellem Holzrahmen; (x, y, z) = Mitte der Schriftfläche."""
    r, t = 0.016, 0.014
    s = {'O': 1, 'N': -1, 'S': 1}[blick]
    if blick == 'O':
        kiste('m_holz', x - t, y - hoch / 2 - r, z - breit / 2 - r, x - 0.0015, y + hoch / 2 + r, z + breit / 2 + r, r=0.004)
    else:
        kiste('m_holz', x - breit / 2 - r, y - hoch / 2 - r, z - s * t, x + breit / 2 + r, y + hoch / 2 + r, z - s * 0.0015, r=0.004)
    schild('k_' + feld, x, y, z, breit, hoch, blick)


# ------------------------------------------------------------------ Holzkiste aus Latten
def holzkiste(ox, oy, oz, neig, rechts=0.47):
    """Außen 0,94 × 0,56 × 0,15, Ursprung = Mitte der Unterseite; erst um neig (rad) nach vorn gekippt, dann nach Osten gedreht.
    rechts = Ende zur kleineren z-Koordinate hin (kürzer, wo sich zwei Kisten der App überschneiden würden)."""
    w, d, h, s = 0.94, 0.56, 0.15, 0.014
    teile = []
    li = -w / 2
    re = rechts                                                                               # sonst w / 2

    def brett(x1, y1, z1, x2, y2, z2, r=0.0, mat='m_holz'):
        teile.append(kiste(mat, ox + x1, oy + y1, oz + z1, ox + x2, oy + y2, oz + z2, r=r))
    brett(li + s, 0.0015, -d / 2 + s, re - s, s, d / 2 - s)                                   # Boden
    for ya, yb in ((0.0, 0.064), (0.09, h)):                                                  # je Seite zwei Latten
        for q in (-1, 1):
            brett(li, ya, q * (d / 2 - s), re, yb, q * d / 2, r=0.003)
        for aussen, innen in ((li, li + s), (re, re - s)):
            brett(aussen, ya + 0.001, -d / 2 + s, innen, yb - 0.001, d / 2 - s)
    for innen, q in ((li + s, 1), (re - s, -1)):                                              # Eckpfosten
        for p in (-1, 1):
            brett(innen, 0.004, p * (d / 2 - s), innen + q * 0.028, h - 0.004, p * (d / 2 - s - 0.028), mat='m_holz_d')
    teile.append(schatten(ox - 0.4, oy + s + 0.03, oz - 0.21, ox + min(0.4, rechts - 0.06), oy + 0.075, oz + 0.21))
    for o in teile:
        drehe(o, (ox, oy, oz), 'x', math.degrees(neig))
        drehe(o, (ox, oy, oz), 'y', 90)


def schraege(mat, ox, oy, oz1, oz2, neig, unter=0.003, dick=0.022, tief=0.56):
    """Brett unter einer Kistenreihe: gleiche Neigung wie die Kisten, Oberseite knapp unter deren Boden."""
    o = kiste(mat, ox - tief / 2, oy - unter - dick, oz1, ox + tief / 2, oy - unter, oz2, r=0)
    drehe(o, (ox, oy, (oz1 + oz2) / 2), 'z', -math.degrees(neig))


# ------------------------------------------------------------------ Regal an der Westwand
def obstregal():
    H, E, M, G = 'm_holz_d', 'm_holz', 'messing', 'm_gruen_d'
    xw = X1
    # Unterbau bis 0,44: Sockel, Korpus, Rahmen mit hellen Füllungen, Eichenbord mit Messingstange
    kiste('dunkel', xw + 0.01, 0, RZ1 + 0.01, xw + 0.93, 0.072, RZ2 - 0.01, r=0)
    kiste(H, xw + 0.012, 0.07, RZ1 + 0.012, xw + 0.955, 0.405, RZ2 - 0.012, r=0)
    kiste(E, xw + 0.011, 0.405, RZ1 + 0.011, xw + 0.978, 0.438, RZ2 - 0.011, r=0.008)
    kiste(M, xw + 0.954, 0.072, RZ1 + 0.013, xw + 0.964, 0.084, RZ2 - 0.013, r=0)
    for a, b in zip(FELDER, FELDER[1:]):
        kiste(E, xw + 0.954, 0.14, a + 0.085, xw + 0.962, 0.355, b - 0.085, r=0.003)           # Füllung
        for c, d, u, o in ((a + 0.055, b - 0.055, 0.11, 0.128), (a + 0.055, b - 0.055, 0.367, 0.385)):
            kiste(H, xw + 0.954, u, c, xw + 0.972, o, d, r=0.005)
        for c, d in ((a + 0.055, a + 0.073), (b - 0.073, b - 0.055)):
            kiste(H, xw + 0.954, 0.127, c, xw + 0.971, 0.368, d, r=0.004)
    for z in FELDER[1:-1]:
        kiste(H, xw + 0.954, 0.085, z - 0.028, xw + 0.978, 0.404, z + 0.028, r=0.006)
    # untere Reihe: schräge Auflage; dahinter die Stufe (weit genug zurück, damit die Kisten frei liegen)
    schraege(H, xw + 0.66, 0.5, RZ1 + 0.02, RZ2 - 0.02, 0.2)
    kiste(H, xw + 0.012, 0.437, RZ1 + 0.013, xw + 0.36, 0.9, RZ2 - 0.013, r=0)
    for z in FELDER:                                                                          # Stützen der oberen Reihe
        kiste(H, xw + 0.359, 0.62, z - 0.018, xw + 0.5, 0.94, z + 0.018, r=0.006)
    schraege(H, xw + 0.36, 1.02, RZ1 + 0.021, RZ2 - 0.021, 0.42)
    # Rückwand: dunkles Holz, grüne Felder hinter den Schildern, Pfeiler, Messingschiene
    kiste(H, xw + 0.008, 0.9, RZ1 + 0.012, xw + 0.052, 2.3, RZ2 - 0.012, r=0)
    for a, b in zip(FELDER, FELDER[1:]):
        kiste(G, xw + 0.051, 1.27, a + 0.05, xw + 0.058, 2.1, b - 0.05, r=0)
        for c, d, u, o in ((a + 0.085, b - 0.085, 1.31, 1.318), (a + 0.085, b - 0.085, 2.062, 2.07), (a + 0.085, a + 0.093, 1.318, 2.062), (b - 0.093, b - 0.085, 1.318, 2.062)):
            kiste(M, xw + 0.056, u, c, xw + 0.062, o, d, r=0)                                  # feiner Messingrahmen im Feld
    for z in FELDER[1:-1]:
        kiste(H, xw + 0.051, 1.2, z - 0.035, xw + 0.082, 2.19, z + 0.035, r=0.008)
    kiste(M, xw + 0.078, 2.135, RZ1 + 0.03, xw + 0.094, 2.15, RZ2 - 0.03, r=0.004)
    kiste(H, xw + 0.051, 2.17, RZ1 + 0.02, xw + 0.075, 2.301, RZ2 - 0.02, r=0.004)
    # Wangen an beiden Enden, abgestuft wie das Regal
    for a, b in ((RZ1, RZ1 + 0.06), (RZ2 - 0.06, RZ2)):
        kiste(H, xw + 0.004, 0, a, xw + 0.99, 0.62, b, r=0.012)
        kiste(H, xw + 0.005, 0.618, a + 0.001, xw + 0.7, 1.1, b - 0.001, r=0.012)
        kiste(H, xw + 0.006, 1.098, a + 0.002, xw + 0.34, 2.3, b - 0.002, r=0.008)
        kiste(M, xw + 0.985, 0.08, a + 0.02, xw + 0.996, 0.56, b - 0.02, r=0.003)
    # Bord oben mit Blende und Lichtleiste
    kiste(H, xw + 0.003, 2.3, RZ1 - 0.01, xw + 0.5, 2.35, RZ2 + 0.01, r=0.006)
    kiste(H, xw + 0.49, 2.255, RZ1 - 0.012, xw + 0.53, 2.352, RZ2 + 0.012, r=0.006)
    kiste(M, xw + 0.528, 2.268, RZ1 - 0.013, xw + 0.537, 2.28, RZ2 + 0.013, r=0)
    kiste(E, xw + 0.002, 2.35, RZ1 - 0.025, xw + 0.56, 2.376, RZ2 + 0.025, r=0.009)
    kiste('m_led', xw + 0.39, 2.278, RZ1 + 0.1, xw + 0.45, 2.299, RZ2 - 0.1, r=0)
    # Kisten und Schilder
    for z, stufe, name in OBST:
        ab, y, neig = STUFEN[stufe]
        holzkiste(xw + ab, y, z, neig, 0.273 if z == 4.5 else 0.47)    # 4,5 und 3,75 oben liegen nur 0,75 m auseinander
        if not name:
            continue
        if stufe:
            schildchen(name, xw + 0.078, 1.46, z, 0.34, 0.17, 'O')
        else:
            schildchen(name, xw + 0.995, 0.3, z, 0.4, 0.2, 'O')


# ------------------------------------------------------------------ Melonenkiste
def melonenkiste():
    """1,3 × 1,1 m, Boden bei 0,14, Wände bis 0,62; Schild АРБУЗЫ an der Nordseite."""
    x, z = -9.2, 6.6
    E, H, M = 'm_holz', 'm_holz_d', 'messing'
    kiste('dunkel', x - 0.62, 0, z - 0.52, x + 0.62, 0.122, z + 0.52, r=0)
    kiste(H, x - 0.62, 0.12, z - 0.52, x + 0.62, 0.14, z + 0.52, r=0)
    for ya, yb in ((0.121, 0.265), (0.295, 0.44), (0.47, 0.618)):                               # drei Latten je Seite
        for q in (-1, 1):
            kiste(E, x - 0.65, ya, z + q * 0.52, x + 0.65, yb, z + q * 0.55, r=0.005)
            kiste(E, x + q * 0.62, ya + 0.001, z - 0.519, x + q * 0.65, yb - 0.001, z + 0.519, r=0.005)
    for q in (-1, 1):
        for p in (-1, 1):                                                                        # Eckpfosten mit Messingkappe
            kiste(H, x + q * 0.6, 0, z + p * 0.5, x + q * 0.665, 0.63, z + p * 0.565, r=0.008)
            kiste(M, x + q * 0.597, 0.63, z + p * 0.497, x + q * 0.668, 0.648, z + p * 0.568, r=0.006)
    for q in (-1, 1):                                                                            # Pfosten des Schilds
        kiste(H, x + q * 0.15, 0.6, z - 0.548, x + q * 0.18, 0.76, z - 0.524, r=0.004)
    schildchen('arbuzy', x, 0.82, z - 0.562, 0.4, 0.2, 'N')
    schatten(x - 0.5, 0.24, z - 0.36, x + 0.46, 0.4, z + 0.36)


# ------------------------------------------------------------------ Brotstand
def brotstand():
    """x 0,9 … 2,3, Rückseite z 2,45, nach Süden; Böden bei 0,42 / 0,82 / 1,20, um 0,3 rad geneigt."""
    x1, x2, z = 0.9, 2.3, 2.45
    E, H, M, K = 'm_holz', 'm_holz_d', 'messing', 'm_korb'
    xm, w = (x1 + x2) / 2, x2 - x1
    for a in (x1, x2 - 0.04):                                                                   # Wangen mit schräger Front
        prisma(E, [(z, 0), (z + 0.6, 0), (z + 0.6, 0.72), (z + 0.53, 1.36), (z + 0.36, 1.75), (z, 1.75)], a, a + 0.04)
    kiste(H, x1 + 0.039, 0.002, z + 0.002, x2 - 0.039, 1.748, z + 0.03, r=0)
    for i in range(1, 8):                                                                       # Fugen der Rückwand
        u = x1 + 0.04 + i * (w - 0.08) / 8
        kiste(E, u - 0.004, 0.31, z + 0.029, u + 0.004, 1.74, z + 0.034, r=0)
    # Unterschrank mit Korbgeflecht
    kiste('dunkel', x1 + 0.041, 0, z + 0.03, x2 - 0.041, 0.052, z + 0.56, r=0)
    kiste(H, x1 + 0.039, 0.05, z + 0.029, x2 - 0.039, 0.3, z + 0.575, r=0.004)
    for a, b in ((x1 + 0.09, xm - 0.03), (xm + 0.03, x2 - 0.09)):
        kiste(K, a, 0.085, z + 0.574, b, 0.265, z + 0.583, r=0)
        for c, d, u, o in ((a - 0.018, b + 0.018, 0.067, 0.086), (a - 0.018, b + 0.018, 0.264, 0.283), (a - 0.018, a + 0.001, 0.085, 0.265), (b - 0.001, b + 0.018, 0.085, 0.265)):
            kiste(E, c, u, z + 0.574, d, o, z + 0.592, r=0.003)
    for y in (0.42, 0.82, 1.2):
        mitte = (xm, y + 0.0125, z + 0.31)
        brett = kiste(E, x1 + 0.0395, y, z + 0.05, x2 - 0.0395, y + 0.025, z + 0.57, r=0.004)
        drehe(brett, mitte, 'x', math.degrees(0.3))
        kiste(E, x1 + 0.04, y - 0.07, z + 0.56, x2 - 0.04, y, z + 0.58, r=0.004)                # Lippe
        kiste(K, x1 + 0.06, y - 0.058, z + 0.579, x2 - 0.06, y - 0.012, z + 0.586, r=0)         # Flechtband
        kiste(M, x1 + 0.04, y - 0.002, z + 0.558, x2 - 0.04, y + 0.008, z + 0.582, r=0.003)
    # Kopf: Schildbrett, Säulchen und kleines Dach mit grün-cremefarbenem Behang
    kiste(H, x1 + 0.1, 1.748, z + 0.003, x2 - 0.1, 2.06, z + 0.045, r=0.006)
    kiste(E, xm - 0.52, 1.765, z + 0.044, xm + 0.52, 2.04, z + 0.055, r=0.004)
    schild('khleb', xm, 1.903, z + 0.0565, 0.96, 0.256, 'S')
    for a in (x1, x2 - 0.04):
        kiste(H, a + 0.001, 1.749, z + 0.002, a + 0.039, 2.075, z + 0.07, r=0.006)
    dach = kiste('m_gruen', x1 - 0.06, 2.07, z - 0.005, x2 + 0.06, 2.1, z + 0.5, r=0.006)
    drehe(dach, (xm, 2.1, z), 'x', 13)
    first = kiste(E, x1 - 0.07, 2.075, z - 0.022, x2 + 0.07, 2.118, z + 0.045, r=0.008)
    drehe(first, (xm, 2.1, z), 'x', 13)
    vz, vy = z + 0.487, 2.1 - 0.5 * math.sin(math.radians(13))                                   # Vorderkante des Dachs
    n = 10
    b = (w + 0.12) / n
    for i in range(n):                                                                           # Zackenbehang
        a = x1 - 0.06 + i * b
        farbe = 'm_regal' if i % 2 else 'm_gruen'
        bm = bmesh.new()
        punkte = [(a, vy), (a, vy - 0.05), (a + b * 0.22, vy - 0.074), (a + b * 0.5, vy - 0.083), (a + b * 0.78, vy - 0.074), (a + b, vy - 0.05), (a + b, vy)]
        vorn = [bm.verts.new((u, v, vz)) for u, v in punkte]
        bm.faces.new(vorn)
        hinten = [bm.verts.new((u, v, vz - 0.006)) for u, v in punkte]
        bm.faces.new(list(reversed(hinten)))
        bm.normal_update()
        if bm.faces[:][0].normal.z < 0:
            bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
        fertig(bm, farbe)
    kiste(M, x1 - 0.065, vy - 0.006, vz - 0.008, x2 + 0.065, vy + 0.008, vz + 0.006, r=0.003)


def bau():
    obstregal()
    melonenkiste()
    brotstand()
