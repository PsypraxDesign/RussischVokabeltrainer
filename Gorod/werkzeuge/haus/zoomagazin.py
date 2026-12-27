"""Zoofachgeschäft (зоомагази́н): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Grammatik: кого́? (Akkusativ belebt), корми́ть чем (Instrumental),
у меня́ есть / нет + Genitiv, Tierstimmen.
Raum: werkzeuge/haus_blender/zoomagazin.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py zoomagazin"""
from math import pi

ZIMMER = dict(titel=("Зоомагази́н", "Zoofachgeschäft"), praep="в", hin=("Я иду́ в зоомагази́н.", "Ich gehe ins Zoofachgeschäft."),
              laden="Die Meerschweinchen werden wach …", farbe="#3f7a5a", nebenan=["akvariumy"],
              hinweis="Du bist im Zoofachgeschäft «Друг». Schau dir die Tiere, das Futter und den Papagei an – tippe alles an. Durch die Tür rechts geht es zu den Aquarien.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("homyak", "хомя́к", "der Hamster", "m", "Но́чью хомя́к не спит.", "Nachts schläft der Hamster nicht.", "хомя́к – Nominativ, denn wer? Im Akkusativ: хомяка́ (belebt wie Genitiv)."),
    ("svinka", "морска́я сви́нка", "das Meerschweinchen", "f", "Морски́х сви́нок покупа́ют па́рой.", "Meerschweinchen kauft man zu zweit.", "морски́х сви́нок – Akkusativ Mehrzahl, denn wen kauft man? Lebewesen: wie im Genitiv. па́рой – Instrumental: als Paar."),
    ("krolik", "кро́лик", "das Kaninchen", "m", "Мы ко́рмим кро́лика се́ном.", "Wir füttern das Kaninchen mit Heu.", "кро́лика – Akkusativ, denn wen? Belebt: wie Genitiv. се́ном – Instrumental, denn womit?"),
    ("popugay", "попуга́й", "der Papagei", "m", "Попуга́й говори́т «приве́т».", "Der Papagei sagt „Hallo“.", "попуга́й – Nominativ, denn wer? Im Akkusativ: попуга́я."),
    ("cherepakha", "черепа́ха", "die Schildkröte", "f", "Я ви́жу черепа́ху.", "Ich sehe die Schildkröte.", "черепа́ху – Akkusativ, denn wen? Weiblich: -а → -у."),
    ("kletka", "кле́тка", "der Käfig", "f", "Хомя́к живёт в кле́тке.", "Der Hamster lebt im Käfig.", "в кле́тке – Präpositiv, denn wo? Endung -а → -е."),
    ("terrarium", "терра́риум", "das Terrarium", "m", "Черепа́ха сиди́т в терра́риуме.", "Die Schildkröte sitzt im Terrarium.", "в терра́риуме – Präpositiv, denn wo? Endung -е."),
    ("korm", "корм", "das Futter", "m", "Мне ну́жен корм для кота́.", "Ich brauche Futter für den Kater.", "для кота́ – Genitiv, denn для (für) verlangt ihn. кот → кота́."),
    ("miska", "ми́ска", "der Napf", "f", "В ми́ске вода́.", "Im Napf ist Wasser.", "в ми́ске – Präpositiv, denn wo? Endung -а → -е."),
    ("povodok", "поводо́к", "die Leine", "m", "Соба́ка гуля́ет на поводке́.", "Der Hund geht an der Leine spazieren.", "на поводке́ – Präpositiv, denn wo? (an der Leine). Das о fällt aus: поводо́к → поводке́."),
    ("osheynik", "оше́йник", "das Halsband", "m", "Ко́шке ну́жен оше́йник.", "Die Katze braucht ein Halsband.", "ко́шке – Dativ, denn wem ist es nötig?"),
    ("lezhanka", "лежа́нка", "das Körbchen (Schlafplatz)", "f", "Пёс спит на лежа́нке.", "Der Hund schläft im Körbchen.", "на лежа́нке – Präpositiv, denn wo? Endung -а → -е."),
    ("kogtetochka", "когтето́чка", "der Kratzbaum", "f", "Ко́шка то́чит ко́гти о когтето́чку.", "Die Katze wetzt ihre Krallen am Kratzbaum.", "о когтето́чку – Akkusativ, denn о (an, gegen) bei Bewegung; когтето́чка von ко́готь, Kralle."),
    ("myach", "мяч", "der Ball", "m", "Соба́ка игра́ет с мячо́м.", "Der Hund spielt mit dem Ball.", "с мячо́м – Instrumental, denn с (mit) verlangt ihn. Die Betonung liegt auf der Endung."),
    ("koleso", "колесо́", "das Laufrad", "n", "Хомя́к бе́гает в колесе́.", "Der Hamster läuft im Rad.", "в колесе́ – Präpositiv, denn wo? Betonung wandert ans Ende."),
    ("domik", "до́мик", "das Häuschen", "m", "Хомя́к пря́чется в до́мике.", "Der Hamster versteckt sich im Häuschen.", "в до́мике – Präpositiv, denn wo? Verkleinerung von дом."),
    ("seno", "се́но", "das Heu", "n", "Кро́лики едя́т мно́го се́на.", "Kaninchen fressen viel Heu.", "мно́го се́на – Genitiv, denn nach мно́го. Endung -о → -а."),
    ("kassa", "ка́сса", "die Kasse", "f", "Плати́те на ка́ссе.", "Bezahlen Sie an der Kasse.", "на ка́ссе – Präpositiv, denn wo? Endung -а → -е."),
]

