"""Zahnarztpraxis (Modul zubnoy), 6,4 × 5,0 m: Behandlungsstuhl in der Mitte, Schrankzeile im Norden, Schreibtisch mit Kiefermodell im Osten."""
import math

import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, gruppe, kiste, kugel, material, rohr, schlauch, topfpflanze, zylinder, dreh

AUGEN = [(0.4, -4.3, 6.0, -0.3)]
RASTER = 0.42
MITTEL = 0.64
WELT = (0.07, 0.075, 0.08)
FLAECHEN = kit.flaechen_json
B, T, H = 6.4, 5.0, 2.75


def _liegend(x, y, z):
    from mathutils import Matrix
    return Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Translation(-w.P(x, 0, 0))


def teile(mat, ab, radius, n):
    """Schräges Rohr in n Stücken: jedes bekommt einen engen Klickquader, statt eines großen über alles."""
    a, b = ab
    for i in range(n):
        rohr(mat, [tuple(p + (q - p) * i / n for p, q in zip(a, b)), tuple(p + (q - p) * (i + 1) / n for p, q in zip(a, b))], radius, seg=10)


def bau():
    stoffe.alles(); kit.tafel('zubnoy')
    material('zb_wand', '#e6eef4', 'korn', 0.5, glanz=0.08, rau=0.85)
    material('zb_boden', '#cfd8dc', 'bodenfliese', 0.8, glanz=0.6, rau=0.22, laengs=False)
    material('zb_sitz', '#3f9aa4', 'leder', 0.4, glanz=0.5, rau=0.35)
    material('zb_gum', '#d9707c', glanz=0.45, rau=0.35)
    material('zb_zahn', '#f8f4e8', glanz=0.6, rau=0.2)
    material('zb_zunge', '#c2545c', glanz=0.35, rau=0.45)
    material('zb_dentin', '#e2c890', glanz=0.3, rau=0.5)
    material('zb_lampe', '#fff4d8', leuchtet=1.4)
    r = Raum(B, T, H, waende='zb_wand', boden='zb_boden', fenster=[('W', -3.3, -1.8, 0.95, 2.2)], tueren=[('S', 4.8, 5.7, 2.1)], aussicht='garten')
    r.heizung('W', -3.2, -1.9); r.schalter('S', 4.55); r.steckdose('N', 3.55, y=1.1); r.steckdose('O', -0.9)
    stuhlanlage(); schrankzeile(r); waende(r); schreibtisch(); kleines(r)
    for x, z in ((2.2, -2.2), (4.9, -3.4)):
        kit.deckenlampe(x, z, H, r=0.28, art='flach', watt=36, farbe=(1.0, 0.97, 0.93))
    aufhellung(r, 34)


