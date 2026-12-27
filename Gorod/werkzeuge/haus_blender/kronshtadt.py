"""Kronstadt auf der Insel Kotlin: Ankerplatz mit der Marinekathedrale im Norden, links der Umflutkanal mit der Blauen Brücke und dem Pegel,
rechts der Hafen mit Schiffen, dahinter Meer, Damm, Leuchtturm und Fort (gemalt). Stark verkleinert. Baukasten kirche.py, Fakten: petersburg/quellen.md."""
import math

import eng
import kirche as ki
import kit
import stoffe
import werkstatt as w
from kit import bild, ding, draussen, schlauch, tafel, zone
from werkstatt import dreh, flaeche, kiste, kugel, material, rohr, zylinder

AUGEN = [(0.8, -27.5, 33.6, -0.8), (0.8, -34.5, 11.8, -27.5), (26.2, -34.5, 33.6, -27.5)]
RASTER = 1.8
MITTEL = 0.62
WELT = (0.62, 0.72, 0.9)
GROB = {'kn_pflaster': 0.35, 'kn_wasser': 0.5}
FLAECHEN = lambda: eng.flaechen_json(AUGEN)


def bau():
    stoffe.alles(); tafel('kronshtadt'); draussen(34, 36, 40)
    kit.RAUM['raum'] = [0, 0, -36, 34, 40, 0]
    for n, f, k in (('ocker', '#d6a860', 'ziegel'), ('braun', '#a5603f', 'ziegel'), ('weiss', '#f1ece0', 'korn'), ('granit', '#918a82', 'korn'), ('gelb', '#e6c268', 'korn'), ('putz', '#cfc8b8', 'korn')):
        material('kn_' + n, f, k, 0.95 if k == 'ziegel' else 1.0, glanz=0.06, rau=0.85, laengs=False)
    material('kn_pflaster', '#e4ddd0', 'pflaster', 2.0, laengs=False)
    material('kn_wasser', '#3f6f8c', 'korn', 2.5, glanz=0.9, rau=0.1, laengs=False)
    material('kn_gold', '#eab53f', metall=True, glanz=1.0, rau=0.25)
    material('kn_glas', '#2b3a48', glanz=0.8, rau=0.1)
    material('kn_eisen', '#2f3338', glanz=0.5, rau=0.4)
    material('kn_grau', '#8796a3', 'korn', 0.6, glanz=0.3, rau=0.5)
    material('kn_blau', '#2b5fa8', glanz=0.4, rau=0.35)
    material('kn_rot', '#b23a2c', glanz=0.25, rau=0.45)
    material('kn_holz', '#8a5f38', 'holz', 0.8, glanz=0.2, rau=0.55)
    material('kn_tau', '#c9ab72', 'korn', 0.1, glanz=0.04, rau=1.0)
    material('kn_laub', '#5b8f46', 'korn', 0.25, glanz=0.04, rau=0.95)
    material('kn_dach', '#5e8270', 'korn', 1.4, glanz=0.2, rau=0.5)
    boden(); kanal(); pegel(); kathedrale(); platz(); hafen(); meer()
    for q in ((-9, -0.5, -46, 48, 46, -44), (-9, -0.5, 8, 48, 46, 10), (-10, -0.5, -46, -8, 46, 10), (46, -0.5, -46, 48, 46, 10), (-10, 45, -46, 48, 46, 10)):
        zone('nebo', *q)
    w.sonne((0.30, -0.60, -0.74), 4.0, (1.0, 0.94, 0.82))


