"""Damenmode – Möbel und Ware. Lagen wie module/zhenskaya/raum3d.js (dort die Klickflächen)."""
from kit import *

RZ = IZ1 + 0.3


def bau():
    nordwand(); ostwand(); westwand(); mitte(); vorn()


def nordwand():
    for x1, x2, y in ((-5.84, -1.76, 1.86), (-1.14, 1.72, 1.72), (1.88, 5.74, 1.72)):
        nische(x1, x2, IZ1 + 0.03, y, 'd_lack', 'd_nische')
        stange(x1 + 0.1, x2 - 0.1, y, RZ, IZ1 + 0.05)
    reihe(kleid, ['t_rot'], -5.62, -4.7, 1.86, RZ); reihe(kleid, ['t_blau'], -4.6, -3.7, 1.86, RZ, kurz=True)
    reihe(kleid, ['t_gruen', 't_violett', 't_rosa', 't_beige', 't_schwarz', 't_tuerkis'], -3.6, -1.9, 1.86, RZ, abstand=0.1)
    reihe(rock, ['t_schwarz'], -0.97, -0.13, 1.72, RZ); reihe(rock, ['t_rot'], -0.07, 0.77, 1.72, RZ, kurz=True)
    reihe(rock, ['t_gruen', 't_grau', 't_beige', 't_hellblau'], 0.83, 1.62, 1.72, RZ)
    reihe(hose, ['t_blau'], 2.03, 3.15, 1.72, RZ, abstand=0.1); reihe(hose, ['t_schwarz'], 3.23, 4.3, 1.72, RZ, abstand=0.1, weit=0.72)
    reihe(hose, ['t_grau', 't_beige', 't_braun'], 4.4, 5.6, 1.72, RZ, abstand=0.12)
    o, z = 2.165, IZ1 + 0.3                                       # auf dem Bord
    for f, x, b in (('d_platya', -3.8, 1.0), ('d_yubki', 0.3, 0.9), ('d_bryuki', 3.8, 0.9)):
        tafel(f, x, o + 0.14, IZ1 + 0.57, b, 0.26 * b / (1.0 if b == 1.0 else 0.9))
    for x, r, h, m in ((-5.5, 0.17, 0.17, 'k_karton'), (-4.95, 0.14, 0.14, 'k_karton_r'), (-2.7, 0.17, 0.18, 'k_karton_r'), (-2.25, 0.15, 0.15, 'k_karton'), (-0.8, 0.17, 0.17, 'k_karton'), (1.3, 0.16, 0.17, 'k_karton_r'),
                       (2.25, 0.17, 0.17, 'k_karton'), (5.35, 0.17, 0.18, 'k_karton_r'), (4.95, 0.14, 0.14, 'k_karton')):
        hutschachtel(x, o, z, r, h, m, 't_weiss' if m == 'k_karton_r' else 't_beere')
    for x, h, r, k in ((-2.7, 0.184, 0.13, 'k_karton'), (5.35, 0.184, 0.13, 'k_karton'), (-0.8, 0.174, 0.13, 'k_karton_r')):
        hutschachtel(x, o + h + 0.03, z, r, 0.13, k, 't_beere' if k == 'k_karton' else 't_weiss')
    hut('t_beige', 't_beere', -5.1 + 1.0, o, z - 0.04); hut('t_violett', 't_weiss', 2.8, o, z)
    # leerer Bügel am Haken neben den Kabinen
    hx, hy, hz = -6.55, 1.55, IZ1 + 0.1
    kiste('messing', hx - 0.03, hy - 0.05, IZ1 + 0.026, hx + 0.03, hy + 0.05, IZ1 + 0.036, r=0.004)
    rohr('messing', [(hx, hy, IZ1 + 0.03), (hx, hy, hz + 0.02), (hx, hy + 0.04, hz + 0.035)], 0.009, seg=8, rund=0.01)
    rohr('messing', [(hx, hy - 0.11, hz), (hx, hy - 0.035, hz), (hx + 0.022, hy - 0.012, hz), (hx + 0.01, hy + 0.014, hz), (hx - 0.012, hy + 0.012, hz)], 0.004, seg=6)
    schlauch('h_eiche', [(hx - 0.22, hy - 0.19, hz, 0.012), (hx - 0.12, hy - 0.135, hz, 0.017), (hx, hy - 0.11, hz, 0.019), (hx + 0.12, hy - 0.135, hz, 0.017), (hx + 0.22, hy - 0.19, hz, 0.012)], seg=8)
    rohr('h_eiche', [(hx - 0.2, hy - 0.2, hz), (hx + 0.2, hy - 0.2, hz)], 0.009, seg=6)