def stuhlanlage():
    zc = -2.55
    with ding('kreslo', von=(3.0, -1.2)):                                              # Säule und Sitz
        zylinder('h_lack', 0.3, 0.07, 2.9, 0.0, zc, 24, fase=0.02); zylinder('h_lack', 0.14, 0.34, 2.9, 0.07, zc, 20)
        w.polster('zb_sitz', 2.45, 0.4, zc - 0.31, 3.4, 0.5, zc + 0.31, r=0.045, ohne=())
    with ding('kreslo', von=(3.0, -1.2), frei=True, kasten=False):                     # Rückenlehne mit Kopfstütze, angekippt
        with gruppe((2.6, 0.46, zc), -40, 'z'):
            w.polster('zb_sitz', 1.68, 0.4, zc - 0.29, 2.58, 0.5, zc + 0.29, r=0.045, ohne=())
            w.polster('zb_sitz', 1.38, 0.44, zc - 0.15, 1.66, 0.54, zc + 0.15, r=0.045, ohne=())
    for i in range(8):                                                                 # Treppe aus engen Flächen entlang der Schräge
        s = 0.08 + i * 0.15
        x, y, br = 2.6 - s * 0.766, 0.46 + s * 0.643, 0.29 if i < 6 else 0.15
        kit.zone('kreslo', x - 0.065, y - 0.075, zc - br, x + 0.065, y + 0.055, zc + br, stueck=True, von=(3.0, -1.2))
    with ding('kreslo', von=(3.0, -1.2)):                                              # Beinteil und Armlehnen
        w.polster('zb_sitz', 3.42, 0.39, zc - 0.27, 4.0, 0.47, zc + 0.27, r=0.035, ohne=())
        kiste('h_lack', 3.82, 0.0, zc - 0.05, 3.9, 0.4, zc + 0.05, r=0.01)
        for dz in (-0.39, 0.33):
            w.polster('zb_sitz', 2.6, 0.62, zc + dz, 3.0, 0.68, zc + dz + 0.06, r=0.02, ohne=(), fein=2)
            rohr('chrom', [(2.9, 0.45, zc + dz + 0.03), (2.9, 0.63, zc + dz + 0.03)], 0.015, seg=8)
    with ding('salfetka', von=(3.0, -1.2), frei=True):                                 # Latz hängt über der Armlehne
        w.polster('h_blau', 2.66, 0.66, zc + 0.31, 2.94, 0.702, zc + 0.41, r=0.012, ohne=(), fein=2)
        kiste('h_blau', 2.67, 0.46, zc + 0.405, 2.93, 0.69, zc + 0.418, r=0.004)
    # Lampe: Säule hinter dem Stuhl, Arm nach vorn über den Kopf
    with ding('lampa', von=(3.0, -1.2), frei=True):
        rohr('h_lack', [(1.45, 0, zc - 0.6), (1.45, 1.96, zc - 0.6)], 0.028, seg=10)
        teile('h_lack', [(1.45, 1.95, zc - 0.6), (2.15, 1.98, zc - 0.25)], 0.028, 4); teile('h_lack', [(2.15, 1.98, zc - 0.25), (2.2, 1.81, zc - 0.05)], 0.028, 2)
        w.polster('h_lack', 2.04, 1.74, zc - 0.17, 2.36, 1.82, zc + 0.09, r=0.035, ohne=())
        with gruppe((2.2, 1.75, zc - 0.04), 18, 'x'):
            kiste('zb_lampe', 2.08, 1.732, zc - 0.13, 2.32, 1.742, zc + 0.05, r=0)
        for x in (2.0, 2.4):
            rohr('chrom', [(x, 1.75, zc - 0.04), (x, 1.66, zc - 0.04)], 0.012, seg=8)
    # Instrumententisch nördlich am Stuhl
    zt = -3.14
    with ding('stolik', von=(3.0, -1.2), frei=True):
        kiste('h_lack', 2.22, 0.92, zt - 0.34, 2.82, 0.95, zt + 0.2, r=0.004); kiste('h_lack', 2.82, 0.92, zt - 0.34, 3.76, 0.95, zt + 0.2, r=0.004)
        for z in (zt - 0.34, zt + 0.18):
            kiste('h_lack', 2.22, 0.95, z, 3.76, 0.962, z + 0.02, r=0.004)
        teile('chrom', [(2.9, 0.35, zc - 0.1), (2.9, 0.6, zt)], 0.028, 3); rohr('chrom', [(2.9, 0.59, zt), (2.9, 0.92, zt)], 0.028, seg=10)
    with ding('zerkaltse', von=(3.0, -1.2), frei=True, plus=0.008):                    # groß dargestellt: Stiel und runder Spiegel
        rohr('chrom', [(2.38, 0.966, zt + 0.14), (2.38, 0.966, zt - 0.14)], 0.014, seg=8); zylinder('spiegel', 0.06, 0.016, 2.38, 0.952, zt - 0.2, 20, fase=0.004)
    with ding('zond', von=(3.0, -1.2), frei=True, plus=0.008):
        rohr('stahl', [(2.68, 0.966, zt + 0.14), (2.68, 0.966, zt - 0.16)], 0.012, seg=8)
        rohr('stahl', [(2.68, 0.966, zt - 0.16), (2.68, 1.02, zt - 0.22), (2.72, 1.0, zt - 0.25)], 0.008, seg=6)
    with ding('shprits', von=(3.0, -1.2), frei=True, plus=0.008):
        rohr('glas', [(2.91, 0.974, zt + 0.06), (2.91, 0.974, zt - 0.14)], 0.022, seg=12); rohr('chrom', [(2.91, 0.974, zt - 0.14), (2.91, 0.974, zt - 0.28)], 0.007, seg=6)
        rohr('chrom', [(2.91, 0.974, zt + 0.13), (2.91, 0.974, zt + 0.06)], 0.012, seg=8); kiste('h_blau', 2.87, 0.952, zt + 0.13, 2.95, 0.992, zt + 0.15, r=0.004)
    with ding('bormashina', von=(3.0, -1.2), frei=True):                               # zwei Handstücke in der Halterung, Schläuche
        kiste('h_grau', 3.38, 0.95, zt - 0.14, 3.72, 0.99, zt + 0.14, r=0.006)
        for x in (3.46, 3.64):
            teile('chrom', [(x, 1.005, zt + 0.1), (x, 1.08, zt + 0.0)], 0.026, 3); teile('chrom', [(x, 1.08, zt + 0.0), (x, 1.11, zt - 0.09)], 0.026, 2); rohr('stahl', [(x, 1.11, zt - 0.09), (x, 1.08, zt - 0.17)], 0.007, seg=5)
            bahn = [(x, 1.005, zt + 0.1), (x, 0.9, zt + 0.24), (x, 0.72, zt + 0.2), (x, 0.66, zt + 0.06)]
            for a, b in zip(bahn, bahn[1:]):
                teile('h_grau', [a, b], 0.009, 2)
    with ding('pedal', von=(3.0, -1.2), frei=True):
        kiste('dunkel', 3.8, 0.001, -3.33, 4.04, 0.045, -3.15, r=0.012); kiste('stahl', 3.84, 0.045, -3.3, 4.0, 0.058, -3.19, r=0.004)
    # Spuckbecken mit Becher und Sauger südlich neben dem Kopf
    zs = -1.95
    with ding('plevatelnitsa', von=(2.2, -1.0)):
        dreh('h_lack', [(0.14, 0), (0.1, 0.04), (0.055, 0.1), (0.055, 0.66), (0.07, 0.7)], 2.0, 0, zs, 20)
        dreh('porzellan', [(0.07, 0), (0.15, 0.06), (0.165, 0.1), (0.145, 0.1), (0.12, 0.055), (0.03, 0.03), (0, 0.03)], 2.0, 0.7, zs, 24)
        rohr('chrom', [(2.14, 0.79, zs - 0.03), (2.14, 0.9, zs - 0.03), (2.05, 0.89, zs - 0.01)], 0.008, seg=8, rund=0.03)
    with ding('stakanchik', von=(2.2, -1.0), frei=True, plus=0.012):
        kiste('h_lack', 1.52, 0.74, zs - 0.07, 1.66, 0.76, zs + 0.07, r=0.008); dreh('glas_blau', [(0.026, 0), (0.035, 0.09), (0.032, 0.09), (0.024, 0.006), (0, 0.006)], 1.59, 0.761, zs, 16)
        kiste('h_lack', 1.66, 0.74, zs - 0.015, 1.95, 0.755, zs + 0.015, r=0)
    with ding('slyunootsos', von=(2.2, -1.0), frei=True, plus=0.012):
        kiste('h_grau', 2.3, 0.6, zs + 0.0, 2.44, 0.64, zs + 0.08, r=0.008); rohr('h_grau', [(2.02, 0.45, zs), (2.3, 0.5, zs + 0.04), (2.37, 0.62, zs + 0.04)], 0.012, seg=8, rund=0.06)
        rohr('h_blau', [(2.37, 0.62, zs + 0.04), (2.37, 0.72, zs + 0.04), (2.41, 0.8, zs + 0.04)], 0.012, seg=8, rund=0.03); rohr('h_waesche', [(2.41, 0.8, zs + 0.04), (2.47, 0.81, zs + 0.04)], 0.006, seg=6)
    with ding('stul', von=(2.0, -1.8)):                                                # Rollhocker des Arztes
        for i in range(5):
            a = i * 1.257
            rohr('chrom', [(1.0, 0.07, -3.0), (1.0 + 0.24 * math.sin(a), 0.05, -3.0 + 0.24 * math.cos(a))], 0.018, seg=8)
            kugel('dunkel', 0.03, 1.0 + 0.24 * math.sin(a), 0.03, -3.0 + 0.24 * math.cos(a), seg=8, ringe=6)
        rohr('chrom', [(1.0, 0.07, -3.0), (1.0, 0.47, -3.0)], 0.028, seg=10); zylinder('zb_sitz', 0.18, 0.08, 1.0, 0.47, -3.0, 24, fase=0.025)


