"""Kontrollposten im Schnee (Modul kpp), 10 × 12 m, Polarnacht: Straße nach Norden, Schlagbaum, Wachhäuschen im Westen,
Geländewagen im Osten, Zaun, Tannen, Laternen, Feuertonne, ferne Lichter am Meer. Himmel mit Polarlicht zeichnet die App (module/kpp/raum3d.js)."""
import math
import random

import bmesh
from mathutils import Vector

import eng
import kit
import stoffe
import werkstatt as w
from kit import bild, blatt, ding, dreh, kiste, kugel, material, rohr, zone, zylinder

B, T = 10.0, 12.0
AUGEN = [(0.4, -11.6, 9.6, -0.4)]
RASTER = 0.9
MITTEL = 0.27                                              # Nacht: dunkel, aber jedes Ding erkennbar
WELT = (0.16, 0.24, 0.42)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
GROB = {'kp_schnee': 0.5, 'kp_weg': 0.5, 'kp_fern': 0.08}
ZUF = random.Random(31)


def bau():
    stoffe.alles(); kit.tafel('kpp')
    material('kp_schnee', '#e6eefa', 'korn', 0.6, glanz=0.25, rau=0.6, laengs=False)
    material('kp_weg', '#aab6c6', 'korn', 0.8, glanz=0.3, rau=0.5, laengs=False)
    material('kp_fern', '#8796b4', 'korn', 1.5, laengs=False)
    material('kp_tanne', '#1f4236', glanz=0.1, rau=0.8, doppel=True)
    material('kp_wand', '#6f8a6a', 'holz', 0.5, glanz=0.15, rau=0.7)
    material('kp_uaz', '#56693d', glanz=0.55, rau=0.35)
    material('kp_reifen', '#1a1b1d', glanz=0.15, rau=0.85)
    material('kp_rot', '#d0322a', glanz=0.5, rau=0.35)
    material('kp_scheibe', '#ffd489', leuchtet=0.9)
    material('kp_flamme', '#ff8a2a', leuchtet=2.4)
    material('kp_licht', '#fff0c8', leuchtet=2.6)
    kit.draussen(B, T, 5.5)
    boden(); schranke(); bude(); wagen(); zaun(); schilder(); tannen(); laternen(); tonne(); kleines(); kater(); hund(); ferne(); himmel()
    w.sonne((0.35, -0.78, -0.5), 1.3, (0.62, 0.74, 1.0))                          # Mondlicht


def kacheln(mat, x1, z1, x2, z2, y, n=1.2):
    nx, nz = max(1, round((x2 - x1) / n)), max(1, round((z2 - z1) / n))
    for i in range(nx):
        for j in range(nz):
            w.flaeche(mat, x1 + (x2 - x1) * i / nx, z1 + (z2 - z1) * j / nz, x1 + (x2 - x1) * (i + 1) / nx, z1 + (z2 - z1) * (j + 1) / nz, y)


