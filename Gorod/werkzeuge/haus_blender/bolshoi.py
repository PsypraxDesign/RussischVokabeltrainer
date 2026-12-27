"""Bolschoi-Theater, Foyer (Modul bolshoi), 13 × 10 m, 4,6 m hoch: große Treppe im Norden, links und rechts die Türen zum Parterre,
Kasse und Buffet an der Westwand, Garderobe an der Ostwand, Eingang im Süden. Personen und Preise erfunden."""
import math

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, gruppe, kiste, kugel, material, rohr, tafel, zone, zylinder

AUGEN = [(1.45, -9.7, 12.65, -0.35), (0.35, -5.0, 1.45, -0.35), (0.35, -9.7, 1.45, -7.75)]
RASTER = 0.75
MITTEL = 0.64
WELT = (0.08, 0.065, 0.05)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
B, T, H = 13.0, 10.0, 4.6
MITTE = 6.5


def flach(feld, x1, z1, x2, z2, y):
    bild(feld, (x1, y, z2), (x2, y, z2), (x2, y, z1), (x1, y, z1))


def schild_n(feld, x, y, breit, hoch, z=-T):
    bild(feld, (x - breit / 2, y, z + 0.035), (x + breit / 2, y, z + 0.035), (x + breit / 2, y + hoch, z + 0.035), (x - breit / 2, y + hoch, z + 0.035))


def schild_w(feld, z, y, breit, hoch, x=0.0):          # an der Westwand, Blick nach Westen
    bild(feld, (x, y, z + breit / 2), (x, y, z - breit / 2), (x, y + hoch, z - breit / 2), (x, y + hoch, z + breit / 2))


def schild_o(feld, z, y, breit, hoch, x=B):
    bild(feld, (x, y, z - breit / 2), (x, y, z + breit / 2), (x, y + hoch, z + breit / 2), (x, y + hoch, z - breit / 2))


def bau():
    stoffe.alles(); tafel('bolshoi')
    m = material
    m('bf_wand', '#e8d9b4', 'korn', 0.6, glanz=0.08, rau=0.8)
    m('bf_sockel', '#cdbfa6', 'korn', 0.35, glanz=0.5, rau=0.3)
    m('bf_boden', '#d9cdb6', 'bodenfliese', 1.0, glanz=0.65, rau=0.22, laengs=False)
    m('bf_stein', '#ece6da', 'korn', 0.4, glanz=0.55, rau=0.28)
    m('bf_holz', '#6e3f26', 'holz', 0.9, glanz=0.45, rau=0.35)
    m('bf_rot', '#8c1d26', 'gewebe', 0.09)
    m('bf_blau', '#27395c', 'gewebe', 0.1)
    m('bf_gruen', '#3f5c46', 'gewebe', 0.1)
    m('bf_grau', '#6d6a66', 'gewebe', 0.1)
    m('bf_braun', '#6b4a33', 'gewebe', 0.1)
    m('bf_gold', '#d2a54a', metall=True, glanz=0.75, rau=0.32)
    m('bf_spiegel', '#dfe6ea', metall=True, glanz=1.0, rau=0.04)
    r = Raum(B, T, H, waende='bf_wand', boden='bf_boden', fenster=[('S', 1.6, 3.4, 0.9, 3.3), ('S', 9.6, 11.4, 0.9, 3.3)],
             tueren=[('S', 5.7, 7.3, 2.8), ('N', 1.5, 2.8, 2.7), ('N', 10.2, 11.5, 2.7)], sockel=0.9, sockel_mat='bf_sockel', tuer='bf_holz', aussicht='strasse')
    r.vorhaenge('S', 1.6, 3.4, mat='bf_rot', y2=3.55, breit=0.4); r.vorhaenge('S', 9.6, 11.4, mat='bf_rot', y2=3.55, breit=0.4)
    treppe(); saeulen(); tueren(); kasse(); buffet(); garderobe(); waende(r); mitte()
    lyustra(MITTE, -4.3)
    for x, z in ((2.4, -8.4), (10.6, -8.4), (2.4, -1.6), (10.6, -1.6)):
        kit.deckenlampe(x, z, H, r=0.27, wort='svetilnik', art='flach', watt=18, farbe=(1.0, 0.9, 0.76))
    aufhellung(r, 45)


