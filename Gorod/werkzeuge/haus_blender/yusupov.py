"""Jussupow-Palais an der Moika, Winter 1916 (Modul yusupov), 11 × 7 × 3,6 m: links der helle Salon (Flügel, Sofa, Fenster zur Moika),
rechts hinter einem Bogen das Kellerzimmer mit Gewölbebogen, Kamin, gedecktem Tisch, Schrank mit Kruzifix und einer Vitrine mit dem Protokoll."""
import math

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, gruppe, kiste, kugel, material, rohr, schlauch, zylinder

AUGEN = [(0.3, -6.7, 10.7, -0.3)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.055, 0.055, 0.065)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
B, T, H = 11.0, 7.0, 3.6
MITTE = 5.5


def bau():
    stoffe.alles(); kit.tafel('yusupov')
    material('yu_salon', '#cfdbd8', 'korn', 0.5, glanz=0.1, rau=0.8)
    material('yu_keller', '#a98a63', 'korn', 0.6, glanz=0.05, rau=0.9)
    material('yu_gold', '#d9ab45', metall=0.8, glanz=0.8, rau=0.3)
    material('yu_ebenholz', '#2b211d', 'holz', 0.5, glanz=0.7, rau=0.22)
    material('yu_kerze', '#fff0b8', leuchtet=2.4)
    r = Raum(B, T, H, waende={'N': 'h_wand', 'S': 'h_wand', 'W': 'yu_salon', 'O': 'yu_keller'}, boden='h_parkett', decke='h_decke',
             tueren=[('S', 2.2, 3.4, 2.5)], fensterlicht=0.0)
    r.schalter('S', 3.7); r.steckdose('S', 4.3)
    haelften(r); trennwand(r); salon(r); keller(r)
    aufhellung(r, 40, (1.0, 0.92, 0.82))
    kit.flaechenlicht(2.6, 3.3, -3.2, 2.4, 2.4, (0, -1, 0), 55, (1.0, 0.95, 0.86))
    kit.flaechenlicht(8.4, 3.0, -3.4, 1.6, 1.6, (0, -1, 0), 34, (1.0, 0.82, 0.58))


def haelften(r):
    """Nord- und Südwand bekommen je Hälfte ihre Farbe; im Salon Goldleisten."""
    for wand, loch in (('N', None), ('S', (2.12, 3.48))):
        for a, b in ((-0.02, MITTE - 0.11), (MITTE + 0.11, B + 0.02)):      # in die Nachbarwände hinein – Spalten werden beim Backen schwarz
            mat = 'yu_salon' if a < MITTE else 'yu_keller'
            stuecke = [(a, loch[0]), (loch[1], b)] if loch and a < MITTE else [(a, b)]
            for u, v in stuecke:
                with ding('stena', frei=True):
                    r.q(mat, wand, u, v, 0.088, H - 0.03, -0.01, 0.008, r=0)
        for x in (0.5, 1.9, 4.9):
            if wand == 'S' and 2.1 < x < 3.5:
                continue
            with ding('stena', frei=True):
                r.q('yu_gold', wand, x, x + 0.04, 0.5, 2.9, 0.008, 0.02, r=0)


def trennwand(r):
    x1, x2 = MITTE - 0.13, MITTE + 0.13
    for z1, z2 in ((-T, -4.5), (-1.8, 0.0)):
        with ding('stena', frei=True):
            kiste('h_wand', x1, 0, z1, x2, H, z2, r=0.01)
    with ding('arka', von=(3.0, -3.2)):
        zm, rz, y0 = -3.15, 1.35, 2.2
        punkte = [(MITTE, y0 + 0.85 * math.sin(a), zm + rz * math.cos(a)) for a in [i / 16 * math.pi for i in range(17)]]
        rohr('yu_gold', punkte, 0.085, seg=10)
        kiste('h_wand', x1, 3.12, -4.5, x2, H, -1.8, r=0)


