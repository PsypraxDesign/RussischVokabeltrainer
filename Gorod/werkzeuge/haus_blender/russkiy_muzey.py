"""Russisches Museum (Modul russkiy_muzey), 11 × 9 m, weißer Saal des Michailowski-Palais: an der Stirnwand Brjullow, Aiwasowski und Repin,
links Ikonen und Wasnezow, rechts Fenster und Malewitsch, in der Mitte Bank, Staffelei einer Kunststudentin, vorn Info-Tisch.
Alle Bilder sind eigene Andeutungen (malen/russkiy_muzey.js); große Bilder sind in Stücke geteilt, damit Welle, Matrosen, Pferd … einzeln
antippbar sind – ohne Flächen übereinander."""
import math
import random

import bmesh

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, ding, dreh, kiste, kugel, material, rohr, zylinder

B, T, H = 11.0, 9.0, 4.6
AUGEN = [(0.3, -8.7, 10.7, -0.3)]
RASTER = 0.45
MITTEL = 0.62
WELT = (0.1, 0.1, 0.11)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
RND = random.Random(9)
N = -T


def viereck(feld, u1, u2, o1, o2, p, mat='w_bilder'):
    """Ausschnitt eines Bildfelds (u von links, o von oben, je 0…1) auf das Viereck p = [lu, ru, ro, lo]."""
    bm = bmesh.new()
    lage = bm.loops.layers.uv.new('bild')
    f = bm.faces.new([bm.verts.new(q) for q in p])
    for l, (u, v) in zip(f.loops, ((u1, 1 - o2), (u2, 1 - o2), (u2, 1 - o1), (u1, 1 - o1))):
        l[lage].uv = kit._wk.uv(feld, u, v)
    return w.fertig(bm, mat, uv='fertig')


def ecken(wand, a1, a2, y1, y2, d):
    """a1, a2 = x bei N/S bzw. z bei O/W (a1 < a2); d = Abstand von der Wandfläche. Ergebnis so herum, wie man davorsteht."""
    if wand == 'N':
        return [(a1, y1, N + d), (a2, y1, N + d), (a2, y2, N + d), (a1, y2, N + d)]
    if wand == 'S':
        return [(a2, y1, -d), (a1, y1, -d), (a1, y2, -d), (a2, y2, -d)]
    if wand == 'O':
        return [(B - d, y1, a1), (B - d, y1, a2), (B - d, y2, a2), (B - d, y2, a1)]
    return [(d, y1, a2), (d, y1, a1), (d, y2, a1), (d, y2, a2)]


def geteilt(feld, wand, a1, a2, y1, y2, d, teile, rest, von=None):
    """teile: [(wort, u1, o1, u2, o2)], das erste gewinnt. Jedes Feld des Rasters wird EIN Viereck mit eigenem Wort."""
    us = sorted({0.0, 1.0, *[t[1] for t in teile], *[t[3] for t in teile]})
    os_ = sorted({0.0, 1.0, *[t[2] for t in teile], *[t[4] for t in teile]})
    stuecke = {}
    for o1, o2 in zip(os_, os_[1:]):
        lauf = []
        for u1, u2 in zip(us, us[1:]):
            um, om = (u1 + u2) / 2, (o1 + o2) / 2
            wort = next((t[0] for t in teile if t[1] <= um <= t[3] and t[2] <= om <= t[4]), rest)
            if lauf and lauf[-1][0] == wort:
                lauf[-1][2] = u2
            else:
                lauf.append([wort, u1, u2])
        for wort, u1, u2 in lauf:
            stuecke.setdefault(wort, []).append((u1, u2, o1, o2))
    for wort, liste in stuecke.items():
        with ding(wort, frei=True, plus=0.0, von=von):
            for u1, u2, o1, o2 in liste:
                if wand == 'W':                                                       # hier läuft „links → rechts“ von a2 nach a1
                    xa, xb = a2 + (a1 - a2) * u2, a2 + (a1 - a2) * u1
                else:
                    xa, xb = a1 + (a2 - a1) * u1, a1 + (a2 - a1) * u2
                viereck(feld, u1, u2, o1, o2, ecken(wand, xa, xb, y2 - (y2 - y1) * o2, y2 - (y2 - y1) * o1, d))


