"""Sauna (Modul sauna), 5,0 × 4,0 m: links die Schwitzkabine aus Holz (Liegebänke in Stufen, Ofen mit Steinen und Glut), rechts der Vorraum
(Bank, Bademäntel, Teetisch mit Samowar, Dusche, Tauchbottich). Dazwischen eine Trennwand mit offenem Durchgang."""
import math
import random

from mathutils import Matrix

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, dreh_bild, kiste, kugel, material, rohr, schlauch, zylinder

AUGEN = [(0.4, -3.7, 2.4, -0.3), (2.9, -3.7, 4.7, -0.3), (2.3, -2.3, 3.0, -1.1)]
RASTER = 0.42
MITTEL = 0.6
WELT = (0.05, 0.055, 0.07)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
RND = random.Random(4)
TX1, TX2 = 2.6, 2.72                                              # Trennwand
OZ1, OZ2 = -2.35, -1.05                                           # Durchgang


def bau():
    stoffe.alles(); kit.tafel('sauna')
    material('sa_wand', '#e3ecea', 'korn', 0.5, glanz=0.25, rau=0.7)
    material('sa_stein', '#77736d', 'beton', 0.5, glanz=0.2, rau=0.7)
    material('sa_wasser', '#4f8c96', glanz=1.0, rau=0.04)
    material('sa_filz', '#b9a58a', 'korn', 0.15)
    r = Raum(5.0, 4.0, 2.4, waende='sa_wand', boden='h_fliese', decke='h_decke', stuck=False, leiste=None, rahmen='h_eiche', tuer='h_eiche',
             fenster=[('N', 0.75, 1.45, 1.5, 1.95)], tueren=[('S', 3.25, 4.15, 2.05)], fensterlicht=0.8, aussicht='abend')
    r.schalter('S', 3.05, 1.15)
    verkleidung(r); trennwand(r); baenke(); ofen(); kabine_kram()
    vorraum(r); teetisch(); dusche(r); bottich()
    lampen()
    aufhellung(r, 12)


def _liegend(x, y, z, achse='z'):
    m = Matrix.Rotation(math.radians(90), 4, 'X' if achse == 'z' else 'Y')
    return Matrix.Translation(w.P(x, y, z)) @ m @ Matrix.Translation(-w.P(x, 0, 0))


def liegend(mat, profil, x, y, z, seg=16, achse='z', **kw):
    o = dreh(mat, profil, x, 0, 0, seg, **kw)
    o.data.transform(_liegend(x, y, z, achse))
    return o


def verkleidung(r):
    """Holz innen in der Kabine: Nord (um das Fenster), West, Süd, Decke."""
    with ding('stena', frei=True, plus=0.0):
        d = 0.022
        kiste('h_brett', 0.0, 0.0, -4.0, 0.68, 2.3, -4.0 + d, r=0)
        kiste('h_brett', 1.52, 0.0, -4.0, TX1, 2.3, -4.0 + d, r=0)
        kiste('h_brett', 0.682, 0.0, -4.0, 1.518, 1.45, -4.0 + d, r=0)
        kiste('h_brett', 0.682, 2.02, -4.0, 1.518, 2.3, -4.0 + d, r=0)
        kiste('h_brett', 0.0, 0.0, -3.976, d, 2.3, -0.024, r=0)
        kiste('h_brett', 0.0, 0.0, -0.022, TX1, 2.3, 0.0, r=0)
    with ding('potolok', frei=True, plus=0.0):
        kiste('h_brett', 0.0, 2.3, -4.0, TX1, 2.33, 0.0, r=0)
        for z in (-3.2, -2.0, -0.8):
            kiste('h_holz', 0.022, 2.24, z - 0.05, TX1 - 0.002, 2.298, z + 0.05, r=0.008)


