"""Baukörper des Supermarkts: Boden, Wände mit Fliesensockel und grünem Schriftband, Kassettendecke, Kugelleuchten,
Eingang / Schaufenster / Ausgang (Glas und Galerie zeichnet die App), alle Schilder an Wand und Decke, Plakate, Pflanzen.
Koordinaten wie in der App: x Ost, y hoch, z Süd."""
import math
import random

import bmesh
import bpy

from kit import bild, blatt, schild
from raum import AUSGANG, BAND, EINGANG, H, LAMPE_Y, LAMPEN, SCHAUFENSTER, TUER_H, X1, X2, Z1, Z2
from werkstatt import dreh, fertig, flaeche, kiste, kugel, rohr

SOCKEL_H, KACHEL_H = 0.10, 1.15                     # Sockelleiste und Oberkante des Fliesensockels
FX1, FX2, FY1, FY2 = SCHAUFENSTER
BALKEN_X = (-6.8, -3.7, -0.65, 2.5, 6.2)            # Unterzüge der Decke: die Lampen sitzen mitten in den Feldern
BALKEN_Z = (-3.45, 0.05, 3.65)
PFLANZEN = [(10.55, 7.55), (-10.55, 7.55), (10.55, -7.55), (-10.55, -7.55)]         # nur in den Ecken, wo niemand geht


# ------------------------------------------------------------------ Helfer für Wände
def wandpunkt(wand, a, y, d):
    """a = Lage entlang der Wand (x bei N/S, z bei O/W), d = Abstand von der Wandfläche in den Raum."""
    return {'N': (a, y, Z1 + d), 'S': (a, y, Z2 - d), 'W': (X1 + d, y, a), 'O': (X2 - d, y, a)}[wand]


def wandflaeche(mat, wand, a1, a2, y1, y2, d=0.0):
    """Ein Viereck an der Wand, sichtbar aus dem Raum."""
    a1, a2 = sorted((a1, a2))
    if wand in 'SW':                                # dort läuft »rechts« andersherum
        a1, a2 = a2, a1
    bm = bmesh.new()
    bm.faces.new([bm.verts.new(wandpunkt(wand, a, y, d)) for a, y in ((a1, y1), (a2, y1), (a2, y2), (a1, y2))])
    return fertig(bm, mat)


def auf(mat, wand, a1, a2, y1, y2, t1, t2, r=0.0, seg=1):
    """Quader an der Wand, von t1 bis t2 in den Raum."""
    p, q = wandpunkt(wand, a1, y1, t1), wandpunkt(wand, a2, y2, t2)
    return kiste(mat, *p, *q, r=r, seg=seg)


def umlauf(mat, y1, y2, t, ecke=True):
    """Leiste rundum; O/W enden vor den N/S-Leisten (sonst flimmern die Ecken)."""
    for w in 'NS':
        auf(mat, w, X1, X2, y1, y2, -0.004, t)
    for w in 'OW':
        auf(mat, w, Z1 + (t if ecke else 0), Z2 - (t if ecke else 0), y1, y2, -0.004, t)


# ------------------------------------------------------------------ Boden, Wände
def boden():
    flaeche('m_boden', X1, Z1, X2, Z2, 0.0)


def waende():
    for w, a1, a2 in (('N', X1, X2), ('O', Z1, Z2), ('W', Z1, Z2)):
        wandflaeche('m_wand', w, a1, a2, 0, H)
    # Süden: ganze Stücke und über/unter den Öffnungen
    for a1, a2, y1, y2 in ((X1, EINGANG[0], 0, H), (EINGANG[0], EINGANG[1], TUER_H, H), (EINGANG[1], FX1, 0, H),
                           (FX1, FX2, 0, FY1), (FX1, FX2, FY2, H), (FX2, AUSGANG[0], 0, H),
                           (AUSGANG[0], AUSGANG[1], TUER_H, H), (AUSGANG[1], X2, 0, H)):
        wandflaeche('m_wand', 'S', a1, a2, y1, y2)


