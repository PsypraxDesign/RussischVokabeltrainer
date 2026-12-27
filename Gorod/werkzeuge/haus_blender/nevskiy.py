"""Newski-Prospekt in St. Petersburg, stark verdichtet: eine weiße Nacht. Westen (x=0) Admiralität, Osten Moskauer Bahnhof.
Nordseite (z=-27, gerade Hausnummern): Literaturcafé, Singer-Haus, Jelissejew. Südseite (z=-5): Kasaner Kathedrale, Gostiny Dwor.
Quer dazu der Gribojedow-Kanal und die Fontanka mit der Anitschkow-Brücke und ihren vier Pferdegruppen. Fakten: ../petersburg/quellen.md."""
import math

import kirche as ki
import kit
import stoffe
import texturen  # noqa: F401
import werkstatt as w
from kit import bild, ding, draussen, gruppe, schlauch, tafel, zone
from werkstatt import dreh, flaeche, kiste, kugel, material, rohr, zylinder

B, T = 76.0, 32.0
NORD, SUED = -27.0, -5.0
KANAELE = (('kanal', 25.0, 30.0), ('reka', 53.0, 60.0))
AUGEN = [(5.2, -26.8, 72.0, -5.2)]
RASTER = 1.6
MITTEL = 0.62
WELT = (0.78, 0.66, 0.8)
GROB = {'nv_trotuar': 0.35, 'nv_asphalt': 0.3, 'nv_dach': 0.3}
FLAECHEN = kit.flaechen_json


def stoffe_nv():
    m = material
    m('nv_asphalt', '#8a878c', 'korn', 2.0, glanz=0.15, rau=0.6)
    m('nv_trotuar', '#d8cfc4', 'pflaster', 2.4, laengs=False)
    for n, f in (('nv_gelb', '#e9bd62'), ('nv_rosa', '#d99a88'), ('nv_gruen', '#9db8a4'), ('nv_blau', '#8ea6c4'), ('nv_grau', '#a9a8a2'),
                 ('nv_stein', '#cbb690'), ('nv_weiss', '#f1ebdc'), ('nv_rot', '#b4553f')):
        m(n, f, 'korn', 1.2, glanz=0.06, rau=0.85)
    m('nv_granit', '#a8867a', 'korn', 0.6, glanz=0.4, rau=0.4)
    m('nv_dach', '#5d6b70', 'korn', 1.5, glanz=0.3, rau=0.45)
    m('nv_gold', '#eab44a', metall=True, glanz=1.0, rau=0.2)
    m('nv_bronze', '#4f4a38', metall=True, glanz=0.7, rau=0.4)
    m('nv_eisen', '#2b3036', glanz=0.5, rau=0.4)
    m('nv_glas', '#7f9cb8', glanz=0.9, rau=0.08)
    m('nv_lack_rot', '#b02a30', glanz=0.7, rau=0.25)
    m('nv_lack_blau', '#2f6fb0', glanz=0.6, rau=0.3)
    m('nv_braun', '#6e4a30', 'holz', 0.8, glanz=0.3, rau=0.5)


def q(feld, wand, a1, a2, y1, y2, e, d=0.03, mat='w_bilder'):
    """Bild von der Maltafel auf einer Fassade; wand = wohin es schaut, e = Lage der Wand."""
    if wand == 'S':
        p = [(a1, y1, e + d), (a2, y1, e + d), (a2, y2, e + d), (a1, y2, e + d)]
    elif wand == 'N':
        p = [(a2, y1, e - d), (a1, y1, e - d), (a1, y2, e - d), (a2, y2, e - d)]
    elif wand == 'O':
        p = [(e + d, y1, a2), (e + d, y1, a1), (e + d, y2, a1), (e + d, y2, a2)]
    else:
        p = [(e - d, y1, a1), (e - d, y1, a2), (e - d, y2, a2), (e - d, y2, a1)]
    bild(feld, *p, mat=mat)


def leiste(mat, wand, a1, a2, y1, y2, e, d, hinten=0.02):      # hinten: so tief steckt die Rückseite in der Wand
    s = 1 if wand in 'SO' else -1
    if wand in 'NS':
        kiste(mat, a1, y1, e - s * hinten, a2, y2, e + s * d, r=0.02)
    else:
        kiste(mat, e - s * hinten, y1, a1, e + s * d, y2, a2, r=0.02)


def fensterreihe(wand, a1, a2, y, e, feld='fenster', breit=1.05, hoch=1.8, abstand=2.2, hell=3, wort='okno'):
    n = max(1, int((a2 - a1 - 0.4) / abstand)); s = (a2 - a1) / n
    with ding(wort, frei=True):
        for i in range(n):
            x = a1 + (i + 0.5) * s
            an = hell and (i * 7 + int(y * 3) + int(a1)) % hell == 0
            q((feld + '_hell') if an and feld in ('fenster', 'fenster_bogen') else feld, wand, x - breit / 2, x + breit / 2, y, y + hoch, e, mat='w_glasur' if an else 'w_bilder')


def haus(wand, a1, a2, mat, h=10.0, feld='fenster', unten=True, tuer=True, reihen=(4.6, 7.2), wort='dom'):
    """Stadthaus: Körper, Gesimse, Dach, Fensterreihen, Erdgeschoss mit Fenstern und Tür."""
    e = NORD if wand == 'S' else SUED
    with ding(wort):
        kiste(mat, a1, 0, e - 4.6 if wand == 'S' else e, a2, h, e if wand == 'S' else e + 4.6, r=0)
    with ding(wort, frei=True):
        leiste('nv_weiss', wand, a1, a2, 3.7, 4.0, e, 0.18); leiste('nv_weiss', wand, a1, a2, h - 0.35, h, e, 0.28); leiste('nv_granit', wand, a1, a2, 0, 0.5, e, 0.1, 0.027)
    with ding('krysha', frei=True):
        kiste('nv_dach', a1 + 0.25, h + 0.004, e - 4.2 if wand == 'S' else e + 0.35, a2 - 0.25, h + 0.9, e - 0.35 if wand == 'S' else e + 4.2, r=0.35)
    for y in reihen:
        fensterreihe(wand, a1, a2, y, e, feld)
    if unten:
        if tuer:
            m = (a1 + a2) / 2
            with ding('dver', frei=True):
                q('tuer', wand, m - 0.7, m + 0.7, 0.0, 2.5, e, 0.04)
            for b1, b2 in ((a1, m - 1.0), (m + 1.0, a2)):
                if b2 - b1 > 1.8:
                    fensterreihe(wand, b1, b2, 1.0, e, 'fenster', hoch=2.1)
        else:
            fensterreihe(wand, a1, a2, 1.0, e, 'fenster', hoch=2.1)


