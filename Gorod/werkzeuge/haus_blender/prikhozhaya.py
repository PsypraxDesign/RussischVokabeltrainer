"""Flur (Modul prikhozhaya), 4,0 × 4,5 m: Haustür im Süden, Innentür im Norden, Treppe nach oben im Osten, Garderobe mit Bank im Westen."""
import math

import bmesh

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, kiste, kugel, material, rohr, schlauch, teppich, topfpflanze, zone, zylinder

AUGEN = [(0.4, -4.1, 2.9, -0.35)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)

B, T, H = 4.0, 4.5, 2.7
LOCH = (2.98, -4.5, 4.0, -2.2)                                              # Treppenloch: x1, z1, x2, z2
STUFE_H, STUFE_T, TREPPE_Z = 0.2, 0.26, -0.9


def bau():
    stoffe.alles(); kit.tafel('prikhozhaya')
    material('pr_wand', '#c4d1ba', 'streifen', 0.8, glanz=0.05, rau=0.9, laengs=False)
    material('pr_fliese', '#cbb9a0', 'bodenfliese', 0.9, glanz=0.5, rau=0.3, laengs=False)
    material('pr_mantel', '#33476b', 'gewebe', 0.06)
    material('pr_jacke', '#b5433a', 'gewebe', 0.05)
    r = Raum(B, T, H, waende='pr_wand', boden='pr_fliese', decke=None, fenster=[('S', 0.3, 1.1, 1.0, 2.15)], tueren=[('N', 1.5, 2.5, 2.1)],
             sockel=0.9, sockel_mat='h_weissholz', stuck=False, aussicht='strasse')
    decke_mit_loch(r)
    r.vorhaenge('S', 0.3, 1.1, 'h_vorhang', y2=2.3, breit=0.18)
    r.schalter('S', 2.72, y=1.12); r.heizung('S', 0.35, 1.05, y=0.7)
    haustuer(r); treppe(); garderobe(); schuhe(); komode_spiegel(r); ecke_eingang(); wand_dinge(r); unter_der_treppe()
    laeufer()
    kit.deckenlampe(1.6, -2.4, H, r=0.22, wort='svetilnik', art='kugel', watt=34)
    kit.flaechenlicht(3.5, 3.4, -3.3, 0.7, 1.4, (0, -1, 0), 26, (1.0, 0.9, 0.74))
    aufhellung(r, 24)


def decke_mit_loch(r):
    x1, z1, x2, z2 = LOCH
    kit.flaeche('h_decke', 0, -T, x1, 0, H, unten=True)
    kit.flaeche('h_decke', x1, z2, B, 0, H, unten=True)
    zone('potolok', 0, H - 0.02, -T, x1, H + 0.08, 0); zone('potolok', x1, H - 0.02, z2, B, H + 0.08, 0)
    with ding('stena', frei=True):                                                  # Schacht über der Treppe: oberer Flur
        h = H + 0.004                                                               # knapp über der Decke, sonst zwei Flächen in einer Ebene
        kiste('h_wand', x1 - 0.05, h, z1, x1, 3.6, z2, r=0)
        kiste('h_wand', x1, h, z2, x2, 3.6, z2 + 0.05, r=0)
        kiste('h_wand', x1, h, z1 - 0.05, x2, 3.6, z1, r=0)
        kiste('h_wand', x2, h, z1, x2 + 0.05, 3.6, z2, r=0)
    kit.flaeche('h_decke', x1, z1, x2, z2, 3.6, unten=True)
    with ding('potolok', frei=True):
        kiste('h_weissholz', x1 - 0.06, H - 0.03, z1 + 0.006, x1 + 0.012, H + 0.06, z2 + 0.06, r=0.004)
        kiste('h_weissholz', x1 + 0.012, H - 0.03, z2 - 0.012, x2 - 0.002, H + 0.06, z2 + 0.06, r=0.004)


