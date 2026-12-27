"""Zoofachgeschäft im GUM (Modul zoomagazin), 7,0 × 5,0 m: Gehege an der Nordwand (Hamster, zwei Meerschweinchen, zwei Kaninchen,
Schildkröte), Futterregal im Westen, Ara Ke'sha und Kratzbaum mit Ladenkatze Mu'sja im Osten, Tür zur Aquaristik, Theke im Südwesten."""
import math
import random

from mathutils import Matrix

import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, dreh_bild, gruppe, kiste, kugel, material, rohr, schlauch, topfpflanze, zylinder

AUGEN = [(0.4, -4.7, 6.6, -0.3)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.07, 0.075, 0.08)
FLAECHEN = kit.flaechen_json
B, T, H = 7.0, 5.0, 2.9
RND = random.Random(8)


def bau():
    stoffe.alles(); kit.tafel('zoomagazin')
    material('zo_wand', '#e6ecd4', 'korn', 0.5, glanz=0.08, rau=0.85)
    material('zo_stroh', '#dcb864', 'holz', 0.2)
    material('zo_sand', '#d9bd86', 'korn', 0.2)
    material('zo_braun', '#9a6236', glanz=0.04, rau=0.92)
    material('zo_weiss', '#f2ede4', glanz=0.04, rau=0.92)
    material('zo_grau', '#a09a92', glanz=0.04, rau=0.92)
    material('zo_gold', '#d59a52', glanz=0.05, rau=0.9)
    material('zo_blau', '#1f6fc0', glanz=0.3, rau=0.45)
    material('zo_gelb', '#f0b720', glanz=0.3, rau=0.45)
    material('zo_gruen', '#4f8a3a', glanz=0.25, rau=0.5)
    material('zo_panzer', '#6a6a2c', 'leder', 0.15, glanz=0.45, rau=0.35)
    r = Raum(B, T, H, waende='zo_wand', boden='h_fliese', stuck=True, fenster=[('S', 4.9, 6.5, 0.8, 2.2)],
             tueren=[('S', 2.95, 3.95, 2.15), ('O', -2.45, -1.45, 2.15)], aussicht='strasse')
    r.schalter('S', 4.36); kit.zone('vyklyuchatel', 4.315, 1.055, -0.03, 4.405, 1.145, 0.0, stueck=True); kit.zone('podokonnik', 4.82, 0.76, -0.16, 6.58, 0.815, 0.1, stueck=True); r.steckdose('W', -0.9)
    schilder(r)
    hamster_ecke(); meerschweine(); kaninchen(); terrarium(); wandschmuck(r)
    ara_ecke(); kratzbaum(); koerbchen()
    regale(r); theke(); kleines(r)
    for x in (1.9, 5.1):
        kit.deckenlampe(x, -2.5, H, r=0.28, art='flach', watt=36, farbe=(1.0, 0.95, 0.87))
    aufhellung(r, 30)


def _liegend(x, y, z, achse='z'):
    m = Matrix.Rotation(math.radians(90), 4, 'X' if achse == 'z' else 'Y')
    return Matrix.Translation(w.P(x, y, z)) @ m @ Matrix.Translation(-w.P(x, 0, 0))


def liegend(mat, profil, x, y, z, seg=16, achse='z', **kw):
    o = dreh(mat, profil, x, 0, 0, seg, **kw)
    o.data.transform(_liegend(x, y, z, achse))
    return o


def bild_s(feld, x1, x2, y1, y2, z):
    """Bild, das nach Süden schaut."""
    bild(feld, (x1, y1, z), (x2, y1, z), (x2, y2, z), (x1, y2, z))


def platte(mat, x1, y1, z1, x2, y2, z2, ohne=('-y',)):
    """Kiste ohne die unsichtbaren Seiten ('-y' unten, '-z' hinten …) – auf verdeckten Flächen soll keine Wortprüfung landen."""
    import bmesh
    kiste(mat, x1, y1, z1, x2, y2, z2, r=0)
    o = w.TEILE[-1]
    achse = {'+x': (1, 0, 0), '-x': (-1, 0, 0), '+y': (0, 0, 1), '-y': (0, 0, -1), '+z': (0, -1, 0), '-z': (0, 1, 0)}          # Raum → Blender
    bm = bmesh.new(); bm.from_mesh(o.data); bm.normal_update()
    weg = [f for f in bm.faces if any(sum(a * b for a, b in zip(f.normal, achse[k])) > 0.9 for k in ohne)]
    bmesh.ops.delete(bm, geom=weg, context='FACES')
    bm.to_mesh(o.data); bm.free()


def schilder(r):
    with ding('vyveska', frei=True):
        kiste('h_holz', 1.9, 2.3, -T + 0.001, 5.1, 2.86, -T + 0.03, r=0.01)
        bild_s('vyveska', 1.98, 5.02, 2.29, 2.85, -T + 0.033)
    with ding('ukazatel', von=(5.3, -2.0), frei=True):                              # Schild über der Tür zur Aquaristik
        kiste('h_lack', B - 0.03, 2.28, -2.56, B - 0.001, 2.72, -1.34, r=0.006)
        x = B - 0.033
        bild('akva', (x, 2.31, -2.52), (x, 2.31, -1.38), (x, 2.69, -1.38), (x, 2.69, -2.52))
    with ding('plakat', von=(1.8, -2.6), frei=True):
        x = 0.02
        kiste('h_holz', 0.001, 1.35, -1.3, x - 0.004, 2.25, -0.6, r=0.006)
        bild('plakat', (x, 1.38, -0.63), (x, 1.38, -1.27), (x, 2.22, -1.27), (x, 2.22, -0.63))


# ------------------------------------------------------------------ Tiere
def augen(x, y, z, d, r=0.009):
    for s in (-d, d):
        kugel('dunkel', r, x + s, y, z, seg=8, ringe=5)


