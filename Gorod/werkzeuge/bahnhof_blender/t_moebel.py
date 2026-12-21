"""Teile-Skript „Möbel“ der Wartehalle (Plan `halle`): Bänke, Bahnhofsuhr, Kronleuchter, Pflanzen, Lautsprecher, Urnen,
Reisetasche und Rollkoffer.

Maße und Lagen kommen aus module/vokzal/raum3d.js (Klickflächen bleiben dort). Zifferblatt und Zeiger zeichnet weiter die App (Rahmen von Plakat, Karte und Schild baut t_halle).

Auch vom Bahnsteig benutzbar (ohne Nebenwirkung beim Import): holzbank(x, z, ry, laenge), urne(x, z), lautsprecher(x, y, z, ry).
`ry` in Radiant wie in three.js (die Sitzfläche der Bank zeigt bei ry = 0 nach Norden, der Lautsprecher nach Süden).
"""
import math
import os
import random

import bmesh
from mathutils import Matrix, Vector

from werkstatt import *  # noqa: F403
from werkstatt import LEUCHTEN, TEILE, drehe, fertig, material


# ------------------------------------------------------------------ Hilfen
def _stoffe():
    """Nur die Materialien, die es noch nicht in stoffe.py / werkstatt.py gibt."""
    material('koffer_rot', '#c8553d', glanz=0.55, rau=0.35)
    material('blatt_dunkel', '#2f6a3c', glanz=0.45, rau=0.35, doppel=True)
    material('erde', '#4a3626', glanz=0.0, rau=0.9)


def _gedreht(n0, m0, mitte, achse, grad):
    """Alles, was seit den Zählerständen n0 (Teile) / m0 (Leuchten) entstanden ist, um `mitte` drehen."""
    for o in TEILE[n0:] + LEUCHTEN[m0:]:
        drehe(o, mitte, achse, grad)


def _stand():
    return len(TEILE), len(LEUCHTEN)


def _dreiecke(n0, m0):
    """Dreieckszahl der seit (n0, m0) gebauten Teile (nur zum Prüfen des Budgets)."""
    summe = 0
    for o in TEILE[n0:] + LEUCHTEN[m0:]:
        o.data.calc_loop_triangles()
        summe += len(o.data.loop_triangles)
    return summe