def vitrinen(wand, feld, a1, a2, e, n):
    s = (a2 - a1) / n
    with ding('vitrina', frei=True):
        for i in range(n):
            q(feld, wand, a1 + i * s + 0.15, a1 + (i + 1) * s - 0.15, 0.55, 2.9, e, 0.05, 'w_glasur')


def schild(wort, feld, wand, a1, a2, y1, y2, e, d=0.3):
    with ding(wort, frei=True):
        leiste('nv_eisen', wand, a1 - 0.06, a2 + 0.06, y1 - 0.06, y2 + 0.06, e, d - 0.02, 0.013)
        q(feld, wand, a1, a2, y1, y2, e, d)


def bau():
    stoffe.alles(); tafel('nevskiy'); stoffe_nv(); draussen(B, T, 40)
    boden(); wasser(); nordseite(); suedseite(); admiralitaet(); bahnhof(); bruecke(); verkehr(); strasse()
    for x1, z1, x2, z2 in ((-6, -44, -5, 12), (81, -44, 82, 12), (-6, -44, 82, -43), (-6, 11, 82, 12)):
        zone('nebo', x1, 0, z1, x2, 60, z2)
    zone('nebo', -6, 59, -44, 82, 61, 12)
    w.sonne((0.72, -0.42, -0.55), 3.6, (1.0, 0.74, 0.56))


def boden():
    stuecke = ((-2, 25), (30, 53), (60, 78))
    for x1, x2 in stuecke:
        for z1, z2, mat, wort in ((-32, -23, 'nv_trotuar', 'trotuar'), (-23, -9, 'nv_asphalt', 'doroga'), (-9, 0.6, 'nv_trotuar', 'trotuar')):
            with ding(wort, frei=True):
                flaeche(mat, x1, z1, x2, z2, 0.0)
    for _, x1, x2 in KANAELE:                                        # Brückendecke: Straße über dem Wasser
        for z1, z2, mat, wort in ((-27, -23, 'nv_trotuar', 'trotuar'), (-23, -9, 'nv_asphalt', 'doroga'), (-9, -5, 'nv_trotuar', 'trotuar')):
            with ding(wort, frei=True):
                flaeche(mat, x1, z1, x2, z2, 0.0)
    for z in (-23.0, -9.0):
        for x1, x2 in ((5, 18), (22, 42), (46, 71)):
            with ding('trotuar', frei=True):
                kiste('nv_granit', x1, 0, z - 0.09, x2, 0.07, z + 0.09, r=0.01)
    for x in (20.0, 44.0):
        with ding('perekhod', frei=True):
            for i in range(4):
                z = -23 + i * 3.5
                bild('zebra', (x - 1.8, 0.008, z + 3.5), (x + 1.8, 0.008, z + 3.5), (x + 1.8, 0.008, z), (x - 1.8, 0.008, z))
    with ding('doroga', frei=True):
        for i in range(30):
            x = 5.5 + i * 2.25
            if abs(x + 0.6 - 20) > 2.6 and abs(x + 0.6 - 44) > 2.6:
                flaeche('nv_weiss', x, -16.07, x + 1.2, -15.93, 0.006)


def wasser():
    for wort, x1, x2 in KANAELE:
        for z1, z2 in ((-32, -27), (-5, 0.6)):
            zone(wort, x1, -0.7, z1, x2, 0.02, z2)      # reicht bis zur Straßenhöhe, sonst gewinnt beim Tippen die Bodenebene
            with ding(wort, frei=True):
                n = max(1, round((x2 - x1) / 3.5))
                for i in range(n):
                    a, b = x1 + i * (x2 - x1) / n, x1 + (i + 1) * (x2 - x1) / n
                    bild('wasser', (a, -0.7, z2), (b, -0.7, z2), (b, -0.7, z1), (a, -0.7, z1), mat='w_glasur')
        with ding('naberezhnaya', frei=True):
            for x in (x1, x2):
                for z1, z2 in ((-32, -27), (-5, 0.6)):
                    kiste('nv_granit', x - 0.2, -0.8, z1, x + 0.2, 0.12, z2, r=0.03)
        # Häuser weit hinten am Wasser schließen den Blick
        for wand, e, z1, z2 in (('S', -32.0, -34.0, -32.0), ('N', 0.6, 0.6, 2.6)):
            with ding('dom'):
                kiste('nv_rosa' if wort == 'kanal' else 'nv_gelb', x1 - 1, -0.8, z1, x2 + 1, 9, z2, r=0)
            for y in (1.2, 3.8, 6.4):
                fensterreihe(wand, x1, x2, y, e)
    for wort, x1, x2 in KANAELE:
        for z in (-26.85, -5.15):
            with ding('perila'):
                for wand in 'NS':
                    n = 2 if x2 - x1 < 6 else 3
                    for i in range(n):
                        q('gitter', wand, x1 + 0.2 + i * (x2 - x1 - 0.4) / n, x1 + 0.2 + (i + 1) * (x2 - x1 - 0.4) / n, 0.14, 1.05, z, 0.004)
                rohr('nv_eisen', [(x1 + 0.2, 1.08, z), (x2 - 0.2, 1.08, z)], 0.045, seg=6)
            with ding('most'):
                kiste('nv_granit', x1 + 0.1, 0, z - 0.16, x2 - 0.1, 0.13, z + 0.16, r=0.01)
                for x in (x1 + 0.2, x2 - 0.2):
                    kiste('nv_granit', x - 0.2, 0, z - 0.2, x + 0.2, 1.25, z + 0.2, r=0.03); kugel('nv_granit', 0.17, x, 1.38, z, seg=10)


