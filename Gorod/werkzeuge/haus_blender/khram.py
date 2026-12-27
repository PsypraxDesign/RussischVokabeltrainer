"""Basilius-Kathedrale von außen (Храм Васи́лия Блаже́нного), etwa ¾ der wirklichen Größe. Man kommt von Norden: hinten im Bild ist Süden, rechts (+x) der Kreml.
Acht Kapellen um den Zeltturm, Galerie, Treppenvorbauten, Glockenturm; davor Minin und Poscharski, Lobnoje Mesto. Baukasten kirche.py, Farben kreml.py."""
import math

import bmesh

import kirche as ki
import kit
import kreml
import stoffe
import werkstatt as w
from kit import bild, ding, draussen, gruppe, tafel, zone
from werkstatt import dreh, fertig, flaeche, kiste, kugel, material, rohr, zylinder

X, Z = 26, -31
AUGEN = [(4, -16, 48, 13), (4, -44, 11, -16), (41, -44, 48, -16), (11, -37, 14.5, -16), (14.5, -19.5, 38, -16), (38, -42, 41, -16)]
RASTER = 1.8
MITTEL = 0.62
WELT = (0.66, 0.74, 0.9)
GROB = {'kr_pflaster': 0.35, 'kr_dach': 0.4}
FLAECHEN = kit.flaechen_json


def bau():
    stoffe.alles(); kreml.stoffe_kreml(); tafel('khram'); draussen(52, 48, 44)
    kit.RAUM['raum'] = [0, 0, -48, 52, 44, 15]
    for n, f in (('rot', '#b23a2c'), ('gruen', '#2f7d4a'), ('blau', '#2a5fa8'), ('weiss', '#f2ede0'), ('gelb', '#e2ab32')):
        material('kh_' + n, f, glanz=0.55, rau=0.35)
    material('kr_ziegel', '#ecd2c6', 'ziegel', 0.95, laengs=False)
    material('kh_zelt', '#a9483a', 'ziegel', 1.4, laengs=False)
    with ding('mostovaya', frei=True):
        flaeche('kr_pflaster', -20, -66, 74, 28, 0)
    galerie(); kapellen(); mitte(); glocken(); vorbau(X - 14.0, Z + 6.5); vorbau(X + 14.0, Z - 4.0); denkmal(); lobnoye(); kremlseite(); kleines()
    zone('nebo', -22, -0.5, -68, 76, 48, -66.5); zone('nebo', -22, -0.5, 28.5, 76, 48, 30); zone('nebo', -22, -0.5, -68, -20, 48, 30); zone('nebo', 74, -0.5, -68, 76, 48, 30); zone('nebo', -22, 47, -68, 76, 49, 30)
    w.sonne((0.30, -0.60, -0.74), 4.2, (1.0, 0.93, 0.8))


# ------------------------------------------------------------------ Kuppeln
PROFIL = [(0.72, 0), (0.86, 0.05), (0.97, 0.13), (1.0, 0.22), (0.98, 0.31), (0.9, 0.40), (0.77, 0.49), (0.6, 0.58), (0.42, 0.67), (0.26, 0.76), (0.14, 0.85), (0.06, 0.93), (0.02, 1.0)]


