"""Möbel und Dinge im Foyer: Drehkreuze, Wache, Aushänge, Bank, Büste, Mäntel, Pflanzen (Lagen: LIESMICH.md)."""
import math
import random

from kit import blatt, bild, gruppe, schild
from werkstatt import dreh, flaeche, kiste, kugel, polster, rohr, zylinder

X, Z = 7.0, 5.0
zufall = random.Random(3)


def bau():
    bueste(); drehkreuze(); wache(); aushaenge(); bank(); maentel(); spiegel()
    pflanze(6.45, -4.45); pflanze(-6.4, 4.35)
    muelleimer(6.62, 2.5)


def bueste():
    """Lomonossow auf dem Treppenpodest: Perücke mit Seitenrollen, breite Brust."""
    y, z = 1.81, -9.55
    kiste('u_band', -0.42, y, z - 0.36, 0.42, y + 0.14, z + 0.36, r=0.012)
    kiste('u_saeule', -0.32, y + 0.14, z - 0.27, 0.32, y + 1.16, z + 0.27, r=0.012)
    kiste('u_band', -0.38, y + 1.16, z - 0.32, 0.38, y + 1.24, z + 0.32, r=0.014)
    schild('tafel_lomonosov', 0, y + 0.80, z + 0.274, 0.56, 0.122)
    b = y + 1.24
    dreh('u_gips', [(0.13, 0), (0.15, 0.03), (0.10, 0.07), (0.10, 0.10)], 0, b, z, 20)
    dreh_brust(b, z)
    for s in (-1, 1):                                                                  # Rockaufschläge und Halstuch
        with gruppe((0, b + 0.3, z), s * 24, 'z'):
            kiste('u_gips', s * 0.05 - 0.035, b + 0.12, z + 0.12, s * 0.05 + 0.035, b + 0.44, z + 0.195, r=0.015)
    kugel('u_gips', 0.062, 0, b + 0.435, z + 0.085, sy=1.2, seg=12, ringe=8)       # Halstuch
    dreh('u_gips', [(0.105, 0.38), (0.085, 0.46), (0.075, 0.54)], 0, b, z + 0.01, 16)
    kugel('u_gips', 0.128, 0, b + 0.69, z + 0.045, sy=1.30, seg=22, ringe=14)
    kugel('u_gips', 0.158, 0, b + 0.745, z - 0.045, sy=1.0, seg=22, ringe=14)        # Perücke
    for s in (-1, 1):
        for k, yy in enumerate((0.60, 0.67, 0.74)):
            rohr('u_gips', [(s * 0.142, b + yy, z - 0.07), (s * 0.142, b + yy, z + 0.05)], 0.036, seg=12)
        kugel('u_gips', 0.022, s * 0.048, b + 0.722, z + 0.142, sy=0.6, seg=8, ringe=6)
        kugel('u_gips', 0.03, s * 0.062, b + 0.655, z + 0.122, seg=8, ringe=6)
    kugel('u_gips', 0.026, 0, b + 0.672, z + 0.162, sy=1.5, seg=10, ringe=7)          # Nase
    rohr('u_gips', [(-0.032, b + 0.612, z + 0.138), (0, b + 0.608, z + 0.148), (0.032, b + 0.612, z + 0.138)], 0.010, seg=6)
    kugel('u_gips', 0.034, 0, b + 0.565, z + 0.118, sy=0.8, seg=10, ringe=6)
    rohr('u_gips', [(0, b + 0.62, z - 0.17), (0, b + 0.36, z - 0.17)], 0.04, seg=10)


def dreh_brust(b, z):
    """Brust und Schultern: Querschnitt breit und flach, nach oben schmaler, Schultern abfallend."""
    import bmesh
    from werkstatt import fertig
    ringe, bm = [], bmesh.new()
    for y, br, ti, vor in ((0.08, 0.17, 0.11, 0.0), (0.14, 0.26, 0.15, 0.01), (0.24, 0.325, 0.165, 0.02), (0.33, 0.33, 0.155, 0.02), (0.385, 0.27, 0.13, 0.01), (0.425, 0.17, 0.105, 0.0), (0.45, 0.10, 0.09, 0.0)):
        ringe.append([bm.verts.new((br * math.sin(2 * math.pi * i / 24), b + y, z + vor + ti * math.cos(2 * math.pi * i / 24))) for i in range(24)])
    for p, q in zip(ringe, ringe[1:]):
        for i in range(24):
            bm.faces.new((p[i], p[(i + 1) % 24], q[(i + 1) % 24], q[i]))
    bm.faces.new(list(reversed(ringe[0]))); bm.faces.new(ringe[-1])
    fertig(bm, 'u_gips', scharf=70)


