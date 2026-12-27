"""Psychologische Fakultät, Galerie mit Bibliothek (Modul psikhfak), 8,0 × 6,0 m: Porträtwand im Norden, Bücherregale und Zettelkasten im Westen,
Fenster im Osten, Tür, Zeitleiste, Karte und Anschlagbrett im Süden, in der Mitte der Lesetisch."""
import math

import eng
import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, buecher, ding, dreh, dreh_bild, kiste, kugel, material, regal, rohr, schlauch, stuhl, teppich, topfpflanze, zylinder

AUGEN = [(0.4, -5.4, 7.6, -0.3)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)

OBEN = ['p_sechenov', 'p_pavlov', 'p_bekhterev', 'p_vygotsky', 'p_luria', 'p_leontyev', 'p_rubinshteyn', 'p_zeygarnik']
UNTEN = ['p_galperin', 'p_elkonin', 'p_bernshteyn', 'p_anokhin', 'p_ukhtomsky', 'p_shpilreyn', 'p_chelpanov']


def bau():
    stoffe.alles(); kit.tafel('psikhfak')
    material('pf_wand', '#8fa08a', 'korn', 0.6, glanz=0.05, rau=0.9, laengs=False)
    material('pf_glas', '#cfe2e6', glanz=1.0, rau=0.04, doppel=True)
    material('pf_samt', '#7a2f3c', 'gewebe', 0.05)
    r = Raum(8.0, 6.0, 3.2, waende='pf_wand', fenster=[('O', -4.7, -3.4, 0.9, 2.65), ('O', -2.3, -1.0, 0.9, 2.65)], tueren=[('S', 3.5, 4.6, 2.4)],
             sockel=1.0, sockel_mat='h_holz_dunkel', leiste='h_holz_dunkel', tuer='h_holz_dunkel', aussicht='strasse')
    for a1, a2 in ((-4.7, -3.4), (-2.3, -1.0)):
        r.heizung('O', a1 + 0.1, a2 - 0.1, y=0.62)
    r.vorhaenge('O', -4.7, -3.4, 'h_vorhang', y2=2.85, breit=0.3)
    r.vorhaenge('O', -2.3, -1.0, 'h_vorhang', y2=2.85, breit=0.3)
    portraets(r)
    regale()
    katalog()
    suedwand(r)
    lesetisch()
    vitrine()
    schreibtisch()
    ecke()
    teppich('teppich', 1.9, -4.3, 5.7, -1.3)
    kit.deckenlampe(3.7, -2.75, 3.2, r=0.3, wort='lyustra', art='kugel', watt=36)
    kit.deckenlampe(3.7, -4.8, 3.2, r=0.2, wort='lyustra', art='flach', watt=14)
    aufhellung(r, 24)


def portraets(r):
    for i, wort in enumerate(OBEN):
        r.bild(wort, 'N', 0.7 + i * 0.945, 2.42, 0.56, 0.73, wort=wort, rahmen='messing', rand=0.045)
    for i, wort in enumerate(UNTEN):
        r.bild(wort, 'N', 1.17 + i * 0.945, 1.52, 0.56, 0.73, wort=wort, rahmen='h_holz_dunkel', rand=0.045)
    with ding('skameyka', von=(3.4, -4.5)):
        kiste('h_holz_dunkel', 2.4, 0.38, -5.7, 4.9, 0.43, -5.3, r=0.01)
        kiste('pf_samt', 2.45, 0.428, -5.68, 4.85, 0.48, -5.32, r=0.02, seg=2)
        for x in (2.5, 3.65, 4.74):
            for z in (-5.66, -5.38):
                kiste('h_holz_dunkel', x, 0, z, x + 0.06, 0.4, z + 0.04, r=0.008)


def regale():
    for nr, (z1, z2) in enumerate(((-5.55, -4.15), (-3.95, -2.55))):
        hoehen = regal('h_holz_dunkel', 0.02, 0.04, z1, 0.34, 2.35, z2, boeden=5, wort='polka', offen='+x', von=(1.3, (z1 + z2) / 2))
        for k, y in enumerate(hoehen[:-1]):
            if nr == 1 and k == 1:                                                  # ein Fach: alte Zeitschriften, liegend gestapelt
                with ding('zhurnaly', von=(1.3, -3.2), frei=True):
                    for j in range(3):
                        for n in range(6 - j):
                            z = z1 + 0.12 + j * 0.42
                            kiste(('h_buch_ocker', 'h_karton', 'h_papier', 'h_buch_blau')[(n + j) % 4], 0.06, y + n * 0.032, z, 0.3, y + n * 0.032 + 0.028, z + 0.32, r=0.003)
                continue
            buecher(z1 + 0.05, z2 - 0.05, y, 0.05, tief=0.24, hoch=0.36, achse='z', saat=nr * 7 + k + 3, wort='knigi', luecke=0.08 if k else 0.0, von=(1.3, (z1 + z2) / 2))
    with ding('lestnitsa', von=(1.5, -4.05), frei=True):                            # Bibliotheksleiter, lehnt an den Regalen
        for z in (-4.3, -3.82):
            rohr('h_eiche', [(0.86, 0.02, z), (0.37, 2.45, z)], 0.026, seg=8)
        for i in range(7):
            t = (i + 0.8) / 8
            rohr('h_eiche', [(0.86 - 0.49 * t, 0.02 + 2.43 * t, -4.3), (0.86 - 0.49 * t, 0.02 + 2.43 * t, -3.82)], 0.018, seg=6)


