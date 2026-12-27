"""Bankfiliale „Ла́сточка“ (Modul bank), 8,0 × 6,0 m: zwei Schalter mit Scheibe im Norden, Tresortür und Schließfächer im Nordosten, Geldautomat und
Prospektständer im Westen, Beratungstisch und Kurstafel im Osten, Wartesessel am Fenster, Nummernautomat an der Tür. Erfundene Bank, keine echte Marke."""
import math

import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, gruppe, kiste, kugel, material, rohr, schlauch, topfpflanze, zylinder

AUGEN = [(0.35, -5.7, 7.65, -0.35)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.065, 0.068, 0.075)
FLAECHEN = kit.flaechen_json


def bau():
    stoffe.alles(); kit.tafel('bank')
    material('ba_wand', '#e6e9ea', 'korn', 0.5, glanz=0.08, rau=0.85)
    material('ba_sockel', '#2c5272', glanz=0.3, rau=0.45)
    material('ba_boden', '#cfc8bc', 'bodenfliese', 0.8, glanz=0.6, rau=0.25, laengs=False)
    material('ba_holz', '#c59b6b', 'holz', 0.8, glanz=0.45, rau=0.35)
    material('ba_glas', '#cfe4ec', glanz=0.9, rau=0.08)
    r = Raum(8.0, 6.0, 3.0, waende='ba_wand', boden='ba_boden', fenster=[('S', 0.9, 4.1, 0.85, 2.45)], tueren=[('S', 5.0, 6.1, 2.2)],
             sockel=0.9, sockel_mat='ba_sockel', aussicht='strasse')
    r.schalter('S', 6.35); r.steckdose('W', -4.9); r.steckdose('O', -5.0)
    schalter(); absperrung(); tresor(); automat(); prospekte(); beratung(); warten(); nummern(); wandschmuck(r)
    for x, z in ((2.3, -2.3), (5.7, -2.3), (2.3, -4.3), (5.7, -4.3)):
        kit.deckenlampe(x, z, 3.0, r=0.3, art='flach', watt=24)
    aufhellung(r, 26)


def blatt_liegt(feld, x1, z1, x2, z2, y):
    """Blatt auf einer Fläche, Oberkante nach Norden."""
    kiste('h_papier', x1, y, z1, x2, y + 0.004, z2, r=0)
    bild(feld, (x1 + 0.003, y + 0.0055, z2 - 0.003), (x2 - 0.003, y + 0.0055, z2 - 0.003), (x2 - 0.003, y + 0.0055, z1 + 0.003), (x1 + 0.003, y + 0.0055, z1 + 0.003))


