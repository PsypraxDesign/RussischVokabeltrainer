"""Wintergarten (Modul zimniy_sad), 5,0 × 4,6 m: große Fenster im Norden und Westen, ein Fenster im Osten, Tür im Süden.
Schaukelstuhl auf dem runden Teppich, Papagei im Käfig, Palme und Zitronenbaum in den Ecken, Brunnen, Tomaten, Pflanztisch."""
import math
import random

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, blatt, ding, dreh, kiste, kugel, material, rohr, schlauch, topfpflanze, zylinder

AUGEN = [(0.5, -4.1, 4.5, -0.35)]
RASTER = 0.42
MITTEL = 0.6
WELT = (0.1, 0.12, 0.14)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)


def bau():
    stoffe.alles(); kit.tafel('zimniy_sad')
    material('zs_wand', '#f1e8d2', 'korn', 0.5, glanz=0.04, rau=0.9)
    material('zs_boden', '#c9845c', 'bodenfliese', 0.9, glanz=0.45, rau=0.35, laengs=False)
    material('zs_rahmen', '#4c6d58', glanz=0.35, rau=0.4)
    material('zs_stein', '#c9c4b6', 'beton', 0.8, glanz=0.15, rau=0.7, laengs=False)
    material('zs_wasser', '#6fb6c9', glanz=0.9, rau=0.08)
    material('zs_federn', '#2f9a58', 'fell', 0.12, glanz=0.2, rau=0.6)
    material('zs_blau', '#2f7fb0', glanz=0.45, rau=0.3)
    material('zs_bluete', '#d2539a', glanz=0.15, rau=0.6, doppel=True)
    r = Raum(5.0, 4.6, 2.8, waende='zs_wand', boden='zs_boden', rahmen='zs_rahmen', tuer='zs_rahmen', aussicht='himmel', fensterlicht=0.7,
             fenster=[('N', 0.2, 1.6, 0.55, 2.5), ('N', 1.8, 3.2, 0.55, 2.5), ('N', 3.4, 4.8, 0.55, 2.5),
                      ('W', -4.25, -2.75, 0.55, 2.5), ('W', -2.55, -1.05, 0.55, 2.5), ('O', -3.75, -2.25, 0.55, 2.5)],
             tueren=[('S', 0.5, 1.4, 2.05)])
    r.schalter('S', 1.62); r.steckdose('S', 3.9, 0.3); r.heizung('O', -3.6, -2.4, y=0.45)
    kit.hindernis(3.65, -4.6, 5.0, -3.5)                       # unter der Palmenkrone steht niemand
    palme(); zitrone(); kakteen(); tisch_orchideen(); schaukelstuhl(); papagei(); brunnen(); tomaten(); giesskanne(); sofa(); pflanztisch()
    grosses_gruen(); wand_dinge(r); haengeampel()
    teppich_rund(1.55, -2.45, 0.72)
    kit.deckenlampe(2.5, -2.3, 2.8, r=0.26, art='kugel', watt=14, wort='lampa')
    aufhellung(r, 16)


def teppich_rund(x, z, rad):
    with ding('kovyor', frei=True):
        zylinder('h_korb', rad - 0.01, 0.01, x, 0.0, z, 48, fase=0.003)
        import bmesh
        wk = kit._wk
        bm = bmesh.new(); lage = bm.loops.layers.uv.new('bild')
        n = 48
        mitte = bm.verts.new((x, 0.0125, z))
        rand = [bm.verts.new((x + rad * math.cos(2 * math.pi * i / n), 0.0125, z + rad * math.sin(2 * math.pi * i / n))) for i in range(n)]
        for i in range(n):
            f = bm.faces.new((mitte, rand[(i + 1) % n], rand[i]))
            for l in f.loops:
                c = l.vert.co
                l[lage].uv = wk.uv('teppich', 0.5 + (c.x - x) / (2 * rad) * 0.98, 0.5 - (c.z - z) / (2 * rad) * 0.98)
        w.fertig(bm, 'w_bilder', uv='fertig')


def kette(mat, punkte, r, seg=6, teile=1):
    """Linienzug aus einzelnen Stücken: jedes bekommt seinen eigenen engen Klickquader (ein Bogen am Stück finge alles darin ab)."""
    for a, b in zip(punkte, punkte[1:]):
        for k in range(teile):
            p = tuple(a[i] + (b[i] - a[i]) * k / teile for i in range(3))
            q = tuple(a[i] + (b[i] - a[i]) * (k + 1) / teile for i in range(3))
            rohr(mat, [p, q], r, seg=seg)


def topf(x, z, r, h, mat='h_ton', y=0.0):
    dreh(mat, [(r * 0.68, 0), (r, h * 0.85), (r * 1.1, h * 0.86), (r * 1.1, h), (r * 0.93, h), (r * 0.9, h * 0.9), (0, h * 0.9)], x, y, z, 20)
    dreh('h_erde', [(r * 0.89, h * 0.9 + 0.004), (0, h * 0.9 + 0.006)], x, y, z, 20, offen=True)


