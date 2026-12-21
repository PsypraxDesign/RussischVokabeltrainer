"""Wagen 8 – плацка́рт (offener Liegewagen): Toilettenblock im Westen, drei offene Buchten mit je vier Liegen und zwei
Seitenplätzen, zwei Vorräume mit Außentüren, Übergang nach Osten zum Kupé (Wagen 7).

Die Maße folgen wagen8() in module/poezd/raum3d_klassen.js: Jedes Ding steht in seiner Klickfläche (± 2 cm).
Schilder und Platznummern zeichnet die App – ihre Stellen bleiben glatt (Liegenfronten bei z = 1,9, Seitenplätze z = 2,88 / 3,0).
"""
import math

from werkstatt import *  # noqa: F403
from werkstatt import H, Z2

X1, X2 = -26.0, -14.0                                                   # Innenraum in x
UNTEN, OBEN, BREIT = 0.5, 1.55, 0.65
GM = 2.39                                                               # Mitte des Gangs
UZ1, UZ2, UH = 1.2, 2.2, 2.1                                            # Durchgang in den Stirnwänden
FRONT = 1.9                                                             # Vorderkante der Liegen am Gang
SE = 2.88                                                               # Vorderkante der Seitenplätze
DICK = 0.1                                                              # Wanddicke der Außenwände


def XB(n):                                                              # Ostwand der Bucht n (1 = ganz im Osten)
    return -15.2 - 2.2 * (n - 1)


def XC(n):                                                              # Fenstermitte
    return XB(n) - 1.1


AUGEN = [(-24.7, 1.95, -14.0, 2.8), (-24.7, 2.8, -22.0, 3.15), (-15.1, 0.25, -14.1, 3.15), (-25.9, 0.25, -24.85, 3.15),
         (-29, 1.7, -26, 1.7), (-14, 1.7, -11, 1.7)]
AUGEN += [(XB(n) - 2.2, 1.9, XB(n), 1.9) for n in (1, 2, 3)]            # die offenen Buchten vorn


def bau():
    material('kunstleder', '#96473a', 'leder', 0.3, glanz=0.45, rau=0.4)
    material('polster_rand', '#24406a', 'gewebe', 0.16)
    material('gardine', '#fff8e8', 'gewebe', 0.14, doppel=True, laengs=False)
    material('laeufer', '#ffffff', 'teppich_grau', 1.0)
    material('decke_blau', '#6f7f96', 'gewebe', 0.14)
    material('streifen', '#c9b27a', 'gewebe', 0.14)
    material('jacke', '#465f41', 'gewebe', 0.12)
    material('tisch', '#e4d6ba', 'korn', 0.5, glanz=0.6, rau=0.35)
    material('wc_tuer', '#d3d8dc', 'korn', 0.5, glanz=0.5, rau=0.4)
    sonne()
    huelle()
    toilettenblock()
    for n in (1, 2, 3):
        bucht(n)
    leiter(-21.8)
    vorraeume()
    kleinkram()
    schlafender()
    uebergang(-13.9, -13.1)


