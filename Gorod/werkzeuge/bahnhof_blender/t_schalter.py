"""Teile-Skript „Schalter“ der Bahnhofshalle: Fahrkartenschalter an der Westwand und Kiosk an der Ostwand.

Maße und Klickflächen: module/vokzal/raum3d.js (Abschnitte „Fahrkartenschalter“ und „Kiosk“).
Bleibt in der App: Kassiererin und Verkäuferin (Figuren), Schilder КАССА 1 / КАССА 2 (x = −10,5), ЗАКРЫТО (x = −10,52),
ЧАЙ · ПИРОЖКИ (x = 11,985). Hier stehen hinter jedem Schild nur Kasten/Rücken (Vorderkante ≥ 1 cm hinter der Schildfläche) und ein Rahmen außen herum.
Materialien (12): eiche, eiche_dunkel, marmor, gold, messing, stuck, dunkel, glas, glas_gruen, tee, porzellan, terrakotta.
"""
import math

from werkstatt import *  # noqa: F403
from werkstatt import dreh, drehe, kiste, kugel, rohr, zylinder, teller  # noqa: F401

# begehbare Rechtecke (x1, z1, x2, z2) vor Kasse und Kiosk – für das Aussortieren beim endgültigen Backen
AUGEN = [(-10.2, 2.0, -6.0, 10.0), (8.0, 1.0, 10.35, 5.6), (9.0, 0.3, 11.9, 1.95)]

FX1, FX2 = -10.75, -10.6            # Kassenfront (Wanddicke)
FENSTER_1 = (4.0, 5.6)              # z von … bis, y 1,05 … 2,1
FENSTER_2 = (6.4, 8.0)
SILL, OBEN = 1.05, 2.1


def bau():
    kasse()
    kiosk()


# ------------------------------------------------------------------ gemeinsame Helfer
def fuellung_x(xf, d, y1, y2, z1, z2, tief=0.014):
    """Aufgesetzte Kassette auf einer Wand x = xf (d = +1: Front zeigt nach Osten, −1: nach Westen): Rand und erhabene Mitte."""
    kiste('eiche', xf - d * 0.004, y1, z1, xf + d * tief, y2, z2, r=0.005)
    s = 0.05
    kiste('eiche', xf + d * (tief - 0.004), y1 + s, z1 + s, xf + d * (tief + 0.006), y2 - s, z2 - s, r=0)


def fuellung_z(zf, d, y1, y2, x1, x2, tief=0.014):
    """Dasselbe auf einer Wand z = zf (d = +1: Front zeigt nach Süden, −1: nach Norden)."""
    kiste('eiche', x1, y1, zf - d * 0.004, x2, y2, zf + d * tief, r=0.005)
    s = 0.05
    kiste('eiche', x1 + s, y1 + s, zf + d * (tief - 0.004), x2 - s, y2 - s, zf + d * (tief + 0.006), r=0)


def schildkasten(x_vorn, x_hinten, y1, y2, z1, z2, rahmen='gold', rb=0.035, rtief=0.012):
    """Kasten hinter einem Schild: Vorderkante des Rückens bei x_vorn (≥ 1 cm hinter der Schildfläche), Rahmen außen herum
    (Rahmenleisten liegen ganz außerhalb von y1 … y2 / z1 … z2, die das Schild bedeckt, und ragen nur seitlich davor)."""
    kiste('eiche_dunkel', x_hinten, y1 - rb + 0.006, z1 - rb + 0.006, x_vorn, y2 + rb - 0.006, z2 + rb - 0.006, r=0.004)
    xa, xb = x_vorn - 0.01, x_vorn + rtief
    kiste(rahmen, xa, y2, z1 - rb, xb, y2 + rb, z2 + rb, r=0)
    kiste(rahmen, xa, y1 - rb, z1 - rb, xb, y1, z2 + rb, r=0)
    kiste(rahmen, xa, y1, z1 - rb, xb, y2, z1, r=0)
    kiste(rahmen, xa, y1, z2, xb, y2, z2 + rb, r=0)


