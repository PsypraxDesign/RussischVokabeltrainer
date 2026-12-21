"""Wagen 5 – СВ (Schlafwagen 1. Klasse): zwei Abteile mit Samtliegen, Seitengang im Süden, Dienstteil im Osten, Vorraum im Westen.

Edel: dunkles Mahagoni, Messing, weinroter Samt, weißer Damast, Parkett, roter Läufer. Die Maße müssen zu den Klickflächen in
module/poezd/raum3d_klassen.js (wagen5, huelle, seitenwand, stirn, aussentuer …) passen: Jedes Ding steht in seinem Quader,
nichts ragt weiter als etwa 2 cm heraus. Platznummern zeichnet die App an der Lehne (y 0,95, z 1,8): diese Stelle bleibt glatt.
"""
import math

from werkstatt import *  # noqa: F403
from werkstatt import H, Z2

X1, X2 = 17.0, 27.0                                                     # Innenraum in x
WD = 0.1                                                                # Wanddicke der Außenwände
WY1, WY2 = 0.9, 1.8                                                     # Fensterhöhen
GS = 2.84                                                               # Mitte des Seitengangs
FN = [19.7, 22.7]                                                       # Fenster Nord (Breite 0,9)
FS = [19.7, 22.7, 25.6]                                                 # Fenster Süd
ABT = [(18.2, 21.2, 19.7), (21.2, 24.2, 22.7)]                          # Abteil I, II: Wand West, Wand Ost, Mitte
UZ1, UZ2 = 1.2, 2.2                                                     # Durchgang im Westen
AUGEN = [(17.1, 0.35, 18.1, 3.05), (17.1, 2.4, 26.1, 3.2), (19.35, 1.9, 20.05, 2.3), (22.35, 1.9, 23.05, 2.3), (13.9, 1.7, 16.9, 1.7)]   # wo man gehen und stehen kann


def bau():
    material('wand_creme', '#eadfc4', 'korn', 0.5, glanz=0.3, rau=0.8)
    material('samt', '#8c2339', 'gewebe', 0.14, glanz=0.3, rau=0.55)
    material('samt_dunkel', '#5f1627', 'gewebe', 0.14, glanz=0.3, rau=0.55)
    material('laeufer5', '#ffffff', 'teppich_rot', 1.0)
    material('damast_m', '#ffffff', 'damast', 0.5, glanz=0.25, rau=0.5)
    material('gardine5', '#8f2438', 'gewebe', 0.14, glanz=0.2, rau=0.6, doppel=True, laengs=False)
    material('schirm', '#ffe7bd', leuchtet=1.12, doppel=True)
    material('blume_rot', '#c3162b', glanz=0.3, rau=0.45)
    material('blatt', '#2f6a30', glanz=0.2, rau=0.6, doppel=True)
    material('wein', '#5c0f20', glanz=0.9, rau=0.1)
    material('jacke5', '#3a3e49', 'gewebe', 0.12)
    material('tapete', '#d8bf86', 'damast', 0.4, glanz=0.35, rau=0.5)
    material('dienst5', '#42474f', 'korn', 0.5, glanz=0.5, rau=0.4)
    sonne()
    huelle()
    for i, (xw, xo, xc) in enumerate(ABT):
        abteil(i, xw, xo, xc)
    gang()
    # Mitreisender in Abteil I (Platz 2, Ostseite): sitzt an der Bettkante und schaut zum Tischchen (nur Schatten)
    person(20.55, 1.2, -math.pi / 2, sitz=0.5)


