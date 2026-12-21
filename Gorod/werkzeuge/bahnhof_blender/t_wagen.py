"""Teile-Skript `t_wagen`: die beiden grünen Schlafwagen (Typ Ammendorf) von außen, Wagen 7 und Wagen 8.

Maße und Klickflächen wie in module/vokzal/raum3d_bahnsteig.js (Abschnitt „Wagen“): Südseite z −6,2, Zugmitte z −7,75, Breite 3,1,
Wagenboden y 0,1, Wand bis 2,9, darüber der Dachbogen (0,6 hoch). Fenster x ± 0,4 / y 1,2 … 2,2, offene Tür bei x 1,5 (0,9 × 2,0).
Die Nordseite (z −9,3) sieht niemand: schlichte grüne Fläche. Wagennummern bleiben in der App (hier nur der Rahmen darum).
"""
import math

import bmesh
from mathutils import Vector

from werkstatt import drehe, dreh, fertig, kiste, rohr, teeglas

WZ = -7.75                    # Mitte des Zuges
BR = 3.1                      # Breite des Wagenkastens
ZS = WZ + BR / 2              # Südseite (zum Bahnsteig), −6,2
ZN = WZ - BR / 2              # Nordseite, −9,3
BODEN = 0.1                   # Unterkante Wagenkasten = Schwelle der Tür
WAND = 2.9                    # Oberkante der senkrechten Wand
BOGEN = 0.6                   # Höhe des Dachbogens
HAUT = 0.06                   # Dicke der Außenhaut (Fenster liegen darin zurückgesetzt)
FY1, FY2 = 1.2, 2.2           # Fensterhöhe
TB, TH = 0.9, 2.1             # Türbreite, Türhöhe
VORRAUM = 1.0                 # Tiefe des Vorraums hinter der offenen Tür
ABT_B, ABT_T, ABT_H = 1.7, 1.9, 2.45   # Abteil hinter dem offenen Fenster: Breite, Tiefe, Höhe


# ------------------------------------------------------------------ Hilfen
def _richte(f, ref):
    """Fläche so drehen, dass ihre Vorderseite in Richtung `ref` zeigt."""
    f.normal_update()
    if f.normal.dot(Vector(ref)) < 0:
        f.normal_flip()


def _strecken(x1, x2, sperren):
    """x1 … x2 ohne die gesperrten Bereiche [(a, b) …] – liefert die übrigen Stücke."""
    rest, x = [], x1
    for a, b in sorted(sperren):
        if a - x > 0.01:
            rest.append((x, a))
        x = max(x, b)
    if x2 - x > 0.01:
        rest.append((x, x2))
    return rest


def _falten(mat, xa, xb, ya, yb, z, tief, n):
    """Gefalteter Stoff (nur die Vorderseite, zeigt nach Süden): n Falten mit Tiefe `tief`."""
    bm = bmesh.new()
    xs = [xa + (xb - xa) * i / (2 * n) for i in range(2 * n + 1)]
    unten = [bm.verts.new((x, ya, z - (tief if i % 2 else 0))) for i, x in enumerate(xs)]
    oben = [bm.verts.new((x, yb, z - (tief if i % 2 else 0))) for i, x in enumerate(xs)]
    for i in range(2 * n):
        _richte(bm.faces.new((unten[i], unten[i + 1], oben[i + 1], oben[i])), (0, 0, 1))
    return fertig(bm, mat)


