"""Möbel und Schulsachen des Klassenzimmers: Lehrertisch mit Globus, neun Schulbänke, die Sachen auf der ersten Bank rechts,
Ranzen, Bücherschrank, Garderobe, Papierkorb. Lagen: LIESMICH.md (x Ost, y hoch, z Süd; Meter).

Es wird sparsam modelliert (die Bänke stehen neunmal da); Menschen, Scheiben und Lichter baut hier niemand."""
import math
import random

import bmesh
from mathutils import Vector

from kit import bild, blatt, gruppe, schlauch, uv
from werkstatt import dreh, fertig, kiste, kugel, rohr, zylinder

zufall = random.Random(23)

SPALTEN, REIHEN = (-2.7, -0.75, 1.25), (-0.7, 0.7, 2.1)
BY = 0.66                                   # Oberkante der Schulbank
LY = 0.75                                   # Oberkante des Lehrertischs
BUNT = ('k_rot', 'k_blau', 'k_gelb', 'k_gruen', 'k_ton', 'k_bank')


# ------------------------------------------------------------------ kleine Helfer
def viereck(mat, a, b, c, d):
    """Einzelne Fläche (2 Dreiecke), Ecken gegen den Uhrzeigersinn von der sichtbaren Seite her."""
    bm = bmesh.new()
    bm.faces.new([bm.verts.new(p) for p in (a, b, c, d)])
    return fertig(bm, mat)


def polygon(mat, punkte):
    bm = bmesh.new()
    bm.faces.new([bm.verts.new(p) for p in punkte])
    return fertig(bm, mat)


def liegt(mat, x1, z1, x2, z2, y):
    """Waagrechte Fläche, von oben sichtbar."""
    return viereck(mat, (x1, y, z2), (x2, y, z2), (x2, y, z1), (x1, y, z1))


def liegt_bild(feld, x1, z1, x2, z2, y):
    """Bild flach auf dem Tisch, Oberkante im Norden (von Süden lesbar)."""
    return bild(feld, (x1, y, z2), (x2, y, z2), (x2, y, z1), (x1, y, z1))


def stab(mat, a, b, r, seg=6):
    return rohr(mat, [a, b], r, seg=seg)


def spitze(mat, x, y, z, r, h, seg=6):
    return dreh(mat, [(r, 0), (0, h)], x, y, z, seg)


