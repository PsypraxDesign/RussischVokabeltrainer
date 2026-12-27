"""Kurs A4 «Мышле́ние» (Denken) – Labor. Belege: werkzeuge/psychologie/plan.md, Abschnitt „Kurstexte Labor“."""
# Platzhalter (siehe psy_a2.py): kerze = Kerze · schachtel = Schachtel Reißzwecken · knopka = Reißzwecke · spichki = Streichhölzer · wand = Korkwand
BLICK = dict(kerze="svecha", schachtel="korobka", knopka="knopki", spichki="spichki", wand="stena")
WER = dict(prof="professor", assistent="laborant", studentin="studentka")

DEW = ["Wikipedia de: Kerzenproblem", "https://de.wikipedia.org/wiki/Kerzenproblem"]
ENW = ["Wikipedia en: Candle problem", "https://en.wikipedia.org/wiki/Candle_problem"]

def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d

LEKTIONEN = [
    dict(id="psy_a4", ru="Мышле́ние", de="Das Denken", zeichen="🕯️", thema="Dunckers Kerzenaufgabe: die Schachtel neu sehen", quellen=[DEW, ENW],
         hinweis="Karl Duncker veröffentlichte die Aufgabe 1935. Dass man die Schachtel nur als Behälter sieht, heißt funktionale Gebundenheit (функциона́льная фикси́рованность).",
         szenen=[
             dict(ru="Пе́ред ва́ми свеча́, коро́бка с кно́пками и спи́чки.", de="Vor Ihnen liegen eine Kerze, eine Schachtel mit Reißzwecken und Streichhölzer.", wer=WER["prof"], blick=BLICK["kerze"]),
             dict(ru="Зада́ча: укрепи́те свечу́ на стене́.", de="Die Aufgabe: Befestigen Sie die Kerze an der Wand.", wer=WER["prof"], blick=BLICK["wand"]),
             dict(ru="Воск не до́лжен ка́пать на стол.", de="Das Wachs darf nicht auf den Tisch tropfen.", wer=WER["assistent"]),
             dict(ru="Мо́жет быть, кно́пками сра́зу приколо́ть свечу́?", de="Vielleicht die Kerze gleich mit Reißzwecken anpinnen?", wer=WER["studentin"], blick=BLICK["knopka"]),
             dict(ru="Свеча́ то́лстая. Так не получа́ется.", de="Die Kerze ist dick. So klappt es nicht.", wer=WER["assistent"], blick=BLICK["kerze"]),
             dict(ru="Ду́мают: коро́бка – э́то то́лько коро́бка.", de="Man denkt: Die Schachtel ist nur eine Schachtel.", wer=WER["prof"], blick=BLICK["schachtel"]),
             dict(ru="Но коро́бку мо́жно испо́льзовать как по́лку!", de="Aber man kann die Schachtel als Regal benutzen!", wer=WER["studentin"], blick=BLICK["schachtel"]),
             dict(ru="Вы́сыпьте кно́пки и приколи́те коро́бку к стене́.", de="Schütten Sie die Reißzwecken aus und pinnen Sie die Schachtel an die Wand.", wer=WER["assistent"], blick=BLICK["wand"]),
             dict(ru="Поста́вьте свечу́ в коро́бку и зажги́те её.", de="Stellen Sie die Kerze in die Schachtel und zünden Sie sie an.", wer=WER["assistent"], blick=BLICK["spichki"]),
             dict(ru="Э́то приду́мал психо́лог Карл Ду́нкер.", de="Die Aufgabe hat der Psychologe Karl Duncker erdacht.", wer=WER["prof"]),
             dict(ru="Иногда́ ну́жно посмотре́ть на вещь по-друго́му.", de="Manchmal muss man eine Sache anders ansehen.", wer=WER["prof"]),
         ],
         fragen=[
             ("Что на́до укрепи́ть на стене́?", "Was soll an der Wand befestigt werden?", ("Свечу́.", "Die Kerze."), [("Стол.", "Den Tisch.", "Der Tisch soll gerade sauber bleiben."), ("Спи́чки.", "Die Streichhölzer.", "Mit ihnen zündet man an.")]),
             ("Как реши́ть зада́чу?", "Wie löst man die Aufgabe?", ("Приколо́ть коро́бку и поста́вить в неё свечу́.", "Die Schachtel anpinnen und die Kerze hineinstellen."), [("Приколо́ть свечу́ кно́пками.", "Die Kerze mit Reißzwecken anpinnen.", "Die Kerze ist zu dick."), ("Отда́ть свечу́ дру́гу.", "Die Kerze einem Freund geben.", "Sie soll an der Wand sein.")]),
             ("Почему́ зада́ча тру́дная?", "Warum ist die Aufgabe schwer?", ("Коро́бку ви́дят то́лько как коро́бку.", "Man sieht die Schachtel nur als Schachtel."), [("Нет спи́чек.", "Es gibt keine Streichhölzer.", "Die liegen auf dem Tisch."), ("Свеча́ сли́шком ма́ленькая.", "Die Kerze ist zu klein.", "Sie ist dick, das ist das Hindernis beim Anpinnen.")]),
             ("Кто приду́мал зада́чу?", "Wer hat die Aufgabe erdacht?", ("Ду́нкер.", "Duncker."), [("Па́влов.", "Pawlow.", "Pawlow forschte an Reflexen."), ("Э́ббингауз.", "Ebbinghaus.", "Ebbinghaus untersuchte das Gedächtnis.")]),
         ], ordnen=[2, 4, 7, 8, 9]),
]

