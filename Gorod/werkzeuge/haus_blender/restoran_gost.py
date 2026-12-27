"""Hotel „Сне́жная сова́“, Frühstückssaal (Modul restoran_gost), 10 × 8 m, 3,2 m hoch: Büfett mit Koch an der Nordwand, Kaffeeautomat im Osten,
gedeckte Tische in der Mitte, Fenster im Westen, Eingang mit Gästeliste im Süden."""
import math

import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, gruppe, hindernis, kiste, kugel, material, rohr, schlauch, tafel, topfpflanze, zone, zylinder

AUGEN = [(0.35, -7.65, 9.65, -0.35)]
RASTER = 0.65
MITTEL = 0.62
WELT = (0.07, 0.065, 0.06)
FLAECHEN = kit.flaechen_json
H = 3.2
BY = 0.92                                                          # Höhe des Büfetts


def bau():
    stoffe.alles(); tafel('restoran_gost')
    m = material
    m('rg_wand', '#efe2c4', 'korn', 0.6, glanz=0.08, rau=0.8)
    m('rg_sockel', '#6e4830', 'holz', 0.9, glanz=0.4, rau=0.4)
    m('rg_boden', '#b58a5c', 'holz', 1.4, glanz=0.45, rau=0.32)
    m('rg_holz', '#8a5a36', 'holz', 0.9, glanz=0.45, rau=0.35)
    m('rg_tuch', '#f4efe2', 'gewebe', 0.08, doppel=True)
    m('rg_blau', '#1d4466', 'gewebe', 0.1, doppel=True)
    m('rg_stahl', '#c0c4cb', metall=True, glanz=0.85, rau=0.3)
    m('rg_teig', '#e3a94c', glanz=0.25, rau=0.5)
    m('rg_braun', '#a86b30', glanz=0.25, rau=0.5)
    m('rg_wurst', '#b45248', glanz=0.3, rau=0.5)
    m('rg_kaese', '#f0c94a', glanz=0.3, rau=0.5)
    m('rg_saft', '#f29a1f', glanz=0.8, rau=0.12)
    m('rg_rot', '#8d1f2c', glanz=0.7, rau=0.15)
    r = Raum(10.0, 8.0, H, waende='rg_wand', boden='rg_boden', fenster=[('W', -6.0, -4.4, 0.8, 2.55), ('W', -3.0, -1.4, 0.8, 2.55)],
             tueren=[('S', 4.0, 5.4, 2.4)], sockel=1.0, sockel_mat='rg_sockel', tuer='rg_holz', leiste='rg_holz', aussicht='strasse')
    r.schalter('S', 3.6, 1.2); r.steckdose('O', -5.9); r.steckdose('W', -0.6)
    r.heizung('W', -5.85, -4.55, y=0.66); r.heizung('W', -2.85, -1.55, y=0.66)
    r.vorhaenge('W', -6.0, -4.4, mat='rg_blau', y2=2.8, breit=0.36); r.vorhaenge('W', -3.0, -1.4, mat='rg_blau', y2=2.8, breit=0.36)
    buefett(); speisen(); getraenke(); kaffee(); tische(); eingang(r); wandschmuck(r)
    topfpflanze(0.55, 0, -7.45, hoch=1.35, wort='palma', art='baum', r=0.22)
    topfpflanze(9.45, 0, -0.55, hoch=0.7, wort='rastenie', art='hoch', r=0.17)
    for x, z in ((2.6, -2.2), (5.2, -4.2), (7.9, -2.4)):
        kit.deckenlampe(x, z, H, r=0.28, wort='lyustra', art='schirm', watt=34, farbe=(1.0, 0.9, 0.74))
    for x in (2.4, 5.0, 7.6):
        kit.deckenlampe(x, -6.7, H, r=0.22, wort='svetilnik', art='flach', watt=20)
    aufhellung(r, 45)


def flach(feld, x1, z1, x2, z2, y, mat='w_bilder'):
    bild(feld, (x1, y, z2), (x2, y, z2), (x2, y, z1), (x1, y, z1), mat=mat)


