"""Wagen 6 – ваго́н-рестора́н: sechs Tischgruppen mit weinroten Bänken, Theke mit Regal, Küche mit Durchreiche, Übergang zu Wagen 5.

Die Maße müssen zu den Klickflächen in module/poezd/raum3d.js (Abschnitt „WAGEN 6 – Speisewagen“) passen: Jedes Ding steht in
seinem Quader (zn / hs), nichts ragt weiter als etwa 2 cm heraus, und es gibt kein Ding ohne Klickfläche.
"""
import math

import bmesh

from werkstatt import *  # noqa: F403
from werkstatt import H, Z2, fertig

X1, X2 = 4.0, 16.0
TW = 0.08
BX = [6.5, 8.5, 10.5]                                                  # Mitten der Tischgruppen und Fenster
KX = 13.0                                                              # Mitte der Theke
KA, KB, KZ = 11.4, 14.8, 1.14                                          # Küche: x von … bis, Trennwand z
SITZ = 0.45                                                            # Sitzhöhe der Bänke (wie in der alten Fassung)
TISCH = 0.77                                                           # Tischhöhe
AUGEN = [(4.1, 1.1, 15.9, 2.2), (4.1, 0.8, 4.9, 2.7), (15.1, 0.8, 15.9, 2.7), (1.0, 1.7, 4.0, 1.7), (16.0, 1.7, 19.0, 1.7)]


def bau():
    material('leder_rot', '#8c2a3a', 'leder', 0.35, glanz=0.45, rau=0.42)
    material('tuch', '#ffffff', 'karo', 0.32, laengs=False, doppel=True)
    material('gardine', '#7d2431', 'gewebe', 0.14, doppel=True, laengs=False)
    material('menue', '#7a2f33', glanz=0.4, rau=0.5)
    material('fliese', '#eef2f0', glanz=0.8, rau=0.15)
    material('gericht', '#b5522a', glanz=0.5, rau=0.4)
    material('kartoffel', '#e2c068', glanz=0.3, rau=0.6)
    material('gruen', '#3f7a3b', glanz=0.2, rau=0.6)
    material('topf_rot', '#b02a22', glanz=0.8, rau=0.2)
    material('topf_blau', '#2d5f93', glanz=0.8, rau=0.2)
    material('leuchte_warm', '#ffe2b0', leuchtet=1.6)
    sonne()
    huelle()
    for i, cx in enumerate(BX):
        fenster_gardinen(cx)
    gruppe(BX[0], True, flasche_mat='glas_gruen')
    gruppe(BX[1], True, gast=(-1, 'm'))
    gruppe(BX[2], True, karte=True)
    gruppe(BX[0], False, gast=(1, 'f'))
    gruppe(BX[1], False, blatt=True)
    gruppe(BX[2], False, flasche_mat='glas_braun')
    theke()
    kueche()
    muelleimer(15.5, 2.95)
    uebergang(X2 + TW, 17.0 - 0.1)