def _prisma(mat, xa, xb, p0, p1, dicke, ext=0.0, oz=0.0):
    """Leiste entlang x (xa … xb), Querschnitt in der Ebene (lz, y): ein Rechteck von p0 nach p1 (Länge) mal `dicke`
    (Normale „nach unten“ = (ty, −tz)). ext verlängert beide Enden (für knickfreie Gelenke). z = oz + lz."""
    p0, p1 = Vector(p0), Vector(p1)
    t = (p1 - p0).normalized()
    n = Vector((t.y, -t.x))
    a, b = p0 - t * ext, p1 + t * ext
    ecken = [a + n * dicke / 2, b + n * dicke / 2, b - n * dicke / 2, a - n * dicke / 2]
    bm = bmesh.new()
    v = [[bm.verts.new((x, q.y, oz + q.x)) for q in ecken] for x in (xa, xb)]
    bm.faces.new(v[0]); bm.faces.new(v[1])
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((v[0][i], v[0][j], v[1][j], v[1][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return fertig(bm, mat, scharf=30)


def _lathe(mat, profil, x, y, z, achse='y', seg=16, geschlossen=False, pruefen=False, scharf=60):
    """Drehkörper um die senkrechte ('y') oder die z-Achse; profil = [(Radius, Höhe/Tiefe) …].
    geschlossen: letzter Ring wird mit dem ersten verbunden (Torus, Ring); pruefen: Flächen nach außen richten (nur bei dichten Körpern)."""
    bm = bmesh.new()

    def pkt(r, h, i):
        w = 2 * math.pi * i / seg
        if achse == 'y':
            return (x + r * math.cos(w), y + h, z + r * math.sin(w))
        return (x + r * math.cos(w), y + r * math.sin(w), z + h)
    ringe = [[bm.verts.new(pkt(0, h, 0))] if r < 1e-5 else [bm.verts.new(pkt(r, h, i)) for i in range(seg)] for r, h in profil]
    paare = list(zip(ringe, ringe[1:])) + ([(ringe[-1], ringe[0])] if geschlossen else [])
    for a, b in paare:
        for i in range(seg):
            j = (i + 1) % seg
            e = list(dict.fromkeys([a[i % len(a)], a[j % len(a)], b[j % len(b)], b[i % len(b)]]))
            if len(e) > 2:
                bm.faces.new(e)
    if pruefen or geschlossen:
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return fertig(bm, mat, scharf=scharf)


def _torus(mat, R, r, x, y, z, seg_rohr=5, seg_ring=20):
    prof = [(R + r * math.cos(math.radians(-90 + 360 * k / seg_rohr)), r * math.sin(math.radians(-90 + 360 * k / seg_rohr))) for k in range(seg_rohr)]
    return _lathe(mat, prof, x, y, z, 'y', seg_ring, geschlossen=True, scharf=80)


# ------------------------------------------------------------------ Holzbank
# Mittellinie von Sitz und Lehne in der Ebene (lz, y); lz > 0 = Rückseite (bei ry = 0 Süden), Sitzende blicken nach −z
_BANK = [(-0.22, 0.47), (-0.11, 0.445), (0.0, 0.435), (0.10, 0.44), (0.16, 0.475), (0.19, 0.60), (0.205, 0.76), (0.20, 0.93)]


def _bogenpunkt(pts, s):
    """Punkt im Abstand s (Bogenlänge) vom Anfang der Linie."""
    for a, b in zip(pts, pts[1:]):
        l = math.dist(a, b)
        if s <= l or b is pts[-1]:
            f = min(1.0, s / l)
            return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        s -= l
    return pts[-1]


def holzbank(x, z, ry=0.0, laenge=3.0):
    """Russische Bahnhofsbank: geschwungene Lattenfläche (Eiche), Gusseisenwangen mit Armlehnen; Mitte (x, z), Länge entlang x
    (vor der Drehung), 0,95 m hoch, 0,5 m tief. ry in Radiant (three.js-Sinn). Meldet nichts an."""
    n0, m0 = _stand()
    L = laenge
    xe = L / 2 - 0.02                                                     # Lattenenden
    # Latten: gleichmäßig auf der Mittellinie verteilt, jede ein gerades Stück (Sehne)
    gesamt = sum(math.dist(a, b) for a, b in zip(_BANK, _BANK[1:]))
    breite, dick = 0.058, 0.024
    zahl = int((gesamt - breite) / (breite + 0.011)) + 1
    abstand = (gesamt - breite) / (zahl - 1)
    for i in range(zahl):
        s = i * abstand
        _prisma('eiche', x - xe, x + xe, _bogenpunkt(_BANK, s), _bogenpunkt(_BANK, s + breite), dick, oz=z)
    # Wangen: unter der Mittellinie entlang (Normale „unten“), Stützen bei ±(L/2 − 0,075) und in der Mitte
    versatz = dick / 2 + 0.015
    unten = []
    for i, p in enumerate(_BANK):
        ts = []
        if i:
            ts.append((Vector(p) - Vector(_BANK[i - 1])).normalized())
        if i + 1 < len(_BANK):
            ts.append((Vector(_BANK[i + 1]) - Vector(p)).normalized())
        t = sum(ts, Vector((0, 0))).normalized()
        unten.append((p[0] + t.y * versatz, p[1] - t.x * versatz))
    stuetzen = [-L / 2 + 0.075, L / 2 - 0.075] if L < 2.2 else [-L / 2 + 0.075, 0.0, L / 2 - 0.075]
    for sx in stuetzen:
        # jedes Teil bekommt eine eigene Dicke, damit keine Flächen deckungsgleich liegen (Flimmern)
        c = x + sx
        for i, (a, b) in enumerate(zip(unten, unten[1:])):
            e = 0.0205 - 0.0007 * (i % 2)
            _prisma('gusseisen', c - e, c + e, a, b, 0.03, ext=0.015, oz=z)
        _prisma('gusseisen', c - 0.019, c + 0.019, (unten[0][0] - 0.005, unten[0][1] - 0.02), (-0.2, 0.012), 0.03, ext=0.0, oz=z)   # Vorderbein
        _prisma('gusseisen', c - 0.019, c + 0.019, (unten[4][0], unten[4][1] - 0.01), (0.22, 0.012), 0.03, ext=0.0, oz=z)          # Hinterbein
        _prisma('gusseisen', c - 0.035, c + 0.035, (-0.245, 0.012), (-0.165, 0.012), 0.024, oz=z)                 # Fußplatten
        _prisma('gusseisen', c - 0.035, c + 0.035, (0.165, 0.012), (0.245, 0.012), 0.024, oz=z)
    for sx in (stuetzen[0], stuetzen[-1]):                               # Armlehnen an beiden Enden
        c = x + sx
        _prisma('gusseisen', c - 0.018, c + 0.018, (-0.20, 0.45), (-0.20, 0.64), 0.03, ext=0.015, oz=z)
        _prisma('gusseisen', c - 0.025, c + 0.025, (-0.215, 0.64), (0.17, 0.66), 0.04, ext=0.0, oz=z)
    # kleine Messingplakette mittig auf der oberen Lehnenlatte (zur Sitzseite)
    s = gesamt - breite - 2 * abstand
    p0, p1 = _bogenpunkt(_BANK, s + 0.01), _bogenpunkt(_BANK, s + breite - 0.01)
    t = (Vector(p1) - Vector(p0)).normalized()
    ob = Vector((-t.y, t.x)) * (dick / 2 + 0.0015)                       # nach oben/vorn
    _prisma('messing', x - 0.08, x + 0.08, Vector(p0) + ob, Vector(p1) + ob, 0.005, oz=z)
    _gedreht(n0, m0, (x, 0, z), 'y', math.degrees(ry))


# ------------------------------------------------------------------ Urne
def urne(x, z):
    """Abfalleimer aus Stahl mit Messingband und Innenraum: r ≤ 0,2, Höhe 0,77. Meldet nichts an."""
    _lathe('stahl', [(0.12, 0.0), (0.15, 0.012), (0.145, 0.045), (0.165, 0.2), (0.185, 0.5), (0.198, 0.7), (0.205, 0.735),
                     (0.205, 0.77), (0.18, 0.77), (0.17, 0.74)], x, 0, z, 'y', 16, scharf=60)
    _lathe('dunkel', [(0.17, 0.74), (0.165, 0.6), (0.0, 0.6)], x, 0, z, 'y', 16)                          # Innenraum
    _lathe('messing', [(0.1776, 0.33), (0.1815, 0.335), (0.1815, 0.375), (0.1776, 0.38)], x, 0, z, 'y', 16, geschlossen=True)  # Band


# ------------------------------------------------------------------ Lautsprecher
def lautsprecher(x, y, z, ry=0.0):
    """Wandlautsprecher 0,36 × 0,48 × 0,24, um 17° nach unten geneigt, Gitterstäbe vorn, Halterung hinten.
    Vorderseite bei ry = 0 nach Süden (+z), bei π/2 nach Osten. Meldet nichts an."""
    n0, m0 = _stand()
    kiste('gusseisen', x - 0.18, y - 0.24, z - 0.12, x + 0.18, y + 0.24, z + 0.12, r=0.012, seg=1)
    for i in range(7):                                                     # Gitterstäbe auf der Vorderseite
        yy = y - 0.19 + i * 0.0633
        kiste('stahl', x - 0.14, yy - 0.012, z + 0.115, x + 0.14, yy + 0.012, z + 0.126, r=0)
    kiste('stahl', x - 0.155, y - 0.215, z + 0.115, x - 0.14, y + 0.215, z + 0.126, r=0)              # Seitenholme
    kiste('stahl', x + 0.14, y - 0.215, z + 0.115, x + 0.155, y + 0.215, z + 0.126, r=0)
    _gedreht(n0, m0, (x, y, z), 'x', math.degrees(0.3))
    kiste('stahl', x - 0.03, y + 0.07, z - 0.23, x + 0.03, y + 0.13, z - 0.09, r=0)                    # Arm zur Wand
    kiste('stahl', x - 0.07, y + 0.05, z - 0.235, x + 0.07, y + 0.15, z - 0.225, r=0)                  # Wandplatte
    for o in TEILE[n0:]:                                                   # alles gemeinsam in Blickrichtung drehen
        drehe(o, (x, y, z), 'y', math.degrees(ry))


# ------------------------------------------------------------------ Bahnhofsuhr (Doppeluhr) – Zifferblätter zeichnet die App
def bahnhofsuhr(x=0.0, y=4.7, z=6.0):
    """Doppeluhr (zwei Zifferblätter r 0,5 bei z ± 0,053) in Messingring; Aufhängung zur Decke (6,4)."""
    _lathe('gusseisen', [(0, -0.043), (0.52, -0.043), (0.52, 0.043), (0, 0.043)], x, y, z, 'z', 36, pruefen=True)     # Gehäusekern
    _lathe('messing', [(0.495, -0.068), (0.53, -0.076), (0.6, -0.056), (0.6, 0.056), (0.53, 0.076), (0.495, 0.068)],
           x, y, z, 'z', 36, geschlossen=True, scharf=50)                                                           # Lünette
    # Aufhängung: Hülse auf dem Gehäuse, Stange, Baldachin an der Decke
    _lathe('messing', [(0.095, y + 0.595), (0.06, y + 0.65), (0.034, y + 0.7), (0.034, y + 0.74)], x, 0, z, 'y', 10)
    rohr('gusseisen', [(x, y + 0.7, z), (x, 6.45, z)], 0.024, seg=6)
    _lathe('messing', [(0.032, 6.27), (0.05, 6.32), (0.085, 6.37), (0.1, 6.41)], x, 0, z, 'y', 10)
    # seitliche Zierknäufe an der Lünette (hinten und vorn gleich)
    for dz in (-0.06, 0.06):
        kugel('messing', 0.022, x, y + 0.62, z + dz, seg=8, ringe=4)


# ------------------------------------------------------------------ Kronleuchter
def kronleuchter(x, z, ringhoehe=5.25):
    """Messingkronleuchter: Baldachin, Stange, Nabe, Ring r 0,5 mit acht Glaskugeln, vier Speichen. Decke bei 6,4."""
    y = ringhoehe
    _lathe('messing', [(0.03, 6.29), (0.05, 6.33), (0.1, 6.38), (0.13, 6.41)], x, 0, z, 'y', 10)                    # Baldachin
    rohr('messing', [(x, 6.32, z), (x, y + 0.2, z)], 0.02, seg=6)
    kugel('messing', 0.065, x, y + 0.2, z, seg=8, ringe=4)                                                          # Nabe
    _lathe('messing', [(0.0, y - 0.02), (0.04, y + 0.06), (0.05, y + 0.14), (0.02, y + 0.17)], x, 0, z, 'y', 8)     # Zapfen unter der Nabe
    _torus('messing', 0.5, 0.027, x, y, z, 5, 24)
    for k in range(4):                                                                                               # Speichen
        w = math.pi / 2 * k
        rohr('messing', [(x, y + 0.2, z), (x + 0.26 * math.cos(w), y + 0.07, z + 0.26 * math.sin(w)), (x + 0.5 * math.cos(w), y, z + 0.5 * math.sin(w))],
             0.011, seg=4)
    for k in range(8):                                                                                               # Glaskugeln
        w = math.pi / 4 * k + math.pi / 8
        kugel('lampenglas', 0.062, x + 0.5 * math.cos(w), y + 0.085, z + 0.5 * math.sin(w), sy=1.2, seg=8, ringe=4)


# ------------------------------------------------------------------ Pflanzen
def _topf(x, z):
    _lathe('terrakotta', [(0.15, 0.025), (0.19, 0.04), (0.215, 0.2), (0.262, 0.46), (0.283, 0.485), (0.283, 0.545), (0.265, 0.553),
                          (0.252, 0.53), (0.248, 0.5)], x, 0, z, 'y', 14)
    _lathe('terrakotta', [(0.2, 0.0), (0.29, 0.008), (0.31, 0.03), (0.15, 0.035)], x, 0, z, 'y', 14)             # Untersetzer
    _lathe('erde', [(0.25, 0.5), (0.2, 0.515), (0, 0.52)], x, 0, z, 'y', 12)


def _wedel(x, z, phi, R, H, rng, fieder=10):
    """Ein Palmwedel: gebogene Mittelrippe mit paarigen Fiederblättchen. phi = Richtung, R = Ausladung, H = Höhe."""
    y0, up = 0.53 + 0.004 * (phi % 1.0), Vector((0, 1, 0))
    pts = []
    for i in range(6):
        s = i / 5
        d = 0.035 + R * s ** 1.3
        pts.append(Vector((x + math.cos(phi) * d, y0 + H * (1.7 * s - 0.95 * s * s), z + math.sin(phi) * d)))
    rohr('blatt', [tuple(p) for p in pts], 0.0065, seg=4)
    for j in range(fieder):
        s = 0.3 + 0.68 * j / (fieder - 1)
        i = min(4, int(s * 5))
        f = s * 5 - i
        p = pts[i].lerp(pts[i + 1], f) + up * rng.uniform(-0.009, 0.009)
        t = (pts[i + 1] - pts[i]).normalized()
        seite = up.cross(t).normalized()
        laenge = 0.27 * (1 - 0.5 * abs(s - 0.62)) * (0.9 + 0.2 * rng.random())
        for sg in (-1, 1):
            d = (t * 0.45 + seite * rng.uniform(0.75, 0.95) * sg + Vector((0, -0.3 + rng.uniform(-0.12, 0.12), 0))).normalized()
            tip = p + d * laenge
            if math.hypot(tip.x - x, tip.z - z) > 0.45:                   # nicht über die Klickfläche (±0,42) hinaus
                laenge *= max(0.35, (0.45 - math.hypot(p.x - x, p.z - z)) / (math.hypot(tip.x - x, tip.z - z) - math.hypot(p.x - x, p.z - z)))
                tip = p + d * laenge
            m1 = p + d * laenge * 0.5 + up * rng.uniform(0.012, 0.03)
            p2 = p + d * laenge + Vector((0, -0.06, 0))
            w = (t - d * t.dot(d)).normalized()
            w = Matrix.Rotation(rng.uniform(-0.45, 0.45), 3, d) @ w          # Blättchen leicht verdreht: keine parallelen Flächen
            bm = bmesh.new()
            a1, a2 = bm.verts.new(p + w * 0.017), bm.verts.new(p - w * 0.017)
            b1, b2 = bm.verts.new(m1 + w * 0.026), bm.verts.new(m1 - w * 0.026)
            c = bm.verts.new(p2)
            bm.faces.new((a1, a2, b2, b1)); bm.faces.new((b1, b2, c))
            fertig(bm, 'blatt', scharf=80)


def palme(x, z):
    """Zimmerpalme (Areka) im Terrakottatopf, Wedel bis 1,65 m hoch, Ausladung ≤ 0,45 m."""
    rng = random.Random(21)
    _topf(x, z)
    for i in range(11):
        phi = i * 2 * math.pi / 11 + rng.uniform(-0.15, 0.15)
        h = 0.95 + 0.5 * (i % 3) / 2 + rng.uniform(0, 0.1)
        _wedel(x, z, phi, 0.16 + 0.26 * (1 - (h - 0.95) / 0.6) * rng.uniform(0.85, 1.0), h, rng)


def _blatt(mat, basis, richtung, laenge, breite, biegung, nu=4):
    """Ein gebogenes Blatt (Gummibaum): Mittellinie sinkt mit `biegung` (Radiant am Ende), V-förmig gefaltet."""
    up = Vector((0, 1, 0))
    d0 = Vector(richtung).normalized()
    achse = d0.cross(up).normalized()
    bm = bmesh.new()
    pos, reihen = Vector(basis), []
    for i in range(nu + 1):
        s = i / nu
        if i:
            dm = Matrix.Rotation(-biegung * (s - 0.5 / nu), 3, achse) @ d0
            pos = pos + dm * laenge / nu
        dd = Matrix.Rotation(-biegung * s, 3, achse) @ d0
        w = breite / 2 * (max(0.1, math.sin(math.pi * s ** 0.7)))
        seite = dd.cross(up).normalized()
        reihen.append([bm.verts.new(pos - seite * w - up * 0.01), bm.verts.new(pos + up * 0.2 * w), bm.verts.new(pos + seite * w - up * 0.01)])
    for a, b in zip(reihen, reihen[1:]):
        for k in range(2):
            bm.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
    return fertig(bm, mat, scharf=80)


def gummibaum(x, z):
    """Gummibaum (Ficus elastica) im Terrakottatopf: schlanker Stamm, glänzende, gebogene Blätter."""
    _topf(x, z)
    stamm = [(x + 0.02, 0.52, z), (x, 0.8, z + 0.03), (x - 0.03, 1.1, z), (x - 0.02, 1.4, z - 0.03), (x, 1.62, z)]
    rohr('eiche_dunkel', stamm, 0.02, seg=5)
    for i in range(44):
        h = 0.64 + i * (1.0 / 43)
        t = (h - 0.52) / (1.62 - 0.52) * 4
        a = min(3, int(t))
        p = Vector(stamm[a]).lerp(Vector(stamm[a + 1]), t - a)
        phi = i * 2.4
        hoch = 0.08 + 0.22 * (h - 0.64)
        d = Vector((math.cos(phi) * math.cos(hoch), math.sin(hoch), math.sin(phi) * math.cos(hoch)))
        _blatt('blatt_dunkel', p + Vector((d.x, 0, d.z)).normalized() * 0.02, d, 0.36 - 0.12 * (h - 0.64), 0.17, 0.8)


# ------------------------------------------------------------------ Gepäck
def reisetasche(x, z):
    """Braune Reisetasche mit zwei Henkeln, Schnallen und Gurt (Klickfläche: x ± 0,18, z ± 0,08, bis 0,3)."""
    tasche(x, 0.0, z, b=0.36, h=0.24, t=0.16, mat='tasche_braun')
    for dx in (-0.1, 0.1):
        kiste('messing', x + dx - 0.012, 0.13, z + 0.08 - 0.004, x + dx + 0.012, 0.16, z + 0.08 + 0.006, r=0)  # Schnallen vorn


def rollkoffer(x, z, ry=0.0):
    """Roter Rollkoffer mit Teleskopgriff, vier Rollen, Gurt und Anhänger (Klickfläche: ±0,225 × ±0,125, bis 0,69)."""
    n0, m0 = _stand()
    b, t, h = 0.44, 0.24, 0.62
    polster('koffer_rot', x - b / 2, 0.06, z - t / 2, x + b / 2, h, z + t / 2, r=0.045, wulst=0.004, rippen=5, achse='x', tief=0.006)
    kiste('dunkel', x - 0.02, 0.1, z + t / 2 - 0.003, x + 0.02, h - 0.04, z + t / 2 + 0.007, r=0)         # Gurt vorn
    for dx in (-0.16, -0.09, 0.09, 0.16):                                                                  # Rippen vorn und hinten
        for sz in (-1, 1):
            kiste('koffer_rot', x + dx - 0.012, 0.12, z + sz * (t / 2 + 0.002) - 0.005, x + dx + 0.012, h - 0.06, z + sz * (t / 2 + 0.002) + 0.005 + sz * 0.006, r=0.003)
    for dx in (-0.09, 0.09):
        rohr('stahl', [(x + dx, h - 0.02, z), (x + dx, 0.675, z)], 0.008, seg=5)                        # Griffstangen
    kiste('dunkel', x - 0.11, 0.655, z - 0.017, x + 0.11, 0.69, z + 0.017, r=0.006)                      # Griff
    kiste('messing', x + 0.11, h - 0.09, z + t / 2 - 0.002, x + 0.15, h - 0.05, z + t / 2 + 0.006, r=0)  # Anhänger
    for dx in (-0.17, 0.17):
        for dz in (-0.08, 0.08):
            rohr('dunkel', [(x + dx - 0.012, 0.026, z + dz), (x + dx + 0.012, 0.026, z + dz)], 0.024, seg=8)
            kiste('dunkel', x + dx - 0.02, 0.03, z + dz - 0.02, x + dx + 0.02, 0.07, z + dz + 0.02, r=0)
    _gedreht(n0, m0, (x, 0, z), 'y', math.degrees(ry))


# ------------------------------------------------------------------ Bauplan
def bau():
    _stoffe()
    for x, z, ry in ((7.5, 9.5, 0.0), (7.5, 6.6, 0.0), (3.0, 9.5, 0.0), (11.4, 8.0, math.pi / 2)):
        holzbank(x, z, ry, 3.0)
    bahnhofsuhr()
    for x in (-6, 0, 6):
        for z in (3, 9):
            kronleuchter(x, z)
    palme(-10.8, 11.0)
    gummibaum(11.1, 11.1)
    for x, y, z, ry in ((-7.5, 4.9, 0.0, 0.0), (-11.8, 4.2, 10.0, math.pi / 2), (11.8, 4.2, 6.2, -math.pi / 2)):
        lautsprecher(x, y, z, ry)
    urne(-2.5, 10.6)
    urne(10.9, 10.9)
    reisetasche(5.4, 9.5)
    rollkoffer(3.6, 5.5)
    if os.environ.get('MOEBEL_ZAEHLEN'):
        n0, m0 = _stand()
        kronleuchter(50, 50)
        print('[Leuchter]', _dreiecke(n0, m0))
