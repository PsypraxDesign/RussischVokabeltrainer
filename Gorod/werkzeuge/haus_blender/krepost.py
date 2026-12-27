"""Peter-und-Paul-Festung (Петропа́вловская кре́пость): Festungshof im Sommerlicht. Norden: die Kathedrale mit der goldenen Spitze und dem Engel,
rechts daneben eine offene Grabnische; Westen: das Tor zur Newa; vorn links die Bastion mit der Mittagskanone; rechts der Gefängnisbau mit einer
offenen Zelle der Trubezkoi-Bastion. Stark verkleinert. Baukasten kirche.py, Fakten: petersburg/quellen.md."""
import math

import eng
import kirche as ki
import kit
import stoffe
import werkstatt as w
from kit import bild, ding, draussen, schlauch, tafel, zone
from werkstatt import dreh, flaeche, kiste, kugel, material, rohr, zylinder

AUGEN = [(1.3, -34.8, 38.8, -0.8)]
RASTER = 1.8
MITTEL = 0.62
WELT = (0.64, 0.73, 0.9)
GROB = {'kp_pflaster': 0.35, 'kp_dach': 0.4}
FLAECHEN = lambda: eng.flaechen_json(AUGEN)


def bau():
    stoffe.alles(); tafel('krepost'); draussen(40, 36, 40)
    kit.RAUM['raum'] = [0, 0, -36, 40, 40, 0]
    for n, f, k in (('gelb', '#e9bd68', 'korn'), ('weiss', '#f3efe2', 'korn'), ('ziegel', '#e8c7b4', 'ziegel'), ('granit', '#9a938b', 'korn'), ('stein', '#d9d0bd', 'korn'),
                    ('putz', '#b9b6aa', 'korn')):
        material('kp_' + n, f, k, 0.95 if k == 'ziegel' else 1.0, glanz=0.06, rau=0.85, laengs=False)
    material('kp_pflaster', '#e6dfd2', 'pflaster', 2.0, laengs=False)
    material('kp_gras', '#7fa95a', 'korn', 0.5, glanz=0.02, rau=1.0, laengs=False)
    material('kp_laub', '#5b8f46', 'korn', 0.25, glanz=0.04, rau=0.95)
    material('kp_dach', '#5e8270', 'korn', 1.4, glanz=0.2, rau=0.5)
    material('kp_gold', '#eab53f', metall=True, glanz=1.0, rau=0.22)
    material('kp_eisen', '#2f3338', glanz=0.5, rau=0.4)
    material('kp_gruen', '#55663c', glanz=0.3, rau=0.5)
    material('kp_glas', '#2b3a48', glanz=0.8, rau=0.1)
    material('kp_holz', '#8a5f38', 'holz', 0.8, glanz=0.2, rau=0.55)
    material('kp_rot', '#b23a2c', glanz=0.25, rau=0.5)
    material('kp_decke', '#8d8a80', 'korn', 0.2, glanz=0.02, rau=1.0)
    with ding('bruschatka', frei=True):
        flaeche('kp_pflaster', -6, -36, 40, 0, 0)
    mauern(); tor(); kathedrale(); gruft(); bastion(); zelle(); gefaengnis(); gruen()
    for q in ((-9, -0.5, -46, 50, 46, -44), (-9, -0.5, 8, 50, 46, 10), (-10, -0.5, -46, -8, 46, 10), (48, -0.5, -46, 50, 46, 10), (-10, 45, -46, 50, 46, 10)):
        zone('nebo', *q)
    w.sonne((0.34, -0.62, -0.70), 4.0, (1.0, 0.93, 0.8))


def fenster_reihe(wand, werte, y, breit, hoch, ebene, wort='okno'):
    for a in werte:
        with ding(wort, frei=True):
            ki.fenster(wand, a, y, breit, hoch, ebene, rahmen='kp_weiss', glas='kp_glas')


