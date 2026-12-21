"""Teile-Skript „Hülle“ der Küche (Plan `kueche`): Boden (Dielen), Wände mit Fenster- und Türöffnungen, Decke, drei Deckenbalken,
beide Fenster (weiße Rahmen mit Falz, Kreuz, Griff, Fensterbänke), Gardinen samt Stangen, zwei geschlossene Türen mit Zargen,
Sockelleisten und drei Steckdosen.

Maße und Lagen wie in module/kukhnya/kueche_moebel.js (Z. 14–80, 143–146) und kueche_masse.js: Innenkanten x 1,7 … 6,5, z −5,5 … 0,8,
Höhe 2,7; Wände 12 cm nach außen. Fenster Nord x 3,2 … 5,0 und Ost z −3,4 … −1,6 (je y 1,0 … 2,2), Türen West z −0,3 … 0,7 und
Süd x 2,1 … 3,1 (je 2,1 hoch). Hinter den Fenstern ist nichts (den Garten zeichnet die App), also keine Scheiben.

Hilfsgröße `d` = Tiefe von der Raumfläche der Wand in die Wand hinein (negativ = in den Raum hinein); `a` = Lage entlang der Wand
(Nord/Süd: x, Ost/West: z). Wand-Kennbuchstaben: 'N', 'O', 'S', 'W'.
Eigenes Material: kh_borte (blaue Gardinenborte, beidseitig sichtbar).
"""
from werkstatt import *  # noqa: F403
from werkstatt import kiste, flaeche, vorhang, rohr, kugel, material

X1, X2, Z1, Z2, H = 1.7, 6.5, -5.5, 0.8, 2.7
DICK = 0.12                       # Wanddicke nach außen
HW = H + 0.02                     # Wände ragen 2 cm über die Decke (keine deckungsgleichen Flächen oben)
FENSTER_N = (3.2, 5.0, 1.0, 2.2)  # a1, a2, y1, y2
FENSTER_O = (-3.4, -1.6, 1.0, 2.2)
TUER_H = 2.1


def _stoffe():
    """Nur, was es in stoffe.py / werkstatt.py nicht gibt."""
    material('kh_borte', '#1f4a9a', 'gewebe', 0.08, doppel=True)       # blaue Borte der Gardinen


# ------------------------------------------------------------------ Hilfen
def _ort(wand, a, d):
    """(Lage entlang der Wand, Tiefe in die Wand) → (x, z) in App-Koordinaten."""
    return {'N': (a, Z1 - d), 'O': (X2 + d, a), 'W': (X1 - d, a), 'S': (a, Z2 + d)}[wand]


def _q(mat, wand, a1, a2, y1, y2, d1, d2, r=0.0):
    """Quader in Wandkoordinaten (entlang a1 … a2, Höhe y1 … y2, Tiefe d1 … d2)."""
    xa, za = _ort(wand, a1, d1)
    xb, zb = _ort(wand, a2, d2)
    return kiste(mat, xa, y1, za, xb, y2, zb, r=r)


# ------------------------------------------------------------------ Boden, Decke, Balken
def boden():
    flaeche('k_dielen', X1, Z1, X2, Z2, 0.0, laengs='x')


def decke():
    # bis unter die Wände gezogen: so bleibt oben kein Spalt
    flaeche('k_decke', X1 - DICK, Z1 - DICK, X2 + DICK, Z2 + DICK, H, unten=True)


def balken():
    for z in (-4.6, -2.6, -0.6):
        kiste('k_balken', X1 - 0.04, H - 0.13, z - 0.07, X2 + 0.04, H + 0.01, z + 0.07, r=0.005)


# ------------------------------------------------------------------ Wände
def waende():
    """Vier Wände, 12 cm nach außen; Öffnungen für zwei Fenster und zwei Türen. Alles aus Quadern mit 2 cm Überstand oben."""
    w = 'k_wand'
    xa, xb = X1 - DICK, X2 + DICK
    za = Z1 - DICK
    # Nord (z −5,62 … −5,5): Fenster x 3,2 … 5,0, y 1,0 … 2,2
    a1, a2, y1, y2 = FENSTER_N
    kiste(w, xa, 0, za, a1, HW, Z1, r=0)
    kiste(w, a2, 0, za, xb, HW, Z1, r=0)
    kiste(w, a1, 0, za, a2, y1, Z1, r=0)
    kiste(w, a1, y2, za, a2, HW, Z1, r=0)
    # Ost (x 6,5 … 6,62): Fenster z −3,4 … −1,6
    b1, b2, y1, y2 = FENSTER_O
    kiste(w, X2, 0, Z1, X2 + DICK, HW, b1, r=0)
    kiste(w, X2, 0, b2, X2 + DICK, HW, Z2, r=0)
    kiste(w, X2, 0, b1, X2 + DICK, y1, b2, r=0)
    kiste(w, X2, y2, b1, X2 + DICK, HW, b2, r=0)
    # West (x 1,58 … 1,7): Tür z −0,3 … 0,7
    kiste(w, X1 - DICK, 0, Z1, X1, HW, -0.3, r=0)
    kiste(w, X1 - DICK, 0, 0.7, X1, HW, Z2, r=0)
    kiste(w, X1 - DICK, TUER_H, -0.3, X1, HW, 0.7, r=0)
    # Süd (z 0,8 … 0,92, über die ganze Breite bis in die Ecken): Tür x 2,1 … 3,1
    zb = Z2 + DICK
    kiste(w, xa, 0, Z2, 2.1, HW, zb, r=0)
    kiste(w, 3.1, 0, Z2, xb, HW, zb, r=0)
    kiste(w, 2.1, TUER_H, Z2, 3.1, HW, zb, r=0)


