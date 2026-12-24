"""Herrenmode – Möbel und Ware. Lagen wie module/muzhskaya/raum3d_ware.js und raum3d_dinge.js (dort die Klickflächen).
Frei bleiben (die Stufen legen dort etwas ab): Regalfeld 4 in Ebene 1 und 2, zwei Krawattenhaken, Mantelstange ab 6,68, Schuhplätze,
offene Schublade, Haken, Stuhl, Mitte der Sockenschachtel, Tischflächen."""
from kit import *
from t_herren_huelle import koffer

RZ = IZ1 + 0.28


def bau():
    nordwand(); warentisch(); staender(); ostwand(); westwand(); sitzecken(); atelier()
    podium_rund(-2.5, 1.1, 0.7, 0.22); bueste()
    kasse(7.54, 3.6, -90, 'h_nuss', 'h_nuss_d')


def nordwand():
    for x1, x2 in ((-6.38, -3.7), (-3.6, -1.22)):
        nische(x1, x2, IZ1 + 0.046, 1.65, 'h_nuss', 'h_tapete', oben=1.98, holz_d='h_nuss_d', tiefe=0.5)
        stange(x1 + 0.08, x2 - 0.08, 1.65, RZ, IZ1 + 0.066)
    reihe(anzug, ['t_tweed', 't_tweed', 't_grau'], -6.28, -5.42, 1.65, RZ, abstand=0.11); reihe(anzug, ['t_streif', 't_streif', 't_blau'], -5.4, -4.6, 1.65, RZ, abstand=0.11)
    reihe(anzug, ['t_schwarz'], -4.58, -3.8, 1.65, RZ, abstand=0.11)
    reihe(hose, ['t_schwarz'], -3.5, -2.55, 1.65, RZ, abstand=0.1, guertel='l_schwarz'); reihe(hose, ['t_grau', 't_beige', 't_blau', 't_braun'], -2.5, -1.32, 1.65, RZ, abstand=0.11, guertel='l_braun')
    o, z = 2.027, IZ1 + 0.28
    for x, m, b in ((-6.0, 't_grau', 't_schwarz'), (-5.5, 't_braun', 't_schwarz'), (-3.3, 't_schwarz', 't_grau'), (-1.6, 't_beige', 'l_braun')):
        hut(m, b, x, o, z, True)
    koffer(-4.2, o, z)
    # Bibliotheksregal: Hemden oben, Pullover, Jeans unten
    regal(-0.4, 3.6, IZ1 + 0.0, 2.1, 0.42, 4, 3, 'h_nuss', 'h_nuss_d')
    ys = [0.1, 0.1 + 2 / 3 + 0.03, 0.1 + 4 / 3 + 0.03]
    zz = IZ1 + 0.235
    for j in range(4):
        x = -0.4 + 4.0 * (j + 0.5) / 4
        for s in (-0.31, 0.0, 0.31):
            stapel([('t_weiss', 't_hellblau')[j % 2]], x + s, ys[2], zz, n=6 if s else 7, b=0.28, t=0.34, h=0.045, kragen=True)
            if j < 3:
                stapel([('s_gruen', 's_grau')[j % 2]], x + s, ys[1], zz, n=4 if s else 5, b=0.28, t=0.34, h=0.07)
                stapel(['t_jeans'], x + s, ys[0], zz, n=6 if s else 5, b=0.28, t=0.34, h=0.055)


