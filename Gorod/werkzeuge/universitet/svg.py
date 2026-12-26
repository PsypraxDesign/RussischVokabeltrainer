"""Ersatzbild des Foyers (1000 x 620) für Rechner ohne WebGL und den Knopf „🖼️ Bild“. Jedes Wort hat eine Gruppe hs-<id>."""
import os

L = "#6b5a48"


def R(x, y, w, h, f, rx=0, s=L, sw=1.2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'


def E(x, y, rx, ry, f, s=L, sw=1.2):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'


def P(d, f="none", s=L, sw=1.2):
    return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'


def hs(i, x, y, w, h, *t):
    return f'<g id="hs-{i}" class="hotspot">' + "".join(t) + f'<rect class="treffer" x="{x}" y="{y}" width="{w}" height="{h}" fill="transparent"/></g>'


def mensch(x, y, jacke, hose, haar, sitzt=False):
    t = [R(x - 13, y + 66, 11, 50 if not sitzt else 34, hose, 4), R(x + 2, y + 66, 11, 50 if not sitzt else 34, hose, 4), R(x - 18, y + 22, 36, 50, jacke, 10), E(x, y + 8, 12, 14, "#edc4a4"), P(f"M{x-13} {y+6} q13 -26 26 0 q-13 -8 -26 0", haar)]
    return "".join(t)


def zeichne(woerter, ordner):
    g, m, e = "#d9ab4c", "#d9b795", "#8f5a30"
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620">', R(0, 0, 1000, 440, "#f1e3c4", s="none"), R(0, 330, 1000, 110, "#c9a27c", s="none"), R(0, 0, 1000, 34, "#fbf5e8")]
    s += [R(x, y, 100, 45, "#e9dcc6" if (i + j) % 2 else "#a89a84", s="none") for j, y in enumerate((440, 485, 530, 575)) for i, x in enumerate(range(0, 1000, 100))]
    s.append(hs("garderob", 20, 170, 170, 230, R(20, 176, 170, 224, "#5e3519"), R(32, 210, 146, 100, "#d8c7a4"), *[R(38 + i * 20, 222, 16, 74, c, 5) for i, c in enumerate(["#3a4a63", "#7a3b32", "#b99a6b", "#4f5d48", "#7a3b32", "#3a4a63", "#b99a6b"])], R(26, 312, 158, 84, e)))
    s.append(hs("lift", 208, 220, 84, 220, R(208, 220, 84, 220, m), R(218, 240, 31, 200, g), R(251, 240, 31, 200, g)))
    s.append(R(380, 130, 240, 310, "#efe0bf"))
    s.append(hs("lestnitsa", 380, 300, 240, 140, *[R(380 + i * 5, 422 - i * 18, 240 - i * 10, 18, "#e6ddcf") for i in range(7)], P("M440 440 L470 314 H530 L560 440 Z", "#a3262a")))
    s.append(hs("byust", 462, 166, 76, 146, R(474, 246, 52, 66, m), P("M470 246 q30 -44 60 0 Z", "#f4f0e6"), E(500, 200, 18, 22, "#f4f0e6"), E(480, 204, 7, 14, "#f4f0e6"), E(520, 204, 7, 14, "#f4f0e6")))
    s.append(hs("chasy", 472, 66, 56, 56, E(500, 94, 27, 27, "#fdf9ec", g, 5), P("M500 94 L484 84 M500 94 L518 78", sw=3)))
    s.append(hs("auditoriya", 716, 200, 104, 240, R(716, 200, 104, 240, "#5e3519"), R(724, 210, 42, 230, e), R(770, 210, 42, 230, e), P("M762 320 v26 M774 320 v26", s=g, sw=4)))
    s.append(hs("raspisanie", 842, 180, 140, 116, R(842, 180, 140, 116, "#fbf7ea"), R(842, 180, 140, 22, "#7a2a22"), *[P(f"M852 {216 + i * 18} H972", s="#a99a80", sw=4) for i in range(4)]))
    s.append(hs("kolonna", 318, 34, 50, 420, R(326, 60, 34, 372, m), R(318, 34, 50, 28, "#fbf5e8"), R(318, 430, 50, 24, "#8c3a2c")) + hs("kolonna", 632, 34, 50, 420, R(640, 60, 34, 372, m), R(632, 34, 50, 28, "#fbf5e8"), R(632, 430, 50, 24, "#8c3a2c")))
    s.append(hs("lyustra", 180, 34, 130, 96, P("M245 34 V80", s=g, sw=4), P("M190 96 Q245 130 300 96", s=g, sw=5), *[E(190 + i * 27, 86, 9, 9, "#fff1d2") for i in range(5)]))
    s.append(hs("studentka", 852, 322, 50, 130, mensch(877, 330, "#c2563f", "#33507a", "#7a4526")))
    s.append(R(918, 420, 78, 10, e) + hs("student", 930, 340, 50, 110, mensch(955, 344, "#3f7d6a", "#4a4a52", "#2a1c12", True)))
    s.append(hs("turniket", 380, 490, 240, 110, *[R(386 + i * 70, 500, 22, 96, "#c3c7cb", 5) for i in range(4)], P("M408 520 H440 M578 520 H550", s="#8b9096", sw=6)))
    s.append(hs("okhrannik", 706, 440, 60, 100, mensch(736, 446, "#26364f", "#1d2634", "#26364f")))
    s.append(R(670, 540, 220, 76, e, 4) + hs("bilet", 790, 508, 60, 36, R(794, 510, 52, 34, "#1f3f7a", 3), R(799, 515, 42, 24, "none", s=g)))
    # Hörsaal als Bild im Bild, unten links
    s += [R(8, 452, 364, 160, "#5e3519", 6), R(14, 458, 352, 148, "#f1e3c4", s="none"), R(14, 566, 352, 40, "#b98a56", s="none")]
    s.append(hs("klassdoska", 60, 508, 120, 48, R(60, 508, 120, 48, "#23483a", s=e, sw=3), P("M72 522 H130 M72 534 H160 M72 546 H140", s="#f2f1e6")))
    s.append(hs("ekran", 80, 462, 80, 42, R(80, 462, 80, 42, "#fbfaf5"), R(80, 462, 80, 9, "#5b3f8c"), E(100, 488, 8, 11, "#e8b996")))
    s.append(hs("proektor", 206, 462, 40, 24, P("M226 458 V468", sw=3), R(210, 467, 32, 14, "#f7f4ea", 3), E(214, 474, 4, 4, "#26282c")))
    s.append(hs("professor", 18, 500, 36, 100, '<g transform="translate(-2,-2) scale(.8)">' + mensch(46, 640, "#4a4438", "#2c2a2a", "#c9c4bc") + "</g>"))
    s.append(hs("kafedra", 58, 562, 44, 44, R(60, 566, 38, 40, e), R(56, 562, 46, 6, "#5e3519")) + hs("mikrofon", 84, 538, 20, 24, P("M94 562 V548", sw=2.5), E(94, 545, 5, 6, "#26282c")))
    s.append(hs("ryad", 200, 572, 160, 32, R(204, 580, 156, 24, e), R(200, 572, 164, 9, "#5e3519")) + hs("konspekt", 262, 556, 50, 16, R(264, 560, 22, 12, "#fff"), R(287, 560, 22, 12, "#fff"), P("M268 565 H282 M291 565 H305", s="#2f5a94")))
    s.append("</svg>")
    with open(os.path.join(ordner, "innen.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(s))