def schalter():
    x1, x2, z1, z2, y = 0.12, 4.45, -4.72, -4.28, 1.02
    with ding('kassa', von=(1.3, -2.9)):
        kiste('ba_holz', x1, 0.0, -4.66, 2.24, y - 0.05, -4.34, r=0.008)
        for i in range(3):
            a = x1 + 0.12 + i * 0.68
            kiste('h_holz_dunkel', a, 0.18, -4.345, a + 0.55, 0.82, -4.325, r=0.01)
    with ding('okoshko', von=(3.3, -2.9)):
        kiste('ba_holz', 2.242, 0.0, -4.66, x2, y - 0.05, -4.34, r=0.008)
        for i in range(3):
            a = 2.34 + i * 0.68
            kiste('h_holz_dunkel', a, 0.18, -4.345, a + 0.55, 0.82, -4.325, r=0.01)
    with ding('stol', von=(2.3, -2.9)):
        kiste('h_eiche', x1 - 0.02, y - 0.048, z1, x2 + 0.03, y, z2, r=0.012, seg=2)
    # Scheiben: Rahmen und Glasstreifen oben, unten in der Mitte je eine Durchreiche
    for x in (0.14, 2.2, 4.39):
        with ding('steklo', von=(2.3, -2.9), frei=True):
            kiste('alu', x, y + 0.001, -4.56, x + 0.05, 2.078, -4.5, r=0.006)
    with ding('steklo', von=(2.3, -2.9), frei=True):
        kiste('alu', 0.14, 2.08, -4.56, 4.44, 2.14, -4.5, r=0.006)
        for a, b in ((0.19, 0.89), (1.49, 2.2), (2.25, 3.02), (3.62, 4.39)):              # je links und rechts vom Schalterschild
            kiste('ba_glas', a + 0.002, 1.82, -4.533, b - 0.002, 2.078, -4.527, r=0)
        for a, b in ((0.19, 2.2), (2.25, 4.39)):
            rohr('alu', [(a, 1.815, -4.53), (b, 1.815, -4.53)], 0.008, seg=5)
    for i, (xm, feld) in enumerate(((1.19, 'okno1'), (3.32, 'okno2'))):
        with ding('okoshko', von=(xm, -2.9), frei=True):
            for dx in (-0.55, 0.55):
                kiste('alu', xm + dx - 0.015, y + 0.001, -4.546, xm + dx + 0.015, 1.815, -4.514, r=0.004)
            kiste('h_holz_dunkel', xm - 0.29, 1.845, -4.526, xm + 0.29, 2.055, -4.506, r=0.004)
            bild(feld, (xm - 0.27, 1.855, -4.5045), (xm + 0.27, 1.855, -4.5045), (xm + 0.27, 2.045, -4.5045), (xm - 0.27, 2.045, -4.5045))
    for feld, xm, b in (('kassa', 1.19, 0.62), ('scheta', 3.32, 1.0)):
        with ding('bank' if feld == 'scheta' else 'kassa', frei=True):
            kiste('h_holz_dunkel', xm - b / 2 - 0.012, 2.458, -5.998, xm + b / 2 + 0.012, 2.722, -5.98, r=0.004)
            bild(feld, (xm - b / 2, 2.47, -5.978), (xm + b / 2, 2.47, -5.978), (xm + b / 2, 2.71, -5.978), (xm - b / 2, 2.71, -5.978))
    # auf dem Schalter 1: Geld, Münzen, Quittung
    with ding('lotok', von=(0.8, -2.9), frei=True):
        kiste('stahl', 0.62, y, -4.5, 0.98, y + 0.012, -4.3, r=0.004)
    with ding('moneta', von=(0.8, -2.9), frei=True):
        for i, (dx, dz, n) in enumerate(((-0.04, 0.0, 5), (-0.02, 0.055, 3), (-0.01, -0.05, 6), (-0.06, -0.055, 2))):
            for k in range(n):
                zylinder('messing' if i % 2 else 'chrom', 0.022, 0.006, 0.7 + dx, y + 0.012 + k * 0.0065, -4.4 + dz, 14)
    with ding('kupyura', von=(1.3, -2.9), frei=True):
        for i, feld in enumerate(('r100', 'r1000', 'r5000')):
            xx, zz = 1.05 + i * 0.075, -4.46 + i * 0.05
            yy = y + i * 0.0055
            kiste('h_papier', xx, yy, zz, xx + 0.22, yy + 0.003, zz + 0.1, r=0)
            bild(feld, (xx, yy + 0.0042, zz + 0.1), (xx + 0.22, yy + 0.0042, zz + 0.1), (xx + 0.22, yy + 0.0042, zz), (xx, yy + 0.0042, zz))
    with ding('kvitantsiya', von=(1.7, -2.9), frei=True):
        blatt_liegt('chek', 1.98, -4.48, 2.08, -4.3, y)
    with ding('schyotnaya', von=(1.3, -2.9), frei=True):
        kiste('h_lack', 1.55, y, -4.68, 1.86, y + 0.19, -4.52, r=0.025, seg=2)
        kiste('dunkel', 1.59, y + 0.19, -4.65, 1.82, y + 0.2, -4.56, r=0.003)
        kiste('h_gruen', 1.62, y + 0.201, -4.62, 1.79, y + 0.26, -4.605, r=0)
        kiste('scheibe_hell', 1.64, y + 0.08, -4.521, 1.77, y + 0.13, -4.517, r=0)
    # auf dem Schalter 2: Pass, Überweisung, Kartenleser, Kugelschreiber
    with ding('pasport', von=(2.7, -2.9), frei=True):
        kiste('h_buch_rot', 2.55, y, -4.47, 2.67, y + 0.012, -4.31, r=0.003)
        bild('pasport', (2.553, y + 0.0135, -4.313), (2.667, y + 0.0135, -4.313), (2.667, y + 0.0135, -4.467), (2.553, y + 0.0135, -4.467))
    with ding('perevod', von=(3.1, -2.9), frei=True):
        blatt_liegt('perevod', 2.88, -4.52, 3.1, -4.29, y)
    with ding('terminal', von=(3.6, -2.9), frei=True):
        with gruppe((3.62, y + 0.05, -4.38), 24, 'x'):
            kiste('dunkel', 3.54, y + 0.03, -4.47, 3.7, y + 0.075, -4.3, r=0.012)
            kiste('scheibe_hell', 3.56, y + 0.0755, -4.46, 3.68, y + 0.078, -4.405, r=0)
            for i in range(3):
                for k in range(3):
                    kiste('weiss', 3.565 + i * 0.04, y + 0.0755, -4.395 + k * 0.027, 3.592 + i * 0.04, y + 0.079, -4.375 + k * 0.027, r=0.002)
    with ding('ruchka', von=(3.9, -2.9), frei=True):
        zylinder('dunkel', 0.035, 0.03, 4.0, y, -4.42, 14, fase=0.008)
        rohr('h_buch_blau', [(4.0, y + 0.02, -4.42), (4.04, y + 0.17, -4.38)], 0.009, seg=6)
        rohr('chrom', [(4.04, y + 0.17, -4.38), (4.1, y + 0.02, -4.34), (4.0, y + 0.006, -4.42)], 0.0025, seg=4, rund=0.05)
    with ding('tablo', frei=True):
        for x in (1.9, 2.64):
            rohr('alu', [(x, 2.87, -4.0), (x, 3.0, -4.0)], 0.008, seg=5)
        kiste('dunkel', 1.78, 2.54, -4.04, 2.76, 2.88, -3.97, r=0.012)
        bild('tablo', (1.81, 2.565, -3.968), (2.73, 2.565, -3.968), (2.73, 2.855, -3.968), (1.81, 2.855, -3.968))
    # Trennwand zum Raum dahinter, Stühle der Kassiererinnen, Regal
    with ding('stena', von=(5.0, -4.2)):
        kiste('ba_sockel', 4.45, 0.0, -5.998, 4.52, 1.02, -4.66, r=0.006)
    with ding('steklo', frei=True):
        kiste('ba_glas', 4.48, 1.022, -5.99, 4.487, 2.12, -4.6, r=0)
        rohr('alu', [(4.484, 1.02, -4.58), (4.484, 2.14, -4.58), (4.484, 2.14, -5.99)], 0.016, seg=6, rund=0.02)
    for x in (1.19, 3.32):
        kit.stuhl('h_holz_dunkel', x, -5.35, 0, sitz='h_blau', wort='stul', von=(x, -2.9))
    with ding('papka', frei=True):
        kiste('ba_holz', 0.3, 1.6, -5.998, 2.0, 1.63, -5.75, r=0.004)
        for i in range(13):
            m = ('h_buch_blau', 'h_buch_rot', 'h_buch_gruen', 'h_buch_ocker')[i % 4]
            kiste(m, 0.36 + i * 0.12, 1.631, -5.96, 0.45 + i * 0.12, 1.94 - (i % 3) * 0.03, -5.78, r=0.004)


