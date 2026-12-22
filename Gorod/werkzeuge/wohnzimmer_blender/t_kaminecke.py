"""Ostwand: Kamin mit Sims, Kerzen, Fotos, Vase, Wintergemälde, Holzkorb, Kaminbesteck; davor der schlafende Kater; Standuhr (Gehäuse)."""
import math

from kit import bild, bild_wand, blatt, dreh_bild, gruppe, schlauch
from werkstatt import dreh, kiste, kugel, polster, rohr, zylinder

X2 = 6.4


def kamin():
    """Umbau x 5,86 … 6,4 · z −3,9 … −2,4 · Sims y 1,11 … 1,17; Öffnung z −3,6 … −2,7 · y 0,1 … 0,8; Kaminzug x 6,0 … 6,4."""
    P, xv = 'w_putz', 5.86
    kiste(P, xv, 0, -3.9, X2, 1.06, -3.6, r=0.008); kiste(P, xv, 0, -2.7, X2, 1.06, -2.4, r=0.008); kiste(P, xv, 0.8, -3.602, X2, 1.06, -2.698, r=0.006)
    for z in (-3.75, -2.55):                                                       # Pilaster
        kiste(P, xv - 0.035, 0.0, z - 0.11, xv + 0.01, 0.12, z + 0.11, r=0.006); kiste(P, xv - 0.022, 0.12, z - 0.085, xv + 0.01, 0.92, z + 0.085, r=0.006)
        for d in (-0.04, 0, 0.04):
            kiste(P, xv - 0.03, 0.16, z + d - 0.011, xv - 0.015, 0.88, z + d + 0.011, r=0.004)
        kiste(P, xv - 0.035, 0.92, z - 0.11, xv + 0.01, 1.03, z + 0.11, r=0.006)
    kiste(P, xv - 0.012, 0.86, -3.5, xv + 0.01, 1.0, -2.8, r=0.006)
    kiste(P, xv - 0.05, 1.05, -3.93, X2, 1.085, -2.37, r=0.012, seg=2)
    kiste('w_nuss', 5.77, 1.085, -3.98, X2, 1.15, -2.32, r=0.014, seg=2)              # Sims
    kiste(P, 6.0, 1.14, -3.72, X2 + 0.004, 2.752, -2.58, r=0.006)                       # Kaminzug
    # Feuerraum: Rückwand, Seiten, Decke, Boden; vorn ein schmaler Eisenrahmen
    S = 'w_schamott'
    kiste(S, 6.34, 0.08, -3.61, 6.38, 0.82, -2.69, r=0); kiste(S, xv + 0.02, 0.08, -3.612, 6.36, 0.807, -3.588, r=0); kiste(S, xv + 0.02, 0.08, -2.712, 6.36, 0.807, -2.688, r=0)
    kiste(S, xv + 0.02, 0.785, -3.6, 6.36, 0.81, -2.7, r=0); kiste(S, xv + 0.003, 0, -3.602, 6.36, 0.1, -2.698, r=0.004)
    for q in ((0.1, 0.777, -3.602, -3.578), (0.1, 0.777, -2.722, -2.698), (0.776, 0.802, -3.602, -2.698)):
        kiste('dunkel', xv - 0.01, q[0], q[2], xv + 0.02, q[1], q[3], r=0.003)
    kiste(S, 5.33, 0, -3.88, xv + 0.002, 0.024, -2.42, r=0.006)                        # Vorplatte
    for x in (5.98, 6.24):                                                            # Rost und Scheite
        rohr('dunkel', [(x, 0.15, -3.45), (x, 0.15, -2.85)], 0.01, seg=6)
    for z in (-3.4, -3.15, -2.9):
        rohr('dunkel', [(5.93, 0.1, z), (5.93, 0.2, z), (5.93, 0.152, z), (6.28, 0.152, z)], 0.009, seg=6)
    for x, y, z1, z2, dx in ((6.02, 0.215, -3.42, -2.9, 0.03), (6.2, 0.215, -3.38, -2.86, -0.02), (6.1, 0.315, -3.36, -2.95, 0.05)):
        scheit((x, y, z1), (x + dx, y + 0.015, z2), 0.055)


