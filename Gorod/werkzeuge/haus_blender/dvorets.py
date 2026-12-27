"""Saal im Großen Kremlpalast (Modul dvorets), 16 × 10 m, 6,5 m hoch: weiß und gold, dem Georgssaal nachempfunden. Norden: Podest mit
Rednerpult, Wappen, zwei Flaggen; Westen: drei hohe Fenster; Osten: Karte, Vitrine, goldene Tür; Säulen, zwei Kronleuchter, Intarsienparkett."""
import math

import bmesh

import kirche as ki
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, gruppe, kiste, kugel, material, rohr, schlauch, stuhl, tafel, zylinder
from werkstatt import fertig, flaechenlicht

AUGEN = [(0.35, -9.6, 15.65, -0.35)]
RASTER = 1.0
MITTEL = 0.62
WELT = (0.07, 0.072, 0.08)
FLAECHEN = kit.flaechen_json
GROB = {'h_parkett': 0.7}
H = 6.5


def bau():
    stoffe.alles(); tafel('dvorets')
    m = material
    m('dv_wand', '#f1ead9', 'korn', 1.0, glanz=0.2, rau=0.6)
    m('dv_weiss', '#fbf8ef', 'korn', 0.8, glanz=0.45, rau=0.3)
    m('dv_gold', '#e2ad45', metall=True, glanz=0.95, rau=0.28)
    m('dv_goldblatt', '#e2ad45', metall=True, glanz=0.95, rau=0.28, doppel=True)        # dünne Blätter, von beiden Seiten zu sehen
    m('dv_samt', '#9e2226', 'gewebe', 0.12, doppel=True)
    m('dv_flag_w', '#f6f5f0', 'gewebe', 0.1, doppel=True)
    m('dv_flag_b', '#1f4a96', 'gewebe', 0.1, doppel=True)
    m('dv_flag_r', '#c62a24', 'gewebe', 0.1, doppel=True)
    r = Raum(16.0, 10.0, H, waende='dv_wand', boden='h_parkett', decke='h_decke', fenster=[('W', -9.0, -7.7, 0.9, 4.5), ('W', -5.65, -4.35, 0.9, 4.5), ('W', -2.3, -1.0, 0.9, 4.5)],
             tueren=[('S', 6.9, 9.1, 3.4), ('O', -2.3, -0.9, 3.0)], namen={'pol': 'parket'}, rahmen='dv_weiss', tuer='dv_weiss', leiste='dv_gold', fensterlicht=0.6)
    parkett(); waende(r); fenster_schmuck(r); tueren(r); saeulen(); decke()
    podest(); wappen(); flaggen(); pult(); verfassung(); schautafel(); vitrine(r); stuehle(); laeufer(); kleines(r)
    for z in (-7.2, -3.0):
        leuchter(8.0, 4.5, z)
    aufhellung(r, 160, (1.0, 0.95, 0.86))


def raute(mat, x, z, a, y=0.0022):
    bm = bmesh.new()
    lage = bm.loops.layers.uv.new('bild')
    f = bm.faces.new([bm.verts.new(p) for p in ((x, y, z + a), (x + a, y, z), (x, y, z - a), (x - a, y, z))])
    for l in f.loops:
        l[lage].uv = (l.vert.co.x / 0.8, l.vert.co.z / 0.8)
    fertig(bm, mat, uv='fertig')


def parkett():
    """Intarsien: Feldergitter aus dunklem Holz, Sterne aus Rauten, breiter Rahmen ringsum."""
    for i in range(1, 8):
        x = i * 2.0
        kiste('h_holz_dunkel', x - 0.025, -0.004, -9.3, x + 0.025, 0.002, -0.7, r=0)
    for i in range(1, 5):
        z = -i * 2.0
        kiste('h_holz_dunkel', 0.7, -0.0034, z - 0.025, 15.3, 0.0026, z + 0.025, r=0)
    for i in range(1, 8):
        for j in range(1, 5):
            x, z = i * 2.0, -j * 2.0
            raute('h_holz_dunkel', x, z, 0.3, 0.0036); raute('h_eiche', x, z, 0.19, 0.0046); raute('h_holz', x, z, 0.09, 0.0056)
    for i in range(8):
        for j in range(5):
            raute('h_eiche', i * 2.0 + 1.0, -j * 2.0 - 1.0, 0.34, 0.0024); raute('h_holz', i * 2.0 + 1.0, -j * 2.0 - 1.0, 0.18, 0.0034)
    for e, mat, y in ((0.35, 'h_holz_dunkel', 0.0062), (0.62, 'h_eiche', 0.0066)):
        for q in ((e, -10 + e, 16 - e, -10 + e + 0.09), (e, -e - 0.09, 16 - e, -e), (e, -10 + e + 0.09, e + 0.09, -e - 0.09), (16 - e - 0.09, -10 + e + 0.09, 16 - e, -e - 0.09)):
            kiste(mat, q[0], y - 0.006, q[1], q[2], y, q[3], r=0)


