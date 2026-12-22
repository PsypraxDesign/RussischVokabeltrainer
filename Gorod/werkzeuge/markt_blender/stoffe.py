"""Materialien des Supermarkts (zusätzlich zu ../zug_blender/werkstatt.py: messing, chrom, dunkel, weiss, porzellan, rot, papier …).
Look: Gastronom im GUM – Creme, tiefes Grün, Eiche, Messing, Marmor. Jedes Material je Modell = ein Zeichenaufruf (≤ 22 je Modell)."""
from werkstatt import material as m


def alles():
    # Raum
    m('m_boden', '#f2ece0', 'cabochon', 1.2, glanz=0.65, rau=0.2, laengs=False)      # helle Steinplatten mit grünen Einlegern
    m('m_wand', '#f3ead6', 'korn', 0.6, rau=0.9)                                     # Putz, cremefarben
    m('m_stuck', '#fbf6ea', rau=0.7)                                                 # Stuck, Decke
    m('m_kachel', '#fbfaf5', 'metro', 0.6, glanz=0.9, rau=0.12, laengs=False)        # Metrofliesen
    m('m_marmor', '#f6f1e8', 'marmor', 0.9, glanz=0.8, rau=0.15, laengs=False)
    # Möbel
    m('m_gruen', '#2f6b4f', glanz=0.5, rau=0.3)                                      # Lack, Schriftband, Regalrahmen
    m('m_gruen_d', '#1f4a37', glanz=0.5, rau=0.3)
    m('m_holz', '#c08a52', 'holz', 0.9, glanz=0.25, rau=0.45)                        # Eiche
    m('m_holz_d', '#6a4026', 'holz', 0.9, glanz=0.4, rau=0.35)                       # dunkles Holz
    m('m_regal', '#f1ede2', glanz=0.3, rau=0.45)                                     # Fachböden
    m('m_loch', '#efeadd', 'loch', 0.32, rau=0.7, laengs=False)                      # Lochrückwand
    m('m_kuehl', '#f4f8fa', glanz=0.45, rau=0.3)                                     # Kühlmöbel innen
    m('m_stahl', '#c9ccd0', 'korn', 0.3, metall=True, glanz=0.8, rau=0.35)           # gebürsteter Stahl
    m('m_rot', '#a8342a', glanz=0.55, rau=0.28)
    m('m_korb', '#b98a50', 'gewebe', 0.05)
    m('m_leder', '#3c2a20', 'leder', 0.35, glanz=0.35, rau=0.45)
    m('m_blatt', '#4f8a48', glanz=0.35, rau=0.45, doppel=True)
    m('m_ton', '#b9643e', glanz=0.15, rau=0.7)
    # Bilder
    m('m_bilder', '#ffffff', 'bilder', 1.0, glanz=0.15, rau=0.5, laengs=False)       # Schilder, Plakate (atlas.json)
    m('m_preise', '#ffffff', 'preise', 1.0, laengs=False)                            # Preisleiste: u läuft 1× je 1,92 m, v 0 … 1 über die Höhe
    # Leuchtendes
    m('m_kugel', '#ffe9c4', leuchtet=1.5)                                            # Milchglaskugeln
    m('m_led', '#f4faff', leuchtet=1.7)                                              # Lichtleisten der Kühlmöbel
