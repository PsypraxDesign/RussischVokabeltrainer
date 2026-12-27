"""Fitnessraum (Modul sportzal), 5,0 × 4,4 m: Sprossenwand und Anatomie-Plakat im Norden, Fenster mit Laufband im Westen,
Spiegelwand mit Hanteln im Osten, Bank und Tür im Süden. In der Mitte liegt die Matte; Barsik sitzt auf der Waage."""
import math

import bmesh

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, bild_wand, ding, dreh, kiste, kugel, material, rohr, schlauch, zylinder

AUGEN = [(0.4, -4.1, 4.6, -0.3)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)


def bau():
    stoffe.alles(); kit.tafel('sportzal')
    material('sz_wand', '#d3e2da', 'korn', 0.5, glanz=0.05, rau=0.9)
    material('sz_akzent', '#5f8d8a', 'korn', 0.5, glanz=0.08, rau=0.85)
    material('sz_boden', '#d2a673', 'parkett', 1.4, glanz=0.45, rau=0.3, laengs=False)
    material('sz_ball', '#3fa7a2', glanz=0.55, rau=0.3)
    material('sz_sack', '#a8322b', 'leder', 0.4, glanz=0.45, rau=0.4)
    material('sz_stahl', '#c6cbd1', glanz=0.8, rau=0.25, metall=True)
    material('sz_schwarz', '#2c2e33', 'korn', 0.3, glanz=0.25, rau=0.5)
    material('sz_orange', '#e58a3a', glanz=0.35, rau=0.4)
    r = Raum(5.0, 4.4, 2.7, waende={'N': 'sz_akzent', 'O': 'sz_wand', 'S': 'sz_wand', 'W': 'sz_wand'}, boden='sz_boden',
             fenster=[('W', -3.5, -1.5, 0.9, 2.3)], tueren=[('S', 0.5, 1.4, 2.05)])
    r.heizung('W', -1.35, -0.45); r.vorhaenge('W', -3.5, -1.5, 'h_senf', y2=2.45, y1=0.9, breit=0.35)
    r.schalter('S', 1.62); r.steckdose('W', -3.75, 0.3)
    kit.hindernis(4.05, -4.4, 5.0, -3.25)                      # Ecke hinter dem Boxsack
    sprossenwand(); plakat_anatomie(); wand_nord(r); boxsack(); laufband(); spiegelwand(); hanteln()
    matte_und_ball(); heimtrainer(); bank(r); waage_kater()
    kit.deckenlampe(1.45, -2.2, 2.7, r=0.3, art='flach', watt=28, wort='lampa')
    kit.deckenlampe(3.55, -2.2, 2.7, r=0.3, art='flach', watt=28, wort='lampa')
    aufhellung(r, 24)


def sprossenwand():
    z = -4.4
    with ding('shvedskaya_stenka', von=(1.0, -2.9)):
        for x in (0.22, 1.3):
            kiste('h_eiche', x, 0.0, z + 0.004, x + 0.08, 2.42, z + 0.11, r=0.015, seg=2)
        for i in range(12):
            y = 0.18 + i * 0.19
            rohr('h_holz', [(0.29, y, z + 0.09), (1.31, y, z + 0.09)], 0.021, seg=10)
    with ding('turnik', von=(1.0, -2.9), frei=True):
        for x in (0.26, 1.34):
            rohr('sz_stahl', [(x, 2.34, z + 0.1), (x, 2.46, z + 0.38)], 0.018, seg=8)
        rohr('sz_stahl', [(0.22, 2.46, z + 0.38), (1.38, 2.46, z + 0.38)], 0.02, seg=10)