U = [
    ("stena", "стена́", "die Wand", "f", "На стене́ карти́ны.", "An der Wand hängen Bilder.", "на стене́ – Präpositiv, denn wo?"),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Потоло́к высо́кий.", "Die Decke ist hoch.", "männlich: высо́кий потоло́к."),
    ("pol", "пол", "der Fußboden", "m", "Пол чи́стый.", "Der Boden ist sauber.", "männlich: чи́стый пол."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "männlich: бе́лый пли́нтус."),
    ("okno", "окно́", "das Schaufenster", "n", "Из окна́ ви́дно пло́щадь.", "Durchs Fenster sieht man den Platz.", "из окна́ – Genitiv, denn из (aus) verlangt ihn."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "На подоко́ннике стоя́т цветы́.", "Auf der Fensterbank stehen Blumen.", "на подоко́ннике – Präpositiv, denn wo?"),
    ("dver", "дверь", "die Tür", "f", "За две́рью аква́риумы.", "Hinter der Tür sind die Aquarien.", "за две́рью – Instrumental, denn за bei „wo?“: дверь → две́рью."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у (bei) verlangt ihn."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Ла́мпа включена́ в розе́тку.", "Die Lampe ist eingesteckt.", "в розе́тку – Akkusativ, denn wohin?"),
    ("lyustra", "ла́мпа на потолке́", "die Deckenlampe", "f", "Ла́мпа гори́т.", "Die Lampe brennt.", "weiblich: гори́т wie bei он und она́."),
    ("vyveska", "вы́веска", "das Ladenschild", "f", "На вы́веске напи́сано «Друг».", "Auf dem Schild steht „Freund“.", "на вы́веске – Präpositiv, denn wo? напи́сано – es steht geschrieben."),
    ("ukazatel", "указа́тель", "der Wegweiser", "m", "Указа́тель пока́зывает на аква́риумы.", "Der Wegweiser zeigt zu den Aquarien.", "на аква́риумы – Akkusativ, denn wohin?"),
    ("plakat", "плака́т", "das Plakat", "m", "Пито́мец — не игру́шка!", "Ein Haustier ist kein Spielzeug!", "Der Gedankenstrich ersetzt „ist“: пито́мец – игру́шка."),
    ("kartina", "карти́на", "das Bild", "f", "На карти́не кро́лик и де́рево.", "Auf dem Bild sind ein Kaninchen und ein Baum.", "на карти́не – Präpositiv, denn wo?"),
    ("tumba", "ту́мба", "die Konsole (Tisch)", "f", "Кле́тка стои́т на ту́мбе.", "Der Käfig steht auf dem Tisch.", "на ту́мбе – Präpositiv, denn wo?"),
    ("opilki", "опи́лки", "die Einstreu (Sägespäne)", "pl", "Хомя́к ро́ет опи́лки.", "Der Hamster wühlt in der Streu.", "опи́лки – Akkusativ Mehrzahl, denn was?"),
    ("poilka", "пои́лка", "die Trinkflasche", "f", "В пои́лке све́жая вода́.", "In der Trinkflasche ist frisches Wasser.", "в пои́лке – Präpositiv, denn wo?"),
    ("tsennik", "це́нник", "das Preisschild", "m", "На це́ннике цена́.", "Auf dem Schild steht der Preis.", "на це́ннике – Präpositiv, denn wo?"),
    ("volyer", "волье́р", "das Gehege", "m", "Кро́лики гуля́ют в волье́ре.", "Die Kaninchen laufen im Gehege.", "в волье́ре – Präpositiv, denn wo? Endung -е."),
    ("pesok", "песо́к", "der Sand", "m", "Черепа́ха лю́бит тёплый песо́к.", "Die Schildkröte mag warmen Sand.", "песо́к – Akkusativ, denn was? Unbelebt: wie im Nominativ."),
    ("kamen", "ка́мень", "der Stein", "m", "Черепа́ха сиди́т у ка́мня.", "Die Schildkröte sitzt am Stein.", "у ка́мня – Genitiv, denn у verlangt ihn: das е fällt aus."),
    ("rasteniye", "расте́ние", "die Pflanze", "n", "Расте́ние стои́т в горшке́.", "Die Pflanze steht im Topf.", "в горшке́ – Präpositiv, denn wo?"),
    ("lampa", "ла́мпа", "die Wärmelampe", "f", "Черепа́хе нужна́ тёплая ла́мпа.", "Die Schildkröte braucht eine Wärmelampe.", "черепа́хе – Dativ, denn wem ist sie nötig?"),
    ("zherdochka", "жёрдочка", "die Sitzstange", "f", "Ке́ша сиди́т на жёрдочке.", "Kescha sitzt auf der Stange.", "на жёрдочке – Präpositiv, denn wo?"),
    ("kormushka", "корму́шка", "der Futternapf (für Vögel)", "f", "В корму́шке оре́хи.", "Im Napf sind Nüsse.", "в корму́шке – Präpositiv, denn wo?"),
    ("zerkaltse", "зе́ркальце", "der kleine Spiegel", "n", "Ке́ша лю́бит своё зе́ркальце.", "Kescha liebt seinen Spiegel.", "своё зе́ркальце – Akkusativ, denn was? Sächlich: wie im Nominativ."),
    ("kolokolchik", "колоко́льчик", "das Glöckchen", "m", "Колоко́льчик звени́т.", "Das Glöckchen klingelt.", "männlich: звени́т wie bei он."),
    ("kesha", "табли́чка с и́менем", "das Namensschild", "f", "Попуга́я зову́т Ке́ша.", "Der Papagei heißt Kescha.", "попуга́я – Akkusativ, denn wen (nennt man so)? Lebewesen: wie im Genitiv."),
    ("myshka", "игру́шечная мышь", "die Spielmaus", "f", "Му́ся игра́ет с мы́шью.", "Musja spielt mit der Maus.", "с мы́шью – Instrumental, denn с (mit) verlangt ihn."),
    ("koshka", "ко́шка", "die Katze", "f", "У нас есть ко́шка Му́ся.", "Wir haben eine Katze namens Musja.", "у нас есть – „wir haben“: nach есть steht der Nominativ ко́шка."),
    ("nadpis", "на́дпись", "das Hinweisschild", "f", "Му́ся не продаётся!", "Musja ist unverkäuflich!", "продаётся – wird verkauft (Verb auf -ся)."),
    ("kost", "игру́шка-ко́сточка", "der Spielknochen", "f", "Щено́к грызёт ко́сточку.", "Der Welpe nagt an einem Knochen.", "ко́сточку – Akkusativ, denn was?"),
    ("stellazh", "стелла́ж", "das Regal", "m", "Корм стои́т на стеллаже́.", "Das Futter steht im Regal.", "на стеллаже́ – Präpositiv, denn wo?"),
    ("polka", "по́лка", "das Regalbrett", "f", "На по́лке корм для хомяко́в.", "Auf dem Brett ist Hamsterfutter.", "для хомяко́в – Genitiv Mehrzahl, denn для verlangt ihn."),
    ("konservy", "консе́рвы", "die Dosen (Nassfutter)", "pl", "Коту́ нра́вятся консе́рвы.", "Dem Kater schmecken die Dosen.", "коту́ – Dativ, denn wem? консе́рвы – Nominativ: sie gefallen."),
    ("lakomstva", "ла́комства", "die Leckerlis", "pl", "Соба́ка про́сит ла́комства.", "Der Hund bettelt um Leckerlis.", "ла́комства – Akkusativ Mehrzahl, denn was? проси́ть – bitten um."),
    ("shampun", "шампу́нь", "das Shampoo", "m", "Мне ну́жен шампу́нь для соба́ки.", "Ich brauche ein Hundeshampoo.", "для соба́ки – Genitiv, denn для."),
    ("shchyotka", "щётка", "die Bürste", "f", "Мы че́шем кота́ щёткой.", "Wir bürsten den Kater mit der Bürste.", "кота́ – Akkusativ, denn wen? щёткой – Instrumental, denn womit?"),
    ("perenoska", "перено́ска", "die Transportbox", "f", "Кота́ несу́т в перено́ске.", "Den Kater trägt man in der Box.", "в перено́ске – Präpositiv, denn wo?"),
    ("lotok", "лото́к", "das Katzenklo", "m", "Ко́шка хо́дит в лото́к.", "Die Katze geht aufs Katzenklo.", "в лото́к – Akkusativ, denn wohin? Das о fällt aus im Genitiv: лотка́."),
    ("lopatka", "сово́к", "die kleine Schaufel", "m", "Возьми́ сово́к.", "Nimm die Schaufel.", "сово́к – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("prilavok", "прила́вок", "die Theke", "m", "Продаве́ц стои́т за прила́вком.", "Der Verkäufer steht hinter der Theke.", "за прила́вком – Instrumental, denn за bei „wo?“."),
    ("banka", "ба́нка для прию́та", "die Spendendose fürs Tierheim", "f", "Брось моне́ту в ба́нку!", "Wirf eine Münze in die Dose!", "в ба́нку – Akkusativ, denn wohin?"),
    ("paket", "паке́т", "die Tüte", "m", "Положи́те всё в паке́т.", "Legen Sie alles in die Tüte.", "в паке́т – Akkusativ, denn wohin?"),
    ("kryuchki", "крючки́", "die Haken", "pl", "Поводки́ вися́т на крючка́х.", "Die Leinen hängen an den Haken.", "на крючка́х – Präpositiv Mehrzahl, denn wo?"),
    ("kovrik", "ко́врик", "die Fußmatte", "m", "Вы́трите но́ги о ко́врик.", "Treten Sie sich die Füße ab.", "о ко́врик – Akkusativ, denn о (an) bei Bewegung."),
    ("tsvetok", "цвето́к", "die Zimmerpflanze", "m", "Цвето́к стои́т у окна́.", "Die Pflanze steht am Fenster.", "у окна́ – Genitiv, denn у verlangt ihn."),
    ("meshok", "мешо́к се́на", "der Heusack", "m", "Здесь мешо́к се́на.", "Hier ist ein Sack Heu.", "мешо́к се́на – Genitiv, denn ein Sack wovon?"),
    ("prodavets", "продаве́ц", "der Verkäufer", "m", "Продаве́ц даёт сове́т.", "Der Verkäufer gibt Rat.", "сове́т – Akkusativ, denn was? Männlich und unbelebt."),
]

_KASSE = dict(x=1.45, z=-0.55, ry=pi)          # Platz hinter der Theke (in den Geschichten; sonst steht Boris an der Tür und verdeckt nichts)

RAUM = dict(
    start=dict(x=3.45, z=-0.75, dreh=0.0, neig=-0.18),
    orte=[dict(ru="Весь магази́н", de="ganzer Laden"),
          dict(ru="Зве́рьки", de="Gehege", x=2.8, z=-2.7, dreh=0.1, neig=-0.3),
          dict(ru="Черепа́ха", de="Terrarium", x=5.6, z=-3.0, dreh=-0.25, neig=-0.3),
          dict(ru="Попуга́й", de="Papagei", x=4.7, z=-3.0, dreh=-1.3, neig=-0.1),
          dict(ru="Корм", de="Futterregal", x=2.2, z=-2.8, dreh=pi / 2, neig=-0.1),
          dict(ru="Ко́шка и лежа́нка", de="Katze und Körbchen", x=4.4, z=-1.8, dreh=-pi / 2 - 0.45, neig=-0.2),
          dict(ru="Ка́сса и поводки́", de="Kasse und Leinen", x=1.6, z=-2.8, dreh=pi, neig=-0.15)],
    figuren=dict(
        prodavets=dict(name="Бори́с", stimme="maennlich", haar="#4a3524", oben="#3f7a5a", hose="#3a3f4a", x=0.3, z=-0.38, ry=2.4),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, x=3.6, z=-2.0, ry=pi, weg=True),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", x=4.2, z=-2.0, ry=pi, weg=True)),
)

# Kamerastandplätze der Geschichten (so sind die Sprechenden im Bild)
_THEKE = dict(x=3.4, z=-1.25, auf=dict(x=1.5, y=1.2, z=-1.3))
_REGAL = dict(x=3.5, z=-2.45, auf=dict(x=0.8, y=1.1, z=-2.55))
_KAEFIG = dict(x=1.5, z=-1.85, auf=dict(x=1.45, y=1.05, z=-4.2))
_DENKT = dict(x=1.75, z=-1.95, auf=dict(x=1.75, y=1.15, z=-3.7))
_DOSEN = [0.22, 0.65, -2.8, 0.39, 0.92, -1.86]
_GLAESER = [0.19, 1.19, -2.77, 0.38, 1.41, -1.87]
_HAMSTER = [0.86, 0.87, -4.56, 1.05, 1.06, -4.38]
_GITTER = [0.45, 0.77, -4.85, 1.55, 1.33, -4.3]
_HAUS = [1.14, 0.87, -4.78, 1.44, 1.14, -4.56]

GESCHICHTEN = [
    dict(id="popugay", ru="Попуга́й всё зна́ет", de="Der Papagei weiß alles", zeichen="🦜", thema="Was der Papagei nachspricht",
         szenen=[
             dict(ru="В зоомагази́не живёт попуга́й Ке́ша.", de="Im Zoogeschäft wohnt der Papagei Kescha.", blick="popugay", figuren=dict(masha=dict(x=5.2, z=-3.0, ry=1.6, weg=False), papa=dict(x=4.6, z=-2.4, ry=1.0, weg=False), prodavets=dict(_KASSE))),
             dict(ru="Он повторя́ет всё, что слы́шит.", de="Er wiederholt alles, was er hört.", blick="popugay"),
             dict(ru="Приве́т! Приве́т!", de="Hallo! Hallo!", wer="masha", blick="popugay"),
             dict(ru="Ке́ша говори́т: «Приве́т, краса́вица!»", de="Kescha sagt: „Hallo, Schöne!“", blick="popugay"),
             dict(ru="Ма́ша смеётся, а па́па красне́ет.", de="Mascha lacht, und Papa wird rot.", blick="kesha"),
             dict(ru="Како́й до́брый попуга́й!", de="Was für ein netter Papagei!", wer="masha", ort=dict(x=3.7, z=-3.25, auf=dict(x=6.2, y=1.35, z=-3.1)), figuren=dict(masha=dict(x=5.3, z=-2.9, ry=-1.25, weg=False), papa=dict(x=5.55, z=-2.3, ry=-1.4, weg=False))),
             dict(ru="Пото́м Ке́ша кричи́т: «Андре́й, плати́!»", de="Dann ruft Kescha: „Andrej, bezahl!“", blick="popugay", figuren=dict(masha=dict(x=5.2, z=-3.0, ry=1.6, weg=False), papa=dict(x=4.6, z=-2.4, ry=1.0, weg=False))),
             dict(ru="Отку́да он зна́ет моё и́мя?", de="Woher kennt er meinen Namen?", wer="papa", figuren=dict(papa=dict(x=4.5, z=-2.6, ry=0.7, weg=False))),
             dict(ru="Ты сам сказа́л: «Андре́й».", de="Du hast selbst „Andrej“ gesagt.", wer="prodavets", figuren=dict(prodavets=dict(x=4.4, z=-1.8, ry=2.7))),
             dict(ru="А почему́ «плати́»?", de="Und warum „bezahl“?", wer="papa"),
             dict(ru="Э́то он говори́т всем.", de="Das sagt er zu allen.", wer="prodavets"),
             dict(ru="Ке́ша гро́мко смеётся: «Ха-ха-ха!»", de="Kescha lacht laut: „Hahaha!“", blick="popugay"),
         ],
         fragen=[
             ("Где живёт Ке́ша?", "Wo wohnt Kescha?", ("Он живёт в зоомагази́не.", "Er wohnt im Zoogeschäft."),
              [("Он живёт у Ма́ши.", "Er wohnt bei Mascha.", "Mascha besucht ihn nur. Lies den ersten Satz."), ("Он живёт в лесу́.", "Er wohnt im Wald.", "Der erste Satz nennt den Ort.")]),
             ("Что де́лает Ке́ша?", "Was macht Kescha?", ("Он повторя́ет всё, что слы́шит.", "Er wiederholt alles, was er hört."),
              [("Он всё вре́мя спит.", "Er schläft die ganze Zeit.", "Er ruft und lacht. Lies den zweiten Satz."), ("Он пло́хо слы́шит.", "Er hört schlecht.", "Im Gegenteil: Er merkt sich die Wörter.")]),
             ("Отку́да Ке́ша зна́ет и́мя Андре́я?", "Woher kennt Kescha den Namen Andrejs?", ("Андре́й сам сказа́л своё и́мя.", "Andrej hat seinen Namen selbst gesagt."),
              [("Ма́ша сказа́ла попуга́ю.", "Mascha hat es dem Papagei gesagt.", "Der Verkäufer erklärt es: Wer hat das Wort gesagt?"), ("Попуга́й прочита́л э́то на табли́чке.", "Der Papagei hat es auf dem Schild gelesen.", "Papageien lesen nicht.")]),
             ("Что Ке́ша говори́т всем?", "Was sagt Kescha zu allen?", ("Он всем говори́т «плати́».", "Er sagt allen „bezahl“."),
              [("Он всем говори́т «приве́т, краса́вица».", "Er sagt allen „Hallo, Schöne“.", "Das sagt er zu Mascha. Der Verkäufer spricht vom Bezahlen."), ("Он всем говори́т «споко́йной но́чи».", "Er sagt allen „gute Nacht“.", "Davon ist nirgends die Rede.")]),
         ], ordnen=[1, 3, 4, 7, 9]),
    dict(id="korm", ru="Корм для Ба́рсика", de="Futter für Barsik", zeichen="🐈", thema="Was braucht der Kater? Мне ну́жно",
         szenen=[
             dict(ru="Ма́ша и па́па прихо́дят в зоомагази́н.", de="Mascha und Papa kommen ins Zoogeschäft.", ort=dict(x=2.3, z=-0.35, auf=dict(x=3.3, y=1.75, z=-3.0)), figuren=dict(masha=dict(x=3.0, z=-2.0, ry=-0.35, weg=False), papa=dict(x=3.7, z=-2.0, ry=-0.45, weg=False), prodavets=dict(_KASSE))),
             dict(ru="Нам ну́жен корм для кота́.", de="Wir brauchen Futter für den Kater.", wer="papa", ort=_THEKE, figuren=dict(papa=dict(x=1.95, z=-2.05, ry=-0.15, weg=False), masha=dict(x=1.1, z=-2.0, ry=0.3, weg=False), prodavets=dict(_KASSE))),
             dict(ru="Како́й у вас кот?", de="Was für einen Kater haben Sie?", wer="prodavets", ort=_THEKE),
             dict(ru="Ры́жий и о́чень ле́нивый.", de="Rot und sehr faul.", wer="masha", ort=_THEKE),
             dict(ru="Тогда́ вам ну́жен корм с ры́бой.", de="Dann brauchen Sie Futter mit Fisch.", wer="prodavets", ort=dict(_REGAL, zeige=_DOSEN), figuren=dict(prodavets=dict(x=0.95, z=-3.45, ry=1.1), masha=dict(x=1.1, z=-1.5, ry=2.0, weg=False), papa=dict(x=1.75, z=-3.55, ry=0.9, weg=False))),
             dict(ru="А ла́комства?", de="Und Leckerlis?", wer="masha", ort=dict(_REGAL, zeige=_GLAESER)),
             dict(ru="Ла́комства — то́лько немно́го.", de="Leckerlis nur ein wenig.", wer="prodavets", ort=dict(_REGAL, zeige=_GLAESER)),
             dict(ru="Ма́ша кладёт в корзи́ну пять ба́нок.", de="Mascha legt fünf Dosen in den Korb.", ort=dict(_REGAL, zeige=_DOSEN)),
             dict(ru="Па́па смо́трит на це́нник.", de="Papa schaut auf das Preisschild.", ort=_REGAL, figuren=dict(papa=dict(x=1.15, z=-3.0, ry=-1.9, weg=False))),
             dict(ru="Пять? Э́то же на це́лую неде́лю!", de="Fünf? Das reicht ja eine ganze Woche!", wer="papa", ort=_REGAL, figuren=dict(papa=dict(x=1.6, z=-3.2, ry=0.9, weg=False))),
             dict(ru="Для Ба́рсика — три дня!", de="Für Barsik drei Tage!", wer="masha", ort=_REGAL),
             dict(ru="Они́ беру́т де́сять ба́нок и пла́тят в ка́ссе.", de="Sie nehmen zehn Dosen und zahlen an der Kasse.", ort=_THEKE, figuren=dict(papa=dict(x=1.95, z=-2.05, ry=-0.15, weg=False), masha=dict(x=1.1, z=-2.0, ry=0.3, weg=False), prodavets=dict(_KASSE))),
         ],
         fragen=[
             ("Кому́ ну́жен корм?", "Für wen ist das Futter?", ("Корм ну́жен коту́.", "Das Futter ist für den Kater."),
              [("Корм ну́жен соба́ке.", "Das Futter ist für den Hund.", "Vom Hund ist nicht die Rede. Denk an den zweiten Satz."), ("Корм ну́жен хомяку́.", "Das Futter ist für den Hamster.", "Der Name im Titel gehört zu einem anderen Tier.")]),
             ("Како́й кот у Ма́ши?", "Was für einen Kater hat Mascha?", ("Он ры́жий и ле́нивый.", "Er ist rot und faul."),
              [("Он чёрный и бы́стрый.", "Er ist schwarz und schnell.", "Lies, was Mascha antwortet."), ("Он бе́лый и ма́ленький.", "Er ist weiß und klein.", "Mascha nennt eine andere Farbe.")]),
             ("Ско́лько ба́нок они́ в конце́ беру́т?", "Wie viele Dosen nehmen sie am Ende?", ("Они́ беру́т де́сять ба́нок.", "Sie nehmen zehn Dosen."),
              [("Они́ беру́т пять ба́нок.", "Sie nehmen fünf Dosen.", "Fünf legt Mascha zuerst hinein. Am Ende werden es mehr."), ("Они́ беру́т три ба́нки.", "Sie nehmen drei Dosen.", "Drei ist die Zahl der Tage, nicht der Dosen.")]),
             ("Ско́лько ла́комств мо́жно дава́ть?", "Wie viele Leckerlis darf man geben?", ("То́лько немно́го.", "Nur ein wenig."),
              [("Мно́го.", "Viele.", "Der Verkäufer sagt das Gegenteil."), ("Нельзя́ совсе́м.", "Überhaupt nicht.", "Erlaubt ist etwas, nur wenig.")]),
         ], ordnen=[2, 5, 8, 10, 12]),
    dict(id="hochet", ru="Хочу́ хомяка́!", de="Ich will einen Hamster!", zeichen="🐹", thema="Ein Tier will gut überlegt sein",
         szenen=[
             dict(ru="Ма́ша смо́трит на хомяка́.", de="Mascha schaut den Hamster an.", ort=dict(_KAEFIG, zeige=_HAMSTER), figuren=dict(masha=dict(x=0.6, z=-3.75, ry=0.9, weg=False), papa=dict(x=1.9, z=-3.75, ry=-0.4, weg=False), prodavets=dict(_KASSE))),
             dict(ru="Па́па, я хочу́ хомяка́! Сейча́с!", de="Papa, ich will einen Hamster! Sofort!", wer="masha", ort=_KAEFIG),
             dict(ru="Сейча́с? А кто бу́дет его́ корми́ть?", de="Sofort? Und wer füttert ihn?", wer="papa", ort=_KAEFIG),
             dict(ru="Я! Ка́ждый день!", de="Ich! Jeden Tag!", wer="masha", ort=_KAEFIG),
             dict(ru="Продаве́ц спра́шивает: «А кле́тка у вас есть?»", de="Der Verkäufer fragt: „Haben Sie denn einen Käfig?“", ort=dict(_KAEFIG, zeige=_GITTER), figuren=dict(prodavets=dict(x=2.55, z=-3.4, ry=-0.45))),
             dict(ru="Нет, и се́на то́же нет.", de="Nein, und Heu auch nicht.", wer="papa", ort=_KAEFIG),
             dict(ru="Тогда́ не покупа́йте его́ сего́дня.", de="Dann kaufen Sie ihn heute nicht.", wer="prodavets", ort=_KAEFIG),
             dict(ru="Снача́ла кле́тка, корм и до́мик.", de="Zuerst Käfig, Futter und Häuschen.", wer="prodavets", ort=dict(_KAEFIG, zeige=_HAUS)),
             dict(ru="И по́мните: хомя́к спит днём.", de="Und denken Sie daran: Der Hamster schläft am Tag.", wer="prodavets", ort=dict(_KAEFIG, zeige=_HAMSTER)),
             dict(ru="Ма́ша ду́мает до́лго.", de="Mascha denkt lange nach.", ort=_DENKT, figuren=dict(masha=dict(x=1.3, z=-3.4, ry=0.15, weg=False), papa=dict(x=2.15, z=-3.65, ry=-0.3, weg=False), prodavets=dict(x=2.95, z=-3.8, ry=-0.6))),
             dict(ru="Я подожду́ неде́лю и всё пригото́влю.", de="Ich warte eine Woche und bereite alles vor.", wer="masha", ort=_DENKT),
             dict(ru="Молоде́ц, — говори́т па́па. — Так и на́до.", de="„Gut so“, sagt Papa. „So macht man das.“", ort=_DENKT),
         ],
         fragen=[
             ("Чего́ хо́чет Ма́ша?", "Was will Mascha?", ("Она́ хо́чет хомяка́.", "Sie will einen Hamster."),
              [("Она́ хо́чет попуга́я.", "Sie will einen Papagei.", "Der Papagei kommt nicht vor. Lies den ersten Satz."), ("Она́ хо́чет соба́ку.", "Sie will einen Hund.", "Kein Hund in dieser Geschichte.")]),
             ("Чего́ нет у па́пы и Ма́ши?", "Was haben Papa und Mascha nicht?", ("У них нет кле́тки и се́на.", "Sie haben keinen Käfig und kein Heu."),
              [("У них нет де́нег.", "Sie haben kein Geld.", "Geld spielt hier keine Rolle."), ("У них нет ми́ски и воды́.", "Sie haben keinen Napf und kein Wasser.", "Der Verkäufer fragt nach etwas anderem.")]),
             ("Когда́ спит хомя́к?", "Wann schläft der Hamster?", ("Он спит днём.", "Er schläft am Tag."),
              [("Он спит но́чью.", "Er schläft nachts.", "Nachts ist der Hamster wach. Lies den neunten Satz."), ("Он никогда́ не спит.", "Er schläft nie.", "Jedes Tier schläft.")]),
             ("Что реша́ет Ма́ша?", "Was beschließt Mascha?", ("Она́ подождёт неде́лю.", "Sie wartet eine Woche."),
              [("Она́ ку́пит хомяка́ сего́дня.", "Sie kauft den Hamster heute.", "Der Verkäufer rät ab, und sie hört auf ihn."), ("Она́ ку́пит черепа́ху.", "Sie kauft eine Schildkröte.", "Von der Schildkröte sagt sie nichts.")]),
         ], ordnen=[2, 3, 6, 8, 11]),
]

AUFTRAG = dict(stufe="Im Laden helfen", titel="Помоги́ Бори́су", text="Der Verkäufer Boris braucht Hilfe. Hör zu und tippe das richtige Ding oder Tier an.", runde=8, aufgaben=[
    dict(ru="Покажи́, где хомя́к!", de="Zeig, wo der Hamster ist!", ziel="homyak", hinweis="Er sitzt im Käfig links.", danach=("Вот он! Тс-с, он спит.", "Da ist er! Pst, er schläft."), falsch=dict(svinka="Das ist ein Meerschweinchen. Der Hamster ist kleiner.", krolik="Das ist ein Kaninchen mit langen Ohren.")),
    dict(ru="Дай сви́нке се́на.", de="Gib dem Meerschweinchen Heu.", ziel="seno", hinweis="сви́нке – Dativ, denn wem? Heu ist gelb.", danach=("Спаси́бо! Хрум-хрум.", "Danke! Knusper."), falsch=dict(korm="Das ist Futter in der Tüte. се́но ist Heu.")),
    dict(ru="Нале́й воды́ в пои́лку.", de="Füll Wasser in die Trinkflasche.", ziel="poilka", hinweis="Sie hängt am Hamsterkäfig.", danach=("Тепе́рь есть вода́.", "Jetzt ist Wasser da."), falsch=dict(miska="Das ist der Napf. пои́лка ist die Flasche.")),
    dict(ru="Накорми́ черепа́ху.", de="Füttere die Schildkröte.", ziel="cherepakha", hinweis="черепа́ху – Akkusativ, denn wen? Sie sitzt im Terrarium.", danach=("Она́ ест сала́т.", "Sie frisst Salat."), falsch=dict(terrarium="Das ist das Terrarium. Gesucht ist das Tier selbst.")),
    dict(ru="Включи́ ла́мпу в терра́риуме.", de="Schalte die Lampe im Terrarium ein.", ziel="lampa", hinweis="Sie steht oben am Terrarium.", danach=("Тепе́рь ей тепло́.", "Jetzt ist ihr warm."), falsch=dict(lyustra="Das ist die Deckenlampe. Die Wärmelampe steht am Terrarium.")),
    dict(ru="Где попуга́й Ке́ша?", de="Wo ist der Papagei Kescha?", ziel="popugay", hinweis="Er sitzt auf der Stange rechts.", danach=("Приве́т, краса́вица!", "Hallo, Schöne!"), falsch=dict(zherdochka="Das ist die Stange. Gesucht ist der Vogel.")),
    dict(ru="Возьми́ поводо́к.", de="Nimm die Leine.", ziel="povodok", hinweis="Sie hängt an den Haken an der Südwand.", danach=("Тепе́рь мо́жно гуля́ть.", "Jetzt kann man spazieren gehen."), falsch=dict(osheynik="Das ist das Halsband. Die Leine ist lang.")),
    dict(ru="Приме́рь оше́йник.", de="Probier das Halsband an.", ziel="osheynik", hinweis="Rund, neben den Leinen.", danach=("Краси́вый!", "Schön!"), falsch=dict(povodok="Das ist die Leine.")),
    dict(ru="Положи́ мяч в корзи́ну.", de="Leg den Ball in den Korb.", ziel="myach", hinweis="Die bunten Bälle im Korb unten im Regal.", danach=("Ура́!", "Hurra!"), falsch=dict(koleso="Das ist das Laufrad für den Hamster.")),
    dict(ru="Дай ко́шке лежа́нку.", de="Gib der Katze das Körbchen.", ziel="lezhanka", hinweis="Der runde Korb mit Kissen.", danach=("Му́ся дово́льна.", "Musja ist zufrieden."), falsch=dict(kogtetochka="Das ist der Kratzbaum.")),
    dict(ru="Где Му́ся? Покажи́ ко́шку.", de="Wo ist Musja? Zeig die Katze.", ziel="koshka", hinweis="Sie liegt oben auf dem Kratzbaum.", danach=("Мур-р-р…", "Schnurr …"), falsch=dict(myshka="Das ist die Spielmaus.")),
    dict(ru="Положи́ моне́ту в ба́нку.", de="Leg eine Münze in die Dose.", ziel="banka", hinweis="Auf der Theke, für das Tierheim.", danach=("Спаси́бо за прию́т!", "Danke für das Tierheim!"), falsch=dict(kassa="Die Spende kommt in die Dose, nicht in die Kasse.")),
    dict(ru="Заплати́ в ка́ссе.", de="Bezahl an der Kasse.", ziel="kassa", hinweis="Der Computer auf der Theke.", danach=("Спаси́бо за поку́пку!", "Danke für den Einkauf!"), falsch=dict(banka="Das ist die Spendendose. Bezahlt wird an der Kasse.")),
    dict(ru="Покажи́ когтето́чку.", de="Zeig den Kratzbaum.", ziel="kogtetochka", hinweis="Rechts, mit Stämmen aus Seil.", danach=("Му́ся её лю́бит.", "Musja liebt ihn."), falsch=dict(lezhanka="Das ist der Schlafplatz.")),
])

REGEL_KOGO = ("<p><b>Wen kaufe ich?</b> Bei männlichen Lebewesen und bei Lebewesen in der Mehrzahl ist der Akkusativ wie der <b>Genitiv</b>; weibliche auf -а bekommen <b>-у</b>.</p>"
              "<table><tr><th>Grundform</th><th>Akkusativ</th></tr><tr><td>хомя́к</td><td><b>хомяка́</b></td></tr><tr><td>кро́лик</td><td><b>кро́лика</b></td></tr>"
              "<tr><td>попуга́й</td><td><b>попуга́я</b></td></tr><tr><td>черепа́ха</td><td><b>черепа́ху</b></td></tr><tr><td>ры́бка</td><td><b>ры́бку</b></td></tr></table>")
REGEL_CHEM = ("<p><b>Корми́ть кого́? чем?</b> Das Tier steht im Akkusativ, das Futter im <b>Instrumental</b>: <b>Мы ко́рмим кро́лика се́ном</b>.</p>"
              "<p><b>У меня́ есть / нет:</b> nach <b>есть</b> der Nominativ, nach <b>нет</b> der Genitiv.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="kogo", titel="Wen kaufen wir?", zeichen="🐹", art="luecke", regel=REGEL_KOGO, runde=7, aufgaben=[
        _l("Я куплю́ …", "Ich kaufe einen Hamster.", "хомяка́", "Wen? Akkusativ, belebt: хомя́к → хомяка́.", ("хомя́к", "der Hamster (Grundform)", "Nach куплю́ steht der Akkusativ, bei Tieren wie der Genitiv."), ("хомяко́м", "mit dem Hamster", "Das ist der Instrumental. Gefragt ist „wen?“"), blick="homyak"),
        _l("Ма́ша ви́дит …", "Mascha sieht das Kaninchen.", "кро́лика", "Wen sieht sie? Akkusativ, belebt: -а.", ("кро́лик", "das Kaninchen (Grundform)", "Lebewesen ändern sich im Akkusativ."), ("кро́лику", "dem Kaninchen", "Das ist der Dativ (wem?). Gefragt ist wen?"), blick="krolik"),
        _l("Мы покупа́ем …", "Wir kaufen eine Schildkröte.", "черепа́ху", "Weiblich: -а → -у.", ("черепа́ха", "die Schildkröte (Grundform)", "Nach покупа́ть steht der Akkusativ."), ("черепа́хи", "der Schildkröte", "Das ist der Genitiv."), blick="cherepakha"),
        _l("Па́па хо́чет …", "Papa will einen Papagei.", "попуга́я", "Wen will er? Akkusativ, denn das Tier lebt: попуга́й → попуга́я.", ("попуга́й", "der Papagei (Grundform)", "Bei Tieren ändert sich die Form."), ("попуга́ю", "dem Papagei", "Das ist der Dativ."), blick="popugay"),
        _l("Ко́ля хо́чет …", "Kolja will ein Fischlein.", "ры́бку", "Weiblich: ры́бка → ры́бку.", ("ры́бка", "das Fischlein (Grundform)", "Nach хоте́ть steht der Akkusativ."), ("ры́бкой", "mit dem Fischlein", "Das ist der Instrumental.")),
        _l("Я ви́жу двух …", "Ich sehe zwei Meerschweinchen.", "морски́х сви́нок", "Lebewesen in der Mehrzahl: Akkusativ wie Genitiv.", ("морски́е сви́нки", "die Meerschweinchen (Grundform)", "Bei Lebewesen in der Mehrzahl gilt der Genitiv."), ("морски́м сви́нкам", "den Meerschweinchen", "Das ist der Dativ."), blick="svinka"),
        _l("Ма́ша гла́дит …", "Mascha streichelt die Katze.", "ко́шку", "Weiblich: ко́шка → ко́шку.", ("ко́шка", "die Katze (Grundform)", "Nach гла́дить steht der Akkusativ."), ("ко́шке", "der Katze", "Das ist der Dativ."), blick="koshka"),
    ]),
    dict(id="chem", titel="Füttern und haben", zeichen="🥕", art="luecke", regel=REGEL_CHEM, runde=7, aufgaben=[
        _l("Мы ко́рмим кро́лика …", "Wir füttern das Kaninchen mit Heu.", "се́ном", "Womit? Instrumental: се́но → се́ном.", ("се́но", "das Heu (Grundform)", "Das Futter steht im Instrumental."), ("се́на", "von Heu", "Das ist der Genitiv."), blick="seno"),
        _l("Ко́шку ко́рмят …", "Die Katze füttert man mit Fisch.", "ры́бой", "Womit? ры́ба → ры́бой.", ("ры́ба", "der Fisch", "Gefragt ist womit?"), ("ры́бу", "den Fisch", "Das ist der Akkusativ."), blick="konservy"),
        _l("Черепа́ху ко́рмят …", "Die Schildkröte füttert man mit Salat.", "сала́том", "сала́т → сала́том (Instrumental).", ("сала́т", "der Salat", "Das Futter steht im Instrumental."), ("сала́та", "vom Salat", "Genitiv. Gefragt ist womit?"), blick="cherepakha"),
        _l("У нас нет …", "Wir haben keinen Käfig.", "кле́тки", "Nach нет steht der Genitiv: кле́тка → кле́тки.", ("кле́тка", "der Käfig (Grundform)", "Nach нет steht der Genitiv."), ("кле́тку", "den Käfig", "Das ist der Akkusativ. Nach нет steht der Genitiv."), blick="kletka"),
        _l("У меня́ есть …", "Ich habe eine Katze.", "ко́шка", "Nach есть der Nominativ.", ("ко́шкой", "mit der Katze", "Das ist der Instrumental. Nach есть steht die Grundform."), ("ко́шку", "die Katze (Akkusativ)", "Im Russischen sagt man „bei mir ist die Katze“: Nominativ."), blick="koshka"),
        _l("У Ба́рсика нет …", "Barsik hat keinen Napf.", "ми́ски", "нет + Genitiv: ми́ска → ми́ски.", ("ми́ска", "der Napf", "Nach нет steht der Genitiv."), ("ми́ску", "den Napf", "Nach нет steht der Genitiv."), blick="miska"),
        _l("Корм … кота́.", "Futter für den Kater.", "для", "для + Genitiv = für.", ("на", "auf/an", "Futter für jemanden: для."), ("без", "ohne", "без heißt ohne, hier ist gemeint: für."), blick="korm"),
    ]),
    dict(id="magazin", titel="Sätze im Laden", zeichen="🧩", art="bauen", runde=7,
         regel="<p>Baue den Satz. Achte auf <b>кого́?</b> (Akkusativ) und <b>чем?</b> (Instrumental).</p>", aufgaben=[
        dict(ru="Мы ко́рмим кро́лика се́ном.", de="Wir füttern das Kaninchen mit Heu.", dazu=["се́на"], auch=["Мы се́ном ко́рмим кро́лика."], erkl="кро́лика – Akkusativ, denn wen? се́ном – Instrumental, denn womit?"),
        dict(ru="Ма́ша хо́чет хомяка́.", de="Mascha will einen Hamster.", dazu=["хомя́к"], namen=["Ма́ша"], auch=["Хомяка́ хо́чет Ма́ша."], erkl="хомяка́ – Akkusativ, denn wen? Belebt: wie Genitiv."),
        dict(ru="Нам ну́жен корм для кота́.", de="Wir brauchen Futter für den Kater.", dazu=["нужна́"], auch=["Корм для кота́ нам ну́жен."], erkl="корм ist männlich: ну́жен. для кота́ – Genitiv."),
        dict(ru="Попуга́й сиди́т на жёрдочке.", de="Der Papagei sitzt auf der Stange.", dazu=["жёрдочку"], auch=["На жёрдочке сиди́т попуга́й."], erkl="на жёрдочке – Präpositiv, denn wo?"),
        dict(ru="У Ке́ши есть зе́ркальце.", de="Kescha hat einen Spiegel.", dazu=["зе́ркала"], namen=["Ке́ши"], auch=["Зе́ркальце есть у Ке́ши."], erkl="у Ке́ши – Genitiv; зе́ркальце – Nominativ nach есть."),
        dict(ru="Черепа́хе нужна́ тёплая ла́мпа.", de="Die Schildkröte braucht eine Wärmelampe.", dazu=["ну́жен"], auch=["Тёплая ла́мпа нужна́ черепа́хе."], erkl="черепа́хе – Dativ; нужна́ richtet sich nach ла́мпа."),
        dict(ru="Хомя́к спит днём.", de="Der Hamster schläft am Tag.", dazu=["день"], auch=["Днём спит хомя́к.", "Днём хомя́к спит."], erkl="днём – Instrumental der Zeit: tagsüber."),
    ]),
    dict(id="zvuki", titel="Wie sprechen die Tiere?", zeichen="🗣️", art="paare", runde=3,
         regel="<p>Russische Tierlaute: <b>мя́у</b> (Katze), <b>гав-гав</b> (Hund), <b>пи-пи</b> (Maus). Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Laute", paare=[["мя́у", "miau"], ["гав-гав", "wau wau"], ["пи-пи", "piep (Maus)"], ["ква-ква", "quak"], ["ку-ка-ре-ку́", "kikeriki"]]),
        dict(titel="Wer sagt was?", paare=[["ко́шка мяу́кает", "die Katze miaut"], ["соба́ка ла́ет", "der Hund bellt"], ["мышь пищи́т", "die Maus fiept"], ["попуга́й говори́т", "der Papagei spricht"], ["кро́лик молчи́т", "das Kaninchen ist still"]]),
        dict(titel="Tiere", paare=[["хомя́к", "der Hamster"], ["кро́лик", "das Kaninchen"], ["черепа́ха", "die Schildkröte"], ["морска́я сви́нка", "das Meerschweinchen"], ["ко́шка", "die Katze"], ["соба́ка", "der Hund"]]),
    ]),
]
