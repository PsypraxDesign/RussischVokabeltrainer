"""Poliklinik (Modul poliklinika), 9,2 × 5,4 m: links Anmeldung und Wartezimmer, hinter der Trennwand (x = 5,5) das Sprechzimmer mit Körpertafel."""
import math

import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, gruppe, kiste, kugel, material, rohr, schlauch, stuhl, topfpflanze, zylinder, dreh

AUGEN = [(0.4, -5.1, 5.1, -0.3), (5.9, -5.1, 8.9, -0.3), (5.1, -2.1, 5.9, -1.3)]
RASTER = 0.42
MITTEL = 0.64
WELT = (0.07, 0.075, 0.08)
FLAECHEN = kit.flaechen_json
B, T, H = 9.2, 5.4, 2.8
TX = 5.5                                                                             # Trennwand

# Standplätze, von denen man die Dinge sieht (je Bereich, damit niemand durch die Wand schauen muss)
ANM, WART, SPR, TAFEL = (2.0, -2.5), (2.4, -2.0), (6.9, -2.2), (6.9, -3.6)


def bau():
    stoffe.alles(); kit.tafel('poliklinika')
    material('pl_wand', '#dbeae6', 'korn', 0.5, glanz=0.08, rau=0.85)
    material('pl_boden', '#d9d3c4', 'bodenfliese', 0.9, glanz=0.55, rau=0.25, laengs=False)
    material('pl_haut', '#e7b393', glanz=0.12, rau=0.7)
    material('pl_haar', '#6a4430', glanz=0.15, rau=0.7)
    material('pl_herz', '#c8363a', glanz=0.3, rau=0.45)
    material('pl_lippe', '#b96058', glanz=0.3, rau=0.45)
    material('pl_bahile', '#3f7fc4', glanz=0.7, rau=0.25)
    r = Raum(B, T, H, waende='pl_wand', boden='pl_boden', fenster=[('W', -4.6, -3.5, 0.95, 2.2), ('O', -2.05, -0.95, 0.95, 2.2)],
             tueren=[('S', 3.9, 4.9, 2.1)], aussicht='strasse')
    r.heizung('W', -4.45, -3.65); r.heizung('O', -1.95, -1.05)
    r.schalter('S', 5.15); r.steckdose('N', 8.7); r.steckdose('W', -0.95)
    trennwand(r)
    anmeldung(r); wartezimmer(r); sprechzimmer(r); koerpertafel()
    for x in (2.7, 7.3):
        kit.deckenlampe(x, -2.6, H, r=0.3, art='flach', watt=38, farbe=(1.0, 0.96, 0.9))
    aufhellung(r, 36)


def trennwand(r):
    for z1, z2 in ((-T, -2.3), (-1.1, 0.0)):
        with ding('stena', von=None):
            kiste('pl_wand', TX - 0.05, 0, z1 + 0.002, TX + 0.05, H - 0.002, z2 - 0.002, r=0.004)
        for x in (TX - 0.062, TX + 0.05):
            with ding('plintus', von=(x + (-1.0 if x < TX else 1.0), -3.0), frei=True):
                kiste('h_lack', x, 0, z1 + 0.02, x + 0.012, 0.09, z2 - 0.02, r=0)
    with ding('stena', frei=True):
        kiste('pl_wand', TX - 0.05, 2.15, -2.3, TX + 0.05, H - 0.002, -1.1, r=0.004)
    with ding('dver', von=(4.3, -1.7), frei=True):                                    # Türrahmen zum Sprechzimmer
        for z in (-2.32, -1.14):
            kiste('h_lack', TX - 0.07, 0, z, TX + 0.07, 2.15, z + 0.06, r=0.006)
        kiste('h_lack', TX - 0.07, 2.13, -2.32, TX + 0.07, 2.2, -1.08, r=0.006)
    with ding('tablichka', von=(4.0, -2.6), frei=True):
        kiste('h_lack', TX - 0.064, 1.4, -2.92, TX - 0.05, 1.82, -2.4, r=0.004)
        bild('schild_kab', (TX - 0.066, 1.43, -2.9), (TX - 0.066, 1.43, -2.42), (TX - 0.066, 1.79, -2.42), (TX - 0.066, 1.79, -2.9))


def nord(feld, x1, x2, y1, y2, z=-T + 0.02, mat='w_bilder'):
    bild(feld, (x1, y1, z), (x2, y1, z), (x2, y2, z), (x1, y2, z), mat=mat)


def west(feld, z1, z2, y1, y2, x=0.02):
    bild(feld, (x, y1, z2), (x, y1, z1), (x, y2, z1), (x, y2, z2))


