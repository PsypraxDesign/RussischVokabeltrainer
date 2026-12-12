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
KEIN_ADJ = r"(?!(?:чего|кого|него|его|ничего|никого|всего|чему|кому|нему|ему|чем|кем|нем|ней|ей|им|ним|них|их|всем|всех)(?![\p{L}]))"
ADJ = (rf"(?:{KEIN_ADJ}[\p{{L}}]+(?:ый|ий|ой|ая|яя|ое|ее|ые|ие|ого|его|ому|ему|ым|им|ом|ем|ую|юю|ей|ых|их|ыми|ими)"
       r"|одну|одном|одной|одного|ту|тот|ту|эту|этот|этой|этом|том|той)")
ADJP = rf"(?:{ADJ}\s+)?"
ADJP2 = rf"(?:{ADJ}\s+){{0,2}}"     # bis zu zwei Adjektive: на Большо́м Москворе́цком мосту́
# Adverbien sind kein Nomen („в мавзоле́й мо́жно“)
KEIN_NOMEN_ADV = r"(?!(?:можно|нельзя|надо|нужно|тоже|очень|уже|еще|сейчас|здесь|там|тут|мало|много|он|она|оно|они|и|или|но)(?![\p{L}]))"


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
KEIN_NOMEN = rf"(?!(?:{ZAHL}|и|в|во|на|с|со|по|из|до|у|к|за|о|а|но|или|не|уже|ещё|еще)(?![\p{{L}}-]))"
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
            "носу", "рту", "порту", "бою")
SUBST_ADJ = wahl("ванной", "столовой", "гостиной", "прихожей", "детской", "мастерской", "учительской", "кладовой", "примерочной",
                 "набережной")
# Faustregel zum Geschlecht – für Possessiv und Adjektiv, damit falsche Antworten („Мой фами́лия“) nicht bestätigt werden
GESCHLECHT = ("Faustregel: Nomen auf Konsonant oder -й sind männlich (па́спорт), auf -а/-я weiblich (фами́лия), "
              "auf -о/-е sächlich (пла́тье); bei -ь muss man das Geschlecht lernen.")
UNVERAENDERLICH = wahl("сочи", "кафе", "кино", "метро", "табло", "купе", "меню", "такси", "евро", "салями", "салами", "пальто",
                       "кофе", "радио", "фойе")
WOCHENTAG = wahl("понедельник", "вторник", "среду", "четверг", "пятницу", "субботу", "воскресенье")

regeln = []


def regel(id, muster, titel, text, betont=False, gross=False):
    """betont: sucht im Text mit Betonungszeichen; gross: Groß-/Kleinschreibung zählt."""
    r = {"id": id, "muster": muster if betont else flach(muster), "titel": titel, "text": text}
    if betont:
        r["betont"] = True
    if gross:
        r["gross"] = True
    regeln.append(r)


# ------------------------------------------------------------------ feste Wendungen
regel("skazhite", r"скажите,?\s+пожалуйста", "Sagen Sie bitte …",
      "Скажи́те ist die höfliche Befehlsform von сказа́ть (sagen). Mit пожа́луйста die übliche Einleitung einer Frage an Fremde.")
regel("pozhaluysta", r"пожалуйста", "bitte / bitte schön",
      "пожа́луйста heißt „bitte“ (beim Bitten) und „bitte schön“ (als Antwort auf спаси́бо).\nGesprochen meist verkürzt: „paschálsta“.")
regel("ne_za_chto", r"не\s+за\s+что", "Keine Ursache",
      "Antwort auf спаси́бо, wörtlich „nicht wofür“. Betont wird das не: не́ за что.")
regel("spasibo_za", r"спасибо\s+за\s+(?<np>" + W + ")", "спаси́бо за + Akkusativ",
      "Danke für …: за steht hier mit dem Akkusativ.\nHier: {L}")
regel("zdravstvuyte", r"здравствуйте", "Guten Tag (höflich)",
      "Höfliche Begrüßung – zu Fremden, Erwachsenen oder mehreren. Das erste в spricht man nicht: „sdrástwujtje“.\nZu Freunden und Kindern: Приве́т!")
regel("do_svidaniya", r"до\s+свидания", "Auf Wiedersehen",
      "до + Genitiv: wörtlich „bis zum Wiedersehen“ (свида́ние → до свида́ния).")
regel("wunsch_gen", wahl("всего доброго", "всего хорошего", "спокойной ночи", "приятного аппетита", "счастливого пути", "удачи"),
      "Wunsch im Genitiv",
      "Gemeint ist „(Ich wünsche) …“. Nach жела́ть (wünschen) steht der Genitiv – das Verb fällt weg, der Genitiv bleibt.")
regel("dobryj", r"(?:доброе\s+утро|добрый\s+(?:день|вечер))", "Gruß – Adjektiv passt sich an",
      "до́брый richtet sich nach dem Nomen: до́брое у́тро (у́тро ist sächlich), до́брый день / до́брый ве́чер (männlich).")
regel("izvinite", r"извините", "Entschuldigen Sie",
      "Höfliche Befehlsform von извини́ть (entschuldigen). Zu Freunden: Извини́!")
# kak_zovut vor menya_zovut, sonst nimmt menya_zovut „вас зову́т“ aus „Как вас зову́т?“
regel("kak_zovut", r"как\s+(?<wen>вас|тебя|его|её|ее)\s+зовут", "Wie heißen Sie?",
      "Wörtlich etwa „Wie nennt man Sie?“: Die Person steht im Akkusativ – hier {wen} (вас = Sie, тебя́ = dich, его́ = ihn, её = sie).\n"
      "Antwort: Меня́ зову́т … – der Name im Nominativ: Меня́ зову́т А́ня.")
regel("menya_zovut", r"(?<wen>меня|его|её|ее|тебя|вас|нас)\s+зовут", "Ich heiße …",
      "Wörtlich „mich nennt man …“: меня́ ist der Akkusativ von я (его́ = ihn, её = sie), зову́т heißt „(sie) rufen“.\nDer Name danach steht im Nominativ: Меня́ зову́т А́ня – nicht А́ню.")
regel("s_vas", r"с\s+вас", "Sie bekommen … / Das macht …",
      "So nennt die Kasse den Betrag: „Von Ihnen (bekomme ich) …“. с + Genitiv: вас ist der Genitiv von вы.")
regel("skolko_let", r"сколько\s+(?<wem>вам|тебе|ему|ей)\s+лет", "Wie alt …?",
      "Wörtlich etwa „Wie viele Jahre sind dir?“: Das Alter steht im Russischen mit dem Dativ der Person – hier {wem}.\nAntwort: Мне два́дцать лет = Ich bin 20.")
regel("skolko_stoit", r"сколько\s+(?:стоит|стоят)", "Wie viel kostet …?",
      "сто́ить = kosten: сто́ит (eins), сто́ят (mehrere).\nVorsicht Betonung: стои́т (auf der zweiten Silbe) heißt „steht“.")
regel("vo_skolko", r"во\s+сколько", "Um wie viel Uhr?",
      "Frage nach der Uhrzeit. Die Antwort steht mit в: в во́семь пятна́дцать (um 8:15).\nVor ско́лько sagt man во statt в.")
regel("po_schetu", r"какой\s+по\s+счёту", "Der Wievielte?",
      "Wörtlich „welcher nach der Zählung“. Darauf antwortet man mit einer Ordnungszahl: тре́тий (der dritte).")
regel("u_pron", r"у\s+(?<wen>меня|тебя|него|неё|нее|нас|вас|них)(?:\s+(?<est>есть|нет))?", "у + Genitiv = haben",
      "Russisch sagt „bei mir (ist) …“ statt „ich habe …“: у + Genitiv. {wen} ist der Genitiv des Personalpronomens (у меня́, у тебя́, у вас, у нас …).\n"
      "?est: есть = es gibt, also „haben“. Was man hat, steht im Nominativ: У меня́ есть су́мка. Mit нет („es gibt nicht“) steht das Fehlende im Genitiv: У меня́ нет ка́рты.")
# falsche Antwort „Я пятидеся́тый разме́р“: nur das я wird erklärt, die Größe selbst erklärt ordnungszahl / adj_m
regel("ya_razmer", r"я(?=\s+(?:[\p{L}\d-]+\s+){1,3}размер)", "Größe: у меня́ …",
      "„Ich habe Größe …“ sagt man mit у + Genitiv: У меня́ пятидеся́тый разме́р. Mit я („ich bin Größe 50“) sagt man es nicht.")
regel("vsyo_v_poryadke", r"всё\s+в\s+порядке", "Alles in Ordnung",
      "в + Präpositiv: поря́док → в поря́дке (das о fällt in der Endung weg).")
