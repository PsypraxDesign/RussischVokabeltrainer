"""Stufe „Wie schmeckt das?“ (vkus) – Beschreibungswörter in Weras Küche.

BLOCK = {titel, text, formen: [ … ]}; jede Form hat id, art ('probe' | 'wahl' | 'paare' | 'bauen'), titel_ru, titel_de, text, symbol (Speise-id) und die Daten ihrer Art.
Baustein: static/bausteine/vkus.js (die Art 'wahl' nutzt die gemeinsame Rundenmaschine Gorod.wahlrunde, ebenso zdorovye.js).

Aufgabe der Art 'wahl':
  id, bild [Speise-ids], kontext [{ru, de}], frage {ru, de}, optionen [{ru, de, ok?, hinweis?, bild?}],
  danach {ru, de} (Satz nach der richtigen Antwort), tipp, zeig? (Wort-id: Vera hält es hoch), laune? ('froh'|'denkt'|'ok'|'nein')
Genau eine Option ist ok, jede falsche hat einen hinweis.

Die Formen der Adjektive stehen in ADJ (m, f, n, Mehrzahl) – werkzeuge/kukhnya/../../agent_i/adj_pruefen.py gleicht sie mit OpenRussian ab.
"""
import re

# ---------------------------------------------------------------------------------------------------------------
# Adjektive: (m, f, n, pl, deutsch)
ADJ = {
    "sladkiy": ("сла́дкий", "сла́дкая", "сла́дкое", "сла́дкие", "süß"),
    "kisliy": ("ки́слый", "ки́слая", "ки́слое", "ки́слые", "sauer"),
    "solyoniy": ("солёный", "солёная", "солёное", "солёные", "salzig"),
    "gorkiy": ("го́рький", "го́рькая", "го́рькое", "го́рькие", "bitter"),
    "ostriy": ("о́стрый", "о́страя", "о́строе", "о́стрые", "scharf"),
    "goryachiy": ("горя́чий", "горя́чая", "горя́чее", "горя́чие", "heiß"),
    "kholodniy": ("холо́дный", "холо́дная", "холо́дное", "холо́дные", "kalt"),
    "tyopliy": ("тёплый", "тёплая", "тёплое", "тёплые", "warm"),
    "vkusniy": ("вку́сный", "вку́сная", "вку́сное", "вку́сные", "lecker"),
    "polezniy": ("поле́зный", "поле́зная", "поле́зное", "поле́зные", "gesund, nützlich"),
    "zhirniy": ("жи́рный", "жи́рная", "жи́рное", "жи́рные", "fett"),
    "lyogkiy": ("лёгкий", "лёгкая", "лёгкое", "лёгкие", "leicht"),
    "svezhiy": ("све́жий", "све́жая", "све́жее", "све́жие", "frisch"),
    "sukhoy": ("сухо́й", "суха́я", "сухо́е", "сухи́е", "trocken"),
    "sochniy": ("со́чный", "со́чная", "со́чное", "со́чные", "saftig"),
    "myagkiy": ("мя́гкий", "мя́гкая", "мя́гкое", "мя́гкие", "weich"),
    "khrustyashchiy": ("хрустя́щий", "хрустя́щая", "хрустя́щее", "хрустя́щие", "knusprig, knackig"),
    "gustoy": ("густо́й", "густа́я", "густо́е", "густы́е", "dick"),
    "syroy": ("сыро́й", "сыра́я", "сыро́е", "сыры́е", "roh"),
    "varyoniy": ("варёный", "варёная", "варёное", "варёные", "gekocht"),
    "zhareniy": ("жа́реный", "жа́реная", "жа́реное", "жа́реные", "gebraten"),
    "pechyoniy": ("печёный", "печёная", "печёное", "печёные", "gebacken (im Ofen)"),
    "tushyoniy": ("тушёный", "тушёная", "тушёное", "тушёные", "geschmort"),
    "tonkiy": ("то́нкий", "то́нкая", "то́нкое", "то́нкие", "dünn"),
    "sytniy": ("сы́тный", "сы́тная", "сы́тное", "сы́тные", "sättigend"),
    "krasniy": ("кра́сный", "кра́сная", "кра́сное", "кра́сные", "rot"),
    "fruktoviy": ("фрукто́вый", "фрукто́вая", "фрукто́вое", "фрукто́вые", "Frucht-"),
}
# Nomen: (Nominativ, deutsch (ohne Artikel), Genus 'm'|'f'|'n'|'pl')
N = {
    "chay": ("чай", "Tee", "m"), "yagoda": ("я́года", "Beere", "f"), "yabloko": ("я́блоко", "Apfel", "n"), "yagody": ("я́годы", "Beeren", "pl"),
    "sup": ("суп", "Suppe", "m"), "kasha": ("ка́ша", "Brei", "f"), "moloko": ("молоко́", "Milch", "n"), "pirozhki": ("пирожки́", "Piroggen", "pl"),
    "sok": ("сок", "Saft", "m"), "ryba": ("ры́ба", "Fisch", "f"), "syr": ("сыр", "Käse", "m"), "limonad": ("лимона́д", "Limonade", "m"),
    "varenye": ("варе́нье", "Marmelade", "n"), "myaso": ("мя́со", "Fleisch", "n"), "smetana": ("смета́на", "Schmand", "f"), "salat": ("сала́т", "Salat", "m"),
    "borshch": ("борщ", "Borschtsch", "m"), "okroshka": ("окро́шка", "kalte Suppe (Okroschka)", "f"), "pelmeni": ("пельме́ни", "Pelmeni", "pl"),
    "kompot": ("компо́т", "Kompott", "m"), "voda": ("вода́", "Wasser", "f"), "bliny": ("блины́", "Bliny", "pl"),
    "ogurets": ("огуре́ц", "Gurke", "m"), "morkov": ("морко́вь", "Möhre", "f"), "kapusta": ("капу́ста", "Kohl", "f"), "syrniki": ("сы́рники", "Syrniki", "pl"),
    "kartofel": ("карто́фель", "Kartoffel", "m"), "yaytso": ("яйцо́", "Ei", "n"), "yaytsa": ("я́йца", "Eier", "pl"), "griby": ("грибы́", "Pilze", "pl"),
}
GEN_DE = {"m": "männlich", "f": "weiblich", "n": "sächlich", "pl": "Mehrzahl"}
IX = {"m": 0, "f": 1, "n": 2, "pl": 3}


def kein_akzent(t):
    return t.replace("\u0301", "")


def endung(form):                        # letzte zwei Buchstaben ohne Betonung: ый, ая, ое, ые …
    return kein_akzent(form)[-2:]


# ---------------------------------------------------------------------------------------------------------------
# Probierteller: Karten
def karte(id, bild, adj, de, satz, satz_de, gegen, gegen_de, zeig=None, laune="froh"):
    d = dict(id=id, bild=bild, ru=adj, de=de, satz=dict(ru=satz, de=satz_de), gegen=dict(ru=gegen, de=gegen_de), laune=laune)
    if zeig:
        d["zeig"] = zeig
    return d