def nager(x, y, z, fell, fleck, s=1.0, ry=0, ohr=1.0, lang=1.0):
    """Sitzt, schaut bei ry=0 nach Süden: glatter Rumpf, abgesetzter Kopf mit Schnauze, Ohren, Pfoten."""
    with gruppe((x, y, z), ry):
        schlauch(fell, [(x, y + 0.05 * s, z - 0.1 * s * lang, 0.02 * s), (x, y + 0.062 * s, z - 0.075 * s * lang, 0.052 * s), (x, y + 0.066 * s, z - 0.035 * s * lang, 0.064 * s),
                        (x, y + 0.058 * s, z + 0.015 * s, 0.052 * s), (x, y + 0.055 * s, z + 0.05 * s, 0.035 * s)], seg=18)
        kugel(fell, 0.047 * s, x, y + 0.1 * s, z + 0.068 * s, sy=0.92, seg=18, ringe=12)          # Kopf
        kugel(fleck, 0.026 * s, x, y + 0.084 * s, z + 0.103 * s, sy=0.8, seg=14, ringe=9)          # Schnauze
        kugel(fleck, 0.03 * s, x + 0.025 * s, y + 0.07 * s, z - 0.045 * s, sy=0.85, seg=14, ringe=9)  # Fleck auf der Flanke
        for d in (-0.032, 0.032):
            kugel(fell, 0.019 * s * ohr, x + d * s, y + 0.143 * s, z + 0.052 * s, seg=12, ringe=8)
            kugel('h_rosa', 0.012 * s * ohr, x + d * s, y + 0.143 * s, z + 0.066 * s * (1 + 0.1 * (ohr - 1)), seg=8, ringe=5)
            kugel(fleck, 0.018 * s, x + d * s, y + 0.013 * s, z + 0.07 * s, sy=0.65, seg=10, ringe=6)
            kugel(fell, 0.026 * s, x + d * 1.5 * s, y + 0.026 * s, z - 0.055 * s * lang, sy=0.9, seg=10, ringe=7)
        augen(x, y + 0.112 * s, z + 0.108 * s, 0.026 * s, 0.0085 * s)
        kugel('h_rosa', 0.0085 * s, x, y + 0.092 * s, z + 0.13 * s, seg=8, ringe=5)


def rahmen(wort, x1, z1, x2, z2, y1, y2, von, d=0.03):
    """Vier schmale Klickflächen ringsum (Brett oder Holm eines Geheges)."""
    for q in ((x1, z1, x2, z1 + d), (x1, z2 - d, x2, z2), (x1, z1 + d, x1 + d, z2 - d), (x2 - d, z1 + d, x2, z2 - d)):
        kit.zone(wort, q[0], y1, q[1], q[2], y2, q[3], stueck=True, von=von)


def gitter(x1, z1, x2, z2, y, hoch, abstand=0.08, dicke=0.0035, mat='chrom', holm=True, frei=True):
    """Gitter ringsum: senkrechte Stäbe und zwei Holme."""
    for a, b, c, d in ((x1, z1, x2, z1), (x2, z1, x2, z2), (x2, z2, x1, z2), (x1, z2, x1, z1)):
        l = math.hypot(c - a, d - b); n = max(1, round(l / abstand))
        for i in range(n):
            x, z = a + (c - a) * i / n, b + (d - b) * i / n
            rohr(mat, [(x, y, z), (x, y + hoch, z)], dicke, seg=4)
        if holm:
            for yy in (y + hoch, y + hoch * 0.45):
                rohr(mat, [(a, yy, b), (c, yy, d)], dicke * 1.6, seg=4)


def stroh(x1, x2, y, z1, z2, n=60):
    for i in range(n):
        x, z = RND.uniform(x1, x2), RND.uniform(z1, z2)
        a = RND.uniform(0, 6.3); l = RND.uniform(0.03, 0.09)
        rohr('zo_stroh', [(x, y + RND.uniform(0, 0.015), z), (x + math.cos(a) * l, y + RND.uniform(0.0, 0.03), z + math.sin(a) * l)], 0.004, seg=3)


def schild(wort, feld, x, y, z, b=0.21, h=0.11):
    with ding(wort, von=(x, z + 1.6), frei=True):
        kiste('h_lack', x - b / 2 - 0.008, y - 0.006, z - 0.01, x + b / 2 + 0.008, y + h + 0.006, z, r=0.003)
        bild_s(feld, x - b / 2, x + b / 2, y, y + h, z + 0.002)


def wandschmuck(r):
    with ding('polka', von=(3.5, -2.8), frei=True):                                  # Brett über den Gehegen
        kiste('h_eiche', 1.9, 1.18, -T + 0.001, 5.0, 1.22, -T + 0.28, r=0.006)
        for x in (2.0, 3.4, 4.86):
            kiste('h_holz', x, 1.02, -T + 0.001, x + 0.05, 1.18, -T + 0.14, r=0.004)
    with ding('seno', von=(2.8, -2.8), frei=True):                                   # Heupakete
        for x in (2.0, 2.4):
            kiste('zo_stroh', x, 1.222, -4.96, x + 0.34, 1.44, -4.76, r=0.04, seg=2)
            for a in (0.07, 0.23):
                kiste('h_rot' if x < 2.2 else 'h_blau', x + a, 1.218, -4.962, x + a + 0.04, 1.444, -4.755, r=0)
    with ding('korm', von=(3.5, -2.8), frei=True):
        for x, feld, m in ((2.95, 'sack_homyak', 'h_senf'), (3.3, 'sack_homyak', 'h_senf'), (3.65, 'sack_ptiza', 'h_gruen')):
            kiste(m, x, 1.222, -4.93, x + 0.26, 1.56, -4.77, r=0.05, seg=2)
            bild_s(feld, x + 0.035, x + 0.225, 1.25, 1.52, -4.767)
    with ding('perenoska', von=(4.4, -2.8), frei=True):
        kiste('h_blau', 4.15, 1.222, -4.96, 4.75, 1.56, -4.72, r=0.07, seg=2)
        kiste('dunkel', 4.25, 1.27, -4.725, 4.55, 1.5, -4.715, r=0.01)
        for i in range(6):
            x = 4.27 + i * 0.05
            rohr('chrom', [(x, 1.27, -4.71), (x, 1.5, -4.71)], 0.004, seg=4)
        rohr('dunkel', [(4.35, 1.56, -4.84), (4.35, 1.63, -4.84), (4.55, 1.63, -4.84), (4.55, 1.56, -4.84)], 0.012, seg=8, rund=0.03)
    r.bild('bild_tiere', 'N', 2.75, 1.93, 0.72, 0.52, wort='kartina', rahmen='h_holz')
    r.bild('bild_fuettern', 'N', 4.25, 1.93, 0.55, 0.42, wort='kartina', rahmen='h_holz_dunkel')


