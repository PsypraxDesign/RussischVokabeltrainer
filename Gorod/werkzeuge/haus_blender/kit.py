"""Werkzeuge für die Räume des Wohnhauses (Schlafzimmer … Garten). Lies LIESMICH.md.

Neu gegenüber den älteren Räumen: Klickflächen, Hindernisse und Fensteraussichten entstehen AUS DEM MODELL. Jedes Ding wird in
`with ding('krovat'):` gebaut; aus den Außenmaßen wird die Klickfläche. backen.py schreibt sie neben das Modell (<zimmer>.json),
static/raum3d_zimmer.js liest sie. Verschieben heißt also nur noch: im Skript verschieben und neu backen.
"""
import importlib.util
import json
import math
from pathlib import Path

import bmesh
from mathutils import Vector

import werkstatt as w
from werkstatt import dreh, fertig, flaeche, flaechenlicht, kiste, kugel, material, rohr, vorhang, zylinder  # noqa: F401

HIER = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('wohnkit', HIER.parent / 'wohnzimmer_blender' / 'kit.py')
_wk = importlib.util.module_from_spec(_s); _s.loader.exec_module(_wk)
bild, bild_wand, dreh_bild, schlauch, gruppe = _wk.bild, _wk.bild_wand, _wk.dreh_bild, _wk.schlauch, _wk.gruppe


def blatt(x, y, z, richtung, laenge, breit, hebung=0.5, bogen=0.6, mat='h_blatt', teile=4):
    return _wk.blatt(x, y, z, richtung, laenge, breit, hebung, bogen, mat, teile)


def tafel(zimmer):
    """Maltafel des Zimmers (malen/<zimmer>.js → t_<zimmer>.webp): danach gehen bild(), bild_wand(), dreh_bild() mit deren Feldern."""
    _wk.ATLAS = json.loads((HIER / 'atlas' / f'{zimmer}.json').read_text(encoding='utf-8')); _wk.N = _wk.ATLAS['groesse']
    material('w_bilder', '#ffffff', zimmer, 1.0, laengs=False)                         # matt (Papier, Leinwand, Teppich)
    material('w_glasur', '#ffffff', zimmer, 1.0, glanz=0.9, rau=0.12, laengs=False)      # glänzend (Porzellan, Bildschirm)


# ------------------------------------------------------------------ Dinge mit Namen
FLAECHEN, HINDERNISSE, AUSSICHT = [], [], []


def _app(ob):
    p = [ob.matrix_world @ v.co for v in ob.data.vertices]
    return ([min(q.x for q in p), min(q.z for q in p), min(-q.y for q in p)], [max(q.x for q in p), max(q.z for q in p), max(-q.y for q in p)])


class ding:
    """with ding('krovat'): … – alles darin Gebaute bekommt diesen Namen; EIN with-Block = EINE Klickfläche (Quader um alles darin).
    Sperriges in mehrere Blöcke mit demselben Wort teilen (Tischplatte / Beine), sonst fängt der leere Raum darunter Tipps ab.
    Blöcke dürfen geschachtelt sein (Kissen im Bett): das Innere zählt nur zum inneren Wort.
    von=(x, z)   Standplatz, von dem man es sieht (sonst rechnet die App einen aus)
    frei=True    kein Hindernis (Teppich, Hängendes; Flaches bis 12 cm und alles über 1,3 m ist von selbst frei)
    plus=0.01    so viel größer als das Ding ist die Fläche ringsum; Kleinkram bekommt mindestens 5 cm Kantenlänge
    durch=1.5    durchsichtig: ein Wort so weit dahinter geht vor (Glas, Fenster)
    kasten=False keine eigenen Klickquader (Rundes und Schräges): die Flächen von Hand mit zone(…, stueck=True) legen"""
    stapel = []

    def __init__(self, wort, von=None, frei=False, plus=0.008, durch=0, kasten=True):
        self.f = dict(wort=wort, von=von, durch=durch); self.frei, self.plus, self.kasten = frei, plus, kasten

    def __enter__(self):
        self.n = [len(w.TEILE), len(w.LEUCHTEN)]; ding.stapel.append(self)
        return self

    def __exit__(self, art, *_):
        ding.stapel.pop()
        if art:
            return
        neu = [o for q, n in zip((w.TEILE, w.LEUCHTEN), self.n) for o in q[n:] if not o.get('wort')]
        for o in neu:
            o['wort'] = self.f['wort']
        if neu:
            FLAECHEN.append((self, neu))
        else:
            print('WARNUNG leerer ding-Block:', self.f['wort'])


