"""Tische, Stühle, Sitzbank, Anrichte mit Samowar, Garderobe, Schirmständer, Pflanze – und das Gedeck auf dem großen Tisch."""
import math

import speisen_formen as F
from kit import bild, blatt, dreh_bild, gruppe, rohr, scheibe, schlauch, stuhl, tischtuch
from t_theke import tasse
from werkstatt import drehe, dreh, kiste, kugel, person, polster, zylinder

TISCH = (3.3, -2.25, 0.6, 0.76)
PL = (3.3, -1.92)                                                       # Teller vor dem Gast


def tischfuss(x, z, r=0.24, h=0.74):
    dreh('dunkel', [(r, 0), (r, 0.018), (r * 0.75, 0.04), (0.06, 0.075), (0.036, 0.12), (0.036, h - 0.12), (0.055, h - 0.04), (0.16, h - 0.01), (0.16, h)], x, 0, z, 22, scharf=50)


def blumenvase(x, y, z, q=1.0, saat=0):
    dreh_bild('gzhel', [(0.026 * q, 0), (0.046 * q, 0.03 * q), (0.05 * q, 0.065 * q), (0.03 * q, 0.105 * q), (0.024 * q, 0.125 * q), (0.034 * q, 0.142 * q)], x, y, z, 18)
    for i in range(7):
        a = i * 2.4 + saat; r = 0.03 + 0.035 * (i % 3) * q; hh = (0.29 - 0.03 * (i % 3) + 0.015 * (i % 2)) * q
        X, Z, Y = x + r * math.sin(a), z + r * math.cos(a), y + hh
        rohr('c_blatt', [(x + 0.01 * math.sin(a), y + 0.12 * q, z + 0.01 * math.cos(a)), (x + r * 0.5 * math.sin(a), y + hh * 0.7, z + r * 0.5 * math.cos(a)), (X, Y, Z)], 0.0028, seg=4)
        if i % 2:                                                       # Mohn
            for j in range(4):
                b = j * 1.571; kugel('c_rosa', 0.019 * q, X + 0.016 * q * math.sin(b), Y + 0.004, Z + 0.016 * q * math.cos(b), 0.75, seg=7, ringe=4)
            kugel('dunkel', 0.008 * q, X, Y + 0.017 * q, Z, seg=6, ringe=4)
        else:                                                           # Margerite, leicht zum Betrachter geneigt
            with gruppe((X, Y, Z), 28, 'x'):
                for j in range(10):
                    blatt(X, Y, Z, j * 36, 0.034 * q, 0.014 * q, 0.15, 0.2, mat='c_tuch', teile=2)
                kugel('gelb', 0.0095 * q, X, Y + 0.004, Z, 0.6, seg=8, ringe=5)
    for i in range(5):
        blatt(x, y + 0.13 * q, z, i * 72 + 20, 0.09 * q, 0.022 * q, 0.9, 0.7, mat='c_blatt', teile=3)


def besteck(art, x, y, z):
    """Liegt mit dem Griff nach Süden, 19 cm lang, Mitte x/z."""
    S = 'c_silber'
    griff = [(x, y + 0.005, z + 0.095, 0.0065), (x, y + 0.006, z + 0.05, 0.0052), (x, y + 0.006, z + 0.0, 0.0036)]
    schlauch(S, griff, seg=8, flach=0.5)
    if art == 'gabel':
        kiste(S, x - 0.011, y + 0.003, z - 0.045, x + 0.011, y + 0.0065, z + 0.003, r=0.003, seg=2)
        for i in range(4):
            u = x - 0.0098 + i * 0.0065; kiste(S, u - 0.0018, y + 0.004, z - 0.092, u + 0.0018, y + 0.0068, z - 0.043, r=0.001)
    elif art == 'messer':
        kiste(S, x - 0.009, y + 0.003, z - 0.105, x + 0.008, y + 0.0056, z + 0.002, r=0.0012)
    else:
        kugel(S, 0.017, x, y + 0.007, z - 0.028, 0.3, seg=14, ringe=6); kiste(S, x - 0.003, y + 0.004, z - 0.012, x + 0.003, y + 0.008, z + 0.004, r=0.001)


def zuckerdose(x, y, z):
    dreh_bild('gzhel', [(0.026, 0), (0.04, 0.02), (0.042, 0.045), (0.034, 0.06)], x, y, z, 16); dreh('porzellan', [(0.036, 0.059), (0.034, 0.066), (0.012, 0.076), (0, 0.077)], x, y, z, 16); kugel('buch_blau', 0.008, x, y + 0.083, z, seg=8, ringe=5)


