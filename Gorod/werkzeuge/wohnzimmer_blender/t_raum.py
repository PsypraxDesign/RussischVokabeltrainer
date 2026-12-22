"""Hülle: Parkett, Wände mit Vertäfelung und Tapete, Stuck, Fenster West mit Vorhängen und Heizkörper, Tür Süd, Kronleuchter, Schalter,
Steckdose, Familienfotos an der Südwand."""
import math

import bmesh
from mathutils import Vector

from kit import bild_wand
from werkstatt import fertig, flaeche, dreh, kiste, kugel, polster, rohr, vorhang, zylinder

X1, X2, Z1, Z2, H = 0.0, 6.4, -5.6, 0.0, 2.75
FE = (-3.75, -2.05, 0.85, 2.25)          # Fenster West: z1, z2, y1, y2
TU = (4.7, 5.5, 2.05)                    # Tür Süd: x1, x2, Höhe
VT = 0.92                                # Oberkante der Vertäfelung


def _wand(mat, wand, a1, a2, y1, y2, d=0.0):
    p = {'N': lambda a, y: (a, y, Z1 + d), 'S': lambda a, y: (a, y, Z2 - d), 'W': lambda a, y: (X1 + d, y, a), 'O': lambda a, y: (X2 - d, y, a)}[wand]
    n = Vector({'N': (0, 0, 1), 'S': (0, 0, -1), 'W': (1, 0, 0), 'O': (-1, 0, 0)}[wand])
    bm = bmesh.new()
    e = [Vector(p(*q)) for q in ((a1, y1), (a2, y1), (a2, y2), (a1, y2))]
    if (e[1] - e[0]).cross(e[2] - e[1]).dot(n) < 0:
        e.reverse()
    bm.faces.new([bm.verts.new(q) for q in e])
    fertig(bm, mat)


def _q(mat, wand, a1, a2, y1, y2, d1, d2, r=0.004, **kw):
    """Quader auf der Wand: d = Abstand von der Wandfläche in den Raum."""
    if wand == 'N':
        return kiste(mat, a1, y1, Z1 + d1, a2, y2, Z1 + d2, r=r, **kw)
    if wand == 'S':
        return kiste(mat, a1, y1, Z2 - d1, a2, y2, Z2 - d2, r=r, **kw)
    if wand == 'W':
        return kiste(mat, X1 + d1, y1, a1, X1 + d2, y2, a2, r=r, **kw)
    return kiste(mat, X2 - d1, y1, a1, X2 - d2, y2, a2, r=r, **kw)


def vertaefelung(wand, a1, a2):
    """Weiße Vertäfelung bis VT mit Fußleiste, Abschlussleiste und aufgesetzten Rahmen."""
    _wand('w_lack', wand, a1, a2, 0, VT)
    _q('w_lack', wand, a1, a2, 0, 0.11, -0.01, 0.02)
    _q('w_lack', wand, a1, a2, VT - 0.02, VT + 0.025, -0.01, 0.03)
    n = max(1, round((a2 - a1) / 0.75))
    b = (a2 - a1) / n
    for i in range(n):
        u, v, l = a1 + i * b + 0.09, a1 + (i + 1) * b - 0.09, 0.022
        if v - u < 0.15:
            continue
        for p in ((u, v, 0.2, 0.2 + l), (u, v, 0.8 - l, 0.8), (u, u + l, 0.2 + l, 0.8 - l), (v - l, v, 0.2 + l, 0.8 - l)):
            _q('w_lack', wand, *p, -0.005, 0.01, r=0.003)


def waende():
    flaeche('w_parkett', X1, Z1, X2, Z2, 0.0, laengs='x')
    flaeche('w_decke', X1, Z1, X2, Z2, H, unten=True)
    _wand('w_tapete_tv', 'N', X1, X2, 0, H); _q('w_lack', 'N', X1, X2, 0, 0.11, -0.01, 0.02)
    vertaefelung('O', Z1, Z2); _wand('w_tapete', 'O', Z1, Z2, VT, H)
    # West: Fenster
    a1, a2, y1, y2 = FE
    vertaefelung('W', Z1, a1); vertaefelung('W', a2, Z2)
    _wand('w_lack', 'W', a1, a2, 0, y1); _q('w_lack', 'W', a1, a2, 0, 0.11, -0.01, 0.02)
    for u, v, s, t in ((Z1, a1, VT, H), (a2, Z2, VT, H), (a1, a2, y2, H)):
        _wand('w_tapete', 'W', u, v, s, t)
    # Süd: Tür
    vertaefelung('S', X1, TU[0] - 0.08); vertaefelung('S', TU[1] + 0.08, X2)
    _wand('w_tapete', 'S', X1, TU[0], VT, H); _wand('w_tapete', 'S', TU[1], X2, VT, H); _wand('w_tapete', 'S', TU[0], TU[1], TU[2], H)
    # Stuck unter der Decke: zwei Stufen
    for wand, u, v in (('N', X1, X2), ('S', X1, X2), ('W', Z1 + 0.09, Z2 - 0.09), ('O', Z1 + 0.09, Z2 - 0.09)):
        _q('w_decke', wand, u, v, H - 0.045, H + 0.01, -0.01, 0.09, r=0.012, seg=2)
    for wand, u, v in (('N', X1, X2), ('S', X1, X2), ('W', Z1 + 0.05, Z2 - 0.05), ('O', Z1 + 0.05, Z2 - 0.05)):
        _q('w_decke', wand, u, v, H - 0.1, H - 0.043, -0.01, 0.05, r=0.012, seg=2)


