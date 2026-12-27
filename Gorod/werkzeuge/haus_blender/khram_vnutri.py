"""Basilius-Kathedrale von innen (Modul khram_vnutri): zentrale Kirche, 9 × 9 m, mit Zeltdach bis 12 m, Ikonostase im Norden
(liturgisch Osten), Eingang im Süden, im Westen ein Stück Umgang mit Gewölbe und Treppe (x 0 … 2,2; Trennmauer bis 2,6)."""
import math
import random

import bmesh
from mathutils import Vector

import eng
import kit
import kirche as ki
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, flaechenlicht, kiste, kugel, material, rohr, zylinder

AUGEN = [(2.9, -7.6, 11.3, -0.3), (0.3, -6.2, 1.9, -0.3), (2.0, -5.3, 2.9, -3.7)]
RASTER = 0.55
MITTEL = 0.6
WELT = (0.05, 0.042, 0.035)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)

CX, CZ = 7.1, -4.5                                               # Mitte der zentralen Kirche
ZF = -8.72                                                       # Vorderkante der Ikonostase
ECKE = 9.0 / (2 + math.sqrt(2))                                  # so viel schneidet das Achteck je Ecke ab
ACHT = [(2.6 + ECKE, -9.0), (11.6 - ECKE, -9.0), (11.6, -9 + ECKE), (11.6, -ECKE), (11.6 - ECKE, 0.0), (2.6 + ECKE, 0.0), (2.6, -ECKE), (2.6, -9 + ECKE)]
OBEN = 0.31                                                      # Zeltdach: oben auf diesen Anteil verjüngt
zufall = random.Random(11)


def stoffe_khram():
    material('khr_putz', '#efe1c0', 'korn', 0.5, glanz=0.05, rau=0.9)
    material('khr_stein', '#e6dfcd', 'korn', 0.6, glanz=0.12, rau=0.7)
    material('khr_gold', '#e0b24a', metall=True, glanz=0.7, rau=0.38)
    material('khr_wachs', '#e2ad4e', glanz=0.3, rau=0.4)
    material('khr_flamme', '#ffcf6a', leuchtet=3.0)
    material('khr_rotglas', '#d8402a', leuchtet=0.9)


def bau():
    stoffe.alles(); stoffe_khram(); kit.tafel('khram_vnutri')
    r = Raum(11.6, 9.0, 5.6, waende={'N': 'h_ziegel', 'O': 'h_ziegel', 'S': 'h_ziegel', 'W': 'khr_putz'}, boden='h_beton', decke=None,
             tueren=[('S', 6.4, 7.8, 2.4)], leiste=None, stuck=False, tuer='h_holz_dunkel')
    kit.RAUM['raum'] = [0, 0, -9.0, 11.6, 12.3, 0]
    fussboden(); trennwand(); gewoelbe(); oben(); ikonostase(); soleya(); leuchter(); kerzenstaender(); pult(); kanun(); rauchfass()
    ostwand(r); eingang(r); kerzentisch(); umgang(r)
    licht(r)


# ------------------------------------------------------------------ Helfer
def vieleck(mat, punkte, zu=None):
    """Fläche durch die Punkte; zu = Punkt, auf den die Vorderseite schauen soll."""
    bm = bmesh.new()
    e = [Vector(p) for p in punkte]
    if zu is not None:
        n = (e[1] - e[0]).cross(e[2] - e[0])
        m = sum(e, Vector()) / len(e)
        if n.dot(Vector(zu) - m) < 0:
            e.reverse()
    bm.faces.new([bm.verts.new(p) for p in e])
    return w.fertig(bm, mat)


