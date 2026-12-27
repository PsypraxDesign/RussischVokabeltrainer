"""Sparsame enge Klickflächen für Garage und Garten: Jedes benannte Ding beginnt mit EINEM Quader; geteilt wird nur dort, wo ein Tipp
sonst das falsche Ding träfe. Gemessen wird mit eigenen Probeblicken (von begehbaren Stellen auf sichtbare Stellen der Dinge), bis
HOECHSTENS Quader erreicht sind. Dazu Prüfpunkte, die wirklich auf der Fläche liegen.
Plan: FLAECHEN = lambda: eng.flaechen_json(AUGEN)"""
import math
import random

import numpy as np

import kit

HOECHSTENS = 2990                                         # Stücke je Raum (Obergrenze 3000: die App legt je Stück ein Objekt an)
KLEINSTE = 0.045                                           # kürzere Quader werden nicht mehr geteilt
VOR = dict(nomer=0.02, yabloko=0.07, ogurets=0.03, ugli=0.02, utochka=0.02,
           tsvetok=0.01, limon=0.015, samena=0.02, opryskivatel=0.02, kormushka=0.02, nozhnitsy=0.02)     # Kleines steht vor
SCHLANK = dict(ukrop=0.02, yablonya=0.07, tsvety=0.02, kletka=0.006, limonnoe_derevo=0.015, paporotnik=0.015, fikus=0.015, palma=0.015, kashpo=0.015, bazilik=0.015)    # Laub und Halme sind luftig: die Quader bleiben darunter
AUGE = 1.6


def _app(ob, v):
    q = ob.matrix_world @ v.co
    return (q.x, q.z, -q.y)


def _dreiecke(ob):
    ob.data.calc_loop_triangles()
    ecken = [_app(ob, v) for v in ob.data.vertices]
    return [tuple(ecken[i] for i in t.vertices) for t in ob.data.loop_triangles]


def _flaeche(a, b, c):
    u = [b[i] - a[i] for i in range(3)]
    v = [c[i] - a[i] for i in range(3)]
    k = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    return 0.5 * sum(x * x for x in k) ** 0.5


def _punkte_auf(dr, anzahl, rnd):
    """Zufällige Stellen auf den Dreiecken, nach Fläche verteilt."""
    aus = []
    for a, b, c in rnd.choices(dr, [max(_flaeche(*t), 1e-9) for t in dr], k=anzahl):
        u, v = rnd.random(), rnd.random()
        if u + v > 1:
            u, v = 1 - u, 1 - v
        aus.append([a[i] + (b[i] - a[i]) * u + (c[i] - a[i]) * v for i in range(3)])
    return aus


def _quader(wort, dr):
    lo = [min(p[i] for t in dr for p in t) for i in range(3)]
    hi = [max(p[i] for t in dr for p in t) for i in range(3)]
    for i in range(3):
        mass = hi[i] - lo[i]
        if wort in SCHLANK:
            p = max(-SCHLANK[wort], (0.02 - mass) / 2)
        else:
            p = max(VOR.get(wort, 0.004), (0.016 - mass) / 2)
        lo[i] -= p
        hi[i] += p
    return lo + hi


def _halbiere(dr):
    """Die Dreiecke an der längsten Achse in zwei Hälften; große Dreiecke werden dafür selbst geteilt."""
    lo = [min(p[i] for t in dr for p in t) for i in range(3)]
    hi = [max(p[i] for t in dr for p in t) for i in range(3)]
    mass = [h - l for l, h in zip(lo, hi)]
    achse = mass.index(max(mass))
    if mass[achse] <= KLEINSTE:
        return None
    mitte = (lo[achse] + hi[achse]) / 2
    links, rechts = [], []
    stapel = list(dr)
    while stapel:
        t = stapel.pop()
        werte = [p[achse] for p in t]
        if max(werte) - min(werte) > mass[achse] / 2:
            i = max(range(3), key=lambda k: abs(t[k][achse] - t[(k + 1) % 3][achse]))
            a, b, c = t[i], t[(i + 1) % 3], t[(i + 2) % 3]
            m = tuple((a[k] + b[k]) / 2 for k in range(3))
            stapel += [(a, m, c), (m, b, c)]
        else:
            (links if sum(werte) / 3 < mitte else rechts).append(t)
    return (links, rechts) if links and rechts else None


