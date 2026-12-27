"""Museum von Borodino (Modul borodino_muzey), 9 × 7 m, ein Ausstellungssaal: Porträts und Karte im Norden, Sandkasten-Modell in der Mitte,
Uniformen und Waffen in Vitrinen, Kutschwagen im Westen, Kasse an der Tür. Die Schaustücke sind selbst gebaut und zeigen Typen, keine Originale."""
import math
import random

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, kiste, kugel, material, rohr, teppich, zone, zylinder

AUGEN = [(0.35, -6.6, 8.65, -0.3)]
RASTER = 0.5
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
ZUF = random.Random(7)


def bau():
    stoffe.alles(); kit.tafel('borodino_muzey')
    material('bm_wand', '#8f4a44', 'korn', 0.6, glanz=0.05, rau=0.9)
    material('bm_bronze', '#5a4128', glanz=0.7, rau=0.35, metall=True)
    material('bm_stahl', '#b8bcc0', glanz=0.9, rau=0.25, metall=True)
    material('bm_gruen', '#2f5a3c', 'gewebe', 0.05)
    material('bm_blau', '#26406e', 'gewebe', 0.05)
    material('bm_dunkel', '#241f1e', glanz=0.5, rau=0.35)
    r = Raum(9.0, 7.0, 3.5, waende='bm_wand', fenster=[('O', -5.6, -3.9, 1.0, 2.8), ('O', -3.0, -1.3, 1.0, 2.8)], tueren=[('S', 1.0, 2.3, 2.45)],
             sockel=0.9, sockel_mat='h_holz_dunkel', leiste='h_holz_dunkel')
    r.vorhaenge('O', -5.6, -3.9, 'h_creme', y2=3.0, breit=0.35); r.vorhaenge('O', -3.0, -1.3, 'h_creme', y2=3.0, breit=0.35)
    r.heizung('O', -5.4, -4.1); r.schalter('S', 2.55); r.steckdose('S', 6.0)
    nordwand(r); modell(); uniformen(); waffen(); wagen(); kasse(r); rest(r)
    for x in (2.6, 6.4):
        kit.deckenlampe(x, -3.5, 3.5, r=0.32, art='kugel', watt=34)
    aufhellung(r, 40)


def nordwand(r):
    for a, feld, wort in ((1.4, 'kutuzov', 'portret'), (2.5, 'bagration', 'portret'), (3.6, 'barklay', 'portret')):
        r.bild(feld, 'N', a, 2.15, 0.8, 1.02, wort=wort, rahmen='messing', rand=0.07)
        with ding('tablichka', von=(a, -5.4), frei=True):
            r.q('h_creme', 'N', a - 0.3, a + 0.3, 1.33, 1.49, 0.0, 0.012)
            bild(feld + '_name', r.punkt('N', a - 0.29, 1.34, 0.014), r.punkt('N', a + 0.29, 1.34, 0.014), r.punkt('N', a + 0.29, 1.48, 0.014), r.punkt('N', a - 0.29, 1.48, 0.014))
    r.bild('karta', 'N', 5.4, 2.0, 2.0, 1.4, wort='karta', rahmen='h_holz_dunkel', rand=0.07)
    r.bild('stikhi', 'W', -1.7, 2.0, 1.3, 1.6, wort='stikhotvorenie', rahmen='h_holz', rand=0.05)     # freie Westwand: kein Möbel davor, die Verse sind Lektion 2


def vitrine(x1, z1, x2, z2, y=0.8, h=0.75, wort='vitrina', von=None):
    with ding(wort, von):
        kiste('h_holz_dunkel', x1, 0.0, z1, x2, y, z2, r=0.01)
        for x in (x1 + 0.02, x2 - 0.02):
            for z in (z1 + 0.02, z2 - 0.02):
                rohr('messing', [(x, y, z), (x, y + h, z)], 0.012, seg=6)
        for z in (z1 + 0.02, z2 - 0.02):
            rohr('messing', [(x1, y + h, z), (x2, y + h, z)], 0.012, seg=6)
        for x in (x1 + 0.02, x2 - 0.02):
            rohr('messing', [(x, y + h, z1), (x, y + h, z2)], 0.012, seg=6)
    with ding(wort, von, plus=0.0):
        kiste('h_creme', x1 + 0.04, y, z1 + 0.04, x2 - 0.04, y + 0.015, z2 - 0.04, r=0)