def ostwand():
    with gruppe((IX2, 0, -3.75), -90):
        X = lambda z: IX2 + z + 3.75                              # gebaut wie eine Nordwand mit Wandfläche z = −3,75
        w0, r0 = -3.75, -3.45
        nische(X(-5.64), X(-1.86), w0 + 0.03, 1.92, 'd_lack', 'd_nische', oben=2.18)
        stange(X(-5.54), X(-1.96), 1.92, r0, w0 + 0.05)
        reihe(mantel, ['t_beige'], X(-5.42), X(-4.4), 1.92, r0, abstand=0.11); reihe(jacke, ['t_gruen'], X(-4.3), X(-3.3), 1.92, r0, abstand=0.11)
        reihe(mantel, ['t_rosa', 't_grau', 't_schwarz', 't_braun', 't_hellblau'], X(-3.2), X(-2.05), 1.92, r0, abstand=0.12)
        tafel('d_palto', X(-3.75), 2.36, w0 + 0.57, 1.33, 0.26)
        for z, m in ((-5.3, 'k_karton'), (-4.85, 'k_karton_r'), (-2.6, 'k_karton'), (-2.2, 'k_karton_r')):
            hutschachtel(X(z), 2.225, w0 + 0.3, 0.16, 0.16, m, 't_beere' if m == 'k_karton' else 't_weiss')
    teppich('orient_d', 7.0, 1.3, 2.2, 1.9)
    sessel(7.75, 1.3, -90, 'd_samt', 'd_samt_d')
    rundtisch(6.65, 1.3, 0.275, 0.5)
    for i, (f, g) in enumerate((('heft_MODA', 14), ('heft_STIL', -12), ('heft_GUM', 5))):
        with gruppe((6.65, 0, 1.3), g - 90):
            kiste('k_karton', 6.65 - 0.1, 0.5 + i * 0.009, 1.3 - 0.135, 6.65 + 0.1, 0.508 + i * 0.009, 1.3 + 0.135, r=0)
            flach(f, 6.65, 0.5088 + i * 0.009, 1.3, 0.196, 0.265)


