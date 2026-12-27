"""Dachboden (Modul cherdak), 5,6 × 4,6 m unter dem Satteldach: First von Nord nach Süd (3,0 m), Kniestock 1,15 m.
Ziegelgiebel mit Fenster im Norden, Dachfenster mit Sonnenstrahl im Osten, Truhe und Koffer im Westen, Tür im Süden."""
import math

import bmesh
from mathutils import Vector

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, bild, ding, dreh, dreh_bild, gruppe, kiste, kugel, material, rohr, schlauch, teppich, zone, zylinder

AUGEN = [(1.2, -4.1, 4.4, -0.3)]
RASTER = 0.42
MITTEL = 0.55
WELT = (0.05, 0.05, 0.06)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)

B, T, KNIE, FIRST = 5.6, 4.6, 1.15, 3.0
STEIG = (FIRST - KNIE) / (B / 2)
FENSTER = (2.35, 3.25, 1.2, 2.05)                                  # Nordgiebel
LUKE = (3.55, 4.55, -2.65, -1.65)                                  # Dachfenster: x1, x2, z1, z2


def dach(x):
    return KNIE + STEIG * min(x, B - x)


def vieleck(mat, punkte, nach):
    """Ebenes Vieleck (App-Koordinaten); `nach` = wohin die Vorderseite zeigt."""
    bm = bmesh.new()
    f = bm.faces.new([bm.verts.new(p) for p in punkte])
    bm.normal_update()
    if f.normal.dot(Vector(nach)) < 0:
        f.normal_flip()
    return w.fertig(bm, mat)


def huelle():
    r = Raum.__new__(Raum)
    r.b, r.t, r.h, r.namen, r.leiste, r.rahmen, r.tuer, r.sockel, r.sockel_mat = B, T, FIRST, {}, None, 'ch_balken', 'h_holz', 0.0, None
    kit.RAUM.update(raum=[0, 0, -T, B, FIRST, 0])
    w.flaeche('h_dielen', 0, -T, B, 0, 0.0, laengs='z')
    # Kniestöcke
    for x, n in ((0.0, 1), (B, -1)):
        vieleck('ch_dach', [(x, 0, -T), (x, 0, 0), (x, KNIE, 0), (x, KNIE, -T)], (n, 0, 0))
        zone('stena', x - 0.08 if n > 0 else x, 0, -T, x if n > 0 else x + 0.08, KNIE, 0)
    # Giebel: Norden Ziegel mit Fensterloch, Süden Bretter
    a1, a2, y1, y2 = FENSTER
    for z, mat, n, loch in ((-T, 'h_ziegel', 1, True), (0.0, 'ch_dach', -1, False)):
        def v(*p, mat=mat, z=z, n=n):
            vieleck(mat, [(x, y, z) for x, y in p], (0, 0, n))
        if loch:
            v((0, 0), (a1, 0), (a1, dach(a1)), (0, KNIE))
            v((a2, 0), (B, 0), (B, KNIE), (a2, dach(a2)))
            v((a1, 0), (a2, 0), (a2, y1), (a1, y1))
            v((a1, y2), (a2, y2), (a2, dach(a2)), (B / 2, FIRST), (a1, dach(a1)))
        else:
            v((0, 0), (B, 0), (B, KNIE), (B / 2, FIRST), (0, KNIE))
        zz = (z - 0.08, z) if n > 0 else (z, z + 0.08)
        kanten = sorted({B * i / 16 for i in range(17)} | ({a1 - 0.07, a2 + 0.07} if loch else set()))       # Wandzonen in Streifen bis an die Schräge
        for x0, x1 in zip(kanten, kanten[1:]):
            oben = max(dach(x0), dach(x1))
            if loch and x0 >= a1 - 0.071 and x1 <= a2 + 0.071:
                zone('stena', x0, 0, zz[0], x1, y1, zz[1]); zone('stena', x0, y2 + 0.07, zz[0], x1, oben, zz[1])
            else:
                zone('stena', x0, 0, zz[0], x1, oben, zz[1])
    # Dachschrägen (Ostschräge mit Loch für das Dachfenster)
    lx1, lx2, lz1, lz2 = LUKE

    def schraege(x0, x1, z0, z1):
        vieleck('ch_dach', [(x0, dach(x0), z0), (x1, dach(x1), z0), (x1, dach(x1), z1), (x0, dach(x0), z1)], (STEIG if x1 <= B / 2 else -STEIG, -1, 0))
    schraege(0, B / 2, -T, 0)
    schraege(B / 2, lx1, -T, 0); schraege(lx2, B, -T, 0); schraege(lx1, lx2, -T, lz1); schraege(lx1, lx2, lz2, 0)
    kanten = sorted({B * i / 40 for i in range(41)} | {lx1, lx2})                   # fein gestuft, damit die Flächen nicht vor die Sparren ragen
    for x0, x1 in zip(kanten, kanten[1:]):
        lo, hi = sorted((dach(x0), dach(x1)))
        unten = max(lo + 0.015, (lo + hi) / 2 + 0.01) if x1 < B / 2 - 0.4 or x0 > B / 2 + 0.4 else FIRST - 0.03
        hi = max(hi, unten)
        lo = unten - 0.015
        if x0 >= lx1 - 0.001 and x1 <= lx2 + 0.001:
            zone('krysha', x0, lo + 0.015, -T, x1, hi + 0.08, lz1); zone('krysha', x0, lo + 0.015, lz2, x1, hi + 0.08, 0)
            zone('okno', x0, lo + 0.03, lz1, x1, hi + 0.2, lz2)
        else:
            zone('krysha', x0, lo + 0.015, -T, x1, hi + 0.08, 0)
    zone('krysha', -0.3, FIRST + 0.02, -T - 0.3, B + 0.3, FIRST + 0.4, 0.3)       # Fang hinter der Hülle: kein Tipp geht ins Leere
    zone('stena', -0.3, 0, -T - 0.35, B + 0.3, FIRST + 0.02, -T - 0.3)
    zone('stena', -0.3, 0, 0.3, B + 0.3, FIRST + 0.02, 0.35)
    r.fenster('N', a1, a2, y1, y2, licht=1.0, aussicht='himmel')
    r.tuerblatt('S', 3.15, 4.05, 1.9)
    return r


