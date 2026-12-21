"""Teile-Skript t_halle – Baukörper der Wartehalle: Boden, Wände mit Sockel, Pilastern, Band und Gesims, Nordwand mit Tor und
zwei Fenstern, Südtür, Kassettendecke mit Balken und Rosetten, vier Säulen, Rahmen und Gehäuse der Abfahrtstafel.

Maße aus module/vokzal/raum3d_masse.js und raum3d.js (x Ost, y hoch, z Süd, Meter). Halle x −12 … 12, z 0 … 12, Höhe 6,4;
die Nordwand ist 0,3 m dick (z −0,3 … 0), ihre Außenseite baut jemand anderes.
Die Nordfenster haben KEINE Scheiben (offene Öffnung, Blick auf den Bahnsteig).
Nur zum Ansehen: Umgebungsvariable HALLE_OHNE_DECKE=1 lässt Deckenplatte, Kassetten und Rosetten weg.
"""
import os

import bmesh
from mathutils import Vector

from werkstatt import dreh, fertig, flaeche, kiste

HX1, HX2, HZ1, HZ2, HH = -12.0, 12.0, 0.0, 12.0, 6.4
DICK = 0.3                                                   # Wanddicke (Nordwand sichtbar, sonst nur Körper)
TOR = (-3.0, 3.0, 3.4)                                       # x1, x2, Höhe
FENSTER = [(-10.6, -8.0), (-7.0, -4.4)]
FY1, FY2 = 1.0, 4.4
TUER = (-1.3, 1.3, 2.95)                                     # Südtür

SOCKEL = 0.92                                                # Sockelhöhe: bleibt unter der Karte (Unterkante 1,0)
LEISTE = (0.92, 0.99)                                        # Abschlussleiste
OHNE_DECKE = bool(os.environ.get('HALLE_OHNE_DECKE'))

# Pilaster (Mitten entlang der Wand): nur wo weder Fenster, Tafel, Schilder, Kasse, Kiosk, Tür, Karte noch Plakat sitzen
PILASTER = {'N': [-11.35, -3.7, 3.7, 11.5], 'S': [-11.35, -2.7, 2.7, 7.0, 11.35], 'W': [0.62, 2.3, 11.3], 'O': [0.62, 5.2, 10.4]}
PB = 0.5                                                     # Pilasterbreite
SAEULEN = [(-5, 4), (5, 4), (-5, 8), (5, 8)]


# ------------------------------------------------------------------ Grundformen
def quader(mat, x1, y1, z1, x2, y2, z2, ohne=()):
    """Scharfer Quader; ohne = Seiten, die fehlen sollen ('-z', '+x' …)."""
    if not ohne:
        return kiste(mat, x1, y1, z1, x2, y2, z2, r=0)
    x1, x2 = sorted((x1, x2)); y1, y2 = sorted((y1, y2)); z1, z2 = sorted((z1, z2))
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector(((x1 + x2) / 2 + v.co.x * (x2 - x1), (y1 + y2) / 2 + v.co.y * (y2 - y1), (z1 + z2) / 2 + v.co.z * (z2 - z1)))
    bm.normal_update()
    weg = [f for f in bm.faces if any(f.normal['xyz'.index(s[1])] * (1 if s[0] == '+' else -1) > 0.9 for s in ohne)]
    bmesh.ops.delete(bm, geom=weg, context='FACES_ONLY')
    return fertig(bm, mat)


ZAEHLER = [0]


def versatz(schritt=0.0006, n=200):
    """Jede Rückseite bekommt eine eigene Tiefe in der Wand (hinter der Fläche unsichtbar): so decken sich keine Flächen."""
    ZAEHLER[0] += 1
    return ZAEHLER[0] % n * schritt


class Wand:
    """Eine Hallenwand: u läuft an der Wand entlang, d misst von der Wandfläche in den Raum (negativ = in der Wand)."""
    HINTEN = {'N': '-z', 'S': '+z', 'W': '-x', 'O': '+x'}

    def __init__(self, art):
        self.art = art

    def welt(self, u1, u2, d1, d2):
        a = self.art
        if a == 'N':
            return u1, d1, u2, d2
        if a == 'S':
            return u1, HZ2 - d2, u2, HZ2 - d1
        if a == 'W':
            return HX1 + d1, u1, HX1 + d2, u2
        return HX2 - d2, u1, HX2 - d1, u2

    def b(self, mat, u1, y1, u2, y2, d1, d2, hinten=True):
        """Quader; hinten=False lässt die abgewandte Seite (bei d1) weg."""
        if abs(u2 - u1) < 0.004 or abs(y2 - y1) < 0.004:
            return None
        if d1 == 0:
            d1 = -0.002 - versatz()
        x1, z1, x2, z2 = self.welt(min(u1, u2), max(u1, u2), d1, d2)
        return quader(mat, x1, y1, z1, x2, y2, z2, () if hinten else (self.HINTEN[self.art],))


