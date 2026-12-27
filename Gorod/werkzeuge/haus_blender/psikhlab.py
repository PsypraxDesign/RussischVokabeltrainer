"""Psychologisches Labor (Modul psikhlab), 6,0 × 5,0 m: in der Nordwestecke Pawlows Versuchsstand (Hundemodell im Gestell, Lämpchen,
Klingel, Messröhrchen, Metronom), in der Mitte der Versuchstisch (Silbenkarten, Stoppuhr, Würfel, unterbrochenes Puzzle), im Norden
das Fenster mit den gemalten Porträts, im Osten Tafel, Linienkarten, Kerzenaufgabe und Tachistoskop, im Westen der Schrank mit Gehirnmodell."""
import math

import kit
import stoffe
from kit import (Raum, aufhellung, bild, bild_wand, ding, gruppe, kiste, kugel, material, rohr, schlauch, stuhl, tischlampe, topfpflanze,
                 zylinder)
import werkstatt as w
from werkstatt import dreh

AUGEN = [(0.35, -4.65, 5.65, -0.3)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
FLAECHEN = kit.flaechen_json


def bau():
    stoffe.alles(); kit.tafel('psikhlab')
    material('pl_wand', '#dfe6dc', 'korn', 0.5, glanz=0.08, rau=0.85)
    material('pl_sockel', '#7f9a8c', 'korn', 0.6, glanz=0.3, rau=0.55)
    material('pl_boden', '#b9a98f', 'korn', 0.4, glanz=0.45, rau=0.35)
    material('pl_hirn', '#dc9a98', glanz=0.3, rau=0.5)
    material('pl_hund', '#c9955c', glanz=0.15, rau=0.75)
    r = Raum(6.0, 5.0, 2.9, waende='pl_wand', boden='pl_boden', fenster=[('N', 2.35, 3.85, 0.95, 2.25)], tueren=[('S', 0.55, 1.45, 2.1)],
             sockel=1.1, sockel_mat='pl_sockel')
    r.heizung('N', 2.5, 3.7); r.schalter('S', 1.7); r.steckdose('W', -0.5)
    pawlow(); tisch_mitte(); nord(r); ost(r); west(r); sued(r); sachen(r)
    topfpflanze(5.6, 0.0, -4.6, 0.75, r=0.16, art='hoch')
    with ding('korzina'):
        dreh('h_korb', [(0.11, 0.0), (0.15, 0.34), (0.135, 0.34), (0.1, 0.02), (0, 0.02)], 5.55, 0.0, -0.45, 16)
    with ding('khalat', frei=True):                                                  # Laborkittel am Haken
        for k, (b, t) in enumerate(((0.17, 0.05), (0.23, 0.06), (0.21, 0.05))):
            kiste('weiss', 2.55 - b, 1.55 - 0.3 * k, -0.02 - t, 2.55 + b, 1.85 - 0.3 * k, -0.02, r=0.03)
        rohr('h_holz', [(2.3, 1.9, -0.06), (2.8, 1.9, -0.06)], 0.018, seg=8)
    kit.deckenlampe(3.0, -2.5, 2.9, r=0.34, watt=40, art='flach'); aufhellung(r, 26)


def pawlow():
    """Versuchsstand in der Nordwestecke: der Hund steht im Gestell und schaut nach Osten zur Lampe."""
    x, z = 0.95, -3.65
    with ding('stol', von=(2.0, -2.6)):
        kiste('h_holz', 0.45, 0.42, -3.98, 1.55, 0.47, -3.32, r=0.012, seg=2)
    with ding('stol', von=(2.0, -2.6)):
        for a in (0.49, 1.47):
            for b in (-3.94, -3.4):
                kiste('h_holz', a, 0, b, a + 0.04, 0.422, b + 0.04, r=0.006)
    with ding('stanok', von=(2.0, -2.6), frei=True):                                 # Gestell mit Gurten
        for a in (0.55, 1.42):
            for b in (-3.9, -3.4):
                rohr('messing', [(a, 0.47, b), (a, 1.2, b)], 0.016, seg=8)
        for b in (-3.9, -3.4):
            rohr('messing', [(0.55, 1.2, b), (1.42, 1.2, b)], 0.014, seg=8)
        for a in (0.78, 1.14):
            rohr('h_leder', [(a, 1.2, -3.9), (a, 0.9, -3.78), (a, 0.88, -3.52), (a, 1.2, -3.4)], 0.01, seg=6)
    with ding('sobaka', von=(2.0, -2.6), frei=True):
        schlauch('pl_hund', [(0.66, 0.79, z, 0.1), (0.8, 0.8, z, 0.135), (1.0, 0.79, z, 0.12), (1.16, 0.82, z, 0.13)], seg=16)
        for a in (0.72, 1.14):
            for d in (-0.075, 0.075):
                schlauch('pl_hund', [(a, 0.76, z + d, 0.042), (a + 0.01, 0.6, z + d, 0.03), (a, 0.49, z + d, 0.028)], seg=8)
                kugel('pl_hund', 0.036, a + 0.02, 0.495, z + d, sy=0.7, seg=8, ringe=5)
        schlauch('pl_hund', [(1.15, 0.86, z, 0.085), (1.24, 1.0, z, 0.065)], seg=12)
        kugel('pl_hund', 0.095, 1.28, 1.05, z, seg=16, ringe=11)
        schlauch('pl_hund', [(1.32, 1.03, z, 0.058), (1.44, 1.0, z, 0.042)], seg=10)
        kugel('dunkel', 0.022, 1.465, 1.008, z, seg=8, ringe=6)
        for d in (-0.04, 0.04):
            kugel('dunkel', 0.013, 1.352, 1.085, z + d, seg=8, ringe=5)
            schlauch('h_holz_dunkel', [(1.27, 1.12, z + d * 1.7, 0.032), (1.25, 1.02, z + d * 2.5, 0.038), (1.27, 0.95, z + d * 2.5, 0.014)], seg=8)
        schlauch('pl_hund', [(0.67, 0.83, z, 0.035), (0.56, 0.94, z, 0.022), (0.55, 1.04, z, 0.012)], seg=8)
    with ding('probirka', von=(2.0, -2.6), frei=True):                               # Messröhrchen mit Schlauch von der Wange
        rohr('kunststoff_grau', [(1.34, 0.98, z + 0.06), (1.42, 0.82, z + 0.16), (1.46, 0.7, z + 0.22)], 0.007, seg=6, rund=0.05)
        dreh('glas', [(0.012, 0.0), (0.028, 0.02), (0.028, 0.22), (0.033, 0.225)], 1.46, 0.47, z + 0.22, 14, offen=True)
        zylinder('h_blau', 0.024, 0.07, 1.46, 0.475, z + 0.22, 12)
        for k in range(6):
            kiste('dunkel', 1.485, 0.5 + k * 0.03, z + 0.212, 1.492, 0.503 + k * 0.03, z + 0.228, r=0)
    with ding('lampochka', von=(2.4, -2.7), frei=True):                              # Signallampe auf einem Stativ vor dem Hund
        zylinder('dunkel', 0.11, 0.025, 1.92, 0.0, -3.66, 20)
        rohr('stahl', [(1.92, 0.02, -3.66), (1.92, 1.1, -3.66)], 0.013, seg=8)
        zylinder('dunkel', 0.045, 0.06, 1.92, 1.1, -3.66, 16)
        kugel('h_schirm', 0.06, 1.92, 1.215, -3.66, seg=14, ringe=10)
    with ding('zvonok', frei=True):                                                  # elektrische Klingel an der Nordwand
        kiste('h_holz_dunkel', 1.55, 1.52, -4.99, 1.85, 1.9, -4.96, r=0.008)
        for dy in (1.63, 1.79):
            dreh('messing', [(0.062, 0.0), (0.055, 0.03), (0.03, 0.05), (0, 0.055)], 1.7, dy - 0.02, -4.93, 18)
        rohr('dunkel', [(1.7, 1.71, -4.93), (1.79, 1.71, -4.93)], 0.008, seg=6); kugel('dunkel', 0.018, 1.8, 1.71, -4.93, seg=8, ringe=6)
    with ding('stol', von=(1.6, -2.4)):                                              # Beistelltischchen
        kiste('h_holz', 0.2, 0.7, -3.0, 0.68, 0.735, -2.55, r=0.008)
    with ding('stol', von=(1.6, -2.4)):
        for a in (0.23, 0.61):
            for b in (-2.97, -2.62):
                kiste('h_holz', a, 0, b, a + 0.035, 0.702, b + 0.035, r=0.004)
    with ding('metronom', von=(1.6, -2.4), frei=True):
        dreh('h_holz_dunkel', [(0.11, 0.0), (0.11, 0.03), (0.095, 0.035), (0.028, 0.3), (0, 0.31)], 0.44, 0.735, -2.77, 4, scharf=20)
        rohr('stahl', [(0.53, 0.8, -2.77), (0.555, 1.1, -2.72)], 0.006, seg=6)
        kiste('messing', 0.525, 0.93, -2.77, 0.565, 0.975, -2.72, r=0.006)


def tisch_mitte():
    x1, x2, z1, z2, y = 2.3, 3.9, -2.55, -1.65, 0.75
    with ding('stol', von=(3.1, -0.9)):
        kiste('h_eiche', x1, y - 0.04, z1, x2, y, z2, r=0.014, seg=2)
    with ding('stol', von=(3.1, -0.9)):
        for a in (x1 + 0.06, x2 - 0.11):
            for b in (z1 + 0.06, z2 - 0.11):
                kiste('h_eiche', a, 0, b, a + 0.05, y - 0.038, b + 0.05, r=0.006)
    stuhl('h_holz', 2.75, -1.35, 180, sitz='h_petrol', von=(3.3, -0.8))
    stuhl('h_holz', 3.5, -2.9, 0, sitz='h_petrol', von=(4.3, -2.2))
    with ding('kartochki', von=(3.1, -0.9), frei=True):
        for i, (f, gx) in enumerate((('silbe1', 2.45), ('silbe2', 2.62), ('silbe3', 2.79))):
            gz = -1.9 + (i % 2) * 0.03
            kiste('h_papier', gx, y + 0.001, gz - 0.11, gx + 0.14, y + 0.012, gz, r=0)
            bild(f, (gx, y + 0.0135, gz), (gx + 0.14, y + 0.0135, gz), (gx + 0.14, y + 0.0135, gz - 0.11), (gx, y + 0.0135, gz - 0.11))
    with ding('sekundomer', von=(3.1, -0.9), frei=True):
        zylinder('chrom', 0.07, 0.028, 3.12, y, -1.85, 24, fase=0.008)
        bild('stoppuhr', (3.07, y + 0.0295, -1.8), (3.17, y + 0.0295, -1.8), (3.17, y + 0.0295, -1.9), (3.07, y + 0.0295, -1.9))
        zylinder('chrom', 0.014, 0.022, 3.12, y + 0.004, -1.935, 10)
    with ding('kubik', von=(3.1, -0.9), frei=True):
        for gx, gz, m in ((3.33, -1.8, 'weiss'), (3.42, -1.9, 'h_rot')):
            kiste(m, gx - 0.032, y, gz - 0.032, gx + 0.032, y + 0.064, gz + 0.032, r=0.01, seg=2)
            bild('wuerfel', (gx - 0.024, y + 0.0655, gz + 0.024), (gx + 0.024, y + 0.0655, gz + 0.024), (gx + 0.024, y + 0.0655, gz - 0.024), (gx - 0.024, y + 0.0655, gz - 0.024))
    with ding('golovolomka', von=(3.1, -0.9), frei=True):                            # Puzzle, zwei Teile fehlen noch
        kiste('h_karton', 3.5, y, -2.3, 3.84, y + 0.008, -2.02, r=0)
        bild('puzzle', (3.51, y + 0.0095, -2.03), (3.83, y + 0.0095, -2.03), (3.83, y + 0.0095, -2.29), (3.51, y + 0.0095, -2.29))
        for gx, gz, g in ((3.62, -1.98, 20), (3.76, -1.95, -35)):
            with gruppe((gx, 0, gz), g):
                kiste('h_senf', gx - 0.04, y, gz - 0.035, gx + 0.04, y + 0.012, gz + 0.035, r=0.006)
    with ding('pesochnye', von=(3.1, -0.9), frei=True):                             # Sanduhr
        for h in (0.0, 0.17):
            zylinder('h_holz_dunkel', 0.05, 0.014, 3.2, y + h, -2.37, 16)
        for gx, gz in ((-0.038, 0), (0.019, 0.033), (0.019, -0.033)):
            rohr('messing', [(3.2 + gx, y + 0.01, -2.37 + gz), (3.2 + gx, y + 0.175, -2.37 + gz)], 0.004, seg=5)
        dreh('h_senf', [(0.032, 0.014), (0.03, 0.04), (0.004, 0.09), (0.018, 0.11), (0.0, 0.115)], 3.2, y, -2.37, 14)
        dreh('glas', [(0.004, 0.09), (0.032, 0.15), (0.032, 0.17)], 3.2, y, -2.37, 14, offen=True)
    with ding('telefon', von=(3.1, -0.9), frei=True):
        kiste('dunkel', 2.92, y, -2.4, 3.01, y + 0.014, -2.22, r=0.006)
        kiste('h_schirm_an', 2.928, y + 0.014, -2.39, 3.002, y + 0.016, -2.23, r=0)
    with ding('tetrad', von=(3.1, -0.9), frei=True):
        kiste('h_blau', 2.45, y, -2.45, 2.69, y + 0.022, -2.12, r=0.004)
        bild('heft', (2.46, y + 0.0235, -2.13), (2.68, y + 0.0235, -2.13), (2.68, y + 0.0235, -2.44), (2.46, y + 0.0235, -2.44))
    with ding('ruchka', von=(3.1, -0.9), frei=True):
        rohr('dunkel', [(2.76, y + 0.012, -2.4), (2.88, y + 0.012, -2.24)], 0.009, seg=8)


def nord(r):
    for feld, a, wort in (('pawlow', 4.3, 'portret'), ('zeigarnik', 4.85, 'portret'), ('bernstein', 5.4, 'portret')):
        r.bild(feld, 'N', a, 1.78, 0.44, 0.55, wort=wort)
    r.bild('plakat', 'N', 0.85, 2.0, 0.5, 0.667, wort='plakat', rahmen='h_lack')
    r.vorhaenge('N', 2.35, 3.85, 'h_creme', y1=0.95, y2=2.42, breit=0.26)


def ost(r):
    with ding('doska', frei=True):
        bild_wand('kurve', 'O', -3.3, 1.68, 1.3, 0.85, 6.0, rahmen='h_holz', rand=0.045)
        kiste('h_holz', 5.9, 1.18, -3.95, 5.99, 1.22, -2.65, r=0.004)
    with ding('mel', frei=True):
        for k in range(3):
            rohr('weiss', [(5.92, 1.236, -3.55 + k * 0.14), (5.94, 1.236, -3.44 + k * 0.14)], 0.014, seg=8)
        kiste('h_senf', 5.9, 1.22, -3.1, 5.97, 1.31, -2.9, r=0.008)
        for k in range(5):
            rohr('weiss', [(5.935, 1.3, -3.075 + k * 0.038), (5.935, 1.37, -3.075 + k * 0.038)], 0.011, seg=8)
    r.zone('chasy', 'O', -1.7, -1.3, 2.1, 2.5, 0.0, 0.06)
    with ding('chasy', frei=True):
        r.q('h_holz_dunkel', 'O', -1.69, -1.31, 2.11, 2.49, 0, 0.04, r=0.02)
        bild('uhr', (5.956, 2.14, -1.66), (5.956, 2.14, -1.34), (5.956, 2.46, -1.34), (5.956, 2.46, -1.66))
    # Linienkarten auf der Staffelei, Nordostecke
    with ding('linii', von=(4.3, -3.0)):
        with gruppe((4.55, 0, -4.35), 0):
            for dx in (-0.3, 0.3):
                rohr('h_eiche', [(4.55 + dx, 0.0, -4.34), (4.55 + dx * 0.7, 1.65, -4.37)], 0.018, seg=8)
            rohr('h_eiche', [(4.55, 0.0, -4.7), (4.55, 1.6, -4.38)], 0.018, seg=8)
    with ding('linii', von=(4.3, -3.0), frei=True):
        kiste('h_papier', 4.19, 0.86, -4.32, 4.91, 1.4, -4.3, r=0)
        bild('linien', (4.2, 0.87, -4.298), (4.9, 0.87, -4.298), (4.9, 1.39, -4.298), (4.2, 1.39, -4.298))
        kiste('h_eiche', 4.18, 0.83, -4.32, 4.92, 0.86, -4.26, r=0.004)
    # Dunckers Kerzenaufgabe
    with ding('stol', von=(4.4, -2.6)):
        kiste('h_weissholz', 5.2, 0.72, -3.05, 5.9, 0.76, -2.15, r=0.01)
    with ding('stol', von=(4.4, -2.6)):
        for a in (5.24, 5.82):
            for b in (-3.01, -2.23):
                kiste('h_weissholz', a, 0, b, a + 0.04, 0.722, b + 0.04, r=0.004)
    with ding('svecha', von=(4.4, -2.6), frei=True):
        zylinder('porzellan', 0.028, 0.2, 5.45, 0.76, -2.92, 14)
        rohr('dunkel', [(5.45, 0.96, -2.92), (5.45, 0.98, -2.92)], 0.003, seg=5)
    with ding('korobka', von=(4.4, -2.6), frei=True):
        kiste('h_karton', 5.34, 0.76, -2.72, 5.6, 0.772, -2.5, r=0)
        for q in ((5.34, -2.72, 5.352, -2.5), (5.588, -2.72, 5.6, -2.5), (5.352, -2.72, 5.588, -2.708), (5.352, -2.512, 5.588, -2.5)):
            kiste('h_karton', q[0], 0.772, q[1], q[2], 0.83, q[3], r=0.002)
    with ding('knopki', von=(4.4, -2.6), frei=True):
        for i in range(11):
            a = i * 2.3
            gx, gz = 5.7 + 0.07 * math.sin(a) * (0.4 + (i % 3) * 0.3), -2.62 + 0.07 * math.cos(a) * (0.4 + (i % 4) * 0.25)
            zylinder('messing', 0.014, 0.005, gx, 0.76, gz, 10); rohr('stahl', [(gx, 0.765, gz), (gx + 0.004, 0.79, gz)], 0.002, seg=4)
    with ding('spichki', von=(4.4, -2.6), frei=True):
        kiste('h_blau', 5.38, 0.76, -2.4, 5.52, 0.8, -2.3, r=0.004)
        for k in range(3):
            rohr('h_eiche', [(5.55 + k * 0.03, 0.765, -2.42), (5.6 + k * 0.025, 0.765, -2.3)], 0.004, seg=5)
            kugel('h_rot', 0.008, 5.6 + k * 0.025, 0.767, -2.3, seg=6, ringe=4)
    # Tachistoskop auf eigenem Tisch, Südosten
    with ding('stol', von=(4.4, -1.0)):
        kiste('h_holz', 5.1, 0.72, -1.55, 5.9, 0.76, -0.85, r=0.01)
    with ding('stol', von=(4.4, -1.0)):
        for a in (5.14, 5.82):
            for b in (-1.51, -0.93):
                kiste('h_holz', a, 0, b, a + 0.04, 0.722, b + 0.04, r=0.004)
    with ding('takhistoskop', von=(4.4, -1.0), frei=True):                           # Kasten mit Guckloch und Bildfenster
        kiste('dunkel', 5.35, 0.76, -1.38, 5.75, 1.08, -1.02, r=0.02, seg=2)
        kiste('h_holz_dunkel', 5.2, 0.9, -1.27, 5.36, 1.02, -1.13, r=0.012)
        kiste('gummi', 5.17, 0.91, -1.26, 5.205, 1.01, -1.14, r=0.008)
        kiste('h_holz', 5.34, 1.08, -1.39, 5.76, 1.11, -1.01, r=0.006)


def west(r):
    # Schrank mit Glasfächern (offen) für Modell und Waage
    with ding('shkaf', von=(1.5, -1.5)):
        kiste('h_holz', 0.02, 0.0, -2.0, 0.46, 0.85, -0.85, r=0.012, seg=2)
        for k in (0, 1):
            kiste('h_holz_dunkel', 0.46, 0.08, -1.96 + k * 0.57, 0.475, 0.78, -1.44 + k * 0.57, r=0.006)
    with ding('mozg', von=(1.5, -1.5), frei=True):
        zylinder('h_holz_dunkel', 0.09, 0.03, 0.26, 0.85, -1.72, 18); rohr('messing', [(0.26, 0.87, -1.72), (0.26, 0.95, -1.72)], 0.012, seg=8)
        for gz, gr in ((-1.8, 0.078), (-1.72, 0.092), (-1.64, 0.084)):              # von vorn im Profil: länglich
            kugel('pl_hirn', gr, 0.26, 1.055, gz, sy=0.9, seg=18, ringe=12)
        rnd = __import__('random').Random(4)
        for i in range(26):                                                          # Windungen auf der Schauseite und oben
            gz, gy = -1.86 + rnd.random() * 0.27, 1.02 + rnd.random() * 0.115
            tief = 1 - ((gz + 1.72) / 0.16) ** 2 - ((gy - 1.055) / 0.095) ** 2
            gx = 0.262 + 0.086 * max(0.05, tief) ** 0.5
            dz, dy = rnd.uniform(-0.03, 0.03), rnd.uniform(-0.022, 0.022)
            schlauch('pl_hirn', [(gx - 0.008, gy - dy, gz - dz, 0.007), (gx + 0.006, gy + dy * 0.6, gz, 0.011), (gx - 0.008, gy - dy * 0.3, gz + dz, 0.007)], seg=6)
        kugel('pl_hirn', 0.042, 0.27, 0.975, -1.65, sy=0.75, seg=12, ringe=8)        # Kleinhirn
        rohr('h_creme', [(0.26, 0.99, -1.71), (0.26, 0.93, -1.7)], 0.02, seg=8)
    with ding('vesy', von=(1.5, -1.5), frei=True):
        kiste('dunkel', 0.14, 0.85, -1.26, 0.38, 0.9, -1.02, r=0.012)
        rohr('messing', [(0.26, 0.9, -1.14), (0.26, 1.18, -1.14)], 0.011, seg=8)
        rohr('messing', [(0.26, 1.17, -1.34), (0.26, 1.17, -0.94)], 0.009, seg=8)
        for d in (-0.19, 0.19):
            for e in (-0.03, 0.03):
                rohr('stahl', [(0.26, 1.17, -1.14 + d), (0.26 + e, 1.02, -1.14 + d)], 0.0025, seg=4)
            dreh('messing', [(0.0, 0.0), (0.055, 0.008), (0.065, 0.022)], 0.26, 1.0, -1.14 + d, 16, offen=True)
    with ding('lampa', von=(1.5, -1.5), frei=True):
        pass_lampe()
    with ding('polka', frei=True):
        kiste('h_holz', 0.0, 1.55, -2.1, 0.28, 1.58, -0.8, r=0.004)
        for z in (-2.0, -0.9):
            rohr('messing', [(0.01, 1.42, z), (0.24, 1.55, z)], 0.008, seg=6)
    kit.buecher(-2.05, -1.35, 1.58, 0.02, tief=0.22, hoch=0.28, achse='z', saat=3, wort='knigi')
    with ding('papka', frei=True):
        for k, m in enumerate(('h_rot', 'h_blau', 'h_gruen', 'h_senf')):
            kiste(m, 0.03, 1.58, -1.3 + k * 0.085, 0.25, 1.89, -1.225 + k * 0.085, r=0.006)


def sued(r):
    """Vitrine mit Medaille und Briefabschrift, Bild von Leningrad, daneben das Kaffeetischchen aus der Kellner-Geschichte."""
    for unten in (True, False):
        with ding('vitrina', von=(3.6, -1.3)):
            if unten:
                for a in (3.14, 4.22):
                    for b in (-0.5, -0.1):
                        kiste('h_holz_dunkel', a, 0, b, a + 0.04, 0.782, b + 0.04, r=0.004)
            else:
                kiste('h_holz_dunkel', 3.12, 0.78, -0.53, 4.28, 0.82, -0.06, r=0.008)
                for q in ((3.12, -0.53, 4.28, -0.51), (3.12, -0.08, 4.28, -0.06), (3.12, -0.51, 3.14, -0.08), (4.26, -0.51, 4.28, -0.08)):
                    kiste('messing', q[0], 0.82, q[1], q[2], 0.85, q[3], r=0.002)
    with ding('medal', von=(3.6, -1.3), frei=True):
        kiste('h_blau', 3.34, 0.82, -0.4, 3.54, 0.828, -0.2, r=0.003)
        zylinder('messing', 0.05, 0.012, 3.44, 0.828, -0.27, 24, fase=0.004)
        kiste('h_rot', 3.42, 0.828, -0.38, 3.46, 0.834, -0.31, r=0)
    with ding('pismo', von=(3.6, -1.3), frei=True):
        bild('brief', (3.98, 0.822, -0.44), (3.78, 0.822, -0.44), (3.78, 0.822, -0.14), (3.98, 0.822, -0.14))
    r.bild('newa', 'S', 3.7, 1.7, 0.72, 0.5, wort='kartina')
    with ding('stol', von=(4.3, -1.1)):
        zylinder('h_weissholz', 0.37, 0.03, 4.72, 0.72, -0.42, 28, fase=0.008)
    with ding('stol', von=(4.3, -1.1)):
        dreh('h_holz_dunkel', [(0.2, 0), (0.18, 0.03), (0.035, 0.08), (0.03, 0.66), (0.09, 0.72)], 4.72, 0, -0.42, 16)
    with ding('tarelka', von=(4.3, -1.1), frei=True):
        dreh('porzellan', [(0.06, 0), (0.1, 0.012), (0.115, 0.022)], 4.56, 0.75, -0.27, 24, offen=True)
        zylinder('porzellan', 0.07, 0.006, 4.56, 0.75, -0.27, 24)
    with ding('chashka', von=(4.3, -1.1), frei=True):
        zylinder('porzellan', 0.06, 0.006, 4.93, 0.75, -0.42, 20)
        dreh('h_rot', [(0.025, 0), (0.038, 0.012), (0.044, 0.075), (0.039, 0.075), (0.033, 0.014)], 4.93, 0.756, -0.42, 18)
        rohr('h_rot', [(4.97, 0.815, -0.42), (5.005, 0.8, -0.42), (4.97, 0.775, -0.42)], 0.007, seg=6, rund=0.02)
    with ding('schet', von=(4.3, -1.1), frei=True):
        bild('schet', (4.8, 0.752, -0.51), (4.64, 0.752, -0.51), (4.64, 0.752, -0.74), (4.8, 0.752, -0.74))
    with ding('diagramma', frei=True):
        bild_wand('balken', 'O', -1.0, 1.55, 0.6, 0.5, 6.0, rahmen='h_lack', rand=0.025)
    r.zone('zerkalo', 'W', -2.98, -2.58, 1.25, 1.85, 0.0, 0.05)
    with ding('zerkalo', frei=True):
        r.q('h_holz', 'W', -2.98, -2.58, 1.25, 1.85, 0, 0.025, r=0.012)
        r.q('spiegel', 'W', -2.95, -2.61, 1.28, 1.82, 0.024, 0.028, r=0)


def sachen(r):
    """Die Anschauungsstücke zu den Kursen."""
    r.bild('gorilla', 'W', -4.35, 1.95, 0.46, 0.6, wort='gorilla', rahmen='h_lack', rand=0.02)
    r.bild('glaz', 'W', -3.7, 1.95, 0.46, 0.6, wort='glaz', rahmen='h_lack', rand=0.02)
    r.bild('mishen', 'O', -4.45, 1.6, 0.5, 0.5, wort='mishen', rand=0.025)
    r.bild('litsa', 'S', 4.8, 1.6, 0.66, 0.46, wort='litsa', rahmen='h_lack', rand=0.02)
    with ding('myach', von=(3.6, -3.6), frei=True):
        kugel('h_rot', 0.13, 4.0, 0.13, -4.55, seg=20, ringe=14)
    with ding('podarok', von=(2.2, -1.1)):
        kiste('h_petrol', 1.98, 0.0, -0.4, 2.26, 0.24, -0.12, r=0.01)
        kiste('h_senf', 2.095, 0.001, -0.405, 2.145, 0.246, -0.115, r=0)
        kiste('h_senf', 1.975, 0.002, -0.285, 2.265, 0.244, -0.235, r=0)
        for d in (-0.045, 0.045):
            kugel('h_senf', 0.035, 2.12 + d, 0.27, -0.26, sy=0.6, seg=10, ringe=6)
    with ding('zefir', von=(4.3, -1.1), frei=True):
        for dx, dz in ((-0.03, -0.01), (0.035, 0.015)):
            dreh('h_waesche', [(0.03, 0), (0.033, 0.018), (0.02, 0.038), (0, 0.044)], 4.56 + dx, 0.757, -0.27 + dz, 14)
    with ding('podushka', von=(4.3, -2.2), frei=True):
        w.polster('h_senf', 3.34, 0.49, -3.06, 3.66, 0.6, -2.76, r=0.05)
    with ding('tumba', von=(2.3, -3.6)):
        kiste('h_weissholz', 1.72, 0.0, -4.99, 2.24, 0.82, -4.6, r=0.012, seg=2)
        kiste('h_eiche', 1.7, 0.82, -5.0, 2.26, 0.85, -4.58, r=0.008)
        kiste('messing', 1.95, 0.5, -4.6, 2.01, 0.53, -4.585, r=0.004)
    with ding('cherep', von=(2.3, -3.6), frei=True):
        kugel('porzellan', 0.085, 1.87, 0.985, -4.8, sy=0.92, seg=18, ringe=12)
        kiste('porzellan', 1.83, 0.85, -4.79, 1.91, 0.93, -4.71, r=0.025, seg=2)
        for d in (-0.028, 0.028):
            kugel('dunkel', 0.019, 1.87 + d, 0.975, -4.722, seg=10, ringe=6)
        kugel('dunkel', 0.009, 1.87, 0.942, -4.713, seg=8, ringe=5)
    with ding('prut', von=(2.3, -3.6), frei=True):
        for a in (2.02, 2.17):
            kiste('h_holz_dunkel', a, 0.85, -4.76, a + 0.035, 0.9, -4.7, r=0.006)
        schlauch('stahl', [(1.98, 0.915, -4.73, 0.012), (2.14, 0.915, -4.73, 0.016), (2.23, 0.915, -4.73, 0.004)], seg=10)
    with ding('anketa', von=(4.4, -1.0), frei=True):
        bild('anketa', (5.12, 0.763, -1.22), (5.32, 0.763, -1.22), (5.32, 0.763, -1.5), (5.12, 0.763, -1.5))
    with ding('molotok', von=(3.6, -1.3), frei=True):
        rohr('h_eiche', [(3.62, 0.835, -0.42), (3.62, 0.835, -0.2)], 0.012, seg=8)
        kiste('stahl', 3.575, 0.82, -0.21, 3.665, 0.855, -0.17, r=0.006)
        rohr('stahl', [(3.7, 0.832, -0.4), (3.72, 0.832, -0.24)], 0.01, seg=6)
    with ding('kamera', von=(4.4, -3.4)):
        for a in (0.3, 2.4, 4.5):
            rohr('dunkel', [(5.5 + 0.2 * math.sin(a), 0.0, -3.62 + 0.2 * math.cos(a)), (5.5, 1.05, -3.62)], 0.012, seg=6)
    with ding('kamera', von=(4.4, -3.4), frei=True):
        kiste('h_holz_dunkel', 5.4, 1.05, -3.72, 5.6, 1.25, -3.52, r=0.015)
        rohr('dunkel', [(5.4, 1.15, -3.62), (5.31, 1.15, -3.62)], 0.045, seg=16)
        for dz in (-0.07, 0.07):
            rohr('dunkel', [(5.5, 1.31, -3.62 + dz - 0.02), (5.5, 1.31, -3.62 + dz + 0.02)], 0.06, seg=18)


def pass_lampe():
    zylinder('messing', 0.06, 0.014, 0.24, 0.85, -0.95, 16)
    rohr('messing', [(0.24, 0.86, -0.95), (0.2, 1.14, -0.95), (0.33, 1.24, -0.95)], 0.009, seg=8, rund=0.04)
    dreh('h_gruen', [(0.075, 0.0), (0.05, 0.05), (0.02, 0.075), (0, 0.078)], 0.34, 1.175, -0.95, 18)
    kit.flaechenlicht(0.34, 1.17, -0.95, 0.1, 0.1, (0, -1, 0), 4, (1.0, 0.82, 0.58))
