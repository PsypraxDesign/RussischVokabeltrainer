"""Materialien des Wohnzimmers (zusätzlich zu ../zug_blender/werkstatt.py). Jedes benutzte Material = ein Zeichenaufruf (gesamt ≤ 45)."""
from werkstatt import material as m


def alles():
    # Hülle
    m('w_tapete', '#e9d6ae', 'tapete', 0.6, glanz=0.08, rau=0.8, laengs=False)      # warmes Ocker, Damast Ton in Ton
    m('w_tapete_tv', '#3f7076', 'tapete', 0.6, glanz=0.08, rau=0.8, laengs=False)    # Petrol: Wand hinter dem Fernseher
    m('w_decke', '#f4efe3', 'korn', 0.5, glanz=0.0, rau=0.9)
    m('w_lack', '#f3eee2', glanz=0.4, rau=0.35)                                      # Vertäfelung, Tür, Fenster, Leisten
    m('w_parkett', '#c08a58', 'parkett', 1.4, glanz=0.55, rau=0.3, laengs=False)
    # Möbel
    m('w_nuss', '#8c6244', 'holz', 0.8, glanz=0.45, rau=0.35)                         # Nussbaum
    m('w_nuss_dunkel', '#5a3823', 'holz', 0.8, glanz=0.45, rau=0.35)
    m('w_eiche', '#cf9f68', 'holz', 0.6, glanz=0.45, rau=0.35)
    m('w_klavier', '#17161a', glanz=1.0, rau=0.08)                                   # schwarzer Klavierlack
    m('w_bilder', '#ffffff', 'bilder', 1.0, laengs=False)                            # Maltafel (atlas.json), matt
    m('w_glasur', '#ffffff', 'bilder', 1.0, glanz=0.9, rau=0.12, laengs=False)       # dieselbe Tafel, glänzend: Matrjoschka, Gschel, Globus
    # Stoffe
    m('w_petrol', '#4f8186', 'gewebe', 0.05)                                         # Sofa
    m('w_rost', '#b0674a', 'gewebe', 0.05)                                           # Sessel
    m('w_senf', '#d6ab55', 'gewebe', 0.05)                                           # Kissen
    m('w_creme', '#efe4cb', 'gewebe', 0.05)                                          # Kissen, Fransen, Kerzen
    m('w_plaid', '#9c423c', 'gewebe', 0.09)                                          # Wolldecke
    m('w_vorhang', '#b4683f', 'gewebe', 0.07, doppel=True)                           # schwere Vorhänge
    # Kamin
    m('w_putz', '#efe7d6', 'korn', 0.5, glanz=0.05, rau=0.9)
    m('w_schamott', '#6b4636', 'korn', 0.3, glanz=0.0, rau=1.0)                       # Feuerraum, Vorplatte
    m('w_rinde', '#8a6242', 'holz', 0.3)                                             # Holzscheite
    m('w_fell', '#e8984a', 'fell', 0.3)                                              # Kater
    m('w_korb', '#b98a50', 'gewebe', 0.05)
    m('w_blatt', '#4f8a48', glanz=0.35, rau=0.45, doppel=True)                       # Pflanzen
    m('w_ton', '#b9643e', glanz=0.15, rau=0.7)
    # Leuchtendes
    m('w_schirm', '#ffe2ac', leuchtet=1.25)                                          # Lampenschirme
    m('w_flamme', '#ffd27a', leuchtet=2.4)                                           # Kerzenflammen, Glut
