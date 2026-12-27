"""Hotel „Сне́жная сова́“, Zimmer 305 mit Bad (Modul nomer), 8 × 6,4 m, 2,9 m hoch: Doppelbett an der Westwand, Fenster mit Blick auf den Kreml
im Norden, Schreibtisch mit Fernseher und Minibar im Osten, Schrank mit Safe an der Südwand, Bad im Südosten."""
import math

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, gruppe, kiste, kugel, material, rohr, schlauch, tafel, topfpflanze, zone, zylinder

AUGEN = [(0.35, -6.0, 7.65, -0.35)]
RASTER = 0.55
MITTEL = 0.62
WELT = (0.07, 0.065, 0.06)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
H = 2.9


def bau():
    stoffe.alles(); tafel('nomer')
    m = material
    m('no_wand', '#e6dccb', 'korn', 0.6, glanz=0.08, rau=0.8)
    m('no_boden', '#a47a52', 'holz', 1.2, glanz=0.4, rau=0.35)
    m('no_fliese', '#cfe0e2', 'bodenfliese', 0.5, glanz=0.6, rau=0.2, laengs=False)
    m('no_holz', '#6e4830', 'holz', 0.9, glanz=0.4, rau=0.38)
    m('no_blau', '#1d4466', 'gewebe', 0.1)
    m('no_samt', '#7e2a32', 'gewebe', 0.08)
    m('no_weiss', '#f1efe8', 'gewebe', 0.08)
    m('no_stahl', '#b8bcc4', metall=True, glanz=0.8, rau=0.35)
    m('no_vorhang', '#dfe8ea', 'gewebe', 0.08, doppel=True)
    m('no_glas', '#cfe4ec', glanz=0.9, rau=0.08)
    r = Raum(8.0, 6.4, H, waende='no_wand', boden='no_boden', fenster=[('N', 2.6, 4.9, 0.6, 2.45)], tueren=[('S', 0.55, 1.55, 2.15)],
             tuer='no_holz', leiste='no_holz', aussicht='strasse', fensterlicht=0.0)
    aussicht(); r.vorhaenge('N', 2.6, 4.9, mat='no_samt', y2=2.62, breit=0.45)
    r.schalter('S', 1.78, 1.15); r.steckdose('W', -1.3); r.steckdose('O', -5.9)
    r.heizung('N', 2.85, 4.65, y=0.5)
    bett(); nachttische(); schrank(); ablage(); schreibtisch(r); minibar(); sitzplatz(); klima(); buegeln(); bad(r); tuerschmuck(r)
    r.bild('bild', 'W', -3.35, 1.85, 1.25, 0.8, wort='kartina', rahmen='messing', rand=0.045)
    kit.teppich('teppich', 2.0, -4.5, 4.4, -2.4, wort='kovyor')
    with ding('svetilnik', frei=True):
        rohr('messing', [(3.4, H, -3.2), (3.4, 2.55, -3.2)], 0.008, seg=6)
        dreh('h_schirm', [(0.27, 0), (0.2, 0.18), (0.19, 0.18), (0.265, 0.0)], 3.4, 2.38, -3.2, 26, offen=True)
    w.flaechenlicht(3.4, 2.36, -3.2, 0.4, 0.4, (0, -1, 0), 34, (1.0, 0.88, 0.7))
    w.flaechenlicht(3.4, 2.62, -3.2, 0.4, 0.4, (0, 1, 0), 10, (1.0, 0.88, 0.7))
    kit.deckenlampe(6.8, -1.3, H, r=0.2, wort='svetilnik', art='flach', watt=22)
    kit.deckenlampe(1.1, -0.9, H, r=0.18, wort='svetilnik', art='flach', watt=14)
    aufhellung(r, 62)


def flach(feld, x1, z1, x2, z2, y):
    bild(feld, (x1, y, z2), (x2, y, z2), (x2, y, z1), (x1, y, z1))