def anmeldung(r):
    with ding('registratura', von=ANM, frei=True):                                    # Schild über dem Tresen
        kiste('h_petrol', 0.85, 2.3, -T + 0.001, 2.75, 2.6, -T + 0.018, r=0.004)
        nord('schild_reg', 0.88, 2.72, 2.32, 2.58)
    with ding('registratura', von=ANM):                                               # Tresen
        kiste('h_eiche', 0.6, 0, -4.3, 3.05, 1.06, -3.9, r=0.012)
        for x in (0.72, 1.52, 2.32):
            kiste('h_weissholz', x, 0.14, -3.902, x + 0.62, 0.92, -3.882, r=0.008)
        kiste('h_holz', 0.55, 1.06, -4.38, 3.1, 1.11, -3.82, r=0.012)
    with ding('polis', von=ANM, frei=True, plus=0.02):
        kiste('h_lack', 1.42, 1.111, -4.08, 1.62, 1.118, -3.945, r=0)
        bild('polis', (1.425, 1.12, -3.95), (1.615, 1.12, -3.95), (1.615, 1.12, -4.075), (1.425, 1.12, -4.075), mat='w_glasur')
    with ding('medkarta', von=ANM, frei=True, plus=0.015):
        kiste('h_karton', 2.3, 1.111, -4.2, 2.62, 1.15, -3.9, r=0.004)
        bild('karte', (2.32, 1.152, -3.92), (2.6, 1.152, -3.92), (2.6, 1.152, -4.19), (2.32, 1.152, -4.19))
    with ding('ruchka', von=ANM, frei=True):
        rohr('h_blau', [(1.9, 1.118, -3.93), (2.04, 1.118, -4.0)], 0.007, seg=8); kugel('chrom', 0.008, 1.9, 1.118, -3.93, seg=8, ringe=5)
    with ding('pechat', von=ANM, frei=True):
        zylinder('h_holz_dunkel', 0.035, 0.025, 2.85, 1.11, -4.0, 16); zylinder('h_rot', 0.014, 0.05, 2.85, 1.135, -4.0, 10); kugel('h_holz_dunkel', 0.026, 2.85, 1.2, -4.0, seg=10, ringe=6)
    with ding('kompyuter', von=ANM, frei=True):                                       # Bildschirm der Anmeldung, Rückseite zum Besucher
        kiste('dunkel', 0.72, 1.111, -4.2, 0.92, 1.125, -4.06, r=0.004); rohr('dunkel', [(0.82, 1.12, -4.13), (0.82, 1.2, -4.13)], 0.015)
        kiste('h_grau', 0.6, 1.17, -4.16, 1.06, 1.46, -4.12, r=0.01)
        bild('bildschirm', (1.04, 1.19, -4.162), (0.62, 1.19, -4.162), (0.62, 1.44, -4.162), (1.04, 1.44, -4.162), mat='w_glasur')
    with ding('stellazh', von=ANM):                                                      # Aktenregal in der Ecke
        kiste('h_weissholz', 0.05, 0, -T + 0.002, 0.08, 1.95, -5.06, r=0); kiste('h_weissholz', 0.9, 0, -T + 0.002, 0.93, 1.95, -5.06, r=0)
        for y in (0.08, 0.5, 0.92, 1.34, 1.76):
            kiste('h_weissholz', 0.081, y, -T + 0.003, 0.899, y + 0.025, -5.07, r=0)
    for y in (0.105, 0.525, 0.945, 1.365):
        with ding('stellazh', von=ANM, frei=True):
            x = 0.11
            for i in range(11):
                br = (0.045, 0.062, 0.05)[(i + int(y * 10)) % 3]
                if x + br > 0.88:
                    break
                kiste(('h_buch_blau', 'h_karton', 'h_buch_gruen', 'h_papier')[(i * 3 + int(y * 7)) % 4], x, y, -5.34, x + br - 0.006, y + 0.3 + (i % 3) * 0.02, -5.1, r=0.003)
                x += br + 0.008
    with ding('kalendar', von=ANM, frei=True):
        kiste('h_papier', 3.02, 1.5, -T + 0.001, 3.34, 1.94, -T + 0.012, r=0); nord('kalender', 3.03, 3.33, 1.51, 1.93)
    with ding('chasy', von=ANM, frei=True):
        dreh('h_lack', [(0.19, 0), (0.2, 0.02), (0.19, 0.035)], 3.8, 0, 0, 28)
        w.TEILE[-1].data.transform(_liegend(3.8, 2.3, -T + 0.004))
        nord('uhr', 3.64, 3.96, 2.14, 2.46, z=-T + 0.045)
    with ding('tablo', von=(4.2, -3.3), frei=True):
        kiste('dunkel', 4.2, 1.72, -T + 0.001, 5.0, 2.24, -T + 0.04, r=0.008)
        nord('tablo', 4.23, 4.97, 1.75, 2.21, z=-T + 0.043, mat='w_glasur')


