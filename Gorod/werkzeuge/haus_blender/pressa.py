"""Pressesaal (Modul pressa), 11 × 9 m, 3,6 m hoch: Norden Bühne mit Tisch, Pult, blauer Rückwand und Leinwand; davor Stuhlreihen;
Kameras, Scheinwerfer, Mischpult, Dolmetscherkabine links, Arbeitstisch der Presse. Alles erfunden, keine realen Personen."""
import math

import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, gruppe, kiste, kugel, material, rohr, schlauch, tafel, zylinder
from werkstatt import dreh, flaechenlicht

AUGEN = [(0.5, -8.6, 10.5, -0.4)]
RASTER = 0.7
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
FLAECHEN = kit.flaechen_json
H = 3.6
B = 0.3                                                           # Höhe der Bühne


def bau():
    stoffe.alles(); tafel('pressa')
    m = material
    m('pr_wand', '#dfe2e6', 'korn', 0.6, glanz=0.08, rau=0.8)
    m('pr_holz', '#b98a5a', 'holz', 1.0, glanz=0.35, rau=0.4)
    m('pr_boden', '#5b6472', 'gewebe', 0.08, laengs=False)
    m('pr_blau', '#1c4a8e', 'gewebe', 0.1)
    m('pr_schwarz', '#202329', glanz=0.45, rau=0.4)
    m('pr_alu', '#b9bec6', metall=True, glanz=0.8, rau=0.4)
    m('pr_stuhl', '#3f5d8c', 'gewebe', 0.05)
    r = Raum(11.0, 9.0, H, waende='pr_wand', boden='pr_boden', tueren=[('S', 4.8, 6.2, 2.4)], namen={'pol': 'kovrolin'}, stuck=False, tuer='pr_holz', leiste='pr_schwarz')
    buehne(); rueckwand(r); podiumstisch(); pult(); flagge(); reihen(); kameras(); scheinwerfer(); mischpult(); kabine(); pressetisch(); kleines(r)
    for x in (2.2, 5.5, 8.8):
        for z in (-5.2, -2.0):
            kit.deckenlampe(x, z, H, r=0.3, wort='svetilnik', art='flach', watt=26, farbe=(1.0, 0.97, 0.93))
    aufhellung(r, 40)


def buehne():
    with ding('stsena'):
        kiste('pr_holz', 1.0, 0, -9.0, 10.0, B - 0.02, -6.85, r=0.012)
        kiste('pr_alu', 1.0, B - 0.03, -6.86, 10.0, B, -6.835, r=0.004)
    with ding('stsena', frei=True):
        kiste('pr_boden', 1.02, B - 0.022, -8.98, 9.98, B, -6.87, r=0.003)


def rueckwand(r):
    with ding('stend', frei=True):                                                   # Pressewand hinter dem Tisch
        kiste('pr_blau', 1.3, B, -9.0, 6.7, 2.9, -8.93, r=0.01)
        bild('muster', (1.4, 0.4, -8.925), (6.6, 0.4, -8.925), (6.6, 2.82, -8.925), (1.4, 2.82, -8.925))
    with ding('nadpis', frei=True):
        kiste('pr_alu', 2.17, 2.13, -8.93, 5.83, 2.99, -8.9, r=0.006)
        bild('nadpis', (2.2, 2.16, -8.898), (5.8, 2.16, -8.898), (5.8, 2.96, -8.898), (2.2, 2.96, -8.898))
    with ding('ekran', frei=True):
        kiste('pr_schwarz', 6.9, 1.15, -9.0, 10.5, 3.2, -8.94, r=0.012)
        bild('leinwand', (6.97, 1.22, -8.935), (10.43, 1.22, -8.935), (10.43, 3.13, -8.935), (6.97, 3.13, -8.935), mat='w_glasur')
    for x in (6.82, 10.58):                                                          # Lautsprecher neben der Leinwand
        with ding('kolonka', frei=True):
            kiste('pr_schwarz', x - 0.09 if x < 8 else x - 0.02, 2.2, -9.0, x + 0.02 if x < 8 else x + 0.12, 2.85, -8.82, r=0.02, seg=2)
            for y, rr in ((2.38, 0.035), (2.65, 0.022)):
                kugel('pr_alu', rr, x - 0.035 if x < 8 else x + 0.05, y, -8.815, sy=1.0, seg=10, ringe=6)


