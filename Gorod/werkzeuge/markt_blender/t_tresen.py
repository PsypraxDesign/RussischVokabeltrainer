"""Käse-/Wursttheke mit Rückwand und Waage, zwei Kassen mit Trennwand und Drehstuhl, Tütenständer, Korbsockel, Wagenbügel.

Alle Lagen wie bisher in module/supermarket/raum3d.js und raum3d_moebel.js. Die App zeichnet selbst: Ware, Glas, Waagenbild,
Kassenband, Scannerlicht, Kassenanzeige, Nummernleuchte, Wagen, Körbe, Menschen."""
import math
import random

from kit import bild, blatt, gruppe, schild
from raum import Z1
from werkstatt import PROXYS, dreh, kugel, polster, rohr, zylinder
from werkstatt import kiste as _kiste

zufall = random.Random(11)

# Theke
X1, X2, ZV = 3.9, 9.7, -5.5
XM, ZH = (X1 + X2) / 2, ZV - 1.0
DECK_Y, DECK_Z, DECK_GRAD = 0.89, ZV - 0.38, math.degrees(0.1)
# Kassen
KZ1, KZ2 = 1.6, 5.4
BAND_LANG = (KZ2 - KZ1) * 0.5
ZS = KZ1 + 0.1 + BAND_LANG + 0.3                                # Scanner


def kiste(mat, x1, y1, z1, x2, y2, z2, r=0.008, **kw):
    """Schmale Leisten und Kleinteile ohne Fase (12 statt 44 Dreiecke – die sieht man dort nicht)."""
    if min(abs(x2 - x1), abs(y2 - y1), abs(z2 - z1)) < 0.03:
        r = 0
    return _kiste(mat, x1, y1, z1, x2, y2, z2, r=r, **kw)


def proxy(x1, y1, z1, x2, y2, z2):
    kiste('proxy', x1, y1, z1, x2, y2, z2, r=0, liste=PROXYS)


def rahmen_s(mat, x1, y1, x2, y2, z, breit=0.018, tief=0.012):
    """Profilrahmen auf einer Südfläche bei z (steht um tief davor)."""
    kiste(mat, x1, y2 - breit, z - 0.003, x2, y2, z + tief, r=0.005)
    kiste(mat, x1, y1, z - 0.003, x2, y1 + breit, z + tief, r=0.005)
    kiste(mat, x1, y1 + breit - 0.002, z - 0.003, x1 + breit, y2 - breit + 0.002, z + tief - 0.001, r=0.005)
    kiste(mat, x2 - breit, y1 + breit - 0.002, z - 0.003, x2, y2 - breit + 0.002, z + tief - 0.001, r=0.005)


def rahmen_x(mat, x, s, z1, y1, z2, y2, breit=0.016, tief=0.01):
    """Profilrahmen auf einer Seitenfläche bei x; s = +1 zeigt nach Osten, −1 nach Westen."""
    a, b = x - s * 0.003, x + s * tief
    kiste(mat, a, y2 - breit, z1, b, y2, z2, r=0.004)
    kiste(mat, a, y1, z1, b, y1 + breit, z2, r=0.004)
    for c, d in ((z1, z1 + breit), (z2 - breit, z2)):
        kiste(mat, a, y1 + breit - 0.002, c, x + s * (tief - 0.001), y2 - breit + 0.002, d, r=0.004)


