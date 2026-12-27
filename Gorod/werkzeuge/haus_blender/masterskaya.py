"""Atelier (Modul masterskaya), 5,0 × 4,6 × 3,0 m: großes Nordfenster mit Stillleben davor, Staffelei mit dem angefangenen Oma-Porträt links,
Ziegelwand im Westen (Becken, Schürze, Skizzen), Sessel für das Modell rechts, Regal mit Farbdosen im Osten, Tür im Süden."""
import math

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, dreh_bild, gruppe, kiste, kugel, material, rohr, schlauch, topfpflanze, zylinder

AUGEN = [(0.4, -4.0, 4.6, -0.3)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)


def streifen(wort, a, b, dick, n, von=None, um=None):
    """Enge Klickkästen entlang einer (schrägen oder gedrehten) Strecke a–b, je Teilstück einer; um = (x, z, Grad) wie bei gruppe()."""
    def welt(q):
        if not um:
            return q
        cx, cz, g = um
        c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
        return (cx + (q[0] - cx) * c + (q[2] - cz) * s, q[1], cz - (q[0] - cx) * s + (q[2] - cz) * c)
    punkte = [welt(tuple(p + (q - p) * i / n for p, q in zip(a, b))) for i in range(n + 1)]
    for p, q in zip(punkte, punkte[1:]):
        kit.zone(wort, *[min(u, v) - dick for u, v in zip(p, q)], *[max(u, v) + dick for u, v in zip(p, q)], stueck=True, **({'von': von} if von else {}))


def bau():
    stoffe.alles(); kit.tafel('masterskaya')
    material('ms_wand', '#eef0e8', 'korn', 0.5, glanz=0.05, rau=0.9)
    material('ms_ziegel', '#e9d9d0', 'ziegel', 1.0, laengs=False)
    material('ms_gips', '#f4f2ec', 'korn', 0.3, glanz=0.08, rau=0.85)
    for n, f in (('rot', '#c8362c'), ('gelb', '#f0c22e'), ('blau', '#1f4f9e'), ('hell', '#7fbbe0'), ('gruen', '#3f9150'), ('orange', '#e98226'), ('lila', '#7c4a98')):
        material('ms_' + n, f, glanz=0.45, rau=0.3)
    r = Raum(5.0, 4.6, 3.0, waende={'N': 'ms_wand', 'O': 'ms_wand', 'S': 'ms_wand', 'W': 'ms_ziegel'}, boden='h_dielen', boden_laengs='z',
             fenster=[('N', 1.25, 3.85, 0.85, 2.68)], tueren=[('S', 0.45, 1.35, 2.05)], fensterlicht=0.85)
    r.heizung('N', 1.9, 2.95, y=0.68); r.schalter('S', 1.6); r.steckdose('O', -2.9)
    staffelei(); wagen(); hocker(); stillleben(); fensterbrett(); sessel(); regal_ost(r); westwand(r); ecken(r); kleckse()
    kit.deckenlampe(2.5, -2.2, 3.0, r=0.27, wort='lyustra', watt=34); aufhellung(r, 22)
    kit.flaechenlicht(3.4, 2.5, -1.6, 0.5, 0.5, (-0.75, -0.55, -0.4), 14, (1.0, 0.92, 0.8))    # Atelierlampe auf das Bild


