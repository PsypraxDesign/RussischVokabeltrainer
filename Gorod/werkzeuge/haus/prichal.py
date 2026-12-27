"""Pier zum U-Boot (Прича́л): zu Fuß vom Kontrollposten zur offenen Luke – Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Alles erfunden.
Raum: werkzeuge/haus_blender/prichal.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py prichal"""
from math import pi

ZIMMER = dict(titel=("Прича́л", "Pier"), praep="на", hin=("Я иду́ на прича́л.", "Ich gehe zum Pier."),
              laden="Die Laternen am Pier werden angezündet …", farbe="#24406e", nebenan=["kpp", "podlodka"],
              klang=dict(titel="Polarnacht", spuren=[                                  # Aufnahmen aus soundfiles/, zugeschnitten mit klang_schleife.py / klang_schritte.py
                  dict(datei="/module/kpp/klang/wind.ogg", laut=0.34),
                  dict(datei="/module/kpp/klang/schritte.ogg", schritte=12, laut=0.5, bereich=dict(z_ab=-12.4, sonst=0)),               # Schnee auf dem Weg
                  dict(datei="klang/holz.ogg", schritte=10, laut=0.55, bereich=dict(z_bis=-12.4, sonst=0)),                                      # Bohlen: Pier und Steg
                  dict(datei="/module/kpp/klang/hubschrauber.ogg", laut=0.5, erstmals=25, pause=[100, 200]),
                  dict(datei="/module/podlodka/klang/horn.ogg", laut=0.3, erstmals=60, pause=[150, 260])]),
              hinweis="Polarnacht am Fjord. Geh den Weg hinunter, über den Pier und den Steg bis zur Luke – und tippe unterwegs alles an.")

W = [
    ("prichal", "прича́л", "der Pier", "m", "Мы идём по прича́лу.", "Wir gehen den Pier entlang.", "по прича́лу – Dativ, denn по (entlang) verlangt ihn."),
    ("tropinka", "тропи́нка", "der Pfad", "f", "Тропи́нка ведёт к мо́рю.", "Der Pfad führt zum Meer.", "к мо́рю – Dativ, denn к (zu) verlangt ihn."),
    ("sledy", "следы́", "die Stiefelspuren", "pl", "Следы́ веду́т к ло́дке.", "Die Spuren führen zum Boot.", "к ло́дке – Dativ, denn к verlangt ihn."),
    ("lodka", "подво́дная ло́дка", "das U-Boot", "f", "Подво́дная ло́дка стои́т у прича́ла.", "Das U-Boot liegt am Pier.", "у прича́ла – Genitiv, denn у (bei) verlangt ihn."),
    ("trap", "трап", "der Steg", "m", "Мы идём по тра́пу на ло́дку.", "Wir gehen über den Steg auf das Boot.", "на ло́дку – Akkusativ, denn wohin?"),
    ("lyuk", "люк", "die Luke", "m", "Люк откры́т.", "Die Luke ist offen.", "люк ist männlich: откры́т."),
    ("rubka", "ру́бка", "der Turm des U-Boots", "f", "На ру́бке но́мер пятьдеся́т оди́н.", "Auf dem Turm steht die Nummer 51.", "на ру́бке – Präpositiv, denn wo?"),
    ("yakor", "я́корь", "der Anker", "m", "Я́корь о́чень тяжёлый.", "Der Anker ist sehr schwer.", "я́корь ist männlich: тяжёлый."),
    ("kanat", "кана́т", "das Tau", "m", "Кана́т де́ржит ло́дку.", "Das Tau hält das Boot.", "ло́дку – Akkusativ, denn wen oder was?"),
    ("knekht", "кнехт", "der Poller", "m", "Кана́т привя́зан к кне́хту.", "Das Tau ist am Poller festgemacht.", "к кне́хту – Dativ, denn к verlangt ihn."),
    ("krug", "спаса́тельный круг", "der Rettungsring", "m", "Спаса́тельный круг виси́т на столбе́.", "Der Rettungsring hängt am Pfosten.", "на столбе́ – Präpositiv, denn wo?"),
    ("chaika", "ча́йка", "die Möwe", "f", "Ча́йка сиди́т на сва́е.", "Die Möwe sitzt auf dem Pfahl.", "на сва́е – Präpositiv, denn wo?"),
    ("kot", "кот", "der Kater", "m", "Кот идёт впереди́.", "Der Kater geht voraus.", "впереди́ – „vorn, voraus“."),
    ("sugrob", "сугро́б", "die Schneewehe", "m", "Мы обхо́дим сугро́б.", "Wir gehen um die Schneewehe herum.", "обходи́ть = um etwas herumgehen, mit Akkusativ."),
    ("fonar", "фона́рь", "die Laterne", "m", "Мы идём от фонаря́ до фонаря́.", "Wir gehen von Laterne zu Laterne.", "от … до … – beide mit Genitiv."),
    ("matros", "матро́с", "der Matrose", "m", "Матро́с ждёт нас у тра́па.", "Der Matrose erwartet uns am Steg.", "у тра́па – Genitiv, denn у verlangt ihn."),
]