def zone(wort, x1, y1, z1, x2, y2, z2, **opt):
    """Fläche ohne Modell (Wand, Decke, Himmel, Schatten …). stueck=True: zählt wie ein Bauteil, geht also großen Flächen vor."""
    FLAECHEN.append((None, dict(wort=wort, box=[x1, y1, z1, x2, y2, z2], **opt)))


def hindernis(x1, z1, x2, z2):
    HINDERNISSE.append([x1, z1, x2, z2])


def flaechen_json():
    import bpy
    bpy.context.view_layer.update()
    aus, stuecke, hind = [], [], [list(h) for h in HINDERNISSE]
    for d, inhalt in FLAECHEN:
        if d is None:
            aus.append({k: ([round(v, 3) for v in q] if k == 'box' else q) for k, q in inhalt.items() if k != 'stueck'})
            if inhalt.get('stueck'):
                stuecke.append([inhalt['wort'], *[round(v, 3) for v in inhalt['box']]])
            continue
        lo, hi = [1e9] * 3, [-1e9] * 3
        einzeln = []
        for o in inhalt:                                                          # nach allen Drehungen gemessen
            a, b = _app(o); einzeln.append((a, b))
            lo = [min(p, q) for p, q in zip(lo, a)]; hi = [max(p, q) for p, q in zip(hi, b)]
        if not d.frei and lo[1] < 1.3 and hi[1] > 0.12:
            hind.append([round(v, 3) for v in (lo[0], lo[2], hi[0], hi[2])])
        if not d.kasten:
            continue
        for i in range(3):
            p = max(d.plus, (0.05 - hi[i] + lo[i]) / 2 if i != 1 else (0.025 - hi[1] + lo[1]) / 2)
            lo[i] -= p; hi[i] += p
        # Einzelstücke: jedes Bauteil mit eigenem engen Quader – der Tipp trifft das Ding, nicht die Luft daneben. Kleinkram zählt als Ganzes.
        if max(q - p for p, q in zip(lo, hi)) < 0.32:
            stuecke.append([d.f['wort'], *[round(v, 3) for v in lo + hi]])
        else:
            for a, b in einzeln:
                pp = [max(0.002, (0.02 - q + p) / 2) for p, q in zip(a, b)]
                stuecke.append([d.f['wort'], *[round(v - p, 3) for v, p in zip(a, pp)], *[round(v + p, 3) for v, p in zip(b, pp)]])
        f = dict(wort=d.f['wort'], box=[round(v, 3) for v in lo + hi])
        if d.f['von']:
            f['von'] = d.f['von']
        if d.f['durch']:
            f['durch'] = d.f['durch']
        aus.append(f)
    return dict(flaechen=aus, stuecke=stuecke, hindernisse=hind, aussicht=AUSSICHT, pruef=_pruefpunkte(), **RAUM)


def _pruefpunkte(je=10):
    """Stellen auf den Dingen selbst (nach Fläche verteilt): raum_pruefen.js --woerter tippt sie an und fragt, ob das richtige Wort kommt."""
    import random
    rnd, aus = random.Random(3), []
    for d, inhalt in FLAECHEN:
        if d is None:
            continue
        fl = [(p.area, o.matrix_world @ p.center) for o in inhalt for p in o.data.polygons]
        for _, q in (rnd.choices(fl, [max(a, 1e-9) for a, _ in fl], k=je) if fl else []):
            aus.append([round(q.x, 3), round(q.z, 3), round(-q.y, 3), d.f['wort']])
    return aus


# ------------------------------------------------------------------ Raumhülle
RAUM = {}


