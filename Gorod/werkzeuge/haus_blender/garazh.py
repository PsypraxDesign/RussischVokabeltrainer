"""Garage mit Hof (Modul garazh), 6,5 × 9,5 m: hinten (z −9,5 … −4) die offene Garage, davor der gepflasterte Hof mit Ziegelmauer.
Der alte Wagen steht längs (Nase nach Westen), Motorhaube und Kofferraum offen, Fahrertür nach Süden aufgestoßen."""
import math
import random

import bmesh
from mathutils import Vector

import eng
import kit
import stoffe
import werkstatt as w
from kit import bild, blatt, ding, dreh_bild, gruppe, kiste, kugel, material, rohr, schlauch, zone, zylinder

B, T, HG = 6.5, 9.5, 2.75                    # Breite, Tiefe, Höhe der Garage
ZG = -4.0                                    # Vorderkante der Garage
AUGEN = [(0.4, -4.1, 6.1, -0.35), (0.4, -9.2, 6.1, -4.1)]
RASTER = 0.55
MITTEL = 0.62
WELT = (0.75, 0.85, 1.05)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
GROB = {'h_pflaster': 0.7, 'h_ziegel': 0.8}
ZUF = random.Random(11)


def bau():
    stoffe.alles(); kit.tafel('garazh')
    material('ga_wand', '#cfd8c4', 'korn', 0.5, glanz=0.05, rau=0.9)
    material('ga_sockel', '#7b9380', 'korn', 0.5, glanz=0.25, rau=0.6)
    material('ga_lack', '#3f93b8', glanz=0.85, rau=0.18)
    material('ga_rad', '#d0532f', glanz=0.7, rau=0.25)
    material('ga_nass', '#6d7a86', glanz=1.0, rau=0.04)
    kit.draussen(B, T, 5.0)
    huelle(); tor(); hof()
    auto(); werkbank(); werkzeugwand(); regale(); reifen(); westwand(); ostwand(); fahrrad(); wascheimer(); himmel()
    licht()


def flaeche_kacheln(mat, x1, z1, x2, z2, y, n=1.1):
    """Boden in Stücken (große Einzelflächen fallen sonst beim Aussortieren durch)."""
    nx, nz = max(1, round((x2 - x1) / n)), max(1, round((z2 - z1) / n))
    for i in range(nx):
        for j in range(nz):
            w.flaeche(mat, x1 + (x2 - x1) * i / nx, z1 + (z2 - z1) * j / nz, x1 + (x2 - x1) * (i + 1) / nx, z1 + (z2 - z1) * (j + 1) / nz, y)


# ------------------------------------------------------------------ Gebäude
def huelle():
    flaeche_kacheln('h_beton', 0, -T, B, ZG, 0.0)
    kiste('h_beton', 0.0, -0.004, ZG - 0.02, B, 0.008, ZG + 0.05, r=0)                  # Schwelle
    w.flaeche('h_decke', 0, -T, B, ZG, HG, unten=True)
    zone('potolok', 0, HG - 0.02, -T, B, HG + 0.06, ZG - 0.1)
    for x1, x2 in ((-0.14, 0.0), (B, B + 0.14)):                                       # Seitenwände
        kiste('ga_wand', x1, 0, -T, x2, HG, ZG - 0.14, r=0)
    kiste('ga_wand', -0.14, 0, -T - 0.14, B + 0.14, HG, -T, r=0)
    for x1, x2 in ((0.0, 0.006), (B - 0.006, B)):
        kiste('ga_sockel', x1, 0, -T, x2, 1.0, ZG - 0.16, r=0)
    kiste('ga_sockel', 0.01, 0, -T, B - 0.01, 1.0, -T + 0.006, r=0)
    zone('stena', -0.14, 0, -T, 0.004, HG, ZG - 0.14); zone('stena', B - 0.004, 0, -T, B + 0.14, HG, ZG - 0.14); zone('stena', 0, 0, -T - 0.14, B, HG, -T + 0.004)
    # Vorderseite: Pfeiler, Sturz, Dachkante
    for x1, x2 in ((-0.14, 0.62), (5.88, B + 0.14)):
        with ding('stena', frei=False):
            kiste('h_ziegel', x1, 0, ZG - 0.14, x2, 2.36, ZG + 0.02, r=0.004)
    with ding('stena', frei=True):
        kiste('h_ziegel', -0.14, 2.36, ZG - 0.14, B + 0.14, 2.9, ZG + 0.02, r=0.004)
    kiste('h_holz_dunkel', -0.2, 2.3, ZG + 0.02, B + 0.2, 2.36, ZG + 0.05, r=0.006)
    with ding('krysha', frei=True):
        kiste('h_rost', -0.3, 2.9, ZG - 0.22, B + 0.3, 3.02, ZG + 0.35, r=0.02)
        for i in range(34):
            x = -0.3 + 0.21 * i
            kiste('h_rost', x, 2.99, ZG - 0.2, x + 0.09, 3.06, ZG + 0.37, r=0.012)
    with ding('vyveska', frei=True):
        kiste('h_holz', 2.35, 2.44, ZG + 0.02, 4.15, 2.84, ZG + 0.04, r=0.008)
        bild('garazhschild', (2.39, 2.47, ZG + 0.042), (4.11, 2.47, ZG + 0.042), (4.11, 2.81, ZG + 0.042), (2.39, 2.81, ZG + 0.042))
    # Ölfleck und Abfluss
    with ding('lyuzha', frei=True):
        w.zylinder('h_beton', 0.001, 0.001, 3.6, 0.0005, -5.0, 8)
        for x, z, r in ((3.6, -5.05, 0.2), (3.82, -4.98, 0.12), (3.45, -4.92, 0.08)):
            zylinder('dunkel', r, 0.0025, x, 0.002 + r * 0.02, z, 16, fase=0.0005)


def tor():
    """Rolltor, ganz nach oben gerollt: Kasten unter dem Sturz, ein Streifen Tor hängt noch heraus."""
    with ding('vorota', frei=True):
        rohr('h_grau', [(0.62, 2.45, ZG - 0.3), (5.88, 2.45, ZG - 0.3)], 0.17, seg=14)
        for i in range(3):
            kiste('h_grau', 0.63, 2.04 + i * 0.09, ZG - 0.17, 5.87, 2.118 + i * 0.09, ZG - 0.14, r=0.012)
        kiste('stahl', 0.63, 2.0, ZG - 0.19, 5.87, 2.04, ZG - 0.12, r=0.006)
        kiste('dunkel', 3.1, 1.96, ZG - 0.17, 3.4, 2.0, ZG - 0.14, r=0.006)
    for x in (0.625, 5.835):
        with ding('vorota', frei=True, plus=0.002):
            kiste('stahl', x, 0.01, ZG - 0.2, x + 0.04, 2.36, ZG - 0.12, r=0.004)


