"""Psychologische Fakultät, Galerie mit Bibliothek (psikhfak): Wörter, Porträts, Drumherum, Raum, Geschichten, Aufträge, Übungen.
Die Kurse kommen aus haus/lektionen/psy_<nr>.py (Sprachlehrer-Agenten); Fakten: werkzeuge/psychologie/plan.md.
Raum: werkzeuge/haus_blender/psikhfak.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py psikhfak"""
import importlib.util
import os
from math import pi

ZIMMER = dict(titel=("Психологи́ческий факульте́т", "Psychologische Fakultät"), praep="на", hin=("Я иду́ на психологи́ческий факульте́т.", "Ich gehe zur Psychologischen Fakultät."),
              laden="Die Galerie öffnet …", farbe="#7a2f6a", nebenan=["vysotka", "psikhlab", "psikhseminar", "psikhkab"],
              hinweis="Schau dich in der Galerie um. Tippe alles an, auch die Porträts: Unter „Lektionen“ erzählen die Professorin und die Studentin.")

W = [
    ("polka", "по́лка", "das Regal", "f", "Кни́ги стоя́т на по́лке.", "Die Bücher stehen im Regal.", "на по́лке – Präpositiv, denn wo? Endung -а → -е."),
    ("knigi", "кни́ги", "die Bücher", "pl", "В библиоте́ке мно́го книг.", "In der Bibliothek gibt es viele Bücher.", "мно́го книг – Genitiv Mehrzahl, denn viel wovon? кни́га → книг."),
    ("zhurnaly", "журна́лы", "die Zeitschriften", "pl", "Ста́рые журна́лы лежа́т на по́лке.", "Alte Zeitschriften liegen im Regal.", "журна́лы – Nominativ Mehrzahl, denn wer oder was liegt?"),
    ("katalog", "катало́г", "der Zettelkatalog", "m", "Я ищу́ кни́гу в катало́ге.", "Ich suche das Buch im Katalog.", "в катало́ге – Präpositiv, denn wo? кни́гу – Akkusativ, denn was?"),
    ("stol", "стол", "der Lesetisch", "m", "Студе́нты чита́ют за столо́м.", "Die Studenten lesen am Tisch.", "за столо́м – Instrumental, denn за bei „wo?“."),
    ("stul", "стул", "der Stuhl", "m", "Сади́тесь на стул, пожа́луйста.", "Setzen Sie sich bitte auf den Stuhl.", "на стул – Akkusativ, denn wohin?"),
    ("lampa", "ла́мпа", "die Lampe", "f", "Я чита́ю под ла́мпой.", "Ich lese unter der Lampe.", "под ла́мпой – Instrumental, denn под bei „wo?“. Endung -а → -ой."),
    ("tetrad", "тетра́дь", "das Heft", "f", "Я пишу́ в тетра́ди.", "Ich schreibe ins Heft.", "в тетра́ди – Präpositiv, denn wo? Weiblich auf -ь → -и."),
    ("knizhka", "кни́жка", "das Büchlein", "f", "Лу́рия написа́л кни́жку о па́мяти.", "Lurija schrieb ein Büchlein über das Gedächtnis.", "кни́жку – Akkusativ, denn was? о па́мяти – Präpositiv, denn о (über) verlangt ihn."),
    ("bukvar", "буква́рь", "die Fibel", "m", "Де́ти у́чат бу́квы по букварю́.", "Die Kinder lernen die Buchstaben mit der Fibel.", "по букварю́ – Dativ, denn по (nach, mit Hilfe von) verlangt ihn. Männlich auf -ь → -ю́."),
    ("vitrina", "витри́на", "die Vitrine", "f", "Письмо́ лежи́т в витри́не.", "Der Brief liegt in der Vitrine.", "в витри́не – Präpositiv, denn wo?"),
    ("pismo", "письмо́", "der Brief", "n", "Э́то ко́пия письма́ Па́влова.", "Das ist die Kopie eines Briefes von Pawlow.", "ко́пия письма́ Па́влова – zweimal Genitiv, denn Kopie wovon? Brief von wem?"),
    ("lenta", "ле́нта вре́мени", "die Zeitleiste", "f", "На ле́нте вре́мени мно́го дат.", "Auf der Zeitleiste stehen viele Jahreszahlen.", "на ле́нте – Präpositiv, denn wo? вре́мени ist der Genitiv von вре́мя."),
    ("karta", "ка́рта", "die Landkarte", "f", "На ка́рте мо́жно найти́ Москву́.", "Auf der Karte kann man Moskau finden.", "на ка́рте – Präpositiv, denn wo? Москву́ – Akkusativ, denn wen oder was?"),
    ("kreslo", "кре́сло", "der Sessel", "n", "Профе́ссор лю́бит э́то кре́сло.", "Die Professorin liebt diesen Sessel.", "э́то кре́сло – Akkusativ, denn was? Sächlich: wie im Nominativ."),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают два часа́.", "Die Uhr zeigt zwei Uhr.", "часы́ steht immer in der Mehrzahl; два часа́ – nach два der Genitiv Einzahl."),
    ("globus", "гло́бус", "der Globus", "m", "На гло́бусе мы и́щем Росси́ю.", "Auf dem Globus suchen wir Russland.", "на гло́бусе – Präpositiv, denn wo? Росси́ю – Akkusativ, denn was?"),
    ("pechatnaya_mashinka", "пи́шущая маши́нка", "die Schreibmaschine", "f", "Ра́ньше статьи́ печа́тали на пи́шущей маши́нке.", "Früher tippte man Artikel auf der Schreibmaschine.", "на пи́шущей маши́нке – Präpositiv, denn auf welchem Gerät? Auch das Partizip пи́шущая wird gebeugt."),
]