# ------------------------------------------------------------------ Fahrkartenschalter (Westwand)
def kasse():
    zN, zS = 2.98, 9.02             # Innenseiten der Stirnwände
    # Sockel aus Marmor um die Front und an den Stirnseiten
    kiste('marmor', -10.77, 0, 2.88, -10.57, 0.14, 9.12, r=0.006)
    kiste('marmor', -12.0, 0, 2.88, -10.76, 0.14, 2.99, r=0.004)
    kiste('marmor', -12.0, 0, 9.01, -10.76, 0.14, 9.12, r=0.004)
    # Stirnwände (Holz) mit Füllung außen
    kiste('eiche_dunkel', -12.0, 0.12, 2.9, -10.6, 2.9, zN, r=0)
    kiste('eiche_dunkel', -12.0, 0.12, zS, -10.6, 2.9, 9.1, r=0)
    fuellung_z(2.9, -1, 0.26, 2.6, -11.72, -10.9)
    fuellung_z(9.1, 1, 0.26, 2.6, -11.72, -10.9)
    # Front mit den zwei Fensteröffnungen (Fenster 1 offen, Fenster 2 mit Rollo)
    a1, b1 = FENSTER_1
    a2, b2 = FENSTER_2
    for za, zb, ya, yb in ((zN, a1, 0.12, 2.9), (a1, b1, 0.12, SILL), (a1, b1, OBEN, 2.9), (b1, a2, 0.12, 2.9),
                           (a2, b2, 0.12, SILL), (a2, b2, OBEN, 2.9), (b2, zS, 0.12, 2.9)):
        kiste('eiche_dunkel', FX1, ya, za, FX2, yb, zb, r=0)
    # Kassetten der Front
    for z1, z2 in ((3.15, 3.83), (5.78, 6.28), (8.1, 8.85)):
        fuellung_x(FX2, 1, 1.15, 2.72, z1, z2)
        fuellung_x(FX2, 1, 0.22, 0.93, z1, z2)
    for z1, z2 in ((4.12, 5.48), (6.5, 7.9)):
        fuellung_x(FX2, 1, 2.26, 2.72, z1, z2)
        if z1 != 4.12:
            fuellung_x(FX2, 1, 0.22, 0.93, z1, z2)
    fuellung_x(FX2, 1, 0.22, 0.93, 4.12, 4.46)               # unter Fenster 1: zwei Füllungen, dazwischen das Sprechgitter
    fuellung_x(FX2, 1, 0.22, 0.93, 5.14, 5.48)
    # Gesims: Kranz, Deckplatte, vergoldete Leiste (alles oberhalb der Schilder, y ≥ 2,8)
    kiste('eiche', -11.995, 2.86, 2.885, -10.585, 2.94, 9.115, r=0.004)
    kiste('eiche_dunkel', -12.0, 2.93, 2.86, -10.545, 3.0, 9.14, r=0.006, seg=2)
    kiste('gold', -10.603, 2.80, 2.905, -10.585, 2.83, 9.095, r=0)
    kiste('gold', -11.99, 2.80, 2.888, -10.595, 2.83, 2.905, r=0)
    kiste('gold', -11.99, 2.80, 9.095, -10.595, 2.83, 9.112, r=0)
    # Schilderkästen (Schilder zeichnet die App: КАССА 1/2 bei x = −10,5, ЗАКРЫТО bei x = −10,52)
    schildkasten(-10.512, -10.605, 2.29, 2.71, 4.15, 5.45)
    schildkasten(-10.512, -10.605, 2.29, 2.71, 6.55, 7.85)
    schildkasten(-10.532, -10.605, 1.45, 1.75, 6.6, 7.8, rahmen='messing', rb=0.02, rtief=0.006)
    # Fenster 1 (offen) und Fenster 2 (Rollo)
    for a, b in (FENSTER_1, FENSTER_2):
        fensterrahmen(a, b)
    rollo(a2, b2)
    for a, b in (FENSTER_1, FENSTER_2):
        ablage(a, b)
    sprechgitter(4.8)
    fahrkarte()
    zahlteller(-10.4, 5.28)
    # Innenraum hinter Fenster 1 (hell)
    innenraum()
    # Rücken/Boden unter dem Ablagebrett von Fenster 2 braucht nichts: Rollo ist zu


