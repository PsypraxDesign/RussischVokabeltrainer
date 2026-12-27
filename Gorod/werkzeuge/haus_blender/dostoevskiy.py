"""Dostojewskis Viertel am Abend, stark verdichtet: Heumarkt (Osten), Gribojedow-Kanal mit Brücke, Hinterhof (durch den Torbogen),
Treppenhaus und Dachkammer (Westen). Fakten: ../petersburg/quellen.md. Die Zuordnung der Romanhäuser ist Lesertradition."""
import math

import eng
import kit
import stoffe
import texturen  # noqa: F401
import werkstatt as w
from kit import bild, ding, draussen, schlauch, tafel, zone
from werkstatt import dreh, flaeche, flaechenlicht, kiste, kugel, material, rohr, zylinder

B, T = 40.0, 28.0
AUGEN = [(6.2, -17.8, 39.0, -0.7)]
RASTER = 0.9
MITTEL = 0.6
WELT = (0.55, 0.48, 0.72)
GROB = {'do_pflaster': 0.35, 'do_dach': 0.3}
FLAECHEN = lambda: eng.flaechen_json(AUGEN)


def stoffe_do():
    m = material
    m('do_pflaster', '#a89c8e', 'pflaster', 2.0, laengs=False)
    m('do_dielen', '#8a6238', 'holz', 1.0, glanz=0.25, rau=0.6)
    for n, f in (('do_gelb', '#c99c48'), ('do_ocker', '#a9743e'), ('do_grau', '#8d8984'), ('do_rosa', '#a8736a'), ('do_putz', '#bfae86'), ('do_weiss', '#d9d0bc')):
        m(n, f, 'korn', 1.1, glanz=0.05, rau=0.9)
    m('do_granit', '#8a706a', 'korn', 0.6, glanz=0.35, rau=0.45)
    m('do_dach', '#4a5458', 'korn', 1.5, glanz=0.3, rau=0.45)
    m('do_eisen', '#25292e', glanz=0.5, rau=0.4)
    m('do_holz', '#6e4a2c', 'holz', 0.7, glanz=0.2, rau=0.6)
    m('do_stroh', '#d5b04c', 'korn', 0.25, glanz=0.05, rau=0.9)
    m('do_fell', '#6a4026', 'korn', 0.4, glanz=0.1, rau=0.8)
    m('do_schwarz', '#1c1a1a', glanz=0.2, rau=0.7)
    m('do_stoff_rot', '#8e3230', 'korn', 0.3, glanz=0.05, rau=0.9)
    m('do_stoff_gruen', '#3f6250', 'korn', 0.3, glanz=0.05, rau=0.9)
    m('do_leinen', '#d8cfbd', 'korn', 0.3, glanz=0.05, rau=0.9)
    m('do_brot', '#b9772e', 'korn', 0.15, glanz=0.15, rau=0.7)
    m('do_kohl', '#8fae62', 'korn', 0.15, glanz=0.1, rau=0.8)
    m('do_fisch', '#9aa9b4', glanz=0.8, rau=0.25)
    m('do_kupfer', '#c4793c', metall=True, glanz=0.9, rau=0.25)


def q(feld, wand, a1, a2, y1, y2, e, d=0.012, mat='w_bilder'):
    """Bild auf einer Wandebene; wand = wohin es schaut, e = Lage der Wand."""
    if wand == 'S':
        p = [(a1, y1, e + d), (a2, y1, e + d), (a2, y2, e + d), (a1, y2, e + d)]
    elif wand == 'N':
        p = [(a2, y1, e - d), (a1, y1, e - d), (a1, y2, e - d), (a2, y2, e - d)]
    elif wand == 'O':
        p = [(e + d, y1, a2), (e + d, y1, a1), (e + d, y2, a1), (e + d, y2, a2)]
    else:
        p = [(e - d, y1, a1), (e - d, y1, a2), (e - d, y2, a2), (e - d, y2, a1)]
    bild(feld, *p, mat=mat)