def buefett():
    von = (4.6, -5.2)
    for a, b in ((1.4, 3.65), (3.652, 5.9), (5.902, 8.15)):
        with ding('bufet', von=von):
            kiste('rg_holz', a, BY - 0.045, -7.25, b, BY, -6.45, r=0.01)
        with ding('bufet', von=von):
            w.vorhang('rg_tuch', a + 0.01, b - 0.01, 0.1, BY - 0.04, -6.47, tiefe=0.035, falten=12)
    for x in (1.42, 8.09):
        with ding('bufet', von=von):
            kiste('rg_holz', x, 0, -7.2, x + 0.04, BY - 0.047, -6.5, r=0.004)


def schildchen(x, feld, wort):
    with ding('tablichka', von=(x, -5.2), frei=True):
        kiste('rg_stahl', x - 0.09, BY + 0.001, -6.51, x + 0.09, BY + 0.012, -6.48, r=0.002)
        kiste('weiss', x - 0.088, BY + 0.012, -6.503, x + 0.088, BY + 0.082, -6.493, r=0.002)
        bild(feld, (x - 0.084, BY + 0.014, -6.492), (x + 0.084, BY + 0.014, -6.492), (x + 0.084, BY + 0.08, -6.492), (x - 0.084, BY + 0.08, -6.492))


def teller(x, y, z, r=0.14, mat='weiss'):
    zylinder(mat, r, 0.012, x, y, z, 24, fase=0.004)


def topf(x, z, r=0.14):
    dreh('rg_stahl', [(r * 0.85, 0), (r, 0.02), (r, 0.17), (r + 0.012, 0.18), (r - 0.012, 0.18), (r - 0.018, 0.12), (0, 0.12)], x, BY, z, 24)