# ================================================================== Theke
def korpus():
    """Unterbau mit grünen Feldern, Messingprofilen, Marmorkante und Stoßstange."""
    kiste('m_holz_d', X1 + 0.01, 0, ZV - 0.95, X2 - 0.01, 0.1, ZV - 0.03, r=0)
    kiste('m_gruen_d', X1, 0, ZV - 0.035, X2, 0.1, ZV + 0.006, r=0.006)                    # Sockel
    kiste('messing', X1 - 0.002, 0.1, ZV - 0.03, X2 + 0.002, 0.118, ZV + 0.012, r=0.004)
    kiste('m_gruen', X1 + 0.002, 0.11, ZV - 0.968, X2 - 0.002, 0.838, ZV - 0.012, r=0.004)
    n = 6
    feld = (X2 - X1 - 0.07) / n
    for i in range(n + 1):                                                                  # Pilaster
        x = X1 + i * feld
        kiste('m_gruen_d', x, 0.118, ZV - 0.014, x + 0.07, 0.83, ZV + 0.006, r=0.006)
        for dx in (0.022, 0.048):
            kiste('messing', x + dx - 0.004, 0.19, ZV + 0.004, x + dx + 0.004, 0.74, ZV + 0.01, r=0)
        kiste('messing', x + 0.008, 0.76, ZV + 0.004, x + 0.062, 0.8, ZV + 0.014, r=0.006)
    for i in range(n):
        a, b = X1 + i * feld + 0.07 + 0.05, X1 + (i + 1) * feld - 0.05
        m = (a + b) / 2
        rahmen_s('messing', a, 0.16, b, 0.44, ZV - 0.012)                                   # unteres Feld
        kiste('m_gruen_d', a + 0.045, 0.205, ZV - 0.015, b - 0.045, 0.395, ZV - 0.002, r=0.01)
        rahmen_s('messing', a, 0.555, b, 0.79, ZV - 0.012)                                  # oberes Feld
        kiste('m_marmor', a + 0.04, 0.595, ZV - 0.015, b - 0.04, 0.75, ZV - 0.004, r=0.006)
        for q, a_, t in ((0.055, 0.006, 0.006), (0.032, 0.009, 0.014)):                      # Medaillon
            rohr('messing', [(m, 0.6725, ZV - a_), (m, 0.6725, ZV - 0.004 + t)], q, seg=12)
    rohr('messing', [(X1 - 0.005, 0.497, ZV + 0.036), (X2 + 0.005, 0.497, ZV + 0.036)], 0.017, seg=10)   # Stoßstange
    for i in range(n + 1):
        x = X1 + i * feld + 0.035
        rohr('messing', [(x, 0.497, ZV - 0.01), (x, 0.497, ZV + 0.036)], 0.009, seg=6)
    for x, s in ((X1 + 0.002, -1), (X2 - 0.002, 1)):                                        # Stirnseiten
        rahmen_x('messing', x, s, ZV - 0.9, 0.17, ZV - 0.1, 0.45)
        rahmen_x('messing', x, s, ZV - 0.9, 0.54, ZV - 0.1, 0.78)
    # Marmorkante vorn und an den Enden, darunter ein Messingband
    kiste('messing', X1 - 0.008, 0.822, ZV - 0.04, X2 + 0.008, 0.842, ZV + 0.01, r=0.004)
    kiste('m_marmor', X1 - 0.02, 0.84, ZV - 0.064, X2 + 0.02, 0.875, ZV + 0.024, r=0.012, seg=2)
    for a, b in ((X1 - 0.018, X1 + 0.034), (X2 - 0.034, X2 + 0.018)):
        kiste('m_marmor', a, 0.838, ZV - 0.97, b, 0.873, ZV - 0.062, r=0.006)


def auslage():
    """Geneigte Marmorfläche wie bisher (Mitte y 0,89, z ZV − 0,38, Neigung 0,1); Bretter und Platten unter der Ware."""
    kiste('m_holz_d', X1 + 0.042, 0.836, ZV - 0.7, X2 - 0.042, 0.855, ZV - 0.062, r=0)
    with gruppe((XM, DECK_Y, DECK_Z), DECK_GRAD, 'x'):
        def k(mat, x1, y1, z1, x2, y2, z2, r=0.0, **kw):
            kiste(mat, x1, DECK_Y + y1, DECK_Z + z1, x2, DECK_Y + y2, DECK_Z + z2, r=r, **kw)
        k('m_marmor', X1 + 0.034, -0.022, -0.33, X2 - 0.034, 0.0, 0.33, r=0.003)
        k('messing', X1 + 0.034, -0.03, -0.346, X2 - 0.034, 0.018, -0.33, r=0.004)          # hintere Kante
        k('m_holz', 4.89, -0.001, -0.31, 6.15, 0.01, 0.31, r=0.004)                         # Käsebrett
        for x1, x2 in ((6.19, 7.24), (7.43, 8.2)):                                          # Porzellanplatten Wurst, Schinken
            k('porzellan', x1, -0.001, -0.31, x2, 0.009, 0.31, r=0.004)
            for a, b in ((x1 + 0.006, x1 + 0.018), (x2 - 0.018, x2 - 0.006)):
                k('m_gruen', a, 0.008, -0.31, b, 0.0115, 0.31)
        # Ware als Schattengeber
        for x1, x2, hoch in ((4.95, 6.09, 0.075), (6.24, 6.72, 0.075), (6.87, 7.1, 0.06), (7.5, 8.1, 0.09)):
            proxy(x1, DECK_Y + 0.02, DECK_Z - 0.27, x2, DECK_Y + 0.02 + hoch, DECK_Z + 0.24)
        for x in (6.17, 7.335, 4.87, 8.245):                                                # Petersilie zwischen den Sorten
            for j in range(9):
                z = DECK_Z - 0.27 + j * 0.068
                for q in range(3):
                    blatt(x + zufall.uniform(-0.008, 0.008), DECK_Y + 0.004, z, q * 120 + j * 47, 0.042, 0.03, 0.9, 0.5, mat='m_blatt', teile=2)
        # linkes Ende: zwei Schalen Oliven (x 4,02 … 4,78)
        for x, z, mat in ((4.22, 0.1, 'm_gruen_d'), (4.6, -0.08, 'dunkel')):
            dreh('porzellan', [(0.09, 0), (0.155, 0.055), (0.162, 0.072), (0.146, 0.07), (0.135, 0.05)], x, DECK_Y, DECK_Z + z, 20, offen=True)
            dreh(mat, [(0.138, 0.049), (0.09, 0.06), (0, 0.066)], x, DECK_Y, DECK_Z + z, 12, offen=True)
            for j in range(16):
                r, a = 0.11 * math.sqrt((j + 0.5) / 16), j * 2.4
                kugel(mat, 0.02, x + r * math.sin(a), DECK_Y + 0.068 - r * 0.1, DECK_Z + z + r * math.cos(a), sy=0.8, seg=6, ringe=4)
        # rechtes Ende: Holzbrett mit Käsemesser, Stapel Teller
        k('m_holz', 8.42, 0.0, -0.06, 8.94, 0.022, 0.24, r=0.006)
        k('chrom', 8.5, 0.022, 0.05, 8.73, 0.027, 0.1)
        k('dunkel', 8.73, 0.022, 0.062, 8.86, 0.04, 0.092, r=0.006)
        for j in range(5):
            dreh('porzellan', [(0.07, 0), (0.125, 0.012), (0.122, 0.016), (0, 0.008)], 9.28, DECK_Y + j * 0.012, DECK_Z + 0.05, 18)