def rahmen(wand, a1, a2, y1, y2, breit=0.09):
    with ding('rama', frei=True, plus=0.0):
        for a, b, c, e in ((a1 - breit, a2 + breit, y2, y2 + breit), (a1 - breit, a2 + breit, y1 - breit, y1), (a1 - breit, a1, y1, y2), (a2, a2 + breit, y1, y2)):
            if wand == 'N':
                kiste('rm_gold', a, c, N, b, e, N + 0.06, r=0.02, seg=2)
            elif wand == 'O':
                kiste('rm_gold', B - 0.06, c, a, B, e, b, r=0.02, seg=2)
            else:
                kiste('rm_gold', 0, c, a, 0.06, e, b, r=0.02, seg=2)


def schild(feld, wand, a, y, breit, hoch, wort='tablichka', von=None):
    with ding(wort, frei=True, von=von):
        viereck(feld, 0, 1, 0, 1, ecken(wand, a - breit / 2, a + breit / 2, y, y + hoch, 0.012))


def bilder():
    geteilt('pompei', 'N', 0.5, 3.5, 1.15, 3.28, 0.02,
            [('molniya', 0.57, 0.0, 0.73, 0.37), ('lyudi', 0.12, 0.45, 0.88, 0.96), ('dom', 0.0, 0.2, 0.19, 0.76), ('dom', 0.78, 0.22, 1.0, 0.77)], 'kartina')
    rahmen('N', 0.5, 3.5, 1.15, 3.28); schild('s_pompei', 'N', 2.0, 0.74, 0.95, 0.25)
    geteilt('volna', 'N', 4.0, 7.3, 1.15, 3.45, 0.02,
            [('moryaki', 0.55, 0.62, 0.92, 0.94), ('solntse', 0.43, 0.2, 0.61, 0.4), ('volna', 0.0, 0.25, 0.34, 0.8), ('nebo', 0.0, 0.0, 1.0, 0.52)], 'more')
    rahmen('N', 4.0, 7.3, 1.15, 3.45); schild('s_volna', 'N', 5.65, 0.74, 0.9, 0.27)
    geteilt('burlaki', 'N', 7.8, 10.6, 1.35, 2.71, 0.02,
            [('barzha', 0.76, 0.0, 1.0, 0.54), ('burlaki', 0.02, 0.42, 0.34, 1.0), ('burlaki', 0.34, 0.42, 0.6, 0.86), ('nebo', 0.0, 0.0, 1.0, 0.42), ('reka', 0.0, 0.42, 1.0, 0.64)], 'bereg', von=(9.2, -6.9))
    rahmen('N', 7.8, 10.6, 1.35, 2.71); schild('s_burlaki', 'N', 9.2, 0.95, 0.95, 0.27)
    # Westwand: Wasnezow (hinten) und Ikonen (vorn)
    geteilt('vityaz', 'W', -7.9, -5.3, 1.15, 2.8, 0.02,
            [('kamen', 0.06, 0.44, 0.34, 0.91), ('kopyo', 0.53, 0.0, 0.6, 0.45), ('vityaz', 0.59, 0.18, 0.74, 0.62), ('kon', 0.4, 0.44, 0.84, 0.93),
             ('voron', 0.3, 0.12, 0.43, 0.27), ('voron', 0.81, 0.08, 0.93, 0.23), ('nebo', 0.0, 0.0, 1.0, 0.55)], 'pole')
    rahmen('W', -7.9, -5.3, 1.15, 2.8); schild('s_vityaz', 'W', -6.6, 0.74, 0.95, 0.27)
    geteilt('angel', 'W', -3.75, -2.85, 1.35, 2.48, 0.02, [], 'angel'); rahmen('W', -3.75, -2.85, 1.35, 2.48, 0.07)
    for feld, z in (('ikona_a', -4.4), ('ikona_b', -2.2)):
        geteilt(feld, 'W', z - 0.25, z + 0.25, 1.5, 2.22, 0.02, [], 'ikona'); rahmen('W', z - 0.25, z + 0.25, 1.5, 2.22, 0.05)
    schild('s_angel', 'W', -3.3, 0.95, 0.85, 0.27)
    # Ostwand: Malewitsch zwischen den Fenstern
    geteilt('quadrat', 'O', -4.9, -3.6, 1.35, 2.65, 0.02, [], 'kvadrat'); rahmen('O', -4.9, -3.6, 1.35, 2.65, 0.05)
    schild('s_quadrat', 'O', -4.25, 0.95, 0.8, 0.25)