# ------------------------------------------------------------------ Fenster
def fenster(xm, gardinen=True, glas=True):
    """Fenster bei x = xm: Alu-Rahmen mit gerundeter Öffnung, dunkles Glas, Klappfenster-Teilung, Gardinen.
    glas=False: heruntergelassene Scheibe – man sieht ins Abteil (Glas ist in der App undurchsichtig)."""
    x1, x2, y1, y2 = xm - 0.4, xm + 0.4, FY1, FY2
    zf, zg, zw = ZS + 0.016, ZS - 0.045, ZS - 0.004     # Vorderkante Rahmen, Glasebene, Unterkante der Außenwand des Rahmens
    b, r, e = 0.045, 0.085, 0.01
    ia, ib, ja, jb = x1 + b, x2 - b, y1 + b, y2 - b
    bogen = []
    for cx, cy, w0 in ((ib - r, jb - r, 0), (ia + r, jb - r, 90), (ia + r, ja + r, 180), (ib - r, ja + r, 270)):
        bogen.append([(cx + r * math.cos(math.radians(w0 + 30 * k)), cy + r * math.sin(math.radians(w0 + 30 * k))) for k in range(4)])
    aussen = [(x2 + e, y2 + e), (x1 - e, y2 + e), (x1 - e, y1 - e), (x2 + e, y1 - e)]
    mx, my = xm, (y1 + y2) / 2
    bm = bmesh.new()
    vf = [[bm.verts.new((p[0], p[1], zf)) for p in arc] for arc in bogen]
    vo = [bm.verts.new((p[0], p[1], zf)) for p in aussen]
    for c in range(4):                                   # Vorderring: je Ecke ein Fächer, dazwischen Vierecke
        a, n = vf[c], (c + 1) % 4
        for k in range(len(a) - 1):
            _richte(bm.faces.new((vo[c], a[k], a[k + 1])), (0, 0, 1))
        _richte(bm.faces.new((a[-1], vo[c], vo[n], vf[n][0])), (0, 0, 1))
    flach = [p for arc in bogen for p in arc]
    vi_f = [v for arc in vf for v in arc]
    vi_g = [bm.verts.new((p[0], p[1], zg)) for p in flach]
    for i in range(len(flach)):                          # Innenwand der Öffnung bis zum Glas
        j = (i + 1) % len(flach)
        f = bm.faces.new((vi_f[i], vi_f[j], vi_g[j], vi_g[i]))
        _richte(f, (mx - (flach[i][0] + flach[j][0]) / 2, my - (flach[i][1] + flach[j][1]) / 2, 0))
    vo_w = [bm.verts.new((p[0], p[1], zw)) for p in aussen]
    for i in range(4):                                   # Außenwand des Rahmens (nur das Stück über der Haut zählt)
        j = (i + 1) % 4
        f = bm.faces.new((vo[i], vo[j], vo_w[j], vo_w[i]))
        _richte(f, ((aussen[i][0] + aussen[j][0]) / 2 - mx, (aussen[i][1] + aussen[j][1]) / 2 - my, 0))
    fertig(bm, 'alu')
    if glas:
        g = bmesh.new()                                  # Glas
        _richte(g.faces.new([g.verts.new((p[0], p[1], zg)) for p in flach]), (0, 0, 1))
        fertig(g, 'glas_dunkel')
    kiste('alu', ia - 0.012, y2 - 0.33, zg + 0.004, ib + 0.012, y2 - 0.30, zf - 0.006, r=0)       # Querholm: Klappfenster oben
    for dx in (-0.2, 0.2):
        kiste('chrom', xm + dx - 0.035, y2 - 0.30, zf - 0.03, xm + dx + 0.035, y2 - 0.285, zf - 0.008, r=0)
    if gardinen:                                         # cremefarbene Gardinen im Fenster
        zc = ZS - 0.022
        for a, c in ((ia + 0.01, ia + 0.2), (ib - 0.2, ib - 0.01)):
            _falten('gardine', a, c, y1 + 0.07, y2 - 0.22, zc, 0.014, 3)
        _falten('gardine', ia + 0.05, ib - 0.05, y2 - 0.30 + 0.02, y2 - 0.115, zc, 0.012, 5)


