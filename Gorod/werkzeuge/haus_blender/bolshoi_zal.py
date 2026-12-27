"""Bolschoi-Theater, Zuschauerraum (Modul bolshoi_zal), 15 × 13 m, 7,5 m hoch: Rot und Gold, Parkett mit acht Reihen, zwei Ränge
mit Logen, Zarenloge über der Tür, Kronleuchter unter dem gemalten Deckenbild, Orchestergraben und im Norden das Bühnenportal.
Die Bühne selbst (Vorhang und Aufführung) zeichnet die App auf eine Fläche im Portal (module/bolshoi_zal/raum3d.js)."""
import math

import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, gruppe, kiste, kugel, material, rohr, schlauch, tafel, zone, zylinder

AUGEN = [(0.3, -11.0, 14.7, -0.3)]
RASTER = 0.75
MITTEL = 0.68
WELT = (0.09, 0.065, 0.05)
FLAECHEN = kit.flaechen_json
B, T, H = 15.0, 13.0, 7.5
MITTE = 7.5
BUEHNE = 1.3                                    # Höhe des Bühnenbodens
PX1, PX2, PY = 3.5, 11.5, BUEHNE + 4.5          # Bühnenöffnung 8 × 4,5 m
REIHEN = [-9.9 + i * 0.95 for i in range(8)]     # Sitzmitte je Reihe, Reihe 1 vorn
BLOECKE = [(2.0, 8), (8.55, 8)]                  # linker Rand, Plätze
PLATZ = 0.56


def flach(feld, x1, z1, x2, z2, y, mat='w_bilder'):
    bild(feld, (x1, y, z2), (x2, y, z2), (x2, y, z1), (x1, y, z1), mat=mat)


def bau():
    stoffe.alles(); tafel('bolshoi_zal')
    m = material
    m('bz_wand', '#8a2229', 'gewebe', 0.35, glanz=0.08, rau=0.7)
    m('bz_creme', '#efe2c4', 'korn', 0.6, glanz=0.2, rau=0.55)
    m('bz_gold', '#d7a646', metall=True, glanz=0.75, rau=0.32)
    m('bz_samt', '#a0141f', 'gewebe', 0.08, glanz=0.1, rau=0.6)
    m('bz_samt_dunkel', '#5e0b13', 'gewebe', 0.1)
    m('bz_parkett', '#8a5a36', 'parkett', 1.3, glanz=0.55, rau=0.3, laengs=False)
    m('bz_buehne', '#a97b50', 'bretter', 1.2, glanz=0.35, rau=0.45, laengs=False)
    m('bz_holz', '#4a2a18', 'holz', 0.8, glanz=0.45, rau=0.35)
    m('bz_dunkel', '#141013', glanz=0.2, rau=0.6)
    m('bz_licht', '#ffd9a0', leuchtet=2.4)
    m('bz_kristall', '#fff3d6', leuchtet=1.2)
    r = Raum(B, T, H, waende='bz_wand', boden='bz_parkett', decke='bz_creme', tueren=[('S', 6.85, 8.15, 2.3), ('W', -1.9, -0.9, 2.3), ('O', -1.9, -0.9, 2.3)],
             tuer='h_weissholz', rahmen='bz_gold', leiste='bz_holz', namen={'potolok': 'potolok'})
    for wand, a in (('S', 7.5), ('W', -1.4), ('O', -1.4)):
        with ding('vykhod', frei=True):
            d = 0.035
            p = r.punkt(wand, a, 2.43, d)
            r.q('dunkel', wand, a - 0.2, a + 0.2, 2.39, 2.52, 0.028, 0.032, r=0)
            if wand == 'S':
                bild('s_vykhod', (a + 0.19, 2.395, -0.036), (a - 0.19, 2.395, -0.036), (a - 0.19, 2.515, -0.036), (a + 0.19, 2.515, -0.036))
            else:
                x = 0.036 if wand == 'W' else B - 0.036
                s = 1 if wand == 'W' else -1
                bild('s_vykhod', (x, 2.395, a + s * 0.19), (x, 2.395, a - s * 0.19), (x, 2.515, a - s * 0.19), (x, 2.515, a + s * 0.19))
    portal()
    graben()
    parkett()
    raenge(r)
    zarenloge()
    leuchter()
    decke()
    kit.teppich('boden_gang', 6.75, -10.4, 8.25, -0.9, wort='kovyor')
    with ding('ognetushitel', frei=True):
        zylinder('h_rot', 0.075, 0.42, 14.86, 0.35, -2.7, 14, fase=0.02); zylinder('dunkel', 0.025, 0.08, 14.86, 0.77, -2.7, 8)
        rohr('dunkel', [(14.86, 0.83, -2.7), (14.78, 0.82, -2.7), (14.77, 0.55, -2.62)], 0.012, seg=6)
    # Licht: weiches Gold vom Leuchter, Rampenlicht, Aufhellung unter den Rängen
    w.flaechenlicht(MITTE, 5.3, -6.6, 3.2, 3.2, (0, -1, 0), 230, (1.0, 0.86, 0.62))
    w.flaechenlicht(MITTE, 6.0, -6.6, 2.4, 2.4, (0, 1, 0), 60, (1.0, 0.86, 0.62))
    w.flaechenlicht(MITTE, 6.6, -10.0, 8.0, 1.5, (0, -0.6, -1), 90, (1.0, 0.92, 0.78))
    w.flaechenlicht(MITTE, 6.9, -2.6, 10.0, 2.0, (0, -1, 0), 70, (1.0, 0.92, 0.8))
    for x in (0.65, B - 0.65):
        for z in (-9.0, -5.5, -2.0):
            w.flaechenlicht(x, 2.45, z, 0.6, 1.4, (0, -1, 0), 12, (1.0, 0.82, 0.55))
            w.flaechenlicht(x, 4.45, z, 0.6, 1.4, (0, -1, 0), 8, (1.0, 0.82, 0.55))