def _liegend(x, y, z):
    from mathutils import Matrix
    return Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Translation(-w.P(x, 0, 0))


def wartezimmer(r):
    bank('z', 0.08, -3.25, -1.45, (1.7, -2.3))
    bank('x', -0.55, 0.85, 2.55, (1.9, -1.8))
    with ding('mishka', von=(2.0, -1.5), frei=True):                                  # Teddy auf der Südbank
        x, z = 2.3, -0.3
        kugel('h_fell', 0.085, x, 0.55, z, sy=1.15, seg=14, ringe=9); kugel('h_fell', 0.065, x, 0.69, z - 0.01, seg=14, ringe=9)
        for d in (-0.05, 0.05):
            kugel('h_fell', 0.025, x + d, 0.75, z - 0.01, seg=8, ringe=6); schlauch('h_fell', [(x + d, 0.49, z - 0.04, 0.035), (x + d * 1.5, 0.49, z - 0.15, 0.03)], seg=8)
            schlauch('h_fell', [(x + d * 1.4, 0.6, z, 0.028), (x + d * 2.4, 0.53, z - 0.05, 0.024)], seg=8)
            kugel('dunkel', 0.008, x + d * 0.45, 0.705, z - 0.071, seg=6, ringe=4)
        kugel('h_creme', 0.028, x, 0.672, z - 0.062, seg=8, ringe=5); kugel('dunkel', 0.008, x, 0.682, z - 0.09, seg=6, ringe=4)
    for z, feld in ((-3.0, 'plakat1'), (-2.25, 'plakat2')):
        with ding('plakat', von=WART, frei=True):
            kiste('h_lack', 0.001, 1.31, z - 0.02, 0.012, 2.19, z + 0.6, r=0); west(feld, z, z + 0.58, 1.33, 2.17, x=0.014)
    with ding('plakat', von=(1.6, -1.8), frei=True):
        kiste('h_lack', 1.3, 1.29, -0.012, 1.92, 2.11, -0.001, r=0)
        bild('plakat3', (1.9, 1.31, -0.014), (1.32, 1.31, -0.014), (1.32, 2.09, -0.014), (1.9, 2.09, -0.014))
    r.bild('birken', 'S', 2.7, 1.72, 0.78, 0.55)
    with ding('veshalka', von=(1.2, -0.9), frei=True):
        kiste('h_holz', 0.001, 1.6, -0.98, 0.03, 1.72, -0.12, r=0.005)
        for z in (-0.88, -0.66, -0.44, -0.22):
            rohr('messing', [(0.03, 1.66, z), (0.09, 1.66, z), (0.11, 1.71, z)], 0.008, seg=6, rund=0.02)
    with ding('kurtka', von=(1.2, -0.9), frei=True):
        schlauch('h_rost', [(0.11, 1.68, -0.6, 0.03), (0.13, 1.54, -0.6, 0.13), (0.13, 1.25, -0.6, 0.14), (0.13, 0.92, -0.6, 0.15)], seg=12, flach=1.0)
        for d in (-0.15, 0.15):
            schlauch('h_rost', [(0.12, 1.5, -0.6 + d * 0.7, 0.06), (0.13, 1.2, -0.6 + d, 0.05), (0.13, 0.98, -0.6 + d * 1.1, 0.038)], seg=8)
    with ding('ognetushitel', von=(1.4, -1.2), frei=True):
        zylinder('h_rot', 0.075, 0.42, 0.1, 0.75, -1.2, 18, fase=0.04); zylinder('dunkel', 0.03, 0.06, 0.1, 1.17, -1.2, 10)
        rohr('dunkel', [(0.1, 1.23, -1.2), (0.18, 1.23, -1.2), (0.2, 1.05, -1.15)], 0.012, seg=6, rund=0.03)
    with ding('bahily', von=(3.4, -1.3)):                                             # Kiste mit Überschuhen neben der Tür
        dreh('h_korb', [(0.19, 0), (0.22, 0.42), (0.235, 0.46), (0.21, 0.46), (0.195, 0.3), (0, 0.29)], 3.45, 0, -0.34, 20)
        for i, (dx, dz) in enumerate(((-0.09, 0.02), (0.07, -0.07), (0.05, 0.08), (-0.02, -0.09), (0.0, 0.0))):
            kugel('pl_bahile', 0.075, 3.45 + dx, 0.39 + 0.012 * i, -0.34 + dz, sy=0.55, seg=10, ringe=6)
    with ding('bahily', von=(3.4, -1.3), frei=True):
        kiste('h_lack', 3.08, 1.18, -0.012, 3.82, 1.42, -0.001, r=0)
        bild('bahily_schild', (3.8, 1.19, -0.014), (3.1, 1.19, -0.014), (3.1, 1.41, -0.014), (3.8, 1.41, -0.014))
    with ding('terminal', von=(4.4, -1.5)):                                           # Automat für die Nummern
        kiste('h_grau', 5.08, 0, -0.62, 5.42, 1.28, -0.2, r=0.02, seg=2)
        kiste('dunkel', 5.066, 0.92, -0.57, 5.082, 1.24, -0.25, r=0)
        bild('automat', (5.064, 0.93, -0.56), (5.064, 0.93, -0.26), (5.064, 1.23, -0.26), (5.064, 1.23, -0.56), mat='w_glasur')
    with ding('talon', von=(4.4, -1.5), frei=True, plus=0.015):
        kiste('dunkel', 5.062, 0.8, -0.49, 5.082, 0.825, -0.33, r=0)
        bild('talon_druck', (5.02, 0.68, -0.465), (5.02, 0.68, -0.355), (5.062, 0.812, -0.355), (5.062, 0.812, -0.465))
    with ding('kuler', von=(4.6, -3.7)):
        kiste('h_lack', 4.9, 0, -5.32, 5.24, 0.98, -4.98, r=0.02, seg=2); kiste('h_grau', 4.93, 0.74, -4.985, 5.21, 0.9, -4.965, r=0.004)
        zylinder('glas_blau', 0.13, 0.38, 5.07, 0.98, -5.15, 20, fase=0.05); zylinder('glas_blau', 0.04, 0.05, 5.07, 1.36, -5.15, 10)
        for x, m in ((5.0, 'h_blau'), (5.14, 'h_rot')):
            kiste(m, x - 0.015, 0.86, -4.975, x + 0.015, 0.89, -4.95, r=0.004)
    with ding('stakanchik', von=(4.6, -3.7), frei=True):
        dreh('h_papier', [(0.024, 0), (0.033, 0.085), (0.03, 0.085), (0.022, 0.006), (0, 0.006)], 5.07, 0.76, -4.93, 14)
    with ding('urna', von=(4.3, -3.6)):
        dreh('stahl', [(0.12, 0), (0.135, 0.34), (0.142, 0.36), (0.12, 0.36), (0.11, 0.05), (0, 0.05)], 4.55, 0, -5.18, 20)
    topfpflanze(3.5, 0, -5.12, 0.85, wort='tsvetok', art='baum', r=0.14, von=(3.3, -3.6), frei=False)


