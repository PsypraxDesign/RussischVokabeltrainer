"""Schlafzimmer (Modul spalnya), 5,0 × 4,4 m: Bett an der Nordwand, Fenster im Westen, Kleiderschrank im Osten, Kommode und Tür im Süden."""
import math

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, dreh_bild, kiste, kugel, material, rohr, schlauch, teppich, tischlampe, topfpflanze, zylinder

AUGEN = [(0.4, -4.2, 4.7, -0.3)]
RASTER = 0.42
MITTEL = 0.62                                                    # Belichtung nach dem Mittelwert: alle Zimmer gleich hell
WELT = (0.06, 0.065, 0.075)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)


def bau():
    stoffe.alles(); kit.tafel('spalnya')
    material('sp_wand', '#ffffff', 'ranken', 1.1, glanz=0.05, rau=0.9, laengs=False)
    material('sp_bettdecke', '#8fa9a4', 'gewebe', 0.07)
    r = Raum(5.0, 4.4, 2.7, waende={'N': 'sp_wand', 'O': 'h_wand', 'S': 'h_wand', 'W': 'h_wand'}, fenster=[('W', -3.1, -1.5, 0.92, 2.2)],
             tueren=[('S', 0.5, 1.4, 2.05)], namen={'stena': 'oboi'})
    r.heizung('W', -2.95, -1.65); r.vorhaenge('W', -3.1, -1.5, 'h_rost', y2=2.42, breit=0.45)
    r.schalter('S', 1.62); r.steckdose('N', 4.25)
    bett(); nachttische(); schrank(r); kommode(r); sessel(); kleines(r)
    teppich('teppich', 0.95, -2.75, 4.05, -0.95)
    kit.deckenlampe(2.5, -2.0, 2.7, r=0.27, watt=30); aufhellung(r, 20)


def bett():
    x1, x2, z1, z2 = 1.62, 3.38, -4.36, -2.24
    with ding('krovat', von=(2.5, -1.2)):                                            # Kopfteil
        kiste('h_holz', x1 - 0.04, 0, z1, x2 + 0.04, 1.12, z1 + 0.05, r=0.02, seg=2)
        for i in range(5):
            a = x1 + 0.04 + i * 0.344
            w.polster('h_creme', a, 0.55, z1 + 0.045, a + 0.336, 1.06, z1 + 0.1, r=0.025, ohne=('-z',))
    with ding('krovat', von=(2.5, -1.2)):                                            # Rahmen und Fußteil
        kiste('h_holz', x1, 0.14, z1 + 0.05, x2, 0.34, z2, r=0.012)
        kiste('h_holz', x1 - 0.04, 0, z2 - 0.002, x2 + 0.04, 0.5, z2 + 0.045, r=0.015, seg=2)
    with ding('matras', von=(0.9, -1.9), frei=True):
        w.polster('h_waesche', x1 + 0.03, 0.33, z1 + 0.1, x2 - 0.03, 0.5, z2 - 0.01, r=0.05)
    with ding('prostynya', von=(1.2, -1.6), frei=True):                               # Laken, am Kopfende zu sehen
        w.polster('h_waesche', x1 + 0.02, 0.47, z1 + 0.1, x2 - 0.02, 0.525, z1 + 0.82, r=0.02)
    with ding('odeyalo', von=(2.5, -1.2), frei=True):
        w.polster('sp_bettdecke', x1 - 0.05, 0.4, z1 + 0.8, x2 + 0.05, 0.63, z2 - 0.02, r=0.09, rippen=6, achse='x', tief=0.016)
        w.polster('h_waesche', x1 - 0.045, 0.55, z1 + 0.68, x2 + 0.045, 0.65, z1 + 0.98, r=0.04)     # umgeschlagen
    for a, kipp in ((x1 + 0.1, 0), (x1 + 0.93, 0)):
        with ding('podushka', von=(1.2, -1.6), frei=True):
            w.polster('h_waesche', a, 0.52, z1 + 0.16, a + 0.72, 0.69, z1 + 0.62, r=0.08, wulst=0.03)
    with ding('pled', von=(3.75, -1.6), frei=True):                                  # über das Fußende gelegt
        w.polster('h_senf', x1 - 0.06, 0.42, z2 - 0.55, x2 + 0.06, 0.655, z2 - 0.12, r=0.09)