def zierrahmen(r, wand, a1, a2, y1, y2, mat='dv_gold', b=0.035):
    for q in ((a1, a2, y1, y1 + b), (a1, a2, y2 - b, y2), (a1, a1 + b, y1 + b, y2 - b), (a2 - b, a2, y1 + b, y2 - b)):
        r.q(mat, wand, *q, -0.005, 0.022, r=0.006 if b > 0.02 else 0)
    for a in (a1 + b / 2, a2 - b / 2):
        for y in (y1 + b / 2, y2 - b / 2):
            kugel(mat, b * 0.9, *r.punkt(wand, a, y, 0.02), seg=6, ringe=4)


def waende(r):
    """Sockelfelder, hohe Rahmenfelder, Goldfries und Kranzgesims."""
    felder = {'N': [(0.5, 3.6), (12.4, 15.5)], 'S': [(0.6, 3.4), (3.9, 6.4), (9.6, 12.1), (12.6, 15.4)], 'O': [(-9.3, -7.3), (-3.0, -2.55)], 'W': [(-7.15, -6.2), (-3.85, -2.9)]}
    for wand, liste in felder.items():
        for a1, a2 in liste:
            zierrahmen(r, wand, a1, a2, 1.25, 4.6)
            if a2 - a1 > 1.2:
                zierrahmen(r, wand, a1 + 0.16, a2 - 0.16, 1.41, 4.44, b=0.015)
                zierrahmen(r, wand, a1, a2, 0.25, 0.95)
    for wand in 'NOSW':
        von, bis = r.spanne(wand)
        with ding('lepnina', frei=True):
            r.q('dv_gold', wand, von + 0.02, bis - 0.02, 5.25, 5.33, -0.005, 0.05, r=0.012)
        with ding('lepnina', frei=True):
            r.q('dv_weiss', wand, von + 0.02, bis - 0.02, H - 0.42, H - 0.2, -0.005, 0.1, r=0.02)
            r.q('dv_gold', wand, von + 0.11, bis - 0.11, H - 0.2, H - 0.13, -0.005, 0.17, r=0.014)
        with ding('lepnina', frei=True):                                            # Girlanden-Rosetten zwischen Fries und Gesims
            n = int((bis - von) / 1.2)
            for i in range(n):
                a = von + (i + 0.5) * (bis - von) / n
                p = r.punkt(wand, a, 5.72, 0.02)
                kugel('dv_gold', 0.1, *p, sy=1.0, seg=8, ringe=5)
                for s in (-1, 1):
                    rohr('dv_gold', [r.punkt(wand, a + s * 0.08, 5.74, 0.03), r.punkt(wand, a + s * 0.3, 5.62, 0.03), r.punkt(wand, a + s * 0.52, 5.72, 0.02)], 0.018, seg=4, rund=0.1)


def fenster_schmuck(r):
    for a in (-8.35, -5.0, -1.65):
        with ding('lepnina', frei=True):
            ki.platte('dv_weiss', 'O', [(a - 0.66, 4.59), *ki.bogenlinie(a, 4.59, 0.66, 12), (a + 0.66, 4.59)], 0.0, -0.01, 0.02)
            ki.ring('dv_gold', 'O', a, 4.55, 0.78, 0.09, 0.0, -0.01, 0.06, 14)
            for i in range(1, 6):
                q = math.pi * i / 6
                rohr('dv_gold', [(0.035, 4.58, a), (0.035, 4.58 + 0.6 * math.sin(q), a + 0.6 * math.cos(q))], 0.012, seg=5)
            kugel('dv_gold', 0.09, 0.05, 4.6, a, seg=10, ringe=6)
    for z1, z2 in ((-9.0, -7.7), (-5.65, -4.35), (-2.3, -1.0)):
        for u, v, zu in ((z1 - 0.34, z1 + 0.12, -1), (z2 - 0.12, z2 + 0.34, 1)):
            with ding('shtory', frei=True):
                w.vorhang('dv_samt', u, v, 0.05, 4.55, 0.16, tiefe=0.1, falten=5, gerafft=0.45, zu=zu, ebene='z')
        with ding('shtory', frei=True):
            kiste('dv_samt', 0.06, 4.4, z1 - 0.36, 0.24, 4.62, z2 + 0.36, r=0.05, seg=2)
            kiste('dv_gold', 0.235, 4.4, z1 - 0.36, 0.252, 4.45, z2 + 0.36, r=0.004)