def _ausschnitt(feld, x0, y0, s, px1, py1, px2, py2, z):
    """Stück der Maltafel (px, py = Lage im Feld) als Rechteck an der Nordwand."""
    import bmesh
    wk = kit._wk
    fx, fy, fb, fh = wk.ATLAS[feld]
    bm = bmesh.new(); lage = bm.loops.layers.uv.new('bild')
    xa, xb, ya, yb = x0 + px1 * s, x0 + px2 * s, y0 - py2 * s, y0 - py1 * s
    f = bm.faces.new([bm.verts.new(p) for p in ((xa, ya, z), (xb, ya, z), (xb, yb, z), (xa, yb, z))])
    for l, (u, v) in zip(f.loops, ((px1, py2), (px2, py2), (px2, py1), (px1, py1))):
        l[lage].uv = wk.uv(feld, u / fb, 1 - v / fh)
    w.fertig(bm, 'w_bilder', uv='fertig')


KOERPER = [  # wort, Rechteck in Pixeln des Plakats (600 × 520)
    ('golova', 108, 64, 192, 150), ('sheya', 128, 150, 172, 172), ('plecho', 86, 172, 128, 208), ('grud', 128, 172, 174, 232),
    ('zhivot', 124, 232, 176, 282), ('ruka', 56, 208, 108, 350), ('koleno', 108, 342, 192, 388), ('noga', 108, 392, 192, 470),
    ('golova', 412, 62, 488, 150), ('spina', 402, 172, 498, 282),
]


def plakat_anatomie():
    x0, x1, y1, y0, s = 1.72, 2.92, 0.92, 1.96, 0.002
    z = -4.4 + 0.022
    with ding('plakat', von=(2.3, -2.7), frei=True):
        kiste('h_holz', x0 - 0.035, y1 - 0.035, -4.398, x1 + 0.035, y0 + 0.035, -4.4 + 0.018, r=0.006)
    xs = sorted({0, 600, *[v for k in KOERPER for v in (k[1], k[3])]})
    ys = sorted({0, 520, *[v for k in KOERPER for v in (k[2], k[4])]})

    def wer(px, py):
        return next((k[0] for k in KOERPER if k[1] <= px <= k[3] and k[2] <= py <= k[4]), None)
    for a, b in zip(ys, ys[1:]):                                                     # freie Streifen = Plakat
        i = 0
        while i < len(xs) - 1:
            if wer((xs[i] + xs[i + 1]) / 2, (a + b) / 2):
                i += 1; continue
            j = i
            while j < len(xs) - 1 and not wer((xs[j] + xs[j + 1]) / 2, (a + b) / 2):
                j += 1
            with ding('plakat', von=(2.3, -2.7), frei=True, plus=0.0):
                _ausschnitt('anatomie', x0, y0, s, xs[i], a, xs[j], b, z)
            i = j
    for wort, px1, py1, px2, py2 in KOERPER:                                          # je Körperteil eine eigene Klickfläche
        with ding(wort, von=(2.3, -3.2), frei=True, plus=0.0, kasten=False):         # flacher Klickquader von Hand: ragt nicht vor
            _ausschnitt('anatomie', x0, y0, s, px1, py1, px2, py2, z + 0.004)
        kit.zone(wort, x0 + px1 * s, y0 - py2 * s, z - 0.004, x0 + px2 * s, y0 - py1 * s, z + 0.007, stueck=True, von=(2.3, -3.2))


