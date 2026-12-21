"""Teile-Skript „Dusche“ des Bades (Plan `bad`): Walk-in-Dusche in der Nordostecke und Handtuchheizkörper an der Nordwand.

Dusche x 2,75 … 3,8, z −3,4 … −2,4: flache Duschtasse mit Ablauf, Glaswand (x 2,74 … 2,76, z −3,4 … −2,55) mit Chromprofilen und
Haltestange zur Nordwand, Kopfbrause (Ø 0,25) an Wandarm von der Ostwand, Thermostat, Brausestange mit Handbrause und Schlauch,
Eckablage mit zwei Flaschen. Heizkörper x 1,85 … 2,55, y 0,3 … 1,4, z −3,4 … −3,3 mit zwei weich gehängten Handtüchern.
Eigene Materialien: bd_flasche (dunkelblaue Flasche), bd_gel (türkise Flasche).
Alles sitzt 2–3 mm vor den Wandfliesen (Nordwand z −3,4, Ostwand x 3,8).
"""
from werkstatt import *  # noqa: F403
from werkstatt import material

WN = -3.397          # Nordwand, 3 mm davor
WO = 3.797           # Ostwand, 3 mm davor


def _stoffe():
    material('bd_flasche', '#2a4f9a', glanz=0.8, rau=0.2)
    material('bd_gel', '#4fb9aa', glanz=0.8, rau=0.2)


# ------------------------------------------------------------------ Duschtasse und Glaswand
def tasse():
    """Flache Tasse (5 cm) mit Ablauf und Gitterrost in der Mitte der Fläche."""
    kiste('b_keramik', 2.75, 0, WN, WO, 0.05, -2.4, r=0.008)
    zylinder('chrom', 0.055, 0.004, 3.275, 0.0505, -2.9, seg=16, fase=0.001)
    zylinder('dunkel', 0.038, 0.0025, 3.275, 0.0535, -2.9, seg=12, fase=0.0005)
    for dz in (-0.02, 0.0, 0.02):                                  # Stege im Rost
        kiste('chrom', 3.275 - 0.034, 0.0542, -2.9 + dz - 0.002, 3.275 + 0.034, 0.0585, -2.9 + dz + 0.002, r=0)


def glaswand():
    """Glas 2 cm dünn, unten, oben und an beiden Enden gefasst; Haltestange von der Oberkante zur Nordwand."""
    kiste('b_duschglas', 2.74, 0.048, -3.395, 2.76, 1.99, -2.55, r=0)
    kiste('chrom', 2.737, 0.052, -3.396, 2.763, 0.072, -2.546, r=0.002)       # Fußprofil
    kiste('chrom', 2.738, 1.975, -3.396, 2.762, 2.0, -2.545, r=0.002)         # Kopfprofil
    kiste('chrom', 2.739, 0.06, WN, 2.761, 1.985, -3.384, r=0.002)             # Wandprofil (U)
    kiste('chrom', 2.739, 0.06, -2.564, 2.761, 1.985, -2.549, r=0.002)         # Profil am freien Rand
    # Haltestange: vom Glas (kurz unter der Oberkante) schräg zur Nordwand
    rohr('chrom', [(2.75, 1.93, -2.62), (3.1, 1.93, -3.39)], 0.011, seg=8)
    kiste('chrom', 2.76, 1.905, -2.65, 2.785, 1.955, -2.59, r=0.003)          # Klemme am Glas
    kiste('chrom', 3.06, 1.895, WN, 3.14, 1.965, -3.382, r=0.003)             # Flansch an der Wand


# ------------------------------------------------------------------ Kopfbrause, Thermostat, Handbrause
def kopfbrause():
    """Rund (Ø 0,25), Mitte x 3,35, z −2,95, y 2,03 … 2,08; Wandarm kommt von der Ostwand."""
    rohr('chrom', [(3.785, 2.115, -2.95), (3.35, 2.115, -2.95), (3.35, 2.07, -2.95)], 0.012, seg=8, rund=0.05)
    rohr('chrom', [(WO, 2.115, -2.95), (3.775, 2.115, -2.95)], 0.03, seg=12)                  # Rosette
    dreh('chrom', [(0.0, 0.0), (0.11, 0.0), (0.125, 0.007), (0.125, 0.03), (0.10, 0.046), (0.0, 0.052)], 3.35, 2.03, -2.95, seg=20)
    zylinder('dunkel', 0.1, 0.003, 3.35, 2.0285, -2.95, seg=20, fase=0.0005)                      # Düsenplatte unten


def thermostat():
    """Platte x 3,77 … 3,797, y 1,0 … 1,12, z −3,1 … −2,8 mit Temperatur- und Mengenknopf."""
    kiste('chrom', 3.77, 1.0, -3.1, WO, 1.12, -2.8, r=0.004)
    for z, mat in ((-3.02, 'chrom'), (-2.88, 'chrom')):
        rohr(mat, [(3.772, 1.06, z), (3.722, 1.06, z)], 0.026, seg=12)
    kiste('rot', 3.719, 1.055, -3.025, 3.7225, 1.09, -3.015, r=0)                              # Markierung heiß
    kiste('glas_blau', 3.719, 1.055, -2.885, 3.7225, 1.09, -2.875, r=0)                        # Markierung kalt