def nachttische():
    for x, s in ((1.32, -1), (3.68, 1)):
        with ding('tumbochka', von=(x, -2.9)):
            kiste('h_holz', x - 0.22, 0.1, -4.36, x + 0.22, 0.5, -3.96, r=0.01)
            kiste('h_holz', x - 0.24, 0.5, -4.37, x + 0.24, 0.53, -3.94, r=0.008)
            for y in (0.13, 0.32):
                kiste('h_eiche', x - 0.2, y, -3.97, x + 0.2, y + 0.165, -3.948, r=0.006); kugel('messing', 0.014, x, y + 0.085, -3.935, seg=8, ringe=5)
            for a in (-0.19, 0.16):
                for z in (-4.33, -4.0):
                    kiste('h_holz', x + a, 0, z, x + a + 0.03, 0.1, z + 0.03, r=0)
        tischlampe(x + s * 0.06, 0.53, -4.2, 0.44, wort='nochnik', fuss='h_ton', watt=11)
    with ding('budilnik', von=(3.68, -2.9), frei=True):                              # Wecker mit zwei Glocken
        x, z = 3.6, -4.05
        dreh('h_rot', [(0.052, 0), (0.056, 0.008), (0.056, 0.032), (0.05, 0.04)], x, 0, 0, 20)
        w.TEILE[-1].data.transform(_liegend(x, 0.6, z))
        bild('wecker', (x - 0.047, 0.553, z + 0.0405), (x + 0.047, 0.553, z + 0.0405), (x + 0.047, 0.647, z + 0.0405), (x - 0.047, 0.647, z + 0.0405))
        for d in (-0.03, 0.03):
            kugel('messing', 0.021, x + d, 0.664, z + 0.02, sy=0.7, seg=10, ringe=6); rohr('messing', [(x + d, 0.56, z + 0.02), (x + d * 1.5, 0.531, z + 0.02)], 0.005, seg=5)
        rohr('messing', [(x - 0.03, 0.67, z + 0.02), (x, 0.7, z + 0.02), (x + 0.03, 0.67, z + 0.02)], 0.004, seg=5, rund=0.02)
    with ding('kniga', von=(1.32, -2.9), frei=True):
        kiste('h_papier', 1.33, 0.533, -4.09, 1.47, 0.556, -3.97, r=0); kiste('h_buch_blau', 1.325, 0.556, -4.1, 1.475, 0.561, -3.965, r=0)
        bild('buchdeckel', (1.33, 0.5625, -3.967), (1.47, 0.5625, -3.967), (1.47, 0.5625, -4.098), (1.33, 0.5625, -4.098))
    with ding('stakan', von=(1.32, -2.9), frei=True):                                # Glas Wasser
        dreh('weiss', [(0.028, 0), (0.034, 0.1), (0.031, 0.1), (0.028, 0.062), (0, 0.062)], 1.2, 0.531, -4.03, 14)
    with ding('ochki', von=(3.68, -2.9), frei=True):
        for d in (0.0, 0.052):
            rohr('dunkel', [(3.75 + d + 0.02 * math.cos(q * 0.785), 0.537, -4.03 + 0.017 * math.sin(q * 0.785)) for q in range(9)], 0.0025, seg=4)
        rohr('dunkel', [(3.77, 0.537, -4.03), (3.782, 0.537, -4.03)], 0.0025, seg=4)
        for x in (3.73, 3.822):
            rohr('dunkel', [(x, 0.537, -4.03), (x, 0.535, -4.12)], 0.0025, seg=4)


