"""Hotel „Сне́жная сова́“, Halle (Modul gostinitsa), 11 × 9 m, 3,6 m hoch: Rezeption mit Schlüsselfächern im Norden, Aufzug im Nordosten,
Concierge und Stadtplan im Osten, Sitzecke vor den Fenstern im Westen, Eingang mit Gepäckwagen im Süden. Erfundenes Haus, erfundene Preise."""
import math

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, gruppe, kiste, kugel, material, rohr, schlauch, tafel, topfpflanze, zone, zylinder

AUGEN = [(0.35, -8.7, 10.65, -0.35)]
RASTER = 0.7
MITTEL = 0.62
WELT = (0.07, 0.065, 0.06)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
H = 3.6


def bau():
    stoffe.alles(); tafel('gostinitsa')
    m = material
    m('go_wand', '#e9dfc9', 'korn', 0.6, glanz=0.08, rau=0.8)
    m('go_sockel', '#16324f', glanz=0.3, rau=0.45)
    m('go_boden', '#d8cfbd', 'bodenfliese', 1.0, glanz=0.65, rau=0.22, laengs=False)
    m('go_holz', '#8a5a36', 'holz', 0.9, glanz=0.45, rau=0.35)
    m('go_stein', '#e4ded2', 'korn', 0.4, glanz=0.6, rau=0.25)
    m('go_samt', '#7e2a32', 'gewebe', 0.08)
    m('go_blau', '#1d4466', 'gewebe', 0.1)
    m('go_stahl', '#b8bcc4', metall=True, glanz=0.8, rau=0.35)
    m('go_leder', '#6a3f2a', glanz=0.35, rau=0.45)
    r = Raum(11.0, 9.0, H, waende='go_wand', boden='go_boden', fenster=[('W', -6.6, -5.1, 0.8, 2.7), ('W', -3.5, -2.0, 0.8, 2.7)],
             tueren=[('S', 4.8, 6.2, 2.5)], sockel=0.9, sockel_mat='go_sockel', tuer='go_holz', aussicht='strasse')
    r.schalter('S', 6.55, 1.2); r.steckdose('S', 9.6); r.steckdose('W', -0.8)
    r.heizung('W', -6.45, -5.25, y=0.66); r.heizung('W', -3.35, -2.15, y=0.66)
    r.vorhaenge('W', -6.6, -5.1, mat='go_samt', y2=2.95, breit=0.38); r.vorhaenge('W', -3.5, -2.0, mat='go_samt', y2=2.95, breit=0.38)
    rueckwand(r); rezeption(); auf_der_theke(); saeulen(); aufzug(); kammer(); teetisch(); concierge(r); uhren(r); sitzecke(r); eingang(r); wagen(); bilder(r)
    kit.teppich('teppich', 4.75, -6.4, 6.25, -0.7, wort='dorozhka')
    with ding('lyustra', frei=True):
        rohr('messing', [(4.6, H, -4.2), (4.6, 3.0, -4.2)], 0.014, seg=6)
        dreh('messing', [(0.03, 0), (0.09, 0.06), (0.04, 0.14), (0.02, 0.2)], 4.6, 2.84, -4.2, 16)
        for i in range(8):
            a = i * math.pi / 4
            x, z = 4.6 + 0.52 * math.sin(a), -4.2 + 0.52 * math.cos(a)
            rohr('messing', [(4.6, 2.9, -4.2), (4.6 + 0.3 * math.sin(a), 2.8, -4.2 + 0.3 * math.cos(a)), (x, 2.9, z)], 0.012, seg=6, rund=0.15)
            zylinder('messing', 0.035, 0.02, x, 2.9, z, 10); kugel('h_schirm', 0.045, x, 2.97, z, seg=10, ringe=7)
            kugel('glas_blau', 0.022, x, 2.8, z, seg=8, ringe=5)
    w.flaechenlicht(4.6, 2.75, -4.2, 0.9, 0.9, (0, -1, 0), 45, (1.0, 0.88, 0.68))
    w.flaechenlicht(4.6, 3.1, -4.2, 0.9, 0.9, (0, 1, 0), 14, (1.0, 0.88, 0.68))
    for x, z in ((2.2, -7.4), (6.4, -7.4), (9.2, -7.0), (9.2, -2.4), (2.2, -1.6)):
        kit.deckenlampe(x, z, H, r=0.26, wort='svetilnik', art='flach', watt=20, farbe=(1.0, 0.93, 0.82))
    aufhellung(r, 40)