def fenster(wand, a1, a2, y, e, abstand=2.0, breit=0.9, hoch=1.5, feld='fenster', hell=3):
    n = max(1, int((a2 - a1 - 0.3) / abstand)); s = (a2 - a1) / n
    with ding('okno', frei=True):
        for i in range(n):
            x = a1 + (i + 0.5) * s
            an = (i * 7 + int(y * 3) + int(a1)) % hell == 0
            q(feld + ('_hell' if an else ''), wand, x - breit / 2, x + breit / 2, y, y + hoch, e, mat='w_glasur' if an else 'w_bilder')
            for y1, y2, tief, ueber in ((y - 0.09, y - 0.004, 0.14, 0.09), (y + hoch + 0.02, y + hoch + 0.13, 0.1, 0.07)):     # Sohlbank und Verdachung
                t = e + (tief if wand in 'SO' else -tief)
                if wand in 'NS':
                    kiste('do_weiss', x - breit / 2 - ueber, y1, min(e, t), x + breit / 2 + ueber, y2, max(e, t), r=0.012)
                else:
                    kiste('do_weiss', min(e, t), y1, x - breit / 2 - ueber, max(e, t), y2, x + breit / 2 + ueber, r=0.012)


def schild(wort, feld, wand, a1, a2, y1, y2, e, d=0.07):
    s = 1 if wand in 'SO' else -1
    with ding(wort, frei=True):
        if wand in 'NS':
            kiste('do_eisen', a1 - 0.04, y1 - 0.04, e, a2 + 0.04, y2 + 0.04, e + s * (d - 0.02), r=0)
        else:
            kiste('do_eisen', e, y1 - 0.04, a1 - 0.04, e + s * (d - 0.02), y2 + 0.04, a2 + 0.04, r=0)
        q(feld, wand, a1, a2, y1, y2, e, d)


def haus(mat, x1, z1, x2, z2, h=9.0, front=None, reihen=(1.0, 4.0, 6.6), wort='dom', dach=True):
    """Hauskörper; front = Liste der sichtbaren Seiten mit Fenstern."""
    with ding(wort):
        kiste(mat, x1, 0, z1, x2, h, z2, r=0)
    if dach:
        with ding('krysha', frei=True):
            kiste('do_dach', x1 + 0.05, h + 0.004, z1 + 0.05, x2 - 0.05, h + 0.6, z2 - 0.05, r=0.25)
        with ding('truba', frei=True):
            for f in (0.22, 0.71):
                x, z = x1 + (x2 - x1) * f, z1 + (z2 - z1) * (1 - f)
                kiste('do_rosa', x - 0.22, h + 0.55, z - 0.22, x + 0.22, h + 1.35, z + 0.22, r=0.03); kiste('do_eisen', x - 0.27, h + 1.35, z - 0.27, x + 0.27, h + 1.43, z + 0.27, r=0.01)
    for wand in front or '':
        e = {'S': z2, 'N': z1, 'O': x2, 'W': x1}[wand]
        a1, a2 = (x1, x2) if wand in 'NS' else (z1, z2)
        for y in reihen:
            fenster(wand, a1, a2, y, e)


def laterne(x, z):
    with ding('fonar'):
        dreh('do_eisen', [(0.14, 0), (0.1, 0.3), (0.05, 0.4), (0.04, 2.7), (0.07, 2.75)], x, 0, z, 10)
    with ding('fonar', frei=True):
        kiste('h_schirm', x - 0.13, 2.75, z - 0.13, x + 0.13, 3.1, z + 0.13, r=0.03)
        dreh('do_eisen', [(0.2, 0), (0.0, 0.2)], x, 3.1, z, 8)
    flaechenlicht(x, 2.7, z, 0.4, 0.4, (0, -1, 0), 25, (1.0, 0.75, 0.45))