def loft(mat, ringe, deckel=True, **kw):
    """Haut über eine Folge gleich langer Punktringe (Jacken, Beutel)."""
    bm = bmesh.new()
    vs = [[bm.verts.new(p) for p in r] for r in ringe]
    n = len(ringe[0])
    for a, b in zip(vs, vs[1:]):
        for i in range(n):
            bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    if deckel:
        bm.faces.new(vs[0][::-1]); bm.faces.new(vs[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    kw.setdefault('scharf', 70)
    return fertig(bm, mat, **kw)


# ================================================================== Schulbänke
def schulbank(x, z):
    """Tisch mit Holzplatte, Stiftrinne, Ablagefach und lackiertem Rohrgestell."""
    kiste('k_holz', x - 0.6, BY - 0.028, z - 0.25, x + 0.6, BY, z + 0.25, r=0.009)
    liegt('k_holz_d', x - 0.2, z - 0.238, x + 0.2, z - 0.222, BY + 0.0012)          # Stiftrinne
    # Ablagefach unter der Platte, nach Süden offen
    kiste('k_holz', x - 0.521, BY - 0.155, z - 0.2, x + 0.521, BY - 0.14, z + 0.14, r=0)
    kiste('k_bank', x - 0.521, BY - 0.15, z - 0.215, x + 0.521, BY - 0.03, z - 0.197, r=0)
    for s in (-1, 1):
        kiste('k_bank', x + s * 0.512, BY - 0.158, z - 0.2, x + s * 0.53, BY - 0.026, z + 0.14, r=0)
        xs = x + s * 0.55
        rohr('k_bank', [(xs, 0.03, z - 0.19), (xs, BY - 0.02, z - 0.13), (xs, BY - 0.02, z + 0.1), (xs, 0.03, z + 0.17)], 0.019, seg=5)
        rohr('k_bank', [(xs, 0.028, z - 0.23), (xs, 0.028, z + 0.22)], 0.019, seg=4)      # Kufe
    stab('k_bank', (x - 0.55, 0.17, z - 0.17), (x + 0.55, 0.17, z - 0.17), 0.014)        # Fußstange


def stuhl(x, z, dreh_grad=0.0):
    """Kinderstuhl: Sitzhöhe 0,42, Lehne im Süden; das Gestell läuft hinten in einem Bogen zur Lehne hinauf."""
    with gruppe((x, 0, z), dreh_grad):
        kiste('k_holz', x - 0.165, 0.396, z - 0.155, x + 0.165, 0.42, z + 0.15, r=0.01)
        kiste('k_holz', x - 0.175, 0.6, z + 0.152, x + 0.175, 0.74, z + 0.174, r=0.006)
        for s in (-1, 1):
            u = x + s * 0.14
            rohr('k_bank', [(u, 0.0, z - 0.145), (u, 0.388, z - 0.12), (u, 0.388, z + 0.09), (u, 0.43, z + 0.14), (u, 0.72, z + 0.185)], 0.0135, seg=4)
            stab('k_bank', (u, 0.388, z + 0.11), (u, 0.0, z + 0.17), 0.0135, seg=4)
        stab('k_bank', (x - 0.14, 0.18, z + 0.142), (x + 0.14, 0.18, z + 0.142), 0.009, seg=4)


def offenes_heft(x, z, grad, umschlag, buch=False):
    """Aufgeschlagenes Heft oder Buch mit Zeilen, leicht schräg; daneben ein Stift."""
    b, t = (0.15, 0.21) if buch else (0.135, 0.19)
    y = BY
    with gruppe((x, y, z), grad):
        kiste(umschlag, x - b - 0.006, y, z - t / 2 - 0.006, x + b + 0.006, y + 0.005, z + t / 2 + 0.006, r=0)
        h = 0.02 if buch else 0.009
        for s in (-1, 1):
            # Seite, zur Mitte hin gewölbt
            pts = [(0.0, 0.006), (s * 0.022, h + 0.004), (s * b * 0.55, h), (s * b, h - 0.003)]
            for (a, ya), (c, yc) in zip(pts, pts[1:]):
                q = sorted(((a, ya), (c, yc)))
                viereck('k_leiste', (x + q[0][0], y + q[0][1], z + t / 2), (x + q[1][0], y + q[1][1], z + t / 2),
                        (x + q[1][0], y + q[1][1], z - t / 2), (x + q[0][0], y + q[0][1], z - t / 2))
            # Schnittkante vorn (nach Süden)
            kante = [(0.0, 0.0052), (s * b, 0.0052)] + pts[::-1]
            polygon('k_leiste', [(x + q, y + v, z + t / 2) for q, v in (kante if s > 0 else kante[::-1])])

            def auf(q):                                     # Höhe der Seite im Abstand q von der Mitte
                for (a, ya), (c, yc) in zip(pts, pts[1:]):
                    if q <= abs(c):
                        return ya + (yc - ya) * (q - abs(a)) / (abs(c) - abs(a))
                return pts[-1][1]
            for i in range(5):
                v = z - t / 2 + 0.035 + i * 0.031
                ende = b * (0.88 if i % 3 else 0.68)
                for p1, p2 in ((0.025, min(ende, b * 0.55)), (b * 0.55, ende)):
                    (a, ya), (c, yc) = sorted(((s * p1, auf(p1)), (s * p2, auf(p2))))
                    viereck('k_blau', (x + a, y + ya + 0.0014, v + 0.005), (x + c, y + yc + 0.0014, v + 0.005),
                            (x + c, y + yc + 0.0014, v), (x + a, y + ya + 0.0014, v))
        if buch:                                            # ein Bild auf der linken Seite
            liegt('k_gelb', x - b + 0.02, z - 0.088, x - 0.035, z - 0.035, y + h + 0.0035)
    with gruppe((x + 0.23, y, z), grad * -2.0):
        stab('k_rot' if umschlag != 'k_rot' else 'k_gruen', (x + 0.23, y + 0.0065, z - 0.075), (x + 0.23, y + 0.0065, z + 0.07), 0.0065)
        stab('k_holz', (x + 0.23, y + 0.0065, z - 0.096), (x + 0.23, y + 0.0065, z - 0.074), 0.004, seg=4)


def baenke():
    hefte = ('k_blau', 'k_gruen', 'k_rot', 'k_gelb', 'k_ton', 'k_bank', 'k_rot', 'k_blau', 'k_gruen')
    n = 0
    for zi, z in enumerate(REIHEN):
        for xi, x in enumerate(SPALTEN):
            schulbank(x, z)
            for s in (-1, 1):
                stuhl(x + s * 0.3, z + 0.48, zufall.uniform(-4, 4))
            if not (zi == 0 and xi == 2):
                offenes_heft(x + (-0.3 if (xi + zi) % 2 else 0.24), z + 0.06, zufall.uniform(-10, 10), hefte[n], buch=n % 3 == 1)
            n += 1


# ================================================================== Schulsachen auf der ersten Bank rechts (einzeln antippbar)
def band(x, y, z, b, t, d, mat, grad, deckel=None):
    """Gebundenes Buch, Rücken im Westen; unten auf y."""
    with gruppe((x, y, z), grad):
        kiste('k_leiste', x - b / 2 + 0.006, y + 0.005, z - t / 2 + 0.006, x + b / 2 - 0.006, y + d - 0.005, z + t / 2 - 0.006, r=0)
        kiste(mat, x - b / 2, y, z - t / 2, x + b / 2, y + 0.006, z + t / 2, r=0)
        kiste(mat, x - b / 2, y + d - 0.006, z - t / 2, x + b / 2, y + d, z + t / 2, r=0)
        kiste(mat, x - b / 2 - 0.003, y + 0.001, z - t / 2 - 0.001, x - b / 2 + 0.009, y + d - 0.001, z + t / 2 + 0.001, r=0.004)
        if deckel:
            liegt_bild(deckel, x - b / 2 + 0.011, z - t / 2 + 0.003, x + b / 2 - 0.003, z + t / 2 - 0.003, y + d + 0.0015)


def buecherstapel():
    x, z = 0.79, -0.77
    band(x, BY, z, 0.19, 0.25, 0.034, 'k_blau', 5)
    band(x + 0.004, BY + 0.0345, z, 0.182, 0.244, 0.03, 'k_gruen', -7)
    band(x, BY + 0.065, z + 0.004, 0.176, 0.238, 0.028, 'k_rot', 3, deckel='schulbuch')      # obenauf: Букварь


def heftestapel():
    x, z, y = 1.035, -0.76, BY
    for i, (mat, grad) in enumerate((('k_blau', 8), ('k_gelb', -5), ('k_rot', 4), ('k_gruen', -9), ('k_gruen', 2))):
        with gruppe((x, y, z), grad):
            kiste(mat if i < 4 else 'k_leiste', x - 0.078, y + i * 0.0085, z - 0.106, x + 0.078, y + i * 0.0085 + 0.0075, z + 0.106, r=0)
            if i == 4:
                liegt_bild('heft', x - 0.076, z - 0.104, x + 0.076, z + 0.104, y + 0.0425 + 0.0015)


def becher(mat, x, y, z, r, h):
    """Offener Becher mit Wandstärke."""
    dreh(mat, [(r * 0.86, 0), (r * 0.92, 0.006), (r, h - 0.004), (r - 0.003, h), (r - 0.007, h - 0.004), (r - 0.01, 0.012), (0, 0.012)], x, y, z, 16, offen=True, scharf=50)
    dreh('k_leiste', [(r * 0.975, h * 0.6), (r * 0.99 + 0.0012, h * 0.62), (r * 0.999 + 0.0012, h * 0.76), (r * 0.99, h * 0.78)], x, y, z, 16, offen=True)


def bleistift(mat, fuss, kopf, r=0.0062):
    """Sechskantstift mit Holzkegel und Mine."""
    a, b = Vector(fuss), Vector(kopf)
    t = (b - a).normalized()
    stab(mat, tuple(a), tuple(b), r)
    rohr_kegel('k_holz', b - t * 0.001, b + t * 0.022, r * 0.97, r * 0.32)
    rohr_kegel('dunkel', b + t * 0.021, b + t * 0.033, r * 0.34, 0.0002)


def rohr_kegel(mat, a, b, r1, r2, seg=6):
    t = (b - a).normalized()
    n = t.orthogonal().normalized(); m = t.cross(n)
    ringe = [[tuple(p + (n * math.cos(2 * math.pi * k / seg) + m * math.sin(2 * math.pi * k / seg)) * r) for k in range(seg)] for p, r in ((a, r1), (b, r2))]
    loft(mat, ringe, deckel=False, scharf=50)


def bleistiftbecher():
    x, z = 1.215, -0.85
    becher('k_blau', x, BY, z, 0.05, 0.11)
    for i, mat in enumerate(('k_gelb', 'k_rot', 'k_gruen', 'k_gelb', 'k_ton', 'k_blau')):
        a = i * 1.047
        r = 0.026
        fuss = (x - r * 0.5 * math.sin(a), BY + 0.016, z - r * 0.5 * math.cos(a))
        kopf = (x + r * 1.45 * math.sin(a), BY + 0.158 + 0.012 * (i % 3), z + r * 1.45 * math.cos(a))
        bleistift(mat, fuss, kopf)


def kuli_etui():
    """Aufgeklapptes Etui, darin vier Kulis nebeneinander."""
    x, z, y = 1.4, -0.82, BY
    with gruppe((x, y, z), -8):
        kiste('k_bank', x - 0.072, y, z - 0.098, x + 0.072, y + 0.009, z + 0.098, r=0.003)
        liegt('dunkel', x - 0.063, z - 0.09, x + 0.063, z + 0.09, y + 0.0102)
        for s in (-1, 1):
            kiste('k_bank', x + s * 0.072, y + 0.004, z - 0.098, x + s * 0.064, y + 0.019, z + 0.098, r=0.002)
        for i, mat in enumerate(('k_blau', 'k_rot', 'k_gruen', 'k_gelb')):
            u = x - 0.045 + i * 0.03
            stab('k_leiste', (u, y + 0.02, z - 0.05), (u, y + 0.02, z + 0.055), 0.0085, seg=8)
            stab(mat, (u, y + 0.02, z + 0.02), (u, y + 0.02, z + 0.08), 0.0098, seg=8)      # Kappe
            kiste(mat, u - 0.0028, y + 0.029, z + 0.018, u + 0.0028, y + 0.0335, z + 0.074, r=0)   # Clip
            stab(mat, (u, y + 0.02, z - 0.068), (u, y + 0.02, z - 0.049), 0.0092, seg=8)     # Griffende
            rohr_kegel('messing', Vector((u, y + 0.02, z - 0.067)), Vector((u, y + 0.02, z - 0.088)), 0.0072, 0.0012, seg=8)


def lineal():
    x, z, y = 1.2, -0.575, BY
    with gruppe((x, y, z), 4):
        kiste('k_gelb', x - 0.162, y, z - 0.027, x + 0.162, y + 0.006, z + 0.027, r=0.002)
        o = y + 0.0072
        for i in range(31):
            u = x - 0.15 + i * 0.01
            lang = 0.022 if i % 5 == 0 else 0.012
            b = 0.0018 if i % 5 == 0 else 0.0012
            liegt('dunkel', u - b / 2, z - 0.026, u + b / 2, z - 0.026 + lang, o)


def radiergummi():
    x, z, y = 1.445, -0.6, BY
    with gruppe((x, y, z), -24):
        kiste('k_rot', x - 0.042, y, z - 0.022, x + 0.008, y + 0.028, z + 0.022, r=0.006, seg=2)
        kiste('k_blau', x + 0.006, y + 0.001, z - 0.0215, x + 0.042, y + 0.027, z + 0.0215, r=0.006, seg=2)
        kiste('k_leiste', x - 0.026, y + 0.0005, z - 0.0232, x - 0.004, y + 0.0292, z + 0.0232, r=0)


def ranzen():
    """Schulranzen am Boden neben der ersten Bank: Klappe, Vortasche, Schnallen, Tragriemen, Griff."""
    x, z = 2.05, -0.5
    with gruppe((x, 0, z), -22):
        kiste('k_ranzen', x - 0.165, 0.006, z - 0.095, x + 0.165, 0.37, z + 0.085, r=0.045, seg=3)
        kiste('dunkel', x - 0.15, 0.0, z - 0.08, x + 0.15, 0.02, z + 0.07, r=0.006)
        # Klappe: über den Deckel und vorn herunter, unten rund
        profil = [(-0.075, 0.355), (-0.05, 0.384), (0.02, 0.39), (0.07, 0.378), (0.096, 0.345), (0.102, 0.27), (0.103, 0.2)]
        ringe = []
        for i, (dz, h) in enumerate(profil):
            br = 0.155 if i < len(profil) - 1 else 0.125
            d = 0.011
            ringe.append([(x - br, h, z + dz), (x + br, h, z + dz), (x + br, h + (d if i < 4 else 0), z + dz + (d if i >= 3 else 0)),
                          (x - br, h + (d if i < 4 else 0), z + dz + (d if i >= 3 else 0))])
        loft('k_rot', ringe, scharf=50)
        # Vortasche
        kiste('k_ranzen', x - 0.12, 0.03, z + 0.075, x + 0.12, 0.17, z + 0.125, r=0.02, seg=2)
        kiste('k_gelb', x - 0.105, 0.148, z + 0.121, x + 0.105, 0.156, z + 0.128, r=0)                # Reißverschluss
        kugel('messing', 0.009, x + 0.09, 0.14, z + 0.13, seg=8, ringe=5)
        liegt_stern(x, 0.085, z + 0.1262)
        for s in (-1, 1):
            u = x + s * 0.075
            kiste('k_holz_d', u - 0.014, 0.175, z + 0.106, u + 0.014, 0.27, z + 0.1205, r=0.004)          # Lederriemen
            # Schnalle: Rahmen und Dorn
            for y1, y2 in ((0.208, 0.216), (0.239, 0.247)):
                kiste('messing', u - 0.023, y1, z + 0.115, u + 0.023, y2, z + 0.128, r=0)
            for t in (-1, 1):
                kiste('messing', u + t * 0.022, 0.2095, z + 0.115, u + t * 0.015, 0.2455, z + 0.127, r=0)
            kiste('messing', u - 0.0035, 0.214, z + 0.118, u + 0.0035, 0.242, z + 0.131, r=0)
            kiste('k_gelb', x + s * 0.166, 0.08, z - 0.05, x + s * 0.17, 0.11, z + 0.04, r=0)             # Rückstrahler
            # Tragriemen an der Rückseite, unten abstehend
            rohr('dunkel', [(u, 0.34, z - 0.09), (u + s * 0.02, 0.29, z - 0.145), (u + s * 0.045, 0.12, z - 0.14), (u + s * 0.06, 0.05, z - 0.085)], 0.014, seg=6, rund=0.05)
        rohr('dunkel', [(x - 0.055, 0.365, z - 0.055), (x - 0.045, 0.425, z - 0.06), (x + 0.045, 0.425, z - 0.06), (x + 0.055, 0.365, z - 0.055)], 0.011, seg=6, rund=0.03)


def liegt_stern(x, y, z, r=0.032):
    """Aufnäher: fünfzackiger Stern auf der Vortasche (Südfläche)."""
    bm = bmesh.new()
    vs = []
    for i in range(10):
        a, q = math.pi / 2 + i * math.pi / 5, r if i % 2 == 0 else r * 0.45
        vs.append(bm.verts.new((x + q * math.cos(a), y + q * math.sin(a), z)))
    bm.faces.new(vs)
    fertig(bm, 'k_gelb')


# ================================================================== Lehrertisch
def lehrertisch():
    x1, x2, z1, z2 = 2.75, 4.15, -2.75, -2.1
    kiste('k_holz_d', x1, LY - 0.035, z1, x2, LY, z2, r=0.01, seg=2)
    kiste('k_holz', x1 + 0.03, LY - 0.06, z1 + 0.03, x2 - 0.03, LY - 0.034, z2 - 0.03, r=0.005)          # helle Zarge
    # Unterschrank rechts (Osten) mit drei Schubladen zur Lehrerseite (Norden)
    kiste('k_holz_d', 3.68, 0.07, -2.69, 4.11, LY - 0.058, -2.17, r=0.006)
    kiste('dunkel', 3.7, 0.0, -2.67, 4.09, 0.072, -2.19, r=0)
    for y1, y2 in ((0.09, 0.3), (0.32, 0.5), (0.52, 0.68)):
        kiste('k_holz', 3.7, y1, -2.705, 4.09, y2, -2.685, r=0.006)
        for u in (3.84, 3.95):
            stab('messing', (u, (y1 + y2) / 2, -2.706), (u, (y1 + y2) / 2, -2.725), 0.007, seg=6)
        stab('messing', (3.835, (y1 + y2) / 2, -2.727), (3.955, (y1 + y2) / 2, -2.727), 0.008, seg=6)
    # linke Wange
    kiste('k_holz_d', 2.79, 0.0, -2.69, 2.84, LY - 0.058, -2.17, r=0.008)
    # Sichtblende zur Klasse mit zwei Füllungen
    kiste('k_holz_d', 2.83, 0.2, -2.19, 3.7, LY - 0.058, -2.165, r=0)
    for a, b in ((2.9, 3.44), (3.52, 4.06)):
        rahmen_sued(a, 0.27, b, 0.62, -2.165 if b < 3.7 else -2.17)
    # Ostseite des Schranks: Füllung
    for y1, y2 in ((0.16, 0.6),):
        kiste('k_holz', 4.105, y1, -2.61, 4.118, y2, -2.25, r=0.005)


def rahmen_sued(x1, y1, x2, y2, z):
    """Aufgesetzte Füllung auf einer Südfläche."""
    kiste('k_holz', x1, y1, z - 0.004, x2, y2, z + 0.008, r=0.006)
    kiste('k_holz_d', x1 + 0.035, y1 + 0.035, z + 0.004, x2 - 0.035, y2 - 0.035, z + 0.013, r=0.005)


def globus():
    """Erdkugel r 0,15 mit geneigter Achse im Messingbügel auf gedrechseltem Holzfuß."""
    x, y, z, R = 3.9, 1.03, -2.45, 0.15
    seg, n = 24, 14
    with gruppe((x, y, z), 23, 'z'):
        bm = bmesh.new()
        lage = bm.loops.layers.uv.new('bild')
        ringe = []
        for j in range(n + 1):
            a = math.pi * j / n
            r = max(R * math.sin(a), 0.0005)
            ringe.append([bm.verts.new((x + r * math.sin(2 * math.pi * (i / seg - 0.5)), y - R * math.cos(a), z + r * math.cos(2 * math.pi * (i / seg - 0.5)))) for i in range(seg)])
        for j in range(n):
            for i in range(seg):
                k = (i + 1) % seg
                f = bm.faces.new((ringe[j][i], ringe[j][k], ringe[j + 1][k], ringe[j + 1][i]))
                for l, (u, v) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))):
                    l[lage].uv = uv('globus', u / seg, v / n)
        fertig(bm, 'k_bilder', uv='fertig', scharf=80)
        for s in (-1, 1):
            zylinder('messing', 0.009, 0.024, x, y + (R - 0.004 if s > 0 else -R - 0.02), z, seg=8, fase=0.002)
    # Bügel: Halbkreis von Pol zu Pol auf der Ostseite, unten auf dem Fuß
    q = R + 0.016
    rohr('messing', [(x + q * math.cos(math.radians(t)), y + q * math.sin(math.radians(t)), z) for t in [113 - i * (113 + 90) / 12 for i in range(13)]], 0.0065, seg=5)
    for t in (113, -67):
        c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
        stab('messing', (x + c * (R + 0.006), y + s * (R + 0.006), z), (x + c * q, y + s * q, z), 0.006, seg=6)
    dreh('k_holz_d', [(0.095, 0), (0.1, 0.012), (0.075, 0.026), (0.03, 0.036), (0.018, 0.055), (0.03, 0.075), (0.014, 0.092), (0.012, y - q - LY)], x, LY, z, 20, scharf=50)


