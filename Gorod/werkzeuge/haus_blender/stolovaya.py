"""Esszimmer (Modul stolovaya), 5,0 × 4,6 m: gedeckter Festtisch in der Mitte, Büfett an der Nordwand, Fenster im Osten, Türen im Süden und Westen."""
import math

import kit
import stoffe
import werkstatt as w
from kit import Raum, aufhellung, bild, ding, dreh, dreh_bild, kiste, kugel, material, rohr, schlauch, stuhl, teppich, topfpflanze, zylinder

AUGEN = [(0.4, -4.2, 4.6, -0.3)]
RASTER = 0.42
MITTEL = 0.62
WELT = (0.06, 0.065, 0.075)
# Am gedeckten Tisch reicht ein Quader je Ding nicht (runde Teller, Kegel, schräge Ansichten): die Klickstücke folgen der Form in kleinen Zellen.
FEIN = {'tarelka', 'vilka', 'nozh', 'lozhka', 'salfetka', 'bokal', 'chashka', 'tort', 'svecha', 'frukty', 'limon', 'sakharnitsa', 'khleb', 'salat', 'grafin',
        'samovar', 'chaynik', 'varenye', 'posuda', 'lyustra'}
EXAKT = {'skatert', 'stol_obedenny'}                                          # flach und groß: genau die Außenmaße, nicht aufgedickt

TX1, TX2, TZ1, TZ2 = 1.55, 3.65, -2.9, -1.8                                  # Tischplatte
TH = 0.77                                                                    # Oberkante


def _zellen(o, kante=0.02, hoch=0.022):
    """Oberfläche eines Bauteils in Zellen abtasten → enge Quader (App-Koordinaten); gleiche Nachbarn in x werden verschmolzen."""
    zellen = {}
    pkt = [(q.x, q.z, -q.y) for q in (o.matrix_world @ v.co for v in o.data.vertices)]
    for poly in o.data.polygons:
        e = [pkt[i] for i in poly.vertices]
        for b, c in zip(e[1:], e[2:]):
            a = e[0]
            n = max(1, math.ceil(max(math.dist(a, b), math.dist(a, c), math.dist(b, c)) / 0.004))
            for i in range(n + 1):
                for j in range(n + 1 - i):
                    q = [a[k] + (b[k] - a[k]) * i / n + (c[k] - a[k]) * j / n for k in range(3)]
                    z = zellen.setdefault((round(q[2] / kante), round(q[1] / hoch), round(q[0] / kante)), [list(q), list(q)])
                    z[0] = [min(u, v) for u, v in zip(z[0], q)]; z[1] = [max(u, v) for u, v in zip(z[1], q)]
    aus = []
    for k in sorted(zellen):
        lo, hi = zellen[k]
        if aus:
            l2, h2 = aus[-1]
            if lo[0] - h2[0] < 0.006 and all(abs(lo[t] - l2[t]) < 0.007 and abs(hi[t] - h2[t]) < 0.007 for t in (1, 2)):
                aus[-1] = [[min(u, v) for u, v in zip(l2, lo)], [max(u, v) for u, v in zip(h2, hi)]]
                continue
        aus.append([lo, hi])
    return aus


def FLAECHEN():
    plan = kit.flaechen_json()
    stuecke = [q for q in plan['stuecke'] if q[0] not in FEIN | EXAKT]
    for d, inhalt in kit.FLAECHEN:
        wort = d.f['wort'] if d else None
        if wort not in FEIN | EXAKT:
            continue
        for o in inhalt:
            zelle = (0.07, 0.07) if wort in ('lyustra', 'posuda', 'samovar') else (0.03, 0.03)
            quader = _zellen(o, *zelle) if wort in FEIN else [kit._app(o)]
            rand = 0.004 if wort in ('vilka', 'nozh', 'lozhka', 'salfetka') else 0.0015 if wort in FEIN else 0.0                               # das Tuch nicht aufdicken: sonst deckt es das Besteck zu
            for lo, hi in quader:
                stuecke.append([wort, *[round(v - rand, 4) for v in lo], *[round(v + rand, 4) for v in hi]])
    plan['stuecke'] = stuecke
    return plan