def _liegend(x, y, z):
    """Drehkörper (um 0/0/0 gebaut) kippen: Achse zeigt nach Süden, Mitte auf x, y, z."""
    from mathutils import Matrix
    return Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Translation(-w.P(x, 0, 0))


def schrank(r):
    x1, z1, z2 = 4.4, -3.0, -0.75
    with ding('shkaf', von=(3.3, -1.9)):
        kiste('h_weissholz', x1, 0.07, z1, 4.985, 2.2, z2, r=0.006); kiste('h_weissholz', x1 + 0.04, 0, z1 + 0.02, 4.98, 0.08, z2 - 0.02, r=0)
        kiste('h_weissholz', x1 - 0.04, 2.2, z1 - 0.03, 4.985, 2.26, z2 + 0.03, r=0.012, seg=2)
        for i in (0, 2):
            a = z1 + 0.01 + i * 0.745
            kiste('h_weissholz', x1 - 0.022, 0.1, a, x1 + 0.002, 2.18, a + 0.735, r=0.004)
            for y1, y2 in ((0.2, 0.95), (1.05, 2.08)):
                kiste('h_weissholz', x1 - 0.034, y1, a + 0.09, x1 - 0.02, y2, a + 0.645, r=0.01)
            g = a + (0.69 if i == 0 else 0.045)
            rohr('messing', [(x1 - 0.022, 0.92, g), (x1 - 0.05, 0.92, g), (x1 - 0.05, 1.12, g), (x1 - 0.022, 1.12, g)], 0.007, seg=6, rund=0.015)
    with ding('zerkalo', von=(3.3, -1.9), frei=True):                                # mittlere Tür mit Spiegel
        a = z1 + 0.755
        kiste('h_weissholz', x1 - 0.022, 0.1, a, x1 + 0.002, 2.18, a + 0.735, r=0.004); kiste('spiegel', x1 - 0.028, 0.18, a + 0.06, x1 - 0.02, 2.1, a + 0.675, r=0)
    for z, h, m in ((-2.7, 0.24, 'h_karton'), (-2.2, 0.17, 'h_petrol')):
        with ding('korobka', von=(3.0, -1.9), frei=True):
            kiste(m, 4.5, 2.262, z - 0.2, 4.9, 2.262 + h, z + 0.2, r=0.006); kiste(m, 4.49, 2.262 + h - 0.05, z - 0.21, 4.91, 2.262 + h + 0.012, z + 0.21, r=0.006)