def boden():
    """Pflaster links vom Kanal, der Platz bis zur Kaikante und die Brücke; dazwischen Wasser."""
    for x1, x2 in ((-6, 4.0), (8.0, 34.0)):
        with ding('bruschatka', frei=True):
            flaeche('kn_pflaster', x1, -36, x2, 0.6, 0)
    with ding('kanal', frei=True):
        flaeche('kn_wasser', 4.0, -36, 8.0, 0.6, -0.55)
    for x1, x2 in ((3.75, 4.0), (8.0, 8.25)):                                      # Ufermauern
        for z1, z2 in ((-36, -15.2), (-11.8, 0.6)):
            with ding('naberezhnaya', frei=True):
                kiste('kn_granit', x1, -0.6, z1, x2, 0.1, z2, r=0.02)
    for x in (3.9, 8.1):                                                           # Geländer am Kanal
        for z1, z2 in ((-34.0, -15.4), (-11.6, -0.8)):
            with ding('perila', frei=True):
                n = round((z2 - z1) / 1.1)
                for i in range(n + 1):
                    zylinder('kn_eisen', 0.03, 0.95, x, 0.1, z1 + (z2 - z1) * i / n, 6)
                for y in (0.62, 1.05):
                    rohr('kn_eisen', [(x, y, z1), (x, y, z2)], 0.022, seg=6)
    kit.hindernis(3.8, -36, 8.2, -15.0); kit.hindernis(3.8, -12.0, 8.2, 0.6)
    # Die Blaue Brücke
    with ding('most', frei=True):
        kiste('kn_blau', 3.7, -0.22, -15.0, 8.3, 0.014, -12.0, r=0.01)
        ki.platte('kn_granit', 'S', [(4.0, -0.6), (4.5, -0.6), *ki.bogenlinie(6.0, -0.6, 1.5, 10, hoch=0.3), (7.5, -0.6), (8.0, -0.6), (8.0, -0.22), (4.0, -0.22)], -12.02, -2.96, 0.0)
    for z in (-14.9, -12.1):
        with ding('perila', frei=True):
            for i in range(6):
                zylinder('kn_blau', 0.045, 1.0, 3.9 + i * 0.84, 0.014, z, 8)
                kugel('kn_gold', 0.06, 3.9 + i * 0.84, 1.07, z, seg=8, ringe=5)
            for y in (0.55, 0.95):
                rohr('kn_blau', [(3.9, y, z), (8.1, y, z)], 0.035, seg=8)
    with ding('tablichka'):
        for dz in (-0.5, 0.5):
            zylinder('kn_eisen', 0.035, 1.7, 9.0, 0, -11.2 + dz, 8)
        kiste('kn_eisen', 8.96, 1.2, -11.85, 9.02, 1.85, -10.55, r=0.008)
        bild('bruecke', (9.03, 1.23, -10.6), (9.03, 1.23, -11.8), (9.03, 1.82, -11.8), (9.03, 1.82, -10.6))


def kanal():
    # Klickflächen bis knapp über Bodenhöhe, sonst gewinnt beim Tippen der Boden; das Wasser spart Boot und Enten aus
    zone('lodka', 5.4, -0.55, -21.65, 6.6, 0.02, -19.0)
    zone('veslo', 4.55, -0.55, -21.05, 5.38, 0.02, -19.55)
    zone('veslo', 6.62, -0.55, -21.05, 7.45, 0.02, -19.55)
    for x, z in ((5.2, -7.5), (6.6, -26.0), (5.8, -4.0)):
        zone('utka', x - 0.25, -0.55, z - 0.35, x + 0.25, 0.02, z + 0.25)
    for z1, z2 in ((-34.0, -26.4), (-25.6, -21.7), (-18.9, -15.1), (-11.9, -7.9), (-7.1, -4.4), (-3.6, 0.5)):
        zone('kanal', 4.05, -0.6, z1, 7.55, 0.02, z2)
    with ding('lodka', frei=True):                                                 # ein Ruderboot im Kanal
        schlauch('kn_holz', [(6.0, -0.42, -21.6, 0.05), (6.0, -0.36, -21.0, 0.48), (6.0, -0.36, -19.8, 0.56), (6.0, -0.38, -19.0, 0.3)], seg=12, flach=0.45)
        kiste('kn_weiss', 5.55, -0.2, -20.5, 6.45, -0.14, -20.2, r=0.01)
    for x in (5.35, 6.65):
        with ding('veslo', frei=True):
            rohr('kn_holz', [(x, -0.1, -19.6), (x + (0.6 if x > 6 else -0.6), -0.3, -21.0)], 0.025, seg=6)
    for x, z in ((5.2, -7.5), (6.6, -26.0), (5.8, -4.0)):
        with ding('utka', frei=True):
            kugel('kn_putz', 0.17, x, -0.45, z, sy=0.7, seg=10, ringe=6)
            kugel('kn_holz', 0.09, x, -0.3, z - 0.17, seg=8, ringe=5)
            dreh('kn_gold', [(0.04, 0), (0.0, 0.03)], x, -0.32, z - 0.26, 6)


