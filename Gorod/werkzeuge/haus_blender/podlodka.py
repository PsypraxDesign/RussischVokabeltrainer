"""U-Boot als Museum (Modul podlodka), 3,6 × 14,4 m, Vorbild: ein Boot des 2. Weltkriegs (keine heutige Technik).
Von Süd nach Nord durch Schotts mit Durchstieg: Maschinenraum · Kombüse mit Messe · Zentrale mit Periskop · Kojen · Torpedoraum (Museum).
Die Bordwände sind oben abgeschrägt (runder Rumpf), Rohre laufen entlang der Schräge."""
import math
import random

import bmesh
from mathutils import Matrix, Vector

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, hindernis, kiste, kugel, material, rohr, zone, zylinder

AUGEN = [(0.9, -14.0, 2.7, -0.3), (0.3, -9.45, 3.3, -7.3)]
RASTER = 0.42
MITTEL = 0.63
WELT = (0.03, 0.04, 0.05)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
RND = random.Random(21)

B, T, H = 3.6, 14.4, 2.45
KNICK, EIN = 1.75, 0.55                                    # ab hier kippt die Bordwand nach innen
SCHOTTS = (-3.0, -6.0, -9.6, -11.8)


def bau():
    stoffe.alles(); kit.tafel('podlodka')
    material('sb_wand', '#b9c3b4', 'korn', 0.45, glanz=0.35, rau=0.5)
    material('sb_unten', '#5f6e66', 'korn', 0.45, glanz=0.4, rau=0.45)
    material('sb_boden', '#6d6f70', 'beton', 0.7, glanz=0.55, rau=0.4, laengs=False)
    material('sb_stahl', '#56606a', 'korn', 0.4, glanz=0.6, rau=0.35)
    material('sb_torpedo', '#7c8a78', glanz=0.75, rau=0.25)
    material('sb_borsch', '#c8362a', glanz=0.8, rau=0.2)
    material('sb_gruen', '#5d8a3e', glanz=0.3, rau=0.6)
    material('sb_orange', '#d9782c', glanz=0.3, rau=0.55)
    material('sb_alarm', '#ff5a3c', leuchtet=1.6)
    r = Raum(B, T, H, waende='sb_wand', boden='sb_boden', decke='sb_wand', stuck=False, leiste=None)
    heckschott()
    rumpf()
    for z in SCHOTTS:
        schott(z)
    maschinenraum(); kombuese(); zentrale(); kojen(); torpedoraum()
    lampen()
    aufhellung(r, 24)


def _liegend(x, y, z, achse='z'):
    m = Matrix.Rotation(math.radians(90), 4, 'X' if achse == 'z' else 'Y')
    return Matrix.Translation(w.P(x, y, z)) @ m @ Matrix.Translation(-w.P(x, 0, 0))


def liegend(mat, profil, x, y, z, seg=16, achse='z', **kw):
    """Drehkörper, dessen Achse nach Süden (achse='z') oder Osten ('x') zeigt, Fuß auf x, y, z."""
    o = dreh(mat, profil, x, 0, 0, seg, **kw)
    o.data.transform(_liegend(x, y, z, achse))
    return o


def ring(mat, x, y, z, r, rr, ebene='z', n=16):
    """Reif aus Rohr: ebene = Normale."""
    def p(a):
        c, s = math.cos(a) * r, math.sin(a) * r
        return {'z': (x + c, y + s, z), 'x': (x, y + c, z + s), 'y': (x + c, y, z + s)}[ebene]
    return rohr(mat, [p(i / n * 2 * math.pi) for i in range(n + 1)], rr, seg=6)


def handrad(x, y, z, r, ebene, wort='ventil', mat='rot'):
    ring(mat, x, y, z, r, r * 0.13, ebene, 14)
    for i in range(3):
        a = i * math.pi / 3
        c, s = math.cos(a) * r, math.sin(a) * r
        p = {'z': ((x - c, y - s, z), (x + c, y + s, z)), 'x': ((x, y - c, z - s), (x, y + c, z + s)), 'y': ((x - c, y, z - s), (x + c, y, z + s))}[ebene]
        rohr(mat, list(p), r * 0.07, seg=5)
    kugel('messing', r * 0.16, x, y, z, seg=8, ringe=5)


def oval(z, einzug=0.0, n=8):
    """Umriss eines ovalen Durchstiegs (abgerundetes Rechteck) in der Ebene z, um einzug nach innen versetzt."""
    x1, x2, y1, y2, rr = 1.36 + einzug, 2.24 - einzug, 0.26 + einzug, 1.86 - einzug, 0.38 - einzug
    pts = []
    for mx, my, a0 in ((x2 - rr, y2 - rr, 0), (x1 + rr, y2 - rr, 90), (x1 + rr, y1 + rr, 180), (x2 - rr, y1 + rr, 270)):
        pts += [(mx + rr * math.cos(math.radians(a0 + i * 90 / n)), my + rr * math.sin(math.radians(a0 + i * 90 / n)), z) for i in range(n + 1)]
    return pts