def fensterrahmen(a, b):
    """Messingrahmen: Laibungsblech in der Wand, Rahmenleisten vorn (nicht tiefer als x = −10,55)."""
    kiste('messing', FX1 - 0.01, OBEN - 0.006, a - 0.003, FX2 + 0.01, OBEN + 0.003, b + 0.003, r=0)          # oben
    kiste('messing', FX1 - 0.01, SILL, a - 0.003, FX2 + 0.01, OBEN - 0.006, a + 0.006, r=0)                  # Seiten
    kiste('messing', FX1 - 0.01, SILL, b - 0.006, FX2 + 0.01, OBEN - 0.006, b + 0.003, r=0)
    xa, xb = FX2 - 0.003, -10.55
    kiste('messing', xa, OBEN, a - 0.06, xb, OBEN + 0.065, b + 0.06, r=0)                  # Sturz
    kiste('messing', xa, SILL - 0.0, a - 0.06, xb, OBEN, a, r=0)
    kiste('messing', xa, SILL - 0.0, b, xb, OBEN, b + 0.06, r=0)


def ablage(a, b):
    """Ablagebrett aus Marmor mit Messingkante (wie die Klickfläche: x −10,6 … −10,2, y bis 1,05)."""
    kiste('eiche_dunkel', -10.602, 0.95, a, -10.3, 1.0, b, r=0.004)
    kiste('marmor', -10.6, 1.0, a, -10.2, SILL, b, r=0.004)
    kiste('messing', -10.215, 0.985, a + 0.01, -10.2, 1.0, b - 0.01, r=0)            # Kantenleiste unter dem Brett


def rollo(a, b):
    """Geschlossenes Rollo in Fenster 2: dunkle Rückplatte und waagrechte Latten, unten Messingleiste mit Griff."""
    kiste('eiche_dunkel', -10.69, SILL - 0.001, a - 0.01, -10.66, OBEN + 0.001, b + 0.01, r=0)
    n = 14
    h = (OBEN - SILL - 0.02) / n
    for i in range(n):
        y = SILL + 0.012 + i * h
        kiste('eiche', -10.662, y + 0.004, a + 0.014, -10.625, y + h - 0.004, b - 0.014, r=0)
    kiste('messing', -10.666, SILL + 0.0, a + 0.01, -10.615, SILL + 0.045, b - 0.01, r=0)
    kiste('messing', -10.62, SILL + 0.012, (a + b) / 2 - 0.09, -10.585, SILL + 0.034, (a + b) / 2 + 0.09, r=0)   # Griff
    kiste('dunkel', -10.64, SILL + 0.075, (a + b) / 2 + 0.3, -10.62, SILL + 0.11, (a + b) / 2 + 0.34, r=0.002)       # Schloss
    kiste('messing', -10.668, OBEN - 0.045, a + 0.01, -10.62, OBEN - 0.002, b - 0.01, r=0)                               # Rollokasten unten


def sprechgitter(zm):
    """Rundes Sprechgitter aus Messing in der Füllung unter Fenster 1."""
    y = 0.58
    rohr('messing', [(-10.588, y, zm), (-10.571, y, zm)], 0.125, seg=18)
    for k, br in enumerate((0.07, 0.1, 0.11, 0.1, 0.07)):
        yy = y + (k - 2) * 0.045
        kiste('dunkel', -10.574, yy - 0.012, zm - br, -10.569, yy + 0.012, zm + br, r=0)


def fahrkarte():
    """Fahrkarte auf dem Brett von Fenster 1 (wie bisher in der App: Mitte x −10,36, z 4,8, 9° gedreht)."""
    o1 = kiste('stuck', -10.44, 1.049, 4.69, -10.28, 1.056, 4.91, r=0)
    o2 = kiste('terrakotta', -10.44, 1.056, 4.775, -10.28, 1.061, 4.825, r=0)
    for o in (o1, o2):
        drehe(o, (-10.36, 1.05, 4.8), 'y', math.degrees(0.15))