def kiver(x, y, z):
    zylinder('bm_dunkel', 0.11, 0.2, x, y, z, 16); zylinder('bm_dunkel', 0.125, 0.015, x, y + 0.2, z, 16)
    kiste('bm_dunkel', x - 0.1, y, z + 0.08, x + 0.1, y + 0.012, z + 0.17, r=0.004)
    kugel('messing', 0.03, x, y + 0.11, z + 0.11, sy=1.2, seg=8, ringe=5)
    rohr('h_rot', [(x, y + 0.21, z + 0.06), (x, y + 0.34, z + 0.06)], 0.028, seg=8)


def modell():
    """Sandkasten mit der Schlachtordnung: Fluss, Hügel, kleine farbige Blöcke."""
    x1, x2, z1, z2 = 3.2, 5.8, -4.4, -2.8
    with ding('maket', von=(4.5, -1.8)):
        for x in (x1 + 0.08, x2 - 0.16):
            for z in (z1 + 0.08, z2 - 0.16):
                kiste('h_holz_dunkel', x, 0, z, x + 0.08, 0.72, z + 0.08, r=0.01)
        kiste('h_holz_dunkel', x1, 0.72, z1, x2, 0.84, z2, r=0.015)
        kiste('h_gruen', x1 + 0.07, 0.84, z1 + 0.07, x2 - 0.07, 0.855, z2 - 0.07, r=0)
        for cx, cz, rr in ((3.9, -3.9, 0.26), (4.7, -3.4, 0.2), (5.2, -4.0, 0.16)):
            kugel('h_gruen', rr, cx, 0.855, cz, sy=0.28, seg=14, ringe=8)
        rohr('h_blau', [(3.3, 0.862, -3.2), (3.9, 0.862, -3.35), (4.5, 0.862, -3.0), (5.2, 0.862, -3.2), (5.7, 0.862, -2.95)], 0.022, seg=6, rund=0.2)
    with ding('soldatik', von=(4.5, -1.8), frei=True, plus=0.02):
        for i in range(12):
            x, z = 3.45 + (i % 6) * 0.4, -3.75 if i < 6 else -4.15
            for k in range(4):
                zylinder('bm_gruen', 0.018, 0.07, x + k * 0.05, 0.858, z, 6); kugel('h_creme', 0.016, x + k * 0.05, 0.945, z, seg=6, ringe=4)
        for i in range(10):
            x, z = 3.5 + (i % 5) * 0.46, -3.0 if i < 5 else -2.92
            for k in range(4):
                zylinder('bm_blau', 0.018, 0.07, x + k * 0.05, 0.858, z, 6); kugel('h_creme', 0.016, x + k * 0.05, 0.945, z, seg=6, ringe=4)
    with ding('flazhok', von=(4.5, -1.8), frei=True, plus=0.02):
        for x, z, m in ((3.9, -3.9, 'h_rot'), (4.7, -3.4, 'h_rot'), (5.3, -2.95, 'h_blau')):
            rohr('dunkel', [(x, 0.86, z), (x, 1.16, z)], 0.006, seg=5); kiste(m, x, 1.06, z - 0.004, x + 0.14, 1.15, z + 0.004, r=0)
    with ding('tablichka', von=(4.5, -1.8), frei=True):
        kiste('h_creme', 4.1, 0.74, z2 + 0.001, 4.9, 0.83, z2 + 0.012, r=0)
        bild('maket_name', (4.12, 0.742, z2 + 0.014), (4.88, 0.742, z2 + 0.014), (4.88, 0.828, z2 + 0.014), (4.12, 0.828, z2 + 0.014))


