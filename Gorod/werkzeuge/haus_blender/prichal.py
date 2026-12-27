"""Pier zum U-Boot (Modul prichal), 12 × 24 m, Polarnacht wie in kpp: hinter dem offenen Schlagbaum (Süden) ein verschneiter Weg mit
Laternen und Spuren, das Ufer, der Pier, ein Steg und die offene Luke eines erfundenen U-Boots. Himmel mit Polarlicht: module/prichal/raum3d.js."""
import math
import random

import bmesh

import eng
import kit
import kpp
import stoffe
import werkstatt as w
from kit import bild, ding, dreh, gruppe, kiste, kugel, material, rohr, zone, zylinder

B, T = 12.0, 24.0
AUGEN = [(2.0, -9.0, 10.0, -0.35), (2.2, -12.6, 9.8, -9.0), (4.6, -18.4, 7.4, -12.6), (3.2, -20.6, 8.8, -18.4), (5.4, -22.6, 6.6, -20.6), (3.6, -23.5, 8.0, -22.6)]
RASTER = 0.9
MITTEL = 0.27
WELT = (0.16, 0.24, 0.42)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
GROB = {'kp_schnee': 0.5, 'kp_weg': 0.5, 'kp_fern': 0.08, 'pr_wasser': 0.4}
ZUF = random.Random(51)
WASSER = [[0, -23.6, 4.6, -20.6], [0, -20.6, 3.2, -18.4], [0, -18.4, 4.6, -12.6], [7.4, -18.4, 12, -12.6], [8.8, -20.6, 12, -18.4], [7.4, -23.6, 12, -20.6],
                 [0, -22.6, 5.4, -20.6], [6.6, -22.6, 12, -20.6], [0, -23.6, 3.6, -22.6], [8.0, -23.6, 12, -22.6]]   # nicht begehbar: Wasser neben Pier, Steg und Deck


def bau():
    stoffe.alles(); kit.tafel('prichal')
    for r in WASSER:
        kit.hindernis(*r)
    material('kp_schnee', '#e6eefa', 'korn', 0.6, glanz=0.25, rau=0.6, laengs=False)
    material('kp_weg', '#aab6c6', 'korn', 0.8, glanz=0.3, rau=0.5, laengs=False)
    material('kp_fern', '#8796b4', 'korn', 1.5, laengs=False)
    material('kp_tanne', '#1f4236', glanz=0.1, rau=0.8, doppel=True)
    material('kp_rot', '#d0322a', glanz=0.5, rau=0.35)
    material('kp_scheibe', '#ffd489', leuchtet=0.9)
    material('kp_licht', '#fff0c8', leuchtet=2.6)
    material('pr_wasser', '#15294a', glanz=0.75, rau=0.12)
    material('pr_rumpf', '#2b333d', glanz=0.45, rau=0.4)
    material('pr_turm', '#47535f', glanz=0.45, rau=0.4)
    material('pr_eis', '#cfe2f4', glanz=0.6, rau=0.2)
    kit.draussen(B, T, 5.5)
    material('ms_grau', '#7d8b99', glanz=0.3, rau=0.45)
    material('ms_hell', '#aebccb', glanz=0.3, rau=0.45)
    material('ms_gruen', '#4f7d78', glanz=0.3, rau=0.45)
    material('ms_orange', '#e2702c', glanz=0.35, rau=0.4)
    material('ms_fern', '#46566d', glanz=0.1, rau=0.7)
    material('ms_pos_r', '#ff5040', leuchtet=2.0)
    material('ms_pos_g', '#50ff90', leuchtet=2.0)
    flotte()
    boden(); schlagbaum(); wald(); laternen(); ufer(); pier(); boot(); steg(); tiere(); ferne(); hubschrauber(); himmel()
    w.sonne((0.35, -0.78, -0.5), 1.3, (0.62, 0.74, 1.0))


def flach(wort, mat, x1, z1, x2, z2, y=0.006, h=0.004):
    with ding(wort, frei=True, plus=0.0):
        kiste(mat, x1, y, z1, x2, y + h, z2, r=0)


def boden():
    kpp.kacheln('kp_schnee', -2, -12.6, 4.7, 0, 0.0, n=2.0); kpp.kacheln('kp_schnee', 7.3, -12.6, 14, 0, 0.0, n=2.0)
    with ding('tropinka', frei=True, plus=0.001):
        kpp.kacheln('kp_weg', 4.7, -12.6, 7.3, 0, 0.004)
    kpp.kacheln('kp_schnee', -2, 0, 14, 4, -0.015, n=3.0)
    kpp.kacheln('pr_wasser', -6, -30, 18, -12.6, -0.45, n=3.0)
    for i in range(16):                                                            # Stiefelspuren, abwechselnd links und rechts
        x, z = 5.55 + (0.28 if i % 2 else 0), -1.3 - i * 0.7
        flach('sledy', 'kp_fern', x - 0.07, z - 0.17, x + 0.07, z + 0.17, y=0.009)
    for i in range(20):                                                            # Pfotenspuren des Katers
        x, z = 6.55 + (0.12 if i % 2 else 0), -2.0 - i * 0.52
        with ding('lapki', frei=True, plus=0.0):
            zylinder('dunkel', 0.035, 0.003, x, 0.009, z, 8)
            for dx, dz in ((-0.05, -0.05), (0, -0.07), (0.05, -0.05)):
                zylinder('dunkel', 0.016, 0.003, x + dx, 0.009, z + dz, 6)


def schlagbaum():
    x, z = 8.3, -0.25                                                              # offen: der Balken steht senkrecht
    with ding('shlagbaum', von=(6.0, -2.0)):
        kiste('dunkel', x - 0.15, 0, z - 0.16, x + 0.15, 1.05, z + 0.16, r=0.03)
    for i in range(9):
        with ding('shlagbaum', von=(6.0, -2.0), frei=True, plus=0.0):
            kiste('kp_rot' if i % 2 == 0 else 'weiss', x - 0.05, 1.05 + i * 0.3, z - 0.045, x + 0.05, 1.35 + i * 0.3, z + 0.045, r=0.006)


