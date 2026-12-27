"""Notaufnahme (Modul neotlozhka), 7,4 × 5,0 m: Behandlungsliege mit Wandschirm im Westen, großes Fenster mit Rettungswagen im Norden,
Gipsplatz mit Röntgenbild im Osten, Wartestühle, Tür und Anmeldung im Süden."""
import math

from mathutils import Matrix

import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, flaechenlicht, kiste, kugel, material, rohr, schlauch, topfpflanze, zylinder

AUGEN = [(0.7, -4.4, 5.4, -0.35), (5.2, -2.6, 6.2, -1.4)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
FLAECHEN = kit.flaechen_json


def bau():
    stoffe.alles(); kit.tafel('neotlozhka')
    material('ne_wand', '#e6efec', 'korn', 0.5, glanz=0.1, rau=0.8)
    material('ne_sockel', '#8fb8ae', glanz=0.35, rau=0.4)
    material('ne_boden', '#c3cdc9', 'bodenfliese', 0.8, glanz=0.55, rau=0.28, laengs=False)
    r = Raum(7.4, 5.0, 2.8, waende='ne_wand', boden='ne_boden', fenster=[('N', 2.45, 5.15, 0.48, 2.3)], tueren=[('S', 4.2, 5.2, 2.08)],
             sockel=0.95, sockel_mat='ne_sockel', aussicht='strasse', fensterbank=True)
    for _, d in kit.FLAECHEN:                                            # durch das Fenster hindurch den Rettungswagen antippen
        if isinstance(d, dict) and d.get('wort') == 'okno':
            d['durch'] = 2.5
            d['box'][1] = 0.53                                           # darunter gehört der Tipp der Fensterbank
    r.schalter('S', 5.56); r.steckdose('S', 3.82, y=0.35); r.heizung('N', 0.75, 2.0, y=0.62)
    liege(); technik(); skoraya(); gipsplatz(r); anmeldung(); warten(); waschen(); kleines(r)
    for x in (1.8, 5.6):
        kit.deckenlampe(x, -2.5, 2.8, r=0.32, art='flach', watt=34)
    aufhellung(r, 26)


def _rad(mat, r, dicke, x, y, z, seg=20):
    """Rad mit Achse entlang z."""
    dreh(mat, [(r * 0.55, 0), (r * 0.95, 0.008), (r, dicke * 0.35), (r, dicke * 0.65), (r * 0.95, dicke - 0.008), (r * 0.55, dicke)], x, 0, 0, seg)
    w.TEILE[-1].data.transform(Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Translation(-w.P(x, 0, 0)))


def liege():
    with ding('kushetka', von=(1.8, -2.9)):
        w.polster('h_petrol', 0.1, 0.5, -3.95, 0.86, 0.62, -2.05, r=0.04)
    with ding('kushetka', von=(1.8, -2.9)):
        kiste('alu', 0.13, 0.44, -3.92, 0.83, 0.5, -2.08, r=0.01)
        for x in (0.16, 0.76):
            for z in (-3.86, -2.18):
                rohr('chrom', [(x, 0, z), (x, 0.45, z)], 0.022, seg=8)
        kiste('h_waesche', 0.14, 0.63, -3.2, 0.82, 0.638, -2.12, r=0.002)
    with ding('podushka', von=(1.8, -3.2), frei=True):
        w.polster('h_waesche', 0.17, 0.62, -3.9, 0.79, 0.74, -3.52, r=0.06)
    with ding('shirma', von=(2.0, -1.3)):
        for i in range(3):
            x = 0.06 + i * 0.4
            z = -1.6 + (0.06 if i % 2 else 0)
            for a in (x, x + 0.37):
                rohr('chrom', [(a, 0, z), (a, 1.7, z)], 0.015, seg=6)
            rohr('chrom', [(x, 1.68, z), (x + 0.37, 1.68, z)], 0.012, seg=6); rohr('chrom', [(x, 0.3, z), (x + 0.37, 0.3, z)], 0.012, seg=6)
            w.vorhang('h_blau', x + 0.01, x + 0.36, 0.34, 1.65, z, tiefe=0.025, falten=4)


def technik():
    with ding('tumbochka', von=(1.4, -3.9)):
        kiste('h_weissholz', 0.05, 0.0, -4.9, 0.6, 0.78, -4.42, r=0.012)
        for y in (0.12, 0.45):
            kiste('h_lack', 0.09, y, -4.425, 0.56, y + 0.28, -4.41, r=0.006); kiste('chrom', 0.25, y + 0.2, -4.408, 0.4, y + 0.22, -4.395, r=0.003)
    with ding('monitor', von=(1.4, -3.8), frei=True):
        kiste('weiss', 0.09, 0.8, -4.78, 0.55, 1.16, -4.6, r=0.035, seg=2); kiste('dunkel', 0.15, 0.782, -4.73, 0.49, 0.8, -4.65, r=0.004)
        bild('monitor', (0.12, 0.83, -4.598), (0.52, 0.83, -4.598), (0.52, 1.13, -4.598), (0.12, 1.13, -4.598), mat='w_glasur')
    with ding('kapelnitsa', von=(1.9, -3.8), frei=True):
        x, z = 1.22, -4.3
        rohr('chrom', [(x, 0.03, z), (x, 1.82, z)], 0.014, seg=8)
        for q in range(4):
            a = q * math.pi / 2 + 0.7
            rohr('chrom', [(x, 0.06, z), (x + 0.22 * math.sin(a), 0.035, z + 0.22 * math.cos(a))], 0.012, seg=6); kugel('dunkel', 0.022, x + 0.22 * math.sin(a), 0.022, z + 0.22 * math.cos(a), seg=8, ringe=5)
        rohr('chrom', [(x - 0.12, 1.8, z), (x + 0.12, 1.8, z)], 0.01, seg=6)
        w.polster('glas', x + 0.06, 1.48, z - 0.03, x + 0.17, 1.72, z + 0.03, r=0.025, fein=2)
        rohr('weiss', [(x + 0.115, 1.48, z), (x + 0.12, 1.2, z + 0.03), (x + 0.08, 0.95, z + 0.1), (x + 0.02, 0.9, z + 0.18)], 0.006, seg=6, rund=0.08)
    with ding('aptechka', von=(1.6, -3.9), frei=True):
        kiste('h_lack', 0.62, 1.38, -4.995, 1.32, 1.98, -4.82, r=0.012)
        kiste('weiss', 0.655, 1.41, -4.822, 0.965, 1.95, -4.806, r=0.004); kiste('weiss', 0.975, 1.41, -4.822, 1.285, 1.95, -4.806, r=0.004)
        kiste('h_gruen', 0.76, 1.63, -4.807, 0.86, 1.67, -4.798, r=0); kiste('h_gruen', 0.79, 1.6, -4.8065, 0.83, 1.7, -4.795, r=0)
        kiste('chrom', 0.935, 1.62, -4.808, 0.95, 1.74, -4.79, r=0.003)


def skoraya():
    """Der Rettungswagen draußen vor dem Fenster (z < −5): Kasten, Führerhaus, Räder, Blaulicht, Schrift."""
    zf = -5.62
    n = [len(w.TEILE), len(w.LEUCHTEN)]                                                          # Seitenwand, die zum Fenster schaut
    with ding('skoraya', von=(3.8, -3.2), frei=True, plus=0.0):
        w.polster('weiss', 2.55, 0.52, zf - 0.75, 4.2, 1.95, zf, r=0.08, wulst=0.004, fein=2)
        w.polster('weiss', 4.2, 0.52, zf - 0.75, 5.0, 1.55, zf - 0.02, r=0.16, wulst=0.004, fein=2)
        kiste('h_rot', 2.56, 0.96, zf - 0.02, 4.21, 1.1, zf + 0.022, r=0.003); kiste('h_rot', 4.21, 0.96, zf - 0.06, 4.99, 1.1, zf + 0.004, r=0.003)
        kiste('dunkel', 4.3, 1.14, zf - 0.04, 4.82, 1.45, zf - 0.006, r=0.02); kiste('glas', 4.33, 1.17, zf - 0.03, 4.79, 1.42, zf - 0.001, r=0.012)
        kiste('dunkel', 3.02, 1.2, zf, 3.04, 1.8, zf + 0.012, r=0); kiste('glas', 2.68, 1.42, zf, 2.98, 1.78, zf + 0.016, r=0.012)
        bild('schrift_skoraya', (3.1, 1.34, zf + 0.018), (4.14, 1.34, zf + 0.018), (4.14, 1.51, zf + 0.018), (3.1, 1.51, zf + 0.018))
        bild('nummer', (3.55, 0.7, zf + 0.018), (3.85, 0.7, zf + 0.018), (3.85, 0.89, zf + 0.018), (3.55, 0.89, zf + 0.018))
        kiste('dunkel', 2.52, 0.4, zf - 0.72, 5.04, 0.54, zf - 0.04, r=0.02)
        kiste('h_senf', 4.97, 0.72, zf - 0.2, 5.02, 0.84, zf - 0.08, r=0.01)
    for x in (2.98, 4.55):
        with ding('skoraya', von=(3.8, -3.2), frei=True, plus=0.0):
            _rad('gummi', 0.3, 0.2, x, 0.3, zf - 0.16); _rad('stahl', 0.14, 0.04, x, 0.3, zf + 0.04, seg=16); _rad('chrom', 0.05, 0.03, x, 0.3, zf + 0.075, seg=10)
    with ding('skoraya', von=(3.8, -3.2), frei=True, plus=0.0):
        for x in (2.75, 3.95):
            kiste('h_lack', x - 0.02, 1.96, zf - 0.34, x + 0.24, 1.99, zf - 0.1, r=0.005)
            w.polster('h_schirm_an', x, 1.99, zf - 0.3, x + 0.22, 2.11, zf - 0.14, r=0.04, fein=2)
    for liste, i in ((w.TEILE, n[0]), (w.LEUCHTEN, n[1])):
        for o in liste[i:]:
            o.data.transform(Matrix.Translation(w.P(0, 0.17, 0)))
    flaechenlicht(3.9, 2.45, -5.3, 2.4, 0.7, (0, -0.55, -1), 14, (0.95, 0.97, 1.0))


def gipsplatz(r):
    with ding('rentgen', von=(5.9, -3.4), frei=True):                    # Leuchtkasten an der Ostwand
        kiste('h_lack', 7.33, 1.08, -3.78, 7.398, 2.06, -2.98, r=0.01)
        bild('rentgen', (7.329, 1.12, -3.74), (7.329, 1.12, -3.02), (7.329, 2.02, -3.02), (7.329, 2.02, -3.74), mat='w_glasur')
    flaechenlicht(7.25, 1.57, -3.38, 0.6, 0.7, (-1, 0, 0), 5, (0.8, 0.9, 1.0))
    with ding('tablichka', frei=True):
        bild('gipsschild', (7.385, 2.24, -3.95), (7.385, 2.24, -2.85), (7.385, 2.52, -2.85), (7.385, 2.52, -3.95))
        kiste('h_holz_dunkel', 7.388, 2.22, -3.97, 7.399, 2.54, -2.83, r=0)
    with ding('stol', von=(6.0, -4.0)):
        kiste('stahl', 6.45, 0.78, -4.92, 7.35, 0.82, -4.12, r=0.008)
        for x in (6.48, 7.28):
            for z in (-4.88, -4.19):
                rohr('chrom', [(x, 0, z), (x, 0.79, z)], 0.02, seg=8)
        kiste('stahl', 6.48, 0.24, -4.88, 7.32, 0.26, -4.16, r=0.004)
    y = 0.82
    with ding('gips', von=(6.0, -4.0), frei=True):
        dreh('h_lack', [(0.1, 0), (0.125, 0.2), (0.135, 0.21), (0.125, 0.21), (0.115, 0.17), (0, 0.16)], 7.05, y, -4.66, 22)
        kugel('h_waesche', 0.085, 7.05, y + 0.17, -4.66, sy=0.35, seg=14, ringe=7)
        rohr('h_eiche', [(7.06, y + 0.17, -4.66), (7.19, y + 0.34, -4.62)], 0.011, seg=6)
    with ding('bint', von=(6.0, -4.0), frei=True):
        for x, z in ((6.62, -4.3), (6.76, -4.24), (6.69, -4.42)):
            zylinder('h_waesche', 0.052, 0.085, x, y, z, 18, fase=0.008); zylinder('h_creme', 0.018, 0.088, x, y + 0.002, z, 10)
        kiste('h_waesche', 6.7, y, -4.19, 6.95, y + 0.006, -4.14, r=0)
    with ding('perchatki', von=(6.0, -4.0), frei=True):
        kiste('h_blau', 6.53, y, -4.82, 6.83, y + 0.12, -4.62, r=0.01); kiste('h_waesche', 6.6, y + 0.12, -4.76, 6.76, y + 0.155, -4.68, r=0.012)
    with ding('maska', von=(6.0, -4.0), frei=True):
        kiste('h_lack', 7.0, y, -4.4, 7.27, y + 0.08, -4.2, r=0.008)
        w.polster('h_blau', 7.04, y + 0.08, -4.37, 7.23, y + 0.1, -4.23, r=0.008, fein=2)
    with ding('nosilki', von=(4.5, -3.4)):                               # fahrbare Trage
        w.polster('h_rost', 5.55, 0.74, -4.55, 6.2, 0.83, -2.75, r=0.035)
        w.polster('h_waesche', 5.62, 0.82, -4.5, 6.13, 0.9, -4.12, r=0.035)
    with ding('nosilki', von=(4.5, -3.4)):
        for x in (5.55, 6.2):
            rohr('chrom', [(x, 0.72, -4.62), (x, 0.72, -2.68)], 0.018, seg=8)
            rohr('chrom', [(x, 0.72, -4.35), (x, 0.1, -3.05)], 0.018, seg=8); rohr('chrom', [(x, 0.72, -3.05), (x, 0.1, -4.35)], 0.018, seg=8)
        for x in (5.55, 6.2):
            for z in (-4.35, -3.05):
                _rad_x('gummi', 0.075, 0.05, x, 0.075, z)
    for i, z in enumerate((-2.62, -2.3)):
        with ding('kostyli', von=(6.0, -2.4), frei=True):
            for d in (-0.05, 0.05):
                rohr('alu', [(7.08 + d * 0.2, 0.02, z + d * 0.5), (7.34, 1.02, z + d * 1.5), (7.35, 1.32, z + d * 1.5)], 0.011, seg=6)
            rohr('gummi', [(7.35, 1.33, z - 0.09), (7.35, 1.33, z + 0.09)], 0.028, seg=8); rohr('dunkel', [(7.2, 0.72, z - 0.07), (7.2, 0.72, z + 0.07)], 0.014, seg=6)
            kugel('gummi', 0.025, 7.08, 0.025, z, seg=8, ringe=5)
    with ding('kolyaska', von=(5.3, -1.8)):
        x, z = 6.7, -1.82
        w.polster('dunkel', x - 0.25, 0.48, z - 0.24, x + 0.2, 0.55, z + 0.24, r=0.025, fein=2)
        w.polster('dunkel', x + 0.18, 0.55, z - 0.24, x + 0.24, 1.0, z + 0.24, r=0.025, fein=2)
        for d in (-0.29, 0.29):
            _rad('gummi', 0.31, 0.04, x + 0.1, 0.31, z + d - 0.02, seg=24); _rad('chrom', 0.24, 0.02, x + 0.1, 0.31, z + d + (-0.035 if d < 0 else 0.022), seg=24)
            rohr('chrom', [(x - 0.3, 0.1, z + d * 0.85), (x - 0.3, 0.3, z + d * 0.85), (x - 0.2, 0.5, z + d * 0.85), (x - 0.25, 0.68, z + d * 0.85), (x + 0.15, 0.68, z + d * 0.85)], 0.014, seg=6, rund=0.04)
            _rad('gummi', 0.08, 0.035, x - 0.3, 0.08, z + d * 0.85 - 0.018, seg=14)
            rohr('chrom', [(x + 0.2, 0.5, z + d * 0.85), (x + 0.22, 1.02, z + d * 0.85), (x + 0.36, 1.04, z + d * 0.85)], 0.014, seg=6, rund=0.04)


def _rad_x(mat, r, dicke, x, y, z, seg=14):
    """Rad mit Achse entlang x."""
    dreh(mat, [(r * 0.5, 0), (r, 0.008), (r, dicke - 0.008), (r * 0.5, dicke)], x, 0, 0, seg)
    w.TEILE[-1].data.transform(Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'Y') @ Matrix.Translation(-w.P(x, 0, 0)))


