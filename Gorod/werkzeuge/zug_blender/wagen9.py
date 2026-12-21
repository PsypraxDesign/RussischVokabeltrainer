"""Wagen 9 – сидя́чий ваго́н: zwölf Sitze in drei Reihen, Mittelgang, zwei Vorräume, Westende geschlossen, Übergang nach Osten.

Sachlich-modern: blaue Sitze, grauer Läufer, Lino. Die Maße müssen zu den Klickflächen in module/poezd/raum3d_klassen.js
(wagen9, huelle, seitenwand, stirn, aussentuer …) passen: Jedes Ding steht in seinem Quader, nichts ragt weiter als etwa 2 cm heraus.
Platznummern zeichnet die App an der Lehnenrückseite (x = Sitzmitte − 0,3, y 0,98): diese Stelle bleibt glatt.
"""
import math

from werkstatt import *  # noqa: F403
from werkstatt import H, Z2

X1, X2 = -36.0, -27.0                                                   # Innenraum in x
WD = 0.1                                                                # Wanddicke der Außenwände (z −0,1 … 0 und 3,4 … 3,5)
WY1, WY2 = 0.85, 1.85                                                   # Fensterhöhen
FENSTER = [(-29.1, 1.3), (-30.8, 1.3), (-32.5, 1.3), (-34.0, 0.9)]     # (Mitte x, Breite) – Nord und Süd gleich
ZS = [0.07, 0.63, 2.27, 2.83]                                           # Sitzbeginn je Platz einer Reihe (Breite 0,5)
UZ1, UZ2 = 1.2, 2.2                                                     # Durchgang zwischen den Wagen
AUGEN = [(-35.75, 0.4, -34.95, 3.0), (-34.95, 1.2, -34.7, 2.2), (-34.7, 1.25, -28.3, 2.15), (-34.7, 2.2, -33.4, 2.85),
         (-28.3, 1.2, -28.05, 2.2), (-28.05, 0.4, -27.2, 3.0), (-27.2, 1.7, -23.9, 1.7)]   # wo man gehen und stehen kann


def bau():
    material('wand_unten9', '#8c98a3', 'korn', 0.5, glanz=0.45, rau=0.5)
    material('gestell', '#3b4249', glanz=0.5, rau=0.4)
    material('sitz_blau', '#2f68b0', 'gewebe', 0.14, glanz=0.1, rau=0.8)
    material('sitz_rueck', '#56626e', glanz=0.55, rau=0.4)
    material('schonbezug', '#f6f6f2', 'gewebe', 0.12)
    material('tisch9', '#d5d9da', 'korn', 0.5, glanz=0.6, rau=0.35)
    material('tisch_rand', '#4d5862', glanz=0.5, rau=0.4)
    material('laeufer9', '#ffffff', 'teppich_grau', 1.0)
    material('gardine9', '#3d78b8', 'gewebe', 0.14, doppel=True, laengs=False)
    material('rucksack_grau', '#5c6671', 'gewebe', 0.2)
    material('tuer_ende', '#c9ced2', 'korn', 0.5, glanz=0.5, rau=0.4)
    sonne()
    huelle()
    for reihe in range(3):
        cx = -29.0 - 1.7 * reihe
        for z0 in ZS:
            sitz(cx, z0)
        armlehnen(cx)
    kleinkram()
    ablagen()
    vorraeume()
    uebergang(X2 + WD, X2 + WD + 0.8)


# ------------------------------------------------------------------ Fenster und Gardinen
def fenster9(seite, a, b, y1, y2, licht=1.0):
    """Fenster in der Nord- ('N', z = 0) oder Südwand ('S', z = 3,4): Rahmen genau in der Klickfläche (Band 3 cm, Tiefe 3 cm),
    Gummidichtung in der Laibung, Brett 7 cm tief. Das Wandloch ist a … b, y1 … y2."""
    s, z0 = (1, 0.0) if seite == 'N' else (-1, Z2)
    rahmen('kunststoff', a - 0.03, y1 - 0.03, b + 0.03, y2 + 0.03, z0 + s * 0.03, z0 - s * 0.095, breit=0.033, rund=0.05)
    rahmen('gummi', a + 0.006, y1 + 0.006, b - 0.006, y2 - 0.006, z0 - s * 0.04, z0 - s * 0.07, breit=0.012, rund=0.05)
    kiste('kunststoff', a - 0.036, y1 - 0.026, z0 - s * 0.02, b + 0.036, y1 + 0.008, z0 + s * 0.07, r=0.012, seg=2)
    flaechenlicht((a + b) / 2, (y1 + y2) / 2, z0 - s * 0.11, (b - a) - 0.12, (y2 - y1) - 0.12, (0, -0.12, s), 42 * (b - a) * (y2 - y1) * licht, HIMMEL)  # noqa: F405


