"""Teile-Skript „Zeilen“ der Küche (Plan `kueche`): Westzeile, Ostzeile, Anrichte unter dem Ostfenster, offene Regale West und Ost,
Fliesenspiegel, Gschel-Teller-Rahmen, Bilderrahmen und das Kräuterbündel unter der Decke.

Lagen und Maße aus module/kukhnya/kueche_moebel.js Z. 119–159 und 242–244 sowie kueche_vorrat.js Z. 122–125 (Anrichte).
Klickflächen stehen in kueche_bau.js: shkafchik (Fronten), stoleshnitsa (Arbeitsplatten, Oberkante 0,92 / Anrichte 0,82),
polka (Regalbretter), plitka (Fliesen). Die App stellt Vorräte, Samowar und Tassen auf Bretter und Platten (Oberkanten bleiben!),
zeichnet die Gschel-Tellerbilder (flach bei x 1,712) und die Bildfläche des Bildes (x 1,73) selbst – hier nur Ringe und Rahmen.

Gebaut wird nur, was man sieht; Rückseiten an der Wand fehlen. Eigene Materialien: kz_trocken (getrocknete Kräuter), kz_chili.
Koordinaten: x Ost, y hoch, z Süd (Meter, App). Fliesen: Kachel 30 × 30 cm, die erste Reihe beginnt an der Arbeitsplatte.
"""
import math

import bmesh
from mathutils import Matrix

from werkstatt import *  # noqa: F403
from werkstatt import drehe, fertig, material

X1, X2, Z1 = 1.7, 6.5, -5.5


# ------------------------------------------------------------------ Hilfen
def _stoffe():
    """Nur, was es noch nicht in stoffe.py / werkstatt.py gibt."""
    material('kz_trocken', '#b38a3a', glanz=0.1, rau=0.8)       # getrocknete Kräuter, Heu
    material('kz_chili', '#b3261b', glanz=0.6, rau=0.3)         # Chilischoten


def _quader(mat, nx, a, b, o0, o1, a0, a1, y0, y1, r=0.0):
    """Quader an einer Fläche, die nach ±x zeigt: von b + nx·o0 bis b + nx·o1 (in den Raum), z von a + a0 bis a + a1."""
    return kiste(mat, b + nx * o0, y0, a + a0, b + nx * o1, y1, a + a1, r=r)


def _front(richtung, a, b, y, w, h, knopf='k_kobalt', plattenmat='k_creme', ky=None, kdz=None):
    """Landhaus-Front: Platte, aufgesetzter Rahmen, flach abgesetzte Füllung, Knopf mit Stiel.
    richtung 'e'/'w' = Richtung, in die sie zeigt; a = Mitte entlang z, b = x der Fläche; y Unterkante, w Breite, h Höhe.
    Die Platte steckt 1 mm in den Korpus (keine deckungsgleichen Flächen)."""
    nx = 1 if richtung == 'e' else -1
    _quader(plattenmat, nx, a, b, -0.001, 0.024, -w / 2, w / 2, y, y + h, r=0.003)
    rb, rs = 0.042, 0.012                                       # Rahmenbreite, Abstand zum Rand
    iw, ih = w - 2 * rs, h - 2 * rs                             # Außenmaß des Rahmens
    za, zb, ya, yb = a - iw / 2, a + iw / 2, y + rs, y + h - rs
    for q in ((za, za + rb, ya, yb), (zb - rb, zb, ya, yb), (za + rb, zb - rb, ya, ya + rb), (za + rb, zb - rb, yb - rb, yb)):
        _quader(plattenmat, nx, 0, b, 0.021, 0.032, q[0], q[1], q[2], q[3])
    # Füllung: etwas unter den Rahmen geschoben, nur 2 mm über der Platte → wirkt vertieft
    _quader('k_fuellung', nx, 0, b, 0.0235, 0.0265, za + rb - 0.004, zb - rb + 0.004, ya + rb - 0.004, yb - rb + 0.004)
    # Knopf: Kugel auf kurzem Stiel, nahe der Griffseite
    kz = a + (-1 if nx > 0 else 1) * (kdz if kdz is not None else w * 0.38)
    ky = ky if ky is not None else (y + h * 0.7 if h > 0.3 else y + h * 0.5)
    rohr(knopf, [(b + nx * 0.02, ky, kz), (b + nx * 0.04, ky, kz)], 0.005, seg=6)
    kugel(knopf, 0.016, b + nx * 0.045, ky, kz, seg=8, ringe=6)


