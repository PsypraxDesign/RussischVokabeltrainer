"""Foyer der Universität: Boden, Wände, Decke, Säulen, Treppenhaus, Aufzüge, Türen, Fenster, Leuchter (Lagen: LIESMICH.md)."""
import math

import bmesh

from kit import bild, schild
from werkstatt import dreh, fertig, flaeche, kiste, kugel, rohr, wand_x, wand_z, zylinder

X, Z, H = 7.0, 5.0, 5.2
SAEULEN = [(x, z) for x in (-2.75, 2.75) for z in (-3.4, -0.4, 3.0)]
LEUCHTER = [(0, -2.2), (0, 1.6)]
STUFEN, TIEF, HOCH = 12, 0.3, 0.15          # Treppe nach Norden ab z −5,0
TX = 2.2                                    # halbe Breite des Treppenhauses
PODEST = -5.0 - STUFEN * TIEF               # −8,6
HINTEN = -10.4


def bau():
    huelle(); decke(); [saeule(x, z) for x, z in SAEULEN]
    treppe(); aufzuege(); hoersaaltuer(); fenster(); eingang(); garderobe_raum()
    for x, z in LEUCHTER:
        leuchter(x, z)
    schilder()


def huelle():
    flaeche('u_boden', -X, -Z, X, Z, 0)
    for x1, z1, x2, z2 in ((-6.6, -4.6, 6.6, -4.35), (-6.6, 4.35, 6.6, 4.6), (-6.6, -4.35, -6.35, 4.35), (6.35, -4.35, 6.6, 4.35), (-2.2, -2.75, 2.2, -2.6), (-2.2, 2.0, 2.2, 2.15), (-2.2, -2.6, -2.05, 2.0), (2.05, -2.6, 2.2, 2.0)):
        flaeche('u_band', x1, z1, x2, z2, 0.003)                                       # Granitbänder im Boden
    kw = dict(oben='u_wand', unten='u_sockel', hoehe=1.3, leiste='u_messing', sockel=False, h=H)
    wand_x(-Z - 0.3, -Z, -X - 0.2, X + 0.2, loecher=[(-6.25, -5.15, 0, 2.25), (-4.65, -3.55, 0, 2.25), (-TX, TX, 0, 3.7), (4.1, 5.7, 0, 2.5)], innen=1, **kw)
    wand_x(Z, Z + 0.3, -X - 0.2, X + 0.2, loecher=[(-5.5, -3.7, 0.9, 3.9), (-1.2, 1.2, 0, 2.9), (3.7, 5.5, 0.9, 3.9)], innen=-1, **kw)
    wand_z(-X - 0.25, -X, -Z, Z, loecher=[(-3.2, 1.0, 1.0, 2.75)], innen=1, **kw)
    wand_z(X, X + 0.25, -Z, Z, innen=-1, **kw)
    for s, z in ((1, -Z), (-1, Z)):                                                    # Fußleisten und Gesims
        for a, b in (((-X, -6.3), (-5.1, -4.7), (-3.5, -TX), (TX, 4.05), (5.75, X)) if s > 0 else ((-X, -1.3), (1.3, X))):
            kiste('u_band', a, 0, z - s * 0.002, b, 0.16, z + s * 0.035, r=0.006)
        kiste('u_stuck', -X, 4.62, z - s * 0.002, X, 4.74, z + s * 0.10, r=0.02)
        kiste('u_stuck', -X, 4.74, z - s * 0.002, X, 4.90, z + s * 0.22, r=0.03, seg=2)
    for s, x in ((1, -X), (-1, X)):
        kiste('u_band', x - s * 0.002, 0, -Z + 0.036, x + s * 0.035, 0.16, Z - 0.036, r=0.006)
        kiste('u_stuck', x - s * 0.002, 4.62, -Z + 0.1, x + s * 0.10, 4.738, Z - 0.1, r=0.02)
        kiste('u_stuck', x - s * 0.002, 4.742, -Z + 0.22, x + s * 0.22, 4.898, Z - 0.22, r=0.03, seg=2)