def salon(r):
    with ding('royal', von=(2.6, -3.4)):
        kiste('yu_ebenholz', 0.45, 0.72, -5.9, 1.95, 0.98, -4.7, r=0.12, seg=3)
        for x, z in ((0.6, -5.75), (1.75, -5.75), (1.15, -4.85)):
            dreh('yu_ebenholz', [(0.05, 0), (0.035, 0.1), (0.075, 0.6), (0.06, 0.73)], x, 0, z, 14)
    with ding('klavishi', von=(2.2, -3.4), frei=True):
        kiste('yu_ebenholz', 0.55, 0.78, -4.71, 1.85, 0.84, -4.48, r=0.006)
        kiste('weiss', 0.6, 0.84, -4.69, 1.8, 0.855, -4.51, r=0)
        for i in range(16):
            if i % 7 not in (2, 6):
                kiste('dunkel', 0.645 + i * 0.072, 0.855, -4.69, 0.675 + i * 0.072, 0.87, -4.6, r=0)
    with ding('grammofon', von=(1.9, -2.0), frei=True):
        x, z = 0.55, -2.55
        kiste('h_holz', x - 0.22, 0.72, z - 0.22, x + 0.22, 0.9, z + 0.22, r=0.015)
        zylinder('dunkel', 0.17, 0.012, x, 0.9, z, 24); zylinder('yu_gold', 0.02, 0.03, x, 0.91, z, 10)
        schlauch('yu_gold', [(x - 0.1, 0.93, z - 0.14, 0.018), (x - 0.04, 1.18, z - 0.1, 0.035), (x + 0.14, 1.3, z + 0.02, 0.1), (x + 0.28, 1.36, z + 0.1, 0.21)], seg=20)
    kit.tisch('h_holz_dunkel', 0.28, -2.85, 0.85, -2.25, y=0.72, wort='stol', von=(1.9, -2.0))
    with ding('divan', von=(3.2, -1.9)):
        w.polster('h_petrol', 0.12, 0.2, -1.75, 0.92, 0.45, -0.35, r=0.06, wulst=0.02)
        w.polster('h_petrol', 0.08, 0.4, -1.75, 0.34, 1.0, -0.35, r=0.07, wulst=0.02)
        for z in (-1.8, -0.42):
            w.polster('h_petrol', 0.12, 0.35, z, 0.9, 0.68, z + 0.14, r=0.06)
        for z in (-1.72, -0.45):
            for x in (0.18, 0.8):
                zylinder('yu_gold', 0.03, 0.2, x, 0, z, 10)
    with ding('podushka', von=(2.6, -1.0), frei=True):
        w.polster('h_rot', 0.34, 0.46, -1.55, 0.54, 0.76, -1.18, r=0.07, wulst=0.03)
    kit.tisch('h_holz_dunkel', 1.35, -1.45, 2.0, -0.75, y=0.55, wort='stolik', von=(2.9, -1.9), rund=True)
    with ding('gazeta', von=(2.6, -1.6), frei=True):
        bild('zeitung', (1.6, 0.553, -0.98), (1.86, 0.553, -0.98), (1.86, 0.553, -1.17), (1.6, 0.553, -1.17))
    for x in (3.55, 4.35):
        kit.stuhl('yu_gold', x, -5.35, ry=0, sitz='h_creme', wort='stul', von=(x, -3.8))
    with ding('okno', von=(3.0, -3.6), frei=True):
        bild('moika', (2.3, 0.85, -6.985), (4.65, 0.85, -6.985), (4.65, 2.75, -6.985), (2.3, 2.75, -6.985))
        for x in (2.27, 3.46, 4.65):
            kiste('h_lack', x - 0.02, 0.83, -6.995, x + 0.02, 2.77, -6.955, r=0.004)
        for y in (0.83, 2.2, 2.77):
            kiste('h_lack', 2.27, y - 0.02, -6.995, 4.67, y + 0.02, -6.955, r=0.004)
    with ding('podokonnik', von=(3.4, -4.6), frei=True):
        kiste('h_lack', 2.2, 0.76, -7.0, 4.75, 0.81, -6.82, r=0.012)
    r.vorhaenge('N', 2.3, 4.65, mat='h_vorhang', y2=3.0, breit=0.45)
    r.bild('alexej', 'N', 1.1, 1.95, 0.6, 0.74, wort='portret', rahmen='yu_gold', rand=0.06)
    r.bild('rasputin', 'W', -3.7, 1.9, 0.7, 0.88, wort='portret', rahmen='yu_gold', rand=0.06)
    r.bild('fuerst', 'S', 1.2, 1.9, 0.66, 0.85, wort='portret', rahmen='yu_gold', rand=0.06)
    with ding('zerkalo', von=(2.0, -1.4), frei=True):
        r.q('yu_gold', 'W', -1.55, -0.55, 1.25, 2.6, 0.0, 0.035, r=0.02)
        r.q('metall' if 'metall' in w.MAT else 'alu', 'W', -1.47, -0.63, 1.33, 2.52, 0.03, 0.042, r=0)
    kit.deckenlampe(2.6, -3.2, H, r=0.42, wort='lyustra', art='kugel', watt=40)
    kit.teppich('perser', 1.5, -4.0, 4.5, -2.0, wort='kovyor', fransen='h_creme')
    kit.topfpflanze(4.95, 0.0, -0.55, hoch=1.1, wort='tsvetok', art='hoch', r=0.14, von=(3.8, -1.6))