# ------------------------------------------------------------------ Hülle
def huelle():
    flaeche('lino', X1 - DICK, 0, X2 + DICK, Z2, 0)
    laeufer('laeufer', -24.5, 2.0, -15.4, 2.78)
    kiste('decke', X1 - DICK, H, -DICK, X2 + DICK, H + 0.06, Z2 + DICK, r=0)
    for x in range(-24, -14, 2):                                        # Stöße der Deckenplatten
        kiste('kunststoff', x - 0.015, H - 0.006, 0, x + 0.015, H + 0.008, Z2, r=0.003)
    for z1, z2 in ((0, 0.035), (Z2 - 0.035, Z2)):                       # Hohlkehle an den Außenwänden
        kiste('kunststoff', X1, H - 0.035, z1, X2, H + 0.01, z2, r=0.014, seg=2)

    nord = [(XC(n) - 0.35, XC(n) + 0.35) for n in (1, 2, 3)]
    sued = nord + [(-23.75, -22.85)]
    wand_x(-DICK, 0, X1 - DICK, X2 + DICK, [(a, b, 0.9, 1.8) for a, b in nord], innen=1)
    wand_x(Z2, Z2 + DICK, X1 - DICK, X2 + DICK, [(a, b, 0.9, 1.8) for a, b in sued], innen=-1)
    for a, b in nord:
        fenster('N', a, b, 0.9, 1.8)
        gardinen('N', a, b)
    for a, b in sued:
        fenster('S', a, b, 0.9, 1.8)
        gardinen('S', a, b)
    # Stirnwände mit Durchgang und Einfassung
    wand_z(X1 - DICK, X1, 0, Z2, [(UZ1, UZ2, 0, UH)], innen=1)
    wand_z(X2, X2 + DICK, 0, Z2, [(UZ1, UZ2, 0, UH)], innen=-1)
    for xa, xb in ((X1 - 0.098, X1 + 0.02), (X2 - 0.02, X2 + 0.098)):
        for z in (UZ1, UZ2):
            kiste('alu', xa, 0, z - 0.025, xb, UH, z + 0.025, r=0.008)
        kiste('alu', xa, UH - 0.02, UZ1 - 0.02, xb, UH + 0.025, UZ2 + 0.02, r=0.008)

    lampen = [(-16.3, 0.95, 0.6, 8), (-18.5, 0.95, 0.6, 8), (-20.7, 0.95, 0.6, 8), (-14.6, 1.7, 0.5, 12), (-25.4, 1.7, 0.5, 12),
              (-15.9, GM, 0.8, 9), (-18.0, GM, 0.8, 9), (-20.2, GM, 0.8, 9), (-22.8, GM, 0.8, 9), (-24.1, 3.1, 0.6, 9)]
    for x, z, l, w in lampen:
        lampe(x, z, l, 0.16, watt=w)


def gardinen(seite, a, b):
    """Zwei helle Gardinen an einer Stange, links und rechts vom Fenster (Klickfläche z 0,04 … 0,09 bzw. 3,31 … 3,36)."""
    z = 0.065 if seite == 'N' else 3.335
    rohr('alu', [(a - 0.14, 1.935, z), (b + 0.14, 1.935, z)], 0.008)
    for x in (a - 0.14, b + 0.14):
        kugel('alu', 0.014, x, 1.935, z, seg=8, ringe=5)
    vorhang('gardine', a - 0.12, a + 0.12, 0.96, 1.92, z, tiefe=0.04, falten=2, gerafft=0.15, zu=-1)
    vorhang('gardine', b - 0.12, b + 0.12, 0.96, 1.92, z, tiefe=0.04, falten=2, gerafft=0.15, zu=1)


# ------------------------------------------------------------------ Toilettenblock
def toilettenblock():
    xa, xb = -24.8, -21.78
    wand_z(xa, xa + 0.08, 0.003, 1.9, innen=-1)                         # Westseite (trägt das Schild «плацка́рт»)
    wand_z(xb - 0.08, xb, 0.003, 1.9, innen=1)                          # Ostseite (Bucht III)
    wand_x(1.82, 1.9, xa + 0.08, xb - 0.08, innen=1)                    # Gangseite mit den Türen
    for x in (-24.1, -22.5):
        tuer_wc(x)
    # Haken zwischen den Türen mit Jacke
    hx = -23.3
    kiste('alu', hx - 0.03, 1.73, 1.9, hx + 0.03, 1.78, 1.906, r=0.003)
    rohr('alu', [(hx, 1.745, 1.906), (hx, 1.745, 1.945), (hx, 1.775, 1.955)], 0.006, rund=0.02)
    polster('jacke', hx - 0.17, 1.0, 1.945, hx + 0.17, 1.68, 2.04, r=0.05, wulst=0.01, rippen=3, tief=0.012)
    for s in (-1, 1):
        o = polster('jacke', hx + s * 0.205 - 0.04, 1.02, 1.955, hx + s * 0.205 + 0.04, 1.62, 2.03, r=0.035, wulst=0.004)
        drehe(o, (hx + s * 0.18, 1.62, 1.99), 'z', s * 3)
    polster('jacke', hx - 0.1, 1.66, 1.94, hx + 0.1, 1.72, 2.03, r=0.025, wulst=0.003)