def nordseite():
    e = NORD
    # Literaturcafé
    haus('S', 5.0, 14.0, 'nv_gelb', 10.2, unten=False)
    with ding('kafe', frei=True):
        for a in (5.6, 7.4, 11.0, 12.6):
            q('fenster_bogen_hell', 'S', a, a + 1.0, 0.7, 3.0, e, 0.04, 'w_glasur')
        q('cafe_tuer', 'S', 8.9, 10.3, 0.0, 2.6, e, 0.04, 'w_glasur')
    schild('vyveska', 's_kafe', 'S', 6.3, 12.9, 3.15, 3.7, e)
    for x in (6.6, 12.0):
        with ding('stolik'):
            zylinder('nv_eisen', 0.04, 0.72, x, 0, -25.4, 8); zylinder('nv_eisen', 0.25, 0.03, x, 0, -25.4, 12); zylinder('nv_weiss', 0.45, 0.04, x, 0.72, -25.4, 18)
        with ding('chashka', frei=True):
            zylinder('nv_lack_blau', 0.07, 0.11, x + 0.12, 0.764, -25.3, 10); zylinder('nv_weiss', 0.11, 0.012, x + 0.12, 0.76, -25.3, 12)
        for dx, ry in ((-0.8, 90), (0.8, -90)):
            kit.stuhl('nv_braun', x + dx, -25.4, ry, sitz='h_creme', wort='stul')
    haus('S', 14.0, 17.0, 'nv_blau', 9.4)
    # Singer-Haus: graugrün, große Bogenfenster, Eckturm mit Glaskugel
    haus('S', 17.0, 25.0, 'nv_grau', 11.0, 'fenster_bogen', unten=False, reihen=(4.4, 6.9, 9.0), wort='dom_knigi')
    vitrinen('S', 'auslage_buecher', 17.3, 24.7, e, 3)
    schild('vyveska', 's_knigi', 'S', 18.6, 23.0, 3.05, 3.95, e, 0.34)
    with ding('bashnya', frei=True):
        zylinder('nv_grau', 1.3, 2.4, 23.2, 11.02, -28.4, 16); zylinder('nv_weiss', 1.5, 0.3, 23.2, 13.4, -28.4, 16)
        dreh('nv_dach', [(1.35, 0), (1.1, 0.9), (0.6, 1.5), (0.45, 1.7)], 23.2, 13.7, -28.4, 16)
    with ding('shar', frei=True):
        kugel('nv_glas', 1.0, 23.2, 16.2, -28.4, seg=18, ringe=12)
        for k in range(4):
            a = k * math.pi / 4
            rohr('nv_gold', [(23.2 + math.cos(t) * 1.02 * math.cos(a), 16.2 + 1.02 * math.sin(t), -28.4 + math.cos(t) * 1.02 * math.sin(a)) for t in [i * math.pi / 8 for i in range(17)]], 0.035, seg=4)
        rohr('nv_gold', [(23.2, 17.2, -28.4), (23.2, 18.2, -28.4)], 0.05, seg=6)
    with ding('flag', frei=True):
        rohr('nv_eisen', [(17.6, 4.4, e), (17.6, 5.0, e + 1.4)], 0.03, seg=6)
        q('flag', 'O', e + 0.6, e + 1.4, 4.2, 4.75, 17.6, 0.0)
    haus('S', 30.0, 38.0, 'nv_rosa', 9.6)
    # Balkon am rosa Haus
    with ding('balkon', frei=True):
        kiste('nv_weiss', 32.4, 4.15, e, 35.6, 4.35, e + 0.9, r=0.03)
        for i in range(9):
            zylinder('nv_eisen', 0.025, 0.8, 32.5 + i * 0.375, 4.35, e + 0.84, 6, fase=0)
        rohr('nv_eisen', [(32.45, 5.18, e + 0.84), (35.55, 5.18, e + 0.84)], 0.04, seg=6)
    # Jelissejew: Jugendstil mit großem Bogenfenster
    haus('S', 38.0, 47.0, 'nv_stein', 11.0, unten=False, reihen=(9.0,))
    vitrinen('S', 'auslage_torte', 38.3, 46.7, e, 3)
    schild('vyveska', 's_eliseev', 'S', 39.3, 45.7, 3.2, 3.85, e)
    with ding('okno', frei=True):
        ki.fenster('S', 42.5, 4.4, 4.2, 4.0, e, rahmen='nv_weiss', glas='nv_glas', rand=0.3)
        for x in (41.4, 42.5, 43.6):
            kiste('nv_weiss', x - 0.05, 4.406, e + 0.1, x + 0.05, 7.6, e + 0.17, r=0)
    for a in (39.0, 46.0):
        fensterreihe('S', a - 0.8, a + 0.8, 5.0, e)
    haus('S', 47.0, 53.0, 'nv_gruen', 9.0, reihen=(4.6, 6.8))
    haus('S', 60.0, 72.0, 'nv_blau', 10.4)


def saeule(x, z, h, r, mat='nv_stein'):
    zylinder(mat, r, h - 0.4, x, 0.2, z, 10); kiste(mat, x - r * 1.35, 0, z - r * 1.35, x + r * 1.35, 0.2, z + r * 1.35, r=0.02); kiste(mat, x - r * 1.45, h - 0.22, z - r * 1.45, x + r * 1.45, h, z + r * 1.45, r=0.02)