def katalog():
    with ding('katalog', von=(1.5, -1.5)):
        kiste('h_eiche', 0.03, 0.12, -2.0, 0.55, 1.22, -0.9, r=0.012)
        for x, z in ((0.07, -1.95), (0.45, -1.95), (0.07, -1.0), (0.45, -1.0)):
            kiste('h_holz_dunkel', x, 0, z, x + 0.06, 0.13, z + 0.05, r=0.006)
        for i in range(5):
            for j in range(4):
                z = -1.97 + j * 0.265; y = 0.19 + i * 0.2
                kiste('h_holz', 0.54, y, z, 0.568, y + 0.175, z + 0.245, r=0.006)
                kiste('h_papier', 0.567, y + 0.095, z + 0.07, 0.571, y + 0.14, z + 0.175, r=0)
                kiste('messing', 0.567, y + 0.04, z + 0.095, 0.59, y + 0.065, z + 0.15, r=0.008)
    with ding('tsvetok', frei=True):
        topfpflanze_frei(0.3, 1.22, -1.45, 0.42)


def topfpflanze_frei(x, y, z, hoch):
    dreh('h_ton', [(0.06, 0), (0.09, 0.13), (0.1, 0.13), (0.1, 0.155), (0.085, 0.155), (0.08, 0.14), (0, 0.14)], x, y, z, 14)
    for i in range(18):
        kit.blatt(x, y + 0.13, z, i * 137.5, hoch * (0.55 + 0.15 * (i % 3)), 0.07, hebung=0.8 + 0.4 * (i % 3), bogen=0.85)


def suedwand(r):
    with ding('lenta', von=(1.8, -1.6), frei=True):
        kiste('h_holz_dunkel', 0.33, 1.14, -0.035, 3.07, 1.71, 0.0, r=0.008)
        bild('lenta', (3.04, 1.17, -0.037), (0.36, 1.17, -0.037), (0.36, 1.68, -0.037), (3.04, 1.68, -0.037))
    with ding('karta', von=(5.9, -1.6), frei=True):
        kiste('h_holz', 5.05, 1.14, -0.03, 6.75, 2.32, 0.0, r=0.008)
        bild('karta', (6.72, 1.17, -0.032), (5.08, 1.17, -0.032), (5.08, 2.29, -0.032), (6.72, 2.29, -0.032))
    with ding('doska_obyavleniy', von=(7.0, -1.5), frei=True):
        kiste('h_holz', 6.88, 1.08, -0.03, 7.86, 1.9, 0.0, r=0.008)
        bild('doska', (7.83, 1.11, -0.032), (6.91, 1.11, -0.032), (6.91, 1.87, -0.032), (7.83, 1.87, -0.032))
    with ding('chasy', frei=True):
        zylinder_wand(4.05, 2.82)
    r.schalter('S', 4.85)


def zylinder_wand(x, y):
    seg = 32
    pkt = [(x + 0.19 * math.cos(2 * math.pi * i / seg), y + 0.19 * math.sin(2 * math.pi * i / seg), -0.03) for i in range(seg + 1)]
    rohr('h_holz_dunkel', pkt, 0.03, seg=8)
    bild('zifferblatt', (x + 0.165, y - 0.165, -0.025), (x - 0.165, y - 0.165, -0.025), (x - 0.165, y + 0.165, -0.025), (x + 0.165, y + 0.165, -0.025))