U = [
    ("shlagbaum", "шлагба́ум", "die Schranke", "m", "Шлагба́ум откры́т.", "Die Schranke ist offen.", "шлагба́ум ist männlich: откры́т."),
    ("vertolet", "вертолёт", "der Hubschrauber", "m", "Вертолёт лети́т над фьо́рдом.", "Der Hubschrauber fliegt über den Fjord.", "над фьо́рдом – Instrumental, denn над (über) verlangt ihn."),
    ("voda", "вода́", "das Wasser", "f", "Вода́ чёрная и холо́дная.", "Das Wasser ist schwarz und kalt.", "вода́ ist weiblich: чёрная, холо́дная."),
    ("lapki", "следы́ кота́", "die Pfotenspuren", "pl", "Следы́ кота́ веду́т к ры́бе.", "Die Pfotenspuren führen zum Fisch.", "кота́ – Genitiv, denn wessen Spuren?"),
    ("les", "лес", "der Wald", "m", "Мы прошли́ че́рез лес.", "Wir sind durch den Wald gegangen.", "че́рез лес – Akkusativ, denn че́рез verlangt ihn."),
    ("yolka", "ёлка", "die Fichte", "f", "Ёлка вся в снегу́.", "Die Fichte ist ganz verschneit.", "в снегу́ – Präpositiv mit -у́."),
    ("sneg", "снег", "der Schnee", "m", "Снег скрипи́т под нога́ми.", "Der Schnee knirscht unter den Füßen.", "под нога́ми – Instrumental, denn wo?"),
    ("bereg", "бе́рег", "das Ufer", "m", "Мы вы́шли на бе́рег.", "Wir sind ans Ufer gekommen.", "на бе́рег – Akkusativ, denn wohin?"),
    ("kamen", "ка́мень", "der Stein", "m", "За ка́мнем не ду́ет.", "Hinter dem Stein zieht es nicht.", "за ка́мнем – Instrumental, denn wo?"),
    ("tablichka", "табли́чка", "das Schild", "f", "На табли́чке напи́сано «Прича́л».", "Auf dem Schild steht „Pier“.", "на табли́чке – Präpositiv, denn wo?"),
    ("ukazatel", "указа́тель", "der Wegweiser", "m", "Указа́тель пока́зывает доро́гу.", "Der Wegweiser zeigt den Weg.", "доро́гу – Akkusativ, denn was?"),
    ("skameika", "скаме́йка", "die Bank", "f", "Мы дошли́ до скаме́йки.", "Wir sind bis zur Bank gegangen.", "до скаме́йки – Genitiv, denn до (bis) verlangt ihn."),
    ("lopata", "лопа́та", "die Schneeschaufel", "f", "Лопа́той чи́стят тропи́нку.", "Mit der Schaufel räumt man den Pfad.", "лопа́той – Instrumental, denn womit?"),
    ("yashchik", "я́щик", "die Kiste", "m", "В я́щике рыба́цкие сна́сти.", "In der Kiste ist Angelzeug.", "в я́щике – Präpositiv, denn wo?"),
    ("set", "сеть", "das Netz", "f", "Сеть со́хнет на я́щиках.", "Das Netz trocknet auf den Kisten.", "сеть ist weiblich."),
    ("bochka", "бо́чка", "das Fass", "f", "Бо́чка стои́т на берегу́.", "Das Fass steht am Ufer.", "на берегу́ – Präpositiv mit -у́."),
    ("vedro", "ведро́", "der Eimer", "n", "В ведре́ ры́ба.", "Im Eimer ist Fisch.", "в ведре́ – Präpositiv, denn wo?"),
    ("ryba", "ры́ба", "der Fisch", "f", "Кот лю́бит ры́бу.", "Der Kater mag Fisch.", "ры́бу – Akkusativ, denn was?"),
    ("svaya", "сва́я", "der Pfahl", "f", "Прича́л стои́т на сва́ях.", "Der Pier steht auf Pfählen.", "на сва́ях – Präpositiv Mehrzahl."),
    ("perila", "пери́ла", "das Geländer", "pl", "Держи́тесь за пери́ла!", "Halten Sie sich am Geländer fest!", "за пери́ла – Akkusativ nach держа́ться за."),
    ("paluba", "па́луба", "das Deck", "f", "На па́лубе скользко́.", "Auf dem Deck ist es glatt.", "на па́лубе – Präpositiv, denn wo?"),
    ("nomer", "но́мер", "die Nummer", "m", "Како́й но́мер у ло́дки?", "Welche Nummer hat das Boot?", "у ло́дки – Genitiv: wörtlich „bei dem Boot“."),
    ("lampochka", "ла́мпочка", "die Lampe am Turm", "f", "На ру́бке гори́т ла́мпочка.", "Am Turm brennt eine Lampe.", "на ру́бке – Präpositiv, denn wo?"),
    ("periskop", "периско́п", "das Periskop", "m", "Периско́п смо́трит на бе́рег.", "Das Periskop schaut ans Ufer.", "на бе́рег – Akkusativ, denn wohin?"),
    ("antenna", "анте́нна", "die Antenne", "f", "Анте́нна вы́ше ру́бки.", "Die Antenne ist höher als der Turm.", "вы́ше ру́бки – Genitiv nach der Steigerung."),
    ("flag", "флаг", "die Flagge", "m", "На фла́ге напи́сано «Борщ».", "Auf der Flagge steht „Borschtsch“.", "на фла́ге – Präpositiv, denn wo?"),
    ("lestnitsa", "ле́стница", "die Leiter", "f", "По ле́стнице поднима́ются на ру́бку.", "Über die Leiter steigt man auf den Turm.", "по ле́стнице – Dativ nach по."),
    ("svet", "свет", "das Licht", "m", "Из лю́ка идёт тёплый свет.", "Aus der Luke kommt warmes Licht.", "из лю́ка – Genitiv, denn из verlangt ihn."),
    ("kryshka", "кры́шка лю́ка", "der Lukendeckel", "f", "Кры́шка лю́ка откры́та.", "Der Lukendeckel ist offen.", "лю́ка – Genitiv, denn wessen Deckel?"),
    ("led", "льди́на", "die Eisscholle", "f", "Льди́на плывёт ми́мо прича́ла.", "Eine Eisscholle treibt am Pier vorbei.", "ми́мо прича́ла – Genitiv, denn ми́мо verlangt ihn."),
    ("shlyupka", "спаса́тельная шлю́пка", "das Rettungsboot", "f", "Шлю́пка стои́т на корабле́.", "Das Rettungsboot steht auf dem Schiff.", "на корабле́ – Präpositiv, denn wo? Die Betonung wandert ans Ende."),
    ("gora", "гора́", "der Berg", "f", "За фьо́рдом го́ры.", "Hinter dem Fjord sind Berge.", "за фьо́рдом – Instrumental, denn wo?"),
    ("doma", "дома́", "die Häuser", "pl", "В дома́х гори́т свет.", "In den Häusern brennt Licht.", "в дома́х – Präpositiv Mehrzahl."),
    ("mayak", "мая́к", "der Leuchtturm", "m", "Мая́к све́тит над мо́рем.", "Der Leuchtturm leuchtet über dem Meer.", "над мо́рем – Instrumental, denn над verlangt ihn."),
    ("kreyser", "кре́йсер", "der Kreuzer", "m", "Кре́йсер стои́т за ло́дкой.", "Der Kreuzer liegt hinter dem Boot.", "за ло́дкой – Instrumental, denn за bei „wo?“."),
    ("ledokol", "ледоко́л", "der Eisbrecher", "m", "Ледоко́л лома́ет лёд.", "Der Eisbrecher bricht das Eis.", "лёд – Akkusativ; das ё fällt im Genitiv aus: льда."),
    ("korvet", "корве́т", "die Korvette", "m", "Корве́т охраня́ет бе́рег.", "Die Korvette bewacht die Küste.", "корве́т ist im Russischen männlich."),
    ("storozhevik", "сторожево́й ка́тер", "das Wachboot", "m", "Сторожево́й ка́тер ма́ленький и бы́стрый.", "Das Wachboot ist klein und schnell.", "ка́тер ist männlich: ма́ленький, бы́стрый."),
    ("avianosets", "авиано́сец", "der Flugzeugträger", "m", "Авиано́сец стои́т далеко́.", "Der Flugzeugträger liegt weit entfernt.", "Im Genitiv fällt das е aus: авиано́сца."),
    ("pushka", "пу́шка", "das Geschütz", "f", "Пу́шка накры́та сне́гом.", "Das Geschütz ist mit Schnee bedeckt.", "сне́гом – Instrumental, denn womit?"),
    ("radar", "рада́р", "das Radar", "m", "Рада́р смо́трит в не́бо.", "Das Radar schaut in den Himmel.", "в не́бо – Akkusativ, denn wohin?"),
    ("machta", "ма́чта", "der Mast", "f", "На ма́чте виси́т флаг.", "Am Mast hängt eine Flagge.", "на ма́чте – Präpositiv, denn wo?"),
    ("illyuminator", "иллюмина́тор", "das Bullauge", "m", "В иллюмина́торе гори́т свет.", "Im Bullauge brennt Licht.", "в иллюмина́торе – Präpositiv, denn wo?"),
    ("sosulka", "сосу́лька", "der Eiszapfen", "f", "На борту́ вися́т сосу́льки.", "An der Bordwand hängen Eiszapfen.", "на борту́ – Präpositiv mit -у́."),
    ("siyanie", "поля́рное сия́ние", "das Polarlicht", "n", "Над фьо́рдом поля́рное сия́ние.", "Über dem Fjord ist Polarlicht.", "над фьо́рдом – Instrumental."),
    ("nebo", "не́бо", "der Himmel", "n", "Не́бо тёмное, хотя́ сейча́с день.", "Der Himmel ist dunkel, obwohl Tag ist.", "хотя́ = obwohl."),
    ("luna", "луна́", "der Mond", "f", "Луна́ све́тит над гора́ми.", "Der Mond scheint über den Bergen.", "над гора́ми – Instrumental Mehrzahl."),
]