def wald():
    for x, z, h in ((1.6, -1.8, 2.6), (10.3, -2.6, 3.0), (1.2, -4.8, 3.2), (10.8, -5.4, 2.4), (1.8, -7.8, 2.2), (10.2, -8.6, 3.3), (0.6, -10.4, 2.8), (11.4, -11.0, 2.6)):
        kpp.tanne(x, z, h)
    for x, z, h in ((-1.5, -2.0, 3.4), (-1.6, -7.0, 3.8), (13.5, -4.0, 3.6), (13.6, -9.0, 3.2), (-1.2, 1.5, 3.0), (13.2, 1.8, 2.8), (3.0, 2.2, 2.4), (9.5, 2.4, 2.9)):
        with ding('les', frei=True, plus=0.0):
            for i in range(4):
                y, r = h * (0.1 + i * 0.2), h * 0.28 * (1 - i / 4.6)
                dreh('kp_tanne', [(r, 0), (0.01, h * 0.32)], x, y, z, 9, offen=True)
    for x, z, rx, ry, rz in ((2.4, -0.9, 0.7, 0.35, 0.6), (9.8, -1.2, 0.8, 0.4, 0.9), (2.3, -3.4, 0.7, 0.45, 1.0), (9.6, -4.2, 0.8, 0.5, 1.0),
                             (2.2, -6.2, 0.7, 0.4, 0.8), (9.7, -7.2, 0.75, 0.42, 0.8), (1.3, -9.0, 0.8, 0.5, 0.9), (10.6, -10.0, 0.8, 0.45, 0.8)):
        with ding('sugrob', frei=True, plus=0.0):
            kpp.haufen(x, 0, z, rx, ry, rz)


def laternen():
    for x, z, s in ((3.4, -2.6, 1), (8.6, -6.6, -1), (3.4, -10.2, 1), (4.45, -15.4, 1), (8.85, -19.0, -1)):
        with ding('fonar', von=(6.0, z + 1.8), frei=True):
            rohr('dunkel', [(x, -0.4, z), (x, 2.75, z), (x + 0.3 * s, 2.9, z)], 0.05, seg=8, rund=0.15)
            xa = x + 0.34 * s
            dreh('dunkel', [(0.14, 0), (0.05, 0.11), (0, 0.13)], xa, 2.8, z, 12)
            kugel('kp_licht', 0.085, xa, 2.79, z, sy=0.7, seg=12, ringe=8)
        w.flaechenlicht(x + 0.34 * s, 2.65, z, 0.25, 0.25, (0, -1, 0), 55, (1.0, 0.8, 0.52))


def ufer():
    for i in range(13):                                                            # Ufersteine beiderseits des Piers
        x = -0.6 + i * 0.4 if i < 12 else 4.2
        for xx in (x, 7.8 + i * 0.4):
            with ding('bereg', frei=True, plus=0.0):
                kpp.haufen(xx, -0.3, -12.75 + ZUF.uniform(-0.1, 0.1), 0.3, 0.3 + ZUF.random() * 0.12, 0.25, 'h_grau', 1)
    for x, z, r in ((2.0, -11.8, 0.42), (2.7, -12.2, 0.3), (10.6, -12.0, 0.38)):
        with ding('kamen', von=(4.2, -10.8), plus=0.0):
            kpp.haufen(x, 0, z, r, r * 0.9, r * 0.8, 'h_grau', 2)
        with ding('kamen', frei=True, plus=0.0):
            kpp.haufen(x, r * 0.6, z, r * 0.6, r * 0.35, r * 0.5)
    pfahl('pirs', 7.85, -12.2, 0.95, 0.36, 1.25, 'tablichka', (6.4, -10.6))
    pfahl('pfeil', 3.95, -5.6, 0.85, 0.36, 1.1, 'ukazatel', (5.4, -4.2))
    with ding('skameika', von=(7.2, -10.0)):
        kiste('h_holz', 8.7, 0.4, -10.9, 9.2, 0.46, -9.5, r=0.012)
        for z in (-10.75, -9.65):
            kiste('h_holz_dunkel', 8.75, 0, z - 0.05, 9.15, 0.4, z + 0.05, r=0.008)
    with ding('lopata', von=(7.4, -8.6), frei=True):
        rohr('h_holz', [(9.3, 0.35, -9.2), (9.5, 1.25, -9.2)], 0.022, seg=8)
        kiste('stahl', 9.15, 0.0, -9.36, 9.4, 0.36, -9.04, r=0.02)
    with ding('yashchik', von=(7.6, -11.2)):
        kiste('h_brett', 9.3, 0, -12.1, 10.0, 0.6, -11.4, r=0.02); kiste('h_brett', 9.42, 0.6, -12.0, 9.9, 1.0, -11.55, r=0.02)
    with ding('set', von=(7.8, -10.8), frei=True, plus=0.004):                       # Fischernetz, über die Kisten gehängt
        for i in range(8):
            x = 9.32 + i * 0.095
            rohr('h_leder', [(x, 0.615, -12.05), (x, 0.615, -11.39), (x + 0.02, 0.12, -11.37)], 0.007, seg=4, rund=0.02)
        for y in (0.2, 0.34, 0.48):
            rohr('h_leder', [(9.31, y, -11.375), (10.0, y - 0.03, -11.37)], 0.007, seg=4)
    with ding('bochka', von=(4.2, -10.2)):
        dreh('h_leder', [(0.0, 0.01), (0.26, 0), (0.3, 0.33), (0.26, 0.66), (0.0, 0.66)], 2.6, 0, -10.6, 18)
        for y in (0.14, 0.5):
            dreh('dunkel', [(0.29, 0), (0.29, 0.035)], 2.6, y, -10.6, 18, offen=True)
    with ding('yakor', von=(4.6, -10.6)):                                          # großer Anker, an einen Stein gelehnt
        x, z = 3.4, -12.0
        rohr('pr_rumpf', [(x, 0.1, z), (x, 1.15, z)], 0.055, seg=10)
        rohr('pr_rumpf', [(x - 0.3, 0.95, z), (x + 0.3, 0.95, z)], 0.035, seg=8)
        rohr('pr_rumpf', [(x - 0.5, 0.48, z), (x - 0.3, 0.14, z), (x, 0.07, z), (x + 0.3, 0.14, z), (x + 0.5, 0.48, z)], 0.055, seg=10, rund=0.2)
        for s in (-1, 1):
            dreh('pr_rumpf', [(0.1, 0), (0.001, 0.18)], x + s * 0.5, 0.45, z, 8)
        dreh('pr_rumpf', [(0.08, -0.02), (0.1, 0), (0.08, 0.02)], x, 1.22, z, 14, offen=True)