KARTEN = [
    karte("sladkiy", "myod", "сла́дкий", "süß", "Мёд сла́дкий.", "Der Honig ist süß.", "го́рький", "bitter", zeig="myod"),
    karte("kisliy", "limon", "ки́слый", "sauer", "Лимо́н ки́слый.", "Die Zitrone ist sauer.", "сла́дкий", "süß", zeig="limon", laune="nein"),
    karte("solyoniy", "chipsy", "солёный", "salzig", "Чи́псы солёные.", "Die Chips sind salzig.", "пре́сный", "ungesalzen, fad"),
    karte("gorkiy", "kofe", "го́рький", "bitter", "Ко́фе без са́хара го́рький.", "Kaffee ohne Zucker ist bitter.", "сла́дкий", "süß", laune="denkt"),
    karte("ostriy", "chesnok", "о́стрый", "scharf", "Чесно́к о́стрый.", "Der Knoblauch ist scharf.", "не о́стрый", "nicht scharf, mild", zeig="chesnok", laune="nein"),
    karte("goryachiy", "chay", "горя́чий", "heiß", "Чай горя́чий.", "Der Tee ist heiß.", "холо́дный", "kalt"),
    karte("kholodniy", "morozhenoe", "холо́дный", "kalt", "Моро́женое холо́дное.", "Das Eis ist kalt.", "горя́чий", "heiß"),
    karte("tyopliy", "moloko", "тёплый", "warm", "Молоко́ тёплое.", "Die Milch ist warm.", "холо́дный", "kalt", zeig="moloko"),
    karte("vkusniy", "pirozhki", "вку́сный", "lecker", "Пирожки́ вку́сные.", "Die Piroggen sind lecker.", "невку́сный", "nicht lecker"),
    karte("polezniy", "kapusta", "поле́зный", "gesund, nützlich", "Капу́ста поле́зная.", "Kohl ist gesund.", "вре́дный", "schädlich, ungesund", zeig="kapusta"),
    karte("zhirniy", "smetana", "жи́рный", "fett", "Смета́на жи́рная.", "Der Schmand ist fett.", "нежи́рный", "fettarm, mager", zeig="smetana"),
    karte("lyogkiy", "salat", "лёгкий", "leicht", "Сала́т лёгкий.", "Der Salat ist leicht.", "тяжёлый", "schwer (im Magen)"),
    karte("svezhiy", "khleb", "све́жий", "frisch", "Хлеб све́жий.", "Das Brot ist frisch.", "чёрствый", "altbacken, hart", zeig="khleb"),
    karte("sukhoy", "myaso", "сухо́й", "trocken", "Мя́со сухо́е.", "Das Fleisch ist trocken.", "со́чный", "saftig", zeig="myaso", laune="nein"),
    karte("sochniy", "yabloko", "со́чный", "saftig", "Я́блоко со́чное.", "Der Apfel ist saftig.", "сухо́й", "trocken", zeig="yabloko"),
    karte("myagkiy", "syr", "мя́гкий", "weich", "Сыр мя́гкий.", "Der Käse ist weich.", "твёрдый", "hart, fest"),
    karte("khrustyashchiy", "ogurets", "хрустя́щий", "knusprig, knackig", "Огуре́ц хрустя́щий.", "Die Gurke ist knackig.", "мя́гкий", "weich", zeig="ogurets"),
    karte("gustoy", "borshch", "густо́й", "dick", "Борщ густо́й.", "Der Borschtsch ist dick.", "жи́дкий", "dünn"),
]


# ---------------------------------------------------------------------------------------------------------------
# Wahl-Aufgaben
def opt(ru, de, ok=False, hinweis=None, bild=None):
    d = dict(ru=ru, de=de)
    if ok:
        d["ok"] = True
    if hinweis:
        d["hinweis"] = hinweis
    if bild:
        d["bild"] = bild
    return d


def aufgabe(id, bild, frage_ru, frage_de, optionen, danach_ru, danach_de, tipp, zeig=None, laune=None, kontext=None):
    a = dict(id=id, bild=bild if isinstance(bild, list) else [bild], frage=dict(ru=frage_ru, de=frage_de), optionen=optionen,
             danach=dict(ru=danach_ru, de=danach_de), tipp=tipp)
    if kontext:
        a["kontext"] = [dict(ru=r, de=d) for r, d in kontext]
    if zeig:
        a["zeig"] = zeig
    if laune:
        a["laune"] = laune
    return a


# --- 1. „Какой …?“ : das passende Wort zum Geschmack
def frage_aufgaben():
    A = ADJ
    def f(id, bild, nom, g, frage_de, ok, falsch, danach_ru, danach_de, tipp, zeig=None):
        i = IX[g]
        optionen = [opt(A[ok][i], A[ok][4], ok=True)]
        for k, grund in falsch:
            optionen.append(opt(A[k][i], A[k][4], hinweis=grund))
        frage_ru = {"m": "Како́й", "f": "Кака́я", "n": "Како́е", "pl": "Каки́е"}[g] + " " + nom + "?"
        return aufgabe(id, bild, frage_ru, frage_de, optionen, danach_ru, danach_de, tipp, zeig=zeig)
    return [
        f("limon", "limon", "лимо́н", "m", "Wie ist die Zitrone?", "kisliy",
          [("sladkiy", "Eine Zitrone ist nicht süß, sondern sauer."), ("solyoniy", "Salzig ist eine Zitrone nicht – sie schmeckt sauer."), ("goryachiy", "Heiß ist hier nicht gemeint: Es geht um den Geschmack.")],
          "Лимо́н ки́слый.", "Die Zitrone ist sauer.", "Denk an den Geschmack, bei dem sich der Mund zusammenzieht.", zeig="limon"),
        f("myod", "myod", "мёд", "m", "Wie ist der Honig?", "sladkiy",
          [("kisliy", "Honig ist nicht sauer; er schmeckt süß."), ("solyoniy", "Honig ist nicht salzig."), ("ostriy", "Scharf ist Honig nicht – er ist süß.")],
          "Мёд сла́дкий.", "Der Honig ist süß.", "Honig kommt von den Bienen und ist sehr, sehr süß.", zeig="myod"),
        f("chesnok", "chesnok", "чесно́к", "m", "Wie ist der Knoblauch?", "ostriy",
          [("sladkiy", "Knoblauch ist nicht süß, sondern scharf."), ("kisliy", "Sauer ist Knoblauch nicht – er ist scharf."), ("solyoniy", "Salzig ist Knoblauch nicht.")],
          "Чесно́к о́стрый.", "Der Knoblauch ist scharf.", "Er brennt ein bisschen im Mund.", zeig="chesnok"),
        f("kofe", "kofe", "ко́фе без са́хара", "m", "Wie ist Kaffee ohne Zucker?", "gorkiy",
          [("sladkiy", "Ohne Zucker ist Kaffee nicht süß, sondern bitter."), ("kisliy", "Sauer schmeckt Kaffee nicht – ohne Zucker ist er bitter."), ("solyoniy", "Salzig ist Kaffee nicht.")],
          "Ко́фе без са́хара го́рький.", "Kaffee ohne Zucker ist bitter.", "Kein Zucker – dann schmeckt der Kaffee herb."),
        f("morozhenoe", "morozhenoe", "моро́женое", "n", "Wie ist das Eis?", "kholodniy",
          [("goryachiy", "Eis ist nie heiß; es ist kalt."), ("solyoniy", "Eis ist nicht salzig, sondern süß und kalt."), ("ostriy", "Scharf ist Eis nicht.")],
          "Моро́женое холо́дное.", "Das Eis ist kalt.", "Es kommt aus dem Gefrierfach."),
        f("okroshka", "okroshka", "окро́шка", "f", "Wie ist die Okroschka?", "kholodniy",
          [("goryachiy", "Okroschka ist eine kalte Suppe – nicht heiß."), ("tyopliy", "Okroschka isst man kalt, nicht warm."), ("sukhoy", "Eine Suppe ist nicht trocken, sondern flüssig.")],
          "Окро́шка холо́дная.", "Die Okroschka ist kalt.", "Man isst sie im Sommer, ganz kalt."),
        f("ogurtsy", "solyony_ogurets", "огурцы́ в ба́нке", "pl", "Wie sind die Gurken im Glas?", "solyoniy",
          [("sladkiy", "Eingelegte Gurken sind nicht süß, sondern salzig."), ("gorkiy", "Bitter sind sie nicht – sie sind eingelegt und salzig."), ("zhirniy", "Fett sind Gurken nicht.")],
          "Огурцы́ в ба́нке солёные.", "Die Gurken im Glas sind salzig.", "Sie liegen in Salzwasser."),
        f("voda", "voda", "вода́ из холоди́льника", "f", "Wie ist das Wasser aus dem Kühlschrank?", "kholodniy",
          [("goryachiy", "Aus dem Kühlschrank ist das Wasser nicht heiß, sondern kalt."), ("tyopliy", "Warm ist es nicht – es kommt aus dem Kühlschrank."), ("sladkiy", "Wasser ist nicht süß.")],
          "Вода́ из холоди́льника холо́дная.", "Das Wasser aus dem Kühlschrank ist kalt.", "Im Kühlschrank ist es kalt."),
    ]


