"""Teile-Skript „Hülle“ des Bades (Plan `bad`): Boden, Wände (gefliest bis 1,5 m, in der Duschecke bis 2,1 m, darüber Bordüre und Putz),
Decke, Milchglasfenster in der Nordwand (Laibung 0,2 m tief) mit Fensterbank und Blumentopf, geschlossene Tür in der Südwand mit
Zarge und Klinke, Deckenleuchte, Lüftungsgitter, Steckdose.

Lagen wie in LIESMICH.md (Abschnitt t_huelle). Innenkanten x 0 … 3,8, z −3,4 … 0, Höhe 2,6.
Die Wandflächen sind einseitige Flächen zum Raum hin (nach außen wird nichts gebaut); nur Öffnungen bekommen Laibungen.
Hilfsgröße `d` = Tiefe von der Raumfläche der Wand in die Wand hinein (negativ = in den Raum), `a` = Lage entlang der Wand
(Nord/Süd: x, West/Ost: z). Wand-Kennbuchstaben 'N', 'O', 'S', 'W'.
Eigene Materialien: bh_ton (Blumentopf), bh_gruen (Pflanze).
"""
import bmesh
from mathutils import Vector

from werkstatt import material, kiste, flaeche, dreh, zylinder, rohr, kugel, fertig

X1, X2, Z1, Z2, H = 0.0, 3.8, -3.4, 0.0, 2.6
TH_NORMAL, TH_DUSCHE = 1.5, 2.1
FENSTER = (0.45, 1.45, 1.35, 2.15, 0.2)       # a1, a2, y1, y2, Laibungstiefe (Nordwand)
TUER = (2.6, 3.4, 0.0, 2.05, 0.12)            # a1, a2, y1, y2, Wandtiefe (Südwand)
NORMALEN = {'N': (0, 0, 1), 'S': (0, 0, -1), 'W': (1, 0, 0), 'O': (-1, 0, 0)}

_FLAECHEN = {}                                 # Material → bmesh mit allen Wandflächen


def _stoffe():
    material('bh_ton', '#b5683f', glanz=0.3, rau=0.55)                 # Terrakotta-Topf
    material('bh_gruen', '#3f8a46', glanz=0.45, rau=0.45)              # Blätter


# ------------------------------------------------------------------ Hilfen
def _pos(wand, a, y, d):
    """(Lage entlang der Wand, Höhe, Tiefe in die Wand) → (x, y, z) in App-Koordinaten."""
    return {'N': (a, y, Z1 - d), 'S': (a, y, Z2 + d), 'W': (X1 - d, y, a), 'O': (X2 + d, y, a)}[wand]


def _q(mat, wand, a1, a2, y1, y2, d1, d2, **kw):
    """Quader in Wandkoordinaten."""
    xa, ya, za = _pos(wand, a1, y1, d1)
    xb, yb, zb = _pos(wand, a2, y2, d2)
    return kiste(mat, xa, ya, za, xb, yb, zb, **kw)


def _quad(mat, pts, n):
    """Einseitige Fläche aus vier Punkten (App-Koordinaten); die Vorderseite zeigt nach n."""
    bm = _FLAECHEN.setdefault(mat, bmesh.new())
    p = [Vector(q) for q in pts]
    if (p[1] - p[0]).cross(p[2] - p[1]).dot(Vector(n)) < 0:
        p.reverse()
    bm.faces.new([bm.verts.new(q) for q in p])


def _wandstueck(mat, wand, a1, a2, y1, y2):
    if a2 - a1 < 1e-6 or y2 - y1 < 1e-6:
        return
    _quad(mat, [_pos(wand, a1, y1, 0), _pos(wand, a2, y1, 0), _pos(wand, a2, y2, 0), _pos(wand, a1, y2, 0)], NORMALEN[wand])