def vitrine():
    """Messinggestell zu den Scheiben der App: schräge dünne Pfosten, Holme oben, Lichtleiste."""
    zg = lambda y: ZV - 0.036 - (y - 0.838) * 0.2656 + 0.007                                # knapp vor der Frontscheibe
    for x in (X1 + 0.014, 5.4, 6.9, 8.4, X2 - 0.014):
        rohr('messing', [(x, 0.87, zg(0.87)), (x, 1.308, zg(1.308))], 0.0075, seg=8)
        kiste('messing', x - 0.016, 0.874, zg(0.875) - 0.018, x + 0.016, 0.89, zg(0.875) + 0.012, r=0.004)
    rohr('messing', [(X1, 1.314, ZV - 0.157), (X2, 1.314, ZV - 0.157)], 0.009, seg=8)
    rohr('messing', [(X1, 1.31, ZV - 0.474), (X2, 1.31, ZV - 0.474)], 0.008, seg=8)
    for x in (X1 + 0.006, X2 - 0.006):
        rohr('messing', [(x, 0.87, ZV - 0.765), (x, 1.3, ZV - 0.765), (x, 1.31, ZV - 0.16)], 0.009, seg=8, rund=0.03)
        kugel('messing', 0.018, x, 1.318, ZV - 0.157, seg=10, ringe=6)
    kiste('messing', X1 + 0.1, 1.283, ZV - 0.525, X2 - 0.1, 1.3, ZV - 0.473, r=0.005)       # Gehäuse der Lichtleiste
    kiste('m_led', X1 + 0.11, 1.27, ZV - 0.514, X2 - 0.11, 1.282, ZV - 0.486, r=0)


def preisschilder():
    """СЫР, КОЛБАСА, ВЕТЧИНА auf Stäben über der Ware."""
    for feld, x in (('k_syr', 5.45), ('k_kolbasa', 6.7), ('k_vetchina', 7.8)):
        z = ZV - 0.62
        rohr('messing', [(x, 0.89, z - 0.01), (x, 1.11, z - 0.01)], 0.005, seg=6)
        kiste('messing', x - 0.138, 1.102, z - 0.014, x + 0.138, 1.238, z + 0.004, r=0.004)
        schild(feld, x, 1.17, z + 0.0065, 0.26, 0.124, 'S')


def ablage_und_waage():
    # Ablage (x 8,3 … 9,3, Oberkante 1,32) auf grüner Stütze
    kiste('m_gruen_d', 8.32, 0.84, ZH + 0.485, 9.28, 1.292, ZH + 0.515, r=0.004)
    rahmen_s('messing', 8.38, 0.96, 9.22, 1.24, ZH + 0.515, breit=0.014, tief=0.008)
    kiste('m_marmor', 8.3, 1.29, ZH, 9.3, 1.32, ZH + 0.5, r=0.006)
    kiste('messing', 8.305, 1.276, ZH + 0.47, 9.295, 1.291, ZH + 0.508, r=0.003)
    # Waage: rotes Gehäuse, Stahlteller, Stange, Kopf (Anzeigebild der App bei z −6,298)
    x, y, z = 8.72, 1.32, ZH + 0.28
    for dx in (-0.12, 0.12):
        for dz in (-0.11, 0.11):
            zylinder('dunkel', 0.016, 0.014, x + dx, y, z + dz, 8)
    kiste('m_rot', x - 0.15, y + 0.01, z - 0.14, x + 0.15, y + 0.072, z + 0.14, r=0.022, seg=2)
    kiste('messing', x - 0.08, y + 0.026, z + 0.138, x + 0.08, y + 0.054, z + 0.143, r=0.002)
    zylinder('chrom', 0.05, 0.012, x - 0.02, y + 0.068, z, 14)
    kiste('chrom', x - 0.16, y + 0.076, z - 0.15, x + 0.16, y + 0.088, z + 0.15, r=0.005)
    rohr('chrom', [(x + 0.1, y + 0.05, z - 0.11), (x + 0.1, y + 0.37, z - 0.11)], 0.014, seg=8)
    kiste('m_rot', x - 0.014, 1.679, z - 0.128, x + 0.214, 1.813, ZH + 0.192, r=0.012, seg=2)
    kiste('dunkel', x - 0.004, 1.69, ZH + 0.188, x + 0.204, 1.8, ZH + 0.1925, r=0)