def bank(achse, lage, a1, a2, von):
    """Wartebank mit drei Sitzen; achse 'z' = steht an der Westwand (lage = x der Rückseite), 'x' = an der Südwand (lage = z der Vorderkante)."""
    def q(mat, u1, y1, v1, u2, y2, v2, **kw):                                          # u = entlang der Bank, v = Tiefe ab Wand
        if achse == 'z':
            return kiste(mat, lage + v1, y1, u1, lage + v2, y2, u2, **kw)
        return kiste(mat, u1, y1, -0.05 - v2, u2, y2, -0.05 - v1, **kw)
    n = 3
    br = (a2 - a1) / n
    with ding('skameyka', von=von):
        for u in (a1 + 0.08, a2 - 0.12):
            q('stahl', u, 0, 0.08, u + 0.04, 0.39, 0.44, r=0.004)
        q('stahl', a1, 0.36, 0.1, a2, 0.4, 0.42, r=0.004)
        for i in range(n):
            q('h_petrol', a1 + i * br + 0.015, 0.4, 0.04, a1 + (i + 1) * br - 0.015, 0.46, 0.5, r=0.025, seg=2)
    with ding('skameyka', von=von, frei=True):
        for i in range(n):
            q('h_petrol', a1 + i * br + 0.03, 0.55, 0.0, a1 + (i + 1) * br - 0.03, 0.92, 0.07, r=0.022, seg=2)
        for u in (a1 + 0.3, a2 - 0.34):
            q('stahl', u, 0.4, 0.02, u + 0.04, 0.6, 0.05, r=0)