def warentisch():
    x, z, h = 0.7, 0.4, 0.85
    holztisch(x, z, 2.2, 1.0, h, 'h_nuss', 'h_nuss_d', 3)
    sx, sz = -0.15, 0.35                                         # Krawattenständer
    dreh('h_nuss_d', [(0.13, 0), (0.135, 0.01), (0.12, 0.03), (0.03, 0.045)], sx, h, sz, 24)
    dreh('messing', [(0.012, 0.04), (0.012, 0.535), (0.17, 0.52), (0.172, 0.532), (0.03, 0.545), (0.02, 0.57), (0, 0.585)], sx, h, sz, 24, scharf=40)
    for i, m in enumerate(('t_rot', 't_streif', 't_gruen', 't_rot', 't_blau', 't_schwarz')):
        a = i * PI / 4
        krawatte(m, sx + 0.165 * math.sin(a), h + 0.52, sz + 0.165 * math.cos(a), math.degrees(a))
    for gx, gz, g, m in ((0.33, 0.02, 20, 'l_braun'), (0.52, 0.17, -30, 'l_braun'), (0.45, 0.55, 40, 'l_braun'), (0.30, 0.72, 0, 'l_schwarz')):
        guertel_rolle(m, gx, h, gz, g)
    bx, bz = x + 0.5, z - 0.22                                    # offene Schachtel mit Socken
    for q in ((-0.22, -0.16, 0.22, -0.148), (-0.22, 0.148, 0.22, 0.16), (-0.22, -0.148, -0.208, 0.148), (0.208, -0.148, 0.22, 0.148)):
        kiste('h_eiche', bx + q[0], h, bz + q[1], bx + q[2], h + 0.1, bz + q[3], r=0.002)
    kiste('k_leinen', bx - 0.208, h, bz - 0.148, bx + 0.208, h + 0.012, bz + 0.148, r=0)
    for sx_ in (-0.155, 0.155):
        for sz_ in (-0.09, 0.0, 0.09):
            schlauch('s_schwarz', [(bx + sx_ - 0.045, h + 0.055, bz + sz_, 0.034), (bx + sx_ + 0.04, h + 0.055, bz + sz_, 0.038), (bx + sx_ + 0.047, h + 0.055, bz + sz_, 0.03)], seg=8)
            schlauch('s_schwarz', [(bx + sx_ - 0.02, h + 0.055, bz + sz_, 0.041), (bx + sx_ + 0.012, h + 0.055, bz + sz_, 0.041)], seg=8)
    with gruppe((x + 0.45, 0, z + 0.3), 20):                      # roter Schal mit Fransen
        a, c = x + 0.45, z + 0.3
        kiste('s_rot', a - 0.26, h, c - 0.085, a + 0.2, h + 0.025, c + 0.085, r=0.01, seg=2); kiste('s_rot', a - 0.2, h + 0.025, c - 0.08, a + 0.21, h + 0.05, c + 0.08, r=0.01, seg=2)
        for i in range(10):
            kiste('s_rot', a - 0.31, h + 0.002, c - 0.08 + i * 0.0165, a - 0.255, h + 0.01, c - 0.071 + i * 0.0165, r=0)
    mx, mz = x + 0.85, z + 0.18                                   # graue Strickmütze
    dreh('s_grau', [(0.098, 0), (0.106, 0.012), (0.106, 0.05), (0.096, 0.058), (0.1, 0.085), (0.085, 0.13), (0.045, 0.158), (0, 0.165)], mx, h, mz, 20, scharf=60)
    kugel('s_weiss', 0.032, mx, h + 0.182, mz, seg=10, ringe=6)
    preisschild('h_preis', x - 0.45, h, z + 0.42)


def staender():
    x1, x2, z, y = 4.6, 7.1, 0.4, 1.65
    stange(x1, x2, y, z)
    for x in (x1 + 0.05, x2 - 0.05):
        dreh('messing', [(0.03, 0.05), (0.018, 0.08), (0.0135, 0.12), (0.0135, y)], x, 0, z, 10)
        kiste('h_nuss_d', x - 0.035, 0.02, z - 0.28, x + 0.035, 0.06, z + 0.28, r=0.01, seg=2)
        for s in (-0.24, 0.24):
            kugel('messing', 0.022, x, 0.022, z + s, seg=8, ringe=5)
    rohr('messing', [(x1 + 0.05, 0.3, z), (x2 - 0.05, 0.3, z)], 0.01, seg=6)
    herrenmantel = lambda m, a, b, c: mantel(m, a, b, c, damen=False)
    reihe(herrenmantel, ['t_beige', 't_beige', 't_grau', 't_schwarz', 't_braun'], x1 + 0.1, 5.8, y, z, abstand=0.12)
    reihe(jacke, ['t_gruen'], 5.86, 6.66, y, z, abstand=0.12)