def puppe(x, z, rock, kragen):
    with ding('mundir', von=(x, z + 1.6), frei=True):
        zylinder('h_holz', 0.22, 0.03, x, 0.3, z, 16); rohr('h_holz_dunkel', [(x, 0.32, z), (x, 1.05, z)], 0.025, seg=8)
        dreh(rock, [(0.17, 0.0), (0.14, 0.22), (0.19, 0.5), (0.2, 0.6), (0.09, 0.68), (0.06, 0.7)], x, 1.0, z, 18)
        for s in (-1, 1):
            rohr(rock, [(x + s * 0.17, 1.58, z), (x + s * 0.25, 1.3, z + 0.02), (x + s * 0.24, 1.05, z + 0.05)], 0.05, seg=8, rund=0.15)
            kugel('messing', 0.06, x + s * 0.18, 1.62, z, sy=0.4, seg=10, ringe=6)
            rohr('h_waesche', [(x - s * 0.13, 1.57, z + 0.17), (x + s * 0.13, 1.16, z + 0.17)], 0.02, seg=6)
        kiste(kragen, x - 0.07, 1.66, z - 0.06, x + 0.07, 1.73, z + 0.07, r=0.02)
        for k in range(4):
            kugel('messing', 0.016, x, 1.5 - k * 0.1, z + 0.19, seg=6, ringe=4)
    with ding('kiver', von=(x, z + 1.6), frei=True, plus=0.03):
        kiver(x, 1.76, z)


def uniformen():
    with ding('postament', von=(7.3, -4.4)):
        kiste('h_holz_dunkel', 6.55, 0, -6.95, 8.95, 0.3, -6.1, r=0.02)
    puppe(7.0, -6.5, 'bm_gruen', 'h_rot'); puppe(7.75, -6.5, 'bm_blau', 'h_rot'); puppe(8.5, -6.5, 'bm_gruen', 'h_rot')