def fenster():
    a1, a2, y1, y2 = FE
    L, t = 'w_lack', -0.2
    _q(L, 'W', a1 - 0.002, a1 + 0.02, y1, y2, t, 0.004, r=0); _q(L, 'W', a2 - 0.02, a2 + 0.002, y1, y2, t, 0.004, r=0); _q(L, 'W', a1, a2, y2 - 0.02, y2 + 0.002, t, 0.004, r=0)
    _q(L, 'W', a1 - 0.08, a1 + 0.003, y1, y2 + 0.08, -0.005, 0.022); _q(L, 'W', a2 - 0.003, a2 + 0.08, y1, y2 + 0.08, -0.005, 0.022); _q(L, 'W', a1 + 0.003, a2 - 0.003, y2 - 0.003, y2 + 0.08, -0.005, 0.022)
    m = (a1 + a2) / 2
    for u, v in ((a1 + 0.018, m - 0.004), (m + 0.004, a2 - 0.018)):                        # zwei Flügel
        for q in ((u, u + 0.055, y1, y2 - 0.018), (v - 0.055, v, y1, y2 - 0.018), (u + 0.055, v - 0.055, y1, y1 + 0.07), (u + 0.055, v - 0.055, y2 - 0.075, y2 - 0.018)):
            _q(L, 'W', *q, -0.14, -0.08)
        _q(L, 'W', u + 0.055, v - 0.055, 1.78, 1.81, -0.125, -0.09, r=0)
    rohr('messing', [(-0.075, 1.5, m + 0.03), (-0.05, 1.5, m + 0.03), (-0.05, 1.38, m + 0.03)], 0.008, rund=0.012)
    _q('w_lack', 'W', a1 - 0.1, a2 + 0.1, y1 - 0.04, y1, -0.2, 0.2, r=0.01, seg=2)          # Fensterbrett
    for z, h, fl in ((-3.5, 0.26, 0), (-2.32, 0.2, 1)):                                     # zwei Töpfe: Bogenhanf und Kaktus
        dreh('w_ton', [(0.05, 0), (0.07, 0.1), (0.078, 0.1), (0.078, 0.125), (0.066, 0.125), (0.064, 0.11), (0, 0.11)], 0.08, y1 + 0.001, z, 14)
        if fl:
            dreh('w_blatt', [(0.03, 0), (0.046, 0.04), (0.046, 0.12), (0.03, 0.17), (0, 0.18)], 0.08, y1 + 0.11, z, 10, scharf=30)
            kugel('w_plaid', 0.018, 0.08, y1 + 0.3, z, seg=8, ringe=5)
        else:
            for i in range(9):
                a, r = i * 2.4, 0.012 + 0.004 * i
                X, Z = 0.08 + math.sin(a) * r, z + math.cos(a) * r
                rohr('w_blatt', [(X, y1 + 0.1, Z), (X + math.sin(a) * 0.012, y1 + 0.11 + h * 0.6, Z + math.cos(a) * 0.012)], 0.013, seg=5)
                dreh('w_blatt', [(0.013, 0), (0.009, h * 0.3), (0, h * 0.5)], X + math.sin(a) * 0.012, y1 + 0.108 + h * 0.6, Z + math.cos(a) * 0.012, 5)


def vorhaenge():
    rohr('messing', [(0.17, 2.47, -4.36), (0.17, 2.47, -1.44)], 0.014, seg=10)
    for z in (-4.38, -1.42):
        kugel('messing', 0.032, 0.17, 2.47, z, seg=12, ringe=8)
    for z in (-4.0, -1.8):
        rohr('messing', [(0.0, 2.47, z), (0.17, 2.47, z)], 0.008, seg=6)
    vorhang('w_vorhang', -4.28, -3.66, 0.02, 2.455, 0.17, tiefe=0.09, falten=6, gerafft=0.34, zu=-1, ebene='z')
    vorhang('w_vorhang', -2.14, -1.56, 0.02, 2.455, 0.17, tiefe=0.09, falten=6, gerafft=0.34, zu=1, ebene='z')
    for u, v in ((-4.3, -3.88), (-1.96, -1.54)):                                            # Raffhalter
        kiste('messing', 0.105, 0.93, u, 0.235, 0.965, v, r=0.01)


