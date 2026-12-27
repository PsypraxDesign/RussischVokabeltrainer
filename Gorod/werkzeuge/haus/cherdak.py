"""Dachboden (черда́к): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Grammatik: die Vergangenheit, ра́ньше – сейча́с.
Raum: werkzeuge/haus_blender/cherdak.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py cherdak"""
from math import pi

ZIMMER = dict(titel=("Черда́к", "Dachboden"), praep="на", hin=("Я иду́ на черда́к.", "Ich gehe auf den Dachboden."),
              laden="Die Dachluke klemmt noch …", farbe="#8a5a3a", nebenan=["masterskaya", "sportzal", "zimniy_sad"],
              hinweis="Schau dich auf dem Dachboden um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("sunduk", "сунду́к", "die Truhe", "m", "Пла́тье лежи́т в сундуке́.", "Das Kleid liegt in der Truhe.", "в сундуке́ – Präpositiv, denn wo? Die Betonung wandert ans Ende: сунду́к → сундуке́."),
    ("chemodan", "чемода́н", "der Koffer", "m", "Чемода́н о́чень ста́рый.", "Der Koffer ist sehr alt.", "ста́рый – männlich, denn чемода́н ist männlich."),
    ("grammofon", "граммофо́н", "das Grammofon", "m", "Граммофо́н игра́ет вальс.", "Das Grammofon spielt einen Walzer.", "вальс – Akkusativ, denn was spielt es? Männlich und unbelebt: wie im Nominativ."),
    ("loshadka", "лоша́дка", "das Schaukelpferd", "f", "Ма́льчик сиди́т на лоша́дке.", "Der Junge sitzt auf dem Schaukelpferd.", "на лоша́дке – Präpositiv, denn wo? Endung -а → -е. Verkleinerung von ло́шадь (Pferd)."),
    ("pautina", "паути́на", "das Spinnennetz", "f", "В углу́ виси́т паути́на.", "In der Ecke hängt ein Spinnennetz.", "в углу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("pismo", "письмо́", "der Brief", "n", "Ба́бушка чита́ет письмо́.", "Oma liest einen Brief.", "письмо́ – Akkusativ, denn was liest sie? Sächlich: wie im Nominativ. Mehrzahl: пи́сьма."),
    ("fotografiya", "фотогра́фия", "das Foto", "f", "На фотогра́фии жени́х и неве́ста.", "Auf dem Foto sind Bräutigam und Braut.", "на фотогра́фии – Präpositiv, denn wo? Wörter auf -ия bekommen -ии."),
    ("mundir", "мунди́р", "die Uniformjacke", "m", "Э́то мунди́р де́душки.", "Das ist die Uniformjacke des Opas.", "де́душки – Genitiv, denn wessen? Endung -а → -и (nach к)."),
    ("shveyka", "шве́йная маши́нка", "die Nähmaschine", "f", "Ба́бушка ши́ла на шве́йной маши́нке.", "Oma hat auf der Nähmaschine genäht.", "на маши́нке – Präpositiv, denn womit (auf welcher)? Adjektiv auf -ой."),
    ("chasy", "часы́", "die Uhr (Standuhr)", "pl", "Ста́рые часы́ не иду́т.", "Die alte Uhr geht nicht.", "часы́ gibt es nur in der Mehrzahl: ста́рые, иду́т."),
    ("kletka", "кле́тка", "der Vogelkäfig", "f", "В кле́тке жи́ла канаре́йка.", "Im Käfig lebte ein Kanarienvogel.", "в кле́тке – Präpositiv, denn wo? жи́ла – Vergangenheit, weiblich."),
    ("plastinka", "пласти́нка", "die Schallplatte", "f", "Де́душка слу́шает пласти́нку.", "Opa hört eine Schallplatte.", "пласти́нку – Akkusativ, denn was hört er? Endung -а → -у."),
    ("samovar", "самова́р", "der Samowar", "m", "Ра́ньше пи́ли чай из самова́ра.", "Früher trank man Tee aus dem Samowar.", "из самова́ра – Genitiv, denn из (aus) verlangt ihn."),
    ("kukla", "ку́кла", "die Puppe", "f", "У ма́мы была́ э́та ку́кла.", "Diese Puppe gehörte Mama.", "была́ – weiblich, denn ку́кла. у ма́мы – Genitiv: „bei Mama war“ = Mama hatte."),
    ("balka", "ба́лка", "der Balken", "f", "На ба́лке сиди́т пау́к.", "Auf dem Balken sitzt eine Spinne.", "на ба́лке – Präpositiv, denn wo? Endung -а → -е."),
    ("karta", "ка́рта", "die Karte (Schatzkarte)", "f", "Де́ти нашли́ ста́рую ка́рту.", "Die Kinder haben eine alte Karte gefunden.", "ка́рту – Akkusativ, denn was? Endung -а → -у."),
    ("svecha", "свеча́", "die Kerze", "f", "Свеча́ гори́т.", "Die Kerze brennt.", "свеча́ – weiblich, Betonung auf dem Ende. Mehrzahl: све́чи."),
]

U = [
    ("krysha", "кры́ша", "das Dach", "f", "Дождь стучи́т по кры́ше.", "Der Regen trommelt aufs Dach.", "по кры́ше – Dativ, denn по (über … hin) verlangt ihn."),
    ("stena", "стена́", "die Wand", "f", "На стене́ фотогра́фии.", "An der Wand sind Fotos.", "на стене́ – Präpositiv, denn wo?"),
    ("pol", "пол", "der Fußboden", "m", "Пол скрипи́т.", "Der Boden knarrt.", "пол – Nominativ: Er ist es, der knarrt."),
    ("dver", "дверь", "die Tür", "f", "Дверь тяжёлая и ста́рая.", "Die Tür ist schwer und alt.", "дверь ist weiblich: тяжёлая, ста́рая."),
    ("okno", "окно́", "das Fenster", "n", "В окно́ све́тит со́лнце.", "Die Sonne scheint durchs Fenster.", "в окно́ – Akkusativ, denn wohin scheint sie?"),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Подоко́нник пы́льный.", "Die Fensterbank ist staubig.", "пы́льный – männlich, von пыль (Staub)."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у verlangt ihn."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка на стене́.", "Die Steckdose ist an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("yashchik", "я́щик", "die Kiste", "m", "Пи́сьма лежа́т на я́щике.", "Die Briefe liegen auf der Kiste.", "на я́щике – Präpositiv, denn wo? Endung -е."),
    ("platye", "пла́тье", "das Kleid", "n", "Пла́тье ро́зовое.", "Das Kleid ist rosa.", "ро́зовое – sächlich, denn пла́тье."),
    ("mishka", "ми́шка", "der Teddybär", "m", "Ми́шка сиди́т в сундуке́.", "Der Teddy sitzt in der Truhe.", "в сундуке́ – Präpositiv, denn wo? ми́шка endet auf -а, ist aber männlich."),
    ("shlyapa", "шля́па", "der Hut", "f", "Шля́па лежи́т на чемода́не.", "Der Hut liegt auf dem Koffer.", "на чемода́не – Präpositiv, denn wo?"),
    ("klyuch", "ключ", "der Schlüssel", "m", "Ключ виси́т на гвозде́.", "Der Schlüssel hängt am Nagel.", "на гвозде́ – Präpositiv, denn wo? гвоздь → гвозде́."),
    ("plakat", "плака́т", "das Plakat", "m", "На плака́те цирк.", "Auf dem Plakat ist ein Zirkus.", "на плака́те – Präpositiv, denn wo? Endung -е."),
    ("stolik", "сто́лик", "das Tischchen", "m", "Граммофо́н стои́т на сто́лике.", "Das Grammofon steht auf dem Tischchen.", "на сто́лике – Präpositiv, denn wo?"),
    ("tkan", "ткань", "der Stoff", "f", "Ткань си́няя и мя́гкая.", "Der Stoff ist blau und weich.", "ткань ist weiblich: си́няя, мя́гкая."),
    ("zerkalo", "зе́ркало", "der Spiegel", "n", "Зе́ркало ста́рое и пы́льное.", "Der Spiegel ist alt und staubig.", "зе́ркало ist sächlich: ста́рое."),
    ("korobka", "коро́бка", "die Schachtel, der Karton", "f", "Ку́кла сиди́т на коро́бке.", "Die Puppe sitzt auf dem Karton.", "на коро́бке – Präpositiv, denn wo? Endung -а → -е."),
    ("lyzhi", "лы́жи", "die Skier", "pl", "Лы́жи стоя́т в углу́.", "Die Skier stehen in der Ecke.", "в углу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("kovyor", "ковёр", "der Teppich", "m", "Ковёр лежи́т на полу́.", "Der Teppich liegt auf dem Boden.", "на полу́ – Präpositiv, denn wo? In den anderen Fällen verliert ковёр sein ё: ковра́."),
    ("globus", "гло́бус", "der Globus", "m", "Де́ти кру́тят гло́бус.", "Die Kinder drehen den Globus.", "гло́бус – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("pauk", "пау́к", "die Spinne", "m", "Пау́к сиди́т в паути́не.", "Die Spinne sitzt im Netz.", "в паути́не – Präpositiv, denn wo? пау́к ist im Russischen männlich."),
    ("gazety", "газе́ты", "die Zeitungen", "pl", "Здесь лежа́т ста́рые газе́ты.", "Hier liegen alte Zeitungen.", "ста́рые – Mehrzahl. Einzahl: газе́та."),
    ("knigi", "кни́ги", "die Bücher", "pl", "Кни́ги лежа́т на полу́.", "Die Bücher liegen auf dem Boden.", "на полу́ – Präpositiv, denn wo?"),
    ("sanki", "са́нки", "der Schlitten", "pl", "Зимо́й де́ти ката́ются на са́нках.", "Im Winter fahren die Kinder Schlitten.", "са́нки gibt es nur in der Mehrzahl. на са́нках – Präpositiv Mehrzahl."),
    ("lampochka", "ла́мпочка", "die Glühbirne", "f", "Ла́мпочка гори́т на потолке́.", "Die Glühbirne brennt an der Decke.", "на потолке́ – Präpositiv, denn wo? потоло́к → потолке́."),
    ("devochka", "де́вочка", "das Mädchen", "f", "Де́вочка и́щет клад.", "Das Mädchen sucht einen Schatz.", "клад – Akkusativ, denn was sucht sie? Männlich und unbelebt: wie im Nominativ."),
    ("malchik", "ма́льчик", "der Junge", "m", "Ма́льчик смо́трит на лоша́дку.", "Der Junge schaut auf das Schaukelpferd.", "на лоша́дку – Akkusativ, denn wohin schaut er? Endung -а → -у."),
]

RAUM = dict(
    helligkeit=2.4,
    start=dict(x=2.8, z=-0.45, dreh=0.0, neig=-0.14),
    grenzen=[1.25, -4.0, 4.35, -0.35],
    orte=[dict(ru="Весь черда́к", de="ganzer Dachboden"), dict(ru="Сунду́к", de="Truhe", x=2.1, z=-2.3, dreh=1.45, neig=-0.38),
          dict(ru="Окно́ и часы́", de="Fenster und Uhr", x=2.7, z=-2.4, dreh=0.05, neig=-0.08),
          dict(ru="Граммофо́н", de="Grammofon", x=3.1, z=-2.7, dreh=-1.1, neig=-0.18),
          dict(ru="Коро́бки и самова́р", de="Kisten und Samowar", x=3.3, z=-1.6, dreh=-2.0, neig=-0.28),
          dict(ru="Чемода́ны", de="Koffer", x=2.1, z=-1.2, dreh=1.75, neig=-0.35)],
    spiegel=[2.8, 1.4, -2.2],
    figuren=dict(
        masha=dict(wort="devochka", name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, x=1.85, z=-1.65, ry=-2.3),
        kolya=dict(wort="malchik", name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, x=3.35, z=-2.55, ry=-2.5),
        babushka=dict(name="Ни́на Петро́вна", stimme="weiblich", frau=True, haar="#c9c4bc", oben="#8a6f9a", hose="#5a4a58", x=1.95, z=-2.35, ry=-pi / 2, weg=True),
        dedushka=dict(name="Ива́н Ильи́ч", stimme="maennlich", haar="#d8d5ce", oben="#7a6a4a", hose="#4a4238", x=3.45, z=-3.0, ry=2.0, weg=True)),
)

WEG = dict(weg=True)
GESCHICHTEN = [
    dict(id="pisma", ru="Ба́бушкины пи́сьма", de="Omas Briefe", zeichen="💌", thema="Vergangenheit: служи́л, жи́ли, писа́л",
         szenen=[
             dict(ru="Ба́бушка пришла́ на черда́к.", de="Oma ist auf den Dachboden gekommen.", ort=dict(x=3.3, z=-1.1, dreh=0.8, neig=-0.14), licht="abend", figuren=dict(babushka=dict(x=2.05, z=-3.05, ry=-pi / 2, weg=False), kolya=WEG)),
             dict(ru="В сундуке́ лежа́ли ста́рые пи́сьма.", de="In der Truhe lagen alte Briefe.", ort=1),
             dict(ru="Что э́то, ба́бушка?", de="Was ist das, Oma?", wer="masha", figuren=dict(masha=dict(x=1.9, z=-1.45, ry=-2.5))),
             dict(ru="Э́то пи́сьма де́душки. Он тогда́ служи́л в а́рмии.", de="Das sind Briefe von Opa. Er war damals in der Armee.", wer="babushka"),
             dict(ru="Ра́ньше мы жи́ли о́чень далеко́ друг от дру́га.", de="Früher lebten wir sehr weit voneinander entfernt.", wer="babushka"),
             dict(ru="Он писа́л мне ка́ждую неде́лю.", de="Er hat mir jede Woche geschrieben.", wer="babushka"),
             dict(ru="А что он писа́л?", de="Und was hat er geschrieben?", wer="masha"),
             dict(ru="«Дорога́я Ни́на, я о тебе́ ду́маю».", de="„Liebe Nina, ich denke an dich.“", wer="babushka"),
             dict(ru="Тут в дверь вхо́дит де́душка.", de="Da kommt Opa zur Tür herein.", blick="dver", figuren=dict(dedushka=dict(x=3.55, z=-0.9, ry=-2.4, weg=False))),
             dict(ru="А ещё я писа́л про твои́ пирожки́!", de="Und außerdem habe ich über deine Piroggen geschrieben!", wer="dedushka"),
             dict(ru="Все смею́тся, а ба́бушка красне́ет.", de="Alle lachen, und Oma wird rot.", ort=1),
             dict(ru="Она́ пря́чет пи́сьма обра́тно в сунду́к.", de="Sie legt die Briefe zurück in die Truhe.", ort=1),
         ],
         fragen=[
             ("Где лежа́ли пи́сьма?", "Wo lagen die Briefe?", ("В сундуке́.", "In der Truhe."),
              [("В чемода́не.", "Im Koffer.", "Die Briefe waren in einem großen Möbel mit Deckel, nicht im Koffer."), ("На столе́.", "Auf dem Tisch.", "Denk an den zweiten Satz.")]),
             ("Кто писа́л пи́сьма?", "Wer hat die Briefe geschrieben?", ("Де́душка.", "Opa."),
              [("Ба́бушка.", "Oma.", "Die Oma hat die Briefe bekommen."), ("Ма́ша.", "Mascha.", "Mascha fragt nur nach den Briefen.")]),
             ("Как ча́сто писа́л де́душка?", "Wie oft schrieb Opa?", ("Ка́ждую неде́лю.", "Jede Woche."),
              [("Ка́ждый день.", "Jeden Tag.", "Nicht ganz so oft. Denk an den Satz mit „писа́л мне“."), ("Раз в год.", "Einmal im Jahr.", "Viel öfter.")]),
             ("О чём ещё писа́л де́душка?", "Worüber hat Opa noch geschrieben?", ("О пирожка́х.", "Über Piroggen."),
              [("О пого́де.", "Über das Wetter.", "Vom Wetter ist nicht die Rede. Es geht ums Essen."), ("О коте́.", "Über den Kater.", "Der Kater kommt nicht vor.")]),
         ], ordnen=[1, 2, 6, 9, 12]),
    dict(id="klad", ru="Клад на черда́ке", de="Der Schatz auf dem Dachboden", zeichen="🗺️", thema="Vergangenheit: нашли́, откры́ли, лежа́ло",
         szenen=[
             dict(ru="Ма́ша и Ко́ля нашли́ ста́рую ка́рту.", de="Mascha und Kolja haben eine alte Karte gefunden.", blick="karta", licht="morgen"),
             dict(ru="Смотри́, здесь крест! Э́то клад!", de="Schau, hier ist ein Kreuz! Das ist ein Schatz!", wer="masha", figuren=dict(masha=dict(x=2.4, z=-1.25, ry=2.6))),
             dict(ru="Де́ти до́лго иска́ли по всему́ чердаку́.", de="Die Kinder suchten lange auf dem ganzen Dachboden.", ort=0),
             dict(ru="Они́ откры́ли чемода́н, а там то́лько газе́ты.", de="Sie öffneten den Koffer, aber dort waren nur Zeitungen.", blick="chemodan", figuren=dict(masha=dict(x=1.6, z=-1.3, ry=-1.5), kolya=dict(x=2.1, z=-1.0, ry=-1.7))),
             dict(ru="Пото́м они́ откры́ли сунду́к.", de="Dann öffneten sie die Truhe.", blick="sunduk", figuren=dict(masha=dict(x=1.9, z=-2.6, ry=-1.6), kolya=dict(x=2.0, z=-1.75, ry=-2.3))),
             dict(ru="Там лежа́ла жестяна́я коро́бочка.", de="Dort lag eine kleine Blechdose.", blick="sunduk"),
             dict(ru="Ура́! Э́то зо́лото?", de="Hurra! Ist das Gold?", wer="kolya"),
             dict(ru="В коро́бочке бы́ли пу́говицы и ма́ленькое фо́то.", de="In der Dose waren Knöpfe und ein kleines Foto."),
             dict(ru="На фо́то стоя́л ма́льчик в коро́тких штана́х.", de="Auf dem Foto stand ein Junge in kurzen Hosen.", blick="fotografiya"),
             dict(ru="Э́то же де́душка!", de="Das ist ja Opa!", wer="masha"),
             dict(ru="Де́душка, ты был ма́леньким?", de="Opa, warst du mal klein?", wer="kolya", figuren=dict(dedushka=dict(x=3.55, z=-1.1, ry=-2.2, weg=False))),
             dict(ru="Коне́чно! Когда́-то все бы́ли ма́ленькими.", de="Natürlich! Irgendwann waren alle mal klein.", wer="dedushka"),
             dict(ru="Ко́ля по́нял: э́то настоя́щий клад.", de="Kolja hat verstanden: Das ist ein echter Schatz.", blick="malchik"),
         ],
         fragen=[
             ("Что нашли́ де́ти снача́ла?", "Was haben die Kinder zuerst gefunden?", ("Ста́рую ка́рту.", "Eine alte Karte."),
              [("Ста́рый ключ.", "Einen alten Schlüssel.", "Ein Schlüssel kommt nicht vor. Denk an das Kreuz."), ("Ста́рый мунди́р.", "Eine alte Uniformjacke.", "Die Uniformjacke hängt im Raum, in der Geschichte spielt sie keine Rolle.")]),
             ("Что бы́ло в чемода́не?", "Was war im Koffer?", ("Газе́ты.", "Zeitungen."),
              [("Зо́лото.", "Gold.", "Gold hat Kolja sich nur gewünscht."), ("Пу́говицы.", "Knöpfe.", "Die Knöpfe lagen in der Blechdose.")]),
             ("Что лежа́ло в коро́бочке?", "Was lag in der Dose?", ("Пу́говицы и фо́то.", "Knöpfe und ein Foto."),
              [("Зо́лото и пи́сьма.", "Gold und Briefe.", "Gold ist es nicht. Was fand Mascha in der Dose?"), ("Ка́рта и ключ.", "Eine Karte und ein Schlüssel.", "Die Karte hatten sie schon vorher.")]),
             ("Кто на фо́то?", "Wer ist auf dem Foto?", ("Де́душка.", "Opa."),
              [("Ко́ля.", "Kolja.", "Er sieht vielleicht ähnlich aus, aber Mascha erkennt jemand anderen."), ("Па́па.", "Papa.", "Mascha nennt jemand Älteren.")]),
         ], ordnen=[1, 4, 5, 9, 11]),
    dict(id="vals", ru="Граммофо́н сно́ва игра́ет", de="Das Grammofon spielt wieder", zeichen="🎶", thema="Früher und jetzt: танцева́ли, танцу́ем",
         szenen=[
             dict(ru="Ве́чером де́душка нашёл граммофо́н.", de="Am Abend hat Opa das Grammofon gefunden.", ort=dict(x=3.1, z=-2.7, dreh=-1.1, neig=-0.42), licht="abend", figuren=dict(dedushka=dict(x=4.05, z=-2.45, ry=2.0, weg=False), masha=WEG, kolya=WEG)),
             dict(ru="Граммофо́н до́лго стоя́л здесь в пыли́.", de="Das Grammofon hat lange hier im Staub gestanden.", ort=dict(x=3.1, z=-2.7, dreh=-1.1, neig=-0.42)),
             dict(ru="Де́душка ти́хо сдул пыль с пласти́нки.", de="Opa blies leise den Staub von der Schallplatte.", ort=dict(x=3.1, z=-2.7, dreh=-1.1, neig=-0.42)),
             dict(ru="Ни́на, иди́ сюда́!", de="Nina, komm her!", wer="dedushka"),
             dict(ru="Пласти́нка зашипе́ла, и зазвуча́л вальс.", de="Die Platte knisterte, und ein Walzer erklang.", ort=dict(x=3.1, z=-2.7, dreh=-1.1, neig=-0.42)),
             dict(ru="Ты по́мнишь э́ту му́зыку?", de="Erinnerst du dich an diese Musik?", wer="dedushka", figuren=dict(babushka=dict(x=3.3, z=-1.7, ry=0.2, weg=False))),
             dict(ru="Коне́чно! Ра́ньше мы танцева́ли ка́ждую суббо́ту.", de="Natürlich! Früher haben wir jeden Samstag getanzt.", wer="babushka"),
             dict(ru="А сейча́с?", de="Und jetzt?", wer="dedushka"),
             dict(ru="Сейча́с у меня́ боля́т но́ги.", de="Jetzt tun mir die Beine weh.", wer="babushka"),
             dict(ru="Но че́рез мину́ту она́ уже́ танцева́ла.", de="Aber eine Minute später tanzte sie schon.", ort=0, figuren=dict(babushka=dict(x=2.75, z=-2.0, ry=1.9, weg=False), dedushka=dict(x=3.25, z=-2.15, ry=-1.2, weg=False))),
             dict(ru="Де́ти смотре́ли на них с удивле́нием.", de="Die Kinder schauten ihnen staunend zu.", blick="devochka", figuren=dict(masha=dict(x=2.1, z=-1.05, ry=2.3, weg=False), kolya=dict(x=1.6, z=-1.3, ry=2.2, weg=False))),
             dict(ru="Ба́бушка танцева́ла, как в восемна́дцать лет.", de="Oma tanzte wie mit achtzehn.", ort=0),
         ],
         fragen=[
             ("Что нашёл де́душка?", "Was hat Opa gefunden?", ("Граммофо́н.", "Das Grammofon."),
              [("Самова́р.", "Den Samowar.", "Der Samowar steht im Raum, in der Geschichte spielt er keine Rolle."), ("Часы́.", "Die Uhr.", "Es geht um Musik.")]),
             ("Что зазвуча́ло?", "Was erklang?", ("Вальс.", "Ein Walzer."),
              [("Марш.", "Ein Marsch.", "Ein Marsch ist nicht dabei. Es ist ein Tanz im Dreivierteltakt."), ("Пе́сня.", "Ein Lied.", "Es ist kein Lied, sondern ein Tanz.")]),
             ("Когда́ они́ ра́ньше танцева́ли?", "Wann haben sie früher getanzt?", ("Ка́ждую суббо́ту.", "Jeden Samstag."),
              [("Ка́ждое воскресе́нье.", "Jeden Sonntag.", "Das Wochenende stimmt, aber nicht der Tag."), ("Ка́ждый ве́чер.", "Jeden Abend.", "Nicht ganz so oft. Oma nennt einen Wochentag.")]),
             ("Почему́ ба́бушка снача́ла не танцу́ет?", "Warum tanzt Oma zuerst nicht?", ("У неё боля́т но́ги.", "Ihr tun die Beine weh."),
              [("Она́ не уме́ет танцева́ть.", "Sie kann nicht tanzen.", "Sie hat früher jede Woche getanzt."), ("Нет му́зыки.", "Es gibt keine Musik.", "Die Musik spielt schon.")]),
         ], ordnen=[1, 3, 5, 9, 10]),
]

AUFTRAG = dict(stufe="Auf dem Dachboden suchen", titel="По́мощь на чердаке́", text="Oben liegt alles durcheinander. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Покажи́, где сунду́к!", de="Zeig, wo die Truhe ist!", ziel="sunduk", hinweis="Sie steht links und ihr Deckel ist offen.", danach=("Вот он! Как мно́го веще́й!", "Da ist sie! So viele Sachen!"), falsch=dict(yashchik="я́щик ist die kleine Kiste. сунду́к hat einen Deckel und Beschläge.", chemodan="чемода́н ist der Koffer. Gesucht ist die Truhe.")),
    dict(ru="Принеси́ ста́рый чемода́н.", de="Bring den alten Koffer.", ziel="chemodan", hinweis="Drei davon stehen übereinander.", danach=("Спаси́бо! Он тяжёлый.", "Danke! Er ist schwer."), falsch=dict(sunduk="сунду́к ist die Truhe. Der Koffer hat einen Griff.")),
    dict(ru="Заведи́ граммофо́н!", de="Zieh das Grammofon auf!", ziel="grammofon", hinweis="Es hat einen großen goldenen Trichter.", danach=("Игра́ет му́зыка!", "Die Musik spielt!"), falsch=dict(samovar="самова́р ist für Tee. Gesucht ist das Gerät mit dem Trichter.", plastinka="пласти́нка ist die Schallplatte. Gesucht ist das ganze Gerät.")),
    dict(ru="Поста́вь другу́ю пласти́нку.", de="Leg eine andere Platte auf.", ziel="plastinka", hinweis="Die Platten lehnen am Tischchen.", danach=("Ой, како́й краси́вый вальс!", "Oh, was für ein schöner Walzer!"), falsch=dict(grammofon="Das ist das Gerät. Die Platte ist die schwarze Scheibe.")),
    dict(ru="Покача́йся на лоша́дке!", de="Schaukle auf dem Pferd!", ziel="loshadka", hinweis="Sie steht unter dem Fenster.", danach=("Но-о!", "Hü!"), falsch=dict(sanki="са́нки ist der Schlitten. Gesucht ist das Pferd.")),
    dict(ru="Убери́ паути́ну!", de="Mach das Spinnennetz weg!", ziel="pautina", hinweis="Sie hängt in der Ecke.", danach=("Тепе́рь чи́сто.", "Jetzt ist es sauber."), falsch=dict(pauk="пау́к ist die Spinne selbst. Gesucht ist das Netz.")),
    dict(ru="Прочита́й письмо́.", de="Lies den Brief.", ziel="pismo", hinweis="Die Briefe liegen auf der kleinen Kiste.", danach=("«Дорога́я Ни́на…»", "„Liebe Nina …“"), falsch=dict(gazety="газе́ты sind die Zeitungen. Gesucht sind die Briefe.", karta="ка́рта ist die Schatzkarte.")),
    dict(ru="Посмотри́ на ста́рые фотогра́фии.", de="Schau dir die alten Fotos an.", ziel="fotografiya", hinweis="Sie hängen an der Wand neben dem Fenster.", danach=("Кто э́то? Ба́бушка!", "Wer ist das? Oma!"), falsch=dict(plakat="плака́т ist das Plakat mit dem Zirkus.")),
    dict(ru="Принеси́ мунди́р де́душки.", de="Bring Opas Uniformjacke.", ziel="mundir", hinweis="Sie hängt auf einem Bügel.", danach=("Како́й он краси́вый!", "Wie schön sie ist!"), falsch=dict(platye="пла́тье ist das Kleid. Gesucht ist die grüne Jacke.")),
    dict(ru="Заведи́ часы́.", de="Zieh die Uhr auf.", ziel="chasy", hinweis="Die große Standuhr neben dem Fenster.", danach=("Тик-так. Они́ сно́ва иду́т!", "Ticktack. Sie geht wieder!"), falsch=dict(grammofon="Das Grammofon zieht man auch auf, aber gesucht ist die Uhr.")),
    dict(ru="Почи́сти самова́р!", de="Putz den Samowar!", ziel="samovar", hinweis="Er glänzt golden auf einem Karton.", danach=("Как он блести́т!", "Wie er glänzt!"), falsch=dict(grammofon="Der goldene Trichter gehört zum Grammofon.", korobka="Der Karton steht darunter. Gesucht ist, was darauf steht.")),
    dict(ru="Где кле́тка? Покажи́.", de="Wo ist der Käfig? Zeig ihn.", ziel="kletka", hinweis="Er ist aus Messing und steht links in der Ecke bei der Tür.", danach=("Здесь жи́ла канаре́йка.", "Hier lebte ein Kanarienvogel."), falsch=dict(korobka="коро́бка ist ein Karton. Der Käfig hat Gitterstäbe.")),
    dict(ru="Зажги́ свечу́!", de="Zünde die Kerze an!", ziel="svecha", hinweis="Sie steht auf der kleinen Kiste.", danach=("Как ую́тно!", "Wie gemütlich!"), falsch=dict(lampochka="ла́мпочка ist die Glühbirne. Die Kerze hat eine Flamme.")),
    dict(ru="Возьми́ ключ!", de="Nimm den Schlüssel!", ziel="klyuch", hinweis="Er hängt an der Wand neben dem Fenster.", danach=("От чего́ э́тот ключ?", "Wozu gehört dieser Schlüssel?"), falsch=dict(vyklyuchatel="Das ist der Lichtschalter. Ключ ist der Schlüssel.")),
    dict(ru="Найди́ ку́клу.", de="Finde die Puppe.", ziel="kukla", hinweis="Sie sitzt auf den Kartons.", danach=("Вот она́, ма́мина ку́кла.", "Da ist sie, Mamas Puppe."), falsch=dict(mishka="ми́шка ist der Teddy. Gesucht ist die Puppe.")),
], auch_ziele=["sanki", "yashchik"])

REGEL_PRO = ("<p><b>Die Vergangenheit</b> richtet sich nach dem Subjekt: <b>он</b> был, жил · <b>она́</b> была́, жила́ · <b>оно́</b> бы́ло · <b>они́</b> бы́ли, жи́ли.</p>"
             "<p>Die Endung: <b>-л</b> (er), <b>-ла</b> (sie), <b>-ло</b> (es), <b>-ли</b> (alle). Die Person (ich/du/er) ändert nichts: я был, ты был, он был (Mann).</p>"
             "<p>найти́ (finden) ist unregelmäßig: нашёл, нашла́, нашли́.</p><p><b>ра́ньше</b> = früher, <b>сейча́с</b> = jetzt.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="proshloe", titel="Was war früher?", zeichen="⏳", art="luecke", regel=REGEL_PRO, runde=8, aufgaben=[
        _l("Ра́ньше здесь … ста́рый шкаф.", "Früher war hier ein alter Schrank.", "был", "шкаф ist männlich: был.", ("была́", "war (sie)", "шкаф ist männlich."), ("бы́ли", "waren", "Es ist nur ein Schrank."), blick="balka"),
        _l("В сундуке́ … ста́рое пла́тье.", "In der Truhe war ein altes Kleid.", "бы́ло", "пла́тье ist sächlich: бы́ло.", ("был", "war (er)", "пла́тье endet auf -е, es ist sächlich."), ("была́", "war (sie)", "пла́тье ist im Russischen sächlich."), blick="platye"),
        _l("Ба́бушка тогда́ … молода́я.", "Oma war damals jung.", "была́", "ба́бушка ist weiblich: была́.", ("был", "war (er)", "ба́бушка ist eine Frau."), ("бы́ли", "waren", "ба́бушка ist eine Person."), blick="fotografiya"),
        _l("Де́ти … клад!", "Die Kinder haben einen Schatz gefunden!", "нашли́", "де́ти ist Mehrzahl: нашли́.", ("нашёл", "hat gefunden (er)", "де́ти sind mehrere."), ("нашла́", "hat gefunden (sie, eine Frau)", "де́ти ist Mehrzahl."), blick="karta"),
        _l("Де́душка и ба́бушка … вальс.", "Opa und Oma haben Walzer getanzt.", "танцева́ли", "Zwei Personen: Mehrzahl -ли.", ("танцева́л", "tanzte (er)", "Hier sind es zwei: Opa und Oma."), ("танцева́ла", "tanzte (sie)", "Hier sind es zwei: Opa und Oma."), blick="grammofon"),
        _l("Ра́ньше де́душка … в дере́вне.", "Früher hat Opa im Dorf gelebt.", "жил", "де́душка ist ein Mann: жил (obwohl das Wort auf -а endet).", ("жила́", "lebte (sie)", "де́душка ist ein Mann."), ("жи́ли", "lebten", "де́душка ist eine Person.")),
        _l("Вчера́ Ма́ша … паути́ну.", "Gestern hat Mascha ein Spinnennetz gesehen.", "уви́дела", "Ма́ша ist ein Mädchen: -ла.", ("уви́дел", "sah (er)", "Ма́ша ist ein Mädchen."), ("уви́дели", "sahen", "Ма́ша ist eine Person."), blick="pautina"),
        _l("Ра́ньше мы здесь ча́сто …", "Früher haben wir hier oft gespielt.", "игра́ли", "мы ist Mehrzahl: -ли.", ("игра́л", "spielte (er)", "мы sind mehrere."), ("игра́ет", "spielt (er, sie, jetzt)", "Das ist Gegenwart, ра́ньше verlangt die Vergangenheit."), blick="loshadka"),
        _l("Граммофо́н … в углу́.", "Das Grammofon stand in der Ecke.", "стоя́л", "граммофо́н ist männlich: стоя́л.", ("стоя́ла", "stand (sie)", "граммофо́н ist männlich."), ("стоя́ли", "standen", "Es ist nur ein Grammofon."), blick="grammofon"),
        _l("Под кры́шей … мно́го пы́ли.", "Unter dem Dach war viel Staub.", "бы́ло", "мно́го + Genitiv (пы́ли): das Verb steht in der sächlichen Form бы́ло.", ("был", "war (er)", "Nach мно́го steht die sächliche Form."), ("была́", "war (sie)", "Nach мно́го steht die sächliche Form, auch wenn пыль weiblich ist."), blick="krysha"),
    ]),
    dict(id="ranshe", titel="Früher und heute", zeichen="🧩", art="bauen", runde=7,
         regel="<p><b>ра́ньше</b> (früher) + Vergangenheit, <b>сейча́с</b> (jetzt) + Gegenwart. In der Gegenwart steht im Russischen kein „ist“: <b>Сейча́с он пенсионе́р.</b></p>", aufgaben=[
        dict(ru="Ра́ньше де́душка был солда́том.", de="Früher war Opa Soldat.", dazu=["была́"], auch=["Де́душка ра́ньше был солда́том."], erkl="был солда́том – nach был steht bei Berufen der Instrumental: -ом."),
        dict(ru="Сейча́с он пенсионе́р.", de="Jetzt ist er Rentner.", dazu=["был"], auch=["Он сейча́с пенсионе́р.", "Он пенсионе́р сейча́с."], erkl="In der Gegenwart ohne „ist“. пенсионе́р – Nominativ."),
        dict(ru="Ра́ньше ба́бушка танцева́ла вальс.", de="Früher hat Oma Walzer getanzt.", dazu=["танцева́л"], auch=["Ба́бушка ра́ньше танцева́ла вальс."], erkl="танцева́ла – weiblich, denn ба́бушка."),
        dict(ru="Де́ти нашли́ ста́рую ка́рту.", de="Die Kinder haben eine alte Karte gefunden.", dazu=["нашёл"], auch=["Ста́рую ка́рту нашли́ де́ти."], erkl="ка́рту – Akkusativ, denn was? нашли́ – Mehrzahl."),
        dict(ru="В сундуке́ лежа́ли ста́рые пи́сьма.", de="In der Truhe lagen alte Briefe.", dazu=["лежа́ло"], auch=["Ста́рые пи́сьма лежа́ли в сундуке́."], erkl="пи́сьма – Mehrzahl: лежа́ли."),
        dict(ru="Ра́ньше здесь жи́ли го́луби.", de="Früher wohnten hier Tauben.", dazu=["жил"], auch=["Здесь ра́ньше жи́ли го́луби."], erkl="го́луби – Mehrzahl von го́лубь: жи́ли."),
        dict(ru="Сего́дня на чердаке́ о́чень тепло́.", de="Heute ist es auf dem Dachboden sehr warm.", dazu=["тёплый"], auch=["На чердаке́ сего́дня о́чень тепло́."], erkl="на чердаке́ – Präpositiv, denn wo? тепло́ – Zustand, ohne „ist“."),
        dict(ru="У ба́бушки был краси́вый самова́р.", de="Oma hatte einen schönen Samowar.", dazu=["была́"], auch=["Краси́вый самова́р был у ба́бушки."], erkl="у ба́бушки был – „bei Oma war“ = Oma hatte. был richtet sich nach самова́р (männlich)."),
    ]),
    dict(id="paare", titel="Früher, jetzt, damals", zeichen="🕰️", art="paare", runde=3,
         regel="<p>Zeitwörter und Vergangenheitsformen. Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Wann?", paare=[["ра́ньше", "früher"], ["сейча́с", "jetzt"], ["тогда́", "damals"], ["вчера́", "gestern"], ["давно́", "vor langer Zeit"], ["никогда́", "nie"]]),
        dict(titel="Das Verb „sein“", paare=[["он был", "er war"], ["она́ была́", "sie war"], ["оно́ бы́ло", "es war"], ["они́ бы́ли", "sie waren"]]),
        dict(titel="Was war?", paare=[["он нашёл", "er fand"], ["она́ писа́ла", "sie schrieb"], ["они́ жи́ли", "sie wohnten"], ["она́ танцева́ла", "sie tanzte"], ["мы откры́ли", "wir öffneten"]]),
        dict(titel="Auf dem Dachboden", paare=[["сунду́к", "Truhe"], ["паути́на", "Spinnennetz"], ["клад", "Schatz"], ["пыль", "Staub"], ["черда́к", "Dachboden"]]),
    ]),
]
