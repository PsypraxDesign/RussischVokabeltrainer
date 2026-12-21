"""Wagen 7 – Купе́: vier Abteile, Schaffnerabteil mit Titan, Toilette, zwei Vorräume, Übergang zum Speisewagen.

Muster für die anderen Wagen. Die Maße müssen zu den Klickflächen in module/poezd/raum3d.js passen: Jedes Ding steht in
seinem Quader (k.zone / k.hotspot), nichts ragt weiter als etwa 2 cm heraus, und es gibt kein Ding ohne Klickfläche.
"""
import math

from werkstatt import *  # noqa: F403
from werkstatt import H, Z2

X1, X2 = -13.0, 3.0
TW = 0.08
KUPE = [(-3.6, -1.4), (-5.8, -3.6), (-8.0, -5.8), (-10.2, -8.0)]      # Abteil I … IV
ZA, ZE = 0.04, 1.94                                                    # Liegen von … bis (z)
UNTEN, OBEN, BREIT = 0.5, 1.55, 0.65
AUGEN = [(-12.8, 1.4, -12.0, 2.9), (-12.0, 2.5, 1.7, 3.1), (0.9, 1.0, 1.4, 2.6), (1.9, 0.7, 2.8, 2.9), (-16, 1.7, -13, 1.7), (3, 1.7, 7, 1.7)]   # wo man gehen und stehen kann
AUGEN += [(-11.2, 0.95, -10.75, 2.4)]                                  # im Toilettenraum
AUGEN += [(a + 0.8, 1.2, b - 0.8, 2.5) for a, b in KUPE]
SX = -0.4                                                              # Mitte des Schaffnerabteils


def bau():
    material('polster', '#37598a', 'gewebe', 0.16)
    material('polster_rand', '#24406a', 'gewebe', 0.16)
    material('gardine', '#b5573f', 'gewebe', 0.14, doppel=True, laengs=False)
    material('laeufer', '#ffffff', 'teppich_rot', 1.0)
    material('matt', '#dfe9ec', glanz=0.5, rau=0.6)                    # Milchglas der Türen
    material('netz', '#ffffff', 'netz', 0.16, laengs=False)
    material('decke_grau', '#73879a', 'gewebe', 0.14)
    material('streifen', '#c9b27a', 'gewebe', 0.14)
    material('jacke', '#465f41', 'gewebe', 0.12)
    material('tisch', '#e4d6ba', 'korn', 0.5, glanz=0.6, rau=0.35)
    material('wc_tuer', '#d3d8dc', 'korn', 0.5, glanz=0.5, rau=0.4)
    material('wc_wand', '#bcd0d6', 'korn', 0.5, glanz=0.5, rau=0.35)
    material('milchglas', '#e6f0f4', leuchtet=0.95)
    material('seife', '#e9a9b4', glanz=0.4, rau=0.4)
    sonne()
    huelle()
    for i in (0, 1, 2, 3):
        abteil(i)
    abteil_zwei()
    kleinkram()
    schaffner()
    vorraeume()
    uebergang(X2 + TW, 4.0 - TW)