def podest():
    """Standbrett der Verkäuferin (Oberkante 0,1)."""
    z = ZH - 0.42
    kiste('m_holz_d', 6.0, 0, z - 0.4, 7.2, 0.085, z + 0.4, r=0.008)
    for i in range(7):
        kiste('m_holz', 6.03, 0.083, z - 0.38 + i * 0.11, 7.17, 0.1, z - 0.29 + i * 0.11, r=0.004)


# ================================================================== Rückwand
def rueckwand():
    kiste('m_kachel', 3.6, 0, Z1 + 0.002, 10.0, 2.49, Z1 + 0.014, r=0)
    kiste('m_holz_d', 3.57, 2.48, Z1 + 0.002, 10.03, 2.535, Z1 + 0.05, r=0.008)
    kiste('messing', 3.59, 2.462, Z1 + 0.012, 10.01, 2.484, Z1 + 0.03, r=0.004)
    for x in (3.6, 10.0):
        kiste('m_holz_d', x - 0.03, 0, Z1 + 0.004, x + 0.03, 2.482, Z1 + 0.035, r=0.006)
    kiste('messing', 3.62, 1.33, Z1 + 0.012, 9.98, 1.346, Z1 + 0.02, r=0)                   # Zierfuge in den Fliesen
    # Arbeitsplatte mit Unterschrank
    kiste('dunkel', 3.93, 0, Z1 + 0.03, 9.67, 0.08, Z1 + 0.45, r=0)
    kiste('m_holz_d', 3.9, 0.08, Z1 + 0.02, 9.7, 0.862, Z1 + 0.5, r=0.004)
    b = 5.8 / 10
    for i in range(10):
        a = 3.9 + i * b
        kiste('m_holz', a + 0.02, 0.12, Z1 + 0.498, a + b - 0.02, 0.82, Z1 + 0.514, r=0.008)
        u = a + (b - 0.07 if i % 2 == 0 else 0.07)
        kiste('messing', u - 0.008, 0.6, Z1 + 0.51, u + 0.008, 0.73, Z1 + 0.532, r=0.005)
    kiste('m_marmor', 3.87, 0.86, Z1 + 0.016, 9.73, 0.9, Z1 + 0.54, r=0.01)
    # Stange für die Hängewürste (y 2,12), Haken und Schnüre
    z = Z1 + 0.2
    rohr('messing', [(3.98, 2.12, z), (9.62, 2.12, z)], 0.014, seg=8)
    for x in (4.02, 5.4, 6.8, 8.2, 9.58):
        rohr('messing', [(x, 2.12, z), (x, 2.17, Z1 + 0.01)], 0.009, seg=6)
    for i in range(16):
        x = 4.4 + i * 0.3 + (i % 2) * 0.05
        rohr('papier', [(x, 2.125, z + 0.016), (x, 2.092, z)], 0.004, seg=4)
        proxy(x - 0.02, 1.82, z - 0.02, x + 0.02, 2.08, z + 0.02)


def wandbrett(x1, x2, y=1.45):
    kiste('m_holz', x1, y - 0.028, Z1 + 0.012, x2, y, Z1 + 0.19, r=0.006)
    for x in (x1 + 0.08, x2 - 0.08):
        rohr('messing', [(x, y - 0.14, Z1 + 0.016), (x, y - 0.03, Z1 + 0.15)], 0.007, seg=6)
        rohr('messing', [(x, y - 0.16, Z1 + 0.018), (x, y - 0.026, Z1 + 0.018)], 0.007, seg=6)


def glas_eingemachtes(x, y, z, r=0.065, h=0.17, mat='m_blatt'):
    dreh(mat, [(r * 0.9, 0), (r, 0.012), (r, h * 0.8), (r * 0.7, h * 0.92)], x, y, z, 12, scharf=50)
    dreh('chrom', [(r * 0.76, h * 0.9), (r * 0.76, h), (0, h + 0.004)], x, y, z, 12, scharf=50)
    dreh('papier', [(r * 1.01, h * 0.28), (r * 1.015, h * 0.6)], x, y, z, 12, offen=True)


