"""Kurs J: Arbeits- und Organisationspsychologie (Seminarraum). Belege: psychologie/plan.md [22], [42]."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(doska="doska", kniga="kniga", portret="plakat")

QUELLEN = [["Wikipedia de: Hawthorne-Effekt", "https://de.wikipedia.org/wiki/Hawthorne-Effekt"],
           ["Wikipedia ru: Гастев", "https://ru.wikipedia.org/wiki/Гастев,_Алексей_Капитонович"]]

LEKTIONEN = [
    dict(id="psy_j", ru="Труд и усло́вия", de="Arbeit und Bedingungen", zeichen="🏭",
         thema="Die Hawthorne-Studien, ihre Kritik und Gastews Institut", quellen=QUELLEN,
         szenen=[
             dict(ru="Психоло́гия труда́ изуча́ет, как челове́к рабо́тает.", de="Die Arbeitspsychologie erforscht, wie der Mensch arbeitet.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="В 1920-х года́х в А́мерике изуча́ли заво́д «Хо́торн».", de="In den 1920er Jahren untersuchte man in Amerika das Werk „Hawthorne“.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Меня́ли свет и переры́вы и смотре́ли на производи́тельность.", de="Man änderte Licht und Pausen und beobachtete die Leistung.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Рабо́чие зна́ли, что за ни́ми наблюда́ют.", de="Die Arbeiter wussten, dass man sie beobachtet.", wer=FIG["prof"]),
             dict(ru="И они́ рабо́тали лу́чше то́лько поэ́тому?", de="Und arbeiteten sie nur deshalb besser?", wer=FIG["stud"]),
             dict(ru="Так обы́чно расска́зывают. Но по́зже ме́тод о́чень критикова́ли.", de="So erzählt man es gewöhnlich. Aber später wurde die Methode stark kritisiert.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Поэ́тому к «эффе́кту Хо́торна» на́до относи́ться осторо́жно.", de="Deshalb sollte man den „Hawthorne-Effekt“ mit Vorsicht betrachten.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="В Москве́ с 1921 го́да рабо́тал Центра́льный институ́т труда́.", de="In Moskau arbeitete ab 1921 das Zentralinstitut der Arbeit.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Его́ руководи́телем был Алексе́й Га́стев.", de="Sein Leiter war Alexei Gastew.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Там изуча́ли движе́ния и учи́ли рабо́тать лу́чше.", de="Dort erforschte man Bewegungen und lehrte, besser zu arbeiten.", wer=FIG["prof"]),
         ],
         fragen=[
             ("Что меня́ли на заво́де?", "Was änderte man im Werk?", ("Свет и переры́вы.", "Licht und Pausen."),
              [("Нача́льника ка́ждый день.", "Jeden Tag den Chef.", "Gemeint sind die Arbeitsbedingungen."), ("И́мя заво́да.", "Den Namen des Werks.", "Gemeint sind die Arbeitsbedingungen.")]),
             ("Что случи́лось по́зже?", "Was geschah später?", ("Ме́тод критикова́ли.", "Die Methode wurde kritisiert."),
              [("Заво́д стал музе́ем.", "Das Werk wurde ein Museum.", "Davon ist nicht die Rede."), ("Все бы́ли согла́сны.", "Alle waren einverstanden.", "Es gab Kritik.")]),
             ("Кто руководи́л институ́том в Москве́?", "Wer leitete das Institut in Moskau?", ("Га́стев.", "Gastew."),
              [("Тепло́в.", "Teplow.", "Teplow forschte zum Nervensystem."), ("Челпа́нов.", "Tschelpanow.", "Tschelpanow gründete das Psychologische Institut.")]),
         ], ordnen=[2, 3, 4, 6, 8]),
]


def _l(text, de, richtig, erkl, *falsch):
    return dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])


UEBUNGEN = [
    dict(id="psy_j", titel="Als was arbeitet er?", zeichen="🔧", art="luecke", runde=6,
         regel="<p><b>рабо́тать кем?</b> Instrumental: рабо́тать <b>инжене́ром</b>. <b>руководи́тель чего́</b> (Genitiv), <b>руководи́ть чем</b> (Instrumental).</p>",
         aufgaben=[
             _l("Он рабо́тает ….", "Er arbeitet als Ingenieur.", "инжене́ром", "рабо́тать кем: Instrumental.",
                ("инжене́р", "Ingenieur", "Beruf nach рабо́тать: Instrumental."), ("инжене́ра", "des Ingenieurs", "Das ist der Genitiv.")),
             _l("Га́стев руководи́л ….", "Gastew leitete das Institut.", "институ́том", "руководи́ть чем: Instrumental.",
                ("институ́т", "das Institut", "руководи́ть verlangt den Instrumental."), ("институ́та", "des Instituts", "Genitiv passt nach руководи́тель, nicht nach руководи́ть.")),
             _l("За рабо́чими ….", "Man beobachtet die Arbeiter.", "наблюда́ют", "Unbestimmtes „man“: 3. Person Mehrzahl.",
                ("наблюда́ет", "er beobachtet", "Ohne Subjekt steht die Mehrzahl."), ("наблюда́ть", "beobachten", "Der Infinitiv bildet keinen Satz.")),
             _l("Меня́ли свет и ….", "Man änderte Licht und Pausen.", "переры́вы", "что? Akkusativ Mehrzahl.",
                ("переры́вах", "in den Pausen", "Das ist der Präpositiv."), ("переры́вов", "der Pausen", "Das ist der Genitiv.")),
             _l("Э́то институ́т ….", "Das ist ein Institut der Arbeit.", "труда́", "чего́? Genitiv.",
                ("труд", "die Arbeit", "Wessen? Genitiv."), ("тру́ду", "der Arbeit (Dativ)", "Gefragt ist der Genitiv.")),
             _l("На́до относи́ться к э́тому ….", "Man sollte das mit Vorsicht betrachten.", "осторо́жно", "Adverb auf -о.",
                ("осторо́жный", "vorsichtiger", "Ein Adjektiv beschreibt ein Nomen."), ("осторо́жность", "Vorsicht", "Das ist ein Nomen.")),
         ]),
]
