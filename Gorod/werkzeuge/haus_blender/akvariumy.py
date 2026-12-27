"""Aquaristikabteilung im GUM (Modul akvariumy), 6,0 × 4,6 m, abgedunkelt: vier leuchtende Becken an der Nordwand, Pflanzenbecken und Zubehör an der
Ostwand, Tür zum Zoogeschäft im Westen. Die Becken haben keine Scheiben (Grafikkarte). Die Fische schwimmen in module/akvariumy/raum3d.js –
ihre Schwimmräume stehen dort und müssen zu BECKEN/UNTEN/OBEN passen."""
import math
import random

import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, kiste, kugel, material, rohr, schlauch, topfpflanze, zylinder

AUGEN = [(0.4, -3.75, 5.7, -0.3)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.04, 0.05, 0.065)
FLAECHEN = kit.flaechen_json
B, T, H = 6.0, 4.6, 2.8
BECKEN = [(0.3, 1.55), (1.7, 2.95), (3.1, 4.35), (4.5, 5.75)]          # x-Spannen: Süßwasser, Goldfische, Meer, Garnelen
UNTEN, OBEN, VORN, HINTEN = 0.86, 1.66, -4.14, -4.58
RND = random.Random(3)


def bau():
    stoffe.alles(); kit.tafel('akvariumy')
    material('aq_wand', '#46607a', 'korn', 0.5, glanz=0.05, rau=0.9)
    material('aq_boden', '#4a5058', 'korn', 0.4, glanz=0.25, rau=0.4)
    material('aq_blau', '#3f9fd8', leuchtet=0.75)
    material('aq_gruen', '#4bb59a', leuchtet=0.65)
    material('aq_meer', '#2c63d0', leuchtet=0.75)
    material('aq_licht', '#dff4ff', leuchtet=1.6)
    material('aq_kies', '#c9a86a', 'korn', 0.15)
    material('aq_sand', '#efe2c0', 'korn', 0.15)
    material('aq_pflanze', '#2f9a4a', doppel=True)
    material('aq_pflanze2', '#86b83a', doppel=True)
    material('aq_koralle', '#f0607a', glanz=0.2, rau=0.5)
    material('aq_koralle2', '#f59a3a', glanz=0.2, rau=0.5)
    material('aq_lila', '#9a5ad0', glanz=0.2, rau=0.5)
    r = Raum(B, T, H, waende='aq_wand', boden='aq_boden', decke='aq_wand', stuck=False, tueren=[('W', -1.9, -0.9, 2.15)])
    r.schalter('W', -0.72, 1.35); r.steckdose('S', 4.9)
    for i, (x1, x2) in enumerate(BECKEN):
        becken(i, x1, x2)
    pflanzenbecken(); zubehoer(); mitte(r); waende(r)
    for x in (1.6, 4.4):
        kit.deckenlampe(x, -2.0, H, r=0.2, art='flach', watt=38, farbe=(0.75, 0.87, 1.0))
    aufhellung(r, 28)


def bild_s(feld, x1, x2, y1, y2, z):
    bild(feld, (x1, y1, z), (x2, y1, z), (x2, y2, z), (x1, y2, z))


def pflanze(wort, x, z, hoch, mat, n=7, von=None):
    with ding(wort, von=von, frei=True):
        for i in range(n):
            dx, dz = RND.uniform(-0.06, 0.06), RND.uniform(-0.03, 0.03)
            h = hoch * RND.uniform(0.55, 1.0); s = RND.uniform(-0.05, 0.05)
            schlauch(mat, [(x + dx, UNTEN + 0.05, z + dz, 0.012), (x + dx + s, UNTEN + 0.05 + h * 0.5, z + dz, 0.02), (x + dx - s * 0.5, UNTEN + 0.05 + h, z + dz, 0.004)], seg=6, flach=0.3)