def staffelei():
    x, z = 1.55, -2.85
    von = (2.6, -1.4)
    for seite in (-1, 1):                                                               # nur die sichtbaren Enden der Beine, wenige Kästen
        streifen('molbert', (x + seite * 0.42, 0.02, z + 0.16), (x + seite * 0.29, 0.8, z + 0.07), 0.028, 3, von)
        streifen('molbert', (x + seite * 0.12, 1.82, z - 0.04), (x + seite * 0.08, 2.12, z - 0.075), 0.03, 1, von)
    streifen('molbert', (x, 0.02, z - 0.6), (x, 0.8, z - 0.4), 0.025, 2, von)
    streifen('molbert', (x - 0.42, 0.835, z + 0.14), (x + 0.42, 0.835, z + 0.14), 0.03, 1, von)
    streifen('molbert', (x - 0.09, 1.955, z + 0.015), (x + 0.09, 1.955, z + 0.015), 0.04, 1, von)
    with gruppe((x, 0, z), 0):
        with ding('molbert', von=(2.6, -1.4), kasten=False):
            for s in (-1, 1):
                rohr('h_eiche', [(x + s * 0.42, 0.0, z + 0.16), (x + s * 0.08, 2.12, z - 0.075)], 0.022, seg=8)
            rohr('h_eiche', [(x, 0.0, z - 0.6), (x, 2.0, z - 0.09)], 0.02, seg=8)
            rohr('h_eiche', [(x - 0.34, 0.35, z + 0.115), (x + 0.34, 0.35, z + 0.115)], 0.016, seg=6)
            kiste('h_holz', x - 0.42, 0.8, z + 0.05, x + 0.42, 0.845, z + 0.17, r=0.008)                     # Ablage
            kiste('h_holz', x - 0.42, 0.845, z + 0.155, x + 0.42, 0.87, z + 0.17, r=0.004)
            kiste('h_holz', x - 0.09, 1.93, z - 0.04, x + 0.09, 1.98, z + 0.07, r=0.006)                    # Klemme oben
            kugel('messing', 0.018, x, 1.955, z + 0.085, seg=10, ringe=6)
        with ding('kholst', von=(2.6, -1.4), frei=True, plus=0.004):
            kiste('waesche', x - 0.375, 0.847, z + 0.06, x + 0.375, 1.805, z + 0.1, r=0.004)
            bild('portret', (x - 0.37, 0.852, z + 0.1025), (x + 0.37, 0.852, z + 0.1025), (x + 0.37, 1.8, z + 0.1025), (x - 0.37, 1.8, z + 0.1025))
        with ding('tryapka', von=(2.6, -1.4), frei=True):                                                   # Lappen hängt an der Ablage
            schlauch('h_senf', [(x + 0.3, 0.875, z + 0.17, 0.035), (x + 0.34, 0.79, z + 0.19, 0.045), (x + 0.33, 0.66, z + 0.19, 0.05), (x + 0.35, 0.58, z + 0.19, 0.022)], seg=9)


def _tube(x, y, z, grad, mat):
    with gruppe((x, y, z), grad):
        schlauch('alu', [(x - 0.055, y + 0.012, z, 0.004), (x - 0.04, y + 0.014, z, 0.017), (x + 0.04, y + 0.015, z, 0.015), (x + 0.055, y + 0.012, z, 0.006)], seg=10, flach=0.75)
        schlauch(mat, [(x - 0.015, y + 0.014, z, 0.0185), (x + 0.015, y + 0.0145, z, 0.0175)], seg=10, flach=0.8)
        kiste(mat, x + 0.053, y + 0.003, z - 0.009, x + 0.075, y + 0.021, z + 0.009, r=0.005)