def suedseite():
    e = SUED
    haus('N', 4.0, 8.0, 'nv_grau', 9.0)
    # Kasaner Kathedrale: Säulenreihe, Giebel, Kuppel
    with ding('sobor'):
        kiste('nv_stein', 8.0, 0, -3.6, 25.0, 8.2, 0.2, r=0)
    for i in range(15):
        x = 8.6 + i * 1.135
        with ding('kolonna'):
            saeule(x, -4.55, 6.2, 0.26)
    with ding('sobor', frei=True):
        kiste('nv_stein', 8.0, 6.2, -5.0, 25.0, 7.4, -3.6, r=0.06)
        ki.platte('nv_stein', 'N', [(12.6, 7.4), (20.4, 7.4), (16.5, 9.4)], -4.6, -0.6, 0.0)
        for x in (10.0, 13.0, 16.5, 20.0, 23.0):
            q('fenster_bogen_hell' if x == 13.0 else 'fenster_bogen', 'N', x - 0.6, x + 0.6, 2.4, 4.6, -3.6, 0.04, 'w_glasur' if x == 13.0 else 'w_bilder')
    with ding('dver', frei=True):
        q('tuer', 'N', 15.6, 17.4, 0.0, 3.2, -3.6, 0.05)
    with ding('kupol', frei=True):
        zylinder('nv_stein', 2.3, 3.6, 16.5, 8.2, -1.8, 20)
        for k in range(10):
            a = k * math.pi / 5; zylinder('nv_weiss', 0.18, 3.0, 16.5 + math.sin(a) * 2.4, 8.5, -1.8 + math.cos(a) * 2.4, 6)
        dreh('nv_dach', [(2.5, 0), (2.35, 0.9), (1.8, 1.8), (1.0, 2.4), (0.4, 2.6), (0.4, 3.3), (0.1, 3.7)], 16.5, 11.8, -1.8, 20)
    with ding('krest', frei=True):
        ki.kreuz('nv_gold', 16.5, 15.4, -1.8, 2.0)
    # Denkmäler Kutusow und Barclay de Tolly
    for x, ry in ((10.0, 160), (23.2, 200)):
        with ding('postament'):
            kiste('nv_granit', x - 0.8, 0, -7.0, x + 0.8, 1.7, -5.7, r=0.05); kiste('nv_granit', x - 0.95, 0, -7.15, x + 0.95, 0.3, -5.55, r=0.03)
        with ding('pamyatnik', frei=True):
            with gruppe((x, 0, -6.35), ry):
                y, z = 1.7, -6.35
                dreh('nv_bronze', [(0.45, 0), (0.32, 0.6), (0.26, 1.1), (0.34, 1.45), (0.16, 1.66)], x, y, z, 12)
                kugel('nv_bronze', 0.17, x, y + 1.86, z, 1.15, seg=12)
                rohr('nv_bronze', [(x + 0.28, y + 1.42, z), (x + 0.55, y + 1.3, z + 0.3), (x + 0.8, y + 1.5, z + 0.5)], 0.08, seg=6)
                rohr('nv_bronze', [(x - 0.28, y + 1.42, z), (x - 0.42, y + 0.9, z + 0.1)], 0.08, seg=6)
    # Gostiny Dwor: lange gelbe Arkaden auf zwei Stockwerken
    with ding('dvor'):
        kiste('nv_gelb', 30.0, 0, e, 48.0, 8.4, 0.4, r=0)
    with ding('dvor', frei=True):
        leiste('nv_weiss', 'N', 30.0, 48.0, 3.9, 4.35, e, 0.3); leiste('nv_weiss', 'N', 30.0, 48.0, 8.0, 8.4, e, 0.4)
        for i in range(11):
            x = 30.0 + i * 1.8
            leiste('nv_weiss', 'N', x - 0.13, x + 0.13, 0, 8.0, e, 0.16)
    fensterreihe('N', 30.0, 48.0, 4.8, e, 'fenster_bogen', 1.1, 2.6, 1.8, 3)
    for a, n in ((30.1, 4), (40.6, 4)):
        vitrinen('N', 'auslage_kleider', a, a + n * 1.75, e, n)
    with ding('dver', frei=True):
        q('tuer', 'N', 38.1, 39.9, 0.0, 3.2, e, 0.06)
    schild('vyveska', 's_dvor', 'N', 35.8, 42.2, 3.45, 4.35, e, 0.36)
    with ding('krysha', frei=True):
        kiste('nv_dach', 30.2, 8.4, e + 0.4, 47.8, 9.2, -0.2, r=0.3)
    haus('N', 48.0, 53.0, 'nv_rot', 9.4)
    haus('N', 60.0, 72.0, 'nv_gruen', 10.0)


def admiralitaet():
    e = 4.2
    with ding('admiralteystvo'):
        kiste('nv_gelb', 0.0, 0, -27.0, e, 8.0, -5.0, r=0)
    with ding('admiralteystvo'):
        kiste('nv_gelb', 0.0, 8.0, -19.5, e - 0.2, 12.6, -12.5, r=0)
    with ding('admiralteystvo', frei=True):
        leiste('nv_weiss', 'O', -27.0, -5.0, 3.7, 4.1, e, 0.25); leiste('nv_weiss', 'O', -27.0, -5.0, 7.6, 8.1, e, 0.35); leiste('nv_weiss', 'O', -19.8, -12.2, 12.3, 12.8, e - 0.2, 0.35)
        ki.platte('nv_eisen', 'O', [(-17.6, 0), *ki.bogenlinie(-16.0, 3.2, 1.6, 10), (-14.4, 0)], e, 0.0, 0.08)
        ki.ring('nv_weiss', 'O', -16.0, 3.2, 1.95, 0.35, e, 0.0, 0.25, 12)
    for z in (-19.0, -17.8, -14.2, -13.0):
        with ding('kolonna', frei=True):
            zylinder('nv_weiss', 0.22, 3.6, e + 0.15, 8.4, z, 8)
    for a1, a2 in ((-27.0, -18.4), (-13.6, -5.0)):
        for y in (0.9, 4.6):
            fensterreihe('O', a1, a2, y, e, abstand=2.1)
    fensterreihe('O', -17.6, -14.4, 8.8, e - 0.2, 'fenster_bogen', abstand=1.4)
    with ding('bashnya', frei=True):
        kiste('nv_gelb', 0.6, 12.6, -17.6, 3.6, 15.0, -14.4, r=0.1); zylinder('nv_weiss', 1.5, 0.4, 2.1, 15.0, -16.0, 16)
        dreh('nv_gold', [(1.4, 0), (1.15, 1.2), (0.55, 2.2), (0.45, 2.4), (0.45, 3.4), (0.55, 3.5)], 2.1, 15.4, -16.0, 16)
    with ding('shpil', frei=True):
        dreh('nv_gold', [(0.38, 0), (0.05, 8.0)], 2.1, 18.9, -16.0, 10)
    with ding('korablik', frei=True):
        y = 27.0
        ki.platte('nv_gold', 'O', [(-16.9, y + 0.45), (-16.6, y), (-15.4, y), (-15.0, y + 0.55), (-15.6, y + 0.4), (-16.4, y + 0.4)], 2.1, -0.05, 0.05)
        for z, h in ((-16.35, 1.2), (-15.7, 1.0)):
            rohr('nv_gold', [(2.1, y + 0.4, z), (2.1, y + 0.4 + h + 0.3, z)], 0.035, seg=5)
            ki.platte('nv_gold', 'O', [(z - 0.3, y + 0.65), (z + 0.3, y + 0.65), (z + 0.22, y + 0.3 + h), (z - 0.22, y + 0.3 + h)], 2.1, -0.02, 0.02)