# ------------------------------------------------------------------ Hülle
def huelle():
    flaeche('lino', X1 - TW, 0, X2 + TW, Z2, 0)
    laeufer('laeufer', -11.7, 2.55, 1.55, 3.15)
    kiste('decke', X1 - TW, H, -TW, X2 + TW, H + 0.06, Z2 + TW, r=0)
    for x in range(-12, 3, 2):                                          # Stöße der Deckenplatten
        kiste('kunststoff', x - 0.015, H - 0.006, 0, x + 0.015, H + 0.01, Z2, r=0.003)
    for z1, z2 in ((0, 0.035), (Z2 - 0.035, Z2)):                       # Hohlkehle an den Außenwänden
        kiste('kunststoff', X1, H - 0.035, z1, X2, H + 0.01, z2, r=0.014, seg=2)

    mitten = [(a + b) / 2 for a, b in KUPE]
    nord = [(c - 0.5, c + 0.5) for c in mitten] + [(-0.9, 0.1)]
    wand_x(-TW, 0, X1 - TW, X2 + TW, [(a, b, 0.95, 2.0) for a, b in nord], innen=1)
    for a, b in nord:
        fenster('N', a, b, 0.95, 2.0)
    sued = [(c - 0.6, c + 0.6) for c in mitten]
    wand_x(Z2, Z2 + TW, X1 - TW, X2 + TW, [(a, b, 1.0, 2.0) for a, b in sued], innen=-1)
    for a, b in sued:
        fenster('S', a, b, 1.0, 2.0)
    # Trennwand Abteile | Gang
    wand_x(2.2, 2.28, -11.76, 0.6, [(c - 0.7, c + 0.7, 0, H) for c in mitten] + [(SX - 0.5, SX + 0.5, 1.0, 2.05), (-11.38, -10.62, 0, 2.02)], innen=0)
    for x in (-10.2, -8.0, -5.8, -3.6, -1.4, 0.6):
        wand_z(x - TW / 2, x + TW / 2, 0, 2.2, innen=0)
    wand_z(-11.8, -11.72, 0, Z2, [(2.3, Z2, 0, 2.2)], innen=0)
    wand_z(1.62, 1.70, 0, Z2, [(0.75, Z2, 0, 2.2)], innen=0)
    for x in (X1 - TW, X2):
        wand_z(x, x + TW, 0, Z2, [(1.2, 2.2, 0, 2.1)], innen=1 if x < 0 else -1)
    # Einfassung der Durchgänge
    for xa, xb, z1, h in ((-11.82, -11.70, 2.3, 2.2), (1.60, 1.72, 0.75, 2.2)):
        kiste('alu', xa, 0, z1 - 0.015, xb, h, z1 + 0.02, r=0.006)
        kiste('alu', xa, h - 0.02, z1, xb, h + 0.015, Z2, r=0.006)
    for xa, xb in ((X1 - TW, X1 + 0.02), (X2 - 0.02, X2 + TW)):
        for z in (1.2, 2.2):
            kiste('alu', xa, 0, z - 0.025, xb, 2.1, z + 0.025, r=0.008)
        kiste('alu', xa, 2.08, 1.18, xb, 2.125, 2.22, r=0.008)

    for x in (-10.9, -8.7, -6.5, -4.3, -2.1, 0.2):
        lampe(x, 2.84, 0.6, 0.12, watt=7)
    for c in mitten:
        lampe(c, 1.0, 0.5, 0.14, watt=9)
    lampe(SX, 1.0, 0.5, 0.14, watt=10)
    lampe(1.1, 1.2, 0.5, 0.14, watt=8)
    lampe(2.4, 1.7, 0.6, 0.12, watt=12)
    lampe(-12.4, 1.7, 0.6, 0.12, watt=12)
    # Handlauf unter den Gangfenstern
    rohr('alu', [(-11.68, 0.88, Z2), (-11.68, 0.88, Z2 - 0.07), (1.53, 0.88, Z2 - 0.07), (1.53, 0.88, Z2)], 0.018, seg=10, rund=0.04)
    for i in range(8):
        x = -11.0 + i * 1.7
        rohr('alu', [(x, 0.88, Z2 - 0.07), (x, 0.88, Z2)], 0.011)


# ------------------------------------------------------------------ Abteile
def liege(x1, x2, oben, wand):
    """Eine Liege zwischen x1 und x2; wand = x der Abteilwand, an der sie hängt."""
    innen = x1 if wand > x2 - 0.1 else x2                               # freie Längskante zur Abteilmitte
    s = 1 if innen == x2 else -1                                        # Richtung von der Wand zur Mitte
    za = 0.13                                                           # hinter den Gardinen beginnen
    if not oben:
        kiste('holz', x1 + 0.01, 0.06, ZA, x2 - 0.01, UNTEN - 0.1, ZE, r=0.01)
        kiste('dunkel', x1 + 0.03, 0, ZA, x2 - 0.03, 0.07, ZE - 0.03, r=0)                    # zurückgesetzter Sockel
        for z in (0.65, 1.3):                                                                  # Fugen der drei Klappen
            kiste('dunkel', innen - s * 0.012, 0.09, z - 0.004, innen - s * 0.006, UNTEN - 0.13, z + 0.004, r=0)
        for z in (0.36, 0.98, 1.62):
            kiste('alu', innen - s * 0.012, 0.3, z - 0.05, innen + s * 0.004, 0.318, z + 0.05, r=0.004)
        polster('polster', x1, UNTEN - 0.11, za, x2, UNTEN, ZE, r=0.035, wulst=0.004, rippen=4, achse='z', tief=0.008, fein=1)
        # Rückenpolster an der Wand
        polster('polster', wand, 0.56, za + 0.02, wand + s * 0.07, 1.06, ZE - 0.02, r=0.03, wulst=0.012, rippen=4, achse='z', tief=0.012, fein=2, ohne=('-y', '-x' if s > 0 else '+x'))
    else:
        kiste('holz', x1 + 0.006, OBEN - 0.13, ZA + 0.066, x2 - 0.006, OBEN - 0.085, ZE, r=0.004)               # Platte
        polster('polster', x1 + 0.01, OBEN - 0.095, za, x2 - 0.01, OBEN, ZE - 0.005, r=0.035, wulst=0.003, rippen=4, achse='z', tief=0.008, fein=1)
        kiste('holz', innen - s * 0.028, OBEN - 0.16, ZA + 0.06, innen, OBEN - 0.035, ZE + 0.01, r=0.01, seg=2)   # Kante zur Mitte
        kiste('holz', min(wand, innen + s * 0.004), OBEN - 0.165, ZE + 0.002, max(wand, innen + s * 0.004), OBEN, ZE + 0.03, r=0.01, seg=2)   # Kopfbrett am Gang (trägt die Nummer)
        # Sicherungsbügel und Streben zur Wand
        rohr('alu', [(innen - s * 0.015, OBEN - 0.06, 0.55), (innen - s * 0.015, OBEN + 0.13, 0.6), (innen - s * 0.015, OBEN + 0.13, 1.0), (innen - s * 0.015, OBEN - 0.06, 1.05)], 0.009, rund=0.06)
        for z in (0.3, 1.72):
            rohr('alu', [(wand, OBEN - 0.42, z), (innen - s * 0.2, OBEN - 0.13, z)], 0.011)