RAUM = dict(helligkeit=4.5, raster=1.5, boden="sneg", boeden=[["voda", -20, -45, 30, -12.6]],
    start=dict(x=6.0, z=-0.9, dreh=0, neig=-0.05),
    grenzen=[1.8, -23.5, 10.2, -0.35],
    wegpunkte=[[6.0, -12.0], [6.0, -13.5], [6.0, -15.0], [6.0, -16.5], [6.0, -17.8], [6.0, -19.4], [4.4, -19.6], [7.6, -19.4], [6.0, -20.6], [6.0, -21.6], [6.0, -22.9], [4.6, -23.0], [7.0, -23.0]],
    orte=[dict(ru="У шлагба́ума", de="An der Schranke", x=6.0, z=-0.9, dreh=0),
          dict(ru="На тропи́нке", de="Auf dem Pfad", x=6.0, z=-5.0, dreh=0),
          dict(ru="На берегу́", de="Am Ufer", x=6.0, z=-10.6, dreh=0),
          dict(ru="На прича́ле", de="Auf dem Pier", x=6.0, z=-15.0, dreh=0),
          dict(ru="У тра́па", de="Am Steg", x=6.0, z=-19.6, dreh=-0.15),
          dict(ru="У лю́ка", de="An der Luke", x=6.0, z=-22.7, dreh=0.12, neig=-0.62),
          dict(ru="Вид на ло́дку", de="Blick aufs Boot", x=4.6, z=-18.7, dreh=-0.4, neig=-0.02),
          dict(ru="Вид на корабли́", de="Blick auf die Schiffe", x=6.0, z=-18.6, dreh=0.0, neig=0.03)],
    ansicht=dict(lodka=6, rubka=4, mayak=4, gora=3, doma=dict(x=4.4, z=-19.6, dreh=-0.36, neig=0.03), kreyser=dict(x=4.0, z=-20.0, dreh=0.25, neig=0.05), ledokol=dict(x=7.6, z=-19.4, dreh=-0.85, neig=0.0), korvet=dict(x=7.2, z=-15.5, dreh=-1.57, neig=0.0),
                storozhevik=dict(x=4.9, z=-16.7, dreh=1.45, neig=-0.08), avianosets=dict(x=4.4, z=-19.6, dreh=-0.42, neig=0.02), pushka=dict(x=5.9, z=-20.3, dreh=0.69, neig=0.0), siyanie=2, nebo=2, luna=2, voda=3, prichal=2, vertolet=3),
    figuren=dict(matros=dict(name="Матро́с Ко́ля", stimme="maennlich", haar="#8a6a3c", oben="#1f2f4a", hose="#1a1f2a", x=3.7, z=-19.6, ry=0.8, wort="matros")))


