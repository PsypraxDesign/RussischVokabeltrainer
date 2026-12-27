"""Baukasten für altrussische Kirchen (Kreml-Kathedralen, Basilius): Zwiebelkuppel, Trommel, Bogenfeld (закомара), Kielbogen (кокошник), Fensterschlitz, Blendarkaden, Kreuz.
Alle Maße in Metern, App-Koordinaten. wand: 'N','O','S','W' = wohin die Fläche SCHAUT."""
import math

import bmesh

from werkstatt import dreh, fertig, kiste, kugel, rohr, zylinder

AUS = {'S': (0, 1), 'N': (0, -1), 'O': (1, 0), 'W': (-1, 0)}


def ort(wand, a, y, ebene, d):
    """Punkt auf einer Fassade: a = x (N/S) oder z (O/W), ebene = Lage der Wand, d = Abstand nach außen."""
    s = AUS[wand]
    return (a, y, ebene + s[1] * d) if wand in 'NS' else (ebene + s[0] * d, y, a)


def platte(mat, wand, umriss, ebene, d1, d2, **kw):
    """Umriss [(a, y) …] auf der Fassade, von d1 bis d2 herausgezogen (Vorderseite + Kanten)."""
    bm = bmesh.new()
    v = [bm.verts.new(ort(wand, a, y, ebene, d2)) for a, y in umriss]; h = [bm.verts.new(ort(wand, a, y, ebene, d1)) for a, y in umriss]
    bm.faces.new(v)
    n = len(v)
    for i in range(n):
        bm.faces.new([v[i], h[i], h[(i + 1) % n], v[(i + 1) % n]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    s = AUS[wand]; bm.faces.ensure_lookup_table(); bm.normal_update()
    from mathutils import Vector
    if bm.faces[0].normal.dot(Vector((s[0], 0, s[1]))) < 0:                                  # offene Schale: recalc weiß nicht, wo außen ist
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return fertig(bm, mat, scharf=35, **kw)


def bogenlinie(a, y, r, n=12, kiel=0.0, hoch=1.0):
    """Halbkreis von links nach rechts um (a, y); kiel = Höhe der Spitze eines Kielbogens."""
    p = []
    for i in range(n + 1):
        w = math.pi * (1 - i / n)
        spitz = kiel * max(0.0, 1 - abs(math.cos(w)) * 3.0) ** 1.5
        p.append((a + r * math.cos(w), y + r * hoch * math.sin(w) + spitz))
    return p


def ring(mat, wand, a, y, r, breit, ebene, d1, d2, n=12, kiel=0.0, hoch=1.0):
    """Gesims in Bogenform (Archivolte): zwischen r − breit und r."""
    aussen, innen = bogenlinie(a, y, r, n, kiel, hoch), bogenlinie(a, y, r - breit, n, kiel, hoch)
    bm = bmesh.new()
    q = [[bm.verts.new(ort(wand, *p, ebene, d)) for p in linie] for linie, d in ((aussen, d1), (aussen, d2), (innen, d2), (innen, d1))]
    for s, t in zip(q, q[1:]):
        for i in range(n):
            bm.faces.new([s[i], s[i + 1], t[i + 1], t[i]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    from mathutils import Vector
    s = AUS[wand]; bm.faces.ensure_lookup_table(); bm.normal_update()
    if bm.faces[n + n // 2].normal.dot(Vector((s[0], 0, s[1]))) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return fertig(bm, mat, scharf=35)


def zakomara(mat, wand, a, y, r, ebene, tief=0.6, gesims='kr_stein', muschel=None, kiel=0.0, n=12):
    """Bogenfeld am oberen Wandrand: Scheibe, Gesims, auf Wunsch Muschel (Erzengelkathedrale)."""
    platte(mat, wand, bogenlinie(a, y, r, n, kiel), ebene, -tief, 0.0)
    ring(gesims, wand, a, y, r + 0.12, 0.3, ebene, -0.02, 0.22, n, kiel)
    if muschel:
        for i in range(7):
            w = math.pi * (i + 0.5) / 7
            rohr(muschel, [ort(wand, a, y + 0.12, ebene, 0.05), ort(wand, a + (r - 0.35) * math.cos(w), y + (r - 0.35) * math.sin(w), ebene, 0.1)], r * 0.085, seg=6)


def zwiebel(mat, x, y, z, r, hoch=None, seg=24, kreuz_mat='kr_gold', kreuz_h=None, bauch=1.0):
    """Zwiebelkuppel: r = Radius des Bauchs, y = Unterkante. Gibt die Höhe der Spitze zurück."""
    h = hoch or r * 2.3
    prof = [(0.74, 0), (0.86, 0.05), (0.97, 0.14), (1.0, 0.235), (0.965, 0.33), (0.86, 0.43), (0.69, 0.53), (0.48, 0.625), (0.29, 0.72), (0.155, 0.81), (0.075, 0.9), (0.035, 1.0)]
    dreh(mat, [(r * a * (bauch if 0.05 < b < 0.5 else 1), h * b) for a, b in prof], x, y, z, seg, scharf=60)
    if kreuz_mat:
        kreuz(kreuz_mat, x, y + h * 0.97, z, kreuz_h or r * 1.15)
    return y + h


def kreuz(mat, x, y, z, h, achse='x'):
    """Orthodoxes Kreuz mit Kugel: Inschrift-, Haupt- und schräger Fußbalken."""
    d = max(0.018, h * 0.028)
    kugel(mat, h * 0.09, x, y + h * 0.08, z, seg=8, ringe=6)
    def stab(u1, v1, u2, v2):
        p = [(x + u1, y + v1, z), (x + u2, y + v2, z)] if achse == 'x' else [(x, y + v1, z + u1), (x, y + v2, z + u2)]
        rohr(mat, p, d, seg=5)
    stab(0, h * 0.1, 0, h); stab(-h * 0.26, h * 0.68, h * 0.26, h * 0.68); stab(-h * 0.12, h * 0.84, h * 0.12, h * 0.84); stab(-h * 0.15, h * 0.46, h * 0.15, h * 0.36)


def trommel(mat, x, y, z, r, h, fenster=8, dunkel='dunkel', gesims='kr_stein', seg=24, bogen=True):
    """Kuppeltrommel mit Fensterschlitzen und Gesims oben und unten."""
    zylinder(mat, r, h, x, y, z, seg, fase=0.01)
    for yy, rr in ((y - 0.02, r * 1.07), (y + h - r * 0.12, r * 1.09)):
        zylinder(gesims, rr, r * 0.13, x, yy, z, seg, fase=0.02)
    for i in range(fenster):
        w = (i + 0.5) / fenster * 2 * math.pi
        s, c = math.sin(w), math.cos(w)
        schlitz(dunkel, x + s * r * 0.985, y + h * 0.24, z + c * r * 0.985, r * 0.16, h * 0.5, w)


def schlitz(mat, x, y, z, breit, hoch, winkel, dick=0.08, n=6):
    """Schmales Rundbogenfenster in beliebiger Richtung (winkel 0 = schaut nach Süden)."""
    s, c = math.sin(winkel), math.cos(winkel)
    p = [(-breit / 2, 0), (breit / 2, 0), (breit / 2, hoch - breit / 2)] + [(breit / 2 * math.cos(i * math.pi / n), hoch - breit / 2 + breit / 2 * math.sin(i * math.pi / n)) for i in range(1, n)] + [(-breit / 2, hoch - breit / 2)]
    bm = bmesh.new()
    v = [bm.verts.new((x + u * c + s * dick, y + h, z - u * s + c * dick)) for u, h in p]; b = [bm.verts.new((x + u * c, y + h, z - u * s)) for u, h in p]
    bm.faces.new(v)
    for i in range(len(v)):
        bm.faces.new([v[i], b[i], b[(i + 1) % len(v)], v[(i + 1) % len(v)]])
    return fertig(bm, mat, scharf=35)


def fenster(wand, a, y, breit, hoch, ebene, rahmen='kr_stein', glas='kr_glas', rand=0.16, spitz=0.0):
    """Rundbogenfenster mit Rahmen auf einer Fassade; y = Unterkante, hoch = Gesamthöhe."""
    r = breit / 2
    def umriss(rr, u):
        return [(a - rr, u), *bogenlinie(a, y + hoch - r, rr, 8, spitz), (a + rr, u)]
    platte(rahmen, wand, umriss(r + rand, y - rand), ebene, -0.02, 0.1)
    platte(glas, wand, umriss(r, y), ebene, 0.05, 0.125)


def arkaden(wand, a1, a2, y, h, ebene, n, mat='kr_stein', gold=None):
    """Blendarkadenband: kleine Säulen mit Bögen."""
    b = (a2 - a1) / n
    for i in range(n + 1):
        p = ort(wand, a1 + i * b, y, ebene, 0.1); zylinder(mat, b * 0.1, h, *p[:1], y, p[2], 7, fase=0)
    for i in range(n):
        ring(mat, wand, a1 + (i + 0.5) * b, y + h - 0.02, b / 2 + b * 0.08, b * 0.16, ebene, 0.0, 0.18, 6)
        if gold:
            platte(gold, wand, [(a1 + (i + 0.16) * b, y + 0.1), *bogenlinie(a1 + (i + 0.5) * b, y + h - 0.02, b * 0.34, 5), (a1 + (i + 0.84) * b, y + 0.1)], ebene, 0, 0.04)


def portal(wand, a, breit, hoch, ebene, stufen=3, mat='kr_stein', tuer='kr_tuer', bild_feld=None):
    """Stufenportal mit Rundbogen, Tür und kleiner Freitreppe."""
    for i in range(stufen):
        r = breit / 2 + 0.22 * (stufen - i)
        platte(mat, wand, [(a - r, 0), *bogenlinie(a, hoch - breit / 2, r, 10, 0.18 * (stufen - i) / stufen), (a + r, 0)], ebene, -0.02, 0.42 - i * 0.12 if i == 0 else 0.42 + i * 0.1)
    platte(tuer, wand, [(a - breit / 2, 0), *bogenlinie(a, hoch - breit / 2, breit / 2, 10), (a + breit / 2, 0)], ebene, 0, 0.42 + stufen * 0.1)
