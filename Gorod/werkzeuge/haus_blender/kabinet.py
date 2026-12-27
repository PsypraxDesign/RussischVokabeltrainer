"""Arbeitszimmer (Modul kabinet), 4,6 × 4,2 m: Bücherwand im Norden, Schreibtisch unterm Fenster im Osten, Ledersessel und Schachtisch
im Westen, Drucker und Urkunden an der Südwand neben der Tür."""
import math

import bmesh

import kit
import stoffe
import werkstatt as w
from kit import (Raum, aufhellung, bild, ding, dreh, dreh_bild, kiste, kugel, material, rohr, schlauch, teppich, tischlampe, topfpflanze,
                 zylinder)

AUGEN = [(0.35, -3.8, 4.3, -0.3)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
FLAECHEN = kit.flaechen_json


def bau():
    stoffe.alles(); kit.tafel('kabinet')
    material('ka_wand', '#7f9a85', 'streifen', 0.9, glanz=0.05, rau=0.9, laengs=False)
    material('ka_schirm', '#2f6b4a', glanz=0.6, rau=0.25, leuchtet=0.5)
    material('ka_bildschirm', '#2b2d31', glanz=0.5, rau=0.3)
    r = Raum(4.6, 4.2, 2.7, waende='ka_wand', fenster=[('O', -3.0, -1.6, 0.98, 2.2)], tueren=[('S', 0.5, 1.4, 2.05)],
             sockel=0.95, sockel_mat='h_holz_dunkel', leiste='h_holz_dunkel')
    r.heizung('O', -2.85, -1.75); r.vorhaenge('O', -3.0, -1.6, 'h_rot', y2=2.42, breit=0.38)
    r.schalter('S', 1.64); r.steckdose('S', 3.5)
    buecherwand(); schreibtisch(); buerostuhl(); leseecke(); suedwand(r); rest(r)
    teppich('teppich', 1.05, -3.05, 3.45, -1.05, fransen='h_creme')
    kit.deckenlampe(2.3, -2.1, 2.7, r=0.27, art='kugel', watt=26); aufhellung(r, 22)


def buecherwand():
    x1, x2, zh, zv = 0.06, 3.04, -4.19, -3.86
    with ding('knizhny_shkaf', von=(1.6, -2.4)):                                      # Unterschrank mit Türen
        kiste('h_holz', x1, 0.0, zh, x2, 0.76, zv, r=0.008)
        kiste('h_holz', x1 - 0.02, 0.76, zh, x2 + 0.02, 0.8, zv + 0.025, r=0.008)
        for i in range(4):
            a = x1 + 0.03 + i * 0.735
            kiste('h_holz_dunkel', a, 0.08, zv - 0.002, a + 0.715, 0.73, zv + 0.016, r=0.006)
            kiste('h_holz', a + 0.07, 0.15, zv + 0.014, a + 0.645, 0.66, zv + 0.024, r=0.008)
            kugel('messing', 0.016, a + (0.66 if i % 2 == 0 else 0.055), 0.45, zv + 0.03, seg=10, ringe=6)
    for x in (x1, 1.03, 2.04, x2 - 0.035):                                            # Wangen
        with ding('knizhny_shkaf', von=(1.6, -2.4), plus=0.002):
            kiste('h_holz', x, 0.802, zh + 0.012, x + 0.035, 2.56, zv - 0.01, r=0.003)
    with ding('knizhny_shkaf', von=(1.6, -2.4), frei=True):
        kiste('h_holz', x1 - 0.03, 2.56, zh, x2 + 0.03, 2.64, zv + 0.02, r=0.012, seg=2)
        kiste('h_holz_dunkel', x1 + 0.036, 0.805, zh, x2 - 0.036, 2.555, zh + 0.01, r=0)
    for y in (1.2, 1.62, 2.04):
        for x in (x1, 1.03, 2.04):
            with ding('knizhny_shkaf', von=(1.6, -2.4), frei=True, plus=0.0):
                kiste('h_holz', x + 0.036, y, zh + 0.012, min(x + 0.969, x2 - 0.036), y + 0.025, zv - 0.015, r=0.002)
    zr = zh + 0.04
    for x, y, breit, saat in ((0.11, 0.802, 0.62, 1), (0.11, 1.225, 0.9, 2), (1.08, 1.225, 0.94, 3), (2.09, 1.645, 0.9, 4), (0.11, 2.065, 0.9, 5), (1.08, 2.065, 0.94, 6), (1.08, 0.802, 0.45, 7)):
        kit.buecher(x, x + breit, y, zr, tief=0.21, hoch=0.33, saat=saat, wort='knigi', von=(1.6, -2.4))
    for i, m in enumerate(('h_blau', 'h_rot', 'h_gruen', 'h_blau', 'h_senf', 'h_grau')):            # Ordner
        x = 2.1 + i * 0.09
        with ding('papka', von=(2.2, -2.4), frei=True):
            kiste(m, x, 1.226, zr, x + 0.078, 1.56, zr + 0.24, r=0.006)
            kiste('h_papier', x + 0.012, 1.4, zr + 0.239, x + 0.066, 1.51, zr + 0.243, r=0)
            kugel('dunkel', 0.013, x + 0.039, 1.28, zr + 0.24, sy=1, seg=8, ringe=5)
    with ding('fotografiya', von=(1.0, -2.4), frei=True):                             # Familienfoto im Regal
        kiste('messing', 0.3, 1.646, -4.0, 0.72, 1.97, -3.985, r=0.004)
        bild('foto', (0.318, 1.662, -3.983), (0.702, 1.662, -3.983), (0.702, 1.952, -3.983), (0.318, 1.952, -3.983))
    with ding('korablik', von=(1.6, -2.4), frei=True):                                # Schiffsmodell
        x, y, z = 1.55, 1.646, -4.02
        kiste('h_holz_dunkel', x - 0.07, y, z - 0.04, x + 0.07, y + 0.022, z + 0.04, r=0.004)
        rohr('messing', [(x, y + 0.02, z), (x, y + 0.06, z)], 0.008, seg=6)
        schlauch('h_holz', [(x - 0.19, y + 0.12, z, 0.012), (x - 0.11, y + 0.085, z, 0.042), (x + 0.1, y + 0.085, z, 0.045), (x + 0.18, y + 0.11, z, 0.02)], seg=12)
        for dx, h in ((-0.08, 0.2), (0.05, 0.26)):
            rohr('h_holz_dunkel', [(x + dx, y + 0.11, z), (x + dx, y + 0.11 + h, z)], 0.005, seg=5)
            kiste('h_waesche', x + dx - 0.055, y + 0.14, z - 0.003, x + dx + 0.055, y + 0.08 + h, z + 0.003, r=0)
        kiste('h_rot', x + 0.052, y + 0.34, z - 0.002, x + 0.11, y + 0.372, z + 0.002, r=0)
    with ding('chasy', von=(2.4, -2.4), frei=True):                                   # Kaminuhr
        x, y, z = 2.52, 2.065, -4.0
        w.polster('h_holz_dunkel', x - 0.12, y, z - 0.06, x + 0.12, y + 0.27, z + 0.035, r=0.07, ohne=())
        bild('uhr', (x - 0.085, y + 0.055, z + 0.051), (x + 0.085, y + 0.055, z + 0.051), (x + 0.085, y + 0.225, z + 0.051), (x - 0.085, y + 0.225, z + 0.051))
    with ding('korobka', von=(2.4, -2.4), frei=True):
        kiste('h_karton', 1.58, 0.802, -4.15, 1.98, 1.04, -3.91, r=0.006); kiste('h_karton', 1.57, 0.98, -4.16, 1.99, 1.055, -3.9, r=0.006)
        bild('etikett', (1.69, 0.85, -3.908), (1.87, 0.85, -3.908), (1.87, 0.94, -3.908), (1.69, 0.94, -3.908))
    with ding('vaza', von=(2.4, -2.4), frei=True):
        dreh('h_blau', [(0.05, 0), (0.09, 0.09), (0.075, 0.19), (0.035, 0.25), (0.05, 0.3), (0.042, 0.3), (0, 0.2)], 2.5, 0.802, -4.02, 18)
    topfpflanze(2.85, 1.646, -4.02, 0.3, wort='tsvetok', r=0.06, art='busch', von=(2.4, -2.4))


def schreibtisch():
    x1, x2, z1, z2 = 3.7, 4.4, -3.25, -1.45
    with ding('pismenny_stol', von=(2.7, -2.3)):
        kiste('h_holz', x1, 0.72, z1, x2, 0.76, z2, r=0.01, seg=2)
    with ding('pismenny_stol', von=(2.7, -2.3)):                                      # Schubladenkorpus
        kiste('h_holz', x1 + 0.05, 0.04, z2 - 0.46, x2 - 0.03, 0.721, z2 - 0.04, r=0.006)
        for i in range(3):
            y = 0.09 + i * 0.208
            kiste('h_holz_dunkel', x1 + 0.034, y, z2 - 0.44, x1 + 0.052, y + 0.19, z2 - 0.06, r=0.005)
            rohr('messing', [(x1 + 0.022, y + 0.12, z2 - 0.32), (x1 + 0.022, y + 0.12, z2 - 0.18)], 0.008, seg=6)
    with ding('pismenny_stol', von=(2.7, -2.3)):
        for x in (x1 + 0.05, x2 - 0.09):
            kiste('h_holz', x, 0, z1 + 0.05, x + 0.045, 0.721, z1 + 0.095, r=0.006)
    y = 0.76
    with ding('kompyuter', von=(2.8, -2.35), frei=True):                              # Bildschirm, Rechner unter dem Tisch
        kiste('kunststoff_grau', 4.17, y, -2.45, 4.33, y + 0.016, -2.19, r=0.006)
        kiste('kunststoff_grau', 4.255, y + 0.01, -2.34, 4.285, y + 0.15, -2.3, r=0.006)
        kiste('ka_bildschirm', 4.22, y + 0.11, -2.62, 4.255, y + 0.46, -2.02, r=0.008)
        bild('bildschirm', (4.2185, y + 0.125, -2.605), (4.2185, y + 0.125, -2.035), (4.2185, y + 0.445, -2.035), (4.2185, y + 0.445, -2.605), mat='w_glasur')
    with ding('kompyuter', von=(2.8, -2.35), frei=True):
        kiste('ka_bildschirm', 3.95, 0.02, -3.14, 4.34, 0.45, -2.94, r=0.012)
        kugel('h_schirm_an', 0.012, 3.945, 0.39, -3.04, seg=8, ringe=5)
    with ding('klaviatura', von=(2.8, -2.35), frei=True):
        kiste('kunststoff_grau', 3.84, y, -2.55, 4.01, y + 0.018, -2.11, r=0.006)
        for i in range(4):
            for k in range(13):
                kiste('ka_bildschirm', 3.855 + i * 0.036, y + 0.017, -2.54 + k * 0.0325, 3.884 + i * 0.036, y + 0.027, -2.512 + k * 0.0325, r=0.002)
    with ding('mysh', von=(2.8, -2.35), frei=True):
        kiste('h_blau', 3.84, y, -2.06, 4.02, y + 0.004, -1.88, r=0)
        w.polster('ka_bildschirm', 3.89, y + 0.003, -2.01, 3.99, y + 0.04, -1.945, r=0.022, fein=2)
    with ding('telefon', von=(2.2, -2.4), frei=True):                                 # altes rotes Telefon mit Hörer
        x, y, z = 2.8, 0.801, -4.0                                                    # auf dem Unterschrank der Bücherwand
        w.polster('h_rot', x - 0.09, y, z - 0.11, x + 0.09, y + 0.075, z + 0.11, r=0.03, fein=2)
        for d in (-0.08, 0.08):
            kiste('h_rot', x + 0.015, y + 0.07, z + d - 0.022, x + 0.05, y + 0.105, z + d + 0.022, r=0.008)
            kugel('h_rot', 0.036, x + 0.033, y + 0.12, z + d * 1.4, sy=0.65, seg=12, ringe=8)
        rohr('h_rot', [(x + 0.033, y + 0.12, z - 0.11), (x + 0.033, y + 0.155, z - 0.06), (x + 0.033, y + 0.155, z + 0.06), (x + 0.033, y + 0.12, z + 0.11)], 0.018, seg=8, rund=0.03)
        for k in range(10):
            a = k * 0.56
            kugel('h_lack', 0.009, x - 0.035 + 0.033 * math.cos(a), y + 0.078, z + 0.033 * math.sin(a), sy=0.6, seg=6, ringe=4)
        rohr('dunkel', [(x + 0.03, y + 0.1, z - 0.14), (x + 0.09, y + 0.03, z - 0.17), (x + 0.1, y + 0.006, z - 0.02), (x + 0.07, y + 0.006, z + 0.06)], 0.006, seg=5, rund=0.05)
    tischlampe(4.2, y, -3.12, 0.44, wort='lampa', fuss='messing', schirm='ka_schirm', watt=9)
    with ding('dokument', von=(2.8, -1.8), frei=True):
        bild('dokument', (3.78, y + 0.006, -1.86), (3.78, y + 0.006, -1.64), (4.08, y + 0.006, -1.64), (4.08, y + 0.006, -1.86))
        kiste('h_papier', 3.775, y, -1.875, 4.095, y + 0.004, -1.625, r=0)
    with ding('ruchka', von=(2.8, -1.8), frei=True):
        rohr('h_buch_blau', [(3.82, y + 0.018, -1.585), (3.97, y + 0.018, -1.545)], 0.01, seg=8); rohr('messing', [(3.97, y + 0.018, -1.545), (4.0, y + 0.018, -1.537)], 0.006, seg=6)
    with ding('ruchka', von=(2.8, -1.8), frei=True):
        zylinder('h_leder', 0.038, 0.095, 4.27, y, -1.9, 14)
        for dx, dz, m in ((-0.02, 0.0, 'h_rot'), (0.018, -0.012, 'h_blau'), (0.0, 0.02, 'h_gruen')):
            rohr(m, [(4.27 + dx * 0.3, y + 0.04, -1.9 + dz * 0.3), (4.27 + dx * 2, y + 0.18, -1.9 + dz * 2)], 0.007, seg=6)
    with ding('podstakannik', von=(2.8, -1.8), frei=True):                            # Tee im Glas mit Halter
        x, z = 4.17, -1.63
        zylinder('h_creme', 0.08, 0.006, x, y, z, 20)
        dreh('messing', [(0.043, 0.006), (0.048, 0.018), (0.04, 0.03), (0.04, 0.072), (0.043, 0.08)], x, y, z, 18, offen=True)
        dreh('h_leder', [(0.033, 0.015), (0.036, 0.115), (0, 0.116)], x, y, z, 18)
        dreh('glas', [(0.036, 0.08), (0.04, 0.14), (0.0375, 0.14), (0.034, 0.118)], x, y, z, 18, offen=True) if 'glas' in w.MAT else dreh('weiss', [(0.036, 0.117), (0.04, 0.14), (0.0375, 0.14)], x, y, z, 18, offen=True)
        rohr('messing', [(x - 0.04, y + 0.07, z), (x - 0.078, y + 0.062, z), (x - 0.078, y + 0.028, z), (x - 0.042, y + 0.022, z)], 0.006, seg=6, rund=0.02)
        rohr('h_lack', [(x + 0.01, y + 0.05, z), (x + 0.045, y + 0.18, z - 0.02)], 0.0035, seg=5)


def buerostuhl():
    x, z = 3.22, -2.3
    with ding('stul', von=(2.2, -1.9)):
        for i in range(5):
            a = i * math.tau / 5 + 0.3
            rohr('dunkel', [(x, 0.11, z), (x + 0.3 * math.cos(a), 0.06, z + 0.3 * math.sin(a))], 0.022, seg=7)
            kugel('dunkel', 0.032, x + 0.3 * math.cos(a), 0.033, z + 0.3 * math.sin(a), seg=8, ringe=5)
        zylinder('kunststoff_grau', 0.03, 0.34, x, 0.1, z, 12)
        w.polster('h_leder', x - 0.23, 0.43, z - 0.24, x + 0.23, 0.53, z + 0.24, r=0.045, fein=2, ohne=())
    with ding('stul', von=(2.2, -1.9), frei=True):
        rohr('dunkel', [(x - 0.19, 0.46, z), (x - 0.27, 0.52, z), (x - 0.26, 0.72, z)], 0.022, seg=8, rund=0.05)
        w.polster('h_leder', x - 0.31, 0.64, z - 0.21, x - 0.23, 1.14, z + 0.21, r=0.04, fein=2, ohne=())
        for s in (-1, 1):
            rohr('dunkel', [(x - 0.12, 0.47, z + s * 0.24), (x - 0.1, 0.68, z + s * 0.26), (x + 0.12, 0.68, z + s * 0.26)], 0.02, seg=7, rund=0.04)


def leseecke():
    x1, z1 = 0.08, -3.3
    with ding('kreslo', von=(1.7, -1.7)):
        w.polster('h_leder', x1, 0.12, z1, x1 + 0.82, 0.4, z1 + 0.86, r=0.05)
        w.polster('h_leder', x1 + 0.18, 0.38, z1 + 0.13, x1 + 0.84, 0.52, z1 + 0.73, r=0.06)
        for x in (x1 + 0.06, x1 + 0.7):
            for z in (z1 + 0.07, z1 + 0.73):
                dreh('h_holz_dunkel', [(0.022, 0), (0.035, 0.125)], x, 0, z, 10)
    with ding('kreslo', von=(1.7, -1.7)):
        w.polster('h_leder', x1, 0.36, z1 + 0.04, x1 + 0.24, 1.06, z1 + 0.82, r=0.09)
    for z in (z1 - 0.02, z1 + 0.7):
        with ding('kreslo', von=(1.7, -1.7)):
            w.polster('h_leder', x1 + 0.08, 0.3, z, x1 + 0.82, 0.68, z + 0.17, r=0.075)
    with ding('pled', von=(1.7, -1.7), frei=True):
        w.polster('h_senf', x1 + 0.0, 0.66, z1 + 0.69, x1 + 0.55, 0.72, z1 + 0.89, r=0.028, rippen=5, achse='x', tief=0.008)
    with ding('torsher', von=(1.5, -2.4)):
        zylinder('messing', 0.15, 0.025, 0.28, 0, -3.62, 20)
        rohr('messing', [(0.28, 0.02, -3.62), (0.28, 1.5, -3.62)], 0.014, seg=8)
    with ding('torsher', von=(1.5, -2.4), frei=True):
        dreh('h_schirm', [(0.22, 0), (0.15, 0.27), (0.14, 0.27), (0.21, 0.004)], 0.28, 1.42, -3.62, 24, offen=True)
    w.flaechenlicht(0.3, 1.46, -3.6, 0.2, 0.2, (0, -1, 0), 10, (1.0, 0.82, 0.58))
    # Schachtisch mit Hocker gegenüber
    with ding('shakhmaty', von=(2.1, -1.8), frei=True):
        bild('schach', (1.08, 0.612, -2.56), (1.56, 0.612, -2.56), (1.56, 0.612, -3.04), (1.08, 0.612, -3.04))
        kiste('h_holz_dunkel', 1.065, 0.585, -3.055, 1.575, 0.609, -2.545, r=0.006)
        def figur(i, k, m, art):
            x, z = 1.104 + i * 0.0545, -3.015 + k * 0.0545
            h = dict(b=0.055, t=0.07, s=0.075, l=0.085, d=0.1, k=0.11)[art]
            dreh(m, [(0.018, 0), (0.019, 0.008), (0.008, h * 0.4), (0.012, h * 0.72), (0, h * 0.74)], x, 0.613, z, 8)
            kugel(m, 0.011 if art == 'b' else 0.013, x, 0.613 + h * 0.82, z, seg=8, ringe=5)
            if art == 'k':
                kiste(m, x - 0.003, 0.613 + h * 0.9, z - 0.003, x + 0.003, 0.613 + h * 1.12, z + 0.003, r=0)
        for i, k, a in ((0, 0, 't'), (4, 0, 'k'), (3, 2, 'd'), (1, 1, 'b'), (2, 1, 'b'), (5, 2, 'b'), (6, 1, 'b'), (2, 2, 's'), (7, 0, 't')):
            figur(i, k, 'h_creme', a)
        for i, k, a in ((0, 7, 't'), (4, 7, 'k'), (5, 5, 's'), (1, 6, 'b'), (2, 5, 'b'), (3, 4, 'b'), (6, 6, 'b'), (7, 7, 't'), (5, 7, 'l')):
            figur(i, k, 'h_holz_dunkel', a)
    with ding('stolik', von=(2.1, -1.8)):
        zylinder('h_holz', 0.2, 0.025, 1.32, 0, -2.8, 20); rohr('h_holz', [(1.32, 0.02, -2.8), (1.32, 0.585, -2.8)], 0.035, seg=10)
    with ding('taburet', von=(2.3, -1.8)):
        x, z = 1.95, -2.8
        w.polster('h_rot', x - 0.17, 0.39, z - 0.17, x + 0.17, 0.47, z + 0.17, r=0.03, fein=2)
        kiste('h_holz', x - 0.17, 0.36, z - 0.17, x + 0.17, 0.4, z + 0.17, r=0.006)
        for dx in (-0.15, 0.11):
            for dz in (-0.15, 0.11):
                kiste('h_holz', x + dx, 0, z + dz, x + dx + 0.04, 0.362, z + dz + 0.04, r=0.006)


def suedwand(r):
    with ding('tumbochka', von=(2.8, -1.5)):
        kiste('h_holz', 2.3, 0.08, -0.46, 3.12, 0.6, -0.03, r=0.008)
        kiste('h_holz_dunkel', 2.34, 0.13, -0.475, 2.7, 0.55, -0.458, r=0.005); kiste('h_holz_dunkel', 2.72, 0.13, -0.475, 3.08, 0.55, -0.458, r=0.005)
        for x in (2.66, 2.76):
            kugel('messing', 0.014, x, 0.36, -0.484, seg=8, ringe=5)
        for x in (2.33, 3.05):
            kiste('h_holz', x, 0, -0.43, x + 0.04, 0.09, -0.06, r=0)
    with ding('printer', von=(2.8, -1.5), frei=True):
        kiste('ka_bildschirm', 2.45, 0.6, -0.42, 2.97, 0.74, -0.07, r=0.02, seg=2)
        kiste('kunststoff_grau', 2.47, 0.739, -0.4, 2.95, 0.775, -0.09, r=0.012)
        kiste('h_papier', 2.56, 0.774, -0.14, 2.86, 0.93, -0.125, r=0)
        kiste('dunkel', 2.54, 0.64, -0.428, 2.88, 0.675, -0.415, r=0)
        kiste('h_papier', 2.57, 0.645, -0.54, 2.85, 0.652, -0.42, r=0)
        kugel('h_schirm_an', 0.009, 2.92, 0.72, -0.425, seg=8, ringe=5)
    with ding('bumaga', von=(2.8, -1.5), frei=True):
        kiste('h_papier', 2.99, 0.601, -0.34, 3.1, 0.66, -0.1, r=0.004)
    r.bild('diplom', 'S', 2.35, 1.66, 0.42, 0.3, wort='diplom', rahmen='h_holz_dunkel', rand=0.03)
    r.bild('foto', 'S', 2.98, 1.72, 0.32, 0.24, wort='fotografiya', rahmen='messing', rand=0.025)
    with ding('kalendar', von=(3.4, -1.6), frei=True):
        kiste('h_papier', 3.34, 1.35, -0.008, 3.64, 1.75, -0.002, r=0)
        bild('kalendar', (3.64, 1.35, -0.0095), (3.34, 1.35, -0.0095), (3.34, 1.75, -0.0095), (3.64, 1.75, -0.0095))


def rest(r):
    r.bild('karta', 'W', -1.5, 1.67, 1.15, 0.75, wort='karta', rahmen='h_holz_dunkel', rand=0.035)
    with ding('globus', von=(2.8, -2.8)):                                             # Standglobus in der Nordostecke
        x, z = 3.62, -3.76
        for i in range(3):
            a = i * math.tau / 3 + 0.5
            rohr('h_holz_dunkel', [(x + 0.24 * math.cos(a), 0.0, z + 0.24 * math.sin(a)), (x, 0.3, z)], 0.022, seg=7)
        rohr('h_holz_dunkel', [(x, 0.28, z), (x, 0.56, z)], 0.028, seg=8)
    with ding('globus', von=(2.8, -2.8), frei=True):
        dreh_bild('globus', [(0.23 * math.sin(math.pi * i / 12), -0.23 * math.cos(math.pi * i / 12)) for i in range(13)], x, 0.82, z, seg=32, blick=-30)
        rohr('messing', [(x - 0.258 * math.sin(i * math.pi / 14), 0.82 - 0.258 * math.cos(i * math.pi / 14), z) for i in range(15)], 0.009, seg=6)
    with ding('korzina', von=(2.6, -1.4)):                                            # Papierkorb, voller Knüllpapier
        dreh('h_korb', [(0.1, 0), (0.14, 0.33), (0.128, 0.33), (0.095, 0.02)], 3.5, 0.0, -1.2, 18)
        for dx, dy, dz, q in ((-0.04, 0.24, 0.02, 0.055), (0.05, 0.29, -0.03, 0.06), (0.0, 0.33, 0.04, 0.045)):
            kugel('h_papier', q, 3.5 + dx, dy, -1.2 + dz, sy=0.8, seg=7, ringe=5)
    with ding('korzina', von=(2.6, -1.4), frei=True):
        kugel('h_papier', 0.048, 3.3, 0.052, -1.05, sy=0.85, seg=7, ringe=5)
    topfpflanze(4.25, 0.0, -0.45, 0.85, wort='tsvetok', r=0.15, art='baum', von=(3.4, -1.4), frei=False)
    with ding('kot', von=(3.4, -1.4), frei=True):                                     # Barsik döst vor der Heizung
        x, z = 4.0, -0.95
        schlauch('h_fell', [(x + 0.13 * math.cos(a), 0.06, z + 0.11 * math.sin(a), q) for a, q in ((-0.5, 0.045), (0.3, 0.07), (1.2, 0.085), (2.1, 0.09), (3.0, 0.08), (3.6, 0.06))], seg=10)
        kugel('h_fell', 0.065, x - 0.11, 0.1, z - 0.06, sy=0.85, seg=12, ringe=8)
        for d in (-0.035, 0.035):
            dreh('h_fell', [(0.022, 0), (0, 0.048)], x - 0.11 + d * 0.5, 0.14, z - 0.06 + d, 6)
        schlauch('h_fell', [(x + 0.12, 0.03, z + 0.05, 0.03), (x + 0.04, 0.025, z + 0.17, 0.027), (x - 0.09, 0.025, z + 0.14, 0.014)], seg=8)