# ------------------------------------------------------------------ Hülle
def huelle():
    fenstern = [(c - 0.5, c + 0.5, 0.95, 2.0) for c in BX]
    # Boden: Parkett im Gastraum, Lino in der Küche
    flaeche('parkett', X1 - TW, 0, KA, Z2, 0)
    flaeche('parkett', KA, KZ, KB, Z2, 0)
    flaeche('parkett', KB, 0, X2 + TW, Z2, 0)
    flaeche('lino', KA, 0, KB, KZ, 0)
    kiste('decke', X1 - TW, H, -TW, X2 + TW, H + 0.06, Z2 + TW, r=0)
    for x in (6.05, 8.15, 10.25, 12.35, 14.4):                          # Stöße der Deckenplatten
        kiste('kunststoff', x - 0.015, H - 0.006, 0, x + 0.015, H + 0.01, Z2, r=0.003)
    for z1, z2 in ((0, 0.035), (Z2 - 0.035, Z2)):                       # Hohlkehle an den Außenwänden
        kiste('kunststoff', X1, H - 0.035, z1, X2, H + 0.01, z2, r=0.014, seg=2)
    # Nord- und Südwand mit je drei Fenstern; unten dunkles Holz, oben warmes Weiß, Messingleiste
    wand_x(-TW, 0, X1 - TW, X2 + TW, fenstern, oben='wand_warm', unten='holz_dunkel', leiste='messing', innen=1)
    wand_x(Z2, Z2 + TW, X1 - TW, X2 + TW, fenstern, oben='wand_warm', unten='holz_dunkel', leiste='messing', innen=-1)
    for a, b, y1, y2 in fenstern:
        fenster('N', a, b, y1, y2)
        fenster('S', a, b, y1, y2)
    # Stirnwände mit Durchgang
    wand_z(X1 - TW, X1, 0, Z2, [(1.2, 2.2, 0, 2.1)], oben='wand_warm', unten='holz_dunkel', innen=1)
    wand_z(X2, X2 + TW, 0, Z2, [(1.2, 2.2, 0, 2.1)], oben='wand_warm', unten='holz_dunkel', innen=-1)
    for xa, xb in ((X1 - TW + 0.003, X1 + 0.02), (X2 - 0.02, X2 + TW - 0.003)):         # Einfassung der Durchgänge
        for z in (1.2, 2.2):
            kiste('alu', xa, 0, z - 0.025, xb, 2.1, z + 0.025, r=0.008)
        kiste('alu', xa, 2.08, 1.18, xb, 2.125, 2.22, r=0.008)
    # Deckenleuchten wie im Bauplan
    for x in (5.0, 7.1, 9.2, 11.3, 13.4, 15.4):
        lampe(x, 1.8, 0.6, 0.12, watt=11)
    lampe(4.5, 0.4, 0.4, 0.1, watt=6)
    flaechenlicht(4.6, H - 0.05, 2.6, 0.8, 0.5, (0, -1, 0), 4, WARM)    # noqa: F405   (Ecken der Vorräume, ohne Leuchte)
    flaechenlicht(15.4, H - 0.05, 2.6, 0.8, 0.5, (0, -1, 0), 4, WARM)  # noqa: F405


def fenster_gardinen(cx):
    """Zwei weinrote Gardinen an einer Messingstange am Nordfenster (Klickflächen zanaveska: je 14 cm breit, y 1,35 … 2,1)."""
    a, b = cx - 0.5, cx + 0.5
    rohr('messing', [(a - 0.17, 2.115, 0.1), (b + 0.17, 2.115, 0.1)], 0.009, seg=8)
    for x in (a - 0.17, b + 0.17):
        kugel('messing', 0.02, x, 2.115, 0.1, seg=10, ringe=6)
    for x in (a - 0.1, b + 0.1):
        kiste('messing', x - 0.006, 2.105, 0.0, x + 0.006, 2.125, 0.1, r=0.002)
    vorhang('gardine', a - 0.14, a, 1.35, 2.1, 0.1, tiefe=0.04, falten=3, gerafft=0.35, zu=-1)
    vorhang('gardine', b, b + 0.14, 1.35, 2.1, 0.1, tiefe=0.04, falten=3, gerafft=0.35, zu=1)


