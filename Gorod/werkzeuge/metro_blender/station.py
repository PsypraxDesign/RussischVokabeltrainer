"""Ein Joch (6 m) einer Metrostation, aus dem die App die ganze Station zusammensetzt (12 Joche hintereinander).

Verbindliche Lagen (App-Koordinaten, siehe LIESMICH.md): Gleis A bei z = 0, Bahnsteig z = −1,5 … −16,5 auf y = 0, Gleis B bei z = −18.
Alles ist um 180° um (0, −9) drehsymmetrisch – darauf beruht das Umsteigen in der App. Jochmitte x = 0, Durchgänge bei x = −1,6 … 1,6."""
import math

import kit as K
import stoffe
import werkstatt as w
from werkstatt import dreh, flaechenlicht, kiste, kugel, rohr, zylinder

X1, X2 = -3.0, 3.0
KAMPF = 2.9                                                     # Kämpferhöhe der Gewölbe


def flaeche(mat, x1, z1, x2, z2, y, **kw):
    """Wie werkstatt.flaeche, aber immer nach oben gerichtet (gespiegelte Seite: z1 > z2 dreht sonst die Fläche um – in der App schwarz)"""
    return w.flaeche(mat, x1, min(z1, z2), x2, max(z1, z2), y, **kw)


def sp(z, s):
    """Seite B = Seite A gespiegelt"""
    return -18 - z if s else z


def pf(pts, s):
    return [(sp(z, s), y) for z, y in pts]


class Stil:
    """typ pylon|saeule · boden, streifen, pfeiler, sockel, decke, wand, band = (Farbe, Oberfläche, Kachel) · deko(self) baut den Rest."""
    typ = 'pylon'; bogen = True; hell = 1.0; waerme = (1.0, 0.93, 0.82)
    scheitel_m, scheitel_s = 5.0, 4.4
    boden = ('#a9a7a3', 'schach', 1.2); streifen = ('#4b4b4e', 'granit', 0.6); pfeiler = ('#e9e5dd', 'marmor', 1.6); sockel = ('#55555a', 'granit', 0.6)
    decke = ('#f7f3ea', None, 1); wand = ('#ece8df', 'fliese', 0.6); band = ('#3a3a40', 'granit', 0.6); gesims = ('#f7f3ea', None, 1)

    def __init__(self, **kw):
        self.__dict__.update(kw)

    def stoffe(self):
        for n in ('boden', 'streifen', 'pfeiler', 'sockel', 'decke', 'wand', 'band', 'gesims'):
            f, tex, k = getattr(self, n)
            blank = {'boden': (0.7, 0.16), 'streifen': (0.7, 0.16), 'pfeiler': (0.6, 0.2), 'sockel': (0.7, 0.18), 'wand': (0.4, 0.3), 'band': (0.6, 0.2)}.get(n, (0, 0.8))
            w.material('b_' + n, f, tex, k, glanz=blank[0], rau=blank[1], laengs=False)