def pfahl(feld, x, z, b, h, y, wort, von):
    with ding(wort, von=von, frei=True):
        rohr('stahl', [(x, 0, z), (x, y, z)], 0.035, seg=8)
        kiste('dunkel', x - b / 2 - 0.02, y, z - 0.025, x + b / 2 + 0.02, y + h + 0.04, z + 0.005, r=0.008)
        bild(feld, (x - b / 2, y + 0.02, z + 0.008), (x + b / 2, y + 0.02, z + 0.008), (x + b / 2, y + h + 0.02, z + 0.008), (x - b / 2, y + h + 0.02, z + 0.008))


def bohlen(wort, x1, z1, x2, z2, y=-0.005):
    n = max(1, round((z2 - z1) / 0.34))
    for i in range(n):
        with ding(wort, frei=True, plus=0.0):
            kiste('h_brett' if i % 3 else 'h_holz', x1, y - 0.06, z1 + (z2 - z1) * i / n + 0.008, x2, y + 0.012, z1 + (z2 - z1) * (i + 1) / n - 0.008, r=0.008)


def pfosten(x, z, wort='perila', h=0.9):
    with ding(wort, von=(6.0, z + 1.2), plus=0.004):
        rohr('h_holz_dunkel', [(x, -0.45, z), (x, h, z)], 0.055, seg=8)


