"""Kurs D «Социа́льная психоло́гия» – Labor. Belege: werkzeuge/psychologie/plan.md, Abschnitt „Kurstexte Labor“."""
# Platzhalter (siehe psy_a2.py): linien = Linienkarten · stuhlkreis = Stühle in Reihe · hand = erhobene Hand/Zahlenschild · tuer = Tür
BLICK = dict(linien="linii", stuhlkreis="stul", hand="stul", tuer="dver")
WER = dict(prof="professor", assistent="laborant", studentin="studentka")

DEW = ["Wikipedia de: Konformitätsexperiment von Asch", "https://de.wikipedia.org/wiki/Konformitätsexperiment_von_Asch"]
ENW = ["Wikipedia en: Asch conformity experiments", "https://en.wikipedia.org/wiki/Asch_conformity_experiments"]

def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d

LEKTIONEN = [
    dict(id="psy_d", ru="Мне́ние большинства́", de="Die Meinung der Mehrheit", zeichen="👥", thema="Solomon Aschs Versuch mit den Linien", quellen=[DEW, ENW],
         hinweis="Die Zahlen: In etwa einem Drittel (37 %) der manipulierten Durchgänge folgten die Versuchspersonen der falschen Mehrheit; etwa ein Viertel folgte ihr nie. Alle Teilnehmenden im klassischen Versuch waren männliche Studenten.",
         szenen=[
             dict(ru="Вот ли́ния. Кака́я из трёх ли́ний тако́й же длины́?", de="Hier ist eine Linie. Welche der drei Linien ist genauso lang?", wer=WER["prof"], blick=BLICK["linien"]),
             dict(ru="Отве́т очеви́ден.", de="Die Antwort ist offensichtlich.", wer=WER["prof"], blick=BLICK["linien"]),
             dict(ru="В 1951 году́ Соломо́н Эш опубликова́л э́тот о́пыт.", de="1951 veröffentlichte Solomon Asch diesen Versuch.", wer=WER["assistent"]),
             dict(ru="В гру́ппе то́лько оди́н настоя́щий испыту́емый.", de="In der Gruppe gibt es nur eine echte Versuchsperson.", wer=WER["assistent"], blick=BLICK["stuhlkreis"]),
             dict(ru="Остальны́е – помо́щники эксперимента́тора.", de="Die übrigen sind Helfer des Versuchsleiters.", wer=WER["assistent"]),
             dict(ru="Иногда́ все они́ называ́ют непра́вильный отве́т.", de="Manchmal nennen sie alle die falsche Antwort.", wer=WER["assistent"], blick=BLICK["hand"]),
             dict(ru="Испыту́емый ви́дит пра́вду, но сомнева́ется.", de="Die Versuchsperson sieht die Wahrheit, zweifelt aber.", wer=WER["studentin"]),
             dict(ru="Приме́рно в тре́ти слу́чаев он соглаша́лся с гру́ппой.", de="In etwa einem Drittel der Fälle stimmte sie der Gruppe zu.", wer=WER["prof"], blick=BLICK["stuhlkreis"]),
             dict(ru="Приме́рно ка́ждый четвёртый не уступи́л ни ра́зу.", de="Etwa jeder Vierte gab kein einziges Mal nach.", wer=WER["prof"]),
             dict(ru="Мне́ние большинства́ влия́ет на нас, но не на всех одина́ково.", de="Die Meinung der Mehrheit beeinflusst uns, aber nicht alle gleich.", wer=WER["prof"]),
         ],
         fragen=[
             ("Кто настоя́щий испыту́емый?", "Wer ist die echte Versuchsperson?", ("То́лько оди́н челове́к.", "Nur ein Mensch."), [("Все в гру́ппе.", "Alle in der Gruppe.", "Die anderen sind Helfer."), ("Эксперимента́тор.", "Der Versuchsleiter.", "Er leitet den Versuch nur.")]),
             ("Что де́лают помо́щники?", "Was tun die Helfer?", ("Иногда́ называ́ют непра́вильный отве́т.", "Sie nennen manchmal eine falsche Antwort."), [("Всегда́ говоря́т пра́вду.", "Sie sagen immer die Wahrheit.", "Dann gäbe es keinen Druck."), ("Молча́т.", "Sie schweigen.", "Sie antworten laut vor der Versuchsperson.")]),
             ("Как ча́сто испыту́емые соглаша́лись с гру́ппой?", "Wie oft stimmten die Versuchspersonen der Gruppe zu?", ("Приме́рно в тре́ти слу́чаев.", "In etwa einem Drittel der Fälle."), [("Всегда́.", "Immer.", "Viele blieben oft bei ihrer Wahrnehmung."), ("Никогда́.", "Nie.", "Der Druck wirkte durchaus.")]),
             ("Что э́тот о́пыт пока́зывает?", "Was zeigt dieser Versuch?", ("Большинство́ влия́ет на нас.", "Die Mehrheit beeinflusst uns."), [("Глаза́ нас всегда́ обма́нывают.", "Die Augen täuschen uns immer.", "Allein sah man die Linien fast immer richtig."), ("Гру́ппы всегда́ пра́вы.", "Gruppen haben immer recht.", "Hier irrte die Gruppe absichtlich.")]),
         ], ordnen=[3, 4, 6, 7, 8]),
]

REGEL = ("<p><b>согла́сен, согла́сна с + Instrumental:</b> Я согла́сен <b>с гру́ппой</b>. <b>влия́ть на + Akkusativ:</b> влия́ет <b>на нас</b>.</p>")

UEBUNGEN = [
    dict(id="d_gruppe", titel="Zustimmen und beeinflussen", zeichen="👥", art="luecke", regel=REGEL, runde=5, aufgaben=[
        _l("Я согла́сен с ….", "Ich bin mit der Gruppe einverstanden.", "гру́ппой", "с + Instrumental: гру́ппа → гру́ппой.", ("гру́ппа", "die Gruppe", "Grundform."), ("гру́ппу", "die Gruppe (Akk.)", "с verlangt hier den Instrumental.")),
        _l("Мне́ние влия́ет на ….", "Die Meinung beeinflusst uns.", "нас", "на + Akkusativ: мы → нас.", ("мы", "wir", "Nominativ."), ("на́ми", "mit uns", "Instrumental.")),
        _l("Она́ согла́сна с ….", "Sie ist mit dem Nachbarn einverstanden.", "сосе́дом", "с + Instrumental: сосе́д → сосе́дом.", ("сосе́да", "des Nachbarn", "Genitiv/Akkusativ."), ("сосе́ду", "dem Nachbarn", "Dativ.")),
        _l("Он … в отве́те.", "Er zweifelt an der Antwort.", "сомнева́ется", "Zu он gehört die Endung -ется.", ("сомнева́юсь", "ich zweifle", "Zu я."), ("сомнева́ются", "sie zweifeln", "Zu они́.")),
        _l("Э́ти ли́нии одина́ковой ….", "Diese Linien sind gleich lang (von gleicher Länge).", "длины́", "Wessen/welcher Art? Genitiv: длина́ → длины́.", ("длина́", "die Länge", "Grundform."), ("длину́", "die Länge (Akk.)", "Akkusativ.")),
    ]),
]
