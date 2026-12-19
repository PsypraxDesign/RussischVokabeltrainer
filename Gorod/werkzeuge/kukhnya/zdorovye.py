"""Stufe „Gesund essen“ (zdorovye) – einfache Ernährungslehre in Weras Küche.

BLOCK = {titel, text, naehrstoffe[], formen[]}; jede Form hat id, art ('karten' | 'wahl' | 'teller' | 'tag'), titel_ru, titel_de, text, symbol (Speise-id), runde.
Die Art 'wahl' hat dieselben Aufgaben wie vkus.py (Rundenmaschine Gorod.wahlrunde in vkus.js); Optionen können zusätzlich `symbol` (Nährstoff-Zeichen)
und `farbe` tragen. 'teller' und 'tag' siehe unten.

Sachlage der Nährwerte (grobe Stufen 0–3, bewusst vereinfacht, ohne Gesundheitsversprechen):
Quellen für die Größenordnungen: Souci-Fachmann-Kraut „Die Zusammensetzung der Lebensmittel“, USDA FoodData Central, Bundeslebensmittelschlüssel (BLS).
 • je 100 g (wie üblich gegessen, Reis/Nudeln/Buchweizen gegart):  Eiweiß E: 0 <2 g, 1 2–6, 2 6–15, 3 ≥15 | Kohlenhydrate K: 0 <5, 1 5–15, 2 15–40, 3 ≥40 |
   Fett F: 0 <3, 1 3–8, 2 8–20, 3 ≥20 | Ballaststoffe B: 0 <1, 1 1–3, 2 3–6, 3 ≥6 | Vitamine/Mineralstoffe V: nach Gehalt an Vitamin C, A-Vorstufen, Calcium, Eisen … (grob 0–3)
 • je Portion (der Teller, `TELLER`): gleiche Schwellen für die Menge der Portion (E: 0 <3 g, 1 3–8, 2 8–20, 3 >20; K: 0 <5, 1 5–15, 2 15–35, 3 >35;
   F: 0 <2, 1 2–6, 2 6–15, 3 >15; B: 0 <1, 1 1–3, 2 3–6, 3 >6).
"""
import itertools, re

# ---------------------------------------------------------------------------------------------------------------
# Nährstoffe
NU = [
    dict(id="belok", ru="белки́", de="Eiweiß (Proteine)", gen="белка́", kurz="E", farbe="#c8553d", symbol="belok",
         wozu=dict(ru="Белки́ нужны́ для мышц.", de="Eiweiß braucht man für die Muskeln."),
         worin=dict(ru="В твороге́ мно́го белка́.", de="Im Quark ist viel Eiweiß."), bsp=["tvorog", "ryba", "yaytso", "kuritsa"]),
    dict(id="uglevody", ru="углево́ды", de="Kohlenhydrate", gen="углево́дов", kurz="K", farbe="#d98a2b", symbol="uglevody",
         wozu=dict(ru="Углево́ды даю́т бы́струю эне́ргию.", de="Kohlenhydrate geben schnelle Energie."),
         worin=dict(ru="В хле́бе мно́го углево́дов.", de="Im Brot sind viele Kohlenhydrate."), bsp=["khleb", "ris", "makarony", "kartofel"]),
    dict(id="zhir", ru="жиры́", de="Fette", gen="жи́ра", kurz="F", farbe="#e2c14d", symbol="zhir",
         wozu=dict(ru="Жиры́ даю́т эне́ргию на до́лгое вре́мя.", de="Fette geben Energie für lange Zeit."),
         worin=dict(ru="В ма́сле мно́го жи́ра.", de="In Butter ist viel Fett."), bsp=["maslo", "orekhi", "smetana", "syr"]),
    dict(id="vitaminy", ru="витами́ны", de="Vitamine", gen="витами́нов", kurz="V", farbe="#4f9d52", symbol="vitaminy",
         wozu=dict(ru="Витами́ны нужны́ для здоро́вья.", de="Vitamine braucht man für die Gesundheit."),
         worin=dict(ru="В лимо́не мно́го витами́нов.", de="In der Zitrone sind viele Vitamine."), bsp=["limon", "apelsin", "yagody", "morkov"]),
    dict(id="mineraly", ru="минера́лы", de="Mineralstoffe", gen="минера́лов", kurz="M", farbe="#6f86ad", symbol="mineraly",
         wozu=dict(ru="Минера́лы нужны́ для косте́й и зубо́в.", de="Mineralstoffe braucht man für Knochen und Zähne."),
         worin=dict(ru="В молоке́ мно́го минера́лов.", de="In der Milch sind viele Mineralstoffe."), bsp=["moloko", "syr", "tvorog"]),
    dict(id="kletchatka", ru="клетча́тка", de="Ballaststoffe", gen="клетча́тки", kurz="B", farbe="#8c6a3f", symbol="kletchatka",
         wozu=dict(ru="Клетча́тка нужна́ для пищеваре́ния.", de="Ballaststoffe braucht man für die Verdauung."),
         worin=dict(ru="В фасо́ли мно́го клетча́тки.", de="In Bohnen sind viele Ballaststoffe."), bsp=["fasol", "goroshek", "kapusta", "grechka"]),
    dict(id="voda", ru="вода́", de="Wasser", gen="воды́", kurz="W", farbe="#3f8fd0", symbol="voda",
         wozu=dict(ru="Вода́ нужна́ ка́ждый день.", de="Wasser braucht man jeden Tag."),
         worin=dict(ru="В огурце́ мно́го воды́.", de="In der Gurke ist viel Wasser."), bsp=["ogurets", "pomidor", "voda"]),
    dict(id="kalorii", ru="кало́рии", de="Kalorien (Energie)", gen="кало́рий", kurz="C", farbe="#e0762e", symbol="kalorii",
         wozu=dict(ru="Кало́рии – э́то эне́ргия.", de="Kalorien sind Energie."),
         worin=dict(ru="В ма́сле мно́го кало́рий.", de="In Butter sind viele Kalorien."), bsp=["maslo", "shokolad", "orekhi"]),
]
NUD = {n["id"]: n for n in NU}


def opt(ru, de, ok=False, hinweis=None, bild=None, symbol=None, farbe=None):
    d = dict(ru=ru, de=de)
    if ok:
        d["ok"] = True
    for k, v in (("hinweis", hinweis), ("bild", bild), ("symbol", symbol), ("farbe", farbe)):
        if v:
            d[k] = v
    return d


def aufgabe(id, bild, frage_ru, frage_de, optionen, danach_ru, danach_de, tipp, kontext=None, vorgabe=None, laune=None):
    a = dict(id=id, bild=bild if isinstance(bild, list) else ([bild] if bild else []), frage=dict(ru=frage_ru, de=frage_de), optionen=optionen,
             danach=dict(ru=danach_ru, de=danach_de), tipp=tipp)
    if kontext:
        a["kontext"] = [dict(ru=r, de=d) for r, d in kontext]
    if vorgabe:
        a["vorgabe"] = vorgabe
    if laune:
        a["laune"] = laune
    return a


def nopt(nid, ok=False, hinweis=None, ru=None, de=None):
    n = NUD[nid]
    return opt(ru or n["ru"], de or n["de"], ok=ok, hinweis=hinweis, symbol=n["symbol"], farbe=n["farbe"])


