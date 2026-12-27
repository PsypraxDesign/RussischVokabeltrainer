"""Kurs A2 «Па́мять» (Gedächtnis) – Labor. Belege: werkzeuge/psychologie/plan.md, Entwurf entwurf_a2_gedaechtnis.md."""
# Platzhalter bis kinder-arbeitszimmer die Ids aus haus/psikhlab.py nennt (None = kein Blick bzw. keine Figur):
#   BLICK teller = leerer Teller/Uhr · karten = Silbenkarten · spiegel = Spiegel · uhr = Stoppuhr · sanduhr = Sanduhren · kurve = Vergessenskurve
#   WER   prof = Professorin · assistent = Laborassistent · studentin = Studentin
BLICK = dict(teller="tarelka", karten="kartochki", spiegel="zerkalo", uhr="sekundomer", sanduhr="pesochnye", kurve="doska")
WER = dict(prof="professor", assistent="laborant", studentin="studentka")

EBB = ["Ebbinghaus, Memory, Kap. 7", "https://psychclassics.yorku.ca/Ebbinghaus/memory7.htm"]
MURRE = ["Murre / Dros 2015, PLOS ONE", "https://doi.org/10.1371/journal.pone.0120644"]
def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


LEKTIONEN = [
    dict(id="psy_a2", ru="Па́мять", de="Das Gedächtnis", zeichen="🧠", thema="Ebbinghaus: Wie schnell vergessen wir?", quellen=[EBB, MURRE],
         hinweis="Ebbinghaus war selbst seine Versuchsperson. Die Wiederholung von 2015 hatte ebenfalls nur eine Versuchsperson – Zahlen nicht verallgemeinern.",
         szenen=[
             dict(ru="Что вы вчера́ е́ли на у́жин?", de="Was haben Sie gestern zu Abend gegessen?", wer=WER["prof"], blick=BLICK["teller"]),
             dict(ru="А три неде́ли наза́д? Тру́дно вспо́мнить!", de="Und vor drei Wochen? Schwer, sich zu erinnern!", wer=WER["prof"]),
             dict(ru="Ге́рман Э́ббингауз реши́л изме́рить па́мять.", de="Hermann Ebbinghaus beschloss, das Gedächtnis zu messen.", wer=WER["prof"]),
             dict(ru="Он учи́л спи́ски бессмы́сленных сло́гов.", de="Er lernte Listen sinnloser Silben.", wer=WER["assistent"], blick=BLICK["karten"]),
             dict(ru="Испыту́емым был он сам.", de="Die Versuchsperson war er selbst.", wer=WER["assistent"], blick=BLICK["spiegel"]),
             dict(ru="Пото́м он ждал и сно́ва учи́л тот же спи́сок.", de="Dann wartete er und lernte dieselbe Liste noch einmal.", wer=WER["assistent"], blick=BLICK["uhr"]),
             dict(ru="Во второ́й раз ну́жно ме́ньше вре́мени.", de="Beim zweiten Mal braucht man weniger Zeit.", wer=WER["studentin"], blick=BLICK["sanduhr"]),
             dict(ru="Че́рез су́тки сбереже́ние бы́ло о́коло тре́ти.", de="Nach einem Tag betrug die Ersparnis etwa ein Drittel.", wer=WER["prof"]),
             dict(ru="Снача́ла мы забыва́ем бы́стро, пото́м ме́дленнее.", de="Zuerst vergessen wir schnell, dann langsamer.", wer=WER["prof"], blick=BLICK["kurve"]),
             dict(ru="В 2015 году́ о́пыт повтори́ли, и результа́т был похо́жим.", de="2015 wurde der Versuch wiederholt, das Ergebnis war ähnlich.", wer=WER["assistent"], blick=BLICK["kurve"]),
             dict(ru="Тепе́рь ва́ша о́чередь: запо́мните шесть сло́гов.", de="Jetzt sind Sie dran: Merken Sie sich sechs Silben.", wer=WER["prof"], blick=BLICK["karten"]),
         ],
         fragen=[
             ("Что учи́л Э́ббингауз?", "Was lernte Ebbinghaus?", ("Спи́ски бессмы́сленных сло́гов.", "Listen sinnloser Silben."), [("Стихи́.", "Gedichte.", "Sinnvoller Stoff hätte Vorwissen ins Spiel gebracht; er wählte Silben ohne Bedeutung."), ("Имена́ люде́й.", "Namen von Menschen.", "Auch Namen wecken Assoziationen. Es waren Silben.")]),
             ("Кто был испыту́емым?", "Wer war die Versuchsperson?", ("Он сам.", "Er selbst."), [("Студе́нты.", "Studenten.", "Er untersuchte sich selbst."), ("Его́ де́ти.", "Seine Kinder.", "Hör den fünften Satz noch einmal.")]),
             ("Как мы забыва́ем?", "Wie vergessen wir?", ("Снача́ла бы́стро, пото́м ме́дленнее.", "Zuerst schnell, dann langsamer."), [("Всегда́ одина́ково.", "Immer gleich schnell.", "Die Kurve ist am Anfang steil und wird dann flacher."), ("Снача́ла ме́дленно, пото́м бы́стро.", "Zuerst langsam, dann schnell.", "Genau umgekehrt: Der größte Verlust kommt früh.")]),
             ("Когда́ ну́жно ме́ньше вре́мени?", "Wann braucht man weniger Zeit?", ("Во второ́й раз.", "Beim zweiten Mal."), [("В пе́рвый раз.", "Beim ersten Mal.", "Beim ersten Mal ist alles neu."), ("Никогда́.", "Nie.", "Die Ersparnis ist gerade der Kern des Versuchs.")]),
         ], ordnen=[3, 4, 6, 7, 9]),
]

