"""Teile-Skript „Kühlschrank“ der Küche (Plan `kueche`): der offen stehende Kühlschrank in der Nordwestecke (x 1,7 … 2,4,
z −5,5 … −4,8, Höhe 1,95) samt Tür, Magneten und Zetteln an der Südseite sowie die Gemüsekiste daneben.

Vorlage: module/kukhnya/kueche_moebel.js Z. 183–211. Die Höhen der Glasböden (0,5 / 0,86 / 1,22 / 1,56) und der Gemüseschublade
bleiben exakt: dort stellt die App Milch, Eier usw. auf (kueche_vorrat.js). Offen ist die Ostseite (x 2,4). Die Tür hängt an der
Nordkante (x 2,4, z −5,49) und ist um 80° aufgeschwenkt (three.js rotation.y = 80°): sie steht dann quer vor dem Kühlschrank
und zeigt ihre Innenseite (Fächer, Dichtung) nach Süden. Nicht gebaut wird, was die App zeichnet: Vorräte, Kartoffeln usw.

Eigenes Material: `kh_zettel` (hellblauer Zettel). Alles andere aus stoffe.py / werkstatt.py.
"""
import math

import bmesh

from werkstatt import *  # noqa: F403
from werkstatt import LEUCHTEN, TEILE, drehe, fertig, material

X1, Z1 = 1.7, -5.5          # Westkante und Nordkante des Kühlschranks
X2, Z2 = X1 + 0.7, Z1 + 0.7  # Ostkante (offene Seite), Südkante
HOEHE = 1.95
BRETTER = [0.5, 0.86, 1.22, 1.56]   # Unterkanten der Glasböden – nicht ändern


def _stoffe():
    material('kh_zettel', '#bcd6ea', glanz=0.1, rau=0.8)   # hellblauer Zettel an der Südwand


def _stand():
    return len(TEILE), len(LEUCHTEN)


def _gedreht(n0, m0, mitte, achse, grad):
    """Alles, was seit den Zählerständen n0 / m0 entstanden ist, um `mitte` drehen."""
    for o in TEILE[n0:] + LEUCHTEN[m0:]:
        drehe(o, mitte, achse, grad)


# ------------------------------------------------------------------ Korpus
def korpus():
    """Weiße Hülle mit runden Kanten: Rückwand, zwei Seiten, Deckel, Sockelplatte; helle Innenwand."""
    kiste('k_kuehl', X1, 0.0, Z1, X2, 0.1, Z2, r=0.01, seg=2)                              # Sockelplatte
    kiste('k_kuehl', X1, 1.87, Z1, X2, HOEHE, Z2, r=0.012, seg=2)                          # Deckel
    kiste('k_kuehl', X1, 0.099, Z1, X1 + 0.04, 1.871, Z2, r=0)                             # Rückwand
    kiste('k_kuehl', X1 + 0.04, 0.099, Z1, X2, 1.871, Z1 + 0.04, r=0)                      # Nordseite
    kiste('k_kuehl', X1 + 0.04, 0.099, Z2 - 0.04, X2, 1.871, Z2, r=0)                      # Südseite
    # helle Innenwand (Rückwand innen), davor die Vorräte
    kiste('k_kuehl_innen', X1 + 0.04, 0.1, Z1 + 0.04, X1 + 0.06, 1.87, Z2 - 0.04, r=0)
    # Sockelfüße vorn (gummi), kleine Details am Fuß
    for z in (Z1 + 0.06, Z2 - 0.06):
        kiste('gummi', X2 - 0.06, 0.0, z - 0.03, X2 - 0.02, 0.012, z + 0.03, r=0)


