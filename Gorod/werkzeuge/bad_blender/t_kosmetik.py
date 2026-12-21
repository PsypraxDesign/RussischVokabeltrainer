"""Teile-Skript „Kosmetik“ des Bades (Plan `bad`): alles Kleine auf Waschtischplatte (Oberseite y 0,86) und Glasablage (oben y 1,0) an der Ostwand.
Lagen (Außenmaße) wie in LIESMICH.md, Abschnitt t_kosmetik – die Klickflächen in module/vannaya/raum3d.js hängen daran.
Die Platte selbst und die Ablage baut t_waschtisch; hier nur beim Ansehen (Umgebungsvariable BAD_PROBE=1) als Stellvertreter.
Eigene Materialien: bk_blau (blaue Kunststoffteile: Zahnbürste, Tubenkappe, Deckel), bk_rosa (rosa: Zahnbürste, Tasche, Flakon).
"""
import math
import os

from werkstatt import *  # noqa: F403
from werkstatt import kiste, dreh, zylinder, rohr, material

A = 0.862      # Standfläche auf der Platte (Oberseite 0,86 + 2 mm)
B = 1.002      # Standfläche auf der Glasablage (Oberseite 1,0 + 2 mm)


def _stoffe():
    material('bk_blau', '#3a74c4', glanz=0.8, rau=0.2)     # blauer Kunststoff
    material('bk_rosa', '#e58aa8', glanz=0.8, rau=0.2)     # rosa Kunststoff


def _probe():
    """Nur zum Ansehen: Platte und Ablage als Stellvertreter (im fertigen Bad baut t_waschtisch sie)."""
    if os.environ.get('BAD_PROBE') != '1':
        return
    kiste('b_stein', 3.25, 0.82, -2.35, 3.8, 0.86, -0.45, r=0)
    kiste('glas', 3.66, 0.98, -2.1, 3.8, 1.0, -0.7, r=0)


# ------------------------------------------------------------------ Mitte: Zahnputzbecher, Zahnpasta, Seife
def zahnputzbecher():
    """x 3,56 … 3,68, y 0,86 … 1,06, z −1,56 … −1,44: Becher mit zwei Zahnbürsten (Kopf blau bzw. rosa)."""
    x, z = 3.62, -1.50
    dreh('glas', [(0, 0), (0.032, 0), (0.036, 0.004), (0.043, 0.088), (0.0405, 0.088), (0.0335, 0.012), (0, 0.012)],
         x, A, z, 12, offen=True)
    for farbe, vx, vz in (('bk_blau', -1, -1), ('bk_rosa', 1, 1)):
        fuss = (x + vx * 0.006, A + 0.025, z + vz * 0.005)
        hals = (x + vx * 0.030, 1.016, z + vz * 0.026)
        spitze = (x + vx * 0.0345, 1.060, z + vz * 0.0295)
        rohr('weiss', [fuss, hals], 0.0048, seg=6)
        rohr(farbe, [hals, spitze], 0.0088, seg=4)


def zahnpasta():
    """x 3,3 … 3,48, y 0,86 … 0,9, z −1,5 … −1,44: liegende Tube, Kappe blau, Quetschkante hinten."""
    zm, ym = -1.47, A + 0.0195
    rohr('weiss', [(3.335, ym, zm), (3.445, ym, zm)], 0.0195, seg=10)
    rohr('bk_blau', [(3.37, ym, zm), (3.40, ym, zm)], 0.0205, seg=10)       # Farbband
    kiste('weiss', 3.30, A, zm - 0.0215, 3.335, A + 0.020, zm + 0.0215, r=0)   # gequetschtes Ende
    rohr('weiss', [(3.445, ym, zm), (3.452, ym, zm)], 0.0085, seg=8)         # Schulter
    rohr('bk_blau', [(3.452, ym, zm), (3.48, ym, zm)], 0.0125, seg=10)       # Kappe


def seifenschale():
    """x 3,55 … 3,69, y 0,86 … 0,9, z −1,32 … −1,22: Porzellanschale mit gelbem Seifenstück."""
    x1, x2, z1, z2 = 3.55, 3.69, -1.32, -1.22
    kiste('porzellan', x1 + 0.001, A, z1 + 0.001, x2 - 0.001, A + 0.004, z2 - 0.001, r=0)
    w = 0.004
    kiste('porzellan', x1, A + 0.002, z1, x2, A + 0.014, z1 + w, r=0)
    kiste('porzellan', x1, A + 0.002, z2 - w, x2, A + 0.014, z2, r=0)
    kiste('porzellan', x1, A + 0.002, z1 + w, x1 + w, A + 0.014, z2 - w, r=0)
    kiste('porzellan', x2 - w, A + 0.002, z1 + w, x2, A + 0.014, z2 - w, r=0)
    kiste('gelb', 3.576, A + 0.008, -1.296, 3.664, A + 0.038, -1.244, r=0.009, seg=1)