def portal():
    zn = -13.0
    # Bühnenboden mit Vorbühne und Front
    with ding('stsena', von=(MITTE, -10.45), frei=True):
        kiste('bz_buehne', 3.0, BUEHNE - 0.06, zn, 12.0, BUEHNE, -12.2, r=0.01)
    with ding('stsena', von=(MITTE, -10.45), frei=True):
        kiste('bz_holz', 3.0, 0.0, zn, 12.0, BUEHNE - 0.062, -12.25, r=0.006)
    for i in range(13):
        x = 3.6 + i * 0.65
        with ding('rampa', von=(MITTE, -10.45), frei=True, plus=0.01):
            zylinder('bz_dunkel', 0.07, 0.06, x, BUEHNE + 0.001, -12.3, 10)
            kugel('bz_licht', 0.035, x, BUEHNE + 0.075, -12.3, seg=8, ringe=5)
    # dunkles Feld hinter der Aufführung
    with ding('zanaves', von=(MITTE, -10.45), frei=True, plus=0.0):
        kiste('bz_samt_dunkel', PX1, BUEHNE, -12.99, PX2, PY, -12.97, r=0)
    # seitliche Schals und Lambrequin vor der Aufführung
    for a, b_ in ((PX1 - 0.04, PX1 + 0.34), (PX2 - 0.34, PX2 + 0.04)):
        with ding('zanaves', von=(MITTE, -10.45), frei=True):
            w.vorhang('bz_samt', a, b_, BUEHNE + 0.02, PY, -12.78, tiefe=0.07, falten=3, gerafft=0.0)
    with ding('lambreken', von=(MITTE, -10.45), frei=True):
        for i in range(8):
            a = PX1 + i * 1.0
            kiste('bz_samt', a + 0.01, PY - 0.22, -12.72, a + 0.99, PY + 0.04, -12.68, r=0.05, seg=2)
            zylinder('bz_samt_dunkel', 0.28, 0.02, a + 0.5, PY - 0.24, -12.70, 14)
    for i in range(9):
        with ding('kist', von=(MITTE, -10.45), frei=True, plus=0.02):
            x = PX1 + i * 1.0
            x = min(max(x, PX1 + 0.08), PX2 - 0.08)
            kugel('bz_gold', 0.05, x, PY - 0.26, -12.64, seg=8, ringe=6)
            dreh('bz_gold', [(0.055, 0), (0.02, 0.13)], x, PY - 0.43, -12.64, 8)
    # Goldrahmen und Wappen
    with ding('portal', von=(MITTE, -10.45), frei=True):
        kiste('bz_gold', PX1 - 0.2, BUEHNE, zn, PX1 - 0.05, PY + 0.2, -12.7, r=0.02)
    with ding('portal', von=(MITTE, -10.45), frei=True):
        kiste('bz_gold', PX2 + 0.05, BUEHNE, zn, PX2 + 0.2, PY + 0.2, -12.7, r=0.02)
    with ding('portal', von=(MITTE, -10.45), frei=True):
        kiste('bz_gold', PX1 - 0.048, PY + 0.05, zn, PX2 + 0.048, PY + 0.2, -12.72, r=0.02)
    with ding('gerb', von=(MITTE, -10.0), frei=True):
        kiste('bz_gold', MITTE - 0.62, 6.02, zn, MITTE + 0.62, 6.74, -12.9, r=0.04)
        bild('wappen', (MITTE - 0.56, 6.05, -12.898), (MITTE + 0.56, 6.05, -12.898), (MITTE + 0.56, 6.71, -12.898), (MITTE - 0.56, 6.71, -12.898))
    with ding('vyveska', von=(MITTE, -10.0), frei=True):
        kiste('bz_gold', MITTE - 1.9, 6.86, zn, MITTE + 1.9, 7.36, -12.93, r=0.02)
        bild('s_bolshoi', (MITTE - 1.84, 6.89, -12.928), (MITTE + 1.84, 6.89, -12.928), (MITTE + 1.84, 7.33, -12.928), (MITTE - 1.84, 7.33, -12.928))
    # Säulen links und rechts
    for x in (2.45, 12.55):
        with ding('kolonna', von=(x, -10.45), frei=False, kasten=True):
            kiste('bz_gold', x - 0.34, 0, -13.0, x + 0.34, 0.5, -12.4, r=0.03)
        with ding('kolonna', von=(x, -10.45)):
            zylinder('bz_creme', 0.24, 5.4, x, 0.5, -12.7, 16)
        with ding('kolonna', von=(x, -10.45), frei=True):
            dreh('bz_gold', [(0.25, 0), (0.3, 0.12), (0.26, 0.2), (0.38, 0.42), (0.38, 0.5)], x, 5.9, -12.7, 16)
    with ding('buket', von=(4.6, -10.45), frei=True):
        for i in range(7):
            a = i * 0.9
            kugel('h_rot' if i % 3 else 'bz_creme', 0.075, 4.55 + math.sin(a) * 0.12, BUEHNE + 0.2 + (i % 2) * 0.05, -12.45 + math.cos(a) * 0.07, seg=8, ringe=5)
        dreh('h_papier', [(0.035, 0), (0.14, 0.2)], 4.55, BUEHNE + 0.001, -12.45, 10)