def waffen():
    vitrine(6.6, -4.3, 7.5, -2.3, wort='vitrina', von=(5.9, -1.8))
    with ding('sablya', von=(5.9, -1.8), frei=True, plus=0.02):
        rohr('bm_stahl', [(6.75, 0.85, -4.1), (6.86, 0.85, -3.7), (7.05, 0.85, -3.35)], 0.016, seg=6, rund=0.15)
        rohr('messing', [(7.05, 0.85, -3.35), (7.14, 0.85, -3.2)], 0.028, seg=8); rohr('messing', [(6.99, 0.85, -3.31), (7.12, 0.85, -3.4)], 0.012, seg=6)
    with ding('ruzhyo', von=(5.9, -1.8), frei=True, plus=0.02):
        rohr('bm_stahl', [(7.3, 0.88, -4.15), (7.3, 0.88, -3.1)], 0.018, seg=8)
        rohr('h_holz', [(7.3, 0.86, -3.7), (7.3, 0.86, -2.9), (7.3, 0.87, -2.5)], 0.035, seg=8, rund=0.1)
    with ding('medal', von=(5.9, -1.8), frei=True, plus=0.02):
        for i in range(3):
            x = 6.75 + i * 0.16
            kiste('h_rot' if i != 1 else 'h_blau', x - 0.025, 0.815, -2.78, x + 0.025, 0.822, -2.64, r=0)
            zylinder('messing', 0.045, 0.014, x, 0.815, -2.57, 14)
    with ding('pistolet', von=(5.9, -1.8), frei=True, plus=0.02):
        rohr('bm_stahl', [(6.7, 0.855, -3.05), (7.0, 0.855, -3.05)], 0.022, seg=8); rohr('h_holz', [(6.98, 0.855, -3.05), (7.08, 0.85, -2.96), (7.12, 0.845, -2.88)], 0.03, seg=8, rund=0.15)
    with ding('yadro', von=(5.9, -1.8), frei=True, plus=0.02):
        for x, z, rr in ((8.35, -0.75, 0.13), (8.62, -0.8, 0.11), (8.48, -0.52, 0.1)):
            kugel('bm_dunkel', rr, x, rr, z, seg=12, ringe=8)
    with ding('pushka', von=(7.0, -1.6), frei=True):
        for s in (-0.26, 0.26):
            rohr('h_holz_dunkel', [(8.3 + 0.28 * math.cos(a), 0.3 + 0.28 * math.sin(a), -1.55 + s) for a in (i * math.pi / 9 for i in range(19))], 0.028, seg=6)
            for i in range(4):
                a = i * math.pi / 4
                rohr('h_holz', [(8.3 - 0.27 * math.cos(a), 0.3 - 0.27 * math.sin(a), -1.55 + s), (8.3 + 0.27 * math.cos(a), 0.3 + 0.27 * math.sin(a), -1.55 + s)], 0.018, seg=5)
        rohr('bm_bronze', [(8.7, 0.42, -1.55), (7.75, 0.52, -1.55)], 0.085, seg=12)
        rohr('bm_dunkel', [(7.76, 0.519, -1.55), (7.73, 0.522, -1.55)], 0.05, seg=10)
        rohr('h_gruen', [(8.3, 0.33, -1.55), (8.9, 0.07, -1.55)], 0.07, seg=8)
    with ding('baraban', von=(5.9, -1.8), frei=True):
        x, z = 6.2, -5.7
        zylinder('h_holz_dunkel', 0.26, 0.02, x, 0.0, z, 18)
        zylinder('h_rot', 0.25, 0.36, x, 0.45, z, 20); zylinder('messing', 0.26, 0.04, x, 0.45, z, 20); zylinder('messing', 0.26, 0.04, x, 0.77, z, 20); zylinder('h_creme', 0.24, 0.012, x, 0.81, z, 20)
        for i in range(3):
            a = i * 2.094 + 0.4
            rohr('h_holz_dunkel', [(x + 0.28 * math.sin(a), 0, z + 0.28 * math.cos(a)), (x + 0.16 * math.sin(a), 0.45, z + 0.16 * math.cos(a))], 0.022, seg=6)
        for dx in (-0.06, 0.08):
            rohr('h_holz', [(x + dx, 0.84, z - 0.12), (x - dx, 0.84, z + 0.14)], 0.012, seg=5)
    with ding('znamya', von=(5.9, -1.8), frei=True):
        x, z = 0.4, -6.6
        zylinder('h_holz_dunkel', 0.16, 0.05, x, 0, z, 14); rohr('h_holz_dunkel', [(x, 0, z), (x, 2.9, z)], 0.022, seg=8); kugel('messing', 0.045, x, 2.93, z, seg=8, ringe=6)
        bild('znamya', (x + 0.02, 1.75, z + 0.0), (x + 0.92, 1.75, z + 0.22), (x + 0.92, 2.8, z + 0.22), (x + 0.02, 2.8, z + 0.0))
        bild('znamya', (x + 0.92, 1.75, z + 0.214), (x + 0.02, 1.75, z - 0.006), (x + 0.02, 2.8, z - 0.006), (x + 0.92, 2.8, z + 0.214))


def rad(x, y, z, r):
    rohr('h_holz_dunkel', [(x + r * math.cos(a), y + r * math.sin(a), z) for a in (i * math.pi / 12 for i in range(25))], 0.035, seg=6)
    for i in range(6):
        a = i * math.pi / 6
        rohr('h_holz', [(x - r * math.cos(a), y - r * math.sin(a), z), (x + r * math.cos(a), y + r * math.sin(a), z)], 0.018, seg=5)
    kugel('messing', 0.06, x, y, z, seg=10, ringe=6)