# --- 2. Die richtige Endung (Nominativ: Genus und Zahl des Nomens)
ENDUNG_SPEC = [
    # (Adjektiv, Nomen, Bild, deutsch, Tipp)
    ("sladkiy", "chay", "chay", "ein süßer Tee", "чай endet auf einen Konsonanten: männlich."),
    ("sladkiy", "yagoda", "yagody", "eine süße Beere", "я́года endet auf -а: weiblich."),
    ("sladkiy", "yabloko", "yabloko", "ein süßer Apfel", "я́блоко endet auf -о: sächlich."),
    ("sladkiy", "yagody", "yagody", "süße Beeren", "я́годы sind mehrere: Mehrzahl."),
    ("goryachiy", "sup", "sup", "eine heiße Suppe", "суп endet auf einen Konsonanten: männlich."),
    ("goryachiy", "kasha", "kasha", "ein heißer Brei", "ка́ша endet auf -а: weiblich."),
    ("tyopliy", "moloko", "moloko", "warme Milch", "молоко́ endet auf -о: sächlich."),
    ("svezhiy", "ryba", "ryba", "frischer Fisch", "ры́ба endet auf -а: weiblich."),
    ("svezhiy", "myaso", "myaso", "frisches Fleisch", "мя́со endet auf -о: sächlich. Nach ж steht -ее statt -ое."),
    ("gustoy", "smetana", "smetana", "dicker Schmand", "смета́на ist weiblich – und die Endung trägt die Betonung: густа́я."),
    ("gustoy", "sup", "sup", "eine dicke Suppe", "суп ist männlich – die Endung trägt die Betonung: густо́й."),
    ("vkusniy", "pirozhki", "pirozhki", "leckere Piroggen", "пирожки́ sind mehrere: Mehrzahl."),
    ("myagkiy", "syr", "syr", "weicher Käse", "сыр endet auf einen Konsonanten: männlich."),
]
GRUND = {"m": "männlich (endet auf einen Konsonanten oder -й)", "f": "weiblich (-а/-я)", "n": "sächlich (-о/-е)", "pl": "eine Mehrzahl"}
GRUND_DAT = {"m": "einem männlichen Nomen", "f": "einem weiblichen Nomen (-а/-я)", "n": "einem sächlichen Nomen (-о/-е)", "pl": "einer Mehrzahl"}


def endung_aufgaben():
    A = ADJ
    out = []
    for k, (adj, noun, bild, vorgabe, tipp) in enumerate(ENDUNG_SPEC):
        nom, nde, g = N[noun]
        formen = A[adj]
        i = IX[g]
        optionen = []
        for gg in ("m", "f", "n", "pl"):
            j = IX[gg]
            text = f"{formen[j]} {nom}"
            if gg == g:
                optionen.append(opt(text, vorgabe, ok=True))
            else:
                optionen.append(opt(text, vorgabe, hinweis=f"Nominativ, denn wer/was ist das? {nom} ist {GRUND[g]}: Das Adjektiv endet auf -{endung(formen[i])}. Die Endung -{endung(formen[j])} passt zu {GRUND_DAT[gg]}."))
        a = aufgabe(f"e{k}", bild, "Что э́то?", "Was ist das?", optionen, f"Э́то {formen[i]} {nom}.", f"{'Das sind' if g == 'pl' else 'Das ist'} {vorgabe}.", tipp)
        a["vorgabe"] = "Sag: " + vorgabe
        out.append(a)
    return out


# --- 3. вкусный ↔ вкусно
def kurz_aufgaben():
    V = ADJ["vkusniy"]
    def k(id, bild, satz_ru, satz_de, ok, falsch, danach_ru, danach_de, tipp):
        D = {"m": "lecker (Adjektiv, männlich)", "f": "lecker (Adjektiv, weiblich)", "n": "lecker (Adjektiv, sächlich)", "pl": "lecker (Adjektiv, Mehrzahl)", "adv": "lecker (Adverb: „wie?“)"}
        form = {"m": V[0], "f": V[1], "pl": V[3], "adv": "вку́сно"}
        optionen = [opt(form[ok], D[ok], ok=True)]
        for g, grund in falsch:
            optionen.append(opt(form[g], D[g], hinweis=grund))
        return aufgabe(id, bild, satz_ru, satz_de, optionen, danach_ru, danach_de, tipp)
    ADV = "Das Wort beschreibt hier kein Nomen, sondern das Tun („wie?“) – dafür braucht man die Form auf -о."
    return [
        k("borshch", "borshch", "Э́то … борщ.", "Das ist ein leckerer Borschtsch.", "m",
          [("adv", "Nach э́то folgt hier das Nomen борщ – dazu passt ein Adjektiv (вку́сный), nicht die Form auf -о."), ("f", "борщ ist männlich – die Endung -ая passt nicht."), ("pl", "борщ ist nur einer, also nicht Mehrzahl.")],
          "Э́то вку́сный борщ.", "Das ist ein leckerer Borschtsch.", "Dahinter steht das Nomen борщ: Adjektiv mit der Endung -ый."),
        k("gotovit", "kastryulya", "Ве́ра гото́вит о́чень …", "Wera kocht sehr lecker.", "adv",
          [("m", "Ein Adjektiv beschreibt ein Nomen. Hier gibt es kein Nomen – gefragt ist „wie kocht sie?“."), ("f", ADV), ("pl", ADV)],
          "Ве́ра гото́вит о́чень вку́сно.", "Wera kocht sehr lecker.", "Wie kocht sie? Die Antwort auf „wie?“ endet auf -о."),
        k("pirozhki", "pirozhki", "Э́то о́чень … пирожки́.", "Das sind sehr leckere Piroggen.", "pl",
          [("m", "пирожки́ sind mehrere: Die Endung -ый passt zu einem männlichen Nomen im Singular."), ("adv", "Nach э́то folgen die пирожки́ (Nomen): ein Adjektiv ist nötig, nicht die Form auf -о."), ("f", "пирожки́ sind Mehrzahl, nicht weiblich Singular.")],
          "Э́то о́чень вку́сные пирожки́.", "Das sind sehr leckere Piroggen.", "Mehrzahl → -ые."),
        k("kafe", "tarelka", "В э́том кафе́ о́чень …", "In diesem Café schmeckt es sehr gut.", "adv",
          [("m", "Hinter о́чень … folgt kein Nomen mehr. Ein Adjektiv wäre unvollständig."), ("f", "Hinter о́чень … folgt kein Nomen mehr. Ein Adjektiv wäre unvollständig."), ("pl", "Hinter о́чень … folgt kein Nomen mehr. Ein Adjektiv wäre unvollständig.")],
          "В э́том кафе́ о́чень вку́сно.", "In diesem Café schmeckt es sehr gut.", "Es geht um das Essen insgesamt („hier ist es lecker“) – dafür gibt es die Form auf -о."),
        k("kasha", "kasha", "Э́то … ка́ша.", "Das ist ein leckerer Brei.", "f",
          [("m", "ка́ша ist weiblich (endet auf -а): Die Endung -ый ist männlich."), ("adv", "Hier folgt das Nomen ка́ша – ein Adjektiv ist nötig."), ("pl", "ка́ша ist eine, nicht Mehrzahl.")],
          "Э́то вку́сная ка́ша.", "Das ist ein leckerer Brei.", "ка́ша endet auf -а: weiblich → -ая."),
        k("pahnet", "pirozhki", "Из ку́хни … па́хнет!", "Aus der Küche duftet es lecker!", "adv",
          [("m", "па́хнет ist ein Verb – „wie duftet es?“ verlangt die Form auf -о."), ("f", "па́хнет ist ein Verb – „wie duftet es?“ verlangt die Form auf -о."), ("pl", "па́хнет ist ein Verb – „wie duftet es?“ verlangt die Form auf -о.")],
          "Из ку́хни вку́сно па́хнет!", "Aus der Küche duftet es lecker!", "Wie duftet es? → -о."),
        k("chay", "chay", "Э́то … чай.", "Das ist ein leckerer Tee.", "m",
          [("adv", "чай ist ein Nomen: dazu passt ein Adjektiv (вку́сный)."), ("f", "чай ist männlich – -ая passt nicht."), ("pl", "чай ist Einzahl.")],
          "Э́то вку́сный чай.", "Das ist ein leckerer Tee.", "чай ist männlich → -ый."),
        k("vse", "tort", "Ты так хорошо́ гото́вишь! Всё так …!", "Du kochst so gut! Alles schmeckt so lecker!", "adv",
          [("m", "Hier steht kein Nomen. „Alles ist so lecker“ sagt man mit der Form auf -о."), ("f", "Hier steht kein Nomen. „Alles ist so lecker“ sagt man mit der Form auf -о."), ("pl", "Hier steht kein Nomen. „Alles ist so lecker“ sagt man mit der Form auf -о.")],
          "Всё так вку́сно!", "Alles schmeckt so lecker!", "„Es schmeckt“ – ein Satz ohne Nomen: -о."),
    ]