def wagen():
    """Rollwagen mit Palette, Pinselglas, Tuben."""
    x1, x2, z1, z2 = 0.42, 1.14, -2.12, -1.66
    with ding('stolik', von=(1.9, -1.3)):
        kiste('h_holz', x1, 0.68, z1, x2, 0.72, z2, r=0.008)
    with ding('stolik', von=(1.9, -1.3)):
        kiste('h_holz', x1 + 0.03, 0.22, z1 + 0.03, x2 - 0.03, 0.245, z2 - 0.03, r=0.004)
        for x in (x1 + 0.03, x2 - 0.065):
            for z in (z1 + 0.03, z2 - 0.065):
                kiste('h_holz', x, 0.05, z, x + 0.035, 0.69, z + 0.035, r=0.004); kugel('dunkel', 0.028, x + 0.017, 0.028, z + 0.017, seg=10, ringe=6)
    with ding('palitra', von=(1.9, -1.3), frei=True):
        cx, cz = 0.68, -1.86
        dreh('h_eiche', [(0.21, 0), (0.215, 0.009), (0.21, 0.018)], 0, 0, 0, 26)
        from mathutils import Matrix
        w.TEILE[-1].data.transform(Matrix.Translation(w.P(cx, 0.722, cz)) @ Matrix.Diagonal((1.15, 0.82, 1, 1)))
        zylinder('h_holz_dunkel', 0.028, 0.004, cx + 0.13, 0.739, cz + 0.06, 14, fase=0.001)                   # Daumenloch
        for i, m in enumerate(('weiss', 'ms_gelb', 'ms_orange', 'ms_rot', 'ms_lila', 'ms_blau', 'ms_gruen')):
            a = math.radians(115 + i * 34)
            kugel(m, 0.028 + 0.004 * (i % 2), cx + 0.175 * math.cos(a), 0.742, cz - 0.12 * math.sin(a), sy=0.42, seg=10, ringe=6)
        kugel('ms_orange', 0.05, cx - 0.01, 0.738, cz + 0.02, sy=0.12, seg=12, ringe=6)
    with ding('banka', von=(1.9, -1.3), frei=True):                                                          # Glas mit Wasser und Pinseln
        dreh('porzellan', [(0.05, 0), (0.056, 0.015), (0.056, 0.12), (0.048, 0.125), (0.047, 0.13), (0.043, 0.128), (0.048, 0.02), (0, 0.018)], 1.02, 0.722, -1.98, 16)
    for dx, dz, hh in ((-0.07, 0.0, 0.34), (-0.03, -0.04, 0.38), (0.01, 0.03, 0.33), (0.05, -0.02, 0.36), (0.07, 0.03, 0.3)):
        streifen('kisti', (1.02 + dx * 0.56, 0.875, -1.98 + dz * 0.56), (1.02 + dx * 1.2, 0.722 + hh + 0.06, -1.98 + dz * 1.2), 0.014, 3, (1.9, -1.3))
    with ding('kisti', von=(1.9, -1.3), frei=True, kasten=False):
        for i, (dx, dz, m, hh) in enumerate(((-0.07, 0.0, 'ms_rot', 0.34), (-0.03, -0.04, 'ms_blau', 0.38), (0.01, 0.03, 'ms_gelb', 0.33), (0.05, -0.02, 'ms_gruen', 0.36), (0.07, 0.03, 'ms_lila', 0.3))):
            a, b = (1.02 + dx * 0.2, 0.75, -1.98 + dz * 0.2), (1.02 + dx, 0.722 + hh, -1.98 + dz)
            rohr(('h_holz', 'h_holz_dunkel', 'ms_rot')[i % 3], [a, b], 0.006, seg=6)
            d = [(q - p) / hh for p, q in zip(a, b)]
            rohr('alu', [b, tuple(q + v * 0.03 for q, v in zip(b, d))], 0.0085, seg=8)
            schlauch(m, [(*[q + v * s for q, v in zip(b, d)], rr) for s, rr in ((0.03, 0.008), (0.05, 0.012), (0.075, 0.002))], seg=8)
    with ding('tyubik', von=(1.9, -1.3), frei=True):
        _tube(0.96, 0.722, -1.74, 25, 'ms_blau'); _tube(1.06, 0.722, -1.83, -48, 'ms_rot'); _tube(0.83, 0.722, -2.06, 12, 'ms_gelb')
    with ding('kraski', von=(1.9, -1.3), frei=True):                                                          # unteres Fach: Farbkasten
        kiste('h_holz_dunkel', 0.52, 0.245, -2.05, 1.02, 0.3, -1.76, r=0.006)
        for i, m in enumerate(('ms_rot', 'ms_orange', 'ms_gelb', 'ms_gruen', 'ms_hell', 'ms_blau', 'ms_lila', 'weiss')):
            kiste(m, 0.545 + i * 0.058, 0.3, -2.02, 0.59 + i * 0.058, 0.315, -1.8, r=0.006)


def hocker():
    x, z = 2.3, -1.95
    with ding('taburetka', von=(3.0, -1.1)):
        zylinder('h_holz', 0.19, 0.045, x, 0.52, z, 22, fase=0.01)
    for a in range(4):
        c, s = math.cos(a * 1.571 + 0.78), math.sin(a * 1.571 + 0.78)
        streifen('taburetka', (x + c * 0.125, 0.5, z + s * 0.125), (x + c * 0.19, 0.02, z + s * 0.19), 0.02, 4, (3.0, -1.1))
    with ding('taburetka', von=(3.0, -1.1), kasten=False):
        for a in range(4):
            c, s = math.cos(a * 1.571 + 0.78), math.sin(a * 1.571 + 0.78)
            rohr('h_holz', [(x + c * 0.12, 0.53, z + s * 0.12), (x + c * 0.19, 0, z + s * 0.19)], 0.018, seg=6)
    with ding('albom', von=(3.0, -1.1), frei=True):
        kiste('h_buch_gruen', x - 0.12, 0.565, z - 0.1, x + 0.1, 0.572, z + 0.11, r=0)
        kiste('h_papier', x - 0.11, 0.572, z - 0.092, x + 0.092, 0.586, z + 0.102, r=0)
        bild('skizze_apfel', (x - 0.105, 0.5875, z + 0.097), (x + 0.087, 0.5875, z + 0.097), (x + 0.087, 0.5875, z - 0.087), (x - 0.105, 0.5875, z - 0.087))
    streifen('karandash', (x + 0.03, 0.6, z + 0.095), (x + 0.166, 0.599, z - 0.092), 0.006, 9, (3.0, -1.1))
    with ding('karandash', von=(3.0, -1.1), frei=True, kasten=False):
        rohr('ms_gelb', [(x + 0.03, 0.596, z + 0.095), (x + 0.15, 0.596, z - 0.07)], 0.007, seg=6)
        schlauch('h_eiche', [(x + 0.15, 0.596, z - 0.07, 0.007), (x + 0.166, 0.596, z - 0.092, 0.001)], seg=6)