def bau():
    stoffe.alles(); kit.tafel('stolovaya')
    material('st_wand', '#cf8f74', 'ranken', 1.2, glanz=0.05, rau=0.9, laengs=False)
    material('st_glas', '#c9dde2', glanz=1.0, rau=0.08, doppel=True)                # offene Gläser: von beiden Seiten sichtbar
    material('st_tuch', '#fbf8ef', 'gewebe', 0.07)
    r = Raum(5.0, 4.6, 2.75, waende='st_wand', fenster=[('O', -3.2, -1.4, 0.98, 2.3)], tueren=[('S', 0.55, 1.5, 2.1), ('W', -1.45, -0.5, 2.1)],
             sockel=0.92, sockel_mat='h_weissholz', aussicht='garten')
    r.heizung('O', -3.0, -1.6); r.vorhaenge('O', -3.2, -1.4, 'h_rost', y2=2.48, breit=0.4)
    r.schalter('S', 1.72); r.steckdose('S', 4.35)
    tisch(); stuehle(); gedeck(); mitte(); buefett(); samowartisch(); waende(r)
    teppich('teppich', 0.85, -3.75, 4.35, -0.95)
    kronleuchter(2.6, -2.35, 2.75)
    aufhellung(r, 18)


def tisch():
    xm, zm = (TX1 + TX2) / 2, (TZ1 + TZ2) / 2
    kiste('h_holz_dunkel', TX1, TH - 0.04, TZ1, TX2, TH, TZ2, r=0.014, seg=2)   # Platte: ganz unter dem Tuch, deshalb ohne Klickfläche
    with ding('stol_obedenny', von=(2.6, -0.45)):
        for a in ((TX1 + 0.1, TZ1 + 0.1, TX2 - 0.1, TZ1 + 0.13), (TX1 + 0.1, TZ2 - 0.13, TX2 - 0.1, TZ2 - 0.1), (TX1 + 0.1, TZ1 + 0.13, TX1 + 0.13, TZ2 - 0.13), (TX2 - 0.13, TZ1 + 0.13, TX2 - 0.1, TZ2 - 0.13)):
            kiste('h_holz_dunkel', a[0], TH - 0.12, a[1], a[2], TH - 0.038, a[3], r=0.004)
        for x in (TX1 + 0.14, TX2 - 0.14):
            for z in (TZ1 + 0.14, TZ2 - 0.14):
                dreh('h_holz_dunkel', [(0.028, 0), (0.035, 0.05), (0.025, 0.1), (0.03, 0.4), (0.05, 0.52), (0.04, 0.58), (0.05, 0.66)], x, 0, z, 12)
    with ding('skatert', von=(2.6, -0.9), frei=True):                                # Tischdecke über den ganzen Tisch, rundum ein Stück herab
        nx, nz = 9, 5                                                             # in Feldern: die Prüfpunkte verteilen sich über das Tuch
        ax, az, bx, bz = TX1 - 0.014, TZ1 - 0.014, TX2 + 0.014, TZ2 + 0.014
        for i in range(nx):
            for j in range(nz):
                kit.flaeche('st_tuch', ax + (bx - ax) * i / nx, az + (bz - az) * j / nz, ax + (bx - ax) * (i + 1) / nx, az + (bz - az) * (j + 1) / nz, TH + 0.006)
        for z, v in ((TZ1 - 0.014, -1), (TZ2 + 0.014, 1)):
            kiste('st_tuch', TX1 - 0.014, TH - 0.11, min(z, z + v * 0.012), TX2 + 0.014, TH + 0.004, max(z, z + v * 0.012), r=0.003)
            kiste('h_rot', TX1 - 0.014, TH - 0.085, min(z + v * 0.012, z + v * 0.015), TX2 + 0.014, TH - 0.064, max(z + v * 0.012, z + v * 0.015), r=0)
        for x, v in ((TX1 - 0.014, -1), (TX2 + 0.014, 1)):
            kiste('st_tuch', min(x, x + v * 0.012), TH - 0.11, TZ1 - 0.02, max(x, x + v * 0.012), TH + 0.003, TZ2 + 0.02, r=0.003)
            kiste('h_rot', min(x + v * 0.012, x + v * 0.015), TH - 0.085, TZ1 - 0.02, max(x + v * 0.012, x + v * 0.015), TH - 0.064, TZ2 + 0.02, r=0)