def heizkoerper():
    z1, z2 = -3.5, -2.3
    for i in range(16):
        z = z1 + (z2 - z1) * i / 15
        kiste('w_lack', 0.035, 0.16, z - 0.028, 0.125, 0.7, z + 0.028, r=0.014)
    rohr('w_lack', [(0.08, 0.22, z1), (0.08, 0.22, z2)], 0.018, seg=8); rohr('w_lack', [(0.08, 0.64, z1), (0.08, 0.64, z2)], 0.018, seg=8)
    rohr('w_lack', [(0.08, 0.22, z2), (0.08, 0.22, z2 + 0.09), (0.08, 0.0, z2 + 0.09)], 0.012, rund=0.03)
    zylinder('w_lack', 0.024, 0.06, 0.08, 0.2, z2 + 0.09, 12)


def tuer():
    a1, a2, h = TU
    L = 'w_lack'
    _q(L, 'S', a1 - 0.09, a1 + 0.004, 0, h + 0.09, -0.01, 0.03, r=0.006); _q(L, 'S', a2 - 0.004, a2 + 0.09, 0, h + 0.09, -0.01, 0.03, r=0.006); _q(L, 'S', a1 + 0.004, a2 - 0.004, h - 0.004, h + 0.09, -0.01, 0.03, r=0.006)
    _q(L, 'S', a1, a2, 0.008, h, -0.03, 0.012, r=0.002)
    for y1, y2 in ((0.16, 0.86), (1.06, 1.92)):
        for u, v in ((a1 + 0.1, (a1 + a2) / 2 - 0.04), ((a1 + a2) / 2 + 0.04, a2 - 0.1)):
            _q(L, 'S', u, v, y1, y2, 0.008, 0.022, r=0.008)
            _q(L, 'S', u + 0.05, v - 0.05, y1 + 0.05, y2 - 0.05, 0.02, 0.03, r=0.008)
    x = a1 + 0.075
    _q('messing', 'S', x - 0.022, x + 0.022, 0.92, 1.14, 0.01, 0.018)
    rohr('messing', [(x, 1.05, -0.01), (x, 1.05, -0.065), (x + 0.12, 1.05, -0.065)], 0.009, rund=0.02)


def kleinkram():
    _q('w_lack', 'S', 4.44, 4.53, 1.1, 1.19, 0.0, 0.012); _q('weiss', 'S', 4.455, 4.515, 1.115, 1.175, 0.01, 0.018, r=0.003)      # Schalter
    _q('w_lack', 'O', -4.94, -4.85, 0.26, 0.35, 0.0, 0.022); rohr('weiss', [(6.381, 0.305, -4.895), (6.374, 0.305, -4.895)], 0.03, seg=14)
    for dz in (-0.011, 0.011):
        rohr('dunkel', [(6.376, 0.305, -4.895 + dz), (6.3725, 0.305, -4.895 + dz)], 0.004, seg=6)
    for feld, x, b, h in (('foto0', 2.45, 0.32, 0.4), ('foto2', 3.2, 0.5, 0.4), ('foto1', 3.95, 0.32, 0.4)):
        bild_wand(feld, 'S', x, 1.6, b, h, Z2, rahmen='w_nuss_dunkel', rand=0.035)


def kronleuchter():
    x, z = 3.2, -2.55
    dreh('messing', [(0.0, 0), (0.045, 0.012), (0.07, 0.035), (0.07, 0.05)], x, 2.7, z, 16)
    rohr('messing', [(x, 2.7, z), (x, 2.42, z)], 0.008)
    dreh('messing', [(0, 0), (0.018, 0.01), (0.03, 0.03), (0.018, 0.05), (0.045, 0.08), (0.055, 0.11), (0.03, 0.15), (0.018, 0.2), (0.012, 0.26)], x, 2.17, z, 14, scharf=60)
    for i in range(6):
        a = i * math.pi / 3
        s, c = math.sin(a), math.cos(a)
        rohr('messing', [(x + s * 0.03, 2.27, z + c * 0.03), (x + s * 0.17, 2.2, z + c * 0.17), (x + s * 0.34, 2.22, z + c * 0.34), (x + s * 0.34, 2.3, z + c * 0.34)], 0.007, seg=6, rund=0.06)
        dreh('messing', [(0.012, 0), (0.035, 0.01), (0.03, 0.02)], x + s * 0.34, 2.29, z + c * 0.34, 10)
        dreh('w_schirm', [(0.028, 0), (0.06, 0.03), (0.072, 0.075), (0.066, 0.115), (0.05, 0.12)], x + s * 0.34, 2.31, z + c * 0.34, 14)


def bau():
    waende(); fenster(); vorhaenge(); heizkoerper(); tuer(); kleinkram(); kronleuchter()