def anmeldung():
    x1, x2, z1, z2, y = 5.7, 7.37, -1.14, -0.6, 0.8
    with ding('stol', von=(5.3, -1.9)):
        kiste('h_weissholz', x1, y - 0.035, z1, x2, y, z2, r=0.01)
    with ding('stol', von=(5.3, -1.9)):
        kiste('h_weissholz', x1 + 0.03, 0.04, z1 + 0.03, x1 + 0.07, y - 0.03, z2 - 0.02, r=0.004); kiste('h_weissholz', x2 - 0.07, 0.04, z1 + 0.03, x2 - 0.03, y - 0.03, z2 - 0.02, r=0.004)
        kiste('h_petrol', x1 + 0.07, 0.25, z1 + 0.04, x2 - 0.07, y - 0.035, z1 + 0.065, r=0.004)
    with ding('telefon', von=(5.6, -1.9), frei=True):
        kiste('h_rot', 5.77, y, -0.93, 5.99, y + 0.05, -0.74, r=0.015, seg=2)
        schlauch('h_rot', [(5.79, y + 0.075, -0.85, 0.028), (5.83, y + 0.11, -0.85, 0.017), (5.93, y + 0.11, -0.85, 0.017), (5.97, y + 0.075, -0.85, 0.028)], seg=10)
        zylinder('weiss', 0.035, 0.008, 5.88, y + 0.05, -0.78, 14)
    with ding('karta_bolezni', von=(6.2, -1.9), frei=True):
        kiste('h_holz', 6.24, y, -1.02, 6.44, y + 0.008, -0.76, r=0.002)
        bild('karteikarte', (6.25, y + 0.01, -0.775), (6.43, y + 0.01, -0.775), (6.43, y + 0.01, -1.0), (6.25, y + 0.01, -1.0))
        kiste('chrom', 6.29, y + 0.01, -1.015, 6.39, y + 0.02, -0.995, r=0.002)
    with ding('kompyuter', von=(6.0, -1.9), frei=True):
        kiste('dunkel', 6.89, y, -0.96, 7.03, y + 0.014, -0.86, r=0.003); rohr('dunkel', [(6.96, y, -0.91), (6.96, y + 0.12, -0.92)], 0.013, seg=6)
        kiste('dunkel', 6.73, y + 0.1, -0.94, 7.19, y + 0.42, -0.91, r=0.008)
        bild('bildschirm', (6.745, y + 0.115, -0.908), (7.175, y + 0.115, -0.908), (7.175, y + 0.405, -0.908), (6.745, y + 0.405, -0.908), mat='w_glasur')
        kiste('dunkel', 6.75, y, -0.76, 7.07, y + 0.018, -0.65, r=0.005)
    with ding('urna', von=(5.0, -1.4)):
        dreh('stahl', [(0.11, 0), (0.135, 0.38), (0.145, 0.4), (0.13, 0.4), (0.12, 0.3), (0, 0.29)], 5.55, 0, -0.26, 18)