def _o(x, z, ax, ay, az):
    return dict(x=x, z=z, auf=(ax, ay, az))


def _s(ru, de, **mehr):
    return dict(ru=ru, de=de, **mehr)


GESCHICHTEN = [
    dict(id="metel", ru="Доро́га в мете́ль", de="Der Weg im Schneesturm", zeichen="🌨️", thema="идти́ · дойти́ · пройти́ · перейти́ · до + Genitiv",
         szenen=[
             _s("Начина́ется мете́ль.", "Ein Schneesturm beginnt.", blick="nebo"),
             _s("Мы идём от шлагба́ума к мо́рю.", "Wir gehen von der Schranke zum Meer.", ort=_o(6, -1.5, 6, 1.0, -8)),
             _s("Сне́га мно́го, и идти́ тру́дно.", "Es liegt viel Schnee, und das Gehen ist schwer.", blick="sugrob"),
             _s("Наконе́ц мы дошли́ до фонаря́.", "Endlich sind wir bis zur Laterne gekommen.", blick="fonar"),
             _s("От фонаря́ мы идём до скаме́йки.", "Von der Laterne gehen wir bis zur Bank.", blick="skameika"),
             _s("Мы обошли́ бо́чку и вы́шли на бе́рег.", "Wir sind um das Fass herumgegangen und ans Ufer gekommen.", blick="bochka"),
             _s("Тепе́рь на́до пройти́ по прича́лу.", "Jetzt müssen wir über den Pier gehen.", ort=_o(6, -12, 6, 0.5, -20)),
             _s("Мы медле́нно перешли́ че́рез трап.", "Wir sind langsam über den Steg gegangen.", blick="trap"),
             _s("Вот и ло́дка. Мы пришли́!", "Da ist das Boot. Wir sind angekommen!", blick="lodka"),
         ],
         fragen=[
             ("Отку́да иду́т лю́ди?", "Woher gehen die Leute los?", ("От шлагба́ума.", "Von der Schranke."),
              [("От вокза́ла.", "Vom Bahnhof.", "Vom Bahnhof ist nicht die Rede."), ("От мая́ка.", "Vom Leuchtturm.", "Lies den zweiten Satz.")]),
             ("До чего́ они́ сна́чала дошли́?", "Bis wohin sind sie zuerst gekommen?", ("До фонаря́.", "Bis zur Laterne."),
              [("До я́коря.", "Bis zum Anker.", "Der Anker kommt nicht vor."), ("До мая́ка.", "Bis zum Leuchtturm.", "Der Leuchtturm steht drüben am Fjord.")]),
             ("По чему́ на́до пройти́?", "Worüber muss man gehen?", ("По прича́лу.", "Über den Pier."),
              [("По ле́су.", "Durch den Wald.", "Durch den Wald geht man hier nicht."), ("По льду.", "Über das Eis.", "Vom Eis ist nicht die Rede.")]),
             ("Куда́ они́ пришли́?", "Wo sind sie angekommen?", ("К ло́дке.", "Beim Boot."),
              [("К бу́дке.", "Beim Wachhäuschen.", "Von dort sind sie losgegangen."), ("К по́езду.", "Beim Zug.", "Lies den letzten Satz.")]),
         ], ordnen=[1, 4, 6, 7, 9]),
    dict(id="kot", ru="Кот идёт впереди́", de="Der Kater geht voraus", zeichen="🐈", thema="вы́йти · подойти́ · зайти́ · к + Dativ",
         szenen=[
             _s("Кот вы́шел из бу́дки.", "Der Kater ist aus dem Wachhäuschen gekommen.", ort=_o(6, -1.5, 6, 0.2, -5)),
             _s("Он идёт по тропи́нке.", "Er geht den Pfad entlang.", blick="tropinka"),
             _s("Мы идём за ним.", "Wir gehen ihm nach.", blick="lapki"),
             _s("Кот подошёл к бо́чке, но там пу́сто.", "Der Kater ist zum Fass gegangen, aber dort ist nichts.", blick="bochka"),
             _s("Пото́м он пошёл на прича́л.", "Dann ist er auf den Pier gegangen.", blick="prichal"),
             _s("Он прошёл ми́мо круга́.", "Er ist am Rettungsring vorbeigegangen.", blick="krug"),
             _s("Кот подошёл к ведру́.", "Der Kater ist zum Eimer gegangen.", blick="vedro"),
             _s("В ведре́ ры́ба!", "Im Eimer ist Fisch!", blick="ryba"),
             _s("Тепе́рь кот никуда́ не идёт.", "Jetzt geht der Kater nirgendwohin mehr.", blick="kot"),
         ],
         fragen=[
             ("Отку́да вы́шел кот?", "Woraus ist der Kater gekommen?", ("Из бу́дки.", "Aus dem Wachhäuschen."),
              [("Из лю́ка.", "Aus der Luke.", "Lies den ersten Satz."), ("Из ведра́.", "Aus dem Eimer.", "Beim Eimer endet die Geschichte.")]),
             ("К чему́ он подошёл сна́чала?", "Wohin ist er zuerst gegangen?", ("К бо́чке.", "Zum Fass."),
              [("К ведру́.", "Zum Eimer.", "Zum Eimer geht er später."), ("К я́корю.", "Zum Anker.", "Der Anker kommt nicht vor.")]),
             ("Ми́мо чего́ он прошёл?", "Woran ist er vorbeigegangen?", ("Ми́мо круга́.", "Am Rettungsring."),
              [("Ми́мо мая́ка.", "Am Leuchtturm.", "Der steht weit drüben."), ("Ми́мо шко́лы.", "An der Schule.", "Eine Schule gibt es hier nicht.")]),
             ("Что в ведре́?", "Was ist im Eimer?", ("Ры́ба.", "Fisch."),
              [("Борщ.", "Borschtsch.", "Borschtsch gibt es erst an Bord."), ("Снег.", "Schnee.", "Lies den vorletzten Satz.")]),
         ], ordnen=[1, 2, 4, 5, 7]),
    dict(id="parol", ru="Паро́ль у тра́па", de="Die Losung am Steg", zeichen="🔑", thema="Losung: пройти́ · перейти́ че́рез · войти́ в",
         szenen=[
             _s("У тра́па стои́т матро́с Ко́ля.", "Am Steg steht Matrose Kolja.", wer="matros"),
             _s("— Стой! Кто идёт?", "„Halt! Wer da?“", wer="matros"),
             _s("— Свои́! Мы идём на ло́дку.", "„Gut Freund! Wir gehen zum Boot.“", blick="lodka"),
             _s("— Скажи́те паро́ль!", "„Sagen Sie die Losung!“", blick="tablichka"),
             _s("— Паро́ль: «Борщ горя́чий».", "„Die Losung: Der Borschtsch ist heiß.“", wer="matros"),
             _s("— О́тзыв: «Ло́жки гото́вы».", "„Die Antwort: Die Löffel sind bereit.“", wer="matros"),
             _s("— Мо́жно пройти́ по тра́пу.", "„Sie dürfen über den Steg gehen.“", blick="trap"),
             _s("Мы перехо́дим че́рез трап.", "Wir gehen über den Steg.", ort=_o(6, -20.4, 6, 0, -24)),
             _s("И вхо́дим в люк, где тепло́.", "Und wir gehen durch die Luke hinein, wo es warm ist.", blick="lyuk"),
         ],
         fragen=[
             ("Кто стои́т у тра́па?", "Wer steht am Steg?", ("Матро́с Ко́ля.", "Matrose Kolja."),
              [("Капита́н.", "Der Kapitän.", "Der Kapitän ist an Bord."), ("Часово́й Серёжа.", "Posten Serjoscha.", "Er steht an der Schranke.")]),
             ("Како́й паро́ль?", "Wie lautet die Losung?", ("«Борщ горя́чий».", "„Der Borschtsch ist heiß.“"),
              [("«Ло́жки гото́вы».", "„Die Löffel sind bereit.“", "Das ist die Antwort darauf."), ("«Снег бе́лый».", "„Der Schnee ist weiß.“", "Lies den fünften Satz.")]),
             ("Че́рез что они́ перехо́дят?", "Worüber gehen sie?", ("Че́рез трап.", "Über den Steg."),
              [("Че́рез шлагба́ум.", "Über die Schranke.", "Die Schranke liegt weit hinten."), ("Че́рез го́ру.", "Über den Berg.", "Lies den vorletzten Satz.")]),
             ("Куда́ они́ вхо́дят?", "Wo gehen sie hinein?", ("В люк.", "In die Luke."),
              [("В бу́дку.", "Ins Wachhäuschen.", "Das steht an der Schranke."), ("В по́езд.", "In den Zug.", "Lies den letzten Satz.")]),
         ], ordnen=[1, 2, 4, 5, 8]),
]
GESCHICHTEN.append(dict(id="port", ru="Корабли́ в порту́", de="Schiffe im Hafen", zeichen="🚢", thema="Wer macht was? · Akkusativ und в + Präpositiv",
    szenen=[
        _s("В порту́ мно́го корабле́й.", "Im Hafen sind viele Schiffe.", ort=_o(6, -18.6, 6, 1.0, -31)),
        _s("За ло́дкой стои́т большо́й кре́йсер.", "Hinter dem Boot liegt ein großer Kreuzer.", blick="kreyser"),
        _s("У него́ высо́кая ма́чта и рада́р.", "Er hat einen hohen Mast und ein Radar.", blick="radar"),
        _s("Корве́т охраня́ет бе́рег.", "Die Korvette bewacht die Küste.", blick="korvet"),
        _s("Ма́ленький ка́тер следи́т за поря́дком.", "Das kleine Wachboot sorgt für Ordnung.", blick="storozhevik"),
        _s("Кра́сный ледоко́л лома́ет лёд.", "Der rote Eisbrecher bricht das Eis.", blick="ledokol"),
        _s("Без него́ корабли́ не пройду́т.", "Ohne ihn kommen die Schiffe nicht durch.", blick="led"),
        _s("Далеко́ стои́т авиано́сец.", "Weit draußen liegt ein Flugzeugträger.", blick="avianosets"),
        _s("Матро́сы пьют чай и ждут весны́.", "Die Matrosen trinken Tee und warten auf den Frühling.", wer="matros"),
    ],
    fragen=[
        ("Како́й кора́бль стои́т за ло́дкой?", "Welches Schiff liegt hinter dem Boot?", ("Кре́йсер.", "Der Kreuzer."),
         [("Ледоко́л.", "Der Eisbrecher.", "Er ist rot und liegt seitlich. Lies den zweiten Satz."), ("Корве́т.", "Die Korvette.", "Sie bewacht die Küste.")]),
        ("Что де́лает корве́т?", "Was macht die Korvette?", ("Он охраня́ет бе́рег.", "Sie bewacht die Küste."),
         [("Он лома́ет лёд.", "Sie bricht das Eis.", "Das macht der Eisbrecher."), ("Он ло́вит ры́бу.", "Sie fängt Fisch.", "Lies den vierten Satz.")]),
        ("Что лома́ет ледоко́л?", "Was bricht der Eisbrecher?", ("Лёд.", "Das Eis."),
         [("Ма́чту.", "Den Mast.", "Er macht den Weg durch das Eis frei."), ("Прича́л.", "Den Pier.", "Lies den sechsten Satz.")]),
        ("Чего́ ждут матро́сы?", "Worauf warten die Matrosen?", ("Весны́.", "Auf den Frühling."),
         [("Зимы́.", "Auf den Winter.", "Winter ist es schon."), ("По́езда.", "Auf den Zug.", "Lies den letzten Satz.")]),
    ], ordnen=[1, 2, 4, 6, 8]))