def trennwand(r):
    for z1, z2 in ((-4.0, OZ1), (OZ2, 0.0)):
        with ding('peregorodka', plus=0.0):
            kiste('sa_wand', TX1 + 0.022, 0.0, z1, TX2, 2.4, z2, r=0)
            kiste('h_brett', TX1, 0.0, z1 + 0.001, TX1 + 0.02, 2.3, z2 - 0.001, r=0)
    with ding('peregorodka', frei=True, plus=0.0):
        kiste('sa_wand', TX1 + 0.022, 2.02, OZ1, TX2, 2.4, OZ2, r=0)
        kiste('h_brett', TX1, 2.02, OZ1, TX1 + 0.02, 2.3, OZ2, r=0)
        for z in (OZ1 - 0.01, OZ2 - 0.07):
            kiste('h_eiche', TX1 - 0.012, 0.0, z, TX2 + 0.012, 2.004, z + 0.08, r=0.01)
        kiste('h_eiche', TX1 - 0.018, 2.0, OZ1 - 0.016, TX2 + 0.018, 2.09, OZ2 + 0.016, r=0.01)
    r_bild = (TX2 + 0.004)
    with ding('nadpis', von=(3.8, -1.7), frei=True):                                # „С лёгким паром!“ über dem Durchgang
        kiste('h_holz', TX2, 2.11, -2.22, TX2 + 0.022, 2.37, -1.18, r=0.006)
        bild('spruch', (r_bild + 0.02, 2.13, -1.2), (r_bild + 0.02, 2.13, -2.2), (r_bild + 0.02, 2.35, -2.2), (r_bild + 0.02, 2.35, -1.2))
    with ding('pravila', von=(3.9, -0.8), frei=True):                               # Regeln des Opas
        kiste('h_holz', TX2, 1.05, -0.88, TX2 + 0.02, 1.95, -0.16, r=0.006)
        x = TX2 + 0.022
        bild('pravila', (x, 1.09, -0.2), (x, 1.09, -0.84), (x, 1.91, -0.84), (x, 1.91, -0.2))
    with ding('zerkalo', von=(3.6, -3.0), frei=True):
        kiste('h_eiche', TX2, 0.98, -3.3, TX2 + 0.025, 1.92, -2.6, r=0.01)
        kiste('spiegel', TX2 + 0.022, 1.04, -3.24, TX2 + 0.028, 1.86, -2.66, r=0)


def baenke():
    # obere Liege an der Westwand, untere davor; an der Nordwand eine kurze obere
    with ding('polok', von=(1.8, -2.0)):
        for i in range(5):
            x = 0.03 + i * 0.116
            kiste('h_eiche', x, 0.92, -3.95, x + 0.1, 0.965, -0.5, r=0.008)
        for z in (-3.6, -2.3, -0.9):
            kiste('h_holz', 0.04, 0.84, z, 0.6, 0.92, z + 0.07, r=0.004)
            kiste('h_holz', 0.52, 0.0, z + 0.008, 0.59, 0.84, z + 0.062, r=0.004)
    with ding('polok', von=(1.8, -2.0), frei=True):
        for i in range(4):
            z = -3.96 + i * 0.116
            kiste('h_eiche', 0.62, 0.92, z, 1.62, 0.965, z + 0.1, r=0.008)
        kiste('h_holz', 1.54, 0.0, -3.56, 1.61, 0.92, -3.49, r=0.004)
    with ding('skameyka', von=(1.9, -1.4)):
        for i in range(4):
            x = 0.64 + i * 0.116
            kiste('h_eiche', x, 0.43, -3.45, x + 0.1, 0.475, -0.6, r=0.008)
        for z in (-3.4, -2.05, -0.72):
            kiste('h_holz', 0.65, 0.36, z, 1.09, 0.43, z + 0.06, r=0.004)
            for x in (0.66, 1.02):
                kiste('h_holz', x, 0.0, z + 0.006, x + 0.05, 0.36, z + 0.054, r=0.004)
    with ding('stena', frei=True, plus=0.0):                                        # Rückenlehne
        for y in (1.25, 1.42):
            kiste('h_eiche', 0.024, y, -3.3, 0.06, y + 0.08, -0.6, r=0.006)