def sprechzimmer(r):
    with ding('stol', von=(7.2, -3.0)):
        kiste('h_eiche', 7.95, 0.72, -4.7, 8.6, 0.76, -3.3, r=0.01, seg=2)
        kiste('h_weissholz', 7.98, 0, -4.68, 8.55, 0.72, -4.28, r=0.008); kiste('h_weissholz', 7.98, 0, -3.37, 8.55, 0.72, -3.33, r=0.004)
        for y in (0.08, 0.3, 0.52):
            kiste('h_eiche', 7.965, y, -4.66, 7.982, y + 0.18, -4.3, r=0.004); rohr('chrom', [(7.95, y + 0.1, -4.54), (7.95, y + 0.1, -4.42)], 0.007, seg=6)
    with ding('kompyuter', von=(7.2, -3.0), frei=True):
        kiste('dunkel', 8.22, 0.761, -4.55, 8.42, 0.775, -4.38, r=0.004); rohr('dunkel', [(8.32, 0.77, -4.47), (8.32, 0.86, -4.47)], 0.015)
        with gruppe((8.32, 0, -4.47), -38):                                           # schräg: die Ärztin und der Besucher sehen ihn
            kiste('h_grau', 8.1, 0.84, -4.5, 8.54, 1.13, -4.46, r=0.01)
            bild('bildschirm', (8.12, 0.855, -4.458), (8.52, 0.855, -4.458), (8.52, 1.115, -4.458), (8.12, 1.115, -4.458), mat='w_glasur')
    with ding('retsept', von=(7.2, -3.0), frei=True, plus=0.015):
        bild('retsept', (8.0, 0.764, -3.82), (8.19, 0.764, -3.82), (8.19, 0.764, -4.06), (8.0, 0.764, -4.06))
    with ding('bolnichnyy', von=(7.2, -3.0), frei=True, plus=0.015):
        bild('bolnichnyy', (8.0, 0.766, -3.48), (8.19, 0.766, -3.48), (8.19, 0.766, -3.72), (8.0, 0.766, -3.72))
    with ding('tonometr', von=(7.2, -3.0), frei=True):
        kiste('h_lack', 8.34, 0.761, -3.66, 8.48, 0.81, -3.5, r=0.012); kiste('dunkel', 8.335, 0.775, -3.63, 8.343, 0.8, -3.53, r=0)
        schlauch('h_blau', [(8.3, 0.79, -3.8, 0.028), (8.42, 0.8, -3.84, 0.034), (8.52, 0.79, -3.76, 0.028)], seg=10, flach=0.7)
        rohr('dunkel', [(8.4, 0.79, -3.64), (8.33, 0.772, -3.72), (8.38, 0.79, -3.82)], 0.005, seg=5, rund=0.03)
    with ding('fonendoskop', von=(7.2, -3.0), frei=True):
        rohr('dunkel', [(8.2 + 0.075 * math.cos(a), 0.772, -4.17 + 0.075 * math.sin(a)) for a in [i * 0.55 for i in range(11)]] + [(8.11, 0.772, -4.14)], 0.008, seg=6)
        zylinder('chrom', 0.026, 0.02, 8.1, 0.761, -4.14, 16); rohr('chrom', [(8.27, 0.775, -4.2), (8.33, 0.775, -4.28)], 0.006, seg=6)
    with ding('gradusnik', von=(7.2, -3.0), frei=True, plus=0.015):
        rohr('weiss', [(8.04, 0.772, -4.22), (8.16, 0.772, -4.34)], 0.011, seg=8); kugel('chrom', 0.012, 8.04, 0.772, -4.22, seg=8, ringe=5); rohr('h_rot', [(8.09, 0.783, -4.27), (8.13, 0.783, -4.31)], 0.004, seg=5)
    with ding('stul', von=(7.0, -2.8)):
        stuhl_teile(7.35, -3.75, 90, 'h_blau')
    with ding('stul', von=(7.4, -3.0)):
        stuhl_teile(8.85, -4.0, -90, 'h_grau')
    with ding('vesy', von=(6.8, -2.4), frei=True):
        kiste('stahl', 5.72, 0.002, -2.92, 6.12, 0.05, -2.52, r=0.012); kiste('dunkel', 5.76, 0.05, -2.88, 6.08, 0.058, -2.56, r=0); kiste('h_lack', 5.86, 0.056, -2.66, 5.98, 0.062, -2.59, r=0)
    with ding('rostomer', von=(6.8, -3.2), frei=True):
        kiste('h_lack', TX + 0.051, 0.001, -3.45, TX + 0.075, 2.05, -3.35, r=0.004)
        for i in range(18):
            y = 0.5 + i * 0.085
            kiste('dunkel', TX + 0.076, y, -3.44, TX + 0.078, y + 0.006, -3.44 + (0.06 if i % 2 == 0 else 0.035), r=0)
        kiste('h_petrol', TX + 0.076, 1.7, -3.46, TX + 0.22, 1.73, -3.34, r=0.006)
    with ding('plakat', von=(6.8, -4.2), frei=True):
        kiste('h_lack', TX + 0.051, 1.29, -4.62, TX + 0.062, 2.11, -4.0, r=0)
        bild('plakat1', (TX + 0.064, 1.31, -4.02), (TX + 0.064, 1.31, -4.6), (TX + 0.064, 2.09, -4.6), (TX + 0.064, 2.09, -4.02))
    with ding('shkaf', von=(7.5, -2.5)):
        kiste('h_weissholz', 8.82, 0, -3.02, 9.195, 0.85, -2.24, r=0.008)
        for z1, z2 in ((-3.0, -2.64), (-2.62, -2.26)):
            kiste('h_weissholz', 8.806, 0.08, z1, 8.822, 0.8, z2, r=0.004)
        for z in (-2.69, -2.57):
            rohr('chrom', [(8.79, 0.45, z), (8.79, 0.6, z)], 0.007, seg=6)
        for z in (-3.02, -2.27):
            kiste('h_weissholz', 8.9, 0.85, z, 9.195, 1.9, z + 0.03, r=0)
        for y in (0.85, 1.22, 1.58, 1.88):
            kiste('h_weissholz', 8.9, y, -2.99, 9.195, y + 0.022, -2.27, r=0)
    for y, saat in ((0.874, 0), (1.244, 1), (1.604, 2)):
        with ding('lekarstvo', von=(7.5, -2.5), frei=True):
            z = -2.94
            for i in range(6):
                k = (i + saat) % 4
                if k == 2:
                    dreh('glas_braun', [(0.038, 0), (0.038, 0.12), (0.016, 0.145), (0.016, 0.17)], 9.0, y, z + 0.035, 12); zylinder('h_lack', 0.019, 0.02, 9.0, y + 0.17, z + 0.035, 10)
                else:
                    kiste(('h_lack', 'h_blau', 'h_rot', 'h_gruen')[(k + i) % 4], 8.95, y, z, 9.06, y + 0.1 + 0.02 * k, z + 0.08, r=0.004)
                z += 0.115
    with ding('kushetka', von=(7.4, -1.9)):
        w.polster('h_petrol', 6.62, 0.42, -0.74, 8.4, 0.55, -0.1, r=0.04, ohne=())
        for x in (6.68, 8.3):
            for z in (-0.68, -0.2):
                rohr('chrom', [(x, 0, z), (x, 0.43, z)], 0.022, seg=10)
        rohr('chrom', [(6.68, 0.2, -0.44), (8.3, 0.2, -0.44)], 0.014)
    with ding('kushetka', von=(7.4, -1.9), frei=True):
        w.polster('h_waesche', 8.02, 0.53, -0.66, 8.36, 0.63, -0.18, r=0.045)
    with ding('shirma', von=(7.3, -1.9)):
        x = 6.4
        for z1, z2 in ((-1.02, -0.57), (-0.52, -0.08)):
            for z in (z1, z2):
                rohr('chrom', [(x, 0, z), (x, 1.75, z)], 0.014, seg=8)
            rohr('chrom', [(x, 1.742, z1), (x, 1.742, z2)], 0.012, seg=6); rohr('chrom', [(x, 0.25, z1), (x, 0.25, z2)], 0.012, seg=6)
            w.vorhang('h_blau', z1 + 0.02, z2 - 0.02, 0.28, 1.72, x, tiefe=0.03, falten=4, ebene='z')
    with ding('rakovina', von=(6.8, -1.2)):
        x = TX + 0.05
        dreh('porzellan', [(0.07, 0), (0.2, 0.1), (0.23, 0.14), (0.2, 0.14), (0.17, 0.1), (0.03, 0.06), (0, 0.06)], x + 0.24, 0.72, -0.68, 20)
        rohr('porzellan', [(x + 0.2, 0.02, -0.68), (x + 0.2, 0.74, -0.68)], 0.055, seg=12)
        kiste('porzellan', x + 0.002, 0.76, -0.86, x + 0.14, 0.855, -0.5, r=0.02)
        rohr('chrom', [(x + 0.06, 0.855, -0.68), (x + 0.06, 1.02, -0.68), (x + 0.19, 1.0, -0.68)], 0.013, seg=8, rund=0.04)
    with ding('mylo', von=(6.8, -1.2), frei=True):
        kiste('h_rosa', TX + 0.07, 0.856, -0.56, TX + 0.13, 0.89, -0.52, r=0.012); zylinder('h_lack', 0.028, 0.1, TX + 0.1, 0.855, -0.81, 14); rohr('chrom', [(TX + 0.1, 0.955, -0.81), (TX + 0.1, 0.99, -0.81), (TX + 0.14, 0.99, -0.81)], 0.007, seg=6)
    with ding('zerkalo', von=(6.8, -1.2), frei=True):
        kiste('h_lack', TX + 0.051, 1.2, -0.92, TX + 0.068, 1.78, -0.44, r=0.006); kiste('spiegel', TX + 0.066, 1.24, -0.88, TX + 0.072, 1.74, -0.48, r=0)
    with ding('polotentse', von=(6.8, -1.2), frei=True):
        rohr('chrom', [(TX + 0.05, 1.12, -0.33), (TX + 0.1, 1.12, -0.33), (TX + 0.1, 1.12, -0.12), (TX + 0.05, 1.12, -0.12)], 0.008, seg=6)
        w.polster('h_frottee', TX + 0.085, 0.68, -0.31, TX + 0.12, 1.135, -0.14, r=0.012, ohne=(), fein=2)
    with ding('khalat', von=(8.0, -1.8), frei=True):
        x = 8.82
        kiste('messing', x - 0.02, 1.78, -0.05, x + 0.02, 1.82, 0.0, r=0.005)
        schlauch('h_waesche', [(x, 1.8, -0.07, 0.03), (x, 1.66, -0.09, 0.1), (x, 1.3, -0.09, 0.12), (x, 0.9, -0.09, 0.15)], seg=14, flach=1.0)
        for d in (-0.14, 0.14):
            schlauch('h_waesche', [(x + d * 0.7, 1.64, -0.08, 0.05), (x + d, 1.3, -0.08, 0.045), (x + d * 1.1, 1.08, -0.08, 0.035)], seg=8)