def abteil(i):
    a, b = KUPE[i]
    c, voll = (a + b) / 2, i == 1
    wa, wb = a + TW / 2, b - TW / 2
    for oben in (False, True):
        liege(wa, wa + BREIT, oben, wa)
        liege(wb - BREIT, wb, oben, wb)
    for x, seite, oben in ((wa + BREIT / 2, 'w', False), (wa + BREIT / 2, 'w', True), (wb - BREIT / 2, 'o', False), (wb - BREIT / 2, 'o', True)):
        if voll and seite == 'w' and not oben:
            continue                                                    # Platz 7: dort sitzt der Mitreisende
        top = OBEN if oben else UNTEN
        rolle('matratze', 0.09, 0.6, x, top + 0.09, ZE - 0.14)
        for dx in (-0.16, 0.16):                                        # Bänder
            rohr('polster_rand', [(x + dx - 0.012, top + 0.09, ZE - 0.14), (x + dx + 0.012, top + 0.09, ZE - 0.14)], 0.0925, seg=20)
    # Fenstertisch
    kiste('tisch', c - 0.41, 0.72, 0, c + 0.41, 0.75, 0.45, r=0.012, seg=3)
    kiste('alu', c - 0.405, 0.727, 0.445, c + 0.405, 0.743, 0.453, r=0.003)
    rohr('alu', [(c, 0.0, 0.38), (c, 0.72, 0.38)], 0.022, seg=12)
    dreh('alu', [(0.085, 0), (0.085, 0.006), (0.06, 0.014), (0.024, 0.02)], c, 0, 0.38, 18)
    kiste('alu', c - 0.2, 0.7, 0.05, c + 0.2, 0.72, 0.4, r=0.003)
    # Gardinen an einer Stange
    rohr('alu', [(c - 0.68, 2.15, 0.1), (c + 0.68, 2.15, 0.1)], 0.009)
    for s in (-1, 1):
        kugel('alu', 0.015, c + s * 0.68, 2.15, 0.1, seg=10, ringe=6)
        kiste('alu', c + s * 0.6 - 0.008, 2.135, 0, c + s * 0.6 + 0.008, 2.165, 0.1, r=0.003)
        x1, x2 = sorted((c + s * 0.64, c + s * 0.4))
        vorhang('gardine', x1, x2, 0.86, 2.15, 0.1, tiefe=0.04, falten=5, gerafft=0.45, zu=s)
    # Gepäckablage über der Tür
    kiste('holz', c - 0.69, 2.0, 1.6, c + 0.69, 2.035, 2.18, r=0.006)
    kiste('holz', c - 0.7, 1.994, 2.17, c + 0.7, 2.1, 2.198, r=0.008, seg=2)
    rohr('alu', [(c - 0.69, 2.1, 1.615), (c + 0.69, 2.1, 1.615)], 0.009)
    for dx in (-0.6, 0, 0.6):
        rohr('alu', [(c + dx, 2.03, 1.615), (c + dx, 2.1, 1.615)], 0.007)
    # Türrahmen, Laufschiene, Schiebetür (offen zur Seite geschoben)
    for dx in (-0.7, 0.7):
        kiste('alu', c + dx - 0.022, 0, 2.185, c + dx + 0.022, H, 2.345, r=0.01, seg=2)
    kiste('alu', c - 0.7, 2.0, 2.285, c + 1.04, 2.05, 2.345, r=0.008)
    kiste('alu', c - 0.68, 0, 2.2, c + 0.68, 0.008, 2.3, r=0.003)        # Schwelle
    x1, x2 = c + 0.4, c + 1.02
    kiste('holz', x1, 0.01, 2.285, x2, 2.0, 2.32, r=0.006)
    if not voll:
        rahmen('alu', c + 0.53, 1.18, c + 0.89, 1.82, 2.332, 2.315, breit=0.022, rund=0.04)
        kiste('matt', c + 0.545, 1.195, 2.31, c + 0.875, 1.805, 2.324, r=0)
    kiste('holz', x1 + 0.09, 0.14, 2.31, x2 - 0.09, 0.82, 2.326, r=0.008)                      # Füllung
    kiste('alu', c + 0.43, 0.9, 2.315, c + 0.475, 1.1, 2.327, r=0.004)
    kiste('dunkel', c + 0.443, 0.95, 2.32, c + 0.462, 1.05, 2.3285, r=0.002)