regel("na_samom_dele", r"на\s+самом\s+деле", "на са́мом де́ле = in Wirklichkeit",
      "Feste Wendung: „in Wirklichkeit, tatsächlich“. на + Präpositiv: де́ло → на де́ле, са́мый → на са́мом.")
# Kleidung (Damen- und Herrenmode im GUM)
# Getrennt nach „zu groß“ und „zu klein“, damit das Beispiel immer zum angetippten Satz passt
regel("kurz_gross",
      r"(?<wem>мне|тебе|вам|ему|ей|нам|им)\s+(?<kurz>велик|велика|велико|велики)(?![\p{L}])",
      "zu groß (Kurzform + Dativ)",
      "вели́к = zu groß. Die Kurzform richtet sich nach dem Kleidungsstück: вели́к (m), велика́ (f), велико́ (n), велики́ (Plural).\n"
      "Wem es zu groß ist, steht im Dativ – hier {wem}: Пиджа́к мне вели́к = Das Sakko ist mir zu groß.\n"
      "Das Gegenteil: мал, мала́, мало́, малы́ = zu klein.")
regel("kurz_klein",
      r"(?<wem>мне|тебе|вам|ему|ей|нам|им)\s+(?<kurz>мал|мала|мало|малы)(?![\p{L}])",
      "zu klein (Kurzform + Dativ)",
      "мал = zu klein. Die Kurzform richtet sich nach dem Kleidungsstück: мал (m), мала́ (f), мало́ (n), малы́ (Plural).\n"
      "Wem es zu klein ist, steht im Dativ – hier {wem}: Пла́тье мне мало́ = Das Kleid ist mir zu klein.\n"
      "Das Gegenteil: вели́к, велика́, велико́, велики́ = zu groß.")
regel("idti_komu", r"(?<wem>мне|тебе|вам|ему|ей|нам|им)\s+(?:очень\s+|не\s+)?(?:идёт|идут)", "идти́ кому́ = jemandem stehen",
      "Bei Kleidung heißt идти́ „stehen, gut aussehen“: Вам о́чень идёт! = Das steht Ihnen sehr gut!\n"
      "Wem es steht, steht im Dativ: {wem}. Das Kleidungsstück ist Subjekt – bei mehreren иду́т: Вам иду́т э́ти брю́ки.")
regel("nravitsya_ja", r"я\s+(?:очень\s+|тоже\s+|не\s+)?(?:нравится|нравятся)", "нра́виться = gefallen",
      "Wem etwas gefällt, steht im Dativ: Мне нра́вится = mir gefällt. я (Nominativ) passt hier nicht.\n"
      "Мне то́же нра́вится = Mir gefällt es auch.")
regel("nravitsya", r"(?<wem>мне|тебе|вам|ему|ей|нам|им)\s+(?:очень\s+|тоже\s+|не\s+)?(?:нравится|нравятся|понравился|понравилась|понравилось|понравились)",
      "нра́виться = gefallen",
      "Мне нра́вится … = mir gefällt …: Wem etwas gefällt, steht im Dativ ({wem}); die Sache ist das Subjekt im Nominativ.\n"
      "Darum Plural, wenn es mehrere sind: Мне нра́вится э́тот костю́м – Мне нра́вятся э́ти брю́ки.")
regel("kak_raz", r"как\s+раз", "как раз = genau richtig",
      "как раз heißt „genau, gerade richtig“. Bei Kleidung: Он мне как раз = Er passt mir genau.")
regel("na_zdorove", r"на\s+здоровье", "на здоро́вье – Wohl bekomm’s",
      "Fester Wunsch, wörtlich „zur Gesundheit“: nach dem Essen als Antwort auf спаси́бо, beim Einkauf: Носи́те на здоро́вье! = Tragen Sie es gesund (viel Freude damit)!\n"
      "Beim Niesen sagt man dagegen Будь здоро́в! / Бу́дьте здоро́вы!")

# ------------------------------------------------------------------ Zeitangaben
MONAT_N = wahl("январь", "февраль", "март", "апрель", "май", "июнь", "июль", "август", "сентябрь", "октябрь",
                "ноябрь", "декабрь")
regel("na_kakoe_chislo", r"на\s+какое\s+число", "На како́е число́? – für welches Datum?",
      "на + Akkusativ: für welches Datum? число́ ist sächlich, darum ist der Akkusativ gleich dem Nominativ: на како́е число́.\n"
      "Antwort ebenso mit на + Akkusativ: на пя́тое ма́я = für den 5. Mai.")
regel("datum_na_gen", rf"на\s+(?:(?:двадцать|тридцать)\s+)?{ORD_G}\s+{MONAT_G}", "на + Datum (Akkusativ)",
      "Für welches Datum? на + Akkusativ – beim Datum gleich dem Nominativ: на пя́тое ма́я = für den 5. Mai.\n"
      "Die Genitivform пя́того ма́я heißt „am 5. Mai“ und steht ohne на.")
regel("datum_monat_nom", rf"(?:(?:двадцать|тридцать)\s+)?{ORD_N}\s+{MONAT_N}", "Datum: Monat im Genitiv",
      "Beim Datum steht der Monat im Genitiv: пя́тое ма́я, двена́дцатое ма́рта – wörtlich „das fünfte des Mai“.\n"
      "Der Nominativ (май, март) passt hier nicht.")
regel("datum_kardinal", rf"(?:{ZAHLWORT}\s+)*{ZAHLWORT}\s+{MONAT_G}", "Datum: Ordnungszahl",
      "Den Tag sagt man als sächliche Ordnungszahl (mitgedacht: число́): двена́дцатое ма́рта = der 12. März, пя́тое ма́я = der 5. Mai.\n"
      "Eine Grundzahl (двена́дцать, пять) passt hier nicht – die Zahlregel mit dem Genitiv Plural gilt nur beim Zählen.")
regel("datum", rf"(?:(?<na>на)\s+)?(?:(?:двадцать|тридцать)\s+)?(?:(?<tagn>{ORD_N})|(?<tagg>{ORD_G}))\s+(?<monat>{MONAT_G})",
      "Datum",
      "Der Tag ist eine sächliche Ordnungszahl (mitgedacht: число́, das Datum), der Monat steht im Genitiv: пя́тое ма́я = der 5. Mai, wörtlich „das fünfte des Mai“.\n"
      "?na: на + Akkusativ: für welches Datum? на пя́тое ма́я = für den 5. Mai.\n"
      "?tagg: Hier steht die Ordnungszahl im Genitiv – so sagt man „am …“: пя́того ма́я = am 5. Mai; so auch im Geburtsdatum.")
regel("jahr", rf"(?:{ZAHL}\s+)*{ORD_G}\s+года", "Jahr im Genitiv",
      "„des Jahres …“: Nur die letzte Zahl ist eine Ordnungszahl im Genitiv, davor stehen Grundzahlen.\n"
      "две ты́сячи пе́рвого го́да = (des Jahres) 2001, ты́сяча девятьсо́т девяно́стого го́да = 1990.")
regel("jahr_nom", rf"(?:{ZAHL}\s+)*{ORD_NOM}\s+год", "Jahreszahl",
      "Bei Jahreszahlen ist nur die letzte Zahl eine Ordnungszahl: две ты́сячи пе́рвый год = das Jahr 2001.\n"
      "Hinter einem Datum steht das Jahr aber im Genitiv: пя́тое ма́я две ты́сячи пе́рвого го́да = der 5. Mai 2001.")
regel("jahr_p", rf"(?:в|во)\s+(?:{ZAHL}\s+)*{ORD_P}\s+году", "в + Jahr (Präpositiv)",
      "Im Jahr …: в + Präpositiv, nur die letzte Zahl wird gebeugt, год wird zu году́: в две ты́сячи пе́рвом году́ = im Jahr 2001.")
# Jahreszahlen in Ziffern (Geschichtsstunde): gelesen wie oben, nur die letzte Zahl gebeugt
regel("jahr_p_ziffern", r"(?:в|во)\s+\d{3,4}\s+году", "в + Jahr (Präpositiv)",
      "Im Jahr …: в + Präpositiv, год wird zu году́. Beim Lesen wird nur die letzte Zahl als Ordnungszahl gebeugt, "
      "davor stehen Grundzahlen – z. B. в 1924 году́ = в ты́сяча девятьсо́т два́дцать четвёртом году́ = im Jahr 1924.")
regel("datum_jahr", r"\d{1,2}\s+(?:января|февраля|марта|апреля|мая|июня|июля|августа|сентября|октября|ноября|декабря)\s+\d{3,4}\s+года",
      "Datum mit Jahr",
      "Den Tag liest man als Ordnungszahl, Monat und Jahr stehen im Genitiv. „Am …“ steht ohne Präposition, auch der Tag im Genitiv: "
      "24 ию́ня 1945 го́да = два́дцать четвёртого ию́ня ты́сяча девятьсо́т со́рок пя́того го́да = am 24. Juni 1945.")
