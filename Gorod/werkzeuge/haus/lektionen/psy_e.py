"""Kurs E: Persönlichkeitspsychologie (Seminarraum). Belege: psychologie/plan.md, Nachträge (Fünf-Faktoren-Modell; Teplow und Nebylizyn, БРЭ)."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(doska="doska", kniga="kniga", portret="plakat")

QUELLEN = [["Psychology Today: Big 5", "https://www.psychologytoday.com/us/basics/big-5-personality-traits"],
           ["БРЭ: Теплов", "https://bigenc.ru/c/teplov-boris-mikhailovich-177135"],
           ["en.wikipedia: Nebylitsyn", "https://en.wikipedia.org/wiki/Vladimir_Nebylitsyn"]]

LEKTIONEN = [
    dict(id="psy_e", ru="Все лю́ди ра́зные", de="Alle Menschen sind verschieden", zeichen="🎭",
         thema="Fünf große Eigenschaften – und eine russische Spur zum Nervensystem", quellen=QUELLEN,
         szenen=[
             dict(ru="Все лю́ди ра́зные, и э́то норма́льно.", de="Alle Menschen sind verschieden, und das ist normal.", wer=FIG["prof"]),
             dict(ru="Оди́н споко́йный, а друго́й трево́жный.", de="Der eine ist ruhig, der andere ängstlich.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Психо́логи опи́сывают э́ти черты́.", de="Psychologen beschreiben diese Eigenschaften.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Изве́стная моде́ль называ́ется «Больша́я пятёрка».", de="Ein bekanntes Modell heißt „Big Five“.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="В ней пять черт: наприме́р, откры́тость о́пыту и добросо́вестность.", de="Es umfasst fünf Merkmale, zum Beispiel Offenheit für Erfahrung und Gewissenhaftigkeit.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Ещё экстраве́рсия, доброжела́тельность и невроти́зм.", de="Außerdem Extraversion, Verträglichkeit und Neurotizismus.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Зна́чит, челове́к ли́бо общи́тельный, ли́бо нет?", de="Dann ist man also entweder gesellig oder nicht?", wer=FIG["stud"]),
             dict(ru="Нет. Ка́ждая черта́ – э́то шкала́, а не коро́бка.", de="Nein. Jedes Merkmal ist eine Skala, keine Schublade.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="В Москве́ Бори́с Тепло́в изуча́л сво́йства не́рвной систе́мы.", de="In Moskau erforschte Boris Teplow Eigenschaften des Nervensystems.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Его́ ученики́, наприме́р Небыли́цын, продолжа́ли э́ту рабо́ту.", de="Seine Schüler, zum Beispiel Nebylizyn, führten diese Arbeit fort.", wer=FIG["prof"], blick=BLICK["portret"]),
         ],
         fragen=[
             ("Ско́лько черт в «Большо́й пятёрке»?", "Wie viele Merkmale hat das Modell?", ("Пять.", "Fünf."),
              [("Две.", "Zwei.", "Der Name sagt „пятёрка“."), ("Де́сять.", "Zehn.", "Der Name sagt „пятёрка“.")]),
             ("Что тако́е ка́ждая черта́?", "Was ist jedes Merkmal?", ("Шкала́.", "Eine Skala."),
              [("Коро́бка.", "Eine Schublade.", "Genau das soll es nicht sein."), ("Боле́знь.", "Eine Krankheit.", "Unterschiede sind normal.")]),
             ("Что изуча́л Тепло́в?", "Was erforschte Teplow?", ("Сво́йства не́рвной систе́мы.", "Eigenschaften des Nervensystems."),
              [("Па́мять у марты́шек.", "Das Gedächtnis von Affen.", "Davon ist nicht die Rede."), ("Морски́х сви́нок.", "Meerschweinchen.", "Davon ist nicht die Rede.")]),
         ], ordnen=[1, 2, 4, 8, 9]),
]


UEBUNGEN = [
    dict(id="psy_e", titel="Wie ist er?", zeichen="🙂", art="paare", runde=4,
         regel="<p>Adjektive: <b>споко́йный</b> (ruhig), <b>трево́жный</b> (ängstlich), <b>общи́тельный</b> (gesellig). Kurzform nur im Prädikat: он <b>споко́ен</b>.</p>",
         aufgaben=[
             dict(titel="Eigenschaften", paare=[["споко́йный", "ruhig"], ["трево́жный", "ängstlich"], ["общи́тельный", "gesellig"], ["аккура́тный", "ordentlich"], ["открове́нный", "offenherzig"]]),
             dict(titel="Die Begriffe", paare=[["черта́", "Merkmal"], ["хара́ктер", "Charakter"], ["темпера́мент", "Temperament"], ["ли́чность", "Persönlichkeit"], ["шкала́", "Skala"]]),
         ]),
]