def tueren(r):
    """Goldene Kassetten und Rauten auf den weißen Flügeltüren."""
    for wand, a1, a2, h in (('S', 6.9, 9.1, 3.4), ('O', -2.3, -0.9, 3.0)):
        m = (a1 + a2) / 2
        with ding('dver', frei=True):
            zierrahmen(r, wand, a1 - 0.14, a2 + 0.14, 0.02, h + 0.16, b=0.07)
            r.q('dv_gold', wand, m - 0.012, m + 0.012, 0.02, h - 0.02, 0.005, 0.036, r=0.004)
            for u, v in ((a1 + 0.09, m - 0.09), (m + 0.09, a2 - 0.09)):
                for y1, y2 in ((0.22, 0.9), (1.12, 2.0), (2.2, h - 0.16)):
                    for q in ((u, v, y1, y1 + 0.035), (u, v, y2 - 0.035, y2), (u, u + 0.035, y1, y2), (v - 0.035, v, y1, y2)):
                        r.q('dv_gold', wand, *q, 0.02, 0.042, r=0.006)
                    k, ym = (u + v) / 2, (y1 + y2) / 2
                    kugel('dv_gold', min(0.09, (v - u) * 0.18), *r.punkt(wand, k, ym, 0.025), seg=10, ringe=6)
            for s in (-0.06, 0.06):
                rohr('dv_gold', [r.punkt(wand, m + s, 1.05, 0.02), r.punkt(wand, m + s, 1.05, 0.11), r.punkt(wand, m + s, 1.35, 0.11), r.punkt(wand, m + s, 1.35, 0.02)], 0.016, seg=7, rund=0.03)
        with ding('lepnina', frei=True):
            ki.ring('dv_gold', {'S': 'N', 'O': 'W'}[wand], m, h + 0.22, (a2 - a1) / 2 + 0.1, 0.08, 0.0 if wand == 'S' else 16.0, -0.01, 0.05, 14, hoch=0.45)
            kugel('dv_gold', 0.12, *r.punkt(wand, m, h + 0.34, 0.04), seg=10, ringe=6)


def saeulen():
    for x, z in ((0.42, -6.7), (0.42, -3.3), (15.58, -6.7), (15.58, -3.3), (4.0, -9.58), (12.0, -9.58)):
        von = (x + (1.6 if x < 1 else -1.6 if x > 15 else 0), z + (1.5 if z < -9 else 0))
        with ding('kolonna', von=von):
            kiste('dv_weiss', x - 0.34, 0, z - 0.34, x + 0.34, 0.5, z + 0.34, r=0.02, seg=2)
            dreh('dv_gold', [(0.3, 0), (0.31, 0.05), (0.26, 0.1), (0.28, 0.14), (0.23, 0.18)], x, 0.5, z, 20)
        with ding('kolonna', von=von, frei=True):
            dreh('dv_weiss', [(0.23, 0), (0.235, 1.3), (0.2, 4.3)], x, 0.68, z, 22)
            rohr('dv_gold', [(x + (0.238 - 0.034 * i / 36) * math.cos(i * 0.6), 0.75 + i * 0.117, z + (0.238 - 0.034 * i / 36) * math.sin(i * 0.6)) for i in range(37)], 0.014, seg=4)
        with ding('kapitel', von=von, frei=True):
            dreh('dv_gold', [(0.21, 0), (0.23, 0.05), (0.21, 0.08), (0.24, 0.2), (0.34, 0.38), (0.3, 0.4)], x, 4.96, z, 16)
            for i in range(8):
                a = i * math.pi / 4
                kit.blatt(x + math.sin(a) * 0.22, 5.02, z + math.cos(a) * 0.22, i * 45, 0.19, 0.13, hebung=1.8, bogen=0.9, mat='dv_goldblatt', teile=3)
            kiste('dv_weiss', x - 0.36, 5.36, z - 0.36, x + 0.36, 5.5, z + 0.36, r=0.02)
        with ding('kolonna', von=von, frei=True):
            kiste('dv_weiss', x - 0.28, 5.5, z - 0.28, x + 0.28, H - 0.2, z + 0.28, r=0.015)


