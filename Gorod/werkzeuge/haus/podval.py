"""Keller (подва́л): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Grammatik: Genitiv der Menge (ба́нка варе́нья, пять ба́нок, нет вина́).
Raum: werkzeuge/haus_blender/podval.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py podval"""
from math import pi

ZIMMER = dict(titel=("Подва́л", "Keller"), praep="в", hin=("Я иду́ в подва́л.", "Ich gehe in den Keller."),
              laden="Das Licht im Keller geht an …", farbe="#8a5a44", nebenan=["sauna", "prikhozhaya", "garazh"],
              hinweis="Schau dich im Keller um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("stiralnaya", "стира́льная маши́на", "die Waschmaschine", "f", "Стира́льная маши́на стира́ет бельё.", "Die Waschmaschine wäscht die Wäsche.", "бельё – Akkusativ, denn was? Sächlich: wie im Nominativ. стира́льная kommt von стира́ть (waschen)."),
    ("banki", "ба́нки", "die Einmachgläser", "pl", "Пусты́е ба́нки стоя́т на стеллаже́.", "Die leeren Gläser stehen im Regal.", "на стеллаже́ – Präpositiv, denn wo? Endung -е́. Ein Glas: ба́нка; пять ба́нок."),
    ("ogurtsy", "огурцы́", "die Gurken", "pl", "Ба́бушка даёт нам ба́нку огурцо́в.", "Oma gibt uns ein Glas Gurken.", "ба́нку огурцо́в – Genitiv Mehrzahl, denn ein Glas wovon? Einzahl: огуре́ц, das е fällt aus."),
    ("pomidory", "помидо́ры", "die Tomaten", "pl", "В ба́нке пять помидо́ров.", "Im Glas sind fünf Tomaten.", "пять помидо́ров – Genitiv Mehrzahl, denn nach пять. Endung -ов."),
    ("varenye", "варе́нье", "die Marmelade", "n", "Я хочу́ ба́нку варе́нья.", "Ich möchte ein Glas Marmelade.", "ба́нку варе́нья – Genitiv, denn ein Glas wovon? Endung -е → -я."),
    ("kartoshka", "карто́шка", "die Kartoffeln", "f", "В я́щике мно́го карто́шки.", "In der Kiste sind viele Kartoffeln.", "мно́го карто́шки – Genitiv, denn nach мно́го. карто́шка steht nur in der Einzahl: -а → -и."),
    ("vino", "вино́", "der Wein", "n", "В подва́ле нет вина́.", "Im Keller gibt es keinen Wein.", "нет вина́ – Genitiv, denn нет verlangt ihn: вино́ → вина́."),
    ("stellazh", "стелла́ж", "das Regal", "m", "На стеллаже́ стоя́т ба́нки.", "Im Regal stehen Gläser.", "на стеллаже́ – Präpositiv, denn wo? Die Betonung wandert ans Ende."),
    ("korobki", "коро́бки", "die Kartons", "pl", "Ско́лько тут коро́бок?", "Wie viele Kartons sind hier?", "ско́лько коро́бок – Genitiv Mehrzahl, denn nach ско́лько. Zwischen б und к steht dann ein о."),
    ("lyzhi", "лы́жи", "die Ski", "pl", "Зимо́й мы берём лы́жи.", "Im Winter nehmen wir die Ski.", "лы́жи – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ. Ein Ski: лы́жа."),
    ("sanki", "са́нки", "der Schlitten", "pl", "У нас нет са́нок.", "Wir haben keinen Schlitten.", "нет са́нок – Genitiv Mehrzahl, denn нет. са́нки gibt es nur in der Mehrzahl."),
    ("kotyol", "котёл", "der Heizkessel", "m", "Де́душка стои́т у котла́.", "Opa steht am Heizkessel.", "у котла́ – Genitiv, denn у (bei, an) verlangt ihn. Das ё fällt aus: котёл → котла́."),
    ("lestnitsa", "ле́стница", "die Treppe", "f", "На ле́стнице темно́.", "Auf der Treppe ist es dunkel.", "на ле́стнице – Präpositiv, denn wo? Endung -а → -е."),
    ("lampochka", "ла́мпочка", "die Glühbirne", "f", "Ла́мпочка гори́т под потолко́м.", "Die Glühbirne brennt unter der Decke.", "под потолко́м – Instrumental, denn под bei „wo?“: потоло́к → потолко́м."),
    ("noski", "носки́", "die Socken", "pl", "На верёвке три носка́.", "An der Leine hängen drei Socken.", "три носка́ – Genitiv Einzahl, denn nach три. Ein Socken: носо́к."),
    ("fonarik", "фона́рик", "die Taschenlampe", "m", "Фона́рик лежи́т на я́щике.", "Die Taschenlampe liegt auf der Kiste.", "на я́щике – Präpositiv, denn wo? Endung -е."),
    ("mysh", "мышь", "die Maus", "f", "Кот не ви́дит мы́ши.", "Der Kater sieht die Maus nicht.", "не ви́дит мы́ши – Genitiv, denn nach der Verneinung steht er oft: мышь → мы́ши."),
    ("instrumenty", "инструме́нты", "das Werkzeug", "pl", "В шкафу́ мно́го инструме́нтов.", "Im Schrank ist viel Werkzeug.", "мно́го инструме́нтов – Genitiv Mehrzahl, denn nach мно́го. Endung -ов."),
]
DE_EINZAHL = ("sanki", "instrumenty")

