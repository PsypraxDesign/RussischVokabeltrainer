"""Gemeinsames Werkzeug für ganze Satzerklärungen in Filmen (Fernsehen, Kino, Schule): liest erklaerungen.py und prüft sie.

Format von TEXT (Muster: werkzeuge/gostinaya/erklaerungen.py): „# film/szene“, dann je Stück „russisch | deutsch | Erklärung“;
„+ …“ = Hintergrund. Die Stücke ergeben der Reihe nach den ganzen Satz (Satzzeichen und Ziffern zählen nicht).
"""
import re


def lies(text):
    erg, akt = {}, None
    for z in text.strip().splitlines():
        z = z.strip()
        if z.startswith("# "):
            if z[2:] in erg:
                raise SystemExit(f"FEHLER erklaerungen: {z[2:]} doppelt")
            akt = erg[z[2:]] = ([], [])
        elif z.startswith("+"):
            akt[1].append(z[1:].strip())
        elif z:
            teile = [x.strip() for x in z.split(" | ")]
            if len(teile) != 3:
                raise SystemExit(f"FEHLER erklaerungen: Zeile braucht drei Felder: {z}")
            akt[0].append(dict(zip(("ru", "de", "erkl"), teile)))
    return {k: (t, " ".join(h)) for k, (t, h) in erg.items()}


def woerter(t):
    return re.findall(r"[\u0301-]*[А-Яа-яЁё][А-Яа-яЁё\u0301-]*", t)


def einsetzen(erkl, film, szene, fehler):
    """Teile in die Szene legen; Lücken melden. erkl wird dabei geleert – was übrig bleibt, gehört zu keiner Szene."""
    teile, dazu = erkl.pop(f"{film}/{szene['id']}", ([], ""))
    if woerter(" ".join(x["ru"] for x in teile)) != woerter(szene["ru"]):
        fehler.append(f"erklaerungen {film}/{szene['id']}: Stücke ergeben nicht den ganzen Satz: {szene['ru']}")
    szene["teile"] = teile
    return dazu