# --- 4. Steigerung
def steiger_aufgaben():
    def s(id, bild, kontext, frage_ru, frage_de, ok, ok_de, falsch, danach_ru, danach_de, tipp):
        optionen = [opt(ok, ok_de, ok=True)] + [opt(r, d, hinweis=h) for r, d, h in falsch]
        return aufgabe(id, bild, frage_ru, frage_de, optionen, danach_ru, danach_de, tipp, kontext=kontext)
    return [
        s("med", ["myod", "limon"], [("Мёд сла́дкий. Лимо́н ки́слый.", "Der Honig ist süß. Die Zitrone ist sauer.")], "Мёд …, чем лимо́н.", "Der Honig ist … als die Zitrone.",
          "сла́ще", "süßer", [("кисле́е", "saurer", "Der Honig ist süß, nicht sauer. Die Zitrone ist saurer als der Honig."), ("остре́е", "schärfer", "Von „scharf“ ist hier nicht die Rede."), ("солоне́е", "salziger", "Von „salzig“ ist hier nicht die Rede.")],
          "Мёд сла́ще, чем лимо́н.", "Der Honig ist süßer als die Zitrone.", "сла́дкий (süß) → сла́ще (süßer): к fällt weg, д wird zu щ."),
        s("limon", ["limon", "yabloko"], [("Лимо́н о́чень ки́слый, а я́блоко не о́чень.", "Die Zitrone ist sehr sauer, der Apfel nicht so sehr.")], "Лимо́н …, чем я́блоко.", "Die Zitrone ist … als der Apfel.",
          "кисле́е", "saurer", [("сла́ще", "süßer", "Die Zitrone ist nicht süßer – sie ist saurer."), ("остре́е", "schärfer", "Von „scharf“ ist hier nicht die Rede."), ("солоне́е", "salziger", "Von „salzig“ ist hier nicht die Rede.")],
          "Лимо́н кисле́е, чем я́блоко.", "Die Zitrone ist saurer als der Apfel.", "ки́слый (sauer) → кисле́е (saurer): Die Betonung rückt auf das е."),
        s("chay", ["chay", "kompot"], [("Чай горя́чий, а компо́т холо́дный.", "Der Tee ist heiß, das Kompott (Fruchtgetränk) ist kalt.")], "Компо́т …, чем чай.", "Das Kompott (Fruchtgetränk) ist … als der Tee.",
          "холодне́е", "kälter", [("тепле́е", "wärmer", "Das Kompott ist kalt, also nicht wärmer als der Tee."), ("жирне́е", "fetter", "Von „fett“ ist hier nicht die Rede."), ("остре́е", "schärfer", "Von „scharf“ ist hier nicht die Rede.")],
          "Компо́т холодне́е, чем чай.", "Das Kompott (Fruchtgetränk) ist kälter als der Tee.", "холо́дный (kalt) → холодне́е (kälter)."),
        s("syr", ["syr", "ogurets"], [("Сыр жи́рный, а огуре́ц нет.", "Der Käse ist fett, die Gurke nicht.")], "Сыр …, чем огуре́ц.", "Der Käse ist … als die Gurke.",
          "жирне́е", "fetter", [("ле́гче", "leichter", "Fetter Käse ist schwerer, nicht leichter."), ("сла́ще", "süßer", "Von „süß“ ist hier nicht die Rede – es geht um das Fett."), ("кисле́е", "saurer", "Von „sauer“ ist hier nicht die Rede – es geht um das Fett.")],
          "Сыр жирне́е, чем огуре́ц.", "Der Käse ist fetter als die Gurke.", "жи́рный (fett) → жирне́е (fetter)."),
        s("sup", ["borshch", "kompot"], [("Борщ густо́й, а компо́т жи́дкий.", "Der Borschtsch ist dick, das Kompott (Fruchtgetränk) ist dünn.")], "Борщ …, чем компо́т.", "Der Borschtsch ist … als das Kompott (Fruchtgetränk).",
          "гу́ще", "dicker", [("жи́же", "dünner", "Der Borschtsch ist dick – das Kompott ist dünner."), ("сла́ще", "süßer", "Von „süß“ ist hier nicht die Rede – es geht um dick oder dünn."), ("холодне́е", "kälter", "Von „kalt“ ist hier nicht die Rede.")],
          "Борщ гу́ще, чем компо́т.", "Der Borschtsch ist dicker als das Kompott (Fruchtgetränk).", "густо́й (dick) → гу́ще (dicker)."),
        s("salat", ["salat", "kotlety"], [("Сала́т лёгкий, а котле́ты тяжёлые.", "Der Salat ist leicht, die Frikadellen sind schwer.")], "Сала́т …, чем котле́ты.", "Der Salat ist … als die Frikadellen.",
          "ле́гче", "leichter", [("тяжеле́е", "schwerer", "Der Salat ist leicht: Die Frikadellen sind schwerer."), ("остре́е", "schärfer", "Von „scharf“ ist hier nicht die Rede."), ("жирне́е", "fetter", "Von „fett“ ist hier nicht die Rede – leicht ist das Gegenteil von schwer.")],
          "Сала́т ле́гче, чем котле́ты.", "Der Salat ist leichter als die Frikadellen.", "лёгкий (leicht) → ле́гче (leichter): гк wird zu гч."),
        s("khleb", ["khleb"], [("Хлеб мя́гкий, а суха́рь твёрдый.", "Das Brot ist weich, der Zwieback ist hart.")], "Хлеб …, чем суха́рь.", "Das Brot ist … als der Zwieback.",
          "мя́гче", "weicher", [("твёрже", "härter", "Das Brot ist weich: Der Zwieback ist härter."), ("остре́е", "schärfer", "Von „scharf“ ist hier nicht die Rede."), ("холодне́е", "kälter", "Von „kalt“ ist hier nicht die Rede.")],
          "Хлеб мя́гче, чем суха́рь.", "Das Brot ist weicher als der Zwieback.", "мя́гкий (weich) → мя́гче (weicher)."),
        s("perets", ["perets", "ogurets"], [("Пе́рец о́стрый, а огуре́ц нет.", "Der Pfeffer ist scharf, die Gurke nicht.")], "Пе́рец …, чем огуре́ц.", "Der Pfeffer ist … als die Gurke.",
          "остре́е", "schärfer", [("сла́ще", "süßer", "Von „süß“ ist hier nicht die Rede – es geht um scharf."), ("солоне́е", "salziger", "Von „salzig“ ist hier nicht die Rede – es geht um scharf."), ("холодне́е", "kälter", "Von „kalt“ ist hier nicht die Rede.")],
          "Пе́рец остре́е, чем огуре́ц.", "Der Pfeffer ist schärfer als die Gurke.", "о́стрый (scharf) → остре́е (schärfer)."),
    ]