REGEL = ("<p><b>Instrumental – womit? als was?</b> приколо́ть <b>кно́пками</b>, коро́бка с <b>кно́пками</b> (с + Instrumental). "
         "<b>как по́лку</b> – „als Regal“: wie ein Vergleich im selben Fall wie das Objekt.</p>")

UEBUNGEN = [
    dict(id="a4_womit", titel="Womit und wohin?", zeichen="🕯️", art="luecke", regel=REGEL, runde=5, aufgaben=[
        _l("Коро́бка с … стои́т на столе́.", "Die Schachtel mit Reißzwecken steht auf dem Tisch.", "кно́пками", "с + Instrumental Mehrzahl: -ами.", ("кно́пки", "die Reißzwecken", "Nach с (mit) steht der Instrumental."), ("кно́пок", "der Reißzwecken", "Genitiv.")),
        _l("Мы прика́лываем коро́бку …", "Wir pinnen die Schachtel mit einer Reißzwecke an.", "кно́пкой", "Womit? Instrumental ohne Präposition: кно́пка → кно́пкой.", ("кно́пка", "die Reißzwecke", "Grundform."), ("кно́пку", "die Reißzwecke (Akk.)", "Akkusativ.")),
        _l("Поста́вьте свечу́ в ….", "Stellen Sie die Kerze in die Schachtel.", "коро́бку", "Wohin? в + Akkusativ: коро́бку.", ("коро́бке", "in der Schachtel", "Präpositiv: wo?"), ("коро́бка", "die Schachtel", "Grundform.")),
        _l("Свеча́ стои́т в ….", "Die Kerze steht in der Schachtel.", "коро́бке", "Wo? в + Präpositiv: коро́бке.", ("коро́бку", "in die Schachtel", "Akkusativ: wohin?"), ("коро́бкой", "mit der Schachtel", "Instrumental.")),
        _l("Мо́жно … коро́бку как по́лку.", "Man kann die Schachtel als Regal benutzen.", "испо́льзовать", "Nach мо́жно der Infinitiv.", ("испо́льзует", "er benutzt", "Nach мо́жно steht kein konjugiertes Verb."), ("испо́льзовали", "sie benutzten", "Vergangenheit.")),
    ]),
]