def balken():
    L = math.hypot(B / 2, FIRST - KNIE); grad = math.degrees(math.atan(STEIG))
    for z in (-4.52, -3.45, -2.76, -1.5, -0.1):
        for i in range(8):                                  # jeder Sparren in Stücken: ein schräger Balken gäbe sonst eine Klickfläche quer durch den Raum
            u, v = L * i / 8, L * (i + 1) / 8
            with ding('balka', frei=True, plus=0):
                with gruppe((0, KNIE, z), grad, 'z'):
                    kiste('ch_balken', u, KNIE - 0.1, z - 0.05, v, KNIE - 0.003, z + 0.05, r=0)
            with ding('balka', frei=True, plus=0):
                with gruppe((B, KNIE, z), -grad, 'z'):
                    kiste('ch_balken', B - v, KNIE - 0.1, z - 0.05, B - u, KNIE - 0.003, z + 0.05, r=0)
    with ding('balka', frei=True):
        kiste('ch_balken', B / 2 - 0.08, FIRST - 0.2, -T + 0.002, B / 2 + 0.08, FIRST - 0.035, -0.002, r=0.012)
    for z in (-3.3, -0.9):                                                        # Kehlbalken
        with ding('balka', frei=True):
            kiste('ch_balken', 1.85, 2.33, z - 0.06, B - 1.85, 2.46, z + 0.06, r=0.012)
    for x in (1.14, B - 1.14):                                                    # Pfosten an den Giebeln
        with ding('balka', frei=True):
            kiste('ch_balken', x - 0.06, 0, -4.595, x + 0.06, dach(x) - 0.09, -4.5, r=0.01)


def dachfenster():
    lx1, lx2, lz1, lz2 = LUKE
    hoch = 0.16
    vieleck('ch_himmel', [(lx1, dach(lx1) + hoch, lz1), (lx2, dach(lx2) + hoch, lz1), (lx2, dach(lx2) + hoch, lz2), (lx1, dach(lx1) + hoch, lz2)], (-STEIG, -1, 0))
    for z, n in ((lz1, 1), (lz2, -1)):                                        # Laibung
        vieleck('ch_balken', [(lx1, dach(lx1), z), (lx2, dach(lx2), z), (lx2, dach(lx2) + hoch, z), (lx1, dach(lx1) + hoch, z)], (0, 0, n))
    for x, n in ((lx1, 1), (lx2, -1)):
        vieleck('ch_balken', [(x, dach(x), lz1), (x, dach(x), lz2), (x, dach(x) + hoch, lz2), (x, dach(x) + hoch, lz1)], (n, 0, 0))
    ecken = [(lx1, lz1), (lx2, lz1), (lx2, lz2), (lx1, lz2)]
    for (xa, za), (xb, zb) in zip(ecken, ecken[1:] + ecken[:1]):
        rohr('ch_balken', [(xa, dach(xa) - 0.012, za), (xb, dach(xb) - 0.012, zb)], 0.035, seg=8)
    zm, xm = (lz1 + lz2) / 2, (lx1 + lx2) / 2
    rohr('ch_balken', [(lx1, dach(lx1) + 0.11, zm), (lx2, dach(lx2) + 0.11, zm)], 0.018, seg=6)
    rohr('ch_balken', [(xm, dach(xm) + 0.11, lz1), (xm, dach(xm) + 0.11, lz2)], 0.018, seg=6)
    xm, zm = (lx1 + lx2) / 2, (lz1 + lz2) / 2
    kit.flaechenlicht(xm - 0.02, dach(xm) - 0.04, zm, 0.55, 0.55, (-0.62, -0.78, 0.0), 42, (1.0, 0.82, 0.54))


def bau():
    stoffe.alles(); kit.tafel('cherdak')
    material('ch_dach', '#b98a5c', 'bretter', 1.3, glanz=0.05, rau=0.9)
    material('ch_balken', '#855a39', 'holz', 0.7, glanz=0.12, rau=0.7)
    material('ch_himmel', '#cfe6f6', leuchtet=1.15)
    material('ch_netz', '#eeeae0', rau=0.9)
    material('ch_oliv', '#73703c', 'gewebe', 0.06, doppel=True)
    material('ch_trichter', '#d9ae5c', metall=True, glanz=0.95, rau=0.22, doppel=True)     # dünn, von beiden Seiten zu sehen
    w.MAT['ch_tuch'] = {**w.MAT['h_blau'], 'doppel': True}
    r = huelle(); balken(); dachfenster()
    r.schalter('S', 4.28); r.steckdose('N', 3.45)
    truhe(); koffer(); spielzeug(r); uhr_und_wand(r); grammofon(); naehen(); ost(); west(); netze(); boden_dinge()
    teppich('teppich', 1.75, -2.85, 3.75, -1.25, y=0.012)
    kit.deckenlampe(2.8, -2.2, 2.82, wort='lampochka', art='birne', watt=20, farbe=(1.0, 0.78, 0.48))
    kit.flaechenlicht(2.8, 2.05, -2.1, 2.2, 3.4, (0, -1, 0), 17, (1.0, 0.9, 0.76))
    kit.flaechenlicht(2.8, 1.5, -0.5, 1.6, 0.9, (0, -0.15, -1), 7, (1.0, 0.9, 0.78))


