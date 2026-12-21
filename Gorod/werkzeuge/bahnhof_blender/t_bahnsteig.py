"""Teile-Skript „t_bahnsteig“: Bahnsteig mit Kante und Leitstreifen, Schotterbetten mit Gleisen, Gelände, Stahldach mit
Stützen und Laternen, Fassade der Halle zum Bahnsteig, Mauern, Möbel, Gepäck und Lichtsignal.
Nicht gebaut (bleibt in der App): Zug, Menschen, Tauben, alle beschrifteten Flächen (hier nur Rahmen und Halter).
Maße: module/vokzal/raum3d_masse.js und raum3d_bahnsteig.js. x Ost, y hoch, z Süd (Norden = −z)."""
import math

import bmesh
from mathutils import Vector

from werkstatt import *  # noqa: F403
from werkstatt import drehe, fertig, kiste, material, polster, rohr, dreh, flaeche

try:
    from t_moebel import holzbank, urne, lautsprecher
except ImportError:                                            # Notlösung, solange t_moebel fehlt
    def holzbank(x, z, ry=0.0, laenge=3.0):
        kiste('eiche', x - laenge / 2, 0.4, z - 0.23, x + laenge / 2, 0.45, z + 0.23, r=0)
        kiste('eiche', x - laenge / 2, 0.45, z + 0.18, x + laenge / 2, 0.95, z + 0.23, r=0)

    def urne(x, z):
        dreh('stahl', [(0.19, 0), (0.19, 0.72), (0.2, 0.77)], x, 0, z, 12)

    def lautsprecher(x, y, z, ry=0.0):
        kiste('gusseisen', x - 0.18, y - 0.24, z - 0.12, x + 0.18, y + 0.24, z + 0.12, r=0.01)

# Gelände: eigenes Material (der Backvorgang gibt ihm weniger Platz im Lichtbild)
material('gelaende', '#8f9c68', 'korn', 4.0)

PX1, PX2, PZ1, PZ2 = -20.0, 20.0, -6.0, -0.3
DACH = 4.3
GLEIS_Y = -1.1
BODEN_Y = -1.25                                                # Gelände neben den Gleisen
GLEISE = (-7.75, -12.0)
SAEULEN = (-17, -11, -5, 5, 11, 17)
SZ = -3.4                                                      # z der Stützen
LATERNEN = (-17, -5, 11)
FENSTER_W = ((-10.6, -8.0), (-7.0, -4.4))
FENSTER_O = ((4.4, 7.0), (8.0, 10.6))                          # blinde Fenster im Ostteil
FY1, FY2 = 1.0, 4.4
TOR = (-3.0, 3.0, 3.4)
F0, F1 = -0.332, -0.31                                         # Putzlage der Fassade (Vorderkante F0)


# ------------------------------------------------------------------ Hilfen
def fl(bm, pts, richtung):
    """Einzelne Fläche, Vorderseite zeigt in `richtung`."""
    f = bm.faces.new([bm.verts.new(p) for p in pts])
    f.normal_update()
    if f.normal.dot(Vector(richtung)) < 0:
        f.normal_flip()
    return f