def pegel():
    """Der Kronstädter Pegel: Latte mit Kupferplatte am Brückenpfeiler und das Häuschen mit dem schreibenden Pegel."""
    with ding('futshtok', frei=True):
        kiste('kn_granit', 7.62, -0.6, -12.0, 7.99, 1.35, -11.93, r=0.008)
        bild('latte', (7.66, -0.35, -11.925), (7.96, -0.35, -11.925), (7.96, 1.3, -11.925), (7.66, 1.3, -11.925))
    with ding('plastinka', frei=True):
        kiste('kn_gold', 7.6, 0.25, -11.925, 7.66, 0.33, -11.9, r=0.004)
        kiste('kn_gold', 7.965, 0.25, -11.925, 7.998, 0.33, -11.9, r=0.004)
        kiste('kn_gold', 7.6, 0.262, -11.9, 7.998, 0.3, -11.885, r=0.004)
    # Häuschen westlich der Brücke
    x1, x2, z1, z2 = 1.0, 3.2, -16.6, -13.2
    with ding('domik'):
        kiste('kn_gelb', x1, 0, z1, x2, 2.3, z2, r=0.03)
        for z in (z1 - 0.03, z2 - 0.09):
            kiste('kn_weiss', x2 - 0.09, 0, z, x2 + 0.03, 2.292, z + 0.12, r=0.01)
    with ding('krysha', frei=True):
        dreh('kn_dach', [(1.9, 0), (1.1, 0.55), (0.05, 1.1)], (x1 + x2) / 2, 2.3, (z1 + z2) / 2, 4, scharf=20)
    with ding('dver', frei=True):
        kiste('kn_holz', x2, 0, -14.2, x2 + 0.05, 1.95, -13.45, r=0.01)
        kugel('kn_gold', 0.04, x2 + 0.08, 1.0, -14.05, seg=8, ringe=5)
    with ding('okno', frei=True):
        kiste('kn_weiss', x2, 0.9, -16.2, x2 + 0.04, 1.9, -14.7, r=0.008)
        kiste('kn_glas', x2 + 0.03, 1.0, -16.1, x2 + 0.05, 1.8, -14.8, r=0)
    with ding('samopisets', frei=True):                                            # der Pegelschreiber vor dem Häuschen
        kiste('kn_holz', 2.05, 0.75, -12.75, 3.05, 0.82, -12.2, r=0.01)
        for x in (2.1, 2.95):
            kiste('kn_holz', x, 0, -12.7, x + 0.06, 0.76, -12.25, r=0.008)
        zylinder('kn_weiss', 0.14, 0.34, 2.35, 0.82, -12.48, 14)
        zylinder('kn_eisen', 0.15, 0.03, 2.35, 1.16, -12.48, 14)
        rohr('kn_eisen', [(2.8, 0.82, -12.48), (2.8, 1.02, -12.48), (2.5, 1.02, -12.48)], 0.012, seg=6)
        bild('streifen', (2.55, 0.84, -12.19), (3.0, 0.84, -12.19), (3.0, 1.08, -12.19), (2.55, 1.08, -12.19))
    with ding('tablichka'):
        for dx in (-0.7, 0.7):
            zylinder('kn_eisen', 0.035, 1.0, 9.9 + dx, 0, -13.6, 8)
        kiste('kn_eisen', 9.05, 0.75, -13.66, 10.75, 1.43, -13.6, r=0.008)
        bild('futschtok', (9.1, 0.78, -13.59), (10.7, 0.78, -13.59), (10.7, 1.41, -13.59), (9.1, 1.41, -13.59))