# ---------------------------------------------------------------------------------------------------------------
# Lebensmittel: Nominativ, Präpositiv, Akkusativ, Genitiv, deutsch, Nährwert-Stufen je 100 g (E, K, F, V, B)
LM = {
    #            Nom             Präp (в …)      Akk (в … ✗)    Gen (в … ✗)    deutsch            E  K  F  V  B   haupt (kurz, deutsch)
    "tvorog":   ("творо́г",      "твороге́",     "творо́г",     "творога́",    "Quark",           (3, 0, 1, 1, 0), "vor allem Eiweiß"),
    "ryba":     ("ры́ба",        "ры́бе",        "ры́бу",       "ры́бы",       "Fisch",           (3, 0, 0, 1, 0), "vor allem Eiweiß"),
    "kuritsa":  ("ку́рица",      "ку́рице",      "ку́рицу",     "ку́рицы",     "Hähnchen",        (3, 0, 1, 0, 0), "vor allem Eiweiß"),
    "yaytso":   ("яйцо́",        "яйце́",        "яйцо́",       "яйца́",       "Ei",              (2, 0, 2, 1, 0), "Eiweiß und Fett"),
    "moloko":   ("молоко́",      "молоке́",      "молоко́",     "молока́",     "Milch",           (1, 0, 1, 1, 0), "viel Wasser, etwas Eiweiß, Mineralstoffe"),
    "maslo":    ("ма́сло",       "ма́сле",       "ма́сло",      "ма́сла",      "Butter",          (0, 0, 3, 0, 0), "fast nur Fett"),
    "khleb":    ("хлеб",         "хле́бе",       "хлеб",        "хле́ба",      "Brot",            (2, 3, 0, 0, 1), "vor allem Kohlenhydrate"),
    "ris":      ("рис",          "ри́се",        "рис",         "ри́са",       "Reis",            (1, 2, 0, 0, 0), "vor allem Kohlenhydrate"),
    "sakhar":   ("са́хар",       "са́харе",      "са́хар",      "са́хара",     "Zucker",          (0, 3, 0, 0, 0), "nur Kohlenhydrate (Zucker)"),
    "yabloko":  ("я́блоко",      "я́блоке",      "я́блоко",     "я́блока",     "Apfel",           (0, 1, 0, 1, 1), "vor allem Wasser, etwas Zucker und Ballaststoffe"),
    "apelsin":  ("апельси́н",    "апельси́не",   "апельси́н",   "апельси́на",  "Orange",          (0, 1, 0, 3, 1), "Wasser und viel Vitamin C"),
    "limon":    ("лимо́н",       "лимо́не",      "лимо́н",      "лимо́на",     "Zitrone",         (0, 1, 0, 3, 1), "Wasser und viel Vitamin C"),
    "ogurets":  ("огуре́ц",      "огурце́",      "огуре́ц",     "огурца́",     "Gurke",           (0, 0, 0, 1, 0), "fast nur Wasser"),
    "kapusta":  ("капу́ста",     "капу́сте",     "капу́сту",    "капу́сты",    "Kohl",            (0, 0, 0, 2, 2), "Wasser, Vitamine, Ballaststoffe"),
    "orekhi":   ("оре́хи",       "оре́хах",      "оре́хи",      "оре́хов",     "Nüsse",           (3, 1, 3, 1, 2), "vor allem Fett"),
    "fasol":    ("фасо́ль",      "фасо́ли",      "фасо́ль",     "фасо́ли",     "Bohnen",          (2, 2, 0, 1, 3), "Eiweiß, Kohlenhydrate und viele Ballaststoffe"),
    "limonad":  ("лимона́д",     "лимона́де",    "лимона́д",    "лимона́да",   "Limonade",        (0, 1, 0, 0, 0), "Wasser und viel Zucker"),
    "makarony": ("макаро́ны",    "макаро́нах",   "макаро́ны",   "макаро́н",    "Nudeln",          (1, 2, 0, 0, 1), "vor allem Kohlenhydrate"),
    "myaso":    ("мя́со",        "мя́се",        "мя́со",       "мя́са",       "Fleisch",         (3, 0, 1, 1, 0), "vor allem Eiweiß"),
    "smetana":  ("смета́на",     "смета́не",     "смета́ну",    "смета́ны",    "Schmand",     (1, 0, 3, 0, 0), "vor allem Fett"),
    "rast_maslo": ("расти́тельное ма́сло", "расти́тельном ма́сле", "расти́тельное ма́сло", "расти́тельного ма́сла", "Pflanzenöl", (0, 0, 3, 0, 0), "nur Fett"),
    "shokolad": ("шокола́д",     "шокола́де",    "шокола́д",    "шокола́да",   "Schokolade",      (1, 3, 3, 0, 0), "Zucker und Fett"),
    "chipsy":   ("чи́псы",       "чи́псах",      "чи́псы",      "чи́псов",     "Chips",           (1, 3, 3, 0, 1), "Kohlenhydrate und Fett"),
    "pomidor":  ("помидо́р",     "помидо́ре",    "помидо́р",    "помидо́ра",   "Tomate",          (0, 0, 0, 2, 1), "Wasser und Vitamine"),
    "morkov":   ("морко́вь",     "морко́ви",     "морко́вь",    "морко́ви",    "Möhre",           (0, 1, 0, 3, 1), "Wasser und viele Vitamine"),
    "yagody":   ("я́годы",       "я́годах",      "я́годы",      "я́год",       "Beeren",          (0, 1, 0, 3, 2), "Wasser und viele Vitamine"),
    "myod":     ("мёд",          "мёде",        "мёд",         "мёда",        "Honig",           (0, 3, 0, 0, 0), "nur Zucker"),
    "goroshek": ("горо́шек",     "горо́шке",     "горо́шек",    "горо́шка",    "Erbsen",          (2, 1, 0, 1, 2), "Wasser, etwas Eiweiß, Ballaststoffe"),
    "kartofel": ("карто́фель",   "карто́феле",   "карто́фель",  "карто́феля",  "Kartoffeln",      (1, 2, 0, 1, 1), "vor allem Kohlenhydrate (Stärke)"),
    "grechka":  ("гре́чка",      "гре́чке",      "гре́чку",     "гре́чки",     "Buchweizen",      (1, 2, 0, 1, 2), "vor allem Kohlenhydrate"),
    "konfety":  ("конфе́ты",     "конфе́тах",    "конфе́ты",    "конфе́т",     "Bonbons",         (0, 3, 1, 0, 0), "fast nur Zucker"),
    "tort":     ("торт",         "то́рте",       "торт",        "то́рта",      "Torte",           (1, 3, 3, 0, 0), "Zucker und Fett"),
}
IM = {"tvorog": "im Quark", "ryba": "im Fisch", "kuritsa": "im Hähnchen", "yaytso": "im Ei", "moloko": "in der Milch", "maslo": "in der Butter", "khleb": "im Brot",
      "ris": "im Reis", "sakhar": "im Zucker", "yabloko": "im Apfel", "apelsin": "in der Orange", "limon": "in der Zitrone", "ogurets": "in der Gurke", "kapusta": "im Kohl",
      "orekhi": "in den Nüssen", "fasol": "in den Bohnen", "limonad": "in der Limonade", "makarony": "in den Nudeln", "myaso": "im Fleisch", "smetana": "im Schmand",
      "rast_maslo": "im Pflanzenöl", "shokolad": "in der Schokolade", "chipsy": "in den Chips", "pomidor": "in der Tomate", "morkov": "in der Möhre", "yagody": "in den Beeren",
      "myod": "im Honig", "goroshek": "in den Erbsen", "kartofel": "in den Kartoffeln", "grechka": "im Buchweizen", "konfety": "in den Bonbons", "tort": "in der Torte"}
IST_VIEL = {"belok": "ist viel Eiweiß", "uglevody": "sind viele Kohlenhydrate", "zhir": "ist viel Fett", "vitaminy": "sind viele Vitamine", "mineraly": "sind viele Mineralstoffe",
            "kletchatka": "sind viele Ballaststoffe", "voda": "ist viel Wasser", "kalorii": "sind viele Kalorien"}
KURZ_DE = {"belok": "Eiweiß", "uglevody": "Kohlenhydrate", "zhir": "Fett", "vitaminy": "Vitamine", "mineraly": "Mineralstoffe", "kletchatka": "Ballaststoffe", "voda": "Wasser", "kalorii": "Kalorien"}
def im(lm):
    return IM[lm][0].upper() + IM[lm][1:]


def gen_nu(nid):
    return NUD[nid]["gen"]


