"""Museum von Borodino: Wörter, Drumherum, Raum, vier Lektionen, Aufträge, Übungen. Grammatik: Wer war das? (Instrumental nach был), Genitiv (wessen?), Lermontow zum Nachsprechen.
Raum: werkzeuge/haus_blender/borodino_muzey.py · Fakten und Quellen: werkzeuge/borodino/plan.md · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py borodino_muzey"""
from math import pi

ZIMMER = dict(titel=("Музе́й Бородина́", "Das Borodino-Museum"), praep="в", hin=("Я иду́ в музе́й.", "Ich gehe ins Museum."),
              laden="Die Vitrinen werden poliert …", farbe="#8f4a44", nebenan=["borodino", "vokzal"],
              hinweis="Du bist im Museum am Schlachtfeld. Die Schaustücke sind nachgebaut und zeigen, wie solche Dinge aussahen, sie sind keine Originale. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("portret", "портре́т", "das Porträt", "m", "Э́то портре́т генера́ла.", "Das ist das Porträt eines Generals.", "генера́ла – Genitiv, denn wessen Porträt?"),
    ("karta", "ка́рта", "die Karte", "f", "Посмотри́ на ка́рту!", "Schau auf die Karte!", "на ка́рту – Akkusativ, denn wohin schaust du?"),
    ("stikhotvorenie", "стихотворе́ние", "das Gedicht", "n", "Ма́ша чита́ет стихотворе́ние.", "Mascha liest das Gedicht.", "стихотворе́ние – Akkusativ, sächlich: wie im Nominativ."),
    ("maket", "маке́т", "das Modell", "m", "На маке́те видна́ река́.", "Auf dem Modell sieht man den Fluss.", "на маке́те – Präpositiv, denn wo? видна́ – Kurzform, weiblich wie река́."),
    ("soldatik", "солда́тики", "die Spielfiguren (Soldaten)", "pl", "Солда́тики стоя́т ряда́ми.", "Die Figuren stehen in Reihen.", "ряда́ми – in Reihen: Instrumental Mehrzahl."),
    ("flazhok", "флажо́к", "das Fähnchen", "m", "Кра́сный флажо́к на холме́.", "Ein rotes Fähnchen auf dem Hügel.", "флажо́к ist die Verkleinerung von флаг."),
    ("mundir", "мунди́р", "die Uniform", "m", "Э́то ста́рый мунди́р.", "Das ist eine alte Uniform.", "мунди́р ist männlich, deshalb ста́рый."),
    ("kiver", "ки́вер", "der Tschako (hoher Helm)", "m", "Ки́вер о́чень высо́кий.", "Der Tschako ist sehr hoch.", "ки́вер ist männlich: высо́кий."),
    ("sablya", "са́бля", "der Säbel", "f", "Са́бля лежи́т в витри́не.", "Der Säbel liegt in der Vitrine.", "в витри́не – Präpositiv, denn wo? Endung -а → -е."),
    ("ruzhyo", "ружьё", "das Gewehr", "n", "Ружьё дли́нное и тяжёлое.", "Das Gewehr ist lang und schwer.", "ружьё ist sächlich: дли́нное, тяжёлое."),
    ("pushka", "пу́шка", "die Kanone", "f", "Пу́шка стои́т в углу́.", "Die Kanone steht in der Ecke.", "в углу́ – Präpositiv mit Sonderendung -у́."),
    ("baraban", "бараба́н", "die Trommel", "m", "Бараба́н кра́сный.", "Die Trommel ist rot.", "бараба́н ist männlich: кра́сный."),
    ("znamya", "зна́мя", "die Fahne (das Banner)", "n", "Зна́мя виси́т на дре́вке.", "Das Banner hängt an der Stange.", "зна́мя ist sächlich, obwohl es auf -я endet. на дре́вке – Präpositiv."),
    ("kareta", "каре́та", "die Kutsche", "f", "В каре́те е́здил Куту́зов.", "Mit der Kutsche fuhr Kutusow.", "в каре́те – Präpositiv; е́здить – fahren (öfter)."),
    ("medal", "меда́ль", "die Medaille", "f", "Меда́ль за хра́брость.", "Eine Medaille für Tapferkeit.", "за хра́брость – Akkusativ, denn wofür?"),
    ("vitrina", "витри́на", "die Vitrine", "f", "Не тро́гай витри́ну!", "Fass die Vitrine nicht an!", "витри́ну – Akkusativ, denn was? Endung -а → -у."),
]