def stillleben():
    x1, x2, z1, z2 = 3.0, 4.15, -4.18, -3.55
    kit.tisch('h_holz_dunkel', x1, z1, x2, z2, y=0.76, wort='stol', von=(2.9, -2.6))
    with ding('skatert', von=(2.9, -2.6), frei=True):                                                        # Karotuch, hängt vorn herab
        bild('tuch', (x1 + 0.06, 0.7625, z2 + 0.004), (x2 - 0.12, 0.7625, z2 + 0.004), (x2 - 0.12, 0.7625, z1 + 0.06), (x1 + 0.06, 0.7625, z1 + 0.06))
        bild('tuch', (x1 + 0.1, 0.43, z2 + 0.045), (x2 - 0.2, 0.5, z2 + 0.045), (x2 - 0.12, 0.762, z2 + 0.0045), (x1 + 0.06, 0.762, z2 + 0.0045))
    with ding('vaza', von=(2.9, -2.6), frei=True):                                                           # blaue Vase
        dreh('ms_blau', [(0.06, 0), (0.11, 0.07), (0.115, 0.13), (0.06, 0.23), (0.042, 0.27), (0.062, 0.31), (0.052, 0.31), (0.034, 0.27), (0, 0.24)], 3.32, 0.763, -3.95, 22)
    for dx, dy, dz in ((-0.14, 0.52, 0.04), (0.03, 0.62, -0.03), (0.15, 0.47, 0.06)):
        kit.zone('tsvetok', 3.32 + dx - 0.07, 0.763 + dy - 0.07, -3.95 + dz - 0.05, 3.32 + dx + 0.07, 0.763 + dy + 0.07, -3.95 + dz + 0.05, stueck=True, von=(2.9, -2.6))
        streifen('tsvetok', (3.32 + dx * 0.3, 1.08, -3.95 + dz * 0.2), (3.32 + dx, 0.71 + dy, -3.95 + dz), 0.015, 3, (2.9, -2.6))
    with ding('tsvetok', von=(2.9, -2.6), frei=True, kasten=False):                                          # Sonnenblumen
        for dx, dy, dz in ((-0.14, 0.52, 0.04), (0.03, 0.62, -0.03), (0.15, 0.47, 0.06)):
            rohr('h_blatt_dunkel', [(3.32, 1.02, -3.95), (3.32 + dx * 0.5, 0.763 + dy * 0.8, -3.95 + dz * 0.4), (3.32 + dx, 0.763 + dy, -3.95 + dz)], 0.007, seg=6)
            for i in range(11):
                a = i * 0.571
                kit.blatt(3.32 + dx + math.cos(a) * 0.03, 0.763 + dy + math.sin(a) * 0.03, -3.95 + dz, 90 if math.cos(a) > 0 else 270, abs(math.cos(a)) * 0.05 + 0.015, 0.03, hebung=math.sin(a) * 1.3, bogen=0, mat='h_senf', teile=2)
                kugel('ms_gelb', 0.02, 3.32 + dx + math.cos(a) * 0.052, 0.763 + dy + math.sin(a) * 0.052, -3.95 + dz, sy=1.0, seg=8, ringe=5)
            kugel('h_holz_dunkel', 0.036, 3.32 + dx, 0.763 + dy, -3.945 + dz, seg=12, ringe=8)
        for a, b in ((40, 0.7), (200, 0.6), (310, 0.9)):
            kit.blatt(3.32, 1.03, -3.95, a, 0.17, 0.07, hebung=b, bogen=0.8, mat='h_blatt')
    with ding('kuvshin', von=(2.9, -2.6), frei=True):
        dreh('h_ton', [(0.06, 0), (0.095, 0.06), (0.09, 0.14), (0.045, 0.21), (0.04, 0.24), (0.055, 0.27), (0.046, 0.27), (0.032, 0.23), (0, 0.2)], 3.92, 0.763, -3.92, 20)
        rohr('h_ton', [(3.96, 1.0, -3.92), (4.04, 0.98, -3.92), (4.045, 0.9, -3.92), (3.995, 0.86, -3.92)], 0.012, seg=8, rund=0.03)
    for i, (x, z, m) in enumerate(((3.56, -3.76, 'ms_rot'), (3.71, -3.82, 'ms_rot'), (3.66, -3.66, 'ms_gruen'))):
        with ding('yabloko', von=(2.9, -2.6), frei=True):
            kugel(m, 0.052, x, 0.812, z, sy=0.9, seg=16, ringe=10); rohr('h_holz_dunkel', [(x, 0.855, z), (x + 0.012, 0.885, z)], 0.0035, seg=5)
    # Gipskopf auf Säule
    x, z = 4.55, -4.15
    with ding('byust', von=(3.6, -2.8)):
        kiste('h_weissholz', x - 0.2, 0, z - 0.2, x + 0.2, 0.06, z + 0.2, r=0.008); zylinder('h_weissholz', 0.11, 0.9, x, 0.06, z, 18); kiste('h_weissholz', x - 0.17, 0.96, z - 0.17, x + 0.17, 1.0, z + 0.17, r=0.008)
    with ding('byust', von=(3.6, -2.8), frei=True):
        w.polster('ms_gips', x - 0.17, 1.0, z - 0.09, x + 0.17, 1.14, z + 0.09, r=0.05, wulst=0.02)
        zylinder('ms_gips', 0.048, 0.1, x, 1.12, z, 14)
        kugel('ms_gips', 0.11, x, 1.3, z, sy=1.14, seg=20, ringe=14)
        schlauch('ms_gips', [(x - 0.01, 1.325, z + 0.105, 0.006), (x - 0.022, 1.285, z + 0.125, 0.015)], seg=8)          # Nase
        for s in (-1, 1):
            kugel('ms_gips', 0.02, x + s * 0.042, 1.335, z + 0.092, sy=0.55, seg=10, ringe=6)
        for i in range(16):
            a = i * 0.42 - 3.2
            kugel('ms_gips', 0.042, x + 0.1 * math.sin(a), 1.37 + 0.05 * math.cos(a * 0.5), z - 0.02 + 0.09 * math.cos(a), seg=10, ringe=6)
        for i in range(5):
            kugel('ms_gips', 0.045, x - 0.07 + i * 0.035, 1.41, z + 0.02 * (i % 2), seg=10, ringe=6)