def speisen():
    von = (3.0, -5.2)
    with ding('kasha', von=(2.0, -5.2), frei=True):
        topf(1.85, -6.82, 0.16)
        kugel('h_creme', 0.135, 1.85, BY + 0.135, -6.82, sy=0.25, seg=18, ringe=8)
        kugel('rg_kaese', 0.035, 1.85, BY + 0.165, -6.82, sy=0.35, seg=10, ringe=5)
    with ding('lozhka', von=(2.0, -5.2), frei=True):
        rohr('rg_stahl', [(1.9, BY + 0.15, -6.82), (2.06, BY + 0.28, -6.78), (2.12, BY + 0.29, -6.76)], 0.012, seg=7)
    schildchen(1.85, 'k_kasha', 'kasha')
    with ding('bliny', von=(2.7, -5.2), frei=True):
        teller(2.55, BY, -6.8, 0.19)
        for i in range(9):
            zylinder('rg_teig' if i % 2 else 'rg_braun', 0.15 - (i % 3) * 0.004, 0.012, 2.55 + 0.006 * math.sin(i * 2.1), BY + 0.014 + i * 0.013, -6.8 + 0.006 * math.cos(i * 1.7), 22, fase=0.004)
    schildchen(2.55, 'k_bliny', 'bliny')
    with ding('syrniki', von=(3.2, -5.2), frei=True):
        teller(3.15, BY, -6.8, 0.17)
        for dx, dz, dy in ((-0.07, -0.04, 0), (0.06, -0.05, 0), (-0.04, 0.07, 0), (0.08, 0.05, 0), (0.0, 0.0, 0.032)):
            zylinder('rg_teig', 0.052, 0.032, 3.15 + dx, BY + 0.013 + dy, -6.8 + dz, 14, fase=0.014)
    schildchen(3.15, 'k_syrniki', 'syrniki')
    with ding('smetana', von=(3.4, -5.2), frei=True):
        dreh('weiss', [(0.045, 0), (0.07, 0.07), (0.064, 0.07), (0, 0.02)], 3.55, BY, -6.64, 16)
        kugel('weiss', 0.055, 3.55, BY + 0.06, -6.64, sy=0.35, seg=12, ringe=6)
    with ding('varenye', von=(3.6, -5.2), frei=True):
        dreh('glas_blau', [(0.04, 0), (0.06, 0.02), (0.065, 0.09), (0.058, 0.09), (0.04, 0.03), (0, 0.025)], 3.78, BY, -6.84, 16)
        kugel('rg_rot', 0.052, 3.78, BY + 0.078, -6.84, sy=0.4, seg=12, ringe=6)
    with ding('med', von=(3.9, -5.2), frei=True):
        dreh('rg_saft', [(0.038, 0), (0.055, 0.02), (0.055, 0.085), (0.04, 0.1), (0, 0.1)], 4.0, BY, -6.66, 14)
        zylinder('rg_holz', 0.043, 0.022, 4.0, BY + 0.101, -6.66, 14, fase=0.006)
    with ding('yaytso', von=(4.4, -5.2), frei=True):
        dreh('h_korb', [(0.1, 0), (0.15, 0.06), (0.14, 0.06), (0.09, 0.015), (0, 0.015)], 4.42, BY, -6.8, 18)
        for dx, dz, dy in ((-0.06, -0.02, 0), (0.02, -0.05, 0), (0.06, 0.03, 0), (-0.02, 0.05, 0), (0.0, 0.0, 0.045)):
            kugel('h_creme', 0.036, 4.42 + dx, BY + 0.052 + dy, -6.8 + dz, sy=1.28, seg=12, ringe=9)
    schildchen(4.42, 'k_yayca', 'yaytso')
    with ding('kolbasa', von=(4.9, -5.2), frei=True):
        teller(4.95, BY, -6.8, 0.18)
        for i in range(7):
            a = i * 0.9
            zylinder('rg_wurst', 0.052, 0.009 , 4.95 + 0.085 * math.sin(a), BY + 0.013 + i * 0.006, -6.8 + 0.085 * math.cos(a), 16)
    schildchen(4.95, 'k_kolbasa', 'kolbasa')
    with ding('syr', von=(5.4, -5.2), frei=True):
        kiste('rg_holz', 5.3, BY + 0.001, -6.98, 5.68, BY + 0.022, -6.66, r=0.008)
        kiste('rg_kaese', 5.34, BY + 0.022, -6.94, 5.48, BY + 0.11, -6.82, r=0.008)
        for i in range(5):
            kiste('rg_kaese', 5.5 + i * 0.012, BY + 0.022 + i * 0.008, -6.9 + i * 0.03, 5.62 + i * 0.012, BY + 0.03 + i * 0.008, -6.78 + i * 0.03, r=0.002)
    schildchen(5.48, 'k_syr', 'syr')
    with ding('khleb', von=(5.9, -5.2), frei=True):
        dreh('h_korb', [(0.16, 0), (0.22, 0.08), (0.2, 0.08), (0.15, 0.02), (0, 0.02)], 6.05, BY, -6.82, 20)
        for dx, dz, mm in ((-0.07, -0.04, 'rg_braun'), (0.07, -0.02, 'rg_teig'), (0.0, 0.08, 'rg_braun')):
            w.polster(mm, 6.05 + dx - 0.07, BY + 0.05, -6.82 + dz - 0.045, 6.05 + dx + 0.07, BY + 0.14, -6.82 + dz + 0.045, r=0.04, fein=2)
    schildchen(6.05, 'k_khleb', 'khleb')
    with ding('frukty', von=(6.6, -5.2), frei=True):
        dreh('weiss', [(0.08, 0), (0.06, 0.04), (0.2, 0.14), (0.19, 0.15), (0.05, 0.06), (0, 0.06)], 6.65, BY, -6.85, 20)
        for i, (dx, dz, dy, mm) in enumerate(((-0.09, -0.03, 0.14, 'h_rot'), (0.08, -0.04, 0.14, 'h_gruen'), (0.0, 0.08, 0.14, 'rg_saft'), (0.0, -0.02, 0.2, 'h_rot'), (-0.06, 0.08, 0.13, 'rg_kaese'))):
            kugel(mm, 0.05, 6.65 + dx, BY + dy, -6.85 + dz, seg=12, ringe=8)