def rueckwand(r):
    """Hotelschild und das Brett mit den Schlüsselfächern hinter der Rezeption."""
    with ding('vyveska', frei=True):
        kiste('go_holz', 2.45, 2.52, -9.0, 5.95, 3.46, -8.97, r=0.006)
        bild('nadpis', (2.5, 2.54, -8.968), (5.9, 2.54, -8.968), (5.9, 3.46, -8.968), (2.5, 3.46, -8.968))
    x0, y0, bx, by = 2.95, 1.2, 0.46, 0.4
    with ding('yacheyka', von=(4.2, -5.6), frei=True):
        kiste('go_holz', x0 - 0.05, y0 - 0.05, -9.0, x0 + 5 * bx + 0.05, y0 + 3 * by + 0.05, -8.96, r=0.004)
        bild('n_schl', (x0, y0, -8.958), (x0 + 5 * bx, y0, -8.958), (x0 + 5 * bx, y0 + 3 * by, -8.958), (x0, y0 + 3 * by, -8.958))
    for i in range(6):
        with ding('yacheyka', von=(4.2, -5.6), frei=True, plus=0.0):
            kiste('go_holz', x0 + i * bx - 0.012, y0 - 0.01, -8.956, x0 + i * bx + 0.012, y0 + 3 * by + 0.01, -8.9, r=0.003)
    for i in range(4):
        with ding('yacheyka', von=(4.2, -5.6), frei=True, plus=0.0):
            kiste('go_holz', x0 + 0.013, y0 + i * by - 0.012, -8.954, x0 + 5 * bx - 0.013, y0 + i * by + 0.012, -8.902, r=0.003)
    for i, k in ((0, 2), (1, 2), (3, 2), (2, 1), (4, 1), (0, 0), (3, 0)):          # Schlüssel in den Fächern
        x, y = x0 + i * bx + bx / 2, y0 + k * by + by - 0.11
        with ding('klyuch', von=(4.2, -5.6), frei=True):
            rohr('messing', [(x, y, -8.93), (x, y - 0.035, -8.92)], 0.006, seg=5)
            rohr('messing', [(x - 0.028, y - 0.06, -8.92), (x, y - 0.03, -8.92), (x + 0.028, y - 0.06, -8.92), (x, y - 0.09, -8.92), (x - 0.028, y - 0.06, -8.92)], 0.009, seg=6, rund=0.02)
            rohr('messing', [(x, y - 0.09, -8.92), (x, y - 0.14, -8.92), (x + 0.025, y - 0.14, -8.92)], 0.008, seg=6)


def rezeption():
    von = (4.2, -5.4)
    x1, x2, z1, z2, y = 2.3, 6.1, -7.25, -6.75, 1.1
    with ding('stoyka', von=von):
        kiste('go_holz', x1, 0.0, -7.18, 4.2, y - 0.05, -6.85, r=0.012)
        for i in range(2):
            a = x1 + 0.16 + i * 0.9
            kiste('go_blau', a, 0.2, -6.855, a + 0.7, 0.9, -6.838, r=0.008)
    with ding('stoyka', von=von):
        kiste('go_holz', 4.202, 0.0, -7.18, x2, y - 0.05, -6.85, r=0.012)
        for i in range(2):
            a = 4.36 + i * 0.9
            kiste('go_blau', a, 0.2, -6.855, a + 0.7, 0.9, -6.838, r=0.008)
    with ding('stoyka', von=von):
        kiste('go_stein', x1 - 0.06, y - 0.048, z1, 4.2, y, z2 + 0.04, r=0.012, seg=2)
    with ding('stoyka', von=von):
        kiste('go_stein', 4.202, y - 0.048, z1, x2 + 0.06, y, z2 + 0.04, r=0.012, seg=2)
    with ding('stoyka', von=von, frei=True):
        kiste('messing', 3.55, 0.945, -6.856, 4.85, 1.035, -6.83, r=0.004)
        bild('s_reg', (3.63, 0.952, -6.828), (4.77, 0.952, -6.828), (4.77, 1.028, -6.828), (3.63, 1.028, -6.828))


def flach(feld, x1, z1, x2, z2, y):
    bild(feld, (x1, y, z2), (x2, y, z2), (x2, y, z1), (x1, y, z1))


