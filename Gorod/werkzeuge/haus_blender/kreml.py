"""Kreml, Kathedralenplatz (Собо́рная пло́щадь), verdichtet: Bauten etwa in halber Größe, Kanone und Glocke näher herangerückt.
Norden Успенский, Süden Архангельский, Südwesten Благовещенский, Westen Гранови́тая пала́та, Osten Ива́н Вели́кий. Fakten: kreml_quellen.md."""
import math

import kirche as ki
import kit
import stoffe
import texturen  # noqa: F401
import werkstatt as w
from kit import bild, ding, dreh_bild, draussen, gruppe, hindernis, tafel, zone
from werkstatt import dreh, flaeche, kiste, kugel, material, rohr, zylinder

AUGEN = [(11.5, -37, 43, -13)]
RASTER = 1.6
MITTEL = 0.62
WELT = (0.62, 0.72, 0.9)
GROB = {'kr_pflaster': 0.35, 'kr_ziegel': 0.2, 'kr_dach': 0.3, 'kr_weiss': 0.8}
FLAECHEN = kit.flaechen_json


def stoffe_kreml():
    m = material
    m('kr_weiss', '#f0ebdd', 'korn', 1.2, glanz=0.05, rau=0.9)
    m('kr_stein', '#dccfb4', 'korn', 1.0, glanz=0.08, rau=0.8)
    m('kr_gold', '#e9b23c', metall=True, glanz=1.0, rau=0.2)
    m('kr_silber', '#bfc6cb', metall=True, glanz=0.8, rau=0.35)
    m('kr_glas', '#2c3846', glanz=0.8, rau=0.1)
    m('kr_tuer', '#6e4a2c', 'holz', 0.8, glanz=0.3, rau=0.5)
    m('kr_dach', '#5f7f63', 'korn', 1.5, glanz=0.2, rau=0.5)
    m('kr_ziegel', '#ffffff', 'ziegel', 1.6, laengs=False)
    m('kr_pflaster', '#e9e2d6', 'pflaster', 2.4, laengs=False)
    m('kr_bronze', '#6b6148', metall=True, glanz=0.7, rau=0.4)
    m('kr_eisen', '#30343a', glanz=0.5, rau=0.4)
    m('kr_granit', '#8d8780', 'korn', 0.6, glanz=0.4, rau=0.4)
    m('kr_rubin', '#d8202c', leuchtet=0.9)


def bau():
    stoffe.alles(); stoffe_kreml(); tafel('kreml'); draussen(60, 52, 46)
    kit.RAUM['raum'] = [0, 0, -52, 60, 46, 0]
    with ding('mostovaya', frei=True):
        flaeche('kr_pflaster', -14, -62, 74, 12, 0)
    uspenskiy(); arkhangelskiy(); blagoveshchenskiy(); palata(); ivan(); pushka(); kolokol(); mauer(); kleines()
    zone('nebo', -17, 6, -66, 77, 50, -64.5); zone('nebo', -17, 6, 14.5, 77, 50, 16); zone('nebo', -17, 6, -66, -15.5, 50, 16); zone('nebo', 75.5, 6, -66, 77, 50, 16)
    zone('nebo', -17, 49, -66, 77, 51, 16)
    w.sonne((0.42, -0.62, -0.66), 4.2, (1.0, 0.93, 0.8))


def kuppel(x, y, z, r, h, mat='kr_gold', fenster=8, trommel='kr_weiss', seg=22):
    with ding('baraban', frei=True):
        ki.trommel(trommel, x, y, z, r * 0.8, h, fenster, 'kr_glas', 'kr_stein', seg)
    with ding('kupol', frei=True):
        ki.zwiebel(mat, x, y + h, z, r, seg=seg, kreuz_mat=None)
    with ding('krest', frei=True):
        ki.kreuz('kr_gold', x, y + h + r * 2.23, z, r * 1.25)