def palme():
    x, z = 4.45, -4.12
    with ding('gorshok', von=(3.4, -2.9)):
        topf(x, z, 0.23, 0.42)
    with ding('palma', von=(3.4, -2.9), plus=-0.02):
        yy, xx = 0.4, x
        for i in range(12):
            dreh('h_rinde', [(0.052 - i * 0.002, 0), (0.063 - i * 0.002, 0.03), (0.047 - i * 0.002, 0.13)], xx, yy, z, 10)
            yy += 0.13; xx -= 0.006
    with ding('palma', von=(3.4, -2.9), frei=True, plus=-0.08):
        for i in range(17):
            a = i * 137.5
            lang = 0.72 + 0.22 * (i % 3) / 2
            hb = 0.3 + 0.5 * (i % 4) / 3
            _wedel(xx, yy + 0.02, z, a, lang, hb)
        for i in range(3):
            kugel('h_senf', 0.035, xx + 0.05 * math.cos(i * 2.1), yy - 0.02, z + 0.05 * math.sin(i * 2.1), seg=8, ringe=5)


def _wedel(x, y, z, grad, lang, hebung):
    """Palmwedel: Mittelrippe im Bogen mit vielen schmalen Fiedern."""
    a = math.radians(grad)
    vx, vz = math.sin(a), math.cos(a)

    def punkt(t):
        px, pz = x + vx * lang * t, z + vz * lang * t
        py = y + lang * (hebung * 1.3 * t - 0.95 * t * t)
        return (min(4.96, max(0.04, px)), min(2.75, py), min(-0.04, max(-4.56, pz)))
    kette('h_blatt', [punkt(i / 6) for i in range(7)], 0.006, seg=4)
    for i in range(1, 9):
        t = i / 9.3
        p = punkt(t)
        for s in (-1, 1):
            w_ = grad + s * 52
            blatt(p[0], p[1], p[2], w_, 0.2 * (1 - 0.4 * t) * (1.0 if p[0] < 4.75 and p[2] > -4.35 else 0.5), 0.036, hebung=0.15, bogen=0.8, teile=3)


def zitrone():
    x, z = 0.52, -4.1
    with ding('limonnoe_derevo', von=(1.6, -3.0)):
        kiste('h_weissholz', x - 0.21, 0.02, z - 0.21, x + 0.21, 0.42, z + 0.21, r=0.015)
        kiste('h_erde', x - 0.18, 0.4, z - 0.18, x + 0.18, 0.425, z + 0.18, r=0)
        for dx in (-0.22, 0.19):
            for dz in (-0.22, 0.19):
                kiste('zs_rahmen', x + dx, 0, z + dz, x + dx + 0.03, 0.47, z + dz + 0.03, r=0.006)
    with ding('limonnoe_derevo', von=(1.6, -3.0), frei=True, plus=-0.05):
        rohr('h_rinde', [(x, 0.4, z), (x + 0.03, 0.75, z), (x, 1.05, z)], 0.028, seg=8)
        rnd = random.Random(5)
        for i in range(260):
            u, v, t = rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1)
            if u * u + v * v + t * t > 1:
                continue
            blatt(x + u * 0.3, 1.33 + v * 0.31, z + t * 0.27, rnd.uniform(0, 360), 0.15, 0.072, hebung=rnd.uniform(-0.2, 0.7), bogen=0.6, mat='h_blatt_dunkel' if i % 3 else 'h_blatt', teile=3)
    for i, (dx, dy, dz) in enumerate(((0.19, 1.2, 0.27), (-0.11, 1.4, 0.3), (0.08, 1.56, 0.23), (0.31, 1.4, 0.05), (-0.22, 1.17, 0.21))):
        with ding('limon', von=(1.6, -3.0), frei=True, plus=0.035):
            kugel('h_senf', 0.055, x + dx, dy, z + dz, sy=1.22, seg=12, ringe=8)