def drehkreuze():
    """Vier Säulen, drei Durchgänge; der mittlere ist offen."""
    z1, z2 = 2.50, 3.50
    for x in (-1.45, -0.55, 0.55, 1.45):
        kiste('u_stahl', x - 0.10, 0.0, z1, x + 0.10, 0.98, z2, r=0.03, seg=2)
        kiste('u_dunkel', x - 0.092, 0.982, z1 + 0.03, x + 0.092, 1.004, z2 - 0.03, r=0.006)
        for z, s in ((z1, -1), (z2, 1)):
            kiste('u_dunkel', x - 0.06, 0.78, z - s * 0.004, x + 0.06, 0.90, z + s * 0.006, r=0.003)
            kiste('u_gruen_an', x - 0.026, 0.815, z + s * 0.004, x + 0.026, 0.865, z + s * 0.010, r=0)
    for x, s in ((-1.35, 1), (1.35, -1)):                                              # Dreiarm in den Seitengängen
        nabe = (x, 0.86, 3.0)
        rohr('u_dunkel', [nabe, (x + s * 0.09, 0.86, 3.0)], 0.06, seg=14)
        for w in (90, 210, 330):
            a = math.radians(w)
            rohr('u_stahl', [(x + s * 0.06, 0.86, 3.0), (x + s * (0.10 + 0.50 * (0.98 if w == 90 else 0.45)), 0.86 + (0.0 if w == 90 else -0.36), 3.0 + (0 if w == 90 else 0.32 * (1 if w == 210 else -1)))], 0.018, seg=8)
    for a, b in ((-6.9, -3.14), (-2.36, -1.55), (1.55, 2.36), (5.45, 6.9), (3.14, 3.35)):   # Geländer bis an die Wände
        n = max(1, round((b - a) / 0.9))
        for y in (0.45, 0.95):
            rohr('u_messing', [(a, y, 3.0), (b, y, 3.0)], 0.02, seg=8)
        for i in range(n + 1):
            x = a + 0.03 + (b - a - 0.06) * i / n
            zylinder('u_messing', 0.022, 0.97, x, 0, 3.0, 10)
            dreh('u_messing', [(0.07, 0), (0.07, 0.012), (0.025, 0.03)], x, 0, 3.0, 14)


def wache():
    """Pult des Wachmanns, Blick nach Norden; oben liegt der Studentenausweis."""
    kiste('u_eiche', 3.4, 0.98, 2.68, 5.4, 1.03, 3.36, r=0.012, seg=2)
    kiste('u_eiche_d', 3.45, 0.0, 2.76, 5.35, 0.98, 2.84, r=0.008)
    for x in (3.45, 5.27):
        kiste('u_eiche_d', x, 0.0, 2.841, x + 0.08, 0.98, 3.32, r=0.006)
    for i in range(3):
        a = 3.56 + i * 0.6
        kiste('u_eiche', a, 0.12, 2.738, a + 0.5, 0.86, 2.762, r=0.012)
    # Bildschirm (zeigt zum Wachmann = Süden), Telefon, Lampe
    kiste('u_dunkel', 4.86, 1.03, 2.86, 5.10, 1.045, 3.02, r=0.005); kiste('u_dunkel', 4.95, 1.045, 2.90, 5.01, 1.16, 2.93, r=0.004)
    kiste('u_dunkel', 4.70, 1.13, 2.925, 5.26, 1.47, 2.955, r=0.008)
    schild('bildschirm', 4.98, 1.30, 2.958, 0.51, 0.30, 'S')
    kiste('rot', 3.55, 1.03, 2.86, 3.77, 1.085, 3.06, r=0.02, seg=2); rohr('rot', [(3.53, 1.13, 2.92), (3.56, 1.115, 2.92), (3.76, 1.115, 2.92), (3.79, 1.13, 2.92)], 0.022, seg=10, rund=0.02)
    kiste('weiss', 3.60, 1.084, 2.97, 3.72, 1.092, 3.05, r=0.002)
    dreh('u_messing', [(0.07, 0), (0.07, 0.012), (0.014, 0.025), (0.012, 0.30)], 4.02, 1.03, 2.88, 16); dreh('glas_gruen', [(0.12, 0.25), (0.115, 0.29), (0.08, 0.34), (0.02, 0.36), (0, 0.362)], 4.02, 1.03, 2.88, 20)
    # Studentenausweis: aufgestelltes blaues Büchlein, Vorderseite zur Halle, dazu ein kleiner Halter
    with gruppe((4.42, 1.03, 2.80), -14, 'x'):
        kiste('glas_blau', 4.315, 1.035, 2.800, 4.525, 1.175, 2.812, r=0.002)
        schild('bilet', 4.42, 1.105, 2.797, 0.206, 0.136, 'N')
    kiste('u_messing', 4.33, 1.03, 2.775, 4.51, 1.045, 2.86, r=0.004)
    # Stuhl
    polster('u_mantel1', 4.62, 0.44, 3.95, 5.06, 0.52, 4.35, r=0.03); polster('u_mantel1', 4.62, 0.62, 4.36, 5.06, 1.0, 4.42, r=0.025)
    for x in (4.66, 5.02):
        rohr('u_stahl', [(x, 0.0, 3.99), (x, 0.44, 3.99)], 0.013, seg=6); rohr('u_stahl', [(x, 0.0, 4.36), (x, 0.95, 4.36)], 0.013, seg=6)


