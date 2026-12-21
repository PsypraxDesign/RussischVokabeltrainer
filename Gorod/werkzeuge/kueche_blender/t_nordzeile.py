"""Teile-Skript „Nordzeile“ der Küche (Plan `kueche`): Spülenzeile an der Nordwand und Backofenturm in der Nordostecke.

Nordzeile x 3,1 … 5,9, z −5,5 … −4,9: Sockel, Korpusse, Landhaus-Fronten (Rahmen, Füllung, kobaltblaue Knöpfe, rechts drei
Schubladenreihen), Arbeitsplatte (Oberkante 0,92, Ausschnitt x 3,6 … 4,56 / z −5,34 … −4,98), Edelstahlbecken mit Ablauf,
Wasserhahn, Schwamm, Spülmittel, rot-weißes Handtuch an der Tür links der Spüle.
Backofenturm x 5,9 … 6,5, z −5,5 … −4,9, Höhe 2,16: Korpus, untere Front, Ofenraum (0,5 × 0,5 × 0,3, dunkel, mit Rost und
Heizschlange), Rahmen, Bedienleiste mit vier Knebeln, obere Front mit blauer Blende.

Die OFENTÜR baut die App (Scharnier y 1,0, z −4,888, 0,54 × 0,52 × 0,03, also x 5,93 … 6,47, y 0,99 … 1,51, z −4,903 … −4,873):
dort steht nichts außer dem 3 cm schmalen Rahmen links/rechts/oben/unten, der die Tür mit Abstand umschließt.
Vorne ist +z (Süden); Fronten liegen in z −4,9 … −4,876.
"""
from werkstatt import *  # noqa: F403
from werkstatt import drehe, material

ZF = -4.9            # Vorderkante der Korpusse (Fronten stehen davor)
ZH = -5.5            # Nordwand
OBEN = 0.92          # Oberkante Arbeitsplatte


# ------------------------------------------------------------------ Hilfen
def _stoffe():
    """Nur ein eigenes Material: das hellblaue Spülmittel."""
    material('kn_spuel', '#6f98d4', glanz=0.7, rau=0.25)


def _front(x1, x2, y1, y2, knopf='rechts'):
    """Landhaus-Front: Platte (24 mm) mit aufgesetzter dunklerer Füllung und kobaltblauem Knopf.
    knopf: 'rechts' / 'links' (nahe der Kante, bei Türen) / 'mitte' (Schubladen) / None."""
    g = 0.004
    a, b = x1 + g, x2 - g
    kiste('k_creme', a, y1, ZF, b, y2, ZF + 0.024, r=0.004)
    s = 0.055
    if b - a > 0.2 and y2 - y1 > 0.15:
        kiste('k_fuellung', a + s, y1 + s, ZF + 0.018, b - s, y2 - s, ZF + 0.030, r=0.003)
    if not knopf:
        return
    h = y2 - y1
    ky = y1 + h * (0.7 if h > 0.3 else 0.5)
    kx = {'rechts': b - 0.05, 'links': a + 0.05, 'mitte': (a + b) / 2}[knopf]
    rohr('k_kobalt', [(kx, ky, ZF + 0.028), (kx, ky, ZF + 0.040)], 0.005, seg=6)
    kugel('k_kobalt', 0.016, kx, ky, ZF + 0.046, sy=1.0, seg=8, ringe=4)


# ------------------------------------------------------------------ Korpusse und Fronten
def sockel_korpusse():
    kiste('k_balken', 3.12, 0, ZH, 5.88, 0.09, ZF - 0.06, r=0)                # Sockelblende, 6 cm zurück
    kiste('k_creme', 3.1, 0.09, ZH, 3.6, 0.868, ZF - 0.005, r=0)              # links
    kiste('k_creme', 3.6, 0.09, ZH, 4.56, 0.69, ZF - 0.005, r=0)              # unter dem Becken: nur unten …
    kiste('k_creme', 3.6, 0.69, -4.98, 4.56, 0.868, ZF - 0.005, r=0)          # … und eine Blende vorn unter der Platte
    kiste('k_creme', 4.56, 0.09, ZH, 5.9, 0.868, ZF - 0.005, r=0)             # rechts (Schubladen)


def fronten():
    _front(3.1, 3.6, 0.12, 0.86, 'rechts')                                    # Tür links der Spüle (Handtuch)
    _front(3.6, 4.08, 0.12, 0.86, 'rechts')                                   # Doppeltür unter dem Becken
    _front(4.08, 4.56, 0.12, 0.86, 'links')
    _front(4.56, 5.0, 0.12, 0.86, 'links')                                    # Tür rechts vom Becken
    for x in (5.0, 5.3, 5.6):                                                 # drei Schubladenreihen
        _front(x, x + 0.3, 0.62, 0.86, 'mitte')
        _front(x, x + 0.3, 0.12, 0.60, 'mitte')