def kakteen():
    """Stufenregal an der Westwand zwischen den Fenstern."""
    x0, z0, z1 = 0.02, -2.0, -1.15
    with ding('polka', von=(1.5, -1.7)):
        for h, d in ((0.3, 0.5), (0.62, 0.32)):
            kiste('h_eiche', x0, h, z0, x0 + d, h + 0.025, z1, r=0.006)
        for z in (z0 + 0.02, z1 - 0.06):
            kiste('h_eiche', x0 + 0.004, 0, z, x0 + 0.044, 0.62, z + 0.04, r=0.005)
            kiste('h_eiche', x0 + 0.42, 0, z, x0 + 0.46, 0.3, z + 0.04, r=0.005)
            kiste('h_eiche', x0 + 0.26, 0.32, z, x0 + 0.3, 0.62, z + 0.04, r=0.005)

    def kaktus(x, y, z, rad, h, bluete=False, arme=False):
        with ding('kaktus', von=(1.5, -1.7), frei=True):
            topf(x, z, rad * 1.35, rad * 1.9, y=y)
        with ding('kaktus', von=(1.5, -1.7), frei=True):
            o = y + rad * 1.7
            prof = [(rad * 0.75, 0), (rad, h * 0.22), (rad, h * 0.7), (rad * 0.72, h * 0.9), (0, h)]
            dreh('h_blatt', prof, x, o, z, 10, scharf=20)
            for i in range(26):                                                      # Stacheln
                a, t = i * 2.4, 0.12 + 0.75 * (i % 9) / 9
                px, pz = math.cos(a), math.sin(a)
                rohr('h_creme', [(x + px * rad * 0.95, o + h * t, z + pz * rad * 0.95), (x + px * (rad + 0.017), o + h * t + 0.008, z + pz * (rad + 0.017))], 0.0016, seg=3)
            if arme:
                for s in (-1, 1):
                    rohr('h_blatt', [(x, o + h * 0.42, z + s * rad * 0.8), (x, o + h * 0.45, z + s * rad * 1.9), (x, o + h * 0.78, z + s * rad * 1.95)], rad * 0.42, seg=8, rund=rad * 0.8)
            if bluete:
                for i in range(9):
                    blatt(x, o + h - 0.014 + i * 0.0025, z, i * 40, rad * 1.7, rad * 0.8, hebung=0.9, bogen=0.5, mat='zs_bluete', teile=3)
                kugel('h_senf', rad * 0.3, x, o + h + 0.012, z, seg=8, ringe=5)
    kaktus(0.15, 0.645, -1.85, 0.05, 0.22, arme=True)
    kaktus(0.17, 0.645, -1.55, 0.055, 0.11, bluete=True)
    kaktus(0.15, 0.645, -1.3, 0.038, 0.17)
    kaktus(0.38, 0.325, -1.75, 0.045, 0.07)
    kaktus(0.38, 0.325, -1.48, 0.038, 0.13)
    kaktus(0.38, 0.325, -1.27, 0.05, 0.06)
    with ding('opryskivatel', von=(1.5, -1.7), frei=True):
        dreh('zs_blau', [(0.035, 0), (0.042, 0.03), (0.042, 0.11), (0.014, 0.14)], 0.14, 0.645, -1.19, 14)
        kiste('h_lack', 0.11, 0.78, -1.205, 0.18, 0.815, -1.175, r=0.007)
        rohr('h_lack', [(0.135, 0.79, -1.19), (0.115, 0.74, -1.19)], 0.006, seg=6)


def tisch_orchideen():
    x, z = 2.5, -4.18
    with ding('stolik', von=(2.5, -2.9)):
        zylinder('h_weissholz', 0.3, 0.03, x, 0.6, z, 32, fase=0.01)
        rohr('h_weissholz', [(x, 0.02, z), (x, 0.61, z)], 0.028, seg=10)
        for a in (0.5, 2.6, 4.7):
            rohr('h_weissholz', [(x, 0.16, z), (x + 0.22 * math.cos(a), 0.012, z + 0.22 * math.sin(a))], 0.018, seg=8)
    for i, (dx, farbe) in enumerate(((-0.14, 'zs_bluete'), (0.14, 'h_waesche'))):
        with ding('orkhideya', von=(2.5, -2.9), frei=True):
            dreh('h_lack' if i else 'zs_blau', [(0.045, 0), (0.065, 0.11), (0.07, 0.11), (0.06, 0.12), (0, 0.115)], x + dx, 0.63, z, 16)
            for k in range(5):
                blatt(x + dx, 0.74, z, k * 140 + 30, 0.17, 0.07, hebung=0.35, bogen=1.1, teile=3)
            s = -1 if i == 0 else 1
            stengel = [(x + dx, 0.74, z), (x + dx, 1.05, z), (x + dx + s * 0.09, 1.18, z + 0.02), (x + dx + s * 0.19, 1.13, z + 0.04)]
            kette('h_rinde', stengel, 0.005, seg=5, teile=2)
            for bx, by, bz in ((0.0, 1.06, 0.025), (s * 0.06, 1.165, 0.035), (s * 0.13, 1.175, 0.04), (s * 0.19, 1.12, 0.05)):
                for k in range(5):
                    a = k * 1.2566 + 0.3
                    kugel(farbe, 0.024, x + dx + bx + 0.022 * math.cos(a), by + 0.022 * math.sin(a), z + bz, sy=1.0, seg=8, ringe=5)
                kugel('h_senf', 0.012, x + dx + bx, by, z + bz + 0.018, seg=8, ringe=5)
    with ding('babochka', von=(2.5, -2.9), frei=True):
        bx, by, bz = 2.78, 1.3, -4.1
        rohr('dunkel', [(bx, by - 0.035, bz), (bx, by + 0.035, bz)], 0.006, seg=6)
        for s in (-1, 1):
            for dy, rad in ((0.016, 0.034), (-0.022, 0.024)):
                kugel('h_rost', rad, bx + s * rad * 0.95, by + dy, bz - 0.004, sy=0.8, seg=10, ringe=6)
            rohr('dunkel', [(bx, by + 0.03, bz), (bx + s * 0.02, by + 0.065, bz)], 0.0015, seg=3)