def abteil_zwei():
    """Abteil II (Plätze 5–8): hier spielen Entdecken, Verstauen und die Mitreisenden."""
    a, b = KUPE[1]
    c, west, ost = (a + b) / 2, a + 0.04 + BREIT / 2, b - 0.04 - BREIT / 2
    person(west + 0.03, 0.52, math.pi / 2, sitz=0.5)
    person(ost - 0.02, 0.74, -math.pi / 2, sitz=0.5)
    # Bettwäsche: eingeschweißtes Paket, Lagen sichtbar, mit Banderole
    for j in range(4):
        polster('waesche', ost - 0.17, UNTEN + 0.032 * j, 1.15, ost + 0.17, UNTEN + 0.032 * j + 0.034, 1.61, r=0.012, wulst=0.002, fein=2)
    kiste('polster', ost - 0.173, UNTEN, 1.34, ost + 0.173, UNTEN + 0.133, 1.42, r=0.006)
    # Kissen, zusammengelegte Decke
    polster('waesche', west - 0.21, UNTEN, 0.95, west + 0.21, UNTEN + 0.1, 1.25, r=0.048, wulst=0.026, fein=6)
    for j in range(3):
        polster('decke_grau', west - 0.25, UNTEN + 0.031 * j, 1.5, west + 0.25, UNTEN + 0.031 * j + 0.034, 1.9, r=0.016, wulst=0.003, fein=3)
    for z in (1.58, 1.82):
        kiste('streifen', west - 0.252, UNTEN + 0.03, z - 0.02, west + 0.252, UNTEN + 0.101, z + 0.02, r=0.008)
    # Leiter zu Platz 6
    for x in (-4.38, -4.14):
        rohr('alu', [(x, 0, 2.03), (x, 1.6, 2.01)], 0.014, seg=10)
        zylinder('gummi', 0.018, 0.02, x, 0, 2.03, 10)
        rohr('alu', [(x, 1.585, 2.01), (x, 1.62, 1.995), (x, 1.6, 1.95)], 0.01, rund=0.015)
    for y in (0.45, 0.8, 1.15, 1.5):
        kiste('alu', -4.38, y, 2.005, -4.14, y + 0.018, 2.045, r=0.005)
    # Auf dem Tisch
    teeglas(c + 0.2, 0.75, 0.2, ry=-25)
    buch(c - 0.18, 0.75, 0.22, ry=0)
    # Steckdose
    kiste('kunststoff', c - 0.36, 0.785, 0, c - 0.24, 0.895, 0.016, r=0.006)
    dreh_x = [(0.034, 0), (0.034, 0.003)]
    for o in (dreh('dunkel', dreh_x, c - 0.3, 0.84, 0.016, 16), dreh('weiss', [(0.027, 0.0005), (0.027, 0.0035)], c - 0.3, 0.84, 0.016, 16)):
        drehe(o, (c - 0.3, 0.84, 0.016), 'x', 90)
    # Kleiderbügel und Hakenleiste an der Nordwand
    rohr('alu', [(-5.76, 1.68, 0.06), (-5.62, 1.76, 0.06), (-5.48, 1.68, 0.06)], 0.008, rund=0.05)
    rohr('alu', [(-5.76, 1.68, 0.06), (-5.48, 1.68, 0.06)], 0.007)
    rohr('alu', [(-5.62, 1.745, 0.06), (-5.62, 1.8, 0.06), (-5.62, 1.815, 0.035), (-5.62, 1.8, 0.0)], 0.005, rund=0.015)
    hakenleiste(-5.63, -5.45, 1.3, 0.0, 1, (-5.6, -5.48))
    hakenleiste(a + 0.05, a + 0.35, 1.3, 2.28, 1, (a + 0.11, a + 0.29))
    # Netz über Platz 5 mit Bügel
    polster('netz', -3.71, 0.84, 1.1, -3.645, 1.28, 1.8, r=0.03, wulst=0.012)
    rohr('alu', [(-3.64, 1.3, 1.09), (-3.725, 1.3, 1.09), (-3.725, 1.3, 1.81), (-3.64, 1.3, 1.81)], 0.008, rund=0.03)
    # Leselampen
    for x in (c - 0.78, c + 0.78):
        kiste('kunststoff', x - 0.08, 1.9, 0, x + 0.08, 1.98, 0.045, r=0.014, seg=2)
        kiste('leuchte', x - 0.06, 1.893, 0.008, x + 0.06, 1.905, 0.04, r=0.003)
        flaechenlicht(x, 1.885, 0.035, 0.12, 0.03, (0, -1, 0.5), 1.2, WARM)  # noqa: F405
    # Spiegel auf der Schiebetür
    rahmen('alu', c + 0.575, 0.89, c + 0.845, 1.81, 2.345, 2.318, breit=0.014, rund=0.03)
    kiste('spiegel', c + 0.584, 0.9, 2.315, c + 0.836, 1.8, 2.337, r=0)


