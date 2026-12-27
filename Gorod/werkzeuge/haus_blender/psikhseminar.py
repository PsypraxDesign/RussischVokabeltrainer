"""Psychologische Fakultät, Seminarraum (Modul psikhseminar), 7,0 × 6,0 m: Wandtafel und Leinwand im Norden, Stuhlkreis um den Materialtisch,
Spielzeugregal und Spiegel im Westen, Fenster und Schreibtisch im Osten, Tür, Porträts und Karte im Süden."""
import math

import eng
import kit
import stoffe
from kit import Raum, aufhellung, bild, buecher, ding, dreh, kiste, kugel, material, regal, rohr, schlauch, stuhl, teppich, tisch, topfpflanze, zylinder

AUGEN = [(0.3, -5.7, 6.7, -0.3)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.065, 0.07, 0.08)
FLAECHEN = lambda: eng.flaechen_json(AUGEN)
MITTE = (3.5, -2.85)


def bau():
    stoffe.alles(); kit.tafel('psikhseminar')
    material('ps_wand', '#e3d9c4', 'korn', 0.6, glanz=0.05, rau=0.9, laengs=False)
    material('ps_glas', '#c9dbe2', glanz=1.0, rau=0.04)
    material('ps_braun', '#8a5c3a', 'gewebe', 0.04)
    r = Raum(7.0, 6.0, 3.1, waende='ps_wand', fenster=[('O', -4.5, -3.2, 0.95, 2.55), ('O', -2.2, -0.9, 0.95, 2.55)], tueren=[('S', 3.0, 4.1, 2.3)],
             sockel=1.0, sockel_mat='h_petrol', leiste='h_holz', tuer='h_holz', aussicht='strasse')
    for a1, a2 in ((-4.5, -3.2), (-2.2, -0.9)):
        r.heizung('O', a1 + 0.1, a2 - 0.1, y=0.64)
    r.vorhaenge('O', -4.5, -3.2, 'h_vorhang', y2=2.75, breit=0.28)
    r.vorhaenge('O', -2.2, -0.9, 'h_vorhang', y2=2.75, breit=0.28)
    tafelwand()
    spielregal()
    westwand()
    kreis()
    materialtisch()
    schreibtisch()
    suedwand(r)
    teppich('teppich', 1.85, -4.5, 5.15, -1.2)
    kit.deckenlampe(2.0, -2.85, 3.1, r=0.24, wort='lyustra', art='flach', watt=24)
    kit.deckenlampe(5.0, -2.85, 3.1, r=0.24, wort='lyustra', art='flach', watt=24)
    kit.deckenlampe(3.5, -4.9, 3.1, r=0.18, wort='lyustra', art='flach', watt=10)
    aufhellung(r, 22)


def tafelwand():
    with ding('doska', von=(2.6, -4.3), frei=True):
        kiste('h_holz', 0.95, 0.86, -6.0, 4.05, 2.34, -5.965, r=0.01)
        bild('doska', (1.0, 0.92, -5.962), (4.0, 0.92, -5.962), (4.0, 2.28, -5.962), (1.0, 2.28, -5.962))
        kiste('h_holz', 1.0, 0.86, -5.97, 4.0, 0.89, -5.89, r=0.008)
    with ding('mel', frei=True):
        for i, mat in enumerate(('weiss', 'h_buch_ocker', 'weiss', 'h_rosa')):
            rohr(mat, [(1.3 + i * 0.13, 0.902, -5.93), (1.39 + i * 0.13, 0.902, -5.915)], 0.012, seg=6)
    with ding('ekran', von=(5.2, -4.2), frei=True):
        rohr('h_lack', [(4.32, 2.5, -5.95), (6.6, 2.5, -5.95)], 0.045, seg=12)
        kiste('h_lack', 4.4, 1.02, -5.95, 6.52, 2.46, -5.94, r=0)
        bild('ekran', (4.43, 1.07, -5.937), (6.49, 1.07, -5.937), (6.49, 2.43, -5.937), (4.43, 2.43, -5.937))
        rohr('dunkel', [(4.4, 1.0, -5.94), (6.52, 1.0, -5.94)], 0.016, seg=8)
    with ding('proektor', frei=True):                                               # Beamer an der Decke
        rohr('h_lack', [(5.45, 3.1, -3.7), (5.45, 2.82, -3.7)], 0.025, seg=8)
        kiste('h_lack', 5.22, 2.66, -3.86, 5.68, 2.82, -3.52, r=0.03, seg=2)
        rohr('dunkel', [(5.45, 2.74, -3.86), (5.45, 2.74, -3.92)], 0.05, seg=14)
        rohr('ps_glas', [(5.45, 2.74, -3.92), (5.45, 2.74, -3.928)], 0.038, seg=14)