def becken(i, x1, x2):
    xm = (x1 + x2) / 2; von = (xm, -2.9)
    with ding('tumba', von=von):
        kiste('h_holz_dunkel', x1, 0, -4.59, x2, 0.82, -4.13, r=0.012)
        for a, b in ((x1 + 0.04, xm - 0.012), (xm + 0.012, x2 - 0.04)):
            kiste('dunkel', a, 0.1, -4.131, b, 0.72, -4.12, r=0.006)
            kugel('chrom', 0.015, b - 0.05 if a < xm - 0.3 else a + 0.05, 0.45, -4.11, seg=8, ringe=5)
    with ding('akvarium', von=von, frei=True):                                       # Rahmen
        kiste('dunkel', x1, 0.82, -4.59, x2, UNTEN, -4.12, r=0.004)
        for x in (x1, x2 - 0.028):
            for z in (-4.59, -4.148):
                kiste('dunkel', x, UNTEN + 0.001, z, x + 0.028, OBEN, z + 0.028, r=0.003)
        for a in ((x1 + 0.03, -4.148, x2 - 0.03, -4.12), (x1 + 0.03, -4.59, x2 - 0.03, -4.562)):
            kiste('dunkel', a[0], OBEN - 0.03, a[1], a[2], OBEN, a[3], r=0.003)
    with ding('kryshka', von=von, frei=True):                                         # Deckel mit Lampe
        kiste('h_schwarz' if False else 'dunkel', x1, OBEN + 0.001, -4.59, x2, OBEN + 0.09, -4.12, r=0.02)
    with ding('lampa', von=von, frei=True):
        kiste('aq_licht', x1 + 0.08, OBEN - 0.012, -4.45, x2 - 0.08, OBEN - 0.001, -4.3, r=0)
    hg = ('aq_blau', 'aq_gruen', 'aq_meer', 'aq_gruen')[i]
    with ding('voda', von=von, frei=True):                                            # leuchtende Rückwand
        kiste(hg, x1 + 0.031, UNTEN, -4.585, x2 - 0.031, OBEN - 0.031, -4.565, r=0)
    with ding('pesok' if i == 2 else 'graviy', von=von, frei=True):
        kiste('aq_sand' if i == 2 else 'aq_kies', x1 + 0.031, UNTEN + 0.001, -4.56, x2 - 0.031, UNTEN + 0.05, -4.155, r=0.006)
        for k in range(40):
            kugel('aq_sand' if i == 2 else ('aq_kies', 'h_grau', 'h_rost')[k % 3], 0.016, RND.uniform(x1 + 0.06, x2 - 0.06), UNTEN + 0.052, RND.uniform(-4.5, -4.18), sy=0.6, seg=6, ringe=4)
    with ding('tablichka', von=von, frei=True):
        kiste('chrom', xm - 0.19, 0.672, -4.119, xm + 0.19, 0.806, -4.114, r=0)
        bild_s(('k_presn', 'k_zolot', 'k_more', 'k_krev')[i], xm - 0.18, xm + 0.18, 0.679, 0.799, -4.112)
    if i == 0:
        pflanze('rasteniye', x1 + 0.18, -4.45, 0.6, 'aq_pflanze', 9, von); pflanze('rasteniye', x2 - 0.16, -4.48, 0.45, 'aq_pflanze2', 7, von)
        ast = [[(xm - 0.1, UNTEN + 0.05, -4.4, 0.05), (xm + 0.05, UNTEN + 0.13, -4.4, 0.035), (xm + 0.2, UNTEN + 0.1, -4.36, 0.02), (xm + 0.3, UNTEN + 0.19, -4.34, 0.008)],
               [(xm + 0.04, UNTEN + 0.12, -4.4, 0.02), (xm - 0.02, UNTEN + 0.26, -4.45, 0.007)]]
        for punkte in ast:                                                            # in kurzen Stücken: der Quader liegt sonst über dem Kies
            for p, q in zip(punkte, punkte[1:]):
                for k in range(3):
                    u, v = k / 3, (k + 1) / 3
                    with ding('koryaga', von=von, frei=True, plus=0.0):
                        schlauch('h_holz_dunkel', [tuple(p[j] + (q[j] - p[j]) * u for j in range(4)), tuple(p[j] + (q[j] - p[j]) * v for j in range(4))], seg=8)
    if i == 1:
        with ding('zamok', von=von, frei=True):                                       # Schlösschen
            zx = x1 + 0.3
            kiste('h_grau', zx - 0.1, UNTEN + 0.05, -4.52, zx + 0.1, UNTEN + 0.2, -4.42, r=0.008)
            for d in (-0.11, 0.11):
                zylinder('h_grau', 0.038, 0.24, zx + d, UNTEN + 0.05, -4.47, 10)
                dreh('h_rot', [(0.05, 0), (0.0, 0.08)], zx + d, UNTEN + 0.29, -4.47, 10)
            kiste('dunkel', zx - 0.025, UNTEN + 0.051, -4.419, zx + 0.025, UNTEN + 0.13, -4.415, r=0)
        pflanze('rasteniye', x2 - 0.2, -4.45, 0.4, 'aq_pflanze', 8, von)
    if i == 2:
        with ding('korall', von=von, frei=True):
            for x, m, h in ((x1 + 0.2, 'aq_koralle', 0.3), (x1 + 0.45, 'aq_lila', 0.18), (x2 - 0.22, 'aq_koralle2', 0.24)):
                for k in range(6):
                    a = k * 1.05
                    schlauch(m, [(x, UNTEN + 0.05, -4.45, 0.022), (x + 0.05 * math.cos(a), UNTEN + 0.05 + h * 0.55, -4.45 + 0.03 * math.sin(a), 0.016),
                                 (x + 0.1 * math.cos(a), UNTEN + 0.05 + h * (0.8 + 0.2 * (k % 2)), -4.45 + 0.05 * math.sin(a), 0.011)], seg=6)
        with ding('zvezda', von=von, frei=True):
            sx, sy = x2 - 0.45, UNTEN + 0.13
            for k in range(5):
                a = k * 2 * math.pi / 5 + math.pi / 2
                schlauch('aq_koralle2', [(sx, sy, -4.22, 0.026), (sx + 0.085 * math.cos(a), sy + 0.085 * math.sin(a), -4.22, 0.007)], seg=6)
        with ding('kamen', von=von, frei=True):
            for x, rr in ((xm - 0.02, 0.09), (xm + 0.1, 0.06)):
                kugel('h_grau', rr, x, UNTEN + 0.05 + rr * 0.5, -4.46, sy=0.75, seg=10, ringe=6)
    if i == 3:
        pflanze('rasteniye', x1 + 0.2, -4.44, 0.35, 'aq_pflanze2', 10, von); pflanze('rasteniye', xm + 0.1, -4.46, 0.5, 'aq_pflanze', 8, von); pflanze('rasteniye', x2 - 0.18, -4.42, 0.28, 'aq_pflanze', 8, von)
        with ding('grot', von=von, frei=True):                                        # Tonröhre als Versteck
            zylinder('h_ton', 0.06, 0.09, x2 - 0.45, UNTEN + 0.05, -4.4, 12); kugel('dunkel', 0.042, x2 - 0.45, UNTEN + 0.1, -4.345, sy=0.9, seg=10, ringe=6)
    if i < 3:                                                                         # Luftblasen (bewegt in raum3d.js)
        bx = x1 + (x2 - x1) * (0.88 if i == 2 else 0.08)
        kit.zone('puzyrki', bx - 0.045, UNTEN + 0.06, -4.562, bx + 0.045, OBEN - 0.05, -4.552)
    # Fang-Flächen der Tiere: flache Streifen an der Rückwand, davor schwimmen sie
    tiere = ([('gupi', x1 + 0.1, 1.3, x1 + 0.55, 1.6), ('neon', x1 + 0.6, 1.3, x2 - 0.1, 1.6), ('skalyariya', x1 + 0.3, 1.1, x2 - 0.3, 1.29),
              ('som', x1 + 0.3, UNTEN + 0.06, xm, 1.0), ('ulitka', x2 - 0.3, 1.02, x2 - 0.08, 1.2)],
             [('zolotaya', x1 + 0.1, 1.2, x2 - 0.1, 1.55)],
             [('kloun', x1 + 0.1, 1.25, x2 - 0.1, 1.58)],
             [('krevetka', x1 + 0.1, 1.42, x2 - 0.1, 1.58)])[i]
    for wort, a, ya, b, yb in tiere:
        kit.zone(wort, a, ya, -4.566, b, yb, -4.556)