# --- 5. Meinung sagen: мне нравится / я люблю / не хватает
def meinung_aufgaben():
    def a(id, bild, frage_ru, frage_de, ok, ok_de, falsch, danach_ru, danach_de, tipp, zeig=None):
        optionen = [opt(ok, ok_de, ok=True)] + [opt(r, d, hinweis=h) for r, d, h in falsch]
        return aufgabe(id, bild, frage_ru, frage_de, optionen, danach_ru, danach_de, tipp, zeig=zeig, laune="froh")
    AKK = "Akkusativ, denn wen/was liebst du? ка́ша ist weiblich: -а wird zu -у."
    return [
        a("lyublyu_kashu", "kasha", "Что ты лю́бишь на за́втрак?", "Was magst du zum Frühstück?",
          "Я люблю́ ка́шу.", "Ich liebe Brei.",
          [("Я люблю́ ка́ша.", "Ich liebe Brei.", AKK + " Nominativ ка́ша passt nicht zu люблю́."),
           ("Мне нра́вится ка́шу.", "Der Brei gefällt mir.", "Bei нра́вится ist die Sache das Subjekt: Nominativ (ка́ша), nicht ка́шу."),
           ("Мне нра́вятся ка́ша.", "Der Brei gefällt mir.", "Nur ein Brei: нра́вится (Einzahl), nicht нра́вятся.")],
          "Я люблю́ ка́шу.", "Ich liebe Brei.", "я люблю́ + Akkusativ: -а → -у."),
        a("nravitsya_ryba", "ryba", "Тебе́ нра́вится ры́ба?", "Gefällt dir Fisch?",
          "Да, мне нра́вится ры́ба.", "Ja, Fisch gefällt mir.",
          [("Да, мне нра́вится ры́бу.", "Ja, Fisch gefällt mir.", "нра́вится steht mit dem Nominativ: Die Sache (ры́ба) ist das Subjekt. Ein Akkusativ (ры́бу) passt nicht."),
           ("Да, я нра́вится ры́ба.", "Ja, Fisch gefällt mir.", "Wer etwas mag, steht im Dativ: мне (mir). я нра́вится geht nicht."),
           ("Да, мне нра́вятся ры́ба.", "Ja, Fisch gefällt mir.", "Ein Fisch: нра́вится (Einzahl). нра́вятся braucht eine Mehrzahl.")],
          "Да, мне нра́вится ры́ба.", "Ja, Fisch gefällt mir.", "мне нра́вится + Nominativ der Sache."),
        a("nravyatsya_pirozhki", "pirozhki", "Тебе́ нра́вятся пирожки́?", "Gefallen dir die Piroggen?",
          "Да, мне нра́вятся пирожки́.", "Ja, die Piroggen gefallen mir.",
          [("Да, мне нра́вится пирожки́.", "Ja, die Piroggen gefallen mir.", "пирожки́ sind mehrere: Das Verb steht in der Mehrzahl – нра́вятся."),
           ("Да, я нра́вятся пирожки́.", "Ja, die Piroggen gefallen mir.", "Wer etwas mag, steht im Dativ: мне (mir). я нра́вятся geht nicht."),
           ("Да, мне нра́вятся пирожко́в.", "Ja, die Piroggen gefallen mir.", "Nach нра́вятся steht der Nominativ: пирожки́. пирожко́в ist der Genitiv Plural.")],
          "Да, мне нра́вятся пирожки́.", "Ja, die Piroggen gefallen mir.", "Mehrzahl → нра́вятся."),
        a("lyublyu_borshch", "borshch", "Что ты лю́бишь на обе́д?", "Was magst du zum Mittagessen?",
          "Я люблю́ борщ.", "Ich liebe Borschtsch.",
          [("Я люблю́ борща́.", "Ich liebe Borschtsch.", "Akkusativ, denn was liebst du? Bei männlichen Dingen bleibt der Akkusativ gleich wie der Nominativ: борщ. борща́ wäre der Genitiv."),
           ("Мне нра́вится борща́.", "Der Borschtsch gefällt mir.", "нра́вится steht mit dem Nominativ: борщ. борща́ ist der Genitiv."),
           ("Мне люблю́ борщ.", "Ich liebe Borschtsch.", "люблю́ gehört zu я (ich). мне (mir) passt nur zu нра́вится.")],
          "Я люблю́ борщ.", "Ich liebe Borschtsch.", "Männlich und unbelebt: Akkusativ = Nominativ."),
        a("nravitsya_salat", "salat", "Тебе́ нра́вится сала́т?", "Gefällt dir der Salat?",
          "Да, мне нра́вится сала́т.", "Ja, der Salat gefällt mir.",
          [("Да, мне нра́вится сала́та.", "Ja, der Salat gefällt mir.", "Nominativ: Die Sache (сала́т) ist das Subjekt von нра́вится. сала́та ist der Genitiv."),
           ("Да, мне нра́вятся сала́т.", "Ja, der Salat gefällt mir.", "Ein Salat: нра́вится (Einzahl)."),
           ("Да, мне люблю́ сала́т.", "Ja, ich liebe Salat.", "люблю́ steht mit я (ich). Mit мне sagt man нра́вится.")],
          "Да, мне нра́вится сала́т.", "Ja, der Salat gefällt mir.", "мне нра́вится + Nominativ."),
        a("lyublyu_chay", "chay", "Что ты лю́бишь пить?", "Was trinkst du gern?",
          "Я люблю́ чай.", "Ich liebe Tee.",
          [("Я люблю́ ча́я.", "Ich liebe Tee.", "Akkusativ, denn was liebst du? чай ist männlich und unbelebt – der Akkusativ sieht aus wie der Nominativ: чай."),
           ("Мне нра́вится ча́ю.", "Der Tee gefällt mir.", "Nach нра́вится steht der Nominativ: чай."),
           ("Я нра́вится чай.", "Der Tee gefällt mir.", "Wer etwas mag, steht im Dativ (мне). я нра́вится geht nicht.")],
          "Я люблю́ чай.", "Ich liebe Tee.", "Männlich und unbelebt: Akkusativ = Nominativ."),
        # Was fehlt?
        a("fehlt_sol", "sup", "Суп пре́сный. Чего́-то не хвата́ет – …?", "Die Suppe schmeckt fad. Etwas fehlt – …?",
          "со́ли", "Salz", [("са́хара", "Zucker", "Genitiv, denn не хвата́ет чего́? (woran fehlt es?). Eine fade Suppe braucht Salz, nicht Zucker."), ("лимо́на", "Zitrone", "Genitiv nach не хвата́ет ist richtig – aber zu einer faden Suppe gehört Salz, keine Zitrone."), ("пе́рца", "Pfeffer", "Fade Suppe braucht zuerst Salz. Pfeffer macht sie scharf, nicht salzig.")],
          "Не хвата́ет со́ли.", "Es fehlt Salz.", "пре́сный heißt: ungesalzen.", zeig="sol"),
        a("fehlt_sakhar", "chay", "Чай го́рький. Чего́-то не хвата́ет – …?", "Der Tee ist bitter. Etwas fehlt – …?",
          "са́хара", "Zucker", [("со́ли", "Salz", "Genitiv nach не хвата́ет ist richtig – aber Salz gehört nicht in den Tee. Bitter braucht Zucker."), ("пе́рца", "Pfeffer", "Pfeffer macht den Tee nicht süß."), ("лимо́на", "Zitrone", "Zitrone macht den Tee sauer, nicht süß.")],
          "Не хвата́ет са́хара.", "Es fehlt Zucker.", "Bitter ↔ süß.", zeig="sakhar"),
        a("fehlt_perets", "sup", "Суп совсе́м не о́стрый. Чего́-то не хвата́ет – …?", "Die Suppe ist gar nicht scharf. Etwas fehlt – …?",
          "пе́рца", "Pfeffer", [("са́хара", "Zucker", "Zucker macht süß, nicht scharf."), ("лимо́на", "Zitrone", "Zitrone macht sauer, nicht scharf."), ("молока́", "Milch", "Milch macht die Suppe milder, nicht schärfer.")],
          "Не хвата́ет пе́рца.", "Es fehlt Pfeffer.", "о́стрый heißt scharf.", zeig="perets"),
        a("fehlt_limon", "chay", "Чай не ки́слый. Са́ша хо́чет ки́слый чай. Чего́ не хвата́ет?", "Der Tee ist nicht sauer. Sascha möchte sauren Tee. Was fehlt?",
          "лимо́на", "Zitrone", [("со́ли", "Salz", "Salz macht nicht sauer."), ("са́хара", "Zucker", "Zucker macht süß, nicht sauer."), ("пе́рца", "Pfeffer", "Pfeffer macht scharf, nicht sauer.")],
          "Не хвата́ет лимо́на.", "Es fehlt Zitrone.", "ки́слый heißt sauer.", zeig="limon"),
    ]