def spielregal():
    z1, z2 = -5.1, -3.0
    hoehen = regal('h_weissholz', 0.02, 0.04, z1, 0.4, 1.75, z2, boeden=3, wort='igrushka', offen='+x', von=(1.3, -4.0))
    y0, y1, y2 = hoehen[0], hoehen[1], hoehen[2]
    with ding('myach', von=(1.3, -4.6), frei=True):
        kugel('h_rot', 0.15, 0.2, y0 + 0.15, -4.7, seg=18, ringe=10)
        rohr('weiss', [(0.2 + 0.151 * math.cos(i * math.pi / 8), y0 + 0.15, -4.7 + 0.151 * math.sin(i * math.pi / 8)) for i in range(17)], 0.01, seg=5)
    with ding('kubiki', von=(1.3, -3.4), frei=True):
        for i, (dz, dy, mat) in enumerate(((0.0, 0, 'h_rot'), (0.17, 0, 'h_blau'), (0.34, 0, 'h_senf'), (0.08, 0.142, 'h_gruen'), (0.26, 0.142, 'h_rot'), (0.17, 0.284, 'h_senf'))):
            kiste(mat, 0.08, y0 + dy, -3.62 + dz, 0.22, y0 + dy + 0.14, -3.48 + dz, r=0.012)
    with ding('medved', von=(1.3, -4.5), frei=True):
        z = -4.55
        kugel('ps_braun', 0.14, 0.2, y1 + 0.14, z, sy=1.1)
        kugel('ps_braun', 0.1, 0.2, y1 + 0.36, z)
        for dz in (-0.085, 0.085):
            kugel('ps_braun', 0.038, 0.2, y1 + 0.45, z + dz, seg=10, ringe=6)
            kugel('ps_braun', 0.05, 0.32, y1 + 0.05, z + dz * 1.2, seg=10, ringe=6)
            kugel('ps_braun', 0.045, 0.27, y1 + 0.2, z + dz * 1.7, seg=10, ringe=6)
            kugel('dunkel', 0.012, 0.29, y1 + 0.385, z + dz * 0.4, seg=8, ringe=4)
        kugel('h_creme', 0.042, 0.28, y1 + 0.34, z, seg=10, ringe=6)
        kugel('dunkel', 0.014, 0.323, y1 + 0.35, z, seg=8, ringe=4)
    with ding('kukla', von=(1.3, -3.4), frei=True):
        z = -3.4
        dreh('h_rosa', [(0.12, 0), (0.05, 0.2), (0.035, 0.22), (0, 0.23)], 0.2, y1, z, 14)
        kugel('h_creme', 0.075, 0.2, y1 + 0.29, z)
        kugel('h_buch_ocker', 0.082, 0.175, y1 + 0.305, z)
        for dz in (-0.028, 0.028):
            kugel('dunkel', 0.01, 0.272, y1 + 0.3, z + dz, seg=6, ringe=4)
            schlauch('h_buch_ocker', [(0.18, y1 + 0.3, z + dz * 2.8, 0.03), (0.19, y1 + 0.2, z + dz * 3.4, 0.018)], seg=8)
            rohr('h_creme', [(0.2, y1 + 0.18, z + dz * 1.8), (0.25, y1 + 0.08, z + dz * 3.6)], 0.016, seg=6)
    with ding('piramidka', von=(1.3, -3.9), frei=True):
        z = -3.95
        zylinder('h_weissholz', 0.11, 0.025, 0.2, y1, z, 16)
        for i, mat in enumerate(('h_blau', 'h_gruen', 'h_senf', 'h_rot')):
            ri = 0.1 - i * 0.017
            dreh(mat, [(ri * 0.6, 0), (ri, 0.022), (ri, 0.04), (ri * 0.6, 0.058)], 0.2, y1 + 0.025 + i * 0.058, z, 18)
        kugel('h_rot', 0.028, 0.2, y1 + 0.282, z, seg=10, ringe=6)
    buecher(z1 + 0.08, z2 - 0.4, y2, 0.08, tief=0.26, hoch=0.3, achse='z', saat=11, wort='kniga', luecke=0.1, von=(1.3, -4.0))