# ------------------------------------------------------------------ Wagenkasten
def wagenkasten(x1, x2, fenster_x, ohne_gardine=(), tuer=None, zu=(), nummer_x=0.0, abteil=None):
    """Ein Schlafwagen von x1 bis x2: Kasten mit Haut, Sicken, Streifen, Dach, Fenster, Türen, Schürze, Drehgestelle."""
    sperren = [(t - 0.5, t + 0.5) for t in ([tuer] if tuer is not None else []) + list(zu)]
    # Kern (Nordseite und Stirnen schlicht grün); beim offenen Wagen mit Vorraum hinter der Tür
    zi = ZS - HAUT
    hohl = ([(tuer - 0.65, tuer + 0.65)] if tuer is not None else []) + ([(abteil - ABT_B / 2, abteil + ABT_B / 2)] if abteil is not None else [])
    for a, b in _strecken(x1, x2, hohl):
        kiste('lack_gruen', a, BODEN, ZN, b, WAND, zi, r=0)
    if tuer is not None:
        t = tuer
        kiste('lack_gruen', t - 0.65, BODEN, ZN, t + 0.65, WAND, ZS - VORRAUM, r=0)
        kiste('lack_gruen', t - 0.65, TH, ZS - VORRAUM, t + 0.65, WAND, zi, r=0)
        vorraum(t)
    if abteil is not None:
        a, b = abteil - ABT_B / 2, abteil + ABT_B / 2
        kiste('lack_gruen', a, BODEN, ZN, b, WAND, ZS - ABT_T, r=0)
        kiste('lack_gruen', a, ABT_H, ZS - ABT_T, b, WAND, zi, r=0)
        abteil_innen(abteil)
    # Außenhaut zur Bahnsteigseite mit Löchern für Fenster und offene Tür
    loecher = sorted([(c - 0.4, c + 0.4, FY1, FY2) for c in fenster_x] + ([(tuer - 0.45, tuer + 0.45, BODEN, TH)] if tuer is not None else []))
    x = x1
    for a, b, ya, yb in loecher:
        if a - x > 0.002:
            kiste('lack_gruen', x, BODEN, zi, a, WAND, ZS, r=0)
        if ya > BODEN + 0.002:
            kiste('lack_gruen', a, BODEN, zi, b, ya, ZS, r=0)
        if yb < WAND - 0.002:
            kiste('lack_gruen', a, yb, zi, b, WAND, ZS, r=0)
        x = b
    if x2 - x > 0.002:
        kiste('lack_gruen', x, BODEN, zi, x2, WAND, ZS, r=0)
    # waagrechte Sicken (zwei unter, eine über den Fenstern), um die Türen herum unterbrochen
    for ya, yb in ((0.60, 0.63), (0.88, 0.91), (2.24, 2.27)):
        for a, b in _strecken(x1 + 0.03, x2 - 0.03, sperren):
            kiste('lack_gruen', a, ya, ZS, b, yb, ZS + 0.012, r=0)
    for a, b in _strecken(x1 + 0.05, x2 - 0.05, sperren):                      # gelber Streifen unter den Fenstern
        kiste('lack_gelb', a, 1.0, ZS, b, 1.2, ZS + 0.004, r=0)
        kiste('lack_gelb', a, 1.0, ZN - 0.004, b, 1.2, ZN, r=0)
    kiste('dach_grau', x1, 2.83, ZS, x2, WAND, ZS + 0.02, r=0)                  # Regenleiste unter dem Dach
    dach(x1, x2)
    for c in fenster_x:
        fenster(c, gardinen=c not in ohne_gardine, glas=c != abteil)
    # Rahmen um das Wagennummernschild (das Schild selbst zeichnet die App)
    nx = nummer_x
    kiste('alu', nx - 0.285, 2.272, ZS, nx + 0.285, 2.298, ZS + 0.006, r=0)
    kiste('alu', nx - 0.285, 2.802, ZS, nx + 0.285, 2.828, ZS + 0.006, r=0)
    for s in (-1, 1):
        kiste('alu', nx + s * 0.255 - 0.015, 2.298, ZS, nx + s * 0.255 + 0.015, 2.802, ZS + 0.006, r=0)
    if tuer is not None:
        offene_tuer(tuer)
    for t in zu:
        geschlossene_tuer(t)
    schuerze(x1, x2, sperren, [(tuer - 0.55, tuer + 0.55)] if tuer is not None else [])
    for bx in (x1 + 2.2, x2 - 2.2):
        drehgestell(bx)
    for xb, rich in ((x1, -1), (x2, 1)):
        puffer(xb, rich)
    # Lüfter auf dem Dach (flache Hauben in einer Reihe)
    n = int((x2 - x1) / 2.6)
    for i in range(n):
        lx = x1 + (x2 - x1) * (i + 0.5) / n
        dreh('dach_grau', [(0.17, 0), (0.17, 0.045), (0.13, 0.095), (0.06, 0.135), (0.0, 0.145)], lx, WAND + BOGEN - 0.03, WZ, 10, offen=True, scharf=50)