def ostwand():
    w0, W, HH, T = 0.4, 1.4, 1.3, 0.34
    with gruppe((IX2, 0, w0), -90):                               # Schuhregal mit Schrägfächern
        x, z = IX2, w0 + 0.055
        for s in (-1, 1):
            a = x + s * (W / 2 - 0.0125)
            kiste('h_nuss', a - 0.0125, 0, z, a + 0.0125, HH, z + T, r=0.003)
        kiste('h_nuss_d', x - W / 2, 0.08, z, x + W / 2, HH, z + 0.015, r=0); kiste('h_nuss_d', x - W / 2 + 0.026, 0, z + 0.016, x + W / 2 - 0.026, 0.08, z + T - 0.02, r=0)
        kiste('h_nuss', x - W / 2 - 0.02, HH, z, x + W / 2 + 0.02, HH + 0.03, z + T + 0.03, r=0.008)
        z -= 0.055                                                # Bretter und Plätze genau wie M.schuhregal
        for i in range(4):
            yf = 0.14 + 1.10 * i / 4 + 0.099
            with gruppe((x, yf, z + T / 2), math.degrees(0.14), 'x'):
                kiste('h_nuss', x - W / 2 + 0.026, yf - 0.018, z + 0.075, x + W / 2 - 0.026, yf, z + T, r=0.003)
                kiste('messing', x - W / 2 + 0.026, yf, z + T - 0.014, x + W / 2 - 0.026, yf + 0.022, z + T - 0.004, r=0.002)
                for j in range(4):
                    n = 4 * i + j
                    if n >= 13 or (n % 3 == 2 and n > 5):
                        continue
                    paar('halb', ('l_schwarz', 'l_braun', 'l_schwarz', 'l_schwarz', 'l_braun', 'l_schwarz', 'l_braun', 'l_schwarz', 'l_schwarz', 'l_braun')[n % 10],
                         x - W / 2 + 0.025 + 1.35 * (j + 0.5) / 4, yf + 0.001, z + T / 2 + 0.01, 0, 0.055)
    schachtel(8.2, 1.331, 0.05, 0.34, 0.12, 0.22, -90, 'h_tapete', 'h_nuss_d'); schachtel(8.2, 1.331, 0.78, 0.34, 0.12, 0.22, -84, 'h_tapete', 'h_nuss_d')