def lesetisch():
    y = 0.77
    with ding('stol', von=(3.7, -1.2), frei=True):
        kiste('h_holz', 2.7, y - 0.045, -3.3, 4.8, y, -2.3, r=0.012, seg=2)
    with ding('stol', von=(3.7, -1.2)):
        for x in (2.8, 4.62):
            for z in (-3.22, -2.45):
                kiste('h_holz', x, 0, z, x + 0.08, y - 0.04, z + 0.07, r=0.01)
    for x, z, ry in ((3.2, -3.6, 0), (4.25, -3.6, 0), (3.2, -2.0, 180), (4.3, -1.95, 160)):
        stuhl('h_holz_dunkel', x, z, ry, sitz='pf_samt', wort='stul', von=(x, z + (-0.8 if z < -3 else 0.8)))
    with ding('lampa', frei=True):                                                  # grüne Bibliothekslampe
        zylinder('messing', 0.09, 0.02, 3.72, y, -2.92, 18)
        rohr('messing', [(3.72, y + 0.01, -2.92), (3.72, y + 0.3, -2.92)], 0.012, seg=8)
        schlauch('h_gruen', [(3.55, y + 0.33, -2.9, 0.03), (3.6, y + 0.34, -2.9, 0.065), (3.84, y + 0.34, -2.9, 0.065), (3.89, y + 0.33, -2.9, 0.03)], seg=14, flach=0.75)
        kiste('h_schirm', 3.6, y + 0.29, -2.945, 3.84, y + 0.298, -2.855, r=0)
    kit.flaechenlicht(3.72, y + 0.27, -2.9, 0.22, 0.09, (0, -1, 0), 6, (1.0, 0.82, 0.55))
    with ding('knizhka', frei=True):                                                # Lurijas kleines Buch
        kiste('h_gruen', 2.93, y, -2.72, 3.17, y + 0.035, -2.4, r=0.004)
        kiste('h_papier', 2.935, y + 0.006, -2.718, 3.172, y + 0.029, -2.406, r=0)
        bild('knizhka', (2.93, y + 0.037, -2.4), (3.17, y + 0.037, -2.4), (3.17, y + 0.037, -2.72), (2.93, y + 0.037, -2.72))
    with ding('tetrad', frei=True):
        for x1, x2 in ((3.98, 4.14), (4.141, 4.3)):
            kiste('h_papier', x1, y, -2.66, x2, y + 0.014, -2.42, r=0.002)
            for i in range(7):
                kiste('h_buch_blau', x1 + 0.02, y + 0.0145, -2.63 + i * 0.028, x2 - 0.02, y + 0.0155, -2.626 + i * 0.028, r=0)
        rohr('h_buch_rot', [(4.33, y + 0.008, -2.64), (4.38, y + 0.008, -2.45)], 0.008, seg=6)
    with ding('ochki', frei=True):
        for dx in (-0.045, 0.045):
            rohr('dunkel', [(4.55 + dx + 0.034 * math.cos(i * math.pi / 6), y + 0.008, -2.75 + 0.028 * math.sin(i * math.pi / 6)) for i in range(13)], 0.005, seg=5)
        rohr('dunkel', [(4.539, y + 0.012, -2.75), (4.561, y + 0.012, -2.75)], 0.004, seg=5)
        for dx, s in ((-0.079, -1), (0.079, 1)):
            rohr('dunkel', [(4.55 + dx, y + 0.008, -2.75), (4.55 + dx + s * 0.012, y + 0.008, -2.86)], 0.004, seg=5)


def vitrine():
    x1, x2, z1, z2 = 5.75, 6.95, -3.75, -3.1
    with ding('vitrina', von=(5.3, -2.3)):
        kiste('h_holz_dunkel', x1, 0.62, z1, x2, 0.84, z2, r=0.012)
        for x in (x1 + 0.03, x2 - 0.09):
            for z in (z1 + 0.03, z2 - 0.09):
                kiste('h_holz_dunkel', x, 0, z, x + 0.06, 0.63, z + 0.06, r=0.008)
        kiste('pf_samt', x1 + 0.04, 0.84, z1 + 0.04, x2 - 0.04, 0.85, z2 - 0.04, r=0)
        for x in (x1 + 0.01, x2 - 0.03):
            for z in (z1 + 0.01, z2 - 0.03):
                kiste('messing', x, 0.84, z, x + 0.02, 1.1, z + 0.02, r=0.003)
        for z in (z1 + 0.01, z2 - 0.03):
            kiste('messing', x1 + 0.03, 1.08, z, x2 - 0.03, 1.1, z + 0.02, r=0.003)
        for x in (x1 + 0.01, x2 - 0.03):
            kiste('messing', x, 1.08, z1 + 0.03, x + 0.02, 1.1, z2 - 0.03, r=0.003)
    with ding('pismo', frei=True):
        bild('pismo', (5.88, 0.855, -3.17), (6.24, 0.855, -3.17), (6.24, 0.855, -3.68), (5.88, 0.855, -3.68))
    with ding('bukvar', frei=True):
        kiste('h_rot', 6.45, 0.85, -3.62, 6.8, 0.885, -3.22, r=0.004)
        bild('bukvar', (6.45, 0.887, -3.22), (6.8, 0.887, -3.22), (6.8, 0.887, -3.62), (6.45, 0.887, -3.62))


