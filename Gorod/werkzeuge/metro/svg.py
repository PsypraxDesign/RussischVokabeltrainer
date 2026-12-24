"""Ersatzbild der Metro (gezeichnet, 1000 x 620) und Außenbild. zeichne(ordner) schreibt innen.svg und aussen.svg; jedes Wort hat `hs-<id>`."""
import os

ST = "#6d6a64"


def R(x, y, w, h, f, rx=0, s=ST, sw=1.2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'


def E(x, y, a, b, f, s=ST, sw=1.2):
    return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'


def P(d, f="none", s=ST, sw=1.2):
    return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


def hs(i, x, y, w, h, *t):
    return f'<g id="hs-{i}" class="hotspot">' + "".join(t) + f'<rect class="treffer" x="{x}" y="{y}" width="{w}" height="{h}" fill="transparent"/></g>'


def mensch(x, y, farbe, haar):
    return P(f"M{x-15} {y+118} L{x-11} {y+34} Q{x} {y+22} {x+11} {y+34} L{x+15} {y+118} Z", farbe) + E(x, y + 12, 11, 13, "#e9bc9c") + P(f"M{x-11} {y+10} Q{x} {y-9} {x+11} {y+10} Q{x} {y+1} {x-11} {y+10} Z", haar)


def innen():
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620">',
         R(0, 0, 1000, 620, "#efe9dc", s="none"), P("M0 130 Q500 -90 1000 130 L1000 0 L0 0 Z", "#fbf8f0")]
    for x in range(100, 1000, 100):
        s.append(P(f"M{x} 0 V{128 - 110 * (1 - ((x - 500) / 500) ** 2):.0f}", s="#ddd5c4", sw=5))
    s += [R(0, 130, 1000, 12, "#ddd5c4", s="none"), R(0, 142, 1000, 330, "#f3efe6", s="none")]
    s.append(hs("tonnel", 0, 180, 110, 292, P("M0 472 V250 Q0 180 50 180 Q105 185 105 260 V472 Z", "#17181c")))
    s.append(hs("nazvanie", 130, 158, 300, 52, R(130, 158, 300, 52, "#ffffff", 3), R(130, 200, 300, 10, "#e42313", s="none"),
                *[R(150 + i * 26, 172, 16 + (i % 3) * 4, 16, "#23262c", 2, "none") for i in range(9)]))
    s.append(hs("chasy", 20, 142, 84, 32, R(20, 142, 84, 32, "#111", 3), P("M32 158 h22 M66 158 h24", s="#ffb52e", sw=7)))
    # Zug mit einem aufgeschnittenen Wagen
    s.append(hs("poezd", 640, 226, 120, 246, P("M640 226 H720 Q756 232 760 300 V452 Q760 472 740 472 H640 Z", "#1f4f9c"), P("M668 250 H716 Q738 256 740 300 V372 H668 Z", "#23262c"), E(736, 424, 9, 7, "#fff6d8"), E(676, 424, 9, 7, "#fff6d8")))
    s.append(hs("vagon", 110, 226, 530, 246, R(110, 226, 530, 246, "#e4e9ee", 8), R(110, 226, 530, 26, "#1f4f9c", s="none"), R(110, 446, 530, 14, "#1f4f9c", s="none")))
    s.append(R(270, 262, 350, 184, "#cfd9e2", 4))
    s.append(hs("dver", 170, 262, 84, 210, R(170, 262, 42, 206, "#f2f5f7"), R(212, 262, 42, 206, "#f2f5f7"), R(178, 276, 26, 96, "#9fbccb", 4), R(220, 276, 26, 96, "#9fbccb", 4), R(209, 262, 6, 206, "#f0b41e", s="none")))
    s.append(hs("okno", 300, 290, 290, 74, R(300, 290, 136, 74, "#2c3540", 6), R(454, 290, 136, 74, "#2c3540", 6)))
    s.append(hs("skhema", 372, 264, 146, 22, R(372, 264, 146, 22, "#0d1420", 2), P("M384 276 H506", s="#e42313", sw=4), *[E(384 + i * 30, 276, 4, 4, "#fff") for i in range(5)]))
    s.append(hs("sidenye", 300, 372, 290, 66, *[R(300 + i * 58, 372, 54, 40, "#2f63b8", 6) for i in range(5)], *[R(300 + i * 58, 412, 54, 16, "#3d74cc", 5) for i in range(5)]))
    s.append(hs("poruchen", 272, 262, 20, 184, P("M282 262 V446", s="#f0b41e", sw=7)))
    s.append(P("M596 262 V446", s="#f0b41e", sw=7))
    # Bahnsteig, Gleis davor
    s += [R(0, 472, 1000, 92, "#c9c4ba", s="none"), R(0, 540, 1000, 12, "#f0b41e", s="none")]
    for x in range(0, 1000, 80):
        s.append(P(f"M{x} 472 L{x - 40} 540", s="#b1aba0", sw=1.5))
    s.append(hs("relsy", 0, 566, 1000, 54, R(0, 564, 1000, 56, "#2f2d2b", s="none"), *[R(x, 572, 26, 44, "#5a4a3c", s="none") for x in range(10, 1000, 60)], R(0, 578, 1000, 7, "#aeb4b9"), R(0, 604, 1000, 7, "#c4cace")))
    # Rolltreppe und Ausgang
    s.append(hs("eskalator", 790, 210, 210, 262, P("M790 472 H840 L1000 300 V210 L820 420 H790 Z", "#8a5a34"), *[P(f"M{836 + i * 18} {462 - i * 19} h18 v-19", s="#3f4247", sw=4) for i in range(9)]))
    s.append(hs("vykhod", 790, 150, 190, 44, R(790, 150, 190, 44, "#1d4f9c", 3), P("M812 184 V160 M803 170 L812 160 L821 170", s="#fff", sw=4), *[R(838 + i * 24, 164, 17, 16, "#fff", 2, "none") for i in range(5)]))
    s.append(hs("lampa", 470, 60, 60, 90, P("M500 0 V70", s="#b08a3a", sw=3), E(500, 98, 26, 26, "#fffbe8", "#b08a3a", 2)))
    s.append(hs("skameyka", 640, 478, 130, 44, R(640, 482, 130, 10, "#b8794a", 3), R(652, 492, 14, 26, "#55555a"), R(744, 492, 14, 26, "#55555a")))
    s.append(hs("passazhir", 60, 396, 60, 142, mensch(90, 404, "#a8453e", "#4a2c1a")))
    s.append("</svg>")
    return "\n".join(s)


def aussen():
    return "\n".join(['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 270 230">', R(20, 90, 230, 130, "#d9cdb8", 4), R(12, 78, 246, 16, "#b8a98e", 3),
                      P("M95 220 V150 Q135 105 175 150 V220 Z", "#2a2d33"), E(135, 48, 32, 32, "#d52b1e", "#a81d13", 2),
                      P("M118 63 L124 34 L135 54 L146 34 L152 63", s="#ffffff", sw=7), R(36, 120, 40, 50, "#9fbccb", 3), R(194, 120, 40, 50, "#9fbccb", 3), "</svg>"])


def zeichne(ordner):
    os.makedirs(ordner, exist_ok=True)
    for n, t in (("innen", innen()), ("aussen", aussen())):
        with open(os.path.join(ordner, n + ".svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(t)
