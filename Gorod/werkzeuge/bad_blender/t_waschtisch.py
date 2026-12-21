"""Teile-Skript „Waschtisch“ des Bades (Plan `bad`): Doppelwaschtisch an der Ostwand (x 3,8).

Unterschrank aus Eiche (wandhängend, zwei Fronten mit durchgehender Griffmulde) x 3,27 … 3,8, y 0,12 … 0,82, z −2,35 … −0,45;
Steinplatte y 0,82 … 0,86 mit zwei ovalen, echt eingelassenen Becken (Mitte x 3,5, z −1,85 / −0,95), zwei Einhebel-Armaturen
bei x 3,72; Spiegel mit schmalem Chromrahmen, Lichtleiste darüber, Glasablage (Oberkante genau y 1,0) mit Chromhaltern;
Handtuch an der Hakenstange, Föhn im Halter mit Kabel zur Steckdose, Badematte.

Abweichung von den Lagen: das Handtuch ist 11 cm breit (z −0,31 … −0,2), damit das Föhnkabel an ihm vorbei zur Steckdose
(z −0,38 … −0,3) kommt. Platte oben liegt genau bei y 0,86, Glasablage oben genau bei y 1,0.
"""
import math

import bmesh

from werkstatt import *  # noqa: F403
from werkstatt import fertig, material, polster, rohr, kiste, zylinder, dreh, kugel

PLATTE = 0.86            # Oberkante Steinplatte
ABLAGE = 1.0             # Oberkante Glasablage
XW = 3.8                 # Ostwand
ZN, ZS = -2.35, -0.45    # Nord- und Südende des Waschtischs
BECKEN = ((3.5, -1.85), (3.5, -0.95))     # Mitten der Becken
AX, AZ = 0.18, 0.21                       # Halbachsen der Ovale (x, z)


def _stoffe():
    """Ein eigenes Material: der Föhn (kräftiges Rot, lackiert)."""
    material('bw_foehn', '#d4465a', glanz=0.8, rau=0.25)


# ------------------------------------------------------------------ Hilfen
def _flaeche(bm, verts, soll):
    """Fläche anlegen und so drehen, dass ihre Vorderseite etwa nach `soll` zeigt."""
    f = bm.faces.new(verts)
    f.normal_update()
    if sum(a * b for a, b in zip(f.normal, soll)) < 0:
        f.normal_flip()
    return f


def _oval(cx, cz, s, y, n):
    return [(cx + AX * s * math.cos(2 * math.pi * k / n), y, cz + AZ * s * math.sin(2 * math.pi * k / n)) for k in range(n)]


# ------------------------------------------------------------------ Unterschrank
def unterschrank():
    """Wandhängender Korpus aus Eiche: Boden, Seiten, dunkle Rückwand hinter den Fugen, zwei Fronten mit Griffmulde."""
    x0, x1 = 3.27, XW
    kiste('b_eiche', 3.305, 0.12, ZN, x1, 0.14, ZS, r=0)                         # Boden
    kiste('b_eiche', 3.305, 0.14, ZN, x1, 0.82, ZN + 0.02, r=0)                  # Seiten (Nord, Süd)
    kiste('b_eiche', 3.305, 0.14, ZS - 0.02, x1, 0.82, ZS, r=0)
    kiste('dunkel', 3.29, 0.125, ZN + 0.007, 3.31, 0.82, ZS - 0.007, r=0)        # Schattenfläche hinter den Fugen
    for za, zb in ((ZN + 0.003, -1.402), (-1.398, ZS - 0.003)):
        kiste('b_eiche', x0, 0.12, za, 3.30, 0.775, zb, r=0.003)                 # untere Front
        kiste('b_eiche', x0, 0.795, za, 3.30, 0.817, zb, r=0.003)                # oberer Streifen, darunter die Griffmulde
        kiste('dunkel', 3.285, 0.776, za + 0.004, 3.292, 0.794, zb - 0.004, r=0)  # Tiefe der Mulde