def bahnhof():
    e = 72.0
    with ding('vokzal'):
        kiste('nv_stein', e, 0, -27.0, B, 9.0, -5.0, r=0)
    with ding('vokzal', frei=True):
        leiste('nv_weiss', 'W', -27.0, -5.0, 4.0, 4.35, e, 0.25); leiste('nv_weiss', 'W', -27.0, -5.0, 8.5, 9.0, e, 0.35)
        for z in (-26.6, -21.0, -18.6, -13.4, -11.0, -5.4):
            leiste('nv_weiss', 'W', z - 0.25, z + 0.25, 0, 8.6, e, 0.2)
    for a1, a2 in ((-26.4, -18.8), (-13.2, -5.6)):
        fensterreihe('W', a1, a2, 0.8, e, 'fenster_bogen', 1.2, 2.6, 2.4, 2)
        fensterreihe('W', a1, a2, 5.0, e, abstand=2.4)
    with ding('dver', frei=True):
        for z in (-17.4, -16.0, -14.6):
            q('tuer', 'W', z - 0.6, z + 0.6, 0.0, 3.0, e, 0.06)
    schild('vyveska', 's_vokzal', 'W', -20.2, -11.8, 3.2, 4.25, e, 0.36)
    with ding('bashnya', frei=True):
        kiste('nv_stein', e, 9.0, -18.2, B - 0.5, 14.2, -13.8, r=0.05); kiste('nv_weiss', e - 0.25, 14.2, -18.45, B - 0.3, 14.6, -13.55, r=0.05)
        dreh('nv_dach', [(2.2, 0), (1.2, 1.4), (0.25, 2.2), (0.08, 3.6)], e + 1.9, 14.6, -16.0, 12)
    with ding('chasy', frei=True):
        q('uhr', 'W', -17.2, -14.8, 10.4, 12.8, e, 0.06, 'w_glasur')
    with ding('flag', frei=True):
        rohr('nv_eisen', [(e + 1.9, 18.0, -16.0), (e + 1.9, 19.6, -16.0)], 0.04, seg=6)
        q('flag', 'W', -16.0, -14.8, 18.8, 19.6, e + 1.9, 0.0)


def huf(m, x, y, z, nx=0.03, ny=-0.11):
    """Huf: nach unten breiter, zeigt von der Fessel (x, y, z) in Richtung (nx, ny)."""
    schlauch(m, [(x, y, z, 0.055), (x + nx * 0.6, y + ny * 0.6, z, 0.078), (x + nx, y + ny, z, 0.092)], seg=8)