class Raum:
    """Rechteckiger Raum x 0 … b, z −t … 0, Höhe h (Tür meist Süd). Baut Boden, Decke, Wände, Fußleisten, Stuck, Fenster, Türen mit
    Klickflächen (Wörter pol, potolok, stena, plintus, okno, podokonnik, dver – mit namen={'stena': 'oboi'} umbenennen) und das Licht der Fenster.
    waende: ein Material oder {'N': …, 'O': …, 'S': …, 'W': …} · fenster: [(wand, a1, a2, y1, y2)] · tueren: [(wand, a1, a2, hoehe)]
    a = Lage entlang der Wand (x bei N/S, z bei O/W, also negativ). sockel = Höhe einer Vertäfelung unten (Material sockel_mat)."""

    def __init__(self, b, t, h=2.7, waende='h_wand', boden='h_parkett', decke='h_decke', fenster=(), tueren=(), namen=None, sockel=0.0,
                 sockel_mat='h_lack', leiste='h_lack', stuck=True, boden_laengs='x', fensterlicht=1.0, rahmen='h_lack', tuer='h_lack', aussicht='garten', fensterbank=True):
        self.b, self.t, self.h = b, t, h
        self.namen, self.leiste, self.rahmen, self.tuer = namen or {}, leiste, rahmen, tuer
        self.sockel, self.sockel_mat = sockel, sockel_mat
        RAUM.update(raum=[0, 0, -t, b, h, 0])
        flaeche(boden, 0, -t, b, 0, 0.0, laengs=boden_laengs)
        if decke:
            flaeche(decke, 0, -t, b, 0, h, unten=True)
            zone(self.n('potolok'), 0, h - 0.02, -t, b, h + 0.08, 0)
        for wand in 'NOSW':
            loecher = [(a1, a2, y1, y2) for ww, a1, a2, y1, y2 in fenster if ww == wand] + [(a1, a2, 0, hh) for ww, a1, a2, hh in tueren if ww == wand]
            self.wand(waende[wand] if isinstance(waende, dict) else waende, wand, loecher)
            if stuck and decke:
                von, bis = self.spanne(wand)
                e = 0 if wand in 'NS' else 0.07
                self.q(decke, wand, von + e, bis - e, h - 0.05, h + 0.005, -0.01, 0.07, r=0.012, seg=2)
        for f in fenster:
            self.fenster(*f, licht=fensterlicht, aussicht=aussicht, bank=fensterbank)
        for f in tueren:
            self.tuerblatt(*f)

    def n(self, wort):
        return self.namen.get(wort, wort)

    def spanne(self, wand):
        return (0, self.b) if wand in 'NS' else (-self.t, 0)

    def punkt(self, wand, a, y, d=0.0):
        """d = Abstand von der Wand in den Raum."""
        return {'N': (a, y, -self.t + d), 'S': (a, y, -d), 'W': (d, y, a), 'O': (self.b - d, y, a)}[wand]

    def q(self, mat, wand, a1, a2, y1, y2, d1, d2, r=0.004, **kw):
        """Quader an der Wand; d1, d2 = Abstand von der Wandfläche in den Raum."""
        p, s = self.punkt(wand, a1, y1, d1), self.punkt(wand, a2, y2, d2)
        return kiste(mat, *[min(u, v) for u, v in zip(p, s)], *[max(u, v) for u, v in zip(p, s)], r=r, **kw)

    def zone(self, wort, wand, a1, a2, y1, y2, d1, d2, **opt):
        p, s = self.punkt(wand, a1, y1, d1), self.punkt(wand, a2, y2, d2)
        zone(wort, *[min(u, v) for u, v in zip(p, s)], *[max(u, v) for u, v in zip(p, s)], **opt)

    def feld(self, mat, wand, a1, a2, y1, y2, d=0.0):
        nn = Vector({'N': (0, 0, 1), 'S': (0, 0, -1), 'W': (1, 0, 0), 'O': (-1, 0, 0)}[wand])
        bm = bmesh.new()
        e = [Vector(self.punkt(wand, a, y, d)) for a, y in ((a1, y1), (a2, y1), (a2, y2), (a1, y2))]
        if (e[1] - e[0]).cross(e[2] - e[1]).dot(nn) < 0:
            e.reverse()
        bm.faces.new([bm.verts.new(p) for p in e])
        fertig(bm, mat)

    def wand(self, mat, wand, loecher):
        von, bis = self.spanne(wand)
        xs = sorted({von, bis, *[v for l in loecher for v in l[:2]]})
        for a1, a2 in zip(xs, xs[1:]):                                             # senkrechte Streifen, Löcher ausgespart
            m = (a1 + a2) / 2
            offen = sorted((l[2], l[3]) for l in loecher if l[0] < m < l[1])
            y = 0.0
            for o1, o2 in offen + [(self.h, self.h)]:
                if o1 - y > 0.001:
                    s = self.sockel
                    if s and y < s:
                        self.feld(self.sockel_mat, wand, a1, a2, y, min(s, o1)); self.zone(self.n('sockel') if 'sockel' in self.namen else self.n('stena'), wand, a1, a2, y, min(s, o1), -0.08, 0.004)
                        if o1 > s:
                            self.feld(mat, wand, a1, a2, s, o1); self.zone(self.n('stena'), wand, a1, a2, s, o1, -0.08, 0.004)
                            self.q(self.sockel_mat, wand, a1, a2, s - 0.02, s + 0.02, -0.01, 0.022)
                    else:
                        self.feld(mat, wand, a1, a2, y, o1); self.zone(self.n('stena'), wand, a1, a2, y, o1, -0.08, 0.004)
                y = o2
            if not any(o1 <= 0.001 for o1, _ in offen) and self.leiste:
                self.q(self.leiste, wand, a1, a2, 0, 0.09, -0.01, 0.016)
                self.zone(self.n('plintus'), wand, a1, a2, 0, 0.09, -0.05, 0.02)

    def fenster(self, wand, a1, a2, y1, y2, licht=1.0, aussicht='garten', bank=True):
        L, q = self.rahmen, self.q
        t = -0.2
        q(L, wand, a1 - 0.002, a1 + 0.02, y1, y2, t, 0.004, r=0); q(L, wand, a2 - 0.02, a2 + 0.002, y1, y2, t, 0.004, r=0)
        q(L, wand, a1, a2, y2 - 0.02, y2 + 0.002, t, 0.004, r=0); q(L, wand, a1, a2, y1 - 0.002, y1 + 0.02, t, 0.004, r=0)
        q(L, wand, a1 - 0.07, a1 + 0.003, y1, y2 + 0.07, -0.005, 0.02); q(L, wand, a2 - 0.003, a2 + 0.07, y1, y2 + 0.07, -0.005, 0.02); q(L, wand, a1 + 0.003, a2 - 0.003, y2 - 0.003, y2 + 0.07, -0.005, 0.02)
        n = max(1, round((a2 - a1) / 0.75)); br = (a2 - a1 - 0.036) / n
        for i in range(n):                                                          # Flügel
            u, v = a1 + 0.018 + i * br + 0.003, a1 + 0.018 + (i + 1) * br - 0.003
            for p in ((u, u + 0.05, y1 + 0.018, y2 - 0.018), (v - 0.05, v, y1 + 0.018, y2 - 0.018), (u + 0.05, v - 0.05, y1 + 0.018, y1 + 0.08), (u + 0.05, v - 0.05, y2 - 0.075, y2 - 0.018)):
                q(L, wand, *p, -0.14, -0.08)
        if bank:
            with ding(self.n('podokonnik'), frei=True):
                q(L, wand, a1 - 0.08, a2 + 0.08, y1 - 0.04, y1, -0.2, 0.16, r=0.01, seg=2)
        self.zone(self.n('okno'), wand, a1 - 0.07, a2 + 0.07, y1, y2 + 0.07, -0.25, 0.004)
        m, ym = (a1 + a2) / 2, (y1 + y2) / 2
        rein = {'N': (0, -0.25, 1), 'S': (0, -0.25, -1), 'W': (1, -0.25, 0), 'O': (-1, -0.25, 0)}[wand]
        flaechenlicht(*self.punkt(wand, m, ym, -0.3), (a2 - a1) * 0.95, (y2 - y1) * 0.95, rein, 30 * licht * (a2 - a1) * (y2 - y1), (0.93, 0.97, 1.0))
        AUSSICHT.append(dict(wand=wand, a=[a1, a2], y=[y1, y2], ort=list(self.punkt(wand, m, ym, 0)), art=aussicht))

    def tuerblatt(self, wand, a1, a2, h):
        L, q = self.tuer, self.q
        q(L, wand, a1 - 0.08, a1 + 0.004, 0, h + 0.08, -0.01, 0.028, r=0.006); q(L, wand, a2 - 0.004, a2 + 0.08, 0, h + 0.08, -0.01, 0.028, r=0.006); q(L, wand, a1 + 0.004, a2 - 0.004, h - 0.004, h + 0.08, -0.01, 0.028, r=0.006)
        q(L, wand, a1, a2, 0.006, h, -0.03, 0.01, r=0.002)
        for y1, y2 in ((0.16, 0.86), (1.06, h - 0.13)):
            q(L, wand, a1 + 0.12, a2 - 0.12, y1, y2, 0.008, 0.02, r=0.008); q(L, wand, a1 + 0.17, a2 - 0.17, y1 + 0.05, y2 - 0.05, 0.018, 0.027, r=0.008)
        g = a1 + 0.07
        q('messing', wand, g - 0.02, g + 0.02, 0.94, 1.14, 0.008, 0.016)
        rohr('messing', [self.punkt(wand, g, 1.06, 0.008), self.punkt(wand, g, 1.06, 0.06), self.punkt(wand, g + 0.11, 1.06, 0.06)], 0.009, rund=0.02)
        self.zone(self.n('dver'), wand, a1 - 0.08, a2 + 0.08, 0, h + 0.08, -0.08, 0.06)

    # ---- fertige Kleinteile
    def bild(self, feld, wand, a, y, breit, hoch, wort='kartina', rahmen='h_holz', rand=0.035):
        with ding(wort, frei=True):
            d = {'N': -self.t, 'S': 0.0, 'W': 0.0, 'O': self.b}[wand]
            bild_wand(feld, wand, a, y, breit, hoch, d, rahmen=rahmen, rand=rand)

    def schalter(self, wand, a, y=1.1, wort='vyklyuchatel'):
        with ding(wort, frei=True):
            self.q('h_lack', wand, a - 0.045, a + 0.045, y - 0.045, y + 0.045, 0, 0.012); self.q('weiss', wand, a - 0.03, a + 0.03, y - 0.03, y + 0.03, 0.01, 0.018, r=0.003)

    def steckdose(self, wand, a, y=0.3, wort='rozetka'):
        with ding(wort, frei=True):
            self.q('h_lack', wand, a - 0.045, a + 0.045, y - 0.045, y + 0.045, 0, 0.02)
            for s in (-0.012, 0.012):
                self.q('dunkel', wand, a + s - 0.004, a + s + 0.004, y - 0.004, y + 0.004, 0.018, 0.022, r=0)

    def heizung(self, wand, a1, a2, y=0.72, wort='batareya'):
        with ding(wort, frei=True):
            n = max(4, round((a2 - a1) / 0.08))
            for i in range(n):
                m = a1 + (a2 - a1) * (i + 0.5) / n
                self.q('h_lack', wand, m - 0.028, m + 0.028, 0.14, y, 0.03, 0.12, r=0.014)
            for yy in (0.2, y - 0.06):
                self.q('h_lack', wand, a1, a2, yy - 0.015, yy + 0.015, 0.06, 0.09, r=0)

    def vorhaenge(self, wand, a1, a2, mat='h_vorhang', y2=2.5, y1=0.03, breit=0.55, wort='shtory', stange='messing'):
        """Zwei geraffte Schals links und rechts des Fensters a1 … a2, dazu die Stange (karniz)."""
        sued = {'N': -self.t + 0.13, 'S': -0.13, 'W': 0.13, 'O': self.b - 0.13}[wand]
        eb = 'x' if wand in 'NS' else 'z'
        with ding(self.n('karniz'), frei=True):
            rohr(stange, [self.punkt(wand, a1 - breit - 0.05, y2 + 0.02, 0.13), self.punkt(wand, a2 + breit + 0.05, y2 + 0.02, 0.13)], 0.013, seg=8)
            for a in (a1 - breit - 0.06, a2 + breit + 0.06):
                kugel(stange, 0.028, *self.punkt(wand, a, y2 + 0.02, 0.13), seg=10, ringe=6)
        for u, v, zu in ((a1 - breit, a1 + 0.05, -1), (a2 - 0.05, a2 + breit, 1)):
            with ding(wort, frei=True):
                vorhang(mat, u, v, y1, y2, sued, tiefe=0.07, falten=6, gerafft=0.0, zu=zu, ebene=eb)