def getraenke():
    for i, (x, mat, wort) in enumerate(((7.05, 'rg_saft', 'sok'), (7.3, 'rg_rot', 'sok'), (7.58, 'weiss', 'moloko'))):
        with ding(wort, von=(7.3, -5.2), frei=True):
            dreh(mat, [(0.06, 0), (0.075, 0.03), (0.07, 0.17), (0.045, 0.23), (0.052, 0.27), (0, 0.27)], x, BY + 0.001, -6.84, 16)
            rohr('rg_stahl', [(x + 0.05, BY + 0.23, -6.84), (x + 0.1, BY + 0.22, -6.84), (x + 0.1, BY + 0.09, -6.84), (x + 0.07, BY + 0.08, -6.84)], 0.009, seg=6, rund=0.03)
    schildchen(7.52, 'k_sok', 'sok')
    for i in range(4):
        with ding('stakan', von=(7.3, -5.2), frei=True):
            dreh('glas_blau', [(0.028, 0), (0.035, 0.1), (0.032, 0.1), (0.025, 0.008), (0, 0.008)], 7.0 + i * 0.11, BY + 0.001, -6.6, 12)
    with ding('tarelka', von=(7.9, -5.2), frei=True):
        for i in range(8):
            teller(7.9, BY + i * 0.017, -6.72, 0.15)
    with ding('vilka', von=(7.9, -5.2), frei=True):
        dreh('rg_stahl', [(0.05, 0), (0.06, 0.1), (0.053, 0.1), (0.045, 0.01), (0, 0.01)], 7.92, BY + 0.001, -7.05, 14)
        for i in range(5):
            a = i * 1.25
            x, z = 7.92 + 0.025 * math.sin(a), -7.05 + 0.025 * math.cos(a)
            rohr('rg_stahl', [(x, BY + 0.02, z), (x + 0.02 * math.sin(a), BY + 0.19, z + 0.02 * math.cos(a))], 0.007, seg=5)
            kiste('rg_stahl', x + 0.02 * math.sin(a) - 0.012, BY + 0.188, z + 0.02 * math.cos(a) - 0.004, x + 0.02 * math.sin(a) + 0.012, BY + 0.225, z + 0.02 * math.cos(a) + 0.004, r=0.002)


def kaffee():
    von = (8.4, -5.0)
    with ding('stolik', von=von):
        kiste('rg_holz', 9.3, 0.0, -5.7, 9.98, 0.86, -4.3, r=0.015)
    with ding('kofemashina', von=von, frei=True):
        kiste('dunkel', 9.45, 0.861, -5.55, 9.95, 1.45, -5.0, r=0.03, seg=2)
        kiste('rg_stahl', 9.42, 1.08, -5.5, 9.452, 1.4, -5.05, r=0.004)
        bild('display', (9.419, 1.19, -5.46), (9.419, 1.19, -5.09), (9.419, 1.385, -5.09), (9.419, 1.385, -5.46), mat='w_glasur')
        kiste('dunkel', 9.36, 0.861, -5.45, 9.45, 0.9, -5.1, r=0.006)
        for z in (-5.34, -5.21):
            rohr('rg_stahl', [(9.45, 1.06, z), (9.39, 1.06, z), (9.39, 1.0, z)], 0.016, seg=8, rund=0.02)
    for z in (-4.92, -4.75, -4.58):
        with ding('chashka', von=von, frei=True):
            zylinder('weiss', 0.06, 0.008, 9.5, 0.861, z, 16)
            dreh('weiss', [(0.025, 0), (0.038, 0.06), (0.034, 0.06), (0.024, 0.012), (0, 0.012)], 9.5, 0.869, z, 12)
            rohr('weiss', [(9.5, 0.92, z + 0.036), (9.5, 0.91, z + 0.062), (9.5, 0.885, z + 0.034)], 0.006, seg=5, rund=0.02)
    with ding('sakharnitsa', von=von, frei=True):
        dreh('rg_blau', [(0.04, 0), (0.06, 0.03), (0.05, 0.075), (0.055, 0.082), (0.02, 0.1), (0.012, 0.115), (0, 0.115)], 9.78, 0.861, -4.55, 14)
    with ding('samovar', von=(8.4, -3.9), frei=True):
        dreh('messing', [(0.07, 0), (0.08, 0.02), (0.045, 0.06), (0.11, 0.12), (0.14, 0.2), (0.13, 0.3), (0.08, 0.36), (0.09, 0.38), (0.04, 0.42), (0.035, 0.46), (0, 0.47)], 9.75, 0.861, -4.82, 20)
        for s in (-1, 1):
            rohr('messing', [(9.75, 1.13, -4.82 + s * 0.13), (9.75, 1.13, -4.82 + s * 0.2), (9.75, 1.05, -4.82 + s * 0.2), (9.75, 1.04, -4.82 + s * 0.13)], 0.012, seg=6, rund=0.03)


