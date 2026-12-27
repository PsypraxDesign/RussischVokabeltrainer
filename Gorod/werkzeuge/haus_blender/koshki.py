"""Katzenkeller der Eremitage (Modul koshki), 8,0 × 6,0 m, Ziegelgewölbe: Futterküche im Nordwesten, Rohre an der Nordwand,
Krankenecke im Nordosten, Napfregal im Westen, Körbe, Leiter und Schrank im Osten. Neun Katzen; ihr Fell und Gesicht liegen als
Bild auf dem Körper (malen/koshki.js), so gibt es keine Flächen übereinander."""
import math
import random

import bmesh
from mathutils import Vector

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, gruppe, kiste, kugel, material, rohr, schlauch, zylinder

AUGEN = [(0.4, -5.3, 7.6, -0.3), (3.6, -5.75, 6.1, -5.55)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.07, 0.07, 0.08)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
B, T, H = 8.0, 6.0, 2.95
KAEMPFER = 2.3                                   # hier setzt das Gewölbe an
BOEGEN = ((0.0, 5.6), (5.6, 8.0))
RND = random.Random(5)


# ------------------------------------------------------------------ Netze mit eigener Bildlage
def _netz(feld, ringe, uvs, rechteck, enden=True):
    """ringe: Listen von Punkten, uvs: passende (u, v) 0…1 (eine Spalte mehr als Punkte, für die Naht)."""
    bm = bmesh.new()
    lage = bm.loops.layers.uv.new('bild')
    R = [[bm.verts.new(p) for p in r] for r in ringe]
    u0, v0, u1, v1 = rechteck

    def uv(a):
        return kit._wk.uv(feld, u0 + (u1 - u0) * a[0], v0 + (v1 - v0) * a[1])
    n = len(R[0])
    for a, b, ua, ub in zip(R, R[1:], uvs, uvs[1:]):
        for i in range(n):
            j = (i + 1) % n
            f = bm.faces.new((a[i], a[j], b[j], b[i]))
            for l, q in zip(f.loops, (ua[i], ua[i + 1], ub[i + 1], ub[i])):
                l[lage].uv = uv(q)
    if enden:
        for r, us, um in ((R[0], uvs[0], True), (R[-1], uvs[-1], False)):
            f = bm.faces.new(list(reversed(r)) if um else r)
            for l in f.loops:
                l[lage].uv = uv(us[r.index(l.vert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return w.fertig(bm, 'w_bilder', uv='fertig', scharf=75)


def fellschlauch(feld, punkte, seg=18, rechteck=(0, 0, 1, 1), fein=2, oben=(0, 1, 0)):
    """Weicher Körper durch [(x, y, z, rx, ry) …] vom Hinterteil zur Brust; die Mitte des Bildfelds liegt oben auf dem Rücken."""
    P = [Vector(p[:3]) for p in punkte]
    R = [Vector((p[3], p[4], 0)) for p in punkte]
    pts, rad = [], []
    for i in range(len(P) - 1):                                                  # Catmull-Rom: rund statt geknickt
        a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for k in range(fein):
            t = k / fein
            pts.append(0.5 * (2 * b + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t * t * t))
            rad.append(R[i].lerp(R[i + 1], t))
    pts.append(P[-1]); rad.append(R[-1])
    for q, f in ((0, 0.35), (-1, 0.35)):                                         # Enden abrunden
        t = (pts[q] - pts[1 if q == 0 else -2]).normalized()
        p, r = pts[q] + t * min(rad[q].x, rad[q].y) * 0.45, rad[q] * f
        if q == 0:
            pts.insert(0, p); rad.insert(0, r)
        else:
            pts.append(p); rad.append(r)
    lang = [0.0]
    for a, b in zip(pts, pts[1:]):
        lang.append(lang[-1] + (b - a).length)
    ringe, uvs = [], []
    n = Vector(oben)
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        n2 = n - t * n.dot(t)
        if n2.length < 0.2:
            n2 = Vector((0, 0, -1)) - t * Vector((0, 0, -1)).dot(t)
        n = n2.normalized()
        b = n.cross(t)
        ringe.append([p + n * math.cos(2 * math.pi * (k / seg - 0.5)) * rad[i].y + b * math.sin(2 * math.pi * (k / seg - 0.5)) * rad[i].x for k in range(seg)])
        uvs.append([(k / seg, lang[i] / lang[-1]) for k in range(seg + 1)])
    return _netz(feld, ringe, uvs, rechteck)


def fellball(feld, x, y, z, rx, ry, rz, rechteck=(0, 0, 1, 1), seg=14, ringe=9):
    R, U = [], []
    for j in range(ringe + 1):
        a = math.pi * j / ringe
        s, c = max(math.sin(a), 0.02), -math.cos(a)
        R.append([(x + rx * s * math.sin(2 * math.pi * (i / seg - 0.5)), y + ry * c, z + rz * s * math.cos(2 * math.pi * (i / seg - 0.5))) for i in range(seg)])
        U.append([(i / seg, j / ringe) for i in range(seg + 1)])
    return _netz(feld, R, U, rechteck)


def kopf(k, x, y, z, r, neig=0.0, dreh_y=0.0, breit=1.12, lang=False):
    """Kopf mit Schnauze, Gesicht aus dem Bild, Ohren, Schnurrhaaren. neig>0: Blick nach unten."""
    seg, rn = 32, 20
    cn, sn, cd, sd = math.cos(neig), math.sin(neig), math.cos(dreh_y), math.sin(dreh_y)

    def lage(px, py, pz):
        py, pz = py * cn - pz * sn, py * sn + pz * cn
        px, pz = px * cd + pz * sd, -px * sd + pz * cd
        return (x + px, y + py, z + pz)

    R, U = [], []
    for j in range(rn + 1):
        el = math.pi * (j / rn - 0.5)
        ring = []
        for i in range(seg):
            az = 2 * math.pi * (i / seg - 0.5)
            dx, dy, dz = math.cos(el) * math.sin(az), math.sin(el), math.cos(el) * math.cos(az)
            if abs(dy) > 0.999:
                dx, dz = math.sin(az) * 0.02, math.cos(az) * 0.02
            schnute = 1 + 0.16 * math.exp(-((az / 0.42) ** 2 + ((el + 0.28) / 0.26) ** 2))
            backe = 1 + (0.14 if lang else 0.06) * math.exp(-(((abs(az) - 1.25) / 0.45) ** 2 + ((el + 0.3) / 0.35) ** 2))
            ring.append(lage(dx * r * breit * schnute * backe, dy * r * 0.94 * schnute, dz * r * schnute))
        R.append(ring)
        U.append([(i / seg, j / rn) for i in range(seg + 1)])
    _netz(k + '_kopf', R, U, (0, 0, 1, 1), enden=False)
    for s in (-1, 1):                                                            # Ohren: außen Fell, innen rosa
        unten = [lage(s * r * a, r * b, r * c) for a, b, c in ((0.96, 0.44, 0.1), (0.62, 0.62, 0.36), (0.22, 0.86, 0.16), (0.6, 0.66, -0.2))]
        spitze = lage(s * r * 0.84, r * 1.46, r * 0.02)
        patch = (0.11, 0.02, 0.16, 0.1) if s < 0 else (0.21, 0.02, 0.26, 0.1)
        mitte = Vector(lage(s * r * 0.6, r * 0.9, r * 0.05))
        dreiecke = [((unten[a], unten[b], spitze), patch) for a, b in ((0, 3), (3, 2), (2, 1), (1, 0))]
        vorn = [Vector(q) for q in (unten[2], unten[1], unten[0], spitze)]              # Innenohr: kleiner, knapp davor
        schwer = (vorn[0] + vorn[2] + vorn[3]) / 3
        raus = Vector(lage(0, 0, 0.0035)) - Vector(lage(0, 0, 0))
        innen = [schwer + (q - schwer) * 0.66 + raus + (vorn[1] - schwer) * 0.9 for q in (vorn[0], vorn[2], vorn[3])]
        dreiecke.append((tuple(innen), (0.01, 0.02, 0.07, 0.11)))
        for ecken, (u0, v0, u1, v1) in dreiecke:
            bm = bmesh.new(); uvl = bm.loops.layers.uv.new('bild')
            f = bm.faces.new([bm.verts.new(p) for p in ecken])
            f.normal_update()
            if f.normal.dot(f.calc_center_median() - mitte) < 0:
                f.normal_flip()
            for l, (u, v) in zip(f.loops, ((u0, v0), (u1, v0), ((u0 + u1) / 2, v1))):
                l[uvl].uv = kit._wk.uv(k + '_kopf', u, v)
            w.fertig(bm, 'w_bilder', uv='fertig', scharf=30)
        hell = 'dunkel' if k in ('snezhok', 'murka', 'pushok', 'sonya') else 'h_creme'
        for i, (a, b) in enumerate(((0.02, -0.26), (-0.1, -0.34), (-0.2, -0.42))):
            rohr(hell, [lage(s * r * 0.34, r * (b + 0.04), r * 1.02), lage(s * r * 1.05, r * (a - 0.12), r * 0.92), lage(s * r * 1.5, r * (a - 0.2), r * 0.62)], 0.0011, seg=3)


def pfote(k, x, y, z, r=0.03, lang=1.35):
    fellball(k + '_koerper', x, y, z, r, r * 0.75, r * lang, rechteck=(0.01, 0.01, 0.09, 0.07), seg=12, ringe=7)


def schwanz(k, punkte, r=0.028):
    n = len(punkte)
    fellschlauch(k + '_schwanz', [(*p, r * (1.1 - 0.35 * i / n), r * (1.1 - 0.35 * i / n)) for i, p in enumerate(punkte)], seg=10, fein=3)


# ------------------------------------------------------------------ Haltungen (schauen bei ry = 0 nach Süden)
def sitzt(k, x, y, z, ry=0, s=1.0, lang=False, blick=0.0):
    d = 1.14 if lang else 1.0
    with gruppe((x, y, z), ry):
        def p(a, b, c):
            return (x + a * s, y + b * s, z + c * s)
        fellschlauch(k + '_koerper', [(*p(0, 0.085, -0.11), 0.075 * s * d, 0.07 * s * d), (*p(0, 0.11, -0.07), 0.125 * s * d, 0.105 * s * d), (*p(0, 0.165, -0.005), 0.105 * s * d, 0.1 * s * d),
                                      (*p(0, 0.235, 0.035), 0.082 * s * d, 0.082 * s * d), (*p(0, 0.3, 0.065), 0.058 * s * d, 0.058 * s * d)])
        for q in (-1, 1):
            fellschlauch(k + '_bein', [(*p(q * 0.048, 0.205, 0.072), 0.032 * s, 0.032 * s), (*p(q * 0.047, 0.1, 0.095), 0.028 * s, 0.028 * s), (*p(q * 0.047, 0.028, 0.102), 0.026 * s, 0.026 * s)][::-1], seg=12)
            pfote(k, *p(q * 0.048, 0.022, 0.125), r=0.03 * s)
            fellschlauch(k + '_koerper', [(*p(q * 0.095, 0.095, -0.075), 0.045 * s, 0.075 * s), (*p(q * 0.11, 0.08, -0.01), 0.04 * s, 0.06 * s), (*p(q * 0.105, 0.045, 0.045), 0.026 * s, 0.03 * s)], seg=12, fein=3)
            pfote(k, *p(q * 0.108, 0.022, 0.062), r=0.028 * s, lang=1.6)
        schwanz(k, [p(0, 0.05, -0.17), p(0.13, 0.032, -0.15), p(0.185, 0.03, -0.02), p(0.14, 0.03, 0.1), p(0.045, 0.032, 0.14)], r=0.028 * s * (1.5 if lang else 1))
        kopf(k, *p(0, 0.385, 0.092), 0.088 * s * d, neig=blick, lang=lang)


def liegt(k, x, y, z, ry=0, s=1.0, lang=False, dreh_kopf=0.0):
    """Brot-Haltung; ry = 0: Kopf nach Süden."""
    d = 1.16 if lang else 1.0
    with gruppe((x, y, z), ry):
        def p(a, b, c):
            return (x + a * s, y + b * s, z + c * s)
        fellschlauch(k + '_koerper', [(*p(0, 0.075, -0.17), 0.062 * s * d, 0.06 * s * d), (*p(0, 0.093, -0.11), 0.112 * s * d, 0.09 * s * d), (*p(0, 0.096, 0.0), 0.108 * s * d, 0.094 * s * d),
                                      (*p(0, 0.105, 0.08), 0.088 * s * d, 0.086 * s * d), (*p(0, 0.14, 0.13), 0.06 * s * d, 0.062 * s * d)])
        for q in (-1, 1):
            fellschlauch(k + '_bein', [(*p(q * 0.05, 0.04, 0.085), 0.032 * s, 0.03 * s), (*p(q * 0.047, 0.028, 0.17), 0.028 * s, 0.026 * s), (*p(q * 0.045, 0.026, 0.215), 0.025 * s, 0.022 * s)], seg=12)
            pfote(k, *p(q * 0.045, 0.022, 0.235), r=0.028 * s)
        schwanz(k, [p(0, 0.05, -0.21), p(0.13, 0.03, -0.17), p(0.15, 0.028, -0.03), p(0.12, 0.028, 0.09)], r=0.028 * s * (1.5 if lang else 1))
        kopf(k, *p(0, 0.205, 0.165), 0.087 * s * d, dreh_y=dreh_kopf, lang=lang)


def schlaeft(k, x, y, z, ry=0, s=1.0):
    """Eingerollt, Kopf auf den Pfoten, Augen zu."""
    with gruppe((x, y, z), ry):
        def p(a, b, c):
            return (x + a * s, y + b * s, z + c * s)

        def kreis(grad, r=0.105):
            a = math.radians(grad)
            return r * math.sin(a), r * math.cos(a)
        pkt = []
        for grad, rr, hoch in ((55, 0.045, 0.05), (105, 0.075, 0.072), (170, 0.085, 0.082), (235, 0.08, 0.078), (295, 0.065, 0.066), (325, 0.048, 0.06)):
            a, c = kreis(grad)
            pkt.append((*p(a, hoch, c), rr * s, rr * 0.92 * s))
        fellschlauch(k + '_koerper', pkt, fein=4)
        a, c = kreis(358, 0.11)
        kopf(k, *p(a, 0.115, c + 0.02), 0.082 * s, neig=-0.34, dreh_y=0.2)
        for q in (-0.035, 0.035):
            pfote(k, *p(q + 0.015, 0.022, 0.19), r=0.024 * s)
        schwanz(k, [p(*((b := kreis(g, 0.19))[0], 0.035, b[1])) for g in (110, 70, 35, 5, -20)], r=0.026 * s)


def frisst(k, x, y, z, ry=0, s=1.0):
    """Steht, Kopf unten am Napf (Napf bei z + 0.27·s)."""
    with gruppe((x, y, z), ry):
        def p(a, b, c):
            return (x + a * s, y + b * s, z + c * s)
        fellschlauch(k + '_koerper', [(*p(0, 0.205, -0.2), 0.06 * s, 0.065 * s), (*p(0, 0.215, -0.13), 0.1 * s, 0.092 * s), (*p(0, 0.2, -0.02), 0.092 * s, 0.085 * s),
                                      (*p(0, 0.19, 0.07), 0.088 * s, 0.088 * s), (*p(0, 0.165, 0.13), 0.055 * s, 0.058 * s)])
        for q in (-1, 1):
            for zz, oben_y in ((-0.135, 0.19), (0.075, 0.17)):
                fellschlauch(k + '_bein', [(*p(q * 0.056, 0.025, zz + 0.012), 0.026 * s, 0.026 * s), (*p(q * 0.055, 0.09, zz - 0.004), 0.029 * s, 0.03 * s), (*p(q * 0.05, oben_y, zz), 0.042 * s, 0.045 * s)], seg=12)
                pfote(k, *p(q * 0.056, 0.022, zz + 0.03), r=0.029 * s)
        schwanz(k, [p(0, 0.23, -0.24), p(0, 0.32, -0.31), p(0.02, 0.44, -0.31), p(0.05, 0.52, -0.26)], r=0.026 * s)
        kopf(k, *p(0, 0.155, 0.215), 0.082 * s, neig=0.55)


# ------------------------------------------------------------------ Einrichtung
def bild_s(feld, x1, x2, y1, y2, z):
    bild(feld, (x1, y1, z), (x2, y1, z), (x2, y2, z), (x1, y2, z))


def bild_w(feld, x, z1, z2, y1, y2):
    """schaut nach Osten (Westwand), z1 < z2."""
    bild(feld, (x, y1, z2), (x, y1, z1), (x, y2, z1), (x, y2, z2))


def bild_o(feld, x, z1, z2, y1, y2):
    """schaut nach Westen (Ostwand)."""
    bild(feld, (x, y1, z1), (x, y1, z2), (x, y2, z2), (x, y2, z1))


def bogen_y(x, x1, x2):
    """Höhe des Gewölbes an der Stelle x im Bogen x1 … x2 (Segmentbogen)."""
    u = (x - x1) / (x2 - x1) * 2 - 1
    return KAEMPFER + (H - 0.02 - KAEMPFER) * math.sqrt(max(0.0, 1 - (u * 0.97) ** 2))


def gewoelbe():
    n = 20
    for x1, x2 in BOEGEN:
        xs = [x1 + (x2 - x1) * (0.5 - 0.5 * math.cos(math.pi * i / n)) for i in range(n + 1)]
        bm = bmesh.new()
        for a, b in zip(xs, xs[1:]):
            q = [(a, bogen_y(a, x1, x2), -T), (b, bogen_y(b, x1, x2), -T), (b, bogen_y(b, x1, x2), 0), (a, bogen_y(a, x1, x2), 0)]
            f = bm.faces.new([bm.verts.new(p) for p in q])
            f.normal_update()
            if f.normal.y > 0:
                f.normal_flip()
            kit.zone('potolok', a, min(bogen_y(a, x1, x2), bogen_y(b, x1, x2)) - 0.02, -T, b, H + 0.1, 0)
        w.fertig(bm, 'h_ziegel', scharf=50)
        for z in (-0.12, -2.0, -4.0, -5.88):                                     # Gurtbögen
            for a, b in zip(xs, xs[1:]):
                rohr('ko_bogen', [(a, bogen_y(a, x1, x2) - 0.015, z), (b, bogen_y(b, x1, x2) - 0.015, z)], 0.055, seg=6)


def pfeiler():
    with ding('kolonna', von=(4.6, -2.0)):
        kiste('h_ziegel', 5.42, 0.0, -3.18, 5.78, 2.24, -2.82, r=0.006)
        kiste('ko_bogen', 5.37, 2.2, -3.23, 5.83, 2.34, -2.77, r=0.02)
        kiste('ko_bogen', 5.39, 0.0, -3.21, 5.81, 0.1, -2.79, r=0.02)
    with ding('kogtetochka', von=(4.6, -2.2), frei=True):                        # Seil um den Pfeiler
        for i in range(30):
            y = 0.15 + i * 0.022
            rohr('h_korb', [(5.405, y, -2.805), (5.795, y, -2.805), (5.795, y, -3.195), (5.405, y, -3.195), (5.405, y, -2.805)], 0.0135, seg=5, rund=0.03)


def rohre():
    with ding('truba', von=(4.4, -4.2), frei=True):                              # warmes Rohr, auf dem Dymka liegt
        rohr('ko_rohr', [(3.45, 0.95, -5.76), (6.0, 0.95, -5.76), (6.0, 0.95, -5.98)], 0.13, seg=14, rund=0.2)
        rohr('ko_rohr', [(3.45, 0.95, -5.76), (3.45, 0.95, -5.98)], 0.13, seg=14)
        for x in (3.9, 5.4):
            zylinder('h_grau', 0.02, 0.82, x, 0, -5.78, 8)
    with ding('truba', von=(4.4, -4.2), frei=True):
        rohr('h_grau', [(0.05, 2.22, -5.9), (7.95, 2.22, -5.9)], 0.055, seg=10)
        rohr('ko_kupfer', [(0.05, 2.06, -5.92), (7.95, 2.06, -5.92)], 0.035, seg=8)
    with ding('ventil', von=(5.0, -4.0), frei=True):
        for x in (6.45,):
            rohr('h_rot', [(x + 0.1 * math.cos(i * math.pi / 8), 2.22 + 0.1 * math.sin(i * math.pi / 8), -5.79) for i in range(17)], 0.014, seg=6)
            for i in range(3):
                a = i * math.pi / 3
                rohr('h_rot', [(x - 0.1 * math.cos(a), 2.22 - 0.1 * math.sin(a), -5.79), (x + 0.1 * math.cos(a), 2.22 + 0.1 * math.sin(a), -5.79)], 0.009, seg=5)
            rohr('h_rot', [(x, 2.22, -5.86), (x, 2.22, -5.78)], 0.025, seg=8)


def napf(x, y, z, m='h_rot', futter=None, r=0.085, wort='miska', von=None):
    with ding(wort, von, frei=True):
        dreh(m, [(r * 0.72, 0), (r, 0.052), (r * 0.86, 0.052), (r * 0.68, 0.016), (0, 0.016)], x, y, z, 16, scharf=50)
    if futter:
        with ding(wort if futter == 'korm' else futter, von, frei=True):
            kugel('ko_futter' if futter == 'korm' else 'h_creme', r * 0.66, x, y + 0.018, z, sy=0.45, seg=12, ringe=7)
            for i in range(9):
                a, q = RND.uniform(0, 6.3), RND.uniform(0, r * 0.5)
                kugel('ko_futter' if futter == 'korm' else 'h_creme', 0.012, x + q * math.cos(a), y + 0.042, z + q * math.sin(a), seg=6, ringe=4)


def kueche():
    with ding('stol', von=(1.5, -4.2)):                                          # Arbeitstisch der Küche
        kiste('h_eiche', 0.1, 0.84, -5.98, 2.62, 0.9, -5.36, r=0.012)
        for x in (0.14, 1.28, 2.52):
            for z in (-5.94, -5.46):
                kiste('h_holz', x, 0, z, x + 0.06, 0.84, z + 0.06, r=0.006)
        kiste('h_brett', 0.14, 0.24, -5.94, 2.58, 0.28, -5.44, r=0.004)
    with ding('plita', von=(0.9, -4.2), frei=True):
        kiste('h_lack', 0.28, 0.902, -5.9, 1.02, 0.97, -5.44, r=0.015)
        for x in (0.48, 0.82):
            zylinder('dunkel', 0.12, 0.012, x, 0.968, -5.67, 18)
        for x in (0.42, 0.56, 0.74, 0.88):
            kugel('dunkel', 0.022, x, 0.936, -5.43, seg=8, ringe=5)
    with ding('kastryulya', von=(0.9, -4.2), frei=True):
        dreh('chrom', [(0.13, 0), (0.14, 0.015), (0.14, 0.19), (0.148, 0.2), (0.128, 0.2), (0.128, 0.12)], 0.48, 0.98, -5.67, 22, offen=True, scharf=50)
        for s in (-1, 1):
            rohr('dunkel', [(0.48 + s * 0.138, 1.13, -5.72), (0.48 + s * 0.19, 1.14, -5.67), (0.48 + s * 0.138, 1.13, -5.62)], 0.009, seg=6, rund=0.03)
    with ding('kasha', von=(0.9, -4.2), frei=True):
        zylinder('ko_kasha', 0.127, 0.06, 0.48, 1.135, -5.67, 22)
        for i in range(14):
            a, q = RND.uniform(0, 6.3), RND.uniform(0, 0.09)
            kugel('ko_kasha', 0.022, 0.48 + q * math.cos(a), 1.198, -5.67 + q * math.sin(a), sy=0.5, seg=7, ringe=4)
    with ding('lozhka', von=(0.9, -4.2), frei=True):
        rohr('h_holz', [(0.56, 1.16, -5.7), (0.72, 1.3, -5.76)], 0.011, seg=6)
    with ding('rakovina', von=(1.7, -4.2), frei=True):
        dreh('chrom', [(0.17, 0), (0.2, 0.055), (0.175, 0.055), (0.14, 0.012), (0, 0.012)], 1.72, 0.902, -5.66, 22, scharf=50)
    with ding('kran', von=(1.7, -4.2), frei=True):
        rohr('chrom', [(1.72, 0.9, -5.91), (1.72, 1.19, -5.91), (1.72, 1.19, -5.72), (1.72, 1.12, -5.7)], 0.016, seg=8, rund=0.06)
        kugel('h_blau', 0.026, 1.8, 0.98, -5.91, seg=8, ringe=5)
    with ding('ryba', von=(2.1, -4.2), frei=True):                               # Teller mit Fisch
        dreh('h_lack', [(0.11, 0), (0.17, 0.018), (0.155, 0.022), (0.1, 0.01), (0, 0.01)], 2.3, 0.902, -5.62, 20, scharf=50)
        for d in (-0.045, 0.045):
            schlauch('ko_fisch', [(2.19, 0.94, -5.62 + d, 0.006), (2.25, 0.942, -5.62 + d, 0.03), (2.34, 0.94, -5.62 + d, 0.024), (2.39, 0.938, -5.62 + d, 0.007), (2.43, 0.94, -5.62 + d, 0.03)], seg=10, flach=0.55)
            kugel('dunkel', 0.006, 2.235, 0.958, -5.605 + d, seg=6, ringe=4)
    for x, m in ((1.22, 'h_rot'), (1.4, 'h_blau')):
        napf(x, 0.902, -5.5, m, von=(1.3, -4.2))
    with ding('polka', von=(1.4, -4.2), frei=True):
        kiste('h_eiche', 0.15, 1.56, -5.999, 2.6, 1.6, -5.66, r=0.006)
        for x in (0.3, 1.36, 2.42):
            kiste('h_holz', x, 1.4, -5.999, x + 0.05, 1.56, -5.86, r=0.004)
    with ding('banki', von=(1.4, -4.2), frei=True):
        for i in range(9):
            x = 0.3 + i * 0.13
            for j in range(2 if i % 3 else 3):
                zylinder('chrom', 0.055, 0.075, x, 1.602 + j * 0.077, -5.82, 14)
                dreh('h_petrol' if i % 2 else 'h_rost', [(0.0565, 0.012), (0.0565, 0.063)], x, 1.602 + j * 0.077, -5.82, 14, offen=True)
    with ding('korm', von=(2.0, -4.2), frei=True):
        for x in (1.58, 1.92, 2.26):
            kiste('h_rost', x, 1.602, -5.93, x + 0.3, 1.99, -5.76, r=0.05, seg=2)
            bild_s('sack', x + 0.045, x + 0.255, 1.63, 1.91, -5.757)
    with ding('korm', von=(0.8, -4.2)):                                          # großer Sack unter dem Tisch
        kiste('h_rost', 0.32, 0.28, -5.9, 0.82, 0.78, -5.56, r=0.09, seg=3)
        bild_s('sack', 0.42, 0.72, 0.33, 0.73, -5.553)
    with ding('vedro', von=(1.7, -4.2)):
        dreh('h_grau', [(0.11, 0), (0.15, 0.27), (0.16, 0.28), (0.138, 0.28), (0.1, 0.02), (0, 0.02)], 1.75, 0.28, -5.68, 18, scharf=50)
    with ding('kholodilnik', von=(3.0, -4.2)):
        kiste('h_lack', 2.72, 0.02, -5.99, 3.32, 1.68, -5.4, r=0.035, seg=2)
        kiste('h_grau', 2.74, 1.14, -5.402, 3.3, 1.155, -5.396, r=0)
        for y1, y2 in ((0.7, 1.05), (1.25, 1.55)):
            rohr('chrom', [(2.8, y1, -5.4), (2.8, y1, -5.36), (2.8, y2, -5.36), (2.8, y2, -5.4)], 0.012, seg=8, rund=0.03)


def krankenecke():
    with ding('stol', von=(6.6, -3.9)):
        kiste('h_weissholz', 6.3, 0.7, -5.62, 7.7, 0.76, -4.95, r=0.012)
        for x in (6.34, 7.6):
            for z in (-5.58, -5.05):
                kiste('h_lack', x, 0, z, x + 0.06, 0.7, z + 0.06, r=0.006)
    with ding('korobka', von=(6.6, -3.9), frei=True):                            # offene Kiste, darin Murka
        for q in ((6.45, -5.52, 7.11, -5.49), (6.45, -5.02, 7.11, -4.99), (6.45, -5.49, 6.48, -5.02), (7.08, -5.49, 7.11, -5.02)):
            kiste('h_karton', q[0], 0.762, q[1], q[2], 0.815 if q[1] > -5.1 else 0.87, q[3], r=0.008)
    with ding('odeyalo', von=(6.6, -3.9), frei=True):
        kiste('h_frottee', 6.49, 0.762, -5.48, 7.07, 0.8, -5.03, r=0.015)
    with ding('murka', von=(6.6, -3.9), frei=True):
        liegt('murka', 6.76, 0.8, -5.24, ry=12, s=0.95)
    with ding('bint', von=(6.6, -3.9), frei=True):                               # Verband um die Pfote
        with gruppe((6.76, 0.8, -5.24), 12):
            rohr('h_waesche', [(6.803, 0.826, -5.095), (6.803, 0.826, -5.03)], 0.037, seg=10)
    with ding('shprits', von=(6.8, -3.9), frei=True):                            # Medizin auf dem Tisch
        for i, (x, m) in enumerate(((7.28, 'h_petrol'), (7.42, 'h_rot'), (7.56, 'h_blau'))):
            zylinder(m, 0.046, 0.14 + 0.02 * i, x, 0.762, -5.08, 12); zylinder('weiss', 0.024, 0.04, x, 0.902 + 0.02 * i, -5.08, 10)
    with ding('aptechka', von=(6.6, -3.9), frei=True):
        kiste('h_lack', 6.75, 1.32, -5.999, 7.45, 1.85, -5.84, r=0.015)
        bild_s('aptechka', 6.95, 7.25, 1.44, 1.74, -5.835)
    with ding('perenoska', von=(6.8, -3.9)):
        kiste('h_blau', 6.75, 0.02, -5.5, 7.35, 0.38, -5.08, r=0.08, seg=3)
        kiste('dunkel', 6.86, 0.08, -5.082, 7.24, 0.31, -5.072, r=0.01)
        for i in range(7):
            x = 6.89 + i * 0.055
            rohr('chrom', [(x, 0.08, -5.066), (x, 0.31, -5.066)], 0.004, seg=4)
        rohr('dunkel', [(6.93, 0.38, -5.29), (6.93, 0.45, -5.29), (7.17, 0.45, -5.29), (7.17, 0.38, -5.29)], 0.012, seg=8, rund=0.03)
    with ding('lampa', von=(6.8, -3.9), frei=True):
        rohr('h_grau', [(7.64, 0.76, -5.5), (7.64, 1.2, -5.5), (7.4, 1.3, -5.32), (7.2, 1.24, -5.24)], 0.01, seg=6, rund=0.07)
        dreh('h_senf', [(0.09, 0), (0.06, 0.06), (0.02, 0.085)], 7.18, 1.15, -5.23, 14, offen=True)
        kugel('h_schirm', 0.035, 7.18, 1.17, -5.23, seg=10, ringe=6)
    w.flaechenlicht(7.18, 1.12, -5.23, 0.12, 0.12, (0, -1, 0), 4, (1.0, 0.82, 0.6))


def napfregal():
    with ding('polka', von=(1.5, -3.6), plus=0.002):
        for z in (-4.62, -2.64):
            kiste('h_holz', 0.001, 0, z, 0.34, 1.72, z + 0.035, r=0.004)
    for y in (0.34, 0.86, 1.38):
        with ding('polka', von=(1.5, -3.6), frei=True, plus=0.002):
            kiste('h_eiche', 0.002, y, -4.585, 0.36, y + 0.03, -2.64, r=0.004)
    farben = ('h_rot', 'h_blau', 'h_senf', 'h_gruen', 'h_petrol', 'h_rosa')
    for j, y in enumerate((0.37, 0.89, 1.41)):
        for i in range(5):
            napf(0.19, y, -4.4 + i * 0.385, farben[(i + j * 2) % 6], von=(1.5, -3.6))
    with ding('tablichka', von=(1.5, -3.6), frei=True):                          # Namensschilder an den Brettern
        bild_w('imena', 0.362, -4.5, -2.75, 0.79, 0.855)
        bild_w('imena2', 0.362, -4.55, -2.7, 1.31, 1.375)


def ostwand():
    with ding('lestnitsa', von=(6.6, -3.4)):                                     # Holzleiter an der Wand
        for z in (-3.86, -3.36):
            rohr('h_eiche', [(7.42, 0.0, z), (7.95, 1.95, z)], 0.03, seg=8)
        for i in range(1, 7):
            t = i / 7.2
            rohr('h_holz', [(7.42 + 0.53 * t, 1.95 * t, -3.86), (7.42 + 0.53 * t, 1.95 * t, -3.36)], 0.022, seg=7)
    with ding('shkaf', von=(6.3, -2.2)):
        kiste('h_holz', 7.42, 0.02, -2.75, 7.99, 1.05, -1.95, r=0.012)
        for a in (-2.71, -2.34):
            kiste('h_eiche', 7.406, 0.1, a, 7.422, 0.97, a + 0.35, r=0.006)
            kugel('messing', 0.017, 7.396, 0.56, a + (0.31 if a < -2.5 else 0.04), seg=8, ringe=5)
        kiste('h_holz_dunkel', 7.38, 1.05, -2.8, 7.999, 1.09, -1.9, r=0.008)
    with ding('ugolyok', von=(6.3, -2.2), frei=True):
        sitzt('ugolyok', 7.66, 1.09, -2.34, ry=-72, s=0.95)
    with ding('polka', von=(6.4, -4.2), frei=True):                              # Wandbrett mit Korb
        kiste('h_eiche', 7.52, 0.86, -4.72, 7.999, 0.9, -4.02, r=0.008)
        for z in (-4.66, -4.1):
            kiste('h_holz', 7.72, 0.7, z, 7.999, 0.86, z + 0.04, r=0.004)
    with ding('korzina', von=(6.4, -4.2), frei=True):
        dreh('h_korb', [(0.19, 0), (0.235, 0.09), (0.245, 0.11), (0.215, 0.11), (0.17, 0.03), (0, 0.03)], 7.74, 0.9, -4.37, 24, scharf=50)
        rohr('h_holz', [(7.74 + 0.238 * math.cos(i * math.pi / 12), 1.008, -4.37 + 0.238 * math.sin(i * math.pi / 12)) for i in range(25)], 0.016, seg=6)
    with ding('podushka', von=(6.4, -4.2), frei=True):
        kugel('h_rot', 0.19, 7.74, 0.95, -4.37, sy=0.22, seg=18, ringe=9)
    with ding('snezhok', von=(6.4, -4.2), frei=True):
        sitzt('snezhok', 7.72, 0.97, -4.37, ry=-78, s=0.9)
    for x, z, m in ((7.62, -1.5, 'h_blau'), (7.62, -0.85, 'h_gruen')):           # leere Körbchen am Boden
        with ding('lezhanka', von=(6.3, -1.3), frei=True):
            dreh('h_korb', [(0.22, 0), (0.28, 0.12), (0.25, 0.14), (0.2, 0.05), (0, 0.05)], x, 0, z, 22, scharf=50)
            kugel(m, 0.21, x, 0.05, z, sy=0.2, seg=16, ringe=8)


def mitte():
    with ding('kovyor', frei=True):
        kiste('h_creme', 2.0, 0.001, -2.65, 4.75, 0.011, -0.98, r=0)
        bild('teppich', (2.0, 0.013, -0.98), (4.75, 0.013, -0.98), (4.75, 0.013, -2.65), (2.0, 0.013, -2.65))
    with ding('ryzhik', von=(3.0, -0.9), frei=True):
        sitzt('ryzhik', 2.82, 0.013, -2.02, ry=8, s=1.12)
    with ding('myshka', von=(3.4, -0.9), frei=True):
        schlauch('h_grau', [(3.3, 0.04, -1.62, 0.006), (3.34, 0.045, -1.62, 0.032), (3.41, 0.042, -1.62, 0.02), (3.44, 0.038, -1.62, 0.005)], seg=12)
        for s in (-0.018, 0.018):
            kugel('h_rosa', 0.012, 3.375, 0.076, -1.62 + s, sy=1.0, seg=8, ringe=5)
        rohr('h_rosa', [(3.3, 0.035, -1.62), (3.24, 0.018, -1.59), (3.2, 0.018, -1.65)], 0.004, seg=4)
    with ding('klubok', von=(4.2, -0.9), frei=True):
        kugel('h_rot', 0.07, 4.2, 0.084, -1.55, seg=16, ringe=10)
        for i in range(5):
            a = i * 0.63
            rohr('h_rosa', [(4.2 + 0.072 * math.cos(t) * math.cos(a), 0.084 + 0.072 * math.sin(t), -1.55 + 0.072 * math.cos(t) * math.sin(a)) for t in [q * math.pi / 8 for q in range(17)]], 0.004, seg=3)
        rohr('h_rot', [(4.2, 0.02, -1.6), (4.05, 0.018, -1.72), (3.9, 0.018, -1.66), (3.78, 0.018, -1.76)], 0.004, seg=4, rund=0.05)
    # Fressplatz: drei Näpfe in einer Reihe, Tischka frisst
    for x, m, f in ((2.15, 'h_blau', 'korm'), (2.6, 'h_senf', 'korm'), (3.55, 'h_gruen', 'korm')):
        napf(x, 0, -3.3, m, f, r=0.1, von=(2.8, -2.6))
    with ding('tishka', von=(3.4, -2.3), frei=True):
        frisst('tishka', 1.8, 0, -3.3, ry=90, s=1.1)
    with ding('voda', von=(4.0, -2.6), frei=True):
        dreh('chrom', [(0.1, 0), (0.135, 0.07), (0.118, 0.07), (0.095, 0.02), (0, 0.02)], 4.1, 0, -3.3, 20, scharf=50)
        zylinder('ko_wasser', 0.112, 0.012, 4.1, 0.045, -3.3, 20)
    # Baron bettelt vor der Küche
    with ding('baron', von=(1.8, -3.6), frei=True):
        sitzt('baron', 1.2, 0, -4.82, ry=18, s=1.12, blick=-0.12)
    with ding('dymka', von=(4.6, -4.0), frei=True):
        liegt('dymka', 4.45, 1.065, -5.74, ry=78, s=0.95, dreh_kopf=-1.2)
    with ding('podushka', von=(4.7, -3.9), frei=True):                           # Kissen unter dem Rohr
        kugel('h_petrol', 0.33, 4.85, 0.055, -5.27, sy=0.17, seg=22, ringe=10)
    with ding('sonya', von=(4.7, -3.9), frei=True):
        schlaeft('sonya', 4.85, 0.12, -5.27, ry=-20, s=1.15)
    with ding('stul', von=(5.6, -1.4)):                                          # Stuhl, darauf Puschok
        kiste('h_holz', 6.28, 0.42, -1.5, 6.82, 0.47, -0.98, r=0.012)
        for x in (6.3, 6.76):
            for z in (-1.48, -1.04):
                kiste('h_holz_dunkel', x, 0, z, x + 0.04, 0.42, z + 0.04, r=0.005)
        for x in (6.3, 6.76):
            kiste('h_holz_dunkel', x, 0.47, -1.02, x + 0.04, 0.98, -0.98, r=0.005)
        kiste('h_holz', 6.34, 0.8, -1.015, 6.76, 0.92, -0.99, r=0.006)
    with ding('pushok', von=(5.4, -1.8), frei=True):
        liegt('pushok', 6.55, 0.47, -1.27, ry=-112, s=1.08, lang=True, dreh_kopf=0.35)


def wand_deko(r):
    with ding('vyveska', frei=True):
        kiste('h_holz_dunkel', 3.45, 1.5, -5.999, 5.15, 1.98, -5.955, r=0.012)
        bild_s('vyveska', 3.52, 5.08, 1.545, 1.935, -5.952)
    with ding('plakat', von=(1.6, -1.8), frei=True):
        kiste('h_holz', 0.001, 0.98, -2.28, 0.02, 1.9, -1.56, r=0.006)
        bild_w('plakat', 0.024, -2.25, -1.59, 1.01, 1.87)
    with ding('kalendar', von=(1.6, -1.2), frei=True):
        kiste('h_holz', 0.001, 0.98, -1.34, 0.02, 1.9, -0.62, r=0.006)
        bild_w('prazdnik', 0.024, -1.31, -0.65, 1.01, 1.87)
    with ding('stolik', von=(1.5, -1.3)):
        kiste('h_eiche', 0.02, 0.68, -1.75, 0.55, 0.72, -0.75, r=0.008)
        for x in (0.05, 0.47):
            for z in (-1.72, -0.82):
                kiste('h_holz', x, 0, z, x + 0.045, 0.68, z + 0.045, r=0.005)
    with ding('kopilka', von=(1.6, -1.3), frei=True):
        kiste('h_blau', 0.1, 0.722, -1.67, 0.34, 0.95, -1.38, r=0.02)
        kiste('dunkel', 0.19, 0.949, -1.56, 0.25, 0.953, -1.49, r=0)
        bild_w('kopilka', 0.344, -1.655, -1.395, 0.77, 0.875)
    with ding('anketa', von=(1.6, -1.3), frei=True):
        kiste('h_holz_dunkel', 0.14, 0.722, -1.2, 0.44, 0.732, -0.82, r=0.003)
        bild('blank', (0.16, 0.735, -0.83), (0.42, 0.735, -0.83), (0.42, 0.735, -1.19), (0.16, 0.735, -1.19))
    with ding('ruchka', von=(1.6, -1.3), frei=True):
        rohr('h_blau', [(0.47, 0.73, -1.12), (0.51, 0.73, -0.93)], 0.012, seg=6)
    with ding('foto', von=(6.6, -1.3), frei=True):
        kiste('h_holz', B - 0.022, 1.25, -1.6, B - 0.001, 1.86, -0.82, r=0.006)
        bild_o('foto', B - 0.026, -1.57, -0.85, 1.28, 1.83)
    with ding('chasy', frei=True):
        rohr('h_holz_dunkel', [(5.62 + 0.17 * math.cos(i * math.pi / 12), 1.68 + 0.17 * math.sin(i * math.pi / 12), -5.975) for i in range(25)], 0.022, seg=8)
        o = dreh('h_lack', [(0.165, 0), (0.165, 0.012)], 5.62, 0, 0, 28)
        o.data.transform(_liegend(5.62, 1.68, -5.984))
        rohr('dunkel', [(5.62, 1.68, -5.975), (5.62, 1.8, -5.975)], 0.008, seg=5)
        rohr('dunkel', [(5.62, 1.68, -5.975), (5.71, 1.66, -5.975)], 0.008, seg=5)
    with ding('shvabra', von=(5.6, -0.9)):
        rohr('h_eiche', [(5.0, 0.06, -0.14), (5.02, 1.42, -0.03)], 0.016, seg=8)
        for i in range(14):
            x = 4.9 + i * 0.015
            rohr('h_creme', [(5.0, 0.11, -0.15), (x, 0.01, -0.2 - (i % 3) * 0.03)], 0.009, seg=4)
    with ding('lotok', von=(6.0, -1.4)):
        for q in ((5.55, -0.62, 6.05, -0.59), (5.55, -0.23, 6.05, -0.2), (5.55, -0.59, 5.58, -0.23), (6.02, -0.59, 6.05, -0.23)):
            kiste('h_petrol', q[0], 0.001, q[1], q[2], 0.12, q[3], r=0.008)
    with ding('pesok', von=(6.0, -1.4), frei=True):
        kiste('ko_sand', 5.575, 0.002, -0.595, 6.025, 0.07, -0.225, r=0)
        for i in range(30):
            kugel('ko_sand', 0.016, RND.uniform(5.61, 5.99), 0.07, RND.uniform(-0.56, -0.26), sy=0.5, seg=6, ringe=4)


def _liegend(x, y, z):
    from mathutils import Matrix
    return Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Translation(-w.P(x, 0, 0))


def bau():
    stoffe.alles(); kit.tafel('koshki')
    material('ko_boden', '#b0765a', 'bodenfliese', 0.8, glanz=0.35, rau=0.45, laengs=False)
    material('ko_bogen', '#c9b9a2', 'korn', 0.4)
    material('ko_putz', '#e9ddc4', 'korn', 0.6, rau=0.9)
    material('ko_rohr', '#d8d2c4', 'gewebe', 0.12)
    material('ko_kupfer', '#c47a48', metall=True, glanz=0.8, rau=0.35)
    material('ko_wasser', '#8fc4dc', glanz=0.9, rau=0.1)
    material('ko_futter', '#8a5430', 'korn', 0.2)
    material('ko_kasha', '#d9b05e', 'korn', 0.15)
    material('ko_fisch', '#9fb4c0', glanz=0.6, rau=0.3)
    material('ko_sand', '#d6c49a', 'korn', 0.2)
    r = Raum(B, T, H, waende={'N': 'ko_putz', 'S': 'ko_putz', 'O': 'h_ziegel', 'W': 'h_ziegel'}, boden='ko_boden', decke=None, stuck=False, leiste=None,
             fenster=[('S', 1.2, 2.3, 1.62, 2.15)], tueren=[('S', 3.55, 4.55, 2.12)], aussicht='strasse', fensterbank=True, tuer='h_holz', rahmen='h_holz')
    gewoelbe(); pfeiler(); rohre()
    kueche(); krankenecke(); napfregal(); ostwand(); mitte(); wand_deko(r)
    r.schalter('S', 3.3)
    for x, z in ((2.0, -1.7), (2.0, -4.4), (6.4, -2.0), (6.4, -4.6)):
        kit.deckenlampe(x, z, bogen_y(x, 0, 5.6) if x < 5.6 else bogen_y(x, 5.6, 8.0), r=0.16, wort='lyustra', art='birne', watt=30, farbe=(1.0, 0.86, 0.66))
    aufhellung(r, 34)