def uspenskiy():
    """Mariä-Entschlafens-Kathedrale: glatte Wand, vier Bogenfelder, Arkadenband, fünf Kuppeln, Portal mit Fresko."""
    x1, x2, z1, z2, h = 17, 38, -52, -39, 11.0
    b = (x2 - x1) / 4
    with ding('uspenskiy'):
        kiste('kr_weiss', x1, 0, z1, x2, h, z2, r=0)
    with ding('uspenskiy', frei=True):
        kiste('kr_stein', x1 - 0.15, 0, z1, x2 + 0.15, 0.7, z2 + 0.15, r=0.03)
        for i in range(5):
            x = x1 + i * b; kiste('kr_weiss', x - 0.35, 0.7, z2, x + 0.35, h, z2 + 0.32, r=0.03)
            kiste('kr_stein', x - 0.45, h - 0.35, z2, x + 0.45, h, z2 + 0.42, r=0.03)
        for i in range(4):
            ki.zakomara('kr_weiss', 'S', x1 + (i + 0.5) * b, h, b / 2 - 0.12, z2)
        for i in range(3):
            ki.zakomara('kr_weiss', 'O', z1 + (i + 0.5) * 13 / 3, h, 13 / 6 - 0.12, x2)
        ki.arkaden('S', x1 + 0.4, x2 - 0.4, 4.6, 1.5, z2, 24)
    with ding('krysha', frei=True):
        kiste('kr_dach', x1 + 0.6, h, z1 + 0.5, x2 - 0.6, h + 1.7, z2 - 0.6, r=0.6, seg=2)
    for i in range(4):
        with ding('okno', frei=True):
            ki.fenster('S', x1 + (i + 0.5) * b, 7.4, 0.55, 2.4, z2)
        if i != 1:
            with ding('okno', frei=True):
                ki.fenster('S', x1 + (i + 0.5) * b, 1.9, 0.5, 2.0, z2)
    xp = x1 + 1.5 * b
    with ding('dver', frei=True):
        ki.portal('S', xp, 1.7, 3.6, z2)
    with ding('ikona', frei=True):
        kiste('kr_stein', xp - 2.2, 4.75, z2 + 0.2, xp + 2.2, 6.75, z2 + 0.36, r=0.02)
        bild('fresko', (xp - 2.08, 4.85, z2 + 0.37), (xp + 2.08, 4.85, z2 + 0.37), (xp + 2.08, 6.65, z2 + 0.37), (xp - 2.08, 6.65, z2 + 0.37))
    xm, zm = (x1 + x2) / 2, (z1 + z2) / 2
    kuppel(xm, h + 1.6, zm, 2.5, 4.4)
    for dx in (-5.6, 5.6):
        for dz in (-3.6, 3.6):
            kuppel(xm + dx, h + 1.4, zm + dz, 1.8, 3.4)


def arkhangelskiy():
    """Erzengel-Kathedrale: Renaissance-Gesimse, Muscheln in den Bogenfeldern, silberne Kuppeln um eine goldene."""
    x1, x2, z1, z2, h = 24, 40, -12, 2, 9.4
    n = 5; b = (x2 - x1) / n
    with ding('arkhangelskiy'):
        kiste('kr_weiss', x1, 0, z1, x2, h, z2, r=0)
    with ding('arkhangelskiy', frei=True):
        kiste('kr_stein', x1 - 0.15, 0, z1 - 0.15, x2 + 0.15, 0.8, z2, r=0.03)
        for y in (4.9, h - 0.4):
            kiste('kr_stein', x1 - 0.3, y, z1 - 0.45, x2 + 0.3, y + 0.4, z1, r=0.06, seg=2); kiste('kr_stein', x1 - 0.45, y, z1 - 0.3, x1, y + 0.4, z2, r=0.06)
        for i in range(n + 1):
            x = x1 + i * b
            for ya, yb in ((0.8, 4.9), (5.3, h - 0.4)):
                kiste('kr_stein', x - 0.28, ya, z1 - 0.3, x + 0.28, yb, z1, r=0.03); kiste('kr_stein', x - 0.4, yb - 0.4, z1 - 0.4, x + 0.4, yb, z1, r=0.04)
    for i in range(n):
        with ding('rakushka', frei=True):
            ki.zakomara('kr_weiss', 'N', x1 + (i + 0.5) * b, h, b / 2 - 0.1, z1, muschel='kr_stein')
        if i != 2:
            with ding('okno', frei=True):
                ki.fenster('N', x1 + (i + 0.5) * b, 5.9, 0.5, 2.2, z1)
    with ding('krysha', frei=True):
        kiste('kr_dach', x1 + 0.4, h, z1 + 0.6, x2 - 0.4, h + 1.2, z2 - 0.5, r=0.5, seg=2)
    with ding('dver', frei=True):
        ki.portal('N', (x1 + x2) / 2, 1.5, 3.4, z1)
    xm, zm = 32, -5
    kuppel(xm, h + 1.1, zm, 2.1, 4.0)
    for dx in (-4.4, 4.4):
        for dz in (-3.4, 3.4):
            kuppel(xm + dx, h + 1.0, zm + dz, 1.5, 3.0, 'kr_silber')