def fensterbrett():
    with ding('kot', von=(1.9, -2.9), frei=True):                                                             # Barsik sitzt im Fenster
        x, z, y = 1.62, -4.57, 0.85
        schlauch('h_fell', [(x, y + 0.02, z, 0.085), (x, y + 0.09, z + 0.005, 0.095), (x + 0.01, y + 0.17, z + 0.015, 0.068), (x + 0.015, y + 0.22, z + 0.02, 0.05)], seg=14)
        kugel('h_fell', 0.068, x + 0.015, y + 0.275, z + 0.03, sy=0.92, seg=16, ringe=10)
        for s in (-1, 1):
            dreh('h_fell', [(0.025, 0), (0, 0.055)], x + 0.015 + s * 0.042, y + 0.315, z + 0.03, 8)
            kugel('ms_gruen', 0.011, x + 0.015 + s * 0.026, y + 0.29, z + 0.092, seg=8, ringe=5)
            schlauch('h_fell', [(x + s * 0.045, y + 0.1, z + 0.08, 0.025), (x + s * 0.042, y + 0.012, z + 0.1, 0.028)], seg=8)
        kugel('h_rosa', 0.009, x + 0.015, y + 0.268, z + 0.098, seg=8, ringe=5)
        schlauch('h_fell', [(x - 0.05, y + 0.03, z, 0.03), (x - 0.15, y + 0.03, z + 0.06, 0.026), (x - 0.19, y + 0.0, z + 0.13, 0.022), (x - 0.19, y - 0.11, z + 0.165, 0.016)], seg=8)
    with ding('radio', von=(2.9, -2.8), frei=True):
        x, y, z = 3.62, 0.85, -4.55
        kiste('h_petrol', x - 0.17, y, z - 0.07, x + 0.17, y + 0.2, z + 0.06, r=0.025, seg=2)
        kiste('h_creme', x - 0.14, y + 0.035, z + 0.058, x + 0.02, y + 0.165, z + 0.066, r=0.004)
        for i in range(5):
            kiste('h_holz_dunkel', x - 0.13, y + 0.05 + i * 0.022, z + 0.064, x + 0.01, y + 0.06 + i * 0.022, z + 0.07, r=0)
        for dy in (0.06, 0.135):
            kugel('messing', 0.024, x + 0.095, y + dy, z + 0.062, seg=10, ringe=6)
        rohr('alu', [(x + 0.12, y + 0.2, z - 0.02), (x + 0.2, y + 0.5, z - 0.02)], 0.004, seg=5)