def westwand():
    with ding('tablitsa', von=(1.5, -2.1), frei=True):
        kiste('h_holz', 0.0, 1.12, -2.55, 0.025, 2.22, -1.65, r=0.006)
        bild('tablitsa', (0.027, 1.15, -1.68), (0.027, 1.15, -2.52), (0.027, 2.19, -2.52), (0.027, 2.19, -1.68))
    with ding('zerkalo', von=(1.5, -0.9), frei=True):
        kiste('h_holz_dunkel', 0.0, 0.5, -1.25, 0.04, 2.1, -0.55, r=0.01)
        kiste('ps_glas', 0.041, 0.56, -1.19, 0.046, 2.04, -0.61, r=0)


def kreis():
    for grad in (40, 85, 135, 225, 275, 320):                                        # 0 = Süden, 90 = Osten; Norden bleibt zur Tafel offen
        a = math.radians(grad)
        x, z = MITTE[0] + 1.42 * math.sin(a), MITTE[1] + 1.42 * math.cos(a)
        stuhl('h_weissholz', x, z, (grad + 180) % 360, sitz='h_petrol', wort='stul', von=(MITTE[0] + 2.1 * math.sin(a), MITTE[1] + 2.1 * math.cos(a)))


def materialtisch():
    x, z = MITTE
    y = 0.62
    tisch('h_holz', x - 0.62, z - 0.42, x + 0.62, z + 0.42, y=y, wort='stol', von=(x, z + 1.2))
    with ding('schyoty', frei=True):                                                # Rechenrahmen (Galperin: Handlung mit Dingen)
        for dx in (-0.56, -0.24):
            kiste('h_holz_dunkel', x + dx, y, z - 0.34, x + dx + 0.025, y + 0.24, z - 0.31, r=0.005)
        for yy in (y + 0.02, y + 0.215):
            kiste('h_holz_dunkel', x - 0.56, yy, z - 0.34, x - 0.215, yy + 0.022, z - 0.31, r=0.004)
        for i, mat in enumerate(('h_rot', 'h_senf', 'h_blau', 'h_gruen')):
            xx = x - 0.5 + i * 0.075
            rohr('messing', [(xx, y + 0.04, z - 0.325), (xx, y + 0.215, z - 0.325)], 0.004, seg=5)
            for j in range(3 + i % 2):
                zylinder(mat, 0.028, 0.026, xx, y + 0.045 + j * 0.028, z - 0.325, 10)
    with ding('kartochki', frei=True):
        kiste('h_papier', x + 0.02, y, z + 0.1, x + 0.5, y + 0.006, z + 0.26, r=0)
        bild('kartinki', (x + 0.02, y + 0.008, z + 0.26), (x + 0.5, y + 0.008, z + 0.26), (x + 0.5, y + 0.008, z + 0.1), (x + 0.02, y + 0.008, z + 0.1))
    with ding('uchebnik', frei=True):
        kiste('h_blau', x - 0.52, y, z + 0.04, x - 0.28, y + 0.04, z + 0.36, r=0.004)
        bild('uchebnik', (x - 0.52, y + 0.042, z + 0.36), (x - 0.28, y + 0.042, z + 0.36), (x - 0.28, y + 0.042, z + 0.04), (x - 0.52, y + 0.042, z + 0.04))
    with ding('tetrad', frei=True):
        kiste('h_papier', x - 0.19, y, z + 0.12, x - 0.01, y + 0.012, z + 0.36, r=0.002)
        for i in range(7):
            kiste('h_buch_blau', x - 0.17, y + 0.0125, z + 0.15 + i * 0.027, x - 0.03, y + 0.0135, z + 0.154 + i * 0.027, r=0)
    with ding('ruchka', frei=True):
        rohr('h_buch_rot', [(x + 0.05, y + 0.012, z + 0.34), (x + 0.24, y + 0.012, z + 0.31)], 0.011, seg=6)
    with ding('kubiki', frei=True):
        for i, (dx, dy, mat) in enumerate(((0.16, 0, 'h_rot'), (0.3, 0, 'h_blau'), (0.23, 0.1, 'h_senf'), (0.44, 0, 'h_gruen'))):
            kiste(mat, x + dx, y + dy, z - 0.3, x + dx + 0.095, y + dy + 0.095, z - 0.205, r=0.01)
    with ding('piramidka', frei=True):
        zylinder('h_weissholz', 0.075, 0.018, x - 0.05, y, z - 0.18, 14)
        for i, mat in enumerate(('h_blau', 'h_senf', 'h_rot')):
            ri = 0.068 - i * 0.015
            dreh(mat, [(ri * 0.6, 0), (ri, 0.016), (ri, 0.028), (ri * 0.6, 0.042)], x - 0.05, y + 0.018 + i * 0.042, z - 0.18, 16)