def blagoveshchenskiy():
    """Mariä-Verkündigungs-Kathedrale: neun goldene Kuppeln, Kielbögen gestaffelt, Galerie mit Freitreppe."""
    x1, x2, z1, z2 = 1, 11, -14, -3
    with ding('blagoveshchenskiy'):
        kiste('kr_weiss', x1, 0, z1, x2, 5.2, z2, r=0); kiste('kr_weiss', x1 + 1.6, 5.2, z1 + 1.6, x2 - 1.6, 9.2, z2 - 1.6, r=0)
    with ding('blagoveshchenskiy', frei=True):
        for y in (0, 4.8):
            kiste('kr_stein', x1 - 0.1, y, z1 - 0.2, x2 + 0.2, y + 0.5, z2 + 0.1, r=0.05)
        ki.arkaden('O', z1 + 0.3, z2 - 0.3, 3.2, 1.0, x2, 12); ki.arkaden('N', x1 + 0.3, x2 - 0.3, 3.2, 1.0, z1, 11)
        for i in range(3):
            ki.zakomara('kr_weiss', 'O', z1 + 1.6 + (i + 0.5) * 7.8 / 3, 9.2, 1.2, x2 - 1.6, kiel=0.55); ki.zakomara('kr_weiss', 'N', x1 + 1.6 + (i + 0.5) * 6.8 / 3, 9.2, 1.05, z1 + 1.6, kiel=0.5)
        for i in range(2):
            ki.zakomara('kr_weiss', 'O', -8.5 + (i - 0.5) * 2.2, 10.7, 0.95, x2 - 2.6, kiel=0.5)
    with ding('krysha', frei=True):
        kiste('kr_dach', x1 + 0.2, 5.2, z1 + 0.2, x2 - 0.2, 5.75, z2 - 0.2, r=0.25); kiste('kr_dach', x1 + 2, 9.2, z1 + 2, x2 - 2, 11, z2 - 2, r=0.6, seg=2)
    for a in (-11.5, -8.5, -5.5):
        with ding('okno', frei=True):
            ki.fenster('O', a, 6.3, 0.45, 1.9, x2 - 1.6)
    with ding('dver', frei=True):
        ki.portal('N', 7, 1.4, 2.9, z1, 2)
    kuppel(6, 10.9, -8.5, 1.45, 3.2, seg=18)
    for dx in (-2.4, 2.4):
        for dz in (-2.8, 2.8):
            kuppel(6 + dx, 10.4, -8.5 + dz, 0.95, 2.1, fenster=6, seg=14)
    for x in (x1 + 1.1, x2 - 1.1):
        for z in (z1 + 1.1, z2 - 1.1):
            kuppel(x, 5.6, z, 0.95, 1.9, fenster=6, seg=14)