STUEHLE = [(2.15, -3.2, 0), (3.1, -3.2, 0), (2.15, -1.5, 180), (3.1, -1.5, 180), (1.27, -2.35, 90), (3.93, -2.35, -90)]


def stuehle():
    for x, z, ry in STUEHLE:
        stuhl('h_holz', x, z, ry, sitz='h_rot', wort='stulya', von=(x + (-0.7 if x < 2 else 0.7 if x > 3.5 else 0), z + (-0.6 if z < -3 else 0.6 if z > -1.6 else 0)))


def teller(x, z):
    with ding('tarelka', frei=True):
        dreh_bild('teller', [(0.012, 0.004), (0.085, 0.006), (0.128, 0.02), (0.133, 0.022)], x, TH + 0.003, z, seg=28)
        w.TEILE[-1].data.flip_normals()                                             # Profil läuft nach außen: sonst zeigt die Oberseite nach unten
        dreh('porzellan', [(0.07, 0), (0.09, 0.004), (0.0, 0.0045)], x, TH + 0.001, z, 24, offen=True)


def gedeck():
    for x, z, s in ((2.12, -2.69, -1), (3.1, -2.69, -1), (2.12, -2.01, 1), (3.1, -2.01, 1)):   # je zwei an den Längsseiten
        y = TH + 0.007
        teller(x, z)
        def p(q, l, hoch=0.0):                                                      # q = nach rechts, l = zur Person hin
            return (x + s * q, y + hoch, z + s * l)
        with ding('salfetka', frei=True, plus=0.0):                                  # flach gefaltet neben dem Teller, links von der Gabel
            for q1, q2, l1, l2, y1, y2, m in ((-0.295, -0.222, -0.075, 0.085, 0.0, 0.01, 'h_waesche'), (-0.289, -0.228, -0.062, 0.04, 0.01, 0.02, 'h_waesche'), (-0.289, -0.228, -0.03, -0.012, 0.02, 0.023, 'h_rosa')):
                a, b = p(q1, l1, y1 - 0.001), p(q2, l2, y2 - 0.001)
                kiste(m, min(a[0], b[0]), a[1], min(a[2], b[2]), max(a[0], b[0]), b[1], max(a[2], b[2]), r=0.0025)
        with ding('vilka', frei=True, plus=0.0):
            rohr('chrom', [p(-0.19, 0.12, 0.012), p(-0.19, -0.02, 0.012)], 0.01, seg=6)
            for d in (-0.015, 0, 0.015):
                rohr('chrom', [p(-0.19 + d * 0.3, -0.02, 0.012), p(-0.19 + d, -0.045, 0.012), p(-0.19 + d, -0.1, 0.014)], 0.0042, seg=5)
        with ding('nozh', frei=True, plus=0.0):
            rohr('h_holz_dunkel', [p(0.188, 0.12, 0.008), p(0.188, 0.03, 0.008)], 0.01, seg=6)
            a, b = p(0.176, 0.03, -0.004), p(0.2, -0.1, 0.01)
            kiste('chrom', min(a[0], b[0]), TH + 0.008, min(a[2], b[2]), max(a[0], b[0]), TH + 0.014, max(a[2], b[2]), r=0.002)
        with ding('lozhka', frei=True, plus=0.0):
            rohr('chrom', [p(0.262, 0.12, 0.008), p(0.262, -0.04, 0.008)], 0.009, seg=6)
            a = p(0.262, -0.07, 0.01)
            kugel('chrom', 0.03, *a, sy=0.35, seg=10, ringe=6)
        with ding('bokal', frei=True, plus=0.0):
            a = p(0.19, -0.2)
            dreh('st_glas', [(0.032, 0), (0.03, 0.005), (0.006, 0.014), (0.005, 0.07), (0.025, 0.085), (0.036, 0.12), (0.034, 0.16), (0.03, 0.16)], a[0], TH + 0.008, a[2], 14, offen=True)