def klassenbuch():
    x, z, y = 3.19, -2.38, LY
    b, t = 0.23, 0.3
    with gruppe((x, y, z), 9):
        kiste('k_leiste', x - b / 2 + 0.004, y + 0.004, z - t / 2 + 0.004, x + b / 2 - 0.004, y + 0.019, z + t / 2 - 0.004, r=0)
        kiste('k_rot', x - b / 2, y, z - t / 2, x + b / 2, y + 0.005, z + t / 2, r=0)
        kiste('k_rot', x - b / 2, y + 0.018, z - t / 2, x + b / 2, y + 0.023, z + t / 2, r=0)
        kiste('k_rot', x - b / 2 - 0.004, y + 0.001, z - t / 2 - 0.001, x - b / 2 + 0.008, y + 0.022, z + t / 2 + 0.001, r=0.004)
        liegt_bild('journal', x - b / 2 + 0.01, z - t / 2 + 0.003, x + b / 2 - 0.003, z + t / 2 - 0.003, y + 0.0245)


def stiftebecher():
    x, z = 3.5, -2.63
    becher('k_ton', x, LY, z, 0.046, 0.1)
    for i, mat in enumerate(('k_rot', 'k_blau', 'k_gruen', 'k_gelb')):
        a = i * 1.6 + 0.4
        bleistift(mat, (x - 0.01 * math.sin(a), LY + 0.016, z - 0.01 * math.cos(a)),
                  (x + 0.033 * math.sin(a), LY + 0.15 + 0.01 * (i % 2), z + 0.033 * math.cos(a)), 0.006)


