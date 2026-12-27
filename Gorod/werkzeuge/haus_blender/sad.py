"""Sommergarten (Modul sad), 11 × 9 m: Hausfassade im Westen mit Terrasse, Zaun ringsum, Pool und Liegestuhl im Osten,
Apfelbaum und Bank im Norden, Schaukel und Gewächshaus im Nordwesten."""
import math
import random

import bmesh
from mathutils import Vector

import eng
import kit
import stoffe
import werkstatt as w
from kit import bild, blatt, ding, dreh_bild, gruppe, kiste, kugel, material, rohr, schlauch, zone, zylinder

B, T = 11.0, 9.0
AUGEN = [(0.4, -8.6, 10.6, -0.4)]
RASTER = 0.9
MITTEL = 0.6
WELT = (0.75, 0.85, 1.05)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
GROB = {'h_gras': 0.55, 'h_pflaster': 0.6, 'sa_aussen': 0.06, 'h_dielen': 0.6}
ZUF = random.Random(23)


def bau():
    stoffe.alles(); kit.tafel('sad')
    material('sa_putz', '#f1d9a8', 'korn', 0.6, glanz=0.05, rau=0.9)
    material('sa_zaun', '#e9e2cf', 'holz', 0.6, glanz=0.2, rau=0.6)
    material('sa_wasser', '#48b4d6', glanz=1.0, rau=0.05)
    material('sa_pool', '#2f79b0', glanz=0.5, rau=0.4)
    material('sa_aussen', '#7ba455', 'gras', 1.6, laengs=False)
    kit.draussen(B, T, 5.5)
    boden(); zaun(); hausfassade(); terrasse(); mangal(); pool(); liegestuhl(); apfelbaum(); bank(); schaukel()
    gewaechshaus(); beete(); blumen(); geraete(); tiere(); ferne(); himmel()
    w.sonne((-0.36, -0.72, -0.56), 3.8, (1.0, 0.92, 0.76))


def kacheln(mat, x1, z1, x2, z2, y, n=1.2):
    nx, nz = max(1, round((x2 - x1) / n)), max(1, round((z2 - z1) / n))
    for i in range(nx):
        for j in range(nz):
            w.flaeche(mat, x1 + (x2 - x1) * i / nx, z1 + (z2 - z1) * j / nz, x1 + (x2 - x1) * (i + 1) / nx, z1 + (z2 - z1) * (j + 1) / nz, y)


def busch(x, y, z, r, mat='h_blatt', blaetter=60, mat2='h_blatt_dunkel'):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r * 0.68)
    for v in bm.verts:
        v.co *= 0.7 + 0.6 * ZUF.random()
        v.co += Vector((x, y, z))
    w.fertig(bm, mat2, scharf=80)
    for i in range(blaetter):
        h = 1 - 2 * (i + 0.5) / blaetter
        a = i * 2.39996
        q = math.sqrt(1 - h * h)
        p = Vector((math.sin(a) * q, h, math.cos(a) * q)) * r * (0.74 + 0.36 * ZUF.random())
        blatt(x + p.x, y + p.y, z + p.z, math.degrees(a) + ZUF.uniform(-40, 40), min(0.26, r * 0.44), min(0.15, r * 0.28), hebung=ZUF.uniform(-0.2, 0.7), bogen=0.6,
              mat=mat if i % 3 else mat2, teile=2)


def buschel(x, z, h, mat='h_blatt', n=8, y=0.0):
    for i in range(n):
        blatt(x + 0.03 * math.sin(i), y, z + 0.03 * math.cos(i), i * 137.5, h * (0.6 + 0.4 * ZUF.random()), 0.022, hebung=2.0, bogen=1.2, mat=mat, teile=2)


def bluete(x, z, h, farbe, r=0.05, y=0.0):
    rohr('h_blatt_dunkel', [(x, y, z), (x + 0.012, y + h, z)], 0.006, seg=3)
    kugel(farbe, r, x + 0.012, y + h + r * 0.3, z, sy=0.5, seg=8, ringe=4)
    kugel('gelb' if farbe != 'gelb' else 'h_leder', r * 0.35, x + 0.012, y + h + r * 0.75, z, seg=5, ringe=2)


# ------------------------------------------------------------------ Boden, Zaun, Haus
def boden():
    kacheln('h_gras', 0, -T, B, 0, 0.0)
    for x1, z1, x2, z2 in ((-3, -T - 3, B + 3, -T), (-3, 0, B + 3, 3), (B, -T, B + 3, 0), (-3, -T, 0, 0)):
        with ding('trava', frei=True, plus=0.001):
            kacheln('sa_aussen', x1, z1, x2, z2, -0.015, n=3.0)
    for i in range(26):                                                                  # Trittplatten: der Weg
        z = -0.25 - i * 0.33
        x = 5.2 + 0.22 * math.sin(i * 0.33)
        kiste('h_pflaster', x - 0.45, 0.001, z - 0.14, x + 0.45, 0.022, z + 0.14, r=0.012)
    for i in range(90):
        x, z = ZUF.uniform(0.3, B - 0.3), ZUF.uniform(-T + 0.3, -0.3)
        if 4.4 < x < 6.0 or (7.1 < x < 10.1 and -4.0 < z < -1.2) or x < 2.6 and -5.8 < z < -0.6 or any(   # kein Gras in Beeten und unter Möbeln
                x1 - 0.3 < x < x2 + 0.3 and z1 - 0.3 < z < z2 + 0.3 for x1, z1, x2, z2 in
                ((2.9, -8.8, 4.6, -3.5), (7.2, -5.9, 10.0, -3.9), (7.7, -7.3, 10.4, -5.8), (8.3, -8.0, 10.2, -6.8), (1.5, -7.3, 3.6, -6.1), (5.9, -6.8, 7.3, -6.1))):
            continue
        with ding('trava', frei=True):
            buschel(x, z, ZUF.uniform(0.09, 0.16), n=6)


def zaunstueck(x1, z1, x2, z2):
    """Lattenzaun mit spitzen Latten von (x1, z1) bis (x2, z2) (achsparallel)."""
    lang = math.hypot(x2 - x1, z2 - z1)
    n = int(lang / 0.17)
    quer = abs(z2 - z1) < 0.01
    with ding('zabor', frei=False, plus=0.002):
        for i in range(n):
            t = (i + 0.5) / n
            x, z = x1 + (x2 - x1) * t, z1 + (z2 - z1) * t
            h = 1.15
            if quer:
                kiste('sa_zaun', x - 0.055, 0.05, z - 0.014, x + 0.055, h, z + 0.014, r=0)
                kiste('sa_zaun', x - 0.035, h - 0.002, z - 0.012, x + 0.035, h + 0.06, z + 0.012, r=0)
            else:
                kiste('sa_zaun', x - 0.014, 0.05, z - 0.055, x + 0.014, h, z + 0.055, r=0)
                kiste('sa_zaun', x - 0.012, h - 0.002, z - 0.035, x + 0.012, h + 0.06, z + 0.035, r=0)
        for y in (0.32, 0.88):
            if quer:
                kiste('h_holz', x1, y, z1 - 0.045, x2, y + 0.07, z1 - 0.016, r=0)
            else:
                kiste('h_holz', x1 - 0.045, y, min(z1, z2), x1 - 0.016, y + 0.07, max(z1, z2), r=0)