def mikro(x, y, z, hoch=0.3):
    with ding('mikrofon', von=(x, -5.9), frei=True):
        zylinder('pr_schwarz', 0.065, 0.022, x, y, z, 14)
        rohr('pr_alu', [(x, y + 0.02, z), (x, y + hoch * 0.7, z), (x, y + hoch, z + 0.09)], 0.008, seg=6, rund=0.08)
        schlauch('pr_schwarz', [(x, y + hoch, z + 0.09, 0.018), (x, y + hoch + 0.02, z + 0.135, 0.036), (x, y + hoch + 0.033, z + 0.165, 0.028)], seg=10)


def flasche(x, y, z):
    with ding('butylka', frei=True):
        dreh('glas_blau', [(0.032, 0), (0.036, 0.02), (0.036, 0.15), (0.014, 0.2), (0.013, 0.225)], x, y, z, 12); zylinder('weiss', 0.016, 0.02, x, y + 0.224, z, 10)
    with ding('stakan', frei=True):
        dreh('weiss', [(0.026, 0), (0.033, 0.095), (0.03, 0.095), (0.026, 0.05), (0, 0.05)], x + 0.15, y, z + 0.08, 12)


def podiumstisch():
    x1, x2, z1, z2, y = 2.5, 6.0, -8.05, -7.35, B + 0.76
    von = (4.2, -5.9)
    with ding('stol', von=von):
        kiste('pr_holz', x1 - 0.04, y - 0.045, z1 - 0.03, x2 + 0.04, y, z2 + 0.05, r=0.01)
    with ding('stol', von=von):                                                      # Husse vorn und an den Seiten
        w.vorhang('pr_blau', x1, x2, B + 0.005, y - 0.04, z2 + 0.01, tiefe=0.04, falten=14)
        for x in (x1, x2 - 0.04):
            kiste('pr_blau', x, B, z1, x + 0.04, y - 0.045, z2, r=0.004)
    for x in (3.35, 5.15):
        with ding('kreslo', von=von, frei=True):
            w.polster('pr_stuhl', x - 0.24, B + 0.42, -8.66, x + 0.24, B + 0.52, -8.22, r=0.04, fein=2)
            w.polster('pr_stuhl', x - 0.23, B + 0.56, -8.72, x + 0.23, B + 1.14, -8.62, r=0.05, fein=2)
            for dx in (-0.2, 0.2):
                rohr('pr_alu', [(x + dx, B, -8.3), (x + dx, B + 0.44, -8.34), (x + dx, B + 0.44, -8.66), (x + dx, B, -8.7)], 0.016, seg=6, rund=0.04)
                rohr('pr_alu', [(x + dx, B + 0.44, -8.66), (x + dx, B + 0.6, -8.69)], 0.016, seg=6)
    mikro(3.35, y, -7.75); mikro(5.15, y, -7.75)
    flasche(2.85, y, -7.65); flasche(5.55, y, -7.65)
    with ding('tablichka', von=von, frei=True):
        with gruppe((4.25, y + 0.06, -7.45), -14, achse='x'):
            kiste('weiss', 4.03, y + 0.002, -7.47, 4.47, y + 0.13, -7.455, r=0.003)
            bild('namen', (4.04, y + 0.006, -7.453), (4.46, y + 0.006, -7.453), (4.46, y + 0.127, -7.453), (4.04, y + 0.127, -7.453))
    with ding('bumagi', von=von, frei=True):
        for i, (dx, dz) in enumerate(((0, 0), (0.02, 0.012))):
            kiste('h_papier', 4.05 + dx, y + 0.001 + i * 0.004, -7.86 + dz, 4.35 + dx, y + 0.005 + i * 0.004, -7.64 + dz, r=0)


def pult():
    x, z = 6.55, -7.35
    von = (6.2, -5.8)
    with ding('tribuna', von=von):
        kiste('pr_holz', x - 0.36, B, z - 0.24, x + 0.36, B + 1.05, z + 0.2, r=0.025, seg=2)
        kiste('pr_blau', x - 0.3, B + 0.1, z + 0.195, x + 0.3, B + 0.95, z + 0.212, r=0.006)
        kiste('pr_alu', x - 0.3, B + 0.6, z + 0.211, x + 0.3, B + 0.64, z + 0.218, r=0.002)
    with ding('tribuna', von=von, frei=True):
        with gruppe((x, B + 1.09, z), 12, achse='x'):
            kiste('pr_holz', x - 0.42, B + 1.06, z - 0.28, x + 0.42, B + 1.1, z + 0.24, r=0.012)
    mikro(x - 0.18, B + 1.14, z - 0.02, 0.24)