def absperrung():
    for i, x in enumerate((1.05, 2.25, 3.45)):
        with ding('ochered', von=(x + 0.3, -2.0)):
            zylinder('chrom', 0.16, 0.03, x, 0.0, -3.35, 20, fase=0.008); zylinder('chrom', 0.025, 0.93, x, 0.03, -3.35, 10); kugel('chrom', 0.045, x, 0.99, -3.35, seg=12, ringe=8)
    with ding('ochered', frei=True):
        for x in (1.05, 2.25):
            rohr('h_rot', [(x + 0.03, 0.93, -3.35), (x + 0.6, 0.78, -3.35), (x + 1.17, 0.93, -3.35)], 0.022, seg=8, rund=0.3)


def tresor():
    cx, cy, z = 5.62, 1.12, -5.998
    with ding('seyf', von=(5.5, -4.2), frei=True):
        kiste('stahl', cx - 0.72, 0.0, z, cx + 0.72, 2.26, z + 0.09, r=0.02, seg=2)
        for rr, m, d in ((0.62, 'alu', 0.13), (0.54, 'stahl', 0.17), (0.2, 'chrom', 0.21)):
            zylinder_flach(m, rr, cx, cy, z + 0.02 + d * 0.3, d - 0.02 - d * 0.3)
        for i in range(8):
            a = i * math.pi / 4 + 0.39
            kugel('chrom', 0.035, cx + 0.46 * math.cos(a), cy + 0.46 * math.sin(a), z + 0.17, seg=10, ringe=6)
        for i in range(3):
            a = i * math.pi / 3
            rohr('chrom', [(cx - 0.3 * math.cos(a), cy - 0.3 * math.sin(a), z + 0.27), (cx + 0.3 * math.cos(a), cy + 0.3 * math.sin(a), z + 0.27)], 0.022, seg=8)
            for s in (-1, 1):
                kugel('dunkel', 0.038, cx + s * 0.3 * math.cos(a), cy + s * 0.3 * math.sin(a), z + 0.27, seg=10, ringe=6)
        rohr('chrom', [(cx, cy, z + 0.2), (cx, cy, z + 0.28)], 0.06, seg=12)
        for yy in (0.55, 1.7):
            kiste('dunkel', cx - 0.7, yy, z + 0.09, cx - 0.58, yy + 0.14, z + 0.15, r=0.02)
    for i in range(3):
        for k in range(5):
            x, yy = 6.56 + i * 0.44, 0.5 + k * 0.3
            with ding('yacheyka', von=(6.4, -4.2), frei=True):
                kiste('alu', x, yy, -5.998, x + 0.42, yy + 0.28, -5.9, r=0.012)
                kiste('messing', x + 0.17, yy + 0.18, -5.9, x + 0.25, yy + 0.22, -5.892, r=0.003)
                zylinder_flach('dunkel', 0.022, x + 0.21, yy + 0.1, -5.9, 0.008)