# ------------------------------------------------------------------ Fenster, Gardinen, Lampen
def fenster5(seite, x, b=0.9):
    """Fenster in Nord- ('N') oder Südwand ('S'): Mahagonirahmen (Band 3 cm, Tiefe 3 cm, genau in der Klickfläche), Dichtung in der Laibung,
    Fensterbrett 7 cm tief. Wandloch x ± b/2, WY1 … WY2."""
    s, z0 = (1, 0.0) if seite == 'N' else (-1, Z2)
    a, bb = x - b / 2, x + b / 2
    rahmen('holz_dunkel', a - 0.03, WY1 - 0.03, bb + 0.03, WY2 + 0.03, z0 + s * 0.03, z0 - s * 0.095, breit=0.033, rund=0.04)
    rahmen('gummi', a + 0.006, WY1 + 0.006, bb - 0.006, WY2 - 0.006, z0 - s * 0.04, z0 - s * 0.07, breit=0.012, rund=0.04)
    kiste('holz_dunkel', a - 0.036, WY1 - 0.026, z0 - s * 0.02, bb + 0.036, WY1 + 0.008, z0 + s * 0.07, r=0.012, seg=2)
    kiste('messing', a - 0.034, WY1 + 0.0075, z0 + s * 0.02, bb + 0.034, WY1 + 0.0105, z0 + s * 0.022, r=0.0005)
    flaechenlicht(x, (WY1 + WY2) / 2, z0 - s * 0.11, b - 0.12, (WY2 - WY1) - 0.12, (0, -0.12, s), 42 * b * (WY2 - WY1), HIMMEL)  # noqa: F405
    # Vorhänge samt Raffhalter an einer Messingstange (Klickfläche: 24 cm breit neben jeder Fensterkante, z 0,04 … 0,09)
    zc = 0.065 if seite == 'N' else Z2 - 0.065
    for x1, x2, zu in ((a - 0.12, a + 0.12, -1), (bb - 0.12, bb + 0.12, 1)):
        vorhang('gardine5', x1, x2, WY1 + 0.06, WY2 + 0.12, zc, tiefe=0.04, falten=3, gerafft=0.4, zu=zu)
        kugel('messing', 0.014, x1 - 0.003 if zu < 0 else x2 + 0.003, WY2 + 0.105, zc + s * 0.022, seg=8, ringe=5)
    rohr('messing', [(a - 0.115, WY2 + 0.105, zc + s * 0.022), (bb + 0.115, WY2 + 0.105, zc + s * 0.022)], 0.008)


def lampe5(x, z, l, b, watt):
    """Deckenleuchte mit Messingfassung und milchiger Kuppel."""
    l, b = l - 0.02, b - 0.02
    kiste('messing', x - l / 2, H - 0.035, z - b / 2, x + l / 2, H + 0.002, z + b / 2, r=0.012, seg=2)
    polster('leuchte', x - l / 2 + 0.025, H - 0.05, z - b / 2 + 0.025, x + l / 2 - 0.025, H - 0.015, z + b / 2 - 0.025, r=0.016, wulst=0.0, fein=2)
    flaechenlicht(x, H - 0.06, z, l - 0.05, b - 0.05, (0, -1, 0), watt, WARM)  # noqa: F405


def kassette(ebene, a1, y1, a2, y2, flaeche_, n, breit=0.03):
    """Erhabene Füllung (Rahmen aus Mahagoni, 1 cm hoch) auf einer Wandfläche: ebene 'z' = Fläche bei x = flaeche_ (n = Blickseite ±1),
    ebene 'x' = Fläche bei z = flaeche_ (a1, a2 sind dann x-Werte)."""
    rahmen('holz_dunkel', a1, y1, a2, y2, flaeche_ + n * 0.011, flaeche_ - n * 0.004, breit=breit, rund=0.012, ebene=ebene)
    b0, e0 = flaeche_ - n * 0.001, flaeche_ + n * 0.004                  # Seidentapete in der Füllung
    if ebene == 'z':
        kiste('tapete', min(b0, e0), y1 + breit - 0.004, a1 + breit - 0.004, max(b0, e0), y2 - breit + 0.004, a2 - breit + 0.004, r=0.001)
    else:
        kiste('tapete', a1 + breit - 0.004, y1 + breit - 0.004, min(b0, e0), a2 - breit + 0.004, y2 - breit + 0.004, max(b0, e0), r=0.001)