def flagge():
    x, z = 0.55, -8.55
    with ding('flag', von=(1.6, -6.2), frei=True):
        for i, mat in enumerate(('pr_fw', 'pr_fb', 'pr_fr')):
            material(mat, ('#f6f5f0', '#1f4a96', '#c62a24')[i], 'gewebe', 0.1, doppel=True)
            w.vorhang(mat, x + 0.02, x + 0.68, 2.45 - (i + 1) * 0.38, 2.45 - i * 0.38, z, tiefe=0.09, falten=3)
    with ding('flag', von=(1.6, -6.2)):
        zylinder('pr_alu', 0.17, 0.04, x, 0, z, 18); rohr('pr_alu', [(x, 0.02, z), (x, 2.5, z)], 0.02, seg=8); kugel('messing', 0.04, x, 2.53, z, seg=10, ringe=6)


def reihen():
    for z in (-4.9, -3.7, -2.5):
        for x in (2.35, 3.15, 3.95, 6.7, 7.5, 8.3):
            with ding('stul', von=(x, z + 0.95)):
                w.polster('pr_stuhl', x - 0.23, 0.42, z - 0.2, x + 0.23, 0.48, z + 0.22, r=0.025, fein=2)
                for dx in (-0.2, 0.2):
                    rohr('pr_alu', [(x + dx, 0, z - 0.2), (x + dx, 0.42, z - 0.15), (x + dx, 0.42, z + 0.17), (x + dx, 0, z + 0.22)], 0.016, seg=6, rund=0.04)
            with ding('stul', von=(x, z + 0.95), frei=True):
                for dx in (-0.2, 0.2):
                    rohr('pr_alu', [(x + dx, 0.42, z + 0.16), (x + dx, 0.66, z + 0.22)], 0.016, seg=6)
                w.polster('pr_stuhl', x - 0.22, 0.6, z + 0.19, x + 0.22, 0.9, z + 0.25, r=0.025, fein=2)
    for x, z in ((3.15, -2.5), (7.5, -4.9)):                                         # Schilder „ВОПРОС“ auf zwei Sitzen
        with ding('vopros', frei=True):
            with gruppe((x, 0.62, z + 0.06), 18, achse='x'):
                kiste('weiss', x - 0.16, 0.49, z + 0.05, x + 0.16, 0.71, z + 0.064, r=0.002)
                bild('vopros', (x - 0.152, 0.497, z + 0.066), (x + 0.152, 0.497, z + 0.066), (x + 0.152, 0.703, z + 0.066), (x - 0.152, 0.703, z + 0.066))


def kamera(x, z, grad, hoch=1.45):
    """Kamera auf Stativ; grad = Blickrichtung (0 = Süden, 180 = Norden)."""
    with gruppe((x, 0, z), grad):
        with ding('shtativ', von=(x, z + 0.9) if z < -4 else (x + 0.9, z), frei=False):
            for a in (0.0, 2.09, 4.19):
                rohr('pr_alu', [(x + 0.38 * math.sin(a), 0, z + 0.38 * math.cos(a)), (x, hoch - 0.28, z)], 0.017, seg=6)
            rohr('pr_schwarz', [(x, hoch - 0.36, z), (x, hoch, z)], 0.026, seg=8)
        with ding('kamera', frei=True):
            kiste('pr_schwarz', x - 0.1, hoch, z - 0.2, x + 0.1, hoch + 0.22, z + 0.16, r=0.03, seg=2)
            rohr('pr_schwarz', [(x, hoch + 0.11, z + 0.16), (x, hoch + 0.11, z + 0.34)], 0.066, seg=14)
            rohr('glas_blau', [(x, hoch + 0.11, z + 0.34), (x, hoch + 0.11, z + 0.348)], 0.052, seg=14)
            rohr('pr_schwarz', [(x - 0.04, hoch + 0.22, z - 0.12), (x - 0.04, hoch + 0.3, z - 0.1), (x - 0.04, hoch + 0.3, z + 0.08), (x - 0.04, hoch + 0.22, z + 0.1)], 0.014, seg=6, rund=0.03)
            kiste('pr_schwarz', x + 0.1, hoch + 0.07, z - 0.14, x + 0.125, hoch + 0.2, z + 0.02, r=0.006)
            kiste('h_schirm_an', x + 0.126, hoch + 0.085, z - 0.125, x + 0.13, hoch + 0.185, z + 0.005, r=0)
            kugel('h_rot', 0.014, x + 0.05, hoch + 0.232, z + 0.12, seg=8, ringe=5)