def palata():
    """Facettenpalast: Fassade aus Diamantquadern, Rundbogenfenster mit Säulchen, rote Paradetreppe links."""
    import bmesh
    x2, z1, z2, h = 9.5, -37, -20, 9.0
    with ding('palata'):
        kiste('kr_stein', 0, 0, z1, x2, h, z2, r=0)
    with ding('palata', frei=True):
        bm = bmesh.new(); nz, ny = 26, 11; dz, dy, y0 = (z2 - z1) / nz, 0.6, 1.9
        for i in range(nz):
            for j in range(ny):
                a, y = z1 + i * dz, y0 + j * dy
                if any(abs(a + dz / 2 - f) < 1.0 and 3.4 < y + 0.3 < 7.4 for f in (-34.6, -31, -26, -22.4)):
                    continue
                e = [bm.verts.new((x2 + 0.02, yy, zz)) for zz, yy in ((a + dz, y), (a, y), (a, y + dy), (a + dz, y + dy))]; s = bm.verts.new((x2 + 0.17, y + dy / 2, a + dz / 2))
                for k in range(4):
                    bm.faces.new([e[k], e[(k + 1) % 4], s])
        w.fertig(bm, 'kr_stein', scharf=10)
        kiste('kr_weiss', 0, h, z1 - 0.2, x2 + 0.4, h + 0.5, z2 + 0.2, r=0.08, seg=2); kiste('kr_weiss', 0, 1.4, z1 - 0.1, x2 + 0.2, 1.8, z2 + 0.1, r=0.05)
    for a in (-34.6, -31, -26, -22.4):
        with ding('okno', frei=True):
            ki.fenster('O', a, 3.7, 1.0, 3.0, x2, rand=0.35)
            for s in (-1, 1):
                zylinder('kr_weiss', 0.11, 2.6, x2 + 0.25, 3.6, a + s * 0.72, 10)
    with ding('krysha', frei=True):
        bm = bmesh.new()
        p = [bm.verts.new(q) for q in ((x2 + 0.3, h + 0.5, z1 - 0.1), (x2 + 0.3, h + 0.5, z2 + 0.1), (0, h + 0.5, z2 + 0.1), (0, h + 0.5, z1 - 0.1), (4.8, h + 4, z1 + 4), (4.8, h + 4, z2 - 4))]
        for f in ((0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)):
            bm.faces.new([p[k] for k in f])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); w.fertig(bm, 'kr_dach')
    with ding('lestnitsa'):                                    # Красное крыльцо
        for i in range(12):
            kiste('kr_weiss', 9.6 - 0.02 * i, i * 0.24, -19.6 + i * 0.36, 12.2, (i + 1) * 0.24, -15.2, r=0.015)
    with ding('perila', frei=True):
        for x in (12.1,):
            for i in range(0, 12, 2):
                kiste('kr_stein', x - 0.1, i * 0.24 + 0.2, -19.5 + i * 0.36, x + 0.1, i * 0.24 + 1.2, -19.2 + i * 0.36, r=0.02)
            rohr('kr_stein', [(x, 1.3, -19.5), (x, 4.0, -15.2)], 0.09)


def achteck(mat, r, h, x, y, z, **kw):
    return dreh(mat, [(r, 0), (r, h)], x, y, z, 8, scharf=20, **kw)


def ivan():
    """Glockenturm Iwan der Große: drei Achtecke mit offenen Glockenstuben, Inschriftbänder, goldene Kuppel; nördlich der Glockenstuhl."""
    x, z = 49, -25
    y = 0
    for r, h in ((4.0, 12.5), (3.1, 8.5), (2.2, 5.0)):
        with ding('kolokolnya', frei=y > 0):
            achteck('kr_weiss', r, h - 3, x, y, z); achteck('kr_stein', r + 0.22, 0.45, x, y + h - 3.3, z); achteck('kr_weiss', r * 0.55, 3, x, y + h - 3, z)
            for i in range(8):
                a = (i + 0.0) * math.pi / 4; zylinder('kr_weiss', r * 0.17, 2.6, x + math.sin(a) * r * 0.86, y + h - 2.95, z + math.cos(a) * r * 0.86, 8)
            achteck('kr_weiss', r, 0.7, x, y + h - 0.6, z); achteck('kr_stein', r + 0.25, 0.3, x, y + h, z)
        for i in range(8):
            a = (i + 0.5) * math.pi / 4
            with ding('kolokola', frei=True):
                q = r * 0.24; dreh('kr_bronze', [(q, 0), (q * 0.78, q * 0.4), (q * 0.6, q * 1.1), (q * 0.3, q * 1.45), (0.03, q * 1.5)], x + math.sin(a) * r * 0.74, y + h - 2.1, z + math.cos(a) * r * 0.74, 12)
        with ding('okno', frei=True):
            for i in range(8):
                a = (i + 0.5) * math.pi / 4; ki.schlitz('kr_glas', x + math.sin(a) * r * 0.9, y + (h - 3) * 0.45, z + math.cos(a) * r * 0.9, 0.45, 1.8, a, 0.1)
        y += h + 0.3
    with ding('kolokolnya', frei=True):
        for i in range(12):
            a = i * math.pi / 6; kiste('kr_weiss', x + math.sin(a) * 1.9 - 0.3, y, z + math.cos(a) * 1.9 - 0.3, x + math.sin(a) * 1.9 + 0.3, y + 1.0, z + math.cos(a) * 1.9 + 0.3, r=0.2)
        zylinder('kr_weiss', 1.75, 4.6, x, y, z, 24); zylinder('kr_stein', 1.9, 0.3, x, y + 4.4, z, 24)
    with ding('nadpis', frei=True):
        for i in range(3):
            zylinder('kr_eisen', 1.8, 0.62, x, y + 2.0 + i * 0.78, z, 24); zylinder('kr_gold', 1.82, 0.34, x, y + 2.14 + i * 0.78, z, 24)
    with ding('kupol', frei=True):
        ki.zwiebel('kr_gold', x, y + 4.7, z, 2.5, seg=28, kreuz_mat=None)
    with ding('krest', frei=True):
        ki.kreuz('kr_gold', x, y + 4.7 + 5.6, z, 3.0, 'z')
    with ding('zvonnitsa'):
        kiste('kr_weiss', 45.6, 0, -45, 53, 12.5, -29.3, r=0)
    with ding('zvonnitsa', frei=True):
        for yy in (0, 5.2, 12.2):
            kiste('kr_stein', 45.3, yy, -45.2, 45.7, yy + 0.5, -29.2, r=0.05)
    for a in (-42.6, -39, -35.4, -31.8):
        with ding('arka', frei=True):
            ki.fenster('W', a, 6.2, 2.2, 5.0, 45.6, rand=0.3)
        with ding('kolokola', frei=True):
            dreh('kr_bronze', [(0.8, 0), (0.62, 0.35), (0.48, 1.0), (0.24, 1.3), (0.03, 1.35)], 45.35, 8.0, a, 14)
        if a != -35.4:
            with ding('okno', frei=True):
                ki.fenster('W', a, 2.2, 0.6, 2.0, 45.6)
    with ding('dver', frei=True):
        ki.portal('W', -35.4, 1.5, 3.4, 45.6, 2)
    kuppel(49.3, 12.6, -37.2, 2.0, 3.6)


