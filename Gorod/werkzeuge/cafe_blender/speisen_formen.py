"""Formen der Speisen und Getränke: für die Kuchenauslage (cafe.py) und für das, was die Kellnerin auf den Tisch bringt (speisen.py).
Jede Funktion baut bei (x, y, z), y = Standfläche."""
import math

from kit import blatt, dreh_bild, gruppe, keil, rohr, scheibe, schlauch
from werkstatt import dreh, kiste, kugel, teeglas, zylinder


def _fladen(mat, x, y, z, r, h, saat, seg=24):
    """Unregelmäßig runder Pfannkuchen."""
    import bmesh
    from werkstatt import fertig
    bm = bmesh.new()
    f = lambda i, q: q * r * (1 + 0.035 * math.sin(3 * i * 2 * math.pi / seg + saat) + 0.02 * math.sin(7 * i * 2 * math.pi / seg + 2 * saat))
    ringe = [[bm.verts.new((x + f(i, q) * math.sin(2 * math.pi * i / seg), y + d * h, z + f(i, q) * math.cos(2 * math.pi * i / seg))) for i in range(seg)] for q, d in ((0.96, 0), (1.0, 0.4), (0.98, 0.85), (0.9, 1.0))]
    for a, b in zip(ringe, ringe[1:]):
        for i in range(seg):
            bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
    bm.faces.new(ringe[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return fertig(bm, mat, scharf=70)


def beeren(x, y, z, orte, mat='s_marmelade', r=0.008):
    for dx, dz in orte:
        kugel(mat, r, x + dx, y + r * 0.8, z + dz, seg=8, ringe=6)


# ---------------------------------------------------------------- Auslage
def torte_rund(x, y, z, q=1.0):
    """Napoleon im Ganzen: Blätterteig und Creme in Lagen."""
    r, h = 0.13 * q, 0.0
    for i in range(5):
        dreh('s_teig', [(r, h), (r + 0.002, h + 0.004), (r, h + 0.009)], x, y, z, 20); dreh('s_creme', [(r - 0.003, h + 0.009), (r - 0.003, h + 0.018)], x, y, z, 20); h += 0.018
    dreh('s_hell', [(r + 0.001, h), (r, h + 0.004), (r * 0.96, h + 0.006), (0, h + 0.006)], x, y, z, 20)


def pirog_rund(x, y, z, q=1.0):
    r = 0.135 * q
    dreh('s_braun', [(r * 0.88, 0), (r, 0.035), (r * 1.02, 0.042), (r * 0.95, 0.044), (r * 0.9, 0.034)], x, y, z, 20); dreh('s_apfel', [(r * 0.91, 0.034), (0, 0.038)], x, y, z, 20)
    for i in range(-2, 3):
        l = math.sqrt(max(0.0, (r * 0.93) ** 2 - (i * 0.048 * q) ** 2)); schlauch('s_teig', [(x - l, y + 0.038, z + i * 0.048 * q, 0.007), (x, y + 0.043, z + i * 0.048 * q, 0.008), (x + l, y + 0.038, z + i * 0.048 * q, 0.007)], seg=6, flach=0.6)
        schlauch('s_teig', [(x + i * 0.048 * q, y + 0.041, z - l, 0.007), (x + i * 0.048 * q, y + 0.0475, z, 0.008), (x + i * 0.048 * q, y + 0.041, z + l, 0.007)], seg=6, flach=0.6)


def beerentorte(x, y, z, q=1.0):
    r = 0.125 * q
    dreh('s_teig', [(r, 0), (r, 0.028)], x, y, z, 20); dreh('s_creme', [(r + 0.002, 0.028), (r + 0.004, 0.034), (r + 0.002, 0.058), (r * 0.95, 0.064), (0, 0.064)], x, y, z, 20)
    for i in range(10):
        a = i * math.pi / 5; kugel('s_creme', 0.017, x + r * 0.82 * math.sin(a), y + 0.07, z + r * 0.82 * math.cos(a), seg=8, ringe=5); kugel('s_marmelade', 0.011, x + r * 0.82 * math.sin(a), y + 0.09, z + r * 0.82 * math.cos(a), seg=8, ringe=5)
    dreh('s_marmelade', [(r * 0.62, 0.064), (r * 0.6, 0.068), (0, 0.069)], x, y, z, 22)


def pirozhnoe(x, y, z, i=0, q=1.0):
    dreh('s_teig', [(0.03 * q, 0), (0.042 * q, 0.022 * q), (0.039 * q, 0.024 * q)], x, y, z, 14); dreh('s_creme', [(0.039 * q, 0.022 * q), (0.034 * q, 0.034 * q), (0.018 * q, 0.05 * q), (0, 0.058 * q)], x, y, z, 12)
    kugel('s_marmelade' if i % 2 == 0 else 's_kaffee', 0.012 * q, x, y + 0.062 * q, z, seg=8, ringe=6)


def bulochka(x, y, z, q=1.0):
    dreh('s_teig', [(0.045 * q, 0), (0.06 * q, 0.014 * q), (0.055 * q, 0.035 * q), (0.03 * q, 0.05 * q), (0, 0.054 * q)], x, y, z, 16)
    for a in range(9):
        kugel('s_hell', 0.004 * q, x + 0.026 * q * math.sin(a * 2.4), y + (0.05 - 0.002 * (a % 3)) * q, z + 0.026 * q * math.cos(a * 2.4), seg=5, ringe=3)


# ---------------------------------------------------------------- Getränke
def _tasse(x, y, z, q, inhalt):
    import t_theke
    t_theke.tasse(x, y, z, q, inhalt)


def chai(x, y, z):
    scheibe('tellerrand', x, y, z, 0.075, seg=24); teeglas(x, y + 0.008, z, 20); dreh('tee', [(0.0301, 0.1086), (0, 0.1089)], x, y, z, 16)
    with gruppe((x, y + 0.118, z - 0.028), 62, 'x'):                    # Zitronenscheibe am Glasrand
        zylinder('s_zitrone', 0.021, 0.004, x, y + 0.112, z - 0.028, 16)
    kiste('weiss', x - 0.055, y + 0.012, z + 0.03, x - 0.041, y + 0.022, z + 0.044, r=0.001); kiste('weiss', x - 0.05, y + 0.012, z + 0.047, x - 0.036, y + 0.022, z + 0.061, r=0.001)


def _loeffelchen(x, y, z):
    schlauch('c_silber', [(x + 0.055, y + 0.016, z + 0.045, 0.0035), (x + 0.02, y + 0.013, z + 0.052, 0.002), (x - 0.01, y + 0.012, z + 0.056, 0.002)], seg=6, flach=0.6); kugel('c_silber', 0.01, x - 0.02, y + 0.014, z + 0.057, 0.35, seg=10, ringe=5)


def kofe(x, y, z):
    _tasse(x, y, z, 1.0, 's_kaffee'); _loeffelchen(x, y, z)


def kapuchino(x, y, z):
    q = 1.28; _tasse(x, y, z, q, 's_braun'); h = y + 0.0635 * q
    dreh('s_creme', [(0.03, 0), (0.028, 0.004), (0, 0.006)], x, h, z, 20)
    for i in range(12):                                                 # Kakaoherz auf dem Schaum
        t = i * math.pi / 6; kugel('s_kaffee', 0.0028, x + 0.013 * math.sin(t) ** 3, h + 0.0055, z - 0.0009 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t)), 0.4, seg=6, ringe=4)
    _loeffelchen(x, y, z + 0.018)