def westwand():
    for z in (-5.75, -4.6, -3.45):
        kabine(-7.89, z, 90, 'd_lack', 'd_lack', 'd_samt')
    with gruppe((IX1, 0, 2.7), 90):
        X = lambda z: IX1 + (2.7 - z)
        w0 = 2.7
        regal(X(4.9), X(0.5), w0 + 0.0, 2.1, 0.42, 5, 4, 'd_lack', 'd_nische')
        kiste('d_lack', X(4.95), 2.14, w0, X(0.45), 2.2, w0 + 0.5, r=0.015, seg=2)
        y0, y1, y2, y3 = 0.1, 0.63, 1.13, 1.63
        feld = lambda j: X(4.9 - 4.4 * (j + 0.5) / 5)
        zz = w0 + 0.235
        for j, m in enumerate(('s_grau', 's_rot', 's_weiss', 's_gruen', 's_hellblau')):
            for s in (-0.19, 0.19):
                stapel([m], feld(j) + s, y2, zz, n=4 if s < 0 else 3, b=0.3, t=0.32, h=0.062)
        for j, m in ((0, 's_beige'), (1, 's_rosa'), (4, 't_jeans')):
            for s in (-0.19, 0.19):
                stapel([m], feld(j) + s, y1, zz, n=3 if s < 0 else 4, b=0.3, t=0.32, h=0.055)
        # Schal: gefaltet, ein Ende hängt mit Fransen über die Kante
        x = feld(2)
        for s in (-0.2, 0.2):
            stapel(['s_tuerkis'], x + s, y1, zz, n=3, b=0.22, t=0.32, h=0.05)
        kiste('s_tuerkis', x - 0.29, y1 + 0.146, zz - 0.1, x - 0.11, y1 + 0.162, zz + 0.2, r=0.006); kiste('s_tuerkis', x - 0.29, y1 - 0.2, zz + 0.19, x - 0.11, y1 + 0.16, zz + 0.206, r=0.006)
        for i in range(9):
            kiste('s_tuerkis', x - 0.288 + i * 0.02, y1 - 0.26, zz + 0.194, x - 0.278 + i * 0.02, y1 - 0.198, zz + 0.202, r=0)
        # Handschuhe: drei Paare
        x = feld(3)
        for px, pz, g in ((-0.24, 0.02, 8), (0.02, 0.03, -6), (0.27, 0.01, 10)):
            for q in (-0.055, 0.055):
                handschuh('l_beige' if False else 't_violett', x + px + q, y1 + 0.004, zz + pz, g + q * 90, q > 0)
        # oben und unten: Schachteln, Körbe, Decken
        for j, art in enumerate('hbkbh'):
            x = feld(j)
            if art == 'h':
                hutschachtel(x - 0.2, y3, zz, 0.16, 0.17); hutschachtel(x + 0.2, y3, zz, 0.15, 0.2, 'k_karton_r', 't_weiss')
                for i in range(3):
                    schachtel(x - 0.2, y0 + i * 0.12, zz, 0.34, 0.12, 0.3, 0); schachtel(x + 0.2, y0 + i * 0.12, zz, 0.34, 0.12, 0.3, 0, 'k_karton_r')
            elif art == 'b':
                stapel(['s_braun'] if j == 1 else ['s_beere'], x - 0.19, y3, zz, n=4, b=0.3, t=0.32, h=0.06); stapel(['s_beige'] if j == 1 else ['s_violett'], x + 0.19, y3, zz, n=3, b=0.3, t=0.32, h=0.06)
                for s in (-0.2, 0.2):
                    korb(x + s, y0, zz, 0.17, 0.24)
            else:
                strauss(x, y3, zz, 1.2)
                for i in range(2):
                    schachtel(x, y0 + i * 0.16, zz, 0.6 - i * 0.1, 0.16, 0.3, 0, 'k_karton', 't_beere')


def handschuh(mat, x, y, z, grad, links):
    s = -1 if links else 1
    with gruppe((x, 0, z), grad):
        form(mat, [(z - 0.13, x, y, 0.034, 0.014), (z - 0.06, x, y, 0.030, 0.018), (z + 0.02, x, y, 0.040, 0.020), (z + 0.05, x, y, 0.038, 0.016)], 7)
        for i in range(4):
            a = x + (i - 1.5) * 0.0185
            schlauch(mat, [(a, y + 0.009, z + 0.04, 0.0095), (a + (i - 1.5) * 0.004, y + 0.009, z + 0.10 + (0.012 if i in (1, 2) else 0), 0.0085), (a + (i - 1.5) * 0.004, y + 0.009, z + 0.112 + (0.012 if i in (1, 2) else 0), 0.004)], seg=6)
        schlauch(mat, [(x + s * 0.03, y + 0.009, z - 0.02, 0.011), (x + s * 0.055, y + 0.009, z + 0.03, 0.010), (x + s * 0.06, y + 0.009, z + 0.05, 0.004)], seg=6)