def schreibtisch():
    y = 0.74
    with ding('stolik', von=(6.6, -4.5)):
        kiste('h_eiche', 6.55, y - 0.035, -5.85, 7.65, y, -5.25, r=0.01)
        for x in (6.6, 7.54):
            for z in (-5.8, -5.35):
                kiste('h_eiche', x, 0, z, x + 0.055, y - 0.03, z + 0.055, r=0.008)
    with ding('pechatnaya_mashinka', frei=True):
        kiste('h_petrol', 6.85, y, -5.68, 7.33, y + 0.09, -5.36, r=0.03, seg=2)
        kiste('h_petrol', 6.87, y + 0.085, -5.66, 7.31, y + 0.16, -5.52, r=0.03, seg=2)
        rohr('dunkel', [(6.82, y + 0.175, -5.62), (7.36, y + 0.175, -5.62)], 0.028, seg=10)
        kiste('h_papier', 6.95, y + 0.17, -5.635, 7.23, y + 0.38, -5.625, r=0)
        for reihe in range(3):
            for i in range(9):
                x = 6.89 + i * 0.049 + reihe * 0.008; z = -5.48 + reihe * 0.04
                zylinder('h_lack', 0.017, 0.012, x, y + 0.088 - reihe * 0.004, z, 8)
    stuhl('h_holz_dunkel', 7.1, -4.9, 180, sitz='pf_samt', wort='stul', von=(6.4, -4.4))


def ecke():
    with ding('kreslo', von=(6.0, -0.9)):
        x, z = 7.35, -0.72
        with kit.gruppe((x, 0, z), 215):
            w.polster('h_leder', x - 0.34, 0.2, z - 0.3, x + 0.34, 0.45, z + 0.32, r=0.08, fein=3)
            w.polster('h_leder', x - 0.34, 0.4, z - 0.34, x + 0.34, 1.02, z - 0.16, r=0.09, fein=3)
            for s in (-1, 1):
                w.polster('h_leder', x + s * 0.27, 0.35, z - 0.24, x + s * 0.42, 0.66, z + 0.32, r=0.06, fein=2)
            for dx in (-0.3, 0.24):
                for dz in (-0.28, 0.24):
                    kiste('h_holz_dunkel', x + dx, 0, z + dz, x + dx + 0.06, 0.21, z + dz + 0.06, r=0.01)
    with ding('globus', von=(5.6, -1.3)):
        x, z = 6.35, -0.55
        dreh('h_holz_dunkel', [(0.17, 0), (0.17, 0.03), (0.05, 0.08), (0.03, 0.4), (0.05, 0.72), (0.03, 0.76)], x, 0, z, 16)
        dreh_bild('globus', [(0.19 * math.sin(math.pi * i / 10), -0.19 * math.cos(math.pi * i / 10)) for i in range(11)], x, 0.99, z, seg=24)
        rohr('messing', [(x + 0.215 * math.sin(a), 0.99 - 0.215 * math.cos(a), z) for a in [i * math.pi / 8 for i in range(9)]], 0.008, seg=6)
    with ding('telega', von=(1.7, -1.7)):
        x1, x2, z1, z2 = 1.25, 2.05, -0.85, -0.45
        for y in (0.22, 0.62):
            kiste('h_eiche', x1, y, z1, x2, y + 0.03, z2, r=0.006)
        for x in (x1 + 0.02, x2 - 0.05):
            for z in (z1 + 0.02, z2 - 0.05):
                kiste('h_eiche', x, 0.08, z, x + 0.03, 0.82, z + 0.03, r=0.005)
                kugel('dunkel', 0.05, x + 0.015, 0.05, z + 0.015, seg=10, ringe=6)
        rohr('messing', [(x2, 0.82, z1 + 0.035), (x2 + 0.08, 0.86, z1 + 0.035), (x2 + 0.08, 0.86, z2 - 0.035), (x2, 0.82, z2 - 0.035)], 0.012, seg=8)
        farben = ('h_buch_rot', 'h_buch_blau', 'h_buch_gruen', 'h_buch_ocker')
        for y, anzahl in ((0.25, 14), (0.65, 9)):
            a = x1 + 0.07
            for i in range(anzahl):
                d = 0.035 + 0.014 * (i % 3)
                kiste(farben[(i + anzahl) % 4], a, y, z1 + 0.07, a + d - 0.002, y + 0.22 + 0.03 * (i % 2), z2 - 0.07, r=0.002)
                a += d