def gardinen(seite, a, b, y1, y2, mat, stange='alu'):
    """Zwei Vorhänge je Fenster (Klickfläche: a − 0,12 … a + 0,12 und b − 0,12 … b + 0,12) an einer Stange."""
    zc = 0.065 if seite == 'N' else Z2 - 0.065
    s = 1 if seite == 'N' else -1
    for x1, x2, zu in ((a - 0.12, a + 0.12, -1), (b - 0.12, b + 0.12, 1)):
        vorhang(mat, x1, x2, y1 + 0.06, y2 + 0.12, zc, tiefe=0.04, falten=3, zu=zu)
    rohr(stange, [(a - 0.115, y2 + 0.105, zc + s * 0.022), (b + 0.115, y2 + 0.105, zc + s * 0.022)], 0.008)


# ------------------------------------------------------------------ Hülle
def huelle():
    flaeche('lino', X1 - WD, 0, X2 + WD, Z2, 0)
    laeufer('laeufer9', -34.7, 1.4, -28.3, 2.0)
    for x in (-34.8, -28.2):                                            # Türschwellen an den Trennwänden
        kiste('alu', x - 0.03, 0, UZ1 - 0.1, x + 0.03, 0.009, 2.3, r=0.003)
    kiste('decke', X1 - WD, H, -WD, X2 + WD, H + 0.06, Z2 + WD, r=0)
    for x in (-35.0, -33.0, -31.0, -29.0):                              # Stöße der Deckenplatten
        kiste('kunststoff', x - 0.015, H - 0.006, 0, x + 0.015, H + 0.01, Z2, r=0.003)
    for z1, z2 in ((0, 0.035), (Z2 - 0.035, Z2)):                       # Hohlkehle an den Außenwänden
        kiste('kunststoff', X1, H - 0.035, z1, X2, H + 0.01, z2, r=0.014, seg=2)

    loecher = [(x - b / 2, x + b / 2, WY1, WY2) for x, b in FENSTER]
    wand_x(-WD, 0, X1 - WD, X2 + WD, loecher, unten='wand_unten9', hoehe=WY1, innen=1)
    wand_x(Z2, Z2 + WD, X1 - WD, X2 + WD, loecher, unten='wand_unten9', hoehe=WY1, innen=-1)
    for x, b in FENSTER:
        for seite in ('N', 'S'):
            fenster9(seite, x - b / 2, x + b / 2, WY1, WY2)
            gardinen(seite, x - b / 2, x + b / 2, WY1, WY2, 'gardine9')
    # Stirnwände: West geschlossen, Ost mit Durchgang zum nächsten Wagen
    wand_z(X1 - WD, X1, 0, Z2, unten='wand_unten9', hoehe=0.9, innen=1)
    wand_z(X2, X2 + WD, 0, Z2, [(UZ1, UZ2, 0, 2.1)], unten='wand_unten9', hoehe=0.9, innen=-1)
    kiste('alu', X2 - 0.004, 0, UZ1 - 0.02, X2 + 0.012, 2.09, UZ1 + 0.012, r=0.004)        # Einfassung des Durchgangs
    kiste('alu', X2 - 0.004, 0, UZ2 - 0.012, X2 + 0.012, 2.09, UZ2 + 0.02, r=0.004)
    kiste('alu', X2 - 0.004, 2.09, UZ1 - 0.02, X2 + 0.012, 2.12, UZ2 + 0.02, r=0.004)
    # Trennwände zu den Vorräumen (Durchgang z 1,1 … 2,3, Höhe 2,1; darüber bleibt die Fläche für die Schilder glatt)
    for x in (-34.8, -28.2):
        wand_z(x - 0.03, x + 0.03, 0, Z2, [(1.1, 2.3, 0, 2.1)], unten='wand_unten9', hoehe=0.9, innen=0)
        for z1, z2 in ((1.1, 1.125), (2.275, 2.3)):                     # Laibung des Durchgangs
            kiste('alu', x - 0.036, 0, z1, x + 0.036, 2.085, z2, r=0.004)
        kiste('alu', x - 0.036, 2.075, 1.1, x + 0.036, 2.1, 2.3, r=0.004)

    for x, z, l, b in ((-29.0, 1.7, 0.9, 0.16), (-30.7, 1.7, 0.9, 0.16), (-32.4, 1.7, 0.9, 0.16), (-34.1, 1.7, 0.9, 0.16),
                       (-27.6, 1.7, 0.5, 0.16), (-35.4, 1.7, 0.5, 0.16)):
        lampe(x, z, l - 0.02, b - 0.02, watt=12 if l > 0.6 else 8)