def auf_der_theke():
    y = 1.1
    with ding('zvonok', von=(5.0, -5.6), frei=True):
        zylinder('dunkel', 0.075, 0.014, 5.0, y, -6.88, 18)
        dreh('messing', [(0.07, 0), (0.068, 0.02), (0.05, 0.055), (0.018, 0.072), (0, 0.074)], 5.0, y + 0.014, -6.88, 18)
        kugel('messing', 0.014, 5.0, y + 0.1, -6.88, seg=8, ringe=6)
    with ding('anketa', von=(3.9, -5.6), frei=True):
        kiste('go_holz', 3.76, y + 0.001, -7.12, 4.04, y + 0.006, -6.78, r=0.002)
        flach('anketa', 3.775, -7.105, 4.025, -6.795, y + 0.0075)
    with ding('ruchka', von=(4.1, -5.6), frei=True):
        rohr('go_blau', [(4.1, y + 0.012, -6.82), (4.17, y + 0.012, -7.02)], 0.012, seg=7)
    with ding('pasport', von=(4.4, -5.6), frei=True):
        kiste('h_buch_rot', 4.33, y + 0.001, -7.02, 4.47, y + 0.016, -6.82, r=0.003)
        flach('pasport', 4.335, -7.015, 4.465, -6.825, y + 0.0175)
    with ding('kartochka', von=(4.7, -5.6), frei=True):
        kiste('weiss', 4.6, y + 0.001, -7.12, 4.8, y + 0.008, -6.995, r=0.001)
        flach('klyuchkarte', 4.601, -7.118, 4.798, -6.997, y + 0.0095)
    zone('klyuch', 5.18, 1.1, -7.07, 5.345, 1.14, -6.96, stueck=True)
    zone('klyuch', 5.345, 1.1, -7.025, 5.47, 1.125, -6.96, stueck=True)
    with ding('klyuch', von=(5.3, -5.6), frei=True, kasten=False):
        rohr('messing', [(5.25, y + 0.01, -7.05), (5.25, y + 0.01, -6.97), (5.33, y + 0.01, -6.97), (5.33, y + 0.01, -7.05), (5.25, y + 0.01, -7.05)], 0.009, seg=6, rund=0.03)
        rohr('messing', [(5.33, y + 0.01, -7.01), (5.46, y + 0.01, -7.01), (5.46, y + 0.01, -6.97)], 0.008, seg=6)
        kiste('h_holz_dunkel', 5.18, y + 0.001, -7.03, 5.245, y + 0.022, -6.99, r=0.006)
    with ding('kompyuter', von=(3.2, -5.6), frei=True):
        kiste('dunkel', 3.12, y + 0.001, -7.18, 3.32, y + 0.014, -7.05, r=0.004)
        rohr('go_stahl', [(3.22, y + 0.012, -7.12), (3.22, y + 0.13, -7.13)], 0.018, seg=8)
        with gruppe((3.22, y + 0.25, -7.12), 40):
            kiste('dunkel', 2.98, y + 0.1, -7.145, 3.46, y + 0.42, -7.12, r=0.01)
            bild('bildschirm', (3.44, y + 0.12, -7.148), (3.0, y + 0.12, -7.148), (3.0, y + 0.4, -7.148), (3.44, y + 0.4, -7.148), mat='w_glasur')
            kiste('go_stahl', 3.12, y + 0.2, -7.119, 3.32, y + 0.32, -7.115, r=0.001)
    with ding('telefon', von=(2.6, -5.6), frei=True):
        kiste('dunkel', 2.48, y + 0.001, -7.06, 2.78, y + 0.06, -6.84, r=0.02, seg=2)
        schlauch('dunkel', [(2.48, y + 0.1, -6.99, 0.034), (2.54, y + 0.115, -6.99, 0.018), (2.72, y + 0.115, -6.99, 0.018), (2.78, y + 0.1, -6.99, 0.034)], seg=10)
        for i in range(3):
            for k in range(3):
                kiste('weiss', 2.56 + i * 0.05, y + 0.06, -6.93 + k * 0.025, 2.59 + i * 0.05, y + 0.064, -6.915 + k * 0.025, r=0.001)
    with ding('preyskurant', von=(5.8, -5.6), frei=True):
        kiste('messing', 5.63, y + 0.001, -7.1, 5.99, y + 0.02, -7.0, r=0.004)
        kiste('go_holz', 5.65, y + 0.02, -7.06, 5.97, y + 0.43, -7.04, r=0.004)
        bild('tarif', (5.66, y + 0.028, -7.038), (5.96, y + 0.028, -7.038), (5.96, y + 0.42, -7.038), (5.66, y + 0.42, -7.038))
    with ding('vayfay', von=(2.9, -5.6), frei=True):
        kiste('go_stahl', 2.86, y + 0.001, -6.9, 3.1, y + 0.012, -6.8, r=0.003)
        kiste('weiss', 2.87, y + 0.012, -6.86, 3.09, y + 0.16, -6.845, r=0.003)
        bild('wifi', (2.877, y + 0.018, -6.843), (3.083, y + 0.018, -6.843), (3.083, y + 0.155, -6.843), (2.877, y + 0.155, -6.843))
    with ding('konfety', von=(3.5, -5.6), frei=True):
        dreh('glas_blau', [(0.05, 0), (0.09, 0.035), (0.11, 0.07), (0.1, 0.07), (0.075, 0.03), (0, 0.022)], 3.52, y, -6.87, 16)
        for i in range(9):
            a = i * 2.4
            kugel(('h_rot', 'h_blau', 'messing')[i % 3], 0.024, 3.52 + 0.045 * math.sin(a) * (i % 3) / 2, y + 0.045 + (i % 3) * 0.012, -6.87 + 0.045 * math.cos(a), seg=8, ringe=5)


