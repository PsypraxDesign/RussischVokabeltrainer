"""Spezialkurs S2 «Ива́н Па́влов» – Labor. Belege: werkzeuge/psychologie/plan.md, Entwurf entwurf_s2_pawlow.md."""
# Platzhalter (siehe psy_a2.py): portraet = gemaltes Porträt Pawlows · buch = Buch Setschenows · medaille = Medaille · metronom = Metronom · brief = Briefabschrift in der Vitrine · stadt = Bild Leningrad
BLICK = dict(portraet="portret", buch="knigi", medaille="medal", metronom="metronom", brief="pismo", stadt="kartina")
WER = dict(prof="professor", assistent="laborant", studentin="studentka")

NOB = ["nobelprize.org, Biografie", "https://www.nobelprize.org/prizes/medicine/1904/pavlov/biographical/"]
WIKI = ["Wikipedia ru: Павлов, Иван Петрович", "https://ru.wikipedia.org/wiki/Павлов,_Иван_Петрович"]
BRIEF = ["Эхо: Archivfassung des Briefs", "https://echofm.online/documents/pod-vashim-kosvennym-vliyaniem-fashizm-postepenno-ohvatit-ves-kulturnyj-mir-podlinnik-pisma-akademika-ivana-pavlova-v-sovnarkom"]
def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


LEKTIONEN = [
    dict(id="psy_s2", ru="Ива́н Па́влов", de="Iwan Pawlow", zeichen="🔬", thema="Vom Magen zum Gehirn – und ein Forscher, der der Macht widersprach", quellen=[NOB, WIKI, BRIEF],
         hinweis="Die Briefstelle steht so in der Archivfassung und in der russischen Wikipedia; eine wissenschaftliche Edition wurde nicht eingesehen.",
         szenen=[
             dict(ru="Ива́н Петро́вич Па́влов роди́лся в Ряза́ни в 1849 году́.", de="Iwan Petrowitsch Pawlow wurde 1849 in Rjasan geboren.", wer=WER["prof"], blick=BLICK["portraet"]),
             dict(ru="Его́ оте́ц был свяще́нником.", de="Sein Vater war Priester.", wer=WER["prof"]),
             dict(ru="Молодо́й Па́влов чита́л Се́ченова и вы́брал нау́ку.", de="Der junge Pawlow las Setschenow und entschied sich für die Wissenschaft.", wer=WER["prof"], blick=BLICK["buch"]),
             dict(ru="До́лгие го́ды он изуча́л пищеваре́ние.", de="Lange Jahre erforschte er die Verdauung.", wer=WER["assistent"]),
             dict(ru="В 1904 году́ он получи́л Но́белевскую пре́мию.", de="1904 erhielt er den Nobelpreis.", wer=WER["assistent"], blick=BLICK["medaille"]),
             dict(ru="Пре́мию да́ли за пищеваре́ние, а не за рефле́ксы.", de="Den Preis gab es für die Verdauung, nicht für die Reflexe.", wer=WER["studentin"]),
             dict(ru="Пото́м он изуча́л усло́вные рефле́ксы.", de="Danach erforschte er die bedingten Reflexe.", wer=WER["assistent"], blick=BLICK["metronom"]),
             dict(ru="По́сле револю́ции Па́влов оста́лся в Росси́и.", de="Nach der Revolution blieb Pawlow in Russland.", wer=WER["prof"]),
             dict(ru="Прави́тельство помога́ло ему́, а он его́ критикова́л.", de="Die Regierung unterstützte ihn, und er kritisierte sie.", wer=WER["prof"]),
             dict(ru="В декабре́ 1934 го́да он написа́л в прави́тельство.", de="Im Dezember 1934 schrieb er an die Regierung.", wer=WER["prof"], blick=BLICK["brief"]),
             dict(ru="«Мы жи́ли и живём под неослабева́ющим режи́мом терро́ра и наси́лия».", de="„Wir haben gelebt und leben unter einem nicht nachlassenden Regime des Terrors und der Gewalt.“", wer=WER["studentin"], blick=BLICK["brief"]),
             dict(ru="Па́влов у́мер в Ленингра́де в 1936 году́.", de="Pawlow starb 1936 in Leningrad.", wer=WER["prof"], blick=BLICK["stadt"]),
         ],
         fragen=[
             ("За что Па́влов получи́л Но́белевскую пре́мию?", "Wofür erhielt Pawlow den Nobelpreis?", ("За пищеваре́ние.", "Für die Verdauung."), [("За усло́вные рефле́ксы.", "Für die bedingten Reflexe.", "Daran arbeitete er vor allem später; der Preis galt der Verdauungsphysiologie."), ("За кни́гу о па́мяти.", "Für ein Buch über das Gedächtnis.", "Ein solches Buch ist hier nicht Pawlows Thema.")]),
             ("Кем был его́ оте́ц?", "Was war sein Vater?", ("Свяще́нником.", "Priester."), [("Врачо́м.", "Arzt.", "Hör den zweiten Satz noch einmal. Instrumental nach был: свяще́нником."), ("Профе́ссором.", "Professor.", "Der Sohn wurde Professor, der Vater war Geistlicher.")]),
             ("Где он жил по́сле револю́ции?", "Wo lebte er nach der Revolution?", ("В Росси́и.", "In Russland."), [("Во Фра́нции.", "In Frankreich.", "Er ging nicht ins Exil."), ("В А́нглии.", "In England.", "Er blieb im Land.")]),
             ("Что он де́лал с прави́тельством?", "Wie verhielt er sich zur Regierung?", ("Он критикова́л его́.", "Er kritisierte sie."), [("Он всегда́ хвали́л его́.", "Er lobte sie immer.", "Sein Brief von 1934 sagt das Gegenteil."), ("Он молча́л.", "Er schwieg.", "Er schrieb offen an die Regierung.")]),
         ], ordnen=[1, 3, 5, 8, 10, 12]),
]