def pushka():
    """Zarenkanone: verziertes Rohr auf gusseiserner Lafette, davor vier Kugeln."""
    x, z = 38.6, -34.2
    with gruppe((x, 0, z), -62):                                # Mündung schaut nach Südwesten in den Platz
        with ding('postament'):
            kiste('kr_granit', x - 1.5, 0, z - 2.7, x + 1.5, 0.28, z + 3.9, r=0.03)
        with ding('lafet'):
            for s in (-1, 1):
                kiste('kr_eisen', x + s * 0.66 - 0.1, 0.65, z - 2.3, x + s * 0.66 + 0.1, 1.45, z + 1.2, r=0.06)
                rohr('kr_eisen', [(x + s * 0.78, 0.8, z - 2.1), (x + s * 0.78, 1.25, z - 1.4), (x + s * 0.78, 0.85, z - 0.7), (x + s * 0.78, 1.3, z), (x + s * 0.78, 0.9, z + 0.8)], 0.05, rund=0.2)
            for zz in (-1.3, 0.8):
                rohr('kr_eisen', [(x - 1.2, 0.98, z + zz), (x + 1.2, 0.98, z + zz)], 0.09)
    with gruppe((x, 0, z), -62):
        for zz, r in ((-1.3, 0.55), (0.8, 0.72)):
            for s in (-1, 1):
                with ding('koleso', frei=True):
                    q = [(x + s * 1.08, 0.28 + 0.72 + r * math.sin(i * math.pi / 10), z + zz + r * math.cos(i * math.pi / 10)) for i in range(21)]
                    rohr('kr_eisen', q, 0.075, seg=6); kugel('kr_eisen', 0.16, x + s * 1.1, 1.0, z + zz, seg=10)
                    for i in range(8):
                        a = i * math.pi / 4; rohr('kr_eisen', [(x + s * 1.08, 1.0, z + zz), (x + s * 1.08, 1.0 + r * math.sin(a), z + zz + r * math.cos(a))], 0.04, seg=5)
        with ding('pushka'):
            prof = [(0.05, 0), (0.55, 0.05), (0.62, 0.2), (0.6, 0.5), (0.66, 0.55), (0.66, 0.65), (0.6, 0.7), (0.6, 1.9), (0.67, 1.95), (0.67, 2.08), (0.61, 2.12), (0.63, 3.6), (0.7, 3.66), (0.7, 3.8), (0.64, 3.85), (0.64, 4.7), (0.74, 4.78), (0.74, 5.0), (0.52, 5.02)]
            t = [dreh('kr_bronze', prof, 0, 0, 0, 28, offen=True), dreh_bild('kanone', [(0.612, 0.8), (0.612, 1.8)], 0, 0, 0, 28, mat='w_bilder'), dreh_bild('kanone', [(0.632, 2.3), (0.642, 3.5)], 0, 0, 0, 28, mat='w_bilder'),
                 zylinder('kr_eisen', 0.5, 0.02, 0, 4.6, 0, 24)]
            from mathutils import Matrix
            from werkstatt import P
            lage = Matrix.Translation(P(x, 1.55, z - 2.0)) @ Matrix.Rotation(math.radians(84), 4, 'X')
            for o in t:
                o.data.transform(lage)
    with gruppe((x, 0, z), -62):
        for i, (dx, y, dz) in enumerate(((-0.42, 0.68, 2.9), (0.42, 0.68, 2.9), (0, 0.68, 3.45), (0, 1.32, 3.08))):
            with ding('yadro'):
                kugel('kr_eisen', 0.4, x + dx, y, z + dz, seg=18, ringe=12)
    with ding('tablichka'):
        kiste('kr_granit', 35.0, 0, -36.4, 35.9, 0.9, -36.25, r=0.02)
        bild('schild1', (35.05, 0.32, -36.24), (35.85, 0.32, -36.24), (35.85, 0.85, -36.24), (35.05, 0.85, -36.24))