def saeulen():
    for x in (1.6, 6.85):
        z = -6.0
        with ding('kolonna', frei=False):
            zylinder('go_stein', 0.17, H - 0.3, x, 0.14, z, 20)
        with ding('kolonna', frei=False, plus=0.0):
            zylinder('go_stein', 0.23, 0.14, x, 0.0, z, 20, fase=0.02)
            zylinder('messing', 0.19, 0.05, x, H - 0.17, z, 20); zylinder('go_stein', 0.25, 0.12, x, H - 0.12, z, 20, fase=0.02)


def aufzug():
    x1, x2, z = 8.0, 9.6, -9.0
    von = (8.8, -6.6)
    with ding('lift', von=von, frei=True):
        kiste('go_stahl', x1 - 0.12, 0, z, x1, 2.5, z + 0.09, r=0.01); kiste('go_stahl', x2, 0, z, x2 + 0.12, 2.5, z + 0.09, r=0.01)
        kiste('go_stahl', x1 - 0.12, 2.5, z, x2 + 0.12, 2.62, z + 0.09, r=0.01)
    for a, b in ((x1, 8.797), (8.803, x2)):
        with ding('lift', von=von, frei=True, plus=0.002):
            kiste('go_stahl', a, 0.004, z + 0.004, b, 2.497, z + 0.035, r=0.004)
            kiste('messing', a + 0.14, 0.3, z + 0.034, b - 0.14, 2.2, z + 0.039, r=0.001)
            kiste('go_stahl', a + 0.17, 0.33, z + 0.038, b - 0.17, 2.17, z + 0.043, r=0.001)
    with ding('lift', von=von, frei=True):
        kiste('messing', 8.55, 2.66, z, 9.05, 2.9, z + 0.04, r=0.006)
        bild('anzeige', (8.58, 2.68, z + 0.042), (9.02, 2.68, z + 0.042), (9.02, 2.88, z + 0.042), (8.58, 2.88, z + 0.042))
    with ding('lift', von=von, frei=True):
        kiste('go_holz', 8.34, 2.97, z, 9.26, 3.31, z + 0.025, r=0.006)
        bild('s_lift', (8.37, 2.985, z + 0.027), (9.23, 2.985, z + 0.027), (9.23, 3.295, z + 0.027), (8.37, 3.295, z + 0.027))
    with ding('knopka', von=von, frei=True):
        kiste('messing', 9.78, 1.0, z, 9.96, 1.34, z + 0.025, r=0.006)
        for y in (1.1, 1.23):
            rohr('go_stahl', [(9.87, y, z + 0.024), (9.87, y, z + 0.045)], 0.035, seg=14)
            rohr('h_schirm_an', [(9.87, y, z + 0.045), (9.87, y, z + 0.049)], 0.018, seg=10)


def kammer():
    """Tür zur Gepäckaufbewahrung links neben der Rezeption."""
    x1, x2, z = 0.3, 1.3, -9.0
    von = (1.2, -7.0)
    with ding('kamera_hraneniya', von=von, frei=True):
        kiste('go_holz', x1 - 0.08, 0, z, x1, 2.33, z + 0.035, r=0.006); kiste('go_holz', x2, 0, z, x2 + 0.08, 2.33, z + 0.035, r=0.006)
        kiste('go_holz', x1, 2.25, z, x2, 2.33, z + 0.035, r=0.006)
    with ding('kamera_hraneniya', von=von, frei=True, plus=0.002):
        kiste('go_blau', x1 + 0.002, 0.005, z + 0.004, x2 - 0.002, 2.248, z + 0.022, r=0.002)
        for y1, y2 in ((0.2, 0.95), (1.2, 2.05)):
            kiste('go_sockel', x1 + 0.13, y1, z + 0.021, x2 - 0.13, y2, z + 0.032, r=0.006)
        kugel('messing', 0.035, x2 - 0.09, 1.08, z + 0.06, seg=10, ringe=7)
    with ding('kamera_hraneniya', von=von, frei=True):
        kiste('go_holz', 0.2, 2.42, z, 1.4, 2.7, z + 0.02, r=0.006)
        bild('s_kamera', (0.23, 2.45, z + 0.022), (1.37, 2.45, z + 0.022), (1.37, 2.67, z + 0.022), (0.23, 2.67, z + 0.022))