def aussicht():
    """Gemalter Blick auf den Kreml hinter den Fensterflügeln """
    with ding('okno', frei=True, kasten=False):
        bild('blick', (2.6, 0.6, -6.578), (4.9, 0.6, -6.578), (4.9, 2.45, -6.578), (2.6, 2.45, -6.578), mat='w_bilder')
    zone('kreml', 2.85, 0.75, -6.43, 4.7, 1.7, -6.4, stueck=True)


def bett():
    z1, z2 = -4.35, -2.35
    von = (3.0, -3.3)
    with ding('krovat', von=von):
        kiste('no_holz', 0.004, 0, z1 - 0.05, 0.12, 1.2, z2 + 0.05, r=0.02, seg=2)
    with ding('krovat', von=von):
        kiste('no_holz', 0.12, 0.08, z1, 2.2, 0.34, z2, r=0.02)
        for x in (0.2, 2.05):
            for z in (z1 + 0.04, z2 - 0.12):
                kiste('no_holz', x, 0, z, x + 0.08, 0.1, z + 0.08, r=0.006)
    with ding('krovat', von=von, frei=True):
        w.polster('no_weiss', 0.14, 0.33, z1 + 0.03, 2.17, 0.55, z2 - 0.03, r=0.06, fein=2)
    with ding('odeyalo', von=von, frei=True):
        w.polster('no_blau', 0.85, 0.52, z1 - 0.012, 2.19, 0.63, z2 + 0.012, r=0.05, fein=2)
        w.polster('no_weiss', 0.72, 0.55, z1 - 0.006, 0.9, 0.645, z2 + 0.006, r=0.03, fein=2)
    with ding('pled', von=von, frei=True):
        w.polster('no_samt', 1.65, 0.625, z1 - 0.025, 1.98, 0.665, z2 + 0.025, r=0.012, fein=2)
    for a, b in ((z1 + 0.12, z1 + 0.92), (z2 - 0.92, z2 - 0.12)):
        with ding('podushka', von=von, frei=True):
            w.polster('no_weiss', 0.2, 0.53, a, 0.66, 0.75, b, r=0.09, wulst=0.02, fein=3)


def nachttische():
    for z1, z2 in ((-4.95, -4.45), (-2.25, -1.75)):
        von = (1.6, (z1 + z2) / 2)
        with ding('tumbochka', von=von):
            kiste('no_holz', 0.02, 0.06, z1, 0.46, 0.52, z2, r=0.012)
            kiste('no_stahl', 0.46, 0.34, z1 + 0.16, 0.475, 0.37, z2 - 0.16, r=0.004)
            for x in (0.04, 0.4):
                for z in (z1 + 0.02, z2 - 0.06):
                    kiste('no_holz', x, 0, z, x + 0.04, 0.065, z + 0.04, r=0.003)
        kit.tischlampe(0.17, 0.521, z1 + 0.14 if z1 < -3 else z2 - 0.14, hoch=0.42, wort='lampa', watt=7)
    with ding('telefon', von=(1.6, -4.7), frei=True):
        kiste('dunkel', 0.2, 0.521, -4.72, 0.42, 0.57, -4.52, r=0.015, seg=2)
        schlauch('dunkel', [(0.24, 0.6, -4.72, 0.028), (0.25, 0.615, -4.68, 0.015), (0.25, 0.615, -4.56, 0.015), (0.24, 0.6, -4.52, 0.028)], seg=8)
    with ding('stakan', von=(1.6, -2.0), frei=True):
        dreh('no_glas', [(0.028, 0), (0.036, 0.1), (0.033, 0.1), (0.026, 0.008), (0, 0.008)], 0.32, 0.521, -2.05, 12)
    with ding('tapochki', von=(2.9, -1.8), frei=True):
        for x in (1.55, 1.73):
            w.polster('no_weiss', x, 0.002, -2.14, x + 0.12, 0.04, -1.86, r=0.018, fein=2)
            w.polster('no_weiss', x + 0.004, 0.03, -2.0, x + 0.116, 0.09, -1.86, r=0.03, fein=2)