def tuer_wc(w):
    zf = 1.94
    kiste('wc_tuer', w - 0.35, 0.01, 1.9, w + 0.35, 2.0, zf, r=0.006)
    for x1, x2, y1, y2 in ((w - 0.4, w - 0.35, 0, 2.04), (w + 0.35, w + 0.4, 0, 2.04), (w - 0.35, w + 0.35, 2.0, 2.04)):
        kiste('alu', x1, y1, 1.894, x2, y2, 1.955, r=0.006)
    kiste('kunststoff_grau', w - 0.2, 0.12, zf - 0.003, w + 0.2, 0.32, zf + 0.004, r=0.003)   # Lüftungsgitter
    for i in range(6):
        kiste('dunkel', w - 0.17, 0.14 + i * 0.028, zf - 0.0005, w + 0.17, 0.152 + i * 0.028, zf + 0.0075, r=0)
    kiste('alu', w + 0.22, 0.93, zf - 0.002, w + 0.28, 1.02, zf + 0.012, r=0.004)
    rohr('alu', [(w + 0.25, 0.975, zf + 0.008), (w + 0.25, 0.975, 1.972), (w + 0.2, 0.975, 1.972)], 0.008, rund=0.015)


# ------------------------------------------------------------------ Buchten
def bucht(n):
    xb, xc = XB(n), XC(n)
    xa = xb - 2.2
    trennwand(xb)
    fenstertisch(xc)
    for x1, x2, ost in ((xb - 0.69, xb - 0.04, True), (xa + 0.04, xa + 0.69, False)):
        liege(x1, x2, False, ost)
        liege(x1, x2, True, ost)
    leiter(xb)
    seitenplaetze(xa, xb, xc)
    gepaeckablage(xa, xb)


def trennwand(xb):
    wand_z(xb - 0.02, xb + 0.02, 0.0, FRONT, innen=0)
    kiste('wand', xb - 0.02, 2.06, FRONT + 0.003, xb + 0.02, H, 2.8, r=0)                       # Konsole über dem Gang
    kiste('alu', xb - 0.03, 2.05, FRONT + 0.006, xb + 0.03, 2.07, 2.797, r=0.004)


def liege(x1, x2, oben, ost):
    """Eine Liege quer zum Wagen, 0,65 breit, von der Fensterwand (z 0,12) bis zur Front am Gang (z 1,9)."""
    xw = x2 + 0.02 if ost else x1 - 0.02                                # Fläche der Trennwand
    s = -1 if ost else 1                                                # von der Wand zur Mitte
    pad_aus = ('-y', '+x') if ost else ('-y', '-x')
    if not oben:
        kiste('holz', x1 + 0.005, 0.06, 0.12, x2 - 0.005, 0.395, FRONT - 0.02, r=0.008)
        kiste('dunkel', x1 + 0.03, 0, 0.12, x2 - 0.03, 0.07, FRONT - 0.05, r=0)                    # zurückgesetzter Sockel
        kiste('holz', x1, 0.06, FRONT - 0.02, x2, 0.497, FRONT, r=0.006)                           # Front (trägt die Nummer, glatt)
        polster('kunstleder', x1 + 0.01, UNTEN - 0.1, 0.12, x2 - 0.01, UNTEN, FRONT - 0.02, r=0.03, wulst=0.004, rippen=4, achse='z', tief=0.008, fein=1)
        # gepolsterte Rücklehne an der Trennwand
        polster('kunstleder', min(xw, xw + s * 0.016), 0.52, 0.14, max(xw, xw + s * 0.016), 0.88, FRONT - 0.04, r=0.007, wulst=0.002, rippen=5, achse='z', tief=0.003, fein=1, ohne=pad_aus)
    else:
        kiste('holz', x1 + 0.006, OBEN - 0.14, 0.12, x2 - 0.006, OBEN - 0.105, FRONT - 0.02, r=0.004)
        polster('kunstleder', x1 + 0.01, OBEN - 0.1, 0.12, x2 - 0.01, OBEN, FRONT - 0.02, r=0.03, wulst=0.004, rippen=4, achse='z', tief=0.008, fein=1)
        kiste('holz', x1, OBEN - 0.14, FRONT - 0.02, x2, OBEN - 0.003, FRONT, r=0.006)             # Front (trägt die Nummer, glatt)
        for z in (0.3, 1.68):                                           # Streben von der Trennwand unter die Liege
            rohr('alu', [(xw + s * 0.004, 1.13, z), (xw + s * 0.2, OBEN - 0.14, z)], 0.011, seg=8)