def strang(mat, profil, achse, a1, a2, mitte=0.0):
    """Geschlossenes Profil (u, y) entlang `achse` ('x': u = z; 'z': u = x + mitte) von a1 bis a2 ausgezogen."""
    bm = bmesh.new()

    def pkt(a, u, v):
        return (a, v, mitte + u) if achse == 'x' else (mitte + u, v, a)
    r1 = [bm.verts.new(pkt(a1, u, v)) for u, v in profil]
    r2 = [bm.verts.new(pkt(a2, u, v)) for u, v in profil]
    n = len(profil)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((r1[i], r1[j], r2[j], r2[i]))
    bm.faces.new(r1)
    bm.faces.new(list(reversed(r2)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return fertig(bm, mat)


def i_traeger(mat, achse, a1, a2, mitte, y0, y1, b, steg=0.03, fl_t=0.03):
    """I-Träger, Mitte `mitte` (z bei achse x, x bei achse z), Unterkante y0, Oberkante y1, Flanschbreite b."""
    h = b / 2
    s = steg / 2
    p = [(-h, y0), (h, y0), (h, y0 + fl_t), (s, y0 + fl_t), (s, y1 - fl_t), (h, y1 - fl_t), (h, y1), (-h, y1),
         (-h, y1 - fl_t), (-s, y1 - fl_t), (-s, y0 + fl_t), (-h, y0 + fl_t)]
    return strang(mat, p, achse, a1, a2, mitte)


def konsole_profil(s, laenge, y_unten, y_oben, r0=0.09):
    h = y_oben - y_unten
    pts = [(s * r0, y_unten), (s * r0, y_oben), (s * (r0 + laenge), y_oben)]
    for w in (75, 60, 45, 30, 15):
        c = math.cos(math.radians(w))
        pts.append((s * (r0 + laenge - laenge * c), y_unten + h * math.sin(math.radians(w))))
    return pts


def schild_rahmen(xm, ym, w, h, z, stab_x, rand=0.045, tief=0.04):
    """Rahmen um ein beidseitig beschriftetes Hängeschild (die Fläche selbst bleibt frei) plus Stäbe zum Dach."""
    kiste('stuck', xm - w / 2 - rand, ym - h / 2 - rand, z - tief, xm - w / 2 + 0.006, ym + h / 2 + rand, z + tief, r=0)
    kiste('stuck', xm + w / 2 - 0.006, ym - h / 2 - rand, z - tief, xm + w / 2 + rand, ym + h / 2 + rand, z + tief, r=0)
    kiste('stuck', xm - w / 2, ym - h / 2 - rand, z - tief, xm + w / 2, ym - h / 2 + 0.006, z + tief, r=0)
    kiste('stuck', xm - w / 2, ym + h / 2 - 0.006, z - tief, xm + w / 2, ym + h / 2 + rand - 0.006, z + tief, r=0)
    for sx in stab_x:
        kiste('eisen_gruen', sx - 0.013, ym + h / 2 + rand - 0.02, z - 0.013, sx + 0.013, DACH + 0.02, z + 0.013, r=0)


# ------------------------------------------------------------------ Bahnsteig, Gleise, Gelände
def bahnsteig():
    kiste('platten', PX1, -1.3, PZ1, PX2, -0.12, -0.25, r=0)                     # Körper (Betonplatten-Bild an den Seiten)
    kiste('platten', PX1, -0.13, -5.4, PX2, 0.0, -0.28, r=0)                     # Platte
    kiste('platten', PX1, -0.13, -6.02, PX2, 0.0, -5.4, r=0)                     # Granitkante, 2 cm überstehend
    kiste('warngelb', PX1 + 0.01, -0.002, -5.98, PX2 - 0.01, 0.011, -5.62, r=0)                # Leitstreifen, leicht erhaben


def bett(zc):
    """Schotterbett um ein Gleis (Oberkante GLEIS_Y, angeböscht), x −68 … 68."""
    if abs(zc - GLEISE[0]) < 0.01:
        profil = [(-5.95, -1.35), (-10.1, -1.35), (-9.6, GLEIS_Y), (-5.95, GLEIS_Y)]
    else:
        profil = [(-10.4, GLEIS_Y), (-9.9, -1.35), (-14.1, -1.35), (-13.6, GLEIS_Y)]
    return strang('schotter', profil, 'x', -68, 68)


def gleise():
    bett(GLEISE[0]); bett(GLEISE[1])
    yf = -1.06                                                                    # Oberkante Schwelle = Fuß der Schiene
    kopf = -0.95
    for zc in GLEISE:
        bm = bmesh.new()
        x = -56.0
        while x < 56.01:
            x1, x2, z1, z2, yo, yu = x - 0.13, x + 0.13, zc - 1.2, zc + 1.2, yf, GLEIS_Y
            fl(bm, [(x1, yo, z2), (x2, yo, z2), (x2, yo, z1), (x1, yo, z1)], (0, 1, 0))
            fl(bm, [(x1, yu, z1), (x1, yu, z2), (x1, yo, z2), (x1, yo, z1)], (-1, 0, 0))
            fl(bm, [(x2, yu, z2), (x2, yu, z1), (x2, yo, z1), (x2, yo, z2)], (1, 0, 0))
            x += 0.7
        fertig(bm, 'schwelle')
        for d in (-0.76, 0.76):
            f_ = 0.075
            p = [(-f_, yf), (f_, yf), (f_, yf + 0.02), (0.012, yf + 0.03), (0.012, kopf - 0.05), (0.036, kopf - 0.04), (0.036, kopf),
                 (-0.036, kopf), (-0.036, kopf - 0.04), (-0.012, kopf - 0.05), (-0.012, yf + 0.03), (-f_, yf + 0.02)]
            strang('schiene', p, 'x', -68, 68, zc + d)


def gelaende():
    flaeche('gelaende', -90, -75, 90, -0.3, BODEN_Y)
    kiste('gelaende', 12.0, -1.3, -0.3, 90, -0.02, 40, r=0)                     # Ost: Hof neben der Halle
    kiste('gelaende', -90, -1.3, -0.3, -12.0, -0.02, 40, r=0)                   # West


# ------------------------------------------------------------------ Dach
def stuetze(x):
    dreh('dunkel', [(0.18, 0), (0.18, 0.1), (0.14, 0.15), (0.14, 0.6), (0.12, 0.65)], x, 0, SZ, 8)       # Gusseisensockel
    schaft = [(0.1, 0.6), (0.1, 1.2), (0.116, 1.22), (0.116, 1.3), (0.1, 1.32), (0.1, 2.4), (0.116, 2.42), (0.116, 2.5), (0.1, 2.52),
              (0.1, 3.45), (0.125, 3.5), (0.125, 3.58), (0.1, 3.62), (0.1, 3.8), (0.15, 3.86), (0.15, 4.008)]
    dreh('eisen_gruen', schaft, x, 0, SZ, 8)
    bm = bmesh.new()                                                                                     # Nieten an den Bändern
    c8 = math.cos(math.radians(22.5))
    for y, r in ((1.26, 0.116), (2.46, 0.116), (3.54, 0.125)):
        for i in range(8):
            a = math.radians((i + 0.5) * 45)
            n = Vector((math.sin(a), 0, math.cos(a))); t = Vector((math.cos(a), 0, -math.sin(a))); u = Vector((0, 1, 0))
            C = Vector((x, y, SZ)) + n * (r * c8 - 0.002)
            ec = [C + t * 0.014 + u * 0.014, C - t * 0.014 + u * 0.014, C - t * 0.014 - u * 0.014, C + t * 0.014 - u * 0.014]
            tip = C + n * 0.011
            for k in range(4):
                p = [ec[k], ec[(k + 1) % 4], tip]
                fl(bm, [tuple(q) for q in p], (sum(q.x for q in p) / 3 - (C - n * 0.05).x, sum(q.y for q in p) / 3 - C.y,
                                               sum(q.z for q in p) / 3 - (C - n * 0.05).z))
    fertig(bm, 'eisen_gruen')
    # Konsolen: nach Norden (zum Gleis) und nach Westen/Osten; nach Süden nicht (Laternen und Lautsprecher hängen dort)
    konsole_n = konsole_profil(-1, 1.5, 3.2, 4.11)
    strang('eisen_gruen', konsole_n, 'x', x - 0.015, x + 0.015, SZ)
    for s in (-1, 1):
        strang('eisen_gruen', konsole_profil(s, 0.9, 3.25, 4.014), 'z', SZ - 0.015, SZ + 0.015, x)


def dach():
    kiste('dachblech', PX1, DACH, -6.3, PX2, DACH + 0.2, PZ2, r=0)
    kiste('eisen_gruen', PX1 - 0.01, DACH - 0.02, -6.34, PX2 + 0.01, DACH + 0.25, -6.28, r=0)                  # Blende vorn
    for sx in (PX1, PX2):
        kiste('eisen_gruen', sx - 0.035, DACH - 0.025, -6.345, sx + 0.035, DACH + 0.24, -0.32, r=0)
    bm = bmesh.new()                                                                              # gezackte Zierkante
    x = PX1
    while x < PX2 - 0.01:
        for zz, nz in ((-6.312, -1), (-6.308, 1)):
            fl(bm, [(x, DACH - 0.02, zz), (x + 0.3, DACH - 0.02, zz), (x + 0.15, DACH - 0.27, zz)], (0, 0, nz))
        x += 0.3
    fertig(bm, 'stuck')
    for x in (-19.9, -17, -14, -11, -8, -5, -2, 2, 5, 8, 11, 14, 17, 19.9):                      # Querträger
        i_traeger('eisen_gruen', 'z', -6.3, -0.305, x, 4.1, 4.322, 0.12)
    i_traeger('eisen_gruen', 'x', PX1 + 0.02, PX2 - 0.02, SZ, 4.0, 4.318, 0.26)                    # Unterzug über den Stützen
    for z in (-5.2, -1.5):                                                                        # Pfetten
        i_traeger('eisen_gruen', 'x', PX1 + 0.02, PX2 - 0.02, z, 4.2, 4.314, 0.08, steg=0.02, fl_t=0.016)
    for x in SAEULEN:
        stuetze(x)
    for x in LATERNEN:
        rohr('eisen_gruen', [(x, 3.7, -3.31), (x, 4.0, -3.3), (x, 4.0, -3.0)], 0.02, seg=6, rund=0.15)
        kiste('eisen_gruen', x - 0.012, 3.94, -3.012, x + 0.012, 3.99, -2.988, r=0)
        dreh('eisen_gruen', [(0.12, 3.85), (0.09, 3.92), (0.03, 3.95)], x, 0, -3.0, 10)
        dreh('lampenglas', [(0.04, -0.14), (0.1, -0.1), (0.14, 0), (0.11, 0.09), (0.07, 0.13)], x, 3.75, -3.0, 10)
    for x in (-11, 5):                                                                            # Halter der Lautsprecher
        kiste('eisen_gruen', x - 0.02, 3.8, -3.32, x + 0.02, 3.84, -3.1, r=0)
    # Hängeschilder: nur Rahmen und Stäbe
    schild_rahmen(9.0, 3.2, 1.8, 0.5, -3.0, (8.4, 9.6))
    schild_rahmen(-4.0, 3.2, 1.4, 0.5, -5.3, (-4.5, -3.5))


# ------------------------------------------------------------------ Fassade
def fass(x1, x2, y1, y2):
    kiste('fassade', x1, y1, F0, x2, y2, F1, r=0)


ZAEHLER = [0]


def vorbau(mat, x1, x2, y1, y2, z_vorn):
    """Vorbau auf der Putzlage; Vorder- und Rückseite je um Bruchteile eines Millimeters versetzt (kein Flimmern)."""
    n = ZAEHLER[0]; ZAEHLER[0] += 1
    kiste(mat, x1, y1, z_vorn + 0.0007 * (n % 13), x2, y2, -0.3185 - 0.0007 * (n % 11), r=0)


def fassade():
    offen = sorted([(a, b, FY1, FY2) for a, b in FENSTER_W + FENSTER_O] + [(TOR[0], TOR[1], 0.0, TOR[2])])
    x = -12.6
    for a, b, y1, y2 in offen:
        fass(x, a, 0, 7.0)
        if y1 > 0:
            fass(a, b, 0, y1)
        fass(a, b, y2, 7.0)
        x = b
    fass(x, 12.6, 0, 7.0)
    # Sockel und Sockelgesims
    vorbau('platten', -12.62, -3.2, 0, 0.9, -0.40); vorbau('platten', 3.2, 12.62, 0, 0.9, -0.40)
    vorbau('stuck', -12.6, -3.2, 0.89, 0.96, -0.42); vorbau('stuck', 3.2, 12.6, 0.89, 0.96, -0.42)
    # Lisenen
    for xl in (-12.45, -11.6, -7.5, -3.7, 3.7, 7.5, 11.6, 12.45):
        vorbau('stuck', xl - 0.11, xl + 0.11, 0.95, 6.55, -0.38)
    # Gesimse: Gurt über dem Dach, Hauptgesims, Abschluss
    vorbau('stuck', -12.7, 12.7, 4.45, 4.62, -0.40)
    vorbau('stuck', -12.7, 12.7, 6.45, 6.56, -0.36)
    vorbau('stuck', -12.72, 12.72, 6.55, 6.76, -0.42)
    vorbau('stuck', -12.65, 12.65, 6.97, 7.08, -0.40)
    # Fenster: Umrahmung, Sims; im Ostteil blinde dunkle Scheiben mit Sprossen
    for a, b in FENSTER_W + FENSTER_O:
        vorbau('stuck', a - 0.13, a - 0.006, FY1 - 0.064, FY2 + 0.144, -0.40)
        vorbau('stuck', b + 0.006, b + 0.13, FY1 - 0.064, FY2 + 0.144, -0.40)
        vorbau('stuck', a - 0.125, b + 0.125, FY2 + 0.006, FY2 + 0.15, -0.40)
        vorbau('stuck', a - 0.17, b + 0.17, FY1 - 0.07, FY1 - 0.006, -0.42)
    for a, b in FENSTER_O:
        kiste('glas_dunkel', a - 0.01, FY1 - 0.01, -0.326, b + 0.01, FY2 + 0.01, -0.318, r=0)
        kiste('stuck', (a + b) / 2 - 0.02, FY1, -0.34, (a + b) / 2 + 0.02, FY2, -0.322, r=0)
        kiste('stuck', a, 2.95, -0.3415, b, 2.99, -0.3235, r=0)
    # Tor: Pfeiler, Sturz, Rahmen um das Schild ВОКЗАЛ (Schild selbst bleibt in der App, liegt vor der Putzlage)
    vorbau('stuck', -3.32, -3.006, 0.95, 3.4, -0.42); vorbau('stuck', 3.006, 3.32, 0.95, 3.4, -0.42)
    vorbau('stuck', -3.42, 3.42, 3.406, 3.52, -0.42)
    vorbau('stuck', -3.08, -2.994, 3.5, 4.27, -0.40); vorbau('stuck', 2.994, 3.08, 3.5, 4.27, -0.40)
    vorbau('stuck', -2.998, 2.998, 3.5, 3.55, -0.40); vorbau('stuck', -2.998, 2.998, 4.2, 4.27, -0.40)
    # Mauern neben der Halle, Pfeiler an den Enden
    for s in (-1, 1):
        a, b = (12.6, 20.0) if s > 0 else (-20.0, -12.6)
        kiste('platten', a, -0.03, -0.32, b, 0.15, 0.02, r=0)
        kiste('fassade', a, 0.15, -0.3, b, 1.5, 0.0, r=0)
        kiste('stuck', a - 0.05, 1.5, -0.36, b + 0.05, 1.6, 0.06, r=0)
        e = 19.8 * s
        kiste('fassade', e - 0.3, 0.0, -0.36, e + 0.3, 1.68, 0.1, r=0)
        kiste('stuck', e - 0.36, 1.68, -0.42, e + 0.36, 1.76, 0.16, r=0)


# ------------------------------------------------------------------ Möbel, Gepäck, Signal
def koffer_eigen(x, z, b, h, t, mat, ry=0.0, y=0.0):
    obs = [polster(mat, x - b / 2, y + 0.03, z - t / 2, x + b / 2, y + h, z + t / 2, r=0.04, wulst=0.004, rippen=4, achse='x',
                   tief=0.005, fein=2),
           rohr('dunkel', [(x - 0.09, y + h - 0.01, z), (x - 0.09, y + h + 0.035, z), (x + 0.09, y + h + 0.035, z), (x + 0.09, y + h - 0.01, z)],
                0.009, seg=5, rund=0.02)]
    for dx in (-b / 2 + 0.06, b / 2 - 0.06):
        obs.append(kiste('dunkel', x + dx - 0.025, y, z - 0.06, x + dx + 0.025, y + 0.05, z + 0.06, r=0))
    for o in obs:
        drehe(o, (x, y, z), 'y', math.degrees(ry))


def moebel():
    holzbank(-11, -1.3, 0, 2.4)
    holzbank(10, -1.3, 0, 2.4)
    urne(-15.5, -1.0)
    lautsprecher(-11, 3.6, -3.2, 0)
    lautsprecher(5, 3.6, -3.2, 0)
    koffer_eigen(-11.6, -3.4, 0.45, 0.66, 0.25, 'koffer', 0.2)                       # Koffer neben dem Mann
    polster('dunkel', 11.45, 0.0, -1.71, 11.95, 0.3, -1.49, r=0.05, wulst=0.01)           # Tasche neben der Frau
    KX, KZ = 15.6, -2.4                                                                     # Gepäckkarren
    kiste('schiene', KX - 0.7, 0.17, KZ - 0.4, KX + 0.7, 0.23, KZ + 0.4, r=0)
    for dx in (-0.6, 0.6):
        for dz in (-0.35, 0.35):
            rohr('dunkel', [(KX + dx - 0.025, 0.08, KZ + dz), (KX + dx + 0.025, 0.08, KZ + dz)], 0.08, seg=8)
    kiste('dunkel', KX - 0.65, 0.12, KZ - 0.05, KX + 0.65, 0.17, KZ + 0.05, r=0)             # Achse
    koffer_eigen(KX - 0.3, KZ, 0.5, 0.45, 0.25, 'koffer_blau', 0.0, 0.23)
    polster('schwelle', KX + 0.05, 0.23, KZ - 0.06, KX + 0.45, 0.55, KZ + 0.16, r=0.04, wulst=0.01)
    for dz in (-0.3, 0.3):
        kiste('eisen_gruen', KX - 0.72, 0.2, KZ + dz - 0.02, KX - 0.68, 1.05, KZ + dz + 0.02, r=0)
    kiste('eisen_gruen', KX - 0.72, 1.05, KZ - 0.32, KX - 0.68, 1.09, KZ + 0.32, r=0)


def signal():
    x, z = 21.2, -5.0
    kiste('platten', x - 0.25, -1.3, z - 0.25, x + 0.25, -1.0, z + 0.25, r=0)                # Fundament
    dreh('eisen_gruen', [(0.09, -1.0), (0.07, -0.85), (0.07, 2.62)], x, 0, z, 10)           # Mast
    kiste('dunkel', x - 0.15, 2.6, z - 0.225, x + 0.15, 3.6, z + 0.225, r=0.008)           # Gehäuse
    for ly, mat in ((3.3, 'glas_dunkel'), (2.9, 'signal_gruen')):                           # oben rot (aus), unten grün (an)
        rohr(mat, [(x, ly, z + 0.225), (x, ly, z + 0.255)], 0.09, seg=12)
        kiste('dunkel', x - 0.13, ly + 0.1, z + 0.225, x + 0.13, ly + 0.12, z + 0.35, r=0)    # Schute
        kiste('dunkel', x - 0.13, ly - 0.1, z + 0.225, x - 0.11, ly + 0.1, z + 0.33, r=0)
        kiste('dunkel', x + 0.11, ly - 0.1, z + 0.225, x + 0.13, ly + 0.1, z + 0.33, r=0)
    for dx in (-0.17, 0.17):                                                                  # Leiter an der Nordseite
        kiste('eisen_gruen', x + dx - 0.015, -0.9, z - 0.15, x + dx + 0.015, 2.55, z - 0.12, r=0)
    yy = -0.75
    while yy < 2.5:
        kiste('eisen_gruen', x - 0.17, yy, z - 0.14, x + 0.17, yy + 0.025, z - 0.115, r=0)
        yy += 0.3
    for yb in (-0.5, 0.9, 2.2):
        kiste('eisen_gruen', x - 0.17, yb, z - 0.12, x + 0.17, yb + 0.03, z - 0.06, r=0)


def bau():
    material('signal_gruen', '#3ddc84', leuchtet=2.2)
    bahnsteig()
    gleise()
    gelaende()
    dach()
    fassade()
    moebel()
    signal()