def boden():
    with ding('ploshchad', frei=True):
        flaeche('do_pflaster', 23.0, -17.0, 41, 1, 0.0)
    for x1, x2 in ((15.0, 17.0), (21.0, 23.0)):
        with ding('naberezhnaya', frei=True):
            flaeche('do_granit', x1, -28, x2, 1, 0.0)
    with ding('dvor', frei=True):
        flaeche('do_pflaster', 6.0, -12.0, 15.0, -2.0, 0.0)
    with ding('pol', frei=True):
        flaeche('do_dielen', 6.0, -18.0, 14.7, -12.0, 0.004)


def kanal():
    zone('kanal', 17.0, -0.9, -28, 21.0, 0.02, -10.0); zone('kanal', 17.0, -0.9, -6.5, 21.0, 0.02, 1)      # bis Straßenhöhe antippbar
    with ding('kanal', frei=True):
        for i in range(8):
            z = -28 + i * 3.625
            bild('wasser', (17.0, -0.9, z + 3.625), (21.0, -0.9, z + 3.625), (21.0, -0.9, z), (17.0, -0.9, z), mat='w_glasur')
    with ding('kanal', frei=True):
        for x in (16.92, 21.0):
            for z1, z2 in ((-28, -10.0), (-6.5, 1)):
                kiste('do_granit', x, -1.0, z1, x + 0.08, -0.004, z2, r=0)
    with ding('most', frei=True):
        kiste('do_granit', 16.9, -0.35, -10.0, 21.1, -0.01, -6.5, r=0.03)
        flaeche('do_dielen', 17.0, -10.0, 21.0, -6.5, 0.006)
    for x in (16.85, 21.15):
        for z1, z2 in ((-28, -10.0), (-6.5, 0.6)):
            gelaender(x, z1, x, z2)
    for z in (-10.0, -6.5):
        gelaender(17.0, z, 21.0, z)
    schild('tablichka', 's_most', 'N', 18.0, 20.0, 1.12, 1.5, -6.5)
    schild('vyveska', 's_kanal', 'W', -13.6, -11.2, 1.5, 1.9, 22.6)
    q('s_kanal', 'O', -13.6, -11.2, 1.5, 1.9, 22.6, 0.006)
    with ding('stolb'):
        zylinder('do_eisen', 0.05, 1.5, 22.62, 0, -12.4, 8)


def gelaender(x1, z1, x2, z2):
    l = math.hypot(x2 - x1, z2 - z1); n = max(1, round(l / 0.55))
    for a in range(0, max(1, math.ceil(l / 3.0))):
        t1, t2 = a / math.ceil(l / 3.0), (a + 1) / math.ceil(l / 3.0)
        with ding('perila'):
            p = lambda t, y: (x1 + (x2 - x1) * t, y, z1 + (z2 - z1) * t)
            rohr('do_eisen', [p(t1, 1.0), p(t2, 1.0)], 0.045, seg=6); rohr('do_eisen', [p(t1, 0.15), p(t2, 0.15)], 0.03, seg=5)
            for i in range(int(n * t1), int(n * t2)):
                rohr('do_eisen', [p(i / n, 0), p(i / n, 1.0)], 0.022, seg=5)


def haeuser():
    # Ränder: Westen, Norden, Süden, Osten
    haus('do_ocker', 0, -28, 6.0, 1, 10, 'O')
    haus('do_grau', 6.0, -28, 15.0, -18.3, 9.5, 'S', reihen=(6.0,))
    for x1, x2, m, h in ((23.0, 28.5, 'do_gelb', 9), (28.5, 34.0, 'do_rosa', 10), (34.0, 41.0, 'do_grau', 8.5)):
        haus(m, x1, -23, x2, -17.0, h, 'S')
        haus(m, x1, 1.0, x2, 4.0, h - 1, 'N')
    haus('do_putz', 39.6, -17.0, 43.0, 1.0, 9, 'W')
    haus('do_gelb', 6.0, -2.0, 15.0, 1.0, 9, 'N')
    for x1, x2 in ((15.0, 17.0), (21.0, 23.0)):
        haus('do_ocker', x1, -30, x2, -27.0, 8, 'S', dach=False)
    haus('do_rosa', 15.0, 1.0, 23.0, 4.0, 7, 'N')
    schild('vyveska', 's_sennaya', 'S', 25.0, 28.6, 3.45, 4.0, -17.0)
    schild('vyveska', 's_lavka', 'S', 30.0, 33.4, 3.0, 3.55, -17.0)
    for x in (24.2, 30.8, 36.6):
        with ding('dver', frei=True):
            q('tuer', 'S', x, x + 1.1, 0.0, 2.4, -17.0)