def zahlteller(x, z):
    """Münzschale im Brett, mit ein paar Münzen."""
    dreh('messing', [(0.0, 0.0), (0.095, 0.0), (0.108, 0.012), (0.0, 0.012)], x, 1.05, z, 18, scharf=50)
    for dx, dz in ((-0.03, -0.02), (0.02, 0.03), (0.035, -0.035)):
        dreh('gold', [(0.0, 0.0), (0.013, 0.0), (0.013, 0.002), (0.0, 0.002)], x + dx, 1.062, z + dz, 8)


def innenraum():
    """Das Innere des Einbaus: helle Rückwand, Regal mit Ordnern, Schreibtisch mit Monitor und Telefon, Stuhl.
    Frei bleibt die Kassiererin (x −11,5 … −10,9, z 4,4 … 5,2; sitzt bei x −11,3, z 4,8, Sitzhöhe 0,45)."""
    zN, zS = 2.98, 9.02
    # Wände innen: Täfelung unten, helles Putzfeld oben, Decke
    kiste('eiche', -11.99, 0.1, zN, -11.93, 0.9, zS, r=0)
    kiste('stuck', -11.99, 0.9, zN, -11.92, 2.84, zS, r=0)
    kiste('messing', -11.93, 0.895, zN + 0.002, -11.915, 0.925, zS - 0.002, r=0)
    kiste('eiche_dunkel', -11.99, 0.0, zN, -11.9, 0.1, zS, r=0)
    kiste('stuck', -11.99, 2.84, zN, -10.76, 2.9, zS, r=0)
    for zi, s in ((zN, 1), (zS, -1)):
        za, zb = sorted((zi - s * 0.005, zi + s * 0.012))
        kiste('stuck', -11.91, 0.9, za, -10.76, 2.84, zb, r=0)
        kiste('eiche', -11.91, 0.1, za, -10.76, 0.9, zb, r=0)
    # Regal mit Ordnern an der Rückwand
    rx1, rx2 = -11.92, -11.66
    for y in (1.05, 1.5, 1.95, 2.4):
        kiste('eiche', rx1, y, 3.3, rx2, y + 0.025, 8.7, r=0.002)
    for z in (3.3, 4.65, 6.0, 7.35, 8.7):
        kiste('eiche_dunkel', rx1 + 0.004, 1.06, z - 0.015, rx2 - 0.004, 2.41, z + 0.015, r=0.002)
    ordner = ('eiche_dunkel', 'terrakotta', 'porzellan', 'dunkel', 'terrakotta')
    zufall_ = [0.27, 0.3, 0.29, 0.31, 0.28, 0.3, 0.26, 0.31]
    for si, y in enumerate((1.075, 1.525, 1.975, 2.425)):
        for bucht in range(3):
            z0 = 3.33 + bucht * 1.35
            for i in range(12):
                h = zufall_[(i + si * 3 + bucht) % 8]
                m = ordner[(i * 2 + si + bucht) % 5]
                kiste(m, rx1 + 0.01, y, z0 + i * 0.1, rx2 - 0.01, y + h, z0 + i * 0.1 + 0.075, r=0)
    # Schreibtisch an der Front: Platte, Schubladenschränke links und rechts, Platz für die Knie vor Fenster 1
    kiste('eiche_dunkel', -11.06, 0.72, 3.0, -10.74, 0.75, 9.0, r=0.004)
    for z1, z2 in ((3.0, 3.9), (5.7, 9.0)):
        kiste('eiche_dunkel', -11.04, 0.04, z1, -10.76, 0.72, z2, r=0)
    kiste('eiche', -11.046, 0.08, 3.04, -11.04, 0.68, 3.86, r=0)
    for i in range(3):
        z1 = 5.74 + i * 1.08
        kiste('eiche', -11.046, 0.08, z1, -11.04, 0.68, z1 + 1.04, r=0)
        kiste('messing', -11.056, 0.4, z1 + 0.42, -11.046, 0.43, z1 + 0.62, r=0)
    kiste('messing', -11.056, 0.4, 3.35, -11.046, 0.43, 3.55, r=0)
    # Stuhl der Kassiererin
    sx, sz = -11.3, 4.8
    kiste('eiche', sx - 0.21, 0.41, sz - 0.21, sx + 0.21, 0.45, sz + 0.21, r=0.008, seg=2)
    for dx, dz in ((-0.18, -0.18), (0.18, -0.18), (-0.18, 0.18), (0.18, 0.18)):
        kiste('eiche_dunkel', sx + dx - 0.015, 0.0, sz + dz - 0.015, sx + dx + 0.015, 0.41, sz + dz + 0.015, r=0)
    kiste('eiche', sx - 0.245, 0.5, sz - 0.19, sx - 0.215, 0.88, sz + 0.19, r=0.006)
    for dz in (-0.17, 0.17):
        kiste('eiche_dunkel', sx - 0.245, 0.45, sz + dz - 0.015, sx - 0.215, 0.5, sz + dz + 0.015, r=0)
    # Telefon, Drucker, Monitor, Schreibtischlampe
    telefon(-10.92, 0.75, 4.2)
    drucker(-10.9, 0.75, 5.3)
    monitor(-10.97, 0.75, 5.5, -60)
    lampe_schreibtisch(-10.9, 0.75, 3.35)
    # Ablage unter dem Regal: Papierstapel neben dem Drucker
    kiste('stuck', -10.95, 0.75, 4.35, -10.82, 0.78, 4.52, r=0)