def haustuer(r):
    a1, a2 = 1.5, 2.5
    with ding('vkhodnaya_dver', von=(2.0, -2.8), frei=True):
        kiste('h_weissholz', a1 - 0.09, 0, -0.055, a1, 2.2, 0.0, r=0.01); kiste('h_weissholz', a2, 0, -0.055, a2 + 0.09, 2.2, 0.0, r=0.01)
        kiste('h_weissholz', a1 - 0.09, 2.18, -0.06, a2 + 0.09, 2.28, 0.0, r=0.012)
        kiste('h_holz_dunkel', a1, 0.008, -0.04, a2, 2.18, -0.002, r=0.004)
        for y1, y2 in ((0.14, 0.82), (0.96, 1.52)):
            for u, v in ((a1 + 0.1, a1 + 0.45), (a1 + 0.55, a2 - 0.1)):
                kiste('h_holz_dunkel', u, y1, -0.052, v, y2, -0.04, r=0.012)
                kiste('h_holz', u + 0.05, y1 + 0.05, -0.058, v - 0.05, y2 - 0.05, -0.05, r=0.008)
        kiste('messing', a1 + 0.1, 1.64, -0.052, a2 - 0.1, 2.06, -0.04, r=0.004)
        kiste('scheibe_hell', a1 + 0.14, 1.68, -0.055, a2 - 0.14, 2.02, -0.051, r=0)
        for x in (a1 + 0.32, a1 + 0.5, a1 + 0.68):
            kiste('messing', x - 0.006, 1.68, -0.062, x + 0.006, 2.02, -0.054, r=0)
        kiste('messing', a1 + 0.14, 1.84, -0.066, a2 - 0.14, 1.852, -0.058, r=0)
        kiste('messing', a1 + 0.3, 0.86, -0.062, a2 - 0.3, 0.915, -0.04, r=0.006)          # Briefschlitz
        kiste('dunkel', a1 + 0.34, 0.875, -0.065, a2 - 0.34, 0.897, -0.058, r=0)
        g = a1 + 0.1
        kiste('messing', g - 0.028, 0.96, -0.058, g + 0.028, 1.18, -0.036, r=0.008)
        rohr('messing', [(g, 1.11, -0.055), (g, 1.11, -0.11), (g + 0.13, 1.11, -0.11)], 0.012, rund=0.02)
        kugel('messing', 0.022, g, 1.0, -0.065, seg=10, ringe=6); kugel('messing', 0.014, (a1 + a2) / 2, 1.58, -0.055, seg=8, ringe=5)


def treppe():
    x1, x2 = 3.02, 3.99
    for i in range(14):
        z_vorn = TREPPE_Z - i * STUFE_T
        z_hinten = max(z_vorn - STUFE_T, -4.48)
        y = (i + 1) * STUFE_H
        with ding('lestnitsa', von=(2.1, -1.5)):
            kiste('h_weissholz', x1 + 0.01, 0, z_hinten, x2, y - 0.038, z_vorn - 0.012, r=0.003)
            kiste('h_weissholz', x1 - 0.012, max(0, y - 0.26), z_hinten, x1 + 0.012, y - 0.04, z_vorn - 0.01, r=0.004)
        with ding('stupenka', von=(2.3, -1.2), frei=True):
            kiste('h_holz', x1 - 0.03, y - 0.04, z_hinten, x2, y, z_vorn + 0.028, r=0.01, seg=2)
            kiste('pr_jacke', x1 + 0.2, y - 0.002, z_hinten + 0.01, x2 - 0.2, y + 0.006, z_vorn + 0.03, r=0)
    with ding('perila', von=(2.1, -1.5), frei=True):
        kiste('h_holz', 2.99, 0, -0.9, 3.09, 1.12, -0.8, r=0.012)
        kugel('messing', 0.05, 3.04, 1.17, -0.85, seg=14, ringe=9)
    for i in range(1, 13):
        z = TREPPE_Z - i * STUFE_T + STUFE_T * 0.5
        y = (i + 1) * STUFE_H - 0.02
        with ding('perila', frei=True):
            kiste('h_weissholz', 3.025, y, z - 0.014, 3.055, y + 0.9, z + 0.014, r=0.004)
    a, e = (3.04, STUFE_H + 0.9, -0.9), (3.04, STUFE_H * 12 + 0.98, TREPPE_Z - 12.3 * STUFE_T)
    punkte = [(3.04, 1.06, -0.83)] + [tuple(p + (q - p) * i / 14 for p, q in zip(a, e)) for i in range(15)]
    for p, q in zip(punkte, punkte[1:]):                                     # in kurzen Stücken: sonst finge der Quader um den schrägen Lauf die ganze Treppe ab
        with ding('perila', frei=True, plus=0.0):
            rohr('h_holz', [p, q], 0.032, seg=10)