def ofen():
    x1, x2, z1, z2 = 1.78, 2.5, -3.94, -3.24
    with ding('pech', von=(1.7, -2.2)):
        kiste('dunkel', x1 + 0.04, 0.1, z1 + 0.04, x2 - 0.04, 0.66, z2 - 0.04, r=0.015, seg=2)
        for x in (x1 + 0.08, x2 - 0.14):
            for z in (z1 + 0.08, z2 - 0.14):
                kiste('dunkel', x, 0, z, x + 0.06, 0.11, z + 0.06, r=0)
        kiste('stahl', x1, 0.66, z1, x2, 0.7, z2, r=0.008)
        kiste('stahl', x1 + 0.13, 0.2, z2 - 0.045, x2 - 0.13, 0.46, z2 - 0.025, r=0.006)
        for x in (x1 - 0.004, x2 - 0.03):
            kiste('stahl', x, 0.7, z1, x + 0.034, 0.84, z2, r=0.004)
        rohr('dunkel', [(x2 - 0.16, 0.68, z1 + 0.14), (x2 - 0.16, 2.29, z1 + 0.14)], 0.065, seg=14)
    with ding('ugli', von=(1.7, -2.2), frei=True):                                  # Glut hinter dem Gitter
        kiste('h_glut', x1 + 0.17, 0.23, z2 - 0.026, x2 - 0.17, 0.43, z2 - 0.022, r=0)
        for i in range(7):
            x = x1 + 0.18 + i * 0.056
            kiste('dunkel', x, 0.21, z2 - 0.022, x + 0.016, 0.45, z2 - 0.014, r=0)
        for i in range(9):
            kugel('h_glut', 0.022, x1 + 0.2 + i * 0.04, 0.245, z2 - 0.028, sy=0.6, seg=8, ringe=5)
    with ding('kamni', von=(1.7, -2.3), frei=True):
        for lage, (y, n) in enumerate(((0.745, 16), (0.815, 11), (0.88, 6))):
            for i in range(n):
                kugel('sa_stein', RND.uniform(0.055, 0.082), RND.uniform(x1 + 0.1, x2 - 0.1 - lage * 0.02), y + RND.uniform(-0.012, 0.012),
                      RND.uniform(z1 + 0.11 + lage * 0.04, z2 - 0.11 - lage * 0.04) + i * 0.0006, sy=0.72, seg=9, ringe=6)
    with ding('ograda', von=(1.6, -2.0)):                                           # Holzgitter um den Ofen
        for x, z in ((1.64, -3.08), (2.54, -3.08), (1.64, -3.5), (1.64, -3.9)):
            kiste('h_holz', x - 0.025, 0, z - 0.025, x + 0.025, 0.86, z + 0.025, r=0.006)
        for y in (0.5, 0.82):
            kiste('h_eiche', 1.62, y, -3.092, 2.57, y + 0.05, -3.065, r=0.006)
            kiste('h_eiche', 1.627, y + 0.052, -3.92, 1.653, y + 0.1, -3.09, r=0.006)
    w.flaechenlicht(2.14, 0.34, -3.19, 0.4, 0.2, (0, 0, 1), 3.5, (1.0, 0.42, 0.12))
    w.flaechenlicht(2.14, 1.05, -3.55, 0.3, 0.3, (-0.6, 0, 0.6), 2.5, (1.0, 0.5, 0.2))


def dauben(wort, mat, x, z, r, h, n, dick, y=0.0, von=None, reifen=(), rr=0.0):
    """Wand aus einzelnen Dauben samt Reifenstücken, jede mit eigener Klickfläche: ein Ring-Quader läge sonst über dem Wasser."""
    p = lambda a, q, yy: (x + q * math.sin(a), yy, z + q * math.cos(a))
    for i in range(n):
        a, b = i * 2 * math.pi / n, (i + 1) * 2 * math.pi / n
        with ding(wort, von=von, frei=True, plus=0.0):
            rohr(mat, [p(a, r, y), p(a, r, y + h)], dick, seg=8)
            for yy in reifen:
                rohr('dunkel', [p(a, rr, y + yy), p(b, rr, y + yy)], 0.008, seg=4)


def eimer(x, z, r=0.15, h=0.28, y=0.0):
    """Holzeimer mit zwei Reifen, Wasser darin, Bügel."""
    dauben('vedro', 'h_eiche', x, z, r * 0.95, h, 18, 0.019, y, von=(1.8, -1.9), reifen=(h * 0.2, h * 0.74), rr=r * 1.08)
    with ding('vedro', von=(1.8, -1.9)):
        dreh('h_eiche', [(r * 0.85, 0), (r * 0.82, h * 0.12), (0, h * 0.12)], x, y, z, 18, scharf=30)