def _proben(augen, hindernisse, bloecke, je=70):
    """Blicke: von begehbaren Stellen auf Stellen der Dinge, die von dort wirklich zu sehen sind."""
    import bpy
    from mathutils.bvhtree import BVHTree
    ecken, flaechen = [], []
    for ob in bpy.context.scene.objects:
        if ob.type != 'MESH':
            continue
        for t in _dreiecke(ob):
            n = len(ecken)
            ecken += t
            flaechen.append((n, n + 1, n + 2))
    baum = BVHTree.FromPolygons(ecken, flaechen)
    stellen = []
    for x1, z1, x2, z2 in augen:
        for i in range(int((x2 - x1) / 0.8) + 1):
            for j in range(int((z2 - z1) / 0.8) + 1):
                x, z = x1 + i * 0.8, z1 + j * 0.8
                if not any(a - 0.25 < x < c + 0.25 and b - 0.25 < z < d + 0.25 for a, b, c, d in hindernisse):
                    stellen.append((x, AUGE, z))
    rnd = random.Random(11)
    ziele = [(p, w) for w, dr in bloecke for p in _punkte_auf(dr, je, rnd)]
    o, r, weit, wort = [], [], [], []
    for p, w in ziele:
        nah = [s for s in stellen if 0.5 < math.dist(s, p) < 4.0]
        for s in rnd.sample(nah, min(16, len(nah))):
            L = math.dist(s, p)
            v = [(p[i] - s[i]) / L for i in range(3)]
            if not -0.95 < math.asin(v[1]) < 0.5:
                continue
            treffer = baum.ray_cast(s, v, L + 0.1)
            if treffer[0] is None or treffer[3] > L - 0.05:
                o.append(s)
                r.append(v)
                weit.append(L)
                wort.append(w)
    return np.array(o, np.float32), np.array(r, np.float32), np.array(weit, np.float32), wort


def _eintritt(o, inv, boxen):
    """Entfernung, in der jeder Blick in jeden Quader eintritt (inf = vorbei)."""
    nah = np.zeros((len(o), len(boxen)), np.float32)
    fern = np.full((len(o), len(boxen)), 1e9, np.float32)
    for i in range(3):
        a = (boxen[None, :, i] - o[:, i, None]) * inv[:, i, None]
        b = (boxen[None, :, i + 3] - o[:, i, None]) * inv[:, i, None]
        np.maximum(nah, np.minimum(a, b), out=nah)
        np.minimum(fern, np.maximum(a, b), out=fern)
    nah[nah > fern] = np.inf
    return nah


def _verfeinern(bloecke, fest, augen, hindernisse):
    o, r, weit, soll = _proben(augen, hindernisse, bloecke)
    inv = 1.0 / np.where(np.abs(r) < 1e-6, 1e-6, r)
    namen = sorted({w for w, _ in bloecke} | {w for w, _ in fest} | set(soll))
    nr = {w: i for i, w in enumerate(namen)}
    soll = np.array([nr[w] for w in soll])
    platz = HOECHSTENS + 4
    boxen = np.full((platz, 6), 0, np.float32)
    boxen[:] = (1e6, 1e6, 1e6, 1e6 + 1, 1e6 + 1, 1e6 + 1)
    wort = np.zeros(platz, np.int32)
    inhalt = [None] * platz                                # None = fester Quader oder nicht mehr teilbar
    n = 0
    for w, box in fest:
        boxen[n], wort[n] = box, nr[w]
        n += 1
    for w, dr in bloecke:
        boxen[n], wort[n], inhalt[n] = _quader(w, dr), nr[w], dr
        n += 1
    sieger = np.zeros(len(o), np.int32)
    wie_weit = np.zeros(len(o), np.float32)

    def neu(idx):
        for s in range(0, len(idx), 1500):
            j = idx[s:s + 1500]
            e = _eintritt(o[j], inv[j], boxen[:n])
            sieger[j] = e.argmin(1)
            wie_weit[j] = e.min(1)

    neu(np.arange(len(o)))
    teilbar = np.array([d is not None for d in inhalt])
    while n < HOECHSTENS:
        falsch = (wort[sieger] != soll) & np.isfinite(wie_weit)
        schuld = np.bincount(sieger[falsch], minlength=platz) * teilbar
        k = int(schuld.argmax())
        if schuld[k] == 0:
            break
        haelften = _halbiere(inhalt[k])
        if haelften is None:
            teilbar[k] = False
            continue
        w = namen[wort[k]]
        a, b = haelften
        inhalt[k], inhalt[n] = a, b
        boxen[k], boxen[n], wort[n] = _quader(w, a), _quader(w, b), wort[k]
        teilbar[n] = True
        n += 1
        neu(np.nonzero((sieger == k) | (sieger == n - 1))[0])
    falsch = int(((wort[sieger] != soll) & np.isfinite(wie_weit)).sum())
    print(f'eng: {n} Stücke, Probeblicke richtig {100 - 100 * falsch / max(1, len(o)):.1f} % von {len(o)}')
    return [[namen[wort[i]], *[round(float(v), 3) for v in boxen[i]]] for i in range(n)]


def flaechen_json(augen):
    d = kit.flaechen_json()
    bloecke, pruef, fest = [], [], []
    rnd = random.Random(3)
    for ding, inhalt in kit.FLAECHEN:
        if ding is None:                                   # Flächen ohne Modell (Wände, Himmel)
            b = inhalt['box']
            if inhalt.get('stueck') or min(b[3] - b[0], b[4] - b[1], b[5] - b[2]) <= 0.25:
                fest.append((inhalt['wort'], b))
            continue
        dr = [t for ob in inhalt for t in _dreiecke(ob)]
        if not dr:
            continue
        pruef += [[*[round(v, 3) for v in p], ding.f['wort']] for p in _punkte_auf(dr, 10, rnd)]
        if ding.kasten:
            bloecke.append((ding.f['wort'], dr))
    d['stuecke'] = _verfeinern(bloecke, fest, augen, d['hindernisse'])
    d['pruef'] = pruef
    return d