def warten():
    for x in (1.5, 2.12, 2.74, 3.36):
        kit.stuhl('alu', x, -0.34, 180, sitz='h_blau', wort='stul', von=(x, -1.5))
    with ding('plakat', frei=True):
        bild('plakat', (1.02, 1.12, -0.012), (0.46, 1.12, -0.012), (0.46, 1.87, -0.012), (1.02, 1.87, -0.012))
        kiste('h_lack', 0.44, 1.1, -0.011, 1.04, 1.89, -0.001, r=0)
    with ding('tablichka', frei=True):
        bild('tablichka', (5.33, 2.24, -0.014), (4.07, 2.24, -0.014), (4.07, 2.49, -0.014), (5.33, 2.49, -0.014))
        kiste('h_holz_dunkel', 4.05, 2.22, -0.013, 5.35, 2.51, -0.001, r=0)
    with ding('kalendar', frei=True):
        kiste('h_papier', 3.62, 1.35, -0.007, 3.96, 1.79, -0.001, r=0)
        bild('kalender', (3.96, 1.35, -0.009), (3.62, 1.35, -0.009), (3.62, 1.79, -0.009), (3.96, 1.79, -0.009))
    topfpflanze(0.3, 0, -0.32, 0.8, wort='tsvetok', art='baum', r=0.17, von=(1.2, -1.2), frei=False)


