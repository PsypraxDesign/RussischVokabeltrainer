"""Regale des Supermarkts: zwei Gondeln mit Kopfregalen, offenes Kühlregal an der Nordwand, zwei Tiefkühltruhen.
Maße wie module/supermarket/raum3d_moebel.js (gondel, kuehlregal, truhe) – die Ware der App liegt darauf.
Glasdeckel der Truhen und die Ware selbst zeichnet die App; hier stehen nur Schattenkisten für die Ware (PROXYS)."""
from kit import preisleiste
from raum import Z1
from werkstatt import PROXYS, kiste

GONDELN = ((-3.7, -4.4, 2.6), (-0.7, -4.4, 2.6))            # x, z1, z2
EBENEN = (0.14, 0.5, 0.85, 1.19, 1.51)                      # Oberkante der Fachböden
KUEHL = ((0.36, 0.62), (0.72, 0.5), (1.05, 0.46), (1.36, 0.42), (1.66, 0.38))      # Höhe, Tiefe je Boden
KX1, KX2 = -6.6, 1.4
TRUHEN = ((2.6, 3.7, -3.8, -1.35), (2.6, 3.7, -1.25, 1.2))


def schatten(x1, y1, z1, x2, y2, z2):
    kiste('proxy', x1, y1, z1, x2, y2, z2, r=0, liste=PROXYS)


# ------------------------------------------------------------------ Gondelregal
def gondel(x, z1, z2):
    L = z2 - z1
    zm = (z1 + z2) / 2
    G, M = 'm_gruen', 'messing'
    kiste('dunkel', x - 0.488, 0, z1 + 0.004, x + 0.488, 0.122, z2 - 0.001, r=0)            # zurückgesetzter Sockel
    kiste('m_loch', x - 0.025, 0.12, z1, x + 0.025, 1.872, z2, r=0)
    n = round(L / 1.4)
    for i in range(n + 1):                                                                  # Regalstützen, grün lackiert
        z = z1 + i * L / n
        z = min(max(z, z1 + 0.0185), z2 - 0.0185)
        kiste(G, x - 0.06, 0.121, z - 0.0175, x + 0.06, 1.869, z + 0.0175, r=0.005)
    for y in EBENEN:
        for s in (-1, 1):
            kiste('m_regal', x + s * 0.02, y - 0.025, z1 + 0.001, x + s * 0.5, y, z2 - 0.002, r=0.003)
            preisleiste(x + s * 0.5025, y - 0.012, zm, L - 0.004, 'W' if s < 0 else 'O')
            kiste(M, x + s * 0.497, y - 0.037, z1 + 0.001, x + s * 0.504, y - 0.029, z2 - 0.002, r=0)    # Messingkante unter der Preisleiste
    # Gesims über der Mittelwand: Fries, Messingband, Deckplatte
    kiste(G, x - 0.17, 1.872, z1 + 0.001, x + 0.17, 1.925, z2 - 0.001, r=0.004)
    kiste(M, x - 0.18, 1.905, z1 + 0.002, x + 0.18, 1.916, z2 - 0.002, r=0)
    kiste('m_holz', x - 0.195, 1.923, z1, x + 0.195, 1.945, z2 - 0.003, r=0.007)
    # Abschlusswand im Norden mit Kassette
    kiste(G, x - 0.503, 0.0, z1 - 0.03, x + 0.503, 1.9, z1 - 0.001, r=0.006)
    kiste('m_holz', x - 0.515, 1.9, z1 - 0.042, x + 0.515, 1.93, z1 + 0.012, r=0.008)
    for a, b, c, d in ((-0.4, 0.22, 0.4, 0.232), (-0.4, 1.74, 0.4, 1.752), (-0.4, 0.232, -0.388, 1.74), (0.388, 0.232, 0.4, 1.74)):
        kiste(M, x + a, b, z1 - 0.037, x + c, d, z1 - 0.029, r=0)
    kiste('m_gruen_d', x - 0.388, 0.232, z1 - 0.034, x + 0.388, 1.74, z1 - 0.029, r=0)
    for s in (-1, 1):                                                                       # Ebenenschatten für die Ware
        for i, y in enumerate(EBENEN):
            h = 0.19 if i in (0, 4) else 0.16
            schatten(x + s * 0.13, y + 0.002, z1 + 0.06, x + s * 0.46, y + h, z2 - 0.06)
    kopfregal(x, z2)