# ------------------------------------------------------------------ Fenster
def fenster(wand, a1, a2, y1, y2):
    """Weißer Rahmen mit Falz mittig in der Laibung (4 cm Laibung sichtbar), Kreuz, Griff, Fensterbank durch die Laibung."""
    e = 0.002                                           # 2 mm in die Laibung hinein
    t = 0.05                                            # Rahmenbreite
    d1, d2 = 0.04, 0.10
    L = 'k_lack'
    _q(L, wand, a1 - e, a2 + e, y1 - e, y1 + t, d1, d2)                     # unten
    _q(L, wand, a1 - e, a2 + e, y2 - t, y2 + e, d1, d2)                     # oben
    _q(L, wand, a1 - e, a1 + t, y1 + t, y2 - t, d1, d2)                     # links
    _q(L, wand, a2 - t, a2 + e, y1 + t, y2 - t, d1, d2)                     # rechts
    # Falz: schmale Leiste auf der Innenkante, zum Raum hin vorstehend
    f = 0.022
    _q(L, wand, a1 + t - f, a2 - t + f, y1 + t - f, y1 + t, d1 - 0.012, d1)
    _q(L, wand, a1 + t - f, a2 - t + f, y2 - t, y2 - t + f, d1 - 0.012, d1)
    _q(L, wand, a1 + t - f, a1 + t, y1 + t, y2 - t, d1 - 0.012, d1)
    _q(L, wand, a2 - t, a2 - t + f, y1 + t, y2 - t, d1 - 0.012, d1)
    # Kreuz: senkrecht in der Mitte (3,5 cm), waagrecht bei 62 % der Höhe
    m = (a1 + a2) / 2
    yh = y1 + (y2 - y1) * 0.62
    _q(L, wand, a1 + t, a2 - t, yh, yh + 0.035, 0.05, 0.09)
    _q(L, wand, m - 0.0175, m + 0.0175, y1 + t, yh, 0.05, 0.09)
    _q(L, wand, m - 0.0175, m + 0.0175, yh + 0.035, y2 - t, 0.05, 0.09)
    # Griff am senkrechten Holm: Schild und Hebel aus Messing
    gy = y1 + 0.5
    _q('k_gold', wand, m - 0.012, m + 0.012, gy, gy + 0.07, 0.036, 0.05)
    _q('k_gold', wand, m + 0.012, m + 0.085, gy + 0.025, gy + 0.04, 0.028, 0.044, r=0.003)
    # Fensterbank (Höhe 0,985 … 1,025 wie im JS), 10 cm breiter als die Öffnung, 20 cm in den Raum, durch die Laibung
    _q('k_holz_hell', wand, a1 - 0.1, a2 + 0.1, 0.985, 1.025, -0.2, 0.108, r=0.005)


# ------------------------------------------------------------------ Gardinen
def gardine_nord():
    """Kappe in der oberen Hälfte (y 1,62 … 2,26), unten blaue Borte, an einer Holzstange (y 2,28, z −5,41)."""
    x1, x2, z = 3.2, 5.0, -5.43
    vorhang('k_gardine', x1, x2, 1.62, 2.26, z, tiefe=0.03, falten=7)
    vorhang('kh_borte', x1, x2, 1.62, 1.68, z + 0.004, tiefe=0.03, falten=7)
    rohr('k_balken', [(3.1, 2.28, -5.41), (5.1, 2.28, -5.41)], 0.014, seg=8)
    for x in (3.1, 5.1):
        kugel('k_balken', 0.024, x + (-0.012 if x < 4 else 0.012), 2.28, -5.41, seg=8, ringe=5)
    for x in (3.15, 5.05):                                              # Halter zur Wand
        kiste('k_balken', x - 0.008, 2.272, -5.501, x + 0.008, 2.288, -5.41, r=0)


def gardinen_ost():
    """Zwei Schals links und rechts vom Fenster, leicht gerafft, blaue Borte unten; Stange y 2,36 bei x 6,41."""
    x = 6.42
    for za, zb, zu in ((-3.58, -3.3, -1), (-1.7, -1.42, 1)):
        vorhang('k_gardine', za, zb, 1.03, 2.35, x, tiefe=0.05, falten=3, gerafft=0.35, zu=zu, ebene='z')
        vorhang('kh_borte', za, zb, 1.03, 1.09, x - 0.007, tiefe=0.05, falten=3, ebene='z')
    rohr('k_balken', [(6.41, 2.36, -3.6), (6.41, 2.36, -1.4)], 0.014, seg=8)
    for z in (-3.6, -1.4):
        kugel('k_balken', 0.024, 6.41, 2.36, z + (-0.012 if z < -2.5 else 0.012), seg=8, ringe=5)
    for z in (-3.55, -1.45):
        kiste('k_balken', 6.41, 2.352, z - 0.008, 6.501, 2.368, z + 0.008, r=0)