def zaun():
    zaunstueck(0.02, -T + 0.05, B - 0.02, -T + 0.05)
    zaunstueck(B - 0.05, -T + 0.1, B - 0.05, -0.1)
    zaunstueck(0.02, -0.05, 4.55, -0.05)
    zaunstueck(5.85, -0.05, B - 0.02, -0.05)
    for x, z in ((4.55, -0.05), (5.85, -0.05), (B - 0.05, -T + 0.05), (B - 0.05, -0.05), (0.04, -T + 0.05), (0.04, -0.05)):
        with ding('zabor', plus=0.002):
            kiste('h_holz_dunkel', x - 0.06, 0, z - 0.06, x + 0.06, 1.38, z + 0.06, r=0.02)
            kugel('h_holz_dunkel', 0.07, x, 1.42, z, seg=8, ringe=5)
    with ding('kalitka', von=(5.2, -1.6)):
        for i in range(7):
            x = 4.66 + i * 0.163
            kiste('h_holz', x, 0.08, -0.06, x + 0.12, 1.0 + 0.16 * math.sin(i / 6 * math.pi), -0.03, r=0.012)
        for y in (0.28, 0.8):
            kiste('h_holz_dunkel', 4.64, y, -0.085, 5.8, y + 0.08, -0.062, r=0.006)
        kugel('stahl', 0.03, 5.68, 0.7, -0.1)


def hausfassade():
    H = 3.3
    # Wand in Streifen, damit Fensterlöcher nicht nötig sind: die Fenster sitzen vor der Wand
    with ding('stena', frei=False):
        for a in range(6):
            z1 = -T + a * T / 6
            kiste('sa_putz', -0.22, 0.0, z1 + 0.001, 0.0, H, z1 + T / 6, r=0)
    kiste('h_ziegel', -0.02, 0, -T, 0.012, 0.35, 0, r=0)
    with ding('krysha', frei=True):
        for a in range(6):
            z1 = -T - 0.1 + a * (T + 0.2) / 6
            kiste('h_rost', -0.6, H, z1 + 0.001, 0.42, H + 0.12, z1 + (T + 0.2) / 6, r=0.015)
        for i in range(30):
            z = -T - 0.05 + i * 0.31
            kiste('h_rot', -0.6, H + 0.1, z, 0.45, H + 0.18, z + 0.13, r=0.025)
    for z1, z2 in ((-6.0, -4.8), (-1.85, -0.85), (-8.3, -7.3)):
        with ding('okno', frei=True, plus=0.006):
            kiste('weiss', 0.0, 0.95, z1 - 0.09, 0.05, 2.35, z2 + 0.09, r=0.01)
            bild('fenster', (0.052, 1.03, z2), (0.052, 1.03, z1), (0.052, 2.27, z1), (0.052, 2.27, z2))
            kiste('weiss', 0.05, 1.03, (z1 + z2) / 2 - 0.02, 0.072, 2.27, (z1 + z2) / 2 + 0.02, r=0.004)
            kiste('weiss', 0.05, 1.82, z1, 0.072, 1.86, z2, r=0.004)
            kiste('weiss', 0.0, 0.9, z1 - 0.14, 0.14, 0.95, z2 + 0.14, r=0.012)
        for z, s in ((z1 - 0.12, -1), (z2 + 0.12, 1)):                                    # blaue Fensterläden
            with ding('stavni', frei=True):
                kiste('h_blau', 0.002, 0.98, z - 0.02 if s > 0 else z - 0.32, 0.035, 2.32, z + 0.32 if s > 0 else z + 0.02, r=0.006)
                for y in (1.12, 1.5, 2.0):
                    kiste('h_waesche', 0.035, y, z + 0.01 if s > 0 else z - 0.29, 0.045, y + 0.05, z + 0.29 if s > 0 else z - 0.01, r=0.002)
    with ding('dver', von=(1.6, -2.9)):
        kiste('weiss', 0.0, 0.0, -3.56, 0.05, 2.38, -2.42, r=0.008)
        kiste('h_holz_dunkel', 0.05, 0.05, -3.48, 0.075, 2.3, -2.5, r=0.008)
        for y1, y2 in ((0.25, 0.95), (1.2, 1.65)):
            kiste('h_holz', 0.075, y1, -3.36, 0.09, y2, -2.62, r=0.008)
        kiste('weiss', 0.075, 1.8, -3.25, 0.085, 2.15, -2.73, r=0.004)
        kugel('messing', 0.04, 0.11, 1.05, -2.62)
    with ding('fonar', frei=True):
        kiste('dunkel', 0.0, 2.05, -3.83, 0.12, 2.09, -3.79, r=0.004)
        kiste('dunkel', 0.07, 1.78, -3.88, 0.19, 1.82, -3.74, r=0.004); kiste('dunkel', 0.06, 2.0, -3.9, 0.2, 2.06, -3.72, r=0.012)
        kiste('h_schirm', 0.09, 1.82, -3.86, 0.17, 2.0, -3.76, r=0.01)


