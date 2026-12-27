"""Wörterbuch, U-Boot-Museum. ' nach dem Vokal = Betonung."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = {
    "радуга": ("ра'дуга", "der Regenbogen", "Nomen f, Nominativ Sg."),
}

EINTRAEGE = {k: tuple(_b(x) for x in v) for k, v in _ROH.items()}
