"""Ersatzbild des Bades (gezeichnet, 1000 x 620) und Außenbild – für Rechner ohne WebGL und den Knopf „🖼️ Bild“.

zeichne(inhalt, ordner) schreibt innen.svg und aussen.svg. Jedes Wort hat eine Gruppe `hs-<id>` mit einer unsichtbaren
Trefferfläche. Das Bild zeigt das Bad als eine lange, aufgeklappte Wand: Wanne, Heizkörper über der Waschmaschine, Dusche, Waschtisch, WC.
Alles ist gemalt – keine Bilddateien, keine Schrift.
"""
import os

FL, FL_D, WAND, BODEN = "#e8f0ec", "#cfdcd6", "#f3f3ee", "#b9b2a8"
WEISS, CHROM, EICHE, BLAU, ROSA, GRUEN = "#fbfbf8", "#c9d0d4", "#c49a6c", "#3f78a8", "#d98f9c", "#2f7f86"


def R(x, y, w, h, fill, rx=0, stroke="#6d7a7d", sw=1.2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def E(cx, cy, rx, ry, fill, stroke="#6d7a7d", sw=1.2):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def P(d, fill="none", stroke="#6d7a7d", sw=1.2):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


def hs(i, x, y, w, h, *teile):
    return (f'<g id="hs-{i}" class="hotspot">' + "".join(teile)
            + f'<rect class="treffer" x="{x}" y="{y}" width="{w}" height="{h}" fill="transparent"/></g>')


def innen():
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620">',
         R(0, 0, 1000, 620, WAND, stroke="none"),
         R(0, 300, 1000, 240, FL, stroke="none")]
    for x in range(0, 1000, 40):                                      # Fugen der Wandfliesen
        s.append(P(f"M{x} 300 V540", stroke=FL_D, sw=1))
    for y in range(300, 540, 40):
        s.append(P(f"M0 {y} H1000", stroke=FL_D, sw=1))
    s += [R(0, 296, 1000, 6, GRUEN, stroke="none"), R(0, 540, 1000, 80, BODEN, stroke="none"),
          R(60, 120, 150, 110, "#eef3f5"), P("M135 120 V230 M60 175 H210", stroke="#b9c4c8", sw=4),      # Milchglasfenster
          E(500, 18, 60, 10, "#fff6e4")]                                                               # Deckenleuchte
    # Wanne mit Armatur, Brett, Shampoo, Duschgel, Waschlappen
    s.append(hs("vanna", 20, 400, 260, 140, R(20, 420, 260, 120, WEISS, 10), R(30, 432, 240, 12, "#e6ebee", 6)))
    s.append(hs("kran", 120, 360, 50, 40, P("M130 390 h30 M145 390 v-22 h18", stroke="#8c979c", sw=5)))
    s.append(R(185, 412, 80, 8, EICHE))
    s.append(hs("shampun", 190, 360, 22, 52, R(192, 370, 18, 42, "#2f7fc4", 4), R(196, 362, 10, 9, WEISS, 2)))
    s.append(hs("gel_dlya_dusha", 216, 362, 22, 50, R(218, 368, 18, 44, "#5cae6a", 5), R(222, 404, 10, 8, WEISS, 2)))
    s.append(hs("mochalka", 240, 396, 26, 18, R(242, 398, 22, 14, ROSA, 4)))
    # Heizkörper mit Handtüchern
    s.append(hs("polotentse", 300, 150, 100, 150, R(300, 150, 100, 140, "none", stroke="#9aa3a6", sw=4),
                R(310, 166, 38, 110, BLAU, 4), R(352, 166, 38, 110, WEISS, 4)))
    s.append(hs("stiralnaya_mashina", 296, 420, 108, 120, R(298, 424, 104, 116, WEISS, 6), R(298, 424, 104, 18, "#e6ebee", 4),
                E(350, 488, 30, 30, "#dceaee", "#8c979c", 4)))
    # Dusche mit Glaswand, Kopfbrause
    s.append(hs("dush", 420, 60, 170, 480, R(430, 530, 160, 10, WEISS), R(430, 90, 6, 440, "#dceaee", stroke="#a9c4cc"),
                P("M590 80 h-70 v20", stroke="#8c979c", sw=4), E(520, 106, 32, 6, CHROM), P("M585 330 v120", stroke="#8c979c", sw=4)))
    # Waschtisch, Spiegel, Becken, Kosmetik
    s.append(hs("zerkalo", 610, 120, 260, 150, R(610, 120, 260, 150, "#d6dde0", 4, "#8c979c", 3)))
    s.append(R(610, 340, 260, 16, "#e6e2da"))
    s.append(R(615, 356, 250, 110, EICHE))
    s += [hs("rakovina", 640, 330, 80, 20, E(680, 340, 38, 9, WEISS)), hs("rakovina", 760, 330, 80, 20, E(800, 340, 38, 9, WEISS))]
    s.append(R(612, 286, 256, 6, "#dceaee"))                                                        # Glasablage
    s.append(hs("zubnaya_shchyotka", 725, 290, 22, 50, R(728, 312, 16, 28, "#dceaee", 3), P("M732 312 V292 M740 312 V294", stroke=BLAU, sw=3)))
    s.append(hs("zubnaya_pasta", 748, 326, 30, 14, R(750, 330, 26, 9, WEISS, 4), R(744, 331, 7, 7, "#c0392b", 2)))
    s.append(hs("mylo", 742, 314, 28, 14, R(744, 318, 24, 10, "#f2d0a4", 4)))
    s.append(hs("britva", 616, 296, 18, 44, R(618, 300, 14, 40, "#2a2d31", 4), R(616, 296, 18, 6, CHROM, 2)))
    s.append(hs("pena_dlya_britya", 636, 300, 16, 40, R(638, 304, 12, 36, "#e9eef2", 3), R(638, 300, 12, 5, BLAU, 2)))
    s.append(hs("raschyoska", 652, 330, 26, 10, R(654, 332, 22, 5, "#333", 1)))
    s.append(hs("odekolon", 620, 262, 18, 26, R(622, 266, 14, 20, "#6e3a20", 2)))
    s.append(hs("dezodorant", 642, 260, 14, 28, R(644, 262, 10, 26, "#2a2d31", 3)))
    s.append(hs("krem", 760, 276, 20, 12, R(762, 278, 16, 10, WEISS, 3)))
    s.append(hs("dukhi", 790, 264, 18, 24, E(799, 278, 8, 9, "#e7b7c8"), R(796, 266, 6, 5, "#d4a84a")))
    s.append(hs("pomada", 814, 268, 8, 20, R(815, 274, 6, 14, "#2a2d31", 1), R(815, 268, 6, 7, "#c0392b", 1)))
    s.append(hs("tush", 826, 264, 8, 24, R(827, 266, 6, 22, "#1d1d20", 2)))
    s.append(hs("nozhnitsy", 700, 278, 24, 10, P("M702 286 l20 -6 M702 280 l20 6", stroke="#8c979c", sw=2)))
    s.append(hs("kosmetichka", 830, 316, 36, 24, R(832, 320, 32, 20, ROSA, 6)))
    s.append(hs("shchyotka_dlya_volos", 790, 330, 36, 10, R(792, 333, 32, 6, "#7a5233", 3)))
    s.append(hs("fen", 880, 190, 60, 60, P("M890 200 h40 a10 10 0 0 1 0 20 h-40 z", "#2a2d31"), R(908, 220, 10, 26, "#2a2d31", 3)))
    s.append(R(40, 552, 220, 26, BLAU, 8, stroke="none"))                   # Badematte vor der Wanne (Drumherum, Ziel beim Abtrocknen)
    s.append(hs("tapochki", 690, 548, 70, 30, E(708, 562, 16, 8, ROSA), E(742, 562, 16, 8, ROSA)))
    # WC mit Papier, Waschmaschine, Korb, Bademantel, Waage
    s.append(hs("unitaz", 880, 330, 90, 210, R(900, 340, 60, 90, WEISS, 6), P("M890 440 h80 q0 50 -30 60 v40 h-20 v-40 q-30 -10 -30 -60z", WEISS)))
    s.append(hs("tualetnaya_bumaga", 960, 420, 36, 36, E(978, 438, 14, 14, WEISS)))
    s.append(hs("khalat", 940, 60, 50, 120, P("M950 70 h30 l8 100 h-46z", WEISS), P("M948 130 h44", stroke=BLAU, sw=3)))
    s.append(hs("vesy", 300, 552, 80, 20, R(302, 556, 76, 12, "#e9eef2", 4)))
    return s