regel("uhrzeit", rf"(?:в|во)\s+{ZAHL}(?:\s+{ZAHL})*(?:\s+(?<h>час|часа|часов))?(?!\s+(?:конец|сторону|раз|день|год|класс|вагон|билет|чемодан|место))", "в + Uhrzeit",
      "в + Uhrzeit = um … Uhr: в во́семь пятна́дцать = um 8:15.\n"
      "?h: Nach der Zahl: 1 час (um 1 Uhr sagt man nur в час), 2–4 часа́, 5–20 часо́в (21 час, 22 часа́): в пять часо́в.")
regel("dauer", rf"(?<prae>(?<na>на)|(?<cherez>через))\s+(?<zahl>{ZAHLEN}{ZAHL})\s+(?<e>минуту|минуты|минут|час|часа|часов|день|дня|дней|неделю|недели|недель|месяц|месяца|месяцев)",
      "на / че́рез + Zeitspanne (Akkusativ)",
      "?na: на + Zahl: um/für diese Zeit – опа́здывает на два́дцать мину́т = hat 20 Minuten Verspätung, рейс заде́рживается на два часа́ = der Flug hat zwei Stunden Verspätung. Eine Uhrzeit dagegen steht mit в: в два часа́ = um zwei Uhr.\n"
      "?cherez: че́рез + Zahl: in dieser Zeit – че́рез шесть дней = in sechs Tagen.\n"
      "Nach der Zahl gilt die Zahlregel: 1 мину́ту / день, 2–4 мину́ты / дня, 5–20 мину́т / дней (21 мину́ту, 22 мину́ты, 25 мину́т).")
regel("alter", rf"(?<wem>мне|тебе|ему|ей|нам|вам|им)\s+(?<zahl>{ZAHLEN}{ZAHL})\s+(?<j>год|года|лет)", "Alter: Dativ + Zahl",
      "Das Alter steht mit dem Dativ der Person – hier {wem}: мне = mir, тебе́ = dir, ему́ = ihm (er), ей = ihr (sie), им = ihnen.\n"
      "Nach der Zahl: 1 год, 2–4 го́да, 5–20 лет (21 год, 22 го́да, 25 лет).")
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
      "Hier: {L}")
regel("unveraenderlich", rf"(?<prae>в|во|на|из|до|с|со|у|к|по|без|для|о)\s+(?<np>{UNVERAENDERLICH})", "Wort ändert sich nie",
      "{np} ist ein Fremdwort (oder ein fremder Name) auf Vokal und wird nicht gebeugt: Die Form bleibt in allen Fällen gleich (в Со́чи = in Sotschi und nach Sotschi, в кафе́, без меню́).\n"
      "Welcher Fall gemeint ist, zeigt nur die Präposition oder das Verb.")
regel("more_pole", r"(?<prae>в|на)\s+(?<np>море|поле)", "{np}: wo? und wohin? gleich",
      "{np} ist sächlich und endet auf -е: Akkusativ (wohin?) und Präpositiv (wo?) sehen gleich aus.\n"
      "е́хать на мо́ре = ans Meer fahren (wohin?), отдыха́ть на мо́ре = sich am Meer erholen (wo?). Welche Frage gemeint ist, zeigt das Verb.")

regel("v_gosti", r"(?:в|на)\s+гости", "в го́сти – zu Besuch",
      "идти́ / прийти́ в го́сти = zu Besuch gehen/kommen (wohin?). го́сти ist hier eine alte Akkusativform (sie sieht aus wie der Nominativ Plural von гость).\n"
      "Wo? → в гостя́х (zu Besuch sein).")
regel("raz_v", r"(?:раз|раза)\s+в\s+(?<np>неделю|месяц|год|день)", "раз в неде́лю = einmal pro Woche",
      "в + Akkusativ gibt hier die Häufigkeit an: раз в неде́лю = einmal pro Woche, два ра́за в ме́сяц = zweimal im Monat.\n"
      "Nach два, три, четы́ре heißt es ра́за (Genitiv Singular), nach пять раз.")
regel("na_tu_bedu", r"на\s+ту\s+беду", "На ту беду́ – zum Unglück",
      "Feste Wendung aus der Fabel: „ausgerechnet da, zu diesem Unglück“. на + Akkusativ: беда́ → на беду́, та → ту.\n"
      "Hier geht es nicht um „wohin?“.")
regel("na_klyuch", r"на\s+ключ", "закры́т на ключ – abgeschlossen",
      "на ключ = mit dem Schlüssel (abgeschlossen): Дверь закры́та на ключ. Feste Wendung mit на + Akkusativ.")
regel("na_stranice", rf"на\s+(?<zahl>(?:{ZAHL}\s+)+)?[\p{{L}}]+(?:ой|ей)(?:\s+странице|(?=\s*[.!?,]))",
      "на + Seite (Präpositiv)",
      "Auf welcher Seite? на + Präpositiv: на како́й страни́це?, на два́дцать пя́той (страни́це) = auf Seite 25. страни́ца ist weiblich, darum -ой.\n"
      "?zahl: Nur die letzte Zahl ist eine Ordnungszahl, davor stehen Grundzahlen. Das Wort страни́ца darf wegfallen.")
regel("v_den", r"(?:в|во)\s+(?<np>(?:какой|этот|тот|один|следующий|первый|последний)\s+день)", "в + Akkusativ: wann?",
      "в mit dem Akkusativ gibt auch die Zeit an: в како́й день? = an welchem Tag?, в э́тот день = an diesem Tag.")

VO = "\n?vo: во statt в: Das nächste Wort beginnt mit в/ф + Konsonant (во Владивосто́к, во Фра́нкфурте, во второ́м, во дворе́)."
regel("kakom", r"(?<prae>в|во|на)\s+каком(?:\s+(?:мы|вы|он|она|оно|они|ты|я))?\s+(?<np>[\p{L}]+(?:е|и))", "{prae} како́м …? – wo?",
      "Frage nach dem Ort mit Präpositiv. како́й richtet sich nach dem Nomen: männlich und sächlich (на) како́м – эта́ж → на како́м этаже́, класс → в како́м кла́ссе; "
      "weiblich (на) како́й – страни́ца → на како́й страни́це.\n"
      "Hier: {L}")
regel("v_wochentag", rf"(?:в|(?<vo>во))\s+(?<np>{WOCHENTAG})", "в + Wochentag (Akkusativ)",
      "в + Akkusativ = am …: в понеде́льник = am Montag, в сре́ду = am Mittwoch.\n"
      "Weibliche Tage auf -а bekommen -у: среда́ → в сре́ду, пя́тница → в пя́тницу, суббо́та → в суббо́ту." + VO)
# falsche Antworten „В понеде́льнике“ – sonst bestätigt в_praep sie als „wo?“
regel("v_wochentag_praep", r"(?:в|во)\s+(?<np>понедельнике|вторнике|среде|четверге|пятнице|субботе)", "Wann? в + Wochentag im Akkusativ",
      "Auf die Frage „wann?“ steht beim Wochentag в + Akkusativ: в понеде́льник, во вто́рник, в четве́рг, в сре́ду.\n"
      "Der Präpositiv ({np}) passt hier nicht – er antwortet auf „wo?“.")
regel("v_roditelyah", r"в\s+родителях", "bei den Eltern = у + Genitiv",
      "„Bei jemandem“ heißt у + Genitiv: у роди́телей = bei den Eltern. в heißt „in“ – в роди́телях wäre „in den Eltern“.")
regel("odnu_storonu", r"в\s+(?<zahl>одну|один|одна|одно)\s+(?:сторону|сторона|сторон)", "в одну́ сто́рону = nur hin",
      "в одну́ сто́рону = in eine Richtung, also eine einfache Fahrt. Gegenteil: туда́ и обра́тно = hin und zurück.\n"
      "сторона́ ist weiblich: в + Akkusativ → сто́рону, und auch die Eins steht weiblich im Akkusativ: одну́.")
regel("praep_u", rf"(?<prae>в|во|на)\s+(?<np>{ADJP2}{LOC2})", "Präpositiv auf betontes -у́",
      "{prae} + Präpositiv (wo? – bei год: wann?). Einige männliche Wörter enden hier auf ein betontes -у́/-ю́ statt -е: сад → в саду́, лес → в лесу́, шкаф → в шкафу́, аэропо́рт → в аэропорту́, пол → на полу́, мост → на мосту́, край → в краю́, год → в сле́дующем году́.\n"
      "Aber mit о (über): о са́де, о ле́се.\nHier: {L}")