def kameras():
    kamera(1.3, -2.0, 138); kamera(9.9, -5.6, -128)
    with ding('sumka', frei=True):
        kiste('pr_schwarz', 1.55, 0, -1.2, 2.05, 0.26, -0.9, r=0.07, seg=3)
        rohr('pr_schwarz', [(1.65, 0.24, -1.05), (1.72, 0.36, -1.05), (1.88, 0.36, -1.05), (1.95, 0.24, -1.05)], 0.014, seg=6, rund=0.06)
    with ding('kabel', frei=True):
        rohr('pr_schwarz', [(1.3, 0.014, -2.0), (0.85, 0.014, -1.5), (1.6, 0.014, -0.75), (4.0, 0.014, -0.55), (4.55, 0.014, -0.8), (8.6, 0.014, -0.85), (9.4, 0.014, -1.5)], 0.012, seg=5, rund=0.4)


def scheinwerfer():
    with ding('balka', frei=True):
        for y in (3.3, 3.42):
            rohr('pr_alu', [(0.9, y, -5.9), (10.1, y, -5.9)], 0.022, seg=6)
        for i in range(19):
            x = 0.9 + i * 0.51
            rohr('pr_alu', [(x, 3.3 if i % 2 else 3.42, -5.9), (min(10.1, x + 0.51), 3.42 if i % 2 else 3.3, -5.9)], 0.01, seg=4)
        for x in (1.0, 10.0):
            rohr('pr_alu', [(x, 3.42, -5.9), (x, H, -5.9)], 0.022, seg=6)
    for x in (2.2, 4.2, 6.8, 8.8):
        with ding('prozhektor', von=(x, -4.6), frei=True):
            rohr('pr_schwarz', [(x, 3.3, -5.9), (x, 3.16, -5.9)], 0.018, seg=6)
            with gruppe((x, 3.05, -5.9), 28, achse='x'):
                zylinder('pr_schwarz', 0.13, 0.24, x, 2.93, -5.9, 16, fase=0.02)
            with gruppe((x, 3.05, -5.9), 90 + 28, achse='x'):
                zylinder('h_schirm', 0.105, 0.012, x, 3.175, -5.9, 16)
        flaechenlicht(x, 2.95, -6.1, 0.2, 0.2, (0, -0.55, -0.83), 16, (1.0, 0.93, 0.8))


def mischpult():
    von = (8.6, -1.2)
    with ding('pult', von=von):
        for x in (9.05, 10.55):
            for z in (-1.9, -0.75):
                kiste('pr_schwarz', x, 0, z, x + 0.05, 0.74, z + 0.05, r=0.006)
        kiste('pr_holz', 9.0, 0.74, -1.95, 10.65, 0.78, -0.65, r=0.01)
    with ding('pult', von=von, frei=True):
        with gruppe((9.55, 0.83, -1.3), -90):                                        # Bedienseite zeigt nach Osten, zur Technikerin
            with gruppe((9.55, 0.83, -1.3), 9, achse='x'):
                kiste('pr_schwarz', 9.14, 0.8, -1.55, 9.96, 0.86, -1.05, r=0.012)
                bild('mischpult', (9.17, 0.862, -1.08), (9.93, 0.862, -1.08), (9.93, 0.862, -1.52), (9.17, 0.862, -1.52))
    with ding('naushniki', frei=True):
        kopfhoerer(10.25, 0.79, -1.55)
    with ding('kreslo', von=von):
        stuhlchen(8.55, -1.35)


def stuhlchen(x, z):
    zylinder('pr_schwarz', 0.2, 0.06, x, 0.44, z, 18); rohr('pr_alu', [(x, 0.03, z), (x, 0.46, z)], 0.025, seg=8); zylinder('pr_alu', 0.19, 0.03, x, 0, z, 18)


