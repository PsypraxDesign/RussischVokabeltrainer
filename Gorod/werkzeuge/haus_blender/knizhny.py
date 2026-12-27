"""Buchhandlung „Кот учёный“ (Modul knizhny), 8,4 × 6,0 m: Regalwand mit Leiter im Norden, Landkarten und Reiseführer im Nordosten,
Kinderecke im Westen, Neuheitentisch in der Mitte, Kasse und Schreibwaren im Osten, Schaufenster zum Platz und Tür im Süden, Lesesessel, Ladenkatze."""
import math
import random

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, blatt, ding, dreh, gruppe, kiste, kugel, material, rohr, schlauch, topfpflanze, zylinder

AUGEN = [(0.35, -5.6, 8.1, -0.35)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.065, 0.062, 0.058)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)

FARBEN = ('h_buch_rot', 'h_buch_blau', 'h_buch_gruen', 'h_buch_ocker', 'h_creme', 'kn_lila', 'kn_tuerkis')


def bau():
    stoffe.alles(); kit.tafel('knizhny')
    material('kn_wand', '#efe3cc', 'korn', 0.5, glanz=0.06, rau=0.85)
    material('kn_sockel', '#3f5a4a', glanz=0.3, rau=0.45)
    material('kn_regal', '#7a5133', 'holz', 0.8, glanz=0.35, rau=0.4)
    material('kn_lila', '#6a4a7a', glanz=0.2); material('kn_tuerkis', '#2f7a78', glanz=0.2)
    r = Raum(8.4, 6.0, 3.1, waende='kn_wand', boden='h_parkett', fenster=[('S', 0.9, 4.4, 0.55, 2.55)], tueren=[('S', 5.7, 6.7, 2.25)],
             sockel=0.9, sockel_mat='kn_sockel', aussicht='strasse', fensterbank=True)
    r.schalter('S', 6.95); r.steckdose('W', -0.5); r.steckdose('O', -5.6)
    regalwand(); leiter(); karten(); kinderecke(); neuheiten(); pult(); postkarten(); kasse(); schreibwaren()
    schaufenster(); leseecke(); zeitschriften(); wandschmuck(r)
    for x, z in ((2.2, -2.2), (5.8, -2.2), (2.2, -4.5), (5.8, -4.5)):
        kit.deckenlampe(x, z, 3.1, r=0.24, art='schirm', watt=26)
    aufhellung(r, 26)


def schild(feld, x1, y1, x2, z, hoch=None):
    """Schild flach vor einer Nordwand (Vorderseite nach +z)."""
    y2 = y1 + (hoch or 0.19)
    with ding('tablichka', frei=True):
        kiste('h_holz_dunkel', x1 - 0.012, y1 - 0.012, z - 0.02, x2 + 0.012, y2 + 0.012, z - 0.001, r=0.003)
        bild(feld, (x1, y1, z), (x2, y1, z), (x2, y2, z), (x1, y2, z))


def reihe(x1, x2, y, z, saat, tief=0.2, hoch=0.32, wort='kniga', von=None, luecke=0.015):
    """Buchrücken nach +z, in den Farben der Handlung; z = Rückwand."""
    rnd = random.Random(saat)
    with ding(wort, von, frei=True):
        a = x1
        while a < x2 - 0.02:
            d = rnd.uniform(0.022, 0.05); h = hoch * rnd.uniform(0.72, 0.98); t = tief * rnd.uniform(0.82, 1.0); m = rnd.choice(FARBEN)
            if a + d > x2:
                break
            if rnd.random() < luecke:
                a += d * 1.6; continue
            kiste(m, a, y, z, a + d - 0.002, y + h, z + t, r=0)
            if d > 0.036:
                kiste('h_creme', a + 0.004, y + h * 0.66, z + t, a + d - 0.006, y + h * 0.8, z + t + 0.002, r=0)
            a += d


def stapel(wort, x, y, z, n, saat, b=0.2, t=0.15, von=None, deckel=None):
    """Liegende Bücher; deckel = Feld der Maltafel oben auf dem obersten."""
    rnd = random.Random(saat)
    with ding(wort, von, frei=True):
        for i in range(n):
            dx, dz = rnd.uniform(-0.012, 0.012), rnd.uniform(-0.01, 0.01)
            m = rnd.choice(FARBEN)
            kiste(m, x - b / 2 + dx, y + i * 0.036, z - t / 2 + dz, x + b / 2 + dx, y + i * 0.036 + 0.033, z + t / 2 + dz, r=0.003)
            kiste('h_papier', x - b / 2 + dx + 0.008, y + i * 0.036 + 0.005, z + t / 2 + dz - 0.002, x + b / 2 + dx - 0.008, y + i * 0.036 + 0.028, z + t / 2 + dz + 0.001, r=0)
        if deckel:
            yy = y + n * 0.036 - 0.0015
            bild(deckel, (x - b / 2 + 0.012 + dx, yy, z + t / 2 + dz - 0.006), (x + b / 2 - 0.012 + dx, yy, z + t / 2 + dz - 0.006),
                 (x + b / 2 - 0.012 + dx, yy, z - t / 2 + dz + 0.006), (x - b / 2 + 0.012 + dx, yy, z - t / 2 + dz + 0.006))


def stehbuch(wort, feld, x, y, z, b=0.21, h=0.28, t=0.045, m='h_buch_blau', von=None):
    """Buch mit dem Umschlag nach vorn (+z)."""
    with ding(wort, von, frei=True):
        kiste(m, x - b / 2, y, z - t, x + b / 2, y + h, z, r=0.004)
        kiste('h_papier', x + b / 2 - 0.004, y + 0.008, z - t + 0.008, x + b / 2 + 0.002, y + h - 0.008, z - 0.008, r=0)
        bild(feld, (x - b / 2 + 0.004, y + 0.004, z + 0.0015), (x + b / 2 - 0.004, y + 0.004, z + 0.0015), (x + b / 2 - 0.004, y + h - 0.004, z + 0.0015), (x - b / 2 + 0.004, y + h - 0.004, z + 0.0015))