regel("subst_adj", rf"(?<prae>в|во|на)\s+(?<np>{ADJP}{SUBST_ADJ})", "Nomen wie ein Adjektiv",
      "ва́нная, гости́ная, столо́вая, прихо́жая, де́тская, приме́рочная (Umkleidekabine), на́бережная (Uferstraße) sind eigentlich Adjektive (ко́мната, Zimmer, bzw. у́лица, Straße, ist mitgedacht). "
      "Darum Präpositiv wie bei Adjektiven: в ва́нной, в гости́ной, на на́бережной (wo?).\nHier: {L}")

# смотреть на + Akkusativ: „worauf?“, nicht „wohin?“ – vor на_akk_m, sonst gilt dessen Wohin-Erklärung
regel("smotret_na", rf"(?:смотрит|смотрят|смотрю|смотрим|смотришь|смотрите|смотреть|смотри)\s+на\s+(?<np>{ADJP}{W})", "смотре́ть на + Akkusativ",
      "смотре́ть (schauen) verlangt на mit dem Akkusativ: смотре́ть на монито́р = auf den Bildschirm schauen, смотре́ть на табло́ = auf die Anzeigetafel schauen.\n"
      "Das ist keine Bewegung: на + Akkusativ heißt hier „worauf?“. Bei männlichen Sachen sieht der Akkusativ aus wie der Nominativ.\nHier: {L}")
# мо́жно + Infinitiv
regel("mozhno_inf", r"можно\s+(?<inf>[\p{L}]+(?:ть|ти|чь)(?:ся)?)(?![\p{L}])", "мо́жно + Infinitiv = man kann / man darf",
      "мо́жно steht ohne Subjekt und ohne „sein“: мо́жно снять де́ньги = man kann Geld abheben. Danach folgt immer der Infinitiv.\n"
      "Als Frage um Erlaubnis: Мо́жно войти́? = Darf ich hereinkommen? Das Gegenteil: нельзя́ = man darf nicht, es geht nicht.")

# Fragewörter nach Präposition (Literatur): sonst erklären в_akk_m / на_akk_m sie wie ein Nomen („wie der Nominativ“)
regel("v_kogo_chto", r"(?:(?<ni>ни)\s+)?(?:в|(?<vo>во))\s+(?:(?<kogo>кого)|что|всё)", "в + Akkusativ: woran? in wen?",
      "в + Akkusativ: ве́рить во что? = woran glauben?, влюбля́ться в кого́? = sich in wen verlieben?\n"
      "?kogo: кого́ ist der Akkusativ von кто (gleich dem Genitiv).\n"
      "?vo: Vor что und всё heißt es fest во: во что, во всё.\n"
      "?ni: ни во что … не = an nichts. Zu ни gehört im Russischen immer noch ein не beim Verb (doppelte Verneinung): Он ни во что не ве́рит.")
regel("na_kom", r"(?:на|о|об)\s+ком", "ком = Präpositiv von кто",
      "ком ist der Präpositiv von кто (wer): на ком?, о ком? (über wen?).\n"
      "жени́ться на ком? = wen heiraten (vom Mann gesagt): Пьер же́нится на Ната́ше – на + Präpositiv.")
regel("pod_akk", r"под\s+" + np(r"(?:[бвгджзклнпрстфхцчшщ]|м(?<!ом|ем)|й(?<!ой|ей)|ь|о|у|ю)"), "под + Akkusativ (wohin?)",
      "под = unter. Auf die Frage „wohin?“ steht под mit dem Akkusativ: положи́ть под стол, броса́ться под по́езд.\n"
      "Zum Vergleich „wo?“ – под + Instrumental: под столо́м, под по́ездом.\nHier: {L}")

# Beispiele je Präposition – in der Erklärung zu на stehen nur Beispiele mit на, zu в nur mit в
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
for p, b in PRAEP.items():
    alt = "(?:в|(?<vo>во))" if p == "в" else "на"
    zusatz = VO if p == "в" else ""
    # -ие ist nie Präpositiv (das wäre -ии): в име́ние = wohin? → akk_m
    regel(f"{p}_praep", rf"{alt}\s+{np('(?:е(?<!ие)|и|ах|ях)')}", f"{p} + Präpositiv (wo?)",
          f"{p} = {b['de']}. Auf die Frage „wo?“ (где?) steht {p} mit dem Präpositiv.\n"
          + b["praep"] + "\n"
          + ("на statt в bei Flächen, Plätzen und Veranstaltungen (на вокза́ле, на платфо́рме, на уро́ке) und bei einigen Wörtern, die man lernen muss (на ку́хне, на по́чте, на рабо́те).\n" if p == "на" else "")
          + f"?np: Adjektive davor enden auf -ом/-ем (m, n) bzw. -ой/-ей (f): {b['adj']}.\nHier: {{L}}" + zusatz)
    regel(f"{p}_akk_f", rf"{alt}\s+{np('(?:у|ю)')}", f"{p} + Akkusativ (wohin?)",
          f"Auf die Frage „wohin?“ (куда́?) steht {p} mit dem Akkusativ.\n"
          f"Weibliche Wörter auf -а/-я bekommen -у/-ю: {b['akk_f']}\nHier: {{L}}" + zusatz)
    regel(f"{p}_akk_m", rf"{alt}\s+{np('(?:[бвгджзклмнпрстфхцчшщ]|ь|й|о|ие)(?<!каком|котором|этом|том|одном)')}", f"{p} + Akkusativ (wohin?)",
          f"Auf die Frage „wohin?“ (куда́?) steht {p} mit dem Akkusativ.\n"
          f"Bei männlichen Sachen (und sächlichen Wörtern auf -о/-е oder weiblichen auf -ь) sieht der Akkusativ aus wie der Nominativ: {b['akk_m']}."
          + f"\nZum Vergleich „wo?“: {b['wo']}." + zusatz)

regel("ryadom_s", rf"рядом\s+(?:с|со)\s+{np()}", "ря́дом с + Instrumental = neben",
      "ря́дом с … = neben …, direkt bei …: ря́дом с до́мом = neben dem Haus. Nach с steht der Instrumental.\n"
      "Endungen: männlich/sächlich -ом/-ем, weiblich -ой/-ей (auf -ь: -ью), Plural -ами/-ями.\nHier: {L}")
regel("s_instr", rf"(?:с|(?<so>со))\s+{np('(?:ом|ем|ой|ей|ью|ами|ями|ыми|ими)')}", "с + Instrumental = mit",
      "с mit dem Instrumental heißt „mit, zusammen mit“: чай с лимо́ном, с бра́том.\n"
      "Endungen: männlich/sächlich -ом/-ем, weiblich -ой/-ей (auf -ь: -ью), Plural -ами/-ями. Männliche Wörter auf -а/-я gehen wie weibliche: с па́пой, с дя́дей.\nHier: {L}"
      "\n?so: со statt с vor schwer sprechbaren Anfängen (со второ́го, со мной).")
regel("s_gen", rf"(?:с|(?<so>со))\s+{np('(?:а|я|ы|и|ого|его)')}", "с + Genitiv = von … (weg)",
      "с mit dem Genitiv heißt „von … (herab/weg), ab“: с рабо́ты (von der Arbeit), с ка́ссы.\n"
      "Gegenstück zu на: на рабо́ту (hin) → с рабо́ты (zurück).\nHier: {L}"
      "\n?so: со statt с vor schwer sprechbaren Anfängen (со второ́го, со стола́).")

GEN_PRAEP = {
    "из": "из + Genitiv = aus (woher?): из Москвы́, из Берли́на. Gegenstück zu в: в Москву́ (hin) → из Москвы́ (zurück).",
    "от": "от + Genitiv = von (jemandem / von einem Ort weg): пода́рок от ма́мы. Zur Lage: сле́ва от вас = links von Ihnen, спра́ва от колбасы́ = rechts von der Wurst (auch Pronomen stehen im Genitiv: от меня́, от вас).",
    "до": "до + Genitiv = bis (zu): биле́т до Москвы́ = Fahrkarte nach (bis) Moskau.",
    "у": "у + Genitiv = bei, an: у дру́га (beim Freund), у вхо́да (am Eingang), у стены́ (an der Wand). Mit есть heißt es „haben“: у ба́бушки есть … = Oma hat …",
    "напротив": "напро́тив + Genitiv = gegenüber (von): напро́тив вхо́да = gegenüber vom Eingang.",
    "позади": "позади́ + Genitiv = hinter (räumlich, im Rücken): позади́ вас = hinter Ihnen. (За + Instrumental: за ка́ссой = hinter/an der Kasse.)",
    "для": "для + Genitiv = für (jemanden): пода́рок для ма́мы.",
    "без": "без + Genitiv = ohne: ко́фе без са́хара, вода́ без га́за; бага́ж без присмо́тра = Gepäck ohne Aufsicht (unbeaufsichtigt).",
    "после": "по́сле + Genitiv = nach (zeitlich): по́сле уро́ка.",
    "около": "о́коло + Genitiv = neben, bei; ungefähr.",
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
      "Dativ Plural: -ам/-ям (суббо́та → по суббо́там). Einmal am Samstag: в суббо́ту.")