def pier():
    bohlen('prichal', 4.4, -18.4, 7.6, -12.5)
    bohlen('prichal', 3.0, -20.6, 9.0, -18.4)
    for x, z in ((4.45, -13.2), (7.55, -13.2), (4.45, -15.9), (7.55, -15.9), (4.45, -18.3), (7.55, -18.3), (3.05, -20.55), (8.95, -20.55), (3.05, -18.45), (8.95, -18.45)):
        with ding('svaya', frei=True, plus=0.004):
            zylinder('h_rinde', 0.13, 0.65, x, -0.6, z, 10)
    for x in (4.5, 7.5):
        for z in (-13.4, -14.8, -16.2, -17.6):
            pfosten(x, z)
        with ding('perila', frei=True, plus=0.0):
            rohr('h_leder', [(x, 0.85, -13.4), (x, 0.74, -14.1), (x, 0.85, -14.8), (x, 0.74, -15.5), (x, 0.85, -16.2), (x, 0.74, -16.9), (x, 0.85, -17.6)], 0.018, seg=6, rund=0.2)
    pfosten(7.95, -16.9, 'perila', 1.3)
    with ding('krug', von=(6.0, -16.0), frei=True, plus=0.004):                      # Rettungsring am Pfosten
        for i in range(16):
            a1, a2 = i * math.pi / 8, (i + 1) * math.pi / 8
            rohr('kp_rot' if (i // 2) % 2 == 0 else 'weiss', [(7.78 - 0.02, 1.05 + 0.27 * math.sin(a1), -16.9 + 0.27 * math.cos(a1)), (7.76, 1.05 + 0.27 * math.sin(a2), -16.9 + 0.27 * math.cos(a2))], 0.07, seg=8)
    for x in (3.45, 8.55):
        with ding('knekht', von=(x + (1.3 if x < 6 else -1.3), -19.2), plus=0.004):
            zylinder('pr_rumpf', 0.1, 0.34, x, 0, -20.25, 12)
            zylinder('pr_rumpf', 0.16, 0.07, x, 0.34, -20.25, 14, fase=0.02)
        with ding('kanat', frei=True, plus=0.0):
            x2 = 2.4 if x < 6 else 9.9
            rohr('h_leder', [(x, 0.25, -20.25), ((x + x2) / 2, -0.12, -21.6), (x2, 0.06, -22.95)], 0.032, seg=8, rund=0.5)
    with ding('kanat', von=(4.6, -18.8), frei=True):                                 # aufgeschossene Leine
        for i, r in enumerate((0.3, 0.23, 0.16)):
            dreh('h_leder', [(r - 0.03, 0.02), (r, 0.055), (r + 0.03, 0.02)], 3.6, 0.012 + i * 0.012, -19.2, 20, offen=True)
    with ding('vedro', von=(7.0, -18.8)):
        dreh('stahl', [(0.0, 0.01), (0.13, 0), (0.17, 0.3), (0.155, 0.3), (0.12, 0.03)], 8.2, 0, -19.6, 16)
    for dx, dz, a in ((-0.05, 0.02, 0.5), (0.05, -0.03, -0.7)):
        with ding('ryba', von=(7.0, -18.8), frei=True, plus=0.01):
            rohr('chrom', [(8.2 + dx, 0.24, -19.6 + dz), (8.2 + dx + 0.1 * math.sin(a), 0.42, -19.6 + dz)], 0.032, seg=8)
            dreh('chrom', [(0.001, 0), (0.05, 0.08)], 8.2 + dx + 0.1 * math.sin(a), 0.4, -19.6 + dz, 6)


def boot():
    """U-Boot quer vor dem Pier: Rumpf, Deck, Turm (östlich), offene Luke am Ende des Stegs."""
    xm, ym, zm = 6.0, -1.72, -24.3
    with ding('lodka', frei=True, plus=0.0):
        with gruppe((xm, ym, zm), 90, 'z'):
            w.dreh('pr_rumpf', [(0.0, -8.0), (0.55, -7.5), (1.25, -6.2), (1.65, -4.0), (1.68, 4.0), (1.3, 6.2), (0.6, 7.6), (0.0, 8.0)], xm, ym, zm, 26)
    for x1, x2 in ((0.5, 5.25), (6.75, 11.6)):                                      # Bordwand, die über das Deck ragt
        with ding('lodka', frei=True, plus=0.0):
            kiste('pr_rumpf', x1, -0.42, -22.595, x2, 0.16, -22.38, r=0.07, seg=2)
    for x, s in ((0.5, -1), (11.6, 1)):                                            # Bug und Heck
        with ding('lodka', frei=True, plus=0.0):
            kugel('pr_rumpf', 0.75, x + 0.3 * s, -0.3, zm + 0.3, sy=0.85, seg=18, ringe=10)
    with ding('lodka', frei=True, plus=0.0):
        kiste('kp_rot', 1.0, -0.47, zm + 1.07, 11.0, -0.39, zm + 1.16, r=0)           # Wasserlinie
    for i in range(12):
        with ding('paluba', frei=True, plus=0.0):
            x = 0.8 + i * 0.88
            kiste('pr_turm', x + 0.01, -0.09, -25.3, x + 0.87, 0.006, -22.6, r=0.01)
    for x in (2.2, 3.4, 4.2, 9.9):
        with ding('perila', frei=True, plus=0.004):
            rohr('stahl', [(x, 0, -25.15), (x, 0.8, -25.15)], 0.022, seg=8)
    with ding('perila', frei=True, plus=0.0):
        rohr('stahl', [(2.2, 0.78, -25.15), (4.2, 0.78, -25.15), (7.0, 0.78, -25.25)], 0.012, seg=6)
    # Turm
    with ding('rubka', von=(6.6, -22.9)):
        kiste('pr_turm', 7.5, 0, -25.0, 9.7, 1.65, -23.6, r=0.45, seg=4)
    with ding('rubka', von=(6.6, -22.9), frei=True):
        kiste('pr_turm', 7.75, 1.6, -24.9, 9.45, 2.35, -23.75, r=0.3, seg=3)
    with ding('nomer', von=(7.0, -22.9), frei=True, plus=0.004):
        bild('nomer', (8.2, 0.85, -23.585), (9.0, 0.85, -23.585), (9.0, 1.35, -23.585), (8.2, 1.35, -23.585))
    with ding('lampochka', frei=True, plus=0.008):
        kugel('kp_licht', 0.09, 8.6, 1.95, -23.72, seg=12, ringe=8)
    w.flaechenlicht(8.6, 1.95, -23.6, 0.3, 0.3, (0, -0.4, 1), 26, (1.0, 0.82, 0.55))
    with ding('periskop', frei=True, plus=0.008):
        rohr('stahl', [(8.3, 2.3, -24.3), (8.3, 3.3, -24.3), (8.12, 3.34, -24.3)], 0.05, seg=10, rund=0.06)
        kugel('kp_scheibe', 0.035, 8.09, 3.34, -24.28, seg=8, ringe=6)
    with ding('antenna', frei=True, plus=0.008):
        rohr('dunkel', [(9.1, 2.3, -24.4), (9.1, 3.9, -24.4)], 0.018, seg=6)
        rohr('dunkel', [(8.92, 3.55, -24.4), (9.28, 3.55, -24.4)], 0.012, seg=5)
    with ding('flag', frei=True, plus=0.004):
        rohr('stahl', [(9.5, 2.3, -24.0), (9.5, 3.0, -24.0)], 0.014, seg=6)
        bild('flag', (9.52, 2.66, -24.0), (9.98, 2.66, -24.0), (9.98, 2.98, -24.0), (9.52, 2.98, -24.0))
    with ding('lestnitsa', von=(6.4, -23.2), frei=True, plus=0.004):
        for x in (7.44, 7.45):
            for z in (-24.5, -24.15):
                rohr('stahl', [(x, 0.0, z), (x, 1.7, z)], 0.018, seg=6)
        for i in range(6):
            rohr('stahl', [(7.44, 0.22 + i * 0.27, -24.5), (7.44, 0.22 + i * 0.27, -24.15)], 0.016, seg=6)
    # Luke: Ring, dunkle Öffnung mit warmem Licht, aufgeklappter Deckel
    x, z = 5.6, -24.0
    with ding('lyuk', von=(6.0, -22.6)):
        dreh('stahl', [(0.5, 0.0), (0.52, 0.26), (0.47, 0.3), (0.4, 0.26), (0.4, 0.0)], x, 0, z, 24)
    with ding('svet', von=(6.0, -22.8), frei=True, plus=0.0):
        zylinder('kp_scheibe', 0.39, 0.01, x, 0.02, z, 24)
        for dz in (-0.12, 0.12):
            rohr('dunkel', [(x - 0.3, 0.1, z + dz), (x + 0.3, 0.1, z + dz)], 0.018, seg=6)
    w.flaechenlicht(x, 0.4, z, 0.5, 0.5, (0, 1, 0), 30, (1.0, 0.78, 0.46))
    with ding('kryshka', von=(6.0, -22.8), frei=True, plus=0.004):
        with gruppe((x, 0.62, z - 0.62), 82, 'x'):
            w.dreh('pr_turm', [(0.0, -0.05), (0.46, -0.04), (0.5, 0.03), (0.0, 0.08)], x, 0.62, z - 0.62, 22)
            w.dreh('stahl', [(0.3, 0.085), (0.34, 0.11), (0.38, 0.085)], x, 0.62, z - 0.62, 22, offen=True)
        rohr('stahl', [(x - 0.15, 0.0, z - 0.6), (x - 0.15, 0.25, z - 0.6), (x + 0.15, 0.25, z - 0.6), (x + 0.15, 0.0, z - 0.6)], 0.035, seg=8)


def steg():
    bohlen('trap', 5.3, -22.7, 6.7, -20.55, y=0.006)
    for x in (5.32, 6.68):
        for z in (-20.7, -22.5):
            with ding('trap', von=(6.0, -19.6), plus=0.004):
                rohr('stahl', [(x, 0, z), (x, 0.9, z)], 0.025, seg=8)
        with ding('trap', frei=True, plus=0.0):
            rohr('h_leder', [(x, 0.88, -20.7), (x, 0.72, -21.6), (x, 0.88, -22.5)], 0.018, seg=6, rund=0.4)
    pfahl('parol', 7.35, -20.45, 0.62, 0.4, 1.0, 'tablichka', (6.0, -19.2))


def tiere():
    x, z = 7.3, -19.35                                                             # Kater Mitschman am Fischeimer
    with ding('kot', von=(6.0, -18.6), frei=True):
        kugel('h_fell', 0.13, x, 0.14, z, sy=1.05, seg=14, ringe=9)
        kugel('h_fell', 0.1, x - 0.02, 0.27, z + 0.03, sy=1.1, seg=12, ringe=8)
        kopf = (x - 0.04, 0.44, z + 0.07)
        kugel('h_fell', 0.085, *kopf, seg=14, ringe=9)
        for d in (-0.05, 0.05):
            dreh('h_fell', [(0.03, 0), (0.001, 0.065)], kopf[0] + d, kopf[1] + 0.055, kopf[2], 8)
        for d in (-0.03, 0.03):
            kugel('h_gruen', 0.016, kopf[0] + d, kopf[1] + 0.012, kopf[2] + 0.076, seg=8, ringe=6)
        kugel('weiss', 0.033, kopf[0], kopf[1] - 0.03, kopf[2] + 0.065, sy=0.6, seg=10, ringe=6)
        rohr('h_fell', [(x, 0.05, z - 0.1), (x + 0.2, 0.04, z - 0.02), (x + 0.15, 0.035, z + 0.14)], 0.028, seg=8, rund=0.09)
        for d in (-0.05, 0.05):
            rohr('h_fell', [(x - 0.03 + d, 0.24, z + 0.07), (x - 0.04 + d, 0.03, z + 0.13)], 0.028, seg=8)
    x, z = 8.95, -18.45                                                            # Möwe auf dem Pfahl
    with ding('chaika', von=(7.4, -18.6), frei=True, plus=0.01):
        kugel('weiss', 0.13, x, 0.2, z, sy=0.8, seg=12, ringe=8)
        kugel('weiss', 0.07, x - 0.1, 0.33, z, seg=10, ringe=7)
        rohr('h_senf', [(x - 0.16, 0.33, z), (x - 0.24, 0.31, z)], 0.015, seg=6)
        rohr('h_grau', [(x + 0.04, 0.24, z + 0.09), (x + 0.24, 0.2, z + 0.03)], 0.04, seg=8)
        for d in (-0.04, 0.04):
            rohr('h_senf', [(x + d, 0.05, z), (x + d, 0.13, z)], 0.01, seg=5)


def ferne():
    for x, z, r in ((1.0, -16.0, 0.6), (10.6, -17.5, 0.8), (1.8, -19.8, 0.45), (10.0, -21.6, 0.5), (0.2, -14.2, 0.4), (12.2, -14.0, 0.55)):
        with ding('led', frei=True, plus=0.0):
            zylinder('pr_eis', r, 0.52, x, -0.46, z, 7, fase=0.03)
            zylinder('pr_eis', r * 0.45, 0.14, x + r * 0.2, 0.05, z - r * 0.1, 6, fase=0.03)
    with ding('shlyupka', frei=True, plus=0.0):
        kiste('h_holz', 9.6, -0.45, -15.9, 11.4, 0.2, -15.0, r=0.22, seg=3)
        kiste('dunkel', 9.75, 0.18, -15.75, 11.25, 0.21, -15.15, r=0.05)
        for x in (10.1, 10.8):
            kiste('h_holz_dunkel', x, 0.19, -15.8, x + 0.18, 0.25, -15.1, r=0.01)
    for x, rx, h in ((-3.0, 4.5, 3.6), (6.0, 4.0, 3.0), (15.5, 4.0, 3.4)):
        with ding('gora', frei=True, plus=0.0):
            kpp.haufen(x, -0.6, -34.5, rx, h, 0.6, 'kp_fern', 3)
    for x, br, hh in ((8.7, 1.0, 3.1), (9.9, 1.1, 2.5), (-6.4, 0.9, 1.4)):
        with ding('doma', frei=True, plus=0.0):
            kiste('dunkel', x, -0.45, -33.85, x + br, hh, -33.3, r=0.01)
            for a in range(int(br / 0.3)):
                for b in range(int(hh / 0.32)):
                    if ZUF.random() < 0.6:
                        kiste('kp_scheibe', x + 0.08 + a * 0.3, 0.12 + b * 0.32, -33.3, x + 0.22 + a * 0.3, 0.29 + b * 0.32, -33.29, r=0)
    with ding('mayak', frei=True, plus=0.0):
        dreh('weiss', [(0.4, 0), (0.25, 3.4), (0.33, 3.5)], 14.0, -0.45, -29.5, 14)
        dreh('kp_rot', [(0.34, 1.4), (0.3, 2.1)], 14.0, -0.45, -29.5, 14, offen=True)
        kugel('kp_licht', 0.22, 14.0, 3.25, -29.5, seg=10, ringe=7)
        dreh('dunkel', [(0.32, 0), (0.02, 0.28)], 14.0, 3.45, -29.5, 12)


def prisma(mat, umriss, y1, y2, r=0.05):
    """Umriss [(x, z) …] von oben, senkrecht ausgezogen (Schiffsrümpfe und Decks)."""
    bm = bmesh.new()
    f = bm.faces.new([bm.verts.new((x, y1, z)) for x, z in umriss])
    res = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, verts=[v for v in res['geom'] if isinstance(v, bmesh.types.BMVert)], vec=(0, y2 - y1, 0))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if r:
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=r, segments=1, profile=0.5, affect='EDGES', clamp_overlap=True)
    return w.fertig(bm, mat, scharf=50)


