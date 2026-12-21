"""Teile-Skript „Tisch“ der Küche (Plan `kueche`): Esstisch mit rot-weiß kariertem Tischtuch, vier Sprossenstühle mit roten
Kissen, der Stuhl für den Kater (blaues Kissen), der Treteimer und der Weidenkorb mit Tuch.

Maße und Lagen wie in module/kukhnya/kueche_masse.js (TISCH x 5,5, z −0,27, 1,25 × 0,8, Höhe 0,76) und kueche_moebel.js Z. 246–270
sowie kueche_tier.js Z. 15–17. Die App deckt auf das Tischtuch (Oberkante 0,766) und hängt Handtuch/Schürze über die Westlehne
(Lehnenholm bei x 4,435, Oberkante 0,91); Sitzkissen-Oberkante der Stühle ≈ 0,485, die des Katerstuhls 0,49 (dort liegt der Kater).
Klickflächen (kueche_bau.js: `skatert`, `stul`, `musornoe_vedro`) bleiben, wo sie sind: das Tuch hängt 16 cm tief (nicht 16 cm
seitlich) und ragt höchstens 5 cm über die Tischkante hinaus.

Keine eigenen Materialien: alles aus stoffe.py / werkstatt.py. `ry` der Stühle in Radiant wie in three.js (Lehne bei ry = 0 im Norden).
"""
import math

import bmesh

from werkstatt import *  # noqa: F403
from werkstatt import LEUCHTEN, TEILE, drehe, fertig

# Maße des Tisches (kueche_masse.js)
TX, TZ, TW, TD, TH = 5.5, -0.27, 1.25, 0.8, 0.76
SITZ_KISSEN = 0.485          # Oberkante der Sitzkissen (die App legt Dinge auf y 0,485)


# ------------------------------------------------------------------ Hilfen
def _stand():
    return len(TEILE), len(LEUCHTEN)


def _gedreht(n0, m0, mitte, grad):
    """Alles, was seit den Zählerständen n0 (Teile) / m0 (Leuchten) entstanden ist, um die senkrechte Achse durch `mitte` drehen."""
    for o in TEILE[n0:] + LEUCHTEN[m0:]:
        drehe(o, mitte, 'y', grad)


def _dreiecke(n0, m0):
    summe = 0
    for o in TEILE[n0:] + LEUCHTEN[m0:]:
        o.data.calc_loop_triangles()
        summe += len(o.data.loop_triangles)
    return summe


# ------------------------------------------------------------------ Esstisch
def _tischbein(x, z):
    """Gedrechseltes Bein: Fuß, schlanker Schaft, Wulst (Kugel), Ring, kräftiger Kopf unter der Zarge."""
    profil = [(0.018, 0.0), (0.024, 0.01), (0.022, 0.045), (0.017, 0.11), (0.020, 0.34), (0.029, 0.45), (0.038, 0.52),
              (0.030, 0.575), (0.021, 0.592), (0.030, 0.612), (0.034, 0.64), (0.034, 0.72)]
    dreh('k_holz', profil, x, 0.0, z, 10)