def mauern():
    """Festungsmauer rundum: Granitsockel, Ziegel, weiße Kante. Im Westen die Toröffnung z −20 … −16."""
    for x1, z1, x2, z2 in ((0, -36, 1, -20), (0, -16, 1, 0), (1, -36, 40, -35), (39, -35, 40, 0), (1, -0.5, 39, 0.4)):
        with ding('stena'):
            kiste('kp_granit', x1 - 0.06, 0, z1 - 0.06, x2 + 0.06, 1.1, z2 + 0.06, r=0.03)
        with ding('stena', frei=True):
            kiste('kp_ziegel', x1, 1.1, z1, x2, 5.2, z2, r=0)
            kiste('kp_weiss', x1 - 0.12, 5.2, z1 - 0.12, x2 + 0.12, 5.55, z2 + 0.12, r=0.05)
    # Schilderhaus auf der Mauerecke
    for x, z in ((1.0, -34.5), (39.0, -34.5)):
        with ding('budka', frei=True):
            zylinder('kp_weiss', 0.8, 1.7, x, 5.5, z, 8, fase=0.03)
            dreh('kp_dach', [(1.0, 0), (0.6, 0.5), (0.05, 1.2)], x, 7.2, z, 8, scharf=20)
            for a in (0, math.pi / 2, -math.pi / 2):
                ki.schlitz('kp_eisen', x + math.sin(a) * 0.78, 5.9, z + math.cos(a) * 0.78, 0.25, 0.8, a)


def tor():
    """Tor zur Newa: weißer Rahmen, Säulen, Giebel mit Adler; dahinter Fluss und Winterpalast (gemalt)."""
    for z1, z2 in ((-21.2, -19.996), (-16.004, -14.8)):
        with ding('vorota'):
            kiste('kp_stein', 0.6, 0, z1, 1.45, 4.6, z2, r=0.04, seg=2)
        with ding('kolonna'):
            zylinder('kp_weiss', 0.3, 4.1, 1.85, 0.3, (z1 + z2) / 2, 16)
            kiste('kp_weiss', 1.5, 0, (z1 + z2) / 2 - 0.36, 2.2, 0.3, (z1 + z2) / 2 + 0.36, r=0.03)
            kiste('kp_weiss', 1.48, 4.4, (z1 + z2) / 2 - 0.38, 2.22, 4.65, (z1 + z2) / 2 + 0.38, r=0.03)
    with ding('vorota', frei=True):
        kiste('kp_stein', 0.5, 4.6, -21.4, 2.25, 5.25, -14.6, r=0.05)
    with ding('vorota', frei=True):                                              # Giebel als eigenes Stück: sonst liegt der Quader des Gesimses vor dem Adler
        ki.platte('kp_stein', 'O', [(-20.8, 5.25), (-15.2, 5.25), (-15.2, 7.6), (-18, 8.7), (-20.8, 7.6)], 0.4, 0.0, 0.7)
    with ding('orel', frei=True):
        bild('adler', (1.12, 5.4, -16.6), (1.12, 5.4, -19.4), (1.12, 7.85, -19.4), (1.12, 7.85, -16.6))
    for z in (-19.95, -16.45):                                                   # offene Torflügel
        with ding('dver', frei=True):
            kiste('kp_holz', -1.4, 0.05, z, 0.55, 4.2, z + 0.4, r=0.03)
            for y in (0.7, 2.1, 3.5):
                kiste('kp_eisen', -1.3, y, z - 0.02, 0.45, y + 0.12, z + 0.42, r=0.005)
    # Aussicht: Newa und Winterpalast
    bild('newa', (-7.0, -0.2, -7.5), (-7.0, -0.2, -28.5), (-7.0, 6.45, -28.5), (-7.0, 6.45, -7.5))
    zone('reka', -7.1, -0.2, -28.5, -6.95, 2.55, -7.5)
    zone('dvorets', -7.1, 2.55, -24.5, -6.95, 4.4, -11.5)
    zone('nebo', -7.1, 4.4, -28.5, -6.95, 6.6, -7.5); zone('nebo', -7.1, 2.55, -28.5, -6.95, 4.4, -24.5); zone('nebo', -7.1, 2.55, -11.5, -6.95, 4.4, -7.5)


