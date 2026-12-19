"""Ersatzbild der Küche (gezeichnet, 1000 x 620) und Außenbild für die Straße.

zeichne(inhalt, ordner) schreibt innen.svg und aussen.svg. In innen.svg hat jedes Wort eine Gruppe `hs-<id>`, jede Zutat zusätzlich eine Klickfläche
`ziel-z-<id>` (Stufe „Zutaten holen“), die Platzzonen für „Tisch decken“ (`ziel-t-<ort>`) liegen in der Gruppe `tisch-detail`
(Tischplatte von oben; auftrag.js blendet sie nur in der Stufe stol ein), die Gäste in `gast-ded`, `gast-natasha`, `gast-sasha`
(schalter.js blendet sie in der Stufe obed ein). Alles ist gemalt – keine Bilddateien, keine Schrift.
"""
import os

WAND, HOLZ, HOLZ_D, HOLZ_L = "#f2e8d2", "#b98652", "#8f6339", "#d9ab74"
KOB, KOB_L, ROT, WEISS, STAHL, STAHL_D = "#2c5f9e", "#7aa3d6", "#c0392b", "#faf7f0", "#cfd5d9", "#8a949b"
HAUT = "#f1c8a0"


def R(x, y, w, h, fill, rx=0, stroke=None, sw=1, op=None):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}"' + (f' rx="{rx}"' if rx else "") + f' fill="{fill}"'
            + (f' stroke="{stroke}" stroke-width="{sw}"' if stroke else "") + (f' opacity="{op}"' if op else "") + "/>")


def E(cx, cy, rx, ry, fill, stroke=None, sw=1, op=None):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}"' if stroke else "")
            + (f' opacity="{op}"' if op else "") + "/>")


def P(d, fill="none", stroke=None, sw=1, cap="round", op=None):
    fill = fill or "none"
    return (f'<path d="{d}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="{cap}" stroke-linejoin="round"' if stroke else "")
            + (f' opacity="{op}"' if op else "") + "/>")


def PG(pts, fill, stroke=None, sw=1):
    return f'<polygon points="{pts}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else "") + "/>"


def kranz(cx, cy, rx, ry, n=14, farbe=KOB):
    """Kobaltblaue Tupfen-Reihe wie bei Gschel-Porzellan."""
    import math
    return "".join(E(round(cx + rx * math.cos(2 * math.pi * i / n), 1), round(cy + ry * math.sin(2 * math.pi * i / n), 1), 2.2, 1.6, farbe) for i in range(n))


# ---------------------------------------------------------------------------------------------------------------- Bilder der Dinge
# Jede Funktion zeichnet in absoluten Koordinaten innerhalb ihres Kastens (x, y, w, h).
def a_moloko(x, y, w, h):
    return (R(x + 2, y + 14, w - 4, h - 14, "#f6f9fc", 2, "#9fb3c6") + PG(f"{x + 2},{y + 14} {x + w / 2},{y} {x + w - 2},{y + 14}", "#e3ecf4", "#9fb3c6")
            + R(x + 2, y + 28, w - 4, 14, "#4a84c9") + E(x + w / 2, y + 35, 4.5, 4, "#f6f9fc") + P(f"M{x + 6},{y + 46} h{w - 12}", None, "#b8c8d8", 1.5))


def a_smetana(x, y, w, h):
    return (R(x + 2, y + 6, w - 4, h - 6, "#fffdf2", 6, "#c9c3a8") + R(x, y, w, 9, KOB, 3) + R(x + 6, y + 18, w - 12, 12, "#fff", 2, "#d9d4bf", 0.8)
            + P(f"M{x + 10},{y + 24} q4,-6 8,0 t8,0", None, KOB, 1.4))


def a_kvas(x, y, w, h):
    return (R(x + w * .32, y, w * .36, 12, "#6b3a16", 2) + P(f"M{x + w * .34},{y + 12} Q{x + 1},{y + 22} {x + 1},{y + 34} V{y + h - 3} Q{x + 1},{y + h} {x + 5},{y + h} H{x + w - 5} Q{x + w - 1},{y + h} {x + w - 1},{y + h - 3} V{y + 34} Q{x + w - 1},{y + 22} {x + w * .66},{y + 12} Z", "#8c4c1c", "#5e3210", 1)
            + R(x + 3, y + 28, w - 6, 20, "#f0e2bc", 2) + P(f"M{x + 7},{y + 38} h{w - 14}", None, "#8c4c1c", 2))


def a_mayonez(x, y, w, h):
    return (R(x + 1, y + 8, w - 2, h - 8, "#f6e9a8", 6, "#cbbd7a") + R(x + 2, y, w - 4, 10, ROT, 3) + R(x + 4, y + 16, w - 8, 14, "#fff", 2, "#e0d9aa", 0.8)
            + P(f"M{x + 7},{y + 23} h{w - 14}", None, ROT, 2))


def a_tvorog(x, y, w, h):
    return (P(f"M{x + 2},{y + 18} Q{x + 4},{y + h} {x + w / 2},{y + h} Q{x + w - 4},{y + h} {x + w - 2},{y + 18} Z", WEISS, KOB, 1.3)
            + P(f"M{x + 6},{y + 22} h{w - 12}", None, KOB, 1.3) + P(f"M{x + 6},{y + 18} Q{x + 12},{y} {x + w / 2},{y + 3} Q{x + w - 10},{y} {x + w - 6},{y + 18} Z", "#fffdf3", "#d8d3b8", 1)
            + "".join(E(x + 12 + i * 8, y + 12 + (i % 2) * 3, 1.6, 1.3, "#e8e2c8") for i in range(4)))


def a_maslo(x, y, w, h):
    return (E(x + w / 2, y + h - 5, w / 2, 5, WEISS, KOB, 1.2) + R(x + 5, y + 4, w - 10, h - 11, "#f4d870", 3, "#c9a93a") + R(x + 5, y + 4, (w - 10) * .45, h - 11, "#d8d8dc", 3, "#a8a8b0")
            + P(f"M{x + 8},{y + 8} h{(w - 10) * .4}", None, "#fff", 1.5))


def a_yaytso(x, y, w, h):
    s = R(x, y + h * .45, w, h * .55, "#bdb7ac", 4, "#8f897e")
    for i in range(4):
        s += E(x + 6 + i * (w - 12) / 3, y + h * .42, 6, 8, "#f6e9d2", "#d4c3a0", 1)
    return s


def a_kolbasa(x, y, w, h):
    return (P(f"M{x + 4},{y + h / 2} Q{x + 4},{y + 4} {x + w * .5},{y + 6} Q{x + w - 4},{y + 6} {x + w - 4},{y + h / 2} Q{x + w - 4},{y + h - 4} {x + w * .5},{y + h - 4} Q{x + 4},{y + h - 4} {x + 4},{y + h / 2} Z", "#c4605a", "#8c3a36", 1.3)
            + P(f"M{x + 10},{y + 14} Q{x + w * .5},{y + 8} {x + w - 10},{y + 14}", None, "#e08a80", 2.5) + R(x + w - 14, y + h / 2 - 3, 12, 6, "#e8d29a", 2)
            + E(x + 16, y + h / 2, 5, 9, "#e8a090", "#8c3a36", 1) + "".join(E(x + 14 + i * 4, y + 12 + i * 3, 1, 1, "#f4d4c8") for i in range(3)))


def a_myaso(x, y, w, h):
    return (E(x + w / 2, y + h - 8, w / 2, 8, WEISS, KOB, 1.2) + P(f"M{x + 6},{y + h - 12} Q{x + 2},{y + 14} {x + 22},{y + 8} Q{x + 40},{y + 2} {x + w - 6},{y + 18} Q{x + w},{y + h - 8} {x + w - 14},{y + h - 10} Z", "#c9524a", "#8c2f2a", 1.3)
            + P(f"M{x + 14},{y + 18} q10,6 18,0 M{x + 20},{y + 28} q12,4 22,-2", None, "#f0b8a8", 1.6) + E(x + w - 14, y + 16, 5, 3.5, "#f3dfc4", "#c9b48a", 1))


def a_farsh(x, y, w, h):
    s = P(f"M{x + 2},{y + 16} Q{x + 4},{y + h} {x + w / 2},{y + h} Q{x + w - 4},{y + h} {x + w - 2},{y + 16} Z", WEISS, KOB, 1.3)
    s += P(f"M{x + 6},{y + 16} Q{x + 8},{y + 2} {x + w / 2},{y + 4} Q{x + w - 8},{y + 2} {x + w - 6},{y + 16} Z", "#d98a84", "#a85a54", 1)
    s += "".join(P(f"M{x + 10 + i * 8},{y + 8 + (i % 2) * 3} q3,3 6,0", None, "#f0b4aa", 1.2) for i in range(5))
    return s


def a_solyony(x, y, w, h):
    s = R(x + 2, y + 6, w - 4, h - 6, "#dff0ee", 5, "#8fb4b0", 1.2, 0.95) + R(x, y, w, 8, "#8aa0a8", 2)
    for i, (dx, dy, r) in enumerate([(8, 14, -10), (18, 12, 6), (10, 28, 4), (22, 26, -8)]):
        s += f'<g transform="rotate({r} {x + dx} {y + dy})">' + R(x + dx - 3, y + dy - 12, 10, 26, "#5d8f3a", 5, "#3f6a24", 0.8) + "</g>"
    return s + P(f"M{x + 5},{y + 10} v{h - 16}", None, "#ffffff", 1.5, op=0.6)


def a_chasy(x, y, w, h):
    import math
    cx, cy, r = x + w / 2, y + h / 2, w / 2
    s = E(cx, cy, r, r, ROT, "#8f2a20", 2) + E(cx, cy, r - 5, r - 5, "#fbf4e2", "#d8c9a4", 1)
    for i in range(12):
        a = math.pi * i / 6
        s += P(f"M{cx + (r - 8) * math.sin(a):.1f},{cy - (r - 8) * math.cos(a):.1f} L{cx + (r - 12) * math.sin(a):.1f},{cy - (r - 12) * math.cos(a):.1f}", None, "#4a3a2a", 1.6)
    s += P(f"M{cx},{cy} L{cx + 8},{cy - 9}", None, "#2a2a2a", 2.4) + P(f"M{cx},{cy} L{cx - 3},{cy - 17}", None, "#2a2a2a", 1.6) + E(cx, cy, 2.2, 2.2, ROT)
    return s + kranz(cx, cy, r - 2.5, r - 2.5, 16, "#e8b48a")