def tisch():
    x1, x2, z1, z2 = TX - TW / 2, TX + TW / 2, TZ - TD / 2, TZ + TD / 2
    # Platte: Oberkante 0,76 (das Tischtuch liegt 6 mm darüber)
    kiste('k_holz', x1, TH - 0.045, z1, x2, TH, z2, r=0.004)
    # Zarge (innen, 6 cm von der Kante) – unter dem Tuch kaum zu sehen, aber von der Seite durch den Spalt
    kiste('k_holz', x1 + 0.06, 0.62, z1 + 0.06, x2 - 0.06, TH - 0.045, z1 + 0.08, r=0)
    kiste('k_holz', x1 + 0.06, 0.62, z2 - 0.08, x2 - 0.06, TH - 0.045, z2 - 0.06, r=0)
    kiste('k_holz', x1 + 0.06, 0.62, z1 + 0.08, x1 + 0.08, TH - 0.045, z2 - 0.08, r=0)
    kiste('k_holz', x2 - 0.08, 0.62, z1 + 0.08, x2 - 0.06, TH - 0.045, z2 - 0.08, r=0)
    # Beine
    bx, bz = TW / 2 - 0.1, TD / 2 - 0.1
    for sx in (-1, 1):
        for sz in (-1, 1):
            _tischbein(TX + sx * bx, TZ + sz * bz)
    # Querstreben: je eine zwischen den Beinen an den Stirnseiten, dazu die lange Mittelstrebe (y 0,20)
    for sx in (-1, 1):
        kiste('k_holz', TX + sx * bx - 0.014, 0.19, TZ - bz, TX + sx * bx + 0.014, 0.225, TZ + bz, r=0)
    kiste('k_holz', TX - bx, 0.196, TZ - 0.014, TX + bx, 0.219, TZ + 0.014, r=0)


def tischtuch():
    """Rot-weiß kariertes Tuch: ebene Oberseite auf 0,766, am Rand fällt es 16 cm tief mit weichen Wellen,
    an den Ecken hängt es etwas tiefer und weiter heraus."""
    A, B, y0 = TW / 2, TD / 2, 0.766
    # Randlinie rund um den Tisch mit Eckpunkten (sx, sz = Richtung nach außen)
    ecken = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    rand = []                                           # (px, pz, ox, oz, nahe_ecke, s)
    s = 0.0
    for i, (ax, az) in enumerate(ecken):
        bx_, bz_ = ecken[(i + 1) % 4]
        p0, p1 = (TX + ax * A, TZ + az * B), (TX + bx_ * A, TZ + bz_ * B)
        laenge = math.dist(p0, p1)
        n = max(2, round(laenge / 0.04))
        for k in range(n):
            t = k / n
            px, pz = p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t
            if k == 0:
                ox, oz, ecke = ax, az, 1.0
            elif az == bz_:                              # Kante entlang x: nach außen in z
                ox, oz, ecke = 0, az, 0.0
            else:
                ox, oz, ecke = ax, 0, 0.0
            rand.append((px, pz, ox, oz, s + laenge * t, laenge * t, laenge, ecke))
        s += laenge
    gesamt = s
    # Reihen: (Abstand nach außen, Höhe, Wellenstärke)
    reihen = [(0.0, y0, 0.0), (0.013, y0 - 0.007, 0.0), (0.024, y0 - 0.026, 0.002), (0.028, y0 - 0.06, 0.006),
              (0.030, y0 - 0.11, 0.009), (0.032, y0 - 0.16, 0.011)]
    bm = bmesh.new()
    gitter = []
    for r, (off, hoehe, amp) in enumerate(reihen):
        zeile = []
        for (px, pz, ox, oz, sg, t_auf_kante, kl, ecke) in rand:
            # Abstand zur nächsten Ecke entlang der Kante
            dc = min(t_auf_kante, kl - t_auf_kante)
            nah = math.exp(-(dc / 0.07) ** 2)
            welle = amp * math.sin(sg / 0.20 * 2 * math.pi + 1.3)
            tiefer = 0.030 * nah * (r / (len(reihen) - 1)) ** 1.5      # Ecke hängt tiefer
            weiter = 0.018 * nah * (r / (len(reihen) - 1))
            o = off + welle + weiter
            sehr = 1.0 if (ox and oz) else 1.0
            zeile.append(bm.verts.new((px + ox * o * sehr, hoehe - tiefer + 0.4 * welle, pz + oz * o * sehr)))
        gitter.append(zeile)
    n = len(rand)
    oberseite = bm.faces.new(gitter[0])
    skirt = []
    for za, zb in zip(gitter, gitter[1:]):
        for i in range(n):
            j = (i + 1) % n
            skirt.append(bm.faces.new((za[i], za[j], zb[j], zb[i])))
    bm.normal_update()
    if oberseite.normal.y < 0:
        oberseite.normal_flip()
    for f in skirt:                                      # Außenseite zeigt vom Tisch weg
        c = f.calc_center_median()
        if f.normal.x * (c.x - TX) + f.normal.z * (c.z - TZ) < 0:
            f.normal_flip()
    fertig(bm, 'k_karo', scharf=80)