def hof():
    # Ostflügel mit Torbogen zum Kanal
    haus('do_gelb', 14.0, -12.0, 15.0, -9.0, 8.5, 'OW', dach=False)
    haus('do_gelb', 14.0, -6.5, 15.0, -2.0, 8.5, 'OW', dach=False)
    with ding('arka', frei=True):
        kiste('do_gelb', 14.0, 3.0, -9.0, 15.0, 8.5, -6.5, r=0)
        for x in (13.96, 15.04):
            rohr('do_weiss', [(x, 0, -8.95), (x, 2.5, -8.95), (x, 2.95, -8.4), (x, 3.02, -7.75), (x, 2.95, -7.1), (x, 2.5, -6.55), (x, 0, -6.55)], 0.11, seg=8)
    schild('tablichka', 's_dom', 'O', -5.7, -3.3, 1.2, 2.2, 15.0)
    # Nordwand mit der Treppenhaustür
    haus('do_gelb', 6.0, -12.3, 7.0, -12.0, 9, 'S', dach=False)
    with ding('dom'):
        kiste('do_gelb', 8.4, 0, -12.3, 15.0, 9, -12.0, r=0)
    for y in (3.6, 6.4):
        fenster('S', 7.2, 13.8, y, -12.0)
    with ding('dom', frei=True):
        kiste('do_gelb', 7.0, 2.4, -12.3, 8.4, 9, -12.0, r=0)
    with ding('dver', frei=True):
        kiste('do_holz', 6.9, 0, -12.34, 7.02, 2.45, -11.96, r=0.01); kiste('do_holz', 8.38, 0, -12.34, 8.5, 2.45, -11.96, r=0.01); kiste('do_holz', 6.9, 2.4, -12.34, 8.5, 2.52, -11.96, r=0.01)
    with ding('drova'):
        for j in range(5):
            for i in range(11 - j):
                x = 10.4 + i * 0.26 + j * 0.13
                rohr('do_holz', [(x, 0.12 + j * 0.22, -2.6), (x, 0.12 + j * 0.22, -2.02)], 0.12, seg=8)
                kugel('do_stroh', 0.085, x, 0.12 + j * 0.22, -2.6, 1.0, seg=8, ringe=4)
    with ding('koshka', frei=True):
        kugel('do_schwarz', 0.17, 11.6, 1.28, -2.35, 1.0, seg=10); kugel('do_schwarz', 0.11, 11.44, 1.45, -2.4, seg=10)
        for s in (-0.06, 0.06):
            dreh('do_schwarz', [(0.035, 0), (0.0, 0.09)], 11.44 + s, 1.53, -2.4, 6)
        rohr('do_schwarz', [(11.75, 1.2, -2.35), (11.95, 1.18, -2.45), (12.0, 1.35, -2.5)], 0.03, seg=6)
    with ding('kolonka'):
        dreh('do_eisen', [(0.2, 0), (0.16, 0.1), (0.09, 0.2), (0.09, 0.95), (0.13, 1.0), (0.11, 1.18), (0.0, 1.28)], 9.4, 0, -5.0, 12)
        rohr('do_eisen', [(9.4, 0.9, -5.0), (9.75, 0.92, -5.0), (9.8, 0.78, -5.0)], 0.035, seg=8)
    with ding('vedro'):
        dreh('do_holz', [(0.15, 0), (0.2, 0.32), (0.18, 0.32), (0.14, 0.04), (0.0, 0.04)], 9.85, 0, -5.0, 12)
    with ding('verevka', frei=True):
        rohr('do_eisen', [(6.0, 3.0, -7.6), (10.0, 2.75, -7.6), (14.0, 3.0, -7.6)], 0.012, seg=5)
    with ding('belyo', frei=True):
        for x, m, l in ((7.4, 'do_leinen', 0.9), (8.5, 'do_stoff_rot', 0.6), (10.3, 'do_leinen', 0.75), (12.0, 'do_stoff_gruen', 0.55)):
            kiste(m, x, 2.78 - l, -7.62, x + 0.8, 2.82, -7.58, r=0.01)
    flaechenlicht(10.5, 5.5, -7.0, 4, 4, (0, -1, 0), 90, (1.0, 0.8, 0.55))