def mantel(mat, x, z, ringe, seg=16):
    """Weich gefalteter Stoff: Ringe [(Höhe, halbe Tiefe, halbe Breite)] von unten nach oben."""
    bm = bmesh.new()
    rr = []
    for y, a, b in ringe:
        ring = []
        for i in range(seg):
            t = 2 * math.pi * i / seg
            falt = 1 + 0.07 * math.sin(t * 6) * (1 if y < ringe[-2][0] else 0)
            ring.append(bm.verts.new((x + a * math.cos(t) * falt, y, z + b * math.sin(t) * falt)))
        rr.append(ring)
    for p, q in zip(rr, rr[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            bm.faces.new((p[i], p[j], q[j], q[i]))
    bm.faces.new(rr[0]); bm.faces.new(list(reversed(rr[-1])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return w.fertig(bm, mat, scharf=60)


def aermel(mat, x, z, y_oben, y_unten, seite, weit=0.05):
    schlauch(mat, [(x, y_oben, z + seite * 0.172, weit * 1.05), (x + 0.012, y_oben - 0.16, z + seite * 0.2, weit), (x + 0.016, y_unten, z + seite * 0.215, weit * 0.82)], seg=10)


def haken(z, y=1.72):
    rohr('messing', [(0.02, y, z), (0.09, y, z), (0.11, y + 0.035, z)], 0.008, seg=6, rund=0.02)
    kugel('messing', 0.016, 0.11, y + 0.045, z, seg=8, ringe=5)


def garderobe():
    with ding('veshalka', von=(2.2, -1.9), frei=True):
        kiste('h_weissholz', 0.0, 1.62, -2.72, 0.025, 1.8, -1.0, r=0.008)
        for z in (-2.55, -2.1, -1.72, -1.38):
            haken(z)
        kiste('h_holz', 0.027, 1.9, -2.75, 0.3, 1.93, -0.98, r=0.006)
        for z in (-2.68, -1.05):
            kiste('h_holz', 0.027, 1.72, z - 0.012, 0.22, 1.9, z + 0.012, r=0.004)
    with ding('palto', von=(1.6, -2.4), frei=True):
        z = -2.45
        mantel('pr_mantel', 0.14, z, [(0.74, 0.09, 0.2), (1.1, 0.085, 0.15), (1.45, 0.09, 0.17), (1.6, 0.075, 0.19), (1.68, 0.04, 0.09), (1.72, 0.015, 0.03)])
        for s in (-1, 1):
            aermel('pr_mantel', 0.15, z, 1.58, 0.98, s)
        for y in (1.46, 1.34, 1.22, 1.1):
            kugel('messing', 0.014, 0.232, y, z + 0.015, seg=8, ringe=5)
    with ding('kurtka', von=(1.6, -2.0), frei=True):
        z = -1.85
        mantel('pr_jacke', 0.135, z, [(1.04, 0.085, 0.17), (1.3, 0.09, 0.165), (1.52, 0.09, 0.19), (1.62, 0.07, 0.17), (1.69, 0.035, 0.08), (1.72, 0.012, 0.03)])
        for s in (-1, 1):
            aermel('pr_jacke', 0.14, z, 1.57, 1.12, s)
        rohr('messing', [(0.228, 1.1, z), (0.232, 1.55, z)], 0.005, seg=5)
    with ding('sharf', von=(1.6, -1.7), frei=True):
        for k, dz in enumerate((-0.07, 0.07)):
            u = 0.86 if k else 0.98
            schlauch('h_senf', [(0.11, 1.74, -1.55 + dz * 0.3, 0.035), (0.13, 1.62, -1.55 + dz, 0.042), (0.12, 1.2, -1.55 + dz * 1.1, 0.038), (0.12, u, -1.55 + dz * 1.2, 0.045)], seg=8, flach=0.6)
            for y in (1.42, 1.3, 1.18):
                schlauch('h_rot', [(0.122, y, -1.55 + dz * 1.08, 0.048), (0.122, y - 0.04, -1.55 + dz * 1.08, 0.048)], seg=8, flach=0.6)
    with ding('sumka', von=(2.2, -1.3), frei=True):
        z = -1.2
        rohr('h_leder', [(0.1, 1.44, z - 0.09), (0.09, 1.72, z - 0.01), (0.09, 1.72, z + 0.01), (0.1, 1.44, z + 0.09)], 0.011, seg=6, rund=0.05)
        w.polster('h_leder', 0.04, 1.14, z - 0.16, 0.2, 1.46, z + 0.16, r=0.05, wulst=0.02)
        w.polster('h_leder', 0.17, 1.3, z - 0.15, 0.215, 1.46, z + 0.15, r=0.02)
        kugel('messing', 0.018, 0.222, 1.32, z, seg=8, ringe=5)
    with ding('shapka', von=(1.6, -2.0), frei=True):                             # Strickmütze mit Bommel auf der Ablage
        dreh('h_petrol', [(0.11, 0), (0.115, 0.03), (0.105, 0.035), (0.098, 0.09), (0.06, 0.14), (0, 0.155)], 0.16, 1.932, -2.2, 18)
        kugel('h_waesche', 0.04, 0.16, 2.11, -2.2, seg=10, ringe=7)
    with ding('korobka', von=(1.6, -1.6), frei=True):
        kiste('h_karton', 0.03, 1.932, -1.6, 0.28, 2.09, -1.2, r=0.006); kiste('h_karton', 0.02, 2.07, -1.61, 0.29, 2.11, -1.19, r=0.006)
    with ding('perchatki', von=(1.6, -1.3), frei=True):
        for k, dz in enumerate((-0.09, 0.02)):
            w.polster('h_rot', 0.04, 1.933, -1.11 + dz, 0.2, 1.97, -1.03 + dz, r=0.016, fein=2)
            schlauch('h_rot', [(0.19, 1.952, -1.04 + dz, 0.02), (0.26, 1.95, -0.99 + dz, 0.014)], seg=7)
    with ding('banketka', von=(1.5, -1.9)):
        kiste('h_holz', 0.02, 0.36, -2.6, 0.44, 0.405, -1.1, r=0.01)
        for z in (-2.56, -1.18):
            for x in (0.05, 0.37):
                kiste('h_holz', x, 0, z, x + 0.04, 0.37, z + 0.04, r=0.005)
        kiste('h_holz', 0.05, 0.08, -2.54, 0.41, 0.1, -1.16, r=0.004)
    with ding('banketka', frei=True):
        w.polster('h_blau', 0.03, 0.4, -2.58, 0.43, 0.46, -1.12, r=0.03, rippen=4, achse='z', tief=0.008)


def stiefel(mat, x, z, hoch, richtung=1):
    dreh(mat, [(0.055, 0), (0.05, hoch * 0.45), (0.058, hoch), (0.05, hoch), (0.046, hoch * 0.6)], x, 0.02, z, 14, offen=True)
    schlauch(mat, [(x, 0.06, z, 0.052), (x + richtung * 0.08, 0.05, z, 0.05), (x + richtung * 0.13, 0.04, z, 0.036)], seg=10, flach=0.8)
    kiste('gummi', x - 0.055, 0.0, z - 0.05, x + richtung * 0.14, 0.022, z + 0.05, r=0.006)


def schuhe():
    with ding('botinki', von=(1.5, -2.4), frei=True):
        for z in (-2.44, -2.28):
            stiefel('h_leder', 0.22, z, 0.14)
    with ding('sapogi', von=(1.5, -1.8), frei=True):
        for z in (-1.92, -1.76):
            stiefel('h_senf', 0.2, z, 0.27)
    with ding('tapochki', von=(1.5, -1.3), frei=True):
        for z in (-1.46, -1.28):
            w.polster('h_rosa', 0.12, 0.012, z - 0.05, 0.4, 0.035, z + 0.05, r=0.01, fein=2)
            schlauch('h_rosa', [(0.3, 0.035, z, 0.045), (0.37, 0.04, z, 0.038)], seg=10, flach=0.8)


def komode_spiegel(r):
    z1, z2 = -3.7, -2.9
    with ding('komod', von=(2.2, -3.2)):
        kiste('h_holz', 0.0, 0.08, z1, 0.4, 0.82, z2, r=0.008); kiste('h_holz', 0.0, 0.82, z1 - 0.02, 0.42, 0.85, z2 + 0.02, r=0.008)
        for z in (z1 + 0.03, z2 - 0.08):
            for x in (0.03, 0.32):
                kiste('h_holz', x, 0, z, x + 0.05, 0.09, z + 0.05, r=0)
    for i in range(3):
        y = 0.11 + i * 0.235
        with ding('yashchik', von=(1.5, -3.2), frei=True):
            kiste('h_eiche', 0.4, y, z1 + 0.04, 0.415, y + 0.22, z2 - 0.04, r=0.006)
            for z in (z1 + 0.24, z2 - 0.24):
                kugel('messing', 0.018, 0.43, y + 0.11, z, seg=8, ringe=5)
    with ding('zerkalo', von=(1.5, -3.3), frei=True):
        z = -3.3
        kiste('h_holz', 0.0, 1.08, z - 0.3, 0.02, 1.95, z + 0.3, r=0.006)
        for a1, a2, y1, y2 in ((z - 0.305, z - 0.26, 1.075, 1.955), (z + 0.26, z + 0.305, 1.075, 1.955), (z - 0.26, z + 0.26, 1.075, 1.12), (z - 0.26, z + 0.26, 1.91, 1.955)):
            kiste('messing', 0.022, y1, a1, 0.036, y2, a2, r=0.005)
        kiste('spiegel', 0.012, 1.12, z - 0.26, 0.023, 1.91, z + 0.26, r=0)
    with ding('vaza', von=(1.5, -3.6), frei=True):
        dreh('h_blau', [(0.04, 0), (0.075, 0.08), (0.05, 0.19), (0.032, 0.23), (0.045, 0.26), (0.036, 0.26)], 0.2, 0.851, -3.54, 18)
    with ding('tsvetok', frei=True, plus=-0.02):
        for i, (dx, dz, h, m) in enumerate(((0.0, 0.0, 0.5, 'h_rot'), (0.09, 0.05, 0.43, 'h_senf'), (-0.04, -0.08, 0.45, 'h_rosa'), (0.05, -0.07, 0.38, 'h_waesche'), (-0.08, 0.07, 0.4, 'h_senf'))):
            x, z = 0.2 + dx, -3.54 + dz
            rohr('h_blatt', [(0.2, 1.11, -3.54), (x, 0.85 + h, z)], 0.005, seg=5)
            kugel(m, 0.035, x, 0.86 + h, z, sy=0.7, seg=10, ringe=6); kugel('h_senf', 0.012, x, 0.885 + h, z, seg=6, ringe=4)
            kit.blatt(0.2, 1.12, -3.54, i * 75, 0.16, 0.05, hebung=1.0, bogen=0.8)
    with ding('klyuchi', von=(1.5, -3.2), frei=True):                                # Schüssel mit Schlüsselbund
        dreh('h_ton', [(0.05, 0), (0.085, 0.035), (0.09, 0.05), (0.078, 0.046), (0.05, 0.018), (0, 0.018)], 0.22, 0.851, -3.12, 20)
        for i, a in enumerate((0.3, 1.4, 2.5)):
            x, z = 0.22 + 0.028 * math.cos(a), -3.12 + 0.028 * math.sin(a)
            rohr('messing' if i else 'chrom', [(0.22, 0.893, -3.12), (x + math.cos(a) * 0.055, 0.885, z + math.sin(a) * 0.055)], 0.007, seg=6)
            kugel('messing' if i else 'chrom', 0.016, x + math.cos(a) * 0.065, 0.887, z + math.sin(a) * 0.065, sy=0.35, seg=8, ringe=5)
        rohr('chrom', [(0.22 + 0.026 * math.cos(q * 0.785), 0.896, -3.12 + 0.026 * math.sin(q * 0.785)) for q in range(9)], 0.004, seg=5)
        kugel('h_rot', 0.022, 0.25, 0.897, -3.16, sy=0.6, seg=10, ringe=6)
    with ding('pismo', von=(1.5, -2.9), frei=True):
        for i, dz in enumerate((-2.99, -2.97)):
            y = 0.852 + i * 0.006
            kiste('h_papier', 0.08 + i * 0.03, y, dz - 0.02, 0.28 + i * 0.03, y + 0.004, dz + 0.07, r=0)
        bild('brief', (0.115, 0.8646, -2.89), (0.315, 0.8646, -2.89), (0.315, 0.8646, -3.0), (0.115, 0.8646, -3.0))


def ecke_eingang():
    with ding('podstavka', von=(1.3, -0.9)):
        dreh('h_petrol', [(0.14, 0), (0.15, 0.02), (0.11, 0.09), (0.13, 0.46), (0.14, 0.48), (0.12, 0.48), (0.108, 0.1)], 0.26, 0, -0.32, 22, offen=True)
        zylinder('h_petrol', 0.11, 0.03, 0.26, 0.0, -0.32, 22)
    for mat, x, z, dx, dz in (('h_rot', 0.23, -0.34, -0.06, -0.01), ('pr_mantel', 0.31, -0.3, 0.07, 0.03)):
        with ding('zontik', von=(1.7, -1.6), frei=True):
            o = (x + dx, 0.9, z + dz)
            schlauch(mat, [(x, 0.16, z, 0.012), (x + dx * 0.35, 0.42, z + dz * 0.35, 0.052), (x + dx * 0.75, 0.66, z + dz * 0.75, 0.035), (x + dx, 0.84, z + dz, 0.01)], seg=10)
            rohr('h_holz', [(x + dx * 0.95, 0.82, z + dz * 0.95), o, (x + dx * 1.1, 1.02, z + dz * 1.1), (x + dx * 1.1 + 0.07, 1.02, z + dz * 1.1), (x + dx * 1.1 + 0.075, 0.96, z + dz * 1.1)], 0.013, seg=8, rund=0.04)
    with ding('kovrik', frei=True):
        kiste('gummi', 1.55, 0.001, -0.62, 2.45, 0.014, -0.08, r=0.003)
        bild('kovrik', (2.43, 0.016, -0.6), (1.57, 0.016, -0.6), (1.57, 0.016, -0.1), (2.43, 0.016, -0.1))


def laeufer():
    teppich('laeufer', 1.55, -3.95, 2.45, -0.8, wort='dorozhka', y=0.011, fransen=None)


def wand_dinge(r):
    with ding('domofon', von=(2.4, -1.2), frei=True):                              # Gegensprechanlage rechts neben der Haustür
        kiste('h_lack', 2.66, 1.34, -0.035, 2.82, 1.66, -0.002, r=0.01)
        kiste('dunkel', 2.69, 1.52, -0.04, 2.79, 1.62, -0.033, r=0.003)
        for y in (1.38, 1.44):
            kiste('chrom', 2.7, y, -0.042, 2.78, y + 0.026, -0.034, r=0.005)
        schlauch('h_lack', [(2.645, 1.62, -0.05, 0.022), (2.63, 1.5, -0.055, 0.016), (2.645, 1.38, -0.05, 0.022)], seg=10)
    with ding('klyuchnitsa', von=(2.4, -1.0), frei=True):
        kiste('h_holz', 3.1, 1.34, -0.03, 3.56, 1.62, -0.002, r=0.01)
        for x in (3.18, 3.28, 3.38, 3.48):
            rohr('messing', [(x, 1.48, -0.03), (x, 1.47, -0.055), (x, 1.49, -0.06)], 0.006, seg=5)
    with ding('klyuchi', frei=True):
        for x, m in ((3.18, 'messing'), (3.38, 'chrom')):
            rohr(m, [(x, 1.47, -0.05), (x, 1.37, -0.05)], 0.007, seg=6)
            kugel(m, 0.022, x, 1.445, -0.05, sy=1.0, seg=10, ringe=6)
            kiste(m, x, 1.37, -0.056, x + 0.028, 1.388, -0.044, r=0)
    r.bild('familie', 'N', 1.08, 1.62, 0.5, 0.36, wort='fotografiya')
    r.bild('zeichnung', 'N', 0.92, 1.18, 0.34, 0.26, wort='risunok', rahmen='h_eiche', rand=0.025)
    r.bild('datscha', 'S', 3.35, 1.97, 0.46, 0.35, wort='kartina')
    r.bild('familie', 'O', -2.35, 2.2, 0.44, 0.32, wort='fotografiya')
    # Standuhr in der Nordwestecke
    with ding('chasy', von=(1.2, -3.4)):
        kiste('h_holz_dunkel', 0.18, 0, -4.48, 0.62, 0.2, -4.2, r=0.012)
        kiste('h_holz_dunkel', 0.23, 0.2, -4.48, 0.57, 1.45, -4.24, r=0.008)
        kiste('h_holz_dunkel', 0.18, 1.45, -4.48, 0.62, 1.95, -4.2, r=0.012)
        kiste('messing', 0.2, 1.95, -4.47, 0.6, 2.0, -4.2, r=0.012); kugel('messing', 0.04, 0.4, 2.05, -4.32, seg=12, ringe=8)
        kiste('glas', 0.3, 0.42, -4.242, 0.5, 1.3, -4.235, r=0.004)
        rohr('messing', [(0.4, 1.25, -4.229), (0.4, 0.72, -4.229)], 0.006, seg=6); kugel('messing', 0.055, 0.4, 0.68, -4.228, sy=1.0, seg=14, ringe=9)
        bild('zifferblatt', (0.24, 1.54, -4.197), (0.56, 1.54, -4.197), (0.56, 1.86, -4.197), (0.24, 1.86, -4.197))
    # Garderobenschrank-Ecke Nord: Pflanze neben der Tür
    topfpflanze(2.78, 0.0, -4.22, 0.8, wort='rastenie', topf='h_ton', art='baum', r=0.14, frei=False, von=(2.3, -3.4))


def unter_der_treppe():
    with ding('samokat', von=(2.0, -2.5)):                                            # Koljas Roller an der Treppenwange
        x = 2.86
        for z in (-2.7, -2.2):
            rohr('dunkel', [(x + 0.01 * 0, 0.07 + 0.065 * math.sin(q * math.pi / 6), z + 0.065 * math.cos(q * math.pi / 6)) for q in range(13)], 0.017, seg=8)
            zylinder('chrom', 0.014, 0.05, x - 0.0, 0.045, z, 10)
        kiste('h_petrol', x - 0.055, 0.1, -2.66, x + 0.055, 0.13, -2.24, r=0.01)
        rohr('chrom', [(x, 0.12, -2.66), (x, 0.78, -2.73)], 0.018, seg=8)
        rohr('gummi', [(x - 0.13, 0.79, -2.73), (x + 0.11, 0.79, -2.73)], 0.018, seg=8)
    with ding('myach', von=(2.0, -3.3)):
        kugel('h_rot', 0.12, 2.82, 0.12, -3.42, seg=18, ringe=12)
        for dy in (-0.035, 0.035):
            rohr('h_waesche', [(2.82 + 0.116 * math.cos(q * math.pi / 8), 0.12 + dy, -3.42 + 0.116 * math.sin(q * math.pi / 8)) for q in range(17)], 0.008, seg=5)
    with ding('kot', von=(2.1, -1.4), frei=True):                                     # Barsik sitzt auf der dritten Stufe
        x, y, z = 3.34, 0.605, -1.55
        schlauch('h_fell', [(x + 0.08, y + 0.07, z, 0.085), (x + 0.03, y + 0.13, z + 0.01, 0.095), (x - 0.01, y + 0.2, z + 0.02, 0.075), (x - 0.03, y + 0.24, z + 0.03, 0.055)], seg=12)
        kugel('h_fell', 0.072, x - 0.05, y + 0.3, z + 0.04, seg=14, ringe=9)
        for d in (-0.04, 0.04):
            dreh('h_fell', [(0.024, 0), (0, 0.05)], x - 0.05 + d, y + 0.352, z + 0.03, 6)
            kugel('h_gruen', 0.011, x - 0.05 + d * 0.65, y + 0.315, z + 0.105, seg=6, ringe=4)
        for dx in (-0.06, 0.01):
            schlauch('h_fell', [(x + dx - 0.01, y + 0.15, z + 0.07, 0.025), (x + dx - 0.02, y + 0.01, z + 0.09, 0.022)], seg=8)
        kugel('h_rosa', 0.012, x - 0.05, y + 0.287, z + 0.112, seg=6, ringe=4)
        schlauch('h_fell', [(x + 0.12, y + 0.04, z - 0.02, 0.028), (x + 0.1, y + 0.025, z + 0.1, 0.026), (x - 0.04, y + 0.02, z + 0.13, 0.02), (x - 0.11, y + 0.02, z + 0.1, 0.012)], seg=8)