def hamster_ecke():
    x1, x2, z1, z2 = 0.45, 1.55, -4.85, -4.3
    with ding('tumba', von=(1.0, -3.0)):
        kiste('h_eiche', x1 - 0.05, 0.72, z1 - 0.03, x2 + 0.05, 0.77, z2 + 0.03, r=0.01)
        for x in (x1, x2 - 0.06):
            for z in (z1, z2 - 0.06):
                kiste('h_holz', x, 0, z, x + 0.06, 0.72, z + 0.06, r=0.006)
    gitter(x1 + 0.012, z1 + 0.012, x2 - 0.012, z2 - 0.012, 0.86, 0.46, abstand=0.1)
    for i in range(5):
        x = x1 + 0.12 + i * 0.215
        rohr('chrom', [(x, 1.32, z1 + 0.012), (x, 1.32, z2 - 0.012)], 0.0035, seg=4)
    rahmen('kletka', x1, z1, x2, z2, 0.772, 0.868, (1.0, -3.0))
    rahmen('kletka', x1, z1, x2, z2, 1.295, 1.335, (1.0, -3.0))
    with ding('kletka', von=(1.0, -3.0), frei=True, kasten=False):                  # Käfig: Wanne und Gitter
        platte('h_blau', x1, 0.772, z1, x2, 0.86, z2, ohne=('-y',))
    with ding('opilki', von=(1.0, -3.0), frei=True):
        platte('zo_sand', x1 + 0.025, 0.855, z1 + 0.025, x2 - 0.025, 0.875, z2 - 0.025)
        for i in range(50):
            kugel('zo_sand', 0.012, RND.uniform(x1 + 0.06, x2 - 0.06), 0.877, RND.uniform(z1 + 0.06, z2 - 0.06), sy=0.4, seg=6, ringe=4)
    with ding('koleso', von=(1.0, -3.0), frei=True):
        xm, ym, zm, rad = 0.72, 1.04, -4.66, 0.14
        for z in (zm - 0.035, zm + 0.035):
            rohr('h_rot', [(xm + rad * math.cos(i * math.pi / 12), ym + rad * math.sin(i * math.pi / 12), z) for i in range(25)], 0.007, seg=5)
            for i in range(6):
                a = i * math.pi / 3
                rohr('h_rot', [(xm, ym, z), (xm + rad * math.cos(a), ym + rad * math.sin(a), z)], 0.004, seg=4)
        for i in range(16):
            a = i * math.pi / 8
            rohr('chrom', [(xm + rad * math.cos(a), ym + rad * math.sin(a), zm - 0.035), (xm + rad * math.cos(a), ym + rad * math.sin(a), zm + 0.035)], 0.003, seg=4)
        rohr('chrom', [(xm, ym, zm - 0.06), (xm - 0.1, 0.87, zm - 0.06)], 0.006, seg=5)
    with ding('domik', von=(1.0, -3.0), frei=True):                                  # Schlafhäuschen
        kiste('h_eiche', 1.14, 0.875, -4.78, 1.44, 1.03, -4.56, r=0.01)
        dreh('h_holz_dunkel', [(0.2, 0), (0.14, 0.05), (0.0, 0.11)], 1.29, 1.03, -4.67, 4, scharf=20)
        liegend('dunkel', [(0.045, 0), (0.045, 0.006)], 1.25, 0.93, -4.561, 16)
    kit.zone('homyak', 0.88, 0.9, -4.54, 1.02, 1.04, -4.4, stueck=True, von=(1.0, -3.2))
    with ding('homyak', von=(1.0, -3.2), frei=True, plus=0.015, kasten=False):
        nager(0.95, 0.875, -4.47, 'zo_gold', 'zo_weiss', s=1.05, ry=20)
    with ding('miska', von=(1.0, -3.0), frei=True):
        dreh('h_ton', [(0.045, 0), (0.06, 0.035), (0.05, 0.035), (0.04, 0.012), (0, 0.012)], 1.33, 0.875, -4.42, 14, scharf=50)
        for i in range(8):
            kugel('zo_braun', 0.008, 1.33 + RND.uniform(-0.025, 0.025), 0.895, -4.42 + RND.uniform(-0.025, 0.025), seg=6, ringe=4)
    with ding('poilka', von=(1.0, -3.0), frei=True):
        zylinder('h_grau', 0.03, 0.13, 0.55, 1.02, -4.33, 10); zylinder('h_blau', 0.032, 0.03, 0.55, 1.15, -4.33, 10)
        rohr('chrom', [(0.55, 1.02, -4.33), (0.55, 0.97, -4.36), (0.58, 0.95, -4.4)], 0.006, seg=6, rund=0.02)
    schild('tsennik', 'cen_homyak', 1.0, 0.56, z2 + 0.042)