def treppenhaus():
    with ding('stena'):
        kiste('do_putz', 6.0, 0, -18.3, 14.7, 5.2, -18.0, r=0)
    for z1, z2 in ((-18.0, -16.0), (-14.8, -12.3)):
        with ding('stena'):
            kiste('do_putz', 10.0, 0, z1, 10.25, 5.0, z2, r=0)
    with ding('stena', frei=True):
        kiste('do_putz', 10.0, 2.2, -16.0, 10.25, 5.0, -14.8, r=0)
    with ding('potolok', frei=True):
        kiste('do_grau', 6.0, 5.0, -18.0, 10.0, 5.15, -12.3, r=0)
    for i in range(12):
        x = 9.3 - i * 0.27
        with ding('lestnitsa', frei=i > 0):
            kiste('do_granit', x - 0.27, 0, -18.0, x, 0.2 + i * 0.2, -16.7, r=0.012)
    with ding('perila', frei=True):
        rohr('do_eisen', [(9.3, 1.1, -16.72), (6.06, 3.5, -16.72)], 0.035, seg=8)
        for i in range(0, 12, 2):
            x = 9.15 - i * 0.27
            rohr('do_eisen', [(x, 0.2 + i * 0.2, -16.72), (x, 1.2 + i * 0.2, -16.72)], 0.018, seg=6)
    schild('tablichka', 's_naverh', 'O', -15.9, -15.0, 1.5, 2.1, 6.0)
    with ding('kamorka', frei=True):
        kiste('do_holz', 10.0, 0, -16.06, 10.27, 2.26, -15.98, r=0.01); kiste('do_holz', 10.0, 0, -14.82, 10.27, 2.26, -14.74, r=0.01); kiste('do_holz', 10.0, 2.18, -16.06, 10.27, 2.3, -14.74, r=0.01)
    with ding('lampa', frei=True):
        rohr('do_eisen', [(8.0, 5.0, -14.4), (8.0, 3.4, -14.4)], 0.01, seg=5); kugel('h_schirm', 0.13, 8.0, 3.3, -14.4)
    flaechenlicht(8.0, 3.1, -14.4, 0.5, 0.5, (0, -1, 0), 75, (1.0, 0.8, 0.55))