# ------------------------------------------------------------------ Hülle
def huelle():
    flaeche('parkett', X1 - WD, 0, X2 + WD, Z2, 0)
    laeufer('laeufer5', 18.3, 2.55, 26.5, 3.15)
    kiste('decke', X1 - WD, H, -WD, X2 + WD, H + 0.06, Z2 + WD, r=0)
    for x in (19.0, 21.0, 23.0, 25.0):                                  # Stöße der Deckenplatten
        kiste('kunststoff', x - 0.015, H - 0.006, 0, x + 0.015, H + 0.01, Z2, r=0.003)
    for z1, z2 in ((0, 0.035), (Z2 - 0.035, Z2)):                       # Hohlkehle an den Außenwänden mit Messingleiste
        kiste('wand_creme', X1, H - 0.035, z1, X2, H + 0.01, z2, r=0.014, seg=2)
        kiste('messing', X1, H - 0.04, z1, X2, H - 0.034, z2, r=0.0005)

    wand_x(-WD, 0, X1 - WD, X2 + WD, [(x - 0.45, x + 0.45, WY1, WY2) for x in FN], oben='wand_creme', unten='holz_dunkel', hoehe=0.9, leiste='messing', innen=1)
    wand_x(Z2, Z2 + WD, X1 - WD, X2 + WD, [(x - 0.45, x + 0.45, WY1, WY2) for x in FS], oben='wand_creme', unten='holz_dunkel', hoehe=0.9, leiste='messing', innen=-1)
    for x in FN:
        fenster5('N', x)
    for x in FS:
        fenster5('S', x)
    # Stirnwände: West mit Durchgang zum Speisewagen, Ost geschlossen
    wand_z(X1 - WD, X1, 0, Z2, [(UZ1, UZ2, 0, 2.1)], oben='wand_creme', unten='holz_dunkel', hoehe=0.9, leiste='messing', innen=1)
    wand_z(X2, X2 + WD, 0, Z2, oben='wand_creme', unten='holz_dunkel', hoehe=0.9, leiste='messing', innen=-1)
    kiste('messing', X1 - 0.012, 0, UZ1 - 0.02, X1 + 0.004, 2.09, UZ1 + 0.012, r=0.004)        # Einfassung des Durchgangs
    kiste('messing', X1 - 0.012, 0, UZ2 - 0.012, X1 + 0.004, 2.09, UZ2 + 0.02, r=0.004)
    kiste('messing', X1 - 0.012, 2.09, UZ1 - 0.02, X1 + 0.004, 2.12, UZ2 + 0.02, r=0.004)
    # Wand zwischen Abteilen und Seitengang (z 2,2 … 2,28) mit offenen Schiebetüren in beiden Abteilen
    wand_x(2.2, 2.28, 18.16, 27.0, [(19.3, 20.1, 0, 2.0), (22.3, 23.1, 0, 2.0)], oben='wand_creme', unten='holz_dunkel', hoehe=1.0, leiste='messing', innen=0)
    for x in (19.7, 22.7):
        for xa, xb in ((x - 0.4 - 0.015, x - 0.4 + 0.012), (x + 0.4 - 0.012, x + 0.4 + 0.015)):     # Laibung der Türöffnungen
            kiste('messing', xa, 0, 2.195, xb, 1.99, 2.285, r=0.004)
        kiste('messing', x - 0.415, 1.99, 2.195, x + 0.415, 2.0, 2.285, r=0.004)
        kiste('messing', x - 0.4, 0, 2.2, x + 0.4, 0.01, 2.28, r=0.002)                         # Schwelle
    # Trennwände zwischen den Abteilen (und zum Vorraum, zum Dienstteil) – mit Kassetten
    for x in (18.2, 21.2, 24.2):
        wand_z(x - 0.04, x + 0.04, 0, 2.2, oben='wand_creme', unten='holz_dunkel', hoehe=1.0, leiste='messing', innen=0)
    for flaeche_, n in ((18.24, 1), (21.16, -1), (21.24, 1), (24.16, -1)):
        for z1, z2 in ((0.25, 1.0), (1.1, 1.85)):
            kassette('z', z1, 1.3, z2, 1.95, flaeche_, n)
    for x1, x2 in ((21.3, 22.2), (24.4, 25.1), (26.05, 26.85)):         # Kassetten an der Gangseite
        kassette('x', x1, 1.15, x2, 1.95, 2.28, 1)

    for x, z, l in ((19.7, 1.1, 0.5), (22.7, 1.1, 0.5), (17.6, 1.7, 0.5), (18.8, GS, 0.7), (20.8, GS, 0.7), (22.8, GS, 0.7), (24.8, GS, 0.7), (26.2, GS, 0.7)):
        lampe5(x, z, l, 0.16, 8 if l < 0.6 else 9)