def zylinder_flach(mat, r, x, y, z, tief):
    """Runde Scheibe auf einer Nordwand (Achse nach +z)."""
    from mathutils import Matrix
    dreh(mat, [(r, 0), (r, tief), (r - 0.012, tief + 0.006), (0, tief + 0.006)], x, 0, z, 28)
    w.TEILE[-1].data.transform(Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Translation(-w.P(x, 0, z)))


def automat():
    z1, z2 = -2.35, -1.55
    with ding('bankomat', von=(1.7, -1.95)):
        kiste('ba_sockel', 0.002, 0.0, z1, 0.5, 1.95, z2, r=0.02, seg=2)
        kiste('h_lack', 0.48, 0.96, z1 + 0.06, 0.53, 1.62, z2 - 0.06, r=0.012)
    with ding('bankomat', von=(1.7, -1.95), frei=True):
        kiste('dunkel', 0.52, 1.14, -2.2, 0.545, 1.56, -1.72, r=0.008)
        bild('bildschirm', (0.5465, 1.16, -1.74), (0.5465, 1.16, -2.18), (0.5465, 1.54, -2.18), (0.5465, 1.54, -1.74), mat='w_glasur')
    with ding('pin', von=(1.6, -1.95), frei=True):
        with gruppe((0.56, 0.93, -2.06), -18, 'z'):
            kiste('stahl', 0.49, 0.905, -2.18, 0.64, 0.935, -1.94, r=0.006)
            for i in range(3):
                for k in range(4):
                    kiste('dunkel', 0.515 + k * 0.028, 0.936, -2.15 + i * 0.065, 0.535 + k * 0.028, 0.942, -2.11 + i * 0.065, r=0.003)
    with ding('karta', von=(1.6, -1.95), frei=True):
        kiste('dunkel', 0.53, 1.03, -1.78, 0.55, 1.06, -1.6, r=0.003)
        kiste('h_petrol', 0.55, 1.043, -1.76, 0.63, 1.047, -1.63, r=0)
        bild('karte', (0.552, 1.0485, -1.63), (0.628, 1.0485, -1.63), (0.628, 1.0485, -1.76), (0.552, 1.0485, -1.76))
    with ding('kupyura', von=(1.6, -1.95), frei=True):
        kiste('dunkel', 0.5, 0.74, -2.18, 0.53, 0.8, -1.76, r=0.004)
        kiste('h_papier', 0.53, 0.768, -2.08, 0.61, 0.771, -1.86, r=0)
        bild('r1000', (0.531, 0.7722, -1.86), (0.609, 0.7722, -1.86), (0.609, 0.7722, -2.08), (0.531, 0.7722, -2.08))
    with ding('tablichka', frei=True):
        kiste('h_holz_dunkel', 0.001, 2.06, -2.37, 0.014, 2.32, -1.53, r=0)
        bild('bankomat', (0.0155, 2.075, -1.55), (0.0155, 2.075, -2.35), (0.0155, 2.305, -2.35), (0.0155, 2.305, -1.55))
    with ding('plakat', frei=True):
        kiste('h_lack', 0.001, 1.2, -1.34, 0.016, 2.0, -0.72, r=0.004)
        bild('pinplakat', (0.0175, 1.22, -0.74), (0.0175, 1.22, -1.32), (0.0175, 1.98, -1.32), (0.0175, 1.98, -0.74))
    with ding('urna', von=(1.4, -2.8)):
        dreh('stahl', [(0.13, 0), (0.14, 0.6), (0.15, 0.62), (0.13, 0.62), (0.12, 0.45), (0, 0.44)], 0.24, 0, -2.66, 18)