# ------------------------------------------------------------------ Platte mit Beckenausschnitten
def platte():
    """Steinplatte: Oberseite mit zwei ovalen Löchern, Vorder- und Stirnseiten. Unterseite fehlt (liegt auf dem Schrank)."""
    bm = bmesh.new()
    xa, xb = 3.25, XW
    N = 28
    zellen = ((ZN, -1.4, BECKEN[0]), (-1.4, ZS, BECKEN[1]))
    for z1, z2, (cx, cz) in zellen:
        ring = [bm.verts.new(p) for p in _oval(cx, cz, 1.0, PLATTE, N)]
        eck = [(xa, z1), (xb, z1), (xb, z2), (xa, z2)]
        winkel = lambda px, pz: math.atan2(pz - cz, px - cx) % (2 * math.pi)
        rand = []
        for k in range(N):
            w = 2 * math.pi * k / N
            dx, dz = math.cos(w), math.sin(w)
            t = min(((xb if dx > 0 else xa) - cx) / dx if dx else 9, ((z2 if dz > 0 else z1) - cz) / dz if dz else 9)
            rand.append(bm.verts.new((cx + dx * t, PLATTE, cz + dz * t)))
        ecken = {e: bm.verts.new((e[0], PLATTE, e[1])) for e in eck}
        for k in range(N):
            j = (k + 1) % N
            w0, w1 = 2 * math.pi * k / N, 2 * math.pi * (k + 1) / N
            zw = [ecken[e] for e in eck if w0 < winkel(*e) < w1] if k + 1 < N else \
                 [ecken[e] for e in eck if winkel(*e) > w0 or winkel(*e) < 1e-9]
            _flaeche(bm, [ring[k], rand[k], *zw, rand[j], ring[j]], (0, 1, 0))
    top = lambda x, z: bm.verts.new((x, PLATTE, z))
    bot = lambda x, z: bm.verts.new((x, PLATTE - 0.04, z))
    _flaeche(bm, [bot(xa, ZN), bot(xa, ZS), top(xa, ZS), top(xa, ZN)], (-1, 0, 0))     # Vorderkante
    _flaeche(bm, [bot(xa, ZN), top(xa, ZN), top(xb, ZN), bot(xb, ZN)], (0, 0, -1))     # Nordstirn
    _flaeche(bm, [bot(xa, ZS), bot(xb, ZS), top(xb, ZS), top(xa, ZS)], (0, 0, 1))      # Südstirn
    fertig(bm, 'b_stein', scharf=80)


def becken(cx, cz):
    """Ovale Mulde: senkrechter Rand unter der Plattenoberkante, dann gerundet zum Ablauf. Man sieht hinein."""
    bm = bmesh.new()
    N = 28
    profil = [(1.0, PLATTE), (1.0, 0.835), (0.93, 0.79), (0.8, 0.752), (0.58, 0.727), (0.32, 0.714), (0.0, 0.712)]
    ringe = []
    for s, y in profil:
        if s == 0:
            ringe.append([bm.verts.new((cx, y, cz))])
        else:
            ringe.append([bm.verts.new(p) for p in _oval(cx, cz, s, y, N)])
    for a, b in zip(ringe, ringe[1:]):
        for k in range(N):
            j = (k + 1) % N
            v = list(dict.fromkeys([a[k % len(a)], a[j % len(a)], b[j % len(b)], b[k % len(b)]]))
            if len(v) < 3:
                continue
            m = [sum(p.co[i] for p in v) / len(v) for i in range(3)]
            _flaeche(bm, v, (cx - m[0], 0.95 - m[1], cz - m[2]))                     # Vorderseite nach innen / oben
    fertig(bm, 'b_keramik', scharf=60)
    zylinder('chrom', 0.021, 0.007, cx, 0.711, cz, seg=12, fase=0.002)               # Ablauf
    zylinder('dunkel', 0.012, 0.004, cx, 0.716, cz, seg=8, fase=0.001)


# ------------------------------------------------------------------ Armaturen
def armatur(z):
    """Einhebelmischer hinter dem Becken: Rosette, Körper, Auslauf nach Westen, Hebel zur Seite (x 3,66 … 3,78)."""
    x = 3.72
    zylinder('chrom', 0.03, 0.012, x, PLATTE + 0.001, z, seg=14, fase=0.003)
    zylinder('chrom', 0.019, 0.125, x, PLATTE + 0.012, z, seg=14, fase=0.004)
    rohr('chrom', [(x, 0.98, z), (x, 1.062, z), (x - 0.048, 1.062, z), (x - 0.054, 1.03, z)], 0.011, seg=10, rund=0.03)
    zylinder('chrom', 0.013, 0.022, x - 0.054, 1.012, z, seg=10, fase=0.002)           # Strahlregler
    rohr('chrom', [(x, 0.972, z + 0.012), (x, 0.99, z + 0.075)], 0.0065, seg=7)         # Hebel
    kugel('chrom', 0.0105, x, 0.991, z + 0.078, seg=8, ringe=5)


# ------------------------------------------------------------------ Spiegel, Licht, Ablage
def spiegel():
    """Spiegel direkt vor den Fliesen (Vorderfläche x 3,787), Chromrahmen 1,2 cm. Außenmaß y 1,05 … 1,85, z −2,25 … −0,55."""
    kiste('b_spiegel', 3.787, 1.062, -2.238, 3.795, 1.838, -0.562, r=0)
    kiste('chrom', 3.783, 1.05, -2.25, 3.797, 1.064, -0.55, r=0.001)                     # unten
    kiste('chrom', 3.783, 1.836, -2.25, 3.797, 1.85, -0.55, r=0.001)                     # oben
    kiste('chrom', 3.784, 1.064, -2.25, 3.797, 1.84, -2.236, r=0)                         # Seiten
    kiste('chrom', 3.784, 1.064, -0.564, 3.797, 1.84, -0.55, r=0)


def lichtleiste():
    """Leiste über dem Spiegel: Gehäuse, darunter leuchtender Streifen (x 3,7 … 3,8, y 1,88 … 1,94, z −2,15 … −0,65)."""
    kiste('chrom', 3.70, 1.88, -2.15, 3.797, 1.94, -0.65, r=0.004, seg=2)
    kiste('b_lampe', 3.71, 1.875, -2.13, 3.79, 1.884, -0.67, r=0)


