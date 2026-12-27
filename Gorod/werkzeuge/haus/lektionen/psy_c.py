"""Kurs C: Entwicklungspsychologie (Seminarraum). Belege: psychologie/plan.md [37] und Nachträge (Ainsworth, „Fremde Situation“)."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(doska="doska", igrushka="kukla", kniga="kniga")

QUELLEN = [["Wikipedia de: Fremde-Situations-Test", "https://de.wikipedia.org/wiki/Fremde-Situations-Test"],
           ["simplypsychology: Mary Ainsworth", "https://www.simplypsychology.org/mary-ainsworth.html"],
           ["JoVE: Umschüttaufgabe und Kritik", "https://www.jove.com/v/10131/piaget-s-conservation-task-influence-task-demands-video"],
           ["PMC: Baillargeon, Säuglingsforschung", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3357327"]]

LEKTIONEN = [
    dict(id="psy_c", ru="Ребёнок и взро́слый", de="Kind und Erwachsener", zeichen="🧒",
         thema="Bindung (Ainsworth) und das Denken der Kinder (Piaget)", quellen=QUELLEN,
         szenen=[
             dict(ru="Ребёнку ну́жен надёжный взро́слый.", de="Ein Kind braucht einen verlässlichen Erwachsenen.", wer=FIG["prof"], blick=BLICK["igrushka"]),
             dict(ru="Така́я связь называ́ется привя́занностью.", de="Eine solche Verbindung heißt Bindung.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Ме́ри Э́йнсворт приду́мала о́пыт «Незнако́мая ситуа́ция».", de="Mary Ainsworth erdachte den Versuch „Fremde Situation“.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Ма́ленький ребёнок игра́ет с ма́мой, пото́м ма́ма выхо́дит и возвраща́ется.", de="Ein kleines Kind spielt mit der Mutter, dann geht die Mutter hinaus und kommt wieder.", wer=FIG["prof"], blick=BLICK["igrushka"]),
             dict(ru="И что наблюда́ют?", de="Und was beobachtet man?", wer=FIG["stud"]),
             dict(ru="Гла́вное – как ребёнок встреча́ет ма́му.", de="Entscheidend ist, wie das Kind die Mutter begrüßt.", wer=FIG["prof"]),
             dict(ru="Оди́н ра́дуется и сно́ва игра́ет, друго́й избега́ет ма́мы, тре́тий ника́к не мо́жет успоко́иться.", de="Das eine freut sich und spielt wieder, ein anderes meidet die Mutter, ein drittes kann sich gar nicht beruhigen.", wer=FIG["prof"], blick=BLICK["igrushka"]),
             dict(ru="А Жан Пиаже́ изуча́л, как де́ти ду́мают.", de="Und Jean Piaget erforschte, wie Kinder denken.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Во́ду перелива́ют в высо́кий у́зкий стака́н, и мно́гие дошко́льники говоря́т: «Воды́ ста́ло бо́льше».", de="Man gießt Wasser in ein hohes, schmales Glas um, und viele Vorschulkinder sagen: „Jetzt ist es mehr Wasser.“", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="По Пиаже́, мышле́ние развива́ется по ста́диям.", de="Nach Piaget entwickelt sich das Denken in Stufen.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Но по́зже о́пыты показа́ли: ма́ленькие де́ти иногда́ уме́ют бо́льше, чем он ду́мал.", de="Spätere Versuche zeigten aber: Kleine Kinder können manchmal mehr, als er dachte.", wer=FIG["prof"], blick=BLICK["kniga"]),
         ],
         fragen=[
             ("Что ну́жно ребёнку?", "Was braucht das Kind?", ("Надёжный взро́слый.", "Ein verlässlicher Erwachsener."),
              [("Бо́льше те́стов.", "Mehr Tests.", "Gemeint ist eine Person."), ("То́лько игру́шки.", "Nur Spielzeug.", "Spielzeug ersetzt keinen Menschen.")]),
             ("Что наблюда́ют в о́пыте?", "Was beobachtet man im Versuch?", ("Как ребёнок встреча́ет ма́му.", "Wie das Kind die Mutter begrüßt."),
              [("Ско́лько ребёнок ест.", "Wie viel das Kind isst.", "Davon ist nicht die Rede."), ("Како́го цве́та игру́шки.", "Welche Farbe das Spielzeug hat.", "Davon ist nicht die Rede.")]),
             ("Что показа́ли по́здние о́пыты?", "Was zeigten spätere Versuche?", ("Де́ти иногда́ уме́ют бо́льше, чем ду́мал Пиаже́.", "Kinder können manchmal mehr, als Piaget dachte."),
              [("Де́ти совсе́м не ду́мают.", "Kinder denken gar nicht.", "Gerade ihr Denken hat Piaget erforscht."), ("Пиаже́ никогда́ не ошиба́лся.", "Piaget irrte nie.", "Der Kurs nennt eine Kritik an seinen Annahmen.")]),
         ], ordnen=[1, 3, 4, 8, 11]),
]


def _l(text, de, richtig, erkl, *falsch):
    return dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])


UEBUNGEN = [
    dict(id="psy_c", titel="Wer braucht was?", zeichen="🤲", art="luecke", runde=6,
         regel="<p><b>кому́ ну́жен / нужна́ / ну́жно / нужны́ кто/что</b>: Die Person steht im Dativ, das Gebrauchte im Nominativ und bestimmt die Form.</p>",
         aufgaben=[
             _l("… ну́жен надёжный взро́слый.", "Ein Kind braucht einen verlässlichen Erwachsenen.", "Ребёнку", "Wem? Dativ.",
                ("Ребёнок", "das Kind", "Der Bedürftige steht im Dativ."), ("Ребёнка", "des Kindes", "Das ist Genitiv/Akkusativ.")),
             _l("Де́тям нужна́ ….", "Kinder brauchen Liebe.", "любо́вь", "нужна́ passt zu einem weiblichen Nomen im Nominativ.",
                ("любви́", "der Liebe", "Das Gebrauchte steht im Nominativ."), ("любо́вью", "mit Liebe", "Das ist der Instrumental.")),
             _l("Ребёнку … игру́шки.", "Das Kind braucht Spielsachen.", "нужны́", "Mehrzahl: нужны́.",
                ("ну́жен", "(männlich)", "игру́шки ist Mehrzahl."), ("нужна́", "(weiblich)", "игру́шки ist Mehrzahl.")),
             _l("Ма́ма выхо́дит из ….", "Die Mutter geht aus dem Zimmer.", "ко́мнаты", "из + Genitiv.",
                ("ко́мнату", "in das Zimmer", "из verlangt den Genitiv."), ("ко́мнате", "im Zimmer", "Das ist der Präpositiv.")),
             _l("Ребёнок игра́ет с ….", "Das Kind spielt mit der Mutter.", "ма́мой", "с + Instrumental.",
                ("ма́ма", "Mama", "Nach с steht der Instrumental."), ("ма́му", "die Mama (Akk.)", "Das ist der Akkusativ.")),
             _l("Он ника́к не мо́жет ….", "Er kann sich gar nicht beruhigen.", "успоко́иться", "мо́жет + Infinitiv.",
                ("успоко́ился", "hat sich beruhigt", "Nach мо́жет steht der Infinitiv."), ("успока́ивает", "er beruhigt", "Das ist eine gebeugte Form ohne -ся.")),
         ]),
]
