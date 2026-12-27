"""Eremitage (Modul ermitazh), 10 × 9 m: links die Jordantreppe (weißer Marmor, graue Säulen), vorn die Bilderwand, rechts Fenster zur Newa
und die Pfauenuhr in der Vitrine, im Süden Kasse und Garderobe. Alle Bilder sind eigene Malereien (malen/ermitazh.js); Landschaft und
Meerbild sind in Stücke geteilt, damit Hirte, Hund, Brücke, Schiff … einzeln antippbar sind – ohne Flächen übereinander."""
import math
import random

import bmesh

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, kiste, kugel, material, rohr, zylinder

B, T, H = 10.0, 9.0, 4.4
AUGEN = [(0.3, -3.3, 9.6, -0.3), (3.0, -8.7, 9.6, -3.3)]
RASTER = 0.45
MITTEL = 0.62
WELT = (0.09, 0.09, 0.1)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
RND = random.Random(8)
N = -T                                              # Nordwand


# ------------------------------------------------------------------ Bilder
def viereck(feld, u1, u2, o1, o2, p, mat='w_bilder'):
    """Ausschnitt eines Bildfelds (u von links, o von oben, je 0…1) auf das Viereck p = [lu, ru, ro, lo]."""
    bm = bmesh.new()
    lage = bm.loops.layers.uv.new('bild')
    f = bm.faces.new([bm.verts.new(q) for q in p])
    for l, (u, v) in zip(f.loops, ((u1, 1 - o2), (u2, 1 - o2), (u2, 1 - o1), (u1, 1 - o1))):
        l[lage].uv = kit._wk.uv(feld, u, v)
    return w.fertig(bm, mat, uv='fertig')


def ecken(wand, a1, a2, y1, y2, d):
    """a1 = linke, a2 = rechte Kante vom Betrachter aus (N: x, O: z); d = Abstand von der Wandfläche."""
    if wand == 'N':
        return [(a1, y1, N + d), (a2, y1, N + d), (a2, y2, N + d), (a1, y2, N + d)]
    if wand == 'O':
        return [(B - d, y1, a1), (B - d, y1, a2), (B - d, y2, a2), (B - d, y2, a1)]
    if wand == 'S':
        return [(a2, y1, -d), (a1, y1, -d), (a1, y2, -d), (a2, y2, -d)]
    return [(d, y1, a2), (d, y1, a1), (d, y2, a1), (d, y2, a2)]                       # W: a1 < a2 in z


def geteilt(feld, wand, a1, a2, y1, y2, d, teile, rest):
    """teile: [(wort, u1, o1, u2, o2)], das erste gewinnt. Jedes Feld des Rasters wird EIN Viereck mit eigenem Wort."""
    us = sorted({0.0, 1.0, *[t[1] for t in teile], *[t[3] for t in teile]})
    os_ = sorted({0.0, 1.0, *[t[2] for t in teile], *[t[4] for t in teile]})
    stuecke = {}
    for o1, o2 in zip(os_, os_[1:]):
        lauf = []                                                                     # [wort, u1, u2]
        for u1, u2 in zip(us, us[1:]):
            um, om = (u1 + u2) / 2, (o1 + o2) / 2
            wort = next((t[0] for t in teile if t[1] <= um <= t[3] and t[2] <= om <= t[4]), rest)
            if lauf and lauf[-1][0] == wort:
                lauf[-1][2] = u2
            else:
                lauf.append([wort, u1, u2])
        for wort, u1, u2 in lauf:
            stuecke.setdefault(wort, []).append((u1, u2, o1, o2))
    for wort, liste in stuecke.items():
        with ding(wort, frei=True, plus=0.0):
            for u1, u2, o1, o2 in liste:
                xa, xb = a1 + (a2 - a1) * u1, a1 + (a2 - a1) * u2
                ya, yb = y2 - (y2 - y1) * o2, y2 - (y2 - y1) * o1
                viereck(feld, u1, u2, o1, o2, ecken(wand, xa, xb, ya, yb, d))