def glasablage():
    """Glasplatte x 3,66 … 3,8, Oberkante genau y 1,0, auf drei Chromhaltern."""
    kiste('glas', 3.66, 0.98, -2.1, 3.798, ABLAGE, -0.7, r=0.001)
    for z in (-2.06, -1.4, -0.74):
        rohr('chrom', [(3.792, 0.95, z), (3.798, 0.95, z)], 0.02, seg=10)                # Wandrosette (liegt auf der Wand)
        kiste('chrom', 3.665, 0.962, z - 0.007, 3.795, 0.981, z + 0.007, r=0.001)        # Tragarm unter dem Glas
        kiste('chrom', 3.665, 0.981, z - 0.007, 3.672, 1.006, z + 0.007, r=0.001)        # Anschlag vorn (ragt 6 mm über das Glas)


# ------------------------------------------------------------------ Handtuch
def handtuch():
    """Handtuchstange mit zwei Haltern, Frotteetuch darüber gelegt (z −0,31 … −0,2, y 0,85 … 1,45)."""
    za, zb = -0.31, -0.20
    for z in (-0.32, -0.19):                                                              # Halter
        kiste('chrom', 3.755, 1.422, z - 0.006, 3.797, 1.438, z + 0.006, r=0.002)
    rohr('chrom', [(3.755, 1.43, -0.326), (3.755, 1.43, -0.184)], 0.0075, seg=8)          # Stange
    polster('b_frottee_rosa', 3.715, 0.85, za, 3.743, 1.44, zb, r=0.006, wulst=0.004, fein=2, ohne=('-y', '+y'))   # vordere Lage
    kiste('b_frottee_rosa', 3.768, 0.92, za, 3.782, 1.44, zb, r=0.003)                    # hintere Lage (kürzer)
    kiste('b_frottee_rosa', 3.715, 1.437, za, 3.782, 1.452, zb, r=0.006, seg=2)           # Umschlag über der Stange
    for y in (0.98, 1.04):                                                                # weiße Zierstreifen
        kiste('b_frottee_weiss', 3.707, y, za - 0.001, 3.7165, y + 0.035, zb + 0.001, r=0.001)


# ------------------------------------------------------------------ Föhn
def foehn():
    """Föhn im Wandhalter: Gehäuse waagrecht (Düse nach Westen, x 3,62 …), Griff steckt im Köcher; Kabel zur Steckdose."""
    zc, xg, yk = -0.30, 3.72, 1.72
    # Halter: Köcher mit Wandarm und Rosette
    dreh('chrom', [(0.0, 0.0), (0.03, 0.0), (0.03, 0.075), (0.0245, 0.075), (0.0245, 0.007), (0.0, 0.007)], xg, 1.5, zc, seg=14, offen=True)
    kiste('chrom', xg, 1.54, zc - 0.009, 3.795, 1.56, zc + 0.009, r=0.002)
    kiste('chrom', 3.791, 1.50, zc - 0.03, 3.797, 1.60, zc + 0.03, r=0.002)
    # Föhn
    rohr('bw_foehn', [(3.665, yk, zc), (3.776, yk, zc)], 0.05, seg=14)                    # Gehäuse
    rohr('chrom', [(3.700, yk, zc), (3.709, yk, zc)], 0.0525, seg=14)                     # Zierring
    rohr('dunkel', [(3.776, yk, zc), (3.786, yk, zc)], 0.04, seg=12)                       # Ansaugsieb hinten
    kiste('dunkel', 3.62, yk - 0.022, zc - 0.05, 3.668, yk + 0.022, zc + 0.05, r=0.004)    # Düse (Konzentrator)
    rohr('bw_foehn', [(xg, 1.508, zc), (xg, yk - 0.02, zc)], 0.019, seg=10)               # Griff
    kiste('weiss', xg - 0.024, 1.60, zc - 0.009, xg - 0.017, 1.64, zc + 0.009, r=0.001)    # Schalter
    # Kabel zum Stecker an der Steckdose
    rohr('weiss', [(xg, 1.50, zc), (xg, 1.47, zc - 0.025), (3.74, 1.34, -0.343), (3.77, 1.19, -0.345), (3.786, 1.145, -0.345)],
         0.0042, seg=6, rund=0.04)
    kiste('weiss', 3.779, 1.105, -0.375, 3.796, 1.175, -0.315, r=0.003)                    # Stecker


# ------------------------------------------------------------------ Matte
def matte():
    polster('b_frottee_weiss', 2.75, 0.0, -2.0, 3.2, 0.012, -0.8, r=0.005, wulst=0.0015, fein=2)


def bau():
    _stoffe()
    unterschrank()
    platte()
    for cx, cz in BECKEN:
        becken(cx, cz)
        armatur(cz)
    spiegel()
    lichtleiste()
    glasablage()
    handtuch()
    foehn()
    matte()