def kolokol():
    """Zarenglocke auf achteckigem Sockel; Bruchstück lehnt davor (Nordwestseite)."""
    x, z = 40.6, -17.2
    with ding('postament'):
        achteck('kr_granit', 2.7, 0.55, x, 0, z); achteck('kr_granit', 2.45, 0.35, x, 0.55, z)
    prof = [(2.35, 0), (2.38, 0.18), (2.2, 0.6), (1.9, 1.3), (1.68, 2.1), (1.52, 2.9), (1.4, 3.25), (1.0, 3.5), (0.45, 3.62)]
    with ding('kolokol'):
        import bmesh
        ob = dreh('kr_bronze', prof, x, 0.9, z, 40, offen=True)
        bm = bmesh.new(); bm.from_mesh(ob.data)                 # Loch, wo das Stück fehlt: nach Nordwesten
        weg = []
        for f in bm.faces:
            c = f.calc_center_median(); a = math.atan2(c.x - x, -c.y - z) if ob.matrix_world.is_identity else 9
            if abs(((a - math.radians(-128) + math.pi) % (2 * math.pi)) - math.pi) < math.radians(17) and c.z < 0.9 + 1.7:
                weg.append(f)
        print('Loch in der Glocke:', len(weg))
        bmesh.ops.delete(bm, geom=weg, context='FACES'); bm.to_mesh(ob.data); bm.free()
        dreh('kr_eisen', [(1.35, 3.2), (1.6, 2.1), (2.1, 0.6), (2.25, 0.02)], x, 0.9, z, 32, offen=True)
        dreh_bild('glockenrelief', [(1.93, 1.32), (1.545, 2.85)], x, 0.9, z, 36, mat='w_bilder')
        for i in range(6):
            a = i * math.pi / 3; rohr('kr_bronze', [(x + math.sin(a) * 0.35, 4.45, z + math.cos(a) * 0.35), (x + math.sin(a) * 0.42, 4.85, z + math.cos(a) * 0.42), (x, 5.05, z)], 0.09, rund=0.12)
    with ding('derzhava', frei=True):
        kugel('kr_gold', 0.3, x, 5.3, z); ki.kreuz('kr_gold', x, 5.5, z, 0.75)
    with ding('oskolok'):
        import bmesh
        bm = bmesh.new(); n = 7
        aussen = [[bm.verts.new((37.0 + (r0 := (2.35 - 0.33 * v)) * 0 + (u - n / 2) * 0.21 * (1 - 0.1 * v * v), 0.02 + v * 0.62, -19.9 + d - v * 0.2 + 0.05 * (u - n / 2) ** 2 * 0.35)) for u in range(n + 1)] for d in (0, 0.26) for v in range(4)]
        for s in (0, 4):
            for v in range(3):
                for u in range(n):
                    bm.faces.new([aussen[s + v][u], aussen[s + v][u + 1], aussen[s + v + 1][u + 1], aussen[s + v + 1][u]])
        for v in range(3):
            for u in (0, n):
                bm.faces.new([aussen[v][u], aussen[v + 1][u], aussen[4 + v + 1][u], aussen[4 + v][u]])
        for v in (0, 3):
            for u in range(n):
                bm.faces.new([aussen[v][u], aussen[v][u + 1], aussen[4 + v][u + 1], aussen[4 + v][u]])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); w.fertig(bm, 'kr_bronze')
    with ding('tablichka'):
        kiste('kr_granit', 35.0, 0, -15.6, 35.9, 0.9, -15.45, r=0.02)
        bild('schild2', (35.9, 0.32, -15.61), (35.0, 0.32, -15.61), (35.0, 0.85, -15.61), (35.9, 0.85, -15.61))


