"""Bauhelfer der Modeläden: Kleidung (auf Bügeln, gefaltet, Schuhe, Taschen, Hüte), Ladenmöbel, Schilder.
Alle Stücke entstehen mit der Vorderseite nach Süden (+z); grad dreht sie (90 = nach Osten, −90 = nach Westen, wie ry in three.js)."""
import importlib.util
import json
import math
import random
from pathlib import Path

import bmesh
from mathutils import Vector

import werkstatt as w
from werkstatt import dreh, fertig, kiste, kugel, polster, rohr, vorhang, zylinder

HIER = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('wkit', HIER.parent / 'wohnzimmer_blender' / 'kit.py')
_k = importlib.util.module_from_spec(_s); _s.loader.exec_module(_k)
_k.ATLAS = json.loads((HIER / 'atlas.json').read_text(encoding='utf-8')); _k.N = _k.ATLAS['groesse']
uv, schlauch, gruppe, blatt = _k.uv, _k.schlauch, _k.gruppe, _k.blatt
Z = random.Random(4)
PI = math.pi


def bild(feld, lu, ru, ro, lo, drehung=0):
    return _k.bild(feld, lu, ru, ro, lo, mat='k_bilder', drehung=drehung)


def tafel(feld, x, y, z, b, h, grad=0, rahmen='messing', rand=0.022, tief=0.03):
    """Gerahmtes Schild oder Bild, Mitte (x, y), Rückseite bei z, Blick nach Süden."""
    with gruppe((x, 0, z), grad):
        a, c, r = b / 2, h / 2, rand
        for q in ((-a - r, c, a + r, c + r), (-a - r, -c - r, a + r, -c), (-a - r, -c, -a, c), (a, -c, a + r, c)):
            kiste(rahmen, x + q[0], y + q[1], z, x + q[2], y + q[3], z + tief, r=0.004)
        q = z + tief * 0.6
        bild(feld, (x - a, y - c, q), (x + a, y - c, q), (x + a, y + c, q), (x - a, y + c, q))


def flach(feld, x, y, z, b, t, grad=0, dreh_=0):
    """Bild flach auf dem Boden/Tisch, Oberkante des Bildes nach Norden."""
    with gruppe((x, 0, z), grad):
        a, c = b / 2, t / 2
        bild(feld, (x - a, y, z + c), (x + a, y, z + c), (x + a, y, z - c), (x - a, y, z - c), dreh_)


# ================================================================== Kleidung auf Bügeln
class Huelle:
    """Weicher Schlauch aus Ringen [(y, rx, rz, Falte in m)] von unten nach oben, Mittelpunkt (x, z); kennt seine Vorderfläche."""

    def __init__(self, x, y, z, reihen, seg=18, wellen=5, cx=0.0, phase=0.0):
        self.o, self.r, self.seg, self.k, self.cx, self.ph = (x, y, z), reihen, seg, wellen, cx, phase

    def bau(self, mat, deckel=True):
        x, y, z = self.o
        bm = bmesh.new(); ringe = []
        for h, rx, rz, f in self.r:
            ring = []
            for i in range(self.seg):
                a = 2 * PI * i / self.seg
                d = f * math.cos(self.k * a + self.ph + h * 1.5)
                ring.append(bm.verts.new((x + self.cx + (rx + d) * math.sin(a), y + h, z + (rz + d) * math.cos(a))))
            ringe.append(ring)
        for a, b in zip(ringe, ringe[1:]):
            for i in range(self.seg):
                j = (i + 1) % self.seg
                bm.faces.new((a[i], a[j], b[j], b[i]))
        if deckel:
            bm.faces.new(ringe[-1])
        return fertig(bm, mat, scharf=75)

    def vorn(self, x, h):
        """z der Vorderfläche an der Stelle x (vom Mittelpunkt) in der Höhe h."""
        r = self.r
        for a, b in zip(r, r[1:]):
            if a[0] <= h <= b[0]:
                t = (h - a[0]) / (b[0] - a[0])
                rx, rz, f = (a[i] + (b[i] - a[i]) * t for i in (1, 2, 3))
                break
        else:
            rx, rz, f = r[0][1:] if h < r[0][0] else r[-1][1:]
        u = max(-0.97, min(0.97, (x - self.cx) / rx))
        return self.o[2] + rz * math.sqrt(1 - u * u) + abs(f)

    def auflage(self, mat, reihen, dz=0.005, spalten=2):
        """Aufgesetztes Teil auf der Vorderseite: reihen = [(h, x links, x rechts)] von unten nach oben."""
        x, y, _ = self.o
        bm = bmesh.new()
        g = [[bm.verts.new((x + a + (b - a) * i / spalten, y + h, self.vorn(a + (b - a) * i / spalten, h) + dz)) for i in range(spalten + 1)] for h, a, b in reihen]
        for p, q in zip(g, g[1:]):
            for i in range(spalten):
                bm.faces.new((p[i], p[i + 1], q[i + 1], q[i]))
        return fertig(bm, mat, scharf=80)

    def knoepfe(self, hoehen, x=0.0, mat='k_eisen', r=0.011):
        for h in hoehen:
            px, py, pz = self.o[0] + x, self.o[1] + h, self.vorn(x, h) + 0.007
            kiste(mat, px - r, py - r, pz - 0.004, px + r, py + r, pz + 0.005, r=0.004)


def buegel(x, y, z, klemm=False):
    """Haken über der Stange, darunter Holzbügel oder Klemmbügel. y = Mitte der Stange."""
    rohr('messing', [(x, y - 0.085, z), (x, y - 0.03, z), (x + 0.02, y - 0.012, z), (x + 0.021, y + 0.01, z), (x, y + 0.021, z), (x - 0.02, y + 0.008, z)], 0.0032, seg=4)
    if klemm:
        rohr('messing', [(x - 0.13, y - 0.085, z), (x + 0.13, y - 0.085, z)], 0.005, seg=5)
        for s in (-0.1, 0.1):
            kiste('messing', x + s - 0.014, y - 0.125, z - 0.012, x + s + 0.014, y - 0.08, z + 0.012, r=0.003)
    else:
        schlauch('h_eiche', [(x - 0.185, y - 0.142, z, 0.010), (x - 0.1, y - 0.108, z, 0.013), (x, y - 0.085, z, 0.014), (x + 0.1, y - 0.108, z, 0.013), (x + 0.185, y - 0.142, z, 0.010)], seg=6)


def aermel(mat, x, y, z, bis, r1=0.052, r2=0.04, seg=9, dick=False, weit=0.0):
    for s in (-1, 1):
        p = [(x + s * 0.172, y - 0.135, z, r1 * 0.75), (x + s * 0.186, y - 0.2, z, r1), (x + s * 0.205, y - 0.34, z + 0.004, r1 * 0.97)]
        n = 7 if dick else 2
        for i in range(1, n + 1):
            t = i / n
            r = r1 * 0.97 + (r2 - r1 * 0.97) * t + (0.0035 * (1 if i % 2 else -1) if dick else 0)
            p.append((x + s * (0.205 + (0.014 + weit) * t), y - 0.34 - (bis - 0.34) * t, z + 0.004 + 0.012 * t, r))
        schlauch(mat, p, seg=seg, flach=0.72)


SCHULTER = [(-0.17, 0.192, 0.052, 0), (-0.138, 0.165, 0.045, 0), (-0.112, 0.105, 0.042, 0), (-0.095, 0.062, 0.04, 0)]


