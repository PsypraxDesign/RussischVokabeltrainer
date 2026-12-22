"""Hülle: Schachbrettboden, Vertäfelung, Tapete, Stuck, Fenster und Ladentür West, Küchentür Nord, Kreidetafel, Wandbord mit Gschel-Kanne, Uhr, Lampen."""
import math

from kit import H, X1, X2, Z1, Z2, auf, bild, bild_wand, blatt, dreh_bild, rohr, wandstueck
from werkstatt import dreh, flaeche, kiste, kugel, vorhang, zylinder

VT = 1.0                                 # Oberkante der Vertäfelung
FE = (-4.6, -2.1, 0.72, 2.5)             # Fenster West: z1, z2, y1, y2
TU = (-1.45, -0.55, 2.2)                 # Ladentür West: z1, z2, Höhe
KU = (6.2, 6.98, 2.08)                   # Küchentür Nord: x1, x2, Höhe


def vertaefelung(wand, a1, a2):
    wandstueck('c_vert', wand, a1, a2, 0, VT)
    auf('c_vert_d', wand, a1, a2, 0, 0.13, -0.01, 0.022); auf('c_vert_d', wand, a1, a2, VT - 0.03, VT + 0.03, -0.01, 0.04, r=0.01, seg=2)
    n = max(1, round((a2 - a1) / 0.72)); b = (a2 - a1) / n
    for i in range(n):
        u, v = a1 + i * b + 0.08, a1 + (i + 1) * b - 0.08
        if v - u > 0.12:
            auf('c_vert_d', wand, u, v, 0.21, 0.89, -0.005, 0.01, r=0.004); auf('c_vert', wand, u + 0.035, v - 0.035, 0.245, 0.855, 0.004, 0.02, r=0.008)


def waende():
    flaeche('c_boden', X1, Z1, X2, Z2, 0.0, laengs='x'); flaeche('c_decke', X1, Z1, X2, Z2, H, unten=True)
    vertaefelung('N', X1, KU[0] - 0.09); vertaefelung('N', KU[1] + 0.09, X2); wandstueck('c_tapete', 'N', X1, KU[0], VT, H); wandstueck('c_tapete', 'N', KU[1], X2, VT, H); wandstueck('c_tapete', 'N', KU[0], KU[1], KU[2], H)
    for w in 'OS':
        a, b = ((Z1, Z2), (X1, X2))[w == 'S']
        vertaefelung(w, a, b); wandstueck('c_tapete', w, a, b, VT, H)
    vertaefelung('W', Z1, FE[0] - 0.09); vertaefelung('W', FE[1] + 0.09, TU[0] - 0.09); vertaefelung('W', TU[1] + 0.09, Z2)
    wandstueck('c_vert', 'W', FE[0] - 0.09, FE[1] + 0.09, 0, FE[2]); auf('c_vert_d', 'W', FE[0] - 0.09, FE[1] + 0.09, 0, 0.13, -0.01, 0.022)
    for u, v in ((-4.5, -3.45), (-3.25, -2.2)):
        auf('c_vert_d', 'W', u, v, 0.2, 0.58, -0.005, 0.01); auf('c_vert', 'W', u + 0.035, v - 0.035, 0.235, 0.545, 0.004, 0.02, r=0.008)
    for u, v, s, t in ((Z1, FE[0], VT, H), (FE[1], TU[0], VT, H), (TU[1], Z2, VT, H), (FE[0], FE[1], FE[3], H), (TU[0], TU[1], TU[2], H)):
        wandstueck('c_tapete', 'W', u, v, s, t)
    for w, u, v in (('N', X1, X2), ('S', X1, X2), ('W', Z1 + 0.1, Z2 - 0.1), ('O', Z1 + 0.1, Z2 - 0.1)):
        auf('c_decke', w, u, v, H - 0.05, H + 0.01, -0.01, 0.1, r=0.014, seg=2)
    for w, u, v in (('N', X1, X2), ('S', X1, X2), ('W', Z1 + 0.05, Z2 - 0.05), ('O', Z1 + 0.05, Z2 - 0.05)):
        auf('c_decke', w, u, v, H - 0.12, H - 0.048, -0.01, 0.05, r=0.014, seg=2); auf('messing', w, u, v, H - 0.2, H - 0.185, -0.005, 0.012, r=0.004)