def fliesensockel():
    """Metrofliesen bis 1,15 m mit grüner Abschlussleiste – nur an freien Wandstücken; hinter Kühlregal, Obstregal
    und Theke (die hat ihre eigene Fliesenwand) bleibt es schlicht."""
    stuecke = [('N', X1, -6.62), ('N', 1.42, 3.6), ('N', 10.0, X2),
               ('O', Z1, Z2),
               ('W', Z1, -6.1), ('W', 5.1, Z2),
               ('S', X1, EINGANG[0] - 0.08), ('S', EINGANG[1] + 0.08, FX1 - 0.08),
               ('S', FX2 + 0.08, AUSGANG[0] - 0.08), ('S', AUSGANG[1] + 0.08, X2)]
    for w, a1, a2 in stuecke:
        b1, b2 = a1, a2
        if w in 'OW':                               # an den Ecken enden O/W vor N/S
            b1, b2 = max(a1, Z1 + 0.04), min(a2, Z2 - 0.04)
        wandflaeche('m_kachel', w, b1, b2, SOCKEL_H, KACHEL_H, 0.008)
        auf('m_gruen_d', w, b1, b2, KACHEL_H, KACHEL_H + 0.055, -0.004, 0.032, r=0.012)
        auf('m_gruen_d', w, b1, b2, 0.0, SOCKEL_H, -0.004, 0.022, r=0.006)
    # unter dem Schaufenster
    wandflaeche('m_kachel', 'S', FX1 - 0.08, FX2 + 0.08, SOCKEL_H, 0.855, 0.008)
    auf('m_gruen_d', 'S', FX1 - 0.08, FX2 + 0.08, 0.0, SOCKEL_H, -0.004, 0.022, r=0.006)


def wandfelder():
    """Zarte Stuckrahmen auf den freien Putzflächen."""
    for w, a1, a2 in (('N', -10.45, -7.1), ('N', 1.85, 3.25), ('O', -7.3, -5.4), ('O', -2.9, -2.05), ('O', 0.35, 2.85), ('O', 3.4, 5.9),
                      ('O', 6.4, 7.6), ('S', -10.5, -7.6), ('S', -5.6, -3.8), ('W', 5.5, 7.5), ('W', -7.6, -6.35)):
        y1, y2, b = 1.42, 2.36, 0.045
        for q in ((a1, a2, y1, y1 + b), (a1, a2, y2 - b, y2), (a1, a1 + b, y1 + b, y2 - b), (a2 - b, a2, y1 + b, y2 - b)):
            auf('m_stuck', w, *q, -0.004, 0.018)


def schriftband():
    y1, y2 = BAND
    for w, a1, a2 in (('N', X1, X2), ('O', Z1, Z2), ('W', Z1, Z2)):
        wandflaeche('m_gruen', w, a1, a2, y1, y2, 0.008)
    # Süden: über dem Schaufenster setzt das Band höher an (der Fensterrahmen reicht bis 2,68)
    oben = FY2 + 0.08
    for a1, a2, u in ((X1, FX1 - 0.08, y1), (FX1 - 0.08, FX2 + 0.08, oben), (FX2 + 0.08, X2, y1)):
        wandflaeche('m_gruen', 'S', a1, a2, u, y2, 0.008)
        auf('messing', 'S', a1, a2, u - 0.012, u + 0.008, -0.004, 0.028)
    auf('messing', 'N', X1, X2, y1 - 0.012, y1 + 0.008, -0.004, 0.028)
    for w in 'OW':
        auf('messing', w, Z1 + 0.028, Z2 - 0.028, y1 - 0.012, y1 + 0.008, -0.004, 0.028)
    umlauf('messing', y2 - 0.008, y2 + 0.014, 0.028)


