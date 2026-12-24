"""Damenmode – Hülle: heller Marmorboden, weiße Boiserie mit rosa Seide, Stuckdecke mit Glastonne, Sandsteinfront, Schilder, Plakate."""
from kit import *
from werkstatt import flaeche

SKX, SKZ, DECKE = 6.8, 4.8, 4.44
LEUCHTER = [(-3.6, -2.6), (3.6, -2.6), (-3.6, 3.0), (3.6, 3.0)]


def bau():
    flaeche('d_boden', X1, Z1, X2, 6.73, 0.0)
    # Einlagen aus rosa Marmor: Fries rundum und zwei Ringe ums Podium, von Messing gefasst
    for d, b, m, y in ((1.05, 0.30, 'messing', 0.0015), (1.07, 0.26, 'd_rose', 0.003)):
        a, c, e, f = IX1 + d, IZ1 + d, IX2 - d, IZ2 - d - 0.45
        for q in ((a, c, e, c + b), (a, f - b, e, f), (a, c + b, a + b, f - b), (e - b, c + b, e, f - b)):
            flaeche(m, *q, y)
    for r1, r2, m, y in ((1.13, 1.57, 'messing', 0.0045), (1.15, 1.55, 'd_rose', 0.006), (1.29, 1.41, 'k_marmor', 0.0075)):
        dreh(m, [(r2, y), (r1, y)], 0.3, 0, 0.1, 56, offen=True)
    waende(); decke()
    front((-1.5, 1.5), [(-7.8, -2.6), (2.6, 7.8)])
    for x in (-5.6, 5.6):
        saeule(x, 5.85, 0.26, DECKE)
    for x, z in LEUCHTER:
        leuchter(x, z, 3.55, H + 1.7 * math.sqrt(1 - (x / SKX) ** 2) - 0.1, 6, 0.3)
    bilder(); tuer(); fensterbank()
    teppich('laeufer', 0, 5.55, 2.6, 1.4)


def waende():
    for wand, a1, a2, teile in (('N', IX1, IX2, 11), ('O', IZ1, IZ2, 8), ('W', IZ1, IZ2, 8)):
        wandteil('d_lack', wand, a1, a2, 0, DECKE, -0.05, 0)
        if wand != 'N':
            a1 += 0.045
        wandteil('d_lack', wand, a1, a2, 0, 0.16, 0, 0.03, r=0.008)
        wandteil('d_lack', wand, a1, a2, 0.94, 1.0, 0, 0.04, r=0.012)
        wandteil('messing', wand, a1, a2, 1.0, 1.008, 0, 0.024)
        wandteil('d_lack', wand, a1, a2, 3.86, 3.92, 0, 0.035, r=0.01)
        b = (a2 - a1) / teile
        for i in range(teile):
            p, q = a1 + b * i + 0.09, a1 + b * (i + 1) - 0.09
            wandrahmen('d_lack', wand, p, q, 0.25, 0.86)
            wandteil('d_seide', wand, p + 0.03, q - 0.03, 1.17, 3.73, 0.001, 0.005)
            wandrahmen('d_lack', wand, p, q, 1.13, 3.77, 0.045, 0.026)
            wandrahmen('messing', wand, p + 0.075, q - 0.075, 1.21, 3.69, 0.01, 0.009, r=0)
            wandrahmen('d_lack', wand, p, q, 3.98, 4.12, 0.02, 0.014, r=0.004)
    for w_, a in (('O', -0.75), ('O', 2.6), ('W', 0.1), ('W', 5.3)):
        wandlampe(w_, a, 2.35)