def waschen():
    with ding('rakovina', von=(1.3, -1.05)):
        dreh('porzellan', [(0.09, 0), (0.19, 0.07), (0.21, 0.13), (0.19, 0.13), (0.14, 0.07), (0, 0.06)], 0.24, 0.76, -1.05, 24)
        rohr('porzellan', [(0.12, 0.79, -1.05), (0.02, 0.79, -1.05)], 0.06, seg=10)
        rohr('chrom', [(0.04, 0.9, -1.05), (0.04, 1.03, -1.05), (0.18, 1.02, -1.05), (0.19, 0.97, -1.05)], 0.014, seg=8, rund=0.04)
    with ding('mylo', von=(1.3, -1.05), frei=True):
        kiste('weiss', 0.0, 1.02, -0.86, 0.09, 1.22, -0.76, r=0.02); kiste('h_gruen', 0.088, 1.06, -0.83, 0.095, 1.14, -0.79, r=0.002)
    with ding('polotentse', von=(1.3, -1.05), frei=True):
        kiste('h_lack', 0.0, 1.08, -1.36, 0.1, 1.34, -1.2, r=0.012); kiste('h_waesche', 0.03, 0.99, -1.33, 0.08, 1.09, -1.23, r=0.002)
    with ding('plakat_ruki', frei=True):
        bild('plakatmyt', (0.012, 1.42, -0.86), (0.012, 1.42, -1.3), (0.012, 1.99, -1.3), (0.012, 1.99, -0.86))
        kiste('h_lack', 0.001, 1.4, -1.32, 0.011, 2.01, -0.84, r=0)