def terrasse():
    with ding('terrasa', frei=True, plus=0.001):
        for i in range(13):
            x = 0.015 + i * 0.188
            kiste('h_dielen', x, 0.001, -5.7, x + 0.181, 0.075, -0.75, r=0.006)
    xm, zm = 1.35, -4.55
    with ding('stol', von=(2.6, -3.4)):
        zylinder('h_holz', 0.04, 0.72, xm, 0.075, zm, 10)
        zylinder('dunkel', 0.28, 0.03, xm, 0.076, zm, 18)
    with ding('stol', von=(2.6, -3.4)):
        kiste('h_holz', xm - 0.55, 0.77, zm - 0.45, xm + 0.55, 0.81, zm + 0.45, r=0.012)
        bild('decke', (xm - 0.565, 0.812, zm + 0.465), (xm + 0.565, 0.812, zm + 0.465), (xm + 0.565, 0.812, zm - 0.465), (xm - 0.565, 0.812, zm - 0.465))
        for z, d in ((zm + 0.465, 1),):
            bild('decke', (xm - 0.56, 0.66, z), (xm + 0.56, 0.66, z), (xm + 0.56, 0.812, z), (xm - 0.56, 0.812, z))
        bild('decke', (xm + 0.56, 0.66, zm - 0.465), (xm - 0.56, 0.66, zm - 0.465), (xm - 0.56, 0.812, zm - 0.465), (xm + 0.56, 0.812, zm - 0.465))
        bild('decke', (xm - 0.565, 0.66, zm - 0.46), (xm - 0.565, 0.66, zm + 0.46), (xm - 0.565, 0.812, zm + 0.46), (xm - 0.565, 0.812, zm - 0.46))
        bild('decke', (xm + 0.565, 0.66, zm + 0.46), (xm + 0.565, 0.66, zm - 0.46), (xm + 0.565, 0.812, zm - 0.46), (xm + 0.565, 0.812, zm + 0.46))
    with ding('samovar', von=(2.6, -3.4), frei=True, plus=0.01):
        x, z, y = xm - 0.18, zm - 0.12, 0.813
        w.dreh('messing', [(0.11, 0), (0.1, 0.025), (0.045, 0.045), (0.06, 0.07), (0.15, 0.12), (0.17, 0.2), (0.15, 0.31), (0.09, 0.34), (0.05, 0.37), (0.07, 0.4), (0.075, 0.43), (0.0, 0.45)], x, y, z, 20)
        for s in (-1, 1):
            rohr('messing', [(x + s * 0.16, y + 0.27, z), (x + s * 0.23, y + 0.27, z), (x + s * 0.23, y + 0.17, z), (x + s * 0.16, y + 0.17, z)], 0.012, seg=6, rund=0.03)
        rohr('messing', [(x, y + 0.14, z + 0.16), (x, y + 0.13, z + 0.24), (x, y + 0.09, z + 0.25)], 0.012, seg=6, rund=0.02)
        kugel('dunkel', 0.028, x, y + 0.47, z, seg=8, ringe=5)
    for x, z in ((xm + 0.3, zm + 0.16), (xm + 0.12, zm - 0.26)):
        with ding('chashka', von=(2.6, -3.4), frei=True, plus=0.015):
            zylinder('porzellan', 0.09, 0.008, x, 0.813, z, 14)
            w.dreh('porzellan', [(0.02, 0.008), (0.045, 0.02), (0.055, 0.09), (0.047, 0.09), (0.038, 0.03), (0, 0.028)], x, 0.813, z, 14)
            zylinder('tee', 0.045, 0.004, x, 0.884, z, 12)
            rohr('porzellan', [(x + 0.05, 0.885, z), (x + 0.083, 0.875, z), (x + 0.075, 0.845, z), (x + 0.042, 0.84, z)], 0.007, seg=5, rund=0.015)
    for x, z, ry in ((2.15, -4.55, -90), (1.35, -5.3, 0)):
        kit.stuhl('h_holz', x, z, ry, sitz='h_blau', wort='stul', y=0.5, von=(2.7, -3.6))


def mangal():
    x, z = 3.35, -1.7
    with ding('mangal', von=(3.4, -3.1)):
        kiste('dunkel', x - 0.42, 0.62, z - 0.18, x + 0.42, 0.66, z + 0.18, r=0.006)
        for a, b in ((z - 0.19, z - 0.165), (z + 0.165, z + 0.19)):
            kiste('dunkel', x - 0.43, 0.655, a, x + 0.43, 0.8, b, r=0.004)
        for a, b in ((x - 0.43, x - 0.405), (x + 0.405, x + 0.43)):
            kiste('dunkel', a, 0.655, z - 0.17, b, 0.8, z + 0.17, r=0.004)
        for dx in (-0.37, 0.37):
            for dz in (-0.14, 0.14):
                rohr('dunkel', [(x + dx, 0.63, z + dz), (x + dx * 1.12, 0.01, z + dz * 1.25)], 0.018, seg=6)
    with ding('ugli', von=(3.4, -3.1), frei=True):
        for i in range(34):
            a, b = x + ZUF.uniform(-0.36, 0.36), z + ZUF.uniform(-0.13, 0.13)
            kugel('h_glut' if i % 3 == 0 else 'gummi', ZUF.uniform(0.028, 0.045), a, 0.735, b, sy=0.9, seg=6, ringe=4)
    for i in range(6):
        with ding('shashlyk', von=(3.4, -3.1), frei=True, plus=0.004):
            a = x - 0.3 + i * 0.12
            rohr('stahl', [(a, 0.815, z - 0.24), (a, 0.815, z + 0.3)], 0.006, seg=4)
            for k, m in enumerate(('h_leder', 'h_leder', 'rot', 'h_leder', 'h_senf', 'h_leder')):
                kiste(m, a - 0.03, 0.792, z - 0.16 + k * 0.058, a + 0.03, 0.84, z - 0.11 + k * 0.058, r=0.016)
    with ding('drova', von=(3.4, -3.1)):
        for i, (dx, y) in enumerate(((0, 0.07), (0.15, 0.07), (0.3, 0.07), (0.075, 0.19), (0.225, 0.19))):
            rohr('h_rinde', [(2.72 + dx - 0.15, y, -1.05), (2.72 + dx - 0.15, y, -0.62)], 0.068, seg=9)
            rohr('h_eiche', [(2.72 + dx - 0.15, y, -1.053), (2.72 + dx - 0.15, y, -1.048)], 0.052, seg=9)