def meerschweine():
    x1, x2, z1, z2 = 1.85, 3.25, -4.9, -4.2
    gitter(x1 + 0.015, z1 + 0.015, x2 - 0.015, z2 - 0.015, 0.2, 0.22, abstand=0.12, mat='h_holz', dicke=0.006)
    rahmen('volyer', x1, z1, x2, z2, 0.0, 0.19, (2.5, -2.8))
    rahmen('volyer', x1, z1, x2, z2, 0.395, 0.435, (2.5, -2.8))
    with ding('volyer', von=(2.5, -2.8), kasten=False):
        for a in ((x1, z1, x2, z1 + 0.03), (x1, z2 - 0.03, x2, z2), (x1, z1 + 0.031, x1 + 0.03, z2 - 0.031), (x2 - 0.03, z1 + 0.031, x2, z2 - 0.031)):
            kiste('h_eiche', a[0], 0, a[1], a[2], 0.2, a[3], r=0.008)
    with ding('opilki', von=(2.5, -2.8), frei=True):
        platte('zo_sand', x1 + 0.035, 0.0, z1 + 0.035, x2 - 0.035, 0.04, z2 - 0.035)
    with ding('seno', von=(2.5, -2.8), frei=True):
        stroh(1.9, 2.12, 0.045, -4.8, -4.55, 90)
    with ding('svinka', von=(2.5, -3.0), frei=True):
        nager(2.36, 0.042, -4.4, 'zo_braun', 'zo_weiss', s=1.55, ry=35, lang=1.25, ohr=0.8)
    with ding('svinka', von=(2.5, -3.0), frei=True):
        nager(2.72, 0.042, -4.45, 'zo_weiss', 'dunkel', s=1.45, ry=-50, lang=1.25, ohr=0.8)
    with ding('domik', von=(2.5, -2.8), frei=True):
        for x in (2.76, 3.16):
            kiste('h_holz', x, 0.04, -4.87, x + 0.03, 0.22, -4.62, r=0.006)
        kiste('h_eiche', 2.73, 0.22, -4.89, 3.21, 0.26, -4.6, r=0.01)
    with ding('miska', von=(2.5, -2.8), frei=True):
        dreh('h_ton', [(0.06, 0), (0.08, 0.05), (0.068, 0.05), (0.055, 0.015), (0, 0.015)], 3.04, 0.04, -4.38, 14, scharf=50)
        schlauch('h_rot', [(3.01, 0.085, -4.36, 0.02), (3.06, 0.09, -4.36, 0.028), (3.1, 0.085, -4.36, 0.008)], seg=8)
    schild('tsennik', 'cen_svinka', 2.9, 0.06, z2 + 0.012)


def kaninchen():
    x1, x2, z1, z2 = 3.5, 5.05, -4.9, -4.1
    gitter(x1 + 0.015, z1 + 0.015, x2 - 0.015, z2 - 0.015, 0.16, 0.36, abstand=0.13, mat='h_holz', dicke=0.007)
    rahmen('volyer', x1, z1, x2, z2, 0.0, 0.155, (4.2, -2.8))
    rahmen('volyer', x1, z1, x2, z2, 0.49, 0.53, (4.2, -2.8))
    with ding('volyer', von=(4.2, -2.8), kasten=False):
        for a in ((x1, z1, x2, z1 + 0.03), (x1, z2 - 0.03, x2, z2), (x1, z1 + 0.031, x1 + 0.03, z2 - 0.031), (x2 - 0.03, z1 + 0.031, x2, z2 - 0.031)):
            kiste('h_brett', a[0], 0, a[1], a[2], 0.16, a[3], r=0.008)
    with ding('seno', von=(4.2, -2.8), frei=True):
        platte('zo_stroh', x1 + 0.035, 0.0, z1 + 0.035, x2 - 0.035, 0.03, z2 - 0.035)
        stroh(x1 + 0.1, x2 - 0.1, 0.035, z1 + 0.1, z2 - 0.1, 110)
    for x, z, ry, fell, fleck in ((3.95, -4.45, 30, 'zo_grau', 'zo_weiss'), (4.6, -4.55, -40, 'zo_weiss', 'zo_braun')):
        with ding('krolik', von=(4.2, -3.0), frei=True):
            nager(x, 0.035, z, fell, fleck, s=1.85, ry=ry, ohr=0.25)
            with gruppe((x, 0.035, z), ry):                                          # lange Ohren und Puschel
                for d in (-0.042, 0.042):
                    schlauch(fell, [(x + d, 0.29, z + 0.11, 0.022), (x + d * 1.3, 0.37, z + 0.085, 0.03), (x + d * 1.6, 0.46, z + 0.055, 0.012)], seg=12, flach=0.5)
                    schlauch('h_rosa', [(x + d, 0.3, z + 0.123, 0.009), (x + d * 1.3, 0.37, z + 0.102, 0.016), (x + d * 1.55, 0.435, z + 0.076, 0.005)], seg=8, flach=0.4)
                kugel('zo_weiss', 0.045, x, 0.135, z - 0.21, seg=14, ringe=9)
    with ding('miska', von=(4.2, -2.8), frei=True):
        dreh('h_ton', [(0.07, 0), (0.09, 0.05), (0.078, 0.05), (0.065, 0.015), (0, 0.015)], 4.78, 0.035, -4.3, 14, scharf=50)
        for d in (-0.02, 0.025):
            schlauch('h_rost', [(4.78 + d - 0.05, 0.09, -4.3, 0.016), (4.78 + d + 0.05, 0.095, -4.3 + d, 0.005)], seg=8)
    schild('tsennik', 'cen_krolik', 4.55, 0.04, z2 + 0.012)