def treppe():
    von = (MITTE, -6.8)
    n, x1, x2, z0 = 10, 4.3, 8.7, -7.9
    for i in range(n):
        z = z0 - i * 0.2
        with ding('lestnitsa', von=von, frei=True, plus=0.0):
            kiste('bf_stein', x1, i * 0.18, -T + 0.002, x2, (i + 1) * 0.18, z, r=0.008)
        with ding('kovyor', von=von, frei=True, plus=0.004):
            kiste('bf_rot', MITTE - 0.8, (i + 1) * 0.18 + 0.001, z - 0.2, MITTE + 0.8, (i + 1) * 0.18 + 0.008, z + 0.002, r=0)
            kiste('bf_rot', MITTE - 0.8, i * 0.18 + 0.004, z + 0.001, MITTE + 0.8, (i + 1) * 0.18 - 0.004, z + 0.007, r=0)
    for x in (x1 + 0.1, x2 - 0.1):                                       # Geländer
        with ding('perila', von=von, frei=True):
            rohr('bf_gold', [(x, 1.08, -7.95), (x, 1.08 + 0.18 * 9, -7.95 - 1.8)], 0.035, seg=8)
            for i in range(0, n, 2):
                z = z0 - i * 0.2 - 0.08
                rohr('bf_gold', [(x, (i + 1) * 0.18, z), (x, 1.05 + i * 0.18, z)], 0.02, seg=6)
            kugel('bf_gold', 0.07, x, 1.12, -7.93, seg=10, ringe=7)
    with ding('statuya', von=von, frei=True):                            # Muse mit Lyra oben auf dem Absatz
        x, y, z = MITTE, 1.8, -9.72
        kiste('bf_sockel', x - 0.25, y, z - 0.2, x + 0.25, y + 0.32, z + 0.2, r=0.02)
        dreh('bf_stein', [(0.24, 0), (0.17, 0.35), (0.09, 0.62), (0.13, 0.8), (0.07, 0.86), (0.04, 0.9)], x, y + 0.32, z, 16)
        kugel('bf_stein', 0.09, x, y + 1.31, z, seg=12, ringe=9)
        rohr('bf_stein', [(x - 0.1, y + 1.08, z), (x - 0.22, y + 0.95, z + 0.06), (x - 0.12, y + 0.86, z + 0.12)], 0.03, seg=6, rund=0.04)
        rohr('bf_stein', [(x + 0.1, y + 1.08, z), (x + 0.24, y + 1.2, z + 0.06), (x + 0.24, y + 1.4, z + 0.08)], 0.03, seg=6, rund=0.04)
        rohr('bf_gold', [(x - 0.17, y + 1.15, z + 0.14), (x - 0.22, y + 0.92, z + 0.14), (x - 0.1, y + 0.82, z + 0.14), (x + 0.02, y + 0.92, z + 0.14), (x - 0.03, y + 1.15, z + 0.14)], 0.012, seg=6, rund=0.03)
    with ding('vyveska', von=von, frei=True):
        kiste('bf_holz', MITTE - 1.55, 3.63, -T, MITTE + 1.55, 4.11, -T + 0.03, r=0.006)
        schild_n('s_bolshoi', MITTE, 3.66, 3.0, 0.4)


def saeulen():
    for x in (3.85, 9.15):
        for z in (-7.6, -2.9):
            with ding('kolonna', frei=False):
                zylinder('bf_stein', 0.19, H - 0.34, x, 0.16, z, 20)
            with ding('kolonna', frei=False, plus=0.0):
                zylinder('bf_stein', 0.26, 0.16, x, 0.0, z, 20, fase=0.02)
                zylinder('bf_gold', 0.22, 0.07, x, H - 0.21, z, 20); zylinder('bf_stein', 0.29, 0.14, x, H - 0.14, z, 20, fase=0.02)