def decke():
    flaeche('u_decke', -X, -Z, X, Z, H, unten=True)
    for x in (-2.75, 2.75):                                                            # Unterzüge auf den Säulen
        kiste('u_stuck', x - 0.26, 4.72, -Z + 0.2, x + 0.26, H + 0.01, Z - 0.2, r=0.02)
    for i, z in enumerate((-3.4, -0.4, 3.0)):
        for a, b in ((-X + 0.2, -3.01), (-2.49, 2.49), (3.01, X - 0.2)):
            kiste('u_stuck', a, 4.80, z - 0.2, b, H + 0.01, z + 0.2, r=0.02)
    for x1, x2 in ((-2.49, 2.49), (-6.78, -3.01), (3.01, 6.78)):                       # Kassetten
        for z1, z2 in ((-3.2, -0.6), (-0.2, 2.8)):
            for t, y in ((0.12, 5.10), (0.24, 5.15)):
                b = 0.10
                a1, a2, c1, c2 = x1 + t, x2 - t, z1 + t, z2 - t
                kiste('u_stuck', a1, y, c1, a2, H + 0.01, c1 + b, r=0); kiste('u_stuck', a1, y, c2 - b, a2, H + 0.01, c2, r=0)
                kiste('u_stuck', a1, y, c1 + b, a1 + b, H + 0.01, c2 - b, r=0); kiste('u_stuck', a2 - b, y, c1 + b, a2, H + 0.01, c2 - b, r=0)


def saeule(x, z):
    kiste('u_band', x - 0.36, 0, z - 0.36, x + 0.36, 0.22, z + 0.36, r=0.012)
    dreh('u_messing', [(0.33, 0.22), (0.345, 0.25), (0.33, 0.29), (0.29, 0.31)], x, 0, z, 28, offen=True, scharf=60)
    dreh('u_saeule', [(0.285, 0.30), (0.29, 1.3), (0.275, 2.6), (0.25, 4.16)], x, 0, z, 28, offen=True, scharf=60)
    dreh('u_messing', [(0.25, 4.15), (0.275, 4.17), (0.275, 4.20), (0.25, 4.22)], x, 0, z, 28, offen=True, scharf=60)
    dreh('u_stuck', [(0.25, 4.22), (0.262, 4.30), (0.31, 4.46), (0.36, 4.56)], x, 0, z, 28, scharf=60)
    for i in range(8):                                                                 # Blätter am Kapitell
        a = math.pi * 2 * i / 8 + 0.39
        kugel('u_stuck', 0.075, x + 0.30 * math.sin(a), 4.42, z + 0.30 * math.cos(a), sy=1.5, seg=8, ringe=5)
    kiste('u_stuck', x - 0.37, 4.55, z - 0.37, x + 0.37, 4.725, z + 0.37, r=0.015)


def treppe():
    for i in range(STUFEN):
        z = -Z - i * TIEF
        kiste('u_stufe', -TX, 0 if i == 0 else (i - 1) * HOCH, z - TIEF - 0.02, TX, (i + 1) * HOCH, z, r=0.012)
        kiste('u_teppich', -0.95, (i + 1) * HOCH - 0.002, z - TIEF, 0.95, (i + 1) * HOCH + 0.010, z + 0.010, r=0.004)
        kiste('u_teppich', -0.95, i * HOCH + 0.012, z - 0.002, 0.95, (i + 1) * HOCH - 0.004, z + 0.009, r=0)
        rohr('u_messing', [(-1.0, i * HOCH + 0.026, z + 0.016), (1.0, i * HOCH + 0.026, z + 0.016)], 0.009, seg=6)
    y = STUFEN * HOCH
    kiste('u_stufe', -TX, y - 0.15, HINTEN, TX, y - 0.001, PODEST - 0.021, r=0)
    kiste('u_teppich', -0.95, y - 0.002, HINTEN + 0.75, 0.95, y + 0.010, PODEST - 0.001, r=0.004)
    kw = dict(oben='u_wand', unten=None, leiste=None, sockel=False)
    wand_z(-TX - 0.2, -TX, HINTEN, -Z - 0.3, innen=None, h=H + 1.2, **kw)
    wand_z(TX, TX + 0.2, HINTEN, -Z - 0.3, innen=None, h=H + 1.2, **kw)
    wand_x(HINTEN - 0.2, HINTEN, -TX - 0.2, TX + 0.2, innen=None, h=H + 1.2, **kw)
    flaeche('u_decke', -TX, HINTEN, TX, -Z - 0.3, H + 1.1, unten=True)
    # Einfassung der Öffnung
    for s in (-1, 1):
        kiste('u_saeule', s * (TX + 0.18), 0.162, -Z - 0.31, s * (TX - 0.03), 3.7, -Z + 0.07, r=0.012)
    kiste('u_saeule', -TX - 0.18, 3.67, -Z - 0.308, TX + 0.18, 3.9, -Z + 0.072, r=0.012)
    kiste('u_stuck', -TX - 0.26, 3.9, -Z - 0.01, TX + 0.26, 4.0, -Z + 0.15, r=0.02)
    # Geländer: Marmorwange mit Messinglauf
    for s in (-1, 1):
        x = s * 1.75
        for i in range(0, STUFEN, 1):
            z, yy = -Z - (i + 0.5) * TIEF, (i + 1) * HOCH
            dreh('u_messing', [(0.028, 0), (0.014, 0.03), (0.014, 0.42), (0.026, 0.48), (0.014, 0.54), (0.014, 0.84)], x, yy, z, 8, offen=True)
        rohr('u_eiche', [(x, 0.95, -Z + 0.12), (x, 1.02, -Z - 0.05), (x, 1.80 + 0.87, PODEST), (x, 1.80 + 0.90, PODEST - 0.35)], 0.034, seg=10, rund=0.1)
        zylinder('u_saeule', 0.075, 0.96, x, 0, -Z + 0.14, 16)
        kugel('u_messing', 0.085, x, 1.04, -Z + 0.14, seg=16, ringe=10)
        zylinder('u_saeule', 0.06, 0.9, x, 1.80, PODEST - 0.35, 14)
    # Nische und Gemälde hinter der Büste, Treppenhausleuchten
    kiste('u_messing', -1.72, 2.52, HINTEN - 0.002, 1.72, 4.48, HINTEN + 0.05, r=0.02)
    bild('gemaelde', (-1.6, 2.64, HINTEN + 0.054), (1.6, 2.64, HINTEN + 0.054), (1.6, 4.36, HINTEN + 0.054), (-1.6, 4.36, HINTEN + 0.054))
    for s in (-1, 1):
        wandleuchte(s * TX, 2.9, -7.2, -s)