WAENDE = {a: Wand(a) for a in 'NSWO'}


def luecken(von, bis, sperren):
    """Der Bereich von … bis ohne die gesperrten Stücke [(a, b) …]."""
    teile = [(von, bis)]
    for a, b in sorted(sperren):
        neu = []
        for s, e in teile:
            if b <= s or a >= e:
                neu.append((s, e)); continue
            if a > s:
                neu.append((s, a))
            if b < e:
                neu.append((b, e))
        teile = neu
    return [t for t in teile if t[1] - t[0] > 0.02]


def streifen(art, mat, y1, y2, d, sperren=()):
    """Waagrechte Leiste an der Wand `art`, d m vor der Wand. Nord/Süd laufen durch bis in die Ecke, West/Ost dazwischen."""
    von, bis = (HX1, HX2) if art in 'NS' else (d, HZ2 - d)
    for a, b in luecken(von, bis, sperren):
        e = 0.002 + versatz(0.002, 10)                      # Enden ragen etwas in Ecke / Sperre hinein (dort verdeckt)
        a2 = a - e if art in 'NS' or abs(a - von) > 1e-6 else a
        b2 = b + e if art in 'NS' or abs(b - bis) > 1e-6 else b
        WAENDE[art].b(mat, a2, y1, b2, y2, 0, d)


def sperre_unten(art):
    """Stücke der Wand, an denen Sockel und Leisten unterbrochen sind (Tor, Tür)."""
    return {'N': [(-3.25, 3.25)], 'S': [(TUER[0] - 0.14, TUER[1] + 0.14)], 'W': [], 'O': []}[art]


def sperre_pilaster(art, hb):
    return [(u - hb, u + hb) for u in PILASTER[art]]


# ------------------------------------------------------------------ Boden und Wandkörper
def boden():
    flaeche('boden', HX1, -DICK, HX2, HZ2, 0.0)              # bis durch das Tor (Laibung)


def waende():
    n, s, w, o = (WAENDE[a] for a in 'NSWO')
    (f1, f2) = FENSTER
    nord = [(HX1 - DICK, 0, f1[0], HH), (f1[0], 0, f1[1], FY1), (f1[0], FY2, f1[1], HH), (f1[1], 0, f2[0], HH),
            (f2[0], 0, f2[1], FY1), (f2[0], FY2, f2[1], HH), (f2[1], 0, TOR[0], HH), (TOR[0], TOR[2], TOR[1], HH), (TOR[1], 0, HX2 + DICK, HH)]
    for a, y1, b, y2 in nord:                                # keine Fläche bei z −0,3 (hinten=False)
        n.b('putz', a, y1, b, y2, -DICK, 0, hinten=False)
    sued = [(HX1 - DICK, 0, TUER[0], HH), (TUER[1], 0, HX2 + DICK, HH), (TUER[0], TUER[2], TUER[1], HH)]
    for a, y1, b, y2 in sued:
        s.b('putz', a, y1, b, y2, -DICK, 0, hinten=False)
    w.b('putz', 0, 0, HZ2, HH, -DICK, 0, hinten=False)
    o.b('putz', 0, 0, HZ2, HH, -DICK, 0, hinten=False)


def sockel_und_leisten():
    for art in 'NSWO':
        sp = sperre_unten(art)
        streifen(art, 'marmor', 0, SOCKEL, 0.03, sp)                                    # Marmorsockel
        streifen(art, 'marmor_dunkel', 0, 0.14, 0.05, sp)                               # Fußleiste
        lsp = list(sp)
        if art == 'N':                                                                  # an den Fenstern übernimmt die Fensterbank
            lsp += [(f[0] - 0.17, f[1] + 0.17) for f in FENSTER]
        streifen(art, 'marmor', LEISTE[0], LEISTE[1], 0.045, lsp)                       # Abschlussleiste
        streifen(art, 'band', 5.6, 5.85, 0.012, sperre_pilaster(art, 0.27))             # grünes Band
        streifen(art, 'gold', 5.575, 5.6, 0.02, sperre_pilaster(art, 0.25))             # Goldleisten
        streifen(art, 'gold', 5.85, 5.875, 0.02, sperre_pilaster(art, 0.25))
        for y1, y2, p in ((5.88, 5.98, 0.05), (5.98, 6.1, 0.10), (6.1, 6.25, 0.17), (6.25, 6.42, 0.26)):   # Stuckgesims
            streifen(art, 'stuck', y1, y2, p)