class Schiff:
    """Lokale Maße: u vom Heck (0) zum Bug (l), v quer (positiv = dem Spieler zugewandt), y Höhe."""
    def __init__(s, wort, x, z, l, b, richtung):
        s.wort, s.x, s.z, s.l, s.b, s.richtung = wort, x, z, l, b, richtung        # richtung: 'w' Bug nach Westen (liegt quer), 'so' / 'sw' Bug nach Süden

    def p(s, u, v):
        if s.richtung == 'w':
            return (s.x + s.l / 2 - u, s.z + v)
        return (s.x + (v if s.richtung == 'so' else -v), s.z - s.l / 2 + u)

    def kasten(s, mat, u1, v1, y1, u2, v2, y2, r=0.03):
        (xa, za), (xb, zb) = s.p(u1, v1), s.p(u2, v2)
        kiste(mat, min(xa, xb), y1, min(za, zb), max(xa, xb), y2, max(za, zb), r=r)

    def stab(s, mat, punkte, r, seg=6):
        rohr(mat, [(s.p(u, v)[0], y, s.p(u, v)[1]) for u, y, v in punkte], r, seg=seg)

    def teil(s):
        """Jedes Bauteil einzeln: sonst wäre das ganze Schiff ein Klickquader, hinter dem Geschütz und Mast verschwinden."""
        return ding(s.wort, frei=True, plus=0.0)

    def rumpf(s, mat, y1, y2, breite=1.0, bug=0.26):
        b, l = s.b * breite, s.l
        prisma(mat, [s.p(u, v) for u, v in ((0, -b * 0.8), (0, b * 0.8), (l * 0.12, b), (l * (1 - bug), b), (l, 0), (l * (1 - bug), -b), (l * 0.12, -b))], y1, y2, r=0.04)

    def fenster(s, u1, u2, y, v, n, hoch=0.12, breit=0.13):
        for i in range(n):
            u = u1 + (u2 - u1) * (i + 0.5) / n
            s.kasten('kp_scheibe', u - breit / 2, v - 0.01, y, u + breit / 2, v + 0.015, y + hoch, r=0)