def schaukelstuhl():
    cx, cz = 1.5, -2.5
    with kit.gruppe((cx, 0, cz), 0):                                                 # schaut nach Süden (ungedreht: enge Klickquader)
        with ding('kreslo_kachalka', von=(2.6, -1.3)):
            for dx in (-0.29, 0.27):
                pkt = [(cx + dx + 0.01, 0.02 + 0.13 * t * t, cz + 0.52 * t) for t in (-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1)]
                kette('h_holz', pkt, 0.022, seg=8)
                for z in (-0.22, 0.2):
                    rohr('h_holz', [(cx + dx + 0.01, 0.04, cz + z), (cx + dx + 0.01, 0.44, cz + z)], 0.022, seg=8)
                rohr('h_holz', [(cx + dx + 0.01, 0.43, cz + 0.2), (cx + dx + 0.01, 0.64, cz + 0.22)], 0.018, seg=8)
                kiste('h_holz', cx + dx - 0.02, 0.63, cz - 0.24, cx + dx + 0.04, 0.66, cz + 0.27, r=0.01)
        with ding('kreslo_kachalka', von=(2.6, -1.3)):
            w.polster('h_korb', cx - 0.28, 0.4, cz - 0.24, cx + 0.28, 0.44, cz + 0.25, r=0.018, fein=2)
            w.polster('h_senf', cx - 0.25, 0.435, cz - 0.2, cx + 0.25, 0.49, cz + 0.22, r=0.026, fein=2)
        with ding('kreslo_kachalka', von=(2.6, -1.3), frei=True):
            for dx in (-0.29, 0.27):
                kette('h_holz', [(cx + dx + 0.01, 0.4, cz - 0.22), (cx + dx + 0.01, 1.18, cz - 0.4)], 0.022, seg=8, teile=4)
            for i in range(5):
                x = cx - 0.2 + i * 0.1
                kette('h_holz', [(x, 0.45, cz - 0.23), (x, 1.14, cz - 0.39)], 0.012, teile=4)
            rohr('h_holz', [(cx - 0.29, 1.15, cz - 0.39), (cx, 1.22, cz - 0.41), (cx + 0.29, 1.15, cz - 0.39)], 0.028, seg=8, rund=0.15)
        with ding('pled', von=(2.6, -1.3), frei=True, plus=0.035):                                # über die Lehne geworfen
            w.polster('h_rost', cx - 0.2, 0.92, cz - 0.415, cx + 0.2, 1.215, cz - 0.335, r=0.03, fein=2)
        with ding('podushka', von=(2.6, -1.3), frei=True):
            w.polster('h_petrol', cx - 0.17, 0.5, cz - 0.215, cx + 0.17, 0.82, cz - 0.11, r=0.05, fein=2)