def fenstertisch(xc):
    kiste('tisch', xc - 0.39, 0.70, 0.005, xc + 0.39, 0.73, 0.494, r=0.01, seg=2)
    kiste('alu', xc - 0.39, 0.70, 0.494, xc + 0.39, 0.73, 0.5, r=0.003)
    kiste('alu', xc - 0.2, 0.688, 0.05, xc + 0.2, 0.70, 0.4, r=0.003)
    rohr('alu', [(xc, 0.0, 0.48), (xc, 0.70, 0.48)], 0.02, seg=12)
    dreh('alu', [(0.05, 0), (0.05, 0.006), (0.035, 0.014), (0.022, 0.02)], xc, 0, 0.48, 18)
    # Steckdose an der Fensterwand
    sx = xc + 0.29
    kiste('kunststoff', sx - 0.04, 0.4, 0.0, sx + 0.04, 0.48, 0.016, r=0.006)
    for o in (dreh('dunkel', [(0.026, 0), (0.026, 0.003)], sx, 0.44, 0.016, 16), dreh('weiss', [(0.02, 0.0005), (0.02, 0.0035)], sx, 0.44, 0.016, 16)):
        drehe(o, (sx, 0.44, 0.016), 'x', 90)


def leiter(x):
    """Trittleiter am Gangende der Trennwand: zwei Holme, hängt oben an der oberen, unten an der unteren Liege."""
    for s in (-1, 1):
        xr = x + s * 0.125
        rohr('alu', [(xr, 0.5, FRONT + 0.003), (xr, 0.56, 1.935), (xr, 1.46, 1.935), (xr, 1.52, FRONT + 0.003)], 0.014, seg=8, rund=0.04)
    for y in (0.72, 0.94, 1.16, 1.38):
        kiste('alu', x - 0.125, y, 1.915, x + 0.125, y + 0.02, 1.955, r=0.005)


