"""Spezialkurs S14: Саби́на Шпильре́йн – Psychoanalytikerin (Galerie). Belege: psychologie/plan.md [29] und en.wikipedia. Sie ist eine historische Person; keine Figur, nur gemaltes Porträt."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(portret="p_shpilreyn", kniga="kniga", vremya="lenta")

QUELLEN = [["Wikipedia ru: Шпильрейн", "https://ru.wikipedia.org/wiki/Шпильрейн,_Сабина_Николаевна"],
           ["en.wikipedia: Sabina Spielrein", "https://en.wikipedia.org/wiki/Sabina_Spielrein"],
           ["jwa.org: Spielrein", "https://jwa.org/encyclopedia/article/spielrein-sabina"],
           ["Yad Vashem: Namenseintrag", "https://collections.yadvashem.org/en/names/12822647"],
           ["SciELO: Spielrein und der Todestrieb", "https://www.scielo.br/j/pusp/a/ppnrGmCbXRrPr8rrTCvj4kn/?lang=en"]]

LEKTIONEN = [
    dict(id="psy_s14", ru="Саби́на Шпильре́йн", de="Sabina Spielrein", zeichen="🕯️",
         thema="Eine Pionierin der Psychoanalyse zwischen Zürich und Russland", quellen=QUELLEN,
         szenen=[
             dict(ru="Саби́на Никола́евна Шпильре́йн роди́лась в 1885 году́ в евре́йской семье́.", de="Sabina Nikolajewna Spielrein wurde 1885 in einer jüdischen Familie geboren.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Она́ учи́лась медици́не в Швейца́рии.", de="Sie studierte Medizin in der Schweiz.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="Она́ знала́ Ю́нга и Фре́йда и ста́ла психоанали́тиком.", de="Sie kannte Jung und Freud und wurde Psychoanalytikerin.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="В 1912 году́ вы́шла её статья́: разруше́ние мо́жет быть нача́лом но́вого.", de="1912 erschien ihr Aufsatz: Zerstörung kann der Anfang von Neuem sein.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Пото́м Фре́йд упомяну́л э́ту рабо́ту в свое́й кни́ге.", de="Später erwähnte Freud diese Arbeit in seinem Buch.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="В 1923 году́ она́ верну́лась в Росси́ю.", de="1923 kehrte sie nach Russland zurück.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="В Москве́ она́ рабо́тала психоанали́тиком и педо́логом, а пото́м перее́хала в Росто́в.", de="In Moskau arbeitete sie als Psychoanalytikerin und Pädologin, dann zog sie nach Rostow.", wer=FIG["prof"]),
             dict(ru="В тридца́тые го́ды психоана́лиз в СССР факти́чески запрети́ли.", de="In den dreißiger Jahren wurde die Psychoanalyse in der UdSSR faktisch verboten.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="А что с ней бы́ло пото́м?", de="Und was geschah später mit ihr?", wer=FIG["stud"]),
             dict(ru="В а́вгусте 1942 го́да не́мцы расстреля́ли её в Змиёвской ба́лке в Росто́ве вме́сте с двумя́ дочерьми́.", de="Im August 1942 erschossen die Deutschen sie in der Smijowskaja Balka in Rostow, zusammen mit ihren zwei Töchtern.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Их уби́ли, потому́ что они́ бы́ли евре́йками.", de="Sie wurden ermordet, weil sie Jüdinnen waren.", wer=FIG["prof"], blick=BLICK["portret"]),
         ],
         fragen=[
             ("Где учи́лась Шпильре́йн?", "Wo studierte Spielrein?", ("В Швейца́рии.", "In der Schweiz."),
              [("В А́нглии.", "In England.", "Sie studierte in der Schweiz."), ("В Япо́нии.", "In Japan.", "Sie studierte in der Schweiz.")]),
             ("Кем она́ ста́ла?", "Was wurde sie?", ("Психоанали́тиком.", "Psychoanalytikerin."),
              [("Инжене́ром.", "Ingenieurin.", "Sie studierte Medizin."), ("Певи́цей.", "Sängerin.", "Sie studierte Medizin.")]),
             ("Почему́ её уби́ли в 1942 году́?", "Warum wurde sie 1942 ermordet?", ("Потому́ что она́ была́ евре́йкой.", "Weil sie Jüdin war."),
              [("Из-за её статьи́.", "Wegen ihres Aufsatzes.", "Die Deutschen ermordeten sie als Jüdin."), ("Из-за оши́бки врача́.", "Wegen eines Arztfehlers.", "Sie wurde erschossen.")]),
         ], ordnen=[1, 2, 4, 6, 10]),
]


def _l(text, de, richtig, erkl, *falsch):
    return dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])


UEBUNGEN = [
    dict(id="psy_s14", titel="Weiblich in der Vergangenheit", zeichen="🕰️", art="luecke", runde=6,
         regel="<p>Die Vergangenheit richtet sich nach dem Geschlecht: <b>она́ роди́лась, учи́лась, ста́ла, верну́лась</b>. Beruf nach стать/рабо́тать: Instrumental.</p>",
         aufgaben=[
             _l("Саби́на … в 1885 году́.", "Sabina wurde 1885 geboren.", "роди́лась", "Weibliches Subjekt: -ла + -сь.",
                ("роди́лся", "er wurde geboren", "Das ist die männliche Form."), ("роди́лись", "sie wurden geboren", "Das ist die Mehrzahl.")),
             _l("Она́ … медици́не.", "Sie studierte Medizin.", "учи́лась", "учи́ться чему́ (Dativ).",
                ("учи́лся", "er studierte", "männliche Form"), ("учи́ла", "sie lehrte", "учи́ть ohne -ся heißt lehren.")),
             _l("Она́ ста́ла ….", "Sie wurde Psychoanalytikerin.", "психоанали́тиком", "стать + Instrumental; die Berufsbezeichnung bleibt männlich.",
                ("психоанали́тик", "Psychoanalytiker", "Nach стать steht der Instrumental."), ("психоанали́тика", "den Analytiker", "Das ist Genitiv/Akkusativ.")),
             _l("Она́ … в Росси́ю.", "Sie kehrte nach Russland zurück.", "верну́лась", "weiblich: -лась.",
                ("верну́лся", "er kehrte zurück", "männliche Form"), ("верну́ла", "sie gab zurück", "Ohne -ся heißt es „etwas zurückgeben“.")),
             _l("Она́ верну́лась в ….", "Sie kehrte nach Russland zurück.", "Росси́ю", "в + Akkusativ, denn wohin?",
                ("Росси́и", "in Russland", "Wohin? Akkusativ."), ("Росси́ей", "mit Russland", "Das ist der Instrumental.")),
             _l("Они́ уби́ли ….", "Sie ermordeten sie.", "её", "Akkusativ von она́: её.",
                ("она́", "sie (Nom.)", "Objekt braucht den Akkusativ."), ("ей", "ihr (Dativ)", "уби́ть кого́: Akkusativ.")),
         ]),
]