def telefon(x, y, z):
    kiste('dunkel', x - 0.09, y, z - 0.085, x + 0.09, y + 0.05, z + 0.085, r=0.008, seg=2)
    for dz in (-0.075, 0.075):
        kiste('dunkel', x - 0.03, y + 0.05, z + dz - 0.012, x + 0.03, y + 0.075, z + dz + 0.012, r=0.003)
    rohr('dunkel', [(x - 0.1, y + 0.065, z), (x - 0.1, y + 0.09, z), (x + 0.1, y + 0.09, z), (x + 0.1, y + 0.065, z)], 0.017, seg=7, rund=0.025)
    kiste('stuck', x - 0.06, y + 0.05, z - 0.04, x + 0.0, y + 0.054, z + 0.04, r=0)


def drucker(x, y, z):
    kiste('dunkel', x - 0.11, y, z - 0.1, x + 0.11, y + 0.12, z + 0.1, r=0.008, seg=2)
    kiste('stuck', x - 0.17, y + 0.06, z - 0.05, x - 0.1, y + 0.064, z + 0.05, r=0)           # Fahrkarte schaut heraus
    kiste('terrakotta', x - 0.17, y + 0.064, z - 0.05, x - 0.145, y + 0.067, z + 0.05, r=0)
    kiste('stuck', x - 0.07, y + 0.12, z - 0.07, x + 0.07, y + 0.126, z + 0.07, r=0)


def monitor(x, y, z, ry):
    """Flachbildschirm, Bildschirm zeigt bei ry = 0 nach Westen (−x), dann um ry Grad gedreht."""
    obs = [kiste('dunkel', x - 0.09, y, z - 0.11, x + 0.09, y + 0.014, z + 0.11, r=0.004),
           kiste('dunkel', x - 0.02, y + 0.004, z - 0.02, x + 0.02, y + 0.11, z + 0.02, r=0.003),
           kiste('dunkel', x - 0.025, y + 0.1, z - 0.2, x + 0.025, y + 0.36, z + 0.2, r=0.006),
           kiste('glas', x - 0.031, y + 0.115, z - 0.18, x - 0.024, y + 0.345, z + 0.18, r=0)]
    for o in obs:
        drehe(o, (x, y, z), 'y', ry)