# ---------------------------------------------------------------------------------------------------------------
# 1. wozu – Wozu braucht man …?
def wozu_aufgaben():
    def w(id, frage_ru, frage_de, ok, falsch, danach_ru, danach_de, tipp, bild=None):
        optionen = [nopt(ok[0], ok=True, ru=ok[1] if len(ok) > 1 else None, de="Energie" if len(ok) > 1 else None)]
        for n, h in falsch:
            optionen.append(nopt(n, hinweis=h, ru=("э́то " + NUD[n]["ru"]) if len(ok) > 1 else None))
        return aufgabe(id, bild, frage_ru, frage_de, optionen, danach_ru, danach_de, tipp)
    return [
        w("muskeln", "Что осо́бенно ну́жно для мышц?", "Was braucht man besonders für die Muskeln?", ("belok",),
          [("kletchatka", "Ballaststoffe sind für die Verdauung da, nicht für die Muskeln."), ("vitaminy", "Vitamine braucht man für die Gesundheit – aufgebaut werden Muskeln aber aus Eiweiß."),
           ("zhir", "Fette liefern Energie – aufgebaut werden Muskeln aber aus Eiweiß.")],
          "Для мышц нужны́ белки́.", "Für die Muskeln braucht man Eiweiß.", "Quark, Fisch, Eier und Fleisch haben viel davon.", bild="tvorog"),
        w("energiya", "Что даёт бы́струю эне́ргию?", "Was gibt schnelle Energie?", ("uglevody",),
          [("kletchatka", "Ballaststoffe geben kaum Energie – sie helfen der Verdauung."), ("vitaminy", "Vitamine sind keine Energie-Lieferanten."), ("voda", "Wasser hat keine Kalorien und gibt keine Energie.")],
          "Углево́ды даю́т бы́струю эне́ргию.", "Kohlenhydrate geben schnelle Energie.", "Brot, Reis und Nudeln sind voll davon.", bild="khleb"),
        w("pishchevarenie", "Что осо́бенно ну́жно для пищеваре́ния?", "Was braucht man besonders für die Verdauung?", ("kletchatka",),
          [("belok", "Eiweiß braucht man für die Muskeln."), ("zhir", "Fette geben Energie für lange Zeit – mit der Verdauung hat das nichts zu tun."), ("mineraly", "Mineralstoffe braucht man vor allem für Knochen und Zähne.")],
          "Для пищеваре́ния нужна́ клетча́тка.", "Für die Verdauung braucht man Ballaststoffe.", "Bohnen, Kohl und Vollkorn haben viel davon.", bild="fasol"),
        w("kosti", "Что осо́бенно ну́жно для косте́й и зубо́в?", "Was braucht man besonders für Knochen und Zähne?", ("mineraly",),
          [("kletchatka", "Ballaststoffe sind für die Verdauung."), ("uglevody", "Kohlenhydrate geben Energie – Knochen brauchen Mineralstoffe."), ("zhir", "Fette geben Energie, bauen aber keine Knochen auf.")],
          "Для косте́й нужны́ минера́лы.", "Für die Knochen braucht man Mineralstoffe.", "Milch und Käse haben viele Mineralstoffe (Calcium).", bild="moloko"),
        w("vodu", "Что на́до пить ка́ждый день?", "Was muss man jeden Tag trinken?", ("voda",),
          [("zhir", "Fette trinkt man nicht – sie stecken in Butter und Öl."), ("kletchatka", "Ballaststoffe stecken in Gemüse und Bohnen, man trinkt sie nicht."), ("uglevody", "Kohlenhydrate stecken zum Beispiel in Brot und Zucker.")],
          "Ка́ждый день на́до пить во́ду.", "Man muss jeden Tag Wasser trinken.", "Es ist durchsichtig und hat keinen Geschmack.", bild="voda"),
        w("kalorii", "Что тако́е кало́рии?", "Was sind Kalorien?", ("kalorii", "э́то эне́ргия"),
          [("voda", "Wasser hat keine Kalorien."), ("kletchatka", "Ballaststoffe sind etwas ganz anderes: Sie helfen bei der Verdauung."), ("vitaminy", "Vitamine sind keine Kalorien: Sie liefern keine Energie.")],
          "Кало́рии – э́то эне́ргия.", "Kalorien sind Energie.", "Wenn man viel Energie braucht, isst man mehr Kalorien.", bild="maslo"),
    ]


# 2. sortieren – Welcher Nährstoff steckt vor allem drin?
SORT = [("tvorog", "belok"), ("kuritsa", "belok"), ("ryba", "belok"), ("khleb", "uglevody"), ("ris", "uglevody"), ("makarony", "uglevody"), ("sakhar", "uglevody"),
        ("maslo", "zhir"), ("rast_maslo", "zhir"), ("smetana", "zhir")]
WELCHE = ["belok", "uglevody", "zhir", "vitaminy"]
OHNE_WASSER = {"tvorog", "kuritsa", "ryba", "ris", "makarony", "smetana"}     # viel Wasser: dann „außer Wasser“ fragen
VITAMIN_LM = ["limon", "apelsin", "morkov", "yagody", "pomidor", "kapusta"]
HAUPT_DE = {"belok": "Eiweiß", "uglevody": "Kohlenhydrate", "zhir": "Fett", "vitaminy": "Vitamine"}


def sortieren_aufgaben():
    out = []
    for lm, nid in SORT:
        nom, prep, akk, gen, de, st, haupt = LM[lm]
        n = NUD[nid]
        wasser = lm in OHNE_WASSER
        optionen = []
        for m in WELCHE:
            if m == nid:
                optionen.append(nopt(m, ok=True))
            else:
                optionen.append(nopt(m, hinweis=f"{im(lm)} steckt {'außer Wasser ' if wasser else ''}vor allem {HAUPT_DE[nid]}; {HAUPT_DE[m]} gibt es dort viel weniger."))
        frage_ru = f"Что есть в {prep} бо́льше всего́" + (", кро́ме воды́?" if wasser else "?")
        frage_de = f"Was steckt {IM[lm]} {'außer Wasser ' if wasser else ''}vor allem drin?"
        a = aufgabe(f"s_{lm}", lm, frage_ru, frage_de, optionen,
                    f"В {prep} мно́го {n['gen']}.", f"{im(lm)} {IST_VIEL[nid]}.", f"{de}: {haupt}.")
        out.append(a)
    # Obst und Gemüse: nicht nach Masse fragen, sondern nach dem Gesunden darin
    for lm in VITAMIN_LM:
        nom, prep, akk, gen, de, st, haupt = LM[lm]
        optionen = [opt("мно́го витами́нов", "viele Vitamine", ok=True),
                    opt("мно́го жи́ра", "viel Fett", hinweis=f"{im(lm)} ist kaum Fett drin – dafür stecken Vitamine drin."),
                    opt("мно́го белка́", "viel Eiweiß", hinweis=f"{im(lm)} ist kaum Eiweiß drin – dafür stecken Vitamine drin.")]
        out.append(aufgabe(f"s_{lm}", lm, f"Что поле́зного есть в {prep}?", f"Was Gesundes steckt {IM[lm]}?", optionen,
                           f"В {prep} мно́го витами́нов.", f"{im(lm)} {IST_VIEL['vitaminy']}.", f"{de}: {haupt}."))
    return out


# 3. worin – В чём много …? (Bilder) und В … мно́го …? (Präpositiv)
def worin_aufgaben():
    out = []
    def umgekehrt(id, nid, ok_lm, falsch_lm, tipp):
        n = NUD[nid]
        nom, prep, akk, gen, de, st, haupt = LM[ok_lm]
        optionen = [opt(f"В {prep}", IM[ok_lm], ok=True, bild=ok_lm)]
        for f in falsch_lm:
            fn, fp, fa, fg, fd, fs, fh = LM[f]
            optionen.append(opt(f"В {fp}", IM[f], hinweis=f"{im(f)} steckt {fh}. Kaum {KURZ_DE[nid]}.", bild=f))
        return aufgabe(id, None, f"В чём мно́го {n['gen']}?", f"Worin {IST_VIEL[nid]}?", optionen,
                       f"В {prep} мно́го {n['gen']}.", f"{im(ok_lm)} {IST_VIEL[nid]}.", tipp)
    out += [
        umgekehrt("u_belok", "belok", "tvorog", ["sakhar", "maslo", "yabloko"], "Quark, Fisch, Fleisch und Eier haben viel Eiweiß."),
        umgekehrt("u_uglev", "uglevody", "khleb", ["maslo", "ryba", "ogurets"], "Brot, Reis, Nudeln: Das sind die „Sattmacher“."),
        umgekehrt("u_zhir", "zhir", "orekhi", ["yabloko", "ris", "ogurets"], "Nüsse, Butter, Öl: Das sind die Fette."),
        umgekehrt("u_vitam", "vitaminy", "apelsin", ["sakhar", "makarony", "ris"], "Obst und Gemüse haben die meisten Vitamine."),
        umgekehrt("u_kletch", "kletchatka", "fasol", ["sakhar", "maslo", "ryba"], "Bohnen und Gemüse: viele Ballaststoffe."),
        umgekehrt("u_voda", "voda", "ogurets", ["maslo", "sakhar", "orekhi"], "Die Gurke ist fast nur Wasser."),
        umgekehrt("u_miner", "mineraly", "moloko", ["sakhar", "maslo", "rast_maslo"], "Milch und Käse: viele Mineralstoffe (Calcium)."),
    ]
    PRAEP = [("tvorog", "belok"), ("ryba", "belok"), ("maslo", "zhir"), ("apelsin", "vitaminy"), ("khleb", "uglevody"), ("orekhi", "zhir"), ("limon", "vitaminy"),
             ("moloko", "mineraly"), ("kapusta", "vitaminy"), ("yaytso", "belok")]
    for lm, nid in PRAEP:
        nom, prep, akk, gen, de, st, haupt = LM[lm]
        n = NUD[nid]
        optionen = [opt(f"В {prep}", IM[lm], ok=True),
                    opt(f"В {akk}", f"hinein ({de})", hinweis=f"в + Akkusativ antwortet auf „wohin?“ (in den/die … hinein). Hier fragt man „worin?“: в + Präpositiv, also в {prep}."),
                    opt(f"В {gen}", "gibt es nicht", hinweis=f"в + Genitiv gibt es nicht. Auf „worin?“ (wo?) folgt der Präpositiv: в {prep}.")]
        out.append(aufgabe(f"p_{lm}", lm, f"В … мно́го {n['gen']}.", f"In … {IST_VIEL[nid]}.", optionen,
                           f"В {prep} мно́го {n['gen']}.", f"{im(lm)} {IST_VIEL[nid]}.",
                           f"Präpositiv, denn wo? (worin?): {nom} → {prep}."))
    return out