def prospekte():
    with ding('stend', von=(1.7, -3.4)):
        kiste('ba_holz', 0.002, 0.0, -3.9, 0.06, 1.4, -3.1, r=0.006)
        for z in (-3.9, -3.13):
            kiste('ba_holz', 0.062, 0.0, z, 0.32, 1.4, z + 0.03, r=0.006)
        for y in (0.45, 0.82):
            kiste('ba_holz', 0.062, y, -3.868, 0.3, y + 0.025, -3.132, r=0.003)
    for k, y in enumerate((0.477, 0.847)):
        for i in range(3):
            z = -3.82 + i * 0.235
            with ding('broshyura', von=(1.5, -3.4), frei=True):
                kiste('h_papier', 0.17, y, z, 0.18, y + 0.25, z + 0.18, r=0)
                bild('flyer' if (i + k) % 2 else 'flyer2', (0.1815, y, z + 0.18), (0.1815, y, z), (0.1815, y + 0.25, z), (0.1815, y + 0.25, z + 0.18))


def beratung():
    x1, x2, z1, z2, y = 5.6, 7.15, -3.0, -2.2, 0.76
    with ding('stol', von=(5.3, -1.6)):
        kiste('ba_holz', x1, y - 0.04, z1, x2, y, z2, r=0.014, seg=2)
    with ding('stol', von=(5.3, -1.6)):
        for x in (x1 + 0.05, x2 - 0.11):
            kiste('h_holz_dunkel', x, 0, z1 + 0.06, x + 0.06, y - 0.042, z2 - 0.06, r=0.006)
        kiste('h_holz_dunkel', x1 + 0.11, 0.3, z1 + 0.1, x2 - 0.11, y - 0.042, z1 + 0.12, r=0.003)
    with ding('kompyuter', von=(5.3, -1.7), frei=True):
        kiste('dunkel', 6.78, y, -2.78, 6.98, y + 0.014, -2.62, r=0.004); rohr('dunkel', [(6.88, y, -2.72), (6.88, y + 0.14, -2.74)], 0.014, seg=6)
        kiste('dunkel', 6.68, y + 0.11, -2.77, 7.09, y + 0.38, -2.745, r=0.008)
        bild('monitor', (6.695, y + 0.125, -2.7435), (7.075, y + 0.125, -2.7435), (7.075, y + 0.365, -2.7435), (6.695, y + 0.365, -2.7435), mat='w_glasur')
    with ding('schyot', von=(5.3, -1.6), frei=True):
        blatt_liegt('schyot', 5.72, -2.62, 5.94, -2.3, y)
    with ding('podpis', von=(6.0, -1.5), frei=True):
        blatt_liegt('dogovor', 6.12, -2.56, 6.36, -2.24, y)
    with ding('ruchka', von=(6.0, -1.5), frei=True):
        rohr('h_buch_blau', [(6.4, y + 0.012, -2.44), (6.44, y + 0.012, -2.27)], 0.009, seg=8)
    with ding('kalkulyator', von=(6.4, -1.5), frei=True):
        kiste('dunkel', 6.5, y, -2.46, 6.64, y + 0.018, -2.26, r=0.006); kiste('scheibe_hell', 6.515, y + 0.0185, -2.445, 6.625, y + 0.021, -2.4, r=0)
        for i in range(4):
            for k in range(3):
                kiste('weiss', 6.515 + i * 0.028, y + 0.019, -2.385 + k * 0.034, 6.537 + i * 0.028, y + 0.023, -2.36 + k * 0.034, r=0.002)
    with ding('kopilka', von=(6.7, -1.5), frei=True):
        _schwein(6.86, y, -2.38)
    with ding('tablichka', frei=True):
        kiste('h_holz_dunkel', 5.62, y + 0.002, -2.96, 6.2, y + 0.13, -2.93, r=0.004)
        bild('kons', (5.64, y + 0.012, -2.928), (6.18, y + 0.012, -2.928), (6.18, y + 0.12, -2.928), (5.64, y + 0.12, -2.928))
    kit.stuhl('h_holz_dunkel', 7.5, -2.62, -90, sitz='h_blau', wort='stul', von=(5.2, -3.4))
    kit.stuhl('h_holz_dunkel', 6.0, -1.82, 180, sitz='h_blau', wort='stul', von=(5.0, -1.4))
    with ding('portfel', von=(5.6, -1.2), frei=True):
        w.polster('h_leder', 6.42, 0.0, -1.9, 6.84, 0.3, -1.76, r=0.03, fein=2)
        rohr('h_leder', [(6.55, 0.29, -1.83), (6.55, 0.37, -1.83), (6.71, 0.37, -1.83), (6.71, 0.29, -1.83)], 0.012, seg=6, rund=0.03)


