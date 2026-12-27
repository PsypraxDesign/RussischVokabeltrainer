"""Tankstelle (Modul zapravka), 12 × 11 m unter freiem Himmel: Zapfsäulen 1–3 unter dem Vordach, hinten Waschanlage und Laden mit offener Front,
vorn Luft und Wasser und die Preistafel. Das blaue Auto ist dasselbe wie in der Garage (garazh.auto)."""
import math
import random

import eng
import garazh
import kit
import stoffe
import werkstatt as w
from kit import bild, ding, gruppe, kiste, kugel, material, rohr, zone, zylinder

B, T = 12.0, 11.0
AUGEN = [(0.4, -5.4, 11.6, -0.35), (0.4, -7.5, 7.8, -5.4), (7.8, -7.5, 11.6, -5.4), (4.5, -9.4, 7.8, -7.5), (8.2, -8.4, 11.6, -7.5)]
RASTER = 0.6
MITTEL = 0.62
WELT = (0.75, 0.85, 1.05)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
ZUF = random.Random(5)


def bau():
    stoffe.alles(); kit.tafel('zapravka')
    material('ga_lack', '#3f93b8', glanz=0.85, rau=0.18)
    material('za_asphalt', '#75787e', 'korn', 0.6, glanz=0.08, rau=0.95, laengs=False)
    material('za_gruen', '#1f8a5b', glanz=0.6, rau=0.3)
    material('za_weiss', '#e9ecee', glanz=0.45, rau=0.35)
    material('za_wand', '#d9d3c4', 'korn', 0.5, glanz=0.05, rau=0.9)
    material('za_buerste', '#2f6fb8', rau=0.9)
    kit.draussen(B, T, 6.0)
    boden(); vordach(); saeulen(); garazh.auto(zu=True); schlauch_zum_auto(); waschanlage(); laden(); luft_wasser(); preistafel(); beiwerk(); himmel()
    licht()


def boden():
    garazh.flaeche_kacheln('za_asphalt', 0, -T, B, 0, 0.0)
    for x1, z1, x2, z2 in ((-6, -T - 6, B + 6, -T), (-6, -T, 0, 0), (B, -T, B + 6, 0), (-6, 0, B + 6, 4)):
        w.flaeche('h_gras', x1, z1, x2, z2, -0.01)
    for x1, z1, x2, z2 in ((-6, -T - 6, B + 6, -T - 0.02), (-6, -T - 0.02, -0.02, 0.02), (B + 0.02, -T - 0.02, B + 6, 0.02), (-6, 0.02, B + 6, 4)):
        zone('trava', x1, -0.04, z1, x2, -0.01, z2)                                   # die ganze Wiese, auch hinter dem Zaun
    for x1, z1, x2, z2 in ((-6.2, -T - 6.2, -6, 4.2), (B + 6, -T - 6.2, B + 6.2, 4.2), (-6, -T - 6.2, B + 6, -T - 6), (-6, 4, B + 6, 4.2)):
        zone('trava', x1, -0.04, z1, x2, 1.4, z2)                                     # Wiese bis zum Horizont
    for x in (2.0, 4.0, 6.0, 8.0):                                                    # Markierungen am Boden
        kiste('za_weiss', x - 0.03, 0.001, -2.6, x + 0.03, 0.004, -0.8, r=0)
    with ding('zabor'):
        for i in range(48):
            x = 0.05 + i * 0.25
            kiste('h_holz', x, 0, -T - 0.05, x + 0.11, 1.15 + 0.04 * (i % 2), -T - 0.02, r=0.006)
        kiste('h_holz_dunkel', 0, 0.3, -T - 0.08, B, 0.36, -T - 0.05, r=0.004); kiste('h_holz_dunkel', 0, 0.85, -T - 0.08, B, 0.91, -T - 0.05, r=0.004)
    for x, z in ((-1.6, -8.0), (13.4, -6.0), (-1.8, -3.0), (5.0, -12.8), (13.6, -10.0)):
        with ding('derevo', frei=True):
            zylinder('h_rinde', 0.16, 2.2, x, 0, z, 10)
            for dx, dy, dz, r in ((0, 2.8, 0, 1.0), (-0.6, 2.4, 0.3, 0.7), (0.6, 2.5, -0.2, 0.75), (0.1, 3.5, 0, 0.65)):
                kugel('h_blatt', r, x + dx, dy, z + dz, sy=0.85, seg=12, ringe=8)