# 4. mnogo – много/мало/нет + Genitiv; полезно/вредно
FORMEN_GEN = {   # nid: (Genitiv ✓, falsch 1, Fall 1, falsch 2, Fall 2)
    "belok": ("белка́", "белки́", "Nominativ Plural", "бело́к", "Nominativ Singular"),
    "uglevody": ("углево́дов", "углево́ды", "Nominativ Plural", "углево́дам", "Dativ Plural"),
    "zhir": ("жи́ра", "жиры́", "Nominativ Plural", "жир", "Nominativ Singular"),
    "vitaminy": ("витами́нов", "витами́ны", "Nominativ Plural", "витами́н", "Nominativ Singular"),
    "mineraly": ("минера́лов", "минера́лы", "Nominativ Plural", "минера́л", "Nominativ Singular"),
    "kletchatka": ("клетча́тки", "клетча́тка", "Nominativ", "клетча́тку", "Akkusativ"),
    "voda": ("воды́", "вода́", "Nominativ", "во́ду", "Akkusativ"),
    "kalorii": ("кало́рий", "кало́рии", "Nominativ Plural", "кало́рию", "Akkusativ"),
}
SUGAR = ("са́хара", "са́хар", "Nominativ", "са́харом", "Instrumental")


FRAGE = {"мно́го": "мно́го чего́? (viel wovon?)", "ма́ло": "ма́ло чего́? (wenig wovon?)", "нет": "нет кого́/чего́? (wen/was gibt es nicht?)"}


def mnogo_aufgaben():
    out = []
    def m(id, lm, menge, nid, menge_de, nutr_de, wert=None):
        nom, prep, akk, gen, de, st, haupt = LM[lm]
        f = wert or FORMEN_GEN[nid]
        ok, w1, c1, w2, c2 = f
        optionen = [opt(ok, nutr_de, ok=True)]
        for w, c in ((w1, c1), (w2, c2)):
            optionen.append(opt(w, nutr_de, hinweis=f"Genitiv, denn {FRAGE[menge]} – {w} ist der {c}; richtig ist {ok}."))
        return aufgabe(id, lm, f"В {prep} {menge} …", f"{im(lm)} {menge_de} …", optionen,
                       f"В {prep} {menge} {ok}.", f"{im(lm)} {menge_de} {nutr_de}.",
                       f"Genitiv, denn {FRAGE[menge]}")
    out += [
        m("m_tvorog", "tvorog", "мно́го", "belok", "ist viel", "Eiweiß"),
        m("m_khleb", "khleb", "мно́го", "uglevody", "sind viele", "Kohlenhydrate"),
        m("m_maslo", "maslo", "мно́го", "zhir", "ist viel", "Fett"),
        m("m_limon", "limon", "мно́го", "vitaminy", "sind viele", "Vitamine"),
        m("m_ogurets", "ogurets", "мно́го", "voda", "ist viel", "Wasser"),
        m("m_fasol", "fasol", "мно́го", "kletchatka", "sind viele", "Ballaststoffe"),
        m("m_limonad", "limonad", "мно́го", None, "ist viel", "Zucker", wert=SUGAR),
        m("m_sakhar", "sakhar", "нет", "belok", "ist kein", "Eiweiß"),
        m("m_yabloko", "yabloko", "ма́ло", "zhir", "ist wenig", "Fett"),
        m("m_maslo2", "maslo", "мно́го", "kalorii", "sind viele", "Kalorien"),
        m("m_moloko", "moloko", "мно́го", "mineraly", "sind viele", "Mineralstoffe"),
    ]
    # полезно / вредно
    def pv(id, bild, satz_ru, satz_de, ok, grund_ru, grund_de, fakt):
        optionen = [opt("поле́зно", "gesund, nützlich", ok=(ok == "p"), hinweis=None if ok == "p" else fakt),
                    opt("вре́дно", "schädlich, nicht gut", ok=(ok == "v"), hinweis=None if ok == "v" else fakt)]
        return aufgabe(id, bild, satz_ru, satz_de, optionen, grund_ru, grund_de, "Denk daran, was der Körper davon bekommt.")
    out += [
        pv("pv_voda", "voda", "Мно́го воды́ – э́то …", "Viel Wasser – das ist …", "p", "Мно́го воды́ – э́то поле́зно.", "Viel Wasser – das ist gut für den Körper.",
           "Wasser ist für den Körper wichtig; viel zu trinken ist gut."),
        pv("pv_ovoshchi", "kapusta", "Мно́го овоще́й – э́то …", "Viel Gemüse – das ist …", "p", "Мно́го овоще́й – э́то поле́зно.", "Viel Gemüse – das ist gesund.",
           "Gemüse hat Vitamine und Ballaststoffe; viel davon ist gut."),
        pv("pv_sol", "sol", "Мно́го со́ли – э́то …", "Viel Salz – das ist …", "v", "Мно́го со́ли – э́то вре́дно.", "Viel Salz – das ist nicht gut.",
           "Zu viel Salz belastet den Körper; man braucht nur wenig."),
        pv("pv_sakhar", "sakhar", "Мно́го са́хара – э́то …", "Viel Zucker – das ist …", "v", "Мно́го са́хара – э́то вре́дно.", "Viel Zucker – das ist nicht gut.",
           "Sehr viel Zucker ist nicht gut; ein wenig ab und zu ist in Ordnung."),
        pv("pv_ryba", "ryba", "Ры́ба с овоща́ми – э́то …", "Fisch mit Gemüse – das ist …", "p", "Ры́ба с овоща́ми – э́то поле́зно.", "Fisch mit Gemüse – das ist gesund.",
           "Fisch (Eiweiß) und Gemüse (Vitamine) sind eine gute Mischung."),
    ]
    return out