def _glas(x, y, z, r, h, voll, mat):
    if voll:
        dreh(mat, [(r * 0.8, 0.008), (r * (0.8 + 0.2 * voll) * 0.985, h * voll), (0, h * voll)], x, y, z, 18)
        dreh('glas', [(r * 0.82, 0), (r * 0.84, 0.007)], x, y, z, 18); dreh('glas', [(r * (0.8 + 0.2 * voll), h * voll), (r, h), (r * 0.95, h), (r * (0.78 + 0.2 * voll), h * voll + 0.001)], x, y, z, 18, offen=True)


def sok(x, y, z):
    _glas(x, y, z, 0.036, 0.135, 0.86, 's_saft')
    rohr('c_theke', [(x - 0.006, y + 0.03, z), (x + 0.012, y + 0.15, z - 0.006), (x + 0.045, y + 0.175, z - 0.012)], 0.0035, seg=6, rund=0.01)
    with gruppe((x - 0.033, y + 0.132, z), 90, 'x'):
        zylinder('s_saft', 0.024, 0.005, x - 0.033, y + 0.13, z, 16); zylinder('s_hell', 0.0205, 0.0084, x - 0.033, y + 0.1283, z, 16)


def _wasser(x, y, z, mat, deckel, blasen):
    fx = x + 0.06
    dreh(mat, [(0.03, 0), (0.033, 0.006), (0.033, 0.12), (0.027, 0.15), (0.013, 0.185), (0.0125, 0.215)], fx, y, z - 0.03, 18, scharf=50); dreh(deckel, [(0.015, 0.212), (0.0155, 0.214), (0.0155, 0.229), (0, 0.231)], fx, y, z - 0.03, 14)
    dreh('weiss', [(0.0333, 0.03), (0.0338, 0.031), (0.0338, 0.095), (0.0333, 0.096)], fx, y, z - 0.03, 18); dreh(deckel, [(0.0344, 0.05), (0.0349, 0.051), (0.0349, 0.066), (0.0344, 0.067)], fx, y, z - 0.03, 18)
    gx = x - 0.03
    _glas(gx, y, z + 0.02, 0.033, 0.105, 0.72, 'scheibe_wasser')
    if blasen:
        for i in range(16):
            a = i * 2.4; h = 0.012 + 0.0042 * i; r = 0.0272 + 0.0058 * h / 0.105
            kugel('weiss', 0.0024 + 0.0006 * (i % 3), gx + r * math.sin(a), y + h, z + 0.02 + r * math.cos(a), seg=6, ringe=4)
        for i in range(9):
            a = i * 2.1; kugel('weiss', 0.003, gx + 0.019 * math.sin(a), y + 0.0765, z + 0.02 + 0.019 * math.cos(a), seg=6, ringe=4)