regel("po_dat", rf"по\s+{np()}", "по + Dativ",
      "по mit dem Dativ: entlang, durch, herum, gemäß: по го́роду (durch die Stadt), по ле́нте (auf dem Band entlang), по телетра́пу (über die Fluggastbrücke), по расписа́нию (laut Fahrplan). Auch der Grund: по техни́ческим причи́нам = aus technischen Gründen (Amtsdeutsch: „laut / aufgrund von“).\n"
      "Dativ-Endungen: männlich/sächlich -у/-ю, weiblich -е/-и, Plural -ам/-ям.\nHier: {L}")
regel("k_dat", rf"(?:к|ко)\s+{np()}", "к + Dativ = zu",
      "к mit dem Dativ = zu (jemandem), hin zu: к ма́ме, к вра́чу, к две́ри; auf Durchsagen: пройди́те к вы́ходу (gehen Sie zum Gate), подойти́ к сто́йке (zum Schalter kommen).\n"
      "Nicht verwechseln: в + Akkusativ = hinein (в зал), к + Dativ = auf etwas / jemanden zu.\nHier: {L}")
regel("za_instr", rf"за\s+(?:(?<pron>ним|ними)|{np('(?:ом|ем|ой|ей|ью|ами|ями)')})", "за + Instrumental (wo?)",
      "за mit dem Instrumental = hinter / an (wo?): за стекло́м (hinter der Scheibe), за жёлтой ли́нией (hinter der gelben Linie), за па́ртой (am Pult), за окно́м (draußen vor dem Fenster), за ка́ссой (an der Kasse).\n"
      "?pron: Bei Bewegung heißt за + Instrumental „hinter … her“: Со́ня е́дет за ним = Sonja fährt ihm nach. ним ist der Instrumental von он.\n"
      "Wohin? → за + Akkusativ: сесть за па́рту.\nHier: {L}")
regel("za_akk", rf"за\s+{np()}", "за + Akkusativ",
      "за mit dem Akkusativ: „für“ (спаси́бо за поку́пку) oder „an … (fassen)“: де́дка за ре́пку = der Großvater (packt) die Rübe. Mit einer Zeitangabe bedeutet за „so lange vorher“: за час до Каза́ни = eine Stunde vor Kasan.\n"
      "Wörter auf -а/-я bekommen -у/-ю – auch männliche wie де́дка: ре́пка → за ре́пку, ба́бка → за ба́бку, де́дка → за де́дку.\nHier: {L}")
for p, de in (("под", "unter"), ("над", "über"), ("пе́ред", "vor"), ("ме́жду", "zwischen")):
    regel(f"{flach(p)}_instr", rf"{flach(p)}\s+{np()}", f"{p} + Instrumental (wo?)",
          f"{p} = {de}. Auf die Frage „wo?“ steht der Instrumental: -ом/-ем (m, n), -ой/-ей (f), Plural -ами/-ями.\n"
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
regel("euro", rf"(?:{ZAHLEN}{ZAHL})\s+(?:евро|(?<falsch>евров|евра))", "е́вро – unveränderlich",
      "е́вро wird nie gebeugt: оди́н е́вро, два е́вро, пять е́вро, ты́сяча е́вро. Bei рубль und до́ллар gilt die Zahlregel: пять рубле́й, пять до́лларов.\n"
      "?falsch: Formen wie е́вров oder е́вра gibt es nicht.")
# Größen und Stockwerke als Ordnungszahl – vor den Zahlregeln, sonst gilt „со́рок восьмо́й“ als Zahl + Genitiv Plural
regel("ordnungszahl", rf"(?:(?:{ZAHL}\s+)+(?:{ORD_NOM}|(?<n>{ORD_N}))|(?<ziffer>\d+)-(?:й|ый|ой|ий))(?:\s+(?<np>размер|этаж|ряд|номер|вагон|класс|место))?",
      "Ordnungszahl (Größe, Stockwerk, Platz …)",
      "?ziffer: Hier steht {0}: Die Endung -й zeigt, dass man {ziffer} als Ordnungszahl liest.\n"
      "Kleidergrößen, Stockwerke und Plätze sagt man als Ordnungszahl, z. B. со́рок восьмо́й разме́р = Größe 48, пя́тый эта́ж = 5. Stock.\n"
      "Nur die letzte Zahl wird zur Ordnungszahl, davor stehen Grundzahlen: со́рок (40, Grundzahl) + восьмо́й (8., Ordnungszahl) = 48. Geschrieben 48-й.\n"
      "Sie richtet sich wie ein Adjektiv nach dem Nomen: разме́р und эта́ж sind männlich – also -ой/-ый/-ий; ме́сто (Platz) ist sächlich – also -ое/-ье: два́дцать тре́тье (ме́сто).")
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
      "до́ма ist ein Ortsadverb (zu Hause, wo?) – kein Genitiv. Wohin? → домо́й.")
regel("net_gen", rf"(?<np>{ADJP}{W})\s+нет(?=\s*[.!?,]|$)", "Verneinung: Genitiv",
      "„… ist nicht da“: Das Fehlende steht bei нет im Genitiv: Ва́шего рюкзака́ нет = Ihr Rucksack ist nicht da.\nHier: {L}")
regel("net_gen2", rf"нет\s+(?<np>{ADJP}{W})", "нет + Genitiv",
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
      "Frage nach dem Ort. Die Antwort steht mit в/на + Präpositiv: в Москве́, на столе́.\nWohin? heißt куда́, woher? отку́да.")
regel("kuda", r"куда", "Куда́? – wohin?",
      "Frage nach dem Ziel. Die Antwort steht mit в/на + Akkusativ: в Москву́, на по́лку.\nWo? heißt где, woher? отку́да.")
regel("otkuda", r"откуда", "Отку́да? – woher?",
      "Frage nach der Herkunft. Die Antwort steht mit из/с + Genitiv: из Берли́на, с рабо́ты.")
regel("kogda", r"когда", "когда́ – wann? / als, wenn",
      "Als Fragewort: wann? Antworten: в + Uhrzeit (в пять часо́в), в + Wochentag (в сре́ду), за́втра, сего́дня.\n"
      "Im Satz verbindet когда́ zwei Teile: „als“ oder „wenn“ – Когда́ Ди́ма шёл в магази́н, начался́ дождь = Als Dima in den Laden ging, fing es an zu regnen.")
regel("skolko", r"сколько", "Ско́лько? – wie viel(e)?",
      "Das Gezählte steht im Genitiv: Plural bei Zählbarem (ско́лько уро́ков?), Singular bei Stoffen (ско́лько воды́?).\nEin Verb in der Vergangenheit steht dabei sächlich im Singular: ско́лько оста́лось?")
regel("kakoy", wahl("какой", "какая", "какое", "какие", "какого", "каком", "какую", "какой"), "Како́й? – welcher?",
      "како́й wird wie ein Adjektiv gebeugt und richtet sich nach dem Nomen: како́й по́езд, кака́я су́мка, како́е число́, каки́е ве́щи.\n"
      "Mit Präposition im passenden Fall: с како́го пути́ (Genitiv), в како́м кла́ссе (Präpositiv), в каку́ю сто́рону (Akkusativ).")
regel("kotoryj", wahl("который", "которая", "которое", "которые", "которого", "котором", "которую"), "кото́рый – der/die/das",
      "Relativpronomen (der, welcher): Geschlecht und Zahl wie das Wort, auf das es sich bezieht – по́езд, кото́рый …; су́мка, кото́рая …")

# ------------------------------------------------------------------ Verben
regel("stoit_kosten", r"сто́ит|сто́ят", "сто́ить = kosten",
      "сто́ит (eins kostet), сто́ят (mehrere kosten). Betonung auf der ersten Silbe!\nстои́т (zweite Silbe) heißt dagegen „steht“.", betont=True)
regel("lage", r"стои́т|стоя́т|лежи́т|лежа́т|виси́т|вися́т|сиди́т|сидя́т", "Wie befindet es sich?",
      "Russisch sagt genau, wie etwas da ist: стоя́ть (stehen, aufrecht), лежа́ть (liegen), висе́ть (hängen), сиде́ть (sitzen).\n"
      "Danach meist der Ort (wo?), oft mit в/на + Präpositiv: Ча́шка стои́т на столе́. Карти́на виси́т на стене́.\n"
      "Formen: стои́т / стоя́т, лежи́т / лежа́т, виси́т / вися́т, сиди́т / сидя́т (eins / mehrere).\nVorsicht: сто́ит (erste Silbe) heißt „kostet“.", betont=True)