def graben():
    """Brüstung zum Parkett, dahinter Pulte und Instrumente."""
    zone('orkestr', 2.9, 0.0, -12.2, 12.1, 0.015, -11.1)
    for i, (a, b_) in enumerate(((2.9, 6.4), (6.4, 8.6), (8.6, 12.1))):
        with ding('barier', von=((a + b_) / 2, -10.45)):
            kiste('bz_holz', a + 0.002, 0.0, -11.05, b_ - 0.002, 0.88, -10.95, r=0.006)
            kiste('bz_samt', a + 0.002, 0.882, -11.08, b_ - 0.002, 0.95, -10.92, r=0.025, seg=2)
    with ding('vyveska', frei=True):
        bild('s_orkestr', (3.3, 0.45, -10.945), (4.1, 0.45, -10.945), (4.1, 0.69, -10.945), (3.3, 0.69, -10.945))
    for x, z in ((5.2, -11.45), (6.3, -11.35), (8.7, -11.35), (9.8, -11.45)):
        with ding('pyupitr', von=(x, -10.45), frei=True):
            rohr('bz_dunkel', [(x, 0, z - 0.1), (x, 1.02, z - 0.1)], 0.014, seg=6)
            kiste('bz_dunkel', x - 0.24, 1.02, z - 0.14, x + 0.24, 1.3, z - 0.11, r=0.006)
        with ding('noty', von=(x, -10.45), frei=True):
            bild('noten', (x - 0.2, 1.05, z - 0.108), (x + 0.2, 1.05, z - 0.108), (x + 0.2, 1.29, z - 0.108), (x - 0.2, 1.29, z - 0.108))
        with ding('lampa', von=(x, -10.45), frei=True):
            rohr('bz_gold', [(x - 0.16, 1.34, z - 0.07), (x + 0.16, 1.34, z - 0.07)], 0.028, seg=8)
            kiste('bz_licht', x - 0.14, 1.3, z - 0.085, x + 0.14, 1.318, z - 0.055, r=0)
    with ding('palochka', von=(MITTE, -10.45), frei=True):
        rohr('weiss', [(7.95, 1.1, -11.2), (8.3, 1.16, -11.2)], 0.012, seg=6)
    with ding('pult', von=(MITTE, -10.45), frei=True):
        rohr('bz_dunkel', [(8.12, 0, -11.2), (8.12, 1.08, -11.2)], 0.018, seg=8)
        kiste('bz_holz', 7.92, 1.06, -11.28, 8.34, 1.085, -11.12, r=0.004)
    # Geige und Cello: flache Körper aus zwei Scheiben, Hals mit Schnecke
    for wort, x, z, s, fuss in (('skripka', 4.35, -11.35, 0.85, 0.62), ('violonchel', 10.75, -11.4, 1.45, 0.06), ('kontrabas', 11.65, -11.5, 1.95, 0.05)):
        with ding(wort, von=(x, -10.45), frei=True):
            for dy, rad in ((0.14, 0.15), (0.34, 0.115)):
                k = kugel('h_eiche' if wort == 'skripka' else 'h_holz', rad * s, x, fuss + dy * s, z, sy=1.0, seg=16, ringe=8)
                k.data.transform(__import__('mathutils').Matrix.Translation(w.P(0, 0, z) - w.P(0, 0, 0)) @ __import__('mathutils').Matrix.Scale(0.35, 4, w.P(0, 0, 1)) @ __import__('mathutils').Matrix.Translation(w.P(0, 0, 0) - w.P(0, 0, z)))
            kiste('bz_dunkel', x - 0.018 * s, fuss + 0.2 * s, z + 0.045 * s, x + 0.018 * s, fuss + 0.68 * s, z + 0.066 * s, r=0.004)
            kugel('h_holz_dunkel', 0.035 * s, x, fuss + 0.71 * s, z + 0.05 * s, seg=8, ringe=6)
            if fuss > 0.1:
                kiste('bz_holz', x - 0.15, fuss - 0.08, z - 0.12, x + 0.15, fuss - 0.02, z + 0.12, r=0.01)
                rohr('bz_dunkel', [(x, 0, z), (x, fuss - 0.07, z)], 0.02, seg=8)
    with ding('smychok', von=(4.6, -10.45), frei=True):
        rohr('h_holz_dunkel', [(4.6, 0.64, -11.28), (4.74, 1.2, -11.28)], 0.012, seg=6)
    with ding('arfa', von=(3.45, -10.45), frei=True):
        rohr('bz_gold', [(3.2, 0.05, -11.45), (3.2, 1.85, -11.45)], 0.045, seg=10)
        rohr('bz_gold', [(3.2, 1.85, -11.45), (3.45, 1.98, -11.45), (3.7, 1.72, -11.45), (3.9, 1.75, -11.45)], 0.035, seg=8, rund=0.12)
        rohr('bz_gold', [(3.2, 0.12, -11.45), (3.9, 1.73, -11.45)], 0.045, seg=10)
        for i in range(7):
            xx = 3.29 + i * 0.075
            rohr('weiss', [(xx, 0.12 + (xx - 3.2) * 2.3, -11.45), (xx, 1.83 - abs(xx - 3.5) * 0.12, -11.45)], 0.0035, seg=4)
    for x, rad in ((9.25, 0.27), (9.85, 0.22)):
        with ding('baraban', von=(x, -10.45), frei=True):
            dreh('h_leder' if False else 'bz_gold', [(0.05, 0), (rad * 0.75, 0.08), (rad, 0.28), (rad, 0.3)], x, 0.72, -11.9, 18)
            zylinder('h_papier', rad * 0.97, 0.012, x, 1.021, -11.9, 18)
            for a in range(3):
                an = a * 2.09
                rohr('bz_dunkel', [(x + math.sin(an) * rad * 0.6, 0, -11.9 + math.cos(an) * rad * 0.6), (x + math.sin(an) * rad * 0.4, 0.74, -11.9 + math.cos(an) * rad * 0.4)], 0.014, seg=5)
    with ding('truba', von=(5.75, -10.45), frei=True):
        rohr('bz_gold', [(5.55, 1.02, -11.9), (6.05, 1.02, -11.9), (6.05, 0.92, -11.9), (5.68, 0.92, -11.9), (5.68, 1.02, -11.9)], 0.018, seg=8, rund=0.04)
        schlauch('bz_gold', [(6.04, 1.02, -11.9, 0.02), (6.15, 1.02, -11.9, 0.035), (6.22, 1.02, -11.9, 0.085)], seg=14)
        for i in range(3):
            zylinder('bz_gold', 0.016, 0.07, 5.78 + i * 0.07, 1.02, -11.9, 8)
        rohr('bz_dunkel', [(5.8, 0, -11.9), (5.8, 0.9, -11.9)], 0.015, seg=6)
    for x in (5.0, 7.0):
        kit.stuhl('h_holz_dunkel', x, -11.95, 180, sitz='h_creme', wort='stul')


