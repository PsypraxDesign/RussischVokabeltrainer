"""Spezialkurs S10: Дании́л Элько́нин – führende Tätigkeit und Spiel (Seminarraum). Belege: psychologie/plan.md [14] und Nachträge (psyjournals.ru). Mansi-Fibel und 1953 sind nicht zweitbelegt und bleiben weg."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(portret="plakat", doska="doska", igrushka="kukla")

QUELLEN = [["psyjournals.ru: Д. Б. Эльконин", "https://psyjournals.ru:443/journals/bppe/archive/2012_n4/bppe_2012_n4_Elkonin.pdf"],
           ["Wikipedia ru: Эльконин", "https://ru.wikipedia.org/wiki/Эльконин,_Даниил_Борисович"]]

LEKTIONEN = [
    dict(id="psy_s10", ru="Элько́нин: игра́ и во́зраст", de="Elkonin: Spiel und Lebensalter", zeichen="🧸",
         thema="In jedem Alter führt eine andere Tätigkeit die Entwicklung an", quellen=QUELLEN,
         szenen=[
             dict(ru="Дании́л Бори́сович Элько́нин роди́лся в 1904 году́.", de="Daniil Borissowitsch Elkonin wurde 1904 geboren.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Он изуча́л, как развива́ются де́ти.", de="Er erforschte, wie sich Kinder entwickeln.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="В ка́ждом во́зрасте есть веду́щая де́ятельность.", de="In jedem Alter gibt es eine führende Tätigkeit.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Веду́щая де́ятельность – э́то та, в кото́рой ребёнок развива́ется бо́льше всего́.", de="Führende Tätigkeit ist die, in der sich das Kind am meisten entwickelt.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="У дошко́льника э́то игра́.", de="Beim Vorschulkind ist das das Spiel.", wer=FIG["prof"], blick=BLICK["igrushka"]),
             dict(ru="Про́сто игра́? Э́то же не учёба.", de="Nur Spielen? Das ist doch kein Lernen.", wer=FIG["stud"]),
             dict(ru="В игре́ «в до́ктора» ребёнок берёт на себя́ роль.", de="Im „Doktorspiel“ übernimmt das Kind eine Rolle.", wer=FIG["prof"], blick=BLICK["igrushka"]),
             dict(ru="Он де́йствует по пра́вилам э́той ро́ли.", de="Es handelt nach den Regeln dieser Rolle.", wer=FIG["prof"]),
             dict(ru="Так он у́чится управля́ть собо́й.", de="So lernt es, sich selbst zu steuern.", wer=FIG["prof"]),
             dict(ru="Пото́м веду́щей де́ятельностью стано́вится учёба.", de="Danach wird das Lernen zur führenden Tätigkeit.", wer=FIG["prof"], blick=BLICK["doska"]),
         ],
         fragen=[
             ("Что тако́е веду́щая де́ятельность?", "Was ist die führende Tätigkeit?", ("Та, в кото́рой ребёнок бо́льше всего́ развива́ется.", "Die, in der sich das Kind am meisten entwickelt."),
              [("Са́мая гро́мкая игра́.", "Das lauteste Spiel.", "Es geht um die Entwicklung, nicht um Lautstärke."), ("Рабо́та учи́теля.", "Die Arbeit des Lehrers.", "Gemeint ist die Tätigkeit des Kindes.")]),
             ("Кака́я де́ятельность веду́щая у дошко́льника?", "Welche Tätigkeit führt beim Vorschulkind?", ("Игра́.", "Das Spiel."),
              [("Учёба.", "Das Lernen.", "Das Lernen kommt später."), ("Рабо́та.", "Die Arbeit.", "Vorschulkinder arbeiten noch nicht.")]),
             ("Чему́ у́чится ребёнок в ро́ли?", "Was lernt das Kind in der Rolle?", ("Управля́ть собо́й.", "Sich selbst zu steuern."),
              [("Счита́ть до миллио́на.", "Bis zur Million zählen.", "Davon ist nicht die Rede."), ("Чита́ть ле́кции.", "Vorlesungen halten.", "Davon ist nicht die Rede.")]),
         ], ordnen=[1, 3, 5, 7, 10]),
]


def _l(text, de, richtig, erkl, *falsch):
    return dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])


UEBUNGEN = [
    dict(id="psy_s10", titel="Womit lernt man?", zeichen="🎲", art="luecke", runde=6,
         regel="<p><b>станови́ться чем</b> (Instrumental), <b>управля́ть чем</b> (Instrumental), <b>учи́ться</b> + Infinitiv.</p>",
         aufgaben=[
             _l("Веду́щей де́ятельностью стано́вится ….", "Das Lernen wird zur führenden Tätigkeit.", "учёба", "Das Subjekt steht im Nominativ, die neue Rolle im Instrumental (веду́щей де́ятельностью).",
                ("учёбой", "durch Lernen", "Dann gäbe es zwei Instrumentale und kein Subjekt."), ("учёбу", "das Lernen (Akk.)", "стано́вится braucht ein Subjekt im Nominativ.")),
             _l("Он у́чится управля́ть ….", "Er lernt, sich selbst zu steuern.", "собо́й", "управля́ть + Instrumental.",
                ("себя́", "sich (Akk.)", "управля́ть verlangt den Instrumental."), ("себе́", "sich (Dativ)", "Das ist der Dativ.")),
             _l("Ребёнок берёт на себя́ ….", "Das Kind übernimmt eine Rolle.", "роль", "что? Akkusativ; роль ist weiblich auf -ь und bleibt gleich.",
                ("ро́ли", "der Rolle", "Wen/was? Akkusativ."), ("ро́лью", "mit der Rolle", "Das ist der Instrumental.")),
             _l("Он де́йствует по … э́той ро́ли.", "Er handelt nach den Regeln dieser Rolle.", "пра́вилам", "по + Dativ Mehrzahl: -ам.",
                ("пра́вила", "Regeln", "Nach по steht hier der Dativ."), ("пра́вил", "der Regeln", "Das ist der Genitiv.")),
             _l("У дошко́льника э́то ….", "Beim Vorschulkind ist es das Spiel.", "игра́", "Nominativ nach э́то.",
                ("игру́", "das Spiel (Akk.)", "Nach э́то steht der Nominativ."), ("игро́й", "durch Spiel", "э́то игра́ braucht den Nominativ.")),
             _l("В ка́ждом … есть веду́щая де́ятельность.", "In jedem Alter gibt es eine führende Tätigkeit.", "во́зрасте", "в + Präpositiv.",
                ("во́зраст", "Alter", "Wo/wann? Präpositiv."), ("во́зраста", "des Alters", "Das ist der Genitiv.")),
         ]),
]
