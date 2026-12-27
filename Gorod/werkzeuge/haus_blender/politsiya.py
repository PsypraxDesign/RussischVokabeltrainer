"""Polizeiwache (Modul politsiya), 7,4 × 5,2 m: Tresen der Wache im Nordwesten, Fotowand in der Nordmitte, Schreibtisch des Ermittlers im Nordosten,
Fundbüro-Regal an der Westwand, Wartebank und Tür im Süden, Fenster im Osten."""
import math

import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, kiste, kugel, material, rohr, schlauch, topfpflanze, zylinder

AUGEN = [(0.6, -3.0, 6.9, -0.3), (3.6, -4.7, 5.5, -2.9), (0.35, -4.8, 3.2, -3.0)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
FLAECHEN = kit.flaechen_json


def bau():
    stoffe.alles(); kit.tafel('politsiya')
    material('po_wand', '#e3e6da', 'korn', 0.5, glanz=0.08, rau=0.85)
    material('po_sockel', '#8aa39a', glanz=0.3, rau=0.45)
    material('po_boden', '#cfc6b2', 'bodenfliese', 0.8, glanz=0.5, rau=0.3, laengs=False)
    r = Raum(7.4, 5.2, 2.8, waende='po_wand', boden='po_boden', fenster=[('O', -2.75, -1.35, 0.92, 2.2)], tueren=[('S', 4.3, 5.2, 2.08)],
             sockel=0.95, sockel_mat='po_sockel', aussicht='strasse')
    r.heizung('O', -2.6, -1.5); r.schalter('S', 5.42); r.steckdose('N', 7.15)
    wache(); fotowand(); buero(); fundbuero(); warten(); kleines(r)
    for x in (2.0, 5.4):
        kit.deckenlampe(x, -2.4, 2.8, r=0.3, art='flach', watt=30)
    aufhellung(r, 24)


def wache():
    x1, x2 = 0.55, 3.4
    with ding('stoyka', von=(2.0, -2.0)):
        kiste('h_holz', x1, 0.0, -3.56, x2, 1.04, -3.18, r=0.008)
        for i in range(5):
            a = x1 + 0.08 + i * 0.55
            kiste('h_holz_dunkel', a, 0.16, -3.185, a + 0.45, 0.9, -3.168, r=0.008)
        kiste('h_eiche', x1 - 0.04, 1.04, -3.62, x2 + 0.04, 1.09, -3.1, r=0.012, seg=2)
    with ding('okoshko', von=(2.0, -2.0)):                                          # Rahmen mit Stäben, in der Mitte offen
        for x in (0.62, 1.55, 2.75, 3.36):
            kiste('alu', x, 1.09, -3.528, x + 0.038, 2.102, -3.492, r=0.004)
        kiste('alu', 0.62, 2.1, -3.54, 3.4, 2.16, -3.48, r=0.004)
        kiste('alu', 0.66, 1.62, -3.52, 3.36, 1.645, -3.5, r=0.003)
    with ding('tablichka', frei=True):
        bild('dch', (1.25, 2.19, -3.478), (2.95, 2.19, -3.478), (2.95, 2.47, -3.478), (1.25, 2.47, -3.478))
        kiste('h_holz_dunkel', 1.23, 2.17, -3.51, 2.97, 2.49, -3.481, r=0.004)
    y, z = 1.09, -3.27
    with ding('telefon', von=(1.1, -2.1), frei=True):
        kiste('h_rot', 0.82, y, z - 0.09, 1.04, y + 0.05, z + 0.09, r=0.015, seg=2)
        schlauch('h_rot', [(0.84, y + 0.075, z, 0.028), (0.88, y + 0.11, z, 0.017), (0.98, y + 0.11, z, 0.017), (1.02, y + 0.075, z, 0.028)], seg=10)
        zylinder('weiss', 0.035, 0.008, 0.93, y + 0.05, z + 0.03, 14)
    with ding('zayavlenie', von=(1.8, -2.1), frei=True):
        kiste('h_papier', 1.62, y, z - 0.11, 1.82, y + 0.006, z + 0.11, r=0)
        bild('blankpapier', (1.622, y + 0.0075, z + 0.108), (1.818, y + 0.0075, z + 0.108), (1.818, y + 0.0075, z - 0.108), (1.622, y + 0.0075, z - 0.108))
    with ding('ruchka', von=(2.0, -2.1), frei=True):
        rohr('h_buch_blau', [(1.91, y + 0.012, z - 0.06), (1.96, y + 0.012, z + 0.08)], 0.009, seg=8); kugel('messing', 0.011, 1.91, y + 0.012, z - 0.06, seg=8, ringe=5)
    with ding('pechat', von=(2.3, -2.1), frei=True):
        zylinder('h_holz_dunkel', 0.035, 0.025, 2.32, y, z, 14); zylinder('h_holz', 0.018, 0.07, 2.32, y + 0.025, z, 10); kugel('h_holz', 0.03, 2.32, y + 0.11, z, seg=10, ringe=7)
        kiste('h_blau', 2.4, y, z - 0.05, 2.52, y + 0.025, z + 0.05, r=0.008)
    with ding('pasport', von=(2.9, -2.1), frei=True):
        kiste('h_buch_rot', 2.9, y, z - 0.08, 3.04, y + 0.014, z + 0.08, r=0.003)
        bild('passbild', (2.902, y + 0.0155, z + 0.078), (3.038, y + 0.0155, z + 0.078), (3.038, y + 0.0155, z - 0.078), (2.902, y + 0.0155, z - 0.078))
    with ding('karta', von=(2.0, -2.2), frei=True):
        kiste('h_holz', 1.12, 1.22, -5.195, 2.78, 2.34, -5.172, r=0.004)
        bild('karta', (1.17, 1.27, -5.17), (2.73, 1.27, -5.17), (2.73, 2.29, -5.17), (1.17, 2.29, -5.17))
        for x, yy, m in ((1.75, 1.9, 'h_rot'), (2.3, 1.7, 'h_blau'), (2.1, 2.05, 'h_senf')):
            kugel(m, 0.018, x, yy, -5.158, seg=8, ringe=5)
    with ding('shkaf', von=(1.2, -2.6)):
        kiste('h_holz', 0.02, 0.0, -5.19, 0.86, 1.85, -4.82, r=0.008)
        for i, (m, a) in enumerate((('h_buch_blau', 0.08), ('h_buch_rot', 0.2), ('h_buch_ocker', 0.32), ('h_buch_gruen', 0.44), ('h_buch_blau', 0.56), ('h_buch_rot', 0.68))):
            kiste(m, a, 1.85, -5.1, a + 0.1, 2.16 - (i % 2) * 0.03, -4.88, r=0.004)
        for a, b in ((0.05, 0.43), (0.45, 0.83)):
            kiste('h_eiche', a, 0.08, -4.822, b, 1.78, -4.806, r=0.004)
        for x in (0.39, 0.49):
            kugel('messing', 0.016, x, 1.0, -4.795, seg=8, ringe=5)
    with ding('chasy', frei=True):
        _uhr(3.18, 2.2, -5.185)



def _uhr(x, y, z):
    from mathutils import Matrix
    for prof, m in (([(0.17, 0), (0.18, 0.02), (0.17, 0.035)], 'h_holz_dunkel'), ([(0.145, 0.004), (0.145, 0.038)], 'weiss')):
        dreh(m, prof, x, 0, 0, 24)
        w.TEILE[-1].data.transform(Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Translation(-w.P(x, 0, 0)))
    kiste('dunkel', x - 0.006, y - 0.005, z + 0.04, x + 0.006, y + 0.115, z + 0.046, r=0)
    kiste('dunkel', x - 0.005, y - 0.006, z + 0.04, x + 0.08, y + 0.006, z + 0.047, r=0)
    for i in range(12):
        a = i * math.pi / 6
        kiste('dunkel', x + 0.12 * math.sin(a) - 0.005, y + 0.12 * math.cos(a) - 0.005, z + 0.036, x + 0.12 * math.sin(a) + 0.005, y + 0.12 * math.cos(a) + 0.005, z + 0.041, r=0)


GESICHTER = (('fo_boroda', 'p1'), ('fo_ochki', 'p2'), ('fo_usy', 'p3'), ('fo_lysyy', 'p4'), ('fo_shapka', 'p5'), ('fo_blond', 'p6'), ('fo_platok', 'p7'), ('fo_kosy', 'p8'))


def fotowand():
    z = -5.186
    with ding('fotorobot', von=(4.6, -3.0), frei=True):
        kiste('h_korb', 3.68, 0.9, z - 0.008, 5.6, 2.22, z + 0.012, r=0.004)
        for a, b in ((3.64, 3.69), (5.59, 5.64)):
            kiste('h_holz', a, 0.86, z - 0.008, b, 2.26, z + 0.028, r=0.006)
        for a, b in ((0.86, 0.91), (2.21, 2.26)):
            kiste('h_holz', 3.69, a, z - 0.008, 5.59, b, z + 0.028, r=0.006)
    with ding('fotorobot', von=(4.6, -3.0), frei=True):
        bild('fototitel', (4.0, 2.02, z + 0.016), (5.28, 2.02, z + 0.016), (5.28, 2.18, z + 0.016), (4.0, 2.18, z + 0.016))
    for i, (wort, feld) in enumerate(GESICHTER):
        x, y = 3.76 + (i % 4) * 0.455, 1.52 - (i // 4) * 0.52
        with ding(wort, von=(4.6, -3.6), frei=True, plus=0.004):
            kiste('weiss', x, y, z + 0.01, x + 0.36, y + 0.464, z + 0.022, r=0)
            bild(feld, (x + 0.004, y + 0.004, z + 0.024), (x + 0.356, y + 0.004, z + 0.024), (x + 0.356, y + 0.46, z + 0.024), (x + 0.004, y + 0.46, z + 0.024))
            kugel('h_rot', 0.012, x + 0.18, y + 0.462, z + 0.03, seg=8, ringe=5)


def buero():
    x1, x2, z1, z2, y = 5.75, 7.15, -4.3, -3.55, 0.76
    with ding('stol', von=(5.6, -2.7)):
        kiste('h_holz', x1, y - 0.04, z1, x2, y, z2, r=0.01, seg=2)
    with ding('stol', von=(5.6, -2.7)):
        kiste('h_holz', x1 + 0.04, 0, z1 + 0.04, x1 + 0.09, y - 0.038, z2 - 0.04, r=0.005)
        kiste('h_holz', x2 - 0.45, 0, z1 + 0.04, x2 - 0.04, y - 0.038, z2 - 0.04, r=0.006)
        kiste('h_holz_dunkel', x1 + 0.09, 0.25, z2 - 0.07, x2 - 0.45, y - 0.038, z2 - 0.05, r=0.003)
        for yy in (0.28, 0.5):
            kugel('messing', 0.015, x2 - 0.245, yy + 0.1, z2 - 0.028, seg=8, ringe=5)
    with ding('tablichka', frei=True):
        bild('schild', (6.05, 1.98, -5.17), (6.85, 1.98, -5.17), (6.85, 2.23, -5.17), (6.05, 2.23, -5.17))
        kiste('h_holz_dunkel', 6.03, 1.96, -5.195, 6.87, 2.25, -5.173, r=0.003)
    with ding('kompyuter', von=(6.0, -2.7), frei=True):
        kiste('dunkel', 5.86, y, -4.15, 6.0, y + 0.016, -4.04, r=0.004); rohr('dunkel', [(5.93, y, -4.1), (5.93, y + 0.14, -4.12)], 0.014, seg=6)
        kiste('dunkel', 5.77, y + 0.11, -4.15, 6.2, y + 0.41, -4.12, r=0.008)
        bild('bildschirm', (5.785, y + 0.125, -4.1185), (6.185, y + 0.125, -4.1185), (6.185, y + 0.395, -4.1185), (5.785, y + 0.395, -4.1185), mat='w_glasur')
        kiste('dunkel', 5.83, y, -3.88, 6.1, y + 0.018, -3.74, r=0.006)
    with ding('papka', von=(6.5, -2.7), frei=True):
        for i, m in enumerate(('h_buch_gruen', 'h_karton', 'h_buch_rot')):
            kiste(m, 6.36 + i * 0.008, y + i * 0.028, -4.22 + i * 0.006, 6.64 + i * 0.008, y + 0.027 + i * 0.028, -3.98 + i * 0.006, r=0.004)
    with ding('matryoshka', von=(6.3, -2.7), frei=True):                            # steht als Briefbeschwerer auf den Papieren
        kiste('h_papier', 6.22, y, -3.82, 6.5, y + 0.008, -3.6, r=0)
        x, z = 6.38, -3.72
        dreh('h_rot', [(0.035, 0), (0.06, 0.04), (0.058, 0.085), (0.034, 0.12), (0.03, 0.135)], x, y + 0.008, z, 16)
        kugel('h_senf', 0.042, x, y + 0.168, z, seg=14, ringe=10); kugel('h_creme', 0.03, x, y + 0.166, z + 0.02, sy=1.05, seg=12, ringe=8)
        for d in (-0.011, 0.011):
            kugel('dunkel', 0.0045, x + d, y + 0.172, z + 0.049, seg=6, ringe=4)
        kugel('h_waesche', 0.022, x, y + 0.078, z + 0.047, sy=1.3, seg=10, ringe=6); kugel('h_gruen', 0.01, x, y + 0.082, z + 0.069, seg=6, ringe=4)
    with ding('lupa', von=(5.9, -2.7), frei=True):
        rohr('messing', [(6.0 + 0.045 * math.cos(q * math.pi / 8), y + 0.012, -3.66 + 0.045 * math.sin(q * math.pi / 8)) for q in range(17)], 0.007, seg=6)
        rohr('h_holz_dunkel', [(5.96, y + 0.012, -3.63), (5.88, y + 0.012, -3.58)], 0.012, seg=8)
    with ding('stakan', von=(6.8, -2.7), frei=True):
        zylinder('h_waesche', 0.036, 0.095, 6.82, y, -3.68, 16); zylinder('h_holz_dunkel', 0.029, 0.004, 6.82, y + 0.092, -3.68, 14)
        rohr('h_waesche', [(6.856, y + 0.07, -3.68), (6.885, y + 0.055, -3.68), (6.856, y + 0.03, -3.68)], 0.006, seg=5, rund=0.015)
    kit.tischlampe(6.95, y, -4.15, 0.42, wort='lampa', fuss='messing', watt=9)
    _stuhl(6.45, -4.75, 0, 'stul', von=(5.7, -3.0))
    _stuhl(6.2, -3.05, 180, 'stul', von=(5.3, -2.3))
    with ding('veshalka', frei=True):
        kiste('h_holz', 7.36, 1.72, -4.85, 7.398, 1.8, -4.05, r=0.005)
        for z in (-4.7, -4.45, -4.2):
            rohr('messing', [(7.36, 1.75, z), (7.31, 1.75, z), (7.3, 1.79, z)], 0.008, seg=5, rund=0.02)
    with ding('kitel', von=(5.8, -2.8), frei=True):
        schlauch('h_blau', [(7.3, 1.72, -4.7, 0.04), (7.27, 1.6, -4.7, 0.11), (7.27, 1.25, -4.7, 0.12), (7.27, 0.98, -4.7, 0.13)], seg=12, flach=1.0)
        for i in range(4):
            kugel('messing', 0.012, 7.15, 1.52 - i * 0.12, -4.7, seg=8, ringe=5)
    with ding('furazhka', von=(5.8, -2.8), frei=True):
        zylinder('h_blau', 0.09, 0.05, 7.27, 1.8, -4.25, 20); zylinder('h_blau', 0.11, 0.03, 7.27, 1.85, -4.25, 20, fase=0.012); zylinder('dunkel', 0.094, 0.018, 7.27, 1.803, -4.25, 20)
        kiste('dunkel', 7.14, 1.797, -4.31, 7.2, 1.81, -4.19, r=0.004)


def _stuhl(x, z, ry, wort, von=None):
    kit.stuhl('h_holz_dunkel', x, z, ry, sitz='h_petrol', wort=wort, von=von)


def fundbuero():
    for yy in (0.25, 0.803, 1.356, 1.91):                                          # Regalböden zwischen den Wangen
        with ding('polka', von=(1.6, -1.9), frei=yy > 0.3, plus=0.002):
            kiste('h_eiche', 0.015, yy, -2.977, 0.44, yy + 0.022, -0.973, r=0.003)
    for z in (-3.0, -0.972):
        with ding('polka', von=(1.6, -1.9), plus=0.002):
            kiste('h_eiche', 0.004, 0.24, z, 0.444, 1.94, z + 0.022, r=0.003)
    with ding('polka', von=(1.6, -1.9), plus=0.0):
        kiste('h_eiche', 0.002, 0.26, -2.975, 0.012, 1.905, -0.975, r=0)
    y1, y2, y3 = 0.272 + 0.0, 0.825, 1.378
    with ding('sumka', von=(1.5, -2.6), frei=True):
        w.polster('h_leder', 0.09, y3, -2.9, 0.33, y3 + 0.25, -2.5, r=0.05)
        rohr('h_leder', [(0.21, y3 + 0.23, -2.82), (0.21, y3 + 0.37, -2.76), (0.21, y3 + 0.37, -2.64), (0.21, y3 + 0.23, -2.58)], 0.012, seg=6, rund=0.06)
        kiste('messing', 0.33, y3 + 0.13, -2.72, 0.35, y3 + 0.17, -2.68, r=0.003)
    with ding('smartfon', von=(1.4, -2.1), frei=True):
        kiste('dunkel', 0.26, y3, -2.2, 0.285, y3 + 0.19, -2.09, r=0.008); kiste('scheibe_hell', 0.284, y3 + 0.012, -2.19, 0.288, y3 + 0.178, -2.1, r=0)
    with ding('klyuchi', von=(1.4, -1.7), frei=True):
        rohr('chrom', [(0.28 + 0.035 * math.cos(q * math.pi / 8), y3 + 0.01, -1.74 + 0.035 * math.sin(q * math.pi / 8)) for q in range(17)], 0.006, seg=6)
        for i, (dz, m) in enumerate(((0.07, 'messing'), (0.12, 'chrom'))):
            rohr(m, [(0.28, y3 + 0.01, -1.71), (0.34 - i * 0.05, y3 + 0.01, -1.74 + dz)], 0.009, seg=6); kugel(m, 0.022, 0.34 - i * 0.05, y3 + 0.012, -1.74 + dz, sy=0.45, seg=8, ringe=5)
        kiste('h_rot', 0.2, y3, -1.86, 0.27, y3 + 0.016, -1.79, r=0.006)
    with ding('koshelyok', von=(1.4, -1.3), frei=True):
        w.polster('h_holz_dunkel', 0.18, y3, -1.42, 0.36, y3 + 0.06, -1.14, r=0.02, fein=2); kiste('messing', 0.355, y3 + 0.025, -1.3, 0.372, y3 + 0.045, -1.26, r=0.003)
    with ding('shapka', von=(1.5, -2.6), frei=True):
        kugel('h_gruen', 0.12, 0.23, y2 + 0.06, -2.7, sy=0.75, seg=16, ringe=9); zylinder('h_creme', 0.122, 0.04, 0.23, y2, -2.7, 16); kugel('h_creme', 0.04, 0.23, y2 + 0.18, -2.7, seg=10, ringe=6)
    with ding('perchatka', von=(1.5, -2.1), frei=True):
        w.polster('h_rot', 0.14, y2, -2.28, 0.3, y2 + 0.04, -2.1, r=0.02, fein=2)
        for i in range(4):
            schlauch('h_rot', [(0.29, y2 + 0.02, -2.255 + i * 0.043, 0.018), (0.37, y2 + 0.02, -2.255 + i * 0.043, 0.016)], seg=8)
        schlauch('h_rot', [(0.2, y2 + 0.02, -2.1, 0.02), (0.27, y2 + 0.02, -2.05, 0.017)], seg=8)
    with ding('mishka', von=(1.5, -1.5), frei=True):
        x, z = 0.22, -1.55
        kugel('h_fell', 0.09, x, y2 + 0.09, z, sy=1.05, seg=14, ringe=9); kugel('h_fell', 0.068, x + 0.01, y2 + 0.23, z, seg=14, ringe=9); kugel('h_creme', 0.028, x + 0.068, y2 + 0.215, z, seg=10, ringe=6)
        for d in (-0.055, 0.055):
            kugel('h_fell', 0.027, x, y2 + 0.29, z + d, seg=8, ringe=5); kugel('h_fell', 0.033, x + 0.08, y2 + 0.035, z + d * 1.3, seg=8, ringe=5); kugel('dunkel', 0.008, x + 0.072, y2 + 0.25, z + d * 0.45, seg=6, ringe=4)
        kugel('dunkel', 0.009, x + 0.096, y2 + 0.222, z, seg=6, ringe=4)
    with ding('ryukzak', von=(1.5, -2.6), frei=True):
        w.polster('h_blau', 0.07, y1, -2.75, 0.36, y1 + 0.42, -2.35, r=0.09); w.polster('h_senf', 0.35, y1 + 0.05, -2.68, 0.41, y1 + 0.22, -2.42, r=0.025, fein=2)
        rohr('dunkel', [(0.2, y1 + 0.4, -2.62), (0.2, y1 + 0.48, -2.55), (0.2, y1 + 0.4, -2.48)], 0.012, seg=6, rund=0.04)
    for i, z in enumerate((-1.75, -1.25)):
        with ding('korobka', von=(1.5, -1.5), frei=True):
            kiste('h_karton', 0.06, y1, z - 0.2, 0.4, y1 + 0.2 + i * 0.05, z + 0.2, r=0.006)
    with ding('tablichka', frei=True):
        bild('stol', (0.012, 2.04, -1.2), (0.012, 2.04, -2.8), (0.012, 2.34, -2.8), (0.012, 2.34, -1.2))
        kiste('h_holz_dunkel', 0.0, 2.02, -2.82, 0.01, 2.36, -1.18, r=0)
    with ding('podstavka', von=(1.3, -1.0)):
        dreh('messing', [(0.14, 0), (0.15, 0.04), (0.1, 0.05), (0.1, 0.02)], 0.28, 0, -0.66, 20)
        for q in range(4):
            a = q * math.pi / 2 + 0.4
            rohr('messing', [(0.28 + 0.13 * math.sin(a), 0.02, -0.66 + 0.13 * math.cos(a)), (0.28 + 0.13 * math.sin(a), 0.46, -0.66 + 0.13 * math.cos(a))], 0.008, seg=5)
        rohr('messing', [(0.28 + 0.13 * math.sin(q * math.pi / 8), 0.46, -0.66 + 0.13 * math.cos(q * math.pi / 8)) for q in range(17)], 0.008, seg=5)
    for wort, m, x, z, dx, dz in (('zontik', 'h_rot', 0.27, -0.72, 0.06, -0.1), ('zont_chyornyy', 'dunkel', 0.3, -0.62, 0.08, 0.14)):
        with ding(wort, von=(1.3, -0.9), frei=True):
            dreh(m, [(0.004, 0), (0.045, 0.34), (0.052, 0.48), (0.014, 0.6)], x, 0.07, z, 12)
            w.TEILE[-1].data.transform(_neigung(x, 0.07, z, dx, dz, 0.9))
            rohr('h_holz', [(x + dx * 0.73, 0.66, z + dz * 0.73), (x + dx, 0.87, z + dz), (x + dx + 0.05, 0.91, z + dz), (x + dx + 0.08, 0.85, z + dz)], 0.012, seg=6, rund=0.03)


def _neigung(x, y, z, dx, dz, hoch):
    """Kippt ein um die Senkrechte gebautes Teil (Fuß bei x, y, z) so, dass es in der Höhe hoch um dx/dz versetzt ist."""
    from mathutils import Matrix, Vector
    m = w.P(x, y, z)
    q = Vector((0, 0, 1)).rotation_difference((w.P(x + dx, y + hoch, z + dz) - m).normalized())
    return Matrix.Translation(m) @ q.to_matrix().to_4x4() @ Matrix.Translation(-m)


def warten():
    x1, x2 = 1.05, 3.35
    with ding('skameyka', von=(2.2, -1.9)):
        for i in range(3):
            kiste('h_eiche', x1, 0.43, -0.56 + i * 0.14, x2, 0.465, -0.44 + i * 0.14, r=0.008)
    with ding('skameyka', von=(2.2, -1.9)):
        for yy in (0.62, 0.78):
            kiste('h_eiche', x1, yy, -0.11, x2, yy + 0.11, -0.08, r=0.008)
        for x in (x1 + 0.08, (x1 + x2) / 2, x2 - 0.12):
            rohr('dunkel', [(x, 0, -0.5), (x, 0.43, -0.5)], 0.022, seg=8); rohr('dunkel', [(x, 0, -0.12), (x, 0.92, -0.06)], 0.022, seg=8)
            rohr('dunkel', [(x, 0.42, -0.52), (x, 0.42, -0.1)], 0.018, seg=6)
    with ding('plakat', frei=True):
        kiste('h_holz', 0.3, 1.08, -0.02, 0.92, 1.9, -0.002, r=0.004)
        bild('plakat', (0.89, 1.11, -0.022), (0.33, 1.11, -0.022), (0.33, 1.87, -0.022), (0.89, 1.87, -0.022))


def kleines(r):
    with ding('stend', frei=True):
        kiste('h_holz', 5.68, 1.08, -0.03, 6.72, 1.86, -0.002, r=0.006)
        bild('obyavleniya', (6.68, 1.12, -0.032), (5.72, 1.12, -0.032), (5.72, 1.82, -0.032), (6.68, 1.82, -0.032))
    r.bild('bild', 'O', -0.72, 1.6, 0.6, 0.43)
    with ding('kalendar', frei=True):
        kiste('h_papier', 0.001, 1.3, -0.45, 0.006, 1.74, -0.1, r=0)
        bild('kalender', (0.0075, 1.3, -0.1), (0.0075, 1.3, -0.45), (0.0075, 1.74, -0.45), (0.0075, 1.74, -0.1))
    with ding('zhalyuzi', frei=True):
        for i in range(8):
            y = 2.19 - i * 0.04
            kiste('h_creme', 7.33, y - 0.006, -2.73, 7.385, y, -1.37, r=0)
        for z in (-2.4, -1.7):
            rohr('weiss', [(7.358, 1.86, z), (7.358, 2.2, z)], 0.004, seg=5)
    topfpflanze(7.28, 0.92, -1.62, 0.3, wort='tsvetok', topf='h_ton', r=0.06, bluete='h_rot', von=(6.2, -1.9))
    topfpflanze(3.52, 0, -4.95, 0.75, wort='tsvetok', topf='h_ton', art='hoch', r=0.12, von=(3.6, -2.7), frei=False)
    with ding('urna', von=(5.5, -1.3)):
        dreh('stahl', [(0.11, 0), (0.135, 0.38), (0.145, 0.4), (0.13, 0.4), (0.12, 0.3), (0, 0.29)], 5.52, 0, -0.24, 18)
    with ding('kuler', von=(6.1, -1.1)):
        kiste('weiss', 6.8, 0, -0.62, 7.14, 1.0, -0.28, r=0.02, seg=2); kiste('dunkel', 6.88, 0.66, -0.635, 7.06, 0.82, -0.618, r=0.004)
        for x, m in ((6.92, 'h_blau'), (7.02, 'h_rot')):
            kiste(m, x - 0.015, 0.83, -0.66, x + 0.015, 0.855, -0.62, r=0.004)
        dreh('h_blau', [(0.07, 0), (0.14, 0.06), (0.14, 0.34), (0.1, 0.4), (0, 0.4)], 6.97, 1.0, -0.45, 20)