def dose(x, y, z, mat, r=0.052, h=0.13):
    zylinder(mat, r, h, x, y, z, 12)
    zylinder('messing', r * 1.04, 0.018, x, y + h - 0.002, z, 12)
    dreh('papier', [(r * 1.012, h * 0.3), (r * 1.012, h * 0.7)], x, y, z, 12, offen=True)


def geraete():
    z = Z1 + 0.11
    wandbrett(4.0, 5.55)
    for i, m in enumerate(('m_blatt', 'm_rot', 'm_blatt', 'messing', 'm_rot')):
        glas_eingemachtes(4.14 + i * 0.165, 1.45, z, mat=m)
    for i, m in enumerate(('m_rot', 'm_gruen', 'm_rot', 'm_gruen')):
        dose(5.05 + i * 0.13, 1.45, z, m)
    wandbrett(9.2, 9.88)
    for i, m in enumerate(('m_gruen', 'm_rot', 'm_gruen', 'm_rot')):
        dose(9.3 + i * 0.158, 1.45, z, m, r=0.06, h=0.17 - 0.03 * (i % 2))
    # Schneidbretter, an die Wand gelehnt
    for x, b, h, m, dz in ((5.95, 0.42, 0.55, 'm_holz', 0.0), (6.1, 0.34, 0.42, 'm_holz_d', 0.03), (4.35, 0.36, 0.46, 'm_holz', 0.0)):
        with gruppe((x, 0.9, Z1 + 0.1 + dz), -7, 'x'):
            kiste(m, x - b / 2, 0.902, Z1 + 0.09 + dz, x + b / 2, 0.9 + h, Z1 + 0.115 + dz, r=0.012, seg=2)
            rohr('dunkel', [(x, 0.9 + h - 0.06, Z1 + 0.11 + dz), (x, 0.9 + h - 0.06, Z1 + 0.119 + dz)], 0.02, seg=10)
    # Messerblock
    x = 7.55
    kiste('m_holz_d', x - 0.09, 0.9, Z1 + 0.14, x + 0.09, 1.11, Z1 + 0.3, r=0.02, seg=2)
    for i in range(4):
        u = x - 0.055 + i * 0.037
        kiste('dunkel', u - 0.009, 1.11, Z1 + 0.19, u + 0.009, 1.19 + 0.012 * (i % 2), Z1 + 0.22, r=0.005)
        kiste('chrom', u - 0.01, 1.108, Z1 + 0.186, u + 0.01, 1.122, Z1 + 0.224, r=0)
    # Packpapierrolle auf Halter
    for u in (7.92, 8.38):
        kiste('messing', u - 0.012, 0.9, Z1 + 0.2, u + 0.012, 1.02, Z1 + 0.26, r=0.004)
    rohr('messing', [(7.9, 1.01, Z1 + 0.23), (8.4, 1.01, Z1 + 0.23)], 0.008, seg=6)
    rohr('papier', [(7.94, 1.01, Z1 + 0.23), (8.36, 1.01, Z1 + 0.23)], 0.065, seg=16)
    aufschnittmaschine()


def aufschnittmaschine():
    """Rote Aufschnittmaschine x 8,66 … 9,14 · y 0,9 … 1,32."""
    x, y, z = 8.9, 0.9, Z1 + 0.28
    for dx in (-0.17, 0.17):
        for dz in (-0.12, 0.12):
            zylinder('dunkel', 0.022, 0.022, x + dx, y, z + dz, 8)
    kiste('m_rot', x - 0.22, y + 0.018, z - 0.17, x + 0.22, y + 0.11, z + 0.17, r=0.04, seg=2)
    kiste('m_rot', x - 0.16, y + 0.1, z - 0.09, x + 0.05, y + 0.29, z + 0.08, r=0.05, seg=3)
    mx, my = x - 0.05, y + 0.255
    for r, a, b, m in ((0.15, 0.15, 0.162, 'chrom'), (0.163, 0.11, 0.15, 'm_rot'), (0.05, 0.16, 0.176, 'm_rot'), (0.018, 0.174, 0.188, 'messing')):
        rohr(m, [(mx, my, z + a), (mx, my, z + b)], r, seg=20)
    kiste('m_stahl', x + 0.1, y + 0.11, z + 0.1, x + 0.23, y + 0.3, z + 0.118, r=0.004)        # Schlitten
    kiste('m_stahl', x + 0.1, y + 0.113, z - 0.06, x + 0.23, y + 0.125, z + 0.2, r=0.004)
    rohr('dunkel', [(x + 0.19, y + 0.29, z + 0.11), (x + 0.21, y + 0.35, z + 0.11)], 0.014, seg=8)
    kugel('dunkel', 0.024, x + 0.213, y + 0.36, z + 0.11, seg=10, ringe=6)


