"""Westwand Süd: Klavier mit Noten, Metronom und Foto, Hocker; darüber der Birkenwald."""
from kit import bild, bild_wand, blatt
from werkstatt import dreh, kiste, polster, rohr


def klavier():
    """x 0,03 … 0,78 · y 0 … 1,24 · z −1,48 … −0,05."""
    K, z1, z2 = 'w_klavier', -1.48, -0.05
    kiste(K, 0.04, 0.1, z1, 0.42, 1.21, z2, r=0.006); kiste(K, 0.035, 1.21, z1 - 0.015, 0.45, 1.24, z2 + 0.015, r=0.009, seg=2)
    kiste(K, 0.41, 0.12, z1 + 0.05, 0.435, 0.58, z2 - 0.05, r=0.006)
    for a, b in ((z1, z1 + 0.05), (z2 - 0.05, z2)):                                # Wangen und Konsolbeine
        kiste(K, 0.4, 0.58, a, 0.77, 0.79, b, r=0.02, seg=3); kiste(K, 0.68, 0.0, a + 0.002, 0.75, 0.6, b - 0.002, r=0.01); kiste(K, 0.05, 0.0, a - 0.004, 0.77, 0.09, b + 0.004, r=0.012)
    kiste(K, 0.4, 0.62, z1 + 0.045, 0.765, 0.68, z2 - 0.045, r=0.006)                 # Tastenbett
    y, a, b = 0.702, z1 + 0.07, z2 - 0.07
    kiste('w_creme', 0.55, 0.675, a, 0.745, y, b, r=0.004)
    bild('tasten', (0.7455, y + 0.0015, b), (0.7455, y + 0.0015, a), (0.548, y + 0.0015, a), (0.548, y + 0.0015, b), mat='w_glasur')
    n, br = 52, (b - a) / 52
    for i in range(n - 1):
        if i % 7 not in (1, 4):
            z = b - (i + 1) * br
            kiste(K, 0.55, y, z - 0.0065, 0.667, y + 0.012, z + 0.0065, r=0)
    kiste('w_plaid', 0.54, 0.69, a, 0.549, y + 0.014, b, r=0)                          # Filzstreifen
    kiste(K, 0.42, 0.7, z1 + 0.045, 0.545, 0.76, z2 - 0.045, r=0.01, seg=2)
    kiste(K, 0.4, 0.77, z1 + 0.03, 0.437, 1.19, z2 - 0.03, r=0.006)                     # obere Front, Notenpult
    kiste(K, 0.43, 0.885, -1.1, 0.505, 0.905, -0.43, r=0.005)
    m = -0.765
    for s, z in ((1, m - 0.105), (-1, m + 0.105)):
        kiste('papier', 0.4645, 0.905, z - 0.1, 0.468, 1.175, z + 0.1, r=0)
    bild('noten', (0.4695, 0.907, m + 0.204), (0.4695, 0.907, m - 0.204), (0.4695, 1.175, m - 0.204), (0.4695, 1.175, m + 0.204))
    for z in (m - 0.09, m + 0.09):
        rohr('messing', [(0.43, 0.17, z), (0.53, 0.15, z)], 0.007, seg=6); kiste('messing', 0.52, 0.143, z - 0.022, 0.585, 0.155, z + 0.022, r=0.005)
    # obenauf: Metronom, Topf mit Hängepflanze
    dreh('w_nuss', [(0.075, 0), (0.072, 0.02), (0.034, 0.2), (0.0, 0.225)], 0.24, 1.241, -1.22, 4, scharf=20)
    x, yy, z = 0.23, 1.241, -0.3
    dreh('w_ton', [(0.055, 0), (0.075, 0.1), (0.083, 0.1), (0.083, 0.125), (0.07, 0.125), (0.066, 0.11), (0, 0.11)], x, yy, z, 14)
    for i in range(15):
        blatt(x, yy + 0.115, z, i * 67, 0.15 + 0.03 * (i % 3), 0.045, hebung=0.9 + 0.5 * (i % 3), bogen=1.1, teile=4)
    bild_wand('birken', 'W', -0.765, 1.93, 0.88, 0.62, 0.0)


def hocker():
    """x 0,95 … 1,33 · z −1,05 … −0,48 · y 0 … 0,5."""
    polster('buch_rot', 0.95, 0.42, -1.05, 1.33, 0.51, -0.48, r=0.035, wulst=0.012, rippen=3, achse='z', tief=0.012, fein=3)
    kiste('w_klavier', 0.965, 0.35, -1.035, 1.315, 0.43, -0.495, r=0.006)
    for x in (1.0, 1.28):
        for z in (-0.995, -0.535):
            dreh('w_klavier', [(0.018, 0), (0.026, 0.1), (0.02, 0.2), (0.03, 0.352)], x, 0, z, 10)


def bau():
    klavier(); hocker()