def kabine_kram():
    eimer(1.42, -2.98)
    buegel = [(1.28, 0.27, -2.98), (1.3, 0.42, -2.93), (1.42, 0.46, -2.9), (1.54, 0.42, -2.93), (1.56, 0.27, -2.98)]
    for p, q in zip(buegel, buegel[1:]):                                            # in Stücken: der Bogen fängt sonst das Wasser ein
        with ding('vedro', von=(1.8, -1.9), frei=True, plus=0.0):
            rohr('dunkel', [p, q], 0.007, seg=5)
    with ding('voda', von=(1.8, -1.9), frei=True):
        zylinder('sa_wasser', 0.118, 0.012, 1.42, 0.25, -2.98, 18, fase=0)
    with ding('kovsh', von=(1.8, -1.9), frei=True):                                 # Schöpfkelle, lehnt im Eimer
        dreh('h_holz', [(0.028, 0), (0.062, 0.025), (0.066, 0.07), (0.056, 0.07), (0.05, 0.03), (0, 0.018)], 1.7, 0.0, -2.75, 16, scharf=50)
        rohr('h_holz', [(1.74, 0.06, -2.73), (1.95, 0.11, -2.62)], 0.014, seg=8)
    with ding('venik', von=(1.9, -1.2), frei=True):                                 # Birkenquast auf der Bank
        venik(0.85, 0.54, -1.15, 0)
    with ding('venik', von=(1.8, -1.0), frei=True):                                 # zweiter hängt an der Südwand
        rohr('messing', [(2.15, 1.75, -0.022), (2.15, 1.75, -0.08)], 0.009, seg=6)
        venik(2.15, 1.55, -0.1, 90)
    with ding('shapka', von=(1.8, -2.4), frei=True):
        filzhut(0.34, 0.965, -0.76)
    with ding('polotentse', von=(1.8, -1.5), frei=True):                            # gefaltetes Tuch auf der oberen Liege
        kiste('h_waesche', 0.1, 0.967, -1.5, 0.52, 1.02, -1.02, r=0.02, seg=2); kiste('h_rot', 0.098, 0.985, -1.42, 0.522, 1.003, -1.36, r=0)
    with ding('termometr', von=(1.7, -3.0), frei=True):
        z = -3.0
        liegend('h_eiche', [(0.14, 0), (0.14, 0.03)], TX1 - 0.03, 1.62, z, 24, achse='x', scharf=30)
        x = TX1 - 0.033
        bild('termometr', (x, 1.51, z - 0.11), (x, 1.51, z + 0.11), (x, 1.73, z + 0.11), (x, 1.73, z - 0.11))
    with ding('pesochnye_chasy', von=(1.6, -2.7), frei=True):
        x, z = TX1 - 0.09, -2.62
        kiste('h_holz', x - 0.07, 1.22, z - 0.1, TX1 - 0.001, 1.245, z + 0.1, r=0.006)
        for y in (1.247, 1.47):
            zylinder('h_eiche', 0.06, 0.018, x, y, z, 16)
        for a in range(3):
            rohr('h_eiche', [(x + 0.045 * math.sin(a * 2.09), 1.26, z + 0.045 * math.cos(a * 2.09)), (x + 0.045 * math.sin(a * 2.09), 1.47, z + 0.045 * math.cos(a * 2.09))], 0.006, seg=6)
        dreh('h_senf', [(0.033, 0), (0.035, 0.02), (0.006, 0.07)], x, 1.268, z, 14)
        dreh('h_creme', [(0.006, 0.07), (0.035, 0.18), (0.031, 0.2)], x, 1.27, z, 14, offen=True)


def venik(x, y, z, grad):
    """Bündel Birkenzweige: Griff hinten (-z bei grad=0), Blätter nach vorn; grad=90 hängt nach unten."""
    with kit.gruppe((x, y, z), grad, achse='x'):
        for i in range(7):
            a = (i - 3) * 0.022
            rohr('h_rinde', [(x, y, z - 0.25), (x + a * 0.5, y + (i % 3) * 0.008, z - 0.05), (x + a * 2.2, y + (i % 2) * 0.02, z + 0.15)], 0.007, seg=5)
        for i in range(42):
            d = RND.uniform(-0.04, 0.24)
            seite = RND.uniform(-1, 1) * (0.05 + max(0, d) * 0.45)
            kit.blatt(x + seite * 0.7, y + RND.uniform(-0.005, 0.035), z + d, RND.uniform(-70, 70), RND.uniform(0.06, 0.1), 0.045, hebung=0.15, bogen=0.3,
                      mat=('h_blatt', 'h_blatt_dunkel')[i % 2], teile=3)
        dreh_o = dreh('h_rot', [(0.028, 0), (0.028, 0.05)], x, 0, 0, 10, offen=True)
        dreh_o.data.transform(_liegend(x, y, z - 0.16))