def schrankzeile(r):
    with ding('shkaf', von=(2.0, -3.6)):
        kiste('h_lack', 0.1, 0.08, -T + 0.002, 3.7, 0.86, -4.46, r=0.008); kiste('h_grau', 0.14, 0, -T + 0.02, 3.66, 0.08, -4.52, r=0)
        for i in range(6):
            x = 0.14 + i * 0.593
            kiste('h_weissholz', x, 0.14, -4.462, x + 0.57, 0.8, -4.446, r=0.006); rohr('chrom', [(x + 0.18, 0.72, -4.43), (x + 0.39, 0.72, -4.43)], 0.008, seg=6)
        kiste('h_grau', 0.08, 0.86, -T + 0.003, 3.74, 0.9, -4.42, r=0.008)
    for x1, x2 in ((0.1, 0.8), (2.35, 3.7)):
        with ding('shkaf', von=(2.0, -3.6), frei=True):
            kiste('h_lack', x1, 1.65, -T + 0.002, x2, 2.3, -4.66, r=0.008)
            n = 2
            for i in range(n):
                a = x1 + 0.02 + i * (x2 - x1 - 0.02) / n
                kiste('h_weissholz', a, 1.68, -4.662, a + (x2 - x1 - 0.06) / n, 2.27, -4.648, r=0.006); rohr('chrom', [(a + 0.05, 1.78, -4.63), (a + 0.05, 1.9, -4.63)], 0.007, seg=6)
    with ding('rakovina', von=(2.0, -3.6), frei=True):
        kiste('porzellan', 1.05, 0.902, -4.86, 1.55, 0.93, -4.48, r=0.012); kiste('chrom', 1.11, 0.928, -4.8, 1.49, 0.933, -4.54, r=0)
        rohr('chrom', [(1.3, 0.93, -4.83), (1.3, 1.14, -4.83), (1.3, 1.13, -4.66)], 0.016, seg=10, rund=0.06)
    with ding('mylo', von=(2.0, -3.6), frei=True, plus=0.012):
        zylinder('h_rosa', 0.032, 0.13, 0.9, 0.902, -4.78, 14); rohr('chrom', [(0.9, 1.03, -4.78), (0.9, 1.07, -4.78), (0.9, 1.07, -4.72)], 0.007, seg=6)
    with ding('bumazhnye', von=(2.0, -3.6), frei=True):
        kiste('h_lack', 0.92, 1.3, -T + 0.002, 1.2, 1.62, -4.88, r=0.012); kiste('h_waesche', 0.97, 1.2, -4.9, 1.15, 1.31, -4.892, r=0)
    with ding('vata', von=(2.0, -3.6), frei=True):
        dreh('chrom', [(0.07, 0), (0.09, 0.03), (0.082, 0.03), (0.065, 0.008), (0, 0.008)], 0.5, 0.901, -4.7, 16)
        for i, (dx, dz) in enumerate(((-0.02, 0.012), (0.02, -0.012), (0.005, 0.03))):
            rohr('h_waesche', [(0.46 + dx, 0.93 + i * 0.008, -4.69 + dz), (0.53 + dx, 0.93 + i * 0.008, -4.71 + dz)], 0.016, seg=8)
    with ding('perchatki', von=(2.0, -3.6), frei=True):
        kiste('h_blau', 1.95, 0.902, -4.82, 2.2, 1.02, -4.62, r=0.008)
        for dx in (0.0, 0.035, 0.07):
            schlauch('zb_sitz', [(2.02 + dx, 1.02, -4.72, 0.012), (2.03 + dx * 1.2, 1.07, -4.7, 0.014), (2.05 + dx * 1.4, 1.09, -4.68, 0.008)], seg=8)
    with ding('maska', von=(2.0, -3.6), frei=True):
        kiste('h_lack', 2.3, 0.902, -4.82, 2.52, 0.93, -4.62, r=0.006)
        for i in range(3):
            w.polster('h_waesche', 2.32, 0.93 + i * 0.016, -4.8 + i * 0.01, 2.49, 0.946 + i * 0.016, -4.66 + i * 0.01, r=0.007, rippen=3, achse='z', tief=0.004, fein=2, ohne=())
        rohr('h_grau', [(2.32, 0.975, -4.7), (2.29, 0.98, -4.66), (2.32, 0.975, -4.64)], 0.004, seg=5, rund=0.02)
    with ding('sterilizator', von=(2.6, -3.6), frei=True):
        kiste('stahl', 2.68, 0.902, -4.88, 3.22, 1.2, -4.54, r=0.02, seg=2); kiste('dunkel', 2.72, 0.94, -4.542, 3.04, 1.16, -4.532, r=0.004)
        for y, m in ((1.1, 'h_gruen'), (1.03, 'h_rot'), (0.97, 'h_lack')):
            kugel(m, 0.012, 3.13, y, -4.54, seg=8, ringe=6)
    with ding('korobka', von=(3.0, -3.6), frei=True):
        kiste('h_karton', 3.34, 0.902, -4.84, 3.62, 1.06, -4.6, r=0.008); kiste('h_lack', 3.36, 1.06, -4.83, 3.6, 1.075, -4.61, r=0.004)
    with ding('urna', von=(3.6, -3.5)):
        dreh('stahl', [(0.12, 0), (0.14, 0.42), (0.147, 0.44), (0.12, 0.44), (0.11, 0.05), (0, 0.05)], 3.92, 0, -4.72, 20)