def pilaster(art, u):
    """Flacher Pilaster: Fußblock, Schaft, Goldring, Kapitell, Deckplatte. Höchstens 8 cm vor der Wand."""
    wd = WAENDE[art]
    h = PB / 2
    wd.b('stuck', u - h - 0.04, LEISTE[1], u + h + 0.04, 1.3, 0, 0.075)
    wd.b('stuck', u - h, 1.3, u + h, 5.3, 0, 0.06)
    wd.b('gold', u - h - 0.02, 5.3, u + h + 0.02, 5.34, 0, 0.07)
    wd.b('stuck', u - h - 0.03, 5.34, u + h + 0.03, 5.62, 0, 0.075)
    wd.b('stuck', u - h - 0.07, 5.62, u + h + 0.07, 5.9, 0, 0.08)


def pilasterreihen():
    for art, liste in PILASTER.items():
        for u in liste:
            pilaster(art, u)


# ------------------------------------------------------------------ Nordwand: Tor, Fenster, Schilderrahmen, Tafel
def tor():
    x1, x2, h = TOR
    for a, b in ((x1 - 0.25, x1 + 0.005), (x2 - 0.005, x2 + 0.25)):                     # Pfosten, zugleich Laibung
        quader('marmor', a, 0, -DICK, b, h, 0.07, ('-z',))
    quader('marmor', x1 - 0.3, h - 0.005, -DICK, x2 + 0.3, 3.58, 0.08, ('-z',))         # Sturz
    quader('marmor', -0.2, 3.2, -DICK, 0.2, h, 0.11, ('-z',))                          # Schlussstein, hängt unter den Sturz


def fenster(x1, x2):
    """Rahmen und Sprossen in der Wandmitte, ohne Scheibe; Fensterbank und Stuckrahmen innen."""
    f = 0.07
    zr = (-0.19, -0.11)
    kiste('eiche_dunkel', x1, FY1, zr[0], x1 + f, FY2, zr[1], r=0)
    kiste('eiche_dunkel', x2 - f, FY1, zr[0], x2, FY2, zr[1], r=0)
    kiste('eiche_dunkel', x1 + f, FY2 - f, zr[0], x2 - f, FY2, zr[1], r=0)
    kiste('eiche_dunkel', x1 + f, FY1, zr[0], x2 - f, FY1 + f, zr[1], r=0)
    cx = (x1 + x2) / 2
    kiste('eiche_dunkel', cx - 0.025, FY1 + f, zr[0], cx + 0.025, FY2 - f, zr[1], r=0)   # senkrechte Sprosse
    for y in (2.15, 3.27):                                                              # waagrechte Sprossen links und rechts davon
        kiste('eiche_dunkel', x1 + f, y - 0.03, zr[0], cx - 0.025, y + 0.03, zr[1], r=0)
        kiste('eiche_dunkel', cx + 0.025, y - 0.03, zr[0], x2 - f, y + 0.03, zr[1], r=0)
    quader('marmor', x1 - 0.07, 0.9, -DICK, x2 + 0.07, FY1 + 0.012, 0.10, ('-z',))     # Fensterbank
    kiste('stuck', x1 - 0.16, FY1 + 0.012, 0, x1, FY2 + 0.16, 0.045, r=0)
    kiste('stuck', x2, FY1 + 0.012, 0, x2 + 0.16, FY2 + 0.16, 0.045, r=0)
    kiste('stuck', x1, FY2, 0, x2, FY2 + 0.16, 0.045, r=0)


def ring(art, mat, u1, y1, u2, y2, breit, tief, unten=None):
    """Rahmen um eine Schildfläche (u1 … u2, y1 … y2 = innere Kante); tief = Höhe über der Wand, unten = eigene Breite unten."""
    wd = WAENDE[art]
    bu = breit if unten is None else unten
    k = 0.004                                                   # Seiten ragen 4 mm über die Schildkante (keine Fuge, keine Deckung mit Wandfugen)
    wd.b(mat, u1 - breit, y1 - bu, u1 + k, y2 + breit, 0, tief)
    wd.b(mat, u2 - k, y1 - bu, u2 + breit, y2 + breit, 0, tief)
    wd.b(mat, u1 + k, y2, u2 - k, y2 + breit, 0, tief)
    wd.b(mat, u1 + k, y1 - bu, u2 - k, y1, 0, tief)