def kathedrale():
    o, b, we = 'kn_ocker', 'kn_braun', 'kn_weiss'
    cx = 19.0
    with ding('sobor'):
        kiste(o, 12.5, 0, -34.0, 25.5, 7.2, -28.0, r=0.04)
        kiste('kn_granit', 12.35, 0, -34.15, 25.65, 0.9, -27.85, r=0.04)
    with ding('sobor', frei=True):
        for y in (2.4, 4.4, 6.4):                                                  # Ziegelbänder
            kiste(b, 12.45, y, -34.05, 25.55, y + 0.35, -27.94, r=0.01)
        kiste(we, 12.3, 7.2, -34.2, 25.7, 7.65, -27.8, r=0.05)
        ki.platte(o, 'S', [(14.6, 7.65), *ki.bogenlinie(cx, 7.65, 4.4, 16), (23.4, 7.65)], -28.0, -0.6, 0.0)
        ki.ring(we, 'S', cx, 7.65, 4.55, 0.4, -28.0, -0.02, 0.22, 16)
    with ding('okno', frei=True):                                                   # großes Halbrundfenster
        ki.platte('kn_glas', 'S', [(cx - 3.2, 7.95), *ki.bogenlinie(cx, 7.95, 3.2, 14), (cx + 3.2, 7.95)], -28.0, 0.0, 0.05)
        for a in (-1.6, 0.0, 1.6):
            kiste(we, cx + a - 0.07, 7.962, -27.96, cx + a + 0.07, 7.95 + math.sqrt(3.2 ** 2 - a * a), -27.9, r=0)
    for a in (13.8, 15.4, 22.6, 24.2):
        with ding('okno', frei=True):
            ki.fenster('S', a, 2.9, 0.85, 2.1, -28.0, rahmen=we, glas='kn_glas')
    with ding('dver', frei=True):
        ki.portal('S', cx, 2.6, 4.2, -28.0, stufen=3, mat=we, tuer='kn_holz')
    with ding('kupol', frei=True):
        zylinder(o, 4.2, 2.6, cx, 9.6, -31.0, 24, fase=0.05)
        zylinder(we, 4.4, 0.35, cx, 12.2, -31.0, 24, fase=0.08)
        dreh('kn_grau', [(4.2 * math.cos(i * math.pi / 20), 3.9 * math.sin(i * math.pi / 20)) for i in range(10)] + [(0.55, 3.9), (0.5, 4.0)], cx, 12.55, -31.0, 32, scharf=60)
        for i in range(16):
            a = (i + 0.5) / 16 * 2 * math.pi
            ki.schlitz('kn_glas', cx + math.sin(a) * 4.17, 10.1, -31.0 + math.cos(a) * 4.17, 0.6, 1.6, a)
    with ding('kupol', frei=True):
        dreh('kn_gold', [(0.8, 0), (0.85, 0.5), (0.55, 1.0), (0.12, 1.35)], cx, 16.45, -31.0, 14, scharf=60)
    with ding('krest', frei=True):
        ki.kreuz('kn_gold', cx, 17.7, -31.0, 1.8)
    for x in (13.6, 24.4):                                                         # zwei Ecktürme
        with ding('bashnya', frei=True):
            kiste(o, x - 1.0, 7.65, -30.0, x + 1.0, 11.4, -28.2, r=0.04)
            kiste(we, x - 1.15, 11.4, -30.15, x + 1.15, 11.75, -28.05, r=0.05)
            dreh('kn_gold', [(0.95, 0), (0.8, 0.6), (0.4, 1.05), (0.06, 1.3)], x, 11.75, -29.1, 12, scharf=60)
            ki.schlitz('kn_glas', x, 8.6, -28.19, 0.6, 1.8, 0)
    with ding('krest', frei=True):
        for x in (13.6, 24.4):
            ki.kreuz('kn_gold', x, 12.95, -29.1, 0.9)
    with ding('tablichka'):
        for dx in (-0.8, 0.8):
            zylinder('kn_eisen', 0.035, 1.1, 23.5 + dx, 0, -23.5, 8)
        kiste('kn_eisen', 22.5, 0.85, -23.56, 24.5, 1.53, -23.5, r=0.008)
        bild('sobor', (22.55, 0.87, -23.49), (24.45, 0.87, -23.49), (24.45, 1.5, -23.49), (22.55, 1.5, -23.49))


def baum(x, z, h):
    with ding('derevo'):
        dreh('kn_holz', [(0.22, 0), (0.15, h * 0.3), (0.12, h * 0.55)], x, 0, z, 10)
    with ding('derevo', frei=True):
        for dx, dy, dz, r in ((0, 0.7, 0, 0.27), (-0.18, 0.58, 0.08, 0.2), (0.19, 0.6, -0.08, 0.2), (0.02, 0.86, 0.02, 0.18)):
            kugel('kn_laub', h * r, x + dx * h, h * dy, z + dz * h, sy=0.82, seg=12, ringe=8)


