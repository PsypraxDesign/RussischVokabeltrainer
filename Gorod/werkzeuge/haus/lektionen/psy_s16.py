"""Sonderkurs S16: Psychologie und Macht (Galerie). Belege: psychologie/plan.md [9], [22], [44]–[46]. Nüchtern, keine Einzelschicksale von Patienten; Umstrittenes gekennzeichnet; die heutige Lage bleibt ausgeklammert."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(portret="knigi", kniga="kniga", vremya="lenta")

QUELLEN = [["Wikisource: Beschluss von 1936", "https://ru.wikisource.org/wiki/Постановление_ЦК_ВКП(б)_от_4.07.1936_о_педологических_извращениях_в_системе_Наркомпросов"],
           ["Wikipedia ru: Павловская сессия", "https://ru.wikipedia.org/wiki/Павловская_сессия"],
           ["Wikipedia ru: Политическая психиатрия в СССР", "https://ru.wikipedia.org/wiki/Использование_психиатрии_в_политических_целях_в_СССР"],
           ["psychiatryonline: Cold War in Psychiatry", "https://psychiatryonline.org/doi/10.1176/appi.ajp.2010.10111651"]]

LEKTIONEN = [
    dict(id="psy_s16", ru="Психоло́гия и власть", de="Psychologie und Macht", zeichen="⚖️",
         thema="Verbote, Sitzungen und der Missbrauch der Psychiatrie – nur Belegtes", quellen=QUELLEN,
         szenen=[
             dict(ru="Нау́ка в СССР не всегда́ была́ свобо́дной.", de="Die Wissenschaft war in der UdSSR nicht immer frei.", wer=FIG["prof"]),
             dict(ru="В 1936 году́ па́ртия запрети́ла педоло́гию.", de="1936 verbot die Partei die Pädologie.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="Педоло́гия изуча́ла ребёнка и по́льзовалась те́стами, что́бы помо́чь шко́ле.", de="Die Pädologie erforschte das Kind und nutzte Tests, um der Schule zu helfen.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Учёного Исаа́ка Шпильре́йна арестова́ли в 1935 году́ и расстреля́ли в 1937 году́.", de="Den Wissenschaftler Isaak Spielrein verhaftete man 1935 und erschoss ihn 1937.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="В 1950 году́ прошла́ так называ́емая Па́вловская се́ссия.", de="1950 fand die sogenannte Pawlow-Sitzung statt.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="На ней критикова́ли учёных, кото́рые ду́мали ина́че.", de="Auf ihr kritisierte man Wissenschaftler, die anders dachten.", wer=FIG["prof"]),
             dict(ru="А психиатри́ю испо́льзовали про́тив инакомы́слящих?", de="Und wurde die Psychiatrie gegen Andersdenkende eingesetzt?", wer=FIG["stud"]),
             dict(ru="Да. Инакомы́слящим ча́сто ста́вили диа́гноз «вялотеку́щая шизофрени́я».", de="Ja. Andersdenkenden stellte man oft die Diagnose „schleichende Schizophrenie“.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="В 1983 году́ сове́тские психиа́тры вы́шли из Всеми́рной ассоциа́ции.", de="1983 traten die sowjetischen Psychiater aus dem Weltverband aus.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="В 1989 году́ их при́няли обра́тно.", de="1989 wurden sie wieder aufgenommen.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="Како́й была́ роль А. В. Снежне́вского, исто́рики спо́рят до сих по́р.", de="Welche Rolle A. W. Sneschnewski spielte, ist bis heute umstritten.", wer=FIG["prof"], blick=BLICK["portret"]),
         ],
         fragen=[
             ("Что запрети́ли в 1936 году́?", "Was wurde 1936 verboten?", ("Педоло́гию.", "Die Pädologie."),
              [("Матема́тику.", "Die Mathematik.", "Es ging um eine Wissenschaft vom Kind."), ("Жи́вопись.", "Die Malerei.", "Es ging um eine Wissenschaft vom Kind.")]),
             ("Когда́ прошла́ Па́вловская се́ссия?", "Wann fand die Pawlow-Sitzung statt?", ("В 1950 году́.", "1950."),
              [("В 1904 году́.", "1904.", "1904 erhielt Pawlow den Nobelpreis."), ("В 1989 году́.", "1989.", "1989 ging es um die Wiederaufnahme.")]),
             ("О чём исто́рики спо́рят до сих по́р?", "Worüber streiten Historiker bis heute?", ("О ро́ли Снежне́вского.", "Über Sneschnewskis Rolle."),
              [("О том, был ли запре́т 1936 го́да.", "Ob es das Verbot von 1936 gab.", "Der Beschluss ist ein bekanntes Dokument."), ("О том, что зна́ет психиа́трия сего́дня.", "Was die Psychiatrie heute weiß.", "Die heutige Lage ist nicht Thema.")]),
         ], ordnen=[2, 4, 5, 9, 10]),
]


UEBUNGEN = [
    dict(id="psy_s16", titel="Man tat es: запрети́ли", zeichen="🗂️", art="bauen", runde=6,
         regel="<p>Ohne Subjekt, 3. Person Mehrzahl = „man“: <b>запрети́ли, арестова́ли, расстреля́ли, при́няли</b>. Die Person steht im Akkusativ.</p>",
         aufgaben=[
             dict(ru="В 1936 году́ запрети́ли педоло́гию.", de="1936 verbot man die Pädologie.", dazu=["педоло́гия"], erkl="что? Akkusativ: педоло́гию."),
             dict(ru="Учёного арестова́ли в 1935 году́.", de="Den Wissenschaftler verhaftete man 1935.", dazu=["учёный"], erkl="Belebt männlich: Akkusativ = Genitiv: учёного."),
             dict(ru="На се́ссии критикова́ли учёных.", de="Auf der Sitzung kritisierte man Wissenschaftler.", dazu=["учёные"], erkl="Belebte Mehrzahl: Akkusativ = Genitiv: учёных."),
             dict(ru="Их при́няли обра́тно.", de="Man nahm sie wieder auf.", dazu=["они́"], erkl="Akkusativ von они́: их."),
             dict(ru="Исто́рики спо́рят о его́ ро́ли.", de="Historiker streiten über seine Rolle.", dazu=["роль"], erkl="о + Präpositiv: о ро́ли."),
         ]),
]