# ------------------------------------------------------------------ Sitze
def sitz(cx, z0):
    """Ein Sitz: Sitz x cx−0,2 … cx+0,25 (Oberkante 0,46), Lehne cx−0,3 … cx−0,2 (bis 1,1), Kopfstütze bis 1,12;
    heruntergeklapptes Tischchen an der Rückseite (cx−0,8 … cx−0,3, y 0,7 … 0,73) mit Stütze."""
    z1, zm = z0 + 0.5, z0 + 0.25
    e = 0.008                                                           # Polster bauchen um diese Wulst nach außen
    # Fußgestell: zwei Beinplatten mit Fußflansch, Querstrebe, Sitzschale
    for a in (z0 + 0.03, z1 - 0.06):
        kiste('gestell', cx - 0.1, 0.03, a, cx + 0.16, 0.34, a + 0.03, r=0.008)
        kiste('gestell', cx - 0.17, 0, a - 0.012, cx + 0.22, 0.03, a + 0.042, r=0.01)
    kiste('gestell', cx - 0.05, 0.26, z0 + 0.06, cx + 0.0, 0.32, z1 - 0.06, r=0.006)
    kiste('sitz_rueck', cx - 0.19, 0.32, z0 + 0.012, cx + 0.235, 0.37, z1 - 0.012, r=0.012, seg=2)
    # Sitzkissen mit zwei Steppnähten, vorn abgerundet
    polster('sitz_blau', cx - 0.2 + e, 0.36, z0 + e, cx + 0.25 - e, 0.46 - e, z1 - e, r=0.045, wulst=e, rippen=2, achse='x', tief=0.006, fein=1)
    # Lehne: Rückschale aus Kunststoff (glatt bei x = cx − 0,3), gepolstertes Kissen mit Steppnähten, Kopfstütze mit Schonbezug
    kiste('sitz_rueck', cx - 0.3, 0.44, z0 + 0.012, cx - 0.268, 1.04, z1 - 0.012, r=0.012, seg=2)
    polster('sitz_blau', cx - 0.285, 0.44, z0 + e, cx - 0.2 - e + 0.012, 1.04, z1 - e, r=0.045, wulst=e, rippen=3, achse='y', tief=0.006, fein=1)
    polster('sitz_blau', cx - 0.3 + e, 1.03, zm - 0.17, cx - 0.2, 1.12 - e, zm + 0.17, r=0.03, wulst=e, fein=1)
    polster('schonbezug', cx - 0.262, 1.045, zm - 0.145, cx - 0.188, 1.115, zm + 0.145, r=0.025, wulst=0.005, fein=1)
    # Klapptisch: Platte mit Randleiste, Scharniere an der Lehne, Stütze am freien Rand
    ta, tb = z0 + 0.04, z1 - 0.04
    kiste('tisch9', cx - 0.79, 0.70, ta + 0.012, cx - 0.29, 0.73, tb - 0.012, r=0.006)
    kiste('tisch_rand', cx - 0.8, 0.698, ta, cx - 0.785, 0.732, tb, r=0.004)
    for a, b in ((ta, ta + 0.014), (tb - 0.014, tb)):
        kiste('tisch_rand', cx - 0.8, 0.698, a, cx - 0.3, 0.732, b, r=0.004)
    for a in (ta + 0.05, tb - 0.05):
        kiste('gestell', cx - 0.345, 0.685, a - 0.03, cx - 0.285, 0.702, a + 0.03, r=0.004)
    rohr('stahl', [(cx - 0.775, 0.02, zm), (cx - 0.775, 0.705, zm)], 0.013, seg=8)
    zylinder('gummi', 0.022, 0.02, cx - 0.775, 0, zm, 10)
    if z0 == ZS[1]:                                                      # Getränkemulde (nicht dort, wo Zeitung und Buch liegen)
        zylinder('tisch_rand', 0.04, 0.002, cx - 0.4, 0.73, ta + 0.1, 16, fase=0.0005)