# ------------------------------------------------------------------ Formen für diesen Wagen
def stumpf(mat, y1, a, y2, b):
    """Geschlossener Pyramidenstumpf: unten Rechteck a = (x1, z1, x2, z2) auf y1, oben b auf y2."""
    bm = bmesh.new()
    u = [bm.verts.new(p) for p in ((a[0], y1, a[1]), (a[2], y1, a[1]), (a[2], y1, a[3]), (a[0], y1, a[3]))]
    o = [bm.verts.new(p) for p in ((b[0], y2, b[1]), (b[2], y2, b[1]), (b[2], y2, b[3]), (b[0], y2, b[3]))]
    bm.faces.new(u)
    bm.faces.new(o)
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((u[i], u[j], o[j], o[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return fertig(bm, mat, scharf=50)


def tischtuch(cx, zm, hx=0.36, hz=0.38, y=0.771, fall=0.15):
    """Kariertes Tischtuch: glatte Platte, gerundete Kante, dann hängt es mit weichen Wellen und Zipfeln an den Ecken herunter."""
    r = 0.045
    pts = []                                                            # (x, z, nx, nz, Eckenanteil)

    def bogen(mx, mz, a0, a1, k=4):
        for i in range(k + 1):
            w = math.radians(a0 + (a1 - a0) * i / k)
            pts.append((mx + r * math.cos(w), mz + r * math.sin(w), math.cos(w), math.sin(w), math.sin(math.pi * i / k)))

    def gerade(x0, z0, x1, z1, nx, nz):
        n = max(1, round(math.hypot(x1 - x0, z1 - z0) / 0.045))
        for i in range(1, n):
            t = i / n
            pts.append((x0 + (x1 - x0) * t, z0 + (z1 - z0) * t, nx, nz, 0.0))
    ax, az = hx - r, hz - r
    bogen(ax, az, 0, 90); gerade(ax, hz, -ax, hz, 0, 1)
    bogen(-ax, az, 90, 180); gerade(-hx, az, -hx, -az, -1, 0)
    bogen(-ax, -az, 180, 270); gerade(-ax, -hz, ax, -hz, 0, -1)
    bogen(ax, -az, 270, 360); gerade(hx, -az, hx, az, 1, 0)
    n = len(pts)
    laenge = [0.0]
    for i in range(1, n + 1):
        a, b = pts[i - 1], pts[i % n]
        laenge.append(laenge[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    gesamt = laenge[-1]
    wellen = round(gesamt / 0.19)
    bm = bmesh.new()
    nv = 7
    ringe = []
    for j in range(nv + 1):
        reihe = []
        for i, (px, pz, nx, nz, ecke) in enumerate(pts):
            if j == 0:
                yy, aus = y, 0.0
            elif j == 1:
                yy, aus = y - 0.011, 0.006
            else:
                t = (j - 1) / (nv - 1)
                welle = math.sin(2 * math.pi * wellen * laenge[i] / gesamt + 0.7)
                yy = y - 0.011 - (fall - 0.011) * t
                aus = 0.006 + (0.007 * welle + 0.005) * t ** 1.2 + 0.02 * ecke * t ** 1.5
            reihe.append(bm.verts.new((cx + px + nx * aus, yy, zm + pz + nz * aus)))
        ringe.append(reihe)
    for a, b in zip(ringe, ringe[1:]):
        for i in range(n):
            k = (i + 1) % n
            bm.faces.new((a[i], a[k], b[k], b[i]))
    mitte = bm.verts.new((cx, y, zm))
    for i in range(n):
        bm.faces.new((mitte, ringe[0][(i + 1) % n], ringe[0][i]))
    return fertig(bm, 'tuch', scharf=70)


def weinglas(x, y, z, h=0.1, r=0.034):
    """Stielglas, h hoch, Kelch r breit."""
    dreh('glas', [(r * 0.85, 0), (r * 0.9, 0.003), (0.004, 0.006), (0.004, h * 0.42), (r * 0.55, h * 0.5), (r, h * 0.72), (r * 0.95, h)], x, y, z, 14, scharf=50)


def platte(x, y, z, r=0.1):
    """Speiseteller (grober als der Teller der Werkstatt; ein aufgesetzter Zierrand färbte beim Backen den ganzen Teller schwarz)."""
    dreh('porzellan', [(r * 0.55, 0), (r * 0.6, 0.003), (r, 0.014), (r * 0.985, 0.017), (r * 0.62, 0.007), (0, 0.006)], x, y, z, 16, scharf=60)


def besteck(px, zm, sd):
    """Gabel und Messer links und rechts neben dem Teller, Griffe zum Gast (sd = Seite des Gastes)."""
    y = TISCH

    def t(x0, x1, hw, zc, dy=0.003):
        a, b = px - sd * 0.09 + sd * 0.18 * x0, px - sd * 0.09 + sd * 0.18 * x1
        kiste('chrom', min(a, b), y - 0.001, zc - hw, max(a, b), y + dy, zc + hw, r=0)
    zg, zk = zm + sd * 0.112, zm - sd * 0.112
    t(0.42, 1.0, 0.0065, zg); t(0.3, 0.44, 0.003, zg); t(0.14, 0.32, 0.012, zg)               # Gabel: Griff, Hals, Kopf
    for dz in (-0.0085, 0, 0.0085):
        t(0.0, 0.16, 0.0017, zg + dz)
    t(0.4, 1.0, 0.007, zk); t(0.0, 0.42, 0.0085, zk, 0.0022)                                    # Messer: Griff, Klinge


def vase(cx, zm):
    """Glasvase mit fünf Blumen (Klickfläche tsvety: 12 × 10 cm, 26 cm hoch)."""
    dreh('glas_blau', [(0.022, 0), (0.028, 0.006), (0.036, 0.04), (0.028, 0.085), (0.031, 0.1)], cx, TISCH, zm, 12, scharf=50)
    for (dx, dz, h, m) in ((-0.035, 0.0, 0.2, 'rot'), (0.04, 0.01, 0.23, 'gelb'), (0.0, -0.025, 0.25, 'weiss'), (0.012, 0.028, 0.21, 'rot'), (-0.012, -0.01, 0.17, 'gelb')):
        hx, hz = cx + dx, zm + dz
        rohr('gruen', [(cx + dx * 0.15, TISCH + 0.08, zm + dz * 0.15), (hx, TISCH + h - 0.015, hz)], 0.0035, seg=4)
        kugel(m, 0.021, hx, TISCH + h - 0.012, hz, sy=0.75, seg=8, ringe=4)
        kugel('dunkel', 0.007, hx, TISCH + h - 0.005, hz, seg=6, ringe=3)


def menuekarte(cx, zm, s):
    """Speisekarte: kleiner weinroter Aufsteller, höchstens 12 mm dick (das Schild zeichnet die App 7,5 mm vor der Mitte)."""
    kiste('menue', cx - 0.06, TISCH + 0.01, zm - 0.005, cx + 0.06, TISCH + 0.175, zm + 0.005, r=0.003)
    kiste('dunkel', cx - 0.05, TISCH, zm - s * 0.035, cx + 0.05, TISCH + 0.009, zm + s * 0.012, r=0.003)
    rohr('dunkel', [(cx, TISCH + 0.12, zm - s * 0.005), (cx, TISCH + 0.007, zm - s * 0.034)], 0.004, seg=5)
    z1, z2 = zm + s * 0.0045, zm + s * 0.0062
    for x1, x2, y1, y2 in ((cx - 0.057, cx - 0.052, 0.785, 0.945), (cx + 0.052, cx + 0.057, 0.785, 0.945),
                           (cx - 0.057, cx + 0.057, 0.785, 0.79), (cx - 0.057, cx + 0.057, 0.94, 0.945)):
        kiste('messing', x1, y1, min(z1, z2), x2, y2, max(z1, z2), r=0)


# ------------------------------------------------------------------ Tischgruppen
def tisch(cx, zm):
    """Mittelfuß-Tisch: Kreuzfuß und Säule aus Stahl (Klickfläche stol 40 × 40 × 60), Platte, Tischtuch (skatert)."""
    kiste('stahl', cx - 0.19, 0.0, zm - 0.03, cx + 0.19, 0.03, zm + 0.03, r=0.01, seg=2)
    kiste('stahl', cx - 0.03, 0.0, zm - 0.19, cx + 0.03, 0.032, zm + 0.19, r=0.01, seg=2)
    dreh('stahl', [(0.075, 0.02), (0.065, 0.05), (0.04, 0.09), (0.04, 0.6), (0.075, 0.64), (0.2, 0.66), (0.2, 0.72)], cx, 0, zm, 14)
    kiste('holz', cx - 0.35, 0.715, zm - 0.37, cx + 0.35, 0.755, zm + 0.37, r=0.008)
    tischtuch(cx, zm)


def bank(cx, zm, sd, s):
    """Weinrote Polsterbank (Klickfläche divan: 46 × 80 cm, bis 97 cm hoch) mit Holzkorpus, Wange am Gang und Rückenpolster."""
    ein, aus = cx + sd * 0.41, cx + sd * 0.86                               # Kante zum Tisch, Außenkante des Rückens
    xa, xb = sorted((ein, aus))
    za, zb = sorted((zm - s * 0.395, zm + s * 0.37))                        # von der Wand bis zur Wange am Gang
    kiste('dunkel', xa + 0.03, 0.0, za + 0.03, xb - 0.01, 0.07, zb - 0.03, r=0)                    # zurückgesetzter Sockel
    kiste('holz', xa + 0.01, 0.06, za, xb - 0.012, SITZ - 0.07, zb, r=0.008)                               # Korpus
    for z in (zm - 0.2, zm + 0.0, zm + 0.2):                                                         # Fugen der Klappen
        kiste('dunkel', ein - sd * 0.006, 0.12, z - 0.003, ein + sd * 0.002, SITZ - 0.1, z + 0.003, r=0)
    sx = sorted((ein, aus - sd * 0.09))
    polster('leder_rot', sx[0], SITZ - 0.1, za, sx[1], SITZ, zb, r=0.035, wulst=0.009, fein=2)
    # Rückenpolster, Holzplatte dahinter und Abschlussleiste
    rx = sorted((aus - sd * 0.095, aus - sd * 0.025))
    polster('leder_rot', rx[0], SITZ - 0.01, za + 0.01, rx[1], 0.92, zb - 0.01, r=0.03, wulst=0.012, rippen=4, achse='z', tief=0.011, fein=1,
            ohne=('-y', '+x' if sd > 0 else '-x'))
    px = sorted((aus - sd * 0.03, aus))
    kiste('holz', px[0], SITZ - 0.05, za, px[1], 0.93, zb, r=0.006)
    lx = sorted((aus - sd * 0.1, aus + sd * 0.005))
    kiste('holz_dunkel', lx[0], 0.92, za - 0.005, lx[1], 0.97, zb + 0.005, r=0.012, seg=2)
    # Wange zum Gang
    wz = sorted((zm + s * 0.368, zm + s * 0.4))
    kiste('holz', xa + 0.005, 0.04, wz[0] + 0.003, xb - 0.004, 0.62, wz[1] - 0.003, r=0.01, seg=2)
    px = sorted((aus - sd * 0.1, aus))
    kiste('holz', px[0], 0.04, wz[0], px[1], 0.97, wz[1], r=0.012, seg=2)
    kiste('messing', xa + 0.02, 0.585, wz[0] - 0.002, xb - 0.02, 0.595, wz[1] + 0.002, r=0.002)


def gruppe(cx, nord, flasche_mat=None, gast=None, karte=False, blatt=False):
    s = 1 if nord else -1
    zm = (0.0 if nord else Z2) + s * 0.4
    tisch(cx, zm)
    for sd in (-1, 1):
        bank(cx, zm, sd, s)
        px = cx + sd * 0.2
        platte(px, TISCH, zm)
        besteck(px, zm, sd)
        wasserglas(px, TISCH, zm + s * 0.25, r=0.034, h=0.1)
    if karte:
        menuekarte(cx, zm, s)
    elif blatt:
        zeitung(cx, TISCH, zm, b=0.2, t=0.28)
    else:
        vase(cx, zm)
    if flasche_mat:
        flasche(cx, TISCH, zm + s * 0.28, mat=flasche_mat, r=0.04, h=0.24, etikett='weiss', kappe='rot')
    if gast:
        sd, art = gast
        person(cx + sd * 0.65, zm, math.pi / 2 if sd < 0 else -math.pi / 2, sitz=SITZ)


# ------------------------------------------------------------------ Theke mit Regal
def theke():
    x1, x2, z1, z2 = KX - 1.15, KX + 1.15, 2.3, 2.9
    kiste('dunkel', x1 + 0.03, 0.0, z1 + 0.04, x2 - 0.03, 0.08, z2 - 0.03, r=0)
    kiste('holz', x1 + 0.02, 0.07, z1 + 0.02, x2 - 0.02, 1.0, z2 - 0.02, r=0.01, seg=2)
    kiste('holz_dunkel', x1, 1.0, z1, x2, 1.05, z2, r=0.012, seg=3)                             # Platte
    kiste('messing', x1 + 0.005, 1.0, z1 - 0.004, x2 - 0.005, 1.012, z1 + 0.004, r=0.002)      # Messingkante
    for i in range(6):                                                                         # aufgesetzte Füllungen an der Front
        xm = x1 + 0.2 + i * 0.35
        kiste('holz_hell', xm - 0.15, 0.2, z1, xm + 0.15, 0.9, z1 + 0.03, r=0.008, seg=2)
        kiste('holz', xm - 0.115, 0.25, z1 - 0.004, xm + 0.115, 0.85, z1 + 0.02, r=0.006)
    rohr('chrom', [(x1 + 0.1, 0.15, z1 - 0.0), (x2 - 0.1, 0.15, z1 - 0.0)], 0.017, seg=10)      # Fußstange
    for x in (x1 + 0.1, KX, x2 - 0.1):
        rohr('chrom', [(x, 0.15, z1 - 0.0), (x, 0.15, z1 + 0.03)], 0.01, seg=8)
    # Gläser auf der Theke (Klickflächen stakan 8 × 10 cm)
    for i, x in enumerate((KX - 0.7, KX - 0.4, KX + 0.9)):
        if i == 1:
            weinglas(x, 1.05, 2.6, h=0.1, r=0.035)
        else:
            wasserglas(x, 1.05, 2.6, r=0.036, h=0.1)
    # Regal mit Flaschen an der Südwand
    kiste('holz_dunkel', KX - 1.0, 0.9, Z2 - 0.014, KX + 1.0, 1.95, Z2, r=0.0)                  # getäfelte Rückwand (unter dem Schild РЕСТОРАН)
    kiste('messing', KX - 1.0, 1.93, Z2 - 0.02, KX + 1.0, 1.95, Z2 - 0.012, r=0.003)
    for y in (1.25, 1.62):
        kiste('holz', KX - 0.95, y, Z2 - 0.14, KX + 0.95, y + 0.03, Z2 - 0.014, r=0.006)
        for x in (KX - 0.9, KX + 0.9):
            kiste('messing', x - 0.012, y - 0.07, Z2 - 0.13, x + 0.012, y, Z2 - 0.014, r=0.003)
    farben = ['glas_gruen', 'glas_braun', 'glas_blau']
    for i in range(7):
        x = KX - 0.8 + i * 0.27
        y = (1.62 if i % 2 else 1.25) + 0.03
        flasche(x, y, Z2 - 0.08, mat=farben[i % 3], r=0.036, h=0.24 if i % 3 != 1 else 0.22, etikett='weiss' if i % 2 == 0 else 'papier',
                kappe='rot' if i % 3 == 0 else 'messing')
    person(KX - 0.05, 3.04, math.pi)
    flaechenlicht(KX, 1.95, 3.0, 1.6, 0.3, (0, -0.4, 1), 6, WARM)  # noqa: F405


# ------------------------------------------------------------------ Küche
def topf(x, y, z, r, h, mat, deckel=True):
    dreh(mat, [(r * 0.9, 0), (r, 0.008), (r, h - 0.006), (r * 1.04, h)], x, y, z, 14, scharf=50)
    for s in (-1, 1):
        rohr('dunkel', [(x + s * r * 0.98, y + h * 0.78, z), (x + s * (r + 0.035), y + h * 0.78, z)], 0.007, seg=5)
    if deckel:
        dreh('chrom', [(r * 1.02, h), (r * 0.98, h + 0.008), (r * 0.7, h + 0.02), (r * 0.18, h + 0.026), (0, h + 0.026)], x, y, z, 14, scharf=50)
        kugel('dunkel', 0.012, x, y + h + 0.03, z, seg=6, ringe=4)


def kueche():
    # Wände: Trennwand mit Durchreiche, zwei Seitenwände
    loch = [(12.4, 13.6, 0.95, 1.75)]
    wand_x(KZ - 0.04, KZ + 0.04, KA - 0.04, KB + 0.04, loch, oben='wand_warm', unten='holz_dunkel', leiste='messing', innen=1)
    wand_z(KA - 0.04, KA + 0.04, 0, KZ - 0.04, oben='wand_warm', unten='holz_dunkel', leiste='messing', innen=-1)
    wand_z(KB - 0.04, KB + 0.04, 0, KZ - 0.04, oben='wand_warm', unten='holz_dunkel', leiste='messing', innen=1)
    # weiße Fliesen innen bis 2 m
    wand_x(KZ - 0.058, KZ - 0.038, KA + 0.04, KB - 0.04, loch, oben='fliese', unten=None, h=2.0, sockel=False, innen=None)
    kiste('fliese', KA + 0.038, 0, 0.016, KA + 0.056, 2.0, KZ - 0.04, r=0)
    kiste('fliese', KB - 0.056, 0, 0.016, KB - 0.038, 2.0, KZ - 0.04, r=0)
    kiste('fliese', KA + 0.038, 0, -0.004, KB - 0.038, 2.0, 0.016, r=0)
    for x1, x2, z1, z2 in ((KA + 0.056, KB - 0.056, KZ - 0.065, KZ - 0.04), (KA + 0.056, KA + 0.065, 0.016, KZ - 0.04), (KB - 0.065, KB - 0.056, 0.016, KZ - 0.04),
                           (KA + 0.056, 12.78, 0.012, 0.025), (13.82, KB - 0.056, 0.012, 0.025)):
        kiste('alu', x1, 2.0, z1, x2, 2.015, z2, r=0.003)
    # Durchreiche: Einfassung zur Gangseite und Ablage
    for x1, x2, y1, y2 in ((12.375, 12.4, 0.95, 1.775), (13.6, 13.625, 0.95, 1.775), (12.375, 13.625, 1.75, 1.775)):
        kiste('alu', x1, y1, KZ + 0.04, x2, y2, KZ + 0.062, r=0.004)
    kiste('chrom', 12.4, 0.94, KZ - 0.04, 13.6, 0.99, KZ + 0.26, r=0.008, seg=2)
    kiste('stahl', 12.4, 0.91, KZ + 0.1, 13.6, 0.94, KZ + 0.26, r=0.004)
    platte(12.8, 0.99, KZ + 0.15)
    kugel('gericht', 0.058, 12.8, 1.005, KZ + 0.15, sy=0.35, seg=12, ringe=5)
    for dx, dz in ((-0.07, 0.05), (0.075, 0.03), (0.0, -0.075)):
        kugel('kartoffel', 0.026, 12.8 + dx, 1.008, KZ + 0.15 + dz, sy=0.7, seg=8, ringe=4)
    # Edelstahltisch
    kiste('stahl', 12.25, 0.84, 0.15, 13.75, 0.88, 0.75, r=0.008, seg=2)
    kiste('stahl', 12.27, 0.77, 0.17, 13.73, 0.84, 0.73, r=0.004)
    for x in (12.295, 13.705):
        for z in (0.195, 0.705):
            kiste('stahl', x - 0.018, 0.02, z - 0.018, x + 0.018, 0.82, z + 0.018, r=0.004)
            kiste('gummi', x - 0.025, 0.0, z - 0.025, x + 0.025, 0.02, z + 0.025, r=0.004)
    kiste('stahl', 12.27, 0.13, 0.17, 13.73, 0.155, 0.73, r=0.004)                           # Unterboden
    topf(12.55, 0.155, 0.45, 0.11, 0.12, 'stahl')
    topf(12.83, 0.155, 0.45, 0.095, 0.1, 'topf_blau')
    topf(13.12, 0.155, 0.45, 0.085, 0.09, 'topf_rot')
    # Herd (steht auf dem Tisch) mit Töpfen und Pfanne
    hx, hz = 13.3, 0.45
    kiste('stahl', 12.95, 0.878, 0.2, 13.65, 1.0, 0.7, r=0.01, seg=2)
    kiste('dunkel', 12.97, 0.997, 0.22, 13.63, 1.006, 0.68, r=0.004)
    for bx_, bz in ((hx - 0.17, hz - 0.12), (hx + 0.17, hz - 0.12), (hx - 0.17, hz + 0.12), (hx + 0.17, hz + 0.12)):
        dreh('stahl', [(0.07, 1.003), (0.07, 1.009), (0.04, 1.011), (0.0, 1.006)], bx_, 0, bz, 14, scharf=70)
    for x in (13.1, 13.22, 13.38, 13.5):
        rohr('dunkel', [(x, 0.955, 0.695), (x, 0.955, 0.718)], 0.013, seg=8)
    rohr('chrom', [(13.06, 0.915, 0.716), (13.06, 0.915, 0.704), (13.54, 0.915, 0.704), (13.54, 0.915, 0.716)], 0.007, seg=6, rund=0.01)
    topf(hx - 0.17, 1.006, hz - 0.12, 0.1, 0.125, 'chrom')
    topf(hx + 0.17, 1.006, hz - 0.12, 0.085, 0.11, 'topf_rot')
    topf(hx - 0.17, 1.006, hz + 0.12, 0.075, 0.09, 'topf_blau')
    px, pz = hx + 0.17, hz + 0.12                                                            # Pfanne mit Pfannkuchen
    dreh('dunkel', [(0.075, 0), (0.1, 0.012), (0.105, 0.04), (0.098, 0.04), (0.09, 0.012), (0.0, 0.008)], px, 1.006, pz, 14, scharf=50)
    kugel('gelb', 0.082, px, 1.016, pz, sy=0.06, seg=12, ringe=4)
    rohr('dunkel', [(px, 1.03, pz + 0.1), (px, 1.035, pz + 0.16), (px, 1.045, pz + 0.2)], 0.008, seg=6, rund=0.03)
    # Dunstabzug über dem Herd (Klickfläche 1,0 × 0,5 × 0,5 m) mit Fettfilter, Lampe und Rohr
    stumpf('stahl', 1.8, (12.8, 0.016, 13.8, 0.53), 2.1, (13.15, 0.016, 13.45, 0.3))
    kiste('stahl', 13.15, 2.09, 0.016, 13.45, 2.3, 0.3, r=0.008)
    kiste('dunkel', 12.84, 1.786, 0.04, 13.76, 1.8, 0.49, r=0.003)
    for i in range(10):
        kiste('stahl', 12.86 + i * 0.09, 1.78, 0.045, 12.89 + i * 0.09, 1.7865, 0.485, r=0)
    kiste('leuchte_warm', 13.3, 1.776, 0.08, 13.7, 1.783, 0.2, r=0)
    flaechenlicht(13.3, 1.77, 0.3, 0.8, 0.3, (0, -1, 0.2), 3, WARM)  # noqa: F405
    for x in (13.2, 13.4):
        rohr('stahl', [(x, 2.3, 0.15), (x, 2.6, 0.15)], 0.012, seg=6)
    # Rückwand: Regalbrett mit Tellern und Schüsseln, Hakenleiste mit Küchengerät (alles bis 12 cm tief)
    kiste('stahl', 12.3, 1.18, 0.014, 14.7, 1.205, 0.12, r=0.004)
    for x in (12.4, 14.6):
        kiste('stahl', x - 0.01, 1.1, 0.014, x + 0.01, 1.18, 0.1, r=0.003)
    for x, n in ((12.5, 7), (12.78, 5), (14.2, 6)):
        dreh('porzellan', [pp for k in range(n) for pp in ((0.07, k * 0.014), (0.1, k * 0.014 + 0.012), (0.098, k * 0.014 + 0.015))] + [(0.07, n * 0.014)], x, 1.205, 0.066, 14, scharf=70)
    for x in (14.45, 14.6):
        dreh('topf_blau', [(0.04, 0), (0.05, 0.006), (0.052, 0.07), (0.0, 0.07)], x, 1.205, 0.07, 10)
    kiste('stahl', 12.3, 1.66, 0.014, 14.7, 1.68, 0.03, r=0.004)
    for i, x in enumerate((12.5, 12.65, 13.9, 14.05, 14.2, 14.35, 14.5)):
        rohr('chrom', [(x, 1.665, 0.03), (x, 1.665, 0.045), (x, 1.62, 0.05)], 0.004, seg=5)
        if i in (0, 3):                                                                       # Schöpfkelle
            rohr('stahl', [(x, 1.62, 0.05), (x, 1.46, 0.05)], 0.005, seg=5)
            dreh('stahl', [(0.04, 0.0), (0.045, 0.02), (0.0, 0.0)], x, 1.4, 0.05, 10, scharf=70)
        elif i in (1, 4):                                                                     # Pfannenwender
            rohr('stahl', [(x, 1.62, 0.05), (x, 1.5, 0.05)], 0.005, seg=5)
            kiste('stahl', x - 0.04, 1.4, 0.046, x + 0.04, 1.5, 0.054, r=0.002)
        elif i in (2, 5):                                                                     # Schneebesen
            rohr('stahl', [(x, 1.62, 0.05), (x, 1.52, 0.05)], 0.005, seg=5)
            dreh('stahl', [(0.0, 1.52), (0.03, 1.48), (0.025, 1.42), (0.0, 1.4)], x, 0.0, 0.05, 8, scharf=70)
        else:
            rohr('holz', [(x, 1.62, 0.05), (x, 1.47, 0.05)], 0.007, seg=5)
    flaechenlicht(13.0, H - 0.05, 0.65, 0.9, 0.4, (0, -1, 0), 9, WARM)  # noqa: F405