def rohbau(S):
    for s in (0, 1):
        a = lambda *q: (q[0], q[1], sp(q[2], s), q[3], q[4], sp(q[5], s))   # Kiste auf Seite s
        # Gleistrog
        flaeche('schotter', X1, sp(-1.5, s), X2, sp(2.3, s), -1.15)
        kiste('beton', *a(X1, -1.15, -1.56, X2, -0.12, -1.7), r=0)
        for i in range(8):
            kiste('schwelle', *a(X1 + 0.375 + 0.75 * i - 0.12, -1.16, -1.2, X1 + 0.375 + 0.75 * i + 0.12, -1.07, 1.2), r=0.01)
        for z in (-0.76, 0.76):
            kiste('schiene', *a(X1, -1.07, z - 0.035, X2, -0.93, z + 0.035), r=0)
        kiste('noppen', *a(X1, -0.95, 1.42, X2, -0.85, 1.55), r=0)                    # Abdeckung der Stromschiene
        # Bahnsteigkante, Leitstreifen, Böden
        kiste('kante', *a(X1, -0.12, -1.5, X2, 0, -1.72), r=0)
        flaeche('b_streifen', X1, sp(-1.72, s), X2, sp(-2.05, s), 0.0)
        flaeche('noppen', X1, sp(-2.05, s), X2, sp(-2.35, s), 0.002)
        flaeche('b_boden', X1, sp(-2.35, s), X2, sp(-6.55, s), 0.0)
        flaeche('b_streifen', X1, sp(-6.55, s), X2, sp(-6.85, s), 0.0)
        # Gleiswand: Fliesen, Namensband (Schild kommt von der App), Gewölbe
        kiste('b_band', *a(X1, -1.15, 2.3, X2, 0.55, 2.36), r=0)
        kiste('b_wand', *a(X1, 0.55, 2.32, X2, KAMPF + 0.01, 2.41), r=0)
        kiste('b_band', *a(X1, 0.98, 2.30, X2, 1.02, 2.33), r=0); kiste('b_band', *a(X1, 1.72, 2.30, X2, 1.76, 2.33), r=0)
        kiste('b_gesims', *a(X1, KAMPF - 0.12, 2.2, X2, KAMPF, 2.33), r=0)
        profil = pf(K.bogen(-4.4, 2.3, KAMPF, S.scheitel_s, 20), s)
        S.seite[s] = profil
        K.schale('b_decke', profil, X1, X2, 2)
        # Pfeiler oder Säulen
        z1, z2 = sorted((sp(-4.4, s), sp(-6.0, s)))
        if S.typ == 'pylon':
            yk, ys = (1.95, 2.7) if S.bogen else (2.55, 2.55)
            K.bogenwand('b_pfeiler', X1, X2, -1.6, 1.6, yk, ys, KAMPF, z1, z2)
            for x1, x2 in ((X1, -1.57), (1.57, X2)):
                kiste('b_sockel', x1, 0, z1 - 0.03, x2, 0.34, z2 + 0.03, r=0.006)
        else:
            kiste('b_gesims', X1, KAMPF - 0.42, z1 + 0.35, X2, KAMPF, z2 - 0.35, r=0)
            kiste('b_gesims', X1, KAMPF - 0.05, z1, X2, KAMPF, z2, r=0)
        for z in (z1, z2):
            kiste('b_gesims', X1, KAMPF - 0.16, z - 0.07, X2, KAMPF - 0.02, z + 0.07, r=0)
            kiste('b_gesims', X1, KAMPF - 0.22, z - 0.035, X2, KAMPF - 0.16, z + 0.035, r=0)
    flaeche('b_boden', X1, -11.15, X2, -6.85, 0.0)
    S.mitte = K.bogen(-12, -6, KAMPF, S.scheitel_m, 24)
    K.schale('b_decke', S.mitte, X1, X2, 2)


# ------------------------------------------------------------------ Bauglieder für die Stile
def gurte(S, xs=((-3.0, -2.62), (2.62, 3.0)), d=0.09, seiten=True, mat='b_decke'):
    for x1, x2 in xs:
        K.rippe(mat, S.mitte, x1, x2, d)
        if seiten:
            for p in S.seite:
                K.rippe(mat, p, x1, x2, d)


def kassetten(S, nx=4, jede=3, d=0.09, b=0.16, seiten=True):
    """Kassettendecke: Rippen quer und längs."""
    for i in range(nx):
        x = X1 + 6.0 / nx * (i + 0.5)
        K.rippe('b_decke', S.mitte, x - b / 2, x + b / 2, d)
        if seiten and i % 2 == 0:
            for p in S.seite:
                K.rippe('b_decke', p, x - b / 2, x + b / 2, d * 0.8)
    for j in range(jede, len(S.mitte) - 1, jede):
        K.laengs('b_decke', S.mitte, j, X1, X2, b, d * 0.92)
    if seiten:
        for p in S.seite:
            for j in range(4, len(p) - 1, 4):
                K.laengs('b_decke', p, j, X1, X2, b, d * 0.74)