def fenster():
    a1, a2, y1, y2 = FE; L, t = 'c_lack', -0.22
    for p in ((a1 - 0.002, a1 + 0.02, y1, y2), (a2 - 0.02, a2 + 0.002, y1, y2), (a1, a2, y2 - 0.02, y2 + 0.002)):
        auf(L, 'W', *p, t, 0.004, r=0)
    for p in ((a1 - 0.09, a1 + 0.003, y1, y2 + 0.09), (a2 - 0.003, a2 + 0.09, y1, y2 + 0.09), (a1 + 0.003, a2 - 0.003, y2 - 0.003, y2 + 0.09)):
        auf(L, 'W', *p, -0.005, 0.026, r=0.006)
    n = 3; b = (a2 - a1 - 0.036) / n
    for i in range(n):
        u, v = a1 + 0.018 + i * b + 0.003, a1 + 0.018 + (i + 1) * b - 0.003
        for q in ((u, u + 0.045, y1, y2 - 0.018), (v - 0.045, v, y1, y2 - 0.018), (u + 0.045, v - 0.045, y1, y1 + 0.06), (u + 0.045, v - 0.045, y2 - 0.07, y2 - 0.018), (u + 0.045, v - 0.045, 2.0, 2.035)):
            auf(L, 'W', *q, -0.16, -0.1)
    auf(L, 'W', a1 - 0.12, a2 + 0.12, y1 - 0.045, y1, t, 0.2, r=0.012, seg=2)                           # Fensterbank
    rohr('messing', [(-0.05, 1.32, a1 + 0.02), (-0.05, 1.32, a2 - 0.02)], 0.009, seg=8)                 # halbhohe Gardine
    vorhang('c_gardine', a1 + 0.03, (a1 + a2) / 2 - 0.42, y1 + 0.02, 1.315, -0.05, tiefe=0.035, falten=9, ebene='z')
    vorhang('c_gardine', (a1 + a2) / 2 + 0.42, a2 - 0.03, y1 + 0.02, 1.315, -0.05, tiefe=0.035, falten=9, ebene='z')
    for z in (-3.62, -3.08):                                                                            # Geranien
        dreh('c_ton', [(0.05, 0), (0.07, 0.1), (0.078, 0.1), (0.078, 0.125), (0.066, 0.125), (0.064, 0.11), (0, 0.11)], 0.08, y1 + 0.001, z, 14)
        for i in range(12):
            a = i * 137.5; r = 0.05 + 0.02 * (i % 3)
            blatt(0.08, y1 + 0.12 + 0.012 * i, z, a, r + 0.03, 0.06, 0.7, 0.5, mat='c_blatt', teile=2)
        for i in range(4):
            a = i * 1.7; X, Z, Y = 0.08 + 0.05 * math.sin(a), z + 0.05 * math.cos(a), y1 + 0.33 + 0.025 * (i % 2)
            rohr('c_blatt', [(0.08, y1 + 0.13, z), (X, Y, Z)], 0.0035, seg=4)
            for j in range(5):
                kugel('c_rosa', 0.018, X + 0.02 * math.sin(j * 1.26), Y + 0.006 * (j % 2), Z + 0.02 * math.cos(j * 1.26), seg=5, ringe=4)


def ladentuer():
    a1, a2, h = TU; D = 'c_vert_d'
    for p in ((a1 - 0.09, a1 + 0.004, 0, h + 0.09), (a2 - 0.004, a2 + 0.09, 0, h + 0.09), (a1 + 0.004, a2 - 0.004, h - 0.004, h + 0.09)):
        auf(D, 'W', *p, -0.12, 0.035, r=0.006)
    for p in ((a1 + 0.006, a1 + 0.12, 0.01, h - 0.006), (a2 - 0.12, a2 - 0.006, 0.01, h - 0.006), (a1 + 0.12, a2 - 0.12, 0.01, 0.86), (a1 + 0.12, a2 - 0.12, h - 0.13, h - 0.006)):
        auf('c_vert', 'W', *p, -0.07, -0.02, r=0.004)
    auf(D, 'W', a1 + 0.2, a2 - 0.2, 0.17, 0.7, -0.022, -0.006, r=0.01); auf('messing', 'W', a1 + 0.125, a2 - 0.125, 0.03, 0.12, -0.021, -0.014, r=0.003)
    rohr('messing', [(-0.02, 1.0, a1 + 0.06), (0.04, 1.0, a1 + 0.06), (0.04, 1.35, a1 + 0.06), (-0.02, 1.35, a1 + 0.06)], 0.011, rund=0.03)
    rohr('messing', [(-0.02, 2.06, a2 - 0.2), (0.05, 2.06, a2 - 0.2), (0.05, 2.0, a2 - 0.2)], 0.004, seg=5); dreh('messing', [(0.032, 0), (0.028, 0.012), (0.02, 0.035), (0.008, 0.045), (0, 0.047)], 0.05, 1.955, a2 - 0.2, 12)      # Türglöckchen