def filzhut(x, y, z):
    dreh('sa_filz', [(0.15, 0), (0.15, 0.012), (0.1, 0.02), (0.096, 0.09), (0.075, 0.15), (0.035, 0.185), (0, 0.195)], x, y, z, 20, scharf=60)
    dreh('h_rot', [(0.102, 0.028), (0.1, 0.05)], x, y, z, 20, offen=True)


def vorraum(r):
    # Bank an der Ostwand
    with ding('skameyka', von=(3.9, -1.3)):
        for i in range(4):
            x = 4.52 + i * 0.118
            kiste('h_eiche', x, 0.42, -2.42, x + 0.105, 0.465, -0.75, r=0.008)
        for z in (-2.34, -1.66, -0.92):
            kiste('h_holz', 4.55, 0.34, z, 4.97, 0.42, z + 0.06, r=0.004)
            for x in (4.56, 4.9):
                kiste('h_holz', x, 0, z + 0.006, x + 0.05, 0.34, z + 0.054, r=0.004)
    with ding('kot', von=(3.7, -1.2), frei=True):
        katze(4.72, 0.466, -1.05, -90)
    with ding('polotentse', von=(3.8, -1.8), frei=True):                            # Brett mit gerollten Handtüchern
        for i, m in enumerate(('h_waesche', 'h_blau', 'h_waesche', 'h_senf')):
            z = -2.3 + i * 0.2
            liegend(m, [(0.02, 0), (0.085, 0.01), (0.09, 0.3), (0.085, 0.32), (0.02, 0.33)], 4.66, 1.665, z, 16, achse='x', scharf=60)
        liegend('h_waesche', [(0.02, 0), (0.08, 0.01), (0.08, 0.3), (0.02, 0.31)], 4.67, 1.83, -2.0, 16, achse='x', scharf=60)
    with ding('polka', von=(3.8, -1.8), frei=True):
        kiste('h_holz', 4.66, 1.54, -2.45, 4.999, 1.575, -1.45, r=0.006)
        for z in (-2.38, -1.56):
            kiste('h_holz', 4.95, 1.38, z, 4.999, 1.54, z + 0.04, r=0.004)
    for i, (m, x) in enumerate((('h_petrol', 4.38), ('h_rost', 4.76))):             # Bademäntel an der Südwand
        with ding('khalat', von=(4.1, -1.3), frei=True):
            kiste('messing', x - 0.02, 1.76, -0.05, x + 0.02, 1.8, -0.001, r=0.005)
            schlauch(m, [(x, 1.79, -0.065, 0.035), (x, 1.66, -0.085, 0.11), (x, 1.3, -0.085, 0.125), (x, 0.95, -0.09, 0.15), (x, 0.7, -0.09, 0.155)], seg=14, flach=1.0)
            for s in (-1, 1):
                schlauch(m, [(x + s * 0.09, 1.66, -0.11, 0.045), (x + s * 0.15, 1.35, -0.12, 0.042), (x + s * 0.155, 1.1, -0.12, 0.038)], seg=9)
            rohr('h_waesche', [(x - 0.13, 1.15, -0.2), (x, 1.17, -0.25), (x + 0.13, 1.15, -0.2)], 0.016, seg=8, rund=0.05)
    with ding('tapochki', von=(3.8, -1.7), frei=True):
        for z, m in ((-2.2, 'h_rost'), (-1.75, 'h_petrol')):
            for d in (0.0, 0.14):
                w.polster(m, 4.4, 0.013, z + d, 4.66, 0.03, z + d + 0.1, r=0.008, fein=2)
                schlauch(m, [(4.48, 0.035, z + d + 0.05, 0.048), (4.42, 0.04, z + d + 0.05, 0.04)], seg=10, flach=0.8)
    with ding('vesy', von=(3.9, -1.2), frei=True):
        kiste('h_lack', 4.55, 0.0, -0.62, 4.9, 0.05, -0.28, r=0.02, seg=2)
        bild('skala', (4.64, 0.052, -0.34), (4.81, 0.052, -0.34), (4.81, 0.052, -0.4), (4.64, 0.052, -0.4))
    r.bild('bild_banya', 'N', 3.86, 1.8, 0.52, 0.39, wort='kartina', rahmen='h_holz')
    with ding('kovrik', von=(3.6, -1.7), frei=True):
        kiste('h_creme', 3.12, 0.001, -1.25, 4.08, 0.01, -0.45, r=0)
        bild('matte', (3.12, 0.012, -0.45), (4.08, 0.012, -0.45), (4.08, 0.012, -1.25), (3.12, 0.012, -1.25))