def kamorka():
    for wand, a1, a2, e in (('S', 10.25, 14.7, -18.0), ('N', 10.25, 14.7, -12.3), ('W', -18.0, -12.3, 14.7), ('O', -18.0, -16.06, 10.25), ('O', -14.74, -12.3, 10.25)):
        with ding('oboi', frei=True):
            n = max(1, round((a2 - a1) / 1.4))
            for i in range(n):
                q('oboi', wand, a1 + i * (a2 - a1) / n, a1 + (i + 1) * (a2 - a1) / n, 0.0, 2.6, e, 0.006)
    with ding('stena'):
        kiste('do_putz', 14.7, 0, -18.0, 15.0, 5.0, -12.3, r=0)
    with ding('potolok', frei=True):
        kiste('do_grau', 10.25, 2.6, -18.0, 14.7, 2.75, -12.3, r=0)
    with ding('okno', frei=True):
        q('fenster_hell', 'S', 12.7, 13.5, 1.3, 2.3, -18.0, 0.016)
    flaechenlicht(13.1, 1.8, -17.85, 0.8, 1.0, (-0.35, -0.35, 1), 45, (1.0, 0.72, 0.48))          # Abendrot durchs Fenster
    with ding('divan'):
        kiste('do_stoff_gruen', 10.35, 0.12, -17.95, 12.35, 0.46, -17.1, r=0.07); kiste('do_stoff_gruen', 10.35, 0.4, -17.95, 12.35, 0.92, -17.72, r=0.07)
        for x in (10.45, 12.25):
            for z in (-17.85, -17.2):
                zylinder('do_holz', 0.035, 0.12, x, 0, z, 6)
    with ding('podushka', frei=True):
        kiste('do_leinen', 10.45, 0.46, -17.7, 10.95, 0.62, -17.18, r=0.08)
    with ding('stol'):
        kiste('do_holz', 13.2, 0.72, -14.4, 14.6, 0.77, -13.4, r=0.012)
        for x in (13.26, 14.52):
            for z in (-14.34, -13.46):
                kiste('do_holz', x, 0, z, x + 0.06, 0.72, z + 0.06, r=0.006)
    kit.stuhl('do_holz', 12.8, -13.9, 90, sitz='do_stroh')
    with ding('svecha', frei=True):
        dreh('do_kupfer', [(0.09, 0), (0.09, 0.015), (0.02, 0.03), (0.02, 0.06)], 14.3, 0.774, -14.15, 12)
        zylinder('do_leinen', 0.018, 0.16, 14.3, 0.834, -14.15, 8); kugel('h_schirm', 0.022, 14.3, 1.03, -14.15, 1.8, seg=8)
    flaechenlicht(14.2, 1.15, -14.15, 0.1, 0.1, (-1, 0, 0), 22, (1.0, 0.68, 0.34))
    with ding('kniga', frei=True):
        kiste('do_stoff_rot', 13.45, 0.774, -13.75, 13.8, 0.84, -13.5, r=0.008)
    with ding('bumaga', frei=True):
        bild('zettel', (13.65, 0.776, -14.0), (13.95, 0.776, -14.0), (13.95, 0.776, -14.36), (13.65, 0.776, -14.36))
    with ding('polka', frei=True):
        kiste('do_holz', 12.55, 0.88, -18.0, 13.25, 0.93, -17.6, r=0.008)
    with ding('shlyapa', frei=True):
        dreh('do_schwarz', [(0.24, 0), (0.24, 0.02), (0.13, 0.03), (0.12, 0.22), (0.0, 0.24)], 12.9, 0.93, -17.82, 16)
    with ding('sunduk'):
        kiste('do_ocker', 13.3, 0, -17.95, 14.6, 0.55, -17.3, r=0.1); kiste('do_eisen', 13.6, 0.0, -17.31, 13.7, 0.57, -17.28, r=0); kiste('do_eisen', 14.2, 0.0, -17.31, 14.3, 0.57, -17.28, r=0)
    flaechenlicht(12.4, 2.55, -15.0, 2.0, 2.0, (0, -1, 0), 120, (1.0, 0.86, 0.66))