# ------------------------------------------------------------------ Arbeitsplatte, Becken, Hahn
def arbeitsplatte():
    """Vier Stücke um den Beckenausschnitt, Oberkante genau 0,92, vorn 3 cm Überstand."""
    m, y1, zv = 'k_platte', 0.87, ZF + 0.03
    kiste(m, 3.1, y1, ZH, 3.6, OBEN, zv, r=0)
    kiste(m, 4.56, y1, ZH, 5.9, OBEN, zv, r=0)
    kiste(m, 3.6, y1, ZH, 4.56, OBEN, -5.34, r=0)
    kiste(m, 3.6, y1, -4.98, 4.56, OBEN, zv, r=0)


def becken():
    """Edelstahlbecken 0,95 × 0,35, Rand als schmaler Wulst auf der Platte, Ablauf mit Sieb."""
    xa, xb, za, zb = 3.605, 4.555, -5.335, -4.985
    t = 0.008
    kiste('stahl', xa, 0.70, za, xb, 0.70 + t, zb, r=0)                       # Boden
    kiste('stahl', xa, 0.70 + t, za, xa + t, OBEN, zb, r=0)                   # Seiten
    kiste('stahl', xb - t, 0.70 + t, za, xb, OBEN, zb, r=0)
    kiste('stahl', xa + t, 0.70 + t, za, xb - t, OBEN, za + t, r=0)           # hinten, vorn
    kiste('stahl', xa + t, 0.70 + t, zb - t, xb - t, OBEN, zb, r=0)
    y, h = OBEN - 0.001, 0.005                                                # Rand: vier Leisten
    kiste('chrom', 3.582, y, -5.358, 4.578, y + h, -5.33, r=0.0015)
    kiste('chrom', 3.582, y, -4.99, 4.578, y + h, -4.962, r=0.0015)
    kiste('chrom', 3.582, y, -5.33, 3.61, y + h, -4.99, r=0.0015)
    kiste('chrom', 4.55, y, -5.33, 4.578, y + h, -4.99, r=0.0015)
    zylinder('chrom', 0.032, 0.006, 4.08, 0.708, -5.16, seg=14, fase=0.002)   # Ablauf mit dunklem Sieb
    zylinder('dunkel', 0.02, 0.004, 4.08, 0.714, -5.16, seg=10, fase=0.001)


def wasserhahn():
    """Standrohr mit Bogen und Auslauf, Hebel nach rechts; Fuß auf der Platte (x 4,08, z −5,42)."""
    x, z = 4.08, -5.42
    zylinder('chrom', 0.03, 0.014, x, OBEN - 0.001, z, seg=12, fase=0.004)
    rohr('chrom', [(x, OBEN + 0.01, z), (x, 1.235, z), (x, 1.235, -5.26), (x, 1.15, -5.26)], 0.014, seg=10, rund=0.07)
    zylinder('chrom', 0.017, 0.035, x, 1.115, -5.26, seg=10, fase=0.003)       # Strahlregler
    rohr('chrom', [(x + 0.01, 1.1, z), (x + 0.075, 1.13, z)], 0.007, seg=6)    # Hebel
    kugel('chrom', 0.011, x + 0.08, 1.133, z, seg=8, ringe=4)


def spuelzeug():
    """Schwamm (gelb, grüne Scheuerseite) und Spülmittelflasche."""
    for o in (kiste('gelb', 4.65, OBEN - 0.001, -5.335, 4.75, 0.959, -5.265, r=0.006, seg=2),
              kiste('k_gruen', 4.652, 0.959, -5.333, 4.748, 0.971, -5.267, r=0.002)):
        drehe(o, (4.7, OBEN, -5.3), 'y', 14)
    flasche(4.0, OBEN - 0.001, -5.4, mat='kn_spuel', r=0.03, h=0.21, etikett='weiss', kappe='weiss')


def handtuch():
    """Rot-weißes Handtuch über einer Stange an der Tür links der Spüle (x 3,18 … 3,42)."""
    xa, xb = 3.18, 3.42
    zs = ZF + 0.042                                                           # Stange etwa 4 cm vor der Tür
    for x in (3.17, 3.43):                                                    # zwei kleine Halter
        kiste('stahl', x - 0.008, 0.836, ZF + 0.026, x + 0.008, 0.864, zs + 0.006, r=0.002)
    rohr('stahl', [(3.16, 0.85, zs), (3.44, 0.85, zs)], 0.008, seg=8)
    kiste('waesche', xa, 0.858, zs - 0.012, xb, 0.866, zs + 0.012, r=0.002)    # über die Stange gelegt
    kiste('waesche', xa, 0.50, zs - 0.015, xb, 0.862, zs - 0.0085, r=0)         # hintere Lage (kürzer)
    kiste('waesche', xa, 0.37, zs + 0.0085, xb, 0.862, zs + 0.016, r=0)         # vordere Lage
    for y1, y2 in ((0.80, 0.85), (0.545, 0.595), (0.42, 0.47)):                # rote Streifen
        kiste('k_rot', xa - 0.001, y1, zs + 0.0075, xb + 0.001, y2, zs + 0.0185, r=0.001)


