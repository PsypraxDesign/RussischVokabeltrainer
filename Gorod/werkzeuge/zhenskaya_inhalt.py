"""Erzeugt module/zhenskaya/modul.json und inhalt.json (Damenmode im GUM).

Aussuchen (Farbe passt sich ans Nomen an), Anprobe (Akkusativ, Größe als Ordnungszahl,
мал/велик, Dativ вам/мне, Akkusativ-Pronomen), Kasse (для + Genitiv), Umtausch (vozvrat: обменя́ть/верну́ть,
нет + Genitiv), Wer ist das? (kto: в + Präpositiv, на ней/нём) und Einkleiden (naryad: наде́ньте + Akkusativ)
entstehen hier aus wenigen Tabellen, damit alle Formen einheitlich sind. Das Ersatzbild innen.svg bekommt die
sieben Personen von kto zwischen den PERSONEN-Marken (wird bei jedem Lauf neu geschrieben). Aufruf aus dem Gorod-Ordner:
    python werkzeuge/zhenskaya_inhalt.py
"""
import json, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "module", "zhenskaya")
os.makedirs(os.path.join(B, "grafik"), exist_ok=True)

modul = {
  "titel": {"ru": "же́нская оде́жда", "de": "Damenmode"},
  "praeposition": "в",
  "satz_hin": "Я иду́ в отде́л же́нской оде́жды.",
  "satz_hin_de": "Ich gehe in die Damenabteilung.",
  "stufen": ["entdecken", "hoeren", "kto", "naryad", "einkaufen", "theke", "kasse", "vozvrat"],
  "stufen_titel": {"kto": "Wer ist das?", "naryad": "Einkleiden", "einkaufen": "Aussuchen", "theke": "Anprobe", "vozvrat": "Umtausch"},
  # raum3d: begehbarer Laden (module/zhenskaya/raum3d.js)
  "grafik": {"aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg", "raum3d": "raum3d.js",
             "raum3d_laden": {"zeichen": "👗", "text": "Die Damenabteilung wird eingerichtet …"}},
  "farbe": "#9b3d6b",
  "breite": 250
}

W = [  # id, ru, de, genus, Satz, Hinweis
 # Kleidung in zwei Farben – die Farbe richtet sich nach dem Nomen
 ("plate_krasnoe", "кра́сное пла́тье", "das rote Kleid", "n", "Кра́сное пла́тье дли́нное.", "пла́тье ist sächlich: кра́сн-ое. Plural: пла́тья"),
 ("plate_sinee", "си́нее пла́тье", "das blaue Kleid", "n", "Си́нее пла́тье коро́ткое.", "си́ний hat ein weiches н: си́ний, си́няя, си́нее, си́ние"),
 ("yubka_chernaya", "чёрная ю́бка", "der schwarze Rock", "f", "Чёрная ю́бка дли́нная.", "der Rock – aber ю́бка ist weiblich: чёрн-ая"),
 ("yubka_krasnaya", "кра́сная ю́бка", "der rote Rock", "f", "Кра́сная ю́бка коро́ткая.", "кра́сный – кра́сная – кра́сное – кра́сные: die Endung folgt dem Nomen"),
 ("bryuki_sinie", "си́ние брю́ки", "die blaue Hose", "pl", "Си́ние брю́ки дли́нные.", "брю́ки gibt es nur im Plural – die Farbe auch: си́ни-е"),
 ("bryuki_chernye", "чёрные брю́ки", "die schwarze Hose", "pl", "Чёрные брю́ки у́зкие.", "nur im Plural: чёрные брю́ки – eine Hose"),
 ("sviter_belyy", "бе́лый сви́тер", "der weiße Pullover", "m", "Бе́лый сви́тер лежи́т на по́лке.", "сви́тер ist männlich: бе́л-ый (aus dem Englischen: sweater)"),
 ("sviter_krasnyy", "кра́сный сви́тер", "der rote Pullover", "m", "Кра́сный сви́тер тёплый.", "кра́сный сви́тер (m), кра́сная ю́бка (f), кра́сное пла́тье (n)"),
 # Kleidung in einer Farbe
 ("bluzka", "блу́зка", "die Bluse", "f", "Блу́зка бе́лая.", "Plural: блу́зки"),
 ("kurtka", "ку́ртка", "die Jacke", "f", "Ку́ртка зелёная.", "Plural: ку́ртки"),
 ("palto", "пальто́", "der Mantel", "n", "Пальто́ тёплое.", "unveränderlich: в пальто́, без пальто́. Sächlich: тёплое пальто́"),
 ("sharf", "шарф", "der Schal", "m", "Шарф дли́нный.", "шарф ist männlich: дли́нный шарф"),
 ("perchatki", "перча́тки", "die Handschuhe", "pl", "Перча́тки лежа́т на по́лке.", "Singular: перча́тка; ein Paar Handschuhe: па́ра перча́ток"),
 ("tufli", "ту́фли", "die Pumps", "pl", "Ту́фли на высо́ком каблуке́.", "Singular: ту́фля – ein Damenschuh"),
 ("sapogi", "сапоги́", "die Stiefel", "pl", "Сапоги́ стоя́т на по́диуме.", "Singular: сапо́г; ein Paar Stiefel: па́ра сапо́г"),
 ("sumka", "су́мка", "die Handtasche", "f", "Су́мка ко́жаная.", "у меня́ есть су́мка – ich habe eine Tasche"),
 # Die Abteilung
 ("razmer", "разме́р", "die Größe", "m", "Како́й у вас разме́р?", "Größen sind Ordnungszahlen: 46-й (со́рок шесто́й) разме́р = Größe 46"),
 ("primerochnaya", "приме́рочная", "die Umkleidekabine", "f", "Приме́рочная свобо́дна.", "eigentlich ein Adjektiv: в приме́рочной – in der Kabine. Von приме́рить – anprobieren"),
 ("zerkalo", "зе́ркало", "der Spiegel", "n", "Зе́ркало большо́е.", "смотре́ть в зе́ркало – in den Spiegel schauen (в + Akkusativ)"),
 ("veshalka", "ве́шалка", "der Kleiderbügel", "f", "Ве́шалка пуста́я.", "ве́шалка heißt auch Garderobe oder Kleiderständer"),
 ("maneken", "манеке́н", "die Schaufensterpuppe", "m", "Манеке́н в жёлтом пла́тье.", "манеке́н ist männlich – auch im Kleid. в + Präpositiv: в жёлтом пла́тье"),
 ("polka", "по́лка", "das Regal", "f", "На по́лке лежа́т сви́теры.", "на по́лке – im Regal (wörtlich: auf dem Brett)"),
 ("prodavshchitsa", "продавщи́ца", "die Verkäuferin", "f", "Продавщи́ца улыба́ется.", "männlich: продаве́ц"),
 ("kassa", "ка́сса", "die Kasse", "f", "Ка́сса у вы́хода.", "у + Genitiv: вы́ход → у вы́хода (am Ausgang)"),
 ("kassir", "касси́р", "der Kassierer, die Kassiererin", "m", "Касси́р сиди́т за ка́ссой.", "касси́р ist männlich, gilt aber auch für Frauen; umgangssprachlich: касси́рша"),
]
WORT = {i: (ru, de, g) for i, ru, de, g, _, _ in W}

# ------------------------------------------------------------------ Sachen für den Zettel
# Preis (₽), Bild, deutsches Pronomen (Nominativ, Akkusativ) für die Anprobe
SACHEN = {
 "plate_krasnoe": (2400, "👗", "es", "es"), "plate_sinee": (2200, "👗", "es", "es"),
 "yubka_chernaya": (1600, "👗", "er", "ihn"), "yubka_krasnaya": (1500, "👗", "er", "ihn"),
 "bryuki_sinie": (1900, "👖", "sie", "sie"), "bryuki_chernye": (2000, "👖", "sie", "sie"),
 "sviter_belyy": (2100, "🧶", "er", "ihn"), "sviter_krasnyy": (1800, "🧶", "er", "ihn"),
 "bluzka": (1300, "👚", "sie", "sie"), "tufli": (2300, "👠", "sie", "sie"),
 "sharf": (600, "🧣", "er", "ihn"), "perchatki": (500, "🧤", "sie", "sie"), "sumka": (1200, "👜", "sie", "sie"),
}
# Die andere Farbe desselben Stücks (falsche Antwort beim Suchen)
PARTNER = {"plate_krasnoe": "plate_sinee", "plate_sinee": "plate_krasnoe", "yubka_chernaya": "yubka_krasnaya",
           "yubka_krasnaya": "yubka_chernaya", "bryuki_sinie": "bryuki_chernye", "bryuki_chernye": "bryuki_sinie",
           "sviter_belyy": "sviter_krasnyy", "sviter_krasnyy": "sviter_belyy"}
# Akkusativ (nur weiblich ändert sich) und typischer Fehler beim Anpassen der Farbe
AKK = {"yubka_chernaya": "чёрную ю́бку", "yubka_krasnaya": "кра́сную ю́бку"}
FEHLER_FARBE = {
 "plate_krasnoe": ("кра́сный пла́тье", "пла́тье ist sächlich: кра́сное пла́тье."),
 "plate_sinee": ("си́ний пла́тье", "пла́тье ist sächlich: си́нее пла́тье."),
 "yubka_chernaya": ("чёрная ю́бка", "иска́ть + Akkusativ: чёрная ю́бка → чёрную ю́бку."),
 "yubka_krasnaya": ("кра́сная ю́бка", "иска́ть + Akkusativ: кра́сная ю́бка → кра́сную ю́бку."),
 "bryuki_sinie": ("си́нюю брю́ки", "брю́ки sind Plural: си́ние брю́ки."),
 "bryuki_chernye": ("чёрный брю́ки", "брю́ки sind Plural: чёрные брю́ки."),
 "sviter_belyy": ("бе́лое сви́тер", "сви́тер ist männlich: бе́лый сви́тер."),
 "sviter_krasnyy": ("кра́сная сви́тер", "сви́тер ist männlich: кра́сный сви́тер."),
}
NOMEN = {"plate_krasnoe": "пла́тье", "plate_sinee": "пла́тье", "yubka_chernaya": "ю́бка", "yubka_krasnaya": "ю́бка",
         "bryuki_sinie": "брю́ки", "bryuki_chernye": "брю́ки", "sviter_belyy": "сви́тер", "sviter_krasnyy": "сви́тер"}
# Deutscher Akkusativ für „Ich suche …“
DE_AKK = {"plate_krasnoe": "das rote Kleid", "plate_sinee": "das blaue Kleid", "yubka_chernaya": "den schwarzen Rock",
          "yubka_krasnaya": "den roten Rock", "bryuki_sinie": "die blaue Hose", "bryuki_chernye": "die schwarze Hose",
          "sviter_belyy": "den weißen Pullover", "sviter_krasnyy": "den roten Pullover"}
# „Ich suche …“ im Laden: unbestimmter Artikel (das Russische hat keinen Artikel; „Ich suche ein rotes Kleid“ ist das natürliche Deutsch)
DE_SUCHE = {"plate_krasnoe": "ein rotes Kleid", "plate_sinee": "ein blaues Kleid", "yubka_chernaya": "einen schwarzen Rock",
            "yubka_krasnaya": "einen roten Rock", "bryuki_sinie": "eine blaue Hose", "bryuki_chernye": "eine schwarze Hose",
            "sviter_belyy": "einen weißen Pullover", "sviter_krasnyy": "einen roten Pullover"}
GENUS_DE = {"m": "männlich", "f": "weiblich", "n": "sächlich", "pl": "Plural"}
PRON = {"m": "он", "f": "она́", "n": "оно́", "pl": "они́"}
PRON_AKK = {"m": "его́", "f": "её", "n": "его́", "pl": "их"}
FALSCHES_GENUS = {"m": "f", "f": "m", "n": "f", "pl": "n"}
KURZ = {"klein": {"m": "мал", "f": "мала́", "n": "мало́", "pl": "малы́"},
        "gross": {"m": "вели́к", "f": "велика́", "n": "велико́", "pl": "велики́"}}