def papagei():
    x, z = 3.9, -3.2
    with ding('kletka', von=(2.8, -2.3)):
        zylinder('zs_rahmen', 0.21, 0.035, x, 0.0, z, 24, fase=0.01)
        rohr('messing', [(x, 0.03, z), (x, 0.92, z)], 0.018, seg=10)
        zylinder('messing', 0.27, 0.05, x, 0.9, z, 32, fase=0.01)
    with ding('kletka', von=(2.8, -2.3), frei=True):
        for y in (1.0, 1.42):
            kette('messing', [(x + 0.25 * math.cos(a * math.pi / 12), y, z + 0.25 * math.sin(a * math.pi / 12)) for a in range(25)], 0.006, seg=5)
        for i in range(12):
            a = i * math.pi / 6 + 0.12
            px, pz = x + 0.25 * math.cos(a), z + 0.25 * math.sin(a)
            kette('messing', [(px, 0.94, pz), (px, 1.2, pz), (px, 1.45, pz), (x + 0.21 * math.cos(a), 1.56, z + 0.21 * math.sin(a)), (x + 0.13 * math.cos(a), 1.65, z + 0.13 * math.sin(a)), (x, 1.69, z)], 0.0034, seg=4)
        kugel('messing', 0.025, x, 1.71, z, seg=10, ringe=6)
        rohr('messing', [(x + 0.028 * math.cos(a * math.pi / 8), 1.755 + 0.028 * math.sin(a * math.pi / 8), z) for a in range(17)], 0.004, seg=4)
    with ding('popugay', von=(2.8, -2.3), frei=True, plus=0.02):                                 # Kescha schaut nach Südwesten
        with kit.gruppe((x, 0, z), -48):
            rohr('h_holz', [(x - 0.19, 1.1, z), (x + 0.19, 1.1, z)], 0.011, seg=8)
            schlauch('zs_federn', [(x, 1.13, z - 0.02, 0.035), (x, 1.17, z, 0.062), (x, 1.24, z + 0.01, 0.06), (x, 1.29, z + 0.02, 0.042)], seg=14)
            kugel('zs_federn', 0.051, x, 1.33, z + 0.028, seg=16, ringe=10)
            kugel('h_rot', 0.04, x, 1.347, z + 0.036, sy=0.75, seg=12, ringe=8)
            kugel('h_senf', 0.037, x, 1.205, z + 0.042, sy=1.35, seg=12, ringe=8)
            schlauch('h_senf', [(x, 1.33, z + 0.07, 0.02), (x, 1.322, z + 0.095, 0.013), (x, 1.297, z + 0.1, 0.004)], seg=8)
            for d in (-0.033, 0.033):
                kugel('h_waesche', 0.011, x + d, 1.342, z + 0.063, seg=8, ringe=5); kugel('dunkel', 0.0055, x + d * 1.05, 1.342, z + 0.072, seg=6, ringe=4)
                schlauch('zs_blau', [(x + d * 1.45, 1.255, z + 0.01, 0.018), (x + d * 1.75, 1.19, z - 0.01, 0.027), (x + d * 1.3, 1.12, z - 0.055, 0.008)], seg=8)
                rohr('h_grau', [(x + d * 0.55, 1.14, z + 0.012), (x + d * 0.55, 1.1, z + 0.012)], 0.006, seg=5)
            schlauch('zs_blau', [(x, 1.15, z - 0.04, 0.024), (x, 1.07, z - 0.09, 0.015), (x, 0.99, z - 0.125, 0.006)], seg=8, flach=0.5)
            schlauch('h_rot', [(x, 1.14, z - 0.047, 0.012), (x, 1.05, z - 0.115, 0.008), (x, 0.97, z - 0.16, 0.003)], seg=8, flach=0.5)
    with ding('kormushka', von=(2.8, -2.3), frei=True, plus=0.03):
        with kit.gruppe((x, 0, z), -48):
            dreh('h_lack', [(0.03, 0), (0.045, 0.045), (0.039, 0.045), (0.028, 0.012), (0, 0.012)], x + 0.155, 1.1, z + 0.02, 12)
            for k in range(6):
                kugel('h_senf', 0.009, x + 0.155 + 0.02 * math.cos(k), 1.128, z + 0.02 + 0.02 * math.sin(k), seg=6, ringe=4)


def brunnen():
    x, z = 4.45, -2.45
    with ding('fontan', von=(3.3, -2.0)):
        dreh('zs_stein', [(0.3, 0), (0.33, 0.05), (0.36, 0.3), (0.42, 0.34), (0.42, 0.38), (0.36, 0.38), (0.33, 0.29), (0, 0.29)], x, 0, z, 32)
        dreh('zs_stein', [(0.07, 0.29), (0.045, 0.42), (0.04, 0.62), (0.17, 0.7), (0.18, 0.73), (0.14, 0.73), (0.1, 0.69), (0, 0.69)], x, 0, z, 24)
        dreh('zs_stein', [(0.025, 0.69), (0.02, 0.82), (0.05, 0.86), (0, 0.9)], x, 0, z, 12)
    with ding('fontan', von=(3.3, -2.0), frei=True):
        dreh('zs_wasser', [(0.355, 0.333), (0.0, 0.335)], x, 0, z, 32, offen=True)
        dreh('zs_wasser', [(0.14, 0.713), (0.0, 0.715)], x, 0, z, 20, offen=True)
        for a in range(6):
            ca, sa = math.cos(a * 1.047), math.sin(a * 1.047)
            rohr('zs_wasser', [(x + ca * 0.03, 0.86, z + sa * 0.03), (x + ca * 0.1, 0.89, z + sa * 0.1), (x + ca * 0.165, 0.73, z + sa * 0.165)], 0.0045, seg=4, rund=0.08)
        for dx, dz in ((0.2, 0.1), (-0.16, -0.17)):
            zylinder('h_blatt', 0.055, 0.006, x + dx, 0.338, z + dz, 14)
        kugel('zs_bluete', 0.022, x + 0.2, 0.352, z + 0.1, seg=8, ringe=5)