def nord(feld, x1, x2, y1, y2, z=-T + 0.02, mat='w_bilder'):
    bild(feld, (x1, y1, z), (x2, y1, z), (x2, y2, z), (x1, y2, z), mat=mat)


def ost(feld, z1, z2, y1, y2, x=B - 0.02):
    bild(feld, (x, y1, z1), (x, y1, z2), (x, y2, z2), (x, y2, z1))


def waende(r):
    with ding('snimok', von=(4.2, -3.6), frei=True):                                   # Leuchtkasten
        kiste('h_lack', 4.12, 1.22, -T + 0.002, 4.94, 1.8, -4.94, r=0.01)
        nord('snimok', 4.16, 4.9, 1.26, 1.76, z=-4.937, mat='w_glasur')
    x0 = -T + 0.001
    kiste('h_petrol', 5.15, 0.98, x0, 6.11, 2.22, -T + 0.014, r=0.004)                 # Lehrtafel: der Zahn im Schnitt
    nord('lehrtafel', 5.17, 6.09, 1.0, 2.2, z=-T + 0.016)
    kit.zone('plakat', 5.15, 0.98, x0, 6.11, 2.22, -T + 0.014, stueck=True, von=(5.2, -3.8))   # Tafel hinter dem Zahn
    z0 = -T + 0.018
    cx = 5.63
    # Alle Teile des Zahns liegen NEBENeinander in einer Ebene – so hat jedes seine eigene Klickfläche ohne Überdeckung
    def scheibe(mat, x1, y1, x2, y2, r, dick=0.012):
        w.polster(mat, cx + x1, y1, z0, cx + x2, y2, z0 + dick, r=r, fein=2, ohne=('-z',))
    with ding('emal', von=(5.3, -3.7), frei=True, plus=0.0):
        scheibe('zb_zahn', -0.07, 1.80, 0.22, 1.93, 0.05)
    with ding('plomba', von=(5.3, -3.7), frei=True, plus=0.0):
        scheibe('stahl', -0.22, 1.80, -0.075, 1.93, 0.04)
    with ding('nerv', von=(5.3, -3.7), frei=True, plus=0.0):
        scheibe('h_rot', -0.075, 1.58, 0.075, 1.795, 0.045)
    for s in (-1, 1):
        scheibe('zb_dentin', min(s * 0.08, s * 0.2), 1.58, max(s * 0.08, s * 0.2), 1.795, 0.02)       # Zahnbein, ohne Namen: zählt zur Tafel
    with ding('koren', von=(5.3, -3.7), frei=True, plus=0.0):
        for s in (-1, 1):
            scheibe('zb_dentin', min(s * 0.05, s * 0.19), 1.40, max(s * 0.05, s * 0.19), 1.575, 0.03)
            scheibe('zb_dentin', min(s * 0.07, s * 0.16), 1.22, max(s * 0.07, s * 0.16), 1.40, 0.035)
    for s in (-1, 1):                                                                  # Wurzelkanäle: nur Schmuck, ohne Namen
        schlauch('h_rot', [(cx + s * 0.03, 1.6, z0 + 0.016, 0.018), (cx + s * 0.11, 1.45, z0 + 0.016, 0.012), (cx + s * 0.115, 1.26, z0 + 0.016, 0.005)], seg=8, flach=0.3)
    for zz in (0,):
        with ding('diplom', von=(5.2, -2.6), frei=True):
            kiste('h_holz', B - 0.014, 1.5, -2.82, B - 0.002, 1.93, -2.22, r=0.004); ost('diplom', -2.78, -2.26, 1.54, 1.89, x=B - 0.016)
    with ding('kalendar', von=(5.2, -3.6), frei=True):
        kiste('h_papier', B - 0.012, 1.45, -4.12, B - 0.002, 1.87, -3.8, r=0); ost('kalender', -4.11, -3.81, 1.46, 1.86, x=B - 0.014)
    with ding('chasy', von=(5.2, -1.6), frei=True):
        ost_uhr()
    with ding('plakat', von=(1.8, -1.6), frei=True):
        kiste('h_lack', 1.38, 1.14, -0.012, 2.0, 2.02, -0.001, r=0)
        bild('zahnposter', (1.98, 1.16, -0.014), (1.4, 1.16, -0.014), (1.4, 2.0, -0.014), (1.98, 2.0, -0.014))
    with ding('nakleyka', von=(2.9, -1.5), frei=True):
        kiste('h_eiche', 2.34, 1.18, -0.016, 3.0, 1.68, -0.001, r=0.004)
        bild('sticker', (2.98, 1.2, -0.018), (2.36, 1.2, -0.018), (2.36, 1.66, -0.018), (2.98, 1.66, -0.018))