KURZ_DE = {"klein": "zu klein", "gross": "zu groß"}
# Größe in Ziffern mit Endung (46-й): ausgeschrieben („со́рок шесто́й“) hält die Grammatik-Suche
# das Ordinal für ein gezähltes Nomen und erklärt „Genitiv Plural“. Gesprochen klingt beides gleich.
ORD = {42: ("42-й", "42-я", "со́рок второ́й"), 44: ("44-й", "44-я", "со́рок четвёртый"),
       46: ("46-й", "46-я", "со́рок шесто́й"), 48: ("48-й", "48-я", "со́рок восьмо́й")}
FUER = {  # für wen: Nominativ, Genitiv, deutsch
 "mama": ("ма́ма", "ма́мы", "Mama"), "sestra": ("сестра́", "сестры́", "deine Schwester"),
 "babushka": ("ба́бушка", "ба́бушки", "Oma"), "podruga": ("подру́га", "подру́ги", "deine Freundin"),
}

HUNDERTER = ["", "сто", "две́сти", "три́ста", "четы́реста", "пятьсо́т", "шестьсо́т", "семьсо́т", "восемьсо́т", "девятьсо́т"]
# nach сто́ит steht der Akkusativ: ты́сяча → ты́сячу
TAUSEND = {1: "ты́сячу", 2: "две ты́сячи", 3: "три ты́сячи", 4: "четы́ре ты́сячи", 5: "пять ты́сяч"}