# ------------------------------------------------------------------ Er
def rasierer():
    """x 3,5 … 3,58, y 0,86 … 1,03, z −2,24 … −2,16: Elektrorasierer mit drei Scherfolien im Ladeständer."""
    x, z = 3.54, -2.20
    kiste('dunkel', 3.50, A, -2.24, 3.58, A + 0.014, -2.16, r=0.003)                 # Ladeständer
    kiste('dunkel', 3.527, A + 0.014, -2.213, 3.553, A + 0.05, -2.187, r=0)          # Wanne des Ständers
    kiste('stahl', 3.516, A + 0.05, -2.224, 3.564, A + 0.138, -2.176, r=0.006, seg=2)   # Gehäuse
    kiste('bk_blau', 3.5135, A + 0.075, -2.2255, 3.5665, A + 0.083, -2.1745, r=0)       # Ring
    kiste('dunkel', 3.5655, A + 0.09, -2.205, 3.5665, A + 0.12, -2.195, r=0)            # Schalter vorn (Ostseite)
    kiste('chrom', 3.5155, A + 0.138, -2.2235, 3.5645, A + 0.150, -2.1765, r=0)         # Scherkopf-Rahmen
    for dz in (-0.0165, 0.0, 0.0165):
        zylinder('chrom', 0.0075, 0.018, x, A + 0.150, z + dz, seg=10, fase=0.002)


def rasierschaum():
    """x 3,64 … 3,72, y 0,86 … 1,04, z −2,32 … −2,24: Spraydose blau mit weißem Etikett und Kappe."""
    x, z = 3.68, -2.28
    dreh('glas_blau', [(0.036, 0), (0.04, 0.004), (0.04, 0.128), (0.034, 0.144), (0.0185, 0.15)], x, A, z, 12)
    dreh('weiss', [(0.0405, 0.045), (0.0405, 0.1)], x, A, z, 12, offen=True)         # Etikettband
    dreh('weiss', [(0.0195, 0.152), (0.0195, 0.176), (0.012, 0.177), (0, 0.177)], x, A, z, 10)   # Kappe


def kamm():
    """x 3,3 … 3,45, y 0,86 … 0,875, z −2,24 … −2,2: liegender Kamm mit 18 Zähnen."""
    kiste('dunkel', 3.30, A, -2.24, 3.45, A + 0.013, -2.222, r=0)                    # Rücken
    n = 18
    pitch = (0.15 - 0.004) / (n - 1)
    for i in range(n):
        x1 = 3.30 + i * pitch
        kiste('dunkel', x1, A, -2.222, x1 + 0.004, A + 0.009, -2.20, r=0)


def rasierwasser():
    """x 3,7 … 3,78, y 1,0 … 1,14, z −1,98 … −1,92 auf der Ablage: eckige Glasflasche (braun), Etikett, goldene Kappe."""
    kiste('glas_braun', 3.70, B, -1.98, 3.78, B + 0.100, -1.92, r=0.006, seg=1)
    kiste('weiss', 3.698, B + 0.030, -1.968, 3.7005, B + 0.075, -1.932, r=0)         # Etikett (zur Raummitte)
    kiste('chrom', 3.724, B + 0.100, -1.966, 3.756, B + 0.108, -1.934, r=0)           # Hals
    kiste('messing', 3.72, B + 0.108, -1.97, 3.76, B + 0.138, -1.93, r=0.003)         # Kappe


def deo():
    """x 3,7 … 3,78, y 1,0 … 1,15, z −1,82 … −1,76: Spraydose, Alu mit blauem Band, dunkle Kappe."""
    x, z = 3.74, -1.79
    dreh('alu', [(0.026, 0), (0.03, 0.003), (0.03, 0.108), (0.025, 0.117), (0.0125, 0.122)], x, B, z, 12)
    dreh('bk_blau', [(0.0305, 0.035), (0.0305, 0.075)], x, B, z, 12, offen=True)
    dreh('dunkel', [(0.0135, 0.123), (0.0135, 0.146), (0.008, 0.148), (0, 0.148)], x, B, z, 10)


# ------------------------------------------------------------------ Sie
def kosmetiktasche():
    """x 3,3 … 3,5, y 0,86 … 0,98, z −0,7 … −0,5: weiche Tasche (Meeresgrün) mit Reißverschluss und Schieber."""
    polster('b_borte', 3.306, A + 0.002, -0.694, 3.494, A + 0.112, -0.506, r=0.03, wulst=0.006, fein=1, ohne=('-y',))
    kiste('chrom', 3.32, A + 0.108, -0.604, 3.48, A + 0.1165, -0.596, r=0)             # Reißverschluss
    kiste('messing', 3.46, A + 0.108, -0.61, 3.475, A + 0.117, -0.59, r=0)             # Schieber