def _senkrecht(mat, achse, wert, a1, a2, y1, y2, n):
    """Senkrechte Fliesenfläche. achse 'x': Fläche in der Ebene x = wert, a = z; achse 'z': Ebene z = wert, a = x.
    n = +1/−1: Richtung der Vorderseite (in den Raum). UV: eine Kachel = 0,30 m, links unten beginnt eine ganze Fliese."""
    bm = bmesh.new()
    lage = bm.loops.layers.uv.new('bild')

    def pt(a, y):
        return (wert, y, a) if achse == 'x' else (a, y, wert)
    ecken = [(a1, y1), (a2, y1), (a2, y2), (a1, y2)]
    # Vorderseite: Blick auf die Fläche, rechts = größeres a bei achse 'z'/n=+1 (Blick nach Norden: rechts Osten) und achse 'x'/n=−1
    rechts_gross = (achse == 'z' and n > 0) or (achse == 'x' and n < 0)
    # Windung: a × y zeigt bei achse 'z' nach +z, bei achse 'x' nach −x
    natuerlich = 1 if achse == 'z' else -1
    if natuerlich != n:
        ecken.reverse()
    f = bm.faces.new([bm.verts.new(pt(a, y)) for a, y in ecken])
    for l in f.loops:
        a, y = (l.vert.co.z, l.vert.co.y) if achse == 'x' else (l.vert.co.x, l.vert.co.y)
        u = (a - a1) / 0.3 if rechts_gross else (a2 - a) / 0.3
        l[lage].uv = (u, (y - y1) / 0.3)
    return fertig(bm, mat, uv='fertig')


# ------------------------------------------------------------------ Zeilen
def westzeile():
    """x 1,7 … 2,3, z −4,2 … −2,0: Sockel, Korpus, vier Fronten nach Osten, Arbeitsplatte (Oberkante 0,92)."""
    kiste('k_balken', 1.72, 0, -4.19, 2.28, 0.10, -2.01, r=0)                       # Sockel (innen zurück)
    kiste('k_creme', 1.705, 0.09, -4.2, 2.301, 0.875, -2.0, r=0)                     # Korpus
    for z, w in ((-3.85, 0.53), (-3.3, 0.53), (-2.75, 0.53), (-2.25, 0.46)):
        _front('e', z, 2.3, 0.12, w, 0.74)
    kiste('k_platte', 1.69, 0.87, -4.21, 2.31, 0.92, -1.99, r=0.004)                # Arbeitsplatte


def ostzeile():
    """x 5,9 … 6,5, z −4,9 … −3,4: Sockel, Korpus, zwei Fronten nach Westen, Arbeitsplatte."""
    kiste('k_balken', 5.92, 0, -4.88, 6.49, 0.10, -3.42, r=0)
    kiste('k_creme', 5.899, 0.09, -4.895, 6.495, 0.875, -3.405, r=0)
    for z in (-4.5, -3.75):
        _front('w', z, 5.9, 0.12, 0.72, 0.74)
    kiste('k_platte', 5.89, 0.87, -4.895, 6.51, 0.92, -3.39, r=0.004)


def anrichte():
    """Kobaltblaue Anrichte unter dem Ostfenster (x 6,1 … 6,5, z −3,4 … −1,6, Höhe 0,78), drei Türen nach Westen mit goldenen
    Knöpfen; Holzplatte darauf, Oberkante genau 0,82 (Samowar und Tassen stehen darauf)."""
    kiste('k_kobalt', 6.1, 0, -3.4, 6.495, 0.785, -1.6, r=0)
    for i in range(3):
        z = -3.4 + (i + 0.5) * 0.6
        _front('w', z, 6.1, 0.08, 0.52, 0.62, knopf='k_gold', plattenmat='k_kobalt', ky=0.45, kdz=-0.17)
    kiste('k_platte', 6.05, 0.78, -3.43, 6.51, 0.82, -1.57, r=0.004)


