"""Teil der Küche: Kochinsel mit Fronten, Arbeitsplatte, Kochfeld, Knebeln, Dunstabzugshaube, zwei Hängelampen und Läufer.

Lage und Maße wie im JS (module/kukhnya/kueche_masse.js: INSEL, HERD, TOP; kueche_moebel.js Z. 212–241):
Insel x 3,1 … 5,5, z −3,1 … −2,1; Platte 1,1 m tief, Oberkante 0,92 (darauf stellt die App Töpfe, Brett, Waage);
Herd bei x 4,3, z −2,6; Läufer 2,3 × 0,72 m bei 4,3 / −3,58 (dort steht Vera).
Eigene Materialien: keine (k_kobalt, k_kobalt_dunkel, k_platte, k_kochfeld, k_kochzone, k_gold, k_creme, k_lampe, k_laeufer,
dazu holz_dunkel, stahl, dunkel, weiss aus der Werkstatt).
"""
from werkstatt import *

# Maße (App-Koordinaten, Meter)
X1, X2, Z1, Z2 = 3.1, 5.5, -3.1, -2.1
MX, MZ = (X1 + X2) / 2, (Z1 + Z2) / 2
LEN = X2 - X1
TOP = 0.92
HX, HZ = 4.3, -2.6                       # Mitte des Kochfelds / der Haube


def sockel():
    """Dunkler Sockel unter dem Korpus (steckt 1 cm im Korpus)."""
    kiste('holz_dunkel', X1 + 0.05, 0, Z1 + 0.1, X2 - 0.05, 0.1, Z2 - 0.1, r=0)


def korpus():
    """Kobaltblauer Korpus (etwas dunkler als die Fronten)."""
    kiste('k_kobalt_dunkel', X1, 0.09, Z1, X2, 0.88, Z2, r=0)


def front(richtung, a, b, y, w, h, knopf):
    """Front auf einer Seite des Korpus: richtung 's'/'n'/'w'/'e' = wohin sie zeigt, a = Mitte entlang der Fläche,
    b = Lage der Korpuskante, y = Unterkante, w/h = Breite/Höhe. Platte 2,4 cm, aufgesetztes Feld 1,4 cm, Knopf."""
    nx = {'e': 1, 'w': -1}.get(richtung, 0)
    nz = {'s': 1, 'n': -1}.get(richtung, 0)
    n = nx or nz

    def box(mat, hb, d0, d1, y0, y1, r=0.0):
        d0, d1 = b + n * d0, b + n * d1
        if nx:
            kiste(mat, d0, y0, a - hb, d1, y1, a + hb, r=r)
        else:
            kiste(mat, a - hb, y0, d0, a + hb, y1, d1, r=r)
    box('k_kobalt', w / 2, -0.002, 0.024, y, y + h, r=0.003)
    box('k_kobalt', (w - 0.11) / 2, 0.022, 0.036, y + 0.055, y + h - 0.055)
    da = w * 0.38 * (-1 if richtung in ('n', 'e') else 1)
    ky = y + h * 0.7 if h > 0.3 else y + h * 0.5
    d = b + n * 0.045
    kx, kz = (d, a + da) if nx else (a + da, d)
    kugel(knopf, 0.016, kx, ky, kz, seg=8, ringe=6)


def fronten():
    """Süden: oben vier Schubladen (goldene Knöpfe), unten vier Türen; Norden drei Türen; West und Ost je eine."""
    for i in range(4):
        x = X1 + (i + 0.5) * LEN / 4
        front('s', x, Z2, 0.62, LEN / 4 - 0.03, 0.24, 'k_gold')
        front('s', x, Z2, 0.12, LEN / 4 - 0.03, 0.47, 'k_creme')
    for i in range(3):
        front('n', X1 + (i + 0.5) * LEN / 3, Z1, 0.12, LEN / 3 - 0.03, 0.74, 'k_creme')
    front('w', MZ, X1, 0.12, 0.92, 0.74, 'k_creme')
    front('e', MZ, X2, 0.12, 0.92, 0.74, 'k_creme')


def platte():
    """Arbeitsplatte 1,1 m tief (5 cm Überstand rundum), Oberkante genau 0,92."""
    kiste('k_platte', X1 - 0.05, TOP - 0.05, Z1 - 0.05, X2 + 0.05, TOP, Z2 + 0.05, r=0.004)