REGEL = ("<p><b>Jahr:</b> <b>в 1904 году́</b> (Präpositiv: wann?). Mit Monat steht der Genitiv: <b>в декабре́ 1934 го́да</b>.</p>"
         "<p><b>был + Instrumental:</b> оте́ц был свяще́нником. <b>получи́ть пре́мию за + Akkusativ:</b> за пищеваре́ние.</p>")

UEBUNGEN = [
    dict(id="s2_zeit", titel="Wann und wofür?", zeichen="🔬", art="luecke", regel=REGEL, runde=5, aufgaben=[
        _l("Па́влов роди́лся в 1849 ….", "Pawlow wurde 1849 geboren.", "году́", "в + Präpositiv auf die Frage wann? в … году́.", ("го́да", "des Jahres", "Genitiv steht nach einem Monat: в декабре́ 1934 го́да."), ("год", "das Jahr", "Das ist der Nominativ bzw. Akkusativ.")),
        _l("В декабре́ 1934 … он написа́л письмо́.", "Im Dezember 1934 schrieb er einen Brief.", "го́да", "Dezember welches Jahres? Genitiv: го́да.", ("году́", "im Jahr", "Präpositiv steht nur, wenn das Jahr allein die Zeit angibt."), ("год", "das Jahr", "Grundform.")),
        _l("Его́ оте́ц был ….", "Sein Vater war Priester.", "свяще́нником", "был + Instrumental (Beruf).", ("свяще́нника", "des Priesters", "Das ist Genitiv/Akkusativ."), ("свяще́нников", "der Priester (Mehrzahl)", "Genitiv Mehrzahl; der Vater ist eine Person.")),
        _l("Пре́мию да́ли за ….", "Den Preis gab es für die Verdauung.", "пищеваре́ние", "за + Akkusativ; sächlich, also wie der Nominativ.", ("пищеваре́нием", "mit der Verdauung", "Instrumental passt nicht nach за in diesem Sinn."), ("пищеваре́нии", "bei der Verdauung", "Präpositiv steht nach в, на, о.")),
        _l("Он изуча́л … рефле́ксы.", "Er erforschte die bedingten Reflexe.", "усло́вные", "Akkusativ Mehrzahl unbelebt = Nominativ: усло́вные.", ("усло́вных", "der bedingten", "Genitiv; изуча́ть verlangt den Akkusativ."), ("усло́вными", "mit bedingten", "Instrumental.")),
    ]),
]