def regalwand():
    z1, z2 = -5.998, -5.62
    boeden = [0.02 + i * 0.429 + 0.026 for i in range(7)]                          # Oberkanten
    for x1, x2 in ((0.12, 1.92), (1.94, 3.74), (3.76, 5.56)):
        von = (x1 + 0.9, -4.4)
        for k, y in enumerate(boeden):
            with ding('polka', von, frei=k > 0, plus=0.002):
                kiste('kn_regal', x1 + 0.025, y - 0.026, z1 + 0.012, x2 - 0.025, y, z2, r=0.003)
        for x in (x1, x2 - 0.025):
            with ding('polka', von, plus=0.002):
                kiste('kn_regal', x, 0.0, z1, x + 0.025, 2.64, z2 + 0.004, r=0.003)
        with ding('polka', von, plus=0.0):
            kiste('kn_regal', x1 + 0.027, 0.03, z1, x2 - 0.027, 2.61, z1 + 0.01, r=0)
    ys = boeden[:-1]                                                                # Oberkanten der Fächer (unten nach oben)
    for i, (x1, x2) in enumerate(((0.12, 1.92), (1.94, 3.74), (3.76, 5.56))):
        for k, y in enumerate(ys):
            frei = []
            if i == 0 and k == 2:
                frei = [(0.35, 0.65), (0.75, 1.05)]
            elif i == 1 and k == 2:
                frei = [(2.15, 2.45), (2.55, 2.85)]
            elif i == 2 and k == 2:
                frei = [(3.95, 4.25), (4.35, 4.65)]
            a = x1 + 0.05
            for u, v in frei + [(x2 - 0.04, x2)]:
                if u - a > 0.08:
                    reihe(a, u - 0.02, y, -5.985, saat=100 + i * 10 + k + int(a * 7), von=(x1 + 0.9, -4.4))
                a = v + 0.02
    y = ys[2]
    stehbuch('roman', 'u_roman', 0.5, y, -5.68, m='h_buch_rot', von=(0.8, -4.5))
    stehbuch('kniga', 'u_oblozhka', 0.9, y, -5.68, m='kn_tuerkis', von=(1.0, -4.5))
    stehbuch('stikhi', 'u_stikhi', 2.3, y, -5.68, von=(2.3, -4.5))
    stehbuch('stikhi', 'u_pushkin', 2.7, y, -5.68, m='h_buch_gruen', von=(2.7, -4.5))
    stehbuch('slovar', 'u_slovar', 4.1, y, -5.68, h=0.3, t=0.08, von=(4.1, -4.5))
    stehbuch('uchebnik', 'u_uchebnik', 4.5, y, -5.68, m='h_buch_gruen', von=(4.5, -4.5))
    schild('proza', 0.62, 2.69, 1.42, -5.62)
    schild('poeziya', 2.44, 2.69, 3.24, -5.62)
    schild('slovari', 4.14, 2.69, 5.18, -5.62)


def leiter():
    with ding('lestnitsa', von=(3.1, -4.3)):
        unten, oben = -5.0, -5.58
        for x in (3.28, 3.74):
            rohr('h_eiche', [(x, 0.08, unten), (x, 2.36, oben)], 0.026, seg=8)
            zylinder('dunkel', 0.05, 0.035, x, 0.0, unten, 12, fase=0.008)
        for i in range(8):
            t = (i + 0.7) / 8.6
            y, z = 0.08 + t * 2.28, unten + t * (oben - unten)
            kiste('h_eiche', 3.29, y - 0.012, z - 0.045, 3.73, y + 0.012, z + 0.045, r=0.006)
    with ding('lestnitsa', frei=True):
        rohr('messing', [(0.15, 2.38, -5.57), (5.55, 2.38, -5.57)], 0.014, seg=8)
        for x in (3.28, 3.74):
            kugel('messing', 0.03, x, 2.38, -5.575, seg=10, ringe=6)