def pferd(x, z, ry, pose):
    """Pferd mit Bändiger aus Bronze; vor dem Drehen schaut das Pferd nach +x. pose 0 … 3: wie hoch es steigt."""
    m = 'nv_bronze'
    y = 2.1
    h = (0.3, 0.5, 0.18, 0.4)[pose]
    lok = (1 if z < -16 else -1) * (1 if ry == 0 else -1)          # der Mann steht immer zur Straße hin
    with ding('postament'):
        kiste('nv_granit', x - 1.25, 0, z - 0.65, x + 1.25, y - 0.2, z + 0.65, r=0.05); kiste('nv_granit', x - 1.4, y - 0.2, z - 0.75, x + 1.4, y, z + 0.75, r=0.03)
    with ding('kon', frei=True):
        with gruppe((x, 0, z), ry):
            def t(dx, dy, dz=0.0, r=None):
                return (x + dx, y + dy, z + dz) if r is None else (x + dx, y + dy, z + dz, r)
            # Rumpf: runde Kruppe, schmalere Mitte, kräftige Brust
            schlauch(m, [t(-0.82, 0.86, r=0.12), t(-0.66, 0.92, r=0.3), t(-0.38, 1.0 + h * 0.2, r=0.29), t(-0.08, 1.08 + h * 0.45, r=0.28),
                         t(0.24, 1.24 + h * 0.7, r=0.36), t(0.43, 1.35 + h * 0.8, r=0.27), t(0.52, 1.4 + h * 0.85, r=0.1)], seg=12)
            for s in (-0.13, 0.13):
                kugel(m, 0.23, *t(-0.58, 0.9, s), 1.1, seg=10)
                kugel(m, 0.21, *t(0.34, 1.22 + h * 0.72, s), 1.15, seg=10)
            # Hals, hoch getragen und gebogen
            schlauch(m, [t(0.22, 1.36 + h * 0.75, r=0.25), t(0.46, 1.68 + h, r=0.19), t(0.62, 1.95 + h, r=0.14), t(0.82, 2.07 + h, r=0.11)], seg=10)
            # Kopf: Stirn, Ganasche, Nasenrücken, Maul
            schlauch(m, [t(0.74, 2.1 + h, r=0.08), t(0.86, 2.04 + h, r=0.14), t(1.02, 1.9 + h, r=0.1), t(1.16, 1.74 + h, r=0.072),
                         t(1.22, 1.66 + h, r=0.078), t(1.25, 1.62 + h, r=0.03)], seg=10)
            schlauch(m, [t(0.84, 1.95 + h, r=0.1), t(1.0, 1.77 + h, r=0.055), t(1.17, 1.62 + h, r=0.042)], seg=8)     # Unterkiefer, Maul leicht offen
            for s in (-1, 1):
                kugel(m, 0.03, *t(0.95, 2.04 + h, s * 0.11), seg=6)
                kugel(m, 0.028, *t(1.22, 1.69 + h, s * 0.055), seg=6)
                schlauch(m, [t(0.78, 2.14 + h, s * 0.075, 0.048), t(0.76, 2.26 + h, s * 0.1, 0.032), t(0.79, 2.36 + h, s * 0.1, 0.004)], seg=6)
            # Mähne: fliegende Strähnen über den Halskamm, dazu der Schopf
            for i in range(9):
                f = i / 8
                kx, ky = 0.76 - 0.64 * f, 2.17 + h - (0.66 + h * 0.2) * f
                s = 0.05 if i % 2 else -0.05
                schlauch(m, [t(kx, ky, s * 0.4, 0.062), t(kx - 0.17, ky - 0.02, s * 1.8, 0.045), t(kx - 0.3, ky - 0.14, s * 2.6, 0.006)], seg=5)
            schlauch(m, [t(0.8, 2.17 + h, r=0.05), t(0.96, 2.15 + h, 0.03, 0.035), t(1.02, 2.04 + h, 0.07, 0.005)], seg=5)
            # Hinterbeine tragen das Gewicht: Keule, Sprunggelenk, Röhrbein, Huf
            for s, vor in ((-0.19, -0.1), (0.19, 0.2)):
                schlauch(m, [t(-0.56, 0.95, s * 0.8, 0.18), t(-0.34 + vor, 0.66, s, 0.12), t(-0.62 + vor, 0.4, s, 0.068),
                             t(-0.55 + vor, 0.2, s, 0.048), t(-0.48 + vor, 0.11, s, 0.056)], seg=8)
                huf(m, *t(-0.48 + vor, 0.11, s))
            # Vorderbeine in der Luft, verschieden stark angewinkelt
            for s, heb in ((-0.17, 0.0), (0.17, 0.3)):
                knie = (0.93, 1.02 + h * 0.8 + heb)
                schlauch(m, [t(0.34, 1.22 + h * 0.7, s * 0.9, 0.15), t(0.62, 1.1 + h * 0.75 + heb * 0.5, s, 0.085), t(knie[0], knie[1], s, 0.072),
                             t(knie[0] - 0.02, knie[1] - 0.22, s, 0.046), t(knie[0] - 0.1, knie[1] - 0.4, s, 0.055)], seg=8)
                huf(m, *t(knie[0] - 0.1, knie[1] - 0.4, s), nx=-0.05, ny=-0.1)
            # Schweif: mehrere Strähnen bis fast auf den Sockel
            for dz, weit, tief in ((0.0, 1.2, 0.12), (-0.09, 1.08, 0.3), (0.09, 1.3, 0.22), (0.03, 0.98, 0.08)):
                schlauch(m, [t(-0.78, 1.0, dz * 0.3, 0.075), t(-1.02, 0.92, dz, 0.09), t(-weit, 0.55, dz * 1.6, 0.085), t(-weit - 0.05, tief, dz * 2, 0.006)], seg=6)
    with ding('yunosha', frei=True):
        with gruppe((x, 0, z), ry):
            def u(dx, dy, dz, r=None):
                return (x + dx, y + dy, z + dz * lok) if r is None else (x + dx, y + dy, z + dz * lok, r)
            # Beine im Ausfallschritt mit Füßen
            schlauch(m, [u(0.93, 0.8, 0.52, 0.12), u(1.17, 0.47, 0.54, 0.08), u(1.21, 0.33, 0.54, 0.085), u(1.3, 0.07, 0.55, 0.045)], seg=8)
            schlauch(m, [u(1.27, 0.05, 0.55, 0.055), u(1.45, 0.04, 0.57, 0.04)], seg=6)
            schlauch(m, [u(0.87, 0.8, 0.58, 0.12), u(0.72, 0.45, 0.62, 0.08), u(0.57, 0.3, 0.63, 0.085), u(0.42, 0.07, 0.64, 0.045)], seg=8)
            schlauch(m, [u(0.45, 0.05, 0.64, 0.055), u(0.63, 0.04, 0.66, 0.04)], seg=6)
            # Hüfte, Oberkörper mit breiten Schultern, Kopf mit Haar
            schlauch(m, [u(0.91, 0.74, 0.55, 0.13), u(0.95, 0.95, 0.55, 0.11), u(1.01, 1.17, 0.54, 0.165), u(1.03, 1.3, 0.54, 0.14), u(1.04, 1.4, 0.54, 0.055)], seg=10)
            for s in (-0.17, 0.17):
                kugel(m, 0.085, *u(1.02, 1.28, 0.54 + s * 0.3), seg=8)
            schlauch(m, [u(1.04, 1.36, 0.54, 0.055), u(1.03, 1.47, 0.53, 0.05)], seg=8)
            kugel(m, 0.115, *u(1.02, 1.57, 0.52), 1.15, seg=12)
            kugel(m, 0.118, *u(1.05, 1.62, 0.52), 0.85, seg=10)
            kugel(m, 0.028, *u(0.905, 1.56, 0.5), seg=6)
            # beide Arme am Zügel
            schlauch(m, [u(1.0, 1.3, 0.4, 0.075), u(0.86, 1.42, 0.26, 0.052), u(0.98, 1.6, 0.14, 0.042)], seg=8)
            kugel(m, 0.052, *u(0.99, 1.62, 0.13), seg=6)
            schlauch(m, [u(1.06, 1.28, 0.68, 0.075), u(1.29, 1.24, 0.52, 0.052), u(1.3, 1.45, 0.3, 0.042)], seg=8)
            kugel(m, 0.052, *u(1.3, 1.47, 0.29), seg=6)
            # Zügel zum Maul, Tuch über dem Rücken
            rohr(m, [u(0.99, 1.62, 0.13), u(1.17, 1.68 + h, 0.07)], 0.018, seg=5)
            rohr(m, [u(1.3, 1.47, 0.29), u(1.2, 1.66 + h, 0.08)], 0.018, seg=5)
            schlauch(m, [u(1.08, 1.3, 0.6, 0.05), u(1.22, 1.05, 0.64, 0.12), u(1.28, 0.66, 0.66, 0.13), u(1.33, 0.4, 0.68, 0.02)], seg=8)


def bruecke():
    for i, (x, z, ry) in enumerate(((52.6, -25.6, 180), (60.4, -25.6, 0), (52.6, -6.4, 180), (60.4, -6.4, 0))):
        pferd(x, z, ry, i)
    with ding('tablichka'):
        for x in (54.6, 58.4):
            zylinder('nv_eisen', 0.04, 1.3, x, 0, -26.45, 8)
        q('s_most', 'S', 54.5, 58.5, 1.25, 2.03, -26.45, 0.02); kiste('nv_eisen', 54.45, 1.22, -26.48, 58.55, 2.06, -26.45, r=0)
    # Ausflugsboot auf der Fontanka, nördlich der Brücke
    with ding('kater', frei=True):
        kiste('nv_weiss', 55.0, -0.7, -31.3, 58.0, -0.1, -28.0, r=0.2); kiste('nv_lack_blau', 54.97, -0.4, -31.33, 58.03, -0.25, -27.97, r=0.05)
        kiste('nv_braun', 55.5, -0.1, -30.6, 57.5, 0.55, -29.0, r=0.1); kiste('nv_glas', 55.65, 0.1, -29.02, 57.35, 0.45, -28.96, r=0); kiste('nv_lack_rot', 55.4, 0.55, -30.7, 57.6, 0.68, -28.9, r=0.04)