def schreibtisch():
    y = 0.75
    tisch('h_eiche', 5.45, -5.45, 6.75, -4.75, y=y, wort='stol', von=(5.2, -4.2))
    with ding('kompyuter', frei=True):
        kiste('dunkel', 5.75, y, -5.3, 6.05, y + 0.012, -5.14, r=0.004)
        rohr('dunkel', [(5.9, y + 0.01, -5.25), (5.9, y + 0.1, -5.26)], 0.018, seg=8)
        kiste('dunkel', 5.63, y + 0.09, -5.3, 6.17, y + 0.43, -5.265, r=0.01)
        bild('kompyuter', (5.65, y + 0.11, -5.263), (6.15, y + 0.11, -5.263), (6.15, y + 0.41, -5.263), (5.65, y + 0.41, -5.263))
        kiste('h_lack', 5.68, y, -4.98, 6.1, y + 0.022, -4.84, r=0.006)
    with ding('stolik', von=(5.7, -2.7)):
        kiste('h_eiche', 6.5, 0.72, -3.0, 6.95, 0.76, -2.4, r=0.008)
        for x in (6.53, 6.87):
            for z in (-2.96, -2.48):
                kiste('h_eiche', x, 0, z, x + 0.045, 0.73, z + 0.045, r=0.006)
    with ding('chaynik', frei=True):
        dreh('h_petrol', [(0.07, 0), (0.1, 0.04), (0.105, 0.1), (0.07, 0.17), (0.04, 0.18)], 6.72, 0.76, -2.82, 16)
        kugel('dunkel', 0.022, 6.72, 0.955, -2.82, seg=8, ringe=5)
        schlauch('h_petrol', [(6.72, 0.83, -2.74, 0.03), (6.72, 0.9, -2.67, 0.018), (6.72, 0.935, -2.64, 0.012)], seg=8)
        rohr('dunkel', [(6.72, 0.9, -2.9), (6.72, 0.91, -2.98), (6.72, 0.82, -2.98), (6.72, 0.8, -2.91)], 0.012, seg=6, rund=0.03)
    with ding('chashka', frei=True):
        for x, z in ((6.6, -2.55), (6.78, -2.5)):
            dreh('weiss', [(0.028, 0), (0.042, 0.02), (0.045, 0.085), (0.039, 0.085), (0.035, 0.018), (0, 0.016)], x, 0.76, z, 14)
            rohr('weiss', [(x - 0.04, 0.825, z), (x - 0.07, 0.815, z), (x - 0.04, 0.785, z)], 0.008, seg=5, rund=0.012)
    stuhl('h_holz_dunkel', 6.1, -4.35, 180, sitz='h_petrol', wort='stul', von=(5.4, -4.0))
    with ding('tsvetok', frei=True):
        topfpflanze_frei(0.3, 0.0, -5.62, 0.62)