def draussen(b, t, h=6.0):
    """Statt Raum(…) für Garten und Hof: legt nur die Maße fest. Böden (flaeche('h_gras', x1, z1, x2, z2, 0)), Zäune, Hauswände selbst bauen; Licht:
    WELT hell (0.55, 0.62, 0.75) und werkstatt.sonne(). Inhalt: RAUM['himmel']=True, RAUM['boeden'] für verschiedene Böden. Himmel als zone(…) hinter dem Zaun ringsum
    und als Deckel oben, damit kein Tipp ins Leere geht."""
    RAUM.update(raum=[0, 0, -t, b, h, 0])


# ------------------------------------------------------------------ Möbel und Kleinkram, die in mehreren Räumen vorkommen
def tisch(mat, x1, z1, x2, z2, y=0.75, dicke=0.035, bein=0.05, wort='stol', von=None, rund=False):
    """Tisch mit vier Beinen; zwei Klickflächen (Platte, Beine)."""
    with ding(wort, von):
        if rund:
            zylinder(mat, (x2 - x1) / 2, dicke, (x1 + x2) / 2, y - dicke, (z1 + z2) / 2, 28, fase=0.01)
        else:
            kiste(mat, x1, y - dicke, z1, x2, y, z2, r=0.01, seg=2)
    with ding(wort, von):
        e = 0.05
        if rund:
            xm, zm, r = (x1 + x2) / 2, (z1 + z2) / 2, (x2 - x1) / 2
            dreh(mat, [(r * 0.55, 0), (r * 0.5, 0.03), (0.05, 0.09), (0.045, y * 0.5), (0.07, y - dicke - 0.05), (r * 0.5, y - dicke + 0.002)], xm, 0, zm, 20)
        else:
            for x in (x1 + e, x2 - e - bein):
                for z in (z1 + e, z2 - e - bein):
                    kiste(mat, x, 0, z, x + bein, y - dicke + 0.004, z + bein, r=0.006)
            for a in ((x1 + e + 0.01, z1 + e + 0.01, x2 - e - 0.01, z1 + e + 0.03), (x1 + e + 0.01, z2 - e - 0.03, x2 - e - 0.01, z2 - e - 0.01)):
                kiste(mat, a[0], y - dicke - 0.09, a[1], a[2], y - dicke + 0.004, a[3], r=0)