def terrarium():
    x1, x2, z1, z2 = 5.35, 6.65, -4.9, -4.28
    with ding('tumba', von=(5.6, -3.0)):
        kiste('h_holz', x1, 0.02, z1, x2, 0.68, z2, r=0.012)
        for a, b in ((x1 + 0.05, (x1 + x2) / 2 - 0.02), ((x1 + x2) / 2 + 0.02, x2 - 0.05)):
            kiste('h_eiche', a, 0.09, z2 - 0.002, b, 0.6, z2 + 0.012, r=0.008)
            kugel('messing', 0.016, (a + b) / 2, 0.38, z2 + 0.022, seg=8, ringe=5)
    with ding('terrarium', von=(5.6, -3.0), frei=True):                              # offener Rahmen ohne Scheiben
        kiste('h_holz_dunkel', x1, 0.68, z1, x2, 0.78, z2, r=0.008)
        for x in (x1, x2 - 0.035):
            for z in (z1, z2 - 0.035):
                kiste('dunkel', x, 0.78, z, x + 0.035, 1.3, z + 0.035, r=0.004)
        for a in ((x1, z1, x2, z1 + 0.035), (x1, z2 - 0.035, x2, z2), (x1, z1 + 0.036, x1 + 0.035, z2 - 0.036), (x2 - 0.035, z1 + 0.036, x2, z2 - 0.036)):
            kiste('dunkel', a[0], 1.3, a[1], a[2], 1.335, a[3], r=0.004)
    with ding('pesok', von=(5.6, -3.0), frei=True):
        kiste('zo_sand', x1 + 0.04, 0.781, z1 + 0.04, x2 - 0.04, 0.8, z2 - 0.04, r=0.004)
    with ding('kamen', von=(5.6, -3.0), frei=True):
        for x, z, rr in ((5.55, -4.72, 0.11), (5.7, -4.78, 0.07), (6.45, -4.55, 0.07)):
            kugel('h_grau', rr, x, 0.8 + rr * 0.4, z, sy=0.6, seg=10, ringe=6)
    with ding('cherepakha', von=(5.8, -3.1), frei=True):
        x, y, z = 6.02, 0.8, -4.52
        kugel('zo_panzer', 0.13, x, y + 0.055, z, sy=0.62, seg=14, ringe=9)
        dreh('h_senf', [(0.122, 0.03), (0.13, 0.05)], x, y, z, 14, offen=True)
        schlauch('zo_gruen', [(x + 0.1, y + 0.055, z + 0.02, 0.03), (x + 0.16, y + 0.085, z + 0.04, 0.028), (x + 0.2, y + 0.1, z + 0.05, 0.035), (x + 0.235, y + 0.098, z + 0.058, 0.014)], seg=10)
        for d in (-0.018, 0.018):
            kugel('dunkel', 0.007, x + 0.214 - d * 0.3, y + 0.115, z + 0.05 + d * 1.5, seg=8, ringe=5)
        for dx, dz in ((0.09, 0.09), (0.09, -0.09), (-0.09, 0.09), (-0.09, -0.09)):
            schlauch('zo_gruen', [(x + dx * 0.8, y + 0.04, z + dz * 0.8, 0.028), (x + dx * 1.15, y + 0.012, z + dz * 1.15, 0.025)], seg=8)
        schlauch('h_blatt', [(x + 0.22, 0.805, -4.42, 0.03), (x + 0.28, 0.805, -4.4, 0.04), (x + 0.33, 0.804, -4.42, 0.008)], seg=8, flach=0.25)   # Salatblatt
    topfpflanze(5.87, 0.8, -4.8, 0.22, wort='rasteniye', topf='h_ton', r=0.05, von=(5.8, -3.0))
    with ding('lampa', von=(5.6, -3.0), frei=True):                                  # Wärmelampe
        rohr('dunkel', [(5.62, 1.3, -4.7), (5.62, 1.56, -4.72), (5.82, 1.56, -4.6), (5.86, 1.46, -4.56)], 0.01, seg=6, rund=0.06)
        dreh('dunkel', [(0.085, 0), (0.06, 0.06), (0.02, 0.09)], 5.87, 1.38, -4.55, 14, offen=True)
        kugel('h_glut', 0.035, 5.87, 1.4, -4.55, seg=10, ringe=6)
    w.flaechenlicht(5.87, 1.34, -4.55, 0.1, 0.1, (0, -1, 0), 3.5, (1.0, 0.75, 0.45))
    schild('tsennik', 'cen_cherepaha', 6.0, 0.69, z2 + 0.014, h=0.085, b=0.2)


def ara_ecke():
    x, z = 6.45, -3.55
    with ding('zherdochka', von=(5.0, -3.0)):
        zylinder('h_holz_dunkel', 0.26, 0.05, x, 0, z, 18)
        rohr('h_holz', [(x, 0.05, z), (x, 1.32, z)], 0.035, seg=10)
        rohr('h_eiche', [(x, 1.32, z - 0.28), (x, 1.32, z + 0.31)], 0.025, seg=10)
        rohr('h_eiche', [(x - 0.05, 0.82, z), (x - 0.3, 0.9, z)], 0.02, seg=8)
    with ding('kormushka', von=(5.0, -3.0), frei=True):
        dreh('chrom', [(0.045, 0), (0.065, 0.05), (0.055, 0.05), (0.04, 0.012), (0, 0.012)], x, 1.325, z + 0.33, 14, scharf=50)
    with ding('popugay', von=(5.1, -3.3), frei=True):                                # Ara, schaut nach Westen in den Laden
        y = 1.345
        with gruppe((x, y, z), -75):
            schlauch('zo_blau', [(x, y + 0.02, z - 0.03, 0.04), (x, y + 0.12, z - 0.02, 0.085), (x, y + 0.23, z + 0.005, 0.07), (x, y + 0.3, z + 0.02, 0.058)], seg=14)
            schlauch('zo_gelb', [(x, y + 0.06, z + 0.028, 0.04), (x, y + 0.14, z + 0.045, 0.06), (x, y + 0.23, z + 0.052, 0.035)], seg=12)
            kugel('zo_blau', 0.064, x, y + 0.34, z + 0.025, seg=14, ringe=9)
            for s in (-1, 1):
                kugel('weiss', 0.027, x + s * 0.047, y + 0.343, z + 0.058, sy=0.9, seg=10, ringe=6)
                kugel('dunkel', 0.008, x + s * 0.062, y + 0.349, z + 0.075, seg=8, ringe=5)
                schlauch('zo_blau', [(x + s * 0.068, y + 0.21, z - 0.0, 0.028), (x + s * 0.082, y + 0.11, z - 0.05, 0.04), (x + s * 0.045, y - 0.03, z - 0.12, 0.012)], seg=8, flach=1.0)
                rohr('h_grau', [(x + s * 0.03, y + 0.03, z), (x + s * 0.03, y - 0.015, z + 0.012)], 0.012, seg=6)
            kugel('zo_gruen', 0.025, x, y + 0.397, z + 0.04, sy=0.5, seg=8, ringe=5)
            schlauch('dunkel', [(x, y + 0.35, z + 0.078, 0.026), (x, y + 0.34, z + 0.112, 0.022), (x, y + 0.305, z + 0.122, 0.006)], seg=10)
            for s, m, dz in ((-0.035, 'zo_blau', 0.0), (0.035, 'zo_gelb', 0.0), (0.0, 'h_rot', -0.022)):
                schlauch(m, [(x + s, y + 0.04, z - 0.08 + dz, 0.019), (x + s * 1.2, y - 0.12, z - 0.14 + dz, 0.017), (x + s * 1.4, y - 0.32, z - 0.18 + dz, 0.005)], seg=8, flach=0.4)
    with ding('kesha', von=(5.0, -3.0), frei=True):                                  # Namensschild
        kiste('h_eiche', x - 0.05, 1.02, z - 0.14, x - 0.035, 1.12, z + 0.14, r=0.004)
        bild('kesha', (x - 0.052, 1.025, z - 0.13), (x - 0.052, 1.025, z + 0.13), (x - 0.052, 1.115, z + 0.13), (x - 0.052, 1.115, z - 0.13))
    with ding('zerkaltse', von=(5.0, -3.0), frei=True):
        rohr('chrom', [(x, 1.3, z - 0.25), (x, 1.18, z - 0.25)], 0.003, seg=4)
        liegend('spiegel', [(0.04, 0), (0.04, 0.008)], x - 0.004, 1.14, z - 0.25, 18, achse='x')
    with ding('kolokolchik', von=(5.0, -3.0), frei=True):
        rohr('h_rot', [(x, 1.3, z + 0.11), (x, 1.21, z + 0.11)], 0.003, seg=4)
        dreh('messing', [(0.036, 0), (0.028, 0.02), (0.02, 0.045), (0, 0.055)], x, 1.155, z + 0.11, 12, scharf=50)