def wandleuchte(x, y, z, s):
    rohr('u_messing', [(x, y, z), (x + s * 0.14, y, z), (x + s * 0.14, y + 0.12, z)], 0.014, seg=8, rund=0.05)
    dreh('u_messing', [(0.03, 0), (0.05, 0.03)], x + s * 0.14, y + 0.11, z, 12)
    kugel('u_kugel', 0.085, x + s * 0.14, y + 0.21, z, seg=14, ringe=8)


def aufzuege():
    for m in (-5.7, -4.1):
        for a in (m - 0.55, m + 0.45):
            kiste('u_saeule', a - (0.12 if a < m else 0), 0.0, -Z - 0.29, a + (0.10 if a < m else 0.22), 2.37, -Z + 0.05, r=0.01)
        kiste('u_saeule', m - 0.68, 2.243, -Z - 0.288, m + 0.68, 2.50, -Z + 0.052, r=0.01)
        for s in (-1, 1) if m > -5 else ():                                            # Türblätter mit Relief; die linken bewegt die App (tueren.py)
            kiste('u_messing', m + s * 0.004, 0.012, -Z - 0.16, m + s * 0.45, 2.25, -Z - 0.11, r=0.004)
            for y1, y2 in ((0.18, 0.95), (1.08, 2.08)):
                kiste('u_bronze', m + s * 0.07, y1, -Z - 0.112, m + s * 0.38, y2, -Z - 0.102, r=0.004)
        kiste('u_stahl', m - 0.45, 0.0, -Z - 0.2, m + 0.45, 0.012, -Z + 0.0, r=0)
        kiste('u_dunkel', m - 0.16, 2.29, -Z + 0.05, m + 0.16, 2.46, -Z + 0.066, r=0.006)
        schild('etage', m, 2.375, -Z + 0.069, 0.24, 0.14)
    kiste('u_messing', -4.97, 1.0, -Z - 0.002, -4.83, 1.30, -Z + 0.018, r=0.006)       # Ruftableau
    for y, mat in ((1.20, 'u_gruen_an'), (1.10, 'u_gips')):
        rohr(mat, [(-4.9, y, -Z + 0.016), (-4.9, y, -Z + 0.034)], 0.026, seg=16)


