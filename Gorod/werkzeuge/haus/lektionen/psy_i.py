"""Kurs I: Pädagogische Psychologie (Seminarraum). Belege: psychologie/plan.md [5], [26]. Der Rosenthal-Effekt ist nicht geprüft und bleibt weg."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(doska="doska", kniga="kniga", igrushka="kubiki")

QUELLEN = [["БРЭ: Зона ближайшего развития", "https://bigenc.ru/c/zona-blizhaishego-razvitiia-5a3c4b"],
           ["Wikipedia ru: Выготский", "https://ru.wikipedia.org/wiki/Выготский,_Лев_Семёнович"]]

LEKTIONEN = [
    dict(id="psy_i", ru="Уро́к и по́мощь", de="Unterricht und Hilfe", zeichen="📐",
         thema="Wie Aufgaben an der Grenze des Könnens lehren", quellen=QUELLEN,
         szenen=[
             dict(ru="Педагоги́ческая психоло́гия изуча́ет уче́ние и обуче́ние.", de="Die pädagogische Psychologie erforscht Lernen und Lehren.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Учи́тель объясня́ет, а учени́к хо́чет поня́ть.", de="Der Lehrer erklärt, und der Schüler will verstehen.", wer=FIG["prof"]),
             dict(ru="Сли́шком лёгкая зада́ча ничего́ не даёт.", de="Eine zu leichte Aufgabe bringt nichts.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Сли́шком тру́дная зада́ча то́же не помога́ет.", de="Eine zu schwere Aufgabe hilft auch nicht.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Са́мое поле́зное – то, что мо́жно сде́лать с небольшо́й по́мощью.", de="Am nützlichsten ist, was man mit etwas Hilfe schaffen kann.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Э́то иде́я Выго́тского о зо́не ближа́йшего разви́тия.", de="Das ist Wygotskis Idee von der Zone der nächsten Entwicklung.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Зна́чит, учи́тель до́лжен всё де́лать вме́сто ученика́?", de="Dann soll der Lehrer also alles für den Schüler tun?", wer=FIG["stud"]),
             dict(ru="Нет. Он даёт подска́зку, а пото́м отхо́дит в сто́рону.", de="Nein. Er gibt einen Hinweis und tritt dann zur Seite.", wer=FIG["prof"]),
             dict(ru="Похвала́ за уси́лие помога́ет учи́ться да́льше.", de="Lob für die Anstrengung hilft, weiterzulernen.", wer=FIG["prof"]),
             dict(ru="Оши́бка на уро́ке – э́то не катастро́фа.", de="Ein Fehler im Unterricht ist keine Katastrophe.", wer=FIG["prof"], blick=BLICK["kniga"]),
         ],
         fragen=[
             ("Кака́я зада́ча са́мая поле́зная?", "Welche Aufgabe ist am nützlichsten?", ("Та, кото́рую мо́жно реши́ть с небольшо́й по́мощью.", "Die man mit etwas Hilfe lösen kann."),
              [("Са́мая лёгкая.", "Die leichteste.", "Zu leicht bringt nichts."), ("Са́мая тру́дная.", "Die schwerste.", "Zu schwer hilft auch nicht.")]),
             ("Что де́лает учи́тель?", "Was tut der Lehrer?", ("Даёт подска́зку.", "Er gibt einen Hinweis."),
              [("Реша́ет всё сам.", "Er löst alles selbst.", "Er soll nicht alles für den Schüler tun."), ("Молчи́т весь уро́к.", "Er schweigt die ganze Stunde.", "Er hilft mit einem Hinweis.")]),
             ("Чья э́та иде́я?", "Wessen Idee ist das?", ("Выго́тского.", "Wygotskis."),
              [("Па́влова.", "Pawlows.", "Pawlow forschte über Reflexe."), ("Фре́йда.", "Freuds.", "Freud begründete die Psychoanalyse.")]),
         ], ordnen=[2, 3, 5, 6, 8]),
]


def _l(text, de, richtig, erkl, *falsch):
    return dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])


UEBUNGEN = [
    dict(id="psy_i", titel="Lehren und lernen", zeichen="✏️", art="luecke", runde=6,
         regel="<p><b>учи́ть кого́ чему́</b> (jemanden etwas lehren), <b>учи́ться чему́</b> (etwas lernen): Das Fach steht im Dativ.</p>",
         aufgaben=[
             _l("Учи́тель у́чит дете́й ….", "Der Lehrer bringt den Kindern Mathematik bei.", "матема́тике", "учи́ть кого́ чему́: Dativ.",
                ("матема́тику", "Mathematik (Akk.)", "Das Fach steht im Dativ."), ("матема́тика", "die Mathematik", "Das wäre das Subjekt.")),
             _l("Де́ти у́чатся ….", "Die Kinder lernen Lesen und Schreiben.", "гра́моте", "учи́ться чему́: Dativ.",
                ("гра́моту", "das Lesen und Schreiben (Akk.)", "учи́ться verlangt den Dativ."), ("гра́мотой", "durch das Lesen", "Das ist der Instrumental.")),
             _l("Мо́жно реши́ть с ….", "Man kann es mit Hilfe lösen.", "по́мощью", "с + Instrumental; по́мощь → по́мощью.",
                ("по́мощь", "die Hilfe", "Nach с steht der Instrumental."), ("по́мощи", "der Hilfe", "Das ist der Genitiv/Dativ.")),
             _l("Он даёт ….", "Er gibt einen Hinweis.", "подска́зку", "что? Akkusativ.",
                ("подска́зка", "ein Hinweis", "Das Objekt braucht den Akkusativ."), ("подска́зкой", "mit Hinweis", "Das ist der Instrumental.")),
             _l("Похвала́ за ….", "Lob für die Anstrengung.", "уси́лие", "за + Akkusativ.",
                ("уси́лия", "der Anstrengung", "за verlangt hier den Akkusativ (Einzahl: уси́лие)."), ("уси́лием", "mit Anstrengung", "за + Instrumental hieße „hinter“.")),
             _l("Вме́сто ….", "Anstelle des Schülers.", "ученика́", "вме́сто + Genitiv.",
                ("учени́к", "der Schüler", "Nach вме́сто steht der Genitiv."), ("ученику́", "dem Schüler", "Das ist der Dativ.")),
         ]),
]