def stuhl(mat, x, z, ry=0, sitz='h_creme', wort='stul', y=0.46, von=None):
    """Stuhl, Mitte x/z; ry = Grad, bei 0 schaut der Sitzende nach Süden (+z)."""
    for unten in (True, False):
        with ding(wort, von):
            with gruppe((x, 0, z), ry):
                if unten:
                    kiste(mat, x - 0.21, y - 0.05, z - 0.2, x + 0.21, y - 0.015, z + 0.21, r=0.008)
                    w.polster(sitz, x - 0.2, y - 0.017, z - 0.17, x + 0.2, y + 0.03, z + 0.2, r=0.02, fein=2)
                    for dx in (-0.19, 0.155):
                        kiste(mat, x + dx, 0, z + 0.165, x + dx + 0.035, y - 0.045, z + 0.2, r=0.005)
                else:
                    for dx in (-0.2, 0.165):
                        kiste(mat, x + dx, 0, z - 0.215, x + dx + 0.035, 0.95, z - 0.18, r=0.005)
                    for yy, hh in ((0.86, 0.08), (0.72, 0.04), (0.6, 0.04)):
                        kiste(mat, x - 0.17, yy, z - 0.208, x + 0.17, yy + hh, z - 0.188, r=0.005)


def topfpflanze(x, y, z, hoch=0.35, wort='tsvetok', topf='h_ton', art='busch', r=0.07, bluete=None, von=None, frei=True):
    """Topf mit Pflanze; art: busch (gebogene Blätter), hoch (Bogenhanf), kaktus, baum (Stamm mit Krone)."""
    with ding(wort, von, frei=frei):
        dreh(topf, [(r * 0.7, 0), (r * 0.95, r * 1.3), (r * 1.06, r * 1.3), (r * 1.06, r * 1.6), (r * 0.9, r * 1.6), (r * 0.88, r * 1.45), (0, r * 1.45)], x, y, z, 14)
    with ding(wort, von, frei=True, plus=-min(0.05, hoch * 0.12)):                    # Blattwerk: Fläche enger als die Spitzen
        o = y + r * 1.4
        if art == 'kaktus':
            dreh('h_blatt', [(r * 0.45, 0), (r * 0.6, hoch * 0.2), (r * 0.6, hoch * 0.7), (r * 0.35, hoch * 0.94), (0, hoch)], x, o, z, 12, scharf=30)
            kugel(bluete or 'h_rot', r * 0.25, x, o + hoch, z, seg=8, ringe=5)
        elif art == 'hoch':
            for i in range(9):
                a = i * 2.4
                blatt(x + math.sin(a) * r * 0.3, o, z + math.cos(a) * r * 0.3, i * 137, hoch * 0.25, r * 0.7, hebung=3.2 + (i % 3) * 0.4, bogen=0.3, teile=3)
        else:
            if art == 'baum':
                rohr('h_rinde', [(x, o - 0.02, z), (x + 0.015, o + hoch * 0.3, z), (x, o + hoch * 0.6, z)], max(0.008, r * 0.12), seg=6)
            n = 22 if art == 'baum' else 14
            for i in range(n):
                yy = o + (hoch * (0.3 + 0.6 * i / n) if art == 'baum' else 0)
                l = hoch * (0.36 if art == 'baum' else 0.75 + 0.2 * (i % 3))
                blatt(x, yy, z, i * 137.5, l, l * (0.4 if art == 'baum' else 0.22), hebung=0.7 + 0.5 * (i % 3) / 2, bogen=0.85)
            if bluete:
                for i in range(6):
                    a = i * 1.05
                    kugel(bluete, r * 0.32, x + math.sin(a) * hoch * 0.3, o + hoch * (0.55 + 0.1 * (i % 3)), z + math.cos(a) * hoch * 0.3, seg=8, ringe=5)