def mitte():
    y = TH + 0.008
    with ding('tort', von=(2.6, -0.9), frei=True):
        x, z = 2.6, -2.35
        dreh('porzellan', [(0.08, 0), (0.05, 0.012), (0.022, 0.07), (0.03, 0.082), (0.175, 0.095), (0.18, 0.105), (0, 0.1)], x, y, z, 26)
        dreh('h_waesche', [(0.135, 0), (0.135, 0.09), (0.125, 0.098), (0.0, 0.098)], x, y + 0.1, z, 28)
        dreh('h_rosa', [(0.14, 0), (0.14, 0.018)], x, y + 0.165, z, 28)
        bild('torte', (x - 0.092, y + 0.1995, z + 0.092), (x + 0.092, y + 0.1995, z + 0.092), (x + 0.092, y + 0.1995, z - 0.092), (x - 0.092, y + 0.1995, z - 0.092))
        for i in range(10):
            a = i * 0.628
            kugel('h_rot', 0.016, x + 0.115 * math.cos(a), y + 0.208, z + 0.115 * math.sin(a), seg=8, ringe=5)
    for x, z in ((2.36, -2.52), (2.88, -2.19)):
        with ding('svecha', von=(2.6, -0.9), frei=True):
            dreh('messing', [(0.045, 0), (0.042, 0.012), (0.01, 0.03), (0.009, 0.1), (0.022, 0.12), (0.018, 0.13)], x, y, z, 14)
            zylinder('h_waesche', 0.012, 0.13, x, y + 0.125, z, 10)
            dreh('h_glut', [(0.002, 0), (0.009, 0.012), (0, 0.038)], x, y + 0.262, z, 8)
        kit.flaechenlicht(x, y + 0.29, z, 0.03, 0.03, (0, 1, 0), 0.6, (1.0, 0.65, 0.3))
    with ding('frukty', von=(3.6, -0.9), frei=True):                                  # Obstschale
        x, z, y0 = 3.44, -2.45, TH + 0.001
        dreh('h_blau', [(0.07, 0), (0.06, 0.012), (0.03, 0.04), (0.09, 0.06), (0.17, 0.1), (0.18, 0.108), (0.15, 0.1), (0.08, 0.072), (0, 0.068)], x, y0, z, 22, offen=True)
        for dx, dz, m, q in ((-0.07, 0.0, 'h_rot', 0.05), (0.05, -0.05, 'h_senf', 0.048), (0.05, 0.07, 'h_rost', 0.052), (-0.02, -0.08, 'h_gruen', 0.046), (-0.03, 0.07, 'h_rot', 0.044)):
            kugel(m, q, x + dx, y0 + 0.115, z + dz, seg=12, ringe=8)
            rohr('h_rinde', [(x + dx, y0 + 0.115 + q * 0.8, z + dz), (x + dx + 0.008, y0 + 0.115 + q + 0.016, z + dz)], 0.0035, seg=5)
        schlauch('h_senf', [(x - 0.08, y0 + 0.15, z - 0.04, 0.012), (x - 0.03, y0 + 0.18, z - 0.02, 0.024), (x + 0.04, y0 + 0.185, z - 0.01, 0.024), (x + 0.1, y0 + 0.165, z + 0.0, 0.012)], seg=10)
        for i, (dx, dz, h) in enumerate(((0.01, 0.0, 0.155), (0.035, 0.02, 0.145), (0.005, 0.035, 0.145), (0.03, -0.015, 0.14), (-0.015, 0.02, 0.145), (0.02, 0.012, 0.175))):
            kugel('pr_traube' if False else 'h_buch_blau', 0.022, x + dx, y0 + h, z + dz, seg=8, ringe=6)
    with ding('limon', von=(1.0, -1.4), frei=True):
        x, z = 1.73, -2.36
        dreh('porzellan', [(0.04, 0), (0.075, 0.012), (0.0, 0.008)], x, TH + 0.001, z, 20, offen=True)
        schlauch('h_glut' if False else 'gelb', [(x - 0.05, TH + 0.04, z, 0.006), (x - 0.03, TH + 0.04, z, 0.028), (x + 0.015, TH + 0.04, z, 0.03), (x + 0.042, TH + 0.04, z, 0.006)], seg=10)
        dreh('gelb', [(0.028, 0), (0.028, 0.006)], x + 0.055, TH + 0.012, z + 0.03, 14)
        dreh('h_waesche', [(0.022, 0), (0.022, 0.002)], x + 0.055, TH + 0.018, z + 0.03, 14)
    with ding('sakharnitsa', von=(3.6, -0.9), frei=True):
        x, z = 3.5, -2.04
        dreh('porzellan', [(0.035, 0), (0.06, 0.03), (0.062, 0.065), (0.052, 0.085), (0.055, 0.09)], x, TH + 0.001, z, 18)
        dreh('porzellan', [(0.055, 0), (0.035, 0.022), (0.008, 0.028), (0.012, 0.045), (0, 0.048)], x, TH + 0.09, z, 18)
        for s in (-1, 1):
            rohr('porzellan', [(x + s * 0.055, TH + 0.075, z), (x + s * 0.092, TH + 0.065, z), (x + s * 0.06, TH + 0.035, z)], 0.008, seg=6, rund=0.025)
        rohr('h_holz', [(x + 0.01, TH + 0.01, z + 0.09), (x + 0.09, TH + 0.01, z + 0.12)], 0.004, seg=5)
    with ding('chashka', von=(1.0, -1.4), frei=True):
        for x, z in ((1.7, -2.02), (1.7, -2.7)):
            dreh('porzellan', [(0.03, 0), (0.065, 0.01), (0, 0.006)], x, TH + 0.001, z, 18, offen=True)
            dreh('porzellan', [(0.024, 0), (0.042, 0.06), (0.044, 0.065), (0.038, 0.065), (0.03, 0.02), (0, 0.02)], x, TH + 0.008, z, 16, offen=True)
            zylinder('tee', 0.035, 0.004, x, TH + 0.055, z, 14, fase=0)
            rohr('porzellan', [(x - 0.04, TH + 0.062, z), (x - 0.072, TH + 0.05, z), (x - 0.034, TH + 0.028, z)], 0.006, seg=6, rund=0.02)
    with ding('khleb', von=(3.6, -0.9), frei=True):
        x, z = 3.4, -1.98 - 0.0
        x = 2.56
        z = -1.96
        dreh('h_korb', [(0.075, 0), (0.11, 0.042), (0.118, 0.055), (0.098, 0.042), (0.066, 0.015), (0, 0.015)], x, y, z, 20, offen=True)
        for i, (dx, dz) in enumerate(((-0.05, -0.02), (0.01, 0.03), (0.055, -0.015), (-0.005, -0.03))):
            schlauch('h_brett', [(x + dx - 0.035, y + 0.05 + i * 0.008, z + dz, 0.012), (x + dx - 0.015, y + 0.055 + i * 0.008, z + dz + 0.01, 0.032), (x + dx + 0.02, y + 0.055 + i * 0.008, z + dz + 0.02, 0.03), (x + dx + 0.038, y + 0.05 + i * 0.008, z + dz + 0.025, 0.012)], seg=9, flach=0.75)
    with ding('salat', von=(2.6, -0.9), frei=True):
        x, z = 2.62, -2.72
        dreh('st_glas', [(0.05, 0), (0.12, 0.05), (0.14, 0.1), (0.13, 0.1), (0.1, 0.05), (0, 0.022)], x, y, z, 22, offen=True)
        for i in range(14):
            a = i * 2.4
            r = 0.03 + 0.06 * ((i % 4) / 4)
            kugel(('h_blatt', 'h_gruen', 'h_rot', 'h_blatt', 'gelb')[i % 5], 0.032, x + r * math.cos(a), y + 0.082 + 0.008 * (i % 3), z + r * math.sin(a), sy=0.7, seg=8, ringe=5)
    with ding('grafin', von=(1.0, -1.4), frei=True):                                  # Krug mit Kompott
        x, z = 2.02, -2.02 - 0.0
        x, z = 2.18, -2.35
        dreh('st_glas', [(0.04, 0), (0.07, 0.07), (0.065, 0.13), (0.035, 0.2), (0.038, 0.25), (0.05, 0.27)], x, y, z, 18, offen=True)
        dreh('h_rot', [(0.037, 0), (0.064, 0.06), (0.06, 0.12), (0, 0.125)], x, y + 0.006, z, 16)
        rohr('st_glas', [(x - 0.04, y + 0.23, z), (x - 0.105, y + 0.18, z), (x - 0.06, y + 0.08, z)], 0.01, seg=8, rund=0.05)