def a_durshlag(x, y, w, h):
    s = P(f"M{x + 6},{y + 8} Q{x + w / 2},{y + h * 1.6} {x + w - 6},{y + 8} Z", STAHL, STAHL_D, 1.4) + E(x + w / 2, y + 8, w / 2 - 6, 5, "#aab4ba", STAHL_D, 1.2)
    s += R(x, y + 5, 8, 5, STAHL_D, 2) + R(x + w - 8, y + 5, 8, 5, STAHL_D, 2)
    s += "".join(E(x + 14 + i * 7, y + 17 + (i % 2) * 5, 1.3, 1.3, "#5d666c") for i in range(5))
    return s + R(x + w / 2 - 8, y + h - 3, 16, 3, STAHL_D, 1)


def a_khleb(x, y, w, h):
    return (P(f"M{x + 2},{y + h - 2} Q{x},{y + 6} {x + w / 2},{y + 3} Q{x + w},{y + 6} {x + w - 2},{y + h - 2} Z", "#c98842", "#8f5a22", 1.3)
            + "".join(P(f"M{x + 14 + i * 14},{y + 8} l6,12", None, "#f0c98a", 2.4) for i in range(3)) + P(f"M{x + 6},{y + h - 6} h{w - 12}", None, "#a86a2a", 1.5))


def a_vesy(x, y, w, h):
    cx = x + w / 2
    return (R(x + 1, y + h - 8, w - 2, 8, ROT, 3) + R(cx - 6, y + 14, 12, h - 20, "#d8453a", 2) + E(cx, y + 12, 15, 3.5, STAHL, STAHL_D, 1.2)
            + E(cx, y + h - 20, 8, 8, WEISS, "#555", 1) + P(f"M{cx},{y + h - 20} l4,-4", None, "#222", 1.4))


def a_rakovina(x, y, w, h):
    return (P(f"M{x},{y} H{x + w} L{x + w - 10},{y + h} H{x + 10} Z", STAHL, STAHL_D, 1.4) + P(f"M{x + 8},{y + 3} H{x + w - 8} L{x + w - 14},{y + h - 3} H{x + 14} Z", "#9aa4ab", None)
            + E(x + w / 2, y + h - 5, 5, 2, "#555") + P(f"M{x + 12},{y + 5} h{w * .3}", None, "#ffffff", 1.4, op=0.7))


def a_gubka(x, y, w, h):
    return R(x, y, w, h, "#f2d233", 3, "#c9aa18") + R(x, y + h - 5, w, 5, "#3d9a56", 2) + "".join(E(x + 5 + i * 5, y + 4, 1, 1, "#c9aa18") for i in range(3))


def a_chainik(x, y, w, h):
    s = P(f"M{x + 6},{y + h} Q{x + 2},{y + 20} {x + w * .45},{y + 14} Q{x + w - 8},{y + 20} {x + w - 14},{y + h} Z", KOB, "#1d4274", 1.4)
    s += R(x + w * .32, y + 8, w * .26, 8, "#1d4274", 3) + E(x + w * .45, y + 6, 4, 4, ROT)
    s += P(f"M{x + w - 16},{y + 36} Q{x + w},{y + 30} {x + w - 2},{y + 22}", None, "#1d4274", 4)
    s += P(f"M{x + 8},{y + 36} Q{x - 4},{y + 36} {x + 2},{y + 14}", None, "#1d4274", 3.5) + P(f"M{x + 4},{y + 12} Q{x + w * .45},{y - 8} {x + w - 22},{y + 12}", None, "#1d4274", 3)
    s += kranz(x + w * .42, y + 32, 10, 7, 8, WEISS)
    return s


def a_kastryulya(x, y, w, h):
    s = P(f"M{x + 4},{y + 10} V{y + h - 3} Q{x + 4},{y + h} {x + 8},{y + h} H{x + w - 8} Q{x + w - 4},{y + h} {x + w - 4},{y + h - 3} V{y + 10} Z", ROT, "#8f2a20", 1.4)
    s += E(x + w / 2, y + 10, w / 2 - 4, 6, "#e8a090", "#8f2a20", 1.4) + E(x + w / 2, y + 11, w / 2 - 9, 3.4, "#b8281c")
    s += R(x - 2, y + 14, 8, 4, "#8f2a20", 2) + R(x + w - 6, y + 14, 8, 4, "#8f2a20", 2)
    s += "".join(E(x + 12 + i * 9, y + 26 + (i % 2) * 6, 1.8, 1.8, "#f6d8d0") for i in range(4))
    s += P(f"M{x + 16},{y + 2} q-4,-5 0,-9 q4,-4 0,-8 M{x + 30},{y + 2} q-4,-5 0,-9 q4,-4 0,-8", None, "#fff", 2, op=0.75)
    return s


def a_skovoroda(x, y, w, h):
    return (E(x + 20, y + h - 9, 20, 8.5, "#2a2a2e", "#111", 1.2) + E(x + 20, y + h - 11, 16, 5.5, "#44444a") + R(x + 38, y + h - 14, w - 38, 5, "#6b4a2a", 2)
            + P(f"M{x + 6},{y + h - 6} q14,6 28,0", None, "#111", 1))


def a_kryshka(x, y, w, h):
    cx = x + w / 2
    return (P(f"M{cx},{y} v8", None, "#555", 1.6) + P(f"M{x + 2},{y + h - 2} Q{x + 2},{y + 14} {cx},{y + 12} Q{x + w - 2},{y + 14} {x + w - 2},{y + h - 2} Z", STAHL, STAHL_D, 1.4)
            + E(cx, y + 11, 4, 3.5, "#222") + P(f"M{x + 7},{y + h - 8} Q{cx},{y + 18} {x + w - 7},{y + h - 8}", None, "#ffffff", 1.4, op=0.7))


def a_polovnik(x, y, w, h):
    cx = x + w / 2
    return (R(cx - 1.5, y, 3, h - 22, STAHL_D, 1) + E(cx, y + 3, 4, 3, "none", STAHL_D, 1.4) + P(f"M{cx - 9},{y + h - 20} Q{cx - 9},{y + h} {cx},{y + h} Q{cx + 9},{y + h} {cx + 9},{y + h - 20} Z", STAHL, STAHL_D, 1.4)
            + E(cx, y + h - 20, 9, 2.6, "#aab4ba", STAHL_D, 1))


def a_lopatka(x, y, w, h):
    cx = x + w / 2
    return R(cx - 2, y, 4, h - 24, "#7a4a22", 2) + R(cx - 9, y + h - 26, 18, 26, STAHL, 3, STAHL_D, 1.3) + "".join(R(cx - 5 + i * 5, y + h - 18, 2.2, 12, STAHL_D, 1) for i in range(3))


def a_venchik(x, y, w, h):
    cx = x + w / 2
    return (R(cx - 3, y, 6, 24, "#8f5a22", 3) + "".join(P(f"M{cx},{y + 24} Q{cx + k * 12},{y + 42} {cx},{y + h - 2}", None, STAHL_D, 1.5) for k in (-1, -0.5, 0.5, 1))
            + P(f"M{cx},{y + 24} V{y + h - 2}", None, STAHL_D, 1.5) + E(cx, y + 26, 5, 2.4, STAHL_D))


def a_skalka(x, y, w, h):
    return (R(x + 10, y + 2, w - 20, h - 4, "#d8a868", h / 2, "#8f6339", 1.2) + R(x, y + 4, 12, h - 8, "#a87038", 3) + R(x + w - 12, y + 4, 12, h - 8, "#a87038", 3)
            + P(f"M{x + 16},{y + 5} h{w - 32}", None, "#f2d9aa", 1.5))


def a_nozh(x, y, w, h):
    return (P(f"M{x},{y + h - 3} L{x + 2},{y + 3} Q{x + w * .55},{y + 2} {x + w * .62},{y + h - 3} Z", STAHL, STAHL_D, 1.2) + R(x + w * .6, y + 3, w * .4, h - 5, "#6b4423", 3, "#4a2d14", 1)
            + E(x + w * .7, y + h / 2, 1.4, 1.4, "#c9a860") + E(x + w * .88, y + h / 2, 1.4, 1.4, "#c9a860"))


def a_doska(x, y, w, h):
    return (R(x, y + 2, w, h - 2, "#d9ab74", 4, "#8f6339", 1.3) + R(x, y, w, 6, "#ecc796", 3) + E(x + w - 9, y + h / 2 + 2, 3.5, 2.4, "#6b4423")
            + P(f"M{x + 10},{y + h - 6} h{w * .5}", None, "#c4915a", 1.2) + E(x + w * .38, y + 9, 10, 4, "#6dae45", op=0.9) + E(x + w * .62, y + 9, 7, 4, "#c9302c", op=0.9))