def teetisch():
    """Willkommenstee: Samowar und Tassen rechts von der Rezeption."""
    x1, x2, z1, z2, y = 6.55, 7.65, -8.9, -8.35, 0.78
    von = (7.1, -7.0)
    with ding('stolik', von=von):
        kiste('go_holz', x1, y - 0.04, z1, x2, y, z2, r=0.01)
    with ding('stolik', von=von):
        for x in (x1 + 0.05, x2 - 0.09):
            for z in (z1 + 0.05, z2 - 0.09):
                kiste('go_holz', x, 0, z, x + 0.04, y - 0.035, z + 0.04, r=0.004)
    with ding('samovar', von=von, frei=True):
        dreh('messing', [(0.07, 0), (0.08, 0.02), (0.045, 0.06), (0.11, 0.12), (0.14, 0.2), (0.13, 0.3), (0.08, 0.36), (0.09, 0.38), (0.04, 0.42), (0.035, 0.46), (0, 0.47)], 6.9, y, -8.62, 20)
        for s in (-1, 1):
            rohr('messing', [(6.9 + s * 0.13, y + 0.27, -8.62), (6.9 + s * 0.2, y + 0.27, -8.62), (6.9 + s * 0.2, y + 0.19, -8.62), (6.9 + s * 0.13, y + 0.18, -8.62)], 0.012, seg=6, rund=0.03)
        rohr('messing', [(6.9, y + 0.17, -8.5), (6.9, y + 0.16, -8.42), (6.9, y + 0.12, -8.42)], 0.012, seg=6, rund=0.02)
    for x, z in ((7.2, -8.5), (7.36, -8.62), (7.5, -8.46)):
        with ding('chashka', von=von, frei=True):
            zylinder('weiss', 0.06, 0.008, x, y, z, 16)
            dreh('weiss', [(0.025, 0), (0.038, 0.06), (0.034, 0.06), (0.024, 0.012), (0, 0.012)], x, y + 0.008, z, 12)
            rohr('weiss', [(x + 0.036, y + 0.055, z), (x + 0.062, y + 0.05, z), (x + 0.034, y + 0.024, z)], 0.006, seg=5, rund=0.02)