def kathedrale():
    g, we = 'kp_gelb', 'kp_weiss'
    # Kirchenschiff
    with ding('sobor'):
        kiste(g, 10, 0, -33, 27, 8.6, -28, r=0.05)
        kiste(we, 9.85, 8.6, -33.15, 27.15, 9.1, -27.85, r=0.05)
        for x in (10.26, 12.9, 24.4, 26.74):
            kiste(we, x - 0.25, 0, -28.08, x + 0.25, 8.6, -27.88, r=0.03)
    with ding('krysha', frei=True):
        ki.platte('kp_dach', 'S', [(9.9, 9.1), (27.1, 9.1), (25.6, 11.3), (11.4, 11.3)], -28, -4.9, 0.0)
    fenster_reihe('S', (11.55, 14.1), 1.6, 1.25, 2.7, -28)
    fenster_reihe('S', (11.55, 14.1, 23.4, 25.6), 5.6, 1.1, 1.8, -28)
    # Kuppel hinten über dem Altar
    with ding('kupol', frei=True):
        zylinder(we, 1.7, 2.6, 24.2, 10.9, -30.6, 16)
        dreh('kp_dach', [(1.85, 0), (1.6, 0.7), (1.05, 1.3), (0.35, 1.65), (0.3, 2.1)], 24.2, 13.5, -30.6, 16, scharf=50)
        dreh('kp_gold', [(0.3, 0), (0.42, 0.35), (0.3, 0.7), (0.05, 1.0)], 24.2, 15.6, -30.6, 12, scharf=60)
    with ding('krest', frei=True):
        ki.kreuz('kp_gold', 24.2, 16.5, -30.6, 1.3)
    # Glockenturm
    with ding('kolokolnya'):
        kiste(g, 15.5, 0, -28.4, 21.5, 10.2, -24.6, r=0.05)
        for x in (15.8, 17.1, 19.9, 21.2):
            kiste(we, x - 0.2, 0, -24.68, x + 0.2, 10.2, -24.5, r=0.03)
        kiste(we, 15.3, 10.2, -28.6, 21.7, 10.8, -24.35, r=0.06)
    with ding('kolokolnya', frei=True):
        kiste(g, 16.3, 10.8, -27.9, 20.7, 15.2, -25.1, r=0.05)
    with ding('kolokolnya', frei=True):                                          # Gesims, Pfeiler, Voluten getrennt: kein Quader vor der Uhr
        kiste(we, 16.1, 15.2, -28.1, 20.9, 15.7, -24.9, r=0.05)
    with ding('kolokolnya', frei=True):
        for x in (16.55, 20.45):
            with ding('kolokolnya', frei=True):                                  # je Pfeiler ein Quader
                kiste(we, x - 0.17, 10.8, -25.18, x + 0.17, 15.2, -25.0, r=0.02)
    with ding('kolokolnya', frei=True):
        for s in (-1, 1):                                                        # Voluten an den Seiten
            ki.platte(we, 'S', [(18.5 + s * 2.2, 10.8), (18.5 + s * 3.0, 10.8), (18.5 + s * 2.9, 11.5), (18.5 + s * 2.5, 12.1), (18.5 + s * 2.2, 13.6)], -25.4, 0.0, 0.3)
    with ding('kolokolnya', frei=True):                                          # Achteck als eigenes Stück: sonst liegt sein Quader vor der Uhr
        zylinder(g, 1.55, 2.9, 18.5, 15.7, -26.5, 8, fase=0.03)
        zylinder(we, 1.75, 0.35, 18.5, 18.6, -26.5, 8, fase=0.05)
    with ding('kolokola', frei=True):                                            # Glockenöffnungen
        for x in (17.45, 19.55):
            ki.platte('kp_eisen', 'S', [(x - 0.5, 13.2), *ki.bogenlinie(x, 14.2, 0.5, 8), (x + 0.5, 13.2)], -25.1, 0.0, 0.03)
            dreh('kp_gold', [(0.3, 0), (0.24, 0.08), (0.17, 0.35), (0.06, 0.48)], x, 13.35, -24.97, 10, scharf=50)
    with ding('chasy', frei=True):
        bild('uhr', (17.6, 11.1, -25.06), (19.4, 11.1, -25.06), (19.4, 12.9, -25.06), (17.6, 12.9, -25.06))
    with ding('kupol', frei=True):
        dreh('kp_gold', [(1.6, 0), (1.45, 0.6), (1.0, 1.3), (0.55, 1.75), (0.42, 2.3)], 18.5, 18.95, -26.5, 8, scharf=20)
        zylinder(g, 0.45, 1.2, 18.5, 21.2, -26.5, 8)
        dreh('kp_gold', [(0.55, 0), (0.42, 0.5), (0.3, 0.8)], 18.5, 22.4, -26.5, 8, scharf=30)
    with ding('shpil', frei=True):
        dreh('kp_gold', [(0.3, 0), (0.16, 3.2), (0.07, 7.0), (0.035, 8.6)], 18.5, 23.2, -26.5, 10, scharf=30)
    with ding('angel', frei=True):                                               # der Engel mit dem Kreuz als Wetterfahne
        x, y, z = 18.5, 32.0, -26.5
        kugel('kp_gold', 0.22, x, y, z)
        schlauch('kp_gold', [(x - 0.55, y + 0.35, z, 0.06), (x - 0.1, y + 0.55, z, 0.22), (x + 0.2, y + 0.95, z, 0.2), (x + 0.28, y + 1.25, z, 0.11)], seg=10)
        kugel('kp_gold', 0.17, x + 0.32, y + 1.45, z)
        for dz in (-0.04, 0.12):
            ki.platte('kp_gold', 'S', [(x + 0.05, y + 0.95), (x - 0.95, y + 1.75), (x - 0.75, y + 1.15), (x - 0.35, y + 0.75)], z + dz, -0.02, 0.02)
        rohr('kp_gold', [(x + 0.55, y + 0.5, z), (x + 0.55, y + 2.2, z)], 0.05, seg=6)
        rohr('kp_gold', [(x + 0.22, y + 1.75, z), (x + 0.9, y + 1.75, z)], 0.05, seg=6)
        rohr('kp_gold', [(x + 0.25, y + 1.05, z), (x + 0.55, y + 1.3, z)], 0.05, seg=6)
    # Eingang unten im Turm
    with ding('dver', frei=True):
        ki.portal('S', 18.5, 2.0, 3.4, -24.6, stufen=2, mat=we, tuer='kp_holz')
    for i in range(2):
        with ding('stupeni', frei=True):
            kiste('kp_granit', 16.7 - i * 0.25, 0, -24.5 + i * 0.6, 20.3 + i * 0.25, 0.14 - i * 0.07, -23.9 + i * 0.35, r=0.02)
    fenster_reihe('S', (18.5,), 5.0, 1.5, 3.2, -24.6)