def lampe_schreibtisch(x, y, z):
    dreh('messing', [(0.0, 0.0), (0.06, 0.0), (0.065, 0.01), (0.03, 0.025), (0.012, 0.03), (0.0, 0.03)], x, y, z, 12, scharf=60)
    rohr('messing', [(x, y + 0.03, z), (x, y + 0.3, z), (x + 0.1, y + 0.4, z)], 0.007, seg=6, rund=0.06)
    dreh('terrakotta', [(0.03, 0.0), (0.075, -0.1), (0.078, -0.1), (0.035, 0.0)], x + 0.12, y + 0.46, z, 12, scharf=60)


# ------------------------------------------------------------------ Kiosk (Ostwand)
def kiosk():
    theke()
    regal()
    schild_ruecken()
    samowar(10.7, 1.09, 3.6)
    gebaeck()
    teeglaeser()


def theke():
    """Theke x 10,4 … 11, z 2 … 4,6 (Klickfläche): Marmorplatte, Holzfüllungen, Goldleiste."""
    kiste('marmor', 10.385, 0, 1.985, 11.0, 0.1, 4.615, r=0.005)
    kiste('eiche_dunkel', 10.4, 0.09, 2.0, 11.0, 1.05, 4.6, r=0)
    kiste('marmor', 10.37, 1.05, 1.95, 11.03, 1.09, 4.65, r=0.006, seg=2)
    kiste('gold', 10.392, 1.0, 2.01, 10.41, 1.03, 4.59, r=0)
    kiste('gold', 10.41, 1.0, 1.992, 11.004, 1.03, 2.01, r=0)
    kiste('gold', 10.41, 1.0, 4.59, 11.004, 1.03, 4.608, r=0)
    for i in range(5):
        z1 = 2.1 + i * 0.5
        fuellung_x(10.4, -1, 0.2, 0.92, z1, z1 + 0.44)
    fuellung_z(2.0, -1, 0.2, 0.92, 10.5, 10.9)
    fuellung_z(4.6, 1, 0.2, 0.92, 10.5, 10.9)


def regal():
    """Regal an der Ostwand (Klickfläche x 11,5 … 11,95, y bis 1,95): unten Schrank mit Türen, oben drei Borde mit Flaschen, Gläsern, Dosen."""
    kiste('eiche_dunkel', 11.5, 0, 2.0, 11.93, 0.9, 4.6, r=0)
    for i in range(4):
        z1 = 2.06 + i * 0.63
        fuellung_x(11.5, -1, 0.14, 0.78, z1, z1 + 0.55)
    kiste('eiche', 11.48, 0.88, 1.98, 11.94, 0.92, 4.62, r=0.004)
    kiste('eiche_dunkel', 11.9, 0.92, 2.0, 11.945, 1.92, 4.6, r=0)                    # Rückwand
    for z in (2.0, 4.57):
        kiste('eiche_dunkel', 11.52, 0.92, z, 11.9, 1.92, z + 0.03, r=0)           # Seiten
    for y in (1.25, 1.58):
        kiste('eiche', 11.52, y, 2.03, 11.9, y + 0.025, 4.57, r=0.002)              # Borde
    kiste('eiche_dunkel', 11.48, 1.9, 1.98, 11.94, 1.95, 4.62, r=0.004)             # Deckplatte
    kiste('gold', 11.488, 1.86, 2.0, 11.5, 1.9, 4.6, r=0)
    farben = ['glas_gruen', 'tee', 'glas']
    bx = 11.72
    # 9 Flaschen: 2 auf dem Schrank, 3 auf dem mittleren, 4 auf dem oberen Bord
    pos = [(0.92, 2.25), (0.92, 2.45), (1.275, 2.3), (1.275, 2.5), (1.275, 2.7), (1.605, 2.3), (1.605, 2.45), (1.605, 2.6), (1.605, 2.75)]
    for i, (y, z) in enumerate(pos):
        flasche_(bx, y, z, farben[i % 3], 0.28 if i % 3 != 1 else 0.25)
    # Gläser (Wassergläser) und Dosen
    for z in (2.9, 3.1):
        glas_(bx, 0.92, z)
    for z in (3.25,):
        glas_(bx, 1.275, z)
    for z in (3.0, 3.2, 3.4):
        glas_(bx, 1.605, z)
    for z in (3.9, 4.1, 4.3):
        dose(bx, 0.92, z)
        dose(bx, 1.275, z + (0.0 if z < 4.3 else 0.0))
    for z in (3.8, 4.0, 4.2):
        dose(bx, 1.605, z)
    dose(bx, 1.035, 3.975)
    dose(bx, 1.035, 4.125)