def wand_nord(r):
    z = -4.4
    with ding('chasy', frei=True):
        zylinder_wand('h_lack', 0.17, 0.04, 2.32, 2.32, z + 0.001)
        bild('uhr', (2.21, 2.21, z + 0.043), (2.43, 2.21, z + 0.043), (2.43, 2.43, z + 0.043), (2.21, 2.43, z + 0.043))
    with ding('obruch', von=(3.4, -2.8), frei=True):
        ring = [(3.52 + 0.39 * math.cos(a * math.pi / 14), 1.28 + 0.39 * math.sin(a * math.pi / 14), z + 0.04) for a in range(29)]
        rohr('h_rosa', ring, 0.017, seg=8)
        kiste('sz_stahl', 3.5, 1.665, z, 3.54, 1.69, z + 0.07, r=0.004)
    with ding('polka', von=(3.6, -2.8), frei=True):
        kiste('h_eiche', 3.2, 1.98, z + 0.002, 4.0, 2.02, z + 0.24, r=0.006)
        for x in (3.28, 3.9):
            rohr('dunkel', [(x, 1.86, z + 0.01), (x, 1.98, z + 0.18)], 0.008, seg=6)
    with ding('kolonka', von=(3.6, -2.8), frei=True):
        kiste('sz_schwarz', 3.27, 2.021, z + 0.04, 3.57, 2.21, z + 0.2, r=0.025, seg=2)
        for x in (3.34, 3.5):
            zylinder_wand('sz_stahl', 0.052, 0.008, x, 2.115, z + 0.2)
            zylinder_wand('dunkel', 0.03, 0.012, x, 2.115, z + 0.204)
    with ding('kubok', von=(3.6, -2.8), frei=True):
        x = 3.78
        dreh('messing', [(0.06, 0), (0.06, 0.02), (0.014, 0.04), (0.014, 0.09), (0.07, 0.13), (0.085, 0.2), (0.075, 0.2), (0.06, 0.14), (0, 0.12)], x, 2.02, z + 0.12, 20)
        for s in (-1, 1):
            rohr('messing', [(x + s * 0.075, 2.2, z + 0.12), (x + s * 0.13, 2.17, z + 0.12), (x + s * 0.07, 2.14, z + 0.12)], 0.007, seg=6, rund=0.03)
    with ding('medal', von=(3.6, -2.8), frei=True):
        for x, m in ((4.14, 'messing'), (4.28, 'sz_stahl')):
            rohr('h_rot', [(x - 0.05, 2.0, z + 0.012), (x, 1.87, z + 0.012), (x + 0.05, 2.0, z + 0.012)], 0.008, seg=6)
            zylinder_wand(m, 0.045, 0.015, x, 1.84, z + 0.005)
        kiste('h_holz_dunkel', 4.05, 1.99, z + 0.001, 4.37, 2.03, z + 0.03, r=0.004)
    with ding('shtanga', von=(2.4, -2.9)):
        rohr('sz_stahl', [(1.78, 0.17, -4.12), (3.12, 0.17, -4.12)], 0.017, seg=8)
        for x in (1.92, 2.84):
            for dx, rad in ((0, 0.17), (0.055, 0.13)):
                zylinder_quer('sz_schwarz', rad, 0.045, x + dx, 0.17, -4.12)
    with ding('myach', von=(1.8, -2.9)):
        kugel('sz_orange', 0.14, 1.58, 0.14, -3.9, seg=18, ringe=12)
        for q in (0.0, 1.57):
            rohr('sz_schwarz', [(1.58 + 0.141 * math.sin(a * math.pi / 10) * math.cos(q), 0.14 - 0.141 * math.cos(a * math.pi / 10), -3.9 + 0.141 * math.sin(a * math.pi / 10) * math.sin(q)) for a in range(21)], 0.004, seg=4)


def zylinder_wand(mat, radius, dicke, x, y, z):
    """Scheibe an der Nordwand (Achse nach Süden), Rückseite bei z."""
    from mathutils import Matrix
    zylinder(mat, radius, dicke, x, 0, 0, 24, fase=0.004)
    w.TEILE[-1].data.transform(Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Translation(-w.P(x, 0, 0)))


def zylinder_quer(mat, radius, dicke, x, y, z):
    """Scheibe mit Achse entlang x (Hantelscheiben), Mitte x, y, z."""
    from mathutils import Matrix
    zylinder(mat, radius, dicke, 0, 0, 0, 20, fase=0.01)
    w.TEILE[-1].data.transform(Matrix.Translation(w.P(x + dicke / 2, y, z)) @ Matrix.Rotation(math.radians(-90), 4, 'Y'))