def zeichne(inhalt, ordner):
    s = innen()
    # Ziele der Morgenroutine (ziel-u-<id>): unsichtbare Flächen über den Wörtern; außerhalb der Stufe lassen sie Klicks durch (kern.css)
    import re
    flaeche = {m.group(1): m.group(2) for m in re.finditer(r'<g id="hs-([a-z_]+)" class="hotspot">.*?(<rect class="treffer"[^>]*/>)</g>', "".join(s))}
    for z in inhalt.get("auftrag", {}).get("ziele", {}):
        r = flaeche.get(z.replace("ziel-u-", ""))
        if r:
            s.append(f'<g id="{z}" class="hotspot ziel">{r}</g>')
        elif z == "ziel-u-kovrik":
            s.append(f'<g id="{z}" class="hotspot ziel"><rect class="treffer" x="40" y="552" width="220" height="26" fill="transparent"/></g>')
    s.append('</svg>')
    with open(os.path.join(ordner, "innen.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write("".join(s))
    aussen = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 270 300">' + R(10, 40, 250, 250, "#e8f0ec", 6)
              + R(85, 90, 100, 90, "#eef3f5") + P("M135 90 V180 M85 135 H185", stroke="#b9c4c8", sw=4)
              + R(105, 210, 60, 80, "#f7f6f1") + E(135, 26, 40, 12, GRUEN, stroke="none") + '</svg>')
    with open(os.path.join(ordner, "aussen.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(aussen)