def hakenleiste(x1, x2, y, z, s, haken):
    kiste('holz', x1, y, z, x2, y + 0.055, z + s * 0.018, r=0.006)
    for x in haken:
        zylinder('alu', 0.013, 0.004, x, y + 0.026, z + s * 0.02, 10)
        rohr('alu', [(x, y + 0.035, z + s * 0.016), (x, y + 0.022, z + s * 0.06), (x, y + 0.052, z + s * 0.072)], 0.006, rund=0.02)


def kleinkram():
    a3, a4 = KUPE[2], KUPE[3]
    c4 = (a4[0] + a4[1]) / 2
    tasche(a3[0] + 0.04 + BREIT / 2, UNTEN, 1.6, b=0.36, h=0.26, t=0.19, mat='tasche_rot')
    rucksack(a4[1] - 0.04 - BREIT / 2, UNTEN, 1.4, b=0.3, h=0.4, t=0.16, ry=0)
    zeitung(c4 - 0.12, 0.75, 0.22, b=0.2, t=0.26)
    # Jacke am Haken
    x = c4 - 0.78
    rohr('alu', [(x, 1.5, 0), (x, 1.49, 0.07), (x, 1.53, 0.08)], 0.007, rund=0.02)
    polster('jacke', x - 0.13, 1.0, 0.035, x + 0.13, 1.47, 0.15, r=0.05, wulst=0.01, rippen=2, tief=0.012)
    for s in (-1, 1):
        o = polster('jacke', x + s * 0.145 - 0.042, 1.02, 0.045, x + s * 0.145 + 0.042, 1.42, 0.135, r=0.04, wulst=0.004)
        drehe(o, (x + s * 0.12, 1.42, 0.09), 'z', s * 4)
    polster('jacke', x - 0.07, 1.42, 0.03, x + 0.07, 1.5, 0.15, r=0.03, wulst=0.004)
    # Koffer im Gang
    koffer(-3.65, 0, 3.28, b=0.5, h=0.68, t=0.2)


