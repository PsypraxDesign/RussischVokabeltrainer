"""Beratungszimmer der psychologischen Fakultät (Modul psikhkab), 4,8 × 4,2 m: zwei Sessel am kleinen Tisch mit Wasserkaraffe und
Taschentüchern, Schreibtisch am Fenster, Bücherschrank im Westen, Türschild „Тихо! Идёт беседа“, gemalte Porträts, Stehlampe, Pflanze."""
import math

import kit
import stoffe
import werkstatt as w
from kit import (Raum, aufhellung, bild, bild_wand, ding, gruppe, kiste, kugel, material, rohr, schlauch, stuhl, teppich, tischlampe,
                 topfpflanze, zylinder)
from werkstatt import dreh

AUGEN = [(0.35, -3.85, 4.45, -0.3)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
FLAECHEN = kit.flaechen_json


def bau():
    stoffe.alles(); kit.tafel('psikhkab')
    material('pk_wand', '#e8dcc6', 'korn', 0.5, glanz=0.06, rau=0.9)
    material('pk_sockel', '#9a7a5c', 'holz', 0.8, glanz=0.35, rau=0.5)
    r = Raum(4.8, 4.2, 2.8, waende='pk_wand', fenster=[('N', 2.7, 4.0, 0.9, 2.2)], tueren=[('S', 0.55, 1.45, 2.05)], sockel=0.9,
             sockel_mat='pk_sockel')
    r.heizung('N', 2.85, 3.85); r.vorhaenge('N', 2.7, 4.0, 'h_vorhang', y1=0.9, y2=2.38, breit=0.28)
    r.schalter('S', 1.7); r.steckdose('W', -3.6)
    sitzecke(); schreibtisch(); westwand(r); waende(r)
    teppich('teppich', 1.3, -3.0, 3.6, -1.3)
    topfpflanze(4.45, 0.0, -0.5, 0.85, wort='rastenie', r=0.17, art='busch', frei=False)
    kit.deckenlampe(2.4, -2.1, 2.8, r=0.3, watt=26); aufhellung(r, 20)


def sessel(x, z, ry, von):
    """Sessel, Mitte x/z; ry = Grad, bei 0 schaut der Sitzende nach Süden."""
    with ding('kreslo', von=von):
        with gruppe((x, 0, z), ry):
            for dx in (-0.34, 0.28):
                for dz in (-0.32, 0.27):
                    kiste('h_holz_dunkel', x + dx, 0, z + dz, x + dx + 0.06, 0.12, z + dz + 0.05, r=0.008)
            w.polster('h_petrol', x - 0.38, 0.12, z - 0.35, x + 0.38, 0.34, z + 0.36, r=0.06, fein=2)
            w.polster('h_petrol', x - 0.27, 0.32, z - 0.2, x + 0.27, 0.47, z + 0.37, r=0.06, wulst=0.02)
            for dx in (-0.38, 0.27):
                w.polster('h_petrol', x + dx, 0.32, z - 0.33, x + dx + 0.11, 0.64, z + 0.33, r=0.05, fein=2)
    with ding('kreslo', von=von, frei=True):
        with gruppe((x, 0, z), ry):
            w.polster('h_petrol', x - 0.36, 0.4, z - 0.37, x + 0.36, 1.05, z - 0.19, r=0.08, wulst=0.02)


def sitzecke():
    sessel(1.45, -2.2, 90, (2.4, -0.9))
    sessel(3.45, -2.2, -90, (2.4, -0.9))
    with ding('podushka', von=(2.4, -0.9), frei=True):
        w.polster('h_senf', 1.22, 0.5, -2.36, 1.36, 0.78, -2.04, r=0.06)
    with ding('stol', von=(2.4, -0.9)):
        zylinder('h_eiche', 0.34, 0.035, 2.45, 0.56, -2.2, 32, fase=0.01)
    with ding('stol', von=(2.4, -0.9)):
        dreh('h_holz_dunkel', [(0.22, 0), (0.2, 0.03), (0.04, 0.08), (0.035, 0.5), (0.1, 0.56)], 2.45, 0, -2.2, 18)
    y = 0.595
    with ding('grafin', von=(2.4, -0.9), frei=True):
        dreh('glas', [(0.05, 0.0), (0.075, 0.03), (0.07, 0.13), (0.028, 0.18), (0.028, 0.23), (0.038, 0.245)], 2.36, y, -2.34, 18, offen=True)
        zylinder('h_blau', 0.062, 0.09, 2.36, y + 0.004, -2.34, 18)
    with ding('stakan', von=(2.4, -0.9), frei=True):
        for gx, gz in ((2.25, -2.12), (2.64, -2.3)):
            dreh('glas', [(0.026, 0.0), (0.033, 0.095)], gx, y, gz, 14, offen=True)
            zylinder('h_blau', 0.025, 0.045, gx, y + 0.003, gz, 14)
    with ding('salfetki', von=(2.4, -0.9), frei=True):
        kiste('h_holz', 2.47, y, -2.12, 2.66, y + 0.085, -2.0, r=0.012)
        w.polster('weiss', 2.52, y + 0.075, -2.09, 2.61, y + 0.15, -2.03, r=0.02, fein=1)


def schreibtisch():
    x1, x2, z1, z2, y = 2.75, 4.2, -4.12, -3.45, 0.75
    with ding('stol', von=(3.0, -2.9)):
        kiste('h_holz', x1, y - 0.035, z1, x2, y, z2, r=0.01, seg=2)
    with ding('stol', von=(3.0, -2.9)):
        for a in (x1 + 0.03, x2 - 0.07):
            for b in (z1 + 0.04, z2 - 0.08):
                kiste('h_holz', a, 0, b, a + 0.04, y - 0.033, b + 0.04, r=0.005)
    stuhl('h_holz', 4.25, -3.05, -45, sitz='h_senf', von=(3.4, -2.4))
    with ding('bloknot', von=(3.0, -2.9), frei=True):
        bild('block', (3.3, y + 0.012, -3.55), (3.52, y + 0.012, -3.55), (3.52, y + 0.012, -3.86), (3.3, y + 0.012, -3.86))
        kiste('h_karton', 3.3, y, -3.86, 3.52, y + 0.01, -3.55, r=0)
    with ding('ruchka', von=(3.0, -2.9), frei=True):
        rohr('h_blau', [(3.58, y + 0.012, -3.8), (3.66, y + 0.012, -3.62)], 0.01, seg=8)
    with ding('telefon', von=(3.0, -2.9), frei=True):
        kiste('h_rot', 2.86, y, -3.98, 3.14, y + 0.06, -3.72, r=0.02, seg=2)
        rohr('h_rot', [(2.87, y + 0.075, -3.85), (2.9, y + 0.11, -3.85), (3.1, y + 0.11, -3.85), (3.13, y + 0.075, -3.85)], 0.022, seg=8, rund=0.03)
        zylinder('weiss', 0.045, 0.006, 3.0, y + 0.06, -3.76, 16)
    tischlampe(3.98, y, -3.92, 0.44, wort='lampa', schirm='h_schirm', watt=7)
    with ding('korzina'):
        dreh('h_korb', [(0.1, 0.0), (0.14, 0.32), (0.125, 0.32), (0.09, 0.02), (0, 0.02)], 2.45, 0.0, -3.75, 16)


def westwand(r):
    x1, x2, z1, z2 = 0.02, 0.4, -3.3, -1.9
    hoehen = []
    for y in (0.0, 0.55, 1.05, 1.55, 2.0):
        with ding('shkaf', von=(1.2, -1.2), frei=y > 0.3, plus=0.002):
            kiste('h_holz_dunkel', x1 + 0.003, y, z1 + 0.026, x2 - 0.006, y + 0.024, z2 - 0.026, r=0.003)
        hoehen.append(y + 0.024)
    for z in (z1, z2 - 0.024):
        with ding('shkaf', von=(1.2, -1.2), plus=0.002):
            kiste('h_holz_dunkel', x1, 0.0, z, x2, 2.024, z + 0.024, r=0.003)
    with ding('shkaf', von=(1.2, -1.2), plus=0.0):
        kiste('h_holz_dunkel', x1 + 0.001, 0.03, z1 + 0.028, x1 + 0.008, 1.99, z2 - 0.028, r=0)
    kit.buecher(z1 + 0.06, z2 - 0.1, hoehen[2], x1 + 0.02, tief=0.24, hoch=0.3, achse='z', saat=5, wort='knigi')
    kit.buecher(z1 + 0.06, z2 - 0.45, hoehen[3], x1 + 0.02, tief=0.24, hoch=0.28, achse='z', saat=9, wort='knigi')
    with ding('papka', frei=True):
        for k, m in enumerate(('h_blau', 'h_gruen', 'h_rot', 'h_senf')):
            kiste(m, x1 + 0.03, hoehen[1], z1 + 0.1 + k * 0.09, x2 - 0.05, hoehen[1] + 0.31, z1 + 0.175 + k * 0.09, r=0.006)
    with ding('vaza', frei=True):
        dreh('h_ton', [(0.05, 0), (0.085, 0.08), (0.04, 0.19), (0.05, 0.22)], 0.22, hoehen[3], -2.1, 16, offen=True)


def waende(r):
    r.bild('myasishchev', 'N', 0.75, 1.75, 0.42, 0.52, wort='portret')
    r.bild('karvasarskiy', 'N', 1.32, 1.75, 0.42, 0.52, wort='portret')
    r.bild('landschaft', 'O', -2.2, 1.65, 0.84, 0.56, wort='kartina')
    r.bild('kalendar', 'N', 4.42, 1.55, 0.3, 0.4, wort='kalendar', rahmen='h_lack', rand=0.015)
    r.zone('chasy', 'N', 1.82, 2.18, 1.97, 2.33, 0.0, 0.06)
    with ding('chasy', frei=True):
        r.q('h_holz_dunkel', 'N', 1.82, 2.18, 1.97, 2.33, 0, 0.04, r=0.02)
        bild('uhr', (1.85, 2.0, -4.158), (2.15, 2.0, -4.158), (2.15, 2.3, -4.158), (1.85, 2.3, -4.158))
    with ding('tablichka', frei=True):                                              # hängt innen an der Tür
        bild_wand('schild', 'S', 1.0, 1.55, 0.44, 0.22, -0.055, rahmen='h_holz', rand=0.02)
    with ding('torsher', von=(1.6, -2.9)):
        zylinder('dunkel', 0.16, 0.025, 0.6, 0.0, -3.65, 22)
        rohr('messing', [(0.6, 0.02, -3.65), (0.6, 1.42, -3.65)], 0.012, seg=8)
    with ding('torsher', von=(1.6, -2.9), frei=True):
        dreh('h_schirm', [(0.2, 1.35), (0.13, 1.66), (0.125, 1.66), (0.195, 1.35)], 0.6, 0.0, -3.65, 24, offen=True)
        kit.flaechenlicht(0.6, 1.45, -3.65, 0.2, 0.2, (0, -1, 0), 8, (1.0, 0.82, 0.58))
        kit.flaechenlicht(0.6, 1.68, -3.65, 0.18, 0.18, (0, 1, 0), 5, (1.0, 0.82, 0.58))
    with ding('veshalka', frei=True):
        kiste('h_holz', 2.3, 1.72, -0.035, 3.0, 1.8, -0.005, r=0.008)
        for gx in (2.42, 2.66, 2.88):
            rohr('messing', [(gx, 1.75, -0.03), (gx, 1.72, -0.1), (gx, 1.76, -0.12)], 0.008, seg=6, rund=0.03)
    with ding('shapka', frei=True):
        kugel('h_rost', 0.11, 2.42, 1.79, -0.12, sy=0.6, seg=16, ringe=8)
        kugel('h_creme', 0.028, 2.42, 1.87, -0.12, seg=8, ringe=6)