def gedeck(x, z, ry):
    """Teller, Besteck und Glas auf der Tischkante (ry: Richtung zum Sitzplatz)."""
    y = 0.762
    s = 1 if ry > 0 else -1                                        # +90: lokales +z zeigt nach Osten, lokales +x nach Norden

    def flaeche(wort, x1, x2, z1, z2, y2):
        (a, b), (c, d) = sorted((x + s * z1, x + s * z2)), sorted((z - s * x1, z - s * x2))
        zone(wort, a, y, c, b, y2, d, stueck=True)
    flaeche('tarelka', -0.105, 0.105, 0.22, 0.36, y + 0.013); flaeche('tarelka', -0.07, 0.07, 0.185, 0.395, y + 0.013)
    flaeche('vilka', -0.215, -0.155, 0.17, 0.38, y + 0.011); flaeche('nozh', 0.145, 0.2, 0.17, 0.4, y + 0.01); flaeche('salfetka', 0.245, 0.33, 0.14, 0.25, y + 0.028)
    with gruppe((x, y, z), ry):
        with ding('tarelka', frei=True, kasten=False):
            teller(x, y, z + 0.29, 0.105)
        with ding('vilka', frei=True, kasten=False):
            kiste('rg_stahl', x - 0.2, y, z + 0.2, x - 0.17, y + 0.008, z + 0.38, r=0.002)
            kiste('rg_stahl', x - 0.215, y + 0.0008, z + 0.17, x - 0.155, y + 0.01, z + 0.23, r=0.002)
        with ding('nozh', frei=True, kasten=False):
            kiste('rg_stahl', x + 0.15, y, z + 0.17, x + 0.195, y + 0.009, z + 0.4, r=0.003)
        with ding('salfetka', frei=True, kasten=False):
            kiste('rg_blau', x + 0.245, y, z + 0.14, x + 0.33, y + 0.014, z + 0.25, r=0.003)


def tische():
    for i, (x, z) in enumerate(((2.5, -4.3), (5.5, -3.9), (7.8, -2.5), (2.6, -1.9))):
        with ding('skatert', frei=True, kasten=False):                               # Platte liegt ganz unter dem Tuch
            zylinder('rg_holz', 0.5, 0.035, x, 0.72, z, 32)
        zone('stol', x - 0.26, 0.0, z - 0.26, x + 0.26, 0.05, z + 0.26, stueck=True)
        zone('stol', x - 0.055, 0.05, z - 0.055, x + 0.055, 0.62, z + 0.055, stueck=True)
        hindernis(x - 0.5, z - 0.5, x + 0.5, z + 0.5)
        with ding('stol', von=(x, z + 1.2), kasten=False):
            dreh('rg_holz', [(0.28, 0), (0.26, 0.03), (0.045, 0.1), (0.05, 0.715)], x, 0, z, 18)
        with ding('skatert', frei=True, kasten=False):
            dreh('rg_tuch', [(0.56, 0.6), (0.508, 0.757), (0.0, 0.76)], x, 0, z, 36)
        for bx, bz in ((0.535, 0.2), (0.42, 0.37), (0.2, 0.535)):
            zone('skatert', x - bx, 0.615, z - bz, x + bx, 0.759, z + bz, stueck=True)
        kit.stuhl('rg_holz', x - 0.75, z, 90, sitz='rg_blau', wort='stul', von=(x - 0.75, z + 0.9))
        kit.stuhl('rg_holz', x + 0.75, z, -90, sitz='rg_blau', wort='stul', von=(x + 0.75, z + 0.9))
        gedeck(x, z, 90); gedeck(x, z, -90)
        with ding('vaza', von=(x, z + 1.2), frei=True, kasten=False):
            dreh('glas_blau', [(0.03, 0), (0.05, 0.05), (0.025, 0.13), (0.035, 0.17), (0, 0.04)], x, 0.761, z - 0.06, 14)
        zone('tsvety', x - 0.068, 0.97, z - 0.128, x + 0.068, 1.07, z + 0.008, stueck=True)
        zone('vaza', x - 0.032, 0.775, z - 0.092, x + 0.032, 0.93, z - 0.028, stueck=True)
        with ding('tsvety', von=(x, z + 1.2), frei=True, kasten=False):
            for k in range(3):
                a = k * 2.1 + i
                xx, zz = x + 0.05 * math.sin(a), z - 0.06 + 0.05 * math.cos(a)
                rohr('h_blatt', [(x, 0.9, z - 0.06), (xx, 1.0 + k * 0.02, zz)], 0.004, seg=4)
                kugel(('h_rot', 'weiss', 'rg_kaese')[k], 0.028, xx, 1.0 + k * 0.02, zz, seg=8, ringe=6)
        zone('solonka', x - 0.052, 0.761, z + 0.078, x - 0.008, 0.838, z + 0.122, stueck=True)
        zone('solonka', x + 0.008, 0.761, z + 0.078, x + 0.052, 0.838, z + 0.122, stueck=True)
        with ding('solonka', von=(x, z + 1.2), frei=True, kasten=False):
            for k, mm in enumerate(('weiss', 'dunkel')):
                dreh(mm, [(0.018, 0), (0.022, 0.05), (0.015, 0.075), (0, 0.078)], x - 0.03 + k * 0.06, 0.761, z + 0.1, 10)