def kuechentuer():
    a1, a2, h = KU; D = 'c_vert_d'
    for p in ((a1 - 0.09, a1 + 0.004, 0, h + 0.09), (a2 - 0.004, a2 + 0.09, 0, h + 0.09), (a1 + 0.004, a2 - 0.004, h - 0.004, h + 0.09)):
        auf(D, 'N', *p, -0.01, 0.035, r=0.006)
    auf('c_vert', 'N', a1, a2, 0.008, h, -0.03, 0.014, r=0.002); auf(D, 'N', a1 + 0.12, a2 - 0.12, 0.2, 0.95, 0.01, 0.026, r=0.01)
    m = (a1 + a2) / 2
    ring = [(m + 0.16 * math.sin(i * math.pi / 14), 1.55 + 0.16 * math.cos(i * math.pi / 14), Z1 + 0.018) for i in range(29)]
    rohr('messing', ring, 0.013, seg=6); rohr('leuchte', [(m, 1.55, Z1 + 0.012), (m, 1.55, Z1 + 0.0165)], 0.152, seg=28)
    auf('messing', 'N', a1 + 0.05, a1 + 0.12, 0.98, 1.22, 0.012, 0.02, r=0.004)


def kreidetafel():
    """Schreibfläche x 0,62 … 2,02 · y 1,2 … 2,46 malt die App (Preise aus inhalt.json)."""
    x1, x2, y1, y2 = 0.55, 2.09, 1.13, 2.53; r = 0.07
    for p in ((x1, x2, y2 - r, y2), (x1, x2, y1, y1 + r), (x1, x1 + r, y1 + r, y2 - r), (x2 - r, x2, y1 + r, y2 - r)):
        auf('c_vert', 'N', *p, 0, 0.04, r=0.01)
    auf('dunkel', 'N', x1 + r - 0.005, x2 - r + 0.005, y1 + r - 0.005, y2 - r + 0.005, -0.004, 0.006, r=0)
    auf('c_vert', 'N', x1 + 0.1, x2 - 0.1, y1 - 0.012, y1 + 0.012, 0.035, 0.1, r=0.005)
    rohr('weiss', [(1.5, y1 + 0.02, Z1 + 0.07), (1.58, y1 + 0.02, Z1 + 0.075)], 0.007, seg=8); rohr('gelb', [(1.65, y1 + 0.02, Z1 + 0.075), (1.71, y1 + 0.02, Z1 + 0.066)], 0.007, seg=8)


def teekanne(x, y, z, q=1.0):
    """Gschel-Kanne, Tülle nach Osten."""
    dreh_bild('gzhel', [(0.05 * q, 0), (0.085 * q, 0.02 * q), (0.108 * q, 0.07 * q), (0.098 * q, 0.12 * q), (0.055 * q, 0.15 * q)], x, y, z, 24)
    dreh_bild('gzhel', [(0.058 * q, 0.149 * q), (0.05 * q, 0.165 * q), (0.02 * q, 0.18 * q)], x, y, z, 18); kugel('buch_blau', 0.014 * q, x, y + 0.19 * q, z, seg=10, ringe=6)
    from kit import schlauch
    schlauch('porzellan', [(x + 0.085 * q, y + 0.055 * q, z, 0.024 * q), (x + 0.14 * q, y + 0.085 * q, z, 0.017 * q), (x + 0.165 * q, y + 0.135 * q, z, 0.012 * q), (x + 0.19 * q, y + 0.16 * q, z, 0.011 * q)], seg=9)
    rohr('buch_blau', [(x - 0.088 * q, y + 0.12 * q, z), (x - 0.155 * q, y + 0.125 * q, z), (x - 0.155 * q, y + 0.05 * q, z), (x - 0.098 * q, y + 0.04 * q, z)], 0.009 * q, seg=7, rund=0.035 * q)


def glas_mit(x, y, z, inhalt, deckel):
    dreh(inhalt, [(0.05, 0), (0.054, 0.008), (0.054, 0.11), (0.046, 0.125)], x, y, z, 16); dreh(deckel, [(0.05, 0.122), (0.053, 0.126), (0.053, 0.148), (0.045, 0.152), (0, 0.153)], x, y, z, 16)
    dreh('papier', [(0.0545, 0.03), (0.055, 0.031), (0.055, 0.085), (0.0545, 0.086)], x, y, z, 16)