REGEL = ("<p><b>Aspekt:</b> <b>запомина́ть, забыва́ть, повторя́ть</b> – immer wieder oder als Vorgang (unvollendet). "
         "<b>запо́мнить, забы́ть, повтори́ть</b> – einmal mit Ergebnis (vollendet).</p>")

UEBUNGEN = [
    dict(id="a2_aspekt", titel="Behalten und vergessen", zeichen="🧠", art="luecke", regel=REGEL, runde=6, aufgaben=[
        _l("Вчера́ я … все шесть сло́гов.", "Gestern habe ich mir alle sechs Silben gemerkt.", "запо́мнил", "Einmal, mit Ergebnis: vollendet запо́мнить.", ("запомина́л", "war dabei, sich einzuprägen", "Unvollendet: nur der Vorgang, kein Ergebnis."), ("запомина́ю", "ich präge mir ein", "Präsens passt nicht zu вчера́.")),
        _l("Мы ча́сто … имена́.", "Wir vergessen oft Namen.", "забыва́ем", "ча́сто – immer wieder: unvollendet забыва́ть.", ("забу́дем", "wir werden vergessen", "Vollendet, Zukunft – ча́сто verlangt hier die Wiederholung."), ("забы́ли", "wir haben vergessen", "Vergangenheit und einmalig; ча́сто beschreibt Gewohntes.")),
        _l("Что́бы не забы́ть, ну́жно … мно́го раз.", "Um nicht zu vergessen, muss man viele Male wiederholen.", "повторя́ть", "мно́го раз – unvollendet повторя́ть.", ("повтори́ть", "einmal wiederholen", "Vollendet: nur ein Mal."), ("повторя́ет", "er wiederholt", "Nach ну́жно steht der Infinitiv.")),
        _l("… э́тот спи́сок, пожа́луйста!", "Merken Sie sich bitte diese Liste!", "Запо́мните", "Aufforderung zu einem einmaligen Ergebnis: vollendet, Imperativ Mehrzahl/Sie.", ("Запомина́л", "merkte sich ein", "Das ist Vergangenheit, keine Aufforderung."), ("Запо́мнить", "sich merken", "Infinitiv; höflich bittet man mit dem Imperativ.")),
    ]),
]