def sitz(x, z):
    kiste('bz_samt', x - 0.23, 0.4, z - 0.22, x + 0.23, 0.5, z + 0.18, r=0.035)
    kiste('bz_samt', x - 0.235, 0.46, z + 0.16, x + 0.235, 0.98, z + 0.245, r=0.035)
    for dx in (-0.22, 0.19):
        kiste('bz_gold', x + dx, 0.0, z - 0.2, x + dx + 0.03, 0.402, z - 0.17, r=0)
        kiste('bz_gold', x + dx, 0.0, z + 0.17, x + dx + 0.03, 0.462, z + 0.2, r=0)


def parkett():
    for i, z in enumerate(REIHEN):
        for bi, (x0, n) in enumerate(BLOECKE):
            with ding('kreslo', von=(MITTE, z + 0.45), plus=0.0):
                for j in range(n):
                    sitz(x0 + PLATZ * (j + 0.5) - 0.02, z)
            with ding('podlokotnik', von=(MITTE, z + 0.45), frei=True, plus=0.006):
                for j in range(n + 1):
                    x = x0 + PLATZ * j - 0.02
                    kiste('bz_holz', x - 0.027, 0.6, z - 0.14, x + 0.027, 0.64, z + 0.17, r=0.012)
                    kiste('bz_holz', x - 0.012, 0.3, z + 0.02, x + 0.012, 0.605, z + 0.06, r=0)
            for j in range(n):
                x = x0 + PLATZ * (j + 0.5) - 0.02
                with ding('mesto', von=(MITTE, z + 0.45), frei=True, plus=0.004):
                    kiste('bz_gold', x - 0.055, 0.84, z + 0.246, x + 0.055, 0.93, z + 0.252, r=0)
                    bild('r%d' % (j + 1), (x - 0.04, 0.845, z + 0.2535), (x + 0.04, 0.845, z + 0.2535), (x + 0.04, 0.925, z + 0.2535), (x - 0.04, 0.925, z + 0.2535))
        # Reihennummer am Gang: Wange mit Schild, beidseits des Mittelgangs
        for x, s in ((BLOECKE[0][0] + PLATZ * 8 - 0.02 + 0.03, 1), (BLOECKE[1][0] - 0.05, -1)):
            with ding('ryad', von=(MITTE, z + 0.45), frei=True, plus=0.006):
                kiste('bz_holz', x, 0.0, z - 0.2, x + s * 0.05, 0.72, z + 0.24, r=0.012)
                xx = x + s * 0.052
                bild('r%d' % (i + 1), (xx, 0.46, z + s * 0.11), (xx, 0.46, z - s * 0.11), (xx, 0.68, z - s * 0.11), (xx, 0.68, z + s * 0.11))
                kiste('bz_gold', x + s * 0.01, 0.722, z + 0.19, x + s * 0.04, 0.78, z + 0.23, r=0.008)
    # liegengebliebenes Programmheft und Opernglas
    with ding('programmka', von=(MITTE, REIHEN[5] + 0.45), frei=True):
        flach('programm', 5.88, REIHEN[4] - 0.16, 6.1, REIHEN[4] + 0.14, 0.505)
    with ding('binokl', von=(MITTE, REIHEN[6] + 0.3), frei=True):
        z = REIHEN[5]
        for dx in (-0.045, 0.045):
            rohr('bz_dunkel', [(9.37 + dx, 0.545, z - 0.08), (9.37 + dx, 0.545, z + 0.06)], 0.038, seg=12)
            rohr('bz_gold', [(9.37 + dx, 0.545, z - 0.1), (9.37 + dx, 0.545, z - 0.082)], 0.043, seg=12)
        kiste('bz_gold', 9.35, 0.552, z - 0.034, 9.39, 0.589, z + 0.014, r=0)