def haufen(x, y, z, rx, ry, rz, mat='kp_schnee', unter=2):
    """Unregelmäßiger Schneehaufen (halbe Kugel)."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=unter, radius=1.0)
    for v in bm.verts:
        q = 0.88 + 0.24 * ZUF.random()
        a, b, c = v.co.x * rx * q, max(-0.1, v.co.z) * ry * q, v.co.y * rz * q
        v.co = Vector((x + a, y + b, z + c))
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    w.fertig(bm, mat, scharf=80)


def boden():
    kacheln('kp_schnee', 0, -T, 3.6, 0, 0.0)
    kacheln('kp_schnee', 6.4, -T, B, 0, 0.0)
    with ding('doroga', frei=True, plus=0.001):                                   # Fahrbahn
        kacheln('kp_weg', 3.6, -T, 6.4, 0, 0.004)
    for x1, z1, x2, z2 in ((-4, -T - 4, B + 4, -T), (-4, 0, B + 4, 3), (B, -T, B + 4, 0), (-4, -T, 0, 0)):
        kacheln('kp_schnee', x1, z1, x2, z2, -0.015, n=3.0)
    for x, z, rx, ry, rz in ((0.55, -1.2, 0.8, 0.42, 1.0), (9.4, -4.6, 0.8, 0.5, 1.1), (9.3, -9.8, 0.9, 0.55, 1.2), (0.6, -9.4, 0.75, 0.45, 0.9), (2.9, -0.5, 0.55, 0.28, 0.45), (6.9, -11.4, 0.8, 0.4, 0.55), (2.9, -10.8, 0.6, 0.35, 0.7)):
        with ding('sugrob', frei=True, plus=0.0):
            haufen(x, 0, z, rx, ry, rz)
    for z in (-0.9, -1.7, -2.5, -3.3):                                            # Reifenspuren
        for x in (4.35, 5.65):
            with ding('sledy', frei=True, plus=0.0):
                kiste('kp_fern', x - 0.09, 0.004, z - 0.3, x + 0.09, 0.0075, z + 0.3, r=0)


def schranke():
    z = -6.0
    with ding('shlagbaum', von=(5.0, -4.2)):                                      # Pfosten
        kiste('dunkel', 6.45, 0, z - 0.16, 6.75, 1.05, z + 0.16, r=0.03)
        kiste('gelb', 6.47, 1.05, z - 0.14, 6.73, 1.12, z + 0.14, r=0.02)
    for i in range(10):                                                          # rot-weißer Balken
        with ding('shlagbaum', von=(5.0, -4.2), frei=True, plus=0.0):
            kiste('kp_rot' if i % 2 == 0 else 'weiss', 6.45 - (i + 1) * 0.31, 0.95, z - 0.045, 6.45 - i * 0.31, 1.05, z + 0.045, r=0.006)
    with ding('shlagbaum', von=(5.0, -4.2), frei=True):
        kiste('stahl', 3.29, 0, z - 0.04, 3.37, 0.93, z + 0.04, r=0.01)           # Auflagestütze
    hind = kit.hindernis
    hind(3.3, z - 0.15, 6.45, z + 0.15)


def bude():
    x1, x2, z1, z2 = 1.15, 3.05, -7.3, -5.15
    with ding('budka', von=(4.3, -5.2)):
        kiste('kp_wand', x1, 0, z1, x2, 2.25, z1 + 0.08, r=0.01); kiste('kp_wand', x1, 0, z1 + 0.08, x1 + 0.08, 2.25, z2, r=0.01)
        kiste('kp_wand', x1 + 0.08, 0, z2 - 0.08, x2, 0.95, z2, r=0.01)
        kiste('kp_wand', x2 - 0.08, 0, z1 + 0.08, x2, 2.25, z1 + 0.62, r=0.01)
    with ding('dver', von=(4.3, -6.3), frei=True):
        kiste('h_holz_dunkel', x2 - 0.005, 0.02, -6.68, x2 + 0.035, 1.98, -5.95, r=0.012)
        rohr('messing', [(x2 + 0.04, 1.02, -6.05), (x2 + 0.085, 1.02, -6.05), (x2 + 0.085, 1.02, -6.18)], 0.012, seg=6)
    with ding('okno', von=(2.3, -3.6), frei=True, plus=0.0):                       # Schiebefenster nach Süden mit warmem Licht
        for a in (x1 + 0.08, x2 - 0.06, (x1 + x2) / 2):
            kiste('weiss', a - 0.025, 0.95, z2 - 0.075, a + 0.025, 1.9, z2 - 0.02, r=0.004)
        kiste('weiss', x1 + 0.08, 0.95, z2 - 0.08, x2, 0.99, z2 + 0.02, r=0.004); kiste('weiss', x1 + 0.08, 1.88, z2 - 0.08, x2, 1.94, z2, r=0.004)
    with ding('budka', von=(4.3, -5.2), frei=True):
        kiste('kp_wand', x1, 1.94, z2 - 0.08, x2, 2.25, z2, r=0.006)
    with ding('krysha', von=(4.5, -4.5), frei=True):
        kiste('dunkel', x1 - 0.18, 2.25, z1 - 0.18, x2 + 0.18, 2.36, z2 + 0.22, r=0.015)
    with ding('sneg_na_kryshe', frei=True, plus=0.0):
        w.polster('kp_schnee', x1 - 0.17, 2.36, z1 - 0.17, x2 + 0.17, 2.5, z2 + 0.21, r=0.07, wulst=0.02)
    with ding('truba', frei=True):
        zylinder('dunkel', 0.07, 0.5, 1.6, 2.45, -6.85, 10); zylinder('dunkel', 0.11, 0.05, 1.6, 2.95, -6.85, 10)
    with ding('prilavok', von=(2.1, -4.0), frei=True):                                 # Tresen vor dem Fenster
        kiste('h_holz', x1 + 0.1, 0.9, z2 - 0.05, x2 - 0.05, 0.95, z2 + 0.28, r=0.008)
    # auf dem Tresen
    with ding('propusk', von=(2.1, -4.2), frei=True):
        kiste('kp_rot', 1.47, 0.95, z2 + 0.0, 1.83, 0.962, z2 + 0.24, r=0.004)
        bild('propusk', (1.48, 0.964, z2 + 0.23), (1.82, 0.964, z2 + 0.23), (1.82, 0.964, z2 + 0.01), (1.48, 0.964, z2 + 0.01))
    with ding('pechat', von=(2.3, -4.2), frei=True):
        dreh('h_holz_dunkel', [(0.045, 0), (0.045, 0.025), (0.018, 0.04), (0.018, 0.09), (0.034, 0.115), (0, 0.13)], 2.07, 0.95, z2 + 0.1, 12)
    with ding('zhurnal', von=(2.5, -4.2), frei=True):
        kiste('h_buch_blau', 2.3, 0.95, z2 + 0.01, 2.6, 0.985, z2 + 0.23, r=0.006); kiste('h_papier', 2.31, 0.955, z2 + 0.215, 2.59, 0.98, z2 + 0.235, r=0)
    with ding('stakan', von=(2.7, -4.2), frei=True):
        dreh('glas', [(0.032, 0), (0.04, 0.1), (0.037, 0.1), (0.03, 0.02), (0, 0.02)], 2.78, 0.95, z2 + 0.11, 12)
        dreh('tee', [(0, 0.022), (0.033, 0.075)], 2.78, 0.95, z2 + 0.11, 12, offen=True)
        dreh('messing', [(0.043, 0.0), (0.043, 0.045)], 2.78, 0.95, z2 + 0.11, 12, offen=True)
    # innen
    with ding('lampa', frei=True):
        dreh('h_schirm', [(0.13, 0), (0.05, 0.12), (0.02, 0.14)], 2.2, 1.6, -6.5, 14)
        rohr('dunkel', [(2.2, 1.74, -6.5), (2.2, 2.25, -6.5)], 0.006, seg=4)
    with ding('chainik', von=(2.4, -4.0), frei=True):
        kiste('h_holz', x1 + 0.1, 0.8, -7.2, x2 - 0.12, 0.86, -6.75, r=0.006)
        dreh('chrom', [(0.1, 0), (0.12, 0.04), (0.1, 0.15), (0.05, 0.19), (0, 0.2)], 1.55, 0.86, -6.98, 14)
        rohr('chrom', [(1.63, 0.95, -6.98), (1.74, 1.05, -6.98)], 0.016, seg=6)
        rohr('dunkel', [(1.48, 1.02, -6.98), (1.55, 1.15, -6.98), (1.62, 1.03, -6.98)], 0.008, seg=5, rund=0.05)
    with ding('telefon', von=(2.4, -4.0), frei=True):
        kiste('kp_rot', 2.45, 0.86, -7.1, 2.72, 0.97, -6.9, r=0.03)
        rohr('dunkel', [(2.46, 1.0, -7.0), (2.585, 1.05, -7.0), (2.71, 1.0, -7.0)], 0.024, seg=8, rund=0.05)
    with ding('karta', frei=True):
        bild('plan', (1.35, 1.25, -7.215), (2.35, 1.25, -7.215), (2.35, 1.85, -7.215), (1.35, 1.85, -7.215))
    with ding('chasy', frei=True):
        bild('uhr', (2.55, 1.6, -7.215), (2.85, 1.6, -7.215), (2.85, 1.9, -7.215), (2.55, 1.9, -7.215))
    w.flaechenlicht(2.15, 1.95, -6.3, 0.9, 0.9, (0, -1, 0), 34, (1.0, 0.82, 0.55))
    w.flaechenlicht(2.1, 1.45, -5.0, 1.4, 0.8, (0, -0.55, 1), 16, (1.0, 0.78, 0.48))          # Schein aus dem Fenster
    with ding('rukavitsy', von=(4.3, -5.4), frei=True):                             # Fäustlinge am Haken
        for d in (0.0, 0.14):
            w.polster('h_rot', 3.055, 1.05, -5.55 + d, 3.11, 1.32, -5.45 + d, r=0.028)
    with ding('valenki', von=(4.3, -6.9)):
        for d in (0.0, 0.2):
            dreh('h_grau', [(0.085, 0), (0.08, 0.14), (0.065, 0.19), (0.072, 0.4)], 3.3, 0.0, -7.05 + d, 12)
            w.polster('h_grau', 3.3, 0.0, -7.12 + d, 3.5, 0.12, -6.98 + d, r=0.05)
    with ding('lopata', von=(4.2, -7.6)):
        rohr('h_eiche', [(3.14, 0.3, -7.45), (3.06, 1.35, -7.32)], 0.022, seg=6)
        kiste('stahl', 3.04, 0.0, -7.55, 3.26, 0.3, -7.45, r=0.01)
        rohr('h_eiche', [(3.0, 1.35, -7.32), (3.14, 1.35, -7.32)], 0.02, seg=6)


def rad(x, y, z, r, br):
    """Reifen mit Achse in x-Richtung."""
    pts = lambda rr, dx: [(x + dx, y + math.sin(i / 14 * 2 * math.pi) * rr, z + math.cos(i / 14 * 2 * math.pi) * rr) for i in range(15)]
    for dx in (-br / 2 + 0.06, br / 2 - 0.06):
        rohr('kp_reifen', pts(r - 0.09, dx), 0.09, seg=8)
    rohr('kp_reifen', pts(r - 0.06, 0), 0.075, seg=8)
    rohr('stahl', [(x - br / 2 + 0.03, y, z), (x + br / 2 - 0.03, y, z)], 0.17, seg=12)
    kugel('dunkel', 0.07, x - br / 2 + 0.02, y, z, seg=8, ringe=5)


def wagen():
    """Kastiger Geländewagen, Front nach Norden (zur Schranke), steht rechts vor dem Balken."""
    x1, x2, z1, z2 = 6.55, 8.3, -4.75, -1.85
    xm = (x1 + x2) / 2
    with ding('vezdekhod', von=(5.0, -3.3)):
        kiste('kp_uaz', x1, 0.55, z1 + 0.7, x2, 1.2, z2, r=0.09, seg=2)            # Aufbau unten
        kiste('kp_uaz', x1 + 0.08, 0.55, z1, x2 - 0.08, 1.05, z1 + 0.72, r=0.07, seg=2)    # Motorhaube
    with ding('vezdekhod', von=(5.0, -3.3), frei=True):
        kiste('kp_uaz', x1 + 0.04, 1.75, z1 + 0.85, x2 - 0.04, 1.93, z2, r=0.08, seg=2)     # Dach
        for z in (z1 + 0.85, z1 + 1.6, z2 - 0.12):
            for x in (x1 + 0.03, x2 - 0.11):
                kiste('kp_uaz', x, 1.19, z, x + 0.08, 1.76, z + 0.09, r=0.015)
        kiste('kp_uaz', x1 + 0.03, 1.19, z2 - 0.05, x2 - 0.03, 1.76, z2 - 0.005, r=0.015)
    with ding('steklo', von=(5.0, -3.3), frei=True, plus=0.0):
        kiste('glas_blau', x1 + 0.06, 1.2, z1 + 0.98, x1 + 0.07, 1.74, z2 - 0.14, r=0)
        kiste('glas_blau', x1 + 0.12, 1.2, z1 + 0.87, x2 - 0.12, 1.74, z1 + 0.88, r=0)
        kiste('glas_blau', x2 - 0.07, 1.2, z1 + 0.98, x2 - 0.06, 1.74, z2 - 0.14, r=0)
    for x in (x1 + 0.08, x2 - 0.08):
        for z in (z1 + 0.5, z2 - 0.5):
            with ding('koleso', von=(5.3, z), frei=True):
                rad(x, 0.42, z, 0.42, 0.28)
    for x in (x1 + 0.32, x2 - 0.32):
        with ding('fara', von=(5.3, -5.3), frei=True):
            kugel('kp_licht', 0.09, x, 0.84, z1 - 0.005, sy=1.0, seg=12, ringe=8)
            rohr('chrom', [(x + math.cos(i / 12 * 2 * math.pi) * 0.11, 0.84 + math.sin(i / 12 * 2 * math.pi) * 0.11, z1 - 0.01) for i in range(13)], 0.018, seg=5)
    with ding('vezdekhod', von=(5.0, -3.3), frei=True):
        kiste('dunkel', x1 + 0.02, 0.5, z1 - 0.07, x2 - 0.02, 0.66, z1 + 0.04, r=0.03)
        kiste('dunkel', x1 + 0.02, 0.5, z2 - 0.02, x2 - 0.02, 0.66, z2 + 0.09, r=0.03)
        for i in range(6):
            kiste('dunkel', xm - 0.3 + i * 0.11, 0.72, z1 - 0.012, xm - 0.25 + i * 0.11, 0.98, z1 + 0.01, r=0.004)
    with ding('nomer_mashiny', von=(5.6, -1.0), frei=True):
        bild('nomer', (xm - 0.26, 0.7, z2 + 0.012), (xm + 0.26, 0.7, z2 + 0.012), (xm + 0.26, 0.84, z2 + 0.012), (xm - 0.26, 0.84, z2 + 0.012))
    with ding('kanistra', von=(7.8, -0.8), frei=True):
        kiste('kp_rot', x2 - 0.55, 0.72, z2, x2 - 0.2, 1.15, z2 + 0.14, r=0.03)
        rohr('dunkel', [(x2 - 0.47, 1.15, z2 + 0.07), (x2 - 0.45, 1.21, z2 + 0.07), (x2 - 0.29, 1.21, z2 + 0.07), (x2 - 0.27, 1.15, z2 + 0.07)], 0.018, seg=6, rund=0.04)
    with ding('sneg_na_kryshe', von=(5.0, -3.3), frei=True, plus=0.0):
        w.polster('kp_schnee', x1 + 0.1, 1.93, z1 + 0.92, x2 - 0.1, 2.02, z2 - 0.08, r=0.05, wulst=0.02)
    w.flaechenlicht(x1 + 0.32, 0.84, z1 - 0.14, 0.15, 0.15, (0, -0.15, -1), 9, (1.0, 0.93, 0.75))
    w.flaechenlicht(x2 - 0.32, 0.84, z1 - 0.14, 0.15, 0.15, (0, -0.15, -1), 9, (1.0, 0.93, 0.75))


def zaun():
    z = -6.0
    for a, b in ((0.0, 1.15), (6.75, B)):
        x = a
        while x < b - 0.05:
            x2 = min(b, x + 0.9)
            with ding('zabor', plus=0.0):
                for p in (x, x2):
                    kiste('h_holz_dunkel', p - 0.05, 0, z - 0.05, p + 0.05, 1.45, z + 0.05, r=0.012)
                    kiste('kp_schnee', p - 0.06, 1.45, z - 0.06, p + 0.06, 1.5, z + 0.06, r=0.02)
                for y in (0.5, 0.9, 1.28):
                    kiste('h_holz_dunkel', x, y, z - 0.02, x2, y + 0.09, z + 0.02, r=0.006)
            x = x2
    kit.hindernis(0.0, z - 0.1, 1.15, z + 0.1); kit.hindernis(3.05, z - 0.1, 3.3, z + 0.1); kit.hindernis(6.75, z - 0.1, B, z + 0.1)


def pfahlschild(feld, x, z, b, h, y, wort, von):
    with ding(wort, von=von, frei=True):
        rohr('stahl', [(x, 0, z), (x, y, z)], 0.035, seg=8)
        kiste('dunkel', x - b / 2 - 0.02, y, z - 0.025, x + b / 2 + 0.02, y + h + 0.04, z + 0.005, r=0.008)
        bild(feld, (x - b / 2, y + 0.02, z + 0.008), (x + b / 2, y + 0.02, z + 0.008), (x + b / 2, y + h + 0.02, z + 0.008), (x - b / 2, y + h + 0.02, z + 0.008))


def schilder():
    pfahlschild('stoi', 6.95, -5.55, 0.8, 0.62, 1.35, 'znak', (5.5, -4.0))
    pfahlschild('kpp', 3.38, -5.62, 0.56, 0.3, 1.55, 'tablichka', (4.5, -4.0))
    pfahlschild('km', 3.25, -1.8, 0.7, 0.5, 1.05, 'ukazatel', (4.8, -1.4))
    pfahlschild('gorod', 6.75, -10.3, 0.9, 0.34, 1.2, 'ukazatel', (5.0, -8.8))
    with ding('termometr', von=(4.3, -5.4), frei=True):
        kiste('weiss', 3.052, 1.3, -5.34, 3.072, 1.78, -5.2, r=0.004)
        bild('thermometer', (3.075, 1.32, -5.21), (3.075, 1.32, -5.33), (3.075, 1.76, -5.33), (3.075, 1.76, -5.21))


def tanne(x, z, h):
    with ding('yolka', von=(x + 1.2 if x < 5 else x - 1.2, z + 0.8)):
        rohr('h_rinde', [(x, 0, z), (x, h * 0.3, z)], h * 0.045, seg=8)
    n = 5
    for i in range(n):
        y = h * (0.18 + i * 0.16)
        r = h * 0.27 * (1 - i / (n + 0.6))
        with ding('yolka', von=(x + 1.2 if x < 5 else x - 1.2, z + 0.8), frei=True, plus=0.0):
            dreh('kp_tanne', [(r, 0), (r * 0.45, h * 0.11), (0.01, h * 0.24)], x, y, z, 12, offen=True)
            dreh('kp_schnee', [(r * 0.55, h * 0.098), (r * 0.3, h * 0.15), (0.012, h * 0.243)], x, y, z, 12, offen=True)


def tannen():
    for x, z, h in ((0.7, -3.0, 2.7), (0.9, -4.6, 2.0), (9.2, -2.2, 2.9), (9.4, -7.4, 2.4), (0.8, -7.6, 3.0), (1.6, -10.9, 3.3), (8.4, -11.2, 3.0), (9.5, -0.9, 1.6)):
        tanne(x, z, h)
    for x, z, h in ((-1.5, -5.0, 3.4), (-1.8, -9.5, 3.8), (11.6, -5.5, 3.6), (11.8, -10.0, 3.2), (-1.2, -1.4, 2.6), (11.5, -1.0, 3.0), (3.0, -13.2, 2.8), (8.0, -13.4, 3.4), (0.2, -13.0, 2.4), (10.4, -12.8, 2.6)):
        with ding('les', frei=True, plus=0.0):
            for i in range(4):
                y = h * (0.1 + i * 0.2)
                r = h * 0.28 * (1 - i / 4.6)
                dreh('kp_tanne', [(r, 0), (0.01, h * 0.32)], x, y, z, 9, offen=True)


def laternen():
    for x, z in ((2.35, -0.9), (6.65, -8.2)):
        with ding('fonar', von=(5.0, z + 1.6), frei=True):
            rohr('dunkel', [(x, 0, z), (x, 2.85, z), (x + (0.3 if x < 5 else -0.3), 3.0, z)], 0.05, seg=8, rund=0.15)
            xa = x + (0.34 if x < 5 else -0.34)
            dreh('dunkel', [(0.14, 0), (0.05, 0.11), (0, 0.13)], xa, 2.9, z, 12)
            kugel('kp_licht', 0.085, xa, 2.89, z, sy=0.7, seg=12, ringe=8)
        w.flaechenlicht(x + (0.34 if x < 5 else -0.34), 2.75, z, 0.25, 0.25, (0, -1, 0), 55, (1.0, 0.8, 0.52))


def tonne():
    x, z = 3.0, -3.0
    with ding('bochka', von=(4.4, -2.6)):
        dreh('h_leder', [(0.26, 0), (0.29, 0.04), (0.29, 0.66), (0.27, 0.72), (0.24, 0.72), (0.24, 0.6)], x, 0, z, 18)
        for y in (0.18, 0.52):
            dreh('dunkel', [(0.295, 0), (0.295, 0.035)], x, y, z, 18, offen=True)
    with ding('ogon', von=(4.4, -2.6), frei=True):
        dreh('h_glut', [(0, 0.6), (0.235, 0.66)], x, 0, z, 14, offen=True)
        for i in range(7):
            a = i * 0.9
            r = 0.13 if i else 0
            dreh('kp_flamme', [(0.06, 0), (0.035, 0.12), (0.001, 0.22 + 0.1 * ZUF.random())], x + math.sin(a) * r, 0.64, z + math.cos(a) * r, 8)
    w.flaechenlicht(x, 1.05, z, 0.35, 0.35, (0, 1, 0), 9, (1.0, 0.5, 0.18))
    w.flaechenlicht(x + 0.35, 0.9, z, 0.3, 0.3, (1, -0.3, 0), 8, (1.0, 0.5, 0.18))
    with ding('drova', von=(4.0, -1.9)):
        for i, (dx, y) in enumerate(((0, 0.06), (0.14, 0.06), (0.28, 0.06), (0.07, 0.17), (0.21, 0.17), (0.14, 0.28))):
            rohr('h_rinde', [(2.2 + dx, y, -2.6), (2.2 + dx, y, -2.15)], 0.062, seg=8)
            kugel('h_eiche', 0.055, 2.2 + dx, y, -2.15, seg=8, ringe=4)
    with ding('skameika', von=(3.2, -0.9)):
        kiste('h_holz', 1.4, 0.4, -3.55, 1.85, 0.46, -2.35, r=0.012)
        for z2 in (-3.45, -2.45):
            kiste('h_holz_dunkel', 1.45, 0, z2 - 0.05, 1.8, 0.4, z2 + 0.05, r=0.008)


def kleines():
    with ding('termos', von=(2.8, -2.0), frei=True):
        dreh('h_blau', [(0.055, 0), (0.06, 0.22), (0.045, 0.25), (0.045, 0.3)], 1.6, 0.46, -2.7, 12)
        zylinder('chrom', 0.04, 0.04, 1.6, 0.76, -2.7, 10)
    with ding('ushanka', von=(2.8, -3.2), frei=True):                               # Fellmütze auf der Bank
        w.polster('h_fell', 1.48, 0.46, -3.3, 1.77, 0.62, -3.02, r=0.07, wulst=0.02)
        for z in (-3.34, -3.02):
            w.polster('h_fell', 1.52, 0.46, z, 1.72, 0.52, z + 0.04, r=0.02)
    with ding('ryukzak', von=(5.6, -1.0)):
        w.rucksack(6.25, 0.0, -1.2, b=0.36, h=0.46, t=0.24, mat='tasche_gruen')
    with ding('konvert', von=(5.6, -1.4), frei=True):
        kiste('h_papier', 6.14, 0.462, -1.22, 6.36, 0.475, -1.08, r=0.003)
        kugel('kp_rot', 0.022, 6.25, 0.478, -1.15, sy=0.4, seg=8, ringe=4)


def kater():
    x, z = 3.72, -4.55
    with ding('kot', von=(4.8, -3.4), frei=True):
        kugel('h_fell', 0.13, x, 0.14, z, sy=1.05, seg=14, ringe=9)
        kugel('h_fell', 0.1, x + 0.02, 0.27, z + 0.03, sy=1.1, seg=12, ringe=8)
        kopf = (x + 0.04, 0.44, z + 0.07)
        kugel('h_fell', 0.085, *kopf, seg=14, ringe=9)
        for d in (-0.05, 0.05):
            dreh('h_fell', [(0.03, 0), (0.001, 0.065)], kopf[0] + d, kopf[1] + 0.055, kopf[2], 8)
        for d in (-0.03, 0.03):
            kugel('h_gruen', 0.016, kopf[0] + d, kopf[1] + 0.012, kopf[2] + 0.076, seg=8, ringe=6)
            kugel('dunkel', 0.008, kopf[0] + d, kopf[1] + 0.012, kopf[2] + 0.09, seg=6, ringe=4)
        kugel('weiss', 0.033, kopf[0], kopf[1] - 0.03, kopf[2] + 0.065, sy=0.6, seg=10, ringe=6)
        kugel('h_rosa', 0.01, kopf[0], kopf[1] - 0.014, kopf[2] + 0.094, seg=6, ringe=4)
        rohr('h_fell', [(x, 0.05, z - 0.1), (x - 0.2, 0.04, z - 0.02), (x - 0.15, 0.035, z + 0.14)], 0.028, seg=8, rund=0.09)
        for d in (-0.05, 0.05):
            rohr('h_fell', [(x + 0.03 + d, 0.24, z + 0.07), (x + 0.035 + d, 0.13, z + 0.125), (x + 0.04 + d, 0.03, z + 0.13)], 0.028, seg=8, rund=0.04)      # Vorderbein
            kugel('weiss', 0.033, x + 0.04 + d, 0.03, z + 0.145, sy=0.7, seg=8, ringe=6)


def hund():
    with ding('konura', von=(5.6, -7.6)):
        kiste('h_brett', 7.4, 0, -8.3, 8.25, 0.55, -7.45, r=0.012)
        bm = bmesh.new()
        for seite, x in ((-1, 7.34), (1, 8.31)):
            v = [bm.verts.new(p) for p in ((x, 0.53, -7.4), (7.825, 0.88, -7.4), (7.825, 0.88, -8.35), (x, 0.53, -8.35))]
            f = bm.faces.new(v if seite < 0 else v[::-1])
        w.fertig(bm, 'kp_rot', scharf=40)
        kiste('dunkel', 7.398, 0.04, -8.05, 7.405, 0.42, -7.7, r=0)
    x, z = 7.05, -7.55                                                             # Hund sitzt davor, schaut zur Straße
    with ding('sobaka', von=(5.4, -7.3), frei=True):
        kugel('h_grau', 0.17, x + 0.08, 0.2, z, sy=0.95, seg=14, ringe=9)
        kugel('h_grau', 0.13, x - 0.03, 0.35, z, sy=1.15, seg=12, ringe=8)
        kopf = (x - 0.1, 0.58, z)
        kugel('h_grau', 0.105, *kopf, seg=14, ringe=9)
        w.polster('h_waesche', kopf[0] - 0.17, 0.52, z - 0.05, kopf[0] - 0.07, 0.59, z + 0.05, r=0.028)
        kugel('dunkel', 0.022, kopf[0] - 0.175, 0.565, z, seg=8, ringe=5)
        for d in (-0.055, 0.055):
            dreh('dunkel', [(0.035, 0), (0.001, 0.1)], kopf[0] + 0.01, 0.65, z + d, 8)
            kugel('dunkel', 0.014, kopf[0] - 0.098, 0.605, z + d * 0.8, seg=6, ringe=4)
            rohr('h_grau', [(x - 0.09, 0.32, z + d * 1.3), (x - 0.13, 0.02, z + d * 1.3)], 0.034, seg=8)
            kugel('h_waesche', 0.042, x - 0.15, 0.028, z + d * 1.3, sy=0.6, seg=8, ringe=5)
        rohr('h_grau', [(x + 0.2, 0.2, z), (x + 0.3, 0.32, z + 0.1), (x + 0.22, 0.45, z + 0.14)], 0.045, seg=8, rund=0.1)


def ferne():
    """Hinter Zaun und Schnee: Hügel, eine Siedlung mit Lichtern, Leuchtturm und ein Schiff auf dem dunklen Fjord."""
    with ding('more', frei=True, plus=0.0):
        kiste('glas_blau', -4, -0.01, -19.0, 14, 0.02, -15.6, r=0)
    for x, rx, h in ((-3.0, 4.5, 2.6), (4.0, 3.2, 1.7), (11.5, 5.0, 3.0)):
        with ding('gora', frei=True, plus=0.0):
            haufen(x, -0.1, -19.6, rx, h, 1.2, 'kp_fern', 3)
    for i, (x, br, hh) in enumerate(((2.6, 0.8, 1.3), (3.55, 1.0, 1.75), (6.0, 0.9, 1.6), (7.0, 1.1, 1.15))):
        with ding('doma', von=(5.0, -11.0), frei=True, plus=0.0):
            kiste('dunkel', x, 0, -15.4, x + br, hh, -14.8, r=0.01)
            for a in range(int(br / 0.28)):
                for b in range(int(hh / 0.3)):
                    if ZUF.random() < 0.6:
                        kiste('kp_scheibe', x + 0.08 + a * 0.28, 0.12 + b * 0.3, -14.8, x + 0.2 + a * 0.28, 0.27 + b * 0.3, -14.792, r=0)
    with ding('mayak', frei=True, plus=0.0):
        dreh('weiss', [(0.32, 0), (0.2, 2.6), (0.26, 2.66)], 10.6, 0, -15.2, 14)
        dreh('kp_rot', [(0.27, 1.1), (0.245, 1.6)], 10.6, 0, -15.2, 14, offen=True)
        kugel('kp_licht', 0.17, 10.6, 2.83, -15.2, seg=10, ringe=7)
        dreh('dunkel', [(0.25, 0), (0.02, 0.22)], 10.6, 2.98, -15.2, 12)
    with ding('korabl', frei=True, plus=0.0):
        kiste('dunkel', 4.0, 0.02, -17.3, 6.0, 0.42, -16.8, r=0.08)
        kiste('stahl', 4.6, 0.42, -17.2, 5.3, 0.75, -16.9, r=0.03)
        rohr('dunkel', [(4.9, 0.75, -17.05), (4.9, 1.4, -17.05)], 0.025, seg=6)
        for x in (4.75, 5.0, 5.15):
            kiste('kp_scheibe', x, 0.55, -16.9, x + 0.08, 0.65, -16.89, r=0)


def himmel():
    zone('siyanie', -5, 6.0, -T - 9, B + 5, 6.2, 4)
    zone('siyanie', -5, 2.7, -T - 9.2, B + 5, 6.0, -T - 9)
    for q in ((-5, 1.0, -T - 9, -4.8, 6.0, 4), (B + 4.8, 1.0, -T - 9, B + 5, 6.0, 4), (-5, 1.0, 3.8, B + 5, 6.0, 4)):
        zone('nebo', *q)
    zone('nebo', -5, 0.0, -T - 9.3, B + 5, 2.7, -T - 9.1)
    for q in ((-5, -0.1, -T - 9, -4.6, 1.0, 4), (B + 4.6, -0.1, -T - 9, B + 5, 1.0, 4), (-5, -0.1, 3.5, B + 5, 1.0, 4)):
        zone('sneg', *q)
    zone('luna', 5.3, 3.4, -13.1, 6.3, 4.4, -13.0, stueck=True)