def wandschriften():
    """Die Schrifttafeln sitzen auf dem Band, jede mit feinem Messingrahmen."""
    y, h = 2.79, 0.4
    for feld, w, a, breit in (('w_ovoshchi', 'W', -0.5, 5.2), ('w_moloko', 'N', -2.6, 4.4), ('w_syry', 'N', 6.8, 5.6),
                              ('w_spasibo', 'O', 3.4, 4.4), ('w_dobro', 'S', -6.6, 4.0)):
        x, _, z = wandpunkt(w, a, y, 0.012)
        schild(feld, x, y, z, breit, h, {'N': 'S', 'S': 'N', 'O': 'W', 'W': 'O'}[w])
        l, r = a - breit / 2, a + breit / 2
        for q in ((l - 0.012, r + 0.012, y + h / 2, y + h / 2 + 0.012), (l - 0.012, r + 0.012, y - h / 2 - 0.012, y - h / 2),
                  (l - 0.012, l, y - h / 2, y + h / 2), (r, r + 0.012, y - h / 2, y + h / 2)):
            auf('messing', w, *q, 0.004, 0.02)


# ------------------------------------------------------------------ Decke
def decke():
    flaeche('m_stuck', X1, Z1, X2, Z2, H, unten=True)
    # Gesims: drei Stufen und eine Messinglinie darunter
    umlauf('m_stuck', H - 0.07, H + 0.004, 0.16)
    umlauf('m_stuck', H - 0.14, H - 0.07, 0.09)
    umlauf('m_stuck', H - 0.2, H - 0.14, 0.045)
    umlauf('messing', H - 0.23, H - 0.212, 0.02)
    # Unterzüge: die in x-Richtung laufen durch, die anderen stoßen dagegen
    b, tief = 0.11, 0.09
    for z in BALKEN_Z:
        kiste('m_stuck', X1 + 0.02, H - tief, z - b, X2 - 0.02, H + 0.003, z + b, r=0)
    zs = [Z1] + [z for z in BALKEN_Z] + [Z2]
    for x in BALKEN_X:
        for i in range(len(zs) - 1):
            a = zs[i] + (b if i else 0.02)
            e = zs[i + 1] - (b if i + 1 < len(zs) - 1 else 0.02)
            kiste('m_stuck', x - b, H - tief, a, x + b, H + 0.003, e, r=0)
    # in jedem Feld ein feiner innerer Rahmen
    xs = [X1] + list(BALKEN_X) + [X2]
    for i in range(len(xs) - 1):
        for j in range(len(zs) - 1):
            x1 = xs[i] + (b if i else 0.16); x2 = xs[i + 1] - (b if i + 1 < len(xs) - 1 else 0.16)
            z1 = zs[j] + (b if j else 0.16); z2 = zs[j + 1] - (b if j + 1 < len(zs) - 1 else 0.16)
            e, s, t = 0.2, 0.06, 0.035
            for q in ((x1 + e, z1 + e, x2 - e, z1 + e + s), (x1 + e, z2 - e - s, x2 - e, z2 - e),
                      (x1 + e, z1 + e + s, x1 + e + s, z2 - e - s), (x2 - e - s, z1 + e + s, x2 - e, z2 - e - s)):
                kiste('m_stuck', q[0], H - t, q[1], q[2], H + 0.003, q[3], r=0)


def leuchten():
    """Kugelleuchte: Stuckrosette, Messingteller, Stange, Fassung, Milchglaskugel."""
    for x, z in LAMPEN:
        dreh('m_stuck', [(0.14, -0.022), (0.26, 0.002)], x, H, z, 14)
        dreh('messing', [(0.025, -0.075), (0.08, -0.022)], x, H, z, 8)
        rohr('messing', [(x, LAMPE_Y + 0.18, z), (x, H - 0.06, z)], 0.011, seg=5)
        dreh('messing', [(0.082, 0.126), (0.032, 0.17), (0.014, 0.21)], x, LAMPE_Y, z, 10, offen=True)
        kugel('m_kugel', 0.15, x, LAMPE_Y, z, seg=12, ringe=8)