# ------------------------------------------------------------------ Schaffnerabteil, Titan, Toilette
def schaffner():
    person(SX, 1.8, 0)
    kiste('holz_dunkel', SX - 0.5, 0.01, 2.28, SX + 0.5, 1.0, 2.32, r=0.006)
    for x in (SX - 0.25, SX + 0.25):
        kiste('holz_dunkel', x - 0.19, 0.14, 2.31, x + 0.19, 0.82, 2.332, r=0.009, seg=2)
    kiste('holz', SX - 0.55, 1.0, 2.2, SX + 0.55, 1.04, 2.5, r=0.014, seg=3)
    for x in (SX - 0.42, SX + 0.42):                                    # Konsolen
        kiste('alu', x - 0.012, 0.86, 2.325, x + 0.012, 1.0, 2.345, r=0.003)
        rohr('alu', [(x, 0.87, 2.335), (x, 0.99, 2.46)], 0.008)
    kiste('alu', SX + 0.38, 0.72, 2.315, SX + 0.43, 0.84, 2.34, r=0.005)
    for s in (-1, 1):                                                   # Rahmen der Öffnung
        kiste('alu', SX + s * 0.5 - 0.02, 1.0, 2.185, SX + s * 0.5 + 0.02, 2.07, 2.295, r=0.006)
    kiste('alu', SX - 0.52, 2.03, 2.185, SX + 0.52, 2.07, 2.295, r=0.006)
    # Tablett mit zwei Teegläsern
    tx = SX + 0.2
    kiste('chrom', tx - 0.17, 1.04, 2.31, tx + 0.17, 1.046, 2.47, r=0.002)
    rohr('chrom', [(tx - 0.17, 1.052, 2.31), (tx + 0.17, 1.052, 2.31), (tx + 0.17, 1.052, 2.47), (tx - 0.17, 1.052, 2.47), (tx - 0.17, 1.052, 2.31)], 0.005, seg=6, rund=0.03)
    teeglas(SX + 0.12, 1.046, 2.39, ry=200)
    teeglas(SX + 0.28, 1.046, 2.39, ry=-30)

    # Titan: Unterschrank, Kessel aus Edelstahl mit Hahn, Thermometer und Rohren
    t = 1.1
    kiste('holz', t - 0.35, 0.05, 0.02, t + 0.35, 0.84, 0.6, r=0.008)
    kiste('dunkel', t - 0.33, 0, 0.02, t + 0.33, 0.06, 0.57, r=0)
    for s in (-1, 1):
        kiste('holz', t + s * 0.17 - 0.155, 0.12, 0.59, t + s * 0.17 + 0.155, 0.78, 0.614, r=0.008, seg=2)
        kiste('alu', t + s * 0.045 - 0.008, 0.42, 0.61, t + s * 0.045 + 0.008, 0.56, 0.632, r=0.004)
    kiste('stahl', t - 0.36, 0.84, 0.0, t + 0.36, 0.885, 0.64, r=0.012, seg=2)
    dreh('chrom', [(0.17, 0), (0.205, 0.0), (0.215, 0.02), (0.205, 0.045), (0.2, 0.06), (0.2, 0.3), (0.207, 0.305), (0.207, 0.33), (0.2, 0.335),
                   (0.2, 0.78), (0.207, 0.785), (0.207, 0.815), (0.2, 0.82), (0.185, 0.9), (0.14, 0.97), (0.06, 1.01), (0.035, 1.02), (0.035, 1.05), (0.045, 1.06), (0.03, 1.085), (0, 1.09)],
         t, 0.885, 0.33, 36, scharf=35)
    rohr('messing', [(t, 1.08, 0.5), (t, 1.08, 0.585), (t, 1.0, 0.59)], 0.014, seg=10, rund=0.03)
    kugel('messing', 0.022, t, 1.085, 0.56, seg=12, ringe=8)
    rohr('messing', [(t, 1.09, 0.56), (t, 1.13, 0.56)], 0.006)
    kiste('rot', t - 0.035, 1.125, 0.548, t + 0.035, 1.14, 0.572, r=0.006, seg=2)
    kiste('stahl', t - 0.13, 0.886, 0.5, t + 0.13, 0.896, 0.63, r=0.004)   # Tropfblech
    for i in range(6):
        kiste('dunkel', t - 0.1 + i * 0.036, 0.895, 0.52, t - 0.09 + i * 0.036, 0.8975, 0.615, r=0)
    for mat, r, d in (('messing', 0.055, 0.02), ('weiss', 0.046, 0.0225)):  # Thermometer
        drehe(dreh(mat, [(r, 0), (r, d), (0, d)], t, 1.55, 0.525, 22), (t, 1.55, 0.525), 'x', 90)
    drehe(kiste('rot', t - 0.003, 1.545, 0.546, t + 0.003, 1.588, 0.55, r=0), (t, 1.55, 0.548), 'z', -35)
    rohr('stahl', [(t - 0.16, 1.72, 0.22), (t - 0.27, 1.78, 0.14), (t - 0.27, 2.04, 0.08), (t - 0.27, 2.04, 0.0)], 0.016, seg=10, rund=0.06)
    kiste('gelb', t + 0.11, 1.7, 0.505, t + 0.16, 1.74, 0.515, r=0.002)

    toilette()