def platz():
    """Ankerplatz: der große Anker, die Erinnerungstafel an 1921 mit den Forderungen, der Plan des Damms, Bänke, Laternen, Bäume."""
    ax, az = 19.0, -17.5
    with ding('postament'):
        kiste('kn_granit', ax - 1.6, 0, az - 0.9, ax + 1.6, 0.6, az + 0.9, r=0.05)
    with ding('yakor', frei=True):
        rohr('kn_eisen', [(ax, 0.75, az), (ax, 3.3, az)], 0.14, seg=10)
        rohr('kn_eisen', [(ax - 0.8, 2.85, az), (ax + 0.8, 2.85, az)], 0.09, seg=8)
        rohr('kn_eisen', [(ax + 0.2 * math.cos(a * math.pi / 8), 3.48 + 0.2 * math.sin(a * math.pi / 8), az) for a in range(17)], 0.05, seg=6)
        rohr('kn_eisen', [(ax + 1.25 * math.cos(a), 2.0 + 1.25 * math.sin(a), az) for a in [math.radians(d) for d in range(205, 336, 13)]], 0.13, seg=10)
        for s in (-1, 1):
            a = math.radians(205 if s < 0 else 335)
            px, py = ax + 1.25 * math.cos(a), 2.0 + 1.25 * math.sin(a)
            ki.platte('kn_eisen', 'S', [(px - 0.3, py - 0.05), (px + 0.3, py - 0.05), (px + s * 0.1, py + 0.55)], az, -0.08, 0.08)
            ki.platte('kn_eisen', 'N', [(px - 0.3, py - 0.05), (px + 0.3, py - 0.05), (px + s * 0.1, py + 0.55)], az, 0.0795, 0.08)
    with ding('tsep', frei=True):
        for i in range(14):
            x = ax - 1.5 + i * 0.23
            y = 0.66
            rohr('kn_eisen', [(x + 0.11 * math.cos(a * math.pi / 5), y + (0.07 * math.sin(a * math.pi / 5) if i % 2 else 0), az + 0.72 + (0 if i % 2 else 0.07 * math.sin(a * math.pi / 5))) for a in range(11)], 0.022, seg=5)
    # Gedenkstein 1921 und die Forderungen
    with ding('kamen'):
        kiste('kn_granit', 12.2, 0, -19.4, 14.2, 1.5, -18.9, r=0.1, seg=2)
    with ding('tablichka', frei=True):
        bild('erinnerung', (12.4, 0.65, -18.89), (14.0, 0.65, -18.89), (14.0, 1.23, -18.89), (12.4, 1.23, -18.89))
    with ding('plakat'):
        for dx in (-0.72, 0.72):
            zylinder('kn_eisen', 0.035, 2.0, 10.9 + dx, 0, -20.0, 8)
        kiste('kn_holz', 10.15, 0.55, -20.06, 11.65, 2.25, -20.0, r=0.01)
        bild('resolution', (10.2, 0.6, -19.99), (11.6, 0.6, -19.99), (11.6, 2.2, -19.99), (10.2, 2.2, -19.99))
    with ding('plan'):
        for dx in (-1.1, 1.1):
            zylinder('kn_eisen', 0.04, 1.9, 27.0 + dx, 0, -15.0, 8)
        kiste('kn_eisen', 25.75, 0.7, -15.07, 28.25, 2.1, -15.0, r=0.01)
        bild('damm', (25.8, 0.73, -14.99), (28.2, 0.73, -14.99), (28.2, 2.07, -14.99), (25.8, 2.07, -14.99))
    for x, z, h in ((10.0, -30.0, 5.2), (28.5, -31.0, 5.6), (1.8, -28.0, 4.8), (1.6, -6.5, 4.4)):
        baum(x, z, h)
    for x, z in ((14.5, -24.0), (23.5, -20.0), (9.4, -7.0)):
        with ding('fonar'):
            dreh('kn_eisen', [(0.2, 0), (0.18, 0.25), (0.07, 0.5), (0.05, 2.9), (0.11, 3.0)], x, 0, z, 10)
        with ding('fonar', frei=True):
            zylinder('h_schirm', 0.16, 0.36, x, 3.0, z, 8)
            dreh('kn_eisen', [(0.22, 0), (0.03, 0.2)], x, 3.36, z, 8)
    for x, z in ((14.2, -8.6), (27.5, -23.5)):
        with ding('skameyka'):
            kiste('kn_holz', x - 0.9, 0.42, z - 0.25, x + 0.9, 0.49, z + 0.25, r=0.012)
            kiste('kn_holz', x - 0.9, 0.6, z - 0.29, x + 0.9, 0.95, z - 0.23, r=0.012)
            for dx in (-0.8, 0.72):
                kiste('kn_eisen', x + dx, 0, z - 0.24, x + dx + 0.08, 0.62, z + 0.22, r=0.01)


