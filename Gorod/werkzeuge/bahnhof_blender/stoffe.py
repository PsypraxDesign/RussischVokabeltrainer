"""Materialien des Bahnhofs (zusätzlich zu denen aus ../zug_blender/werkstatt.py: holz, holz_dunkel, messing, stahl, chrom, dunkel …).
Jedes benutzte Material kostet je Modell einen Zeichenaufruf – erst hier suchen, dann erst eigene anlegen."""
from werkstatt import material as m


def alles():
    # Halle
    m('putz', '#f4ead6', 'korn', 0.6, glanz=0.0)                           # Wandflächen, warmes Creme
    m('stuck', '#f8f2e4', glanz=0.1, rau=0.8)                               # Gesimse, Pilaster, Kapitelle, Kassetten
    m('band', '#1f4e47', glanz=0.35, rau=0.5)                               # dunkelgrünes Band, Hausfarbe des Bahnhofs
    m('gold', '#d9b25a', metall=True, glanz=0.8, rau=0.35)                  # vergoldete Leisten
    m('marmor', '#e9dcc2', 'marmor', 1.3, glanz=0.7, rau=0.2)               # Sockel, Säulenfüße, Torrahmen, Thekenplatten
    m('marmor_rot', '#a5624e', 'marmor', 1.3, glanz=0.8, rau=0.15)          # rötlicher Marmor: Säulenschäfte
    m('marmor_dunkel', '#4b4a48', 'marmor', 1.0, glanz=0.8, rau=0.15)       # Fußleisten
    m('boden', '#ffffff', 'boden', 2.4, glanz=0.75, rau=0.18, laengs=False)  # Hallenboden mit Muster (Kachel 2,4 m)
    m('eiche', '#b5794a', 'holz', 1.2, glanz=0.55, rau=0.35)                # Kasse, Kiosk, Bänke
    m('eiche_dunkel', '#7a4a2c', 'holz', 1.2, glanz=0.65, rau=0.3)          # Rahmen, Leisten
    m('gusseisen', '#26302e', glanz=0.5, rau=0.45)                          # Bankfüße, Geländer
    m('glas_matt', '#b9d6dc', glanz=0.9, rau=0.1)                           # undurchsichtiges Türglas
    m('glas_dunkel', '#2f434d', glanz=1.0, rau=0.06)                        # Fenster von außen gesehen
    m('lampenglas', '#fff0cf', leuchtet=2.4)                                # Kugeln der Leuchter und Laternen
    m('blatt', '#4d8a50', glanz=0.3, rau=0.5, doppel=True)                  # Pflanzen
    m('terrakotta', '#b5694a', glanz=0.1, rau=0.8)
    # Bahnsteig
    m('platten', '#dcd5c7', 'platten', 2.0, glanz=0.12, rau=0.6, laengs=False)   # Betonplatten (Kachel 2 m)
    m('beton', '#a39d92', 'platten', 5.0, laengs=False)
    m('warngelb', '#eeb92f', glanz=0.2, rau=0.6)                            # Leitstreifen an der Kante
    m('fassade', '#ecd9ae', 'korn', 0.8)                                    # gelblicher Außenputz
    m('eisen_gruen', '#3a7466', glanz=0.5, rau=0.4)                         # Dachstützen, Träger, Laternen
    m('dachblech', '#dde0e0', glanz=0.15, rau=0.6)                          # Dachuntersicht
    m('schotter', '#b3aa9c', 'schotter', 1.6, laengs=False)
    m('schwelle', '#6e5c4a', 'holz', 1.0)
    m('schiene', '#b4aca2', metall=True, glanz=0.8, rau=0.35)
    # Zug von außen
    m('lack_gruen', '#3f7a5c', 'korn', 0.5, glanz=0.7, rau=0.25)            # Wagenkasten
    m('lack_gelb', '#e8b83c', glanz=0.6, rau=0.3)                           # Streifen
    m('lack_rot', '#b5392d', 'korn', 0.5, glanz=0.75, rau=0.2)              # Lok
    m('lack_creme', '#eee3c8', glanz=0.6, rau=0.3)
    m('dach_grau', '#a3a8aa', glanz=0.25, rau=0.6)
    m('fahrwerk', '#504d49', glanz=0.2, rau=0.7)                            # Drehgestelle, Schürzen, Puffer
    m('koffer_blau', '#3a6fa8', glanz=0.5, rau=0.35)
    m('gardine', '#efe4cd', 'gewebe', 0.05)


def nur_schatten(*bauer):
    """Baut Teile eines anderen Modells mit: Sie werfen Schatten und Licht zurück, werden aber nicht ausgegeben."""
    import werkstatt as w
    for b in bauer:
        n = len(w.TEILE)
        b()
        w.PROXYS.extend(w.TEILE[n:]); del w.TEILE[n:]


HIMMEL = (0.62, 0.74, 0.92)          # Himmelslicht, das in die Halle fällt
DRAUSSEN = (1.5, 1.68, 1.95)        # Himmelslicht für Bahnsteig und Zug (unter dem Dach wird es sonst zu dunkel)


def vormittag():
    """Sonne im Südosten, flach: Sie scheint am Ostende neben der Halle unter das Dach, auf Lok und Bahnsteig."""
    import werkstatt as w
    w.flaechenlicht(0, 4.1, -3.2, 38, 4.5, (0, -1, 0), 240, (1.0, 0.97, 0.92))      # Aufhellung unter dem Dach
    w.sonne((-0.62, -0.46, -0.62), 8.0, (1.0, 0.90, 0.74))


def hallenwand():
    """Steht beim Backen von Bahnsteig und Zug für die ganze Halle (hält Sonne und Himmel im Süden ab)."""
    import werkstatt as w
    w.kiste('putz', -12.6, -1, 0.6, 12.6, 7, 0.9, r=0)