def bullaugen(s, u1, u2, y, n):
    with ding('illyuminator', frei=True, plus=0.05):
        for i in range(n):
            u = u1 + (u2 - u1) * i / max(1, n - 1)
            x, z = s.p(u, s.b + 0.005)
            if s.richtung == 'w':
                with gruppe((x, y, z), 90, 'x'):
                    zylinder('kp_scheibe', 0.07, 0.02, x, y, z, 8)
            else:
                with gruppe((x, y, z), 90, 'z'):
                    zylinder('kp_scheibe', 0.07, 0.02, x, y - 0.01, z, 8)


def eiszapfen(s, u1, u2, y, v, n=14):
    with ding('sosulka', frei=True, plus=0.04):
        for i in range(n):
            x, z = s.p(u1 + (u2 - u1) * (i + ZUF.random() * 0.6) / n, v)
            lang = 0.09 + ZUF.random() * 0.17
            dreh('pr_eis', [(0.001, -lang), (0.028, 0.0)], x, y, z, 5)


def mast(s, u, y0, hoch, wort_flag=True):
    with ding('machta', frei=True, plus=0.08):
        s.stab('dunkel', [(u, y0, 0), (u, y0 + hoch, 0)], 0.05)
        s.stab('dunkel', [(u - 0.55, y0 + hoch * 0.68, 0), (u + 0.55, y0 + hoch * 0.68, 0)], 0.025, seg=5)
        s.stab('stahl', [(u - 1.2, y0, 0), (u, y0 + hoch * 0.92, 0), (u + 1.2, y0, 0)], 0.008, seg=4)
    with ding('lampochka', frei=True, plus=0.02):
        x, z = s.p(u, 0)
        kugel('ms_pos_r', 0.06, x, y0 + hoch + 0.04, z, seg=8, ringe=6)
    if wort_flag:
        with ding('flag', frei=True, plus=0.05):
            x, z = s.p(u - 0.55, 0)
            y = y0 + hoch * 0.68 - 0.3
            bild('wimpel', (x - 0.02, y, z), (x + 0.36, y, z), (x + 0.36, y + 0.24, z), (x - 0.02, y + 0.24, z))


def radar(s, u, y, r=0.42):
    with ding('radar', frei=True, plus=0.08):
        s.stab('stahl', [(u, y - 0.25, 0), (u, y, 0)], 0.06)
        x, z = s.p(u, 0.06)
        with gruppe((x, y + r * 0.6, z), 62, 'x'):
            dreh('weiss', [(0.001, 0.0), (r * 0.7, 0.05), (r, 0.16)], x, y + r * 0.6, z, 14, offen=True)


def geschuetz(s, u, y, nach=1):
    with ding('pushka', frei=True, plus=0.1):
        s.kasten('ms_grau', u - 0.42, -0.36, y, u + 0.42, 0.36, y + 0.42, r=0.14)
        s.stab('dunkel', [(u + 0.3 * nach, y + 0.27, 0), (u + 1.35 * nach, y + 0.42, 0)], 0.06, seg=8)


def rettungsboot(s, u, y, v):
    with ding('shlyupka', frei=True, plus=0.08):
        s.kasten('ms_orange', u - 0.45, v - 0.16, y, u + 0.45, v + 0.16, y + 0.27, r=0.12)
        s.stab('stahl', [(u - 0.3, y - 0.12, v - 0.1), (u - 0.3, y + 0.34, v), (u + 0.3, y + 0.34, v), (u + 0.3, y - 0.12, v - 0.1)], 0.018, seg=4)


def name_am_bug(s, wort, feld, u, y, breite):
    with ding(wort, frei=True, plus=0.0):
        v = s.b * 1.04 + 0.025                                             # vor der Bordwand, sonst flimmert die Schrift weg
        (xa, za), (xb, zb) = s.p(u - breite / 2, v), s.p(u + breite / 2, v)
        if s.richtung == 'w':
            x1, x2 = min(xa, xb), max(xa, xb)
            bild(feld, (x1, y, za), (x2, y, za), (x2, y + 0.3, za), (x1, y + 0.3, za))
        elif s.richtung == 'so':                                                    # Ostseite: vom Betrachter aus liegt rechts Norden
            z1, z2 = min(za, zb), max(za, zb)
            bild(feld, (xa, y, z2), (xa, y, z1), (xa, y + 0.3, z1), (xa, y + 0.3, z2))
        else:                                                                       # Westseite: rechts liegt Süden
            z1, z2 = min(za, zb), max(za, zb)
            bild(feld, (xa, y, z1), (xa, y, z2), (xa, y + 0.3, z2), (xa, y + 0.3, z1))