def dach(x1, x2):
    """Gewölbtes Dach (Ellipsenbogen) als geschlossener Körper ohne Boden."""
    n = 14
    zc = WZ
    bm = bmesh.new()
    ringe = []
    for xe in (x1, x2):
        ringe.append([bm.verts.new((xe, WAND + BOGEN * math.sin(math.pi * i / n), zc + BR / 2 * math.cos(math.pi * i / n))) for i in range(n + 1)])
    for i in range(n):
        w = math.pi * (i + 0.5) / n
        _richte(bm.faces.new((ringe[0][i], ringe[1][i], ringe[1][i + 1], ringe[0][i + 1])), (0, BOGEN * math.sin(w), BR / 2 * math.cos(w)))
    _richte(bm.faces.new(ringe[0]), (-1, 0, 0))
    _richte(bm.faces.new(ringe[1]), (1, 0, 0))
    fertig(bm, 'dach_grau', scharf=80)


def schuerze(x1, x2, sperren, luecke):
    """Dunkle Seitenschürze vor dem Fahrwerk, am Einstieg unterbrochen; zwei Batteriekästen (nicht an Türen)."""
    for a, b in _strecken(x1 + 0.15, x2 - 0.15, luecke):
        kiste('fahrwerk', a, -0.9, ZS - 0.1, b, 0.45, ZS + 0.04, r=0)
    m = (x1 + x2) / 2
    for dx in (-2.4, 2.4):
        if any(abs(m + dx - (c + d) / 2) < 1.2 for c, d in sperren):
            continue
        kiste('alu', m + dx - 0.55, -0.75, ZS + 0.04, m + dx + 0.55, -0.1, ZS + 0.12, r=0)
        kiste('fahrwerk', m + dx - 0.57, -0.5, ZS + 0.12, m + dx - 0.52, -0.3, ZS + 0.135, r=0)
        kiste('fahrwerk', m + dx + 0.52, -0.5, ZS + 0.12, m + dx + 0.57, -0.3, ZS + 0.135, r=0)


def drehgestell(bx):
    """Drehgestell: Rahmen, zwei Radsätze; Südräder mit Nabe, Nordräder schlicht."""
    kiste('fahrwerk', bx - 0.95, -0.42, WZ - 0.9, bx + 0.95, -0.2, WZ + 0.9, r=0)
    for ax in (-0.6, 0.6):
        rohr('fahrwerk', [(bx + ax, -0.55, WZ - 0.8), (bx + ax, -0.55, WZ + 0.8)], 0.05, seg=6)
        rohr('fahrwerk', [(bx + ax, -0.55, WZ + 0.70), (bx + ax, -0.55, WZ + 0.82)], 0.4, seg=14)
        rohr('alu', [(bx + ax, -0.55, WZ + 0.82), (bx + ax, -0.55, WZ + 0.835)], 0.1, seg=8)
        rohr('fahrwerk', [(bx + ax, -0.55, WZ - 0.82), (bx + ax, -0.55, WZ - 0.70)], 0.4, seg=8)


def puffer(xe, rich):
    """Zwei Puffer an der Stirn des Wagens: Schaft und Teller."""
    for dz in (-0.9, 0.9):
        z = WZ + dz
        rohr('fahrwerk', [(xe, 0.9, z), (xe + rich * 0.17, 0.9, z)], 0.05, seg=8)
        rohr('alu', [(xe + rich * 0.17, 0.9, z), (xe + rich * 0.20, 0.9, z)], 0.11, seg=10)