def grosser_tisch():
    x, z, r, y = TISCH
    tischfuss(x, z, 0.28); tischtuch(x, z, r, y)
    y += 0.0015
    blumenvase(x + 0.02, y, z - 0.13, 1.1)
    scheibe('tellerrand', PL[0], y, PL[1], 0.125, seg=36)
    besteck('gabel', PL[0] - 0.165, y, PL[1] + 0.005); besteck('messer', PL[0] + 0.16, y, PL[1] + 0.005); besteck('loeffel', PL[0] + 0.205, y, PL[1] + 0.005)
    with gruppe((PL[0] - 0.255, y, PL[1] - 0.05), 14):                    # Serviette, zum Dreieck gefaltet und aufgestellt
        a, b = PL[0] - 0.255, PL[1] - 0.05
        for s in (-1, 1):
            import bmesh
            from werkstatt import fertig
            bm = bmesh.new(); vs = [bm.verts.new(p) for p in ((a - 0.055, y, b + s * 0.025), (a + 0.055, y, b + s * 0.025), (a, y + 0.1, b + s * 0.001))]
            bm.faces.new(vs if s > 0 else vs[::-1]); fertig(bm, 'c_gardine')
        kiste('c_rosa', a - 0.05, y + 0.006, b + 0.0265, a + 0.05, y + 0.012, b + 0.0275, r=0)
    zuckerdose(x - 0.2, y, z - 0.2)
    stuhl(2.5, -2.3, 90); stuhl(4.1, -2.3, -90)


def fenstertisch():
    x, z, y = 1.12, -3.3, 0.76
    tischfuss(x, z, 0.23); tischtuch(x, z, 0.42, y, falten=11); blumenvase(x - 0.05, y + 0.001, z, 0.85, 1.3); zuckerdose(x + 0.14, y + 0.001, z - 0.1)
    stuhl(1.12, -4.05, 0); stuhl(1.12, -2.55, 180)


def banktische():
    for i, z in enumerate((-3.6, -1.75)):
        x, y = 6.05, 0.76
        tischfuss(x, z, 0.23, 0.73); dreh('c_marmor', [(0.36, 0.73), (0.375, 0.735), (0.375, 0.755), (0.37, y), (0, y)], x, 0, z, 36); dreh('messing', [(0.376, 0.734), (0.379, 0.738), (0.379, 0.752), (0.376, 0.756)], x, 0, z, 36)
        stuhl(5.35, z, 90)
        if i:
            blumenvase(x, y + 0.001, z, 0.85, 2.1); zuckerdose(x - 0.13, y + 0.001, z + 0.13)
        else:                                                           # Gast: Kaffee, Zeitung, Kuchen
            tasse(x + 0.12, y + 0.001, z + 0.15); scheibe('tellerrand', x + 0.1, y + 0.001, z - 0.16, 0.095, seg=26); F.tort(x + 0.1, y + 0.008, z - 0.19, 0.8, 0)
            with gruppe((x - 0.14, y, z), 78):
                a, b = x - 0.14, z
                kiste('papier', a - 0.1, y + 0.001, b - 0.14, a + 0.1, y + 0.006, b + 0.14, r=0); bild('zeitung', (a - 0.1, y + 0.0066, b + 0.14), (a + 0.1, y + 0.0066, b + 0.14), (a + 0.1, y + 0.0066, b - 0.14), (a - 0.1, y + 0.0066, b - 0.14))
    person(6.78, -3.6, -math.pi / 2, 0.44); person(3.75, -5.2, 0)


def sitzbank():
    """Rote Lederbank an der Ostwand: x 6,58 … 7,2 · z −4,75 … −0,55, Sitz y 0,47, Lehne bis y 1,12."""
    z1, z2 = -4.75, -0.55
    kiste('c_vert_d', 6.66, 0, z1 + 0.02, 7.17, 0.3, z2 - 0.02, r=0.004); kiste('c_vert', 7.1, 0.3, z1, 7.17, 1.12, z2, r=0.004); kiste('c_vert', 7.0, 1.12, z1 - 0.02, 7.175, 1.15, z2 + 0.02, r=0.01, seg=2)
    n = 6; b = (z2 - z1) / n
    for i in range(n):
        u, v = z1 + i * b + 0.004, z1 + (i + 1) * b - 0.004
        polster('c_leder', 6.58, 0.3, u, 7.08, 0.47, v, r=0.045, wulst=0.012, fein=1); polster('c_leder', 6.97, 0.46, u, 7.1, 1.11, v, r=0.04, wulst=0.012, rippen=3, achse='z', tief=0.012, fein=1, ohne=('+x',))


