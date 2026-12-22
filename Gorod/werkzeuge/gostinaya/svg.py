"""Ersatzbild des Wohnzimmers (gezeichnet, 1000 x 620) und Außenbild – für Rechner ohne WebGL und den Knopf „🖼️ Bild“.
Jedes Wort hat eine Gruppe `hs-<id>` mit unsichtbarer Trefferfläche. Alles gemalt – keine Bilddateien, keine Schrift."""
import os

LINIE, NUSS, NUSS_D, PETROL, ROST, SENF = "#4a3a30", "#8c6244", "#5a3823", "#4f8186", "#b0674a", "#d6ab55"
MESS, WEISS, ROT, GRUEN = "#d0a24a", "#f6f1e4", "#9c423c", "#4f8a48"


def R(x, y, w, h, fill, rx=0, stroke=LINIE, sw=1.2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def E(cx, cy, rx, ry, fill, stroke=LINIE, sw=1.2):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def P(d, fill="none", stroke=LINIE, sw=1.2):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


def hs(i, x, y, w, h, *teile):
    return f'<g id="hs-{i}" class="hotspot">' + "".join(teile) + f'<rect class="treffer" x="{x}" y="{y}" width="{w}" height="{h}" fill="transparent"/></g>'


def topf(x, y):
    return P(f"M{x-12} {y-20} h24 l-4 20 h-16z", ROST) + "".join(P(f"M{x} {y-20} q{d} -18 {d*2} -{h}", stroke=GRUEN, sw=4) for d, h in ((-9, 26), (-3, 38), (4, 40), (10, 24)))


def innen():
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620">', R(0, 0, 1000, 440, "#e3d2ac", stroke="none"),
         R(270, 0, 360, 440, "#3f7076", stroke="none"), R(0, 430, 1000, 10, WEISS, stroke="none"), R(0, 440, 1000, 180, "#b98a5c", stroke="none"), R(0, 0, 1000, 12, WEISS, stroke="none")]
    for y in (470, 505, 545, 590):
        s.append(P(f"M0 {y} H1000", stroke="#9c7046", sw=1))
    s.append(hs("okno", 40, 90, 130, 190, R(40, 90, 130, 190, WEISS), R(50, 100, 52, 170, "#3b538c"), R(108, 100, 52, 170, "#3b538c"), E(138, 130, 8, 8, "#f7ecd0", "none"), P("M50 250 q30 -14 52 0 v20 h-52z M108 246 q30 -10 52 4 v20 h-52z", "#8f9fcb", "none")))
    s.append(hs("shtory", 14, 66, 34, 370, P("M14 70 h34 q-2 150 -18 210 q8 80 12 154 h-28z", "#b4683f"))); s.append(hs("shtory", 162, 66, 34, 370, P("M162 70 h34 v364 h-28 q4 -74 12 -154 q-16 -60 -18 -210z", "#b4683f")))
    s.append(P("M8 68 H204", stroke=MESS, sw=6)); s.append(hs("tsvetok", 82, 232, 44, 60, topf(104, 284)))
    s.append(hs("knizhny_shkaf", 206, 150, 104, 284, R(206, 150, 104, 284, NUSS), R(212, 350, 44, 78, NUSS_D), R(260, 350, 44, 78, NUSS_D)))
    farben = ["#2a4a7a", "#8a2f2a", SENF, PETROL, WEISS, "#3d6b4a", ROST]
    s.append(hs("knigi", 212, 158, 92, 184, *[R(212 + i * 9, y + (i * 7) % 11, 8, 50 - (i * 7) % 11, farben[(i * 3 + y) % 7], sw=.6) for y in (160, 222, 284) for i in range(10)]))
    s.append(R(330, 372, 240, 62, NUSS, 3)); s.append(P("M390 372 v62 M450 372 v62 M510 372 v62", stroke=NUSS_D))
    s.append(hs("televizor", 340, 216, 220, 132, R(340, 216, 220, 132, "#111214", 4), R(346, 222, 208, 118, "#6b1021", stroke="none"), E(450, 268, 17, 20, "#e8c2a0"), P("M418 340 q0 -44 32 -46 q32 2 32 46z", "#22345c"), R(346, 318, 208, 12, "#d8b04a", stroke="none")))
    s.append(R(590, 340, 96, 94, NUSS, 3)); s.append(P("M590 371 h96 M590 402 h96", stroke=NUSS_D))
    s.append(hs("samovar", 604, 268, 52, 72, P("M618 338 h22 l-4 -10 q18 -22 12 -46 h-38 q-6 24 12 46z", MESS), R(620, 270, 18, 12, "#dfe7f5", 4), P("M606 298 q-6 8 4 14 M652 298 q6 8 -4 14", stroke=MESS, sw=4)))
    s.append(hs("kartina", 730, 90, 150, 104, R(730, 90, 150, 104, MESS), R(738, 98, 134, 88, "#8d5f86"), P("M738 160 q60 -20 134 0 v26 h-134z", "#cdd6ea", "none"), P("M822 160 v-26 l9 -16 l9 16 v26z", WEISS)))
    s.append(hs("kamin", 700, 224, 210, 210, R(704, 224, 202, 12, NUSS), R(712, 236, 186, 198, "#efe7d6"), R(750, 286, 110, 148, "#3b2420"), P("M768 430 q-10 -50 18 -72 q-2 26 14 30 q0 -40 18 -62 q4 44 22 58 q8 18 0 46z", "#f08a2a", "none"), P("M786 430 q0 -30 18 -44 q14 14 14 44z", "#ffe08a", "none"), P("M764 424 l80 8 M770 434 l76 -10", stroke="#6b4a30", sw=9)))
    s.append(hs("svechi", 708, 180, 22, 44, R(714, 194, 6, 22, WEISS), E(717, 188, 3, 6, "#ffd27a", "none"), R(709, 216, 16, 8, MESS))); s.append(hs("svechi", 880, 180, 22, 44, R(886, 194, 6, 22, WEISS), E(889, 188, 3, 6, "#ffd27a", "none"), R(881, 216, 16, 8, MESS)))
    s.append(hs("fotografiya", 742, 198, 24, 26, R(742, 198, 24, 26, MESS), R(745, 201, 18, 20, "#bfe0f2"), E(754, 208, 4, 5, "#eec3a2"), P("M747 221 q7 -11 14 0z", ROT)))
    s.append(hs("chasy", 926, 120, 60, 314, R(930, 120, 52, 88, NUSS, 3), E(956, 162, 21, 21, WEISS), P("M956 162 v-14 M956 162 l9 6", sw=2.5), R(938, 208, 36, 150, NUSS), R(944, 216, 24, 134, NUSS_D), P("M956 216 v96", stroke=MESS, sw=2.5), E(956, 316, 9, 9, MESS), R(928, 358, 56, 76, NUSS, 3)))
    s.append(hs("lyustra", 410, 12, 90, 84, P("M455 12 v48 M418 70 q37 26 74 0 M455 60 v22", stroke=MESS, sw=4), *[P(f"M{x-9} 70 l4 -20 h10 l4 20z", "#ffe2ac") for x in (418, 455, 492)]))
    s.append(hs("kovyor", 250, 500, 470, 108, P("M300 500 h370 l50 108 h-470z", "#8a2329"), P("M314 510 h342 l36 88 h-414z", stroke="#dcc48c", sw=3), E(485, 556, 90, 26, "#1c2c50", "#dcc48c", 3)))
    # Klavier links vorn, Sofa von der Seite, Sessel, Stehlampe
    s.append(hs("pianino", 20, 340, 170, 170, R(24, 340, 162, 150, "#17161a", 3), R(18, 420, 174, 18, "#2a282e", 2), R(28, 424, 154, 9, WEISS), *[R(34 + i * 11, 424, 5, 5, "#111", stroke="none") for i in range(13)], R(74, 366, 60, 40, WEISS), P("M80 378 h48 M80 390 h48", sw=.8)))
    s.append(hs("divan", 330, 440, 230, 96, R(330, 440, 230, 60, PETROL, 14), R(344, 476, 202, 36, "#5c9095", 10), R(322, 466, 30, 58, PETROL, 12), R(540, 466, 30, 58, PETROL, 12)))
    s.append(hs("podushka", 362, 450, 40, 36, R(362, 450, 38, 34, SENF, 8))); s.append(hs("podushka", 484, 450, 40, 36, R(484, 450, 38, 34, ROST, 8)))
    s.append(hs("pled", 536, 458, 38, 60, P("M538 460 h34 v54 h-34z", ROT), P("M538 496 h34 M538 503 h34", stroke=WEISS, sw=2)))
    s.append(hs("zhurnalny_stolik", 370, 552, 180, 52, R(370, 552, 180, 10, "#cf9f68", 4), P("M384 562 v40 M536 562 v40", stroke=NUSS_D, sw=6)))
    s.append(hs("pult", 384, 540, 34, 12, R(386, 544, 30, 8, "#2b2e33", 3), E(392, 548, 2, 2, "#c22f24", "none"))); s.append(hs("gazeta", 430, 540, 50, 12, P("M432 552 l6 -10 h40 l-4 10z", WEISS), P("M440 546 h32", stroke=ROT, sw=3)))
    s.append(hs("chashka", 500, 530, 30, 22, P("M504 534 h18 q0 16 -9 16 q-9 0 -9 -16z", WEISS), P("M522 538 q8 0 0 8")))
    s.append(hs("kreslo", 610, 440, 100, 110, R(620, 440, 80, 74, ROST, 16), R(610, 480, 24, 60, ROST, 10), R(686, 480, 24, 60, ROST, 10), R(632, 500, 56, 36, "#c27a5c", 8)))
    s.append(hs("torsher", 730, 440, 50, 150, P("M738 480 l8 -38 h20 l8 38z", "#ffe2ac"), P("M756 480 v104 M740 586 h32", stroke=MESS, sw=4)))
    s.append(hs("kot", 800, 500, 100, 54, E(850, 544, 50, 10, ROT), E(856, 526, 34, 20, "#e8984a"), E(826, 532, 14, 12, "#e8984a"), P("M816 524 l2 -10 l7 7 M828 521 l8 -7 l1 11", "#e8984a"), P("M890 530 q8 20 -40 18", stroke="#d07f36", sw=6), P("M819 532 q3 3 6 0 M828 532 q3 3 6 0")))
    return s


def zeichne(inhalt, ordner):
    s = innen() + ['</svg>']
    with open(os.path.join(ordner, "innen.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write("".join(s))
    aussen = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 270 300">' + R(10, 40, 250, 250, "#e3d2ac", 6) + R(85, 90, 100, 90, "#ffd98a") + P("M135 90 V180 M85 135 H185", stroke=WEISS, sw=5)
              + R(105, 210, 60, 80, NUSS) + P("M4 44 L135 2 L266 44z", "#8a3b2c") + '</svg>')
    with open(os.path.join(ordner, "aussen.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(aussen)