def ost_uhr():
    z, y = -1.35, 2.05
    from mathutils import Matrix
    dreh('h_lack', [(0.18, 0), (0.19, 0.02), (0.18, 0.035)], B, 0, 0, 28)
    w.TEILE[-1].data.transform(Matrix.Translation(w.P(B - 0.002, y, z)) @ Matrix.Rotation(math.radians(-90), 4, 'Y') @ Matrix.Translation(-w.P(B, 0, 0)))
    ost('uhr', z - 0.15, z + 0.15, y - 0.15, y + 0.15, x=B - 0.042)


def schreibtisch():
    with ding('stol', von=(4.9, -2.7)):
        kiste('h_eiche', 5.55, 0.72, -3.55, 6.34, 0.76, -1.7, r=0.01, seg=2)
        for z in (-3.52, -1.77):
            kiste('h_weissholz', 5.6, 0, z, 6.3, 0.72, z + 0.04, r=0.004)
        kiste('h_weissholz', 6.24, 0.2, -3.48, 6.28, 0.72, -1.77, r=0)
    with ding('kompyuter', von=(4.9, -2.9), frei=True):
        kiste('dunkel', 6.02, 0.761, -3.3, 6.2, 0.775, -3.1, r=0.004); rohr('dunkel', [(6.11, 0.77, -3.2), (6.11, 0.88, -3.2)], 0.015)
        with gruppe((6.11, 0, -3.2), -20):
            kiste('h_grau', 6.09, 0.86, -3.45, 6.13, 1.17, -2.97, r=0.01)
            bild('bildschirm', (6.086, 0.88, -3.43), (6.086, 0.88, -2.99), (6.086, 1.15, -2.99), (6.086, 1.15, -3.43), mat='w_glasur')
    # Kiefermodell: großer Unterkiefer, nach vorn (Westen) gekippt; neun einzelne Zähne ragen aus dem Zahnfleisch
    mx, mz = 5.87, -2.5
    kipp = lambda: gruppe((mx, 0.88, mz), 20, 'z')
    bogen = [(mx - 0.24 * math.cos(a), mz + 0.27 * math.sin(a)) for a in [-1.75 + i * 3.5 / 16 for i in range(17)]]
    with ding('chelyust', von=(4.9, -2.4), frei=True, kasten=False):
        zylinder('h_grau', 0.14, 0.03, mx, 0.761, mz, 24, fase=0.008); rohr('chrom', [(mx, 0.78, mz), (mx, 0.85, mz)], 0.025, seg=10)
        with kipp():
            kiste('h_lack', mx - 0.27, 0.825, mz - 0.29, mx + 0.11, 0.85, mz + 0.29, r=0.012)
    for i in range(4):                                                                  # schräge Platte: flache Stufen statt eines hohen Quaders
        dx = -0.27 + i * 0.095
        y = 0.88 + (dx + 0.047) * 0.342 - 0.04
        kit.zone('chelyust', mx + dx, y - 0.03, mz - 0.29, mx + dx + 0.095, y - 0.004, mz + 0.29, stueck=True, von=(4.9, -2.4))
    def nach_kippen(x, y):                                                              # wohin ein Punkt durch die Neigung wandert
        c, sn = math.cos(math.radians(20)), math.sin(math.radians(20))
        return mx + (x - mx) * c - (y - 0.88) * sn, 0.88 + (x - mx) * sn + (y - 0.88) * c

    def stufe(wort, x, y, z, bx, by, bz):
        px, py = nach_kippen(x, y)
        kit.zone(wort, px - bx, py - by, z - bz, px + bx, py + by, z + bz, stueck=True, von=(4.9, -2.4))
    for k, (x, z) in enumerate(bogen):                                                  # Zahnfleisch: flache Stücke unter den Zahnkronen
        stufe('desna', x, 0.866, z, 0.034, 0.024, 0.038)
    with ding('desna', von=(4.9, -2.4), frei=True, kasten=False):
        with kipp():
            for (x1, z1), (x2, z2) in zip(bogen, bogen[1:]):
                schlauch('zb_gum', [(x1, 0.882, z1, 0.05), (x2, 0.882, z2, 0.05)], seg=10, flach=0.7)
    for x, z in bogen[::2]:                                                             # je Zahn zwei schmale Stufen statt eines breiten Quaders
        for y in (0.932, 0.982):
            stufe('zub', x, y, z, 0.029, 0.029, 0.03)
    for i in range(4):
        stufe('yazyk', mx - 0.13 + (i + 0.5) * 0.055, 0.874, mz, 0.028, 0.02, 0.11 if i in (1, 2) else 0.09)
    with ding('zub', von=(4.9, -2.4), frei=True, kasten=False):
        with kipp():
            for x, z in bogen[::2]:
                w.polster('zb_zahn', x - 0.027, 0.9, z - 0.027, x + 0.027, 1.0, z + 0.027, r=0.015, fein=1, ohne=())
    with ding('yazyk', von=(4.9, -2.4), frei=True, kasten=False):
        with kipp():
            w.polster('zb_zunge', mx - 0.13, 0.852, mz - 0.11, mx + 0.09, 0.892, mz + 0.11, r=0.05, wulst=0.01, ohne=())
    with ding('shchetka', von=(4.9, -1.9), frei=True, plus=0.012):
        dreh('h_lack', [(0.035, 0), (0.045, 0.11), (0.04, 0.11), (0.032, 0.008), (0, 0.008)], 5.7, 0.761, -1.8, 16)
        for dx, m in ((-0.02, 'h_blau'), (0.02, 'h_rot')):
            rohr(m, [(5.7, 0.78, -1.8), (5.7 + dx * 2, 0.98, -1.8 + dx)], 0.008, seg=8); kiste('h_waesche', 5.685 + dx * 2, 0.97, -1.815 + dx, 5.715 + dx * 2, 1.01, -1.79 + dx, r=0.006)
    with ding('pasta', von=(4.9, -2.0), frei=True, plus=0.012):
        kiste('h_lack', 5.6, 0.761, -2.04, 5.82, 0.8, -1.97, r=0.016); bild('pasta', (5.6, 0.802, -1.97), (5.82, 0.802, -1.97), (5.82, 0.802, -2.04), (5.6, 0.802, -2.04)); zylinder('h_rot', 0.018, 0.02, 5.59, 0.77, -2.005, 10)
    with ding('nit', von=(4.9, -2.9), frei=True, plus=0.014):
        kiste('h_petrol', 5.6, 0.761, -3.02, 5.68, 0.8, -2.94, r=0.016); rohr('h_waesche', [(5.64, 0.802, -2.98), (5.69, 0.8, -3.04), (5.74, 0.766, -3.03)], 0.002, seg=4)