def pool():
    x, z, r = 8.6, -2.55, 1.35
    with ding('bassein', von=(6.4, -1.5)):
        w.dreh('sa_pool', [(r, 0.0), (r, 0.62)], x, 0, z, 36, offen=True)
        w.dreh('weiss', [(r - 0.07, 0.62), (r + 0.06, 0.62), (r + 0.06, 0.68), (r - 0.07, 0.68), (r - 0.07, 0.62)], x, 0, z, 36, offen=True)
        w.dreh('sa_pool', [(r - 0.05, 0.62), (r - 0.05, 0.2)], x, 0, z, 36, offen=True)
        for i in range(12):
            a = i * math.pi / 6
            rohr('weiss', [(x + (r + 0.02) * math.cos(a), 0.0, z + (r + 0.02) * math.sin(a)), (x + (r + 0.02) * math.cos(a), 0.62, z + (r + 0.02) * math.sin(a))], 0.022, seg=5)
    with ding('voda', von=(6.4, -1.5), frei=True, plus=0.0):
        w.dreh('sa_wasser', [(r - 0.05, 0.55), (0.0, 0.551)], x, 0, z, 36, offen=True)
    with ding('krug', von=(6.4, -1.5), frei=True):
        w.dreh('rot', [(0.19, 0.555), (0.29, 0.555), (0.32, 0.6), (0.29, 0.65), (0.19, 0.65), (0.16, 0.6), (0.19, 0.555)], x + 0.45, 0, z + 0.35, 20, offen=True)
        for i in range(4):
            a = i * math.pi / 2 + 0.4
            kugel('weiss', 0.07, x + 0.45 + 0.245 * math.cos(a), 0.62, z + 0.35 + 0.245 * math.sin(a), sy=0.8, seg=8, ringe=5)
    with ding('utochka', von=(6.4, -1.5), frei=True, plus=0.02):
        a, b = x - 0.45, z - 0.2
        kugel('gelb', 0.11, a, 0.62, b, sy=0.7, seg=12, ringe=8); kugel('gelb', 0.065, a - 0.06, 0.72, b, seg=10, ringe=6)
        kiste('rot', a - 0.16, 0.705, b - 0.022, a - 0.11, 0.73, b + 0.022, r=0.008); kugel('dunkel', 0.01, a - 0.08, 0.745, b + 0.055, seg=5, ringe=4)
    with ding('lesenka', von=(6.4, -1.5), frei=True):
        for dz in (-0.22, 0.22):
            rohr('chrom', [(x - r - 0.28, 0.0, z + dz), (x - r - 0.05, 0.9, z + dz), (x - r + 0.2, 0.9, z + dz), (x - r + 0.22, 0.5, z + dz)], 0.022, seg=7, rund=0.1)
        for y in (0.18, 0.42):
            kiste('weiss', x - r - 0.33 + y * 0.26, y, z - 0.22, x - r - 0.19 + y * 0.26, y + 0.03, z + 0.22, r=0.006)


def liegestuhl():
    x, z = 8.3, -5.15
    with ding('shezlong', von=(7.0, -4.3)):
        for dx in (-0.36, 0.36):
            rohr('h_holz', [(x + dx, 0.0, z - 0.45), (x + dx, 0.34, z - 0.1), (x + dx, 0.34, z + 0.75), (x + dx, 0.0, z + 0.82)], 0.028, seg=6, rund=0.08)
            rohr('h_holz', [(x + dx, 0.32, z - 0.02), (x + dx, 1.02, z - 0.62)], 0.028, seg=6)
            rohr('h_holz', [(x + dx, 0.0, z + 0.05), (x + dx, 0.55, z - 0.22)], 0.022, seg=6)
    with ding('shezlong', von=(7.0, -4.3), frei=True):
        bild('streifen', (x - 0.33, 0.36, z + 0.73), (x + 0.33, 0.36, z + 0.73), (x + 0.33, 0.34, z + 0.0), (x - 0.33, 0.34, z + 0.0))
        bild('streifen', (x - 0.33, 0.34, z), (x + 0.33, 0.34, z), (x + 0.33, 1.02, z - 0.6), (x - 0.33, 1.02, z - 0.6))
        bild('streifen', (x - 0.33, 0.333, z + 0.0), (x + 0.33, 0.333, z + 0.0), (x + 0.33, 0.353, z + 0.73), (x - 0.33, 0.353, z + 0.73))
        bild('streifen', (x + 0.33, 0.334, z - 0.006), (x - 0.33, 0.334, z - 0.006), (x - 0.33, 1.014, z - 0.606), (x + 0.33, 1.014, z - 0.606))
        w.polster('h_waesche', x - 0.22, 0.88, z - 0.55, x + 0.22, 1.02, z - 0.44, r=0.05, fein=2)
    px, pz = 9.35, -5.35
    with ding('zont', von=(7.4, -4.0), frei=True):
        rohr('weiss', [(px, 0.0, pz), (px, 2.15, pz)], 0.025, seg=8)
        zylinder('dunkel', 0.2, 0.06, px, 0.0, pz, 16)
    with ding('zont', von=(7.4, -4.0), frei=True, plus=0.0):
        n, r, y0, y1 = 10, 1.05, 1.95, 2.35
        for i in range(n):
            a, b = i * 2 * math.pi / n, (i + 1) * 2 * math.pi / n
            m = ('h_rost', 'h_creme')[i % 2]
            bm = bmesh.new()
            oben = bm.verts.new((px, y1, pz))
            mitte_a = bm.verts.new((px + 0.65 * r * math.cos(a), y1 - 0.13, pz + 0.65 * r * math.sin(a)))
            mitte_b = bm.verts.new((px + 0.65 * r * math.cos(b), y1 - 0.13, pz + 0.65 * r * math.sin(b)))
            ua = bm.verts.new((px + r * math.cos(a), y0, pz + r * math.sin(a)))
            ub = bm.verts.new((px + r * math.cos(b), y0, pz + r * math.sin(b)))
            bm.faces.new((oben, mitte_b, mitte_a)); bm.faces.new((mitte_a, mitte_b, ub, ua))
            w.fertig(bm, m, scharf=80)
            bm = bmesh.new()                                                       # Unterseite des Schirms (von unten gesehen)
            def p(rr, q, yy):
                return bm.verts.new((px + rr * r * math.cos(q), yy - (0.008 if rr < 1 else 0.0), pz + rr * r * math.sin(q)))
            o, ma, mb, ea, eb = p(0, 0, y1), p(0.65, a, y1 - 0.13), p(0.65, b, y1 - 0.13), p(1, a, y0), p(1, b, y0)
            bm.faces.new((o, ma, mb)); bm.faces.new((ma, ea, eb, mb))
            w.fertig(bm, m, scharf=80)
        kugel('weiss', 0.05, px, y1 + 0.03, pz)
    with ding('polotentse', von=(7.0, -4.3), frei=True):
        kiste('h_frottee', 9.05, 0.012, -4.45, 9.75, 0.035, -3.95, r=0.008)
        for i in range(3):
            kiste('h_blau', 9.05, 0.035, -4.38 + i * 0.15, 9.75, 0.037, -4.31 + i * 0.15, r=0)


def apfel(x, y, z, r=0.06):
    dreh_bild('apfel', [(0.001, 0), (r * 0.75, r * 0.15), (r, r * 0.8), (r * 0.9, r * 1.5), (r * 0.45, r * 1.82), (0.001, r * 1.68)], x, y - r, z, 7)