def boxsack():
    x, z = 4.38, -3.75
    with ding('grusha', von=(3.2, -2.5), frei=True):
        dreh('sz_sack', [(0, 0.66), (0.14, 0.69), (0.185, 0.76), (0.19, 1.6), (0.165, 1.69), (0.06, 1.73), (0, 1.74)], x, 0, z, 24, scharf=80)
        for y in (0.86, 1.48):
            dreh('sz_schwarz', [(0.193, y), (0.195, y + 0.04), (0.193, y + 0.08)], x, 0, z, 24, offen=True)
        for a in (0, 2.09, 4.19):
            rohr('sz_stahl', [(x + 0.12 * math.sin(a), 1.71, z + 0.12 * math.cos(a)), (x, 2.05, z)], 0.008, seg=6)
        rohr('sz_stahl', [(x, 2.04, z), (x, 2.7, z)], 0.012, seg=6)
    with ding('perchatki', von=(3.6, -2.6), frei=True):
        for i, zz in enumerate((-3.42, -3.28)):
            y = 1.35 - i * 0.05
            schlauch('sz_sack', [(4.9, y + 0.11, zz, 0.03), (4.9, y + 0.04, zz, 0.075), (4.89, y - 0.07, zz, 0.085), (4.89, y - 0.14, zz, 0.05)], seg=12)
            zylinder('h_lack', 0.037, 0.05, 4.9, y + 0.11, zz, 12)
            rohr('dunkel', [(4.9, y + 0.16, zz), (4.99, 1.62, -3.35)], 0.004, seg=5)


def laufband():
    x1, x2, z1, z2 = 0.42, 1.98, -2.82, -2.02
    with ding('dorozhka', von=(2.6, -1.6)):                                           # Band mit Rahmen
        kiste('sz_schwarz', x1, 0.0, z1, x2, 0.14, z2, r=0.03, seg=2)
        kiste('dunkel', x1 + 0.04, 0.14, z1 + 0.13, x2 - 0.02, 0.152, z2 - 0.13, r=0.003)
        for z in (z1 + 0.02, z2 - 0.12):
            kiste('sz_stahl', x1 + 0.02, 0.14, z, x2 - 0.02, 0.162, z + 0.1, r=0.004)
    with ding('dorozhka', von=(2.6, -1.6)):                                           # Säulen, Pult, Griffe
        for z in (z1 + 0.05, z2 - 0.1):
            kiste('sz_stahl', x1 + 0.03, 0.12, z, x1 + 0.09, 1.12, z + 0.05, r=0.012)
            rohr('sz_schwarz', [(x1 + 0.06, 1.08, z + 0.025), (x1 + 0.62, 1.04, z + 0.025)], 0.022, seg=10)
        kiste('sz_schwarz', x1 - 0.01, 1.1, z1 + 0.06, x1 + 0.12, 1.36, z2 - 0.06, r=0.025, seg=2)
        bild('anzeige', (x1 + 0.1215, 1.135, z2 - 0.14), (x1 + 0.1215, 1.135, z1 + 0.14), (x1 + 0.1215, 1.325, z1 + 0.14), (x1 + 0.1215, 1.325, z2 - 0.14), mat='w_glasur')
    with ding('knopka', von=(2.0, -1.6), frei=True):                                  # roter Notknopf
        kugel('h_rot', 0.022, x1 + 0.12, 1.12, -2.42, seg=10, ringe=6)


def spiegelwand():
    x = 4.996
    with ding('zerkalo', von=(3.3, -2.1), frei=True):
        for i in range(3):
            z1 = -3.0 + i * 0.73
            kiste('spiegel', x - 0.012, 0.12, z1 + 0.006, x - 0.002, 2.2, z1 + 0.724, r=0)
        for y in (0.1, 2.2):
            kiste('h_lack', x - 0.02, y, -3.0, x, y + 0.025, -0.81, r=0)
        for i in range(4):
            z = -3.0 + i * 0.73
            kiste('h_lack', x - 0.019, 0.12, z - 0.006, x, 2.2, z + 0.006, r=0)


