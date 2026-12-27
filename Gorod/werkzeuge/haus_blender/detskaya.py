"""Kinderzimmer (Modul detskaya), 4,8 × 4,4 m: Etagenbett an der Westwand, Fenster mit Maltisch im Norden, Puppenhaus in der Nordost-
ecke, Spielzeugregal im Osten, Eisenbahn auf dem Spielteppich in der Mitte, Tür im Süden."""
import math

import bmesh

import kit
import stoffe
import werkstatt as w
from kit import (Raum, aufhellung, bild, ding, dreh, dreh_bild, kiste, kugel, material, rohr, schlauch, teppich, tischlampe, topfpflanze,
                 zylinder)

AUGEN = [(0.35, -4.1, 4.5, -0.3)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
FLAECHEN = kit.flaechen_json


def dreieck(mat, a, b, c):
    bm = bmesh.new()
    bm.faces.new([bm.verts.new(p) for p in (a, b, c)])
    w.fertig(bm, mat)


def bau():
    stoffe.alles(); kit.tafel('detskaya')
    material('de_wand', '#cfe0ee', 'sterne', 1.0, glanz=0.05, rau=0.9, laengs=False)
    material('de_gelb', '#f2c23c', glanz=0.45, rau=0.4)
    material('de_rot', '#d0473b', glanz=0.45, rau=0.4)
    material('de_blau', '#3b6fb0', glanz=0.45, rau=0.4)
    material('de_mint', '#8cc4ae', glanz=0.3, rau=0.5)
    material('de_dach', '#b5503f', glanz=0.2, rau=0.6)
    r = Raum(4.8, 4.4, 2.7, waende={'N': 'de_wand', 'O': 'de_wand', 'S': 'h_wand', 'W': 'de_wand'}, fenster=[('N', 1.9, 3.3, 0.95, 2.15)],
             tueren=[('S', 0.55, 1.45, 2.05)], namen={'stena': 'oboi'})
    r.heizung('W', -1.55, -0.55); r.vorhaenge('N', 1.9, 3.3, 'h_senf', y2=2.34, breit=0.34)
    r.schalter('S', 1.7); r.steckdose('N', 1.3)
    etagenbett(); maltisch(); puppenhaus(); regal_ost(); eisenbahn(); spielsachen(); wandschmuck(r); ecke_sued()
    teppich('teppich', 0.95, -3.15, 3.85, -0.9)
    kit.deckenlampe(2.4, -2.2, 2.7, r=0.3, watt=32); aufhellung(r, 22)


def etagenbett():
    x1, x2, z1, z2 = 0.02, 0.96, -4.38, -2.4
    with ding('krovat', von=(1.8, -2.9)):                                            # vier Pfosten
        for x in (x1, x2 - 0.06):
            for z in (z1, z2 - 0.06):
                kiste('h_eiche', x, 0, z, x + 0.06, 1.75, z + 0.06, r=0.012, seg=2)
    for y in (0.26, 1.2):
        with ding('krovat', von=(1.8, -2.9)):
            kiste('h_eiche', x1 + 0.06, y, z1 + 0.01, x2 - 0.06, y + 0.12, z1 + 0.05, r=0.008)
            kiste('h_eiche', x1 + 0.06, y, z2 - 0.05, x2 - 0.06, y + 0.12, z2 - 0.01, r=0.008)
            kiste('h_eiche', x2 - 0.04, y, z1 + 0.06, x2, y + 0.12, z2 - 0.06, r=0.008)
            kiste('h_eiche', x1, y, z1 + 0.06, x1 + 0.04, y + 0.12, z2 - 0.06, r=0.008)
    with ding('krovat', von=(1.8, -2.9)):                                            # Geländer oben
        kiste('h_eiche', x2 - 0.035, 1.5, z1 + 0.06, x2 - 0.01, 1.57, z2 - 0.62, r=0.008)
        for k in range(5):
            z = z1 + 0.1 + k * 0.3
            kiste('h_eiche', x2 - 0.033, 1.3, z, x2 - 0.012, 1.52, z + 0.04, r=0.004)
    for y, stoff in ((0.34, 'h_blau'), (1.28, 'h_rosa')):
        with ding('krovat', von=(1.8, -2.9), frei=True):
            w.polster('h_waesche', x1 + 0.05, y, z1 + 0.06, x2 - 0.05, y + 0.14, z2 - 0.06, r=0.05)
        with ding('odeyalo', von=(1.8, -2.9), frei=True):
            w.polster(stoff, x1 + 0.04, y + 0.09, z1 + 0.62, x2 - 0.015, y + 0.2, z2 - 0.06, r=0.06, rippen=4, achse='z', tief=0.012)
            w.polster('h_waesche', x1 + 0.045, y + 0.155, z1 + 0.55, x2 - 0.02, y + 0.232, z1 + 0.76, r=0.03)
        with ding('podushka', von=(1.8, -2.9), frei=True):
            w.polster('h_waesche', x1 + 0.17, y + 0.12, z1 + 0.11, x2 - 0.17, y + 0.27, z1 + 0.48, r=0.07, wulst=0.025)
    with ding('lesenka', von=(1.9, -2.4), frei=True):                                # Leiter am Fußende, vorn
        for z in (z2 - 0.5, z2 - 0.14):
            rohr('h_eiche', [(x2 + 0.16, 0.0, z), (x2 + 0.01, 1.55, z)], 0.022, seg=8)
        for k in range(1, 6):
            y = k * 0.24
            rohr('h_eiche', [(x2 + 0.16 - 0.15 * y / 1.55, y, z2 - 0.5), (x2 + 0.16 - 0.15 * y / 1.55, y, z2 - 0.14)], 0.018, seg=8)
    teddy(0.5, 1.485, -2.75, 1.0)


def teddy(x, y, z, s=1.0):
    with ding('mishka', von=(1.8, -2.9), frei=True):
        kugel('h_fell', 0.1 * s, x, y + 0.1 * s, z, sy=1.15, seg=14, ringe=9)
        kugel('h_fell', 0.085 * s, x + 0.01 * s, y + 0.29 * s, z, seg=14, ringe=9)
        for d in (-0.062, 0.062):
            kugel('h_fell', 0.032 * s, x + 0.01 * s, y + 0.365 * s, z + d * s, seg=10, ringe=6)
            schlauch('h_fell', [(x + 0.02 * s, y + 0.16 * s, z + d * 1.3 * s, 0.038 * s), (x + 0.09 * s, y + 0.1 * s, z + d * 1.9 * s, 0.032 * s)], seg=8)
            schlauch('h_fell', [(x + 0.04 * s, y + 0.045 * s, z + d * s, 0.042 * s), (x + 0.16 * s, y + 0.04 * s, z + d * 1.4 * s, 0.038 * s)], seg=8)
            kugel('dunkel', 0.011 * s, x + 0.084 * s, y + 0.305 * s, z + d * 0.45 * s, seg=6, ringe=4)
        kugel('h_creme', 0.035 * s, x + 0.078 * s, y + 0.27 * s, z, seg=10, ringe=6); kugel('dunkel', 0.012 * s, x + 0.113 * s, y + 0.278 * s, z, seg=6, ringe=4)
        schlauch('h_rot', [(x + 0.08 * s, y + 0.205 * s, z - 0.04 * s, 0.018 * s), (x + 0.092 * s, y + 0.2 * s, z, 0.028 * s), (x + 0.08 * s, y + 0.205 * s, z + 0.04 * s, 0.018 * s)], seg=7)


def maltisch():
    x1, x2, z1, z2 = 2.0, 3.2, -4.2, -3.66
    with ding('stol', von=(2.6, -2.7)):
        kiste('h_eiche', x1, 0.52, z1, x2, 0.56, z2, r=0.015, seg=2)
    with ding('stol', von=(2.6, -2.7)):
        for x in (x1 + 0.05, x2 - 0.09):
            for z in (z1 + 0.05, z2 - 0.09):
                kiste('h_eiche', x, 0, z, x + 0.04, 0.522, z + 0.04, r=0.008)
    for x, m, z in ((2.28, 'de_rot', -3.43), (2.92, 'de_blau', -3.5)):
        with ding('stulchik', von=(x, -2.6)):
            kiste(m, x - 0.15, 0.3, z - 0.14, x + 0.15, 0.335, z + 0.14, r=0.012, seg=2)
            for dx in (-0.13, 0.1):
                for dz in (-0.12, 0.09):
                    kiste(m, x + dx, 0, z + dz, x + dx + 0.03, 0.305, z + dz + 0.03, r=0.005)
        with ding('stulchik', von=(x, -2.6), frei=True):
            for dx in (-0.13, 0.1):
                kiste(m, x + dx, 0.33, z + 0.11, x + dx + 0.03, 0.68, z + 0.14, r=0.005)
            kiste(m, x - 0.14, 0.55, z + 0.108, x + 0.14, 0.67, z + 0.13, r=0.012)
    with ding('bumaga', von=(2.6, -2.7), frei=True):
        kiste('h_papier', 2.25, 0.561, -3.98, 2.58, 0.564, -3.74, r=0)
        kiste('h_papier', 2.02, 0.561, -3.9, 2.24, 0.57, -3.72, r=0)
    with ding('risunok', von=(2.6, -2.7), frei=True):                                # Zeichnung auf dem Tisch
        bild('zeich_kot', (2.62, 0.565, -3.72), (2.88, 0.565, -3.72), (2.88, 0.565, -3.97), (2.62, 0.565, -3.97))
    with ding('karandashi', von=(2.6, -2.7), frei=True):
        zylinder('de_mint', 0.04, 0.09, 2.14, 0.56, -4.1, 14)
        for i, m in enumerate(('de_rot', 'de_gelb', 'de_blau', 'h_gruen', 'h_rost')):
            a = i * 1.26
            rohr(m, [(2.14 + 0.012 * math.cos(a), 0.6, -4.1 + 0.012 * math.sin(a)), (2.14 + 0.05 * math.cos(a), 0.73, -4.1 + 0.05 * math.sin(a))], 0.0075, seg=6)
        for i, m in enumerate(('de_rot', 'de_blau', 'de_gelb')):
            rohr(m, [(2.3 + i * 0.055, 0.572, -3.72), (2.36 + i * 0.06, 0.572, -3.86)], 0.0085, seg=6)
    with ding('kraski', von=(2.6, -2.7), frei=True):
        kiste('weiss', 2.9, 0.561, -4.12, 3.14, 0.578, -3.98, r=0.006)
        for i, m in enumerate(('de_rot', 'de_gelb', 'de_blau', 'h_gruen', 'h_rost', 'dunkel', 'de_mint', 'h_rosa')):
            zylinder(m, 0.022, 0.008, 2.93 + (i % 4) * 0.06, 0.577, -4.085 + (i // 4) * 0.07, 10)
    with ding('kraski', von=(2.6, -2.7), frei=True):
        dreh('glas' if 'glas' in w.MAT else 'weiss', [(0.028, 0), (0.033, 0.09), (0.03, 0.09), (0.026, 0.006)], 3.07, 0.561, -3.8, 14)
        rohr('h_holz', [(3.07, 0.58, -3.8), (3.1, 0.75, -3.78)], 0.006, seg=6); kugel('de_blau', 0.011, 3.103, 0.762, -3.779, sy=1.6, seg=8, ringe=5)


def puppenhaus():
    x1, x2, z1, z2 = 3.72, 4.64, -4.38, -4.02
    with ding('domik', von=(3.4, -3.0)):
        kiste('h_eiche', x1 - 0.04, 0, z1, x2 + 0.04, 0.32, z2 + 0.06, r=0.012)          # Sockelbank
    with ding('domik', von=(3.4, -3.0), frei=True):
        kiste('h_creme', x1, 0.32, z1, x2, 1.14, z1 + 0.025, r=0)
        for x in (x1, x2 - 0.025):
            kiste('de_gelb', x, 0.32, z1 + 0.025, x + 0.025, 1.14, z2, r=0.004)
        for y in (0.32, 0.72, 1.12):
            kiste('h_eiche', x1 + 0.02, y, z1 + 0.025, x2 - 0.02, y + 0.022, z2 - 0.004, r=0.003)
        kiste('de_gelb', 4.17, 0.342, z1 + 0.025, 4.19, 1.12, z2 - 0.03, r=0.002)
        for x, y, m in ((3.95, 0.742, 'h_rosa'), (4.41, 0.342, 'de_mint'), (3.95, 0.342, 'h_blau'), (4.41, 0.742, 'h_senf')):
            kiste(m, x - 0.17, y + 0.01, z1 + 0.027, x + 0.17, y + 0.34, z1 + 0.033, r=0)
        # Möbelchen
        kiste('de_rot', 3.82, 0.342, -4.28, 4.07, 0.43, -4.14, r=0.02); kiste('de_rot', 3.82, 0.43, -4.3, 4.07, 0.5, -4.26, r=0.015)
        kiste('h_holz', 4.33, 0.45, -4.27, 4.53, 0.47, -4.12, r=0.004)
        for x in (4.35, 4.5):
            kiste('h_holz', x, 0.342, -4.2, x + 0.02, 0.45, -4.18, r=0)
        kiste('h_holz', 3.84, 0.742, -4.34, 4.1, 0.82, -4.12, r=0.008); w.polster('h_waesche', 3.85, 0.81, -4.33, 4.09, 0.85, -4.13, r=0.015, fein=1)
        kiste('h_holz', 4.3, 0.742, -4.34, 4.55, 1.02, -4.26, r=0.006)
    with ding('domik', von=(3.4, -3.0), frei=True):                                   # Dach
        v, h = z2 + 0.02, z1
        a, b, s = (x1 - 0.07, 1.13), (x2 + 0.07, 1.13), ((x1 + x2) / 2, 1.55)
        dreieck('de_gelb', (a[0] + 0.07, a[1], v - 0.02), (b[0] - 0.07, b[1], v - 0.02), (s[0], s[1] - 0.05, v - 0.02))
        for p, q in ((a, s), (s, b)):
            bm = bmesh.new()
            e = [(p[0], p[1], v), (q[0], q[1], v), (q[0], q[1], h), (p[0], p[1], h)]
            bm.faces.new([bm.verts.new(c) for c in e]); w.fertig(bm, 'de_dach')
        rohr('h_lack', [(a[0], a[1], v), (s[0], s[1], v), (b[0], b[1], v)], 0.014, seg=8)
        kiste('h_lack', s[0] - 0.08, 1.2, v - 0.02, s[0] + 0.08, 1.35, v - 0.008, r=0.004); kiste('de_blau', s[0] - 0.062, 1.215, v - 0.01, s[0] - 0.006, 1.335, v - 0.002, r=0); kiste('de_blau', s[0] + 0.006, 1.215, v - 0.01, s[0] + 0.062, 1.335, v - 0.002, r=0)
    # Puppe sitzt vor dem Haus
    puppe(3.66, 0.0, -3.72)


def puppe(x, y, z):
    with ding('kukla', von=(3.2, -2.6), frei=True):
        dreh('h_rot', [(0.13, 0.02), (0.11, 0.07), (0.06, 0.22), (0.045, 0.26), (0, 0.262)], x, y, z, 18)
        for d in (-0.035, 0.035):
            schlauch('h_creme', [(x + d, 0.04, z + 0.04, 0.024), (x + d * 1.6, 0.03, z + 0.2, 0.021)], seg=8)
            kugel('dunkel', 0.028, x + d * 1.7, 0.035, z + 0.215, sy=0.9, seg=8, ringe=5)
            schlauch('h_creme', [(x + d * 1.3, 0.23, z, 0.018), (x + d * 3, 0.13, z + 0.07, 0.015)], seg=7)
        kugel('h_creme', 0.075, x, 0.34, z, seg=14, ringe=10)
        kugel('h_rost', 0.082, x, 0.362, z - 0.018, sy=0.95, seg=14, ringe=9)
        for d in (-0.085, 0.085):
            schlauch('h_rost', [(x + d, 0.36, z, 0.03), (x + d * 1.3, 0.29, z + 0.02, 0.026), (x + d * 1.25, 0.23, z + 0.03, 0.012)], seg=7)
            kugel('de_blau', 0.018, x + d * 1.15, 0.33, z + 0.02, seg=8, ringe=5)
        for d in (-0.026, 0.026):
            kugel('dunkel', 0.01, x + d, 0.348, z + 0.07, seg=6, ringe=4)
        rohr('h_rot', [(x - 0.018, 0.318, z + 0.07), (x, 0.31, z + 0.074), (x + 0.018, 0.318, z + 0.07)], 0.004, seg=5)


def regal_ost():
    x1, x2, z1, z2 = 4.43, 4.775, -3.5, -2.0
    h = []
    for y in (0.0, 0.492, 0.985, 1.478):                                              # Böden zwischen die Wangen gesetzt
        with ding('polka', von=(3.4, -2.6), frei=y > 0.3, plus=0.002):
            kiste('h_weissholz', x1 + 0.003, y, z1 + 0.024, x2 - 0.008, y + 0.022, z2 - 0.024, r=0.003)
        h.append(y + 0.022)
    for z in (z1, z2 - 0.022):
        with ding('polka', von=(3.4, -2.6), plus=0.002):
            kiste('h_weissholz', x1, 0.0, z, x2, 1.5, z + 0.022, r=0.003)
    with ding('polka', von=(3.4, -2.6), plus=0.0):
        kiste('h_weissholz', x2 - 0.006, 0.004, z1 + 0.026, x2 - 0.001, 1.496, z2 - 0.026, r=0)
    with ding('knigi', von=(3.4, -2.7), frei=True):
        kit.buecher(z1 + 0.06, z1 + 0.72, h[1], 4.76, tief=0.2, hoch=0.3, achse='z', saat=4, wort='knigi')
        kiste('h_buch_rot', 4.52, h[1], -2.55, 4.74, h[1] + 0.035, -2.25, r=0.002); kiste('h_buch_ocker', 4.54, h[1] + 0.036, -2.53, 4.72, h[1] + 0.066, -2.27, r=0.002)
    with ding('knigi', von=(3.4, -2.7), frei=True):                                  # ein Bilderbuch steht vorn
        bild('buch1', (4.47, h[1] + 0.068, -2.5), (4.47, h[1] + 0.068, -2.27), (4.49, h[1] + 0.31, -2.27), (4.49, h[1] + 0.31, -2.5))
    with ding('mashinka', von=(3.4, -2.7), frei=True):
        auto(4.6, h[0], -3.15, 'de_rot'); auto(4.6, h[0], -2.75, 'de_blau')
    with ding('robot', von=(3.4, -2.7), frei=True):
        x, y, z = 4.6, h[2], -3.2
        for d in (-0.035, 0.035):
            kiste('kunststoff_grau', x - 0.03, y, z + d - 0.022, x + 0.03, y + 0.07, z + d + 0.022, r=0.006)
        kiste('de_mint', x - 0.05, y + 0.07, z - 0.07, x + 0.05, y + 0.22, z + 0.07, r=0.012)
        kiste('kunststoff_grau', x - 0.045, y + 0.23, z - 0.055, x + 0.045, y + 0.33, z + 0.055, r=0.012)
        for d in (-0.025, 0.025):
            kugel('de_gelb', 0.014, x - 0.046, y + 0.29, z + d, seg=8, ringe=5)
        for d in (-0.09, 0.09):
            rohr('kunststoff_grau', [(x, y + 0.19, z + d * 0.85), (x - 0.02, y + 0.1, z + d)], 0.016, seg=7)
        rohr('dunkel', [(x, y + 0.33, z), (x, y + 0.38, z)], 0.004, seg=5); kugel('de_rot', 0.016, x, y + 0.39, z, seg=8, ringe=5)
    with ding('globus', von=(3.4, -2.7), frei=True):
        x, y, z = 4.6, 1.5, -2.4
        zylinder('h_holz', 0.085, 0.022, x, y, z, 20); rohr('messing', [(x, y + 0.02, z), (x, y + 0.08, z)], 0.01, seg=8)
        dreh_bild('globus', _kugelprofil(0.13), x, y + 0.2, z, seg=28, blick=-90)
        rohr('messing', [(x - 0.0, y + 0.07 + 0.13 * (1 - math.cos(a)), z + 0.142 * math.sin(a)) for a in [i * math.pi / 10 for i in range(11)]], 0.006, seg=6)
    with ding('samolyot', von=(3.4, -2.7), frei=True):                               # Flieger oben auf dem Regal
        x, y, z = 4.6, 1.55, -3.15
        schlauch('de_gelb', [(x, y + 0.05, z - 0.2, 0.02), (x, y + 0.055, z - 0.1, 0.045), (x, y + 0.055, z + 0.1, 0.038), (x, y + 0.065, z + 0.2, 0.012)], seg=10)
        kiste('de_rot', x - 0.12, y + 0.05, z - 0.09, x + 0.12, y + 0.064, z - 0.01, r=0.006)
        kiste('de_rot', x - 0.06, y + 0.06, z + 0.13, x + 0.06, y + 0.072, z + 0.19, r=0.004); kiste('de_rot', x - 0.006, y + 0.064, z + 0.135, x + 0.006, y + 0.14, z + 0.185, r=0.004)
        kiste('dunkel', x - 0.006, y + 0.015, z - 0.225, x + 0.006, y + 0.095, z - 0.212, r=0.002)
        for d in (-0.04, 0.04):
            zylinder('dunkel', 0.018, 0.015, x + d, y - 0.04, z - 0.07, 10); rohr('kunststoff_grau', [(x + d, y - 0.03, z - 0.07), (x + d * 0.6, y + 0.03, z - 0.07)], 0.005, seg=5)
    with ding('slon', von=(3.3, -1.9), frei=True):
        elefant(4.25, 0.0, -1.75)


def _kugelprofil(r, n=10):
    return [(r * math.sin(math.pi * i / n), -r * math.cos(math.pi * i / n)) for i in range(n + 1)]


def auto(x, y, z, m):
    kiste(m, x - 0.06, y + 0.03, z - 0.12, x + 0.06, y + 0.09, z + 0.12, r=0.022, seg=2)
    kiste(m, x - 0.052, y + 0.085, z - 0.05, x + 0.052, y + 0.15, z + 0.065, r=0.03, seg=2)
    kiste('glas_dunkel' if 'glas_dunkel' in w.MAT else 'dunkel', x - 0.054, y + 0.1, z - 0.035, x + 0.054, y + 0.132, z + 0.05, r=0.008)
    for dz in (-0.075, 0.075):
        rohr('dunkel', [(x - 0.075, y + 0.032, z + dz), (x + 0.075, y + 0.032, z + dz)], 0.03, seg=12)


def elefant(x, y, z):
    """Plüschelefant sitzt, schaut nach Westen."""
    kugel('h_grau', 0.17, x, y + 0.17, z, sy=1.05, seg=18, ringe=12)
    kugel('h_grau', 0.13, x - 0.05, y + 0.42, z, seg=18, ringe=12)
    schlauch('h_grau', [(x - 0.15, y + 0.41, z, 0.055), (x - 0.24, y + 0.33, z, 0.036), (x - 0.27, y + 0.24, z, 0.028), (x - 0.31, y + 0.23, z, 0.025)], seg=10)
    for s in (-1, 1):
        schlauch('h_grau', [(x - 0.04, y + 0.45, z + s * 0.1, 0.05), (x - 0.03, y + 0.44, z + s * 0.19, 0.095), (x - 0.02, y + 0.42, z + s * 0.25, 0.04)], seg=10, flach=0.3)
        kugel('dunkel', 0.014, x - 0.172, y + 0.45, z + s * 0.05, seg=8, ringe=5)
        schlauch('h_grau', [(x - 0.08, y + 0.07, z + s * 0.09, 0.066), (x - 0.24, y + 0.06, z + s * 0.14, 0.058)], seg=10)
        kugel('h_rosa', 0.038, x - 0.265, y + 0.06, z + s * 0.146, sy=1, seg=10, ringe=6)
        schlauch('h_grau', [(x - 0.07, y + 0.27, z + s * 0.12, 0.042), (x - 0.16, y + 0.17, z + s * 0.17, 0.035)], seg=8)


def eisenbahn():
    xm, zm, a, b = 2.3, -2.0, 0.85, 0.56
    y = 0.014

    def p(t, d=0.0):
        return (xm + (a + d) * math.cos(t), zm + (b + d) * math.sin(t))
    with ding('poezd', von=(2.4, -0.7), frei=True, plus=0.004):                       # Gleisoval mit Schwellen
        for d in (-0.045, 0.045):
            pts = [(p(i * math.tau / 40, d)[0], y + 0.016, p(i * math.tau / 40, d)[1]) for i in range(41)]
            rohr('kunststoff_grau', pts, 0.007, seg=5)
    for i in range(30):
        t = i * math.tau / 30
        with ding('poezd', von=(2.4, -0.7), frei=True, plus=0.0):
            x0, z0 = p(t, -0.075); x3, z3 = p(t, 0.075)
            rohr('h_holz_dunkel', [(x0, y + 0.006, z0), (x3, y + 0.006, z3)], 0.011, seg=5)
    farben = [('de_rot', True), ('de_blau', False), ('de_gelb', False)]
    for k, (m, lok) in enumerate(farben):
        t = math.pi / 2 - 0.05 + k * 0.27                                             # vorn (Süden), fährt nach Westen
        x, z = p(t)
        tx, tz = -a * math.sin(t), b * math.cos(t)
        grad = math.degrees(math.atan2(-tz, tx))
        with ding('poezd', von=(2.4, -0.7), frei=True):
            with kit.gruppe((x, 0, z), grad):
                kiste(m, x - 0.09, y + 0.05, z - 0.055, x + 0.09, y + 0.1, z + 0.055, r=0.01)
                if lok:
                    rohr(m, [(x - 0.01, y + 0.135, z), (x + 0.09, y + 0.135, z)], 0.045, seg=14)
                    kiste(m, x - 0.09, y + 0.09, z - 0.052, x - 0.01, y + 0.21, z + 0.052, r=0.008)
                    kiste('dunkel', x - 0.098, y + 0.21, z - 0.06, x + 0.0, y + 0.228, z + 0.06, r=0.005)
                    zylinder('dunkel', 0.018, 0.06, x + 0.06, y + 0.17, z, 12)
                    for s in (-0.053, 0.053):
                        kiste('glas_dunkel' if 'glas_dunkel' in w.MAT else 'dunkel', x - 0.072, y + 0.13, z + s - 0.002, x - 0.028, y + 0.185, z + s + 0.002, r=0)
                else:
                    kiste(m, x - 0.078, y + 0.1, z - 0.05, x + 0.078, y + 0.18, z + 0.05, r=0.012)
                    kiste('h_lack', x - 0.082, y + 0.18, z - 0.055, x + 0.082, y + 0.195, z + 0.055, r=0.006)
                    for q in (-0.045, 0.02):
                        for s in (-0.0505, 0.0505):
                            kiste('h_lack', x + q, y + 0.12, z + s - 0.002, x + q + 0.028, y + 0.16, z + s + 0.002, r=0)
                for dx in (-0.055, 0.055):
                    rohr('dunkel', [(x + dx, y + 0.045, z - 0.066), (x + dx, y + 0.045, z + 0.066)], 0.026, seg=10)


def spielsachen():
    with ding('myach', von=(1.5, -0.8), frei=True):
        dreh_bild('ball', _kugelprofil(0.15, 12), 1.55, 0.162, -1.45, seg=28, blick=25)
    # Bauklötze: Turm auf dem Teppich
    with ding('kubiki', von=(3.4, -1.0), frei=True):
        def klotz(x, y, z, f, m, g=0.11, grad=0):
            with kit.gruppe((x, 0, z), grad):
                kiste(m, x - g / 2, y, z - g / 2, x + g / 2, y + g, z + g / 2, r=0.008)
                if f:
                    h = g / 2 - 0.006
                    bild(f, (x - h, y + 0.006, z + g / 2 + 0.002), (x + h, y + 0.006, z + g / 2 + 0.002), (x + h, y + g - 0.006, z + g / 2 + 0.002), (x - h, y + g - 0.006, z + g / 2 + 0.002))
        klotz(3.25, 0.013, -1.55, 'kub_a', 'de_rot', grad=4)
        klotz(3.38, 0.013, -1.57, 'kub_b', 'de_blau', grad=-8)
        klotz(3.31, 0.124, -1.56, 'kub_v', 'de_gelb', grad=12)
        klotz(3.32, 0.235, -1.56, 'kub_a', 'de_mint', g=0.095, grad=-6)
        klotz(3.55, 0.013, -1.35, 'kub_v', 'h_creme', grad=32)
        klotz(3.14, 0.013, -1.28, 'kub_b', 'de_gelb', grad=-24)
        dreh('de_rot', [(0.07, 0), (0, 0.12)], 3.32, 0.33, -1.56, 4)
    with ding('loshadka', von=(3.3, -1.0), frei=False):
        loshadka(4.2, -0.72)
    with ding('puf', von=(1.6, -1.9)):
        dreh('h_gruen', [(0.24, 0), (0.33, 0.07), (0.33, 0.2), (0.26, 0.32), (0.13, 0.38), (0, 0.36)], 0.5, 0.0, -2.05, 24)


def loshadka(x, z):
    """Schaukelpferd, schaut nach Westen."""
    for s in (-0.13, 0.13):
        rohr('de_rot', [(x - 0.46 + 0.92 * i / 12, 0.02 + 0.5 * (i / 12 - 0.5) ** 2, z + s) for i in range(13)], 0.022, seg=8)
        for dx in (-0.2, 0.2):
            rohr('h_eiche', [(x + dx * 1.25, 0.05, z + s), (x + dx * 0.75, 0.4, z + s * 0.6)], 0.028, seg=8)
    rohr('h_holz', [(x, 0.04, z - 0.13), (x, 0.04, z + 0.13)], 0.015, seg=6)
    schlauch('h_eiche', [(x - 0.23, 0.45, z, 0.08), (x - 0.14, 0.46, z, 0.12), (x + 0.1, 0.45, z, 0.115), (x + 0.22, 0.46, z, 0.085)], seg=14)
    schlauch('h_eiche', [(x - 0.19, 0.47, z, 0.085), (x - 0.29, 0.65, z, 0.06), (x - 0.31, 0.75, z, 0.056)], seg=12)
    schlauch('h_eiche', [(x - 0.27, 0.76, z, 0.062), (x - 0.38, 0.72, z, 0.052), (x - 0.47, 0.67, z, 0.038)], seg=12)
    for s in (-0.04, 0.04):
        dreh('h_eiche', [(0.022, 0), (0, 0.07)], x - 0.29, 0.8, z + s, 8)
        kugel('dunkel', 0.012, x - 0.355, 0.755, z + s * 1.35, seg=8, ringe=5)
    schlauch('h_holz_dunkel', [(x - 0.26, 0.82, z, 0.028), (x - 0.22, 0.72, z, 0.038), (x - 0.19, 0.6, z, 0.034), (x - 0.14, 0.53, z, 0.016)], seg=8)
    schlauch('h_holz_dunkel', [(x + 0.24, 0.49, z, 0.03), (x + 0.33, 0.44, z, 0.045), (x + 0.37, 0.3, z, 0.02)], seg=8)
    w.polster('h_rot', x - 0.08, 0.545, z - 0.085, x + 0.1, 0.6, z + 0.085, r=0.02, fein=2)
    rohr('h_holz', [(x - 0.33, 0.74, z - 0.11), (x - 0.33, 0.74, z + 0.11)], 0.012, seg=6)


def wandschmuck(r):
    with ding('flazhki', frei=True):                                                  # Wimpelkette an Nord- und Westwand
        farben = ('de_rot', 'de_gelb', 'de_blau', 'de_mint', 'h_rosa')

        def kette(p0, p1, n, innen, durch=0.14):
            def p(t):
                return (p0[0] + (p1[0] - p0[0]) * t + innen[0], p0[1] - durch * 4 * t * (1 - t), p0[2] + (p1[2] - p0[2]) * t + innen[1])
            rohr('dunkel', [p(i / 16) for i in range(17)], 0.004, seg=4)
            for i in range(n):
                a, b = p((i + 0.12) / n), p((i + 0.88) / n)
                m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 0.17, (a[2] + b[2]) / 2)
                dreieck(farben[i % 5], a, m, b)
        kette((0.05, 2.55, -4.4), (1.45, 2.55, -4.4), 7, (0, 0.025))
        kette((3.75, 2.55, -4.4), (4.75, 2.55, -4.4), 5, (0, 0.025))
    r.bild('zeich_familie', 'S', 2.5, 1.62, 0.52, 0.38, rahmen='de_gelb', rand=0.025)
    r.bild('zeich_rakete', 'S', 3.15, 1.52, 0.3, 0.4, rahmen='de_blau', rand=0.025)
    with ding('azbuka', von=(2.4, -2.4), frei=True):
        kit.bild_wand('azbuka', 'O', -1.0, 1.55, 0.6, 0.74, 4.8, rahmen='h_eiche', rand=0.025)
    with ding('rostomer', frei=True):
        kiste('h_lack', 1.92, 0.35, -0.012, 2.12, 1.55, -0.004, r=0)
        bild('messlatte', (2.11, 0.36, -0.014), (1.93, 0.36, -0.014), (1.93, 1.54, -0.014), (2.11, 1.54, -0.014))
    with ding('zmey', von=(2.6, -2.2), frei=True):                                    # Drachen an der Westwand
        z, x = -1.95, 0.012
        ecken = [(x, 1.4, z + 0.1), (x, 1.93, z - 0.18), (x, 2.2, z + 0.1), (x, 1.93, z + 0.38)]
        bm = bmesh.new(); lage = bm.loops.layers.uv.new('bild')
        f = bm.faces.new([bm.verts.new(p) for p in ecken])
        for l, (u, v) in zip(f.loops, ((0.5, 0), (1, 0.64), (0.5, 1), (0, 0.64))):
            l[lage].uv = kit._wk.uv('zmey', u, v)
        w.fertig(bm, 'w_bilder', uv='fertig')
        schwanz = [(x + 0.006, 1.4, z + 0.1), (x + 0.02, 1.25, z + 0.26), (x + 0.01, 1.14, z + 0.2), (x + 0.02, 1.02, z + 0.34), (x + 0.008, 0.95, z + 0.42)]
        rohr('dunkel', schwanz, 0.004, seg=4)
        for i, p in enumerate(schwanz[1:]):
            for s in (-1, 1):
                dreieck(('de_rot', 'de_gelb', 'de_blau', 'de_mint')[i], p, (p[0], p[1] - 0.035 * (1 if s > 0 else -1), p[2] + 0.06 * s), (p[0], p[1] + 0.035 * (1 if s > 0 else -1), p[2] + 0.06 * s))


def ecke_sued():
    with ding('sunduk', von=(2.9, -1.4)):                                             # Spielzeugtruhe an der Südwand
        kiste('de_blau', 2.5, 0.03, -0.48, 3.45, 0.42, -0.03, r=0.025, seg=2)
        kiste('h_eiche', 2.48, 0.42, -0.5, 3.47, 0.47, -0.015, r=0.015, seg=2)
        for x in (2.56, 3.33):
            kiste('h_eiche', x, 0, -0.44, x + 0.07, 0.04, -0.07, r=0.005)
        for x in (2.72, 3.23):
            kugel('de_gelb', 0.05, x, 0.24, -0.492, sy=1, seg=12, ringe=8)
    with ding('baraban', von=(2.9, -1.5), frei=True):
        x, y, z = 2.82, 0.47, -0.27
        dreh('de_rot', [(0.16, 0.015), (0.175, 0.06), (0.175, 0.13), (0.16, 0.175)], x, y, z, 24)
        for q in (0.0, 0.165):
            dreh('de_gelb', [(0.168, q), (0.178, q + 0.012), (0.168, q + 0.026)], x, y, z, 24, offen=True)
        zylinder('h_creme', 0.162, 0.008, x, y + 0.184, z, 24)
        for i in range(8):
            a = i * math.tau / 8
            rohr('h_lack', [(x + 0.178 * math.cos(a), y + 0.02, z + 0.178 * math.sin(a)), (x + 0.178 * math.cos(a + 0.39), y + 0.17, z + 0.178 * math.sin(a + 0.39))], 0.004, seg=4)
        for d in (-1, 1):
            rohr('h_holz', [(x + d * 0.02, y + 0.2, z + 0.02), (x + d * 0.19, y + 0.215, z - 0.1)], 0.008, seg=6); kugel('h_holz', 0.018, x + d * 0.19, y + 0.215, z - 0.1, seg=8, ringe=5)
    with ding('nochnik', von=(3.1, -1.4), frei=True):                                 # Nachtlicht: Pilz auf der Truhe
        dreh('h_creme', [(0.04, 0), (0.033, 0.11), (0, 0.112)], 3.3, 0.47, -0.26, 14)
        dreh('h_glut', [(0.095, 0.09), (0.085, 0.14), (0.05, 0.18), (0, 0.195)], 3.3, 0.47, -0.26, 18)
    with ding('noski', von=(1.8, -1.9), frei=True):                                   # Ringelsocke liegt am Etagenbett
        schlauch('h_rot', [(1.25, 0.022, -3.3, 0.02), (1.34, 0.025, -3.25, 0.03), (1.4, 0.022, -3.16, 0.022)], seg=8)
        schlauch('h_blau', [(1.2, 0.022, -3.1, 0.02), (1.28, 0.025, -3.02, 0.03), (1.38, 0.022, -3.0, 0.022)], seg=8)
    with ding('tapochki', von=(1.9, -2.4), frei=True):
        for x in (1.18, 1.32):
            w.polster('h_rosa', x, 0.0, -4.1, x + 0.11, 0.035, -3.88, r=0.015, fein=2)
            schlauch('h_rosa', [(x + 0.055, 0.035, -3.99, 0.055), (x + 0.055, 0.035, -3.92, 0.048)], seg=10, flach=0.8)
            kugel('weiss', 0.022, x + 0.055, 0.075, -3.93, seg=8, ringe=5)