def truhe():
    x1, x2, z1, z2 = 0.3, 1.02, -3.05, -1.95
    with ding('sunduk', von=(2.0, -2.2)):
        kiste('h_holz_dunkel', x1, 0.03, z1, x2, 0.09, z2, r=0.008)
        for a in ((x1, z1, x1 + 0.04, z2), (x2 - 0.04, z1, x2, z2), (x1 + 0.04, z1, x2 - 0.04, z1 + 0.04), (x1 + 0.04, z2 - 0.04, x2 - 0.04, z2)):
            kiste('h_holz_dunkel', a[0], 0.09, a[1], a[2], 0.52, a[3], r=0.006)
        for z in (z1 + 0.14, z2 - 0.19):
            kiste('messing', x2 - 0.002, 0.04, z, x2 + 0.008, 0.52, z + 0.05, r=0.002)
        bild('truhe', (x2 + 0.011, 0.13, -2.22), (x2 + 0.011, 0.13, -2.78), (x2 + 0.011, 0.34, -2.78), (x2 + 0.011, 0.34, -2.22))
        kiste('messing', x2 + 0.004, 0.44, -2.53, x2 + 0.022, 0.52, -2.47, r=0.004)
        for x in (x1 - 0.005, x2 - 0.035):
            for z in (z1 - 0.005, z2 - 0.035):
                kiste('messing', x, 0, z, x + 0.04, 0.07, z + 0.04, r=0.006)
    with ding('sunduk', von=(2.0, -2.2), frei=True):                                # aufgeklappter Deckel
        with gruppe((x1, 0.52, 0), 104, 'z'):
            kiste('h_holz_dunkel', x1, 0.52, z1, x2 - 0.04, 0.6, z2, r=0.03, seg=3)
            for z in (z1 + 0.14, z2 - 0.19):
                kiste('messing', x1 + 0.01, 0.598, z, x2 - 0.05, 0.608, z + 0.05, r=0.002)
    with ding('platye', von=(2.0, -2.2), frei=True):
        w.polster('h_rosa', x1 + 0.06, 0.3, z1 + 0.08, x2 - 0.06, 0.5, z2 - 0.44, r=0.07, wulst=0.025)
        schlauch('h_waesche', [(0.72, 0.5, -2.72, 0.02), (0.9, 0.55, -2.68, 0.035), (1.04, 0.5, -2.66, 0.04), (1.08, 0.34, -2.66, 0.028)], seg=10, flach=0.7)
    with ding('mishka', von=(2.0, -2.2), frei=True):                                # Teddy schaut aus der Truhe
        x, z = 0.68, -2.2
        kugel('h_leder', 0.11, x, 0.45, z, sy=1.1, seg=14, ringe=10); kugel('h_leder', 0.092, x + 0.02, 0.63, z, seg=16, ringe=10)
        for s in (-1, 1):
            kugel('h_leder', 0.033, x, 0.715, z + s * 0.07, seg=10, ringe=6)
            kugel('dunkel', 0.011, x + 0.104, 0.65, z + s * 0.032, seg=8, ringe=5)
            schlauch('h_leder', [(x + 0.03, 0.52, z + s * 0.09, 0.038), (x + 0.11, 0.44, z + s * 0.14, 0.034)], seg=8)
        kugel('h_creme', 0.042, x + 0.098, 0.61, z, sy=0.8, seg=10, ringe=6); kugel('dunkel', 0.014, x + 0.138, 0.62, z, seg=8, ringe=5)
    # Briefe auf einer flachen Kiste davor
    with ding('yashchik', von=(2.2, -1.9)):
        kiste('h_brett', 1.2, 0, -2.52, 1.62, 0.26, -2.05, r=0.008)
        for y in (0.06, 0.16):
            kiste('h_brett', 1.62, y, -2.5, 1.632, y + 0.06, -2.07, r=0.003)
    with ding('pismo', von=(2.2, -1.9), frei=True, plus=0.015):
        with gruppe((1.36, 0.27, -2.28), 14):
            for i in range(4):
                kiste('h_papier', 1.26, 0.262 + i * 0.009, -2.34, 1.45, 0.27 + i * 0.009, -2.22, r=0)
            bild('umschlag', (1.26, 0.299, -2.22), (1.45, 0.299, -2.22), (1.45, 0.299, -2.34), (1.26, 0.299, -2.34))
            kiste('h_rot', 1.34, 0.262, -2.344, 1.362, 0.302, -2.216, r=0)
        with gruppe((1.5, 0.264, -2.16), -22):
            bild('brief', (1.39, 0.264, -2.08), (1.6, 0.264, -2.08), (1.6, 0.264, -2.23), (1.39, 0.264, -2.23))
    with ding('svecha', von=(2.2, -1.9), frei=True):
        zylinder('messing', 0.05, 0.012, 1.33, 0.26, -2.44, 16); zylinder('h_waesche', 0.018, 0.13, 1.33, 0.272, -2.44, 10)
        schlauch('h_glut', [(1.33, 0.408, -2.44, 0.005), (1.33, 0.425, -2.44, 0.011), (1.33, 0.458, -2.44, 0.001)], seg=8)