def kopfhoerer(x, y, z):
    for s in (-0.085, 0.085):
        zylinder('pr_schwarz', 0.052, 0.04, x + s, y, z, 14, fase=0.012)
        zylinder('pr_alu', 0.022, 0.008, x + s, y + 0.04, z, 10)
    rohr('pr_alu', [(x - 0.085, y + 0.03, z), (x - 0.075, y + 0.015, z - 0.11), (x, y + 0.012, z - 0.14), (x + 0.075, y + 0.015, z - 0.11), (x + 0.085, y + 0.03, z)], 0.01, seg=6, rund=0.07)


def kabine():
    """Dolmetscherkabine an der Westwand: unten geschlossen, oben Rahmen (offen statt Glas)."""
    x1, x2, z1, z2 = 0.0, 1.25, -5.5, -3.6
    von = (2.0, -3.1)
    with ding('kabina', von=von):
        kiste('pr_holz', x2 - 0.05, 0, z1, x2, 0.95, z2, r=0.006)
    for z in (z1, z2 - 0.05):
        with ding('kabina', von=von):
            kiste('pr_holz', x1, 0, z, x2 - 0.04, 0.95, z + 0.05, r=0.006)
    for x, z in ((x2 - 0.05, z1), (x2 - 0.05, z2 - 0.05), (x2 - 0.05, -4.575), (0.0, z1), (0.0, z2 - 0.05)):
        with ding('kabina', von=von, frei=True, plus=0.002):
            kiste('pr_alu', x, 0.95, z, x + 0.05, 2.25, z + 0.05, r=0.006)
    for q in ((x2 - 0.05, z1, x2, z2), (x1, z1, x2 - 0.04, z1 + 0.05), (x1, z2 - 0.05, x2 - 0.04, z2)):
        with ding('kabina', von=von, frei=True, plus=0.002):
            kiste('pr_alu', q[0], 2.25, q[1], q[2], 2.33, q[3], r=0.006)
    with ding('kabina', von=von, frei=True):
        kiste('h_papier', x2, 0.55, -4.9, x2 + 0.006, 0.82, -4.2, r=0)
    with ding('kabina', von=von, frei=True, plus=0.002):
        kiste('pr_holz', 0.55, 0.9, z1 + 0.05, x2 - 0.04, 0.94, z2 - 0.05, r=0.006)
    with ding('naushniki', frei=True):
        kopfhoerer(0.95, 0.945, -4.15)
    mikro(0.9, 0.94, -4.9, 0.22)
    with ding('kreslo', frei=True):
        stuhlchen(0.35, -4.55)


