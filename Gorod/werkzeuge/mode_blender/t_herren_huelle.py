"""Herrenmode – Hülle: Fischgrätparkett, Nussholztäfelung, blaue Wände, Glastonne über die ganze Halle, Sandsteinfront, Schilder, Bilder, Uhr."""
from kit import *
from werkstatt import flaeche

LEUCHTER = [(x, z) for x in (-5, 0, 5) for z in (-2.4, 2.4)]


def bau():
    flaeche('h_boden', X1, Z1, X2, 6.73, 0.0)
    waende()
    front((3.0, 5.0), [(-8.1, -5.0), (-4.4, -1.4), (-0.8, 2.4), (5.6, 8.1)])
    dach(X1, X2, IZ1, IZ2, abstand=2.55)
    giebel(IZ1 + 0.002, 1, X1, X2); giebel(IZ2 - 0.002, -1, X1, X2)
    gesims(IX1, IZ1, IX2, IZ2, y=H)
    for x, z in ((-4.6, 5.5), (6.4, 5.1)):
        saeule(x, z, 0.26, 4.4); kiste('k_stuck', x - 0.3, 4.4, z - 0.3, x + 0.3, H + 0.02, z + 0.3, r=0)
    for x, z in LEUCHTER:
        leuchter(x, z, 3.28, H + 1.7 * math.sqrt(1 - (x / 8.5) ** 2) - 0.08, 4, 0.2)
    bilder(); tueren(); fensterbank()


def waende():
    for wand, a1, a2, teile in (('N', IX1, IX2, 12), ('O', IZ1, IZ2, 9), ('W', IZ1, IZ2, 9)):
        wandteil('h_tapete', wand, a1, a2, 0, H, -0.05, 0)
        if wand != 'N':
            a1 += 0.055
        b = (a2 - a1) / teile
        wandteil('h_nuss', wand, a1, a2, 0, 1.1, 0, 0.02)
        wandteil('h_nuss_d', wand, a1, a2, 0, 0.17, 0.02, 0.045, r=0.008)
        wandteil('h_nuss_d', wand, a1, a2, 1.08, 1.13, 0, 0.055, r=0.012)
        wandteil('messing', wand, a1, a2, 1.13, 1.137, 0, 0.034)
        wandteil('h_nuss', wand, a1, a2, 3.98, 4.10, 0, 0.03, r=0.006); wandteil('messing', wand, a1, a2, 3.966, 3.98, 0, 0.018)
        wandteil('k_stuck', wand, a1, a2, 4.10, H - 0.12, 0, 0.012)
        for i in range(teile):
            p, q = a1 + b * i + 0.08, a1 + b * (i + 1) - 0.08
            wandrahmen('h_nuss_d', wand, p, q, 0.25, 1.0, 0.035, 0.034)
            wandteil('h_nuss', wand, p + 0.09, q - 0.09, 0.34, 0.91, 0.02, 0.032, r=0.008)
            if i:                                                  # Lisenen gliedern die blaue Wand
                m = a1 + b * i
                if i % 2 == 0:
                    wandteil('h_nuss', wand, m - 0.055, m + 0.055, 1.137, 3.966, 0, 0.026, r=0.004)
                    wandteil('h_nuss_d', wand, m - 0.075, m + 0.075, 3.84, 3.966, 0.0, 0.04, r=0.006)
    for w_, a in (('O', -1.55), ('W', 2.35), ('W', 5.6), ('N', -7.1)):
        wandlampe(w_, a, 2.3 if w_ != 'N' else 2.75)