def armlehnen(cx):
    for a, b in ((0.57, 0.63), (2.77, 2.83), (1.13, 1.19), (2.21, 2.27)):
        m = (a + b) / 2
        kiste('kunststoff_grau', cx - 0.15, 0.6, a, cx + 0.25, 0.66, b, r=0.014, seg=2)
        kiste('gestell', cx + 0.03, 0.04, m - 0.012, cx + 0.11, 0.6, m + 0.012, r=0.004)
        kiste('gestell', cx - 0.06, 0, m - 0.02, cx + 0.2, 0.03, m + 0.02, r=0.008)


# ------------------------------------------------------------------ Gepäck, Zeitung, Buch
def tasche_n(x, y, z, b, h, t, mat):
    """Reisetasche in der Klickfläche (x ± b/2, y … y+h, z ± t/2); der Griff ragt 2,5 cm über die Oberkante."""
    w = 0.008
    polster(mat, x - b / 2 + w, y, z - t / 2 + w, x + b / 2 - w, y + h - w, z + t / 2 - w, r=0.06, wulst=w, fein=1)
    kiste('dunkel', x - b / 2 + 0.07, y + h - 0.003, z - 0.006, x + b / 2 - 0.07, y + h + 0.002, z + 0.006, r=0.001)
    for dz in (-0.01, 0.01):
        rohr('dunkel', [(x - 0.06, y + h - 0.012, z + dz), (x - 0.045, y + h + 0.02, z + dz), (x + 0.045, y + h + 0.02, z + dz), (x + 0.06, y + h - 0.012, z + dz)],
             0.006, seg=6, rund=0.03)


def rucksack_n(x, y, z, b, h, t, mat):
    """Rucksack mit Vortasche nach Süden (+z), insgesamt x ± b/2, z ± t/2; Tragegriff oben."""
    w, vt = 0.008, 0.04
    polster(mat, x - b / 2 + w, y, z - t / 2 + w, x + b / 2 - w, y + h - w, z + t / 2 - vt, r=0.06, wulst=w, fein=1)
    polster(mat, x - b * 0.38, y + 0.04, z + t / 2 - vt - 0.01, x + b * 0.38, y + h * 0.5, z + t / 2 - 0.006, r=0.025, wulst=0.005, fein=1)
    kiste('dunkel', x - b * 0.3, y + h * 0.44, z + t / 2 - 0.014, x + b * 0.3, y + h * 0.455, z + t / 2 - 0.004, r=0.003)
    for s in (-1, 1):                                                   # Schulterriemen an der Seite
        rohr('dunkel', [(x + s * (b / 2 - 0.01), y + h - 0.04, z - t * 0.2), (x + s * (b / 2 - 0.004), y + h * 0.5, z - t * 0.3), (x + s * (b / 2 - 0.01), y + 0.06, z - t * 0.2)], 0.006, seg=6)
    rohr('dunkel', [(x - 0.05, y + h - 0.012, z - 0.02), (x - 0.04, y + h + 0.02, z - 0.02), (x + 0.04, y + h + 0.02, z - 0.02), (x + 0.05, y + h - 0.012, z - 0.02)], 0.006, seg=6, rund=0.02)


def kleinkram():
    # Reisende (nur Schatten): Sitz 2, 7 und 12
    person(-29.05, 0.88, math.pi / 2, sitz=0.46)
    person(-30.75, 2.52, math.pi / 2, sitz=0.46)
    person(-32.45, 3.08, math.pi / 2, sitz=0.46)
    # Zeitung (Sitz 3, Tischchen der Reihe 1) und Buch (Sitz 11 … Tischchen der Reihe 2)
    zeitung(-29.6, 0.73, 2.5, b=0.3, t=0.2)
    buch(-31.275, 0.73, 3.1, b=0.15, t=0.2, d=0.03)
    # Gepäck am Boden (westlich der Sitze) und in den Ablagen
    tasche_n(-33.9, 0, 0.5, 0.5, 0.3, 0.3, 'tasche_braun')
    rucksack_n(-33.7, 0, 0.95, 0.3, 0.42, 0.22, 'rucksack_grau')
    tasche_n(-30.6, 2.0, 0.17, 0.5, 0.28, 0.26, 'tasche_braun')
    rucksack_n(-32.1, 2.0, 0.17, 0.3, 0.4, 0.2, 'rucksack_blau')
    tasche_n(-29.7, 2.0, 3.24, 0.5, 0.3, 0.26, 'tasche_gruen')