def apfel():
    x, z = 3.47, -2.22
    dreh('k_rot', [(0.012, 0.006), (0.03, 0.0), (0.048, 0.018), (0.053, 0.045), (0.047, 0.07), (0.03, 0.083), (0.012, 0.081), (0, 0.072)], x, LY, z, 18, scharf=80)
    rohr('k_holz_d', [(x, LY + 0.07, z), (x + 0.004, LY + 0.092, z), (x + 0.012, LY + 0.108, z)], 0.0035, seg=5)
    blatt(x + 0.005, LY + 0.092, z, 70, 0.05, 0.028, 0.4, 0.5, mat='k_gruen', teile=3)


def bluete(x, y, z, mat, mitte, r, kipp, n=10):
    """Margeritenförmige Blüte, leicht zum Betrachter (Süden) geneigt."""
    with gruppe((x, y, z), kipp, 'x'):
        for j in range(n):
            blatt(x, y, z, j * 360 / n + 9, r, r * 0.46, 0.2, 0.25, mat=mat, teile=2)
        kugel(mitte, r * 0.34, x, y + 0.006, z, 0.55, seg=6, ringe=4)


def blumenvase():
    """Bauchige Vase mit Herbststrauß: Sonnenblume, Astern, Vogelbeeren, buntes Laub."""
    x, z, y = 2.93, -2.6, LY
    dreh('k_blau', [(0.034, 0), (0.058, 0.035), (0.062, 0.075), (0.038, 0.125), (0.029, 0.15), (0.04, 0.17), (0.035, 0.17), (0.026, 0.15), (0, 0.14)], x, y, z, 20, offen=True, scharf=60)
    dreh('k_leiste', [(0.0615, 0.062), (0.0645, 0.075), (0.059, 0.09)], x, y, z, 20, offen=True)

    def stiel(X, Y, Z):
        rohr('k_gruen', [(x + (X - x) * 0.12, y + 0.14, z + (Z - z) * 0.12), (x + (X - x) * 0.55, y + 0.14 + (Y - y - 0.14) * 0.65, z + (Z - z) * 0.5), (X, Y, Z)], 0.0035, seg=4)
    for dx, h, dz, mat, mitte, r, kipp in ((0.0, 0.36, -0.01, 'k_gelb', 'k_holz_d', 0.075, 38), (-0.09, 0.29, 0.02, 'k_leiste', 'k_gelb', 0.043, 30),
                                           (0.085, 0.285, 0.035, 'k_rot', 'k_gelb', 0.043, 34), (0.05, 0.33, -0.05, 'k_ton', 'k_gelb', 0.04, 22),
                                           (-0.055, 0.34, -0.045, 'k_rot', 'k_gelb', 0.036, 20), (0.0, 0.25, 0.07, 'k_gelb', 'k_ton', 0.04, 48)):
        stiel(x + dx, y + h, z + dz)
        bluete(x + dx, y + h, z + dz, mat, mitte, r, kipp, 11 if r > 0.05 else 8)
    for i in range(9):
        a = i * 40 + 15
        mat = ('k_gruen', 'k_ton', 'k_gruen', 'k_gelb')[i % 4]
        blatt(x + 0.02 * math.sin(math.radians(a)), y + 0.16 + 0.02 * (i % 3), z + 0.02 * math.cos(math.radians(a)), a, 0.13, 0.05, 0.85, 0.75, mat=mat, teile=3)
    stiel(x - 0.11, y + 0.23, z - 0.02)
    for i in range(7):                                                  # Vogelbeeren
        a = i * 2.4
        kugel('k_rot', 0.011, x - 0.11 + 0.017 * math.sin(a) * (i > 0), y + 0.23 + 0.006 * (i % 3), z - 0.02 + 0.017 * math.cos(a) * (i > 0), seg=6, ringe=4)


