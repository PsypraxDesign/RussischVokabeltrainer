"""Psychologische Fakultät, Seminarraum (psikhseminar): Wörter, Porträts, Drumherum, Raum, Geschichten, Aufträge, Übungen.
Die Kurse kommen aus haus/lektionen/psy_<nr>.py (Sprachlehrer-Agenten); Fakten: werkzeuge/psychologie/plan.md.
Raum: werkzeuge/haus_blender/psikhseminar.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py psikhseminar"""
import importlib.util
import os
from math import pi

ZIMMER = dict(titel=("Семина́рская", "Seminarraum"), praep="в", hin=("Я иду́ в семина́рскую.", "Ich gehe in den Seminarraum."),
              laden="Die Stühle werden in den Kreis gestellt …", farbe="#2f6f73", nebenan=["psikhfak"],
              hinweis="Schau dich im Seminarraum um. Tippe alles an; unter „Lektionen“ läuft das Seminar mit Professorin und Studentin.")

W = [
    ("doska", "доска́", "die Wandtafel", "f", "Профе́ссор пи́шет на доске́.", "Die Professorin schreibt an die Tafel.", "на доске́ – Präpositiv, denn hier ist „wo schreibt sie?“ gemeint. Endung -а́ → -е́."),
    ("mel", "мел", "die Kreide", "m", "Мы пи́шем ме́лом.", "Wir schreiben mit Kreide.", "ме́лом – Instrumental, denn womit?"),
    ("proektor", "прое́ктор", "der Beamer", "m", "Прое́ктор виси́т под потолко́м.", "Der Beamer hängt unter der Decke.", "под потолко́м – Instrumental, denn под bei „wo?“."),
    ("ekran", "экра́н", "die Leinwand", "m", "Посмотри́те на экра́н.", "Schauen Sie auf die Leinwand.", "на экра́н – Akkusativ, denn wohin schauen?"),
    ("stul", "стул", "der Stuhl", "m", "Сту́лья стоя́т в кругу́.", "Die Stühle stehen im Kreis.", "в кругу́ – Präpositiv mit Sonderendung -у́. Mehrzahl: сту́лья."),
    ("stol", "стол", "der Tisch", "m", "Материа́лы лежа́т на столе́.", "Die Materialien liegen auf dem Tisch.", "на столе́ – Präpositiv, denn wo?"),
    ("kubiki", "ку́бики", "die Bauklötze", "pl", "Ребёнок стро́ит дом из ку́биков.", "Das Kind baut ein Haus aus Bauklötzen.", "из ку́биков – Genitiv Mehrzahl, denn из (aus) verlangt ihn."),
    ("myach", "мяч", "der Ball", "m", "Ма́льчик игра́ет с мячо́м.", "Der Junge spielt mit dem Ball.", "с мячо́м – Instrumental, denn с (mit). Nach ч unter Betonung -о́м."),
    ("kukla", "ку́кла", "die Puppe", "f", "Де́вочка ко́рмит ку́клу.", "Das Mädchen füttert die Puppe.", "ку́клу – Akkusativ, denn wen oder was? Endung -а → -у."),
    ("medved", "плю́шевый медве́дь", "der Teddybär", "m", "Ма́ленький ребёнок спит с медве́дем.", "Das kleine Kind schläft mit dem Teddy.", "с медве́дем – Instrumental. медве́дь ist männlich: -ь → -ем."),
    ("piramidka", "пирами́дка", "die Stapelpyramide", "f", "Малы́ш собира́ет пирами́дку.", "Das Kleinkind steckt die Pyramide zusammen.", "пирами́дку – Akkusativ, denn was? Endung -а → -у."),
    ("igrushka", "игру́шки", "die Spielsachen", "pl", "На по́лках стоя́т игру́шки.", "In den Regalen stehen Spielsachen.", "на по́лках – Präpositiv Mehrzahl, denn wo?"),
    ("kniga", "кни́га", "das Buch", "f", "Э́та кни́га о мышле́нии и ре́чи.", "Dieses Buch handelt von Denken und Sprechen.", "о мышле́нии и ре́чи – Präpositiv, denn о (über) verlangt ihn."),
    ("schyoty", "счёты", "der Rechenrahmen", "pl", "Де́ти счита́ют на счётах.", "Die Kinder rechnen auf dem Rechenrahmen.", "на счётах – Präpositiv Mehrzahl. счёты steht immer in der Mehrzahl."),
    ("kartochki", "ка́рточки", "die Bildkarten", "pl", "Испыту́емый раскла́дывает ка́рточки.", "Die Versuchsperson legt die Karten aus.", "ка́рточки – Akkusativ Mehrzahl, denn was?"),
    ("chashka", "ча́шка", "die Tasse", "f", "Вот ча́шка ча́ю.", "Hier ist eine Tasse Tee.", "ча́ю (auch ча́я) – Genitiv, denn eine Tasse wovon?"),
    ("tetrad", "тетра́дь", "das Heft", "f", "Студе́нт пи́шет в тетра́ди.", "Der Student schreibt ins Heft.", "в тетра́ди – Präpositiv, denn wo? Weiblich auf -ь → -и."),
    ("ruchka", "ру́чка", "der Stift", "f", "Я пишу́ ру́чкой.", "Ich schreibe mit dem Stift.", "ру́чкой – Instrumental, denn womit?"),
]