def voda_gaz(x, y, z):
    _wasser(x, y, z, 'glas_blau', 'buch_blau', True)


def voda(x, y, z):
    _wasser(x, y, z, 'glas_gruen', 'c_schirm', False)


# ---------------------------------------------------------------- Essen (steht auf dem Teller vor dem Gast)
def bliny(x, y, z):
    for i in range(6):
        _fladen('s_teig' if i % 2 else 's_braun', x + 0.003 * math.sin(i * 2.2) - 0.006, y + i * 0.0068, z + 0.003 * math.cos(i * 2.2) - 0.006, 0.086, 0.0066, i * 1.3)
    h = y + 0.041
    with gruppe((x, h, z), -20):
        keil('s_teig', 0.08, 80, h, h + 0.006, x - 0.012, z - 0.045, 0, seg=8); keil('s_braun', 0.076, 74, h + 0.006, h + 0.012, x - 0.012, z - 0.043, 3, seg=8)
    dreh('s_creme', [(0.024, 0), (0.026, 0.007), (0.016, 0.016), (0, 0.022)], x + 0.004, h + 0.011, z - 0.004, 14)
    beeren(x, h + 0.008, z, ((-0.035, 0.02), (0.038, 0.016), (0.045, -0.012), (-0.045, -0.006), (0.024, 0.038), (-0.018, 0.043)))
    blatt(x + 0.01, h + 0.028, z - 0.004, 60, 0.024, 0.012, 0.6, 0.6, mat='c_blatt', teile=3); blatt(x + 0.006, h + 0.028, z - 0.004, -40, 0.022, 0.012, 0.6, 0.6, mat='c_blatt', teile=3)


def syrniki(x, y, z):
    for i, (dx, dz, h) in enumerate(((-0.042, 0.022, 0), (0.042, 0.022, 0), (0.0, -0.044, 0), (0.0, 0.002, 0.022))):
        dreh('s_braun', [(0.032, 0), (0.0385, 0.003)], x + dx, y + h, z + dz, 20); dreh('s_hell', [(0.0385, 0.003), (0.0405, 0.011), (0.0385, 0.019)], x + dx, y + h, z + dz, 20); dreh('s_braun', [(0.0385, 0.019), (0.032, 0.0225), (0, 0.023)], x + dx, y + h, z + dz, 20)
    dreh('s_marmelade', [(0.024, 0.044), (0.022, 0.05), (0, 0.053)], x, y, z + 0.002, 16)
    for a in (0.5, 2.2, 4.1):
        schlauch('s_marmelade', [(x + 0.018 * math.sin(a), y + 0.047, z + 0.002 + 0.018 * math.cos(a), 0.007), (x + 0.039 * math.sin(a), y + 0.042, z + 0.002 + 0.039 * math.cos(a), 0.006), (x + 0.043 * math.sin(a), y + 0.028, z + 0.002 + 0.043 * math.cos(a), 0.006)], seg=7)
    beeren(x, y, z, ((0.07, -0.04), (0.08, -0.025), (-0.075, -0.035)), r=0.009)