# Porträts: (id, Nachname, Genitiv, deutscher Name, Frau?)
PORTRAETS = [
    ("p_sechenov", "Се́ченов", "Се́ченова", "Iwan Setschenow", "Он писа́л о рефле́ксах мо́зга.", "Er schrieb über die Reflexe des Gehirns."),
    ("p_pavlov", "Па́влов", "Па́влова", "Iwan Pawlow", "Он изуча́л усло́вные рефле́ксы.", "Er erforschte die bedingten Reflexe."),
    ("p_bekhterev", "Бе́хтерев", "Бе́хтерева", "Wladimir Bechterew", "Он изуча́л мозг и поведе́ние.", "Er erforschte Gehirn und Verhalten."),
    ("p_vygotsky", "Выго́тский", "Выго́тского", "Lew Wygotski", "Он изуча́л, как разви́вается ребёнок.", "Er erforschte, wie sich ein Kind entwickelt."),
    ("p_luria", "Лу́рия", "Лу́рии", "Alexander Lurija", "Он изуча́л мозг и речь.", "Er erforschte Gehirn und Sprache."),
    ("p_leontyev", "Лео́нтьев", "Лео́нтьева", "Alexej Leontjew", "Он писа́л о де́ятельности.", "Er schrieb über die Tätigkeit."),
    ("p_rubinshteyn", "Рубинште́йн", "Рубинште́йна", "Sergej Rubinstein", "Он написа́л большо́й уче́бник.", "Er schrieb ein großes Lehrbuch."),
    ("p_zeygarnik", "Зейга́рник", "Блю́мы Зейга́рник", "Bljuma Zeigarnik", "Она́ изуча́ла незако́нченные дела́.", "Sie erforschte unerledigte Aufgaben."),
    ("p_galperin", "Гальпе́рин", "Гальпе́рина", "Pjotr Galperin", "Он изуча́л, как мы у́чимся ду́мать.", "Er erforschte, wie wir denken lernen."),
    ("p_elkonin", "Элько́нин", "Элько́нина", "Daniil Elkonin", "Он изуча́л де́тскую игру́.", "Er erforschte das kindliche Spiel."),
    ("p_bernshteyn", "Бернште́йн", "Бернште́йна", "Nikolai Bernstein", "Он изуча́л движе́ния.", "Er erforschte die Bewegungen."),
    ("p_anokhin", "Ано́хин", "Ано́хина", "Pjotr Anochin", "Он изуча́л мозг как систе́му.", "Er erforschte das Gehirn als System."),
    ("p_ukhtomsky", "Ухто́мский", "Ухто́мского", "Alexej Uchtomski", "Он писа́л о домина́нте.", "Er schrieb über die „Dominante“ (einen vorherrschenden Erregungsherd)."),
    ("p_shpilreyn", "Шпильре́йн", "Сабины Шпильре́йн", "Sabina Spielrein", "Она́ была́ психоанали́тиком.", "Sie war Psychoanalytikerin."),
    ("p_chelpanov", "Челпа́нов", "Челпа́нова", "Georgi Tschelpanow", "Он основа́л институ́т психоло́гии в Москве́.", "Er gründete in Moskau ein Institut für Psychologie."),
]


