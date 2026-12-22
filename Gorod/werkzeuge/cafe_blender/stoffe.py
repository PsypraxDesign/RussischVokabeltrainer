"""Materialien des Cafés (zusätzlich zu ../zug_blender/werkstatt.py). Jedes benutzte Material = ein Zeichenaufruf (Raum ≤ 45)."""
from werkstatt import material as m


def alles():
    m('c_tapete', '#43776b', 'tapete', 0.6, glanz=0.08, rau=0.8, laengs=False)      # Flaschengrün, Damast Ton in Ton
    m('c_vert', '#96603c', 'holz', 0.9, glanz=0.5, rau=0.35)                         # dunkle Vertäfelung, Rahmen, Türen
    m('c_vert_d', '#65391f', 'holz', 0.9, glanz=0.5, rau=0.35)
    m('c_decke', '#f3ecdc', 'korn', 0.5, rau=0.9)
    m('c_boden', '#ece6dd', 'schach', 0.6, glanz=0.6, rau=0.28, laengs=False)
    m('c_theke', '#a23e2b', glanz=0.55, rau=0.28)                                    # rote Theke
    m('c_marmor', '#f6f1e8', 'marmor', 0.9, glanz=0.8, rau=0.15, laengs=False)
    m('c_stuhl', '#54301d', glanz=0.7, rau=0.22)                                     # Bugholz, lackiert
    m('c_lack', '#f1e9d8', glanz=0.4, rau=0.35)                                      # Fensterrahmen
    m('c_tuch', '#ece4d2', 'gewebe', 0.06, doppel=True)                              # Tischdecken, Servietten
    m('c_borte', '#ffffff', 'bilder', 1.0, laengs=False, doppel=True)
    m('c_gardine', '#fbf7ec', 'gewebe', 0.05, doppel=True)
    m('c_leder', '#ab3b32', 'leder', 0.35, glanz=0.35, rau=0.45)                     # Sitzbank
    m('c_schirm', '#2c6352', glanz=0.8, rau=0.18, doppel=True)                       # emaillierte Lampen
    m('c_bilder', '#ffffff', 'bilder', 1.0, laengs=False)
    m('c_glasur', '#ffffff', 'bilder', 1.0, glanz=0.9, rau=0.12, laengs=False)       # Gschel
    m('c_blatt', '#4f8a48', glanz=0.35, rau=0.45, doppel=True)
    m('c_ton', '#b9643e', glanz=0.15, rau=0.7)
    m('c_rosa', '#d9503f', doppel=True)                                              # Blüten, Mohn
    m('c_korb', '#b98a50', 'gewebe', 0.05)
    m('c_mantel', '#3f5c7d', 'gewebe', 0.08)
    m('c_silber', '#d5d8dc', metall=True, glanz=1.0, rau=0.18)                       # Besteck
    # Speisen
    m('s_teig', '#e0a14f', 'gebaeck', 0.12, glanz=0.2, rau=0.5)                      # Blini, Croissant, Kuchenrand
    m('s_braun', '#c07a36', 'gebaeck', 0.12, glanz=0.2, rau=0.5)
    m('s_hell', '#f3dfae', 'gebaeck', 0.12)                                          # Quark, Krume, Blätterteig
    m('s_creme', '#fbf4e2', glanz=0.25, rau=0.4)
    m('s_marmelade', '#a11a2b', glanz=0.9, rau=0.12)
    m('s_kaffee', '#3a1d10', glanz=0.8, rau=0.12)
    m('s_saft', '#f39a22', glanz=0.6, rau=0.2)
    m('s_butter', '#f7dc74', glanz=0.35, rau=0.35)
    m('s_zitrone', '#f2d43c', glanz=0.4, rau=0.3)
    m('s_schinken', '#e58f8a', glanz=0.45, rau=0.3)
    m('s_salami', '#a43a31', 'gebaeck', 0.05, glanz=0.45, rau=0.3)
    m('s_gurke', '#8fbf5c', glanz=0.5, rau=0.3)
    m('s_apfel', '#ebc46a', glanz=0.7, rau=0.2)
