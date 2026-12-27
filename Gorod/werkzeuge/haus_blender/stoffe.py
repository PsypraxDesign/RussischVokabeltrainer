"""Gemeinsame Materialien der Wohnhaus-Räume (Präfix h_), zusätzlich zu ../zug_blender/werkstatt.py alles().
Jedes BENUTZTE Material ist ein Zeichenaufruf (je Raum ≤ 45). Raumeigene Farben legt der Plan mit material(…) selbst an, Präfix = Zimmer."""
from werkstatt import material as m


def alles():
    # Hülle
    m('h_wand', '#efe6d4', 'korn', 0.5, glanz=0.05, rau=0.9)                       # Putz; andere Farbe: im Plan material('sp_wand', …)
    m('h_decke', '#f6f2e8', 'korn', 0.5)
    m('h_lack', '#f4f0e6', glanz=0.4, rau=0.35)                                     # Türen, Fenster, Leisten, Heizung
    m('h_parkett', '#c48f5e', 'parkett', 1.4, glanz=0.5, rau=0.32, laengs=False)
    m('h_dielen', '#c39a68', 'bretter', 1.2, glanz=0.3, rau=0.5, laengs=False)
    m('h_beton', '#b9b5ac', 'beton', 1.6, glanz=0.12, rau=0.8, laengs=False)
    m('h_ziegel', '#ffffff', 'ziegel', 1.0, laengs=False)
    m('h_fliese', '#e6e2d8', 'bodenfliese', 0.8, glanz=0.6, rau=0.25, laengs=False)
    # Holz
    m('h_holz', '#a9744a', 'holz', 0.8, glanz=0.4, rau=0.4)                          # Nussbaum hell
    m('h_holz_dunkel', '#66412a', 'holz', 0.8, glanz=0.45, rau=0.35)
    m('h_eiche', '#d3a76f', 'holz', 0.6, glanz=0.4, rau=0.4)
    m('h_weissholz', '#efe9dc', 'korn', 0.7, glanz=0.35, rau=0.4)                    # weiß lasiert
    m('h_brett', '#c99e69', 'bretter', 1.2, glanz=0.08, rau=0.8)                     # rohes Brett (Dach, Sauna, Kiste)
    m('h_rinde', '#7f5c40', 'holz', 0.3)
    # Stoffe
    for n, f in (('creme', '#efe4cb'), ('blau', '#4f7196'), ('petrol', '#4f8186'), ('rost', '#b0674a'), ('senf', '#d6ab55'), ('rot', '#b23a34'),
                 ('gruen', '#6f8f5c'), ('rosa', '#dba3a0'), ('grau', '#8f9496')):
        m('h_' + n, f, 'gewebe', 0.05)
    m('h_waesche', '#f7f4ec', 'gewebe', 0.08)
    m('h_vorhang', '#c9b48c', 'gewebe', 0.07, doppel=True)
    m('h_frottee', '#e9e2d3', 'frottee', 0.12)
    m('h_fell', '#c98a4e', 'fell', 0.3)
    m('h_leder', '#7a4e32', 'leder', 0.35, glanz=0.4, rau=0.45)
    m('h_korb', '#b98a50', 'gewebe', 0.05)
    m('h_karton', '#c49a68', 'korn', 0.6)
    # Papier, Bücher
    m('h_papier', '#f4efe2'); m('h_buch_rot', '#99382f', glanz=0.2); m('h_buch_blau', '#2f5484', glanz=0.2); m('h_buch_gruen', '#3f6b4c', glanz=0.2); m('h_buch_ocker', '#c18c3a', glanz=0.2)
    # Pflanzen, Erde
    m('h_blatt', '#5a9450', glanz=0.3, rau=0.5, doppel=True); m('h_blatt_dunkel', '#35683c', glanz=0.35, rau=0.45, doppel=True)
    m('h_ton', '#bb6841', glanz=0.12, rau=0.75); m('h_erde', '#5d4430', 'korn', 0.3)
    m('h_gras', '#ffffff', 'gras', 1.6, laengs=False); m('h_pflaster', '#ffffff', 'pflaster', 1.2, laengs=False)
    # Leuchtendes
    m('h_schirm', '#ffe6b8', leuchtet=1.3); m('h_glut', '#ff8a3a', leuchtet=2.0); m('h_schirm_an', '#bfe0ff', leuchtet=1.0)      # Lampe, Glut, Bildschirm