def schilderrahmen():
    ring('N', 'gold', -3.0, 4.5, 3.0, 5.4, 0.05, 0.035)                                 # ВОКЗАЛ
    ring('N', 'gold', -1.4, 3.6, 1.4, 4.1, 0.04, 0.035, unten=0.02)                     # К ПОЕЗДАМ (unten Sturz)
    ring('S', 'gold', -1.5, 2.975, 1.5, 3.425, 0.03, 0.03)                              # ВЫХОД В ГОРОД
    ring('S', 'eiche_dunkel', -7.5, 1.0, -3.5, 3.4, 0.06, 0.045, unten=0.01)            # Streckenkarte
    ring('O', 'gold', 6.7, 2.675, 9.3, 3.125, 0.03, 0.03)                               # ЗАЛ ОЖИДАНИЯ
    ring('W', 'eiche_dunkel', 1.1, 1.75, 1.9, 2.85, 0.04, 0.04)                         # Plakat


def tafel():
    """Gehäuse und Rahmen der Abfahrtstafel; die Schirmfläche (x 4,3 … 10,7, y 1,8 … 4,6 bei z 0,152) bleibt in der App."""
    x1, x2, y1, y2 = 4.15, 10.85, 1.65, 4.75
    kiste('marmor_dunkel', x1 + 0.05, y1 + 0.05, -0.04, x2 - 0.05, y2 - 0.05, 0.14, r=0)  # Gehäuse, Vorderkante 1,2 cm hinter dem Schirm
    i1, i2, j1, j2 = 4.3, 10.7, 1.8, 4.6
    z = 0.17
    kiste('marmor_dunkel', x1, y1, -0.01, i1, y2, z, r=0)
    kiste('marmor_dunkel', i2, y1, -0.02, x2, y2, z, r=0)
    kiste('marmor_dunkel', i1, j2, -0.03, i2, y2, z, r=0)
    kiste('marmor_dunkel', i1, y1, -0.05, i2, j1, z, r=0)
    g, e = 0.02, 0.004                                                                  # Goldleiste auf dem Rahmen
    kiste('gold', x1 + 0.03, y1 + 0.03, z - e, x1 + 0.03 + g, y2 - 0.03, z + e, r=0)
    kiste('gold', x2 - 0.03 - g, y1 + 0.03, z - e, x2 - 0.03, y2 - 0.03, z + e, r=0)
    kiste('gold', x1 + 0.03 + g, y2 - 0.03 - g, z - e, x2 - 0.03 - g, y2 - 0.03, z + e, r=0)
    kiste('gold', x1 + 0.03 + g, y1 + 0.03, z - e, x2 - 0.03 - g, y1 + 0.03 + g, z + e, r=0)


# ------------------------------------------------------------------ Südtür
def tuer():
    x1, x2, h = TUER
    z0, z1 = 11.95, 12.08
    kiste('eiche_dunkel', x1, 0, z0, x1 + 0.1, h, z1, r=0)                              # Rahmen
    kiste('eiche_dunkel', x2 - 0.1, 0, z0, x2, h, z1, r=0)
    kiste('eiche_dunkel', x1 + 0.1, h - 0.1, z0, x2 - 0.1, h, z1, r=0)
    for s in (-1, 1):                                                                   # zwei Flügel
        a, b = (0.005, 1.2) if s > 0 else (-1.2, -0.005)
        kiste('eiche_dunkel', a, 0.02, 11.975, b, h - 0.1, 12.035, r=0)
        ga, gb = (0.15, 1.05) if s > 0 else (-1.05, -0.15)
        kiste('glas_matt', ga, 1.6, 11.965, gb, 2.7, 12.045, r=0)                      # Scheibe im oberen Teil
        kiste('eiche_dunkel', ga, 0.2, 11.965, gb, 1.4, 12.045, r=0)                   # Füllung unten
        gx = 0.1 * s
        kiste('gold', gx - 0.015, 0.72, 11.93, gx + 0.015, 1.17, 11.975, r=0)          # Griffe, beide Seiten
        kiste('gold', gx - 0.015, 0.72, 12.035, gx + 0.015, 1.17, 12.08, r=0)
    kiste('marmor', x1 - 0.14, 0, 11.95, x1, h, 12.0, r=0)                              # Marmorfassung
    kiste('marmor', x2, 0, 11.95, x2 + 0.14, h, 12.0, r=0)
    kiste('marmor', x1 + 0.01, 0, 12.0, x2 - 0.01, 0.015, 12.3, r=0)                                  # Schwelle