def gruft():
    """Offene Grabnische rechts am Kirchenschiff: zwei Sarkophage aus weißem Marmor mit goldenem Kreuz."""
    x1, x2, z1, z2 = 22.2, 27.0, -28.0, -25.0
    for a, b in ((x1, x1 + 0.3), (x2 - 0.3, x2)):
        with ding('stena'):
            kiste('kp_gelb', a, 0, z1, b, 3.4, z2, r=0.03)
    with ding('krysha', frei=True):
        kiste('kp_weiss', x1 - 0.15, 3.4, z1, x2 + 0.15, 3.75, z2 + 0.15, r=0.06)
        ki.platte('kp_dach', 'S', [(x1, 3.75), (x2, 3.75), ((x1 + x2) / 2, 4.7)], z2, -3.0, 0.0)
    with ding('stena', frei=True):
        kiste('kp_stein', x1 + 0.3, 0, z1 + 0.02, x2 - 0.3, 3.4, z1 + 0.22, r=0)
    with ding('stena'):                                                         # Nikolaus II. liegt in einem eigenen Nebenraum (Katharinen-Kapelle)
        kiste('kp_gelb', 24.45, 0, z1 + 0.22, 24.75, 3.4, z2 - 0.004, r=0.02)
    with ding('tablichka', frei=True):
        bild('pridel', (24.95, 2.35, z1 + 0.235), (26.55, 2.35, z1 + 0.235), (26.55, 2.85, z1 + 0.235), (24.95, 2.85, z1 + 0.235))
    for x, feld in ((23.5, 'peter'), (25.72, 'nikolai')):
        with ding('grobnitsa'):
            kiste('kp_granit', x - 0.72, 0, -27.55, x + 0.72, 0.18, -25.45, r=0.02)
            kiste('kp_weiss', x - 0.6, 0.18, -27.45, x + 0.6, 0.95, -25.55, r=0.04, seg=2)
            kiste('kp_weiss', x - 0.66, 0.95, -27.5, x + 0.66, 1.12, -25.5, r=0.05, seg=2)
        with ding('krest', frei=True):
            kiste('kp_gold', x - 0.06, 1.12, -27.0, x + 0.06, 1.145, -25.9, r=0.004)
            kiste('kp_gold', x - 0.3, 1.121, -26.45, x + 0.3, 1.147, -26.33, r=0.004)
        with ding('tablichka', frei=True):
            bild(feld, (x - 0.48, 0.45, -25.53), (x + 0.48, 0.45, -25.53), (x + 0.48, 0.74, -25.53), (x - 0.48, 0.74, -25.53))