def flotte():
    # Kreuzer: groß und grau, quer hinter dem U-Boot
    s = Schiff('kreyser', 1.0, -31.2, 14.0, 0.95, 'w')
    with s.teil():
        s.rumpf('ms_grau', -0.1, 1.0, 1.02)
    with s.teil():
        s.rumpf('dunkel', -0.45, -0.1)
    with s.teil():
        s.kasten('ms_hell', 3.2, -0.7, 1.0, 9.8, 0.7, 1.75, r=0.05)
    with s.teil():
        s.kasten('ms_grau', 5.6, -0.55, 1.75, 8.8, 0.55, 2.5, r=0.05)
    with s.teil():
        s.kasten('ms_hell', 6.6, -0.45, 2.5, 8.2, 0.45, 3.05, r=0.08)
    with s.teil():
        s.kasten('ms_grau', 4.0, -0.3, 1.75, 5.0, 0.3, 2.9, r=0.18)
    with s.teil():
        s.kasten('dunkel', 3.98, -0.32, 2.9, 5.02, 0.32, 3.08, r=0.05)
    with s.teil():
        s.kasten('kp_schnee', 6.65, -0.47, 3.05, 8.15, 0.47, 3.11, r=0.02)
    with s.teil():
        s.kasten('kp_schnee', 3.3, -0.72, 1.75, 5.4, 0.72, 1.8, r=0.02)
    with s.teil():
        s.fenster(6.7, 8.1, 2.72, 0.45, 6)
    with s.teil():
        s.fenster(5.8, 8.6, 2.05, 0.55, 9)
    with s.teil():
        s.fenster(3.5, 9.5, 1.3, 0.7, 14)
    bullaugen(s, 1.6, 10.6, 0.5, 14)
    name_am_bug(s, 'kreyser', 'n_kreyser', 9.3, 0.55, 1.9)
    geschuetz(s, 11.2, 1.0, 1); geschuetz(s, 1.8, 1.0, -1)
    mast(s, 7.4, 3.05, 2.3); radar(s, 6.0, 2.85); rettungsboot(s, 3.6, 1.86, 0.55)
    eiszapfen(s, 1.8, 8.1, 0.98, 1.0, 24)
    # Eisbrecher: rot und weiß, rechts hinter dem Turm
    s = Schiff('ledokol', 16.0, -27.4, 5.4, 0.8, 'w')
    with s.teil():
        s.rumpf('kp_rot', -0.05, 0.85, 1.04, 0.18)
    with s.teil():
        s.rumpf('dunkel', -0.45, -0.05, 1.0, 0.18)
    with s.teil():
        s.kasten('weiss', 0.7, -0.62, 0.85, 3.6, 0.62, 1.55, r=0.07)
    with s.teil():
        s.kasten('weiss', 1.7, -0.52, 1.55, 3.3, 0.52, 2.15, r=0.1)
    with s.teil():
        s.kasten('ms_orange', 0.95, -0.28, 1.55, 1.5, 0.28, 2.6, r=0.14)
    with s.teil():
        s.kasten('dunkel', 0.93, -0.3, 2.6, 1.52, 0.3, 2.74, r=0.04)
    with s.teil():
        s.kasten('kp_schnee', 1.75, -0.54, 2.15, 3.25, 0.54, 2.21, r=0.02)
    with s.teil():
        s.fenster(1.8, 3.2, 1.78, 0.52, 6, 0.2, 0.17)
    with s.teil():
        s.fenster(0.9, 3.4, 1.1, 0.62, 7)
    bullaugen(s, 0.7, 3.8, 0.45, 6)
    name_am_bug(s, 'ledokol', 'n_ledokol', 3.5, 0.08, 1.5)
    mast(s, 2.9, 2.15, 1.4, False); rettungsboot(s, 0.8, 1.66, 0.55); eiszapfen(s, 0.5, 4.2, 0.83, 0.86, 16)
    # Korvette: hell, eigener Liegeplatz östlich vom Pier
    s = Schiff('korvet', 14.3, -16.8, 8.6, 0.95, 'sw')
    with s.teil():
        s.rumpf('ms_hell', -0.12, 0.72, 1.03, 0.32)
    with s.teil():
        s.rumpf('dunkel', -0.45, -0.12, 1.0, 0.32)
    with s.teil():
        s.kasten('ms_grau', 1.4, -0.68, 0.72, 5.4, 0.68, 1.42, r=0.14)
    with s.teil():
        s.kasten('ms_hell', 3.3, -0.55, 1.42, 4.9, 0.55, 2.02, r=0.16)
    with s.teil():
        s.kasten('ms_grau', 1.9, -0.3, 1.42, 2.6, 0.3, 2.1, r=0.14)
    with s.teil():
        s.kasten('kp_schnee', 3.4, -0.5, 2.02, 4.8, 0.5, 2.08, r=0.02)
    with s.teil():
        s.kasten('kp_schnee', 6.1, -0.45, 0.72, 6.9, 0.45, 0.76, r=0.02)
    with s.teil():
        s.fenster(3.45, 4.75, 1.66, 0.55, 5, 0.18, 0.18)
    with s.teil():
        s.fenster(1.7, 5.2, 0.98, 0.68, 8)
    bullaugen(s, 1.0, 5.6, 0.34, 8)
    name_am_bug(s, 'korvet', 'n_korvet', 5.0, 0.36, 1.5)
    geschuetz(s, 6.3, 0.72, 1); mast(s, 3.9, 2.02, 1.9); radar(s, 2.6, 2.35, 0.3); rettungsboot(s, 0.8, 0.84, 0.45); eiszapfen(s, 0.6, 4.1, 0.7, 0.99, 16)
    # Wachboot: klein, türkis, westlich vom Pier und ganz nah
    s = Schiff('storozhevik', -0.4, -16.6, 5.8, 0.8, 'so')
    with s.teil():
        s.rumpf('ms_gruen', -0.15, 0.48, 1.04, 0.34)
    with s.teil():
        s.rumpf('dunkel', -0.45, -0.15, 1.0, 0.34)
    with s.teil():
        s.kasten('weiss', 1.3, -0.52, 0.48, 3.2, 0.52, 1.18, r=0.16)
    with s.teil():
        s.kasten('ms_gruen', 1.5, -0.45, 1.18, 2.7, 0.45, 1.34, r=0.06)
    with s.teil():
        s.kasten('kp_schnee', 1.55, -0.43, 1.34, 2.65, 0.43, 1.39, r=0.02)
    with s.teil():
        s.fenster(1.5, 3.0, 0.78, 0.52, 4, 0.22, 0.22)
    bullaugen(s, 0.8, 3.6, 0.2, 4)
    name_am_bug(s, 'storozhevik', 'n_kater', 2.9, 0.1, 1.3)
    geschuetz(s, 4.0, 0.48, 1); mast(s, 2.0, 1.34, 1.2); rettungsboot(s, 0.65, 0.6, 0.3); eiszapfen(s, 0.4, 2.1, 0.46, 0.84, 8)
    for s2, u in ((Schiff('', 14.3, -16.8, 8.6, 0.95, 'sw'), 0), (Schiff('', -0.4, -16.6, 5.8, 0.8, 'so'), 0)):    # Positionslichter
        with ding('lampochka', frei=True, plus=0.02):
            for v, m in ((0.45, 'ms_pos_g'), (-0.45, 'ms_pos_r')):
                x, z = s2.p(s2.l * 0.72, v)
                kugel(m, 0.06, x, 0.86, z, seg=8, ringe=6)
    # Flugzeugträger: ferner Umriss am Horizont
    s = Schiff('avianosets', 11.8, -32.8, 5.4, 0.55, 'w')
    with s.teil():
        s.rumpf('ms_fern', -0.45, 1.15, 0.9, 0.2)
    with s.teil():
        s.kasten('dunkel', -0.1, -0.75, 1.15, 5.3, 0.75, 1.35, r=0.03)
    with s.teil():
        s.kasten('ms_fern', 1.3, -0.35, 1.35, 2.3, 0.1, 2.3, r=0.06)
    with s.teil():
        s.stab('dunkel', [(1.8, 2.3, -0.1), (1.8, 3.0, -0.1)], 0.04)
    with s.teil():
        s.fenster(1.35, 2.25, 1.95, 0.1, 4, 0.1, 0.1)
    with s.teil():
        s.fenster(0.3, 4.8, 1.23, 0.75, 12, 0.05, 0.08)
    for u in (3.0, 3.9):
        with s.teil():
            s.kasten('ms_grau', u - 0.3, 0.1, 1.35, u + 0.3, 0.2, 1.47, r=0.03)
        with s.teil():
            s.kasten('ms_grau', u - 0.06, -0.2, 1.38, u + 0.12, 0.5, 1.42, r=0.01)