def rahmen(wand, a1, a2, y1, y2, breit=0.1):
    lo, hi = sorted((a1, a2))
    with ding('rama', frei=True, plus=0.0, kasten=True):
        for a, b, c, e in ((lo - breit, hi + breit, y2, y2 + breit), (lo - breit, hi + breit, y1 - breit, y1), (lo - breit, lo, y1, y2), (hi, hi + breit, y1, y2)):
            if wand == 'N':
                kiste('er_gold', a, c, N, b, e, N + 0.06, r=0.02, seg=2)
            else:
                kiste('er_gold', B - 0.06, c, a, B, e, b, r=0.02, seg=2)


def schildchen(feld, x, y, breit, hoch, wort='tablichka'):
    with ding(wort, frei=True):
        viereck(feld, 0, 1, 0, 1, ecken('N', x - breit / 2, x + breit / 2, y, y + hoch, 0.012))


def bilder():
    geteilt('sohn', 'N', 3.8, 5.7, 1.15, 3.62, 0.02, [], 'kartina'); rahmen('N', 3.8, 5.7, 1.15, 3.62, 0.13)
    schildchen('s_sohn', 4.75, 0.74, 0.96, 0.24)
    geteilt('landschaft', 'N', 6.15, 8.55, 1.35, 2.93, 0.02,
            [('most', 0.44, 0.57, 0.69, 0.70), ('pastukh', 0.27, 0.48, 0.42, 0.93), ('sobaka', 0.42, 0.78, 0.54, 0.94), ('ovtsy', 0.57, 0.79, 0.90, 1.0),
             ('derevo', 0.0, 0.1, 0.21, 0.95), ('zamok', 0.67, 0.15, 0.86, 0.50), ('nebo', 0.0, 0.0, 1.0, 0.18), ('gora', 0.0, 0.18, 1.0, 0.50),
             ('derevo', 0.86, 0.30, 1.0, 0.66), ('reka', 0.42, 0.50, 1.0, 0.79)], 'peyzazh')
    rahmen('N', 6.15, 8.55, 1.35, 2.93)
    schildchen('s_land', 7.35, 0.98, 0.7, 0.19)
    geteilt('dame', 'N', 8.95, 9.75, 1.5, 2.51, 0.02, [], 'portret'); rahmen('N', 8.95, 9.75, 1.5, 2.51, 0.08)
    geteilt('obst', 'O', -8.4, -7.2, 1.35, 2.32, 0.02, [], 'natyurmort'); rahmen('O', -8.4, -7.2, 1.35, 2.32)
    geteilt('sturm', 'O', -5.5, -4.45, 1.55, 2.28, 0.02, [('korabl', 0.2, 0.08, 0.57, 0.70), ('nebo', 0.0, 0.0, 1.0, 0.54), ('more', 0.0, 0.54, 1.0, 1.0)], 'kartina')
    rahmen('O', -5.5, -4.45, 1.55, 2.28, 0.08)
    with ding('tablichka', frei=True):
        viereck('s_sturm', 0, 1, 0, 1, ecken('O', -5.3, -4.65, 1.22, 1.42, 0.014))
    geteilt('herr', 'O', -2.25, -1.55, 1.65, 2.51, 0.02, [], 'portret'); rahmen('O', -2.25, -1.55, 1.65, 2.51, 0.07)


# ------------------------------------------------------------------ Jordantreppe
STUFEN, VON, TIEF, HOCH = 12, -3.45, 0.31, 0.15


def saeule(x, z, y0, r=0.17):
    with ding('kolonna', von=(4.2, max(min(z + 0.6, -2.4), -7.6))):
        kiste('er_marmor', x - r - 0.05, y0, z - r - 0.05, x + r + 0.05, y0 + 0.14, z + r + 0.05, r=0.02)
        dreh('er_granit', [(r, y0 + 0.14), (r * 1.02, y0 + 1.2), (r * 0.84, H - 0.32)], x, 0, z, seg=20)
        dreh('er_gold', [(r * 0.86, H - 0.32), (r * 1.3, H - 0.14), (r * 1.3, H - 0.1)], x, 0, z, seg=20)
        kiste('er_marmor', x - r - 0.07, H - 0.1, z - r - 0.07, x + r + 0.07, H - 0.003, z + r + 0.07, r=0.015)