def schrank():
    x1, x2, z = 2.1, 3.9, -0.62
    von = (2.7, -1.8)
    with ding('shkaf', von=von):
        kiste('no_holz', x1, 0, z, x1 + 0.04, 2.3, -0.004, r=0.006)
        kiste('no_holz', x2 - 0.04, 0, z, x2, 2.3, -0.004, r=0.006)
    with ding('shkaf', von=von):
        kiste('no_holz', x1 + 0.041, 0.001, z + 0.02, 2.96, 0.08, -0.004, r=0.004)
        kiste('no_holz', 2.961, 0.001, z + 0.02, x2 - 0.041, 0.08, -0.004, r=0.004)
    with ding('shkaf', von=von, frei=True):
        kiste('no_holz', x1 + 0.041, 2.22, z, x2 - 0.041, 2.3, -0.004, r=0.004)
        kiste('no_holz', 2.94, 0.081, z + 0.01, 2.98, 2.219, -0.004, r=0.003)
    with ding('shkaf', von=von, frei=True):                                          # rechte Tür zu
        kiste('no_holz', x1 + 0.045, 0.085, z, 2.937, 2.215, z + 0.03, r=0.006)
        kiste('messing', 2.85, 1.05, z - 0.02, 2.88, 1.3, z - 0.002, r=0.006)
    for y in (0.55, 0.95, 1.55):
        with ding('polka', von=von, frei=True):
            kiste('no_holz', 2.981, y, z + 0.04, x2 - 0.041, y + 0.025, -0.01, r=0.003)
    with ding('seyf', von=von, frei=True):
        kiste('dunkel', 3.14, 0.976, z + 0.07, 3.7, 1.32, -0.05, r=0.012)
        kiste('no_stahl', 3.18, 1.0, z + 0.052, 3.66, 1.29, z + 0.072, r=0.006)
        for i in range(3):
            for k in range(4):
                kiste('dunkel', 3.44 + i * 0.045, 1.05 + k * 0.04, z + 0.046, 3.47 + i * 0.045, 1.075 + k * 0.04, z + 0.054, r=0.002)
        kiste('h_gruen', 3.44, 1.22, z + 0.048, 3.56, 1.255, z + 0.053, r=0)
        rohr('messing', [(3.3, 1.14, z + 0.05), (3.3, 1.14, z + 0.02)], 0.035, seg=14)
    with ding('polotentse', von=von, frei=True):
        w.polster('no_weiss', 3.1, 1.577, z + 0.1, 3.62, 1.72, -0.1, r=0.04, fein=2)
    with ding('korzina', von=von, frei=True):
        dreh('h_korb', [(0.16, 0), (0.2, 0.36), (0.19, 0.36), (0.15, 0.02), (0, 0.02)], 3.42, 0.081, -0.32, 16)


def ablage():
    """Kofferbock mit Koffer, daneben die Garderobenhaken."""
    von = (4.6, -1.7)
    with ding('taburet', von=von):
        for x in (4.25, 4.95):
            rohr('no_stahl', [(x, 0, -0.55), (x, 0.42, -0.2)], 0.016, seg=6); rohr('no_stahl', [(x, 0, -0.2), (x, 0.42, -0.55)], 0.016, seg=6)
        for z in (-0.55, -0.375, -0.2):
            rohr('no_samt', [(4.22, 0.43, z), (4.98, 0.43, z)], 0.022, seg=8)
    with ding('chemodan', von=von, frei=True):
        kiste('h_rot', 4.3, 0.456, -0.58, 4.92, 0.66, -0.16, r=0.05, seg=2)
        for x in (4.44, 4.76):
            kiste('dunkel', x, 0.452, -0.588, x + 0.035, 0.664, -0.152, r=0.004)
        rohr('dunkel', [(4.52, 0.56, -0.585), (4.53, 0.58, -0.64), (4.69, 0.58, -0.64), (4.7, 0.56, -0.585)], 0.012, seg=6, rund=0.03)