def eingang(r):
    von = (6.4, -1.6)
    with ding('stoyka', von=von):
        kiste('rg_holz', 6.0, 0.0, -0.85, 6.6, 1.02, -0.45, r=0.02)
    with ding('stoyka', von=von, frei=True):
        kiste('rg_holz', 5.96, 1.021, -0.89, 6.64, 1.055, -0.41, r=0.008)
    with ding('spisok', von=von, frei=True):
        kiste('h_papier', 6.2, 1.056, -0.76, 6.4, 1.062, -0.52, r=0)
        flach('liste', 6.205, -0.755, 6.395, -0.525, 1.0635)
    with ding('zvonok', von=von, frei=True):
        dreh('messing', [(0.05, 0), (0.048, 0.015), (0.035, 0.04), (0.012, 0.052), (0, 0.054)], 6.52, 1.056, -0.62, 14)
        kugel('messing', 0.01, 6.52, 1.116, -0.62, seg=8, ringe=5)
    with ding('nadpis', frei=True):
        kiste('messing', 4.06, 2.6, -0.025, 5.34, 2.9, -0.005, r=0.004)
        bild('s_vhod', (5.3, 2.62, -0.027), (4.1, 2.62, -0.027), (4.1, 2.88, -0.027), (5.3, 2.88, -0.027))
    with ding('urna'):
        dreh('rg_stahl', [(0.14, 0), (0.16, 0.46), (0.18, 0.48), (0.14, 0.5), (0.13, 0.4)], 3.3, 0, -0.35, 18)
    with ding('ognetushitel', frei=True):
        zylinder('h_rot', 0.085, 0.44, 9.87, 0.12, -1.4, 16, fase=0.03); zylinder('dunkel', 0.025, 0.06, 9.87, 0.56, -1.4, 10)
        rohr('dunkel', [(9.87, 0.6, -1.4), (9.82, 0.62, -1.48), (9.8, 0.4, -1.5)], 0.012, seg=6, rund=0.05)


def wandschmuck(r):
    with ding('vyveska', frei=True):
        kiste('rg_holz', 2.9, 2.14, -8.0, 6.1, 3.0, -7.975, r=0.006)
        bild('nadpis', (2.94, 2.16, -7.973), (6.06, 2.16, -7.973), (6.06, 2.98, -7.973), (2.94, 2.98, -7.973))
    with ding('menyu', von=(8.6, -6.6), frei=True):
        kiste('rg_holz', 8.45, 1.2, -8.0, 9.35, 2.35, -7.975, r=0.006)
        bild('tafel', (8.47, 1.22, -7.973), (9.33, 1.22, -7.973), (9.33, 2.33, -7.973), (8.47, 2.33, -7.973))
    r.bild('bild1', 'O', -3.6, 1.8, 1.2, 0.89, wort='kartina', rahmen='messing', rand=0.045)
    r.bild('bild2', 'S', 2.0, 1.85, 1.1, 0.84, wort='kartina', rahmen='messing', rand=0.045)
    with ding('chasy', frei=True):
        zylinder_wand(10.0, 2.45, -6.2)


def zylinder_wand(x, y, z):
    kiste('messing', x - 0.035, y - 0.26, z - 0.26, x, y + 0.26, z + 0.26, r=0.05, seg=2)
    bild('uhr', (x - 0.037, y - 0.23, z - 0.23), (x - 0.037, y - 0.23, z + 0.23), (x - 0.037, y + 0.23, z + 0.23), (x - 0.037, y + 0.23, z - 0.23))