def docke(z, y, von):
    """Geländerstab; die Klickfläche ist schlank, damit der Läufer dahinter antippbar bleibt."""
    with ding('perila', von=von, plus=0.0, kasten=False):
        dreh('er_marmor', [(0.035, 0), (0.06, 0.12), (0.028, 0.45), (0.045, 0.72)], 2.68, y, z, seg=10)
    kit.zone('perila', 2.63, y, z - 0.052, 2.73, y + 0.72, z + 0.052, stueck=True, von=list(von))


def treppe():
    for i in range(STUFEN):
        z1 = VON - i * TIEF
        with ding('stupenka' if i < 2 else 'lestnitsa', von=(4.0, max(z1, -7.4)), plus=0.0):
            kiste('er_marmor', 0.0, 0.0, z1 - TIEF, 2.75, HOCH * (i + 1), z1, r=0.012)
        kit.zone('stupenka' if i < 2 else 'lestnitsa', 2.71, 0.0, z1 - TIEF, 2.756, HOCH * (i + 1) - 0.01, z1, stueck=True, von=[4.0, max(z1, -7.4)])
        with ding('dorozhka', frei=True, plus=0.0, von=(4.0, max(z1, -7.4))):
            kiste('h_rot', 0.8, HOCH * (i + 1), z1 - TIEF + 0.002, 2.0, HOCH * (i + 1) + 0.008, z1 + 0.008, r=0)
            kiste('h_rot', 0.8, HOCH * i, z1, 2.0, HOCH * (i + 1), z1 + 0.008, r=0)
    oben = VON - STUFEN * TIEF
    y = STUFEN * HOCH
    with ding('lestnitsa', von=(4.0, -7.2), plus=0.0):
        kiste('er_marmor', 0.0, 0.0, N, 2.75, y, oben, r=0.012)
    with ding('dorozhka', frei=True, plus=0.0, von=(4.0, -7.2)):
        kiste('h_rot', 0.8, y, N + 0.55, 2.0, y + 0.008, oben, r=0)
    for i in range(STUFEN):                                                        # Geländer rechts
        z = VON - (i + 0.5) * TIEF
        docke(z, HOCH * (i + 1), (4.0, max(z, -7.4)))
    with ding('perila', von=(4.0, -5.2), plus=0.0, kasten=False):
        rohr('er_marmor', [(2.68, HOCH + 0.76, VON - 0.05), (2.68, y + 0.76, oben)], 0.055, seg=10)
        rohr('er_marmor', [(2.68, y + 0.76, oben), (2.68, y + 0.76, N + 0.05)], 0.055, seg=10)
    for k in range(36):                                                           # Handlauf: kurze Stücke entlang der Schräge
        t = (k + 0.5) / 36
        yy, zz = HOCH + 0.76 + t * (y - HOCH), VON - 0.05 - t * (oben * -1 + VON - 0.05)
        kit.zone('perila', 2.62, yy - 0.062, zz - 0.055, 2.74, yy + 0.062, zz + 0.055, stueck=True)
    for z in (N + 0.35, N + 0.95, N + 1.55):
        docke(z, y, (4.0, -7.4))
    saeule(2.98, VON + 0.05, 0.0, 0.18); saeule(2.98, oben - 0.1, 0.0, 0.18)
    saeule(0.45, N + 0.4, y, 0.15); saeule(2.3, N + 0.4, y, 0.15)
    with ding('statuya', von=(4.0, -7.3)):
        kiste('er_granit', 1.12, y, N + 0.05, 1.63, y + 0.45, N + 0.55, r=0.02)
        dreh('er_marmor', [(0.19, 0), (0.17, 0.3), (0.11, 0.62), (0.15, 0.82), (0.12, 0.98), (0.04, 1.03)], 1.375, y + 0.45, N + 0.3, seg=18)
        kugel('er_marmor', 0.1, 1.375, y + 1.57, N + 0.3, seg=14, ringe=10)
        rohr('er_marmor', [(1.26, y + 1.33, N + 0.32), (1.12, y + 1.14, N + 0.4), (1.24, y + 1.0, N + 0.48)], 0.035, seg=8)
        rohr('er_marmor', [(1.49, y + 1.33, N + 0.32), (1.66, y + 1.5, N + 0.34), (1.62, y + 1.72, N + 0.36)], 0.035, seg=8)
    kit.hindernis(0.0, N, 3.2, VON + 0.25)