def pflanzenbecken():
    z1, z2 = -3.3, -2.2
    with ding('tumba', von=(4.4, -2.75)):
        kiste('h_holz_dunkel', B - 0.47, 0, z1, B - 0.01, 0.7, z2, r=0.012)
    with ding('vanna', von=(4.4, -2.75), frei=True):                                  # offene Wanne mit Wasserpflanzen
        for a in ((B - 0.47, z1, B - 0.44, z2), (B - 0.04, z1, B - 0.01, z2), (B - 0.439, z1, B - 0.041, z1 + 0.03), (B - 0.439, z2 - 0.03, B - 0.041, z2)):
            kiste('dunkel', a[0], 0.701, a[1], a[2], 0.92, a[3], r=0.004)
    with ding('voda', von=(4.4, -2.75), frei=True):
        kiste('aq_gruen', B - 0.439, 0.701, z1 + 0.031, B - 0.041, 0.76, z2 - 0.031, r=0)
    with ding('vodorosli', von=(4.4, -2.75), frei=True):
        for k in range(46):
            x, z = RND.uniform(B - 0.4, B - 0.09), RND.uniform(z1 + 0.08, z2 - 0.08)
            h = RND.uniform(0.12, 0.34); m = 'aq_pflanze' if k % 3 else 'aq_pflanze2'
            schlauch(m, [(x, 0.76, z, 0.008), (x + RND.uniform(-0.04, 0.04), 0.76 + h * 0.6, z, 0.018), (x + RND.uniform(-0.05, 0.05), 0.76 + h, z + RND.uniform(-0.04, 0.04), 0.003)], seg=5, flach=0.3)