# ------------------------------------------------------------------ Abteile
def liege(wx, s, mat_polster='samt'):
    """Eine Liege mit hoher Polsterlehne. wx = Wand, s = Richtung von der Wand zur Mitte. Lehne wx … wx+s·0,1 (y 0,5 … 1,15),
    Sitz wx+s·0,1 … wx+s·0,8 (y bis 0,5), z 0,1 … 2,1. Die Platznummer klebt an der Lehnenfläche bei x = wx + s·0,1 (y 0,95, z 1,8)."""
    a, b, c1 = wx, wx + s * 0.1, wx + s * 0.8
    e = 0.008
    lo, hi = min(b, c1), max(b, c1)
    # Sockel aus Mahagoni mit gefassten Feldern an der Stirnseite zur Mitte
    kiste('holz_dunkel', min(b - s * 0.02, c1), 0.06, 0.11, max(b - s * 0.02, c1), 0.4, 2.09, r=0.01)
    kiste('dunkel', lo + 0.03, 0, 0.13, hi - 0.03, 0.07, 2.07, r=0)
    for z1, z2 in ((0.2, 0.7), (0.75, 1.25), (1.3, 1.8)):
        rahmen('messing', z1, 0.1, z2, 0.35, c1 + s * 0.008, c1 - s * 0.004, breit=0.014, rund=0.012, ebene='z')
    # Sitzkissen (Quersteppung) und Lehne (senkrechte Kanäle mit Knöpfen), oben Zierleiste
    polster(mat_polster, lo - (0.01 if s > 0 else 0.0) + e, 0.4, 0.1 + e, hi + (0.01 if s < 0 else 0.0) - e, 0.5 - e, 2.1 - e,
            r=0.04, wulst=e, rippen=4, achse='z', tief=0.012, fein=1)
    x1, x2 = (a, b - e) if s > 0 else (b + e, a)
    polster(mat_polster, x1, 0.48, 0.1 + e, x2, 1.115, 2.1 - e, r=0.04, wulst=e, rippen=8, achse='z', tief=0.012, fein=1, ohne=('-y',))
    kiste('holz_dunkel', min(a, b), 1.115, 0.1, max(a, b), 1.15, 2.1, r=0.008, seg=2)
    zl, zh = 0.1 + e, 2.1 - e
    for i in range(1, 8):                                               # Knöpfe auf den Nähten (Platz der Nummer bei z 1,8 bleibt frei)
        for y in (0.68, 1.08):
            kugel('messing', 0.009, b - s * 0.012, y, zl + i / 8 * (zh - zl), seg=6, ringe=4)


