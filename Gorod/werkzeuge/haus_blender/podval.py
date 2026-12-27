"""Keller (Modul podval), 5,2 × 4,4 m: Omas Vorratsregal und Weinregal an der Nordwand, Heizkessel in der Nordostecke, Treppe an der
Ostwand, Waschmaschine und Wäscheleine im Westen, Werkzeugschrank, Ski und Schlitten an der Südwand. Nackte Glühbirne, kleines Kellerfenster."""
import math
import random

from mathutils import Matrix

import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, dreh_bild, hindernis, kiste, kugel, material, rohr, schlauch, zylinder

AUGEN = [(0.4, -3.85, 4.2, -0.3), (4.2, -1.0, 4.8, -0.3)]
RASTER = 0.42
MITTEL = 0.6
WELT = (0.05, 0.055, 0.065)
FLAECHEN = kit.flaechen_json
RND = random.Random(11)


def bau():
    stoffe.alles(); kit.tafel('podval')
    material('pv_glas', '#cfe0dc', glanz=1.0, rau=0.08)
    material('pv_gurke', '#527a24', glanz=0.7, rau=0.25); material('pv_lake', '#a9b45a', glanz=0.95, rau=0.1)
    material('pv_tomate', '#c6331f', glanz=0.8, rau=0.2); material('pv_saft', '#c96b3a', glanz=0.95, rau=0.1)
    material('pv_kirsche', '#6e1426', glanz=0.95, rau=0.1); material('pv_himbeer', '#b42a48', glanz=0.95, rau=0.1); material('pv_aprikose', '#e79a26', glanz=0.95, rau=0.1)
    material('pv_kartoffel', '#b58b52', 'korn', 0.25)
    material('pv_flasche', '#243f27', glanz=1.0, rau=0.1)
    r = Raum(5.2, 4.4, 2.45, waende='h_ziegel', boden='h_beton', decke='h_decke', stuck=False, leiste=None, tuer='h_holz_dunkel',
             fenster=[('W', -2.75, -1.95, 1.72, 2.16)], tueren=[('S', 2.95, 3.85, 2.02)])
    r.schalter('S', 4.3)
    vorratsregal(); weinregal(); kessel(); treppe(); waschecke(r); suedwand(r); mitte(); kleines(r)
    with ding('lampochka', frei=True):
        rohr('dunkel', [(2.35, 2.45, -2.35), (2.352, 2.28, -2.35), (2.35, 2.14, -2.35)], 0.006, seg=5)
        zylinder('dunkel', 0.024, 0.055, 2.35, 2.085, -2.35, 10)
        kugel('h_schirm', 0.058, 2.35, 2.04, -2.35, sy=1.15, seg=14, ringe=9)
    w.flaechenlicht(2.35, 1.95, -2.35, 0.12, 0.12, (0, -1, 0), 34, (1.0, 0.84, 0.6))
    w.flaechenlicht(2.35, 2.2, -2.35, 0.1, 0.1, (0, 1, 0), 7, (1.0, 0.84, 0.6))
    aufhellung(r, 22)
    w.flaechenlicht(2.6, 2.3, -1.6, 1.6, 0.6, (0, -0.7, 0.7), 9, (1.0, 0.9, 0.75))          # hellt die Südwand auf


def _liegend(x, y, z, achse='z'):
    """Drehkörper (um x/0/0 gebaut) kippen: Achse zeigt nach Süden (achse='z') oder nach Osten ('x'), Fuß auf x, y, z."""
    m = Matrix.Rotation(math.radians(90), 4, 'X' if achse == 'z' else 'Y')
    return Matrix.Translation(w.P(x, y, z)) @ m @ Matrix.Translation(-w.P(x, 0, 0))


def liegend(mat, profil, x, y, z, seg=16, achse='z', **kw):
    o = dreh(mat, profil, x, 0, 0, seg, **kw)
    o.data.transform(_liegend(x, y, z, achse))
    return o