def lehrerstuhl():
    x, z = 3.45, -3.15                                  # Lehne im Norden, Blick zur Klasse
    for sx in (-1, 1):
        for sz in (-1, 1):
            rohr('k_holz_d', [(x + sx * 0.21, 0.0, z + sz * 0.21), (x + sx * 0.185, 0.45, z + sz * 0.18)], 0.022, seg=8)
        rohr('k_holz_d', [(x + sx * 0.185, 0.45, z - 0.18), (x + sx * 0.19, 0.95, z - 0.235)], 0.022, seg=8)
        stab('k_holz_d', (x + sx * 0.2, 0.18, z - 0.2), (x + sx * 0.2, 0.18, z + 0.2), 0.012)
    kiste('k_holz_d', x - 0.22, 0.425, z - 0.21, x + 0.22, 0.465, z + 0.215, r=0.008)
    kiste('k_stoffrot', x - 0.19, 0.462, z - 0.17, x + 0.19, 0.495, z + 0.19, r=0.016, seg=2)      # Sitzkissen
    kiste('k_holz', x - 0.215, 0.84, z - 0.245, x + 0.215, 0.98, z - 0.213, r=0.014, seg=2)
    kiste('k_holz', x - 0.19, 0.68, z - 0.232, x + 0.19, 0.74, z - 0.208, r=0.008)


# ================================================================== Bücherschrank
SX1, SX2, SZ1, SZ2 = -4.3, -2.5, 3.4, 3.792
BODEN = (0.09, 0.53, 0.97, 1.41, 1.74)


def buch_stehend(x, y, b, h, mat, z=3.45, schild=True):
    kiste(mat, x, y, z, x + b - 0.003, y + h, 3.72, r=0)
    if schild:
        a, c = x + 0.006, x + b - 0.009
        for y1, y2 in ((y + h * 0.66, y + h * 0.82), (y + h * 0.12, y + h * 0.16)):
            viereck('k_leiste', (c, y1, z - 0.0015), (a, y1, z - 0.0015), (a, y2, z - 0.0015), (c, y2, z - 0.0015))


def reihe(x1, x2, y, hmax=0.33):
    x = x1
    while x < x2 - 0.03:
        b = min(zufall.uniform(0.032, 0.062), x2 - x)
        buch_stehend(x, y, b, zufall.uniform(0.7, 1.0) * hmax, zufall.choice(BUNT + ('k_holz_d',)), z=3.45 + zufall.uniform(0, 0.03))
        x += b