def saeulen(S, xs=(-1.5, 1.5), r=0.32, eckig=0, kapitell='b_gesims', schaft='b_pfeiler'):
    for s in (0, 1):
        z = sp(-5.2, s)
        for x in xs:
            kiste('b_sockel', x - r - 0.12, 0, z - r - 0.12, x + r + 0.12, 0.22, z + r + 0.12, r=0.01)
            if eckig:
                dreh(schaft, [(r * 1.02, 0.22), (r, 0.3), (r * 0.96, KAMPF - 0.8)], x, 0, z, eckig, scharf=20)
            else:
                dreh(schaft, [(r * 1.12, 0.22), (r * 1.12, 0.3), (r, 0.38), (r * 0.93, KAMPF - 0.8)], x, 0, z, 24)
            dreh(kapitell, [(r * 0.95, KAMPF - 0.8), (r * 1.08, KAMPF - 0.76), (r * 1.0, KAMPF - 0.7), (r * 1.25, KAMPF - 0.5), (r * 1.4, KAMPF - 0.42)], x, 0, z, 24)


def licht(x, y, z, watt, S, gross=0.5):
    flaechenlicht(x, y, z, gross, gross, (0, -1, 0), watt * S.hell, S.waerme)


def kugellampe(S, x, z, y, oben, r=0.19, metall='gold', watt=60):
    rohr(metall, [(x, oben, z), (x, y + r, z)], 0.012, 6)
    dreh(metall, [(0.02, r + 0.05), (0.07, r + 0.02), (0.085, r - 0.03)], x, y, z, 12)
    kugel('licht', r, x, y, z, 1.0, 14, 9)
    licht(x, y - r - 0.03, z, watt, S, 0.35)


def leuchter(S, x, z, y, oben, r=0.62, arme=8, metall='bronze', watt=190):
    """Bronzener Ringleuchter mit Glasschalen."""
    rohr(metall, [(x, oben, z), (x, y, z)], 0.022, 7)
    dreh(metall, [(0.0, -0.22), (0.05, -0.18), (0.10, -0.06), (0.06, 0.03), (0.03, 0.2)], x, y, z, 14)
    pts = [(x + r * math.cos(2 * math.pi * i / 28), y, z + r * math.sin(2 * math.pi * i / 28)) for i in range(29)]
    rohr(metall, pts, 0.03, 6)
    rohr(metall, [(a, b - 0.09, c) for a, b, c in pts], 0.014, 5)
    for i in range(arme):
        a = 2 * math.pi * i / arme
        px, pz = x + r * math.cos(a), z + r * math.sin(a)
        rohr(metall, [(x, y - 0.04, z), (px, y, pz)], 0.013, 5)
        dreh('licht', [(0.0, -0.16), (0.055, -0.14), (0.085, -0.05), (0.075, 0.05), (0.03, 0.11), (0, 0.12)], px, y, pz, 10)
    licht(x, y - 0.3, z, watt, S, 0.9)
    flaechenlicht(x, y + 0.25, z, 0.9, 0.9, (0, 1, 0), watt * 0.3 * S.hell, S.waerme)


def schale_hoch(S, x, z, y, oben=None, r=0.42, metall='bronze', watt=130):
    """Lichtschale: strahlt an die Decke."""
    if oben:
        for i in range(3):
            a = 2 * math.pi * i / 3
            rohr(metall, [(x, oben, z), (x + r * 0.9 * math.cos(a), y + 0.1, z + r * 0.9 * math.sin(a))], 0.009, 5)
    dreh('licht', [(0, -0.13), (r * 0.5, -0.11), (r * 0.86, -0.03), (r, 0.08)], x, y, z, 20)
    dreh(metall, [(r + 0.002, 0.05), (r + 0.03, 0.07), (r + 0.03, 0.12), (r - 0.01, 0.13)], x, y, z, 20, offen=True)
    licht(x, y - 0.17, z, watt * 0.6, S, 0.6)
    flaechenlicht(x, y + 0.16, z, 0.6, 0.6, (0, 1, 0), watt * 0.5 * S.hell, S.waerme)