# ------------------------------------------------------------------ Hof
def hof():
    flaeche_kacheln('h_pflaster', 0, ZG + 0.05, B, 0, 0.0)
    for seite, x1, x2 in (('W', -0.16, 0.0), ('O', B, B + 0.16)):
        with ding('zabor', frei=False):
            kiste('h_ziegel', x1, 0, ZG + 0.02, x2, 1.45, 0.14, r=0.004)
        kiste('h_beton', x1 - 0.02, 1.45, ZG + 0.02, x2 + 0.02, 1.52, 0.16, r=0.012)
    for x1, x2 in ((0.0, 2.55), (4.05, B)):
        with ding('zabor', frei=False):
            kiste('h_ziegel', x1, 0, 0.0, x2, 1.45, 0.16, r=0.004)
        kiste('h_beton', x1, 1.45, -0.02, x2, 1.52, 0.18, r=0.012)
    with ding('kalitka', von=(3.3, -1.5)):                                              # Holzpforte im Süden
        for i in range(10):
            x = 2.6 + i * 0.143
            kiste('h_holz', x, 0.08, 0.03, x + 0.125, 1.35 + 0.08 * math.sin(i / 9 * math.pi), 0.065, r=0.012)
        for y in (0.35, 1.05):
            kiste('h_holz_dunkel', 2.6, y, -0.002, 4.02, y + 0.09, 0.03, r=0.008)
        kugel('stahl', 0.035, 3.85, 0.9, -0.03)
    for x in (2.53, 4.07):
        kiste('h_holz_dunkel', x - 0.05, 0, -0.01, x + 0.05, 1.56, 0.12, r=0.015)
    with ding('tablichka', frei=True):
        kiste('h_holz', 5.0, 0.82, -0.025, 5.62, 1.2, -0.001, r=0.004)
        bild('koshka', (5.6, 0.84, -0.027), (5.02, 0.84, -0.027), (5.02, 1.18, -0.027), (5.6, 1.18, -0.027))
    with ding('klumba', von=(1.6, -1.2)):                                              # Blumenbeet im alten Reifen
        x, z = 0.62, -0.68
        w.dreh('weiss', [(0.26, 0.0), (0.36, 0.0), (0.39, 0.06), (0.39, 0.14), (0.36, 0.2), (0.26, 0.2), (0.26, 0.0)], x, 0, z, 22, offen=True)
        zylinder('h_erde', 0.28, 0.03, x, 0.12, z, 16)
    with ding('klumba', von=(1.6, -1.2), frei=True):
        for i in range(16):
            a, q = i * 2.4, 0.05 + 0.2 * math.sqrt(i / 16)
            x, z, h = 0.62 + q * math.cos(a), -0.68 + q * math.sin(a), 0.26 + 0.14 * ZUF.random()
            rohr('h_blatt', [(x, 0.13, z), (x + 0.02, h, z)], 0.006, seg=4)
            kugel(('rot', 'gelb', 'h_rosa', 'weiss')[i % 4], 0.038, x + 0.02, h + 0.01, z, sy=0.55, seg=8, ringe=5)
            blatt(x, 0.15, z, i * 137, 0.14, 0.05, hebung=1.2, teile=3)
    for x1, x2, z1, z2 in ((-1.6, -0.18, ZG, 1.6), (B + 0.18, B + 1.6, ZG, 1.6), (-0.18, B + 0.18, 0.18, 1.6)):   # Rasen hinter der Mauer
        with ding('trava', frei=True, plus=0.001):
            w.flaeche('h_gras', x1, z1, x2, z2, -0.01)
    with ding('derevo', frei=True):                                                     # hinter der Mauer
        rohr('h_rinde', [(7.3, 0, -1.8), (7.25, 1.6, -1.85), (7.1, 2.4, -1.7)], 0.13, seg=8)
        for x, y, z, r in ((7.0, 2.8, -1.7, 0.7), (7.5, 2.5, -2.4, 0.55), (7.3, 3.3, -1.3, 0.55), (6.95, 2.35, -1.0, 0.42)):
            busch(x, y, z, r)
    for x, z, r in ((1.1, 1.0, 0.55), (5.1, 0.95, 0.6)):
        with ding('kust', frei=True):
            busch(x, 0.95, z, r, blaetter=55)
    for x, z in ((0.14, -1.4), (0.2, -3.7), (6.3, -0.4)):                               # Grasbüschel in den Ecken
        with ding('trava', frei=True):
            buschel(x, z, 0.22)


def buschel(x, z, h, mat='h_blatt', n=11):
    for i in range(n):
        a = i * 137.5
        blatt(x + 0.04 * math.sin(i), 0.0, z + 0.04 * math.cos(i), a, h * (0.6 + 0.4 * ZUF.random()), 0.025, hebung=2.0, bogen=1.2, mat=mat, teile=3)