def seitenplaetze(xa, xb, xc):
    """Südwand: unten zwei Sitze mit Klapptisch dazwischen, oben eine durchgehende Liege mit Haltestreben."""
    for x1, x2 in ((xa + 0.03, xc - 0.3), (xc + 0.3, xb - 0.03)):
        kiste('holz', x1 + 0.005, 0.06, SE + 0.02, x2 - 0.005, 0.355, 3.395, r=0.008)
        kiste('dunkel', x1 + 0.03, 0, SE + 0.05, x2 - 0.03, 0.07, 3.38, r=0)
        kiste('holz', x1, 0.06, SE, x2, 0.447, SE + 0.02, r=0.006)
        polster('kunstleder', x1 + 0.01, 0.36, SE + 0.02, x2 - 0.01, 0.45, 3.395, r=0.03, wulst=0.004, rippen=3, achse='x', tief=0.008, fein=1)
    # Klapptisch an der Südwand mit Stützplatte (trägt die Platznummer, glatt bei z = 3,0)
    kiste('tisch', xc - 0.28, 0.69, 3.006, xc + 0.28, 0.72, 3.395, r=0.01, seg=2)
    kiste('alu', xc - 0.28, 0.69, 3.0, xc + 0.28, 0.72, 3.006, r=0.003)
    kiste('holz', xc - 0.15, 0.2, 3.0, xc + 0.15, 0.69, 3.04, r=0.004)
    # obere Liege (Vorderkante z 2,88 trägt die Nummer, glatt)
    x1, x2 = xa + 0.03, xb - 0.03
    kiste('holz', x1 + 0.006, 1.41, SE + 0.02, x2 - 0.006, 1.445, 3.3, r=0.004)
    polster('kunstleder', x1 + 0.01, 1.45, SE + 0.02, x2 - 0.01, 1.55, 3.3, r=0.03, wulst=0.004, rippen=6, achse='x', tief=0.008, fein=1)
    kiste('holz', x1, 1.41, SE, x2, 1.547, SE + 0.02, r=0.006)
    for x in (x1 + 0.1, x2 - 0.1):
        rohr('alu', [(x, 1.42, 2.95), (x, 1.0, 3.37)], 0.011, seg=8)
        kiste('alu', x - 0.035, 0.96, 3.385, x + 0.035, 1.04, 3.4, r=0.004)


def gepaeckablage(xa, xb):
    kiste('holz', xa + 0.02, 2.06, 1.92, xb - 0.02, 2.1, 2.78, r=0.006)
    kiste('holz', xa + 0.02, 2.1, 2.76, xb - 0.02, 2.2, 2.8, r=0.006, seg=2)
    if abs(xa + 2.2 - XB(3)) < 0.01:                                    # Bucht III: freies Ende zum Toilettenblock
        kiste('holz', xa + 0.005, 1.99, 1.92, xa + 0.02, 2.1, 2.78, r=0.004)


# ------------------------------------------------------------------ Vorräume
def vorraeume():
    for x in (-14.6, -25.4):
        for seite in ('N', 'S'):
            aussentuer(x, seite)
            z = 0.03 if seite == 'N' else Z2 - 0.03
            s = 1 if seite == 'N' else -1
            px = x + 0.565                                              # Haltestange neben der Tür
            rohr('alu', [(px, 0.3, z), (px, 1.5, z)], 0.015, seg=10)
            for y in (0.36, 1.44):
                rohr('alu', [(px, y, z), (px, y, z - s * 0.03)], 0.008)
    # Feuerlöscher und Mülleimer im freien Stück südlich vom Block
    feuerloescher(-22.4, 3.34, 0.75, ry=90)
    kiste('stahl', -22.43, 0.8, 3.37, -22.37, 1.21, 3.4, r=0.004)
    for y in (0.93, 1.03):
        dreh('stahl', [(0.0715, y - 0.75), (0.0745, y - 0.75), (0.0745, y - 0.73), (0.0715, y - 0.73)], -22.4, 0.75, 3.34, 18)
    muelleimer(-22.95, 3.1, r=0.17, h=0.46)


# ------------------------------------------------------------------ Kleinkram
def koffer_flach(x, y, z, b, h, t):
    """Koffer auf der Seite liegend: Schale mit Rillen, zwei Gurte, Griff und Schloss an der Gangseite (z+)."""
    polster('koffer', x - b / 2, y, z - t / 2, x + b / 2, y + h - 0.012, z + t / 2, r=0.04, wulst=0.004, rippen=5, achse='z', tief=0.006)
    for dz in (-0.17, 0.17):
        kiste('dunkel', x - b / 2 - 0.008, y + 0.004, z + dz - 0.018, x + b / 2 + 0.008, y + h - 0.004, z + dz + 0.018, r=0.004)
    kiste('alu', x - 0.05, y + h * 0.35, z + t / 2 - 0.003, x + 0.05, y + h * 0.35 + 0.05, z + t / 2 + 0.01, r=0.004)
    rohr('dunkel', [(x - 0.09, y + h * 0.7, z + t / 2 - 0.003), (x - 0.09, y + h * 0.7, z + t / 2 + 0.018), (x + 0.09, y + h * 0.7, z + t / 2 + 0.018), (x + 0.09, y + h * 0.7, z + t / 2 - 0.003)], 0.008, seg=6, rund=0.015)