def kopfregal(x, z2):
    """Regal an der Südseite der Gondel: Wangen 0,5 m tief, Fachtiefe 0,4, Vorderkante z2 + 0,49."""
    G, M = 'm_gruen', 'messing'
    kiste('dunkel', x - 0.468, 0, z2 + 0.001, x + 0.468, 0.122, z2 + 0.475, r=0)
    kiste('m_loch', x - 0.47, 0.12, z2 + 0.001, x + 0.47, 1.885, z2 + 0.03, r=0)
    for s in (-1, 1):
        kiste(G, x + s * 0.47, 0, z2 + 0.002, x + s * 0.502, 1.9, z2 + 0.5, r=0.008)
        kiste(M, x + s * 0.478, 0.13, z2 + 0.496, x + s * 0.494, 1.87, z2 + 0.505, r=0.003)      # Messingleiste vorn
    for y in EBENEN:
        kiste('m_regal', x - 0.47, y - 0.025, z2 + 0.025, x + 0.47, y, z2 + 0.49, r=0.003)
        preisleiste(x, y - 0.012, z2 + 0.4925, 0.938, 'S')
        h = 0.19 if y in (EBENEN[0], EBENEN[-1]) else 0.16
        schatten(x - 0.43, y + 0.002, z2 + 0.13, x + 0.43, y + h, z2 + 0.45)
    # Kranz: Blende vorn, Messingband, Eichenplatte
    kiste(G, x - 0.502, 1.9, z2 + 0.001, x + 0.502, 1.955, z2 + 0.5, r=0.006)
    kiste(M, x - 0.507, 1.912, z2 + 0.002, x + 0.507, 1.922, z2 + 0.506, r=0)
    kiste('m_holz', x - 0.52, 1.955, z2 - 0.005, x + 0.52, 1.982, z2 + 0.52, r=0.009)


# ------------------------------------------------------------------ Kühlregal
def kuehlregal():
    zw = Z1
    G, M = 'm_gruen', 'messing'
    L = KX2 - KX1
    # Unterbau: helle Wanne, vorn grün mit Kassetten, dunkle Fußleiste, Messingkante
    kiste('dunkel', KX1, 0, zw + 0.01, KX2, 0.11, zw + 0.83, r=0)
    kiste(G, KX1 + 0.001, 0.11, zw + 0.011, KX2 - 0.001, 0.318, zw + 0.85, r=0)
    kiste('m_stahl', KX1 + 0.002, 0.318, zw + 0.012, KX2 - 0.002, 0.34, zw + 0.862, r=0.004)
    kiste(M, KX1, 0.305, zw + 0.85, KX2, 0.318, zw + 0.866, r=0)
    for i in range(16):
        a = KX1 + i * L / 16
        kiste('m_gruen_d', a + 0.06, 0.14, zw + 0.849, a + L / 16 - 0.06, 0.282, zw + 0.856, r=0.003)
    # Rückwand und Haube
    kiste('m_kuehl', KX1, 0.339, zw + 0.008, KX2, 2.01, zw + 0.04, r=0)
    kiste('m_kuehl', KX1, 2.0, zw + 0.009, KX2, 2.05, zw + 0.74, r=0)                       # helle Untersicht
    kiste(G, KX1 + 0.001, 2.025, zw + 0.01, KX2 - 0.001, 2.19, zw + 0.755, r=0.008)
    kiste(M, KX1, 2.03, zw + 0.752, KX2, 2.044, zw + 0.766, r=0)
    kiste(M, KX1, 2.166, zw + 0.752, KX2, 2.176, zw + 0.762, r=0)
    kiste('m_holz', KX1 - 0.02, 2.19, zw + 0.005, KX2 + 0.02, 2.218, zw + 0.785, r=0.009)
    kiste('m_led', KX1 + 0.05, 1.978, zw + 0.635, KX2 - 0.05, 1.999, zw + 0.685, r=0)
    # Trennwände: vorn schräg zurückgesetzt (unten tief, oben bündig mit der Haube)
    for i in range(5):
        x = KX1 + i * L / 4
        rand = i in (0, 4)
        b = 0.028 if rand else 0.018
        mat = G if rand else 'm_kuehl'
        kiste(G, x - b - 0.002, 0.001, zw + 0.014, x + b + 0.002, 0.45, zw + (0.875 if rand else 0.864), r=0.008)
        kiste(mat, x - b + 0.001, 0.449, zw + 0.015, x + b - 0.001, 2.205, zw + (0.77 if rand else 0.70), r=0.008)
        if not rand:
            kiste(G, x - 0.022, 0.452, zw + 0.69, x + 0.022, 2.0, zw + 0.712, r=0.006)
        kiste(M, x - 0.008, 0.46, zw + (0.767 if rand else 0.71), x + 0.008, 2.0, zw + (0.775 if rand else 0.718), r=0)
    for i, (y, t) in enumerate(KUEHL):
        kiste('m_kuehl' if i else 'm_stahl', KX1 + 0.02, y - 0.02, zw + 0.03, KX2 - 0.02, y, zw + 0.05 + t, r=0.003)
        preisleiste((KX1 + KX2) / 2, y - 0.008, zw + 0.0525 + t, L - 0.04, 'S', 0.03)
        if i:
            kiste('m_led', KX1 + 0.05, y - 0.036, zw + t - 0.0125, KX2 - 0.05, y - 0.022, zw + t + 0.0125, r=0)
        h = (0.17, 0.12, 0.11, 0.11, 0.14)[i]
        for e in range(4):
            a = KX1 + e * 2
            schatten(a + 0.09, y + 0.002, zw + 0.09, a + 1.91, y + h, zw + t + 0.01)