def schreibtisch(r):
    von = (6.4, -4.6)
    x1, x2, z1, z2, y = 7.3, 7.96, -5.5, -3.9, 0.76
    with ding('stol', von=von):
        kiste('no_holz', x1, y - 0.04, z1, x2, y, z2, r=0.012)
    with ding('stol', von=von):
        for z in (z1 + 0.02, z2 - 0.07):
            kiste('no_holz', x1 + 0.03, 0, z, x2 - 0.02, y - 0.042, z + 0.05, r=0.006)
    with ding('televizor', von=von, frei=True):
        kiste('dunkel', 7.945, 1.0, -5.3, 7.99, 1.68, -4.15, r=0.012)
        bild('tv', (7.943, 1.035, -5.265), (7.943, 1.035, -4.185), (7.943, 1.645, -4.185), (7.943, 1.645, -5.265), mat='w_glasur')
    with ding('menyu', von=von, frei=True):
        with gruppe((7.6, y + 0.11, -4.1), -25):
            kiste('no_holz', 7.6, y + 0.001, -4.24, 7.62, y + 0.27, -4.04, r=0.003)
            bild('service', (7.598, y + 0.008, -4.232), (7.598, y + 0.008, -4.048), (7.598, y + 0.262, -4.048), (7.598, y + 0.262, -4.232))
    with ding('chaynik', von=von, frei=True):
        dreh('no_stahl', [(0.08, 0), (0.085, 0.02), (0.07, 0.15), (0.05, 0.19), (0.02, 0.2), (0.015, 0.22), (0, 0.22)], 7.62, y, -5.25, 16)
        rohr('dunkel', [(7.62, y + 0.17, -5.19), (7.62, y + 0.19, -5.12), (7.62, y + 0.06, -5.13), (7.62, y + 0.04, -5.175)], 0.014, seg=6, rund=0.04)
        rohr('no_stahl', [(7.62, y + 0.1, -5.31), (7.62, y + 0.17, -5.38)], 0.016, seg=7)
    for z in (-4.9, -4.72):
        with ding('chashka', von=von, frei=True):
            zylinder('weiss', 0.055, 0.008, 7.55, y, z, 14)
            dreh('weiss', [(0.024, 0), (0.036, 0.06), (0.032, 0.06), (0.022, 0.012), (0, 0.012)], 7.55, y + 0.008, z, 12)
    with ding('pult', von=von, frei=True):
        kiste('dunkel', 7.36, y + 0.001, -4.52, 7.43, y + 0.025, -4.3, r=0.008)
        for i in range(5):
            kugel('h_rot' if i == 4 else 'weiss', 0.008, 7.395, y + 0.026, -4.49 + i * 0.037, seg=6, ringe=4)
    kit.stuhl('no_holz', 6.85, -4.65, 90, sitz='no_blau', wort='stul', von=(5.9, -4.2))
    with ding('plan', von=(6.4, -3.0), frei=True):
        r.q('no_stahl', 'O', -3.0, -2.72, 1.35, 1.72, -0.004, 0.012, r=0.003)
        bild('plan', (7.986, 1.36, -2.99), (7.986, 1.36, -2.73), (7.986, 1.71, -2.73), (7.986, 1.71, -2.99))


def minibar():
    von = (6.4, -3.4)
    x1, x2, z1, z2 = 7.38, 7.96, -3.75, -3.15
    with ding('minibar', von=von):
        kiste('dunkel', x1 + 0.03, 0.02, z1, x2, 0.7, z2, r=0.012)
        kiste('no_holz', x1, 0.701, z1 - 0.02, x2 + 0.02, 0.74, z2 + 0.02, r=0.008)
    with ding('minibar', von=von, frei=True):                                          # offene Front mit Flaschen
        kiste('no_stahl', x1 + 0.005, 0.04, z1 + 0.02, x1 + 0.03, 0.07, z2 - 0.02, r=0.003)
        kiste('no_stahl', x1 + 0.005, 0.64, z1 + 0.02, x1 + 0.03, 0.67, z2 - 0.02, r=0.003)
        kiste('no_stahl', x1 + 0.006, 0.34, z1 + 0.02, x1 + 0.028, 0.355, z2 - 0.02, r=0.002)
    for i, (z, mat) in enumerate(((-3.66, 'glas_blau'), (-3.54, 'h_rot'), (-3.42, 'no_glas'), (-3.3, 'h_gruen'))):
        with ding('butylka', von=von, frei=True):
            dreh(mat, [(0.032, 0), (0.035, 0.02), (0.035, 0.16), (0.013, 0.21), (0.012, 0.25), (0, 0.25)], x1 - 0.012, 0.071, z, 10)
    with ding('tsennik', von=von, frei=True):
        kiste('no_holz', 7.7, 0.741, -3.62, 7.72, 0.98, -3.42, r=0.003)
        bild('minibar', (7.698, 0.746, -3.615), (7.698, 0.746, -3.425), (7.698, 0.975, -3.425), (7.698, 0.975, -3.615))