def _koffer(mat, x1, y1, z1, x2, y2, z2):
    with ding('chemodan', von=(2.0, -1.3)):
        kiste(mat, x1, y1, z1, x2, y2, z2, r=0.03, seg=2)
        for z in (z1 + 0.09, z2 - 0.14):
            kiste('h_leder', x1 - 0.004, y1 - 0.001, z, x2 + 0.004, y2 + 0.004, z + 0.05, r=0.004)
        ym, zm = (y1 + y2) / 2, (z1 + z2) / 2
        rohr('dunkel', [(x2, ym, zm - 0.07), (x2 + 0.045, ym, zm - 0.06), (x2 + 0.045, ym, zm + 0.06), (x2, ym, zm + 0.07)], 0.012, seg=8, rund=0.02)
        for z in (zm - 0.13, zm + 0.11):
            kiste('messing', x2 - 0.002, y2 - 0.07, z, x2 + 0.012, y2 - 0.035, z + 0.03, r=0.002)


def koffer():
    _koffer('koffer', 0.18, 0.0, -1.78, 0.98, 0.27, -1.08)
    _koffer('tasche_gruen', 0.22, 0.272, -1.72, 0.9, 0.48, -1.14)
    _koffer('tasche_braun', 0.28, 0.482, -1.66, 0.8, 0.64, -1.2)
    with ding('shlyapa', von=(2.0, -1.3), frei=True):
        x, z = 0.55, -1.42
        dreh('h_karton', [(0.18, 0), (0.185, 0.012), (0.105, 0.022), (0.098, 0.11), (0.07, 0.135), (0, 0.14)], x, 0.644, z, 22)
        dreh('h_rot', [(0.108, 0), (0.104, 0.035)], x, 0.668, z, 22, offen=True)


def spielzeug(r):
    # Schaukelpferd unter dem Fenster, schaut nach Osten
    x, z = 2.55, -3.72
    with ding('loshadka', von=(2.6, -2.5)):
        for dz in (-0.14, 0.14):
            rohr('h_rot', [(x - 0.55 + i * 0.11, 0.025 + 0.16 * ((i - 5) / 5) ** 2, z + dz) for i in range(11)], 0.025, seg=8)
            rohr('h_holz', [(x - 0.24, 0.05, z + dz), (x - 0.19, 0.46, z + dz * 0.55)], 0.026, seg=8)
            rohr('h_holz', [(x + 0.24, 0.05, z + dz), (x + 0.19, 0.46, z + dz * 0.55)], 0.026, seg=8)
        for dx in (-0.36, 0.36):
            rohr('h_holz', [(x + dx, 0.09, z - 0.14), (x + dx, 0.09, z + 0.14)], 0.018, seg=6)
    with ding('loshadka', von=(2.6, -2.5), frei=True):
        schlauch('h_weissholz', [(x - 0.3, 0.52, z, 0.03), (x - 0.25, 0.53, z, 0.11), (x - 0.08, 0.51, z, 0.12), (x + 0.12, 0.52, z, 0.12), (x + 0.24, 0.55, z, 0.09)], seg=14)
        schlauch('h_weissholz', [(x + 0.16, 0.55, z, 0.085), (x + 0.26, 0.72, z, 0.06), (x + 0.32, 0.84, z, 0.055)], seg=12)
        schlauch('h_weissholz', [(x + 0.28, 0.86, z, 0.062), (x + 0.37, 0.83, z, 0.055), (x + 0.47, 0.76, z, 0.035)], seg=12)
        for s in (-1, 1):
            dreh('h_weissholz', [(0.022, 0), (0, 0.065)], x + 0.29, 0.9, z + s * 0.035, 8)
            kugel('dunkel', 0.01, x + 0.385, 0.85, z + s * 0.048, seg=8, ringe=5)
        schlauch('h_holz_dunkel', [(x + 0.26, 0.91, z, 0.03), (x + 0.2, 0.82, z, 0.045), (x + 0.12, 0.68, z, 0.035), (x + 0.07, 0.6, z, 0.012)], seg=10)
        schlauch('h_holz_dunkel', [(x - 0.29, 0.55, z, 0.03), (x - 0.4, 0.5, z, 0.055), (x - 0.45, 0.33, z, 0.02)], seg=10)
        w.polster('h_rot', x - 0.14, 0.6, z - 0.1, x + 0.07, 0.66, z + 0.1, r=0.025, fein=2)
        rohr('h_rot', [(x + 0.4, 0.8, z + 0.055), (x + 0.1, 0.66, z + 0.11), (x, 0.65, z + 0.1)], 0.007, seg=5)