def kerze(x, y, z, wort='svecha', rz=None):
    with ding(wort, von=rz, frei=True):
        dreh('yu_gold', [(0.085, 0), (0.078, 0.016), (0.022, 0.035), (0.028, 0.14), (0.055, 0.165), (0, 0.165)], x, y, z, 14)
        zylinder('weiss', 0.028, 0.17, x, y + 0.165, z, 10)
        dreh('yu_kerze', [(0, 0), (0.022, 0.032), (0, 0.095)], x, y + 0.338, z, 8)


def keller(r):
    with ding('arka', von=(8.3, -3.4)):
        for z in (-T + 0.14, -3.6):
            punkte = [(MITTE + 0.3 + (B - MITTE - 0.45) * (0.5 - 0.5 * math.cos(a)), 2.3 + 1.2 * math.sin(a), z) for a in [i / 20 * math.pi for i in range(21)]]
            rohr('yu_keller', punkte, 0.13, seg=10)
    # Kamin an der Ostwand
    with ding('kamin', von=(8.6, -3.0)):
        kiste('h_ziegel', 10.62, 0, -3.95, 10.99, 1.3, -3.6, r=0.01)
        kiste('h_ziegel', 10.62, 0, -2.4, 10.99, 1.3, -2.05, r=0.01)
        kiste('h_ziegel', 10.62, 0.95, -3.6, 10.99, 1.3, -2.4, r=0)
        kiste('h_holz_dunkel', 10.55, 1.3, -4.05, 11.0, 1.4, -1.95, r=0.012)
        kiste('dunkel', 10.9, 0, -3.6, 10.96, 0.95, -2.4, r=0)
    with ding('ogon', von=(8.6, -3.0), frei=True):
        for i, (z, h) in enumerate(((-3.3, 0.34), (-3.0, 0.5), (-2.72, 0.3))):
            dreh('h_glut', [(0.0, 0), (0.1, h * 0.3), (0, h)], 10.74, 0.1, z, 8)
        for z in (-3.25, -2.75):
            rohr('h_rinde', [(10.75, 0.07, z - 0.28), (10.75, 0.1, z + 0.28)], 0.06, seg=8)
    kit.flaechenlicht(10.55, 0.5, -3.0, 0.7, 0.5, (-1, 0.1, 0), 16, (1.0, 0.55, 0.25))
    with ding('chasy', von=(9.0, -3.0), frei=True):
        kiste('yu_gold', 10.68, 1.4, -3.13, 10.86, 1.72, -2.87, r=0.04, seg=2)
        rohr('weiss', [(10.68, 1.6, -3.0), (10.665, 1.6, -3.0)], 0.085, seg=20)
        for dy, dz in ((0.06, 0), (0, 0.045)):
            rohr('dunkel', [(10.655, 1.6, -3.0), (10.655, 1.6 + dy, -3.0 + dz)], 0.006, seg=5)
    for z in (-3.75, -2.25):
        kerze(10.72, 1.4, z, rz=(9.0, z))
    # gedeckter Tisch
    tx, tz = 8.05, -3.5
    kit.tisch('h_holz_dunkel', tx - 0.68, tz - 0.68, tx + 0.68, tz + 0.68, y=0.76, wort='stol', von=(8.0, -1.6), rund=True)
    with ding('skatert', von=(8.0, -1.7), frei=True):
        kiste('h_waesche', tx - 0.36, 0.761, tz - 0.3, tx + 0.48, 0.766, tz + 0.36, r=0)
    y = 0.766
    with ding('samovar', von=(7.9, -1.9), frei=True):
        dreh('yu_gold', [(0.1, 0), (0.09, 0.03), (0.05, 0.06), (0.14, 0.12), (0.16, 0.24), (0.13, 0.36), (0.07, 0.38), (0.075, 0.42), (0.03, 0.44), (0.045, 0.5), (0, 0.5)], tx - 0.14, y, tz - 0.22, 24)
        for s in (-1, 1):
            rohr('yu_gold', [(tx - 0.14 + s * 0.15, y + 0.28, tz - 0.22), (tx - 0.14 + s * 0.23, y + 0.3, tz - 0.22), (tx - 0.14 + s * 0.22, y + 0.19, tz - 0.22), (tx - 0.14 + s * 0.14, y + 0.17, tz - 0.22)], 0.012, seg=6, rund=0.03)
        rohr('yu_gold', [(tx - 0.14, y + 0.14, tz - 0.08), (tx - 0.14, y + 0.14, tz), (tx - 0.14, y + 0.1, tz + 0.02)], 0.012, seg=6, rund=0.02)
    with ding('pirozhnoe', von=(8.2, -2.0), frei=True):
        dreh('porzellan', [(0.05, 0), (0.02, 0.05), (0.02, 0.07), (0.17, 0.085), (0.175, 0.095), (0, 0.085)], tx + 0.3, y, tz + 0.12, 24)
        for i in range(7):
            a = i * 0.898
            px, pz = (tx + 0.3 + 0.1 * math.cos(a), tz + 0.12 + 0.1 * math.sin(a)) if i < 6 else (tx + 0.3, tz + 0.12)
            zylinder('h_karton' if i % 2 else 'h_leder', 0.038, 0.03, px, y + 0.087, pz, 14, fase=0.008)
            kugel('h_rosa' if i % 2 else 'weiss', 0.022, px, y + 0.122, pz, sy=0.7, seg=8, ringe=5)
    with ding('butylka', von=(7.3, -2.0), frei=True):
        dreh('h_blatt_dunkel', [(0.047, 0), (0.05, 0.02), (0.05, 0.19), (0.018, 0.25), (0.015, 0.33), (0.019, 0.34), (0, 0.34)], tx - 0.33, y, tz + 0.2, 18)
        zylinder('h_papier', 0.0515, 0.07, tx - 0.33, y + 0.08, tz + 0.2, 18)
    for dx, dz in ((-0.1, 0.36), (0.12, 0.42)):
        with ding('bokal', von=(tx + dx, -1.7), frei=True):
            dreh('alu', [(0.035, 0), (0.035, 0.005), (0.006, 0.012), (0.006, 0.07), (0.033, 0.1), (0.037, 0.155), (0.034, 0.156), (0.03, 0.1), (0, 0.08)], tx + dx, y, tz + dz, 16)
    with ding('tarelka', von=(8.6, -2.0), frei=True):
        dreh('porzellan', [(0.07, 0), (0.125, 0.02), (0.13, 0.027), (0.08, 0.014), (0, 0.012)], tx + 0.38, y, tz - 0.28, 22)
    for x, z, ry in ((tx - 1.0, tz, -90), (tx + 1.0, tz - 0.1, 90), (tx, tz - 1.0, 0)):
        kit.stuhl('h_holz_dunkel', x, z, ry=ry, sitz='h_rot', wort='stul', von=(8.0, -1.4))
    # Bärenfell
    with ding('shkura', von=(8.6, -2.2), frei=True):
        cx, cz = 9.45, -1.6
        w.polster('h_fell', cx - 0.42, 0.005, cz - 0.55, cx + 0.42, 0.075, cz + 0.45, r=0.035, wulst=0.015)
        for sx in (-1, 1):
            for sz in (-0.45, 0.35):
                schlauch('h_fell', [(cx + sx * 0.3, 0.035, cz + sz, 0.11), (cx + sx * 0.64, 0.03, cz + sz * 1.35, 0.06)], seg=10, flach=0.35)
        kugel('h_fell', 0.19, cx, 0.1, cz + 0.6, sy=0.7, seg=16, ringe=10)
        kugel('h_fell', 0.085, cx, 0.085, cz + 0.79, sy=0.8, seg=10, ringe=6)
        for s in (-1, 1):
            kugel('h_fell', 0.06, cx + s * 0.13, 0.22, cz + 0.55, seg=8, ringe=5)
        kugel('dunkel', 0.028, cx, 0.09, cz + 0.87, seg=8, ringe=5)
    # Schrank mit Kruzifix an der Nordwand
    with ding('shkaf', von=(7.2, -5.0)):
        for x in (6.65, 7.75):
            for z in (-6.9, -6.5):
                zylinder('yu_ebenholz', 0.035, 0.4, x, 0, z, 10)
        kiste('yu_ebenholz', 6.55, 0.4, -6.97, 7.85, 1.45, -6.42, r=0.02)
        for i in range(3):
            x = 6.6 + i * 0.41
            kiste('h_holz_dunkel', x, 0.48, -6.43, x + 0.38, 1.37, -6.41, r=0.008)
            kugel('yu_gold', 0.018, x + 0.19, 0.92, -6.4, seg=8, ringe=5)
    with ding('raspyatie', von=(7.2, -4.8), frei=True):
        zylinder('yu_ebenholz', 0.09, 0.05, 7.2, 1.45, -6.68, 16)
        kiste('alu', 7.175, 1.5, -6.7, 7.225, 2.02, -6.66, r=0.006)
        kiste('alu', 7.06, 1.8, -6.7, 7.34, 1.85, -6.66, r=0.006)
    for x in (6.75, 7.65):
        kerze(x, 1.45, -6.68, rz=(x, -5.0))
    # Kleiderständer mit Pelz, Galosche
    with ding('shuba', von=(6.7, -1.6)):
        x, z = 6.0, -0.55
        rohr('h_holz_dunkel', [(x, 0, z), (x, 1.85, z)], 0.028, seg=8)
        dreh('h_fell', [(0.3, 0.55), (0.24, 0.9), (0.18, 1.35), (0.22, 1.55), (0.12, 1.66), (0, 1.66)], x + 0.04, 0, z - 0.04, 16)
        for s in (-1, 1):
            schlauch('h_fell', [(x + 0.04 + s * 0.18, 1.55, z - 0.04, 0.07), (x + 0.04 + s * 0.34, 0.95, z - 0.04, 0.05)], seg=10)
        kugel('h_leder', 0.12, x, 1.88, z, sy=0.65, seg=12, ringe=8)
    with ding('galosha', von=(7.0, -1.7), frei=True):
        for x, z in ((6.55, -0.78), (6.82, -0.6)):
            schlauch('dunkel', [(x, 0.045, z + 0.11, 0.055), (x, 0.055, z - 0.02, 0.07), (x, 0.038, z - 0.15, 0.045)], seg=12, flach=0.6)
            zylinder('h_rot', 0.045, 0.012, x, 0.07, z + 0.07, 12)
    # Vitrine mit dem Obduktionsblatt
    with ding('vitrina', von=(9.3, -4.6)):
        for x in (9.55, 10.6):
            for z in (-6.3, -5.7):
                kiste('h_holz', x, 0, z, x + 0.05, 0.86, z + 0.05, r=0.004)
        kiste('h_holz', 9.52, 0.84, -6.33, 10.68, 0.92, -5.62, r=0.012)
        kiste('h_gruen', 9.57, 0.92, -6.28, 10.63, 0.928, -5.67, r=0)
        for x in (9.53, 10.65):
            for z in (-6.32, -5.65):
                kiste('yu_gold', x, 0.92, z, x + 0.022, 1.08, z + 0.022, r=0)
        for z in (-6.32, -5.65):
            kiste('yu_gold', 9.53, 1.07, z, 10.67, 1.09, z + 0.022, r=0)
    with ding('protokol', von=(9.6, -4.6), frei=True):
        bild('protokoll', (9.72, 0.931, -5.72), (10.14, 0.931, -5.72), (10.14, 0.931, -6.25), (9.72, 0.931, -6.25))
    with ding('pismo', von=(10.0, -4.6), frei=True):
        kiste('h_papier', 10.23, 0.93, -6.02, 10.55, 0.94, -5.8, r=0)
        zylinder('h_rot', 0.03, 0.008, 10.39, 0.94, -5.91, 12)
    with ding('lestnitsa', von=(8.0, -1.6)):
        for i in range(4):
            kiste('h_eiche', 10.99 - 0.3 * (4 - i), 0.17 * i, -0.95, 10.99 - 0.3 * (3 - i), 0.17 * (i + 1), -0.02, r=0.008)
    kit.deckenlampe(8.1, -3.5, H, r=0.3, wort='lampa', art='schirm', watt=20, farbe=(1.0, 0.8, 0.55))