def tueren():
    for x, wort in ((2.15, 's_parter'), (10.85, 's_balkon')):
        with ding('tablichka', von=(x, -7.8), frei=True):
            kiste('bf_holz', x - 0.55, 2.83, -T, x + 0.55, 3.15, -T + 0.03, r=0.006)
            schild_n(wort, x, 2.85, 1.04, 0.27)
    with ding('chasy', von=(MITTE, -7.0), frei=True):
        kiste('bf_gold', 3.1, 2.7, -T, 3.8, 3.4, -T + 0.03, r=0.02, seg=2)
        schild_n('uhr', 3.45, 2.73, 0.64, 0.64)
    with ding('svetilnik', frei=True):
        for x in (0.9, 3.45, 9.55, 12.1):
            rohr('bf_gold', [(x, 2.2, -T + 0.012), (x, 2.2, -T + 0.14), (x, 2.3, -T + 0.14)], 0.016, seg=6)
            kugel('h_schirm', 0.07, x, 2.36, -T + 0.14, seg=10, ringe=7)


def kasse():
    von = (3.0, -6.4)
    xf, z1, z2 = 1.35, -7.6, -5.2
    with ding('kassa', von=von):
        kiste('bf_holz', xf - 0.08, 0.0, z1, xf, 1.05, z2, r=0.01)
    with ding('kassa', von=von, plus=0.0):
        kiste('bf_holz', 0.0, 0.0, z1 - 0.08, xf, 2.7, z1, r=0.008)
    with ding('kassa', von=von, plus=0.0):
        kiste('bf_holz', 0.0, 0.0, z2, xf, 2.7, z2 + 0.08, r=0.008)
    with ding('kassa', von=von, frei=True):
        kiste('bf_holz', xf - 0.08, 2.15, z1, xf, 2.7, z2, r=0.008)
        kiste('bf_stein', xf - 0.2, 1.051, z1 + 0.01, xf + 0.14, 1.09, z2 - 0.01, r=0.01)
        for z in (z1 + 0.03, -6.4, z2 - 0.03):
            rohr('bf_gold', [(xf - 0.04, 1.09, z), (xf - 0.04, 2.15, z)], 0.018, seg=6)
    with ding('vyveska', von=von, frei=True):
        schild_w('s_kassa', -6.4, 2.22, 1.3, 0.37, x=xf + 0.003)
    y = 1.091
    with ding('bilet', von=von, frei=True):
        for i, (x, z) in enumerate(((1.2, -6.85), (1.28, -6.62))):
            kiste('weiss', x - 0.09, y + i * 0.001, z - 0.08, x + 0.07, y + 0.006 + i * 0.001, z + 0.08, r=0.001)
            bild('bilet', (x + 0.07, y + 0.0075 + i * 0.001, z + 0.08), (x + 0.07, y + 0.0075 + i * 0.001, z - 0.08), (x - 0.09, y + 0.0075 + i * 0.001, z - 0.08), (x - 0.09, y + 0.0075 + i * 0.001, z + 0.08))
    with ding('preyskurant', von=(3.0, -4.9), frei=True):
        kiste('bf_gold', 0.0, 1.35, -5.02, 0.03, 2.55, -4.12, r=0.006)
        schild_w('preise', -4.57, 1.39, 0.84, 1.12, x=0.033)