def stuhl_teile(x, z, ry, sitz):
    """Praxisstuhl auf Metallbeinen; ry = Grad, bei 0 schaut der Sitzende nach Süden."""
    with gruppe((x, 0, z), ry):
        w.polster(sitz, x - 0.22, 0.42, z - 0.2, x + 0.22, 0.48, z + 0.22, r=0.025, ohne=(), fein=2)
        for dx in (-0.19, 0.19):
            rohr('chrom', [(x + dx, 0, z + 0.19), (x + dx, 0.43, z + 0.19)], 0.014, seg=8)
            rohr('chrom', [(x + dx, 0, z - 0.19), (x + dx, 0.43, z - 0.19), (x + dx, 0.9, z - 0.22)], 0.014, seg=8, rund=0.05)
        w.polster(sitz, x - 0.21, 0.66, z - 0.25, x + 0.21, 0.92, z - 0.195, r=0.022, ohne=(), fein=2)


# ------------------------------------------------------------------ Körpertafel: flaches Relief, jedes Körperteil ein eigenes Ding
Z0 = -T + 0.022


def teil(wort, mat, x1, y1, x2, y2, d=0.0, dick=0.03, r=0.03, fein=2):
    """Ein Relieffeld auf der Tafel: d = zusätzlich vor der Grundfläche."""
    w.polster(mat, x1, y1, Z0 + d, x2, y2, Z0 + d + dick, r=r, wulst=0.006, fein=fein, ohne=('-z',))