# 5. sravni – Was ist gesünder / kalorienreicher / mehr …?
def sravni_aufgaben():
    def s(id, bilder, frage_ru, frage_de, o1, o2, ok_nr, danach_ru, danach_de, hinweis, tipp):
        optionen = []
        for i, (ru, de, bild) in enumerate((o1, o2)):
            if i + 1 == ok_nr:
                optionen.append(opt(ru, de, ok=True, bild=bild))
            else:
                optionen.append(opt(ru, de, hinweis=hinweis, bild=bild))
        return aufgabe(id, [], frage_ru, frage_de, optionen, danach_ru, danach_de, tipp)
    return [
        s("sr_yabloko", [], "Что поле́знее: я́блоко и́ли конфе́та?", "Was ist gesünder: der Apfel oder das Bonbon?",
          ("Я́блоко поле́знее.", "Der Apfel ist gesünder.", "yabloko"), ("Конфе́та поле́знее.", "Das Bonbon ist gesünder.", "konfety"), 1,
          "Я́блоко поле́знее, чем конфе́та.", "Der Apfel ist gesünder als das Bonbon.", "In Bonbons ist fast nur Zucker – im Apfel stecken Vitamine und Ballaststoffe.", "Vitamine!"),
        s("sr_voda", [], "Что поле́знее: вода́ и́ли лимона́д?", "Was ist gesünder: Wasser oder Limonade?",
          ("Вода́ поле́знее.", "Wasser ist gesünder.", "voda"), ("Лимона́д поле́знее.", "Limonade ist gesünder.", "limonad"), 1,
          "Вода́ поле́знее, чем лимона́д.", "Wasser ist gesünder als Limonade.", "In Limonade ist viel Zucker; Wasser hat keinen Zucker.", "Zucker!"),
        s("sr_maslo", [], "Что кало́рийнее: ма́сло и́ли огуре́ц?", "Was hat mehr Kalorien: Butter oder Gurke?",
          ("Ма́сло кало́рийнее.", "Butter hat mehr Kalorien.", "maslo"), ("Огуре́ц кало́рийнее.", "Die Gurke hat mehr Kalorien.", "ogurets"), 1,
          "Ма́сло кало́рийнее, чем огуре́ц.", "Butter hat mehr Kalorien als die Gurke.", "Die Gurke ist fast nur Wasser; Butter besteht fast nur aus Fett.", "Fett hat viele Kalorien."),
        s("sr_belok", [], "В чём бо́льше белка́: в твороге́ и́ли в я́блоке?", "Worin ist mehr Eiweiß: im Quark oder im Apfel?",
          ("В твороге́.", "Im Quark.", "tvorog"), ("В я́блоке.", "Im Apfel.", "yabloko"), 1,
          "В твороге́ бо́льше белка́, чем в я́блоке.", "Im Quark ist mehr Eiweiß als im Apfel.", "Der Apfel hat kaum Eiweiß – er besteht vor allem aus Wasser.", "Eiweiß: Muskeln."),
        s("sr_vitam", [], "В чём бо́льше витами́нов: в лимо́не и́ли в са́харе?", "Worin sind mehr Vitamine: in der Zitrone oder im Zucker?",
          ("В лимо́не.", "In der Zitrone.", "limon"), ("В са́харе.", "Im Zucker.", "sakhar"), 1,
          "В лимо́не бо́льше витами́нов, чем в са́харе.", "In der Zitrone sind mehr Vitamine als im Zucker.", "Zucker hat keine Vitamine; er ist nur Zucker.", "Obst!"),
        s("sr_shokolad", [], "Что кало́рийнее: шокола́д и́ли я́блоко?", "Was hat mehr Kalorien: Schokolade oder Apfel?",
          ("Шокола́д кало́рийнее.", "Schokolade hat mehr Kalorien.", "shokolad"), ("Я́блоко кало́рийнее.", "Der Apfel hat mehr Kalorien.", "yabloko"), 1,
          "Шокола́д кало́рийнее, чем я́блоко.", "Schokolade hat mehr Kalorien als der Apfel.", "Der Apfel hat viel Wasser; Schokolade hat Zucker und Fett.", "Zucker und Fett."),
        s("sr_kletch", [], "В чём бо́льше клетча́тки: в фасо́ли и́ли в са́харе?", "Worin sind mehr Ballaststoffe: in Bohnen oder im Zucker?",
          ("В фасо́ли.", "In Bohnen.", "fasol"), ("В са́харе.", "Im Zucker.", "sakhar"), 1,
          "В фасо́ли бо́льше клетча́тки, чем в са́харе.", "In Bohnen sind mehr Ballaststoffe als im Zucker.", "Zucker hat keine Ballaststoffe.", "Hülsenfrüchte!"),
        s("sr_voda2", [], "В чём бо́льше воды́: в огурце́ и́ли в оре́хах?", "Worin ist mehr Wasser: in der Gurke oder in Nüssen?",
          ("В огурце́.", "In der Gurke.", "ogurets"), ("В оре́хах.", "In Nüssen.", "orekhi"), 1,
          "В огурце́ бо́льше воды́, чем в оре́хах.", "In der Gurke ist mehr Wasser als in Nüssen.", "Nüsse sind fast ohne Wasser; sie bestehen vor allem aus Fett.", "Die Gurke ist saftig."),
        s("sr_salat", [], "Что поле́знее: сала́т и́ли чи́псы?", "Was ist gesünder: der Salat oder die Chips?",
          ("Сала́т поле́знее.", "Der Salat ist gesünder.", "salat"), ("Чи́псы поле́знее.", "Chips sind gesünder.", "chipsy"), 1,
          "Сала́т поле́знее, чем чи́псы.", "Der Salat ist gesünder als Chips.", "In Chips sind viel Fett und Salz; im Salat sind Vitamine.", "Frisch ist gut."),
    ]


# ---------------------------------------------------------------------------------------------------------------
# 6. Teller zusammenstellen – Werte je Portion: (E, K, F, V, B), Schlagworte
#    Schwellen (Gramm je Portion): E 0 <3 | 1 3–8 | 2 8–20 | 3 >20;  K 0 <5 | 1 5–15 | 2 15–35 | 3 >35;  F 0 <2 | 1 2–6 | 2 6–15 | 3 >15;  B 0 <1 | 1 1–3 | 2 3–6 | 3 >6;
#    V = Vitamine/Mineralstoffe grob (0 kaum … 3 sehr viele).
T = dict
TELLER = {
    "kotlety":  T(ru="котле́ты", de="Frikadellen", portion="2 Stück (120 g)", w=(2, 1, 3, 0, 0), tags=["meat"]),
    "kuritsa":  T(ru="ку́рица", de="Hähnchenbrust", portion="150 g", w=(3, 0, 1, 0, 0), tags=["meat"]),
    "myaso":    T(ru="мя́со", de="Rindfleisch", portion="150 g", w=(3, 0, 2, 1, 0), tags=["meat"]),
    "kolbasa":  T(ru="колбаса́", de="Wurst", portion="50 g", w=(1, 0, 2, 0, 0), tags=["meat"]),
    "pelmeni":  T(ru="пельме́ни", de="Pelmeni", portion="10 Stück (200 g)", w=(3, 3, 3, 0, 0), tags=["meat"]),
    "ryba":     T(ru="ры́ба", de="Fischfilet", portion="150 g", w=(3, 0, 1, 1, 0), tags=["fish"]),
    "yaytso":   T(ru="я́йца", de="zwei Eier", portion="2 Stück", w=(2, 0, 2, 1, 0), tags=[]),
    "tvorog":   T(ru="творо́г", de="Quark (5 %)", portion="150 g", w=(3, 0, 2, 1, 0), tags=[]),
    "syr":      T(ru="сыр", de="Käse", portion="50 g", w=(2, 0, 2, 1, 0), tags=[]),
    "moloko":   T(ru="молоко́", de="Milch", portion="1 Glas (200 ml)", w=(1, 1, 2, 1, 0), tags=[]),
    "khleb":    T(ru="хлеб", de="Brot", portion="2 Scheiben", w=(1, 2, 0, 0, 1), tags=[]),
    "ris":      T(ru="рис", de="Reis", portion="150 g (gegart)", w=(1, 3, 0, 0, 0), tags=[]),
    "grechka":  T(ru="гре́чка", de="Buchweizen", portion="150 g (gegart)", w=(1, 2, 0, 1, 2), tags=[]),
    "makarony": T(ru="макаро́ны", de="Nudeln", portion="150 g (gegart)", w=(1, 3, 0, 0, 1), tags=[]),
    "kartofel": T(ru="карто́фель", de="Kartoffeln", portion="200 g", w=(1, 2, 0, 1, 1), tags=[]),
    "morkov":   T(ru="морко́вь", de="Möhre", portion="100 g", w=(0, 1, 0, 2, 1), tags=[]),
    "kapusta":  T(ru="капу́ста", de="Kohl", portion="150 g", w=(0, 1, 0, 2, 2), tags=[]),
    "pomidor":  T(ru="помидо́ры", de="Tomaten", portion="150 g", w=(0, 1, 0, 2, 1), tags=[]),
    "ogurets":  T(ru="огурцы́", de="Gurken", portion="150 g", w=(0, 0, 0, 1, 0), tags=[]),
    "salat":    T(ru="сала́т", de="Gemüsesalat", portion="150 g", w=(0, 1, 0, 2, 1), tags=[]),
    "vinegret": T(ru="винегре́т", de="Rote-Bete-Salat", portion="150 g", w=(0, 1, 2, 2, 2), tags=[]),
    "yabloko":  T(ru="я́блоко", de="Apfel", portion="1 mittelgroß", w=(0, 2, 0, 1, 2), tags=[]),
    "apelsin":  T(ru="апельси́н", de="Orange", portion="1 mittelgroß", w=(0, 1, 0, 3, 2), tags=[]),
    "yagody":   T(ru="я́годы", de="Beeren", portion="100 g", w=(0, 1, 0, 2, 2), tags=[]),
    "kasha":    T(ru="ка́ша", de="Milchbrei", portion="200 g", w=(1, 2, 2, 1, 1), tags=[]),
    "syrniki":  T(ru="сы́рники", de="Syrniki", portion="3 Stück", w=(2, 2, 2, 0, 0), tags=[]),
    "bliny":    T(ru="блины́", de="Bliny", portion="3 Stück", w=(2, 3, 2, 0, 0), tags=[]),
    "orekhi":   T(ru="оре́хи", de="Nüsse", portion="30 g", w=(1, 0, 3, 1, 1), tags=["nuss"]),
    "shokolad": T(ru="шокола́д", de="Schokolade", portion="30 g", w=(0, 2, 2, 0, 0), tags=["nuss_spuren"]),
    "tort":     T(ru="торт", de="Torte", portion="1 Stück", w=(1, 3, 3, 0, 0), tags=[]),
    "chipsy":   T(ru="чи́псы", de="Chips", portion="30 g", w=(0, 2, 2, 0, 1), tags=[]),
    "fasol":    T(ru="фасо́ль", de="Bohnen", portion="100 g (gegart)", w=(2, 2, 0, 1, 3), tags=[]),
    "goroshek": T(ru="горо́шек", de="grüne Erbsen", portion="80 g", w=(1, 1, 0, 1, 2), tags=[]),
    "maslo":    T(ru="ма́сло", de="Butter", portion="10 g", w=(0, 0, 2, 0, 0), tags=[]),
    "smetana":  T(ru="смета́на", de="Schmand", portion="40 g", w=(0, 0, 2, 0, 0), tags=[]),
    "myod":     T(ru="мёд", de="Honig", portion="1 Esslöffel", w=(0, 2, 0, 0, 0), tags=[]),
    "sok":      T(ru="сок", de="Apfelsaft", portion="1 Glas (200 ml)", w=(0, 2, 0, 1, 0), tags=[]),
}
METER = [("E", "белки́", "Eiweiß", "#c8553d"), ("K", "углево́ды", "Kohlenhydrate", "#d98a2b"), ("F", "жиры́", "Fette", "#e2c14d"),
         ("V", "витами́ны", "Vitamine", "#4f9d52"), ("B", "клетча́тка", "Ballaststoffe", "#8c6a3f")]