def leiste(S, z, y, b=0.16, x1=X1, x2=X2, mat='licht_kalt', watt=150, fassung='stahl'):
    if fassung:
        kiste(fassung, x1, y, z - b / 2 - 0.03, x2, y + 0.07, z + b / 2 + 0.03, r=0)
    kiste(mat, x1, y - 0.015, z - b / 2, x2, y + 0.005, z + b / 2, r=0)
    flaechenlicht((x1 + x2) / 2, y - 0.03, z, x2 - x1, b, (0, -1, 0), watt * S.hell, S.waerme)


def seitenlicht(S, art=kugellampe, y=3.45, **kw):
    for z in (-2.9, -15.1):
        art(S, 0, z, y, S.scheitel_s - 0.12, **kw)


def bank(x, z, holz='eiche', fuss='b_sockel', l=1.9):
    """Bank vor dem Pfeiler, Sitz nach Süden (z = Mitte)."""
    for dx in (-l / 2 + 0.18, l / 2 - 0.18):
        kiste(fuss, x + dx - 0.09, 0, z - 0.2, x + dx + 0.09, 0.38, z + 0.2, r=0.012)
    for i in range(3):
        kiste(holz, x - l / 2, 0.38, z - 0.225 + i * 0.155, x + l / 2, 0.44, z - 0.225 + i * 0.155 + 0.14, r=0.012)


def baenke(S, holz='eiche'):
    """An jedem Pfeiler in der Mittelhalle eine Bank (halb im Joch, halb im nächsten: x = ±3 wäre die Naht, daher bei ±2,35)."""
    for x in (2.33,):
        bank(x, -6.33, holz, l=1.28); bank(-x, -11.67, holz, l=1.28)


def tafel_rahmen(x1, x2, y1, y2, z, blick, mat, d=0.05, b=0.07):
    """Rahmen an einer Wandfläche z, Blick +1 = Süden."""
    f = z + blick * d
    kiste(mat, x1, y1, z, x2, y1 + b, f, r=0.008); kiste(mat, x1, y2 - b, z, x2, y2, f, r=0.008)
    kiste(mat, x1, y1, z, x1 + b, y2, f, r=0.008); kiste(mat, x2 - b, y1, z, x2, y2, f, r=0.008)


def baue(S):
    stoffe.alles(); S.stoffe(); S.seite = [None, None]
    rohbau(S)
    S.deko(S)
    K.entflimmern(w.TEILE, X1, X2)
    # Nachbarjoche werfen Schatten und halten das Licht: Boden, Wände, Gewölbe als einfache Hülle
    P = w.PROXYS
    for x1, x2 in ((-9.0, X1 - 0.001), (X2 + 0.001, 9.0)):
        for s in (0, 1):
            kiste('beton', x1, -0.3, sp(-1.5, s), x2, -0.02, sp(-9, s), r=0, liste=P)
            kiste('beton', x1, -1.4, sp(2.4, s), x2, KAMPF, sp(2.5, s), r=0, liste=P)
        for p in (S.mitte, *S.seite):
            K.schale('b_decke', p, x1, x2, 1, d=-0.02, liste=P)
    for v in (-1, 1):                                          # und leuchten herüber
        for z, y, watt in ((-9, 3.6, 150), (-2.9, 3.2, 60), (-15.1, 3.2, 60)):
            flaechenlicht(v * 6, y, z, 1.0, 1.0, (0, -1, 0), watt * S.hell, S.waerme)


AUGEN = [(-2.8, -16.2, 2.8, -1.8), (-2.8, -0.9, 2.8, 0.9)]
RASTER = 1.1
GROESSE = 1536
GROB = dict(schotter=0.4, beton=0.4, schwelle=0.35, schiene=0.3, kabel=0.3, gold=0.6, bronze=0.7)
SCHAU = 6.0
MITTEL = 0.62                                                   # Belichtung: mittlere Helligkeit des Lichtbilds, für alle Stationen gleich
WELT = (0.03, 0.03, 0.03)
