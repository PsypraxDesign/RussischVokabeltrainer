# Wörterbuch zum Antippen, Teil 20 (erzeugt von woerterbuch.py zu static/woerterbuch.json)
# Nachträge aus der Faktenprüfung Küche
# Schreibweise: Betonung als ' hinter dem Vokal; unten wird daraus U+0301.
import re


def _b(t):
    return re.sub("(?<=[аеёиоуыэюяАЕЁИОУЫЭЮЯ])'", "́", t)


_ROH = {
    "тесте": ("те'сто", "der Teig", "Nomen n, Präpositiv Sg. – мя'со в те'сте = Fleisch im Teig (в + Präpositiv: wo?; Endung -о wird -е)"),
    "дк": None,
}

EINTRAEGE = {k: None if v is None else tuple(_b(x) for x in v) for k, v in _ROH.items()}