def flasche_(x, y, z, mat, h, r=0.034):
    dreh(mat, [(r * 0.9, 0), (r, 0.006), (r, h * 0.55), (r * 0.85, h * 0.66), (r * 0.36, h * 0.8), (r * 0.34, h * 0.94)], x, y, z, 8, scharf=50)
    dreh('gold', [(r * 0.38, h * 0.93), (r * 0.38, h), (0, h)], x, y, z, 8)
    dreh('porzellan', [(r * 1.015, h * 0.16), (r * 1.025, h * 0.17), (r * 1.025, h * 0.46), (r * 1.015, h * 0.47)], x, y, z, 8, offen=True)


def glas_(x, y, z, r=0.032, h=0.1):
    dreh('glas', [(r * 0.8, 0), (r * 0.84, 0.004), (r, h), (r * 0.93, h), (r * 0.78, 0.012), (0, 0.012)], x, y, z, 8)


def dose(x, y, z, r=0.032, h=0.11):
    dreh('terrakotta', [(r * 0.92, 0), (r, 0.003), (r, h - 0.004), (r * 0.9, h), (0, h)], x, y, z, 8, scharf=60)
    dreh('porzellan', [(r * 1.012, h * 0.3), (r * 1.016, h * 0.32), (r * 1.016, h * 0.7), (r * 1.012, h * 0.72)], x, y, z, 8, offen=True)


def schild_ruecken():
    """Hinter dem Schild ЧАЙ · ПИРОЖКИ (x = 11,985; y 2,49 … 2,91; z 2,1 … 4,5): Rücken ab x = 11,995, Rahmen außen herum."""
    kiste('eiche_dunkel', 11.995, 2.455, 2.065, 12.012, 2.945, 4.535, r=0)
    xa, xb = 11.955, 12.0
    kiste('gold', xa, 2.91, 2.06, xb, 2.95, 4.54, r=0)
    kiste('gold', xa, 2.45, 2.06, xb, 2.49, 4.54, r=0)
    kiste('gold', xa, 2.49, 2.06, xb, 2.91, 2.1, r=0)
    kiste('gold', xa, 2.49, 4.5, xb, 2.91, 4.54, r=0)


# ------------------------------------------------------------------ Samowar, Gebäck, Tee
def samowar(x, y, z):
    """Samowar aus Messing (≈ 0,46 hoch, Klickfläche 0,3 × 0,3): Fuß, Bauch, Hals, Kanne oben, Hahn nach Westen, zwei Griffe."""
    dreh('messing', [(0.095, 0.0), (0.11, 0.006), (0.11, 0.016), (0.085, 0.03), (0.07, 0.045), (0.1, 0.06), (0.125, 0.095), (0.135, 0.15),
                     (0.13, 0.2), (0.11, 0.25), (0.085, 0.28), (0.07, 0.3), (0.075, 0.315), (0.095, 0.322), (0.09, 0.33), (0.0, 0.33)],
         x, y, z, 16, scharf=60)
    dreh('gold', [(0.137, 0.135), (0.14, 0.138), (0.14, 0.152), (0.137, 0.155)], x, y, z, 16, offen=True)                       # Zierband
    dreh('porzellan', [(0.03, 0.33), (0.065, 0.345), (0.08, 0.375), (0.078, 0.405), (0.06, 0.43), (0.03, 0.44), (0.0, 0.44)], x, y, z, 14, scharf=60)
    dreh('terrakotta', [(0.0795, 0.37), (0.0805, 0.372), (0.0805, 0.395), (0.0795, 0.397)], x, y, z, 14, offen=True)           # Streifen
    kugel('messing', 0.016, x, y + 0.455, z, seg=7, ringe=4)                                                                    # Deckelknopf
    rohr('porzellan', [(x + 0.07, y + 0.37, z), (x + 0.12, y + 0.4, z), (x + 0.115, y + 0.44, z)], 0.012, seg=6, rund=0.03)    # Henkel der Kanne
    rohr('porzellan', [(x - 0.07, y + 0.4, z), (x - 0.1, y + 0.425, z)], 0.012, seg=6)                                          # Ausguss der Kanne
    rohr('messing', [(x - 0.125, y + 0.14, z), (x - 0.15, y + 0.14, z), (x - 0.15, y + 0.12, z)], 0.011, seg=8, rund=0.01)    # Hahn
    kiste('messing', x - 0.157, y + 0.145, z - 0.025, x - 0.143, y + 0.16, z + 0.025, r=0)
    for s in (-1, 1):
        rohr('messing', [(x, y + 0.2, z + s * 0.13), (x, y + 0.205, z + s * 0.155), (x, y + 0.255, z + s * 0.155), (x, y + 0.265, z + s * 0.12)],
             0.009, seg=6, rund=0.02)


