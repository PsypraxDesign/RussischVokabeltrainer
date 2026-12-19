# Wörterbuch zum Antippen, Teil 21 (erzeugt von woerterbuch.py zu static/woerterbuch.json)
# Küche: Nachträge der Sprachprüfung
# Schreibweise: Betonung als ' hinter dem Vokal; unten wird daraus U+0301.
import re


def _b(t):
    return re.sub("(?<=[аеёиоуыэюяАЕЁИОУЫЭЮЯ])'", "\u0301", t)


_ROH = {
    "легкие": ("лёгкий", "leicht", "Adjektiv, Nominativ Pl. – они' горя'чие и лёгкие = sie sind heiß und leicht (щи: nur Mehrzahl)"),
    "пеки": ("печь", "backen", "Verb, Befehl (du) – пеки' пирожки' в духо'вке = back die Piroggen im Ofen (unvollendet: mit Zeitdauer)"),
}

EINTRAEGE = {k: None if v is None else tuple(_b(x) for x in v) for k, v in _ROH.items()}