def zubehoer():
    x1, x2, z1, z2 = B - 0.4, B - 0.01, -1.85, -0.2
    for z in (z1, z2 - 0.03):
        with ding('stellazh', von=(4.3, -1.0), plus=0.002):
            kiste('h_holz', x1, 0, z, x2, 1.9, z + 0.03, r=0.004)
    for y in (0.1, 0.62, 1.14, 1.66):
        with ding('polka', von=(4.3, -1.0), frei=y > 0.3, plus=0.002):
            kiste('h_eiche', x1 + 0.004, y, z1 + 0.028, x2 - 0.004, y + 0.03, z2 - 0.028, r=0.003)
    xm = B - 0.21
    with ding('filtr', von=(4.4, -1.4), frei=True):
        for z in (-1.66, -1.45):
            zylinder('dunkel', 0.08, 0.26, xm, 1.17, z, 14, fase=0.015); zylinder('h_blau', 0.082, 0.05, xm, 1.43, z, 14)
            rohr('chrom', [(xm - 0.03, 1.48, z), (xm - 0.03, 1.55, z), (xm - 0.14, 1.55, z)], 0.012, seg=6, rund=0.03)
    with ding('nasos', von=(4.4, -0.8), frei=True):
        for z in (-1.1, -0.86):
            kiste('h_grau', xm - 0.09, 1.17, z, xm + 0.07, 1.3, z + 0.18, r=0.03, seg=2); kugel('h_blau', 0.035, xm - 0.09, 1.235, z + 0.09, seg=10, ringe=6)
    with ding('obogrevatel', von=(4.4, -0.6), frei=True):
        for z in (-0.5, -0.4, -0.3):
            zylinder('chrom', 0.022, 0.3, xm, 1.17, z, 10); zylinder('h_rot', 0.028, 0.06, xm, 1.47, z, 10)
    with ding('termometr', von=(4.4, -0.8), frei=True):
        for z in (-1.0, -0.88, -0.76):
            kiste('h_lack', xm - 0.02, 1.691, z, xm, 1.93, z + 0.05, r=0.006); rohr('h_rot', [(xm - 0.024, 1.71, z + 0.025), (xm - 0.024, 1.84, z + 0.025)], 0.006, seg=6); kugel('h_rot', 0.012, xm - 0.024, 1.712, z + 0.025, seg=8, ringe=5)
    with ding('testy', von=(4.4, -1.4), frei=True):                                   # Wassertests
        kiste('h_lack', xm - 0.1, 1.691, -1.7, xm + 0.1, 1.73, -1.3, r=0.006)
        for k in range(6):
            zylinder(('aq_koralle', 'aq_lila', 'aq_pflanze2', 'h_senf', 'h_blau', 'h_rot')[k], 0.022, 0.13, xm, 1.731, -1.65 + k * 0.065, 8); zylinder('weiss', 0.014, 0.025, xm, 1.862, -1.65 + k * 0.065, 8)
    with ding('korm_ryb', von=(4.4, -0.8), frei=True):
        for k in range(4):
            z = -1.15 + k * 0.2
            zylinder('h_senf', 0.06, 0.17, xm, 0.65, z, 14); zylinder('h_rot', 0.062, 0.035, xm, 0.821, z, 14)
            bild('korm_ryb', (xm - 0.062, 0.665, z - 0.04), (xm - 0.062, 0.665, z + 0.04), (xm - 0.062, 0.8, z + 0.04), (xm - 0.062, 0.8, z - 0.04))
    with ding('sredstvo', von=(4.4, -1.4), frei=True):                                # Wasseraufbereiter
        for k in range(3):
            z = -1.7 + k * 0.13
            zylinder('h_petrol', 0.045, 0.2, xm, 0.65, z, 12, fase=0.015); zylinder('weiss', 0.02, 0.045, xm, 0.851, z, 8)
    with ding('meshok', von=(4.4, -1.4), frei=True):                                  # Kiessäcke unten
        for z, m in ((-1.78, 'aq_kies'), (-1.34, 'h_grau'), (-0.9, 'aq_sand')):
            kiste(m, x1 + 0.04, 0.131, z, x2 - 0.04, 0.44, z + 0.36, r=0.08, seg=2)
    with ding('vedro', von=(4.3, -0.7), frei=True):
        dreh('h_blau', [(0.11, 0), (0.145, 0.27), (0.132, 0.27), (0.1, 0.02), (0, 0.02)], xm - 0.02, 0.131, -0.37, 16, scharf=50)
    with ding('sachok', von=(4.2, -2.0), frei=True):                                  # Kescher hängen am Regal
        for k, z in enumerate((-2.0, -1.93)):
            x, y = x1 + 0.1 + k * 0.14, 1.25 - k * 0.12
            rohr('h_grau', [(x, 1.75, z), (x, y, z)], 0.008, seg=6)
            rohr('h_blau', [(x + 0.07 * math.sin(j * 0.524), y - 0.07 + 0.07 * math.cos(j * 0.524), z) for j in range(13)], 0.007, seg=5)
            for j in range(-2, 3):
                rohr('h_creme', [(x + j * 0.025, y - 0.01, z), (x + j * 0.01, y - 0.19, z)], 0.0025, seg=4)