def kleinkram():
    # Bucht I: Koffer auf Platz 1; Zeitung auf dem Tisch
    koffer_flach(-15.565, UNTEN, 1.0, 0.47, 0.22, 0.7)
    zeitung(-16.35, 0.73, 0.25, b=0.3, t=0.2)
    # Bucht II: Flasche, Glas; sitzender Mann mit Buch auf Platz 5; Tasche auf der Ablage; Frau am Seitenplatz 51
    flasche(-18.7, 0.73, 0.15, 'glas_gruen', r=0.043, h=0.22)
    wasserglas(-18.3, 0.73, 0.15, r=0.04, h=0.1)
    person(-17.765, 1.45, 0, sitz=0.5)
    buch(-17.765, 0.68, 1.815, b=0.21, t=0.17, d=0.04)
    tasche(-18.5, 2.1, 2.3, b=0.5, h=0.27, t=0.3, mat='tasche_gruen')
    person(-19.2, 3.12, math.pi, sitz=0.45)
    # Bucht III: Teller; Rucksack auf der Ablage
    teller(-20.7, 0.73, 0.25, r=0.1)
    rucksack(-20.7, 2.1, 2.3, b=0.32, h=0.42, t=0.16)
    # Koffer vor dem Block (stehend, auf den Rollen)
    koffer(-24.35, 0.0, 3.1, b=0.46, h=0.66, t=0.26)
    # Matratzenrollen am Fußende der oberen Plätze 2, 4, 6, 10
    for n, ost in ((1, True), (1, False), (2, True), (3, True)):
        xb = XB(n)
        xm = xb - 0.365 if ost else xb - 2.2 + 0.365
        rolle('matratze', 0.1, 0.62, xm, OBEN + 0.1, 1.72)
        for dx in (-0.16, 0.16):
            rohr('polster_rand', [(xm + dx - 0.012, OBEN + 0.1, 1.72), (xm + dx + 0.012, OBEN + 0.1, 1.72)], 0.1025, seg=20)


def schlafender():
    """Platz 12 (obere Liege, Westseite Bucht III, x −21,435): Laken, Kissen und Decke; den Kopf zeichnet die App."""
    xm, y = -21.435, OBEN
    polster('waesche', xm - 0.3, y - 0.001, 0.14, xm + 0.3, y + 0.022, FRONT - 0.04, r=0.01, wulst=0.002, fein=2)            # Laken
    polster('waesche', xm - 0.225, y + 0.02, 0.25, xm + 0.225, y + 0.12, 0.59, r=0.045, wulst=0.026, fein=5)               # Kissen
    polster('decke_blau', xm - 0.29, y + 0.02, 0.72, xm + 0.29, y + 0.17, 1.93, r=0.07, wulst=0.012, fein=4)               # Decke
    polster('decke_blau', xm - 0.2, y + 0.1, 0.85, xm + 0.2, y + 0.23, 1.5, r=0.075, wulst=0.02, fein=4)                   # Körper unter der Decke
    polster('decke_blau', xm - 0.17, y + 0.1, 1.45, xm + 0.17, y + 0.2, 1.9, r=0.06, wulst=0.015, fein=3)                  # Beine
    polster('waesche', xm - 0.26, y + 0.12, 0.66, xm + 0.26, y + 0.19, 0.8, r=0.03, wulst=0.01, fein=3)                    # umgeschlagener Rand
    for z in (1.15, 1.6):
        kiste('streifen', xm - 0.29, y + 0.07, z - 0.02, xm + 0.29, y + 0.2, z + 0.02, r=0.008)