def scheit(p, q, r):
    rohr('w_rinde', [p, q], r, seg=8, scharf=60)


def sims():
    y = 1.151
    for z in (-3.86, -2.44):                                                          # Kerzenleuchter
        dreh('messing', [(0.05, 0), (0.052, 0.01), (0.02, 0.022), (0.012, 0.05), (0.022, 0.07), (0.012, 0.09), (0.012, 0.15), (0.032, 0.165), (0.034, 0.178), (0.014, 0.176)], 5.93, y, z, 14, scharf=50)
        zylinder('w_creme', 0.0125, 0.15, 5.93, y + 0.176, z, 10, fase=0.002)
        dreh('w_flamme', [(0.0, 0), (0.008, 0.01), (0.009, 0.018), (0.005, 0.034), (0, 0.046)], 5.93, y + 0.334, z, 8)
    for feld, z, b, h in (('foto3', -3.5, 0.15, 0.19), ('foto2', -2.8, 0.22, 0.175)):       # Aufsteller, leicht nach hinten geneigt
        with gruppe((5.9, y, z), -10, 'z'):
            kiste('messing', 5.9, y, z - b / 2 - 0.018, 5.914, y + h + 0.036, z + b / 2 + 0.018, r=0.004)
            bild(feld, (5.8985, y + 0.018, z - b / 2), (5.8985, y + 0.018, z + b / 2), (5.8985, y + 0.018 + h, z + b / 2), (5.8985, y + 0.018 + h, z - b / 2))
    x, z = 5.89, -3.15                                                                # Gschel-Vase mit Tannenzweigen und Beeren
    dreh_bild('gzhel', [(0.04, 0), (0.065, 0.03), (0.075, 0.075), (0.06, 0.12), (0.035, 0.155), (0.032, 0.175), (0.045, 0.195)], x, y, z, 18, blick=-90)
    for i in range(7):
        w = i * 51
        blatt(x, y + 0.18, z, w, 0.17, 0.03, hebung=1.2 + 0.3 * (i % 2), bogen=0.8, teile=4)
    for i in range(9):
        a = i * 0.7
        rohr('w_rinde', [(x, y + 0.18, z), (x + math.sin(a) * 0.05, y + 0.27 + 0.02 * (i % 3), z + math.cos(a) * 0.07)], 0.002, seg=4)
        kugel('rot', 0.012, x + math.sin(a) * 0.052, y + 0.275 + 0.02 * (i % 3), z + math.cos(a) * 0.073, seg=8, ringe=5)
    bild_wand('winter', 'O', -3.15, 1.98, 0.92, 0.65, 6.0)


def holz():
    """Korb mit Scheiten: Mitte x 6,08 · z −4,33, r 0,24, bis y 0,62."""
    x, z = 6.08, -4.33
    dreh('w_korb', [(0.18, 0), (0.22, 0.04), (0.235, 0.32), (0.25, 0.33), (0.25, 0.36), (0.225, 0.36), (0.215, 0.33), (0, 0.3)], x, 0, z, 18, scharf=50)
    for s in (-1, 1):
        rohr('w_korb', [(x - 0.08, 0.35, z + s * 0.235), (x - 0.08, 0.44, z + s * 0.245), (x + 0.08, 0.44, z + s * 0.245), (x + 0.08, 0.35, z + s * 0.235)], 0.012, seg=6, rund=0.05)
    for i, (dx, dz, h, n) in enumerate(((-0.1, -0.08, 0.6, 0.05), (0.06, -0.11, 0.56, -0.02), (0.1, 0.05, 0.62, -0.05), (-0.03, 0.09, 0.54, 0.03), (-0.13, 0.05, 0.5, 0.0), (0.0, -0.01, 0.58, 0.02))):
        scheit((x + dx, 0.28, z + dz), (x + dx + n, h, z + dz - n), 0.05)
        zylinder('w_eiche', 0.046, 0.003, x + dx + n, h, z + dz - n, 8, fase=0)