# ------------------------------------------------------------------ Regale
def _konsole(x_wand, vorz, y, z, laenge=0.3):
    """Winkelkonsole unter dem Brett: Wandplatte, Arm, schräge Strebe. vorz = +1 (Regal ragt nach Osten) / −1 (nach Westen)."""
    m = 'k_kobalt_dunkel'
    xw = x_wand - vorz * 0.001                                  # 1 mm in die Wand
    kiste(m, min(xw, xw + vorz * 0.012), y - 0.11, z - 0.015, max(xw, xw + vorz * 0.012), y - 0.001, z + 0.015, r=0)
    xa = x_wand + vorz * 0.006                                  # Arm beginnt hinter der Wandplatten-Vorderkante
    kiste(m, min(xa, xa + vorz * (laenge - 0.006)) , y - 0.026, z - 0.013, max(xa, xa + vorz * (laenge - 0.006)), y + 0.001, z + 0.013, r=0)
    rohr(m, [(x_wand + vorz * 0.01, y - 0.1, z), (x_wand + vorz * (laenge - 0.04), y - 0.022, z)], 0.007, seg=4)


def regale_west():
    """Zwei Bretter (Unterkante 1,6 und 2,02, 3 cm dick; Oberkante 1,63 / 2,05), x 1,7 … 2,04, z −4,15 … −2,05."""
    for y in (1.6, 2.02):
        kiste('k_holz', 1.699, y, -4.15, 2.04, y + 0.03, -2.05, r=0.003)
        kiste('k_kobalt', 1.7, y + 0.029, -2.075, 2.035, y + 0.055, -2.045, r=0)       # blaue Aufkantung am Südende
        kiste('k_kobalt', 2.036, y - 0.005, -4.15, 2.044, y + 0.034, -2.05, r=0.002)    # blaue Vorderkante
        for z in (-4.1, -3.1, -2.1):
            _konsole(X1, 1, y, z)


def regale_ost():
    """Zwei Bretter (Unterkante 1,5 und 1,95; Oberkante 1,53 / 1,98), x 6,14 … 6,5, z −4,875 … −3,425, blaue Aufkantung."""
    for y in (1.5, 1.95):
        kiste('k_holz', 6.14, y, -4.875, 6.503, y + 0.03, -3.425, r=0.003)
        kiste('k_kobalt', 6.1475, y + 0.029, -4.875, 6.1725, y + 0.15, -3.425, r=0.002)   # Aufkantung, hält die Teller
        for z in (-4.85, -4.15, -3.45):
            _konsole(X2, -1, y, z)


# ------------------------------------------------------------------ Fliesenspiegel
def fliesen():
    """Fliesenspiegel West (über der Westzeile), Nord (links, rechts und unter dem Fenster), Ost (über der Ostzeile);
    3 mm vor der Wand, Abschlussleisten in Kobaltblau."""
    d = 0.003
    # West: z −4,2 … −2,0, y 0,92 … 1,54
    _senkrecht('k_fliese', 'x', X1 + d, -4.2, -2.0, 0.92, 1.54, +1)
    kiste('k_kobalt', X1 - 0.002, 1.54, -4.2, X1 + 0.014, 1.565, -2.0, r=0.002)
    kiste('k_kobalt', X1 - 0.002, 0.919, -4.2, X1 + 0.014, 0.94, -2.0, r=0.002)
    # Nord: links vom Fenster (x 3,1 … 3,2), rechts (5,0 … 5,9), unter dem Fenster (3,2 … 5,0)
    zz = Z1 + d
    _senkrecht('k_fliese', 'z', zz, 3.1, 3.2, 0.92, 1.52, +1)
    _senkrecht('k_fliese', 'z', zz, 5.0, 5.9, 0.92, 1.54, +1)
    _senkrecht('k_fliese', 'z', zz, 3.2, 5.0, 0.92, 1.0, +1)
    kiste('k_kobalt', 4.95, 1.54, Z1 - 0.001, 5.9, 1.565, Z1 + 0.014, r=0.002)           # Leiste rechts (endet am Backofenturm)
    kiste('k_kobalt', 3.1, 1.52, Z1 - 0.001, 3.2, 1.545, Z1 + 0.014, r=0.002)            # Leiste links
    # Ost: z −4,9 … −3,4, y 0,92 … 1,52
    _senkrecht('k_fliese', 'x', X2 - d, -4.9, -3.4, 0.92, 1.52, -1)
    kiste('k_kobalt', X2 - 0.014, 1.52, -4.9, X2 + 0.001, 1.545, -3.4, r=0.002)