def apfelbaum():
    x, z = 9.2, -7.4
    with ding('yablonya', von=(7.8, -6.0)):
        rohr('h_rinde', [(x, 0, z), (x + 0.04, 0.8, z + 0.02), (x - 0.02, 1.7, z), (x + 0.1, 2.4, z - 0.1)], 0.16, seg=10, rund=0.3)
        rohr('h_rinde', [(x, 1.5, z), (x - 0.55, 2.2, z + 0.25), (x - 0.9, 2.45, z + 0.5)], 0.07, seg=8, rund=0.2)
        rohr('h_rinde', [(x, 1.75, z), (x + 0.55, 2.3, z + 0.35), (x + 0.8, 2.6, z + 0.5)], 0.06, seg=7, rund=0.2)
    kronen = ((9.2, 3.0, -7.4, 0.95), (8.2, 2.65, -7.0, 0.65), (10.0, 2.75, -7.0, 0.6), (9.0, 2.6, -6.5, 0.55), (8.5, 3.05, -8.0, 0.7),
              (10.0, 3.1, -7.9, 0.65), (9.4, 3.7, -7.2, 0.6))
    for cx, cy, cz, r in kronen:
        with ding('yablonya', von=(7.8, -6.0), frei=True, plus=-0.1):
            busch(cx, cy, cz, r, blaetter=75)
    for i in range(34):
        cx, cy, cz, r = kronen[i % len(kronen)]
        a, h = i * 2.4, ZUF.uniform(-0.8, 0.1)
        q = math.sqrt(1 - h * h)
        with ding('yabloko', von=(7.8, -6.0), frei=True, plus=0.015):
            apfel(cx + math.sin(a) * q * r * 1.16, cy + h * r * 1.12, cz + math.cos(a) * q * r * 1.16, 0.075)
    for dx, dz in ((-0.6, 0.55), (-0.85, 0.3), (0.2, 0.75), (-0.2, 0.95), (0.5, 0.4)):
        with ding('yabloko', von=(7.8, -6.0), frei=True, plus=0.015):
            apfel(x + dx, 0.06, z + dz, 0.06)
    with ding('korzina', von=(7.8, -5.6), frei=True):
        bx, bz = 8.15, -6.55
        w.dreh('h_korb', [(0.0, 0.0), (0.18, 0.0), (0.25, 0.24), (0.26, 0.26), (0.23, 0.26), (0.21, 0.2), (0, 0.2)], bx, 0, bz, 16)
        rohr('h_korb', [(bx - 0.23, 0.25, bz), (bx - 0.15, 0.48, bz), (bx + 0.15, 0.48, bz), (bx + 0.23, 0.25, bz)], 0.018, seg=6, rund=0.12)
        for i in range(9):
            a = i * 2.4
            apfel(bx + 0.13 * math.sin(a) * (i > 0), 0.24 + 0.06 * (i < 3), bz + 0.13 * math.cos(a) * (i > 0), 0.058)
    with ding('lestnitsa', von=(8.0, -6.0), frei=True):
        for dz in (-0.2, 0.2):
            rohr('h_brett', [(10.35, 0.0, -6.35 + dz), (9.85, 2.25, -6.95 + dz * 0.8)], 0.028, seg=6)
        for i in range(7):
            t = 0.1 + i * 0.13
            rohr('h_brett', [(10.35 - 0.5 * t, 2.25 * t, -6.55 - 0.6 * t + 0.04 * t), (10.35 - 0.5 * t, 2.25 * t, -6.15 - 0.6 * t - 0.04 * t)], 0.02, seg=5)


def bank():
    x1, x2, z = 6.25, 7.85, -8.45
    with ding('skameyka', von=(6.9, -7.0)):
        for i in range(3):
            kiste('h_holz', x1, 0.43, z - 0.2 + i * 0.145, x2, 0.47, z - 0.075 + i * 0.145, r=0.008)
        for x in (x1 + 0.08, x2 - 0.13):
            kiste('h_holz_dunkel', x, 0, z - 0.18, x + 0.05, 0.43, z - 0.12, r=0.006)
            kiste('h_holz_dunkel', x, 0, z + 0.12, x + 0.05, 0.62, z + 0.18, r=0.006)
            kiste('h_holz_dunkel', x, 0.6, z - 0.2, x + 0.05, 0.65, z + 0.2, r=0.008)
            kiste('h_holz_dunkel', x, 0.43, z - 0.23, x + 0.05, 0.98, z - 0.19, r=0.006)
    with ding('skameyka', von=(6.9, -7.0), frei=True):
        for y in (0.62, 0.77):
            kiste('h_holz', x1, y, z - 0.215, x2, y + 0.11, z - 0.18, r=0.008)


def schaukel():
    x, z = 2.55, -6.7
    with ding('kacheli', von=(3.2, -5.0), frei=False, plus=0.004):
        for dx in (-0.95, 0.95):
            for dz in (-0.55, 0.55):
                rohr('rot', [(x + dx, 0.0, z + dz), (x + dx * 0.93, 2.1, z)], 0.045, seg=8)
        rohr('rot', [(x - 1.05, 2.1, z), (x + 1.05, 2.1, z)], 0.055, seg=10)
    with ding('kacheli', von=(3.2, -5.0), frei=True, plus=0.004):
        for dx in (-0.3, 0.3):
            rohr('stahl', [(x + dx, 2.05, z), (x + dx, 0.52, z)], 0.012, seg=5)
        kiste('h_holz', x - 0.36, 0.48, z - 0.15, x + 0.36, 0.53, z + 0.15, r=0.012)
        kiste('h_senf', x - 0.28, 0.53, z - 0.11, x + 0.28, 0.56, z + 0.11, r=0.01)


def gewaechshaus():
    x1, x2, z1, z2 = 0.35, 2.3, -8.8, -7.3
    h, f = 1.7, 2.25
    with ding('teplitsa', von=(2.9, -6.0), frei=False):
        for x in (x1, (x1 + x2) / 2, x2):
            for z in (z1, z2):
                kiste('weiss', x - 0.025, 0, z - 0.025, x + 0.025, h, z + 0.025, r=0.005)
        for z in (z1, z2):
            for y in (0.02, 0.55, h - 0.03):
                kiste('weiss', x1, y, z - 0.018, x2, y + 0.04, z + 0.018, r=0.003)
        for x in (x1, x2):
            for y in (0.02, 0.55, h - 0.03):
                kiste('weiss', x - 0.018, y, z1, x + 0.018, y + 0.04, z2, r=0.003)
    with ding('teplitsa', von=(2.9, -6.0), frei=True):
        for x in (x1, (x1 + x2) / 2, x2):
            rohr('weiss', [(x, h, z1), (x, f, (z1 + z2) / 2), (x, h, z2)], 0.022, seg=6)
        rohr('weiss', [(x1, f, (z1 + z2) / 2), (x2, f, (z1 + z2) / 2)], 0.025, seg=6)
    with ding('pomidor', von=(2.6, -6.0), frei=True, plus=0.01):
        for px in (0.65, 1.15, 1.65, 2.05):
            pz = -8.15 + 0.3 * math.sin(px * 4)
            rohr('h_holz', [(px, 0, pz), (px, 1.25, pz)], 0.012, seg=5)
            for i in range(14):
                blatt(px, 0.2 + i * 0.075, pz, i * 137, 0.2, 0.09, hebung=0.4, bogen=0.9, teile=2)
            for i in range(5):
                a = i * 2.2
                kugel('rot', 0.05, px + 0.09 * math.sin(a), 0.42 + i * 0.16, pz + 0.09 * math.cos(a) + 0.02, seg=8, ringe=5)


