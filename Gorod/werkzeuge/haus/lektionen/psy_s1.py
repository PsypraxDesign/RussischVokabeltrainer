"""Spezialkurs S1: Ива́н Се́ченов – Reflexe des Gehirns (Galerie). Belege: psychologie/plan.md [1] und dort unter „Nachträge“:
Cornell eCommons (Beschlagnahme), en.wikipedia (Anklage), Übersichtsartikel zur zentralen Hemmung (Paris 1862)."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(portret="p_sechenov", kniga="kniga", vremya="lenta", lampa="lampa")

QUELLEN = [["Wikipedia ru: Сеченов", "https://ru.wikipedia.org/wiki/Сеченов,_Иван_Михайлович"],
           ["Wikipedia en: Ivan Sechenov", "https://en.wikipedia.org/wiki/Ivan_Sechenov"],
           ["Cornell eCommons: Zensurfall um das Buch", "https://ecommons.cornell.edu/server/api/core/bitstreams/297f39d1-f55a-440d-931f-d882e2ce2d2f/content"],
           ["encyclopedia.com: Sechenov (zentrale Hemmung)", "https://www.encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/sechenov-ivan-mikhaylovich"]]

LEKTIONEN = [
    dict(id="psy_s1", ru="Се́ченов: рефле́ксы и мозг", de="Setschenow: Reflexe und Gehirn", zeichen="🐸",
         thema="Der Anfang der russischen Physiologie der Psyche – und ein Buch vor der Zensur", quellen=QUELLEN,
         szenen=[
             dict(ru="Ива́н Миха́йлович Се́ченов был физио́логом.", de="Iwan Michailowitsch Setschenow war Physiologe.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="В 1862 году́ в Пари́же он де́лал о́пыты с лягу́шками.", de="1862 machte er in Paris Versuche mit Fröschen.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="Он обнару́жил, что мозг мо́жет тормози́ть рефле́ксы.", de="Er entdeckte, dass das Gehirn Reflexe hemmen kann.", wer=FIG["prof"]),
             dict(ru="Э́то называ́ют центра́льным торможе́нием.", de="Das nennt man zentrale Hemmung.", wer=FIG["prof"]),
             dict(ru="В 1863 году́ вы́шла его́ рабо́та «Рефле́ксы головно́го мо́зга».", de="1863 erschien seine Arbeit „Reflexe des Gehirns“.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Его́ иде́я: психи́ческие проце́ссы мо́жно изуча́ть физиологи́чески.", de="Seine Idee: Seelische Vorgänge lassen sich physiologisch erforschen.", wer=FIG["prof"], blick=BLICK["lampa"]),
             dict(ru="Всем э́то понра́вилось?", de="Hat das allen gefallen?", wer=FIG["stud"]),
             dict(ru="Нет. Кни́гу, кото́рая вы́шла в 1866 году́, цензу́ра арестова́ла.", de="Nein. Das Buch, das 1866 erschien, beschlagnahmte die Zensur.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Се́ченова хоте́ли суди́ть за материали́зм.", de="Man wollte Setschenow wegen Materialismus vor Gericht stellen.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Но суда́ не́ было, и кни́га всё-таки дошла́ до чита́телей.", de="Aber es kam zu keinem Prozess, und das Buch erreichte doch seine Leser.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Его́ иде́и пото́м бы́ли важны́ и для Па́влова.", de="Seine Ideen waren später auch für Pawlow wichtig.", wer=FIG["prof"], blick=BLICK["portret"]),
         ],
         fragen=[
             ("Что обнару́жил Се́ченов?", "Was entdeckte Setschenow?", ("Мозг мо́жет тормози́ть рефле́ксы.", "Das Gehirn kann Reflexe hemmen."),
              [("У лягу́шек нет мо́зга.", "Frösche haben kein Gehirn.", "Mit Fröschen machte er gerade die Versuche am Gehirn."), ("Рефле́ксы быва́ют то́лько у люде́й.", "Reflexe gibt es nur beim Menschen.", "Er untersuchte Frösche.")]),
             ("Что случи́лось с кни́гой?", "Was geschah mit dem Buch?", ("Цензу́ра арестова́ла её.", "Die Zensur beschlagnahmte es."),
              [("Её сра́зу все купи́ли.", "Alle kauften es sofort.", "Zuerst kam es gar nicht in die Läden."), ("Она́ вы́шла то́лько в Пари́же.", "Es erschien nur in Paris.", "Paris war der Ort der Froschversuche.")]),
             ("В чём его́ хоте́ли обвини́ть?", "Was warf man ihm vor?", ("В материали́зме.", "Materialismus."),
              [("В кра́же.", "Diebstahl.", "Es ging um die Ideen des Buches."), ("В рели́гии.", "Religion.", "Gerade Kirche und Sittlichkeit sah man bedroht.")]),
         ], ordnen=[2, 5, 8, 9, 11]),
]


def _l(text, de, richtig, erkl, *falsch):
    return dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])


UEBUNGEN = [
    dict(id="psy_s1", titel="Womit und was?", zeichen="🔬", art="luecke", runde=6,
         regel="<p><b>с</b> + Instrumental: о́пыты с лягу́шками. <b>называ́ть что чем</b>: der Name steht im Instrumental. <b>мо́жно</b> + Infinitiv = man kann.</p>",
         aufgaben=[
             _l("Он де́лал о́пыты с ….", "Er machte Versuche mit Fröschen.", "лягу́шками", "с + Instrumental Mehrzahl: лягу́шки → лягу́шками.",
                ("лягу́шки", "Frösche", "Nach с steht hier der Instrumental."), ("лягу́шек", "der Frösche", "Das ist der Genitiv.")),
             _l("Он был ….", "Er war Physiologe.", "физио́логом", "был + Instrumental für den Beruf.",
                ("физио́логу", "dem Physiologen", "Dativ passt nach был nicht."), ("физио́лога", "des Physiologen", "Das ist der Genitiv.")),
             _l("Э́то называ́ют центра́льным ….", "Das nennt man zentrale Hemmung.", "торможе́нием", "называ́ть что чем: Instrumental.",
                ("торможе́ние", "die Hemmung", "Der Name steht nach называ́ют im Instrumental."), ("торможе́ния", "der Hemmung", "Das ist der Genitiv.")),
             _l("Психи́ческие проце́ссы мо́жно ….", "Seelische Vorgänge kann man erforschen.", "изуча́ть", "мо́жно + Infinitiv.",
                ("изуча́ют", "man erforscht", "Nach мо́жно steht der Infinitiv."), ("изуче́ние", "die Erforschung", "Das ist ein Nomen.")),
             _l("Се́ченова хоте́ли суди́ть за ….", "Man wollte Setschenow wegen Materialismus vor Gericht stellen.", "материали́зм", "суди́ть за + Akkusativ: wegen was?",
                ("материали́зма", "des Materialismus", "за verlangt hier den Akkusativ."), ("материали́змом", "mit Materialismus", "за + Instrumental hieße „hinter“.")),
             _l("Но суда́ ….", "Aber es gab keinen Prozess.", "не́ было", "не́ было + Genitiv: суда́ не́ было = es gab keinen Prozess. Betont wird не́.",
                ("не́ был", "war nicht", "Wenn etwas nicht da war, steht sächlich не́ было und das Fehlende im Genitiv."), ("не́ были", "waren nicht", "не́ было bleibt sächlich; суда́ ist außerdem Genitiv Einzahl.")),
         ]),
]