def hoersaaltuer():
    m = 4.9
    for a, b in ((m - 0.92, m - 0.78), (m + 0.78, m + 0.92)):
        kiste('u_eiche_d', a, 0, -Z - 0.28, b, 2.48, -Z + 0.06, r=0.012)
    kiste('u_eiche_d', m - 0.92, 2.46, -Z - 0.278, m + 0.92, 2.64, -Z + 0.062, r=0.012)
    kiste('u_eiche_d', m - 1.0, 2.64, -Z - 0.005, m + 1.0, 2.74, -Z + 0.13, r=0.02)
    kiste('u_eiche_d', m - 0.779, -0.03, -Z - 0.31, m + 0.779, 0.006, -Z + 0.02, r=0.004)      # Schwelle; die offenen Türflügel stehen im Hörsaal (t_hoersaal.py)


def fenster():
    for m in (-4.6, 4.6):
        a, b = m - 0.9, m + 0.9
        kiste('u_himmel', a - 0.9, 0.3, Z + 0.42, b + 0.9, 4.6, Z + 0.44, r=0)
        for x1, x2 in ((a, a + 0.08), (m - 0.035, m + 0.035), (b - 0.08, b)):
            kiste('u_stuck', x1, 0.91, Z + 0.12, x2, 3.89, Z + 0.2, r=0.008)
        for y1, y2 in ((0.9, 0.99), (2.85, 2.92), (3.82, 3.9)):
            kiste('u_stuck', a + 0.079, y1, Z + 0.125, b - 0.079, y2, Z + 0.195, r=0.008)
        kiste('u_stufe', a - 0.08, 0.84, Z - 0.16, b + 0.08, 0.906, Z + 0.13, r=0.014, seg=2)      # Fensterbank
        for i in range(11):                                                            # Heizkörper
            x = m - 0.70 + i * 0.14
            kiste('u_eisen', x - 0.052, 0.16, Z - 0.145, x + 0.052, 0.74, Z - 0.05, r=0.03, seg=2)
        rohr('u_eisen', [(m - 0.8, 0.22, Z - 0.09), (m + 0.8, 0.22, Z - 0.09)], 0.02, seg=8)


def eingang():
    kiste('u_himmel', -2.4, 0.0, Z + 0.62, 2.4, 3.6, Z + 0.64, r=0)
    for a, b in ((-1.2, -1.08), (1.08, 1.2)):
        kiste('u_eiche_d', a, 0, Z - 0.05, b, 2.9, Z + 0.28, r=0.012)
    kiste('u_eiche_d', -1.194, 2.32, Z - 0.046, 1.194, 2.44, Z + 0.278, r=0.012)
    kiste('u_eiche_d', -1.206, 2.80, Z - 0.054, 1.206, 2.906, Z + 0.276, r=0.012)
    for x in (-0.4, 0.4):
        kiste('u_eiche_d', x - 0.025, 2.44, Z + 0.10, x + 0.025, 2.8, Z + 0.16, r=0.004)
    for s in (-1, 1):
        for x1, x2 in ((0.006, 0.12), (0.96, 1.08)):
            kiste('u_eiche', s * x1, 0.01, Z + 0.10, s * x2, 2.32, Z + 0.16, r=0.006)
        for y1, y2 in ((0.01, 0.62), (2.2, 2.32), (1.28, 1.36)):
            kiste('u_eiche', s * 0.119, y1, Z + 0.103, s * 0.961, y2, Z + 0.157, r=0.004)
        kiste('u_eiche_d', s * 0.2, 0.12, Z + 0.088, s * 0.88, 0.52, Z + 0.106, r=0.01)
        rohr('u_messing', [(s * 0.07, 0.95, Z + 0.10), (s * 0.07, 0.95, Z + 0.04), (s * 0.07, 1.35, Z + 0.04), (s * 0.07, 1.35, Z + 0.10)], 0.014, seg=8, rund=0.03)
    flaeche('u_dunkel', -1.1, 3.95, 1.1, 4.85, 0.012)                                  # Schmutzfangmatte