def kratzbaum():
    x, z = 6.55, -0.95
    with ding('kogtetochka', von=(5.2, -1.4)):
        kiste('h_frottee', x - 0.32, 0, z - 0.32, x + 0.32, 0.06, z + 0.32, r=0.02)
        for dx, dz, h in ((-0.14, -0.14, 0.55), (0.14, 0.12, 1.12)):
            zylinder('h_korb', 0.055, h - 0.06, x + dx, 0.06, z + dz, 12)
        kiste('h_frottee', x - 0.36, 0.55, z - 0.36, x + 0.08, 0.61, z + 0.04, r=0.02)
        kiste('h_frottee', x - 0.16, 1.12, z - 0.18, x + 0.4, 1.18, z + 0.36, r=0.02)
        dreh('h_frottee', [(0.14, 0), (0.17, 0.07), (0.15, 0.07), (0.12, 0.02), (0, 0.02)], x - 0.13, 0.61, z - 0.16, 16, scharf=50)
    with ding('myshka', von=(5.2, -1.4), frei=True):                                 # Spielmaus am Faden
        rohr('h_creme', [(x - 0.14, 1.12, z - 0.17), (x - 0.17, 0.86, z - 0.2)], 0.003, seg=4)
        schlauch('h_grau', [(x - 0.17, 0.86, z - 0.2, 0.008), (x - 0.17, 0.82, z - 0.2, 0.03), (x - 0.17, 0.78, z - 0.2, 0.022)], seg=10)
    with ding('koshka', von=(5.3, -1.6), frei=True):                                 # Musja liegt oben
        y = 1.18
        with gruppe((x + 0.12, y, z + 0.08), -70):
            cx, cz = x + 0.12, z + 0.08
            schlauch('zo_grau', [(cx, y + 0.08, cz - 0.17, 0.06), (cx, y + 0.1, cz - 0.08, 0.1), (cx, y + 0.095, cz + 0.05, 0.085)], seg=14)
            kugel('zo_grau', 0.075, cx, y + 0.17, cz + 0.13, sy=0.88, seg=14, ringe=9)
            for d in (-0.042, 0.042):
                dreh('zo_grau', [(0.028, 0), (0.0, 0.055)], cx + d, y + 0.215, cz + 0.12, 6)
                kugel('zo_gelb', 0.013, cx + d * 0.7, y + 0.185, cz + 0.196, seg=8, ringe=5)
                kugel('dunkel', 0.005, cx + d * 0.7, y + 0.185, cz + 0.209, seg=6, ringe=4)
                schlauch('zo_weiss', [(cx + d, y + 0.035, cz + 0.06, 0.027), (cx + d, y + 0.025, cz + 0.19, 0.025)], seg=8)
            kugel('zo_weiss', 0.03, cx, y + 0.145, cz + 0.187, sy=0.7, seg=10, ringe=6)
            kugel('h_rosa', 0.01, cx, y + 0.158, cz + 0.217, seg=8, ringe=5)
            schlauch('zo_grau', [(cx, y + 0.07, cz - 0.2, 0.03), (cx + 0.1, y + 0.05, cz - 0.2, 0.028), (cx + 0.14, y + 0.04, cz - 0.04, 0.02)], seg=8)
    with ding('nadpis', von=(5.2, -1.4), frei=True):
        bild('ne_prodayotsya', (B - 0.004, 1.55, z - 0.2), (B - 0.004, 1.55, z + 0.24), (B - 0.004, 1.73, z + 0.24), (B - 0.004, 1.73, z - 0.2))


def koerbchen():
    for i in range(16):
        a = i * math.pi / 8
        cx, cz = 5.45 + 0.325 * math.cos(a), -2.95 + 0.325 * math.sin(a)
        kit.zone('lezhanka', cx - 0.06, 0.0, cz - 0.06, cx + 0.06, 0.182, cz + 0.06, stueck=True, von=(5.0, -2.9))
    kit.zone('lezhanka', 5.21, 0.0, -3.19, 5.69, 0.095, -2.71, stueck=True, von=(5.0, -2.9))
    with ding('lezhanka', von=(5.0, -2.9), kasten=False):
        for x, z, rr, m in ((5.45, -2.95, 0.36, 'h_rost'),):
            dreh('h_korb', [(rr * 0.82, 0), (rr, 0.09), (rr, 0.18), (rr * 0.86, 0.18), (rr * 0.8, 0.08), (0, 0.07)], x, 0, z, 22, scharf=50)
            kugel(m, rr * 0.74, x, 0.07, z, sy=0.14, seg=16, ringe=8)
    with ding('kost', von=(5.0, -2.9), frei=True):
        rohr('h_creme', [(5.35, 0.14, -2.95), (5.55, 0.14, -2.93)], 0.022, seg=8)
        for x, z in ((5.35, -2.95), (5.55, -2.93)):
            for d in (-0.025, 0.025):
                kugel('h_creme', 0.03, x, 0.14, z + d, seg=8, ringe=5)