def vordach():
    for x in (0.55, 7.55):
        with ding('stolb', von=(x, -6.6), plus=0.004):
            kiste('za_weiss', x - 0.11, 0, -8.45, x + 0.11, 3.45, -8.23, r=0.02)
    with ding('naves', frei=True):
        kiste('za_weiss', 0.2, 3.45, -9.2, 7.9, 3.62, -5.0, r=0.02)
        kiste('za_gruen', 0.16, 3.62, -9.24, 7.94, 3.92, -4.96, r=0.03)
    with ding('vyveska', frei=True):
        bild('zapravkaschild', (1.6, 3.62, -4.955), (6.5, 3.62, -4.955), (6.5, 3.92, -4.955), (1.6, 3.92, -4.955))
    with ding('znak', frei=True, plus=0.004):
        kiste('za_weiss', 7.17, 1.46, -8.228, 7.93, 1.81, -8.215, r=0.003)
        bild('nekurit', (7.15, 1.45, -8.212), (7.95, 1.45, -8.212), (7.95, 1.82, -8.212), (7.15, 1.82, -8.212))


SAEULEN = ((1.6, 'nr1'), (3.6, 'nr2'), (5.9, 'nr3'))


def saeulen():
    with ding('ostrovok'):
        kiste('h_beton', 0.85, 0, -8.75, 6.85, 0.16, -7.95, r=0.04)
    for x, nr in SAEULEN:
        with ding('kolonka', von=(x, -6.9) if x > 5 else (x, -6.3)):
            kiste('za_weiss', x - 0.32, 0.16, -8.55, x + 0.32, 1.62, -8.15, r=0.04, seg=2)
            kiste('za_gruen', x - 0.34, 1.62, -8.57, x + 0.34, 1.98, -8.13, r=0.04, seg=2)
            bild(nr, (x - 0.15, 1.65, -8.125), (x + 0.15, 1.65, -8.125), (x + 0.15, 1.95, -8.125), (x - 0.15, 1.95, -8.125))
            bild('display', (x - 0.24, 1.22, -8.147), (x + 0.24, 1.22, -8.147), (x + 0.24, 1.5, -8.147), (x - 0.24, 1.5, -8.147))
            bild('sorten', (x - 0.24, 1.08, -8.147), (x + 0.24, 1.08, -8.147), (x + 0.24, 1.2, -8.147), (x - 0.24, 1.2, -8.147))
        for k, m in enumerate(('za_gruen', 'rot', 'dunkel')):
            px = x - 0.2 + 0.2 * k
            if x > 5 and k == 1:
                continue                                                              # diese Pistole steckt gerade im Auto
            with ding('pistolet', von=(x, -7.0), frei=True, plus=0.006):
                kiste(m, px - 0.05, 0.82, -8.15, px + 0.05, 1.0, -8.08, r=0.02)
                rohr('stahl', [(px, 0.98, -8.1), (px, 0.99, -8.03), (px, 0.9, -8.0)], 0.014, seg=6, rund=0.03)
            with ding('shlang', von=(x, -7.0), frei=True, plus=0.004):
                rohr('gummi', [(px, 0.82, -8.11), (px, 0.5, -8.08), (px + 0.07, 0.42, -8.1), (px + 0.09, 0.9, -8.14)], 0.018, seg=6, rund=0.08)