def garderobe_raum():
    x1, x2, z1, z2 = -9.6, -X - 0.25, -3.6, 1.4
    flaeche('u_eiche', x1, z1, x2, z2, 0.0)
    flaeche('u_decke', x1, z1, x2, z2, 3.0, unten=True)
    kiste('u_wand', x1 - 0.1, 0, z1, x1, 3.0, z2, r=0); kiste('u_wand', x1, 0, z1 - 0.1, x2, 3.0, z1, r=0); kiste('u_wand', x1, 0, z2, x2, 3.0, z2 + 0.1, r=0)
    kiste('u_eiche', -7.42, 1.0, -3.3, -6.62, 1.06, 1.1, r=0.02, seg=2)               # Tresen
    kiste('u_eiche_d', -6.998, 0.162, -3.2, -6.72, 1.0, 1.0, r=0.006)
    for i in range(6):
        a = -3.1 + i * 0.68
        kiste('u_eiche', -6.722, 0.28, a + 0.05, -6.700, 0.90, a + 0.63, r=0.010)
    for a, b in ((-3.32, -3.17), (0.97, 1.12)):
        kiste('u_eiche_d', -7.26, 1.061, a, -6.95, 2.87, b, r=0.010)
    kiste('u_eiche_d', -7.27, 2.72, -3.33, -6.94, 2.90, 1.13, r=0.010)


def leuchter(x, z):
    rohr('u_messing', [(x, 3.75, z), (x, H, z)], 0.02, seg=8)
    dreh('u_messing', [(0.0, 0.0), (0.05, 0.03), (0.12, 0.14), (0.05, 0.26), (0.035, 0.42), (0.09, 0.5), (0.03, 0.6)], x, 3.32, z, 18, scharf=60)
    dreh('u_messing', [(0.03, 0), (0.17, 0.05), (0.18, 0.06)], x, H - 0.075, z, 20)
    for r, y, n in ((0.72, 3.55, 10), (0.40, 3.86, 6)):
        ring = [(x + r * math.sin(math.pi * 2 * i / 30), y, z + r * math.cos(math.pi * 2 * i / 30)) for i in range(31)]
        rohr('u_messing', ring, 0.016, seg=6)
        for i in range(n):
            a = math.pi * 2 * i / n
            px, pz = x + r * math.sin(a), z + r * math.cos(a)
            rohr('u_messing', [(x + 0.03 * math.sin(a), y - 0.03, z + 0.03 * math.cos(a)), (px, y, pz)], 0.009, seg=5)
            dreh('u_messing', [(0.012, -0.02), (0.045, 0.02), (0.05, 0.035)], px, y, pz, 10)
            kugel('u_kugel', 0.078, px, y + 0.105, pz, seg=12, ringe=7)


def schilder():
    def tafel(feld, x, y, z, b, h, blick):
        d = 0.012
        if blick == 'S':
            kiste('u_bronze', x - b / 2 - 0.02, y - h / 2 - 0.02, z, x + b / 2 + 0.02, y + h / 2 + 0.02, z + d, r=0.004); schild(feld, x, y, z + d + 0.003, b, h, blick)
        elif blick == 'N':
            kiste('u_bronze', x - b / 2 - 0.02, y - h / 2 - 0.02, z - d, x + b / 2 + 0.02, y + h / 2 + 0.02, z, r=0.004); schild(feld, x, y, z - d - 0.003, b, h, blick)
        else:
            kiste('u_bronze', x, y - h / 2 - 0.02, z - b / 2 - 0.02, x + d, y + h / 2 + 0.02, z + b / 2 + 0.02, r=0.004); schild(feld, x + d + 0.003, y, z, b, h, blick)
    tafel('s_lift', -4.9, 2.86, -Z, 1.0, 0.316, 'S')
    tafel('s_auditoriya', 4.9, 3.02, -Z, 1.5, 0.335, 'S')
    tafel('s_garderob', -X, 3.2, -1.1, 2.0, 0.308, 'O')
    tafel('s_vykhod', 0, 3.2, Z, 1.0, 0.316, 'N')
    dreh_uhr(0, 4.32, -Z)


def dreh_uhr(x, y, z):
    """Runde Uhr über der Treppe: Ring und bemalte Scheibe."""
    r, n = 0.27, 36
    ring = [(x + (r + 0.02) * math.sin(math.pi * 2 * i / n), y + (r + 0.02) * math.cos(math.pi * 2 * i / n), z + 0.05) for i in range(n + 1)]
    rohr('u_messing', ring, 0.032, seg=8)
    from kit import uv
    bm = bmesh.new(); lage = bm.loops.layers.uv.new('bild')
    f = bm.faces.new([bm.verts.new((x + r * math.cos(2 * math.pi * i / n), y + r * math.sin(2 * math.pi * i / n), z + 0.055)) for i in range(n)])
    for l in f.loops:
        l[lage].uv = uv('uhr', 0.5 + (l.vert.co.x - x) / (2 * r), 0.5 + (l.vert.co.y - y) / (2 * r))
    fertig(bm, 'u_bilder', uv='fertig')
