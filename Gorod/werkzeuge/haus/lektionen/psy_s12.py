"""Spezialkurs S12: Анóхин und Ухто́мский – funktionelles System und Dominante (Galerie). Belege: psychologie/plan.md [18], [19] und en.wikipedia (Anochin)."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(portret="p_ukhtomsky", anokhin="p_anokhin", doska="doska", kniga="kniga")

QUELLEN = [["Wikipedia ru: Анохин", "https://ru.wikipedia.org/wiki/Анохин,_Пётр_Кузьмич"],
           ["Wikipedia ru: Ухтомский", "https://ru.wikipedia.org/wiki/Ухтомский,_Алексей_Алексеевич"],
           ["en.wikipedia: P. K. Anokhin", "https://en.wikipedia.org/wiki/Pyotr_Anokhin"]]

LEKTIONEN = [
    dict(id="psy_s12", ru="Ано́хин и Ухто́мский", de="Anochin und Uchtomski", zeichen="🔁",
         thema="Rückmeldung an das Gehirn und ein Herd, der alles an sich zieht", quellen=QUELLEN,
         szenen=[
             dict(ru="Алексе́й Алексе́евич Ухто́мский роди́лся в 1875 году́.", de="Alexei Alexejewitsch Uchtomski wurde 1875 geboren.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Он со́здал уче́ние о доми́нанте.", de="Er schuf die Lehre von der Dominante.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Э́то си́льный оча́г возбужде́ния в мо́зге.", de="Das ist ein starker Erregungsherd im Gehirn.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Доми́нанта притя́гивает други́е сигна́лы и тормози́т други́е це́нтры.", de="Die Dominante zieht andere Signale an und hemmt andere Zentren.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Э́то как когда́ я о́чень хочу́ есть и ду́маю то́лько о еде́?", de="Ist das so, wie wenn ich großen Hunger habe und nur ans Essen denke?", wer=FIG["stud"]),
             dict(ru="Да, э́то хоро́шая карти́нка.", de="Ja, das ist ein gutes Bild.", wer=FIG["prof"]),
             dict(ru="Пётр Кузьми́ч Ано́хин разрабо́тал тео́рию функциона́льных систе́м.", de="Pjotr Kusmitsch Anochin entwickelte die Theorie der funktionellen Systeme.", wer=FIG["prof"], blick=BLICK["anokhin"]),
             dict(ru="Мозг не то́лько посыла́ет кома́нду, но и получа́ет отве́т о результа́те.", de="Das Gehirn schickt nicht nur einen Befehl, sondern bekommt auch Antwort über das Ergebnis.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Э́то называ́ют обра́тной афферента́цией.", de="Das nennt man Reafferenz (Rückafferentation).", wer=FIG["prof"]),
             dict(ru="По́сле 1950 го́да Ано́хина отпра́вили в Ряза́нь.", de="Nach 1950 schickte man Anochin nach Rjasan.", wer=FIG["prof"], blick=BLICK["anokhin"]),
         ],
         fragen=[
             ("Что тако́е доми́нанта?", "Was ist die Dominante?", ("Си́льный оча́г возбужде́ния.", "Ein starker Erregungsherd."),
              [("Са́мый ста́рый институ́т.", "Das älteste Institut.", "Es geht um das Gehirn."), ("Сла́бый сигна́л.", "Ein schwaches Signal.", "Die Dominante ist gerade stark.")]),
             ("Что де́лает доми́нанта с други́ми це́нтрами?", "Was macht sie mit anderen Zentren?", ("Тормози́т их.", "Sie hemmt sie."),
              [("Ле́чит их.", "Sie heilt sie.", "Die Rede ist von Hemmung."), ("Кра́сит их.", "Sie färbt sie.", "Die Rede ist von Hemmung.")]),
             ("Что получа́ет мозг по тео́рии Ано́хина?", "Was bekommt das Gehirn nach Anochins Theorie?", ("Отве́т о результа́те.", "Antwort über das Ergebnis."),
              [("Письмо́ из Ряза́ни.", "Einen Brief aus Rjasan.", "Gemeint ist die Rückmeldung vom Körper."), ("Пла́ту за рабо́ту.", "Lohn für die Arbeit.", "Gemeint ist die Rückmeldung vom Körper.")]),
         ], ordnen=[1, 2, 4, 7, 10]),
]


UEBUNGEN = [
    dict(id="psy_s12", titel="Wer tut was?", zeichen="🧲", art="bauen", runde=5,
         regel="<p><b>не то́лько …, но и …</b> = nicht nur …, sondern auch. <b>тормози́ть что</b> + Akkusativ. <b>получа́ть отве́т о чём</b> (Präpositiv).</p>",
         aufgaben=[
             dict(ru="Мозг не то́лько посыла́ет кома́нду, но и получа́ет отве́т.", de="Das Gehirn schickt nicht nur einen Befehl, sondern bekommt auch Antwort.", dazu=["и́ли"], erkl="не то́лько …, но и … = nicht nur …, sondern auch …"),
             dict(ru="Доми́нанта тормози́т други́е це́нтры.", de="Die Dominante hemmt andere Zentren.", dazu=["други́х"], erkl="Akkusativ der unbelebten Mehrzahl = Nominativ."),
             dict(ru="Ано́хина отпра́вили в Ряза́нь.", de="Man schickte Anochin nach Rjasan.", dazu=["Ано́хин"], erkl="„man“: 3. Person Mehrzahl; Anochin steht im Akkusativ."),
             dict(ru="Э́то называ́ют обра́тной афферента́цией.", de="Das nennt man Rückafferentation.", dazu=["обра́тная"], erkl="называ́ть что чем: Instrumental."),
         ]),
]