# ------------------------------------------------------------------ Türen
def vorraum(t):
    """Heller Vorraum hinter der offenen Tür (1 m tief): Wände, Decke, Boden, innere Tür mit Fenster, Haltestange."""
    z1, z2 = ZS - VORRAUM, ZS - HAUT
    kiste('lack_creme', t - 0.65, BODEN, z1, t - 0.64, TH - 0.01, z2, r=0)          # linke Wand
    kiste('lack_creme', t + 0.64, BODEN, z1, t + 0.65, TH - 0.01, z2, r=0)          # rechte Wand
    kiste('lack_creme', t - 0.64, BODEN, z1, t + 0.64, TH - 0.01, z1 + 0.01, r=0)   # Rückwand
    kiste('lack_creme', t - 0.65, TH - 0.01, z1, t + 0.65, TH, z2, r=0)             # Decke
    kiste('fahrwerk', t - 0.65, BODEN - 0.02, z1, t + 0.65, BODEN, z2, r=0)         # Boden innen
    kiste('fahrwerk', t - 0.45, BODEN - 0.02, z2, t + 0.45, BODEN, ZS, r=0)         # Schwelle
    # innere Tür: Blatt, Rahmen, dunkles Fenster, Griff
    zt = z1 + 0.01
    kiste('lack_creme', t - 0.42, BODEN + 0.02, zt, t + 0.42, 2.0, zt + 0.012, r=0)
    for a, b, ya, yb in ((t - 0.46, t - 0.42, BODEN, 2.0), (t + 0.42, t + 0.46, BODEN, 2.0), (t - 0.46, t + 0.46, 2.0, 2.04)):
        kiste('alu', a, ya, zt, b, yb, zt + 0.02, r=0)
    kiste('glas_dunkel', t - 0.2, 1.15, zt + 0.012, t + 0.2, 1.85, zt + 0.016, r=0)
    for a, b, ya, yb in ((t - 0.22, t - 0.2, 1.13, 1.87), (t + 0.2, t + 0.22, 1.13, 1.87), (t - 0.22, t + 0.22, 1.85, 1.87), (t - 0.22, t + 0.22, 1.13, 1.15)):
        kiste('alu', a, ya, zt + 0.012, b, yb, zt + 0.02, r=0)
    kiste('messing', t + 0.28, 0.98, zt + 0.012, t + 0.33, 1.08, zt + 0.045, r=0)
    rohr('chrom', [(t + 0.58, 0.2, z1 + 0.18), (t + 0.58, 1.95, z1 + 0.18)], 0.016, seg=8)     # Haltestange an der Seitenwand


def offene_tuer(t):
    """Offene Tür bei x = t: Alu-Rahmen, aufgeklappter Türflügel, Haltestange, Trittstufe mit Übergangsplatte."""
    for a, b, ya, yb in ((t - 0.5, t - 0.45, BODEN, TH + 0.05), (t + 0.45, t + 0.5, BODEN, TH + 0.05), (t - 0.45, t + 0.45, TH, TH + 0.05)):
        kiste('alu', a, ya, ZS, b, yb, ZS + 0.014, r=0)
    # Türflügel: um 40° aus der Wand geklappt (Angel an der Westkante der Öffnung)
    hx = t - 0.45
    fl = kiste('lack_gruen', hx - 0.7, BODEN + 0.05, ZS + 0.004, hx, TH - 0.05, ZS + 0.05, r=0)
    scheibe = kiste('glas_dunkel', hx - 0.5, 1.3, ZS + 0.05, hx - 0.15, 1.85, ZS + 0.054, r=0)
    rahm = [kiste('alu', hx - 0.52, 1.28, ZS + 0.05, hx - 0.13, 1.30, ZS + 0.058, r=0), kiste('alu', hx - 0.52, 1.85, ZS + 0.05, hx - 0.13, 1.87, ZS + 0.058, r=0),
            kiste('alu', hx - 0.52, 1.30, ZS + 0.05, hx - 0.50, 1.85, ZS + 0.058, r=0), kiste('alu', hx - 0.15, 1.30, ZS + 0.05, hx - 0.13, 1.85, ZS + 0.058, r=0),
            kiste('messing', hx - 0.12, 0.95, ZS + 0.05, hx - 0.07, 1.05, ZS + 0.085, r=0)]
    for o in [fl, scheibe] + rahm:
        drehe(o, (hx, 0, ZS), 'y', 40)
    # Haltestange außen an der Ostkante, mit zwei Halterungen zur Wand
    rohr('chrom', [(t + 0.4, 0.2, ZS + 0.1), (t + 0.4, 1.95, ZS + 0.1)], 0.018, seg=8)
    for y in (0.3, 1.85):
        kiste('chrom', t + 0.385, y, ZS + 0.014, t + 0.415, y + 0.03, ZS + 0.1, r=0)
    # Übergangsplatte und Trittstufe vom Bahnsteig zur Schwelle
    kiste('fahrwerk', t - 0.5, -0.3, ZS, t + 0.5, BODEN - 0.01, ZS + 0.28, r=0)
    kiste('alu', t - 0.45, BODEN - 0.01, ZS, t + 0.45, BODEN, ZS + 0.28, r=0)
    for i in range(1, 6):                                                          # Riffelung der Platte
        kiste('alu', t - 0.42, BODEN, ZS + 0.04 * i, t + 0.42, BODEN + 0.004, ZS + 0.04 * i + 0.012, r=0)