def hantel(x, y, z, farbe, rad=0.052, lang=0.21):
    rohr('sz_stahl', [(x - lang / 2, y, z), (x + lang / 2, y, z)], 0.013, seg=8)
    for s in (-1, 1):
        zylinder_quer(farbe, rad, 0.045, x + s * (lang / 2), y, z)


def hanteln():
    x1, x2, z1, z2 = 4.56, 4.93, -2.75, -1.75
    with ding('ganteli', von=(3.4, -2.1)):
        for z in (z1, z2 - 0.04):
            kiste('sz_schwarz', x1 + 0.02, 0.0, z, x1 + 0.07, 0.62, z + 0.04, r=0.005)
            kiste('sz_schwarz', x2 - 0.07, 0.0, z, x2 - 0.02, 0.72, z + 0.04, r=0.005)
        for y in (0.22, 0.55):
            kiste('sz_stahl', x1, y, z1 - 0.02, x2, y + 0.025, z2 + 0.02, r=0.004)
        for i, m in enumerate(('sz_schwarz', 'sz_schwarz', 'sz_schwarz')):
            hantel(4.74, 0.245 + 0.07, z1 + 0.14 + i * 0.3, m, 0.07, 0.24)
        for i, m in enumerate(('h_rot', 'sz_ball', 'h_senf', 'h_rosa')):
            hantel(4.74, 0.575 + 0.046, z1 + 0.11 + i * 0.25, m, 0.045, 0.2)
    with ding('girya', von=(3.6, -1.7)):
        for x, z, rad in ((4.65, -1.45, 0.11), (4.8, -1.2, 0.085)):
            kugel('sz_schwarz', rad, x, rad * 0.92, z, seg=18, ringe=12)
            rohr('sz_stahl', [(x, rad * 1.6, z - rad * 0.7), (x, rad * 2.6, z - rad * 0.45), (x, rad * 2.6, z + rad * 0.45), (x, rad * 1.6, z + rad * 0.7)], rad * 0.17, seg=8, rund=rad * 0.45)


def matte_und_ball():
    x1, x2, z1, z2 = 2.25, 3.2, -2.72, -0.98
    with ding('kovrik', von=(2.7, -0.55), frei=True):
        kiste('sz_schwarz', x1, 0.001, z1, x2, 0.018, z2, r=0.006)
        bild('matte', (x1 + 0.004, 0.0195, z2 - 0.004), (x2 - 0.004, 0.0195, z2 - 0.004), (x2 - 0.004, 0.0195, z1 + 0.004), (x1 + 0.004, 0.0195, z1 + 0.004))
    with ding('fitbol', von=(3.0, -1.6)):
        kugel('sz_ball', 0.33, 3.62, 0.33, -3.02, seg=28, ringe=18)
        for y, q in ((0.2, 0.29), (0.33, 0.331), (0.46, 0.29)):
            rohr('h_lack', [(3.62 + q * math.cos(a * math.pi / 12), y, -3.02 + q * math.sin(a * math.pi / 12)) for a in range(25)], 0.0022, seg=4)
    with ding('skakalka', von=(4.0, -1.5), frei=True):                                # hängt an der Südwand
        kiste('sz_stahl', 3.97, 1.66, -0.07, 4.01, 1.69, -0.0, r=0.004)
        for d, y in ((0.0, 0.8), (0.04, 0.9)):
            rohr('h_rot', [(3.99 + d - 0.02, 1.68, -0.06), (3.87 - d, 1.3, -0.04), (3.92, y, -0.04 - d), (4.07, y, -0.04), (4.11 + d, 1.3, -0.04), (4.0 + d, 1.68, -0.06)], 0.009, seg=6, rund=0.2)
        for x in (3.93, 4.06):
            rohr('h_holz', [(x, 1.66, -0.055), (x + 0.01, 1.48, -0.055)], 0.017, seg=10)