def hubschrauber():
    """Fern über dem Fjord (man hört ihn auch, s. klang im Inhalt)."""
    x, y, z = 1.3, 4.3, -27.0
    with ding('vertolet', frei=True, plus=0.15):
        with gruppe((x, y, z), 90, 'z'):
            w.dreh('pr_turm', [(0.0, -0.95), (0.3, -0.8), (0.52, -0.3), (0.52, 0.35), (0.34, 0.75), (0.0, 0.92)], x, y, z, 16)
        kugel('kp_scheibe', 0.3, x + 0.62, y + 0.06, z + 0.2, sy=0.8, seg=12, ringe=8)
        rohr('pr_turm', [(x - 0.6, y + 0.12, z), (x - 1.95, y + 0.3, z)], 0.1, seg=8)
        kiste('kp_rot', x - 2.1, y + 0.2, z - 0.03, x - 1.85, y + 0.75, z + 0.03, r=0.02)
        rohr('dunkel', [(x - 2.0, y + 0.15, z + 0.08), (x - 2.0, y + 0.65, z + 0.08)], 0.02, seg=5)
        rohr('dunkel', [(x, y + 0.5, z), (x, y + 0.75, z)], 0.05, seg=6)
        rohr('dunkel', [(x - 1.6, y + 0.75, z + 0.25), (x + 1.6, y + 0.75, z - 0.25)], 0.028, seg=5)
        rohr('dunkel', [(x - 0.3, y + 0.76, z - 0.8), (x + 0.3, y + 0.76, z + 0.8)], 0.028, seg=5)
        for dz in (-0.32, 0.32):
            rohr('stahl', [(x - 0.55, y - 0.72, z + dz), (x + 0.6, y - 0.72, z + dz), (x + 0.75, y - 0.62, z + dz)], 0.03, seg=6, rund=0.1)
            for dx in (-0.25, 0.3):
                rohr('stahl', [(x + dx, y - 0.4, z + dz * 0.6), (x + dx, y - 0.72, z + dz)], 0.022, seg=5)
        kugel('kp_licht', 0.07, x - 0.1, y - 0.55, z, seg=8, ringe=6)


def himmel():
    zone('siyanie', -7, 9.0, -35, 19, 9.3, 5)
    zone('siyanie', -7, 3.4, -35.2, 19, 9.0, -35)
    for x1, z1, x2, z2 in ((-7, -35, -6.8, 5), (18.8, -35, 19, 5), (-7, 4.8, 19, 5)):
        zone('nebo', x1, 1.0, z1, x2, 9.0, z2)
    zone('nebo', -7, -0.6, -35.3, 19, 3.4, -35.1)
    for x1, z1, x2, z2 in ((-7, -12.6, -6.8, 5), (18.8, -12.6, 19, 5), (-7, 4.6, 19, 4.8)):
        zone('sneg', x1, -0.6, z1, x2, 1.0, z2)
    for x1, z1, x2, z2 in ((-7, -35, -6.8, -12.6), (18.8, -35, 19, -12.6)):
        zone('voda', x1, -0.6, z1, x2, 1.0, z2)
    zone('luna', 2.2, 4.6, -34.6, 3.6, 6.0, -34.5, stueck=True)