def kruassan(x, y, z, q=1.3, grad=0):
    """Hörnchen, Öffnung nach Süden: geschichtete Wülste, in der Mitte dick."""
    with gruppe((x, y, z), grad):
        n = 7
        for i in range(n):
            t = (i - (n - 1) / 2) / ((n - 1) / 2); a = t * 1.45; R = 0.052 * q; r = (0.031 - 0.02 * abs(t) ** 1.4) * q
            X, Z = x + R * math.sin(a), z - R * math.cos(a) + 0.018 * q; dx, dz = math.cos(a), math.sin(a); l = 0.0165 * q
            schlauch('s_braun' if i % 2 else 's_teig', [(X - dx * l, y + r * 0.86, Z - dz * l, r * 0.72), (X - dx * l * 0.4, y + r * 0.92, Z - dz * l * 0.4, r * 1.0), (X + dx * l * 0.5, y + r * 0.92, Z + dz * l * 0.5, r * 0.97), (X + dx * l, y + r * 0.86, Z + dz * l, r * 0.72)], seg=12, flach=0.9)


def _brot(x, y, z):
    """Zwei Scheiben mit gewölbter Oberkante, etwas versetzt."""
    orte = ((x - 0.044, y, z + 0.004, 12), (x + 0.045, y, z - 0.004, -8))
    for X, Y, Z, g in orte:
        with gruppe((X, Y, Z), g):
            kiste('s_braun', X - 0.041, Y, Z - 0.056, X + 0.041, Y + 0.0145, Z + 0.056, r=0.006, seg=2); kiste('s_hell', X - 0.0365, Y + 0.006, Z - 0.0515, X + 0.0365, Y + 0.0158, Z + 0.0515, r=0.003)
            kiste('s_butter', X - 0.034, Y + 0.0155, Z - 0.048, X + 0.034, Y + 0.0172, Z + 0.048, r=0.001)
    return orte


def buterbrod_vetchina(x, y, z):
    for X, Y, Z, g in _brot(x, y, z):
        for i in range(3):
            schlauch('s_schinken', [(X - 0.036, Y + 0.02 + 0.002 * i, Z - 0.034 + i * 0.03, 0.013), (X - 0.012, Y + 0.026, Z - 0.03 + i * 0.03, 0.016), (X + 0.014, Y + 0.0225, Z - 0.036 + i * 0.03, 0.016), (X + 0.037, Y + 0.022, Z - 0.03 + i * 0.03, 0.012)], seg=8, flach=0.45)
        for i in range(2):
            zylinder('s_gurke', 0.0155, 0.004, X - 0.01 + i * 0.022, Y + 0.0315, Z - 0.014 + i * 0.024, 14)
        blatt(X - 0.02, Y + 0.03, Z + 0.03, 200, 0.03, 0.014, 0.5, 0.5, mat='c_blatt', teile=3)


def buterbrod_salyami(x, y, z):
    for X, Y, Z, g in _brot(x, y, z):
        for i, (dx, dz) in enumerate(((-0.014, -0.033), (0.016, -0.012), (-0.014, 0.012), (0.014, 0.034))):
            with gruppe((X + dx, Y + 0.019, Z + dz), 5, 'x'):
                zylinder('s_salami', 0.0235, 0.0032, X + dx, Y + 0.018 + 0.002 * i, Z + dz, 18)
            for j in range(5):
                kugel('s_hell', 0.0024, X + dx + 0.013 * math.sin(j * 1.3), Y + 0.0212 + 0.002 * i, Z + dz + 0.013 * math.cos(j * 1.3), 0.4, seg=5, ringe=3)
        zylinder('s_gurke', 0.0145, 0.004, X, Y + 0.0285, Z, 14); blatt(X + 0.008, Y + 0.03, Z + 0.002, 120, 0.028, 0.014, 0.5, 0.5, mat='c_blatt', teile=3)