def kleid(mat, x, y, z, kurz=False, guertel='l_schwarz', seg=22):
    L = 0.88 if kurz else 1.22
    s = 1 if kurz else 0.92
    H = Huelle(x, y, z, [(-L, 0.30 * s, 0.115, 0.020), (-L + 0.03, 0.295 * s, 0.112, 0.020), (-0.78 if not kurz else -0.72, 0.225, 0.085, 0.013), (-0.60, 0.16, 0.062, 0.006),
                         (-0.52, 0.128, 0.05, 0.001), (-0.48, 0.128, 0.05, 0), (-0.38, 0.155, 0.058, 0), (-0.27, 0.172, 0.062, 0)] + SCHULTER, seg, 7, phase=Z.random() * 6)
    H.bau(mat)
    for q in (-1, 1):                                             # kurze Puffärmel
        schlauch(mat, [(x + q * 0.165, y - 0.13, z, 0.034), (x + q * 0.19, y - 0.175, z, 0.057), (x + q * 0.207, y - 0.25, z, 0.056), (x + q * 0.21, y - 0.275, z, 0.04)], seg=10, flach=0.75)
    H.auflage(guertel, [(-0.525, -0.122, 0.122), (-0.485, -0.122, 0.122)], 0.006, 4)
    H.auflage('t_weiss', [(-0.20, -0.012, 0.012), (-0.15, -0.052, 0.052), (-0.098, -0.057, 0.057)], 0.004, 4)
    kiste('messing', x - 0.022, y - 0.528, H.vorn(0, -0.5) + 0.006, x + 0.022, y - 0.482, H.vorn(0, -0.5) + 0.012, r=0.004)
    H.knoepfe((-0.25, -0.31, -0.37, -0.43), mat='messing', r=0.007)
    buegel(x, y, z)


def rock(mat, x, y, z, kurz=False, seg=22):
    L = 0.62 if kurz else 0.95
    Huelle(x, y, z, [(-L, 0.25, 0.10, 0.017), (-L + 0.03, 0.247, 0.098, 0.017), (-L * 0.6, 0.205, 0.075, 0.010), (-0.26, 0.165, 0.05, 0.004), (-0.17, 0.138, 0.032, 0), (-0.115, 0.13, 0.027, 0)], seg, 8, phase=Z.random() * 6).bau(mat)
    H = Huelle(x, y, z, [(-0.16, 0.139, 0.035, 0), (-0.112, 0.134, 0.031, 0)], seg)
    H.bau(mat); H.knoepfe((-0.136,), mat='messing', r=0.009)
    buegel(x, y, z, True)


def hose(mat, x, y, z, weit=1.0, seg=12, guertel=None):
    for s in (-1, 1):
        Huelle(x, y, z, [(-1.05, 0.068 * weit, 0.045, 0.002), (-0.75, 0.07 * weit, 0.045, 0.002), (-0.45, 0.078, 0.048, 0), (-0.33, 0.084, 0.046, 0)], seg, 4, cx=s * 0.077).bau(mat, False)
    H = Huelle(x, y, z, [(-0.36, 0.158, 0.045, 0), (-0.30, 0.164, 0.05, 0), (-0.2, 0.152, 0.044, 0), (-0.115, 0.14, 0.035, 0)], seg + 6)
    H.bau(mat)
    H.auflage(mat, [(-0.30, -0.012, 0.012), (-0.16, -0.012, 0.012)], 0.005, 1)
    if guertel:
        H.auflage(guertel, [(-0.15, -0.135, 0.135), (-0.12, -0.13, 0.13)], 0.005, 4)
    H.knoepfe((-0.135,), mat='messing', r=0.008)
    buegel(x, y, z, True)


def revers(H, mat, tief, einsatz=None, krawatte=None, breit=0.062):
    """Hemdausschnitt, Krawatte und zwei Revers; tief = Höhe des obersten Knopfs."""
    m = (tief - 0.1) / 2
    if einsatz:
        H.auflage(einsatz, [(tief, -0.004, 0.004), (m, -0.034, 0.034), (-0.1, -0.058, 0.058)], 0.004, 4)
        for s in (-1, 1):                                          # Hemdkragen
            a, b = sorted((s * 0.004, s * 0.048)), sorted((s * 0.03, s * 0.062))
            H.auflage(einsatz, [(-0.155, *sorted((s * 0.026, s * 0.034))), (-0.125, *a), (-0.092, *sorted((s * 0.012, s * 0.06)))], 0.013, 2)
    if krawatte:
        H.auflage(krawatte, [(tief - 0.002, -0.019, 0.019), (m - 0.08, -0.018, 0.018), (m, -0.016, 0.016), (-0.17, -0.013, 0.013), (-0.15, -0.013, 0.013), (-0.135, -0.017, 0.017), (-0.115, -0.018, 0.018)], 0.010, 2)
    for s in (-1, 1):
        r = [(tief, s * 0.0, s * 0.012), (m - 0.02, s * 0.026, s * (0.036 + breit)), (m + 0.02, s * 0.034, s * (0.042 + breit * 0.75)), (-0.1, s * 0.052, s * 0.075)]
        H.auflage(mat, [(h, *sorted((a, b))) for h, a, b in r], 0.012, 2)


def sakko(mat, x, y, z, krawatte='t_rot', aermel_=True, hemd='t_weiss', seg=20, haken=True):
    H = Huelle(x, y, z, [(-0.80, 0.182, 0.068, 0.002), (-0.62, 0.176, 0.065, 0.001), (-0.46, 0.165, 0.06, 0), (-0.32, 0.178, 0.064, 0)] + SCHULTER, seg, 4)
    H.bau(mat)
    revers(H, mat, -0.45, hemd, krawatte)
    H.knoepfe((-0.47, -0.55), 0.008)
    for s in (-1, 1):
        H.auflage(mat, [(-0.645, *sorted((s * 0.06, s * 0.14))), (-0.605, *sorted((s * 0.06, s * 0.14)))], 0.008, 2)
    H.auflage('t_weiss', [(-0.305, 0.088, 0.13), (-0.285, 0.088, 0.13)], 0.006, 1)
    if aermel_:
        aermel(mat, x, y, z, 0.74)
    if haken:
        buegel(x, y, z)


def anzug(mat, x, y, z, krawatte='t_rot'):
    for s in (-1, 1):
        Huelle(x, y, z, [(-1.18, 0.066, 0.036, 0.001), (-0.7, 0.078, 0.04, 0)], 10, 4, cx=s * 0.072).bau(mat, False)
    sakko(mat, x, y, z, krawatte)


def mantel(mat, x, y, z, damen=True, seg=22):
    if damen:
        H = Huelle(x, y, z, [(-1.18, 0.25, 0.105, 0.012), (-0.85, 0.205, 0.085, 0.008), (-0.58, 0.158, 0.066, 0.001), (-0.52, 0.156, 0.065, 0), (-0.38, 0.175, 0.068, 0)] + SCHULTER, seg, 6)
        H.bau(mat); revers(H, mat, -0.40, None, None, 0.085)
        H.auflage(mat, [(-0.575, -0.15, 0.15), (-0.525, -0.15, 0.15)], 0.009, 4)
        kiste('messing', x - 0.026, y - 0.578, H.vorn(0, -0.55) + 0.010, x + 0.026, y - 0.522, H.vorn(0, -0.55) + 0.016, r=0.004)
    else:
        H = Huelle(x, y, z, [(-1.18, 0.205, 0.085, 0.004), (-0.8, 0.192, 0.078, 0.002), (-0.5, 0.182, 0.07, 0), (-0.32, 0.186, 0.068, 0)] + SCHULTER, seg, 5)
        H.bau(mat); revers(H, mat, -0.42, None, None, 0.08)
        for s in (-1, 1):
            H.auflage(mat, [(-0.76, *sorted((s * 0.07, s * 0.16))), (-0.71, *sorted((s * 0.07, s * 0.16)))], 0.009, 2)
    for q in (-0.045, 0.045):
        H.knoepfe((-0.45, -0.66, -0.80) if damen else (-0.46, -0.57, -0.68), q, r=0.013)
    aermel(mat, x, y, z, 0.78, 0.058, 0.05)
    buegel(x, y, z)


def jacke(mat, x, y, z, seg=20):
    """Steppjacke: Bahnen quer, Reißverschluss, Stehkragen."""
    r = []
    for i in range(6):
        h = -0.70 + i * 0.09
        b = 0.185 + 0.008 * math.sin(i)
        r += [(h, b - 0.007, 0.071, 0), (h + 0.022, b, 0.083, 0), (h + 0.066, b, 0.083, 0)]
    H = Huelle(x, y, z, r + [(-0.158, 0.182, 0.066, 0), (-0.13, 0.14, 0.056, 0), (-0.11, 0.078, 0.052, 0), (-0.05, 0.072, 0.05, 0)], seg, 4)
    H.bau(mat); H.auflage('messing', [(-0.69, -0.006, 0.006), (-0.4, -0.006, 0.006), (-0.06, -0.006, 0.006)], 0.008, 1)
    aermel(mat, x, y, z, 0.70, 0.066, 0.052, dick=True)
    buegel(x, y, z)


