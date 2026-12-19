"""Erzeugt module/muzhskaya/modul.json und inhalt.json (Herrenmode im GUM).

Geübt wird die Angleichung nach dem Genus: э́тот/э́та/э́то/э́ти + Adjektiv,
ну́жен/нужна́/ну́жно/нужны́, нра́вится/нра́вятся, сто́ит/сто́ят und die Kurzformen
вели́к/мал. Alle Formen entstehen hier aus wenigen Tabellen, damit sie einheitlich
sind. Aufruf aus dem Gorod-Ordner:
    python werkzeuge/muzhskaya_inhalt.py
"""
import json, os, re
B =os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "module", "muzhskaya")
os.makedirs(os.path.join(B, "grafik"), exist_ok=True)

modul = {
  "titel": {"ru": "мужска́я оде́жда", "de": "Herrenmode"},
  "praeposition": "в",
  "satz_hin": "Я иду́ в отде́л мужско́й оде́жды.",
  "satz_hin_de": "Ich gehe in die Herrenabteilung.",
  "stufen": ["entdecken", "hoeren", "poryadok", "naryad", "theke", "anprobe", "kasse", "atele"],
  # Schalter-Stufen tragen feste Namen; hier bekommen sie eigene Titel
  "stufen_titel": {"poryadok": "Aufräumen", "naryad": "Einkleiden", "theke": "Auswählen", "anprobe": "Anprobe",
                   "kasse": "Kasse", "atele": "Maßatelier"},
  "grafik": {"aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg", "raum3d": "raum3d.js",
             "raum3d_laden": {"zeichen": "🧥", "text": "Der Herrenausstatter wird eingeräumt …"}},
  "farbe": "#2b4a6b",
  "breite": 250
}

W = [  # id, ru, de, genus, Satz, Hinweis
 ("kostyum", "костю́м", "der Anzug", "m", "Костю́мы вися́т на ве́шалке.", "Plural: костю́мы. Zum Anzug gehören пиджа́к и брю́ки."),
 ("pidzhak", "пиджа́к", "das Sakko", "m", "Э́тот пиджа́к кори́чневый.", "Plural: пиджаки́ – die Betonung wandert ans Ende"),
 ("bryuki", "брю́ки", "die Hose", "pl", "Э́ти брю́ки чёрные.", "nur im Plural: э́ти брю́ки, они́ мне велики́"),
 ("rubashka", "руба́шка", "das Hemd", "f", "Руба́шки лежа́т на по́лке.", "э́та бе́лая руба́шка; fünf Hemden: пять руба́шек"),
 ("sviter", "сви́тер", "der Pullover", "m", "Э́тот зелёный сви́тер о́чень тёплый.", "Plural: сви́теры"),
 ("dzhinsy", "джи́нсы", "die Jeans", "pl", "Джи́нсы лежа́т на ни́жней по́лке.", "nur im Plural: э́ти си́ние джи́нсы"),
 ("palto", "пальто́", "der Mantel", "n", "Э́то пальто́ бе́жевое.", "unveränderlich und sächlich: э́то пальто́, в пальто́, без пальто́"),
 ("kurtka", "ку́ртка", "die Jacke", "f", "Э́та ку́ртка зелёная и о́чень тёплая.", "в ку́ртке – in der Jacke"),
 ("botinki", "боти́нки", "die Schuhe", "pl", "Боти́нки стоя́т на по́лке.", "Singular: боти́нок; ein Paar Schuhe: па́ра боти́нок"),
 ("galstuk", "га́лстук", "die Krawatte", "m", "Га́лстуки вися́т на сто́йке.", "Achtung: га́лстук ist männlich – э́тот кра́сный га́лстук"),
 ("remen", "реме́нь", "der Gürtel", "m", "Ремни́ лежа́т на столе́.", "Das е fällt weg: ремни́, без ремня́"),
 ("noski", "носки́", "die Socken", "pl", "Носки́ лежа́т в коро́бке.", "Singular: носо́к; zwei Paar Socken: две па́ры носко́в"),
 ("shapka", "ша́пка", "die Mütze", "f", "Э́та ша́пка се́рая и тёплая.", "Akkusativ: Я беру́ ша́пку."),
 ("sharf", "шарф", "der Schal", "m", "Э́тот шарф кра́сный.", "Plural: ша́рфы – die Betonung bleibt auf dem Stamm"),
 ("razmer", "разме́р", "die Größe", "m", "Како́й у вас разме́р?", "Größen sagt man mit der Ordnungszahl: пятидеся́тый разме́р = Größe 50"),
 ("zerkalo", "зе́ркало", "der Spiegel", "n", "Зе́ркало стои́т у приме́рочной.", "в зе́ркале – im Spiegel"),
 ("primerochnaya", "приме́рочная", "die Umkleidekabine", "f", "Приме́рочная – сле́ва.", "eigentlich ein Adjektiv: в приме́рочной – in der Kabine"),
 ("kassa", "ка́сса", "die Kasse", "f", "Ка́сса – спра́ва.", "Plural: ка́ссы"),
 ("prodavets", "продаве́ц", "der Verkäufer", "m", "Продаве́ц о́чень ве́жливый.", "Das е fällt weg: продавца́. Weiblich: продавщи́ца"),
 ("kassirsha", "касси́рша", "die Kassiererin", "f", "Касси́рша сиди́т за ка́ссой.", "auch: касси́р – für Männer und Frauen"),
]

# ------------------------------------------------------------------ Formen nach Genus
GI = {"m": 0, "f": 1, "n": 2, "pl": 3}
GENUS_DE = {"m": "männlich", "f": "weiblich", "n": "sächlich", "pl": "Plural"}
DEM = ("э́тот", "э́та", "э́то", "э́ти")
KAKOY = ("Како́й", "Кака́я", "Како́е", "Каки́е")
NUZHEN = ("ну́жен", "нужна́", "ну́жно", "нужны́")
PRON = ("он", "она́", "оно́", "они́")
VELIK = ("вели́к", "велика́", "велико́", "велики́")
MAL = ("мал", "мала́", "мало́", "малы́")
BOLSHOY = ("большо́й", "больша́я", "большо́е", "больши́е")
MALENKIY = ("ма́ленький", "ма́ленькая", "ма́ленькое", "ма́ленькие")
REIHE = "ну́жен – m, нужна́ – f, ну́жно – n, нужны́ – Pl."

FARBEN = {  # m, f, n, pl – deutsch
 "seryy": (("се́рый", "се́рая", "се́рое", "се́рые"), "grau"),
 "siniy": (("си́ний", "си́няя", "си́нее", "си́ние"), "blau"),
 "chernyy": (("чёрный", "чёрная", "чёрное", "чёрные"), "schwarz"),
 "belyy": (("бе́лый", "бе́лая", "бе́лое", "бе́лые"), "weiß"),
 "korichnevyy": (("кори́чневый", "кори́чневая", "кори́чневое", "кори́чневые"), "braun"),
 "zelenyy": (("зелёный", "зелёная", "зелёное", "зелёные"), "grün"),
 "bezhevyy": (("бе́жевый", "бе́жевая", "бе́жевое", "бе́жевые"), "beige"),
 "goluboy": (("голубо́й", "голуба́я", "голубо́е", "голубы́е"), "hellblau"),
 "krasnyy": (("кра́сный", "кра́сная", "кра́сное", "кра́сные"), "rot"),
}

WAREN = {  # Nominativ, Plural (für „Вот …:“), Akkusativ, Genus, deutsch, Akk. deutsch, Pronomen deutsch, Preis
 "kostyum": ("костю́м", "костю́мы", "костю́м", "m", "Anzug", "einen Anzug", ("er", "ist"), 5900),
 "kurtka": ("ку́ртка", "ку́ртки", "ку́ртку", "f", "Jacke", "eine Jacke", ("sie", "ist"), 3900),
 "bryuki": ("брю́ки", "брю́ки", "брю́ки", "pl", "Hose", "eine Hose", ("sie", "ist"), 2900),
 "palto": ("пальто́", "пальто́", "пальто́", "n", "Mantel", "einen Mantel", ("er", "ist"), 5900),
 "dzhinsy": ("джи́нсы", "джи́нсы", "джи́нсы", "pl", "Jeans", "eine Jeans", ("sie", "ist"), 2700),
 "sviter": ("сви́тер", "сви́теры", "сви́тер", "m", "Pullover", "einen Pullover", ("er", "ist"), 2400),
 "botinki": ("боти́нки", "боти́нки", "боти́нки", "pl", "Schuhe", "Schuhe", ("sie", "sind"), 3900),
 "galstuk": ("га́лстук", "га́лстуки", "га́лстук", "m", "Krawatte", "eine Krawatte", ("sie", "ist"), 900),
 "shapka": ("ша́пка", "ша́пки", "ша́пку", "f", "Mütze", "eine Mütze", ("sie", "ist"), 800),
 "remen": ("реме́нь", "ремни́", "реме́нь", "m", "Gürtel", "einen Gürtel", ("er", "ist"), 1200),
 "sharf": ("шарф", "ша́рфы", "шарф", "m", "Schal", "einen Schal", ("er", "ist"), 1100),
 "rubashka": ("руба́шка", "руба́шки", "руба́шку", "f", "Hemd", "ein Hemd", ("es", "ist"), 1500),
 "noski": ("носки́", "носки́", "носки́", "pl", "Socken", "Socken", ("sie", "sind"), 300),
}

# Größen als Ordnungszahl (разме́р ist männlich) und als Grundzahl (typischer Fehler)
GROESSE = {
 40: ("сороково́й", "со́рок"), 41: ("со́рок пе́рвый", "со́рок оди́н"), 42: ("со́рок второ́й", "со́рок два"), 43: ("со́рок тре́тий", "со́рок три"), 44: ("со́рок четвёртый", "со́рок четы́ре"),
 46: ("со́рок шесто́й", "со́рок шесть"), 48: ("со́рок восьмо́й", "со́рок во́семь"), 50: ("пятидеся́тый", "пятьдеся́т"),
 52: ("пятьдеся́т второ́й", "пятьдеся́т два"), 54: ("пятьдеся́т четвёртый", "пятьдеся́т четы́ре"),
 56: ("пятьдеся́т шесто́й", "пятьдеся́т шесть"),
}

HUNDERTER = ["", "сто", "две́сти", "три́ста", "четы́реста", "пятьсо́т", "шестьсо́т", "семьсо́т", "восемьсо́т", "девятьсо́т"]
TAUSEND_AKK = {1: "ты́сячу", 2: "две ты́сячи", 3: "три ты́сячи", 4: "четы́ре ты́сячи", 5: "пять ты́сяч",
               6: "шесть ты́сяч", 7: "семь ты́сяч", 8: "во́семь ты́сяч", 9: "де́вять ты́сяч"}