def sitzplatz():
    von = (5.3, -4.4)
    with gruppe((5.75, 0, -5.55), -25):
        with ding('kreslo', von=von):
            w.polster('no_blau', 5.45, 0.17, -5.85, 6.05, 0.45, -5.2, r=0.07, fein=2)
            for x in (5.46, 5.98):
                for z in (-5.84, -5.27):
                    zylinder('no_holz', 0.022, 0.18, x + 0.02, 0, z, 8)
        for a, b in ((5.33, 5.47), (6.03, 6.17)):
            with ding('kreslo', von=von, frei=True):
                w.polster('no_blau', a, 0.17, -5.9, b, 0.66, -5.18, r=0.06, fein=2)
        with ding('kreslo', von=von, frei=True):
            w.polster('no_blau', 5.45, 0.3, -5.95, 6.05, 0.98, -5.76, r=0.08, fein=2)
    with ding('stolik', von=von):
        zylinder('no_holz', 0.3, 0.035, 6.65, 0.5, -5.55, 22, fase=0.01)
        dreh('no_holz', [(0.17, 0), (0.15, 0.03), (0.035, 0.08), (0.035, 0.5)], 6.65, 0, -5.55, 14)
    y = 0.535
    with ding('frukty', von=von, frei=True):
        dreh('weiss', [(0.06, 0), (0.13, 0.035), (0.14, 0.055), (0.12, 0.055), (0.09, 0.025), (0, 0.02)], 6.65, y, -5.55, 18)
        kugel('h_rot', 0.045, 6.61, y + 0.07, -5.55, seg=10, ringe=7); kugel('h_gruen', 0.045, 6.7, y + 0.07, -5.52, seg=10, ringe=7)
        kugel('messing', 0.042, 6.66, y + 0.068, -5.62, seg=10, ringe=7)
    topfpflanze(0.45, 0, -5.85, hoch=0.9, wort='rastenie', art='hoch', r=0.17)


def klima():
    with ding('konditsioner', von=(5.9, -4.6), frei=True):
        kiste('weiss', 5.6, 2.34, -6.398, 6.55, 2.66, -6.17, r=0.05, seg=2)
        bild('konditsioner', (5.68, 2.45, -6.166), (6.47, 2.45, -6.166), (6.47, 2.62, -6.166), (5.68, 2.62, -6.166))
        kiste('no_stahl', 5.66, 2.355, -6.19, 6.49, 2.39, -6.155, r=0.005)


def buegeln():
    von = (1.6, -5.0)
    with ding('gladilnaya_doska', von=von):
        for a, b in (((1.05, -6.0), (1.75, -6.0)), ((1.75, -6.0), (1.05, -6.0))):
            rohr('no_stahl', [(a[0], 0, a[1]), (b[0], 0.84, b[1])], 0.018, seg=6)
    with ding('gladilnaya_doska', von=von, frei=True):
        w.polster('no_blau', 0.85, 0.84, -6.16, 1.95, 0.89, -5.84, r=0.025, fein=2)
    zone('utyug', 1.46, 0.9, -6.09, 1.74, 0.99, -5.93, stueck=True)
    with ding('utyug', von=von, frei=True, kasten=False):
        kiste('weiss', 1.46, 0.906, -6.09, 1.74, 0.939, -5.93, r=0.012)
        kiste('no_stahl', 1.47, 0.904, -6.085, 1.73, 0.914, -5.935, r=0.002)
        kiste('h_blau', 1.5, 0.934, -6.065, 1.68, 0.989, -5.955, r=0.03, seg=2)
        rohr('dunkel', [(1.51, 0.96, -6.01), (1.54, 1.03, -6.01), (1.66, 1.03, -6.01), (1.69, 0.96, -6.01)], 0.015, seg=6, rund=0.03)