# ------------------------------------------------------------------ Decke
def decke():
    if not OHNE_DECKE:
        quader('putz', HX1 - DICK, HH, -DICK, HX2 + DICK, HH + 0.15, HZ2 + DICK, ('+y',))
    unten = HH - 0.28                                                                   # Balken hängen bis 6,12
    for z in (4.0, 8.0):                                                                # quer durchgehend
        kiste('stuck', HX1 + 0.01, unten, z - 0.25, HX2 - 0.01, HH + 0.05, z + 0.25, r=0)
        kiste('gold', HX1, unten - 0.006, z - 0.03, HX2, unten, z + 0.03, r=0)
    for x in (-5.0, 5.0):                                                               # längs dazwischen
        for a, b in ((0.0, 3.75), (4.25, 7.75), (8.25, 12.0)):
            kiste('stuck', x - 0.25, unten, a + (0.01 if a == 0 else 0), x + 0.25, HH + 0.04, b - (0.01 if b == 12 else 0), r=0)
            kiste('gold', x - 0.03, unten - 0.006, a, x + 0.03, unten, b, r=0)
    if OHNE_DECKE:
        return
    for x in (-10.5, -9.0, -7.5, -3.0, -1.5, 1.5, 3.0, 7.5, 9.0, 10.5):                # Kassettenrippen (längs z flacher)
        for a, b in ((0.0, 3.75), (4.25, 7.75), (8.25, 12.0)):
            kiste('stuck', x - 0.05, HH - 0.06, a + (0.02 if a == 0 else 0), x + 0.05, HH + 0.01, b - (0.02 if b == 12 else 0), r=0)
    for z in (1.25, 6.0, 10.75):
        for a, b in ((HX1, -5.25), (-4.75, 4.75), (5.25, HX2)):
            kiste('stuck', a + (0.02 if a == HX1 else 0), HH - 0.09, z - 0.05, b - (0.02 if b == HX2 else 0), HH + 0.006, z + 0.05, r=0)
    prof = [(0.0, HH - 0.12), (0.12, HH - 0.115), (0.2, HH - 0.09), (0.3, HH - 0.07), (0.42, HH - 0.07), (0.5, HH - 0.06), (0.62, HH - 0.05), (0.68, HH)]
    ring_g = [(0.43, HH - 0.06), (0.45, HH - 0.078), (0.47, HH - 0.06)]
    for x in (-6.0, 0.0, 6.0):                                                          # Rosetten über den Kronleuchtern
        for z in (3.0, 9.0):
            dreh('stuck', prof, x, 0, z, 16, offen=True)
            dreh('gold', ring_g, x, 0, z, 16, offen=True)


# ------------------------------------------------------------------ Säulen
def saeule(x, z):
    kiste('marmor', x - 0.36, 0, z - 0.36, x + 0.36, 0.16, z + 0.36, r=0)                # Plinthe
    dreh('marmor', [(0.33, 0.16), (0.36, 0.19), (0.36, 0.25), (0.33, 0.29), (0.30, 0.30)], x, 0, z, 16)
    schaft = []
    for t in (0, 0.12, 0.3, 0.5, 0.7, 0.85, 1.0):                                       # leichte Entasis: dickste Stelle 0,30
        r = 0.3 - 0.045 * (max(0.0, (t - 0.3) / 0.7) ** 1.5) - (0.008 * (0.3 - t) / 0.3 if t < 0.3 else 0.0)
        schaft.append((r, 0.30 + t * 5.05))
    dreh('marmor_rot', schaft, x, 0, z, 16)
    dreh('gold', [(0.262, 5.35), (0.276, 5.357), (0.276, 5.393), (0.262, 5.40)], x, 0, z, 16)
    dreh('stuck', [(0.262, 5.40), (0.26, 5.43), (0.285, 5.52), (0.322, 5.66), (0.345, 5.8), (0.345, 5.9)], x, 0, z, 16)
    kiste('stuck', x - 0.36, 5.9, z - 0.36, x + 0.36, HH - 0.282, z + 0.36, r=0)          # Deckplatte unter dem Balken


# ------------------------------------------------------------------ Aufbau
def bau():
    boden()
    waende()
    sockel_und_leisten()
    pilasterreihen()
    tor()
    for f in FENSTER:
        fenster(*f)
    schilderrahmen()
    tafel()
    tuer()
    decke()
    for x, z in SAEULEN:
        saeule(x, z)