def pressetisch():
    """Arbeitstisch der Presse vorn rechts neben der Tür: Laptop, Notizblock, Diktiergerät, Ausweise, Zeitung."""
    x1, x2, z1, z2, y = 6.7, 8.4, -0.8, -0.1, 0.76
    von = (7.3, -1.6)
    with ding('stolik', von=von):
        kiste('pr_holz', x1, y - 0.035, z1, x2, y, z2, r=0.01)
    with ding('stolik', von=von):
        for x in (x1 + 0.06, x2 - 0.1):
            for z in (z1 + 0.06, z2 - 0.1):
                kiste('pr_alu', x, 0, z, x + 0.04, y - 0.03, z + 0.04, r=0.004)
    with ding('noutbuk', von=von, frei=True):
        kiste('pr_alu', 6.85, y + 0.001, -0.58, 7.21, y + 0.02, -0.3, r=0.006)
        for i in range(4):
            kiste('pr_schwarz', 6.88, y + 0.02, -0.5 + i * 0.038, 7.18, y + 0.0225, -0.475 + i * 0.038, r=0)
        with gruppe((7.03, y + 0.02, -0.3), 14, achse='x'):                           # Deckel hinten an der Türseite, Bild zum Saal (Norden)
            kiste('pr_alu', 6.85, y + 0.02, -0.3, 7.21, y + 0.26, -0.285, r=0.004)
            bild('laptop', (7.195, y + 0.035, -0.302), (6.865, y + 0.035, -0.302), (6.865, y + 0.245, -0.302), (7.195, y + 0.245, -0.302), mat='w_glasur')
    with ding('bloknot', von=von, frei=True):
        kiste('h_blau', 7.34, y + 0.001, -0.62, 7.54, y + 0.018, -0.34, r=0.003); kiste('h_papier', 7.355, y + 0.018, -0.605, 7.525, y + 0.024, -0.355, r=0)
    with ding('ruchka', von=von, frei=True):
        rohr('h_rot', [(7.255, y + 0.013, -0.66), (7.29, y + 0.013, -0.46)], 0.012, seg=7)
    with ding('diktofon', von=von, frei=True):
        kiste('pr_schwarz', 7.62, y + 0.001, -0.56, 7.7, y + 0.032, -0.4, r=0.012)
        kiste('pr_alu', 7.632, y + 0.032, -0.55, 7.688, y + 0.037, -0.51, r=0.001); kugel('h_rot', 0.012, 7.66, y + 0.034, -0.47, seg=8, ringe=5)
    with ding('beydzh', von=von, frei=True):
        for i, x in enumerate((7.82, 7.96)):
            kiste('weiss', x, y + 0.001, -0.62, x + 0.11, y + 0.007 + i * 0.001, -0.47, r=0)
            bild('ausweis', (x + 0.004, y + 0.0085 + i * 0.001, -0.474), (x + 0.106, y + 0.0085 + i * 0.001, -0.474), (x + 0.106, y + 0.0085 + i * 0.001, -0.616), (x + 0.004, y + 0.0085 + i * 0.001, -0.616))
            rohr('h_blau', [(x + 0.055, y + 0.008, -0.62), (x + 0.01, y + 0.006, -0.7), (x + 0.1, y + 0.006, -0.72), (x + 0.06, y + 0.008, -0.62)], 0.006, seg=5, rund=0.04)
    with ding('gazeta', von=von, frei=True):
        kiste('h_papier', 8.1, y + 0.001, -0.56, 8.35, y + 0.012, -0.22, r=0)
        bild('zeitung', (8.103, y + 0.0135, -0.223), (8.347, y + 0.0135, -0.223), (8.347, y + 0.0135, -0.557), (8.103, y + 0.0135, -0.557))


def kleines(r):
    with ding('chasy', frei=True):
        x, y, z = 11.0, 2.55, -4.0
        kiste('pr_schwarz', x - 0.035, y - 0.3, z - 0.3, x + 0.02, y + 0.3, z + 0.3, r=0.012)
        bild('uhr', (x - 0.037, y - 0.265, z - 0.265), (x - 0.037, y - 0.265, z + 0.265), (x - 0.037, y + 0.265, z + 0.265), (x - 0.037, y + 0.265, z - 0.265))
    with ding('ventilyatsiya', frei=True):
        r.q('pr_alu', 'W', -2.6, -1.6, 2.7, 3.15, -0.005, 0.025, r=0.006)
        for i in range(7):
            r.q('pr_schwarz', 'W', -2.55, -1.65, 2.74 + i * 0.055, 2.765 + i * 0.055, 0.02, 0.028, r=0)
    with ding('ognetushitel', frei=True):
        zylinder('h_rot', 0.085, 0.44, 10.87, 0.12, -2.8, 16, fase=0.03); zylinder('pr_schwarz', 0.025, 0.06, 10.87, 0.56, -2.8, 10)
        rohr('pr_schwarz', [(10.87, 0.6, -2.8), (10.82, 0.62, -2.72), (10.8, 0.4, -2.7)], 0.012, seg=6, rund=0.05)
    with ding('urna'):
        dreh('pr_alu', [(0.15, 0), (0.17, 0.46), (0.19, 0.48), (0.15, 0.5), (0.14, 0.4)], 4.35, 0, -0.35, 18)
    with ding('plakat', frei=True):                                                   # Tafel mit dem Hausgebot an der Westwand
        r.q('pr_alu', 'W', -7.6, -6.5, 1.3, 2.5, -0.005, 0.025, r=0.006)
        r.q('h_papier', 'W', -7.55, -6.55, 1.35, 2.45, 0.02, 0.03, r=0)
        for i in range(6):
            r.q('h_blau' if i == 0 else 'pr_alu', 'W', -7.45, -6.65 - (i % 3) * 0.08, 2.26 - i * 0.14, (2.34 if i == 0 else 2.29) - i * 0.14, 0.028, 0.033, r=0)
    r.schalter('S', 6.55, 1.2); r.steckdose('W', -1.0); r.steckdose('O', -1.3)