def uhr_und_wand(r):
    x, z = 1.5, -4.42
    with ding('chasy', von=(2.2, -3.0)):                                            # Standuhr
        kiste('h_holz_dunkel', x - 0.2, 0, -4.595, x + 0.2, 0.34, z + 0.13, r=0.012)
        kiste('h_holz_dunkel', x - 0.14, 0.34, -4.59, x + 0.14, 1.42, z + 0.09, r=0.01)
        kiste('h_holz_dunkel', x - 0.2, 1.42, -4.595, x + 0.2, 1.86, z + 0.13, r=0.012)
        kiste('h_holz_dunkel', x - 0.17, 1.86, -4.59, x + 0.17, 1.93, z + 0.1, r=0.03, seg=2)
        kiste('dunkel', x - 0.095, 0.48, z + 0.085, x + 0.095, 1.3, z + 0.094, r=0.004)
        rohr('messing', [(x + 0.02, 1.28, z + 0.102), (x - 0.025, 0.72, z + 0.102)], 0.006, seg=6)
        kugel('messing', 0.055, x - 0.028, 0.68, z + 0.103, sy=1.0, seg=16, ringe=10)
        bild('zifferblatt', (x - 0.14, 1.49, z + 0.133), (x + 0.14, 1.49, z + 0.133), (x + 0.14, 1.77, z + 0.133), (x - 0.14, 1.77, z + 0.133))
    for feld, a, y, br, h, rahmen in (('foto_hochzeit', 2.02, 1.66, 0.25, 0.31, 'messing'), ('foto_oma', 1.98, 1.24, 0.19, 0.24, 'ch_balken')):
        r.bild(feld, 'N', a, y, br, h, wort='fotografiya', rahmen=rahmen, rand=0.025)
    with ding('klyuch', von=(2.8, -3.0), frei=True, plus=0.02):                      # Schlüssel am Nagel
        kx = 3.45
        kugel('dunkel', 0.012, kx, 1.75, -4.58, seg=8, ringe=5)
        rohr('messing', [(kx + 0.028 * math.sin(i * 0.785), 1.71 + 0.028 * math.cos(i * 0.785), -4.583) for i in range(9)], 0.007, seg=6)
        rohr('messing', [(kx, 1.682, -4.583), (kx, 1.585, -4.583)], 0.008, seg=6)
        for y in (1.59, 1.615):
            kiste('messing', kx, y, -4.589, kx + 0.03, y + 0.014, -4.577, r=0.002)
    # Uniformjacke auf dem Bügel
    x, z = 3.88, -4.5
    with ding('mundir', von=(3.6, -3.1), frei=True):
        rohr('messing', [(x, 1.66, -4.595), (x, 1.66, z), (x, 1.6, z + 0.02)], 0.006, seg=6)
        rohr('h_holz', [(x - 0.2, 1.53, z), (x, 1.6, z), (x + 0.2, 1.53, z)], 0.016, seg=8)
        w.polster('ch_oliv', x - 0.21, 0.86, z - 0.07, x + 0.21, 1.53, z + 0.05, r=0.05, wulst=0.012, ohne=())
        for s in (-1, 1):
            schlauch('ch_oliv', [(x + s * 0.17, 1.5, z, 0.065), (x + s * 0.27, 1.3, z, 0.055), (x + s * 0.29, 0.93, z + 0.02, 0.045)], seg=10, flach=0.8)
            kiste('h_rot', x + s * 0.1 - 0.05, 1.512, z - 0.03, x + s * 0.1 + 0.05, 1.54, z + 0.064, r=0.004)
            kiste('ch_oliv', x + s * 0.11 - 0.055, 1.17, z + 0.052, x + s * 0.11 + 0.055, 1.27, z + 0.072, r=0.008)
        for i in range(5):
            kugel('messing', 0.019, x, 1.42 - i * 0.12, z + 0.068, sy=1.0, seg=10, ringe=6)
        kiste('messing', x - 0.15, 1.34, z + 0.062, x - 0.08, 1.37, z + 0.072, r=0.002); kugel('messing', 0.022, x - 0.115, 1.31, z + 0.068, seg=10, ringe=6)
    r.bild('plakat', 'S', 1.75, 1.35, 0.5, 0.69, wort='plakat', rahmen='ch_balken', rand=0.02)