# ------------------------------------------------------------------ Saal
def saal():
    for x in (3.65, 4.75, 5.85):
        with ding('ograzhdenie', von=(x, -7.3)):
            zylinder('er_gold', 0.11, 0.03, x, 0, -8.15, seg=16)
            zylinder('er_gold', 0.028, 0.72, x, 0.03, -8.15, seg=10)
            kugel('er_gold', 0.055, x, 0.77, -8.15, seg=10, ringe=8)
    for x in (3.65, 4.75):
        with ding('ograzhdenie', frei=True, von=(x + 0.5, -7.3)):
            rohr('h_rot', [(x, 0.72, -8.15), (x + 0.3, 0.56, -8.15), (x + 0.8, 0.56, -8.15), (x + 1.1, 0.72, -8.15)], 0.03, seg=8, rund=0.15)
    kit.hindernis(3.55, -8.3, 5.95, -8.0)
    with ding('znak', von=(6.3, -7.0)):
        zylinder('dunkel', 0.14, 0.03, 6.25, 0, -7.95, seg=14)
        rohr('dunkel', [(6.25, 0.02, -7.95), (6.25, 0.85, -7.95)], 0.02, seg=8)
        kiste('h_holz_dunkel', 6.0, 0.85, -7.975, 6.5, 1.06, -7.945, r=0.008)
        viereck('ne_trogat', 0, 1, 0, 1, [(6.02, 0.868, -7.942), (6.48, 0.868, -7.942), (6.48, 1.042, -7.942), (6.02, 1.042, -7.942)])
    with ding('skameyka', von=(6.0, -3.9)):
        kiste('h_rot', 5.2, 0.42, -5.3, 6.8, 0.52, -4.75, r=0.04, seg=3)
        kiste('er_gold', 5.22, 0.37, -5.28, 6.78, 0.42, -4.77, r=0.008)
        for x in (5.3, 6.64):
            for z in (-5.23, -4.87):
                dreh('er_gold', [(0.025, 0), (0.045, 0.2), (0.035, 0.37)], x + 0.03, 0, z, seg=10)
    with ding('vaza', von=(8.4, -1.8)):
        kiste('er_granit', 9.15, 0, -1.95, 9.65, 0.62, -1.45, r=0.02)
        dreh('er_vase', [(0.14, 0), (0.07, 0.12), (0.22, 0.3), (0.3, 0.52), (0.16, 0.74), (0.11, 0.86), (0.2, 0.96)], 9.4, 0.62, -1.7, seg=24, offen=True)
        for y in (0.62, 1.35, 1.57):
            dreh('er_gold', [(0.17 if y < 0.7 else 0.135 if y < 1.4 else 0.205, y), (0.17 if y < 0.7 else 0.135 if y < 1.4 else 0.21, y + 0.025)], 9.4, 0, -1.7, seg=24, offen=True)
    with ding('stul', von=(8.6, -5.7)):
        kiste('h_holz_dunkel', 9.45, 0.43, -5.75, 9.88, 0.48, -5.32, r=0.01)
        kiste('h_holz_dunkel', 9.83, 0.48, -5.75, 9.88, 0.95, -5.32, r=0.01)
        for x in (9.47, 9.82):
            for z in (-5.73, -5.38):
                kiste('h_holz_dunkel', x, 0, z, x + 0.04, 0.43, z + 0.04, r=0.006)