# ------------------------------------------------------------------ Stühle
def _kissen_rot(x, z):
    polster('k_rot', x - 0.18, 0.46, z - 0.15, x + 0.18, 0.478, z + 0.195, r=0.012, wulst=0.007, fein=2)


def sprossenstuhl(x, z, ry):
    """Küchenstuhl mit Sprossenlehne; Lehne bei ry = 0 im Norden (−z). Sitz 0,42 … 0,46, Kissen bis 0,485,
    Lehnenholm Oberkante 0,91 bei 0,185 m hinter der Mitte."""
    n0, m0 = _stand()
    kiste('k_holz_hell', x - 0.2, 0.42, z - 0.2, x + 0.2, 0.46, z + 0.2, r=0.004)
    _kissen_rot(x, z)
    for sx in (-1, 1):
        zylinder('k_holz', 0.016, 0.42, x + sx * 0.17, 0.0, z + 0.17, seg=8, fase=0.003)           # Vorderbeine
        zylinder('k_holz', 0.016, 0.90, x + sx * 0.17, 0.0, z - 0.17, seg=8, fase=0.003)           # Hinterbeine = Lehnpfosten
        kiste('k_holz', x + sx * 0.17 - 0.007, 0.17, z - 0.17, x + sx * 0.17 + 0.007, 0.184, z + 0.17, r=0)   # Seitenstrebe
    kiste('k_holz', x - 0.17, 0.2, z + 0.163, x + 0.17, 0.214, z + 0.177, r=0)                      # Vorderstrebe
    kiste('k_holz', x - 0.2, 0.855, z - 0.202, x + 0.2, 0.91, z - 0.168, r=0.008, seg=2)             # Lehnenholm
    kiste('k_holz', x - 0.17, 0.54, z - 0.196, x + 0.17, 0.58, z - 0.174, r=0)                       # untere Leiste
    for dx in (-0.12, -0.06, 0.0, 0.06, 0.12):                                                      # Sprossen
        dreh('k_holz', [(0.007, 0.58), (0.010, 0.60), (0.008, 0.64), (0.012, 0.70), (0.008, 0.76), (0.011, 0.82), (0.007, 0.855)],
             x + dx, 0.0, z - 0.185, seg=6)
    _gedreht(n0, m0, (x, 0, z), math.degrees(ry))


def katerstuhl(x=2.12, z=-1.4):
    """Stuhl mit hoher Brettlehne im Westen und blauem Kissen (Oberkante 0,49), auf dem der Kater schläft."""
    kiste('k_holz_hell', x - 0.25, 0.40, z - 0.25, x + 0.25, 0.44, z + 0.25, r=0.004)
    for sx in (-1, 1):
        for sz in (-1, 1):
            zylinder('k_holz', 0.017, 0.40, x + sx * 0.21, 0.0, z + sz * 0.21, seg=8, fase=0.003)
    for sz in (-1, 1):                                                                              # Seitenstreben
        kiste('k_holz', x - 0.21, 0.16, z + sz * 0.21 - 0.007, x + 0.21, 0.174, z + sz * 0.21 + 0.007, r=0)
    # Lehne: drei Bretter mit schmalen Fugen, mittleres höher (bis 0,94)
    for dz, h in ((-0.165, 0.90), (0.0, 0.94), (0.165, 0.90)):
        kiste('k_holz', x - 0.25, 0.44, z + dz - 0.079, x - 0.21, h, z + dz + 0.079, r=0.006, seg=2)
    polster('k_kobalt', x - 0.205, 0.44, z - 0.22, x + 0.22, 0.482, z + 0.22, r=0.016, wulst=0.008, fein=2)