def aushaenge():
    # Stundenplan (Ostwand, Mitte z −3,1)
    kiste('u_eiche_d', X - 0.05, 0.98, -4.17, X + 0.002, 2.52, -2.03, r=0.012)
    schild('raspisanie', X - 0.053, 1.75, -3.1, 2.0, 1.387, 'W')
    # Schwarzes Brett (Ostwand, Mitte z −0,8)
    kiste('u_eiche_d', X - 0.04, 1.08, -1.62, X + 0.002, 2.42, 0.02, r=0.012); kiste('u_kork', X - 0.045, 1.13, -1.57, X - 0.03, 2.37, -0.03, r=0)
    for feld, z, y, b, h, w in (('zettel1', -1.30, 1.92, 0.36, 0.48, 3), ('zettel2', -0.86, 1.86, 0.36, 0.48, -2), ('zettel3', -0.40, 1.95, 0.36, 0.48, 2), ('zettel4', -1.22, 1.36, 0.42, 0.31, -3), ('zettel5', -0.52, 1.38, 0.42, 0.31, 2)):
        with gruppe((X, y, z), w, 'x'):
            schild(feld, X - 0.050, y, z, b, h, 'W')
            kugel('rot', 0.012, X - 0.054, y + h / 2 - 0.025, z, seg=8, ringe=5)


def bank():
    """Eichenbank an der Ostwand."""
    for i in range(3):
        kiste('u_eiche', 6.26 + i * 0.19, 0.42, 0.5, 6.43 + i * 0.19, 0.46, 2.1, r=0.010)
    for y in (0.58, 0.74, 0.90):
        kiste('u_eiche', 6.86, y, 0.5, 6.89, y + 0.12, 2.1, r=0.010)
    for z in (0.62, 1.98):
        kiste('u_bronze', 6.30, 0.38, z - 0.03, 6.84, 0.42, z + 0.03, r=0.008)
        for x in (6.33, 6.80):
            kiste('u_bronze', x - 0.025, 0.0, z - 0.03, x + 0.025, 0.38, z + 0.03, r=0.008)
        kiste('u_bronze', 6.892, 0.38, z - 0.03, 6.925, 1.0, z + 0.03, r=0.008)


def maentel():
    """Garderobe: zwei Stangen mit Wintermänteln, Nummernmarken am Tresen."""
    for x in (-8.35, -9.15):
        rohr('u_stahl', [(x, 1.85, -3.5), (x, 1.85, 1.3)], 0.018, seg=8)
        z = -3.3
        while z < 1.15:
            m = 'u_mantel%d' % zufall.randint(1, 4)
            l = zufall.uniform(0.85, 1.15); d = zufall.uniform(0.10, 0.15)
            polster(m, x - 0.23, 1.74 - l, z, x + 0.23, 1.74, z + d, r=0.05, wulst=0.015, fein=2)
            for s in (-1, 1):
                rohr(m, [(x + s * 0.19, 1.66, z + d / 2), (x + s * 0.27, 1.15, z + d / 2)], 0.05, seg=7)
            rohr('u_stahl', [(x, 1.74, z + d / 2), (x, 1.87, z + d / 2)], 0.005, seg=4)
            z += d + zufall.uniform(0.05, 0.13)
    kiste('u_messing', -6.98, 1.06, -2.85, -6.80, 1.075, -2.45, r=0.004)
    for i in range(4):
        dreh('u_messing', [(0.028, 0), (0.028, 0.006), (0, 0.007)], -6.89, 1.076, -2.79 + i * 0.09, 14)


def spiegel():
    x = -X
    kiste('u_messing', x - 0.002, 0.42, 1.40, x + 0.04, 2.52, 2.40, r=0.014)
    kiste('spiegel', x + 0.038, 0.50, 1.48, x + 0.044, 2.44, 2.32, r=0)


def pflanze(x, z):
    dreh('u_ton', [(0.16, 0), (0.17, 0.01), (0.215, 0.34), (0.235, 0.35), (0.235, 0.40), (0.20, 0.40), (0.19, 0.36), (0, 0.36)], x, 0, z, 22)
    for i in range(3):
        a = i * 2.1
        rohr('u_eiche_d', [(x + 0.05 * math.sin(a), 0.34, z + 0.05 * math.cos(a)), (x + 0.10 * math.sin(a), 1.15 + i * 0.22, z + 0.10 * math.cos(a))], 0.014, seg=6)
    for i in range(38):
        y = 0.62 + i * 0.030
        r = 0.06
        w = i * 137.5
        a = math.radians(w)
        blatt(x + r * math.sin(a), y, z + r * math.cos(a), w, zufall.uniform(0.26, 0.38), 0.13, hebung=0.75, bogen=0.7, mat='u_blatt', teile=3)


def muelleimer(x, z):
    dreh('u_bronze', [(0.14, 0), (0.15, 0.01), (0.17, 0.56), (0.18, 0.57), (0.18, 0.60), (0.155, 0.60), (0.145, 0.45), (0, 0.45)], x, 0, z, 22)