def decke():
    for a, b, c, d in ((X1, Z1, -SKX, IZ2), (SKX, Z1, X2, IZ2), (-SKX, Z1, SKX, -SKZ), (-SKX, SKZ, SKX, IZ2)):
        flaeche('k_stuck', a, b, c, d, DECKE, unten=True)
    gesims(IX1, IZ1, IX2, IZ2, y=DECKE)
    for s, n, y1 in ((0.30, 0.16, DECKE - 0.05), (0.16, 0.0, DECKE - 0.10)):        # Rahmen des Oberlichts in zwei Stufen
        a, b, c, d = SKX + s, SKZ + s, SKX + n, SKZ + n
        for q in ((-a, -b, a, -d), (-a, d, a, b), (-a, -d, -c, d), (c, -d, a, d)):
            kiste('k_stuck', q[0], y1, q[1], q[2], H + 0.004, q[3], r=0)
    for z in (-SKZ - 0.004, SKZ + 0.004):
        kiste('messing', -SKX, DECKE - 0.104, z - 0.012, SKX, DECKE - 0.09, z + 0.012, r=0)
    for x in (-SKX - 0.004, SKX + 0.004):
        kiste('messing', x - 0.012, DECKE - 0.104, -SKZ, x + 0.012, DECKE - 0.09, SKZ, r=0)
    for x in range(-6, 7, 2):                                     # Rosetten in der Stuckdecke
        for z in (-5.72, 5.62):
            dreh('k_stuck', [(0.06, -0.05), (0.13, -0.035), (0.17, -0.04), (0.21, -0.015), (0.23, 0)], x, DECKE, z, 20)
            kugel('messing', 0.035, x, DECKE - 0.045, z, seg=10, ringe=6)
    dach(-SKX, SKX, -SKZ, SKZ, stahl='k_stuck')
    giebel(-SKZ, 1, -SKX, SKX); giebel(SKZ, -1, -SKX, SKX)


def bilder():
    N = IZ1 + 0.012
    tafel('d_plakat1', -1.45, 3.05, N, 0.95, 1.305); tafel('d_plakat2', 0.3, 3.05, N, 0.95, 1.305); tafel('d_plakat3', -6.6, 2.75, N, 0.95, 1.305)
    tafel('d_razmer', -4.0, 2.86, N, 2.3, 0.342)
    uhr(3.8, 3.2, N, 0.36)
    tafel('d_band', 0, 3.99, IZ2 - 0.002, 5.0, 0.4, 180)


def tuer():
    x, z = 6.8, IZ1
    for a, b in ((-0.66, -0.55), (0.55, 0.66)):
        kiste('d_lack', x + a, 0, z, x + b, 2.32, z + 0.07, r=0.008)
    kiste('d_lack', x - 0.7, 2.24, z, x + 0.7, 2.38, z + 0.08, r=0.01)
    kiste('d_lack', x - 0.74, 2.38, z, x + 0.74, 2.42, z + 0.11, r=0.01)
    kiste('d_lack', x - 0.55, 0.01, z, x + 0.55, 2.24, z + 0.045, r=0)
    for s in (-1, 1):
        for y1, y2 in ((0.2, 0.92), (1.08, 2.08)):
            a, b = sorted((x + s * 0.06, x + s * 0.47))
            for q in ((a, y1, b, y1 + 0.03), (a, y2 - 0.03, b, y2), (a, y1 + 0.03, a + 0.03, y2 - 0.03), (b - 0.03, y1 + 0.03, b, y2 - 0.03)):
                kiste('d_lack', q[0], q[1], z + 0.044, q[2], q[3], z + 0.06, r=0.005)
    rohr('messing', [(x + 0.44, 1.0, z + 0.045), (x + 0.44, 1.0, z + 0.1), (x + 0.33, 1.0, z + 0.1)], 0.011, seg=8, rund=0.02)
    kiste('messing', x + 0.415, 0.9, z + 0.044, x + 0.465, 1.1, z + 0.052, r=0.003)
    bild('personal', (x - 0.17, 1.6, z + 0.062), (x + 0.17, 1.6, z + 0.062), (x + 0.17, 1.7, z + 0.062), (x - 0.17, 1.7, z + 0.062))


def fensterbank():
    """Schaufenster von innen: Hüte auf Ständern, Hutschachteln, Blumen (Lagen auch in raum3d.js)."""
    y, z = 0.704, 6.36
    for x, m, b in ((-6.9, 't_beige', 't_beere'), (-3.4, 't_rosa', 't_beere'), (6.9, 't_beere', 't_schwarz')):
        dreh('messing', [(0.08, 0), (0.08, 0.01), (0.01, 0.025), (0.01, 0.28), (0.06, 0.32)], x, y, z, 14)
        hut(m, b, x, y + 0.29, z, neig=14)
    for x in (-6.2, 3.4):
        hutschachtel(x, y, z, 0.17, 0.17); hutschachtel(x + 0.01, y + 0.20, z, 0.13, 0.13, 'k_karton_r', 't_weiss')
    for x in (-4.4, 4.5):
        strauss(x, y, z, 1.35)