def rad(x, y, z, r, achse='z', dick=0.22):
    from mathutils import Matrix
    for o in (zylinder('gummi', r, dick, 0, -dick / 2, 0, 16), zylinder('nv_grau', r * 0.45, dick + 0.04, 0, -dick / 2 - 0.02, 0, 10)):
        o.data.transform(Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'X'))


def verkehr():
    with ding('trolleybus'):
        kiste('nv_lack_blau', 31.5, 0.45, -21.6, 40.5, 3.1, -19.2, r=0.25, seg=2)
        for wand, z in (('S', -19.2), ('N', -21.6)):
            q('trolley', wand, 31.9, 40.1, 0.7, 3.0, z, 0.012)
        kiste('nv_grau', 33.0, 3.1, -21.2, 39.0, 3.35, -19.6, r=0.08)
        for z in (-20.9, -19.9):
            rohr('nv_eisen', [(37.5, 3.3, z), (31.0, 5.4, z)], 0.035, seg=5)
    for x in (33.3, 38.7):
        for z in (-19.25, -21.55):
            with ding('koleso', frei=True):
                rad(x, 0.48, z, 0.48)
    with ding('mashina'):
        kiste('nv_lack_rot', 12.0, 0.35, -13.0, 16.2, 1.0, -11.2, r=0.2, seg=2); kiste('nv_lack_rot', 13.0, 0.95, -12.9, 15.2, 1.6, -11.3, r=0.3, seg=2)
        for z in (-11.29, -12.91):
            kiste('nv_glas', 13.25, 1.05, z - 0.006, 14.95, 1.45, z + 0.006, r=0)
        for x, f in ((12.0, 'h_schirm'), (16.2, 'nv_rot')):
            for z in (-12.6, -11.6):
                kugel(f, 0.11, x, 0.72, z, seg=8)
    for x in (12.9, 15.3):
        for z in (-11.2, -13.0):
            with ding('koleso', frei=True):
                rad(x, 0.36, z, 0.36)


def laterne(x, z):
    with ding('fonar'):
        dreh('nv_eisen', [(0.22, 0), (0.18, 0.4), (0.07, 0.7), (0.05, 3.5), (0.11, 3.6)], x, 0, z, 10); rohr('nv_eisen', [(x - 0.5, 3.55, z), (x + 0.5, 3.55, z)], 0.035, seg=6)
    with ding('fonar', frei=True):
        for s in (-0.5, 0, 0.5):
            kugel('h_schirm', 0.16, x + s, 3.78 + (0.28 if s == 0 else 0), z, seg=10, ringe=6)