def wandbord():
    """Bord x 2,9 … 5,15 · Oberkante y 2,0."""
    x1, x2, y = 2.9, 5.15, 2.0
    kiste('c_vert', x1, y - 0.04, Z1 + 0.002, x2, y, Z1 + 0.27, r=0.008, seg=2)
    for x in (x1 + 0.2, 4.02, x2 - 0.2):
        rohr('messing', [(x, y - 0.045, Z1 + 0.22), (x, y - 0.2, Z1 + 0.02)], 0.008, seg=6); rohr('messing', [(x, y - 0.045, Z1 + 0.012), (x, y - 0.22, Z1 + 0.012)], 0.008, seg=6)
    teekanne(3.25, y + 0.001, Z1 + 0.14, 1.15)
    glas_mit(3.66, y, Z1 + 0.14, 's_marmelade', 'c_theke'); glas_mit(3.8, y, Z1 + 0.13, 's_saft', 'messing'); glas_mit(3.94, y, Z1 + 0.14, 's_marmelade', 'c_theke')
    from kit import scheibe, gruppe
    for x in (4.24, 4.5):                                                                               # zwei aufgestellte Gschel-Teller
        with gruppe((x, y + 0.115, Z1 + 0.07), 76, 'x'):
            scheibe('tellerrand', x, y + 0.115, Z1 + 0.07, 0.115)
    for i, x in enumerate((4.74, 4.84, 4.94, 5.04)):
        dreh('glas', [(0.028, 0), (0.03, 0.004), (0.036, 0.11), (0.034, 0.112), (0.027, 0.01), (0, 0.009)], x, y, Z1 + 0.13 + 0.03 * (i % 2), 14)


def uhr():
    """Gehäuse Mitte x 5,78 · y 2,32; Zifferblatt (r 0,185) zeichnet die App bei z −5,945."""
    x, y, r = 5.78, 2.32, 0.21
    rohr('messing', [(x + r * math.sin(i * math.pi / 16), y + r * math.cos(i * math.pi / 16), Z1 + 0.035) for i in range(33)], 0.024, seg=8)
    rohr('c_vert_d', [(x, y, Z1), (x, y, Z1 + 0.045)], r, seg=32)


def haengelampe(x, z, y):
    """Emaillierter Schirm, Unterkante auf y."""
    dreh('messing', [(0.05, 0), (0.05, 0.02), (0.02, 0.03)], x, H - 0.03, z, 14)
    rohr('dunkel', [(x, H - 0.02, z), (x, y + 0.25, z)], 0.005, seg=6); dreh('messing', [(0.03, 0.2), (0.034, 0.22), (0.02, 0.27), (0, 0.275)], x, y, z, 14)
    dreh('c_schirm', [(0.185, 0), (0.18, 0.015), (0.13, 0.12), (0.06, 0.185), (0.03, 0.205)], x, y, z, 28, offen=True, scharf=60)
    rohr('messing', [(x + 0.185 * math.sin(i * math.pi / 14), y, z + 0.185 * math.cos(i * math.pi / 14)) for i in range(29)], 0.005, seg=5)
    kugel('leuchte', 0.045, x, y + 0.07, z, seg=12, ringe=8)


def bilder():
    bild_wand('kofe', 'O', -4.5, 1.95, 0.5, 0.7, X2, rand=0.035); bild_wand('chai', 'O', -3.35, 1.95, 0.5, 0.7, X2, rand=0.035); bild_wand('moroz', 'O', -1.4, 1.95, 0.5, 0.7, X2, rand=0.035)
    bild_wand('moskva', 'S', 3.1, 1.95, 1.22, 0.7, Z2, rahmen='messing', rand=0.04)
    for z in (-3.92, -2.4, -0.7):                                                                       # Wandlampen
        rohr('messing', [(X2 - 0.002, 1.98, z), (X2 - 0.02, 1.98, z)], 0.045, seg=14); rohr('messing', [(X2 - 0.01, 1.98, z), (X2 - 0.12, 1.96, z), (X2 - 0.12, 2.03, z)], 0.008, rund=0.03)
        dreh('w_licht', [(0.045, 0), (0.075, 0.06), (0.08, 0.1), (0.07, 0.13)], X2 - 0.12, 2.03, z, 16)


def bau():
    from werkstatt import material
    material('w_licht', '#ffe4b4', leuchtet=1.25)
    waende(); fenster(); ladentuer(); kuechentuer(); kreidetafel(); wandbord(); uhr(); bilder()
    haengelampe(3.3, -2.25, 2.12)
    for x in (2.8, 3.75, 4.6):
        haengelampe(x, -4.45, 2.2)
    bild('matte', (0.12, 0.012, -0.55), (0.12, 0.012, -1.45), (0.74, 0.012, -1.45), (0.74, 0.012, -0.55), drehung=0)
    kiste('c_vert_d', 0.115, 0.0, -1.455, 0.745, 0.0105, -0.545, r=0.004)