def bad(r):
    """Bad im Südosten: x 5.4 … 8, z −2.3 … 0, Durchgang in der Westwand des Bads."""
    with ding('stena'):
        kiste('no_wand', 5.4, 0, -2.3, 5.5, H - 0.003, -1.82, r=0.004)
    with ding('stena'):
        kiste('no_wand', 5.4, 2.15, -1.819, 5.5, H - 0.003, -0.55, r=0.002)
    with ding('stena'):
        kiste('no_wand', 5.4, 0, -0.549, 5.5, H - 0.003, -0.004, r=0.004)
    with ding('stena'):
        kiste('no_wand', 5.501, 0, -2.3, 7.996, H - 0.003, -2.2, r=0.004)
    with ding('dver', frei=True):
        for z in (-1.82, -0.55):
            kiste('no_holz', 5.385, 0, z - 0.035, 5.515, 2.19, z + 0.035, r=0.008)
        kiste('no_holz', 5.386, 2.155, -1.784, 5.514, 2.2, -0.586, r=0.006)
    with ding('pol', frei=True):
        kiste('no_fliese', 5.502, 0.001, -2.198, 7.996, 0.012, -0.004, r=0)
    von = (6.4, -1.2)
    with ding('plitka', frei=True):                                                   # Wandfliesen
        kiste('no_fliese', 5.502, 0.013, -2.199, 7.995, 1.5, -2.188, r=0)
        kiste('no_fliese', 7.978, 0.013, -2.187, 7.996, 1.5, -0.02, r=0)
    with ding('dush', von=(6.5, -1.4), frei=True):
        kiste('weiss', 7.0, 0.013, -2.185, 7.98, 0.09, -1.2, r=0.02)
        rohr('no_stahl', [(7.9, 0.9, -1.9), (7.9, 2.15, -1.9), (7.62, 2.2, -1.9)], 0.016, seg=7, rund=0.08)
        dreh('no_stahl', [(0.01, 0.05), (0.09, 0.0), (0.085, -0.012), (0, -0.012)], 7.62, 2.16, -1.9, 16)
        rohr('no_stahl', [(7.93, 1.1, -1.9), (7.99, 1.1, -1.9)], 0.04, seg=10)
    with ding('dush', von=(6.5, -1.4), frei=True):
        rohr('no_stahl', [(6.99, 0.09, -1.19), (6.99, 2.05, -1.19), (7.98, 2.05, -1.19)], 0.014, seg=6, rund=0.03)
        w.vorhang('no_vorhang', 7.5, 7.95, 0.12, 2.04, -1.19, tiefe=0.05, falten=6)
    with ding('rakovina', von=von):
        dreh('weiss', [(0.1, 0.0), (0.24, 0.1), (0.26, 0.15), (0.22, 0.15), (0.19, 0.09), (0, 0.07)], 6.35, 0.72, -0.3, 22)
    with ding('rakovina', von=von, frei=True):
        dreh('weiss', [(0.12, 0), (0.07, 0.05), (0.055, 0.72)], 6.35, 0.0, -0.3, 14)
    with ding('kran', von=von, frei=True):
        rohr('no_stahl', [(6.35, 0.85, -0.075), (6.35, 0.98, -0.075), (6.35, 0.98, -0.19), (6.35, 0.94, -0.19)], 0.014, seg=8, rund=0.03)
    with ding('mylo', von=von, frei=True):
        w.polster('h_petrol', 6.5, 0.872, -0.2, 6.6, 0.905, -0.12, r=0.015, fein=2)
    with ding('shampun', von=von, frei=True):
        dreh('h_gruen', [(0.028, 0), (0.03, 0.12), (0.012, 0.14), (0.012, 0.165), (0, 0.165)], 6.15, 0.872, -0.14, 10)
    with ding('zerkalo', von=von, frei=True):
        kiste('no_stahl', 6.03, 1.14, -0.03, 6.67, 1.95, -0.005, r=0.008)
        kiste('no_glas', 6.06, 1.17, -0.037, 6.64, 1.92, -0.029, r=0)
    with ding('polotentse', von=von, frei=True):
        rohr('no_stahl', [(6.82, 1.3, -0.06), (7.34, 1.3, -0.06)], 0.012, seg=6)
        w.polster('no_weiss', 6.86, 0.82, -0.085, 7.3, 1.315, -0.035, r=0.018, fein=2)
    with ding('fen', von=von, frei=True):
        kiste('no_stahl', 5.62, 1.3, -0.04, 5.78, 1.46, -0.005, r=0.006)
        rohr('weiss', [(5.64, 1.4, -0.09), (5.85, 1.4, -0.09)], 0.042, seg=12)
        rohr('weiss', [(5.73, 1.39, -0.09), (5.71, 1.26, -0.09)], 0.022, seg=8)
    with ding('unitaz', von=(6.6, -1.3)):
        dreh('weiss', [(0.14, 0), (0.1, 0.12), (0.21, 0.34), (0.23, 0.4), (0.18, 0.4), (0.12, 0.28), (0, 0.26)], 5.95, 0.013, -1.82, 20)
        kiste('weiss', 5.72, 0.36, -2.17, 6.18, 0.82, -2.01, r=0.03, seg=2)
    with ding('bumaga', von=(6.4, -1.4), frei=True):
        rohr('no_stahl', [(6.4, 0.7, -2.185), (6.4, 0.7, -2.1), (6.56, 0.7, -2.1)], 0.01, seg=6, rund=0.02)
        rohr('weiss', [(6.43, 0.7, -2.1), (6.54, 0.7, -2.1)], 0.058, seg=14)
    with ding('kovrik', frei=True):
        kiste('no_blau', 7.02, 0.013, -1.1, 7.75, 0.028, -0.7, r=0.004)
    with ding('halat', von=(4.4, -1.4), frei=True):
        rohr('messing', [(5.399, 1.78, -2.06), (5.33, 1.78, -2.06), (5.33, 1.83, -2.06)], 0.01, seg=6, rund=0.015)
        schlauch('no_weiss', [(5.33, 1.76, -2.06, 0.03), (5.32, 1.68, -2.06, 0.1), (5.31, 1.45, -2.06, 0.16), (5.31, 1.15, -2.06, 0.15), (5.31, 0.72, -2.06, 0.19), (5.31, 0.7, -2.06, 0.05)], seg=12)
        rohr('no_samt', [(5.23, 1.2, -2.21), (5.14, 1.19, -2.06), (5.23, 1.2, -1.91)], 0.018, seg=8, rund=0.1)


def tuerschmuck(r):
    with ding('tablichka', von=(1.3, -1.6), frei=True):
        rohr('no_stahl', [(0.62, 1.06, -0.068), (0.62, 1.09, -0.074), (0.66, 1.09, -0.074), (0.66, 1.06, -0.068)], 0.006, seg=5)
        kiste('h_rot', 0.55, 0.64, -0.082, 0.73, 1.062, -0.074, r=0.002)
        bild('schild', (0.73, 0.645, -0.0835), (0.55, 0.645, -0.0835), (0.55, 1.055, -0.0835), (0.73, 1.055, -0.0835))
    with ding('nomer', frei=True):
        kiste('messing', 0.87, 1.55, -0.05, 1.23, 1.75, -0.03, r=0.006)
        bild('tuer', (1.22, 1.565, -0.052), (0.88, 1.565, -0.052), (0.88, 1.735, -0.052), (1.22, 1.735, -0.052))