regel("otpravlyaetsya", wahl("отправляется", "отправляются", "отправится"), "отправля́ться = abfahren",
      "Reflexives Verb: -ся (nach Konsonant) bzw. -сь (nach Vokal) entspricht oft einem deutschen Verb ohne „sich“.\n"
      "по́езд отправля́ется = der Zug fährt ab; Gegenstück: прибыва́ет (kommt an).")
regel("pribyvaet", wahl("прибывает", "прибывают", "прибывает"), "прибыва́ть = ankommen",
      "Bahnsprache für „ankommen“: по́езд прибыва́ет на второ́й путь. Im Alltag: приходи́ть / приезжа́ть.")
regel("opazdyvaet", wahl("опаздывает", "опаздывают", "опаздываю"), "опа́здывать = sich verspäten",
      "Die Verspätung steht mit на + Akkusativ: опа́здывает на два́дцать мину́т = hat 20 Minuten Verspätung.")
regel("budu_inf", rf"{wahl('буду', 'будешь', 'будет', 'будем', 'будете', 'будут')}\s+{wahl('ходить', 'ездить')}",
      "бу́ду ходи́ть / е́здить – regelmäßig (Zukunft)",
      "Unvollendete Zukunft = бу́ду, бу́дешь, бу́дет … + Infinitiv. Mit ходи́ть (zu Fuß) / е́здить (fahren) heißt das: "
      "regelmäßig, immer wieder gehen/fahren – ка́ждый день, по суббо́там.\nFür ein einziges Mal steht пойду́ / пое́ду.")
regel("po_fut", wahl("пойду", "пойдёшь", "пойдёт", "пойдём", "пойдёте", "пойдут", "поеду", "поедешь", "поедет", "поедем", "поедете", "поедут"),
      "пойти́ / пое́хать – einmal hin (Zukunft)",
      "по- macht идти́ / е́хать vollendet: Es geht um ein Mal, um den Aufbruch. Deshalb bedeuten die Präsens-Endungen Zukunft: "
      "я пойду́ = ich werde (hin)gehen, мы пое́дем = wir werden fahren.\n"
      "Formen: пойду́, пойдёшь, пойдёт, пойдём, пойдёте, пойду́т / пое́ду, пое́дешь, пое́дет …\nRegelmäßig in der Zukunft: бу́ду ходи́ть / е́здить.")
regel("po_praet", wahl("пошёл", "пошла", "пошли", "поехал", "поехала", "поехали"),
      "пошёл / пое́хал – ist losgegangen / losgefahren",
      "Vollendet: Der Aufbruch ist passiert, die Person ist (noch) dort und nicht zurück. Её нет до́ма, она́ пошла́ в шко́лу = sie ist in die Schule gegangen.\n"
      "Vergleiche ходи́л / е́здил = war dort und ist wieder zurück.\nFormen: пошёл, пошла́, пошли́ / пое́хал, пое́хала, пое́хали.")
regel("shel", wahl("шёл", "шла", "шли", "ехал", "ехала", "ехали"),
      "шёл / е́хал – war gerade unterwegs",
      "Vergangenheit von идти́ / е́хать: eine Richtung, mitten auf dem Weg. Typisch mit когда́: Когда́ я шёл домо́й, … = als ich gerade nach Hause ging, …\n"
      "Formen: шёл, шла, шли (unregelmäßig!) / е́хал, е́хала, е́хали.")
regel("hodil", wahl("ходил", "ходила", "ходили", "ездил", "ездила", "ездили"),
      "ходи́л / е́здил – war dort (hin und zurück)",
      "Vergangenheit von ходи́ть / е́здить: einmal hin und wieder zurück – die Person ist jetzt wieder da. "
      "Вчера́ я ходи́л в кино́ = gestern war ich im Kino. Darum die Antwort auf „Где ты был?“.\n"
      "Auch: früher regelmäßig – Ра́ньше она́ е́здила на рабо́ту на авто́бусе.")
regel("idti", wahl("иду", "идёшь", "идёт", "идём", "идёте", "идут", "идти"), "идти́ – gehen (in eine Richtung)",
      "идти́ = gehen, zu Fuß und gerade unterwegs in eine Richtung: я иду́, ты идёшь, он идёт, они́ иду́т.\n"
      "Bei Zügen, Bussen und dem Unterricht sagt man auch идёт: по́езд идёт в Москву́, уро́к идёт.")
regel("ekhat", wahl("еду", "едешь", "едет", "едем", "едете", "едут", "ехать"), "е́хать – fahren (in eine Richtung)",
      "е́хать = fahren, gerade unterwegs in eine Richtung: я е́ду, ты е́дешь, он е́дет, они́ е́дут. Wohin? → в/на + Akkusativ.\n"
      "Regelmäßig oder hin und zurück: е́здить.")
regel("hodit", wahl("хожу", "ходишь", "ходит", "ходим", "ходите", "ходят", "ходить", "езжу", "ездишь", "ездит", "ездим", "ездите", "ездят", "ездить"),
      "ходи́ть / е́здить – regelmäßig, hin und her",
      "ходи́ть (zu Fuß) und е́здить (fahren) beschreiben Bewegung, die sich wiederholt oder keine feste Richtung hat:\n"
      "regelmäßig – Я хожу́ в шко́лу ка́ждый день; hin und her – Кот хо́дит по цепи́ = der Kater geht auf der Kette (hin und her); ходи́ть по па́рку.\n"
      "Formen: хожу́, хо́дишь, хо́дит … / е́зжу, е́здишь, е́здит … Gerade jetzt in eine Richtung: идти́ / е́хать.")
regel("priletet", wahl("прилетел", "прилетела", "прилетели", "прилетели", "приехал", "приехала", "приехали", "приедем", "прилетим"),
      "Ankommen (vollendet)",
      "при- bedeutet „an-, herbei-“: прилете́ть = (mit dem Flugzeug) ankommen, прие́хать = (mit dem Zug/Auto) ankommen.\n"
      "Vergangenheit nach dem Subjekt: он прилете́л, она́ прилете́ла, вы/они́ прилете́ли.\n"
      "Vollendet: Die Präsens-Endungen bedeuten Zukunft – мы прилети́м, мы прие́дем = wir werden ankommen.\nHier: {L}")
regel("perfekt_vergangen", rf"(?<np>{wahl('пришёл', 'пришла', 'пришло', 'пришли', 'потерял', 'потеряла', 'потеряли', 'нашёл', 'нашла', 'нашли', 'забыл', 'забыла', 'купил', 'купила', 'посадил', 'выросла', 'вырос', 'позвал', 'позвала', 'позвали', 'съели', 'съел', 'съела', 'дала', 'дал', 'отдал', 'отдала', 'взял', 'взяла', 'заказал', 'заказала', 'положил', 'положила', 'сказал', 'сказала', 'увидел', 'увидела', 'поймал', 'поймала', 'вытянули', 'вытащили', 'прошла', 'прошёл', 'прошло', 'прошли')})",
      "Vergangenheit",
      "Die Vergangenheit richtet sich nach dem Subjekt: männlich -л, weiblich -ла, sächlich -ло, Plural -ли (он потеря́л, она́ потеря́ла, оно́ потеря́ло, они́ потеря́ли).\n"
      "Einige Verben sind männlich ohne -л: он пришёл (она́ пришла́, они́ пришли́), он нашёл, он вы́рос.\n"
      "Bei „ich“ und „du“ zählt das eigene Geschlecht: я потеря́л (Mann), я потеря́ла (Frau).\nHier: {L}")
regel("tyanet", wahl("тянет-потянет", "тянут-потянут"), "тя́нет-потя́нет – zieht und zieht",
      "Präsens von тяну́ть (ziehen): он тя́нет, они́ тя́нут. Das Märchen erzählt hier lebhaft in der Gegenwart, obwohl es Vergangenes ist.\n"
      "Die Doppelung mit по- malt die Mühe aus: „ziehen und ziehen“.")
regel("bylo", wahl("было", "был", "была", "были"), "Vergangenheit von быть",
      "быть (sein): был (m), была́ (f), бы́ло (n), бы́ли (Pl). Im Präsens fällt „sein“ meist weg.\n"
      "Mit у: у меня́ бы́ло … = ich hatte … Bei Mengenangaben steht meist бы́ло.")
regel("budete", wahl("будете", "будешь", "буду", "будет", "будем", "будут"), "Zukunft von быть",
      "бу́ду, бу́дешь, бу́дет … = werde, wirst, wird. Mit einem unvollendeten Infinitiv: Zukunft – Вы бу́дете плати́ть ка́ртой? = Werden Sie mit Karte zahlen?\n"
      "Beim Anbieten höflich: Чай бу́дете? = Möchten Sie Tee? (wörtlich „Werden Sie Tee (haben)?“). Beim Rechnen: Ско́лько бу́дет …? = Wie viel ist …?")