def pirog(x, y, z):
    a, b = x, z - 0.075
    keil('s_braun', 0.15, 46, y, y + 0.012, a, b); keil('s_apfel', 0.142, 45, y + 0.012, y + 0.036, a, b); keil('s_teig', 0.152, 46.6, y + 0.0015, y + 0.042, a, b, r1=0.139)
    for i in range(5):
        w = math.radians(-17 + 8.5 * i); schlauch('s_apfel', [(a + 0.05 * math.sin(w), y + 0.038, b + 0.05 * math.cos(w), 0.006), (a + 0.09 * math.sin(w), y + 0.043, b + 0.09 * math.cos(w), 0.009), (a + 0.128 * math.sin(w), y + 0.038, b + 0.128 * math.cos(w), 0.006)], seg=7, flach=0.6)
    for r in (0.055, 0.095, 0.13):
        w = 0.39; schlauch('s_teig', [(a + r * math.sin(-w), y + 0.044, b + r * math.cos(-w), 0.0045), (a, y + 0.049, b + r, 0.005), (a + r * math.sin(w), y + 0.044, b + r * math.cos(w), 0.0045)], seg=6)
    blatt(x + 0.075, y + 0.002, z - 0.01, 20, 0.035, 0.018, 0.4, 0.3, mat='c_blatt', teile=3); beeren(x, y, z, ((0.07, 0.03), (0.082, 0.018)))


def tort(x, y, z, q=1.0, extra=1):
    """Stück „Napoleon“: sechs Lagen Blätterteig mit Creme, obenauf Krümel."""
    a, b, h = x, z - 0.07 * q, y
    for i in range(6):
        keil('s_teig' if i % 2 else 's_braun', 0.142 * q, 44, h, h + 0.0055 * q, a, b); h += 0.0055 * q
        keil('s_creme', 0.139 * q, 43, h, h + 0.0075 * q, a, b); h += 0.0075 * q
    keil('s_hell', 0.142 * q, 44, h, h + 0.003 * q, a, b); h += 0.003 * q
    for i in range(26):
        r = (0.03 + 0.1 * ((i * 0.618) % 1)) * q; w = math.radians(((i * 0.7549) % 1 - 0.5) * 36); kiste('s_teig', a + r * math.sin(w) - 0.003 * q, h - 0.001, b + r * math.cos(w) - 0.002 * q, a + r * math.sin(w) + 0.003 * q, h + 0.0025 * q, b + r * math.cos(w) + 0.002 * q, r=0)
    if extra:
        beeren(x, y, z, ((0.075, 0.0), (0.085, 0.016), (0.07, 0.022))); blatt(x + 0.075, y + 0.002, z - 0.005, 160, 0.032, 0.016, 0.4, 0.3, mat='c_blatt', teile=3)


# ---------------------------------------------------------------- Dazu
def maslo(x, y, z):
    scheibe('tellerrand', x, y, z, 0.058, seg=22)
    with gruppe((x, y, z), 20):
        kiste('s_butter', x - 0.026, y + 0.0085, z - 0.015, x + 0.018, y + 0.03, z + 0.015, r=0.002); kiste('s_butter', x + 0.0205, y + 0.0085, z - 0.015, x + 0.0255, y + 0.029, z + 0.015, r=0.0015)


def dzhem(x, y, z):
    dreh('s_marmelade', [(0.026, 0.002), (0.0295, 0.007), (0.0295, 0.04), (0.026, 0.047)], x, y, z, 18); dreh('glas', [(0.026, 0.047), (0.027, 0.056), (0.0245, 0.056), (0.0235, 0.047)], x, y, z, 18, offen=True); dreh('s_marmelade', [(0.0245, 0.0475), (0, 0.049)], x, y, z, 16)
    dreh('papier', [(0.0298, 0.013), (0.0302, 0.0135), (0.0302, 0.034), (0.0298, 0.0345)], x, y, z, 18); beeren(x, y + 0.011, z + 0.0225, ((-0.006, 0.008), (0.006, 0.008)), r=0.0055)
    schlauch('c_silber', [(x + 0.004, y + 0.04, z, 0.0025), (x + 0.02, y + 0.078, z - 0.008, 0.002), (x + 0.032, y + 0.105, z - 0.014, 0.0035)], seg=6, flach=0.6)


ALLE = [chai, kofe, kapuchino, sok, voda_gaz, voda, bliny, syrniki, kruassan, buterbrod_vetchina, buterbrod_salyami, pirog, tort, maslo, dzhem]