MIX = "EKFVB"
MANGEL = {"E": ("Ма́ло белка́!", "Zu wenig Eiweiß!"), "K": ("Ма́ло углево́дов!", "Zu wenig Kohlenhydrate!"), "F": ("Ма́ло жи́ра!", "Zu wenig Fett!"),
          "V": ("Ма́ло витами́нов!", "Zu wenig Vitamine!"), "B": ("Ма́ло клетча́тки!", "Zu wenig Ballaststoffe!")}
UEBER = {"E": ("Мно́го белка́!", "Zu viel Eiweiß!"), "K": ("Мно́го углево́дов!", "Zu viele Kohlenhydrate!"), "F": ("Мно́го жи́ра!", "Zu viel Fett!"),
         "V": ("Мно́го витами́нов!", "Zu viele Vitamine!"), "B": ("Мно́го клетча́тки!", "Zu viele Ballaststoffe!")}
GRUND_OHNE = {
    "meat": dict(ru="Ната́ша не ест мя́со.", de="Natascha isst kein Fleisch."),
    "fish": dict(ru="Ната́ша не ест ры́бу.", de="Natascha isst keinen Fisch."),
    "nuss": dict(ru="У Са́ши аллерги́я на оре́хи.", de="Sascha hat eine Nussallergie."),
    "nuss_spuren": dict(ru="В шокола́де мо́гут быть оре́хи. У Са́ши аллерги́я.", de="In Schokolade können Nüsse stecken. Sascha hat eine Allergie."),
}
GRUND_OHNE_DED = {"meat": dict(ru="Дед Ива́н лю́бит мя́со.", de="Opa Iwan mag Fleisch.")}


def pruefe_loesbar(t, reg):
    """Alle Teller mit 2..max Dingen, die die Regeln erfüllen."""
    ids = t["regal"]
    erg = []
    for n in range(2, t["max"] + 1):
        for kombi in itertools.combinations(ids, n):
            if regeln_ok(kombi, reg):
                erg.append(kombi)
    return erg


def summe(kombi):
    s = [0] * 5
    for i in kombi:
        for k in range(5):
            s[k] += TELLER[i]["w"][k]
    return s


def regeln_ok(kombi, reg):
    s = summe(kombi)
    tags = {x for i in kombi for x in TELLER[i]["tags"]}
    if tags & set(reg.get("ohne", [])):
        return False
    for kz, v in reg.get("min", {}).items():
        if s[MIX.index(kz)] < v:
            return False
    for kz, v in reg.get("max", {}).items():
        if s[MIX.index(kz)] > v:
            return False
    for m in reg.get("muss", []):
        if m not in tags:
            return False
    return True


def teller(id, titel_ru, titel_de, person_ru, person_de, regal, reg, max_items=4, ohne_gruende=None, danach=None, tipp="", skala=10):
    return dict(id=id, titel=dict(ru=titel_ru, de=titel_de), person=dict(ru=person_ru, de=person_de), regal=regal, regeln=reg, max=max_items,
                ohne_gruende=ohne_gruende or {}, danach=danach or dict(ru="Всё гото́во! Прия́тного аппети́та!", de="Alles fertig! Guten Appetit!"), tipp=tipp, skala=skala)


SASHA = {k: GRUND_OHNE[k] for k in ("nuss", "nuss_spuren")}
NATASHA = {k: GRUND_OHNE[k] for k in ("meat", "fish")}
BEIDE = {k: GRUND_OHNE[k] for k in ("meat", "fish", "nuss", "nuss_spuren")}
TELLER_AUFGABEN = [
    teller("sasha_futbol", "Обе́д для Са́ши", "Mittagessen für Sascha", "Са́ша игра́ет в футбо́л. Пригото́вь обе́д! У Са́ши аллерги́я на оре́хи.", "Sascha spielt Fußball. Mach das Mittagessen! Sascha hat eine Nussallergie.",
           ["kuritsa", "ris", "makarony", "khleb", "kartofel", "salat", "apelsin", "orekhi", "shokolad", "tort", "chipsy", "ogurets"],
           dict(min=dict(E=3, K=5, V=2), max=dict(F=5), ohne=["nuss", "nuss_spuren"]), 4, SASHA,
           dict(ru="Са́ша бу́дет си́льным! Спаси́бо тебе́!", de="Sascha wird stark! Danke dir!"), "Er braucht Energie (Kohlenhydrate) und Eiweiß für die Muskeln – und ein bisschen Vitamine."),
    teller("natasha", "Обе́д для Ната́ши", "Mittagessen für Natascha", "Ната́ша не ест мя́со. Пригото́вь ей обе́д!", "Natascha isst kein Fleisch. Mach ihr das Mittagessen! (Eier und Milch isst sie.)",
           ["tvorog", "yaytso", "syr", "grechka", "fasol", "kartofel", "salat", "kapusta", "yabloko", "ryba", "kuritsa", "kotlety"],
           dict(min=dict(E=3, K=2, V=3), ohne=["meat", "fish"]), 4, NATASHA,
           dict(ru="Ната́ша дово́льна: без мя́са, но о́чень вку́сно!", de="Natascha ist zufrieden: ohne Fleisch, aber sehr lecker!"), "Eiweiß gibt es auch in Quark, Eiern und Bohnen."),
    teller("sasha_zavtrak", "За́втрак для Са́ши", "Frühstück für Sascha", "Са́ша не ест оре́хи. Сде́лай ему́ за́втрак!", "Sascha isst keine Nüsse. Mach ihm ein Frühstück!",
           ["kasha", "syrniki", "yaytso", "moloko", "khleb", "maslo", "yabloko", "apelsin", "tvorog", "orekhi", "shokolad", "myod"],
           dict(min=dict(K=3, E=2, V=1), max=dict(F=6), ohne=["nuss", "nuss_spuren"]), 4, SASHA,
           dict(ru="Хоро́ший за́втрак! Са́ша гото́в к дню.", de="Ein gutes Frühstück! Sascha ist bereit für den Tag."), "Schau auf die Schokolade: Da können Nüsse drin sein."),
    teller("ded", "Обе́д для де́душки", "Mittagessen für Opa", "Дед Ива́н хо́чет мя́со. Но Ве́ра говори́т: «И о́вощи то́же!»", "Opa Iwan möchte Fleisch. Aber Wera sagt: „Und Gemüse auch!“",
           ["myaso", "kotlety", "kolbasa", "kartofel", "grechka", "ris", "salat", "ogurets", "pomidor", "khleb", "smetana", "yabloko"],
           dict(min=dict(E=4, K=3, V=3), max=dict(F=5), muss=["meat"]), 4, {},
           dict(ru="Дед Ива́н дово́лен: и мя́со, и о́вощи!", de="Opa Iwan ist zufrieden: Fleisch und Gemüse!"), "Ein Fleischgericht, eine Beilage und etwas Gemüse."),
    teller("legkiy", "Лёгкий у́жин", "Leichtes Abendessen", "Ве́ра хо́чет лёгкий у́жин: ма́ло жи́ра, мно́го витами́нов.", "Wera möchte ein leichtes Abendessen: wenig Fett, viele Vitamine.",
           ["salat", "ogurets", "pomidor", "kapusta", "yagody", "yabloko", "morkov", "tvorog", "kolbasa", "maslo", "smetana", "chipsy", "vinegret"],
           dict(min=dict(V=4, B=3), max=dict(F=2)), 4, {},
           dict(ru="Лёгкий и поле́зный у́жин. Хорошо́!", de="Ein leichtes, gesundes Abendessen. Gut!"), "Gemüse und Obst – ohne viel Butter oder Wurst.", skala=10),
    teller("oba", "У́жин для Ната́ши и Са́ши", "Abendessen für Natascha und Sascha", "Ната́ша не ест мя́со и ры́бу. Са́ша не ест оре́хи. Пригото́вь у́жин для обо́их!", "Natascha isst kein Fleisch und keinen Fisch. Sascha isst keine Nüsse. Mach das Abendessen für beide!",
           ["tvorog", "yaytso", "syr", "fasol", "grechka", "makarony", "ris", "kartofel", "morkov", "apelsin", "orekhi", "kotlety", "shokolad"],
           dict(min=dict(E=3, K=3, V=2), ohne=["meat", "fish", "nuss", "nuss_spuren"]), 4, BEIDE,
           dict(ru="Всем вку́сно! Все дово́льны.", de="Allen schmeckt es! Alle sind zufrieden."), "Eiweiß ohne Fleisch: Quark, Eier, Bohnen."),
    teller("match", "Эне́ргия для ма́тча", "Energie für das Spiel", "Са́ша игра́ет матч. Ему́ нужна́ эне́ргия! Но не о́чень жи́рно.", "Sascha hat ein Spiel. Er braucht Energie! Aber nicht zu fettig.",
           ["ris", "makarony", "khleb", "kartofel", "bliny", "myod", "sok", "tvorog", "kuritsa", "chipsy", "tort", "yabloko"],
           dict(min=dict(K=6, E=2), max=dict(F=3)), 4, {},
           dict(ru="Са́ша гото́в! Наве́рное, он вы́играет.", de="Sascha ist bereit! Bestimmt gewinnt er."), "Viele Kohlenhydrate – aber wenig Fett."),
]