def buefett():
    x1, x2, z1, z2 = 0.45, 2.3, -4.59, -4.12
    with ding('servant', von=(1.4, -2.9)):
        kiste('h_holz', x1, 0.08, z1, x2, 0.9, z2, r=0.008); kiste('h_holz_dunkel', x1 - 0.03, 0.9, z1, x2 + 0.03, 0.945, z2 + 0.03, r=0.01, seg=2)
        for x in (x1 + 0.04, x2 - 0.1):
            for z in (z1 + 0.04, z2 - 0.1):
                kiste('h_holz_dunkel', x, 0, z, x + 0.06, 0.085, z + 0.06, r=0.01)
        for i in range(3):
            a = x1 + 0.04 + i * 0.595
            kiste('h_eiche', a, 0.68, z2 - 0.004, a + 0.575, 0.85, z2 + 0.012, r=0.005)
            kiste('h_eiche', a, 0.13, z2 - 0.004, a + 0.575, 0.64, z2 + 0.012, r=0.005)
            kiste('h_holz', a + 0.07, 0.2, z2 + 0.01, a + 0.505, 0.57, z2 + 0.02, r=0.008)
            kugel('messing', 0.018, a + 0.29, 0.765, z2 + 0.028, seg=8, ringe=5); kugel('messing', 0.018, a + (0.53 if i != 1 else 0.05), 0.4, z2 + 0.028, seg=8, ringe=5)
    # Vitrine darüber: Seiten, Böden, Sprossenrahmen – das Geschirr bleibt antippbar
    zz = z1 + 0.3
    with ding('servant', von=(1.4, -2.9), frei=True):
        kiste('h_holz', x1 + 0.04, 0.945, z1, x2 - 0.04, 2.1, z1 + 0.02, r=0)
        for a in (x1 + 0.04, x2 - 0.08):
            kiste('h_holz', a, 0.945, z1 + 0.02, a + 0.04, 2.1, zz, r=0.004)
        kiste('h_holz_dunkel', x1, 2.1, z1, x2, 2.18, zz + 0.04, r=0.014, seg=2)
        kiste('h_holz', (x1 + x2) / 2 - 0.02, 0.945, zz - 0.03, (x1 + x2) / 2 + 0.02, 2.1, zz, r=0.003)
        for y in (1.36, 1.74):
            kiste('h_holz', x1 + 0.06, y, z1 + 0.02, x2 - 0.06, y + 0.022, zz - 0.035, r=0.002)
        for a, b in ((x1 + 0.08, (x1 + x2) / 2 - 0.02), ((x1 + x2) / 2 + 0.02, x2 - 0.08)):
            kiste('messing', a, 2.06, zz - 0.02, b, 2.072, zz - 0.008, r=0)
    with ding('posuda', von=(1.4, -2.9), frei=True):
        for i, x in enumerate((0.75, 1.05, 1.62, 1.95)):                             # Teller an der Rückwand
            _stehteller(x, 1.54, z1 + 0.04, 0.11)
        for i in range(8):
            x = 0.66 + i * 0.2 + (0.08 if i > 3 else 0)
            dreh('porzellan', [(0.02, 0), (0.038, 0.055), (0.033, 0.055), (0.025, 0.01)], x, 1.762, z1 + 0.18, 12, offen=True)
            rohr('porzellan', [(x + 0.033, 1.805, z1 + 0.18), (x + 0.062, 1.795, z1 + 0.18), (x + 0.03, 1.775, z1 + 0.18)], 0.005, seg=5, rund=0.015)
        for i in range(7):
            x = 0.68 + i * 0.22 + (0.06 if i > 3 else 0)
            dreh('st_glas', [(0.025, 0), (0.005, 0.01), (0.004, 0.06), (0.03, 0.09), (0.028, 0.14)], x, 1.14 if False else 0.947, z1 + 0.14, 10, offen=True)
        for x in (0.95, 1.7):
            for k in range(5):
                dreh('porzellan', [(0.05, 0), (0.1, 0.012), (0.0, 0.008)], x, 1.382 + k * 0.012, z1 + 0.16, 20, offen=True)