def _schwein(x, y, z):
    """Sparschwein, Schnauze nach Westen."""
    kugel('h_rosa', 0.095, x, y + 0.115, z, sy=0.85, seg=20, ringe=14)
    kugel('h_rosa', 0.055, x - 0.095, y + 0.135, z, seg=14, ringe=10)
    kugel('h_rosa', 0.028, x - 0.148, y + 0.125, z, sy=0.9, seg=12, ringe=8)
    for d in (-0.011, 0.011):
        kugel('h_rot', 0.006, x - 0.176, y + 0.127, z + d, seg=6, ringe=4)
    for d in (-0.033, 0.033):
        kugel('dunkel', 0.008, x - 0.137, y + 0.157, z + d, seg=8, ringe=5)
        dreh('h_rosa', [(0.024, 0), (0.012, 0.026), (0.001, 0.045)], x - 0.085, y + 0.175, z + d, 10)
    for dx in (-0.05, 0.05):
        for dz in (-0.045, 0.045):
            zylinder('h_rosa', 0.02, 0.055, x + dx, y, z + dz, 10)
    kiste('dunkel', x - 0.028, y + 0.194, z - 0.006, x + 0.028, y + 0.198, z + 0.006, r=0)
    zylinder('messing', 0.022, 0.004, x, y + 0.198, z, 12)
    rohr('h_rosa', [(x + 0.092, y + 0.13, z), (x + 0.125, y + 0.15, z), (x + 0.115, y + 0.175, z + 0.015), (x + 0.135, y + 0.18, z)], 0.006, seg=5, rund=0.02)