def buecher(x1, x2, y, z, tief=0.17, hoch=0.25, achse='x', saat=1, wort='knigi', luecke=0.0, von=None):
    """Bücherreihe entlang x (Rücken nach +z) oder entlang 'z' (Rücken nach +x; dann x1, x2 = z-Werte und z = x-Wert der Rückwand)."""
    import random
    rnd = random.Random(saat)
    farben = ['h_buch_rot', 'h_buch_blau', 'h_buch_gruen', 'h_buch_ocker', 'h_creme']
    with ding(wort, von, frei=True):
        a = x1
        while a < x2 - 0.02:
            d = rnd.uniform(0.018, 0.045); hh = hoch * rnd.uniform(0.74, 0.98); m = rnd.choice(farben); tt = tief * rnd.uniform(0.82, 1.0)
            if a + d > x2:
                break
            if rnd.random() < luecke:
                a += d * 2; continue
            q = (a, y, z, a + d - 0.001, y + hh, z + tt) if achse == 'x' else (z, y, a, z + tt, y + hh, a + d - 0.001)
            kiste(m, *q, r=0)
            a += d


def regal(mat, x1, y1, z1, x2, y2, z2, boeden=4, dicke=0.022, wort='polka', offen='+z', von=None, rueck=True):
    """Offenes Regal; gibt die Höhen der Böden zurück (Oberkante). Klickflächen: Rahmen und jeder Boden einzeln (der Inhalt bleibt antippbar)."""
    hoehen = [y1 + (y2 - y1 - dicke) * i / boeden for i in range(boeden + 1)]
    ix, iz = (dicke - 0.003, 0.002) if offen[1] == 'z' else (0.002, dicke - 0.003)      # Böden zwischen den Wangen, vorn 2 mm zurück – sonst flimmert es
    for yy in hoehen:
        with ding(wort, von, frei=yy > 0.3, plus=0.002):
            kiste(mat, x1 + ix, yy, z1 + iz, x2 - ix, yy + dicke, z2 - iz, r=0.003)
    seiten = (((x1, z1, x1 + dicke, z2), (x2 - dicke, z1, x2, z2)) if offen[1] == 'z' else ((x1, z1, x2, z1 + dicke), (x1, z2 - dicke, x2, z2)))
    for a in seiten:
        with ding(wort, von, plus=0.002):
            kiste(mat, a[0], y1 + 0.001, a[1], a[2], y2 - 0.001, a[3], r=0.003)
    if rueck:
        r = {'+z': (x1, z1, x2, z1 + 0.01), '-z': (x1, z2 - 0.01, x2, z2), '+x': (x1, z1, x1 + 0.01, z2), '-x': (x2 - 0.01, z1, x2, z2)}[offen]
        with ding(wort, von, plus=0.0):
            kiste(mat, r[0] + 0.004, y1 + 0.004, r[1] + 0.002, r[2] - 0.004, y2 - 0.004, r[3], r=0)
    return [yy + dicke for yy in hoehen]