def pferd(x, z):
    """Zugpferd, schaut nach Westen (-x)."""
    m = 'do_fell'
    with ding('loshad'):
        schlauch(m, [(x + 0.85, 1.15, z, 0.16), (x + 0.6, 1.18, z, 0.34), (x + 0.1, 1.12, z, 0.31), (x - 0.4, 1.18, z, 0.34), (x - 0.62, 1.22, z, 0.14)], seg=12)
        schlauch(m, [(x - 0.4, 1.28, z, 0.24), (x - 0.72, 1.65, z, 0.15), (x - 0.9, 1.84, z, 0.11)], seg=10)
        schlauch(m, [(x - 0.84, 1.9, z, 0.13), (x - 1.05, 1.72, z, 0.1), (x - 1.24, 1.48, z, 0.07), (x - 1.3, 1.42, z, 0.03)], seg=10)
        for s in (-0.08, 0.08):
            schlauch(m, [(x - 0.83, 1.96, z + s, 0.045), (x - 0.82, 2.1, z + s, 0.004)], seg=6)
            for dx in (-0.45, 0.62):
                schlauch(m, [(x + dx, 1.05, z + s * 2, 0.12), (x + dx + 0.04, 0.55, z + s * 2, 0.065), (x + dx - 0.02, 0.1, z + s * 2, 0.05)], seg=8)
                schlauch('do_schwarz', [(x + dx - 0.02, 0.11, z + s * 2, 0.055), (x + dx - 0.04, 0.005, z + s * 2, 0.085)], seg=8)
        for i in range(8):
            f = i / 7
            schlauch('do_schwarz', [(x - 0.85 + 0.5 * f, 1.98 - 0.52 * f, z, 0.05), (x - 0.7 + 0.5 * f, 1.82 - 0.55 * f, z + 0.14, 0.006)], seg=5)
        schlauch('do_schwarz', [(x + 0.9, 1.25, z, 0.06), (x + 1.08, 0.95, z, 0.1), (x + 1.05, 0.45, z, 0.01)], seg=8)


def rad(x, y, z, r):
    rohr('do_holz', [(x + r * math.cos(a / 16 * math.tau), y + r * math.sin(a / 16 * math.tau), z) for a in range(17)], 0.05, seg=6)
    for a in range(8):
        rohr('do_holz', [(x, y, z), (x + r * math.cos(a / 8 * math.tau), y + r * math.sin(a / 8 * math.tau), z)], 0.028, seg=5)


