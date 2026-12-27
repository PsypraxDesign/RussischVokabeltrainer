"""Spezialkurs S4: Лев Выго́тский – die Zone der nächsten Entwicklung (Seminarraum).
Belege: psychologie/entwurf_s4_wygotski.md und psychologie/plan.md [4], [56], [57]."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(portret="plakat", doska="doska", kniga="kniga", igrushka="kukla")

QUELLEN = [["Выготский: «Мышление и речь», Kap. 6 (Primärtext)", "https://www.marxists.org/russkij/vygotsky/1934/thinking-speech.pdf"],
           ["Знание.Вики: Выготский", "https://znanierussia.ru/articles/Выготский,_Лев_Семёнович"],
           ["Wikipedia ru: Выготский", "https://ru.wikipedia.org/wiki/Выготский,_Лев_Семёнович"]]

LEKTIONEN = [
    dict(id="psy_s4", ru="Выго́тский: что ребёнок смо́жет за́втра", de="Wygotski: Was das Kind morgen kann", zeichen="🪜",
         thema="Die Zone der nächsten Entwicklung", quellen=QUELLEN,
         szenen=[
             dict(ru="Лев Семёнович Выго́тский роди́лся в 1896 году́ в О́рше.", de="Lew Semjonowitsch Wygotski wurde 1896 in Orscha geboren.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Он люби́л литерату́ру и теа́тр.", de="Er liebte Literatur und Theater.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="В 1924 году́ он вы́ступил на съе́зде в Петрогра́де.", de="1924 hielt er einen Vortrag auf einem Kongress in Petrograd.", wer=FIG["prof"]),
             dict(ru="Пото́м он перее́хал в Москву́ и стал рабо́тать в институ́те.", de="Dann zog er nach Moskau und begann an einem Institut zu arbeiten.", wer=FIG["prof"]),
             dict(ru="Приме́р: у двух дете́й по те́сту у́мственный во́зраст – во́семь лет.", de="Ein Beispiel: Zwei Kinder haben nach dem Test ein geistiges Alter von acht Jahren.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="С по́мощью оди́н реша́ет зада́чи для двенадцатиле́тних, друго́й – то́лько для девятиле́тних.", de="Mit Hilfe löst das eine Aufgaben für Zwölfjährige, das andere nur für Neunjährige.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Зна́чит, э́ти де́ти не одина́ковые?", de="Die beiden Kinder sind also nicht gleich?", wer=FIG["stud"]),
             dict(ru="Да. Э́ту ра́зницу он назва́л зо́ной ближа́йшего разви́тия.", de="Genau. Diesen Unterschied nannte er die Zone der nächsten Entwicklung.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="«То, что ребёнок уме́ет де́лать сего́дня в сотру́дничестве, он суме́ет сде́лать за́втра самостоя́тельно».", de="„Was das Kind heute in Zusammenarbeit kann, wird es morgen selbstständig können.“", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Поэ́тому обуче́ние должно́ идти́ впереди́ разви́тия.", de="Deshalb soll der Unterricht der Entwicklung vorausgehen.", wer=FIG["prof"], blick=BLICK["igrushka"]),
             dict(ru="Выго́тский до́лго боле́л туберкулёзом и у́мер в 1934 году́.", de="Wygotski war lange an Tuberkulose krank und starb 1934.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Пото́м его́ рабо́ты до́лго почти́ не печа́тали. Сего́дня их зна́ют во всём ми́ре.", de="Danach wurden seine Werke lange fast nicht gedruckt. Heute kennt man sie in aller Welt.", wer=FIG["prof"], blick=BLICK["kniga"]),
         ],
         fragen=[
             ("Что тако́е зо́на ближа́йшего разви́тия?", "Was ist die Zone der nächsten Entwicklung?", ("То, что ребёнок мо́жет с по́мощью, но ещё не мо́жет сам.", "Was das Kind mit Hilfe kann, aber noch nicht allein."),
              [("То, что ребёнок уже́ уме́ет сам.", "Was das Kind schon allein kann.", "Das ist das heutige Niveau, noch ohne Hilfe."), ("То, чего́ ребёнок не поймёт да́же с по́мощью.", "Was das Kind auch mit Hilfe nicht versteht.", "Das liegt außerhalb der Zone.")]),
             ("Како́й у́мственный во́зраст у дете́й по те́сту?", "Welches geistige Alter haben die Kinder nach dem Test?", ("Во́семь лет.", "Acht Jahre."),
              [("Двена́дцать лет.", "Zwölf Jahre.", "So schwer sind die Aufgaben, die eines mit Hilfe löst."), ("Де́вять лет.", "Neun Jahre.", "Das gilt für die Aufgaben des zweiten Kindes mit Hilfe.")]),
             ("Как должно́ идти́ обуче́ние?", "Wie soll der Unterricht verlaufen?", ("Впереди́ разви́тия.", "Der Entwicklung voraus."),
              [("По́сле разви́тия.", "Nach der Entwicklung.", "Wygotski sagt das Gegenteil: впереди́."), ("Без разви́тия.", "Ohne Entwicklung.", "Der Unterricht soll die Entwicklung voranbringen.")]),
         ], ordnen=[1, 3, 4, 8, 11]),
]


def _l(text, de, richtig, erkl, *falsch):
    return dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])


UEBUNGEN = [
    dict(id="psy_s4", titel="Allein oder mit Hilfe?", zeichen="🤝", art="luecke", runde=7,
         regel="<p><b>с по́мощью</b> + Genitiv: с по́мощью учи́теля = mit Hilfe des Lehrers. <b>сам, сама́, са́ми</b> = selbst, allein. <b>мо́жет</b> = kann (gerade), <b>уме́ет</b> = hat gelernt zu …</p>",
         aufgaben=[
             _l("Ма́льчик реша́ет зада́чу с по́мощью ….", "Der Junge löst die Aufgabe mit Hilfe der Lehrerin.", "учи́тельницы", "с по́мощью + Genitiv: Hilfe wessen? учи́тельница → учи́тельницы.",
                ("учи́тельница", "die Lehrerin", "Nach с по́мощью steht der Genitiv: Hilfe wessen?"), ("учи́тельницу", "die Lehrerin (Akk.)", "Akkusativ fragt „wen?“; hier: Hilfe wessen? Genitiv.")),
             _l("Сего́дня де́вочке помога́ют, а за́втра она́ сде́лает э́то ….", "Heute hilft man dem Mädchen, morgen macht sie es allein.", "сама́", "сам richtet sich nach der Person: она́ → сама́.",
                ("сам", "selbst (männlich)", "сам steht bei он. Bei она́ heißt es сама́."), ("са́ми", "selbst (Mehrzahl)", "Mehrzahl; hier ist es ein Mädchen.")),
             _l("Учи́тель помога́ет ….", "Der Lehrer hilft dem Schüler.", "ученику́", "помога́ть кому́? Dativ: учени́к → ученику́.",
                ("ученика́", "des Schülers", "помога́ть verlangt den Dativ: wem?"), ("учени́к", "der Schüler", "Nominativ wäre der, der hilft.")),
             _l("Обуче́ние должно́ идти́ впереди́ ….", "Der Unterricht soll der Entwicklung vorausgehen.", "разви́тия", "впереди́ + Genitiv: разви́тие → разви́тия.",
                ("разви́тие", "die Entwicklung", "впереди́ verlangt den Genitiv."), ("разви́тием", "mit der Entwicklung", "Instrumental passt nach впереди́ nicht.")),
             _l("Оди́н ребёнок реша́ет зада́чи для двенадцатиле́тних, а … – то́лько для девятиле́тних.", "Das eine Kind löst Aufgaben für Zwölfjährige, das andere nur für Neunjährige.", "друго́й", "оди́н …, друго́й … = der eine …, der andere …",
                ("друга́я", "die andere", "ребёнок ist männlich: друго́й."), ("други́е", "die anderen", "Es geht um ein Kind: Einzahl.")),
             _l("Он назва́л э́ту ра́зницу … ближа́йшего разви́тия.", "Er nannte diesen Unterschied die Zone der nächsten Entwicklung.", "зо́ной", "назва́ть что чем: Das neue Wort steht im Instrumental: зо́на → зо́ной.",
                ("зо́на", "die Zone", "Nach назва́ть steht der Name im Instrumental."), ("зо́ну", "die Zone (Akk.)", "Der Akkusativ ist schon vergeben: ра́зницу. Der Name steht im Instrumental.")),
             _l("Его́ рабо́ты до́лго почти́ не ….", "Seine Werke wurden lange fast nicht gedruckt.", "печа́тали", "3. Person Mehrzahl ohne они́ = „man“.",
                ("печа́тал", "er druckte", "Ohne Subjekt steht für „man“ die Mehrzahl."), ("печа́тает", "er druckt", "Vergangenheit und Mehrzahl: печа́тали.")),
         ]),
]