def mitte(r):
    with ding('skameyka', von=(3.0, -1.0)):
        kiste('h_eiche', 2.35, 0.4, -2.45, 3.75, 0.46, -2.05, r=0.02)
        for x in (2.45, 3.57):
            kiste('h_holz_dunkel', x, 0, -2.4, x + 0.08, 0.399, -2.1, r=0.008)
    with ding('prilavok', von=(1.8, -1.6)):
        kiste('h_holz_dunkel', 0.9, 0.02, -0.75, 2.0, 0.92, -0.3, r=0.012)
        kiste('h_eiche', 0.86, 0.921, -0.79, 2.04, 0.96, -0.26, r=0.01)
    with ding('kassa', von=(1.8, -1.8), frei=True):
        kiste('dunkel', 1.05, 0.961, -0.65, 1.4, 1.04, -0.4, r=0.02); kiste('h_grau', 1.1, 1.041, -0.5, 1.35, 1.22, -0.43, r=0.012)
    with ding('paket', von=(1.8, -1.8), frei=True):                                   # Fischbeutel mit Wasser
        dreh('aq_blau', [(0.05, 0), (0.095, 0.05), (0.08, 0.13), (0.03, 0.19)], 1.7, 0.961, -0.55, 14)
        dreh('h_lack', [(0.03, 0.19), (0.05, 0.25)], 1.7, 0.961, -0.55, 14, offen=True); rohr('h_rot', [(1.66, 1.152, -0.55), (1.74, 1.152, -0.55)], 0.012, seg=6)
    with ding('kovrik', frei=True):
        kiste('h_petrol', 0.15, 0.001, -1.9, 0.75, 0.012, -0.9, r=0)