def katze(x, y, z, ry):
    """Kater liegt aufrecht sitzend, schaut bei ry=0 nach Süden."""
    with kit.gruppe((x, y, z), ry):
        schlauch('h_fell', [(x, y + 0.02, z - 0.05, 0.085), (x, y + 0.11, z - 0.03, 0.1), (x, y + 0.21, z + 0.02, 0.07), (x, y + 0.26, z + 0.04, 0.05)], seg=14)
        kugel('h_fell', 0.072, x, y + 0.31, z + 0.055, sy=0.9, seg=14, ringe=9)
        for d in (-0.04, 0.04):
            dreh('h_fell', [(0.027, 0), (0.0, 0.052)], x + d, y + 0.355, z + 0.05, 6)
            kugel('h_blatt', 0.011, x + d * 0.65, y + 0.322, z + 0.118, seg=8, ringe=5)
            schlauch('h_fell', [(x + d, y + 0.13, z + 0.05, 0.026), (x + d, y + 0.02, z + 0.09, 0.025)], seg=8)
            kugel('h_waesche', 0.028, x + d, y + 0.02, z + 0.1, sy=0.6, seg=8, ringe=5)
        kugel('h_waesche', 0.03, x, y + 0.29, z + 0.115, sy=0.7, seg=10, ringe=6)
        kugel('h_rosa', 0.009, x, y + 0.302, z + 0.143, seg=8, ringe=5)
        schlauch('h_fell', [(x + 0.02, y + 0.03, z - 0.12, 0.03), (x + 0.13, y + 0.025, z - 0.07, 0.027), (x + 0.135, y + 0.025, z + 0.06, 0.024), (x + 0.07, y + 0.02, z + 0.12, 0.012)], seg=8)