def bruestung_laengs(x, z1, z2, y, innen):
    """Brüstung entlang z bei x; innen = +1 (Westrang, schaut nach Osten) oder −1."""
    kiste('bz_creme', x - 0.05, y, z1, x + 0.05, y + 0.74, z2, r=0.012)
    kiste('bz_samt', x - 0.085, y + 0.742, z1, x + 0.085, y + 0.83, z2, r=0.03)
    n = max(1, round((z2 - z1) / 1.9))
    for i in range(n):
        a, b_ = z1 + (z2 - z1) * i / n + 0.03, z1 + (z2 - z1) * (i + 1) / n - 0.03
        xx = x + innen * 0.053
        p, q = (b_, a) if innen > 0 else (a, b_)
        bild('bruestung', (xx, y + 0.1, p), (xx, y + 0.1, q), (xx, y + 0.66, q), (xx, y + 0.66, p))


def raenge(r):
    stufen = ((2.55, 'lozha'), (4.6, 'yarus'))
    z1, z2 = -11.9, -2.1
    for y, wort in stufen:
        for x, rand, innen in ((1.1, 0.0, 1), (B - 1.1, B, -1)):
            for k in range(5):
                a, b_ = z1 + (z2 - z1) * k / 5, z1 + (z2 - z1) * (k + 1) / 5
                with ding(wort, von=(x + innen * 2.0, (a + b_) / 2), frei=True, plus=0.002):
                    kiste('bz_creme', min(rand, x), y - 0.12, a + 0.002, max(rand, x), y, b_ - 0.002, r=0.004)
                    bruestung_laengs(x, a + 0.004, b_ - 0.004, y, innen)
                    kiste('bz_gold', x - 0.07, y - 0.16, a + 0.004, x + 0.07, y - 0.122, b_ - 0.004, r=0)
            # Trennwände der Logen, kleine Vorhänge und Wandlampen
            for k in range(6):
                zz = z1 + (z2 - z1) * k / 5
                with ding(wort, von=(x + innen * 2.0, zz), frei=True):
                    kiste('bz_samt_dunkel', min(rand + innen * 0.002, x - innen * 0.12), y + 0.002, zz - 0.03, max(rand + innen * 0.002, x - innen * 0.12), y + 1.45, zz + 0.03, r=0.008)
                if 0 < k < 5:
                    with ding('bra', von=(x + innen * 2.0, zz), frei=True, plus=0.015):
                        kiste('bz_gold', x + innen * 0.058, y + 0.34, zz - 0.04, x + innen * 0.08, y + 0.5, zz + 0.04, r=0.008)
                        rohr('bz_gold', [(x + innen * 0.08, y + 0.4, zz), (x + innen * 0.16, y + 0.42, zz), (x + innen * 0.16, y + 0.5, zz)], 0.012, seg=6)
                        kugel('bz_licht', 0.055, x + innen * 0.16, y + 0.56, zz, seg=10, ringe=6)
            for k in range(5):
                zz = z1 + (z2 - z1) * (k + 0.5) / 5
                with ding('stul', von=(x + innen * 2.0, zz), frei=True):
                    xs = rand + innen * 0.45
                    kiste('bz_samt', xs - 0.2, y + 0.45, zz - 0.2, xs + 0.2, y + 0.52, zz + 0.2, r=0.02)
                    kiste('bz_samt', xs - innen * 0.2, y + 0.52, zz - 0.2, xs - innen * 0.14, y + 1.1, zz + 0.2, r=0.02)
                    kiste('bz_gold', xs - 0.16, y + 0.002, zz - 0.16, xs + 0.16, y + 0.45, zz + 0.16, r=0)
        # hinterer Rang (Südwand), links und rechts der Zarenloge
        for a, b_ in ((0.0, 5.6), (9.4, B)):
            with ding('balkon', von=((a + b_) / 2, -2.6), frei=True, plus=0.002):
                kiste('bz_creme', a + 0.002, y - 0.12, -1.0, b_ - 0.002, y - 0.001, -0.002, r=0.004)
                kiste('bz_creme', a + 0.002, y, -1.05, b_ - 0.002, y + 0.74, -0.95, r=0.012)
                kiste('bz_samt', a + 0.002, y + 0.742, -1.09, b_ - 0.002, y + 0.83, -0.92, r=0.03)
                kiste('bz_gold', a + 0.002, y - 0.16, -1.08, b_ - 0.002, y - 0.122, -0.94, r=0)
                n = 3
                for i in range(n):
                    p, q = a + (b_ - a) * i / n + 0.05, a + (b_ - a) * (i + 1) / n - 0.05
                    bild('bruestung', (q, y + 0.1, -1.053), (p, y + 0.1, -1.053), (p, y + 0.66, -1.053), (q, y + 0.66, -1.053))
    # Gesims ganz oben
    for x in (0.12, B - 0.12):
        for a, b_ in ((-11.9, -7.0), (-7.0, -2.1)):
            with ding('lepnina', frei=True):
                kiste('bz_gold', x - 0.11, 6.62, a + 0.002, x + 0.11, 6.82, b_ - 0.002, r=0.04)
    with ding('lepnina', frei=True):
        kiste('bz_gold', 0.25, 6.62, -0.22, B - 0.25, 6.82, -0.002, r=0.04)