def concierge(r):
    von = (8.2, -3.9)
    with ding('stol', von=von):
        kiste('go_holz', 9.35, 0.74, -4.7, 10.05, 0.8, -3.1, r=0.012)
    with ding('stol', von=von):
        kiste('go_holz', 9.38, 0.0, -4.66, 9.44, 0.738, -3.14, r=0.006)
        for z in (-4.66, -3.2):
            kiste('go_holz', 9.441, 0.0, z, 9.98, 0.738, z + 0.06, r=0.006)
    y = 0.8
    with ding('tablichka', von=von, frei=True):
        kiste('messing', 9.4, y + 0.001, -4.6, 9.46, y + 0.02, -4.08, r=0.003)
        kiste('go_holz', 9.415, y + 0.02, -4.62, 9.435, y + 0.155, -4.06, r=0.003)
        bild('s_konserzh', (9.413, y + 0.025, -4.6), (9.413, y + 0.025, -4.08), (9.413, y + 0.15, -4.08), (9.413, y + 0.15, -4.6))
    with ding('zhurnal', von=von, frei=True):
        kiste('h_papier', 9.55, y + 0.001, -3.9, 9.85, y + 0.01, -3.5, r=0)
        flach('broschuere', 9.56, -3.89, 9.84, -3.51, y + 0.0115)
    with ding('bilet', von=von, frei=True):
        for i in range(3):
            kiste(('h_papier', 'h_creme', 'weiss')[i], 9.52 + i * 0.05, y + 0.001 + i * 0.003, -3.42 + i * 0.05, 9.72 + i * 0.05, y + 0.004 + i * 0.003, -3.31 + i * 0.05, r=0)
        kiste('h_rot', 9.64, y + 0.01, -3.31, 9.8, y + 0.012, -3.27, r=0)
    with ding('lampa', von=von, frei=True):
        dreh('messing', [(0.07, 0), (0.07, 0.015), (0.015, 0.04), (0.012, 0.3)], 9.85, y, -4.45, 14)
        dreh('h_schirm', [(0.13, 0.26), (0.08, 0.42), (0.075, 0.42), (0.125, 0.262)], 9.85, y, -4.45, 20, offen=True)
    w.flaechenlicht(9.85, y + 0.27, -4.45, 0.14, 0.14, (0, -1, 0), 8, (1.0, 0.82, 0.58))
    with ding('afisha', frei=True):
        r.q('messing', 'O', -5.45, -4.55, 1.15, 2.05, -0.004, 0.022, r=0.004)
        bild('afisha', (10.976, 1.18, -5.32), (10.976, 1.18, -4.68), (10.976, 2.03, -4.68), (10.976, 2.03, -5.32))
    # Stadtplan an der Wand und Ständer mit Prospekten
    with ding('plan', von=(9.4, -2.2), frei=True):
        r.q('go_holz', 'O', -2.95, -1.45, 1.02, 2.2, -0.004, 0.025, r=0.006)
        bild('plan', (10.973, 1.07, -2.9), (10.973, 1.07, -1.5), (10.973, 2.15, -1.5), (10.973, 2.15, -2.9))
    with ding('broshyura', von=(9.3, -1.0), frei=False):
        kiste('go_stahl', 10.6, 0, -1.22, 10.9, 0.03, -0.72, r=0.006)
        rohr('go_stahl', [(10.82, 0.02, -0.97), (10.82, 1.25, -0.97)], 0.018, seg=8)
    for k in range(3):
        with ding('broshyura', von=(9.3, -1.0), frei=True):
            yy = 0.62 + k * 0.26
            kiste('go_stahl', 10.68, yy, -1.2, 10.76, yy + 0.025, -0.74, r=0.003)
            for i in range(2):
                z = -1.17 + i * 0.22
                kiste('h_papier', 10.72, yy + 0.026, z, 10.735, yy + 0.22, z + 0.17, r=0)
                bild('broschuere', (10.7185, yy + 0.028, z + 0.004), (10.7185, yy + 0.028, z + 0.166), (10.7185, yy + 0.218, z + 0.166), (10.7185, yy + 0.218, z + 0.004))


def uhren(r):
    for i, (stadt, z) in enumerate((('moskva', -6.7), ('berlin', -6.05), ('london', -5.4), ('tokio', -4.75))):
        x = 11.0
        with ding('chasy', von=(9.0, -5.8), frei=True):
            r.q('messing', 'O', z - 0.25, z + 0.25, 2.5, 3.0, -0.004, 0.035, r=0.02, seg=2)
            bild('uhr_' + stadt, (x - 0.037, 2.53, z - 0.22), (x - 0.037, 2.53, z + 0.22), (x - 0.037, 2.97, z + 0.22), (x - 0.037, 2.97, z - 0.22))
        with ding('chasy', von=(9.0, -5.8), frei=True):
            bild('s_' + stadt, (x - 0.006, 2.33, z - 0.27), (x - 0.006, 2.33, z + 0.27), (x - 0.006, 2.45, z + 0.27), (x - 0.006, 2.45, z - 0.27))


def sessel(x, z, grad, wort='kreslo', br=0.74, von=None):
    """Sessel oder Sofa; grad = 0 schaut nach Süden."""
    h = br / 2
    with gruppe((x, 0, z), grad):
        with ding(wort, von=von):
            w.polster('go_blau', x - h + 0.14, 0.16, z - 0.24, x + h - 0.14, 0.44, z + 0.36, r=0.06, fein=2)
            for dx in (-h + 0.08, h - 0.12):
                for dz in (-0.34, 0.3):
                    zylinder('go_holz', 0.022, 0.17, x + dx, 0, z + dz, 8)
        for a, b in ((x - h, x - h + 0.16), (x + h - 0.16, x + h)):
            with ding(wort, von=von, frei=True):
                w.polster('go_blau', a, 0.16, z - 0.38, b, 0.62, z + 0.38, r=0.06, fein=2)
        with ding(wort, von=von, frei=True):
            w.polster('go_blau', x - h + 0.14, 0.3, z - 0.4, x + h - 0.14, 0.94, z - 0.2, r=0.08, fein=2)