def wagen():
    """Reisewagen (Kutusows Wagen ist als Schaustück des Museums belegt; hier vereinfacht)."""
    with ding('kareta', von=(2.6, -3.2), frei=True):
        kiste('bm_dunkel', 0.35, 0.72, -5.0, 1.55, 1.75, -3.5, r=0.2, seg=3)
        kiste('h_leder', 0.4, 1.73, -4.95, 1.5, 1.85, -3.55, r=0.05, seg=2)
        for z in (-4.75, -4.05):
            kiste('h_creme', 1.545, 1.22, z, 1.56, 1.6, z + 0.35, r=0.02)
        rohr('messing', [(1.565, 0.82, -4.33), (1.565, 1.68, -4.33)], 0.012, seg=6); rohr('h_holz_dunkel', [(0.95, 0.62, -5.35), (0.95, 0.62, -3.15)], 0.05, seg=8)
        rohr('h_holz_dunkel', [(0.95, 0.6, -3.15), (0.95, 0.12, -2.55)], 0.04, seg=8)
    with ding('koleso', von=(2.6, -3.2), frei=True, plus=0.002):
        for x in (0.28, 1.65):
            for z, rr in ((-5.0, 0.52), (-3.45, 0.38)):
                with kit.gruppe((x, 0, z), 90):
                    rad(x, rr + 0.035, z, rr)
    with ding('kanat', von=(2.8, -3.0), plus=0.01):
        for z in (-5.6, -4.3, -3.0):
            zylinder('messing', 0.09, 0.03, 2.15, 0, z, 12); rohr('messing', [(2.15, 0, z), (2.15, 0.95, z)], 0.022, seg=8); kugel('messing', 0.04, 2.15, 0.98, z, seg=8, ringe=6)
        for z1, z2 in ((-5.6, -4.3), (-4.3, -3.0)):
            rohr('h_rot', [(2.15, 0.92, z1), (2.15, 0.74, (z1 + z2) / 2), (2.15, 0.92, z2)], 0.025, seg=6, rund=0.5)


def kasse(r):
    with ding('kassa', von=(3.4, -0.9)):
        kiste('h_holz', 3.5, 0.0, -0.95, 4.9, 1.02, -0.45, r=0.02)
        kiste('h_holz_dunkel', 3.45, 1.02, -1.0, 4.95, 1.07, -0.42, r=0.012)
    with ding('bilet', von=(3.4, -1.8), frei=True, plus=0.03):
        for i in range(3):
            kiste('h_papier', 3.7 + i * 0.03, 1.071 + i * 0.003, -0.78 - i * 0.02, 3.92 + i * 0.03, 1.073 + i * 0.003, -0.66 - i * 0.02, r=0)
    with ding('kniga', von=(3.4, -1.8), frei=True, plus=0.02):
        for i, m in enumerate(('h_buch_rot', 'h_buch_gruen', 'h_buch_blau')):
            kiste(m, 4.35, 1.071 + i * 0.05, -0.85, 4.65, 1.118 + i * 0.05, -0.6, r=0.006)
    r.bild('rezhim', 'S', 4.2, 1.9, 0.8, 1.0, wort='obyavlenie', rahmen='h_holz', rand=0.04)


def rest(r):
    with ding('skameyka', von=(4.5, -1.0)):
        kiste('h_eiche', 6.0, 0.42, -0.85, 7.6, 0.5, -0.4, r=0.02)
        for x in (6.1, 7.4):
            kiste('h_holz_dunkel', x, 0, -0.8, x + 0.1, 0.42, -0.45, r=0.01)
    teppich('kovyor', 2.7, -5.9, 6.3, -4.75, fransen='h_creme')
    with ding('urna', von=(5.0, -1.2)):
        zylinder('messing', 0.14, 0.55, 5.55, 0, -0.55, 16, fase=0.02)
    kit.topfpflanze(8.55, 0, -0.95 - 1.6, hoch=0.7, art='baum', r=0.17, von=(7.0, -2.6))