def a_tyorka(x, y, w, h):
    s = PG(f"{x + 3},{y + h} {x + w * .3},{y + 3} {x + w * .7},{y + 3} {x + w - 3},{y + h}", STAHL, STAHL_D, 1.4) + R(x + w * .3, y, w * .4, 5, "#7a4a22", 2)
    s += "".join(E(x + w * .36 + (i % 3) * 6, y + 14 + (i // 3) * 8, 1.4, 1.4, "#5d666c") for i in range(9))
    return s


def a_miska(x, y, w, h):
    return (P(f"M{x + 1},{y + 8} Q{x + 3},{y + h} {x + w / 2},{y + h} Q{x + w - 3},{y + h} {x + w - 1},{y + 8} Z", WEISS, KOB, 1.6)
            + E(x + w / 2, y + 8, w / 2 - 1, 5, "#f3efe2", KOB, 1.6) + P(f"M{x + 6},{y + 4} Q{x + w * .3},{y - 4} {x + w * .5},{y + 3} Q{x + w * .7},{y - 5} {x + w - 6},{y + 4}", "#8dc063", "#4a8a2a", 1.2)
            + P(f"M{x + 6},{y + 16} q{w / 8},-5 {w / 4},0 t{w / 4},0 t{w / 4},0", None, KOB, 1.6) + P(f"M{x + 10},{y + 22} q{w / 10},-4 {w / 5},0 t{w / 5},0 t{w / 5},0", None, KOB, 1.2))


def a_taymer(x, y, w, h):
    return (E(x + w / 2, y + h / 2 + 2, w / 2 - 1, h / 2 - 2, "#d8453a", "#8f2a20", 1.3) + E(x + w / 2, y + h / 2 + 2, w / 2 - 7, h / 2 - 8, "#fbf4e2", "#8f2a20", 1) + P(f"M{x + w / 2},{y + h / 2 + 2} v-6 M{x + w / 2},{y + h / 2 + 2} l5,3", None, "#222", 1.4)
            + R(x + w / 2 - 3, y, 6, 5, "#8f2a20", 2))


def a_mikrovolnovka(x, y, w, h):
    return (R(x, y, w, h, "#e6e8ea", 4, "#9aa2a8", 1.3) + R(x + 5, y + 6, w * .64, h - 12, "#2b3a46", 3, "#6a7780", 1.2) + R(x + 8, y + 9, w * .64 - 6, 8, "#4a6070", 2, None, 0.6)
            + R(x + w * .74, y + 8, w * .2, 10, "#2a2a2e", 2) + E(x + w * .84, y + 30, 5, 5, "#b8bec2", "#777", 1) + R(x + w * .74, y + 40, w * .2, 4, "#b8bec2", 1) + R(x + w * .72, y + 8, 2, h - 14, "#b8bec2", 1))


def a_dukhovka(x, y, w, h):
    return (R(x, y, w, h, "#e6e8ea", 4, "#9aa2a8", 1.3) + R(x + 3, y + 3, w - 6, 14, "#d0d4d8", 2) + "".join(E(x + 12 + i * 14, y + 10, 4, 4, "#444", "#222", 1) for i in range(4))
            + R(x + 8, y + 26, w - 16, 7, "#7d8890", 3) + R(x + 8, y + 40, w - 16, h - 52, "#2b3a46", 4, "#6a7780", 1.3) + P(f"M{x + 14},{y + 48} l16,-4 v14", "none", "#ffffff", 1.2, op=0.5)
            + R(x + w * .3, y + h - 8, w * .4, 3, "#aab4ba", 1) + E(x + w / 2, y + 74, 14, 10, "#c9843a", op=0.65) + P(f"M{x + w / 2 - 12},{y + 74} q12,-12 24,0", None, "#ffd9a0", 1.4, op=0.6))


def a_lozhka(x, y, w, h):
    cx = x + w / 2
    return E(cx, y + 7, 5.5, 7, STAHL, STAHL_D, 1.2) + P(f"M{cx},{y + 13} V{y + h}", None, STAHL_D, 3.2) + P(f"M{cx},{y + 13} V{y + h}", None, STAHL, 1.6)


def a_vilka(x, y, w, h):
    cx = x + w / 2
    return (P(f"M{cx},{y + 11} V{y + h}", None, STAHL_D, 3.2) + P(f"M{cx},{y + 11} V{y + h}", None, STAHL, 1.6) + R(cx - 5, y + 8, 10, 4, STAHL_D, 2)
            + "".join(R(cx - 5 + i * 3.4, y, 1.8, 11, STAHL_D, 1) for i in range(4)))


def a_tarelka(x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    return E(cx, cy + 1, w / 2, h / 2, WEISS, KOB, 1.5) + E(cx, cy + 1, w / 2 - 8, h / 2 - 4, "none", KOB, 1) + kranz(cx, cy + 1, w / 2 - 4, h / 2 - 2, 14, KOB_L)


def a_salfetka(x, y, w, h):
    return (PG(f"{x + 2},{y + h} {x},{y + 6} {x + w - 2},{y + 2} {x + w},{y + h - 4}", "#e8f0fa", "#7aa3d6", 1.1) + P(f"M{x + 3},{y + 12} L{x + w - 2},{y + 9}", None, ROT, 1.6)
            + P(f"M{x + 3},{y + 18} L{x + w - 1},{y + 15}", None, ROT, 1.2))


def a_stakan(x, y, w, h):
    return (R(x + 2, y + 8, w - 4, h - 8, "#d7a65a", 3, STAHL_D, 1.3, 0.92) + P(f"M{x},{y + 8} H{x + w} L{x + w - 3},{y + h} H{x + 3} Z", "none", STAHL_D, 1.8)
            + R(x + 3, y + 3, w - 6, 8, "#f3d9a0", 2, None, 0.8) + P(f"M{x + w - 1},{y + 14} q8,2 3,10", None, STAHL_D, 2) + R(x + 5, y + 12, 2.4, h - 18, "#ffffff", 1, None, 0.55))


def a_chashka(x, y, w, h):
    return (P(f"M{x + 2},{y + 9} Q{x + 3},{y + h} {x + w * .42},{y + h} Q{x + w * .8},{y + h} {x + w * .8},{y + 9} Z", WEISS, KOB, 1.5) + E(x + w * .41, y + 9, w * .39, 3.2, "#9a5a28", KOB, 1.3)
            + P(f"M{x + w * .8},{y + 12} q{w * .22},0 {w * .08},{h * .3} q-{w * .08},4 -{w * .15},3", None, KOB, 2.2)
            + kranz(x + w * .41, y + h * .62, w * .26, 2.5, 6, KOB_L) + P(f"M{x + w * .25},{y + 3} q-3,-4 0,-7 M{x + w * .5},{y + 3} q-3,-4 0,-7", None, "#cfd5d9", 1.6))


def a_samovar(x, y, w, h):
    cx = x + w / 2
    g, gd, gl = "#d4a03a", "#8f6a1a", "#f2d27a"
    return (R(cx - 7, y, 14, 10, gd, 2) + R(cx - 3, y - 1, 6, 12, "#222", 2) + P(f"M{cx - 20},{y + 12} H{cx + 20} Q{cx + 22},{y + 20} {cx + 20},{y + 26} H{cx - 20} Q{cx - 22},{y + 20} {cx - 20},{y + 12} Z", g, gd, 1.3)
            + P(f"M{cx - 20},{y + 26} Q{cx - 27},{y + 46} {cx - 14},{y + h - 16} H{cx + 14} Q{cx + 27},{y + 46} {cx + 20},{y + 26} Z", g, gd, 1.4)
            + P(f"M{cx - 14},{y + 32} Q{cx - 20},{y + 46} {cx - 10},{y + h - 20}", None, gl, 3, op=0.8) + R(cx - 17, y + h - 16, 34, 8, gd, 2) + R(cx - 22, y + h - 9, 44, 8, "#6b4a16", 3)
            + R(x + 1, y + 34, 9, 5, gd, 2) + R(x + w - 10, y + 34, 9, 5, gd, 2) + P(f"M{x + w - 12},{y + 46} h10 v-4", None, gd, 3.2) + E(x + w - 3, y + 41, 2.6, 2.6, ROT)
            + P(f"M{cx - 10},{y + 10} q-4,-6 0,-12 M{cx + 6},{y + 10} q-4,-6 0,-12", None, "#fff", 2, op=0.6))


def a_kapusta(x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    return (E(cx, cy, w / 2, h / 2, "#8cc25a", "#4f7d2a", 1.4) + P(f"M{cx - 20},{cy + 10} Q{cx - 8},{cy - 10} {cx + 4},{cy - 22} M{cx + 22},{cy + 8} Q{cx + 8},{cy - 4} {cx + 2},{cy - 22} M{cx - 4},{cy + 24} Q{cx - 2},{cy + 4} {cx - 6},{cy - 12}", None, "#5d9a38", 1.8)
            + P(f"M{cx - 14},{cy + 4} Q{cx},{cy - 6} {cx + 14},{cy + 4}", None, "#e4f2c8", 2, op=0.8))


def a_svyokla(x, y, w, h):
    cx = x + w / 2
    return (P(f"M{cx},{y + 18} Q{cx - 8},{y + 6} {cx - 10},{y} M{cx},{y + 18} Q{cx},{y + 4} {cx + 2},{y - 1} M{cx},{y + 18} Q{cx + 8},{y + 6} {cx + 12},{y + 1}", None, "#8f1f3a", 2.6)
            + P(f"M{cx - 10},{y + 4} q-4,-5 2,-7 M{cx + 12},{y + 3} q5,-5 -1,-7", None, "#4f8f2a", 2.4) + E(cx, y + 28, w / 2 - 2, h / 2 - 8, "#7a1f4a", "#4f0f2e", 1.4)
            + P(f"M{cx - 14},{y + 24} Q{cx},{y + 14} {cx + 14},{y + 24}", None, "#b8467a", 2, op=0.7) + P(f"M{cx - 2},{y + h - 8} q2,6 -1,8", None, "#7a1f4a", 2.4))


def a_morkov(x, y, w, h):
    cx = x + w / 2
    return (P(f"M{cx - 9},{y + 2} q-2,-4 2,-6 M{cx},{y + 6} q0,-8 2,-10 M{cx + 9},{y + 2} q3,-4 -1,-7", None, "#4f8f2a", 2.4)
            + P(f"M{cx - 10},{y + 8} H{cx + 10} Q{cx + 9},{y + h * .6} {cx},{y + h} Q{cx - 9},{y + h * .6} {cx - 10},{y + 8} Z", "#f08a24", "#b25c0c", 1.3)
            + "".join(P(f"M{cx - 6},{y + 16 + i * 10} h{8 - i}", None, "#c76a14", 1.2) for i in range(4)))


def a_pomidor(x, y, w, h):
    cx, cy = x + w / 2, y + h / 2 + 2
    return (E(cx, cy, w / 2, h / 2 - 2, "#d8362a", "#8f1f16", 1.3) + P(f"M{cx - 8},{cy - 13} l8,5 l8,-5 l-3,8 l-5,2 l-5,-2 Z", "#4f8f2a", "#2f5f14", 1) + E(cx - 6, cy - 4, 4, 2.4, "#ffffff", None, 1, 0.45))


def a_kartofel(x, y, w, h):
    s = ""
    for ox, oy, rx, ry in [(0.3, 0.55, 0.28, 0.4), (0.62, 0.45, 0.32, 0.42), (0.5, 0.78, 0.3, 0.2)]:
        s += E(x + w * ox, y + h * oy, w * rx, h * ry, "#c9a15a", "#8f6a2a", 1.3)
    return s + "".join(E(x + w * a, y + h * b, 1.4, 1.4, "#6b4a1a") for a, b in [(0.26, 0.5), (0.34, 0.62), (0.6, 0.36), (0.7, 0.52), (0.46, 0.84)])


def a_luk(x, y, w, h):
    s = ""
    for ox, k in ((0.3, 1), (0.68, 0.9)):
        cx = x + w * ox
        s += P(f"M{cx},{y + 2} q-2,5 -1,9", None, "#8f6a2a", 2.4) + E(cx, y + h * .62, w * .24 * k, h * .38 * k, "#e4a838", "#a86f14", 1.3) + P(f"M{cx - 5},{y + h * .5} q2,10 5,14", None, "#f6cf78", 1.3)
    return s


def a_chesnok(x, y, w, h):
    cx = x + w / 2
    return (P(f"M{cx - 2},{y + 2} Q{cx},{y + 8} {cx + 2},{y + 2}", None, "#cfc9b0", 2.4) + P(f"M{cx - 13},{y + h - 6} Q{cx - 16},{y + 14} {cx},{y + 8} Q{cx + 16},{y + 14} {cx + 13},{y + h - 6} Q{cx},{y + h + 1} {cx - 13},{y + h - 6} Z", "#f4efe2", "#b9b194", 1.3)
            + P(f"M{cx - 5},{y + 12} Q{cx - 8},{y + h * .6} {cx - 4},{y + h - 3} M{cx + 5},{y + 12} Q{cx + 8},{y + h * .6} {cx + 4},{y + h - 3}", None, "#b9b194", 1.2))


def a_ogurets(x, y, w, h):
    s = ""
    for ox, oy, r in ((2, 0.1, -6), (14, 0.42, 5)):
        s += f'<g transform="rotate({r} {x + w / 2} {y + h / 2})">' + R(x + ox, y + h * oy, w - 18, h * .5, "#5d9a38", h * .25, "#3a6a1c", 1.3) + "".join(E(x + ox + 8 + i * 9, y + h * oy + h * .25, 1, 1, "#9ad06a") for i in range(4)) + "</g>"
    return s


def a_yabloko(x, y, w, h):
    cx, cy = x + w / 2, y + h / 2 + 2
    return (P(f"M{cx},{cy - 12} q2,-7 6,-9", None, "#6b4a1a", 2.2) + P(f"M{cx + 1},{cy - 14} q8,-6 12,0 q-6,5 -12,0", "#5d9a38", "#3a6a1c", 1) + P(f"M{cx},{cy - 11} Q{cx - 18},{cy - 14} {cx - 15},{cy + 4} Q{cx - 10},{cy + 16} {cx},{cy + 13} Q{cx + 10},{cy + 16} {cx + 15},{cy + 4} Q{cx + 18},{cy - 14} {cx},{cy - 11} Z", "#d8362a", "#8f1f16", 1.3)
            + P(f"M{cx - 9},{cy - 4} q-2,6 2,10", None, "#f08a7a", 2, op=0.8))


def a_limon(x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    return E(cx, cy, w / 2, h / 2 - 2, "#f6d433", "#b8981a", 1.3) + P(f"M{x},{cy} l-1,-1 M{x + w},{cy} l2,-2", None, "#b8981a", 2.2) + P(f"M{cx - 6},{cy - 5} q5,-3 9,0", None, "#fff3a8", 1.8, op=0.9)


def a_yagody(x, y, w, h):
    s = P(f"M{x + 2},{y + 16} Q{x + 4},{y + h} {x + w / 2},{y + h} Q{x + w - 4},{y + h} {x + w - 2},{y + 16} Z", WEISS, KOB, 1.4)
    for i, (dx, dy) in enumerate([(10, 8), (20, 4), (30, 8), (16, 12), (26, 13), (36, 12), (8, 14), (42, 15)]):
        s += E(x + dx, y + dy + 3, 4.6, 4.6, "#c01e3c" if i % 3 else "#7a1f6a", "#6b0f26", 0.8)
    return s + P(f"M{x + 8},{y + 22} h{w - 16}", None, KOB, 1.2)


def a_griby(x, y, w, h):
    s = P(f"M{x + 2},{y + 26} H{x + w - 2} L{x + w - 8},{y + h} H{x + 8} Z", "#c9a15a", "#8f6a2a", 1.4)
    s += "".join(P(f"M{x + 6 + i * 10},{y + 28} l-3,{h - 30} M{x + 10 + i * 10},{y + 28} l4,{h - 30}", None, "#a07a38", 1) for i in range(6))
    for cx, cy, r in ((20, 22, 12), (42, 16, 13), (60, 24, 10)):
        s += R(x + cx - 3.5, y + cy, 7, 12, "#f4ead2", 2, "#c9b88a", 0.8) + P(f"M{x + cx - r},{y + cy + 2} Q{x + cx},{y + cy - r - 4} {x + cx + r},{y + cy + 2} Z", "#a8662a", "#6b3a14", 1.2) + E(x + cx - 3, y + cy - 4, 2, 1.4, "#d8a870")
    return s


def a_ukrop(x, y, w, h):
    s = ""
    for i in range(7):
        a = -36 + i * 12
        s += f'<g transform="rotate({a} {x + w / 2} {y + h})">' + P(f"M{x + w / 2},{y + h} V{y + 6}", None, "#5d9a38", 1.6) + "".join(P(f"M{x + w / 2},{y + 6 + j * 7} l-5,-5 M{x + w / 2},{y + 6 + j * 7} l5,-5", None, "#7cb84a", 1.3) for j in range(4)) + "</g>"
    return s + R(x + w / 2 - 6, y + h - 12, 12, 5, ROT, 1)


def a_goroshek(x, y, w, h):
    s = R(x + 2, y + 8, w - 4, h - 8, "#dff0ee", 5, "#8fb4b0", 1.2, 0.95) + R(x, y, w, 10, ROT, 3)
    for i, (dx, dy) in enumerate([(9, 18), (19, 16), (27, 20), (13, 27), (23, 28), (9, 36), (20, 38), (28, 35), (15, 32)]):
        s += E(x + dx, y + dy, 4.2, 4.2, "#6dae45", "#3f7a24", 0.8)
    return s + R(x + 5, y + 14, 2.2, h - 22, "#ffffff", 1, None, 0.5)


def a_muka(x, y, w, h):
    return (PG(f"{x + 3},{y + 6} {x + w - 3},{y + 6} {x + w},{y + h} {x},{y + h}", "#f5f0e4", "#b8ad90", 1.3) + PG(f"{x + 3},{y} {x + w - 3},{y} {x + w - 3},{y + 8} {x + 3},{y + 8}", "#e6dfcc", "#b8ad90", 1)
            + R(x + 6, y + 18, w - 12, 20, "#fff", 2, "#d9cfb2", 0.8) + P(f"M{x + w / 2},{y + 22} v14 M{x + w / 2},{y + 26} l-5,-4 M{x + w / 2},{y + 30} l-5,-4 M{x + w / 2},{y + 26} l5,-4 M{x + w / 2},{y + 30} l5,-4", None, "#c9972a", 1.4))


def a_grechka(x, y, w, h):
    return (PG(f"{x + 3},{y + 6} {x + w - 3},{y + 6} {x + w},{y + h} {x},{y + h}", "#d8bd8a", "#9a7a3a", 1.3) + PG(f"{x + 3},{y} {x + w - 3},{y} {x + w - 3},{y + 8} {x + 3},{y + 8}", "#c9a96a", "#9a7a3a", 1)
            + R(x + 6, y + 18, w - 12, 18, "#f6ead0", 2) + "".join(E(x + 12 + i * 6, y + 27, 1.8, 2.6, "#7a5a22") for i in range(4)) + "".join(E(x + 10 + i * 5, y + h - 8, 1.6, 2.4, "#7a5a22") for i in range(5)))


def a_sakhar(x, y, w, h):
    return (R(x + 2, y + 6, w - 4, h - 6, "#f4f8fc", 5, "#9fb3c6", 1.2) + R(x, y, w, 9, KOB, 3) + R(x + 6, y + 14, w - 12, 18, "#fff", 2, "#c8d4e0", 0.8) + "".join(P(f"M{x + 10 + i * 8},{y + 20} l3,3 l-3,3 l-3,-3 Z", "#7aa3d6") for i in range(3))
            + P(f"M{x + 6},{y + h - 6} h{w - 12}", None, "#dfe8f0", 3))


def a_sol(x, y, w, h):
    return (P(f"M{x + 3},{y + 10} H{x + w - 3} L{x + w - 1},{y + h - 2} Q{x + w / 2},{y + h + 2} {x + 1},{y + h - 2} Z", WEISS, KOB, 1.4) + P(f"M{x + 2},{y + 10} Q{x + w / 2},{y - 4} {x + w - 2},{y + 10} Z", STAHL, STAHL_D, 1.3)
            + "".join(E(x + 7 + i * 6, y + 6, 1, 1, "#555") for i in range(3)) + kranz(x + w / 2, y + 22, w * .28, 4, 6, KOB_L))


def a_perets(x, y, w, h):
    cx = x + w / 2
    return (E(cx, y + 3, 4.5, 3, "#3a2a1c") + R(cx - 2, y + 4, 4, 5, "#222", 1) + P(f"M{cx - 6},{y + 10} Q{cx - 9},{y + 24} {cx - 10},{y + h} H{cx + 10} Q{cx + 9},{y + 24} {cx + 6},{y + 10} Z", "#4a2d14", "#2a1608", 1.3)
            + P(f"M{cx - 5},{y + 18} Q{cx - 6},{y + 26} {cx - 6},{y + h - 4}", None, "#8f5a2a", 1.6) + R(cx - 11, y + h - 3, 22, 3, "#2a1608", 1))


def a_tomat_pasta(x, y, w, h):
    cx = x + w / 2
    return (R(cx - 5, y, 10, 8, "#fff", 2, "#aaa", 1) + P(f"M{cx - 11},{y + 8} H{cx + 11} L{cx + 13},{y + h - 6} H{cx - 13} Z", ROT, "#8f2a20", 1.3) + PG(f"{cx - 13},{y + h - 6} {cx + 13},{y + h - 6} {cx + 14},{y + h} {cx - 14},{y + h}", "#e8e8e8", "#aaa", 1)
            + E(cx, y + 24, 6, 7, "#f6d8c0", "#8f2a20", 1) + P(f"M{cx - 3},{y + 22} q3,-3 6,0", None, "#3d8a30", 1.6))


def a_rast_maslo(x, y, w, h):
    cx = x + w / 2
    return (R(cx - 3.5, y, 7, 6, "#3d8a30", 2) + P(f"M{cx - 3},{y + 6} Q{cx - 3},{y + 14} {x + 1},{y + 22} V{y + h - 3} Q{x + 1},{y + h} {x + 4},{y + h} H{x + w - 4} Q{x + w - 1},{y + h} {x + w - 1},{y + h - 3} V{y + 22} Q{cx + 3},{y + 14} {cx + 3},{y + 6} Z", "#e8c52a", "#a8891a", 1.3)
            + R(x + 3, y + 28, w - 6, 16, "#fff8d8", 2) + P(f"M{x + 6},{y + 36} h{w - 12}", None, "#3d8a30", 2) + R(x + 4, y + 24, 2.4, h - 30, "#fffbe0", 1, None, 0.6))


def a_drozhzhi(x, y, w, h):
    return (PG(f"{x + 2},{y + 4} {x + w - 2},{y + 4} {x + w - 4},{y + h - 2} {x + 4},{y + h - 2}", "#f2e6c4", "#b8a870", 1.3) + P(f"M{x + 3},{y + 4} l2,-3 l2,3 l2,-3 l2,3 l2,-3 l2,3 l2,-3 l2,3 l2,-3 l2,3 l2,-3", None, "#b8a870", 1) + R(x + 6, y + 10, w - 12, 10, "#fff", 2) + P(f"M{x + 8},{y + 15} q3,-4 6,0 t6,0", None, ROT, 1.5))


def a_lavr(x, y, w, h):
    return (P(f"M{x + 2},{y + 8} H{x + w - 2} V{y + h - 2} H{x + 2} Z", "#e8c97a", "#9a7a22", 1.3) + R(x, y + 2, w, 7, "#6b4a16", 2) + P(f"M{x + 6},{y + 24} Q{x + w / 2},{y + 8} {x + w - 6},{y + 24} Q{x + w / 2},{y + 30} {x + 6},{y + 24} Z", "#4f8f2a", "#2f5f14", 1.1)
            + P(f"M{x + 7},{y + 23} L{x + w - 8},{y + 23}", None, "#cfe6a0", 1))


def a_myod(x, y, w, h):
    return (R(x + 2, y + 8, w - 4, h - 8, "#e8a830", 6, "#a8700c", 1.3) + P(f"M{x},{y + 6} H{x + w} L{x + w - 3},{y + 12} H{x + 3} Z", "#f6efd8", "#c9bf9a", 1) + P(f"M{x + 2},{y + 8} h{w - 4}", None, "#a8381c", 2)
            + R(x + 5, y + 18, w - 10, 14, "#fff5d8", 2) + P(f"M{x + w / 2 - 3},{y + 25} q3,-5 6,0 q-3,5 -6,0", "#e8a830", "#a8700c", 1) + R(x + 5, y + 14, 2.4, h - 22, "#fff0b0", 1, None, 0.6))


def a_varenye(x, y, w, h):
    return (R(x + 2, y + 10, w - 4, h - 10, "#8a1a2e", 5, "#5a0f1e", 1.3) + P(f"M{x - 1},{y + 5} H{x + w + 1} L{x + w - 2},{y + 14} H{x + 2} Z", "#f4f0e4", "#c9bf9a", 1)
            + "".join(R(x + 1 + i * 6, y + 5, 3, 9, ROT, 0, None, 0.7) for i in range(4)) + R(x + 5, y + 22, w - 10, 12, "#f6eedc", 2) + E(x + w / 2, y + 28, 3.5, 3.5, "#c01e3c") + R(x + 5, y + 16, 2.2, h - 24, "#d06a7a", 1, None, 0.6))


def a_stol(x, y, w, h):
    # Tisch mit Tischdecke (Platte im Schrägbild)
    s = PG(f"{x + 12},{y + 8} {x + w - 6},{y + 8} {x + w},{y + 30} {x},{y + 30}", "#fbf7ec", HOLZ_D, 1.5) + PG(f"{x},{y + 30} {x + w},{y + 30} {x + w - 6},{y + h - 10} {x + 10},{y + h - 10}", "#f3ecd8", HOLZ_D, 1.4)
    s += "".join(P(f"M{x + 12 + i * 22},{y + 36} v{h - 56}", None, KOB, 1.4, op=0.5) for i in range(int(w / 22)))
    s += R(x + 14, y + h - 24, w - 28, 4, KOB, 1, None, 0.8) + "".join(PG(f"{x + 14 + i * 14},{y + h - 20} {x + 21 + i * 14},{y + h - 6} {x + 28 + i * 14},{y + h - 20}", KOB, None) for i in range(int((w - 28) / 14)))
    s += P(f"M{x + 14},{y + 12} H{x + w - 10}", None, KOB_L, 1.4)
    return s


# (id, Kasten x, y, w, h, Bildfunktion)
DINGE = [
    # Kühlschrank (innen)
    ("moloko", 40, 142, 30, 54, a_moloko), ("smetana", 78, 160, 34, 36, a_smetana), ("kvas", 118, 140, 26, 56, a_kvas), ("mayonez", 152, 158, 28, 38, a_mayonez),
    ("tvorog", 40, 226, 46, 40, a_tvorog), ("maslo", 98, 242, 42, 24, a_maslo), ("yaytso", 148, 232, 38, 34, a_yaytso),
    ("kolbasa", 40, 300, 72, 36, a_kolbasa), ("myaso", 120, 292, 56, 44, a_myaso), ("farsh", 40, 356, 56, 36, a_farsh), ("solyony_ogurets", 108, 344, 36, 48, a_solyony),
    ("chasy", 56, 38, 64, 64, a_chasy),
    # Arbeitsplatte links
    ("khleb", 212, 266, 64, 30, a_khleb), ("rakovina", 286, 284, 108, 20, a_rakovina), ("gubka", 396, 288, 22, 14, a_gubka), ("vesy", 414, 252, 36, 44, a_vesy),
    # Herd und Ofen
    ("chainik", 528, 236, 56, 54, a_chainik), ("kastryulya", 590, 244, 56, 46, a_kastryulya), ("skovoroda", 648, 268, 54, 24, a_skovoroda),
    ("taymer", 716, 90, 34, 28, a_taymer), ("mikrovolnovka", 712, 118, 66, 50, a_mikrovolnovka), ("dukhovka", 712, 176, 66, 110, a_dukhovka),
    # Regale rechts
    ("muka", 796, 108, 44, 52, a_muka), ("grechka", 844, 112, 40, 48, a_grechka), ("sakhar", 888, 120, 36, 40, a_sakhar), ("sol", 928, 126, 26, 34, a_sol), ("perets", 958, 128, 26, 32, a_perets),
    ("tomat_pasta", 796, 206, 30, 46, a_tomat_pasta), ("rast_maslo", 832, 196, 22, 56, a_rast_maslo), ("drozhzhi", 860, 224, 28, 28, a_drozhzhi), ("lavr", 894, 220, 30, 32, a_lavr),
    ("myod", 930, 214, 28, 38, a_myod), ("varenye", 962, 214, 26, 38, a_varenye),
    # Gerätestange
    ("polovnik", 852, 276, 20, 66, a_polovnik), ("lopatka", 876, 276, 22, 62, a_lopatka), ("venchik", 900, 276, 24, 62, a_venchik), ("kryshka", 930, 276, 40, 40, a_kryshka),
    # Esstisch
    ("samovar", 790, 284, 54, 76, a_samovar), ("stakan", 930, 322, 20, 34, a_stakan), ("chashka", 956, 326, 28, 30, a_chashka),
    ("vilka", 852, 352, 14, 26, a_vilka), ("tarelka", 868, 350, 56, 26, a_tarelka), ("lozhka", 928, 352, 12, 26, a_lozhka), ("salfetka", 944, 354, 24, 22, a_salfetka),
    # Insel
    ("doska", 458, 440, 80, 18, a_doska), ("skalka", 542, 424, 64, 14, a_skalka), ("nozh", 542, 440, 50, 14, a_nozh), ("tyorka", 604, 418, 30, 40, a_tyorka),
    ("miska", 640, 426, 50, 32, a_miska), ("durshlag", 696, 420, 56, 38, a_durshlag),
    # Gemüsekisten
    ("kapusta", 32, 466, 60, 60, a_kapusta), ("svyokla", 98, 482, 44, 44, a_svyokla), ("morkov", 146, 470, 26, 56, a_morkov), ("pomidor", 174, 490, 36, 36, a_pomidor),
    ("kartofel", 32, 512, 64, 30, a_kartofel), ("luk", 100, 514, 40, 28, a_luk), ("chesnok", 144, 508, 34, 34, a_chesnok),
    ("griby", 230, 490, 74, 50, a_griby), ("ukrop", 246, 444, 40, 46, a_ukrop), ("yagody", 318, 474, 50, 36, a_yagody), ("goroshek", 372, 462, 34, 42, a_goroshek),
    ("ogurets", 308, 512, 66, 28, a_ogurets), ("yabloko", 378, 506, 34, 34, a_yabloko), ("limon", 412, 512, 28, 28, a_limon),
]
STOL_KASTEN = (780, 322, 214, 150)      # Esstisch samt Decke (dahinter stehen die Tischsachen)
HERD_KASTEN = (520, 284, 184, 150)
KUEHL_KASTEN = (14, 104, 186, 336)
INSEL_FREI = None


# ---------------------------------------------------------------------------------------------------------------- Zimmer
def raum():
    s = [R(0, 0, 1000, 440, WAND), R(0, 0, 1000, 440, "url(#k-wandlicht)")]
    # Dielen
    s += [R(0, 432, 1000, 188, "#c89a62"), R(0, 432, 1000, 188, "url(#k-boden)")]
    for i in range(0, 1000, 62):
        s.append(P(f"M{i},432 L{i - 40 + (i // 62 % 3) * 14},620", None, "#a77a44", 1.2, op=0.45))
    s.append(P("M0,500 H1000 M0,566 H1000", None, "#a77a44", 1, op=0.35))
    s.append(R(0, 428, 1000, 8, "#e9dcc0", 0, "#b8a47a", 1))        # Fußleiste
    # Fliesenspiegel (Gschel): weiß mit kobaltblauen Mustern
    s.append(R(205, 234, 285, 58, "url(#k-fliese)", 0, "#7aa3d6", 1))
    s.append(R(700, 228, 12, 64, "url(#k-fliese)"))
    # Fenster nach Norden
    s.append(R(244, 56, 202, 164, "#e8d6b0", 4, HOLZ_D, 2))
    s.append(R(252, 64, 186, 148, "url(#k-himmel)"))
    s.append(P("M262,212 Q300,150 330,170 Q360,120 400,160 Q420,180 438,212 Z", "#7cae5c", None, 1, op=0.9))
    s.append(P("M252,212 Q280,196 320,208 L252,212 Z", "#5d9a38"))
    s.append(P("M345,64 V212 M252,138 H438", None, "#f6ecd2", 6) + P("M345,64 V212 M252,138 H438", None, HOLZ_D, 1, op=0.7))
    s.append(R(236, 218, 218, 10, "#f2e6c8", 3, HOLZ_D, 1.4))           # Fensterbrett
    # Gardine (weiß mit Kobalt-Borte)
    for xx, sg in ((246, 1), (444, -1)):
        s.append(P(f"M{xx},58 q{sg * 22},34 {sg * 22},80 q0,30 {sg * -2},64 H{xx} Z", "#fdfbf4", "#c9d4e4", 1.2, op=0.92))
        s.append(P(f"M{xx + sg * 6},62 v146 M{xx + sg * 12},70 v136", None, "#dde6f0", 1.2))
        s.append(R(min(xx, xx + sg * 22) - (0 if sg > 0 else 0), 196, 22, 4, KOB, 0))
    s.append(R(236, 52, 218, 7, HOLZ_D, 3))
    # Blumentopf auf dem Fensterbrett
    s.append(R(262, 196, 28, 24, "#c87a4a", 3, "#8f4a22", 1.2) + R(259, 194, 34, 6, "#d89060", 2))
    s.append(P("M276,196 V166 M276,184 q-12,-6 -14,-16 M276,178 q12,-6 14,-16", None, "#4f8f2a", 2.2))
    s.append("".join(E(cx, cy, 6.5, 6.5, "#e8504a", "#a02a24", 1) + E(cx, cy, 2.4, 2.4, "#f6d433") for cx, cy in ((262, 166), (290, 162), (276, 152))))
    # Unterschränke links und Arbeitsplatte
    s.append(R(205, 304, 240, 128, "#e4d3ae", 0, HOLZ_D, 1.4))
    for i in range(3):
        s.append(R(210 + i * 78, 310, 72, 116, "#f6eed8", 3, "#b8a47a", 1.3) + R(214 + i * 78, 314, 64, 108, "none", 2, "#d8c9a4", 1) + R(218 + i * 78 + (46 if i == 0 else 0), 330, 5, 22, KOB, 2))
        s.append(kranz(242 + i * 78, 372, 18, 14, 10, KOB_L))
    s.append(R(200, 292, 250, 13, "#7a4a22", 3, "#4a2d14", 1.3) + R(200, 292, 250, 3, "#b88a58", 2))
    # Wasserhahn
    s.append(P("M340,290 V268 Q340,258 352,258 H362", None, STAHL_D, 5) + P("M340,290 V268 Q340,258 352,258 H362", None, STAHL, 2.4) + R(358, 258, 8, 7, STAHL_D, 2) + R(332, 280, 16, 10, STAHL_D, 3))
    s.append(P("M330,290 v-8 h-6 v8", None, STAHL, 3))
    # Herd mit Dunstabzug
    s.append(R(520, 304, 184, 128, "#e8eaec", 2, "#9aa2a8", 1.4))
    s.append(R(526, 312, 172, 30, "#f6f6f6", 2, "#b8bec2", 1) + "".join(E(540 + i * 38, 327, 7, 7, "#2a2a2e", "#111", 1) + E(540 + i * 38, 327, 2.2, 2.2, ROT) for i in range(4)))
    s.append(R(526, 350, 172, 74, "#f6f6f6", 3, "#b8bec2", 1.2) + R(534, 358, 156, 58, "#2b3a46", 4, "#6a7780", 1.3) + R(548, 346, 130, 5, STAHL_D, 2))
    s.append(R(522, 284, 180, 12, "#2a2a2e", 3, "#111", 1.2))                                     # Kochfeld
    s += ["".join(E(a, 290, 15, 2.6, "#444") for a in (552, 604, 656))]
    s.append(PG("516,150 708,150 676,92 548,92", "#d8dde0", "#9aa2a8", 1.6) + R(588, 0, 40, 94, "#c8ced2", 0, "#9aa2a8", 1.4) + R(526, 150, 172, 8, STAHL_D, 3))
    s.append("".join(R(540 + i * 22, 118, 14, 22, "#b8bec2", 2, None, 0.8) for i in range(6)))
    # Ofensäule rechts vom Herd
    s.append(R(708, 90, 76, 342, "#e4e6e8", 3, "#9aa2a8", 1.6) + R(712, 296, 68, 132, "#f6f6f6", 3, "#b8bec2", 1.3) + R(712, 296, 68, 4, "#dcdcdc") + R(716, 360, 60, 6, KOB, 2))
    s.append(R(722, 308, 5, 36, "#777", 2) + R(722, 380, 5, 36, "#777", 2) + R(712, 168, 68, 8, "#d0d4d8"))
    # Regale und Gerätestange
    for yy in (160, 252):
        s.append(R(786, yy, 208, 9, "#a87038", 2, "#6b4423", 1.2) + PG(f"796,{yy + 9} 812,{yy + 9} 796,{yy + 22}", "#8f5a2a") + PG(f"972,{yy + 9} 988,{yy + 9} 988,{yy + 22}", "#8f5a2a"))
    s.append(R(846, 270, 146, 4, STAHL_D, 2) + "".join(P(f"M{x},274 v5", None, STAHL_D, 2) for x in (862, 886, 912, 950)))
    s.append(P("M960,272 q4,22 0,52 l-16,0 q-4,-30 0,-52", "#fbf7ec", "#c9d4e4", 1) if False else "")
    return "".join(s)


def tischplatz():
    """Esstisch im Vordergrund (Decke), Stuhl und Kater."""
    s = [R(776, 468, 16, 62, HOLZ_D, 2), R(982, 468, 16, 62, HOLZ_D, 2)]
    s.append(E(888, 540, 120, 10, "#000", None, 1, 0.12))
    return "".join(s)


def stuhl_kater():
    s = [R(738, 408, 6, 96, HOLZ_D, 2), R(784, 408, 6, 96, HOLZ_D, 2)]
    s.append(R(740, 408, 48, 10, HOLZ, 3, HOLZ_D, 1.3) + R(744, 424, 40, 6, HOLZ_L, 2, HOLZ_D, 1) + R(744, 438, 40, 6, HOLZ_L, 2, HOLZ_D, 1))
    s.append(R(734, 462, 60, 12, HOLZ_L, 4, HOLZ_D, 1.5) + R(738, 474, 6, 34, HOLZ_D, 2) + R(784, 474, 6, 34, HOLZ_D, 2))
    # Kater Ryschik, schlafend, zusammengerollt auf dem Sitz
    s.append(E(764, 452, 26, 13, "#e2812e", "#a8531a", 1.4) + P("M742,452 q-8,-2 -8,8 q2,6 10,4", "#e2812e", "#a8531a", 1.4))
    s.append(E(780, 444, 11, 10, "#e2812e", "#a8531a", 1.4) + PG("771,438 773,428 779,436", "#e2812e", "#a8531a", 1.2) + PG("781,436 787,428 789,438", "#e2812e", "#a8531a", 1.2))
    s.append(P("M775,444 q3,2 6,0 M783,444 q3,2 6,0", None, "#6b3a14", 1.6) + P("M752,446 q8,-6 18,-2 M754,455 q10,-6 20,-2", None, "#f2a85a", 2, op=0.8) + E(781, 449, 2, 1.4, "#e88a8a"))
    s.append(P("M772,433 q-4,-8 2,-12 q6,-4 4,-12", None, "#cfd5d9", 2, op=0.0))
    return "".join(s)


def vera():
    """Wera (хозя́йка) hinter der Insel: Kopftuch in Gschel-Blau, Schürze mit roten Tupfen."""
    s = []
    s.append(P("M456,470 Q452,380 462,340 Q484,320 508,340 Q518,380 514,470 Z", "#f6f2e6", "#cfc7b0", 1.4))                 # Bluse
    s.append(P("M462,342 Q484,330 506,342 L512,470 H458 Z", "#f4efe0", None))
    s.append(P("M466,356 Q484,350 502,356 L508,470 H460 Z", "#e8f0fa", "#7aa3d6", 1.2))                                    # Schürze
    s.append("".join(E(470 + (i % 3) * 16, 372 + (i // 3) * 20, 2.6, 2.6, ROT) for i in range(9)))
    s.append(R(470, 352, 28, 6, ROT, 2))
    s.append(P("M458,350 Q446,380 450,420 Q454,430 462,420 L470,360 Z", "#f6f2e6", "#cfc7b0", 1.2))                         # Arme
    s.append(P("M510,350 Q524,380 520,420 Q516,430 508,420 L500,360 Z", "#f6f2e6", "#cfc7b0", 1.2))
    s.append(E(456, 424, 7, 7, HAUT, "#d6a47c", 1) + E(514, 424, 7, 7, HAUT, "#d6a47c", 1))
    s.append(R(476, 328, 16, 12, HAUT, 3) + E(484, 305, 18, 21, HAUT, "#d6a47c", 1.2))
    s.append(P("M464,304 Q464,280 484,282 Q504,280 504,304 Q500,292 484,292 Q468,292 464,304 Z", KOB, "#1d4274", 1.2))        # Kopftuch
    s.append(P("M464,304 Q462,318 468,324 L470,306 Z", KOB, "#1d4274", 1) + P("M504,304 Q506,318 500,324 L498,306 Z", KOB, "#1d4274", 1))
    s.append(kranz(484, 288, 16, 5, 8, WEISS))
    s.append(E(477, 306, 1.8, 2.2, "#3a2a1c") + E(491, 306, 1.8, 2.2, "#3a2a1c") + P("M477,315 Q484,321 491,315", None, "#b0504a", 1.8) + E(473, 311, 3.4, 2.2, "#f09a8a", None, 1, 0.5) + E(495, 311, 3.4, 2.2, "#f09a8a", None, 1, 0.5))
    return "".join(s)


def person(cx, kopf_y, s, haut, haar, hemd, art):
    """Gast als Brustbild von vorn; art: 'opa' | 'natascha' | 'kind'."""
    g = [f'<g transform="translate({cx} {kopf_y}) scale({s})">']
    g.append(P("M-34,150 Q-36,72 -22,52 Q0,42 22,52 Q36,72 34,150 Z", hemd, "#00000033", 1.4))
    g.append(R(-7, 34, 14, 18, haut, 3))
    if art == "opa":
        g.append(P("M-34,150 Q-36,72 -22,52 L-6,60 L0,86 L6,60 L22,52 Q36,72 34,150 Z", hemd, "#00000033", 1.2) + P("M-6,60 L0,86 L6,60", None, "#00000022", 1.2))
    g.append(E(0, 14, 21, 25, haut, "#d6a47c", 1.2))
    if art == "opa":
        g.append(P("M-22,10 Q-24,-18 0,-18 Q24,-18 22,10 Q20,-6 0,-8 Q-20,-6 -22,10 Z", haar))
        g.append(P("M-18,22 Q-14,46 0,46 Q14,46 18,22 Q10,32 0,30 Q-10,32 -18,22 Z", haar))                               # Bart
        g.append(P("M-14,18 Q0,26 14,18", None, "#f4f4f0", 4) + P("M-10,2 q4,-3 7,0 M3,2 q4,-3 7,0", None, "#e8e8e4", 2.4))
        g.append(E(-8, 8, 1.8, 2.2, "#2a2a2a") + E(8, 8, 1.8, 2.2, "#2a2a2a") + E(0, 14, 3.2, 2, "#e0a888"))
    elif art == "natascha":
        g.append(P("M-23,12 Q-26,-18 0,-19 Q26,-18 23,12 Q22,-4 0,-6 Q-22,-4 -23,12 Z", haar) + P("M-22,6 Q-30,40 -22,70", None, haar, 8) + P("M22,6 Q30,40 22,70", None, haar, 8))
        g.append(E(-8, 8, 1.8, 2.2, "#2a2a2a") + E(8, 8, 1.8, 2.2, "#2a2a2a") + P("M-6,20 Q0,25 6,20", None, "#b0504a", 1.8) + E(-12, 14, 3, 2, "#f09a8a", None, 1, 0.5) + E(12, 14, 3, 2, "#f09a8a", None, 1, 0.5))
    else:
        g.append(P("M-22,10 Q-26,-18 0,-19 Q26,-18 22,10 Q18,-6 8,-8 Q0,-2 -8,-8 Q-18,-6 -22,10 Z", haar))
        g.append(E(-8, 9, 2.2, 2.8, "#2a2a2a") + E(8, 9, 2.2, 2.8, "#2a2a2a") + P("M-6,21 Q0,27 6,21", None, "#b0504a", 2) + E(-12, 15, 3.2, 2.2, "#f09a8a", None, 1, 0.5) + E(12, 15, 3.2, 2.2, "#f09a8a", None, 1, 0.5))
    g.append("</g>")
    return "".join(g)


def gaeste():
    """Drei Gäste im Vordergrund, sitzen vor dem Esstisch; in der Stufe obed eingeblendet."""
    s = []
    for i, (gid, cx, y, sc, haut, haar, hemd, art) in enumerate([
        ("ded", 806, 372, 1.05, HAUT, "#cfcfcf", "#8a6a4a", "opa"),
        ("natasha", 884, 380, 1.0, "#f4d2b0", "#2a1a14", "#3d7a5a", "natascha"),
        ("sasha", 954, 398, 0.82, "#f6d4b2", "#e0b848", "#e8b030", "kind")]):
        s.append(f'<g id="gast-{gid}" class="gast" display="none">'
                 + R(cx - 38 * sc, y + 74 * sc, 76 * sc, 40, HOLZ_L, 6, HOLZ_D, 1.2, None) + person(cx, y + 20 * sc, sc, haut, haar, hemd, art) + "</g>")
    return "".join(s)


# ---------------------------------------------------------------------------------------------------------------- Tischplatte von oben (Stufe stol)
STOL_ZONEN = [      # id, x, y, w, h, Beschriftung
    ("ziel-t-salfetka", 232, 188, 78, 78), ("ziel-t-za", 318, 188, 88, 78), ("ziel-t-ryadom", 414, 188, 84, 78),
    ("ziel-t-sleva", 232, 274, 78, 116), ("ziel-t-tarelka", 316, 276, 88, 88), ("ziel-t-sprava", 414, 274, 84, 116),
    ("ziel-t-pered", 318, 372, 88, 68), ("ziel-t-seredina", 520, 250, 200, 130),
    ("ziel-t-pod", 222, 452, 400, 44), ("ziel-t-stul", 640, 448, 120, 96),
]


def tisch_detail():
    s = ['<g id="tisch-detail" display="none">']
    s.append(R(200, 118, 600, 450, "#efe3c4", 22, HOLZ_D, 3) + R(208, 126, 584, 434, "none", 18, "#c9b48a", 1.4))
    s.append(R(222, 150, 556, 292, HOLZ, 14, HOLZ_D, 2))
    s.append(R(230, 158, 540, 276, "#fbf7ec", 8, "#c9b48a", 1.2) + R(238, 166, 524, 260, "none", 6, KOB, 1.6) + R(244, 172, 512, 248, "none", 4, KOB_L, 1))
    s.append("".join(P(f"M{232 + i * 16},430 q8,10 16,0", "#fbf7ec", KOB, 1) for i in range(34)))
    s.append(E(620, 316, 74, 46, "#f3eedd", KOB_L, 1.2) + kranz(620, 316, 62, 36, 18, KOB_L) + kranz(620, 316, 36, 20, 10, KOB))      # Deckchen in der Tischmitte
    s.append(P("M590,306 q30,-20 60,0 q-30,22 -60,0 Z", "none", KOB_L, 1))
    # unter dem Tisch: Dunkel, Tischbeine, Fransen
    s.append(R(222, 446, 400, 48, "#5d4a38", 8) + R(226, 450, 392, 40, "#7a6248", 6) + R(236, 452, 14, 38, HOLZ_D, 3) + R(590, 452, 14, 38, HOLZ_D, 3)
             + P("M300,490 q10,-26 30,-26 q20,0 24,26 Z", "#c9a15a", "#8f6a2a", 1.2) + "".join(P(f"M{306 + i * 8},466 l-2,22", None, "#a07a38", 1) for i in range(6)) + P("M340,490 q-2,-6 6,-6", None, "#e2812e", 5, op=0.9))
    # Stuhl von oben
    s.append(R(648, 454, 104, 14, HOLZ_D, 4) + R(654, 468, 92, 66, HOLZ_L, 8, HOLZ_D, 1.6) + R(662, 476, 76, 50, "#e8d8b0", 6, "#c9b48a", 1) + kranz(700, 502, 24, 14, 10, KOB_L))
    # Gedeck: Teller, Glas, Löffel, Brot-Platz; das, was nicht abgefragt wird, ist vorgemalt – Platz der Dinge leer
    s.append(E(360, 322, 50, 50, "#f6f3ea", "#a8b4c0", 1.4) + E(360, 322, 46, 46, WEISS, KOB, 2) + E(360, 322, 30, 30, "none", KOB_L, 1.2) + kranz(360, 322, 38, 38, 16, KOB_L))
    s.append(E(362, 216, 15, 15, "#d6e4f0", "#7a8fa8", 2.2, 0.85) + E(362, 216, 10, 10, "#e8c878", None, 1, 0.8) + E(358, 211, 4, 3, "#fff", None, 1, 0.8))
    s.append(R(256, 202, 46, 46, "#f2f6fb", 4, "#9fb3c6", 1.2, None) + P("M258,214 H300 M258,232 H300", None, "#d8e0ec", 3))
    # Zonen: gestrichelte Umrisse, am Rand des Deckchens als „Platz“ erkennbar
    for zid, x, y, w, h in STOL_ZONEN:
        s.append(f'<g id="{zid}" class="hotspot ziel nur-ziel"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#ffffff" fill-opacity="0.06" stroke="#2c5f9e" stroke-width="1.6" stroke-dasharray="6 5" stroke-opacity="0.55"/></g>')
    s.append("</g>")
    return "".join(s)


def defs():
    return ('<defs>'
            '<linearGradient id="k-wandlicht" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff8e4" stop-opacity=".7"/><stop offset="1" stop-color="#e8d8b0" stop-opacity=".25"/></linearGradient>'
            '<linearGradient id="k-boden" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".16"/><stop offset=".4" stop-color="#fff" stop-opacity=".06"/><stop offset="1" stop-color="#000" stop-opacity=".1"/></linearGradient>'
            '<linearGradient id="k-himmel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ccbea"/><stop offset="1" stop-color="#e6f2f6"/></linearGradient>'
            '<pattern id="k-fliese" width="28" height="28" patternUnits="userSpaceOnUse"><rect width="28" height="28" fill="#fbfcff"/><rect x=".5" y=".5" width="27" height="27" fill="none" stroke="#9db8dc" stroke-width="1"/>'
            '<path d="M14 5 q5 4 0 9 q-5 -5 0 -9 M14 23 q5 -4 0 -9 q-5 5 0 9 M5 14 q4 -5 9 0 q-5 5 -9 0 M23 14 q-4 5 -9 0 q5 -5 9 0" fill="none" stroke="#2c5f9e" stroke-width="1.3"/><circle cx="14" cy="14" r="1.6" fill="#2c5f9e"/></pattern>'
            "</defs>")


def treffer(x, y, w, h):
    """Unsichtbare Klickfläche; kleine Dinge (Gabel, Löffel, Messer) bekommen mindestens 24 Einheiten Kantenlänge."""
    px, py = max(2, (24 - w) / 2), max(2, (24 - h) / 2)
    return R(round(x - px, 1), round(y - py, 1), round(w + 2 * px, 1), round(h + 2 * py, 1), "transparent")


def innen(w_ids, ziele_z, ziele_t):
    art = []                            # <defs>: die Bilder aller Dinge, einmal gezeichnet
    for i, x, y, w, h, f in DINGE:
        art.append(f'<g id="art-{i}">{f(x, y, w, h)}</g>')
    teile = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620" role="img" aria-label="Weras Küche">', defs(), "<defs>" + "".join(art) + "</defs>", raum()]
    # Kühlschrank (Tür offen: links die Tür, innen Regalböden)
    kx, ky, kw, kh = KUEHL_KASTEN
    fr = [R(14, 104, 186, 336, "#f2f4f4", 6, "#9aa2a8", 1.8), R(30, 118, 156, 296, "#fbfdfc", 3, "#c8d0d2", 1.4)]
    fr += [PG("14,108 34,118 34,414 14,436", "#e8ecec", "#9aa2a8", 1.4)] + [R(30, ky_, 156, 4, "#c4d4d8", 1) for ky_ in (196, 266, 336, 392)] + [R(30, 392, 156, 22, "#e8f0ee", 2, "#c8d0d2", 1.2)]
    fr += [R(110, 108, 38, 8, "#cfd5d9", 3)]
    teile.append('<g id="hs-kholodilnik" class="hotspot">' + "".join(fr) + R(kx, ky, kw, kh, "transparent") + "</g>")
    # Herd und Esstisch (Gruppen, auf denen die Dinge stehen)
    hx, hy, hw, hh = HERD_KASTEN
    teile.append('<g id="hs-plita" class="hotspot"><use href="#plita-art"/>' + R(hx, hy + 6, hw - 8, hh - 22, "transparent") + "</g>")
    teile.append(tischplatz())
    sx, sy, sw_, sh = STOL_KASTEN
    teile.append('<g id="hs-stol" class="hotspot">' + a_stol(780, 340, 214, 130) + R(780, 356, 214, 118, "transparent") + "</g>")
    teile.append(stuhl_kater())
    teile.append(INSEL)
    teile.append(vera())
    for i, x, y, w, h, f in DINGE:
        teile.append(f'<g id="hs-{i}" class="hotspot"><use href="#art-{i}"/>{treffer(x, y, w, h)}</g>')
    for i in ziele_z:
        d = next(d for d in DINGE if d[0] == i)
        teile.append(f'<g id="ziel-z-{i}" class="hotspot ziel"><use href="#art-{i}"/>{treffer(d[1], d[2], d[3], d[4])}</g>')
    teile.append(gaeste())
    teile.append(tisch_detail())
    teile.append("</svg>\n")
    return "\n".join(teile)


INSEL = (E(610, 560, 176, 14, "#000", None, 1, 0.14) + R(448, 474, 324, 78, "#2c5f9e", 4, "#1d4274", 1.6) + R(442, 458, 336, 18, "#d9ab74", 5, "#8f6339", 1.6) + R(442, 458, 336, 4, "#ecc796", 2)
         + "".join(R(458 + i * 106, 484, 94, 56, "#3a72b4", 5, "#1d4274", 1.2) + R(466 + i * 106, 492, 78, 40, "none", 3, "#7aa3d6", 1.2) + kranz(505 + i * 106, 512, 24, 10, 10, "#cfe0f4") + R(496 + i * 106, 500, 18, 4, "#d9ab74", 2) for i in range(3))
         + R(452, 552, 12, 8, "#1d4274", 2) + R(756, 552, 12, 8, "#1d4274", 2))


PLITA_ART = ("<defs><g id=\"plita-art\">"
             + R(520, 304, 184, 128, "#e8eaec", 2, "#9aa2a8", 1.4) + R(522, 284, 180, 12, "#2a2a2e", 3, "#111", 1.2) + "".join(E(a, 290, 15, 2.6, "#444") for a in (552, 604, 656))
             + R(526, 312, 172, 30, "#f6f6f6", 2, "#b8bec2", 1) + "".join(E(540 + i * 38, 327, 7, 7, "#2a2a2e", "#111", 1) + E(540 + i * 38, 327, 2.2, 2.2, ROT) for i in range(4))
             + "</g></defs>")


# ---------------------------------------------------------------------------------------------------------------- Außenbild
def aussen():
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 270 300" role="img" aria-label="Weras Küche von außen">']
    s.append('<defs><linearGradient id="ka-him" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfdcf0"/><stop offset="1" stop-color="#f6ecd2"/></linearGradient>'
             '<pattern id="ka-ziegel" width="18" height="10" patternUnits="userSpaceOnUse"><rect width="18" height="10" fill="#b85a3a"/><path d="M0 5 H18 M9 0 V5 M0 5 V10 M18 5 V10" stroke="#8f3f24" stroke-width="1" fill="none"/></pattern>'
             '<pattern id="ka-holz" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#e9c98e"/><path d="M0 11.5 H12" stroke="#c9a064" stroke-width="1"/></pattern></defs>')
    s.append(R(0, 0, 270, 300, "url(#ka-him)"))
    s.append(P("M0,262 Q60,248 120,258 T270,254 V300 H0 Z", "#8fc06a") + P("M0,276 Q90,266 160,274 T270,270 V300 H0 Z", "#7ab055"))
    s.append(E(210, 46, 22, 14, "#fff", None, 1, 0.9) + E(228, 50, 18, 11, "#fff", None, 1, 0.9) + E(40, 70, 18, 10, "#fff", None, 1, 0.8))
    # Haus
    s.append(R(40, 120, 190, 140, "url(#ka-holz)", 0, "#a07a38", 2))
    s.append(PG("26,124 135,52 244,124", "url(#ka-ziegel)", "#6b2f1a", 2.4))
    s.append(R(184, 56, 22, 44, "#c9784a", 2, "#8f4a2a", 1.6) + R(180, 52, 30, 8, "#a85a38", 2))
    s.append(P("M196,50 q-8,-10 2,-18 q10,-8 0,-18 M204,48 q-6,-8 3,-14", None, "#ffffff", 4, op=0.85))
    s.append(PG("112,78 135,62 158,78 158,96 112,96", "#f2e2b8", "#a07a38", 1.4) + R(126, 80, 18, 16, "#7aa3d6", 2, "#2c5f9e", 1.2))
    # Küchenfenster mit Gardine, Topf, Dampf
    s.append(R(54, 150, 92, 70, "#f6ecd2", 4, HOLZ_D, 2.2) + R(60, 156, 80, 58, "#ffe6a8", 2) + R(60, 156, 80, 58, "#fff3cf", 2, None, 0.5) + P("M100,156 V214 M60,185 H140", None, HOLZ_D, 2.2))
    s.append(P("M60,156 q10,16 8,58 H60 Z M140,156 q-10,16 -8,58 H140 Z", "#fdfbf4", "#c9d4e4", 1) + R(60, 156, 80, 5, ROT, 1))
    s.append(P("M70,214 V196 Q70,190 78,190 H92 Q100,190 100,196 V214 Z", ROT, "#8f2a20", 1.2) + P("M82,188 q-5,-8 0,-14 q5,-6 0,-12 M92,188 q-5,-8 0,-14", None, "#ffffff", 2.6, op=0.85) + E(111, 208, 8, 6, "#2c5f9e") )
    s.append(R(48, 220, 104, 12, "#8f5a2a", 3, "#6b4423", 1.2) + "".join(E(58 + i * 14, 218, 4.5, 4.5, c) + E(58 + i * 14, 224, 3, 3, "#4f8f2a") for i, c in enumerate(("#e8504a", "#f6d433", "#e8504a", "#f2f2f2", "#f6d433", "#e8504a", "#f2f2f2"))))
    # Tür
    s.append(R(170, 168, 44, 92, "#2c5f9e", 5, "#1d4274", 2) + R(176, 176, 32, 36, "#ffe6a8", 3, "#1d4274", 1.4) + kranz(192, 232, 11, 14, 9, "#cfe0f4") + E(204, 224, 2.6, 2.6, "#e8c050"))
    s.append(PG("160,260 224,260 224,266 160,266", "#cfc3a8", "#a89c80", 1.2))
    # Brunnenkübel / Ofen-Bank
    s.append(R(14, 236, 22, 24, "#b98652", 3, "#8f6339", 1.4) + R(12, 232, 26, 6, "#d9ab74", 2, "#8f6339", 1) + P("M20,232 q5,-14 10,0", None, "#4f8f2a", 2))
    s.append(E(240, 262, 12, 5, "#000", None, 1, 0.12) + R(232, 238, 16, 22, "#c9a15a", 3, "#8f6a2a", 1.2) + E(240, 236, 12, 5, "#e8504a") + E(236, 234, 3, 3, "#f08a24") + E(244, 235, 3, 3, "#6dae45"))
    s.append("</svg>\n")
    return "".join(s)


def zeichne(inhalt, ordner):
    ids = {w["id"] for w in inhalt["woerter"]}
    dinge = {d[0] for d in DINGE} | {"kholodilnik", "plita", "stol"}
    fehlen = sorted(ids - dinge)
    if fehlen:
        raise SystemExit("Ersatzbild: Wörter ohne Zeichnung: " + ", ".join(fehlen))
    ziele_z = [i for i in (z.replace("ziel-z-", "") for z in inhalt.get("auftrag", {}).get("ziele", {}) if z.startswith("ziel-z-"))]
    svg = innen(ids, ziele_z, None)
    svg = svg.replace('<defs>' + "".join([]), "<defs>", 1)
    # Das Herdbild liegt in einer eigenen <defs>-Gruppe
    svg = svg.replace('<g id="hs-plita"', PLITA_ART + '<g id="hs-plita"', 1)
    os.makedirs(ordner, exist_ok=True)
    with open(os.path.join(ordner, "innen.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    with open(os.path.join(ordner, "aussen.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(aussen())