def regale(r):
    # Futterregal an der Westwand
    x1, x2, z1, z2 = 0.02, 0.46, -3.9, -1.7
    hoehen = [0.08, 0.62, 1.16, 1.7]
    for z in (z1, (z1 + z2) / 2 - 0.015, z2 - 0.03):
        with ding('stellazh', von=(1.7, -2.8), plus=0.002):
            platte('h_holz', x1, 0, z, x2 - 0.03, 2.1, z + 0.03, ohne=('-x', '-y'))
    for y in hoehen + [2.06]:
        with ding('polka', von=(1.7, -2.8), frei=y > 0.3, plus=0.002):
            for a, b in ((z1 + 0.03, (z1 + z2) / 2 - 0.015), ((z1 + z2) / 2 + 0.015, z2 - 0.03)):
                platte('h_eiche', x1 + 0.002, y, a, x2 + 0.01, y + 0.035, b, ohne=())

    def sack(z, y, feld, mat, b=0.3, h=0.42):
        kiste(mat, 0.12, y, z, 0.36, y + h, z + b, r=0.05, seg=2)
        kiste(mat, 0.2, y + h - 0.01, z + 0.03, 0.28, y + h + 0.05, z + b - 0.03, r=0.01)
        bild(feld, (0.362, y + 0.03, z + b - 0.035), (0.362, y + 0.03, z + 0.035), (0.362, y + h - 0.04, z + 0.035), (0.362, y + h - 0.04, z + b - 0.035))
    with ding('korm', von=(1.7, -3.2), frei=True, plus=0.0):
        sack(-3.8, 0.115, 'sack_sobaka', 'h_blau', 0.36, 0.48); sack(-3.38, 0.115, 'sack_sobaka', 'h_blau', 0.36, 0.48)
        sack(-3.83, 0.655, 'sack_kot', 'h_rost'); sack(-3.52, 0.655, 'sack_kot', 'h_rost'); sack(-3.21, 0.655, 'sack_kot', 'h_rost')
        sack(-3.8, 1.195, 'sack_homyak', 'h_senf', 0.28, 0.38); sack(-3.48, 1.195, 'sack_ptiza', 'h_gruen', 0.28, 0.38); sack(-3.16, 1.195, 'sack_ptiza', 'h_gruen', 0.28, 0.38)
    with ding('konservy', von=(1.7, -2.4), frei=True):
        for i in range(5):
            for j in range(2 if i % 2 else 3):
                z = -2.72 + i * 0.19
                zylinder('chrom', 0.07, 0.085, 0.3, 0.655 + j * 0.087, z, 14)
                dreh(('h_rot', 'h_blau', 'h_gruen')[i % 3], [(0.0715, 0.015), (0.0715, 0.07)], 0.3, 0.655 + j * 0.087, z, 14, offen=True)
    with ding('lakomstva', von=(1.7, -2.4), frei=True):                              # Gläser mit Leckerlis
        for i in range(4):
            z = -2.68 + i * 0.24
            dreh('zo_sand', [(0.075, 0), (0.085, 0.02), (0.085, 0.14), (0.065, 0.18)], 0.28, 1.195, z, 14, scharf=50)
            zylinder('h_rot', 0.07, 0.03, 0.28, 1.375, z, 14)
            for k in range(10):
                kugel('zo_braun', 0.018, 0.362 - 0.005 * (k % 2), 1.215 + (k % 5) * 0.03, z + RND.uniform(-0.04, 0.04), seg=6, ringe=4)
    with ding('myach', von=(1.7, -2.4), frei=True):                                  # Bälle im Korb
        dreh('h_korb', [(0.15, 0), (0.18, 0.16), (0.165, 0.16), (0.14, 0.02), (0, 0.02)], 0.26, 0.115, -2.5, 16, scharf=50)
        for i, m in enumerate(('h_rot', 'zo_gelb', 'zo_blau', 'h_gruen', 'h_rot', 'zo_gelb', 'zo_blau')):
            a = i * 0.9
            kugel(m, 0.06, 0.26 + 0.09 * math.cos(a) * (i < 6), 0.24 + (i == 6) * 0.06, -2.5 + 0.09 * math.sin(a) * (i < 6), seg=12, ringe=8)
    with ding('shampun', von=(1.7, -2.4), frei=True):
        for i in range(4):
            z = -2.2 + i * 0.11
            m = ('h_petrol', 'h_rosa')[i % 2]
            zylinder(m, 0.042, 0.19, 0.3, 1.735, z, 12, fase=0.015); zylinder('weiss', 0.018, 0.04, 0.3, 1.925, z, 8)
    with ding('shchyotka', von=(1.7, -2.8), frei=True):
        for i in range(3):
            z = -3.0 + i * 0.2
            w.polster('h_holz', 0.2, 1.738, z, 0.4, 1.775, z + 0.09, r=0.015, fein=2)
            for k in range(7):
                for q in (0.025, 0.065):
                    rohr('dunkel', [(0.23 + k * 0.024, 1.775, z + q), (0.23 + k * 0.024, 1.8, z + q)], 0.004, seg=4)
    with ding('perenoska', von=(1.7, -3.2), frei=True):                              # Transportbox oben
        kiste('h_grau', 0.06, 2.1, -3.75, 0.44, 2.38, -3.2, r=0.06, seg=2)
        for i in range(6):
            z = -3.66 + i * 0.075
            rohr('dunkel', [(0.443, 2.15, z), (0.443, 2.32, z)], 0.006, seg=4)
        rohr('dunkel', [(0.25, 2.38, -3.55), (0.25, 2.45, -3.55), (0.25, 2.45, -3.4), (0.25, 2.38, -3.4)], 0.012, seg=8, rund=0.03)
    with ding('lotok', von=(1.7, -2.0), frei=True):                                  # Katzenklo mit Schaufel oben auf dem Regal
        kiste('h_petrol', 0.06, 2.1, -2.75, 0.44, 2.19, -2.2, r=0.03, seg=2); kiste('zo_sand', 0.1, 2.185, -2.71, 0.4, 2.2, -2.24, r=0)
    with ding('lopatka', von=(1.7, -2.0), frei=True):
        kiste('h_rot', 0.22, 2.21, -2.55, 0.34, 2.232, -2.4, r=0.006); rohr('h_rot', [(0.28, 2.222, -2.4), (0.42, 2.25, -2.28)], 0.012, seg=6)