def topfpflanze_frei(x, y, z, hoch):
    dreh('h_ton', [(0.13, 0), (0.18, 0.3), (0.2, 0.3), (0.2, 0.35), (0.17, 0.35), (0.16, 0.32), (0, 0.32)], x, y, z, 16)
    for i in range(26):
        kit.blatt(x, y + 0.3, z, i * 137.5, hoch * (0.6 + 0.2 * (i % 3)), 0.13, hebung=0.8 + 0.35 * (i % 4), bogen=0.8)


def suedwand(r):
    namen = ['p_vygotsky', 'p_luria', 'p_leontyev', 'p_rubinshteyn', 'p_galperin', 'p_elkonin']
    for i, wort in enumerate(namen):
        r.bild(wort, 'S', 0.55 + (i % 3) * 0.72, 2.2 - (i // 3) * 0.72, 0.46, 0.6, wort=wort, rahmen='h_holz_dunkel', rand=0.035)
    with ding('karta', von=(5.2, -1.6), frei=True):
        kiste('h_holz', 4.4, 1.14, -0.03, 5.85, 2.14, 0.0, r=0.008)
        bild('karta', (5.82, 1.17, -0.032), (4.43, 1.17, -0.032), (4.43, 2.11, -0.032), (5.82, 2.11, -0.032))
    with ding('plakat', von=(6.3, -1.4), frei=True):
        kiste('h_holz', 6.08, 1.1, -0.025, 6.82, 2.06, 0.0, r=0.006)
        bild('plakat', (6.79, 1.13, -0.027), (6.11, 1.13, -0.027), (6.11, 2.03, -0.027), (6.79, 2.03, -0.027))
    with ding('chasy', frei=True):
        x, y = 3.55, 2.68
        pkt = [(x + 0.18 * math.cos(2 * math.pi * i / 32), y + 0.18 * math.sin(2 * math.pi * i / 32), -0.03) for i in range(33)]
        rohr('h_lack', pkt, 0.028, seg=8)
        bild('zifferblatt', (x + 0.155, y - 0.155, -0.025), (x - 0.155, y - 0.155, -0.025), (x - 0.155, y + 0.155, -0.025), (x + 0.155, y + 0.155, -0.025))
    r.schalter('S', 2.72)
    with ding('bukvar', von=(5.0, -1.3)):
        kiste('h_holz', 4.55, 0.0, -0.42, 5.55, 0.04, -0.02, r=0.006)
        for x in (4.55, 5.51):
            kiste('h_holz', x, 0.04, -0.42, x + 0.04, 0.72, -0.02, r=0.006)
        kiste('h_holz', 4.55, 0.72, -0.42, 5.55, 0.76, -0.02, r=0.006)
        kiste('h_rot', 4.85, 0.76, -0.38, 5.2, 0.795, -0.06, r=0.004)
        bild('bukvar', (5.2, 0.797, -0.38), (4.85, 0.797, -0.38), (4.85, 0.797, -0.06), (5.2, 0.797, -0.06))