def besteck():
    """Ständer mit Schürhaken, Schaufel, Besen: Mitte x 6,14 · z −2,14, bis y 0,72."""
    x, z = 6.16, -2.13
    dreh('dunkel', [(0.1, 0), (0.1, 0.012), (0.02, 0.024)], x, 0, z, 16); rohr('dunkel', [(x, 0.02, z), (x, 0.72, z)], 0.008, seg=8); kugel('messing', 0.02, x, 0.735, z, seg=10, ringe=6)
    for dx, dz in ((-0.07, 0), (0.05, 0.05), (0.05, -0.05)):
        rohr('dunkel', [(x, 0.62, z), (x + dx, 0.62, z + dz)], 0.004, seg=5); rohr('dunkel', [(x + dx, 0.12, z + dz), (x + dx, 0.66, z + dz)], 0.005, seg=6); kugel('messing', 0.012, x + dx, 0.665, z + dz, seg=8, ringe=5)
    kiste('dunkel', x - 0.11, 0.05, z - 0.03, x - 0.04, 0.16, z + 0.03, r=0.006); dreh('w_korb', [(0.035, 0), (0.022, 0.1), (0.008, 0.12)], x + 0.05, 0.05, z + 0.05, 10)


def kater():
    """Kater, zusammengerollt auf einem Kissen vor dem Kamin: Mitte x 5,02 · z −3,05, r 0,27, bis y 0,26."""
    x, z = 5.02, -3.05
    polster('w_plaid', x - 0.29, 0.0, z - 0.29, x + 0.29, 0.085, z + 0.29, r=0.042, wulst=0.012, fein=4)
    y, F = 0.075, 'w_fell'
    # Rumpf als Bogen (Hinterteil im Nordosten, Kopf im Südwesten); der Schwanz liegt vor der Nase
    rumpf = []
    for i in range(15):
        t = i / 14
        a = math.radians(-20 + 235 * t)
        r = 0.056 + 0.062 * math.sin(math.pi * (0.16 + 0.72 * t)) ** 0.8
        rumpf.append((x + 0.112 * math.sin(a), y + r * 0.86, z - 0.112 * math.cos(a), r))
    a0 = math.radians(-32)
    rumpf.insert(0, (x + 0.12 * math.sin(a0), y + 0.045, z - 0.12 * math.cos(a0), 0.03))
    schlauch(F, rumpf, seg=14, flach=0.95)
    kugel(F, 0.075, x + 0.075, y + 0.06, z - 0.06, sy=0.8, seg=12, ringe=8)                 # Hinterschenkel
    kx, kz = x - 0.128, z + 0.045                                                          # Kopf
    kugel(F, 0.066, kx, y + 0.066, kz, sy=0.86, seg=16, ringe=10)
    kugel('w_creme', 0.026, kx - 0.052, y + 0.048, kz + 0.012, sy=0.75, seg=10, ringe=6)
    kugel('w_rost', 0.0065, kx - 0.077, y + 0.055, kz + 0.016, seg=6, ringe=4)
    for s in (-1, 1):                                                                     # Ohren
        with gruppe((kx, y + 0.1, kz + s * 0.036), s * 20, 'x'):
            dreh(F, [(0.027, -0.012), (0.018, 0.018), (0.0, 0.05)], kx + 0.004, y + 0.1, kz + s * 0.036, 8)
            dreh('w_creme', [(0.015, -0.004), (0.009, 0.014), (0.0, 0.034)], kx - 0.009, y + 0.1, kz + s * 0.036, 6)
        rohr('dunkel', [(kx - 0.052, y + 0.078, kz + s * 0.034), (kx - 0.06, y + 0.072, kz + s * 0.026 + 0.003), (kx - 0.062, y + 0.076, kz + s * 0.016 + 0.004)], 0.0022, seg=4)   # geschlossene Augen
        for d in (0.0, 0.01):
            rohr('w_creme', [(kx - 0.064, y + 0.045 + d, kz + 0.012 + s * 0.02), (kx - 0.075, y + 0.04 + d * 1.6, kz + 0.012 + s * 0.075)], 0.0009, seg=3)
    schwanz = [(x - 0.03, y + 0.045, z - 0.135, 0.028), (x - 0.12, y + 0.035, z - 0.15, 0.027), (x - 0.2, y + 0.032, z - 0.09, 0.025), (x - 0.232, y + 0.03, z + 0.0, 0.023), (x - 0.222, y + 0.028, z + 0.09, 0.02), (x - 0.18, y + 0.024, z + 0.15, 0.012)]
    schlauch(F, schwanz, seg=9)
    schlauch(F, [(x - 0.03, y + 0.03, z + 0.14, 0.026), (x - 0.1, y + 0.026, z + 0.145, 0.024), (x - 0.15, y + 0.024, z + 0.135, 0.022), (x - 0.165, y + 0.022, z + 0.13, 0.012)], seg=8)   # Vorderpfote