def korb(x, y, z, r, h):
    dreh('h_eiche', [(r * 0.85, 0), (r, h * 0.5), (r * 1.03, h), (r * 0.95, h), (r * 0.9, h * 0.6)], x, y, z, 18, offen=True, scharf=70)
    for i in range(5):
        dreh('h_eiche', [(r * (0.89 + 0.03 * i), h * (0.1 + 0.18 * i)), (r * (0.93 + 0.03 * i), h * (0.15 + 0.18 * i)), (r * (0.9 + 0.03 * i), h * (0.2 + 0.18 * i))], x, y, z, 18, offen=True)
    for i, m in enumerate(('s_rosa', 's_weiss', 's_beere', 's_grau')):
        a = i * 1.7
        kugel(m, r * 0.42, x + r * 0.42 * math.sin(a), y + h * 0.86, z + r * 0.42 * math.cos(a), sy=0.8, seg=10, ringe=6)


def mitte():
    # Rundständer mit Blusen
    x, z, y, r = -3.6, 0.6, 1.5, 0.46
    dreh('k_marmor', [(0.3, 0), (0.3, 0.03), (0.28, 0.045), (0, 0.05)], x, 0, z, 28)
    dreh('messing', [(0.07, 0.05), (0.03, 0.09), (0.02, 0.14), (0.018, 1.76), (0.035, 1.79), (0.03, 1.84), (0, 1.88)], x, 0, z, 14)
    rohr('messing', [(x + r * math.sin(i * PI / 20), y, z + r * math.cos(i * PI / 20)) for i in range(41)], 0.0125, seg=8)
    for i in range(3):
        a = i * 2 * PI / 3 + 0.5
        rohr('messing', [(x, y, z), (x + r * math.sin(a), y, z + r * math.cos(a))], 0.008, seg=6)
    stoffe = ['t_weiss', 't_rosa', 't_weiss', 't_hellblau', 't_weiss', 't_beige']
    for i in range(18):
        a = i * 20
        px, pz = x + r * math.sin(math.radians(a)), z + r * math.cos(math.radians(a))
        with gruppe((px, 0, pz), a + 62):
            bluse(stoffe[i % 6], px, y, pz, seg=14)
    for s in (0, 180):
        tafel('d_bluzki', x, 1.7, z + (0.022 if s == 0 else -0.022), 0.36, 0.107, s, tief=0.02, rand=0.01)
    podium_rund(0.3, 0.1, 0.78, 0.22)
    # Schuhpodest: Marmorstufe, dahinter eine zweite Stufe
    sx, sz = 3.9, -1.2
    kiste('d_lack', sx - 1.31, 0, sz - 0.51, sx + 1.31, 0.17, sz + 0.51, r=0.006); kiste('messing', sx - 1.315, 0.02, sz - 0.515, sx + 1.315, 0.034, sz + 0.515, r=0)
    kiste('k_marmor', sx - 1.35, 0.17, sz - 0.55, sx + 1.35, 0.2, sz + 0.55, r=0.008, seg=2)
    kiste('k_marmor', sx - 1.2, 0.2, sz - 0.44, sx + 1.2, 0.28, sz - 0.1, r=0.006)
    for dx, dz, h, g in ((-1.0, 0.14, 0.2, 14), (-0.62, 0.2, 0.2, -10), (-0.95, -0.26, 0.28, 8), (-0.5, -0.27, 0.28, -14)):
        paar('pumps', 'l_schwarz', sx + dx, h, sz + dz, g)
    for dx, dz, h, g in ((0.36, 0.14, 0.2, 14), (0.92, 0.16, 0.2, -16), (0.62, -0.26, 0.28, 4)):
        paar('stiefel', 'l_braun', sx + dx, h, sz + dz, g, 0.075)
    preisschild('d_preis1', sx - 0.6, 0.2, sz + 0.46)
    for i, g in enumerate((-18, -11, -4)):
        schachtel(sx + 1.62, i * 0.13, sz + 0.5, 0.34, 0.13, 0.2, g)
    tx, tz = 6.2, -1.2                                            # Tisch mit Handtaschen
    rundtisch(tx, tz, 0.5, 0.82)
    handtasche('l_braun', tx - 0.22, 0.82, tz + 0.02, 22); handtasche('l_rot', tx + 0.16, 0.82, tz + 0.12, -18, 0.29, 0.2, 0.12)
    dreh('k_marmor', [(0.11, 0), (0.11, 0.1), (0.1, 0.104)], tx + 0.02, 0.82, tz - 0.27, 20); handtasche('l_schwarz', tx + 0.02, 0.924, tz - 0.27, 4, 0.26, 0.17, 0.1)
    preisschild('d_preis2', tx + 0.28, 0.82, tz + 0.34, -28)