def heimtrainer():
    x1, x2, z = 3.82, 4.82, -0.55
    with ding('velotrenazher', von=(3.5, -1.5)):
        for x in (x1 + 0.08, x2 - 0.1):
            kiste('sz_schwarz', x - 0.04, 0.0, z - 0.25, x + 0.04, 0.07, z + 0.25, r=0.02, seg=2)
        rohr('sz_stahl', [(x1 + 0.1, 0.07, z), (x1 + 0.3, 0.36, z), (x2 - 0.3, 0.3, z), (x2 - 0.12, 0.07, z)], 0.035, seg=10, rund=0.1)
        zylinder_wand('sz_schwarz', 0.23, 0.08, x1 + 0.3, 0.36, z - 0.04)
        zylinder_wand('sz_orange', 0.13, 0.09, x1 + 0.3, 0.36, z - 0.045)
        for s in (-1, 1):
            rohr('sz_stahl', [(x1 + 0.3, 0.36, z + s * 0.06), (x1 + 0.4, 0.25, z + s * 0.09)], 0.012, seg=6)
            kiste('dunkel', x1 + 0.36, 0.22, z + s * 0.09 - 0.05, x1 + 0.48, 0.245, z + s * 0.09 + 0.05, r=0.006)
    with ding('velotrenazher', von=(3.5, -1.5), frei=True):
        rohr('sz_stahl', [(x2 - 0.38, 0.3, z), (x2 - 0.24, 0.82, z)], 0.028, seg=10)
        w.polster('sz_schwarz', x2 - 0.39, 0.81, z - 0.09, x2 - 0.12, 0.87, z + 0.09, r=0.03, fein=2)
        rohr('sz_stahl', [(x1 + 0.34, 0.45, z), (x1 + 0.14, 1.07, z)], 0.028, seg=10)
        rohr('sz_schwarz', [(x1 + 0.22, 1.13, z - 0.24), (x1 + 0.12, 1.07, z - 0.2), (x1 + 0.12, 1.07, z + 0.2), (x1 + 0.22, 1.13, z + 0.24)], 0.018, seg=8, rund=0.05)
        kiste('dunkel', x1 + 0.1, 1.09, z - 0.07, x1 + 0.17, 1.2, z + 0.07, r=0.012)


def bank(r):
    x1, x2, z1, z2 = 2.0, 3.55, -0.42, -0.07
    with ding('skameyka', von=(2.8, -1.6)):
        for i in range(3):
            kiste('h_eiche', x1, 0.43, z1 + i * 0.12, x2, 0.46, z1 + i * 0.12 + 0.11, r=0.008)
        for x in (x1 + 0.08, x2 - 0.13):
            for z in (z1 + 0.02, z2 - 0.06):
                kiste('sz_stahl', x, 0, z, x + 0.05, 0.432, z + 0.04, r=0.006)
    with ding('polotentse', von=(2.5, -1.5), frei=True):
        w.polster('h_frottee', 2.1, 0.461, z1 + 0.04, 2.5, 0.52, z2 - 0.05, r=0.025, fein=2)
        w.polster('sz_ball', 2.13, 0.521, z1 + 0.06, 2.46, 0.545, z2 - 0.07, r=0.01, fein=2)
    with ding('butylka', von=(3.0, -1.5), frei=True):
        dreh('sz_ball', [(0.04, 0), (0.045, 0.02), (0.045, 0.18), (0.022, 0.215), (0.022, 0.23)], 2.85, 0.461, -0.22, 16)
        zylinder('sz_schwarz', 0.025, 0.035, 2.85, 0.69, -0.22, 12)
    with ding('sekundomer', von=(3.2, -1.5), frei=True):
        dreh('sz_stahl', [(0.045, 0), (0.05, 0.012), (0.045, 0.026)], 3.3, 0.461, -0.25, 18)
        zylinder('h_lack', 0.038, 0.004, 3.3, 0.485, -0.25, 18)
        rohr('dunkel', [(3.3, 0.49, -0.25), (3.3, 0.49, -0.282)], 0.0025, seg=4)
        kiste('sz_schwarz', 3.29, 0.47, -0.32, 3.31, 0.49, -0.3, r=0.003)
    with ding('krossovki', von=(2.6, -1.5), frei=True):
        for x in (2.18, 2.34):
            w.polster('h_lack', x, 0.0, -0.4, x + 0.12, 0.035, -0.09, r=0.015, fein=2)
            schlauch('h_blau', [(x + 0.06, 0.06, -0.14, 0.055), (x + 0.06, 0.065, -0.25, 0.058), (x + 0.06, 0.05, -0.35, 0.045)], seg=12, flach=0.75)
            rohr('h_lack', [(x + 0.03, 0.112, -0.22), (x + 0.09, 0.112, -0.27)], 0.004, seg=4)
    with ding('sumka', von=(3.2, -1.5), frei=True):
        schlauch('h_rost', [(2.8, 0.15, -0.23, 0.02), (2.83, 0.16, -0.23, 0.15), (3.3, 0.16, -0.23, 0.15), (3.33, 0.15, -0.23, 0.02)], seg=16, flach=0.95)
        rohr('sz_schwarz', [(2.92, 0.26, -0.33), (2.98, 0.36, -0.31), (3.16, 0.36, -0.31), (3.22, 0.26, -0.33)], 0.012, seg=6, rund=0.05)
    r.bild('motto', 'S', 2.55, 1.55, 0.6, 0.78, wort='plakat', rahmen='h_holz_dunkel')