def westwand():
    for z, s in ((-5.85, 1), (-4.7, -1)):
        kabine(-7.89, z, 90, 'h_nuss', 'h_nuss_d', 'h_tapete', s)
    cx, cz = IX1 + 0.3, 1.7                                       # Kommode, oberste Schublade 0,22 offen
    with gruppe((cx, 0, cz), 90):
        x, z = cx, cz
        for s in (-1, 1):
            a = x + s * 0.635
            kiste('h_nuss', a - 0.015, 0.05, z - 0.24, a + 0.015, 0.82, z + 0.27, r=0.003)
        kiste('h_nuss_d', x - 0.62, 0.05, z - 0.24, x + 0.62, 0.82, z - 0.22, r=0); kiste('h_nuss_d', x - 0.62, 0.53, z - 0.22, x + 0.62, 0.55, z + 0.265, r=0)
        kiste('h_nuss_d', x - 0.66, 0, z - 0.24, x + 0.66, 0.05, z + 0.285, r=0.006)
        kiste('h_nuss_d', x - 0.62, 0.80, z - 0.22, x + 0.62, 0.819, z + 0.265, r=0)
        kiste('k_marmor', x - 0.68, 0.82, z - 0.245, x + 0.68, 0.855, z + 0.29, r=0.008, seg=2)
        def lade(y1, y2, zv):
            kiste('h_nuss', x - 0.612, y1, zv - 0.02, x + 0.612, y2, zv, r=0.004); wm = (y1 + y2) / 2
            for q in ((-0.56, y1 + 0.03, 0.56, y1 + 0.045), (-0.56, y2 - 0.045, 0.56, y2 - 0.03)):
                kiste('h_nuss_d', x + q[0], q[1], zv - 0.002, x + q[2], q[3], zv + 0.006, r=0)
            for s in (-0.32, 0.32):
                kiste('messing', x + s - 0.05, wm - 0.014, zv - 0.001, x + s + 0.05, wm + 0.02, zv + 0.004, r=0.001)
                rohr('messing', [(x + s - 0.035, wm + 0.008, zv), (x + s - 0.033, wm - 0.012, zv + 0.022), (x + s + 0.033, wm - 0.012, zv + 0.022), (x + s + 0.035, wm + 0.008, zv)], 0.005, seg=6, rund=0.01)
        lade(0.07, 0.29, z + 0.285); lade(0.305, 0.525, z + 0.285); lade(0.56, 0.785, z + 0.505)
        for s in (-1, 1):
            kiste('h_eiche', x + s * 0.60 - 0.008, 0.565, z - 0.2, x + s * 0.60 + 0.008, 0.76, z + 0.484, r=0)
        kiste('h_eiche', x - 0.592, 0.592, z - 0.2, x + 0.592, 0.606, z + 0.484, r=0)
        hut('t_braun', 't_schwarz', x - 0.4, 0.855, z, True)
        kugelx = x + 0.42
        dreh('messing', [(0.07, 0), (0.07, 0.01), (0.012, 0.03), (0.012, 0.3), (0.0, 0.31)], kugelx, 0.855, z, 14)
        schlauch('h_nuss_d', [(kugelx - 0.1, 1.14, z, 0.012), (kugelx, 1.165, z, 0.016), (kugelx + 0.1, 1.14, z, 0.012)], seg=8)
        for i, m in enumerate(('t_blau', 't_gruen', 't_grau')):
            krawatte(m, kugelx - 0.065 + 0.065 * i, 1.15, z + 0.018, 0, 0.26)
    sx, sz = -7.3, -1.35                                          # Stuhl, Sitz 0,46
    with gruppe((sx, 0, sz), 90 - 14.3):
        polster('h_leder', sx - 0.2, 0.425, sz - 0.18, sx + 0.2, 0.46, sz + 0.2, r=0.014, wulst=0.0); kiste('h_nuss_d', sx - 0.215, 0.38, sz - 0.2, sx + 0.215, 0.428, sz + 0.215, r=0.006)
        for a in (-0.19, 0.19):
            dreh('h_nuss_d', [(0.012, 0), (0.019, 0.1), (0.024, 0.32), (0.018, 0.39)], sx + a, 0, sz + 0.19, 8)
            rohr('h_nuss_d', [(sx + a, 0, sz - 0.23), (sx + a, 0.42, sz - 0.19), (sx + a, 0.98, sz - 0.26)], 0.017, seg=8)
        for y in (0.64, 0.92):
            kiste('h_nuss_d', sx - 0.19, y - 0.035, sz - 0.232 - (y - 0.6) * 0.07, sx + 0.19, y + 0.035, sz - 0.21 - (y - 0.6) * 0.07, r=0.005)
        for i in range(4):
            a = sx - 0.12 + i * 0.08
            rohr('h_nuss_d', [(a, 0.67, sz - 0.222), (a, 0.89, sz - 0.24)], 0.009, seg=6)
    hz = -3.55                                                    # Hakenleiste
    kiste('h_nuss_d', IX1, 1.62, hz - 0.37, IX1 + 0.03, 1.75, hz + 0.37, r=0.01, seg=2)
    for d in (-0.22, 0.22):
        rohr('messing', [(IX1 + 0.03, 1.68, hz + d), (IX1 + 0.1, 1.665, hz + d), (IX1 + 0.13, 1.7, hz + d)], 0.009, seg=8, rund=0.02); kugel('messing', 0.017, IX1 + 0.13, 1.707, hz + d, seg=8, ringe=6)
    x, z, h = -8.0, -0.2, 1.8                                     # Garderobenständer
    dreh('h_nuss_d', [(0.2, 0), (0.2, 0.03), (0.14, 0.05), (0.05, 0.12), (0.032, 0.2), (0.028, 0.7), (0.038, 0.75), (0.026, 0.8), (0.026, h - 0.1), (0.04, h - 0.06), (0.04, h - 0.03), (0.02, h), (0, h + 0.03)], x, 0, z, 16)
    for i in range(6):
        a = i * PI / 3 + (0.3 if i % 2 else 0)
        y, c, s = h - 0.2 - (i % 2) * 0.17, math.cos(a), math.sin(a)
        rohr('messing', [(x, y, z), (x + c * 0.08, y + 0.02, z + s * 0.08), (x + c * 0.18, y + 0.05, z + s * 0.18), (x + c * 0.2, y + 0.12, z + s * 0.2)], 0.011, seg=6, rund=0.03); kugel('messing', 0.018, x + c * 0.2, y + 0.125, z + s * 0.2, seg=8, ringe=5)
    hut('t_grau', 't_schwarz', x, h - 0.02, z, True)


def sitzecken():
    for (cx, cz, b, t, S) in ((-6.65, 4.65, 3.0, 2.0, ((-7.6, 4.6, 98.6), (-5.7, 4.7, -84.3))), (-2.3, -4.1, 2.9, 1.9, ((-3.2, -4.1, 90), (-1.4, -4.1, -90)))):
        teppich('orient_h', cx, cz, b, t)
        for x, z, g in S:
            sessel(x, z, g, 'h_leder', 'h_leder_d')
        rundtisch(cx, cz, 0.275, 0.5, 'k_marmor', 'h_nuss_d')
        for i, (f, g) in enumerate((('heft_STIL', 16), ('heft_GUM', -14))):
            with gruppe((cx, 0, cz), g):
                kiste('k_karton', cx - 0.1, 0.5 + i * 0.009, cz - 0.135, cx + 0.1, 0.508 + i * 0.009, cz + 0.135, r=0)
                flach(f, cx, 0.5088 + i * 0.009, cz, 0.196, 0.265)
    palme(-8.0, 5.85, 1.5)