def boeden():
    """Vier Glasböden mit Stahlleiste vorn (Höhen wie im JS) und Gemüseschublade."""
    for y in BRETTER:
        kiste('k_kuehl_innen', X1 + 0.06, y, Z1 + 0.04, X1 + 0.68, y + 0.012, Z2 - 0.04, r=0)    # Glas
        kiste('stahl', X1 + 0.076, y + 0.0005, Z2 - 0.07, X1 + 0.676, y + 0.037, Z2 - 0.062, r=0)   # Leiste an der Südseite (wie im JS)
        kiste('stahl', X1 + 0.676, y + 0.0005, Z1 + 0.058, X1 + 0.684, y + 0.037, Z2 - 0.058, r=0)   # Leiste vorn (Ostkante)
        kiste('stahl', X1 + 0.07, y + 0.0005, Z1 + 0.045, X1 + 0.676, y + 0.014, Z1 + 0.055, r=0)   # Rand hinten/Nord
    # Gemüseschublade (unten) mit Stahldeckel und Griffleiste
    kiste('k_kuehl_innen', X1 + 0.12, 0.12, Z1 + 0.075, X1 + 0.62, 0.32, Z1 + 0.625, r=0.006)
    kiste('stahl', X1 + 0.12, 0.32, Z1 + 0.075, X1 + 0.62, 0.35, Z1 + 0.625, r=0.004)
    kiste('stahl', X1 + 0.625, 0.25, Z1 + 0.2, X1 + 0.645, 0.275, Z1 + 0.5, r=0.004)           # Griff


def licht():
    """Innenleuchte unter dem Deckel (leuchtet)."""
    kiste('k_kuehllicht', X1 + 0.12, 1.83, Z1 + 0.1, X1 + 0.62, 1.85, Z1 + 0.6, r=0)


# ------------------------------------------------------------------ Tür
def tuer():
    """Tür am Scharnier (x 2,4, z −5,49), 80° aufgeschwenkt. Zuerst im Ruhezustand (Blatt entlang +z) gebaut, dann gedreht.
    Innenseite zeigt in Ruhelage nach −x (die Fächer stehen bei x −0,12 … −0,02 vom Scharnier)."""
    n0, m0 = _stand()
    hx, hz = X2, Z1 + 0.01
    # Blatt (außen weiß), 4 cm dick, von y 0,02 bis 1,92
    kiste('k_kuehl', hx - 0.02, 0.02, hz, hx + 0.02, 1.92, hz + 0.7, r=0.012, seg=2)
    # Dichtung: Rahmen aus Gummi auf der Innenseite
    g = 0.0035
    kiste('gummi', hx - 0.028, 0.045, hz + 0.02, hx - 0.0185, 0.065, hz + 0.68, r=0)       # unten
    kiste('gummi', hx - 0.028, 1.875, hz + 0.02, hx - 0.0185, 1.895, hz + 0.68, r=0)       # oben
    kiste('gummi', hx - 0.028, 0.065, hz + 0.02, hx - 0.0185, 1.875, hz + 0.04, r=0)       # Scharnierseite
    kiste('gummi', hx - 0.028, 0.065, hz + 0.66, hx - 0.0185, 1.875, hz + 0.68, r=0)       # Griffseite
    # drei Fächer: Boden mit Stahlkante (je y 0,45 / 0,85 / 1,25) und Vorderleiste
    for y in (0.45, 0.85, 1.25):
        kiste('k_kuehl_innen', hx - 0.119, y, hz + 0.05, hx - 0.0195, y + 0.02, hz + 0.65, r=0)              # Boden des Fachs
        kiste('stahl', hx - 0.122, y + 0.004, hz + 0.0495, hx - 0.108, y + 0.09, hz + 0.6505, r=0)         # Stahlkante außen
        kiste('k_kuehl_innen', hx - 0.1175, y + 0.004, hz + 0.0485, hx - 0.0205, y + 0.07, hz + 0.0605, r=0)  # Seitenrand (Scharnier)
        kiste('k_kuehl_innen', hx - 0.1165, y + 0.004, hz + 0.6395, hx - 0.0215, y + 0.07, hz + 0.6515, r=0)  # Seitenrand (Griff)
    # Griff außen (Tür-Außenseite nach +x)
    kiste('stahl', hx + 0.02, 0.85, hz + 0.6, hx + 0.045, 1.35, hz + 0.64, r=0.004)
    # Scharniere
    for y in (0.12, 1.78):
        zylinder('stahl', 0.012, 0.1, hx, y, hz - 0.002, seg=8)
    _gedreht(n0, m0, (hx, 0.0, hz), 'y', 80)