def bunt(art, f1, f2, n, x, y, z, r, h, drall=0.0):
    """Gemusterte Zwiebelkuppel als Relief: drall (gedrehte Wülste), rippen, zickzack, zapfen (Pyramiden)."""
    teile = {f1: bmesh.new(), f2: bmesh.new()}
    fein = 13 if art != 'zapfen' else 11

    def prof(t):
        t = min(max(t, 0), 1)
        for (r1, h1), (r2, h2) in zip(PROFIL, PROFIL[1:]):
            if t <= h2:
                q = (t - h1) / (h2 - h1); return r1 + (r2 - r1) * q
        return 0.02

    def pkt(a, t, heb=0.0):
        rr = r * (prof(t) + heb * min(1, prof(t) * 1.6)); return (x + math.sin(a) * rr, y + t * h, z + math.cos(a) * rr)

    def flaeche_(f, ecken):
        bm = teile[f]; bm.faces.new([bm.verts.new(e) for e in ecken])
    if art in ('drall', 'rippen'):
        s = 4                                                     # je Wulst vier Streifen
        for i in range(n):
            f = f1 if i % 2 else f2
            for j in range(fein):
                t1, t2 = j / fein, (j + 1) / fein
                for k in range(s):
                    def p(kk, t):
                        q = kk / s; return pkt((i + q) / n * 2 * math.pi + drall * 2 * math.pi * t, t, 0.10 * math.sin(math.pi * q))
                    flaeche_(f, [p(k, t1), p(k + 1, t1), p(k + 1, t2), p(k, t2)])
    elif art == 'zickzack':
        m = n * 2
        def kante(a, b):
            return min(1, max(0, (b + (0.5 if a % 2 else 0)) / fein))
        for b in range(-1, fein):
            for a in range(m):
                w1, w2 = a / m * 2 * math.pi, (a + 1) / m * 2 * math.pi
                e = [pkt(w1, kante(a, b), 0.05 * (b % 2)), pkt(w2, kante(a + 1, b), 0.05 * (b % 2)), pkt(w2, kante(a + 1, b + 1), 0.05 * (b % 2)), pkt(w1, kante(a, b + 1), 0.05 * (b % 2))]
                if kante(a, b) < kante(a, b + 1) or kante(a + 1, b) < kante(a + 1, b + 1):
                    ee = [q for i, q in enumerate(e) if q not in e[:i]]
                    if len(ee) > 2:
                        flaeche_(f1 if b % 2 else f2, ee)
                if b % 2 and b > 0:                              # Stufen der erhabenen Bänder schließen (unten und oben)
                    u1, u2, o1, o2 = kante(a, b), kante(a + 1, b), kante(a, b + 1), kante(a + 1, b + 1)
                    flaeche_(f1, [pkt(w1, u1), pkt(w2, u2), pkt(w2, u2, 0.05), pkt(w1, u1, 0.05)])
                    flaeche_(f1, [pkt(w1, o1, 0.05), pkt(w2, o2, 0.05), pkt(w2, o2), pkt(w1, o1)])
    else:
        for j in range(fein):
            t1, t2 = j / fein, (j + 1) / fein
            for i in range(n):
                v = 0.5 * (j % 2); a1, a2 = (i + v) / n * 2 * math.pi, (i + v + 1) / n * 2 * math.pi
                e = [pkt(a1, t1), pkt(a2, t1), pkt(a2, t2), pkt(a1, t2)]; s = pkt((a1 + a2) / 2, (t1 + t2) / 2, 0.15)
                for k in range(4):
                    flaeche_(f1 if k in (0, 1) else f2, [e[k], e[(k + 1) % 4], s])
    for f, bm in teile.items():
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0015)
        bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=0.001)
        for k in [k for k in bm.edges if len(k.link_faces) == 1 and all(abs(v.co.y - y) < 0.01 for v in k.verts)]:   # Boden, von unten zu sehen
            l = k.link_loops[0]; bm.faces.new([l.link_loop_next.vert, l.vert, bm.verts.new((x, y, z))])
        fertig(bm, f, scharf=50)                                  # Eckenfolge ist schon außen herum richtig – nichts umdrehen


def achteck(mat, r, h, x, y, z, **kw):
    return dreh(mat, [(r, 0), (r, h)], x, y, z, 8, scharf=20, **kw)


R8 = 1 / math.cos(math.pi / 8)                                   # Umkreis zu Inkreis; dreh(seg 8): Ecken bei 0°, 45° …


def acht(x, z, wort, bauen, winkel=range(8)):
    """bauen() baut die Südseite, wird achtmal gedreht (Seitenmitten bei 22,5° + i · 45°)."""
    with ding(wort, frei=True):
        for i in winkel:
            with gruppe((x, 0, z), 22.5 + i * 45):
                bauen()


def fenster_klick(x, z, r, halb, y1, y2, winkel=range(8)):
    """Klickflächen der acht Fenster: der Quader um den achteckigen Turm steht vor den schrägen Seiten, das Fenster ragt deshalb davor heraus."""
    aussen = r * R8 + 0.35
    for i in winkel:
        s, c = math.sin(math.radians(22.5 + i * 45)), math.cos(math.radians(22.5 + i * 45))
        if abs(c) > abs(s):
            a, b = sorted((r * c - math.copysign(0.2, c), math.copysign(aussen, c))); zone('okno', x + r * s - halb, y1, z + a, x + r * s + halb, y2, z + b, stueck=True)
        else:
            a, b = sorted((r * s - math.copysign(0.2, s), math.copysign(aussen, s))); zone('okno', x + a, y1, z + r * c - halb, x + b, y2, z + r * c + halb, stueck=True)