def saeulen():
    for x, z in ((0.32, -8.68), (3.75, -8.68), (7.55, -8.68), (10.72, -8.68), (0.32, -1.3), (10.68, -1.3)):
        with ding('kolonna', von=(min(max(x, 1.4), 9.6), min(z + 1.3, -1.9))):
            kiste('rm_weiss', x - 0.22, 0, z - 0.22, x + 0.22, 0.2, z + 0.22, r=0.02)
            dreh('rm_marmor', [(0.16, 0.2), (0.165, 1.4), (0.135, H - 0.35)], x, 0, z, seg=20)
            dreh('rm_gold', [(0.14, H - 0.35), (0.2, H - 0.16), (0.2, H - 0.12)], x, 0, z, seg=20)
            kiste('rm_weiss', x - 0.23, H - 0.12, z - 0.23, x + 0.23, H - 0.003, z + 0.23, r=0.015)


def saal():
    with ding('skameyka', von=(5.5, -3.6)):
        kiste('h_blau', 4.6, 0.42, -5.45, 6.4, 0.52, -4.9, r=0.04, seg=3)
        kiste('h_holz_dunkel', 4.62, 0.37, -5.43, 6.38, 0.42, -4.92, r=0.008)
        for x in (4.7, 6.24):
            for z in (-5.38, -5.03):
                kiste('h_holz_dunkel', x, 0, z, x + 0.06, 0.37, z + 0.06, r=0.006)
    with ding('ograzhdenie', frei=True, von=(5.6, -7.0)):
        for x in (4.1, 5.15, 6.2):
            rohr('h_rot', [(x, 0.72, -8.0), (x + 0.25, 0.56, -8.0), (x + 0.8, 0.56, -8.0), (x + 1.05, 0.72, -8.0)], 0.03, seg=8, rund=0.15)
    for x in (4.1, 5.15, 6.2, 7.25):
        with ding('ograzhdenie', von=(x, -7.1)):
            zylinder('rm_gold', 0.11, 0.03, x, 0, -8.0, seg=16)
            zylinder('rm_gold', 0.028, 0.72, x, 0.03, -8.0, seg=10)
            kugel('rm_gold', 0.055, x, 0.77, -8.0, seg=10, ringe=8)
    kit.hindernis(4.0, -8.15, 7.35, -7.85)
    with ding('znak', von=(3.6, -6.9)):
        zylinder('dunkel', 0.14, 0.03, 3.65, 0, -7.85, seg=14)
        rohr('dunkel', [(3.65, 0.02, -7.85), (3.65, 0.85, -7.85)], 0.02, seg=8)
        kiste('h_holz_dunkel', 3.4, 0.85, -7.875, 3.9, 1.06, -7.845, r=0.008)
        viereck('ne_trogat', 0, 1, 0, 1, [(3.42, 0.868, -7.842), (3.88, 0.868, -7.842), (3.88, 1.042, -7.842), (3.42, 1.042, -7.842)])


