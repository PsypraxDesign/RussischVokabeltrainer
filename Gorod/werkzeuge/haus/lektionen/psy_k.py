"""Kurs K: Geschichte der Psychologie (Galerie). Belege: psychologie/plan.md [15], [16], [31], [43] sowie Stanford Encyclopedia (Wundt)
und psyjournals.ru (Tschelpanows Institut)."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(vremya="lenta", vundt="lenta", chelpanov="p_chelpanov", kniga="kniga", polka="polka")

QUELLEN = [["Stanford Encyclopedia of Philosophy: Wundt", "https://plato.stanford.edu/entries/wilhelm-wundt/"],
           ["Wikipedia de: Wilhelm Wundt", "https://de.wikipedia.org/wiki/Wilhelm_Wundt"],
           ["Wikipedia ru: Челпанов", "https://ru.wikipedia.org/wiki/Челпанов,_Георгий_Иванович"],
           ["psyjournals.ru: Psychologisches Institut (2012)", "https://psyjournals.ru:443/journals/bppe/archive/2012_n4/bppe_2012_n4_pirao.pdf"],
           ["Wikipedia de: Hermann Ebbinghaus", "https://de.wikipedia.org/wiki/Hermann_Ebbinghaus"],
           ["Wikipedia ru: Факультет психологии МГУ", "https://ru.wikipedia.org/wiki/Факультет_психологии_МГУ"]]

LEKTIONEN = [
    dict(id="psy_k", ru="От души́ к лаборато́рии", de="Von der Seele zum Labor", zeichen="🕰️",
         thema="Wie die Psychologie eine eigene Wissenschaft wurde", quellen=QUELLEN,
         szenen=[
             dict(ru="О душе́ лю́ди ду́мали уже́ о́чень давно́.", de="Über die Seele haben die Menschen schon sehr lange nachgedacht.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="Наприме́р, гре́ческий фило́соф Аристо́тель написа́л кни́гу «О душе́».", de="Der griechische Philosoph Aristoteles zum Beispiel schrieb das Buch „Über die Seele“.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Но нау́кой с лаборато́рией психоло́гия ста́ла по́зже.", de="Aber eine Wissenschaft mit eigenem Labor wurde die Psychologie erst später.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="В 1879 году́ Вильге́льм Вундт откры́л в Ле́йпциге лаборато́рию.", de="1879 eröffnete Wilhelm Wundt in Leipzig ein Labor.", wer=FIG["prof"], blick=BLICK["vundt"]),
             dict(ru="Там изуча́ли созна́ние в о́пытах.", de="Dort erforschte man das Bewusstsein in Versuchen.", wer=FIG["prof"], blick=BLICK["vundt"]),
             dict(ru="А Ге́рман Э́ббингауз изуча́л па́мять на са́мом себе́.", de="Und Hermann Ebbinghaus erforschte das Gedächtnis an sich selbst.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="А в Росси́и?", de="Und in Russland?", wer=FIG["stud"]),
             dict(ru="В Москве́ Гео́ргий Челпа́нов со́здал Психологи́ческий институ́т.", de="In Moskau gründete Georgi Tschelpanow das Psychologische Institut.", wer=FIG["prof"], blick=BLICK["chelpanov"]),
             dict(ru="Заня́тия там начали́сь в 1912 году́, а торже́ственное откры́тие бы́ло в 1914 году́.", de="Der Unterricht begann dort 1912, die feierliche Eröffnung war 1914.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="Зна́чит, у институ́та два дня рожде́ния?", de="Dann hat das Institut also zwei Geburtstage?", wer=FIG["stud"]),
             dict(ru="Мо́жно сказа́ть и так.", de="Das kann man so sagen.", wer=FIG["prof"]),
             dict(ru="А в 1966 году́ в МГУ появи́лся психологи́ческий факульте́т.", de="Und 1966 entstand an der MGU eine Fakultät für Psychologie.", wer=FIG["prof"], blick=BLICK["vremya"]),
         ],
         fragen=[
             ("Где Вундт откры́л лаборато́рию?", "Wo eröffnete Wundt sein Labor?", ("В Ле́йпциге.", "In Leipzig."),
              [("В Москве́.", "In Moskau.", "In Moskau entstand später Tschelpanows Institut."), ("В Берли́не.", "In Berlin.", "Hör noch einmal den Satz über Wundt.")]),
             ("Что изуча́л Э́ббингауз?", "Was erforschte Ebbinghaus?", ("Па́мять.", "Das Gedächtnis."),
              [("Мышле́ние живо́тных.", "Das Denken der Tiere.", "Er untersuchte sich selbst."), ("Сон.", "Den Schlaf.", "Davon ist nicht die Rede.")]),
             ("Кто со́здал Психологи́ческий институ́т в Москве́?", "Wer gründete das Psychologische Institut in Moskau?", ("Челпа́нов.", "Tschelpanow."),
              [("Вундт.", "Wundt.", "Wundt arbeitete in Leipzig."), ("Аристо́тель.", "Aristoteles.", "Er lebte vor mehr als zweitausend Jahren.")]),
         ], ordnen=[2, 4, 8, 9, 12]),
]


def _l(text, de, richtig, erkl, *falsch):
    return dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])


UEBUNGEN = [
    dict(id="psy_k", titel="Wann war das?", zeichen="📅", art="luecke", runde=6,
         regel="<p><b>Wann? В како́м году́?</b> в + Präpositiv: в … <b>году́</b>. Ganze Jahreszahl: ты́сяча восемьсо́т се́мьдесят <b>девя́том</b> – nur das letzte Wort wird gebeugt.</p>",
         aufgaben=[
             _l("В 1879 … Вундт откры́л лаборато́рию.", "1879 eröffnete Wundt ein Labor.", "году́", "в + Präpositiv mit der Sonderendung -у́: в году́.",
                ("год", "das Jahr", "Nach в (wann?) steht der Präpositiv: в году́."), ("го́да", "des Jahres", "Genitiv steht bei einem Datum: 1 сентября́ 1879 го́да.")),
             _l("Вундт откры́л лаборато́рию в ….", "Wundt eröffnete das Labor in Leipzig.", "Ле́йпциге", "в + Präpositiv, denn wo?",
                ("Ле́йпциг", "Leipzig", "Wo? Präpositiv."), ("Ле́йпцига", "Leipzigs", "Das ist der Genitiv.")),
             _l("Психоло́гия ста́ла ….", "Die Psychologie wurde eine Wissenschaft.", "нау́кой", "стать + Instrumental: нау́ка → нау́кой.",
                ("нау́ка", "die Wissenschaft", "Nach стать steht der Instrumental."), ("нау́ку", "die Wissenschaft (Akk.)", "стать verlangt keinen Akkusativ.")),
             _l("Э́ббингауз изуча́л ….", "Ebbinghaus erforschte das Gedächtnis.", "па́мять", "изуча́ть что? Akkusativ; па́мять ist weiblich auf -ь und bleibt gleich.",
                ("па́мяти", "dem Gedächtnis", "Das ist Genitiv oder Dativ. Gefragt ist: was?"), ("па́мятью", "mit dem Gedächtnis", "Instrumental passt nach изуча́л nicht.")),
             _l("Заня́тия начали́сь в 1912 ….", "Der Unterricht begann 1912.", "году́", "Im Jahr … heißt в … году́ (Präpositiv auf -у́).",
                ("лет", "Jahre", "лет zählt eine Dauer (пять лет), nennt aber keinen Zeitpunkt."), ("год", "Jahr", "Nach в (wann?) heißt es году́.")),
             _l("Они́ ду́мали о ….", "Sie dachten über die Seele nach.", "душе́", "ду́мать о чём? Präpositiv: душа́ → о душе́.",
                ("душа́", "die Seele", "Nach о steht der Präpositiv."), ("ду́шу", "die Seele (Akk.)", "о + Akkusativ bedeutet „an etwas stoßen“, nicht „über“.")),
         ]),
]