def anrichte():
    """Südwand x 2,3 … 3,9 · y 0 … 0,9 · z bis −0,42: Samowar, Bubliki, Gläser."""
    x1, x2, zv, y = 2.3, 3.9, -0.42, 0.9
    kiste('c_vert', x1, 0.08, zv + 0.01, x2, y - 0.03, -0.045, r=0.005); kiste('c_vert_d', x1 + 0.03, 0, zv + 0.04, x2 - 0.03, 0.08, -0.05, r=0); kiste('c_marmor', x1 - 0.02, y - 0.03, zv - 0.015, x2 + 0.02, y, -0.042, r=0.008, seg=2)
    for i in range(3):
        u, v = x1 + 0.03 + i * 0.517, x1 + 0.03 + (i + 1) * 0.517 - 0.02
        kiste('c_vert_d', u, 0.13, zv - 0.004, v, 0.6, zv + 0.012, r=0.006); kiste('c_vert', u + 0.05, 0.18, zv - 0.012, v - 0.05, 0.55, zv, r=0.008); kiste('c_vert_d', u, 0.63, zv - 0.004, v, 0.84, zv + 0.012, r=0.006); kugel('messing', 0.014, (u + v) / 2, 0.735, zv - 0.014, seg=8, ringe=5)
    sx, sz = 3.1, -0.23
    dreh('messing', [(0.1, 0), (0.1, 0.015), (0.055, 0.03), (0.04, 0.07), (0.07, 0.1), (0.115, 0.2), (0.125, 0.31), (0.115, 0.34), (0.135, 0.35), (0.135, 0.365), (0.06, 0.385), (0.055, 0.42), (0.07, 0.43)], sx, y + 0.001, sz, 26, scharf=40)
    dreh_bild('gzhel', [(0.04, 0), (0.07, 0.02), (0.075, 0.06), (0.04, 0.09), (0.015, 0.1)], sx, y + 0.432, sz, 18); kugel('buch_blau', 0.011, sx, y + 0.54, sz, seg=8, ringe=5)
    for s in (-1, 1):
        rohr('messing', [(sx + s * 0.12, y + 0.29, sz), (sx + s * 0.18, y + 0.3, sz), (sx + s * 0.18, y + 0.21, sz), (sx + s * 0.115, y + 0.2, sz)], 0.009, rund=0.03)
    rohr('messing', [(sx, y + 0.13, sz - 0.08), (sx, y + 0.13, sz - 0.17), (sx, y + 0.1, sz - 0.175)], 0.011, seg=8, rund=0.012); rohr('messing', [(sx - 0.025, y + 0.165, sz - 0.14), (sx + 0.025, y + 0.165, sz - 0.14)], 0.005, seg=6); rohr('messing', [(sx, y + 0.135, sz - 0.14), (sx, y + 0.165, sz - 0.14)], 0.005, seg=6)
    kx, kz = 2.62, -0.23                                                # Korb mit Bubliki
    dreh('c_korb', [(0.1, 0), (0.14, 0.07), (0.15, 0.075), (0.14, 0.08), (0.1, 0.02), (0, 0.018)], kx, y + 0.001, kz, 22)
    for i, (dx, dz, h, k) in enumerate(((-0.05, 0.03, 0.05, 10), (0.055, 0.02, 0.055, -14), (0.0, -0.055, 0.06, 8), (0.0, 0.01, 0.09, 20))):
        with gruppe((kx + dx, y + h, kz + dz), k, 'z'):
            rohr('s_braun' if i % 2 else 's_teig', [(kx + dx + 0.045 * math.sin(a), y + h, kz + dz + 0.045 * math.cos(a)) for a in [q * math.pi / 7 for q in range(15)]], 0.018, seg=8)
    for i in range(4):
        dreh('glas', [(0.026, 0), (0.028, 0.004), (0.033, 0.1), (0.031, 0.102), (0.025, 0.01), (0, 0.009)], 3.46 + (i % 2) * 0.09, y + 0.001, -0.3 + (i // 2) * 0.09, 12)
    scheibe('tellerrand', 3.72, y + 0.001, -0.23, 0.095, seg=24)
    for i in range(5):
        a = i * 1.257; F.pirozhnoe(3.72 + (0.05 if i < 4 else 0) * math.sin(a), y + 0.008, -0.23 + (0.05 if i < 4 else 0) * math.cos(a), i, 0.55)


def garderobe():
    """Garderobenständer 5,6/−0,42 mit Mantel, Schal und Hut; Schirmständer 0,3/−1,78."""
    x, z = 5.6, -0.42; S = 'c_stuhl'
    rohr(S, [(x, 0.05, z), (x, 1.8, z)], 0.02, seg=10); kugel(S, 0.034, x, 1.83, z, seg=12, ringe=8)
    for i in range(4):
        a = math.radians(45 + 90 * i); s, c = math.sin(a), math.cos(a)
        rohr(S, [(x, 0.28, z), (x + s * 0.12, 0.14, z + c * 0.12), (x + s * 0.24, 0.015, z + c * 0.24)], 0.014, seg=7, rund=0.06)
        rohr(S, [(x, 1.6, z), (x + s * 0.1, 1.62, z + c * 0.1), (x + s * 0.17, 1.76, z + c * 0.17)], 0.011, seg=7, rund=0.05); kugel(S, 0.018, x + s * 0.17, 1.765, z + c * 0.17, seg=8, ringe=5)
    mx, mz = x - 0.13, z - 0.13                                          # Mantel
    dreh('c_mantel', [(0.17, 0.0), (0.165, 0.02), (0.15, 0.4), (0.145, 0.7), (0.11, 0.86), (0.05, 0.93), (0.03, 0.96)], mx, 0.72, mz, 16, scharf=70)
    for s in (-1, 1):
        schlauch('c_mantel', [(mx + s * 0.1, 1.56, mz, 0.05), (mx + s * 0.17, 1.38, mz - 0.02, 0.05), (mx + s * 0.18, 1.02, mz - 0.03, 0.045)], seg=9)
    for i in range(4):
        kugel('dunkel', 0.012, mx, 1.42 - i * 0.14, mz - 0.146 - 0.004 * i, seg=7, ringe=5)
    for dx, dz, u in ((0.075, -0.15, 1.16), (0.15, -0.135, 1.27)):                                       # Schal: zwei Enden über dem Haken
        kiste('c_rosa', x + dx - 0.034, u, z + dz - 0.012, x + dx + 0.034, 1.69, z + dz + 0.012, r=0.008, seg=2)
    kiste('c_rosa', x + 0.041, 1.68, z - 0.165, x + 0.184, 1.715, z - 0.12, r=0.012, seg=2)
    dreh('c_mantel', [(0.13, 0), (0.135, 0.008), (0.085, 0.02), (0.083, 0.09), (0.06, 0.115), (0, 0.11)], x + 0.12, 1.77, z + 0.12, 18); dreh('dunkel', [(0.0865, 0.022), (0.087, 0.024), (0.0865, 0.045), (0.085, 0.047)], x + 0.12, 1.77, z + 0.12, 18)
    ux, uz = 0.27, -1.8
    dreh('messing', [(0.09, 0), (0.1, 0.01), (0.1, 0.48), (0.106, 0.49), (0.096, 0.492), (0.092, 0.03), (0, 0.028)], ux, 0, uz, 20)
    for dx, dz, m in ((-0.03, 0.02, 'c_theke'), (0.035, -0.02, 'c_schirm')):
        dreh(m, [(0.008, 0.04), (0.03, 0.3), (0.036, 0.62), (0.012, 0.68)], ux + dx, 0.03, uz + dz, 10); rohr('c_stuhl', [(ux + dx, 0.7, uz + dz), (ux + dx, 0.86, uz + dz), (ux + dx + 0.06, 0.86, uz + dz), (ux + dx + 0.06, 0.81, uz + dz)], 0.009, seg=7, rund=0.028)


def pflanze():
    x, z = 0.42, -5.45
    dreh('c_ton', [(0.13, 0), (0.17, 0.27), (0.185, 0.27), (0.185, 0.32), (0.165, 0.32), (0.16, 0.29), (0, 0.285)], x, 0, z, 22)
    for i in range(15):
        a = i * 137.5; blatt(x + 0.03 * math.sin(a), 0.28, z + 0.03 * math.cos(a), a, 0.36 + 0.02 * (i % 5), 0.085, 1.75 - 0.09 * i, 0.5 + 0.03 * i, mat='c_blatt', teile=6)


def bau():
    grosser_tisch(); fenstertisch(); banktische(); sitzbank(); anrichte(); garderobe(); pflanze()