# --- 6. Wie zubereitet?
def zubereitet_aufgaben():
    A = ADJ
    herkunft = {
        "syroy": "roh – nichts wird gekocht oder gebraten.",
        "varyoniy": "gekocht (von вари́ть, in Wasser kochen).",
        "zhareniy": "gebraten (von жа́рить, in der Pfanne braten).",
        "pechyoniy": "gebacken (von печь, im Ofen backen).",
        "tushyoniy": "geschmort (von туши́ть, im Topf schmoren).",
    }
    ERG = {"yaytsa": ("pl", "Eier"), "kartofel": ("pl", "Kartoffeln"), "ryba": ("m", "Fisch"), "kapusta": ("m", "Kohl"), "morkov": ("f", "Möhre"),
           "myaso": ("n", "Fleisch"), "pelmeni": ("pl", "Pelmeni"), "griby": ("pl", "Pilze")}
    def z(id, bild, verb_ru, verb_de, noun_key, ok_key, falsch_keys, tipp):
        nom, nde, g = N[noun_key]
        i = IX[g]
        opts = [opt(A[ok_key][i], A[ok_key][4], ok=True)]
        for k in falsch_keys:
            opts.append(opt(A[k][i], A[k][4], hinweis=f"{A[k][i].capitalize()} heißt {herkunft[k]} Aber hier gilt: {verb_de}"))
        wird = "Получа́ются" if g == "pl" else "Получа́ется"
        gg, wort = ERG[noun_key]
        endg = {"m": "er", "f": "e", "n": "es", "pl": "e"}[gg]
        stamm = A[ok_key][4]
        return aufgabe(id, bild, f"{verb_ru} {wird} … {nom}.", f"{verb_de} Das ergibt … {wort}.", opts,
                       f"{verb_ru} {wird} {A[ok_key][i]} {nom}.", f"{verb_de} Das ergibt {stamm}{endg} {wort}.", tipp)
    return [
        z("yaytsa", "yaytso", "Ве́ра ва́рит я́йца де́сять мину́т.", "Wera kocht die Eier zehn Minuten.", "yaytsa", "varyoniy", ["syroy", "zhareniy", "pechyoniy"], "вари́ть = kochen (in Wasser)."),
        z("kartofel", "kartofel", "Ве́ра кладёт карто́фель в духо́вку.", "Wera legt die Kartoffeln in den Backofen.", "kartofel", "pechyoniy", ["varyoniy", "tushyoniy", "syroy"], "Aus dem Backofen → печёный."),
        z("ryba", "ryba", "Ве́ра жа́рит ры́бу на сковороде́.", "Wera brät den Fisch in der Pfanne.", "ryba", "zhareniy", ["varyoniy", "syroy", "pechyoniy"], "жа́рить = braten."),
        z("kapusta", "kapusta", "Ве́ра ту́шит капу́сту в кастрю́ле.", "Wera schmort den Kohl im Topf.", "kapusta", "tushyoniy", ["zhareniy", "syroy", "pechyoniy"], "туши́ть = schmoren, langsam im Topf garen."),
        z("morkov", "morkov", "Ве́ра ничего́ не гото́вит: она́ про́сто ре́жет морко́вь для сала́та.", "Wera kocht nichts: Sie schneidet nur die Möhre für den Salat.", "morkov", "syroy", ["varyoniy", "zhareniy", "tushyoniy"], "Ohne Kochen bleibt das Gemüse roh."),
        z("myaso", "myaso", "Ве́ра жа́рит мя́со на ма́сле.", "Wera brät das Fleisch in Butter.", "myaso", "zhareniy", ["varyoniy", "syroy", "pechyoniy"], "жа́рить = braten."),
        z("pelmeni", "pelmeni", "Ве́ра ва́рит пельме́ни в воде́.", "Wera kocht Pelmeni in Wasser.", "pelmeni", "varyoniy", ["zhareniy", "syroy", "pechyoniy"], "вари́ть = kochen (in Wasser)."),
        z("griby", "griby", "Ве́ра жа́рит грибы́ на сковороде́.", "Wera brät Pilze in der Pfanne.", "griby", "zhareniy", ["varyoniy", "syroy", "tushyoniy"], "жа́рить = braten."),
    ]


# ---------------------------------------------------------------------------------------------------------------
# Gegensatzpaare
PAARE = [
    dict(ru="горя́чий", de="heiß", ru2="холо́дный", de2="kalt", satz="Чай горя́чий, а компо́т холо́дный.", satz_de="Der Tee ist heiß, aber das Kompott (Fruchtgetränk) ist kalt."),
    dict(ru="вку́сный", de="lecker", ru2="невку́сный", de2="nicht lecker", satz="Борщ вку́сный, а э́тот суп невку́сный.", satz_de="Der Borschtsch ist lecker, aber diese Suppe schmeckt nicht."),
    dict(ru="поле́зный", de="gesund", ru2="вре́дный", de2="schädlich", satz="Фру́кты поле́зные, а чи́псы вре́дные.", satz_de="Obst ist gesund, Chips sind schädlich."),
    dict(ru="лёгкий", de="leicht", ru2="тяжёлый", de2="schwer", satz="Сала́т лёгкий, а котле́ты тяжёлые.", satz_de="Der Salat ist leicht, die Frikadellen sind schwer."),
    dict(ru="мя́гкий", de="weich", ru2="твёрдый", de2="hart", satz="Хлеб мя́гкий, а суха́рь твёрдый.", satz_de="Das Brot ist weich, der Zwieback ist hart."),
    dict(ru="густо́й", de="dick", ru2="жи́дкий", de2="dünn", satz="Борщ густо́й, а компо́т жи́дкий.", satz_de="Der Borschtsch ist dick, das Kompott (Fruchtgetränk) ist dünn."),
    dict(ru="сла́дкий", de="süß", ru2="го́рький", de2="bitter", satz="Чай сла́дкий, а ко́фе го́рький.", satz_de="Der Tee ist süß, der Kaffee ist bitter."),
    dict(ru="сухо́й", de="trocken", ru2="со́чный", de2="saftig", satz="Мя́со сухо́е, а я́блоко со́чное.", satz_de="Das Fleisch ist trocken, der Apfel ist saftig."),
    dict(ru="жи́рный", de="fett", ru2="нежи́рный", de2="fettarm", satz="Смета́на жи́рная, а кефи́р нежи́рный.", satz_de="Der Schmand ist fett, der Kefir ist fettarm."),
    dict(ru="све́жий", de="frisch", ru2="чёрствый", de2="altbacken", satz="Хлеб све́жий, а э́тот хлеб чёрствый.", satz_de="Das Brot ist frisch, dieses Brot ist altbacken."),
]