def koerpertafel():
    von = TAFEL
    with ding('plakat', von=von, frei=True, plus=0.0):
        kiste('h_petrol', 5.83, 0.4, -T + 0.001, 8.07, 2.34, -T + 0.014, r=0.004)
        nord('tafel_koerper', 5.86, 8.04, 0.43, 2.31, z=-T + 0.016)
    for cx, vorn in ((6.45, True), (7.45, False)):
        if vorn:
            with ding('golova', von=von, frei=True, plus=0.0):
                teil('golova', 'pl_haut', cx - 0.095, 1.8, cx + 0.095, 2.01, r=0.09)
                teil('golova', 'pl_haar', cx - 0.105, 1.955, cx + 0.105, 2.055, d=0.004, r=0.045)
            for s in (-1, 1):
                with ding('ukho', von=von, frei=True, plus=0.0):
                    teil('ukho', 'pl_haut', cx + s * 0.112 - 0.022, 1.862, cx + s * 0.112 + 0.022, 1.934, d=0.012, r=0.02)
                with ding('glaz', von=von, frei=True, plus=0.0):
                    teil('glaz', 'weiss', cx + s * 0.043 - 0.025, 1.9, cx + s * 0.043 + 0.025, 1.93, d=0.033, dick=0.008, r=0.012)
                    kugel('dunkel', 0.01, cx + s * 0.043, 1.915, Z0 + 0.044, seg=10, ringe=6)
            with ding('nos', von=von, frei=True, plus=0.0):
                teil('nos', 'pl_lippe' if False else 'pl_haut', cx - 0.018, 1.857, cx + 0.018, 1.9, d=0.032, dick=0.022, r=0.012)
            with ding('rot', von=von, frei=True, plus=0.008):
                teil('rot', 'pl_lippe', cx - 0.042, 1.815, cx + 0.042, 1.848, d=0.034, dick=0.014, r=0.012)
            with ding('gorlo', von=von, frei=True, plus=0.0):
                teil('gorlo', 'pl_haut', cx - 0.048, 1.722, cx + 0.048, 1.8, r=0.02)
            with ding('grud', von=von, frei=True, plus=0.0):
                teil('grud', 'pl_haut', cx - 0.14, 1.445, cx + 0.14, 1.72, r=0.045)
            with ding('serdtse', von=von, frei=True, plus=0.004):
                for dx in (-0.019, 0.019):
                    kugel('pl_herz', 0.028, cx + 0.052 + dx, 1.592, Z0 + 0.043, seg=12, ringe=8)
                schlauch('pl_herz', [(cx + 0.052, 1.592, Z0 + 0.042, 0.038), (cx + 0.045, 1.556, Z0 + 0.042, 0.022), (cx + 0.036, 1.527, Z0 + 0.042, 0.004)], seg=10, flach=1.0)
            with ding('zhivot', von=von, frei=True, plus=0.0):
                teil('zhivot', 'pl_haut', cx - 0.13, 1.2, cx + 0.13, 1.443, d=0.006, r=0.05)
                kugel('pl_lippe', 0.011, cx, 1.29, Z0 + 0.044, seg=8, ringe=5)
            for s in (-1, 1):
                with ding('plecho', von=von, frei=True, plus=0.0):
                    teil('plecho', 'h_blau', cx + min(s * 0.142, s * 0.225), 1.625, cx + max(s * 0.142, s * 0.225), 1.715, d=0.004, r=0.035)
        else:
            with ding('golova', von=von, frei=True, plus=0.0):
                teil('golova', 'pl_haar', cx - 0.1, 1.8, cx + 0.1, 2.05, r=0.09)
            with ding('sheya', von=von, frei=True, plus=0.0):
                teil('sheya', 'pl_haut', cx - 0.048, 1.722, cx + 0.048, 1.8, r=0.02)
            with ding('spina', von=von, frei=True, plus=0.0):
                teil('spina', 'pl_haut', cx - 0.14, 1.36, cx + 0.14, 1.72, r=0.045)
                for i in range(7):
                    kugel('pl_lippe', 0.008, cx, 1.4 + i * 0.045, Z0 + 0.036, seg=8, ringe=5)
            with ding('poyasnitsa', von=von, frei=True, plus=0.0):
                teil('poyasnitsa', 'h_rosa', cx - 0.125, 1.2, cx + 0.125, 1.357, d=0.004, r=0.04)
            for s in (-1, 1):
                with ding('plecho', von=von, frei=True, plus=0.0):
                    teil('plecho', 'h_blau', cx + min(s * 0.142, s * 0.225), 1.625, cx + max(s * 0.142, s * 0.225), 1.715, d=0.004, r=0.035)
        for s in (-1, 1):
            a, b = cx + s * 0.165, cx + s * 0.228
            with ding('ruka', von=von, frei=True, plus=0.0):                          # Ober- und Unterarm, Hand
                teil('ruka', 'pl_haut', min(a, b), 1.375, max(a, b), 1.622, r=0.03)
                a2, b2 = cx + s * 0.185, cx + s * 0.245
                teil('ruka', 'pl_haut', min(a2, b2), 1.11, max(a2, b2), 1.37, r=0.028)
                teil('ruka', 'pl_haut', min(a2, b2) - 0.004, 1.01, max(a2, b2) + 0.004, 1.108, r=0.025)
            if not vorn:
                with ding('lokot', von=von, frei=True, plus=0.004):
                    kugel('pl_lippe', 0.028, cx + s * 0.208, 1.37, Z0 + 0.024, seg=10, ringe=6)
        for s in (-1, 1):
            a, b = cx + s * 0.008, cx + s * 0.125
            with ding('noga', von=von, frei=True, plus=0.0):
                teil('noga', 'h_blau' if False else 'pl_haut', min(a, b), 0.9, max(a, b), 1.195, r=0.04)
                a2, b2 = cx + s * 0.018, cx + s * 0.108
                teil('noga', 'pl_haut', min(a2, b2), 0.63, max(a2, b2), 0.897, r=0.035)
            if vorn:
                with ding('koleno', von=von, frei=True, plus=0.0):
                    teil('koleno', 'h_rosa', min(a2, b2) - 0.004, 0.855, max(a2, b2) + 0.004, 0.945, d=0.02, dick=0.022, r=0.03)
            with ding('stopa', von=von, frei=True, plus=0.0):
                a3, b3 = cx + s * 0.015, cx + s * 0.155
                teil('stopa', 'pl_haut', min(a3, b3), 0.555, max(a3, b3), 0.626, d=0.004, r=0.03)