def _wand(wand, a0, a1, segs, loecher=()):
    """Wandfläche von a0 bis a1: je Abschnitt (s1, s2, Fliesenhöhe) unten Fliesen, darüber Putz; Löcher (l1, l2, y1, y2) bleiben frei."""
    halt = sorted({a0, a1, *[s for sg in segs for s in sg[:2]], *[b for l in loecher for b in l[:2]]})
    for u, v in zip(halt, halt[1:]):
        m = (u + v) / 2
        th = next(t for s1, s2, t in segs if s1 <= m <= s2)
        loch = next((l for l in loecher if l[0] <= m <= l[1]), None)
        bereiche = [(0.0, H)] if not loch else [(0.0, loch[2]), (loch[3], H)]
        for y1, y2 in bereiche:
            _wandstueck('b_wandfliese', wand, u, v, y1, min(y2, th))
            _wandstueck('b_wand', wand, u, v, max(y1, th), y2)


def _borte(wand, b0, b1, segs, loecher=()):
    """Bordüre (4 cm hoch, 1 cm vorstehend) auf der Oberkante der Fliesen jedes Abschnitts, nicht durch Öffnungen."""
    for s1, s2, th in segs:
        teile = [(max(s1, b0), min(s2, b1))]
        for l in loecher:
            if l[2] < th + 0.04 and l[3] > th:
                teile = [t for u, v in teile for t in ((u, min(v, l[0] - 0.004)), (max(u, l[1] + 0.004), v)) if t[1] - t[0] > 1e-6]
        for u, v in teile:
            if v - u > 1e-6:
                _q('b_borte', wand, u, v, th - 0.005, th + 0.035, -0.01, 0.003, r=0)


# ------------------------------------------------------------------ Boden, Decke, Wände
def boden():
    flaeche('b_bodenfliese', X1, Z1, X2, Z2, 0.0, laengs='x')


def decke():
    flaeche('b_decke', X1, Z1, X2, Z2, H, unten=True)


def waende():
    f = FENSTER
    t = TUER
    # Nord: Duschecke ab x 2,75 bis 2,1; Fenster über der Wanne
    seg_n = [(0.0, 2.75, TH_NORMAL), (2.75, 3.8, TH_DUSCHE)]
    _wand('N', 0.0, 3.8, seg_n, [(f[0], f[1], f[2], f[3])])
    # Ost: Duschecke z −3,4 … −2,4
    seg_o = [(-3.4, -2.4, TH_DUSCHE), (-2.4, 0.0, TH_NORMAL)]
    _wand('O', -3.4, 0.0, seg_o)
    # West und Süd (Tür)
    _wand('W', -3.4, 0.0, [(-3.4, 0.0, TH_NORMAL)])
    seg_s = [(0.0, 3.8, TH_NORMAL)]
    _wand('S', 0.0, 3.8, seg_s, [(t[0], t[1], t[2], t[3])])
    # Bordüren: Nord und Süd ganz, West und Ost dazwischen (so überdecken sich keine Flächen)
    _borte('N', 0.0, 3.8, seg_n, [(f[0], f[1], f[2], f[3])])
    _borte('S', 0.0, 3.8, seg_s, [(t[0], t[1], t[2], t[3])])
    _borte('W', -3.39, -0.01, [(-3.4, 0.0, TH_NORMAL)])
    _borte('O', -3.39, -0.01, seg_o)
    # Laibung des Fensters (Seiten und Sturz, 0,2 m tief; unten deckt die Fensterbank)
    a1, a2, y1, y2, tf = f
    _quad('b_wand', [(a1, y1, Z1), (a1, y1, Z1 - tf), (a1, y2, Z1 - tf), (a1, y2, Z1)], (1, 0, 0))
    _quad('b_wand', [(a2, y1, Z1), (a2, y1, Z1 - tf), (a2, y2, Z1 - tf), (a2, y2, Z1)], (-1, 0, 0))
    _quad('b_wand', [(a1, y2, Z1), (a2, y2, Z1), (a2, y2, Z1 - tf), (a1, y2, Z1 - tf)], (0, -1, 0))


def flaechen_fertig():
    for mat, bm in _FLAECHEN.items():
        fertig(bm, mat)
    _FLAECHEN.clear()


