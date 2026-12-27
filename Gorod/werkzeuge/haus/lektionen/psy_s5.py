"""Spezialkurs S5: Алекса́ндр Лу́рия – Denken und Lebenswelt (Seminarraum).
Belege: psychologie/entwurf_s5_lurija.md und psychologie/plan.md [5b], [7], [27], [58].
Vorsicht: keine Rangordnung von Menschen oder Völkern; die Deutung der Expedition ist umstritten."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(portret="plakat", doska="doska", kniga="kniga", karta="karta")

QUELLEN = [["Wikipedia ru: Лурия", "https://ru.wikipedia.org/wiki/Лурия,_Александр_Романович"],
           ["A. R. Luria: The Making of Mind, Kap. 4 (Primärtext)", "https://www.marxists.org/archive/luria/works/1979/mind/ch04.htm"],
           ["Cambridge Core: Lurijas Expedition", "https://www.cambridge.org/core/product/C63DD3F795BFC4C3C149C0D7175CB6D2/core-reader"],
           ["Wikipedia ru: Шерешевский", "https://ru.wikipedia.org/wiki/Шерешевский,_Соломон_Вениаминович"]]

LEKTIONEN = [
    dict(id="psy_s5", ru="Лу́рия: бе́лые медве́ди и больша́я па́мять", de="Lurija: Eisbären und ein großes Gedächtnis", zeichen="🐻‍❄️",
         thema="Denken und Lebenswelt: die Reise nach Usbekistan und der Mann mit dem großen Gedächtnis", quellen=QUELLEN,
         szenen=[
             dict(ru="Алекса́ндр Рома́нович Лу́рия роди́лся в Каза́ни в 1902 году́.", de="Alexander Romanowitsch Lurija wurde 1902 in Kasan geboren.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="В Москве́ он рабо́тал вме́сте с Выго́тским и Лео́нтьевым.", de="In Moskau arbeitete er mit Wygotski und Leontjew zusammen.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="В 1931 году́ он пое́хал в Узбекиста́н.", de="1931 reiste er nach Usbekistan.", wer=FIG["prof"], blick=BLICK["karta"]),
             dict(ru="Он говори́л крестья́нам: «На Се́вере, где снег, все медве́ди бе́лые».", de="Er sagte zu Bauern: „Im Norden, wo Schnee liegt, sind alle Bären weiß.“", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="«Но́вая Земля́ – на Се́вере. Како́го цве́та там медве́ди?»", de="„Nowaja Semlja liegt im Norden. Welche Farbe haben dort die Bären?“", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Мно́гие отвеча́ли: «Я там не́ был. Я не зна́ю».", de="Viele antworteten: „Ich war nicht dort. Ich weiß es nicht.“", wer=FIG["prof"]),
             dict(ru="Они́ доверя́ли своему́ о́пыту. Э́то не глу́пость.", de="Sie vertrauten ihrer Erfahrung. Das ist keine Dummheit.", wer=FIG["prof"]),
             dict(ru="Лю́ди, кото́рые учи́лись в шко́ле, ча́ще реша́ли таки́е зада́чи по пра́вилам ло́гики.", de="Menschen mit Schulbildung lösten solche Aufgaben öfter nach den Regeln der Logik.", wer=FIG["prof"]),
             dict(ru="Но э́то иссле́дование си́льно критикова́ли, и кни́гу напеча́тали то́лько че́рез мно́го лет.", de="Aber diese Forschung wurde heftig angegriffen, und das Buch erschien erst viele Jahre später.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Сего́дня мы та́кже спра́шиваем: пра́вильно ли по́няли э́тих люде́й?", de="Heute fragen wir auch: Hat man diese Menschen richtig verstanden?", wer=FIG["stud"]),
             dict(ru="Ещё оди́н челове́к, «Ш.», по́мнил дли́нные ряды́ слов и цифр.", de="Ein anderer Mensch, „S.“, behielt lange Wort- und Zahlenreihen.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Лу́рия наблюда́л его́ три́дцать лет и написа́л о нём ма́ленькую кни́жку.", de="Lurija beobachtete ihn dreißig Jahre und schrieb ein kleines Buch über ihn.", wer=FIG["prof"], blick=BLICK["kniga"]),
         ],
         fragen=[
             ("Что отвеча́ли мно́гие крестья́не про медве́дей?", "Was antworteten viele Bauern über die Bären?", ("Что они́ там не́ были и не зна́ют.", "Dass sie nicht dort waren und es nicht wissen."),
              [("Что все медве́ди бе́лые.", "Dass alle Bären weiß sind.", "Das folgt aus den Sätzen, aber so antworteten viele gerade nicht."), ("Что медве́дей нет.", "Dass es keine Bären gibt.", "Das sagt niemand.")]),
             ("Почему́ э́то не глу́пость?", "Warum ist das keine Dummheit?", ("Они́ доверя́ли своему́ о́пыту.", "Sie vertrauten ihrer Erfahrung."),
              [("Они́ не слы́шали вопро́с.", "Sie hörten die Frage nicht.", "Sie antworten ja auf die Frage."), ("Они́ не люби́ли медве́дей.", "Sie mochten keine Bären.", "Davon ist nicht die Rede.")]),
             ("Кто по́мнил дли́нные ряды́ слов и цифр?", "Wer behielt lange Wort- und Zahlenreihen?", ("Челове́к, кото́рого называ́ют «Ш.».", "Der Mann, den man „S.“ nennt."),
              [("Выго́тский.", "Wygotski.", "Wygotski war Lurijas Kollege."), ("Крестья́не в Узбекиста́не.", "Die Bauern in Usbekistan.", "Bei ihnen ging es um das Schließen, nicht um Reihen.")]),
         ], ordnen=[1, 3, 6, 9, 12]),
]

UEBUNGEN = [
    dict(id="psy_s5", titel="Sätze über die Reise", zeichen="🧩", art="bauen", runde=6,
         regel="<p>Lege die Sätze aus den Wörtern. <b>кото́рый</b> = der, welcher: Лю́ди, <b>кото́рые</b> учи́лись … Die Frage <b>пра́вильно ли …?</b> = ob es richtig ist.</p>",
         aufgaben=[
             dict(ru="Он пое́хал в Узбекиста́н.", de="Er reiste nach Usbekistan.", dazu=["Узбекиста́не"], erkl="в + Akkusativ, denn wohin?"),
             dict(ru="Я там не́ был.", de="Ich war nicht dort.", dazu=["туда́"], erkl="там – wo? Bei быть in der Vergangenheit: не́ был (Betonung auf не)."),
             dict(ru="Они́ доверя́ли своему́ о́пыту.", de="Sie vertrauten ihrer Erfahrung.", dazu=["о́пыт"], erkl="доверя́ть + Dativ: своему́ о́пыту."),
             dict(ru="Како́го цве́та там медве́ди?", de="Welche Farbe haben dort die Bären?", dazu=["Како́й"], erkl="Nach der Farbe fragt man im Genitiv: како́го цве́та?"),
             dict(ru="Он написа́л о нём ма́ленькую кни́жку.", de="Er schrieb ein kleines Buch über ihn.", dazu=["него́"], erkl="о + Präpositiv: о нём. кни́жку – Akkusativ, denn was?"),
             dict(ru="Он по́мнил дли́нные ряды́ слов и цифр.", de="Er behielt lange Wort- und Zahlenreihen.", dazu=["слова́"], erkl="ряды́ wessen? Genitiv Mehrzahl: слов, цифр."),
         ]),
]