U = [
    ("bochka", "бо́чка", "das Fass", "f", "В бо́чке ки́слая капу́ста.", "Im Fass ist Sauerkraut.", "в бо́чке – Präpositiv, denn wo? Endung -а → -е."),
    ("svecha", "свеча́", "die Kerze", "f", "Без све́та нужна́ свеча́.", "Ohne Licht braucht man eine Kerze.", "без све́та – Genitiv, denn без (ohne) verlangt ihn. нужна́ richtet sich nach свеча́."),
    ("pautina", "паути́на", "das Spinnennetz", "f", "В углу́ паути́на.", "In der Ecke ist ein Spinnennetz.", "в углу́ – Präpositiv, denn wo? у́гол → в углу́ mit Sonderendung -у́."),
    ("pauk", "пау́к", "die Spinne", "m", "Я бою́сь паука́.", "Ich habe Angst vor der Spinne.", "паука́ – Genitiv, denn боя́ться (Angst haben) verlangt ihn."),
    ("truby", "тру́бы", "die Rohre", "pl", "Тру́бы иду́т по стене́.", "Die Rohre laufen die Wand entlang.", "по стене́ – Dativ, denn по (entlang) verlangt ihn."),
    ("chemodan", "чемода́н", "der Koffer", "m", "Под ле́стницей стои́т ста́рый чемода́н.", "Unter der Treppe steht ein alter Koffer.", "под ле́стницей – Instrumental, denn под bei „wo?“: -а → -ей."),
    ("poroshok", "порошо́к", "das Waschpulver", "m", "У нас ма́ло порошка́.", "Wir haben wenig Waschpulver.", "ма́ло порошка́ – Genitiv, denn nach ма́ло. Das о fällt aus: порошо́к → порошка́."),
    ("kot", "кот", "der Kater", "m", "Кот сиди́т на стира́льной маши́не.", "Der Kater sitzt auf der Waschmaschine.", "на стира́льной маши́не – Präpositiv, denn wo? Endungen -ой und -е."),
    ("korzina", "корзи́на", "der Wäschekorb", "f", "Корзи́на стои́т на полу́.", "Der Korb steht auf dem Boden.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("veryovka", "верёвка", "die Wäscheleine", "f", "Бельё виси́т на верёвке.", "Die Wäsche hängt an der Leine.", "на верёвке – Präpositiv, denn wo? Endung -а → -е."),
    ("rubashka", "руба́шка", "das Hemd", "f", "Си́няя руба́шка ещё мо́края.", "Das blaue Hemd ist noch nass.", "си́няя, мо́края – weibliche Adjektive, denn руба́шка ist weiblich."),
    ("prishchepki", "прище́пки", "die Wäscheklammern", "pl", "Мне ну́жно пять прище́пок.", "Ich brauche fünf Klammern.", "пять прище́пок – Genitiv Mehrzahl, denn nach пять."),
    ("prostynya", "простыня́", "das Bettlaken", "f", "Простыня́ виси́т на верёвке.", "Das Laken hängt an der Leine.", "на верёвке – Präpositiv, denn wo? Endung -а → -е."),
    ("palki", "лы́жные па́лки", "die Skistöcke", "pl", "Па́лки стоя́т ря́дом с лы́жами.", "Die Stöcke stehen neben den Skiern.", "ря́дом с лы́жами – Instrumental Mehrzahl, denn ря́дом с (neben) verlangt ihn."),
    ("plakat", "плака́т", "das Plakat", "m", "На плака́те ба́нка огурцо́в.", "Auf dem Plakat ist ein Glas Gurken.", "на плака́те – Präpositiv, denn wo? огурцо́в – Genitiv Mehrzahl."),
    ("shchitok", "щито́к", "der Sicherungskasten", "m", "Па́па идёт к щитку́.", "Papa geht zum Sicherungskasten.", "к щитку́ – Dativ, denn к (zu) verlangt ihn. Das о fällt aus: щито́к → щитку́."),
    ("taburetka", "табуре́тка", "der Hocker", "f", "На табуре́тке стои́т ба́нка.", "Auf dem Hocker steht ein Glas.", "на табуре́тке – Präpositiv, denn wo? Endung -а → -е."),
    ("lozhka", "ло́жка", "der Löffel", "f", "Ря́дом с ба́нкой лежи́т ло́жка.", "Neben dem Glas liegt ein Löffel.", "ря́дом с ба́нкой – Instrumental, denn с bei ря́дом: -а → -ой."),
    ("meshok", "мешо́к", "der Sack", "m", "Здесь мешо́к муки́.", "Hier ist ein Sack Mehl.", "мешо́к муки́ – Genitiv, denn ein Sack wovon? мука́ → муки́."),
    ("vedro", "ведро́", "der Eimer", "n", "Ведро́ по́лное воды́.", "Der Eimer ist voll Wasser.", "по́лное воды́ – Genitiv, denn по́лный (voll von) verlangt ihn."),
    ("shvabra", "шва́бра", "der Wischmopp", "f", "Ма́ма берёт шва́бру.", "Mama nimmt den Mopp.", "шва́бру – Akkusativ, denn was? Endung -а → -у."),
    ("myshelovka", "мышело́вка", "die Mausefalle", "f", "В мышело́вке кусо́к сы́ра.", "In der Falle ist ein Stück Käse.", "кусо́к сы́ра – Genitiv, denn ein Stück wovon?"),
    ("syr", "сыр", "der Käse", "m", "Мышь лю́бит сыр.", "Die Maus mag Käse.", "сыр – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Стира́льная маши́на включена́ в розе́тку.", "Die Waschmaschine ist eingesteckt.", "в розе́тку – Akkusativ, denn wohin (eingesteckt)? Endung -а → -у."),
    ("stena", "стена́", "die Wand", "f", "Стена́ из кирпича́.", "Die Wand ist aus Ziegeln.", "из кирпича́ – Genitiv, denn из (aus) verlangt ihn."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Потоло́к здесь ни́зкий.", "Die Decke ist hier niedrig.", "männlich: ни́зкий потоло́к."),
    ("pol", "пол", "der Boden", "m", "Пол холо́дный.", "Der Boden ist kalt.", "männlich: холо́дный пол."),
    ("okno", "окно́", "das Fenster", "n", "Че́рез ма́ленькое окно́ идёт свет.", "Durch das kleine Fenster kommt Licht.", "че́рез ма́ленькое окно́ – Akkusativ, denn че́рез (durch) verlangt ihn."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Подоко́нник у́зкий.", "Die Fensterbank ist schmal.", "männlich: у́зкий подоко́нник."),
    ("dver", "дверь", "die Tür", "f", "Закро́й дверь в подва́л!", "Mach die Kellertür zu!", "дверь – Akkusativ, denn was? в подва́л – wohin? also Akkusativ."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Schalter ist an der Tür.", "у две́ри – Genitiv, denn у (bei) verlangt ihn: дверь → две́ри."),
    ("babushka", "ба́бушка", "die Oma", "f", "Ба́бушка лю́бит свой подва́л.", "Oma liebt ihren Keller.", "свой подва́л – Akkusativ, denn was? Unbelebt: wie im Nominativ."),
    ("dedushka", "де́душка", "der Opa", "m", "Де́душка чи́нит котёл.", "Opa repariert den Kessel.", "де́душка endet auf -а, ist aber männlich. котёл – Akkusativ, unbelebt: unverändert."),
]

VERA = dict(name="Ве́ра", stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66")
RAUM = dict(
    hindernisse=[[3.15, -0.65, 3.65, -0.2], [4.5, -0.8, 5.0, -0.3]],     # Oma vor der Tür, Opa in der Ecke
    start=dict(x=2.3, z=-0.75, dreh=0.0, neig=-0.18),
    orte=[dict(ru="Весь подва́л", de="ganzer Keller"),
          dict(ru="Стелла́ж", de="Regal", x=1.4, z=-2.3, dreh=0, neig=-0.2),
          dict(ru="Вино́ и котёл", de="Wein und Kessel", x=2.9, z=-2.0, dreh=-0.35, neig=-0.15),
          dict(ru="Сти́рка", de="Waschecke", x=2.2, z=-2.2, dreh=pi / 2, neig=-0.15),
          dict(ru="Лы́жи и инструме́нты", de="Ski und Werkzeug", x=1.6, z=-2.3, dreh=pi, neig=-0.15),
          dict(ru="Ле́стница", de="Treppe", x=2.6, z=-1.9, dreh=-pi / 2, neig=-0.1)],
    figuren=dict(
        babushka=dict(name="Ни́на Петро́вна", stimme="weiblich", frau=True, haar="#c9c4bc", oben="#8a6f9a", hose="#5a4a58", x=3.4, z=-0.42, ry=pi),
        dedushka=dict(name="Ива́н Ильи́ч", stimme="maennlich", haar="#d8d5ce", oben="#7a6a4a", hose="#4a4238", x=4.75, z=-0.55, ry=-2.4),
        mama=dict(VERA, x=1.3, z=-2.0, ry=-pi / 2, weg=True),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", x=2.6, z=-1.6, ry=pi, weg=True),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, x=2.0, z=-1.7, ry=0, weg=True),
        kolya=dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, x=2.1, z=-2.35, ry=-2.4, weg=True)),
)

GESCHICHTEN = [
    dict(id="varenye", ru="Кто съел мали́ну?", de="Wer hat die Himbeermarmelade gegessen?", zeichen="🍓", thema="Omas Vorräte: wie viele Gläser?",
         szenen=[
             dict(ru="Зимо́й ба́бушка идёт в подва́л.", de="Im Winter geht Oma in den Keller.", ort=dict(x=2.2, z=-0.9, auf=dict(x=4.2, y=1.1, z=-1.65)), figuren=dict(babushka=dict(x=3.75, z=-1.35, ry=-1.29), dedushka=dict(weg=True))),
             dict(ru="У неё там мно́го ба́нок.", de="Sie hat dort viele Gläser.", blick="stellazh", figuren=dict(babushka=dict(x=1.2, z=-2.8, ry=pi))),
             dict(ru="Шесть ба́нок огурцо́в и мно́го варе́нья.", de="Sechs Gläser Gurken und viel Marmelade.", blick="ogurtsy"),
             dict(ru="Но одно́й ба́нки мали́ны нет!", de="Aber ein Glas Himbeeren fehlt!", blick="varenye"),
             dict(ru="На табуре́тке стои́т откры́тая ба́нка.", de="Auf dem Hocker steht ein offenes Glas.", ort=dict(x=2.1, z=-1.3, auf=dict(x=1.3, y=0.95, z=-2.95)), figuren=dict(babushka=dict(x=1.0, z=-2.55, ry=0.72))),
             dict(ru="Ря́дом лежи́т ло́жка.", de="Daneben liegt ein Löffel.", ort=dict(x=2.1, z=-1.3, auf=dict(x=1.3, y=0.95, z=-2.95))),
             dict(ru="Ко́ля, иди́ сюда́!", de="Kolja, komm her!", wer="babushka", figuren=dict(kolya=dict(x=2.25, z=-2.5, ry=-1.9, weg=False))),
             dict(ru="Э́то не я! Э́то Ба́рсик!", de="Ich war's nicht! Das war Barsik!", wer="kolya"),
             dict(ru="Коты́ не едя́т варе́нье.", de="Kater essen keine Marmelade.", wer="babushka"),
             dict(ru="А почему́ у тебя́ нос кра́сный?", de="Und warum ist deine Nase rot?", wer="babushka"),
             dict(ru="Ба́бушка, оно́ о́чень вку́сное!", de="Oma, sie schmeckt so gut!", wer="kolya"),
             dict(ru="Ба́бушка берёт ещё одну́ ло́жку.", de="Oma nimmt noch einen Löffel.", ort=dict(x=2.1, z=-1.3, auf=dict(x=1.3, y=0.95, z=-2.95)), figuren=dict(babushka=dict(x=1.0, z=-2.55, ry=0.72))),
             dict(ru="Тепе́рь они́ едя́т варе́нье вме́сте.", de="Jetzt essen sie die Marmelade zusammen.", ort=dict(x=2.1, z=-1.3, auf=dict(x=1.3, y=0.95, z=-2.95))),
         ],
         fragen=[
             ("Чего́ мно́го у ба́бушки?", "Wovon hat Oma viel?", ("У неё мно́го ба́нок.", "Sie hat viele Gläser."),
              [("У неё мно́го книг.", "Sie hat viele Bücher.", "Im Regal stehen keine Bücher. Denk an den zweiten Satz."), ("У неё мно́го лыж.", "Sie hat viele Ski.", "Ski stehen an der Wand, aber die Geschichte spricht davon nicht.")]),
             ("Что лежи́т ря́дом с ба́нкой?", "Was liegt neben dem Glas?", ("Ря́дом лежи́т ло́жка.", "Daneben liegt ein Löffel."),
              [("Ря́дом лежи́т фона́рик.", "Daneben liegt eine Taschenlampe.", "Die Taschenlampe liegt auf der Kartoffelkiste. Was braucht man zum Essen?"), ("Ря́дом лежи́т ви́лка.", "Daneben liegt eine Gabel.", "Marmelade isst man nicht mit der Gabel.")]),
             ("Кто съел мали́ну?", "Wer hat die Himbeeren gegessen?", ("Её съел Ко́ля.", "Kolja hat sie gegessen."),
              [("Её съел Ба́рсик.", "Barsik hat sie gegessen.", "Das behauptet Kolja. Oma glaubt es nicht."), ("Её съел де́душка.", "Opa hat sie gegessen.", "Der Opa kommt in dieser Geschichte nicht vor. Wer hat eine rote Nase?")]),
             ("Что де́лают ба́бушка и Ко́ля в конце́?", "Was machen Oma und Kolja am Ende?", ("Они́ едя́т варе́нье вме́сте.", "Sie essen die Marmelade zusammen."),
              [("Они́ мо́ют ба́нку.", "Sie spülen das Glas.", "Gewaschen wird nichts. Oma nimmt etwas in die Hand."), ("Они́ иду́т спать.", "Sie gehen schlafen.", "Davon steht nichts da. Lies den letzten Satz.")]),
         ], ordnen=[2, 4, 6, 10, 13]),
    dict(id="svet", ru="Нет све́та!", de="Stromausfall!", zeichen="🕯️", thema="Ohne Licht: нет + Genitiv",
         szenen=[
             dict(ru="Ве́чер. Ма́ша и па́па в подва́ле.", de="Abend. Mascha und Papa sind im Keller.", licht="abend", blick="stiralnaya", figuren=dict(papa=dict(x=2.2, z=-2.1, ry=-pi / 2, weg=False), masha=dict(x=2.0, z=-1.4, ry=-1.2, weg=False), babushka=dict(weg=True), dedushka=dict(weg=True))),
             dict(ru="Стира́льная маши́на гро́мко гуди́т.", de="Die Waschmaschine brummt laut.", blick="stiralnaya"),
             dict(ru="Вдруг — щёлк! Све́та нет.", de="Plötzlich – klick! Kein Licht.", licht="nacht", blick="lampochka"),
             dict(ru="Па́па, мне стра́шно!", de="Papa, ich habe Angst!", wer="masha"),
             dict(ru="Не бо́йся, у нас есть фона́рик.", de="Keine Angst, wir haben eine Taschenlampe.", wer="papa", blick="fonarik"),
             dict(ru="Но в фона́рике нет батаре́йки.", de="Aber in der Taschenlampe ist keine Batterie.", blick="fonarik"),
             dict(ru="Ма́ша берёт свечу́ и спи́чки.", de="Mascha nimmt die Kerze und die Streichhölzer.", blick="svecha", figuren=dict(masha=dict(x=2.8, z=-2.9, ry=pi - 0.3, weg=False))),
             dict(ru="Тепе́рь в подва́ле гори́т ма́ленький огонёк.", de="Jetzt brennt im Keller ein kleines Licht.", licht="abend", blick="svecha"),
             dict(ru="Па́па идёт к щитку́.", de="Papa geht zum Sicherungskasten.", blick="shchitok", figuren=dict(papa=dict(x=2.55, z=-0.8, ry=0, weg=False))),
             dict(ru="Он нажима́ет кно́пку — и свет гори́т!", de="Er drückt den Knopf – und das Licht brennt wieder!", licht=None, blick="lampochka"),
             dict(ru="Маши́на сно́ва рабо́тает.", de="Die Maschine läuft wieder.", blick="stiralnaya"),
             dict(ru="Па́па, а мо́жно ещё раз в темноте́?", de="Papa, geht das noch mal im Dunkeln?", wer="masha"),
         ],
         fragen=[
             ("Что гуди́т в подва́ле?", "Was brummt im Keller?", ("Гуди́т стира́льная маши́на.", "Die Waschmaschine brummt."),
              [("Гуди́т фона́рик.", "Die Taschenlampe brummt.", "Eine Taschenlampe brummt nicht. Denk an den zweiten Satz."), ("Гуди́т холоди́льник.", "Der Kühlschrank brummt.", "Ein Kühlschrank kommt in der Geschichte nicht vor.")]),
             ("Чего́ нет в фона́рике?", "Was fehlt in der Taschenlampe?", ("В фона́рике нет батаре́йки.", "In der Taschenlampe ist keine Batterie."),
              [("В фона́рике нет ла́мпочки.", "In der Taschenlampe ist keine Glühbirne.", "Etwas anderes fehlt: das, was den Strom liefert."), ("В фона́рике нет кно́пки.", "Die Taschenlampe hat keinen Knopf.", "Den Knopf drückt Papa später am Sicherungskasten.")]),
             ("Что де́лает па́па, что́бы был свет?", "Was tut Papa, damit es wieder Licht gibt?", ("Он нажима́ет кно́пку.", "Er drückt den Knopf."),
              [("Он зажига́ет свечу́.", "Er zündet die Kerze an.", "Die Kerze nimmt Mascha. Papa geht zu dem grauen Kasten."), ("Он меня́ет ла́мпочку.", "Er wechselt die Glühbirne.", "Die Glühbirne ist in Ordnung. Schau, wohin Papa geht.")]),
             ("Чего́ хо́чет Ма́ша в конце́?", "Was möchte Mascha am Ende?", ("Она́ хо́чет ещё раз в темноте́.", "Sie möchte es noch mal im Dunkeln."),
              [("Она́ хо́чет спать.", "Sie will schlafen.", "Vom Schlafen ist nicht die Rede. Lies den letzten Satz."), ("Она́ хо́чет есть.", "Sie will essen.", "Essen kommt nicht vor. Die Dunkelheit hat ihr offenbar gefallen.")]),
         ], ordnen=[3, 6, 7, 10, 12]),
    dict(id="nosok", ru="Оди́н носо́к", de="Ein Socken", zeichen="🧦", thema="Suchen: один носо́к, три носка́",
         szenen=[
             dict(ru="Ма́ма ве́шает бельё на верёвку.", de="Mama hängt Wäsche an die Leine.", blick="veryovka", figuren=dict(mama=dict(x=1.45, z=-2.0, ry=-pi / 2, weg=False), babushka=dict(weg=True))),
             dict(ru="Там три носка́, и все ра́зные!", de="Da sind drei Socken, und alle verschieden!", blick="noski"),
             dict(ru="Где второ́й зелёный носо́к?", de="Wo ist der zweite grüne Socken?", wer="mama"),
             dict(ru="В корзи́не его́ нет.", de="Im Korb ist er nicht.", blick="korzina", figuren=dict(mama=dict(x=1.45, z=-1.65, ry=-pi / 2))),
             dict(ru="В стира́льной маши́не то́же нет.", de="In der Waschmaschine ist er auch nicht.", blick="stiralnaya", figuren=dict(mama=dict(x=1.5, z=-2.3, ry=-pi / 2))),
             dict(ru="Мо́жет быть, его́ унесла́ мышь?", de="Vielleicht hat ihn die Maus weggeschleppt?", wer="kolya", blick="mysh", figuren=dict(kolya=dict(x=2.2, z=-2.35, ry=-2.7, weg=False))),
             dict(ru="Мышь не но́сит носки́!", de="Eine Maus trägt keine Socken!", wer="mama"),
             dict(ru="Ба́рсик сиди́т на стира́льной маши́не и молчи́т.", de="Barsik sitzt auf der Waschmaschine und schweigt.", blick="kot"),
             dict(ru="Де́душка стои́т у котла́.", de="Opa steht beim Kessel.", ort=dict(x=2.5, z=-1.5, auf=dict(x=4.2, y=1.1, z=-3.3)), figuren=dict(dedushka=dict(x=3.75, z=-2.55, ry=-0.87))),
             dict(ru="Носо́к? Вот он, на трубе́!", de="Der Socken? Da ist er, am Rohr!", wer="dedushka", ort=dict(x=3.0, z=-2.0, auf=dict(x=4.2, y=1.5, z=-3.6), zeige=[4.24, 1.4, -4.0, 4.47, 1.77, -3.76]), figuren=dict(dedushka=dict(x=4.05, z=-2.6, ry=-1.0))),
             dict(ru="Труба́ тепе́рь не ка́пает.", de="Jetzt tropft das Rohr nicht mehr.", wer="dedushka", ort=dict(x=3.0, z=-2.0, auf=dict(x=4.2, y=1.5, z=-3.6))),
             dict(ru="Тогда́ пусть она́ но́сит и второ́й!", de="Dann soll es doch auch den anderen tragen!", wer="mama", ort=dict(x=2.6, z=-1.0, auf=dict(x=1.5, y=1.15, z=-2.3)), figuren=dict(mama=dict(x=1.5, z=-2.3, ry=1.0))),
         ],
         fragen=[
             ("Ско́лько носко́в виси́т на верёвке?", "Wie viele Socken hängen an der Leine?", ("Там три носка́.", "Dort hängen drei Socken."),
              [("Там пять носко́в.", "Dort hängen fünf Socken.", "Zähl nach: Der zweite Satz nennt die Zahl."), ("Там оди́н носо́к.", "Dort hängt ein Socken.", "Einer fehlt, aber mehrere hängen dort.")]),
             ("Кто говори́т про мышь?", "Wer spricht von der Maus?", ("Про мышь говори́т Ко́ля.", "Kolja spricht von der Maus."),
              [("Про мышь говори́т де́душка.", "Opa spricht von der Maus.", "Der Opa erklärt etwas mit dem Rohr."), ("Про мышь говори́т ба́бушка.", "Oma spricht von der Maus.", "Oma ist nicht im Keller. Wer hat die Idee mit der Maus?")]),
             ("Где зелёный носо́к?", "Wo ist der grüne Socken?", ("Он на трубе́.", "Er ist am Rohr."),
              [("Он в корзи́не.", "Er ist im Korb.", "Dort hat Mama gesucht: в корзи́не его́ нет."), ("Он у мы́ши.", "Er ist bei der Maus.", "Das war nur Koljas Vermutung.")]),
             ("Заче́м де́душке носо́к?", "Wozu braucht Opa den Socken?", ("Что́бы труба́ не ка́пала.", "Damit das Rohr nicht tropft."),
              [("Что́бы мышь не мёрзла.", "Damit die Maus nicht friert.", "Opa hat den Socken um etwas Metallisches gewickelt."), ("Что́бы кот спал.", "Damit der Kater schläft.", "Der Kater sitzt nur da und schweigt.")]),
         ], ordnen=[1, 3, 6, 10, 12]),
]

AUFTRAG = dict(stufe="Vorräte holen", titel="Помоги́ в подва́ле", text="Oma braucht Hilfe im Keller. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Принеси́ ба́нку огурцо́в!", de="Bring ein Glas Gurken!", ziel="ogurtsy", hinweis="огурцо́в ist der Genitiv von огурцы́. Die Gläser sind grün.", danach=("Спаси́бо! Вку́сные огурцы́.", "Danke! Leckere Gurken."), falsch=dict(pomidory="Das sind Tomaten. Gesucht sind die grünen Gurken.")),
    dict(ru="Дай мне ба́нку помидо́ров.", de="Gib mir ein Glas Tomaten.", ziel="pomidory", hinweis="Unten im Regal, rot.", danach=("Помидо́ры – э́то хорошо́!", "Tomaten – das ist gut!"), falsch=dict(varenye="Das ist Marmelade. помидо́ры sind Tomaten.")),
    dict(ru="Где варе́нье? Принеси́ ба́нку мали́ны!", de="Wo ist die Marmelade? Bring ein Glas Himbeeren!", ziel="varenye", hinweis="Die kleinen Gläser mit Stoffhäubchen.", danach=("Ура́, бу́дет чай с мали́ной!", "Hurra, es gibt Tee mit Himbeeren!"), falsch=dict(banki="Diese Gläser sind leer. Gesucht ist die Marmelade.")),
    dict(ru="Набери́ карто́шки.", de="Hol ein paar Kartoffeln.", ziel="kartoshka", hinweis="Sie liegen in der Holzkiste.", danach=("Сего́дня жа́реная карто́шка!", "Heute gibt es Bratkartoffeln!"), falsch=dict(meshok="Im Sack ist Mehl. Die Kartoffeln liegen in der Kiste.")),
    dict(ru="Возьми́ буты́лку вина́.", de="Nimm eine Flasche Wein.", ziel="vino", hinweis="Die Flaschen liegen im Holzgestell.", danach=("Спаси́бо, э́то для госте́й.", "Danke, das ist für die Gäste."), falsch=dict(banki="Das sind Gläser. вино́ ist in Flaschen.")),
    dict(ru="Дай мне пусту́ю ба́нку.", de="Gib mir ein leeres Glas.", ziel="banki", hinweis="пусто́й heißt leer. Die Gläser sind durchsichtig.", danach=("Спаси́бо, положу́ туда́ грибы́.", "Danke, da kommen Pilze hinein."), falsch=dict(ogurtsy="Dort sind Gurken drin. Gesucht ist ein leeres Glas.")),
    dict(ru="Темно́! Где фона́рик?", de="Es ist dunkel! Wo ist die Taschenlampe?", ziel="fonarik", hinweis="Sie liegt auf der Kartoffelkiste.", danach=("Вот так лу́чше.", "So ist es besser."), falsch=dict(lampochka="ла́мпочка hängt an der Decke. Die Taschenlampe hält man in der Hand.")),
    dict(ru="Положи́ бельё в стира́льную маши́ну.", de="Leg die Wäsche in die Waschmaschine.", ziel="stiralnaya", hinweis="в стира́льную маши́ну – Akkusativ, denn wohin?", danach=("Тепе́рь она́ стира́ет.", "Jetzt wäscht sie."), falsch=dict(korzina="Im Korb bleibt die Wäsche nur liegen. Gesucht ist die Maschine.")),
    dict(ru="Насы́пь порошка́.", de="Gib Waschpulver hinein.", ziel="poroshok", hinweis="Die blaue Packung auf der Maschine. порошка́ – Genitiv, denn ein bisschen davon.", danach=("Доста́точно, спаси́бо.", "Genug, danke."), falsch=dict(meshok="Im Sack ist Mehl, nicht Waschpulver.")),
    dict(ru="Пойди́ к щитку́.", de="Geh zum Sicherungskasten.", ziel="shchitok", hinweis="Der graue Kasten an der Wand neben der Tür.", danach=("Свет есть!", "Das Licht ist da!"), falsch=dict(vyklyuchatel="Das ist der Lichtschalter. щито́к ist der Kasten mit dem Blitzzeichen.")),
    dict(ru="Возьми́ ведро́ воды́.", de="Nimm den Eimer Wasser.", ziel="vedro", hinweis="Der Metalleimer steht auf dem Boden.", danach=("Осторо́жно, пол мо́крый!", "Vorsicht, der Boden ist nass!"), falsch=dict(korzina="корзи́на ist der Korb. ведро́ ist aus Metall.")),
    dict(ru="За́втра снег! Где са́нки?", de="Morgen schneit es! Wo ist der Schlitten?", ziel="sanki", hinweis="Er hängt an der Wand.", danach=("Ура́, пойдём ката́ться!", "Hurra, wir gehen rodeln!"), falsch=dict(lyzhi="Das sind Ski. Auf са́нки sitzt man.")),
    dict(ru="Где на́ши лы́жи?", de="Wo sind unsere Ski?", ziel="lyzhi", hinweis="Sie stehen an der Wand.", danach=("Отли́чно, они́ гото́вы.", "Prima, sie sind fertig."), falsch=dict(sanki="Das ist der Schlitten. лы́жи sind lang und schmal.", palki="Das sind nur die Stöcke.")),
    dict(ru="Пойма́й мышь! Где она́?", de="Fang die Maus! Wo ist sie?", ziel="mysh", hinweis="Klein und grau, auf dem Boden.", danach=("Убежа́ла…", "Weggerannt …"), falsch=dict(myshelovka="Das ist die Falle. Die Maus ist schlauer.")),
    dict(ru="Нужны́ инструме́нты. Где они́?", de="Wir brauchen Werkzeug. Wo ist es?", ziel="instrumenty", hinweis="Im offenen Schrank.", danach=("Тепе́рь всё почи́ним.", "Jetzt reparieren wir alles."), falsch=dict(stellazh="Im Regal stehen Vorräte. Werkzeug hängt im Schrank.")),
])

REGEL_MENGE = ("<p><b>Genitiv der Menge:</b> Nach Wörtern wie <b>мно́го, ма́ло, ско́лько, нет</b> und nach Behältern steht der Genitiv: <b>ба́нка варе́нья</b>, <b>мно́го карто́шки</b>, <b>нет вина́</b>.</p>"
               "<table><tr><th>Zahl</th><th>Form</th><th>Beispiel</th></tr><tr><td>1</td><td>Nominativ</td><td><b>одна́ ба́нка</b></td></tr>"
               "<tr><td>2, 3, 4</td><td>Genitiv Einzahl</td><td><b>две ба́нки</b></td></tr><tr><td>5 und mehr</td><td>Genitiv Mehrzahl</td><td><b>пять ба́нок</b></td></tr></table>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="menge", titel="Genitiv der Menge", zeichen="🫙", art="luecke", regel=REGEL_MENGE, runde=8, aufgaben=[
        _l("Ба́бушка берёт ба́нку …", "Oma nimmt ein Glas Marmelade.", "варе́нья", "ба́нка wovon? Genitiv: варе́нье → варе́нья.", ("варе́нье", "Marmelade (Grundform)", "Nach einem Behälter steht der Genitiv, nicht die Grundform."), ("варе́ньем", "mit Marmelade", "Das ist der Instrumental. Gefragt ist „ein Glas wovon?“"), blick="varenye"),
        _l("На стеллаже́ пять …", "Im Regal sind fünf Gläser.", "ба́нок", "Nach пять steht der Genitiv Mehrzahl: ба́нка → ба́нок.", ("ба́нки", "Gläser", "ба́нки passt nach две, три, четы́ре. Bei пять: Genitiv Mehrzahl."), ("ба́нка", "Glas", "Nach einer Zahl ab zwei steht nicht die Grundform."), blick="stellazh"),
        _l("В я́щике мно́го …", "In der Kiste sind viele Kartoffeln.", "карто́шки", "Nach мно́го steht der Genitiv: карто́шка → карто́шки. Sie ist ein Sammelwort, nur Einzahl.", ("карто́шка", "Kartoffeln (Grundform)", "Nach мно́го nie die Grundform, sondern der Genitiv."), ("карто́шку", "Kartoffeln (Akkusativ)", "Das ist der Akkusativ (ich nehme …). Nach мно́го steht der Genitiv."), blick="kartoshka"),
        _l("У нас нет …", "Wir haben keinen Wein.", "вина́", "Nach нет steht der Genitiv: вино́ → вина́.", ("вино́", "Wein (Grundform)", "Nach нет steht der Genitiv."), ("вину́", "dem Wein (Dativ)", "Das ist der Dativ. нет verlangt den Genitiv."), blick="vino"),
        _l("Две … огурцо́в, пожа́луйста.", "Zwei Gläser Gurken bitte.", "ба́нки", "Nach две steht der Genitiv Einzahl: ба́нка → ба́нки.", ("ба́нок", "Gläser (nach 5 und mehr)", "ба́нок steht nach пять und mehr. Bei две: Genitiv Einzahl."), ("ба́нка", "Glas", "Nach две steht nicht die Grundform."), blick="ogurtsy"),
        _l("Ско́лько тут …?", "Wie viele Kartons sind hier?", "коро́бок", "Nach ско́лько steht der Genitiv Mehrzahl: коро́бка → коро́бок (ein о schiebt sich ein).", ("коро́бки", "Kartons", "Nach ско́лько steht der Genitiv Mehrzahl, nicht der Nominativ Mehrzahl."), ("коро́бка", "Karton", "Nach ско́лько steht nicht die Grundform."), blick="korobki"),
        _l("В ба́нке пять …", "Im Glas sind fünf Gurken.", "огурцо́в", "Nach пять steht der Genitiv Mehrzahl: огуре́ц → огурцо́в (das е fällt aus).", ("огурцы́", "die Gurken", "Nach пять steht der Genitiv Mehrzahl, nicht der Nominativ."), ("огурца́", "der Gurke (Genitiv Einzahl)", "Genitiv Einzahl gilt nach 2, 3, 4. Bei пять: Mehrzahl.")),
        _l("В фона́рике нет …", "In der Taschenlampe ist keine Batterie.", "батаре́йки", "Nach нет steht der Genitiv: батаре́йка → батаре́йки.", ("батаре́йка", "Batterie (Grundform)", "Nach нет steht der Genitiv."), ("батаре́йку", "die Batterie (Akkusativ)", "Der Akkusativ passt nach haben oder nehmen, nicht nach нет."), blick="fonarik"),
        _l("Здесь мешо́к …", "Hier ist ein Sack Mehl.", "муки́", "Ein Sack wovon? Genitiv: мука́ → муки́.", ("мука́", "Mehl (Grundform)", "Nach мешо́к steht der Genitiv."), ("му́ку", "Mehl (Akkusativ)", "Akkusativ nach nehmen oder kaufen. Hier: Behälter + Genitiv."), blick="meshok"),
        _l("У нас ма́ло …", "Wir haben wenig Waschpulver.", "порошка́", "Nach ма́ло steht der Genitiv: порошо́к → порошка́ (das о fällt aus).", ("порошо́к", "Waschpulver (Grundform)", "Nach ма́ло nie die Grundform."), ("порошку́", "dem Waschpulver (Dativ)", "Der Dativ passt nach к (zu). ма́ло verlangt den Genitiv."), blick="poroshok"),
    ]),
    dict(id="vorrat", titel="Sätze aus dem Keller", zeichen="🧩", art="bauen", runde=7,
         regel="<p>Baue den Satz. Nach <b>мно́го, ма́ло, нет, пять</b> und nach Behältern steht der <b>Genitiv</b>.</p>", aufgaben=[
        dict(ru="Ба́бушка берёт ба́нку огурцо́в.", de="Oma nimmt ein Glas Gurken.", dazu=["огурцы́"], auch=["Ба́нку огурцо́в берёт ба́бушка."], erkl="огурцо́в – Genitiv Mehrzahl, denn ein Glas wovon?"),
        dict(ru="В подва́ле мно́го карто́шки.", de="Im Keller sind viele Kartoffeln.", dazu=["карто́шка"], auch=["Мно́го карто́шки в подва́ле."], erkl="карто́шки – Genitiv, denn nach мно́го."),
        dict(ru="У нас нет вина́.", de="Wir haben keinen Wein.", dazu=["вино́"], auch=["Вина́ у нас нет."], erkl="вина́ – Genitiv, denn nach нет."),
        dict(ru="На стеллаже́ пять ба́нок.", de="Im Regal sind fünf Gläser.", dazu=["ба́нки"], auch=["Пять ба́нок на стеллаже́."], erkl="ба́нок – Genitiv Mehrzahl, denn nach пять."),
        dict(ru="Де́душка стои́т у котла́.", de="Opa steht am Kessel.", dazu=["котёл"], auch=["У котла́ стои́т де́душка."], erkl="у котла́ – Genitiv, denn у verlangt ihn."),
        dict(ru="Две ба́нки варе́нья стоя́т здесь.", de="Zwei Gläser Marmelade stehen hier.", dazu=["ба́нок"], auch=["Здесь стоя́т две ба́нки варе́нья."], erkl="ба́нки – Genitiv Einzahl nach две; варе́нья – Genitiv."),
        dict(ru="В фона́рике нет батаре́йки.", de="In der Taschenlampe ist keine Batterie.", dazu=["батаре́йка"], auch=["Батаре́йки в фона́рике нет."], erkl="батаре́йки – Genitiv, denn nach нет."),
        dict(ru="Ко́ля ест ло́жку варе́нья.", de="Kolja isst einen Löffel Marmelade.", dazu=["ло́жка"], namen=["Ко́ля"], auch=["Ло́жку варе́нья ест Ко́ля."], erkl="ло́жку – Akkusativ, denn was? варе́нья – Genitiv, denn ein Löffel wovon?"),
    ]),
    dict(id="paare", titel="Wovon und wie viel?", zeichen="🧺", art="paare", runde=3,
         regel="<p>Tippe links das russische und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Gefäße", paare=[["ба́нка", "das Glas (zum Einmachen)"], ["буты́лка", "die Flasche"], ["мешо́к", "der Sack"], ["коро́бка", "der Karton"], ["ведро́", "der Eimer"], ["бо́чка", "das Fass"]]),
        dict(titel="Wie viel?", paare=[["мно́го", "viel"], ["ма́ло", "wenig"], ["ско́лько", "wie viel"], ["не́сколько", "einige"], ["немно́го", "ein bisschen"], ["доста́точно", "genug"]]),
        dict(titel="Zahlen mit Glas", paare=[["одна́ ба́нка", "ein Glas"], ["две ба́нки", "zwei Gläser"], ["пять ба́нок", "fünf Gläser"], ["мно́го ба́нок", "viele Gläser"], ["нет ба́нок", "keine Gläser"]]),
        dict(titel="Im Keller", paare=[["варе́нье", "die Marmelade"], ["карто́шка", "die Kartoffeln"], ["мука́", "das Mehl"], ["капу́ста", "der Kohl"], ["огуре́ц", "die Gurke"]]),
    ]),
]