# ------------------------------------------------------------------ Treteimer
def treteimer(x=2.0, z=-1.85):
    """Stahleimer mit Rillen, dunklem Deckel mit Knauf, Scharnier und Fußpedal vorn (Süd)."""
    prof = [(0.136, 0.0), (0.146, 0.012), (0.151, 0.05), (0.15, 0.09), (0.154, 0.10), (0.15, 0.11), (0.15, 0.29),
            (0.154, 0.30), (0.15, 0.31), (0.15, 0.385), (0.153, 0.398), (0.15, 0.40)]
    dreh('stahl', prof, x, 0.0, z, 20, scharf=60)
    dreh('dunkel', [(0.155, 0.392), (0.158, 0.40), (0.157, 0.412), (0.14, 0.424), (0.07, 0.432), (0.0, 0.434)], x, 0.0, z, 20, scharf=60)
    zylinder('chrom', 0.014, 0.01, x, 0.43, z, seg=8, fase=0.002)
    kiste('stahl', x - 0.035, 0.37, z - 0.165, x + 0.035, 0.42, z - 0.148, r=0.003)                # Scharnier hinten
    # Pedal: Platte vorn, Hebelarm zum Eimer
    kiste('dunkel', x - 0.05, 0.012, z + 0.2, x + 0.05, 0.028, z + 0.26, r=0.003)
    rohr('stahl', [(x, 0.03, z + 0.2), (x, 0.045, z + 0.15)], 0.008, seg=6)


# ------------------------------------------------------------------ Weidenkorb
def korb(x=2.1, z=-0.85):
    """Geflochtener Korb (weitet sich nach oben, Wulstrand, zwei Henkel) mit Tuch und einem roten Zipfel."""
    prof = [(0.17, 0.0), (0.18, 0.012)]
    for i in range(8):                                   # waagrechte Flechtbänder: Radius wechselt leicht
        h = 0.03 + i * 0.027
        r = 0.185 + 0.055 * (h - 0.012) / 0.248
        prof += [(r + 0.004, h), (r - 0.002, h + 0.0135)]
    prof += [(0.245, 0.262), (0.252, 0.272), (0.247, 0.284), (0.236, 0.272), (0.2, 0.15), (0.17, 0.06), (0.0, 0.05)]
    dreh('k_korb', prof, x, 0.0, z, 20, scharf=70)
    for sx in (-1, 1):                                   # Henkel
        rohr('k_korb', [(x + sx * 0.242, 0.17, z), (x + sx * 0.285, 0.21, z), (x + sx * 0.285, 0.25, z), (x + sx * 0.248, 0.272, z)],
             0.011, seg=6, rund=0.04)
    # Tuch: weiß, locker hineingelegt, leicht verdreht; roter Streifen am Rand
    tuch = polster('waesche', x - 0.15, 0.25, z - 0.12, x + 0.15, 0.272, z + 0.12, r=0.01, wulst=0.007, fein=2)
    drehe(tuch, (x, 0.0, z), 'y', math.degrees(0.3))
    zipfel = polster('k_rot', x - 0.09, 0.262, z + 0.06, x + 0.09, 0.372, z + 0.082, r=0.008, wulst=0.004, fein=2, ohne=())
    drehe(zipfel, (x, 0.0, z + 0.07), 'y', math.degrees(0.2))


# ------------------------------------------------------------------ Bauplan
def bau():
    tisch()
    tischtuch()
    for sx, sz, ry in ((TX - 0.88, TZ, math.pi / 2), (TX + 0.78, TZ, -math.pi / 2), (TX - 0.2, TZ - 0.7, 0.0), (TX - 0.2, TZ + 0.77, math.pi)):
        sprossenstuhl(sx, sz, ry)
    katerstuhl()
    treteimer()
    korb()