def standuhr():
    """x 6,06 … 6,4 · z −0,95 … −0,4 · y 0 … 2,2; Zifferblatt (Mitte y 1,8 · z −0,675, r 0,17) und Pendel zeichnet die App bei x 6,06."""
    N, D = 'w_nuss', 'w_nuss_dunkel'
    z1, z2, m = -0.92, -0.43, -0.675
    kiste(N, 6.05, 0, z1 - 0.03, 6.395, 0.1, z2 + 0.03, r=0.008); kiste(N, 6.075, 0.1, z1, 6.395, 0.48, z2, r=0.006); kiste(D, 6.066, 0.15, z1 + 0.07, 6.08, 0.43, z2 - 0.07, r=0.005)
    kiste(N, 6.06, 0.47, z1 - 0.02, 6.395, 0.51, z2 + 0.02, r=0.008)
    # Kasten mit offener Front (Pendelraum)
    kiste(N, 6.1, 0.5, z1 + 0.03, 6.395, 1.5, z1 + 0.09, r=0.004); kiste(N, 6.1, 0.5, z2 - 0.09, 6.395, 1.5, z2 - 0.03, r=0.004); kiste(D, 6.37, 0.5, z1 + 0.08, 6.39, 1.49, z2 - 0.08, r=0)
    kiste(N, 6.1, 1.43, z1 + 0.08, 6.38, 1.5, z2 - 0.08, r=0.004)
    for dz in (-0.09, 0.09):                                                              # Gewichte an Ketten
        rohr('messing', [(6.3, 1.44, m + dz), (6.3, 1.12 + dz, m + dz)], 0.003, seg=4); zylinder('messing', 0.026, 0.16, 6.3, 0.96 + dz, m + dz, 12)
    kiste(N, 6.055, 1.49, z1 - 0.03, 6.395, 1.54, z2 + 0.03, r=0.01, seg=2)
    kiste(N, 6.075, 1.54, z1, 6.395, 2.06, z2, r=0.005)
    with gruppe((6.0745, 1.8, m), 90, 'z'):
        dreh('messing', [(0.205, 0), (0.205, 0.008), (0.19, 0.014), (0.172, 0.008)], 6.0745, 1.8, m, 32, offen=True, scharf=50)
    kiste(N, 6.05, 2.05, z1 - 0.035, 6.395, 2.1, z2 + 0.035, r=0.012, seg=2); kiste(D, 6.11, 2.1, z1 + 0.05, 6.39, 2.15, z2 - 0.05, r=0.01, seg=2)
    dreh('messing', [(0.016, 0), (0.028, 0.02), (0.022, 0.04), (0.006, 0.056), (0, 0.075)], 6.22, 2.149, m, 12)


def bau():
    kamin(); sims(); holz(); besteck(); kater(); standuhr()