def bluse(mat, x, y, z, seg=16):
    H = Huelle(x, y, z, [(-0.70, 0.178, 0.065, 0.006), (-0.5, 0.162, 0.058, 0.003), (-0.32, 0.172, 0.06, 0)] + SCHULTER, seg, 6)
    H.bau(mat); H.auflage(mat, [(-0.69, -0.014, 0.014), (-0.4, -0.014, 0.014), (-0.13, -0.014, 0.014)], 0.007, 1)
    for s in (-1, 1):
        H.auflage(mat, [(-0.18, *sorted((s * 0.03, s * 0.055))), (-0.135, *sorted((s * 0.004, s * 0.075))), (-0.098, *sorted((s * 0.01, s * 0.06)))], 0.012, 2)
    H.knoepfe((-0.2, -0.29, -0.38, -0.47, -0.56), mat='messing', r=0.006)
    aermel(mat, x, y, z, 0.66, 0.05, 0.036)
    buegel(x, y, z)


def reihe(stueck, stoffe, x1, x2, y, z, schau=True, abstand=0.085, **kw):
    """Gruppe auf der Stange (entlang x): vorn quer ein Schaustück an der Konsole, dahinter dicht hängende Stücke, leicht zum Kunden gedreht."""
    if schau:
        zs = z + 0.15
        rohr('messing', [(x1 + 0.24, y, z), (x1 + 0.24, y, zs + 0.03)], 0.007, seg=6)
        stueck(stoffe[0], x1 + 0.24, y, zs, **kw)
    a = x1 + (0.50 if schau else 0.06)
    n = max(1, int((x2 - a) / abstand))
    for i in range(n):
        x = a + (x2 - 0.05 - a) * (i / max(1, n - 1))
        with gruppe((x, 0, z), 66 + Z.uniform(-5, 5)):
            stueck(stoffe[(i + 1) % len(stoffe)], x, y, z, **kw)


# ================================================================== Gefaltetes, Schuhe, Taschen, Hüte
def stapel(mats, x, y, z, grad=0, n=4, b=0.27, t=0.30, h=0.05, kragen=None):
    """n gefaltete Stücke übereinander (Falz vorn, +z). Gibt die Oberkante zurück."""
    for i in range(n):
        m = mats[i % len(mats)]
        dx, dz, q = Z.uniform(-0.006, 0.006), Z.uniform(-0.006, 0.006), Z.uniform(-0.008, 0.008)
        with gruppe((x, 0, z), grad + Z.uniform(-3, 3)):
            kiste(m, x - b / 2 + dx, y, z - t / 2, x + b / 2 + dx, y + h * 0.52, z + t / 2 + dz, r=h * 0.23, seg=2)
            kiste(m, x - b / 2 + dx + 0.004 + q, y + h * 0.5, z - t / 2, x + b / 2 + dx - 0.004 + q, y + h, z + t / 2 + dz - 0.008, r=h * 0.23, seg=2)
            if kragen and i == n - 1:
                yy = y + h
                kiste(m, x - 0.012, yy - 0.002, z - t * 0.38, x + 0.012, yy + 0.003, z + t / 2 - 0.02, r=0)
                for s in (-1, 1):
                    kiste(m, x + s * 0.006, yy, z - t * 0.42, x + s * 0.062, yy + 0.014, z - t * 0.22, r=0.005)
                for k in range(3):
                    kiste('k_glasur', x - 0.005, yy + 0.002, z - 0.03 + k * 0.05, x + 0.005, yy + 0.006, z - 0.02 + k * 0.05, r=0)
        y += h * 0.98
    return y