def bastion():
    """Die Naryschkin-Bastion: Granitplatte mit Brustwehr, darauf die Kanone, die um zwölf schießt."""
    with ding('bastion'):
        kiste('kp_granit', 3.4, 0, -12.4, 10.2, 0.22, -7.4, r=0.03)
    for i in range(4):                                                           # Brustwehr im Norden
        with ding('bastion'):
            kiste('kp_ziegel', 3.4 + i * 1.75, 0.22, -12.4, 4.6 + i * 1.75, 1.0, -11.85, r=0.02)
            kiste('kp_weiss', 3.35 + i * 1.75, 1.0, -12.45, 4.65 + i * 1.75, 1.12, -11.8, r=0.02)
    x, z, y = 6.7, -9.7, 0.22
    with ding('pushka'):                                                          # Rohr zeigt nach Westen zur Newa
        schlauch('kp_eisen', [(x + 1.15, y + 0.82, z, 0.1), (x + 1.02, y + 0.83, z, 0.27), (x + 0.3, y + 0.88, z, 0.25), (x - 0.8, y + 0.98, z, 0.19), (x - 1.45, y + 1.04, z, 0.165), (x - 1.52, y + 1.045, z, 0.21), (x - 1.64, y + 1.055, z, 0.2)], seg=16)
        kugel('kp_eisen', 0.11, x + 1.25, y + 0.82, z)
        kiste('kp_holz', x - 0.35, y + 0.4, z - 0.3, x + 0.9, y + 0.68, z + 0.3, r=0.04)
        rohr('kp_holz', [(x + 0.55, y + 0.5, z), (x + 1.7, y + 0.1, z)], 0.11, seg=8)
    for dz in (-0.46, 0.46):
        with ding('koleso', frei=True):
            cx, cy, cz, r = x + 0.05, y + 0.52, z + dz, 0.5
            rohr('kp_holz', [(cx + r * math.cos(a * math.pi / 12), cy + r * math.sin(a * math.pi / 12), cz) for a in range(25)], 0.055, seg=8)
            for k in range(6):
                a = k * math.pi / 3
                rohr('kp_holz', [(cx, cy, cz), (cx + (r - 0.04) * math.cos(a), cy + (r - 0.04) * math.sin(a), cz)], 0.03, seg=6)
            rohr('kp_eisen', [(cx, cy, cz - 0.09), (cx, cy, cz + 0.09)], 0.09, seg=10)
    haubitze(7.0, y, -11.0)
    with ding('yadro'):
        for i, j, k in [(i, j, 0) for i in range(3) for j in range(3)] + [(i + 0.5, j + 0.5, 1) for i in range(2) for j in range(2)] + [(1, 1, 2)]:
            kugel('kp_eisen', 0.13, 8.55 + i * 0.26, y + 0.13 + k * 0.19, -8.6 + j * 0.26, seg=10, ringe=6)
    with ding('flag'):
        zylinder('kp_eisen', 0.055, 5.0, 3.9, y, -8.0, 8)
        kugel('kp_gold', 0.09, 3.9, y + 5.05, -8.0)
    with ding('flag', frei=True):
        for i, m in enumerate(('kp_weiss', 'kp_dach', 'kp_rot')):
            kiste(m if i != 1 else 'kp_glas', 3.96, y + 4.6 - i * 0.3, -8.02, 5.5, y + 4.9 - i * 0.3, -7.98, r=0)
    with ding('tablichka'):
        for dx in (-0.62, 0.62):
            zylinder('kp_eisen', 0.04, 1.35, 10.6 + dx, 0, -11.2, 8)
        kiste('kp_eisen', 9.9, 0.72, -11.24, 11.3, 1.62, -11.2, r=0.01)
        bild('mittag', (9.94, 0.75, -11.19), (11.26, 0.75, -11.19), (11.26, 1.59, -11.19), (9.94, 1.59, -11.19))