def gebaeck():
    """Teller mit Piroggen auf der Theke und ein Kuchenständer."""
    x, y, z = 10.68, 1.09, 3.02
    teller(x, y, z, r=0.14)
    for i in range(5):
        a = i * 2 * math.pi / 5 + 0.3
        kugel('terrakotta', 0.04, x + math.cos(a) * 0.075, y + 0.03, z + math.sin(a) * 0.075, sy=0.55, seg=7, ringe=4)
    for i in range(2):
        kugel('terrakotta', 0.04, x + (i - 0.5) * 0.06, y + 0.062, z + (i - 0.5) * 0.02, sy=0.55, seg=7, ringe=4)
    # Kuchenständer
    x, z = 10.68, 2.45
    dreh('porzellan', [(0.0, 0.0), (0.09, 0.0), (0.1, 0.006), (0.05, 0.016), (0.0, 0.02)], x, y, z, 14, scharf=60)
    rohr('messing', [(x, y + 0.02, z), (x, y + 0.17, z)], 0.009, seg=6)
    teller(x, y + 0.17, z, r=0.15)
    for i in range(5):
        a = i * 2 * math.pi / 5
        kugel('terrakotta', 0.032, x + math.cos(a) * 0.085, y + 0.2, z + math.sin(a) * 0.085, sy=0.55, seg=7, ringe=4)
    kugel('terrakotta', 0.032, x, y + 0.2, z, sy=0.55, seg=7, ringe=4)


def teeglas(x, y, z):
    """Teeglas im Messinghalter, 12 cm hoch."""
    dreh('messing', [(0.036, 0), (0.038, 0.006), (0.03, 0.014), (0.033, 0.02), (0.034, 0.07), (0.036, 0.074)], x, y, z, 12)
    dreh('tee', [(0.029, 0.07), (0.0305, 0.072), (0.0312, 0.098), (0.0, 0.098)], x, y, z, 12)
    dreh('glas', [(0.0312, 0.098), (0.0322, 0.1), (0.0325, 0.122), (0.0305, 0.123), (0.0302, 0.1)], x, y, z, 12)
    rohr('messing', [(x + 0.032, y + 0.066, z), (x + 0.066, y + 0.066, z), (x + 0.062, y + 0.024, z), (x + 0.032, y + 0.022, z)], 0.0042, seg=5, rund=0.02)


def teeglaeser():
    """Tablett mit drei Teegläsern."""
    tx, tz = 10.68, 4.12
    dreh('messing', [(0.0, 0.0), (0.17, 0.0), (0.18, 0.012), (0.17, 0.014), (0.0, 0.014)], tx, 1.09, tz, 18, scharf=50)
    for dx, dz in ((-0.07, -0.05), (0.06, -0.03), (-0.0, 0.08)):
        teeglas(tx + dx, 1.104, tz + dz)