def _portraet(pid, name, gen, de, ru_satz, de_satz):
    frau = pid in ("p_zeygarnik", "p_shpilreyn")
    gen = gen.replace("Сабины", "Саби́ны")
    hin = ("портре́т кого́? – Genitiv. Bei einer Frau wird nur der Vorname gebeugt (" + gen.split()[0] + "), der Nachname auf Konsonant bleibt gleich. " if frau
           else f"портре́т кого́? – Genitiv: {name} → {gen}. ")
    return (pid, name, "Porträt: " + de, "f" if frau else "m", f"Э́то портре́т {gen}. {ru_satz}", f"Das ist ein Porträt von {de}. {de_satz}", hin)


U = [_portraet(*p) for p in PORTRAETS] + [
    ("professor", "профе́ссор", "die Professorin", "m", "Профе́ссор Ири́на Серге́евна чита́ет ле́кции.", "Professorin Irina Sergejewna hält Vorlesungen.", "профе́ссор ist grammatisch männlich, auch bei einer Frau; das Verb richtet sich meist nach der Person."),
    ("studentka", "студе́нтка", "die Studentin", "f", "Студе́нтка Да́ша всё спра́шивает.", "Die Studentin Dascha fragt alles.", "Männlich: студе́нт, weiblich: студе́нтка."),
    ("bibliotekar", "библиоте́карь", "der Bibliothekar", "m", "Библиоте́карь нахо́дит лю́бую кни́гу.", "Der Bibliothekar findet jedes Buch.", "кни́гу – Akkusativ, denn was findet er?"),
    ("lestnitsa", "стремя́нка", "die Bibliotheksleiter", "f", "Стремя́нка стои́т у по́лки.", "Die Leiter steht am Regal.", "у по́лки – Genitiv, denn у (bei, an) verlangt ihn."),
    ("telega", "теле́жка", "der Bücherwagen", "f", "Библиоте́карь везёт кни́ги на теле́жке.", "Der Bibliothekar fährt die Bücher auf dem Wagen.", "на теле́жке – Präpositiv, denn womit fährt man (worauf)?"),
    ("stolik", "пи́сьменный стол", "der Schreibtisch", "m", "Маши́нка стои́т на пи́сьменном столе́.", "Die Maschine steht auf dem Schreibtisch.", "на пи́сьменном столе́ – Präpositiv, denn wo? Adjektiv -ом, Substantiv -е́."),
    ("ochki", "очки́", "die Brille", "pl", "Я забы́л очки́ на столе́.", "Ich habe die Brille auf dem Tisch vergessen.", "очки́ steht immer in der Mehrzahl; на столе́ – Präpositiv, denn wo?"),
    ("doska_obyavleniy", "доска́ объявле́ний", "das Anschlagbrett", "f", "На доске́ объявле́ний виси́т расписа́ние.", "Am Anschlagbrett hängt der Plan.", "доска́ чего́? объявле́ний – Genitiv Mehrzahl; на доске́ – Präpositiv, denn wo?"),
    ("skameyka", "скаме́йка", "die Bank", "f", "Под портре́тами стои́т скаме́йка.", "Unter den Porträts steht eine Bank.", "под портре́тами – Instrumental Mehrzahl, denn под bei „wo?“."),
    ("tsvetok", "цвето́к", "die Zimmerpflanze", "m", "Цвето́к стои́т на катало́ге.", "Die Pflanze steht auf dem Katalogschrank.", "на катало́ге – Präpositiv, denn wo?"),
    ("kovyor", "ковёр", "der Teppich", "m", "Стол стои́т на ковре́.", "Der Tisch steht auf dem Teppich.", "на ковре́ – Präpositiv, denn wo? Das ё fällt weg: ковёр → ковре́."),
    ("lyustra", "лю́стра", "die Deckenlampe", "f", "Лю́стра гори́т днём и ве́чером.", "Die Deckenlampe brennt tags und abends.", "днём и ве́чером – Instrumental der Zeit, ohne Präposition."),
    ("stena", "стена́", "die Wand", "f", "На стене́ вися́т портре́ты.", "An der Wand hängen Porträts.", "на стене́ – Präpositiv, denn wo? Endung -а́ → -е́."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Потоло́к высо́кий.", "Die Decke ist hoch.", "потоло́к ist männlich: высо́кий."),
    ("pol", "пол", "der Fußboden", "m", "Пол деревя́нный.", "Der Boden ist aus Holz.", "деревя́нный – männlich wie пол."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус тёмный.", "Die Fußleiste ist dunkel.", "пли́нтус ist männlich: тёмный."),
    ("okno", "окно́", "das Fenster", "n", "За окно́м видна́ Москва́.", "Vor dem Fenster sieht man Moskau.", "за окно́м – Instrumental, denn за bei „wo?“."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Не ста́вьте ча́шку на подоко́нник.", "Stellen Sie die Tasse nicht auf die Fensterbank.", "на подоко́нник – Akkusativ, denn wohin?"),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Ве́чером библиоте́карь закрыва́ет што́ры.", "Abends zieht der Bibliothekar die Vorhänge zu.", "што́ры – Akkusativ Mehrzahl, denn was?"),
    ("karniz", "карни́з", "die Gardinenstange", "m", "Што́ры вися́т на карни́зе.", "Die Vorhänge hängen an der Stange.", "на карни́зе – Präpositiv, denn wo?"),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Зимо́й батаре́я горя́чая.", "Im Winter ist der Heizkörper heiß.", "зимо́й – Instrumental der Zeit, ohne Präposition."),
    ("dver", "дверь", "die Tür", "f", "Закро́йте, пожа́луйста, дверь.", "Schließen Sie bitte die Tür.", "дверь – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у (bei) verlangt ihn."),
]

RAUM = dict(
    start=dict(x=4.05, z=-0.55, dreh=0, neig=0.02),
    orte=[dict(ru="Вся галере́я", de="ganze Galerie"), dict(ru="Портре́ты", de="Porträts", x=4.0, z=-4.5, dreh=0, neig=0.08),
          dict(ru="Библиоте́ка", de="Bibliothek", x=2.2, z=-3.3, dreh=pi / 2, neig=-0.08), dict(ru="Стол", de="Lesetisch", x=3.75, z=-1.05, dreh=0, neig=-0.4),
          dict(ru="Витри́на", de="Vitrine", x=5.4, z=-2.2, dreh=-0.65, neig=-0.45), dict(ru="Дверь и ка́рта", de="Tür und Karte", x=4.0, z=-3.7, dreh=pi, neig=0.0)],
    helligkeit=1.4, spiegel=[4.0, 1.4, -3.0],
    figuren=dict(
        professor=dict(name="Ири́на Серге́евна", stimme="weiblich", frau=True, haar="#8a8580", oben="#5a3b52", hose="#33303a", x=7.55, z=-2.85, ry=-pi / 2),
        studentka=dict(name="Да́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#3f5a78", gross=0.95, x=0.65, z=-2.3, ry=pi / 2),
        bibliotekar=dict(name="Па́вел Петро́вич", stimme="maennlich", haar="#c9c6c0", oben="#5f7458", hose="#4a4238", x=0.55, z=-0.45, ry=3 * pi / 4)),
)


def _f(frage, de, richtig, *falsch):
    return (frage, de, richtig, list(falsch))


GESCHICHTEN = [
    dict(id="rundgang", ru="Кто на портре́тах?", de="Wer ist auf den Porträts?", zeichen="🖼️", thema="Ein Rundgang: Namen und „Э́то портре́т кого́?“", gruppe="In der Galerie",
         szenen=[
             dict(ru="Ири́на Серге́евна, кто э́то на стене́?", de="Irina Sergejewna, wer ist das an der Wand?", wer="studentka", blick="p_sechenov"),
             dict(ru="Э́то учёные, кото́рые изуча́ли психоло́гию и мозг.", de="Das sind Gelehrte, die Psychologie und Gehirn erforscht haben.", wer="professor", blick="p_bekhterev"),
             dict(ru="Вот Се́ченов. В 1863 году́ он написа́л о рефле́ксах головно́го мо́зга.", de="Hier ist Setschenow. 1863 schrieb er über die Reflexe des Gehirns.", wer="professor", blick="p_sechenov"),
             dict(ru="А э́то Па́влов?", de="Und das ist Pawlow?", wer="studentka", blick="p_pavlov"),
             dict(ru="Да. В 1904 году́ он получи́л Но́белевскую пре́мию за рабо́ты о пищеваре́нии.", de="Ja. 1904 bekam er den Nobelpreis für Arbeiten über die Verdauung.", wer="professor", blick="p_pavlov"),
             dict(ru="О пищеваре́нии? Не о рефле́ксах?", de="Über die Verdauung? Nicht über Reflexe?", wer="studentka", blick="p_pavlov"),
             dict(ru="Нет. Усло́вные рефле́ксы – э́то его́ бо́лее по́здняя те́ма.", de="Nein. Die bedingten Reflexe sind sein späteres Thema.", wer="professor", blick="p_pavlov"),
             dict(ru="А кто э́та же́нщина?", de="Und wer ist diese Frau?", wer="studentka", blick="p_zeygarnik"),
             dict(ru="Блю́ма Зейга́рник. Она́ учи́лась в Берли́не и изуча́ла незако́нченные дела́.", de="Bljuma Zeigarnik. Sie studierte in Berlin und erforschte unerledigte Aufgaben.", wer="professor", blick="p_zeygarnik"),
         ],
         fragen=[
             _f("За что Па́влов получи́л Но́белевскую пре́мию?", "Wofür bekam Pawlow den Nobelpreis?", ("За рабо́ты о пищеваре́нии.", "Für Arbeiten über die Verdauung."),
                ("За рабо́ты о па́мяти.", "Für Arbeiten über das Gedächtnis.", "Das Gedächtnis kam im Gespräch bei Pawlow nicht vor."), ("За кни́гу о де́тях.", "Für ein Buch über Kinder.", "Die Professorin nennt die Verdauung.")),
             _f("Что изуча́ла Зейга́рник?", "Was erforschte Zeigarnik?", ("Незако́нченные дела́.", "Unerledigte Aufgaben."),
                ("Де́тскую игру́.", "Das kindliche Spiel.", "Darüber forschte Elkonin, nicht Zeigarnik."), ("Пищеваре́ние.", "Die Verdauung.", "Das war Pawlows Thema.")),
             _f("Кто написа́л о рефле́ксах головно́го мо́зга в 1863 году́?", "Wer schrieb 1863 über die Reflexe des Gehirns?", ("Се́ченов.", "Setschenow."),
                ("Челпа́нов.", "Tschelpanow.", "Tschelpanow gründete später das Institut in Moskau."), ("Лу́рия.", "Lurija.", "Lurija wurde erst 1902 geboren.")),
         ], ordnen=[1, 3, 5, 8]),
    dict(id="biblioteka", ru="В библиоте́ке", de="In der Bibliothek", zeichen="📚", thema="Ein Buch suchen: где? куда́? Höflich fragen", gruppe="In der Galerie",
         szenen=[
             dict(ru="Па́вел Петро́вич, мне нужна́ кни́жка о па́мяти.", de="Pawel Petrowitsch, ich brauche das Büchlein über das Gedächtnis.", wer="studentka", blick="bibliotekar"),
             dict(ru="Кака́я кни́жка? О па́мяти мно́го книг.", de="Welches Büchlein? Über das Gedächtnis gibt es viele Bücher.", wer="bibliotekar", blick="knigi"),
             dict(ru="Кни́жка Лу́рии о челове́ке с о́чень большо́й па́мятью.", de="Lurijas Büchlein über einen Mann mit einem sehr großen Gedächtnis.", wer="studentka", blick="p_luria"),
             dict(ru="А, «Ма́ленькая кни́жка о большо́й па́мяти»! Она́ лежи́т на столе́.", de="Ach, „Ein kleines Buch über ein großes Gedächtnis“! Es liegt auf dem Tisch.", wer="bibliotekar", blick="knizhka"),
             dict(ru="Мо́жно взять её домо́й?", de="Darf ich es mit nach Hause nehmen?", wer="studentka", blick="knizhka"),
             dict(ru="Нет, э́ту кни́жку мо́жно чита́ть то́лько здесь.", de="Nein, dieses Büchlein darf man nur hier lesen.", wer="bibliotekar", blick="stol"),
             dict(ru="Тогда́ я ся́ду под ла́мпой.", de="Dann setze ich mich unter die Lampe.", wer="studentka", blick="lampa"),
         ],
         fragen=[
             _f("Где лежи́т кни́жка?", "Wo liegt das Büchlein?", ("На столе́.", "Auf dem Tisch."),
                ("В витри́не.", "In der Vitrine.", "In der Vitrine liegen Brief und Fibel."), ("На по́лке.", "Im Regal.", "Der Bibliothekar sagt, wo es liegt.")),
             _f("О чём э́та кни́жка?", "Wovon handelt das Büchlein?", ("О большо́й па́мяти.", "Von einem großen Gedächtnis."),
                ("О рефле́ксах.", "Von Reflexen.", "Von Reflexen ist hier nicht die Rede."), ("Об игре́ дете́й.", "Vom Spiel der Kinder.", "Dascha fragt nach einem Buch über das Gedächtnis.")),
             _f("Мо́жно взять кни́жку домо́й?", "Darf man das Büchlein mit nach Hause nehmen?", ("Нет, то́лько здесь.", "Nein, nur hier."),
                ("Да, на неде́лю.", "Ja, für eine Woche.", "Der Bibliothekar verneint."), ("Да, на оди́н день.", "Ja, für einen Tag.", "Hör die Antwort noch einmal.")),
         ], ordnen=[1, 3, 4, 6]),
]

# Kurse der Sprachlehrer: Datei → Gruppe in der Auswahl. Fehlt eine Datei noch, bleibt der Kurs einfach weg.
KURSE = [("k", "Einführung", "p_chelpanov"), ("s1", "Russische Beiträge", "p_sechenov"), ("s3", "Russische Beiträge", "p_bekhterev"), ("s12", "Russische Beiträge", "p_ukhtomsky"),
         ("s14", "Russische Beiträge", "p_rubinshteyn"), ("s15", "Russische Beiträge", "p_anokhin"), ("s16", "Russische Beiträge", "p_shpilreyn")]
KURS_UEBUNGEN = []


def _kurse():
    ordner = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lektionen")
    for nr, gruppe, portraet in KURSE:
        pfad = os.path.join(ordner, f"psy_{nr}.py")
        if not os.path.exists(pfad):
            continue
        spec = importlib.util.spec_from_file_location("psy_" + nr, pfad)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        # Platzhalter der Autoren („portret“, „kniga“) auf Dinge dieses Raums setzen
        ersatz = dict(portret=portraet, kniga="knigi", doska="doska_obyavleniy")
        for l in mod.LEKTIONEN:
            szenen = [dict(z, blick=ersatz.get(z["blick"], z["blick"])) if z.get("blick") else z for z in l["szenen"]]
            GESCHICHTEN.append(dict(l, gruppe=gruppe, szenen=szenen))
        for u in getattr(mod, "UEBUNGEN", []):
            KURS_UEBUNGEN.append(dict(u, gruppe=gruppe, aufgaben=[dict(a, blick=ersatz.get(a["blick"], a["blick"])) if a.get("blick") else a for a in u["aufgaben"]]))


_kurse()

AUFTRAG = dict(stufe="In der Bibliothek helfen", titel="Помоги́те библиоте́карю", text="Der Bibliothekar bittet um Hilfe. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Откро́йте, пожа́луйста, катало́г.", de="Öffnen Sie bitte den Zettelkatalog.", ziel="katalog", hinweis="Der Schrank mit den vielen kleinen Schubladen an der linken Wand.", danach=("Спаси́бо. Вот ка́рточка.", "Danke. Hier ist die Karte."), falsch=dict(polka="по́лка ist das Regal. Der Katalog hat kleine Schubladen.")),
    dict(ru="Принеси́те стремя́нку.", de="Bringen Sie die Leiter.", ziel="lestnitsa", hinweis="Sie lehnt an den Bücherregalen.", danach=("Осторо́жно на ступе́ньках!", "Vorsicht auf den Stufen!"), falsch=dict(telega="теле́жка ist der Bücherwagen. Die Leiter lehnt am Regal.")),
    dict(ru="Включи́те ла́мпу на столе́.", de="Schalten Sie die Lampe auf dem Tisch ein.", ziel="lampa", hinweis="Die grüne Lampe.", danach=("Тепе́рь хорошо́ ви́дно.", "Jetzt sieht man gut."), falsch=dict(lyustra="лю́стра ist die Deckenlampe.")),
    dict(ru="Найди́те портре́т Па́влова.", de="Finden Sie das Porträt von Pawlow.", ziel="p_pavlov", hinweis="Obere Reihe, weißer Bart.", danach=("Э́то он.", "Das ist er."), falsch=dict(p_bekhterev="Э́то Бе́хтерев. Pawlow hat einen weißen Bart.", p_sechenov="Э́то Се́ченов. Pawlow hat einen weißen Bart.", p_ukhtomsky="Э́то Ухто́мский. Pawlow hängt in der oberen Reihe.")),
    dict(ru="Где витри́на с письмо́м?", de="Wo ist die Vitrine mit dem Brief?", ziel="vitrina", hinweis="Vor den Fenstern, mit rotem Samt.", danach=("Письмо́ под стекло́м.", "Der Brief liegt unter Glas."), falsch=dict(stolik="Das ist der Schreibtisch.")),
    dict(ru="Положи́те тетра́дь на стол.", de="Legen Sie das Heft auf den Tisch.", ziel="tetrad", hinweis="Aufgeschlagen, mit blauen Zeilen.", danach=("Вот так.", "Genau so."), falsch=dict(knizhka="Das ist das Büchlein mit dem grünen Umschlag.", bukvar="буква́рь ist die Fibel.")),
    dict(ru="Возьми́те теле́жку с кни́гами.", de="Nehmen Sie den Wagen mit den Büchern.", ziel="telega", hinweis="Er steht neben der Tür unter der Zeitleiste.", danach=("Кни́ги тяжёлые!", "Die Bücher sind schwer!"), falsch=dict(lestnitsa="стремя́нка ist die Leiter.")),
    dict(ru="Посмотри́те на часы́: мы закрыва́ем в шесть.", de="Schauen Sie auf die Uhr: Wir schließen um sechs.", ziel="chasy", hinweis="Sie hängt über der Tür.", danach=("Ещё четы́ре часа́.", "Noch vier Stunden."), falsch=dict(globus="гло́бус ist der Globus.")),
    dict(ru="Где пи́шущая маши́нка?", de="Wo ist die Schreibmaschine?", ziel="pechatnaya_mashinka", hinweis="Auf dem kleinen Schreibtisch in der hinteren Ecke.", danach=("Ей мно́го лет.", "Sie ist viele Jahre alt."), falsch=dict(stolik="Das ist der Schreibtisch, gesucht ist die Maschine darauf.")),
    dict(ru="Прочита́йте объявле́ния на доске́.", de="Lesen Sie die Aushänge am Brett.", ziel="doska_obyavleniy", hinweis="Das Korkbrett mit den Zetteln neben der Karte.", danach=("Семина́р в сре́ду.", "Das Seminar ist am Mittwoch."), falsch=dict(karta="ка́рта ist die Landkarte.")),
])