regel("hotet", wahl("хочу", "хочешь", "хочет", "хотим", "хотите", "хотят", "хотел бы", "хотела бы", "хотел", "хотела"),
      "хоте́ть = wollen (unregelmäßig)",
      "я хочу́, ты хо́чешь, он хо́чет, мы хоти́м, вы хоти́те, они́ хотя́т.\nHöflicher mit бы: я хоте́л бы (Mann) / хоте́ла бы (Frau) = ich hätte gern.")
regel("ostalos", wahl("осталось", "остался", "осталась", "остались"), "оста́ться = übrig bleiben",
      "Bei ско́лько und Mengenangaben steht das Verb sächlich im Singular: ско́лько оста́лось? – оста́лось пять.")
regel("imperativ", wahl("дайте", "дай", "покажите", "покажи", "положите", "положи", "купите", "купи", "нарежьте", "нарежь",
                        "откройте", "открой", "проходите", "проходи", "повторите", "повтори", "возьмите", "возьми",
                        "подождите", "подожди", "садитесь", "садись", "пишите", "пиши", "читайте", "читай", "прочитай",
                        "прочитайте", "слушайте", "слушай", "посмотрите", "посмотри", "идите", "иди", "входите",
                        "предъявите", "поставьте", "поставь", "налейте", "налей", "принесите", "принеси", "взвесьте",
                        "приходите", "заходите", "проверьте", "пройдите", "подойдите", "откройте", "покажите", "встаньте", "встань", "сядьте", "сядь"),
      "Befehlsform (Imperativ)",
      "Mit -те: höflich (Sie) oder an mehrere – Да́йте, Покажи́те, Откро́йте.\nOhne -те: an eine Person, die man duzt – Дай, Покажи́, Откро́й.\nMit пожа́луйста wird daraus eine freundliche Bitte.")
regel("refl", r"[\p{L}]{3,}(?:ся|сь)(?<!(?:вся|ось|гусь|лось|рысь|высь|подпись|рукопись|здесь|весь|смесь|взвесь))", "Reflexives Verb (-ся/-сь)",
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
regel("familienname_f", r"(?!(?:Раскольникова|Карамазова)(?![\p{L}]))[А-Я][\p{L}]{2,}(?:ова|ева)", "Familienname, weiblich",
      "Frauen tragen die weibliche Form des Familiennamens: Во́лков → Во́лкова, Петро́в → Петро́ва, Кузнецо́в → Кузнецо́ва.",
      gross=True)
KEINWORT = r"(?!(?:и|или|а|но|в|во|на|с|со|по|из|до|у|к|за|о|не|это|как|что|мало|много|нет|тоже|очень|можно|нельзя|надо|нужно)(?![\p{L}]))"
# Kurzformen als Aussage („Приме́рочная свобо́дна“) sind kein Nomen hinter dem Adjektiv
KEIN_KURZ = (r"(?!(?:свободен|свободна|свободно|свободны|занят|занята|занято|заняты|открыт|открыта|открыто|открыты|закрыт|закрыта|"
             r"закрыто|закрыты|готов|готова|готово|готовы|пуст|пуста|пусто|пусты|нужен|нужна|нужно|нужны)(?![\p{L}]))")
ADJ_ENDUNG = r"(?:ый|ий|ой|ая|яя|ое|ее|ые|ие|ую|юю|ого|его|ом|ем|ым|им|ых|их)"
regel("demonstrativ", rf"(?<dem>этот|эта|эти|этого|этой|этом|эту|этим|этих)\s+(?<np>(?:[\p{{L}}]+{ADJ_ENDUNG}\s+)?{KEINWORT}[\p{{L}}-]{{2,}})"
                      rf"|это\s+[\p{{L}}]+(?:ое|ее)\s+{KEINWORT}[\p{{L}}-]{{2,}}"
                      rf"|(?<=(?:стоит|стоят|нравится|возьму|беру)\s)это\s+{KEINWORT}[\p{{L}}-]{{2,}}",
      "э́тот / э́та / э́то / э́ти = dieser",
      "Das Demonstrativ richtet sich wie ein Adjektiv nach dem Nomen: э́тот се́рый костю́м (m), э́та бе́лая руба́шка (f), э́то пальто́ (n), э́ти брю́ки (Pl).\n"
      "Steht э́то allein am Satzanfang, heißt es dagegen „das (ist)“: Э́то мой брат.")
ADJ_M_TEXT = ("Das Adjektiv richtet sich nach dem Nomen. Männliche Endung: -ый/-ий (betont -о́й) – sie passt nur zu männlichen Nomen: кра́сный чемода́н, си́ний рюкза́к, большо́й паке́т.\n"
              "Weiblich: -ая/-яя, sächlich: -ое/-ее, Plural: -ые/-ие.\n" + GESCHLECHT)
regel("adj_m", r"(?:(?!(?:дмитрий|василий|геннадий|евгений|григорий|аркадий|анатолий|виталий|юрий)(?![\p{L}]))[\p{L}]+(?:ый|ий)\s+)+" + KEINWORT + KEIN_KURZ + r"[\p{L}-]{2,}",
      "Adjektiv: männliche Endung", ADJ_M_TEXT)
regel("adj_m_oj", r"(?:[\p{L}\u0301]+о\u0301й\s+)+(?!(?:и|или|а|но|в|на|с|не)(?![\p{L}\u0301]))[\p{L}\u0301-]{2,}", "Adjektiv: männliche Endung", ADJ_M_TEXT, betont=True)
regel("adj_f", r"(?:[\p{L}]+(?:ая|яя)\s+)+" + KEINWORT + KEIN_KURZ + r"[\p{L}-]{2,}", "Adjektiv: weibliche Endung",
      "Das Adjektiv richtet sich nach dem Nomen. Weibliche Endung: -ая/-яя – sie passt nur zu weiblichen Nomen: больша́я су́мка, си́няя ку́ртка.\n"
      "Männlich: -ый/-ий/-о́й, sächlich: -ое/-ее, Plural: -ые/-ие. Als Objekt (Akkusativ) wird -ая zu -ую: Я ищу́ чёрную ю́бку.\n" + GESCHLECHT)
regel("adj_akk_f", r"(?:[\p{L}]+(?:ую|юю)\s+)+" + KEINWORT + r"[\p{L}-]{2,}", "Adjektiv im Akkusativ: weibliche Endung",
      "Als Objekt (Akkusativ) enden weibliche Adjektive auf -ую/-юю, das Nomen auf -у/-ю: Я ищу́ чёрную ю́бку, си́нюю ку́ртку.\n"
      "Das passt nur zu weiblichen Nomen im Singular. Bei männlichen Sachen und im Plural bleibt die Form wie im Nominativ: Я ищу́ бе́лый сви́тер, си́ние брю́ки.")
regel("adj_n", r"(?:[\p{L}]+(?:ое|ее)\s+)+" + KEINWORT + KEIN_KURZ + r"[\p{L}-]{2,}", "Adjektiv: sächliche Endung",
      "Das Adjektiv richtet sich nach dem Nomen. Sächliche Endung: -ое/-ее – sie passt nur zu sächlichen Nomen: большо́е окно́, голубо́е мо́ре, кра́сное пла́тье.\n"
      "Männlich: -ый/-ий/-о́й, weiblich: -ая/-яя, Plural: -ые/-ие.\n" + GESCHLECHT)
regel("adj_pl", r"(?:[\p{L}]+(?:ые|[кгхжшчщ]ие)\s+)+" + KEINWORT + KEIN_KURZ + r"[\p{L}-]{2,}", "Adjektiv + Nomen (Plural)",
      "Im Plural enden Adjektive auf -ые/-ие – für alle Geschlechter gleich: почто́вые я́щики, но́вые уче́бники.")
regel("eto", r"это", "Э́то = das (ist)",
      "Э́то … = Das ist …: Im Präsens fällt „ist“ weg. э́то bleibt immer gleich, egal ob danach ein Mann, eine Frau oder ein Ding kommt.")
regel("vot_hier", r"вот\s+здесь", "Вот здесь = genau hier",
      "Вот zeigt auf etwas Nahes: вот здесь = genau hier, gleich hier (wörtlich „da – hier“). Gegenstück zu вон там = dort drüben.\n"
      "Dahinter steht kein Nomen im Nominativ – здесь ist ein Ortswort.")
regel("von_tam", r"вон\s+там", "Вон там = dort drüben",
      "Вон zeigt auf etwas Entferntes: вон там = dort drüben (man zeigt mit der Hand dorthin). Gegenstück zu вот здесь = gleich hier.\n"
      "Ohne Zeigen sagt man nur там (dort): Там, позади́ вас.")
regel("vot", r"вот", "Вот = hier ist / da ist",
      "Zeigewort: Вот па́спорт. = Hier ist der Pass. Danach steht der Nominativ.")
regel("est_chto", r"(?<wem>мне|тебе|вам|нам|ему|ей)\s+есть\s+что\s+[\p{L}]+", "есть что + Infinitiv",
      "Вам есть что деклари́ровать? = Haben Sie etwas zu verzollen? (wörtlich „Ist Ihnen etwas zu deklarieren?“). Die Person steht im Dativ: {wem}.\n"
      "Die Antwort „nichts“: Мне не́чего деклари́ровать.")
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
      "Wer etwas braucht, steht im Dativ: Мне ну́жен костю́м = Ich brauche einen Anzug (wörtlich „mir ist ein Anzug nötig“).")