def pfauenuhr():
    cx, cz = 8.15, -3.0
    with ding('vitrina', von=(6.4, -2.6)):
        dreh('h_holz_dunkel', [(0.93, 0), (0.93, 0.12), (0.84, 0.16), (0.84, 0.5), (0.9, 0.55)], cx, 0, cz, seg=8)
        for i in range(4):
            a = math.pi / 4 + i * math.pi / 2
            x, z = cx + 0.82 * math.cos(a), cz + 0.82 * math.sin(a)
            rohr('er_gold', [(x, 0.55, z), (x, 2.55, z)], 0.018, seg=6)
    with ding('vitrina', frei=True, kasten=False):
        p = [(cx + 0.82 * math.cos(math.pi / 4 + i * math.pi / 2), 2.55, cz + 0.82 * math.sin(math.pi / 4 + i * math.pi / 2)) for i in range(5)]
        for a, b in zip(p, p[1:]):
            rohr('er_gold', [a, b], 0.022, seg=6)
    for a, b in zip(p, p[1:]):
        kit.zone('vitrina', min(a[0], b[0]) - 0.03, 2.5, min(a[2], b[2]) - 0.03, max(a[0], b[0]) + 0.03, 2.6, max(a[2], b[2]) + 0.03, stueck=True)
    von = (6.3, -3.0)
    with ding('chasy', von=von, frei=True):                                          # Hügel, Stamm und Äste
        dreh('er_gold', [(0.52, 0.55), (0.42, 0.68), (0.2, 0.76), (0.1, 0.8)], cx, 0, cz, seg=20)
        rohr('er_gold', [(cx, 0.76, cz), (cx + 0.05, 1.05, cz), (cx - 0.02, 1.38, cz)], 0.06, seg=10, rund=0.1)
        for ende in ((cx - 0.02, 1.42, cz + 0.02), (cx - 0.04, 1.22, cz - 0.55), (cx - 0.05, 1.25, cz + 0.55)):
            rohr('er_gold', [(cx + 0.03, 1.0, cz), ((cx + ende[0]) / 2, ende[1] - 0.04, (cz + ende[2]) / 2), ende], 0.026, seg=8, rund=0.12)
        for i in range(36):
            kugel('er_gold', 0.035, cx + RND.uniform(-0.25, 0.3), RND.uniform(0.7, 0.86), cz + RND.uniform(-0.35, 0.35), sy=0.35, seg=6, ringe=4)
    with ding('pavlin', von=von, frei=True):                                          # Pfau, schaut nach Westen
        x = cx - 0.05
        kugel('er_pfau', 0.135, x, 1.55, cz, sy=0.85, seg=18, ringe=12)
        rohr('er_pfau', [(x - 0.08, 1.57, cz), (x - 0.16, 1.7, cz), (x - 0.15, 1.82, cz)], 0.038, seg=10, rund=0.07)
        kugel('er_pfau', 0.052, x - 0.16, 1.85, cz, seg=12, ringe=8)
        rohr('er_gold', [(x - 0.2, 1.845, cz), (x - 0.265, 1.825, cz)], 0.012, seg=6)
        for d in (-0.035, 0.0, 0.035):
            rohr('er_gold', [(x - 0.15, 1.89, cz + d * 0.4), (x - 0.13, 1.96, cz + d)], 0.005, seg=5)
            kugel('er_pfau', 0.012, x - 0.13, 1.962, cz + d, seg=6, ringe=4)
        for d in (-0.05, 0.05):
            rohr('er_gold', [(x, 1.47, cz + d), (x - 0.01, 1.39, cz + d)], 0.012, seg=6)
        for i in range(19):                                                           # Rad
            a = math.radians(-12 + i * 204 / 18)
            y2, z2 = 1.6 + 0.52 * math.sin(a), cz + 0.52 * math.cos(a)
            rohr('er_gold', [(x + 0.1, 1.55, cz), (x + 0.16, y2, z2)], 0.008, seg=5)
            kugel('er_pfau', 0.052, x + 0.155, y2, z2, sy=1.2, seg=10, ringe=6)
            kugel('er_auge', 0.026, x + 0.108, y2, z2, seg=8, ringe=5)
    with ding('petukh', von=(6.5, -2.2), frei=True):                                  # Hahn rechts (Süden)
        z = cz + 0.57
        kugel('h_rost', 0.1, cx - 0.06, 1.39, z, sy=0.85, seg=14, ringe=10)
        rohr('h_rost', [(cx - 0.1, 1.42, z), (cx - 0.15, 1.55, z)], 0.035, seg=8)
        kugel('h_rost', 0.048, cx - 0.15, 1.57, z, seg=10, ringe=7)
        for d in (-0.025, 0.0, 0.025):
            kugel('h_rot', 0.022, cx - 0.14 + d, 1.625, z, seg=8, ringe=5)
        rohr('er_gold', [(cx - 0.19, 1.565, z), (cx - 0.24, 1.545, z)], 0.011, seg=6)
        for k in range(5):
            rohr('er_pfau', [(cx, 1.41, z), (cx + 0.1, 1.55 - k * 0.02, z + 0.02 * k), (cx + 0.19, 1.44 - k * 0.04, z + 0.035 * k)], 0.014, seg=6, rund=0.06)
        rohr('er_gold', [(cx - 0.06, 1.31, z), (cx - 0.06, 1.25, z)], 0.012, seg=6)
    with ding('sova', von=(6.4, -3.9), frei=True):                                    # Eule im Käfig links (Norden)
        x, z = cx - 0.06, cz - 0.57
        kugel('h_grau', 0.085, x, 1.37, z, sy=1.15, seg=14, ringe=10)
        kugel('h_grau', 0.07, x, 1.49, z, seg=14, ringe=10)
        for d in (-0.028, 0.028):
            kugel('h_senf', 0.022, x - 0.062, 1.5, z + d, seg=8, ringe=6); kugel('dunkel', 0.01, x - 0.082, 1.5, z + d, seg=6, ringe=4)
            rohr('h_grau', [(x, 1.545, z + d), (x, 1.59, z + d * 1.6)], 0.012, seg=5)
        for i in range(10):
            a = i * math.pi / 5 + 0.3
            rohr('er_gold', [(x + 0.16 * math.cos(a), 1.23, z + 0.16 * math.sin(a)), (x + 0.16 * math.cos(a), 1.56, z + 0.16 * math.sin(a)), (x, 1.72, z)], 0.005, seg=5, rund=0.07)
        dreh('er_gold', [(0.17, 1.2), (0.17, 1.23)], x, 0, z, seg=16)
    with ding('grib', von=(6.6, -3.0), frei=True):                                    # Pilz mit Zifferblatt
        x = cx - 0.5
        dreh('er_marmor', [(0.035, 0.55), (0.03, 0.82), (0.045, 0.86)], x, 0, cz, seg=10)
        dreh('h_rost', [(0.13, 0.85), (0.11, 0.91), (0.05, 0.95), (0.005, 0.96)], x, 0, cz, seg=18)
        dreh('h_lack', [(0.135, 0.85), (0.135, 0.868)], x, 0, cz, seg=18)
        for i in range(12):
            a = i * math.pi / 6
            kugel('dunkel', 0.008, x + 0.136 * math.cos(a), 0.86, cz + 0.136 * math.sin(a), seg=6, ringe=4)
    with ding('tablichka', frei=True, von=von):
        viereck('s_chasy', 0, 1, 0, 1, [(cx - 0.856, 0.25, cz - 0.25), (cx - 0.856, 0.25, cz + 0.25), (cx - 0.856, 0.39, cz + 0.25), (cx - 0.856, 0.39, cz - 0.25)])