def buffet():
    von = (3.0, -2.6)
    x1, x2, z1, z2, y = 0.95, 1.55, -3.75, -1.25, 1.06
    with ding('bufet', von=von):
        kiste('bf_holz', x1, 0.0, z1, x2 - 0.04, y - 0.05, z2, r=0.012)
        for i in range(3):
            a = z1 + 0.12 + i * 0.79
            kiste('bf_rot', x2 - 0.045, 0.2, a, x2 - 0.028, 0.85, a + 0.62, r=0.008)
    with ding('bufet', von=von):
        kiste('bf_stein', x1 - 0.04, y - 0.048, z1 - 0.04, x2 + 0.04, y, z2 + 0.04, r=0.012, seg=2)
    with ding('vyveska', von=von, frei=True):
        kiste('bf_holz', 0.0, 2.72, -3.2, 0.028, 3.14, -1.8, r=0.006)
        schild_w('s_bufet', -2.5, 2.75, 1.3, 0.37, x=0.031)
    for yy in (1.45, 1.95):                                              # Borde mit Flaschen
        with ding('bufet', von=von, frei=True, plus=0.0):
            kiste('bf_holz', 0.0, yy, -3.3, 0.22, yy + 0.03, -1.7, r=0.004)
    for i in range(6):
        z = -3.15 + i * 0.27
        with ding('sok', von=von, frei=True):
            dreh(('h_rot', 'messing', 'bf_gruen')[i % 3], [(0.045, 0), (0.048, 0.19), (0.016, 0.26), (0.016, 0.32), (0, 0.325)], 0.11, 1.48, z, 12)
    for i in range(5):
        z = -3.05 + i * 0.3
        with ding('chashka', von=von, frei=True):
            dreh('weiss', [(0.028, 0), (0.05, 0.075), (0.044, 0.075), (0.024, 0.012)], 0.11, 1.98, z, 12)
    with ding('shampanskoe', von=von, frei=True):
        dreh('bf_gruen', [(0.055, 0), (0.058, 0.2), (0.022, 0.29), (0.02, 0.37), (0, 0.372)], 1.22, y, -3.5, 14)
        zylinder('bf_gold', 0.023, 0.07, 1.22, y + 0.3, -3.5, 10)
    for i in range(4):
        with ding('bokal', von=von, frei=True):
            dreh('glas_blau', [(0.035, 0), (0.006, 0.01), (0.006, 0.09), (0.032, 0.13), (0.035, 0.19), (0, 0.17)], 1.38, y, -3.28 + i * 0.1, 10)
    with ding('pirozhnoe', von=von, frei=True):
        zylinder('weiss', 0.17, 0.016, 1.25, y + 0.11, -2.55, 22); dreh('bf_gold', [(0.08, 0), (0.015, 0.02), (0.015, 0.11)], 1.25, y, -2.55, 12)
        for i in range(6):
            a = i * 1.047
            zylinder(('h_rot', 'bf_braun', 'h_creme')[i % 3], 0.04, 0.045, 1.25 + 0.1 * math.sin(a), y + 0.127, -2.55 + 0.1 * math.cos(a), 10, fase=0.012)
    with ding('buterbrod', von=von, frei=True):
        kiste('weiss', 1.1, y, -2.2, 1.45, y + 0.012, -1.85, r=0.004)
        for i in range(3):
            z = -2.15 + i * 0.1
            kiste('bf_holz', 1.14, y + 0.013, z, 1.4, y + 0.04, z + 0.075, r=0.01)
            kiste('h_rot', 1.15, y + 0.041, z + 0.008, 1.39, y + 0.052, z + 0.067, r=0.004)
    with ding('samovar', von=von, frei=True):
        dreh('bf_gold', [(0.09, 0), (0.1, 0.02), (0.04, 0.06), (0.12, 0.12), (0.14, 0.28), (0.09, 0.36), (0.1, 0.37), (0.04, 0.4), (0.055, 0.46), (0, 0.47)], 1.24, y, -1.52, 18)
        for s in (-1, 1):
            rohr('bf_holz', [(1.24, y + 0.3, -1.52 + s * 0.13), (1.24, y + 0.3, -1.52 + s * 0.19), (1.24, y + 0.2, -1.52 + s * 0.19), (1.24, y + 0.2, -1.52 + s * 0.13)], 0.012, seg=6, rund=0.03)
        rohr('bf_gold', [(1.36, y + 0.16, -1.52), (1.45, y + 0.16, -1.52), (1.45, y + 0.11, -1.52)], 0.012, seg=6)
    with ding('preyskurant', von=von, frei=True):
        kiste('bf_gold', 0.0, 1.25, -1.45, 0.028, 2.3, -0.55, r=0.006)
        schild_w('bufetkarte', -1.0, 1.29, 0.82, 0.96, x=0.031)
    for z in (-3.6, -1.5):                                               # Stehtische
        x = 2.75
        with ding('stolik', von=(3.8, z)):
            zylinder('bf_stein', 0.3, 0.035, x, 1.04, z, 24, fase=0.01)
        with ding('stolik', von=(3.8, z)):
            dreh('bf_gold', [(0.2, 0), (0.18, 0.02), (0.035, 0.07), (0.03, 1.04)], x, 0, z, 14)
        with ding('bokal', frei=True):
            dreh('glas_blau', [(0.035, 0), (0.006, 0.01), (0.006, 0.09), (0.032, 0.13), (0.035, 0.19), (0, 0.17)], x + 0.08, 1.076, z - 0.05, 10)