def markt():
    pferd(33.6, -9.0)
    with ding('telega'):
        kiste('do_holz', 34.9, 0.66, -9.65, 37.4, 0.76, -8.35, r=0.02)
        for z in (-9.65, -8.41):
            kiste('do_holz', 34.9, 0.76, z, 37.4, 1.08, z + 0.06, r=0.01)
        for z in (-9.35, -8.65):
            rohr('do_holz', [(35.0, 0.72, z), (33.2, 1.0, z)], 0.04, seg=6)
    with ding('koleso', frei=True):
        for x in (35.4, 36.9):
            for z in (-9.78, -8.22):
                rad(x, 0.52, z, 0.5)
    with ding('seno', frei=True):
        for dx, dy, dz, r in ((35.5, 1.05, -9.0, 0.55), (36.2, 1.18, -9.05, 0.65), (36.9, 1.05, -8.95, 0.52), (36.0, 1.55, -9.0, 0.42)):
            kugel('do_stroh', r, dx, dy, dz, 0.75, seg=12)
    for i, (x, z, m) in enumerate(((26.0, -13.2, 'do_stoff_rot'), (30.6, -13.2, 'do_stoff_gruen'), (28.0, -3.6, 'do_leinen'))):
        with ding('prilavok'):
            kiste('do_holz', x - 1.2, 0, z - 0.45, x + 1.2, 0.86, z + 0.45, r=0.025)
        with ding('naves', frei=True):
            for dx in (-1.25, 1.25):
                zylinder('do_holz', 0.035, 2.35, x + dx, 0, z - 0.5, 8)
            kiste(m, x - 1.45, 2.32, z - 0.75, x + 1.45, 2.4, z + 0.6, r=0.02)
        if i == 0:
            with ding('khleb', frei=True):
                for k in range(5):
                    kugel('do_brot', 0.19, x - 0.8 + k * 0.4, 0.95, z + 0.1, 0.55, seg=10)
        elif i == 1:
            with ding('ryba', frei=True):
                for k in range(7):
                    u = x - 0.9 + k * 0.3
                    schlauch('do_fisch', [(u, 0.9, z - 0.25, 0.01), (u, 0.91, z - 0.02, 0.075), (u, 0.9, z + 0.24, 0.02), (u, 0.9, z + 0.33, 0.05)], seg=8, flach=0.6)
        else:
            with ding('kapusta', frei=True):
                for k in range(6):
                    kugel('do_kohl', 0.17, x - 0.9 + k * 0.33, 1.02, z, seg=10)
            with ding('vesy', frei=True):
                dreh('do_kupfer', [(0.12, 0), (0.03, 0.05), (0.02, 0.32)], x + 1.0, 0.86, z - 0.15, 10); rohr('do_kupfer', [(x + 0.75, 1.18, z - 0.15), (x + 1.25, 1.18, z - 0.15)], 0.015, seg=6)
                for s in (-0.25, 0.25):
                    zylinder('do_kupfer', 0.1, 0.02, x + 1.0 + s, 1.07, z - 0.15, 12)
    with ding('samovar', frei=True):
        dreh('do_kupfer', [(0.1, 0), (0.06, 0.07), (0.17, 0.14), (0.19, 0.38), (0.1, 0.48), (0.05, 0.52), (0.08, 0.58), (0.0, 0.62)], 27.05, 0.864, -13.0, 16)
    for x, z in ((24.0, -12.0), (32.3, -13.6), (32.9, -13.0)):
        with ding('bochka'):
            dreh('do_holz', [(0.3, 0), (0.39, 0.4), (0.3, 0.8), (0.0, 0.8)], x, 0, z, 14)
    for x, z in ((29.6, -4.2), (30.1, -3.6)):
        with ding('korzina'):
            dreh('do_stroh', [(0.2, 0), (0.3, 0.34), (0.26, 0.34), (0.18, 0.05), (0.0, 0.05)], x, 0, z, 12)
    for x, z in ((24.4, -6.0), (37.8, -3.0), (23.4, -15.6), (37.6, -15.4), (22.4, -3.0), (16.0, -13.0), (16.0, -3.0), (13.0, -10.8)):
        laterne(x, z)
    with ding('stend'):
        for s in (-0.62, 0.62):
            zylinder('do_eisen', 0.04, 2.3, 23.9 + 0.0 + s, 0, -9.0, 8)
        kiste('do_eisen', 23.25, 0.55, -9.02, 24.55, 2.32, -8.98, r=0.01)
        q('stend', 'N', 23.3, 24.5, 0.6, 2.25, -9.02, 0.008); q('stend', 'S', 23.3, 24.5, 0.6, 2.25, -8.98, 0.008)
    with ding('skameyka'):
        for i in range(3):
            kiste('do_holz', 24.2, 0.44, -16.2 + i * 0.14, 26.0, 0.48, -16.09 + i * 0.14, r=0.008)
        for x in (24.35, 25.85):
            kiste('do_eisen', x - 0.03, 0, -16.25, x + 0.03, 0.44, -15.8, r=0.008)
    for x, z in ((26.6, -7.0), (27.2, -7.5), (25.9, -7.7)):
        with ding('golub', frei=True):
            kugel('do_grau', 0.09, x, 0.14, z, 0.8, seg=8); kugel('do_grau', 0.05, x + 0.08, 0.23, z, seg=8)


def bau():
    stoffe.alles(); tafel('dostoevskiy'); stoffe_do(); draussen(B, T, 30)
    boden(); kanal(); haeuser(); hof(); treppenhaus(); kamorka(); markt()
    for x1, z1, x2, z2 in ((-8, -40, -7, 12), (50, -40, 51, 12), (-8, -40, 51, -39), (-8, 11, 51, 12)):
        zone('nebo', x1, 0, z1, x2, 40, z2)
    zone('nebo', -8, 39, -40, 51, 41, 12)
    w.sonne((0.8, -0.3, -0.45), 1.8, (1.0, 0.62, 0.42))