def staffelei():
    """Studentin malt die Welle ab: Staffelei schräg vor dem Aiwasowski, daneben Hocker mit Palette, Farben und Pinseln."""
    cx, cz = 7.95, -5.3
    with ding('molbert', von=(7.6, -3.8)):
        for dx, dz in ((-0.4, 0.12), (0.4, 0.12), (0.0, -0.45)):
            rohr('h_eiche', [(cx + dx, 0.02, cz + dz), (cx + dx * 0.15, 1.72, cz - 0.02)], 0.025, seg=8)
        kiste('h_eiche', cx - 0.46, 0.8, cz + 0.0, cx + 0.46, 0.85, cz + 0.1, r=0.008)
    with ding('kartina', frei=True, von=(7.8, -3.8)):
        kiste('h_holz', cx - 0.4, 0.855, cz + 0.02, cx + 0.4, 1.475, cz + 0.065, r=0.006)
        viereck('skizze', 0, 1, 0, 1, [(cx - 0.38, 0.87, cz + 0.068), (cx + 0.38, 0.87, cz + 0.068), (cx + 0.38, 1.46, cz + 0.068), (cx - 0.38, 1.46, cz + 0.068)])
    with ding('stul', von=(8.8, -3.8)):
        kiste('h_holz', 8.6, 0.55, -5.05, 9.15, 0.6, -4.55, r=0.012)
        for x in (8.63, 9.08):
            for z in (-5.02, -4.62):
                kiste('h_holz_dunkel', x, 0, z, x + 0.04, 0.55, z + 0.04, r=0.005)
    with ding('palitra', frei=True, von=(8.8, -3.8), plus=0.02):
        dreh('h_eiche', [(0.17, 0.605), (0.17, 0.625)], 8.76, 0, -4.72, seg=20)
        for i, mat in enumerate(('h_rot', 'h_senf', 'h_blau', 'h_gruen', 'h_waesche')):
            a = i * 1.1 + 0.6
            kugel(mat, 0.028, 8.76 + 0.11 * math.cos(a), 0.628, -4.72 + 0.11 * math.sin(a), sy=0.4, seg=8, ringe=5)
    with ding('kraski', frei=True, von=(8.8, -3.8)):
        for i, mat in enumerate(('h_rot', 'h_senf', 'h_blau', 'h_gruen')):
            x = 8.63 + i * 0.07
            rohr('chrom', [(x, 0.625, -5.02), (x, 0.625, -4.9)], 0.022, seg=8)
            rohr(mat, [(x, 0.625, -4.985), (x, 0.625, -4.935)], 0.025, seg=8)
    with ding('kist', frei=True, von=(8.9, -3.9)):
        dreh('h_blau', [(0.045, 0.6), (0.055, 0.73)], 9.06, 0, -4.95, seg=12, offen=True)
        for d, h in ((-0.025, 0.96), (0.0, 1.0), (0.03, 0.93)):
            rohr('h_eiche', [(9.06, 0.68, -4.95), (9.06 + d * 2, h, -4.95 + d)], 0.009, seg=6)
            kugel('dunkel', 0.018, 9.06 + d * 2.15, h + 0.02, -4.95 + d * 1.05, sy=1.8, seg=8, ringe=5)


def eingang():
    with ding('stoyka', von=(8.6, -2.3)):
        kiste('h_holz', 8.0, 0, -1.3, 10.0, 0.95, -0.9, r=0.015)
        kiste('rm_weiss', 7.95, 0.95, -1.34, 10.05, 1.0, -0.86, r=0.012)
    with ding('audiogid', frei=True, von=(8.6, -2.3), plus=0.015):
        for i in range(5):
            x = 8.2 + i * 0.13
            kiste('dunkel', x, 1.0, -1.2, x + 0.075, 1.035, -1.02, r=0.012)
            kiste('h_schirm_an', x + 0.012, 1.035, -1.17, x + 0.063, 1.038, -1.11, r=0)
    with ding('audiogid', frei=True, von=(8.8, -2.8)):
        viereck('audio', 0, 1, 0, 1, ecken('S', 8.3, 9.7, 2.3, 2.72, 0.012))
    with ding('naushniki', frei=True, von=(9.1, -2.3), plus=0.02):
        rohr('dunkel', [(9.2, 1.03, -1.12), (9.22, 1.19, -1.12), (9.34, 1.19, -1.12), (9.36, 1.03, -1.12)], 0.015, seg=8, rund=0.06)
        for x in (9.2, 9.36):
            kugel('h_grau', 0.05, x, 1.04, -1.12, sy=0.8, seg=10, ringe=7)
    with ding('buklet', frei=True, von=(9.4, -2.3), plus=0.02):
        for i in range(2):
            x = 9.52 + i * 0.2
            viereck('buklet', 0, 1, 0, 1, [(x, 1.004, -0.98), (x + 0.15, 1.004, -0.98), (x + 0.15, 1.004, -1.2), (x, 1.004, -1.2)])
    kit.hindernis(7.95, -1.35, 10.05, -0.85)
    with ding('vyveska', frei=True, von=(3.0, -3.2)):
        viereck('vyveska', 0, 1, 0, 1, ecken('S', 1.5, 4.3, 2.55, 3.0, 0.012))
    with ding('plan', von=(3.4, -2.3)):
        kiste('rm_gold', 2.8, 0, -1.2, 3.2, 0.03, -0.9, r=0.008)
        rohr('rm_gold', [(3.0, 0.02, -1.05), (3.0, 0.95, -1.05)], 0.022, seg=8)
        kiste('h_holz', 2.64, 0.95, -1.085, 3.36, 1.49, -1.05, r=0.012)
        viereck('plan', 0, 1, 0, 1, [(3.33, 0.975, -1.088), (2.67, 0.975, -1.088), (2.67, 1.465, -1.088), (3.33, 1.465, -1.088)])


