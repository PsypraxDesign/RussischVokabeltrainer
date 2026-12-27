"""Erzeugt static/grammatik.json – die Regeln für „Grammatik zum Antippen“.

Jede Regel: muster (JS-Regex, ohne Betonung, е statt ё), titel, text.
In titel/text: {0} ganzer Treffer, {name} benannte Gruppe, {L} Grundform
(„Москва́ → в Москве́“, aus LEXIKON). Zeilen mit leerem Platzhalter fallen weg,
„?name:“ am Zeilenanfang = Zeile nur, wenn die Gruppe getroffen wurde.
Reihenfolge = Vorrang: Was eine frühere Regel belegt, nimmt keine spätere mehr.

Aufruf:  python werkzeuge/grammatik_regeln.py
Prüfen:  node werkzeuge/grammatik_pruefen.js   (Abdeckung über alle Module)
"""
import json
from pathlib import Path

ZIEL = Path(__file__).resolve().parent.parent / "static" / "grammatik.json"


def flach(s):
    return s.replace("́", "").replace("ё", "е").replace("Ё", "Е")


def wahl(*woerter):
    return "(?:" + "|".join(flach(w) for w in woerter) + ")"


W = r"[\p{L}-]+"
# Pronomen mit Adjektiv-Endung (чего́, его́ …) sind kein Adjektiv vor einem Nomen („Из чего́ постро́или“)
KEIN_ADJ = r"(?!(?:мавзолей|музей|чего|кого|него|его|ничего|никого|всего|чему|кому|нему|ему|чем|кем|нем|ней|ей|им|ним|них|их|всем|всех)(?![\p{L}]))"
ADJ = (rf"(?:{KEIN_ADJ}[\p{{L}}]+(?:ый|ий|ой|ая|яя|ое|ее|ые|ие|ого|его|ому|ему|ым|им|ом|ем|ую|юю|ей|ых|их|ыми|ими)"
       r"|одну|одном|одной|одного|ту|тот|ту|эту|этот|этой|этом|том|той)")
ADJP = rf"(?:{ADJ}\s+)?"
ADJP2 = rf"(?:{ADJ}\s+){{0,2}}"     # bis zu zwei Adjektive: на Большо́м Москворе́цком мосту́
# Adverbien sind kein Nomen („в мавзоле́й мо́жно“)
# Vergangenheitsformen, die nie ein Nomen sind („Александр Невский победил“)
VERBEN_NIE_NOMEN = ("победил|победила|победили|построил|построила|построили|стоял|стояла|стояли|собрали|умерли|погибли|работали|"
                     "воевали|стреляли|писали|жили|потеряли|проиграли|получили|освободили|сожгли|росли|шли|плыли|вытрет|вытрут|помогает|помогают")
KEIN_NOMEN_ADV = r"(?!(?:можно|нельзя|надо|нужно|тоже|очень|уже|еще|сейчас|здесь|там|тут|мало|много|он|она|оно|они|и|или|но|не|висит|висят|лежит|лежат|стоит|стоят|сидит|сидят|взяли|взял|взяла|был|была|было|были|ушла|ушли|ушёл|пришёл|пришли|пришла|стал|стала|стали|спустили|идет|идут|" + VERBEN_NIE_NOMEN + r")(?![\p{L}]))"


def np(endung=""):
    """Nominalgruppe: optional Adjektiv + Nomen (mit Endung) – benannte Gruppe np."""
    return (rf"(?<np>{ADJP}{KEIN_NOMEN_ADV}[\p{{L}}-]*{endung})" if endung
            else rf"(?<np>{ADJP}{KEIN_NOMEN_ADV}{W})")


ZAHL1 = wahl("один", "одна", "одно", "одну")
ZAHL24 = wahl("два", "две", "три", "четыре")
ZAHL5 = wahl("пять", "шесть", "семь", "восемь", "девять", "десять", "одиннадцать", "двенадцать", "тринадцать",
             "четырнадцать", "пятнадцать", "шестнадцать", "семнадцать", "восемнадцать", "девятнадцать", "двадцать",
             "тридцать", "сорок", "пятьдесят", "шестьдесят", "семьдесят", "восемьдесят", "девяносто", "сто",
             "двести", "триста", "четыреста", "пятьсот", "шестьсот", "семьсот", "восемьсот", "девятьсот")
TAUSEND = wahl("тысяча", "тысячи", "тысяч", "тысячу")
ZAHL = rf"(?:{ZAHL1}|{ZAHL24}|{ZAHL5}|{TAUSEND}|ноль|\d+(?!\d))"     # Ziffern nie nur teilweise (sonst „в 193|0 году“)
ZAHLWORT = rf"(?:{ZAHL1}|{ZAHL24}|{ZAHL5}|{TAUSEND})"              # nur ausgeschriebene Zahlen (24 ию́ня ist richtig gelesen)
ZAHLEN = rf"(?:{ZAHL}\s+)*"
# Wörter, die nach einer Zahl kein gezähltes Nomen sind
KEIN_NOMEN = rf"(?!(?:{ZAHL}|плюс|минус|и|в|во|на|с|со|по|из|до|у|к|за|о|а|но|или|не|уже|ещё|еще)(?![\p{{L}}-]))"
NOMEN = rf"{KEIN_NOMEN}[\p{{L}}-]{{2,}}"

ORD_N = wahl("первое", "второе", "третье", "четвёртое", "пятое", "шестое", "седьмое", "восьмое", "девятое", "десятое",
             "одиннадцатое", "двенадцатое", "тринадцатое", "четырнадцатое", "пятнадцатое", "шестнадцатое",
             "семнадцатое", "восемнадцатое", "девятнадцатое", "двадцатое", "тридцатое")
ORD_G = wahl("первого", "второго", "третьего", "четвёртого", "пятого", "шестого", "седьмого", "восьмого", "девятого",
             "десятого", "одиннадцатого", "двенадцатого", "тринадцатого", "четырнадцатого", "пятнадцатого",
             "шестнадцатого", "семнадцатого", "восемнадцатого", "девятнадцатого", "двадцатого", "тридцатого",
             "сорокового", "пятидесятого", "шестидесятого", "семидесятого", "восьмидесятого", "девяностого",
             "сотого", "двухтысячного")
ORD_NOM = wahl("первый", "второй", "третий", "четвёртый", "пятый", "шестой", "седьмой", "восьмой", "девятый", "десятый",
               "двадцатый", "тридцатый", "сороковой", "пятидесятый", "шестидесятый", "семидесятый", "восьмидесятый",
               "девяностый", "двухтысячный")
ORD_P = wahl("первом", "втором", "третьем", "четвёртом", "пятом", "шестом", "седьмом", "восьмом", "девятом", "десятом",
             "двадцатом", "тридцатом", "сороковом", "пятидесятом", "шестидесятом", "семидесятом", "восьмидесятом",
             "девяностом", "двухтысячном")
MONAT_G = wahl("января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября",
               "ноября", "декабря")

LOC2 = wahl("саду", "лесу", "шкафу", "аэропорту", "полу", "краю", "углу", "мосту", "году", "снегу", "берегу",
            "носу", "рту", "порту", "бою", "ряду", "борту")
SUBST_ADJ = wahl("ванной", "столовой", "гостиной", "прихожей", "детской", "мастерской", "учительской", "кладовой", "примерочной",
                 "набережной")
# Faustregel zum Geschlecht – für Possessiv und Adjektiv, damit falsche Antworten („Мой фами́лия“) nicht bestätigt werden
GESCHLECHT = ("Faustregel: Nomen auf Konsonant oder -й sind männlich (па́спорт), auf -а/-я weiblich (фами́лия), "
              "auf -о/-е sächlich (пла́тье); bei -ь muss man das Geschlecht lernen.")
UNVERAENDERLICH = wahl("сочи", "кафе", "кино", "метро", "табло", "купе", "меню", "такси", "евро", "салями", "салами", "пальто",
                       "кофе", "радио", "фойе")
WOCHENTAG = wahl("понедельник", "вторник", "среду", "четверг", "пятницу", "субботу", "воскресенье")

# Kleidungsstücke im Präpositiv (в … = trägt …); пальто́ steht extra (unveränderlich)
KLEID_P = wahl("платье", "платьях", "костюме", "костюмах", "куртке", "куртках", "пиджаке", "рубашке", "блузке", "юбке", "брюках",
               "джинсах", "свитере", "шапке", "шарфе", "галстуке", "туфлях", "сапогах", "ботинках", "перчатках", "носках", "ремне",
               "шляпе", "плаще", "шубе", "кофте", "футболке", "очках", "форме", "жилете", "кроссовках", "шортах", "майке", "халате", "пижаме")

regeln = []

# ------------------------------------------------------------------ Tafeln für die Übersetzung (ueb / de)
# Die Schlüssel stehen ohne Betonung, klein, mit е statt ё – regel() vereinfacht sie selbst.
DAT = {"мне": "mir", "тебе": "dir", "вам": "Ihnen", "ему": "ihm", "ей": "ihr", "нам": "uns", "им": "ihnen"}

_E = ["", "один", "два", "три", "четыре", "пять", "шесть", "семь", "восемь", "девять", "десять", "одиннадцать",
      "двенадцать", "тринадцать", "четырнадцать", "пятнадцать", "шестнадцать", "семнадцать", "восемнадцать", "девятнадцать"]
_Z = {20: "двадцать", 30: "тридцать", 40: "сорок", 50: "пятьдесят", 60: "шестьдесят", 70: "семьдесят", 80: "восемьдесят",
      90: "девяносто"}
_H = {100: "сто", 200: "двести", 300: "триста", 400: "четыреста", 500: "пятьсот", 600: "шестьсот", 700: "семьсот",
      800: "восемьсот", 900: "девятьсот"}
_OM = ["первый", "второй", "третий", "четвёртый", "пятый", "шестой", "седьмой", "восьмой", "девятый", "десятый",
       "одиннадцатый", "двенадцатый", "тринадцатый", "четырнадцатый", "пятнадцатый", "шестнадцатый", "семнадцатый",
       "восемнадцатый", "девятнадцатый"]
_OZ = {20: "двадцатый", 30: "тридцатый", 40: "сороковой", 50: "пятидесятый", 60: "шестидесятый", 70: "семидесятый",
       80: "восьмидесятый", 90: "девяностый"}