def beetrahmen(x1, z1, x2, z2, wort='gryadka'):
    with ding(wort, plus=0.002):
        for a in ((x1, z1, x2, z1 + 0.05), (x1, z2 - 0.05, x2, z2), (x1, z1 + 0.05, x1 + 0.05, z2 - 0.05), (x2 - 0.05, z1 + 0.05, x2, z2 - 0.05)):
            kiste('h_brett', a[0], 0, a[1], a[2], 0.16, a[3], r=0.008)
        w.flaeche('h_erde', x1 + 0.05, z1 + 0.05, x2 - 0.05, z2 - 0.05, 0.12)


def beete():
    beetrahmen(3.0, -8.65, 4.55, -7.25)
    for i in range(5):
        with ding('morkov', von=(3.6, -6.3), frei=True, plus=0.008):
            x, z = 3.2, -8.45 + i * 0.26
            for k in range(5):
                xx = x + k * 0.12
                w.dreh('h_rost', [(0.0, 0.1), (0.035, 0.16), (0.025, 0.175), (0, 0.18)], xx, 0, z, 7)
                buschel(xx, z, 0.17, n=5, y=0.16)
    for i in range(2):
        for k in range(3):
            with ding('kapusta', von=(3.9, -6.3), frei=True, plus=0.008):
                x, z = 3.98 + i * 0.3, -8.35 + k * 0.45
                kugel('h_blatt', 0.09, x, 0.2, z, sy=0.85, seg=12, ringe=8)
                for q in range(6):
                    blatt(x, 0.14, z, q * 60 + 20, 0.17, 0.15, hebung=0.7, bogen=0.6, teile=3, mat='h_blatt_dunkel')
    beetrahmen(2.95, -4.75, 4.45, -3.65)
    for i in range(5):
        with ding('ogurets', von=(3.6, -3.0), frei=True, plus=0.01):
            x, z = 3.2 + i * 0.26, -4.2
            buschel(x, z, 0.2, mat='h_blatt_dunkel', n=6, y=0.12)
            rohr('h_gruen', [(x - 0.08, 0.17, z + 0.26), (x, 0.19, z + 0.3), (x + 0.08, 0.17, z + 0.28)], 0.036, seg=7, rund=0.06)
    with ding('ukrop', von=(3.6, -3.0), frei=True, plus=0.01):
        for i in range(14):
            x, z = 3.2 + i * 0.085, -4.66 + 0.02 * math.sin(i * 3)
            for k in range(4):
                blatt(x, 0.12, z, k * 90 + i * 31, 0.15, 0.012, hebung=2.6, bogen=0.5, teile=2, mat='h_blatt')
    with ding('pugalo', von=(3.6, -6.3), frei=True):
        x, z = 3.62, -8.0
        rohr('h_holz', [(x, 0.1, z), (x, 1.45, z)], 0.028, seg=6)
        rohr('h_holz', [(x - 0.42, 1.18, z), (x + 0.42, 1.18, z)], 0.022, seg=6)
        schlauch('h_blau', [(x, 0.75, z, 0.17), (x, 0.95, z, 0.14), (x, 1.2, z, 0.13), (x, 1.28, z, 0.06)], seg=10)
        for s in (-1, 1):
            schlauch('h_blau', [(x + s * 0.1, 1.2, z, 0.07), (x + s * 0.36, 1.17, z, 0.055)], seg=8)
            for i in range(5):
                rohr('h_senf', [(x + s * 0.36, 1.17, z), (x + s * 0.48, 1.12 + i * 0.022, z + 0.04 * math.sin(i))], 0.006, seg=3)
        kugel('h_creme', 0.14, x, 1.42, z, seg=12, ringe=8)
        for d in (-0.05, 0.05):
            kugel('dunkel', 0.018, x + d, 1.45, z + 0.13, seg=6, ringe=4)
        rohr('rot', [(x - 0.05, 1.37, z + 0.135), (x, 1.355, z + 0.14), (x + 0.05, 1.37, z + 0.135)], 0.008, seg=4)
        w.dreh('h_senf', [(0.27, 1.52), (0.15, 1.545), (0.12, 1.66), (0.0, 1.68)], x, 0, z, 16)


def blumen():
    farben = ('h_rot', 'gelb', 'h_rosa', 'weiss', 'h_blau', 'h_senf')
    for ident, (x1, z1, x2, z2, n) in enumerate(((10.2, -5.0, 10.82, -3.9, 24), (6.1, -0.75, 10.6, -0.28, 56), (0.35, -0.75, 2.4, -0.28, 0), (7.3, -0.75, 7.3, -0.75, 0), (10.2, -1.3, 10.82, -0.9, 14))):
        if not n:
            continue
        with ding('tsvety', frei=True, plus=0.004):
            kiste('h_erde', x1, 0, z1, x2, 0.035, z2, r=0.01)
            for i in range(n):
                x, z = ZUF.uniform(x1 + 0.05, x2 - 0.05), ZUF.uniform(z1 + 0.05, z2 - 0.05)
                bluete(x, z, ZUF.uniform(0.16, 0.34), farben[(i + ident) % 6], 0.05, 0.02)
                blatt(x, 0.02, z, i * 137, 0.18, 0.07, hebung=1.0, bogen=0.9, teile=2)
    with ding('podsolnukh', von=(2.0, -1.9), frei=True):
        for x, h in ((0.8, 1.45), (1.35, 1.2), (1.9, 1.55)):
            z = -0.45
            rohr('h_blatt_dunkel', [(x, 0, z), (x + 0.03, h, z - 0.02)], 0.018, seg=5)
            for i in range(4):
                blatt(x + 0.01, 0.3 + i * 0.22, z, i * 137, 0.24, 0.16, hebung=0.4, bogen=0.9, teile=3)
            for i in range(14):
                a = i * 2 * math.pi / 14
                kugel('gelb', 0.05, x + 0.03 + 0.11 * math.cos(a), h + 0.11 * math.sin(a), z - 0.04, sy=1.0, seg=6, ringe=4)
            kugel('h_leder', 0.085, x + 0.03, h, z - 0.06, sy=1.0, seg=10, ringe=6)
    with ding('kust', frei=True):
        busch(10.35, 0.5, -0.55, 0.45, blaetter=110)
    with ding('kust', frei=True):
        busch(0.55, 0.42, -6.4, 0.4, blaetter=100)
        for i in range(14):
            a = i * 2.4
            kugel('rot', 0.028, 0.55 + 0.42 * math.sin(a), 0.42 + 0.25 * math.cos(i * 1.7), -6.4 + 0.42 * math.cos(a), seg=6, ringe=4)