def kochfeld():
    """Glaskeramik-Kochfeld 0,62 × 0,54, vier Kochzonen mit Ring, vier Knebel an der Südkante."""
    kiste('k_kochfeld', HX - 0.31, TOP - 0.005, HZ - 0.27, HX + 0.31, TOP + 0.008, HZ + 0.27, r=0.002)
    y = TOP + 0.008
    for dx, dz, r in ((-0.16, -0.14, 0.085), (0.2, -0.14, 0.1), (-0.16, 0.13, 0.065), (0.2, 0.13, 0.075)):
        dreh('k_kochzone', [(r, 0), (r, 0.0025), (0, 0.0025)], HX + dx, y, HZ + dz, 16, offen=True)
        dreh('k_kochfeld', [(r - 0.012, 0), (r - 0.012, 0.004), (0, 0.004)], HX + dx, y, HZ + dz, 16, offen=True)
    for dx in (-0.2, -0.07, 0.07, 0.2):
        zylinder('stahl', 0.016, 0.022, HX + dx, y, HZ + 0.23, seg=10, fase=0.002)
        kiste('dunkel', HX + dx - 0.002, y + 0.022, HZ + 0.23, HX + dx + 0.002, y + 0.0235, HZ + 0.25, r=0)   # Strich


def haube():
    """Dunstabzugshaube: Pyramidenstumpf (cremefarben, unten 0,62 Eckradius → 0,88 Kantenlänge), kobaltblaues Band,
    Kamin bis zur Decke, Stahl-Unterseite mit leuchtender Fläche."""
    y0, h, r0, r1 = 1.84, 0.22, 0.62, 0.21
    haube_ob = dreh('k_creme', [(r0, 0), (r1, h), (0, h)], HX, y0, HZ, 4)
    drehe(haube_ob, (HX, y0, HZ), 'y', 45)
    bh = 0.04                                                              # Band am unteren Rand, 4 mm proud
    rb = lambda t: r0 - (r0 - r1) * t / h + 0.005
    band = dreh('k_kobalt', [(rb(0), 0), (rb(bh), bh)], HX, y0, HZ, 4, offen=True)
    drehe(band, (HX, y0, HZ), 'y', 45)
    kiste('k_creme', HX - 0.15, 2.0, HZ - 0.15, HX + 0.15, 2.7, HZ + 0.15, r=0)                 # Kamin
    kiste('stahl', HX - 0.43, 1.832, HZ - 0.43, HX + 0.43, 1.845, HZ + 0.43, r=0.004)         # Unterseite
    kiste('k_lampe', HX - 0.2, 1.828, HZ - 0.2, HX + 0.2, 1.834, HZ + 0.2, r=0)               # Licht


def haengelampe(x):
    """Hängelampe: Kabel von der Decke, kobaltblauer Schirm (innen weiß), Glühbirne."""
    kiste('dunkel', x - 0.006, 1.98, HZ - 0.006, x + 0.006, 2.7, HZ + 0.006, r=0)
    # Schirm: Außenseite blau, Innenseite weiß (Profil umgekehrt = Fläche zeigt nach innen)
    dreh('k_kobalt', [(0.2, 0), (0.2, 0.012), (0.05, 0.17)], x, 1.8, HZ, 14, offen=True)
    dreh('weiss', [(0.045, 0.168), (0.195, 0.012), (0.195, 0.002)], x, 1.8, HZ, 14, offen=True)
    zylinder('dunkel', 0.04, 0.03, x, 1.965, HZ, seg=8, fase=0.004)                            # Fassung
    kugel('k_lampe', 0.05, x, 1.77, HZ, seg=10, ringe=6)                                       # Birne


def laeufer_vor_insel():
    """Läufer 2,3 × 0,72 m vor der Insel (x 3,15 … 5,45, z −3,94 … −3,22), dort steht Vera."""
    laeufer('k_laeufer', 4.3 - 1.15, -3.58 - 0.36, 4.3 + 1.15, -3.58 + 0.36, y=0.002)


def bau():
    sockel()
    korpus()
    fronten()
    platte()
    kochfeld()
    haube()
    haengelampe(3.45)
    haengelampe(5.15)
    laeufer_vor_insel()