def _b(ru, de, erkl, dazu=(), auch=()):
    return dict(ru=ru, de=de, erkl=erkl, **(dict(dazu=list(dazu)) if dazu else {}), **(dict(auch=list(auch)) if auch else {}))


UEBUNGEN = [
    dict(id="chey_portret", titel="Wessen Porträt ist das?", zeichen="🖼️", art="bauen", runde=6, gruppe="In der Galerie",
         regel="<p><b>портре́т кого́?</b> + <b>Genitiv</b>: портре́т Па́влов<b>а</b>. Namen auf -ский bekommen <b>-ого</b>: Выго́тск<b>ого</b>.</p>",
         aufgaben=[
             _b("Э́то портре́т Па́влова.", "Das ist ein Porträt von Pawlow.", "портре́т кого́? Genitiv: Па́влов → Па́влова.", dazu=["Па́влов"]),
             _b("Ря́дом виси́т портре́т Бе́хтерева.", "Daneben hängt ein Porträt von Bechterew.", "Genitiv: Бе́хтерев → Бе́хтерева.", dazu=["Бе́хтерев"], auch=["Портре́т Бе́хтерева виси́т ря́дом."]),
             _b("Где портре́т Выго́тского?", "Wo ist das Porträt von Wygotski?", "Name auf -ский: Genitiv -ого, gesprochen „-owo“.", dazu=["Выго́тский"]),
             _b("Мы смо́трим на портре́т Зейга́рник.", "Wir schauen auf das Porträt von Zeigarnik.", "на + Akkusativ (wohin schauen?); der Frauenname Зейга́рник bleibt unverändert.", dazu=["Зейга́рника"]),
             _b("В институ́те мно́го портре́тов.", "Im Institut gibt es viele Porträts.", "мно́го + Genitiv Mehrzahl: портре́т → портре́тов.", dazu=["портре́ты"], auch=["Мно́го портре́тов в институ́те."]),
             _b("Под портре́тами стои́т скаме́йка.", "Unter den Porträts steht eine Bank.", "под + Instrumental Mehrzahl: портре́тами.", dazu=["портре́тов"], auch=["Скаме́йка стои́т под портре́тами."]),
         ]),
    dict(id="bib_paare", titel="In der Bibliothek", zeichen="📚", art="paare", runde=2, gruppe="In der Galerie",
         regel="<p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
             dict(titel="Dinge", paare=[["по́лка", "Regal"], ["катало́г", "Zettelkatalog"], ["стремя́нка", "Leiter"], ["теле́жка", "Bücherwagen"], ["витри́на", "Vitrine"]]),
             dict(titel="Fragen an den Bibliothekar", paare=[["мне нужна́ кни́га", "ich brauche ein Buch"], ["мо́жно взять?", "darf ich mitnehmen?"], ["то́лько здесь", "nur hier"], ["на неде́лю", "für eine Woche"], ["чита́льный зал", "Lesesaal"]]),
         ]),
] + KURS_UEBUNGEN