def mantel(x, z, mat):
    with ding('palto', von=(9.6, z), frei=True):
        kiste(mat, x - 0.07, 0.72, z - 0.15, x + 0.07, 1.55, z + 0.15, r=0.06, seg=2)
        kiste(mat, x - 0.06, 1.45, z - 0.19, x + 0.06, 1.6, z + 0.19, r=0.05, seg=2)
        rohr('bf_gold', [(x, 1.6, z), (x, 1.68, z), (x + 0.03, 1.71, z)], 0.008, seg=5)


def garderobe():
    von = (10.0, -4.8)
    x1, x2, z1, z2, y = 11.05, 11.5, -6.9, -2.7, 1.05
    with ding('garderob', von=von):
        kiste('bf_holz', x1 + 0.04, 0.0, z1, x2, y - 0.05, -4.8, r=0.012)
    with ding('garderob', von=von):
        kiste('bf_holz', x1 + 0.04, 0.0, -4.798, x2, y - 0.05, z2, r=0.012)
    with ding('garderob', von=von):
        kiste('bf_stein', x1 - 0.04, y - 0.048, z1 - 0.04, x2 + 0.04, y, z2 + 0.04, r=0.012, seg=2)
    with ding('vyveska', von=von, frei=True):
        kiste('bf_holz', B - 0.028, 2.72, -5.6, B, 3.14, -4.0, r=0.006)
        schild_o('s_garderob', -4.8, 2.75, 1.5, 0.37, x=B - 0.031)
    with ding('veshalka', von=von, frei=True):
        for x in (12.45, 12.82):
            rohr('bf_gold', [(x, 1.72, -7.3), (x, 1.72, -2.4)], 0.018, seg=6)
            for z in (-7.3, -4.85, -2.4):
                rohr('bf_gold', [(x, 0, z), (x, 1.72, z)], 0.018, seg=6)
        rohr('bf_holz', [(12.85, 2.05, -7.3), (12.85, 2.05, -2.4)], 0.02, seg=6)
    stoffe_ = ('bf_blau', 'bf_grau', 'bf_braun', 'bf_gruen', 'bf_rot')
    for i in range(10):
        mantel(12.45, -7.0 + i * 0.48, stoffe_[i % 5])
    for i in range(9):
        mantel(12.82, -6.75 + i * 0.5, stoffe_[(i + 2) % 5])
    for i in range(12):
        z = -7.1 + i * 0.41
        with ding('kryuchok', von=von, frei=True):
            rohr('bf_gold', [(B, 1.93, z), (B - 0.1, 1.93, z), (B - 0.13, 1.98, z)], 0.012, seg=5, rund=0.02)
    for i, z in enumerate((-6.5, -5.3, -3.9, -2.9)):
        with ding('shapka', von=von, frei=True):
            dreh(('bf_braun', 'bf_grau', 'bf_blau', 'bf_braun')[i], [(0.12, 0), (0.13, 0.05), (0.09, 0.14), (0, 0.16)], 12.8, 2.072, z, 14)
    for z, mat in ((-5.9, 'bf_rot'), (-3.3, 'bf_gruen')):
        with ding('sharf', von=von, frei=True):
            kiste(mat, 12.3, 1.0, z - 0.06, 12.34, 1.72, z + 0.06, r=0.015)
            kiste(mat, 12.34, 1.705, z - 0.06, 12.45, 1.75, z + 0.06, r=0.015)
    for z in (-6.3, -6.05, -5.8):
        with ding('nomerok', von=von, frei=True):
            zylinder('bf_gold', 0.055, 0.014, 11.2, y, z, 18, fase=0.004)
            flach('nummer', 11.162, z - 0.038, 11.238, z + 0.038, y + 0.0155)
    for i, z in enumerate((-3.5, -3.2)):
        with ding('binokl', von=von, frei=True):
            for dz in (-0.04, 0.04):
                rohr('dunkel', [(11.15, y + 0.036, z + dz), (11.3, y + 0.036, z + dz)], 0.034, seg=12)
            kiste('bf_gold', 11.2, y + 0.04, z - 0.02, 11.24, y + 0.06, z + 0.02, r=0.004)
    with ding('sumka', von=von, frei=True):
        kiste('bf_braun', 11.12, y, -4.55, 11.4, y + 0.22, -4.2, r=0.05, seg=2)
        rohr('dunkel', [(11.26, y + 0.2, -4.48), (11.26, y + 0.33, -4.44), (11.26, y + 0.33, -4.31), (11.26, y + 0.2, -4.27)], 0.012, seg=6, rund=0.04)