def haarbuerste():
    """x 3,55 … 3,77, y 0,86 … 0,9, z −0,64 … −0,56: liegende Bürste, Holzgriff, Kopf mit Borsten."""
    kiste('b_eiche', 3.55, A, -0.612, 3.68, A + 0.022, -0.588, r=0.005, seg=1)         # Griff
    kiste('b_eiche', 3.66, A, -0.64, 3.77, A + 0.02, -0.56, r=0.008, seg=1)            # Kopf
    kiste('dunkel', 3.67, A + 0.0185, -0.63, 3.76, A + 0.0245, -0.57, r=0)             # Polster
    for i in range(6):
        for j in range(3):
            dreh('weiss', [(0.0035, 0), (0.0035, 0.0145), (0, 0.0145)], 3.68 + i * 0.0145, A + 0.0245, -0.6 + j * 0.0165, 4)


def parfum():
    """x 3,7 … 3,78, y 1,0 … 1,12, z −0,98 … −0,92 auf der Ablage: runder Flakon (rosa Glas) mit goldener Kappe."""
    x, z = 3.74, -0.95
    dreh('bk_rosa', [(0.024, 0), (0.03, 0.005), (0.03, 0.066), (0.026, 0.08), (0.012, 0.084), (0.012, 0.088)], x, B, z, 10)
    dreh('messing', [(0.0125, 0.087), (0.0125, 0.118), (0.0095, 0.118), (0, 0.118)], x, B, z, 10)


def cremetiegel():
    """x 3,7 … 3,78, y 1,0 … 1,05, z −1,12 … −1,04 auf der Ablage: Tiegel, weiß mit blauem Deckel."""
    x, z = 3.74, -1.08
    dreh('porzellan', [(0.034, 0), (0.038, 0.004), (0.038, 0.03)], x, B, z, 12)
    dreh('bk_blau', [(0.04, 0.026), (0.04, 0.046), (0.036, 0.048), (0, 0.048)], x, B, z, 12)


def lippenstift():
    """x 3,72 … 3,76, y 1,0 … 1,07, z −0,82 … −0,79: goldene Hülse, rote Spitze."""
    x, z = 3.74, -0.805
    dreh('messing', [(0.0145, 0), (0.0145, 0.036), (0.0125, 0.036)], x, B, z, 10)
    dreh('rot', [(0.0115, 0.034), (0.0115, 0.058), (0.007, 0.068), (0, 0.068)], x, B, z, 10)


def wimperntusche():
    """x 3,72 … 3,76, y 1,0 … 1,12, z −0,76 … −0,73: rosa Röhrchen mit langer dunkler Kappe."""
    x, z = 3.74, -0.745
    dreh('bk_rosa', [(0.0145, 0), (0.0145, 0.066), (0.0125, 0.066)], x, B, z, 10)
    dreh('dunkel', [(0.0148, 0.062), (0.0148, 0.116), (0.0095, 0.118), (0, 0.118)], x, B, z, 10)


# ------------------------------------------------------------------ Ablage Mitte
def schere():
    """x 3,69 … 3,79, y 1,0 … 1,01, z −1,4 … −1,3: liegende Schere, Klingen aus Chrom, Griffringe blau."""
    px, pz, y = 3.737, -1.35, B + 0.0035
    a = math.radians(19)
    for s in (1, -1):
        tip = (px - 0.046 * math.cos(a), y, pz + s * 0.046 * math.sin(a))
        rohr('chrom', [tip, (px, y, pz)], 0.0042, seg=4)
        rohr('chrom', [(px, y, pz), (px + 0.026 * math.cos(a), y, pz - s * 0.026 * math.sin(a))], 0.0042, seg=4)
        cx, cz = px + 0.041 * math.cos(a) + 0.0085, pz - s * (0.041 * math.sin(a) + 0.003)
        ring = [(cx + 0.0085 * math.cos(2 * math.pi * k / 10), y, cz + 0.0085 * math.sin(2 * math.pi * k / 10)) for k in range(1, 10)]
        rohr('bk_blau', ring, 0.0025, seg=4)


def wattepads():
    """x 3,7 … 3,78, y 1,0 … 1,1, z −1,6 … −1,52: Glasdose, darin ein Stapel weißer Wattepads."""
    x, z = 3.74, -1.56
    dreh('glas', [(0, 0), (0.034, 0), (0.04, 0.004), (0.04, 0.07), (0.0375, 0.07), (0.0375, 0.008), (0, 0.008)], x, B, z, 12, offen=True)
    zylinder('weiss', 0.031, 0.052, x, B + 0.0085, z, seg=12, fase=0.001)
    for u in (0.0605, 0.0735, 0.0865):
        zylinder('weiss', 0.033, 0.012, x + (0.002 if u > 0.07 else -0.002), B + u, z, seg=12, fase=0.002)


def bau():
    _stoffe()
    _probe()
    zahnputzbecher()
    zahnpasta()
    seifenschale()
    rasierer()
    rasierschaum()
    kamm()
    rasierwasser()
    deo()
    kosmetiktasche()
    haarbuerste()
    parfum()
    cremetiegel()
    lippenstift()
    wimperntusche()
    schere()
    wattepads()