PORTRAETS = [
    ("p_vygotsky", "Выго́тский", "Выго́тского", "Lew Wygotski", "Он писа́л о зо́не ближа́йшего разви́тия.", "Er schrieb über die Zone der nächsten Entwicklung."),
    ("p_luria", "Лу́рия", "Лу́рии", "Alexander Lurija", "Он е́здил в Узбекиста́н.", "Er reiste nach Usbekistan."),
    ("p_leontyev", "Лео́нтьев", "Лео́нтьева", "Alexej Leontjew", "Он писа́л о де́ятельности.", "Er schrieb über die Tätigkeit."),
    ("p_rubinshteyn", "Рубинште́йн", "Рубинште́йна", "Sergej Rubinstein", "Он написа́л большо́й уче́бник.", "Er schrieb ein großes Lehrbuch."),
    ("p_galperin", "Гальпе́рин", "Гальпе́рина", "Pjotr Galperin", "Он изуча́л, как мы у́чимся ду́мать.", "Er erforschte, wie wir denken lernen."),
    ("p_elkonin", "Элько́нин", "Элько́нина", "Daniil Elkonin", "Он изуча́л де́тскую игру́.", "Er erforschte das kindliche Spiel."),
]

U = [(p, n, "Porträt: " + d, "m", f"Э́то портре́т {g}. {r}", f"Das ist ein Porträt von {d}. {rd}", f"портре́т кого́? – Genitiv: {n} → {g}. ") for p, n, g, d, r, rd in PORTRAETS] + [
    ("professor", "профе́ссор", "die Professorin", "m", "Профе́ссор Ири́на Серге́евна ведёт семина́р.", "Professorin Irina Sergejewna leitet das Seminar.", "семина́р – Akkusativ, denn was? вести́ семина́р = ein Seminar leiten."),
    ("studentka", "студе́нтка", "die Studentin", "f", "Студе́нтка Да́ша задаёт вопро́сы.", "Die Studentin Dascha stellt Fragen.", "вопро́сы – Akkusativ Mehrzahl; задава́ть вопро́с = eine Frage stellen."),
    ("student", "студе́нт", "der Student", "m", "Студе́нт Тиму́р слу́шает и пи́шет.", "Der Student Timur hört zu und schreibt.", "Weiblich heißt es студе́нтка."),
    ("uchebnik", "уче́бник", "das Lehrbuch", "m", "Откро́йте уче́бник на пя́той страни́це.", "Schlagen Sie das Lehrbuch auf Seite fünf auf.", "на пя́той страни́це – Präpositiv, denn wo im Buch?"),
    ("bukvar", "буква́рь", "die Fibel", "m", "Буква́рь – пе́рвая кни́га шко́льника.", "Die Fibel ist das erste Buch eines Schulkinds.", "кни́га шко́льника – Genitiv, denn wessen Buch?"),
    ("tablitsa", "табли́ца умноже́ния", "das Einmaleins (Tafel)", "f", "Де́ти у́чат табли́цу умноже́ния.", "Die Kinder lernen das Einmaleins.", "табли́цу – Akkusativ, denn was?; умноже́ния – Genitiv (Tafel wovon?)."),
    ("zerkalo", "зе́ркало", "der Spiegel", "n", "Ребёнок смо́трит в зе́ркало.", "Das Kind schaut in den Spiegel.", "в зе́ркало – Akkusativ, denn wohin schauen?"),
    ("karta", "ка́рта Узбекиста́на", "die Karte Usbekistans", "f", "На ка́рте мы и́щем Самарка́нд.", "Auf der Karte suchen wir Samarkand.", "на ка́рте – Präpositiv, denn wo? ка́рта чего́? – Genitiv."),
    ("plakat", "плака́т", "das Poster", "m", "На плака́те напи́сано «Па́мять».", "Auf dem Poster steht „Gedächtnis“.", "на плака́те – Präpositiv, denn wo?"),
    ("chasy", "часы́", "die Uhr", "pl", "Семина́р начина́ется в де́сять часо́в.", "Das Seminar beginnt um zehn Uhr.", "в де́сять часо́в – nach Zahlen ab fünf der Genitiv Mehrzahl."),
    ("kompyuter", "компью́тер", "der Computer", "m", "Презента́ция на компью́тере.", "Die Präsentation ist auf dem Computer.", "на компью́тере – Präpositiv, denn wo?"),
    ("chaynik", "ча́йник", "die Teekanne", "m", "Ча́йник стои́т на сто́лике.", "Die Teekanne steht auf dem Tischchen.", "на сто́лике – Präpositiv, denn wo?"),
    ("stolik", "сто́лик", "das Beistelltischchen", "m", "Ча́шки стоя́т на сто́лике.", "Die Tassen stehen auf dem Tischchen.", "сто́лик – Verkleinerung von стол."),
    ("tsvetok", "цвето́к", "die Zimmerpflanze", "m", "Цвето́к стои́т в углу́.", "Die Pflanze steht in der Ecke.", "в углу́ – Präpositiv mit Sonderendung -у́."),
    ("kovyor", "ковёр", "der Teppich", "m", "Стул стои́т на ковре́.", "Der Stuhl steht auf dem Teppich.", "на ковре́ – Präpositiv, denn wo? Das ё fällt weg."),
    ("lyustra", "ла́мпа", "die Deckenlampe", "f", "Ла́мпа гори́т.", "Die Lampe brennt.", "гори́т – von горе́ть (brennen, leuchten)."),
    ("stena", "стена́", "die Wand", "f", "На стене́ вися́т портре́ты.", "An der Wand hängen Porträts.", "на стене́ – Präpositiv, denn wo? Endung -а́ → -е́."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Потоло́к бе́лый.", "Die Decke ist weiß.", "потоло́к ist männlich: бе́лый."),
    ("pol", "пол", "der Fußboden", "m", "Пол деревя́нный.", "Der Boden ist aus Holz.", "деревя́нный – männlich wie пол."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус деревя́нный.", "Die Fußleiste ist aus Holz.", "пли́нтус ist männlich."),
    ("okno", "окно́", "das Fenster", "n", "Откро́йте окно́, пожа́луйста.", "Machen Sie bitte das Fenster auf.", "окно́ – Akkusativ, denn was? Sächlich: wie im Nominativ."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Не сади́тесь на подоко́нник.", "Setzen Sie sich nicht auf die Fensterbank.", "на подоко́нник – Akkusativ, denn wohin?"),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Закро́йте што́ры: мы включа́ем прое́ктор.", "Ziehen Sie die Vorhänge zu: Wir schalten den Beamer ein.", "што́ры – Akkusativ Mehrzahl, denn was?"),
    ("karniz", "карни́з", "die Gardinenstange", "m", "Што́ры вися́т на карни́зе.", "Die Vorhänge hängen an der Stange.", "на карни́зе – Präpositiv, denn wo?"),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Зимо́й батаре́я горя́чая.", "Im Winter ist der Heizkörper heiß.", "зимо́й – Instrumental der Zeit, ohne Präposition."),
    ("dver", "дверь", "die Tür", "f", "Закро́йте, пожа́луйста, дверь.", "Schließen Sie bitte die Tür.", "дверь – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у (bei) verlangt ihn."),
]

# Am Stammplatz steht der Student genau vor der westlichen Porträtspalte (Wygotski, Rubinstein): der Ortsknopf schaut deshalb
# schräg an ihm vorbei; in den Lektionen über diese beiden tritt er beiseite, und man steht gerade davor.
PORTRAET_ORT = dict(x=2.75, z=-0.85, dreh=2.04, neig=0.06)
LEKTION_ORT = dict(x=1.25, z=-1.75, dreh=pi, neig=0.02)
STUDENT_BEISEITE = dict(x=6.2, z=-3.9, ry=-pi / 2, weg=False)

RAUM = dict(
    start=dict(x=3.55, z=-0.55, dreh=0, neig=-0.14),
    orte=[dict(ru="Вся аудито́рия", de="ganzer Raum"), dict(ru="Доска́", de="Tafel", x=2.75, z=-3.55, dreh=0, neig=-0.02),
          dict(ru="Стол с материа́лами", de="Materialtisch", x=3.5, z=-1.0, dreh=0, neig=-0.55), dict(ru="Игру́шки", de="Spielzeug", x=1.4, z=-3.9, dreh=pi / 2, neig=-0.3),
          dict(PORTRAET_ORT, ru="Портре́ты", de="Porträts"), dict(ru="Дверь и ка́рта", de="Tür und Karte", x=4.5, z=-2.6, dreh=pi, neig=-0.05)],
    helligkeit=1.4, spiegel=[3.5, 1.4, -3.0],
    figuren=dict(
        professor=dict(name="Ири́на Серге́евна", stimme="weiblich", frau=True, haar="#8a8580", oben="#5a3b52", hose="#33303a", x=0.8, z=-5.15, ry=0.55),
        studentka=dict(name="Да́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#3f5a78", gross=0.95, x=6.45, z=-0.45, ry=-3 * pi / 4),
        student=dict(name="Тиму́р", stimme="maennlich", haar="#2a2018", oben="#4f7a5a", hose="#3a3f4a", x=0.55, z=-0.35, ry=3 * pi / 4)),
)


def _f(frage, de, richtig, *falsch):
    return (frage, de, richtig, list(falsch))


GESCHICHTEN = [
    dict(id="pered", ru="Пе́ред семина́ром", de="Vor dem Seminar", zeichen="🪑", thema="Befehlsform, куда́? und где?", gruppe="Im Seminarraum",
         szenen=[
             dict(ru="Тиму́р, поста́вь, пожа́луйста, сту́лья в круг.", de="Timur, stell bitte die Stühle in einen Kreis.", wer="professor", blick="stul"),
             dict(ru="Хорошо́! А стол куда́?", de="Gut! Und wohin mit dem Tisch?", wer="student", blick="stol"),
             dict(ru="Стол в середи́ну. Положи́ на него́ ка́рточки и ку́бики.", de="Den Tisch in die Mitte. Leg die Karten und Bauklötze darauf.", wer="professor", blick="kartochki"),
             dict(ru="Где мел? Я не ви́жу ме́ла.", de="Wo ist die Kreide? Ich sehe keine Kreide.", wer="studentka", blick="mel"),
             dict(ru="Мел лежи́т под доско́й.", de="Die Kreide liegt unter der Tafel.", wer="student", blick="mel"),
             dict(ru="Да́ша, включи́ прое́ктор и закро́й што́ры.", de="Dascha, schalte den Beamer ein und zieh die Vorhänge zu.", wer="professor", blick="shtory"),
             dict(ru="Гото́во! Слайд на экра́не.", de="Fertig! Die Folie ist auf der Leinwand.", wer="studentka", blick="ekran"),
             dict(ru="Отли́чно. Сади́тесь, начина́ем.", de="Ausgezeichnet. Setzen Sie sich, wir fangen an.", wer="professor", blick="stul"),
         ],
         fragen=[
             _f("Куда́ поста́вить сту́лья?", "Wohin sollen die Stühle?", ("В круг.", "In einen Kreis."),
                ("К стене́.", "An die Wand.", "Die Professorin will einen Kreis."), ("В коридо́р.", "Auf den Flur.", "Die Stühle bleiben im Raum.")),
             _f("Где мел?", "Wo ist die Kreide?", ("Под доско́й.", "Unter der Tafel."),
                ("На столе́.", "Auf dem Tisch.", "Auf dem Tisch liegen Karten und Bauklötze."), ("В тетра́ди.", "Im Heft.", "Timur sagt „под доско́й“.")),
             _f("Что де́лает Да́ша?", "Was macht Dascha?", ("Включа́ет прое́ктор.", "Sie schaltet den Beamer ein."),
                ("Пи́шет на доске́.", "Sie schreibt an die Tafel.", "Davon ist nicht die Rede."), ("Открыва́ет окно́.", "Sie öffnet das Fenster.", "Sie zieht die Vorhänge zu und schaltet den Beamer ein.")),
         ], ordnen=[1, 3, 4, 6, 8]),
]

# Kurse: (Nummer, Gruppe, worauf „portret“ der Autoren zeigt)
KURSE = [("c", "Einführung", "kniga"), ("e", "Einführung", "kniga"), ("i", "Einführung", "kniga"), ("j", "Einführung", "plakat"),
         ("s4", "Russische Beiträge", "p_vygotsky"), ("s5", "Russische Beiträge", "p_luria"), ("s6", "Russische Beiträge", "p_leontyev"), ("s7", "Russische Beiträge", "p_rubinshteyn"),
         ("s9", "Russische Beiträge", "p_galperin"), ("s10", "Russische Beiträge", "p_elkonin")]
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
        ersatz = dict(portret=portraet, **(dict(plakat=portraet) if portraet.startswith("p_") else {}))      # die Autoren nennen das Porträt „plakat“
        for l in mod.LEKTIONEN:
            szenen = [dict(z, blick=ersatz.get(z["blick"], z["blick"])) if z.get("blick") else z for z in l["szenen"]]
            if portraet in ("p_vygotsky", "p_rubinshteyn"):
                szenen = [dict(z, ort=LEKTION_ORT) if z.get("blick") == portraet else z for z in szenen]
                szenen[0] = dict(szenen[0], figuren=dict(szenen[0].get("figuren") or {}, student=STUDENT_BEISEITE))
            GESCHICHTEN.append(dict(l, gruppe=gruppe, szenen=szenen))
        for u in getattr(mod, "UEBUNGEN", []):
            KURS_UEBUNGEN.append(dict(u, gruppe=gruppe, aufgaben=[dict(a, blick=ersatz.get(a["blick"], a["blick"])) if a.get("blick") else a for a in u["aufgaben"]]))


_kurse()

AUFTRAG = dict(stufe="Beim Seminar helfen", titel="Помоги́те на семина́ре", text="Die Professorin bereitet das Seminar vor. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Да́йте мне, пожа́луйста, мел.", de="Geben Sie mir bitte die Kreide.", ziel="mel", hinweis="Kleine Stücke auf der Ablage unter der Tafel.", danach=("Спаси́бо!", "Danke!"), falsch=dict(ruchka="ру́чка ist der Stift. Kreide liegt an der Tafel.")),
    dict(ru="Включи́те прое́ктор.", de="Schalten Sie den Beamer ein.", ziel="proektor", hinweis="Er hängt an der Decke.", danach=("Тепе́рь ви́дно слайд.", "Jetzt sieht man die Folie."), falsch=dict(ekran="экра́н ist die Leinwand. Der Beamer hängt an der Decke.", kompyuter="компью́тер ist der Computer.")),
    dict(ru="Принеси́те ку́клу.", de="Bringen Sie die Puppe.", ziel="kukla", hinweis="Im Spielzeugregal, mit Zöpfen.", danach=("Ребёнок бу́дет рад.", "Das Kind wird sich freuen."), falsch=dict(medved="Das ist der Teddybär. Die Puppe hat Zöpfe.")),
    dict(ru="Возьми́те мяч.", de="Nehmen Sie den Ball.", ziel="myach", hinweis="Rot, unten im Regal.", danach=("Лови́!", "Fang!"), falsch=dict(piramidka="Das ist die Stapelpyramide.")),
    dict(ru="Да́йте мне счёты.", de="Geben Sie mir den Rechenrahmen.", ziel="schyoty", hinweis="Auf dem Tisch in der Mitte: Drähte mit bunten Scheiben.", danach=("Посчита́ем!", "Lasst uns rechnen!"), falsch=dict(kubiki="ку́бики sind die Bauklötze.")),
    dict(ru="Откро́йте уче́бник.", de="Öffnen Sie das Lehrbuch.", ziel="uchebnik", hinweis="Blauer Umschlag auf dem Tisch.", danach=("Страни́ца пять.", "Seite fünf."), falsch=dict(tetrad="тетра́дь ist das Heft.", kniga="Das sind die Bücher im Regal. Das Lehrbuch liegt auf dem Tisch.")),
    dict(ru="Нали́йте чай из ча́йника.", de="Gießen Sie Tee aus der Kanne ein.", ziel="chaynik", hinweis="Auf dem kleinen Tisch am Fenster.", danach=("Горя́чий чай!", "Heißer Tee!"), falsch=dict(chashka="ча́шка ist die Tasse. Gefragt ist die Kanne.")),
    dict(ru="Покажи́те на ка́рте Самарка́нд.", de="Zeigen Sie Samarkand auf der Karte.", ziel="karta", hinweis="Die Landkarte neben der Tür.", danach=("Вот он!", "Da ist es!"), falsch=dict(plakat="Das ist das Poster.", tablitsa="Das ist das Einmaleins.")),
    dict(ru="Прочита́йте, что напи́сано на доске́.", de="Lesen Sie, was an der Tafel steht.", ziel="doska", hinweis="Die große grüne Fläche vorne.", danach=("Па́мять, внима́ние, мышле́ние, речь.", "Gedächtnis, Aufmerksamkeit, Denken, Sprache."), falsch=dict(ekran="Das ist die Leinwand mit der Folie.")),
    dict(ru="Поста́вьте ча́шку на сто́лик.", de="Stellen Sie die Tasse auf das Tischchen.", ziel="stolik", hinweis="Der kleine Tisch mit der Kanne.", danach=("Осторо́жно, горячо́!", "Vorsicht, heiß!"), falsch=dict(stol="Das ist der große Tisch. Gemeint ist das Tischchen mit der Kanne.")),
])