def grammofon():
    x1, x2, z1, z2 = 4.3, 4.92, -3.85, -3.2
    kit.tisch('h_holz', x1, z1, x2, z2, y=0.55, wort='stolik', von=(3.2, -2.9), bein=0.045)
    xm, zm = 4.63, -3.52
    with ding('grammofon', von=(3.2, -2.9), frei=True):
        kiste('h_holz_dunkel', xm - 0.21, 0.552, zm - 0.21, xm + 0.21, 0.71, zm + 0.21, r=0.014)
        rohr('messing', [(xm + 0.21, 0.63, zm), (xm + 0.27, 0.63, zm), (xm + 0.27, 0.56, zm + 0.08)], 0.009, seg=8, rund=0.02)
        kugel('h_holz', 0.022, xm + 0.27, 0.56, zm + 0.09, seg=10, ringe=6)
        rohr('chrom', [(xm + 0.15, 0.71, zm - 0.14), (xm + 0.15, 0.775, zm - 0.14), (xm + 0.04, 0.762, zm + 0.06)], 0.01, seg=8, rund=0.02)
    with ding('grammofon', von=(3.2, -2.9), frei=True):                              # Trichter: öffnet sich nach Westen/Süden in den Raum
        rohr('ch_trichter', [(xm + 0.1, 0.71, zm - 0.17), (xm + 0.12, 0.93, zm - 0.18), (xm + 0.02, 1.02, zm - 0.12)], 0.028, seg=10, rund=0.1)
        from mathutils import Matrix
        dreh('ch_trichter', [(0, 0), (0.03, 0), (0.05, 0.1), (0.085, 0.19), (0.14, 0.26), (0.23, 0.31)], 0, 0, 0, 24, offen=True)
        a, ziel = w.TEILE[-1], Vector((-0.72, 0.42, 0.55)).normalized()
        dreh('h_holz_dunkel', [(0.026, 0.004), (0.046, 0.104), (0.08, 0.193), (0.134, 0.262), (0.226, 0.313)][::-1], 0, 0, 0, 24, offen=True)
        dreh('ch_trichter', [(0.222, 0.3), (0.238, 0.308), (0.23, 0.318), (0.222, 0.3)], 0, 0, 0, 24, offen=True)
        q = w.P(0, 1, 0).rotation_difference(w.P(*ziel))
        m = Matrix.Translation(w.P(xm + 0.02, 1.02, zm - 0.12)) @ q.to_matrix().to_4x4()
        for o in w.TEILE[-3:]:
            o.data.transform(m)
    with ding('plastinka', von=(3.2, -2.9), frei=True):
        zylinder('dunkel', 0.17, 0.008, xm - 0.02, 0.718, zm + 0.02, 30, fase=0.002)
        bild('etikett', (xm - 0.075, 0.7275, zm + 0.075), (xm + 0.035, 0.7275, zm + 0.075), (xm + 0.035, 0.7275, zm - 0.035), (xm - 0.075, 0.7275, zm - 0.035))
    with ding('plastinka', von=(3.2, -2.9), frei=True):                              # weitere Platten lehnen am Tisch
        for i, m in enumerate(('h_karton', 'h_petrol', 'h_rost', 'h_senf')):
            x = 4.19 - i * 0.022
            vieleck(m, [(x, 0.0, -3.62), (x, 0.0, -3.28), (x + 0.085, 0.34, -3.28), (x + 0.085, 0.34, -3.62)], (-1, 0.25, 0))


def naehen():
    x1, x2, z1, z2 = 4.72, 5.36, -3.05, -2.35
    with ding('shveyka', von=(3.7, -2.4)):
        kiste('h_holz', x1, 0.68, z1, x2, 0.72, z2, r=0.008)
        for z in (z1 + 0.06, z2 - 0.06):                                             # gusseisernes Gestell
            for s in (-1, 1):
                rohr('dunkel', [(5.04 + s * 0.27, 0.0, z), (5.04 + s * 0.06, 0.34, z), (5.04 + s * 0.24, 0.68, z)], 0.018, seg=6, rund=0.15)
        rohr('dunkel', [(5.04, 0.34, z1 + 0.06), (5.04, 0.34, z2 - 0.06)], 0.012, seg=6)
        kiste('dunkel', 4.86, 0.08, -2.88, 5.2, 0.1, -2.52, r=0.004)
    with ding('shveyka', von=(3.7, -2.4), frei=True):
        zm = -2.7
        kiste('dunkel', 4.92, 0.72, zm - 0.21, 5.12, 0.755, zm + 0.23, r=0.012)
        schlauch('dunkel', [(5.02, 0.75, zm - 0.15, 0.05), (5.02, 0.9, zm - 0.15, 0.048), (5.02, 0.975, zm - 0.08, 0.045), (5.02, 0.975, zm + 0.12, 0.04)], seg=12)
        kiste('dunkel', 4.975, 0.86, zm + 0.09, 5.065, 1.0, zm + 0.19, r=0.025, seg=2)
        rohr('chrom', [(5.02, 0.87, zm + 0.14), (5.02, 0.76, zm + 0.14)], 0.005, seg=5)
        dreh('messing', [(0.062, 0), (0.07, 0.012), (0.062, 0.024)], 0, 0, 0, 20)
        from mathutils import Matrix
        w.TEILE[-1].data.transform(Matrix.Translation(w.P(5.02, 0.94, zm - 0.205)) @ Matrix.Rotation(math.radians(90), 4, 'X'))
        kiste('messing', 4.968, 0.9, zm - 0.06, 4.974, 0.955, zm + 0.06, r=0.001)
        zylinder('h_rot', 0.022, 0.05, 5.02, 1.02, zm - 0.02, 12)
    with ding('tkan', von=(3.7, -2.4), frei=True):
        w.polster('ch_tuch', 4.76, 0.722, -2.64, 5.02, 0.748, -2.4, r=0.012, fein=2)
        schlauch('ch_tuch', [(4.79, 0.74, -2.52, 0.05), (4.69, 0.69, -2.52, 0.045), (4.69, 0.45, -2.52, 0.075)], seg=9, flach=1.0)