def rettungsring(x, y, z):
    with ding('krug', frei=True):
        for k in range(8):
            a0, a1 = k * math.pi / 4, (k + 1) * math.pi / 4
            rohr('kn_rot' if k % 2 else 'kn_weiss', [(x, y + 0.34 * math.sin(a0 + (a1 - a0) * i / 3), z + 0.34 * math.cos(a0 + (a1 - a0) * i / 3)) for i in range(4)], 0.08, seg=8)


def hafen():
    """Kaikante bei x = 34, davor Poller, Tau, Kisten, Fässer; im Wasser ein graues Kriegsschiff und ein roter Schlepper."""
    with ding('prichal', frei=True):
        kiste('kn_granit', 33.7, -0.9, -36, 34.3, 0.12, 0.6, r=0.03)
    with ding('more', frei=True):
        flaeche('kn_wasser', 34.3, -36, 46, 8, -0.7)
    for z in (-4.0, -9.0, -14.0, -19.0, -24.0, -29.0):
        with ding('tumba'):
            dreh('kn_eisen', [(0.17, 0), (0.14, 0.3), (0.12, 0.38), (0.21, 0.44), (0.2, 0.52), (0.0, 0.55)], 33.25, 0, z, 12)
    for z in (-9.0, -19.0):
        with ding('kanat', frei=True):
            rohr('kn_tau', [(33.25, 0.34, z), (33.9, 0.2, z - 0.6), (34.8, 0.35, z - 1.0), (36.2, 0.9, z - 1.1)], 0.045, seg=6, rund=0.3)
    with ding('yashchik'):
        for x, y, z in ((31.6, 0, -6.2), (32.5, 0, -6.2), (32.0, 0.82, -6.2)):
            kiste('kn_holz', x - 0.4, y, z - 0.4, x + 0.4, y + 0.8, z + 0.4, r=0.02)
    with ding('bochka'):
        for x, z in ((32.7, -11.4), (32.0, -11.9)):
            dreh('kn_holz', [(0.26, 0), (0.33, 0.45), (0.26, 0.9), (0, 0.9)], x, 0, z, 14, scharf=50)
            for y in (0.12, 0.72):
                zylinder('kn_eisen', 0.305, 0.05, x, y, z, 14)
    with ding('stolb'):
        zylinder('kn_eisen', 0.05, 1.4, 33.0, 0, -16.5, 8)
    rettungsring(32.94, 1.3, -16.5)
    # das Kriegsschiff
    with ding('korabl', frei=True):
        ki.platte('kn_grau', 'W', [(-28.0, 1.5), (-9.0, 1.5), (-10.5, -0.75), (-27.0, -0.75)], 36.2, -3.4, 0.0)
        kiste('kn_rot', 36.25, -0.75, -26.9, 39.5, -0.5, -10.6, r=0.02)
        kiste('kn_weiss', 36.9, 1.5, -23.0, 39.0, 2.9, -15.0, r=0.06)
        kiste('kn_grau', 37.2, 2.9, -21.5, 38.7, 4.0, -17.0, r=0.06)
    with ding('illyuminator', frei=True):
        for z in (-25.5, -22.5, -19.5, -16.5, -13.5):
            rohr('kn_gold', [(36.14, 0.75 + 0.2 * math.sin(a * math.pi / 8), z + 0.2 * math.cos(a * math.pi / 8)) for a in range(17)], 0.03, seg=6)
            kiste('kn_glas', 36.17, 0.62, z - 0.13, 36.22, 0.88, z + 0.13, r=0.05)
    with ding('truba', frei=True):
        for z in (-20.5, -18.0):
            zylinder('kn_grau', 0.45, 1.9, 37.95, 4.0, z, 14)
            zylinder('kn_eisen', 0.48, 0.28, 37.95, 5.9, z, 14)
    with ding('machta', frei=True):
        zylinder('kn_eisen', 0.08, 6.5, 37.95, 2.9, -22.4, 8)
        rohr('kn_eisen', [(37.95, 7.8, -23.6), (37.95, 7.8, -21.2)], 0.04, seg=6)
    with ding('flag', frei=True):
        kiste('kn_weiss', 37.93, 8.4, -22.35, 37.97, 9.3, -20.9, r=0)
        for a, b in (((8.4, -22.35), (9.3, -20.9)), ((9.3, -22.35), (8.4, -20.9))):
            rohr('kn_blau', [(37.9, a[0], a[1]), (37.9, b[0], b[1])], 0.05, seg=5)
    with ding('pushka', frei=True):
        for z in (-25.8, -12.4):
            zylinder('kn_grau', 0.6, 0.55, 37.5, 1.5, z, 12)
            rohr('kn_grau', [(37.5, 1.85, z), (36.0, 2.15, z)], 0.11, seg=8)
    # der Schlepper
    with ding('kater', frei=True):
        ki.platte('kn_rot', 'W', [(-6.6, 0.6), (-1.6, 0.6), (-2.4, -0.75), (-6.0, -0.75)], 35.2, -2.0, 0.0)
        kiste('kn_weiss', 35.6, 0.6, -5.4, 36.8, 1.7, -3.4, r=0.08)
        kiste('kn_glas', 35.57, 1.15, -5.1, 35.61, 1.5, -3.7, r=0)
        zylinder('kn_eisen', 0.2, 0.7, 36.2, 1.7, -3.9, 10)
    for x, y, z in ((33.25, 0.72, -14.0), (34.0, 0.27, -3.0), (33.95, 0.27, -26.0), (37.95, 9.45, -22.4)):
        with ding('chayka', frei=True):
            kugel('kn_weiss', 0.16, x, y, z, sy=0.75, seg=10, ringe=6)
            kugel('kn_weiss', 0.085, x - 0.14, y + 0.13, z, seg=8, ringe=5)
            rohr('kn_gold', [(x - 0.22, y + 0.12, z), (x - 0.3, y + 0.1, z)], 0.015, seg=5)
            for dz in (-0.1, 0.1):
                kiste('kn_grau', x - 0.02, y - 0.03, z + dz - 0.02, x + 0.22, y + 0.06, z + dz + 0.02, r=0.01)