def tomaten():
    rnd = random.Random(11)
    with ding('gorshok', von=(3.4, -1.0)):
        kiste('h_holz', 4.55, 0.0, -1.62, 4.96, 0.34, -0.42, r=0.015)
        kiste('h_erde', 4.585, 0.32, -1.58, 4.93, 0.345, -0.46, r=0)
    for i, z in enumerate((-1.42, -1.02, -0.63)):
        x = 4.76
        with ding('pomidory', von=(3.4, -1.0), frei=True, plus=-0.02):
            rohr('h_eiche', [(x + 0.06, 0.33, z), (x + 0.06, 1.45, z)], 0.012, seg=6)
            rohr('h_blatt_dunkel', [(x, 0.33, z), (x + 0.04, 0.7, z + 0.02), (x + 0.02, 1.02, z - 0.02), (x + 0.04, 1.3, z)], 0.011, seg=6)
            for k in range(20):
                t = k / 20
                blatt(x + 0.03, 0.45 + t * 0.85, z, k * 137.5 + i * 40, rnd.uniform(0.13, 0.19), 0.085, hebung=0.45, bogen=0.9, teile=3)
            for k, (dx, y, dz) in enumerate(((-0.13, 0.64, 0.04), (-0.11, 0.6, -0.04), (-0.14, 0.94, -0.05), (-0.12, 0.99, 0.05), (-0.1, 0.93, 0.0))):
                kugel('h_rot' if (k + i) % 4 else 'h_senf', 0.037, x + dx, y, z + dz, sy=0.9, seg=12, ringe=8)
                rohr('h_blatt_dunkel', [(x + dx, y + 0.03, z + dz), (x + 0.02, y + 0.09, z)], 0.004, seg=4)


def giesskanne():
    x, z = 3.85, -1.45
    with ding('leyka', von=(3.0, -0.9)):
        dreh('h_gruen', [(0.11, 0), (0.125, 0.015), (0.115, 0.22), (0.1, 0.235), (0.095, 0.235), (0.11, 0.19), (0, 0.18)], x, 0, z, 24)
        for y in (0.045, 0.19):
            dreh('messing', [(0.127 - y * 0.05, y), (0.128 - y * 0.05, y + 0.016)], x, 0, z, 24, offen=True)
        schlauch('h_gruen', [(x + 0.09, 0.06, z, 0.03), (x + 0.21, 0.17, z, 0.018), (x + 0.32, 0.27, z, 0.014)], seg=10)
        dreh('messing', [(0.012, 0), (0.038, 0.03), (0.036, 0.036), (0, 0.036)], x + 0.325, 0.265, z, 14)
        rohr('h_gruen', [(x - 0.1, 0.2, z), (x - 0.18, 0.24, z), (x - 0.19, 0.1, z), (x - 0.11, 0.05, z)], 0.015, seg=8, rund=0.05)
        rohr('h_gruen', [(x - 0.07, 0.23, z), (x - 0.02, 0.33, z), (x + 0.07, 0.3, z), (x + 0.08, 0.23, z)], 0.014, seg=8, rund=0.05)


def sofa():
    x1, x2, z1, z2 = 2.1, 3.55, -0.68, -0.03
    with ding('divan', von=(2.6, -2.0)):
        for x in (x1, x2 - 0.06):
            for z in (z1 + 0.02, z2 - 0.08):
                kiste('h_holz', x, 0, z, x + 0.06, 0.24, z + 0.06, r=0.01)
        kiste('h_korb', x1, 0.22, z1, x2, 0.34, z2, r=0.025)
        w.polster('h_creme', x1 + 0.12, 0.34, z1 + 0.02, x2 - 0.12, 0.46, z2 - 0.14, r=0.04)
    with ding('divan', von=(2.6, -2.0)):
        w.polster('h_korb', x1 + 0.02, 0.34, z2 - 0.13, x2 - 0.02, 0.88, z2, r=0.045)
    for x in (x1, x2 - 0.13):
        with ding('divan', von=(2.6, -2.0)):
            w.polster('h_korb', x, 0.32, z1, x + 0.13, 0.62, z2 - 0.05, r=0.045)
    with ding('podushka', von=(2.6, -2.0), frei=True):
        w.polster('h_gruen', x1 + 0.17, 0.46, z2 - 0.26, x1 + 0.55, 0.77, z2 - 0.13, r=0.05)
    with ding('podushka', von=(2.6, -2.0), frei=True):
        w.polster('h_rosa', x1 + 0.57, 0.46, z2 - 0.26, x1 + 0.92, 0.74, z2 - 0.13, r=0.05)
    with ding('kot', von=(2.6, -1.9), frei=True):                                    # Barsik schläft auf dem Sofa
        xm, zm = x2 - 0.42, z1 + 0.27
        schlauch('h_fell', [(xm + 0.15 * math.cos(a), 0.51, zm + 0.11 * math.sin(a), q) for a, q in ((-0.6, 0.045), (0.2, 0.068), (1.1, 0.08), (2.0, 0.085), (2.9, 0.078), (3.6, 0.058))], seg=10)
        kugel('h_fell', 0.062, xm + 0.05, 0.53, zm - 0.04, sy=0.85, seg=12, ringe=8)
        for d in (-0.033, 0.033):
            dreh('h_fell', [(0.02, 0), (0, 0.042)], xm + 0.05 + d, 0.566, zm - 0.05, 6)
        schlauch('h_fell', [(xm - 0.13, 0.49, zm + 0.03, 0.028), (xm - 0.11, 0.48, zm + 0.13, 0.026), (xm + 0.02, 0.48, zm + 0.17, 0.022), (xm + 0.12, 0.48, zm + 0.12, 0.011)], seg=8)
    tx, tz = 2.55, -1.2
    with ding('stolik', von=(2.6, -2.2)):
        zylinder('h_korb', 0.27, 0.035, tx, 0.42, tz, 28, fase=0.012)
        for a in (0.3, 2.4, 4.5):
            rohr('h_holz', [(tx + 0.13 * math.cos(a), 0.43, tz + 0.13 * math.sin(a)), (tx + 0.2 * math.cos(a), 0.01, tz + 0.2 * math.sin(a))], 0.018, seg=8)
    with ding('chashka', von=(2.6, -2.2), frei=True):
        zylinder('h_lack', 0.062, 0.006, tx + 0.09, 0.455, tz, 20)
        dreh('h_blau', [(0.024, 0), (0.037, 0.05), (0.038, 0.062), (0.033, 0.062), (0.03, 0.045), (0, 0.045)], tx + 0.09, 0.461, tz, 16)
        rohr('h_blau', [(tx + 0.126, 0.51, tz), (tx + 0.15, 0.497, tz), (tx + 0.125, 0.478, tz)], 0.006, seg=6, rund=0.02)
    with ding('kniga', von=(2.6, -2.2), frei=True):
        kiste('h_papier', tx - 0.17, 0.456, tz - 0.08, tx - 0.02, 0.482, tz + 0.1, r=0)
        kiste('h_buch_gruen', tx - 0.175, 0.482, tz - 0.085, tx - 0.015, 0.488, tz + 0.105, r=0.002)