def sessel():
    """Sessel für das Modell, schaut nach Westen."""
    x1, x2, z1, z2 = 3.9, 4.7, -2.55, -1.75
    with ding('kreslo', von=(2.9, -1.4)):
        w.polster('h_rost', x1, 0.16, z1 + 0.04, x2 - 0.05, 0.46, z2 - 0.04, r=0.05)
        for x in (x1 + 0.05, x2 - 0.1):
            for z in (z1 + 0.1, z2 - 0.15):
                kiste('h_holz_dunkel', x, 0, z, x + 0.05, 0.17, z + 0.05, r=0)
    with ding('kreslo', von=(2.9, -1.4)):
        w.polster('h_rost', x2 - 0.18, 0.35, z1 + 0.02, x2 + 0.06, 1.12, z2 - 0.02, r=0.08)
    for z in (z1 - 0.03, z2 - 0.1):
        with ding('kreslo', von=(2.9, -1.4)):
            w.polster('h_rost', x1 + 0.06, 0.3, z, x2, 0.66, z + 0.13, r=0.05)
    with ding('podushka', von=(2.9, -1.4), frei=True):
        w.polster('h_senf', x2 - 0.27, 0.62, z1 + 0.16, x2 - 0.15, 0.96, z2 - 0.16, r=0.05, wulst=0.035)


def regal_ost(r):
    x1 = 4.66
    hoehen = kit.regal('h_eiche', x1, 0, -1.45, 4.99, 1.6, -0.35, boeden=3, wort='stellazh', offen='-x', von=(3.6, -0.9))
    for i, (z, m) in enumerate(((-1.28, 'ms_rot'), (-1.07, 'ms_blau'), (-0.86, 'ms_gelb'), (-0.62, 'ms_gruen'))):
        with ding('kraski', von=(3.6, -0.9), frei=True):                                                     # Farbdosen
            y = hoehen[0]
            dreh_bild('dose', [(0.08, 0), (0.08, 0.15)], x1 + 0.15, y, z, seg=20, blick=-90)
            zylinder(m, 0.078, 0.006, x1 + 0.15, y + 0.147, z, 20, fase=0.001); zylinder('alu', 0.084, 0.008, x1 + 0.15, y + 0.142, z, 20, fase=0.001)
            schlauch(m, [(x1 + 0.069, y + 0.15, z + 0.02, 0.008), (x1 + 0.065, y + 0.1, z + 0.025, 0.012), (x1 + 0.066, y + 0.08, z + 0.026, 0.004)], seg=8)
    y = hoehen[1]
    kit.buecher(-1.38, -0.95, y, 4.72, tief=0.19, hoch=0.3, achse='z', saat=7, wort='knigi', von=(3.6, -0.9))
    with ding('chaynik', von=(3.6, -0.9), frei=True):
        dreh('porzellan', [(0.055, 0), (0.09, 0.04), (0.09, 0.09), (0.05, 0.14), (0.025, 0.15), (0.03, 0.17), (0, 0.175)], 4.82, y, -0.73, 20)
        schlauch('porzellan', [(4.82, y + 0.05, -0.65, 0.022), (4.82, y + 0.1, -0.59, 0.014), (4.82, y + 0.13, -0.56, 0.009)], seg=8)
        rohr('porzellan', [(4.82, y + 0.12, -0.8), (4.82, y + 0.13, -0.86), (4.82, y + 0.06, -0.86), (4.82, y + 0.04, -0.8)], 0.01, seg=8, rund=0.03)
    with ding('chashka', von=(3.6, -0.9), frei=True):
        dreh('ms_hell', [(0.028, 0), (0.042, 0.075), (0.037, 0.075), (0.028, 0.015), (0, 0.015)], 4.75, y, -0.49, 16)
        rohr('ms_hell', [(4.75, y + 0.06, -0.45), (4.75, y + 0.06, -0.42), (4.75, y + 0.025, -0.42), (4.75, y + 0.025, -0.455)], 0.006, seg=6, rund=0.015)
    y = hoehen[2]
    with ding('korobka', von=(3.6, -0.9), frei=True):
        kiste('h_karton', 4.7, y, -1.35, 4.96, y + 0.2, -0.98, r=0.006); kiste('h_karton', 4.69, y + 0.17, -1.36, 4.965, y + 0.215, -0.97, r=0.006)
    topfpflanze(4.82, hoehen[3], -0.7, 0.36, wort='tsvetok', r=0.08, von=(3.6, -0.9))
    r.bild('sonnen', 'O', -3.55, 1.75, 0.55, 0.7)
    r.bild('katze', 'O', -2.75, 1.8, 0.42, 0.51, rahmen='messing')
    r.bild('abstrakt', 'O', -2.05, 1.72, 0.45, 0.45, rahmen='h_weissholz')


