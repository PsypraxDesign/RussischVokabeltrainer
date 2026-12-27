"""Erzeugt module/poezd/modul.json und inhalt.json (Zug von innen: Moskau – Kasan).

Plätze, Aufträge und Antworten (mit typischen Fehlern) entstehen hier aus wenigen
Tabellen, damit alle Formen einheitlich sind. Alle Reisenden sind erfunden.
Aufruf aus dem Gorod-Ordner:
    python werkzeuge/poezd_inhalt.py
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "petersburg"))
from poezdka import POEZDKA          # Stufe „Fahrt nach St. Petersburg“
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "module", "poezd")
os.makedirs(os.path.join(B, "grafik"), exist_ok=True)

modul = {
  "titel": {"ru": "по́езд", "de": "Zug"},
  "praeposition": "в",
  "satz_hin": "Я сажу́сь в по́езд.",
  "satz_hin_de": "Ich steige in den Zug.",
  "stufen": ["poezdka", "entdecken", "hoeren", "platz", "verstauen", "tee", "provodnitsa", "sosedi", "dialog", "klasse", "durchsagen"],
  "stufen_titel": {"poezdka": "Zugreise", "entdecken": "Entdecken", "hoeren": "Hören & Zeigen", "platz": "Platz finden", "verstauen": "Gepäck verstauen",
                   "tee": "Tee bestellen", "provodnitsa": "Bettwäsche & Wecken", "sosedi": "Mitreisende", "dialog": "Speisewagen",
                   "klasse": "Zugklassen", "durchsagen": "Durchsagen"},
  "grafik": {"aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg", "raum3d": "raum3d.js",
             "raum3d_laden": {"zeichen": "🚂", "text": "Der Zug wird bereitgestellt …"}},
  "in_stadt": False,
  "farbe": "#1f6b4a",
  "breite": 270
}

# ------------------------------------------------------------------ Wörter der Stufen
# (id, Russisch, Deutsch, Genus, Beispielsatz, Hinweis)
W = [
 ("provodnitsa", "проводни́ца", "die Schaffnerin", "f", "Проводни́ца разно́сит чай.", "Sie betreut einen Wagen: Fahrkarten, Bettwäsche, Tee. Männlich: проводни́к"),
 ("titan", "тита́н", "der Heißwasserkessel (Titan)", "m", "В тита́не всегда́ есть кипято́к.", "кипято́к = kochendes Wasser aus dem Titan, kostenlos für alle"),
 ("podstakannik", "подстака́нник", "der Teeglashalter", "m", "Стака́н с ча́ем стои́т в подстака́ннике.", "Das Teeglas im Metallhalter – typisch für russische Züge"),
 ("kupe", "купе́", "das Abteil", "n", "В купе́ четы́ре ме́ста.", "unveränderlich und sächlich: в купе́, из купе́, о купе́"),
 ("polka", "по́лка", "die Liege", "f", "Моя́ по́лка — ве́рхняя.", "Im Zug heißt по́лка die Liege (sonst das Regal): ни́жняя / ве́рхняя по́лка = untere / obere; на ве́рхней по́лке"),
 ("stolik", "сто́лик", "das Tischchen", "m", "У окна́ стои́т сто́лик.", "Verkleinerungsform von стол – der Tisch"),
 ("belyo", "посте́льное бельё", "die Bettwäsche", "n", "Посте́льное бельё лежи́т на по́лке.", "nur Einzahl und sächlich: das ganze Set für das Bett"),
 ("podushka", "поду́шка", "das Kissen", "f", "Поду́шка мя́гкая.", None),
 ("odeyalo", "одея́ло", "die Decke (zum Zudecken)", "n", "Одея́ло тёплое.", "Nicht verwechseln mit ска́терть (Tischdecke)"),
 ("chemodan", "чемода́н", "der Koffer", "m", "Чемода́н стои́т под ни́жней по́лкой.", "Unter der unteren Liege ist ein Kasten für große Koffer"),
 ("poputchik", "попу́тчик", "der Mitreisende", "m", "Мой попу́тчик чита́ет газе́ту.", "wörtlich: wer denselben Weg (путь) hat. Weiblich: попу́тчица"),
 ("marshrut", "расписа́ние", "der Fahrplan", "n", "Расписа́ние виси́т в коридо́ре.", "Der Aushang zeigt alle Halte der Strecke. по расписа́нию = planmäßig"),
 ("tualet", "туале́т", "die Toilette", "m", "Туале́т — в конце́ ваго́на.", "Vor Bahnhöfen ist er oft закры́т (geschlossen)"),
 ("stopkran", "стоп-кра́н", "die Notbremse", "m", "Стоп-кра́н нельзя́ тро́гать!", "кран = der Hahn: der „Stopp-Hahn“. Nur im Notfall ziehen! Genitiv: стоп-кра́на"),
 ("restoran", "ваго́н-рестора́н", "der Speisewagen", "m", "Мы идём в ваго́н-рестора́н.", "в ваго́не-рестора́не – im Speisewagen (beide Teile bekommen die Endung)"),
 ("ofitsiant", "официа́нт", "der Kellner", "m", "Официа́нт принёс меню́.", "Weiblich: официа́нтка"),
 ("menyu", "меню́", "die Speisekarte", "n", "Меню́ лежи́т на столе́.", "unveränderlich und sächlich: меню́ hat keine Endungen"),
 ("platskart", "плацка́рт", "der Großraum-Liegewagen", "m", "В плацка́рте нет двере́й.", "offene Buchten ohne Türen (im Bahnhof-Modul: „offener Schlafwagen“) – die günstige Klasse; в плацка́рте = im Platzkartenwagen"),
 ("sv", "спа́льный ваго́н", "der Schlafwagen (СВ, 1. Klasse)", "m", "В спа́льном ваго́не в купе́ два ме́ста.", "Kurz: СВ, gesprochen «эс-вэ́». Die teuerste Klasse: nur zwei Plätze, beide unten"),
 ("kreslo", "кре́сло", "der Sitz, der Sessel", "n", "В сидя́чем ваго́не есть удо́бные кре́сла.", "сидя́чий ваго́н = der Sitzwagen (günstig, für Tagesfahrten)"),
]

# ------------------------------------------------------------------ Drumherum
# Jedes Ding und jede Fläche hat einen Namen – auch Boden, Wand, Decke, Lampen, Fenster, Tür.
# (id, Russisch, Deutsch, Genus, Beispielsatz, Hinweis)
U = [
 ("pol", "пол", "der Boden, der Fußboden", "m", "Пол в ваго́не чи́стый.", "на полу́ – auf dem Boden (Sonderendung -у)"),
 ("stena", "стена́", "die Wand", "f", "Сто́лик стои́т у стены́.", "на стене́ – an der Wand"),
 ("potolok", "потоло́к", "die Decke (des Raums)", "m", "На потолке́ ла́мпа.", "на потолке́ – an der Decke (das о fällt aus)"),
 ("okno", "окно́", "das Fenster", "n", "Я смотрю́ в окно́.", "в окно́ – zum Fenster hinaus (Akkusativ); у окна́ – am Fenster. Mehrzahl: о́кна"),
 ("dver", "дверь", "die Tür", "f", "Дверь купе́ закры́та.", "weiblich, obwohl auf -ь: э́та дверь; в плацка́рте нет двере́й – im Platzkartenwagen gibt es keine Türen"),
 ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа све́тит над по́лкой.", None),
 ("koridor", "коридо́р", "der Gang (im Wagen)", "m", "Коридо́р в ваго́не у́зкий.", "в коридо́ре – im Gang; so heißt der lange Seitengang des Wagens"),
 ("tambur", "та́мбур", "der Vorraum (Tambur)", "m", "В та́мбуре о́чень хо́лодно.", "der Raum am Wagenende bei der Außentür; в та́мбуре – im Vorraum"),
 ("perekhod", "перехо́д", "der Übergang (zwischen den Wagen)", "m", "Перехо́д ведёт в друго́й ваго́н.", "Durch den Übergang geht man von Wagen zu Wagen"),
 ("kovyor", "ковёр", "der Läufer, der Teppich", "m", "На полу́ в коридо́ре лежи́т ковёр.", "Genitiv: ковра́ – das ё fällt weg, die Betonung wandert"),
 ("zanaveska", "занаве́ска", "die Gardine", "f", "Занаве́ска виси́т у окна́.", None),
 ("lestnitsa", "ле́сенка", "die Trittleiter", "f", "Ле́сенка ведёт на ве́рхнюю по́лку.", "ле́стница = die Treppe, ле́сенка = die kleine Leiter"),
 ("kryuchok", "крючо́к", "der Haken", "m", "На крючке́ виси́т ку́ртка.", "на крючке́ – am Haken (das о fällt aus: крючо́к → крючка́)"),
 ("veshalka", "ве́шалка", "der Kleiderbügel", "f", "Ку́ртка виси́т на ве́шалке.", "пове́сить ку́ртку на ве́шалку – die Jacke an den Bügel hängen"),
 ("zerkalo", "зе́ркало", "der Spiegel", "n", "В купе́ есть большо́е зе́ркало.", "Mehrzahl: зеркала́"),
 ("rakovina", "ра́ковина", "das Waschbecken", "f", "В туале́те есть ра́ковина.", "wörtlich „Muschel“ (die Form). Im Bad das Waschbecken, in der Küche die Spüle"),
 ("mylo", "мы́ло", "die Seife", "n", "Мы́ло лежи́т на ра́ковине.", "мыть ру́ки с мы́лом – die Hände mit Seife waschen"),
 ("bumaga", "туале́тная бума́га", "das Toilettenpapier", "f", "Туале́тная бума́га виси́т на стене́.", "бума́га – das Papier; туале́тный – Toiletten-"),
 ("rozetka", "розе́тка", "die Steckdose", "f", "Телефо́н лежи́т у розе́тки.", "Hier lädt man das Handy auf"),
 ("bagazhnaya_polka", "бага́жная по́лка", "die Gepäckablage", "f", "Рюкза́к лежи́т на бага́жной по́лке.", "бага́жный = Gepäck-; на бага́жную по́лку – wohin?, на бага́жной по́лке – wo?"),
 ("setka", "се́тка", "das Netz (an der Wand)", "f", "В се́тке лежи́т газе́та.", "Für kleine Sachen wie Handy, Zeitung, Brille"),
 ("matras", "матра́с", "die Matratze", "m", "Матра́с мя́гкий.", "Tagsüber sitzt man darauf"),
 ("poruchen", "по́ручень", "der Haltegriff", "m", "Держи́тесь за по́ручень!", "держа́ться за + Akkusativ – sich festhalten. Genitiv: по́ручня (das е fällt aus)"),
 ("nomer", "но́мер", "die Nummer", "m", "Но́мер ме́ста — пять.", "но́мер ваго́на – die Wagennummer, но́мер ме́ста – die Platznummer. Mehrzahl: номера́"),
 ("tablichka", "табли́чка", "das Schild", "f", "На табли́чке напи́сано: «Туале́т».", "das kleine Schild, z. B. an der Tür oder über dem Platz"),
 ("musor", "му́сорный я́щик", "der Mülleimer", "m", "Му́сорный я́щик стои́т в коридо́ре.", "му́сор = der Müll, я́щик = der Kasten, die Kiste"),
 ("ognetushitel", "огнетуши́тель", "der Feuerlöscher", "m", "Огнетуши́тель виси́т на стене́.", "туши́ть = löschen, ого́нь = das Feuer"),
 ("les", "лес", "der Wald", "m", "За окно́м лес.", "в лесу́ – im Wald (Sonderendung -у); aber о ле́се – über den Wald"),
 ("nebo", "не́бо", "der Himmel", "n", "Не́бо за окно́м си́нее.", None),
 ("passazhir", "пассажи́р", "der Fahrgast", "m", "Пассажи́р чита́ет кни́гу.", "Weiblich: пассажи́рка"),
 ("passazhirka", "пассажи́рка", "die Fahrgästin", "f", "Пассажи́рка пьёт чай.", "Männlich: пассажи́р"),
 ("stol", "стол", "der Tisch", "m", "Стол стои́т у окна́.", "Im Speisewagen stehen Tische; das kleine Tischchen im Abteil: сто́лик"),
 ("skatert", "ска́терть", "die Tischdecke", "f", "На столе́ ска́терть.", "endet auf -ь und ist weiblich: на ска́терти"),
 ("divan", "дива́н", "die Sitzbank", "m", "Мы сиди́м на дива́не в ваго́не-рестора́не.", "Hier: die gepolsterte Bank am Tisch; sonst auch das Sofa"),
 ("stoyka", "сто́йка", "die Theke", "f", "Официа́нт стои́т за сто́йкой.", "за сто́йкой – hinter der Theke"),
 ("kukhnya", "ку́хня", "die Küche", "f", "На ку́хне гото́вят суп.", "на ку́хне – in der Küche (mit на!)"),
 ("tarelka", "таре́лка", "der Teller", "f", "На таре́лке лежи́т хлеб.", None),
 ("stakan", "стака́н", "das Glas", "m", "Чай в стака́не.", "Tee trinkt man aus dem Glas (стака́н), nicht aus der Tasse (ча́шка)"),
 ("butylka", "буты́лка", "die Flasche", "f", "Буты́лка стои́т на сто́лике.", "буты́лка воды́ – eine Flasche Wasser"),
 ("tsvety", "цветы́", "die Blumen", "pl", "Цветы́ стоя́т на столе́.", "Einzahl: цвето́к (Genitiv цветка́)"),
 ("sumka", "су́мка", "die Tasche", "f", "Су́мка лежи́т на по́лке.", None),
 ("ryukzak", "рюкза́к", "der Rucksack", "m", "Рюкза́к тяжёлый.", None),
 ("kurtka", "ку́ртка", "die Jacke", "f", "Ку́ртка виси́т на крючке́.", "пове́сить ку́ртку – die Jacke aufhängen"),
 ("gazeta", "газе́та", "die Zeitung", "f", "Он чита́ет газе́ту.", "чита́ть газе́ту – Zeitung lesen (Akkusativ)"),
 ("kniga", "кни́га", "das Buch", "f", "Же́нщина чита́ет кни́гу.", None),
 ("podlokotnik", "подлоко́тник", "die Armlehne", "m", "Рука́ лежи́т на подлоко́тнике.", "wörtlich: „unter dem Ellbogen“ (под + ло́коть)"),
]

FALSCH_DE = {
 "Му́ром.": "Murom.", "Каза́нь.": "Kasan.", "Двена́дцать мину́т.": "Zwölf Minuten.", "Два́дцать мину́ты.": "Zwanzig Minuten.",
 "На пятна́дцать мину́т.": "Um fünfzehn Minuten.", "На де́сять мину́ты.": "Um zehn Minuten.",
 "В оди́н час пять мину́т.": "Um 1:05 Uhr.", "В оди́н час пятна́дцать мину́ты.": "Um 1:15 Uhr.",
 "Рестора́н.": "Der Speisewagen.", "Окна́.": "Die Fenster.", "Че́рез двена́дцать мину́т.": "In zwölf Minuten.",
 "Де́сять мину́т наза́д.": "Vor zehn Minuten.", "В седьмо́м.": "Im siebten.", "В шесто́й.": "Im sechsten.",
 "До двух часо́в но́чи.": "Bis zwei Uhr nachts.", "С двена́дцати часо́в но́чи.": "Ab zwölf Uhr nachts.",
 "Серга́ч.": "Sergatsch.", "Три мину́т.": "Drei Minuten.", "Три́дцать мину́т.": "Dreißig Minuten.",
 "В Кана́ш.": "In Kanasch.", "В Серга́че.": "In Sergatsch.", "Отойти́ от ваго́на.": "Sich vom Wagen entfernen.",
 "Уе́хать на по́езде.": "Mit dem Zug wegfahren.", "По́езд прибу́дет.": "Der Zug kommt an.", "По́езд остано́вится.": "Der Zug hält an.",
 "Вы́йти из ваго́на.": "Aus dem Wagen aussteigen.", "Закры́ть дверь.": "Die Tür schließen.",
 "Свою́ вещь.": "Die eigene Sache.", "Свои́х дете́й.": "Die eigenen Kinder.", "Биле́ты и паспорта́.": "Fahrkarten und Pässe.",
 "Окна́ и две́ри.": "Fenster und Türen.", "В ваго́нах и в та́мбуры.": "In den Wagen und in den Vorräumen.",
 "На платфо́рме и на вокза́ле.": "Auf dem Bahnsteig und im Bahnhof.", "Есть.": "Essen.", "Спать.": "Schlafen.",
 "Официа́нты.": "Die Kellner.", "Попу́тчики.": "Die Mitreisenden.", "За два часа́ до Каза́ни.": "Zwei Stunden vor Kasan.",
 "За час в Каза́ни.": "Eine Stunde vor Kasan.", "Бельё.": "Die Bettwäsche.", "Биле́ты.": "Die Fahrkarten.", "В шесто́м.": "Im sechsten.", "В седьмо́й.": "Im siebten.",
}

def frage(text, de, richtig, richtig_de, *falsch):
    return {"text": text, "de": de, "richtig": {"text": richtig, "de": richtig_de},
            "falsch": [{"text": t, "de": FALSCH_DE[t], "hinweis": h} for t, h in falsch]}

# ------------------------------------------------------------------ Plätze und Ziele
ORD_N = {1: "пе́рвое", 2: "второ́е", 3: "тре́тье", 4: "четвёртое", 5: "пя́тое", 6: "шесто́е", 7: "седьмо́е", 8: "восьмо́е",
         9: "девя́тое", 10: "деся́тое", 11: "оди́ннадцатое", 12: "двена́дцатое", 13: "трина́дцатое", 14: "четы́рнадцатое",
         15: "пятна́дцатое", 16: "шестна́дцатое", 49: "со́рок девя́тое", 50: "пятидеся́тое", 51: "пятьдеся́т пе́рвое",
         52: "пятьдеся́т второ́е", 53: "пятьдеся́т тре́тье", 54: "пятьдеся́т четвёртое"}
WAGEN_NR = {5: "пя́тый", 6: "шесто́й", 7: "седьмо́й", 8: "восьмо́й", 9: "девя́тый"}
WAGEN_IN = {5: "в пя́том", 6: "в шесто́м", 7: "в седьмо́м", 8: "в восьмо́м", 9: "в девя́том"}
KLASSE = {7: "купе́", 8: "плацка́рт", 5: "СВ", 9: "сидя́чий"}
KLASSE_NAME = {7: "купе́ = Wagen 7", 8: "плацка́рт = Wagen 8", 5: "СВ = Wagen 5", 9: "сидя́чий ваго́н = Wagen 9"}

def platz_ziele():
    """Alle 50 Platz-Ziele: Wagen 7 (1–16), 8 (1–12, 49–54), 5 (1–4), 9 (1–12)."""
    z = {}
    def hoehe(n): return ("ни́жнее", "unten") if n % 2 else ("ве́рхнее", "oben")
    for n in range(1, 17):
        r, d = hoehe(n)
        z[f"ziel-m7-{n}"] = {"ru": f"ваго́н 7, ме́сто {n} — {r}", "de": f"Wagen 7, Platz {n} – {d}"}
    for n in list(range(1, 13)) + list(range(49, 55)):
        r, d = hoehe(n)
        if n >= 49:
            z[f"ziel-m8-{n}"] = {"ru": f"ваго́н 8, ме́сто {n} — боково́е {r}", "de": f"Wagen 8, Platz {n} – Seitenplatz {d}"}
        else:
            z[f"ziel-m8-{n}"] = {"ru": f"ваго́н 8, ме́сто {n} — {r}", "de": f"Wagen 8, Platz {n} – {d}"}
    for n in range(1, 5):
        z[f"ziel-m5-{n}"] = {"ru": f"ваго́н 5, ме́сто {n}", "de": f"Wagen 5, Platz {n}"}
    for n in range(1, 13):
        fenster = (n - 1) % 4 in (0, 3)
        z[f"ziel-m9-{n}"] = {"ru": f"ваго́н 9, ме́сто {n} — " + ("у окна́" if fenster else "у прохо́да"),
                              "de": f"Wagen 9, Platz {n} – " + ("am Fenster" if fenster else "am Gang")}
    return z

VERSTAU_ZIELE = {
  "ziel-pod-polku": {"ru": "я́щик под ни́жней по́лкой", "de": "der Kasten unter der unteren Liege"},
  "ziel-bagazhnaya-polka": {"ru": "бага́жная по́лка", "de": "die Gepäckablage über der Tür"},
  "ziel-kryuchok": {"ru": "крючо́к", "de": "der Haken an der Wand"},
  "ziel-veshalka": {"ru": "ве́шалка", "de": "der Kleiderbügel"},
  "ziel-stolik": {"ru": "сто́лик", "de": "das Tischchen am Fenster"},
  "ziel-setka": {"ru": "се́тка", "de": "das Netz an der Wand"},
}

def such_hinweis(w, n):
    """Wie man den Platz findet – je nach Wagenklasse."""
    unten = n % 2 == 1
    if w == 7:
        a = (n - 1) // 4 + 1
        return (f"Wagen 7 ist ein купе́: Abteile mit Tür, der Reihe nach nummeriert – Plätze 1–4 im ersten Abteil, 5–8 im zweiten, "
                f"9–12 im dritten, 13–16 im vierten. Platz {n} liegt im Abteil {a} (Plätze {4 * a - 3}–{4 * a}). "
                f"Ungerade Nummer = unten (ни́жнее), gerade = oben (ве́рхнее): {n} ist {'unten' if unten else 'oben'}.")
    if w == 8 and n < 49:
        a = (n - 1) // 4 + 1
        return (f"Wagen 8 ist ein плацка́рт: offene Buchten ohne Türen, je vier Plätze. Platz {n} liegt in Bucht {a} "
                f"(Plätze {4 * a - 3}–{4 * a}). Ungerade Nummer = unten, gerade = oben: {n} ist {'unten' if unten else 'oben'}.")
    if w == 8:
        return (f"Wagen 8 ist ein плацка́рт. Die Plätze 49–54 sind die Seitenplätze (боковы́е ме́ста) am Fenster, längs zum Wagen, "
                f"gegenüber den Buchten. Ungerade = unten, gerade = oben: {n} ist {'unten' if unten else 'oben'}.")
    if w == 5:
        a = (n - 1) // 2 + 1
        return (f"Wagen 5 ist der СВ (спа́льный ваго́н): nur zwei Abteile mit je zwei Plätzen, alle unten. "
                f"Platz {n} liegt im Abteil {a} (Plätze {2 * a - 1}–{2 * a}).")
    fenster = (n - 1) % 4 in (0, 3)
    return (f"Wagen 9 ist ein сидя́чий ваго́н: nur Sitze, 4 pro Reihe (1–4, 5–8, 9–12). In jeder Reihe: Fenster, Gang, Gang, Fenster – "
            f"der erste und vierte Platz sitzt am Fenster (у окна́), der zweite und dritte am Gang (у прохо́да). Platz {n} sitzt {'am Fenster' if fenster else 'am Gang'}.")

def platz_aufgabe(id, w, n, ru, de):
    # Fahrkarte als Hilfe; zero-padded wie auf dem echten Fahrschein
    falsch = {"wagen": f"Das ist ein anderer Wagen. Gesucht ist Wagen {w} – {WAGEN_NR[w]}. ({'; '.join(KLASSE_NAME.values())}; Speisewagen = 6.)"}
    if w in (7, 8):
        falsch["hoehe"] = (f"Richtiger Wagen, aber oben und unten vertauscht: Platz {n} liegt "
                           f"{'unten (ни́жнее)' if n % 2 else 'oben (ве́рхнее)'} – ungerade Nummern unten, gerade oben.")
    if w == 9:
        falsch["hoehe"] = "Richtiger Wagen, aber Fenster und Gang sind vertauscht. Schau auf die Nummer in der Reihe (Fenster, Gang, Gang, Fenster)."
    falsch["seite"] = ("Richtiger Wagen, aber nicht der richtige Platz. " + such_hinweis(w, n))
    return {"id": id, "ru": ru, "de": de, "ziel": f"ziel-m{w}-{n}",
            "karte": {"poezd": "024Г", "wagen": f"{w:02d}", "mesto": f"{n:03d}", "klasse": KLASSE[w], "ziel_ort": "Каза́нь"},
            "hinweis": such_hinweis(w, n), "falsch": falsch}

PLATZ = [
 platz_aufgabe("p7_5", 7, 5, "Ваш ваго́н — седьмо́й, купе́йный. Ме́сто пя́тое, ни́жнее.",
               "Ihr Wagen ist der siebte, ein Abteilwagen. Platz fünf, unten."),
 platz_aufgabe("p8_54", 8, 54, "У вас плацка́рт: восьмо́й ваго́н, ме́сто пятьдеся́т четвёртое, боково́е ве́рхнее.",
               "Sie haben Platzkart: achter Wagen, Platz 54, Seitenplatz oben."),
 platz_aufgabe("p9_12", 9, 12, "Ва́ше ме́сто — двена́дцатое, у окна́, в девя́том ваго́не.",
               "Ihr Platz ist der zwölfte, am Fenster, im neunten Wagen."),
 platz_aufgabe("p5_3", 5, 3, "Вам в спа́льный ваго́н, пя́тый. Ме́сто тре́тье.",
               "Sie müssen in den Schlafwagen, den fünften. Platz drei."),
 platz_aufgabe("p7_14", 7, 14, "Ваш ваго́н — седьмо́й. Ме́сто четы́рнадцатое, ве́рхнее.",
               "Ihr Wagen ist der siebte. Platz vierzehn, oben."),
 platz_aufgabe("p8_6", 8, 6, "Проходи́те в восьмо́й ваго́н. Ме́сто шесто́е, ве́рхнее.",
               "Gehen Sie in den achten Wagen. Platz sechs, oben."),
 platz_aufgabe("p7_3", 7, 3, "Ваш ваго́н — седьмо́й. Ме́сто тре́тье, ни́жнее.",
               "Ihr Wagen ist der siebte. Platz drei, unten."),
 platz_aufgabe("p8_11", 8, 11, "Вы е́дете в плацка́рте: ваго́н восьмо́й, ме́сто оди́ннадцатое, ни́жнее.",
               "Sie fahren Platzkart: Wagen acht, Platz elf, unten."),
 platz_aufgabe("p9_6", 9, 6, "Ва́ше ме́сто — шесто́е, у прохо́да. Ваго́н девя́тый, сидя́чий.",
               "Ihr Platz ist der sechste, am Gang. Wagen neun, Sitzwagen."),
 platz_aufgabe("p5_2", 5, 2, "Ваш ваго́н — пя́тый, спа́льный. Ме́сто второ́е.",
               "Ihr Wagen ist der fünfte, der Schlafwagen. Platz zwei."),
 platz_aufgabe("p7_11", 7, 11, "Ваш ваго́н — седьмо́й. Ме́сто оди́ннадцатое, ни́жнее.",
               "Ihr Wagen ist der siebte. Platz elf, unten."),
 platz_aufgabe("p8_51", 8, 51, "У вас плацка́рт: ваго́н восьмо́й, ме́сто пятьдеся́т пе́рвое, боково́е ни́жнее.",
               "Sie haben Platzkart: Wagen acht, Platz 51, Seitenplatz unten."),
 platz_aufgabe("p9_4", 9, 4, "Ва́ше ме́сто — четвёртое, у окна́, в девя́том ваго́не.",
               "Ihr Platz ist der vierte, am Fenster, im neunten Wagen."),
 platz_aufgabe("p7_16", 7, 16, "Ваш ваго́н — седьмо́й. Ме́сто шестна́дцатое, ве́рхнее.",
               "Ihr Wagen ist der siebte. Platz sechzehn, oben."),
 platz_aufgabe("p8_49", 8, 49, "Ме́сто со́рок девя́тое, боково́е ни́жнее. Э́то восьмо́й ваго́н.",
               "Platz 49, Seitenplatz unten. Das ist der achte Wagen."),
 platz_aufgabe("p7_9", 7, 9, "Вам в ваго́н но́мер семь. Ме́сто девя́тое, ни́жнее.",
               "Sie müssen in Wagen Nummer sieben. Platz neun, unten."),
 platz_aufgabe("p8_2", 8, 2, "Ваш ваго́н — восьмо́й, плацка́рт. Ме́сто второ́е, ве́рхнее.",
               "Ihr Wagen ist der achte, Platzkart. Platz zwei, oben."),
 platz_aufgabe("p5_4", 5, 4, "Ваш ваго́н — пя́тый. Ме́сто четвёртое.",
               "Ihr Wagen ist der fünfte. Platz vier."),
 platz_aufgabe("p9_7", 9, 7, "Ва́ше ме́сто — седьмо́е, у прохо́да, ваго́н девя́тый.",
               "Ihr Platz ist der siebte, am Gang, Wagen neun."),
 platz_aufgabe("p7_8", 7, 8, "Ваш ваго́н — седьмо́й. Ме́сто восьмо́е, ве́рхнее.",
               "Ihr Wagen ist der siebte. Platz acht, oben."),
]

# Gepäck verstauen: поста́вить (stellen) / положи́ть (legen) / пове́сить (hängen) + куда́ (Akkusativ)
VERB_TIPP = ("поста́вить = hinstellen (was danach aufrecht steht: стои́т – Flasche, Koffer, Rucksack unter der Liege), "
             "положи́ть = hinlegen (was danach flach liegt: лежи́т – Handy, Schirm, Tasche oder Koffer auf der Ablage), "
             "пове́сить = aufhängen (was danach hängt: виси́т – Jacke, Handtuch). Auf die Frage куда́? (wohin?) folgt der Akkusativ")
def verstau(id, ru, de, ding, ziel, danach, danach_de, hinweis, falsch):
    return {"id": id, "ru": ru, "de": de, "ding": ding, "ziel": ziel, "danach": {"ru": danach, "de": danach_de},
            "hinweis": f"{VERB_TIPP}: {hinweis}", "falsch": falsch}

VERSTAUEN = [
 verstau("v1", "Поста́вьте чемода́н под ни́жнюю по́лку.", "Stellen Sie den Koffer unter die untere Liege.",
         "chemodan", "ziel-pod-polku", "Чемода́н стои́т под ни́жней по́лкой.", "Der Koffer steht unter der unteren Liege.",
         "под ни́жнюю по́лку = unter die untere Liege (Richtung: под + Akkusativ); danach steht er под ни́жней по́лкой (Instrumental: wo?). Schwere Koffer stellt man gern in den Kasten unter der unteren Liege.",
         {"ziel-stolik": "Der Koffer ist zu groß für das Tischchen. Gesucht: под ни́жнюю по́лку = unter die untere Liege.",
          "ziel-setka": "Das Netz ist nur für Kleinigkeiten. Der Koffer kommt под ни́жнюю по́лку – unter die untere Liege.",
          "ziel-kryuchok": "Am Haken hängt man Jacken, keinen Koffer. Gesucht: под ни́жнюю по́лку."}),
 verstau("v2", "Положи́те рюкза́к на бага́жную по́лку.", "Legen Sie den Rucksack auf die Gepäckablage.",
         "ryukzak", "ziel-bagazhnaya-polka", "Рюкза́к лежи́т на бага́жной по́лке.", "Der Rucksack liegt auf der Gepäckablage.",
         "на бага́жную по́лку = auf die Gepäckablage (на + Akkusativ: wohin?); danach liegt er на бага́жной по́лке (Präpositiv: wo?).",
         {"ziel-pod-polku": "под ни́жнюю по́лку hieße „unter die untere Liege“. Gesucht: на бага́жную по́лку – die Ablage über der Tür.",
          "ziel-stolik": "сто́лик = das Tischchen. Gesucht: на бага́жную по́лку – die Gepäckablage.",
          "ziel-setka": "се́тка = das Netz an der Wand. Gesucht: на бага́жную по́лку."}),
 verstau("v3", "Пове́сьте ку́ртку на ве́шалку.", "Hängen Sie die Jacke an den Kleiderbügel.",
         "kurtka", "ziel-veshalka", "Ку́ртка виси́т на ве́шалке.", "Die Jacke hängt am Kleiderbügel.",
         "ку́ртка ist weiblich: ку́ртку (Akkusativ). на ве́шалку = an den Bügel (wohin?); danach виси́т на ве́шалке (wo?).",
         {"ziel-kryuchok": "крючо́к ist der Haken – ein anderes Wort. Gesucht ist die ве́шалка, der Kleiderbügel.",
          "ziel-stolik": "Eine Jacke wird aufgehängt, nicht aufs Tischchen gelegt – gesucht: на ве́шалку (Kleiderbügel).",
          "ziel-pod-polku": "Unter der Liege steht Gepäck. Die Jacke wird aufgehängt: на ве́шалку."}),
 verstau("v4", "Пове́сьте полоте́нце на крючо́к.", "Hängen Sie das Handtuch an den Haken.",
         "polotentse", "ziel-kryuchok", "Полоте́нце виси́т на крючке́.", "Das Handtuch hängt am Haken.",
         "крючо́к = der Haken (unbelebt: Akkusativ = Nominativ). Danach: на крючке́ (Präpositiv, das о fällt aus).",
         {"ziel-veshalka": "ве́шалка = der Kleiderbügel – gesucht ist der крючо́к, der kleine Haken an der Wand.",
          "ziel-stolik": "Hier soll das Handtuch hängen (пове́сить), nicht liegen. Gesucht: на крючо́к – an den Haken.",
          "ziel-setka": "Im Netz liegen kleine Dinge. Das Handtuch wird aufgehängt: на крючо́к."}),
 verstau("v5", "Поста́вьте буты́лку на сто́лик.", "Stellen Sie die Flasche auf das Tischchen.",
         "butylka", "ziel-stolik", "Буты́лка стои́т на сто́лике.", "Die Flasche steht auf dem Tischchen.",
         "буты́лка steht senkrecht, also поста́вить; на сто́лик = auf das Tischchen (wohin?), danach на сто́лике (wo?).",
         {"ziel-setka": "Im Netz kann eine Flasche nicht stehen. Gesucht: на сто́лик – auf das Tischchen.",
          "ziel-bagazhnaya-polka": "Dort oben steht sie schlecht und fällt beim Fahren. Gesucht: на сто́лик.",
          "ziel-pod-polku": "Unter die Liege stellt man Koffer. Die Flasche kommt на сто́лик."}),
 verstau("v6", "Положи́те телефо́н в се́тку.", "Legen Sie das Handy ins Netz.",
         "telefon", "ziel-setka", "Телефо́н лежи́т в се́тке.", "Das Handy liegt im Netz.",
         "в се́тку = ins Netz (в + Akkusativ: wohin?); danach лежи́т в се́тке (Präpositiv: wo?). Kleine Dinge kommen ins Netz.",
         {"ziel-stolik": "сто́лик ist das Tischchen – ein anderes Ziel. Gesucht: в се́тку – ins Netz.",
          "ziel-kryuchok": "Am Haken hängen Jacken, kein Handy. Gesucht: в се́тку.",
          "ziel-pod-polku": "Unter der Liege steht großes Gepäck. Das Handy kommt в се́тку – ins Netz."}),
 verstau("v7", "Положи́те зонт на бага́жную по́лку.", "Legen Sie den Schirm auf die Gepäckablage.",
         "zont", "ziel-bagazhnaya-polka", "Зонт лежи́т на бага́жной по́лке.", "Der Schirm liegt auf der Gepäckablage.",
         "зонт liegt, also положи́ть. на бага́жную по́лку (wohin?) → лежи́т на бага́жной по́лке (wo?).",
         {"ziel-veshalka": "Am Kleiderbügel hängt man Kleidung. Gesucht: на бага́жную по́лку.",
          "ziel-stolik": "Ein langer Schirm passt nicht auf das Tischchen. Gesucht: на бага́жную по́лку.",
          "ziel-kryuchok": "Der Haken ist für Jacken und Handtücher. Der Schirm kommt на бага́жную по́лку."}),
 verstau("v8", "Поста́вьте су́мку под по́лку.", "Stellen Sie die Tasche unter die Liege.",
         "sumka", "ziel-pod-polku", "Су́мка стои́т под по́лкой.", "Die Tasche steht unter der Liege.",
         "су́мка ist weiblich: су́мку (Akkusativ). под по́лку = unter die Liege (wohin?) → стои́т под по́лкой (wo?, Instrumental).",
         {"ziel-bagazhnaya-polka": "Das wäre über der Tür. Gesucht: под по́лку – unter die Liege.",
          "ziel-setka": "Eine Tasche passt nicht ins Netz. Gesucht: под по́лку – unter die Liege.",
          "ziel-stolik": "Auf dem Tischchen ist zu wenig Platz. Gesucht: под по́лку – unter die Liege."}),
 verstau("v9", "Пове́сьте ку́ртку на крючо́к.", "Hängen Sie die Jacke an den Haken.",
         "kurtka", "ziel-kryuchok", "Ку́ртка виси́т на крючке́.", "Die Jacke hängt am Haken.",
         "ку́ртка → ку́ртку (Akkusativ). на крючо́к = an den Haken (wohin?) → на крючке́ (wo?).",
         {"ziel-veshalka": "ве́шалка ist der Kleiderbügel – ein anderes Wort. Gesucht ist der крючо́к, der Haken an der Wand.",
          "ziel-setka": "Eine Jacke gehört nicht ins Netz. Gesucht: на крючо́к – an den Haken.",
          "ziel-stolik": "Eine Jacke wird aufgehängt, nicht aufs Tischchen gelegt. Gesucht: на крючо́к."}),
 verstau("v10", "Положи́те су́мку на бага́жную по́лку.", "Legen Sie die Tasche auf die Gepäckablage.",
         "sumka", "ziel-bagazhnaya-polka", "Су́мка лежи́т на бага́жной по́лке.", "Die Tasche liegt auf der Gepäckablage.",
         "су́мка ist weiblich: су́мку. на бага́жную по́лку (wohin?) → на бага́жной по́лке (wo?).",
         {"ziel-pod-polku": "Gesucht: на бага́жную по́лку – oben. под по́лку wäre unter die Liege.",
          "ziel-setka": "Das Netz ist zu klein für eine Tasche. Gesucht: на бага́жную по́лку.",
          "ziel-stolik": "Gesucht: на бага́жную по́лку. Auf dem Tischchen soll der Platz frei bleiben."}),
 verstau("v11", "Положи́те чемода́н на бага́жную по́лку.", "Legen Sie den Koffer auf die Gepäckablage.",
         "chemodan", "ziel-bagazhnaya-polka", "Чемода́н лежи́т на бага́жной по́лке.", "Der Koffer liegt auf der Gepäckablage.",
         "чемода́н → чемода́н (unbelebt: Akkusativ = Nominativ). на бага́жную по́лку (wohin?) → на бага́жной по́лке (wo?).",
         {"ziel-pod-polku": "Gesucht: на бага́жную по́лку – nach oben. под по́лку wäre unter die Liege.",
          "ziel-stolik": "Der Koffer ist zu groß für das Tischchen. Gesucht: на бага́жную по́лку.",
          "ziel-veshalka": "Am Kleiderbügel hängt man Kleidung. Der Koffer kommt на бага́жную по́лку."}),
 verstau("v12", "Положи́те полоте́нце на сто́лик.", "Legen Sie das Handtuch auf das Tischchen.",
         "polotentse", "ziel-stolik", "Полоте́нце лежи́т на сто́лике.", "Das Handtuch liegt auf dem Tischchen.",
         "Hier liegt das Handtuch, also положи́ть (nicht пове́сить). на сто́лик (wohin?) → на сто́лике (wo?).",
         {"ziel-kryuchok": "Am Haken würde es hängen – das wäre пове́сить. Gesucht ist положи́ть на сто́лик.",
          "ziel-veshalka": "Am Bügel würde es hängen – das wäre пове́сить. Gesucht: положи́ть на сто́лик.",
          "ziel-setka": "Gesucht: на сто́лик – auf das Tischchen, nicht ins Netz."}),
 verstau("v13", "Поста́вьте рюкза́к под ни́жнюю по́лку.", "Stellen Sie den Rucksack unter die untere Liege.",
         "ryukzak", "ziel-pod-polku", "Рюкза́к стои́т под ни́жней по́лкой.", "Der Rucksack steht unter der unteren Liege.",
         "рюкза́к steht hier aufrecht, also поста́вить. под ни́жнюю по́лку (wohin?) → под ни́жней по́лкой (wo?).",
         {"ziel-bagazhnaya-polka": "Gesucht: под ни́жнюю по́лку – unter die Liege, nicht nach oben.",
          "ziel-stolik": "Ein Rucksack ist zu groß für das Tischchen. Gesucht: под ни́жнюю по́лку.",
          "ziel-setka": "Das Netz ist zu klein. Gesucht: под ни́жнюю по́лку."}),
 verstau("v14", "Пове́сьте полоте́нце на ве́шалку.", "Hängen Sie das Handtuch an den Kleiderbügel.",
         "polotentse", "ziel-veshalka", "Полоте́нце виси́т на ве́шалке.", "Das Handtuch hängt am Kleiderbügel.",
         "полоте́нце ist sächlich und bleibt im Akkusativ gleich. на ве́шалку (wohin?) → на ве́шалке (wo?).",
         {"ziel-kryuchok": "крючо́к ist der Haken – ein anderes Wort. Gesucht ist die ве́шалка, der Kleiderbügel.",
          "ziel-stolik": "Gesucht: на ве́шалку – aufhängen, nicht auf das Tischchen legen.",
          "ziel-setka": "Ein Handtuch gehört nicht ins Netz. Gesucht: на ве́шалку."}),
 verstau("v15", "Положи́те зонт в се́тку.", "Legen Sie den Schirm ins Netz.",
         "zont", "ziel-setka", "Зонт лежи́т в се́тке.", "Der Schirm liegt im Netz.",
         "в се́тку = ins Netz (wohin?) → лежи́т в се́тке (wo?). Ein zusammengeklappter Schirm passt hinein.",
         {"ziel-bagazhnaya-polka": "Das wäre die Gepäckablage. Gesucht: в се́тку – das Netz an der Wand.",
          "ziel-kryuchok": "Am Haken würde er hängen. Gesucht: в се́тку – hineinlegen.",
          "ziel-stolik": "Gesucht: в се́тку – ins Netz, nicht auf das Tischchen."}),
 verstau("v16", "Положи́те телефо́н на сто́лик.", "Legen Sie das Handy auf das Tischchen.",
         "telefon", "ziel-stolik", "Телефо́н лежи́т на сто́лике.", "Das Handy liegt auf dem Tischchen.",
         "на сто́лик (wohin?) → на сто́лике (wo?). телефо́н = unbelebt, der Akkusativ sieht aus wie der Nominativ.",
         {"ziel-setka": "Gesucht: на сто́лик – auf das Tischchen, nicht в се́тку (ins Netz).",
          "ziel-kryuchok": "Ein Handy hängt man nicht an den Haken. Gesucht: на сто́лик.",
          "ziel-pod-polku": "Unter der Liege steht großes Gepäck. Das Handy kommt на сто́лик."}),
]

auftrag = {
  "ziele": {**platz_ziele(), **VERSTAU_ZIELE},
  "platz": {"titel": "Platz finden",
            "text": "Die Schaffnerin oder die Fahrkarte nennt dir Wagen und Platz. Lies den Satz (oder hör ihn dir an) und tippe im Zug auf den richtigen Platz. "
                    "Unterwegs durch die Wagen: купе́ = 7, плацка́рт = 8, СВ = 5, сидя́чий = 9.",
            "runde": 8, "ziel_muster": "^ziel-m\\d", "aufgaben": PLATZ},
  "verstauen": {"titel": "Gepäck verstauen",
                "text": "Die Schaffnerin sagt dir, wohin dein Gepäck soll. Tippe im Abteil auf die richtige Stelle – das Ding wird dort verstaut. "
                        "Achte auf das Verb: поста́вить (stellen), положи́ть (legen), пове́сить (hängen).",
                "runde": 8, "ziel_muster": "^ziel-(?!m\\d)", "aufgaben": VERSTAUEN},
}

# ------------------------------------------------------------------ Speisewagen (Dialog)
menue = [
 {"id": "chai", "ru": "чай", "de": "einen Tee", "art": "getraenk", "preis": 120, "hinweis": "Im Zug trinkt man ihn aus dem Glas im подстака́нник"},
 {"id": "kofe", "ru": "ко́фе", "de": "einen Kaffee", "art": "getraenk", "preis": 180, "hinweis": "ко́фе ist männlich: чёрный ко́фе"},
 {"id": "kompot", "ru": "компо́т", "de": "ein Kompott", "art": "getraenk", "preis": 140, "hinweis": "kaltes Fruchtgetränk aus gekochtem Obst – sehr russisch"},
 {"id": "sok", "ru": "сок", "de": "einen Saft", "art": "getraenk", "preis": 150},
 {"id": "voda_gaz", "ru": "минера́льная вода́ с га́зом", "akk": "минера́льную во́ду с га́зом", "de": "ein Mineralwasser mit Kohlensäure",
  "art": "getraenk", "preis": 120, "hinweis": "Akkusativ: вода́ → во́ду (auch die Betonung wandert)"},
 {"id": "voda", "ru": "минера́льная вода́ без га́за", "akk": "минера́льную во́ду без га́за", "de": "ein stilles Mineralwasser",
  "art": "getraenk", "preis": 120, "hinweis": "без га́за = ohne Kohlensäure"},
 {"id": "borshch", "ru": "борщ", "de": "Borschtsch", "art": "essen", "preis": 320, "hinweis": "Rote-Bete-Suppe, oft mit saurer Sahne"},
 {"id": "solyanka", "ru": "соля́нка", "akk": "соля́нку", "de": "Soljanka", "art": "essen", "preis": 350, "hinweis": "Akkusativ: соля́нка → соля́нку; kräftige, leicht saure Suppe"},
 {"id": "pelmeni", "ru": "пельме́ни", "de": "Pelmeni", "art": "essen", "preis": 420, "hinweis": "gefüllte Teigtaschen; nur im Plural"},
 {"id": "kotleta", "ru": "котле́та с пюре́", "akk": "котле́ту с пюре́", "de": "ein Hacksteak mit Kartoffelpüree", "art": "essen", "preis": 450,
  "hinweis": "Akkusativ: котле́та → котле́ту; пюре́ ist unveränderlich. Russisch котле́та ist ein gebratenes Hacksteak"},
 {"id": "bliny", "ru": "блины́", "de": "Blini", "art": "essen", "preis": 300, "hinweis": "Blini sind dünne Pfannkuchen"},
 {"id": "salat", "ru": "сала́т", "de": "einen Salat", "art": "essen", "preis": 280},
 {"id": "khleb", "ru": "хлеб", "de": "Brot", "art": "extra", "preis": 30, "hinweis": "Im Speisewagen kostet das Brot extra"},
 {"id": "smetana", "ru": "смета́на", "akk": "смета́ну", "de": "saure Sahne", "art": "extra", "preis": 50, "hinweis": "Akkusativ: смета́на → смета́ну; passt zu борщ, пельме́ни und блины́"},
]
arten = {"getraenk": {"ru": "Напи́тки", "de": "Getränke"}, "essen": {"ru": "Еда́", "de": "Essen"}, "extra": {"ru": "Дополни́тельно", "de": "Dazu"}}

dialog = {
  "start": "begruessung",
  "figuren": {
    "ofitsiant": {"name": "Официа́нт", "stimme": "maennlich", "hotspot": "hs-ofitsiant", "blase": {"x": 0.613, "y": 0.74}},
    "ich": {"stimme": "maennlich"},
  },
  "auftraege": [
    {"de": "Borschtsch mit Brot und einen Tee", "teile": ["borshch", "khleb", "chai"]},
    {"de": "Pelmeni mit saurer Sahne und ein Kompott", "teile": ["kompot", "pelmeni", "smetana"]},
    {"de": "ein Hacksteak mit Kartoffelpüree und einen Saft", "teile": ["sok", "kotleta"]},
    {"de": "Soljanka mit Brot und ein Mineralwasser mit Kohlensäure", "teile": ["voda_gaz", "solyanka", "khleb"]},
    {"de": "Blini mit saurer Sahne und einen Kaffee", "teile": ["kofe", "bliny", "smetana"]},
    {"de": "einen Salat mit Brot und ein stilles Mineralwasser", "teile": ["voda", "salat", "khleb"]},
    {"de": "Borschtsch mit saurer Sahne und Brot und ein Kompott", "teile": ["kompot", "borshch", "smetana", "khleb"]},
    {"de": "Pelmeni und einen Tee", "teile": ["chai", "pelmeni"]},
  ],
  "knoten": {
    "begruessung": {"sprecher": "ofitsiant", "text": "Здра́вствуйте! Проходи́те, сади́тесь.", "de": "Guten Tag! Kommen Sie herein, setzen Sie sich.",
      "optionen": [
        {"text": "Здра́вствуйте! Здесь свобо́дно?", "de": "Guten Tag! Ist hier frei?", "weiter": "svobodno"},
        {"text": "До свида́ния!", "de": "Auf Wiedersehen!", "hinweis": "„До свида́ния“ sagt man zum Abschied – du bist doch gerade erst gekommen: Здра́вствуйте!"},
        {"text": "Спаси́бо, не на́до.", "de": "Danke, nicht nötig.", "hinweis": "Damit lehnst du ab – du möchtest doch im Speisewagen essen."}]},
    "svobodno": {"sprecher": "ofitsiant", "text": "Да, свобо́дно. Вот меню́.", "de": "Ja, hier ist frei. Hier ist die Speisekarte.",
      "optionen": [
        {"text": "Спаси́бо.", "de": "Danke.", "weiter": "getraenk"},
        {"text": "Пожа́луйста.", "de": "Bitte.", "hinweis": "Du bekommst die Speisekarte – also bedankst du dich: Спаси́бо."}]},
    "getraenk": {"sprecher": "ofitsiant", "text": "Что бу́дете пить?", "de": "Was möchten Sie trinken?",
      "auswahl": {"art": "getraenk", "muster": "Мне {akk}, пожа́луйста.", "muster_de": "Für mich {de}, bitte."}, "weiter": "essen"},
    "essen": {"sprecher": "ofitsiant", "text": "А что бу́дете есть?", "de": "Und was möchten Sie essen?",
      "auswahl": {"art": "essen", "muster": "Мне {akk}, пожа́луйста.", "muster_de": "Für mich {de}, bitte."}, "weiter": "noch"},
    "noch": {"sprecher": "ofitsiant", "text": "Что́-нибудь ещё?", "de": "Sonst noch etwas?",
      "auswahl": {"art": "extra", "muster": "Да, ещё {akk}, пожа́луйста.", "muster_de": "Ja, noch {de}, bitte.", "wiederholen": True,
                  "abschluss": {"text": "Нет, спаси́бо. Э́то всё.", "de": "Nein, danke. Das ist alles."}}, "weiter": "bringen"},
    "bringen": {"sprecher": "ofitsiant", "text": "Хорошо́. Сейча́с принесу́.", "de": "Gut. Ich bringe es sofort.", "aktion": "servieren", "weiter": "appetit"},
    "appetit": {"sprecher": "ofitsiant", "text": "Прия́тного аппети́та!", "de": "Guten Appetit!",
      "optionen": [
        {"text": "Спаси́бо!", "de": "Danke!", "weiter": "spaeter"},
        {"text": "Пожа́луйста!", "de": "Bitte!", "hinweis": "Auf „Прия́тного аппети́та“ antwortet man mit „Спаси́бо“, nicht mit „Пожа́луйста“."}]},
    "spaeter": {"sprecher": "ofitsiant", "text": "Всё бы́ло вку́сно?", "de": "War alles lecker?",
      "optionen": [
        {"text": "Да, о́чень вку́сно! Счёт, пожа́луйста.", "de": "Ja, sehr lecker! Die Rechnung, bitte.", "weiter": "zahlart"},
        {"text": "Да, о́чень вку́сно! Меню́, пожа́луйста.", "de": "Ja, sehr lecker! Die Speisekarte, bitte.", "hinweis": "Die Karte hast du schon gesehen – du möchtest zahlen: «Счёт, пожа́луйста»."},
        {"text": "Ещё чай, пожа́луйста.", "de": "Noch einen Tee, bitte.", "hinweis": "Du bist satt und möchtest zahlen: «Счёт, пожа́луйста»."}]},
    "zahlart": {"sprecher": "ofitsiant", "text": "Вы бу́дете плати́ть нали́чными и́ли ка́ртой?", "de": "Zahlen Sie bar oder mit Karte?",
      "optionen": [
        {"text": "Нали́чными.", "de": "Bar.", "zahlart": "bar", "weiter": "summe"},
        {"text": "Ка́ртой, пожа́луйста.", "de": "Mit Karte, bitte.", "zahlart": "karte", "weiter": "summe"}]},
    "summe": {"sprecher": "ofitsiant", "text": "С вас {summe}.", "de": "Das macht {summe_de}.", "aktion": "bezahlen", "weiter": "abschied"},
    "abschied": {"sprecher": "ofitsiant", "text": "Спаси́бо! Счастли́вого пути́!", "de": "Danke! Gute Reise!",
      "optionen": [
        {"text": "До свида́ния!", "de": "Auf Wiedersehen!", "ende": True},
        {"text": "До́брое у́тро!", "de": "Guten Morgen!", "hinweis": "Zum Abschied sagt man „До свида́ния“."}]},
  },
  "zahlarten": True,
}

# ------------------------------------------------------------------ Reise: erfundene Reisende (Москва́ → Каза́нь)
SORTE = {"schwarz": ("Чёрный", "schwarzen Tee", "Зелёный", "зелёный", "grün", "Чёрная", "Schwarzer Tee"),
         "gruen": ("Зелёный", "grünen Tee", "Чёрный", "чёрный", "schwarz", "Зелёная", "Grüner Tee")}
GEBAECK = {"keks": ("пече́нье", "Kekse", 60), "waffel": ("ва́фли", "Waffeln", 70), "schoko": ("шокола́д", "Schokolade", 100)}
TEE_PREIS = 80

WECKEN = {
 "stunde": ("за час до Каза́ни", "eine Stunde vor Kasan",
            [("за два часа́ до Каза́ни", "zwei Stunden vor Kasan", "за два часа́ = zwei Stunden vor Kasan. Laut Zettel eine Stunde: за час."),
             ("за час до Каза́нь", "eine Stunde vor Kasan", "до + Genitiv: до Каза́ни.")]),
 "zwei": ("за два часа́ до Каза́ни", "zwei Stunden vor Kasan",
          [("за час до Каза́ни", "eine Stunde vor Kasan", "за час = eine Stunde vor Kasan. Laut Zettel zwei Stunden: за два часа́."),
           ("за два час до Каза́ни", "zwei Stunden vor Kasan", "Nach два steht der Genitiv Singular: два часа́.")]),
 "halb": ("за полчаса́ до Каза́ни", "eine halbe Stunde vor Kasan",
          [("за час до Каза́ни", "eine Stunde vor Kasan", "за час = eine ganze Stunde. Laut Zettel eine halbe: за полчаса́."),
           ("за полчаса́ в Каза́ни", "eine halbe Stunde vor Kasan", "„Vor Kasan“ heißt до Каза́ни (до + Genitiv). в Каза́ни = in Kasan.")]),
 "sieben": ("в семь часо́в", "um sieben Uhr",
            [("в во́семь часо́в", "um acht Uhr", "во́семь = acht. Laut Zettel sieben Uhr: в семь часо́в."),
             ("в семь часа́", "um sieben Uhr", "Nach семь steht часо́в (Genitiv Plural); часа́ steht nur nach 2, 3 und 4.")]),
}
STADT = {"berlin": ("Берли́н", "Берли́на", "Berlin", "Берли́не"), "muenchen": ("Мю́нхен", "Мю́нхена", "München", "Мю́нхене"),
         "hamburg": ("Га́мбург", "Га́мбурга", "Hamburg", "Га́мбурге"), "koeln": ("Кёльн", "Кёльна", "Köln", "Кёльне"),
         "frankfurt": ("Фра́нкфурт", "Фра́нкфурта", "Frankfurt", "Фра́нкфурте"), "leipzig": ("Ле́йпциг", "Ле́йпцига", "Leipzig", "Ле́йпциге")}
ZWECK = {"dienst": ("командиро́вку", "auf Dienstreise"), "urlaub": ("о́тпуск", "in den Urlaub")}

# Klassenwechsel (Szene „klasse“): von → nach
KLASSEN_FALL = {
 "p2k": dict(
   von_de="im Platzkartenwagen (плацка́рт)", nach_de="ins Abteil (купе́)", posten="допла́та за купе́",
   bitte=("Я е́ду в плацка́рте. Мо́жно перейти́ в купе́?", "Ich fahre im Platzkartenwagen. Kann ich ins Abteil wechseln?",
          [("Я е́ду в плацка́рт. Мо́жно перейти́ в купе́?", "Ich fahre im Platzkartenwagen. Kann ich ins Abteil wechseln?", "Wo du jetzt fährst, steht im Präpositiv: в плацка́рте. в плацка́рт (Akkusativ) hieße „in den Platzkartenwagen hinein“."),
           ("Я е́ду в плацка́рте. Мо́жно перейти́ в плацка́рт?", "Ich fahre im Platzkartenwagen. Kann ich in den Platzkartenwagen wechseln?", "Du möchtest in eine bessere Klasse wechseln: в купе́ (Abteil) – laut Zettel.")]),
   unterschied=("Чем отлича́ется купе́ от плацка́рта?", "Wodurch unterscheidet sich das Abteil vom Platzkartenwagen?",
          [("Что отлича́ется купе́ от плацка́рта?", "Wodurch unterscheidet sich das Abteil vom Platzkartenwagen?", "Wodurch? heißt чем (Instrumental). что heißt „was“."),
           ("Чем отлича́ется купе́ с плацка́рта?", "Wodurch unterscheidet sich das Abteil vom Platzkartenwagen?", "отлича́ться от + Genitiv: от плацка́рта (nicht с).")]),
   erkl=("В купе́ четы́ре ме́ста и дверь. В плацка́рте двере́й нет.", "Im Abteil gibt es vier Plätze und eine Tür. Im Platzkartenwagen gibt es keine Türen.")),
 "k2sv": dict(
   von_de="im Abteil (купе́)", nach_de="in den Schlafwagen (СВ)", posten="допла́та за СВ",
   bitte=("Я е́ду в купе́. Мо́жно перейти́ в СВ?", "Ich fahre im Abteil. Kann ich in den Schlafwagen wechseln?",
          [("Я е́ду в купе́. Мо́жно перейти́ в плацка́рт?", "Ich fahre im Abteil. Kann ich in den Platzkartenwagen wechseln?", "плацка́рт ist die einfachere Klasse. Laut Zettel möchtest du in den СВ (спа́льный ваго́н)."),
           ("Я е́ду в СВ. Мо́жно перейти́ в купе́?", "Ich fahre im Schlafwagen. Kann ich ins Abteil wechseln?", "Umgekehrt: Du fährst im купе́ und möchtest in den СВ wechseln.")]),
   unterschied=("Чем отлича́ется СВ от купе́?", "Wodurch unterscheidet sich der Schlafwagen vom Abteil?",
          [("Что отлича́ется СВ от купе́?", "Wodurch unterscheidet sich der Schlafwagen vom Abteil?", "Wodurch? heißt чем (Instrumental). что heißt „was“."),
           ("Чем отлича́ется СВ с купе́?", "Wodurch unterscheidet sich der Schlafwagen vom Abteil?", "отлича́ться от + Genitiv: от купе́ (nicht с). купе́ bleibt unverändert.")]),
   erkl=("В СВ в купе́ то́лько два ме́ста. Там ти́ше и удо́бнее.", "Im СВ gibt es im Abteil nur zwei Plätze. Dort ist es ruhiger und bequemer.")),
 "s2p": dict(
   von_de="im Sitzwagen (сидя́чий ваго́н)", nach_de="in den Platzkartenwagen (плацка́рт)", posten="допла́та за плацка́рт",
   bitte=("Я е́ду в сидя́чем ваго́не. Мо́жно перейти́ в плацка́рт?", "Ich fahre im Sitzwagen. Kann ich in den Platzkartenwagen wechseln?",
          [("Я е́ду в сидя́чий ваго́н. Мо́жно перейти́ в плацка́рт?", "Ich fahre im Sitzwagen. Kann ich in den Platzkartenwagen wechseln?", "Wo du jetzt sitzt, steht im Präpositiv: в сидя́чем ваго́не."),
           ("Я е́ду в сидя́чем ваго́не. Мо́жно перейти́ в купе́?", "Ich fahre im Sitzwagen. Kann ich ins Abteil wechseln?", "Laut Zettel möchtest du in den плацка́рт (offener Liegewagen) wechseln – das Abteil wäre noch teurer.")]),
   unterschied=("Чем отлича́ется плацка́рт от сидя́чего ваго́на?", "Wodurch unterscheidet sich der Platzkartenwagen vom Sitzwagen?",
          [("Что отлича́ется плацка́рт от сидя́чего ваго́на?", "Wodurch unterscheidet sich der Platzkartenwagen vom Sitzwagen?", "Wodurch? heißt чем (Instrumental). что heißt „was“."),
           ("Чем отлича́ется плацка́рт от сидя́чий ваго́н?", "Wodurch unterscheidet sich der Platzkartenwagen vom Sitzwagen?", "отлича́ться от + Genitiv: от сидя́чего ваго́на.")]),
   erkl=("В плацка́рте есть по́лки, и мо́жно лежа́ть. В сидя́чем ваго́не то́лько кре́сла.", "Im Platzkartenwagen gibt es Liegen, man kann sich hinlegen. Im Sitzwagen gibt es nur Sitze.")),
}
FAHRPREIS = {7: 4200, 8: 2600, 9: 1900}
BILET_KLASSE = {7: "КУПЕ", 8: "ПЛАЦКАРТ", 9: "СИДЯЧИЙ"}

# id, Geschlecht, Wagen, Platz, Platz-Beschreibung (de), Fall, Zahlart, Tee (Sorte, Zucker?, Zitrone?, Gebäck), Wecken, kalt?, Stadt, Zweck,
# kann tauschen?, Zuzahlung, neuer Platz (ru, de)
REISENDE = [
 dict(id="dima", g="m", wagen=7, platz=6, platz_de="Platz 6, oben", fall="k2sv", zahlart="karte", sorte="schwarz", zucker=True, zitrone=True, gebaeck="keks",
      wecken="stunde", kalt=True, stadt="berlin", zweck="dienst", tausch=False, zuzahlung=3200,
      neu=("пя́тый, ме́сто тре́тье", "Wagen 5, Platz 3")),
 dict(id="olga", g="f", wagen=7, platz=5, platz_de="Platz 5, unten", fall="k2sv", zahlart="bar", sorte="gruen", zucker=False, zitrone=False, gebaeck="waffel",
      wecken="zwei", kalt=False, stadt="muenchen", zweck="urlaub", tausch=True, zuzahlung=2900,
      neu=("пя́тый, ме́сто второ́е", "Wagen 5, Platz 2")),
 dict(id="pavel", g="m", wagen=8, platz=11, platz_de="Platz 11, unten", fall="p2k", zahlart="bar", sorte="schwarz", zucker=False, zitrone=True, gebaeck="schoko",
      wecken="halb", kalt=True, stadt="hamburg", zweck="dienst", tausch=True, zuzahlung=1800,
      neu=("седьмо́й, ме́сто девя́тое, ни́жнее", "Wagen 7, Platz 9, unten")),
 dict(id="irina", g="f", wagen=8, platz=54, platz_de="Platz 54, Seitenplatz oben", fall="p2k", zahlart="karte", sorte="gruen", zucker=True, zitrone=False, gebaeck="keks",
      wecken="sieben", kalt=False, stadt="koeln", zweck="urlaub", tausch=False, zuzahlung=2100,
      neu=("седьмо́й, ме́сто пятна́дцатое, ни́жнее", "Wagen 7, Platz 15, unten")),
 dict(id="maksim", g="m", wagen=9, platz=4, platz_de="Platz 4, am Fenster", fall="s2p", zahlart="bar", sorte="schwarz", zucker=True, zitrone=False, gebaeck="waffel",
      wecken="stunde", kalt=True, stadt="frankfurt", zweck="dienst", tausch=True, zuzahlung=1500,
      neu=("восьмо́й, ме́сто девя́тое, ни́жнее", "Wagen 8, Platz 9, unten")),
 dict(id="tamara", g="f", wagen=7, platz=7, platz_de="Platz 7, unten", fall="k2sv", zahlart="karte", sorte="gruen", zucker=True, zitrone=True, gebaeck="schoko",
      wecken="halb", kalt=False, stadt="leipzig", zweck="urlaub", tausch=True, zuzahlung=3400,
      neu=("пя́тый, ме́сто четвёртое", "Wagen 5, Platz 4")),
]

def reisender(r):
    sorte_ru, sorte_de, andere_ru, andere_klein, andere_de, sorte_fehl, sorte_nom = SORTE[r["sorte"]]
    andere_nom = SORTE["gruen" if r["sorte"] == "schwarz" else "schwarz"][6]
    g_ru, g_de, g_preis = GEBAECK[r["gebaeck"]]
    wk_ru, wk_de, wk_falsch = WECKEN[r["wecken"]]
    st_nom, st_gen, st_de, st_prep = STADT[r["stadt"]]
    zw_ru, zw_de = ZWECK[r["zweck"]]
    fall = KLASSEN_FALL[r["fall"]]
    sitz = r["wagen"] == 9
    oben = (r["platz"] % 2 == 0) and not sitz
    kalt = r["kalt"]
    tee_summe = TEE_PREIS + g_preis
    tee_zahlart = "bar" if r["zahlart"] == "bar" else "mit Karte"

    felder = {}
    # --- Tee
    felder["sorte"] = {"richtig": {"text": f"{sorte_ru}, пожа́луйста.", "de": f"{sorte_nom}, bitte."},
      "falsch": [{"text": f"{andere_ru}, пожа́луйста.", "de": f"{andere_nom}, bitte.", "hinweis": f"Laut Zettel möchtest du {sorte_de}: {sorte_ru.lower()}. {andere_klein} heißt {andere_de}."},
                 {"text": f"{sorte_fehl}, пожа́луйста.", "de": f"{sorte_nom}, bitte.", "hinweis": f"чай ist männlich – deshalb {sorte_ru.lower()} чай (nicht {sorte_fehl.lower()})."}]}
    if r["zucker"]:
        felder["zucker"] = {"richtig": {"text": "С са́харом, пожа́луйста.", "de": "Mit Zucker, bitte."},
          "falsch": [{"text": "Без са́хара, пожа́луйста.", "de": "Ohne Zucker, bitte.", "hinweis": "без са́хара heißt „ohne Zucker“. Laut Zettel: mit Zucker – с са́харом."},
                     {"text": "С са́хар, пожа́луйста.", "de": "Mit Zucker, bitte.", "hinweis": "с + Instrumental: са́хар → с са́харом."}]}
    else:
        felder["zucker"] = {"richtig": {"text": "Без са́хара, пожа́луйста.", "de": "Ohne Zucker, bitte."},
          "falsch": [{"text": "С са́харом, пожа́луйста.", "de": "Mit Zucker, bitte.", "hinweis": "с са́харом heißt „mit Zucker“. Laut Zettel: ohne Zucker – без са́хара."},
                     {"text": "Без са́харом, пожа́луйста.", "de": "Ohne Zucker, bitte.", "hinweis": "без verlangt den Genitiv: без са́хара."}]}
    if r["zitrone"]:
        felder["zitrone"] = {"richtig": {"text": "Да, с лимо́ном, пожа́луйста.", "de": "Ja, mit Zitrone, bitte."},
          "falsch": [{"text": "Нет, с лимо́ном, пожа́луйста.", "de": "Nein, mit Zitrone, bitte.", "hinweis": "Нет und „mit Zitrone“ passen nicht zusammen. Laut Zettel möchtest du Zitrone: Да."},
                     {"text": "Да, с лимо́н, пожа́луйста.", "de": "Ja, mit Zitrone, bitte.", "hinweis": "с + Instrumental: лимо́н → с лимо́ном."}]}
    else:
        felder["zitrone"] = {"richtig": {"text": "Нет, без лимо́на, пожа́луйста.", "de": "Nein, ohne Zitrone, bitte."},
          "falsch": [{"text": "Да, без лимо́на, пожа́луйста.", "de": "Ja, ohne Zitrone, bitte.", "hinweis": "Die Frage war „Mit Zitrone?“. Du möchtest keine – also beginnst du mit Нет."},
                     {"text": "Нет, без лимо́ном, пожа́луйста.", "de": "Nein, ohne Zitrone, bitte.", "hinweis": "без + Genitiv: без лимо́на."}]}
    felder["gebaeck"] = {"richtig": {"text": f"Да, пожа́луйста, {g_ru}.", "de": f"Ja, bitte, {g_de}."},
      "falsch": [{"text": f"Да, пожа́луйста, {GEBAECK[k][0]}.", "de": f"Ja, bitte, {GEBAECK[k][1]}.",
                  "hinweis": f"Laut Zettel möchtest du {g_de}: {g_ru}. {GEBAECK[k][0]} heißt {GEBAECK[k][1]}."}
                 for k in GEBAECK if k != r["gebaeck"]]
                + [{"text": "Нет, спаси́бо.", "de": "Nein, danke.", "hinweis": "Auf deinem Zettel steht etwas Kleines zum Tee – sag Да."}]}
    # --- Bettwäsche & Wecken
    felder["wecken"] = {"richtig": {"text": f"Разбуди́те меня́, пожа́луйста, {wk_ru}.", "de": f"Wecken Sie mich bitte {wk_de}."},
      "falsch": [{"text": f"Разбуди́те меня́, пожа́луйста, {t}.", "de": f"Wecken Sie mich bitte {d}.", "hinweis": h} for t, d, h in wk_falsch]}
    if kalt:
        felder["temperatur"] = {"richtig": {"text": "Мне хо́лодно. Мо́жно ещё одно́ одея́ло?", "de": "Mir ist kalt. Kann ich noch eine Decke haben?"},
          "falsch": [{"text": "Мне жа́рко. Мо́жно ещё одно́ одея́ло?", "de": "Mir ist heiß. Kann ich noch eine Decke haben?", "hinweis": "жа́рко heißt „heiß“. Dir ist kalt: хо́лодно."},
                     {"text": "Мне хо́лодно. Мо́жно ещё одно́ одея́ла?", "de": "Mir ist kalt. Kann ich noch eine Decke haben?", "hinweis": "Nach одно́ steht die Grundform: одно́ одея́ло (sächlich)."}]}
        temp_antwort = ("Коне́чно! Вот, возьми́те одея́ло.", "Natürlich! Hier, nehmen Sie eine Decke.")
        temp_zettel = "Dir ist kalt – du möchtest eine zweite Decke"
    else:
        felder["temperatur"] = {"richtig": {"text": "Мне о́чень жа́рко. Мо́жно включи́ть кондиционе́р?", "de": "Mir ist sehr heiß. Kann man die Klimaanlage einschalten?"},
          "falsch": [{"text": "Мне о́чень хо́лодно. Мо́жно включи́ть кондиционе́р?", "de": "Mir ist sehr kalt. Kann man die Klimaanlage einschalten?", "hinweis": "хо́лодно heißt „kalt“. Dir ist heiß: жа́рко."},
                     {"text": "Мне о́чень жа́рко. Мо́жно включи́ть кондиционе́ра?", "de": "Mir ist sehr heiß. Kann man die Klimaanlage einschalten?", "hinweis": "включи́ть + Akkusativ: кондиционе́р (unbelebt: Akkusativ = Nominativ)."}]}
        temp_antwort = ("Да, сейча́с включу́ кондиционе́р.", "Ja, ich schalte die Klimaanlage gleich ein.")
        temp_zettel = "Dir ist heiß – du fragst nach der Klimaanlage"
    # --- Mitreisende
    felder["herkunft"] = {"richtig": {"text": f"Я из {st_gen}.", "de": f"Ich komme aus {st_de}."},
      "falsch": [{"text": f"Я в {st_prep}.", "de": f"Ich bin in {st_de}.",
                  "hinweis": f"в … heißt „in … (wo?)“. Die Herkunft nennt man mit из + Genitiv: из {st_gen}."},
                 {"text": f"Я из {st_nom}.", "de": f"Ich komme aus {st_de}.", "hinweis": f"из + Genitiv: {st_nom} → из {st_gen}."}]}
    felder["zweck"] = {"richtig": {"text": f"Я е́ду в {zw_ru}.", "de": f"Ich fahre {zw_de}."},
      "falsch": [{"text": f"Я е́ду в {ZWECK['urlaub' if r['zweck'] == 'dienst' else 'dienst'][0]}.", "de": f"Ich fahre {ZWECK['urlaub' if r['zweck'] == 'dienst' else 'dienst'][1]}.",
                  "hinweis": f"Laut Zettel fährst du {zw_de}: в {zw_ru}. Das andere Wort ist {'der Urlaub' if r['zweck'] == 'dienst' else 'die Dienstreise'}."},
                 {"text": f"Я е́ду на {zw_ru}.", "de": f"Ich fahre {zw_de}.", "hinweis": f"Man sagt в {zw_ru} (в + Akkusativ), nicht на."}]}
    if sitz:
        tausch_bitte = ("Я люблю́ сиде́ть у окна́. Мо́жно поменя́ться места́ми?", "Ich sitze gern am Fenster. Können wir die Plätze tauschen?")
        felder["tausch"] = {"richtig": {"text": "Да, коне́чно. Дава́йте поменя́емся.", "de": "Ja, natürlich. Tauschen wir."},
          "falsch": [{"text": "К сожале́нию, нет.", "de": "Leider nein.", "hinweis": "Du sitzt selbst am Fenster, aber du bist hilfsbereit – laut Zettel tauschst du gern."},
                     {"text": "К сожале́нию, у меня́ ме́сто у прохо́да.", "de": "Leider habe ich einen Platz am Gang.", "hinweis": f"Auf deiner Fahrkarte steht Platz {r['platz']} – am Fenster (у окна́), nicht am Gang."}]}
        tausch_zettel = "Eine Mitreisende möchte am Fenster sitzen – du tauschst gern (du sitzt am Fenster)"
    else:
        tausch_bitte = ("Мне тру́дно ла́зить наве́рх. Мо́жно поменя́ться места́ми? У меня́ ве́рхнее.", "Mir fällt das Klettern nach oben schwer. Können wir die Plätze tauschen? Ich habe oben.")
        if oben:
            felder["tausch"] = {"richtig": {"text": "К сожале́нию, у меня́ то́же ве́рхнее ме́сто.", "de": "Leider habe ich auch einen Platz oben."},
              "falsch": [{"text": "Да, коне́чно. Я могу́ спать наверху́.", "de": "Ja, natürlich. Ich kann oben schlafen.", "hinweis": "Du selbst liegst oben (laut Fahrkarte). Tauschen würde ihr nicht helfen."},
                         {"text": "К сожале́нию, у меня́ ни́жнее ме́сто.", "de": "Leider habe ich einen Platz unten.", "hinweis": "Auf deiner Fahrkarte steht ве́рхнее (oben). ни́жнее heißt unten."}]}
            tausch_zettel = "Eine Mitreisende möchte tauschen, aber du liegst selbst oben – lehne höflich ab"
        else:
            felder["tausch"] = {"richtig": {"text": "Да, коне́чно. Я могу́ спать наверху́.", "de": "Ja, natürlich. Ich kann oben schlafen."},
              "falsch": [{"text": "К сожале́нию, нет.", "de": "Leider nein.", "hinweis": "Du liegst unten und bist hilfsbereit – laut Zettel tauschst du gern."},
                         {"text": "Да, коне́чно. Я могу́ спать наве́рх.", "de": "Ja, natürlich. Ich kann oben schlafen.", "hinweis": "наверху́ = oben (wo?); наве́рх = nach oben (wohin?). Hier: wo schläfst du? – наверху́."}]}
            tausch_zettel = "Eine Mitreisende fragt, ob ihr tauschen könnt – du liegst unten und tauschst gern"
    if r["tausch"]:
        tausch_ende = ("Спаси́бо вам большо́е! Вы о́чень добры́.", "Vielen Dank! Das ist sehr freundlich von Ihnen.")
    else:
        tausch_ende = ("Ничего́ стра́шного. Спаси́бо!", "Macht nichts. Danke!")
    # --- Zugklassen
    felder["bitte"] = {"richtig": {"text": fall["bitte"][0], "de": fall["bitte"][1]},
      "falsch": [{"text": t, "de": d, "hinweis": h} for t, d, h in fall["bitte"][2]]}
    felder["unterschied"] = {"richtig": {"text": fall["unterschied"][0], "de": fall["unterschied"][1]},
      "falsch": [{"text": t, "de": d, "hinweis": h} for t, d, h in fall["unterschied"][2]]}

    return {
      "id": r["id"], "geschlecht": r["g"], "preis": tee_summe, "zahlart": r["zahlart"],
      "posten": [{"ru": "чай", "preis": TEE_PREIS}, {"ru": g_ru, "preis": g_preis}],
      "preise": {"klasse": {"preis": r["zuzahlung"], "posten": [{"ru": fall["posten"], "preis": r["zuzahlung"]}]}},
      "bilet": {"poezd": "024Г", "abfahrt": "20:20", "datum": "12.08.", "ziel": "Каза́нь", "wagen": f"{r['wagen']:02d}",
                "mesto": f"{r['platz']:03d}", "klasse": BILET_KLASSE[r["wagen"]], "preis": FAHRPREIS[r["wagen"]]},
      "p": {"temp_antwort": temp_antwort[0], "temp_antwort_de": temp_antwort[1],
            "tausch": tausch_bitte[0], "tausch_de": tausch_bitte[1],
            "tausch_ende": tausch_ende[0], "tausch_ende_de": tausch_ende[1],
            "erklaerung": fall["erkl"][0], "erklaerung_de": fall["erkl"][1],
            "neu": r["neu"][0], "neu_de": r["neu"][1]},
      "zettel": {
        "tee": [f"Du bestellst bei der Schaffnerin {sorte_de}",
                "mit Zucker" if r["zucker"] else "ohne Zucker",
                "mit Zitrone" if r["zitrone"] else "ohne Zitrone",
                f"dazu: {g_de}",
                f"Bezahlen: {tee_zahlart}"],
        "provodnitsa": ["Du bekommst die Bettwäsche",
                        f"Du möchtest geweckt werden: {wk_de}",
                        "Du fragst, wann ihr in Kasan ankommt",
                        temp_zettel],
        "sosedi": [f"Du kommst aus {st_de}",
                   f"Du fährst {zw_de}",
                   f"Dein Platz: {r['platz_de']}",
                   tausch_zettel],
        "klasse": [f"Du fährst {fall['von_de']}",
                   f"Du möchtest {fall['nach_de']} wechseln",
                   f"Zuzahlung: {r['zuzahlung']} ₽, {tee_zahlart}"],
      },
      "felder": felder,
    }

R = [reisender(r) for r in REISENDE]

szenen = {
 "tee": {
  "titel": "Tee bestellen", "zettel_titel": "Dein Auftrag", "geschafft": "Der Tee steht im Glashalter – прия́тного аппети́та!",
  "start": "gruss",
  "knoten": {
   "gruss": {"sprecher": "provodnitsa", "text": "До́брый ве́чер! Чай бу́дете?", "de": "Guten Abend! Möchten Sie Tee?",
     "optionen": [
       {"text": "Да, пожа́луйста.", "de": "Ja, bitte.", "weiter": "sorte"},
       {"text": "Нет, спаси́бо.", "de": "Nein, danke.", "hinweis": "Auf deinem Zettel steht, dass du Tee bestellen möchtest – sag Да."},
       {"text": "До свида́ния!", "de": "Auf Wiedersehen!", "hinweis": "Das sagt man zum Abschied. Die Schaffnerin hat dich gerade gefragt, ob du Tee möchtest."}]},
   "sorte": {"sprecher": "provodnitsa", "text": "Како́й чай: чёрный и́ли зелёный?", "de": "Welchen Tee: schwarz oder grün?", "feld": "sorte", "weiter": "zucker"},
   "zucker": {"sprecher": "provodnitsa", "text": "С са́харом и́ли без са́хара?", "de": "Mit Zucker oder ohne Zucker?", "feld": "zucker", "weiter": "zitrone"},
   "zitrone": {"sprecher": "provodnitsa", "text": "С лимо́ном?", "de": "Mit Zitrone?", "feld": "zitrone", "weiter": "gebaeck"},
   "gebaeck": {"sprecher": "provodnitsa", "text": "Что́-нибудь к ча́ю? Пече́нье, ва́фли, шокола́д?", "de": "Etwas zum Tee? Kekse, Waffeln, Schokolade?", "feld": "gebaeck", "weiter": "bringen"},
   "bringen": {"sprecher": "provodnitsa", "text": "Вот ваш чай. Осторо́жно, горя́чий!", "de": "Hier ist Ihr Tee. Vorsicht, heiß!", "pause": 500,
     "optionen": [
       {"text": "Спаси́бо! Ско́лько с меня́?", "de": "Danke! Was muss ich zahlen?", "weiter": "zahlart"},
       {"text": "Спаси́бо! Ско́лько с вас?", "de": "Danke! Wie viel müssen Sie zahlen?", "hinweis": "с меня́ = von mir. Du bist es, der zahlt – deshalb: Ско́лько с меня́?"},
       {"text": "Спаси́бо! Ско́лько у меня́?", "de": "Danke! Wie viel habe ich?", "hinweis": "Damit fragst du, wie viel du hast. Gemeint ist: wie viel du zahlen musst – Ско́лько с меня́?"}]},
   "zahlart": {"sprecher": "provodnitsa", "text": "Вы бу́дете плати́ть нали́чными и́ли ка́ртой?", "de": "Zahlen Sie bar oder mit Karte?",
     "optionen": [
       {"text": "Нали́чными.", "de": "Bar.", "zahlart": "bar", "weiter": "summe"},
       {"text": "Ка́ртой, пожа́луйста.", "de": "Mit Karte, bitte.", "zahlart": "karte", "weiter": "summe"}]},
   "summe": {"sprecher": "provodnitsa", "text": "С вас {summe}.", "de": "Das macht {summe_de}.", "aktion": "bezahlen", "weiter": "titan"},
   "titan": {"sprecher": "provodnitsa", "text": "Кипято́к из тита́на — беспла́тно.", "de": "Kochendes Wasser aus dem Titan ist kostenlos.",
     "optionen": [
       {"text": "Спаси́бо! До свида́ния!", "de": "Danke! Auf Wiedersehen!", "ende": True},
       {"text": "Пожа́луйста!", "de": "Bitte!", "hinweis": "Du bekommst etwas – also bedankst du dich: Спаси́бо!"},
       {"text": "До́брое у́тро!", "de": "Guten Morgen!", "hinweis": "Es ist Abend, und du verabschiedest dich: До свида́ния!"}]},
  }},
 "provodnitsa": {
  "titel": "Bettwäsche & Wecken", "zettel_titel": "Deine Nacht", "geschafft": "Du bist versorgt – споко́йной но́чи!",
  "start": "belyo",
  "knoten": {
   "belyo": {"sprecher": "provodnitsa", "text": "Здра́вствуйте! Вот ва́ше посте́льное бельё.", "de": "Guten Tag! Hier ist Ihre Bettwäsche.",
     "optionen": [
       {"text": "Спаси́бо!", "de": "Danke!", "weiter": "wecken"},
       {"text": "Пожа́луйста!", "de": "Bitte!", "hinweis": "Du bekommst etwas – also bedankst du dich: Спаси́бо!"},
       {"text": "Не на́до, спаси́бо.", "de": "Nicht nötig, danke.", "hinweis": "Ohne Bettwäsche hast du nachts kein Bettzeug. Nimm sie: Спаси́бо!"}]},
   "wecken": {"sprecher": "provodnitsa", "text": "Когда́ вас разбуди́ть?", "de": "Wann soll ich Sie wecken?", "feld": "wecken", "weiter": "gut"},
   "gut": {"sprecher": "provodnitsa", "text": "Хорошо́, я вас разбужу́.", "de": "Gut, ich wecke Sie.", "pause": 300, "weiter": "frage"},
   "frage": {"sprecher": "erzaehler", "text": "Вы хоти́те узна́ть, когда́ по́езд прибыва́ет в Каза́нь.", "de": "Sie möchten wissen, wann der Zug in Kasan ankommt.",
     "optionen": [
       {"text": "Скажи́те, пожа́луйста, когда́ мы приезжа́ем в Каза́нь?", "de": "Sagen Sie bitte, wann wir in Kasan ankommen?", "weiter": "ankunft"},
       {"text": "Скажи́те, пожа́луйста, где мы приезжа́ем в Каза́нь?", "de": "Sagen Sie bitte, wo wir in Kasan ankommen?", "hinweis": "где heißt „wo“. „Wann“ heißt когда́."},
       {"text": "Скажи́те, пожа́луйста, когда́ мы приезжа́ем в Каза́ни?", "de": "Sagen Sie bitte, wann wir in Kasan ankommen?", "hinweis": "Nach приезжа́ть steht в + Akkusativ (Richtung): в Каза́нь. в Каза́ни hieße „in Kasan“ (wo?)."}]},
   "ankunft": {"sprecher": "provodnitsa", "text": "Мы приезжа́ем в во́семь три́дцать пять.", "de": "Wir kommen um 8:35 Uhr an.", "weiter": "wohl"},
   "wohl": {"sprecher": "provodnitsa", "text": "Вам удо́бно? Всё в поря́дке?", "de": "Ist es bequem? Ist alles in Ordnung?", "feld": "temperatur", "weiter": "antwort"},
   "antwort": {"sprecher": "provodnitsa", "text": "{temp_antwort}", "de": "{temp_antwort_de}",
     "optionen": [
       {"text": "Спаси́бо! Споко́йной но́чи!", "de": "Danke! Gute Nacht!", "ende": True},
       {"text": "Спаси́бо! До́брое у́тро!", "de": "Danke! Guten Morgen!", "hinweis": "Es ist Abend. Vor der Nacht wünscht man: Споко́йной но́чи!"},
       {"text": "Пожа́луйста!", "de": "Bitte!", "hinweis": "Du hast etwas bekommen oder erfahren – du bedankst dich: Спаси́бо!"}]},
  }},
 "sosedi": {
  "titel": "Mitreisende", "zettel_titel": "Im Abteil", "geschafft": "Ihr habt euch gut verstanden – хоро́шая попу́тчица, хоро́ший сосе́д!",
  "start": "gruss",
  "knoten": {
   "gruss": {"sprecher": "sosed", "text": "Здра́вствуйте! Заходи́те, сади́тесь.", "de": "Guten Tag! Kommen Sie herein, setzen Sie sich.",
     "optionen": [
       {"text": "Здра́вствуйте!", "de": "Guten Tag!", "weiter": "kuda"},
       {"text": "Приве́т!", "de": "Hallo!", "hinweis": "Приве́т sagt man zu Freunden. Fremde grüßt man mit Здра́вствуйте (Sie-Form)."},
       {"text": "До свида́ния!", "de": "Auf Wiedersehen!", "hinweis": "Das sagt man zum Abschied. Du kommst gerade herein: Здра́вствуйте!"}]},
   "kuda": {"sprecher": "sosed", "text": "Куда́ вы е́дете?", "de": "Wohin fahren Sie?",
     "optionen": [
       {"text": "Я е́ду в Каза́нь.", "de": "Ich fahre nach Kasan.", "weiter": "auch"},
       {"text": "Я е́ду из Каза́ни.", "de": "Ich fahre aus Kasan ab.", "hinweis": "из Каза́ни heißt „aus Kasan“. Du fährst dorthin: в Каза́нь."},
       {"text": "Я е́ду в Каза́ни.", "de": "Ich fahre nach Kasan.", "hinweis": "в Каза́ни heißt „in Kasan“ (wo?). Auf die Frage куда́? (wohin?) folgt в + Akkusativ: в Каза́нь."}]},
   "auch": {"sprecher": "sosedka", "text": "Мы то́же е́дем в Каза́нь, к до́чери. А отку́да вы?", "de": "Wir fahren auch nach Kasan, zu unserer Tochter. Und woher kommen Sie?",
     "feld": "herkunft", "weiter": "zweck"},
   "zweck": {"sprecher": "sosed", "text": "Вы е́дете в командиро́вку и́ли в о́тпуск?", "de": "Fahren Sie auf Dienstreise oder in den Urlaub?", "feld": "zweck", "weiter": "tausch"},
   "tausch": {"sprecher": "sosedka", "text": "{tausch}", "de": "{tausch_de}", "feld": "tausch", "weiter": "tausch_ende"},
   "tausch_ende": {"sprecher": "sosedka", "text": "{tausch_ende}", "de": "{tausch_ende_de}", "weiter": "fenster"},
   "fenster": {"sprecher": "sosed", "text": "Ну, как вам в по́езде? Всё хорошо́?", "de": "Na, wie gefällt es Ihnen im Zug? Alles gut?",
     "optionen": [
       {"text": "Здесь ду́шно. Мо́жно откры́ть окно́?", "de": "Hier ist es stickig. Darf ich das Fenster öffnen?", "weiter": "fenster_ok"},
       {"text": "Здесь ду́шно. Мо́жно закры́ть окно́?", "de": "Hier ist es stickig. Darf ich das Fenster schließen?", "hinweis": "закры́ть heißt „schließen“. Du möchtest frische Luft: откры́ть (öffnen)."},
       {"text": "Здесь хо́лодно. Мо́жно откры́ть окно́?", "de": "Hier ist es kalt. Darf ich das Fenster öffnen?", "hinweis": "хо́лодно heißt „kalt“ – bei Kälte öffnet man kein Fenster. Gemeint ist ду́шно (stickig)."}]},
   "fenster_ok": {"sprecher": "sosed", "text": "Да, коне́чно. Мне то́же ду́шно.", "de": "Ja, natürlich. Mir ist es hier auch zu stickig.", "weiter": "tee"},
   "tee": {"sprecher": "sosedka", "text": "Хоти́те вы́пить с на́ми ча́ю?", "de": "Möchten Sie mit uns Tee trinken?",
     "optionen": [
       {"text": "Да, с удово́льствием! Спаси́бо.", "de": "Ja, sehr gern! Danke.", "ende": True},
       {"text": "Да, с удово́льствие! Спаси́бо.", "de": "Ja, sehr gern! Danke.", "hinweis": "с + Instrumental: удово́льствие → с удово́льствием."},
       {"text": "До свида́ния!", "de": "Auf Wiedersehen!", "hinweis": "Du wirst zum Tee eingeladen – nimm die Einladung an: Да, с удово́льствием!"}]},
  }},
 "klasse": {
  "titel": "Zugklassen", "zettel_titel": "Dein Wunsch", "geschafft": "Du hast den Wagen gewechselt – споко́йной но́чи!",
  "start": "slushayu",
  "knoten": {
   "slushayu": {"sprecher": "provodnitsa", "text": "Здра́вствуйте! Слу́шаю вас.", "de": "Guten Tag! Was kann ich für Sie tun?", "feld": "bitte", "weiter": "frei"},
   "frei": {"sprecher": "provodnitsa", "text": "Свобо́дные места́ есть. Но э́то доро́же.", "de": "Es gibt freie Plätze. Aber das ist teurer.", "weiter": "frage"},
   "frage": {"sprecher": "erzaehler", "text": "Вы хоти́те узна́ть, чем отлича́ются ваго́ны.", "de": "Sie möchten wissen, wodurch sich die Wagen unterscheiden.", "feld": "unterschied", "weiter": "erklaerung"},
   "erklaerung": {"sprecher": "provodnitsa", "text": "{erklaerung}", "de": "{erklaerung_de}", "weiter": "preis"},
   "preis": {"sprecher": "erzaehler", "text": "Вы хоти́те узна́ть це́ну.", "de": "Sie möchten den Preis wissen.",
     "optionen": [
       {"text": "Ско́лько сто́ит допла́та?", "de": "Wie viel kostet die Zuzahlung?", "weiter": "zahlart"},
       {"text": "Ско́лько сто́ит допла́ту?", "de": "Wie viel kostet die Zuzahlung?", "hinweis": "допла́та ist das Subjekt (was kostet?) und steht im Nominativ: допла́та."},
       {"text": "Ско́лько стоя́т допла́та?", "de": "Wie viel kostet die Zuzahlung?", "hinweis": "допла́та ist Singular – deshalb сто́ит (nicht стоя́т)."}]},
   "zahlart": {"sprecher": "provodnitsa", "text": "Как бу́дете плати́ть: нали́чными и́ли ка́ртой?", "de": "Wie zahlen Sie: bar oder mit Karte?",
     "optionen": [
       {"text": "Нали́чными.", "de": "Bar.", "zahlart": "bar", "weiter": "summe"},
       {"text": "Ка́ртой, пожа́луйста.", "de": "Mit Karte, bitte.", "zahlart": "karte", "weiter": "summe"}]},
   "summe": {"sprecher": "provodnitsa", "text": "Допла́та — {summe}.", "de": "Die Zuzahlung beträgt {summe_de}.", "aktion": "bezahlen", "weiter": "neu"},
   "neu": {"sprecher": "provodnitsa", "text": "Ваш но́вый ваго́н — {neu}.", "de": "Ihr neuer Platz: {neu_de}.",
     "optionen": [
       {"text": "Большо́е спаси́бо!", "de": "Vielen Dank!", "ende": True},
       {"text": "Пожа́луйста!", "de": "Bitte!", "hinweis": "Du bekommst einen besseren Platz – also bedankst du dich: Большо́е спаси́бо!"},
       {"text": "До́брое у́тро!", "de": "Guten Morgen!", "hinweis": "Das ist eine Begrüßung am Morgen. Hier bedankst du dich: Большо́е спаси́бо!"}]},
  }},
}

reise = {
  "neu_knopf": "Neue Reise →",
  "figuren": {
    "provodnitsa": {"name": "Проводни́ца", "stimme": "weiblich", "blase": {"x": 0.705, "y": 0.45}},
    "sosed": {"name": "Сосе́д", "stimme": "maennlich", "blase": {"x": 0.066, "y": 0.65}},
    "sosedka": {"name": "Сосе́дка", "stimme": "weiblich", "blase": {"x": 0.13, "y": 0.65}},
    "erzaehler": {"name": "", "stimme": "erzaehler", "blase": {"x": 0.47, "y": 0.2}},
  },
  "reisende": R,
  "szenen": szenen,
}

# ------------------------------------------------------------------ Durchsagen im Zug (Fahrplan-Aushang im Wagen)
# Strecke Москва́ → Каза́нь: Halte s1 … s6. zeit = Ankunft, gate = Aufenthalt in Minuten.
HALTE = [
 ("s1", "1", "ВЛАДИМИР", "22:40", 20, "ПО РАСПИСАНИЮ"),
 ("s2", "2", "МУРОМ", "01:05", 5, "ПО РАСПИСАНИЮ"),
 ("s3", "3", "АРЗАМАС", "02:50", 3, "ПО РАСПИСАНИЮ"),
 ("s4", "4", "СЕРГАЧ", "04:05", 2, "ПО РАСПИСАНИЮ"),
 ("s5", "5", "КАНАШ", "06:55", 10, "ПО РАСПИСАНИЮ"),
 ("s6", "6", "КАЗАНЬ", "08:35", "—", "ПО РАСПИСАНИЮ"),
]

DURCHSAGEN = [
 dict(id="vladimir", flug="s1", status={"text": "ПО РАСПИСАНИЮ"},
  ru="Уважа́емые пассажи́ры! Сле́дующая ста́нция — Влади́мир. Стоя́нка — два́дцать мину́т.",
  de="Sehr geehrte Fahrgäste! Die nächste Station ist Wladimir. Der Aufenthalt beträgt zwanzig Minuten.",
  fragen=[
   frage("Кака́я сле́дующая ста́нция?", "Welche Station kommt als Nächstes?",
         "Влади́мир.", "Wladimir.",
         ("Му́ром.", "Му́ром ist erst der Halt danach. Angesagt war Влади́мир."),
         ("Каза́нь.", "Каза́нь ist die Endstation, nicht der nächste Halt.")),
   frage("Ско́лько мину́т стоя́нка?", "Wie viele Minuten dauert der Aufenthalt?",
         "Два́дцать мину́т.", "Zwanzig Minuten.",
         ("Двена́дцать мину́т.", "двена́дцать = zwölf. Angesagt war два́дцать – zwanzig."),
         ("Два́дцать мину́ты.", "Nach два́дцать steht der Genitiv Plural: два́дцать мину́т.")),
  ]),
 dict(id="murom_opozdanie", flug="s2", status={"text": "ОПАЗДЫВАЕТ НА 10 МИН", "zeit": "01:15"},
  ru="Внима́ние! По́езд опа́здывает на де́сять мину́т. Прибы́тие в Му́ром — в оди́н час пятна́дцать мину́т.",
  de="Achtung! Der Zug hat zehn Minuten Verspätung. Ankunft in Murom um 1:15 Uhr.",
  fragen=[
   frage("На ско́лько мину́т опа́здывает по́езд?", "Um wie viele Minuten hat der Zug Verspätung?",
         "На де́сять мину́т.", "Um zehn Minuten.",
         ("На пятна́дцать мину́т.", "пятна́дцать = fünfzehn. Das sind die Minuten der neuen Ankunftszeit (1:15). Die Verspätung beträgt де́сять."),
         ("На де́сять мину́ты.", "Nach де́сять steht der Genitiv Plural: де́сять мину́т.")),
   frage("Во ско́лько по́езд прибыва́ет в Му́ром?", "Um wie viel Uhr kommt der Zug in Murom an?",
         "В оди́н час пятна́дцать мину́т.", "Um 1:15 Uhr.",
         ("В оди́н час пять мину́т.", "1:05 war die Zeit laut Fahrplan. Wegen der Verspätung kommt der Zug erst um 1:15."),
         ("В оди́н час пятна́дцать мину́ты.", "Nach пятна́дцать steht der Genitiv Plural: пятна́дцать мину́т.")),
  ]),
 dict(id="sanzona",
  ru="Уважа́емые пассажи́ры! Че́рез де́сять мину́т начина́ется санита́рная зо́на. Туале́ты бу́дут закры́ты.",
  de="Sehr geehrte Fahrgäste! In zehn Minuten beginnt die Sanitärzone. Die Toiletten werden geschlossen.",
  fragen=[
   frage("Что бу́дет закры́то?", "Was wird geschlossen?",
         "Туале́ты.", "Die Toiletten.",
         ("Рестора́н.", "Vom Speisewagen war keine Rede. Geschlossen werden die Toiletten: туале́ты."),
         ("Окна́.", "Die Fenster bleiben, wie sie sind. Angesagt waren die Toiletten: туале́ты.")),
   frage("Че́рез ско́лько мину́т начина́ется санита́рная зо́на?", "In wie vielen Minuten beginnt die Sanitärzone?",
         "Че́рез де́сять мину́т.", "In zehn Minuten.",
         ("Че́рез двена́дцать мину́т.", "двена́дцать = zwölf. Angesagt war де́сять – zehn."),
         ("Де́сять мину́т наза́д.", "наза́д heißt „vor …“ (in der Vergangenheit). Gemeint ist die Zukunft: че́рез де́сять мину́т = in zehn Minuten.")),
  ]),
 dict(id="restoran",
  ru="Уважа́емые пассажи́ры! Ваго́н-рестора́н нахо́дится в шесто́м ваго́не. Он откры́т до двена́дцати часо́в но́чи.",
  de="Sehr geehrte Fahrgäste! Der Speisewagen befindet sich in Wagen sechs. Er ist bis Mitternacht geöffnet.",
  fragen=[
   frage("В како́м ваго́не рестора́н?", "In welchem Wagen ist der Speisewagen?",
         "В шесто́м.", "Im sechsten.",
         ("В седьмо́м.", "седьмо́й = siebter. Der Speisewagen ist Wagen sechs: шесто́й."),
         ("В шесто́й.", "ваго́н ist männlich: в шесто́м ваго́не (Präpositiv).")),
   frage("До како́го вре́мени откры́т рестора́н?", "Bis wann ist der Speisewagen geöffnet?",
         "До двена́дцати часо́в но́чи.", "Bis Mitternacht.",
         ("До двух часо́в но́чи.", "двух = zwei Uhr. Angesagt war двена́дцати – zwölf Uhr nachts."),
         ("С двена́дцати часо́в но́чи.", "с heißt „ab / von“, до „bis“. Der Speisewagen ist bis Mitternacht geöffnet: до двена́дцати часо́в.")),
  ]),
 dict(id="arzamas", flug="s3", status={"text": "ПО РАСПИСАНИЮ"},
  ru="Внима́ние! Сле́дующая ста́нция — Арзама́с. Стоя́нка — три мину́ты.",
  de="Achtung! Die nächste Station ist Arsamas. Der Aufenthalt beträgt drei Minuten.",
  fragen=[
   frage("Кака́я сле́дующая ста́нция?", "Welche Station kommt als Nächstes?",
         "Арзама́с.", "Arsamas.",
         ("Серга́ч.", "Серга́ч ist erst der Halt danach. Angesagt war Арзама́с."),
         ("Му́ром.", "Му́ром liegt schon hinter uns. Angesagt war Арзама́с.")),
   frage("Ско́лько мину́т стоя́нка?", "Wie viele Minuten dauert der Aufenthalt?",
         "Три мину́ты.", "Drei Minuten.",
         ("Три мину́т.", "Nach 2, 3 und 4 steht der Genitiv Singular: три мину́ты."),
         ("Три́дцать мину́т.", "три́дцать = dreißig. Angesagt war три – drei.")),
  ]),
 dict(id="kanash", flug="s5",
  ru="Внима́ние! Стоя́нка в Кана́ше — де́сять мину́т. Мо́жно вы́йти на платфо́рму, но не отходи́те от ваго́на.",
  de="Achtung! Der Aufenthalt in Kanasch dauert zehn Minuten. Sie können auf den Bahnsteig gehen, entfernen Sie sich aber nicht vom Wagen.",
  fragen=[
   frage("Где стоя́нка де́сять мину́т?", "Wo hält der Zug zehn Minuten?",
         "В Кана́ше.", "In Kanasch.",
         ("В Кана́ш.", "Wo? Präpositiv: в Кана́ше. в Кана́ш würde „nach Kanasch“ heißen."),
         ("В Серга́че.", "Серга́ч ist eine andere Station. Angesagt war Кана́ш: в Кана́ше.")),
   frage("Что мо́жно сде́лать?", "Was darf man tun?",
         "Вы́йти на платфо́рму.", "Auf den Bahnsteig gehen.",
         ("Отойти́ от ваго́на.", "Das ist verboten: не отходи́те от ваго́на = entfernen Sie sich nicht vom Wagen."),
         ("Уе́хать на по́езде.", "Davon war keine Rede – der Zug hält hier nur kurz. Angesagt war: вы́йти на платфо́рму – auf den Bahnsteig gehen.")),
  ]),
 dict(id="otpravlenie", flug="s1",
  ru="Уважа́емые пассажи́ры! Че́рез две мину́ты по́езд отпра́вится. Про́сим заня́ть свои́ места́.",
  de="Sehr geehrte Fahrgäste! In zwei Minuten fährt der Zug ab. Wir bitten Sie, Ihre Plätze einzunehmen.",
  fragen=[
   frage("Что бу́дет че́рез две мину́ты?", "Was passiert in zwei Minuten?",
         "По́езд отпра́вится.", "Der Zug fährt ab.",
         ("По́езд прибу́дет.", "прибу́дет heißt „kommt an“. Angesagt war отпра́вится – fährt ab."),
         ("По́езд остано́вится.", "остано́вится heißt „hält an“. Angesagt war отпра́вится – fährt ab.")),
   frage("Что про́сят сде́лать пассажи́ров?", "Was bittet man die Fahrgäste zu tun?",
         "Заня́ть свои́ места́.", "Ihre Plätze einnehmen.",
         ("Вы́йти из ваго́на.", "Im Gegenteil: Sie sollen im Wagen bleiben und ihre Plätze einnehmen."),
         ("Закры́ть дверь.", "Von der Tür war keine Rede. Angesagt war: заня́ть свои́ места́.")),
  ]),
 dict(id="veshchi", flug="s6",
  ru="Внима́ние! Не забыва́йте свои́ ве́щи. Прове́рьте, пожа́луйста, по́лки и сто́лики.",
  de="Achtung! Vergessen Sie Ihre Sachen nicht. Prüfen Sie bitte die Liegen und Tischchen.",
  fragen=[
   frage("Что нельзя́ забыва́ть?", "Was darf man nicht vergessen?",
         "Свои́ ве́щи.", "Die eigenen Sachen.",
         ("Свою́ вещь.", "свою́ вещь = die eigene Sache (Einzahl). Angesagt war die Mehrzahl: свои́ ве́щи."),
         ("Свои́х дете́й.", "свои́х дете́й = die eigenen Kinder. Angesagt waren die Sachen: свои́ ве́щи.")),
   frage("Что про́сят прове́рить?", "Was bittet man zu prüfen?",
         "По́лки и сто́лики.", "Die Liegen und Tischchen.",
         ("Биле́ты и паспорта́.", "Fahrkarten und Pässe prüft die Schaffnerin beim Einsteigen. Hier sind die Liegen und Tischchen gemeint."),
         ("Окна́ и две́ри.", "Von Fenstern und Türen war keine Rede. Angesagt: по́лки и сто́лики.")),
  ]),
 dict(id="kurenie",
  ru="Уважа́емые пассажи́ры! В ваго́нах и в та́мбурах кури́ть запрещено́.",
  de="Sehr geehrte Fahrgäste! In den Wagen und in den Vorräumen ist Rauchen verboten.",
  fragen=[
   frage("Где нельзя́ кури́ть?", "Wo darf man nicht rauchen?",
         "В ваго́нах и в та́мбурах.", "In den Wagen und in den Vorräumen.",
         ("В ваго́нах и в та́мбуры.", "Wo? в + Präpositiv Plural: в та́мбурах."),
         ("На платфо́рме и на вокза́ле.", "Davon war keine Rede. Angesagt waren die Wagen und die Vorräume: в ваго́нах и в та́мбурах.")),
   frage("Что запрещено́?", "Was ist verboten?",
         "Кури́ть.", "Rauchen.",
         ("Есть.", "есть = essen. Verboten ist кури́ть – rauchen."),
         ("Спать.", "спать = schlafen. Verboten ist кури́ть – rauchen.")),
  ]),
 dict(id="budit",
  ru="Уважа́емые пассажи́ры! Проводни́цы разбу́дят вас за час до Каза́ни. Посте́льное бельё ну́жно сдать проводни́це.",
  de="Sehr geehrte Fahrgäste! Die Schaffnerinnen wecken Sie eine Stunde vor Kasan. Die Bettwäsche muss bei der Schaffnerin abgegeben werden.",
  fragen=[
   frage("Кто разбу́дит пассажи́ров?", "Wer weckt die Fahrgäste?",
         "Проводни́цы.", "Die Schaffnerinnen.",
         ("Официа́нты.", "Die Kellner arbeiten im Speisewagen. Angesagt: проводни́цы."),
         ("Попу́тчики.", "Die Mitreisenden haben damit nichts zu tun. Angesagt: проводни́цы.")),
   frage("Когда́ разбу́дят пассажи́ров?", "Wann werden die Fahrgäste geweckt?",
         "За час до Каза́ни.", "Eine Stunde vor Kasan.",
         ("За два часа́ до Каза́ни.", "за два часа́ = zwei Stunden. Angesagt war за час – eine Stunde."),
         ("За час в Каза́ни.", "„Vor Kasan“ heißt до Каза́ни (до + Genitiv). в Каза́ни = in Kasan.")),
  ]),
 dict(id="chai_razdayut",
  ru="Уважа́емые пассажи́ры седьмо́го ваго́на! Проводни́ца разно́сит чай.",
  de="Sehr geehrte Fahrgäste des siebten Wagens! Die Schaffnerin bringt Tee.",
  fragen=[
   frage("Что разно́сит проводни́ца?", "Was bringt die Schaffnerin?",
         "Чай.", "Tee.",
         ("Бельё.", "Von Bettwäsche war keine Rede. Angesagt war чай – Tee."),
         ("Биле́ты.", "Fahrkarten kontrolliert sie beim Einsteigen. Angesagt war чай – Tee.")),
   frage("В како́м ваго́не разно́сят чай?", "In welchem Wagen wird Tee gebracht?",
         "В седьмо́м.", "Im siebten.",
         ("В шесто́м.", "шесто́й = sechster. Angesagt war седьмо́й – der siebte."),
         ("В седьмо́й.", "ваго́н ist männlich: в седьмо́м ваго́не (Präpositiv).")),
  ]),
]

inhalt = {
  "entdecken_hinweis": "Du sitzt im Zug nach Kasan! Tippe auf die Liege, den Teeglashalter, die Schaffnerin …",
  "umgebung": [dict(id=i, ru=ru, de=de, genus=g, satz=satz, **({"hinweis": h} if h else {}))
               for i, ru, de, g, satz, h in U],
  "poezdka": POEZDKA,
  "woerter": [dict(id=i, ru=ru, de=de, genus=g, hotspot="hs-" + i, satz=satz, **({"hinweis": h} if h else {}))
              for i, ru, de, g, satz, h in W],
  "auftrag": auftrag,
  "reise": reise,
  "menue": menue,
  "arten": arten,
  "dialog": dialog,
  "durchsagen": {
    "titel": "МАРШРУТ", "titel_de": "Strecke Moskau – Kasan",
    "stufe_titel": "Durchsagen im Zug",
    "spalten": ["Прибы́тие", "№", "Ста́нция", "Стоя́нка", "Примеча́ние"],
    "klassen": {"ОПАЗДЫВАЕТ НА 10 МИН": "spaet", "ПО РАСПИСАНИЮ": "los"},
    "stimme_ersatz": [],
    "fluege": [dict(id=i, nr=nr, ziel=ziel, zeit=zeit, gate=gate, status=status) for i, nr, ziel, zeit, gate, status in HALTE],
    "ansagen": [{k: v for k, v in d.items() if v is not None} for d in DURCHSAGEN],
  },
}
json.dump(modul, open(os.path.join(B, "modul.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
json.dump(inhalt, open(os.path.join(B, "inhalt.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(W), "Wörter,", len(U), "Drumherum,", len(auftrag["ziele"]), "Ziele,", len(PLATZ), "Platz-Aufgaben,",
      len(VERSTAUEN), "Verstau-Aufgaben,", len(R), "Reisende, 4 Szenen,", len(menue), "Speisen,", len(DURCHSAGEN), "Durchsagen")