def ost():
    # Spiegel, Samowar, Schachteln, Puppe unter der Ostschräge
    with ding('zerkalo', von=(3.8, -1.9)):
        x, z = 5.12, -1.95
        for dz in (-0.27, 0.27):
            rohr('ch_balken', [(x, 0, z + dz), (x, 0.85, z + dz)], 0.02, seg=8); rohr('ch_balken', [(x - 0.18, 0.02, z + dz), (x + 0.18, 0.02, z + dz)], 0.022, seg=8)
        from mathutils import Matrix
        for mat, rad, t in (('ch_balken', 0.25, 0.04), ('spiegel', 0.215, 0.044)):
            dreh(mat, [(rad, 0), (rad, t)], 0, 0, 0, 28)
            w.TEILE[-1].data.transform(Matrix.Translation(w.P(x + 0.025 - (0.004 if mat == 'spiegel' else 0), 0.78, z)) @ Matrix.Diagonal((1, 1, 1.45, 1)) @ Matrix.Rotation(math.radians(-90), 4, 'Y'))
    with ding('korobka', von=(3.8, -1.3)):
        kiste('h_karton', 4.74, 0, -1.48, 5.24, 0.36, -0.98, r=0.01)
        kiste('h_papier', 4.735, 0.2, -1.3, 4.745, 0.27, -1.15, r=0)
    with ding('samovar', von=(3.8, -1.3), frei=True):
        x, z = 4.98, -1.23
        dreh('messing', [(0.09, 0), (0.095, 0.02), (0.05, 0.05), (0.06, 0.08), (0.14, 0.14), (0.15, 0.26), (0.11, 0.35), (0.12, 0.365), (0.05, 0.4), (0.035, 0.45), (0.05, 0.47), (0, 0.475)], x, 0.362, z, 24)
        for s in (-1, 1):
            rohr('messing', [(x, 0.66, z + s * 0.13), (x, 0.66, z + s * 0.21), (x, 0.56, z + s * 0.21), (x, 0.56, z + s * 0.14)], 0.012, seg=8, rund=0.03)
        rohr('messing', [(x - 0.14, 0.52, z), (x - 0.24, 0.51, z), (x - 0.24, 0.475, z)], 0.012, seg=8, rund=0.02); kiste('h_holz_dunkel', x - 0.22, 0.522, z - 0.025, x - 0.19, 0.545, z + 0.025, r=0.005)
    with ding('korobka', von=(3.8, -0.8)):
        kiste('h_karton', 4.66, 0, -0.9, 5.4, 0.42, -0.3, r=0.01); kiste('h_karton', 4.78, 0.422, -0.82, 5.22, 0.68, -0.42, r=0.01)
        kiste('h_creme', 4.655, 0.12, -0.7, 4.665, 0.3, -0.5, r=0); kiste('h_creme', 4.99, 0.421, -0.821, 5.05, 0.682, -0.419, r=0)
    with ding('kukla', von=(3.8, -0.8), frei=True):
        x, z = 4.88, -0.63
        dreh('h_rot', [(0.1, 0), (0.085, 0.04), (0.04, 0.17), (0.03, 0.19), (0, 0.19)], x, 0.682, z, 16)
        kugel('h_rosa', 0.062, x, 0.93, z, seg=14, ringe=10); kugel('h_senf', 0.068, x + 0.012, 0.95, z, sy=0.95, seg=14, ringe=10)
        kugel('h_rosa', 0.055, x - 0.02, 0.925, z, seg=14, ringe=10)
        for s in (-1, 1):
            schlauch('h_senf', [(x, 0.95, z + s * 0.06, 0.018), (x - 0.01, 0.84, z + s * 0.085, 0.014)], seg=8)
            kugel('dunkel', 0.008, x - 0.072, 0.93, z + s * 0.02, seg=8, ringe=5)
            schlauch('h_rot', [(x, 0.83, z + s * 0.04, 0.02), (x - 0.07, 0.76, z + s * 0.1, 0.014)], seg=8)
            schlauch('h_rosa', [(x - 0.03, 0.7, z + s * 0.04, 0.022), (x - 0.19, 0.7, z + s * 0.065, 0.018)], seg=8)
    with ding('lyzhi', von=(3.8, -0.7)):
        for dz in (0.0, 0.09):
            rohr('h_eiche', [(5.0, 0.0, -0.2 - dz), (5.5, 1.11, -0.2 - dz), (5.5, 1.13, -0.2 - dz)], 0.022, seg=6)


def west():
    # Aufgerollter Teppich, Globus, Vogelkäfig
    with ding('kovyor', von=(1.9, -3.4)):
        w.rolle('h_rost', 0.15, 1.1, 0.19, 0.15, -3.8, achse='z')
    with ding('yashchik', von=(2.0, -3.3)):
        kiste('h_brett', 0.45, 0, -4.55, 1.0, 0.38, -4.05, r=0.008)
    with ding('globus', von=(2.0, -3.3), frei=True):
        x, z = 0.72, -4.3
        zylinder('h_holz_dunkel', 0.09, 0.02, x, 0.38, z, 16); rohr('messing', [(x, 0.39, z), (x, 0.46, z)], 0.012, seg=8)
        r = 0.16
        dreh_bild('globus', [(r * math.sin(math.pi * i / 12), r - r * math.cos(math.pi * i / 12)) for i in range(13)], x, 0.455, z, seg=24, blick=60)
        rohr('messing', [(x + (r + 0.014) * math.sin(a) * 0.45, 0.615 - (r + 0.014) * math.cos(a), z + (r + 0.014) * math.sin(a) * 0.89) for a in [i * math.pi / 8 for i in range(9)]], 0.006, seg=6)
    with ding('kletka', von=(2.0, -0.8), frei=True):
        x, z, y = 0.62, -0.68, 0.46
        zylinder('messing', 0.19, 0.03, x, y, z, 24)
        for i in range(14):
            a = i * math.tau / 14
            rohr('messing', [(x + 0.18 * math.sin(a), y + 0.02, z + 0.18 * math.cos(a)), (x + 0.18 * math.sin(a), y + 0.36, z + 0.18 * math.cos(a)), (x + 0.11 * math.sin(a), y + 0.49, z + 0.11 * math.cos(a)), (x, y + 0.53, z)], 0.005, seg=5, rund=0.08)
        for yy, rr in ((y + 0.19, 0.182), (y + 0.36, 0.182)):
            rohr('messing', [(x + rr * math.sin(i * math.tau / 20), yy, z + rr * math.cos(i * math.tau / 20)) for i in range(21)], 0.006, seg=5)
        rohr('messing', [(x, y + 0.53, z), (x, y + 0.6, z)], 0.008, seg=6); rohr('h_holz', [(x - 0.14, y + 0.17, z), (x + 0.14, y + 0.17, z)], 0.008, seg=6)
    with ding('yashchik', von=(2.0, -0.8)):
        kiste('h_brett', 0.38, 0, -0.93, 0.88, 0.46, -0.43, r=0.008)