def decke():
    """Goldene Kassetten an der Decke, Rosette über jedem Leuchter."""
    for x1, x2 in ((0.8, 4.9), (5.4, 10.6), (11.1, 15.2)):
        for z1, z2 in ((-9.3, -5.3), (-4.8, -0.7)):
            for q in ((x1, z1, x2, z1 + 0.09), (x1, z2 - 0.09, x2, z2), (x1, z1 + 0.09, x1 + 0.09, z2 - 0.09), (x2 - 0.09, z1 + 0.09, x2, z2 - 0.09)):
                with ding('lepnina', frei=True, plus=0.002):
                    kiste('dv_gold', q[0], H - 0.04, q[1], q[2], H + 0.004, q[3], r=0.01)
    for z in (-7.2, -3.0):
        with ding('lepnina', frei=True):
            zylinder('dv_weiss', 0.75, 0.03, 8.0, H - 0.028, z, 32)
            rohr('dv_gold', [(8 + 0.75 * math.cos(i * math.pi / 16), H - 0.04, z + 0.75 * math.sin(i * math.pi / 16)) for i in range(33)], 0.028, seg=5)
            for i in range(12):
                a = i * math.pi / 6
                kit.blatt(8.0, H - 0.045, z, i * 30, 0.55, 0.17, hebung=0.0, bogen=0.05, mat='dv_goldblatt', teile=3)