def teetisch():
    xm, zm, y = 3.62, -2.05, 0.66
    with ding('stol', von=(3.6, -1.4), frei=True, plus=0.0):
        zylinder('h_holz', 0.42, 0.035, xm, y - 0.035, zm, 28, fase=0.01)
    with ding('stol', von=(3.6, -1.4)):
        zylinder('h_holz', 0.21, 0.035, xm, 0, zm, 20, fase=0.008)
    with ding('stol', von=(3.6, -1.4), frei=True, plus=0.0):
        zylinder('h_holz', 0.045, y - 0.07, xm, 0.035, zm, 12)
    with ding('samovar', von=(3.6, -1.4), frei=True):
        x, z = 3.64, -1.84
        for teil in ([(0.09, 0), (0.095, 0.02), (0.04, 0.05), (0.05, 0.07)], [(0.05, 0.07), (0.115, 0.11)], [(0.115, 0.11), (0.135, 0.2)], [(0.135, 0.2), (0.125, 0.29)],
                     [(0.125, 0.29), (0.07, 0.33), (0.075, 0.345), (0.045, 0.38), (0.05, 0.43), (0.035, 0.43)]):
            dreh('messing', teil, x, y, z, 24, offen=teil[0][1] > 0 and teil[-1][1] < 0.4, scharf=50)
        for s in (-1, 1):
            griff = [(x + s * 0.12, y + 0.27, z), (x + s * 0.19, y + 0.27, z), (x + s * 0.19, y + 0.17, z), (x + s * 0.13, y + 0.17, z)]
            for p, q in zip(griff, griff[1:]):
                rohr('messing', [p, q], 0.011, seg=8)
        rohr('messing', [(x, y + 0.14, z + 0.12), (x, y + 0.14, z + 0.19), (x, y + 0.11, z + 0.2)], 0.012, seg=8, rund=0.02)
        kugel('dunkel', 0.016, x, y + 0.165, z + 0.17, seg=8, ringe=5)
        rohr('weiss', [(x + 0.045, y + 0.48, z), (x + 0.1, y + 0.5, z), (x + 0.12, y + 0.54, z)], 0.01, seg=8, rund=0.02)
        rohr('weiss', [(x - 0.05, y + 0.515, z), (x - 0.1, y + 0.5, z), (x - 0.05, y + 0.465, z)], 0.008, seg=6, rund=0.02)
        dreh('weiss', [(0.02, 0.43), (0.055, 0.46), (0.06, 0.5), (0.035, 0.535), (0.015, 0.55), (0, 0.555)], x, y, z, 16, scharf=60)
    for x, z in ((3.34, -2.3), (3.92, -2.28)):
        with ding('chashka', von=(3.6, -1.4), frei=True):
            zylinder('weiss', 0.075, 0.008, x, y, z, 18)
            dreh('porzellan', [(0.025, 0), (0.042, 0.02), (0.05, 0.075), (0.044, 0.075), (0.036, 0.025), (0, 0.02)], x, y + 0.008, z, 16, scharf=50)
            rohr('porzellan', [(x + 0.048, y + 0.072, z), (x + 0.078, y + 0.06, z), (x + 0.044, y + 0.03, z)], 0.006, seg=6, rund=0.02)
    with ding('med', von=(3.6, -1.4), frei=True):
        x, z = 3.62, -2.43
        dreh('h_senf', [(0.05, 0), (0.06, 0.02), (0.06, 0.09), (0.045, 0.11)], x, y, z, 16, scharf=60)
        zylinder('h_eiche', 0.052, 0.02, x, y + 0.108, z, 16); dreh_bild('med', [(0.0625, 0.03), (0.0625, 0.075)], x, y, z, 20, mat='w_bilder')
    with ding('varenye', von=(3.6, -1.4), frei=True):
        x, z = 3.92, -1.98
        dreh('weiss', [(0.03, 0), (0.07, 0.03), (0.075, 0.045), (0.065, 0.045), (0, 0.028)], x, y, z, 18, scharf=50)
        zylinder('h_rot', 0.052, 0.018, x, y + 0.024, z, 14, fase=0.006)
    with ding('bubliki', von=(3.6, -1.4), frei=True):
        x, z = 3.62, -2.17
        dreh('h_korb', [(0.07, 0), (0.115, 0.04), (0.105, 0.045), (0.065, 0.015), (0, 0.012)], x, y, z, 18, scharf=50)
        for i, (dx, dz, dy) in enumerate(((-0.04, 0.0, 0.03), (0.04, -0.02, 0.032), (0.0, 0.03, 0.045), (0.015, -0.01, 0.062))):
            rohr('h_eiche', [(x + dx + 0.028 * math.cos(q * 0.628), y + dy + 0.004 * (q % 3), z + dz + 0.028 * math.sin(q * 0.628)) for q in range(11)], 0.012, seg=6)
    with ding('kvas', von=(3.2, -1.8), frei=True):                                  # Krug auf dem Tisch
        x, z = 3.3, -2.05
        dreh('h_holz_dunkel', [(0.055, 0), (0.07, 0.04), (0.07, 0.14), (0.045, 0.2), (0.055, 0.23)], x, y, z, 18, scharf=60)
        rohr('h_holz_dunkel', [(x - 0.06, y + 0.17, z), (x - 0.12, y + 0.15, z), (x - 0.11, y + 0.07, z), (x - 0.065, y + 0.06, z)], 0.01, seg=6, rund=0.03)
        dreh_bild('kvas', [(0.0715, 0.05), (0.0715, 0.13)], x, y, z, 20, mat='w_bilder')