def liegende(x, y, n, z=3.55):
    for i in range(n):
        with gruppe((x, y, z), zufall.uniform(-9, 9)):
            kiste(BUNT[(i * 2 + 1) % 6], x - 0.11, y + i * 0.037, z - 0.085, x + 0.11, y + i * 0.037 + 0.035, z + 0.085, r=0)
            viereck('k_leiste', (x + 0.108, y + i * 0.037 + 0.006, z - 0.0865), (x - 0.095, y + i * 0.037 + 0.006, z - 0.0865),
                    (x - 0.095, y + i * 0.037 + 0.029, z - 0.0865), (x + 0.108, y + i * 0.037 + 0.029, z - 0.0865))


def schrank():
    kiste('k_holz_d', SX1, 0, SZ1, SX1 + 0.04, 2.07, SZ2, r=0.006)
    kiste('k_holz_d', SX2 - 0.04, 0, SZ1, SX2, 2.07, SZ2, r=0.006)
    kiste('k_holz', SX1 + 0.035, 0.03, SZ2 - 0.022, SX2 - 0.035, 2.07, SZ2 - 0.004, r=0)         # helle Rückwand
    kiste('k_holz_d', SX1 - 0.025, 2.065, SZ1 - 0.025, SX2 + 0.025, 2.11, SZ2, r=0.01)           # Kranz
    kiste('k_holz_d', SX1 + 0.031, 0.0, SZ1 + 0.02, SX2 - 0.031, 0.095, SZ1 + 0.04, r=0)          # Sockelblende
    for y in BODEN:
        kiste('k_holz_d', SX1 + 0.035, y - 0.028, SZ1 + 0.008, SX2 - 0.035, y, SZ2 - 0.018, r=0.004)
    a, b = SX1 + 0.05, SX2 - 0.05
    # unten: große Bände und zwei Ordnerkästen
    reihe(a, a + 0.8, BODEN[0], 0.38)
    for i, mat in enumerate(('k_ton', 'k_bank')):
        u = a + 0.86 + i * 0.41
        kiste(mat, u, BODEN[0], 3.45, u + 0.38, BODEN[0] + 0.27, 3.74, r=0.012)
        viereck('k_leiste', (u + 0.26, BODEN[0] + 0.12, 3.448), (u + 0.12, BODEN[0] + 0.12, 3.448), (u + 0.12, BODEN[0] + 0.19, 3.448), (u + 0.26, BODEN[0] + 0.19, 3.448))
    # zweite Reihe: Bücher, liegender Stapel, Bücher
    reihe(a, a + 0.62, BODEN[1]); liegende(a + 0.8, BODEN[1], 4); reihe(a + 0.98, b, BODEN[1])
    # dritte: ganze Reihe (gemalte Rücken), rechts eine Matrjoschka
    for i, (u1, u2) in enumerate(((a, a + 0.66), (a + 0.7, a + 1.36))):
        kiste('k_holz_d', u1, BODEN[2], 3.47, u2, BODEN[2] + 0.3, 3.72, r=0)
        bild_teil('buchruecken', *((0.0, 0.481), (0.519, 1.0))[i], u1, u2, BODEN[2] + 0.002, BODEN[2] + 0.318, 3.4675)
    matrjoschka(a + 1.5, BODEN[2], 3.52, 1.0); matrjoschka(a + 1.62, BODEN[2], 3.52, 0.68)
    # vierte: Globus-Kasten weg, stattdessen Bücher und eine Zimmerpflanze
    reihe(a, a + 0.42, BODEN[3], 0.28)
    topfpflanze(a + 0.63, BODEN[3], 3.57)
    reihe(a + 0.84, a + 1.5, BODEN[3], 0.28)
    with gruppe((a + 1.53, BODEN[3], 3.6), -14, 'z'):
        buch_stehend(a + 1.53, BODEN[3] + 0.014, 0.05, 0.25, 'k_rot', z=3.447)
    # oberste Lade: flache Schachteln und Papierrollen
    liegende(a + 0.2, BODEN[4], 3)
    for i, mat in enumerate(('k_leiste', 'k_gelb', 'k_leiste', 'k_blau', 'k_leiste')):
        u = a + 0.55 + i * 0.085
        stab(mat, (u, BODEN[4] + 0.04, 3.45), (u, BODEN[4] + 0.04, 3.74), 0.038, seg=8)
    reihe(a + 1.08, b, BODEN[4], 0.27)


def bild_teil(feld, u1, u2, x1, x2, y1, y2, z):
    """Ausschnitt eines Feldes auf eine Nordfläche (man blickt nach Süden: links = Osten)."""
    bm = bmesh.new()
    lage = bm.loops.layers.uv.new('bild')
    f = bm.faces.new([bm.verts.new(p) for p in ((x2, y1, z), (x1, y1, z), (x1, y2, z), (x2, y2, z))])
    for l, (u, v) in zip(f.loops, ((u1, 0), (u2, 0), (u2, 1), (u1, 1))):
        l[lage].uv = uv(feld, u, v)
    fertig(bm, 'k_bilder', uv='fertig')


def matrjoschka(x, y, z, q):
    dreh('k_rot', [(0.036 * q, 0), (0.052 * q, 0.04 * q), (0.048 * q, 0.085 * q), (0.03 * q, 0.115 * q), (0.035 * q, 0.145 * q), (0.027 * q, 0.175 * q), (0, 0.185 * q)], x, y, z, 14, scharf=70)
    kugel('k_leiste', 0.024 * q, x, y + 0.143 * q, z - 0.018 * q, seg=10, ringe=6)          # Gesicht
    for s in (-1, 1):
        kugel('dunkel', 0.0035 * q, x + s * 0.008 * q, y + 0.147 * q, z - 0.042 * q, seg=6, ringe=4)
    kugel('k_gelb', 0.024 * q, x, y + 0.058 * q, z - 0.038 * q, seg=8, ringe=5)             # Schürzenblume


def topfpflanze(x, y, z):
    dreh('k_ton', [(0.05, 0), (0.07, 0.105), (0.077, 0.108), (0.077, 0.128), (0.066, 0.128), (0.064, 0.11), (0, 0.11)], x, y, z, 14, offen=True, scharf=45)
    for i in range(11):
        a = i * 137
        blatt(x, y + 0.108 + 0.0027 * i, z, a, 0.11 + 0.03 * (i % 2), 0.055, 0.9 + 0.2 * (i % 3), 0.95, mat='k_gruen', teile=3)