def haubitze(x, y, z):
    """Die Signalhaubitze (Bauart D-30) für den Mittagsschuss: grünes Rohr nach Westen, Schild, Gummiräder, Spreizholme."""
    with ding('gaubitsa', frei=True):
        rohr('kp_gruen', [(x + 0.55, y + 0.8, z), (x - 2.1, y + 1.0, z)], 0.085, seg=12)
        rohr('kp_gruen', [(x - 2.1, y + 1.0, z), (x - 2.42, y + 1.024, z)], 0.125, seg=12)
        rohr('kp_gruen', [(x + 0.4, y + 0.95, z), (x - 0.7, y + 1.03, z)], 0.07, seg=8)
        kiste('kp_gruen', x + 0.15, y + 0.6, z - 0.2, x + 0.85, y + 0.93, z + 0.2, r=0.04)
        kiste('kp_gruen', x - 0.08, y + 0.45, z - 0.56, x, y + 1.3, z - 0.11, r=0.008)
        kiste('kp_gruen', x - 0.08, y + 0.45, z + 0.11, x, y + 1.3, z + 0.56, r=0.008)
        for s in (-1, 1):
            rohr('kp_gruen', [(x + 0.4, y + 0.55, z + s * 0.15), (x + 1.9, y + 0.09, z + s * 0.62)], 0.07, seg=8)
        for s in (-1, 1):
            cz = z + s * 0.62
            rohr('kp_eisen', [(x + 0.2 + 0.33 * math.cos(a * math.pi / 10), y + 0.42 + 0.33 * math.sin(a * math.pi / 10), cz) for a in range(21)], 0.09, seg=8)
            rohr('kp_gruen', [(x + 0.2, y + 0.42, cz - 0.07), (x + 0.2, y + 0.42, cz + 0.07)], 0.25, seg=14)