regel("instr_mittel", wahl("наличными", "картой"), "Instrumental: womit?",
      "Das Mittel steht im Instrumental, ohne Präposition: нали́чными (bar, wörtlich „mit Bargeld“), ка́ртой (mit Karte).")
regel("instr_zeit", wahl("днём", "ночью", "утром", "вечером", "летом", "зимой", "весной", "осенью"), "Instrumental: wann?",
      "Tageszeiten und Jahreszeiten stehen im Instrumental ohne Präposition: у́тром (morgens), днём (tagsüber), ве́чером, но́чью; ле́том, зимо́й, весно́й, о́сенью.")
regel("richtung", wahl("туда", "сюда", "обратно", "налево", "направо", "наверх", "вниз", "домой"), "Richtung: wohin?",
      "Richtungswörter beantworten „wohin?“: туда́ (dorthin), сюда́ (hierher), обра́тно (zurück), нале́во/напра́во (nach links/rechts), наве́рх/вниз (nach oben/unten), домо́й (nach Hause).\n"
      "Zum Vergleich „wo?“: там, здесь, сле́ва/спра́ва, наверху́/внизу́, до́ма.")
regel("dativ_inf", r"(?<wem>вам|тебе|мне)\s+[\p{L}]+(?:ть|ти|чь)(?![\p{L}])", "Dativ + Infinitiv",
      "„{wem} + Infinitiv“ fragt, ob etwas getan werden soll: Вам наре́зать? = Soll ich es Ihnen aufschneiden? – kurz und höflich, ohne „soll ich“.")
regel("nechego", r"(?:мне|тебе|вам|нам)\s+не\s+нечего|(?:мне|тебе|вам|нам)\s+нечего\s+[\p{L}]+", "не́чего + Infinitiv",
      "Мне не́чего деклари́ровать = Ich habe nichts zu verzollen (wörtlich „mir ist nichts zu deklarieren“). Die Person steht im Dativ.")
regel("nibud", r"[\p{L}]+-нибудь", "-нибудь = irgend-",
      "что́-нибудь (irgendetwas), кто́-нибудь (irgendjemand), где́-нибудь (irgendwo). Что́-нибудь ещё? = Sonst noch etwas?")
regel("pomogat", wahl("помогает", "помогают", "помогать", "помогите", "помоги"), "помога́ть + Dativ",
      "Wem hilft man? Im Russischen steht die Person im Dativ: помога́ет пассажи́рам (den Fahrgästen), помоги́те мне.")
regel("zhdat", wahl("ждёт", "ждут", "жду", "ждать", "ждём"), "ждать + Akkusativ",
      "ждать (warten auf) steht ohne Präposition: ждёт бага́ж = wartet auf das Gepäck. Bei Unbestimmtem auch Genitiv: ждать по́езда.\n"
      "Bei Personen steht der Akkusativ: ждать пассажи́ра. Männliche belebte Wörter sehen dann wie der Genitiv aus (пассажи́р → пассажи́ра, Ивано́в → Ивано́ва). Вас ждут = man erwartet Sie.")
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
      "Vollendete Verben haben kein Präsens: Ihre Präsens-Endungen bedeuten Zukunft. Сейча́с принесу́ = Ich bringe es gleich.")
regel("genitiv_attr", wahl("дата рождения", "место рождения", "цель поездки", "розыск багажа", "доска объявлений", "расписание уроков",
                           "зал ожидания", "песня вороны", "конец урока", "конце урока", "конце зала", "тумане моря",
                           "начальник поезда", "номер вагона", "номер места"),
      "Nomen + Genitiv = „… des …“",
      "Das zweite Nomen steht im Genitiv und bestimmt das erste näher: да́та рожде́ния = Datum der Geburt (Geburtsdatum), расписа́ние уро́ков = Plan der Stunden (Stundenplan).\n"
      "Im Deutschen wird daraus oft ein zusammengesetztes Wort.")
regel("dobro_pozh", r"добро\s+пожаловать", "Willkommen!",
      "Feste Begrüßungsformel. Wohin? → в/на + Akkusativ: Добро́ пожа́ловать в Москву́!")
regel("spasibo_bolshoe", r"спасибо\s+большое|большое\s+спасибо", "Vielen Dank!",
      "спаси́бо ist sächlich, darum большо́е (nicht большо́й): Спаси́бо большо́е! = Vielen Dank!")
regel("privet_poka", wahl("привет", "пока"), "Hallo / Tschüss (du)",
      "Приве́т (Hallo) und Пока́ (Tschüss) sagt man nur zu Freunden, Kindern, Familie. Höflich: Здра́вствуйте / До свида́ния.")
regel("ne_verb", r"не\s+(?:курю|курит|надо|знаю|понимаю|пришёл|пришла|пришли|работает|могу)", "не = nicht",
      "не steht direkt vor dem Wort, das verneint wird – meist vor dem Verb: Я не курю́ = Ich rauche nicht. Мой чемода́н не пришёл.")
regel("imperativ2", wahl("нажми", "нажмите", "не волнуйтесь", "проходите"), "Befehlsform (Imperativ)",
      "Mit -те: höflich (Sie) oder an mehrere; ohne -те: an eine Person, die man duzt. Не волну́йтесь = Machen Sie sich keine Sorgen.")
regel("partizip_kurz", wahl("отменён", "отменена", "отменено", "отменены", "задержан", "задержана", "задержано", "задержаны",
                            "запрещён", "запрещена", "запрещено", "запрещены", "изменён", "изменена", "изменено", "изменены"),
      "Kurzform des Partizips (Zustand)",
      "Die Kurzform des Partizips sagt, in welchem Zustand etwas ist, und richtet sich nach dem Subjekt: рейс (m) отменён = der Flug ist gestrichen, поса́дка (f) отменена́, куре́ние (n) запрещено́ = Rauchen ist verboten, вы́ход (m) изменён = das Gate wurde geändert.\n"
      "Endungen: m ohne Endung (-ён/-ан), f -а, n -о, Plural -ы. Typisch auf Tafeln und in Durchsagen: заде́ржан, отменён.")
regel("ne_imperativ", r"не\s+(?:оставляйте|оставляй|курите|кури|забывайте|забывай|опаздывайте|опаздывай|трогайте|трогай)(?![\p{L}])",
      "Verbot: не + unvollendeter Imperativ",
      "Ein Verbot wird mit не und dem Imperativ des unvollendeten Verbs gebildet: Не оставля́йте бага́ж без присмо́тра = Lassen Sie das Gepäck nicht unbeaufsichtigt.\n"
      "Die Bitte „tun Sie es“ steht dagegen meist im vollendeten Aspekt: Оста́вьте бага́ж здесь. Höflich mit пожа́луйста.")
regel("unbestimmt_pers", wahl("просят", "продают"), "„man“ = 3. Person Plural ohne они́",
      "Wenn nicht wichtig ist, wer handelt, steht das Verb in der 3. Person Plural ohne Subjekt: В кио́ске продаю́т ко́фе = Im Kiosk verkauft man Kaffee. Пассажи́ров про́сят подойти́ … = Die Fluggäste werden gebeten, zu kommen …\n"
      "Im Deutschen entspricht „man“ oder das Passiv.")


regel("praedikativ", r"(?<np>" + KEINWORT + r"(?!(?:очень|тоже|так|совсем|мне|тебе|вам|ему|ей|нам|им)(?![\p{L}]))[\p{L}-]{2,})\s+(?:(?<wem>мне|тебе|вам|ему|ей|нам|им)\s+)?(?:очень\s+)?(?!(?:дмитрий|василий|геннадий|евгений|григорий|аркадий|анатолий|виталий|юрий|покой)(?![\p{L}]))(?<adj>[\p{L}]+(?:ый|ий|ой|ая|яя|ое|ее|ые|ие))(?=\s*[.!?]|$)", "Adjektiv als Aussage",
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