def rubel(n):
    """Nur volle Hunderter bis 5900 – dann heißt es immer рубле́й."""
    t, h = divmod(n, 1000)
    return " ".join(x for x in (TAUSEND.get(t, ""), HUNDERTER[h // 100], "рубле́й") if x)

def gross(t): return t[0].upper() + t[1:]
de_gross = gross

def kundin(id, haupt, dazu, zub, groesse, problem, fuer, tasche, zahlart):
    teile = [haupt, dazu, zub]
    ru_h, de_h, g = WORT[haupt]
    noun = NOMEN[haupt]
    preis_h, _, de_pron, de_akk = SACHEN[haupt]
    groesse2 = groesse + 2 if problem == "klein" else groesse - 2
    liste = [{"ware": w, "menge": 1, "text": WORT[w][0], "de": WORT[w][1], "bild": SACHEN[w][1]} for w in teile]
    andere = "gross" if problem == "klein" else "klein"
    fg = FALSCHES_GENUS[g]
    zub_ru, zub_de, zub_g = WORT[zub]
    ist = "sind" if zub_g == "pl" else "ist"
    pron_falsch = PRON_AKK["f"] if g in ("m", "n") else PRON_AKK["m"]

    felder = {
      "suche": {"richtig": {"text": f"Да, пожа́луйста. Я ищу́ {AKK.get(haupt, ru_h)}.", "de": f"Ja, bitte. Ich suche {DE_SUCHE[haupt]}."},
        "falsch": [{"text": f"Да, пожа́луйста. Я ищу́ {FEHLER_FARBE[haupt][0]}.", "de": f"Ja, bitte. Ich suche {DE_SUCHE[haupt]}.", "hinweis": FEHLER_FARBE[haupt][1]},
                   {"text": f"Да, пожа́луйста. Я ищу́ {AKK.get(PARTNER[haupt], WORT[PARTNER[haupt]][0])}.", "de": f"Ja, bitte. Ich suche {DE_SUCHE[PARTNER[haupt]]}.",
                    "hinweis": f"Laut Zettel suchst du {DE_AKK[haupt]} – {ru_h}."}]},
      "razmer": {"richtig": {"text": f"У меня́ {ORD[groesse][0]} разме́р.", "de": f"Ich habe Größe {groesse}."},
        "falsch": [{"text": f"У меня́ {ORD[groesse][1]} разме́р.", "de": f"Ich habe Größe {groesse}.",
                    "hinweis": f"разме́р ist männlich: {ORD[groesse][0]} разме́р – gesprochen {ORD[groesse][2]} разме́р."},
                   {"text": f"У меня́ {ORD[groesse2][0]} разме́р.", "de": f"Ich habe Größe {groesse2}.", "hinweis": f"Laut Zettel hast du Größe {groesse}."}]},
      "passt": {"richtig": {"text": f"Нет, {PRON[g]} мне {KURZ[problem][g]}.", "de": f"Nein, {de_pron} ist mir {KURZ_DE[problem]}."},
        "falsch": [{"text": f"Нет, {PRON[fg]} мне {KURZ[problem][fg]}.", "de": f"Nein, {de_pron} ist mir {KURZ_DE[problem]}.",
                    "hinweis": (f"брю́ки sind Plural: {PRON[g]} мне {KURZ[problem][g]}." if g == "pl"
                                else f"{noun} ist {GENUS_DE[g]}: {PRON[g]} мне {KURZ[problem][g]}.")},
                   {"text": f"Нет, {PRON[g]} мне {KURZ[andere][g]}.", "de": f"Nein, {de_pron} ist mir {KURZ_DE[andere]}.",
                    "hinweis": f"Laut Zettel: {KURZ_DE[problem]} – {KURZ[problem][g]}. {KURZ[andere][g]} heißt „{KURZ_DE[andere]}“."}]},
      "nehmen": {"richtig": {"text": f"Да, я {PRON_AKK[g]} возьму́.", "de": f"Ja, ich nehme {de_akk}."},
        "falsch": [{"text": f"Да, я {PRON[g]} возьму́.", "de": f"Ja, ich nehme {de_akk}.", "hinweis": f"Nach возьму́ steht der Akkusativ: {PRON[g]} → {PRON_AKK[g]}."},
                   {"text": f"Да, я {pron_falsch} возьму́.", "de": f"Ja, ich nehme {de_akk}.",
                    "hinweis": (f"брю́ки sind Plural – Akkusativ их." if g == "pl"
                                else f"{noun} ist {GENUS_DE[g]} – Akkusativ {PRON_AKK[g]}" + (" (wie männlich)." if g == "n" else "."))}]},
      "paket": ({"richtig": {"text": "Нет, спаси́бо, у меня́ есть су́мка.", "de": "Nein danke, ich habe eine Tasche."},
        "falsch": [{"text": "Нет, спаси́бо, у меня́ есть су́мку.", "de": "Nein danke, ich habe eine Tasche.", "hinweis": "у меня́ есть … + Nominativ: су́мка."},
                   {"text": "Да, оди́н паке́т, пожа́луйста.", "de": "Ja, eine Tüte, bitte.", "hinweis": "Laut Zettel hast du eine eigene Tasche dabei."}]}
        if tasche else
        {"richtig": {"text": "Да, оди́н паке́т, пожа́луйста.", "de": "Ja, eine Tüte, bitte."},
        "falsch": [{"text": "Да, одна́ паке́т, пожа́луйста.", "de": "Ja, eine Tüte, bitte.", "hinweis": "паке́т ist männlich: оди́н паке́т."},
                   {"text": "Нет, спаси́бо, у меня́ есть су́мка.", "de": "Nein danke, ich habe eine Tasche.", "hinweis": "Laut Zettel hast du keine Tasche dabei."}]}),
    }
    if fuer:
        nom, gen, de_wer = FUER[fuer]
        felder["podarok"] = {"richtig": {"text": f"Да, для {gen}.", "de": f"Ja, für {de_wer.replace('deine', 'meine')}."},
          "falsch": [{"text": f"Да, для {nom}.", "de": f"Ja, für {de_wer.replace('deine', 'meine')}.", "hinweis": f"для + Genitiv: {nom} → {gen}."},
                     {"text": "Нет, э́то для меня́.", "de": "Nein, das ist für mich.", "hinweis": f"Laut Zettel {ist} {zub_de} ein Geschenk für {de_wer}."}]}
        zettel_geschenk = f"{de_gross(zub_de)} {ist} ein Geschenk für {de_wer}."
    else:
        felder["podarok"] = {"richtig": {"text": "Нет, э́то для меня́.", "de": "Nein, das ist für mich."},
          "falsch": [{"text": "Нет, э́то для я.", "de": "Nein, das ist für mich.", "hinweis": "для + Genitiv: я → меня́."},
                     {"text": "Да, для ма́мы.", "de": "Ja, für Mama.", "hinweis": f"Laut Zettel {ist} {zub_de} für dich selbst."}]}
        zettel_geschenk = "Alles ist für dich selbst."

    posten = [{"ru": WORT[w][0], "preis": SACHEN[w][0]} for w in teile]
    verb = "сто́ят" if g == "pl" else "сто́ит"
    return {
      "id": id, "geschlecht": "f", "zahlart": zahlart,
      "liste": liste,
      "liste_satz": "Мой спи́сок: " + ", ".join(p["text"] for p in liste[:-1]) + " и " + liste[-1]["text"] + ".",
      "posten": posten, "preis": sum(p["preis"] for p in posten),
      "p": {
        "r2": ORD[groesse2][0], "r2_de": str(groesse2),
        "akk": AKK.get(haupt, ru_h), "akk_de": DE_AKK[haupt],
        "idet": "Они́ вам о́чень иду́т!" if g == "pl" else "Вам о́чень идёт!",
        "preis_ru": f"{gross(PRON[g])} {verb} {rubel(preis_h)}.",
        "preis_de": f"{de_gross(de_h)} kostet {preis_h} Rubel.",
        "nehmen_de": de_akk,
        "zub": gross(zub_ru), "zub_de": zub_de, "zub_ist": de_gross(ist),
      },
      "zettel": {
        "theke": [f"Du suchst {DE_AKK[haupt]}.", f"Deine Größe: {groesse}", f"Beim Anprobieren: {KURZ_DE[problem]}"],
        "kasse": [zettel_geschenk,
                  "Eigene Tasche dabei" if tasche else "Keine Tasche dabei",
                  f"Bezahlen: {'bar' if zahlart == 'bar' else 'mit Karte'}"],
      },
      "felder": felder,
    }

R = [
 kundin("k1", "plate_krasnoe", "bluzka", "sharf", 44, "klein", "mama", True, "karte"),
 kundin("k2", "yubka_chernaya", "tufli", "perchatki", 46, "gross", None, False, "bar"),
 kundin("k3", "bryuki_sinie", "bluzka", "perchatki", 42, "klein", "sestra", True, "karte"),
 kundin("k4", "sviter_belyy", "yubka_chernaya", "sharf", 48, "gross", "babushka", False, "bar"),
 kundin("k5", "plate_sinee", "sharf", "sumka", 46, "gross", "podruga", False, "karte"),
 kundin("k6", "sviter_krasnyy", "bryuki_chernye", "perchatki", 44, "klein", None, True, "bar"),
 kundin("k7", "yubka_krasnaya", "bluzka", "sharf", 42, "klein", "mama", False, "karte"),
]

szenen = {
 "theke": {
  "titel": "Anprobe", "zettel_titel": "Dein Zettel",
  "geschafft": "Anprobiert – jetzt passt es!",
  "start": "hallo",
  "knoten": {
   "hallo": {"sprecher": "prodavshchitsa", "text": "Здра́вствуйте! Вам помо́чь?", "de": "Guten Tag! Kann ich Ihnen helfen?", "feld": "suche", "weiter": "razmer"},
   "razmer": {"sprecher": "prodavshchitsa", "text": "Како́й у вас разме́р?", "de": "Welche Größe haben Sie?", "feld": "razmer", "weiter": "vot"},
   "vot": {"sprecher": "prodavshchitsa", "text": "Вот, пожа́луйста.", "de": "Bitte schön.",
     "optionen": [
       {"text": "Спаси́бо. Мо́жно приме́рить?", "de": "Danke. Darf ich es anprobieren?", "weiter": "kabine"},
       {"text": "Спаси́бо, до свида́ния!", "de": "Danke, auf Wiedersehen!", "hinweis": "Du willst es doch erst anprobieren: Мо́жно приме́рить?"}]},
   "kabine": {"sprecher": "prodavshchitsa", "text": "Коне́чно. Приме́рочная – там.", "de": "Natürlich. Die Umkleidekabine ist dort.",
     "optionen": [
       {"text": "Спаси́бо!", "de": "Danke!", "weiter": "spiegel"},
       {"text": "Не за что!", "de": "Keine Ursache!", "hinweis": "„Не за что“ sagt man, wenn sich jemand bei dir bedankt. Hier bedankst du dich: Спаси́бо!"}]},
   "spiegel": {"sprecher": "erzaehler", "text": "Вы примеря́ете {akk} и смо́трите в зе́ркало.", "de": "Sie probieren {akk_de} an und schauen in den Spiegel.",
     "pause": 500, "weiter": "kak"},
   "kak": {"sprecher": "prodavshchitsa", "text": "Ну как? Подхо́дит?", "de": "Na, wie ist es? Passt es?", "feld": "passt", "weiter": "idet"},
   "idet": {"sprecher": "prodavshchitsa", "text": "Вот {r2} разме́р. {idet}", "de": "Hier ist Größe {r2_de}. Das steht Ihnen sehr gut!",
     "optionen": [
       {"text": "Спаси́бо! Мне то́же нра́вится.", "de": "Danke! Mir gefällt es auch.", "weiter": "preis"},
       {"text": "Спаси́бо! Я то́же нра́вится.", "de": "Danke! Mir gefällt es auch.", "hinweis": "нра́виться: Wem gefällt es? Russisch sagt „mir gefällt“ – мне нра́вится (Dativ)."},
       {"text": "Пожа́луйста!", "de": "Bitte!", "hinweis": "Auf ein Kompliment antwortet man mit спаси́бо."}]},
   "preis": {"sprecher": "prodavshchitsa", "text": "{preis_ru} Берёте?", "de": "{preis_de} Nehmen Sie {nehmen_de}?", "feld": "nehmen", "weiter": "kasse"},
   "kasse": {"sprecher": "prodavshchitsa", "text": "Отли́чно! Ка́сса – там, у вы́хода.", "de": "Prima! Die Kasse ist dort, am Ausgang.",
     "optionen": [
       {"text": "Спаси́бо большо́е!", "de": "Vielen Dank!", "ende": True},
       {"text": "Пожа́луйста!", "de": "Bitte!", "hinweis": "Пожа́луйста antwortet man auf спаси́бо. Hier bedankst du dich: Спаси́бо!"}]},
  }},
 "kasse": {
  "titel": "Kasse", "zettel_titel": "Dein Zettel",
  "geschafft": "Bezahlt – viel Freude mit den neuen Sachen!",
  "start": "band",
  "knoten": {
   "band": {"sprecher": "erzaehler", "text": "Вы на ка́ссе. Касси́р пробива́ет поку́пки.", "de": "Sie sind an der Kasse. Die Kassiererin scannt die Einkäufe.",
     "aktion": "scannen", "weiter": "paket"},
   "paket": {"sprecher": "kassir", "text": "Паке́т ну́жен?", "de": "Brauchen Sie eine Tüte?", "feld": "paket", "weiter": "podarok"},
   "podarok": {"sprecher": "kassir", "text": "{zub} – э́то пода́рок?", "de": "{zub_ist} {zub_de} ein Geschenk?", "feld": "podarok", "weiter": "zahlart"},
   "zahlart": {"sprecher": "kassir", "text": "Нали́чными и́ли ка́ртой?", "de": "Bar oder mit Karte?",
     "optionen": [
       {"text": "Нали́чными.", "de": "Bar.", "zahlart": "bar", "weiter": "summe"},
       {"text": "Ка́ртой.", "de": "Mit Karte.", "zahlart": "karte", "weiter": "summe"}]},
   "summe": {"sprecher": "kassir", "text": "С вас {summe}.", "de": "Das macht {summe_de}.", "aktion": "bezahlen", "weiter": "abschied"},
   "abschied": {"sprecher": "kassir", "text": "Спаси́бо за поку́пку! Носи́те с удово́льствием!", "de": "Danke für Ihren Einkauf! Viel Freude beim Tragen!",
     "optionen": [
       {"text": "Спаси́бо, до свида́ния!", "de": "Danke, auf Wiedersehen!", "ende": True},
       {"text": "Прия́тного аппети́та!", "de": "Guten Appetit!", "hinweis": "Das wünscht man beim Essen. Zum Abschied: До свида́ния!"}]},
  }},
}

# ====================================================================== Neu (Dezember 2026): 3D-Raum, Wer ist das?, Einkleiden, Umtausch
# Farben (verbindlich, wie M.FARBEN in static/raum3d_mode.js)
FARBEN = {"rot": "#c8302a", "blau": "#2b5fa8", "schwarz": "#26262c", "weiss": "#f4f1ea", "gruen": "#3f7d4e", "grau": "#6d737c",
          "braun": "#7a4e2d", "beige": "#cdb48c", "gelb": "#e8bd3c", "hellblau": "#9cc3e2", "rosa": "#e7a7b8", "violett": "#8d7cc3",
          "tuerkis": "#2f8f86"}

# Kleidung der Abteilung: Wort-id → art, Farbe, Akkusativ, Nominativ (mit Farbe), deutsch Akkusativ / Nominativ, Akkusativ / Nominativ ohne Farbe
NAR = {
 "plate_krasnoe": ("kleid", "rot", "кра́сное пла́тье", "кра́сное пла́тье", "das rote Kleid", "das rote Kleid", "пла́тье", "пла́тье"),
 "plate_sinee": ("kleid", "blau", "си́нее пла́тье", "си́нее пла́тье", "das blaue Kleid", "das blaue Kleid", "пла́тье", "пла́тье"),
 "yubka_chernaya": ("rock", "schwarz", "чёрную ю́бку", "чёрная ю́бка", "den schwarzen Rock", "der schwarze Rock", "ю́бку", "ю́бка"),
 "yubka_krasnaya": ("rock", "rot", "кра́сную ю́бку", "кра́сная ю́бка", "den roten Rock", "der rote Rock", "ю́бку", "ю́бка"),
 "bryuki_sinie": ("hose", "blau", "си́ние брю́ки", "си́ние брю́ки", "die blaue Hose", "die blaue Hose", "брю́ки", "брю́ки"),
 "bryuki_chernye": ("hose", "schwarz", "чёрные брю́ки", "чёрные брю́ки", "die schwarze Hose", "die schwarze Hose", "брю́ки", "брю́ки"),
 "sviter_belyy": ("pulli", "weiss", "бе́лый сви́тер", "бе́лый сви́тер", "den weißen Pullover", "der weiße Pullover", "сви́тер", "сви́тер"),
 "sviter_krasnyy": ("pulli", "rot", "кра́сный сви́тер", "кра́сный сви́тер", "den roten Pullover", "der rote Pullover", "сви́тер", "сви́тер"),
 "bluzka": ("bluse", "weiss", "бе́лую блу́зку", "бе́лая блу́зка", "die weiße Bluse", "die weiße Bluse", "блу́зку", "блу́зка"),
 "kurtka": ("jacke", "gruen", "зелёную ку́ртку", "зелёная ку́ртка", "die grüne Jacke", "die grüne Jacke", "ку́ртку", "ку́ртка"),
 "palto": ("mantel", "beige", "бе́жевое пальто́", "бе́жевое пальто́", "den beigen Mantel", "der beige Mantel", "пальто́", "пальто́"),
 "sharf": ("schal", "tuerkis", "бирюзо́вый шарф", "бирюзо́вый шарф", "den türkisfarbenen Schal", "der türkisfarbene Schal", "шарф", "шарф"),
 "perchatki": ("handschuhe", "violett", "фиоле́товые перча́тки", "фиоле́товые перча́тки", "die violetten Handschuhe", "die violetten Handschuhe", "перча́тки", "перча́тки"),
 "tufli": ("pumps", "schwarz", "чёрные ту́фли", "чёрные ту́фли", "die schwarzen Pumps", "die schwarzen Pumps", "ту́фли", "ту́фли"),
 "sapogi": ("stiefel", "braun", "кори́чневые сапоги́", "кори́чневые сапоги́", "die braunen Stiefel", "die braunen Stiefel", "сапоги́", "сапоги́"),
 "sumka": ("tasche", "braun", "кори́чневую су́мку", "кори́чневая су́мка", "die braune Handtasche", "die braune Handtasche", "су́мку", "су́мка"),
}
assert set(NAR) == set(WORT) - {"razmer", "primerochnaya", "zerkalo", "veshalka", "maneken", "polka", "prodavshchitsa", "kassa", "kassir"}, "NAR: alle Kleidungswörter"
KLEIDUNGS_IDS = list(NAR)

# ------------------------------------------------------------------ Umtausch: je Kundin ein Fall
def fe(r, r_de, *f):
    """Feld: richtige Antwort und falsche (text, de, hinweis)."""
    return {"richtig": {"text": r, "de": r_de},
            "falsch": [{"text": t, "de": d, "hinweis": h} for t, d, h in f]}

def wunsch_feld(haupt, verb):
    """Was will die Kundin? verb = 'tausch' oder 'zurueck'. Die falschen Formen entstehen aus den Tabellen."""
    ru_akk = AKK.get(haupt, WORT[haupt][0])
    de_akk = DE_AKK[haupt]
    g = WORT[haupt][2]
    if verb == "tausch":
        r, rde = f"Я хочу́ обменя́ть {ru_akk}.", f"Ich möchte {de_akk} umtauschen."
        anders, anders_de = f"Я хочу́ верну́ть {ru_akk}.", f"Ich möchte {de_akk} zurückgeben."
        h_anders = "Laut Zettel willst du umtauschen: обменя́ть = tauschen. верну́ть hieße „zurückgeben“."
    else:
        r, rde = f"Я хочу́ верну́ть {ru_akk}.", f"Ich möchte {de_akk} zurückgeben."
        anders, anders_de = f"Я хочу́ обменя́ть {ru_akk}.", f"Ich möchte {de_akk} umtauschen."
        h_anders = "Laut Zettel willst du das Geld zurück: верну́ть = zurückgeben. обменя́ть hieße „umtauschen“."
    glue = r.rsplit(ru_akk, 1)[0]
    if AKK.get(haupt):                       # weiblich: Nominativ statt Akkusativ
        fehler, h_fehler = glue + WORT[haupt][0] + ".", f"Nach {glue.split()[-1]} steht der Akkusativ: {WORT[haupt][0]} → {ru_akk}."
    else:
        fehler, h_fehler = glue + FEHLER_FARBE[haupt][0] + ".", FEHLER_FARBE[haupt][1]
    return fe(r, rde, (fehler, rde if verb == "tausch" else rde, h_fehler), (anders, anders_de, h_anders))

CHEK_JA = fe("Да, вот чек.", "Ja, hier ist der Kassenbon.",
             ("Да, вот че́ка.", "Ja, hier ist der Kassenbon.", "Nach вот steht der Nominativ: чек. Die Form че́ка (Genitiv) brauchst du nach нет: у меня́ нет че́ка."),
             ("К сожале́нию, у меня́ нет че́ка.", "Leider habe ich keinen Kassenbon.", "Laut Zettel hast du den Kassenbon dabei."))
CHEK_NEIN = fe("К сожале́нию, у меня́ нет че́ка.", "Leider habe ich keinen Kassenbon (wörtlich: bei mir gibt es keinen).",
               ("К сожале́нию, у меня́ нет чек.", "Leider habe ich keinen Kassenbon.", "нет + Genitiv: чек → че́ка (у меня́ нет че́ка)."),
               ("Да, вот чек.", "Ja, hier ist der Kassenbon.", "Laut Zettel hast du keinen Kassenbon dabei."))
KASSIR_BON = {"ja": ("Спаси́бо. А что не так?", "Danke. Und was stimmt nicht?"),
              "nein": ("Без че́ка мы не возвраща́ем де́ньги, но мо́жем обменя́ть. А что не так?",
                       "Ohne Kassenbon geben wir kein Geld zurück, aber wir können umtauschen. Und was stimmt nicht?")}
ENTSCHEIDUNG = {
 "tausch": fe("Да, обменя́йте, пожа́луйста.", "Ja, bitte tauschen Sie um.",
              ("Да, обменя́ть, пожа́луйста.", "Ja, bitte tauschen Sie um.", "Eine höfliche Bitte steht in der Befehlsform: обменя́йте = „tauschen Sie um“. обменя́ть ist nur die Grundform."),
              ("Нет, верни́те мне де́ньги.", "Nein, geben Sie mir das Geld zurück.", "Laut Zettel möchtest du umtauschen, nicht das Geld zurück.")),
 "geld": fe("Да, верни́те мне де́ньги, пожа́луйста.", "Ja, bitte geben Sie mir das Geld zurück.",
            ("Да, верни́те меня́ де́ньги, пожа́луйста.", "Ja, bitte geben Sie mir das Geld zurück.", "Wem gibt man das Geld zurück? „Mir“ heißt мне (Dativ), nicht меня́."),
            ("Да, обменя́йте, пожа́луйста.", "Ja, bitte tauschen Sie um.", "Laut Zettel möchtest du das Geld zurück: верни́те мне де́ньги.")),
}

def r2(kid_groesse):
    return ORD[kid_groesse][0]

VOZ = {  # Kundin → Fall
 "k1": dict(haupt="plate_krasnoe", verb="tausch", bon="ja", loesung="tausch",
   problem=fe("Оно́ мне мало́.", "Es ist mir zu klein.",
              ("Она́ мне мала́.", "Es ist mir zu klein.", "пла́тье ist sächlich: оно́ мне мало́."),
              ("Оно́ мне велико́.", "Es ist mir zu groß.", "Laut Zettel ist es zu klein: мало́. велико́ heißt „zu groß“.")),
   angebot=(f"Поня́тно. У нас есть {r2(46)} разме́р. Хоти́те обменя́ть?", "Verstanden. Wir haben Größe 46. Möchten Sie umtauschen?"),
   ergebnis=(f"Вот {r2(46)} разме́р. Пожа́луйста!", "Hier ist Größe 46. Bitte schön!"),
   zettel=["Du willst das rote Kleid umtauschen.", "Kassenbon: dabei", "Problem: zu klein – du hättest gern Größe 46"]),
 "k2": dict(haupt="yubka_chernaya", verb="tausch", bon="ja", loesung="tausch",
   problem=fe("На ю́бке нет пу́говицы.", "Am Rock fehlt ein Knopf (wörtlich: am Rock gibt es keinen Knopf).",
              ("На ю́бке нет пу́говица.", "Am Rock fehlt ein Knopf.", "нет + Genitiv: пу́говица → пу́говицы."),
              ("На ю́бке нет мо́лнии.", "Am Rock fehlt der Reißverschluss.", "Laut Zettel fehlt ein Knopf: пу́говица. мо́лния ist der Reißverschluss.")),
   angebot=("Извини́те! У нас есть така́я же ю́бка. Хоти́те обменя́ть?", "Entschuldigen Sie! Wir haben genau so einen Rock. Möchten Sie umtauschen?"),
   ergebnis=("Вот така́я же ю́бка – с пу́говицей!", "Hier ist genau so ein Rock – mit Knopf!"),
   zettel=["Du willst den schwarzen Rock umtauschen.", "Kassenbon: dabei", "Problem: ein Knopf fehlt – du möchtest denselben Rock"]),
 "k3": dict(haupt="bryuki_sinie", verb="zurueck", bon="ja", loesung="geld",
   problem=fe("Мне не нра́вится цвет.", "Die Farbe gefällt mir nicht.",
              ("Я не нра́вится цвет.", "Die Farbe gefällt mir nicht.", "нра́виться: Wem gefällt etwas? Russisch sagt „mir gefällt“ – мне нра́вится (Dativ)."),
              ("Мне не нра́вится разме́р.", "Die Größe gefällt mir nicht.", "Laut Zettel geht es um die Farbe: цвет. разме́р ist die Größe.")),
   angebot=("Поня́тно. Мы мо́жем верну́ть вам де́ньги. Согла́сны?", "Verstanden. Wir können Ihnen das Geld zurückgeben. Einverstanden?"),
   ergebnis=("Вот ва́ши де́ньги. Спаси́бо!", "Hier ist Ihr Geld. Danke!"),
   zettel=["Du willst die blaue Hose zurückgeben.", "Kassenbon: dabei", "Problem: die Farbe gefällt dir nicht – du willst das Geld zurück"]),
 "k4": dict(haupt="sviter_belyy", verb="tausch", bon="nein", loesung="tausch",
   problem=fe("Он мне вели́к.", "Er ist mir zu groß.",
              ("Она́ мне велика́.", "Er ist mir zu groß.", "сви́тер ist männlich: он мне вели́к."),
              ("Он мне мал.", "Er ist mir zu klein.", "Laut Zettel ist er zu groß: вели́к. мал heißt „zu klein“.")),
   angebot=(f"Поня́тно. У нас есть {r2(46)} разме́р. Хоти́те обменя́ть?", "Verstanden. Wir haben Größe 46. Möchten Sie umtauschen?"),
   ergebnis=(f"Вот {r2(46)} разме́р. Пожа́луйста!", "Hier ist Größe 46. Bitte schön!"),
   zettel=["Du willst den weißen Pullover umtauschen.", "Kassenbon: nicht dabei", "Problem: zu groß – du hättest gern Größe 46"]),
 "k5": dict(haupt="plate_sinee", verb="tausch", bon="ja", loesung="tausch_farbe",
   problem=fe("Я хочу́ друго́й цвет.", "Ich möchte eine andere Farbe.",
              ("Я хочу́ друго́е цвет.", "Ich möchte eine andere Farbe.", "цвет ist männlich: друго́й цвет."),
              ("Я хочу́ друго́й разме́р.", "Ich möchte eine andere Größe.", "Laut Zettel geht es um die Farbe: цвет. разме́р ist die Größe.")),
   angebot=("Поня́тно. У нас есть кра́сное пла́тье. Хоти́те обменя́ть?", "Verstanden. Wir haben das rote Kleid. Möchten Sie umtauschen?"),
   ergebnis=("Вот кра́сное пла́тье. Пожа́луйста!", "Hier ist das rote Kleid. Bitte schön!"),
   zettel=["Du willst das blaue Kleid umtauschen.", "Kassenbon: dabei", "Problem: du möchtest eine andere Farbe – das rote Kleid"]),
 "k6": dict(haupt="sviter_krasnyy", verb="tausch", bon="ja", loesung="geld_hm",
   problem=fe("Он мне мал.", "Er ist mir zu klein.",
              ("Она́ мне мала́.", "Er ist mir zu klein.", "сви́тер ist männlich: он мне мал."),
              ("Он мне вели́к.", "Er ist mir zu groß.", "Laut Zettel ist er zu klein: мал. вели́к heißt „zu groß“.")),
   angebot=("К сожале́нию, друго́го разме́ра у нас нет. Мо́жем верну́ть де́ньги.",
            "Leider haben wir keine andere Größe. Wir können das Geld zurückgeben."),
   ergebnis=("Вот ва́ши де́ньги. Извини́те!", "Hier ist Ihr Geld. Entschuldigung!"),
   zettel=["Du willst den roten Pullover umtauschen.", "Kassenbon: dabei", "Problem: zu klein – es gibt keine andere Größe, also das Geld zurück"]),
 "k7": dict(haupt="yubka_krasnaya", verb="zurueck", bon="ja", loesung="geld",
   problem=fe("На ю́бке нет мо́лнии.", "Am Rock fehlt der Reißverschluss.",
              ("На ю́бке нет мо́лния.", "Am Rock fehlt der Reißverschluss.", "нет + Genitiv: мо́лния → мо́лнии."),
              ("На ю́бке нет пу́говицы.", "Am Rock fehlt ein Knopf.", "Laut Zettel fehlt der Reißverschluss: мо́лния. пу́говица ist der Knopf.")),
   angebot=("Извини́те! Мы мо́жем верну́ть вам де́ньги. Согла́сны?", "Entschuldigen Sie! Wir können Ihnen das Geld zurückgeben. Einverstanden?"),
   ergebnis=("Вот ва́ши де́ньги. Извини́те!", "Hier ist Ihr Geld. Entschuldigung!"),
   zettel=["Du willst den roten Rock zurückgeben.", "Kassenbon: dabei", "Problem: der Reißverschluss fehlt – du willst das Geld zurück"]),
}

def voz_entscheidung(f):
    if f["loesung"] == "tausch":
        return ENTSCHEIDUNG["tausch"]
    if f["loesung"] == "geld":
        return ENTSCHEIDUNG["geld"]
    if f["loesung"] == "geld_hm":     # k6: es gibt keine andere Größe
        return fe("Хорошо́, верни́те мне де́ньги.", "Gut, geben Sie mir das Geld zurück.",
                  ("Хорошо́, верни́те меня́ де́ньги.", "Gut, geben Sie mir das Geld zurück.", "Wem gibt man das Geld zurück? „Mir“ heißt мне (Dativ), nicht меня́."),
                  ("Хорошо́, обменя́йте, пожа́луйста.", "Gut, tauschen Sie bitte um.", "Es gibt keine andere Größe – umtauschen geht nicht. Das Geld zurück: верни́те мне де́ньги."))
    # tausch_farbe (k5): gegen das rote Kleid
    return fe("Да, обменя́йте на кра́сное, пожа́луйста.", "Ja, bitte tauschen Sie es gegen das rote um.",
              ("Да, обменя́йте на кра́сный, пожа́луйста.", "Ja, bitte tauschen Sie es gegen das rote um.", "пла́тье ist sächlich: кра́сное (nicht кра́сный). Nach на steht hier der Akkusativ; bei sächlich sieht er aus wie der Nominativ."),
              ("Да, обменя́йте на си́нее, пожа́луйста.", "Ja, bitte tauschen Sie es gegen das blaue um.", "си́нее ist das blaue – das hast du schon. Laut Zettel möchtest du кра́сное."))

PROBLEM_THEKE = {"k1": "klein", "k2": "gross", "k3": "klein", "k4": "gross", "k5": "gross", "k6": "klein", "k7": "klein"}
for _r in R:
    f = VOZ[_r["id"]]
    haupt = f["haupt"]
    assert haupt == _r["liste"][0]["ware"], _r["id"]
    art, farbe = NAR[haupt][0], NAR[haupt][1]
    # Anprobe (Raum): das Teil, das sie in der Anprobe-Szene (theke) anprobiert; passt = das Problem dort (siehe kundin(...) oben)
    _r["anprobe"] = {"art": art, "farbe": FARBEN[farbe], "passt": PROBLEM_THEKE[_r["id"]]}
    _r["zurueck"] = {"art": art, "farbe": FARBEN[farbe]}
    _r["felder"].update({
      "wunsch": wunsch_feld(haupt, f["verb"]),
      "chek": CHEK_JA if f["bon"] == "ja" else CHEK_NEIN,
      "problem": f["problem"],
      "entscheidung": voz_entscheidung(f),
    })
    _r["p"].update({
      "chek_ru": KASSIR_BON[f["bon"]][0], "chek_de": KASSIR_BON[f["bon"]][1],
      "angebot_ru": f["angebot"][0], "angebot_de": f["angebot"][1],
      "ergebnis_ru": f["ergebnis"][0], "ergebnis_de": f["ergebnis"][1],
      "voz_akk": AKK.get(haupt, WORT[haupt][0]), "voz_akk_de": DE_AKK[haupt],
    })
    _r["zettel"]["vozvrat"] = f["zettel"]

# ------------------------------------------------------------------ Wer ist das? (kto): sieben Personen, Aufgaben aus Tabellen
# Kleidungsstück → Nominativ, Präpositiv (в …), Instrumental (с …), deutsch
ITEM = {
 "kleid_rot": ("кра́сное пла́тье", "кра́сном пла́тье", None, "ein rotes Kleid"),
 "schuhe_schwarz": ("чёрные ту́фли", "чёрных ту́флях", None, "schwarze Schuhe"),
 "mantel_blau": ("си́нее пальто́", "си́нем пальто́", None, "einen blauen Mantel"),
 "muetze_rot": ("кра́сная ша́пка", "кра́сной ша́пке", None, "eine rote Mütze"),
 "schal_weiss": ("бе́лый шарф", "бе́лом ша́рфе", None, "einen weißen Schal"),
 "rock_schwarz": ("чёрная ю́бка", "чёрной ю́бке", None, "einen schwarzen Rock"),
 "pulli_gruen": ("зелёный сви́тер", "зелёном сви́тере", None, "einen grünen Pullover"),
 "kleid_gelb": ("жёлтое пла́тье", "жёлтом пла́тье", None, "ein gelbes Kleid"),
 "muetze_weiss": ("бе́лая ша́пка", "бе́лой ша́пке", None, "eine weiße Mütze"),
 "hose_grau": ("се́рые брю́ки", "се́рых брю́ках", None, "eine graue Hose"),
 "anzug_grau": ("се́рый костю́м", "се́ром костю́ме", None, "einen grauen Anzug"),
 "krawatte_rot": ("кра́сный га́лстук", "кра́сном га́лстуке", "кра́сным га́лстуком", "eine rote Krawatte"),
}
# Person → Name (ru, de), Geschlecht, Kleidung, Wort für „Person“ (Akkusativ ru, Akkusativ de, Relativpronomen)
PERS = {
 "anna": dict(ru="А́нна", de="Anna", rolle="Anna, die junge Frau", g="f", items=["kleid_rot", "schuhe_schwarz"], noun=("же́нщину", "die Frau", "die")),
 "olga": dict(ru="О́льга", de="Olga", rolle="Olga, die Blonde", g="f", items=["mantel_blau", "muetze_rot"], noun=("же́нщину", "die Frau", "die")),
 "lena": dict(ru="Ле́на", de="Lena", rolle="Lena, die Rothaarige", g="f", items=["mantel_blau", "schal_weiss"], noun=("же́нщину", "die Frau", "die")),
 "vera": dict(ru="Ве́ра", de="Vera", rolle="Vera, die ältere Frau", g="f", items=["rock_schwarz", "pulli_gruen"], noun=("же́нщину", "die Frau", "die")),
 "katya": dict(ru="Ка́тя", de="Katja", rolle="Katja, das Mädchen", g="f", items=["kleid_gelb", "muetze_weiss"], noun=("де́вочку", "das Mädchen", "das")),
 "ivan": dict(ru="Ива́н", de="Iwan", rolle="Iwan, der dunkelhaarige Mann", g="m", items=["hose_grau", "pulli_gruen"], noun=("мужчи́ну", "den Mann", "der")),
 "petr": dict(ru="Пётр", de="Pjotr", rolle="Pjotr, der ältere Mann", g="m", items=["anzug_grau", "krawatte_rot"], noun=("мужчи́ну", "den Mann", "der")),
}
PRON_G = {"f": dict(na="ней", akk="её", de_nom="Sie", de_akk="sie"), "m": dict(na="нём", akk="его́", de_nom="Er", de_akk="ihn")}

def _und(xs, wort="и"):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {wort} " + xs[-1]

def kto_text(pid, items, form):
    """(ru, de, gesucht_ru, danach_ru) einer Aufgabe. form: find | wer | na | mit_wer | mit_find"""
    p = PERS[pid]; pr = PRON_G[p["g"]]
    nom = _und([ITEM[i][0] for i in items]); prep = _und([ITEM[i][1] for i in items]); de = _und([ITEM[i][3] for i in items], "und")
    if form == "find":
        return (f"Найди́те {p['noun'][0]} в {prep}.", f"Finden Sie {p['noun'][1]}, {p['noun'][2]} {de} trägt.", f"в {prep}", f"Да, э́то я! Я в {prep}.")
    if form == "wer":
        return (f"Кто в {prep}? Покажи́те.", f"Wer trägt {de}? Zeigen Sie die Person.", f"в {prep}", f"Да, э́то я! Я в {prep}.")
    if form == "na":
        return (f"Найди́те {p['noun'][0]}. На {pr['na']} {nom}.", f"Finden Sie {p['noun'][1]}. {pr['de_nom']} trägt {de}.", nom, f"Да, э́то я! На мне {nom}.")
    if form == "mit_wer":
        k = ITEM[items[0]]
        return (f"Кто с {k[2]}? Покажи́те.", f"Wer trägt {de}? Zeigen Sie die Person.", f"с {k[2]}", f"Да, э́то я! Я с {k[2]}.")
    if form == "mit_find":
        a, k = ITEM[items[0]], ITEM[items[1]]
        return (f"Найди́те {p['noun'][0]} в {a[1]} с {k[2]}.", f"Finden Sie {p['noun'][1]}, {p['noun'][2]} {de} trägt.", f"в {a[1]} с {k[2]}",
                f"Да, э́то я! Я в {a[1]} с {k[2]}.")
    raise ValueError(form)

def kto_hinweis(items, form):
    if form in ("find", "wer"):
        paare = "; ".join(f"{ITEM[i][0]} → в {ITEM[i][1]}" for i in items)
        return (f"Achte auf Kleidung und Farbe der Person. Nach в steht hier der Präpositiv (in welcher Kleidung?): {paare}. "
                "Endungen: männlich und sächlich -ом, weiblich -ой, Mehrzahl -ых."
                + (" пальто́ ändert sich nie: в си́нем пальто́." if "mantel_blau" in items else ""))
    if form == "na":
        paare = "; ".join(f"{ITEM[i][0]}" for i in items)
        return (f"На ней / на нём + Nominativ heißt „sie / er trägt …“ (wörtlich: auf ihr / auf ihm ist …). Gesucht: {paare}. "
                "Achte auf Kleidung und Farbe; ней = sie, нём = er (nach на bekommen он/она́ ein н-: на нём, на ней). Die Kleidung steht dabei im Nominativ.")
    k = ITEM["krawatte_rot"]
    extra = f" Und в {ITEM['anzug_grau'][1]} = im grauen Anzug." if form == "mit_find" else ""
    return (f"с + Instrumental heißt „mit“: {k[0]} → с {k[2]} (mit der roten Krawatte).{extra} Achte auf die Farbe und die Endung -ом.")

def kto_falsch(pid, items, gesucht_ru):
    """Je andere Person: was sie trägt (zuerst), dann was gesucht ist."""
    out = {}
    T = set(items)
    for qid, q in PERS.items():
        if qid == pid:
            continue
        traegt = _und([ITEM[i][3] for i in q["items"]], "und")
        gesucht = _und([ITEM[i][3] for i in items], "und")
        teil = ""
        gem = T & set(q["items"])
        if gem and len(T) > 1:
            teil = f" Ein Teil stimmt ({_und([ITEM[i][3] for i in sorted(gem)], 'und')}), aber es kommt auf alle Teile an."
        out[f"ziel-k-{qid}"] = (f"{q['de']} trägt {traegt}.{teil} Gesucht: {gesucht} – {gesucht_ru}.")
    return out

KTO_AUFGABEN = [  # (Person, Kleidung, Form)
 ("anna", ["kleid_rot"], "find"),
 ("petr", ["anzug_grau", "krawatte_rot"], "find"),
 ("katya", ["kleid_gelb"], "find"),
 ("vera", ["rock_schwarz"], "wer"),
 ("olga", ["mantel_blau", "muetze_rot"], "find"),
 ("lena", ["mantel_blau", "schal_weiss"], "find"),
 ("ivan", ["hose_grau", "pulli_gruen"], "find"),
 ("anna", ["kleid_rot", "schuhe_schwarz"], "wer"),
 ("olga", ["muetze_rot"], "wer"),
 ("katya", ["muetze_weiss"], "wer"),
 ("lena", ["mantel_blau", "schal_weiss"], "na"),
 ("vera", ["rock_schwarz", "pulli_gruen"], "na"),
 ("ivan", ["hose_grau", "pulli_gruen"], "na"),
 ("petr", ["krawatte_rot"], "mit_wer"),
 ("petr", ["anzug_grau", "krawatte_rot"], "mit_find"),
 ("katya", ["kleid_gelb", "muetze_weiss"], "na"),
 ("olga", ["mantel_blau", "muetze_rot"], "na"),
]

KTO = []
for _n, (_pid, _items, _form) in enumerate(KTO_AUFGABEN, 1):
    # Eindeutigkeit: genau eine Person trägt alles Genannte
    _treffer = [q for q, d in PERS.items() if set(_items) <= set(d["items"])]
    assert _treffer == [_pid], ("kto nicht eindeutig", _n, _treffer)
    _ru, _de, _ges, _danach = kto_text(_pid, _items, _form)
    _p = PERS[_pid]
    _de_danach = f"Ja, das bin ich! Ich trage {_und([ITEM[i][3] for i in _items], 'und')}."
    KTO.append({"id": f"kt{_n:02d}", "ru": _ru, "de": _de, "ziel": f"ziel-k-{_pid}",
                "hinweis": kto_hinweis(_items, _form), "falsch": kto_falsch(_pid, _items, _ges),
                "danach": {"ru": _danach, "de": _de_danach}})
assert len({a["id"] for a in KTO}) == len(KTO)

KTO_ZIELE = {f"ziel-k-{i}": {"ru": p["ru"], "de": p["rolle"]} for i, p in PERS.items()}

# ------------------------------------------------------------------ Einkleiden (naryad)
# deutsch ohne Farbe (Akkusativ) – wenn der russische Satz die Farbe nicht nennt
DE_KURZ = {"bluzka": "eine Bluse", "kurtka": "eine Jacke", "palto": "einen Mantel", "sharf": "einen Schal", "perchatki": "Handschuhe",
           "tufli": "Pumps", "sapogi": "Stiefel", "sumka": "eine Handtasche"}

def _teil(w, voll=False):
    """Ein Teil der Aufgabe. Wörter mit zwei Farben nennen die Farbe immer, die übrigen nur bei voll=True."""
    n = NAR[w]
    mit_farbe = n[0] in ("kleid", "rock", "hose", "pulli") or voll
    return dict(ids=[w], akk=n[2] if mit_farbe else n[6], nom=n[3] if mit_farbe else n[7], de=n[4] if mit_farbe else DE_KURZ[w])

def _alt(ids, akk, nom, de):
    return dict(ids=ids, akk=akk, nom=nom, de=de)

def naryad_aufgabe(nr, teile, vorspann=None):
    """vorspann = (ru, de) – Anlass oder Wetter vor der Aufforderung."""
    akk = _und([t["akk"] for t in teile]); nom = _und([t["nom"] for t in teile])
    de_akk = _und([t["de"] for t in teile], "und")
    # Eine Handtasche zieht man nicht an: „Да́йте ему́ су́мку“ (ему́ = der Puppe, манеке́н ist männlich)
    tasche = [t for t in teile if t["ids"] == ["sumka"]]
    kleid = [t for t in teile if t["ids"] != ["sumka"]]
    if tasche:
        a_akk = _und([t["akk"] for t in kleid]); a_de = _und([t["de"] for t in kleid], "und")
        ru = (vorspann[0] + " " if vorspann else "") + f"Наде́ньте на манеке́н {a_akk} и да́йте ему́ {tasche[0]['akk']}."
        de = (vorspann[1] + " " if vorspann else "") + f"Ziehen Sie der Schaufensterpuppe {a_de} an und geben Sie ihr {tasche[0]['de']}."
    else:
        ru = (vorspann[0] + " " if vorspann else "") + f"Наде́ньте на манеке́н {akk}."
        de = (vorspann[1] + " " if vorspann else "") + f"Ziehen Sie der Schaufensterpuppe {de_akk} an."
    soll = [t["ids"] for t in teile]
    alle = {w for g in soll for w in g}
    # Hinweis: deutscher Tipp mit Akkusativformen
    paare = [f"{t['nom']} → {t['akk']}" for t in teile if t["nom"] != t["akk"]]
    h = f"Gesucht: {de_akk}. "
    if any(len(t["ids"]) > 1 for t in teile):
        h += "Hier genügt irgendein passendes Teil – die Farbe ist frei. "
    h += ("Nach наде́ньте steht der Akkusativ. Hier ändern sich nur weibliche Wörter auf -а/-я: " + "; ".join(paare) + "."
          if paare else "Nach наде́ньте steht der Akkusativ. Hier sieht er wie der Nominativ aus (sächlich, männlich unbelebt, Mehrzahl).")
    if tasche:
        h += " Die Handtasche „zieht man nicht an“: да́йте ему́ су́мку = geben Sie ihm (der Puppe) die Tasche. Wem? im Dativ: ему́ = ihm (манеке́н ist männlich)."
    # Falsche Teile: jedes andere Wort der Abteilung bekommt eine Erklärung
    teil_von = {w: t for t in teile for w in t["ids"]}
    falsch = {}
    for w in KLEIDUNGS_IDS:
        if w in alle:
            continue
        n = NAR[w]
        partner = PARTNER.get(w)
        gross = n[5][0].upper() + n[5][1:]
        if partner in alle and len(teil_von[partner]["ids"]) == 1:
            falsch[w] = f"Falsche Farbe: {gross} ({n[3]}). Gesucht: {NAR[partner][4]} – {NAR[partner][2]}."
        else:
            falsch[w] = f"{gross} ({WORT[w][0]}) – davon war nicht die Rede. Gesucht: {de_akk} – {akk}."
    if tasche:
        danach = {"ru": f"Тепе́рь на манеке́не {_und([t['nom'] for t in kleid])}, а у манеке́на есть {tasche[0]['nom']}.",
                  "de": f"Jetzt trägt die Schaufensterpuppe {a_de}, und sie hat {tasche[0]['de']}."}
    else:
        danach = {"ru": f"Тепе́рь на манеке́не {nom}.", "de": f"Jetzt trägt die Schaufensterpuppe {de_akk}."}
    return {"id": f"n{nr:02d}", "ru": ru, "de": de, "soll": soll, "hinweis": h, "falsch": falsch, "danach": danach}

NARYAD_AUFGABEN = [
 [_teil("plate_sinee")],
 [_teil("yubka_chernaya")],
 [_teil("sviter_krasnyy")],
 [_teil("plate_krasnoe"), _teil("tufli", True)],
 [_teil("sviter_belyy"), _teil("yubka_chernaya")],
 [_teil("bluzka", True), _teil("bryuki_sinie")],
 [_teil("yubka_krasnaya"), _teil("bluzka", True)],
 ([_alt(["yubka_chernaya", "yubka_krasnaya"], "ю́бку", "ю́бка", "einen Rock"), _teil("bluzka")], ("Э́то для рабо́ты.", "Das ist für die Arbeit.")),
 ([_alt(["plate_krasnoe", "plate_sinee"], "пла́тье", "пла́тье", "ein Kleid"), _teil("tufli")], ("Э́то для теа́тра.", "Das ist für das Theater.")),
 ([_teil("kurtka"), _teil("perchatki")], ("На у́лице хо́лодно.", "Draußen ist es kalt.")),
 [_teil("bluzka", True), _teil("bryuki_chernye"), _teil("tufli", True)],
 [_teil("sviter_krasnyy"), _teil("bryuki_sinie"), _teil("sapogi", True)],
 ([_teil("palto"), _teil("sharf"), _teil("perchatki")], ("На у́лице хо́лодно.", "Draußen ist es kalt.")),
 ([_alt(["plate_krasnoe", "plate_sinee"], "пла́тье", "пла́тье", "ein Kleid"), _teil("sumka"), _teil("tufli")], ("На у́лице тепло́.", "Draußen ist es warm.")),
 [_teil("bluzka", True), _teil("yubka_chernaya"), _teil("tufli", True), _teil("sumka", True)],
 [_teil("kurtka", True), _teil("bryuki_sinie"), _teil("sapogi", True), _teil("perchatki")],
]
NARYAD_LISTE = []
for _n, _a in enumerate(NARYAD_AUFGABEN, 1):
    _teile, _vor = _a if isinstance(_a, tuple) else (_a, None)
    NARYAD_LISTE.append(naryad_aufgabe(_n, _teile, _vor))

naryad = {
  "titel": "Einkleiden",
  "text": "Du hörst, was die Schaufensterpuppe anziehen soll. Suche die Sachen im Laden und tippe sie an – sie erscheinen auf der Puppe. "
          "Wenn alles passt, tippe auf „Гото́во“. Nach наде́ньте steht der Akkusativ: weibliche Wörter ändern sich (ю́бка → ю́бку), die anderen bleiben gleich.",
  "runde": 6, "figur": "f",
  "puppe_ru": "На манеке́не", "puppe_de": "Auf der Schaufensterpuppe",
  "teile": {w: {"art": NAR[w][0], "farbe": FARBEN[NAR[w][1]], "akk": NAR[w][2], "akk_de": NAR[w][4]} for w in KLEIDUNGS_IDS},
  "aufgaben": NARYAD_LISTE,
}

# ------------------------------------------------------------------ Drumherum (alles im Raum hat einen Namen)
# (id, Russisch, Deutsch, Genus, Beispielsatz, Hinweis)
U = [
 ("pol", "пол", "der Boden, der Fußboden", "m", "Пол из све́тлого ка́мня.", "на полу́ – auf dem Boden (Sonderendung -у, Betonung auf der Endung)"),
 ("stena", "стена́", "die Wand", "f", "На стене́ виси́т плака́т.", "на стене́ – an der Wand. Mehrzahl: сте́ны"),
 ("potolok", "потоло́к", "die Decke (des Raums)", "m", "Потоло́к высо́кий.", "на потолке́ – an der Decke (das о fällt aus)"),
 ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа свети́т над ка́ссой.", None),
 ("vitrina", "витри́на", "das Schaufenster, die Auslage", "f", "В витри́не стои́т манеке́н.", "в витри́не – im Schaufenster (die Auslage hinter Glas)"),
 ("dver", "дверь", "die Tür", "f", "Дверь откры́та.", "weiblich, obwohl auf -ь: э́та дверь. Die Tür ist auf: дверь откры́та"),
 ("vyveska", "вы́веска", "das Ladenschild", "f", "Вы́веска ро́зовая.", "Das Schild über dem Eingang: над вхо́дом"),
 ("zanaveska", "занаве́ска", "der Vorhang", "f", "Занаве́ска в приме́рочной ро́зовая.", "Hier: der Vorhang der Umkleidekabine; в приме́рочной – in der Kabine"),
 ("stoyka", "сто́йка", "der Ständer", "f", "Блу́зки вися́т на кру́глой сто́йке.", "вися́т – sie hängen (Mehrzahl). сто́йка = Ständer, Stange; на кру́глой сто́йке – am Rundständer"),
 ("stol", "стол", "der Tisch", "m", "Су́мки стоя́т на столе́.", "на столе́ – auf dem Tisch (Präpositiv, die Betonung wandert auf die Endung)"),
 ("kreslo", "кре́сло", "der Sessel", "n", "В кре́сле удо́бно сиде́ть.", "в кре́сле – im Sessel; удо́бно = bequem"),
 ("kovyor", "ковёр", "der Teppich", "m", "Ковёр мя́гкий.", "Genitiv: ковра́ – das ё fällt weg, die Betonung wandert"),
 ("tsennik", "це́нник", "das Preisschild", "m", "Це́нник виси́т на ку́ртке.", "це́на = der Preis; на ку́ртке – an der Jacke"),
 ("tsvetok", "цвето́к", "die Blume", "m", "Цвето́к стои́т в горшке́.", "в горшке́ – im Topf. Mehrzahl: цветы́"),
 ("kolonna", "коло́нна", "die Säule", "f", "Коло́нна высо́кая.", "у коло́нны – an der Säule"),
 ("galereya", "галере́я", "die Galerie", "f", "На второ́м этаже́ — галере́я.", "на второ́м этаже́ – im ersten Stock (wörtlich: auf der zweiten Etage)"),
 ("ekran", "экра́н", "der Bildschirm", "m", "На экра́не — ре́клама.", "на экра́не – auf dem Bildschirm; ре́клама = die Werbung"),
 ("paket_m", "паке́т", "die Tüte", "m", "Паке́т бума́жный.", "паке́т ist männlich: бума́жный паке́т – eine Papiertüte"),
 ("konsultant", "консульта́нт", "der Verkaufsberater", "m", "Консульта́нт стои́т у вхо́да.", "Weiblich: консульта́нтка. у вхо́да – am Eingang"),
 ("plakat", "плака́т", "das Plakat", "m", "На плака́те — мо́дная оде́жда.", "мо́дный = modisch; оде́жда = die Kleidung"),
 ("podium", "по́диум", "das Podest, das Podium", "m", "Манеке́н стои́т на по́диуме.", "на по́диуме – auf dem Podest"),
 ("korobka", "коро́бка", "die Schachtel", "f", "В коро́бке лежа́т ту́фли.", "в коро́бке – in der Schachtel"),
 ("chasy", "часы́", "die Uhr", "pl", "Часы́ вися́т на стене́.", "Russisch nur Mehrzahl: часы́ вися́т – die Uhr hängt (wörtlich: „die Stunden“)"),
 ("steklo_kryshi", "стекля́нная кры́ша", "das Glasdach", "f", "Над за́лом — стекля́нная кры́ша.", "над + Instrumental: над за́лом – über dem Raum. кры́ша = das Dach, стекло́ = das Glas"),
 ("kryuchok", "крючо́к", "der Haken", "m", "Ве́шалка виси́т на крючке́.", "на крючке́ – am Haken (das о fällt aus: крючо́к → крючка́)"),
 ("pokupatelnitsa", "покупа́тельница", "die Kundin", "f", "Покупа́тельница выбира́ет пла́тье.", "Männlich: покупа́тель. выбира́ть = aussuchen"),
 ("pokupatel", "покупа́тель", "der Kunde", "m", "Покупа́тель ждёт у вхо́да.", "Weiblich: покупа́тельница. ждать = warten"),
 ("devochka", "де́вочка", "das Mädchen", "f", "Де́вочка стои́т у по́диума.", "weiblich, obwohl „das Mädchen“ im Deutschen sächlich ist. Der Junge: ма́льчик"),
 ("shlyapa", "шля́па", "der Hut", "f", "Шля́па о́чень краси́вая.", "шля́па = Hut mit Krempe, ша́пка = Mütze. Beides ist im Russischen weiblich"),
 ("zhurnal", "журна́л", "die Zeitschrift", "m", "Журна́л лежи́т на столе́.", "журна́л ist männlich; ein Modejournal: журна́л мод"),
 ("zhyoltoe_plate", "жёлтое пла́тье", "das gelbe Kleid", "n", "Жёлтое пла́тье — на манеке́не.", "Das Kleid der Schaufensterpuppe. Die Endung folgt dem Nomen: жёлт-ое пла́тье (sächlich)"),
]
assert len({u[0] for u in U}) == len(U)

# ------------------------------------------------------------------ Auskunft: wo ist was? (Raumplan: siehe Vertrag; Blick beim Eintreten nach Norden)
PLATZ = {
 "plate_krasnoe": ("В глубине́ за́ла, на сто́йке с пла́тьями, сле́ва от си́него.", "Hinten im Raum, an der Stange mit den Kleidern, links vom blauen."),
 "plate_sinee": ("В глубине́ за́ла, на сто́йке с пла́тьями, спра́ва от кра́сного.", "Hinten im Raum, an der Stange mit den Kleidern, rechts vom roten."),
 "yubka_chernaya": ("В глубине́ за́ла, на сто́йке с ю́бками, сле́ва от кра́сной.", "Hinten im Raum, an der Stange mit den Röcken, links vom roten."),
 "yubka_krasnaya": ("В глубине́ за́ла, на сто́йке с ю́бками, спра́ва от чёрной.", "Hinten im Raum, an der Stange mit den Röcken, rechts vom schwarzen."),
 "bryuki_sinie": ("В глубине́ за́ла, на сто́йке с брю́ками, сле́ва от чёрных.", "Hinten im Raum, an der Stange mit den Hosen, links von den schwarzen."),
 "bryuki_chernye": ("В глубине́ за́ла, на сто́йке с брю́ками, спра́ва от си́них.", "Hinten im Raum, an der Stange mit den Hosen, rechts von den blauen."),
 "sviter_belyy": ("На по́лке у ле́вой стены́, ря́дом с кра́сным сви́тером.", "Im Regal an der linken Wand, neben dem roten Pullover."),
 "sviter_krasnyy": ("На по́лке у ле́вой стены́, ря́дом с бе́лым сви́тером.", "Im Regal an der linken Wand, neben dem weißen Pullover."),
 "bluzka": ("На кру́глой сто́йке, в це́нтре за́ла сле́ва.", "Am Rundständer, in der Mitte des Raums links."),
 "kurtka": ("У пра́вой стены́, ря́дом с пальто́.", "An der rechten Wand, neben dem Mantel."),
 "palto": ("У пра́вой стены́, ря́дом с ку́ртками.", "An der rechten Wand, neben den Jacken."),
 "sharf": ("На по́лке у ле́вой стены́, ря́дом с перча́тками.", "Im Regal an der linken Wand, neben den Handschuhen."),
 "perchatki": ("На по́лке у ле́вой стены́, ря́дом с ша́рфом.", "Im Regal an der linken Wand, neben dem Schal."),
 "tufli": ("На по́диуме спра́ва, ря́дом с сапога́ми.", "Auf dem Podest rechts, neben den Stiefeln."),
 "sapogi": ("На по́диуме спра́ва, ря́дом с ту́флями.", "Auf dem Podest rechts, neben den Pumps."),
 "sumka": ("На кру́глом столе́ спра́ва, ря́дом с по́диумом.", "Auf dem runden Tisch rechts, neben dem Podest."),
 "razmer": ("На стене́, над пла́тьями.", "An der Wand, über den Kleidern."),
 "primerochnaya": ("В глубине́ за́ла, у ле́вой стены́.", "Hinten im Raum, an der linken Wand."),
 "zerkalo": ("В глубине́ сле́ва, ря́дом с приме́рочными.", "Hinten links, neben den Umkleidekabinen."),
 "veshalka": ("На крючке́ у приме́рочных.", "Am Haken bei den Umkleidekabinen."),
 "maneken": ("В це́нтре за́ла, на по́диуме.", "In der Mitte des Raums, auf dem Podest."),
 "polka": ("У ле́вой стены́, бли́зко ко вхо́ду.", "An der linken Wand, nahe am Eingang."),
 "kassa": ("У вы́хода, спра́ва.", "Am Ausgang, rechts."),
}
assert set(PLATZ) == {w[0] for w in W} - {"prodavshchitsa", "kassir"}, "Auskunft: je Wort ein Platz (außer den Mitarbeitern)"
auskunft = {
  "titel": "Mitarbeiter fragen",
  "gruss": {"ru": "Здра́вствуйте! Чем могу́ помо́чь?", "de": "Guten Tag! Wie kann ich helfen?"},
  "frage": {"ru": "Извини́те, где {wort}?", "de": "Entschuldigung, wo {ist} {wort}?"},
  "dank": {"ru": "Спаси́бо!", "de": "Danke!"},
  "bitte": {"ru": "Пожа́луйста!", "de": "Bitte!"},
  "nochmal": {"ru": "Ещё раз", "de": "Antwort noch einmal hören"},
  "weiter": {"ru": "Друго́й вопро́с", "de": "Nach etwas anderem fragen"},
  "richtung": {
    "nah": {"ru": "Вот здесь, ря́дом.", "de": "Gleich hier, nebenan."},
    "vorn": {"ru": "Вон там, пря́мо.", "de": "Dort drüben, geradeaus."},
    "links": {"ru": "Вон там, сле́ва от вас.", "de": "Dort drüben, links von Ihnen."},
    "rechts": {"ru": "Вон там, спра́ва от вас.", "de": "Dort drüben, rechts von Ihnen."},
    "hinten": {"ru": "Там, позади́ вас.", "de": "Dort, hinter Ihnen."},
  },
  "orte": {i: {"ru": ru, "de": de} for i, (ru, de) in PLATZ.items()},
}

# ------------------------------------------------------------------ Szenen: Raum-Aktionen (Anprobe) und Umtausch
_th = szenen["theke"]["knoten"]
_th["kabine"]["raum"] = "vorhang_zu"                      # sie geht in die Kabine, der Vorhang schließt sich
_th["spiegel"]["raum"] = ["vorhang_auf", "spiegel"]       # sie tritt heraus und steht (noch unpassend) im Spiegel
_th["idet"]["raum"] = "spiegel_passt"                     # in der anderen Größe passt es
_th["kasse"]["raum"] = "spiegel_weg"                      # der Spiegel ist wieder leer
szenen["vozvrat"] = {
  "titel": "Umtausch", "zettel_titel": "Dein Zettel",
  "geschafft": "Erledigt – alles geklärt!",
  "start": "hallo",
  "knoten": {
   "hallo": {"sprecher": "kassir", "text": "Здра́вствуйте! Чем могу́ помо́чь?", "de": "Guten Tag! Wie kann ich Ihnen helfen?",
     "feld": "wunsch", "weiter": "tresen"},
   "tresen": {"sprecher": "erzaehler", "text": "Вы кладёте {voz_akk} на прила́вок.", "de": "Sie legen {voz_akk_de} auf den Ladentisch.",
     "raum": "tresen", "pause": 500, "weiter": "chek"},
   "chek": {"sprecher": "kassir", "text": "Чек у вас с собо́й?", "de": "Haben Sie den Kassenbon dabei?", "feld": "chek", "weiter": "grund"},
   "grund": {"sprecher": "kassir", "text": "{chek_ru}", "de": "{chek_de}", "feld": "problem", "weiter": "angebot"},
   "angebot": {"sprecher": "kassir", "text": "{angebot_ru}", "de": "{angebot_de}", "feld": "entscheidung", "weiter": "ergebnis"},
   "ergebnis": {"sprecher": "kassir", "text": "{ergebnis_ru}", "de": "{ergebnis_de}", "raum": "tresen_weg",
     "optionen": [
       {"text": "Спаси́бо большо́е!", "de": "Vielen Dank!", "weiter": "abschied"},
       {"text": "Пожа́луйста!", "de": "Bitte!", "hinweis": "Пожа́луйста antwortet man auf спаси́бо. Hier bedankst du dich: Спаси́бо!"}]},
   "abschied": {"sprecher": "kassir", "text": "Всего́ до́брого! Приходи́те ещё!", "de": "Alles Gute! Kommen Sie wieder!",
     "optionen": [
       {"text": "До свида́ния!", "de": "Auf Wiedersehen!", "ende": True},
       {"text": "До́брое у́тро!", "de": "Guten Morgen!", "hinweis": "Zum Abschied sagt man „До свида́ния“."}]},
  }}

inhalt = {
  "entdecken_hinweis": "Was gibt es in der Damenabteilung? Tippe auf die Kleider, den Spiegel, die Verkäuferin …",
  "woerter": [dict(id=i, ru=ru, de=de, genus=g, hotspot="hs-" + i.replace("_", "-"), satz=satz, hinweis=h,
                   **({"de_zahl": "sg"} if i.startswith("bryuki") else {}))
              for i, ru, de, g, satz, h in W],
  "einkaufen_text": {
    "titel": "Aussuchen",
    "anleitung": "Hör dir deinen Zettel an und tippe die Sachen im Bild an. Achte auf die Farbe!",
    "zettel": "Мой спи́сок", "korb": "Мой вы́бор",
    "leer": "Noch nichts ausgesucht. Tippe im Bild auf die Sachen.",
    "fertig": "Alles ausgesucht!", "weiter": "Weiter zur Anprobe", "lob": "Молоде́ц! Всё есть.",
    "tipp": "Tipp: Die Farbe passt sich an – кра́сный шарф, кра́сная ю́бка, кра́сное пла́тье, кра́сные брю́ки.",
  },
  "reise": {
    "neu_knopf": "Neuer Zettel →",
    "start_stufe": "einkaufen",
    "figuren": {
      "prodavshchitsa": {"name": "Продавщи́ца", "stimme": "weiblich", "blase": {"x": 0.79, "y": 0.4, "seite": "links"}},
      "kassir": {"name": "Касси́р", "stimme": "weiblich", "blase": {"x": 0.93, "y": 0.52, "seite": "links"}},
      "erzaehler": {"name": "", "stimme": "erzaehler", "blase": {"x": 0.08, "y": 0.3}},
    },
    "reisende": R,
    "szenen": szenen,
  },
}
inhalt["umgebung"] = [dict(id=i, ru=ru, de=de, genus=g, satz=satz, **({"hinweis": h} if h else {})) for i, ru, de, g, satz, h in U]
inhalt["auskunft"] = auskunft
inhalt["naryad"] = naryad
inhalt["auftrag"] = {
  "ziele": KTO_ZIELE,
  "kto": {"titel": "Wer ist das?",
          "text": "Hör zu, wen du suchen sollst, und tippe im Laden auf die richtige Person. Achte auf Kleidung und Farben: "
                  "в + Präpositiv sagt, in welcher Kleidung jemand steckt (в кра́сном пла́тье = im roten Kleid).",
          "runde": 8, "ziel_muster": "^ziel-k-", "aufgaben": KTO},
}

# ------------------------------------------------------------------ Ersatzbild: sieben Personen für „Wer ist das?“ (kto)
# Die Personen werden hier gezeichnet und zwischen die Marken in innen.svg gesetzt (nur in der Stufe kto sichtbar: Klasse nur-ziel).
HAUT = "#f2c7a6"
FC = FARBEN

def _sp(x):
    """Links gezeichnetes Teil auch gespiegelt rechts."""
    return f'{x}<g transform="scale(-1 1)">{x}</g>'

def _beine(farbe, oben, w=11, gap=2.5):
    return (f'<rect x="{-gap - w}" y="{oben}" width="{w}" height="{-8 - oben}" fill="{farbe}"/>'
            f'<rect x="{gap}" y="{oben}" width="{w}" height="{-8 - oben}" fill="{farbe}"/>')

def _schuhe(farbe, pump=False, gap=2.5, w=11):
    s = f'<ellipse cx="{-gap - w / 2}" cy="-4" rx="{w / 2 + 3}" ry="5" fill="{farbe}"/><ellipse cx="{gap + w / 2}" cy="-4" rx="{w / 2 + 3}" ry="5" fill="{farbe}"/>'
    if pump:
        s += f'<path d="M{-gap - w - 2} -7 h4 l-1 7 h-3 z M{gap + w - 2} -7 h4 l-1 7 h-3 z" fill="{farbe}"/>'
    return s

def _arm(farbe, x0, y0, x1, y1, w=10, hand=HAUT, kurz=None):
    """Linker Arm als dicke Linie mit Hand (gespiegelt rechts)."""
    s = (f'<path d="M{x0} {y0} Q{(x0 + x1) / 2 - 7} {(y0 + y1) / 2} {x1} {y1}" stroke="{farbe}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
         f'<circle cx="{x1}" cy="{y1 + 3}" r="{w / 2 + 0.5}" fill="{hand}"/>')
    return _sp(s)

def _gesicht(haut=HAUT, r=17, y=-228, brauen="#5a3825", extra=""):
    s = (f'<rect x="-5" y="{y + 12}" width="10" height="18" fill="{haut}"/><rect x="-5" y="{y + 12}" width="10" height="5" fill="#000" opacity="0.07"/>'
         f'<circle cx="{-r}" cy="{y + 2}" r="3.5" fill="{haut}"/><circle cx="{r}" cy="{y + 2}" r="3.5" fill="{haut}"/>'
         f'<circle cx="0" cy="{y}" r="{r}" fill="{haut}"/>')
    s += (f'<circle cx="-6" cy="{y + 1}" r="1.9" fill="#2a2a2a"/><circle cx="6" cy="{y + 1}" r="1.9" fill="#2a2a2a"/>'
          f'<path d="M-9 {y - 4} Q-6 {y - 6} -3 {y - 4} M3 {y - 4} Q6 {y - 6} 9 {y - 4}" stroke="{brauen}" stroke-width="1.4" fill="none" stroke-linecap="round"/>'
          f'<path d="M0 {y + 3} L-1.8 {y + 8} H1" stroke="#c98f6e" stroke-width="1.3" fill="none"/>'
          f'<path d="M-5 {y + 11} Q0 {y + 15} 5 {y + 11}" stroke="#a0523a" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
          f'<circle cx="-10" cy="{y + 8}" r="3" fill="#e58f84" opacity="0.35"/><circle cx="10" cy="{y + 8}" r="3" fill="#e58f84" opacity="0.35"/>')
    return s + extra

SCHATTEN = '<ellipse cx="0" cy="2" rx="36" ry="6" fill="#000" opacity="0.10"/>'

def _anna():
    haar = "#6b4528"
    kl = FC["rot"]
    return (SCHATTEN + _beine(HAUT, -84) + _schuhe("#1f1f24", pump=True)
        + f'<path d="M-20 -230 Q-26 -198 -19 -184 L19 -184 Q26 -198 20 -230 Z" fill="{haar}"/>'
        + f'<path d="M-22 -205 Q0 -197 22 -205 L25 -178 L17 -150 L39 -80 L-39 -80 L-17 -150 L-25 -178 Z" fill="{kl}"/>'
        + f'<rect x="-18" y="-154" width="36" height="6" fill="#9c2620"/>'
        + '<path d="M-8 -146 L-15 -84 M0 -146 V-84 M8 -146 L15 -84" stroke="#a82822" stroke-width="2" opacity="0.7"/>'
        + _arm(HAUT, -25, -199, -33, -128, 9)
        + _sp(f'<path d="M-27 -208 L-35 -184 L-23 -179 L-21 -203 Z" fill="{kl}"/>')
        + _gesicht(HAUT)
        + f'<path d="M-18 -232 Q-17 -251 0 -251 Q17 -251 18 -232 Q10 -242 -2 -240 Q-12 -238 -18 -232 Z" fill="{haar}"/>')

def _mantel(farbe, hell):
    return (f'<path d="M-24 -206 Q0 -198 24 -206 L29 -170 L38 -64 L-38 -64 L-29 -170 Z" fill="{farbe}"/>'
            f'<path d="M0 -196 V-64" stroke="#000" stroke-width="1.5" opacity="0.28"/>'
            + _sp(f'<path d="M-12 -206 L0 -176 L-5 -206 Z" fill="{hell}"/>')
            + '<g fill="#1e2a40"><circle cx="-5" cy="-158" r="2.3"/><circle cx="-5" cy="-130" r="2.3"/><circle cx="-5" cy="-102" r="2.3"/></g>'
            + _arm(farbe, -26, -200, -38, -116, 13)
            + _sp(f'<rect x="-45" y="-124" width="14" height="6" rx="2" fill="#000" opacity="0.18"/>'))

def _olga():
    return (SCHATTEN + _beine("#3a3a44", -72) + _schuhe("#1f1f24")
        + '<path d="M-19 -232 Q-24 -212 -18 -203 L18 -203 Q24 -212 19 -232 Z" fill="#e3c36a"/>'
        + _mantel(FC["blau"], "#4a82cc") + _gesicht(HAUT, brauen="#a98a3e")
        + f'<path d="M-18 -232 Q-19 -258 0 -258 Q19 -258 18 -232 Z" fill="{FC["rot"]}"/>'
        + f'<rect x="-20" y="-238" width="40" height="9" rx="3" fill="#a82822"/>'
        + '<path d="M-12 -238 V-229 M-4 -238 V-229 M4 -238 V-229 M12 -238 V-229" stroke="#c8302a" stroke-width="1.5"/>'
        + f'<circle cx="0" cy="-261" r="5.5" fill="#d84a42"/>')

def _lena():
    haar = "#b4472a"
    return (SCHATTEN + _beine("#3a3a44", -72) + _schuhe("#1f1f24")
        + f'<path d="M-21 -231 Q-25 -208 -17 -198 L17 -198 Q25 -208 21 -231 Q0 -254 -21 -231 Z" fill="{haar}"/>'
        + _mantel(FC["blau"], "#4a82cc")
        + f'<path d="M-6 -203 L-9 -170 L2 -168 L4 -203 Z" fill="{FC["weiss"]}" stroke="#d8d2c4" stroke-width="1"/>'
        + f'<ellipse cx="0" cy="-205" rx="16" ry="7" fill="{FC["weiss"]}" stroke="#d8d2c4" stroke-width="1"/>'
        + '<path d="M-10 -205 Q0 -199 10 -205" stroke="#d8d2c4" stroke-width="1.5" fill="none"/>'
        + _gesicht(HAUT, brauen="#8a3a22")
        + f'<path d="M-18 -233 Q-16 -250 0 -250 Q16 -250 18 -233 Q8 -243 -3 -241 Q-12 -239 -18 -233 Z" fill="{haar}"/>')

def _vera():
    haar = "#c5c8cc"
    sk, pu = FC["schwarz"], FC["gruen"]
    return (SCHATTEN + _beine("#d9b99a", -80) + _schuhe("#3a2e2a")
        + f'<circle cx="0" cy="-253" r="8" fill="{haar}"/>'
        + f'<path d="M-20 -152 L20 -152 L31 -84 L-31 -84 Z" fill="{sk}"/>'
        + '<path d="M-8 -148 L-12 -88 M0 -148 V-88 M8 -148 L12 -88" stroke="#3d3f46" stroke-width="2"/>'
        + f'<path d="M-24 -206 Q0 -198 24 -206 L27 -146 L-27 -146 Z" fill="{pu}"/>'
        + '<rect x="-27" y="-154" width="54" height="9" rx="2" fill="#2f6040"/>'
        + '<path d="M-9 -206 Q0 -196 9 -206" stroke="#2f6040" stroke-width="3" fill="none"/>'
        + _arm(pu, -25, -200, -33, -126, 11)
        + _gesicht(HAUT, brauen="#8a8d92")
        + f'<path d="M-17 -230 Q-17 -247 0 -247 Q17 -247 17 -230 Q10 -239 0 -239 Q-10 -239 -17 -230 Z" fill="{haar}"/>'
        + '<g stroke="#4a4a52" stroke-width="1.4" fill="none"><circle cx="-6" cy="-227" r="4.6"/><circle cx="6" cy="-227" r="4.6"/><path d="M-1.4 -228 H1.4"/></g>')

def _katya():
    haar = "#5a3825"
    kl = FC["gelb"]
    return (SCHATTEN + _beine(HAUT, -92, w=10) + '<rect x="-12.5" y="-34" width="10" height="26" fill="#f4f1ea"/><rect x="2.5" y="-34" width="10" height="26" fill="#f4f1ea"/>'
        + _schuhe("#7a4a2b", w=10)
        + _sp(f'<path d="M-20 -228 Q-31 -214 -28 -196" stroke="{haar}" stroke-width="8" stroke-linecap="round" fill="none"/>')
        + f'<path d="M-20 -204 Q0 -196 20 -204 L23 -172 L15 -146 L33 -92 L-33 -92 L-15 -146 L-23 -172 Z" fill="{kl}"/>'
        + '<rect x="-16" y="-150" width="32" height="5" fill="#c99a18"/>'
        + '<path d="M-8 -142 L-13 -96 M0 -142 V-96 M8 -142 L13 -96" stroke="#c99a18" stroke-width="2" opacity="0.7"/>'
        + _arm(HAUT, -22, -198, -29, -138, 8)
        + _sp(f'<path d="M-24 -207 L-31 -184 L-20 -180 L-18 -202 Z" fill="{kl}"/>')
        + _gesicht(HAUT, r=20, y=-226, brauen="#5a3825")
        + f'<path d="M-21 -230 Q-22 -258 0 -258 Q22 -258 21 -230 Z" fill="{FC["weiss"]}" stroke="#d8d2c4" stroke-width="1.2"/>'
        + '<rect x="-22" y="-238" width="44" height="9" rx="3" fill="#e6e0d2"/>'
        + f'<circle cx="0" cy="-261" r="6" fill="{FC["weiss"]}" stroke="#d8d2c4" stroke-width="1.2"/>')

def _ivan():
    haar = "#2a2420"
    pu, ho = FC["gruen"], FC["grau"]
    return (SCHATTEN + f'<rect x="-18" y="-128" width="16" height="120" fill="{ho}"/><rect x="2" y="-128" width="16" height="120" fill="{ho}"/>'
        + '<path d="M-10 -120 V-12 M10 -120 V-12" stroke="#585e66" stroke-width="1.5"/>'
        + '<rect x="-19" y="-132" width="38" height="7" fill="#4c525a"/>'
        + _schuhe("#1f1f24", w=14, gap=2)
        + f'<path d="M-30 -208 Q0 -200 30 -208 L33 -126 L-33 -126 Z" fill="{pu}"/>'
        + '<rect x="-33" y="-134" width="66" height="9" rx="2" fill="#2f6040"/>'
        + '<path d="M-14 -207 Q0 -194 14 -207" stroke="#2f6040" stroke-width="4" fill="none"/>'
        + _arm(pu, -31, -200, -40, -118, 15)
        + _gesicht(HAUT, brauen="#2a2420")
        + f'<path d="M-17 -231 Q-18 -250 0 -250 Q18 -250 17 -231 Q10 -239 0 -239 Q-10 -239 -17 -231 Z" fill="{haar}"/>')

def _petr():
    an = FC["grau"]
    return (SCHATTEN + f'<rect x="-18" y="-122" width="16" height="114" fill="{an}"/><rect x="2" y="-122" width="16" height="114" fill="{an}"/>'
        + '<path d="M-10 -112 V-12 M10 -112 V-12" stroke="#585e66" stroke-width="1.5"/>'
        + _schuhe("#1f1f24", w=14, gap=2)
        + f'<path d="M-30 -208 Q0 -200 30 -208 L34 -106 L-34 -106 Z" fill="{an}"/>'
        + f'<path d="M-10 -207 L0 -168 L10 -207 Z" fill="{FC["weiss"]}"/>'
        + _sp('<path d="M-10 -207 L-1 -166 L-14 -158 L-21 -192 Z" fill="#59606a"/>')
        + '<path d="M-3.5 -205 L3.5 -205 L2.5 -197 L-2.5 -197 Z" fill="#a82822"/>'
        + f'<path d="M-2.5 -197 L2.5 -197 L5.5 -150 L0 -141 L-5.5 -150 Z" fill="{FC["rot"]}"/>'
        + '<circle cx="0" cy="-124" r="2.2" fill="#3a3f46"/>'
        + _arm(an, -31, -200, -40, -112, 15)
        + _sp('<rect x="-45" y="-120" width="12" height="5" rx="1.5" fill="#f4f1ea"/>')
        + _gesicht(HAUT, brauen="#aeb1b6")
        + _sp('<path d="M-17 -233 Q-19 -224 -17 -214 L-13 -222 Z" fill="#c9ccd1"/>')
        + '<path d="M-10 -245 Q0 -250 10 -245" stroke="#c9ccd1" stroke-width="2" fill="none"/>'
        + '<path d="M-6 -217 Q0 -221 6 -217 Q0 -214 -6 -217 Z" fill="#b5b8bd"/>')

# Person → (Zeichnung, x, Fußlinie, Maßstab)  – nebeneinander, ohne sich zu verdecken
SVG_PERSONEN = [
 ("petr", _petr, 100, 640, 0.98), ("katya", _katya, 270, 636, 0.70), ("anna", _anna, 450, 640, 0.98),
 ("ivan", _ivan, 700, 640, 0.98), ("vera", _vera, 830, 640, 0.96), ("olga", _olga, 1030, 640, 0.98), ("lena", _lena, 1150, 640, 0.98),
]
assert {p[0] for p in SVG_PERSONEN} == set(PERS)

def schreibe_svg():
    pfad = os.path.join(B, "grafik", "innen.svg")
    svg = open(pfad, encoding="utf-8").read().replace("\r\n", "\n")
    a, b = "<!-- PERSONEN-ANFANG (erzeugt von werkzeuge/zhenskaya_inhalt.py) -->", "<!-- PERSONEN-ENDE -->"
    if a in svg:
        svg = svg[:svg.index(a)] + svg[svg.index(b) + len(b) + 1:]
    teile = "".join(f'  <g id="ziel-k-{pid}" class="hotspot ziel nur-ziel" transform="translate({x} {fy}) scale({s})">'
                    f'<rect class="treffer" x="-44" y="-268" width="88" height="274" fill="transparent"/>{fn()}</g>\n'
                    for pid, fn, x, fy, s in SVG_PERSONEN)
    block = f"  {a}\n{teile}  {b}\n"
    svg = svg.replace("</svg>", block + "</svg>")
    open(pfad, "w", encoding="utf-8", newline="\n").write(svg)

schreibe_svg()

json.dump(modul, open(os.path.join(B, "modul.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
json.dump(inhalt, open(os.path.join(B, "inhalt.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(R), "Kundinnen,", len(W), "Wörter,", len(U), "Drumherum,", len(KTO), "kto-Aufgaben,", len(NARYAD_LISTE), "naryad-Aufgaben; Summen:", [r["preis"] for r in R])