# ------------------------------------------------------------------ Bauteile
def galerie():
    b, h = 11.6, 5.2
    with ding('khram'):
        kiste('kr_ziegel', X - b, 0, Z - b, X + b, h, Z + b, r=0)
    with ding('khram', frei=True):
        kiste('kr_stein', X - b - 0.25, 0, Z - b - 0.25, X + b + 0.25, 0.5, Z + b + 0.25, r=0.05)
        for y in (3.25, h - 0.15):
            kiste('kr_weiss', X - b - 0.22, y, Z - b - 0.22, X + b + 0.22, y + 0.28, Z + b + 0.22, r=0.06, seg=2)
    for wand, eb, m in (('S', Z + b, X), ('W', X - b, Z), ('O', X + b, Z)):
        with ding('galereya', frei=True):
            for i in range(9):
                a = m + (i - 4) * 2.55
                if wand == 'S' and i == 4:
                    continue
                ki.fenster(wand, a, 0.55, 1.5, 2.5, eb, 'kr_weiss', 'kr_glas' if i % 2 else 'kr_ziegel', 0.14)
            for i in range(10):
                a = m + (i - 4.5) * 2.55
                p, q = ki.ort(wand, a - 0.18, 0.5, eb, 0), ki.ort(wand, a + 0.18, h - 0.1, eb, 0.3); kiste('kr_weiss', *p, *q, r=0.03)
        with ding('uzor', frei=True):
            for i in range(9):
                a = m + (i - 4) * 2.55; s = -1 if wand == 'W' else 1
                l, r_ = (a - 1.0, a + 1.0) if wand in 'SW' else (a + 1.0, a - 1.0)
                bild('band1' if i % 2 else 'band2', ki.ort(wand, l, 3.68, eb, 0.02), ki.ort(wand, r_, 3.68, eb, 0.02), ki.ort(wand, r_, 4.9, eb, 0.02), ki.ort(wand, l, 4.9, eb, 0.02))
    with ding('dver', frei=True):
        ki.portal('S', X, 1.4, 2.7, Z + b, 2, 'kr_weiss')
    with ding('krysha', frei=True):
        bm = bmesh.new()
        e = [[bm.verts.new((X + sx * q, y, Z + sz * q)) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for q, y in ((b + 0.45, h + 0.13), (b - 3.2, h + 1.9))]
        for i in range(4):
            bm.faces.new([e[0][i], e[0][(i + 1) % 4], e[1][(i + 1) % 4], e[1][i]])
        bm.faces.new(e[1]); bm.faces.new(e[0][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update()
        if bm.faces[-1:] and sum(f.normal.y for f in bm.faces) < 0:
            bmesh.ops.reverse_faces(bm, faces=bm.faces)
        fertig(bm, 'kr_dach')


def kapelle(x, z, r, y1, tr, th, kr, kh, dach, wort='khram', sicht=range(8)):
    u = r * R8
    with ding(wort, frei=True):
        achteck('kr_ziegel', u, y1 - 5, x, 5, z)
        achteck('kr_ziegel', u * 0.95, r * 0.5, x, y1, z); dreh('kr_ziegel', [(u * 0.86, 0), (tr * 1.12, r * 0.55)], x, y1 + r * 0.45, z, 8, scharf=20)
        for y, d in ((y1 * 0.62 + 1.6, 0.14), (y1 - 0.35, 0.22)):
            achteck('kr_weiss', u + d, 0.3, x, y, z)
        for i in range(8):
            a = i * math.pi / 4; zylinder('kr_weiss', r * 0.075, y1 - 5.6, x + math.sin(a) * u, 5.2, z + math.cos(a) * u, 6, fase=0)
    acht(x, z, 'kokoshnik', lambda: (ki.platte('kr_ziegel', 'S', ki.bogenlinie(x, y1, r * 0.33, 8, r * 0.13), z + r, -0.25, 0.02), ki.ring('kr_weiss', 'S', x, y1, r * 0.41, r * 0.1, z + r, -0.1, 0.16, 8, r * 0.15)), sicht)
    with ding('kokoshnik', frei=True):
        for i in range(8):
            with gruppe((x, 0, z), i * 45):
                ki.platte('kr_dach', 'S', ki.bogenlinie(x, y1 + r * 0.42, r * 0.25, 8, r * 0.12), z + r * 0.86, -0.25, 0.02); ki.ring('kr_weiss', 'S', x, y1 + r * 0.42, r * 0.32, r * 0.08, z + r * 0.86, -0.1, 0.13, 8, r * 0.13)
    yf = y1 * 0.62 + 2.0
    acht(x, z, 'okno', lambda: ki.fenster('S', x, yf + 0.15, r * 0.3, max(1.0, y1 - yf - 0.85), z + r, 'kr_weiss', 'kr_glas', r * 0.07), sicht)
    fenster_klick(x, z, r, r * 0.22, yf + 0.1, y1 - 0.5, sicht)
    with ding('baraban', frei=True):
        ki.trommel('kr_ziegel', x, y1 + r * 0.95, z, tr, th, 8, 'kr_glas', 'kr_weiss', 20)
    y = y1 + r * 0.95 + th
    with ding('kupol', frei=True):
        bunt(*dach[:4], x, y, z, kr, kh, *dach[4:])
    with ding('krest', frei=True):
        ki.kreuz('kr_gold', x, y + kh * 0.98, z, kr * 0.95)


def kapellen():
    gross = [('drall', 'kh_rot', 'kh_gruen', 14, 0.34), ('zickzack', 'kh_gelb', 'kh_gruen', 10), ('drall', 'kh_blau', 'kh_weiss', 16, -0.36), ('zapfen', 'kh_gruen', 'kh_gelb', 14)]
    klein = [('rippen', 'kh_gelb', 'kh_rot', 12), ('zapfen', 'kh_rot', 'kh_weiss', 12), ('drall', 'kh_gruen', 'kh_gelb', 12, 0.3), ('zickzack', 'kh_blau', 'kh_weiss', 8)]
    for i in range(4):
        a, b = i * math.pi / 2, (i + 0.5) * math.pi / 2
        kapelle(X + math.sin(a) * 7.9, Z + math.cos(a) * 7.9, 2.75, 15.0, 1.6, 2.6, 2.65, 5.5, gross[i])
        kapelle(X + math.sin(b) * 8.7, Z + math.cos(b) * 8.7, 1.95, 10.8, 1.1, 1.9, 1.9, 4.0, klein[i])
    # Kapelle des heiligen Wassili (1588): niedrig, vorn links (Nordosten)
    x, z = X - 11.2, Z + 11.0
    with ding('pridel'):
        kiste('kr_ziegel', x - 2.4, 0, z - 2.4, x + 2.4, 4.4, z + 2.4, r=0)
    with ding('pridel', frei=True):
        kiste('kr_weiss', x - 2.6, 4.2, z - 2.6, x + 2.6, 4.6, z + 2.6, r=0.06, seg=2)
        for wand, eb, m in (('S', z + 2.4, x), ('W', x - 2.4, z)):
            for d in (-1.5, 0, 1.5):
                ki.zakomara('kr_ziegel', wand, m + d, 4.6, 0.62, eb, 0.3, 'kr_weiss', kiel=0.3, n=8)
            ki.fenster(wand, m, 1.4, 0.7, 1.9, eb, 'kr_weiss')
        dreh('kr_dach', [(3.2, 0), (0.9, 1.5)], x, 4.7, z, 8, scharf=20)
    with ding('baraban', frei=True):
        ki.trommel('kr_ziegel', x, 6.0, z, 0.85, 1.6, 8, 'kr_glas', 'kr_weiss', 16)
    with ding('kupol', frei=True):
        bunt('zapfen', 'kh_gruen', 'kh_rot', 12, x, 7.6, z, 1.5, 3.2)
    with ding('krest', frei=True):
        ki.kreuz('kr_gold', x, 10.75, z, 1.4)


def mitte():
    r = 4.15; u = r * R8; y1 = 19.0
    with ding('khram', frei=True):
        achteck('kr_ziegel', u, y1 - 5, X, 5, Z); dreh('kr_ziegel', [(u * 0.94, 0), (3.35, 3.6)], X, y1, Z, 8, scharf=20)
        for y, d in ((14.2, 0.15), (y1 - 0.4, 0.28), (y1 + 3.5, -1.0)):
            achteck('kr_weiss', u + d, 0.34, X, y, Z)
    acht(X, Z, 'okno', lambda: ki.fenster('S', X, 15.0, 1.0, 2.9, Z + r, 'kr_weiss', 'kr_glas', 0.22))
    fenster_klick(X, Z, r, 0.75, 14.9, 18.3)
    for n, (yy, ab, rr, gr) in enumerate(((y1, 0, 1.45, 'kr_ziegel'), (y1 + 1.45, 0.45, 1.15, 'kr_dach'), (y1 + 2.6, 0.75, 0.95, 'kr_ziegel'))):
        with ding('kokoshnik', frei=True):
            for i in range(8):
                with gruppe((X, 0, Z), i * 45 + (22.5 if n % 2 == 0 else 0)):
                    ki.platte(gr, 'S', ki.bogenlinie(X, yy, rr - 0.2, 8, rr * 0.35), Z + r - ab, -0.4, 0.02); ki.ring('kr_weiss', 'S', X, yy, rr, rr * 0.2, Z + r - ab, -0.1, 0.2, 8, rr * 0.38)
    with ding('shatyor', frei=True):
        dreh('kh_zelt', [(3.2, 0), (0.75, 11.4)], X, y1 + 3.7, Z, 8, scharf=20)
        for i in range(8):
            a = i * math.pi / 4; rohr('kh_gruen', [(X + math.sin(a) * 3.22, y1 + 3.7, Z + math.cos(a) * 3.22), (X + math.sin(a) * 0.77, y1 + 15.1, Z + math.cos(a) * 0.77)], 0.09, seg=6)
        for i in range(8):                                            # Rauten aus glasierten Kacheln
            with gruppe((X, 0, Z), 22.5 + i * 45):
                for k in range(4):
                    t = (k * 2.4 + 1.5) / 11.4; q = (3.2 + (0.75 - 3.2) * t) / R8; g = 0.62 * (1 - t * 0.55)
                    bm = bmesh.new(); nn = 0.05
                    v = [bm.verts.new((X + a, y1 + 3.7 + t * 11.4 + b, Z + q - b * 0.199 + nn)) for a, b in ((-g * 0.7, 0), (0, -g), (g * 0.7, 0), (0, g))]
                    bm.faces.new(v); bm.normal_update(); fertig(bm, 'kh_weiss' if k % 2 else 'kh_gruen')
    with ding('baraban', frei=True):
        ki.trommel('kr_weiss', X, y1 + 15, Z, 0.72, 1.7, 8, 'kr_glas', 'kr_stein', 18)
    with ding('glavka', frei=True):
        ki.zwiebel('kr_gold', X, y1 + 16.7, Z, 1.45, seg=22, kreuz_mat=None)
    with ding('krest', frei=True):
        ki.kreuz('kr_gold', X, y1 + 16.7 + 3.25, Z, 1.9)


def glocken():
    x, z = X - 13.2, Z - 8.5
    with ding('kolokolnya'):
        kiste('kr_ziegel', x - 2, 0, z - 2, x + 2, 8.6, z + 2, r=0)
    with ding('kolokolnya', frei=True):
        kiste('kr_weiss', x - 2.2, 8.3, z - 2.2, x + 2.2, 8.8, z + 2.2, r=0.06, seg=2)
        for i in range(8):
            a = i * math.pi / 4; zylinder('kr_weiss', 0.24, 2.6, x + math.sin(a) * 1.8, 8.8, z + math.cos(a) * 1.8, 8)
        achteck('kr_weiss', 2.15, 0.5, x, 11.3, z); dreh('kr_dach', [(2.2, 0), (0.3, 5.2)], x, 11.8, z, 8, scharf=20)
        for wand, eb, m in (('W', x - 2, z), ('S', z + 2, x)):
            ki.fenster(wand, m, 5.0, 1.0, 2.4, eb, 'kr_weiss')
    with ding('kolokola', frei=True):
        for i in range(4):
            a = (i + 0.5) * math.pi / 2; dreh('kr_bronze', [(0.5, 0), (0.39, 0.2), (0.3, 0.6), (0.14, 0.8), (0.02, 0.82)], x + math.sin(a) * 1.1, 10.0, z + math.cos(a) * 1.1, 12)
    with ding('glavka', frei=True):
        ki.zwiebel('kr_gold', x, 16.8, z, 0.55, seg=14, kreuz_mat=None)
    with ding('krest', frei=True):
        ki.kreuz('kr_gold', x, 18.0, z, 0.95)


def vorbau(x, z):
    """Überdachter Treppenvorbau: bauchige Säulen, Kokoschniki, kleines Zelt."""
    with ding('kryltso'):
        kiste('kr_stein', x - 1.8, 0, z - 1.8, x + 1.8, 0.9, z + 1.8, r=0.03)
        for i in range(4):
            kiste('kr_stein', x - 1.4, 0, z + 1.8 + i * 0.32, x + 1.4, 0.72 - i * 0.18, z + 2.12 + i * 0.32, r=0.01)
    with ding('kryltso', frei=True):
        for p in (-1, 1):
            for q in (-1, 1):
                dreh('kr_weiss', [(0.3, 0), (0.3, 0.2), (0.18, 0.3), (0.38, 1.0), (0.18, 1.7), (0.32, 1.85), (0.32, 2.1)], x + p * 1.4, 0.9, z + q * 1.4, 12)
        kiste('kr_ziegel', x - 1.8, 3.0, z - 1.8, x + 1.8, 3.7, z + 1.8, r=0.02); kiste('kr_weiss', x - 1.95, 3.65, z - 1.95, x + 1.95, 3.9, z + 1.95, r=0.05)
        for i in range(4):
            with gruppe((x, 0, z), i * 90):
                ki.zakomara('kh_blau', 'S', x, 3.9, 0.95, z + 1.75, 0.3, 'kr_weiss', kiel=0.35, n=8)
        dreh('kh_zelt', [(1.75 * 1.41, 0), (0.08, 4.0)], x, 3.95, z, 4, scharf=20) if False else None
        with gruppe((x, 0, z), 45):
            dreh('kh_zelt', [(2.4, 0), (0.08, 4.0)], x, 3.95, z, 4, scharf=20)
        ki.kreuz('kr_gold', x, 7.9, z, 0.8)


def mann(x, y, z, ry, stehend):
    """Bronzefigur im antiken Gewand (Minin steht und weist zum Kreml, Poscharski sitzt)."""
    m = 'kr_bronze'
    with gruppe((x, 0, z), ry):
        if stehend:
            dreh(m, [(0.34, 0), (0.3, 0.5), (0.3, 1.1), (0.36, 1.45), (0.2, 1.72), (0.1, 1.8)], x, y, z, 14)
            rohr(m, [(x + 0.28, y + 1.55, z), (x + 0.75, y + 2.0, z + 0.2), (x + 1.2, y + 2.35, z + 0.25)], 0.085); rohr(m, [(x - 0.28, y + 1.55, z), (x - 0.5, y + 1.1, z + 0.25), (x - 0.25, y + 0.85, z + 0.5)], 0.085)
            k = y + 1.98
        else:
            kiste(m, x - 0.45, y, z - 0.45, x + 0.45, y + 0.6, z + 0.35, r=0.03); dreh(m, [(0.36, 0), (0.3, 0.3), (0.34, 0.65), (0.2, 0.9), (0.1, 0.98)], x, y + 0.6, z - 0.05, 14)
            for s in (-0.17, 0.17):
                rohr(m, [(x + s, y + 0.68, z), (x + s, y + 0.66, z + 0.55), (x + s, y, z + 0.6)], 0.12, rund=0.1)
            rohr(m, [(x + 0.28, y + 1.35, z), (x + 0.5, y + 1.0, z + 0.3), (x + 0.45, y + 0.9, z + 0.6)], 0.085); zylinder(m, 0.42, 0.05, x - 0.62, y + 0.45, z + 0.3, 18)
            k = y + 1.76
        kugel(m, 0.17, x, k, z, 1.15, seg=14, ringe=10); kugel(m, 0.1, x, k - 0.14, z + 0.1, 1.2, seg=8)


def denkmal():
    x, z = 34.5, -13.8
    with ding('postament'):
        kiste('kr_granit', x - 1.9, 0, z - 1.2, x + 1.9, 0.35, z + 1.2, r=0.02); kiste('kr_granit', x - 1.55, 0.35, z - 0.9, x + 1.55, 2.0, z + 0.9, r=0.03); kiste('kr_granit', x - 1.7, 2.0, z - 1.05, x + 1.7, 2.2, z + 1.05, r=0.03)
    with ding('nadpis', frei=True):
        bild('inschrift', (x - 1.35, 0.85, z + 0.915), (x + 1.35, 0.85, z + 0.915), (x + 1.35, 1.5, z + 0.915), (x - 1.35, 1.5, z + 0.915))
    with ding('pamyatnik', frei=True):
        mann(x - 0.45, 2.2, z - 0.1, 0, True); mann(x + 0.75, 2.2, z + 0.1, -12, False)


def lobnoye():
    x, z = 13.0, -8.2
    with ding('lobnoye', kasten=False):
        dreh('kr_stein', [(2.7, 0), (2.7, 0.35), (2.5, 0.35), (2.5, 1.25), (2.6, 1.3), (2.6, 1.45), (2.2, 1.45), (2.2, 0.5)], x, 0, z, 28, offen=True)
        zylinder('kr_stein', 2.3, 0.5, x, 0, z, 28)
    with ding('lobnoye'):                                        # Stufen für sich, sonst verdeckt der Quader das Gitter
        for i in range(3):
            kiste('kr_stein', x - 0.8, 0, z + 2.5 + i * 0.3, x + 0.8, 0.36 - i * 0.12, z + 2.85 + i * 0.3, r=0.01)
    for a, b in ((2.7, 1.1), (1.95, 1.95), (1.1, 2.62)):              # rund: drei Quader statt eines eckigen
        zone('lobnoye', x - a, 0, z - b, x + a, 1.45, z + b, stueck=True)
    zone('reshotka', x - 0.8, 0.4, z + 2.5, x + 0.8, 1.45, z + 2.76, stueck=True)
    with ding('reshotka', frei=True):
        for s in (-0.75, 0.75):
            zylinder('kr_eisen', 0.03, 1.3, x + s, 0.3, z + 2.62, 8)
        for i in range(7):
            zylinder('kr_eisen', 0.014, 1.0, x - 0.6 + i * 0.2, 0.42, z + 2.62, 6, fase=0)
        for y in (0.45, 1.4):
            rohr('kr_eisen', [(x - 0.75, y, z + 2.62), (x + 0.75, y, z + 2.62)], 0.02, seg=6)


def kremlseite():
    """Rechts (Westen) die Kremlmauer und der Erlöserturm."""
    e = 54.5
    with ding('stena', frei=True):
        kiste('kr_ziegel', e, 0, -66, e + 1.4, 7, 28, r=0)
    with ding('zubtsy', frei=True):
        a = -65.0
        while a < 26:
            ki.platte('kr_ziegel', 'W', [(a, 7), (a + 1.3, 7), (a + 1.3, 8.9), (a + 0.65, 8.35), (a, 8.9)], e, -0.6, 0.0); a += 2.2
    x, z = 59, -12
    with ding('bashnya', frei=True):
        kiste('kr_ziegel', x - 5, 0, z - 5, x + 5, 17, z + 5, r=0); kiste('kr_weiss', x - 5.25, 16.4, z - 5.25, x + 5.25, 17.3, z + 5.25, r=0.1); kiste('kr_ziegel', x - 3.4, 17, z - 3.4, x + 3.4, 25.5, z + 3.4, r=0)
        kiste('kr_weiss', x - 3.6, 25, z - 3.6, x + 3.6, 25.8, z + 3.6, r=0.1); dreh('kr_dach', [(3.1, 0), (0.25, 10)], x, 29, z, 8, scharf=20)
        for i in range(5):
            ki.zakomara('kr_ziegel', 'W', z - 4 + i * 2, 17.3, 0.92, x - 5, 0.3, 'kr_weiss', kiel=0.4, n=8)
        for i in range(8):
            a = i * math.pi / 4; zylinder('kr_weiss', 0.3, 3.3, x + math.sin(a) * 2.6, 25.7, z + math.cos(a) * 2.6, 8)
        zylinder('kr_ziegel', 1.7, 3.3, x, 25.7, z, 8); ki.portal('W', z, 3.2, 6.5, x - 5, 3, 'kr_weiss')
    with ding('kuranty', frei=True):
        from mathutils import Matrix
        from werkstatt import P
        lage = Matrix.Translation(P(x - 3.42, 21.3, z)) @ Matrix.Rotation(math.radians(-90), 4, 'Y') @ Matrix.Rotation(math.radians(-90), 4, 'Z')
        for o in (zylinder('kr_eisen', 2.5, 0.15, 0, 0, 0, 32), dreh('kr_gold', [(2.3, 0.16), (2.3, 0.2), (2.55, 0.2), (2.55, 0.1)], 0, 0, 0, 32, offen=True), *[kiste('kr_gold', 1.8 * math.sin(i * math.pi / 6) - 0.1, 0.15, 1.8 * math.cos(i * math.pi / 6) - 0.1, 1.8 * math.sin(i * math.pi / 6) + 0.1, 0.2, 1.8 * math.cos(i * math.pi / 6) + 0.1, r=0) for i in range(12)],
                  kiste('kr_gold', -0.07, 0.2, -1.8, 0.07, 0.24, 0.1, r=0), kiste('kr_gold', -0.1, 0.2, -0.08, 1.2, 0.24, 0.08, r=0)):
            o.matrix_world = lage @ o.matrix_world
    with ding('zvezda', frei=True):
        ki.platte('kr_rubin', 'W', [(z + (1.7 if i % 2 == 0 else 0.7) * math.sin(i * math.pi / 5), 40.6 + (1.7 if i % 2 == 0 else 0.7) * math.cos(i * math.pi / 5)) for i in range(10)], x, -0.13, 0.13)


def baum(x, z, h):
    with ding('derevo'):
        rohr('h_rinde', [(x, 0, z), (x + 0.05, h * 0.35, z), (x, h * 0.6, z)], h * 0.03)
    with ding('derevo', frei=True):
        for i, (dx, dy, dz, r) in enumerate(((0, 0.62, 0, 0.27), (0.17, 0.52, 0.08, 0.2), (-0.16, 0.55, 0.06, 0.21), (0.03, 0.55, -0.17, 0.2), (0.02, 0.8, 0.02, 0.19))):
            kugel('h_blatt_dunkel' if i % 2 else 'h_blatt', r * h, x + dx * h, dy * h, z + dz * h, 0.92, seg=12, ringe=8)


def kleines():
    for x, z, h in ((1.5, -20, 7), (0.5, -30, 8), (2, -41, 6.5), (50.8, -28, 6.5), (51, -38, 7)):
        baum(x, z, h)
    for x, z in ((8.0, -13.8), (43.5, -7.0), (17.4, -2.0)):
        with ding('fonar'):
            dreh('kr_eisen', [(0.22, 0), (0.2, 0.25), (0.08, 0.5), (0.055, 3.2), (0.12, 3.3)], x, 0, z, 12); rohr('kr_eisen', [(x - 0.55, 3.25, z), (x + 0.55, 3.25, z)], 0.035)
        with ding('fonar', frei=True):
            for s in (-0.55, 0, 0.55):
                kugel('h_schirm', 0.17, x + s, 3.5 + (0.25 if s == 0 else 0), z, seg=12)
    with ding('tablichka'):
        kiste('kr_granit', 21.6, 0, -16.9, 23.2, 1.55, -16.75, r=0.02); bild('tafel', (21.7, 0.5, -16.74), (23.1, 0.5, -16.74), (23.1, 1.4, -16.74), (21.7, 1.4, -16.74))
    x, z = 45.2, -17.6                                              # Kasse
    with ding('kassa'):
        kiste('h_holz', x - 1.3, 0, z - 1, x + 1.3, 1.0, z + 1, r=0.02); kiste('h_holz', x - 1.3, 1.0, z - 1, x + 1.3, 2.5, z - 0.9, r=0.01)
    with ding('kassa', frei=True):
        for s in (-1, 1):
            kiste('h_holz', x + s * 1.24 - 0.06, 1.0, z - 0.9, x + s * 1.24 + 0.06, 2.5, z + 1, r=0.01)
        kiste('kr_glas', x - 1.18, 1.0, z + 0.86, x + 1.18, 2.1, z + 0.9, r=0); kiste('h_holz', x - 1.18, 2.1, z + 0.84, x + 1.18, 2.5, z + 0.96, r=0.01); kiste('kr_dach', x - 1.6, 2.5, z - 1.25, x + 1.6, 2.68, z + 1.3, r=0.05)
        bild('kassa', (x - 0.8, 2.14, z + 0.97), (x + 0.8, 2.14, z + 0.97), (x + 0.8, 2.47, z + 0.97), (x - 0.8, 2.47, z + 0.97))
    with ding('raspisanie', frei=True):
        bild('preise', (x - 1.05, 0.22, z + 1.01), (x - 0.5, 0.22, z + 1.01), (x - 0.5, 0.92, z + 1.01), (x - 1.05, 0.92, z + 1.01))
    for x, z in ((20.0, -13.6), (29.4, -15.4)):
        with ding('skameyka'):
            for i in range(4):
                kiste('h_brett', x - 1, 0.44, z - 0.24 + i * 0.13, x + 1, 0.48, z - 0.14 + i * 0.13, r=0.008)
            for i in range(3):
                kiste('h_brett', x - 1, 0.58 + i * 0.13, z - 0.32, x + 1, 0.68 + i * 0.13, z - 0.28, r=0.008)
            for s in (-0.8, 0.8):
                kiste('kr_eisen', x + s - 0.03, 0, z - 0.32, x + s + 0.03, 0.44, z + 0.26, r=0.01); kiste('kr_eisen', x + s - 0.03, 0.44, z - 0.36, x + s + 0.03, 0.95, z - 0.32, r=0.01)
    for i, (x, z) in enumerate(((23.0, -9.5), (23.7, -10.1), (24.3, -9.2), (30.5, -8.4))):
        with ding('golub', frei=True):
            with gruppe((x, 0, z), i * 77):
                kugel('h_grau', 0.085, x, 0.13, z, 0.85, seg=10); kugel('h_grau', 0.045, x, 0.235, z + 0.08, seg=8); rohr('h_grau', [(x, 0.13, z - 0.05), (x, 0.1, z - 0.2)], 0.035, seg=6); rohr('h_ton', [(x, 0.23, z + 0.11), (x, 0.22, z + 0.15)], 0.01, seg=5)
                for s in (-0.03, 0.03):
                    rohr('h_ton', [(x + s, 0, z), (x + s, 0.07, z)], 0.007, seg=5)