def zarenloge():
    von = (MITTE, -3.3)
    with ding('tsarskaya_lozha', von=von, frei=True):
        kiste('bz_creme', 5.6, 2.43, -1.35, 9.4, 2.549, -0.002, r=0.01)
        kiste('bz_creme', 5.6, 2.55, -1.4, 9.4, 3.3, -1.28, r=0.02)
        kiste('bz_samt', 5.58, 3.302, -1.45, 9.42, 3.4, -1.22, r=0.035)
        for a in (5.68, 6.92, 8.16):
            bild('bruestung', (a + 1.16, 2.62, -1.403), (a, 2.62, -1.403), (a, 3.22, -1.403), (a + 1.16, 3.22, -1.403))
    for a, b_ in ((5.6, 6.35), (8.65, 9.4)):
        with ding('tsarskaya_lozha', von=von, frei=True):
            w.vorhang('bz_samt', a, b_, 3.41, 5.7, -1.2, tiefe=0.08, falten=4, gerafft=0.0)
    with ding('tsarskaya_lozha', von=von, frei=True):
        kiste('bz_gold', 5.55, 5.72, -1.4, 9.45, 5.95, -0.004, r=0.03)
        kiste('bz_samt', 5.65, 5.45, -1.33, 9.35, 5.718, -1.29, r=0.05)
    with ding('korona', von=von, frei=True):
        dreh('bz_gold', [(0.3, 0), (0.32, 0.12), (0.22, 0.14), (0.3, 0.34), (0.14, 0.46), (0.03, 0.48)], MITTE, 5.951, -1.1, 14)
        kugel('bz_gold', 0.07, MITTE, 6.5, -1.1, seg=10, ringe=6)
    with ding('tsarskaya_lozha', von=von, frei=True, plus=0.0):
        kiste('bz_samt_dunkel', 6.36, 2.56, -0.03, 8.64, 5.44, -0.004, r=0)