AUFTRAG = dict(stufe="Am Steg", titel="На прича́ле", text="Matrose Kolja hat ein paar Bitten. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Держи́тесь за пери́ла!", de="Halten Sie sich am Geländer fest!", ziel="perila", hinweis="Pfosten und Seil am Rand.", danach=("Молоде́ц!", "Sehr gut!"), falsch=dict(svaya="Das ist ein Pfahl unter dem Pier.")),
    dict(ru="Дойди́те до фонаря́.", de="Gehen Sie bis zur Laterne.", ziel="fonar", hinweis="до + Genitiv: фона́рь → фонаря́.", danach=("Гото́во!", "Geschafft!"), falsch=dict(lampochka="Das ist die kleine Lampe am Turm.")),
    dict(ru="Подойди́те к я́корю.", de="Gehen Sie zum Anker.", ziel="yakor", hinweis="Er lehnt am Ufer.", danach=("Тяжёлый, пра́вда?", "Schwer, nicht wahr?"), falsch=dict(kamen="Das ist ein Stein, nicht der Anker.")),
    dict(ru="Возьми́те спаса́тельный круг.", de="Nehmen Sie den Rettungsring.", ziel="krug", hinweis="Rot-weiß, am Pfosten.", danach=("На вся́кий слу́чай.", "Für alle Fälle."), falsch=dict(kanat="Das ist ein Tau.")),
    dict(ru="Накорми́те кота́!", de="Füttern Sie den Kater!", ziel="ryba", hinweis="Was frisst der Kater? Schau in den Eimer.", danach=("Мур-мур!", "Schnurr!"), falsch=dict(kot="Das ist der Kater selbst. Gib ihm den Fisch.")),
    dict(ru="Покажи́те, где ча́йка.", de="Zeigen Sie, wo die Möwe ist.", ziel="chaika", hinweis="Weiß, auf einem Pfahl.", danach=("Вот она́!", "Da ist sie!"), falsch=dict(kot="Das ist der Kater.")),
    dict(ru="Прове́рьте кана́т.", de="Prüfen Sie das Tau.", ziel="kanat", hinweis="Vom Poller zum Boot.", danach=("Де́ржит кре́пко.", "Hält fest."), falsch=dict(set="Das ist das Fischernetz.")),
    dict(ru="Посмотри́те на но́мер ло́дки.", de="Schauen Sie sich die Nummer des Bootes an.", ziel="nomer", hinweis="Weiß am Turm.", danach=("Пятьдеся́т оди́н.", "Einundfünfzig."), falsch=dict(tablichka="Das ist ein Schild an Land.")),
    dict(ru="Перейди́те че́рез трап!", de="Gehen Sie über den Steg!", ziel="trap", hinweis="че́рез + Akkusativ.", danach=("Осторо́жно!", "Vorsicht!"), falsch=dict(prichal="Das ist der Pier. Der Steg führt zum Boot.")),
    dict(ru="Откро́йте люк поши́ре.", de="Öffnen Sie die Luke weiter.", ziel="kryshka", hinweis="Der runde Deckel.", danach=("Там тепло́!", "Drinnen ist es warm!"), falsch=dict(lyuk="Das ist die Öffnung. Zieh am Deckel.")),
    dict(ru="Расчи́стите тропи́нку!", de="Räumen Sie den Pfad frei!", ziel="lopata", hinweis="Womit? Mit der Schaufel.", danach=("Тепе́рь ви́дно.", "Jetzt sieht man ihn."), falsch=dict(tropinka="Das ist der Pfad. Womit räumst du ihn?")),
    dict(ru="Покажи́те ледоко́л!", de="Zeigen Sie den Eisbrecher!", ziel="ledokol", hinweis="Rot mit weißem Aufbau.", danach=("Он лома́ет лёд.", "Er bricht das Eis."), falsch=dict(kreyser="Das ist der große graue Kreuzer.")),
    dict(ru="Найди́те рада́р.", de="Finden Sie das Radar.", ziel="radar", hinweis="Eine weiße Schüssel über dem Deck.", danach=("Он всё ви́дит.", "Es sieht alles."), falsch=dict(antenna="Das ist die Antenne des U-Boots.")),
    dict(ru="Покажи́те сторожево́й ка́тер!", de="Zeigen Sie das Wachboot!", ziel="storozhevik", hinweis="Klein und türkis, links vom Pier.", danach=("Ма́ленький, но бы́стрый!", "Klein, aber schnell!"), falsch=dict(korvet="Das ist die Korvette rechts vom Pier.")),
    dict(ru="Где мая́к? Покажи́те!", de="Wo ist der Leuchtturm? Zeigen Sie!", ziel="mayak", hinweis="Weiß und rot, rechts drüben.", danach=("Све́тит!", "Er leuchtet!"), falsch=dict(rubka="Das ist der Turm des U-Boots.")),
])