def mauer():
    """Kremlmauer mit Schwalbenschwanz-Zinnen und Erlöserturm hinten im Osten."""
    for wand, a1, a2, e in (('W', -62, 12, 72), ('S', -14, 72, -62), ('O', -62, 12, -13), ('N', -14, 72, 11)):
        with ding('stena', frei=True):
            if wand in 'OW':
                kiste('kr_ziegel', e, 0, a1, e + 1.2, 5, a2, r=0)
            else:
                kiste('kr_ziegel', a1, 0, e, a2, 5, e + 1.2, r=0)
        with ding('zubtsy', frei=True):
            a = a1 + 0.4
            while a < a2 - 1:
                u = [(a, 5), (a + 1.1, 5), (a + 1.1, 6.6), (a + 0.55, 6.15), (a, 6.6)]
                ki.platte('kr_ziegel', wand, u, e if wand in 'WN' else e + 1.2, -0.5, 0.0); a += 1.9
    x, z = 68, -10
    with ding('bashnya', frei=True):
        kiste('kr_ziegel', x - 4, 0, z - 4, x + 4, 14, z + 4, r=0); kiste('kr_stein', x - 4.2, 13.4, z - 4.2, x + 4.2, 14.2, z + 4.2, r=0.1)
        kiste('kr_ziegel', x - 2.7, 14, z - 2.7, x + 2.7, 21, z + 2.7, r=0); kiste('kr_stein', x - 2.9, 20.6, z - 2.9, x + 2.9, 21.2, z + 2.9, r=0.1)
        for i in range(4):
            ki.zakomara('kr_ziegel', 'W', z - 3 + i * 2, 14.2, 0.9, x - 4, 0.3, kiel=0.4)
        for i in range(8):
            a = i * math.pi / 4; zylinder('kr_stein', 0.25, 3, x + math.sin(a) * 2, 21, z + math.cos(a) * 2, 8)
        zylinder('kr_ziegel', 1.4, 3, x, 21, z, 8)
        achteck('kr_dach', 2.5, 0.4, x, 24, z); dreh('kr_dach', [(2.4, 0), (0.25, 9)], x, 24.3, z, 8, scharf=20)
    with ding('kuranty', frei=True):
        from werkstatt import P
        import mathutils
        for o in (zylinder('kr_eisen', 2.0, 0.15, 0, 0, 0, 32), dreh('kr_gold', [(1.85, 0.16), (1.85, 0.2), (2.05, 0.2), (2.05, 0.1)], 0, 0, 0, 32, offen=True), *[kiste('kr_gold', 1.4 * math.sin(i * math.pi / 6) - 0.09, 0.15, 1.4 * math.cos(i * math.pi / 6) - 0.09, 1.4 * math.sin(i * math.pi / 6) + 0.09, 0.2, 1.4 * math.cos(i * math.pi / 6) + 0.09, r=0) for i in range(12)],
                  kiste('kr_gold', -0.06, 0.2, -1.4, 0.06, 0.24, 0.1, r=0), kiste('kr_gold', -0.1, 0.2, -0.08, 1.0, 0.24, 0.08, r=0)):
            o.matrix_world = mathutils.Matrix.Translation(P(x - 2.72, 17.6, z)) @ mathutils.Matrix.Rotation(math.radians(-90), 4, 'Y') @ mathutils.Matrix.Rotation(math.radians(-90), 4, 'Z') @ o.matrix_world
    with ding('zvezda', frei=True):
        p = [((1.5 if i % 2 == 0 else 0.62) * math.sin(i * math.pi / 5), (1.5 if i % 2 == 0 else 0.62) * math.cos(i * math.pi / 5)) for i in range(10)]
        ki.platte('kr_rubin', 'W', [(z + a, 34.8 + b) for a, b in p], x, -0.12, 0.12)