def schlauch_zum_auto():
    z = garazh.AZ1
    with ding('bak', von=(5.2, -8.2), frei=True, plus=0.02):                              # Tankklappe hinten an der Nordseite, offen
        zylinder('dunkel', 0.07, 0.012, 5.3, 0.7, z - 0.006, 16)
        with gruppe((5.3, 0.76, z - 0.012), 90, 'x'):
            w.dreh('dunkel', [(0.0, -0.004), (0.085, -0.004), (0.085, 0.004), (0.0, 0.004)], 5.3, 0.76, z - 0.012, 16)
        kiste('ga_lack', 5.39, 0.68, z - 0.045, 5.405, 0.85, z - 0.008, r=0.004)
    with ding('pistolet', von=(5.2, -8.2), frei=True, plus=0.008):
        rohr('stahl', [(5.3, 0.77, z - 0.01), (5.34, 0.83, z - 0.1)], 0.02, seg=8)
        kiste('rot', 5.3, 0.78, z - 0.22, 5.4, 0.93, z - 0.1, r=0.025)
    with ding('shlang', von=(5.2, -8.2), frei=True, plus=0.004):
        rohr('gummi', [(5.36, 0.86, z - 0.2), (5.55, 0.45, z - 0.45), (5.9, 0.3, -7.95), (5.92, 0.55, -8.08), (5.9, 1.0, -8.12)], 0.022, seg=7, rund=0.2)


