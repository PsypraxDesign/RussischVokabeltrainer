"""Baukörper des Klassenzimmers: Dielenboden, Wände mit Ölfarbensockel, Decke mit Gesims, Kugellampen, drei Westfenster mit Heizkörpern,
Gardinen und Topfpflanzen, Wandtafel mit Seitentafeln und Alphabetleiste, Uhr, Klingel, Landkarte, Porträts, Tür und alles an den Wänden.
Lagen: LIESMICH.md (x Ost, y hoch, z Süd; Norden = Tafelwand). Möbel und Schulsachen baut t_schulmoebel."""
import math
import random

import bmesh
from mathutils import Vector

from kit import blatt, gruppe, schild, uv
from werkstatt import dreh, fertig, kiste, kugel, rohr, vorhang

X1, X2, Z1, Z2, H = -4.6, 4.6, -3.8, 3.8, 3.3
SOCKEL = 1.1                                          # Oberkante des Ölfarbensockels
FENSTER = (-2.2, 0.0, 2.2)                            # Mitten an der Westwand
FB, FY1, FY2, LAIB = 1.7, 0.95, 2.75, 0.2             # Breite, Unter-/Oberkante, Laibungstiefe
TUER = (1.95, 2.95, 2.15)                             # Ostwand: z1, z2, Höhe
TZ = -3.74                                            # Schreibfläche der Tafel (die App legt ihr Bild auf −3,735)
BLICK = {'N': 'S', 'S': 'N', 'O': 'W', 'W': 'O'}      # Wand → von welcher Seite man das Schild sieht


# ------------------------------------------------------------------ Helfer
def viereck(mat, ecken, nach):
    """Ein Viereck, Vorderseite in Richtung `nach`."""
    bm = bmesh.new()
    f = bm.faces.new([bm.verts.new(p) for p in ecken])
    f.normal_update()
    if f.normal.dot(Vector(nach)) < 0:
        f.normal_flip()
    return fertig(bm, mat)


def wandpunkt(wand, a, y, d):
    """a = Lage entlang der Wand (x bei N/S, z bei O/W), d = Abstand von der Wandfläche in den Raum."""
    return {'N': (a, y, Z1 + d), 'S': (a, y, Z2 - d), 'W': (X1 + d, y, a), 'O': (X2 - d, y, a)}[wand]


def wandflaeche(mat, wand, a1, a2, y1, y2, d=0.0):
    nach = {'N': (0, 0, 1), 'S': (0, 0, -1), 'W': (1, 0, 0), 'O': (-1, 0, 0)}[wand]
    return viereck(mat, [wandpunkt(wand, a, y, d) for a, y in ((a1, y1), (a2, y1), (a2, y2), (a1, y2))], nach)


def auf(mat, wand, a1, a2, y1, y2, t1, t2, r=0.0):
    """Quader an der Wand, von t1 bis t2 in den Raum."""
    return kiste(mat, *wandpunkt(wand, a1, y1, t1), *wandpunkt(wand, a2, y2, t2), r=r)


def rahmen(mat, wand, a, y, b, h, rand=0.035, tief=0.024, r=0.006):
    """Vier Leisten um ein Feld (Mitte a/y, Innenmaß b × h)."""
    l, rr, u, o = a - b / 2, a + b / 2, y - h / 2, y + h / 2
    for q in ((l - rand, rr + rand, o, o + rand), (l - rand, rr + rand, u - rand, u), (l - rand, l, u, o), (rr, rr + rand, u, o)):
        auf(mat, wand, *q, -0.004, tief, r=r)


def gerahmt(feld, wand, a, y, b, h, mat='k_holz', rand=0.035):
    x, yy, z = wandpunkt(wand, a, y, 0.01)
    schild(feld, x, yy, z, b, h, BLICK[wand])
    rahmen(mat, wand, a, y, b, h, rand)


def zettel(feld, wand, a, y, b, h, schief=0.0, pin='k_rot'):
    """Kinderbild: Blatt mit Reißzwecke, etwas schief."""
    mitte = wandpunkt(wand, a, y, 0.0)
    x, yy, z = wandpunkt(wand, a, y, 0.007)
    with gruppe(mitte, schief, 'z' if wand in 'NS' else 'x'):
        schild(feld, x, yy, z, b, h, BLICK[wand])
        kugel(pin, 0.013, *wandpunkt(wand, a, y + h / 2 - 0.025, 0.012), seg=6, ringe=4)