def pokal(x, y, z):
    kiste('k_holz_d', x - 0.075, y, z - 0.075, x + 0.075, y + 0.045, z + 0.075, r=0.008)
    dreh('messing', [(0.055, 0.045), (0.02, 0.06), (0.012, 0.11), (0.024, 0.125), (0.066, 0.17), (0.082, 0.26), (0.074, 0.26), (0.06, 0.19), (0, 0.15)], x, y, z, 20, offen=True, scharf=50)
    for s in (-1, 1):
        rohr('messing', [(x + s * 0.072, y + 0.24, z), (x + s * 0.125, y + 0.23, z), (x + s * 0.11, y + 0.165, z), (x + s * 0.052, y + 0.158, z)], 0.008, seg=6, rund=0.035)


def rakete(x, y, z):
    """Holzmodell einer Rakete."""
    dreh('k_holz_d', [(0.085, 0), (0.085, 0.02), (0.06, 0.028)], x, y, z, 16)
    stab('messing', (x, y + 0.02, z), (x, y + 0.07, z), 0.008)
    dreh('k_leiste', [(0.03, 0.065), (0.052, 0.11), (0.055, 0.2), (0.048, 0.27)], x, y, z, 14, scharf=60)
    dreh('k_rot', [(0.048, 0.269), (0.032, 0.32), (0.012, 0.355), (0, 0.362)], x, y, z, 14, scharf=60)
    for i in range(3):
        with gruppe((x, y, z), i * 120 + 60):
            viereck_beid('k_rot', (x, y + 0.075, z - 0.1), (x, y + 0.045, z - 0.095), (x, y + 0.085, z - 0.035), (x, y + 0.165, z - 0.05))
    with gruppe((x, y, z), 0):
        kugel('messing', 0.022, x, y + 0.21, z - 0.047, seg=10, ringe=6)
        kugel('k_blau', 0.015, x, y + 0.21, z - 0.064, seg=8, ringe=5)


def viereck_beid(mat, a, b, c, d):
    viereck(mat, a, b, c, d)
    viereck(mat, *[(p[0] + 0.004, p[1], p[2]) for p in (d, c, b, a)])


def schrank_oben():
    y = 2.11
    pokal(-4.02, y, 3.58)
    kiste('k_holz', -3.72, y, 3.44, -3.28, y + 0.21, 3.74, r=0.01)                                  # Holzkiste
    for dx in (-3.73, -3.31):
        kiste('k_holz_d', dx, y + 0.0015, 3.434, dx + 0.04, y + 0.217, 3.746, r=0.004)
    kiste('k_leiste', -3.6, y + 0.07, 3.432, -3.4, y + 0.15, 3.44, r=0)
    rakete(-3.02, y, 3.56)
    topfpflanze(-2.68, y, 3.58)


# ================================================================== Garderobe
def jacke(x, mat, futter, kapuze):
    """Kinderjacke am Haken: Rumpf, Ärmel, Kragen oder Kapuze, Reißverschluss, Taschen. Vorderseite nach Norden."""
    zm = 3.695

    def ring(y, b, t, versatz=0.0):
        pts = []
        for i in range(10):
            a = 2 * math.pi * i / 10
            c, s = math.cos(a), math.sin(a)
            pts.append((x + versatz + b * math.copysign(abs(c) ** 0.6, c), y, zm + t * math.copysign(abs(s) ** 0.8, s)))
        return pts
    loft(mat, [ring(0.88, 0.142, 0.055), ring(0.91, 0.15, 0.062), ring(1.08, 0.132, 0.058), ring(1.27, 0.145, 0.06), ring(1.37, 0.14, 0.055),
               ring(1.425, 0.085, 0.043), ring(1.45, 0.045, 0.03)])
    for s in (-1, 1):
        schlauch(mat, [(x + s * 0.11, 1.365, zm, 0.045), (x + s * 0.165, 1.26, zm - 0.004, 0.047), (x + s * 0.186, 1.1, zm - 0.012, 0.04), (x + s * 0.19, 0.96, zm - 0.018, 0.034)], seg=6, flach=1.0)
        schlauch(futter, [(x + s * 0.19, 0.965, zm - 0.018, 0.037), (x + s * 0.19, 0.93, zm - 0.02, 0.033)], seg=6)       # Bündchen
        kiste(futter, x + s * 0.042, 1.02, zm - 0.074, x + s * 0.108, 1.034, zm - 0.052, r=0)                             # Taschen
    schlauch(futter, [(x - 0.135, 0.892, zm - 0.052, 0.014), (x, 0.89, zm - 0.066, 0.014), (x + 0.135, 0.892, zm - 0.052, 0.014)], seg=4)
    rohr('k_leiste', [(x, 0.9, zm - 0.068), (x, 1.08, zm - 0.063), (x, 1.27, zm - 0.065), (x, 1.4, zm - 0.052)], 0.006, seg=4)
    if kapuze:
        schlauch(mat, [(x, 1.44, zm - 0.012, 0.05), (x, 1.38, zm - 0.06, 0.09), (x, 1.3, zm - 0.072, 0.074), (x, 1.245, zm - 0.062, 0.012)], seg=8, flach=0.55)
    else:
        for s in (-1, 1):
            schlauch(futter, [(x + s * 0.008, 1.405, zm - 0.056, 0.015), (x + s * 0.052, 1.425, zm - 0.054, 0.03), (x + s * 0.082, 1.44, zm - 0.024, 0.012)], seg=6, flach=0.6)
    rohr('dunkel', [(x, 1.445, zm), (x, 1.49, zm + 0.012), (x, 1.505, 3.75)], 0.005, seg=4)                               # Aufhänger