def prisma(mat, umriss, x1, x2):
    """Umriss [(z, y) …] entlang x von x1 nach x2 herausgezogen (Mauer mit Bogen)."""
    bm = bmesh.new()
    a = [bm.verts.new((x1, y, z)) for z, y in umriss]; b = [bm.verts.new((x2, y, z)) for z, y in umriss]
    bm.faces.new(a); bm.faces.new(list(reversed(b)))
    n = len(a)
    for i in range(n):
        bm.faces.new([a[i], b[i], b[(i + 1) % n], a[(i + 1) % n]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return w.fertig(bm, mat, scharf=35)


def kerze(x, y, z, hoch=0.2, r=0.0065, brennt=True):
    zylinder('khr_wachs', r, hoch, x, y, z, 5, fase=0)
    if brennt:
        dreh('khr_flamme', [(0.001, 0), (0.009, 0.014), (0.006, 0.03), (0, 0.05)], x, y + hoch + 0.004, z, 5)


def lampada(x, y, z, oben, wort='lampada'):
    """Hängendes Öllämpchen: drei Ketten, rotes Glas in Messingfassung, Flamme."""
    with ding(wort, frei=True):
        for i in range(3):
            a = i * 2.094
            rohr('messing', [(x + math.sin(a) * 0.055, y + 0.09, z + math.cos(a) * 0.055), (x, y + 0.33, z)], 0.0035, seg=4)
        rohr('messing', [(x, y + 0.33, z), (x, oben, z)], 0.004, seg=4)
        dreh('messing', [(0.062, 0.075), (0.07, 0.092), (0.058, 0.095), (0.053, 0.078), (0.062, 0.075)], x, y, z, 12, offen=True)
        dreh('khr_rotglas', [(0.012, 0), (0.045, 0.025), (0.058, 0.06), (0.056, 0.078)], x, y, z, 12, offen=True)
        kugel('messing', 0.017, x, y - 0.008, z, seg=8, ringe=5)
        dreh('khr_flamme', [(0.001, 0), (0.012, 0.016), (0, 0.055)], x, y + 0.08, z, 6)


def saeule(x, y1, y2, z, r=0.045, mat='khr_gold'):
    """Geschnitzte vergoldete Halbsäule mit Basis, Wülsten und Kapitell."""
    h = y2 - y1
    prof = [(r * 1.5, 0), (r * 1.5, 0.04), (r, 0.07)]
    n = max(2, round(h / 0.28))
    for i in range(1, n):
        q = 0.07 + (h - 0.14) * i / n
        prof += [(r * 0.8, q - 0.045), (r * 1.25, q), (r * 0.8, q + 0.045)]
    prof += [(r, h - 0.07), (r * 1.55, h - 0.035), (r * 1.55, h)]
    dreh(mat, prof, x, y1, z, 8, scharf=50)


def gesims(y, hoch, x1=2.72, x2=11.48, vor=0.09, perlen=True):
    with ding('ikonostas', plus=0.0, frei=y > 1.3):
        kiste('khr_gold', x1, y, ZF - 0.02, x2, y + hoch, ZF + vor, r=0.018)
        kiste('h_rot', x1 + 0.02, y + hoch * 0.3, ZF + vor - 0.012, x2 - 0.02, y + hoch * 0.62, ZF + vor + 0.004, r=0)
        if perlen:
            n = int((x2 - x1) / 0.2)
            for i in range(n):
                kugel('khr_gold', 0.022, x1 + (x2 - x1) * (i + 0.5) / n, y - 0.012, ZF + vor - 0.02, seg=6, ringe=4)


# ------------------------------------------------------------------ Boden
def fussboden():
    s = 1.45
    z = -9.0
    while z < -0.001:
        x = 0.0
        while x < 11.6 - 0.001:
            x2, z2 = min(x + s, 11.6), min(z + s, 0.0)
            _kachel(x, z, x2, z2, (x2 - x) / s, (z2 - z) / s)
            x += s
        z += s


def _kachel(x1, z1, x2, z2, qu, qv):
    """Ein Feld der Steinfliesen, am Rand beschnitten."""
    bm = bmesh.new()
    lage = bm.loops.layers.uv.new('bild')
    from kit import _wk
    f = bm.faces.new([bm.verts.new(p) for p in ((x1, 0.004, z2), (x2, 0.004, z2), (x2, 0.004, z1), (x1, 0.004, z1))])
    for l, (u, v) in zip(f.loops, ((0, 1 - qv), (qu, 1 - qv), (qu, 1), (0, 1))):
        l[lage].uv = _wk.uv('boden', u, v)
    w.fertig(bm, 'w_bilder', uv='fertig')


# ------------------------------------------------------------------ Trennmauer zum Umgang mit Bogen
def trennwand():
    for z1, z2 in ((-9.0, -5.6), (-3.4, 0.0)):
        with ding('stena', plus=0.0):
            kiste('h_ziegel', 2.2, 0, z1, 2.6, 5.6, z2, r=0.004)
    bogen = ki.bogenlinie(CZ, 1.95, 1.1, 14, 0.0, 0.5)
    with ding('stena', frei=True, plus=0.0):
        prisma('h_ziegel', [(-5.6, 1.95), *bogen[1:-1], (-3.4, 1.95), (-3.4, 5.6), (-5.6, 5.6)], 2.201, 2.599)
    with ding('arka', frei=True):                                                    # weißer Bogen um den Durchgang
        ki.ring('khr_stein', 'O', CZ, 1.95, 1.28, 0.17, 2.6, -0.01, 0.07, 16, 0.0, 0.5)
        ki.ring('khr_gold', 'O', CZ, 1.95, 1.34, 0.05, 2.6, -0.01, 0.09, 16, 0.0, 0.5)
    for z1, z2 in ((-5.86, -5.57), (-3.43, -3.14)):                                  # Kapitelle: decken auch die offenen Bogenenden
        m = -5.71 if z1 < CZ else -3.29
        with ding('arka', plus=0.0):
            kiste('khr_stein', 2.6, 0, m - 0.05, 2.67, 1.9, m + 0.05, r=0.012)
            kiste('khr_stein', 2.599, 1.88, z1, 2.7, 1.962, z2, r=0.01)


# ------------------------------------------------------------------ Umgang: Tonnengewölbe
def gewoelbe():
    n = 10
    with ding('svod', frei=True, plus=0.0, durch=1.2):
        bm = bmesh.new()
        p = [(1.1 - 1.1 * math.cos(math.pi * i / n), 2.5 + 0.9 * math.sin(math.pi * i / n)) for i in range(n + 1)]
        a = [bm.verts.new((x, y, 0.0)) for x, y in p]; b = [bm.verts.new((x, y, -9.0)) for x, y in p]
        for i in range(n):
            f = bm.faces.new([a[i], a[i + 1], b[i + 1], b[i]])
            f.normal_update()
            if f.normal.dot(Vector((1.1, 2.5, f.calc_center_median().z)) - f.calc_center_median()) < 0:
                f.normal_flip()
        w.fertig(bm, 'khr_putz', scharf=60)
        for z in (-6.6, -3.4, -0.9):                                                  # Gurtbögen
            rohr('khr_stein', [(x * 0.97 + 0.033, 2.5 + (y - 2.5) * 0.96, z) for x, y in p], 0.045, seg=6)
    # Tympanon über dem Gewölbe an beiden Enden ist die Wand selbst


# ------------------------------------------------------------------ Oben: Achteck, Zeltdach, Trommel, Kuppelchen
def _schrumpf(p, q):
    return (CX + (p[0] - CX) * q, CZ + (p[1] - CZ) * q)


def oben():
    paare = list(zip(ACHT, ACHT[1:] + ACHT[:1]))
    for i, (a, b) in enumerate(paare):                                               # senkrechtes Achteck 5,6 … 7,6
        with ding('stena' if i % 2 == 0 else 'kokoshnik', frei=True, plus=0.0, durch=7 if i % 2 else 0):
            vieleck('h_ziegel', [(a[0], 5.6, a[1]), (b[0], 5.6, b[1]), (b[0], 7.6, b[1]), (a[0], 7.6, a[1])], (CX, 6.5, CZ))
    ecken = [(2.6, -9.0), (11.6, -9.0), (11.6, 0.0), (2.6, 0.0)]
    for k, ecke in enumerate(ecken):                                                  # Zwickel in den vier Ecken: Decke + Kokoschnik
        a, b = ACHT[(2 * k - 1) % 8], ACHT[2 * k]
        with ding('kokoshnik', frei=True, plus=0.0):
            vieleck('khr_putz', [(ecke[0], 5.599, ecke[1]), (a[0], 5.599, a[1]), (b[0], 5.599, b[1])], (CX, 3, CZ))
            mx, mz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            dx, dz = b[0] - a[0], b[1] - a[1]
            l = math.hypot(dx, dz); dx /= l; dz /= l
            nx, nz = CX - mx, CZ - mz
            q = math.hypot(nx, nz); nx /= q; nz /= q
            for rr, mat, d, dicke in ((l * 0.46, 'khr_stein', 0.05, 0.075), (l * 0.34, 'h_ziegel', 0.04, 0.06), (l * 0.22, 'khr_stein', 0.05, 0.05)):
                rohr(mat, [(mx + dx * u + nx * d, 5.62 + y, mz + dz * u + nz * d) for u, y in ki.bogenlinie(0, 0, rr, 12, 0.25)], dicke, seg=6)
    for y, rad, mat in ((5.6, 0.09, 'khr_stein'), (7.6, 0.11, 'khr_stein'), (7.82, 0.04, 'khr_gold'), (9.5, 0.06, 'khr_stein')):
        q = 1.0 if y < 7.7 else 0.96 if y < 8 else 1 - (1 - OBEN) * (y - 7.6) / 3.8
        for a, b in paare:                                                           # Seite für Seite: ein Ring als Ganzes finge alle Tipps
            c, d = _schrumpf(a, q * 0.995), _schrumpf(b, q * 0.995)
            with ding('shatyor' if y > 6 else 'kokoshnik', frei=True, plus=0.0, durch=7):
                rohr(mat, [(c[0], y, c[1]), (d[0], y, d[1])], rad, seg=6)
    for k in range(4):                                                               # in vier Ringen: engere Klickflächen
        y1, y2 = 7.6 + 0.95 * k, 7.6 + 0.95 * (k + 1)
        q1, q2 = 1 - (1 - OBEN) * k / 4, 1 - (1 - OBEN) * (k + 1) / 4
        for a, b in paare:
            with ding('shatyor', frei=True, plus=0.0, durch=7):
                c, d, e, f = _schrumpf(a, q1), _schrumpf(b, q1), _schrumpf(b, q2), _schrumpf(a, q2)
                vieleck('h_ziegel', [(c[0], y1, c[1]), (d[0], y1, d[1]), (e[0], y2, e[1]), (f[0], y2, f[1])], (CX, y1, CZ))
    for a in ACHT:                                                                    # weiße Grate, stückweise
        u = _schrumpf(a, 0.988)
        punkte = [(u[0], 5.65, u[1])] + [(*_schrumpf(a, 0.988 - (0.988 - OBEN) * k / 4)[:1], 7.6 + 0.95 * k, _schrumpf(a, 0.988 - (0.988 - OBEN) * k / 4)[1]) for k in range(5)]
        for p1, p2 in zip(punkte, punkte[1:]):
            with ding('shatyor', frei=True, plus=0.0, durch=7):
                rohr('khr_stein', [p1, p2], 0.06, seg=6)
    with ding('kupol', frei=True, plus=0.0):
        for a, b in paare:
            c, d = _schrumpf(a, OBEN), _schrumpf(b, OBEN)
            vieleck('khr_putz', [(c[0], 11.4, c[1]), (d[0], 11.4, d[1]), (d[0], 12.25, d[1]), (c[0], 12.25, c[1])], (CX, 11.8, CZ))
            e, f = _schrumpf(a, OBEN * 0.97), _schrumpf(b, OBEN * 0.97)
            vieleck('scheibe_hell', [(e[0] * 0.65 + f[0] * 0.35, 11.55, e[1] * 0.65 + f[1] * 0.35), (e[0] * 0.35 + f[0] * 0.65, 11.55, e[1] * 0.35 + f[1] * 0.65),
                                     (e[0] * 0.35 + f[0] * 0.65, 12.05, e[1] * 0.35 + f[1] * 0.65), (e[0] * 0.65 + f[0] * 0.35, 12.05, e[1] * 0.65 + f[1] * 0.35)], (CX, 11.8, CZ))
        for a, b in paare:
            c, d = _schrumpf(a, OBEN * 0.98), _schrumpf(b, OBEN * 0.98)
            rohr('khr_gold', [(c[0], 11.42, c[1]), (d[0], 11.42, d[1])], 0.05, seg=5)
        q = 4.5 * OBEN + 0.12
        bild('spirale', (CX - q, 12.25, CZ - q), (CX + q, 12.25, CZ - q), (CX + q, 12.25, CZ + q), (CX - q, 12.25, CZ + q))
    for x, z, nx, nz in ((CX, -9.0, 0, 1), (11.6, CZ, -1, 0), (CX, 0.0, 0, -1), (2.6, CZ, 1, 0)):      # hohe schmale Fenster im Achteck
        for s in (-0.55, 0.55):
            with ding('okno', frei=True):
                _schlitz(x + abs(nz) * s, 6.0, z + abs(nx) * s, nx, nz, 0.34, 1.25)


def _schlitz(x, y, z, nx, nz, breit, hoch):
    """Schmales Rundbogenfenster: helle Scheibe, weißes Gewände, Sprossen. (nx, nz) = Richtung in den Raum."""
    tx, tz = abs(nz), abs(nx)

    def p(u, v, d):
        return (x + tx * u + nx * d, y + v, z + tz * u + nz * d)
    r = breit / 2
    umriss = [(-r, 0), *ki.bogenlinie(0, hoch - r, r, 8), (r, 0)]
    vieleck('scheibe_hell', [p(u, v, 0.012) for u, v in umriss], p(0, hoch / 2, 2))
    rohr('khr_stein', [p(u * 1.12, v * 1.02, 0.03) for u, v in umriss] + [p(-r * 1.12, 0, 0.03)], 0.05, seg=6)
    rohr('dunkel', [p(0, 0, 0.02), p(0, hoch, 0.02)], 0.008, seg=4)
    for v in (hoch * 0.3, hoch * 0.6):
        rohr('dunkel', [p(-r, v, 0.024), p(r, v, 0.024)], 0.008, seg=4)
    kiste('khr_stein', *[min(a, b) for a, b in zip(p(-r - 0.09, -0.09, 0.0), p(r + 0.09, -0.02, 0.13))], *[max(a, b) for a, b in zip(p(-r - 0.09, -0.09, 0.0), p(r + 0.09, -0.02, 0.13))], r=0.012)


# ------------------------------------------------------------------ Ikonostase
def _ikone(feld, a, y, breit, hoch, wort, z=ZF + 0.02, bogen=True, von=None):
    with ding(wort, von, frei=True, plus=0.004):
        bild(feld, (a - breit / 2, y, z), (a + breit / 2, y, z), (a + breit / 2, y + hoch, z), (a - breit / 2, y + hoch, z))
    if bogen:
        with ding('ikonostas', frei=True, plus=0.0):                                  # geschnitzter Kielbogen darüber
            ki.ring('khr_gold', 'S', a, y + hoch - 0.14, breit / 2 + 0.06, 0.07, z, -0.01, 0.06, 12, 0.12, 0.45)


def ikonostase():
    with ding('ikonostas', plus=0.0):                                                # Rückwand (Holzgerüst, rot gefasst)
        kiste('h_rot', 2.75, 0.16, -8.99, 6.4, 5.62, ZF - 0.01, r=0)
    with ding('ikonostas', plus=0.0):
        kiste('h_rot', 7.8, 0.16, -8.99, 11.45, 5.62, ZF - 0.01, r=0)
    with ding('ikonostas', plus=0.0, frei=True):
        kiste('h_rot', 6.4, 2.5, -8.99, 7.8, 5.62, ZF - 0.012, r=0)
    for x1, x2 in ((2.75, 6.4), (7.8, 11.45)):                                        # Sockelfelder mit Kreuz-Rosette
        n = 4
        for i in range(n):
            a = x1 + (x2 - x1) * i / n + 0.06; b = x1 + (x2 - x1) * (i + 1) / n - 0.06
            with ding('ikonostas', plus=0.0):
                kiste('khr_gold', a, 0.26, ZF - 0.012, b, 0.68, ZF + 0.012, r=0.02)
                kiste('h_rot', a + 0.06, 0.32, ZF + 0.005, b - 0.06, 0.62, ZF + 0.022, r=0.012)
                m = (a + b) / 2
                for dx, dy in ((0.11, 0.022), (0.022, 0.11)):
                    kiste('khr_gold', m - dx, 0.47 - dy, ZF + 0.015 - dy * 0.02, m + dx, 0.47 + dy, ZF + 0.034 + dy * 0.03, r=0.008)
    for x1, x2 in ((2.72, 6.42), (7.78, 11.48)):
        gesims(0.72, 0.09, x1, x2)
    gesims(2.52, 0.16, vor=0.13); gesims(3.86, 0.1); gesims(4.64, 0.1); gesims(5.52, 0.12, vor=0.12)
    # Ortsreihe (unten)
    _ikone('nikola', 3.45, 0.86, 0.74, 1.45, 'ikona', von=(3.8, -7.3))
    _ikone('georgiy', 4.5, 0.86, 0.74, 1.45, 'ikona', von=(4.6, -7.3))
    _ikone('bogomater', 5.72, 0.86, 0.96, 1.52, 'bogomater', von=(5.9, -6.0))
    _ikone('spas', 8.48, 0.86, 0.96, 1.52, 'spas', von=(8.3, -6.0))
    _ikone('sergiy', 9.7, 0.86, 0.74, 1.45, 'ikona', von=(9.6, -7.3))
    _ikone('vasiliy', 10.75, 0.86, 0.74, 1.45, 'ikona', von=(10.6, -7.3))
    for x in (2.92, 3.98, 5.08, 9.09, 10.22, 11.28):
        with ding('ikonostas', plus=0.0):
            saeule(x, 0.81, 2.52, ZF + 0.075, 0.05)
    # Königstür
    with ding('tsarskie_vrata', von=(6.4, -5.8), plus=0.0):
        for x1, x2, feld in ((6.46, 7.095, 'fluegel_l'), (7.105, 7.74, 'fluegel_r')):
            kiste('khr_gold', x1, 0.17, ZF - 0.01, x2, 2.3, ZF + 0.035, r=0.008)
            bild(feld, (x1 + 0.02, 0.21, ZF + 0.037), (x2 - 0.02, 0.21, ZF + 0.037), (x2 - 0.02, 2.26, ZF + 0.037), (x1 + 0.02, 2.26, ZF + 0.037))
        for x in (7.06, 7.14):
            kugel('messing', 0.022, x, 1.15, ZF + 0.06, seg=8, ringe=6)
    with ding('ikonostas', frei=True, plus=0.0):                                     # Bogenkrone
        ki.platte('khr_gold', 'S', ki.bogenlinie(7.1, 2.3, 0.64, 14, 0.0, 0.36), ZF, -0.01, 0.05)
        ki.ring('khr_gold', 'S', 7.1, 2.3, 0.76, 0.09, ZF, 0.02, 0.17, 14, 0.14, 0.5)
        ki.kreuz('khr_gold', 7.1, 2.3, ZF + 0.12, 0.2)
    for x in (6.38, 7.82):
        with ding('ikonostas', plus=0.0):
            saeule(x, 0.17, 2.52, ZF + 0.11, 0.065)
    # obere Reihen
    for feld, y, hoch, wort, n in (('deisus', 2.82, 1.0, 'deisus', 9), ('feste', 4.0, 0.62, 'ikonostas', 11), ('propheten', 4.78, 0.72, 'ikonostas', 11)):
        _ikone(feld, 7.1, y, 8.5, hoch, wort, bogen=False, z=ZF + 0.012)
        for i in range(n + 1):
            with ding('ikonostas', frei=True, plus=0.0):
                saeule(2.85 + 8.5 * i / n, y - 0.13, y + hoch + 0.04, ZF + 0.05, 0.03)
    with ding('krest', frei=True):                                                    # Kreuz auf der Spitze
        ki.platte('khr_gold', 'S', ki.bogenlinie(7.1, 5.62, 0.34, 10, 0.1), ZF, -0.02, 0.05)
        kiste('h_holz_dunkel', 7.065, 5.7, ZF + 0.06, 7.135, 6.6, ZF + 0.1, r=0.008)
        kiste('h_holz_dunkel', 6.82, 6.24, ZF + 0.063, 7.38, 6.31, ZF + 0.103, r=0.008)
        kiste('h_holz_dunkel', 6.98, 6.44, ZF + 0.057, 7.22, 6.49, ZF + 0.097, r=0.006)
        rohr('h_holz_dunkel', [(6.97, 5.96, ZF + 0.08), (7.23, 5.88, ZF + 0.08)], 0.022, seg=6)
        for x, y in ((7.1, 6.62), (6.82, 6.275), (7.38, 6.275)):
            kugel('khr_gold', 0.045, x, y, ZF + 0.08, seg=8, ringe=6)
    # Lämpchen vor den beiden großen Ikonen, Blumen davor
    for x, a in ((5.72, -1), (8.48, 1)):
        rohr_z = -8.35
        lampada(x, 1.72 + 0.72, rohr_z, 3.0)
        with ding('ikonostas', frei=True, plus=0.0):
            rohr('khr_gold', [(x, 3.0, rohr_z), (x, 3.0, ZF + 0.05)], 0.012, seg=5)
        vx = x + a * 0.68
        with ding('vaza', von=(vx, -7.0)):
            dreh('messing', [(0.1, 0), (0.12, 0.03), (0.05, 0.09), (0.07, 0.2), (0.13, 0.42), (0.11, 0.5), (0.135, 0.54)], vx, 0.16, -8.12, 14, offen=False)
        with ding('tsvety', von=(vx, -7.0), frei=True, plus=-0.02):
            for i in range(26):
                a2 = i * 2.4; q = 0.03 + 0.13 * (i / 26) ** 0.6
                px, pz, py = vx + math.sin(a2) * q, -8.12 + math.cos(a2) * q * 0.7, 1.12 - q * 0.75 + zufall.random() * 0.08
                rohr('h_blatt', [(vx, 0.66, -8.12), (px, py, pz)], 0.005, seg=4)
                if i % 3 == 0:
                    kit.blatt(vx, 0.66 + i * 0.004, -8.12, i * 97, 0.16, 0.07, hebung=0.8, bogen=0.8)
                else:
                    kugel(('weiss', 'h_rosa', 'weiss', 'h_rot')[i % 4], 0.038, px, py, pz, sy=0.7, seg=7, ringe=4)


def soleya():
    with ding('soleya', von=(5.0, -7.0), plus=0.0):
        kiste('khr_stein', 2.62, 0.005, -8.99, 6.45, 0.16, -7.85, r=0.015)
    with ding('soleya', von=(9.2, -7.0), plus=0.0):
        kiste('khr_stein', 7.75, 0.005, -8.99, 11.58, 0.16, -7.85, r=0.015)
    with ding('amvon', von=(7.1, -6.5), plus=0.0):
        kiste('khr_stein', 6.451, 0.005, -8.99, 7.749, 0.158, -7.85, r=0.008)
        dreh('khr_stein', [(0.68, 0), (0.68, 0.14), (0.66, 0.165)], 7.1, 0.0, -7.86, 24)
        zylinder('h_rot', 0.45, 0.006, 7.1, 0.166, -7.86, 24, fase=0)
    with ding('kovyor', von=(6.2, -3.0), frei=True, plus=0.0):
        kiste('h_senf', 6.5, 0.006, -7.18, 7.7, 0.011, -0.5, r=0)
        kiste('h_rot', 6.58, 0.008, -7.12, 7.62, 0.015, -0.56, r=0)
        for i in range(12):
            z = -6.85 + i * 0.56
            for x in (6.67, 7.53):
                kiste('h_senf', x - 0.035, 0.012, z - 0.035, x + 0.035, 0.018, z + 0.035, r=0)


# ------------------------------------------------------------------ Kronleuchter
def leuchter():
    x, z = CX, -4.3
    with ding('tsep', frei=True):
        rohr('messing', [(x, 4.75, z), (x, 12.2, z)], 0.012, seg=4)
        y = 4.75
        while y < 12.2:
            for a in (0,):
                lang = 0.16
                rohr('messing', [(x - 0.035, y, z), (x - 0.035, y + lang, z), (x + 0.035, y + lang, z), (x + 0.035, y, z), (x - 0.035, y, z)], 0.008, seg=4)
                rohr('messing', [(x, y + lang - 0.02, z - 0.03), (x, y + 0.3, z - 0.03), (x, y + 0.3, z + 0.03), (x, y + lang - 0.02, z + 0.03)], 0.008, seg=4)
            y += 0.28
    with ding('panikadilo', frei=True):
        dreh('khr_gold', [(0.01, 0), (0.07, 0.04), (0.05, 0.1), (0.15, 0.2), (0.19, 0.32), (0.08, 0.44), (0.05, 0.62), (0.11, 0.72), (0.04, 0.86), (0.03, 1.12), (0.07, 1.18), (0.02, 1.26)], x, 3.52, z, 16, scharf=50)
        for rr, y, n in ((0.92, 3.78, 12), (0.55, 4.26, 8)):
            rohr('khr_gold', [(x + rr * math.sin(2 * math.pi * i / 32), y, z + rr * math.cos(2 * math.pi * i / 32)) for i in range(33)], 0.028, seg=6)
            for i in range(n):
                a = 2 * math.pi * i / n
                px, pz = x + rr * math.sin(a), z + rr * math.cos(a)
                rohr('khr_gold', [(x, y + 0.22, z), (x + rr * 0.55 * math.sin(a), y - 0.14, z + rr * 0.55 * math.cos(a)), (px, y, pz)], 0.016, seg=5, rund=0.2)
                zylinder('messing', 0.045, 0.02, px, y + 0.02, pz, 8, fase=0)
                kerze(px, y + 0.04, pz, 0.16, 0.012)
                kugel('scheibe_hell', 0.028, px, y - 0.09, pz, sy=1.6, seg=6, ringe=5)          # Kristalltropfen
                rohr('messing', [(px, y - 0.05, pz), (px, y, pz)], 0.003, seg=4)


# ------------------------------------------------------------------ Kerzenständer
def kerzenstaender():
    for x, z, saat in ((5.05, -7.1, 1), (9.15, -7.1, 2)):
        rnd = random.Random(saat)
        with ding('podsvechnik', von=(x + (0.3 if x < 7 else -0.3), z + 1.1)):
            dreh('messing', [(0.22, 0), (0.23, 0.025), (0.08, 0.07), (0.035, 0.14)], x, 0.0, z, 14, scharf=50)
            dreh('messing', [(0.035, 0.14), (0.055, 0.45), (0.025, 0.55), (0.03, 0.92), (0.06, 0.96), (0.03, 1.0)], x, 0.0, z, 14, scharf=50)
            dreh('messing', [(0.05, 0.98), (0.27, 1.04), (0.285, 1.075), (0.26, 1.072), (0.06, 1.045)], x, 0.0, z, 24, offen=True)
            zylinder('h_beton', 0.262, 0.012, x, 1.038, z, 24, fase=0)                  # Sand
            zylinder('messing', 0.035, 0.12, x, 1.05, z, 10)
        with ding('svecha', von=(x + (0.3 if x < 7 else -0.3), z + 1.1), frei=True):
            kerze(x, 1.17, z, 0.3, 0.012)
            for rr, n in ((0.11, 6), (0.2, 11)):
                for i in range(n):
                    if rnd.random() < 0.22:
                        continue
                    a = 2 * math.pi * i / n + rr * 9
                    kerze(x + rr * math.sin(a), 1.048, z + rr * math.cos(a), 0.09 + 0.17 * rnd.random())


# ------------------------------------------------------------------ Lesepult mit Ikone
def pult():
    x, z = 7.1, -5.75
    with ding('analoy', von=(6.2, -4.4)):
        dreh('h_rot', [(0.34, 0), (0.29, 0.12), (0.24, 0.55), (0.27, 0.93)], x, 0.0, z, 4, scharf=20)
        kiste('h_holz_dunkel', x - 0.29, 0.93, z - 0.24, x + 0.29, 0.97, z + 0.24, r=0.01)
        w.TEILE[-1]
        rohr('h_senf', [(x - 0.3, 0.945, z + 0.255), (x + 0.3, 0.945, z + 0.255)], 0.016, seg=5)
        for i in range(11):
            a = x - 0.27 + i * 0.054
            rohr('h_senf', [(a, 0.93, z + 0.26), (a, 0.86, z + 0.27)], 0.006, seg=4)
    with ding('ikona', von=(6.2, -4.4), frei=True):
        for s in (-0.3, 0.3):
            vieleck('h_rot', [(x + s, 0.97, z + 0.25), (x + s, 1.22, z - 0.23), (x + s, 0.97, z - 0.23)], (x + s * 3, 1, z))
        vieleck('h_rot', [(x - 0.3, 0.97, z - 0.23), (x + 0.3, 0.97, z - 0.23), (x + 0.3, 1.22, z - 0.23), (x - 0.3, 1.22, z - 0.23)], (x, 1, z - 2))
        vieleck('h_rot', [(x - 0.3, 0.97, z + 0.25), (x + 0.3, 0.97, z + 0.25), (x + 0.3, 1.22, z - 0.23), (x - 0.3, 1.22, z - 0.23)], (x, 3, z + 1))
        vorn, hinten = (1.002, z + 0.2), (1.212, z - 0.203)
        bild('pokrov', (x - 0.17, vorn[0], vorn[1]), (x + 0.17, vorn[0], vorn[1]), (x + 0.17, hinten[0], hinten[1]), (x - 0.17, hinten[0], hinten[1]))


# ------------------------------------------------------------------ Kanun-Tisch (Gedenken an Verstorbene)
def kanun():
    x1, x2, z1, z2 = 2.85, 3.75, -7.0, -6.3
    with ding('kanun', von=(4.6, -6.2)):
        kiste('messing', x1, 0.82, z1, x2, 0.9, z2, r=0.012)
        kiste('h_beton', x1 + 0.04, 0.89, z1 + 0.04, x2 - 0.04, 0.906, z2 - 0.04, r=0)
        for x in (x1 + 0.05, x2 - 0.09):
            for z in (z1 + 0.05, z2 - 0.09):
                kiste('messing', x, 0, z, x + 0.04, 0.83, z + 0.04, r=0.008)
        kiste('h_holz_dunkel', x1 + 0.1, 0.3, z1 + 0.1, x2 - 0.1, 0.33, z2 - 0.1, r=0.006)
    with ding('krest', von=(4.6, -6.2), frei=True):
        xm = (x1 + x2) / 2
        kiste('h_holz_dunkel', xm - 0.025, 0.9, z1 + 0.06, xm + 0.025, 1.52, z1 + 0.09, r=0.006)
        kiste('h_holz_dunkel', xm - 0.16, 1.3, z1 + 0.061, xm + 0.16, 1.345, z1 + 0.089, r=0.005)
        kiste('h_holz_dunkel', xm - 0.08, 1.42, z1 + 0.062, xm + 0.08, 1.45, z1 + 0.088, r=0.004)
        rohr('khr_gold', [(xm, 1.08, z1 + 0.105), (xm, 1.29, z1 + 0.105)], 0.016, seg=5); rohr('khr_gold', [(xm - 0.11, 1.3, z1 + 0.105), (xm + 0.11, 1.3, z1 + 0.105)], 0.011, seg=5)
        kugel('khr_gold', 0.024, xm, 1.34, z1 + 0.105, seg=8, ringe=5)
    with ding('svecha', von=(4.6, -6.2), frei=True):
        rnd = random.Random(7)
        for i in range(6):
            for j in range(3):
                if rnd.random() < 0.35:
                    continue
                x, z = x1 + 0.12 + i * 0.13, z1 + 0.22 + j * 0.16
                zylinder('messing', 0.016, 0.022, x, 0.905, z, 7, fase=0)
                kerze(x, 0.925, z, 0.08 + 0.15 * rnd.random())


# ------------------------------------------------------------------ Weihrauchfass am Haken
def rauchfass():
    x, z = 11.45, -7.55
    with ding('podstavka', von=(10.1, -6.6)):
        zylinder('messing', 0.17, 0.035, x, 0.16, z, 16)
        rohr('messing', [(x, 0.17, z), (x, 1.74, z)], 0.016, seg=8)
        rohr('messing', [(x, 1.73, z), (x - 0.06, 1.84, z), (x - 0.26, 1.84, z), (x - 0.3, 1.78, z)], 0.016, seg=8, rund=0.05)
    cx = x - 0.3
    with ding('kadilo', von=(10.1, -6.6), frei=True):
        for i in range(3):
            a = i * 2.094 + 0.5
            rohr('messing', [(cx + math.sin(a) * 0.09, 1.19, z + math.cos(a) * 0.09), (cx + math.sin(a) * 0.012, 1.72, z + math.cos(a) * 0.012)], 0.005, seg=4)
        kugel('messing', 0.028, cx, 1.74, z, seg=8, ringe=5)
        dreh('khr_gold', [(0.055, 0), (0.06, 0.012), (0.02, 0.03), (0.03, 0.05), (0.105, 0.11), (0.11, 0.16), (0.095, 0.165), (0.105, 0.18), (0.085, 0.24), (0.03, 0.28), (0.012, 0.31)], cx, 0.98, z, 16, scharf=45)
        ki.kreuz('khr_gold', cx, 1.28, z, 0.09)


# ------------------------------------------------------------------ Ostwand: Wandmalerei, Ikone im Kasten, Bank, Buchpult, Fenster
def _wandfeld(feld, x, z1, z2, y1, y2, seite, quer=1.0):
    """Bild flach auf einer Wand x = …; seite −1: schaut nach Westen, +1: nach Osten. Von vorn gesehen nicht gespiegelt."""
    a, b = (z1, z2) if seite < 0 else (z2, z1)
    bild(feld, (x, y1, a), (x, y1, b), (x, y2, b), (x, y2, a))


def ostwand(r):
    xw = 11.595
    with ding('rospis', frei=True, plus=0.0):
        for i in range(7):
            z1 = -7.85 + i * 1.12
            _wandfeld('ranke', xw, z1, z1 + 1.12, 0.02, 2.52, -1)
        for i in range(3):
            _wandfeld('borduere', xw - 0.004, -7.85 + i * 2.6133, -7.85 + (i + 1) * 2.6133, 2.52, 2.73, -1)
        kiste('khr_stein', xw - 0.03, 2.73, -7.85, 11.6, 2.79, -0.01, r=0.012)
    with ding('kiot', von=(10.1, -5.6), frei=True):                                   # Ikonenkasten
        z = -5.95
        kiste('h_holz_dunkel', 11.48, 1.18, z - 0.39, xw - 0.006, 1.24, z + 0.39, r=0.012)
        kiste('h_holz_dunkel', 11.48, 2.16, z - 0.39, xw - 0.006, 2.22, z + 0.39, r=0.012)
        for s in (-0.39, 0.33):
            kiste('h_holz_dunkel', 11.47, 1.24, z + s, xw - 0.006, 2.16, z + s + 0.06, r=0.008)
        ki.kreuz('khr_gold', 11.52, 2.22, z, 0.22, achse='z')
    with ding('ikona', von=(10.1, -5.6), frei=True):
        kiste('khr_gold', 11.53, 1.24, -6.28, xw - 0.01, 2.16, -5.62, r=0.006)
        _wandfeld('seite', 11.525, -6.28, -5.62, 1.27, 2.13, -1)
    with ding('polotentse', von=(10.1, -5.6), frei=True, plus=0.0):                    # gestickte Handtücher über dem Kasten
        for z1, z2 in ((-6.56, -6.36), (-5.54, -5.34)):
            _wandfeld('handtuch', 11.45, z1, z2, 1.45, 2.22, -1)
        kiste('h_waesche', 11.44, 2.222, -6.56, 11.52, 2.25, -5.34, r=0.01)
    lampada(11.28, 1.3 + 0.0, -5.95, 2.4)
    with ding('lampada', frei=True, plus=0.0):
        rohr('messing', [(11.28, 2.4, -5.95), (11.52, 2.4, -5.95)], 0.01, seg=5)
    # Bank für Ältere
    with ding('skameyka', von=(10.0, -3.5)):
        kiste('h_holz', 11.1, 0.42, -4.7, 11.55, 0.47, -2.6, r=0.012)
        for z in (-4.65, -3.68, -2.7):
            kiste('h_holz', 11.14, 0, z, 11.5, 0.42, z + 0.06, r=0.008)
        kiste('h_holz', 11.52, 0.72, -4.7, 11.56, 0.86, -2.6, r=0.01)
        for z in (-4.62, -2.72):
            kiste('h_holz', 11.52, 0.47, z, 11.555, 0.72, z + 0.05, r=0.006)
    # Buchpult
    with ding('podstavka', von=(9.5, -5.0)):
        x, z = 10.45, -5.0
        zylinder('h_holz_dunkel', 0.2, 0.04, x, 0, z, 16)
        rohr('h_holz_dunkel', [(x, 0.03, z), (x, 1.02, z)], 0.035, seg=10)
        kiste('h_holz_dunkel', x - 0.32, 0.975, z - 0.18, x + 0.32, 1.015, z + 0.25, r=0.008)
    with ding('kniga', von=(9.5, -5.0), frei=True):
        x, z = 10.45, -5.0
        kiste('h_holz_dunkel', x - 0.32, 1.02, z + 0.235, x + 0.32, 1.055, z + 0.262, r=0.005)
        vieleck('h_holz_dunkel', [(x - 0.32, 1.02, z + 0.24), (x + 0.32, 1.02, z + 0.24), (x + 0.32, 1.22, z - 0.18), (x - 0.32, 1.22, z - 0.18)], (x, 3, z + 1))
        bild('buch', (x - 0.28, 1.052, z + 0.2), (x + 0.28, 1.052, z + 0.2), (x + 0.28, 1.224, z - 0.155), (x - 0.28, 1.224, z - 0.155))
        rohr('h_rot', [(x + 0.02, 1.226, z - 0.155), (x + 0.02, 1.058, z + 0.2), (x + 0.03, 0.92, z + 0.28)], 0.007, seg=4)
    for z in (-6.9, -1.9):
        with ding('okno', frei=True):
            _schlitz(11.6, 3.4, z, -1, 0, 0.36, 1.2)


# ------------------------------------------------------------------ Eingang: Portal, Schilder, Tücherkorb
def eingang(r):
    with ding('portal', von=(7.1, -2.0), frei=True, plus=0.0):                        # Bogenfeld und verzierte Rahmung
        for i, (rr, mat, d) in enumerate(((1.12, 'khr_stein', 0.05), (0.98, 'h_rot', 0.07), (0.86, 'khr_gold', 0.09))):
            ki.ring(mat, 'N', 7.1, 2.48, rr, 0.13, 0.0, -0.01, d, 16, 0.18)
        ki.platte('khr_putz', 'N', ki.bogenlinie(7.1, 2.48, 0.74, 16), 0.0, -0.01, 0.03)
        ki.kreuz('khr_gold', 7.1, 2.55, -0.08, 0.4)
    for s in (-1, 1):
        with ding('portal', von=(7.1, -2.0), plus=0.0):
            x = 7.1 + s * 0.96
            kiste('khr_stein', x - 0.14, 0, -0.1, x + 0.14, 0.2, -0.001, r=0.015)
            saeule(x, 0.2, 2.38, -0.09, 0.07, 'khr_stein')
            kiste('khr_stein', x - 0.16, 2.38, -0.16, x + 0.16, 2.52, -0.001, r=0.015)
    r.bild('tablichka', 'S', 5.45, 1.68, 0.5, 0.31, wort='tablichka', rahmen='h_holz_dunkel', rand=0.025)
    with ding('korzina', von=(5.3, -1.6)):
        x, z = 5.35, -0.45
        dreh('h_korb', [(0.2, 0), (0.25, 0.22), (0.27, 0.4), (0.25, 0.4), (0.23, 0.24), (0, 0.22)], x, 0.0, z, 20)
        rohr('h_korb', [(x + 0.27 * math.sin(i * math.pi / 10), 0.4, z + 0.27 * math.cos(i * math.pi / 10)) for i in range(21)], 0.016, seg=5)
    with ding('platok', von=(5.3, -1.6), frei=True):
        for i, (m, dx, dz, h) in enumerate((('h_blau', -0.09, 0.05, 0.0), ('h_rost', 0.08, 0.03, 0.01), ('h_gruen', 0.0, -0.09, 0.02), ('h_creme', 0.02, 0.02, 0.07))):
            w.polster(m, x + dx - 0.11, 0.35 + h, z + dz - 0.08, x + dx + 0.11, 0.47 + h, z + dz + 0.08, r=0.04, fein=2)
        kit.schlauch('h_blau', [(x - 0.14, 0.4, z - 0.18, 0.04), (x - 0.19, 0.44, z - 0.25, 0.035), (x - 0.2, 0.22, z - 0.3, 0.02)], seg=8, flach=0.4)
    with ding('rospis', frei=True, plus=0.0):                                          # Bordüre über die Südwand
        for x1 in (2.62, 4.56):
            bild('borduere', (x1 + 1.3, 2.52, -0.006), (x1, 2.52, -0.006), (x1, 2.73, -0.006), (x1 + 1.3, 2.73, -0.006))
        for x1 in (8.34, 9.96):
            bild('borduere', (x1 + 1.62, 2.52, -0.006), (x1, 2.52, -0.006), (x1, 2.73, -0.006), (x1 + 1.62, 2.73, -0.006))


# ------------------------------------------------------------------ Kerzenverkauf
def kerzentisch():
    x1, x2, z1, z2 = 9.2, 11.1, -1.4, -0.7
    with ding('stolik', von=(8.6, -2.3)):
        kiste('h_holz_dunkel', x1, 0.9, z1, x2, 0.95, z2, r=0.012)
        kiste('h_holz', x1 + 0.04, 0.05, z1 + 0.03, x2 - 0.04, 0.9, z2 - 0.05, r=0.008)
        for i in range(3):
            a = x1 + 0.1 + i * 0.6
            kiste('h_holz_dunkel', a, 0.12, z1 + 0.016, a + 0.52, 0.6, z1 + 0.034, r=0.01)
    with ding('tablichka', von=(8.6, -2.3), frei=True):
        bild('schild_kerzen', (10.62, 0.66, z1 - 0.004), (9.68, 0.66, z1 - 0.004), (9.68, 0.86, z1 - 0.004), (10.62, 0.86, z1 - 0.004))
    for i, (x, h) in enumerate(((9.38, 0.3), (9.62, 0.24), (9.86, 0.18))):             # Kerzen in drei Größen
        with ding('svecha', von=(8.8, -2.2), frei=True):
            kiste('h_holz', x - 0.09, 0.951, -1.18, x + 0.09, 1.03, -1.0, r=0.008)
            for a in range(4):
                for b in range(4):
                    kerze(x - 0.06 + a * 0.04, 1.0, -1.15 + b * 0.04, h - 0.03, 0.006 + 0.002 * (2 - i), brennt=False)
    with ding('monety', von=(9.6, -2.3), frei=True):
        dreh('messing', [(0.07, 0), (0.1, 0.022), (0.092, 0.022), (0.065, 0.008), (0, 0.008)], 10.12, 0.951, -1.22, 16)
        for i in range(7):
            a = i * 2.4
            zylinder('khr_gold' if i % 2 else 'stahl', 0.016, 0.006, 10.12 + 0.045 * math.sin(a) * (i > 0), 0.96 + 0.001 * i, -1.22 + 0.045 * math.cos(a) * (i > 0), 8, fase=0)
    with ding('zapiska', von=(9.8, -2.3), frei=True):
        for i, (x, z) in enumerate(((10.3, -1.14), (10.33, -1.17))):
            y = 0.952 + i * 0.002
            bild('zettel', (x + 0.15, y, z - 0.02), (x, y, z - 0.02), (x, y, z + 0.17), (x + 0.15, y, z + 0.17))
        rohr('h_buch_blau', [(10.47, 0.958, -1.3), (10.49, 0.958, -1.16)], 0.005, seg=5)
    with ding('yashchik', von=(10.0, -2.3), frei=True):                                # Spendenkasten mit Schlitz
        kiste('h_holz', 10.66, 0.951, -1.24, 10.94, 1.19, -1.0, r=0.012)
        kiste('messing', 10.72, 1.188, -1.14, 10.88, 1.196, -1.1, r=0); kiste('dunkel', 10.74, 1.194, -1.126, 10.86, 1.199, -1.114, r=0)
        ki.kreuz('khr_gold', 10.8, 0.99, -1.246, 0.15)


# ------------------------------------------------------------------ Umgang: Treppe, Geländer, Truhe, Wandbilder
def umgang(r):
    for i in range(9):
        z2 = -6.3 - i * 0.3
        with ding('lestnitsa', von=(1.1, -5.3), plus=0.0):
            kiste('khr_stein', 0.01, 0 if i == 0 else i * 0.18 - 0.01, z2 - 0.3, 2.19, (i + 1) * 0.18, z2, r=0.012)
    with ding('perila', von=(1.1, -5.3), frei=True):
        for x in (0.09, 2.11):
            rohr('messing', [(x, 1.0, -6.15), (x, 1.02, -6.35), (x, 2.55, -8.9)], 0.022, seg=8, rund=0.1)
            for i in (1, 4, 7):
                z = -6.3 - i * 0.3 - 0.12
                rohr('messing', [(x, (i + 1) * 0.18, z), (x, 1.02 + (-6.35 - z) * 0.6, z)], 0.012, seg=6)
    with ding('rospis', frei=True, plus=0.0):                                          # Rankenmalerei im Umgang
        for i in range(5):
            _wandfeld('ranke', 0.005, -5.95 + i * 1.19, -5.95 + (i + 1) * 1.19, 0.02, 1.98, 1)
        for i in range(5):
            _wandfeld('ranke', 2.196, -3.34 + i * 0.66, -3.34 + (i + 1) * 0.66, 0.02, 1.98, -1)
        for i in range(2):
            _wandfeld('ranke', 2.196, -6.31 + i * 0.35, -6.31 + (i + 1) * 0.35, 0.02, 1.98, -1)
        for i in range(2):
            _wandfeld('borduere', 0.009, -5.95 + i * 2.975, -5.95 + (i + 1) * 2.975, 1.82, 2.0, 1)
        for x1 in (0.0,):
            bild('ranke', (x1 + 2.2, 0.02, -0.006), (x1, 0.02, -0.006), (x1, 1.98, -0.006), (x1 + 2.2, 1.98, -0.006))
    with ding('ikona', von=(1.2, -3.4), frei=True):
        _wandfeld('nikola', 0.06, -4.78, -4.22, 1.05, 2.0, 1)
    with ding('kiot', von=(1.2, -3.4), frei=True):
        for z1, z2 in ((-4.86, -4.78), (-4.22, -4.14)):
            kiste('h_holz_dunkel', 0.008, 0.98, z1, 0.085, 2.07, z2, r=0.012)
        kiste('h_holz_dunkel', 0.008, 2.0, -4.78, 0.085, 2.07, -4.22, r=0.012)
        kiste('h_holz_dunkel', 0.008, 0.98, -4.78, 0.085, 1.05, -4.22, r=0.012)
        kiste('h_holz_dunkel', 0.008, 0.93, -4.9, 0.16, 0.98, -4.1, r=0.01)
    lampada(0.3, 1.14, -4.5, 2.2)
    with ding('lampada', frei=True, plus=0.0):
        rohr('messing', [(0.3, 2.2, -4.5), (0.05, 2.2, -4.5)], 0.009, seg=5)
    with ding('okno', frei=True):
        _schlitz(0.0, 1.05, -2.3, 1, 0, 0.36, 0.95)
    with ding('okno', frei=True):                                                     # oben an der Treppe
        _schlitz(1.1, 1.85, -9.0, 0, 1, 0.42, 0.95)
    with ding('sunduk', von=(1.6, -1.9)):                                              # alte Truhe
        kiste('h_holz_dunkel', 0.08, 0.06, -1.55, 0.66, 0.46, -0.6, r=0.012)
        dreh_z = [(0.66, 0.46), (0.66, 0.5), (0.55, 0.57), (0.37, 0.6), (0.19, 0.57), (0.08, 0.5), (0.08, 0.46)]
        bm = bmesh.new()
        a = [bm.verts.new((x, y, -1.56)) for x, y in dreh_z]; b = [bm.verts.new((x, y, -0.59)) for x, y in dreh_z]
        bm.faces.new(a); bm.faces.new(list(reversed(b)))
        for i in range(len(a)):
            bm.faces.new([a[i], b[i], b[(i + 1) % len(a)], a[(i + 1) % len(a)]])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        w.fertig(bm, 'h_holz_dunkel', scharf=30)
        for z in (-1.38, -0.8):
            kiste('messing', 0.075, 0.06, z - 0.025, 0.668, 0.462, z + 0.025, r=0.004)
        kiste('messing', 0.66, 0.33, -1.12, 0.678, 0.43, -1.03, r=0.004)
        for z in (-1.5, -0.7):
            kiste('h_holz_dunkel', 0.1, 0, z, 0.64, 0.06, z + 0.06, r=0.006)


# ------------------------------------------------------------------ Licht (alles gebacken)
def licht(r):
    warm, kerz, tag = (1.0, 0.86, 0.66), (1.0, 0.68, 0.38), (0.86, 0.92, 1.0)
    for x, z, nx, nz in ((CX, -9.0, 0, 1), (11.6, CZ, -1, 0), (CX, 0.0, 0, -1), (2.6, CZ, 1, 0)):
        flaechenlicht(x + nx * 0.3, 6.7, z + nz * 0.3, 1.6, 1.2, (nx, -0.75, nz), 75, tag)
    flaechenlicht(CX, 11.85, CZ, 1.6, 1.6, (0, -1, 0), 130, tag)
    flaechenlicht(CX, 10.2, CZ, 1.2, 1.2, (0, 1, 0), 18, warm)
    flaechenlicht(CX, 3.45, -4.3, 1.2, 1.2, (0, -1, 0), 55, warm)                     # Kronleuchter
    flaechenlicht(CX, 4.6, -4.3, 1.0, 1.0, (0, 1, 0), 25, kerz)
    for x in (5.05, 9.15):
        flaechenlicht(x, 1.65, -7.1, 0.35, 0.35, (0, -1, 0), 7, kerz)
        flaechenlicht(x, 1.6, -7.25, 0.35, 0.35, (0, 0.3, -1), 10, kerz)
    flaechenlicht(3.3, 1.5, -6.6, 0.4, 0.4, (0, -1, 0), 6, kerz)
    flaechenlicht(CX, 4.3, -5.6, 5.0, 1.0, (0, -0.55, -1), 55, warm)                   # auf die Ikonostase
    for x in (5.72, 8.48):
        flaechenlicht(x, 2.55, -8.35, 0.12, 0.12, (0, -0.4, -1), 3, kerz)
    flaechenlicht(1.1, 3.25, -4.5, 0.6, 1.6, (0, -1, 0), 16, warm)
    flaechenlicht(1.1, 3.25, -1.6, 0.6, 1.2, (0, -1, 0), 10, warm)
    flaechenlicht(1.1, 3.28, -7.6, 0.7, 1.0, (0, -1, 0.5), 14, tag)                     # Licht von oben an der Treppe
    flaechenlicht(1.1, 2.3, -8.75, 0.35, 0.7, (0, -0.35, 1), 9, tag)
    flaechenlicht(0.15, 1.6, -2.3, 0.3, 0.8, (1, -0.2, 0), 7, tag)
    aufhellung(r, 45, warm)
    flaechenlicht(CX, 2.6, -0.5, 4.0, 1.2, (0, -0.25, -1), 20, warm)