def pflanztisch():
    x1, x2, z1, z2 = 0.02, 0.46, -0.9, -0.08
    with ding('stol', von=(1.3, -1.0)):
        kiste('h_brett', x1, 0.72, z1, x2, 0.75, z2, r=0.006)
        kiste('h_brett', x1, 0.25, z1 + 0.03, x2 - 0.04, 0.27, z2 - 0.03, r=0.004)
        for x in (x1 + 0.01, x2 - 0.05):
            for z in (z1 + 0.01, z2 - 0.05):
                kiste('h_holz', x, 0, z, x + 0.04, 0.73, z + 0.04, r=0.005)
    with ding('meshok', von=(1.3, -1.0), frei=True):
        w.polster('h_karton', 0.07, 0.271, -0.8, 0.36, 0.57, -0.42, r=0.07, fein=2)
        kiste('h_erde', 0.12, 0.555, -0.73, 0.31, 0.578, -0.5, r=0.008)
    with ding('gorshok', von=(1.3, -1.0), frei=True):
        for i in range(3):
            topf(0.22, -0.23, 0.07, 0.1, y=0.27 + i * 0.045)
    with ding('sovok', von=(1.3, -1.0), frei=True):
        schlauch('h_grau', [(0.2, 0.758, -0.5, 0.018), (0.25, 0.768, -0.5, 0.045), (0.32, 0.766, -0.5, 0.038), (0.35, 0.758, -0.5, 0.008)], seg=10, flach=0.35)
        rohr('h_holz', [(0.08, 0.77, -0.5), (0.2, 0.765, -0.5)], 0.015, seg=8)
    with ding('nozhnitsy', von=(1.3, -1.0), frei=True):
        for s in (-1, 1):
            rohr('dunkel', [(0.36, 0.757, -0.36 - s * 0.028), (0.24, 0.757, -0.36 + s * 0.012)], 0.006, seg=6)
            rohr('h_rot', [(0.37 + 0.028 * math.cos(a * 0.785), 0.757, -0.36 - s * 0.04 + 0.022 * math.sin(a * 0.785)) for a in range(9)], 0.006, seg=5)
    with ding('perchatki', von=(1.3, -1.0), frei=True):
        for dz, m in ((-0.78, 'h_senf'), (-0.66, 'h_senf')):
            w.polster(m, 0.1, 0.752, dz - 0.04, 0.27, 0.775, dz + 0.045, r=0.01, fein=2)
            for k in range(4):
                schlauch(m, [(0.26, 0.762, dz - 0.03 + k * 0.022, 0.011), (0.33, 0.761, dz - 0.033 + k * 0.024, 0.009)], seg=6)
    with ding('samena', von=(1.0, -0.5), frei=True, plus=0.03):
        kit._wk.bild('samen', (0.1, 0.7525, -0.13), (0.22, 0.7525, -0.13), (0.22, 0.7525, -0.29), (0.1, 0.7525, -0.29))