def garderobe():
    kiste('k_holz', -1.8, 1.45, 3.765, 0.6, 1.57, 3.794, r=0.008)
    xs = (-1.56, -1.08, -0.6, -0.12, 0.36)
    for u in [-1.73] + [(a + b) / 2 for a, b in zip(xs, xs[1:])] + [0.53] + list(xs):
        rohr('messing', [(u, 1.515, 3.767), (u, 1.5, 3.73), (u, 1.525, 3.712)], 0.0075, seg=4)
        kugel('messing', 0.012, u, 1.527, 3.71, seg=5, ringe=3)
    for x, mat, futter, kapuze in zip(xs, ('k_jacke', 'k_ranzen', 'k_stoffrot', 'k_gelb', 'k_sockel'),
                                      ('k_holz_d', 'k_stoffrot', 'k_ranzen', 'k_ranzen', 'k_jacke'), (True, False, True, False, True)):
        jacke(x, mat, futter, kapuze)
    # Hutbrett darüber mit Mützen
    kiste('k_holz', -1.8, 1.7, 3.56, 0.6, 1.725, 3.794, r=0.006)
    for u in (-1.74, -0.6, 0.54):
        rohr('dunkel', [(u, 1.58, 3.785), (u, 1.698, 3.6)], 0.008, seg=4)
        kiste('dunkel', u - 0.008, 1.575, 3.78, u + 0.008, 1.7, 3.796, r=0)
    muetze(-1.3, 1.725, 3.67, 'k_stoffrot', 'k_leiste', True)
    muetze(0.2, 1.725, 3.66, 'k_ranzen', 'k_gelb', False)
    # Schal: hängt über dem Haken zwischen der zweiten und dritten Jacke
    u = -0.84
    for dx, unten in ((-0.035, 0.98), (0.028, 1.1)):
        kiste('k_gelb', u + dx - 0.028, unten, 3.712, u + dx + 0.028, 1.525, 3.73, r=0.007)
        for i in range(5):
            y = unten + 0.03 + i * 0.075
            kiste('k_stoffrot', u + dx - 0.0295, y, 3.7095, u + dx + 0.0295, y + 0.02, 3.7325, r=0)
        for i in range(5):
            f = u + dx - 0.022 + i * 0.011
            stab('k_gelb', (f, unten + 0.004, 3.721), (f, unten - 0.03, 3.721), 0.0032, seg=4)
    schlauch('k_gelb', [(u - 0.035, 1.51, 3.721, 0.02), (u, 1.548, 3.722, 0.024), (u + 0.028, 1.51, 3.721, 0.02)], seg=6)


def muetze(x, y, z, mat, rand, bommel):
    dreh(rand, [(0.092, 0), (0.097, 0.012), (0.095, 0.042), (0.088, 0.045)], x, y, z, 14, scharf=60)
    dreh(mat, [(0.089, 0.043), (0.082, 0.085), (0.058, 0.12), (0.028, 0.138), (0, 0.142)], x, y, z, 14, scharf=70)
    if bommel:
        kugel(rand, 0.034, x, y + 0.165, z, seg=10, ringe=7)


def bank_mit_beuteln():
    kiste('k_holz', -1.8, 0.35, 3.44, 0.6, 0.385, 3.77, r=0.01)
    for u in (-1.75, -0.6, 0.55):
        for z in (3.48, 3.73):
            kiste('k_bank', u - 0.022, 0, z - 0.022, u + 0.022, 0.352, z + 0.022, r=0.006)
        kiste('k_bank', u - 0.014, 0.09, 3.5, u + 0.014, 0.12, 3.71, r=0)
    kiste('k_bank', -1.75, 0.09, 3.71, 0.55, 0.12, 3.74, r=0)
    for i, (u, mat, band_) in enumerate((( -1.48, 'k_ranzen', 'k_gelb'), (-1.02, 'k_stoffrot', 'k_leiste'), (-0.2, 'k_jacke', 'k_ranzen'), (0.23, 'k_sockel', 'k_stoffrot'))):
        schuhbeutel(u, 3.425, mat, band_, i)
    for u, mat in ((-0.66, 'k_blau'), (-0.5, 'k_blau')):                   # ein Paar Hausschuhe unter der Bank
        schlauch(mat, [(u, 0.03, 3.5, 0.038), (u, 0.038, 3.55, 0.05), (u, 0.03, 3.64, 0.045), (u, 0.025, 3.69, 0.03)], seg=8, flach=0.6)


def schuhbeutel(x, z, mat, kordel, i):
    """Stoffbeutel mit Zugband, hängt vorn an der Bank."""
    def ring(y, b, t):
        return [(x + b * math.cos(2 * math.pi * k / 8) * (1 + 0.06 * math.sin(3 * k + i)), y, z + t * math.sin(2 * math.pi * k / 8)) for k in range(8)]
    loft(mat, [ring(0.06, 0.06, 0.018), ring(0.085, 0.092, 0.036), ring(0.15, 0.094, 0.04), ring(0.23, 0.068, 0.028), ring(0.268, 0.03, 0.016), ring(0.295, 0.048, 0.022)])
    stab(kordel, (x - 0.034, 0.268, z - 0.019), (x + 0.034, 0.268, z - 0.019), 0.0065, seg=5)
    for s in (-1, 1):
        rohr(kordel, [(x + s * 0.025, 0.27, z - 0.02), (x + s * 0.012, 0.32, z - 0.012), (x, 0.365, 3.436)], 0.0042, seg=4)
    viereck('k_leiste', (x + 0.028, 0.12, z - 0.043), (x - 0.028, 0.12, z - 0.043), (x - 0.028, 0.165, z - 0.043), (x + 0.028, 0.165, z - 0.043))


# ================================================================== Papierkorb
def papierkorb():
    x, z = 4.3, 1.6
    dreh('k_bank', [(0.115, 0), (0.125, 0.012), (0.158, 0.36), (0.165, 0.37), (0.158, 0.382), (0.146, 0.37), (0.112, 0.025), (0, 0.025)], x, 0, z, 16, offen=True, scharf=50)
    for h, r in ((0.11, 0.1345), (0.27, 0.1525)):
        dreh('k_leiste', [(r - 0.002, h - 0.014), (r, h - 0.012), (r + 0.0028, h + 0.012), (r + 0.0005, h + 0.014)], x, 0, z, 16, offen=True)
    for i, (dx, dy, dz, r) in enumerate(((-0.05, 0.3, 0.02, 0.055), (0.055, 0.31, -0.035, 0.05), (0.02, 0.34, 0.055, 0.045), (0.0, 0.25, -0.05, 0.06), (-0.02, 0.37, -0.03, 0.038))):
        knuell(x + dx, dy, z + dz, r, i)


def knuell(x, y, z, r, saat):
    """Zerknülltes Papier."""
    z0 = random.Random(saat)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)
    for v in bm.verts:
        v.co = v.co * z0.uniform(0.75, 1.15) + Vector((x, y, z))
    fertig(bm, 'k_leiste', scharf=20)


def bau():
    baenke()
    buecherstapel(); heftestapel(); bleistiftbecher(); kuli_etui(); lineal(); radiergummi()
    ranzen()
    lehrertisch(); globus(); klassenbuch(); stiftebecher(); apfel(); blumenvase(); lehrerstuhl()
    schrank(); schrank_oben()
    garderobe(); bank_mit_beuteln()
    papierkorb()