def sitzecke(r):
    von = (3.0, -3.0)
    sessel(0.62, -2.75, 90, wort='divan', br=1.55, von=von)
    sessel(2.0, -1.35, 180, von=(2.9, -1.6))
    sessel(2.0, -4.3, 0, von=(3.0, -4.2))
    with ding('podushka', von=von, frei=True):
        w.polster('go_samt', 0.42, 0.45, -3.3, 0.62, 0.78, -2.94, r=0.09, fein=2)
    kit.teppich('teppich2', 1.0, -3.95, 3.05, -1.75, wort='kovyor')
    with ding('stolik', von=von):
        zylinder('go_holz', 0.45, 0.04, 1.9, 0.44, -2.8, 28, fase=0.012)
    with ding('stolik', von=von):
        dreh('go_holz', [(0.24, 0), (0.22, 0.03), (0.04, 0.09), (0.045, 0.43)], 1.9, 0, -2.8, 18)
    y = 0.48
    with ding('gazeta', von=von, frei=True):
        kiste('h_papier', 1.56, y + 0.001, -2.82, 1.82, y + 0.012, -2.48, r=0)
        flach('zeitung', 1.565, -2.815, 1.815, -2.485, y + 0.0135)
    with ding('vaza', von=von, frei=True):
        dreh('glas_blau', [(0.05, 0), (0.09, 0.09), (0.05, 0.2), (0.07, 0.27), (0.06, 0.27), (0, 0.04)], 2.1, y, -2.98, 16)
    with ding('tsvety', von=von, frei=True, kasten=False):
        for i in range(7):
            a = i * 2.4
            x2, z2, y2 = 2.1 + 0.1 * math.sin(a), -2.98 + 0.1 * math.cos(a), y + 0.4 + (i % 3) * 0.04
            rohr('h_blatt', [(2.1, y + 0.24, -2.98), (x2, y2, z2)], 0.005, seg=4)
            kugel(('h_rot', 'weiss', 'messing')[i % 3], 0.038, x2, y2, z2, seg=8, ringe=6)
    zone('tsvety', 1.96, 0.82, -3.12, 2.24, 0.99, -2.84, stueck=True)
    with ding('torsher', von=(2.2, -1.2), frei=True):
        dreh('messing', [(0.17, 0), (0.17, 0.025), (0.018, 0.06), (0.015, 1.5)], 0.45, 0, -1.4, 18)
        dreh('h_schirm', [(0.25, 1.4), (0.17, 1.68), (0.16, 1.68), (0.245, 1.402)], 0.45, 0, -1.4, 24, offen=True)
    w.flaechenlicht(0.45, 1.42, -1.4, 0.3, 0.3, (0, -1, 0), 10, (1.0, 0.82, 0.58))
    topfpflanze(0.55, 0, -0.55, hoch=1.5, wort='palma', art='baum', r=0.24)
    topfpflanze(0.5, 0, -4.55, hoch=0.55, wort='rastenie', art='hoch', r=0.14)


def eingang(r):
    with ding('kovrik', frei=True):
        kiste('go_leder', 4.9, 0.001, -0.62, 6.1, 0.016, -0.1, r=0.004)
    x, z = 4.35, -0.32
    von = (4.2, -1.6)
    with ding('podstavka', von=von):
        for yy in (0.02, 0.55):
            for i in range(12):
                rohr('messing', [(x + 0.17 * math.sin(i * 0.524), yy, z + 0.17 * math.cos(i * 0.524)), (x + 0.17 * math.sin((i + 1) * 0.524), yy, z + 0.17 * math.cos((i + 1) * 0.524))], 0.014, seg=5)
        for i in range(4):
            a = i * 1.57 + 0.78
            rohr('messing', [(x + 0.17 * math.sin(a), 0, z + 0.17 * math.cos(a)), (x + 0.17 * math.sin(a), 0.55, z + 0.17 * math.cos(a))], 0.012, seg=5)
    for i, (dx, mat) in enumerate(((-0.06, 'h_rot'), (0.08, 'dunkel'))):
        with ding('zontik', von=von, frei=True):
            zz = z + (i - 0.5) * 0.08
            dreh(mat, [(0.008, 0), (0.05, 0.3), (0.045, 0.62), (0.012, 0.72)], x + dx, 0.06, zz, 12)
            rohr('go_holz', [(x + dx, 0.76, zz), (x + dx, 0.93, zz), (x + dx + 0.07, 0.93, zz), (x + dx + 0.07, 0.87, zz)], 0.014, seg=6, rund=0.04)
    with ding('urna'):
        dreh('go_stahl', [(0.15, 0), (0.17, 0.5), (0.19, 0.52), (0.15, 0.54), (0.14, 0.44)], 6.6, 0, -0.35, 18)
    with ding('ognetushitel', frei=True):
        zylinder('h_rot', 0.085, 0.44, 10.87, 0.12, -0.3, 16, fase=0.03); zylinder('dunkel', 0.025, 0.06, 10.87, 0.56, -0.3, 10)
        rohr('dunkel', [(10.87, 0.6, -0.3), (10.82, 0.62, -0.38), (10.8, 0.4, -0.4)], 0.012, seg=6, rund=0.05)