def karten():
    with ding('karta', von=(7.1, -4.4), frei=True):
        kiste('h_holz', 6.06, 1.42, -5.998, 8.14, 2.82, -5.972, r=0.006)
        bild('karta', (6.1, 1.46, -5.969), (8.1, 1.46, -5.969), (8.1, 2.79, -5.969), (6.1, 2.79, -5.969))
        for x, y, m in ((6.58, 2.28, 'h_rot'), (6.49, 2.42, 'h_blau')):
            kugel(m, 0.018, x, y, -5.955, seg=8, ringe=5)
    with ding('polka', von=(7.1, -4.4)):
        kiste('kn_regal', 6.05, 0.0, -5.998, 8.3, 0.06, -5.55, r=0.005)
        kiste('kn_regal', 6.05, 0.86, -5.998, 8.3, 0.9, -5.55, r=0.008)
        for x in (6.05, 7.15, 8.27):
            kiste('kn_regal', x, 0.062, -5.996, x + 0.028, 0.858, -5.56, r=0.003)
    reihe(6.1, 7.13, 0.064, -5.95, 201, tief=0.28, hoch=0.3, von=(7.1, -4.4))
    reihe(7.19, 8.25, 0.064, -5.95, 202, tief=0.28, hoch=0.36, von=(7.1, -4.4))
    reihe(6.1, 7.13, 0.46, -5.95, 203, tief=0.26, hoch=0.3, von=(7.1, -4.4))
    reihe(7.19, 8.25, 0.46, -5.95, 204, tief=0.26, hoch=0.32, von=(7.1, -4.4))
    with ding('polka', frei=True):
        kiste('kn_regal', 6.08, 0.43, -5.99, 8.27, 0.455, -5.6, r=0.003)
    stehbuch('putevoditel', 'u_gid', 7.3, 0.902, -5.7, von=(7.3, -4.5), m='h_buch_rot')
    stehbuch('atlas', 'u_atlas', 7.65, 0.902, -5.72, b=0.26, h=0.34, von=(7.6, -4.5))
    stehbuch('putevoditel', 'u_kuhnya', 8.02, 0.902, -5.7, von=(7.8, -4.5), m='h_creme')
    with ding('globus', von=(6.5, -4.5), frei=True):
        x, z, y = 6.5, -5.74, 0.902
        zylinder('h_holz_dunkel', 0.11, 0.03, x, y, z, 20, fase=0.008); zylinder('messing', 0.014, 0.1, x, y + 0.03, z, 8)
        kugel('h_blau', 0.17, x, y + 0.3, z, seg=24, ringe=16)
        for i, (a, b, gr) in enumerate(((0.2, 0.3, 0.07), (1.1, -0.2, 0.055), (-0.7, 0.55, 0.05), (-1.2, -0.3, 0.06), (0.8, 0.6, 0.045), (2.2, 0.1, 0.07), (-2.4, 0.2, 0.06))):
            kugel('h_gruen', gr, x + math.sin(a) * math.cos(b) * 0.135, y + 0.3 + math.sin(b) * 0.135, z + math.cos(a) * math.cos(b) * 0.135, sy=0.7, seg=10, ringe=6)
        rohr('messing', [(x + 0.195 * math.sin(q), y + 0.3 + 0.195 * math.cos(q), z) for q in [-0.4 + i * 0.23 for i in range(17)]], 0.007, seg=5)
    schild('karty', 6.2, 1.12, 8.0, -5.975, hoch=0.17)


def kinderecke():
    with ding('polka', von=(1.4, -4.3)):
        kiste('h_weissholz', 0.002, 0.0, -5.2, 0.34, 0.08, -3.4, r=0.004)
        for y in (0.5, 0.94):
            kiste('h_weissholz', 0.002, y, -5.2, 0.34, y + 0.035, -3.4, r=0.008)
        for z in (-5.196, -4.31, -3.432):
            kiste('h_weissholz', 0.004, 0.082, z, 0.32, 0.938, z + 0.028, r=0.004)
    rnd = random.Random(31)
    for y, (z1, z2) in [(y, s) for y in (0.082, 0.537) for s in ((-5.16, -4.33), (-4.27, -3.45))]:
        with ding('kniga', von=(1.4, -4.3), frei=True):
            z = z1
            while z < z2 - 0.04:
                d = rnd.uniform(0.02, 0.04); h = rnd.uniform(0.24, 0.34); m = rnd.choice(FARBEN)
                if z + d > z2:
                    break
                kiste(m, 0.05, y, z, 0.05 + rnd.uniform(0.18, 0.24), y + h, z + d - 0.002, r=0)
                z += d
    for i, feld in enumerate(('u_skazki', 'u_azbuka', 'u_koshki', 'u_skazki')):
        z = -4.98 + i * 0.42
        with ding('detskaya_kniga', von=(1.3, -4.3), frei=True):
            kiste('h_creme', 0.12, 0.976, z - 0.12, 0.165, 1.306, z + 0.12, r=0.004)
            bild(feld, (0.1665, 0.98, z + 0.116), (0.1665, 0.98, z - 0.116), (0.1665, 1.302, z - 0.116), (0.1665, 1.302, z + 0.116))
    with ding('tablichka', frei=True):
        kiste('h_holz_dunkel', 0.001, 1.5, -4.75, 0.012, 1.76, -3.85, r=0)
        bild('detyam', (0.0135, 1.515, -3.87), (0.0135, 1.515, -4.73), (0.0135, 1.745, -4.73), (0.0135, 1.745, -3.87))
    with ding('kovyor', frei=True):
        kiste('h_senf', 0.6, 0.001, -4.95, 2.2, 0.01, -3.45, r=0)
        bild('teppich', (0.602, 0.012, -3.452), (2.198, 0.012, -3.452), (2.198, 0.012, -4.948), (0.602, 0.012, -4.948))
    with ding('stolik', von=(2.2, -3.6)):
        zylinder('h_weissholz', 0.33, 0.035, 1.35, 0.46, -4.25, 24, fase=0.012)
        for dx, dz in ((-0.2, -0.2), (0.2, -0.2), (-0.2, 0.2), (0.2, 0.2)):
            rohr('h_weissholz', [(1.35 + dx * 0.9, 0, -4.25 + dz * 0.9), (1.35 + dx * 0.7, 0.46, -4.25 + dz * 0.7)], 0.022, seg=8)
    y = 0.496
    with ding('detskaya_kniga', von=(2.0, -3.6), frei=True):
        kiste('h_blau', 1.17, y, -4.34, 1.45, y + 0.012, -4.14, r=0.002)
        bild('u_skazki', (1.19, y + 0.0135, -4.15), (1.31, y + 0.0135, -4.15), (1.31, y + 0.0135, -4.33), (1.19, y + 0.0135, -4.33))
    with ding('karandash', von=(2.0, -3.6), frei=True):
        for i, m in enumerate(('h_rot', 'h_blau', 'h_gruen', 'h_senf')):
            rohr(m, [(1.5 + i * 0.028, y + 0.008, -4.36), (1.52 + i * 0.028, y + 0.008, -4.18)], 0.008, seg=6)
    for x, z, m, ry in ((1.95, -4.3, 'h_rot', 90), (1.35, -4.82, 'h_gruen', 0)):
        with ding('stul', von=(2.3, -3.5)):
            with gruppe((x, 0, z), ry):
                kiste(m, x - 0.15, 0.28, z - 0.14, x + 0.15, 0.31, z + 0.15, r=0.008)
                for dx in (-0.14, 0.11):
                    for dz in (-0.13, 0.11):
                        kiste('h_weissholz', x + dx, 0, z + dz, x + dx + 0.03, 0.28, z + dz + 0.03, r=0.004)
                    kiste('h_weissholz', x + dx, 0.31, z - 0.14, x + dx + 0.03, 0.62, z - 0.11, r=0.004)
                kiste(m, x - 0.15, 0.48, z - 0.145, x + 0.15, 0.6, z - 0.105, r=0.012)
    with ding('mishka', von=(2.1, -3.4), frei=True):
        _baer(0.75, 0.0, -3.62, 1.0)