def geschlossene_tuer(t):
    """Geschlossene Außentür: Blatt, Rahmen, kleines dunkles Fenster, Griff."""
    kiste('lack_gruen', t - 0.45, BODEN, ZS, t + 0.45, TH, ZS + 0.02, r=0)
    for a, b, ya, yb in ((t - 0.5, t - 0.45, BODEN, TH + 0.05), (t + 0.45, t + 0.5, BODEN, TH + 0.05), (t - 0.45, t + 0.45, TH, TH + 0.05)):
        kiste('alu', a, ya, ZS, b, yb, ZS + 0.026, r=0)
    kiste('glas_dunkel', t - 0.17, 1.4, ZS + 0.02, t + 0.17, 1.95, ZS + 0.024, r=0)
    for a, b, ya, yb in ((t - 0.2, t - 0.17, 1.37, 1.98), (t + 0.17, t + 0.2, 1.37, 1.98), (t - 0.2, t + 0.2, 1.95, 1.98), (t - 0.2, t + 0.2, 1.37, 1.4)):
        kiste('alu', a, ya, ZS + 0.02, b, yb, ZS + 0.03, r=0)
    kiste('chrom', t + 0.3, 0.95, ZS + 0.02, t + 0.34, 1.12, ZS + 0.045, r=0)
    kiste('lack_gruen', t - 0.35, 0.3, ZS + 0.02, t + 0.35, 0.9, ZS + 0.026, r=0)    # aufgesetzte Füllung unten


# ------------------------------------------------------------------ Übergang zwischen den Wagen
def uebergang(xa, xb):
    """Faltenbalg (oben, ab y 1,5 – darunter bleibt die Kupplung sichtbar), Kupplung mit Schlauch."""
    zb = 0.52
    kiste('fahrwerk', xa + 0.01, 1.5, WZ - zb, xb - 0.01, 2.35, WZ + zb, r=0)
    for i in range(1, 5):                                                          # Wulst der Falten
        x = xa + (xb - xa) * i / 5
        for a, b, ya, yb, za, zz in ((x - 0.02, x + 0.02, 1.5, 2.37, WZ + zb, WZ + zb + 0.03), (x - 0.02, x + 0.02, 1.5, 2.37, WZ - zb - 0.03, WZ - zb),
                                      (x - 0.02, x + 0.02, 2.35, 2.38, WZ - zb, WZ + zb)):
            kiste('fahrwerk', a, ya, za, b, yb, zz, r=0)
    m = (xa + xb) / 2
    kiste('fahrwerk', xa + 0.02, 0.95, WZ - 0.1, xb - 0.02, 1.25, WZ + 0.1, r=0)             # Zugstange
    kiste('fahrwerk', m - 0.17, 0.8, WZ - 0.2, m + 0.17, 1.4, WZ + 0.2, r=0)                  # Kupplungskopf
    rohr('chrom', [(m, 1.4, WZ), (m, 1.55, WZ)], 0.03, seg=8)                                 # Spindel
    rohr('fahrwerk', [(m + 0.2, 1.35, WZ + 0.12), (m + 0.26, 1.0, WZ + 0.14), (m + 0.22, 0.6, WZ + 0.14)], 0.016, seg=6, rund=0.1)   # Bremsschlauch
    for a, b in ((xa, xa + 0.03), (xb - 0.03, xb)):                                           # Stirnrahmen am Wagenende
        kiste('alu', a, 1.45, WZ - zb - 0.04, b, 2.4, WZ + zb + 0.04, r=0)