def scheibe(mat, x, y, profil, seg=28):
    """Drehkörper um eine nach Süden zeigende Achse (Uhr, Klingel): profil = [(Radius, z) …] von außen nach innen."""
    bm = bmesh.new()
    ringe = []
    for r, z in profil:
        if r < 1e-5:
            ringe.append([bm.verts.new((x, y, z))])
        else:
            ringe.append([bm.verts.new((x + r * math.cos(2 * math.pi * i / seg), y + r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
    for a, b in zip(ringe, ringe[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            e = list(dict.fromkeys([a[i % len(a)], a[j % len(a)], b[j % len(b)], b[i % len(b)]]))
            if len(e) > 2:
                bm.faces.new(e)
    bm.normal_update()
    if sum(f.normal.z * f.calc_area() for f in bm.faces) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return fertig(bm, mat, scharf=50)


# ------------------------------------------------------------------ Boden, Wände, Decke
def dielen():
    """Dielen Richtung Tafel, zwei Töne, versetzte Stöße; jede mit eigener Maserung."""
    zufall = random.Random(3)
    n = 50
    breit = (X2 - X1) / n
    kk = 0.9
    for i in range(n):
        x1, x2 = X1 + i * breit, X1 + (i + 1) * breit
        z = Z1
        lang = 0.4 + zufall.random() * 1.6
        while z < Z2 - 1e-6:
            z2 = min(Z2, z + lang)
            if Z2 - z2 < 0.3:
                z2 = Z2
            vu, vv = zufall.random() * 5, zufall.random() * 5
            bm = bmesh.new()
            lage = bm.loops.layers.uv.new('bild')
            f = bm.faces.new([bm.verts.new(p) for p in ((x1, 0, z2), (x2, 0, z2), (x2, 0, z), (x1, 0, z))])
            for l in f.loops:
                l[lage].uv = (l.vert.co.z / kk + vu, l.vert.co.x / kk + vv)
            fertig(bm, 'k_boden_d' if zufall.random() < 0.3 else 'k_boden', uv='fertig')
            z, lang = z2, 1.3 + zufall.random() * 1.1


def sockelwand(wand, a1, a2, y1=0.0, y2=H):
    if y1 < SOCKEL:
        wandflaeche('k_sockel', wand, a1, a2, y1, min(y2, SOCKEL))
    if y2 > SOCKEL:
        wandflaeche('k_wand', wand, a1, a2, max(y1, SOCKEL), y2)


def waende():
    sockelwand('N', X1, X2)
    sockelwand('S', X1, X2)
    sockelwand('O', Z1, Z2)
    # Westwand mit den drei Öffnungen
    sockelwand('W', Z1, Z2, 0.0, FY1)
    sockelwand('W', Z1, Z2, FY2, H)
    a = Z1
    for m in FENSTER:
        sockelwand('W', a, m - FB / 2, FY1, FY2)
        a = m + FB / 2
    sockelwand('W', a, Z2, FY1, FY2)


def leisten():
    """Fußleiste und weiße Abschlussleiste des Sockels, an Fenstern, Tür und Tafel unterbrochen. O/W enden vor N/S."""
    d = 0.022
    for wand, stuecke in (('N', ((X1, X2),)), ('S', ((X1, X2),)), ('W', ((Z1 + d, Z2 - d),)),
                          ('O', ((Z1 + d, TUER[0] - 0.08), (TUER[1] + 0.08, Z2 - d)))):
        for a, b in stuecke:
            auf('k_holz_d', wand, a, b, 0.0, 0.08, -0.004, d - 0.004, r=0.004)
    y1, y2 = SOCKEL - 0.018, SOCKEL + 0.018
    fenster = [(m - FB / 2 - 0.02, m + FB / 2 + 0.02) for m in FENSTER]
    west, a = [], Z1 + d
    for f1, f2 in fenster:
        west.append((a, f1)); a = f2
    west.append((a, Z2 - d))
    for wand, stuecke in (('N', ((X1, -2.22), (2.72, X2))), ('S', ((X1, X2),)), ('W', west),
                          ('O', ((Z1 + d, TUER[0] - 0.08), (TUER[1] + 0.08, Z2 - d)))):
        for a, b in stuecke:
            auf('k_leiste', wand, a, b, y1, y2, -0.004, d, r=0.006)


def decke():
    viereck('k_decke', [(X1, H, Z1), (X2, H, Z1), (X2, H, Z2), (X1, H, Z2)], (0, -1, 0))
    for y1, y2, t in ((H - 0.045, H + 0.004, 0.11), (H - 0.09, H - 0.045, 0.06), (H - 0.13, H - 0.112, 0.022)):
        for w in 'NS':
            auf('k_leiste', w, X1, X2, y1, y2, -0.004, t)
        for w in 'OW':
            auf('k_leiste', w, Z1 + t, Z2 - t, y1, y2, -0.004, t)


def lampen():
    for x in (-2.7, 0.0, 2.7):
        for z in (-1.5, 1.7):
            dreh('k_leiste', [(0.075, -0.03), (0.13, -0.012), (0.14, 0.002)], x, H, z, 12)
            rohr('k_eisen', [(x, 2.9, z), (x, H - 0.02, z)], 0.01, seg=5)
            dreh('k_holz_d', [(0.078, 0.128), (0.066, 0.152), (0.02, 0.165), (0.016, 0.2)], x, 2.75, z, 10)
            kugel('k_kugel', 0.15, x, 2.75, z, seg=14, ringe=9)


# ------------------------------------------------------------------ Fenster West
def fenster():
    xa, xi = X1 - LAIB, X1
    for m in FENSTER:
        a, b = m - FB / 2, m + FB / 2
        viereck('k_leiste', [(xa, FY2, a), (xi, FY2, a), (xi, FY2, b), (xa, FY2, b)], (0, -1, 0))
        viereck('k_leiste', [(xa, FY1, a), (xi, FY1, a), (xi, FY2, a), (xa, FY2, a)], (0, 0, 1))
        viereck('k_leiste', [(xa, FY1, b), (xi, FY1, b), (xi, FY2, b), (xa, FY2, b)], (0, 0, -1))
        # Stock, Mittelpfosten, Kämpfer
        def holz(z1, z2, y1, y2, t1=0.0, t2=0.06):
            kiste('k_leiste', xa + t1, y1, z1, xa + t2, y2, z2, r=0)
        holz(a, a + 0.06, FY1, FY2); holz(b - 0.06, b, FY1, FY2)
        holz(a + 0.06, b - 0.06, FY1, FY1 + 0.06); holz(a + 0.06, b - 0.06, FY2 - 0.06, FY2)
        holz(m - 0.035, m + 0.035, FY1 + 0.06, FY2 - 0.06, 0.0, 0.07)
        for s1, s2 in ((a + 0.06, m - 0.035), (m + 0.035, b - 0.06)):
            holz(s1, s2, 2.25, 2.31, 0.0, 0.055)
            for y1, y2 in ((FY1 + 0.06, 2.25), (2.31, FY2 - 0.06)):            # Flügelrahmen
                holz(s1, s1 + 0.035, y1, y2, 0.01, 0.045); holz(s2 - 0.035, s2, y1, y2, 0.01, 0.045)
                holz(s1 + 0.035, s2 - 0.035, y1, y1 + 0.035, 0.01, 0.045); holz(s1 + 0.035, s2 - 0.035, y2 - 0.035, y2, 0.01, 0.045)
        kiste('k_eisen', xa + 0.07, 1.62, m - 0.014, xa + 0.095, 1.66, m + 0.014, r=0)
        kiste('k_eisen', xa + 0.095, 1.53, m - 0.011, xa + 0.11, 1.65, m + 0.011, r=0)
        # Fensterbank
        kiste('k_leiste', xa, FY1 - 0.04, a - 0.05, xi + 0.17, FY1, b + 0.05, r=0.01)


def heizkoerper():
    for m in FENSTER:
        for i in range(13):
            z = m - 0.63 + i * 0.1
            kiste('k_eisen', X1 + 0.045, 0.2, z, X1 + 0.135, 0.76, z + 0.065, r=0.016)
        for y in (0.25, 0.7):
            rohr('k_eisen', [(X1 + 0.09, y, m - 0.66), (X1 + 0.09, y, m + 0.66)], 0.022, seg=6)
        rohr('k_eisen', [(X1 + 0.09, 0.25, m + 0.65), (X1 + 0.09, 0.25, m + 0.75), (X1 + 0.09, 0.0, m + 0.75)], 0.016, seg=6, rund=0.04)


def gardinen():
    y1, y2, x = 0.985, 2.86, X1 + 0.1
    for m in FENSTER:
        a, b = m - FB / 2, m + FB / 2
        rohr('k_holz_d', [(x, y2 + 0.015, a - 0.17), (x, y2 + 0.015, b + 0.17)], 0.014, seg=6)
        for z in (a - 0.17, b + 0.17):
            kugel('k_holz_d', 0.028, x, y2 + 0.015, z, seg=8, ringe=5)
            kiste('k_holz_d', X1 - 0.004, y2, z + (0.03 if z < m else -0.05), x, y2 + 0.02, z + (0.05 if z < m else -0.03), r=0)
        for z1, z2, zu in ((a - 0.13, a + 0.24, -1), (b - 0.24, b + 0.13, 1)):
            vorhang('k_stoff', z1, z2, y1, y2, x, tiefe=0.05, falten=2, gerafft=0.45, zu=zu, ebene='z')
            yb = y1 + 0.38 * (y2 - y1)
            za, zb = (z1 - 0.008, z1 + 0.225) if zu < 0 else (z2 - 0.225, z2 + 0.008)
            kiste('k_rot', x - 0.035, yb - 0.022, za, x + 0.04, yb + 0.022, zb, r=0.008)


def topfpflanze(x, y, z, art, zufall, gross=1.0):
    """Tontopf mit Untersetzer; art 0 = Geranie (rot), 1 = Grünpflanze, 2 = gelbe Blüten. Blätter bleiben zum Raum hin kurz."""
    g = gross
    dreh('k_ton', [(0.062 * g, 0), (0.07 * g, 0.012 * g)], x, y, z, 10)
    dreh('k_ton', [(0.045 * g, 0.012 * g), (0.066 * g, 0.11 * g), (0.076 * g, 0.112 * g), (0.076 * g, 0.135 * g), (0.064 * g, 0.135 * g)], x, y, z, 12, offen=True)
    dreh('k_holz_d', [(0.065 * g, 0.122 * g), (0.0, 0.128 * g)], x, y, z, 12, offen=True)
    n = 18 if art == 1 else 14
    for i in range(n):
        t = i / n
        w = i * 137.5 + zufall.random() * 25
        lang = (0.1 + 0.07 * (1 - t) + zufall.random() * 0.03) * g
        hebung = (0.5 + 1.7 * t) if art == 1 else (0.3 + 1.1 * t)
        blatt(x, y + (0.125 + 0.09 * t) * g, z, w, lang, (0.045 if art == 1 else 0.075) * g, hebung, 0.75 if art == 1 else 0.45, mat='k_gruen', teile=3)
    if art != 1:
        for i in range(3):
            w = i * 2.2 + zufall.random()
            r = (0.025 + 0.025 * zufall.random()) * g
            bx, bz, by = x + r * math.sin(w), z + r * math.cos(w), y + (0.27 + zufall.random() * 0.06) * g
            rohr('k_gruen', [(x, y + 0.13 * g, z), (bx, by, bz)], 0.0035, seg=4)
            for dx, dz in ((0, 0), (0.019, 0.008), (-0.012, -0.016)):
                kugel('k_rot' if art == 0 else 'k_gelb', 0.016 * g, bx + dx * g, by + 0.008, bz + dz * g, sy=0.75, seg=6, ringe=3)


def pflanzen():
    zufall = random.Random(17)
    for i, m in enumerate(FENSTER):
        topfpflanze(X1 - 0.03, FY1, m - 0.36, (0, 2, 1)[i], zufall)
        topfpflanze(X1 - 0.03, FY1, m + 0.38, (1, 0, 0)[i], zufall, 0.85)
    # große Pflanze in der Nordwestecke
    x, z = -4.2, -3.4
    dreh('k_ton', [(0.15, 0), (0.17, 0.02), (0.22, 0.36), (0.245, 0.37), (0.245, 0.43), (0.21, 0.43)], x, 0, z, 14, offen=True)
    dreh('k_holz_d', [(0.215, 0.39), (0.0, 0.405)], x, 0, z, 14, offen=True)
    rohr('k_holz_d', [(x, 0.38, z), (x + 0.02, 0.75, z - 0.01), (x, 1.08, z)], 0.02, seg=6)
    for i in range(40):
        t = i / 39
        blatt(x, 0.6 + 0.62 * t, z, i * 137.5 + zufall.random() * 20, 0.34 - 0.12 * t + zufall.random() * 0.05, 0.14 - 0.04 * t, 0.5 + 1.0 * t, 0.75, mat='k_gruen', teile=3)


# ------------------------------------------------------------------ Tafelwand
def tafel():
    y1, y2 = 0.88, 2.4775
    viereck('k_tafel', [(-1.17, y1, TZ), (1.67, y1, TZ), (1.67, y2, TZ), (-1.17, y2, TZ)], (0, 0, 1))
    schild('tafel_links', -1.695, (y1 + y2) / 2, TZ, 0.95, y2 - y1, 'S')
    schild('tafel_rechts', 2.195, (y1 + y2) / 2, TZ, 0.95, y2 - y1, 'S')

    def leiste(x1, x2, ya, yb, vor=-3.71):
        kiste('k_holz_d', x1, ya, Z1 - 0.004, x2, yb, vor, r=0.007)
    for x in (-2.22, -1.22, 1.67, 2.67):
        leiste(x, x + 0.05, y1, y2, -3.708)
    leiste(-2.22, 2.72, y2, y2 + 0.05)
    leiste(-2.22, 2.72, 0.84, y1)
    # Kreideleiste mit vorderem Falz und kleinen Stützen
    kiste('k_holz', -2.22, 0.805, Z1 - 0.004, 2.72, 0.84, -3.6, r=0.006)
    kiste('k_holz', -2.22, 0.838, -3.612, 2.72, 0.85, -3.598, r=0)
    for x in (-2.05, -0.55, 1.0, 2.55):
        kiste('k_holz_d', x - 0.02, 0.74, Z1 - 0.004, x + 0.02, 0.806, -3.68, r=0.004)


def kreide_und_schwamm():
    for x, z, l, dr, mat in ((-0.89, -3.66, 0.085, 6, 'k_leiste'), (-0.79, -3.64, 0.07, -14, 'k_gelb'), (-0.71, -3.675, 0.08, 3, 'k_leiste'),
                             (-0.62, -3.645, 0.075, 20, 'k_rot'), (-0.54, -3.67, 0.06, -8, 'k_blau'), (-0.78, -3.695, 0.05, 2, 'k_leiste')):
        with gruppe((x, 0.849, z), dr):
            rohr(mat, [(x - l / 2, 0.849, z), (x + l / 2, 0.849, z)], 0.009, seg=8)
    kiste('k_gelb', 1.12, 0.84, -3.7, 1.28, 0.89, -3.62, r=0.014)
    kiste('k_gruen', 1.122, 0.89, -3.698, 1.278, 0.908, -3.622, r=0.006)


def tafelleuchte():
    kiste('k_eisen', -1.15, 2.632, -3.37, 1.65, 2.675, -3.28, r=0.018)
    for x in (-0.85, 1.35):
        rohr('k_eisen', [(x, 2.66, Z1), (x, 2.66, -3.36)], 0.012, seg=6)
        kiste('k_eisen', x - 0.04, 2.62, Z1 - 0.004, x + 0.04, 2.7, Z1 + 0.014, r=0)
    viereck('k_kugel', [(-1.1, 2.628, -3.35), (1.6, 2.628, -3.35), (1.6, 2.628, -3.29), (-1.1, 2.628, -3.29)], (0, -1, 0))


def alphabet():
    """Die drei Zeilen des Feldes nebeneinander als eine lange Leiste über der Tafel."""
    x0, breit, y1, y2, z = -2.17, 4.84 / 3, 2.93, 2.93 + 4.84 / 3 * 100 / 816, Z1 + 0.012
    for i in range(3):
        a, b = x0 + i * breit, x0 + (i + 1) * breit
        va, vb = (2 - i) / 3, (3 - i) / 3
        bm = bmesh.new()
        lage = bm.loops.layers.uv.new('bild')
        f = bm.faces.new([bm.verts.new(p) for p in ((a, y1, z), (b, y1, z), (b, y2, z), (a, y2, z))])
        for l, (u, v) in zip(f.loops, ((0, va), (1, va), (1, vb), (0, vb))):
            l[lage].uv = uv('alphabet', u, v)
        fertig(bm, 'k_bilder', uv='fertig')
    for ya, yb in ((y1 - 0.022, y1), (y2, y2 + 0.022)):
        auf('k_holz', 'N', x0 - 0.022, x0 + 3 * breit + 0.022, ya, yb, -0.004, 0.022, r=0.004)
    for x in (x0 - 0.022, x0 + 3 * breit):
        auf('k_holz', 'N', x, x + 0.022, y1, y2, -0.004, 0.022, r=0.004)


def uhr():
    x, y = 3.15, 2.65
    scheibe('k_holz_d', x, y, [(0.2, Z1 - 0.003), (0.2, -3.735), (0.188, -3.716), (0.175, -3.716), (0.166, -3.73), (0.166, -3.748)])
    scheibe('k_decke', x, y, [(0.17, -3.745), (0.0, -3.745)])


def klingel():
    x, y = 3.85, 2.55
    scheibe('k_eisen', x, y, [(0.075, Z1 - 0.003), (0.075, -3.768), (0.0, -3.768)], 20)
    scheibe('k_rot', x, y, [(0.11, -3.766), (0.11, -3.75), (0.098, -3.728), (0.07, -3.712), (0.034, -3.704), (0.0, -3.702)], 24)
    scheibe('k_eisen', x, y, [(0.024, -3.705), (0.018, -3.69), (0.0, -3.687)], 10)
    # Klöppel im Gehäuse darunter, Kabel zur Decke
    kiste('k_holz_d', x - 0.045, 2.36, Z1 - 0.004, x + 0.045, 2.43, -3.755, r=0.01)
    rohr('k_eisen', [(x + 0.02, 2.42, -3.762), (x + 0.07, 2.45, -3.762)], 0.006, seg=5)
    kugel('k_eisen', 0.017, x + 0.078, 2.458, -3.758, seg=8, ringe=5)
    rohr('k_eisen', [(x, 2.655, -3.793), (x, H - 0.1, -3.793)], 0.007, seg=4)


# ------------------------------------------------------------------ Ostwand
def landkarte():
    z, y, b, h = -1.9, 1.95, 1.95, 1.27
    schild('karte', X2 - 0.012, y, z, b, h, 'W')
    for yy in (y + h / 2 + 0.012, y - h / 2 - 0.012):
        rohr('k_holz_d', [(X2 - 0.024, yy, z - b / 2 - 0.04), (X2 - 0.024, yy, z + b / 2 + 0.04)], 0.022, seg=8)
        for s in (-1, 1):
            kugel('k_holz_d', 0.032, X2 - 0.034, yy, z + s * (b / 2 + 0.055), seg=8, ringe=6)
    oben = y + h / 2 + 0.03
    for s in (-1, 1):
        rohr('k_eisen', [(X2 - 0.02, oben, z + s * 0.6), (X2 - 0.012, 2.84, z)], 0.0045, seg=4)
    kugel('k_holz_d', 0.02, X2 - 0.018, 2.845, z, seg=8, ringe=5)


def portraets():
    for feld, z in (('pushkin', -0.53), ('tolstoi', -0.03), ('gagarin', 0.47)):
        gerahmt(feld, 'O', z, 2.14, 0.36, 0.456)


def aushaenge():
    gerahmt('regeln', 'O', -0.03, 1.52, 0.72, 0.491, 'k_holz', 0.028)
    gerahmt('stundenplan', 'O', 1.39, 1.66, 0.6, 0.5, 'k_holz', 0.028)
    zettel('kinderbild4', 'O', 3.38, 1.62, 0.46, 0.297, 3, 'k_blau')


def tuer():
    a, b, t = TUER
    oben = 2.55
    # Zarge: zwei Pfosten bis über das Oberlicht, Sturz und Kopfleiste
    for z1, z2 in ((a - 0.08, a), (b, b + 0.08)):
        auf('k_leiste', 'O', z1, z2, 0.0, oben, -0.004, 0.055, r=0.008)
    auf('k_leiste', 'O', a, b, t, t + 0.06, -0.004, 0.05, r=0.008)
    auf('k_leiste', 'O', a - 0.11, b + 0.11, oben, oben + 0.07, -0.004, 0.07, r=0.01)
    # Oberlicht mit Sprossen
    wandflaeche('k_eisen', 'O', a, b, t + 0.06, oben, 0.012)
    for z in (a + (b - a) / 3, a + 2 * (b - a) / 3):
        auf('k_leiste', 'O', z - 0.015, z + 0.015, t + 0.06, oben, 0.0, 0.032)
    # Blatt mit drei Füllungen
    auf('k_holz', 'O', a + 0.004, b - 0.004, 0.006, t - 0.003, -0.004, 0.024)
    for y1, y2 in ((0.16, 0.72), (0.86, 1.25), (1.39, 1.99)):
        auf('k_holz_d', 'O', a + 0.13, b - 0.13, y1, y2, 0.022, 0.032, r=0.004)
        auf('k_holz', 'O', a + 0.165, b - 0.165, y1 + 0.035, y2 - 0.035, 0.03, 0.042, r=0.008)
    # Klinke (Bandseite Süden, Griff Nordseite)
    z, y = a + 0.075, 1.05
    auf('k_eisen', 'O', z - 0.022, z + 0.022, y - 0.09, y + 0.06, 0.022, 0.03, r=0.006)
    rohr('k_eisen', [(X2 - 0.028, y + 0.02, z), (X2 - 0.075, y + 0.02, z), (X2 - 0.075, y + 0.02, z + 0.11)], 0.011, seg=6, rund=0.02)
    for yy in (0.3, 1.1, 1.85):
        auf('k_eisen', 'O', b - 0.016, b + 0.004, yy - 0.05, yy + 0.05, 0.022, 0.062)
    # Lichtschalter
    auf('k_eisen', 'O', a - 0.2, a - 0.12, 1.3, 1.38, -0.004, 0.014, r=0.004)


# ------------------------------------------------------------------ Nord links, Südwand
def kinderwerk():
    zettel('kinderbild1', 'N', -3.86, 1.78, 0.62, 0.394, 2, 'k_blau')
    zettel('kinderbild2', 'N', -3.0, 1.66, 0.62, 0.394, -3, 'k_rot')
    zettel('kinderbild3', 'N', -3.78, 2.34, 0.52, 0.336, -3, 'k_gelb')
    zettel('kinderbild4', 'N', -3.08, 2.24, 0.52, 0.336, 4, 'k_gruen')
    zettel('kalender', 'N', 3.5, 1.68, 0.36, 0.45, 0, 'k_rot')
    # Süden: Wandzeitung, daneben und darüber Kinderbilder, über der Garderobe die Zahlenreihe
    gerahmt('wandzeitung', 'S', 1.7, 1.625, 1.18, 0.811, 'k_holz', 0.035)
    for feld, x, y, schief, pin in (('kinderbild2', 2.74, 1.85, 3, 'k_gelb'), ('kinderbild3', 3.43, 1.76, -4, 'k_rot'), ('kinderbild1', 4.13, 1.87, 2, 'k_gruen'),
                                    ('kinderbild4', 2.78, 1.38, -2, 'k_blau'), ('kinderbild1', 3.5, 1.33, 3, 'k_rot'), ('kinderbild2', 4.19, 1.42, -3, 'k_blau'),
                                    ('kinderbild3', 1.38, 2.38, 3, 'k_blau'), ('kinderbild2', 2.06, 2.34, -3, 'k_rot'),
                                    ('kinderbild4', -3.84, 2.72, -3, 'k_gelb'), ('kinderbild2', -3.02, 2.76, 2, 'k_blau')):
        gr = (0.56, 0.356) if feld in ('kinderbild1', 'kinderbild2') else (0.52, 0.336)
        zettel(feld, 'S', x, y, *gr, schief, pin)
    gerahmt('zahlen', 'S', -0.6, 2.73, 2.2, 2.2 * 220 / 816, 'k_holz', 0.025)


def bau():
    dielen(); waende(); leisten(); decke(); lampen()
    fenster(); heizkoerper(); gardinen(); pflanzen()
    tafel(); kreide_und_schwamm(); tafelleuchte(); alphabet(); uhr(); klingel()
    landkarte(); portraets(); aushaenge(); tuer(); kinderwerk()
