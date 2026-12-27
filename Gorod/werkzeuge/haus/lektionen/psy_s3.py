"""Spezialkurs S3: Влади́мир Бе́хтерев – объективная психология (Galerie). Belege: psychologie/plan.md [3] und Nachträge (bekhterev.ru, Кругосвет)."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(portret="p_bekhterev", kniga="kniga", vremya="lenta")

QUELLEN = [["Wikipedia ru: Бехтерев", "https://ru.wikipedia.org/wiki/Бехтерев,_Владимир_Михайлович"],
           ["Кругосвет: Бехтерев", "https://www.krugosvet.ru/enc/medicina/BEHTEREV_VLADIMIR_MIHALOVICH.html"],
           ["en.wikipedia: Vladimir Bekhterev", "https://en.wikipedia.org/wiki/Vladimir_Bekhterev"],
           ["University of Georgia: Bekhterev (motorische Konditionierung, Verhältnis zu Pawlow)", "https://www.psychology.uga.edu/sites/default/files/inline-files/Bekhterev.pdf"]]

LEKTIONEN = [
    dict(id="psy_s3", ru="Бе́хтерев: объекти́вная психоло́гия", de="Bechterew: objektive Psychologie", zeichen="🧠",
         thema="Ein Nervenarzt will die Psyche von außen erforschen", quellen=QUELLEN,
         szenen=[
             dict(ru="Влади́мир Миха́йлович Бе́хтерев роди́лся в 1857 году́.", de="Wladimir Michailowitsch Bechterew wurde 1857 geboren.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Он был невропато́логом и психиа́тром и рабо́тал в Каза́ни и в Петербу́рге.", de="Er war Neurologe und Psychiater und arbeitete in Kasan und Petersburg.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="Бе́хтерев хоте́л изуча́ть то, что мо́жно уви́деть и изме́рить.", de="Bechterew wollte erforschen, was man sehen und messen kann.", wer=FIG["prof"]),
             dict(ru="Зна́чит, без вопро́сов о чу́вствах?", de="Also ohne Fragen nach den Gefühlen?", wer=FIG["stud"]),
             dict(ru="Своё направле́ние он назва́л рефлексоло́гией.", de="Seine Richtung nannte er Reflexologie.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Гла́вное поня́тие в ней – сочета́тельный рефле́кс.", de="Ihr Hauptbegriff ist der Assoziationsreflex.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Приме́р: по́сле сигна́ла челове́к получа́ет сла́бый уда́р то́ком и отдёргивает па́лец.", de="Beispiel: Nach einem Signal bekommt ein Mensch einen schwachen Stromstoß und zieht den Finger weg.", wer=FIG["prof"]),
             dict(ru="Пото́м он отдёргивает па́лец уже́ по одному́ сигна́лу.", de="Später zieht er den Finger schon beim bloßen Signal weg.", wer=FIG["prof"]),
             dict(ru="Па́влов называ́л подо́бный рефле́кс усло́вным, но изуча́л слюну́ у соба́к.", de="Pawlow nannte einen ähnlichen Reflex bedingt, erforschte aber den Speichel von Hunden.", wer=FIG["prof"]),
             dict(ru="Бе́хтерев изуча́л движе́ния, и учёные до́лго спо́рили.", de="Bechterew erforschte Bewegungen, und die Gelehrten stritten lange.", wer=FIG["prof"]),
             dict(ru="В 1907 году́ он основа́л в Петербу́рге Психоневрологи́ческий институ́т.", de="1907 gründete er in Petersburg das Psychoneurologische Institut.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="Бе́хтерев у́мер в 1927 году́ в Москве́.", de="Bechterew starb 1927 in Moskau.", wer=FIG["prof"], blick=BLICK["portret"]),
         ],
         fragen=[
             ("Что хоте́л Бе́хтерев?", "Was wollte Bechterew?", ("Изуча́ть челове́ка объекти́вно.", "Den Menschen objektiv erforschen."),
              [("Толкова́ть сны.", "Träume deuten.", "Davon ist nicht die Rede."), ("Спра́шивать то́лько о чу́вствах.", "Nur nach Gefühlen fragen.", "Er wollte das beobachten, was man messen kann.")]),
             ("Как он назва́л своё направле́ние?", "Wie nannte er seine Richtung?", ("Рефлексоло́гией.", "Reflexologie."),
              [("Психоана́лизом.", "Psychoanalyse.", "Die Psychoanalyse stammt von Freud."), ("Педоло́гией.", "Pädologie.", "Pädologie war die Wissenschaft vom Kind.")]),
             ("Что он основа́л в 1907 году́?", "Was gründete er 1907?", ("Институ́т в Петербу́рге.", "Ein Institut in Petersburg."),
              [("Теа́тр в Москве́.", "Ein Theater in Moskau.", "Es war eine wissenschaftliche Einrichtung."), ("Журна́л в Ле́йпциге.", "Eine Zeitschrift in Leipzig.", "Leipzig gehört zu Wundt.")]),
         ], ordnen=[1, 3, 6, 11, 12]),
]


def _l(text, de, richtig, erkl, *falsch):
    return dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])


UEBUNGEN = [
    dict(id="psy_s3", titel="Wer war er?", zeichen="🩺", art="luecke", runde=6,
         regel="<p><b>быть, стать, рабо́тать</b> + Instrumental beim Beruf: он был <b>врачо́м</b>. <b>назва́ть что чем</b>: auch der Name steht im Instrumental.</p>",
         aufgaben=[
             _l("Он был ….", "Er war Psychiater.", "психиа́тром", "был + Instrumental.",
                ("психиа́тр", "Psychiater", "Nach был (Beruf, Vergangenheit) steht der Instrumental."), ("психиа́тру", "dem Psychiater", "Dativ passt nach был nicht.")),
             _l("Он назва́л направле́ние ….", "Er nannte die Richtung Reflexologie.", "рефлексоло́гией", "назва́ть что чем: Instrumental.",
                ("рефлексоло́гия", "die Reflexologie", "Der Name steht im Instrumental."), ("рефлексоло́гию", "die Reflexologie (Akk.)", "Der Akkusativ ist schon направле́ние.")),
             _l("Он рабо́тал в ….", "Er arbeitete in Kasan.", "Каза́ни", "в + Präpositiv; Каза́нь ist weiblich auf -ь: в Каза́ни.",
                ("Каза́нь", "Kasan", "Wo? Präpositiv."), ("Каза́не", "in Kasan (falsche Form)", "Weibliche Wörter auf -ь enden im Präpositiv auf -и.")),
             _l("Мо́жно всё э́то ….", "Das alles kann man messen.", "изме́рить", "мо́жно + Infinitiv.",
                ("изме́рил", "hat gemessen", "Nach мо́жно steht der Infinitiv."), ("измере́ние", "die Messung", "Das ist ein Nomen.")),
             _l("Вопро́сы о ….", "Fragen nach den Gefühlen.", "чу́вствах", "о + Präpositiv Mehrzahl: -ах.",
                ("чу́вства", "Gefühle", "Nach о steht der Präpositiv."), ("чу́вствам", "den Gefühlen", "Das ist der Dativ.")),
             _l("Он изуча́л ли́чность ….", "Er erforschte die Persönlichkeit des Menschen.", "челове́ка", "Wessen? Genitiv.",
                ("челове́к", "der Mensch", "Nach ли́чность fragt man: wessen? Genitiv."), ("челове́ку", "dem Menschen", "Das ist der Dativ.")),
         ]),
]