# ================================================================== Kassen
def kasse(x1, x2):
    """Kunde geht westlich vorbei (x < x1), Kassierer sitzt östlich. Band, Laser, Anzeigebild und Nummernleuchte: App."""
    xm, zm = (x1 + x2) / 2, (KZ1 + KZ2) / 2
    kiste('m_gruen_d', x1 - 0.008, 0, KZ1 - 0.008, x2 + 0.008, 0.1, KZ2 + 0.008, r=0.006)
    kiste('m_holz', x1 + 0.004, 0.1, KZ1 + 0.004, x2 - 0.004, 0.842, KZ2 - 0.004, r=0.01)
    for x, s in ((x1 + 0.004, -1), (x2 - 0.004, 1)):                                        # Längsseiten
        # Westen: vorn steht das Kleinkramregal (z 1,84 … 3,46), dahinter zwei Felder; Osten: drei Felder
        felder = ((3.56, 4.42), (4.51, KZ2 - 0.1)) if s < 0 else ((KZ1 + 0.1, 2.75), (2.84, 4.06), (4.15, KZ2 - 0.1))
        for a, b in felder:
            kiste('m_gruen', x - s * 0.004, 0.17, a, x + s * 0.007, 0.77, b, r=0.006)
            rahmen_x('messing', x + s * 0.006, s, a + 0.03, 0.2, b - 0.03, 0.74, breit=0.012, tief=0.007)
        kiste('messing', x - s * 0.004, 0.806, KZ1 + 0.02, x + s * 0.01, 0.826, KZ2 - 0.02, r=0.004)
    rahmen_s('messing', x1 + 0.08, 0.2, x2 - 0.08, 0.74, KZ2 - 0.004, breit=0.014)            # Südende
    kiste('m_gruen', x1 + 0.094, 0.214, KZ2 - 0.01, x2 - 0.094, 0.726, KZ2 + 0.001, r=0)
    kiste('m_gruen', x1 + 0.08, 0.17, KZ1 - 0.006, x2 - 0.08, 0.77, KZ1 + 0.008, r=0.006)     # Nordende
    # Platte
    kiste('m_stahl', x1 - 0.02, 0.84, KZ1 - 0.02, x2 + 0.02, 0.875, KZ2 + 0.02, r=0.01, seg=2)
    # Rahmen ums Band
    ze = KZ1 + 0.1 + BAND_LANG
    for s in (-1, 1):
        a = xm + s * ((x2 - x1) / 2 - 0.077)
        kiste('chrom', a, 0.873, KZ1 + 0.06, a + s * 0.024, 0.896, ze + 0.02, r=0.005)
    rohr('chrom', [(xm - 0.322, 0.874, KZ1 + 0.085), (xm + 0.322, 0.874, KZ1 + 0.085)], 0.013, seg=8)
    kiste('chrom', xm - 0.322, 0.873, ze + 0.006, xm + 0.322, 0.885, ze + 0.028, r=0.004)
    # Trennstäbe auf dem Band
    for d, m in ((0.5, 'm_rot'), (1.1, 'm_gruen')):
        rohr(m, [(xm - 0.295, 0.906, KZ1 + d), (xm + 0.295, 0.906, KZ1 + d)], 0.02, seg=3)
        for s in (-1, 1):
            kiste('chrom', xm + s * 0.29, 0.89, KZ1 + d - 0.02, xm + s * 0.303, 0.924, KZ1 + d + 0.02, r=0.004)
    # Scanner: dunkle Glasplatte (Oberkante 0,886) im Stahlrahmen
    kiste('dunkel', xm - 0.3, 0.873, ZS - 0.21, xm + 0.3, 0.886, ZS + 0.21, r=0)
    for a, b, c, d in ((-0.33, -0.3, -0.24, 0.24), (0.3, 0.33, -0.24, 0.24), (-0.301, 0.301, -0.24, -0.21), (-0.301, 0.301, 0.21, 0.24)):
        kiste('chrom', xm + a, 0.872, ZS + c, xm + b, 0.889, ZS + d, r=0.004)
    # Packmulde mit hochstehendem Rand
    za, zb = ZS + 0.27, KZ2 - 0.02
    kiste('chrom', xm - 0.35, 0.873, za, xm + 0.35, 0.882, zb, r=0)
    for s in (-1, 1):
        kiste('m_stahl', xm + s * 0.348, 0.872, za, xm + s * 0.372, 0.91, zb, r=0.008)
    kiste('m_stahl', xm - 0.372, 0.872, zb - 0.002, xm + 0.372, 0.912, zb + 0.022, r=0.008)
    bildschirm(x2)
    terminal(x1)
    # Nummernleuchte: Stange mit Manschetten (Leuchtkasten y 2,12 … 2,36 zeichnet die App)
    x, z = x2 - 0.08, KZ1 + 0.12
    rohr('chrom', [(x, 0.875, z), (x, 2.11, z)], 0.02, seg=10)
    dreh('messing', [(0.05, 0), (0.05, 0.012), (0.026, 0.04)], x, 0.874, z, 12)
    dreh('messing', [(0.024, 0), (0.05, 0.028), (0.05, 0.04)], x, 2.08, z, 12)
    kiste('messing', x - 0.128, 2.36, z - 0.036, x + 0.128, 2.378, z + 0.036, r=0.006)
    # Kleinkramregal an der Kundenseite: drei Böden (Oberkante 0,375 / 0,575 / 0,755)
    a, b = KZ1 + 0.25, KZ1 + 0.25 + BAND_LANG - 0.3
    for y in (0.36, 0.56, 0.74):
        kiste('weiss', x1 - 0.14, y, a, x1 + 0.006, y + 0.015, b, r=0)
        rohr('messing', [(x1 - 0.141, y + 0.022, a), (x1 - 0.141, y + 0.022, b)], 0.006, seg=6)
    for z in (a - 0.012, b + 0.012):
        kiste('m_gruen_d', x1 - 0.146, 0.1, z - 0.01, x1 + 0.006, 0.79, z + 0.01, r=0.005)