# ------------------------------------------------------------------ Türen
def tuer(wand, mitte, breite=1.0):
    """Geschlossene Tür in der Öffnung (Wand W oder S): Futter, Zarge mit Sturz, weißes Blatt mit zwei Füllungen, Messingknauf."""
    a0, a1 = mitte - breite / 2, mitte + breite / 2
    L = 'k_lack'
    e, fu = 0.002, 0.03                                            # Überstand ins Mauerwerk, Futterstärke
    # Futter in der Laibung
    _q(L, wand, a0 - e, a0 + fu, 0.0, TUER_H - fu, 0.0, DICK)
    _q(L, wand, a1 - fu, a1 + e, 0.0, TUER_H - fu, 0.0, DICK)
    _q(L, wand, a0 - e, a1 + e, TUER_H - fu, TUER_H + e, 0.0, DICK)
    # Schwelle
    _q('k_holz_hell', wand, a0 + 0.001, a1 - 0.001, 0.0, 0.012, -0.02, DICK - 0.004, r=0.003)
    # Verkleidung auf der Wandfläche (7 cm breit, 1,5 cm stark) und Sturzleiste
    _q(L, wand, a0 - 0.07, a0 - e, 0.0, TUER_H + e, -0.015, 0.002, r=0.003)
    _q(L, wand, a1 + e, a1 + 0.07, 0.0, TUER_H + e, -0.015, 0.002, r=0.003)
    _q(L, wand, a0 - 0.07, a1 + 0.07, TUER_H + e, TUER_H + 0.07, -0.015, 0.002, r=0.003)
    _q(L, wand, a0 - 0.09, a1 + 0.09, TUER_H + 0.07, TUER_H + 0.1, -0.025, 0.002, r=0.004)
    # Blatt (4,5 cm), leicht zurückgesetzt, mit zwei Füllungen
    ba, bb = a0 + fu, a1 - fu
    _q(L, wand, ba, bb, 0.012, TUER_H - fu, 0.02, 0.065)
    for fy in (0.12, 1.1):
        _q('k_fuellung', wand, mitte - 0.35, mitte + 0.35, fy, fy + 0.798, 0.008, 0.022, r=0.004)
    # Messingknauf mit Langschild (wie im JS: y 1,0, 0,38 der Breite aus der Mitte)
    ka = mitte + 0.38 * breite
    _q('k_gold', wand, ka - 0.02, ka + 0.02, 0.9, 1.1, 0.012, 0.021, r=0.003)
    xk, zk = _ort(wand, ka, -0.02)
    kugel('k_gold', 0.03, xk, 1.0, zk, seg=10, ringe=6)
    px, pz = _ort(wand, ka, 0.012)
    rohr('k_gold', [(px, 1.0, pz), (xk, 1.0, zk)], 0.008, seg=6)


# ------------------------------------------------------------------ Sockelleisten und Steckdosen
def sockelleisten():
    """Nur die sichtbaren Stücke, wie im JS (der Rest steht hinter den Zeilen): 9 cm hoch, 1,4 cm stark."""
    h, s = 0.09, 0.014
    kiste('k_holz_hell', X1, 0, -1.9, X1 + s, h, -0.4, r=0.003)         # West
    kiste('k_holz_hell', 3.1, 0, Z2 - s, 6.5, h, Z2, r=0.003)           # Süd
    kiste('k_holz_hell', X2 - s, 0, -1.6, X2, h, 0.6, r=0.003)          # Ost


def steckdosen():
    """Drei Steckdosen: weiße Platte 8 × 8 cm, Einsatz, zwei dunkle Steckschlitze."""
    for wand, a, y in (('W', -3.4, 1.1), ('N', 4.7, 1.12), ('O', -4.5, 1.1)):
        _q('k_lack', wand, a - 0.04, a + 0.04, y, y + 0.08, -0.014, 0.002)
        _q('k_fuellung', wand, a - 0.025, a + 0.025, y + 0.015, y + 0.065, -0.017, -0.014)
        for da in (-0.012, 0.012):
            _q('dunkel', wand, a + da - 0.004, a + da + 0.004, y + 0.032, y + 0.048, -0.0185, -0.017)


# ------------------------------------------------------------------ Gesamtbau
def bau():
    _stoffe()
    boden()
    waende()
    decke()
    balken()
    fenster('N', *FENSTER_N)
    fenster('O', *FENSTER_O)
    gardine_nord()
    gardinen_ost()
    tuer('W', 0.2)
    tuer('S', 2.6)
    sockelleisten()
    steckdosen()