# ---------------------------------------------------------------------------------------------------------------
# 7. Tagesplan: je Mahlzeit ein Gericht. Werte je Portion (E, K, F, V, B), Schlagworte
GER = {
    "kasha":    dict(ru="ка́ша с молоко́м", de="Milchbrei", bild="kasha", w=(1, 2, 2, 1, 1), tags=[]),
    "syrniki":  dict(ru="сы́рники со смета́ной", de="Syrniki mit Schmand", bild="syrniki", w=(2, 2, 2, 0, 0), tags=[]),
    "yaichnitsa": dict(ru="яи́чница с хле́бом", de="Spiegelei mit Brot", bild="yaytso", w=(3, 2, 2, 1, 1), tags=[]),
    "bliny":    dict(ru="блины́ с мёдом", de="Bliny mit Honig", bild="bliny", w=(2, 3, 2, 0, 0), tags=[]),
    "tvorog_y": dict(ru="творо́г с я́годами", de="Quark mit Beeren", bild="tvorog", w=(3, 1, 2, 2, 1), tags=[]),
    "borshch":  dict(ru="борщ с мя́сом", de="Borschtsch mit Fleisch", bild="borshch", w=(2, 2, 1, 2, 2), tags=["meat"]),
    "shchi":    dict(ru="щи с мя́сом", de="Schtschi mit Fleisch", bild="shchi", w=(2, 1, 1, 2, 2), tags=["meat"]),
    "kotlety":  dict(ru="котле́ты с гре́чкой", de="Frikadellen mit Buchweizen", bild="kotlety", w=(3, 2, 2, 1, 2), tags=["meat"]),
    "pelmeni":  dict(ru="пельме́ни", de="Pelmeni", bild="pelmeni", w=(3, 3, 3, 0, 0), tags=["meat"]),
    "vinegret": dict(ru="винегре́т", de="Rote-Bete-Salat", bild="vinegret", w=(0, 1, 2, 2, 2), tags=[]),
    "grechka":  dict(ru="гре́чка с гриба́ми", de="Buchweizen mit Pilzen", bild="grechka", w=(1, 2, 1, 1, 2), tags=[]),
    "fasol":    dict(ru="фасо́ль с овоща́ми", de="Bohnen mit Gemüse", bild="fasol", w=(2, 2, 1, 2, 3), tags=[]),
    "ryba":     dict(ru="ры́ба с карто́фелем", de="Fisch mit Kartoffeln", bild="ryba", w=(3, 2, 1, 1, 1), tags=["fish"]),
    "salat":    dict(ru="сала́т", de="Gemüsesalat", bild="salat", w=(0, 1, 1, 2, 1), tags=[]),
    "pirozhki": dict(ru="пирожки́ с капу́стой", de="Piroggen mit Kohl", bild="pirozhki", w=(1, 3, 2, 1, 1), tags=[]),
}
TAG_SLOTS = [("zavtrak", "За́втрак", "Frühstück"), ("obed", "Обе́д", "Mittagessen"), ("uzhin", "У́жин", "Abendessen")]


def tag(id, titel_ru, titel_de, person_ru, person_de, slots, reg, ohne_gruende=None, danach=None, tipp=""):
    return dict(id=id, titel=dict(ru=titel_ru, de=titel_de), person=dict(ru=person_ru, de=person_de), slots=slots, regeln=reg,
                ohne_gruende=ohne_gruende or {}, danach=danach or dict(ru="Хоро́ший день!", de="Ein guter Tag!"), tipp=tipp, skala=9)


TAG_AUFGABEN = [
    tag("sasha", "День Са́ши", "Saschas Tag", "Са́ша игра́ет в футбо́л весь день. Соста́вь ему́ план на день: за́втрак, обе́д, у́жин.",
        "Sascha spielt den ganzen Tag Fußball. Stell ihm den Plan für den Tag zusammen: Frühstück, Mittagessen, Abendessen.",
        dict(zavtrak=["kasha", "syrniki", "yaichnitsa", "bliny"], obed=["borshch", "kotlety", "pelmeni", "vinegret"], uzhin=["ryba", "tvorog_y", "salat", "pirozhki"]),
        dict(min=dict(E=6, K=5, V=4, B=3), max=dict(F=5)),
        danach=dict(ru="Хоро́ший день для футболи́ста!", de="Ein guter Tag für einen Fußballer!"), tipp="Über den Tag sollen alle fünf Balken ausreichend gefüllt sein."),
    tag("natasha", "День Ната́ши", "Nataschas Tag", "Ната́ша не ест мя́со и ры́бу. Соста́вь ей план на день.",
        "Natascha isst kein Fleisch und keinen Fisch. Stell ihr den Plan für den Tag zusammen.",
        dict(zavtrak=["kasha", "syrniki", "yaichnitsa", "tvorog_y"], obed=["grechka", "fasol", "borshch", "vinegret"], uzhin=["salat", "pirozhki", "ryba", "tvorog_y"]),
        dict(min=dict(E=6, K=5, V=4, B=4), ohne=["meat", "fish"]), ohne_gruende={k: GRUND_OHNE[k] for k in ("meat", "fish")},
        danach=dict(ru="Хоро́ший день – и без мя́са!", de="Ein guter Tag – auch ohne Fleisch!"), tipp="Auch Bohnen, Quark und Eier haben Eiweiß."),
]


def tag_loesungen(t):
    """Alle Tagespläne (ein Gericht je Mahlzeit), die die Regeln erfüllen."""
    listen = [t["slots"][k] for k, _, _ in TAG_SLOTS]
    erg = []
    for kombi in itertools.product(*listen):
        s = [sum(GER[g]["w"][i] for g in kombi) for i in range(5)]
        tags = {x for g in kombi for x in GER[g]["tags"]}
        reg = t["regeln"]
        if tags & set(reg.get("ohne", [])):
            continue
        if any(s[MIX.index(kz)] < v for kz, v in reg.get("min", {}).items()):
            continue
        if any(s[MIX.index(kz)] > v for kz, v in reg.get("max", {}).items()):
            continue
        erg.append(kombi)
    return erg