# ------------------------------------------------------------------ Fenster
def fenster():
    """Weißer Rahmen mittig in der Laibung (6 … 12 cm tief), Setzholz in der Mitte, Milchglas, Griff, Fensterbank, Blumentopf."""
    a1, a2, y1, y2, _ = FENSTER
    L, b, e = 'b_lack', 0.045, 0.002
    d1, d2 = 0.06, 0.12
    _q(L, 'N', a1 - e, a2 + e, y1 - e, y1 + b, d1, d2, r=0)                       # unten
    _q(L, 'N', a1 - e, a2 + e, y2 - b, y2 + e, d1, d2, r=0)                       # oben
    _q(L, 'N', a1 - e, a1 + b, y1 + b, y2 - b, d1, d2, r=0)                       # links
    _q(L, 'N', a2 - b, a2 + e, y1 + b, y2 - b, d1, d2, r=0)                       # rechts
    m = (a1 + a2) / 2
    _q(L, 'N', m - 0.02, m + 0.02, y1 + b - 0.004, y2 - b + 0.004, 0.055, 0.115, r=0.003)   # Setzholz (steht 5 mm vor)
    # Milchglas: sitzt im Rahmen, leuchtet
    kiste('b_milchglas', a1 + b - 0.005, y1 + b - 0.005, Z1 - 0.1, a2 - b + 0.005, y2 - b + 0.005, Z1 - 0.09, r=0)
    # Fenstergriff am Setzholz (Rosette und Hebel, Chrom)
    rohr('chrom', [(m, 1.78, Z1 - 0.057), (m, 1.78, Z1 - 0.045)], 0.012, seg=10)
    rohr('chrom', [(m, 1.78, Z1 - 0.049), (m, 1.78, Z1 - 0.036), (m, 1.69, Z1 - 0.036)], 0.007, seg=8, rund=0.01)
    # Fensterbank (Stein), reicht durch die Laibung bis an den Rahmen
    kiste('b_stein', 0.4, 1.33, Z1 - 0.19, 1.5, 1.36, Z1 + 0.18, r=0.004)
    topf()


def topf():
    """Blumentopf (Terrakotta) mit Efeutute auf der Fensterbank, Mitte x 1,3, z −3,3; Fensterbank oben bei y 1,36."""
    x, z, y = 1.3, -3.3, 1.362
    dreh('bh_ton', [(0, 0), (0.05, 0), (0.07, 0.08), (0.082, 0.082), (0.082, 0.1), (0.07, 0.1)], x, y, z, seg=12)
    zylinder('dunkel', 0.066, 0.004, x, y + 0.099, z, seg=12, fase=0.0)               # Erde
    trieb = [((0.00, 0.30, 0.00), 0.045), ((-0.03, 0.23, 0.03), 0.04), ((0.04, 0.2, -0.03), 0.04), ((0.05, 0.14, 0.04), 0.035),
             ((-0.05, 0.14, -0.03), 0.035), ((0.0, 0.19, 0.05), 0.035), ((-0.04, 0.25, -0.02), 0.035)]
    for (dx, dy, dz), r in trieb:
        rohr('bh_gruen', [(x, y + 0.1, z), (x + dx * 0.6, y + 0.1 + dy * 0.6, z + dz * 0.6)], 0.003, seg=5)
        kugel('bh_gruen', r, x + dx, y + 0.1 + dy, z + dz, sy=0.3, seg=8, ringe=4)