def brausestange():
    """Stange x 3,765 … 3,785 (Ø 2 cm) von y 1,15 bis 1,9 bei z −2,6, Handbrause im Halter, Schlauch zum Wandanschluss."""
    rohr('chrom', [(3.775, 1.15, -2.6), (3.775, 1.9, -2.6)], 0.01, seg=8)
    for y in (1.15, 1.88):
        kiste('chrom', 3.762, y - 0.01, -2.62, WO, y + 0.015, -2.58, r=0.002)                   # Wandhalter
    # Handbrause: Griff senkrecht, Kopf oben (hängt im Halter)
    zylinder('chrom', 0.015, 0.25, 3.752, 1.37, -2.6, seg=10, fase=0.002)
    dreh('chrom', [(0.015, 0.0), (0.03, 0.02), (0.047, 0.05), (0.047, 0.06), (0.0, 0.062)], 3.752, 1.62, -2.6, seg=14)
    zylinder('dunkel', 0.035, 0.002, 3.752, 1.6815, -2.6, seg=12, fase=0.0005)                    # Düsen
    kiste('chrom', 3.762, 1.5, -2.612, 3.79, 1.54, -2.588, r=0.002)                            # Halter
    # Schlauch (bewegt sich in weitem Bogen zum Anschluss unter dem Thermostat)
    rohr('stahl', [(3.752, 1.37, -2.6), (3.74, 1.2, -2.62), (3.715, 0.9, -2.68), (3.745, 0.84, -2.74), (3.78, 0.93, -2.76)],
         0.0075, seg=6, rund=0.1)
    rohr('chrom', [(WO, 0.94, -2.76), (3.768, 0.94, -2.76)], 0.016, seg=10)                    # Anschlussnippel


# ------------------------------------------------------------------ Eckablage mit Flaschen
def ablage():
    """Eckkorb in der Nordostecke y 1,2 … 1,25: Boden und zwei niedrige Ränder; Shampoo (dunkelblau, für ihn) und Duschgel."""
    kiste('chrom', 3.55, 1.2, WN, WO, 1.208, -3.15, r=0)
    kiste('chrom', 3.55, 1.208, -3.15, WO, 1.25, -3.142, r=0.001)
    kiste('chrom', 3.55, 1.208, WN, 3.558, 1.25, -3.15, r=0.001)
    for x, z, mat, r, h, kappe in ((3.63, -3.3, 'bd_flasche', 0.03, 0.15, 'chrom'), (3.725, -3.25, 'bd_gel', 0.026, 0.13, 'weiss')):
        y = 1.209
        dreh(mat, [(r - 0.003, 0), (r, 0.004), (r, h * 0.72), (r * 0.45, h * 0.88), (0.013, h * 0.92), (0.013, h * 0.96), (0.0, h * 0.96)],
             x, y, z, seg=14)
        zylinder('weiss', r + 0.0012, h * 0.34, x, y + h * 0.18, z, seg=14, fase=0.0005)           # Etikett
        zylinder(kappe, 0.017, 0.04, x, y + h * 0.9, z, seg=10, fase=0.003)                    # Pumpkopf / Kappe
        kiste(kappe, x - 0.003, y + h * 0.9 + 0.03, z - 0.02, x + 0.003, y + h * 0.9 + 0.045, z + 0.005, r=0)   # Auslauf


# ------------------------------------------------------------------ Handtuchheizkörper mit Handtüchern
def heizkoerper():
    """Zwei senkrechte Sammelrohre (Ø 3,6 cm) und neun waagrechte Rohre, weiß lackiert; zwei Wandhalter."""
    zc = -3.352
    for x in (1.87, 2.53):
        rohr('b_lack', [(x, 0.3, zc), (x, 1.4, zc)], 0.018, seg=10)
        for y in (0.45, 1.25):
            kiste('b_lack', x - 0.014, y, WN, x + 0.014, y + 0.03, zc - 0.012, r=0)
    for k in range(9):
        y = 0.34 + 0.13 * k
        rohr('b_lack', [(1.87, y, zc), (2.53, y, zc)], 0.0125, seg=8)
    kiste('chrom', 2.52, 0.305, zc - 0.014, 2.54, 0.335, zc + 0.014, r=0)                            # Ventil unten rechts


def handtuecher():
    """Blau (er) und weiß (sie), über die Rohre gehängt, mit weichen Querfalten und dicker Umschlagkante."""
    z1, z2 = -3.335, -3.245
    polster('b_frottee_blau', 1.9, 0.7, z1, 2.19, 1.3, z2, r=0.022, wulst=0.008, rippen=3, achse='y', tief=0.007, fein=2, ohne=('-y', '-z'))
    polster('b_frottee_blau', 1.897, 1.2, -3.343, 2.192, 1.305, -3.24, r=0.03, wulst=0.006, fein=2, ohne=('-y', '-z'))
    polster('b_frottee_weiss', 2.23, 0.8, z1, 2.5, 1.3, z2, r=0.022, wulst=0.008, rippen=3, achse='y', tief=0.007, fein=2, ohne=('-y', '-z'))
    polster('b_frottee_weiss', 2.227, 1.2, -3.343, 2.503, 1.305, -3.24, r=0.03, wulst=0.006, fein=2, ohne=('-y', '-z'))


def bau():
    _stoffe()
    tasse()
    glaswand()
    kopfbrause()
    thermostat()
    brausestange()
    ablage()
    heizkoerper()
    handtuecher()