# ---------------------------------------------------------------------------------------------------------------
FORMEN = [
    dict(id="karten", art="karten", titel_ru="Что в еде́?", titel_de="Die Nährstoffe", symbol="tvorog", runde=len(NU),
         text="Acht Karten: was ist das, wozu braucht man es, worin steckt es?"),
    dict(id="wozu", art="wahl", titel_ru="Для чего́?", titel_de="Wozu braucht man das?", symbol="moloko", runde=6,
         text="Was braucht man für Muskeln, Energie, Knochen, Verdauung …?", aufgaben=wozu_aufgaben()),
    dict(id="sortieren", art="wahl", titel_ru="Что в чём?", titel_de="Einsortieren", symbol="limon", runde=8,
         text="Was steckt in Quark, Brot und Butter vor allem drin – und was Gesundes in Obst und Gemüse?", aufgaben=sortieren_aufgaben()),
    dict(id="worin", art="wahl", titel_ru="В чём?", titel_de="Worin steckt das?", symbol="apelsin", runde=8,
         text="В чём мно́го белка́? В твороге́! – в + Präpositiv.", aufgaben=worin_aufgaben()),
    dict(id="mnogo", art="wahl", titel_ru="Мно́го и ма́ло", titel_de="Viel und wenig", symbol="maslo", runde=8,
         text="мно́го, ма́ло, нет + Genitiv. Und: Was ist поле́зно, was вре́дно?", aufgaben=mnogo_aufgaben()),
    dict(id="sravni", art="wahl", titel_ru="Что поле́знее?", titel_de="Was ist gesünder?", symbol="yabloko", runde=6,
         text="Vergleiche zwei Lebensmittel.", aufgaben=sravni_aufgaben()),
    dict(id="teller", art="teller", titel_ru="Таре́лка", titel_de="Den Teller füllen", symbol="tarelka", runde=4,
         text="Lege Lebensmittel auf den Teller – die Balken zeigen, was darin steckt.", aufgaben=TELLER_AUFGABEN),
    dict(id="tag", art="tag", titel_ru="План на день", titel_de="Der Tagesplan", symbol="chasy", runde=2,
         text="Frühstück, Mittag, Abend: ein ganzer Tag ohne Lücken.", aufgaben=TAG_AUFGABEN),
]
for t in TELLER_AUFGABEN:
    t["bilder"] = {i: TELLER[i] for i in t["regal"]}

BLOCK = dict(
    titel="Gesund essen",
    text="Was steckt in Weras Essen? Nährstoffe kennenlernen und einen guten Teller zusammenstellen.",
    vera=dict(ru="Дава́й посмо́трим, что в еде́!", de="Lass uns anschauen, was im Essen steckt!"),
    naehrstoffe=NU, teller_werte={k: dict(ru=v["ru"], de=v["de"], portion=v["portion"], w=list(v["w"]), tags=v["tags"]) for k, v in TELLER.items()},
    gericht_werte={k: dict(ru=v["ru"], de=v["de"], bild=v["bild"], w=list(v["w"]), tags=v["tags"]) for k, v in GER.items()},
    meter=[dict(k=a, ru=b, de=c, farbe=d) for a, b, c, d in METER], mangel={k: dict(ru=v[0], de=v[1]) for k, v in MANGEL.items()},
    ueber={k: dict(ru=v[0], de=v[1]) for k, v in UEBER.items()},
    lebensmittel={k: dict(ru=v[0], de=v[4]) for k, v in LM.items()},
    gruende=GRUND_OHNE, tag_slots=[dict(id=a, ru=b, de=c) for a, b, c in TAG_SLOTS],
    formen=FORMEN,
)
for f in FORMEN:                    # Teller/Tag: Daten stehen oben (teller_werte/gericht_werte), die Aufgabe nennt nur ids
    if f["art"] == "teller":
        for t in f["aufgaben"]:
            t.pop("bilder", None)

BILD_IDS = None


def pruefe(block, ids):
    fehler = []
    try:
        import vkus
        bild_ids = vkus.BILD_IDS
    except Exception:
        import importlib.util, os
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vkus.py")
        spec = importlib.util.spec_from_file_location("kukhnya_vkus_hilf", p)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        bild_ids = m.BILD_IDS
    bild_ids = set(bild_ids) | {"sakhar_zusatz", "kholodilnik"}

    AKZ = "\u0301"
    def ohne_akzent(t):
        for w in re.findall(r"(?<![-А-Яа-яЁё\u0301])[А-Яа-яЁё\u0301]+", t):
            if len(re.findall(r"[аеёиоуыэюяАЕЁИОУЫЭЮЯ]", w)) >= 2 and AKZ not in w and "ё" not in w.lower():
                return w
        return None
    def lauf(wo, x):
        if isinstance(x, str):
            if re.search(r"[А-Яа-яЁё]", x):
                w = ohne_akzent(x)
                if w:
                    fehler.append(f"{wo}: „{w}“ ohne Betonung in „{x}“")
        elif isinstance(x, dict):
            for k, v in x.items():
                lauf(wo + "." + str(k) if k in ("id",) else wo, v)
        elif isinstance(x, list):
            for v in x:
                lauf(wo, v)
    lauf("zdorovye", block)

    def bild_ok(wo, i):
        if i not in bild_ids:
            fehler.append(f"{wo}: Bild-id {i!r} unbekannt")
    for f in block["formen"]:
        w = f"zdorovye.{f['id']}"
        for k in ("id", "art", "titel_ru", "titel_de", "text", "symbol"):
            if not f.get(k):
                fehler.append(f"{w}: {k} fehlt")
        bild_ok(w, f.get("symbol"))
        if f["art"] == "wahl":
            if len({a["id"] for a in f["aufgaben"]}) != len(f["aufgaben"]):
                fehler.append(f"{w}: doppelte Aufgaben-ids")
            for a in f["aufgaben"]:
                wa = f"{w}.{a['id']}"
                for b in a["bild"]:
                    bild_ok(wa, b)
                if not (a["frage"]["ru"] and a["frage"]["de"] and a["danach"]["ru"] and a["danach"]["de"] and a.get("tipp")):
                    fehler.append(f"{wa}: frage, danach und tipp nötig")
                if len([o for o in a["optionen"] if o.get("ok")]) != 1:
                    fehler.append(f"{wa}: genau eine richtige Option nötig")
                if not 2 <= len(a["optionen"]) <= 4:
                    fehler.append(f"{wa}: 2–4 Optionen nötig")
                if len({o["ru"] for o in a["optionen"]}) != len(a["optionen"]):
                    fehler.append(f"{wa}: doppelte Optionen")
                for o in a["optionen"]:
                    if not o.get("de"):
                        fehler.append(f"{wa}: Option {o['ru']!r} ohne Übersetzung")
                    if not o.get("ok") and not o.get("hinweis"):
                        fehler.append(f"{wa}: falsche Option {o['ru']!r} ohne Hinweis")
                    if o.get("bild"):
                        bild_ok(wa, o["bild"])
        elif f["art"] == "teller":
            for t in f["aufgaben"]:
                wt = f"{w}.{t['id']}"
                for i in t["regal"]:
                    if i not in TELLER:
                        fehler.append(f"{wt}: {i!r} fehlt in TELLER")
                    else:
                        bild_ok(wt, i)
                reg = t["regeln"]
                for tg in reg.get("ohne", []):
                    if tg not in t["ohne_gruende"]:
                        fehler.append(f"{wt}: Grund für ohne-{tg} fehlt")
                loes = pruefe_loesbar(t, reg)
                if len(loes) < 3:
                    fehler.append(f"{wt}: nur {len(loes)} Lösungen")
                ohne = [i for i in t["regal"] if set(TELLER[i]["tags"]) & set(reg.get("ohne", []))]
                if reg.get("ohne") and not ohne:
                    fehler.append(f"{wt}: kein verbotenes Ding im Regal (keine Falle)")
        elif f["art"] == "tag":
            for t in f["aufgaben"]:
                wt = f"{w}.{t['id']}"
                for k, lst in t["slots"].items():
                    for g in lst:
                        if g not in GER:
                            fehler.append(f"{wt}: Gericht {g!r} fehlt")
                        else:
                            bild_ok(wt, GER[g]["bild"])
                n = len(tag_loesungen(t))
                if n < 2:
                    fehler.append(f"{wt}: nur {n} Lösungen")
        elif f["art"] == "karten":
            for n in block["naehrstoffe"]:
                for b in n["bsp"]:
                    bild_ok(w, b)
    return fehler