# ------------------------------------------------------------------ Gläser
def glas(x, y, z, rad, h, inhalt, deckel='messing', etikett=None, stoff=None, stuecke=None):
    """Ein Einmachglas: Inhalt scheint durch (farbiger Körper), Deckel, handgeschriebenes Etikett."""
    dreh(inhalt, [(rad * 0.8, 0), (rad, h * 0.1), (rad, h * 0.72), (rad * 0.78, h * 0.86)], x, y, z, 16, scharf=60)
    dreh('pv_glas', [(rad * 0.78, h * 0.86), (rad * 0.72, h * 0.93)], x, y, z, 16, offen=True)
    if stoff:                                                                        # Stoffhäubchen mit Band
        dreh(stoff, [(rad * 0.98, h * 0.88), (rad * 0.86, h * 0.94), (rad * 0.8, h * 1.02), (rad * 0.4, h * 1.07), (0, h * 1.08)], x, y, z, 14, scharf=60)
        dreh('h_creme', [(rad * 0.88, h * 0.925), (rad * 0.88, h * 0.95)], x, y, z, 14, offen=True)
    else:
        zylinder(deckel, rad * 0.8, h * 0.09, x, y + h * 0.92, z, 16)
    if stuecke:
        for i in range(9):
            a = -1.25 + (i % 3) * 1.25 + RND.uniform(-0.25, 0.25)
            yy = y + h * (0.16 + 0.2 * (i // 3)) + RND.uniform(-0.01, 0.01)
            px, pz = x + math.sin(a) * rad * 0.9, z + math.cos(a) * rad * 0.9
            if stuecke == 'gurke':
                schlauch('pv_gurke', [(px - 0.004, yy - 0.01, pz, 0.008), (px, yy + 0.025, pz, 0.017), (px + 0.004, yy + 0.06, pz, 0.008)], seg=7)
            else:
                kugel(stuecke, rad * 0.3, px, yy + 0.02, pz, seg=9, ringe=6)
    if etikett:
        dreh_bild(etikett, [(rad + 0.012, h * 0.3), (rad + 0.012, h * 0.56)], x, y, z, 20, mat='w_bilder')


def vorratsregal():
    x1, x2, z1, z2 = 0.12, 2.42, -4.39, -3.99
    hoehen = bretterregal(x1, x2, z1, z2)
    u, m1, m2, o = hoehen[0], hoehen[1], hoehen[2], hoehen[3]
    zv = -4.14
    # unten: große Gläser mit Tomaten und ein Sauerkrautfass
    with ding('pomidory', von=(1.3, -2.9), frei=True):
        for i in range(4):
            glas(0.32 + i * 0.245, u, zv - (i % 2) * 0.03, 0.105, 0.32, 'pv_saft', 'h_rot', 'et_tomaten' if i % 2 == 0 else None, stuecke='pv_tomate')
    with ding('bochka', von=(1.9, -2.9), frei=True):
        dreh('h_eiche', [(0.17, 0), (0.205, 0.1), (0.205, 0.22), (0.17, 0.32)], 1.72, u, -4.18, 20, scharf=60)
        for yy in (0.04, 0.26):
            dreh('dunkel', [(0.19 if yy < 0.1 else 0.198, yy), (0.2 if yy < 0.1 else 0.19, yy + 0.022)], 1.72, u, -4.18, 20, offen=True)
        kiste('h_holz', 1.6, u + 0.32, -4.28, 1.84, u + 0.345, -4.08, r=0.006); kugel('pv_kartoffel', 0.05, 1.72, u + 0.37, -4.18, sy=0.7, seg=8, ringe=5)
    with ding('banki', von=(1.9, -2.9), frei=True):
        for a in (2.05, 2.25):
            glas(a, u, -4.12, 0.085, 0.25, 'pv_glas', 'messing')
    # zweites Brett: Gurken
    with ding('ogurtsy', von=(1.0, -2.9), frei=True):
        for i in range(6):
            glas(0.3 + i * 0.2 + (0.02 if i > 2 else 0), m1, zv - (i % 2) * 0.04, 0.082, 0.27, 'pv_lake', 'messing', 'et_gurken' if i in (1, 4) else None, stuecke='gurke')
    with ding('banki', von=(1.9, -2.9), frei=True):
        for i in range(3):
            glas(1.6 + i * 0.2, m1, -4.2 + (i % 2) * 0.07, 0.078, 0.24, 'pv_glas', 'messing')
        glas(2.24, m1, -4.08, 0.06, 0.16, 'pv_glas', 'h_blau')
    # drittes Brett: Marmelade
    with ding('varenye', von=(1.3, -2.9), frei=True):
        sorten = [('pv_himbeer', 'et_malina', 'h_rosa'), ('pv_himbeer', None, 'h_rosa'), ('pv_kirsche', 'et_vishnya', 'h_rot'), ('pv_kirsche', None, 'h_rot'),
                  ('pv_aprikose', 'et_abrikos', 'h_senf'), ('pv_aprikose', None, 'h_senf'), ('pv_kirsche', 'et_vishnya', 'h_blau'), ('pv_himbeer', 'et_malina', 'h_gruen')]
        for i, (inh, et, st) in enumerate(sorten):
            glas(0.27 + i * 0.163 + (0.12 if i > 3 else 0), m2, zv - (i % 3) * 0.035, 0.064, 0.17, inh, etikett=et, stoff=st)
        for i in range(5):
            glas(0.42 + i * 0.33, m2, -4.3, 0.064, 0.19, ('pv_kirsche', 'pv_aprikose', 'pv_himbeer')[i % 3], stoff='h_creme')
    with ding('banki', von=(1.9, -2.9), frei=True):
        for i in range(2):
            glas(1.98 + i * 0.22, m2, -4.16, 0.07, 0.2, 'pv_glas', 'messing')
    # viertes Brett: leere Gläser und eine Kiste
    with ding('banki', von=(1.3, -2.7), frei=True):
        for i in range(7):
            glas(0.32 + i * 0.19, o, -4.18 - (i % 2) * 0.1, 0.075, 0.2 + (i % 3) * 0.035, 'pv_glas', ('messing', 'h_rot', 'h_blau')[i % 3])
    with ding('korobki', von=(1.9, -2.7), frei=True):
        karton(1.72, o, -4.36, 0.42, 0.26, 0.33, 'karton_foto')
    with ding('korobki', von=(1.2, -2.7), frei=True):                               # oben auf dem Regal
        karton(0.2, 2.09, -4.37, 0.52, 0.3, 0.36, 'karton_elka'); karton(0.8, 2.09, -4.35, 0.44, 0.24, 0.34, 'karton_zima')


def bretterregal(x1, x2, z1, z2):
    hoehen = [0.06 + i * 0.5 for i in range(5)]
    for x in (x1, x2 - 0.04):
        with ding('stellazh', von=(1.3, -2.7), plus=0.002):
            kiste('h_holz', x, 0.0, z1 + 0.004, x + 0.04, 2.1, z2, r=0.004)
    for y in hoehen:
        with ding('stellazh', von=(1.3, -2.7), frei=y > 0.3, plus=0.002):
            kiste('h_brett', x1 + 0.038, y, z1, x2 - 0.038, y + 0.03, z2 - 0.006, r=0.003)
    return [y + 0.03 for y in hoehen]


def karton(x, y, z, b, h, t, feld, mat='h_karton'):
    """Karton mit Deckel, Beschriftung nach Süden."""
    kiste(mat, x, y, z, x + b, y + h, z + t, r=0.008)
    kiste(mat, x - 0.008, y + h - 0.05, z - 0.008, x + b + 0.008, y + h + 0.008, z + t + 0.008, r=0.006)
    zv = z + t + 0.0025
    bild(feld, (x + b * 0.14, y + 0.012, zv), (x + b * 0.86, y + 0.012, zv), (x + b * 0.86, y + h - 0.06, zv), (x + b * 0.14, y + h - 0.06, zv))


def weinregal():
    x1, x2, z1, z2 = 2.56, 3.56, -4.39, -4.06
    with ding('vino', von=(3.0, -2.9)):
        for i in range(5):
            kiste('h_holz_dunkel', x1 + i * 0.245, 0.0, z1 + 0.024, x1 + i * 0.245 + 0.02, 1.27, z2, r=0.003)
        for j in range(6):
            kiste('h_holz_dunkel', x1 + 0.004, 0.05 + j * 0.24, z1 + 0.02, x2 - 0.004, 0.072 + j * 0.24, z2 - 0.005, r=0.003)
        for i in range(4):
            for j in range(5):
                if (i, j) in ((1, 4), (3, 2), (0, 0)):
                    continue
                xm, ym = x1 + i * 0.245 + 0.132, 0.05 + j * 0.24 + 0.092
                liegend('pv_flasche', [(0.064, 0), (0.068, 0.02), (0.068, 0.19), (0.03, 0.245), (0.022, 0.31)], xm, ym, z1 + 0.04, 14)
                liegend(('h_rot', 'messing', 'h_papier')[(i + j) % 3], [(0.026, 0), (0.026, 0.035)], xm, ym, z1 + 0.345, 10)
    with ding('vino', von=(3.0, -2.9), frei=True):
        for x in (2.72, 2.89):
            dreh('pv_flasche', [(0.045, 0), (0.048, 0.19), (0.016, 0.25), (0.016, 0.32)], x, 1.272, -4.22, 14)
            zylinder('h_rot', 0.019, 0.03, x, 1.585, -4.22, 10)
            dreh_bild('wein', [(0.0495, 0.05), (0.0495, 0.15)], x, 1.272, -4.22, 16, mat='w_bilder')
    with ding('svecha', von=(3.0, -2.9), frei=True):
        dreh('messing', [(0.06, 0), (0.065, 0.012), (0.02, 0.02), (0.016, 0.05), (0.03, 0.055)], 3.2, 1.272, -4.2, 14)
        zylinder('h_waesche', 0.016, 0.14, 3.2, 1.33, -4.2, 10)
        dreh('h_glut', [(0.006, 0), (0.011, 0.018), (0, 0.048)], 3.2, 1.472, -4.2, 8)
    with ding('svecha', von=(3.0, -2.9), frei=True):
        kiste('h_blau', 3.32, 1.272, -4.18, 3.43, 1.302, -4.11, r=0.004); kiste('h_rot', 3.325, 1.3, -4.178, 3.425, 1.304, -4.112, r=0)
        rohr('h_eiche', [(3.36, 1.276, -4.09), (3.42, 1.276, -4.075)], 0.003, seg=4)
    w.flaechenlicht(3.2, 1.55, -4.14, 0.05, 0.05, (0, 0, 1), 0.6, (1.0, 0.65, 0.3))
    with ding('pautina', frei=True):                                                # Spinnennetz in der oberen Ecke
        cx, cy, z = 2.62, 2.44, -4.385
        strahlen = [(math.cos(a), -math.sin(a)) for a in (0.0, 0.32, 0.65, 1.0, 1.32, 1.57)]
        for dx, dy in strahlen:
            rohr('h_waesche', [(cx, cy, z), (cx + dx * 0.55, cy + dy * 0.55, z)], 0.0018, seg=3)
        for q in (0.14, 0.26, 0.38, 0.5):
            rohr('h_waesche', [(cx + dx * q * (0.92 if i % 2 else 1.0), cy + dy * q, z) for i, (dx, dy) in enumerate(strahlen)], 0.0015, seg=3)
    with ding('pauk', von=(3.0, -2.9), frei=True):
        rohr('h_waesche', [(2.93, 2.22, -4.375), (2.93, 1.98, -4.36)], 0.0012, seg=3)
        kugel('dunkel', 0.022, 2.93, 1.955, -4.36, seg=10, ringe=6); kugel('dunkel', 0.013, 2.93, 1.93, -4.352, seg=8, ringe=5)
        for s in (-1, 1):
            for i in range(4):
                yy = 1.975 - i * 0.012
                rohr('dunkel', [(2.93, yy, -4.36), (2.93 + s * 0.035, yy + 0.02 - i * 0.008, -4.355), (2.93 + s * 0.055, yy - 0.03 - i * 0.01, -4.352)], 0.0028, seg=3)


def kessel():
    x, z = 4.5, -3.92
    with ding('kotyol', von=(3.6, -3.0)):
        for d in (-0.22, 0.22):
            for e in (-0.22, 0.22):
                zylinder('dunkel', 0.035, 0.09, x + d, 0, z + e, 8)
        dreh('h_lack', [(0.34, 0.09), (0.38, 0.14), (0.38, 1.38), (0.33, 1.47), (0.18, 1.53), (0, 1.54)], x, 0, z, 28, scharf=50)
        for yy in (0.3, 1.22):
            dreh('h_rot', [(0.382, yy), (0.382, yy + 0.07)], x, 0, z, 28, offen=True)
        kiste('dunkel', x - 0.14, 0.42, z + 0.34, x + 0.14, 0.62, z + 0.4, r=0.01)
        for d in (-0.06, 0.02):
            kiste('h_glut', x + d, 0.47, z + 0.4, x + d + 0.04, 0.5, z + 0.404, r=0)
        liegend('messing', [(0.085, 0), (0.09, 0.015), (0.08, 0.03)], x, 1.0, z + 0.37, 20)
        liegend('weiss', [(0.07, 0), (0.07, 0.006)], x, 1.0, z + 0.4, 20)
        rohr('dunkel', [(x, 1.0, z + 0.408), (x + 0.035, 1.035, z + 0.408)], 0.005, seg=4)
    for mat, rad, punkte in (('h_leder', 0.035, [(x - 0.12, 1.5, z), (x - 0.12, 2.32, z), (x - 0.12, 2.32, -4.3), (0.06, 2.32, -4.3)]),
                             ('messing', 0.028, [(x + 0.14, 1.48, z), (x + 0.14, 2.24, z), (5.13, 2.24, z), (5.13, 2.24, -3.3), (5.13, 0.0, -3.3)])):
        for p, q in zip(punkte, punkte[1:]):                                        # jedes gerade Stück einzeln: sonst fängt der Quader die Luft ein
            with ding('truby', von=(3.5, -3.0), frei=True, plus=0.0):
                rohr(mat, [p, q], rad, seg=10)
                kugel(mat, rad * 1.15, *q, seg=10, ringe=6)
    with ding('truby', von=(3.5, -3.0), frei=True):                                  # Absperrhahn mit rotem Handrad
        liegend('h_rot', [(0.07, 0), (0.07, 0.014)], x - 0.12, 1.9, z + 0.06, 16, scharf=30)
        rohr('messing', [(x - 0.12, 1.9, z + 0.01), (x - 0.12, 1.9, z + 0.07)], 0.014, seg=8)


def treppe():
    n, z_u, z_o, x1, x2 = 12, -0.95, -3.15, 4.32, 5.02
    dz, dy = (z_u - z_o) / n, 2.45 / n
    for block in range(4):
        with ding('lestnitsa', von=(3.4, -1.7), frei=True):
            for i in range(block * 3, block * 3 + 3):
                z = z_u - i * dz
                kiste('h_holz', x1, (i + 1) * dy - 0.045, z - dz - 0.05, x2, (i + 1) * dy, z, r=0.006)
    for k in range(12):                                                            # Wangen stufenweise
        with ding('lestnitsa', von=(3.4, -1.7), frei=True, plus=0.0):
            for x in (x1 - 0.015, x2 + 0.015):
                rohr('h_holz_dunkel', [(x, k * dy + 0.01 if k else 0.04, z_u - k * dz - 0.02), (x, (k + 1) * dy - 0.05, z_u - (k + 1) * dz - 0.02)], 0.035, seg=4)
    with ding('lestnitsa', von=(3.4, -1.7), frei=True):
        for i in (0, 4, 8):
            z = z_u - (i + 0.5) * dz
            rohr('h_holz_dunkel', [(x1 - 0.02, (i + 1) * dy, z), (x1 - 0.02, (i + 1) * dy + 0.85, z)], 0.022, seg=8)
    for k in range(16):
        with ding('lestnitsa', von=(3.4, -1.7), frei=True, plus=0.0):
            a, b = 0.5 + k * 0.5, 1.0 + k * 0.5
            rohr('h_holz', [(x1 - 0.02, dy * (a + 0.5) + 0.85, z_u - a * dz), (x1 - 0.02, dy * (b + 0.5) + 0.85, z_u - b * dz)], 0.032, seg=10)
    hindernis(4.28, -3.2, 5.2, -0.95)
    with ding('korobki', von=(3.4, -2.6), frei=True):                               # unter der Treppe
        karton(4.42, 0.0, -3.15, 0.66, 0.42, 0.45, 'karton_raznoe')
        karton(4.5, 0.428, -3.12, 0.5, 0.34, 0.4, 'karton_zima')
    with ding('chemodan', von=(3.4, -2.4), frei=True):
        kiste('h_leder', 4.5, 0.0, -2.62, 5.1, 0.42, -2.34, r=0.04, seg=2)
        for x in (4.62, 4.98):
            kiste('h_holz_dunkel', x - 0.025, -0.002, -2.625, x + 0.025, 0.424, -2.335, r=0.006)
        rohr('dunkel', [(4.72, 0.42, -2.48), (4.73, 0.47, -2.48), (4.87, 0.47, -2.48), (4.88, 0.42, -2.48)], 0.012, seg=8, rund=0.03)


def waschecke(r):
    # Waschmaschine an der Westwand unter dem Fenster
    x2, z1, z2 = 0.66, -2.66, -2.0
    with ding('stiralnaya', von=(1.6, -2.3)):
        kiste('h_lack', 0.02, 0.04, z1, x2, 0.86, z2, r=0.02, seg=2)
        for z in (z1 + 0.04, z2 - 0.09):
            kiste('dunkel', 0.06, 0, z, x2 - 0.04, 0.045, z + 0.05, r=0)
        zm = (z1 + z2) / 2
        liegend('h_grau', [(0.21, 0), (0.215, 0.025), (0.17, 0.05), (0.155, 0.02)], x2 - 0.004, 0.4, zm, 28, achse='x', offen=True)
        liegend('dunkel', [(0.158, 0), (0.158, 0.008)], x2 - 0.002, 0.4, zm, 28, achse='x')
        schlauch('h_blau', [(x2 + 0.012, 0.3, zm - 0.09, 0.03), (x2 + 0.012, 0.33, zm, 0.05), (x2 + 0.012, 0.29, zm + 0.08, 0.035)], seg=10, flach=0.6)
        bild('bedienung', (x2 + 0.002, 0.68, z2 - 0.03), (x2 + 0.002, 0.68, z1 + 0.03), (x2 + 0.002, 0.82, z1 + 0.03), (x2 + 0.002, 0.82, z2 - 0.03))
    with ding('poroshok', von=(1.6, -2.3), frei=True):
        kiste('h_blau', 0.08, 0.862, -2.6, 0.24, 1.14, -2.38, r=0.008)
        bild('pulver', (0.242, 0.875, -2.39), (0.242, 0.875, -2.59), (0.242, 1.128, -2.59), (0.242, 1.128, -2.39))
    with ding('kot', von=(1.6, -2.3), frei=True):                                    # Barsik sitzt auf der warmen Maschine
        katze(0.36, 0.862, -2.17, 90)
    with ding('korzina', von=(1.7, -1.6)):
        dreh('h_korb', [(0.19, 0), (0.23, 0.16), (0.245, 0.34), (0.225, 0.34), (0.21, 0.24), (0, 0.22)], 0.5, 0, -1.62, 22)
        dreh('h_korb', [(0.252, 0.32), (0.252, 0.36)], 0.5, 0, -1.62, 22, offen=True)
    with ding('korzina', von=(1.7, -1.6), frei=True):
        for i, (m, dx, dz) in enumerate((('h_waesche', -0.07, 0.04), ('h_petrol', 0.07, -0.02), ('h_rosa', -0.02, -0.08), ('h_waesche', 0.03, 0.08))):
            schlauch(m, [(0.5 + dx - 0.11, 0.29, -1.62 + dz, 0.05), (0.5 + dx, 0.34 + i * 0.012, -1.62 + dz, 0.08), (0.5 + dx + 0.1, 0.3, -1.62 + dz + 0.03, 0.05)], seg=9)
    # Wäscheleine quer vor der Westwand
    lx, ly = 0.42, 1.86
    with ding('veryovka', von=(1.7, -2.3), frei=True):
        rohr('h_creme', [(lx, ly + 0.03, -3.55), (lx, ly - 0.015, -2.3), (lx, ly + 0.03, -0.75)], 0.006, seg=5)
        for z in (-3.55, -0.75):
            rohr('dunkel', [(0.0, ly + 0.03, z), (lx + 0.02, ly + 0.03, z)], 0.008, seg=6)

    def leine(z):
        return ly - 0.015 + 0.045 * (abs(z + 2.3) / 1.4)

    def klammer(z):
        kiste('h_eiche', lx - 0.035, leine(z) - 0.02, z - 0.016, lx + 0.065, leine(z) + 0.07, z + 0.016, r=0.004)
    with ding('rubashka', von=(1.7, -3.0), frei=True):
        z = -3.15
        kiste('h_blau', lx - 0.008, 1.23, z - 0.2, lx + 0.008, leine(z) - 0.03, z + 0.2, r=0.004)
        for yy in (1.3, 1.4, 1.5, 1.6, 1.7):
            kugel('weiss', 0.011, lx + 0.012, yy, z, seg=8, ringe=5)
    for s in (-1, 1):
        for p, q in (((leine(-3.15) - 0.07, 0.19), (1.62, 0.27)), ((1.62, 0.27), (1.4, 0.3))):
            with ding('rubashka', von=(1.7, -3.0), frei=True, plus=0.0):
                schlauch('h_blau', [(lx, p[0], -3.15 + s * p[1], 0.033), (lx, q[0], -3.15 + s * q[1], 0.03)], seg=8, flach=0.35)
    for d in (-0.2, 0.2):
        with ding('prishchepki', von=(1.7, -3.0), frei=True):
            klammer(-3.15 + d * 0.95)
    for z, m in ((-2.45, 'h_rot'), (-2.2, 'h_senf'), (-1.95, 'h_gruen')):            # drei Socken, keine zwei gleich
        with ding('noski', von=(1.7, -2.3), frei=True):
            schlauch(m, [(lx, leine(z) - 0.03, z, 0.042), (lx, leine(z) - 0.22, z, 0.038)], seg=9, flach=0.5)
            dreh('h_waesche', [(0.043, 0), (0.043, 0.022)], lx, leine(z) - 0.09, z, 10, offen=True)
        with ding('noski', von=(1.7, -2.3), frei=True, plus=0.0):
            schlauch(m, [(lx, leine(z) - 0.23, z, 0.036), (lx, leine(z) - 0.27, z + 0.04, 0.034), (lx, leine(z) - 0.28, z + 0.1, 0.026)], seg=9, flach=0.5)
        with ding('prishchepki', von=(1.7, -2.3), frei=True):
            klammer(z)
    with ding('noski', von=(3.5, -3.0), frei=True):                                  # der zweite grüne Socken: um das Rohr über dem Kessel gebunden
        dreh('h_gruen', [(0.05, 0), (0.064, 0.02), (0.06, 0.06), (0.066, 0.1), (0.05, 0.125)], 4.38, 1.62, -3.92, 14)
        kugel('h_gruen', 0.036, 4.34, 1.68, -3.855, seg=10, ringe=7)
        schlauch('h_gruen', [(4.34, 1.68, -3.85, 0.03), (4.31, 1.6, -3.83, 0.036), (4.3, 1.5, -3.825, 0.034), (4.27, 1.45, -3.8, 0.028)], seg=9, flach=0.6)
        schlauch('h_waesche', [(4.36, 1.68, -3.85, 0.03), (4.4, 1.6, -3.83, 0.036), (4.41, 1.55, -3.825, 0.037)], seg=9, flach=0.6)
    with ding('prostynya', von=(1.7, -1.3), frei=True):
        for i in range(7):
            a = -1.62 + i * 0.11
            kiste('h_waesche', lx - 0.012 + (i % 2) * 0.022, 0.9, a, lx + (i % 2) * 0.022, leine(a + 0.055) + 0.004, a + 0.118, r=0.004)


def katze(x, y, z, ry):
    """Sitzender Kater (rot), schaut bei ry=0 nach Süden."""
    with kit.gruppe((x, y, z), ry):
        schlauch('h_fell', [(x, y + 0.02, z - 0.05, 0.085), (x, y + 0.11, z - 0.03, 0.1), (x, y + 0.21, z + 0.02, 0.07), (x, y + 0.26, z + 0.04, 0.05)], seg=14)
        kugel('h_fell', 0.072, x, y + 0.31, z + 0.055, sy=0.9, seg=14, ringe=9)
        for d in (-0.04, 0.04):
            dreh('h_fell', [(0.027, 0), (0.0, 0.052)], x + d, y + 0.355, z + 0.05, 6)
            kugel('pv_gurke', 0.011, x + d * 0.65, y + 0.322, z + 0.118, seg=8, ringe=5)
            schlauch('h_fell', [(x + d, y + 0.13, z + 0.05, 0.026), (x + d, y + 0.02, z + 0.09, 0.025)], seg=8)
            kugel('h_waesche', 0.028, x + d, y + 0.02, z + 0.1, sy=0.6, seg=8, ringe=5)
        kugel('h_waesche', 0.03, x, y + 0.29, z + 0.115, sy=0.7, seg=10, ringe=6)
        kugel('h_rosa', 0.009, x, y + 0.302, z + 0.143, seg=8, ringe=5)
        schlauch('h_fell', [(x + 0.02, y + 0.03, z - 0.12, 0.03), (x + 0.13, y + 0.025, z - 0.07, 0.027), (x + 0.135, y + 0.025, z + 0.06, 0.024), (x + 0.07, y + 0.02, z + 0.12, 0.012)], seg=8)


def suedwand(r):
    # Werkzeugschrank in der Südwestecke, eine Tür offen
    with ding('instrumenty', von=(1.2, -1.5)):
        kiste('h_holz_dunkel', 0.145, 0.09, -0.036, 1.055, 1.93, -0.018, r=0)
        for x in (0.12, 1.05):
            kiste('h_holz_dunkel', x, 0.0, -0.32, x + 0.03, 1.95, -0.012, r=0.004)
        for y in (0.08, 0.55, 1.92):
            kiste('h_holz_dunkel', 0.148, y, -0.314, 1.052, y + 0.03, -0.014, r=0.004)
        kiste('h_holz', 0.15, 0.11, -0.342, 1.05, 0.55, -0.322, r=0.008); kugel('messing', 0.018, 0.6, 0.33, -0.355, seg=8, ringe=5)
    with ding('instrumenty', von=(1.2, -1.5), frei=True):
        hammer(0.3, 1.66, -0.075)
        saege(0.62, 1.5, -0.06)
        for i, m in enumerate(('h_rot', 'h_senf', 'h_blau')):
            x = 0.24 + i * 0.1
            zylinder(m, 0.022, 0.11, x, 1.17, -0.07, 10); rohr('stahl', [(x, 1.17, -0.07), (x, 1.02, -0.07)], 0.008, seg=6)
        rohr('stahl', [(0.62, 1.2, -0.06), (0.72, 1.02, -0.06)], 0.012, seg=8); rohr('stahl', [(0.72, 1.2, -0.06), (0.62, 1.02, -0.06)], 0.012, seg=8)
        rohr('h_rot', [(0.65, 1.07, -0.075), (0.6, 0.98, -0.075)], 0.014, seg=8); rohr('h_rot', [(0.69, 1.07, -0.075), (0.74, 0.98, -0.075)], 0.014, seg=8)
        kiste('h_rot', 0.22, 0.58, -0.29, 0.66, 0.76, -0.07, r=0.015); rohr('dunkel', [(0.34, 0.76, -0.18), (0.34, 0.83, -0.18), (0.54, 0.83, -0.18), (0.54, 0.76, -0.18)], 0.012, seg=8, rund=0.03)
        for x, m in ((0.79, 'h_blau'), (0.95, 'h_gruen')):
            zylinder(m, 0.075, 0.16, x, 0.58, -0.17, 14); zylinder('stahl', 0.078, 0.018, x, 0.74, -0.17, 14)
    with ding('instrumenty', von=(1.2, -1.5), frei=True):                                  # offene Schranktür
        with kit.gruppe((0.135, 0, -0.33), 62):
            kiste('h_holz', 0.135, 0.6, -0.35, 0.585, 1.9, -0.325, r=0.006)
            kiste('h_eiche', 0.2, 0.7, -0.357, 0.52, 1.8, -0.35, r=0.004)
            kugel('messing', 0.016, 0.54, 1.25, -0.365, seg=8, ringe=5)
    # Ski, Stöcke, Schlitten: schräg lehnende Dinge in Abschnitten
    def schraeg(wort, mat, x, p, q, rad, seg, n):
        for k in range(n):
            u, v = k / n, (k + 1) / n
            with ding(wort, von=(1.7, -1.5), frei=True, plus=0.0):
                rohr(mat, [(x, p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u), (x, p[0] + (q[0] - p[0]) * v, p[1] + (q[1] - p[1]) * v)], rad, seg=seg)
    for x in (1.38, 1.55):
        schraeg('lyzhi', 'h_rot', x, (0.02, -0.2), (1.83, -0.04), 0.034, 6, 6)
        with ding('lyzhi', von=(1.7, -1.5), frei=True):
            rohr('h_rot', [(x, 1.83, -0.04), (x, 1.91, -0.07), (x, 1.95, -0.14)], 0.034, seg=6, rund=0.08)
            kiste('dunkel', x - 0.035, 0.82, -0.19, x + 0.035, 1.0, -0.115, r=0.006)
    for x in (1.71, 1.83):
        schraeg('palki', 'alu', x, (0.02, -0.2), (1.22, -0.064), 0.009, 8, 5)
        schraeg('palki', 'dunkel', x, (1.22, -0.064), (1.36, -0.047), 0.017, 8, 1)
        with ding('palki', von=(1.7, -1.5), frei=True):
            zylinder('dunkel', 0.055, 0.008, x, 0.09, -0.19, 12)
    with ding('sanki', von=(2.4, -1.5), frei=True):                                   # Schlitten hängt quer an der Wand, von der Seite zu sehen
        for z in (-0.05, -0.19):
            rohr('dunkel', [(2.74, 0.78, z), (2.2, 0.78, z), (2.1, 0.82, z), (2.07, 0.92, z), (2.11, 1.0, z), (2.2, 1.02, z)], 0.016, seg=8, rund=0.07)
            for x in (2.3, 2.66):
                rohr('dunkel', [(x, 0.79, z), (x - 0.02, 0.98, z)], 0.012, seg=6)
            kiste('h_rot', 2.2, 0.97, z - 0.016, 2.76, 1.02, z + 0.016, r=0.006)
        for i in range(5):
            x = 2.23 + i * 0.108
            kiste(('h_eiche', 'h_rot')[i % 2], x, 1.022, -0.205, x + 0.085, 1.045, -0.035, r=0.006)
        rohr('h_creme', [(2.09, 0.93, -0.2), (1.98, 0.66, -0.17), (2.13, 0.58, -0.16), (2.2, 0.85, -0.2)], 0.007, seg=5, rund=0.08)
        rohr('dunkel', [(2.55, 1.04, -0.0), (2.55, 1.13, -0.05)], 0.009, seg=5)
    r.bild('plakat', 'S', 2.3, 1.5, 0.44, 0.58, wort='plakat', rahmen='h_holz_dunkel')
    with ding('shchitok', von=(2.6, -1.4), frei=True):                                # Sicherungskasten neben der Tür
        kiste('h_grau', 2.6, 1.45, -0.09, 2.86, 1.83, -0.005, r=0.01)
        bild('schild', (2.83, 1.63, -0.0915), (2.63, 1.63, -0.0915), (2.63, 1.81, -0.0915), (2.83, 1.81, -0.0915))
        for i in range(4):
            x = 2.65 + i * 0.047
            kiste('dunkel', x, 1.5, -0.102, x + 0.025, 1.57, -0.088, r=0.003)


def hammer(x, y, z):
    rohr('h_eiche', [(x, y, z), (x, y - 0.28, z)], 0.016, seg=8)
    kiste('stahl', x - 0.07, y - 0.015, z - 0.025, x + 0.07, y + 0.04, z + 0.025, r=0.008)


def saege(x, y, z):
    for i in range(10):
        a = x + i * 0.035
        kiste('stahl', a, y + 0.06 - 0.004 * (10 - i), z - 0.003, a + 0.036, y + 0.13, z + 0.003, r=0)
    kiste('h_holz', x + 0.33, y + 0.035, z - 0.018, x + 0.42, y + 0.165, z + 0.018, r=0.02, seg=2)


def mitte():
    # Hocker mit dem angebrochenen Glas
    x, z = 1.55, -3.05
    with ding('taburetka', von=(1.7, -2.0)):
        kiste('h_weissholz', x - 0.18, 0.43, z - 0.18, x + 0.18, 0.47, z + 0.18, r=0.01)
        for dx in (-0.15, 0.11):
            for dz in (-0.15, 0.11):
                kiste('h_weissholz', x + dx, 0, z + dz, x + dx + 0.04, 0.435, z + dz + 0.04, r=0.004)
    with ding('varenye', von=(1.7, -2.0), frei=True):
        dreh('pv_himbeer', [(0.05, 0), (0.064, 0.02), (0.064, 0.085), (0.0, 0.08)], x - 0.04, 0.471, z, 16, scharf=60)
        dreh('pv_glas', [(0.064, 0.085), (0.064, 0.125), (0.056, 0.15), (0.05, 0.15)], x - 0.04, 0.471, z, 16, offen=True)
        dreh_bild('et_malina', [(0.067, 0.025), (0.067, 0.075)], x - 0.04, 0.471, z, 20, mat='w_bilder')
    with ding('lozhka', von=(1.7, -2.0), frei=True):
        kugel('alu', 0.034, x + 0.12, 0.485, z + 0.12, sy=0.4, seg=12, ringe=7)
        rohr('alu', [(x + 0.09, 0.481, z + 0.125), (x - 0.08, 0.481, z + 0.14)], 0.01, seg=8)
    # Kartoffelkiste und Mehlsack vor dem Kessel
    bx1, bx2, bz1, bz2 = 3.0, 3.72, -3.72, -3.24
    with ding('kartoshka', von=(3.0, -2.2)):
        for y in (0.03, 0.15, 0.27):
            for z0 in (bz1, bz2 - 0.02):
                kiste('h_brett', bx1, y, z0, bx2, y + 0.09, z0 + 0.02, r=0.004)
            for x0 in (bx1, bx2 - 0.02):
                kiste('h_brett', x0, y, bz1 + 0.021, x0 + 0.02, y + 0.09, bz2 - 0.021, r=0.004)
        for x0 in (bx1 + 0.022, bx2 - 0.062):
            for z0 in (bz1 + 0.022, bz2 - 0.062):
                kiste('h_holz', x0, 0, z0, x0 + 0.04, 0.38, z0 + 0.04, r=0.004)
        kiste('h_holz_dunkel', bx1 + 0.03, 0.02, bz1 + 0.03, bx2 - 0.03, 0.2, bz2 - 0.03, r=0)
    with ding('kartoshka', von=(3.0, -2.2), frei=True):
        for i in range(48):
            x0, z0 = RND.uniform(bx1 + 0.08, bx2 - 0.08), RND.uniform(bz1 + 0.08, bz2 - 0.08)
            h = 0.23 + (i // 16) * 0.045 + RND.uniform(0, 0.03)
            kugel('pv_kartoffel', RND.uniform(0.042, 0.058), x0, h, z0, sy=0.72, seg=9, ringe=6)
        for x0, z0 in ((2.88, -3.12), (3.1, -3.08)):
            kugel('pv_kartoffel', 0.05, x0, 0.036, z0, sy=0.72, seg=9, ringe=6)
    with ding('meshok', von=(3.6, -2.2)):
        dreh('h_creme', [(0.16, 0), (0.2, 0.1), (0.19, 0.32), (0.13, 0.46), (0.06, 0.52), (0.1, 0.6), (0, 0.57)], 3.98, 0, -3.42, 18, scharf=70)
        dreh('h_leder', [(0.066, 0.505), (0.066, 0.535)], 3.98, 0, -3.42, 14, offen=True)
        bild('mehl', (3.88, 0.15, -3.213), (4.08, 0.15, -3.213), (4.08, 0.31, -3.217), (3.88, 0.31, -3.217))


def kleines(r):
    with ding('vedro', von=(1.7, -1.3)):
        dreh('stahl', [(0.11, 0), (0.15, 0.27), (0.138, 0.27), (0.102, 0.02), (0, 0.02)], 0.95, 0, -0.8, 20, scharf=50)
        rohr('dunkel', [(0.8, 0.265, -0.8), (0.84, 0.36, -0.72), (0.95, 0.385, -0.69), (1.06, 0.36, -0.72), (1.1, 0.265, -0.8)], 0.006, seg=5, rund=0.05)
    with ding('shvabra', von=(3.6, -1.3), frei=True):                                # Wischmopp neben der Treppe
        rohr('h_eiche', [(4.12, 0.1, -0.22), (4.14, 1.5, -0.035)], 0.016, seg=8)
        kiste('h_grau', 3.98, 0.02, -0.3, 4.28, 0.1, -0.17, r=0.02)
        for i in range(9):
            schlauch('h_waesche', [(4.0 + i * 0.033, 0.07, -0.24, 0.016), (3.98 + i * 0.038, 0.02, -0.33, 0.012)], seg=6)
    mx, mz = 2.55, -3.18
    with ding('mysh', von=(2.5, -2.0), frei=True):
        schlauch('h_grau', [(mx - 0.07, 0.035, mz, 0.022), (mx - 0.03, 0.045, mz, 0.045), (mx + 0.03, 0.04, mz, 0.035), (mx + 0.08, 0.03, mz, 0.01)], seg=10)
        for d in (-0.025, 0.025):
            kugel('h_rosa', 0.018, mx + 0.025, 0.083, mz + d, seg=8, ringe=5)
            kugel('dunkel', 0.006, mx + 0.062, 0.047, mz + d * 0.6, seg=6, ringe=4)
        rohr('h_rosa', [(mx - 0.08, 0.02, mz), (mx - 0.14, 0.008, mz + 0.04), (mx - 0.2, 0.008, mz + 0.01)], 0.004, seg=4, rund=0.03)
    with ding('myshelovka', von=(2.5, -1.9), frei=True):
        kiste('h_eiche', 2.7, 0.0, -2.95, 2.9, 0.022, -2.83, r=0.004)
        rohr('stahl', [(2.73, 0.026, -2.94), (2.79, 0.075, -2.94), (2.79, 0.075, -2.84), (2.73, 0.026, -2.84)], 0.004, seg=4)
        rohr('stahl', [(2.79, 0.03, -2.89), (2.86, 0.03, -2.89)], 0.003, seg=4)
    with ding('syr', von=(2.5, -1.9), frei=True):
        dreh('h_senf', [(0.05, 0), (0.05, 0.05)], 2.9, 0.0, -2.76, 3, scharf=20)
    with ding('fonarik', von=(3.0, -2.2), frei=True):                                # Taschenlampe auf dem Kistenrand
        liegend('h_rot', [(0.028, 0), (0.028, 0.13), (0.045, 0.165), (0.048, 0.2)], 3.12, 0.41, -3.25, 14, achse='x')
        liegend('h_schirm', [(0.04, 0), (0.04, 0.004)], 3.32, 0.41, -3.25, 14, achse='x')
    with ding('rozetka', frei=True):
        r.q('h_lack', 'W', -1.2, -1.11, 0.95, 1.04, 0, 0.02)
        for s in (-0.014, 0.014):
            r.q('dunkel', 'W', -1.155 + s - 0.005, -1.155 + s + 0.005, 0.99, 1.0, 0.018, 0.023, r=0)