# ------------------------------------------------------------------ Eingang: Kasse, Garderobe, Plan
def eingang():
    with ding('stoyka', von=(8.0, -2.0)):
        kiste('h_holz', 7.4, 0, -1.0, 9.5, 0.95, -0.62, r=0.015)
        kiste('er_marmor', 7.35, 0.95, -1.04, 9.55, 1.0, -0.58, r=0.012)
    with ding('kassa', frei=True, von=(8.0, -2.3)):
        kiste('dunkel', 8.85, 1.0, -0.9, 9.3, 1.14, -0.66, r=0.02)
        kiste('h_grau', 8.9, 1.14, -0.78, 9.25, 1.32, -0.68, r=0.015)
    with ding('kassa', frei=True, von=(8.3, -2.6)):
        viereck('kassa', 0, 1, 0, 1, ecken('S', 7.65, 9.25, 2.35, 2.75, 0.012))
    with ding('bilet', frei=True, von=(8.0, -2.0), plus=0.02):
        for i, x in enumerate((7.75, 7.98)):
            viereck('bilet', 0, 1, 0, 1, [(x, 1.004 + i * 0.001, -0.78), (x + 0.2, 1.004 + i * 0.001, -0.78), (x + 0.2, 1.004 + i * 0.001, -0.9), (x, 1.004 + i * 0.001, -0.9)])
    kit.hindernis(7.35, -1.05, 9.55, -0.58)
    with ding('stoyka', von=(2.0, -2.2)):
        kiste('h_holz', 0.5, 0, -1.1, 2.7, 0.95, -0.78, r=0.015)
        kiste('er_marmor', 0.45, 0.95, -1.14, 2.75, 1.0, -0.74, r=0.012)
    kit.hindernis(0.45, -1.15, 2.75, 0.0)
    with ding('garderob', frei=True, von=(2.0, -2.8)):
        viereck('garderob', 0, 1, 0, 1, ecken('S', 0.9, 2.5, 2.35, 2.75, 0.012))
    with ding('nomerok', frei=True, von=(2.3, -2.0), plus=0.025):
        for x in (2.2, 2.38):
            viereck('nomerok', 0, 1, 0, 1, [(x, 1.004, -0.87), (x + 0.12, 1.004, -0.87), (x + 0.12, 1.004, -0.99), (x, 1.004, -0.99)])
    with ding('veshalka', frei=True, von=(1.6, -2.2)):
        kiste('h_holz_dunkel', 0.5, 1.82, -0.05, 2.75, 1.94, -0.001, r=0.012)
        for i in range(8):
            x = 0.65 + i * 0.29
            rohr('er_gold', [(x, 1.86, -0.05), (x, 1.86, -0.12), (x, 1.9, -0.13)], 0.011, seg=6)
    for x, mat in ((0.8, 'h_blau'), (1.45, 'h_petrol')):
        with ding('palto', frei=True, von=(x + 0.2, -2.0)):
            kiste(mat, x - 0.19, 0.95, -0.2, x + 0.19, 1.74, -0.06, r=0.06, seg=3)
            kiste(mat, x - 0.11, 1.72, -0.18, x + 0.11, 1.82, -0.07, r=0.04, seg=2)
            for s in (-1, 1):
                rohr(mat, [(x + s * 0.17, 1.68, -0.13), (x + s * 0.25, 1.1, -0.13)], 0.05, seg=8)
    with ding('shapka', frei=True, von=(2.0, -2.0), plus=0.02):
        kugel('h_rot', 0.13, 2.1, 1.88, -0.17, sy=0.75, seg=14, ringe=10)
        kugel('h_waesche', 0.045, 2.1, 2.0, -0.17, seg=8, ringe=6)
    with ding('sumka', frei=True, von=(2.4, -2.0)):
        kiste('h_leder', 2.35, 1.32, -0.2, 2.72, 1.62, -0.06, r=0.05, seg=3)
        rohr('h_leder', [(2.42, 1.6, -0.12), (2.53, 1.86, -0.1), (2.65, 1.6, -0.12)], 0.014, seg=6, rund=0.08)
    with ding('zontik', von=(3.6, -1.6)):
        dreh('er_gold', [(0.1, 0), (0.12, 0.5)], 3.2, 0, -0.3, seg=14, offen=True)
        dreh('h_gruen', [(0.02, 0.1), (0.085, 0.62), (0.015, 0.9)], 3.2, 0, -0.3, seg=10)
        rohr('h_holz_dunkel', [(3.2, 0.9, -0.3), (3.2, 1.02, -0.3), (3.27, 1.06, -0.3), (3.29, 0.99, -0.3)], 0.015, seg=6, rund=0.04)
    with ding('plan', von=(3.9, -2.0)):
        kiste('er_gold', 3.5, 0, -1.2, 3.9, 0.03, -0.9, r=0.008)
        rohr('er_gold', [(3.7, 0.02, -1.05), (3.7, 0.95, -1.05)], 0.022, seg=8)
        kiste('h_holz', 3.34, 0.95, -1.085, 4.06, 1.49, -1.05, r=0.012)
        viereck('plan', 0, 1, 0, 1, [(4.03, 0.975, -1.088), (3.37, 0.975, -1.088), (3.37, 1.465, -1.088), (4.03, 1.465, -1.088)])