def kommode(r):
    x1, x2, z = 2.2, 3.5, -0.46
    with ding('komod', von=(2.85, -1.5)):
        kiste('h_holz', x1, 0.1, z, x2, 0.82, -0.015, r=0.008); kiste('h_holz', x1 - 0.02, 0.82, z - 0.02, x2 + 0.02, 0.85, -0.01, r=0.008)
        for x in (x1 + 0.03, x2 - 0.08):
            for q in (z + 0.03, -0.09):
                kiste('h_holz', x, 0, q, x + 0.05, 0.1, q + 0.05, r=0)
    for i in range(3):                                                               # Schubladen; die oberste steht offen, darin Socken
        y = 0.13 + i * 0.228
        vor = 0.17 if i == 2 else 0.0
        with ding('yashchik', von=(2.85, -1.5), frei=True):
            kiste('h_eiche', x1 + 0.03, y, z - 0.022 - vor, x2 - 0.03, y + 0.215, z + 0.002 - vor, r=0.006)
            for g in (x1 + 0.33, x2 - 0.33):
                kugel('messing', 0.018, g, y + 0.11, z - 0.036 - vor, seg=8, ringe=5)
            if vor:
                kiste('h_eiche', x1 + 0.055, y + 0.004, z - vor + 0.004, x2 - 0.055, y + 0.02, z, r=0)
                for g in (x1 + 0.04, x2 - 0.055):
                    kiste('h_eiche', g, y, z - vor, g + 0.015, y + 0.17, z, r=0)
    with ding('noski', von=(2.85, -1.5), frei=True):
        for i in range(8):
            schlauch(('h_rot', 'h_blau', 'h_waesche', 'h_senf')[i % 4], [(x1 + 0.12 + i * 0.14, 0.77, -0.6, 0.032), (x1 + 0.15 + i * 0.14, 0.78, -0.55, 0.042), (x1 + 0.12 + i * 0.14, 0.77, -0.5, 0.03)], seg=8)
    r.bild('meer', 'S', 4.05, 1.62, 0.62, 0.42)
    with ding('zerkaltse', von=(2.85, -1.5), frei=True):                              # Kosmetikspiegel: Fuß, Scheibe
        zylinder('messing', 0.075, 0.012, 2.45, 0.85, -0.2, 18); rohr('messing', [(2.45, 0.86, -0.2), (2.45, 1.02, -0.2)], 0.008, seg=6)
    with ding('zerkaltse', von=(2.85, -1.5), frei=True):
        dreh('messing', [(0.12, 0), (0.125, 0.01), (0.12, 0.02)], 2.45, 0, 0, 24); w.TEILE[-1].data.transform(_liegend(2.45, 1.14, -0.21))
        dreh('spiegel', [(0.108, 0), (0.108, 0.004)], 2.45, 0, 0, 24); w.TEILE[-1].data.transform(_nord(2.45, 1.14, -0.212))
    with ding('shkatulka', von=(2.85, -1.5), frei=True):
        kiste('h_holz_dunkel', 2.7, 0.85, -0.3, 2.94, 0.95, -0.14, r=0.008); kiste('messing', 2.695, 0.915, -0.306, 2.945, 0.923, -0.134, r=0); kiste('messing', 2.81, 0.895, -0.31, 2.83, 0.93, -0.298, r=0)
    with ding('dukhi', von=(2.85, -1.5), frei=True):
        kiste('h_rosa', 3.03, 0.85, -0.25, 3.09, 0.93, -0.21, r=0.008); zylinder('messing', 0.013, 0.03, 3.06, 0.93, -0.23, 10)
        dreh('h_blau', [(0.022, 0), (0.035, 0.03), (0.03, 0.055), (0.01, 0.07), (0.01, 0.085)], 3.15, 0.85, -0.2, 12); kugel('messing', 0.014, 3.15, 0.945, -0.2, seg=8, ringe=5)
    topfpflanze(3.35, 0.85, -0.2, 0.32, wort='buket', topf='weiss', r=0.055, bluete='h_rosa', von=(2.85, -1.5))
    with ding('fotografiya', von=(2.85, -1.5), frei=True):
        bildstand(2.98, 0.85, -0.1)


def _nord(x, y, z):
    from mathutils import Matrix
    return Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(-90), 4, 'X') @ Matrix.Translation(-w.P(x, 0, 0))


def bildstand(x, y, z):
    kiste('messing', x - 0.09, y, z, x + 0.09, y + 0.22, z + 0.012, r=0.004)
    bild('hochzeit', (x + 0.078, y + 0.012, z - 0.0015), (x - 0.078, y + 0.012, z - 0.0015), (x - 0.078, y + 0.208, z - 0.0015), (x + 0.078, y + 0.208, z - 0.0015))