def _netz(mitte_punkt, ecken):
    """Spinnennetz: Speichen zu den Eckpunkten, darum drei Ringe."""
    m = Vector(mitte_punkt); rand = []
    for a, b in zip(ecken, ecken[1:] + ecken[:1]):
        for t in (0, 0.34, 0.67):
            rand.append(Vector(a).lerp(Vector(b), t))
    for p in rand:
        rohr('ch_netz', [m, p], 0.0022, seg=3)
    for f in (0.2, 0.4, 0.6, 0.8):
        ring = [m.lerp(p, f * (1 + (0.05 if i % 2 else -0.05))) for i, p in enumerate(rand)]
        rohr('ch_netz', ring + ring[:1], 0.0018, seg=3)


def netze():
    with ding('pautina', von=(2.0, -3.2), frei=True, plus=0):
        _netz((0.3, 1.05, -4.33), [(0.015, 1.14, -3.85), (0.015, 0.45, -4.2), (0.35, 0.62, -4.585), (0.72, 1.55, -4.585), (0.25, 1.3, -4.45)])
    with ding('pauk', von=(2.0, -3.2), frei=True, plus=0.04):
        x, y, z = 0.72, 0.78, -3.92
        rohr('ch_netz', [(x, y + 0.02, z), (0.3, 1.2, -4.2)], 0.0015, seg=3)
        kugel('dunkel', 0.022, x, y, z, seg=10, ringe=6); kugel('dunkel', 0.013, x + 0.018, y - 0.02, z + 0.012, seg=8, ringe=5)
        for i in range(8):
            a = i * 0.785 + 0.4
            rohr('dunkel', [(x, y, z), (x + 0.035 * math.cos(a), y + 0.035 * math.sin(a), z + 0.015), (x + 0.062 * math.cos(a), y + 0.045 * math.sin(a) - 0.02, z + 0.008)], 0.0028, seg=4)
    with ding('pautina', von=(3.8, -3.3), frei=True, plus=0):
        _netz((5.2, 1.2, -4.38), [(5.585, 1.14, -3.95), (5.585, 0.6, -4.3), (5.2, 0.85, -4.585), (4.85, 1.6, -4.585), (5.3, 1.34, -4.45)])


def boden_dinge():
    with ding('gazety', von=(2.2, -0.8)):
        x, z = 1.05, -0.3
        for i in range(9):
            d = (i % 3) * 0.012
            kiste('h_papier', 0.93 + d, i * 0.022, -0.45 - d * 0.5, 1.23 + d, i * 0.022 + 0.02, -0.22 - d * 0.5, r=0.002)
        bild('zeitung', (0.93, 0.1995, -0.22), (1.23, 0.1995, -0.22), (1.23, 0.1995, -0.45), (0.93, 0.1995, -0.45))
    with ding('knigi', von=(3.7, -3.0), frei=True):
        for i, m in enumerate(('h_buch_rot', 'h_buch_blau', 'h_buch_ocker', 'h_buch_gruen')):
            d = (i % 2) * 0.02
            kiste(m, 3.55 + d, i * 0.05, -4.4 - d, 3.85 + d, i * 0.05 + 0.047, -4.18 - d, r=0.006)
            kiste('h_papier', 3.56 + d, i * 0.05 + 0.008, -4.18 - d, 3.84 + d, i * 0.05 + 0.039, -4.175 - d, r=0)
    with ding('karta', von=(2.8, -0.8), frei=True):                                   # Schatzkarte auf dem Teppich
        with gruppe((2.55, 0.02, -1.6), -16):
            bild('karte', (2.32, 0.02, -1.43), (2.78, 0.02, -1.43), (2.78, 0.02, -1.76), (2.32, 0.02, -1.43 - 0.33))
    with ding('sanki', von=(2.3, -3.4)):
        for dx in (0.0, 0.3):
            x = 1.62 + dx
            rohr('h_rot', [(x, 0.03, -4.53), (x, 0.03, -4.0), (x, 0.09, -3.9), (x, 0.17, -3.93)], 0.016, seg=6, rund=0.07)
            for z in (-4.45, -4.1):
                rohr('dunkel', [(x, 0.03, z), (x, 0.18, z)], 0.012, seg=6)
        for i in range(4):
            kiste('h_eiche', 1.59 + i * 0.095, 0.175, -4.52, 1.665 + i * 0.095, 0.198, -4.02, r=0.005)