# ------------------------------------------------------------------ Tür
def tuer():
    """Geschlossene Tür in der Südwand x 2,6 … 3,4: Zarge mit Verkleidung, Schwelle, Blatt mit zwei Füllungen (Innenseite z −0,03), Klinke."""
    a1, a2, y1, y2, dw = TUER
    L = 'b_lack'
    # Futter in der Laibung
    _q(L, 'S', a1 - 0.002, a1 + 0.03, 0.0, y2 - 0.03, -0.004, dw, r=0)
    _q(L, 'S', a2 - 0.03, a2 + 0.002, 0.0, y2 - 0.03, -0.004, dw, r=0)
    _q(L, 'S', a1 - 0.002, a2 + 0.002, y2 - 0.03, y2 + 0.002, -0.004, dw, r=0)
    _q('b_stein', 'S', a1, a2, -0.01, 0.012, -0.004, dw, r=0.002)                     # Schwelle
    # Verkleidung zum Raum (7 cm breit, 2 cm stark)
    _q(L, 'S', a1 - 0.07, a1 + 0.004, -0.01, y2 + 0.002, -0.02, 0.004, r=0.003)
    _q(L, 'S', a2 - 0.004, a2 + 0.07, -0.01, y2 + 0.002, -0.02, 0.004, r=0.003)
    _q(L, 'S', a1 - 0.07, a2 + 0.07, y2 + 0.002, y2 + 0.07, -0.02, 0.004, r=0.003)
    # Blatt (4 cm stark), Innenseite bei z −0,03, mit zwei Füllungen
    _q(L, 'S', a1 + 0.028, a2 - 0.028, 0.012, y2 - 0.03, -0.03, 0.01, r=0.003)
    for fy1, fy2 in ((0.15, 0.95), (1.15, 1.95)):
        _q(L, 'S', a1 + 0.14, a2 - 0.14, fy1, fy2, -0.037, -0.029, r=0.004)
    # Klinke an der Westseite (x 2,7, y 1,05): Rosette, Hebel zeigt zur Mitte, Chrom
    kx, ky = 2.7, 1.05
    rohr('chrom', [(kx, ky, -0.028), (kx, ky, -0.036)], 0.026, seg=14)
    rohr('chrom', [(kx, ky, -0.034), (kx, ky, -0.062), (kx + 0.12, ky, -0.062)], 0.009, seg=8, rund=0.02)
    rohr('dunkel', [(kx, ky - 0.075, -0.028), (kx, ky - 0.075, -0.034)], 0.005, seg=6)    # Schlüsselloch


# ------------------------------------------------------------------ Deckenleuchte, Lüftungsgitter, Steckdose
def deckenleuchte():
    """Runde Leuchte, Mitte x 1,9, z −1,7, Unterseite y 2,52, Durchmesser 0,42."""
    x, z = 1.9, -1.7
    zylinder('chrom', 0.216, 0.02, x, 2.58, z, seg=24, fase=0.004)
    dreh('b_lampe', [(0, 0), (0.19, 0), (0.205, 0.012), (0.21, 0.05), (0.2, 0.078), (0.0, 0.078)], x, 2.52, z, seg=24)


def lueftung():
    """Gitter an der Nordwand x 2,15 … 2,45, y 2,25 … 2,45: weißer Rahmen, dunkler Grund, fünf Lamellen."""
    L = 'b_lack'
    x1, x2, y1, y2 = 2.15, 2.45, 2.25, 2.45
    b = 0.02
    _q(L, 'N', x1, x2, y1, y1 + b, -0.014, 0.012, r=0)
    _q(L, 'N', x1, x2, y2 - b, y2, -0.014, 0.012, r=0)
    _q(L, 'N', x1, x1 + b, y1 + b, y2 - b, -0.014, 0.012, r=0)
    _q(L, 'N', x2 - b, x2, y1 + b, y2 - b, -0.014, 0.012, r=0)
    _quad('dunkel', [(x1 + b, y1 + b, Z1 + 0.006), (x2 - b, y1 + b, Z1 + 0.006), (x2 - b, y2 - b, Z1 + 0.006), (x1 + b, y2 - b, Z1 + 0.006)], (0, 0, 1))
    n, h = 5, 0.012
    schritt = (y2 - y1 - 2 * b) / n
    for i in range(n):
        ya = y1 + b + schritt * (i + 0.5) - h / 2
        _q(L, 'N', x1 + b - 0.002, x2 - b + 0.002, ya, ya + h, -0.011, 0.002, r=0)


def steckdose():
    """Ostwand neben dem Spiegel: x 3,79 … 3,8, y 1,1 … 1,18, z −0,38 … −0,3 (Platte, Einsatz, zwei Steckkontakte)."""
    _q('b_lack', 'O', -0.38, -0.3, 1.1, 1.18, -0.01, 0.0, r=0.002)
    rohr('weiss', [(3.791, 1.14, -0.34), (3.7835, 1.14, -0.34)], 0.025, seg=12)
    for dz in (-0.011, 0.011):
        rohr('dunkel', [(3.786, 1.14, -0.34 + dz), (3.7825, 1.14, -0.34 + dz)], 0.0035, seg=6)


# ------------------------------------------------------------------ Gesamtbau
def bau():
    _stoffe()
    _FLAECHEN.clear()
    boden()
    decke()
    waende()
    flaechen_fertig()
    fenster()
    tuer()
    deckenleuchte()
    lueftung()
    steckdose()