def deckenlampe(x, z, h, r=0.24, wort='lyustra', art='schirm', watt=30, farbe=(1.0, 0.9, 0.76)):
    """art: schirm (Stoffschirm am Pendel), kugel (drei Kugeln), flach (Scheibe an der Decke), birne (nackte Glühbirne)"""
    with ding(wort, frei=True):
        if art == 'flach':
            zylinder('h_schirm', r, 0.05, x, h - 0.075, z, 28, fase=0.015); zylinder('h_lack', r + 0.02, 0.026, x, h - 0.026, z, 28)
            u = h - 0.1
        elif art == 'birne':
            rohr('dunkel', [(x, h, z), (x, h - 0.4, z)], 0.005, seg=5); zylinder('dunkel', 0.02, 0.06, x, h - 0.45, z, 10); kugel('h_schirm', 0.045, x, h - 0.49, z, seg=12, ringe=8)
            u = h - 0.56
        elif art == 'kugel':
            rohr('messing', [(x, h, z), (x, h - 0.3, z)], 0.008, seg=6)
            for i in range(3):
                a = i * 2.094
                rohr('messing', [(x, h - 0.3, z), (x + math.sin(a) * r, h - 0.34, z + math.cos(a) * r)], 0.006, seg=6); kugel('h_schirm', 0.075, x + math.sin(a) * r, h - 0.42, z + math.cos(a) * r, seg=14, ringe=9)
            u = h - 0.52
        else:
            rohr('messing', [(x, h, z), (x, h - 0.32, z)], 0.006, seg=6)
            dreh('h_schirm', [(r, 0), (r * 0.72, 0.2), (r * 0.7, 0.2), (r * 0.98, 0.0)], x, h - 0.52, z, 26, offen=True)
            zylinder('h_schirm', r * 0.7, 0.006, x, h - 0.33, z, 26)
            u = h - 0.56
    flaechenlicht(x, u, z, r * 1.6, r * 1.6, (0, -1, 0), watt, farbe)
    if art in ('schirm', 'kugel'):
        flaechenlicht(x, h - 0.2, z, r * 1.6, r * 1.6, (0, 1, 0), watt * 0.35, farbe)