def ablagen():
    """Gepäckablagen über den Fenstern (x −34,75 … −28,25, y 1,95 … 2,0, Rand bis 2,1), Nord z 0 … 0,36, Süd z 3,04 … 3,4."""
    xa, xb = -34.75, -28.25
    for wand, s in ((0.0, 1), (Z2, -1)):
        def Z_(d):
            return wand + s * d
        kiste('alu', xa, 1.96, Z_(-0.002), xb, 2.0, Z_(0.33), r=0.004)               # Boden
        kiste('alu', xa, 1.95, Z_(0.325), xb, 2.0, Z_(0.355), r=0.01, seg=2)         # vordere Kante unten
        kiste('alu', xa, 2.0, Z_(-0.004), xb, 2.1, Z_(0.012), r=0.004)               # Rückwand an der Fensterwand
        kiste('alu', xa, 2.0, Z_(0.338), xb, 2.04, Z_(0.357), r=0.006)               # niedriger Rand
        for y in (2.07, 2.098):                                                       # Haltestangen
            rohr('alu', [(xa, y, Z_(0.348)), (xb, y, Z_(0.348))], 0.006, seg=6)
        for x in [xa + i * (xb - xa) / 6 for i in range(7)]:                          # Stützen und Endplatten
            kiste('alu', x - 0.012, 1.99, Z_(-0.006), x + 0.012, 2.095, Z_(0.359), r=0.004)
            rohr('alu', [(x, 2.04, Z_(0.348)), (x, 2.098, Z_(0.348))], 0.006, seg=6)


# ------------------------------------------------------------------ Vorräume
def vorraeume():
    for xc in (-27.6, -35.4):
        for seite in ('N', 'S'):
            aussentuer(xc, seite)
            z = 0.035 if seite == 'N' else Z2 - 0.035                            # senkrechte Haltestange neben der Tür
            rohr('chrom', [(xc + 0.565, 0.3, z), (xc + 0.565, 1.5, z)], 0.016, seg=10)
            for y in (0.34, 1.46):
                kiste('chrom', xc + 0.552, y - 0.01, 0.0 if seite == 'N' else Z2 - 0.05, xc + 0.578, y + 0.01, 0.05 if seite == 'N' else Z2, r=0.004)
    # Westende: geschlossene Tür mit Fenster und Klinke
    kiste('tuer_ende', -35.995, 0, UZ1, -35.96, 2.1, UZ2, r=0.006)
    for z in (UZ1 - 0.03, UZ2):
        kiste('alu', -36.0, 0, z, -35.97, 2.15, z + 0.03, r=0.006)
    kiste('alu', -36.0, 2.1, UZ1 - 0.032, -35.965, 2.15, UZ2 + 0.032, r=0.006)
    rahmen('gummi', 1.33, 1.1, 2.07, 1.85, -35.95, -35.97, breit=0.03, rund=0.06, ebene='z')
    kiste('scheibe_hell', -35.962, 1.13, 1.36, -35.954, 1.82, 2.04, r=0)
    flaechenlicht(-35.9, 1.48, 1.7, 0.5, 0.6, (1, -0.1, 0), 9, HIMMEL)  # noqa: F405
    kiste('alu', -35.96, 0.93, 1.93, -35.945, 1.02, 2.0, r=0.005)
    rohr('alu', [(-35.948, 0.975, 1.965), (-35.934, 0.975, 1.965), (-35.934, 0.975, 2.1)], 0.01, seg=8, rund=0.02)
    # Feuerlöscher an der Trennwand, Mülleimer
    feuerloescher(-34.7, 0.5, 0.75)
    kiste('stahl', -34.775, 0.84, 0.44, -34.756, 1.2, 0.56, r=0.004)
    for y in (0.95, 1.14):
        dreh('stahl', [(0.071, y - 0.012), (0.0745, y - 0.01), (0.0745, y + 0.01), (0.071, y + 0.012)], -34.7, 0, 0.5, 18)
    muelleimer(-34.4, 3.1, r=0.17, h=0.46)