def dusche(r):
    x, z = 3.12, -3.97
    with ding('dush', von=(3.3, -2.7), frei=True):
        rohr('chrom', [(x, 0.9, z), (x, 2.08, z), (x, 2.12, z + 0.25)], 0.016, seg=10, rund=0.07)
        dreh('chrom', [(0.1, 0), (0.095, 0.018), (0.02, 0.045)], x, 2.07, z + 0.25, 20, scharf=40)
        for s in (-1, 1):
            liegend('chrom', [(0.03, 0), (0.03, 0.05)], x + s * 0.1, 1.05, z + 0.0, 12)
            liegend('h_blau' if s < 0 else 'h_rot', [(0.012, 0), (0.012, 0.006)], x + s * 0.1, 1.05, z + 0.05, 10)
        rohr('chrom', [(x - 0.1, 1.05, z + 0.02), (x + 0.1, 1.05, z + 0.02)], 0.014, seg=8)
    with ding('dush', von=(3.3, -2.7), frei=True):
        kiste('h_lack', 2.76, 0.0, -3.99, 3.52, 0.045, -3.3, r=0.015)
        zylinder('stahl', 0.045, 0.006, 3.14, 0.045, -3.65, 14)
    # Hocker mit Waschzeug
    with ding('tazik', von=(3.5, -2.3), frei=True):
        dreh('alu', [(0.13, 0), (0.19, 0.1), (0.205, 0.1), (0.2, 0.112), (0.18, 0.105), (0.125, 0.015), (0, 0.015)], 2.96, 0.43, -3.05, 22, scharf=45)
    with ding('mochalka', von=(3.5, -2.3), frei=True):
        rohr('messing', [(3.66, 1.42, -4.0), (3.66, 1.42, -3.93)], 0.01, seg=6)
        rohr('h_creme', [(3.66, 1.42, -3.94), (3.66, 1.3, -3.93)], 0.006, seg=5)
        for i in range(14):
            kugel('h_senf', 0.045, 3.66 + RND.uniform(-0.05, 0.05), 1.24 + RND.uniform(-0.07, 0.07), -3.93 + i * 0.001, seg=8, ringe=5)
    with ding('mylo', von=(3.0, -2.15), frei=True):
        w.polster('h_rosa', 3.03, 0.432, -2.88, 3.14, 0.475, -2.81, r=0.02, fein=2)
    with ding('taburetka', von=(3.5, -2.3)):
        kiste('h_eiche', 2.76, 0.39, -3.24, 3.22, 0.43, -2.76, r=0.008)
        for x0 in (2.78, 3.16):
            for z0 in (-3.22, -2.82):
                kiste('h_holz', x0, 0, z0, x0 + 0.04, 0.39, z0 + 0.04, r=0.004)


def bottich():
    x, z = 4.42, -3.45
    dauben('kupel', 'h_holz', x, z, 0.487, 0.86, 36, 0.043, von=(3.6, -2.6), reifen=(0.12, 0.44, 0.74), rr=0.532)
    with ding('kupel', von=(3.6, -2.6)):
        dreh('h_holz', [(0.46, 0), (0.46, 0.38), (0, 0.38)], x, 0, z, 28, scharf=30)
    with ding('voda', von=(3.6, -2.6), frei=True):
        zylinder('sa_wasser', 0.462, 0.01, x, 0.825, z, 28, fase=0)
    for s in (-0.15, 0.15):                                                         # kleine Stufenleiter vorn am Bottich, in Abschnitten
        p = lambda u: (x + 0.29 + s, 0.94 * u, z + 0.85 - 0.3 * u)
        for k in range(6):
            with ding('lestnitsa', von=(3.6, -2.0), frei=True, plus=0.0):
                rohr('h_holz_dunkel', [p(k / 6), p((k + 1) / 6)], 0.022, seg=8)
    for i in range(3):
        t = 0.2 + i * 0.22
        for k in range(3):
            with ding('lestnitsa', von=(3.6, -2.0), frei=True, plus=0.0):
                rohr('h_eiche', [(x + 0.14 + 0.3 * k / 3, 0.94 * t, z + 0.85 - 0.3 * t), (x + 0.14 + 0.3 * (k + 1) / 3, 0.94 * t, z + 0.85 - 0.3 * t)], 0.022, seg=8)


def lampen():
    with ding('lampa', frei=True):                                                  # Kabine: Wandlampe mit Holzblende in der Ecke
        kiste('h_glut', 0.03, 1.82, -3.95, 0.11, 2.0, -3.87, r=0.02)
        for i in range(4):
            y = 1.8 + i * 0.065
            kiste('h_holz', 0.024, y, -3.84, 0.15, y + 0.022, -3.81, r=0.004); kiste('h_holz', 0.12, y, -3.95, 0.15, y + 0.022, -3.845, r=0.004)
    w.flaechenlicht(0.18, 1.9, -3.78, 0.2, 0.25, (0.7, -0.2, 0.7), 8, (1.0, 0.6, 0.3))
    w.flaechenlicht(1.3, 2.2, -1.8, 0.9, 1.4, (0, -1, 0), 14, (1.0, 0.72, 0.46))
    with ding('lampa', frei=True):                                                  # Vorraum: Deckenlampe
        zylinder('h_schirm', 0.2, 0.05, 3.85, 2.32, -1.7, 26, fase=0.015); zylinder('h_eiche', 0.23, 0.028, 3.85, 2.37, -1.7, 26)
    w.flaechenlicht(3.85, 2.29, -1.7, 0.45, 0.45, (0, -1, 0), 24, (1.0, 0.93, 0.82))
    w.flaechenlicht(3.85, 2.2, -1.7, 0.3, 0.3, (0, 1, 0), 3, (1.0, 0.93, 0.82))