def _baer(x, y, z, s):
    kugel('h_fell', 0.13 * s, x, y + 0.14 * s, z, sy=1.05, seg=16, ringe=11); kugel('h_creme', 0.075 * s, x + 0.075 * s, y + 0.13 * s, z, sy=1.1, seg=12, ringe=8)
    kugel('h_fell', 0.1 * s, x + 0.015, y + 0.34 * s, z, seg=16, ringe=11); kugel('h_creme', 0.042 * s, x + 0.1 * s, y + 0.315 * s, z, seg=10, ringe=7)
    kugel('dunkel', 0.012 * s, x + 0.142 * s, y + 0.325 * s, z, seg=8, ringe=5)
    for d in (-1, 1):
        kugel('h_fell', 0.04 * s, x, y + 0.43 * s, z + d * 0.075 * s, seg=10, ringe=6); kugel('dunkel', 0.011 * s, x + 0.105 * s, y + 0.362 * s, z + d * 0.038 * s, seg=8, ringe=5)
        schlauch('h_fell', [(x + 0.02, y + 0.22 * s, z + d * 0.11 * s, 0.045 * s), (x + 0.14 * s, y + 0.15 * s, z + d * 0.15 * s, 0.038 * s)], seg=10)
        schlauch('h_fell', [(x + 0.03, y + 0.06 * s, z + d * 0.09 * s, 0.055 * s), (x + 0.2 * s, y + 0.05 * s, z + d * 0.14 * s, 0.048 * s)], seg=10)
    kiste('h_rot', x + 0.08 * s, y + 0.235 * s, z - 0.05 * s, x + 0.12 * s, y + 0.262 * s, z + 0.05 * s, r=0.008)


def neuheiten():
    x1, x2, z1, z2, y = 3.0, 4.7, -3.35, -2.5, 0.78
    with ding('stol', von=(3.85, -1.7)):
        kiste('h_holz', x1, y - 0.05, z1, x2, y, z2, r=0.012, seg=2)
    with ding('stol', von=(3.85, -1.7)):
        for x in (x1 + 0.08, x2 - 0.14):
            for z in (z1 + 0.08, z2 - 0.14):
                kiste('h_holz_dunkel', x, 0, z, x + 0.06, y - 0.052, z + 0.06, r=0.006)
        kiste('h_holz_dunkel', x1 + 0.14, 0.22, z1 + 0.1, x2 - 0.14, 0.245, z2 - 0.1, r=0.004)
    stapel('uchebnik', 3.3, 0.247, -2.95, 4, 41, b=0.24, t=0.18, von=(3.85, -1.7))
    stapel('kniga', 4.3, 0.247, -2.95, 3, 42, b=0.24, t=0.18, von=(3.85, -1.7))
    stapel('roman', 3.27, y, -2.72, 5, 43, von=(3.5, -1.7), deckel='u_roman')
    stapel('kniga', 3.6, y, -2.74, 3, 44, b=0.19, von=(3.7, -1.7), deckel='u_chekhov')
    stapel('slovar', 4.42, y, -2.74, 2, 45, b=0.23, t=0.17, von=(4.3, -1.7), deckel='u_slovar')
    stapel('uchebnik', 4.42, y, -3.12, 4, 46, von=(4.3, -1.7), deckel='u_uchebnik')
    stapel('kniga', 3.3, y, -3.12, 3, 47, von=(3.4, -1.7), deckel='u_pushkin')
    with ding('oblozhka', von=(3.9, -1.7), frei=True):
        rohr('messing', [(3.96, y, -3.02), (3.96, y + 0.14, -3.1), (3.96, y, -3.16)], 0.008, seg=5, rund=0.02)
    stehbuch('oblozhka', 'u_oblozhka', 3.96, y + 0.012, -2.99, b=0.24, h=0.33, t=0.05, m='kn_tuerkis', von=(3.9, -1.7))
    with ding('tablichka', frei=True):
        kiste('h_holz_dunkel', 3.57, y + 0.002, -3.28, 4.29, y + 0.19, -3.25, r=0.004)
        bild('novinki', (3.59, y + 0.012, -3.248), (4.27, y + 0.012, -3.248), (4.27, y + 0.18, -3.248), (3.59, y + 0.18, -3.248))
    with ding('zakladka', von=(4.0, -1.6), frei=True):
        for i, m in enumerate(('h_rot', 'h_blau', 'h_senf', 'kn_lila', 'h_gruen')):
            kiste(m, 3.84 + i * 0.05, y + 0.001, -2.68, 3.875 + i * 0.05, y + 0.006, -2.53, r=0)
            kugel(m, 0.012, 3.858 + i * 0.05, y + 0.007, -2.52, sy=0.4, seg=8, ringe=4)