def zelle():
    """Offene Zelle der Trubezkoi-Bastion: nach Westen offen, innen Bett, Tisch, Hocker, Waschbecken, Eimer und das vergitterte Fenster hoch oben."""
    x1, x2, z1, z2, h = 31.0, 36.5, -18.0, -12.5, 3.2
    with ding('pol', frei=True):
        flaeche('kp_decke', x1, z1, x2, z2, 0.012)
    with ding('stena'):
        kiste('kp_ziegel', x1, 0, z1 - 0.3, x2 + 0.3, h - 0.005, z1, r=0.01)
    with ding('stena'):
        kiste('kp_ziegel', x1, 0, z2, x2 + 0.3, h - 0.005, z2 + 0.3, r=0.01)
    with ding('stena'):
        kiste('kp_ziegel', x2, 0, z1, x2 + 0.3, h - 0.005, z2, r=0.01)
    for z, s in ((z1, 1), (z2, -1)):                                             # Putz innen
        with ding('stena', frei=True):
            kiste('kp_putz', x1 + 0.02, 0.012, z, x2 - 0.028, h - 0.02, z + s * 0.025, r=0)
    with ding('stena', frei=True):
        kiste('kp_putz', x2 - 0.025, 0.012, z1, x2, h - 0.02, z2, r=0)
    for z in (z1 - 0.304, z2 - 0.046):                                              # Türpfosten vorn
        with ding('kamera'):
            kiste('kp_granit', x1 - 0.12, 0, z, x1 + 0.12, h, z + 0.35, r=0.02)
    with ding('kamera', frei=True):
        kiste('kp_granit', x1 - 0.14, h, z1 - 0.34, x2 + 0.34, h + 0.35, z2 + 0.34, r=0.04)
        bild('nummer', (x1 - 0.145, 2.55, -15.7), (x1 - 0.145, 2.55, -14.8), (x1 - 0.145, 3.2, -14.8), (x1 - 0.145, 3.2, -15.7))
    with ding('potolok', frei=True):
        flaeche('kp_putz', x1, z1, x2, z2, h - 0.005, unten=True)
    with ding('dver', frei=True):                                                # die schwere Zellentür steht offen
        kiste('kp_holz', x1 - 1.15, 0.05, z1 - 0.1, x1 - 0.12, 2.45, z1 + 0.02, r=0.02)
        for y in (0.4, 1.9):
            kiste('kp_eisen', x1 - 1.1, y, z1 - 0.115, x1 - 0.16, y + 0.1, z1 + 0.035, r=0.004)
    with ding('zamok', frei=True):
        kiste('kp_eisen', x1 - 1.05, 1.05, z1 + 0.02, x1 - 0.85, 1.32, z1 + 0.09, r=0.01)
        rohr('kp_eisen', [(x1 - 1.0, 1.32, z1 + 0.055), (x1 - 1.0, 1.42, z1 + 0.055), (x1 - 0.9, 1.42, z1 + 0.055), (x1 - 0.9, 1.32, z1 + 0.055)], 0.018, seg=6)
    # Bett an der Nordwand
    with ding('koyka'):
        kiste('kp_eisen', 33.2, 0.36, -17.95, 35.7, 0.42, -17.0, r=0.01)
        for x in (33.25, 35.6):
            for z in (-17.9, -17.08):
                zylinder('kp_eisen', 0.025, 0.4, x, 0, z, 8)
        for x in (33.22, 35.68):
            rohr('kp_eisen', [(x, 0.4, -17.92), (x, 0.82, -17.92), (x, 0.82, -17.04), (x, 0.4, -17.04)], 0.022, seg=8)
        w.polster('kp_weiss', 33.26, 0.42, -17.92, 35.64, 0.53, -17.04, r=0.04, fein=2)
    with ding('odeyalo', frei=True):
        w.polster('kp_decke', 33.28, 0.5, -17.9, 34.85, 0.6, -16.98, r=0.035, fein=2)
    with ding('podushka', frei=True):
        w.polster('kp_stein', 35.1, 0.52, -17.8, 35.58, 0.67, -17.16, r=0.06, fein=2)
    # Tisch, Hocker, Buch, Becher
    with ding('stol'):
        kiste('kp_holz', 35.55, 0.74, -15.9, 36.45, 0.79, -14.6, r=0.01)
        for z in (-15.8, -14.75):
            rohr('kp_eisen', [(36.45, 0.3, z), (35.75, 0.74, z)], 0.02, seg=6)
    with ding('taburetka'):
        zylinder('kp_holz', 0.22, 0.05, 35.0, 0.45, -15.2, 14)
        for a in range(4):
            rohr('kp_holz', [(35.0 + 0.19 * math.cos(a * 1.571 + 0.78), 0, -15.2 + 0.19 * math.sin(a * 1.571 + 0.78)), (35.0 + 0.11 * math.cos(a * 1.571 + 0.78), 0.45, -15.2 + 0.11 * math.sin(a * 1.571 + 0.78))], 0.022, seg=6)
    with ding('kniga', frei=True):
        kiste('kp_rot', 35.75, 0.79, -15.65, 36.1, 0.86, -15.2, r=0.008)
        kiste('kp_weiss', 35.76, 0.8, -15.66, 36.09, 0.85, -15.19, r=0)
    with ding('kruzhka', frei=True):
        dreh('kp_weiss', [(0.07, 0), (0.085, 0.17), (0.075, 0.17), (0.062, 0.02), (0, 0.02)], 35.9, 0.79, -14.85, 14)
        rohr('kp_weiss', [(35.82, 0.93, -14.85), (35.76, 0.9, -14.85), (35.76, 0.84, -14.85), (35.83, 0.82, -14.85)], 0.012, seg=6)
    with ding('okno', frei=True):
        kiste('kp_glas', 36.44, 2.05, -16.45, 36.47, 2.75, -15.55, r=0)
        for z in (-16.55, -15.55):
            kiste('kp_granit', 36.41, 2.045, z, 36.475, 2.755, z + 0.1, r=0.008)
        for y in (1.94, 2.75):
            kiste('kp_granit', 36.38, y, -16.55, 36.48, y + 0.11, -15.45, r=0.01)
    with ding('reshotka', frei=True):
        for i in range(5):
            rohr('kp_eisen', [(36.36, 2.03, -16.37 + i * 0.19), (36.36, 2.77, -16.37 + i * 0.19)], 0.016, seg=6)
        rohr('kp_eisen', [(36.36, 2.4, -16.47), (36.36, 2.4, -15.53)], 0.016, seg=6)
    # Waschbecken und Eimer an der Südwand
    with ding('umyvalnik', frei=True):
        dreh('kp_stein', [(0.08, 0), (0.24, 0.1), (0.26, 0.17), (0.22, 0.17), (0.19, 0.11), (0, 0.08)], 34.0, 0.78, -12.82, 16)
        rohr('kp_eisen', [(34.0, 1.3, -12.52), (34.0, 1.3, -12.75), (34.0, 1.18, -12.75)], 0.022, seg=8)
        rohr('kp_eisen', [(34.0, 0.0, -12.6), (34.0, 0.8, -12.75)], 0.03, seg=6)
    with ding('vedro', frei=True):
        dreh('kp_eisen', [(0.14, 0), (0.18, 0.34), (0.165, 0.34), (0.13, 0.03), (0, 0.03)], 33.2, 0.012, -12.85, 14)
        rohr('kp_eisen', [(33.03, 0.34, -12.85), (33.08, 0.5, -12.85), (33.32, 0.5, -12.85), (33.37, 0.34, -12.85)], 0.008, seg=5)
    with ding('lampa', frei=True):
        zylinder('kp_eisen', 0.03, 0.12, 33.0, 2.42, -17.9, 8)
        kugel('h_schirm', 0.11, 33.0, 2.38, -17.83)
    with ding('tablichka', frei=True):
        bild('regeln', (32.0, 1.25, -12.53), (31.45, 1.25, -12.53), (31.45, 2.0, -12.53), (32.0, 2.0, -12.53))