def bildschirm(x2):
    """Monitor auf Säule; das Anzeigebild der App liegt bei x2 − 0,081 (Westseite, y 1,35 … 1,51)."""
    z = ZS + 0.5
    kiste('dunkel', x2 - 0.11, 0.875, z - 0.07, x2 - 0.02, 0.89, z + 0.07, r=0.005)
    rohr('dunkel', [(x2 - 0.052, 0.88, z), (x2 - 0.052, 1.36, z)], 0.022, seg=10)
    kiste('dunkel', x2 - 0.072, 1.31, z - 0.18, x2 - 0.03, 1.55, z + 0.18, r=0.012, seg=2)
    kiste('m_gruen_d', x2 - 0.031, 1.335, z - 0.155, x2 - 0.026, 1.525, z + 0.155, r=0)       # Schirm zum Kassierer
    # Kassenschublade an der Seite des Kassierers
    kiste('m_stahl', x2 - 0.01, 0.68, z - 0.24, x2 + 0.008, 0.8, z + 0.2, r=0.005)
    kiste('chrom', x2 + 0.006, 0.73, z - 0.09, x2 + 0.018, 0.748, z + 0.05, r=0.004)


def terminal(x1):
    """Kartenterminal auf einem Arm an der Kundenseite (x1 + 0,08, z = Scanner + 0,42)."""
    x, z = x1 + 0.08, ZS + 0.42
    rohr('dunkel', [(x, 0.875, z), (x, 1.095, z)], 0.016, seg=8)
    with gruppe((x, 1.105, z), math.degrees(0.5), 'z'):
        kiste('dunkel', x - 0.05, 1.088, z - 0.08, x + 0.05, 1.12, z + 0.08, r=0.01, seg=2)
        kiste('m_gruen', x + 0.006, 1.119, z - 0.06, x + 0.042, 1.123, z + 0.06, r=0)         # Anzeige
        for i in range(3):
            for j in range(3):
                m = ('m_rot', 'messing', 'm_gruen')[j] if i == 0 else 'weiss'
                u, v = x - 0.042 + i * 0.015, z - 0.045 + j * 0.033
                kiste(m, u, 1.119, v, u + 0.011, 1.125, v + 0.024, r=0)


def trennwand():
    x, z1, z2 = 8.62, 2.4, 5.0
    kiste('m_holz_d', x - 0.02, 0.06, z1 + 0.02, x + 0.02, 1.11, z2 - 0.02, r=0)
    for z in (z1 + 0.025, (z1 + z2) / 2, z2 - 0.025):
        kiste('m_holz_d', x - 0.03, 0, z - 0.025, x + 0.03, 1.13, z + 0.025, r=0.006)
        kugel('messing', 0.032, x, 1.17, z, seg=10, ringe=6)
    for s in (-1, 1):
        for a, b in ((z1 + 0.11, 3.62), (3.78, z2 - 0.11)):
            kiste('m_gruen', x + s * 0.017, 0.2, a, x + s * 0.027, 0.96, b, r=0.004)
            rahmen_x('messing', x + s * 0.025, s, a + 0.035, 0.235, b - 0.035, 0.925, breit=0.012, tief=0.007)
    rohr('messing', [(x, 1.14, z1), (x, 1.14, z2)], 0.022, seg=10)