def waende(r):
    for feld, x in (('afisha1', 0.75), ('afisha3', 12.25)):             # Plakate an der Nordwand
        with ding('afisha', von=(x, -7.8), frei=True):
            kiste('bf_gold', x - 0.4, 1.15, -T, x + 0.4, 2.29, -T + 0.03, r=0.006)
            schild_n(feld, x, 1.19, 0.72, 1.06)
    with ding('afisha', von=(4.6, -1.8), frei=True):
        kiste('bf_gold', 4.08, 1.15, -0.03, 5.12, 2.67, 0.0, r=0.006)
        bild('afisha2', (5.08, 1.19, -0.032), (4.12, 1.19, -0.032), (4.12, 2.63, -0.032), (5.08, 2.63, -0.032))
    with ding('zerkalo', von=(11.0, -1.6), frei=True):
        kiste('bf_gold', B - 0.035, 0.35, -2.05, B, 2.65, -0.75, r=0.015, seg=2)
        kiste('bf_spiegel', B - 0.042, 0.45, -1.95, B - 0.036, 2.55, -0.85, r=0)
    with ding('vyveska', von=(MITTE, -1.8), frei=True):
        kiste('bf_holz', 6.0, 2.86, -0.03, 7.0, 3.18, 0.0, r=0.006)
        bild('s_vykhod', (6.95, 2.88, -0.032), (6.05, 2.88, -0.032), (6.05, 3.16, -0.032), (6.95, 3.16, -0.032))
    with ding('ognetushitel', frei=True):
        zylinder('h_rot', 0.085, 0.44, 12.85, 0.12, -0.3, 16, fase=0.03); zylinder('dunkel', 0.025, 0.06, 12.85, 0.56, -0.3, 10)
        rohr('dunkel', [(12.85, 0.6, -0.3), (12.8, 0.62, -0.38), (12.78, 0.4, -0.4)], 0.012, seg=6, rund=0.05)