def kard(n):
    """Grundzahl als Wort (0–999): 54 → „пятьдесят четыре“."""
    if n == 0:
        return "ноль"
    teile = []
    if n >= 100:
        teile.append(_H[n // 100 * 100])
        n %= 100
    if n >= 20:
        teile.append(_Z[n // 10 * 10])
        n %= 10
    if n:
        teile.append(_E[n])
    return " ".join(teile)


def kard_formen(n):
    """Alle Schreibweisen einer Grundzahl: 1 = один/одна/одно/одну, 2 = два/две."""
    w = kard(n).split(" ")
    var = {"один": ["один", "одна", "одно", "одну"], "два": ["два", "две"]}.get(w[-1], [w[-1]])
    return [" ".join(w[:-1] + [v]) for v in var]


def zahlen(zahlen_liste, wert=None):
    """Tafel Zahlwort (und Ziffer) → Wert (wert: Funktion n → Text, ohne Angabe str)."""
    wert = wert or str
    t = {}
    for n in zahlen_liste:
        for f in kard_formen(n):
            t[f] = wert(n)
        t[str(n)] = wert(n)
    return t


def ordform(maennlich, fall):
    """Ordnungszahl aus der männlichen Grundform: fall = g (Genitiv), n (sächlich), p (Präpositiv)."""
    st = maennlich[:-2]
    if maennlich.endswith("ий"):
        return st + {"g": "ьего", "n": "ье", "p": "ьем"}[fall]
    return st + {"g": "ого", "n": "ое", "p": "ом"}[fall]


def ord_wort(n, fall="m"):
    """Ordnungszahl 1–99 als Wort; fall = m (männlich Nominativ), g, n, p."""
    if n < 20:
        w = [_OM[n - 1]]
    elif n % 10 == 0:
        w = [_OZ[n]]
    else:
        w = [_Z[n // 10 * 10], _OM[n % 10 - 1]]
    if fall != "m":
        w[-1] = ordform(w[-1], fall)
    return " ".join(w)


MONAT_DE = {"января": "Januar", "февраля": "Februar", "марта": "März", "апреля": "April", "мая": "Mai", "июня": "Juni",
            "июля": "Juli", "августа": "August", "сентября": "September", "октября": "Oktober", "ноября": "November",
            "декабря": "Dezember"}


def jahre(fall, ende, von=1900, bis=2030):
    """Jahreszahl als Wort + год-Form → Ziffern: две тысячи первого года → 2001."""
    t = {}
    for j in range(von, bis + 1):
        n = j % 100
        if n == 0:
            if j != 2000:
                continue
            wort = ordform("двухтысячный", fall) if fall != "m" else "двухтысячный"
        else:
            wort = ("две тысячи " if j >= 2000 else "тысяча девятьсот ") + ord_wort(n, fall)
        t[f"{wort} {ende}"] = str(j)
    return t


def seiten():
    """на + Seite: „на двадцать пятой (странице)“ → „auf Seite 25“."""
    t = {"на какой странице": "auf welcher Seite?", "на какой": "auf welcher Seite?"}
    for n in range(1, 100):
        w = ord_wort(n).split(" ")
        w[-1] = w[-1][:-2] + "ьей" if w[-1].endswith("ий") else w[-1][:-2] + "ой"
        t["на " + " ".join(w)] = t["на " + " ".join(w) + " странице"] = f"auf Seite {n}"
    return t


WOCHENTAG_DE = {"понедельник": "Montag", "вторник": "Dienstag", "среду": "Mittwoch", "четверг": "Donnerstag",
                "пятницу": "Freitag", "субботу": "Samstag", "воскресенье": "Sonntag"}


def regel(id, muster, titel, text, betont=False, gross=False, ueb=None, de=None):
    """betont: sucht im Text mit Betonungszeichen; gross: Groß-/Kleinschreibung zählt.
    ueb: schlichte deutsche Übersetzung der angetippten Stelle (steht groß oben in der Erklärung).
         Vorlage wie text; es gilt die erste Zeile, die übrig bleibt („?name:“ nur mit, „!name:“ nur ohne Gruppe).
         {de.name} übersetzt die Gruppe name über die Tafel de = {"name": {"вам": "Ihnen", …}} (Schlüssel ohne
         Betonung, klein, е statt ё). Ohne ueb steht oben die Übersetzung des ganzen Satzes, wenn der Baustein sie kennt.
         Nie Wort für Wort aneinanderreihen: lieber kein ueb als ein holpriges."""
    r = {"id": id, "muster": muster if betont else flach(muster), "titel": titel, "text": text}
    if ueb:
        r["ueb"] = ueb
    if de:
        r["de"] = {k: {flach(s).lower(): w for s, w in v.items()} for k, v in de.items()}
    if betont:
        r["betont"] = True
    if gross:
        r["gross"] = True
    regeln.append(r)


# ------------------------------------------------------------------ feste Wendungen
regel("skazhite", r"скажите,?\s+пожалуйста", "Sagen Sie bitte …",
      "Скажи́те ist die höfliche Befehlsform von сказа́ть (sagen). Mit пожа́луйста die übliche Einleitung einer Frage an Fremde.",
      ueb="Sagen Sie bitte")
regel("pozhaluysta", r"пожалуйста", "bitte / bitte schön",
      "пожа́луйста heißt „bitte“ (beim Bitten) und „bitte schön“ (als Antwort auf спаси́бо).\nGesprochen meist verkürzt: „paschálsta“.",
      ueb="bitte")
regel("ne_za_chto", r"не\s+за\s+что", "Keine Ursache",
      "Antwort auf спаси́бо, wörtlich „nicht wofür“. Betont wird das не: не́ за что.",
      ueb="Keine Ursache")
regel("spasibo_za", r"спасибо\s+за\s+(?<np>" + W + ")", "спаси́бо за + Akkusativ",
      "Danke für …: за steht hier mit dem Akkusativ.\nHier: {L}",
      ueb="Danke für {de.np}", de={"np": {"покупку": "den Einkauf"}})
regel("zdravstvuyte", r"здравствуйте", "Guten Tag (höflich)",
      "Höfliche Begrüßung – zu Fremden, Erwachsenen oder mehreren. Das erste в spricht man nicht: „sdrástwujtje“.\nZu Freunden und Kindern: Приве́т!",
      ueb="Guten Tag")
regel("do_svidaniya", r"до\s+свидания", "Auf Wiedersehen",
      "до + Genitiv: wörtlich „bis zum Wiedersehen“ (свида́ние → до свида́ния).",
      ueb="Auf Wiedersehen")
regel("wunsch_gen", wahl("всего доброго", "всего хорошего", "спокойной ночи", "приятного аппетита", "счастливого пути", "удачи"),
      "Wunsch im Genitiv",
      "Gemeint ist „(Ich wünsche) …“. Nach жела́ть (wünschen) steht der Genitiv – das Verb fällt weg, der Genitiv bleibt.",
      ueb="{de.0}",
      de={"0": {"всего доброго": "Alles Gute", "всего хорошего": "Alles Gute", "спокойной ночи": "Gute Nacht",
                "приятного аппетита": "Guten Appetit", "счастливого пути": "Gute Reise", "удачи": "Viel Glück"}})
regel("dobryj", r"(?:доброе\s+утро|добрый\s+(?:день|вечер))", "Gruß – Adjektiv passt sich an",
      "до́брый richtet sich nach dem Nomen: до́брое у́тро (у́тро ist sächlich), до́брый день / до́брый ве́чер (männlich).",
      ueb="{de.0}",
      de={"0": {"доброе утро": "Guten Morgen", "добрый день": "Guten Tag", "добрый вечер": "Guten Abend"}})
regel("izvinite", r"извините", "Entschuldigen Sie",
      "Höfliche Befehlsform von извини́ть (entschuldigen). Zu Freunden: Извини́!",
      ueb="Entschuldigen Sie")
# kak_zovut vor menya_zovut, sonst nimmt menya_zovut „вас зову́т“ aus „Как вас зову́т?“
regel("kak_zovut", r"как\s+(?<wen>вас|тебя|его|её|ее)\s+зовут", "Wie heißen Sie?",
      "Wörtlich etwa „Wie nennt man Sie?“: Die Person steht im Akkusativ – hier {wen} (вас = Sie, тебя́ = dich, его́ = ihn, её = sie).\n"
      "Antwort: Меня́ зову́т … – der Name im Nominativ: Меня́ зову́т А́ня.",
      ueb="{de.wen}",
      de={"wen": {"вас": "Wie heißen Sie?", "тебя": "Wie heißt du?", "его": "Wie heißt er?", "её": "Wie heißt sie?"}})
regel("menya_zovut", r"(?<wen>меня|его|её|ее|тебя|вас|нас)\s+зовут", "Ich heiße …",
      "Wörtlich „mich nennt man …“: меня́ ist der Akkusativ von я (его́ = ihn, её = sie), зову́т heißt „(sie) rufen“.\nDer Name danach steht im Nominativ: Меня́ зову́т А́ня – nicht А́ню.",
      ueb="{de.wen} …",
      de={"wen": {"меня": "Ich heiße", "его": "Er heißt", "её": "Sie heißt", "тебя": "Du heißt", "вас": "Sie heißen",
                  "нас": "Wir heißen"}})
regel("s_vas", r"с\s+вас", "Sie bekommen … / Das macht …",
      "So nennt die Kasse den Betrag: „Von Ihnen (bekomme ich) …“. с + Genitiv: вас ist der Genitiv von вы.",
      ueb="Das macht …")
regel("skolko_let", r"сколько\s+(?<wem>вам|тебе|ему|ей)\s+лет", "Wie alt …?",
      "Wörtlich etwa „Wie viele Jahre sind dir?“: Das Alter steht im Russischen mit dem Dativ der Person – hier {wem}.\nAntwort: Мне два́дцать лет = Ich bin 20.",
      ueb="{de.wem}",
      de={"wem": {"вам": "Wie alt sind Sie?", "тебе": "Wie alt bist du?", "ему": "Wie alt ist er?", "ей": "Wie alt ist sie?"}})
regel("skolko_stoit", r"сколько\s+(?<verb>стоит|стоят)", "Wie viel kostet …?",
      "сто́ить = kosten: сто́ит (eins), сто́ят (mehrere).\nVorsicht Betonung: стои́т (auf der zweiten Silbe) heißt „steht“.",
      ueb="Wie viel {de.verb} …?", de={"verb": {"стоит": "kostet", "стоят": "kosten"}})
regel("vo_skolko", r"во\s+сколько", "Um wie viel Uhr?",
      "Frage nach der Uhrzeit. Die Antwort steht mit в: в во́семь пятна́дцать (um 8:15).\nVor ско́лько sagt man во statt в.",
      ueb="Um wie viel Uhr?")
regel("po_schetu", r"какой\s+по\s+счёту", "Der Wievielte?",
      "Wörtlich „welcher nach der Zählung“. Darauf antwortet man mit einer Ordnungszahl: тре́тий (der dritte).",
      ueb="Der Wievielte?")
regel("u_pron", r"у\s+(?<wen>меня|тебя|него|неё|нее|нас|вас|них)(?:\s+(?<est>(?<ist>есть)|(?<nein>нет))(?:(?<=нет)\s+(?<np>" + ADJP + KEIN_NOMEN_ADV + W + "))?)?", "у + Genitiv = haben",
      "Russisch sagt „bei mir (ist) …“ statt „ich habe …“: у + Genitiv. {wen} ist der Genitiv des Personalpronomens (у меня́, у тебя́, у вас, у нас …).\n"
      "?est: есть = es gibt, also „haben“. Was man hat, steht im Nominativ: У меня́ есть су́мка. Mit нет („es gibt nicht“) steht das Fehlende im Genitiv: У меня́ нет ка́рты.\n"
      "?np: Das Fehlende ({np}) muss nach нет im Genitiv stehen: нет че́ка = kein Kassenbon, нет ка́рты = keine Karte, нет вре́мени = keine Zeit.\nHier: {L}",
      ueb="?nein:{de.wen} kein(e) …\n?ist:{de.wen} …\n!est:{de.wen}",
      de={"wen": {"меня": "Ich habe", "тебя": "Du hast", "него": "Er hat", "неё": "Sie hat", "нас": "Wir haben",
                 "вас": "Sie haben", "них": "Sie haben"}})
# falsche Antwort „Я пятидеся́тый разме́р“: nur das я wird erklärt, die Größe selbst erklärt ordnungszahl / adj_m
regel("ya_razmer", r"я(?=\s+(?:[\p{L}\d-]+\s+){1,3}размер)", "Größe: у меня́ …",
      "„Ich habe Größe …“ sagt man mit у + Genitiv: У меня́ пятидеся́тый разме́р. Mit я („ich bin Größe 50“) sagt man es nicht.")
regel("vsyo_v_poryadke", r"всё\s+в\s+порядке", "Alles in Ordnung",
      "в + Präpositiv: поря́док → в поря́дке (das о fällt in der Endung weg).",
      ueb="Alles in Ordnung")
regel("na_samom_dele", r"на\s+самом\s+деле", "на са́мом де́ле = in Wirklichkeit",
      "Feste Wendung: „in Wirklichkeit, tatsächlich“. на + Präpositiv: де́ло → на де́ле, са́мый → на са́мом.",
      ueb="in Wirklichkeit")
# Kleidung (Damen- und Herrenmode im GUM)
# Getrennt nach „zu groß“ und „zu klein“, damit das Beispiel immer zum angetippten Satz passt
regel("kurz_gross",
      r"(?<wem>мне|тебе|вам|ему|ей|нам|им)\s+(?<kurz>велик|велика|велико|(?<pl>велики))(?![\p{L}])",
      "zu groß (Kurzform + Dativ)",
      "вели́к = zu groß. Die Kurzform richtet sich nach dem Kleidungsstück: вели́к (m), велика́ (f), велико́ (n), велики́ (Plural).\n"
      "Wem es zu groß ist, steht im Dativ – hier {wem}: Пиджа́к мне вели́к = Das Sakko ist mir zu groß.\n"
      "Das Gegenteil: мал, мала́, мало́, малы́ = zu klein.",
      ueb="?pl:… sind {de.wem} zu groß\n… ist {de.wem} zu groß", de={"wem": DAT})
regel("kurz_klein",
      r"(?<wem>мне|тебе|вам|ему|ей|нам|им)\s+(?<kurz>мал|мала|мало|(?<pl>малы))(?![\p{L}])",
      "zu klein (Kurzform + Dativ)",
      "мал = zu klein. Die Kurzform richtet sich nach dem Kleidungsstück: мал (m), мала́ (f), мало́ (n), малы́ (Plural).\n"
      "Wem es zu klein ist, steht im Dativ – hier {wem}: Пла́тье мне мало́ = Das Kleid ist mir zu klein.\n"
      "Das Gegenteil: вели́к, велика́, велико́, велики́ = zu groß.",
      ueb="?pl:… sind {de.wem} zu klein\n… ist {de.wem} zu klein", de={"wem": DAT})
regel("idti_komu", r"(?<wem>мне|тебе|вам|ему|ей|нам|им)\s+(?:(?<ochen>очень)\s+|(?<ne>не)\s+)?(?<verb>идёт|идут)", "идти́ кому́ = jemandem stehen",
      "Bei Kleidung heißt идти́ „stehen, gut aussehen“: Вам о́чень идёт! = Das steht Ihnen sehr gut!\n"
      "Wem es steht, steht im Dativ: {wem}. Das Kleidungsstück ist Subjekt – bei mehreren иду́т: Вам иду́т э́ти брю́ки.",
      ueb="?ne:… {de.verb} {de.wem} nicht\n?ochen:… {de.verb} {de.wem} sehr gut\n… {de.verb} {de.wem} gut",
      de={"wem": {"мне": "mir", "тебе": "dir", "вам": "Ihnen", "ему": "ihm", "ей": "ihr", "нам": "uns", "им": "ihnen"},
          "verb": {"идёт": "steht", "идут": "stehen"}})
regel("nravitsya_ja", r"я\s+(?:очень\s+|тоже\s+|не\s+)?(?:нравится|нравятся)", "нра́виться = gefallen",
      "Wem etwas gefällt, steht im Dativ: Мне нра́вится = mir gefällt. я (Nominativ) passt hier nicht.\n"
      "Мне то́же нра́вится = Mir gefällt es auch.")
regel("nravitsya", r"(?<wem>мне|тебе|вам|ему|ей|нам|им)\s+(?:(?<ochen>очень)\s+|(?<tozhe>тоже)\s+|(?<ne>не)\s+)?(?<verb>нравится|нравятся|(?<past>понравился|понравилась|понравилось|понравились))",
      "нра́виться = gefallen",
      "Мне нра́вится … = mir gefällt …: Wem etwas gefällt, steht im Dativ ({wem}); die Sache ist das Subjekt im Nominativ.\n"
      "Darum Plural, wenn es mehrere sind: Мне нра́вится э́тот костю́м – Мне нра́вятся э́ти брю́ки.",
      ueb="?past:?ne:… {de.past} {de.wem} nicht gefallen\n?past:?tozhe:… {de.past} {de.wem} auch gefallen\n"
          "?past:?ochen:… {de.past} {de.wem} sehr gefallen\n?past:… {de.past} {de.wem} gefallen\n"
          "?ne:… {de.verb} {de.wem} nicht\n?tozhe:… {de.verb} {de.wem} auch\n?ochen:… {de.verb} {de.wem} sehr\n"
          "… {de.verb} {de.wem}",
      de={"wem": DAT, "verb": {"нравится": "gefällt", "нравятся": "gefallen"},
          "past": {"понравился": "hat", "понравилась": "hat", "понравилось": "hat", "понравились": "haben"}})
regel("kak_raz", r"как\s+раз", "как раз = genau richtig",
      "как раз heißt „genau, gerade richtig“. Bei Kleidung: Он мне как раз = Er passt mir genau.",
      ueb="genau richtig")
regel("na_zdorove", r"на\s+здоровье", "на здоро́вье – Wohl bekomm’s",
      "Fester Wunsch, wörtlich „zur Gesundheit“: nach dem Essen als Antwort auf спаси́бо, beim Einkauf: Носи́те на здоро́вье! = Tragen Sie es gesund (viel Freude damit)!\n"
      "Beim Niesen sagt man dagegen Будь здоро́в! / Бу́дьте здоро́вы!",
      ueb="Gern geschehen – viel Freude damit")

# Kleidung, zweiter Teil (Dezember 2026: Wer ist das? / Einkleiden / Umtausch / Maßatelier) – vor den allgemeinen Präpositionsregeln
regel("na_ney_nom", r"на\s+(?:(?<ney>ней)|(?<nem>нем)|(?<mne>мне)|(?<andere>тебе|нас|вас|них))(?=\s+(?:[\p{L}]+(?:ый|ий|ой|ая|яя|ое|ее|ые|ие)|пальто|брюки|платье|шапка|куртка|костюм|шарф|юбка|очки)(?![\p{L}]))",
      "На ней / на нём / на мне = sie / er / ich trägt",
      "Bei Kleidung heißt „на + Person“: die Person hat es an. Das Kleidungsstück steht danach im Nominativ: На ней си́нее пальто́ = Sie trägt einen blauen Mantel (wörtlich: an ihr ist ein blauer Mantel).\n"
      "?ney: ней = „sie“ nach на (она́ bekommt nach einer Präposition ein н-: на ней, у неё, с ней).\n"
      "?nem: нём = „er“ nach на (он bekommt nach einer Präposition ein н-: на нём, у него́, с ним).\n"
      "?mne: на мне = „an mir“: Да, э́то я! На мне си́нее пальто́ = Das bin ich! Ich trage einen blauen Mantel.\n"
      "?andere: {andere} ist der Präpositiv des Pronomens (на тебе́ = an dir, на нас / на вас = an uns / an euch, на них = an ihnen).\n"
      "Ohne Kleidung bedeutet на ней einfach „auf / an ihr“ (wo?): Что на ней? = Was ist darauf?",
      ueb="?ney:Sie trägt …\n?nem:Er trägt …\n?mne:Ich trage …\n?andere:{de.andere}",
      de={"andere": {"тебе": "Du trägst …", "нас": "Wir tragen …", "вас": "Sie tragen …", "них": "Sie tragen …"}})
regel("v_kleidung",
      rf"(?:в|(?<vo>во))\s+(?<np>{ADJP2}(?:(?<unv>пальто)|{KLEID_P}))(?:(?:,\s*|\s+и\s+)(?<np2>{ADJP2}{KLEID_P}))*(?![\p{{L}}-])",
      "в + Kleidung = trägt …",
      "в + Präpositiv sagt bei Kleidung, was jemand anhat: в кра́сном пла́тье = im roten Kleid, also „mit einem roten Kleid bekleidet“. Das ist keine Ortsangabe wie в Москве́.\n"
      "Die Endungen sind die des Präpositivs: männlich und sächlich -ом/-ем, weiblich -ой/-ей, Plural -ых/-их (в чёрных ту́флях, в се́рых брю́ках).\n"
      "?unv: пальто́ (wie кино́, метро́) ändert sich nie: в пальто́, в си́нем пальто́.\n"
      "?np2: Nach и gilt dieselbe Form (der Präpositiv), das в wird nicht wiederholt: в кра́сном пла́тье и чёрных ту́флях = im roten Kleid und in schwarzen Schuhen.\n"
      "?vo: во statt в: Das nächste Wort beginnt mit в/ф + Konsonant.\n"
      "Mit с + Instrumental kommt ein Merkmal dazu: в се́ром костю́ме с кра́сным га́лстуком = im grauen Anzug mit roter Krawatte.\nHier: {L}")
regel("lage_von", r"(?<seite>слева|справа)\s+от\s+(?<np>" + ADJP + KEIN_NOMEN_ADV + W + ")",
      "сле́ва / спра́ва от + Genitiv = links / rechts von …",
      "сле́ва от … = links von …, спра́ва от … = rechts von …. Nach от steht der Genitiv: сле́ва от вас = links von Ihnen, спра́ва от меня́ = rechts von mir.\n"
      "Das Nomen darf wegfallen, die Adjektiv-Endung verrät das Geschlecht: сле́ва от си́него (пла́тья) = links vom blauen (Kleid): -ого/-его = männlich oder sächlich, "
      "-ой/-ей = weiblich (спра́ва от чёрной ю́бки), -ых/-их = Plural (спра́ва от си́них брю́к).\nHier: {L}",
      ueb="{de.seite} {de.np}",
      de={"seite": {"слева": "links", "справа": "rechts"},
          "np": {"вас": "von Ihnen", "меня": "von mir", "тебя": "von dir", "нас": "von uns", "колбасы": "von der Wurst",
                 "ветчины": "vom Schinken", "синего": "vom blauen", "красного": "vom roten", "красной": "von der roten",
                 "чёрной": "von der schwarzen", "чёрных": "von den schwarzen", "синих": "von den blauen"}})
regel("k_sozhaleniyu", r"к\s+сожалению", "К сожале́нию = leider",
      "Feste Wendung, wörtlich „zum Bedauern“ (сожале́ние = das Bedauern, к + Dativ). Sie steht meist am Satzanfang: К сожале́нию, у меня́ нет че́ка = Leider habe ich keinen Kassenbon.\n"
      "Hier geht es nicht um „zu jemandem hin“.",
      ueb="Leider")
regel("na_mass", r"(?:(?<komp>короче|длиннее|шире|теплее)\s+)?на(?=\s+" + ZAHLEN + ZAHL + r"\s+(?:сантиметр|сантиметра|сантиметров|миллиметр|миллиметра|миллиметров|метр|метра|метров|размер|размера|размеров))",
      "на + Zahl + Maß = um …",
      "на + Akkusativ nennt den Unterschied, „um wie viel?“: коро́че на пять сантиме́тров = um fünf Zentimeter kürzer; опа́здывает на пять мину́т = hat fünf Minuten Verspätung. Das ist keine Bewegung („wohin?“).\n"
      "?komp: {komp} ist ein Komparativ (kürzer, länger, breiter, wärmer): Er ändert sich nie, egal ob das Ding männlich, weiblich, sächlich oder Plural ist.\n"
      "Das Maß nach der Zahl richtet sich nach der Zahl: 1 сантиме́тр, 2–4 сантиме́тра, ab 5 сантиме́тров (на два́дцать оди́н сантиме́тр, на два́дцать два сантиме́тра).")
regel("komparativ", wahl("короче", "длиннее", "шире", "теплее", "холоднее", "полезнее", "калорийнее", "важнее"), "Komparativ: … -er",
      "коро́че = kürzer, длинне́е = länger, ши́ре = breiter, тепле́е = wärmer, холодне́е = kälter, поле́знее = gesünder, важне́е = wichtiger. Der Komparativ ändert sich nie – kein Geschlecht, kein Fall, kein Plural: Рукава́ коро́че, ю́бка коро́че, брю́ки коро́че.\n"
      "Wie viel kürzer? на + Zahl + Maß: коро́че на два сантиме́тра. Vergleich mit „als“: коро́че, чем … (Компо́т холодне́е, чем чай) oder ohne чем mit dem Genitiv: холодне́е зимы́ = kälter als der Winter.",
      ueb="{de.0}", de={"0": {"короче": "kürzer", "длиннее": "länger", "шире": "breiter, weiter", "теплее": "wärmer", "холоднее": "kälter", "полезнее": "gesünder", "калорийнее": "kalorienreicher", "важнее": "wichtiger"}})
regel("na_wochentag", rf"на\s+(?<np>{WOCHENTAG})", "на + Wochentag = für (nicht „am“)",
      "на + Akkusativ plant einen Tag ein, „für Freitag“: Запиши́те меня́ на пя́тницу = Schreiben Sie mich für Freitag ein. Auch: Билет на пя́тницу.\n"
      "Wenn etwas an dem Tag geschieht („wann?“), sagt man в + Akkusativ ohne на: в пя́тницу = am Freitag. Darum: Я приду́ в пя́тницу (nicht на пя́тницу).",
      ueb="für {de.np}", de={"np": WOCHENTAG_DE})
regel("nuzhen_dat", r"(?<wem>мне|тебе|ему|ей|нам|вам|им)\s+(?:(?<esche>ещё|еще)\s+)?(?<n>нужен|нужна|нужно|нужны)",
      "Мне ну́жен … = ich brauche …",
      "Wörtlich „mir ist … nötig“: Wer etwas braucht, steht im Dativ: мне = mir, тебе́ = dir, ему́ = ihm, ей = ihr, нам = uns, вам = Ihnen, им = ihnen (hier: {wem}).\n"
      "Das Gebrauchte ist das Subjekt (Nominativ) und bestimmt die Form: ну́жен (männlich), нужна́ (weiblich), ну́жно (sächlich), нужны́ (Plural).\n"
      "Bei mehreren Dingen steht der Plural: Ему́ нужны́ костю́м и га́лстук = Er braucht einen Anzug und eine Krawatte. Bei „oder“ bleibt es beim Singular: Ему́ ну́жен сви́тер и́ли руба́шка.",
      ueb="?esche:{de.wem} noch …\n{de.wem} …",
      de={"wem": {"мне": "Ich brauche", "тебе": "Du brauchst", "ему": "Er braucht", "ей": "Sie braucht", "нам": "Wir brauchen",
                  "вам": "Sie brauchen", "им": "Sie brauchen"}})
regel("pogoda_prad", r"(?:на\s+(?<ort>[\p{L}-]+)\s+)?(?:(?<ochen>очень)\s+)?(?<w>холодно|тепло|жарко|прохладно)(?![\p{L}])",
      "хо́лодно / тепло́ = kalt / warm (ohne „es ist“)",
      "Wetter und Temperatur sagt man mit einem Wort auf -о, ohne Subjekt und ohne „ist“: хо́лодно = es ist kalt, тепло́ = es ist warm, жа́рко = es ist heiß.\n"
      "?ort: на + Präpositiv: wo? – на у́лице = draußen (wörtlich „auf der Straße“), на да́че = auf der Datscha.\n"
      "Wem kalt oder warm ist, steht im Dativ: Мне хо́лодно = Mir ist kalt.",
      ueb="?ort:?ochen:{de.ort} ist es sehr {de.w}\n?ort:{de.ort} ist es {de.w}\n!ort:?ochen:sehr {de.w}\n!ort:{de.w}",
      de={"ort": {"улице": "Draußen", "даче": "Auf der Datscha"},
          "w": {"холодно": "kalt", "тепло": "warm", "жарко": "heiß", "прохладно": "kühl"}})
# vor imperativ und daite_komu: „lassen“ und „links / rechts gehen“ (Durchsagen der Metro)
regel("daite_vyyti", r"(?:дайте|дай)\s+пассажирам\s+выйти", "дать + Dativ + Infinitiv = lassen",
      "дать heißt „geben“ – mit Dativ (wem?) und Infinitiv aber „jemanden etwas tun lassen“: Да́йте пассажи́рам вы́йти = Lassen Sie die Fahrgäste aussteigen.",
      ueb="Lassen Sie die Fahrgäste aussteigen")
regel("prohodite_seite", r"проходите\s+(?<wo>слева|справа)", "Befehlsform (Imperativ)",
      "проходи́ть = durchgehen, vorbeigehen. Mit -те: höflich (Sie) oder an mehrere. сле́ва = links, спра́ва = rechts.",
      ueb="Gehen Sie {de.wo}", de={"wo": {"слева": "links", "справа": "rechts"}})
regel("daite_komu", r"(?<imp>дайте|дай)\s+(?<wem>ему|ей|мне|нам|им|вам|тебе)", "Да́йте + Dativ = geben Sie jemandem …",
      "дать = geben. Wem? steht im Dativ: {wem} (ему́ = ihm, ей = ihr, мне = mir, нам = uns, им = ihnen, вам = Ihnen). Das Gegebene steht im Akkusativ: Да́йте ему́ су́мку = Geben Sie ihm die Tasche.\n"
      "Да́йте ist die höfliche Befehlsform, дай die an eine Person, die man duzt.",
      ueb="{de.imp} {de.wem} …", de={"wem": DAT, "imp": {"дайте": "Geben Sie", "дай": "Gib"}})
regel("imperativ_kleidung",
      r"(?:(?<nad>наденьте|надень)(?:\s+на\s+(?<ziel>манекен|нее|него))?|(?<vesh>повесьте|повесь)|(?<lege>положите|положи)|(?<stell>поставьте|поставь)"
      r"|(?<sdel>сделайте|сделай)|(?<vern>верните|верни)(?:\s+(?:(?<wem>мне|ему|ей|нам|им|тебе)|(?<falsch>меня|тебя|нас)))?|(?<obm>обменяйте|обменяй)|(?<naid>найдите|найди))",
      "Befehlsform (Imperativ)",
      "Die höfliche Bitte (Sie, oder an mehrere) endet auf -те: Наде́ньте!, Найди́те!, Пове́сьте! Ohne -те bittet man jemanden, den man duzt. Mit пожа́луйста wird es freundlich.\n"
      "?nad: наде́ть = anziehen (vollendet): Man zieht ein Kleidungsstück (Akkusativ) auf jemanden / etwas (на + Akkusativ) an: Наде́ньте пла́тье на манеке́н = Ziehen Sie der Puppe das Kleid an. "
      "оде́ть heißt dagegen „jemanden ankleiden“: Оде́ньте манеке́н = Kleiden Sie die Puppe an.\n"
      "?ziel: на манеке́н = der Puppe an, auf die Puppe (на + Akkusativ: wohin?). манеке́н ist ein Ding, darum sieht der Akkusativ wie der Nominativ aus.\n"
      "?vesh: пове́сить = aufhängen. Wohin? → на + Akkusativ: Пове́сьте пальто́ на ве́шалку. Danach heißt es wo? → Präpositiv: Пальто́ виси́т на ве́шалке.\n"
      "?lege: положи́ть = (hin)legen. Wohin? → на / в + Akkusativ: Положи́те руба́шку в я́щик. Danach: Руба́шка лежи́т в я́щике (wo? → Präpositiv).\n"
      "?stell: поста́вить = (hin)stellen. Wohin? → на + Akkusativ: Поста́вьте боти́нки на по́лку для о́буви. Danach: Боти́нки стоя́т на по́лке (wo? → Präpositiv).\n"
      "?sdel: сде́лать = machen: Сде́лайте брю́ки коро́че = Machen Sie die Hose kürzer. Danach steht der Komparativ, bei Maßen mit на: коро́че на два сантиме́тра.\n"
      "?vern: верну́ть = zurückgeben. Wem? Dativ, was? Akkusativ: Верни́те мне де́ньги = Geben Sie mir das Geld zurück.\n"
      "?falsch: Nach верни́те steht die Person im Dativ: мне (nicht {falsch}). меня́ ist Akkusativ oder Genitiv und würde „mich“ heißen.\n"
      "?obm: обменя́ть = umtauschen (vollendet): Обменя́йте, пожа́луйста! Mit на + Akkusativ sagt man, wogegen: Обменя́йте на кра́сное.\n"
      "?naid: найти́ = finden: Найди́те же́нщину в кра́сном пла́тье. Bei Frauen wird -а zu -у (же́нщина → же́нщину), bei Männern auf -а ebenso (мужчи́на → мужчи́ну).",
      ueb="?nad:?ziel:{de.nad} {de.ziel} … an\n?nad:{de.nad} … an\n?vesh:{de.vesh} … auf\n?lege:{de.lege} … hin\n"
          "?stell:{de.stell} … hin\n?sdel:{de.sdel} …\n?vern:?wem:{de.vern} {de.wem} … zurück\n"
          "?vern:!wem:!falsch:{de.vern} … zurück\n?obm:{de.obm} … um\n?naid:{de.naid} …",
      de={"nad": {"наденьте": "Ziehen Sie", "надень": "Zieh"},
          "ziel": {"манекен": "der Puppe", "нее": "ihr", "него": "ihm"},
          "vesh": {"повесьте": "Hängen Sie", "повесь": "Häng"},
          "lege": {"положите": "Legen Sie", "положи": "Leg"},
          "stell": {"поставьте": "Stellen Sie", "поставь": "Stell"},
          "sdel": {"сделайте": "Machen Sie", "сделай": "Mach"},
          "vern": {"верните": "Geben Sie", "верни": "Gib"},
          "wem": DAT,
          "obm": {"обменяйте": "Tauschen Sie", "обменяй": "Tausch"},
          "naid": {"найдите": "Finden Sie", "найди": "Finde"}})

# ------------------------------------------------------------------ Zeitangaben
MONAT_N = wahl("январь", "февраль", "март", "апрель", "май", "июнь", "июль", "август", "сентябрь", "октябрь",
                "ноябрь", "декабрь")
regel("na_kakoe_chislo", r"на\s+какое\s+число", "На како́е число́? – für welches Datum?",
      "на + Akkusativ: für welches Datum? число́ ist sächlich, darum ist der Akkusativ gleich dem Nominativ: на како́е число́.\n"
      "Antwort ebenso mit на + Akkusativ: на пя́тое ма́я = für den 5. Mai.",
      ueb="Für welches Datum?")
regel("datum_na_gen", rf"на\s+(?:(?:двадцать|тридцать)\s+)?{ORD_G}\s+{MONAT_G}", "на + Datum (Akkusativ)",
      "Für welches Datum? на + Akkusativ – beim Datum gleich dem Nominativ: на пя́тое ма́я = für den 5. Mai.\n"
      "Die Genitivform пя́того ма́я heißt „am 5. Mai“ und steht ohne на.")
regel("datum_monat_nom", rf"(?:(?:двадцать|тридцать)\s+)?{ORD_N}\s+{MONAT_N}", "Datum: Monat im Genitiv",
      "Beim Datum steht der Monat im Genitiv: пя́тое ма́я, двена́дцатое ма́рта – wörtlich „das fünfte des Mai“.\n"
      "Der Nominativ (май, март) passt hier nicht.")
regel("datum_kardinal", rf"(?:{ZAHLWORT}\s+)*{ZAHLWORT}\s+{MONAT_G}", "Datum: Ordnungszahl",
      "Den Tag sagt man als sächliche Ordnungszahl (mitgedacht: число́): двена́дцатое ма́рта = der 12. März, пя́тое ма́я = der 5. Mai.\n"
      "Eine Grundzahl (двена́дцать, пять) passt hier nicht – die Zahlregel mit dem Genitiv Plural gilt nur beim Zählen.")
regel("datum", rf"(?:(?<na>на)\s+)?(?:(?<tagn>(?:(?:двадцать|тридцать)\s+)?{ORD_N})|(?<tagg>(?:(?:двадцать|тридцать)\s+)?{ORD_G}))\s+(?<monat>{MONAT_G})",
      "Datum",
      "Der Tag ist eine sächliche Ordnungszahl (mitgedacht: число́, das Datum), der Monat steht im Genitiv: пя́тое ма́я = der 5. Mai, wörtlich „das fünfte des Mai“.\n"
      "?na: на + Akkusativ: für welches Datum? на пя́тое ма́я = für den 5. Mai.\n"
      "?tagg: Hier steht die Ordnungszahl im Genitiv – so sagt man „am …“: пя́того ма́я = am 5. Mai; so auch im Geburtsdatum.",
      ueb="?na:?tagn:für den {de.tagn} {de.monat}\n!na:?tagn:der {de.tagn} {de.monat}\n!na:?tagg:am {de.tagg} {de.monat}",
      de={"tagn": {ord_wort(n, "n"): f"{n}." for n in range(1, 32)},
          "tagg": {ord_wort(n, "g"): f"{n}." for n in range(1, 32)},
          "monat": MONAT_DE})
regel("jahr", rf"(?:{ZAHL}\s+)*{ORD_G}\s+года", "Jahr im Genitiv",
      "„des Jahres …“: Nur die letzte Zahl ist eine Ordnungszahl im Genitiv, davor stehen Grundzahlen.\n"
      "две ты́сячи пе́рвого го́да = (des Jahres) 2001, ты́сяча девятьсо́т девяно́стого го́да = 1990.",
      ueb="{de.0}", de={"0": jahre("g", "года")})
regel("jahr_nom", rf"(?:{ZAHL}\s+)*{ORD_NOM}\s+год", "Jahreszahl",
      "Bei Jahreszahlen ist nur die letzte Zahl eine Ordnungszahl: две ты́сячи пе́рвый год = das Jahr 2001.\n"
      "Hinter einem Datum steht das Jahr aber im Genitiv: пя́тое ма́я две ты́сячи пе́рвого го́да = der 5. Mai 2001.",
      ueb="das Jahr {de.0}", de={"0": jahre("m", "год")})
regel("jahr_p", rf"(?:в|во)\s+(?:{ZAHL}\s+)*{ORD_P}\s+году", "в + Jahr (Präpositiv)",
      "Im Jahr …: в + Präpositiv, nur die letzte Zahl wird gebeugt, год wird zu году́: в две ты́сячи пе́рвом году́ = im Jahr 2001.",
      ueb="im Jahr {de.0}", de={"0": {"в " + k: v for k, v in jahre("p", "году").items()}})
# Jahreszahlen in Ziffern (Geschichtsstunde): gelesen wie oben, nur die letzte Zahl gebeugt
regel("jahr_p_ziffern", r"(?:в|во)\s+(?<j>\d{3,4})\s+году", "в + Jahr (Präpositiv)",
      "Im Jahr …: в + Präpositiv, год wird zu году́. Beim Lesen wird nur die letzte Zahl als Ordnungszahl gebeugt, "
      "davor stehen Grundzahlen – z. B. в 1924 году́ = в ты́сяча девятьсо́т два́дцать четвёртом году́ = im Jahr 1924.",
      ueb="im Jahr {j}")
regel("jahre_p_ziffern", r"(?:в|во)\s+(?<j>\d{3,4})(?:-х|\s+и\s+(?<j2>\d{3,4}))\s+годах", "в + Jahre (Präpositiv Plural)",
      "In den Jahren …: в + Präpositiv Plural, год wird zu года́х: в 1937 и 1938 года́х = in den Jahren 1937 und 1938. "
      "Bei Jahrzehnten hängt man -х an die Zahl: в 1560-х года́х = in den 1560er Jahren.",
      ueb="?j2:in den Jahren {j} und {j2}\nin den {j}er Jahren")
regel("datum_jahr", r"(?<d>\d{1,2})\s+(?<m>января|февраля|марта|апреля|мая|июня|июля|августа|сентября|октября|ноября|декабря)\s+(?<j>\d{3,4})\s+года",
      "Datum mit Jahr",
      "Den Tag liest man als Ordnungszahl, Monat und Jahr stehen im Genitiv. „Am …“ steht ohne Präposition, auch der Tag im Genitiv: "
      "24 ию́ня 1945 го́да = два́дцать четвёртого ию́ня ты́сяча девятьсо́т со́рок пя́того го́да = am 24. Juni 1945.",
      ueb="am {d}. {de.m} {j}", de={"m": MONAT_DE})
# hh = Stunde (20–24 als „два́дцать оди́н“ usw. zusammen), mm = Minuten
regel("uhrzeit", rf"(?:в|во)\s+(?<hh>(?:двадцать\s+(?:один|два|три|четыре)|{ZAHL}))(?<mm>(?:\s+{ZAHL})*)(?:\s+(?<h>час|часа|часов))?(?!\s+(?:конец|сторону|раз|день|год|класс|вагон|билет|чемодан|место))", "в + Uhrzeit",
      "в + Uhrzeit = um … Uhr: в во́семь пятна́дцать = um 8:15.\n"
      "?h: Nach der Zahl: 1 час (um 1 Uhr sagt man nur в час), 2–4 часа́, 5–20 часо́в (21 час, 22 часа́): в пять часо́в.",
      ueb="?h:!mm:um {de.hh} Uhr\n?mm:um {de.hh}:{de.mm} Uhr\num {de.hh} Uhr",
      de={"hh": zahlen(range(0, 25)),
          "mm": {**zahlen(range(1, 60), lambda n: f"{n:02d}"), "ноль": "00",
                 **{f"ноль {w}": f"0{n}" for n in range(1, 10) for w in kard_formen(n)}}})
regel("dauer", rf"(?<prae>(?<na>на)|(?<cherez>через))\s+(?<zahl>(?<eins>{ZAHL1}|1(?!\d))(?=\s+(?:минуту|минуты|минут|час|часа|часов|день|дня|дней|неделю|недели|недель|месяц|месяца|месяцев))|{ZAHLEN}{ZAHL})\s+(?<e>(?<em>(?<e1>минуту|час)|минуты|минут|часа|часов)|(?<ed>(?<d1>день|неделю|месяц)|дня|дней|недели|недель|месяца|месяцев))",
      "на / че́рез + Zeitspanne (Akkusativ)",
      "?na: на + Zahl: um/für diese Zeit – опа́здывает на два́дцать мину́т = hat 20 Minuten Verspätung, рейс заде́рживается на два часа́ = der Flug hat zwei Stunden Verspätung. Eine Uhrzeit dagegen steht mit в: в два часа́ = um zwei Uhr. Bei Terminzetteln und Karten heißt на „für“: тало́н на де́сять часо́в = Termin für zehn Uhr.\n"
      "?cherez: че́рез + Zahl: in dieser Zeit – че́рез шесть дней = in sechs Tagen.\n"
      "Nach der Zahl gilt die Zahlregel: 1 мину́ту / день, 2–4 мину́ты / дня, 5–20 мину́т / дней (21 мину́ту, 22 мину́ты, 25 мину́т).",
      ueb="?na:?eins:?e1:um 1 {de.e1}\n?na:!eins:?em:um {de.zahl} {de.e}\n?cherez:?eins:?e1:in 1 {de.e1}\n"
          "?cherez:?eins:?d1:in 1 {de.d1}\n?cherez:!eins:in {de.zahl} {de.e}",
      de={"zahl": zahlen(range(1, 100)),
          "e": {"минуту": "Minuten", "минуты": "Minuten", "минут": "Minuten", "час": "Stunden", "часа": "Stunden",
                "часов": "Stunden", "день": "Tagen", "дня": "Tagen", "дней": "Tagen", "неделю": "Wochen", "недели": "Wochen",
                "недель": "Wochen", "месяц": "Monaten", "месяца": "Monaten", "месяцев": "Monaten"},
          "e1": {"минуту": "Minute", "час": "Stunde"}, "d1": {"день": "Tag", "неделю": "Woche", "месяц": "Monat"}})
regel("alter", rf"(?<wem>мне|тебе|ему|ей|нам|вам|им)\s+(?<zahl>{ZAHLEN}{ZAHL})\s+(?<j>год|года|лет)", "Alter: Dativ + Zahl",
      "Das Alter steht mit dem Dativ der Person – hier {wem}: мне = mir, тебе́ = dir, ему́ = ihm (er), ей = ihr (sie), им = ihnen.\n"
      "Nach der Zahl: 1 год, 2–4 го́да, 5–20 лет (21 год, 22 го́да, 25 лет).",
      ueb="{de.wem} {de.zahl} alt",
      de={"wem": {"мне": "Ich bin", "тебе": "Du bist", "ему": "Er ist", "ей": "Sie ist", "нам": "Wir sind", "вам": "Sie sind",
                  "им": "Sie sind"},
          "zahl": zahlen(range(1, 100), lambda n: "1 Jahr" if n == 1 else f"{n} Jahre")})
regel("alter_ja", rf"я\s+(?:{ZAHLEN}{ZAHL})\s+(?:год|года|лет)", "Alter: Dativ, nicht я",
      "Das Alter steht mit dem Dativ der Person: Мне во́семь лет = Ich bin acht (wörtlich „mir sind acht Jahre“). я (Nominativ) passt hier nicht.\n"
      "Nach der Zahl: 1 год, 2–4 го́да, 5–20 лет (21 год, 22 го́да, 25 лет).")

# ------------------------------------------------------------------ Präpositionen – Sonderfälle
# auch falsche Antworten (с пе́рвого путя́, с шесто́й путь) – sonst bestätigt s_gen/s_instr die falsche Form
regel("put", rf"(?<prae>с|со|на|по)\s+(?<np>(?:{ADJ}\s+)?(?:пути|путя|путь))", "путь – unregelmäßig",
      "путь (Gleis, Weg) ist männlich, wird aber wie ein weibliches Wort auf -ь gebeugt: Genitiv, Dativ, Präpositiv = пути́ – nicht путя́.\n"
      "с + Genitiv = von … ab: с четвёртого пути́ = von Gleis 4 (nicht с четвёртый путь). на + Präpositiv = auf (wo?): на пе́рвом пути́ = auf Gleis 1.\n"
      "Wohin? на + Akkusativ, gleich dem Nominativ: прибыва́ет на второ́й путь.\n"
      "Die Ordnungszahl davor ist ein Adjektiv: Genitiv -ого/-его (gesprochen -ово/-ево), Präpositiv -ом/-ем.\n"
      "Hier: {L}")
regel("na_transport", r"на\s+(?:(?<unv>метро|такси)|(?<np>автобусе|машине|поезде|трамвае|троллейбусе|велосипеде|самолете|электричке))(?![\p{L}])",
      "на + Verkehrsmittel = mit dem …",
      "Womit fährt man? на + Präpositiv: на авто́бусе, на маши́не, на по́езде = mit dem Bus, dem Auto, dem Zug.\n"
      "?unv: {unv} wird nie gebeugt: на метро́, на такси́.\n"
      "Hier: {L}",
      ueb="?unv:{de.unv}\n?np:{de.np}",
      de={"unv": {"метро": "mit der U-Bahn", "такси": "mit dem Taxi"},
          "np": {"автобусе": "mit dem Bus", "машине": "mit dem Auto", "поезде": "mit dem Zug", "трамвае": "mit der Straßenbahn",
                 "троллейбусе": "mit dem Oberleitungsbus", "велосипеде": "mit dem Fahrrad", "самолете": "mit dem Flugzeug",
                 "электричке": "mit dem Vorortzug"}})
regel("unveraenderlich", rf"(?<prae>в|во|на|из|до|с|со|у|к|по|без|для|о)\s+(?<np>{UNVERAENDERLICH})", "Wort ändert sich nie",
      "{np} ist ein Fremdwort (oder ein fremder Name) auf Vokal und wird nicht gebeugt: Die Form bleibt in allen Fällen gleich (в Со́чи = in Sotschi und nach Sotschi, в кафе́, без меню́).\n"
      "Welcher Fall gemeint ist, zeigt nur die Präposition oder das Verb.")
regel("more_pole", r"(?<prae>в|на)\s+(?<np>море|поле)", "{np}: wo? und wohin? gleich",
      "{np} ist sächlich und endet auf -е: Akkusativ (wohin?) und Präpositiv (wo?) sehen gleich aus.\n"
      "е́хать на мо́ре = ans Meer fahren (wohin?), отдыха́ть на мо́ре = sich am Meer erholen (wo?). Welche Frage gemeint ist, zeigt das Verb.",
      ueb="{de.0}",
      de={"0": {"на море": "am Meer / ans Meer", "в море": "im Meer / ins Meer", "на поле": "auf dem Feld / aufs Feld",
                "в поле": "auf dem Feld / aufs Feld"}})

regel("v_gosti", r"(?:в|на)\s+гости", "в го́сти – zu Besuch",
      "идти́ / прийти́ в го́сти = zu Besuch gehen/kommen (wohin?). го́сти ist hier eine alte Akkusativform (sie sieht aus wie der Nominativ Plural von гость).\n"
      "Wo? → в гостя́х (zu Besuch sein).",
      ueb="zu Besuch")
regel("raz_v", r"(?:раз|раза)\s+в\s+(?<np>неделю|месяц|год|день)", "раз в неде́лю = einmal pro Woche",
      "в + Akkusativ gibt hier die Häufigkeit an: раз в неде́лю = einmal pro Woche, два ра́за в ме́сяц = zweimal im Monat.\n"
      "Nach два, три, четы́ре heißt es ра́за (Genitiv Singular), nach пять раз.",
      ueb="… mal pro {de.np}", de={"np": {"неделю": "Woche", "месяц": "Monat", "год": "Jahr", "день": "Tag"}})
regel("na_tu_bedu", r"на\s+ту\s+беду", "На ту беду́ – zum Unglück",
      "Feste Wendung aus der Fabel: „ausgerechnet da, zu diesem Unglück“. на + Akkusativ: беда́ → на беду́, та → ту.\n"
      "Hier geht es nicht um „wohin?“.",
      ueb="zum Unglück")
regel("na_klyuch", r"на\s+ключ", "закры́т на ключ – abgeschlossen",
      "на ключ = mit dem Schlüssel (abgeschlossen): Дверь закры́та на ключ. Feste Wendung mit на + Akkusativ.",
      ueb="mit dem Schlüssel")
regel("na_stranice", rf"на\s+(?<zahl>(?:{ZAHL}\s+)+)?(?!(?:ней|мной|тобой|собой)(?![\p{{L}}]))[\p{{L}}]+(?:ой|ей)(?:\s+странице|(?=\s*[.!?,]))",
      "на + Seite (Präpositiv)",
      "Auf welcher Seite? на + Präpositiv: на како́й страни́це?, на два́дцать пя́той (страни́це) = auf Seite 25. страни́ца ist weiblich, darum -ой.\n"
      "?zahl: Nur die letzte Zahl ist eine Ordnungszahl, davor stehen Grundzahlen. Das Wort страни́ца darf wegfallen.",
      ueb="{de.0}", de={"0": seiten()})
regel("v_den", r"(?:в|во)\s+(?<np>(?:какой|этот|тот|один|следующий|первый|последний)\s+день)", "в + Akkusativ: wann?",
      "в mit dem Akkusativ gibt auch die Zeit an: в како́й день? = an welchem Tag?, в э́тот день = an diesem Tag.",
      ueb="{de.np}",
      de={"np": {"какой день": "an welchem Tag", "этот день": "an diesem Tag", "тот день": "an jenem Tag",
                 "один день": "an einem Tag", "следующий день": "am nächsten Tag", "первый день": "am ersten Tag",
                 "последний день": "am letzten Tag"}})

VO = "\n?vo: во statt в: Das nächste Wort beginnt mit в/ф + Konsonant (во Владивосто́к, во Фра́нкфурте, во второ́м, во дворе́)."
regel("kakom", r"(?<prae>в|во|на)\s+каком(?:\s+(?:мы|вы|он|она|оно|они|ты|я))?\s+(?<np>[\p{L}]+(?:е|и))", "{prae} како́м …? – wo?",
      "Frage nach dem Ort mit Präpositiv. како́й richtet sich nach dem Nomen: männlich und sächlich (на) како́м – эта́ж → на како́м этаже́, класс → в како́м кла́ссе; "
      "weiblich (на) како́й – страни́ца → на како́й страни́це.\n"
      "Hier: {L}")
regel("v_vtornik", r"в\s+(?<np>вторник)", "во вто́рник = am Dienstag (vor вт- steht во)",
      "Am Dienstag heißt во вто́рник (nicht в вто́рник): Vor Wörtern, die mit в/ф + Konsonant beginnen, wird в zu во – so lässt es sich besser sprechen (во Франкфурте, во второ́м).\n"
      "Sonst gilt: в + Akkusativ = am …: в понеде́льник, в сре́ду.",
      ueb="am Dienstag")
regel("v_wochentag_instr", r"в\s+(?<np>понедельником|вторником|средой|четвергом|пятницей|субботой|воскресеньем)", "Wann? в + Akkusativ, nicht Instrumental",
      "Auf die Frage „wann?“ steht beim Wochentag в + Akkusativ: в сре́ду, в пя́тницу, в воскресе́нье (sächlich, wie der Nominativ).\n"
      "Der Instrumental ({np}) passt hier nicht – er steht mit с („mit“) oder bei Tages- und Jahreszeiten (у́тром, зимо́й).")
regel("v_wochentag", rf"(?:в|(?<vo>во))\s+(?<np>{WOCHENTAG})", "в + Wochentag (Akkusativ)",
      "в + Akkusativ = am …: в понеде́льник = am Montag, в сре́ду = am Mittwoch.\n"
      "Weibliche Tage auf -а bekommen -у: среда́ → в сре́ду, пя́тница → в пя́тницу, суббо́та → в суббо́ту." + VO,
      ueb="am {de.np}", de={"np": WOCHENTAG_DE})
# falsche Antworten „В понеде́льнике“ – sonst bestätigt в_praep sie als „wo?“
regel("v_wochentag_praep", r"(?:в|во)\s+(?<np>понедельнике|вторнике|среде|четверге|пятнице|субботе)", "Wann? в + Wochentag im Akkusativ",
      "Auf die Frage „wann?“ steht beim Wochentag в + Akkusativ: в понеде́льник, во вто́рник, в четве́рг, в сре́ду.\n"
      "Der Präpositiv ({np}) passt hier nicht – er antwortet auf „wo?“.")
regel("v_monat", r"в\s+(?<np>январе|феврале|марте|апреле|мае|июне|июле|августе|сентябре|октябре|ноябре|декабре)", "в + Monat im Präpositiv (wann?)",
      "Auf die Frage „wann?“ steht beim Monat в + Präpositiv, Endung immer -е: янва́рь → в январе́, май → в ма́е.\nHier: {L}",
      ueb="im {de.np}", de={"np": {"январе": "Januar", "феврале": "Februar", "марте": "März", "апреле": "April", "мае": "Mai", "июне": "Juni", "июле": "Juli",
                                   "августе": "August", "сентябре": "September", "октябре": "Oktober", "ноябре": "November", "декабре": "Dezember"}})
regel("v_roditelyah", r"в\s+родителях", "bei den Eltern = у + Genitiv",
      "„Bei jemandem“ heißt у + Genitiv: у роди́телей = bei den Eltern. в heißt „in“ – в роди́телях wäre „in den Eltern“.")
regel("odnu_storonu", r"в\s+(?<zahl>одну|один|одна|одно)\s+(?:сторону|сторона|сторон)", "в одну́ сто́рону = nur hin",
      "в одну́ сто́рону = in eine Richtung, also eine einfache Fahrt. Gegenteil: туда́ и обра́тно = hin und zurück.\n"
      "сторона́ ist weiblich: в + Akkusativ → сто́рону, und auch die Eins steht weiblich im Akkusativ: одну́.",
      ueb="nur hin (einfache Fahrt)")
regel("praep_u", rf"(?<prae>в|во|на)\s+(?<np>{ADJP2}{LOC2})", "Präpositiv auf betontes -у́",
      "{prae} + Präpositiv (wo? – bei год: wann?). Einige männliche Wörter enden hier auf ein betontes -у́/-ю́ statt -е: сад → в саду́, лес → в лесу́, шкаф → в шкафу́, аэропо́рт → в аэропорту́, пол → на полу́, мост → на мосту́, край → в краю́, год → в сле́дующем году́.\n"
      "Aber mit о (über): о са́де, о ле́се.\nHier: {L}",
      ueb="{de.0}",
      de={"0": {"на полу": "auf dem Boden", "в зимнем саду": "im Wintergarten", "в саду": "im Garten", "в бою": "im Kampf",
                "в следующем году": "im nächsten Jahr", "в лесу": "im Wald", "в шкафу": "im Schrank",
                "в аэропорту": "am Flughafen", "на мосту": "auf der Brücke", "в краю": "im Land", "в углу": "in der Ecke",
                "на берегу": "am Ufer", "в снегу": "im Schnee", "в порту": "im Hafen", "на краю": "am Rand",
                "на носу": "auf der Nase", "на борту": "an Bord", "в рту": "im Mund", "в ряду": "in der Reihe", "в первом ряду": "in der ersten Reihe"}})
regel("na_hodu", r"на\s+ходу", "на ходу́ = während der Fahrt, im Gehen",
      "Feste Wendung von ход (Gang, Fahrt): на ходу́ = während der Fahrt oder im Gehen: пры́гать на ходу́ (während der Fahrt abspringen).\n"
      "Das betonte -у́ ist hier eine Form des Präpositivs – kein Akkusativ und kein „wohin?“.",
      ueb="während der Fahrt, im Gehen")
regel("subst_adj", rf"(?<prae>в|во|на)\s+(?<np>{ADJP}{SUBST_ADJ})", "Nomen wie ein Adjektiv",
      "ва́нная, гости́ная, столо́вая, прихо́жая, де́тская, приме́рочная (Umkleidekabine), на́бережная (Uferstraße) sind eigentlich Adjektive (ко́мната, Zimmer, bzw. у́лица, Straße, ist mitgedacht). "
      "Darum Präpositiv wie bei Adjektiven: в ва́нной, в гости́ной, на на́бережной (wo?).\nHier: {L}",
      ueb="{de.np}",
      de={"np": {"ванной": "im Badezimmer", "столовой": "im Esszimmer", "гостиной": "im Wohnzimmer", "прихожей": "im Flur",
                 "детской": "im Kinderzimmer", "мастерской": "in der Werkstatt", "примерочной": "in der Umkleidekabine",
                 "набережной": "an der Uferstraße"}})

# смотреть на + Akkusativ: „worauf?“, nicht „wohin?“ – vor на_akk_m, sonst gilt dessen Wohin-Erklärung
regel("smotret_na", rf"(?:смотрит|смотрят|смотрю|смотрим|смотришь|смотрите|смотреть|смотри|посмотрите|посмотри)\s+на\s+(?<np>{ADJP}{W})", "смотре́ть на + Akkusativ",
      "смотре́ть (schauen) verlangt на mit dem Akkusativ: смотре́ть на монито́р = auf den Bildschirm schauen, смотре́ть на табло́ = auf die Anzeigetafel schauen.\n"
      "Das ist keine Bewegung: на + Akkusativ heißt hier „worauf?“. Bei männlichen Sachen sieht der Akkusativ aus wie der Nominativ.\nHier: {L}")
# „Слова́ на мя́гкий знак“: Wörter mit dieser Endung – kein „wohin?“, vor на_akk_m
regel("na_endung", r"на\s+мягкий\s+знак", "на + Akkusativ: „auf … endend“",
      "слова́ на мя́гкий знак = Wörter, die auf das Weichheitszeichen ь enden. на steht hier mit dem Akkusativ und nennt die Endung – es geht nicht um „wohin?“.\n"
      "мя́гкий знак ist männlich und unbelebt, deshalb sieht der Akkusativ aus wie der Nominativ.",
      ueb="auf das Weichheitszeichen (endend)")
# похо́ж на + Akkusativ: „wem ähnlich?“, nicht „wohin?“ – vor на_akk_*, sonst gilt deren Wohin-Erklärung
regel("pohozh_na", rf"(?:похож|похожа|похоже|похожи)\s+на\s+(?<np>{ADJP}{W})", "похо́ж на + Akkusativ",
      "похо́ж / похо́жа / похо́же / похо́жи на heißt „ähnlich sein, aussehen wie“; danach steht на mit dem Akkusativ: похо́ж на па́пу = sieht dem Papa ähnlich.\n"
      "Das ist keine Bewegung: на + Akkusativ fragt hier „wem ähnlich?“, nicht „wohin?“. Weibliche Wörter: -у/-ю, männliche Sachen wie im Nominativ.\nHier: {L}")
# feste Verbindungen mit на + Akkusativ (аллергия, ответ, надеяться, жаловаться, право): kein „wohin?“ – vor akk_pl und на_akk_*
NA_KOPF = (r"(?:аллерги[яию]|ответ(?:ы|а|у|ом)?|отвечать|отвечаю|отвечает|отвечают|отвечал|отвечала|отвечали|ответь|ответьте|ответил|ответила"
           r"|надеяться|надеюсь|надеется|надеемся|надеются|жалуетесь|жалуется|жалуюсь|жаловаться|право)")
regel("na_fest", rf"(?:{NA_KOPF}\s+на\s+(?<np>{ADJP}[\p{{L}}-]+(?<![ая]х))"
      r"|на\s+что(?=\s+(?:жалуетесь|жалуется|у\s+[\p{L}]+\s+(?:есть\s+)?аллергия))"
      r"|на\s+пчел(?:\s+и\s+(?:на\s+)?клубнику)?|^на\s+молоко(?=\.))",
      "feste Verbindung: на + Akkusativ",
      "Manche Wörter verlangen на mit dem Akkusativ, ohne dass sich etwas bewegt. Die Frage heißt на кого́? на что?, nicht „wohin?“: "
      "аллерги́я на что? (Allergie gegen), отве́т на что? (Antwort auf), жа́ловаться на что? (klagen über), наде́яться на кого́? (hoffen auf, sich verlassen auf), пра́во на что? (Recht auf). "
      "Im Deutschen steht dafür oft ein anderes Vorwort, darum lernt man Wort und на zusammen.\n"
      "Sachen sehen im Akkusativ männlich, sächlich und in der Mehrzahl aus wie im Nominativ (на вопро́с, на молоко́, на оре́хи); weibliche Wörter enden auf -у/-ю (на клубни́ку). "
      "Bei Lebewesen in der Mehrzahl ist der Akkusativ wie der Genitiv: пчёлы → на пчёл.\nHier: {L}")
# мо́жно + Infinitiv
regel("mozhno_inf", r"можно\s+(?<inf>[\p{L}]+(?:ть|ти|чь)(?:ся)?)(?![\p{L}])", "мо́жно + Infinitiv = man kann / man darf",
      "мо́жно steht ohne Subjekt und ohne „sein“: мо́жно снять де́ньги = man kann Geld abheben. Danach folgt immer der Infinitiv.\n"
      "Als Frage um Erlaubnis: Мо́жно войти́? = Darf ich hereinkommen? Das Gegenteil: нельзя́ = man darf nicht, es geht nicht.",
      ueb="man kann / darf {de.inf}",
      de={"inf": {"включить": "einschalten", "выйти": "hinausgehen", "ехать": "fahren", "закрыть": "schließen",
                  "заплатить": "bezahlen", "лежать": "liegen", "найти": "finden", "открыть": "öffnen", "перейти": "wechseln",
                  "поменяться": "tauschen", "посмотреть": "anschauen", "примерить": "anprobieren", "пройти": "durchgehen",
                  "сделать": "machen", "снять": "abheben", "войти": "hereinkommen", "купить": "kaufen",
                  "взять": "nehmen", "сесть": "sich setzen", "сидеть": "sitzen", "курить": "rauchen"}})

regel("v_podarok", r"в\s+подарок", "в пода́рок = als Geschenk",
      "в mit dem Akkusativ sagt hier, als was man etwas gibt oder bekommt – nicht „wohin?“: тре́тий йо́гурт в пода́рок = der dritte Joghurt ist geschenkt.\n"
      "пода́рок ist männlich und eine Sache: Der Akkusativ sieht aus wie der Nominativ.",
      ueb="als Geschenk")
# в дождь, в моро́з: kein „wohin?“, sondern „bei welchem Wetter“
regel("v_pogodu", r"в\s+(?:такой\s+)?(?:дождь|мороз|жару|снегопад|метель)(?![\p{L}])", "в дождь, в моро́з: bei welchem Wetter",
      "Bei Wetter steht в mit dem Akkusativ und antwortet auf „wann?“: в дождь = bei Regen, в моро́з = bei Frost, в жару́ = bei Hitze. Es ist keine Richtung.\n"
      "Männliche Wörter sehen aus wie im Nominativ; weibliche enden auf -у: жара́ → в жару́.\nHier: {L}")
# Hotel: Fälle, die в_akk_m / на_akk_m / за_akk falsch erklären würden
regel("v_chyom", r"в\s+чем(?![\p{L}-])", "в чём? = worin? in was?",
      "чём ist der Präpositiv von что (was). в чём? fragt „worin?“: В чём мно́го белка́? = Worin steckt viel Eiweiß? Bei Kleidung: В чём он? = Was hat er an?")
regel("v_nyom", r"(?:в|на)\s+нем(?![\p{L}-])", "в нём / на нём = in ihm, auf ihm (wo?)",
      "нём ist der Präpositiv von он und оно́ nach в, на, о: в нём = darin, in ihm; на нём = darauf, auf ihm. Das н- kommt nach einem Vorwort dazu.")
regel("v_pron_praep", r"(?:в|на)\s+(?:ней|которой)(?![\p{L}-])", "в ней / в кото́рой = in ihr, in der (wo?)",
      "Nach в und на auf die Frage „wo?“ steht der Präpositiv. Weibliche Pronomen enden auf -ой/-ей: в ней = in ihr, в кото́рой = in der, in welcher. Das н- in ней kommt nach einem Vorwort dazu.")
regel("v_srednem", r"в\s+среднем(?![\p{L}-])", "в сре́днем = im Durchschnitt",
      "Feste Wendung: в сре́днем = im Schnitt, durchschnittlich. сре́днее = der Mittelwert; nach в steht hier der Präpositiv auf -ем.")
regel("v_kazhdom", r"в\s+каждом(?![\p{L}-])", "в ка́ждом = in jedem (wo?)",
      "Nach в auf die Frage „wo?“ steht der Präpositiv: ка́ждый → в ка́ждом. Das Hauptwort dahinter steht im selben Fall: в ка́ждом во́зрасте = in jedem Alter.")
regel("v_na_ellipse", r"(?:(?:на|в)\s+(?:первом|втором|третьем|четвертом|пятом|шестом|седьмом)(?=\s*[.?!]|\s*$)|в\s+большом(?=\s+сегодня))", "в / на + Präpositiv: Hauptwort weggelassen",
      "Das Hauptwort fehlt, weil klar ist, was gemeint ist: на тре́тьем (этаже́) = im dritten (Stock), в Большо́м (теа́тре) = im Bolschoi. Die Frage ist „wo?“, darum Präpositiv auf -ом/-ем.\nHier: {L}")
# в чёрном: Kleidung, Farbe im Präpositiv – vor в_akk_m
regel("v_tsvet", r"(?:в|во)\s+(?:черном|белом|красном|синем|голубом|зеленом|желтом)(?=\s*(?:[.,!?;:]|$))", "в + Präpositiv: in welcher Farbe gekleidet",
      "Wer etwas Bestimmtes anhat, ist „in“ der Farbe: в чёрном = in Schwarz, в бе́лом = in Weiß. Es ist der Präpositiv (Endung -ом/-ем), das Kleidungsstück ist weggelassen; keine Richtung.\nHier: {L}")
regel("na_malaya_sadovaya", r"на\s+малой\s+садовой", "на + Präpositiv: in einer Straße (wo?)",
      "Bei Straßen steht на mit dem Präpositiv: на Ма́лой Садо́вой = in der Malaja-Sadowaja-Straße (wo?). Weibliche Adjektive enden im Präpositiv auf -ой.\nHier: {L}")
regel("na_chai", r"(?<=вам\s)на\s+чай", "на чай = als Trinkgeld",
      "Feste Wendung: дать на чай = Trinkgeld geben, wörtlich „für den Tee“. на + Akkusativ sagt hier „wofür“, nicht „wohin?“.")
regel("za_noch", r"(?<=рублей\s)за\s+(?:ночь|сутки)", "за ночь = pro Nacht",
      "за mit dem Akkusativ nennt, wofür man zahlt: пятьсо́т рубле́й за ночь = 500 Rubel pro Nacht. ночь ist weiblich auf -ь, der Akkusativ sieht aus wie der Nominativ.")
# Fragewörter nach Präposition (Literatur): sonst erklären в_akk_m / на_akk_m sie wie ein Nomen („wie der Nominativ“)
regel("v_kogo_chto", r"(?:(?<ni>ни)\s+)?(?:в|(?<vo>во))\s+(?:(?<kogo>кого)|что|всё)", "в + Akkusativ: woran? in wen?",
      "в + Akkusativ: ве́рить во что? = woran glauben?, влюбля́ться в кого́? = sich in wen verlieben?\n"
      "?kogo: кого́ ist der Akkusativ von кто (gleich dem Genitiv).\n"
      "?vo: Vor что und всё heißt es fest во: во что, во всё.\n"
      "?ni: ни во что … не = an nichts. Zu ни gehört im Russischen immer noch ein не beim Verb (doppelte Verneinung): Он ни во что не ве́рит.")
regel("na_kom", r"(?:на|о|об)\s+ком", "ком = Präpositiv von кто",
      "ком ist der Präpositiv von кто (wer): на ком?, о ком? (über wen?).\n"
      "жени́ться на ком? = wen heiraten (vom Mann gesagt): Пьер же́нится на Ната́ше – на + Präpositiv.")
# на за́втрак / обе́д / у́жин und к ча́ю: Essen, kein „wohin?“ und kein „zu jemandem“ – vor на_akk_m und k_dat
regel("na_mahlzeit", r"на\s+(?<m>завтрак|обед|ужин)", "на + Mahlzeit = zum Frühstück, Mittag-, Abendessen",
      "на mit dem Akkusativ sagt hier, für welche Mahlzeit etwas ist: на за́втрак = zum Frühstück, на обе́д = zu Mittag, на у́жин = zum Abendessen.\n"
      "Alle drei sind männlich, deshalb sieht der Akkusativ aus wie der Nominativ.\n"
      "Was es zu essen gibt, erfragt man mit что: Что у вас на обе́д? = Was gibt es bei euch zu Mittag?",
      ueb="{de.m}", de={"m": {"завтрак": "zum Frühstück", "обед": "zu Mittag", "ужин": "zum Abendessen"}})
regel("k_essen", r"(?<!ведут )(?:к|ко)\s+(?<sp>чаю|кофе|супу|картошке|мясу|рыбе|блинам|борщу)", "к + Dativ: dazu (beim Essen)",
      "к mit dem Dativ nennt, wozu man etwas isst oder trinkt: к ча́ю = zum Tee, к су́пу = zur Suppe, к карто́шке = zu den Kartoffeln.\n"
      "Dativ-Endungen: männlich/sächlich -у/-ю, weiblich -е/-и, Plural -ам/-ям. ко́фе bleibt unverändert.\nHier: {L}",
      ueb="{de.sp}", de={"sp": {"чаю": "zum Tee", "кофе": "zum Kaffee", "супу": "zur Suppe", "картошке": "zu den Kartoffeln",
                              "мясу": "zum Fleisch", "рыбе": "zum Fisch", "блинам": "zu den Blini", "борщу": "zum Borschtsch"}})
# на + unveränderliches Wort, на чём, feste Wendungen: kein „wohin?“ – vor на_akk_m / на_akk_f
regel("igrat_na", r"(?:играет|играют|играю|играем|играешь|играете|играть|играл|играла|играли)\s+на\s+(?:пианино|рояле|гитаре|скрипке|балалайке|гармони|гармошке)", "игра́ть на + Präpositiv: ein Instrument spielen",
      "Bei Instrumenten steht игра́ть на mit dem Präpositiv: игра́ть на гита́ре = Gitarre spielen.\n"
      "пиани́но ändert seine Form nie, deshalb sieht man den Fall nicht: игра́ть на пиани́но = Klavier spielen.\n"
      "Bei Spielen und Sport heißt es игра́ть в + Akkusativ: игра́ть в хокке́й.")
regel("na_undekl", r"на\s+(?:пианино|фото)", "на + unveränderliches Wort",
      "пиани́но und фо́то ändern ihre Form nie – den Fall zeigt nur die Frage.\n"
      "Wo? → Präpositiv: на фо́то = auf dem Foto. Wohin? → Akkusativ: Посмотри́ на фо́то! = Schau auf das Foto!")
regel("na_chyom", r"на\s+чем", "чём = Präpositiv von что",
      "чём ist der Präpositiv von что (was) und steht nach на, в und о: на чём? = worauf? womit (fahren)?, о чём? = worüber?")
regel("na_sluchai", r"на\s+всякий\s+случай", "на вся́кий слу́чай = für alle Fälle",
      "Eine feste Wendung: на вся́кий слу́чай = für alle Fälle, vorsichtshalber. на + Akkusativ heißt hier „für“, nicht „wohin?“.",
      ueb="für alle Fälle")
regel("na_zimu", r"на\s+зиму", "на + Akkusativ: für welche Zeit?",
      "на + Akkusativ nennt hier die geplante Zeit: на́ зиму / на зи́му = für den Winter. Weiblich: -а wird zu -у (зима́ → зи́му).",
      ueb="für den Winter")
# „под потолко́м“, „под стекля́нным колпако́м“, „под его́ руково́дством“ sind Instrumental, kein „wohin?“
KEIN_INSTR = r"(?!(?:(?:его|ее|их)\s+)?(?:[\p{L}]{3,}(?:ом|ем|ым|им|ой|ей)|[\p{L}]{4,}ью)(?![\p{L}]))"
regel("pod_akk", r"под\s+" + KEIN_INSTR + np(r"(?:[бвгджзклнпрстфхцчшщ]|м(?<!ом|ем)|й(?<!ой|ей)|ь|о|у|ю)"), "под + Akkusativ (wohin?)",
      "под = unter. Auf die Frage „wohin?“ steht под mit dem Akkusativ: положи́ть под стол, броса́ться под по́езд.\n"
      "Zum Vergleich „wo?“ – под + Instrumental: под столо́м, под по́ездом.\nHier: {L}")

# Beispiele je Präposition – in der Erklärung zu на stehen nur Beispiele mit на, zu в nur mit в
regel("vo_vsem", r"во\s+всем\s+(?<np>мире)", "во всём ми́ре",
      "во всём ми́ре = in der ganzen Welt. всё (весь) steht hier im Präpositiv: во всём (m/n), во всей (f). Auf die Frage „wo?“ hat мир die Endung -е.\n"
      "Das во statt в steht vor в/ф + Konsonant und vor vielen Wörtern mit всё.",
      ueb="in der ganzen Welt")

PRAEP = {
    "в": {"de": "in",
          "praep": "Endung meist -е (в Москве́, в кла́ссе), bei weiblichen Wörtern auf -ь und bei -ия/-ие: -и (в тетра́ди, в Росси́и), im Plural -ах/-ях (в магази́нах).",
          "adj": "в пе́рвом кла́ссе",
          "akk_f": "Москва́ → в Москву́, гости́ница → в гости́ницу. Adjektive davor: -ую/-юю (в каку́ю), die Eins: одну́ (в одну́ сто́рону).",
          "akk_m": "в Яросла́вль, в Ни́жний Но́вгород, в Каза́нь, в рюкза́к",
          "wo": "в Яросла́вле, в Каза́ни"},
    "на": {"de": "auf / an",
           "praep": "Endung meist -е (на столе́, на вокза́ле), bei weiblichen Wörtern auf -ь: -и (на пло́щади), im Plural -ах/-ях (на уро́ках).",
           "adj": "на пе́рвом этаже́",
           "akk_f": "по́лка → на по́лку, платфо́рма → на платфо́рму. Adjektive davor: -ую/-юю (на каку́ю, на пе́рвую).",
           "akk_m": "на вокза́л, на уро́к, на второ́й эта́ж, на пло́щадь",
           "wo": "на вокза́ле, на уро́ке"},
}
# Muster auf Stoffen und Böden – sonst läse в_akk_f „wohin?“
regel("v_muster", rf"в\s+{wahl('клетку', 'полоску', 'горошек', 'цветочек')}", "в + Akkusativ: Muster",
      "Ein Muster steht mit в + Akkusativ – hier geht es nicht um „wohin?“: в кле́тку (kariert), в поло́ску (gestreift), в горо́шек (gepunktet), в цвето́чек (geblümt).\n"
      "Es steht nach dem Nomen und bleibt in allen Fällen gleich: пол в кле́тку, руба́шка в поло́ску.",
      ueb="{de.0}", de={"0": {"в клетку": "kariert", "в полоску": "gestreift", "в горошек": "gepunktet", "в цветочек": "geblümt"}})
regel("v_abk", r"в\s+(?<np>ссср|оон)", "в + Abkürzung",
      "Abkürzungen wie СССР oder ОО́Н ändern ihre Form nie. Den Fall zeigt nur die Frage: wo? → Präpositiv (в СССР = in der Sowjetunion), wohin? → Akkusativ (прие́хать в СССР).")
PL_AKK = r"(?:рубли|орехи|ноги|камни|краски|праздники|прятки|машинки|деревни|греки)"
regel("akk_pl", rf"(?:в|на)\s+{PL_AKK}", "в / на + Akkusativ (Mehrzahl)",
      "Hier steht der Akkusativ der Mehrzahl; bei Sachen sieht er aus wie der Nominativ.\n"
      "Er nennt ein Ziel (на́ ноги, на ка́мни, в дере́вни), ein Spiel (игра́ть в пря́тки), das, wofür man tauscht (на рубли́), worauf man schaut (на кра́ски) oder eine Zeit (на пра́здники).\n"
      "Zum Vergleich „wo?“ (Präpositiv): на нога́х, в дере́внях.")
for p, b in PRAEP.items():
    alt = "(?:в|(?<vo>во))" if p == "в" else "на"
    zusatz = VO if p == "в" else ""
    # -ие ist nie Präpositiv (das wäre -ии): в име́ние = wohin? → akk_m
    regel(f"{p}_praep", rf"{alt}\s+(?!(?:три|{PL_AKK})(?![\p{{L}}])){np('(?:е(?<!ие)(?<![а-я]{3}(?:ное|вое|мое|гое|рое|дое|кое))(?<![а-я]{2}(?:нее|тое))(?<!третье)|и|ах|ях)')}", f"{p} + Präpositiv (wo?)",
          f"{p} = {b['de']}. Auf die Frage „wo?“ (где?) steht {p} mit dem Präpositiv.\n"
          + b["praep"] + "\n"
          + ("на statt в bei Flächen, Plätzen und Veranstaltungen (на вокза́ле, на платфо́рме, на уро́ке) und bei einigen Wörtern, die man lernen muss (на ку́хне, на по́чте, на рабо́те).\n" if p == "на" else "")
          + f"?np: Adjektive davor enden auf -ом/-ем (m, n) bzw. -ой/-ей (f): {b['adj']}.\nHier: {{L}}" + zusatz)
    regel(f"{p}_akk_f", rf"{alt}\s+{np('(?:у|ю)')}", f"{p} + Akkusativ (wohin?)",
          f"Auf die Frage „wohin?“ (куда́?) steht {p} mit dem Akkusativ.\n"
          f"Weibliche Wörter auf -а/-я bekommen -у/-ю: {b['akk_f']}\nHier: {{L}}" + zusatz)
    regel(f"{p}_akk_m", rf"{alt}\s+{'(?!(?:них|ней)(?![\\p{L}]))' if p == 'на' else ''}(?!(?:ней|которой|среднем|каждом)(?![\\p{{L}}]))(?!(?:какой-то\s+(?:[\p{{L}}]+ей|книге)|второй\s+тоже)(?![\p{{L}}])){np('(?:[бвгджзклмнпрстфхцчшщ]|ь|й|о|ие)(?<!каком|котором|этом|том|одном|бологом)')}", f"{p} + Akkusativ (wohin?)",
          f"Auf die Frage „wohin?“ (куда́?) steht {p} mit dem Akkusativ.\n"
          f"Bei männlichen Sachen (und sächlichen Wörtern auf -о/-е oder weiblichen auf -ь) sieht der Akkusativ aus wie der Nominativ: {b['akk_m']}."
          + f"\nZum Vergleich „wo?“: {b['wo']}." + zusatz)

regel("ryadom_s", rf"рядом\s+(?:с|со)\s+{np()}", "ря́дом с + Instrumental = neben",
      "ря́дом с … = neben …, direkt bei …: ря́дом с до́мом = neben dem Haus. Nach с steht der Instrumental.\n"
      "Endungen: männlich/sächlich -ом/-ем, weiblich -ой/-ей (auf -ь: -ью), Plural -ами/-ями.\nHier: {L}")
# „с девяти́ до двена́дцати“ ist eine Uhrzeit, kein „von … herab“ (nur vor Tageszeit, часо́в oder до + Zahl – nicht „с двух сторо́н“)
UHR_GEN = {"двух": "2", "трех": "3", "четырех": "4", "пяти": "5", "шести": "6", "семи": "7", "восьми": "8",
           "девяти": "9", "десяти": "10", "одиннадцати": "11", "двенадцати": "12"}
regel("s_uhr", rf"(?:с|со)\s+(?<h>{'|'.join(UHR_GEN)})(?=\s+(?:утра|дня|вечера|часов|до\s+(?:{'|'.join(UHR_GEN)}))(?![\p{{L}}]))",
      "с + Genitiv = ab … Uhr",
      "Bei Uhrzeiten heißt с „ab, von … an“: с девяти́ = ab neun Uhr. Das Ende steht mit до: с девяти́ до двена́дцати = von neun bis zwölf.\n"
      "Nach с und до steht der Genitiv, auch beim Zahlwort: де́вять → девяти́, во́семь → восьми́, двена́дцать → двена́дцати.",
      ueb="von {de.h} Uhr an", de={"h": UHR_GEN})
regel("s_instr", rf"(?:с|(?<so>со))\s+{np('(?:ом|ем|ой|ей|ью|ами|ями|ыми|ими|детьми|людьми)')}", "с + Instrumental = mit",
      "с mit dem Instrumental heißt „mit, zusammen mit“: чай с лимо́ном, с бра́том.\n"
      "Endungen: männlich/sächlich -ом/-ем, weiblich -ой/-ей (auf -ь: -ью), Plural -ами/-ями. Männliche Wörter auf -а/-я gehen wie weibliche: с па́пой, с дя́дей.\nHier: {L}"
      "\n?so: со statt с vor schwer sprechbaren Anfängen (со второ́го, со мной).")
regel("s_gen", rf"(?:с|(?<so>со))\s+(?!(?:двумя|тремя|четырьмя)(?![\p{{L}}])){np('(?:а|я|ы|и|ого|его)')}", "с + Genitiv = von … (weg)",
      "с mit dem Genitiv heißt „von … (herab/weg), ab“: с рабо́ты (von der Arbeit), с ка́ссы.\n"
      "Gegenstück zu на: на рабо́ту (hin) → с рабо́ты (zurück).\nHier: {L}"
      "\n?so: со statt с vor schwer sprechbaren Anfängen (со второ́го, со стола́).")

GEN_PRAEP = {
    "из": "из + Genitiv = aus (woher?): из Москвы́, из Берли́на. Gegenstück zu в: в Москву́ (hin) → из Москвы́ (zurück). Auch beim Material (woraus?): из мра́мора = aus Marmor.",
    "от": "от + Genitiv = von (jemandem / von einem Ort weg): пода́рок от ма́мы. Zur Lage: сле́ва от вас = links von Ihnen, спра́ва от колбасы́ = rechts von der Wurst (auch Pronomen stehen im Genitiv: от меня́, от вас).",
    "до": "до + Genitiv = bis (zu): биле́т до Москвы́ = Fahrkarte nach (bis) Moskau.",
    "у": "у + Genitiv = bei, an: у дру́га (beim Freund), у вхо́да (am Eingang), у стены́ (an der Wand). Mit есть heißt es „haben“: у ба́бушки есть … = Oma hat …",
    "напротив": "напро́тив + Genitiv = gegenüber (von): напро́тив вхо́да = gegenüber vom Eingang.",
    "позади": "позади́ + Genitiv = hinter (räumlich, im Rücken): позади́ вас = hinter Ihnen. (За + Instrumental: за ка́ссой = hinter/an der Kasse.)",
    "для": "для + Genitiv = für (jemanden): пода́рок для ма́мы.",
    "без": "без + Genitiv = ohne: ко́фе без са́хара, вода́ без га́за; бага́ж без присмо́тра = Gepäck ohne Aufsicht (unbeaufsichtigt).",
    "после": "по́сле + Genitiv = nach (zeitlich): по́сле уро́ка.",
    "около": "о́коло + Genitiv = neben, bei; ungefähr.",
    "вдоль": "вдоль + Genitiv = entlang: вдоль стены́ = an der Wand entlang, вдоль реки́ = den Fluss entlang.",
    "из-за": "из-за + Genitiv = wegen (Grund, meist etwas Unangenehmes): из-за плохо́й пого́ды = wegen schlechten Wetters. Räumlich: из-за стола́ = hinter dem Tisch hervor.",
}
# „Hier: Grundform → Form“ nur bei einer Genitiv-Endung – sonst stünde bei „у дру́гу“ ein „друг → дру́гу“ wie eine Bestätigung
GEN_NP = (rf"(?:(?=(?<np>{ADJP}{KEIN_NOMEN_ADV}[\p{{L}}-]*(?:а|я|ы|и|ов|ев|ей|ой|ий|ых|их))(?![\p{{L}}-]))|)"
          rf"{ADJP}{KEIN_NOMEN_ADV}{W}")
for p, satz in GEN_PRAEP.items():
    regel(f"{p}_gen", rf"{p}\s+{GEN_NP}", f"{p} + Genitiv",
          satz + "\nGenitiv-Endungen: männlich/sächlich -а/-я, weiblich -ы/-и, Plural -ов/-ев/-ей oder ohne Endung (роди́тели → роди́телей, кни́ги → книг); "
          "Adjektive -ого/-его (gesprochen -ово/-ево) bzw. -ой/-ей.\nHier: {L}")

regel("po_tage", r"по\s+(?<np>понедельникам|вторникам|средам|четвергам|пятницам|субботам|воскресеньям)", "по + Dativ Plural = immer am …",
      "по mit dem Dativ Plural sagt, wann etwas regelmäßig geschieht: по суббо́там = samstags (jeden Samstag), по понеде́льникам = montags.\n"
      "Dativ Plural: -ам/-ям (суббо́та → по суббо́там). Einmal am Samstag: в суббо́ту.",
      ueb="{de.np}",
      de={"np": {"понедельникам": "montags", "вторникам": "dienstags", "средам": "mittwochs", "четвергам": "donnerstags",
                 "пятницам": "freitags", "субботам": "samstags", "воскресеньям": "sonntags"}})
regel("po_cene", rf"по\s+(?:(?<sonder>специальной)\s+)?цене(?:\s+(?<zwei>двух))?", "по цене́ = zum Preis",
      "по mit dem Dativ nennt hier den Preis, zu dem es etwas gibt: цена́ → по цене́.\n"
      "?sonder: Das Adjektiv steht ebenfalls im Dativ (weiblich -ой): по специа́льной цене́.\n"
      "?zwei: Wessen Preis, steht im Genitiv: два → двух. три по цене́ двух = drei zum Preis von zwei.",
      ueb="?sonder:zum Sonderpreis\n?zwei:zum Preis von zwei\nzum Preis")
regel("po_dat", rf"по\s+{np()}", "по + Dativ",
      "по mit dem Dativ: entlang, durch, herum, gemäß: по го́роду (durch die Stadt), по ле́нте (auf dem Band entlang), по телетра́пу (über die Fluggastbrücke), по расписа́нию (laut Fahrplan). Auch der Grund: по техни́ческим причи́нам = aus technischen Gründen (Amtsdeutsch: „laut / aufgrund von“).\n"
      "Dativ-Endungen: männlich/sächlich -у/-ю, weiblich -е/-и, Plural -ам/-ям.\nHier: {L}")
regel("k_dat", rf"(?:к|ко)\s+{np()}", "к + Dativ = zu",
      "к mit dem Dativ = zu (jemandem), hin zu: к ма́ме, к врачу́, к две́ри; auf Durchsagen: пройди́те к вы́ходу (gehen Sie zum Gate), подойти́ к сто́йке (zum Schalter kommen).\n"
      "Nicht verwechseln: в + Akkusativ = hinein (в зал), к + Dativ = auf etwas / jemanden zu.\nHier: {L}")
regel("chto_za", r"что\s+(?:(?:это|сегодня|же|там)\s+)?за\s+(?!(?:ним|ними|ней|ней)(?![\p{L}]))(?<np>[\p{L}-]+)", "что за … = was für ein …",
      "Feste Wendung: Что э́то за кни́га? = Was für ein Buch ist das? Что за пра́здник? = Was für ein Fest ist das?\n"
      "за heißt hier nicht „für“ oder „hinter“ und bestimmt keinen Fall: Das Nomen steht im Nominativ.\nHier: {L}")
regel("za_instr", rf"за\s+(?!(?:детей|упокой)(?![\p{{L}}]))(?:(?<pron>ним|ними)|(?:[\p{{L}}]+(?:ым|им)\s+(?:его|ее|их)\s+)?{np('(?:ом|ем|ой|ей|ью|ами|ями)')})", "за + Instrumental (wo?)",
      "за mit dem Instrumental = hinter / an (wo?): за стекло́м (hinter der Scheibe), за жёлтой ли́нией (hinter der gelben Linie), за па́ртой (am Pult), за окно́м (draußen vor dem Fenster), за ка́ссой (an der Kasse).\n"
      "?pron: Bei Bewegung heißt за + Instrumental „hinter … her“: Со́ня е́дет за ним = Sonja fährt ihm nach. Es kann auch „um abzuholen“ heißen: Ма́ша придёт за ним = Mascha kommt ihn abholen. ним ist der Instrumental von он.\n"
      "Wohin? → за + Akkusativ: сесть за па́рту.\nHier: {L}")
regel("za_akk", rf"за\s+(?![\p{{L}}]+(?:ами|ями|ыми|ими|ым|им)(?![\p{{L}}])){np()}", "за + Akkusativ",
      "за mit dem Akkusativ: „für“ (спаси́бо за поку́пку) oder „an … (fassen)“: де́дка за ре́пку = der Großvater (packt) die Rübe. Mit einer Zeitangabe bedeutet за „so lange vorher“: за час до Каза́ни = eine Stunde vor Kasan.\n"
      "Auf die Frage „wohin?“ auch „hinter etwas / über eine Grenze“: за жёлтую ли́нию (über die gelbe Linie hinaus), сесть за па́рту (sich an das Pult setzen).\n"
      "Wörter auf -а/-я bekommen -у/-ю – auch männliche wie де́дка: ре́пка → за ре́пку, ба́бка → за ба́бку, де́дка → за де́дку. Sachen in der Mehrzahl bleiben, wie sie sind: держа́ться за пери́ла (sich am Geländer festhalten).\nHier: {L}")
INSTR_ENDUNG = r"(?:ом|ем|ой|ей|ью|ами|ями|ыми|ими|ым|им|ым-то|мной|мною|тобой|собой)(?![\p{L}])"
for p, de in (("под", "unter"), ("над", "über"), ("пе́ред", "vor"), ("ме́жду", "zwischen")):
    regel(f"{flach(p)}_instr", rf"{flach(p)}\s+(?:(?:его|ее|их)\s+)?{np(INSTR_ENDUNG)}", f"{p} + Instrumental (wo?)",
          f"{p} = {de}. Auf die Frage „wo?“ steht der Instrumental: -ом/-ем (m, n), -ой/-ей (f, auf -ь: -ью), Plural -ами/-ями.\n"
          + ("Wohin? → под + Akkusativ: положи́ть под стол.\n" if p == "под" else "")
          + ("Beide Dinge nach ме́жду stehen im Instrumental: ме́жду сы́ром и ветчино́й (zwischen Käse und Schinken), ме́жду вхо́дом и вы́ходом.\n" if p == "ме́жду" else "")
          + "Hier: {L}")
regel("o_praep", rf"(?:о|об)\s+{np('(?:е|и)')}", "о + Präpositiv = über",
      "о (vor Vokal об) mit dem Präpositiv = über (worüber?): о ле́се, о Москве́.\nHier: {L}")

# ------------------------------------------------------------------ Mengen und Zahlen
MENGE = wahl("бутылка", "бутылки", "бутылок", "бутылку", "пакет", "пакета", "пакетов", "пачка", "пачки", "пачку", "пачек",
             "буханка", "буханки", "буханку", "кусок", "куска", "кусочек", "кусочка", "банка", "банки", "банку",
             "стакан", "стакана", "чашка", "чашку", "чашки", "килограмм", "килограмма", "грамм", "граммов", "грамма",
             "полкило", "литр", "литра", "литров")
regel("menge_partitiv", rf"(?<menge>{MENGE})\s+(?<np>сыру|чаю|сахару|супу|меду)", "Menge + Genitiv auf -у",
      "Nach einer Mengenangabe steht das Gemessene im Genitiv. Bei einigen männlichen Stoffen gibt es dafür eine alte Form auf -у (Teilungs-Genitiv): кусо́чек сы́ру = ein Stückchen Käse, ча́шка ча́ю.\n"
      "Ebenso richtig und heute häufiger ist der normale Genitiv: кусо́чек сы́ра, ча́шка ча́я.")
regel("menge", rf"(?:(?<zahl>{ZAHLEN}{ZAHL})\s+)?(?<menge>{MENGE})\s+(?<np>[\p{{L}}-]+(?:а|я|ы|и|у|ю|ов|ев|ей|иц))", "Menge + Genitiv",
      "Nach einer Mengenangabe steht das Gemessene im Genitiv: буты́лка воды́ (eine Flasche Wasser), паке́т молока́, полкило́ сы́ра.\n"
      "?zahl: Die Zahl davor bestimmt die Form der Mengenangabe: одна́ буты́лка (1: Nominativ; als Objekt одну́ буты́лку), две буты́лки (2–4: Genitiv Singular), "
      "пять буты́лок (ab 5 und nach сто, две́сти, три́ста …: Genitiv Plural – две́сти гра́ммов). Bei 21, 22 … entscheidet das letzte Zahlwort.\n"
      "Hier: {L}")
regel("euro", rf"(?<zahl>{ZAHLEN}{ZAHL})\s+(?:евро|(?<falsch>евров|евра))", "е́вро – unveränderlich",
      "е́вро wird nie gebeugt: оди́н е́вро, два е́вро, пять е́вро, ты́сяча е́вро. Bei рубль und до́ллар gilt die Zahlregel: пять рубле́й, пять до́лларов.\n"
      "?falsch: Formen wie е́вров oder е́вра gibt es nicht.",
      ueb="{de.zahl} Euro",
      de={"zahl": {**zahlen([*range(1, 101), *range(110, 1000, 10)]), "тысяча": "1000"}})
# Größen und Stockwerke als Ordnungszahl – vor den Zahlregeln, sonst gilt „со́рок восьмо́й“ als Zahl + Genitiv Plural
regel("ordnungszahl", rf"(?:(?:{ZAHL}\s+)+(?:{ORD_NOM}|(?<n>{ORD_N}))|(?<ziffer>\d+)-(?:й|ый|ой|ий))(?:\s+(?<np>размер|этаж|ряд|номер|вагон|класс|место))?",
      "Ordnungszahl (Größe, Stockwerk, Platz …)",
      "?ziffer: Hier steht {0}: Die Endung -й zeigt, dass man {ziffer} als Ordnungszahl liest.\n"
      "Kleidergrößen, Stockwerke und Plätze sagt man als Ordnungszahl, z. B. со́рок восьмо́й разме́р = Größe 48, пя́тый эта́ж = 5. Stock.\n"
      "Nur die letzte Zahl wird zur Ordnungszahl, davor stehen Grundzahlen: со́рок (40, Grundzahl) + восьмо́й (8., Ordnungszahl) = 48. Geschrieben 48-й.\n"
      "Sie richtet sich wie ein Adjektiv nach dem Nomen: разме́р und эта́ж sind männlich – also -ой/-ый/-ий; ме́сто (Platz) ist sächlich – also -ое/-ье: два́дцать тре́тье (ме́сто).",
      ueb="{de.0}",
      de={"0": {**{f"{ord_wort(n)} размер": f"Größe {n}" for n in range(20, 100)},
                **{f"{n}-й размер": f"Größe {n}" for n in range(20, 100)}}})
# Grundzahl vor разме́р/эта́ж (falsche Antwort „пятьдеся́т разме́р“) – sonst verlangt zahl_5 hier den Genitiv Plural
regel("ordnungszahl_grund", rf"(?<grund>(?:{ZAHLWORT}\s+)*{ZAHLWORT})\s+(?:размер|этаж)",
      "Größe / Stockwerk: Ordnungszahl",
      "Größen und Stockwerke sagt man als Ordnungszahl: пятидеся́тый разме́р (Größe 50), со́рок восьмо́й разме́р (48), тре́тий эта́ж.\n"
      "Nur die letzte Zahl wird zur Ordnungszahl: со́рок + восьмо́й. Eine Grundzahl ({grund}) direkt vor разме́р passt nicht – so würde man Größen zählen.")
regel("zahl_1", rf"(?:{ZAHLEN})?(?<zahl>{ZAHL1})\s+(?<np>{ADJP}{NOMEN})", "Zahl + Nomen",
      "Nach 1 steht das Nomen im Singular, im selben Fall wie die Zahl. Ebenso bei 21, 31, 101 … – nur nicht bei 11 (оди́ннадцать → Genitiv Plural).\n"
      "Die Eins richtet sich nach dem Geschlecht: оди́н биле́т (m), одна́ су́мка (f), одно́ ме́сто (n); als Objekt weiblich: одну́ ру́чку.\n"
      "Es entscheidet immer das letzte Zahlwort – hier {zahl}.")
regel("zahl_2_4", rf"(?:{ZAHLEN})?(?<zahl>{ZAHL24})\s+(?<np>{ADJP}{NOMEN})", "Zahl + Nomen: Genitiv Singular",
      "Nach 2, 3, 4 steht der Genitiv Singular: два биле́та, три огурца́, четы́ре бана́на. Ebenso bei 22, 33, 54 … – nur nicht bei 12, 13, 14 (Genitiv Plural).\n"
      "Die Zwei heißt bei männlichen und sächlichen Wörtern два (два биле́та, два ме́сяца), bei weiblichen две (две буты́лки, две неде́ли).\n"
      "Es entscheidet immer das letzte Zahlwort – hier {zahl}.")
regel("zahl_tausend", rf"(?:{ZAHLEN})?(?<zahl>{TAUSEND})\s+(?<np>{NOMEN})", "ты́сяча + Genitiv Plural",
      "ты́сяча ist selbst ein weibliches Nomen: одна́ ты́сяча, две ты́сячи, пять ты́сяч; als Objekt ты́сячу (сто́ит ты́сячу рубле́й).\n"
      "Danach steht der Genitiv Plural: ты́сяча рубле́й. Ausnahme: е́вро wird nie gebeugt – ты́сяча е́вро.")
regel("zahl_5", rf"(?:{ZAHLEN})?(?<zahl>{ZAHL5})\s+(?<np>{ADJP}{NOMEN})", "Zahl + Nomen: Genitiv Plural",
      "Nach 5 bis 20 (also auch nach 11, 12, 13, 14) und nach runden Zehnern und Hundertern steht der Genitiv Plural: пять уро́ков, двена́дцать мину́т, три́ста гра́ммов.\n"
      "Bei größeren Zahlen entscheidet das letzte Zahlwort: два́дцать оди́н биле́т, два́дцать два биле́та, два́дцать пять биле́тов.\n"
      "Hier ist das letzte Zahlwort {zahl} – darum Genitiv Plural.")

regel("net_doma", r"(?<wen>его|её|ее|их|меня|тебя|нас|вас)\s+нет\s+дома", "… нет до́ма = … ist nicht zu Hause",
      "Wer nicht da ist, steht bei нет im Genitiv – hier {wen} (его́ ← он, её ← она́, их ← они́): Его́ нет до́ма = Er ist nicht zu Hause.\n"
      "до́ма ist ein Ortsadverb (zu Hause, wo?) – kein Genitiv. Wohin? → домо́й.",
      ueb="{de.wen} nicht zu Hause",
      de={"wen": {"его": "Er ist", "её": "Sie ist", "их": "Sie sind", "меня": "Ich bin", "тебя": "Du bist", "нас": "Wir sind",
                  "вас": "Sie sind"}})
regel("net_gen", rf"(?<np>{ADJP}{W})\s+нет(?=\s*[.!?,]|$)", "Verneinung: Genitiv",
      "„… ist nicht da“: Das Fehlende steht bei нет im Genitiv: Ва́шего рюкзака́ нет = Ihr Rucksack ist nicht da.\nHier: {L}")
regel("net_gen2", rf"(?<!это\s)нет\s+(?<np>{ADJP}{W})", "нет + Genitiv",
      "„Es gibt kein … / ich habe kein …“: Nach нет steht das Fehlende im Genitiv: нет ка́рты, нет вре́мени.\nHier: {L}")

# ------------------------------------------------------------------ Possessiv und Fragewörter
for ids, formen, de in (
        ("m", ("мой", "твой", "наш", "ваш"), "die männliche Form – sie passt nur zu männlichen Nomen: мой чемода́н"),
        ("f", ("моя", "твоя", "наша", "ваша"), "die weibliche Form – sie passt nur zu weiblichen Nomen: моя́ су́мка"),
        ("n", ("моё", "твоё", "наше", "ваше"), "die sächliche Form – sie passt nur zu sächlichen Nomen: моё ме́сто"),
        ("pl", ("мои", "твои", "наши", "ваши"), "die Pluralform: мои́ ве́щи"),
        ("gen", ("моего", "твоего", "нашего", "вашего"), "der Genitiv männlich/sächlich: ва́шего рюкзака́"),
        ("akk_f", ("мою", "твою", "нашу", "вашу"), "der Akkusativ weiblich: мою́ су́мку")):
    regel(f"poss_{ids}", rf"{wahl(*formen)}(?:\s+(?<np>{ADJP}{W}))?", "Possessivpronomen",
          f"Das Possessivpronomen richtet sich nach dem Geschlecht des Nomens (des Besitzes), nicht nach dem Besitzer. Hier steht {de}.\n"
          "Formen: мой (m), моя́ (f), моё (n), мои́ (Pl); genauso твой, наш, ваш.\n" + GESCHLECHT)
regel("gde", r"где", "Где? – wo?",
      "Frage nach dem Ort. Die Antwort steht mit в/на + Präpositiv: в Москве́, на столе́.\nWohin? heißt куда́, woher? отку́да.",
      ueb="Wo?")
regel("kuda", r"куда", "Куда́? – wohin?",
      "Frage nach dem Ziel. Die Antwort steht mit в/на + Akkusativ: в Москву́, на по́лку.\nWo? heißt где, woher? отку́да.",
      ueb="Wohin?")
regel("otkuda", r"откуда", "Отку́да? – woher?",
      "Frage nach der Herkunft. Die Antwort steht mit из/с + Genitiv: из Берли́на, с рабо́ты.",
      ueb="Woher?")
regel("kogda", r"когда", "когда́ – wann? / als, wenn",
      "Als Fragewort: wann? Antworten: в + Uhrzeit (в пять часо́в), в + Wochentag (в сре́ду), за́втра, сего́дня.\n"
      "Im Satz verbindet когда́ zwei Teile: „als“ oder „wenn“ – Когда́ Ди́ма шёл в магази́н, начался́ дождь = Als Dima in den Laden ging, fing es an zu regnen.")
regel("rechnen", rf"сколько\s+будет(?=\s+{ZAHL}\s+(?:плюс|минус)(?![\p{{L}}]))", "Ско́лько бу́дет …? – Rechnen",
      "Wie viel ist …? (wörtlich: Wie viel wird sein?). Beim Rechnen stehen die Zahlen in der Grundform, плюс (plus) und ми́нус (minus) ändern nichts daran: "
      "два плюс три – пять.\nZählt man Dinge, ändert sich dagegen die Form: два мяча́, пять мяче́й.",
      ueb="Wie viel ist …?")
regel("skolko", r"сколько", "Ско́лько? – wie viel(e)?",
      "Das Gezählte steht im Genitiv: Plural bei Zählbarem (ско́лько уро́ков?), Singular bei Stoffen (ско́лько воды́?).\nEin Verb in der Vergangenheit steht dabei sächlich im Singular: ско́лько оста́лось?",
      ueb="Wie viel(e)?")
regel("kakoy", wahl("какой", "какая", "какое", "какие", "какого", "каком", "какую", "какой"), "Како́й? – welcher?",
      "како́й wird wie ein Adjektiv gebeugt und richtet sich nach dem Nomen: како́й по́езд, кака́я су́мка, како́е число́, каки́е ве́щи.\n"
      "Mit Präposition im passenden Fall: с како́го пути́ (Genitiv), в како́м кла́ссе (Präpositiv), в каку́ю сто́рону (Akkusativ).")
regel("kotoryj_chas", r"который(?:\s+сейчас)?\s+час(?![\p{L}])", "Кото́рый час? – Wie spät ist es?",
      "Feste Frage nach der Uhrzeit, wörtlich: Welche Stunde (ist es)? Hier fragt кото́рый (der wievielte), es ist kein Relativpronomen.\n"
      "Antwort: (Сейча́с) час / два часа́ / пять часо́в. Im Alltag hört man auch „Ско́лько вре́мени?“.",
      ueb="Wie spät ist es?")
regel("kotoryj", wahl("который", "которая", "которое", "которые", "которого", "котором", "которую"), "кото́рый – der/die/das",
      "Relativpronomen (der, welcher): Geschlecht und Zahl wie das Wort, auf das es sich bezieht – по́езд, кото́рый …; су́мка, кото́рая …")

# ------------------------------------------------------------------ Verben
regel("stoit_kosten", r"сто́ит|сто́ят", "сто́ить = kosten",
      "сто́ит (eins kostet), сто́ят (mehrere kosten). Betonung auf der ersten Silbe!\nстои́т (zweite Silbe) heißt dagegen „steht“.", betont=True,
      ueb="{de.0}", de={"0": {"стоит": "kostet", "стоят": "kosten"}})
regel("lage", r"стои́т|стоя́т|лежи́т|лежа́т|виси́т|вися́т|сиди́т|сидя́т", "Wie befindet es sich?",
      "Russisch sagt genau, wie etwas da ist: стоя́ть (stehen, aufrecht), лежа́ть (liegen), висе́ть (hängen), сиде́ть (sitzen).\n"
      "Danach meist der Ort (wo?), oft mit в/на + Präpositiv: Ча́шка стои́т на столе́. Карти́на виси́т на стене́.\n"
      "Formen: стои́т / стоя́т, лежи́т / лежа́т, виси́т / вися́т, сиди́т / сидя́т (eins / mehrere).\nVorsicht: сто́ит (erste Silbe) heißt „kostet“.\n"
      "Dazu passen die Verben des Hinbringens: положи́ть (hinlegen) → лежи́т, поста́вить (hinstellen) → стои́т, пове́сить (aufhängen) → виси́т. Wohin? → на/в + Akkusativ (Положи́те пальто́ на по́лку), danach wo? → Präpositiv (Пальто́ лежи́т на по́лке).", betont=True,
      ueb="{de.0}",
      de={"0": {"стоит": "steht", "стоят": "stehen", "лежит": "liegt", "лежат": "liegen", "висит": "hängt", "висят": "hängen",
                "сидит": "sitzt", "сидят": "sitzen"}})
regel("otpravlyaetsya", wahl("отправляется", "отправляются", "отправится"), "отправля́ться = abfahren",
      "Reflexives Verb: -ся (nach Konsonant) bzw. -сь (nach Vokal) entspricht oft einem deutschen Verb ohne „sich“.\n"
      "по́езд отправля́ется = der Zug fährt ab; Gegenstück: прибыва́ет (kommt an).",
      ueb="{de.0}", de={"0": {"отправляется": "fährt ab", "отправляются": "fahren ab", "отправится": "fährt ab (wird abfahren)"}})
regel("pribyvaet", wahl("прибывает", "прибывают", "прибывает"), "прибыва́ть = ankommen",
      "Bahnsprache für „ankommen“: по́езд прибыва́ет на второ́й путь. Im Alltag: приходи́ть / приезжа́ть.",
      ueb="{de.0}", de={"0": {"прибывает": "kommt an", "прибывают": "kommen an"}})
regel("opazdyvaet", wahl("опаздывает", "опаздывают", "опаздываю"), "опа́здывать = sich verspäten",
      "Die Verspätung steht mit на + Akkusativ: опа́здывает на два́дцать мину́т = hat 20 Minuten Verspätung.",
      ueb="{de.0}",
      de={"0": {"опаздывает": "hat Verspätung", "опаздывают": "haben Verspätung", "опаздываю": "ich habe Verspätung"}})
regel("budu_inf", rf"(?<b>{wahl('буду', 'будешь', 'будет', 'будем', 'будете', 'будут')})\s+(?<v>{wahl('ходить', 'ездить')})",
      "бу́ду ходи́ть / е́здить – regelmäßig (Zukunft)",
      "Unvollendete Zukunft = бу́ду, бу́дешь, бу́дет … + Infinitiv. Mit ходи́ть (zu Fuß) / е́здить (fahren) heißt das: "
      "regelmäßig, immer wieder gehen/fahren – ка́ждый день, по суббо́там.\nFür ein einziges Mal steht пойду́ / пое́ду.",
      ueb="{de.b} regelmäßig {de.v}",
      de={"b": {"буду": "Ich werde", "будешь": "Du wirst", "будет": "Er/Sie wird", "будем": "Wir werden",
                "будете": "Ihr werdet / Sie werden", "будут": "Sie werden"},
          "v": {"ходить": "zu Fuß gehen", "ездить": "fahren"}})
regel("po_fut", wahl("пойду", "пойдёшь", "пойдёт", "пойдём", "пойдёте", "пойдут", "поеду", "поедешь", "поедет", "поедем", "поедете", "поедут"),
      "пойти́ / пое́хать – einmal hin (Zukunft)",
      "по- macht идти́ / е́хать vollendet: Es geht um ein Mal, um den Aufbruch. Deshalb bedeuten die Präsens-Endungen Zukunft: "
      "я пойду́ = ich werde (hin)gehen, мы пое́дем = wir werden fahren.\n"
      "Formen: пойду́, пойдёшь, пойдёт, пойдём, пойдёте, пойду́т / пое́ду, пое́дешь, пое́дет …\nRegelmäßig in der Zukunft: бу́ду ходи́ть / е́здить.",
      ueb="{de.0}",
      de={"0": {"пойду": "ich werde gehen", "пойдёшь": "du wirst gehen", "пойдёт": "er/sie wird gehen",
                "пойдём": "wir werden gehen", "пойдёте": "ihr werdet / Sie werden gehen", "пойдут": "sie werden gehen",
                "поеду": "ich werde fahren", "поедешь": "du wirst fahren", "поедет": "er/sie wird fahren",
                "поедем": "wir werden fahren", "поедете": "ihr werdet / Sie werden fahren", "поедут": "sie werden fahren"}})
regel("poehali_ausruf", r"Поехали(?=!)", "Пое́хали! = Los geht's!",
      "Wörtlich „wir sind losgefahren“, als Ausruf aber die Aufforderung zum Aufbruch: Пое́хали! = Los geht's! Auf geht's! Zu Fuß: Пошли́! = Gehen wir!",
      ueb="Los geht's!", gross=True)
regel("po_praet", wahl("пошёл", "пошла", "пошли", "поехал", "поехала", "поехали"),
      "пошёл / пое́хал – ist losgegangen / losgefahren",
      "Vollendet: Der Aufbruch ist passiert, die Person ist (noch) dort und nicht zurück. Её нет до́ма, она́ пошла́ в шко́лу = sie ist in die Schule gegangen.\n"
      "Vergleiche ходи́л / е́здил = war dort und ist wieder zurück.\nFormen: пошёл, пошла́, пошли́ / пое́хал, пое́хала, пое́хали.",
      ueb="{de.0}",
      de={"0": {"пошёл": "ist losgegangen", "пошла": "ist losgegangen", "пошли": "sind losgegangen",
                "поехал": "ist losgefahren", "поехала": "ist losgefahren", "поехали": "sind losgefahren"}})
regel("shel", wahl("шёл", "шла", "шли", "ехал", "ехала", "ехали"),
      "шёл / е́хал – war gerade unterwegs",
      "Vergangenheit von идти́ / е́хать: eine Richtung, mitten auf dem Weg. Typisch mit когда́: Когда́ я шёл домо́й, … = als ich gerade nach Hause ging, …\n"
      "Formen: шёл, шла, шли (unregelmäßig!) / е́хал, е́хала, е́хали.",
      ueb="{de.0}",
      de={"0": {"шёл": "ging gerade", "шла": "ging gerade", "шли": "gingen gerade", "ехал": "fuhr gerade",
                "ехала": "fuhr gerade", "ехали": "fuhren gerade"}})
regel("hodil", wahl("ходил", "ходила", "ходили", "ездил", "ездила", "ездили"),
      "ходи́л / е́здил – war dort (hin und zurück)",
      "Vergangenheit von ходи́ть / е́здить: einmal hin und wieder zurück – die Person ist jetzt wieder da. "
      "Вчера́ я ходи́л в кино́ = gestern war ich im Kino. Darum die Antwort auf „Где ты был?“.\n"
      "Auch: früher regelmäßig – Ра́ньше она́ е́здила на рабо́ту на авто́бусе.")
regel("idti_verlauf", r"(?<=(?:плинтус|труба|дорога|дорожка|лента|кабель|полоса)\s+)(?:идет|идут)(?=\s+вдоль(?![\p{L}]))", "идти́ – hier: verlaufen",
      "Von Linien, Leisten, Wegen oder Rohren sagt man auch идёт / иду́т: Sie verlaufen irgendwo entlang – niemand geht. Пли́нтус идёт вдоль стены́ = Die Fußleiste läuft an der Wand entlang.",
      ueb="{de.0}", de={"0": {"идёт": "verläuft", "идут": "verlaufen"}})
regel("idti", wahl("иду", "идёшь", "идёт", "идём", "идёте", "идут", "идти"), "идти́ – gehen (in eine Richtung)",
      "идти́ = gehen, zu Fuß und gerade unterwegs in eine Richtung: я иду́, ты идёшь, он идёт, они́ иду́т.\n"
      "Bei Zügen, Bussen und dem Unterricht sagt man auch идёт: по́езд идёт в Москву́, уро́к идёт.",
      ueb="{de.0}",
      de={"0": {"иду": "ich gehe", "идёшь": "du gehst", "идёт": "geht / läuft", "идём": "wir gehen", "идёте": "ihr geht / Sie gehen",
                "идут": "gehen", "идти": "gehen"}})
regel("ekhat", r"(?!еду\u0301)(?:е\u0301?ду|е\u0301?дешь|е\u0301?дет|е\u0301?дем|е\u0301?дете|е\u0301?дут|е\u0301?хать)", "е́хать – fahren (in eine Richtung)",
      "е́хать = fahren, gerade unterwegs in eine Richtung: я е́ду, ты е́дешь, он е́дет, они́ е́дут. Wohin? → в/на + Akkusativ.\n"
      "Regelmäßig oder hin und zurück: е́здить.",
      ueb="{de.0}",
      de={"0": {"еду": "ich fahre", "едешь": "du fährst", "едет": "er/sie/es fährt", "едем": "wir fahren",
                "едете": "ihr fahrt / Sie fahren", "едут": "sie fahren", "ехать": "fahren"}}, betont=True)
regel("hodit", wahl("хожу", "ходишь", "ходит", "ходим", "ходите", "ходят", "ходить", "езжу", "ездишь", "ездит", "ездим", "ездите", "ездят", "ездить"),
      "ходи́ть / е́здить – regelmäßig, hin und her",
      "ходи́ть (zu Fuß) und е́здить (fahren) beschreiben Bewegung, die sich wiederholt oder keine feste Richtung hat:\n"
      "regelmäßig – Я хожу́ в шко́лу ка́ждый день; hin und her – Кот хо́дит по цепи́ = der Kater geht auf der Kette (hin und her); ходи́ть по па́рку.\n"
      "Formen: хожу́, хо́дишь, хо́дит … / е́зжу, е́здишь, е́здит … Gerade jetzt in eine Richtung: идти́ / е́хать.",
      ueb="{de.0}",
      de={"0": {"хожу": "ich gehe", "ходишь": "du gehst", "ходит": "geht", "ходим": "wir gehen", "ходите": "ihr geht / Sie gehen",
                "ходят": "gehen", "ходить": "(zu Fuß) gehen", "езжу": "ich fahre", "ездишь": "du fährst", "ездит": "fährt",
                "ездим": "wir fahren", "ездите": "ihr fahrt / Sie fahren", "ездят": "fahren", "ездить": "fahren"}})
regel("priletet", wahl("прилетел", "прилетела", "прилетели", "прилетели", "приехал", "приехала", "приехали", "приедем", "прилетим"),
      "Ankommen (vollendet)",
      "при- bedeutet „an-, herbei-“: прилете́ть = (mit dem Flugzeug) ankommen, прие́хать = (mit dem Zug/Auto) ankommen.\n"
      "Vergangenheit nach dem Subjekt: он прилете́л, она́ прилете́ла, вы/они́ прилете́ли.\n"
      "Vollendet: Die Präsens-Endungen bedeuten Zukunft – мы прилети́м, мы прие́дем = wir werden ankommen.\nHier: {L}",
      ueb="{de.0}",
      de={"0": {"прилетел": "ist angekommen (geflogen)", "прилетела": "ist angekommen (geflogen)",
                "прилетели": "sind angekommen (geflogen)", "приехал": "ist angekommen", "приехала": "ist angekommen",
                "приехали": "sind angekommen", "приедем": "wir werden ankommen", "прилетим": "wir werden ankommen"}})
regel("perfekt_vergangen", rf"(?<np>{wahl('пришёл', 'пришла', 'пришло', 'пришли', 'потерял', 'потеряла', 'потеряли', 'нашёл', 'нашла', 'нашли', 'забыл', 'забыла', 'купил', 'купила', 'посадил', 'выросла', 'вырос', 'позвал', 'позвала', 'позвали', 'съели', 'съел', 'съела', 'дала', 'дал', 'отдал', 'отдала', 'взял', 'взяла', 'заказал', 'заказала', 'положил', 'положила', 'сказал', 'сказала', 'увидел', 'увидела', 'поймал', 'поймала', 'вытянули', 'вытащили', 'прошла', 'прошёл', 'прошло', 'прошли')})",
      "Vergangenheit",
      "Die Vergangenheit richtet sich nach dem Subjekt: männlich -л, weiblich -ла, sächlich -ло, Plural -ли (он потеря́л, она́ потеря́ла, оно́ потеря́ло, они́ потеря́ли).\n"
      "Einige Verben sind unregelmäßig: он пришёл, она́ пришла́, они́ пришли́ (der Stamm wechselt von -шёл zu -шл-); он нашёл, она́ нашла́. Bei вы́расти fehlt beim Mann sogar das -л: он вы́рос, она́ вы́росла.\n"
      "Bei „ich“ und „du“ zählt das eigene Geschlecht: я потеря́л (Mann), я потеря́ла (Frau).\nHier: {L}",
      ueb="{de.np}",
      de={"np": {"пришёл": "ist gekommen", "пришла": "ist gekommen", "пришло": "ist gekommen", "пришли": "sind gekommen",
                "потерял": "hat verloren", "потеряла": "hat verloren", "потеряли": "haben verloren",
                "нашёл": "hat gefunden", "нашла": "hat gefunden", "нашли": "haben gefunden",
                "забыл": "hat vergessen", "забыла": "hat vergessen", "купил": "hat gekauft", "купила": "hat gekauft",
                "посадил": "hat gepflanzt", "выросла": "ist gewachsen", "вырос": "ist gewachsen",
                "позвал": "hat gerufen", "позвала": "hat gerufen", "позвали": "haben gerufen",
                "съели": "haben gegessen", "съел": "hat gegessen", "съела": "hat gegessen",
                "дала": "hat gegeben", "дал": "hat gegeben", "отдал": "hat abgegeben", "отдала": "hat abgegeben",
                "взял": "hat genommen", "взяла": "hat genommen", "заказал": "hat bestellt", "заказала": "hat bestellt",
                "положил": "hat gelegt", "положила": "hat gelegt", "сказал": "hat gesagt", "сказала": "hat gesagt",
                "увидел": "hat gesehen", "увидела": "hat gesehen", "поймал": "hat gefangen", "поймала": "hat gefangen",
                "вытянули": "haben herausgezogen", "вытащили": "haben herausgezogen",
                "прошла": "ist vergangen", "прошёл": "ist vergangen", "прошло": "ist vergangen",
                "прошли": "sind vergangen"}})
regel("tyanet", wahl("тянет-потянет", "тянут-потянут"), "тя́нет-потя́нет – zieht und zieht",
      "Präsens von тяну́ть (ziehen): он тя́нет, они́ тя́нут. Das Märchen erzählt hier lebhaft in der Gegenwart, obwohl es Vergangenes ist.\n"
      "Die Doppelung mit по- malt die Mühe aus: „ziehen und ziehen“.",
      ueb="{de.0}", de={"0": {"тянет-потянет": "zieht und zieht", "тянут-потянут": "ziehen und ziehen"}})
regel("ne_bylo", rf"не\s+было\s+(?<np>{ADJP}{KEIN_NOMEN_ADV}{W})", "не́ было + Genitiv",
      "„Es gab kein … / … war nicht da“: Das Fehlende steht nach не́ было im Genitiv: нет хле́ба (jetzt) → не́ было хле́ба (damals).\n"
      "Das Verb bleibt immer бы́ло (sächlich), auch bei weiblichen oder männlichen Wörtern, und das не ist betont: не́ было сы́на, не́ было еды́.\n"
      "Mit у ist es „haben“: У него́ не́ было сы́на = Er hatte keinen Sohn.\nHier: {L}")
regel("bylo", wahl("было", "был", "была", "были"), "Vergangenheit von быть",
      "быть (sein): был (m), была́ (f), бы́ло (n), бы́ли (Pl). Im Präsens fällt „sein“ meist weg.\n"
      "Mit у: у меня́ бы́ло … = ich hatte … Bei Mengenangaben steht meist бы́ло.",
      ueb="{de.0}", de={"0": {"было": "war", "был": "war", "была": "war", "были": "waren"}})
regel("budete", wahl("будете", "будешь", "буду", "будет", "будем", "будут"), "Zukunft von быть",
      "бу́ду, бу́дешь, бу́дет … = werde, wirst, wird. Mit einem unvollendeten Infinitiv: Zukunft – Вы бу́дете плати́ть ка́ртой? = Werden Sie mit Karte zahlen?\n"
      "Beim Anbieten höflich: Чай бу́дете? = Möchten Sie Tee? (wörtlich „Werden Sie Tee (haben)?“). Beim Rechnen: Ско́лько бу́дет …? = Wie viel ist …?\n"
      "Ohne Infinitiv heißt es einfach „wird sein, findet statt“: Ле́кция бу́дет в аудито́рии = Die Vorlesung findet im Hörsaal statt.")
regel("hotet", "(?<w>" + wahl("хочу", "хочешь", "хочет", "хотим", "хотите", "хотят", "хотел бы", "хотела бы", "хотел", "хотела") + ")"
      + r"(?:\s+(?<inf>[\p{L}]+(?:ть|ти|чь)(?:ся)?)(?![\p{L}]))?",
      "хоте́ть = wollen (unregelmäßig)",
      "я хочу́, ты хо́чешь, он хо́чет, мы хоти́м, вы хоти́те, они́ хотя́т.\nHöflicher mit бы: я хоте́л бы (Mann) / хоте́ла бы (Frau) = ich hätte gern.\n"
      "?inf: Nach хоте́ть steht der Infinitiv ({inf}): Я хочу́ заказа́ть костю́м = Ich möchte einen Anzug bestellen. Was man bestellt, zurückgibt oder tauscht, steht im Akkusativ: Я хочу́ верну́ть ю́бку (ю́бка → ю́бку).",
      ueb="?inf:{de.w} … {de.inf}\n!inf:{de.w}",
      de={"w": {"хочу": "Ich möchte", "хочешь": "Du möchtest", "хочет": "Er/Sie möchte", "хотим": "Wir möchten",
                "хотите": "Sie möchten", "хотят": "Sie möchten", "хотел бы": "Ich möchte", "хотела бы": "Ich möchte",
                "хотел": "Er wollte", "хотела": "Sie wollte"},
          "inf": {"вернуть": "zurückgeben", "выпить": "trinken", "заказать": "bestellen", "знать": "wissen",
                  "обменять": "umtauschen", "узнать": "erfahren", "купить": "kaufen", "посмотреть": "ansehen",
                  "примерить": "anprobieren", "взять": "nehmen", "заплатить": "bezahlen", "спросить": "fragen",
                  "поменять": "tauschen", "позвонить": "anrufen", "сделать": "machen", "сесть": "sich setzen",
                  "пойти": "gehen", "поехать": "fahren", "есть": "essen", "пить": "trinken", "ехать": "fahren",
                  "идти": "gehen", "отдохнуть": "sich erholen", "увидеть": "sehen"}})
regel("ostalos", wahl("осталось", "остался", "осталась", "остались") + r"(?!\s+(?:лежать|стоять|висеть|сидеть)(?![\p{L}]))", "оста́ться = übrig bleiben",
      "Bei ско́лько und Mengenangaben steht das Verb sächlich im Singular: ско́лько оста́лось? – оста́лось пять.")
regel("ne_zakhodit", r"не\s+заходите(?=\s+за\s)", "не + Befehlsform (Verbot)",
      "Не заходи́те за … = Treten Sie nicht über … (hinaus). не vor der Befehlsform ist ein Verbot. заходи́ть heißt sonst „hineingehen, vorbeikommen“, mit за „hinter etwas treten“.",
      ueb="Treten Sie nicht")
regel("imperativ", wahl("дайте", "дай", "покажите", "покажи", "положите", "положи", "купите", "купи", "нарежьте", "нарежь",
                        "откройте", "открой", "проходите", "проходи", "повторите", "повтори", "возьмите", "возьми",
                        "подождите", "подожди", "садитесь", "садись", "пишите", "пиши", "читайте", "читай", "прочитай",
                        "прочитайте", "слушайте", "слушай", "посмотрите", "посмотри", "идите", "иди", "входите",
                        "предъявите", "поставьте", "поставь", "налейте", "налей", "принесите", "принеси", "взвесьте",
                        "приходите", "заходите", "проверьте", "пройдите", "подойдите", "откройте", "закройте", "закрой", "покажите", "встаньте", "встань", "сядьте", "сядь"),
      "Befehlsform (Imperativ)",
      "Mit -те: höflich (Sie) oder an mehrere – Да́йте, Покажи́те, Откро́йте.\nOhne -те: an eine Person, die man duzt – Дай, Покажи́, Откро́й.\nMit пожа́луйста wird daraus eine freundliche Bitte.",
      ueb="{de.0}",
      de={"0": {"дайте": "Geben Sie …", "дай": "Gib …", "покажите": "Zeigen Sie …", "покажи": "Zeig …",
                "положите": "Legen Sie … hin", "положи": "Leg … hin", "купите": "Kaufen Sie …", "купи": "Kauf …",
                "нарежьте": "Schneiden Sie … auf", "нарежь": "Schneid … auf", "откройте": "Öffnen Sie …", "открой": "Öffne …",
                "проходите": "Kommen Sie durch / herein", "проходи": "Komm durch / herein", "повторите": "Wiederholen Sie",
                "повтори": "Wiederhole", "возьмите": "Nehmen Sie …", "возьми": "Nimm …", "подождите": "Warten Sie",
                "подожди": "Warte", "садитесь": "Setzen Sie sich", "садись": "Setz dich", "пишите": "Schreiben Sie",
                "пиши": "Schreib", "читайте": "Lesen Sie", "читай": "Lies", "прочитай": "Lies", "прочитайте": "Lesen Sie",
                "слушайте": "Hören Sie zu", "слушай": "Hör zu", "посмотрите": "Schauen Sie", "посмотри": "Schau",
                "идите": "Gehen Sie", "иди": "Geh", "входите": "Treten Sie ein", "предъявите": "Zeigen Sie … vor",
                "поставьте": "Stellen Sie … hin", "поставь": "Stell … hin", "налейте": "Gießen Sie … ein",
                "налей": "Gieß … ein", "закройте": "Schließen Sie …", "закрой": "Schließ …", "принесите": "Bringen Sie …", "принеси": "Bring …", "взвесьте": "Wiegen Sie … ab",
                "приходите": "Kommen Sie", "заходите": "Kommen Sie vorbei", "проверьте": "Prüfen Sie …",
                "пройдите": "Gehen Sie (weiter)", "подойдите": "Kommen Sie heran", "встаньте": "Stehen Sie auf",
                "встань": "Steh auf", "сядьте": "Setzen Sie sich", "сядь": "Setz dich"}})
regel("refl", r"[\p{L}]{3,}(?:ся|сь)(?<!(?:вся|ось|гусь|лось|рысь|высь|подпись|рукопись|здесь|весь|смесь|взвесь|надпись|летопись|запись|роспись|опись))", "Reflexives Verb (-ся/-сь)",
      "-ся (nach Konsonant) bzw. -сь (nach Vokal) ist das russische „sich“. Oft hat das deutsche Verb kein „sich“: учи́ться (lernen), начина́ться (anfangen), находи́ться (sich befinden).\n"
      "Es kann auch passivisch klingen: Объявля́ется поса́дка = das Boarding wird ausgerufen; рейс заде́рживается = der Flug verspätet sich (wird aufgehalten).")

# ------------------------------------------------------------------ Namen, Adjektive, Kleinwörter
regel("otchestvo", r"[\p{L}]+(?:ович|евич|овна|евна|ична|инична)", "Vatersname (о́тчество)",
      "Der Vatersname wird aus dem Vornamen des Vaters gebildet: -ович/-евич für Söhne, -овна/-евна für Töchter.\n"
      "Пётр → Петро́вич / Петро́вна, Никола́й → Никола́евич / Никола́евна. Höflich: Vorname + Vatersname (Мари́я Ива́новна).")
regel("imeni", r"имени\s+[\p{L}-]+", "и́мени + Genitiv = benannt nach",
      "и́мени … = „namens …“, benannt nach einer Person: МГУ и́мени Ломоно́сова = Moskauer Universität, benannt nach Lomonossow.\n"
      "Der Name steht im Genitiv: Ломоно́сов → Ломоно́сова, Пу́шкин → Пу́шкина.")
# Раско́льникова / Карама́зова stehen in der Literatur als Genitiv/Akkusativ eines Mannes
regel("familienname_f", r"(?<!(?:романе|роман|романа|рассказ|рассказы|пьеса|пьесы|гражданина|пассажира|музей|музее)\s)(?!(?:Раскольникова|Карамазова|Ломоносова|Менделеева|Голова)(?![\p{L}]))[А-Я][\p{L}]{2,}(?:ова|ева)", "Familienname, weiblich",
      "Frauen tragen die weibliche Form des Familiennamens: Во́лков → Во́лкова, Петро́в → Петро́ва, Кузнецо́в → Кузнецо́ва.",
      gross=True)
KEINWORT = r"(?!(?:и|или|а|но|в|во|на|с|со|по|из|до|у|к|за|о|не|это|как|что|мало|много|нет|тоже|очень|можно|нельзя|надо|нужно)(?![\p{L}]))"
# Kurzformen als Aussage („Приме́рочная свобо́дна“) sind kein Nomen hinter dem Adjektiv
KEIN_KURZ = (r"(?!(?:свободен|свободна|свободно|свободны|занят|занята|занято|заняты|открыт|открыта|открыто|открыты|закрыт|закрыта|"
             r"закрыто|закрыты|готов|готова|готово|готовы|пуст|пуста|пусто|пусты|нужен|нужна|нужно|нужны|там|здесь|тут|"
             r"стал|стала|стали|был|была|было|были|ушла|ушли|ушёл|пришёл|пришли|пришла|взял|взяла|взяли|" + VERBEN_NIE_NOMEN + r")(?![\p{L}]))")
ADJ_ENDUNG = r"(?:ый|ий|ой|ая|яя|ое|ее|ые|ие|ую|юю|ого|его|ом|ем|ым|им|ых|их)"
regel("demonstrativ", rf"(?<dem>этот|эта|эти|этого|этой|этом|эту|этим|этих)\s+(?<np>(?:[\p{{L}}]+{ADJ_ENDUNG}\s+)?{KEINWORT}[\p{{L}}-]{{2,}})"
                      rf"|это\s+[\p{{L}}]+(?:ое|ее)\s+{KEINWORT}[\p{{L}}-]{{2,}}"
                      rf"|(?<=(?:стоит|стоят|нравится|возьму|беру)\s)это\s+{KEINWORT}[\p{{L}}-]{{2,}}",
      "э́тот / э́та / э́то / э́ти = dieser",
      "Das Demonstrativ richtet sich wie ein Adjektiv nach dem Nomen: э́тот се́рый костю́м (m), э́та бе́лая руба́шка (f), э́то пальто́ (n), э́ти брю́ки (Pl).\n"
      "Steht э́то allein am Satzanfang, heißt es dagegen „das (ist)“: Э́то мой брат.")
ADJ_M_TEXT = ("Das Adjektiv richtet sich nach dem Nomen. Männliche Endung: -ый/-ий (betont -о́й) – sie passt nur zu männlichen Nomen: кра́сный чемода́н, си́ний рюкза́к, большо́й паке́т.\n"
              "Weiblich: -ая/-яя, sächlich: -ое/-ее, Plural: -ые/-ие.\n" + GESCHLECHT)
regel("adj_m", r"(?:(?!(?:дмитрий|василий|геннадий|евгений|григорий|аркадий|анатолий|виталий|юрий)(?![\p{L}]))[\p{L}]+(?:ый|ий)\s+)+(?!(?:привез|собрал|собирал)(?![\p{L}]))" + KEINWORT + KEIN_KURZ + r"[\p{L}-]{2,}",
      "Adjektiv: männliche Endung", ADJ_M_TEXT)
regel("adj_m_oj", r"(?:(?!(?:зимо\u0301й|весно\u0301й|закро\u0301й|откро\u0301й|накро\u0301й|промо\u0301й|геро\u0301й|отбо\u0301й|помо\u0301й|страно\u0301й|часово\u0301й(?!\s+по\u0301яс))(?![\p{L}\u0301]))[\p{L}\u0301]+о\u0301й\s+)+(?!(?:и|или|а|но|в|на|с|не|о\u0301чень|то\u0301же|уже\u0301|ещё|так|совсе\u0301м|победи\u0301л|победи\u0301ли|постро\u0301ил|постро\u0301или)(?![\p{L}\u0301]))(?![\p{L}\u0301-]*[ыи]\u0301?(?![\p{L}\u0301-]))[\p{L}\u0301-]{2,}", "Adjektiv: männliche Endung", ADJ_M_TEXT, betont=True)
regel("adj_f", r"(?:[\p{L}]+(?:ая|яя)\s+)+" + KEINWORT + KEIN_KURZ + r"[\p{L}-]{2,}", "Adjektiv: weibliche Endung",
      "Das Adjektiv richtet sich nach dem Nomen. Weibliche Endung: -ая/-яя – sie passt nur zu weiblichen Nomen: больша́я су́мка, си́няя ку́ртка.\n"
      "Männlich: -ый/-ий/-о́й, sächlich: -ое/-ее, Plural: -ые/-ие. Als Objekt (Akkusativ) wird -ая zu -ую: Я ищу́ чёрную ю́бку.\n" + GESCHLECHT)
regel("adj_akk_f", r"(?:[\p{L}]+(?:ую|юю)\s+)+" + KEINWORT + r"[\p{L}-]{2,}", "Adjektiv im Akkusativ: weibliche Endung",
      "Als Objekt (Akkusativ) enden weibliche Adjektive auf -ую/-юю, das Nomen auf -у/-ю: Я ищу́ чёрную ю́бку, си́нюю ку́ртку.\n"
      "Das passt nur zu weiblichen Nomen im Singular. Bei männlichen Sachen und im Plural bleibt die Form wie im Nominativ: Я ищу́ бе́лый сви́тер, си́ние брю́ки.")
regel("adj_n", r"(?:(?!(?:вкуснее|удобнее|быстрее|интереснее|теплее|умнее|важнее|труднее|красивее|сильнее|холоднее|длиннее)(?![\p{L}]))[\p{L}]+(?:ое|ее)\s+)+" + KEINWORT + KEIN_KURZ + r"[\p{L}-]{2,}", "Adjektiv: sächliche Endung",
      "Das Adjektiv richtet sich nach dem Nomen. Sächliche Endung: -ое/-ее – sie passt nur zu sächlichen Nomen: большо́е окно́, голубо́е мо́ре, кра́сное пла́тье.\n"
      "Männlich: -ый/-ий/-о́й, weiblich: -ая/-яя, Plural: -ые/-ие.\n" + GESCHLECHT)
regel("adj_pl", r"(?:(?!впервые)[\p{L}]+(?:ые|[кгхжшчщ]ие)\s+)+(?!(?:говорят|спрашивали|накрывает|написали|умнее|фонендоскопом)(?![\p{L}]))" + KEINWORT + KEIN_KURZ + r"[\p{L}-]{2,}", "Adjektiv + Nomen (Plural)",
      "Im Plural enden Adjektive auf -ые/-ие – für alle Geschlechter gleich: почто́вые я́щики, но́вые уче́бники.")
regel("eto", r"это", "Э́то = das (ist)",
      "Э́то … = Das ist …: Im Präsens fällt „ist“ weg. э́то bleibt immer gleich, egal ob danach ein Mann, eine Frau oder ein Ding kommt.",
      ueb="das (ist)")
regel("vot_hier", r"вот\s+здесь", "Вот здесь = genau hier",
      "Вот zeigt auf etwas Nahes: вот здесь = genau hier, gleich hier (wörtlich „da – hier“). Gegenstück zu вон там = dort drüben.\n"
      "Dahinter steht kein Nomen im Nominativ – здесь ist ein Ortswort.",
      ueb="genau hier")
regel("von_tam", r"вон\s+там", "Вон там = dort drüben",
      "Вон zeigt auf etwas Entferntes: вон там = dort drüben (man zeigt mit der Hand dorthin). Gegenstück zu вот здесь = gleich hier.\n"
      "Ohne Zeigen sagt man nur там (dort): Там, позади́ вас.",
      ueb="dort drüben")
regel("vot", r"вот", "Вот = hier ist / da ist",
      "Zeigewort: Вот па́спорт. = Hier ist der Pass. Danach steht der Nominativ.",
      ueb="hier ist / da ist")
regel("est_chto", r"(?<wem>мне|тебе|вам|нам|ему|ей)\s+есть\s+что\s+(?<inf>[\p{L}]+)", "есть что + Infinitiv",
      "Вам есть что деклари́ровать? = Haben Sie etwas zu verzollen? (wörtlich „Ist Ihnen etwas zu deklarieren?“). Die Person steht im Dativ: {wem}.\n"
      "Die Antwort „nichts“: Мне не́чего деклари́ровать.",
      ueb="{de.wem} etwas zu {de.inf}?",
      de={"wem": {"вам": "Haben Sie", "тебе": "Hast du", "мне": "Habe ich", "нам": "Haben wir", "ему": "Hat er", "ей": "Hat sie"},
          "inf": {"декларировать": "verzollen"}})
regel("est", r"есть", "есть = es gibt / ist da",
      "есть ist die Präsensform von быть (sein) im Sinne von „es gibt, ist vorhanden“: Да, есть сестра́ = Ja, ich habe eine Schwester.\n"
      "Achtung: есть heißt auch „essen“ (я ем, ты ешь).")


# ------------------------------------------------------------------ weitere Muster (Aussagen, Kurzformen, Adverbien)
regel("kurzform", wahl("открыт", "открыта", "открыто", "открыты", "закрыт", "закрыта", "закрыто", "закрыты", "готов", "готова",
                       "готово", "готовы", "нужен", "нужна", "нужно", "нужны", "пуст", "пуста", "пусто", "пусты", "свободен",
                       "свободна", "свободно", "свободны", "занят", "занята", "занято", "заняты", "рад", "рада", "рады"),
      "Kurzform des Adjektivs",
      "Kurzformen stehen nur als Aussage („ist …“) und richten sich nach dem Subjekt: m ohne Endung, f -а, n -о, Pl -ы.\n"
      "ну́жен / нужна́ / ну́жно / нужны́: Чек ну́жен? Мне нужна́ ка́рта. откры́т / откры́та: Ка́сса откры́та.\n"
      "Wer etwas braucht, steht im Dativ: Мне ну́жен костю́м = Ich brauche einen Anzug (wörtlich „mir ist ein Anzug nötig“).",
      ueb="{de.0}",
      de={"0": {"открыт": "geöffnet", "открыта": "geöffnet", "открыто": "geöffnet", "открыты": "geöffnet",
                "закрыт": "geschlossen", "закрыта": "geschlossen", "закрыто": "geschlossen", "закрыты": "geschlossen",
                "готов": "fertig", "готова": "fertig", "готово": "fertig", "готовы": "fertig",
                "нужен": "nötig", "нужна": "nötig", "нужно": "nötig", "нужны": "nötig",
                "пуст": "leer", "пуста": "leer", "пусто": "leer", "пусты": "leer",
                "свободен": "frei", "свободна": "frei", "свободно": "frei", "свободны": "frei",
                "занят": "besetzt", "занята": "besetzt", "занято": "besetzt", "заняты": "besetzt",
                "рад": "froh", "рада": "froh", "рады": "froh"}})
regel("instr_mittel", r"(?<!(?<![\p{L}])(?:с|со|за|под|над|перед|между)\s+(?:[\p{L}]+(?:ой|ей)\s+)*)" + wahl("наличными", "картой", "ручкой", "линейкой", "лопатой", "пилой", "отвёрткой", "салфеткой"), "Instrumental: womit?",
      "Das Mittel steht im Instrumental, ohne Präposition: нали́чными (bar, wörtlich „mit Bargeld“), ка́ртой (mit Karte), ру́чкой (mit dem Stift), лопа́той (mit der Schaufel).",
      ueb="{de.0}", de={"0": {"наличными": "bar", "картой": "mit Karte", "ручкой": "mit dem Stift", "линейкой": "mit dem Lineal", "лопатой": "mit der Schaufel", "пилой": "mit der Säge", flach("отвёрткой"): "mit dem Schraubenzieher", "салфеткой": "mit der Serviette"}})
regel("instr_zeit", wahl("днём", "ночью", "утром", "вечером", "летом", "зимой", "весной", "осенью"), "Instrumental: wann?",
      "Tageszeiten und Jahreszeiten stehen im Instrumental ohne Präposition: у́тром (morgens), днём (tagsüber), ве́чером, но́чью; ле́том, зимо́й, весно́й, о́сенью.",
      ueb="{de.0}",
      de={"0": {"днём": "tagsüber", "ночью": "nachts", "утром": "morgens", "вечером": "abends", "летом": "im Sommer",
                "зимой": "im Winter", "весной": "im Frühling", "осенью": "im Herbst"}})
regel("richtung", wahl("туда", "сюда", "обратно", "налево", "направо", "наверх", "вниз", "домой"), "Richtung: wohin?",
      "Richtungswörter beantworten „wohin?“: туда́ (dorthin), сюда́ (hierher), обра́тно (zurück), нале́во/напра́во (nach links/rechts), наве́рх/вниз (nach oben/unten), домо́й (nach Hause).\n"
      "Zum Vergleich „wo?“: там, здесь, сле́ва/спра́ва, наверху́/внизу́, до́ма.",
      ueb="{de.0}",
      de={"0": {"туда": "dorthin", "сюда": "hierher", "обратно": "zurück", "налево": "nach links", "направо": "nach rechts",
                "наверх": "nach oben", "вниз": "nach unten", "домой": "nach Hause"}})
regel("dativ_inf", r"(?<wem>вам|тебе|мне)\s+[\p{L}]+(?:ть|ти|чь)(?![\p{L}])", "Dativ + Infinitiv",
      "„{wem} + Infinitiv“ fragt, ob etwas getan werden soll: Вам наре́зать? = Soll ich es Ihnen aufschneiden? – kurz und höflich, ohne „soll ich“.",
      ueb="{de.0}", de={"0": {"вам нарезать": "Soll ich es Ihnen aufschneiden?", "вам помочь": "Kann ich Ihnen helfen?"}})
regel("nechego", r"(?:мне|тебе|вам|нам)\s+не\s+нечего|(?:мне|тебе|вам|нам)\s+нечего\s+[\p{L}]+", "не́чего + Infinitiv",
      "Мне не́чего деклари́ровать = Ich habe nichts zu verzollen (wörtlich „mir ist nichts zu deklarieren“). Die Person steht im Dativ.",
      ueb="{de.0}", de={"0": {"мне нечего декларировать": "Ich habe nichts zu verzollen"}})
regel("nibud", r"[\p{L}]+-нибудь", "-нибудь = irgend-",
      "что́-нибудь (irgendetwas), кто́-нибудь (irgendjemand), где́-нибудь (irgendwo). Что́-нибудь ещё? = Sonst noch etwas?",
      ueb="{de.0}", de={"0": {"что-нибудь": "irgendetwas", "кто-нибудь": "irgendjemand", "где-нибудь": "irgendwo",
                              "куда-нибудь": "irgendwohin", "когда-нибудь": "irgendwann"}})
regel("pomogat", wahl("помогает", "помогают", "помогать", "помогите", "помоги"), "помога́ть + Dativ",
      "Wem hilft man? Im Russischen steht die Person im Dativ: помога́ет пассажи́рам (den Fahrgästen), помоги́те мне.",
      ueb="{de.0}",
      de={"0": {"помогает": "hilft", "помогают": "helfen", "помогать": "helfen", "помогите": "Helfen Sie", "помоги": "Hilf"}})
regel("zhdat_gen", r"(?:ждет|ждут|жду|ждать|ждем)(?=\s+(?:письма|мира|ответа|чуда|весны|лета)(?![\p{L}]))|(?<=(?:мира|письма|чуда)\s)(?:ждет|ждут|жду|ждем)",
      "ждать + Genitiv: auf etwas Unbestimmtes warten",
      "ждать steht ohne Präposition. Wartet man auf etwas, das noch nicht greifbar ist (Frieden, ein Brief, ein Wunder), steht der Genitiv: ждать ми́ра (auf Frieden warten), ждать письма́ (auf einen Brief warten).\n"
      "Bei etwas Bestimmtem oder bei Personen steht der Akkusativ: ждёт бага́ж, ждать ма́му.",
      ueb="{de.0}", de={"0": {"ждёт": "wartet auf", "ждут": "warten auf", "жду": "ich warte auf", "ждать": "warten auf", "ждём": "wir warten auf"}})
regel("zhdat", wahl("ждёт", "ждут", "жду", "ждать", "ждём"), "ждать + Akkusativ",
      "ждать (warten auf) steht ohne Präposition: ждёт бага́ж = wartet auf das Gepäck. Bei Unbestimmtem auch Genitiv: ждать по́езда.\n"
      "Bei Personen steht der Akkusativ: ждать пассажи́ра. Weibliche auf -а/-я bekommen -у/-ю: ма́ма → ждать ма́му. Männliche belebte Wörter sehen dann wie der Genitiv aus (пассажи́р → пассажи́ра, Ивано́в → Ивано́ва). Вас ждут = man erwartet Sie.",
      ueb="{de.0}",
      de={"0": {"ждёт": "wartet auf", "ждут": "warten auf", "жду": "ich warte auf", "ждать": "warten auf", "ждём": "wir warten auf"}})
regel("pron_akk", r"(?:(?<akk>его|её|ее|их)|(?<nom>он|она|оно|они))\s+(?:возьму|беру|куплю|покупаю)",
      "Pronomen als Objekt: Akkusativ",
      "Das Objekt steht im Akkusativ: он / оно́ → его́ (gesprochen „jiwó“), она́ → её, они́ → их. Я его́ возьму́ = Ich nehme ihn / es.\n"
      "?nom: Die Nominativform ({nom}) passt hier nicht – sie ist das Subjekt (wer?).\n"
      "возьму́ ist vollendet: Präsens-Endung, aber Bedeutung Zukunft („ich werde nehmen“).")
regel("mnogo_malo", rf"(?:(?:этого|этих)\s+)?(?:мало|много)(?:\s+{NOMEN})?", "мно́го / ма́ло + Genitiv",
      "мно́го (viel) und ма́ло (wenig) verlangen den Genitiv: мно́го проду́ктов (viele Lebensmittel), ма́ло вре́мени (wenig Zeit).\n"
      "Э́того ма́ло = Das ist zu wenig (wörtlich „davon wenig“).")
regel("vollendet_futur", wahl("принесу", "принесём", "возьму", "куплю", "положу", "дам", "скажу", "позвоню", "покажу", "проверю"),
      "Vollendetes Verb = Zukunft",
      "Vollendete Verben haben kein Präsens: Ihre Präsens-Endungen bedeuten Zukunft. Сейча́с принесу́ = Ich bringe es gleich.",
      ueb="{de.0}",
      de={"0": {"принесу": "ich bringe", "принесём": "wir bringen", "возьму": "ich nehme", "куплю": "ich kaufe",
                "положу": "ich lege", "дам": "ich gebe", "скажу": "ich sage", "позвоню": "ich rufe an",
                "покажу": "ich zeige", "проверю": "ich prüfe"}})
regel("genitiv_attr", wahl("дата рождения", "место рождения", "цель поездки", "розыск багажа", "доска объявлений", "расписание уроков",
                           "зал ожидания", "песня вороны", "конец урока", "конце урока", "конце зала", "тумане моря",
                           "начальник поезда", "номер вагона", "номер места"),
      "Nomen + Genitiv = „… des …“",
      "Das zweite Nomen steht im Genitiv und bestimmt das erste näher: да́та рожде́ния = Datum der Geburt (Geburtsdatum), расписа́ние уро́ков = Plan der Stunden (Stundenplan).\n"
      "Im Deutschen wird daraus oft ein zusammengesetztes Wort.",
      ueb="{de.0}",
      de={"0": {"дата рождения": "Geburtsdatum", "место рождения": "Geburtsort", "цель поездки": "Reisezweck",
                "розыск багажа": "Gepäckermittlung", "доска объявлений": "Anzeigetafel", "расписание уроков": "Stundenplan",
                "зал ожидания": "Wartesaal", "песня вороны": "Lied der Krähe", "конец урока": "Ende der Stunde",
                "конце урока": "am Ende der Stunde", "конце зала": "am Ende des Saals", "тумане моря": "im Nebel des Meeres",
                "начальник поезда": "Zugchef", "номер вагона": "Wagennummer", "номер места": "Platznummer"}})
regel("dobro_pozh", r"добро\s+пожаловать", "Willkommen!",
      "Feste Begrüßungsformel. Wohin? → в/на + Akkusativ: Добро́ пожа́ловать в Москву́!",
      ueb="Herzlich willkommen")
regel("spasibo_bolshoe", r"спасибо\s+большое|большое\s+спасибо", "Vielen Dank!",
      "спаси́бо ist sächlich, darum большо́е (nicht большо́й): Спаси́бо большо́е! = Vielen Dank!",
      ueb="Vielen Dank")
regel("privet_poka", wahl("привет", "пока"), "Hallo / Tschüss (du)",
      "Приве́т (Hallo) und Пока́ (Tschüss) sagt man nur zu Freunden, Kindern, Familie. Höflich: Здра́вствуйте / До свида́ния.")
regel("ne_verb", r"не\s+(?:курю|курит|надо|знаю|понимаю|пришёл|пришла|пришли|работает|могу)", "не = nicht",
      "не steht direkt vor dem Wort, das verneint wird – meist vor dem Verb: Я не курю́ = Ich rauche nicht. Мой чемода́н не пришёл.",
      ueb="{de.0}",
      de={"0": {"не курю": "ich rauche nicht", "не курит": "er/sie raucht nicht", "не надо": "nicht nötig",
                "не знаю": "ich weiß nicht", "не понимаю": "ich verstehe nicht", "не пришёл": "ist nicht gekommen",
                "не пришла": "ist nicht gekommen", "не пришли": "sind nicht gekommen", "не работает": "funktioniert nicht",
                "не могу": "ich kann nicht"}})
regel("imperativ2", wahl("нажми", "нажмите", "не волнуйтесь", "проходите"), "Befehlsform (Imperativ)",
      "Mit -те: höflich (Sie) oder an mehrere; ohne -те: an eine Person, die man duzt. Не волну́йтесь = Machen Sie sich keine Sorgen.",
      ueb="{de.0}",
      de={"0": {"нажми": "Drück …", "нажмите": "Drücken Sie …", "не волнуйтесь": "Machen Sie sich keine Sorgen",
                "проходите": "Kommen Sie durch / herein"}})
regel("partizip_kurz", wahl("отменён", "отменена", "отменено", "отменены", "задержан", "задержана", "задержано", "задержаны",
                            "запрещён", "запрещена", "запрещено", "запрещены", "изменён", "изменена", "изменено", "изменены"),
      "Kurzform des Partizips (Zustand)",
      "Die Kurzform des Partizips sagt, in welchem Zustand etwas ist, und richtet sich nach dem Subjekt: рейс (m) отменён = der Flug ist gestrichen, поса́дка (f) отменена́, куре́ние (n) запрещено́ = Rauchen ist verboten, вы́ход (m) изменён = das Gate wurde geändert.\n"
      "Endungen: m ohne Endung (-ён/-ан), f -а, n -о, Plural -ы. Typisch auf Tafeln und in Durchsagen: заде́ржан, отменён.",
      ueb="{de.0}",
      de={"0": {"отменён": "gestrichen", "отменена": "gestrichen", "отменено": "gestrichen", "отменены": "gestrichen",
                "задержан": "verspätet", "задержана": "verspätet", "задержано": "verspätet", "задержаны": "verspätet",
                "запрещён": "verboten", "запрещена": "verboten", "запрещено": "verboten", "запрещены": "verboten",
                "изменён": "geändert", "изменена": "geändert", "изменено": "geändert", "изменены": "geändert"}})
regel("ne_imperativ", r"не\s+(?:оставляйте|оставляй|курите|кури|забывайте|забывай|опаздывайте|опаздывай|трогайте|трогай)(?![\p{L}])",
      "Verbot: не + unvollendeter Imperativ",
      "Ein Verbot wird mit не und dem Imperativ des unvollendeten Verbs gebildet: Не оставля́йте бага́ж без присмо́тра = Lassen Sie das Gepäck nicht unbeaufsichtigt.\n"
      "Die Bitte „tun Sie es“ steht dagegen meist im vollendeten Aspekt: Оста́вьте бага́ж здесь. Höflich mit пожа́луйста.",
      ueb="{de.0}",
      de={"0": {"не оставляйте": "Lassen Sie … nicht zurück", "не оставляй": "Lass … nicht zurück",
                "не курите": "Rauchen Sie nicht", "не кури": "Rauch nicht", "не забывайте": "Vergessen Sie nicht",
                "не забывай": "Vergiss nicht", "не опаздывайте": "Kommen Sie nicht zu spät",
                "не опаздывай": "Komm nicht zu spät", "не трогайте": "Berühren Sie … nicht", "не трогай": "Fass … nicht an"}})
regel("ne_zabud", r"не\s+(?:забудьте|забудь)(?![\p{L}])", "не забу́дь(те) = Vergiss / Vergessen Sie nicht",
      "Eine Erinnerung oder Warnung vor einem Versehen steht mit не und dem vollendeten Imperativ: Не забу́дьте шарф! (забы́ть).\n"
      "Ein Verbot oder eine allgemeine Regel nimmt dagegen den unvollendeten: Не забыва́йте о пра́вилах.",
      ueb="{de.0}", de={"0": {"не забудьте": "Vergessen Sie nicht", "не забудь": "Vergiss nicht"}})
regel("unbestimmt_pers", wahl("просят", "продают"), "„man“ = 3. Person Plural ohne они́",
      "Wenn nicht wichtig ist, wer handelt, steht das Verb in der 3. Person Plural ohne Subjekt: В кио́ске продаю́т ко́фе = Im Kiosk verkauft man Kaffee. Пассажи́ров про́сят подойти́ … = Die Fluggäste werden gebeten, zu kommen …\n"
      "Im Deutschen entspricht „man“ oder das Passiv.",
      ueb="{de.0}", de={"0": {"просят": "man bittet", "продают": "man verkauft"}})


# Beinamen und Titel: kein „Nomen ist …“ – vor praedikativ
regel("beiname", r"(?:иван|петр|василий|николай|александр|павел|федор|алексей)\s+(?:первый|второй|третий|четвертый|пятый|великий|грозный|блаженный)(?![\p{L}])", "Beiname und Herrscherzahl",
      "Die Ordnungszahl oder der Beiname steht hinter dem Namen: Ива́н Тре́тий = Iwan der Dritte, Пётр Пе́рвый = Peter der Erste, Васи́лий Блаже́нный = Wassili der Selige. "
      "Es ist kein Satz mit „ist“. Beide Wörter werden gebeugt: при Ива́не Тре́тьем = unter Iwan dem Dritten.")
regel("papa_rimskij", r"папа\s+римский", "па́па ри́мский = der Papst",
      "Feste Bezeichnung, wörtlich „römischer Papa“: па́па ри́мский = der Papst. Das Adjektiv steht hier hinter dem Nomen. па́па ist männlich, obwohl es auf -а endet.",
      ueb="der Papst")
regel("praedikativ", r"(?<np>" + KEINWORT + r"(?!(?:написал|написала|дает|моют|бывает|выбирает|думают|ловят|работал|руководили|управлять|развил|свечу|чем|считает|владычицей|быть|стать|насыпь|насыпьте|насыпают|называют|говорят|говорит|говорил|говорили|выбирают|звонили|послушаем|любит|люблю|покорми|двигайте|значит|номер|номера|очень|тоже|так|совсем|мне|тебе|вам|ему|ей|нам|им|же|только|потом|спасибо|колонны|поезда)(?![\p{L}]))(?![\p{L}-]*(?:ой|ую|юю|ого|его|ому|ему|ыми|ими|ых|их)(?![\p{L}]))[\p{L}-]{2,})\s+(?:(?<wem>мне|тебе|вам|ему|ей|нам|им)\s+)?(?:очень\s+)?(?!(?:детская|столовая|прихожая|мастерская|гостиная|ванная|кладовая|больничный|гравий|попугая|чая|заранее|полезнее|калорийнее|важнее|ручкой|отвёрткой|отверткой|пилой|лопатой|салфеткой|водой|рукой|линейкой|парой|скорой|думой|дмитрий|василий|геннадий|евгений|григорий|аркадий|анатолий|виталий|юрий|покой|невский|донской|достоевский|толстой|грозный|стравинский|нижинский|мусоргский|чайковский|бессмертный|священная|быстрее|пирожное|метлой|действие|мудрый|великая|великий|первый|принцессой|спичкой|собой|гораздо|отношений|ложкой|скалкой|лопаткой|вилкой|тряпкой|губкой|крышкой|ножкой|щёткой|щеткой|мышкой|[\p{L}]*(?:ани|яни|ени|ти)е|[\p{L}]*ций)(?![\p{L}]))(?<adj>[\p{L}]+(?:ый|ий|ой|ая|яя|ое|ее|ые|ие))(?=\s*[.!?]|$)", "Adjektiv als Aussage",
      "Nomen + Adjektiv ohne „ist“: Стол кру́глый = Der Tisch ist rund. Im Präsens fällt „sein“ weg.\n"
      "Das Adjektiv richtet sich trotzdem nach dem Nomen: стол кру́глый (m), ку́ртка тёплая (f), окно́ большо́е (n), бана́ны жёлтые (Pl).\n"
      "?wem: {wem} (Dativ) = für mich/dich …: Он мне большо́й = Er ist mir (zu) groß. Genauer sagt man mit der Kurzform: Он мне вели́к.\n"
      "In Gedichten steht das Adjektiv auch einfach hinter dem Nomen: кот учёный = der gelehrte Kater.")

# ------------------------------------------------------------------ Grundformen  (Grundform: Formen, durch | getrennt)
LEXIKON = """
Москва́: москве|москву|москвы
Каза́нь: казани
Яросла́вль: ярославле|ярославля
Ни́жний Но́вгород: нижнем новгороде|нижнего новгорода
Екатеринбу́рг: екатеринбурге|екатеринбурга
Владивосто́к: владивостоке|владивостока
Санкт-Петербу́рг: санкт-петербурге|санкт-петербурга
Берли́н: берлине|берлина
Мю́нхен: мюнхене|мюнхена
Фра́нкфурт: франкфурте|франкфурта
Цю́рих: цюрихе|цюриха
Ве́на: вене|вены
Га́мбург: гамбурге|гамбурга
гости́ница: гостинице|гостиницу
корзи́на: корзине
лес: лесу
сад: саду
зи́мний сад: зимнем саду
шкаф: шкафу
аэропо́рт: аэропорту
пол: полу
край: краю
рот: рту
класс: классе|класса
поря́док: порядке
страна́: стране
стака́н: стакане|стакана
гара́ж: гараже|гаража|гаражом
тетра́дь: тетради
коне́ц: конце
зал: зале
роди́тели: родителях|родителей|родителям
авто́бус: автобусе
маши́на: машине
мост: мосту
стихотворе́ние: стихотворении
подва́л: подвале
журна́л: журнале
по́езд: поезде|поездом
бой: бою
дя́дя: дядей
спортза́л: спортзале
четве́рг: четверге
ку́хня: кухне
са́уна: сауне
коро́бка: коробке
око́шко: окошке
ва́за: вазе
я́щик: ящике
кабине́т: кабинете
холоди́льник: холодильнике
тума́н: тумане
стена́: стене
стол: столе|стола|столом
па́рта: парте|партой|парту
сто́йка: стойке|стойкой
по́лка: полке|полку
страни́ца: странице
платфо́рма: платформе|платформы
прила́вок: прилавке|прилавком
дуб: дубе
черда́к: чердаке
ка́сса: кассе|кассой|кассы
ка́рта: карте|карты
путь: пути
эта́ж: этаже|этажа
теле́жка: тележке
вокза́л: вокзале
са́хар: сахаром|сахара
ветчина́: ветчиной
молоко́: молоком|молока
лимо́н: лимоном|лимона
газ: газом|газа
друг: другом|друга|другу
сестра́: сестрой|сестры|сестре
брат: братом|брата|брату
сын: сыном|сына
я́блоко: яблоками
ба́бушка: бабушкой|бабушки
рюкза́к: рюкзаком|рюкзака
ма́ма: мамой|мамы|маме
чемода́н: чемоданом|чемодана
варе́нье: вареньем
дом: домом
доска́: доски
Ди́ма: димы
Ма́ша: маши
лукомо́рье: лукоморья
дверь: двери
пассажи́рка: пассажирки
ле́нта: ленты|ленте
бага́жная ле́нта: багажной ленты
ваго́н: вагона
земля́: земли
ре́пка: репку
де́дка: дедку
окно́: окном
тамо́жня: таможней
поку́пка: покупку
ко́шка: кошку
Жу́чка: жучку
вну́чка: внучку
ба́бка: бабку
расписа́ние: расписанию
счёт: счету
цепь: цепи
ле́стница: лестнице
потоло́к: потолком
кры́ша: крышей
сторона́: сторону
одна́ сторона́: одну сторону
среда́: среду
пя́тница: пятницу
суббо́та: субботу
двор: дворе
ва́нная: ванной
спа́льня: спальне
гости́ная: гостиной
прихо́жая: прихожей
де́тская: детской
столо́вая: столовой
мастерска́я: мастерской
вы: вас|вам|вами
я: меня|мне|мной
ты: тебя|тебе|тобой
мы: нас|нам|нами
рабо́та: работы|работу
уро́к: урока
вода́: воды
сыр: сыра
хлеб: хлеба
сок: сока
чай: чая
колбаса́: колбасы
ветчина́: ветчины
ры́ба: рыбы
мя́со: мяса
ко́фе: кофе
вре́мя: времени
ваш рюкза́к: вашего рюкзака
прийти́: пришёл|пришла|пришло|пришли
потеря́ть: потерял|потеряла|потеряли
найти́: нашёл|нашла|нашли
забы́ть: забыл|забыла
купи́ть: купил|купила
посади́ть: посадил
вы́расти: выросла|вырос
позва́ть: позвал|позвала|позвали
съесть: съели|съел|съела
дать: дала|дал
отда́ть: отдал|отдала
взять: взял|взяла
заказа́ть: заказал|заказала
положи́ть: положил|положила
сказа́ть: сказал|сказала
уви́деть: увидел|увидела
пойма́ть: поймал|поймала
вы́тянуть: вытянули
вы́тащить: вытащили
прилете́ть: прилетел|прилетела|прилетели|прилетим
прие́хать: приехал|приехала|приехали|приедем
пройти́: прошла|прошёл|прошло|прошли
сда́ча: сдачи|сдачу
чек: чека|чеку
костю́м: костюме|костюмах
ку́ртка: куртке|куртках
пиджа́к: пиджаке
руба́шка: рубашке
блу́зка: блузке
ю́бка: юбке
брю́ки: брюках
джи́нсы: джинсах
сви́тер: свитере
ша́пка: шапке
шарф: шарфе
га́лстук: галстуке
ту́фли: туфлях
сапоги́: сапогах
боти́нки: ботинках
перча́тки: перчатках
носки́: носках
"""

ORDINALE = [  # (Nominativ m, Genitiv m, Präpositiv m)
    ("пе́рвый", "первого", "первом"), ("второ́й", "второго", "втором"), ("тре́тий", "третьего", "третьем"),
    ("четвёртый", "четвертого", "четвертом"), ("пя́тый", "пятого", "пятом"), ("шесто́й", "шестого", "шестом"),
    ("седьмо́й", "седьмого", "седьмом"), ("восьмо́й", "восьмого", "восьмом"), ("девя́тый", "девятого", "девятом"),
    ("деся́тый", "десятого", "десятом"), ("како́й", "какого", "каком"),
]
NOMEN_ORD = [("класс", "класса", "классе"), ("эта́ж", "этажа", "этаже"), ("путь", "пути", "пути")]


def lemmata():
    lex = {}
    for zeile in LEXIKON.strip().splitlines():
        grund, formen = zeile.split(":", 1)
        for f in formen.split("|"):
            lex[flach(f.strip()).lower()] = grund.strip()
    for nom, gen, prae in ORDINALE:
        for n_nom, n_gen, n_prae in NOMEN_ORD:
            lex[f"{gen} {flach(n_gen)}"] = f"{nom} {n_nom}"
            lex[f"{prae} {flach(n_prae)}"] = f"{nom} {n_nom}"
    return lex


if __name__ == "__main__":
    daten = {"hinweis": "Erzeugt von werkzeuge/grammatik_regeln.py – Änderungen dort.", "regeln": regeln, "lemmata": lemmata()}
    ZIEL.write_text(json.dumps(daten, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ok {len(regeln)} Regeln, {len(daten['lemmata'])} Grundformen -> {ZIEL.name}")