def kleines(r):
    x1, x2, z1, z2 = 0.98, 1.84, -2.62, -1.66                        # Instrumentenwagen, breit genug, dass jedes Ding für sich liegt
    with ding('stolik', von=(2.3, -2.2)):
        for y in (0.3, 0.8):
            kiste('alu', x1, y, z1, x2, y + 0.022, z2, r=0.005)
        for x in (x1 + 0.02, x2 - 0.02):
            for z in (z1 + 0.02, z2 - 0.02):
                rohr('chrom', [(x, 0.06, z), (x, 0.86, z)], 0.012, seg=6); kugel('dunkel', 0.035, x, 0.036, z, seg=10, ringe=6)
    y = 0.822
    with ding('tonometr', von=(2.3, -2.2), frei=True):              # hinten links
        kiste('weiss', 1.04, y, -2.55, 1.21, y + 0.07, -2.38, r=0.02); kiste('scheibe_hell', 1.06, y + 0.07, -2.52, 1.19, y + 0.073, -2.42, r=0)
        schlauch('h_blau', [(1.26, y + 0.03, -2.53, 0.028), (1.33, y + 0.03, -2.48, 0.028), (1.31, y + 0.03, -2.4, 0.028)], seg=10)
        rohr('dunkel', [(1.21, y + 0.02, -2.45), (1.25, y + 0.01, -2.49), (1.27, y + 0.03, -2.53)], 0.006, seg=5)
    with ding('gradusnik', von=(2.3, -2.2), frei=True):             # hinten rechts
        rohr('weiss', [(1.57, y + 0.012, -2.53), (1.74, y + 0.012, -2.4)], 0.016, seg=8); kugel('chrom', 0.015, 1.74, y + 0.012, -2.4, seg=8, ringe=5); kiste('scheibe_hell', 1.63, y + 0.026, -2.485, 1.66, y + 0.031, -2.45, r=0)
    with ding('plastyr', von=(2.3, -2.2), frei=True):               # Mitte links
        kiste('h_senf', 1.04, y, -2.21, 1.22, y + 0.05, -2.09, r=0.006); kiste('h_creme', 1.06, y + 0.05, -2.19, 1.2, y + 0.053, -2.11, r=0)
    with ding('tabletki', von=(2.3, -2.2), frei=True):              # Mitte rechts: Blister und Dose, jedes eng umrissen
        kiste('chrom', 1.56, y, -2.22, 1.7, y + 0.008, -2.08, r=0.002)
        for i in range(3):
            for j in range(2):
                kugel('weiss', 0.015, 1.6 + j * 0.055, y + 0.01, -2.195 + i * 0.043, sy=0.6, seg=8, ringe=5)
    with ding('tabletki', von=(2.3, -2.2), frei=True):
        zylinder('glas_braun', 0.032, 0.055, 1.76, y, -2.15, 14); zylinder('weiss', 0.034, 0.018, 1.76, y + 0.055, -2.15, 14)
    with ding('paket_lda', von=(2.3, -2.2), frei=True):             # vorn links
        w.polster('glas_blau', 1.04, y, -1.9, 1.28, y + 0.055, -1.73, r=0.025, fein=2); kiste('weiss', 1.1, y + 0.05, -1.85, 1.22, y + 0.066, -1.78, r=0.004)
    with ding('stetoskop', von=(2.3, -2.2), frei=True):             # vorn rechts
        rohr('dunkel', [(1.57, y + 0.01, -1.87), (1.72, y + 0.01, -1.88), (1.77, y + 0.01, -1.8), (1.65, y + 0.01, -1.74), (1.58, y + 0.01, -1.79)], 0.011, seg=6, rund=0.05)
        zylinder('chrom', 0.038, 0.018, 1.57, y, -1.87, 14)
    with ding('vesy', von=(2.2, -3.9)):
        kiste('weiss', 1.55, 0.0, -4.85, 2.0, 0.08, -4.45, r=0.02); kiste('dunkel', 1.62, 0.08, -4.72, 1.93, 0.085, -4.5, r=0)
        rohr('chrom', [(1.78, 0.07, -4.82), (1.78, 1.15, -4.82)], 0.02, seg=8); kiste('weiss', 1.66, 1.12, -4.86, 1.9, 1.24, -4.78, r=0.015); kiste('scheibe_hell', 1.7, 1.15, -4.779, 1.86, 1.21, -4.775, r=0)
    with ding('chasy', frei=True):
        from mathutils import Matrix as M
        x, yy, z = 1.95, 2.3, -4.985
        for prof, m in (([(0.16, 0), (0.17, 0.02), (0.16, 0.034)], 'h_blau'), ([(0.135, 0.004), (0.135, 0.038)], 'weiss')):
            dreh(m, prof, x, 0, 0, 24)
            w.TEILE[-1].data.transform(M.Translation(w.P(x, yy, z)) @ M.Rotation(math.radians(90), 4, 'X') @ M.Translation(-w.P(x, 0, 0)))
        kiste('dunkel', x - 0.006, yy - 0.005, z + 0.042, x + 0.006, yy + 0.1, z + 0.048, r=0); kiste('dunkel', x - 0.005, yy - 0.006, z + 0.042, x + 0.075, yy + 0.006, z + 0.049, r=0)
    with ding('halat', frei=True):
        kiste('messing', 7.37, 1.72, -0.55, 7.398, 1.76, -0.5, r=0.004)
        schlauch('h_waesche', [(7.34, 1.73, -0.52, 0.04), (7.3, 1.58, -0.52, 0.1), (7.3, 1.2, -0.52, 0.11), (7.3, 0.86, -0.52, 0.13)], seg=12)