def pult():
    x, z = 2.45, -2.75
    with ding('podstavka', von=(2.4, -1.7)):
        zylinder('h_holz_dunkel', 0.2, 0.035, x, 0.0, z, 20, fase=0.01)
        dreh('h_holz_dunkel', [(0.05, 0.03), (0.032, 0.2), (0.028, 0.75), (0.05, 0.92)], x, 0, z, 12)
    with ding('stranitsa', von=(2.4, -1.7), frei=True):
        with gruppe((x, 1.0, z), 28, 'x'):
            kiste('h_holz', x - 0.3, 0.975, z - 0.2, x + 0.3, 1.0, z + 0.2, r=0.008)
            kiste('h_buch_rot', x - 0.27, 1.0, z - 0.175, x + 0.27, 1.012, z + 0.175, r=0.003)
            kiste('h_papier', x - 0.258, 1.012, z - 0.165, x + 0.258, 1.035, z + 0.165, r=0.006)
            bild('seiten', (x - 0.252, 1.037, z + 0.158), (x + 0.252, 1.037, z + 0.158), (x + 0.252, 1.037, z - 0.158), (x - 0.252, 1.037, z - 0.158))
            kiste('h_holz', x - 0.3, 1.0, z + 0.185, x + 0.3, 1.035, z + 0.2, r=0.004)


def postkarten():
    x, z = 5.45, -1.75
    with ding('podstavka', von=(4.8, -1.4)):
        zylinder('dunkel', 0.2, 0.03, x, 0.0, z, 20, fase=0.008); zylinder('dunkel', 0.016, 1.62, x, 0.03, z, 8)
        kugel('messing', 0.035, x, 1.66, z, seg=10, ringe=7)
    felder = ('k_moskva', 'k_kot', 'k_les', 'k_roza')
    for k in range(4):
        with ding('otkrytka', von=(4.7, -1.5), frei=True):
            with gruppe((x, 0, z), k * 90 + 22):
                for i, y in enumerate((0.72, 0.93, 1.14, 1.35)):
                    rohr('dunkel', [(x - 0.11, y - 0.005, z + 0.135), (x + 0.11, y - 0.005, z + 0.135)], 0.005, seg=4)
                    kiste('h_papier', x - 0.085, y, z + 0.115, x + 0.085, y + 0.122, z + 0.128, r=0)
                    bild(felder[(i + k) % 4], (x - 0.082, y + 0.003, z + 0.1295), (x + 0.082, y + 0.003, z + 0.1295), (x + 0.082, y + 0.119, z + 0.1295), (x - 0.082, y + 0.119, z + 0.1295))
                rohr('dunkel', [(x, 0.7, z), (x, 0.7, z + 0.12)], 0.006, seg=4)
                rohr('dunkel', [(x, 1.46, z), (x, 1.46, z + 0.12)], 0.006, seg=4)


def kasse():
    x1, x2, z1, z2, y = 6.35, 7.05, -3.95, -2.05, 0.98
    with ding('prilavok', von=(5.5, -3.0)):
        kiste('kn_regal', x1 + 0.04, 0.0, z1 + 0.03, x2, y - 0.04, z2 - 0.03, r=0.008)
        for i in range(3):
            z = z1 + 0.12 + i * 0.6
            kiste('h_holz_dunkel', x1 + 0.024, 0.14, z, x1 + 0.042, 0.8, z + 0.48, r=0.008)
        kiste('h_eiche', x1 - 0.03, y - 0.04, z1, x2 + 0.03, y, z2, r=0.012, seg=2)
    with ding('kassa', von=(5.4, -3.4), frei=True):
        kiste('dunkel', 6.62, y, -3.62, 6.95, y + 0.11, -3.22, r=0.02, seg=2)
        kiste('stahl', 6.64, y + 0.11, -3.6, 6.82, y + 0.16, -3.24, r=0.012)
        for i in range(3):
            for k in range(4):
                kiste('weiss', 6.66 + i * 0.047, y + 0.16, -3.56 + k * 0.07, 6.695 + i * 0.047, y + 0.172, -3.515 + k * 0.07, r=0.004)
        kiste('dunkel', 6.9, y + 0.11, -3.55, 6.95, y + 0.32, -3.29, r=0.012)
        kiste('scheibe_hell', 6.894, y + 0.17, -3.53, 6.901, y + 0.3, -3.31, r=0)
    with ding('tablichka', frei=True):
        rohr('messing', [(6.7, 2.55, -3.0), (6.7, 3.1, -3.0)], 0.008, seg=5)
        kiste('h_holz_dunkel', 6.68, 2.32, -3.3, 6.72, 2.55, -2.7, r=0.006)
        bild('kassa', (6.678, 2.34, -3.27), (6.678, 2.34, -2.73), (6.678, 2.53, -2.73), (6.678, 2.53, -3.27))
    with ding('ruchka', von=(5.5, -2.7), frei=True):
        zylinder('h_blau', 0.038, 0.09, 6.6, y, -2.82, 14)
        for i, (m, dx, dz) in enumerate((('h_buch_rot', -0.03, 0.01), ('h_buch_blau', 0.025, 0.02), ('dunkel', 0.0, -0.03), ('h_gruen', 0.03, -0.015))):
            rohr(m, [(6.6, y + 0.02, -2.82), (6.6 + dx, y + 0.2, -2.82 + dz)], 0.007, seg=6)
    with ding('zakladka', von=(5.5, -2.5), frei=True):
        kiste('h_holz_dunkel', 6.48, y, -2.62, 6.68, y + 0.03, -2.42, r=0.006)
        for i, m in enumerate(('h_rot', 'kn_tuerkis', 'h_senf', 'kn_lila')):
            kiste(m, 6.53 + i * 0.03, y + 0.03, -2.59 + i * 0.035, 6.536 + i * 0.03, y + 0.17, -2.53 + i * 0.035, r=0)
    with ding('paket', von=(5.5, -2.2), frei=True):
        kiste('h_karton', 6.55, y, -2.3, 6.86, y + 0.3, -2.12, r=0.008)
        rohr('h_korb', [(6.63, y + 0.29, -2.21), (6.63, y + 0.39, -2.21), (6.78, y + 0.39, -2.21), (6.78, y + 0.29, -2.21)], 0.008, seg=5, rund=0.04)
    with ding('kniga', von=(5.5, -3.8), frei=True):
        kiste('h_buch_gruen', 6.5, y, -3.86, 6.72, y + 0.04, -3.7, r=0.004); kiste('h_buch_ocker', 6.52, y + 0.04, -3.85, 6.7, y + 0.07, -3.72, r=0.004)


