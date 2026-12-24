"""Materialien der beiden Modeläden (zusätzlich zu ../zug_blender/werkstatt.py). Jedes benutzte Material = ein Zeichenaufruf je Modell.
Stoffe heißen t_<farbe> (Farben wie M.FARBEN in static/raum3d_mode.js), Strick s_<farbe>, Leder l_<farbe>."""
from werkstatt import material as m

FARBEN = dict(rot='#c8302a', blau='#2b5fa8', schwarz='#33333a', weiss='#f4f1ea', gruen='#3f7d4e', grau='#7b818a', braun='#7a4e2d', beige='#d3bc94',
              gelb='#e8bd3c', hellblau='#9cc3e2', rosa='#e7a7b8', violett='#8d7cc3', tuerkis='#2f8f86', beere='#8a2a4c')


def alles():
    for n, f in FARBEN.items():
        m('t_' + n, f, 'gewebe', 0.09, doppel=True)
        m('s_' + n, f, 'strick', 0.12, rau=0.9)
    m('t_tweed', '#8a8d92', 'tweed', 0.22, doppel=True)
    m('t_streif', '#33548a', 'nadel', 0.16, laengs=False, doppel=True)
    m('t_jeans', '#3f6399', 'gewebe', 0.05)
    for n, f in dict(schwarz='#26262b', braun='#6e4124', rot='#b32a2b', beige='#caa87c').items():
        m('l_' + n, f, 'leder', 0.3, glanz=0.55, rau=0.3)
    # Damen: Weiß, Altrosa, Beere, Messing, heller Marmor
    m('d_lack', '#f6efe5', glanz=0.25, rau=0.45)
    m('d_seide', '#e3b9b3', 'tapete', 0.75, glanz=0.12, rau=0.7, laengs=False)
    m('d_nische', '#f0d9d2', 'gewebe', 0.1)
    m('d_boden', '#ffffff', 'platten', 1.4, glanz=0.75, rau=0.14, laengs=False)
    m('d_rose', '#d9a49b', 'marmor', 0.9, glanz=0.75, rau=0.14, laengs=False)
    m('d_samt', '#93305a', 'gewebe', 0.12, glanz=0.12, rau=0.8)
    m('d_samt_d', '#6b1f3d', 'gewebe', 0.12)
    # Herren: Nussholz, Dunkelblau, Messing, Fischgrät
    m('h_nuss', '#7a4b2c', 'holz', 1.0, glanz=0.45, rau=0.35)
    m('h_nuss_d', '#55311c', 'holz', 1.0, glanz=0.5, rau=0.3)
    m('h_eiche', '#c29262', 'holz', 1.0, glanz=0.3, rau=0.4)
    m('h_tapete', '#3f658e', 'tapete', 0.75, glanz=0.08, rau=0.8, laengs=False)
    m('h_boden', '#a9774d', 'fisch', 1.2, glanz=0.6, rau=0.25, laengs=False)
    m('h_leder', '#7c2d23', 'leder', 0.35, glanz=0.5, rau=0.35)
    m('h_leder_d', '#4f1b15', 'leder', 0.35, glanz=0.5, rau=0.35)
    # gemeinsam
    m('k_stuck', '#faf4e8', rau=0.7)
    m('k_stein', '#ecd9b6', 'stein', 2.4, laengs=False)
    m('k_marmor', '#f6f1ea', 'marmor', 0.9, glanz=0.85, rau=0.12, laengs=False)
    m('k_stahl', '#59626b', glanz=0.3, rau=0.5)
    m('k_karton', '#f3e9d6')
    m('k_karton_r', '#e3a9b2')
    m('k_eisen', '#26272b', glanz=0.5, rau=0.35)
    m('k_blatt', '#4c8547', glanz=0.35, rau=0.45, doppel=True)
    m('k_bluete', '#e27f97', doppel=True)
    m('k_leinen', '#e8dcc3', 'gewebe', 0.05)
    m('k_glasur', '#f7f2e8', glanz=0.9, rau=0.12)
    m('k_bilder', '#ffffff', 'bilder', 1.0, glanz=0.12, rau=0.5, laengs=False)
    m('k_kugel', '#ffe8c2', leuchtet=1.5)
    m('k_himmel', '#d9eaf6', leuchtet=1.12)
    m('k_led', '#fff1d8', leuchtet=1.5)