def technik():
    """Lüftungsgitter und Lautsprecher in der Decke, dezent."""
    for x, z in ((-6.15, -2.85), (3.15, 2.95), (7.15, -2.85)):
        kiste('dunkel', x - 0.25, H - 0.006, z - 0.25, x + 0.25, H + 0.002, z + 0.25, r=0)
        for i in range(7):
            q = z - 0.235 + i * 0.072
            kiste('m_stuck', x - 0.24, H - 0.016, q, x + 0.24, H - 0.006, q + 0.04, r=0)
        for s in (-0.265, 0.265):
            kiste('messing', x + s - 0.015, H - 0.018, z - 0.25, x + s + 0.015, H, z + 0.25, r=0)
    for x, z in ((-1.5, 5.6), (8.6, 0.45)):
        dreh('messing', [(0.095, -0.022), (0.12, -0.016), (0.125, 0)], x, H, z, 16, offen=True)
        dreh('dunkel', [(0.0, -0.034), (0.06, -0.03), (0.097, -0.019)], x, H, z, 16)


# ------------------------------------------------------------------ Eingang, Schaufenster, Ausgang
def tueren():
    for a, b in (EINGANG, AUSGANG):
        t = TUER_H
        # Zarge im Raum
        auf('m_holz_d', 'S', a - 0.08, a + 0.004, 0, t - 0.004, -0.012, 0.03, r=0.008)
        auf('m_holz_d', 'S', b - 0.004, b + 0.08, 0, t - 0.004, -0.012, 0.03, r=0.008)
        auf('m_holz_d', 'S', a - 0.08, b + 0.08, t - 0.004, t + 0.04, -0.012, 0.036, r=0.008)
        auf('messing', 'S', a - 0.004, a + 0.016, 0, t - 0.004, 0.03, 0.04, r=0.003)
        auf('messing', 'S', b - 0.016, b + 0.004, 0, t - 0.004, 0.03, 0.04, r=0.003)
        # Laibung bis kurz vor das Glas der App (z 8,1), Laufschiene, Schwelle
        kiste('m_holz_d', a - 0.04, 0, Z2 + 0.012, a, t, Z2 + 0.09, r=0)
        kiste('m_holz_d', b, 0, Z2 + 0.012, b + 0.04, t, Z2 + 0.09, r=0)
        kiste('m_holz_d', a, t, Z2 + 0.012, b, t + 0.04, Z2 + 0.09, r=0)
        kiste('messing', a, t - 0.045, Z2 + 0.03, b, t, Z2 + 0.08, r=0.004)
        kiste('messing', a, -0.02, Z2, b, 0.004, Z2 + 0.095, r=0)


def schaufenster():
    a, b, y1, y2 = FX1, FX2, FY1, FY2
    auf('m_holz_d', 'S', a - 0.08, a + 0.004, y1, y2 - 0.004, -0.012, 0.03, r=0.008)
    auf('m_holz_d', 'S', b - 0.004, b + 0.08, y1, y2 - 0.004, -0.012, 0.03, r=0.008)
    auf('m_holz_d', 'S', a - 0.08, b + 0.08, y2 - 0.004, y2 + 0.072, -0.012, 0.036, r=0.008)
    kiste('m_holz_d', a - 0.04, y1, Z2 + 0.012, a, y2, Z2 + 0.09, r=0)
    kiste('m_holz_d', b, y1, Z2 + 0.012, b + 0.04, y2, Z2 + 0.09, r=0)
    kiste('m_holz_d', a, y2, Z2 + 0.012, b, y2 + 0.04, Z2 + 0.09, r=0)
    # Fensterbank aus Marmor
    kiste('m_marmor', a - 0.12, y1 - 0.045, Z2 - 0.13, b + 0.12, y1 + 0.004, Z2 + 0.09, r=0.012)
    # Messingsprossen dicht vor dem Glas der App
    n = 3
    for i in range(n + 1):
        x = a + (b - a) * i / n
        x1, x2 = max(a, x - 0.022), min(b, x + 0.022)
        kiste('messing', x1, y1 + 0.004, Z2 + 0.045, x2, y2, Z2 + 0.085, r=0)
    kiste('messing', a + 0.01, y2 - 0.04, Z2 + 0.052, b - 0.01, y2 - 0.003, Z2 + 0.078, r=0)
    kiste('messing', a + 0.01, y1 + 0.007, Z2 + 0.052, b - 0.01, y1 + 0.04, Z2 + 0.078, r=0)