def tischlampe(x, y, z, hoch=0.42, wort='lampa', fuss='messing', schirm='h_schirm', watt=9):
    with ding(wort, frei=True):
        dreh(fuss, [(0.06, 0), (0.06, 0.012), (0.02, 0.03), (0.028, hoch * 0.3), (0.012, hoch * 0.45), (0.01, hoch * 0.62)], x, y, z, 14)
        dreh(schirm, [(0.115, hoch * 0.55), (0.075, hoch), (0.07, hoch), (0.112, hoch * 0.555)], x, y, z, 20, offen=True)
    if watt:
        flaechenlicht(x, y + hoch * 0.54, z, 0.14, 0.14, (0, -1, 0), watt, (1.0, 0.82, 0.58)); flaechenlicht(x, y + hoch * 1.02, z, 0.1, 0.1, (0, 1, 0), watt * 0.6, (1.0, 0.82, 0.58))


def teppich(feld, x1, z1, x2, z2, wort='kovyor', fransen=None, y=0.012):
    """Teppich von der Maltafel (Bild oben = Norden)."""
    with ding(wort, frei=True):
        kiste('h_creme', x1 + 0.004, 0.001, z1 + 0.004, x2 - 0.004, y - 0.002, z2 - 0.004, r=0)
        bild(feld, (x1, y, z2), (x2, y, z2), (x2, y, z1), (x1, y, z1))
        if fransen:
            n = int((z2 - z1) / 0.035)
            for i in range(n):
                z = z1 + (z2 - z1) * (i + 0.5) / n
                for x, s in ((x1, -1), (x2, 1)):
                    kiste(fransen, min(x, x + s * 0.06), 0.001, z - 0.008, max(x, x + s * 0.06), 0.006, z + 0.008, r=0)


def aufhellung(raum, watt=20, farbe=(1.0, 0.96, 0.9)):
    """Weiches Grundlicht unter der Decke, damit keine Ecke absäuft (Pflicht, sparsam: 20–50 W)."""
    flaechenlicht(raum.b / 2, raum.h - 0.03, -raum.t / 2, raum.b * 0.85, raum.t * 0.85, (0, -1, 0), watt, farbe)