# ------------------------------------------------------------------ Abteil mit Teeglas hinter dem offenen Fenster
def abteil_innen(tx):
    """Abteil hinter dem Fenster bei x = tx (Scheibe heruntergelassen): Wände, Liegen, Tischchen unter dem Fenster
    mit Teeglas im Halter (подстаканник). Tischplatte y 1,27 (Fensterunterkante), reicht bis z ZS − 0,5 – Klickfläche in raum3d_bahnsteig.js."""
    a, b, z1, z2 = tx - ABT_B / 2, tx + ABT_B / 2, ZS - ABT_T, ZS - HAUT
    kiste('lack_creme', a, BODEN, z1, a + 0.02, ABT_H, z2, r=0)            # Trennwände
    kiste('lack_creme', b - 0.02, BODEN, z1, b, ABT_H, z2, r=0)
    kiste('lack_creme', a + 0.02, BODEN, z1, b - 0.02, ABT_H - 0.02, z1 + 0.02, r=0)   # Wand zum Gang
    kiste('lack_creme', a + 0.02, ABT_H - 0.02, z1, b - 0.02, ABT_H, z2, r=0)          # Decke
    kiste('fahrwerk', a, BODEN - 0.02, z1, b, BODEN, z2, r=0)              # Boden
    for links in (True, False):                                             # Liegen längs der Trennwände
        xa, xb = (a + 0.02, a + 0.62) if links else (b - 0.62, b - 0.02)
        kiste('holz', xa, BODEN, z1 + 0.05, xb, 0.48, z2 - 0.03, r=0.01)
        kiste('koffer', xa + 0.01, 0.48, z1 + 0.07, xb - 0.01, 0.6, z2 - 0.05, r=0.03)                     # Polster unten
        ra, rb = (xa, xa + 0.1) if links else (xb - 0.1, xb)
        kiste('koffer', ra, 0.6, z1 + 0.07, rb, 1.05, z2 - 0.05, r=0.03)                                    # Rückenlehne
        kiste('koffer', xa + 0.01, 1.55, z1 + 0.07, xb - 0.01, 1.65, z2 - 0.05, r=0.02)                     # obere Liege
    tt = ZS - 0.5
    kiste('holz', tx - 0.3, 1.24, tt, tx + 0.3, 1.27, z2, r=0.006)          # Tischchen unter dem Fenster
    kiste('alu', tx - 0.02, BODEN, tt + 0.15, tx + 0.02, 1.24, tt + 0.19, r=0)   # Tischbein
    teeglas(tx - 0.02, 1.27, ZS - 0.16, ry=0.6)
    teeglas(tx + 0.17, 1.27, ZS - 0.3, ry=2.2)                             # das Glas des Mitreisenden


# ------------------------------------------------------------------ Plan
def bau():
    wagenkasten(-9.0, 7.0, [-7.9, -6.3, -4.7, -3.1, -1.5, 0.1, 3.3, 4.9], tuer=1.5, zu=(6.2,), nummer_x=0.8, abteil=-1.5)
    wagenkasten(-25.6, -9.6, [-24.8, -23.2, -21.6, -20.0, -18.4, -16.8, -15.2, -13.6], zu=(-10.6,), nummer_x=-11.5)
    uebergang(-9.6, -9.0)