def form(mat, ringe, seg=10, sohle=0.0, **kw):
    """Liegender Körper entlang z: ringe = [(z, x, y unten, halbe Breite, Höhe)]; unten flach, oben rund."""
    bm = bmesh.new(); R = []
    for z, x, y0, b, h in ringe:
        R.append([bm.verts.new((x + b * math.cos(PI * i / (seg - 1)), y0 + h * math.sin(PI * i / (seg - 1)) ** 0.8, z)) for i in range(seg)])
    for p, q in zip(R, R[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            bm.faces.new((p[i], p[j], q[j], q[i]))
    bm.faces.new(R[0]); bm.faces.new(R[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return fertig(bm, mat, scharf=65, **kw)


def schuh(art, mat, x, y, z, grad=0):
    """Ein Schuh, Spitze nach Süden, Mitte (x, z)."""
    with gruppe((x, 0, z), grad):
        if art == 'pumps':
            form(mat, [(z + 0.125, x, y + 0.003, 0.012, 0.016), (z + 0.10, x, y + 0.003, 0.032, 0.03), (z + 0.055, x, y + 0.003, 0.038, 0.042), (z + 0.03, x, y + 0.006, 0.035, 0.03),
                       (z - 0.03, x, y + 0.035, 0.026, 0.024), (z - 0.075, x, y + 0.062, 0.027, 0.045), (z - 0.105, x, y + 0.07, 0.026, 0.056), (z - 0.115, x, y + 0.072, 0.014, 0.05)])
            dreh(mat, [(0.007, 0), (0.008, 0.03), (0.018, 0.075)], x, y, z - 0.098, 6)
        elif art == 'halb':
            form('k_eisen', [(z + 0.15, x, y, 0.02, 0.012), (z + 0.12, x, y, 0.044, 0.014), (z + 0.05, x, y, 0.05, 0.014), (z - 0.04, x, y, 0.036, 0.014), (z - 0.05, x, y, 0.038, 0.026), (z - 0.13, x, y, 0.036, 0.026), (z - 0.142, x, y, 0.02, 0.022)], 6)
            form(mat, [(z + 0.145, x, y + 0.01, 0.018, 0.022), (z + 0.118, x, y + 0.01, 0.04, 0.042), (z + 0.06, x, y + 0.01, 0.046, 0.062), (z + 0.01, x, y + 0.01, 0.041, 0.085), (z - 0.035, x, y + 0.01, 0.035, 0.098), (z - 0.105, x, y + 0.02, 0.034, 0.082), (z - 0.135, x, y + 0.02, 0.022, 0.07)])
            for i in range(3):
                kiste('k_eisen', x - 0.02, y + 0.083 + i * 0.011, z + 0.038 - i * 0.022, x + 0.02, y + 0.09 + i * 0.011, z + 0.044 - i * 0.022, r=0)
            kiste('k_eisen', x - 0.02, y + 0.075, z - 0.108, x + 0.02, y + 0.103, z - 0.04, r=0.004)
        else:                                                       # Stiefel
            form(mat, [(z + 0.13, x, y + 0.004, 0.016, 0.02), (z + 0.10, x, y + 0.004, 0.037, 0.045), (z + 0.045, x, y + 0.004, 0.043, 0.07), (z - 0.01, x, y + 0.02, 0.038, 0.1), (z - 0.06, x, y + 0.04, 0.036, 0.1), (z - 0.11, x, y + 0.045, 0.03, 0.09), (z - 0.122, x, y + 0.045, 0.016, 0.08)])
            kiste(mat, x - 0.028, y, z - 0.12, x + 0.028, y + 0.05, z - 0.06, r=0.004)
            Huelle(x, y, z - 0.052, [(0.09, 0.041, 0.052, 0), (0.15, 0.042, 0.05, 0), (0.28, 0.054, 0.06, 0), (0.42, 0.06, 0.066, 0), (0.43, 0.062, 0.068, 0), (0.445, 0.062, 0.068, 0)], 12).bau(mat, False)
            dreh('k_eisen', [(0.052, 0), (0, 0)], x, y + 0.43, z - 0.052, 10)
            kiste('messing', x + 0.04, y + 0.12, z - 0.07, x + 0.047, y + 0.15, z - 0.035, r=0.002)


def paar(art, mat, x, y, z, grad=0, ab=0.062):
    with gruppe((x, 0, z), grad):
        schuh(art, mat, x - ab, y, z - 0.01, -5); schuh(art, mat, x + ab, y, z + 0.012, 6)


def handtasche(mat, x, y, z, grad=0, b=0.32, h=0.22, t=0.13):
    with gruppe((x, 0, z), grad):
        polster(mat, x - b / 2, y, z - t / 2, x + b / 2, y + h, z + t / 2, r=0.035, wulst=0.012, ohne=())
        kiste(mat, x - b * 0.46, y + h * 0.45, z + t / 2 + 0.002, x + b * 0.46, y + h + 0.004, z + t / 2 + 0.016, r=0.007)
        kiste('messing', x - 0.022, y + h * 0.42, z + t / 2 + 0.014, x + 0.022, y + h * 0.56, z + t / 2 + 0.024, r=0.004)
        rohr(mat, [(x - b * 0.27, y + h - 0.01, z)] + [(x - b * 0.27 * math.cos(a), y + h + 0.03 + 0.1 * math.sin(a), z) for a in [i * PI / 8 for i in range(9)]] + [(x + b * 0.27, y + h - 0.01, z)], 0.008, seg=6)
        for s in (-1, 1):
            kiste('messing', x + s * b * 0.27 - 0.012, y + h - 0.004, z - 0.012, x + s * b * 0.27 + 0.012, y + h + 0.016, z + 0.012, r=0.003)


def hut(mat, band, x, y, z, herren=False, grad=0, neig=0):
    with gruppe((x, y, z), neig, 'x'):
        if herren:
            dreh(mat, [(0.10, 0.0), (0.155, 0.001), (0.165, 0.016), (0.16, 0.018), (0.108, 0.012), (0.105, 0.05), (0.098, 0.11), (0.08, 0.125), (0.05, 0.108), (0, 0.1)], x, y, z, 20, scharf=60)
            dreh(band, [(0.1105, 0.015), (0.1085, 0.045)], x, y, z, 20, offen=True)
        else:
            dreh(mat, [(0.10, 0.0), (0.225, -0.004), (0.232, 0.002), (0.112, 0.012), (0.11, 0.045), (0.098, 0.09), (0.06, 0.112), (0, 0.118)], x, y, z, 22, scharf=60)
            dreh(band, [(0.1165, 0.014), (0.1145, 0.042)], x, y, z, 22, offen=True)
            kugel(band, 0.022, x + 0.105, y + 0.03, z + 0.05, seg=8, ringe=5)


def hutschachtel(x, y, z, r=0.16, h=0.16, mat='k_karton', band='t_beere'):
    dreh(mat, [(r, 0), (r, h - 0.045)], x, y, z, 22)
    dreh(mat, [(r + 0.006, h - 0.045), (r + 0.006, h - 0.004), (r, h)], x, y, z, 22)
    dreh(band, [(r + 0.0015, h * 0.25), (r + 0.0015, h * 0.45)], x, y, z, 22, offen=True)
    for g in (35, -35):
        with gruppe((x, 0, z), g):
            polster(band, x - 0.075, y + h, z - 0.018, x + 0.005, y + h + 0.032, z + 0.018, r=0.012, fein=1)
    return y + h


def schachtel(x, y, z, b=0.34, h=0.12, t=0.2, grad=0, mat='k_karton', deckel='t_beere', aufschrift=True):
    with gruppe((x, 0, z), grad):
        kiste(mat, x - b / 2, y, z - t / 2, x + b / 2, y + h - 0.03, z + t / 2, r=0)
        kiste(deckel, x - b / 2 - 0.006, y + h - 0.036, z - t / 2 - 0.006, x + b / 2 + 0.006, y + h, z + t / 2 + 0.006, r=0.003)
        if aufschrift:
            q = z + t / 2 + 0.0012; hh = h - 0.042
            bild('schachtel', (x - hh * 1.2, y + 0.002, q), (x + hh * 1.2, y + 0.002, q), (x + hh * 1.2, y + 0.002 + hh, q), (x - hh * 1.2, y + 0.002 + hh, q))
    return y + h


def tuete(x, y, z, b=0.2, h=0.26, t=0.1, grad=0):
    with gruppe((x, 0, z), grad):
        kiste('k_karton', x - b / 2, y, z - t / 2, x + b / 2, y + h, z + t / 2, r=0)
        for s, q in ((1, z + t / 2 + 0.002), (-1, z - t / 2 - 0.002)):
            bild('tuete', (x - s * b / 2, y, q), (x + s * b / 2, y, q), (x + s * b / 2, y + h, q), (x - s * b / 2, y + h, q))
            rohr('t_beere', [(x - 0.045, y + h - 0.01, q), (x - 0.04, y + h + 0.06, q), (x + 0.04, y + h + 0.06, q), (x + 0.045, y + h - 0.01, q)], 0.004, seg=5, rund=0.03)


def preisschild(feld, x, y, z, grad=0):
    with gruppe((x, 0, z), grad):
        kiste('messing', x - 0.05, y, z - 0.02, x + 0.05, y + 0.008, z + 0.02, r=0.002)
        kiste('messing', x - 0.104, y + 0.05, z - 0.008, x + 0.104, y + 0.2, z, r=0.003)
        kiste('messing', x - 0.006, y, z - 0.008, x + 0.006, y + 0.06, z, r=0)
        bild(feld, (x - 0.097, y + 0.057, z + 0.0015), (x + 0.097, y + 0.057, z + 0.0015), (x + 0.097, y + 0.193, z + 0.0015), (x - 0.097, y + 0.193, z + 0.0015))


# ================================================================== Ladenmöbel
def stange(x1, x2, y, z, wand=None):
    """Messingstange entlang x; wand = z der Wand (Halter), None = frei."""
    rohr('messing', [(x1, y, z), (x2, y, z)], 0.0125, seg=10)
    for x in (x1, x2):
        kugel('messing', 0.022, x, y, z, seg=10, ringe=6)
    if wand is not None:
        n = max(2, round((x2 - x1) / 1.3) + 1)
        for i in range(n):
            x = x1 + 0.06 + (x2 - x1 - 0.12) * i / (n - 1)
            rohr('messing', [(x, y, z), (x, y, wand)], 0.009, seg=6)
            kiste('messing', x - 0.03, y - 0.05, wand, x + 0.03, y + 0.05, wand + 0.012, r=0.004)


def regal(x1, x2, z, hoehe, tiefe, felder, faecher, holz, holz_d, sockel=0.1, krone=True):
    """Wandregal, Rücken bei z, offen nach Süden; Brettoberkanten wie M.wandregal in static/raum3d_mode.js."""
    t, L = 0.03, x2 - x1
    kiste(holz_d, x1, sockel, z + 0.046, x2, hoehe, z + 0.056, r=0)    # vor der Täfelung der Wand
    kiste(holz_d, x1, 0, z, x2, sockel, z + tiefe - 0.015, r=0.004)
    for i in range(felder + 1):
        x = x1 + (L - t) * i / felder
        kiste(holz, x, sockel, z + 0.02, x + t, hoehe, z + tiefe, r=0.003)
        if krone:                                                 # Viertelstab vor jedem Pfosten
            rohr(holz, [(x + t / 2, sockel, z + tiefe), (x + t / 2, hoehe, z + tiefe)], 0.012, seg=6)
    for i in range(1, faecher):
        o = sockel + (hoehe - sockel) * i / faecher + t
        kiste(holz, x1, o - t, z + 0.02, x2, o, z + tiefe - 0.004, r=0.004)
        kiste('messing', x1 + t, o - t - 0.002, z + tiefe - 0.005, x2 - t, o - t + 0.006, z + tiefe + 0.001, r=0)
    kiste(holz, x1 - 0.03, hoehe, z, x2 + 0.03, hoehe + 0.04, z + tiefe + 0.04, r=0.008)


def rundtisch(x, z, r, h, platte='k_marmor', fuss='messing'):
    dreh(platte, [(r - 0.01, h - 0.035), (r, h - 0.028), (r, h - 0.008), (r - 0.008, h)], x, 0, z, 36)
    dreh('messing', [(r - 0.02, h - 0.05), (r - 0.012, h - 0.034)], x, 0, z, 36)
    dreh(fuss, [(r * 0.5, 0), (r * 0.5, 0.014), (r * 0.42, 0.03), (0.05, 0.06), (0.028, 0.12), (0.024, h * 0.45), (0.04, h * 0.5), (0.024, h * 0.55), (0.026, h - 0.14), (0.09, h - 0.05)], x, 0, z, 18)


def holztisch(x, z, b, t, h, holz, dunkel, schub=0):
    """Tisch mit gedrechselten Beinen, Zarge und Schubladen vorn."""
    kiste(holz, x - b / 2, h - 0.04, z - t / 2, x + b / 2, h, z + t / 2, r=0.012, seg=2)
    kiste(dunkel, x - b / 2 + 0.05, h - 0.17, z - t / 2 + 0.05, x + b / 2 - 0.05, h - 0.038, z + t / 2 - 0.05, r=0.003)
    for sx in (-1, 1):
        for sz in (-1, 1):
            px, pz = x + sx * (b / 2 - 0.07), z + sz * (t / 2 - 0.07)
            kiste(dunkel, px - 0.036, h - 0.19, pz - 0.036, px + 0.036, h - 0.038, pz + 0.036, r=0.004)
            dreh(dunkel, [(0.02, 0), (0.028, 0.03), (0.02, 0.06), (0.026, 0.12), (0.036, h - 0.34), (0.022, h - 0.27), (0.036, h - 0.24), (0.03, h - 0.19)], px, 0, pz, 12)
    for i in range(schub):
        w_ = (b - 0.3) / schub
        a = x - b / 2 + 0.15 + i * w_
        for s in (1, -1):
            zz = z + s * (t / 2 - 0.05)
            kiste(holz, a + 0.02, h - 0.155, zz - 0.008, a + w_ - 0.02, h - 0.055, zz + 0.008, r=0.004)
            kugel('messing', 0.014, a + w_ / 2, h - 0.105, zz + s * 0.018, seg=8, ringe=5)


def sessel(x, z, grad, mat, dunkel, fuss='h_nuss_d', knoepfe='messing'):
    """Clubsessel wie M.sessel (Grundfläche 0,86 × 0,8), Sitz 0,42."""
    with gruppe((x, 0, z), grad):
        for sx in (-0.3, 0.3):
            for sz in (-0.29, 0.29):
                dreh(fuss, [(0.018, 0), (0.028, 0.12)], x + sx, 0, z + sz, 8)
        polster(mat, x - 0.38, 0.11, z - 0.36, x + 0.38, 0.30, z + 0.35, r=0.035, wulst=0.004, fein=1)
        polster(mat, x - 0.255, 0.28, z - 0.22, x + 0.255, 0.44, z + 0.375, r=0.05, wulst=0.022)
        with gruppe((x, 0.36, z - 0.24), -9, 'x'):
            polster(mat, x - 0.33, 0.30, z - 0.38, x + 0.33, 0.92, z - 0.2, r=0.07, wulst=0.018, fein=4)
            for r_ in range(2):
                for c in range(4 - r_):
                    kugel(knoepfe, 0.013, x - 0.21 + c * 0.14 + r_ * 0.07, 0.62 + r_ * 0.13, z - 0.184, seg=6, ringe=4)
        for s in (-1, 1):
            polster(mat, x + s * 0.255, 0.12, z - 0.34, x + s * 0.40, 0.56, z + 0.34, r=0.03, wulst=0.004, fein=2)
            schlauch(mat, [(x + s * 0.33, 0.555, z - 0.33, 0.07), (x + s * 0.33, 0.555, z + 0.33, 0.082), (x + s * 0.33, 0.555, z + 0.355, 0.074)], seg=12)
            dreh_x = x + s * 0.33
            kugel(knoepfe, 0.02, dreh_x, 0.555, z + 0.358, seg=8, ringe=5)


def podium_rund(x, z, r, h, mat='k_marmor'):
    dreh(mat, [(r - 0.03, 0), (r - 0.03, h - 0.05), (r, h - 0.03), (r, h - 0.006), (r - 0.006, h)], x, 0, z, 44, scharf=30)
    dreh('messing', [(r - 0.026, 0.0), (r - 0.026, 0.02), (r - 0.031, 0.024)], x, 0, z, 44)
    dreh('messing', [(r - 0.024, h - 0.062), (r - 0.024, h - 0.05), (r - 0.031, h - 0.046)], x, 0, z, 44)


def kabine(x, z, grad, holz, holz_d, samt, seite=1, b=1.1, t=1.1, H=2.3):
    """Umkleidekabine, Öffnung nach +z; der Vorhang kommt von der App (M.kabine)."""
    with gruppe((x, 0, z), grad):
        x1, x2, z1, z2 = x - b / 2, x + b / 2, z - t / 2, z + t / 2
        kiste(holz, x1 + 0.02, 0, z1, x2 - 0.02, H - 0.08, z1 + 0.025, r=0)
        for a, c in ((x1, x1 + 0.03), (x2 - 0.03, x2)):
            kiste(holz, a, 0, z1, c, H - 0.08, z2 - 0.05, r=0)
        for a in (x1, x2 - 0.07):                                  # Pilaster
            kiste(holz_d, a, 0, z2 - 0.07, a + 0.07, H - 0.08, z2, r=0.006)
            kiste(holz_d, a - 0.004, 0, z2 - 0.074, a + 0.074, 0.13, z2 + 0.008, r=0.004)
            kiste('messing', a + 0.026, 0.3, z2 - 0.002, a + 0.044, H - 0.5, z2 + 0.004, r=0)
        kiste(holz_d, x1, H - 0.30, z2 - 0.03, x2, H - 0.08, z2, r=0.004)
        kiste('messing', x1 + 0.08, H - 0.20, z2 - 0.002, x2 - 0.08, H - 0.185, z2 + 0.004, r=0)
        kiste(holz_d, x1 - 0.02, H - 0.08, z1, x2 + 0.02, H - 0.03, z2 + 0.03, r=0.008)
        kiste(holz, x1 - 0.035, H - 0.03, z1, x2 + 0.035, H, z2 + 0.05, r=0.008)
        kiste('messing', x1 - 0.036, H - 0.034, z2 + 0.045, x2 + 0.036, H - 0.026, z2 + 0.054, r=0)
        rohr('messing', [(x1 + 0.03, H - 0.31, z2 - 0.05), (x2 - 0.03, H - 0.31, z2 - 0.05)], 0.011, seg=8)
        kiste(samt, x1 + 0.03, 0, z1 + 0.03, x2 - 0.03, 0.012, z2 - 0.02, r=0)
        hx = x - b * 0.2 * seite; hz = z - t * 0.2                   # Hocker
        polster(samt, hx - 0.19, 0.36, hz - 0.17, hx + 0.19, 0.46, hz + 0.17, r=0.04, wulst=0.014)
        for sx in (-0.14, 0.14):
            for sz in (-0.12, 0.12):
                dreh(holz_d, [(0.013, 0), (0.019, 0.37)], hx + sx, 0, hz + sz, 8)
        sx = x + b * 0.2 * seite                                    # Spiegel
        kiste('messing', sx - 0.23, 0.5, z1 + 0.025, sx + 0.23, 1.8, z1 + 0.045, r=0.006)
        kiste('spiegel', sx - 0.205, 0.525, z1 + 0.04, sx + 0.205, 1.775, z1 + 0.047, r=0)
        for a in (-0.1, 0.1):
            rohr('messing', [(hx + a, 1.62, z1 + 0.02), (hx + a, 1.6, z1 + 0.09), (hx + a, 1.65, z1 + 0.11)], 0.007, seg=6)
        kiste('messing', hx - 0.15, 1.59, z1 + 0.025, hx + 0.15, 1.65, z1 + 0.035, r=0.003)


def kasse(x, z, grad, holz, holz_d, br=1.8, t=0.7, h=0.98):
    with gruppe((x, 0, z), grad):
        x1, x2, zv = x - br / 2, x + br / 2, z + t / 2 - 0.04
        kiste(holz, x1, 0.1, z - t / 2 + 0.04, x2, h - 0.04, zv, r=0.004)
        kiste('k_eisen', x1 - 0.01, 0, z - t / 2 + 0.03, x2 + 0.01, 0.1, zv + 0.01, r=0.004)
        kiste('messing', x1 - 0.012, 0.1, z - t / 2 + 0.028, x2 + 0.012, 0.114, zv + 0.012, r=0)
        n = 3
        for i in range(n):
            a, c = x1 + br / n * i + 0.06, x1 + br / n * (i + 1) - 0.06
            for q in ((a, 0.18, c, 0.22), (a, h - 0.22, c, h - 0.18), (a, 0.22, a + 0.04, h - 0.22), (c - 0.04, 0.22, c, h - 0.22)):
                kiste(holz_d, q[0], q[1], zv - 0.002, q[2], q[3], zv + 0.02, r=0.005)
            kiste('messing', a + 0.05, 0.235, zv - 0.002, c - 0.05, 0.243, zv + 0.006, r=0)
            kiste('messing', a + 0.05, h - 0.243, zv - 0.002, c - 0.05, h - 0.235, zv + 0.006, r=0)
        for i in range(n + 1):
            px = x1 + br / n * i
            rohr(holz_d, [(px, 0.114, zv), (px, h - 0.06, zv)], 0.02, seg=8)
        kiste(holz_d, x1 - 0.03, h - 0.075, z - t / 2, x2 + 0.03, h - 0.036, z + t / 2 + 0.01, r=0.008)
        kiste('k_marmor', x1 - 0.05, h - 0.036, z - t / 2 - 0.02, x2 + 0.05, h, z + t / 2 + 0.04, r=0.01, seg=2)
        mx, mz = x - br * 0.28, z - 0.06                             # Bildschirm: Rückseite zu den Kunden
        with gruppe((mx, 0, mz), 180 + 9):
            kiste('k_eisen', mx - 0.18, h + 0.13, mz - 0.012, mx + 0.18, h + 0.37, mz + 0.012, r=0.006)
            bild('monitor', (mx - 0.165, h + 0.145, mz + 0.0135), (mx + 0.165, h + 0.145, mz + 0.0135), (mx + 0.165, h + 0.355, mz + 0.0135), (mx - 0.165, h + 0.355, mz + 0.0135))
            dreh('k_eisen', [(0.1, 0), (0.1, 0.008), (0.016, 0.02), (0.014, 0.16)], mx, h, mz, 14)
        tx, tz = x + br * 0.3, z + t * 0.22
        with gruppe((tx, 0, tz), -12):
            kiste('k_eisen', tx - 0.05, h, tz - 0.075, tx + 0.05, h + 0.022, tz + 0.075, r=0.006)
            bild('terminal', (tx - 0.043, h + 0.0235, tz + 0.067), (tx + 0.043, h + 0.0235, tz + 0.067), (tx + 0.043, h + 0.0235, tz - 0.067), (tx - 0.043, h + 0.0235, tz - 0.067))
        dx = x - br * 0.05
        kiste('k_eisen', dx - 0.09, h, z - 0.17, dx + 0.09, h + 0.075, z - 0.03, r=0.01)
        kiste('k_glasur', dx - 0.04, h + 0.07, z - 0.06, dx + 0.04, h + 0.12, z - 0.056, r=0)
        gx, gz = x + br * 0.12, z + t * 0.2
        dreh('messing', [(0.042, 0), (0.042, 0.008), (0.034, 0.024), (0.016, 0.036), (0.005, 0.04), (0.006, 0.05), (0, 0.052)], gx, h, gz, 16)
        tuete(x - br * 0.43, h, z + 0.05, grad=6); tuete(x - br * 0.35, h, z - 0.02, grad=-9)


def teppich(feld, x, z, b, t, h=0.012):
    kiste('k_leinen', x - b / 2, 0, z - t / 2, x + b / 2, h - 0.001, z + t / 2, r=0)
    flach(feld, x, h, z, b, t)


def saeule(x, z, r, h, mat='k_marmor'):
    kiste('k_stuck', x - r * 1.35, 0, z - r * 1.35, x + r * 1.35, 0.14, z + r * 1.35, r=0.01)
    dreh('messing', [(r * 1.28, 0.14), (r * 1.32, 0.17), (r * 1.25, 0.2), (r * 1.08, 0.23), (r * 1.12, 0.26), (r * 1.0, 0.28)], x, 0, z, 26, scharf=80)
    dreh(mat, [(r, 0.27), (r * 1.0, h * 0.35), (r * 0.88, h - 0.42)], x, 0, z, 26, scharf=80)
    dreh('messing', [(r * 0.92, h - 0.44), (r * 0.98, h - 0.42), (r * 0.92, h - 0.4)], x, 0, z, 26, offen=True)
    dreh('k_stuck', [(r * 0.88, h - 0.42), (r * 0.92, h - 0.3), (r * 1.05, h - 0.18), (r * 1.3, h - 0.1)], x, 0, z, 26, scharf=80)
    for i in range(12):                                             # Akanthusblätter
        a = i * PI / 6
        with gruppe((x, 0, z), math.degrees(a)):
            schlauch('k_stuck', [(x, h - 0.40, z + r * 0.9, 0.035), (x, h - 0.28, z + r * 0.98, 0.045), (x, h - 0.19, z + r * 1.16, 0.034), (x, h - 0.2, z + r * 1.26, 0.014)], seg=6, flach=0.45)
    kiste('k_stuck', x - r * 1.4, h - 0.1, z - r * 1.4, x + r * 1.4, h, z + r * 1.4, r=0.01)


def palme(x, z, h=1.5, topf='k_glasur', band='messing'):
    dreh(topf, [(0.17, 0), (0.2, 0.03), (0.235, 0.3), (0.25, 0.36), (0.235, 0.36), (0.225, 0.33)], x, 0, z, 22, offen=True, scharf=60)
    dreh('h_nuss_d', [(0.23, 0.325), (0, 0.33)], x, 0, z, 16)
    dreh(band, [(0.2405, 0.28), (0.2445, 0.3)], x, 0, z, 22, offen=True)
    for i in range(3):
        a = i * 2.1
        rohr('h_nuss', [(x + 0.04 * math.sin(a), 0.32, z + 0.04 * math.cos(a)), (x + 0.07 * math.sin(a), h * 0.55, z + 0.07 * math.cos(a))], 0.013, seg=6)
    for i in range(26):
        a, y = i * 137.5, 0.45 + (h - 0.72) * (i / 26) ** 0.8
        blatt(x + 0.05 * math.sin(math.radians(a)), y, z + 0.05 * math.cos(math.radians(a)), a, 0.42 - 0.12 * (i / 26), 0.13, 0.95, 0.75, mat='k_blatt', teile=5)


def strauss(x, y, z, s=1.0, vase='k_glasur'):
    dreh(vase, [(0.03 * s, 0), (0.055 * s, 0.04 * s), (0.05 * s, 0.1 * s), (0.028 * s, 0.15 * s), (0.036 * s, 0.18 * s)], x, y, z, 16, offen=True, scharf=80)
    for i in range(9):
        a, r, hh = i * 2.4, (0.02 + 0.011 * i ** 0.9) * s, (0.33 - 0.012 * i) * s
        px, pz = x + r * math.sin(a), z + r * math.cos(a)
        rohr('k_blatt', [(x, y + 0.15 * s, z), (px, y + hh, pz)], 0.003 * s, seg=4)
        dreh('k_bluete' if i % 3 else 't_weiss', [(0.008 * s, -0.01 * s), (0.03 * s, 0.006 * s), (0.034 * s, 0.026 * s), (0.02 * s, 0.032 * s), (0.012 * s, 0.022 * s)], px, y + hh, pz, 8, offen=True, scharf=80)
    for i in range(6):
        blatt(x, y + 0.16 * s, z, i * 60 + 20, 0.17 * s, 0.05 * s, 0.7, 0.8, mat='k_blatt', teile=3)


def leuchter(x, z, y, decke, arme=5, r=0.3, kette='messing'):
    """Kronleuchter mit Milchglaskugeln: y = Mitte der Kugeln, decke = Höhe der Aufhängung."""
    rohr(kette, [(x, y + 0.2, z), (x, decke, z)], 0.008, seg=6)
    dreh('messing', [(0, -0.16), (0.02, -0.14), (0.012, -0.11), (0.05, -0.07), (0.055, -0.03), (0.02, 0.02), (0.022, 0.12), (0.045, 0.16), (0.012, 0.21)], x, y, z, 14, scharf=70)
    for i in range(arme):
        a = 2 * PI * i / arme + 0.3
        s, c = math.sin(a), math.cos(a)
        rohr('messing', [(x + s * 0.04, y - 0.05, z + c * 0.04), (x + s * r * 0.6, y - 0.15, z + c * r * 0.6), (x + s * r, y - 0.09, z + c * r)], 0.009, seg=6, rund=0.08)
        dreh('messing', [(0.02, -0.1), (0.05, -0.075), (0.045, -0.06)], x + s * r, y, z + c * r, 10)
        kugel('k_kugel', 0.082, x + s * r, y, z + c * r, seg=14, ringe=8)


def uhr(x, y, z, r, grad=0):
    """Wanduhr, Rücken bei z, Blick nach Süden."""
    with gruppe((x, 0, z), grad):
        seg = 32
        bm = bmesh.new(); lage = bm.loops.layers.uv.new('bild')
        v = [bm.verts.new((x + r * math.cos(2 * PI * i / seg), y + r * math.sin(2 * PI * i / seg), z + 0.035)) for i in range(seg)]
        f = bm.faces.new(v)
        for l in f.loops:
            l[lage].uv = uv('uhr', 0.5 + (l.vert.co.x - x) / (2 * r), 0.5 + (l.vert.co.y - y) / (2 * r))
        fertig(bm, 'k_bilder', uv='fertig')
        pts = [(x + (r + 0.012) * math.cos(2 * PI * i / seg), y + (r + 0.012) * math.sin(2 * PI * i / seg), z + 0.03) for i in range(seg + 1)]
        rohr('messing', pts, 0.028, seg=8)


# ================================================================== Wand, Front, Dach (für beide Läden gleich)
X1, X2, Z1, Z2, H = -8.5, 8.5, -6.5, 6.5, 4.6
IX1, IX2, IZ1, IZ2 = -8.44, 8.44, -6.44, 6.275


def an_wand(wand):
    """Zusammenhang zum Bauen: im Kasten entlang x (a) mit Wandfläche z = 0 bauen → landet an der Wand N/O/W."""
    return {'N': lambda a: (a, IZ1), 'O': lambda a: (IX2, a), 'W': lambda a: (IX1, a)}[wand]


def wandteil(mat, wand, a1, a2, y1, y2, d1, d2, r=0.0, **kw):
    a1, a2 = sorted((a1, a2))
    if wand == 'N':
        return kiste(mat, a1, y1, IZ1 + d1, a2, y2, IZ1 + d2, r=r, **kw)
    if wand == 'O':
        return kiste(mat, IX2 - d2, y1, a1, IX2 - d1, y2, a2, r=r, **kw)
    return kiste(mat, IX1 + d1, y1, a1, IX1 + d2, y2, a2, r=r, **kw)


def wandrahmen(mat, wand, a1, a2, y1, y2, b=0.035, d=0.022, r=0.007):
    for q in ((a1, a2, y1, y1 + b), (a1, a2, y2 - b, y2), (a1, a1 + b, y1 + b, y2 - b), (a2 - b, a2, y1 + b, y2 - b)):
        wandteil(mat, wand, *q, -0.004, d, r=r)


def bogen(a, b, yS, bh, n=18):
    c, h = (a + b) / 2, (b - a) / 2
    return [(c + h * math.cos(PI * i / n), yS + bh * math.sin(PI * i / n)) for i in range(n + 1)]


def oeffnung(a, b, tuer=False):
    top = H * 0.74 + (0.15 if tuer else 0)
    bh = min((b - a) * 0.42, 1.1)
    return dict(a=a, b=b, y0=0.0 if tuer else 0.7, yS=top - bh, bh=bh, top=top, tuer=tuer)


def front(tuer, fenster, rahmen='messing'):
    """Südwand aus Sandstein mit Bogenfenstern und Tür; Maße wie M.gumFront."""
    zi, za = IZ2, 6.725
    O = [oeffnung(*f) for f in fenster] + [oeffnung(*tuer, True)]
    bm = bmesh.new()
    kanten = []

    def zug(pts):
        v = [bm.verts.new((x, y, zi)) for x, y in pts]
        kanten.extend(bm.edges.new((v[i], v[(i + 1) % len(v)])) for i in range(len(v)))
    zug([(X1, 0), *[p for o in sorted(O, key=lambda q: q['a']) if o['tuer'] for p in ((o['a'], 0), *reversed(bogen(o['a'], o['b'], o['yS'], o['bh'])), (o['b'], 0))], (X2, 0), (X2, H), (X1, H)])
    for o in O:
        if not o['tuer']:
            zug([(o['a'], o['y0']), (o['b'], o['y0'])] + bogen(o['a'], o['b'], o['yS'], o['bh']))
    bmesh.ops.triangle_fill(bm, use_beauty=True, use_dissolve=False, edges=kanten)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()
    if sum(f.normal.z for f in bm.faces) > 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    fertig(bm, 'k_stein')
    for o in O:
        a, b, zf = o['a'], o['b'], 6.45
        pts = bogen(a, b, o['yS'], o['bh'])
        rand = [(b, o['y0'])] + pts + [(a, o['y0'])]
        bm = bmesh.new()                                          # Laibung
        v = [[bm.verts.new((x, y, z)) for x, y in rand] for z in (zi, za)]
        for i in range(len(rand) - 1):
            bm.faces.new((v[0][i], v[0][i + 1], v[1][i + 1], v[1][i]))
        c = Vector(((a + b) / 2, (o['y0'] + o['top']) / 2, (zi + za) / 2)); bm.normal_update()
        if sum((c - f.calc_center_median()).dot(f.normal) for f in bm.faces) < 0:
            bmesh.ops.reverse_faces(bm, faces=bm.faces)
        fertig(bm, 'k_stein', scharf=50)
        # Bogensteine als Gewände auf der Innenseite
        bh2 = o['bh']; cx, hw = (a + b) / 2, (b - a) / 2
        aussen = [(cx + (hw + 0.14) * math.cos(PI * i / 18), o['yS'] + (bh2 + 0.14) * math.sin(PI * i / 18)) for i in range(19)]
        innen = [(x, y) for x, y in pts]
        p1 = [(b, o['y0'])] + innen + [(a, o['y0'])]; p2 = [(b + 0.14, o['y0'])] + aussen + [(a - 0.14, o['y0'])]
        bm = bmesh.new()
        L = [[bm.verts.new((x, y, z)) for x, y in p] for p, z in ((p1, zi), (p1, zi - 0.03), (p2, zi - 0.03), (p2, zi))]
        for p, q in zip(L, L[1:]):
            for i in range(len(p1) - 1):
                bm.faces.new((p[i], p[i + 1], q[i + 1], q[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update()
        if sum(f.normal.z * f.calc_area() for f in bm.faces if abs(f.normal.z) > 0.9) > 0:
            bmesh.ops.reverse_faces(bm, faces=bm.faces)
        fertig(bm, 'k_stuck', scharf=40)
        # Messing: Bogen, Pfosten, Sprossen
        rohr(rahmen, [(b - 0.02, o['y0'] + 0.01, zf)] + [(x + (0.02 if x < cx else -0.02), y - 0.015, zf) for x, y in pts] + [(a + 0.02, o['y0'] + 0.01, zf)], 0.026, seg=6)
        kiste(rahmen, a, o['yS'] - 0.02, zf - 0.02, b, o['yS'] + 0.02, zf + 0.02, r=0)
        n = max(2, round((b - a) / 1.0))
        for i in range(1, n):
            x = a + (b - a) * i / n
            oben = o['yS'] + bh2 * math.sqrt(max(0, 1 - ((x - cx) / hw) ** 2))
            kiste(rahmen, x - 0.012, o['yS'] if o['tuer'] else o['y0'], zf - 0.015, x + 0.012, oben, zf + 0.015, r=0)
        if not o['tuer']:
            kiste('k_marmor', a - 0.1, o['y0'] - 0.045, zi - 0.09, b + 0.1, o['y0'] + 0.004, za, r=0.01)      # Fensterbank


def dach(x1, x2, z1, z2, rise=1.7, abstand=2.4, stahl='k_stahl'):
    """Glastonne: leuchtender Himmel, Stahlbögen, Pfetten, feine Sprossen."""
    cx, hw = (x1 + x2) / 2, (x2 - x1) / 2
    P = lambda t, d=0.0: (cx + (hw - d) * math.cos(PI - PI * t), H + (rise - d) * math.sin(PI * t))
    n = 28
    bm = bmesh.new(); v = [[bm.verts.new((*P(i / n), z)) for i in range(n + 1)] for z in (z1, z2)]
    for i in range(n):
        bm.faces.new((v[0][i], v[0][i + 1], v[1][i + 1], v[1][i]))
    bm.normal_update()
    if sum(f.normal.y for f in bm.faces) > 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    fertig(bm, 'k_himmel')
    N = max(2, round((z2 - z1) / abstand))
    for k in range(N + 1):
        z = z1 + (z2 - z1) * k / N
        rohr(stahl, [(*P(i / n, 0.07), z) for i in range(n + 1)], 0.042, seg=6)
        if k < N:                                                 # zwei feine Zwischenbögen
            for q in (1, 2):
                zz = z + (z2 - z1) / N * q / 3
                rohr(stahl, [(*P(i / n, 0.025), zz) for i in range(n + 1)], 0.014, seg=4)
    for i in range(1, 14):
        x, y = P(i / 14, 0.045)
        kiste(stahl, x - 0.018, y - 0.018, z1, x + 0.018, y + 0.018, z2, r=0)


def giebel(z, blick, x1, x2, rise=1.7, mat='k_stuck', y0=H):
    cx, hw = (x1 + x2) / 2, (x2 - x1) / 2
    bm = bmesh.new()
    pts = [(cx + hw * math.cos(PI * i / 32), H + rise * math.sin(PI * i / 32)) for i in range(33)]
    f = bm.faces.new([bm.verts.new((x, y, z)) for x, y in pts])
    bm.normal_update()
    if f.normal.z * blick < 0:
        bmesh.ops.reverse_faces(bm, faces=[f])
    fertig(bm, mat)
    rohr('messing', [(cx + (hw - 0.45) * math.cos(PI * i / 24), H + 0.12 + (rise - 0.45) * math.sin(PI * i / 24), z + blick * 0.01) for i in range(25)], 0.018, seg=5)


def gesims(x1, z1, x2, z2, innen=True, y=H, mat='k_stuck'):
    """Umlaufendes Gesims mit Zahnschnitt an den vier Wänden, y = Oberkante."""
    for h1, h2, t in ((0.0, 0.07, 0.22), (0.07, 0.13, 0.16), (0.21, 0.27, 0.07)):
        kiste(mat, x1, y - h2, z1, x2, y - h1, z1 + t, r=0.008); kiste(mat, x1, y - h2, z2 - t, x2, y - h1, z2, r=0.008)
        kiste(mat, x1, y - h2, z1 + t, x1 + t, y - h1, z2 - t, r=0.008); kiste(mat, x2 - t, y - h2, z1 + t, x2, y - h1, z2 - t, r=0.008)
    for a1, a2, fest, laengs, s in ((x1, x2, z1, 'x', 1), (x1, x2, z2, 'x', -1), (z1, z2, x1, 'z', 1), (z1, z2, x2, 'z', -1)):
        k = int((a2 - a1 - 0.3) / 0.16)
        for i in range(k):
            a = a1 + 0.2 + i * 0.16
            q = (a, y - 0.2, fest, a + 0.075, y - 0.13, fest + s * 0.12) if laengs == 'x' else (fest, y - 0.2, a, fest + s * 0.12, y - 0.13, a + 0.075)
            kiste(mat, *q, r=0)


def nische(x1, x2, z, y_stange, lack, rueck, tiefe=0.54, oben=2.12, holz_d=None):
    """Kleiderschrank ohne Türen um eine Wandstange: Wangen, Rückwand, Leuchtleiste, Bord mit Gesims. z = Wandfläche."""
    d = holz_d or lack
    kiste(rueck, x1 + 0.04, 0.12, z + 0.002, x2 - 0.04, oben - 0.05, z + 0.02, r=0)
    kiste(d, x1, 0, z, x2, 0.12, z + tiefe - 0.04, r=0.005)
    kiste(lack, x1 + 0.05, 0.12, z + 0.02, x2 - 0.05, 0.135, z + tiefe - 0.03, r=0)
    for a in (x1, x2 - 0.05):
        kiste(lack, a, 0.12, z, a + 0.05, oben, z + tiefe, r=0.004)
        kiste('messing', a + 0.017, 0.25, z + tiefe - 0.001, a + 0.033, oben - 0.12, z + tiefe + 0.004, r=0)
    kiste(lack, x1, oben - 0.05, z, x2, oben, z + tiefe, r=0.004)
    kiste(lack, x1 + 0.05, oben - 0.11, z + tiefe - 0.03, x2 - 0.05, oben - 0.05, z + tiefe, r=0.003)
    kiste(lack, x1 - 0.03, oben, z, x2 + 0.03, oben + 0.045, z + tiefe + 0.04, r=0.012, seg=2)
    kiste('messing', x1 - 0.031, oben - 0.006, z + tiefe + 0.001, x2 + 0.031, oben + 0.003, z + tiefe + 0.012, r=0)
    kiste('k_led', x1 + 0.1, oben - 0.062, z + tiefe - 0.10, x2 - 0.1, oben - 0.052, z + tiefe - 0.06, r=0)


def wandlampe(wand, a, y, arme=2):
    """Zweiarmige Messingleuchte mit Milchglaskugeln."""
    x, z = an_wand(wand)(a)
    with gruppe((x, 0, z), {'N': 0, 'O': -90, 'W': 90}[wand]):
        kiste('messing', x - 0.035, y - 0.13, z - 0.002, x + 0.035, y + 0.1, z + 0.024, r=0.008)
        for s in (-1, 1):
            rohr('messing', [(x, y - 0.05, z + 0.02), (x + s * 0.06, y - 0.1, z + 0.08), (x + s * 0.12, y - 0.06, z + 0.11), (x + s * 0.12, y + 0.0, z + 0.11)], 0.007, seg=6, rund=0.04)
            dreh('messing', [(0.012, -0.01), (0.035, 0.008), (0.03, 0.02)], x + s * 0.12, y, z + 0.11, 10)
            kugel('k_kugel', 0.055, x + s * 0.12, y + 0.06, z + 0.11, seg=12, ringe=7)


def ballen(mat, x, y, z1, z2, r):
    """Liegender Stoffballen entlang z, Stirnseite mit Pappkern."""
    schlauch(mat, [(x, y + r, z1, r), (x, y + r, z2 - 0.012, r), (x, y + r, z2, r * 0.94)], seg=14)
    schlauch('k_leinen', [(x, y + r, z2 - 0.01, r * 0.3), (x, y + r, z2 + 0.012, r * 0.3)], seg=8)
    kiste(mat, x + r * 0.55, y + r * 0.2, z1, x + r * 1.0, y + r * 0.32, z2 - 0.004, r=0.003)


def krawatte(mat, x, y, z, grad=0, l=0.44, liegend=False):
    """Gebundene Krawatte, Knoten oben bei y, Schauseite +z."""
    with gruppe((x, y, z), grad):
        bm = bmesh.new()
        p = [(-0.017, 0), (0.017, 0), (0.012, -0.035), (0.02, -0.12), (0.036, -l + 0.05), (0, -l), (-0.036, -l + 0.05), (-0.02, -0.12), (-0.012, -0.035)]
        v = [[bm.verts.new((x + a, y + b, z + q)) for a, b in p] for q in (-0.004, 0.006)]
        n = len(p)
        bm.faces.new(v[1]); bm.faces.new(v[0])
        for i in range(n):
            bm.faces.new((v[0][i], v[0][(i + 1) % n], v[1][(i + 1) % n], v[1][i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        fertig(bm, mat, scharf=30)


def guertel_rolle(mat, x, y, z, grad=0, r=0.055, h=0.035):
    with gruppe((x, 0, z), grad):
        for q in (r, r * 0.72, r * 0.44):
            dreh(mat, [(q - 0.005, 0), (q, 0.001), (q, h), (q - 0.005, h), (q - 0.0052, 0.004)], x, y, z, 20, scharf=30, offen=True)
        kiste('messing', x - 0.02, y + 0.002, z + r + 0.001, x + 0.02, y + h - 0.002, z + r + 0.008, r=0.003)