def schreibwaren():
    with ding('polka', von=(7.6, -2.0), frei=True):
        for y in (1.18, 1.62, 2.06):
            kiste('kn_regal', 8.12, y, -4.7, 8.398, y + 0.028, -1.7, r=0.004)
        for z in (-4.694, -3.7, -2.7, -1.734):
            kiste('kn_regal', 8.13, 1.2, z, 8.39, 2.3, z + 0.026, r=0.003)
    rnd = random.Random(61)
    for z1 in (-4.62, -4.2):
        with ding('tetrad', von=(7.5, -4.2), frei=True):
            for i in range(6):
                m = rnd.choice(('h_blau', 'h_rot', 'h_gruen', 'h_senf', 'h_rosa', 'kn_tuerkis'))
                kiste(m, 8.17 + (i % 2) * 0.012, 1.21 + i * 0.019, z1 + rnd.uniform(-0.01, 0.01), 8.34, 1.227 + i * 0.019, z1 + 0.3, r=0.002)
    for z in (-3.55, -3.3, -3.05):
        with ding('ruchka', von=(7.5, -3.3), frei=True):
            zylinder('h_lack', 0.048, 0.1, 8.24, 1.208, z, 14)
            for i in range(6):
                a = i * 1.05
                rohr(FARBEN[(i + int(z * 10)) % 7], [(8.24 + 0.014 * math.sin(a), 1.215 + i * 0.006, z + 0.014 * math.cos(a)), (8.24 + 0.035 * math.sin(a), 1.44, z + 0.035 * math.cos(a))], 0.006, seg=5)
    with ding('penal', von=(7.5, -2.2), frei=True):
        for i, (m, z) in enumerate((('h_rot', -2.55), ('h_blau', -2.25), ('kn_lila', -1.95))):
            w.polster(m, 8.17, 1.208, z, 8.33, 1.27, z + 0.24, r=0.028, fein=2)
    with ding('kraski', von=(7.5, -4.2), frei=True):
        for z in (-4.55, -4.1):
            kiste('weiss', 8.16, 1.65, z, 8.36, 1.69, z + 0.34, r=0.008)
            for i in range(8):
                zylinder(FARBEN[i % 7], 0.016, 0.008, 8.23 + (i % 2) * 0.06, 1.69, z + 0.06 + (i // 2) * 0.072, 10)
    with ding('lineyka', von=(7.5, -3.2), frei=True):
        for i, m in enumerate(('h_eiche', 'kn_tuerkis', 'h_senf')):
            kiste(m, 8.14, 1.652 + i * 0.012, -3.55 + i * 0.03, 8.19, 1.662 + i * 0.012, -2.9 + i * 0.03, r=0.002)
    with ding('lastik', von=(7.5, -2.3), frei=True):
        for i in range(5):
            kiste('h_rosa', 8.2, 1.65, -2.58 + i * 0.16, 8.29, 1.69, -2.48 + i * 0.16, r=0.012)
            kiste('h_blau', 8.2, 1.65, -2.48 + i * 0.16, 8.29, 1.69, -2.455 + i * 0.16, r=0.004)
    with ding('tetrad', von=(7.4, -3.2), frei=True):
        for i in range(10):
            z = -4.55 + i * 0.27
            kiste(FARBEN[(i * 3) % 7], 8.28, 2.09, z, 8.31, 2.34, z + 0.2, r=0.002)
    with ding('tablichka', frei=True):
        kiste('h_holz_dunkel', 8.386, 2.46, -3.74, 8.399, 2.72, -2.66, r=0)
        bild('kants', (8.3845, 2.48, -3.72), (8.3845, 2.48, -2.68), (8.3845, 2.7, -2.68), (8.3845, 2.7, -3.72))


def schaufenster():
    with ding('vitrina', von=(2.7, -1.7)):
        kiste('kn_regal', 1.1, 0.0, -0.62, 4.2, 0.36, -0.06, r=0.01)
        kiste('h_eiche', 1.06, 0.36, -0.66, 4.24, 0.4, -0.05, r=0.012)
    y = 0.402
    for wort, feld, x, b, h, m in (('kniga', 'u_oblozhka', 1.4, 0.22, 0.3, 'kn_tuerkis'), ('roman', 'u_roman', 1.72, 0.2, 0.27, 'h_buch_rot'), ('detskaya_kniga', 'u_skazki', 2.04, 0.2, 0.26, 'kn_lila'), ('stikhi', 'u_pushkin', 3.55, 0.2, 0.27, 'h_buch_gruen'), ('atlas', 'u_atlas', 3.9, 0.24, 0.32, 'h_buch_blau')):
        with gruppe((x, y, -0.34), 180):
            stehbuch(wort, feld, x, y, -0.31, b=b, h=h, m=m, von=(2.7, -1.7))
    with ding('kot', von=(2.8, -1.6), frei=True):
        _katze(2.75, y, -0.35)


def _katze(x, y, z):
    """Getigerte Katze, liegt zusammengerollt wie eine Sphinx, Kopf nach Westen, schaut in den Laden."""
    w.polster('h_fell', x - 0.2, y, z - 0.12, x + 0.22, y + 0.19, z + 0.12, r=0.095, fein=3)
    kugel('h_fell', 0.092, x - 0.21, y + 0.2, z - 0.035, seg=18, ringe=12)
    kugel('h_creme', 0.042, x - 0.235, y + 0.172, z - 0.11, sy=0.75, seg=12, ringe=8)
    kugel('h_rosa', 0.01, x - 0.238, y + 0.185, z - 0.153, seg=8, ringe=5)
    for d in (-1, 1):
        dreh('h_fell', [(0.036, 0), (0.018, 0.045), (0.001, 0.075)], x - 0.21 + d * 0.052, y + 0.265, z - 0.035, 10)
        dreh('h_rosa', [(0.02, 0), (0.001, 0.045)], x - 0.21 + d * 0.052, y + 0.272, z - 0.056, 8)
        kugel('h_gruen', 0.014, x - 0.21 + d * 0.034, y + 0.215, z - 0.117, seg=8, ringe=6); kugel('dunkel', 0.006, x - 0.21 + d * 0.034, y + 0.215, z - 0.13, sy=1.7, seg=6, ringe=4)
        for k in (0.0, 0.012):
            rohr('weiss', [(x - 0.235 + d * 0.02, y + 0.172 - k, z - 0.145), (x - 0.235 + d * 0.11, y + 0.18 - k * 2, z - 0.13)], 0.0015, seg=3)
        schlauch('h_creme', [(x - 0.14 + d * 0.055, y + 0.035, z - 0.08, 0.035), (x - 0.15 + d * 0.06, y + 0.03, z - 0.17, 0.03)], seg=10)
    for i in range(3):
        rohr('h_holz_dunkel', [(x - 0.02 + i * 0.08, y + 0.1, z - 0.118), (x - 0.01 + i * 0.08, y + 0.188, z - 0.03), (x - 0.02 + i * 0.08, y + 0.15, z + 0.09)], 0.011, seg=5, rund=0.06)
    schlauch('h_fell', [(x + 0.2, y + 0.06, z, 0.045), (x + 0.3, y + 0.04, z - 0.09, 0.04), (x + 0.2, y + 0.035, z - 0.17, 0.035), (x + 0.04, y + 0.03, z - 0.175, 0.028)], seg=12)


def leseecke():
    x, z = 0.75, -1.65
    with ding('kreslo', von=(2.0, -1.6)):
        w.polster('h_petrol', x - 0.35, 0.12, z - 0.33, x + 0.34, 0.42, z + 0.33, r=0.07)
        w.polster('h_petrol', x - 0.2, 0.41, z - 0.3, x + 0.33, 0.52, z + 0.3, r=0.05)
        for dx, dz in ((-0.3, -0.34), (0.27, -0.34), (-0.3, 0.31), (0.27, 0.31)):
            kiste('h_holz_dunkel', x + dx, 0, z + dz, x + dx + 0.05, 0.13, z + dz + 0.05, r=0.006)
    with ding('kreslo', von=(2.0, -1.6), frei=True):
        w.polster('h_petrol', x - 0.46, 0.4, z - 0.36, x - 0.22, 1.14, z + 0.36, r=0.09)
        for dz in (-0.45, 0.31):
            w.polster('h_petrol', x - 0.4, 0.3, z + dz, x + 0.3, 0.68, z + dz + 0.14, r=0.06)
    with ding('podushka', von=(2.0, -1.6), frei=True):
        with gruppe((x - 0.13, 0.7, z + 0.12), 12, 'z'):
            w.polster('h_senf', x - 0.2, 0.52, z - 0.06, x - 0.07, 0.86, z + 0.29, r=0.06)
    with ding('pled', von=(2.0, -1.6), frei=True):
        w.polster('h_rot', x - 0.1, 0.665, z - 0.46, x + 0.22, 0.71, z - 0.28, r=0.02, fein=2)
        w.polster('h_rot', x - 0.08, 0.32, z - 0.475, x + 0.2, 0.69, z - 0.455, r=0.008, fein=2)
    with ding('torsher', von=(1.7, -1.0), frei=True):
        zylinder('dunkel', 0.14, 0.03, 0.3, 0.0, -0.85, 18, fase=0.008); rohr('messing', [(0.3, 0.02, -0.85), (0.3, 1.45, -0.85), (0.5, 1.62, -0.98)], 0.014, seg=8, rund=0.15)
        dreh('h_schirm', [(0.19, 0), (0.11, 0.22), (0.1, 0.22), (0.185, 0.005)], 0.5, 1.4, -0.98, 24, offen=True)
    w.flaechenlicht(0.5, 1.41, -0.98, 0.22, 0.22, (0, -1, 0), 12, (1.0, 0.82, 0.58)); w.flaechenlicht(0.5, 1.63, -0.98, 0.14, 0.14, (0, 1, 0), 6, (1.0, 0.82, 0.58))
    with ding('stolik', von=(2.0, -2.4)):
        zylinder('h_holz_dunkel', 0.23, 0.03, 0.55, 0.55, -2.45, 24, fase=0.01); zylinder('h_holz_dunkel', 0.025, 0.53, 0.55, 0.02, -2.45, 10); zylinder('h_holz_dunkel', 0.14, 0.025, 0.55, 0.0, -2.45, 18, fase=0.008)
    y = 0.582
    with ding('chashka', von=(1.6, -2.4), frei=True):
        zylinder('h_lack', 0.07, 0.008, 0.62, y - 0.001, -2.38, 18)
        dreh('h_blau', [(0.028, 0), (0.045, 0.085), (0.04, 0.085), (0.025, 0.01)], 0.62, y + 0.008, -2.38, 18)
        rohr('h_blau', [(0.662, y + 0.07, -2.38), (0.695, y + 0.055, -2.38), (0.655, y + 0.028, -2.38)], 0.007, seg=5, rund=0.015)
    with ding('ochki', von=(1.6, -2.4), frei=True):
        for dz in (-0.04, 0.04):
            rohr('dunkel', [(0.46 + 0.028 * math.cos(q * math.pi / 6), y + 0.012, -2.52 + dz + 0.028 * math.sin(q * math.pi / 6)) for q in range(13)], 0.004, seg=4)
            rohr('dunkel', [(0.44, y + 0.012, -2.52 + dz * 1.5), (0.34, y + 0.006, -2.52 + dz * 1.4)], 0.003, seg=4)
    with ding('kniga', von=(1.6, -2.4), frei=True):
        kiste('h_buch_rot', 0.38, y, -2.42, 0.54, y + 0.035, -2.3, r=0.004)


def zeitschriften():
    with ding('polka', von=(7.6, -1.3)):
        kiste('kn_regal', 7.2, 0.0, -0.06, 8.3, 1.55, -0.02, r=0.005)
        for x in (7.2, 8.27):
            kiste('kn_regal', x, 0.0, -0.3, x + 0.03, 1.55, -0.062, r=0.005)
        for y in (0.18, 0.62, 1.06):
            kiste('kn_regal', 7.232, y, -0.29, 8.268, y + 0.025, -0.062, r=0.003)
            kiste('kn_regal', 7.232, y + 0.027, -0.3, 8.268, y + 0.07, -0.285, r=0.003)
    felder = ('z_nauka', 'z_sad', 'z_murzik', 'z_puteshestviya', 'z_dom')
    for k, y in enumerate((0.208, 0.648, 1.088)):
        with ding('zhurnal', von=(7.6, -1.3), frei=True):
            for i in range(4):
                x = 7.3 + i * 0.235
                with gruppe((x + 0.1, y, -0.2), 10, 'x'):
                    kiste('h_papier', x, y, -0.205, x + 0.2, y + 0.27, -0.195, r=0)
                    bild(felder[(i + k * 2) % 5], (x + 0.2, y, -0.2065), (x, y, -0.2065), (x, y + 0.27, -0.2065), (x + 0.2, y + 0.27, -0.2065))
    with ding('tablichka', frei=True):
        kiste('h_holz_dunkel', 7.34, 1.63, -0.018, 8.14, 1.87, -0.004, r=0)
        bild('zhurnaly', (8.12, 1.645, -0.0195), (7.36, 1.645, -0.0195), (7.36, 1.855, -0.0195), (8.12, 1.855, -0.0195))


def wandschmuck(r):
    for z, feld in ((-3.02, 'pushkin'), (-2.45, 'chekhov'), (-1.88, 'akhmatova')):
        r.bild(feld, 'W', z, 1.68, 0.42, 0.54, wort='portret', rahmen='h_holz_dunkel')
    with ding('tablichka', frei=True):
        kiste('h_holz_dunkel', 0.001, 2.52, -3.56, 0.012, 2.86, -0.96, r=0)
        bild('laden', (0.0135, 2.54, -0.98), (0.0135, 2.54, -3.54), (0.0135, 2.84, -3.54), (0.0135, 2.84, -0.98))
    r.bild('plakat', 'O', -0.9, 1.75, 0.46, 0.62, wort='plakat', rahmen='h_holz')
    with ding('chasy', frei=True):
        _uhr(8.385, 2.55, -4.95)
    with ding('kalendar', frei=True):
        kiste('h_papier', 8.394, 1.35, -5.55, 8.399, 1.8, -5.22, r=0)
        bild('kalender', (8.3925, 1.35, -5.55), (8.3925, 1.35, -5.22), (8.3925, 1.8, -5.22), (8.3925, 1.8, -5.55))
    with ding('korzina', von=(5.8, -1.3)):
        dreh('h_korb', [(0.16, 0), (0.2, 0.26), (0.215, 0.28), (0.19, 0.28), (0.15, 0.03), (0, 0.03)], 5.3, 0, -0.45, 18)
    with ding('korzina', von=(5.8, -1.3), frei=True):
        rohr('h_korb', [(5.11, 0.27, -0.45), (5.14, 0.42, -0.45), (5.3, 0.48, -0.45), (5.46, 0.42, -0.45), (5.49, 0.27, -0.45)], 0.012, seg=6, rund=0.05)
    with ding('ognetushitel', von=(6.6, -1.2), frei=True):
        zylinder('h_rot', 0.065, 0.36, 6.9, 0.14, -0.1, 16, fase=0.02); zylinder('dunkel', 0.022, 0.07, 6.9, 0.5, -0.1, 10)
        rohr('dunkel', [(6.9, 0.56, -0.1), (6.99, 0.52, -0.1), (6.99, 0.3, -0.1)], 0.01, seg=5, rund=0.04)
    topfpflanze(8.0, 0, -5.2, 0.9, wort='tsvetok', topf='h_ton', art='hoch', r=0.14, von=(7.3, -4.6), frei=False)
    topfpflanze(1.0, 0.55, -0.28, 0.3, wort='tsvetok', topf='h_ton', r=0.06, bluete='h_rot', von=(1.6, -1.6))


def _uhr(x, y, z):
    """Wanduhr an der Ostwand (Zifferblatt nach Westen)."""
    with gruppe((x, y, z), -90):
        from mathutils import Matrix
        for prof, m in (([(0.19, 0), (0.2, 0.02), (0.19, 0.035)], 'h_holz_dunkel'), ([(0.165, 0.004), (0.165, 0.038)], 'weiss')):
            dreh(m, prof, x, 0, 0, 24)
            w.TEILE[-1].data.transform(Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Translation(-w.P(x, 0, 0)))
        kiste('dunkel', x - 0.007, y - 0.006, z + 0.042, x + 0.007, y + 0.13, z + 0.048, r=0)
        kiste('dunkel', x - 0.09, y - 0.007, z + 0.042, x + 0.006, y + 0.007, z + 0.049, r=0)
        for i in range(12):
            a = i * math.pi / 6
            kiste('dunkel', x + 0.14 * math.sin(a) - 0.006, y + 0.14 * math.cos(a) - 0.006, z + 0.038, x + 0.14 * math.sin(a) + 0.006, y + 0.14 * math.cos(a) + 0.006, z + 0.043, r=0)