def gefaengnis():
    """Südlich der Zelle geht der Gefängnisbau weiter: vergitterte Fenster und eine verschlossene Tür."""
    with ding('bastion'):
        kiste('kp_ziegel', 31.0, 0, -12.2, 36.8, 3.2, -6.8, r=0.02)
    with ding('krysha', frei=True):
        kiste('kp_granit', 30.85, 3.2, -12.2, 36.95, 3.55, -6.65, r=0.05)
    for z in (-11.3, -9.9):
        with ding('okno', frei=True):
            kiste('kp_weiss', 30.93, 1.62, z - 0.45, 31.02, 2.55, z + 0.45, r=0.015)
            kiste('kp_glas', 30.9, 1.72, z - 0.35, 30.94, 2.45, z + 0.35, r=0)
        with ding('reshotka', frei=True):
            for i in range(4):
                rohr('kp_eisen', [(30.86, 1.7, z - 0.27 + i * 0.18), (30.86, 2.47, z - 0.27 + i * 0.18)], 0.018, seg=6)
            rohr('kp_eisen', [(30.86, 2.08, z - 0.37), (30.86, 2.08, z + 0.37)], 0.018, seg=6)
    with ding('dver', frei=True):
        kiste('kp_holz', 30.92, 0, -8.5, 31.02, 2.35, -7.4, r=0.02)
        for y in (0.45, 1.75):
            kiste('kp_eisen', 30.89, y, -8.45, 30.93, y + 0.1, -7.45, r=0.004)
    with ding('tablichka', frei=True):
        bild('bastion', (30.91, 2.65, -10.95), (30.91, 2.65, -7.75), (30.91, 3.42, -7.75), (30.91, 2.65 + 0.77, -10.95))


def baum(x, z, h):
    with ding('derevo'):
        dreh('kp_holz', [(0.24, 0), (0.17, h * 0.3), (0.13, h * 0.55)], x, 0, z, 10)
    with ding('derevo', frei=True):
        for dx, dy, dz, r in ((0, 0.7, 0, 0.27), (-0.18, 0.58, 0.08, 0.2), (0.19, 0.6, -0.08, 0.2), (0.02, 0.86, 0.02, 0.18)):
            kugel('kp_laub', h * r, x + dx * h, h * dy, z + dz * h, sy=0.82, seg=12, ringe=8)


def gruen():
    for x1, z1, x2, z2 in ((2.0, -33.5, 8.8, -23.0), (28.6, -33.5, 37.5, -22.5)):
        with ding('trava', frei=True):
            kiste('kp_gras', x1, 0.0, z1, x2, 0.035, z2, r=0.01)
    for x, z, h in ((4.0, -25.5, 4.6), (6.6, -30.5, 5.4), (31.0, -25.0, 4.8), (35.0, -30.0, 5.6)):
        baum(x, z, h)
    for x, z in ((12.0, -21.0), (25.4, -18.6)):
        with ding('fonar'):
            dreh('kp_eisen', [(0.2, 0), (0.18, 0.25), (0.07, 0.5), (0.05, 2.9), (0.11, 3.0)], x, 0, z, 10)
        with ding('fonar', frei=True):
            zylinder('h_schirm', 0.16, 0.36, x, 3.0, z, 8)
            dreh('kp_eisen', [(0.22, 0), (0.03, 0.2)], x, 3.36, z, 8)
    for x, z in ((8.5, -23.9), (29.6, -21.6)):
        with ding('skameyka'):
            kiste('kp_holz', x - 0.9, 0.42, z - 0.25, x + 0.9, 0.49, z + 0.25, r=0.012)
            kiste('kp_holz', x - 0.9, 0.6, z - 0.29, x + 0.9, 0.95, z - 0.23, r=0.012)
            for dx in (-0.8, 0.72):
                kiste('kp_eisen', x + dx, 0, z - 0.24, x + dx + 0.08, 0.62, z + 0.22, r=0.01)
    with ding('tablichka'):
        for dx in (-0.85, 0.85):
            zylinder('kp_eisen', 0.05, 1.0, 24.6 + dx, 0, -12.6, 8)
        kiste('kp_eisen', 23.55, 0.7, -12.66, 25.65, 1.94, -12.6, r=0.015)
        bild('haupt', (23.6, 0.74, -12.59), (25.6, 0.74, -12.59), (25.6, 1.89, -12.59), (23.6, 1.89, -12.59))