def preis_akk(n):
    """Preis im Akkusativ (nach сто́ит): 1500 → „ты́сячу пятьсо́т рубле́й“. Nur volle Hunderter."""
    assert n % 100 == 0 and 100 <= n < 10000
    t, h = divmod(n, 1000)
    teile = ([TAUSEND_AKK[t]] if t else []) + ([HUNDERTER[h // 100]] if h else [])
    return " ".join(teile) + " рубле́й"

def gross(t): return t[0].upper() + t[1:]

def form(tabelle, g): return tabelle[GI[g]]

def anderes_genus(g):
    """Für Fehler-Antworten: das Genus, mit dem man das Wort am ehesten verwechselt."""
    return {"m": "f", "f": "m", "n": "m", "pl": "f"}[g]

def nrav(g): return "нра́вятся" if g == "pl" else "нра́вится"
def stoit(g): return "сто́ят" if g == "pl" else "сто́ит"   # kosten – nicht стои́т/стоя́т (stehen)

# ------------------------------------------------------------------ Felder für die Schalter-Stufen
def feld_brauche(ware, farbe, andere_ware, zweite):
    nom, _, _, g, de, de_akk, _, _ = WAREN[ware]
    vor = "Да, мне ещё" if zweite else "Мне"
    de_vor = "Ja, ich brauche noch" if zweite else "Ich brauche"
    richtig = {"text": f"{vor} {form(NUZHEN, g)} {nom}.", "de": f"{de_vor} {de_akk}."}
    falsche_form = "нужна́" if g == "m" else "ну́жен"
    falsch = [{"text": f"{vor} {falsche_form} {nom}.", "de": f"{de_vor} {de_akk}.",
               "hinweis": f"{nom} ist {GENUS_DE[g]}: {form(NUZHEN, g)} {nom}. ({REIHE})"}]
    a_nom, _, _, a_g, _, a_de_akk, _, _ = WAREN[andere_ware]
    if zweite:
        falsch.append({"text": f"{vor} {form(NUZHEN, a_g)} {a_nom}.", "de": f"{de_vor} {a_de_akk}.",
                       "hinweis": f"Das hast du schon gefunden. Laut Zettel brauchst du noch {de_akk}."})
        falsch.append({"text": "Нет, спаси́бо, э́то всё.", "de": "Nein danke, das ist alles.",
                       "hinweis": f"Laut Zettel brauchst du noch {de_akk}."})
    else:
        falsch.append({"text": f"{vor} {form(NUZHEN, a_g)} {a_nom}.", "de": f"{de_vor} {a_de_akk}.",
                       "hinweis": f"Laut Zettel suchst du zuerst {de_akk}."})
        if g == "m":
            falsch.append({"text": f"Я ну́жен {nom}.", "de": f"{de_vor} {de_akk}.",
                           "hinweis": f"„Ich brauche“ heißt мне ну́жен … (wörtlich: mir ist nötig). Я ну́жен hieße „ich werde gebraucht“."})
        elif g == "pl":
            falsch.append({"text": f"{vor} нужна́ {nom}.", "de": f"{de_vor} {de_akk}.",
                           "hinweis": f"{nom} ist Plural: нужны́ {nom}. ({REIHE})"})
        else:
            falsch.append({"text": f"{vor} нужны́ {nom}.", "de": f"{de_vor} {de_akk}.",
                           "hinweis": f"Ein Stück → Singular: {form(NUZHEN, g)} {nom}. нужны́ steht beim Plural."})
    return {"richtig": richtig, "falsch": falsch}

def de_gefallen(ware, farbe_de):
    # „beige“ bleibt ohne Endung: dieser beige Mantel
    return DE_GEFALLEN[ware].format(f=farbe_de).replace("beigee", "beige")

def feld_gefallen(ware, farbe, andere_farbe):
    nom, _, _, g, de, _, _, _ = WAREN[ware]
    adj, farbe_de = FARBEN[farbe]
    adj2, farbe2_de = FARBEN[andere_farbe]
    dem, a = form(DEM, g), form(adj, g)
    richtig = {"text": f"Мне {nrav(g)} {dem} {a} {nom}.", "de": de_gefallen(ware, farbe_de)}
    if g == "pl":
        falsch = [
          {"text": f"Мне нра́вится {dem} {a} {nom}.", "de": de_gefallen(ware, farbe_de),
           "hinweis": f"{nom} ist Plural – also auch das Verb: нра́вятся."},
          {"text": f"Мне нра́вятся {dem} {adj[0]} {nom}.", "de": de_gefallen(ware, farbe_de),
           "hinweis": f"Das Adjektiv richtet sich nach {nom} (Plural): {a}."},
        ]
    else:
        g2 = anderes_genus(g)
        falsch = [
          {"text": f"Мне нра́вится {form(DEM, g2)} {form(adj, g2)} {nom}.", "de": de_gefallen(ware, farbe_de),
           "hinweis": f"{nom} ist {GENUS_DE[g]}: {dem} {a} {nom}. (э́тот – m, э́та – f, э́то – n, э́ти – Pl.)"},
          {"text": f"Мне нра́вятся {dem} {a} {nom}.", "de": de_gefallen(ware, farbe_de),
           "hinweis": f"Ein Stück → Singular: нра́вится. нра́вятся steht nur beim Plural."},
        ]
    falsch.append({"text": f"Мне {nrav(g)} {dem} {form(adj2, g)} {nom}.", "de": de_gefallen(ware, farbe2_de),
                   "hinweis": f"Laut Zettel: {farbe_de} – {a}."})
    return {"richtig": richtig, "falsch": falsch}

# „Mir gefällt dieser graue Anzug.“ – deutsche Adjektiv-Endungen von Hand
DE_GEFALLEN = {
 "kostyum": "Mir gefällt dieser {f}e Anzug.", "kurtka": "Mir gefällt diese {f}e Jacke.",
 "bryuki": "Mir gefällt diese {f}e Hose.", "palto": "Mir gefällt dieser {f}e Mantel.",
 "dzhinsy": "Mir gefällt diese {f}e Jeans.", "sviter": "Mir gefällt dieser {f}e Pullover.",
 "botinki": "Mir gefallen diese {f}en Schuhe.", "galstuk": "Mir gefällt diese {f}e Krawatte.",
 "shapka": "Mir gefällt diese {f}e Mütze.", "remen": "Mir gefällt dieser {f}e Gürtel.",
 "sharf": "Mir gefällt dieser {f}e Schal.", "rubashka": "Mir gefällt dieses {f}e Hemd.",
 "noski": "Mir gefallen diese {f}en Socken.",
}

def feld_preis(ware):
    nom, _, _, g, de, _, _, _ = WAREN[ware]
    dem = form(DEM, g)
    richtig = {"text": f"Ско́лько {stoit(g)} {dem} {nom}?", "de": DE_PREIS[ware]}
    if g == "pl":
        falsch = [{"text": f"Ско́лько сто́ит {dem} {nom}?", "de": DE_PREIS[ware], "hinweis": f"{nom} ist Plural: Ско́лько сто́ят …?"},
                  {"text": f"Ско́лько сто́ят э́то {nom}?", "de": DE_PREIS[ware], "hinweis": f"Vor einem Plural steht э́ти: э́ти {nom}."},
                  {"text": f"Ско́лько стоя́т {dem} {nom}?", "de": DE_PREIS[ware],
                   "hinweis": "Achtung Betonung: стоя́т (hinten betont) heißt „sie stehen“. Kosten: сто́ят."}]
    else:
        g2 = anderes_genus(g)
        falsch = [{"text": f"Ско́лько сто́ят {dem} {nom}?", "de": DE_PREIS[ware], "hinweis": "Ein Stück → сто́ит. сто́ят steht nur beim Plural."},
                  {"text": f"Ско́лько сто́ит {form(DEM, g2)} {nom}?", "de": DE_PREIS[ware], "hinweis": f"{nom} ist {GENUS_DE[g]}: {dem} {nom}."},
                  {"text": f"Ско́лько стои́т {dem} {nom}?", "de": DE_PREIS[ware],
                   "hinweis": "Achtung Betonung: стои́т (hinten betont) heißt „steht“. Kosten: сто́ит."}]
    return {"richtig": richtig, "falsch": falsch}

DE_PREIS = {
 "kostyum": "Was kostet dieser Anzug?", "kurtka": "Was kostet diese Jacke?", "bryuki": "Was kostet diese Hose?",
 "palto": "Was kostet dieser Mantel?", "dzhinsy": "Was kostet diese Jeans?", "sviter": "Was kostet dieser Pullover?",
 "botinki": "Was kosten diese Schuhe?",
}

# Akkusativ mit bestimmtem Artikel: „Sie probieren den Anzug an.“
DE_DEN = {"kostyum": "den Anzug", "kurtka": "die Jacke", "bryuki": "die Hose", "palto": "den Mantel",
          "dzhinsy": "die Jeans", "sviter": "den Pullover", "botinki": "die Schuhe"}

def feld_groesse(groesse, daneben):
    ordnung, grund = GROESSE[groesse]
    return {"richtig": {"text": f"У меня́ {ordnung} разме́р.", "de": f"Ich habe Größe {groesse}."},
            "falsch": [
              {"text": f"У меня́ {grund} разме́р.", "de": f"Ich habe Größe {groesse}.",
               "hinweis": f"Größen sagt man mit der Ordnungszahl: {ordnung} разме́р (wörtlich: die {groesse}. Größe)."},
              {"text": f"У меня́ {GROESSE[daneben][0]} разме́р.", "de": f"Ich habe Größe {daneben}.",
               "hinweis": f"Laut Zettel hast du Größe {groesse}."},
              {"text": f"Я {ordnung} разме́р.", "de": f"Ich habe Größe {groesse}.",
               "hinweis": f"„Ich habe Größe …“ heißt: У меня́ {ordnung} разме́р."}]}

def feld_passt(ware, zu_gross):
    nom, _, _, g, de, _, (er, ist), _ = WAREN[ware]
    p, kurz, gegen = form(PRON, g), form(VELIK if zu_gross else MAL, g), form(MAL if zu_gross else VELIK, g)
    lang = form(BOLSHOY if zu_gross else MALENKIY, g)
    gross_de, klein_de = ("zu groß", "zu klein") if zu_gross else ("zu klein", "zu groß")
    reihe = "вели́к – m, велика́ – f, велико́ – n, велики́ – Pl." if zu_gross else "мал – m, мала́ – f, мало́ – n, малы́ – Pl."
    if g == "pl":
        genus_falsch = {"text": f"Нет, он мне {(VELIK if zu_gross else MAL)[0]}.", "de": f"Nein, {er} {ist} mir {gross_de}.",
                        "hinweis": f"{nom} ist Plural: {p} мне {kurz}. ({reihe})"}
    else:
        g2 = anderes_genus(g)
        genus_falsch = {"text": f"Нет, {form(PRON, g2)} мне {form(VELIK if zu_gross else MAL, g2)}.", "de": f"Nein, {er} {ist} mir {gross_de}.",
                        "hinweis": f"{nom} ist {GENUS_DE[g]}: {p} мне {kurz}. ({reihe})"}
    return {"richtig": {"text": f"Нет, {p} мне {kurz}.", "de": f"Nein, {er} {ist} mir {gross_de}."},
            "falsch": [
              genus_falsch,
              {"text": f"Нет, {p} мне {gegen}.", "de": f"Nein, {er} {ist} mir {klein_de}.",
               "hinweis": f"Laut Zettel: {gross_de} – {kurz}."},
              {"text": f"Нет, {p} мне {lang}.", "de": f"Nein, {er} {ist} für mich {'groß' if zu_gross else 'klein'}.",
               "hinweis": f"„{gross_de.capitalize()}“ ist die Kurzform {kurz}. {lang} heißt einfach „{'groß' if zu_gross else 'klein'}“."}]}

def feld_passt2(ware, zu_gross):
    nom, _, _, g, de, _, (er, ist), _ = WAREN[ware]
    p = form(PRON, g)
    falsch_p = "он" if g == "pl" else form(PRON, anderes_genus(g))
    passt_de = "passen" if ist == "sind" else "passt"
    return {"richtig": {"text": f"Тепе́рь {p} мне как раз!", "de": f"Jetzt {passt_de} {er} genau!"},
            "falsch": [
              {"text": f"Тепе́рь {falsch_p} мне как раз!", "de": f"Jetzt {passt_de} {er} genau!",
               "hinweis": f"{nom} ist {GENUS_DE[g]}: {p}."},
              {"text": f"Тепе́рь {p} мне {form(MAL if zu_gross else VELIK, g)}.", "de": f"Jetzt {ist} {er} mir {'zu klein' if zu_gross else 'zu groß'}.",
               "hinweis": "Laut Zettel passt die zweite Größe genau: как раз."}]}

# ------------------------------------------------------------------ Kunden
def kunde(id, ware1, farbe1, falschfarbe1, groesse, zu_gross, ware2, farbe2, falschfarbe2, zahlart, farben_zeigen1, farben_zeigen2):
    nom1, _, akk1, g1, de1, _, _, preis1 = WAREN[ware1]
    nom2, _, _, g2, de2, _, _, preis2 = WAREN[ware2]
    # Schuhe gibt es in ganzen Nummern, Kleidung in geraden
    schritt = 1 if ware1 == "botinki" else 2
    zweite = groesse - schritt if zu_gross else groesse + schritt
    daneben = groesse + 2 if zu_gross else groesse - 2   # falsche Größe in der Auswahl

    def zeigen(ware, farben):
        nom, pl, _, g, *_ = WAREN[ware]
        fs = [form(FARBEN[f][0], g) for f in farben]
        return f"Вот {pl}: {fs[0]}, {fs[1]} и {fs[2]}. {form(KAKOY, g)} вам {nrav(g)}?"

    def zeigen_de(ware, farben):
        de_pl = {"kostyum": "die Anzüge", "kurtka": "die Jacken", "bryuki": "die Hosen", "palto": "die Mäntel",
                 "dzhinsy": "die Jeans", "sviter": "die Pullover", "botinki": "die Schuhe", "galstuk": "die Krawatten",
                 "shapka": "die Mützen", "remen": "die Gürtel", "sharf": "die Schals", "rubashka": "die Hemden",
                 "noski": "die Socken"}[ware]
        fs = [FARBEN[f][1] for f in farben]
        # Die Frage zeigt, welches Wort gemeint ist (Genus des deutschen Wortes): Welcher Anzug / Welche Krawatte / Welches Hemd
        frage = {"kostyum": "Welcher gefällt", "kurtka": "Welche gefällt", "bryuki": "Welche gefallen", "palto": "Welcher gefällt",
                 "dzhinsy": "Welche gefallen", "sviter": "Welcher gefällt", "botinki": "Welche gefallen", "galstuk": "Welche gefällt",
                 "shapka": "Welche gefällt", "remen": "Welcher gefällt", "sharf": "Welcher gefällt", "rubashka": "Welches gefällt",
                 "noski": "Welche gefallen"}[ware]
        return f"Hier sind {de_pl}: {fs[0]}, {fs[1]} und {fs[2]}. {frage} Ihnen?"

    adj1 = form(FARBEN[farbe1][0], g1)
    adj2 = form(FARBEN[farbe2][0], g2)
    groesse_wort = "Schuhgröße" if ware1 == "botinki" else "Größe"
    return {
      "id": id, "geschlecht": "m", "zahlart": zahlart,
      "p": {
        "zeigen1": zeigen(ware1, farben_zeigen1), "zeigen1_de": zeigen_de(ware1, farben_zeigen1),
        "zeigen2": zeigen(ware2, farben_zeigen2), "zeigen2_de": zeigen_de(ware2, farben_zeigen2),
        "preis1": f"{gross(form(PRON, g1))} {stoit(g1)} {preis_akk(preis1)}.",
        "preis1_de": f"{'Sie kosten' if ware1 == 'botinki' else 'Das kostet'} {preis1} Rubel.",
        "anprobe": f"{gross(akk1)} мо́жно приме́рить. Приме́рочная – сле́ва.",   # приме́рить что? → Akkusativ (ку́ртку)
        "anprobe_de": f"{gross(DE_DEN[ware1])} können Sie anprobieren. Die Umkleidekabine ist links.",
        "akk1": akk1, "akk1_de": DE_DEN[ware1],
        "bringe": f"Поня́тно. Сейча́с принесу́ разме́р {'поме́ньше' if zu_gross else 'побо́льше'}.",
        "bringe_de": f"Verstehe. Ich bringe Ihnen gleich eine Nummer {'kleiner' if zu_gross else 'größer'}.",
      },
      "zettel": {
        "theke": [f"Du suchst: {de1} – {FARBEN[farbe1][1]}", f"Dazu: {de2} – {FARBEN[farbe2][1]}"],
        "anprobe": [f"Deine {groesse_wort}: {groesse}",
                       f"{groesse_wort} {groesse} ist {'zu groß' if zu_gross else 'zu klein'}",
                       f"{groesse_wort} {zweite} passt genau"],
        "kasse": [f"{de1} und {de2}", f"Bezahlen: {'bar' if zahlart == 'bar' else 'mit Karte'}"],
      },
      "felder": {
        "brauche1": feld_brauche(ware1, farbe1, ware2, False),
        "gefallen1": feld_gefallen(ware1, farbe1, falschfarbe1),
        "preis1": feld_preis(ware1),
        "brauche2": feld_brauche(ware2, farbe2, ware1, True),
        "gefallen2": feld_gefallen(ware2, farbe2, falschfarbe2),
        "groesse": feld_groesse(groesse, daneben),
        "passt1": feld_passt(ware1, zu_gross),
        "passt2": feld_passt2(ware1, zu_gross),
      },
      "posten": [{"ru": f"{nom1} {adj1}, разм. {zweite}", "preis": preis1}, {"ru": f"{nom2} {adj2}", "preis": preis2}],
      "preis": preis1 + preis2,
    }

R = [
 kunde("k1", "kostyum", "seryy", "chernyy", 50, True, "galstuk", "siniy", "krasnyy", "bar",
       ["seryy", "siniy", "chernyy"], ["krasnyy", "siniy", "zelenyy"]),
 kunde("k2", "kurtka", "korichnevyy", "zelenyy", 52, False, "shapka", "seryy", "chernyy", "karte",
       ["zelenyy", "chernyy", "korichnevyy"], ["chernyy", "seryy", "siniy"]),
 kunde("k3", "bryuki", "chernyy", "seryy", 48, True, "rubashka", "belyy", "goluboy", "bar",
       ["chernyy", "seryy", "bezhevyy"], ["belyy", "goluboy", "krasnyy"]),
 kunde("k4", "palto", "bezhevyy", "chernyy", 52, False, "sharf", "krasnyy", "seryy", "bar",
       ["chernyy", "seryy", "bezhevyy"], ["seryy", "krasnyy", "siniy"]),
 kunde("k5", "dzhinsy", "siniy", "chernyy", 50, False, "remen", "korichnevyy", "chernyy", "karte",
       ["siniy", "chernyy", "belyy"], ["chernyy", "korichnevyy", "seryy"]),
 kunde("k6", "sviter", "zelenyy", "seryy", 52, True, "rubashka", "goluboy", "belyy", "bar",
       ["seryy", "zelenyy", "krasnyy"], ["belyy", "goluboy", "seryy"]),
 kunde("k7", "botinki", "chernyy", "korichnevyy", 42, False, "noski", "chernyy", "siniy", "karte",
       ["chernyy", "korichnevyy", "seryy"], ["siniy", "chernyy", "seryy"]),
]

# ================================================================== Neue Stufen (Herrenmode in 3D)
# Betonung: in den neuen Texten steht ein ' hinter dem betonten Vokal; betone() macht daraus U+0301.
def betone(x):
    if isinstance(x, str):
        return re.sub("(?<=[аеёиоуыэюяАЕЁИОУЫЭЮЯ])'", "́", x)
    if isinstance(x, dict):
        return {k: betone(v) for k, v in x.items()}
    if isinstance(x, list):
        return [betone(v) for v in x]
    return x

# Farbpalette der Kleiderkammer (verbindlich)
FARBE_HEX = {"seryy": "#6d737c", "siniy": "#2b5fa8", "chernyy": "#26262c", "belyy": "#f4f1ea", "korichnevyy": "#7a4e2d",
             "zelenyy": "#3f7d4e", "bezhevyy": "#cdb48c", "goluboy": "#9cc3e2", "krasnyy": "#c8302a"}
W_NOM = {w[0]: w[1] for w in W}
W_G = {w[0]: w[3] for w in W}
W_DE = {w[0]: w[2] for w in W}

def akk_adj(adj, g):
    f = adj[GI[g]]
    if g == "f":
        if f.endswith("а\u0301я"):
            f = f[:-3] + "у\u0301ю"
        elif f.endswith("яя"):
            f = f[:-2] + "юю"
        else:
            f = f[:-2] + "ую"
    return f

# ------------------------------------------------------------------ naryad: Einkleiden
# Wort-id → (Art in der Kleiderkammer, Farbe, deutsch mit Farbe im Akkusativ)
TEILE = {
 "kostyum": ("anzug", "seryy", "den grauen Anzug"), "pidzhak": ("sakko", "korichnevyy", "das braune Sakko"),
 "bryuki": ("hose", "chernyy", "die schwarze Hose"), "rubashka": ("hemd", "belyy", "das weiße Hemd"),
 "sviter": ("pulli", "zelenyy", "den grünen Pullover"), "dzhinsy": ("jeans", "siniy", "die blaue Jeans"),
 "palto": ("mantel", "bezhevyy", "den beigen Mantel"), "kurtka": ("jacke", "zelenyy", "die grüne Jacke"),
 "botinki": ("schuhe", "chernyy", "die schwarzen Schuhe"), "galstuk": ("krawatte", "krasnyy", "die rote Krawatte"),
 "remen": ("guertel", "korichnevyy", "den braunen Gürtel"), "noski": ("socken", "chernyy", "die schwarzen Socken"),
 "shapka": ("muetze", "seryy", "die graue Mütze"), "sharf": ("schal", "krasnyy", "den roten Schal"),
}
SLOT = {"anzug": {"jacke", "unten"}, "sakko": {"jacke"}, "hose": {"unten"}, "jeans": {"unten"}, "pulli": {"oben"}, "hemd": {"oben"},
        "mantel": {"mantel"}, "jacke": {"mantel"}, "schal": {"hals"}, "krawatte": {"kragen"}, "guertel": {"taille"},
        "muetze": {"kopf"}, "schuhe": {"fuesse"}, "socken": {"socken"}}
WARM = ("sviter", "kurtka", "palto", "shapka", "sharf")

def np_akk(w):
    """„бе́лую руба́шку“ – Farbe + Ding im Akkusativ"""
    g = W_G[w]
    nom = W_NOM[w]
    return akk_adj(FARBEN[TEILE[w][1]][0], g) + " " + (nom[:-1] + "у" if g == "f" else nom)

def np_nom(w):
    return form(FARBEN[TEILE[w][1]][0], W_G[w]) + " " + W_NOM[w]

def liste_ru(teile):
    return teile[0] if len(teile) == 1 else ", ".join(teile[:-1]) + " и " + teile[-1]

def liste_de(teile):
    return teile[0] if len(teile) == 1 else ", ".join(teile[:-1]) + " und " + teile[-1]

def nar(id, ru, de, soll, hinweis, falsch=None, danach=None, danach_de=None):
    gruppen = [[w] if isinstance(w, str) else list(w) for w in soll]
    # Platz-Kollisionen: keine Kombination aus je einer Wahl pro Gruppe darf zwei Teile in einen Slot legen
    import itertools
    for wahl in itertools.product(*gruppen):
        belegt = []
        for w in wahl:
            belegt += list(SLOT[TEILE[w][0]])
        assert len(belegt) == len(set(belegt)), (id, wahl)
    pflicht = [w for g in gruppen for w in g]
    if danach is None:
        teile = [w for g in gruppen for w in g[:1]]
        danach = "Тепе'рь на манеке'не " + liste_ru([np_nom(w) for w in teile]) + "."
        danach_de = "Jetzt trägt die Schaufensterpuppe " + liste_de([TEILE[w][2] for w in teile]) + "."
    gesucht = "; ".join(" oder ".join(TEILE[w][2] for w in g) for g in gruppen)
    f = {}
    for w in TEILE:
        if w in pflicht:
            continue
        f[w] = (falsch or {}).get(w) or f"Das wurde hier nicht verlangt. Gesucht: {gesucht}."
    return {"id": id, "ru": ru, "de": de, "soll": gruppen, "hinweis": hinweis, "falsch": f,
            "danach": {"ru": danach, "de": danach_de}}

ANZUG_DRIN = ("Die Hose steckt schon im Anzug (костю'м = Sakko + Hose). Eine einzelne Hose würde den Anzug wieder verdrängen – "
              "und verlangt war der ganze Anzug.")
SAKKO_DRIN = "Das Sakko steckt schon im Anzug (костю'м = Sakko + Hose) – verlangt war der ganze Anzug."
KALT_NICHT = "Bei Wärme (тепло') zieht man das nicht an."

NARYAD_AUFGABEN = [
 nar("n_rubashka", "Наде'ньте на манеке'н бе'лую руба'шку и чёрные брю'ки.",
     "Ziehen Sie der Schaufensterpuppe das weiße Hemd und die schwarze Hose an.", ["rubashka", "bryuki"],
     "Gesucht: Hemd und Hose. Im Akkusativ (wohin? на манеке'н) bekommen weibliche Wörter -у: руба'шка → руба'шку. "
     "брю'ки (Plural) und alles Männliche ohne Lebewesen bleibt gleich.",
     {"sviter": "Hier ist ein Hemd (руба'шка) verlangt, kein Pullover (сви'тер)."}),
 nar("n_teplo", "На у'лице тепло'. Наде'ньте на манеке'н руба'шку и джи'нсы.",
     "Draußen ist es warm. Ziehen Sie der Puppe ein Hemd und eine Jeans an.", ["rubashka", "dzhinsy"],
     "тепло' = warm. Bei Wärme reichen Hemd und Jeans. руба'шка → руба'шку (Akkusativ), джи'нсы bleibt gleich.",
     {w: KALT_NICHT for w in WARM}),
 nar("n_holodno", "На у'лице хо'лодно. Наде'ньте на манеке'н ша'пку, сви'тер и ку'ртку.",
     "Draußen ist es kalt. Ziehen Sie der Puppe eine Mütze, einen Pullover und eine Jacke an.", ["shapka", "sviter", "kurtka"],
     "хо'лодно = kalt. Gesucht: Mütze, Pullover und Jacke. Akkusativ: ша'пка → ша'пку, ку'ртка → ку'ртку; сви'тер bleibt gleich.",
     {"palto": "Verlangt ist eine Jacke (ку'ртка), kein Mantel (пальто').",
      "rubashka": "Bei Kälte reicht ein Hemd nicht – verlangt ist ein warmer Pullover (сви'тер)."}),
 nar("n_sharf_palto", "Хо'лодно. Наде'ньте на манеке'н шарф и пальто' – и'ли шарф и ку'ртку.",
     "Es ist kalt. Ziehen Sie der Puppe einen Schal und einen Mantel an – oder einen Schal und eine Jacke.",
     ["sharf", ("palto", "kurtka")],
     "и'ли = oder: Mantel oder Jacke, du hast die Wahl. Den Schal brauchst du in jedem Fall.",
     danach="Тепе'рь на манеке'не кра'сный шарф – и тепло'!", danach_de="Jetzt trägt die Puppe den roten Schal – und es ist warm!"),
 nar("n_teatr", "Ива'н идёт в теа'тр. Ему' нужны' костю'м и га'лстук. Ещё ему' нужны' боти'нки.",
     "Iwan geht ins Theater. Er braucht einen Anzug und eine Krawatte. Außerdem braucht er Schuhe.", ["kostyum", "galstuk", "botinki"],
     "Ему' = ihm (wer etwas braucht, steht im Dativ). Bei mehreren Dingen steht нужны' (Plural): нужны' костю'м и га'лстук, нужны' боти'нки – "
     "bei einem einzelnen Ding richtet sich ну'жен/нужна'/ну'жно nach dem Ding (ну'жен костю'м). Im Anzug stecken Sakko und Hose schon drin.",
     {"bryuki": ANZUG_DRIN, "pidzhak": SAKKO_DRIN, "dzhinsy": "Jeans passen nicht ins Theater – verlangt ist ein Anzug."}),
 nar("n_sviter_ili", "Ива'н идёт на рабо'ту. Ему' ну'жен сви'тер и'ли руба'шка, а ещё ему' нужны' брю'ки.",
     "Iwan geht zur Arbeit. Er braucht einen Pullover oder ein Hemd – und außerdem eine Hose.", [("sviter", "rubashka"), "bryuki"],
     "и'ли = oder: Pullover und Hemd gehören beide an den Oberkörper – du brauchst nur eins von beiden. Bei „oder“ bleibt es bei einem Ding: ну'жен сви'тер и'ли руба'шка. "
     "Dazu kommt die Hose, und die ist Plural: нужны' брю'ки.",
     {"kostyum": "Ein ganzer Anzug wurde nicht verlangt – nur Pullover oder Hemd und eine Hose.",
      "pidzhak": "Ein Sakko wurde nicht verlangt – nur Pullover oder Hemd und eine Hose."},
     danach="Тепе'рь на манеке'не чёрные брю'ки – и Ива'н гото'в!", danach_de="Jetzt trägt die Puppe die schwarze Hose – und Iwan ist fertig!"),
 nar("n_rabota", "Пётр идёт на рабо'ту. Ему' нужны' брю'ки, руба'шка и га'лстук. Ещё ему' ну'жен пиджа'к.",
     "Pjotr geht zur Arbeit. Er braucht eine Hose, ein Hemd und eine Krawatte. Außerdem braucht er ein Sakko.",
     ["bryuki", "rubashka", "galstuk", "pidzhak"],
     "Bei mehreren Dingen steht нужны' (Plural): нужны' брю'ки, руба'шка и га'лстук. Ein einzelnes Ding wie das Sakko richtet sich nach sich selbst: ну'жен пиджа'к. "
     "Hose, Hemd, Krawatte und Sakko werden einzeln genannt – also kein ganzer Anzug (костю'м).",
     {"kostyum": "Hier werden Hose und Sakko einzeln genannt. Der Anzug (костю'м) enthält beides auf einmal.",
      "dzhinsy": "Verlangt ist eine Hose (брю'ки), keine Jeans (джи'нсы)."}),
 nar("n_koncert", "Ди'ма идёт на конце'рт. Ему' нужны' джи'нсы, пиджа'к и руба'шка.",
     "Dima geht zu einem Konzert. Er braucht eine Jeans, ein Sakko und ein Hemd.", ["dzhinsy", "pidzhak", "rubashka"],
     "Jeans mit Sakko und Hemd – kein Anzug. пиджа'к und джи'нсы bleiben im Akkusativ gleich, руба'шка wird zu руба'шку.",
     {"bryuki": "Verlangt sind Jeans (джи'нсы), keine Anzughose (брю'ки).",
      "kostyum": "Ein ganzer Anzug ist es nicht – nur das Sakko (пиджа'к) zu den Jeans.",
      "sviter": "Bei Dima ist es das Hemd (руба'шка), kein Pullover."}),
 nar("n_dacha", "Макси'м е'дет на да'чу. На да'че хо'лодно. Наде'ньте на манеке'н джи'нсы, сви'тер и ку'ртку.",
     "Maxim fährt auf die Datscha. Dort ist es kalt. Ziehen Sie der Puppe eine Jeans, einen Pullover und eine Jacke an.",
     ["dzhinsy", "sviter", "kurtka"],
     "на да'чу = wohin? (Akkusativ), на да'че = wo? (Präpositiv): Maxim fährt auf die Datscha – und dort ist es kalt.",
     {"palto": "Verlangt ist eine Jacke (ку'ртка), kein Mantel (пальто').",
      "bryuki": "Verlangt sind Jeans (джи'нсы), keine Anzughose (брю'ки)."}),
 nar("n_progulka", "Серге'й идёт на прогу'лку. На у'лице о'чень хо'лодно. Ему' нужны' ша'пка, шарф и пальто'.",
     "Sergej geht spazieren. Draußen ist es sehr kalt. Er braucht eine Mütze, einen Schal und einen Mantel.",
     ["shapka", "sharf", "palto"],
     "Mütze, Schal und Mantel. пальто' ist sächlich und unveränderlich; ша'пка wird im Akkusativ zu ша'пку.",
     {"kurtka": "Verlangt ist ein Mantel (пальто'), keine Jacke (ку'ртка)."}),
 nar("n_svadba", "Андре'й идёт на сва'дьбу. Ему' нужны' костю'м и бе'лая руба'шка. Ещё ему' нужны' кра'сный га'лстук и чёрные боти'нки.",
     "Andrej geht zu einer Hochzeit. Er braucht einen Anzug und ein weißes Hemd. Außerdem braucht er eine rote Krawatte und schwarze Schuhe.",
     ["kostyum", "rubashka", "galstuk", "botinki"],
     "Anzug, weißes Hemd, rote Krawatte, schwarze Schuhe – mehrere Dinge, also нужны'. Im Anzug stecken Sakko und Hose schon drin; das Hemd trägt man darunter.",
     {"bryuki": ANZUG_DRIN, "pidzhak": SAKKO_DRIN, "sviter": "Zur Hochzeit trägt man keinen Pullover – verlangt ist ein weißes Hemd (руба'шка)."}),
 nar("n_gosti", "Серге'й идёт в го'сти. Ему' нужны' джи'нсы, сви'тер, реме'нь и носки'. Ещё ему' нужны' боти'нки.",
     "Sergej geht zu Besuch. Er braucht eine Jeans, einen Pullover, einen Gürtel und Socken. Außerdem braucht er Schuhe.",
     ["dzhinsy", "sviter", "remen", "noski", "botinki"],
     "Fünf Teile: Jeans, Pullover, Gürtel, Socken, Schuhe. реме'нь (männlich, kein Lebewesen) bleibt im Akkusativ gleich.",
     {"bryuki": "Verlangt sind Jeans (джи'нсы), keine Anzughose (брю'ки).",
      "rubashka": "Verlangt ist ein Pullover (сви'тер), kein Hemd (руба'шка).",
      "kostyum": "Zu Besuch trägt Sergej keinen Anzug, sondern Jeans und Pullover.",
      "pidzhak": "Zu Besuch trägt Sergej kein Sakko, sondern Jeans und Pullover."}),
 nar("n_svadba_zima", "Андре'й идёт на сва'дьбу, но на у'лице хо'лодно. Наде'ньте на манеке'н костю'м, бе'лую руба'шку, кра'сный га'лстук, чёрные боти'нки и пальто'.",
     "Andrej geht zu einer Hochzeit, aber draußen ist es kalt. Ziehen Sie der Puppe einen Anzug, ein weißes Hemd, eine rote Krawatte, schwarze Schuhe und einen Mantel an.",
     ["kostyum", "rubashka", "galstuk", "botinki", "palto"],
     "Fünf Teile. Der Anzug liegt innen, der Mantel kommt darüber. Schal und Mütze wurden nicht genannt.",
     {"bryuki": ANZUG_DRIN, "pidzhak": SAKKO_DRIN,
      "kurtka": "Zum Anzug passt der Mantel (пальто') – und der ist verlangt, keine Jacke (ку'ртка)."}),
 nar("n_zima_rabota", "Зимо'й о'чень хо'лодно. Пётр идёт на рабо'ту. Наде'ньте на манеке'н костю'м, руба'шку, га'лстук, пальто', шарф, ша'пку и боти'нки.",
     "Im Winter ist es sehr kalt. Pjotr geht zur Arbeit. Ziehen Sie der Puppe einen Anzug, ein Hemd, eine Krawatte, einen Mantel, einen Schal, eine Mütze und Schuhe an.",
     ["kostyum", "rubashka", "galstuk", "palto", "sharf", "shapka", "botinki"],
     "Sieben Teile, Akkusativ: руба'шка → руба'шку, ша'пка → ша'пку; костю'м, га'лстук, шарф, пальто' und боти'нки bleiben gleich.",
     {"kurtka": "Zum Anzug trägt man den Mantel (пальто'); verlangt ist ein Mantel, keine Jacke.",
      "sviter": "Unter dem Mantel trägt Pjotr das Hemd (руба'шка); ein Pullover wurde nicht genannt."}),
]

naryad = {
  "titel": "Einkleiden",
  "text": "Der Verkäufer nennt dir einen Anlass oder das Wetter. Such die passenden Sachen im Laden und tippe sie an – sie erscheinen auf der "
          "Schaufensterpuppe. Mit „Гото'во“ prüfst du, ob alles stimmt. Achte auf Ему' ну'жен/нужна'/ну'жно/нужны' (bei mehreren Dingen: нужны') und auf den Akkusativ: wohin? на манеке'н.",
  "runde": 6, "figur": "m",
  "puppe_ru": "На манеке'не", "puppe_de": "Auf der Schaufensterpuppe",
  "teile": {w: {"art": TEILE[w][0], "farbe": FARBE_HEX[TEILE[w][1]], "akk": np_akk(w), "akk_de": TEILE[w][2]} for w in TEILE},
  "aufgaben": NARYAD_AUFGABEN,
}

# ------------------------------------------------------------------ poryadok: Aufräumen
# Ort-id → Nominativ, deutsch, Akkusativ-Ausdruck (wohin?), deutsch, Präpositiv-Ausdruck (wo?), deutsch, Verb-Gruppe
ORTE = {
 "veshalka": ("ве'шалка", "die Kleiderstange", "на ве'шалку", "an die Kleiderstange", "на ве'шалке", "an der Kleiderstange", "hang"),
 "kryuchok": ("крючо'к", "der Haken", "на крючо'к", "an den Haken", "на крючке'", "am Haken", "hang"),
 "polka": ("по'лка", "das Holzregal", "на по'лку", "auf das Holzregal", "на по'лке", "auf dem Holzregal", "lay"),
 "stol": ("стол", "der Tisch", "на стол", "auf den Tisch", "на столе'", "auf dem Tisch", "lay"),
 "stul": ("стул", "der Stuhl", "на стул", "auf den Stuhl", "на сту'ле", "auf dem Stuhl", "lay"),
 "korobka": ("коро'бка", "die Schachtel", "в коро'бку", "in die Schachtel", "в коро'бке", "in der Schachtel", "lay"),
 "yashchik": ("я'щик", "die Schublade", "в я'щик", "in die Schublade", "в я'щике", "in der Schublade", "lay"),
 "obuv": ("по'лка для о'буви", "das Schuhregal", "на по'лку для о'буви", "auf das Schuhregal", "на по'лке для о'буви", "auf dem Schuhregal", "stand"),
 "pol": ("пол", "der Boden", "на пол", "auf den Boden", "на полу'", "auf dem Boden", "stand"),
 "stoyka": ("сто'йка для га'лстуков", "der Krawattenständer", "на сто'йку для га'лстуков", "an den Krawattenständer",
            "на сто'йке для га'лстуков", "am Krawattenständer", "hang"),
 "maneken": ("манеке'н", "die Schaufensterpuppe", "на манеке'н", "auf die Schaufensterpuppe", "на манеке'не", "an der Schaufensterpuppe", "wear"),
}
VERBEN = {"hang": ("Пове'сьте", "Hängen", "виси'т", "вися'т", "hängt", "hängen", "пове'сить = hängen"),
          "lay": ("Положи'те", "Legen", "лежи'т", "лежа'т", "liegt", "liegen", "положи'ть = legen"),
          "wear": ("Наде'ньте", "Ziehen", "", "", "", "", "наде'ть = anziehen"),
          "stand": ("Поста'вьте", "Stellen", "стои'т", "стоя'т", "steht", "stehen", "поста'вить = stellen")}
VERB_MERK = {
 "hang": "пове'сить = hängen: das passt zu Kleiderstange, Haken, Krawattenständer und Puppe – danach heißt es виси'т/вися'т.",
 "lay": "положи'ть = legen: das passt zu Regal, Tisch, Stuhl, Schachtel und Schublade – danach heißt es лежи'т/лежа'т.",
 "wear": "наде'ть = anziehen: Man zieht ein Kleidungsstück (Akkusativ) jemandem oder etwas an – на + Akkusativ, hier auf die Puppe; danach ist die Jacke auf der Puppe (на манеке'не).",
 "stand": "поста'вить = stellen: das passt zu Schuhregal und Boden – danach heißt es стои'т/стоя'т.",
}
NOTEN = {
 frozenset(("veshalka", "kryuchok")): "Beides ist zum Aufhängen, aber die ве'шалка ist die lange Stange mit den Mänteln und Jacken, der крючо'к nur der kleine Haken an der Kabine.",
 frozenset(("veshalka", "stoyka")): "Die сто'йка для га'лстуков ist der kleine Ständer auf dem Tisch; die ве'шалка ist die große Stange mit den Mänteln.",
 frozenset(("veshalka", "maneken")): "Die Puppe (манеке'н) trägt Kleidung; die ве'шалка ist die Stange, an der man sie aufhängt.",
 frozenset(("kryuchok", "stoyka")): "Der крючо'к hängt an der Kabine; der Ständer für Krawatten steht auf dem Tisch.",
 frozenset(("kryuchok", "maneken")): "Der крючо'к ist ein kleiner Haken an der Kabine; der манеке'н ist die Puppe in der Mitte des Ladens.",
 frozenset(("stoyka", "maneken")): "Der Krawattenständer steht auf dem Tisch; der манеке'н ist die Puppe mit dem Sakko.",
 frozenset(("polka", "obuv")): "по'лка ist das große Holzregal an der Wand (Pullover, Hemden, Jeans); по'лка для о'буви ist das Schuhregal – dort stehen die Schuhe.",
 frozenset(("obuv", "pol")): "Schuhe können auf dem Boden (пол) stehen oder im Schuhregal – gesagt wurde aber ausdrücklich der andere Ort.",
 frozenset(("stol", "stul")): "стол (Tisch) und стул (Stuhl) klingen ähnlich: Der Tisch hat eine große Platte, der Stuhl hat eine Lehne.",
 frozenset(("korobka", "yashchik")): "в коро'бку = in die Schachtel (steht auf dem Tisch), в я'щик = in die Schublade (im Regal).",
 frozenset(("polka", "stol")): "Beides ist eine Ablage, aber по'лка ist das Regal an der Wand und стол der Tisch in der Mitte.",
 frozenset(("polka", "yashchik")): "на по'лку = auf das Regal (oben drauf), в я'щик = in die Schublade (hinein).",
 frozenset(("polka", "stul")): "по'лка ist das Regal an der Wand, стул der Stuhl bei den Kabinen.",
 frozenset(("stul", "polka")): "по'лка ist das Regal an der Wand, стул der Stuhl bei den Kabinen.",
}

def falsch_ort(ziel, wahl):
    t, x = ORTE[ziel], ORTE[wahl]
    verb = t[6]
    s = f"Gesucht: „{t[2]}“ = {t[3]} (wohin? → Akkusativ). "
    if x[6] != verb:
        s += f"Gesagt wurde {VERBEN[verb][6]}: " + VERB_MERK[verb][VERB_MERK[verb].index(": ") + 2:]
        n = NOTEN.get(frozenset((ziel, wahl)))
        if n:
            s += " " + n
    else:
        n = NOTEN.get(frozenset((ziel, wahl)))
        if not n:
            n = ("на + Akkusativ = auf etwas drauf (Regal, Tisch, Stuhl), в + Akkusativ = in etwas hinein (Schachtel, Schublade). "
                 "Achte auf das Wort nach на/в.") if t[2].split()[0] != x[2].split()[0] else "Das ist ein anderer Ort – achte auf das Wort nach на/в."
        s += n
    return s

# Ding-id → (Akkusativ ru, Nominativ ru, Genus, Art, deutsch Akk, deutsch Nom, Plural im Deutschen)
DINGE = {
 "palto": ("пальто'", "Пальто'", "n", "mantel", "den Mantel", "Der Mantel", False),
 "kurtka": ("ку'ртку", "Ку'ртка", "f", "jacke", "die Jacke", "Die Jacke", False),
 "kostyum": ("костю'м", "Костю'м", "m", "anzug", "den Anzug", "Der Anzug", False),
 "pidzhak": ("пиджа'к", "Пиджа'к", "m", "sakko", "das Sakko", "Das Sakko", False),
 "sharf": ("шарф", "Шарф", "m", "schal", "den Schal", "Der Schal", False),
 "shapka": ("ша'пку", "Ша'пка", "f", "muetze", "die Mütze", "Die Mütze", False),
 "remen": ("реме'нь", "Реме'нь", "m", "guertel", "den Gürtel", "Der Gürtel", False),
 "galstuk": ("га'лстук", "Га'лстук", "m", "krawatte", "die Krawatte", "Die Krawatte", False),
 "sviter": ("сви'тер", "Сви'тер", "m", "pulli", "den Pullover", "Der Pullover", False),
 "rubashka": ("руба'шку", "Руба'шка", "f", "hemd", "das Hemd", "Das Hemd", False),
 "dzhinsy": ("джи'нсы", "Джи'нсы", "pl", "jeans", "die Jeans", "Die Jeans", False),
 "noski": ("носки'", "Носки'", "pl", "socken", "die Socken", "Die Socken", True),
 "botinki": ("боти'нки", "Боти'нки", "pl", "schuhe", "die Schuhe", "Die Schuhe", True),
}

def ordnung(id, verb, ding, farbe, ziel):
    akk, nom, g, art, de_akk, de_nom, de_pl = DINGE[ding]
    ort = ORTE[ziel]
    v = VERBEN[verb]
    stativ = v[3] if g == "pl" else v[2]
    de_stativ = v[5] if de_pl else v[4]
    if g == "f":
        akk_note = f"{nom.lower()} → {akk}: weibliche Wörter bekommen im Akkusativ -у statt -а."
    elif g == "pl":
        akk_note = f"{akk}: Plural ohne Lebewesen – der Akkusativ sieht aus wie der Nominativ."
    else:
        akk_note = f"{akk}: kein Lebewesen – der Akkusativ sieht aus wie der Nominativ."
    return {
      "id": id, "ru": f"{v[0]} {akk} {ort[2]}.", "de": (f"{v[1]} Sie der Schaufensterpuppe {de_akk} an." if verb == "wear" else f"{v[1]} Sie {de_akk} {ort[3]}."),
      "ding": {"wort": ding, "art": art, "farbe": FARBE_HEX[farbe]}, "ziel": f"ziel-{ziel}",
      "danach": ({"ru": f"Тепе'рь {nom.lower()} {ort[4]}.", "de": f"Jetzt ist {de_akk} {ort[5]}."} if verb == "wear"
                 else {"ru": f"{nom} {stativ} {ort[4]}.", "de": f"{de_nom} {de_stativ} {ort[5]}."}),
      "hinweis": f"{VERB_MERK[verb]} Gesucht: „{ort[2]}“ = {ort[3]}. {akk_note} "
                 + (f"Danach (wo? → Präpositiv): {ort[4]} = auf der Puppe." if verb == "wear" else f"Danach (wo? → Präpositiv): {ort[4]}."),
      "falsch": {f"ziel-{o}": falsch_ort(ziel, o) for o in ORTE if o != ziel},
    }

PORYADOK_AUFGABEN = [
 ordnung("o1", "hang", "palto", "bezhevyy", "veshalka"),
 ordnung("o2", "hang", "sharf", "krasnyy", "kryuchok"),
 ordnung("o3", "lay", "sviter", "zelenyy", "polka"),
 ordnung("o4", "lay", "remen", "korichnevyy", "stol"),
 ordnung("o5", "lay", "pidzhak", "korichnevyy", "stul"),
 ordnung("o6", "lay", "noski", "chernyy", "korobka"),
 ordnung("o7", "lay", "rubashka", "belyy", "yashchik"),
 ordnung("o8", "stand", "botinki", "chernyy", "obuv"),
 ordnung("o9", "stand", "botinki", "korichnevyy", "pol"),
 ordnung("o10", "hang", "galstuk", "krasnyy", "stoyka"),
 ordnung("o11", "wear", "kurtka", "zelenyy", "maneken"),
 ordnung("o12", "hang", "kurtka", "zelenyy", "veshalka"),
 ordnung("o13", "hang", "shapka", "seryy", "kryuchok"),
 ordnung("o14", "lay", "dzhinsy", "siniy", "polka"),
 ordnung("o15", "lay", "sviter", "seryy", "stul"),
 ordnung("o16", "lay", "galstuk", "siniy", "korobka"),
 ordnung("o17", "lay", "sharf", "seryy", "yashchik"),
 ordnung("o18", "lay", "galstuk", "krasnyy", "stol"),
 ordnung("o19", "hang", "kostyum", "seryy", "veshalka"),
]

auftrag = {
  "ziele": {f"ziel-{o}": {"ru": ORTE[o][0], "de": ORTE[o][1]} for o in ORTE},
  "poryadok": {
    "titel": "Aufräumen",
    "text": "Der Verkäufer räumt auf und bittet dich um Hilfe. Du hast ein Kleidungsstück in der Hand – tippe im Laden auf die Stelle, die er nennt. "
            "Achte auf das Verb: пове'сить (hängen), положи'ть (legen), поста'вить (stellen) – und auf на/в + Akkusativ: wohin?",
    "runde": 8, "ziel_muster": "^ziel-", "aufgaben": PORYADOK_AUFGABEN,
  },
}

# ------------------------------------------------------------------ atele: Maßatelier (und Anprobe im Raum)
EINER = {1: "оди'н", 2: "два", 3: "три", 4: "четы'ре", 5: "пять", 6: "шесть", 7: "семь", 8: "во'семь", 9: "де'вять"}
ZEHNER = {2: "два'дцать", 3: "три'дцать", 4: "со'рок", 5: "пятьдеся'т", 6: "шестьдеся'т", 7: "се'мьдесят", 8: "во'семьдесят", 9: "девяно'сто"}

def zahl(n):
    """1–9 und 20–199 (ohne Zehnerzahlen 10–19)"""
    assert 1 <= n < 200 and not 10 <= n % 100 < 20
    teile = []
    if n >= 100:
        teile.append("сто")
        n -= 100
    z, e = divmod(n, 10)
    if z:
        teile.append(ZEHNER[z])
    if e:
        teile.append(EINER[e])
    return " ".join(teile)

def cm(n):
    if n % 10 == 1 and n % 100 != 11:
        return "сантиме'тр"
    if n % 10 in (2, 3, 4) and not 12 <= n % 100 <= 14:
        return "сантиме'тра"
    return "сантиме'тров"

def mass(n): return f"{zahl(n)} {cm(n)}"
def mass_falsch(n): return f"{zahl(n)} " + {"сантиме'тр": "сантиме'тров", "сантиме'тра": "сантиме'тров", "сантиме'тров": "сантиме'тра"}[cm(n)]

ARTEN_FARBE = {"seryy": "grau", "siniy": "blau", "chernyy": "schwarz", "belyy": "weiß", "korichnevyy": "braun", "zelenyy": "grün",
               "bezhevyy": "beige", "goluboy": "hellblau", "krasnyy": "rot"}
def de_adj_nom(f): return (ARTEN_FARBE[f] + "e").replace("beigee", "beige")

BEST = {  # was man nach Maß bestellt: Akkusativ, deutsch (unbestimmt), Genus
 "kostyum": ("костю'м", "einen Anzug", "m"), "kurtka": ("ку'ртку", "eine Jacke", "f"), "bryuki": ("брю'ки", "eine Hose", "pl"),
 "palto": ("пальто'", "einen Mantel", "n"), "rubashka": ("руба'шку", "ein Hemd", "f"), "pidzhak": ("пиджа'к", "ein Sakko", "m"),
 "dzhinsy": ("джи'нсы", "eine Jeans", "pl"),
}
NOM_F = {"kurtka": "ку'ртка", "rubashka": "руба'шка"}
MASS2 = {"grud": ("обхва'т груди'", "А обхва'т груди'?", "Und der Brustumfang?", "Brustumfang", "Mein Brustumfang"),
         "talia": ("обхва'т та'лии", "А обхва'т та'лии?", "Und der Taillenumfang?", "Taillenumfang", "Mein Taillenumfang")}
OBHVAT = ("обхва'т = der Umfang (Schneidersprache): обхва'т груди' = Brustumfang, обхва'т та'лии = Taillenumfang (wörtlich „Umfang der Brust / der Taille“; "
          "груди' und та'лии stehen im Genitiv). обхва'т ist männlich: мой обхва'т.")
NA_TAG = "на + Akkusativ heißt „für“ (einen Tag einplanen). Wenn etwas an einem Tag geschieht (wann?), sagt man в + Akkusativ."
TAGE = {  # Ausdruck für „wann?“, deutsch, Name, typische Fehler
 "fr": ("в пя'тницу", "am Freitag", "Freitag", [("в пя'тница", "Auf когда'? (wann?) folgt в + Akkusativ: пя'тница (weiblich) → в пя'тницу."), ("на пя'тницу", NA_TAG)]),
 "mi": ("в сре'ду", "am Mittwoch", "Mittwoch", [("в среда'", "в + Akkusativ: среда' → в сре'ду (-а wird zu -у, die Betonung springt nach vorn)."), ("на сре'ду", NA_TAG)]),
 "di": ("во вто'рник", "am Dienstag", "Dienstag", [("в вто'рник", "Vor вт- steht во: во вто'рник (so lässt sich das Wort besser sprechen)."), ("на вто'рник", NA_TAG)]),
 "do": ("в четве'рг", "am Donnerstag", "Donnerstag", [("в четверге'", "Auf когда'? (wann?) folgt der Akkusativ, nicht der Präpositiv: в четве'рг (männlich, sieht aus wie der Nominativ)."), ("на четве'рг", NA_TAG)]),
 "sa": ("в суббо'ту", "am Samstag", "Samstag", [("в суббо'та", "в + Akkusativ: суббо'та (weiblich) → в суббо'ту."), ("на суббо'ту", NA_TAG)]),
 "mo": ("в понеде'льник", "am Montag", "Montag", [("в понеде'льнике", "Auf когда'? (wann?) folgt der Akkusativ, nicht der Präpositiv: в понеде'льник."), ("на понеде'льник", NA_TAG)]),
 "so": ("в воскресе'нье", "am Sonntag", "Sonntag", [("на воскресе'нье", NA_TAG), ("в воскресе'ньем", "Auf когда'? (wann?) folgt в + Akkusativ: в воскресе'нье (sächlich, sieht aus wie der Nominativ).")]),
}
TAG_GENERELL = ("Wochentage antworten auf когда'? (wann?) mit в + Akkusativ. Weibliche Tage: -а → -у (пя'тница → в пя'тницу, среда' → в сре'ду, суббо'та → в суббо'ту). "
                "Männliche und sächliche Tage bleiben gleich (в понеде'льник, в четве'рг, в воскресе'нье). Vor вт- steht во: во вто'рник.")

ATELE_K = {  # Kunde → Bestellung, Stoff (wahr / falsch / drei zur Auswahl), Rost, 2. Maß, Änderung (Ding, Richtung, cm), Tag, Anprobe im Raum
 "k1": dict(w="kostyum", stoff="seryy", falsch_stoff="chernyy", zeige=["seryy", "siniy", "chernyy"], rost=182, m2=("grud", 98),
            aend=("рукава'", "die Ärmel", "Ärmel"), richtung="kurz", n=2, tag="fr", anprobe=("anzug", "seryy", "gross")),
 "k2": dict(w="kurtka", stoff="zelenyy", falsch_stoff="chernyy", zeige=["chernyy", "zelenyy", "korichnevyy"], rost=176, m2=("grud", 104),
            aend=("рукава'", "die Ärmel", "Ärmel"), richtung="lang", n=3, tag="mi", anprobe=("jacke", "korichnevyy", "klein")),
 "k3": dict(w="bryuki", stoff="chernyy", falsch_stoff="seryy", zeige=["seryy", "chernyy", "siniy"], rost=171, m2=("talia", 84),
            aend=("брю'ки", "die Hose", "Hose"), richtung="kurz", n=5, tag="di", anprobe=("hose", "chernyy", "gross")),
 "k4": dict(w="palto", stoff="bezhevyy", falsch_stoff="seryy", zeige=["seryy", "bezhevyy", "chernyy"], rost=190, m2=("grud", 102),
            aend=("пальто'", "den Mantel", "Mantel"), richtung="lang", n=4, tag="do", anprobe=("mantel", "bezhevyy", "klein")),
 "k5": dict(w="rubashka", stoff="goluboy", falsch_stoff="belyy", zeige=["belyy", "goluboy", "seryy"], rost=178, m2=("grud", 96),
            aend=("руба'шку", "das Hemd", "Hemd"), richtung="kurz", n=6, tag="sa", anprobe=("jeans", "siniy", "klein")),
 "k6": dict(w="pidzhak", stoff="korichnevyy", falsch_stoff="seryy", zeige=["seryy", "korichnevyy", "siniy"], rost=185, m2=("grud", 100),
            aend=("пиджа'к", "das Sakko", "Sakko"), richtung="lang", n=1, tag="mo", anprobe=("pulli", "zelenyy", "gross")),
 "k7": dict(w="dzhinsy", stoff="siniy", falsch_stoff="chernyy", zeige=["chernyy", "siniy", "seryy"], rost=181, m2=("talia", 82),
            aend=("джи'нсы", "die Jeans", "Jeans"), richtung="kurz", n=7, tag="so", anprobe=("schuhe", "chernyy", "klein")),
}
ANDERE = {"k1": "k2", "k2": "k3", "k3": "k4", "k4": "k5", "k5": "k6", "k6": "k7", "k7": "k1"}
KOMP = {"kurz": ("коро'че", "kürzer", "длинне'е", "länger"), "lang": ("длинне'е", "länger", "коро'че", "kürzer")}

def atele_felder(kid, k):
    akk, de, g = BEST[k["w"]]
    akk2, de2, _ = BEST[ATELE_K[ANDERE[kid]]["w"]]
    f = {}
    # Wunsch
    wunsch_falsch = [
      {"text": f"Мне хочу' заказа'ть {akk}.", "de": f"Ich möchte {de} bestellen.", "hinweis": "„Ich möchte“ heißt я хочу' – mit я (ich), nicht мне (mir)."},
      {"text": f"Я хо'чет заказа'ть {akk}.", "de": f"Ich möchte {de} bestellen.", "hinweis": "хоте'ть: я хочу', ты хо'чешь, он хо'чет. Zu я gehört хочу'."},
      {"text": f"Я хочу' заказа'ть {akk2}.", "de": f"Ich möchte {de2} bestellen.", "hinweis": f"Laut Zettel bestellst du {de}."},
    ]
    if g == "f":
        wunsch_falsch.insert(0, {"text": f"Я хочу' заказа'ть {NOM_F[k['w']]}.", "de": f"Ich möchte {de} bestellen.",
                                 "hinweis": f"{NOM_F[k['w']]} ist weiblich: nach заказа'ть (was?) steht der Akkusativ, -а wird zu -у: {akk}."})
    f["wunsch"] = {"richtig": {"text": f"Я хочу' заказа'ть {akk}.", "de": f"Ich möchte {de} bestellen."}, "falsch": wunsch_falsch}
    # Stoff
    adjf = form(FARBEN[k["stoff"]][0], "f")
    adjm = form(FARBEN[k["stoff"]][0], "m")
    adjf2 = form(FARBEN[k["falsch_stoff"]][0], "f")
    farbe_de = ARTEN_FARBE[k["stoff"]]
    f["stoff"] = {"richtig": {"text": f"Мне нра'вится {adjf} ткань.", "de": f"Mir gefällt der {de_adj_nom(k['stoff'])} Stoff."},
      "falsch": [
        {"text": f"Мне нра'вится {adjm} ткань.", "de": f"Mir gefällt der {de_adj_nom(k['stoff'])} Stoff.", "hinweis": f"ткань (der Stoff) ist weiblich, obwohl es auf -ь endet: {adjf} ткань."},
        {"text": f"Мне нра'вятся {adjf} ткань.", "de": f"Mir gefällt der {de_adj_nom(k['stoff'])} Stoff.", "hinweis": "Ein Stoff → Singular: нра'вится. нра'вятся steht nur beim Plural."},
        {"text": f"Мне нра'вится {akk_adj(FARBEN[k['stoff']][0], 'f')} ткань.", "de": f"Mir gefällt der {de_adj_nom(k['stoff'])} Stoff.",
         "hinweis": f"нра'вится + Nominativ: der Stoff ist das Subjekt (er gefällt mir) – also {adjf} ткань, nicht der Akkusativ."},
        {"text": f"Мне нра'вится {adjf2} ткань.", "de": f"Mir gefällt der {de_adj_nom(k['falsch_stoff'])} Stoff.", "hinweis": f"Laut Zettel: {farbe_de} – {adjf}."},
      ]}
    # Maße
    n = k["rost"]
    f["rost"] = {"richtig": {"text": f"Мой рост — {mass(n)}.", "de": f"Meine Körpergröße ist {n} Zentimeter."},
      "falsch": [
        {"text": f"Мой рост — {mass_falsch(n)}.", "de": f"Meine Körpergröße ist {n} Zentimeter.", "hinweis": f"Nach der Zahl steht сантиме'тр in der Form, die zur letzten Zahl passt: 1 → сантиме'тр, 2–4 → сантиме'тра, ab 5 → сантиме'тров. Hier: {mass(n)}."},
        {"text": f"Моя' рост — {mass(n)}.", "de": f"Meine Körpergröße ist {n} Zentimeter.", "hinweis": "рост ist männlich: мой рост (nicht моя')."},
        {"text": f"Мой рост — {mass(n + 3)}.", "de": f"Meine Körpergröße ist {n + 3} Zentimeter.", "hinweis": f"Laut Zettel sind es {n} Zentimeter."},
      ]}
    wort2, frage2, frage2_de, name2, mein2 = MASS2[k["m2"][0]]
    n2 = k["m2"][1]
    f["mass2"] = {"richtig": {"text": f"Мой {wort2} — {mass(n2)}.", "de": f"{mein2} ist {n2} Zentimeter."},
      "falsch": [
        {"text": f"Мой {wort2} — {mass_falsch(n2)}.", "de": f"{mein2} ist {n2} Zentimeter.", "hinweis": f"Nach der Zahl: 1 → сантиме'тр, 2–4 → сантиме'тра, ab 5 → сантиме'тров. Hier: {mass(n2)}."},
        {"text": f"Моя' {wort2} — {mass(n2)}.", "de": f"{mein2} ist {n2} Zentimeter.", "hinweis": "Моя' hieße „meine“ (weiblich). " + OBHVAT},
        {"text": f"Мой {wort2} — {mass(n2 + 4)}.", "de": f"{mein2} ist {n2 + 4} Zentimeter.", "hinweis": f"Laut Zettel sind es {n2} Zentimeter. " + OBHVAT},
      ]}
    # Änderung
    obj, obj_de, obj_kurz = k["aend"]
    komp, komp_de, gegen, gegen_de = KOMP[k["richtung"]]
    nn = k["n"]
    nn_falsch = nn + 1 if nn < 7 else nn - 1
    f["aender"] = {"richtig": {"text": f"Сде'лайте {obj} {komp} на {mass(nn)}.", "de": f"Machen Sie {obj_de} um {nn} Zentimeter {komp_de}."},
      "falsch": [
        {"text": f"Сде'лайте {obj} {gegen} на {mass(nn)}.", "de": f"Machen Sie {obj_de} um {nn} Zentimeter {gegen_de}.",
         "hinweis": f"Laut Zettel: {komp_de} – {komp}. (коро'че = kürzer, длинне'е = länger)"},
        {"text": f"Сде'лайте {obj} {komp} на {mass_falsch(nn)}.", "de": f"Machen Sie {obj_de} um {nn} Zentimeter {komp_de}.",
         "hinweis": f"Nach der Zahl: 1 → сантиме'тр, 2–4 → сантиме'тра, ab 5 → сантиме'тров. Hier: на {mass(nn)}."},
        {"text": f"Сде'лайте {obj} {komp} за {mass(nn)}.", "de": f"Machen Sie {obj_de} um {nn} Zentimeter {komp_de}.",
         "hinweis": "Den Unterschied („um wie viel?“) sagt man mit на + Akkusativ: на два сантиме'тра. за hieße „für“ oder „innerhalb von“."},
        {"text": f"Сде'лайте {obj} {komp} на {mass(nn_falsch)}.", "de": f"Machen Sie {obj_de} um {nn_falsch} Zentimeter {komp_de}.",
         "hinweis": f"Laut Zettel sind es {nn} Zentimeter."},
      ]}
    # Termin
    t_ru, t_de, t_name, t_falsch = TAGE[k["tag"]]
    anderer_tag = TAGE[{"fr": "mo", "mi": "sa", "di": "fr", "do": "di", "sa": "mi", "mo": "do", "so": "sa"}[k["tag"]]]
    f["termin"] = {"richtig": {"text": f"Хорошо', я приду' {t_ru}.", "de": f"Gut, ich komme {t_de}."},
      "falsch": [{"text": f"Хорошо', я приду' {t}.", "de": "Gut, ich komme " + (t_de.replace("am ", "für ") if t.startswith("на") else t_de) + ".", "hinweis": h + " " + f"Hier: {t_ru}."} for t, h in t_falsch] +
                [{"text": f"Хорошо', я приду' {anderer_tag[0]}.", "de": f"Gut, ich komme {anderer_tag[1]}.", "hinweis": f"Laut Zettel wird es {t_de} fertig: {t_ru}."}]}
    return f, (frage2, frage2_de)

def atele_kunde(kid, r):
    k = ATELE_K[kid]
    f, (frage2, frage2_de) = atele_felder(kid, k)
    r["felder"].update(f)
    de = BEST[k["w"]][1]
    t_ru, t_de, t_name, _ = TAGE[k["tag"]]
    _, komp_de, _, _ = KOMP[k["richtung"]]
    _, _, obj_kurz = k["aend"]
    name2 = MASS2[k["m2"][0]][3]
    r["p"].update({
      "stoffe": ", ".join(form(FARBEN[x][0], "f") for x in k["zeige"][:2]) + " и " + form(FARBEN[k["zeige"][2]][0], "f"),
      "stoffe_de": ", ".join(ARTEN_FARBE[x] for x in k["zeige"][:2]) + " und " + ARTEN_FARBE[k["zeige"][2]],
      "frage_mass2": frage2, "frage_mass2_de": frage2_de,
      "termin": f"Бу'дет гото'во {t_ru}.", "termin_de": f"Es wird {t_de} fertig sein.",
    })
    r["zettel"]["atele"] = [
      f"Du bestellst: {de} nach Maß",
      f"Stoff: {ARTEN_FARBE[k['stoff']]}",
      f"Maße: Körpergröße {k['rost']} cm · {name2} {k['m2'][1]} cm",
      f"Wunsch: {obj_kurz} {k['n']} cm {komp_de}",
      f"Frage: Wann ist es fertig? (Antwort: {t_name})",
    ]
    r["stoff"] = FARBE_HEX[k["stoff"]]
    # Anprobe im Raum: das gekaufte Hauptteil (ware1 aus der Auswahl)
    r["anprobe"] = ANPROBE[kid]

ANPROBE = {  # gekauftes Hauptteil: Art, Farbe, Passform bei der ersten Anprobe
 "k1": {"art": "anzug", "farbe": FARBE_HEX["seryy"], "passt": "gross"},
 "k2": {"art": "jacke", "farbe": FARBE_HEX["korichnevyy"], "passt": "klein"},
 "k3": {"art": "hose", "farbe": FARBE_HEX["chernyy"], "passt": "gross"},
 "k4": {"art": "mantel", "farbe": FARBE_HEX["bezhevyy"], "passt": "klein"},
 "k5": {"art": "jeans", "farbe": FARBE_HEX["siniy"], "passt": "klein"},
 "k6": {"art": "pulli", "farbe": FARBE_HEX["zelenyy"], "passt": "gross"},
 "k7": {"art": "schuhe", "farbe": FARBE_HEX["chernyy"], "passt": "klein"},
}
for _r in R:
    atele_kunde(_r["id"], _r)

# ------------------------------------------------------------------ Drumherum und Auskunft
U = [  # (id, ru, de, genus, Beispielsatz, Hinweis)
 ("pol", "пол", "der Boden", "m", "Пол в магази'не чи'стый.", "на полу' – auf dem Boden (Sonderendung -у)"),
 ("stena", "стена'", "die Wand", "f", "Сте'ны в магази'не си'ние.", "на стене' – an der Wand; Mehrzahl: сте'ны"),
 ("lampa", "ла'мпа", "die Lampe", "f", "Ла'мпа све'тит над по'лкой.", None),
 ("vitrina", "витри'на", "das Schaufenster, die Vitrine", "f", "Вот витри'на.", "в витри'не – im Schaufenster"),
 ("dver", "дверь", "die Tür", "f", "Дверь откры'та.", "weiblich, obwohl auf -ь: э'та дверь"),
 ("vyveska", "вы'веска", "das Ladenschild", "f", "Над две'рью виси'т вы'веска.", "над две'рью – über der Tür (над + Instrumental)"),
 ("zanaveska", "занаве'ска", "der Vorhang (an der Kabine)", "f", "Занаве'ска виси'т у приме'рочной.", "Vorhang der Kabine; auch für Gardinen am Fenster"),
 ("stoyka", "сто'йка", "der Ständer, die Theke", "f", "Га'лстуки вися'т на сто'йке.", "сто'йка для га'лстуков = der Krawattenständer; на сто'йке – am Ständer"),
 ("stol", "стол", "der Tisch", "m", "Ремни' лежа'т на столе'.", "на столе' – auf dem Tisch"),
 ("kreslo", "кре'сло", "der Sessel", "n", "Кре'сла стоя'т на ковре'.", "Mehrzahl: кре'сла"),
 ("kovyor", "ковёр", "der Teppich", "m", "На полу' лежи'т ковёр.", "Genitiv: ковра' – das ё fällt weg, die Betonung wandert"),
 ("tsennik", "це'нник", "das Preisschild", "m", "На столе' стои'т це'нник.", "цена' = der Preis"),
 ("tsvetok", "цвето'к", "die Blume", "m", "У окна' стои'т цвето'к.", "Mehrzahl: цветы'; Genitiv: цветка'"),
 ("kolonna", "коло'нна", "die Säule", "f", "У коло'нны стои'т кре'сло.", "Mehrzahl: коло'нны"),
 ("galereya", "галере'я", "die Galerie", "f", "Лю'ди хо'дят по галере'е.", "по галере'е – durch die Galerie (по + Dativ); das GUM hat drei Galerien übereinander"),
 ("ekran", "экра'н", "der Bildschirm", "m", "На экра'не – цена'.", "на экра'не – auf dem Bildschirm; Mehrzahl: экра'ны"),
 ("paket_m", "паке'т", "die Tüte", "m", "Костю'м лежи'т в паке'те.", "в паке'те – in der Tüte; Mehrzahl: паке'ты"),
 ("plakat", "плака'т", "das Plakat", "m", "На стене' виси'т плака'т.", "Mehrzahl: плака'ты"),
 ("podium", "по'диум", "das Podest", "m", "Манеке'н стои'т на по'диуме.", "на по'диуме – auf dem Podest"),
 ("korobka", "коро'бка", "die Schachtel", "f", "Носки' лежа'т в коро'бке.", "в коро'бке – in der Schachtel"),
 ("chasy", "часы'", "die Uhr", "pl", "Часы' вися'т над ка'ссой.", "nur im Plural: часы' = eine Uhr; Verb im Plural: вися'т"),
 ("steklo_kryshi", "стекля'нная кры'ша", "das Glasdach", "f", "Над за'лом стекля'нная кры'ша.", "стекло' = das Glas, кры'ша = das Dach"),
 ("kryuchok", "крючо'к", "der Haken", "m", "На крючке' виси'т шарф.", "на крючке' – am Haken (das о fällt aus: крючо'к → крючка')"),
 ("stul", "стул", "der Stuhl", "m", "Пиджа'к лежи'т на сту'ле.", "на сту'ле – auf dem Stuhl; Mehrzahl: сту'лья"),
 ("yashchik", "я'щик", "die Schublade, der Kasten", "m", "Шарф лежи'т в я'щике.", "в я'щике – in der Schublade (im Zug: der Kasten unter der Liege)"),
 ("maneken", "манеке'н", "die Schaufensterpuppe", "m", "Манеке'н стои'т на по'диуме.", "auch die Puppe zum Einkleiden: на манеке'не – an der Puppe"),
 ("portnoy", "портно'й", "der Schneider", "m", "Портно'й шьёт костю'м.", "eigentlich ein Adjektiv („Schneider-“); weiblich: портни'ха"),
 ("tkan", "ткань", "der Stoff", "f", "Ткань для костю'ма — се'рая.", "endet auf -ь und ist weiblich: э'та ткань"),
 ("shveynaya_mashina", "шве'йная маши'на", "die Nähmaschine", "f", "Шве'йная маши'на стои'т на столе'.", "шить = nähen; шве'йный = Näh-"),
 ("santimetr", "сантиме'тр", "der Zentimeter", "m", "Рост — сто во'семьдесят сантиме'тров.", "1 сантиме'тр, 2–4 сантиме'тра, ab 5 сантиме'тров"),
 ("nozhnitsy", "но'жницы", "die Schere", "pl", "Но'жницы лежа'т на столе'.", "nur im Plural: но'жницы = eine Schere"),
 ("nitki", "ни'тки", "das Garn, die Fäden", "pl", "Ни'тки лежа'т у шве'йной маши'ны.", "meist im Plural; Einzahl: ни'тка = ein Faden"),
 ("byust", "бюст", "die Schneiderbüste", "m", "Бюст стои'т в ателье'.", "ателье' (n) = das Atelier, unveränderlich: в ателье'"),
 ("pokupatel", "покупа'тель", "der Kunde", "m", "Покупа'тель смо'трит на га'лстуки.", "Weiblich: покупа'тельница"),
 ("veshalka", "ве'шалка", "die Kleiderstange, der Bügel", "f", "Костю'мы вися'т на ве'шалке.", "пове'сить пальто' на ве'шалку – den Mantel aufhängen"),
 ("polka", "по'лка", "das Regal, das Brett", "f", "Руба'шки лежа'т на по'лке.", "на по'лку (wohin?) – auf das Regal, на по'лке (wo?) – auf dem Regal"),
 ("polka_obuvi", "по'лка для о'буви", "das Schuhregal", "f", "Боти'нки стоя'т на по'лке для о'буви.", "о'бувь = Schuhwerk (nur Einzahl): по'лка для о'буви – ein Regal für Schuhe"),
]

PLATZ = {  # Wort-id → (Russisch, Deutsch): Ort im Raum, von der Tür aus gesehen (Blick nach Norden; links = Westen)
 "kostyum": ("У за'дней стены', сле'ва, ря'дом с приме'рочной.", "An der hinteren Wand, links, neben den Umkleidekabinen."),
 "bryuki": ("У за'дней стены', ря'дом с костю'мами.", "An der hinteren Wand, neben den Anzügen."),
 "rubashka": ("На большо'й по'лке у за'дней стены': наверху'.", "Auf dem großen Regal an der hinteren Wand: ganz oben."),
 "sviter": ("На большо'й по'лке у за'дней стены': посереди'не.", "Auf dem großen Regal an der hinteren Wand: in der Mitte."),
 "dzhinsy": ("На большо'й по'лке у за'дней стены': внизу'.", "Auf dem großen Regal an der hinteren Wand: unten."),
 "palto": ("Спра'ва, на ве'шалке в середи'не за'ла.", "Rechts, an der Stange in der Mitte des Ladens."),
 "kurtka": ("Там же, на ве'шалке: ря'дом с пальто'.", "Ebenfalls dort, an der Stange: neben den Mänteln."),
 "botinki": ("Спра'ва, на по'лке для о'буви о'коло ве'шалки.", "Rechts, auf dem Schuhregal bei der Kleiderstange."),
 "galstuk": ("В середи'не за'ла, на столе', на сто'йке.", "In der Mitte des Ladens, auf dem Tisch, am Ständer."),
 "remen": ("На столе', ря'дом с га'лстуками.", "Auf dem Tisch, neben den Krawatten."),
 "noski": ("На столе', в коро'бке.", "Auf dem Tisch, in der Schachtel."),
 "sharf": ("На столе', ря'дом с ша'пкой.", "Auf dem Tisch, neben der Mütze."),
 "shapka": ("На столе', ря'дом с ша'рфом.", "Auf dem Tisch, neben dem Schal."),
 "pidzhak": ("В середи'не за'ла, сле'ва: на манеке'не.", "In der Mitte des Ladens, links: an der Puppe."),
 "razmer": ("Над костю'мами, на стене'.", "Über den Anzügen, an der Wand."),
 "zerkalo": ("Сле'ва, у приме'рочной.", "Links, bei der Umkleidekabine."),
 "primerochnaya": ("Сле'ва, у стены'.", "Links, an der Wand."),
 "kassa": ("Спра'ва, у вы'хода.", "Rechts, am Ausgang."),
}
assert set(PLATZ) == {w[0] for w in W} - {"prodavets", "kassirsha"}, "Auskunft: je Wort außer den Mitarbeitern ein Platz"

auskunft = {
  "titel": "Mitarbeiter fragen",
  "gruss": {"ru": "Здра'вствуйте! Чем могу' помо'чь?", "de": "Guten Tag! Wie kann ich helfen?"},
  "frage": {"ru": "Извини'те, где {wort}?", "de": "Entschuldigung, wo {ist} {wort}?"},
  "dank": {"ru": "Спаси'бо!", "de": "Danke!"},
  "bitte": {"ru": "Пожа'луйста!", "de": "Bitte!"},
  "nochmal": {"ru": "Ещё раз", "de": "Antwort noch einmal hören"},
  "weiter": {"ru": "Друго'й вопро'с", "de": "Nach etwas anderem fragen"},
  "richtung": {
    "nah": {"ru": "Вот здесь, ря'дом.", "de": "Gleich hier, nebenan."},
    "vorn": {"ru": "Вон там, пря'мо.", "de": "Dort drüben, geradeaus."},
    "links": {"ru": "Вон там, сле'ва от вас.", "de": "Dort drüben, links von Ihnen."},
    "rechts": {"ru": "Вон там, спра'ва от вас.", "de": "Dort drüben, rechts von Ihnen."},
    "hinten": {"ru": "Там, позади' вас.", "de": "Dort, hinter Ihnen."},
  },
  "orte": {i: {"ru": ru, "de": de} for i, (ru, de) in PLATZ.items()},
}

szenen = {
 "theke": {
  "titel": "Auswählen", "zettel_titel": "Dein Zettel",
  "geschafft": "Ausgesucht! Jetzt geht es zur Anprobe.",
  "start": "hallo",
  "knoten": {
   "hallo": {"sprecher": "prodavets", "text": "Здра́вствуйте! Чем могу́ помо́чь?", "de": "Guten Tag! Wie kann ich Ihnen helfen?",
             "feld": "brauche1", "weiter": "zeigen1"},
   "zeigen1": {"sprecher": "prodavets", "text": "{zeigen1}", "de": "{zeigen1_de}", "feld": "gefallen1", "weiter": "gut"},
   "gut": {"sprecher": "prodavets", "text": "Хоро́ший вы́бор!", "de": "Gute Wahl!", "feld": "preis1", "weiter": "preis"},
   "preis": {"sprecher": "prodavets", "text": "{preis1} Что́-нибудь ещё?", "de": "{preis1_de} Sonst noch etwas?",
             "feld": "brauche2", "weiter": "zeigen2"},
   "zeigen2": {"sprecher": "prodavets", "text": "{zeigen2}", "de": "{zeigen2_de}", "feld": "gefallen2", "weiter": "anprobe"},
   "anprobe": {"sprecher": "prodavets", "text": "{anprobe}", "de": "{anprobe_de}",
     "optionen": [
       {"text": "Спаси́бо, с удово́льствием!", "de": "Danke, gern!", "ende": True},
       {"text": "Не за что!", "de": "Keine Ursache!",
        "hinweis": "„Не за что“ sagt man, wenn sich jemand bei dir bedankt. Hier bedankst du dich: Спаси́бо!"}]},
  }},
 "anprobe": {
  "titel": "Anprobe", "zettel_titel": "Dein Zettel",
  "geschafft": "Passt wie angegossen!",
  "start": "groesse",
  "knoten": {
   "groesse": {"sprecher": "prodavets", "text": "Како́й у вас разме́р?", "de": "Welche Größe haben Sie?",
               "feld": "groesse", "weiter": "bitte"},
   "bitte": {"sprecher": "prodavets", "text": "Вот, пожа́луйста.", "de": "Bitte schön.",
     "optionen": [
       {"text": "Спаси́бо. Мо́жно приме́рить?", "de": "Danke. Darf ich es anprobieren?", "weiter": "kabine"},
       {"text": "Спаси́бо. Мо́жно заплати́ть?", "de": "Danke. Kann ich bezahlen?",
        "hinweis": "Erst anprobieren! Frag: Мо́жно приме́рить?"},
       {"text": "Спаси́бо. Мо́жно посмотре́ть?", "de": "Danke. Darf ich mal sehen?",
        "hinweis": "Ansehen kannst du es schon – jetzt möchtest du es anprobieren: приме́рить."}]},
   "kabine": {"sprecher": "prodavets", "text": "Коне́чно! Приме́рочная – сле́ва.", "de": "Natürlich! Die Umkleidekabine ist links.",
              "weiter": "drin"},
   "drin": {"sprecher": "erzaehler", "text": "Вы в приме́рочной и примеря́ете {akk1}.", "de": "Sie sind in der Kabine und probieren {akk1_de} an.",
            "pause": 600, "raum": "vorhang_zu", "weiter": "wie"},
   "wie": {"sprecher": "prodavets", "text": "Ну как?", "de": "Na, wie ist es?", "raum": ["vorhang_auf", "spiegel"],
           "feld": "passt1", "weiter": "bringe"},
   "bringe": {"sprecher": "prodavets", "text": "{bringe}", "de": "{bringe_de}", "weiter": "nochmal"},
   "nochmal": {"sprecher": "erzaehler", "text": "Вы примеря́ете друго́й разме́р.", "de": "Sie probieren eine andere Größe an.",
               "pause": 600, "raum": "vorhang_zu", "weiter": "jetzt"},
   "jetzt": {"sprecher": "prodavets", "text": "А тепе́рь?", "de": "Und jetzt?", "raum": ["vorhang_auf", "spiegel_passt"],
             "feld": "passt2", "weiter": "nehmen"},
   "nehmen": {"sprecher": "prodavets", "text": "Отли́чно! Берёте?", "de": "Prima! Nehmen Sie es?",
     "optionen": [
       {"text": "Да, беру́!", "de": "Ja, ich nehme es!", "weiter": "fertig"},
       {"text": "Да, берёте!", "de": "Ja, Sie nehmen es!",
        "hinweis": "берёте heißt „Sie nehmen“. Ich nehme: беру́."},
       {"text": "Нет, спаси́бо.", "de": "Nein, danke.",
        "hinweis": "Es passt doch genau – laut Zettel nimmst du es."}]},
   "fertig": {"sprecher": "prodavets", "text": "Прекра́сно! Ка́сса – спра́ва.", "de": "Wunderbar! Die Kasse ist rechts.", "raum": "spiegel_weg",
     "optionen": [
       {"text": "Спаси́бо большо́е!", "de": "Vielen Dank!", "ende": True},
       {"text": "Пожа́луйста!", "de": "Bitte!",
        "hinweis": "Der Verkäufer hat dir geholfen – du bedankst dich: Спаси́бо!"}]},
  }},
 "kasse": {
  "titel": "Kasse", "zettel_titel": "Dein Zettel",
  "geschafft": "Bezahlt – viel Freude mit den neuen Sachen!",
  "start": "band",
  "knoten": {
   "band": {"sprecher": "erzaehler", "text": "Вы на ка́ссе. Касси́рша пробива́ет поку́пки.",
            "de": "Sie sind an der Kasse. Die Kassiererin tippt die Einkäufe ein.", "aktion": "scannen", "weiter": "alles"},
   "alles": {"sprecher": "kassirsha", "text": "Э́то всё?", "de": "Ist das alles?",
     "optionen": [
       {"text": "Да, э́то всё.", "de": "Ja, das ist alles.", "weiter": "zahlart"},
       {"text": "Да, э́то все.", "de": "Ja, das sind alle.",
        "hinweis": "все heißt „alle“ (Leute). „Alles“ ist всё – mit ё."},
       {"text": "Нет, спаси́бо.", "de": "Nein, danke.",
        "hinweis": "Du hast alles vom Zettel. Antworte: Да, э́то всё."}]},
   "zahlart": {"sprecher": "kassirsha", "text": "Нали́чными и́ли ка́ртой?", "de": "Bar oder mit Karte?",
     "optionen": [
       {"text": "Нали́чными.", "de": "Bar.", "zahlart": "bar", "weiter": "summe"},
       {"text": "Ка́ртой.", "de": "Mit Karte.", "zahlart": "karte", "weiter": "summe"}]},
   "summe": {"sprecher": "kassirsha", "text": "С вас {summe}.", "de": "Das macht {summe_de}.", "aktion": "bezahlen", "weiter": "chek"},
   "chek": {"sprecher": "kassirsha", "text": "Вот ваш чек. Носи́те на здоро́вье!", "de": "Hier ist Ihr Kassenbon. Viel Freude beim Tragen!",
     "optionen": [
       {"text": "Спаси́бо! До свида́ния!", "de": "Danke! Auf Wiedersehen!", "ende": True},
       {"text": "На здоро́вье!", "de": "Wohl bekomm’s!",
        "hinweis": "„Носи́те на здоро́вье“ ist ein guter Wunsch – darauf sagt man Спаси́бо."}]},
  }},
}

szenen["atele"] = {
  "titel": "Maßatelier", "zettel_titel": "Dein Zettel",
  "geschafft": "Bestellt – zum Termin ist alles fertig!",
  "start": "hallo",
  "knoten": {
   "hallo": {"sprecher": "portnoy", "text": "Здра'вствуйте! Что вы хоти'те заказа'ть?", "de": "Guten Tag! Was möchten Sie bestellen?",
             "feld": "wunsch", "weiter": "stoff"},
   "stoff": {"sprecher": "portnoy", "text": "Вот тка'ни: {stoffe}. Кака'я вам нра'вится?", "de": "Hier sind Stoffe: {stoffe_de}. Welcher gefällt Ihnen?",
             "raum": "stoff", "feld": "stoff", "weiter": "messen"},
   "messen": {"sprecher": "portnoy", "text": "Хоро'ший вы'бор! Измеря'ем. Како'й у вас рост?", "de": "Gute Wahl! Wir messen. Wie groß sind Sie?",
              "raum": "massband", "feld": "rost", "weiter": "mass2"},
   "mass2": {"sprecher": "portnoy", "text": "{frage_mass2}", "de": "{frage_mass2_de}", "feld": "mass2", "weiter": "wunsch2"},
   "wunsch2": {"sprecher": "portnoy", "text": "Каки'е у вас пожела'ния?", "de": "Welche Wünsche haben Sie?", "feld": "aender", "weiter": "fertig"},
   "fertig": {"sprecher": "portnoy", "text": "Хорошо'. Всё запи'сано. Что'-нибудь ещё?", "de": "Gut. Alles ist notiert. Noch etwas?",
     "optionen": [
       {"text": "Когда' бу'дет гото'во?", "de": "Wann ist es fertig?", "weiter": "termin"},
       {"text": "Ско'лько э'то сто'ит?", "de": "Was kostet das?",
        "hinweis": "Nach dem Preis musst du hier nicht fragen. Laut Zettel möchtest du wissen, wann es fertig ist: Когда' бу'дет гото'во?"},
       {"text": "Где бу'дет гото'во?", "de": "Wo ist es fertig?",
        "hinweis": "где heißt „wo“. „Wann“ heißt когда': Когда' бу'дет гото'во?"}]},
   "termin": {"sprecher": "portnoy", "text": "{termin}", "de": "{termin_de}", "feld": "termin", "weiter": "ende"},
   "ende": {"sprecher": "portnoy", "text": "Ждём вас! До свида'ния!", "de": "Wir erwarten Sie! Auf Wiedersehen!",
     "optionen": [
       {"text": "Спаси'бо! До свида'ния!", "de": "Danke! Auf Wiedersehen!", "ende": True},
       {"text": "Здра'вствуйте!", "de": "Guten Tag!", "hinweis": "Zum Abschied sagt man До свида'ния. Здра'вствуйте ist die Begrüßung."},
       {"text": "Пожа'луйста!", "de": "Bitte!", "hinweis": "Der Schneider hat dir geholfen – du bedankst dich: Спаси'бо!"}]},
  }}

inhalt = {
  "entdecken_hinweis": "Was gibt es in der Herrenabteilung? Tippe auf den Anzug, die Krawatte, den Spiegel …",
  "naryad": naryad,
  "auftrag": auftrag,
  "umgebung": [dict(id=i, ru=ru, de=de, genus=g, satz=satz, **({"hinweis": h} if h else {})) for i, ru, de, g, satz, h in U],
  "auskunft": auskunft,
  "woerter": [dict(id=i, ru=ru, de=de, genus=g, hotspot="hs-" + i, satz=satz, hinweis=h,
                   **({"de_zahl": "sg"} if i in ("bryuki", "dzhinsy") else {}))
              for i, ru, de, g, satz, h in W],
  "reise": {
    "neu_knopf": "Nächster Einkauf →",
    "start_stufe": "theke",
    "figuren": {
      "prodavets": {"name": "Продаве́ц", "stimme": "maennlich", "blase": {"x": 0.835, "y": 0.44, "seite": "links"}},
      "kassirsha": {"name": "Касси́рша", "stimme": "weiblich", "blase": {"x": 0.955, "y": 0.5, "seite": "links"}},
      "portnoy": {"name": "Портно'й", "stimme": "maennlich", "blase": {"x": 0.935, "y": 0.34, "seite": "links"}},
      "erzaehler": {"name": "", "stimme": "erzaehler", "blase": {"x": 0.3, "y": 0.45}},
    },
    "reisende": R,
    "szenen": szenen,
  },
}
json.dump(modul, open(os.path.join(B, "modul.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
json.dump(betone(inhalt), open(os.path.join(B, "inhalt.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(R), "Kunden,", len(W), "Wörter; Summen:", [r["preis"] for r in R])