# ------------------------------------------------------------------ Backofenturm
def backofenturm():
    xa, xb = 5.9, 6.5
    kiste('k_balken', 5.92, 0, ZH, 6.48, 0.09, ZF - 0.06, r=0)               # Sockel
    kiste('k_creme', xa, 0.09, ZH, xb, 1.0, ZF, r=0)                          # unterer Korpus
    kiste('k_creme', xa, 1.0, ZH, 5.95, 1.5, ZF, r=0)                         # Seiten der Ofenöffnung
    kiste('k_creme', 6.45, 1.0, ZH, xb, 1.5, ZF, r=0)
    kiste('k_creme', 5.95, 1.0, ZH, 6.45, 1.5, -5.22, r=0)                    # Ofenrückwand (0,3 m Tiefe: z −5,22 … −4,9)
    kiste('k_creme', xa, 1.5, ZH, xb, 2.16, ZF, r=0)                          # oberer Korpus
    ofenraum()
    _front(5.93, 6.47, 0.12, 0.865, 'rechts')                                 # untere Front (Wärmefach)
    ofenrahmen()
    bedienleiste()
    obere_front()


def ofenraum():
    """Dunkler Innenraum 0,5 × 0,5 × 0,3: Auskleidung 3 mm vor den Wänden, Rost auf Schienen, Heizschlange oben."""
    d = 'dunkel'
    kiste(d, 5.953, 0.997, -5.223, 6.447, 1.003, ZF - 0.005, r=0)             # Boden
    kiste(d, 5.953, 1.497, -5.223, 6.447, 1.503, ZF - 0.005, r=0)             # Decke
    kiste(d, 5.947, 1.003, -5.223, 5.953, 1.497, ZF - 0.005, r=0)             # links, rechts
    kiste(d, 6.447, 1.003, -5.223, 6.453, 1.497, ZF - 0.005, r=0)
    kiste(d, 5.953, 1.003, -5.223, 6.447, 1.497, -5.217, r=0)                 # hinten
    for x in (5.953, 6.435):                                                  # Schienen
        kiste('stahl', x, 1.20, -5.2, x + 0.012, 1.21, -4.93, r=0)
    for i in range(6):                                                        # Rost: Querstäbe + zwei Längsstäbe
        z = -5.17 + i * 0.045
        rohr('stahl', [(5.965, 1.2175, z), (6.435, 1.2175, z)], 0.0035, seg=4)
    for x in (6.0, 6.4):
        rohr('stahl', [(x, 1.2175, -5.19), (x, 1.2175, -4.95)], 0.0035, seg=4)
    rohr('stahl', [(5.99, 1.485, -5.18), (6.41, 1.485, -5.18), (6.41, 1.485, -5.08), (5.99, 1.485, -5.08),
                   (5.99, 1.485, -4.98), (6.41, 1.485, -4.98)], 0.0055, seg=6, rund=0.03)


def ofenrahmen():
    """Schmaler Rahmen um die Tür (die Tür der App deckt x 5,93 … 6,47, y 0,99 … 1,51 ab): davor nichts."""
    m, t = 'k_fuellung', ZF + 0.014
    kiste(m, 5.9, 0.96, ZF, 6.5, 0.99, t, r=0.002)
    kiste(m, 5.9, 1.51, ZF, 6.5, 1.54, t, r=0.002)
    kiste(m, 5.9, 0.99, ZF, 5.93, 1.51, t, r=0.002)
    kiste(m, 6.47, 0.99, ZF, 6.5, 1.51, t, r=0.002)


def bedienleiste():
    """Stahlleiste mit Anzeige und vier Knebeln (Zeiger = dunkler Strich)."""
    kiste('stahl', 5.93, 1.56, ZF, 6.47, 1.80, ZF + 0.02, r=0.003)
    kiste('k_ofenglas', 6.05, 1.725, ZF + 0.016, 6.35, 1.775, ZF + 0.024, r=0.002)
    for dx in (-0.18, -0.06, 0.06, 0.18):
        x = 6.2 + dx
        rohr('chrom', [(x, 1.635, ZF + 0.014), (x, 1.635, ZF + 0.048)], 0.02, seg=12)
        kiste('dunkel', x - 0.003, 1.635, ZF + 0.047, x + 0.003, 1.656, ZF + 0.050, r=0)


def obere_front():
    kiste('k_creme', 5.93, 1.84, ZF, 6.47, 2.14, ZF + 0.02, r=0.004)
    kiste('k_kobalt', 5.95, 1.89, ZF + 0.016, 6.45, 2.09, ZF + 0.026, r=0.003)   # blaue Blende


# ------------------------------------------------------------------ Aufruf
def bau():
    _stoffe()
    sockel_korpusse()
    fronten()
    arbeitsplatte()
    becken()
    wasserhahn()
    spuelzeug()
    handtuch()
    backofenturm()
