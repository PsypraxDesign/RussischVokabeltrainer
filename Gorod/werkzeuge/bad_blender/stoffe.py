"""Materialien des Bades (zusätzlich zu denen aus ../zug_blender/werkstatt.py: chrom, stahl, porzellan, glas, weiss, dunkel, rot, gelb,
messing, holz …). Jedes benutzte Material kostet einen Zeichenaufruf – erst hier suchen, dann erst eigene anlegen (Bad gesamt ≤ 45).
Bilder des Bades: korn, holz, gewebe, frottee, wandfliese, bodenfliese (texturen.py)."""
from werkstatt import material as m


def alles():
    # Hülle
    m('b_wand', '#eef0ea', 'korn', 0.5, glanz=0.05, rau=0.9)               # hellgrau-grüner Putz über den Fliesen
    m('b_decke', '#f6f6f2', 'korn', 0.5, glanz=0.0, rau=0.9)
    m('b_wandfliese', '#ffffff', 'wandfliese', 0.6, glanz=0.8, rau=0.15, laengs=False)    # 20-cm-Fliesen, Meeresgrün-Weiß, Bild 0,6 m
    m('b_bodenfliese', '#ffffff', 'bodenfliese', 0.6, glanz=0.5, rau=0.3, laengs=False)   # 30-cm-Steinzeug, warmgrau
    m('b_borte', '#2f7f86', glanz=0.8, rau=0.15)                          # dunkles Meeresgrün: Bordüre, Akzente
    m('b_lack', '#f7f6f1', glanz=0.45, rau=0.35)                          # weißer Lack: Fenster, Tür, Zarge
    m('b_milchglas', '#eef3f5', leuchtet=1.4)                             # satiniertes Fenster (Tageslicht dahinter)
    # Sanitär und Möbel
    m('b_keramik', '#fbfbf8', glanz=0.9, rau=0.1)                         # Wanne, Becken, WC, Duschtasse
    m('b_eiche', '#c49a6c', 'holz', 0.4, glanz=0.35, rau=0.45)            # Waschtisch-Unterschrank, Wannenbrett, Regal
    m('b_stein', '#e6e2da', 'korn', 0.4, glanz=0.7, rau=0.2)              # Waschtischplatte (heller Stein)
    m('b_spiegel', '#d6dde0', metall=True, glanz=1.0, rau=0.03)           # Spiegel (spiegelt über das Rundumbild)
    m('b_duschglas', '#dceaee', glanz=1.0, rau=0.05)                      # Glaswand der Dusche
    m('b_lampe', '#fff6e4', leuchtet=2.4)                                 # Deckenleuchte, Lichtleiste über dem Spiegel
    # Textiles
    m('b_frottee_weiss', '#f4f1ea', 'frottee', 0.12)                      # Handtücher, Bademantel
    m('b_frottee_blau', '#3f78a8', 'frottee', 0.12)                       # Handtücher (er), Badematte
    m('b_frottee_rosa', '#d98f9c', 'frottee', 0.12)                       # Handtücher (sie), Hausschuhe
    m('b_korb', '#c8a36a', 'gewebe', 0.06)                                # Wäschekorb (Weide)


# Tageslicht hinter dem Milchglas
HIMMEL = (0.86, 0.92, 1.0)