def strasse():
    for x in (6.4, 24.0, 40.0, 51.0, 66.0):      # nicht vor der Cafétür (Standort x 9,5)
        laterne(x, -23.5)
    for x in (13.0, 28.0, 49.0, 63.0):
        laterne(x, -8.5)
    for x, z in ((18.0, -22.6), (46.0, -9.4)):
        with ding('svetofor'):
            zylinder('nv_eisen', 0.07, 2.6, x, 0, z, 8); kiste('nv_eisen', x - 0.17, 2.6, z - 0.15, x + 0.17, 3.55, z + 0.15, r=0.04)
            for i, f in enumerate(('h_rot', 'h_senf', 'h_gruen')):
                for s in (-0.16, 0.16):
                    kugel(f, 0.095, x, 3.37 - i * 0.29, z + s, seg=8)
    for x, z, ry in ((27.5, -25.6, 0), (34.5, -6.4, 180), (65.0, -25.2, 0)):
        with gruppe((x, 0, z), ry):
            with ding('skameyka'):
                for i in range(3):
                    kiste('nv_braun', x - 0.9, 0.44, z - 0.2 + i * 0.14, x + 0.9, 0.48, z - 0.09 + i * 0.14, r=0.008)
                for i in range(2):
                    kiste('nv_braun', x - 0.9, 0.62 + i * 0.17, z - 0.28, x + 0.9, 0.75 + i * 0.17, z - 0.24, r=0.008)
                for s in (-0.75, 0.75):
                    kiste('nv_eisen', x + s - 0.03, 0, z - 0.28, x + s + 0.03, 0.44, z + 0.2, r=0.008); kiste('nv_eisen', x + s - 0.03, 0.44, z - 0.32, x + s + 0.03, 0.95, z - 0.28, r=0.008)
    for x, z in ((29.2, -25.5), (32.9, -6.4)):
        with ding('urna'):
            dreh('nv_eisen', [(0.18, 0), (0.23, 0.6), (0.25, 0.62), (0.19, 0.64)], x, 0, z, 12)
    # Eiskiosk
    with ding('kiosk'):
        kiste('nv_weiss', 33.0, 0, -26.7, 35.6, 1.0, -25.4, r=0.04); kiste('nv_weiss', 33.0, 1.0, -26.7, 35.6, 2.5, -26.55, r=0.02)
        for x in (33.06, 35.54):
            kiste('nv_weiss', x - 0.054, 1.0, -26.6, x + 0.054, 2.5, -25.45, r=0.01)
        kiste('nv_lack_rot', 32.85, 2.5, -26.85, 35.75, 2.72, -25.2, r=0.08)
    with ding('vyveska', frei=True):
        q('s_morozhenoe', 'S', 33.2, 35.4, 2.72, 3.24, -25.35, 0.0)
    with ding('morozhenoe', frei=True):
        for i, f in enumerate(('h_rot', 'h_creme', 'h_gruen', 'h_senf', 'h_creme')):
            x = 33.45 + i * 0.42
            dreh('h_ton', [(0.02, 0), (0.09, 0.22)], x, 1.0, -25.7, 8); kugel(f, 0.11, x, 1.28, -25.7, seg=10)
    with ding('ostanovka'):
        zylinder('nv_eisen', 0.05, 2.6, 42.0, 0, -23.4, 8); q('ostanovka', 'S', 41.45, 42.55, 2.05, 2.56, -23.4, 0.06); kiste('nv_eisen', 41.42, 2.02, -23.42, 42.58, 2.59, -23.36, r=0)
    with ding('prospekt'):
        zylinder('nv_eisen', 0.05, 2.5, 67.5, 0, -9.3, 8); kiste('nv_eisen', 66.45, 2.42, -9.34, 68.55, 2.92, -9.26, r=0)
        q('s_nevskiy', 'N', 66.5, 68.5, 2.45, 2.89, -9.34, 0.005); q('s_nevskiy', 'S', 66.5, 68.5, 2.45, 2.89, -9.26, 0.005)
    with ding('karta'):
        for s in (-0.75, 0.75):
            zylinder('nv_eisen', 0.04, 1.9, 64.0 + s, 0, -7.4, 8)
        kiste('nv_eisen', 63.2, 0.75, -7.42, 64.8, 1.98, -7.36, r=0.01)
        q('plan', 'N', 63.25, 64.75, 0.8, 1.93, -7.42, 0.006); q('plan', 'S', 63.25, 64.75, 0.8, 1.93, -7.36, 0.006)
    with ding('ukazatel'):
        for s in (56.05, 57.95):
            zylinder('nv_eisen', 0.045, 2.45, s, 0, -8.6, 8)
        kiste('nv_eisen', 55.98, 0.93, -8.62, 58.02, 2.42, -8.58, r=0.01)
        for wand in 'NS':
            q('wegweiser', wand, 56.0, 58.0, 0.95, 2.39, -8.6, 0.026)
    with ding('metro'):
        for s in (-0.9, 0.9):
            kiste('nv_granit', 47.6 + s - 0.12, 0, -6.6, 47.6 + s + 0.12, 2.5, -5.4, r=0.02)
        kiste('nv_granit', 46.5, 2.5, -6.8, 48.7, 2.8, -5.2, r=0.04); kiste('nv_eisen', 46.8, 0, -5.45, 48.4, 2.5, -5.36, r=0)
        q('s_metro', 'N', 47.15, 48.05, 2.82, 3.72, -6.5, 0.0, 'w_glasur')
    # Kartenstand für die Bootsfahrt
    with ding('kassa'):
        kiste('nv_braun', 50.0, 0, -7.2, 51.8, 1.0, -6.2, r=0.03)
        for s in (50.08, 51.72):
            zylinder('nv_eisen', 0.035, 1.4, s, 1.0, -6.3, 6)
        kiste('nv_lack_blau', 49.85, 2.4, -7.3, 51.95, 2.55, -6.1, r=0.05)
    with ding('vyveska', frei=True):
        q('s_kater', 'N', 50.0, 51.8, 1.72, 2.36, -6.32, 0.0)
    with ding('chemodan'):
        kiste('nv_braun', 68.6, 0.05, -12.3, 69.4, 0.62, -11.95, r=0.07); rohr('nv_eisen', [(68.85, 0.62, -12.12), (68.85, 0.76, -12.12), (69.15, 0.76, -12.12), (69.15, 0.62, -12.12)], 0.025, seg=6)
        kiste('nv_lack_rot', 69.5, 0.05, -12.25, 70.0, 0.8, -12.0, r=0.08); rohr('nv_eisen', [(69.62, 0.8, -12.12), (69.62, 1.05, -12.12), (69.88, 1.05, -12.12), (69.88, 0.8, -12.12)], 0.02, seg=6)
    with ding('yashchik'):
        zylinder('nv_eisen', 0.05, 0.8, 14.8, 0, -25.9, 8); kiste('nv_lack_blau', 14.5, 0.8, -26.1, 15.1, 1.55, -25.7, r=0.05); kiste('nv_eisen', 14.62, 1.34, -25.71, 14.98, 1.4, -25.69, r=0)
    with ding('velosiped'):
        for x in (15.9, 16.95):
            rohr('nv_eisen', [(x + 0.33 * math.cos(i * math.pi / 8), 0.36 + 0.33 * math.sin(i * math.pi / 8), -26.5) for i in range(17)], 0.028, seg=5)
        rohr('nv_lack_rot', [(15.9, 0.36, -26.5), (16.35, 0.34, -26.5), (16.2, 0.78, -26.5), (15.9, 0.36, -26.5)], 0.028, seg=6); rohr('nv_lack_rot', [(16.2, 0.78, -26.5), (16.8, 0.78, -26.5), (16.35, 0.34, -26.5)], 0.028, seg=6)
        rohr('nv_lack_rot', [(16.95, 0.36, -26.5), (16.75, 0.95, -26.5), (16.65, 1.0, -26.5)], 0.028, seg=6); kiste('nv_eisen', 16.08, 0.84, -26.55, 16.32, 0.9, -26.45, r=0.02)
    # Blumenstand und Bäume in Kübeln
    with ding('tsvety'):
        kiste('nv_braun', 21.6, 0, -26.6, 23.4, 0.55, -25.9, r=0.03)
        for i in range(8):
            x = 21.75 + i * 0.22
            zylinder('nv_grau', 0.085, 0.24, x, 0.55, -26.25, 8)
            for k in range(3):
                zylinder('h_blatt', 0.01, 0.22, x + (k - 1) * 0.04, 0.75, -26.25 + (k % 2) * 0.05, 4, fase=0)
                kugel(('h_rot', 'h_senf', 'h_creme')[(i + k) % 3], 0.055, x + (k - 1) * 0.05, 1.0 + (k % 2) * 0.05, -26.25 + (k % 2) * 0.05, seg=7, ringe=5)
    for x, z in ((7.0, -6.4), (37.0, -6.4), (62.0, -26.0), (70.0, -6.6)):
        with ding('derevo'):
            kiste('nv_granit', x - 0.45, 0, z - 0.45, x + 0.45, 0.45, z + 0.45, r=0.05); rohr('h_rinde', [(x, 0.4, z), (x, 1.5, z)], 0.07, seg=6)
        with ding('derevo', frei=True):
            kugel('h_blatt', 0.7, x, 2.1, z, 0.95, seg=12, ringe=8); kugel('h_blatt_dunkel', 0.45, x + 0.3, 1.8, z + 0.2, seg=10)
    for i, (x, z) in enumerate(((11.0, -10.3), (11.7, -9.9), (62.0, -12.0), (62.6, -12.7), (19.0, -7.2))):
        with ding('golub', frei=True):
            with gruppe((x, 0, z), i * 67):
                kugel('h_grau', 0.085, x, 0.13, z, 0.85, seg=10); kugel('h_grau', 0.045, x, 0.235, z + 0.08, seg=8); rohr('h_grau', [(x, 0.13, z - 0.05), (x, 0.1, z - 0.2)], 0.035, seg=6)
                for s in (-0.03, 0.03):
                    rohr('h_ton', [(x + s, 0, z), (x + s, 0.07, z)], 0.007, seg=5)