def kleines():
    for x, z in ((14.5, -35.4), (14.5, -15.6), (30.5, -15.0), (40.6, -26)):
        with ding('fonar'):
            dreh('kr_eisen', [(0.22, 0), (0.2, 0.25), (0.08, 0.5), (0.055, 3.2), (0.12, 3.3)], x, 0, z, 12); rohr('kr_eisen', [(x - 0.55, 3.25, z), (x + 0.55, 3.25, z)], 0.035)
        with ding('fonar', frei=True):
            for s in (-0.55, 0, 0.55):
                kugel('h_schirm', 0.17, x + s, 3.5 + (0.25 if s == 0 else 0), z, seg=12)
    for x, z, ry in ((19.2, -36.6, 0), (22.4, -14.2, 180)):
        with gruppe((x, 0, z), ry):
            with ding('skameyka'):
                for i in range(4):
                    kiste('h_brett', x - 1, 0.44, z - 0.24 + i * 0.13, x + 1, 0.48, z - 0.14 + i * 0.13, r=0.008)
                for i in range(3):
                    kiste('h_brett', x - 1, 0.58 + i * 0.13, z - 0.32, x + 1, 0.68 + i * 0.13, z - 0.28, r=0.008)
                for s in (-0.8, 0.8):
                    kiste('kr_eisen', x + s - 0.03, 0, z - 0.32, x + s + 0.03, 0.44, z + 0.26, r=0.01); kiste('kr_eisen', x + s - 0.03, 0.44, z - 0.36, x + s + 0.03, 0.95, z - 0.32, r=0.01)
    with ding('urna'):
        dreh('kr_eisen', [(0.2, 0), (0.24, 0.6), (0.26, 0.62), (0.2, 0.64)], 21.2, 0, -36.7, 14)
    with ding('karta'):                                         # Plan des Kremls, nahe am Start
        for s in (0, 1.5):
            zylinder('kr_eisen', 0.04, 1.9, 24.2 + s, 0, -16.2, 10)
        kiste('kr_eisen', 24.15, 0.78, -16.23, 25.75, 1.92, -16.18, r=0.01)
        bild('plan', (25.7, 0.8, -16.24), (24.2, 0.8, -16.24), (24.2, 1.88, -16.24), (25.7, 1.88, -16.24))
    for x, z in ((13.4, -38.4), (42.6, -38.4), (42.6, -13.4)):
        with ding('klumba'):
            dreh('kr_granit', [(0.85, 0), (1.0, 0.45), (0.9, 0.5), (0.85, 0.42)], x, 0, z, 18); zylinder('h_erde', 0.84, 0.03, x, 0.4, z, 16)
        with ding('tyulpany', frei=True):
            for i in range(26):
                a, r = i * 2.4, 0.15 * math.sqrt(i); xx, zz = x + math.sin(a) * r, z + math.cos(a) * r
                zylinder('h_blatt', 0.012, 0.3, xx, 0.42, zz, 5, fase=0); dreh('h_rot' if i % 3 else 'h_senf', [(0.02, 0), (0.05, 0.04), (0.045, 0.1), (0.02, 0.12)], xx, 0.72, zz, 7)
    for i, (x, z) in enumerate(((21.0, -22.5), (21.6, -23.1), (22.1, -22.2), (20.6, -23.6), (31.5, -30.2), (32.2, -30.8))):
        with ding('golub', frei=True):
            with gruppe((x, 0, z), i * 67):
                kugel('h_grau', 0.085, x, 0.13, z, 0.85, seg=10); kugel('h_grau', 0.045, x, 0.235, z + 0.08, seg=8); rohr('h_grau', [(x, 0.13, z - 0.05), (x, 0.1, z - 0.2)], 0.035, seg=6)
                rohr('h_ton', [(x, 0.23, z + 0.11), (x, 0.22, z + 0.15)], 0.01, seg=5)
                for s in (-0.03, 0.03):
                    rohr('h_ton', [(x + s, 0, z), (x + s, 0.07, z)], 0.007, seg=5)