# ---------------------------------------------------------------------------------------------------------------
# Ein Gericht beschreiben: Bausteine
def chip(adj_key, g, ok=True, hinweis=None):
    d = dict(ru=ADJ[adj_key][IX[g]], de=ADJ[adj_key][4], ok=ok)
    if hinweis:
        d["hinweis"] = hinweis
    return d


def gericht(id, ru, de, g, ok, nein, reaktion_ru, reaktion_de):
    return dict(id=id, bild=id, nomen=dict(ru=ru, de=de, genus=g),
                chips=[chip(k, g) for k in ok] + [chip(k, g, False, h) for k, h in nein],
                reaktion=dict(ru=reaktion_ru, de=reaktion_de))


GERICHTE = [
    gericht("borshch", "Борщ", "Der Borschtsch", "m", ["goryachiy", "gustoy", "vkusniy", "sytniy", "krasniy"],
            [("sukhoy", "Borschtsch ist eine Suppe – er ist nicht trocken."), ("khrustyashchiy", "Eine Suppe ist nicht knusprig."), ("sladkiy", "Borschtsch schmeckt herzhaft und leicht säuerlich, nicht süß.")],
            "Да, так и есть! Борщ – э́то вку́сно!", "Ja, genau so ist es! Borschtsch – das ist lecker!"),
    gericht("okroshka", "Окро́шка", "Die Okroschka", "f", ["kholodniy", "svezhiy", "lyogkiy", "vkusniy"],
            [("goryachiy", "Okroschka ist eine kalte Suppe, nicht heiß."), ("sukhoy", "Eine Suppe ist nicht trocken."), ("zhareniy", "Okroschka wird nicht gebraten.")],
            "Да! Окро́шка – э́то ле́тний суп.", "Ja! Okroschka ist eine Sommersuppe."),
    gericht("bliny", "Блины́", "Die Bliny", "pl", ["goryachiy", "tonkiy", "myagkiy", "vkusniy"],
            [("gorkiy", "Bliny sind nicht bitter."), ("syroy", "Bliny werden gebacken – roh sind sie nicht."), ("tushyoniy", "Bliny werden gebacken, nicht geschmort.")],
            "Да! Горя́чие блины́ со смета́ной – э́то о́чень вку́сно!", "Ja! Heiße Bliny mit Schmand – das ist sehr lecker!"),
    gericht("kompot", "Компо́т", "Das Kompott (Fruchtgetränk)", "m", ["sladkiy", "kholodniy", "fruktoviy", "vkusniy"],
            [("solyoniy", "Kompott ist nicht salzig, sondern süß."), ("gustoy", "Kompott ist ein Getränk – nicht dick."), ("ostriy", "Kompott ist nicht scharf.")],
            "Да! Компо́т – э́то сла́дкий и вку́сный напи́ток.", "Ja! Kompott ist ein süßes, leckeres Getränk."),
    gericht("pelmeni", "Пельме́ни", "Die Pelmeni", "pl", ["goryachiy", "sytniy", "vkusniy"],
            [("khrustyashchiy", "Gekochte Pelmeni sind weich, nicht knusprig."), ("sladkiy", "Pelmeni mit Fleisch sind nicht süß."), ("syroy", "Pelmeni werden gekocht – roh isst man sie nicht.")],
            "Да! Горя́чие пельме́ни – э́то о́чень сы́тно!", "Ja! Heiße Pelmeni machen richtig satt!"),
    gericht("kasha", "Ка́ша", "Der Brei", "f", ["goryachiy", "gustoy", "myagkiy", "sytniy", "vkusniy"],
            [("khrustyashchiy", "Brei ist weich, nicht knusprig."), ("ostriy", "Brei ist nicht scharf."), ("gorkiy", "Brei ist nicht bitter.")],
            "Да! Ка́ша – э́то сы́тный за́втрак.", "Ja! Brei ist ein sättigendes Frühstück."),
    gericht("syrniki", "Сы́рники", "Die Syrniki", "pl", ["goryachiy", "myagkiy", "zhareniy", "vkusniy"],
            [("syroy", "Syrniki werden gebraten – roh sind sie nicht."), ("ostriy", "Syrniki sind nicht scharf."), ("gorkiy", "Syrniki sind nicht bitter.")],
            "Да! Сы́рники со смета́ной – так вку́сно!", "Ja! Syrniki mit Schmand – so lecker!"),
    gericht("salat", "Сала́т", "Der Salat", "m", ["svezhiy", "lyogkiy", "vkusniy", "khrustyashchiy"],
            [("goryachiy", "Salat isst man kalt, nicht heiß."), ("gorkiy", "Ein frischer Gemüsesalat ist nicht bitter."), ("zhareniy", "Salat wird nicht gebraten.")],
            "Да! Све́жий сала́т – э́то легко́ и вку́сно!", "Ja! Frischer Salat – leicht und lecker."),
]


# ---------------------------------------------------------------------------------------------------------------
FORMEN = [
    dict(id="probe", art="probe", titel_ru="Про́буй!", titel_de="Probier dich durch", symbol="limon", runde=len(KARTEN),
         text="Probier den Teller durch: Tippe auf eine Speise und hör, wie sie schmeckt.", karten=KARTEN),
    dict(id="frage", art="wahl", titel_ru="Како́й вкус?", titel_de="Wie schmeckt das?", symbol="myod", runde=8,
         text="Wera zeigt dir etwas. Wie ist es?", aufgaben=frage_aufgaben()),
    dict(id="endung", art="wahl", titel_ru="Оконча́ния", titel_de="Die richtige Endung", symbol="yabloko", runde=8,
         text="Männlich, weiblich, sächlich oder Mehrzahl – das Adjektiv richtet sich nach dem Nomen.", aufgaben=endung_aufgaben()),
    dict(id="gegen", art="paare", titel_ru="Наоборо́т", titel_de="Gegensätze", symbol="chay", runde=5,
         text="Tippe zwei Wörter an, die Gegensätze sind.", paare=PAARE),
    dict(id="kurz", art="wahl", titel_ru="вку́сный – вку́сно", titel_de="Adjektiv oder Adverb?", symbol="pirozhki", runde=8,
         text="Beschreibt das Wort ein Nomen (вку́сный борщ) oder das Tun (вку́сно гото́вит)?", aufgaben=kurz_aufgaben()),
    dict(id="steiger", art="wahl", titel_ru="Сла́ще, чем …", titel_de="Steigerung", symbol="myod", runde=8,
         text="Was ist süßer, saurer, leichter …? Wähle die Steigerung.", aufgaben=steiger_aufgaben()),
    dict(id="meinung", art="wahl", titel_ru="Мне нра́вится", titel_de="Meinung sagen", symbol="kasha", runde=10,
         text="Ich liebe …, mir gefällt …, es fehlt …: Sag, was du meinst.", aufgaben=meinung_aufgaben()),
    dict(id="zubereitet", art="wahl", titel_ru="Как пригото́влено?", titel_de="Wie zubereitet?", symbol="skovoroda", runde=8,
         text="Roh, gekocht, gebraten, gebacken, geschmort – wie hat Wera es zubereitet?", aufgaben=zubereitet_aufgaben()),
    dict(id="beschreiben", art="bauen", titel_ru="Опиши́ блю́до", titel_de="Ein Gericht beschreiben", symbol="borshch", runde=5,
         text="Baue aus Wörtern einen Satz: «Борщ – горя́чий, густо́й и о́чень вку́сный.»", gerichte=GERICHTE),
]