def westwand(r):
    # Waschbecken
    z = -0.85
    with ding('rakovina', von=(1.7, -1.0)):
        kiste('porzellan', 0.0, 0.72, z - 0.3, 0.42, 0.78, z + 0.3, r=0.015)
        for a in ((0.0, z - 0.3, 0.05, z + 0.3), (0.37, z - 0.3, 0.42, z + 0.3), (0.05, z - 0.3, 0.37, z - 0.25), (0.05, z + 0.25, 0.37, z + 0.3)):
            kiste('porzellan', a[0], 0.779, a[1], a[2], 0.87, a[3], r=0.015)
        kiste('porzellan', 0.0, 0.0, z - 0.07, 0.16, 0.73, z + 0.07, r=0.03)
    for dz, m in ((-0.09, 'ms_blau'), (0.05, 'ms_rot'), (0.12, 'ms_gelb')):                                    # Farbspuren im Becken
        with ding('klyaksa', von=(1.7, -1.0), frei=True):
            zylinder(m, 0.035, 0.002, 0.2 + dz * 0.3, 0.7805, z + dz, 12, fase=0.0005)
    for a, b in (((0.04, 0.89, z), (0.04, 1.06, z)), ((0.04, 1.06, z), (0.19, 1.06, z)), ((0.19, 1.06, z), (0.19, 1.0, z))):
        streifen('kran', a, b, 0.02, 3, (1.7, -1.0))
    for s in (-0.09, 0.09):
        streifen('kran', (0.02, 0.92, z + s), (0.06, 0.92, z + s), 0.018, 1, (1.7, -1.0))
    with ding('kran', von=(1.7, -1.0), frei=True, kasten=False):
        rohr('chrom', [(0.04, 0.87, z), (0.04, 1.06, z), (0.19, 1.06, z), (0.19, 1.0, z)], 0.016, seg=10, rund=0.05)
        for s in (-0.09, 0.09):
            zylinder('chrom', 0.012, 0.05, 0.04, 0.87, z + s, 10); kiste('chrom', 0.015, 0.915, z + s - 0.035, 0.065, 0.932, z + s + 0.035, r=0.006)
    with ding('mylo', von=(1.7, -1.0), frei=True):
        w.polster('h_rosa', 0.06, 0.87, z + 0.17, 0.16, 0.905, z + 0.29, r=0.016, wulst=0.006, fein=2)
    with ding('polotentse', von=(1.7, -1.0), frei=True):
        kiste('messing', 0.0, 1.34, z + 0.48, 0.05, 1.37, z + 0.52, r=0.004)
        schlauch('h_frottee', [(0.05, 1.36, z + 0.5, 0.025), (0.065, 1.22, z + 0.5, 0.075), (0.065, 0.95, z + 0.5, 0.09), (0.06, 0.82, z + 0.5, 0.085)], seg=10, flach=1.0)
    # Schürze am Haken, voller Farbflecken
    z = -3.15
    with ding('fartuk', von=(1.7, -2.8), frei=True):
        kiste('messing', 0.0, 1.73, z - 0.02, 0.06, 1.76, z + 0.02, r=0.004)
        rohr('h_blau', [(0.04, 1.75, z), (0.035, 1.56, z - 0.11)], 0.008, seg=6); rohr('h_blau', [(0.04, 1.75, z), (0.035, 1.56, z + 0.11)], 0.008, seg=6)
        kiste('h_blau', 0.012, 1.25, z - 0.14, 0.04, 1.58, z + 0.14, r=0.012)
        kiste('h_blau', 0.012, 0.72, z - 0.24, 0.045, 1.26, z + 0.24, r=0.014)
        kiste('h_blau', 0.04, 0.9, z - 0.13, 0.058, 1.08, z + 0.13, r=0.008)
        for i, (dy, dz, m, q) in enumerate(((1.4, -0.05, 'ms_rot', 0.035), (1.15, 0.12, 'ms_gelb', 0.04), (0.85, -0.14, 'weiss', 0.032), (1.33, 0.08, 'ms_gruen', 0.022), (0.95, 0.04, 'ms_orange', 0.028), (1.19, -0.15, 'ms_hell', 0.025))):
            kugel(m, q, 0.04 + (0.02 if 0.9 < dy < 1.1 else 0), dy, z + dz, sy=0.8, seg=10, ringe=6)
            w.TEILE[-1].data.transform(__import__('mathutils').Matrix.Translation(w.P(0.045, 0, 0)) @ __import__('mathutils').Matrix.Diagonal((0.18, 1, 1, 1)) @ __import__('mathutils').Matrix.Translation(-w.P(0.04 + (0.02 if 0.9 < dy < 1.1 else 0), 0, 0)))
    # Skizzen, mit Reißzwecken angeheftet
    for feld, zz, y, b, h in (('skizze_hand', -4.05, 1.72, 0.33, 0.44), ('skizze_auge', -3.6, 1.86, 0.33, 0.44), ('skizze_apfel', -3.78, 1.34, 0.4, 0.32)):
        with ding('eskiz', von=(1.8, -3.0), frei=True):
            bild(feld, (0.012, y - h / 2, zz + b / 2), (0.012, y - h / 2, zz - b / 2), (0.014, y + h / 2, zz - b / 2), (0.014, y + h / 2, zz + b / 2))
            kugel('ms_rot', 0.014, 0.018, y + h / 2 - 0.025, zz, seg=8, ringe=5)