def _stehteller(x, y, z, r):
    """Teller, der an der Rückwand lehnt: Scheibe in der x-y-Ebene, Blaurand."""
    from mathutils import Matrix
    for mat, q, v, d in (('porzellan', r, 0.0, 0.008), ('h_blau', r * 0.72, 0.004, 0.0115), ('porzellan', r * 0.58, 0.006, 0.0145)):
        dreh(mat, [(q, v), (q, d)], x, 0, 0, 22)
        w.TEILE[-1].data.transform(Matrix.Translation(w.P(x, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Translation(-w.P(x, 0, 0)))


def samowartisch():
    x, z = 4.35, -4.15
    with ding('stolik', von=(3.6, -3.4)):
        zylinder('h_holz', 0.34, 0.03, x, 0.7, z, 30, fase=0.01)
        dreh('h_holz', [(0.22, 0), (0.2, 0.035), (0.05, 0.09), (0.04, 0.55), (0.08, 0.68), (0.2, 0.705)], x, 0, z, 20)
    with ding('skatert', frei=True):
        dreh('st_tuch', [(0.36, 0), (0.345, 0.075), (0.342, 0.08), (0.0, 0.082)], x, 0.652, z, 30, offen=True)
    y = 0.737
    with ding('samovar', von=(3.6, -3.4), frei=True):
        dreh('messing', [(0.115, 0), (0.115, 0.03), (0.06, 0.055), (0.05, 0.08), (0.11, 0.11), (0.15, 0.2), (0.155, 0.29), (0.13, 0.37), (0.095, 0.4), (0.105, 0.425), (0.06, 0.45), (0.05, 0.47)], x, y, z, 26)
        for s in (-1, 1):
            rohr('messing', [(x + s * 0.14, y + 0.33, z), (x + s * 0.215, y + 0.33, z), (x + s * 0.215, y + 0.22, z), (x + s * 0.15, y + 0.22, z)], 0.012, seg=8, rund=0.035)
            kugel('h_holz_dunkel', 0.026, x + s * 0.215, y + 0.275, z, sy=1.6, seg=10, ringe=7)
        rohr('messing', [(x - 0.04, y + 0.16, z + 0.14), (x - 0.04, y + 0.16, z + 0.24), (x - 0.04, y + 0.12, z + 0.25)], 0.014, seg=8, rund=0.03)
        kiste('messing', x - 0.065, y + 0.17, z + 0.19, x - 0.015, y + 0.2, z + 0.21, r=0.006)
    with ding('chaynik', von=(3.6, -3.4), frei=True):                                   # Teekännchen oben auf dem Samowar
        yk = y + 0.47
        dreh('porzellan', [(0.045, 0), (0.075, 0.04), (0.072, 0.075), (0.04, 0.1), (0.044, 0.105), (0.02, 0.125), (0.008, 0.128), (0.016, 0.148), (0, 0.155)], x, yk, z, 18)
        schlauch('porzellan', [(x - 0.06, yk + 0.04, z, 0.018), (x - 0.11, yk + 0.075, z, 0.011), (x - 0.13, yk + 0.105, z, 0.007)], seg=8)
        rohr('porzellan', [(x + 0.06, yk + 0.085, z), (x + 0.12, yk + 0.07, z), (x + 0.065, yk + 0.025, z)], 0.008, seg=6, rund=0.04)
        dreh('h_blau', [(0.076, 0), (0.0755, 0.012)], x, yk + 0.045, z, 18, offen=True)
    with ding('varenye', von=(3.6, -3.4), frei=True):
        x2, z2 = x - 0.2, z + 0.14
        dreh('st_glas', [(0.04, 0), (0.048, 0.02), (0.048, 0.075), (0.036, 0.09)], x2, y, z2, 14, offen=True)
        zylinder('h_buch_rot', 0.042, 0.06, x2, y + 0.006, z2, 14)
        dreh('h_waesche', [(0.052, 0), (0.05, 0.018), (0, 0.025)], x2, y + 0.088, z2, 14)


def kronleuchter(x, z, h):
    with ding('lyustra', frei=True):
        zylinder('messing', 0.09, 0.02, x, h - 0.023, z, 20)
        rohr('messing', [(x, h - 0.01, z), (x, h - 0.42, z)], 0.011, seg=8)
        dreh('messing', [(0.015, 0), (0.06, 0.05), (0.025, 0.11), (0.012, 0.18)], x, h - 0.63, z, 16)
        kugel('st_glas', 0.05, x, h - 0.68, z, seg=14, ringe=10)
        for i in range(6):
            a = i * math.pi / 3 + 0.3
            sx, sz = math.cos(a), math.sin(a)
            rohr('messing', [(x + sx * 0.02, h - 0.55, z + sz * 0.02), (x + sx * 0.17, h - 0.66, z + sz * 0.17), (x + sx * 0.31, h - 0.6, z + sz * 0.31), (x + sx * 0.33, h - 0.53, z + sz * 0.33)], 0.009, seg=7, rund=0.09)
            ex, ez = x + sx * 0.33, z + sz * 0.33
            dreh('messing', [(0.012, 0), (0.045, 0.015), (0.035, 0.02)], ex, h - 0.54, ez, 12)
            zylinder('h_waesche', 0.011, 0.07, ex, h - 0.525, ez, 8)
            dreh('h_schirm', [(0.006, 0), (0.022, 0.025), (0, 0.065)], ex, h - 0.455, ez, 10)
            for k in (0.55, 1.0):
                gx, gz = x + sx * 0.33 * k, z + sz * 0.33 * k
                rohr('chrom', [(gx, h - 0.62 - 0.015 * k, gz), (gx, h - 0.67 - 0.015 * k, gz)], 0.0015, seg=4)
                dreh('st_glas', [(0, 0), (0.014, 0.028), (0, 0.045)], gx, h - 0.715 - 0.015 * k, gz, 6)
    kit.flaechenlicht(x, h - 0.74, z, 0.5, 0.5, (0, -1, 0), 26, (1.0, 0.85, 0.62))
    kit.flaechenlicht(x, h - 0.32, z, 0.5, 0.5, (0, 1, 0), 10, (1.0, 0.85, 0.62))


def waende(r):
    r.bild('stillleben', 'N', 3.3, 1.72, 0.92, 0.6, wort='kartina', rahmen='messing', rand=0.055)
    r.bild('jubilare', 'S', 3.0, 1.66, 0.44, 0.56, wort='portret', rahmen='h_holz_dunkel', rand=0.05)
    with ding('chasy', frei=True):                                                     # Wanduhr an der Westwand
        from mathutils import Matrix
        z, y = -2.7, 1.9
        for mat, q, v, d in (('h_holz_dunkel', 0.19, 0.0, 0.05), ('messing', 0.155, 0.02, 0.056)):
            dreh(mat, [(q, v), (q, d)], 0.0, 0, 0, 30)
            w.TEILE[-1].data.transform(Matrix.Translation(w.P(0.0, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'Y') @ Matrix.Translation(-w.P(0, 0, 0)))
        bild('zifferblatt', (0.058, y - 0.135, z + 0.135), (0.058, y - 0.135, z - 0.135), (0.058, y + 0.135, z - 0.135), (0.058, y + 0.135, z + 0.135))
        kiste('h_holz_dunkel', 0.002, y - 0.46, z - 0.08, 0.06, y - 0.17, z + 0.08, r=0.012)
        rohr('messing', [(0.064, y - 0.19, z), (0.064, y - 0.36, z)], 0.005, seg=5); kugel('messing', 0.038, 0.07, y - 0.38, z, sy=1.0, seg=12, ringe=8)
    with ding('farfor', frei=True):                                                    # zwei Wandteller
        for z, y in ((-3.45, 1.72), (-4.0, 1.5)):
            dreh('porzellan', [(0.15, 0), (0.15, 0.012)], 0.0, 0, 0, 28)
            from mathutils import Matrix
            w.TEILE[-1].data.transform(Matrix.Translation(w.P(0.012, y, z)) @ Matrix.Rotation(math.radians(90), 4, 'Y') @ Matrix.Translation(-w.P(0, 0, 0)))
            bild('wandteller', (0.026, y - 0.1, z + 0.1), (0.026, y - 0.1, z - 0.1), (0.026, y + 0.1, z - 0.1), (0.026, y + 0.1, z + 0.1))
    topfpflanze(4.82, 0.98, -2.62, 0.3, wort='tsvetok', topf='h_ton', r=0.06, bluete='h_rot', von=(3.9, -2.6))
    topfpflanze(4.82, 0.98, -1.9, 0.24, wort='tsvetok', topf='h_blau', r=0.055, bluete='h_waesche', von=(3.9, -1.9))
