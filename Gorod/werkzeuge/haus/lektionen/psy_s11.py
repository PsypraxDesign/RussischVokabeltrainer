"""Spezialkurs S11 «Никола́й Бернште́йн» (Bewegungsphysiologie) – Labor. Belege: werkzeuge/psychologie/plan.md, Abschnitt „Kurstexte Labor“."""
# Platzhalter (siehe psy_a2.py): portraet = gemaltes Porträt · hammer = Hammer und Meißel · kino = Zyklogramm (Lichtspur) · medaille = Medaille · ball = Ball
BLICK = dict(portraet="portret", hammer="molotok", kino="kamera", medaille="medal", ball="myach")
WER = dict(prof="professor", assistent="laborant", studentin="studentka")

RUW = ["Wikipedia ru: Бернштейн, Николай Александрович", "https://ru.wikipedia.org/wiki/Бернштейн,_Николай_Александрович"]
ENW = ["Wikipedia en: Nikolai Bernstein", "https://en.wikipedia.org/wiki/Nikolai_Bernstein"]
MSU = ["Еськов u. a., Вестник МГУ 2017", "https://msupsyj.ru/pdf/vestnik_2017_3/vestnik_2017-3_2_Eskov.pdf"]

def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d

LEKTIONEN = [
    dict(id="psy_s11", ru="Никола́й Бернште́йн", de="Nikolai Bernstein", zeichen="🔨", thema="Kein Bewegen ist wie das andere: die Physiologie der Aktivität", quellen=[RUW, ENW, MSU],
         hinweis="Bernstein widersprach dem reinen Reflexmodell; Vertreter der Pawlow-Schule kritisierten ihn. Seine Formel: Üben ist „Wiederholen ohne Wiederholung“.",
         szenen=[
             dict(ru="Никола́й Бернште́йн роди́лся в Москве́ в 1896 году́.", de="Nikolai Bernstein wurde 1896 in Moskau geboren.", wer=WER["prof"], blick=BLICK["portraet"]),
             dict(ru="Он изуча́л, как дви́гается челове́к.", de="Er erforschte, wie sich der Mensch bewegt.", wer=WER["prof"]),
             dict(ru="В 1920-х года́х он рабо́тал в Институ́те труда́.", de="In den 1920er Jahren arbeitete er im Institut für Arbeit.", wer=WER["assistent"]),
             dict(ru="Там изуча́ли уда́ры молотко́м по зуби́лу.", de="Dort untersuchte man Hammerschläge auf den Meißel.", wer=WER["assistent"], blick=BLICK["hammer"]),
             dict(ru="Специа́льная ка́мера пока́зывала путь руки́.", de="Eine besondere Kamera zeigte den Weg der Hand.", wer=WER["assistent"], blick=BLICK["kino"]),
             dict(ru="Ка́ждый уда́р был немно́го други́м.", de="Jeder Schlag war etwas anders.", wer=WER["studentin"], blick=BLICK["hammer"]),
             dict(ru="Но цель остава́лась той же: попа́сть по зуби́лу.", de="Aber das Ziel blieb dasselbe: den Meißel treffen.", wer=WER["prof"]),
             dict(ru="Бернште́йн сказа́л: э́то «повторе́ние без повторе́ния».", de="Bernstein sagte: Das ist „Wiederholen ohne Wiederholung“.", wer=WER["prof"], blick=BLICK["kino"]),
             dict(ru="Мозг не про́сто отвеча́ет на сигна́л, он стро́ит движе́ние.", de="Das Gehirn antwortet nicht bloß auf ein Signal, es baut die Bewegung auf.", wer=WER["prof"]),
             dict(ru="В 1948 году́ он получи́л Ста́линскую пре́мию.", de="1948 erhielt er den Stalinpreis.", wer=WER["prof"], blick=BLICK["medaille"]),
             dict(ru="Последова́тели Па́влова с ним спо́рили.", de="Anhänger Pawlows stritten mit ihm.", wer=WER["studentin"]),
         ],
         fragen=[
             ("Что изуча́л Бернште́йн?", "Was erforschte Bernstein?", ("Движе́ния челове́ка.", "Die Bewegungen des Menschen."), [("Слюну́ соба́ки.", "Den Speichel des Hundes.", "Das war Pawlows Gebiet."), ("Забыва́ние сло́гов.", "Das Vergessen von Silben.", "Das untersuchte Ebbinghaus.")]),
             ("Что бы́ло одина́ковым в уда́рах?", "Was war bei den Schlägen gleich?", ("Цель.", "Das Ziel."), [("Путь руки́.", "Der Weg der Hand.", "Der Weg war jedes Mal etwas anders."), ("Молото́к и ничего́ бо́льше.", "Nur der Hammer.", "Gefragt ist nach dem, was die Bewegung zusammenhält.")]),
             ("Что зна́чит «повторе́ние без повторе́ния»?", "Was bedeutet „Wiederholen ohne Wiederholung“?", ("Ка́ждый раз движе́ние немно́го друго́е.", "Jedes Mal ist die Bewegung etwas anders."), [("Ничего́ не на́до повторя́ть.", "Man muss nichts wiederholen.", "Üben bleibt nötig."), ("Ка́ждое движе́ние то́чно то же.", "Jede Bewegung ist genau gleich.", "Das Gegenteil ist gemeint.")]),
             ("Кто с ним спо́рил?", "Wer stritt mit ihm?", ("Последова́тели Па́влова.", "Anhänger Pawlows."), [("Его́ де́ти.", "Seine Kinder.", "Es war ein wissenschaftlicher Streit."), ("Все психо́логи.", "Alle Psychologen.", "Nicht alle widersprachen ihm.")]),
         ], ordnen=[1, 3, 4, 6, 8]),
]

REGEL = ("<p><b>Instrumental:</b> womit? молотко́м. <b>по</b> + Dativ: по зуби́лу (auf den Meißel). "
         "<b>быть, станови́ться, остава́ться</b> + Instrumental: был други́м.</p>")

UEBUNGEN = [
    dict(id="s11_hand", titel="Hammer und Meißel", zeichen="🔨", art="luecke", regel=REGEL, runde=5, aufgaben=[
        _l("Он бьёт … по зуби́лу.", "Er schlägt mit dem Hammer auf den Meißel.", "молотко́м", "Womit? Instrumental.", ("молото́к", "der Hammer", "Grundform."), ("молотку́", "dem Hammer", "Dativ.")),
        _l("Он бьёт молотко́м по ….", "Er schlägt mit dem Hammer auf den Meißel.", "зуби́лу", "по + Dativ: зуби́лу.", ("зуби́ло", "der Meißel", "Nominativ/Akkusativ."), ("зуби́лом", "mit dem Meißel", "Instrumental.")),
        _l("Ка́ждый уда́р был ….", "Jeder Schlag war anders.", "други́м", "быть + Instrumental: други́м.", ("друго́й", "anders", "Nach был steht hier der Instrumental."), ("друго́му", "dem anderen", "Dativ.")),
        _l("Цель остава́лась ….", "Das Ziel blieb dasselbe.", "той же", "остава́ться + Instrumental: та же → той же.", ("та же", "dieselbe", "Nominativ; hier Instrumental."), ("ту же", "dieselbe (Akk.)", "Akkusativ.")),
        _l("Ка́мера пока́зывала путь ….", "Die Kamera zeigte den Weg der Hand.", "руки́", "Wessen Weg? Genitiv: рука́ → руки́.", ("рука́", "die Hand", "Nominativ."), ("ру́ку", "die Hand (Akk.)", "Akkusativ.")),
    ]),
]