def platte(mat, z1, z2, einzug):
    """Ovale Platte zwischen z1 und z2."""
    bm = bmesh.new()
    vorn = [bm.verts.new(Vector(p)) for p in oval(z1, einzug)]
    hinten = [bm.verts.new(Vector(p)) for p in oval(z2, einzug)]
    bm.faces.new(vorn); bm.faces.new(hinten[::-1])
    for i in range(len(vorn)):
        j = (i + 1) % len(vorn)
        bm.faces.new((vorn[j], vorn[i], hinten[i], hinten[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    w.fertig(bm, mat, scharf=35)


def heckschott():
    """Ovales Schott am Ende des Maschinenraums (Südwand): Rahmen, Handrad, Riegel, Scharniere, hohe Schwelle."""
    with ding('dver', frei=True):
        rahmen = oval(-0.05)
        rohr('sb_stahl', rahmen + rahmen[:1], 0.068, seg=10)                       # dicker Rand
        platte('stahl', -0.055, -0.005, 0.03)
        innen = oval(-0.06, 0.15)
        rohr('sb_stahl', innen + innen[:1], 0.017, seg=6)
        for y in (0.66, 1.08, 1.5):                                               # Riegel
            for x, s in ((1.36, 1), (2.24, -1)):
                rohr('messing', [(x - s * 0.02, y, -0.135), (x + s * 0.15, y, -0.1)], 0.022, seg=8)
                kugel('dunkel', 0.034, x - s * 0.02, y, -0.125, seg=8, ringe=5)
        for y in (0.6, 1.52):                                                     # Scharniere
            zylinder('dunkel', 0.035, 0.2, 2.34, y - 0.1, -0.06, 10)
            kiste('dunkel', 2.14, y - 0.035, -0.085, 2.34, y + 0.035, -0.06, r=0.008)
        handrad(1.8, 1.08, -0.15, 0.2, 'z', wort='dver')
        rohr('messing', [(1.8, 1.08, -0.055), (1.8, 1.08, -0.15)], 0.03, seg=8)
        for x in (1.62, 1.8, 1.98):                                               # Nieten auf dem Sturz
            kugel('messing', 0.02, x, 1.93, -0.07, seg=6, ringe=4)
        kiste('sb_stahl', 1.27, 0.0, -0.15, 2.33, 0.19, -0.002, r=0.025)             # hohe Schwelle
        for i in range(5):
            kiste('gelb', 1.34 + i * 0.2, 0.19, -0.15, 1.44 + i * 0.2, 0.197, -0.03, r=0)


def manometer(x, y, z, r, ost):
    """Rundes Instrument an der Bordwand (ost: an der Ostwand, schaut nach Westen)."""
    s = -1 if ost else 1
    liegend('messing', [(r, 0), (r * 1.08, 0.012), (r * 0.96, 0.028)], x, y, z, 18, 'x') if not ost else liegend('messing', [(r * 0.96, -0.028), (r * 1.08, -0.012), (r, 0)], x, y, z, 18, 'x')
    d = x + s * 0.03
    a = r * 0.86
    bild('zifferblatt', (d, y - a, z + s * a), (d, y - a, z - s * a), (d, y + a, z - s * a), (d, y + a, z + s * a))


def schraege(x_wand, z1, z2):
    """Abgeschrägter oberer Teil der Bordwand."""
    s = 1 if x_wand == 0 else -1
    e = [(x_wand, KNICK, z1), (x_wand, KNICK, z2), (x_wand + s * EIN, H + 0.002, z2), (x_wand + s * EIN, H + 0.002, z1)]
    bm = bmesh.new()
    pts = [Vector(p) for p in e]
    if (pts[1] - pts[0]).cross(pts[2] - pts[1]).dot(Vector((s, -0.3, 0))) < 0:
        pts.reverse()
    bm.faces.new([bm.verts.new(p) for p in pts])
    w.fertig(bm, 'sb_wand')


def rumpf():
    for x in (0, B):
        s = 1 if x == 0 else -1
        z = 0.0
        while z > -T + 0.01:
            z2 = max(-T, z - 1.2)
            with ding('stena', frei=True, kasten=False):
                schraege(x, z, z2)
            for k in range(6):                                                  # Klickflächen liegen knapp hinter der Schräge (sonst verdecken sie Rohre und Spanten)
                a, hh = EIN * k / 6, (H - KNICK) / 6
                q = sorted((x + s * (a - 0.09), x + s * (a + 0.006)))
                zone('stena', q[0], KNICK + k * hh, z2, q[1], KNICK + (k + 1) * hh, z, stueck=True)
            z = z2
        # Spanten
        z = -0.6
        while z > -T + 0.3:
            if min(abs(z - q) for q in SCHOTTS) > 0.25 and not -8.2 < z < -6.4:    # nicht vor Wandtafel und Manometern
                with ding('shpangout', frei=True, plus=0.0):
                    rohr('sb_stahl', [(x + s * 0.012, 0.0, z), (x + s * 0.012, KNICK, z)], 0.034, seg=6)
            z -= 1.2
        # untere Verkleidung
        with ding('stena', frei=True, kasten=False):
            kiste('sb_unten', min(x, x + s * 0.008), 0, -T + 0.004, max(x, x + s * 0.008), 0.6, -0.004, r=0)
    # Rohrleitungen
    for x, y, r, mat in ((0.27, 1.98, 0.036, 'rot'), (B - 0.27, 1.98, 0.036, 'sb_stahl')):
        for a, b in zip((-0.05, *SCHOTTS), (*SCHOTTS, -T + 0.05)):
            with ding('truby', frei=True, plus=0.0):
                rohr(mat, [(x, y, a - 0.05), (x, y, b + 0.05)], r, seg=8)


def schott(z):
    with ding('pereborka', frei=False, plus=0.0):
        kiste('sb_wand', 0.0, 0, z - 0.04, 1.3, KNICK, z + 0.04, r=0.004)
    with ding('pereborka', frei=False, plus=0.0):
        kiste('sb_wand', 2.3, 0, z - 0.04, B, KNICK, z + 0.04, r=0.004)
    with ding('pereborka', frei=True, plus=0.0):
        kiste('sb_wand', EIN, 1.92, z - 0.04, B - EIN, H, z + 0.04, r=0)
        kiste('sb_wand', 0.3, KNICK, z - 0.038, EIN, 2.1, z + 0.038, r=0); kiste('sb_wand', B - EIN, KNICK, z - 0.038, B - 0.3, 2.1, z + 0.038, r=0)
        kiste('sb_wand', 1.3, KNICK, z - 0.039, 1.32, 1.93, z + 0.039, r=0)
    for a, b in (((1.3, 0.05), (1.3, 1.62)), ((2.3, 0.05), (2.3, 1.62)), ((1.6, 1.92), (2.0, 1.92))):    # Rahmen des Durchstiegs, je Stück eigene Klickfläche
        with ding('lyuk', frei=True, plus=0.0):
            for d in (-0.055, 0.055):
                rohr('sb_stahl', [(a[0], a[1], z + d), (b[0], b[1], z + d)], 0.045, seg=8)
    for seite, x, xm in ((1, 1.3, 1.6), (-1, 2.3, 2.0)):
        for d in (-0.055, 0.055):
            pts = [(xm - seite * 0.3 * math.cos(i / 6 * math.pi / 2), 1.62 + 0.3 * math.sin(i / 6 * math.pi / 2), z + d) for i in range(7)]
            for i in range(0, 6, 2):
                with ding('lyuk', frei=True, plus=0.0):
                    rohr('sb_stahl', pts[i:i + 3], 0.045, seg=8)
    with ding('lyuk', frei=True, plus=0.0):                                  # Schwelle
        kiste('sb_stahl', 1.3, 0, z - 0.07, 2.3, 0.06, z + 0.07, r=0.015)
    with ding('tablichka', frei=True):
        feld = {-3.0: 'sch_kambuz', -6.0: 'sch_post', -9.6: 'sch_kubrik', -11.8: 'sch_torpedy'}[z]
        for d, s in ((0.043, 1), (-0.043, -1)):
            bild(feld, (1.8 - s * 0.36, 2.0, z + d), (1.8 + s * 0.36, 2.0, z + d), (1.8 + s * 0.36, 2.18, z + d), (1.8 - s * 0.36, 2.18, z + d))


def maschinenraum():
    for x1, x2, s in ((0.06, 0.78, 1), (B - 0.78, B - 0.06, -1)):
        aussen = x2 if s > 0 else x1
        with ding('dizel', von=(1.8, -1.5)):
            kiste('sb_stahl', x1, 0, -2.6, x2, 0.5, -0.5, r=0.03)
            kiste('sb_gruen', x1 + 0.06, 0.5, -2.5, x2 - 0.06, 0.82, -0.6, r=0.05)
        with ding('dizel', von=(1.8, -1.5), frei=True):
            for i in range(6):
                zc = -0.78 - i * 0.33
                zylinder('sb_stahl', 0.11, 0.24, (x1 + x2) / 2, 0.82, zc, 12, fase=0.015)
                zylinder('messing', 0.035, 0.07, (x1 + x2) / 2, 1.06, zc, 8)
                rohr('messing', [((x1 + x2) / 2, 1.1, zc), (aussen - s * 0.04, 1.1, zc), (aussen - s * 0.02, 0.86, zc)], 0.012, seg=5, rund=0.05)
        with ding('rychag', von=(1.8, -1.5), frei=True):
            for i in range(3):
                zc = -0.9 - i * 0.55
                rohr('stahl', [(aussen, 0.55, zc), (aussen + s * 0.09, 0.85, zc)], 0.012, seg=5); kugel('rot', 0.028, aussen + s * 0.09, 0.86, zc, seg=8, ringe=5)
    for i, (x, z) in enumerate(((0.012, -1.1), (0.012, -1.45), (0.012, -1.8), (B - 0.012, -1.2), (B - 0.012, -1.7))):
        with ding('manometr', frei=True):
            manometer(x, 1.5, z, 0.1, x > 1)
    with ding('instrumenty', frei=True):                                      # Werkzeugbrett an der Südwand
        kiste('h_holz', 0.2, 1.0, -0.05, 1.05, 1.62, -0.005, r=0.005)
        for i, x in enumerate((0.32, 0.47, 0.62, 0.77, 0.92)):
            h = 0.26 + 0.05 * (i % 3)
            rohr('stahl', [(x, 1.52, -0.062), (x, 1.52 - h, -0.062)], 0.014, seg=6)
            ring('stahl', x, 1.53, -0.062, 0.028, 0.009, 'z', 10)
    with ding('ognetushitel', von=(1.8, -0.8), frei=True):
        dreh('rot', [(0, 0), (0.08, 0.01), (0.085, 0.45), (0.05, 0.52), (0.02, 0.54)], 2.6, 0.45, -0.11, 14)
        kiste('dunkel', 2.57, 0.99, -0.13, 2.68, 1.02, -0.09, r=0)
    with ding('spasatelny_krug', von=(1.8, -0.9), frei=True):
        ring('rot', 2.96, 1.35, -0.07, 0.23, 0.055, 'z', 20)
        for a in range(4):
            c, s_ = math.cos(a * math.pi / 2 + 0.78) * 0.23, math.sin(a * math.pi / 2 + 0.78) * 0.23
            kugel('weiss', 0.062, 2.96 + c, 1.35 + s_, -0.07, seg=8, ringe=6)
    with ding('vedro', von=(1.8, -2.6)):
        dreh('stahl', [(0.11, 0), (0.14, 0.27), (0.13, 0.27), (0.1, 0.03), (0, 0.03)], 0.95, 0, -2.78, 14)
        rohr('dunkel', [(0.82, 0.27, -2.78), (0.95, 0.4, -2.78), (1.08, 0.27, -2.78)], 0.006, seg=5, rund=0.07)


def kombuese():
    # Herd an der Westseite
    with ding('plita', von=(1.8, -3.8)):
        kiste('sb_stahl', 0.02, 0, -4.55, 0.72, 0.85, -3.3, r=0.02)
        kiste('stahl', 0.02, 0.85, -4.57, 0.74, 0.88, -3.28, r=0.006)
    with ding('dukhovka', von=(1.8, -3.9), frei=True):
        kiste('dunkel', 0.72, 0.2, -4.3, 0.74, 0.62, -3.55, r=0.006)
        rohr('chrom', [(0.77, 0.58, -4.22), (0.77, 0.58, -3.63)], 0.012, seg=6)
    with ding('kastryulya', von=(1.8, -3.9), frei=True):                       # Borschtschtopf
        dreh('chrom', [(0.14, 0), (0.16, 0.02), (0.17, 0.25), (0.155, 0.25), (0.15, 0.21)], 0.36, 0.88, -3.65, 18)
        dreh('sb_borsch', [(0, 0.19), (0.152, 0.21)], 0.36, 0.88, -3.65, 18, offen=True)
        for s in (-1, 1):
            rohr('dunkel', [(0.36 + s * 0.04, 1.08, -3.65 + s * 0.17), (0.36, 1.08, -3.65 + s * 0.21), (0.36 - s * 0.04, 1.08, -3.65 + s * 0.17)], 0.009, seg=5)
    with ding('chainik', von=(1.8, -4.2), frei=True):
        dreh('h_blau', [(0.1, 0), (0.12, 0.03), (0.11, 0.14), (0.06, 0.18), (0, 0.19)], 0.38, 0.88, -4.25, 14)
        kugel('dunkel', 0.022, 0.38, 1.08, -4.25, seg=8, ringe=5)
        rohr('h_blau', [(0.46, 0.93, -4.25), (0.57, 1.05, -4.25)], 0.016, seg=6)
        rohr('dunkel', [(0.31, 1.02, -4.25), (0.38, 1.15, -4.25), (0.45, 1.06, -4.25)], 0.008, seg=5, rund=0.05)
    # Regal mit Gemüse und Salz
    with ding('polka', frei=True):
        for y in (1.3, 1.62):
            kiste('h_holz', 0.02, y, -5.75, 0.36, y + 0.03, -3.4, r=0.004)
            rohr('stahl', [(0.35, y + 0.1, -5.73), (0.35, y + 0.1, -3.42)], 0.008, seg=5)
    with ding('sol', von=(1.8, -3.9), frei=True):
        zylinder('weiss', 0.06, 0.14, 0.18, 1.33, -3.6, 12); zylinder('dunkel', 0.062, 0.02, 0.18, 1.47, -3.6, 12)
        bild('salz', (0.242, 1.35, -3.55), (0.242, 1.35, -3.65), (0.242, 1.45, -3.65), (0.242, 1.45, -3.55))
    with ding('svyokla', von=(1.8, -4.5), frei=True):
        for dz, dx in ((0, 0), (0.14, 0.03), (0.27, -0.01)):
            kugel('sb_borsch', 0.065, 0.17 + dx, 1.39, -4.85 + dz, seg=10, ringe=7)
            rohr('sb_gruen', [(0.17 + dx, 1.45, -4.85 + dz), (0.19 + dx, 1.53, -4.83 + dz)], 0.012, seg=5)
    with ding('kapusta', von=(1.8, -5.0), frei=True):
        for dz in (0, 0.25):
            kugel('h_gruen', 0.11, 0.19, 1.43, -5.3 + dz, sy=0.9, seg=12, ringe=8)
    with ding('morkov', von=(1.8, -4.5), frei=True):
        for i in range(4):
            liegend('sb_orange', [(0.004, 0), (0.028, 0.17), (0.02, 0.19)], 0.07 + i * 0.07, 1.68, -4.55, 9)
            rohr('sb_gruen', [(0.07 + i * 0.07, 1.68, -4.37), (0.07 + i * 0.07, 1.72, -4.3)], 0.008, seg=4)
    with ding('tarelka', von=(1.8, -5.2), frei=True):
        for i in range(5):
            dreh('porzellan', [(0.09, 0), (0.12, 0.012), (0.115, 0.014), (0.085, 0.006)], 0.19, 1.33 + i * 0.016, -5.55, 18)
    with ding('kartofel', von=(1.8, -5.0)):
        kiste('h_holz_dunkel', 0.05, 0, -5.3, 0.55, 0.34, -4.75, r=0.01)
        for _ in range(16):
            kugel('h_korb', 0.055 + RND.random() * 0.015, 0.14 + RND.random() * 0.32, 0.36 + RND.random() * 0.03, -5.22 + RND.random() * 0.4, sy=0.8, seg=8, ringe=6)
    # Messe an der Ostseite
    with ding('stol', von=(2.0, -4.5)):
        kiste('h_holz', 2.85, 0.72, -5.35, B - 0.02, 0.76, -3.65, r=0.012)
        for z in (-5.2, -3.8):
            rohr('stahl', [(3.2, 0, z), (3.2, 0.72, z)], 0.035, seg=8)
    for z1, z2 in ((-3.62, -3.25), (-5.75, -5.38)):
        with ding('skameika', von=(2.0, (z1 + z2) / 2)):
            kiste('h_holz_dunkel', 2.85, 0.38, z1, B - 0.02, 0.45, z2, r=0.012)
            kiste('h_leder', 2.86, 0.45, z1 + 0.02, B - 0.04, 0.5, z2 - 0.02, r=0.02)
            rohr('stahl', [(3.1, 0, (z1 + z2) / 2), (3.1, 0.38, (z1 + z2) / 2)], 0.03, seg=6)
    with ding('kruzhka', von=(2.2, -4.0), frei=True):
        for x, z in ((3.02, -3.95), (3.3, -5.1)):
            dreh('h_blau', [(0.035, 0), (0.042, 0.09), (0.037, 0.09), (0.032, 0.02), (0, 0.02)], x, 0.765, z, 12)
            ring('h_blau', x - 0.05, 0.81, z, 0.025, 0.007, 'z', 8)
    with ding('khleb', von=(2.2, -4.5), frei=True):
        w.polster('h_senf', 3.12, 0.765, -4.62, 3.4, 0.88, -4.34, r=0.05, wulst=0.03)
        for i in range(3):
            kiste('h_creme', 3.02, 0.765 + i * 0.001, -4.3 + i * 0.06, 3.14, 0.785 + i * 0.004, -4.25 + i * 0.06, r=0.006)
    with ding('lozhka', von=(2.2, -4.1), frei=True):
        for z in (-4.33, -4.67):
            rohr('chrom', [(2.93, 0.768, z), (3.06, 0.768, z)], 0.007, seg=5); kugel('chrom', 0.022, 2.91, 0.767, z, sy=0.35, seg=10, ringe=5)
    with ding('tarelka', von=(2.2, -4.1), frei=True):
        for x, z in ((3.05, -4.1), (3.05, -4.9)):
            dreh('porzellan', [(0.08, 0), (0.12, 0.022), (0.11, 0.022), (0.075, 0.008), (0, 0.008)], x, 0.761, z, 18)
            dreh('sb_borsch', [(0, 0.012), (0.085, 0.014)], x, 0.761, z, 18, offen=True)
    with ding('kalendar', von=(2.0, -4.5), frei=True):
        bild('kalender', (B - 0.012, 1.15, -4.8), (B - 0.012, 1.15, -4.45), (B - 0.012, 1.6, -4.45), (B - 0.012, 1.6, -4.8))
    with ding('plakat', von=(2.0, -5.0), frei=True):
        bild('plakat_chef', (B - 0.012, 0.95, -4.2), (B - 0.012, 0.95, -3.55), (B - 0.012, 1.72, -3.55), (B - 0.012, 1.72, -4.2))


def zentrale():
    with ding('periskop', von=(1.8, -6.7)):
        zylinder('chrom', 0.085, H - 0.3, 1.8, 0.3, -7.85, 20)
        zylinder('sb_stahl', 0.17, 0.3, 1.8, 0, -7.85, 20)
    with ding('periskop', von=(1.8, -6.7), frei=True):
        kiste('sb_stahl', 1.66, 1.38, -7.9, 1.94, 1.66, -7.7, r=0.04)
        liegend('dunkel', [(0.035, 0), (0.05, 0.07), (0.052, 0.09)], 1.8, 1.55, -7.7, 14)
        for s in (-1, 1):
            rohr('dunkel', [(1.8 + s * 0.14, 1.44, -7.8), (1.8 + s * 0.3, 1.44, -7.74)], 0.022, seg=8)
        zylinder('messing', 0.11, 0.07, 1.8, 2.18, -7.85, 16)
    # Kartentisch West
    with ding('stol', von=(1.8, -6.9)):
        kiste('h_holz', 0.02, 0.86, -7.55, 0.78, 0.92, -6.35, r=0.012)
        kiste('sb_stahl', 0.06, 0, -7.5, 0.6, 0.86, -6.4, r=0.01)
    with ding('karta', von=(1.8, -6.9), frei=True):
        bild('seekarte', (0.75, 0.925, -6.45), (0.75, 0.925, -7.35), (0.05, 0.925, -7.35), (0.05, 0.925, -6.45))
    with ding('kompas', von=(1.8, -7.3), frei=True):
        dreh('messing', [(0.09, 0), (0.095, 0.045), (0.085, 0.055)], 0.62, 0.93, -7.45, 20)
        bild('kompass', (0.545, 0.987, -7.375), (0.695, 0.987, -7.375), (0.695, 0.987, -7.525), (0.545, 0.987, -7.525))
    with ding('tsirkul', von=(1.8, -6.7), frei=True):
        for s in (-1, 1):
            rohr('chrom', [(0.55, 0.94, -6.62), (0.34, 0.932, -6.62 + s * 0.08)], 0.008, seg=5)
    with ding('binokl', von=(1.8, -6.5), frei=True):
        for dz in (-0.045, 0.045):
            liegend('dunkel', [(0.038, 0), (0.045, 0.03), (0.032, 0.14), (0.026, 0.16)], 0.15, 0.966, -6.55 + dz, 12, 'x')
        kiste('dunkel', 0.2, 0.955, -6.59, 0.25, 0.975, -6.51, r=0.004)
    with ding('chasy', frei=True):
        liegend('messing', [(0.15, 0), (0.165, 0.015), (0.14, 0.04)], 0.012, 1.45, -6.9, 24, 'x')
        bild('uhr', (0.056, 1.32, -6.77), (0.056, 1.32, -7.03), (0.056, 1.58, -7.03), (0.056, 1.58, -6.77))
    with ding('mikrofon', von=(1.8, -8.2), frei=True):                        # Sprachrohr
        rohr('messing', [(0.02, 1.0, -8.35), (0.2, 1.0, -8.35), (0.2, 1.42, -8.35), (0.3, 1.46, -8.35)], 0.028, seg=8, rund=0.08)
        liegend('messing', [(0.03, 0), (0.07, 0.07), (0.075, 0.09)], 0.28, 1.46, -8.35, 16, 'x')
    with ding('kolokol', von=(1.8, -8.8), frei=True):
        rohr('messing', [(0.02, 1.68, -9.05), (0.22, 1.68, -9.05)], 0.012, seg=6)
        dreh('messing', [(0.11, 0), (0.095, 0.03), (0.07, 0.1), (0.05, 0.15), (0, 0.16)], 0.2, 1.48, -9.05, 18)
        rohr('dunkel', [(0.2, 1.5, -9.05), (0.2, 1.38, -9.05)], 0.008, seg=5); kugel('dunkel', 0.018, 0.2, 1.37, -9.05, seg=8, ringe=5)
    with ding('karta', frei=True):
        bild('tafel_ahoi', (0.012, 1.05, -7.55), (0.012, 1.05, -8.15), (0.012, 1.7, -8.15), (0.012, 1.7, -7.55))
    # Steuerstand Ost
    with ding('shturval', von=(1.8, -6.7)):
        kiste('sb_stahl', B - 0.45, 0, -6.85, B - 0.05, 0.9, -6.45, r=0.03)
        ring('h_holz', B - 0.56, 1.02, -6.65, 0.26, 0.026, 'x', 24)
        for i in range(8):
            a = i * math.pi / 4
            rohr('h_holz', [(B - 0.56, 1.02, -6.65), (B - 0.56, 1.02 + math.sin(a) * 0.33, -6.65 + math.cos(a) * 0.33)], 0.016, seg=6)
        kugel('messing', 0.05, B - 0.57, 1.02, -6.65, seg=10, ringe=6)
        rohr('messing', [(B - 0.56, 1.02, -6.65), (B - 0.4, 0.88, -6.65)], 0.025, seg=6)
    for y, z, rr in ((1.55, -6.45, 0.11), (1.55, -6.8, 0.11), (1.5, -7.25, 0.13), (1.5, -7.62, 0.09)):
        with ding('manometr', frei=True):
            manometer(B - 0.012, y, z, rr, True)
    for y, z in ((0.95, -7.3), (0.95, -7.65), (0.95, -8.0), (1.25, -7.95), (1.55, -8.05)):
        with ding('ventil', von=(2.3, z), frei=True):
            rohr('sb_stahl', [(B - 0.02, y, z), (B - 0.17, y, z)], 0.025, seg=6)
            handrad(B - 0.18, y, z, 0.11, 'x')
    with ding('lampochka', frei=True):
        kugel('sb_alarm', 0.075, B - 0.2, 1.85, -7.6, seg=10, ringe=7)
        ring('dunkel', B - 0.21, 1.85, -7.6, 0.082, 0.007, 'x', 10)
    # Leiter und Turmluk
    with ding('trap', von=(2.1, -8.6)):
        for x in (2.82, 3.2):
            rohr('stahl', [(x, 0, -9.3), (x, H - 0.02, -9.3)], 0.025, seg=8)
        for i in range(8):
            rohr('stahl', [(2.82, 0.28 + i * 0.27, -9.3), (3.2, 0.28 + i * 0.27, -9.3)], 0.015, seg=6)
    with ding('lyuk', von=(2.1, -8.6), frei=True):
        ring('sb_stahl', 3.01, H - 0.04, -9.0, 0.31, 0.045, 'y', 24)
        zylinder('dunkel', 0.3, 0.012, 3.01, H - 0.012, -9.0, 24, fase=0)
    with ding('telefon', von=(1.8, -8.6), frei=True):
        kiste('dunkel', B - 0.09, 1.12, -8.62, B - 0.01, 1.42, -8.42, r=0.02)
        rohr('dunkel', [(B - 0.11, 1.4, -8.63), (B - 0.14, 1.45, -8.52), (B - 0.11, 1.4, -8.41)], 0.022, seg=8, rund=0.04)
        rohr('dunkel', [(B - 0.08, 1.12, -8.5), (B - 0.12, 0.9, -8.56), (B - 0.1, 1.38, -8.63)], 0.006, seg=4, rund=0.08)


def kojen():
    for x1, x2, s in ((0.02, 0.78, 1), (B - 0.78, B - 0.02, -1)):
        aussen = x2 if s > 0 else x1
        for y, farbe in ((0.3, 'h_blau'), (1.14, 'h_grau')):
            with ding('koika', von=(1.8, -10.7), frei=y > 1):
                kiste('sb_stahl', x1, y, -11.55, x2, y + 0.07, -9.85, r=0.01)
                rohr('stahl', [(aussen, y + 0.19, -11.1), (aussen, y + 0.19, -10.3)], 0.012, seg=5)
                for z in (-11.53, -9.87):
                    rohr('stahl', [(aussen, 0 if y < 1 else 0.37, z), (aussen, y + 0.07, z)], 0.022, seg=6)
            with ding('odeyalo', von=(1.8, -10.7), frei=True):
                w.polster(farbe, x1 + 0.02, y + 0.07, -11.2, x2 - 0.03, y + 0.2, -9.9, r=0.05)
            with ding('podushka', von=(1.8, -11.0), frei=True):
                w.polster('h_waesche', x1 + 0.1, y + 0.08, -11.52, x2 - 0.12, y + 0.22, -11.22, r=0.05, wulst=0.025)
    with ding('foto', von=(1.8, -10.3), frei=True):
        bild('foto_boot', (0.012, 0.72, -10.5), (0.012, 0.72, -10.9), (0.012, 1.0, -10.9), (0.012, 1.0, -10.5))
        bild('foto_familie', (0.012, 0.74, -10.05), (0.012, 0.74, -10.35), (0.012, 1.02, -10.35), (0.012, 1.02, -10.05))
    with ding('kniga', von=(2.0, -10.2), frei=True):
        kiste('h_buch_rot', 2.98, 0.505, -10.25, 3.16, 0.545, -10.01, r=0.004); kiste('h_papier', 2.99, 0.515, -10.015, 3.15, 0.535, -10.005, r=0)
    with ding('furazhka', von=(1.6, -9.9), frei=True):                          # Schirmmütze am Haken des Schotts
        dreh('weiss', [(0.09, 0), (0.135, 0.05), (0.13, 0.085), (0, 0.1)], 0.95, 1.72, -9.75, 18)
        dreh('dunkel', [(0.095, -0.035), (0.092, 0.012)], 0.95, 1.72, -9.75, 18, offen=True)
        kiste('dunkel', 0.87, 1.685, -9.68, 1.03, 1.7, -9.6, r=0.004)
    with ding('kitel', von=(2.4, -9.9), frei=True):
        ring('stahl', 2.75, 1.72, -9.67, 0.025, 0.006, 'z', 8)
        w.polster('h_blau', 2.55, 0.95, -9.71, 2.95, 1.66, -9.645, r=0.03, ohne=('-z',))
        for x in (2.5, 3.0):
            rohr('h_blau', [(2.75 + (x - 2.75) * 0.7, 1.6, -9.69), (x, 1.02, -9.69)], 0.045, seg=7)
        for y in (1.15, 1.3, 1.45):
            kugel('messing', 0.015, 2.72, y, -9.715, seg=8, ringe=5)
    with ding('kot', von=(1.8, -10.6), frei=True):                               # Bordkater Mitschman auf der oberen Koje
        x, y, z = 0.42, 1.34, -10.55
        kugel('h_fell', 0.14, x, y + 0.09, z, sy=0.75, seg=14, ringe=9)
        kugel('h_fell', 0.115, x - 0.01, y + 0.09, z - 0.12, sy=0.85, seg=12, ringe=8)
        kopf = (x + 0.09, y + 0.22, z + 0.12)
        kugel('h_fell', 0.092, *kopf, seg=14, ringe=9)
        for d in (-0.055, 0.055):
            dreh('h_fell', [(0.033, 0), (0.001, 0.07)], kopf[0] - 0.01, kopf[1] + 0.06, kopf[2] + d, 8)
        for d in (-0.033, 0.033):
            kugel('sb_gruen', 0.017, kopf[0] + 0.081, kopf[1] + 0.012, kopf[2] + d, seg=8, ringe=6)
            kugel('dunkel', 0.008, kopf[0] + 0.096, kopf[1] + 0.012, kopf[2] + d, seg=6, ringe=4)
        kugel('weiss', 0.036, kopf[0] + 0.07, kopf[1] - 0.033, kopf[2], sy=0.6, seg=10, ringe=6)
        kugel('h_rosa', 0.011, kopf[0] + 0.103, kopf[1] - 0.016, kopf[2], seg=6, ringe=4)
        rohr('h_fell', [(x, y + 0.07, z - 0.2), (x + 0.2, y + 0.04, z - 0.2), (x + 0.26, y + 0.035, z - 0.02)], 0.028, seg=8, rund=0.09)
        for d in (-0.05, 0.05):
            kugel('weiss', 0.033, x + 0.13, y + 0.035, z + 0.1 + d, sy=0.7, seg=8, ringe=6)
    with ding('sunduk', von=(1.8, -10.0)):
        kiste('h_holz_dunkel', 0.66, 0, -10.35, 1.14, 0.3, -9.82, r=0.015)
        for z in (-10.25, -9.92):
            kiste('messing', 1.14, 0.02, z - 0.02, 1.147, 0.29, z + 0.02, r=0)
    with ding('botinki', von=(1.8, -11.0), frei=True):
        for x, z in ((2.72, -11.05), (2.72, -10.85)):
            w.polster('dunkel', x, 0, z, x + 0.24, 0.09, z + 0.12, r=0.04)
            zylinder('dunkel', 0.052, 0.1, x + 0.18, 0.07, z + 0.06, 10)


def torpedoraum():
    with ding('torpedny_apparat', von=(1.8, -13.0)):
        kiste('sb_stahl', 0.25, 0.1, -14.4, B - 0.25, 1.85, -14.16, r=0.03)
    for x in (1.14, 2.46):
        for y in (0.55, 1.28):
            with ding('torpedny_apparat', von=(1.8, -13.0), frei=True):
                liegend('messing', [(0.3, 0), (0.32, 0.03), (0.3, 0.06)], x, y, -14.16, 24)
                liegend('sb_torpedo', [(0.25, 0), (0.24, 0.05), (0.1, 0.08), (0, 0.085)], x, y, -14.12, 24)
                handrad(x, y, -14.01, 0.11, 'z', mat='rot')
    for x1, x2, s in ((0.06, 0.66, 1), (B - 0.66, B - 0.06, -1)):
        m = (x1 + x2) / 2
        for y in (0.52, 1.18):
            with ding('torpeda', von=(1.8, -13.0), frei=y > 1):
                liegend('sb_torpedo', [(0.05, 0), (0.12, 0.05), (0.2, 0.22), (0.21, 0.4), (0.21, 1.42), (0.19, 1.6), (0.12, 1.75), (0, 1.8)], m, y, -13.95, 18)
                liegend('messing', [(0.214, 0), (0.214, 0.05)], m, y, -12.75, 18, offen=True)
                for dy, dx in ((0.11, 0), (-0.11, 0), (0, 0.11), (0, -0.11)):
                    kiste('sb_stahl', m + dx - 0.006, y + dy - 0.006, -14.0, m + dx + 0.006, y + dy + 0.006, -13.83, r=0) if not dx else kiste('sb_stahl', m + dx - 0.05, y - 0.006, -14.0, m + dx + 0.05, y + 0.006, -13.83, r=0)
        with ding('stellazh', von=(1.8, -12.8)):
            for z in (-13.55, -12.55):
                kiste('sb_stahl', x1, 0, z - 0.05, x2, 0.3, z + 0.05, r=0.01)
                rohr('sb_stahl', [(x2 if s > 0 else x1, 0.3, z), (x2 if s > 0 else x1, 0.96, z), (x1 if s > 0 else x2, 0.96, z)], 0.025, seg=6)
    with ding('yashchik', von=(1.6, -12.2)):
        kiste('h_brett', 0.08, 0, -12.45, 0.62, 0.48, -11.95, r=0.008)
    with ding('retsept', von=(1.6, -12.2), frei=True):                             # das verlorene Borschtsch-Rezept
        bild('rezept', (0.2, 0.484, -12.02), (0.52, 0.484, -12.02), (0.52, 0.484, -12.38), (0.2, 0.484, -12.38))
    with ding('fonarik', von=(2.0, -12.2), frei=True):
        liegend('h_rot', [(0.028, 0), (0.028, 0.14), (0.045, 0.16), (0.045, 0.2)], 3.1, 0.53, -12.3, 12)
    with ding('yashchik', von=(2.0, -12.2)):
        kiste('h_brett', 2.95, 0, -12.42, B - 0.08, 0.48, -12.02, r=0.008)
    with ding('plakat', von=(2.2, -12.3), frei=True):
        bild('plakat_stille', (B - 0.012, 1.3, -12.5), (B - 0.012, 1.3, -11.95), (B - 0.012, 1.75, -11.95), (B - 0.012, 1.75, -12.5))
    with ding('tablichka', von=(1.4, -12.2), frei=True):
        bild('museum', (0.012, 1.45, -11.95), (0.012, 1.45, -12.5), (0.012, 1.73, -12.5), (0.012, 1.73, -11.95))
    with ding('yakor', von=(1.8, -12.5), frei=True):                               # Anker als Schmuck am Schott
        z = -11.87
        ring('messing', 0.7, 1.55, z, 0.055, 0.014, 'z', 12)
        rohr('dunkel', [(0.7, 1.49, z), (0.7, 0.98, z)], 0.022, seg=6)
        rohr('dunkel', [(0.53, 1.4, z), (0.87, 1.4, z)], 0.018, seg=6)
        rohr('dunkel', [(0.48, 1.2, z), (0.55, 1.03, z), (0.7, 0.97, z), (0.85, 1.03, z), (0.92, 1.2, z)], 0.025, seg=6, rund=0.08)


def lampen():
    for z in (-1.5, -4.5, -7.0, -8.7, -10.7, -13.0):
        with ding('lampa', frei=True):
            zylinder('sb_stahl', 0.13, 0.035, 1.8, H - 0.035, z, 16)
            kugel('leuchte', 0.085, 1.8, H - 0.05, z, sy=0.55, seg=14, ringe=8)
            for a in range(4):
                c, s = math.cos(a * math.pi / 4) * 0.11, math.sin(a * math.pi / 4) * 0.11
                rohr('dunkel', [(1.8 - c, H - 0.04, z - s), (1.8, H - 0.14, z), (1.8 + c, H - 0.04, z + s)], 0.004, seg=4, rund=0.07)
        warm = (1.0, 0.82, 0.58) if z in (-4.5, -10.7) else (1.0, 0.93, 0.82)
        w.flaechenlicht(1.8, H - 0.18, z, 0.5, 0.5, (0, -1, 0), 30, warm)
        w.flaechenlicht(1.8, H - 0.3, z, 0.2, 0.2, (0, 1, 0), 4, warm)
    w.flaechenlicht(B - 0.2, 1.8, -7.6, 0.15, 0.15, (-1, 0, 0), 5, (1.0, 0.35, 0.2))