def busch(x, y, z, r, mat='h_blatt', blaetter=70, mat2='h_blatt_dunkel'):
    """Laubbüschel: knubbeliger Kern plus Blätter ringsum."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r * 0.8)
    for v in bm.verts:
        v.co *= 0.82 + 0.36 * ZUF.random()
        v.co += Vector((x, y, z))
    w.fertig(bm, mat2, scharf=80)
    for i in range(blaetter):
        h = 1 - 2 * (i + 0.5) / blaetter
        a = i * 2.39996
        q = math.sqrt(1 - h * h)
        p = Vector((math.sin(a) * q, h, math.cos(a) * q)) * r * (0.8 + 0.25 * ZUF.random())
        blatt(x + p.x, y + p.y, z + p.z, math.degrees(a) + ZUF.uniform(-40, 40), r * 0.34, r * 0.2, hebung=ZUF.uniform(-0.2, 0.7), bogen=0.6,
              mat=mat if i % 3 else mat2, teile=2)


# ------------------------------------------------------------------ Das Auto (Nase nach Westen)
AZ1, AZ2 = -7.26, -5.64                       # Nord- und Südseite
RADX = (2.12, 4.85)
RR = 0.31


def profil(mat, punkte, z1, z2, r=0.012, seg=1):
    """Umriss [(x, y) …] von der Seite, quer (z1 … z2) ausgezogen."""
    bm = bmesh.new()
    f = bm.faces.new([bm.verts.new((x, y, z1)) for x, y in punkte])
    res = bmesh.ops.extrude_face_region(bm, geom=[f])
    neu = [v for v in res['geom'] if isinstance(v, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=neu, vec=(0, 0, z2 - z1))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if r:
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=r, segments=seg, profile=0.5, affect='EDGES', clamp_overlap=True)
    return w.fertig(bm, mat, scharf=50)


def bogen(cx, r=0.37, y0=0.27, n=8):
    """Radausschnitt als Punktfolge von links nach rechts."""
    return [(cx - r * math.cos(math.pi * i / n), y0 + r * math.sin(math.pi * i / n)) for i in range(n + 1)]


def seite(z1, z2, xa, xb):
    """Ein Stück Seitenwand von xa bis xb, unten mit Radausschnitten."""
    pts = [(xa, 0.30)]
    for cx in RADX:
        if xa < cx - 0.37 and cx + 0.37 < xb:
            pts += bogen(cx)
        elif xa < cx < xb:
            pts += [p for p in bogen(cx) if xa < p[0] < xb]
    pts += [(xb, 0.30), (xb, 0.88), (xa, 0.88)]
    profil('ga_lack', pts, z1, z2, r=0.014)


def rad(x, z, out, wort='koleso', y=RR, mitte=True):
    """Rad, Achse quer (z); out = +1 Kappe nach Süden, −1 nach Norden."""
    with ding(wort, plus=0.004):
        with gruppe((x, y, z), 90, 'x'):
            w.dreh('gummi', [(0.19, -0.095), (0.29, -0.095), (RR, -0.05), (RR, 0.05), (0.29, 0.095), (0.19, 0.095), (0.19, -0.095)], x, y, z, 22, offen=True)
            w.dreh('stahl', [(0.19, 0.07), (0.19, -0.07)], x, y, z, 22, offen=True)
        zf = z + out * 0.07
        with gruppe((x, y, zf), 90, 'x'):
            w.dreh('chrom', [(0.0, -0.035), (0.09, -0.03), (0.14, -0.012), (0.175, 0.0), (0.175, 0.012), (0.0, 0.012)], x, y, zf, 20) if out < 0 else \
                w.dreh('chrom', [(0.0, -0.012), (0.175, -0.012), (0.175, 0.0), (0.14, 0.012), (0.09, 0.03), (0.0, 0.035)], x, y, zf, 20)
        for i in range(5):
            a = i * 2 * math.pi / 5
            kugel('dunkel', 0.016, x + math.cos(a) * 0.09, y + math.sin(a) * 0.09, zf + out * 0.034, seg=6, ringe=4)


def auto(zu=False):                                                                  # zu: Fahrertür und Haube geschlossen (Tankstelle)
    x1, x2 = 1.45, 5.6
    zm = (AZ1 + AZ2) / 2
    # Bodenwanne, Radkästen dunkel
    with ding('mashina', von=(3.4, -4.6)):
        kiste('dunkel', 2.56, 0.26, AZ1 + 0.09, 4.42, 0.46, AZ2 - 0.09, r=0.02)
        kiste('dunkel', 1.6, 0.3, AZ1 + 0.3, 2.56, 0.44, AZ2 - 0.3, r=0.02)
        kiste('dunkel', 4.42, 0.3, AZ1 + 0.3, 5.42, 0.5, AZ2 - 0.3, r=0.02)
    for cx in RADX:
        for z in (AZ1 + 0.125, AZ2 - 0.125):
            rad(cx, z, 1 if z > zm else -1)
    # Seiten: Nordseite ganz, Südseite mit Lücke für die offene Fahrertür
    with ding('mashina', von=(3.4, -4.6)):
        seite(AZ1, AZ1 + 0.07, x1, x2)
    with ding('mashina', von=(3.4, -4.6)):
        seite(AZ2 - 0.07, AZ2, x1, 2.72)
    with ding('mashina', von=(3.4, -4.6)):
        seite(AZ2 - 0.07, AZ2, 3.62, x2)
    with ding('mashina', plus=0.003):
        kiste('ga_lack', 2.72, 0.27, AZ2 - 0.07, 3.62, 0.40, AZ2 - 0.002, r=0.01)           # Schweller
        kiste('chrom', 2.72, 0.40, AZ2 - 0.04, 3.62, 0.415, AZ2 - 0.02, r=0.002)
    for z in (AZ1 - 0.012, AZ2 + 0.012):                                             # Zierleiste
        for a, b in ((1.52, 2.7), (3.64, 5.55)) if z > zm else ((1.52, 5.55),):
            with ding('mashina', plus=0.002):
                kiste('chrom', a, 0.66, z - 0.008, b, 0.69, z + 0.008, r=0.004)
    front(); motorraum(zu); kabine(); heck(); tuer(zu)


def front():
    zm = (AZ1 + AZ2) / 2
    with ding('mashina', plus=0.003):
        profil('ga_lack', [(1.42, 0.32), (1.55, 0.32), (1.55, 0.86), (1.45, 0.86), (1.42, 0.78)], AZ1 + 0.05, AZ2 - 0.05, r=0.012)
        kiste('chrom', 1.398, 0.55, zm - 0.45, 1.422, 0.80, zm + 0.45, r=0.008)
        kiste('dunkel', 1.385, 0.575, zm - 0.42, 1.399, 0.78, zm + 0.42, r=0)
        for i in range(11):
            kiste('chrom', 1.372, 0.585, zm - 0.40 + i * 0.078, 1.386, 0.772, zm - 0.388 + i * 0.078, r=0.002)
    for z in (zm - 0.60, zm + 0.60):
        with ding('fara', von=(0.9, -5.0), plus=0.006):
            with gruppe((1.41, 0.68, z), 90, 'z'):
                w.dreh('chrom', [(0.10, -0.028), (0.115, -0.012), (0.115, 0.012), (0.10, 0.028), (0.10, -0.028)], 1.41, 0.68, z, 18, offen=True)
                w.dreh('scheibe_hell', [(0.0, 0.01), (0.092, 0.014), (0.099, 0.024), (0.0, 0.034)], 1.41, 0.68, z, 18)
    for z in (zm - 0.72, zm + 0.72):
        with ding('mashina', plus=0.003):
            kiste('h_senf', 1.395, 0.44, z - 0.06, 1.42, 0.51, z + 0.06, r=0.012)
    with ding('bamper', von=(0.9, -5.0)):
        rohr('chrom', [(1.50, 0.40, AZ1 - 0.02), (1.34, 0.40, AZ1 + 0.06), (1.34, 0.40, AZ2 - 0.06), (1.50, 0.40, AZ2 + 0.02)], 0.042, seg=10, rund=0.08)
    with ding('nomer', von=(0.9, -5.0), frei=True, plus=0.004):
        kiste('dunkel', 1.292, 0.33, zm - 0.28, 1.31, 0.47, zm + 0.28, r=0.003)
        bild('nummer', (1.29, 0.335, zm - 0.27), (1.29, 0.335, zm + 0.27), (1.29, 0.465, zm + 0.27), (1.29, 0.465, zm - 0.27))


def motorraum(zu=False):
    zm = (AZ1 + AZ2) / 2
    if not zu:
        with ding('motor', von=(2.0, -4.8), frei=True):
            kiste('dunkel', 1.75, 0.44, zm - 0.33, 2.45, 0.66, zm + 0.2, r=0.04, seg=2)
            kiste('stahl', 1.84, 0.66, zm - 0.24, 2.34, 0.74, zm + 0.1, r=0.02, seg=2)
            zylinder('rot', 0.15, 0.08, 2.1, 0.74, zm - 0.07, 16, fase=0.02)
            for i in range(4):
                rohr('dunkel', [(1.9 + i * 0.12, 0.74, zm + 0.06), (1.9 + i * 0.12, 0.79, zm + 0.14), (1.88 + i * 0.12, 0.62, zm + 0.24)], 0.012, seg=5, rund=0.05)
            rohr('gummi', [(1.75, 0.55, zm - 0.1), (1.66, 0.7, zm - 0.2), (1.57, 0.66, zm - 0.3)], 0.035, seg=8, rund=0.1)
        with ding('akkumulyator', von=(2.0, -4.8), frei=True):
            kiste('dunkel', 2.18, 0.46, AZ2 - 0.36, 2.48, 0.76, AZ2 - 0.12, r=0.012)
            kiste('weiss', 2.18, 0.60, AZ2 - 0.362, 2.48, 0.70, AZ2 - 0.359, r=0)
            for x, m in ((2.24, 'rot'), (2.42, 'dunkel')):
                zylinder(m, 0.022, 0.05, x, 0.76, AZ2 - 0.2, 10)
            rohr('rot', [(2.24, 0.81, AZ2 - 0.2), (2.15, 0.87, AZ2 - 0.3), (1.98, 0.72, AZ2 - 0.45)], 0.01, seg=5, rund=0.07)
    with ding('mashina', plus=0.003):
        kiste('dunkel', 1.56, 0.42, AZ1 + 0.07, 2.62, 0.452, AZ2 - 0.07, r=0)
        kiste('ga_lack', 2.62, 0.45, AZ1 + 0.07, 2.70, 0.90, AZ2 - 0.07, r=0.012)         # Spritzwand
        for z1, z2 in ((AZ1 + 0.068, AZ1 + 0.14), (AZ2 - 0.14, AZ2 - 0.068)):
            kiste('ga_lack', 1.50, 0.84, z1, 2.66, 0.874, z2, r=0.01)                     # Kotflügeloberseiten
    with ding('kapot', von=(1.2, -4.7), frei=True):                                    # Haube, hinten angeschlagen, vorn hoch
        with gruppe((2.66, 0.9, zm), 0 if zu else -52, 'z'):
            profil('ga_lack', [(1.45, 0.885), (2.66, 0.885), (2.66, 0.93), (1.75, 0.955), (1.45, 0.92)], AZ1 + 0.04, AZ2 - 0.04, r=0.012)
            kiste('dunkel', 1.55, 0.875, AZ1 + 0.14, 2.55, 0.884, AZ2 - 0.14, r=0)
            kiste('chrom', 1.47, 0.93, zm - 0.03, 2.2, 0.96, zm + 0.03, r=0.01)
    if not zu:
        with ding('kapot', plus=0.002, frei=True):
            rohr('stahl', [(1.62, 0.86, AZ1 + 0.2), (2.03, 1.66, AZ1 + 0.2)], 0.012, seg=6)    # Stütze


def kabine():
    zm = (AZ1 + AZ2) / 2
    a1, a2 = AZ1 + 0.05, AZ2 - 0.05
    with ding('mashina', von=(3.4, -4.6), frei=True):                                  # Dach und Säulen
        profil('ga_lack', [(3.0, 1.40), (4.3, 1.40), (4.33, 1.44), (4.22, 1.50), (3.55, 1.515), (3.08, 1.48), (2.97, 1.43)], a1 + 0.02, a2 - 0.02, r=0.02, seg=2)
    for z in (a1 + 0.01, a2 - 0.01):
        with ding('mashina', plus=0.002, frei=True):
            rohr('ga_lack', [(2.68, 0.87, z), (3.04, 1.42, z)], 0.028, seg=8)
        with ding('mashina', plus=0.002, frei=True):
            rohr('ga_lack', [(3.66, 0.87, z), (3.66, 1.43, z)], 0.026, seg=8)
        with ding('mashina', plus=0.002, frei=True):
            profil('ga_lack', [(4.36, 0.86), (4.62, 0.86), (4.33, 1.42), (4.18, 1.42)], z - 0.028, z + 0.028, r=0.012)
        with ding('mashina', plus=0.002, frei=True):
            rohr('chrom', [(2.7, 0.89, z), (4.58, 0.89, z)], 0.012, seg=6)
    with ding('mashina', plus=0.002, frei=True):
        rohr('chrom', [(2.69, 0.905, a1), (2.69, 0.905, a2)], 0.014, seg=6)
        rohr('chrom', [(3.02, 1.415, a1), (3.02, 1.415, a2)], 0.014, seg=6)
    with ding('rul', von=(3.2, -4.4), frei=True, plus=0.01):                            # Lenkrad auf der Fahrerseite (Süden)
        xr, yr, zr = 3.04, 0.95, AZ2 - 0.42
        ring = [(xr + 0.075 * math.sin(a), yr + 0.17 * math.cos(a), zr + 0.19 * math.sin(a)) for a in [i * math.pi / 10 for i in range(21)]]
        rohr('dunkel', ring, 0.022, seg=7)
        rohr('dunkel', [(2.84, 0.82, zr), (xr, yr, zr)], 0.022, seg=7)
        for q in (ring[0], ring[7], ring[13]):
            rohr('dunkel', [(xr, yr, zr), q], 0.012, seg=5)
        kugel('chrom', 0.04, xr + 0.01, yr, zr, seg=10, ringe=6)
    with ding('mashina', plus=0.002, frei=True):
        kiste('h_holz_dunkel', 2.70, 0.74, a1 + 0.04, 2.84, 0.92, a2 - 0.04, r=0.02)       # Armaturenbrett
        bild('tacho', (2.842, 0.77, AZ2 - 0.24), (2.842, 0.77, AZ2 - 0.6), (2.842, 0.9, AZ2 - 0.6), (2.842, 0.9, AZ2 - 0.24))
        kiste('dunkel', 3.0, 0.44, zm - 0.04, 3.5, 0.6, zm + 0.04, r=0.015)
        rohr('chrom', [(3.3, 0.6, zm), (3.22, 0.82, zm)], 0.011, seg=6); kugel('dunkel', 0.035, 3.22, 0.83, zm)
    with ding('sidenye', von=(3.2, -4.4), frei=True):
        for z1, z2 in ((a1 + 0.08, zm - 0.06), (zm + 0.06, a2 - 0.08)):
            w.polster('h_leder', 3.2, 0.46, z1, 3.66, 0.64, z2, r=0.06, fein=2)
            w.polster('h_leder', 3.56, 0.58, z1, 3.74, 1.16, z2, r=0.07, rippen=4, achse='z', fein=2)
    with ding('sidenye', von=(3.2, -4.4), frei=True):
        w.polster('h_leder', 3.85, 0.46, a1 + 0.08, 4.3, 0.64, a2 - 0.08, r=0.06, fein=2)
        w.polster('h_leder', 4.22, 0.58, a1 + 0.08, 4.4, 1.08, a2 - 0.08, r=0.07, rippen=6, achse='z', fein=2)


def tuer(zu=False):
    hx, hz = 2.72, AZ2 - 0.005
    with ding('dver_mashiny', von=(2.6, -4.3)):
        with gruppe((hx, 0, hz), 0 if zu else -58):
            profil('ga_lack', [(hx, 0.40), (3.62, 0.40), (3.62, 0.88), (hx, 0.88)], hz - 0.065, hz, r=0.016)
            kiste('h_leder', hx + 0.06, 0.45, hz - 0.078, 3.56, 0.82, hz - 0.064, r=0.012)
            kiste('chrom', hx, 0.66, hz - 0.002, 3.62, 0.69, hz + 0.018, r=0.004)
            kiste('chrom', 3.42, 0.74, hz + 0.0, 3.54, 0.775, hz + 0.035, r=0.01)
            for p in ([(2.73, 0.86, hz - 0.03), (3.06, 1.37, hz - 0.03)], [(3.06, 1.37, hz - 0.03), (3.6, 1.37, hz - 0.03)], [(3.6, 1.37, hz - 0.03), (3.6, 0.86, hz - 0.03)]):
                rohr('chrom', p, 0.018, seg=6)
    with ding('zerkalo', von=(2.0, -4.3), frei=True, plus=0.01):
        rohr('chrom', [(2.45, 0.88, AZ2 - 0.03), (2.45, 1.0, AZ2 + 0.09)], 0.012, seg=6)
        kiste('chrom', 2.42, 0.96, AZ2 + 0.04, 2.48, 1.07, AZ2 + 0.17, r=0.025, seg=2)
        kiste('spiegel', 2.481, 0.975, AZ2 + 0.055, 2.484, 1.055, AZ2 + 0.155, r=0)


def heck():
    zm = (AZ1 + AZ2) / 2
    a1, a2 = AZ1 + 0.068, AZ2 - 0.068
    with ding('mashina', plus=0.003):
        profil('ga_lack', [(5.52, 0.32), (5.6, 0.34), (5.62, 0.82), (5.58, 0.86), (5.5, 0.86), (5.5, 0.32)], a1 - 0.02, a2 + 0.02, r=0.01)
        kiste('ga_lack', 4.36, 0.5, a1, 4.6, 0.9, a2, r=0.012)
    with ding('bagazhnik', von=(6.1, -6.5), frei=True):
        kiste('dunkel', 4.6, 0.5, a1 + 0.001, 5.5, 0.53, a2 - 0.001, r=0)
        for z1, z2 in ((a1, a1 + 0.02), (a2 - 0.02, a2)):
            kiste('dunkel', 4.6, 0.53, z1, 5.5, 0.84, z2, r=0)
    with ding('chemodan', von=(6.1, -6.5), frei=True):
        kiste('h_rost', 4.68, 0.531, zm - 0.55, 5.06, 0.92, zm + 0.05, r=0.05, seg=2)
        for z in (zm - 0.4, zm - 0.1):
            kiste('h_holz_dunkel', 4.675, 0.53, z - 0.02, 5.065, 0.925, z + 0.02, r=0.004)
        rohr('h_holz_dunkel', [(4.87, 0.92, zm - 0.32), (4.87, 0.99, zm - 0.3), (4.87, 0.99, zm - 0.2), (4.87, 0.92, zm - 0.18)], 0.014, seg=6, rund=0.03)
    with ding('arbuz', von=(6.1, -6.5), frei=True, plus=0.004):
        dreh_bild('melone', [(0.001, 0.0), (0.12, 0.02), (0.185, 0.09), (0.2, 0.17), (0.175, 0.26), (0.1, 0.32), (0.001, 0.34)], 5.24, 0.532, zm + 0.34, 18)
        rohr('h_rinde', [(5.24, 0.87, zm + 0.34), (5.27, 0.92, zm + 0.36)], 0.008, seg=5)
    with ding('bagazhnik', von=(6.1, -6.5), frei=True):                                 # Deckel, vorn angeschlagen, hinten hoch
        with gruppe((4.6, 0.9, zm), 62, 'z'):
            profil('ga_lack', [(4.6, 0.875), (5.56, 0.855), (5.6, 0.885), (5.55, 0.915), (4.6, 0.925)], a1 - 0.01, a2 + 0.01, r=0.012)
    with ding('bamper', von=(5.9, -4.6)):
        rohr('chrom', [(5.5, 0.40, AZ1 - 0.02), (5.69, 0.40, AZ1 + 0.08), (5.69, 0.40, AZ2 - 0.08), (5.5, 0.40, AZ2 + 0.02)], 0.042, seg=10, rund=0.08)
    for z in (AZ1 + 0.2, AZ2 - 0.2):
        with ding('fara', von=(6.0, -4.8), frei=True, plus=0.006):
            kiste('chrom', 5.615, 0.57, z - 0.09, 5.635, 0.77, z + 0.09, r=0.008)
            kiste('rot', 5.634, 0.585, z - 0.075, 5.648, 0.69, z + 0.075, r=0.006); kiste('gelb', 5.634, 0.695, z - 0.075, 5.648, 0.755, z + 0.075, r=0.006)


# ------------------------------------------------------------------ Werkbank an der Nordwand
def werkbank():
    x1, x2, z1, z2, y = 0.95, 3.7, -T + 0.01, -8.78, 0.92
    with ding('verstak', von=(2.2, -7.9)):
        kiste('h_brett', x1, y - 0.07, z1, x2, y, z2 + 0.02, r=0.012)
    with ding('verstak', von=(2.2, -7.9)):
        for x in (x1 + 0.03, (x1 + x2) / 2 - 0.04, x2 - 0.11):
            kiste('h_holz_dunkel', x, 0, z2 - 0.09, x + 0.08, y - 0.07, z2 - 0.01, r=0.008)
            kiste('h_holz_dunkel', x, 0, z1 + 0.03, x + 0.08, y - 0.07, z1 + 0.11, r=0.008)
        kiste('h_brett', x1 + 0.06, 0.24, z1 + 0.05, x2 - 0.06, 0.28, z2 - 0.05, r=0.006)
    with ding('tiski', von=(3.4, -7.9), frei=True, plus=0.01):
        x = 3.35
        kiste('h_blau', x - 0.11, y, -8.98, x + 0.11, y + 0.05, -8.8, r=0.012)
        kiste('h_blau', x - 0.07, y + 0.05, -8.93, x + 0.07, y + 0.13, -8.84, r=0.015)
        for z in (-8.89, -8.77):
            kiste('h_blau', x - 0.1, y + 0.1, z - 0.02, x + 0.1, y + 0.21, z + 0.025, r=0.012)
            kiste('stahl', x - 0.1, y + 0.19, z - 0.022, x + 0.1, y + 0.215, z + 0.027, r=0.002)
        rohr('stahl', [(x, y + 0.11, -8.86), (x, y + 0.11, -8.7)], 0.018, seg=8)
        rohr('stahl', [(x - 0.11, y + 0.11, -8.7), (x + 0.11, y + 0.11, -8.7)], 0.011, seg=6)
        kiste('h_holz', x - 0.06, y + 0.215, -8.9, x + 0.06, y + 0.265, -8.75, r=0.006)
    with ding('molotok', von=(2.2, -7.9), frei=True, plus=0.015):
        rohr('h_holz', [(2.35, y + 0.025, -8.92), (2.72, y + 0.025, -8.86)], 0.02, seg=8)
        kiste('stahl', 2.68, y + 0.001, -8.94, 2.77, y + 0.065, -8.78, r=0.012)
    with ding('gvozdi', von=(2.0, -7.9), frei=True):
        w.dreh('glas', [(0.06, 0), (0.065, 0.02), (0.065, 0.13), (0.05, 0.15)], 1.85, y, -9.05, 14, offen=True)
        for i in range(22):
            a, r = ZUF.uniform(0, 6.3), ZUF.uniform(0, 0.04)
            rohr('stahl', [(1.85 + r * math.cos(a), y + 0.008, -9.05 + r * math.sin(a)), (1.85 + 0.05 * math.cos(a + 1), y + 0.14 + 0.05 * ZUF.random(), -9.05 + 0.05 * math.sin(a + 1))], 0.004, seg=4)
        for i in range(8):
            x, z = 1.95 + 0.03 * i, -8.9 + 0.025 * math.sin(i * 2.3)
            rohr('stahl', [(x, y + 0.006, z), (x + 0.07, y + 0.006, z + 0.025)], 0.004, seg=4); kugel('stahl', 0.008, x, y + 0.007, z, seg=6, ringe=4)
    with ding('klyuch', von=(2.6, -7.9), frei=True, plus=0.015):
        rohr('chrom', [(2.9, y + 0.016, -9.05), (3.14, y + 0.016, -9.21)], 0.016, seg=8)
        for x, z, a in ((2.86, -9.02, 1), (3.18, -9.24, -1)):
            ring = [(x + 0.045 * math.cos(q), y + 0.016, z + 0.045 * math.sin(q)) for q in [i * math.pi / 8 + a * 2.2 for i in range(13)]]
            rohr('chrom', ring, 0.014, seg=6)
    with ding('yashchik_instr', von=(1.3, -7.9), frei=True):
        kiste('rot', 1.05, y, -9.28, 1.55, y + 0.2, -9.0, r=0.015)
        kiste('rot', 1.04, y + 0.2, -9.29, 1.56, y + 0.245, -8.99, r=0.012)
        rohr('dunkel', [(1.18, y + 0.245, -9.14), (1.2, y + 0.33, -9.14), (1.4, y + 0.33, -9.14), (1.42, y + 0.245, -9.14)], 0.014, seg=6, rund=0.04)
        kiste('chrom', 1.27, y + 0.16, -8.998, 1.33, y + 0.215, -8.985, r=0.004)
    with ding('maslyonka', von=(3.0, -7.9), frei=True, plus=0.01):
        x, z = 3.62, -9.14
        dreh_bild('oel', [(0.085, 0.0), (0.085, 0.17)], x, y, z, 18, mat='w_glasur')
        w.dreh('stahl', [(0.088, 0), (0.085, 0.012)], x, y, z, 18, offen=True)
        w.dreh('stahl', [(0.085, 0.17), (0.04, 0.21), (0.025, 0.22)], x, y, z, 18)
        rohr('stahl', [(x, y + 0.2, z), (x - 0.11, y + 0.32, z + 0.05), (x - 0.19, y + 0.34, z + 0.09)], 0.009, seg=6, rund=0.04)
    with ding('tryapka', von=(2.6, -7.9), frei=True):
        schlauch('h_rot', [(2.3, y + 0.012, -9.2, 0.04), (2.4, y + 0.02, -9.17, 0.08), (2.52, y + 0.012, -9.22, 0.07), (2.62, y + 0.01, -9.16, 0.035)], seg=10, flach=0.28)
    with ding('yashchik_instr', von=(2.0, -7.9), frei=True):                             # Kiste unten
        kiste('h_brett', 1.3, 0.281, -9.35, 1.95, 0.52, -8.92, r=0.01)
        for i in range(5):
            rohr('stahl', [(1.4 + i * 0.11, 0.45, -9.2), (1.45 + i * 0.1, 0.62 + 0.03 * (i % 2), -9.05)], 0.012, seg=5)


def werkzeugwand():
    z = -T + 0.035
    with ding('instrumenty', von=(2.2, -7.6), frei=True):
        kiste('h_holz', 1.05, 1.12, -T + 0.001, 3.55, 2.02, -T + 0.02, r=0.006)
        for i in range(17):
            for j in range(6):
                kiste('dunkel', 1.14 + i * 0.145, 1.18 + j * 0.155, -T + 0.02, 1.152 + i * 0.145, 1.192 + j * 0.155, -T + 0.0215, r=0)
        for x in (1.2, 1.5):                                                           # zwei Schraubenschlüssel
            rohr('chrom', [(x, 1.32, z), (x, 1.72 - (x - 1.2) * 0.35, z)], 0.018, seg=7)
            h = 1.72 - (x - 1.2) * 0.35
            rohr('chrom', [(x + 0.045 * math.cos(q), h + 0.04 + 0.045 * math.sin(q), z) for q in [i * math.pi / 6 + 2.4 for i in range(11)]], 0.014, seg=6)
            rohr('chrom', [(x + 0.032 * math.cos(q), 1.29 + 0.032 * math.sin(q), z) for q in [i * math.pi / 6 for i in range(13)]], 0.012, seg=6)
        for y in (1.55,):                                                              # Zange
            for s in (-1, 1):
                rohr('rot', [(3.3 + s * 0.06, 1.28, z), (3.3 + s * 0.025, y, z)], 0.017, seg=6)
                rohr('stahl', [(3.3 + s * 0.025, y, z), (3.3 - s * 0.03, y + 0.14, z), (3.3 - s * 0.01, y + 0.2, z)], 0.012, seg=6, rund=0.02)
    with ding('pila', von=(2.3, -7.6), frei=True, plus=0.004):
        profil('stahl', [(1.8, 1.72), (2.6, 1.80), (2.6, 1.86), (1.8, 1.90)], z - 0.006, z, r=0)
        for i in range(19):
            x = 1.81 + i * 0.041
            profil('stahl', [(x, 1.722 + i * 0.0041), (x + 0.02, 1.695 + i * 0.0041), (x + 0.04, 1.726 + i * 0.0041)], z - 0.005, z - 0.001, r=0)
        profil('h_holz_dunkel', [(2.55, 1.74), (2.82, 1.72), (2.85, 1.94), (2.56, 1.9)], z - 0.012, z + 0.014, r=0.012)
        kiste('dunkel', 2.66, 1.79, z + 0.015, 2.76, 1.86, z + 0.017, r=0)
    with ding('otvertka', von=(2.6, -7.6), frei=True, plus=0.008):
        for i, m in enumerate(('h_senf', 'rot', 'h_blau')):
            x = 1.9 + i * 0.17
            rohr(m, [(x, 1.36, z), (x, 1.49, z)], 0.028 - i * 0.003, seg=8)
            rohr('stahl', [(x, 1.2, z), (x, 1.36, z)], 0.008, seg=6)
    with ding('molotok', von=(2.6, -7.6), frei=True, plus=0.008):                        # zweiter Hammer an der Wand
        rohr('h_holz', [(2.62, 1.2, z), (2.62, 1.55, z)], 0.022, seg=8)
        kiste('stahl', 2.53, 1.54, z - 0.02, 2.72, 1.61, z + 0.03, r=0.012)
    with ding('klyuch', von=(2.8, -7.6), frei=True, plus=0.008):                        # Kreuzschlüssel für die Räder
        rohr('dunkel', [(2.9, 1.42, z), (3.14, 1.66, z)], 0.015, seg=6); rohr('dunkel', [(3.14, 1.42, z), (2.9, 1.66, z)], 0.015, seg=6)
        for x, y in ((2.9, 1.42), (3.14, 1.66), (3.14, 1.42), (2.9, 1.66)):
            kugel('dunkel', 0.028, x, y, z, seg=8, ringe=5)


def regale():
    with ding('polka', von=(2.3, -7.6), frei=True):
        kiste('h_brett', 1.0, 2.14, -T, 3.6, 2.18, -T + 0.26, r=0.006)
        for x in (1.15, 2.3, 3.45):
            rohr('dunkel', [(x, 2.14, -T + 0.22), (x, 1.98, -T + 0.01)], 0.012, seg=5)
    for x, f, h in ((1.2, 'farbe1', 0.19), (1.46, 'farbe2', 0.19), (1.72, 'farbe1', 0.14), (3.3, 'farbe2', 0.16)):
        with ding('kraska', von=(1.7, -7.6), frei=True):
            dreh_bild(f, [(0.095, 0.0), (0.095, h)], x, 2.181, -T + 0.13, 16, mat='w_glasur')
            w.dreh('stahl', [(0.097, h), (0.097, h + 0.012), (0, h + 0.012)], x, 2.181, -T + 0.13, 16)
    with ding('kist', von=(2.1, -7.9), frei=True, plus=0.012):                           # liegt auf der Werkbank
        x, y, q = 1.98, 0.921, -9.26
        rohr('h_holz', [(x, y + 0.016, q), (x + 0.17, y + 0.016, q + 0.02)], 0.015, seg=6)
        kiste('stahl', x + 0.16, y, q - 0.022, x + 0.22, y + 0.033, q + 0.062, r=0.006)
        schlauch('h_blau', [(x + 0.22, y + 0.018, q + 0.022, 0.025), (x + 0.3, y + 0.014, q + 0.03, 0.03), (x + 0.36, y + 0.008, q + 0.036, 0.006)], seg=8, flach=0.4)
    with ding('korobka', von=(2.8, -7.6), frei=True):
        kiste('h_karton', 2.6, 2.181, -T + 0.03, 3.05, 2.45, -T + 0.25, r=0.01)
        kiste('h_creme', 2.72, 2.3, -T + 0.251, 2.93, 2.38, -T + 0.253, r=0)
    with ding('plakat', von=(4.4, -7.8), frei=True):
        kiste('h_holz_dunkel', 3.98, 1.17, -T + 0.001, 4.62, 2.0, -T + 0.014, r=0.004)
        bild('plakat', (4.0, 1.19, -T + 0.016), (4.6, 1.19, -T + 0.016), (4.6, 1.98, -T + 0.016), (4.0, 1.98, -T + 0.016))
    with ding('lampa', frei=True):
        for x, z in ((2.1, -8.0), (3.9, -5.6)):
            kiste('h_lack', x - 0.65, HG - 0.07, z - 0.11, x + 0.65, HG - 0.001, z + 0.11, r=0.02)
            for d in (-0.05, 0.05):
                rohr('leuchte', [(x - 0.6, HG - 0.095, z + d), (x + 0.6, HG - 0.095, z + d)], 0.028, seg=8)


def reifen():
    with ding('shiny', von=(5.3, -7.6)):
        for i in range(4):
            x, z, y = 5.75 + 0.03 * (i % 2), -8.82, i * 0.195
            w.dreh('gummi', [(0.19, y + 0.005), (0.29, y + 0.005), (0.32, y + 0.05), (0.32, y + 0.14), (0.29, y + 0.185), (0.19, y + 0.185), (0.19, y + 0.005)], x, 0, z, 22, offen=True)
    with ding('shiny', frei=True):
        w.dreh('stahl', [(0.18, 0.62), (0.2, 0.72), (0.2, 0.74)], 5.78, 0, -8.82, 20, offen=True)
        w.dreh('stahl', [(0.196, 0.739), (0.196, 0.72), (0.176, 0.62)], 5.78, 0, -8.82, 20, offen=True)   # Innenwand


def westwand():
    with ding('lestnitsa', von=(1.3, -8.2)):
        for z in (-8.95, -8.45):
            rohr('h_brett', [(0.62, 0.0, z), (0.07, 2.35, z)], 0.032, seg=8)
        for i in range(8):
            y = 0.25 + i * 0.27
            x = 0.62 - (y / 2.35) * 0.55
            rohr('h_brett', [(x, y, -8.95), (x, y, -8.45)], 0.022, seg=6)
    with ding('lopata', von=(1.2, -7.7), frei=True):                                     # Schneeschaufel
        rohr('h_holz', [(0.34, 0.35, -7.7), (0.05, 1.62, -7.82)], 0.02, seg=8)
        rohr('h_holz', [(0.05, 1.62, -7.9), (0.05, 1.62, -7.74)], 0.02, seg=8)
        with gruppe((0.4, 0.2, -7.68), 24, 'z'):
            profil('rot', [(0.37, 0.02), (0.44, 0.02), (0.42, 0.42), (0.39, 0.42)], -7.9, -7.46, r=0.008)
    with ding('sanki', von=(1.5, -5.6), frei=True):
        for z in (-5.62, -5.2):
            rohr('rot', [(0.07, 0.95, z), (0.07, 1.75, z), (0.1, 1.86, z), (0.17, 1.9, z), (0.22, 1.84, z)], 0.02, seg=8, rund=0.05)
        for y in (1.05, 1.2, 1.35, 1.5, 1.65):
            kiste('h_brett', 0.085, y, -5.68, 0.11, y + 0.1, -5.14, r=0.006)
    with ding('kanistra', von=(1.0, -6.3)):
        kiste('h_gruen', 0.1, 0.0, -6.55, 0.34, 0.45, -6.2, r=0.04, seg=2)
        bild('benzin', (0.342, 0.08, -6.24), (0.342, 0.08, -6.51), (0.342, 0.35, -6.51), (0.342, 0.35, -6.24))
        rohr('h_gruen', [(0.22, 0.45, -6.5), (0.22, 0.53, -6.46), (0.22, 0.53, -6.33), (0.22, 0.45, -6.29)], 0.02, seg=6, rund=0.04)
        zylinder('dunkel', 0.035, 0.05, 0.22, 0.45, -6.25, 10)
    with ding('ognetushitel', von=(1.2, -4.8), frei=True):
        w.dreh('rot', [(0.0, 0.85), (0.085, 0.86), (0.085, 1.28), (0.045, 1.34), (0.02, 1.36)], 0.12, 0, -4.55, 16)
        kiste('dunkel', 0.09, 1.36, -4.59, 0.19, 1.4, -4.52, r=0.01)
        rohr('gummi', [(0.14, 1.36, -4.55), (0.22, 1.3, -4.52), (0.2, 1.05, -4.48)], 0.012, seg=6, rund=0.06)


def ostwand():
    with ding('domkrat', von=(5.2, -4.4), frei=True, plus=0.015):                         # Scherenwagenheber vor dem Auto
        kiste('dunkel', 4.3, 0.0, -5.28, 4.82, 0.035, -5.06, r=0.008)
        for x, m in ((4.33, 1), (4.79, -1)):
            rohr('rot', [(x, 0.035, -5.17), (x + m * 0.23, 0.12, -5.17), (x, 0.215, -5.17)], 0.022, seg=7)
        kiste('rot', 4.3, 0.21, -5.23, 4.82, 0.25, -5.11, r=0.008)
        rohr('stahl', [(4.24, 0.12, -5.17), (4.98, 0.12, -5.17), (5.06, 0.02, -5.05)], 0.011, seg=6, rund=0.03)
    rad(5.98, -5.2, 1, y=RR + 0.0)                                                       # das abgenommene Ersatzrad
    with ding('shlang', von=(5.4, -3.0), frei=True):
        for i in range(4):
            r = 0.2 - i * 0.015
            rohr('h_gruen', [(B - 0.035 - i * 0.022, 0.95 + r * math.cos(a), -2.3 + r * math.sin(a)) for a in [q * math.pi / 8 for q in range(17)]], 0.02, seg=6)
        kiste('stahl', B - 0.14, 1.12, -2.36, B - 0.001, 1.16, -2.24, r=0.008)
        rohr('h_gruen', [(B - 0.05, 0.76, -2.3), (B - 0.1, 0.05, -2.45), (5.9, 0.03, -2.6), (5.55, 0.03, -2.45), (5.35, 0.03, -2.75)], 0.02, seg=7, rund=0.14)
        rohr('messing', [(5.35, 0.035, -2.75), (5.25, 0.05, -2.86)], 0.028, seg=8)


# ------------------------------------------------------------------ Fahrrad im Hof (Seitenansicht)
def fahrrad():
    z = -2.45
    xa, xb, r = 0.72, 1.82, 0.32
    for x in (xa, xb):
        with ding('velosiped', von=(1.3, -1.2), frei=True, plus=0.004):
            rohr('gummi', [(x + r * math.cos(a), r + r * math.sin(a), z) for a in [q * math.pi / 14 for q in range(29)]], 0.028, seg=7)
            rohr('chrom', [(x + (r - 0.04) * math.cos(a), r + (r - 0.04) * math.sin(a), z) for a in [q * math.pi / 14 for q in range(29)]], 0.011, seg=5)
            for i in range(8):
                a = i * math.pi / 8
                rohr('stahl', [(x + (r - 0.045) * math.cos(a), r + (r - 0.045) * math.sin(a), z), (x - (r - 0.045) * math.cos(a), r - (r - 0.045) * math.sin(a), z)], 0.003, seg=4)
            kugel('chrom', 0.035, x, r, z, seg=8, ringe=5)
    with ding('velosiped', von=(1.3, -1.2), plus=0.006):
        tret, sattel, lenk = (1.2, 0.29, z), (1.06, 0.74, z), (1.66, 0.76, z)
        for a, b in (((xa, r, z), tret), (tret, sattel), (sattel, (xa, r, z)), (tret, lenk), ((1.09, 0.68, z), lenk), (lenk, (xb, r, z)), (lenk, (1.62, 0.93, z))):
            rohr('ga_rad', [a, b], 0.019, seg=8)
        rohr('stahl', [sattel, (1.04, 0.83, z)], 0.012, seg=6)
        w.polster('h_leder', 0.93, 0.82, z - 0.065, 1.17, 0.875, z + 0.065, r=0.025, fein=2)
        rohr('chrom', [(1.62, 0.93, z - 0.23), (1.66, 0.96, z - 0.1), (1.66, 0.96, z + 0.1), (1.62, 0.93, z + 0.23)], 0.014, seg=6, rund=0.06)
        for d in (-0.24, 0.24):
            rohr('dunkel', [(1.62, 0.93, z + d * 0.82), (1.6, 0.915, z + d * 1.1)], 0.022, seg=8)
        kugel('chrom', 0.035, 1.67, 0.99, z + 0.09, sy=0.6)
        rohr('stahl', [(1.2 + 0.09 * math.cos(a), 0.29 + 0.09 * math.sin(a), z + 0.04) for a in [q * math.pi / 8 for q in range(17)]], 0.008, seg=5)
        for d, s in ((0.09, 1), (-0.09, -1)):
            rohr('stahl', [(1.2, 0.29, z + s * 0.06), (1.2 + d, 0.29 - d * 0.9, z + s * 0.06)], 0.01, seg=5)
            kiste('dunkel', 1.2 + d - 0.05, 0.29 - d * 0.9 - 0.014, z + s * 0.06 - 0.035, 1.2 + d + 0.05, 0.29 - d * 0.9 + 0.014, z + s * 0.06 + 0.035, r=0.005)
        rohr('dunkel', [(1.18, 0.29, z - 0.05), (1.02, 0.01, z - 0.2)], 0.012, seg=6)
    with ding('velosiped', von=(1.3, -1.2), frei=True, plus=0.004):                        # Körbchen vorn
        w.dreh('h_korb', [(0.09, 0.0), (0.13, 0.17), (0.115, 0.17), (0.08, 0.015), (0, 0.015)], 1.84, 0.73, z, 14)
    with ding('nasos', von=(2.4, -1.4), frei=True, plus=0.015):                            # Standluftpumpe
        x, q = 2.22, -2.55
        kiste('dunkel', x - 0.13, 0.0, q - 0.06, x + 0.13, 0.03, q + 0.06, r=0.01)
        zylinder('rot', 0.038, 0.5, x, 0.03, q, 12)
        rohr('stahl', [(x, 0.53, q), (x, 0.68, q)], 0.011, seg=6)
        rohr('dunkel', [(x - 0.14, 0.69, q), (x + 0.14, 0.69, q)], 0.022, seg=8)
        rohr('gummi', [(x, 0.08, q + 0.04), (x - 0.1, 0.04, q + 0.14), (x - 0.3, 0.02, q + 0.2), (x - 0.38, 0.18, q + 0.1)], 0.011, seg=6, rund=0.07)


def wascheimer():
    with ding('vedro', von=(4.4, -2.0)):
        x, z = 4.85, -3.15
        w.dreh('h_blau', [(0.0, 0.012), (0.13, 0.012), (0.175, 0.33), (0.185, 0.34), (0.165, 0.34), (0.155, 0.3), (0, 0.3)], x, 0, z, 20)
        rohr('stahl', [(x - 0.18, 0.31, z), (x - 0.11, 0.47, z), (x + 0.11, 0.47, z), (x + 0.18, 0.31, z)], 0.008, seg=5, rund=0.09)
        for i in range(16):
            a, q = ZUF.uniform(0, 6.3), ZUF.uniform(0, 0.11)
            kugel('weiss', ZUF.uniform(0.025, 0.05), x + q * math.cos(a), 0.305, z + q * math.sin(a), sy=0.7, seg=8, ringe=5)
    with ding('gubka', von=(4.4, -2.0), frei=True, plus=0.012):
        w.polster('gelb', 4.42, 0.005, -2.98, 4.64, 0.09, -2.84, r=0.025, fein=2)
        kiste('h_gruen', 4.425, 0.09, -2.975, 4.635, 0.108, -2.845, r=0.005)
    with ding('lyuzha', frei=True):
        for x, z, r in ((4.75, -2.9, 0.28), (4.45, -3.2, 0.2), (5.1, -2.75, 0.17)):
            zylinder('ga_nass', r, 0.002, x, 0.0005 + r * 0.004, z, 18, fase=0.0005)
    with ding('myach', von=(5.2, -0.9), frei=True):
        kugel('rot', 0.14, 5.6, 0.14, -1.2, seg=16, ringe=10)
        rohr('weiss', [(5.6 + 0.142 * math.cos(a), 0.14 + 0.142 * math.sin(a) * 0.35, -1.2 + 0.142 * math.sin(a) * 0.94) for a in [i * math.pi / 10 for i in range(21)]], 0.014, seg=5)
    with ding('kot', von=(3.5, -4.4), frei=True):                                        # Barsik auf dem Autodach
        xm, ym, zm = 3.85, 1.58, -6.4
        schlauch('h_fell', [(xm + 0.17 * math.cos(a), ym, zm + 0.13 * math.sin(a), q) for a, q in ((-0.6, 0.05), (0.2, 0.072), (1.1, 0.088), (2.0, 0.09), (2.9, 0.082), (3.6, 0.062))], seg=10)
        kugel('h_fell', 0.07, xm - 0.03, ym + 0.055, zm + 0.11, sy=0.88, seg=12, ringe=8)
        for d in (-0.035, 0.035):
            w.dreh('h_fell', [(0.024, 0), (0, 0.048)], xm - 0.03 + d, ym + 0.1, zm + 0.11, 6)
            kugel('dunkel', 0.008, xm - 0.03 + d * 0.8, ym + 0.065, zm + 0.176, seg=6, ringe=4)
        schlauch('h_fell', [(xm + 0.15, ym - 0.01, zm - 0.06, 0.032), (xm + 0.24, ym - 0.03, zm + 0.04, 0.028), (xm + 0.22, ym - 0.02, zm + 0.17, 0.018)], seg=8)


def himmel():
    zone('nebo', -0.8, 4.9, -T - 0.8, B + 0.8, 5.1, 0.6)
    zone('nebo', -0.8, 1.2, -T - 0.8, -0.6, 5.0, 0.6); zone('nebo', B + 0.6, 1.2, -T - 0.8, B + 0.8, 5.0, 0.6)
    zone('nebo', -0.6, 2.9, -T - 0.8, B + 0.6, 5.0, -T - 0.6); zone('nebo', -0.6, 1.2, 0.4, B + 0.6, 5.0, 0.6)


def licht():
    w.sonne((-0.28, -0.72, -0.62), 4.2, (1.0, 0.91, 0.76))
    for x, z, watt in ((2.1, -8.0, 34), (3.9, -5.6, 34)):
        w.flaechenlicht(x, HG - 0.14, z, 1.2, 0.24, (0, -1, 0), watt, (1.0, 0.96, 0.9))
    w.flaechenlicht(3.25, 2.0, ZG - 0.05, 4.8, 0.8, (0, -0.35, -1), 34, (0.95, 0.97, 1.0))   # Tageslicht durch das Tor
    w.flaechenlicht(3.25, HG - 0.03, -6.75, 5.0, 3.8, (0, -1, 0), 16, (1.0, 0.95, 0.88))