def waage_kater():
    x, z = 1.68, -1.05
    with ding('vesy', von=(1.3, -2.0)):
        kiste('h_lack', x - 0.2, 0, z - 0.2, x + 0.2, 0.055, z + 0.2, r=0.02, seg=2)
        kiste('sz_stahl', x - 0.17, 0.055, z - 0.17, x + 0.17, 0.062, z + 0.17, r=0.005)
        bild('zifferblatt', (x - 0.065, 0.0635, z - 0.03), (x + 0.065, 0.0635, z - 0.03), (x + 0.065, 0.0635, z - 0.16), (x - 0.065, 0.0635, z - 0.16), mat='w_glasur')
    with ding('kot', von=(1.3, -2.0), frei=True):                                     # Barsik sitzt auf der Waage und schaut in den Raum (nach Norden)
        zk = z + 0.06
        schlauch('h_fell', [(x, 0.09, zk + 0.02, 0.085), (x, 0.17, zk + 0.01, 0.105), (x, 0.27, zk - 0.01, 0.08), (x, 0.33, zk - 0.03, 0.055)], seg=14)
        kugel('h_fell', 0.075, x, 0.39, zk - 0.05, sy=0.92, seg=16, ringe=10)
        for d in (-0.042, 0.042):
            dreh('h_fell', [(0.027, 0), (0, 0.055)], x + d, 0.44, zk - 0.045, 8)
            kugel('h_gruen', 0.011, x + d * 0.62, 0.4, zk - 0.117, seg=8, ringe=5)
            schlauch('h_waesche', [(x + d, 0.066, zk - 0.11, 0.022), (x + d, 0.1, zk - 0.075, 0.028), (x + d, 0.2, zk - 0.06, 0.025)], seg=8)
        kugel('h_rosa', 0.009, x, 0.377, zk - 0.122, seg=8, ringe=5)
        for d in (-1, 1):
            for dy in (0.0, 0.012):
                rohr('h_waesche', [(x + d * 0.025, 0.365 + dy, zk - 0.11), (x + d * 0.11, 0.358 + dy * 2.2, zk - 0.095)], 0.0012, seg=3)
        schlauch('h_fell', [(x + 0.06, 0.085, zk + 0.08, 0.03), (x + 0.16, 0.08, zk + 0.04, 0.025), (x + 0.17, 0.08, zk - 0.08, 0.02), (x + 0.11, 0.08, zk - 0.14, 0.013)], seg=10)