def mitte():
    with ding('kovyor', frei=True):
        kiste('bf_rot', 5.7, 0.001, -7.88, 7.3, 0.01, -0.3, r=0)
        flach('laeufer', 5.7, -7.88, 7.3, -0.3, 0.012)
    for x in (4.75, 8.25):                                              # Bänke
        with ding('banketka', von=(MITTE, -4.3)):
            w.polster('bf_rot', x - 0.3, 0.3, -5.1, x + 0.3, 0.47, -3.7, r=0.06, fein=2)
        with ding('banketka', von=(MITTE, -4.3), plus=0.0):
            for dx in (-0.24, 0.2):
                for z in (-5.02, -3.82):
                    kiste('bf_gold', x + dx, 0, z, x + dx + 0.04, 0.3, z + 0.04, r=0.006)
    x, z = 8.3, -6.6                                                    # Tisch mit Programmheften
    with ding('stolik', von=(7.0, -6.6)):
        kiste('bf_holz', x - 0.35, 0.915, z - 0.28, x + 0.35, 0.95, z + 0.28, r=0.01, seg=2)
    with ding('stolik', von=(7.0, -6.6)):
        dreh('bf_holz', [(0.22, 0), (0.2, 0.03), (0.05, 0.09), (0.04, 0.85), (0.14, 0.917)], x, 0, z, 16)
    for i in range(4):
        with ding('programmka', von=(7.0, -6.6), frei=True):
            kiste('weiss', x - 0.27 + i * 0.002, 0.951 + i * 0.008, z - 0.18, x - 0.05, 0.958 + i * 0.008, z + 0.12, r=0.001)
    with ding('programmka', von=(7.0, -6.6), frei=True):
        flach('programm', x - 0.264, z - 0.18, x - 0.044, z + 0.12, 0.985)
    with ding('programmka', von=(7.0, -6.6), frei=True):
        flach('programm', x + 0.05, z - 0.14, x + 0.27, z + 0.16, 0.953)
    with ding('tablichka', von=(7.0, -6.6), frei=True):
        kiste('bf_gold', x - 0.22, 0.951, z - 0.26, x + 0.22, 1.11, z - 0.24, r=0.004)
        bild('s_prog', (x - 0.21, 0.96, z - 0.238), (x + 0.21, 0.96, z - 0.238), (x + 0.21, 1.1, z - 0.238), (x - 0.21, 1.1, z - 0.238))
    for x in (5.0, 8.0):                                                # Vasen am Eingang
        with ding('vaza', frei=True):
            dreh('bf_blau', [(0.14, 0), (0.22, 0.25), (0.11, 0.55), (0.09, 0.66), (0.14, 0.72)], x, 0, -0.5, 18)
        with ding('tsvety', frei=True):
            for i in range(9):
                a = i * 0.7
                dx, dz = 0.14 * math.sin(a), 0.14 * math.cos(a) - 0.04
                rohr('bf_gruen', [(x, 0.68, -0.5), (x + dx, 0.96 + 0.03 * (i % 3), -0.5 + dz)], 0.008, seg=5)
                kugel(('h_rot', 'weiss', 'h_creme')[i % 3], 0.055, x + dx, 1.0 + 0.03 * (i % 3), -0.5 + dz, seg=8, ringe=6)
    x, z = 9.0, -0.35
    with ding('zontik', frei=True):
        for dx, mat in ((-0.07, 'h_rot'), (0.08, 'dunkel')):
            dreh(mat, [(0.008, 0), (0.05, 0.3), (0.045, 0.62), (0.012, 0.72)], x + dx, 0.06, z, 12)
            rohr('bf_holz', [(x + dx, 0.76, z), (x + dx, 0.93, z), (x + dx + 0.07, 0.93, z), (x + dx + 0.07, 0.87, z)], 0.014, seg=6, rund=0.04)
    with ding('urna'):
        dreh('bf_gold', [(0.15, 0), (0.17, 0.5), (0.19, 0.52), (0.15, 0.54), (0.14, 0.44)], 3.95, 0, -0.35, 18)


def lyustra(x, z):
    with ding('lyustra', frei=True):
        rohr('bf_gold', [(x, H, z), (x, 3.9, z)], 0.02, seg=6)
        dreh('bf_gold', [(0.04, 0), (0.14, 0.08), (0.06, 0.2), (0.03, 0.3)], x, 3.6, z, 18)
        for rad, y, n in ((0.75, 3.62, 14), (0.4, 3.85, 8)):
            for i in range(n):
                a = i * math.tau / n
                px, pz = x + rad * math.sin(a), z + rad * math.cos(a)
                rohr('bf_gold', [(x, y + 0.1, z), (x + rad * 0.6 * math.sin(a), y - 0.08, z + rad * 0.6 * math.cos(a)), (px, y, pz)], 0.012, seg=5, rund=0.12)
                zylinder('bf_gold', 0.032, 0.018, px, y, pz, 10); kugel('h_schirm', 0.042, px, y + 0.06, pz, seg=8, ringe=6)
                kugel('glas_blau', 0.022, px, y - 0.09, pz, seg=6, ringe=4)
    w.flaechenlicht(x, 3.45, z, 1.2, 1.2, (0, -1, 0), 60, (1.0, 0.88, 0.68))
    w.flaechenlicht(x, 4.2, z, 1.2, 1.2, (0, 1, 0), 18, (1.0, 0.88, 0.68))