def ecken(r):
    # an die Ziegelwand gelehnte Leinwände (Nordwestecke)
    for i, (feld, z, b, h) in enumerate((('leer', -4.05, 0.72, 0.95), ('meer2', -3.9, 0.55, 0.7))):
        x = 0.1 + i * 0.075
        with ding('kholst', von=(1.6, -3.4)):
            f = 'leer'
            lu, ru = (x + 0.14, 0.0, z + b / 2), (x + 0.14, 0.0, z - b / 2)
            ro, lo = (x, h - i * 0.1, z - b / 2), (x, h - i * 0.1, z + b / 2)
            bild(f, lu, ru, ro, lo)
            for a, c in ((lu, lo), (ru, ro), (lo, ro)):
                rohr('h_eiche', [a, c], 0.014, seg=6)
    # leere Rahmen an der Nordwand links vom Fenster
    for i, (x1, x2, h, m) in enumerate(((0.3, 0.98, 0.78, 'messing'), (0.45, 0.92, 0.52, 'h_holz_dunkel'))):
        z0 = -4.42 + i * 0.09
        with ding('rama', von=(1.6, -3.3)):
            pts = [(x1, 0.02, z0), (x2, 0.02, z0), (x2, h, z0 - 0.13), (x1, h, z0 - 0.13)]
            for a, b in zip(pts, pts[1:] + pts[:1]):
                rohr(m, [a, b], 0.028, seg=8)
    r.bild('landschaft', 'N', 0.62, 1.65, 0.7, 0.49)
    # Farbeimer
    with ding('vedro', von=(1.8, -0.9)):
        x, z = 0.5, -1.45
        dreh('alu', [(0.12, 0), (0.15, 0.27), (0.158, 0.285), (0.142, 0.285), (0.135, 0.24), (0, 0.24)], x, 0, z, 22)
        zylinder('ms_hell', 0.136, 0.008, x, 0.245, z, 22, fase=0.001)
        rohr('stahl', [(x - 0.155, 0.27, z), (x - 0.11, 0.37, z + 0.07), (x + 0.11, 0.37, z + 0.07), (x + 0.155, 0.27, z)], 0.005, seg=6, rund=0.05)
        schlauch('ms_hell', [(x + 0.06, 0.285, z + 0.135, 0.012), (x + 0.066, 0.21, z + 0.146, 0.016), (x + 0.064, 0.17, z + 0.141, 0.004)], seg=8)


def kleckse():
    """Farbkleckse auf den Dielen rund um die Staffelei."""
    import random
    rnd = random.Random(12)
    farben = ['ms_rot', 'ms_gelb', 'ms_blau', 'ms_gruen', 'ms_orange', 'ms_lila', 'weiss']
    for gx, gz, n in ((1.9, -2.5, 9), (1.3, -2.45, 5), (2.65, -3.15, 4), (3.1, -1.35, 3)):
        with ding('klyaksa', von=(2.6, -1.0), frei=True, plus=0.012):
            m = rnd.choice(farben)
            x, z = gx + rnd.uniform(-0.1, 0.1), gz + rnd.uniform(-0.1, 0.1)
            zylinder(m, rnd.uniform(0.04, 0.075), 0.0025, x, 0.001, z, 14, fase=0.0005)
            for i in range(n):
                a, d = rnd.uniform(0, 6.28), rnd.uniform(0.06, 0.19)
                zylinder(m if i % 3 else rnd.choice(farben), rnd.uniform(0.008, 0.026), 0.0025, x + math.cos(a) * d, 0.0012 + i * 0.0001, z + math.sin(a) * d, 9, fase=0.0005)