def meer():
    """Gemalter Horizont im Osten: Meer, Damm, Leuchtturm, Fort."""
    x = 45.8
    bild('meer', (x, -0.7, -36), (x, -0.7, 8), (x, 7.6, 8), (x, 7.6, -36))
    zone('more', x - 0.05, -0.7, -36, x + 0.1, 3.4, 8)
    zone('damba', x - 0.1, 3.4, -20, x, 4.4, 8)
    zone('mayak', x - 0.1, 3.4, -30, x, 5.7, -26)
    zone('fort', x - 0.1, 3.4, -36, x, 4.9, -30.5)
    zone('nebo', x - 0.05, 4.4, -36, x + 0.1, 7.6, 8)
    # Häuserzeile im Westen und Mauer im Norden schließen den Platz
    for z1, z2, m, hh in ((-36, -24, 'kn_putz', 7.0), (-24, -12, 'kn_gelb', 6.2), (-12, 0.6, 'kn_putz', 6.6)):
        with ding('dom'):
            kiste(m, -6, 0, z1, -0.2, hh, z2, r=0.03)
        with ding('krysha', frei=True):
            kiste('kn_dach', -6.1, hh, z1, -0.05, hh + 0.35, z2, r=0.02)
        n = int((z2 - z1) / 2.6)
        for i in range(n):
            z = z1 + (i + 0.5) * (z2 - z1) / n
            for y in (1.1, 3.6):
                with ding('okno', frei=True):
                    ki.fenster('O', z, y, 1.0, 1.7, -0.2, rahmen='kn_weiss', glas='kn_glas')
    with ding('stena'):
        kiste('kn_braun', -5.97, 0, -37, 34, 3.0, -35.6, r=0.02)
        kiste('kn_weiss', -5.96, 3.0, -37.1, 34, 3.3, -35.5, r=0.04)
    with ding('stena'):
        kiste('kn_braun', -5.97, 0, 0.6, 34, 3.0, 1.4, r=0.02)
        kiste('kn_weiss', -6, 3.0, 0.5, 34, 3.3, 1.5, r=0.04)