def leuchter(x, y, z):
    """Kronleuchter: zwei Kerzenkränze, Ketten, Kristalle."""
    with ding('lyustra', frei=True):
        rohr('dv_gold', [(x, H, z), (x, y - 0.1, z)], 0.025, seg=8)
        for yy, rr in ((0.3, 0.14), (0.75, 0.07), (-0.14, 0.11)):
            kugel('dv_gold', rr, x, y + yy, z, seg=12, ringe=8)
    for yy, radius, n in ((0.0, 1.05, 12), (0.62, 0.6, 8)):
        with ding('lyustra', frei=True):
            rohr('dv_gold', [(x + radius * math.cos(i * math.pi / 18), y + yy, z + radius * math.sin(i * math.pi / 18)) for i in range(37)], 0.028, seg=6)
            for i in range(6):
                a = i * math.pi / 3 + 0.2
                rohr('dv_gold', [(x, y + yy + 0.3, z), (x + radius * 0.55 * math.cos(a), y + yy - 0.08, z + radius * 0.55 * math.sin(a)), (x + radius * math.cos(a), y + yy, z + radius * math.sin(a))], 0.014, seg=5, rund=0.3)
            for i in range(n + n // 2):                                              # Kristalltropfen
                a = i * 2 * math.pi / (n + n // 2)
                dreh('spiegel', [(0, -0.09), (0.022, -0.04), (0, 0)], x + radius * math.cos(a), y + yy - 0.03 - 0.03 * (i % 2), z + radius * math.sin(a), 5)
        for i in range(n):
            a = (i + 0.5) * 2 * math.pi / n
            px, pz = x + radius * math.cos(a), z + radius * math.sin(a)
            with ding('svecha', frei=True):
                zylinder('dv_gold', 0.045, 0.025, px, y + yy + 0.02, pz, 8); zylinder('weiss', 0.016, 0.17, px, y + yy + 0.045, pz, 7, fase=0)
                dreh('h_schirm', [(0.008, 0), (0.024, 0.03), (0.012, 0.07), (0, 0.095)], px, y + yy + 0.222, pz, 7)
    flaechenlicht(x, y - 0.2, z, 1.6, 1.6, (0, -1, 0), 150, (1.0, 0.86, 0.62))
    flaechenlicht(x, y + 0.95, z, 1.4, 1.4, (0, 1, 0), 40, (1.0, 0.86, 0.62))


def podest():
    with ding('pomost'):
        kiste('h_holz_dunkel', 4.8, 0, -10.0, 11.2, 0.17, -8.55, r=0.012)
        kiste('dv_gold', 4.8, 0.15, -8.56, 11.2, 0.17, -8.535, r=0.004)
    with ding('pomost', frei=True):
        kiste('dv_samt', 4.95, 0.17, -9.98, 11.05, 0.18, -8.65, r=0.003)


def wappen():
    x, y = 8.0, 4.25
    umriss = [(x - 1.0, y + 1.05), (x + 1.0, y + 1.05), (x + 1.0, y - 0.55), *[(x + math.cos(q), y - 0.55 - 0.55 * math.sin(q)) for q in (0.4, 0.8, 1.15, math.pi / 2, 1.99, 2.34, 2.74)], (x - 1.0, y - 0.55)]
    with ding('gerb', frei=True):
        ki.platte('dv_gold', 'S', [(x + (a - x) * 1.09, y + (b - y) * 1.08) for a, b in umriss], -10.0, -0.01, 0.07)
        bild('gerb', (x - 0.97, y - 1.06, -9.91), (x + 0.97, y - 1.06, -9.91), (x + 0.97, y + 1.03, -9.91), (x - 0.97, y + 1.03, -9.91))
    with ding('lepnina', frei=True):                                                # weißes Bogenfeld mit goldenem Rahmen dahinter
        ki.platte('dv_weiss', 'S', [(x - 1.75, 1.9), *ki.bogenlinie(x, 4.6, 1.75, 18), (x + 1.75, 1.9)], -10.0, -0.01, 0.02)
        ki.ring('dv_gold', 'S', x, 4.6, 1.9, 0.14, -10.0, -0.01, 0.09, 22)
        for s in (-1.83, 1.83):
            kiste('dv_gold', x + s - 0.07, 1.9, -10.0, x + s + 0.07, 4.6, -9.93, r=0.012)
        kiste('dv_gold', x - 1.9, 1.8, -10.0, x + 1.9, 1.9, -9.9, r=0.015)


def fahne(mat, x1, x2, y1, y2, z):
    bm = bmesh.new()
    n = 20
    pkt = []
    for i in range(n + 1):
        u = i / n
        xx, zz = x1 + (x2 - x1) * u, z + 0.07 * math.sin(u * 3.2 * math.pi) * (0.3 + 0.7 * u)
        hang = 0.34 * u ** 1.4
        pkt.append([bm.verts.new((xx, y1 - hang, zz)), bm.verts.new((xx, y2 - hang, zz))])
    for a, b in zip(pkt, pkt[1:]):
        bm.faces.new((a[0], b[0], b[1], a[1]) if x2 > x1 else (b[0], a[0], a[1], b[1]))
    fertig(bm, mat, scharf=85)


def flaggen():
    for x, s in ((5.35, -1), (10.65, 1)):
        with ding('drevko', von=(x, -7.4)):
            zylinder('dv_gold', 0.2, 0.06, x, 0.18, -9.35, 18); rohr('dv_gold', [(x, 0.2, -9.35), (x, 3.55, -9.35)], 0.028, seg=8)
            kugel('dv_gold', 0.055, x, 3.6, -9.35, seg=10, ringe=6); dreh('dv_gold', [(0.035, 0), (0, 0.16)], x, 3.63, -9.35, 8)
        with ding('flag', von=(x, -7.4), frei=True):                                # weiß – blau – rot, weht nach außen
            for i, mat in enumerate(('dv_flag_w', 'dv_flag_b', 'dv_flag_r')):
                fahne(mat, x, x + s * 1.05, 3.5 - (i + 1) * 0.3, 3.5 - i * 0.3, -9.35)


def pult():
    with ding('tribuna', von=(8, -7.3)):
        kiste('h_holz_dunkel', 7.56, 0.18, -9.2, 8.44, 1.2, -8.8, r=0.02)
        for q in ((7.62, 0.3, 8.38, 0.34), (7.62, 1.04, 8.38, 1.08), (7.62, 0.34, 7.66, 1.04), (8.34, 0.34, 8.38, 1.04)):
            kiste('dv_gold', q[0], q[1], -8.802, q[2], q[3], -8.785, r=0.004)
    with ding('tribuna', von=(8, -7.3), frei=True):
        kiste('h_holz', 7.5, 1.2, -9.24, 8.5, 1.26, -8.74, r=0.015)
        kugel('dv_gold', 0.11, 8.0, 0.7, -8.79, sy=1.15, seg=12, ringe=8)
        for i in range(10):
            kit.blatt(8.0, 0.7, -8.785, 90 if i < 5 else -90, 0.27, 0.07, hebung=(i % 5) * 0.3 - 0.4, bogen=0.1, mat='dv_goldblatt', teile=3)
    with ding('mikrofon', von=(8, -7.3), frei=True):
        zylinder('dunkel', 0.07, 0.025, 7.82, 1.26, -8.95, 14)
        rohr('chrom' if 'chrom' in w.MAT else 'dunkel', [(7.82, 1.28, -8.95), (7.82, 1.48, -8.93), (7.9, 1.56, -8.88)], 0.009, seg=6, rund=0.08)
        schlauch('dunkel', [(7.9, 1.56, -8.88, 0.018), (7.935, 1.59, -8.855, 0.038), (7.962, 1.612, -8.835, 0.03)], seg=10)


def verfassung():
    x, z = 11.1, -7.35
    von = (10.6, -5.9)
    with ding('stol', von=von):
        kiste('dv_weiss', x - 0.66, 0.84, z - 0.44, x + 0.66, 0.9, z + 0.44, r=0.015)
        for a in (-0.56, 0.5):
            for b in (-0.36, 0.3):
                dreh('dv_gold', [(0.025, 0), (0.035, 0.1), (0.022, 0.2), (0.045, 0.62), (0.05, 0.75)], x + a + 0.03, 0, z + b + 0.03, 10)
        kiste('dv_gold', x - 0.6, 0.74, z - 0.39, x + 0.6, 0.84, z + 0.39, r=0.01)
    with ding('stol', von=von, frei=True):
        kiste('dv_samt', x - 0.55, 0.9, z - 0.35, x + 0.55, 0.912, z + 0.35, r=0.003)
    with ding('konstitutsiya', von=von, frei=True):                                # auf schrägem Kissen, zum Betrachter geneigt
        with gruppe((x, 0.98, z), 24, achse='x'):
            kiste('dv_samt', x - 0.24, 0.92, z - 0.26, x + 0.24, 0.955, z + 0.24, r=0.012)
            kiste('h_papier', x - 0.16, 0.955, z - 0.21, x + 0.175, 1.0, z + 0.2, r=0.004)
            kiste('h_buch_rot', x - 0.18, 1.0, z - 0.22, x + 0.18, 1.012, z + 0.21, r=0.003)
            bild('buch', (x - 0.172, 1.0135, z + 0.203), (x + 0.172, 1.0135, z + 0.203), (x + 0.172, 1.0135, z - 0.212), (x - 0.172, 1.0135, z - 0.212))
    with ding('kolpak', von=von, frei=True):                                       # Glashaube: nur die Kanten aus Messing
        a, b, y1, y2 = 0.42, 0.33, 0.915, 1.3
        for sx in (-a, a):
            for sz in (-b, b):
                rohr('dv_gold', [(x + sx, y1, z + sz), (x + sx, y2, z + sz)], 0.009, seg=6); kugel('dv_gold', 0.022, x + sx, y2 + 0.01, z + sz, seg=8, ringe=5)
        for y in (y1, y2):
            rohr('dv_gold', [(x - a, y, z - b), (x + a, y, z - b), (x + a, y, z + b), (x - a, y, z + b), (x - a, y, z - b)], 0.008, seg=6)
    # Absperrkordel vorn und an den Seiten
    pf = [(10.0, -7.9), (10.0, -6.6), (11.1, -6.6), (12.2, -6.6), (12.2, -7.9)]
    for px, pz in pf:
        with ding('ograzhdenie', von=(px, -5.6)):
            zylinder('dv_gold', 0.16, 0.035, px, 0, pz, 18); zylinder('dv_gold', 0.027, 0.92, px, 0.03, pz, 10); kugel('dv_gold', 0.05, px, 0.98, pz, seg=10, ringe=6)
    for (ax, az), (bx, bz) in zip(pf, pf[1:]):
        with ding('ograzhdenie', frei=True):
            rohr('dv_samt', [(ax, 0.9, az), ((ax * 3 + bx) / 4, 0.77, (az * 3 + bz) / 4), ((ax + bx) / 2, 0.72, (az + bz) / 2), ((ax + bx * 3) / 4, 0.77, (az + bz * 3) / 4), (bx, 0.9, bz)], 0.022, seg=8)
    with ding('tablichka', von=(11.6, -5.4), frei=True):
        kiste('dv_gold', 11.43, 0.64, -6.62, 11.77, 0.8, -6.575, r=0.008)
        bild('schild', (11.445, 0.652, -6.573), (11.755, 0.652, -6.573), (11.755, 0.788, -6.573), (11.445, 0.788, -6.573))


def schautafel():
    x, z = 3.0, -7.7
    von = (3.6, -5.9)
    with gruppe((x, 0, z), 18):
        with ding('stend', von=von):
            kiste('dv_gold', x - 0.86, 0.72, z - 0.018, x + 0.86, 2.58, z, r=0.012)
            kiste('h_holz_dunkel', x - 0.84, 0.74, z - 0.035, x + 0.84, 2.56, z - 0.019, r=0.004)       # Rückwand: Gold spiegelt dort fleckig
            bild('tafel', (x - 0.82, 0.76, z + 0.002), (x + 0.82, 0.76, z + 0.002), (x + 0.82, 2.54, z + 0.002), (x - 0.82, 2.54, z + 0.002))
        with ding('stend', von=von):
            for s in (-0.7, 0.7):
                rohr('h_holz_dunkel', [(x + s * 1.1, 0, z + 0.22), (x + s, 0.72, z - 0.02), (x + s, 2.62, z - 0.05)], 0.028, seg=8)
                rohr('h_holz_dunkel', [(x + s, 1.7, z - 0.05), (x + s * 1.05, 0, z - 0.55)], 0.022, seg=7)
            rohr('h_holz_dunkel', [(x - 0.72, 0.7, z), (x + 0.72, 0.7, z)], 0.03, seg=8)


def vitrine(r):
    x1, x2, z1, z2 = 15.0, 15.92, -5.75, -4.25
    von = (13.7, -5.0)
    with ding('vitrina', von=von):
        kiste('h_holz_dunkel', x1 + 0.06, 0.12, z1 + 0.04, x2, 0.86, z2 - 0.04, r=0.015)
        kiste('h_holz_dunkel', x1, 0.86, z1, x2, 0.93, z2, r=0.012)
        for x in (x1 + 0.09, x2 - 0.13):
            for z in (z1 + 0.08, z2 - 0.14):
                kiste('dv_gold', x, 0, z, x + 0.06, 0.13, z + 0.06, r=0.01)
    with ding('vitrina', von=von, frei=True):
        kiste('dv_samt', x1 + 0.05, 0.93, z1 + 0.05, x2 - 0.05, 0.945, z2 - 0.05, r=0.003)
        for x in (x1 + 0.03, x2 - 0.03):
            for z in (z1 + 0.03, z2 - 0.03):
                rohr('dv_gold', [(x, 0.93, z), (x, 1.42, z)], 0.012, seg=6)
        rohr('dv_gold', [(x1 + 0.03, 1.42, z1 + 0.03), (x2 - 0.03, 1.42, z1 + 0.03), (x2 - 0.03, 1.42, z2 - 0.03), (x1 + 0.03, 1.42, z2 - 0.03), (x1 + 0.03, 1.42, z1 + 0.03)], 0.012, seg=6)
    with ding('gramota', von=von, frei=True):                                        # alte Urkunde, liegt leicht schräg
        with gruppe((15.45, 0.96, -5.35), 14):
            kiste('h_papier', 15.2, 0.95, -5.6, 15.72, 0.962, -5.1, r=0.002)
            bild('gramota', (15.22, 0.9635, -5.57), (15.22, 0.9635, -5.13), (15.7, 0.9635, -5.13), (15.7, 0.9635, -5.57))
    for i, z in enumerate((-4.85, -4.52)):
        with ding('orden', von=von, frei=True):
            kiste('h_holz_dunkel', 15.28, 0.945, z - 0.13, 15.66, 0.975, z + 0.13, r=0.006)
            kiste('h_rot' if i else 'h_blau', 15.33, 0.976, z - 0.035, 15.47, 0.982, z + 0.035, r=0.002)
            for k in range(8):
                a = k * math.pi / 4
                rohr('dv_gold', [(15.53, 0.984, z), (15.53 + 0.078 * math.cos(a), 0.984, z + 0.078 * math.sin(a))], 0.011 if k % 2 == 0 else 0.007, seg=5)
            kugel('h_rot', 0.028, 15.53, 0.99, z, sy=0.5, seg=10, ringe=6)
    with ding('karta', von=(13.2, -5.0), frei=True):
        r.q('dv_gold', 'O', -6.28, -3.72, 1.95, 3.55, -0.005, 0.035, r=0.01)
        bild('karta', (15.962, 2.0, -6.23), (15.962, 2.0, -3.77), (15.962, 3.5, -3.77), (15.962, 3.5, -6.23))


def stuehle():
    for z in (-4.2, -3.0):
        for x in (4.3, 5.15, 6.0, 10.0, 10.85, 11.7):
            stuhl('dv_gold', x, z, ry=180, sitz='dv_samt', wort='stul', y=0.46, von=(x, z + 1.0))


def laeufer():
    with ding('dorozhka', frei=True):
        kiste('dv_samt', 7.25, 0.006, -8.5, 8.75, 0.016, -0.12, r=0.003)
        for x in (7.33, 8.62):
            kiste('h_senf', x, 0.0165, -8.5, x + 0.05, 0.018, -0.12, r=0)


def vase(x, y, z, gr=1.0):
    with ding('vaza', frei=True):
        dreh('h_blau', [(0.1, 0), (0.08, 0.04), (0.17, 0.18), (0.18, 0.32), (0.07, 0.48), (0.065, 0.56), (0.1, 0.62), (0.08, 0.62), (0.05, 0.5)], x, y, z, 20)
        rohr('dv_gold', [(x + 0.105 * math.cos(i * math.pi / 8), y + 0.62, z + 0.105 * math.sin(i * math.pi / 8)) for i in range(17)], 0.008, seg=5)
    with ding('buket', frei=True):
        for i in range(16):
            a, q = i * 2.4, 0.05 * math.sqrt(i)
            xx, yy, zz = x + math.sin(a) * q * 1.5, y + 0.92 - q * 0.6 + 0.04 * (i % 3), z + math.cos(a) * q * 1.5
            rohr('h_blatt', [(x + math.sin(a) * 0.02, y + 0.55 + i * 0.004, z + math.cos(a) * 0.02), (xx, yy, zz)], 0.006, seg=4)
            kugel('weiss' if i % 3 else 'h_rot', 0.05, xx, yy, zz, sy=0.75, seg=8, ringe=5)
        for i in range(9):
            kit.blatt(x + math.sin(i * 0.7) * 0.03, y + 0.6 + i * 0.006, z + math.cos(i * 0.7) * 0.03, i * 40, 0.3, 0.1, hebung=1.0, bogen=0.9, mat='h_blatt')


def kleines(r):
    for x in (1.35, 14.65):                                                          # Sockel mit Vasen in den Nordecken
        with ding('postament'):
            kiste('dv_weiss', x - 0.26, 0, -9.62, x + 0.26, 0.08, -9.1, r=0.01)
            kiste('dv_weiss', x - 0.19, 0.08, -9.55, x + 0.19, 0.92, -9.17, r=0.01)
            kiste('dv_gold', x - 0.25, 0.92, -9.61, x + 0.25, 0.98, -9.11, r=0.012)
        vase(x, 0.98, -9.36)
    for x1 in (1.3, 12.9):                                                          # rote Sitzbänke an der Südwand
        with ding('skameyka'):
            w.polster('dv_samt', x1, 0.34, -0.62, x1 + 1.8, 0.5, -0.12, r=0.06, rippen=4, tief=0.014, fein=2)
            kiste('dv_gold', x1 + 0.02, 0.26, -0.6, x1 + 1.78, 0.35, -0.14, r=0.012)
            for x in (x1 + 0.05, x1 + 1.68):
                for z in (-0.57, -0.21):
                    dreh('dv_gold', [(0.022, 0), (0.035, 0.08), (0.02, 0.14), (0.04, 0.27)], x + 0.035, 0, z + 0.035, 10)
    with ding('stolik', von=(10.4, -1.6)):                                          # Tischchen mit Broschüren neben der Tür
        zylinder('dv_gold', 0.22, 0.03, 9.95, 0, -0.45, 18); zylinder('dv_gold', 0.035, 0.7, 9.95, 0.03, -0.45, 10)
        zylinder('h_holz_dunkel', 0.36, 0.04, 9.95, 0.72, -0.45, 24)
    with ding('broshyura', frei=True):
        for i, (dx, dz) in enumerate(((-0.14, 0.02), (0.1, -0.08), (0.08, 0.14))):
            x, z = 9.95 + dx, -0.45 + dz
            kiste('h_papier', x - 0.075, 0.76, z - 0.1, x + 0.075, 0.774 + i * 0.002, z + 0.1, r=0)
            bild('broschuere', (x - 0.072, 0.776 + i * 0.002, z + 0.097), (x + 0.072, 0.776 + i * 0.002, z + 0.097), (x + 0.072, 0.776 + i * 0.002, z - 0.097), (x - 0.072, 0.776 + i * 0.002, z - 0.097))
    with ding('sumka', frei=True):
        kiste('h_leder', 4.12, 0.49, -3.1, 4.47, 0.73, -2.92, r=0.05, seg=3)
        rohr('h_leder', [(4.19, 0.72, -3.01), (4.22, 0.85, -3.01), (4.37, 0.85, -3.01), (4.4, 0.72, -3.01)], 0.014, seg=6, rund=0.06)
    with ding('bloknot', frei=True):
        kiste('h_blau', 10.72, 0.492, -4.32, 10.98, 0.508, -4.04, r=0.002); kiste('h_papier', 10.74, 0.508, -4.3, 10.96, 0.514, -4.06, r=0)
        rohr('dunkel', [(10.76, 0.52, -4.1), (10.93, 0.52, -4.22)], 0.007, seg=6)
    with ding('chasy', von=(13.3, -7.6)):                                            # hohe Standuhr an der Ostwand
        kiste('h_holz_dunkel', 15.5, 0, -8.62, 15.98, 2.0, -8.02, r=0.02)
        kiste('dv_gold', 15.46, 2.0, -8.66, 15.98, 2.08, -7.98, r=0.015)
    with ding('chasy', von=(13.3, -7.6), frei=True):
        kiste('h_holz_dunkel', 15.55, 2.08, -8.57, 15.98, 2.56, -8.07, r=0.03)
        from mathutils import Matrix
        for o in (dreh('dv_gold', [(0.2, 0), (0.2, 0.02)], 0, 0, 0, 24), dreh('weiss', [(0.165, 0.021), (0.165, 0.025)], 0, 0, 0, 24),
                  kiste('dunkel', -0.008, 0.026, -0.13, 0.008, 0.03, 0.01, r=0), kiste('dunkel', -0.011, 0.0265, -0.012, 0.09, 0.0325, 0.012, r=0)):
            o.data.transform(Matrix.Translation(w.P(15.545, 2.32, -8.32)) @ Matrix.Rotation(math.radians(-90), 4, 'Z') @ Matrix.Rotation(math.radians(90), 4, 'X'))
        rohr('dv_gold', [(15.49, 1.5, -8.32), (15.49, 0.72, -8.32)], 0.008, seg=6); kugel('dv_gold', 0.09, 15.49, 0.66, -8.32, seg=12, ringe=8)
    r.schalter('S', 9.45, 1.2); r.steckdose('S', 4.9)