def toilette():
    """Toilettenraum x −11,72 … −10,24, z 0 … 2,2 mit offener Tür (nach innen, an der Westseite)."""
    w = -11.0
    for x1, x2, y1, y2 in ((w - 0.4, w - 0.36, 0, 2.04), (w + 0.36, w + 0.4, 0, 2.04), (w - 0.4, w + 0.4, 2.0, 2.04)):   # Zarge
        kiste('alu', x1, y1, 2.185, x2, y2, 2.335, r=0.008)
    # Türblatt, aufgeschwungen
    t1, t2 = -11.40, -11.365
    kiste('wc_tuer', t1, 0.012, 1.46, t2, 1.99, 2.17, r=0.006)
    for y1, y2 in ((1.0, 1.85), (0.42, 0.88)):
        kiste('kunststoff', t2 - 0.004, y1, 1.56, t2 + 0.006, y2, 2.07, r=0.006, seg=2)
    kiste('kunststoff_grau', t2 - 0.004, 0.12, 1.62, t2 + 0.006, 0.32, 2.02, r=0.003)         # Lüftungsgitter
    for i in range(6):
        kiste('dunkel', t2, 0.14 + i * 0.028, 1.65, t2 + 0.008, 0.152 + i * 0.028, 1.99, r=0)
    kiste('alu', t2, 0.9, 1.49, t2 + 0.008, 1.12, 1.545, r=0.003)
    rohr('alu', [(t2, 1.04, 1.518), (t2 + 0.045, 1.04, 1.518), (t2 + 0.045, 1.04, 1.64)], 0.009, rund=0.015)
    # helle, abwaschbare Verkleidung mit Abschlussleiste
    xw, xo = -11.72, -10.24
    kiste('wc_wand', xw, 0.0, 0.0, xw + 0.03, 1.2, 2.2, r=0)
    kiste('wc_wand', xo - 0.03, 0.0, 0.0, xo, 1.2, 2.2, r=0)
    kiste('wc_wand', xw + 0.03, 0.0, 0.0, xo - 0.03, 1.2, 0.03, r=0)
    kiste('kunststoff_grau', xw, 1.2, 0.0, xw + 0.036, 1.225, 2.2, r=0.004)
    kiste('kunststoff_grau', xo - 0.036, 1.2, 0.0, xo, 1.225, 2.2, r=0.004)
    kiste('kunststoff_grau', xw + 0.036, 1.2, 0.0, xo - 0.036, 1.225, 0.036, r=0.004)
    # Milchglasfenster
    rahmen('kunststoff', w - 0.32, 1.36, w + 0.32, 1.96, 0.045, 0.0, breit=0.05, rund=0.06)
    kiste('milchglas', w - 0.29, 1.39, 0.004, w + 0.29, 1.93, 0.012, r=0)
    flaechenlicht(w, 1.66, 0.07, 0.5, 0.45, (0, -0.2, 1), 9, (0.9, 0.95, 1.0))
    lampe(w, 1.15, 0.5, 0.14, watt=9)
    # WC mit Sitz, Spülkasten und Taste
    zb = 0.44
    dreh('weiss', [(0.15, 0), (0.15, 0.02), (0.11, 0.05), (0.1, 0.18), (0.15, 0.3), (0.2, 0.385), (0.205, 0.4), (0.165, 0.4), (0.15, 0.36), (0.09, 0.24), (0, 0.22)], w, 0, zb, 32, scharf=50)
    dreh('weiss', [(0.215, 0.405), (0.215, 0.422), (0.2, 0.433), (0.165, 0.433), (0.15, 0.425), (0.15, 0.405)], w, 0, zb, 32, offen=True, scharf=50)
    kiste('weiss', w - 0.09, 0.02, 0.03, w + 0.09, 0.36, 0.3, r=0.02, seg=2)
    kiste('weiss', w - 0.2, 0.44, 0.032, w + 0.2, 0.86, 0.2, r=0.025, seg=3)
    kiste('chrom', w - 0.05, 0.858, 0.09, w + 0.05, 0.872, 0.145, r=0.006, seg=2)
    drehe(dreh('weiss', [(0, 0), (0.2, 0), (0.205, 0.01), (0.195, 0.022), (0, 0.026)], w, 0.62, 0.245, 28), (w, 0.62, 0.245), 'x', 82)   # Deckel, hochgeklappt
    # Papier an der Westwand
    rohr('chrom', [(xw + 0.03, 0.8, 0.62), (xw + 0.1, 0.8, 0.62), (xw + 0.1, 0.8, 0.8)], 0.007, rund=0.02)
    rolle('weiss', 0.055, 0.11, xw + 0.1, 0.8, 0.71, achse='z')
    # Waschbecken an der Ostwand, Unterschrank, Hahn, Seife, Spiegel
    za, ze, zm = 0.82, 1.32, 1.07
    kiste('wc_tuer', xo - 0.36, 0.1, za + 0.03, xo - 0.03, 0.69, ze - 0.03, r=0.01)
    kiste('dunkel', xo - 0.33, 0, za + 0.05, xo - 0.03, 0.1, ze - 0.05, r=0)
    kiste('alu', xo - 0.372, 0.5, zm - 0.05, xo - 0.355, 0.515, zm + 0.05, r=0.004)
    rahmen_becken(xo - 0.4, xo - 0.03, za, ze, 0.76, 0.81)
    rohr('chrom', [(xo - 0.075, 0.81, zm), (xo - 0.075, 0.95, zm), (xo - 0.2, 0.95, zm), (xo - 0.2, 0.9, zm)], 0.012, seg=12, rund=0.04)
    kiste('chrom', xo - 0.09, 0.955, zm - 0.012, xo - 0.04, 0.967, zm + 0.012, r=0.004)
    kiste('seife', xo - 0.11, 0.812, 1.225, xo - 0.05, 0.835, 1.305, r=0.01, seg=3)
    rahmen('alu', za + 0.02, 1.3, ze - 0.02, 1.95, xo - 0.024, xo, breit=0.025, rund=0.03, ebene='z')
    kiste('spiegel', xo - 0.012, 1.315, za + 0.035, xo - 0.006, 1.935, ze - 0.035, r=0)