def grosses_gruen():
    with ding('paporotnik', von=(1.6, -3.3)):
        zylinder('h_holz', 0.11, 0.42, 0.36, 0.0, -3.4, 16, fase=0.012)
        topf(0.36, -3.4, 0.14, 0.18, mat='zs_blau', y=0.42)
    with ding('paporotnik', von=(1.6, -3.3), frei=True, plus=-0.05):
        for i in range(30):
            a = i * 137.5
            blatt(0.38, 0.59 + 0.0023 * i, -3.4, a, 0.3 + 0.08 * (i % 3), 0.07, hebung=0.9 + 0.7 * (i % 4) / 3, bogen=1.5, teile=4)
    with ding('gorshok', von=(3.3, -3.0)):
        topf(3.55, -4.3, 0.15, 0.3)
    with ding('fikus', von=(3.3, -3.0), frei=True, plus=-0.03):
        rohr('h_rinde', [(3.55, 0.28, -4.3), (3.57, 0.8, -4.3), (3.54, 1.25, -4.3)], 0.016, seg=8)
        for i in range(34):
            y = 0.5 + i * 0.022
            blatt(3.55, y, -4.3, i * 137.5, 0.22 - 0.05 * (i / 34), 0.11, hebung=0.5, bogen=0.7, mat='h_blatt_dunkel', teile=3)
    # Kräuter und Blumen auf den Fensterbänken
    for x in (0.95, 1.3):
        topfpflanze(x, 0.55, -4.52, 0.17, wort='bazilik', topf='h_ton', r=0.055, von=(1.4, -3.0))
    for x, f in ((2.05, 'h_rot'), (2.95, 'h_senf'), (4.0, 'h_rosa')):
        topfpflanze(x, 0.55, -4.52, 0.2, wort='tsvetok', topf='h_ton', r=0.06, bluete=f, von=(2.5, -3.2))
    topfpflanze(4.93, 0.55, -3.45, 0.22, wort='tsvetok', topf='zs_blau', r=0.055, bluete='zs_bluete', von=(3.6, -3.1))
    topfpflanze(0.07, 0.55, -3.9, 0.22, wort='tsvetok', topf='h_ton', r=0.055, bluete='h_rot', von=(1.5, -3.5))


def wand_dinge(r):
    with ding('termometr', von=(1.8, -1.4), frei=True):
        kiste('h_holz', 1.71, 1.29, -0.018, 1.84, 1.66, 0.0, r=0.006)
        bild('thermo', (1.83, 1.3, -0.02), (1.72, 1.3, -0.02), (1.72, 1.65, -0.02), (1.83, 1.65, -0.02))
    r.bild('botanik', 'S', 2.55, 1.68, 0.42, 0.52, wort='kartina')
    r.bild('botanik', 'S', 3.15, 1.68, 0.42, 0.52, wort='kartina')
    with ding('tablichka', von=(3.6, -1.6), frei=True):
        bild('schild', (4.997, 1.55, -1.25), (4.997, 1.55, -0.65), (4.997, 1.85, -0.65), (4.997, 1.85, -1.25))
        kiste('h_holz', 4.99, 1.535, -1.265, 5.0, 1.55, -0.635, r=0)


def haengeampel():
    x, z = 0.62, -2.65
    with ding('kashpo', von=(1.8, -2.3), frei=True):
        dreh('h_korb', [(0.04, 0), (0.12, 0.07), (0.13, 0.13), (0.115, 0.13), (0, 0.12)], x, 1.82, z, 18)
        for a in (0, 2.09, 4.19):
            rohr('h_creme', [(x + 0.12 * math.cos(a), 1.95, z + 0.12 * math.sin(a)), (x, 2.45, z)], 0.004, seg=4)
        rohr('dunkel', [(x, 2.45, z), (x, 2.8, z)], 0.004, seg=4)
    with ding('kashpo', von=(1.8, -2.3), frei=True, plus=-0.04):
        for i in range(9):
            a = i * 0.7
            px, pz = x + 0.11 * math.cos(a), z + 0.11 * math.sin(a)
            lang = 0.25 + 0.06 * (i % 4)
            rohr('h_blatt_dunkel', [(px, 1.95, pz), (x + 0.17 * math.cos(a), 1.9, z + 0.17 * math.sin(a)), (x + 0.18 * math.cos(a), 1.9 - lang, z + 0.18 * math.sin(a))], 0.004, seg=4, rund=0.06)
            for k in range(6):
                blatt(x + 0.175 * math.cos(a), 1.9 - lang * k / 6, z + 0.175 * math.sin(a), k * 130 + i * 40, 0.06, 0.045, hebung=0.3, bogen=0.6, teile=3)
        for i in range(10):
            blatt(x, 1.95, z, i * 137.5, 0.15, 0.08, hebung=0.9, bogen=1.2, teile=3)