def abteil(i, xw, xo, xc):
    liege(xw + 0.04, 1)
    liege(xo - 0.04, -1)
    # Tischchen am Fenster: Platte, Messingfuß, Damast-Tischtuch mit Goldborte
    kiste('holz_dunkel', xc - 0.45, 0.7, 0.0, xc + 0.45, 0.72, 0.45, r=0.008)
    rohr('messing', [(xc, 0.0, 0.42), (xc, 0.7, 0.42)], 0.019, seg=12)
    dreh('messing', [(0.085, 0), (0.085, 0.006), (0.06, 0.014), (0.024, 0.02)], xc, 0, 0.42, 18)
    kiste('damast_m', xc - 0.47, 0.722, 0.002, xc + 0.47, 0.735, 0.465, r=0.004, seg=2)
    kiste('damast_m', xc - 0.47, 0.58, 0.448, xc + 0.47, 0.733, 0.468, r=0.004, seg=2)
    kiste('messing', xc - 0.47, 0.57, 0.448, xc + 0.47, 0.58, 0.472, r=0.003)
    # Tischlampe: Messingfuß, Stiel, leuchtender Kegelschirm (r 0,06 / 0,09, h 0,12, y 0,9 … 1,02)
    lx, lz = xc - 0.325, 0.15
    dreh('messing', [(0.08, 0.735), (0.082, 0.742), (0.05, 0.765), (0.018, 0.78), (0.012, 0.79)], lx, 0, lz, 20)
    rohr('messing', [(lx, 0.78, lz), (lx, 0.905, lz)], 0.01, seg=10)
    kugel('messing', 0.02, lx, 0.82, lz, seg=12, ringe=8)
    dreh('schirm', [(0.09, 0.9), (0.06, 1.02)], lx, 0, lz, 24)
    for r, h in ((0.09, 0.9), (0.06, 1.02)):                              # Messingränder des Schirms
        dreh('messing', [(r - 0.002, h - 0.003), (r + 0.002, h - 0.003), (r + 0.002, h + 0.003), (r - 0.002, h + 0.003)], lx, 0, lz, 24)
    flaechenlicht(lx, 0.93, lz, 0.12, 0.12, (0, -1, 0), 2.5, WARM)  # noqa: F405
    flaechenlicht(lx, 1.05, lz, 0.12, 0.12, (0, 1, 0), 1.2, WARM)  # noqa: F405
    # Vase mit roten Rosen
    vx = xc + 0.37
    dreh('glas', [(0.028, 0.735), (0.032, 0.739), (0.036, 0.785), (0.026, 0.845), (0.03, 0.895), (0.032, 0.897)], vx, 0, 0.15, 18)
    blueten = [(0, 0, 1.015), (0.028, 0.0, 0.97), (-0.028, 0.008, 0.975), (0.004, 0.03, 0.955), (0.0, -0.03, 0.96)]
    for dx, dz, y in blueten:
        kugel('blume_rot', 0.028, vx + dx, y, 0.15 + dz, sy=0.9, seg=10, ringe=6)
        rohr('blatt', [(vx + dx * 0.3, 0.84, 0.15 + dz * 0.3), (vx + dx, y - 0.02, 0.15 + dz)], 0.003, seg=4)
    for dx, dz in ((0.035, 0.03), (-0.035, -0.02), (0.0, -0.04)):
        kugel('blatt', 0.022, vx + dx, 0.935, 0.15 + dz, sy=0.3, seg=8, ringe=4)
    # Weinglas
    gx = xc - 0.14
    dreh('glas', [(0.03, 0.735), (0.031, 0.739), (0.008, 0.743), (0.005, 0.765), (0.007, 0.78), (0.03, 0.797), (0.038, 0.815), (0.035, 0.838), (0.034, 0.84)], gx, 0, 0.2, 18)
    dreh('wein', [(0.0335, 0.805), (0.0, 0.805)], gx, 0, 0.2, 18)
    if i == 1:                                                          # Abteil II: Flasche und Teller
        flasche(xc + 0.02, 0.735, 0.2, mat='glas_gruen', r=0.03, h=0.245, kappe='messing')
        teller(xc + 0.18, 0.735, 0.28, r=0.09)
    # Steckdose
    kiste('weiss', xc + 0.3, 0.4, 0.0, xc + 0.38, 0.48, 0.03, r=0.006)
    kiste('messing', xc + 0.298, 0.398, 0.0, xc + 0.382, 0.402, 0.032, r=0.0)
    for dx in (-0.018, 0.018):
        drehe(dreh('dunkel', [(0.008, 0.0), (0.008, 0.002)], xc + 0.34 + dx, 0.44, 0.03, 10), (xc + 0.34 + dx, 0.44, 0.03), 'x', 90)
    # Spiegel (oval gerahmt) über der Liege, Haken, Bügel mit Jacke
    rahmen('messing', xc + 0.5, 1.15, xc + 1.0, 1.95, 2.178, 2.2, breit=0.028, rund=0.11)
    kiste('spiegel', xc + 0.52, 1.17, 2.186, xc + 0.98, 1.93, 2.198, r=0)
    for dx in (-0.88, -0.58):
        hx = xc + dx
        kiste('messing', hx - 0.02, 1.84, 2.188, hx + 0.02, 1.88, 2.2, r=0.006, seg=2)
        rohr('messing', [(hx, 1.855, 2.19), (hx, 1.855, 2.176), (hx, 1.88, 2.172)], 0.006, rund=0.012)
    if i == 1:
        hx = xc - 0.6
        rohr('holz', [(hx - 0.2, 1.72, 2.16), (hx, 1.755, 2.16), (hx + 0.2, 1.72, 2.16)], 0.008, seg=6)
        rohr('messing', [(hx, 1.755, 2.16), (hx, 1.82, 2.16), (hx, 1.86, 2.18)], 0.003, seg=4, rund=0.02)
        polster('jacke5', hx - 0.1, 1.1, 2.085, hx + 0.1, 1.7, 2.145, r=0.03, wulst=0.006, rippen=2, achse='y', tief=0.006, fein=2)
        for sgn in (-1, 1):                                             # Ärmel
            o = polster('jacke5', hx + sgn * 0.14 - 0.04, 1.12, 2.095, hx + sgn * 0.14 + 0.04, 1.66, 2.14, r=0.03, wulst=0.004)
            drehe(o, (hx + sgn * 0.12, 1.65, 2.12), 'z', sgn * 3)
        kiste('weiss', hx - 0.03, 1.66, 2.115, hx + 0.03, 1.7, 2.147, r=0.006)
    # Gepäckablage über der Tür: Boden, Rand, Messinggeländer
    kiste('holz_dunkel', xc - 0.5, 2.0, 1.5, xc + 0.5, 2.04, 2.205, r=0.006)
    kiste('holz_dunkel', xc - 0.5, 2.035, 1.5, xc + 0.5, 2.1, 1.54, r=0.008, seg=2)
    rohr('messing', [(xc - 0.5, 2.115, 1.52), (xc + 0.5, 2.115, 1.52)], 0.007, seg=6)
    for dx in (-0.48, 0, 0.48):
        rohr('messing', [(xc + dx, 2.09, 1.52), (xc + dx, 2.115, 1.52)], 0.006, seg=6)
    # Schiebetür (offen, an die Wand des Seitengangs geschoben): Mahagoni mit Füllungen, Messingklinke
    d1, d2 = xc + 0.5, xc + 1.3
    kiste('holz_dunkel', d1, 0.01, 2.28, d2, 2.0, 2.31, r=0.006)
    for y1, y2 in ((0.12, 0.85), (1.1, 1.88)):
        kiste('holz_dunkel', d1 + 0.09, y1, 2.3, d2 - 0.09, y2, 2.32, r=0.008, seg=2)
        rahmen('messing', d1 + 0.07, y1 - 0.02, d2 - 0.07, y2 + 0.02, 2.322, 2.305, breit=0.014, rund=0.014)
    kiste('messing', d1 + 0.02, 0.945, 2.31, d1 + 0.06, 1.005, 2.332, r=0.004)
    rohr('messing', [(d1 + 0.03, 0.975, 2.325), (d1 + 0.03, 0.975, 2.352), (d1 + 0.095, 0.975, 2.352)], 0.009, rund=0.012)