def rahmen_becken(x1, x2, z1, z2, y1, y2):
    """Waschtisch: Platte mit rundem Becken (die Platte ist vier Streifen um das Becken)."""
    xm, zm, r = (x1 + x2) / 2 - 0.02, (z1 + z2) / 2, 0.112
    q = r * 1.1
    kiste('weiss', x1, y1, z1, x2, y2, zm - q, r=0)
    kiste('weiss', x1, y1, zm + q, x2, y2, z2, r=0)
    kiste('weiss', x1, y1, zm - q, xm - q, y2, zm + q, r=0)
    kiste('weiss', xm + q, y1, zm - q, x2, y2, zm + q, r=0)
    dreh('weiss', [(r * 1.6, 0.1135), (r * 1.6, 0.1165), (r * 1.08, 0.115), (r * 0.9, 0.05), (r * 0.5, 0.006), (0.02, 0.0), (0, 0)], xm, y2 - 0.112, zm, 32, offen=True, scharf=60)
    dreh('dunkel', [(0.016, 0), (0.016, 0.003), (0, 0.003)], xm, y2 - 0.111, zm, 14)


# ------------------------------------------------------------------ Vorräume
def vorraeume():
    aussentuer(2.4, 'S')
    # Notbremse (стоп-кран): gelbe Tafel, rotes Gehäuse, roter Griff mit Plombe
    kiste('gelb', 2.21, 1.31, 0, 2.59, 1.61, 0.012, r=0.004)
    for x in (2.235, 2.565):
        for y in (1.335, 1.585):
            kugel('alu', 0.008, x, y, 0.012, seg=8, ringe=4)
    polster('rot', 2.31, 1.36, 0.005, 2.49, 1.5, 0.07, r=0.02, wulst=0.003)
    rohr('rot', [(2.4, 1.46, 0.065), (2.4, 1.55, 0.1), (2.33, 1.565, 0.105)], 0.011, rund=0.02)
    rohr('rot', [(2.3, 1.56, 0.105), (2.5, 1.56, 0.105)], 0.016, seg=12)
    feuerloescher(1.8, 0.55, 0.52, ry=0)
    kiste('stahl', 1.70, 0.72, 0.5, 1.74, 0.76, 0.6, r=0.004)
    muelleimer(2.82, 0.28)
    # Rahmen um den Fahrplan-Aushang (das Bild darauf zeichnet die App bei z = 3,368)
    ax, ay, aw, ah = 0.92, 1.45, 1.36, 1.36 * 420 / 1024
    kiste('dunkel', ax - aw / 2 - 0.01, ay - ah / 2 - 0.01, Z2, ax + aw / 2 + 0.01, ay + ah / 2 + 0.01, Z2 - 0.028, r=0)
    rahmen('alu', ax - aw / 2 - 0.035, ay - ah / 2 - 0.035, ax + aw / 2 + 0.035, ay + ah / 2 + 0.035, Z2 - 0.045, Z2, breit=0.036, rund=0.008)