REGEL_WOHIN = ("<p><b>Wohin zu Fuß?</b></p><table><tr><th>Wort</th><th>Fall</th><th>Beispiel</th></tr>"
               "<tr><td><b>к</b> – auf … zu</td><td>Dativ</td><td>к ло́дке</td></tr><tr><td><b>до</b> – bis</td><td>Genitiv</td><td>до фонаря́</td></tr>"
               "<tr><td><b>че́рез</b> – über, durch</td><td>Akkusativ</td><td>че́рез трап</td></tr><tr><td><b>по</b> – entlang</td><td>Dativ</td><td>по прича́лу</td></tr>"
               "<tr><td><b>ми́мо</b> – vorbei an</td><td>Genitiv</td><td>ми́мо круга́</td></tr></table>")
REGEL_PRAEFIX = ("<p><b>Gehen mit Vorsilben:</b> <b>пойти́</b> losgehen · <b>прийти́</b> ankommen · <b>дойти́ до</b> bis hin gehen · <b>подойти́ к</b> herangehen · "
                 "<b>перейти́ че́рез</b> hinübergehen · <b>вы́йти из</b> hinausgehen · <b>войти́ в</b> hineingehen · <b>пройти́ ми́мо</b> vorbeigehen · <b>обойти́</b> herumgehen.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="vorsilbe", titel="Welches „gehen“?", zeichen="👣", art="luecke", regel=REGEL_PRAEFIX, runde=8, aufgaben=[
        _l("Мы … до фонаря́.", "Wir sind bis zur Laterne gegangen.", "дошли́", "Bei до heißt es дойти́: bis hin.", ("вы́шли", "sind hinausgegangen", "вы́йти passt zu из."), ("вошли́", "sind hineingegangen", "войти́ passt zu в.")),
        _l("Кот … к ведру́.", "Der Kater ist zum Eimer gegangen.", "подошёл", "к … → подойти́: herangehen.", ("перешёл", "ist hinübergegangen", "перейти́ passt zu че́рез."), ("вы́шел", "ist hinausgegangen", "вы́йти passt zu из.")),
        _l("Мы … че́рез трап.", "Wir sind über den Steg gegangen.", "перешли́", "че́рез … → перейти́: hinüber.", ("дошли́", "sind bis hin gegangen", "дойти́ verlangt до."), ("пришли́", "sind angekommen", "прийти́ steht ohne че́рез.")),
        _l("Матро́с … из лю́ка.", "Der Matrose ist aus der Luke gekommen.", "вы́шел", "из … → вы́йти: hinaus.", ("вошёл", "ist hineingegangen", "войти́ passt zu в, nicht zu из."), ("подошёл", "ist herangegangen", "подойти́ passt zu к.")),
        _l("Мы … в люк.", "Wir sind in die Luke hineingegangen.", "вошли́", "в + Akkusativ → войти́: hinein.", ("вы́шли", "sind hinausgegangen", "Das wäre из лю́ка."), ("обошли́", "sind herumgegangen", "обойти́ steht ohne в.")),
        _l("Кот … ми́мо круга́.", "Der Kater ist am Rettungsring vorbeigegangen.", "прошёл", "ми́мо … → пройти́: vorbei.", ("подошёл", "ist herangegangen", "подойти́ braucht к."), ("дошёл", "ist bis hin gegangen", "дойти́ braucht до.")),
        _l("Мы … сугро́б.", "Wir sind um die Schneewehe herumgegangen.", "обошли́", "обойти́ + Akkusativ: herumgehen.", ("вошли́", "sind hineingegangen", "Dann hieße es в сугро́б."), ("дошли́", "sind bis hin gegangen", "Dann hieße es до сугро́ба.")),
        _l("Наконе́ц мы …!", "Endlich sind wir da!", "пришли́", "прийти́: ankommen.", ("пошли́", "sind losgegangen", "пойти́ ist der Anfang, nicht das Ziel."), ("ушли́", "sind weggegangen", "уйти́ = weggehen.")),
    ]),
    dict(id="wohin", titel="Wohin mit к, до und че́рез?", zeichen="🧭", art="luecke", regel=REGEL_WOHIN, runde=8, aufgaben=[
        _l("Мы идём к …", "Wir gehen zum Boot.", "ло́дке", "к + Dativ: ло́дка → ло́дке.", ("ло́дку", "das Boot (Akkusativ)", "к verlangt den Dativ."), ("ло́дки", "des Bootes", "Genitiv steht nach до, nicht nach к.")),
        _l("Мы дошли́ до …", "Wir sind bis zum Steg gegangen.", "тра́па", "до + Genitiv: трап → тра́па.", ("тра́пу", "dem Steg", "до verlangt den Genitiv."), ("трап", "der Steg", "Nach до steht nicht die Grundform.")),
        _l("Мы идём че́рез …", "Wir gehen über die Brücke.", "мост", "че́рез + Akkusativ; unbelebt: unverändert.", ("моста́", "der Brücke", "че́рез verlangt den Akkusativ."), ("мосту́", "auf der Brücke", "Das steht nach на.")),
        _l("Кот идёт по …", "Der Kater geht den Pfad entlang.", "тропи́нке", "по + Dativ.", ("тропи́нку", "den Pfad", "по (entlang) verlangt den Dativ."), ("тропи́нки", "des Pfades", "Genitiv passt nicht nach по.")),
        _l("Подойди́те к …", "Gehen Sie zum Anker.", "я́корю", "я́корь ist männlich: Dativ я́корю.", ("я́коря", "des Ankers", "Das wäre nach до."), ("я́корем", "mit dem Anker", "Das ist der Instrumental.")),
        _l("Мы прошли́ ми́мо …", "Wir sind am Eimer vorbeigegangen.", "ведра́", "ми́мо + Genitiv: ведро́ → ведра́.", ("ведру́", "dem Eimer", "ми́мо verlangt den Genitiv."), ("ведро́м", "mit dem Eimer", "Das ist der Instrumental.")),
        _l("Мы перешли́ че́рез …", "Wir sind über den Weg gegangen.", "доро́гу", "че́рез + Akkusativ: доро́га → доро́гу.", ("доро́ге", "auf dem Weg", "че́рез verlangt den Akkusativ."), ("доро́ги", "des Weges", "Genitiv passt nicht.")),
        _l("От шлагба́ума до …", "Von der Schranke bis zum Meer.", "мо́ря", "до + Genitiv: мо́ре → мо́ря.", ("мо́рю", "dem Meer", "Dativ steht nach к."), ("мо́ре", "das Meer", "Nach до steht der Genitiv.")),
    ]),
    dict(id="bauen", titel="Sag den Weg", zeichen="🧩", art="bauen", runde=6, regel=REGEL_WOHIN, aufgaben=[
        dict(ru="Мы идём к ло́дке.", de="Wir gehen zum Boot.", dazu=["ло́дку"], auch=["К ло́дке идём мы."], erkl="к ло́дке – Dativ, denn к verlangt ihn."),
        dict(ru="Иди́те до фонаря́.", de="Gehen Sie bis zur Laterne.", dazu=["фона́рь"], auch=[], erkl="до фонаря́ – Genitiv, denn до verlangt ihn."),
        dict(ru="Кот перешёл че́рез трап.", de="Der Kater ist über den Steg gegangen.", dazu=["тра́пу"], auch=["Че́рез трап перешёл кот."], erkl="че́рез трап – Akkusativ, denn че́рез verlangt ihn."),
        dict(ru="Мы идём по прича́лу.", de="Wir gehen den Pier entlang.", dazu=["прича́ле"], auch=["По прича́лу мы идём."], erkl="по прича́лу – Dativ, denn по (entlang) verlangt ihn."),
        dict(ru="Матро́с ждёт нас у тра́па.", de="Der Matrose erwartet uns am Steg.", dazu=["трап"], auch=["У тра́па нас ждёт матро́с."], erkl="у тра́па – Genitiv, denn у (bei) verlangt ihn."),
        dict(ru="Мы вошли́ в люк.", de="Wir sind durch die Luke hineingegangen.", dazu=["лю́ке"], auch=["В люк вошли́ мы."], erkl="в люк – Akkusativ, denn wohin?"),
    ]),
]