def theke():
    x1, x2, z1, z2 = 0.55, 2.3, -1.5, -0.98
    with ding('prilavok', von=(1.6, -2.7)):
        kiste('h_eiche', x1, 0.02, z1, x2, 0.9, z2, r=0.012)
        for a in (x1 + 0.08, x1 + 0.65, x1 + 1.22):
            kiste('h_weissholz', a, 0.14, z1 - 0.012, a + 0.45, 0.76, z1 + 0.002, r=0.006)
        kiste('h_holz', x1 - 0.05, 0.9, z1 - 0.05, x2 + 0.05, 0.95, z2 + 0.03, r=0.012)
    with ding('kassa', von=(1.6, -2.7), frei=True):
        kiste('dunkel', 0.8, 0.952, -1.36, 1.16, 1.04, -1.08, r=0.02)
        kiste('h_grau', 0.86, 1.04, -1.3, 1.1, 1.22, -1.22, r=0.015)
        kiste('h_schirm_an', 0.89, 1.09, -1.306, 1.07, 1.19, -1.301, r=0)
    with ding('banka', von=(1.6, -2.7), frei=True):                                  # Spendenglas fürs Tierheim
        dreh('chrom', [(0.075, 0), (0.08, 0.015)], 2.16, 0.95, -1.25, 16, offen=True)
        for i in range(30):
            kugel('messing', 0.018, 2.16 + RND.uniform(-0.04, 0.04), 0.97 + i * 0.003, -1.25 + RND.uniform(-0.04, 0.04), sy=0.25, seg=7, ringe=4)
        rohr('chrom', [(2.16 + 0.08 * math.cos(i * 0.524), 1.13, -1.25 + 0.08 * math.sin(i * 0.524)) for i in range(13)], 0.005, seg=4)
        for i in range(8):
            a = i * 0.785
            rohr('chrom', [(2.16 + 0.078 * math.cos(a), 0.96, -1.25 + 0.078 * math.sin(a)), (2.16 + 0.08 * math.cos(a), 1.13, -1.25 + 0.08 * math.sin(a))], 0.003, seg=4)
    with ding('paket', von=(1.6, -2.7), frei=True):
        kiste('h_karton', 1.34, 0.952, -1.3, 1.58, 1.2, -1.12, r=0.01)
        rohr('h_holz_dunkel', [(1.4, 1.2, -1.21), (1.41, 1.28, -1.21), (1.51, 1.28, -1.21), (1.52, 1.2, -1.21)], 0.007, seg=6, rund=0.03)


def kleines(r):
    with ding('povodok', von=(2.2, -2.3), frei=True):                               # Leinen an der Hakenleiste, Südwand
        for i, m in enumerate(('h_rot', 'h_blau', 'h_gruen')):
            x = 0.7 + i * 0.3
            rohr(m, [(x, 1.82, -0.05), (x - 0.06, 1.5, -0.05), (x - 0.05, 1.12, -0.05), (x + 0.02, 0.98, -0.05), (x + 0.08, 1.15, -0.05), (x + 0.04, 1.55, -0.05), (x, 1.82, -0.05)], 0.011, seg=6, rund=0.09)
            rohr('chrom', [(x + 0.02, 0.98, -0.05), (x + 0.02, 0.9, -0.05)], 0.009, seg=6)
    with ding('osheynik', von=(2.2, -2.3), frei=True):
        for i, m in enumerate(('h_rost', 'h_rot', 'h_petrol')):
            x = 1.72 + i * 0.27
            rohr(m, [(x + 0.1 * math.cos(k * 0.524), 1.68 + 0.1 * math.sin(k * 0.524), -0.035) for k in range(13)], 0.014, seg=6)
            kugel('messing', 0.022, x, 1.575, -0.04, seg=8, ringe=5)
    with ding('kryuchki', von=(2.2, -2.3), frei=True):
        kiste('h_holz', 0.55, 1.8, -0.025, 2.4, 1.87, -0.001, r=0.006)
        for i in range(6):
            x = 0.7 + i * 0.3 + (0.12 if i > 2 else 0)
            rohr('messing', [(x, 1.83, -0.02), (x, 1.82, -0.06)], 0.008, seg=6)
    with ding('kovrik', frei=True):
        kiste('h_creme', 2.85, 0.001, -1.0, 4.05, 0.01, -0.25, r=0)
        bild('matte', (2.85, 0.012, -0.25), (4.05, 0.012, -0.25), (4.05, 0.012, -1.0), (2.85, 0.012, -1.0))
    topfpflanze(6.7, 0, -0.35, 1.0, wort='tsvetok', topf='h_ton', art='baum', r=0.14, von=(5.4, -1.0))
    with ding('meshok', von=(5.0, -3.0)):                                            # großer Heusack
        dreh('h_creme', [(0.2, 0), (0.25, 0.12), (0.23, 0.4), (0.18, 0.5), (0.2, 0.55)], 5.32, 0, -3.85, 16, scharf=70)
        stroh(5.18, 5.44, 0.54, -3.98, -3.72, 60)