def vorn():
    # Vitrine mit Hüten (Blick nach Norden)
    x, z = 2.05, IZ2 - 0.32
    with gruppe((x, 0, z), 180):
        kiste('d_lack', x - 0.475, 0, z - 0.25, x + 0.475, 0.2, z + 0.25, r=0.006); kiste('d_lack', x - 0.475, 1.8, z - 0.25, x + 0.475, 1.9, z + 0.25, r=0.006)
        kiste('d_nische', x - 0.45, 0.2, z - 0.25, x + 0.45, 1.8, z - 0.235, r=0)
        for a in (-0.4575, 0.4575):
            for c in (-0.2325, 0.2325):
                kiste('messing', x + a - 0.0175, 0.2, z + c - 0.0175, x + a + 0.0175, 1.8, z + c + 0.0175, r=0)
        for y in (0.74, 1.27):
            kiste('glas', x - 0.44, y - 0.012, z - 0.23, x + 0.44, y, z + 0.23, r=0)
        for y, m, b, d in ((0.74, 't_beige', 't_beere', -0.04), (1.27, 't_schwarz', 't_rot', 0.04)):
            dreh('messing', [(0.07, 0), (0.07, 0.008), (0.01, 0.02), (0.01, 0.1), (0.05, 0.13)], x + d, y, z, 14); hut(m, b, x + d, y + 0.105, z, neig=8)
        schachtel(x - 0.12, 0.2, z, 0.36, 0.13, 0.26, 4); schachtel(x - 0.12, 0.33, z, 0.3, 0.12, 0.22, -5, 'k_karton_r')
        hutschachtel(x + 0.26, 0.2, z, 0.14, 0.15, 'k_karton_r', 't_weiss')
        kiste('k_led', x - 0.4, 1.785, z + 0.12, x + 0.4, 1.798, z + 0.16, r=0)
    palme(-7.6, 5.6, 1.55)
    x, z = 3.7, 4.75                                              # Beratungspult (Blick nach Norden)
    with gruppe((x, 0, z), 180):
        kiste('d_lack', x - 0.55, 0.08, z - 0.25, x + 0.55, 0.95, z + 0.25, r=0.006); kiste('k_eisen', x - 0.56, 0, z - 0.26, x + 0.56, 0.08, z + 0.26, r=0.004)
        for a in (-0.52, -0.17, 0.18):
            for q in ((a, 0.18, a + 0.34, 0.21), (a, 0.82, a + 0.34, 0.85), (a, 0.21, a + 0.03, 0.82), (a + 0.31, 0.21, a + 0.34, 0.82)):
                kiste('messing', x + q[0], q[1], z + 0.248, x + q[2], q[3], z + 0.258, r=0.002)
        kiste('k_marmor', x - 0.6, 0.95, z - 0.29, x + 0.6, 0.99, z + 0.29, r=0.01, seg=2)
        with gruppe((x, 1.0, z + 0.2), -14, 'x'):
            tafel('d_konsultant', x, 1.09, z + 0.18, 0.62, 0.16, tief=0.02, rand=0.012)
        strauss(x + 0.42, 0.99, z - 0.02, 0.9)
    kasse(7.2, 3.8, -90, 'd_lack', 'd_lack')
    strauss(7.32, 0.98, 4.58, 1.0)