def schmuck(r):
    for z1, z2 in ((-6.9, -5.9), (-4.05, -3.05)):
        for a, b in ((z1 - 0.3, z1 + 0.02), (z2 - 0.02, z2 + 0.3)):
            with ding('shtora', frei=True, von=(8.3, (z1 + z2) / 2)):
                for i in range(4):
                    zz = a + (i + 0.5) * (b - a) / 4
                    rohr('h_rot', [(B - 0.12, 0.25, zz), (B - 0.12, 3.55, zz)], (b - a) / 8 * 1.2, seg=8)
        with ding('shtora', frei=True):
            kiste('er_gold', B - 0.22, 3.55, z1 - 0.34, B - 0.001, 3.68, z2 + 0.34, r=0.03, seg=2)
    for x, z in ((6.4, -5.8), (6.4, -2.6)):
        with ding('lyustra', frei=True):
            rohr('er_gold', [(x, H, z), (x, 3.62, z)], 0.02, seg=8)
            for rad, y, n in ((0.5, 3.5, 12), (0.28, 3.74, 8)):
                rohr('er_gold', [(x + rad * math.cos(i * math.pi / 8), y, z + rad * math.sin(i * math.pi / 8)) for i in range(17)], 0.018, seg=6)
                for i in range(n):
                    a = i * 2 * math.pi / n
                    px, pz = x + rad * math.cos(a), z + rad * math.sin(a)
                    rohr('h_lack', [(px, y, pz), (px, y + 0.13, pz)], 0.012, seg=6)
                    kugel('h_schirm', 0.02, px, y + 0.155, pz, sy=1.5, seg=6, ringe=4)
                    kugel('er_kristall', 0.025, px, y - 0.07, pz, sy=1.6, seg=6, ringe=4)
                    rohr('er_gold', [(x, 3.66, z), (px, y, pz)], 0.008, seg=5)
        kit.deckenlampe(x, z, H, r=0.16, wort='lyustra', art='birne', watt=55, farbe=(1.0, 0.9, 0.74))