def bilder():
    N, O, W = IZ1 + 0.028, IX2 - 0.028, IX1 + 0.028
    tafel('h_kostyumy', -5.05, 3.45, N, 1.5, 0.75); tafel('h_bryuki', -2.4, 2.75, N, 1.1, 0.55); tafel('h_rubashki', 1.6, 2.62, N, 1.2, 0.6)
    tafel('h_moskau', 1.6, 3.52, N, 1.7, 0.85); tafel('h_atelier', 6.4, 3.05, N, 1.8, 0.5); tafel('h_razmer', -4.8, 2.62, N, 1.8, 0.507)
    tafel('h_palto', O, 3.0, 0.4, 1.2, 0.6, -90); tafel('h_kassa', O, 2.55, 3.6, 1.4, 0.7, -90)
    tafel('h_krawatten', O, 2.0, 1.9, 1.1, 0.55, -90); tafel('h_moskau', O, 2.0, 5.3, 1.3, 0.65, -90)
    tafel('h_eleganz', W, 2.1, -0.5, 0.8, 1.2, 90); tafel('h_krawatten', W, 2.0, 3.1, 1.1, 0.55, 90); tafel('h_neu', W, 2.1, 1.6, 1.05, 1.4, 90)
    tafel('h_band', 4.0, 3.93, IZ2 - 0.032, 3.0, 0.407, 180)
    uhr(IX2 - 0.03, 3.6, 3.6, 0.42, -90)


def tueren():
    for x in (3.07, 4.93):                                        # offene Flügel, nach innen geschlagen
        z1, z2 = IZ2 - 0.98, IZ2 - 0.02
        for q in ((0.02, z1, 0.3, z2), (2.95, z1, 3.1, z2), (0.3, z1, 2.95, z1 + 0.11), (0.3, z2 - 0.11, 2.95, z2), (1.0, z1 + 0.11, 1.1, z2 - 0.11)):
            kiste('h_nuss_d', x - 0.025, q[0], q[1], x + 0.025, q[2], q[3], r=0.004)
        kiste('h_nuss', x - 0.012, 0.3, z1 + 0.11, x + 0.012, 1.0, z2 - 0.11, r=0)
        for y in (1.72, 2.34):
            kiste('h_nuss_d', x - 0.012, y - 0.012, z1 + 0.11, x + 0.012, y + 0.012, z2 - 0.11, r=0)
        kiste('h_nuss_d', x - 0.012, 1.1, (z1 + z2) / 2 - 0.012, x + 0.012, 2.95, (z1 + z2) / 2 + 0.012, r=0)
        for s in (-1, 1):
            rohr('messing', [(x + s * 0.02, 0.95, z1 + 0.055), (x + s * 0.075, 0.95, z1 + 0.055), (x + s * 0.075, 1.35, z1 + 0.055), (x + s * 0.02, 1.35, z1 + 0.055)], 0.011, seg=8, rund=0.03)


def fensterbank():
    y, z = 0.704, 6.36
    for x, m, b in ((-7.4, 't_braun', 't_schwarz'), (-2.2, 't_grau', 't_schwarz'), (1.6, 't_schwarz', 't_grau'), (7.3, 't_beige', 'l_braun')):
        dreh('h_nuss_d', [(0.08, 0), (0.08, 0.015), (0.014, 0.03), (0.014, 0.26), (0.06, 0.3)], x, y, z, 14); hut(m, b, x, y + 0.27, z, True, neig=12)
    for x in (-6.4, 0.2):
        koffer(x, y, z)
    for x in (-3.6, 6.3):
        strauss(x, y, z, 1.25, 'h_leder')


def koffer(x, y, z, b=0.5, h=0.34, t=0.17, mat='h_leder'):
    kiste(mat, x - b / 2, y, z - t / 2, x + b / 2, y + h, z + t / 2, r=0.02, seg=2)
    for s in (-0.15, 0.15):
        kiste('l_beige', x + s - 0.014, y - 0.002, z - t / 2 - 0.004, x + s + 0.014, y + h + 0.004, z + t / 2 + 0.004, r=0.003)
        for q in (-1, 1):
            kiste('messing', x + s - 0.02, y + h * 0.62, z + q * (t / 2 + 0.006) - 0.004, x + s + 0.02, y + h * 0.72, z + q * (t / 2 + 0.006) + 0.004, r=0.002)
    rohr('l_beige', [(x - 0.07, y + h, z), (x - 0.06, y + h + 0.045, z), (x + 0.06, y + h + 0.045, z), (x + 0.07, y + h, z)], 0.009, seg=6, rund=0.02)