def sessel():
    x1, z1 = 0.12, -4.25                                                              # Ecke Nordwest, schaut nach Süden
    with ding('kreslo', von=(0.6, -2.7)):
        w.polster('h_petrol', x1, 0.14, z1 + 0.05, x1 + 0.72, 0.42, z1 + 0.8, r=0.05); w.polster('h_petrol', x1 + 0.1, 0.4, z1 + 0.18, x1 + 0.62, 0.52, z1 + 0.82, r=0.05)
        for x in (x1 + 0.04, x1 + 0.64):
            for z in (z1 + 0.1, z1 + 0.72):
                kiste('h_holz', x, 0, z, x + 0.04, 0.15, z + 0.04, r=0)
    with ding('kreslo', von=(0.6, -2.7)):
        w.polster('h_petrol', x1, 0.35, z1, x1 + 0.72, 0.98, z1 + 0.2, r=0.07)
    for x in (x1 - 0.01, x1 + 0.6):
        with ding('kreslo', von=(0.6, -2.7)):
            w.polster('h_petrol', x, 0.3, z1 + 0.1, x + 0.13, 0.64, z1 + 0.8, r=0.05)
    with ding('kot', von=(0.6, -2.7), frei=True):                                    # Barsik schläft zusammengerollt
        xm, zm = x1 + 0.36, z1 + 0.5
        schlauch('h_fell', [(xm + 0.15 * math.cos(a), 0.58, zm + 0.12 * math.sin(a), q) for a, q in ((-0.6, 0.05), (0.2, 0.075), (1.1, 0.09), (2.0, 0.095), (2.9, 0.085), (3.6, 0.065))], seg=10)
        kugel('h_fell', 0.065, xm + 0.06, 0.6, zm - 0.04, sy=0.85, seg=12, ringe=8)
        for d in (-0.035, 0.035):
            dreh('h_fell', [(0.022, 0), (0, 0.045)], xm + 0.06 + d, 0.638, zm - 0.05, 6)
        schlauch('h_fell', [(xm - 0.14, 0.56, zm + 0.04, 0.03), (xm - 0.12, 0.55, zm + 0.16, 0.028), (xm + 0.02, 0.55, zm + 0.2, 0.024), (xm + 0.13, 0.55, zm + 0.14, 0.012)], seg=8)


def kleines(r):
    with ding('tapochki', von=(3.9, -2.2), frei=True):
        for x in (3.62, 3.76):
            w.polster('h_rost', x, 0.013, -3.3, x + 0.1, 0.03, -3.05, r=0.008, fein=2); schlauch('h_rost', [(x + 0.05, 0.03, -3.12, 0.05), (x + 0.05, 0.035, -3.06, 0.04)], seg=10, flach=0.8)
    with ding('korzina', von=(3.6, -1.0)):                                            # Wäschekorb Ecke Südost
        dreh('h_korb', [(0.17, 0), (0.2, 0.25), (0.215, 0.5), (0.2, 0.5), (0.185, 0.3), (0, 0.28)], 4.68, 0, -0.36, 20)
    with ding('odezhda', von=(3.6, -1.0), frei=True):
        for i, (m, dx, dz) in enumerate((('h_waesche', -0.05, 0.04), ('h_blau', 0.06, 0.0), ('h_rosa', 0.0, -0.06))):
            schlauch(m, [(4.68 + dx - 0.1, 0.46, -0.36 + dz, 0.05), (4.68 + dx, 0.52 + i * 0.015, -0.36 + dz, 0.075), (4.68 + dx + 0.09, 0.47, -0.36 + dz + 0.03, 0.05)], seg=9)
    with ding('kalendar', frei=True):                                                 # hängt neben dem Fenster
        z = -0.62
        kiste('h_papier', 0.001, 1.35, z - 0.15, 0.006, 1.75, z + 0.15, r=0)
        bild('kalender', (0.0075, 1.35, z + 0.15), (0.0075, 1.35, z - 0.15), (0.0075, 1.75, z - 0.15), (0.0075, 1.75, z + 0.15))
    with ding('khalat', von=(1.2, -1.1), frei=True):                                  # Bademantel am Haken neben dem Fenster
        z = -1.0 + 0.0
        kiste('messing', 0.0, 1.78, z - 0.02, 0.05, 1.82, z + 0.02, r=0.005)
        schlauch('h_frottee', [(0.06, 1.8, z, 0.03), (0.075, 1.66, z, 0.1), (0.08, 1.3, z, 0.12), (0.08, 0.95, z, 0.14), (0.08, 0.75, z, 0.145)], seg=12, flach=1.0)