def leuchter():
    x, z, y = MITTE, -6.6, 5.55
    with ding('lyustra', von=(x, -3.0), frei=True):
        rohr('bz_gold', [(x, H, z), (x, y + 0.2, z)], 0.035, seg=8)
        dreh('bz_gold', [(0.02, 0), (0.22, 0.2), (0.09, 0.45), (0.2, 0.75), (0.05, 1.2)], x, y - 0.1, z, 14)
        for rad, yy, n in ((1.25, y + 0.05, 20), (0.8, y + 0.55, 12), (0.42, y + 1.0, 8)):
            pts = [(x + rad * math.sin(i / 24 * 2 * math.pi), yy, z + rad * math.cos(i / 24 * 2 * math.pi)) for i in range(25)]
            for a in range(0, 24, 4):
                rohr('bz_gold', pts[a:a + 5], 0.025, seg=6)
            for i in range(0, 4):
                a = i * math.pi / 2
                rohr('bz_gold', [(x, yy + 0.3, z), (x + rad * math.sin(a), yy, z + rad * math.cos(a))], 0.014, seg=5)
            for i in range(n):
                a = i / n * 2 * math.pi
                px, pz = x + rad * math.sin(a), z + rad * math.cos(a)
                kugel('bz_licht', 0.055, px, yy + 0.09, pz, seg=8, ringe=5)
                dreh('bz_kristall', [(0.004, 0), (0.038, 0.14), (0.004, 0.2)], px, yy - 0.22, pz, 6)


def decke():
    with ding('plafon', von=(MITTE, -3.0), frei=True, plus=0.0, kasten=True):
        flach_unten = H - 0.012
        bild('plafon', (MITTE - 3.3, flach_unten, -9.9), (MITTE + 3.3, flach_unten, -9.9), (MITTE + 3.3, flach_unten, -3.3), (MITTE - 3.3, flach_unten, -3.3))