def waende(r):
    with ding('vyveska', von=(3.0, -2.6), frei=True):
        kiste('h_holz_dunkel', 1.5, 2.15, -T + 0.001, 4.5, 2.66, -T + 0.03, r=0.01)
        bild_s('vyveska', 1.56, 4.44, 2.17, 2.64, -T + 0.033)
    with ding('plakat', von=(1.8, -2.9), frei=True):
        kiste('chrom', 0.001, 1.14, -3.5, 0.014, 2.06, -2.78, r=0.004)
        x = 0.018
        bild('plakat', (x, 1.16, -2.8), (x, 1.16, -3.48), (x, 2.04, -3.48), (x, 2.04, -2.8))
    with ding('kalendar', von=(1.8, -2.4), frei=True):
        x = 0.012
        bild('kalendar', (x, 1.25, -2.15), (x, 1.25, -2.55), (x, 1.72, -2.55), (x, 1.72, -2.15))
    r.bild('kartina', 'S', 3.4, 1.65, 1.1, 0.72, wort='kartina', rahmen='h_holz')
    with ding('chasy', von=(1.6, -1.8), frei=True):
        z = -0.012
        bild('cifer', (1.6, 1.85, z), (1.2, 1.85, z), (1.2, 2.25, z), (1.6, 2.25, z))
    topfpflanze(0.3, 0, -0.35, 1.0, wort='tsvetok', topf='h_ton', art='baum', r=0.14, von=(1.6, -1.4))
    with ding('shlang', von=(3.8, -1.4), frei=True):                                  # aufgerollter Schlauch an der Südwand
        rohr('h_gruen', [(4.55 + (0.19 - j * 0.0012) * math.cos(j * 0.524), 1.2 + (0.19 - j * 0.0012) * math.sin(j * 0.524), -0.05 - j * 0.0006) for j in range(40)], 0.018, seg=6)
        kiste('h_holz', 4.5, 1.36, -0.03, 4.6, 1.42, -0.001, r=0.004)
    with ding('provod', von=(4.3, -3.4), frei=True):                                  # Kabel neben den Becken
        rohr('dunkel', [(5.77, OBEN, -4.55), (5.9, OBEN - 0.1, -4.55), (5.9, 0.35, -4.55), (5.96, 0.2, -4.4)], 0.012, seg=6, rund=0.08)