def bau():
    stoffe.alles(); kit.tafel('ermitazh')
    material('er_wand', '#c3d6cc', 'korn', 0.5, rau=0.9)
    material('er_marmor', '#efebe2', 'korn', 1.3, glanz=0.55, rau=0.22)
    material('er_granit', '#8d8b8c', 'korn', 0.18, glanz=0.5, rau=0.25)
    material('er_gold', '#d4a648', metall=True, glanz=0.9, rau=0.28)
    material('er_vase', '#2f7a5c', 'korn', 0.25, glanz=0.8, rau=0.12)
    material('er_pfau', '#1f7a80', glanz=0.8, rau=0.2)
    material('er_auge', '#2a3f9a', glanz=0.8, rau=0.2)
    material('er_kristall', '#e8f2fa', glanz=1.0, rau=0.05)
    r = Raum(B, T, H, waende='er_wand', boden='h_parkett', decke='h_decke', stuck=True, leiste=None,
             fenster=[('O', -6.9, -5.9, 0.75, 3.35), ('O', -4.05, -3.05, 0.75, 3.35)], tueren=[('S', 4.5, 5.7, 2.7)], aussicht='garten', fensterbank=True)
    bilder(); treppe(); saal(); pfauenuhr(); eingang(); schmuck(r)
    aufhellung(r, 60)