def stuhl():
    """Drehstuhl bei (8,05 / 3,75), Sitzhöhe 0,55, Lehne im Osten."""
    x, z = 8.05, 3.75
    for i in range(5):
        a = i * 1.2566 + 0.3
        ex, ez = x + 0.27 * math.sin(a), z + 0.27 * math.cos(a)
        rohr('chrom', [(x, 0.1, z), (ex, 0.062, ez)], 0.018, seg=6)
        kugel('dunkel', 0.03, ex, 0.031, ez, seg=8, ringe=6)
    zylinder('chrom', 0.045, 0.1, x, 0.07, z, 12)
    zylinder('chrom', 0.025, 0.32, x, 0.16, z, 10)
    rohr('chrom', [(x + 0.2 * math.sin(i * math.pi / 8), 0.24, z + 0.2 * math.cos(i * math.pi / 8)) for i in range(17)], 0.012, seg=6)   # Fußring
    for s in (-1, 1):
        rohr('chrom', [(x, 0.24, z), (x, 0.24, z + s * 0.2)], 0.009, seg=5)
    kiste('dunkel', x - 0.14, 0.46, z - 0.14, x + 0.14, 0.49, z + 0.14, r=0.01)
    polster('m_leder', x - 0.22, 0.485, z - 0.22, x + 0.22, 0.55, z + 0.22, r=0.03, wulst=0.008, fein=2)
    rohr('chrom', [(x + 0.12, 0.475, z), (x + 0.265, 0.475, z), (x + 0.265, 0.72, z)], 0.016, seg=8, rund=0.06)
    polster('m_leder', x + 0.19, 0.64, z - 0.2, x + 0.25, 1.04, z + 0.2, r=0.028, wulst=0.01, fein=2, ohne=())


# ================================================================== Tüten, Körbe, Wagen
def tueten():
    """Ständer bei (7,1 / 5,62) mit sieben Tüten (Klickfläche 6,86 … 7,30 · 0,42 … 0,94 · 5,46 … 5,88)."""
    x, z = 7.1, 5.62
    dreh('dunkel', [(0.13, 0), (0.13, 0.018), (0.04, 0.035)], x, 0, z, 16)
    rohr('chrom', [(x, 0.02, z), (x, 0.905, z)], 0.02, seg=10)
    rohr('chrom', [(x - 0.14, 0.91, z), (x + 0.14, 0.91, z)], 0.012, seg=8)
    kugel('messing', 0.028, x, 0.92, z, seg=10, ringe=6)
    with gruppe((x - 0.066, 0.66, z + 0.066), -90 + math.degrees(0.25), 'y'):
        # im gedrehten Rahmen: Breite entlang x, Vorderseite +z (zeigt danach nach Westen)
        cx, cz = x - 0.066, z + 0.066
        for i in range(7):
            w = cz - 0.05 + i * 0.016
            kiste('weiss', cx - 0.168, 0.452, w, cx + 0.168, 0.862 - 0.002 * i, w + 0.006, r=0)
        vorn, hinten = cz - 0.05 + 6 * 0.016 + 0.0075, cz - 0.05 - 0.0015
        bild('tuete', (cx - 0.163, 0.475, vorn), (cx + 0.163, 0.475, vorn), (cx + 0.163, 0.801, vorn), (cx - 0.163, 0.801, vorn))
        bild('tuete', (cx + 0.163, 0.475, hinten), (cx - 0.163, 0.475, hinten), (cx - 0.163, 0.801, hinten), (cx + 0.163, 0.801, hinten))
        for w in (vorn + 0.002, hinten - 0.002):
            rohr('m_gruen', [(cx - 0.075, 0.82, w), (cx - 0.062, 0.895, w), (cx + 0.062, 0.895, w), (cx + 0.075, 0.82, w)], 0.007, seg=5, rund=0.04)
    rohr('chrom', [(x, 0.87, z), (x - 0.09, 0.87, z + 0.085)], 0.007, seg=6)


def korbsockel(x, z, n):
    """Sockel unter einem Korbstapel, Oberkante 0,1."""
    kiste('dunkel', x - 0.17, 0, z - 0.24, x + 0.17, 0.04, z + 0.24, r=0)
    kiste('m_gruen_d', x - 0.18, 0.03, z - 0.25, x + 0.18, 0.098, z + 0.25, r=0.008)
    kiste('messing', x - 0.186, 0.072, z - 0.256, x + 0.186, 0.086, z + 0.256, r=0.003)
    proxy(x - 0.11, 0.12, z - 0.16, x + 0.11, 0.2 + (n - 1) * 0.075, z + 0.16)


def wagenbuegel():
    """Zwei niedrige Führungsbügel für die Wagenreihe am Eingang (x 0,76 … 3,46)."""
    for z in (6.992, 7.648):
        rohr('chrom', [(0.78, 0.01, z), (0.78, 0.34, z), (3.45, 0.34, z), (3.45, 0.01, z)], 0.018, seg=8, rund=0.09)
        for x in (1.67, 2.56):
            rohr('chrom', [(x, 0.01, z), (x, 0.34, z)], 0.014, seg=6)
        for x in (0.78, 1.67, 2.56, 3.45):
            zylinder('messing', 0.034, 0.016, x, 0, z, 10)


def bau():
    korpus(); auslage(); vitrine(); preisschilder(); ablage_und_waage(); podest()
    rueckwand(); geraete()
    kasse(6.7, 7.5); kasse(8.9, 9.7); trennwand(); stuhl(); tueten()
    korbsockel(5.45, 2.2, 7); korbsockel(-0.3, 7.45, 8); wagenbuegel()