# ------------------------------------------------------------------ Seitengang, Dienstteil, Vorraum
def gang():
    # Messinghandlauf an der Südwand (y 0,95, z 3,35) mit Konsolen; Ende zur Wand gebogen
    rohr('messing', [(17.4, 0.95, 3.405), (17.4, 0.95, 3.35), (26.5, 0.95, 3.35), (26.5, 0.95, 3.405)], 0.02, seg=10, rund=0.04)
    for x in [17.4 + i * 1.3 for i in range(1, 7)]:
        rohr('messing', [(x, 0.95, 3.35), (x, 0.95, 3.405)], 0.009, seg=8)
        dreh('messing', [(0.026, 0.0), (0.026, 0.004)], x, 0, 3.4, 12)
    # Toilettentür im Gang
    wx = 25.6
    kiste('holz_dunkel', wx - 0.35, 0.01, 2.28, wx + 0.35, 2.0, 2.318, r=0.006)
    for x1, x2, y1, y2 in ((wx - 0.4, wx - 0.35, 0, 2.04), (wx + 0.35, wx + 0.4, 0, 2.04), (wx - 0.404, wx + 0.404, 2.0, 2.04)):
        kiste('messing', x1, y1, 2.275, x2, y2 + (0.003 if y1 == 2.0 else 0), 2.335, r=0.006)
    for y1, y2 in ((0.12, 0.85), (1.1, 1.9)):
        kiste('holz_dunkel', wx - 0.26, y1, 2.31, wx + 0.26, y2, 2.328, r=0.008, seg=2)
        rahmen('messing', wx - 0.28, y1 - 0.02, wx + 0.28, y2 + 0.02, 2.33, 2.312, breit=0.012, rund=0.012)
    kiste('messing', wx - 0.32, 0.945, 2.318, wx - 0.285, 1.005, 2.332, r=0.004)
    rohr('messing', [(wx - 0.3, 0.975, 2.325), (wx - 0.3, 0.975, 2.355), (wx - 0.235, 0.975, 2.355)], 0.009, rund=0.012)
    # Diensttür am Ostende (Stahlblatt mit Messingrahmen, Schlossschild)
    kiste('dienst5', 26.94, 0.01, 2.5, 26.995, 2.05, 3.2, r=0.006)
    for y1, y2, z1, z2 in ((0, 2.1, 2.46, 2.5), (0, 2.1, 3.2, 3.24), (2.05, 2.104, 2.457, 3.243)):
        kiste('messing', 26.93, y1, z1, 26.995, y2, z2, r=0.006)
    kiste('messing', 26.9, 0.93, 2.55, 26.94, 1.02, 2.62, r=0.004)
    rohr('messing', [(26.915, 0.975, 2.585), (26.9, 0.975, 2.585), (26.9, 0.975, 2.66)], 0.009, rund=0.012)
    # Vorraum im Westen
    for seite in ('N', 'S'):
        aussentuer(17.6, seite, mat='holz_dunkel', griff='messing')
        z = 0.035 if seite == 'N' else Z2 - 0.035
        rohr('messing', [(18.165, 0.3, z), (18.165, 1.5, z)], 0.016, seg=10)
        for y in (0.34, 1.46):
            kiste('messing', 18.152, y - 0.01, 0.0 if seite == 'N' else Z2 - 0.05, 18.178, y + 0.01, 0.05 if seite == 'N' else Z2, r=0.004)
    # Feuerlöscher, Mülleimer
    feuerloescher(26.6, 3.35, 0.75)
    kiste('messing', 26.57, 0.84, 3.38, 26.63, 1.2, 3.4, r=0.003)
    for y in (0.95, 1.14):
        dreh('messing', [(0.071, y - 0.012), (0.0745, y - 0.01), (0.0745, y + 0.01), (0.071, y + 0.012)], 26.6, 0, 3.35, 18)
    muelleimer(26.45, 3.0, r=0.17, h=0.46, mat='messing')