# ------------------------------------------------------------------ Südseite: Schild, Magnete, Zettel
def _flachkugel(mat, r, x, y, z, flach=0.5, seg=8, ringe=5):
    """Magnet: Kugel, in z auf `flach` gequetscht (nach Süden, +z)."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=ringe, radius=1.0)
    for v in bm.verts:
        v.co = (x + v.co.x * r, y + v.co.y * r, z + v.co.z * r * flach)
    return fertig(bm, mat, scharf=80)


def suedseite():
    """Namensschild (Stahl), vier Magnete und drei Zettel (JS Z. 203–206)."""
    z0 = Z2   # Außenfläche der Südwand
    kiste('stahl', X1 + 0.25, 1.7, z0 - 0.001, X1 + 0.45, 1.75, z0 + 0.012, r=0.003)           # Namensschild
    # Zettel (flach auf der Wand, 5 mm hoch)
    zt = kiste('k_creme', X1 + 0.2, 1.33, z0 - 0.001, X1 + 0.4, 1.47, z0 + 0.004, r=0)           # weißer Zettel
    kz = kiste('k_holz_hell', X1 + 0.44, 1.075, z0 - 0.001, X1 + 0.56, 1.165, z0 + 0.004, r=0)   # gelbbrauner Zettel, 0,1 rad gedreht
    drehe(kz, (X1 + 0.5, 1.12, z0), 'z', 5.7)
    kb = kiste('kh_zettel', X1 + 0.085, 0.845, z0 - 0.001, X1 + 0.255, 0.955, z0 + 0.004, r=0)   # blauer Zettel
    drehe(kb, (X1 + 0.17, 0.9, z0), 'z', -2.9)
    # Magnete (r 2,2 cm): rot, kobaltblau, gelb, grün
    for dx, y, mat in ((0.18, 1.45, 'k_rot'), (0.34, 1.32, 'k_kobalt'), (0.5, 1.5, 'gelb'), (0.27, 1.12, 'k_gruen')):
        _flachkugel(mat, 0.022, X1 + dx, y, z0 + 0.0085, 0.5)


# ------------------------------------------------------------------ Gemüsekiste
def gemuesekiste():
    """Holzkiste am Boden daneben (x 1,72 … 2,38, z −4,8 … −4,3, 0,26 hoch) mit Trenner, Latten und Eckpfosten.
    Innen bleibt Platz für die Kartoffeln usw. der App (Boden bis 0,03)."""
    cx, cz = 2.05, -4.55
    xa, xb = cx - 0.33, cx + 0.33
    za, zb = cz - 0.25 + 0.003, cz + 0.25            # 3 mm Abstand zur Kühlschrank-Südwand
    kiste('k_holz', xa, 0.0, za, xb, 0.03, zb, r=0.002)                                      # Boden
    # Eckpfosten
    for x in (xa, xb - 0.03):
        for z in (za, zb - 0.03):
            kiste('k_holz', x, 0.03, z, x + 0.03, 0.26, z + 0.03, r=0.002)
    # Latten: zwei Reihen (y 0,04–0,12 und 0,15–0,26 mit Lücke) an den vier Seiten
    for y1, y2 in ((0.035, 0.115), (0.145, 0.26)):
        for z in (za, zb - 0.03):
            kiste('k_holz', xa + 0.03, y1, z, xb - 0.03, y2, z + 0.03, r=0.002)              # Nord- und Südwand
        for x in (xa, xb - 0.03):
            kiste('k_holz', x, y1, za + 0.03, x + 0.03, y2, zb - 0.03, r=0.002)              # West- und Ostwand
    # Trenner (volle Höhe) und kurzes Querholz
    kiste('k_holz', cx - 0.015, 0.03, za + 0.03, cx + 0.015, 0.26, zb - 0.03, r=0.002)
    kiste('k_holz', xa + 0.03, 0.115, cz - 0.015, xb - 0.03, 0.145, cz + 0.015, r=0.002)


def bau():
    _stoffe()
    korpus()
    boeden()
    licht()
    tuer()
    suedseite()
    gemuesekiste()