def warten():
    for x in (1.25, 2.25, 3.25):
        with ding('kreslo', von=(x, -1.8)):
            w.polster('h_blau', x - 0.33, 0.16, -0.82, x + 0.33, 0.44, -0.22, r=0.07)
            for dx in (-0.3, 0.26):
                for dz in (-0.79, -0.29):
                    kiste('dunkel', x + dx, 0, dz, x + dx + 0.04, 0.17, dz + 0.04, r=0.004)
        with ding('kreslo', von=(x, -1.8), frei=True):
            w.polster('h_blau', x - 0.33, 0.42, -0.34, x + 0.33, 0.92, -0.14, r=0.08)
            for dx in (-0.4, 0.3):
                w.polster('h_grau', x + dx, 0.32, -0.8, x + dx + 0.1, 0.62, -0.2, r=0.045)
    with ding('zhurnal', von=(4.4, -1.8), frei=True):
        for i, (f, dx) in enumerate((('flyer', 0.0), ('flyer2', 0.09))):
            blatt_liegt(f, 4.17 + dx * 0.3, -0.83 + dx * 2.2, 4.29 + dx * 0.3, -0.67 + dx * 2.2, 0.522 + i * 0.006)
    with ding('stolik', von=(4.4, -1.8)):
        zylinder('ba_holz', 0.24, 0.03, 4.14, 0.49, -0.66, 24, fase=0.01); zylinder('chrom', 0.025, 0.47, 4.14, 0.02, -0.66, 10); zylinder('chrom', 0.16, 0.022, 4.14, 0.0, -0.66, 20, fase=0.006)
    with ding('kovrik', frei=True):
        kiste('h_grau', 5.05, 0.001, -0.75, 6.05, 0.012, -0.08, r=0.003)


def nummern():
    x, z = 7.2, -0.7
    with ding('terminal_ocheredi', von=(6.3, -1.4)):
        zylinder('dunkel', 0.2, 0.03, x, 0.0, z, 20, fase=0.008); zylinder('stahl', 0.04, 0.95, x, 0.03, z, 12)
        kiste('ba_sockel', x - 0.2, 0.96, z - 0.14, x + 0.18, 1.42, z + 0.14, r=0.03, seg=2)
        kiste('scheibe_hell', x - 0.215, 1.22, z - 0.09, x - 0.2, 1.36, z + 0.09, r=0)
        kiste('h_rot', x - 0.212, 1.13, z - 0.03, x - 0.2, 1.17, z + 0.03, r=0.008)
    with ding('talon', von=(6.3, -1.4), frei=True):
        kiste('dunkel', x - 0.21, 1.055, z - 0.07, x - 0.2, 1.08, z + 0.07, r=0.002)
        kiste('h_papier', x - 0.24, 0.93, z - 0.05, x - 0.232, 1.065, z + 0.05, r=0)
        bild('talon', (x - 0.2415, 0.933, z - 0.047), (x - 0.2415, 0.933, z + 0.047), (x - 0.2415, 1.062, z + 0.047), (x - 0.2415, 1.062, z - 0.047))
    with ding('tablichka', frei=True):
        kiste('h_holz_dunkel', x - 0.02, 1.43, z - 0.3, x + 0.02, 1.62, z + 0.3, r=0.006)
        bild('talony', (x - 0.0215, 1.45, z - 0.28), (x - 0.0215, 1.45, z + 0.28), (x - 0.0215, 1.6, z + 0.28), (x - 0.0215, 1.6, z - 0.28))