def koffer(x, y, z, b, h, t, mat, grad=0):
    with gruppe((x, y, z), grad):
        with ding('chemodan', frei=True):
            kiste(mat, x - b / 2, y, z - t / 2, x + b / 2, y + h, z + t / 2, r=0.05, seg=2)
            for dx in (-b * 0.28, b * 0.28):
                kiste('dunkel', x + dx - 0.018, y + h * 0.04, z - t / 2 - 0.006, x + dx + 0.018, y + h * 0.96, z + t / 2 + 0.006, r=0.004)
            rohr('dunkel', [(x - 0.08, y + h - 0.01, z), (x - 0.07, y + h + 0.06, z), (x + 0.07, y + h + 0.06, z), (x + 0.08, y + h - 0.01, z)], 0.013, seg=6, rund=0.03)


def wagen():
    """Gepäckwagen mit Messingbogen; dazu der Koffer eines Gasts vor der Rezeption."""
    x1, x2, z1, z2 = 7.15, 8.35, -2.45, -1.75
    von = (6.4, -2.6)
    with ding('telezhka', von=von):
        kiste('go_samt', x1, 0.2, z1, x2, 0.27, z2, r=0.02)
        kiste('messing', x1 - 0.02, 0.17, z1 - 0.02, x2 + 0.02, 0.2, z2 + 0.02, r=0.006)
    for x in (x1 + 0.1, x2 - 0.1):
        for z in (z1 + 0.1, z2 - 0.1):
            with ding('telezhka', von=von, frei=True):
                rohr('dunkel', [(x, 0.075, z - 0.035), (x, 0.075, z + 0.035)], 0.075, seg=14)
                rohr('messing', [(x, 0.075, z), (x, 0.18, z)], 0.016, seg=6)
    for x in (x1 + 0.03, x2 - 0.03):
        with ding('telezhka', von=von, frei=True):
            zm = (z1 + z2) / 2
            for zz in (z1 + 0.04, z2 - 0.04):
                rohr('messing', [(x, 0.27, zz), (x, 1.5, zz)], 0.022, seg=8)
            for zz in (z1 + 0.04, z2 - 0.04):
                for k in range(3):
                    a0, a1 = k / 3, (k + 1) / 3
                    rohr('messing', [(x, 1.5 + 0.28 * a0, zz + (zm - zz) * a0), (x, 1.5 + 0.28 * a1, zz + (zm - zz) * a1)], 0.022, seg=8)
    with ding('telezhka', von=von, frei=True):
        rohr('messing', [(x1 + 0.03, 1.775, -2.1), (x2 - 0.03, 1.775, -2.1)], 0.02, seg=8)
    koffer(7.55, 0.27, -2.1, 0.62, 0.42, 0.34, 'go_leder', 0)
    koffer(7.55, 0.69, -2.1, 0.46, 0.28, 0.28, 'h_blau', 6)
    with ding('sumka', von=von, frei=True):
        w.polster('go_samt', 7.95, 0.27, -2.32, 8.24, 0.55, -1.9, r=0.1, fein=2)
        rohr('dunkel', [(8.02, 0.52, -2.2), (8.05, 0.66, -2.11), (8.14, 0.66, -2.11), (8.17, 0.52, -2.2)], 0.012, seg=6, rund=0.06)
    koffer(2.75, 0.0, -5.9, 0.52, 0.66, 0.26, 'h_rot', -8)
    with ding('ryukzak', frei=True):
        w.polster('h_gruen', 3.25, 0.0, -6.05, 3.6, 0.5, -5.82, r=0.11, fein=2)
        w.polster('h_gruen', 3.3, 0.06, -5.83, 3.55, 0.28, -5.75, r=0.04, fein=2)
        rohr('dunkel', [(3.34, 0.47, -5.94), (3.38, 0.57, -5.94), (3.48, 0.57, -5.94), (3.52, 0.47, -5.94)], 0.012, seg=6, rund=0.05)


def bilder(r):
    r.bild('sova', 'W', -4.32, 1.95, 0.72, 0.92, wort='sova', rahmen='messing', rand=0.05)
    r.bild('winter', 'S', 2.3, 1.85, 1.55, 1.02, wort='kartina', rahmen='messing', rand=0.05)