def kleines(r):
    with ding('veshalka', von=(1.0, -1.2), frei=True):
        kiste('h_holz', 0.15, 1.62, -0.03, 1.3, 1.74, -0.001, r=0.005)
        for x in (0.4, 0.88, 1.18):
            rohr('messing', [(x, 1.68, -0.03), (x, 1.68, -0.09), (x, 1.73, -0.11)], 0.008, seg=6, rund=0.02)
    with ding('kurtka', von=(1.0, -1.2), frei=True):
        schlauch('h_rost', [(0.4, 1.7, -0.11, 0.03), (0.4, 1.55, -0.13, 0.12), (0.4, 1.25, -0.13, 0.13), (0.4, 0.95, -0.13, 0.14)], seg=12, flach=1.0)
        for d in (-0.14, 0.14):
            schlauch('h_rost', [(0.4 + d * 0.7, 1.52, -0.12, 0.055), (0.4 + d, 1.22, -0.13, 0.045), (0.4 + d * 1.1, 1.0, -0.13, 0.036)], seg=8)
    with ding('taburetka', von=(3.8, -1.3)):
        zylinder('h_eiche', 0.17, 0.035, 3.95, 0.43, -0.42, 24, fase=0.01)
        for i in range(4):
            a = 0.785 + i * 1.571
            rohr('h_holz', [(3.95 + 0.1 * math.sin(a), 0.435, -0.42 + 0.1 * math.cos(a)), (3.95 + 0.15 * math.sin(a), 0, -0.42 + 0.15 * math.cos(a))], 0.018, seg=8)
    with ding('mishka', von=(3.8, -1.3), frei=True):
        x, z = 4.38, -0.36
        kugel('h_fell', 0.085, x, 0.085, z, sy=1.15, seg=14, ringe=9); kugel('h_fell', 0.065, x, 0.225, z - 0.01, seg=14, ringe=9)
        for d in (-0.05, 0.05):
            kugel('h_fell', 0.025, x + d, 0.285, z - 0.01, seg=8, ringe=6); schlauch('h_fell', [(x + d, 0.035, z - 0.04, 0.035), (x + d * 1.5, 0.035, z - 0.15, 0.03)], seg=8)
            schlauch('h_fell', [(x + d * 1.4, 0.135, z, 0.028), (x + d * 2.4, 0.065, z - 0.05, 0.024)], seg=8); kugel('dunkel', 0.008, x + d * 0.45, 0.24, z - 0.071, seg=6, ringe=4)
        kugel('h_creme', 0.028, x, 0.207, z - 0.062, seg=8, ringe=5); kugel('dunkel', 0.008, x, 0.217, z - 0.09, seg=6, ringe=4)
    topfpflanze(0.35, 0, -0.7, 0.8, wort='tsvetok', art='baum', r=0.13, von=(1.2, -1.0), frei=False)
    with ding('zhalyuzi', von=(1.6, -2.5), frei=True):                                 # halb heruntergelassen
        for i in range(9):
            y = 2.19 - i * 0.052
            with gruppe((0.05, y, -2.55), -28, 'z'):
                kiste('h_lack', 0.025, y - 0.002, -3.28, 0.07, y + 0.002, -1.82, r=0)
        kiste('h_lack', 0.012, 2.21, -3.34, 0.09, 2.26, -1.76, r=0.006)
        for z in (-3.1, -2.0):
            rohr('h_grau', [(0.085, 2.21, z), (0.085, 1.74, z)], 0.003, seg=4)