def wandschmuck(r):
    with ding('bank', frei=True):
        kiste('h_holz_dunkel', 7.986, 2.56, -3.05, 7.999, 2.92, -1.05, r=0)
        bild('name', (7.9845, 2.58, -3.03), (7.9845, 2.58, -1.07), (7.9845, 2.9, -1.07), (7.9845, 2.9, -3.03))
    with ding('kurs', von=(6.2, -4.2), frei=True):
        kiste('dunkel', 7.95, 1.4, -4.75, 7.999, 2.42, -3.35, r=0.012)
        bild('kurs', (7.948, 1.43, -4.72), (7.948, 1.43, -3.38), (7.948, 2.39, -3.38), (7.948, 2.39, -4.72), mat='w_glasur')
    with ding('plakat', frei=True):
        kiste('h_lack', 7.984, 1.15, -1.95, 7.999, 2.05, -1.25, r=0.004)
        bild('vklad', (7.9825, 1.17, -1.93), (7.9825, 1.17, -1.27), (7.9825, 2.03, -1.27), (7.9825, 2.03, -1.93))
    with ding('chasy', frei=True):
        _uhr(7.3, 2.45, -5.99)
    with ding('kalendar', frei=True):
        kiste('h_papier', 0.001, 1.3, -5.45, 0.006, 1.75, -5.13, r=0)
        bild('kalender', (0.0075, 1.3, -5.13), (0.0075, 1.3, -5.45), (0.0075, 1.75, -5.45), (0.0075, 1.75, -5.13))
    with ding('kamera', frei=True):
        for x, z, rx in ((0.18, -0.2, 0.14), (7.82, -5.55, -0.14)):
            rohr('weiss', [(x, 3.0, z), (x, 2.82, z)], 0.015, seg=6)
            rohr('weiss', [(x - rx * 0.4, 2.82, z), (x + rx, 2.76, z)], 0.045, seg=10)
            kugel('dunkel', 0.032, x + rx * 1.1, 2.757, z, seg=10, ringe=6)
    with ding('ognetushitel', von=(6.3, -1.0), frei=True):
        zylinder('h_rot', 0.065, 0.36, 6.5, 0.14, -0.1, 16, fase=0.02); zylinder('dunkel', 0.022, 0.07, 6.5, 0.5, -0.1, 10)
    topfpflanze(0.34, 0, -0.34, 1.0, wort='tsvetok', topf='h_ton', art='hoch', r=0.15, von=(1.2, -1.2), frei=False)
    topfpflanze(7.66, 0, -0.3, 0.9, wort='tsvetok', topf='h_ton', art='hoch', r=0.14, von=(6.8, -1.1), frei=False)


def _uhr(x, y, z):
    from mathutils import Matrix
    for prof, m in (([(0.19, 0), (0.2, 0.02), (0.19, 0.035)], 'h_holz_dunkel'), ([(0.165, 0.004), (0.165, 0.038)], 'weiss')):
        dreh(m, prof, x, 0, 0, 24)
        w.TEILE[-1].data.transform(Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Translation(-w.P(x, 0, 0)))
    kiste('dunkel', x - 0.007, y - 0.006, z + 0.042, x + 0.007, y + 0.13, z + 0.048, r=0)
    kiste('dunkel', x - 0.09, y - 0.007, z + 0.042, x + 0.006, y + 0.007, z + 0.049, r=0)
    for i in range(12):
        a = i * math.pi / 6
        kiste('dunkel', x + 0.14 * math.sin(a) - 0.006, y + 0.14 * math.cos(a) - 0.006, z + 0.038, x + 0.14 * math.sin(a) + 0.006, y + 0.14 * math.cos(a) + 0.006, z + 0.043, r=0)