# ------------------------------------------------------------------ Tiefkühltruhe
def truhe(x1, x2, z1, z2):
    G, M, I = 'm_gruen', 'messing', 'm_kuehl'
    zm = (z1 + z2) / 2
    kiste('dunkel', x1 + 0.03, 0, z1 + 0.03, x2 - 0.03, 0.102, z2 - 0.03, r=0)
    # Wanne: helle Wände, innen frei ab y 0,39
    kiste(I, x1 + 0.002, 0.1, z1 + 0.002, x2 - 0.002, 0.762, z1 + 0.05, r=0)
    kiste(I, x1 + 0.002, 0.1, z2 - 0.05, x2 - 0.002, 0.762, z2 - 0.002, r=0)
    for a, b in ((x1 + 0.002, x1 + 0.05), (x2 - 0.05, x2 - 0.002)):
        kiste(I, a, 0.101, z1 + 0.049, b, 0.761, z2 - 0.049, r=0)
    kiste(I, x1 + 0.049, 0.36, z1 + 0.049, x2 - 0.049, 0.39, z2 - 0.049, r=0)
    # außen grün lackiert, Messingband, Kassetten
    for a, b in ((x1 - 0.006, x1 + 0.003), (x2 - 0.003, x2 + 0.006)):
        aussen, s = (a, -1) if a < (x1 + x2) / 2 else (b, 1)
        kiste(G, a, 0.11, z1 + 0.012, b, 0.592, z2 - 0.012, r=0)
        kiste(G, a, 0.646, z1 + 0.012, b, 0.757, z2 - 0.012, r=0)
        kiste(M, aussen - s * 0.004, 0.12, z1 + 0.01, aussen + s * 0.004, 0.14, z2 - 0.01, r=0)
        kiste(M, aussen - s * 0.004, 0.7, z1 + 0.01, aussen + s * 0.004, 0.715, z2 - 0.01, r=0)
        for c, d in ((z1 + 0.1, zm - 0.05), (zm + 0.05, z2 - 0.1)):
            kiste('m_gruen_d', aussen - s * 0.002, 0.2, c, aussen + s * 0.006, 0.54, d, r=0.003)
    for a, b in ((z1 - 0.006, z1 + 0.003), (z2 - 0.003, z2 + 0.006)):
        aussen, s = (a, -1) if a < zm else (b, 1)
        kiste(G, x1 + 0.006, 0.111, a, x2 - 0.006, 0.756, b, r=0)
        kiste(M, x1 + 0.004, 0.12, aussen - s * 0.004, x2 - 0.004, 0.14, aussen + s * 0.004, r=0)
        kiste(M, x1 + 0.004, 0.7, aussen - s * 0.004, x2 - 0.004, 0.715, aussen + s * 0.004, r=0)
        kiste('m_gruen_d', x1 + 0.12, 0.2, aussen - s * 0.002, x2 - 0.12, 0.54, aussen + s * 0.006, r=0.003)
    # Rahmen aus Stahl für die Schiebedeckel (Oberkante 0,80)
    quer = ((z1 - 0.008, z1 + 0.06), (zm - 0.03, zm + 0.03), (z2 - 0.06, z2 + 0.008))
    for c, d in quer:
        kiste('m_stahl', x1 - 0.008, 0.76, c, x2 + 0.008, 0.8, d, r=0.008)
    for a, b in ((x1 - 0.008, x1 + 0.06), (x2 - 0.06, x2 + 0.008)):
        kiste('m_stahl', a, 0.761, z1 + 0.059, b, 0.798, zm - 0.029, r=0.006)
        kiste('m_stahl', a, 0.761, zm + 0.029, b, 0.798, z2 - 0.059, r=0.006)
    preisleiste(x1 - 0.0075, 0.62, zm, z2 - z1 - 0.03, 'W')
    preisleiste(x2 + 0.0075, 0.62, zm, z2 - z1 - 0.03, 'O')
    for c, d in ((z1 + 0.12, zm - 0.06), (zm + 0.06, z2 - 0.12)):                            # Schatten der Packungen
        schatten(x1 + 0.13, 0.45, c, x2 - 0.13, 0.5, d)


def bau():
    for g in GONDELN:
        gondel(*g)
    kuehlregal()
    for t in TRUHEN:
        truhe(*t)