def waschanlage():
    z = -10.3
    for x in (0.35, 3.55):
        with ding('moyka'):
            kiste('za_weiss', x - 0.1, 0, z - 0.45, x + 0.1, 2.7, z + 0.45, r=0.03)
    with ding('moyka', frei=True):
        kiste('za_weiss', 0.25, 2.7, z - 0.45, 3.65, 2.95, z + 0.45, r=0.03)
        kiste('h_blau', 0.6, 2.98, z + 0.42, 3.3, 3.5, z + 0.47, r=0.01)
        bild('moyka', (0.75, 2.99, z + 0.475), (3.15, 2.99, z + 0.475), (3.15, 3.49, z + 0.475), (0.75, 3.49, z + 0.475))
    for x, m in ((0.85, 'za_buerste'), (3.05, 'rot')):                                  # Borsten: Kränze aus schmalen Streifen
        with ding('shchetki', frei=False, plus=0.004):
            zylinder('stahl', 0.04, 2.4, x, 0.1, z, 10)
            for i in range(20):
                y = 0.22 + i * 0.115
                zylinder(m, 0.12, 0.08, x, y, z, 10, fase=0.02)
                for k in range(14):
                    a, r = k * math.pi / 7 + i * 0.37, 0.31 + ZUF.uniform(-0.03, 0.03)
                    rohr(m, [(x, y + 0.04, z), (x + r * math.cos(a), y + 0.04 + ZUF.uniform(-0.05, 0.03), z + r * math.sin(a))], 0.018, seg=3)
    with ding('shchetki', frei=True, plus=0.004):
        rohr('stahl', [(0.45, 2.4, z), (3.45, 2.4, z)], 0.035, seg=8)
        for i in range(22):
            x = 1.35 + i * 0.058
            for k in range(12):
                a = k * math.pi / 6 + i * 0.3
                rohr('za_buerste' if (i // 4) % 2 else 'rot', [(x, 2.4, z), (x, 2.4 + 0.21 * math.sin(a), z + 0.21 * math.cos(a))], 0.014, seg=3)


def laden():
    x1, x2, z1, z2 = 7.95, B - 0.05, -T + 0.05, -8.5                                       # offene Front nach Süden
    garazh.flaeche_kacheln('h_beton', x1, z1, x2, z2, 0.006)
    with ding('magazin'):
        kiste('za_wand', x1, 0, z1, x1 + 0.14, 2.9, z2, r=0.01)
    with ding('magazin'):
        kiste('za_wand', x2 - 0.14, 0, z1, x2, 2.9, z2, r=0.01)
    with ding('magazin'):
        kiste('za_wand', x1 + 0.14, 0, z1, x2 - 0.14, 2.9, z1 + 0.12, r=0.01)
    with ding('magazin', frei=True):
        kiste('za_gruen', x1 - 0.05, 2.9, z1, x2 + 0.05, 3.2, z2 + 0.25, r=0.03)
    with ding('vyveska', frei=True):
        kiste('dunkel', 8.7, 2.4, z2 - 0.02, 11.3, 2.88, z2 + 0.02, r=0.01)
        bild('magazin', (8.75, 2.41, z2 + 0.023), (11.25, 2.41, z2 + 0.023), (11.25, 2.87, z2 + 0.023), (8.75, 2.87, z2 + 0.023))
    # Regal mit Ware an der Rückwand
    kit.regal('h_holz', 8.2, 0.0, z1 + 0.13, 10.6, 1.9, z1 + 0.48, boeden=4, von=(9.4, -9.2))
    zeilen = (('chipsy', 1.43), ('shokolad', 0.965), ('pechenye', 0.495))
    for wort, y in zeilen:
        for i in range(8):
            x = 8.32 + i * 0.28
            with ding(wort, von=(9.4, -9.2), frei=True, plus=0.004):
                h = 0.3 if wort == 'chipsy' else 0.22
                kiste('za_weiss', x, y, z1 + 0.2, x + 0.2, y + h, z1 + 0.4, r=0.03)
                bild(wort, (x + 0.005, y + 0.005, z1 + 0.402), (x + 0.195, y + 0.005, z1 + 0.402), (x + 0.195, y + h - 0.005, z1 + 0.402), (x + 0.005, y + h - 0.005, z1 + 0.402))
    for i in range(9):
        x = 8.38 + i * 0.25
        with ding('voda', von=(9.4, -9.2), frei=True, plus=0.004):
            zylinder('glas', 0.055, 0.24, x, 0.032, z1 + 0.3, 12); zylinder('h_blau', 0.025, 0.05, x, 0.272, z1 + 0.3, 8)
    for i in range(4):
        x = 10.85 + i * 0.22
        with ding('maslo', von=(10.9, -9.2), frei=True, plus=0.006):
            kiste('h_senf', x - 0.08, 1.14, z1 + 0.14, x + 0.08, 1.4, z1 + 0.3, r=0.025)
            zylinder('dunkel', 0.025, 0.05, x, 1.4, z1 + 0.22, 8)
            bild('maslo', (x - 0.07, 1.18, z1 + 0.302), (x + 0.07, 1.18, z1 + 0.302), (x + 0.07, 1.34, z1 + 0.302), (x - 0.07, 1.34, z1 + 0.302))
    with ding('polka', frei=True):
        kiste('h_holz', 10.75, 1.1, z1 + 0.12, 11.65, 1.14, z1 + 0.36, r=0.005)
    # Theke mit Kasse; die Kassiererin steht dahinter (die App zeichnet sie)
    with ding('prilavok', von=(9.4, -7.6)):
        kiste('za_gruen', 8.35, 0, -9.3, 10.45, 0.98, -8.85, r=0.02)
        kiste('h_holz', 8.3, 0.98, -9.34, 10.5, 1.03, -8.8, r=0.01)
    with ding('kassa', von=(8.9, -7.7), frei=True):
        kiste('dunkel', 8.55, 1.03, -9.2, 8.95, 1.12, -8.95, r=0.015)
        kiste('dunkel', 8.62, 1.12, -9.18, 8.88, 1.36, -9.12, r=0.012)
        kiste('h_blau', 8.64, 1.14, -9.118, 8.86, 1.34, -9.112, r=0.002)
    with ding('karta', von=(9.3, -7.7), frei=True, plus=0.015):
        kiste('dunkel', 9.28, 1.03, -9.02, 9.42, 1.07, -8.86, r=0.012)
        kiste('h_senf', 9.3, 1.075, -9.0, 9.4, 1.082, -8.93, r=0.003)
    with ding('chek', von=(9.8, -7.7), frei=True, plus=0.015):
        bild('chek', (9.75, 1.033, -8.86), (9.9, 1.033, -8.86), (9.9, 1.033, -9.09), (9.75, 1.033, -9.09))
    with ding('dengi', von=(10.2, -7.7), frei=True, plus=0.015):
        for i in range(3):
            with gruppe((10.17, 1.04, -8.98), 14 * i - 10, 'y'):
                kiste('h_blatt', 10.06, 1.031 + 0.004 * i, -9.04, 10.28, 1.034 + 0.004 * i, -8.93, r=0.001)
    # Kaffee
    with ding('prilavok', von=(10.9, -7.7)):
        kiste('h_holz_dunkel', 10.9, 0, -9.35, 11.75, 0.9, -8.75, r=0.02)
    with ding('kofemashina', von=(10.9, -7.7), frei=True):
        kiste('dunkel', 11.0, 0.9, -9.3, 11.45, 1.5, -8.98, r=0.03, seg=2)
        kiste('chrom', 11.04, 1.2, -8.99, 11.41, 1.4, -8.96, r=0.01)
        kiste('rot', 11.3, 1.3, -8.962, 11.36, 1.36, -8.95, r=0.008)
        kiste('stahl', 11.06, 0.92, -8.98, 11.39, 0.94, -8.82, r=0.004)
    with ding('kofe', von=(10.9, -7.7), frei=True, plus=0.015):
        for x in (11.22, 11.6):
            w.dreh('za_weiss', [(0.035, 0), (0.052, 0.13)], x, 0.94 if x < 11.4 else 0.9, -8.88, 14, offen=True)
            zylinder('h_holz_dunkel', 0.049, 0.006, x, (0.94 if x < 11.4 else 0.9) + 0.115, -8.88, 14)
    with ding('vyveska', frei=True, plus=0.004):
        bild('kofeschild', (11.0, 1.72, z2 - 0.52), (11.5, 1.72, z2 - 0.52), (11.5, 1.9, z2 - 0.52), (11.0, 1.9, z2 - 0.52))


def luft_wasser():
    with ding('nasos', von=(1.2, -1.3), plus=0.006):
        kiste('h_senf', 0.75, 0, -2.7, 1.25, 1.35, -2.35, r=0.05, seg=2)
        kiste('dunkel', 0.85, 0.95, -2.349, 1.15, 1.2, -2.34, r=0.005)
        kiste('stahl', 0.9, 1.0, -2.339, 1.1, 1.15, -2.336, r=0.002)
    with ding('vyveska', frei=True, plus=0.004):
        kiste('dunkel', 0.64, 1.35, -2.56, 1.36, 1.62, -2.52, r=0.006)
        bild('vozdukh', (0.66, 1.37, -2.518), (1.34, 1.37, -2.518), (1.34, 1.6, -2.518), (0.66, 1.6, -2.518))
    with ding('shlang', von=(1.6, -1.5), frei=True, plus=0.006):
        ring = [(1.45 + 0.18 * math.sin(a), 0.75 + 0.2 * math.cos(a), -2.5 + 0.01 * a / 6) for a in [i * math.pi / 8 for i in range(33)]]
        rohr('dunkel', ring, 0.022, seg=6)
    with ding('vedro', von=(2.2, -1.4), plus=0.006):
        w.dreh('h_blau', [(0.13, 0), (0.17, 0.3)], 2.0, 0, -2.5, 16, offen=True)
        zylinder('glas', 0.155, 0.01, 2.0, 0.23, -2.5, 16)
        rohr('stahl', [(1.83, 0.3, -2.5), (2.0, 0.5, -2.5), (2.17, 0.3, -2.5)], 0.008, seg=5, rund=0.1)
    with ding('shchetka', von=(2.6, -1.4), frei=True, plus=0.012):
        rohr('h_holz', [(2.1, 0.2, -2.55), (2.42, 1.15, -2.72)], 0.018, seg=8)
        kiste('dunkel', 2.3, 1.12, -2.78, 2.56, 1.19, -2.68, r=0.012)


def preistafel():
    with ding('tablo', von=(10.2, -0.9), plus=0.006):
        for x in (10.35, 11.35):
            kiste('stahl', x - 0.04, 0, -2.9, x + 0.04, 1.3, -2.82, r=0.008)
    with ding('tablo', von=(10.2, -0.9), frei=True):
        kiste('za_gruen', 10.15, 1.15, -2.92, 11.55, 2.9, -2.8, r=0.03)
        bild('tablo', (10.22, 1.2, -2.795), (11.48, 1.2, -2.795), (11.48, 2.8, -2.795), (10.22, 2.8, -2.795))


def beiwerk():
    with ding('urna', von=(7.0, -5.6), plus=0.006):
        w.dreh('za_gruen', [(0.19, 0), (0.22, 0.7), (0.24, 0.74)], 7.1, 0, -6.6, 16, offen=True)
        zylinder('dunkel', 0.19, 0.01, 7.1, 0.6, -6.6, 16)
    with ding('ognetushitel', von=(7.3, -6.2), plus=0.01):
        zylinder('rot', 0.11, 0.5, 7.75, 0.0, -7.6, 16, fase=0.04); zylinder('dunkel', 0.035, 0.09, 7.75, 0.5, -7.6, 10)
        rohr('dunkel', [(7.75, 0.58, -7.6), (7.6, 0.57, -7.55), (7.6, 0.3, -7.52)], 0.012, seg=5, rund=0.05)
    with ding('yashchik', von=(7.4, -6.4)):
        kiste('rot', 7.0, 0, -7.8, 7.5, 0.45, -7.35, r=0.02)
        kiste('h_holz', 7.02, 0.45, -7.78, 7.48, 0.49, -7.37, r=0.01)
    with ding('skameyka', von=(9.3, -5.4)):
        for i in range(3):
            kiste('h_holz', 8.5, 0.43, -6.85 + i * 0.15, 10.1, 0.47, -6.73 + i * 0.15, r=0.006)
        for i in range(2):
            kiste('h_holz', 8.5, 0.62 + i * 0.17, -6.93, 10.1, 0.74 + i * 0.17, -6.9, r=0.006)
        for x in (8.55, 9.99):
            kiste('dunkel', x, 0, -6.9, x + 0.06, 0.43, -6.45, r=0.006); kiste('dunkel', x, 0.43, -6.94, x + 0.06, 0.94, -6.9, r=0.004)
    with ding('fonar', plus=0.006):
        zylinder('dunkel', 0.06, 3.6, 11.65, 0, -5.0, 10)
    with ding('fonar', frei=True, plus=0.01):
        rohr('dunkel', [(11.65, 3.55, -5.0), (11.3, 3.75, -5.0)], 0.035, seg=8)
        kiste('h_schirm', 11.08, 3.64, -5.1, 11.34, 3.78, -4.9, r=0.04)
    with ding('znak', frei=True, plus=0.006):
        zylinder('stahl', 0.03, 1.5, 11.2, 0, -0.7, 8)
        kiste('h_blau', 10.75, 1.45, -0.73, 11.65, 1.77, -0.7, r=0.006)
        bild('vyezd', (10.77, 1.46, -0.695), (11.63, 1.46, -0.695), (11.63, 1.76, -0.695), (10.77, 1.76, -0.695))


def himmel():
    # Ein geschlossener Kasten rings um die Wiese (hinter allen Bäumen): unten trägt boden() „trava“, darüber Himmel – kein Tipp geht ins Leere
    zone('nebo', -6.2, 9.0, -T - 6.2, B + 6.2, 9.3, 4.2)
    for x1, z1, x2, z2 in ((-6.2, -T - 6.2, -6, 4.2), (B + 6, -T - 6.2, B + 6.2, 4.2), (-6, -T - 6.2, B + 6, -T - 6), (-6, 4, B + 6, 4.2)):
        zone('nebo', x1, 1.4, z1, x2, 9.0, z2)


def licht():
    w.sonne((-0.3, -0.7, -0.64), 4.0, (1.0, 0.92, 0.78))
    for x in (2.2, 5.6):
        w.flaechenlicht(x, 3.42, -6.9, 2.2, 1.6, (0, -1, 0), 40, (1.0, 0.97, 0.92))
    w.flaechenlicht(10.0, 2.85, -9.6, 2.8, 1.4, (0, -1, 0), 30, (1.0, 0.94, 0.84))