U = [
    ("stena", "стена́", "die Wand", "f", "На стене́ портре́ты.", "An der Wand hängen Porträts.", "на стене́ – Präpositiv, denn wo? Endung -а́ → -е́."),
    ("potolok", "потоло́к", "die Decke", "m", "Потоло́к высо́кий.", "Die Decke ist hoch.", "потоло́к ist männlich: высо́кий."),
    ("pol", "пол", "der Fußboden", "m", "Пол скрипи́т.", "Der Boden knarrt.", "пол ist männlich."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус тёмный.", "Die Fußleiste ist dunkel.", "тёмный – männlich wie пли́нтус."),
    ("okno", "окно́", "das Fenster", "n", "За окно́м по́ле.", "Hinter dem Fenster ist das Feld.", "за окно́м – Instrumental, denn wo? за (hinter)."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Не сади́сь на подоко́нник!", "Setz dich nicht auf die Fensterbank!", "на подоко́нник – Akkusativ, denn wohin?"),
    ("dver", "дверь", "die Tür", "f", "Дверь откры́та.", "Die Tür ist offen.", "дверь ist weiblich: откры́та."),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Што́ры закры́ты от со́лнца.", "Die Vorhänge sind wegen der Sonne zugezogen.", "от со́лнца – Genitiv, denn от (vor, von) verlangt ihn."),
    ("karniz", "карни́з", "die Gardinenstange", "m", "Што́ры вися́т на карни́зе.", "Die Vorhänge hängen an der Stange.", "на карни́зе – Präpositiv, denn wo? Endung -е."),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Батаре́я тёплая.", "Der Heizkörper ist warm.", "тёплая – weiblich wie батаре́я."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Schalter ist an der Tür.", "у две́ри – Genitiv, denn у (bei) verlangt ihn."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка в углу́.", "Die Steckdose ist in der Ecke.", "в углу́ – Präpositiv mit Sonderendung -у́."),
    ("lyustra", "лю́стра", "der Kronleuchter", "f", "Лю́стра све́тит я́рко.", "Der Leuchter scheint hell.", "я́рко – hell (wie?)."),
    ("tablichka", "табли́чка", "das Schildchen", "f", "Прочита́й табли́чку.", "Lies das Schild.", "табли́чку – Akkusativ, denn was?"),
    ("postament", "постаме́нт", "das Podest", "m", "Мунди́ры стоя́т на постаме́нте.", "Die Uniformen stehen auf einem Podest.", "на постаме́нте – Präpositiv, denn wo?"),
    ("yadro", "ядро́", "die Kanonenkugel", "n", "Тяжёлое ядро́.", "Eine schwere Kugel.", "тяжёлое – sächlich wie ядро́."),
    ("pistolet", "пистоле́т", "die Pistole", "m", "Пистоле́т в витри́не.", "Die Pistole liegt in der Vitrine.", "в витри́не – Präpositiv, denn wo?"),
    ("koleso", "колесо́", "das Rad", "n", "У каре́ты больши́е колёса.", "Die Kutsche hat große Räder.", "у каре́ты – Genitiv; Mehrzahl колёса mit ё."),
    ("kanat", "кана́т", "die Absperrkordel", "m", "За кана́т нельзя́!", "Hinter die Kordel darf man nicht!", "за кана́т – Akkusativ, denn wohin?"),
    ("kassa", "ка́сса", "die Kasse", "f", "Биле́ты мо́жно купи́ть в ка́ссе.", "Karten kann man an der Kasse kaufen.", "в ка́ссе – Präpositiv, denn wo?"),
    ("bilet", "биле́т", "die Eintrittskarte", "m", "Вот ваш биле́т.", "Hier ist Ihre Karte.", "биле́т ist männlich: ваш."),
    ("kniga", "кни́га", "das Buch", "f", "Э́та кни́га о 1812 го́де.", "Dieses Buch handelt vom Jahr 1812.", "о го́де – Präpositiv, denn о (über) verlangt ihn."),
    ("obyavlenie", "объявле́ние", "der Aushang", "n", "На объявле́нии напи́сано «Ти́хо».", "Auf dem Aushang steht „Ruhe“.", "на объявле́нии – Präpositiv; bei -ие endet er auf -ии."),
    ("skameyka", "скаме́йка", "die Bank", "f", "Ся́дьте на скаме́йку.", "Setzen Sie sich auf die Bank.", "на скаме́йку – Akkusativ, denn wohin?"),
    ("kovyor", "ковёр", "der Teppich", "m", "Ковёр кра́сный.", "Der Teppich ist rot.", "ковёр → на ковре́: das ё fällt weg."),
    ("urna", "у́рна", "der Abfalleimer", "f", "Брось биле́т в у́рну.", "Wirf die Karte in den Abfalleimer.", "в у́рну – Akkusativ, denn wohin?"),
    ("tsvetok", "цвето́к", "die Pflanze", "m", "Цвето́к стои́т у окна́.", "Die Pflanze steht am Fenster.", "у окна́ – Genitiv, denn у verlangt ihn."),
    ("gid", "экскурсово́д", "die Führerin", "m", "Экскурсово́д жда́ла нас у две́ри.", "Die Führerin wartete an der Tür auf uns.", "экскурсово́д ist grammatisch männlich; bei einer Frau steht das Verb oft weiblich: жда́ла."),
    ("masha", "Ма́ша", "Mascha", "f", "Ма́ша смо́трит на маке́т.", "Mascha schaut auf das Modell.", "на маке́т – Akkusativ, denn wohin schaut sie?"),
    ("papa", "па́па", "Papa", "m", "Па́па покупа́ет биле́ты.", "Papa kauft die Karten.", "па́па ist männlich, obwohl es auf -а endet."),
]

_F = dict(gid=dict(x=2.7, z=-1.6, ry=1.0), masha=dict(x=3.6, z=-1.2, ry=0.6), papa=dict(x=5.1, z=-1.35, ry=-0.7))


def _g(gx, gz, gry, mx, mz, mry, px, pz, pry):
    return dict(gid=dict(x=gx, z=gz, ry=gry), masha=dict(x=mx, z=mz, ry=mry), papa=dict(x=px, z=pz, ry=pry))


MITTE = _g(3.0, -1.35, 1.5, 3.8, -1.15, 3.0, 5.0, -1.35, -2.2)
AN_PORTRAIT = _g(1.2, -5.7, 0.7, 0.65, -6.0, 0.9, 4.3, -5.4, -0.7)
AN_MODELL = _g(2.4, -3.4, 1.4, 3.6, -2.2, 3.0, 5.0, -2.2, -2.9)
AN_GEDICHT = _g(0.55, -3.0, 0.5, 1.2, -2.65, 0.9, 0.9, -0.7, 2.3)
AN_KARETA = _g(2.6, -1.8, 0.9, 3.0, -3.35, 0.4, 5.0, -1.35, -1.6)

# Kameras der Lektionen: die Sprechenden mit Kopf im Bild, nichts Wichtiges verdeckt
O_PORTRAIT = dict(x=2.6, z=-2.9, auf=dict(x=2.6, y=1.75, z=-7.0))
O_GEDICHT = dict(x=2.7, z=-1.7, auf=dict(x=0.0, y=1.85, z=-1.7))
O_KASSE = dict(x=4.2, z=-2.6, auf=dict(x=4.1, y=1.1, z=-0.7))
O_KARETA = dict(x=4.2, z=-1.9, auf=dict(x=1.0, y=0.9, z=-4.1))

RAUM = dict(
    start=dict(x=4.6, z=-0.7, dreh=0.08, neig=-0.06), boden="pol", helligkeit=1.4, raster=1.0, grenzen=[0.3, -6.6, 8.7, -0.3],
    orte=[dict(ru="Весь зал", de="ganzer Saal"), dict(ru="Портре́ты", de="die Porträts", x=2.5, z=-4.7, dreh=0, neig=0.12),
          dict(ru="Маке́т", de="das Modell", x=4.5, z=-1.9, dreh=0, neig=-0.34), dict(ru="Мунди́ры", de="die Uniformen", x=7.4, z=-4.9, dreh=0, neig=-0.02),
          dict(ru="Витри́на", de="die Vitrine", x=5.8, z=-2.8, dreh=-pi / 2, neig=-0.4), dict(ru="Каре́та", de="die Kutsche", x=4.2, z=-1.9, auf=dict(x=1.0, y=0.9, z=-4.1)),
          dict(ru="Ка́сса", de="die Kasse", x=4.2, z=-2.6, auf=dict(x=4.1, y=1.1, z=-0.7))],
    spiegel=[4.5, 3.2, -3.5],
    figuren=dict(
        gid=dict(name="А́нна Па́вловна", stimme="weiblich", frau=True, haar="#8a6a4a", oben="#3f6b4c", hose="#3a3f4a", **_F["gid"]),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, **_F["masha"]),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", **_F["papa"])),
)

Q_KUT = ["Кутузов (Википедия)", "https://ru.wikipedia.org/wiki/Кутузов,_Михаил_Илларионович"]
Q_BAG = ["Багратион (Википедия)", "https://ru.wikipedia.org/wiki/Багратион,_Пётр_Иванович"]
Q_BAR = ["Баркла́й де Толли (Знание.Вики)", "https://znanierussia.ru/articles/Баркла́й_де_Толли,_Михаил_Богданович"]
Q_LER = ["Лермонтов, «Бородино» (Викитека)", "https://ru.wikisource.org/wiki/Бородино_(Лермонтов)"]
Q_TOL = ["«Война и мир» (Википедия)", "https://ru.wikipedia.org/wiki/Война_и_мир"]
Q_MUS = ["Бородинский музей-заповедник (Википедия)", "https://ru.wikipedia.org/wiki/Бородинский_военно-исторический_музей-заповедник"]


def _s(ru, de, wer=None, blick=None, ort=None, figuren=None):
    d = dict(ru=ru, de=de)
    for k, v in (("wer", wer), ("blick", blick), ("ort", ort), ("figuren", figuren)):
        if v is not None:
            d[k] = v
    return d


GESCHICHTEN = [
    dict(id="lyudi", ru="Три генера́ла", de="Drei Heerführer", zeichen="🎖️", thema="Kutusow, Bagration, Barclay de Tolly", quellen=[Q_KUT, Q_BAG, Q_BAR],
         szenen=[
             _s("Кто на э́тих портре́тах?", "Wer ist auf diesen Porträts?", wer="masha", ort=O_PORTRAIT, figuren=AN_PORTRAIT),
             _s("Сле́ва – Михаи́л Куту́зов.", "Links ist Michail Kutusow.", wer="gid", ort=O_PORTRAIT),
             _s("Он стал главнокома́ндующим в а́вгусте.", "Er wurde im August Oberbefehlshaber.", wer="gid", ort=O_PORTRAIT),
             _s("Ему́ бы́ло мно́го лет.", "Er war schon alt.", wer="papa", ort=O_PORTRAIT),
             _s("В 1813 году́ он у́мер.", "Er starb im Jahr 1813.", wer="gid", ort=O_PORTRAIT),
             _s("В сере́дине – Пётр Багратио́н.", "In der Mitte ist Pjotr Bagration.", wer="gid", ort=O_PORTRAIT),
             _s("Он кома́ндовал 2-й а́рмией.", "Er befehligte die zweite Armee.", wer="gid", ort=O_PORTRAIT),
             _s("При Бородине́ его́ тяжело́ ра́нили.", "Bei Borodino wurde er schwer verwundet.", wer="gid", blick="karta", ort=O_PORTRAIT),
             _s("Че́рез не́сколько неде́ль он у́мер.", "Einige Wochen später starb er.", wer="gid", ort=O_PORTRAIT),
             _s("Спра́ва – Баркла́й де То́лли.", "Rechts ist Barclay de Tolly.", wer="gid", ort=O_PORTRAIT),
             _s("Он был вое́нным мини́стром.", "Er war Kriegsminister.", wer="gid", ort=O_PORTRAIT),
             _s("И кома́ндовал 1-й а́рмией.", "Und er befehligte die erste Armee.", wer="gid", ort=O_PORTRAIT),
             _s("Тепе́рь я их запо́мню.", "Jetzt werde ich sie mir merken.", wer="masha", ort=O_PORTRAIT),
         ],
         fragen=[
             ("Кто стал главнокома́ндующим?", "Wer wurde Oberbefehlshaber?", ("Куту́зов.", "Kutusow."), [("Багратио́н.", "Bagration.", "Er führte eine der beiden Armeen."), ("Баркла́й.", "Barclay.", "Er war früher Kriegsminister.")]),
             ("Когда́ у́мер Куту́зов?", "Wann starb Kutusow?", ("В 1813 году́.", "Im Jahr 1813."), [("В 1812 году́.", "Im Jahr 1812.", "Im Jahr der Schlacht starb ein anderer."), ("В 1837 году́.", "Im Jahr 1837.", "Das ist das Jahr des Gedichts.")]),
             ("Кто был вое́нным мини́стром?", "Wer war Kriegsminister?", ("Баркла́й де То́лли.", "Barclay de Tolly."), [("Куту́зов.", "Kutusow.", "Er war Oberbefehlshaber."), ("Багратио́н.", "Bagration.", "Er befehligte die zweite Armee.")]),
             ("Что случи́лось с Багратио́ном?", "Was geschah mit Bagration?", ("Его́ ра́нили, и он у́мер.", "Er wurde verwundet und starb."), [("Он стал мини́стром.", "Er wurde Minister.", "Minister war ein anderer."), ("Он уе́хал в Пари́ж.", "Er fuhr nach Paris.", "Davon ist nicht die Rede.")]),
         ], ordnen=[2, 3, 6, 10]),
    dict(id="stikhi", ru="Скажи́-ка, дя́дя", de="Sag doch, Onkel", zeichen="📜", thema="Lermontows Gedicht „Borodino“ (1837)", quellen=[Q_LER],
         szenen=[
             _s("Ма́ша, ты зна́ешь э́тот стих?", "Mascha, kennst du dieses Gedicht?", wer="papa", ort=O_GEDICHT, figuren=AN_GEDICHT),
             _s("Нет. Кто его́ написа́л?", "Nein. Wer hat es geschrieben?", wer="masha", ort=O_GEDICHT),
             _s("Ле́рмонтов, в 1837 году́.", "Lermontow, im Jahr 1837.", wer="gid", ort=O_GEDICHT),
             _s("Э́то разгово́р молодо́го челове́ка со ста́рым солда́том.", "Es ist das Gespräch eines jungen Mannes mit einem alten Soldaten.", wer="gid", ort=O_GEDICHT),
             _s("«Скажи́-ка, дя́дя, ведь не да́ром»,", "„Sag doch, Onkel, es war doch nicht umsonst,“", wer="papa", ort=O_GEDICHT),
             _s("«Москва́, спалённая пожа́ром,»", "„dass Moskau, vom Brand versengt,“", wer="papa", ort=O_GEDICHT),
             _s("«Францу́зу отдана́?»", "„dem Franzosen überlassen wurde?“", wer="papa", ort=O_GEDICHT),
             _s("«Ведь бы́ли ж схва́тки боевы́е,»", "„Es gab doch Kämpfe,“", wer="gid", ort=O_GEDICHT),
             _s("«Да, говоря́т, ещё каки́е!»", "„ja, man sagt, und was für welche!“", wer="gid", ort=O_GEDICHT),
             _s("«Неда́ром по́мнит вся Росси́я»", "„Nicht umsonst erinnert sich ganz Russland“", wer="gid", ort=O_GEDICHT),
             _s("«Про день Бородина́!»", "„an den Tag von Borodino!“", wer="gid", ort=O_GEDICHT),
             _s("Тепе́рь я зна́ю нача́ло наизу́сть.", "Jetzt kann ich den Anfang auswendig.", wer="masha", ort=O_GEDICHT),
         ],
         fragen=[
             ("Кто написа́л «Бородино́»?", "Wer hat „Borodino“ geschrieben?", ("Ле́рмонтов.", "Lermontow."), [("Толсто́й.", "Tolstoi.", "Tolstoi hat einen Roman geschrieben."), ("Куту́зов.", "Kutusow.", "Er war Heerführer.")]),
             ("Когда́ э́то бы́ло напи́сано?", "Wann wurde es geschrieben?", ("В 1837 году́.", "Im Jahr 1837."), [("В 1812 году́.", "Im Jahr 1812.", "Da fand die Schlacht statt, das Gedicht kam später."), ("В 1941 году́.", "Im Jahr 1941.", "Das ist das Jahr des zweiten Krieges hier.")]),
             ("С кем говори́т молодо́й челове́к?", "Mit wem spricht der junge Mann?", ("Со ста́рым солда́том.", "Mit einem alten Soldaten."), [("С Наполео́ном.", "Mit Napoleon.", "Er spricht mit jemandem, der dabei war."), ("С ма́мой.", "Mit der Mama.", "Die Anrede ist дя́дя, Onkel.")]),
             ("Кому́ отдана́ Москва́?", "Wem wurde Moskau überlassen?", ("Францу́зу.", "Dem Franzosen."), [("Англича́нам.", "Den Engländern.", "Die Zeile nennt ein anderes Volk."), ("Куту́зову.", "Kutusow.", "Er gab die Stadt auf, er bekam sie nicht.")]),
         ], ordnen=[5, 6, 7, 10]),
    dict(id="tolstoy", ru="Пьер на батаре́е", de="Pierre auf der Batterie", zeichen="📖", thema="Tolstois „Krieg und Frieden“, stark vereinfacht", quellen=[Q_TOL],
         szenen=[
             _s("А Толсто́й то́же писа́л о Бородине́?", "Hat auch Tolstoi über Borodino geschrieben?", wer="masha", blick="kniga", ort=O_KASSE, figuren=MITTE),
             _s("Да, в рома́не «Война́ и мир».", "Ja, in dem Roman „Krieg und Frieden“.", wer="gid", blick="kniga", ort=O_KASSE),
             _s("Там есть геро́й по и́мени Пьер.", "Dort gibt es einen Helden namens Pierre.", wer="gid", blick="kniga", ort=O_KASSE),
             _s("Пьер не солда́т.", "Pierre ist kein Soldat.", wer="papa", blick="mundir", ort=3),
             _s("Он прие́хал посмотре́ть на сраже́ние.", "Er kam, um die Schlacht anzusehen.", wer="gid", blick="maket", ort=2, figuren=AN_MODELL),
             _s("Он был в бе́лой шля́пе.", "Er trug einen weißen Hut.", wer="gid", blick="maket", ort=2),
             _s("И пошёл на батаре́ю Рае́вского.", "Und er ging zur Rajewski-Batterie.", wer="gid", blick="maket", ort=2),
             _s("Там он уви́дел настоя́щую войну́.", "Dort sah er den wirklichen Krieg.", wer="gid", blick="maket", ort=2),
             _s("Ему́ ста́ло стра́шно.", "Er bekam Angst.", wer="gid"),
             _s("Толсто́й хоте́л показа́ть: война́ – не пара́д.", "Tolstoi wollte zeigen: Krieg ist keine Parade.", wer="papa", blick="kniga", ort=O_KASSE, figuren=MITTE),
             _s("Я хочу́ прочита́ть э́ту кни́гу.", "Ich möchte dieses Buch lesen.", wer="masha", blick="kniga", ort=O_KASSE),
         ],
         fragen=[
             ("Как называ́ется рома́н?", "Wie heißt der Roman?", ("«Война́ и мир».", "„Krieg und Frieden“."), [("«Бородино́».", "„Borodino“.", "Das ist das Gedicht."), ("«Мёртвые ду́ши».", "„Tote Seelen“.", "Ein anderer Autor, ein anderes Thema.")]),
             ("Кто тако́й Пьер?", "Wer ist Pierre?", ("Геро́й рома́на.", "Ein Held des Romans."), [("Францу́зский генера́л.", "Ein französischer General.", "Er ist kein Soldat."), ("Экскурсово́д.", "Der Führer.", "Er lebt nur im Buch.")]),
             ("Куда́ он пошёл?", "Wohin ging er?", ("На батаре́ю Рае́вского.", "Zur Rajewski-Batterie."), [("В монасты́рь.", "Ins Kloster.", "Das Kloster gehört zu einer anderen Geschichte."), ("В Пари́ж.", "Nach Paris.", "Er blieb auf dem Feld.")]),
             ("Что он почу́вствовал?", "Was empfand er?", ("Страх.", "Angst."), [("Ра́дость.", "Freude.", "Er sah den wirklichen Krieg."), ("Ску́ку.", "Langeweile.", "Langweilig war es nicht.")]),
         ], ordnen=[3, 5, 7, 9]),
    dict(id="muzey", ru="Пе́рвый раз в музе́е", de="Zum ersten Mal im Museum", zeichen="🎫", thema="Eintrittskarten, Regeln, die Kutsche", quellen=[Q_MUS],
         szenen=[
             _s("Здра́вствуйте! Ско́лько сто́ит биле́т?", "Guten Tag! Was kostet eine Karte?", wer="papa", blick="kassa", ort=O_KASSE, figuren=MITTE),
             _s("Оди́н взро́слый и оди́н де́тский?", "Eine für Erwachsene und eine für Kinder?", wer="gid", blick="bilet", ort=O_KASSE),
             _s("Да, пожа́луйста.", "Ja, bitte.", wer="papa", ort=O_KASSE),
             _s("Ру́ками ничего́ не тро́гать!", "Nichts anfassen!", wer="gid", blick="obyavlenie", ort=O_KASSE),
             _s("Кака́я краси́вая каре́та!", "Was für eine schöne Kutsche!", wer="masha", blick="kareta", ort=O_KARETA, figuren=AN_KARETA),
             _s("В тако́й каре́те е́здил Куту́зов.", "In so einer Kutsche fuhr Kutusow.", wer="gid", blick="kareta", ort=O_KARETA),
             _s("Настоя́щую мо́жно уви́деть в музе́е.", "Die echte kann man im Museum sehen.", wer="gid", blick="kareta", ort=O_KARETA),
             _s("А э́то что за бараба́н?", "Und was ist das für eine Trommel?", wer="masha", blick="baraban"),
             _s("Бараба́нщики подава́ли сигна́лы.", "Die Trommler gaben Signale.", wer="gid", blick="baraban"),
             _s("Ма́ша, пойдём к маке́ту.", "Mascha, gehen wir zum Modell.", wer="papa", blick="maket", ort=2),
             _s("Здесь видна́ вся би́тва.", "Hier sieht man die ganze Schlacht.", wer="masha", blick="maket", ort=2, figuren=AN_MODELL),
         ],
         fragen=[
             ("Что покупа́ет па́па?", "Was kauft Papa?", ("Биле́ты.", "Eintrittskarten."), [("Кни́гу.", "Ein Buch.", "Er fragt nach dem Preis einer Karte."), ("Бараба́н.", "Eine Trommel.", "Die Trommel ist ein Ausstellungsstück.")]),
             ("Что нельзя́ де́лать?", "Was darf man nicht tun?", ("Тро́гать ве́щи рука́ми.", "Die Sachen anfassen."), [("Смотре́ть на маке́т.", "Auf das Modell schauen.", "Schauen ist erlaubt."), ("Говори́ть с ги́дом.", "Mit der Führerin reden.", "Fragen darf man.")]),
             ("Кто е́здил в тако́й каре́те?", "Wer fuhr in so einer Kutsche?", ("Куту́зов.", "Kutusow."), [("Пьер.", "Pierre.", "Er ist eine Romanfigur."), ("Ле́рмонтов.", "Lermontow.", "Er schrieb das Gedicht später.")]),
             ("Что пока́зывает маке́т?", "Was zeigt das Modell?", ("Би́тву.", "Die Schlacht."), [("Москву́.", "Moskau.", "Es zeigt Fluss, Hügel und Soldaten."), ("Музе́й.", "Das Museum.", "Das Modell zeigt das Feld.")]),
         ], ordnen=[1, 5, 8, 10]),
]


def _a(ru, de, ziel, hinweis, danach, **falsch):
    return dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach, falsch=falsch)


AUFTRAG = dict(stufe="Rallye durchs Museum", titel="Музе́йная викто́рина", text="Anna Pawlowna stellt dir Aufgaben. Hör zu und tippe an, was sie meint.", runde=8, aufgaben=[
    _a("Найди́ стихотворе́ние Ле́рмонтова.", "Finde Lermontows Gedicht.", "stikhotvorenie", "Die große Tafel an der Westwand, bei der Tür.", ("Да, э́то «Бородино́».", "Ja, das ist „Borodino“."), karta="Das ist die Karte."),
    _a("Где маке́т би́твы?", "Wo ist das Modell der Schlacht?", "maket", "Der große Tisch mit grüner Platte in der Mitte.", ("Вот он, с реко́й и холма́ми.", "Da ist es, mit Fluss und Hügeln."), karta="Die Karte hängt an der Wand, gesucht ist das Modell."),
    _a("Покажи́ флажо́к.", "Zeig ein Fähnchen.", "flazhok", "Auf dem Modell, rot oder blau.", ("Флажки́ пока́зывают пози́ции.", "Die Fähnchen zeigen die Stellungen."), znamya="Das ist das große Banner."),
    _a("Найди́ ки́вер.", "Finde einen Tschako.", "kiver", "Die hohen schwarzen Helme auf den Uniformen.", ("Высо́кий ки́вер!", "Ein hoher Tschako!"), mundir="Das ist die Uniform darunter."),
    _a("Где са́бля?", "Wo ist der Säbel?", "sablya", "In der Vitrine, gebogen.", ("Да, в витри́не.", "Ja, in der Vitrine."), ruzhyo="Das ist das Gewehr."),
    _a("Покажи́ бараба́н.", "Zeig die Trommel.", "baraban", "Rot, auf drei Beinen.", ("Бум-бум!", "Bumm-bumm!")),
    _a("В чём е́здил Куту́зов?", "Womit fuhr Kutusow?", "kareta", "Der große dunkle Wagen im Westen.", ("Пра́вильно, в каре́те.", "Richtig, in der Kutsche."), koleso="Das ist nur das Rad."),
    _a("Где зна́мя?", "Wo ist die Fahne?", "znamya", "An einer Stange in der Nordwestecke.", ("Зна́мя – си́мвол полка́.", "Die Fahne ist das Zeichen eines Regiments."), flazhok="Das ist nur ein Fähnchen."),
    _a("Найди́ меда́ль.", "Finde eine Medaille.", "medal", "In der Vitrine, mit rotem oder blauem Band.", ("Меда́ль за хра́брость.", "Eine Medaille für Tapferkeit.")),
    _a("Где мо́жно купи́ть биле́т?", "Wo kann man eine Karte kaufen?", "kassa", "Der Tresen neben der Tür.", ("В ка́ссе.", "An der Kasse."), bilet="Das ist schon die Karte."),
    _a("Покажи́ портре́т.", "Zeig ein Porträt.", "portret", "An der Nordwand, mit Goldrahmen.", ("Краси́вый портре́т.", "Ein schönes Porträt."), tablichka="Das ist nur das Namensschild."),
    _a("Где мунди́р?", "Wo ist eine Uniform?", "mundir", "Die drei Figuren auf dem Podest rechts.", ("Зелёный и си́ний.", "Grün und blau.")),
])

REGEL_INST = ("<p>Nach <b>был</b>, <b>стал</b> steht der Beruf oder Rang im <b>Instrumental</b>.</p><table><tr><td>генера́л</td><td>был генера́л<b>ом</b></td></tr><tr><td>мини́стр</td><td>был мини́стр<b>ом</b></td></tr>"
              "<tr><td>мона́хиня</td><td>ста́ла мона́хин<b>ей</b></td></tr></table>")
REGEL_GEN = ("<p><b>Wessen?</b> Das zweite Wort steht im <b>Genitiv</b>: портре́т генера́л<b>а</b> (das Porträt des Generals), музе́й Бороди́н<b>а́</b>.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="kem", titel="Wer war was?", zeichen="🎖️", art="luecke", regel=REGEL_INST, runde=7, aufgaben=[
        _l("Куту́зов был ….", "Kutusow war Oberbefehlshaber.", "главнокома́ндующим", "Nach был steht der Instrumental.", ("главнокома́ндующий", "der Oberbefehlshaber", "Das ist die Grundform."), ("главнокома́ндующего", "des Oberbefehlshabers", "Genitiv passt nach был nicht.")),
        _l("Баркла́й был мини́стр….", "Barclay war Minister.", "ом", "Instrumental: мини́стр → мини́стром.", ("а", "-а (Genitiv)", "Nach был steht der Instrumental."), ("у", "-у (Dativ)", "Der Dativ passt nicht.")),
        _l("Тучко́в был ….", "Tutschkow war General.", "генера́лом", "Nach был steht der Instrumental.", ("генера́л", "der General", "Die Grundform steht hier nicht nach был."), ("генера́лу", "dem General", "Der Dativ passt nicht.")),
        _l("Маргари́та ста́ла ….", "Margarita wurde Nonne.", "мона́хиней", "стать + Instrumental: мона́хиня → мона́хиней.", ("мона́хиню", "die Nonne (Akkusativ)", "Nach стать steht der Instrumental."), ("мона́хиня", "die Nonne", "Die Grundform passt nicht.")),
        _l("Ле́рмонтов был ….", "Lermontow war Dichter.", "поэ́том", "Instrumental nach был: поэ́т → поэ́том.", ("поэ́та", "des Dichters", "Genitiv passt nicht."), ("поэ́ту", "dem Dichter", "Dativ passt nicht.")),
        _l("Пьер не был ….", "Pierre war kein Soldat.", "солда́том", "Nach не был steht der Instrumental: солда́т → солда́том.", ("солда́ты", "Soldaten", "Er ist eine Person."), ("солда́ту", "dem Soldaten", "Dativ passt nicht.")),
        _l("Толсто́й стал вели́ким ….", "Tolstoi wurde ein großer Schriftsteller.", "писа́телем", "стал + Instrumental: писа́тель → писа́телем.", ("писа́тель", "der Schriftsteller", "Die Grundform passt nicht."), ("писа́теля", "des Schriftstellers", "Genitiv passt nicht.")),
    ]),
    dict(id="chey", titel="Wessen ist das?", zeichen="🖼️", art="luecke", regel=REGEL_GEN, runde=7, aufgaben=[
        _l("Э́то портре́т ….", "Das ist das Porträt eines Generals.", "генера́ла", "Genitiv, denn wessen Porträt?", ("генера́л", "der General", "Das ist die Grundform."), ("генера́лу", "dem General", "Das ist der Dativ.")),
        _l("Э́то мунди́р ….", "Das ist die Uniform eines Soldaten.", "солда́та", "Genitiv: солда́т → солда́та.", ("солда́том", "mit dem Soldaten", "Instrumental passt nicht."), ("солда́ту", "dem Soldaten", "Dativ passt nicht.")),
        _l("День … по́мнит вся Росси́я.", "Ganz Russland erinnert sich an den Tag von Borodino.", "Бородина́", "Genitiv: Бородино́ → Бородина́.", ("Бородино́", "Borodino", "Nach день (wessen Tag?) steht der Genitiv."), ("Бородине́", "in Borodino", "Das ist der Präpositiv.")),
        _l("Колёса … больши́е.", "Die Räder der Kutsche sind groß.", "каре́ты", "Genitiv: каре́та → каре́ты.", ("каре́ту", "die Kutsche (Akkusativ)", "Nach колёса (wessen?) steht der Genitiv."), ("каре́та", "die Kutsche", "Das ist die Grundform.")),
        _l("Музе́й стои́т недалеко́ от ….", "Das Museum steht unweit des Feldes.", "по́ля", "от + Genitiv: по́ле → по́ля.", ("по́ле", "das Feld", "Nach от steht der Genitiv."), ("по́лю", "dem Feld", "Dativ passt nicht.")),
        _l("Э́то кни́га ….", "Das ist ein Buch von Tolstoi.", "Толсто́го", "Толсто́й wird wie ein Adjektiv gebeugt: Genitiv Толсто́го.", ("Толсто́й", "Tolstoi", "Das ist die Grundform."), ("Толсто́му", "an Tolstoi", "Das ist der Dativ.")),
        _l("Вот вход в музе́й ….", "Hier ist der Eingang ins Borodino-Museum.", "Бородина́", "Genitiv: музе́й Бородина́.", ("Бородино́", "Borodino", "Wessen Museum? Genitiv."), ("Бородино́м", "mit Borodino", "Instrumental passt nicht.")),
    ]),
    dict(id="stih", titel="Lermontow zum Zusammensetzen", zeichen="📜", art="bauen", runde=7, regel="<p>Lege die Zeile aus den Wörtern, wie sie im Gedicht steht.</p>", aufgaben=[
        dict(ru="Скажи́-ка, дя́дя, ведь не да́ром.", de="Sag doch, Onkel, es war doch nicht umsonst.", dazu=["тётя"], namen=[], auch=[], erkl="скажи́-ка – freundliche Bitte: sag doch mal."),
        dict(ru="Москва́, спалённая пожа́ром.", de="Moskau, vom Brand versengt.", dazu=["пожа́р"], auch=[], erkl="пожа́ром – Instrumental, denn wodurch?"),
        dict(ru="Францу́зу отдана́?", de="Dem Franzosen überlassen?", dazu=["Францу́з"], auch=[], erkl="Францу́зу – Dativ, denn wem?"),
        dict(ru="Ведь бы́ли ж схва́тки боевы́е.", de="Es gab doch Kämpfe.", dazu=["была́"], auch=[], erkl="бы́ли – Mehrzahl wie схва́тки."),
        dict(ru="Да, говоря́т, ещё каки́е!", de="Ja, man sagt, und was für welche!", dazu=["како́й"], auch=[], erkl="каки́е – Mehrzahl."),
        dict(ru="Неда́ром по́мнит вся Росси́я.", de="Nicht umsonst erinnert sich ganz Russland.", dazu=["весь"], auch=[], erkl="вся – weiblich wie Росси́я."),
        dict(ru="Про день Бородина́!", de="An den Tag von Borodino!", dazu=["Бородино́"], auch=[], erkl="Бородина́ – Genitiv, denn wessen Tag?"),
    ]),
]