def geraete():
    with ding('leyka', von=(4.9, -4.2), frei=True, plus=0.015):
        x, z = 4.7, -5.0
        zylinder('h_gruen', 0.13, 0.26, x, 0.0, z, 14)
        rohr('h_gruen', [(x - 0.11, 0.07, z), (x - 0.33, 0.32, z)], 0.024, seg=7)
        zylinder('stahl', 0.045, 0.035, x - 0.35, 0.31, z, 10)
        rohr('h_gruen', [(x + 0.12, 0.06, z), (x + 0.24, 0.16, z), (x + 0.2, 0.3, z), (x, 0.34, z), (x - 0.07, 0.26, z)], 0.016, seg=6, rund=0.06)
    with ding('tachka', von=(6.4, -5.2)):
        x, z = 6.55, -6.45
        bm = bmesh.new()
        u = [bm.verts.new(p) for p in ((x - 0.28, 0.28, z - 0.2), (x + 0.22, 0.28, z - 0.2), (x + 0.22, 0.28, z + 0.2), (x - 0.28, 0.28, z + 0.2))]
        o = [bm.verts.new(p) for p in ((x - 0.48, 0.56, z - 0.33), (x + 0.4, 0.56, z - 0.33), (x + 0.4, 0.56, z + 0.33), (x - 0.48, 0.56, z + 0.33))]
        bm.faces.new(u[::-1])
        for i in range(4):
            bm.faces.new((u[i], u[(i + 1) % 4], o[(i + 1) % 4], o[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        w.fertig(bm, 'h_blau', scharf=40)
        bm = bmesh.new()                                                           # Innenseite der Wanne
        u = [bm.verts.new(q) for q in ((x - 0.272, 0.29, z - 0.192), (x + 0.212, 0.29, z - 0.192), (x + 0.212, 0.29, z + 0.192), (x - 0.272, 0.29, z + 0.192))]
        o = [bm.verts.new(q) for q in ((x - 0.47, 0.558, z - 0.32), (x + 0.39, 0.558, z - 0.32), (x + 0.39, 0.558, z + 0.32), (x - 0.47, 0.558, z + 0.32))]
        bm.faces.new(u[::-1])
        for i in range(4):
            bm.faces.new((u[i], u[(i + 1) % 4], o[(i + 1) % 4], o[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bmesh.ops.reverse_faces(bm, faces=list(bm.faces))
        w.fertig(bm, 'h_blau', scharf=40)
        kiste('h_erde', x - 0.38, 0.5, z - 0.26, x + 0.3, 0.53, z + 0.26, r=0.02)
        for i in range(12):
            kugel('h_erde', 0.07, x - 0.28 + 0.05 * i, 0.53, z + 0.14 * math.sin(i * 2), sy=0.6, seg=8, ringe=5)
        with gruppe((x - 0.5, 0.16, z), 90, 'x'):
            w.dreh('gummi', [(0.06, -0.05), (0.15, -0.05), (0.17, 0), (0.15, 0.05), (0.06, 0.05), (0.06, -0.05)], x - 0.5, 0.16, z, 16, offen=True)
        for dz in (-0.2, 0.2):
            rohr('h_holz', [(x - 0.5, 0.16, z + dz * 0.4), (x - 0.2, 0.28, z + dz), (x + 0.75, 0.55, z + dz * 1.25)], 0.022, seg=6, rund=0.05)
            rohr('dunkel', [(x + 0.2, 0.3, z + dz), (x + 0.28, 0.01, z + dz)], 0.018, seg=5)
    with ding('lopata', von=(5.9, -5.6), frei=True, plus=0.01):
        rohr('h_holz', [(6.25, 0.45, -6.95), (6.05, 1.35, -7.05)], 0.022, seg=7)
        rohr('h_holz', [(5.97, 1.35, -7.05), (6.13, 1.35, -7.05)], 0.022, seg=7)
        kiste('stahl', 6.16, 0.0, -6.965, 6.35, 0.44, -6.93, r=0.012)
    with ding('shlang', von=(1.6, -6.0), frei=True):
        for i in range(3):
            r = 0.2 - i * 0.022
            rohr('h_gruen', [(0.04 + i * 0.022, 0.8 + r * math.cos(a), -6.55 + r * math.sin(a)) for a in [q * math.pi / 8 for q in range(17)]], 0.018, seg=5)
        kiste('stahl', 0.0, 0.96, -6.62, 0.11, 1.0, -6.48, r=0.006)
        rohr('h_gruen', [(0.08, 0.62, -6.55), (0.2, 0.04, -6.4), (0.9, 0.035, -5.9), (1.9, 0.035, -6.0), (2.9, 0.035, -5.6), (3.5, 0.035, -5.85)], 0.02, seg=6, rund=0.25)
        rohr('messing', [(3.5, 0.04, -5.85), (3.65, 0.06, -5.9)], 0.028, seg=8)
    with ding('skvorechnik', von=(6.4, -5.2), frei=True):
        x, z = 5.95, -7.85
        rohr('h_holz_dunkel', [(x, 0, z), (x, 1.75, z)], 0.045, seg=8)
        kiste('h_brett', x - 0.17, 1.72, z - 0.15, x + 0.17, 2.08, z + 0.15, r=0.01)
        for s in (-1, 1):
            with gruppe((x, 2.2, z), s * 38, 'z'):
                kiste('h_rot', x - 0.02 if s < 0 else x - 0.22, 2.18, z - 0.19, x + 0.22 if s < 0 else x + 0.02, 2.215, z + 0.2, r=0.006)
        kiste('h_brett', x - 0.09, 2.08, z - 0.145, x + 0.09, 2.17, z + 0.145, r=0.004)
        kugel('dunkel', 0.052, x, 1.93, z + 0.145, sy=1.0, seg=10, ringe=6)
        rohr('h_holz', [(x, 1.82, z + 0.15), (x, 1.82, z + 0.22)], 0.012, seg=5)
    with ding('tablichka', von=(4.6, -1.8), frei=True):
        rohr('h_holz_dunkel', [(3.95, 0, -0.85), (3.95, 0.55, -0.85)], 0.022, seg=6)
        kiste('h_brett', 3.72, 0.42, -0.855, 4.18, 0.74, -0.83, r=0.006)
        bild('igelschild', (4.16, 0.44, -0.857), (3.74, 0.44, -0.857), (3.74, 0.72, -0.857), (4.16, 0.72, -0.857))


def tiere():
    with ding('yozh', von=(5.4, -5.0), frei=True, plus=0.02):
        x, z = 5.95, -5.55
        kugel('h_leder', 0.13, x, 0.1, z, sy=0.8, seg=12, ringe=8)
        for i in range(90):
            h = ZUF.uniform(-0.1, 1.0); a = ZUF.uniform(0, 6.3); q = math.sqrt(1 - h * h)
            p = Vector((math.cos(a) * q, h * 0.8, math.sin(a) * q))
            if p.x < -0.6 and p.y < 0.45:
                continue
            a0 = Vector((x, 0.1, z)) + p * 0.12
            a1 = a0 + Vector((p.x + 0.5, p.y + 0.15, p.z)).normalized() * 0.07
            rohr('h_holz_dunkel' if i % 3 else 'h_creme', [tuple(a0), tuple(a1)], 0.007, seg=3)
        schlauch('h_creme', [(x - 0.09, 0.09, z, 0.07), (x - 0.17, 0.07, z, 0.04), (x - 0.21, 0.065, z, 0.014)], seg=10)
        kugel('dunkel', 0.018, x - 0.217, 0.067, z, seg=6, ringe=4)
        for d in (-0.035, 0.035):
            kugel('dunkel', 0.012, x - 0.155, 0.105, z + d, seg=6, ringe=4)
        for dz in (-0.06, 0.06):
            kugel('h_leder', 0.022, x - 0.07, 0.018, z + dz, sy=0.6, seg=6, ringe=4); kugel('h_leder', 0.022, x + 0.07, 0.018, z + dz, sy=0.6, seg=6, ringe=4)
    with ding('blyudtse', von=(5.4, -4.8), frei=True, plus=0.015):
        w.dreh('porzellan', [(0.0, 0.01), (0.09, 0.01), (0.12, 0.035), (0.1, 0.035), (0.08, 0.018), (0, 0.018)], 5.55, 0, -5.3, 16)
        zylinder('weiss', 0.08, 0.004, 5.55, 0.02, -5.3, 14)
    with ding('kot', von=(6.9, -7.2), frei=True):
        xm, ym, zm = 7.45, 0.53, -8.4
        schlauch('h_fell', [(xm + 0.16 * math.cos(a), ym, zm + 0.12 * math.sin(a), q) for a, q in ((-0.6, 0.05), (0.2, 0.072), (1.1, 0.085), (2.0, 0.088), (2.9, 0.08), (3.6, 0.06))], seg=10)
        kugel('h_fell', 0.07, xm - 0.02, ym + 0.055, zm + 0.1, sy=0.88, seg=12, ringe=8)
        for d in (-0.035, 0.035):
            w.dreh('h_fell', [(0.024, 0), (0, 0.048)], xm - 0.02 + d, ym + 0.1, zm + 0.1, 6)
    for x, y, z, f in ((6.6, 1.1, -3.4, 'gelb'), (10.4, 0.8, -2.2, 'h_rosa'), (2.0, 1.3, -2.6, 'h_blau')):
        with ding('babochka', frei=True, plus=0.03):
            for s in (-1, 1):
                kugel(f, 0.045, x + s * 0.045, y + 0.02, z, sy=0.25, seg=8, ringe=4)
                kugel(f, 0.03, x + s * 0.03, y - 0.0, z + 0.05, sy=0.3, seg=8, ringe=4)
            rohr('dunkel', [(x, y, z - 0.04), (x, y + 0.008, z + 0.06)], 0.007, seg=5)
    with ding('ptitsa', von=(6.4, -5.2), frei=True, plus=0.02):
        x, y, z = 6.12, 2.22, -7.85
        kugel('h_grau', 0.065, x, y + 0.03, z, sy=0.8, seg=10, ringe=6); kugel('h_grau', 0.042, x + 0.055, y + 0.085, z, seg=8, ringe=5)
        kugel('h_rost', 0.045, x + 0.028, y + 0.012, z, sy=0.8, seg=8, ringe=5)
        rohr('gelb', [(x + 0.09, y + 0.085, z), (x + 0.125, y + 0.078, z)], 0.008, seg=5)
        rohr('h_grau', [(x - 0.05, y + 0.035, z), (x - 0.13, y + 0.07, z)], 0.016, seg=5)


def ferne():
    """Hinter dem Zaun: Büsche, eine Birke, das Dach der Nachbarn."""
    for x, z, r in ((0.8, -9.9, 0.8), (3.4, -10.3, 1.0), (12.0, -6.2, 0.95), (12.1, -2.0, 0.8), (7.3, -10.4, 1.1), (1.4, 1.1, 0.7), (8.6, 1.2, 0.8), (11.9, -9.6, 1.0)):
        with ding('kust', frei=True):
            busch(x, r * 0.7, z, r, blaetter=45)
    with ding('beryoza', frei=True):
        x, z = 5.2, -10.1
        rohr('weiss', [(x, 0, z), (x + 0.05, 1.7, z), (x - 0.03, 3.2, z + 0.02)], 0.11, seg=8, rund=0.3)
        for y in (0.4, 0.75, 1.2, 1.55, 2.0, 2.4):
            rohr('dunkel', [(x - 0.1, y, z + 0.075), (x + 0.02, y + 0.012, z + 0.115)], 0.012, seg=4)
    with ding('beryoza', frei=True, plus=-0.1):
        for cx, cy, cz, r in ((5.2, 3.4, -10.1, 0.75), (4.7, 2.9, -9.9, 0.5), (5.75, 2.95, -10.0, 0.5), (5.3, 4.05, -10.1, 0.5)):
            busch(cx, cy, cz, r, blaetter=45, mat2='h_blatt')
    with ding('sosedniy_dom', frei=True):
        kiste('h_creme', 9.0, 0.0, -12.6, 11.6, 2.4, -11.4, r=0.01)
        bm = bmesh.new()
        v = [bm.verts.new(p) for p in ((8.75, 2.35, -11.2), (11.85, 2.35, -11.2), (11.85, 3.5, -12.0), (8.75, 3.5, -12.0))]
        bm.faces.new(v)
        w.fertig(bm, 'h_rost', scharf=40)
        for x in (9.45, 10.7):
            kiste('h_blau', x, 1.0, -11.4, x + 0.5, 1.75, -11.37, r=0.01)


def himmel():
    zone('nebo', -3.6, 5.4, -T - 3.5, B + 3.5, 5.6, 3.5)
    zone('nebo', -3.6, 1.2, -T - 3.6, B + 3.5, 5.6, -T - 3.4); zone('nebo', B + 3.4, 1.2, -T - 3.5, B + 3.6, 5.6, 3.5); zone('nebo', -3.6, 1.2, 3.4, B + 3.5, 5.6, 3.6)
    zone('nebo', -3.6, 1.2, -T - 3.5, -3.4, 5.6, 3.5)