def bueste():
    x, z = -4.9, 1.9
    with gruppe((x, 0, z), 23):
        dreh('h_nuss_d', [(0.22, 0), (0.22, 0.025), (0.08, 0.06), (0.03, 0.12), (0.024, 0.45), (0.034, 0.5), (0.024, 0.55), (0.024, 0.86)], x, 0, z, 16)
        sakko('t_braun', x, 1.64, z, 't_blau', haken=False)
        dreh('k_leinen', [(0.056, -0.13), (0.052, -0.05), (0.056, -0.02), (0.04, -0.012)], x, 1.64, z, 16); dreh('h_nuss_d', [(0.05, -0.02), (0.045, 0.0), (0.012, 0.015), (0.02, 0.04), (0, 0.06)], x, 1.64, z, 12)


def atelier():
    regal(4.6, 8.3, IZ1 + 0.0, 2.2, 0.45, 3, 3, 'h_nuss', 'h_nuss_d')
    stoffe = ['t_tweed', 't_streif', 't_grau', 't_braun', 't_schwarz', 't_beige', 't_blau']
    n = 0
    for e, y in enumerate((0.1, 0.8 + 0.03, 1.5 + 0.03)):
        for j in range(3):
            mx = 4.615 + 3.67 * (j + 0.5) / 3
            for reihe_, anz in enumerate((5, 4, 3) if (e + j) % 2 else (5, 4)):
                for i in range(anz):
                    ballen(stoffe[(n * 3 + e) % 7], mx + (i - (anz - 1) / 2) * 0.205, y + reihe_ * 0.168, IZ1 + 0.03, IZ1 + 0.43 + 0.02 * ((n * 7) % 3), 0.093)
                    n += 1
    ax, az, h = 6.35, -4.3, 0.92
    holztisch(ax, az, 2.6, 1.1, h, 'h_eiche', 'h_nuss_d', 3)
    sx, sz = ax - 0.9, az + 0.25                                  # Schneiderschere
    with gruppe((sx, 0, sz), 34):
        for s in (-1, 1):
            with gruppe((sx, 0, sz), s * 6):
                kiste('chrom', sx - 0.009, h + 0.003 + 0.004 * (s > 0), sz, sx + 0.009, h + 0.007 + 0.004 * (s > 0), sz + 0.24, r=0)
            c = sx + s * 0.045
            rohr('k_eisen', [(c + 0.036 * math.sin(i * PI / 7), h + 0.01, sz - 0.075 + 0.05 * math.cos(i * PI / 7)) for i in range(15)], 0.008, seg=6)
    flach('massband', ax + 0.15, h + 0.002, az - 0.35, 1.0, 0.046, 4.6)
    kiste('k_glasur', ax - 0.45, h, az + 0.3, ax - 0.38, h + 0.01, az + 0.34, r=0.003)   # Schneiderkreide
    tx, tz = IX2 - 0.35, -3.55                                    # Nähmaschine auf dem Tritt-Tisch, Blick nach Westen
    with gruppe((tx, 0, tz), -90):
        x, z, y = tx, tz, 0.78
        kiste('h_nuss', x - 0.68, y - 0.035, z - 0.25, x + 0.475, y, z + 0.25, r=0.008, seg=2); kiste('h_nuss_d', x - 0.62, y - 0.13, z - 0.2, x - 0.36, y - 0.035, z + 0.22, r=0.004); kugel('messing', 0.012, x - 0.49, y - 0.08, z + 0.228, seg=8, ringe=5)
        for a in (-0.55, 0.38):
            for s in (-1, 1):
                rohr('k_eisen', [(x + a, y - 0.036, z + s * 0.17), (x + a, 0.42, z + s * 0.05), (x + a, 0.05, z + s * 0.22)], 0.014, seg=6, rund=0.1)
            rohr('k_eisen', [(x + a, 0.02, z - 0.23), (x + a, 0.02, z + 0.23)], 0.016, seg=6)
            rohr('k_eisen', [(x + a, 0.42 + 0.09 * math.cos(i * PI / 8), z + 0.09 * math.sin(i * PI / 8)) for i in range(17)], 0.008, seg=5)
        rohr('k_eisen', [(x - 0.55, 0.3, z), (x + 0.38, 0.3, z)], 0.012, seg=6); kiste('k_eisen', x - 0.25, 0.06, z - 0.1, x + 0.15, 0.08, z + 0.14, r=0.004)
        kiste('h_eiche', x - 0.24, y, z - 0.11, x + 0.24, y + 0.035, z + 0.1, r=0.008)
        kiste('k_eisen', x - 0.225, y + 0.035, z - 0.1, x + 0.225, y + 0.05, z + 0.09, r=0.004)
        schlauch('k_eisen', [(x + 0.17, y + 0.045, z - 0.02, 0.05), (x + 0.165, y + 0.12, z - 0.02, 0.036), (x + 0.15, y + 0.21, z - 0.02, 0.043), (x + 0.08, y + 0.245, z - 0.02, 0.042), (x - 0.1, y + 0.24, z - 0.02, 0.034), (x - 0.18, y + 0.235, z - 0.02, 0.04), (x - 0.2, y + 0.232, z - 0.02, 0.03)], seg=12)
        kiste('k_eisen', x - 0.205, y + 0.13, z - 0.05, x - 0.145, y + 0.25, z + 0.01, r=0.012, seg=2)
        rohr('chrom', [(x - 0.175, y + 0.135, z - 0.02), (x - 0.175, y + 0.052, z - 0.02)], 0.005, seg=6)
        with gruppe((x + 0.215, y + 0.215, z - 0.02), -90, 'z'):
            dreh('messing', [(0.03, 0), (0.065, 0.004), (0.07, 0.014), (0.06, 0.02), (0.012, 0.016), (0, 0.022)], x + 0.215, y + 0.215, z - 0.02, 20)
        bild('naeh', (x - 0.08, y + 0.224, z + 0.0225), (x + 0.06, y + 0.224, z + 0.0225), (x + 0.06, y + 0.259, z + 0.0225), (x - 0.08, y + 0.259, z + 0.0225))
        dreh('t_rot', [(0.018, 0), (0.018, 0.04)], x + 0.05, y + 0.285, z - 0.02, 10)
    for i, m in enumerate(('t_rot', 't_blau', 't_gelb', 't_gruen', 't_weiss', 't_schwarz')):
        a, c = IX2 - 0.5 + (i % 3) * 0.1, -4.13 + (i // 3) * 0.075
        dreh(m, [(0.027, 0.006), (0.027, 0.05)], a, 0.78, c, 12, offen=True)
        for q in (0, 0.05):
            dreh('h_eiche', [(0.03, q), (0.031, q + 0.006), (0, q + 0.007)], a, 0.78, c, 12)
    x, z = 4.95, -3.55                                            # Schneiderbüste
    with gruppe((x, 0, z), 28):
        for i in range(3):
            a = i * 2 * PI / 3
            rohr('h_nuss_d', [(x, 0.2, z), (x + 0.12 * math.sin(a), 0.12, z + 0.12 * math.cos(a)), (x + 0.24 * math.sin(a), 0.015, z + 0.24 * math.cos(a))], 0.015, seg=7, rund=0.05)
        dreh('h_nuss_d', [(0.03, 0.18), (0.02, 0.25), (0.018, 0.86)], x, 0, z, 10)
        F = Huelle(x, 1.56, z, [(-0.72, 0.13, 0.09, 0), (-0.66, 0.165, 0.115, 0), (-0.52, 0.15, 0.105, 0), (-0.42, 0.142, 0.1, 0), (-0.26, 0.172, 0.12, 0), (-0.16, 0.178, 0.105, 0), (-0.11, 0.15, 0.08, 0), (-0.08, 0.08, 0.06, 0), (0.0, 0.055, 0.055, 0)], 22)
        F.bau('k_leinen'); F.auflage('k_eisen', [(-0.66, -0.003, 0.003), (-0.4, -0.003, 0.003), (-0.1, -0.003, 0.003)], 0.003, 1)
        dreh('h_nuss_d', [(0.056, 0), (0.056, 0.012), (0.015, 0.025), (0.022, 0.05), (0, 0.065)], x, 1.56, z, 14)
        for s in (-1, 1):
            F.auflage('t_gelb', [(-0.45, s * 0.05 - 0.011, s * 0.05 + 0.011), (-0.25, s * 0.06 - 0.011, s * 0.06 + 0.011), (-0.09, s * 0.055 - 0.011, s * 0.055 + 0.011)], 0.006, 1)