BLOCK = dict(
    titel="Wie schmeckt das?",
    text="Wera lässt dich probieren. Beschreibe, wie es schmeckt, riecht und aussieht.",
    vera=dict(ru="Попро́буй, пожа́луйста! Како́й э́то вкус?", de="Probier mal! Wie schmeckt es?"),
    formen=FORMEN,
)


# ---------------------------------------------------------------------------------------------------------------
BILD_IDS = set("""kholodilnik plita dukhovka mikrovolnovka rakovina chainik kastryulya skovoroda kryshka nozh doska tyorka lozhka vilka tarelka miska polovnik venchik skalka durshlag lopatka
stakan chashka vesy taymer chasy salfetka stol samovar svyokla kapusta kartofel morkov luk chesnok pomidor ogurets solyony_ogurets goroshek ukrop griby yabloko limon yagody yaytso moloko smetana
tvorog kvas maslo rast_maslo mayonez muka grechka sakhar sol perets lavr tomat_pasta myaso farsh kolbasa khleb myod varenye drozhzhi
borshch shchi okroshka pelmeni bliny syrniki olivye vinegret kotlety kasha pirozhki kompot
ryba kuritsa syr orekhi ris makarony banan apelsin shokolad tort konfety chay kofe sok voda morozhenoe salat sup sousiski chipsy limonad yogurt fasol testo""".split())
AKZ = "\u0301"


def pruefe(block, ids):
    fehler = []
    def wort_ohne_akzent(t):
        # jedes mehrsilbige russische Wort braucht eine Betonung (ё genügt)
        for w in re.findall(r"(?<![-А-Яа-яЁё\u0301])[А-Яа-яЁё\u0301]+", t):
            if len(re.findall(r"[аеёиоуыэюяАЕЁИОУЫЭЮЯ]", w)) >= 2 and AKZ not in w and "ё" not in w.lower():
                if w.lower() not in ("если", ):
                    return w
        return None
    def pruefe_text(wo, t):
        return
    def lauf(wo, x):                      # alle Zeichenketten: kyrillische Wörter brauchen die Betonung
        if isinstance(x, str):
            if re.search(r"[А-Яа-яЁё]", x):
                w = wort_ohne_akzent(x)
                if w:
                    fehler.append(f"{wo}: „{w}“ ohne Betonung in „{x}“")
        elif isinstance(x, dict):
            for k, v in x.items():
                lauf(f"{wo}.{x.get('id', k)}" if k == "id" else wo, v)
        elif isinstance(x, list):
            for v in x:
                lauf(wo, v)
    lauf("vkus", block)
    def bild_ok(wo, b):
        for i in b:
            if i not in BILD_IDS:
                fehler.append(f"{wo}: Bild-id {i!r} unbekannt")
    for f in block["formen"]:
        w = f"vkus.{f['id']}"
        for k in ("id", "art", "titel_ru", "titel_de", "text", "symbol"):
            if not f.get(k):
                fehler.append(f"{w}: {k} fehlt")
        if f.get("symbol") not in BILD_IDS:
            fehler.append(f"{w}: Symbol {f.get('symbol')!r} unbekannt")
        pruefe_text(w + ".titel_ru", f.get("titel_ru"))
        art = f["art"]
        if art == "probe":
            for k in f["karten"]:
                bild_ok(w + "." + k["id"], [k["bild"]])
                if k.get("zeig") and k["zeig"] not in ids:
                    fehler.append(f"{w}.{k['id']}: zeig {k['zeig']!r} ist kein Wort")
                for fld in (k["ru"], k["satz"]["ru"], k["gegen"]["ru"]):
                    pruefe_text(w + "." + k["id"], fld)
                for fld in (k["de"], k["satz"]["de"], k["gegen"]["de"]):
                    if not fld:
                        fehler.append(f"{w}.{k['id']}: Übersetzung fehlt")
        elif art == "wahl":
            if len({a["id"] for a in f["aufgaben"]}) != len(f["aufgaben"]):
                fehler.append(f"{w}: doppelte Aufgaben-ids")
            for a in f["aufgaben"]:
                wa = f"{w}.{a['id']}"
                bild_ok(wa, a["bild"])
                if a.get("zeig") and a["zeig"] not in ids:
                    fehler.append(f"{wa}: zeig {a['zeig']!r} ist kein Wort")
                pruefe_text(wa + ".frage", a["frage"]["ru"])
                pruefe_text(wa + ".danach", a["danach"]["ru"])
                if not (a["frage"]["de"] and a["danach"]["de"] and a.get("tipp")):
                    fehler.append(f"{wa}: frage.de, danach.de und tipp nötig")
                ok = [o for o in a["optionen"] if o.get("ok")]
                if len(ok) != 1:
                    fehler.append(f"{wa}: genau eine richtige Option nötig (hat {len(ok)})")
                if not 2 <= len(a["optionen"]) <= 4:
                    fehler.append(f"{wa}: 2–4 Optionen nötig")
                if len({o["ru"] for o in a["optionen"]}) != len(a["optionen"]):
                    fehler.append(f"{wa}: doppelte Optionen")
                for o in a["optionen"]:
                    pruefe_text(wa + ".opt", o["ru"])
                    if not o.get("de"):
                        fehler.append(f"{wa}: Option {o['ru']!r} ohne Übersetzung")
                    if not o.get("ok") and not o.get("hinweis"):
                        fehler.append(f"{wa}: falsche Option {o['ru']!r} ohne Hinweis")
                    if o.get("bild"):
                        bild_ok(wa, [o["bild"]])
                for kx in a.get("kontext", []):
                    pruefe_text(wa + ".kontext", kx["ru"])
        elif art == "paare":
            for p in f["paare"]:
                pruefe_text(w, p["ru"] + " " + p["ru2"] + " " + p["satz"])
            if len(f["paare"]) < f["runde"]:
                fehler.append(f"{w}: weniger Paare als Runde")
            alle = [p["ru"] for p in f["paare"]] + [p["ru2"] for p in f["paare"]]
            if len(set(alle)) != len(alle):
                fehler.append(f"{w}: ein Wort kommt in mehreren Paaren vor")
        elif art == "bauen":
            for g in f["gerichte"]:
                wg = f"{w}.{g['id']}"
                bild_ok(wg, [g["bild"]])
                ok_n = [c for c in g["chips"] if c["ok"]]
                nein_n = [c for c in g["chips"] if not c["ok"]]
                if len(ok_n) < 3 or len(nein_n) < 2:
                    fehler.append(f"{wg}: mindestens 3 passende und 2 unpassende Wörter nötig")
                for c in g["chips"]:
                    pruefe_text(wg, c["ru"])
                    if not c["ok"] and not c.get("hinweis"):
                        fehler.append(f"{wg}: unpassend {c['ru']!r} ohne Hinweis")
                pruefe_text(wg, g["nomen"]["ru"])
                pruefe_text(wg, g["reaktion"]["ru"])
        else:
            fehler.append(f"{w}: unbekannte Art {art!r}")
    return fehler