def buchstaben(text, hoch, x, y, z, breit_max):
    """Leuchtende Buchstaben (echte Netze), vom Raum aus lesbar an der Südwand."""
    kurve = bpy.data.curves.new('schrift', 'FONT')
    kurve.body = text; kurve.size = hoch / 0.72; kurve.align_x = 'CENTER'; kurve.resolution_u = 1
    kurve.offset = hoch * 0.022                    # etwas fetter
    ob = bpy.data.objects.new('schrift', kurve); bpy.context.scene.collection.objects.link(ob)
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    pts = [(v.co.x, v.co.y) for v in me.vertices]
    mx = (min(p[0] for p in pts) + max(p[0] for p in pts)) / 2
    my = (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2
    q = min(1.0, breit_max / (max(p[0] for p in pts) - min(p[0] for p in pts)))
    bm = bmesh.new()
    ecken = [bm.verts.new((x - (u - mx) * q, y + (v - my) * q, z)) for u, v in pts]
    for p in me.polygons:
        bm.faces.new([ecken[i] for i in p.vertices])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()
    if sum(f.normal.z * f.calc_area() for f in bm.faces) > 0:          # nach Norden, in den Raum
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(kurve); bpy.data.meshes.remove(me)
    fertig(bm, 'm_led')


def leuchtschilder():
    for text, (a, b) in (('ВХОД', EINGANG), ('ВЫХОД', AUSGANG)):
        x, y = (a + b) / 2, TUER_H + 0.21
        kiste('messing', x - 0.475, y - 0.14, Z2 - 0.05, x + 0.475, y + 0.14, Z2 + 0.004, r=0.012)
        kiste('m_gruen_d', x - 0.45, y - 0.115, Z2 - 0.062, x + 0.45, y + 0.115, Z2 - 0.048, r=0.003)
        buchstaben(text, 0.125, x, y, Z2 - 0.066, 0.74)


# ------------------------------------------------------------------ abgehängte Schilder, Plakate, Pflanzen
def haengeschild(feld, x, z, b, y=2.62, h=0.44):
    kiste('m_gruen_d', x - b / 2, y - h / 2, z - 0.015, x + b / 2, y + h / 2, z + 0.015, r=0)
    schild(feld, x, y, z + 0.017, b, h, 'S'); schild(feld, x, y, z - 0.017, b, h, 'N')
    for q in ((x - b / 2 - 0.018, y - h / 2 - 0.018, x + b / 2 + 0.018, y - h / 2), (x - b / 2 - 0.018, y + h / 2, x + b / 2 + 0.018, y + h / 2 + 0.018),
              (x - b / 2 - 0.018, y - h / 2, x - b / 2, y + h / 2), (x + b / 2, y - h / 2, x + b / 2 + 0.018, y + h / 2)):
        kiste('messing', q[0], q[1], z - 0.024, q[2], q[3], z + 0.024, r=0)
    for d in (-b / 2 + 0.12, b / 2 - 0.12):
        rohr('messing', [(x + d, y + h / 2 + 0.012, z), (x + d, H - 0.002, z)], 0.006, seg=5)
        dreh('messing', [(0.012, -0.03), (0.04, -0.012), (0.045, 0)], x + d, H - (0.09 if any(abs(x + d - bx) < 0.11 for bx in BALKEN_X) or any(abs(z - bz) < 0.11 for bz in BALKEN_Z) else 0), z, 8)


def haengeschilder():
    haengeschild('ovoshchi', -7.9, 1.6, 2.5)
    haengeschild('produkty', -2.2, 2.9, 1.7)
    haengeschild('moloko', -3.6, -6.0, 1.5)
    haengeschild('syry', 6.8, -4.9, 2.5)
    haengeschild('kassa', 6.5, 1.2, 1.4)


PLAKATE = [('plakat1', 'O', -4.05), ('plakat2', 'O', -0.9), ('plakat3', 'S', -6.6)]
PB, PH, PY, PR = 0.84, 1.12, 1.88, 0.055              # Bildmaß, Mitte, Rahmenbreite


def plakate():
    for feld, w, a in PLAKATE:
        b, h = PB / 2, PH / 2
        for q in ((a - b - PR, a + b + PR, PY + h, PY + h + PR), (a - b - PR, a + b + PR, PY - h - PR, PY - h),
                  (a - b - PR, a - b, PY - h, PY + h), (a + b, a + b + PR, PY - h, PY + h)):
            auf('m_holz_d', w, *q, -0.004, 0.045, r=0.012)
        for q in ((a - b, a + b, PY + h - 0.012, PY + h), (a - b, a + b, PY - h, PY - h + 0.012),
                  (a - b, a - b + 0.012, PY - h + 0.012, PY + h - 0.012), (a + b - 0.012, a + b, PY - h + 0.012, PY + h - 0.012)):
            auf('messing', w, *q, 0.012, 0.03)
        x, y, z = wandpunkt(w, a, PY, 0.016)
        schild(feld, x, y, z, PB, PH, {'N': 'S', 'S': 'N', 'O': 'W', 'W': 'O'}[w])


def pflanzen():
    zufall = random.Random(11)
    for x, z in PFLANZEN:
        dreh('m_ton', [(0.17, 0), (0.19, 0.02), (0.25, 0.42), (0.28, 0.43), (0.28, 0.5), (0.245, 0.5)], x, 0, z, 16, offen=True)
        dreh('dunkel', [(0.25, 0.455), (0.0, 0.47)], x, 0, z, 16, offen=True)
        rohr('m_holz_d', [(x, 0.44, z), (x + 0.02, 0.85, z - 0.01), (x - 0.01, 1.3, z + 0.01)], 0.022, seg=6)
        # Blätter in Stockwerken, außen überhängend; zur Wand hin kürzer
        for i in range(58):
            t = i / 57
            y = 0.66 + 0.78 * t + zufall.random() * 0.05
            w = i * 137.5 + zufall.random() * 20
            lang = 0.36 - 0.13 * t + zufall.random() * 0.06
            r = math.radians(w)
            frei = min((X2 - abs(x)) / max(1e-3, abs(math.sin(r))), (Z2 - abs(z)) / max(1e-3, abs(math.cos(r))))
            if math.sin(r) * x > 0 and abs(math.sin(r)) * lang > X2 - abs(x) - 0.03 or math.cos(r) * z > 0 and abs(math.cos(r)) * lang > Z2 - abs(z) - 0.03:
                lang = max(0.14, min(lang, frei - 0.03))
            blatt(x + 0.02 * math.sin(r), y, z + 0.02 * math.cos(r), w, lang, 0.14 - 0.04 * t, 0.55 + 0.9 * t, 0.75, mat='m_blatt', teile=3)


def bau():
    boden(); waende(); fliesensockel(); wandfelder(); schriftband(); wandschriften()
    decke(); leuchten(); technik()
    tueren(); schaufenster(); leuchtschilder()
    haengeschilder(); plakate(); pflanzen()