def schmuck():
    for z1, z2 in ((-7.0, -6.0), (-2.7, -1.9)):
        for a, b in ((z1 - 0.28, z1 + 0.02), (z2 - 0.02, z2 + 0.28)):
            with ding('shtora', frei=True, von=(9.3, (z1 + z2) / 2)):
                for i in range(4):
                    zz = a + (i + 0.5) * (b - a) / 4
                    rohr('h_creme', [(B - 0.12, 0.25, zz), (B - 0.12, 3.6, zz)], (b - a) / 8 * 1.2, seg=8)
        with ding('shtora', frei=True):
            kiste('rm_gold', B - 0.22, 3.6, z1 - 0.32, B - 0.001, 3.72, z2 + 0.32, r=0.03, seg=2)
    for x, z in ((3.6, -5.0), (7.4, -5.0)):
        with ding('lyustra', frei=True):
            rohr('rm_gold', [(x, H, z), (x, 3.85, z)], 0.02, seg=8)
            for rad, y, n in ((0.48, 3.72, 12), (0.27, 3.95, 8)):
                rohr('rm_gold', [(x + rad * math.cos(i * math.pi / 8), y, z + rad * math.sin(i * math.pi / 8)) for i in range(17)], 0.018, seg=6)
                for i in range(n):
                    a = i * 2 * math.pi / n
                    px, pz = x + rad * math.cos(a), z + rad * math.sin(a)
                    rohr('h_lack', [(px, y, pz), (px, y + 0.13, pz)], 0.012, seg=6)
                    kugel('h_schirm', 0.02, px, y + 0.155, pz, sy=1.5, seg=6, ringe=4)
                    kugel('rm_kristall', 0.025, px, y - 0.07, pz, sy=1.6, seg=6, ringe=4)
                    rohr('rm_gold', [(x, 3.86, z), (px, y, pz)], 0.008, seg=5)
        kit.deckenlampe(x, z, H, r=0.16, wort='lyustra', art='birne', watt=55, farbe=(1.0, 0.91, 0.76))


def bau():
    stoffe.alles(); kit.tafel('russkiy_muzey')
    material('rm_wand', '#d9c9a4', 'korn', 0.5, rau=0.9)
    material('rm_weiss', '#f3efe6', 'korn', 1.0, glanz=0.4, rau=0.3)
    material('rm_marmor', '#e9d9c6', 'korn', 0.35, glanz=0.6, rau=0.2)
    material('rm_gold', '#d4a648', metall=True, glanz=0.9, rau=0.28)
    material('rm_kristall', '#e8f2fa', glanz=1.0, rau=0.05)
    r = Raum(B, T, H, waende='rm_wand', boden='h_parkett', decke='h_decke', stuck=True, leiste=None,
             fenster=[('O', -7.0, -6.0, 0.75, 3.4), ('O', -2.7, -1.9, 0.75, 3.4)], tueren=[('S', 5.0, 6.3, 2.8)], aussicht='garten', fensterbank=True)
    bilder(); saeulen(); saal(); staffelei(); eingang(); schmuck()
    aufhellung(r, 68)