# ------------------------------------------------------------------ Westwand
def gschel_ringe():
    """Drei weiße Rahmenringe für die Gschel-Teller (z, y, Radius wie im JS); die Tellerbilder zeichnet die App bei x 1,712."""
    for z, y, r in ((-1.75, 1.95, 0.17), (-0.75, 1.95, 0.17), (-1.25, 1.35, 0.14)):
        ri, ro = r - 0.006, r + 0.014
        prof = [(ri, 0), (ro, 0), (ro, 0.016), (ro - 0.004, 0.021), (ri + 0.004, 0.021), (ri, 0.016), (ri, 0)]
        ob = dreh('weiss', prof, X1, y, z, 24, offen=True)
        drehe(ob, (X1, y, z), 'z', -90)                          # Achse von senkrecht nach Osten legen
        if max(v.co.x for v in ob.data.vertices) < X1 + 0.01:    # falsch herum? dann um 180° kippen
            drehe(ob, (X1, y, z), 'z', 180)
        # Ring steht jetzt x 1,7 … 1,721; mit 3 mm Luft zur Wand beginnt er bei 1,7 → ein Stück in die Wand schieben
        ob.data.transform(Matrix.Translation((-0.002, 0, 0)))


def bilderrahmen():
    """Rahmen um das Bild an der Westwand (Bildfläche 0,46 × 0,35 zeichnet die App bei x 1,73, Mitte y 1,62, z −1,25)."""
    z0, y0 = -1.25, 1.62
    rahmen('k_holz', z0 - 0.255, y0 - 0.2, z0 + 0.255, y0 + 0.2, 1.745, 1.7, breit=0.025, rund=0.004, ebene='z')
    kiste('weiss', 1.701, y0 - 0.178, z0 - 0.233, 1.724, y0 + 0.178, z0 + 0.233, r=0)    # Rückwand hinter dem Bild


# ------------------------------------------------------------------ Kräuter
def kraeuterbuendel():
    """Stange unter der Decke (x 2,95 … 3,85, y 2,12, z −4,6) an zwei Schnüren; daran Kräuter, getrocknete Kräuter, Chilischoten."""
    z = -4.6
    rohr('k_balken', [(2.95, 2.12, z), (3.85, 2.12, z)], 0.012, seg=6)
    for x in (3.0, 3.8):
        rohr('k_balken', [(x, 2.12, z), (x, 2.705, z)], 0.004, seg=4)
    # frisches Grün (Mitte links): bauschiges Bündel, Kopf unten
    for x, mat in ((3.1, 'k_gruen'), (3.4, 'kz_trocken')):
        dreh(mat, [(0.0, 1.775), (0.03, 1.79), (0.05, 1.84), (0.045, 1.89), (0.02, 1.935), (0.011, 1.99), (0.016, 2.03), (0.012, 2.06),
                   (0.004, 2.12)], x, 0, z, 8, scharf=70)
    # Chilischoten: drei hängende Schoten an einem Strang
    for dx, dz, l in ((-0.02, 0.0, 0.0), (0.02, 0.012, -0.04), (0.0, -0.014, -0.02)):
        dreh('kz_chili', [(0.0, 1.80 + l), (0.008, 1.82 + l), (0.014, 1.87 + l), (0.013, 1.93 + l), (0.006, 1.97), (0.004, 2.0)],
             3.7 + dx, 0, z + dz, 7, scharf=70)
    dreh('k_gruen', [(0.0, 1.99), (0.012, 2.0), (0.012, 2.03), (0.004, 2.12)], 3.7, 0, z, 6)


def bau():
    _stoffe()
    westzeile()
    ostzeile()
    anrichte()
    regale_west()
    regale_ost()
    fliesen()
    gschel_ringe()
    bilderrahmen()
    kraeuterbuendel()