def _b(ru, de, erkl, dazu=(), auch=()):
    return dict(ru=ru, de=de, erkl=erkl, **(dict(dazu=list(dazu)) if dazu else {}), **(dict(auch=list(auch)) if auch else {}))


UEBUNGEN = [
    dict(id="poruchenie", titel="Stell es hin, leg es ab", zeichen="🪑", art="bauen", runde=6, gruppe="Im Seminarraum",
         regel="<p><b>поста́вить</b> (hinstellen) und <b>положи́ть</b> (hinlegen) fragen <b>куда́?</b>: на + <b>Akkusativ</b>. <b>стоя́ть</b> und <b>лежа́ть</b> fragen <b>где?</b>: на + <b>Präpositiv</b>.</p>",
         aufgaben=[
             _b("Поста́вьте ча́шку на стол.", "Stellen Sie die Tasse auf den Tisch.", "на стол – Akkusativ, denn wohin?", dazu=["столе́"]),
             _b("Ча́шка стои́т на столе́.", "Die Tasse steht auf dem Tisch.", "на столе́ – Präpositiv, denn wo?", dazu=["стол"], auch=["На столе́ стои́т ча́шка."]),
             _b("Положи́те кни́гу на по́лку.", "Legen Sie das Buch ins Regal.", "кни́гу und по́лку – Akkusativ: was? wohin?", dazu=["по́лке"]),
             _b("Кни́га лежи́т на по́лке.", "Das Buch liegt im Regal.", "на по́лке – Präpositiv, denn wo?", dazu=["по́лку"], auch=["На по́лке лежи́т кни́га."]),
             _b("Пове́сьте ка́рту на сте́ну.", "Hängen Sie die Karte an die Wand.", "на сте́ну – Akkusativ, denn wohin?", dazu=["стене́"]),
             _b("Ка́рта виси́т на стене́.", "Die Karte hängt an der Wand.", "на стене́ – Präpositiv, denn wo?", dazu=["сте́ну"], auch=["На стене́ виси́т ка́рта."]),
         ]),
] + KURS_UEBUNGEN
