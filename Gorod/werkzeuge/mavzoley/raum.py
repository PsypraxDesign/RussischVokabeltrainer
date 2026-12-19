# Wörter des Mausoleums (Vestibül, Trauerhalle, Kinosaal).
# (id, Russisch, Deutsch, Genus, Beispielsatz, Hinweis, Satz auf Deutsch)
# W = die Wörter der Stufen (jedes bekommt `hs-<id>` im Raum), U = das Drumherum (beim Entdecken antippbar).
# Die Flächen im Raum stehen in module/mavzoley/raum3d*.js; ids müssen dort übereinstimmen.
W = [
 ("sarkofag", "саркофа́г", "der Sarkophag", "m", "Саркофа́г стои́т в це́нтре за́ла.", "в це́нтре – in der Mitte (wo? → Präpositiv: це́нтр → в це́нтре)", "Der Sarkophag steht in der Mitte der Halle."),
 ("chasovoy", "часово́й", "der Wachsoldat, die Wache", "m", "Часово́й стои́т о́чень споко́йно.", "Endet auf -о́й wie ein Adjektiv, ist aber ein Nomen: часово́й, часово́го …", "Der Wachsoldat steht ganz ruhig."),
 ("granit", "грани́т", "der Granit", "m", "Сте́ны в вестибю́ле – из се́рого грани́та.", "из + Genitiv: из грани́та – aus Granit", "Die Wände im Vestibül sind aus grauem Granit."),
 ("gerb", "герб", "das Wappen", "m", "Над вхо́дом виси́т большо́й герб.", "над + Instrumental: над вхо́дом – über dem Eingang", "Über dem Eingang hängt ein großes Wappen."),
 ("zal", "зал", "der Saal, die Halle", "m", "Э́то тра́урный зал.", "в за́ле – im Saal (wo? → Präpositiv; die Betonung bleibt auf за́-); Mehrzahl: за́лы", "Das ist die Trauerhalle."),
 ("ekran", "экра́н", "die Leinwand, der Bildschirm", "m", "Экра́н в киноза́ле о́чень большо́й.", "в киноза́ле – im Kinosaal (wo? → Präpositiv auf -е)", "Die Leinwand im Kinosaal ist sehr groß."),
 ("kinoproektor", "кинопрое́ктор", "der Filmprojektor", "m", "Кинопрое́ктор стои́т в кинобу́дке.", "Zusammengesetzt aus кино́ (Kino) und прое́ктор (Projektor)", "Der Filmprojektor steht in der Vorführkabine."),
 ("zanaves", "за́навес", "der Vorhang (im Theater, im Kino)", "m", "Кра́сный за́навес сейча́с закры́т.", "Für Vorhänge am Fenster sagt man што́ры; за́навес ist der Bühnenvorhang", "Der rote Vorhang ist jetzt zu."),
 ("kreslo", "кре́сло", "der Sessel, der Kinosessel", "n", "Моё кре́сло – в пе́рвом ряду́.", "в ряду́ – in der Reihe (wo? → Präpositiv mit Sonderendung -у́ statt -е)", "Mein Sessel ist in der ersten Reihe."),
 ("plakat", "плака́т", "das Plakat", "m", "На стене́ виси́т плака́т к фи́льму.", "на стене́ – an der Wand (wo? → Präpositiv); к фи́льму – zu einem Film (к + Dativ)", "An der Wand hängt ein Filmplakat."),
 ("vkhod", "вход", "der Eingang", "m", "Вход в киноза́л – напра́во.", "вход в + Akkusativ: der Eingang in …", "Der Eingang zum Kinosaal ist rechts."),
 ("vykhod", "вы́ход", "der Ausgang", "m", "Вы́ход на Кра́сную пло́щадь – нале́во.", "на Кра́сную пло́щадь – auf den Roten Platz (wohin? на + Akkusativ)", "Der Ausgang zum Roten Platz ist links."),
 ("zvezda", "звезда́", "der Stern", "f", "На потолке́ – больша́я кра́сная звезда́.", "на потолке́ – an der Decke (das о fällt aus: потоло́к → потолке́)", "An der Decke ist ein großer roter Stern."),
 ("znamya", "зна́мя", "die Fahne, das Banner", "n", "Кра́сное зна́мя виси́т на стене́.", "Sächlich, obwohl es nicht auf -о/-е endet: э́то зна́мя; Mehrzahl: знамёна", "Die rote Fahne hängt an der Wand."),
 ("dver", "дверь", "die Tür", "f", "Бро́нзовая дверь о́чень тяжёлая.", "weiblich, obwohl auf -ь: э́та дверь", "Die Bronzetür ist sehr schwer."),
]
U = [
 # Böden
 ("pol", "пол", "der Boden, der Fußboden", "m", "Пол в за́ле чёрный и блестя́щий.", "на полу́ – auf dem Boden (Sonderendung -у́)", "Der Boden in der Halle ist schwarz und glänzend."),
 ("kovyor", "ковёр", "der Teppich", "m", "В киноза́ле на полу́ – кра́сный ковёр.", "Das ё ist immer betont; Mehrzahl: ковры́", "Im Kinosaal liegt ein roter Teppich auf dem Boden."),
 ("scena", "сце́на", "die Bühne", "f", "Пе́ред экра́ном – ма́ленькая сце́на.", "на сце́не – auf der Bühne", "Vor der Leinwand ist eine kleine Bühne."),
 # Wände, Decke, Licht
 ("stena", "стена́", "die Wand", "f", "Стена́ высо́кая и холо́дная.", "на стене́ – an der Wand; Mehrzahl: сте́ны", "Die Wand ist hoch und kalt."),
 ("potolok", "потоло́к", "die Decke", "m", "Потоло́к похо́ж на ступе́нчатую пирами́ду.", "на потолке́ – an der Decke (das о fällt aus)", "Die Decke sieht aus wie eine Stufenpyramide."),
 ("lyustra", "лю́стра", "der Kronleuchter, die Hängeleuchte", "f", "Под потолко́м виси́т больша́я лю́стра.", "под + Instrumental: под потолко́м – unter der Decke", "Unter der Decke hängt ein großer Kronleuchter."),
 ("svetilnik", "свети́льник", "die Leuchte, die Lampe", "m", "Тёплые свети́льники освеща́ют зал.", "Mehrzahl: свети́льники", "Warme Leuchten erhellen die Halle."),
 ("bra", "бра", "die Wandleuchte", "n", "Бра на стене́ све́тят мя́гким све́том.", "Unveränderlich: ein бра, два бра, мно́го бра", "Die Wandleuchten an der Wand geben weiches Licht."),
 ("pilyastra", "пиля́стра", "der Wandpfeiler", "f", "Ме́жду плака́тами – золоты́е пиля́стры.", "ме́жду + Instrumental: ме́жду плака́тами – zwischen den Plakaten", "Zwischen den Plakaten stehen goldene Wandpfeiler."),
 ("luchi", "лучи́", "die Strahlen", "pl", "Над за́навесом – золоты́е лучи́.", "Mehrzahl von луч (der Strahl); над + Instrumental", "Über dem Vorhang sind goldene Strahlen."),
 # Sarkophag und Absperrung
 ("postament", "постаме́нт", "der Sockel", "m", "Саркофа́г стои́т на чёрном постаме́нте.", "на + Präpositiv: wo? – на постаме́нте", "Der Sarkophag steht auf einem schwarzen Sockel."),
 ("steklo", "стекло́", "das Glas", "n", "Саркофа́г закры́т стекло́м.", "стекло́м – womit? → Instrumental (Endung -ом); Mehrzahl: стёкла – das ё ist betont", "Der Sarkophag ist mit Glas abgedeckt."),
 ("venok", "вено́к", "der Kranz", "m", "У саркофа́га лежи́т вено́к.", "Das о fällt aus: вено́к → венка́", "Neben dem Sarkophag liegt ein Kranz."),
 ("tsvety", "цветы́", "die Blumen", "pl", "Кра́сные цветы́ стоя́т у постаме́нта.", "Einzahl: цвето́к (die Blume); у + Genitiv: у постаме́нта – am Sockel", "Rote Blumen stehen am Sockel."),
 ("verevka", "верёвка", "das Seil, die Schnur", "f", "Верёвка кра́сная и мя́гкая.", "Das ё ist betont", "Das Seil ist rot und weich."),
 ("stoyka", "сто́йка", "der Absperrpfosten", "f", "Ме́жду сто́йками натя́нута верёвка.", "Mehrzahl: сто́йки; ме́жду + Instrumental", "Zwischen den Pfosten ist ein Seil gespannt."),
 ("nadpis", "на́дпись", "die Inschrift", "f", "На постаме́нте – на́дпись.", "weiblich auf -ь: э́та на́дпись", "Auf dem Sockel steht eine Inschrift."),
 ("vintovka", "винто́вка", "das Gewehr", "f", "У часово́го в рука́х винто́вка.", "в рука́х – in den Händen (Präpositiv Plural)", "Der Wachsoldat hat ein Gewehr in den Händen."),
 # Portale, Türen
 ("arka", "а́рка", "der Bogen, der Durchgang", "f", "Че́рез а́рку мо́жно пройти́ в зал.", "че́рез + Akkusativ: durch", "Durch den Bogen kann man in die Halle gehen."),
 ("portyera", "портье́ра", "die Portiere (Türvorhang)", "f", "Кра́сная портье́ра виси́т в две́ри.", "в две́ри – in der Tür (Präpositiv von дверь)", "Ein roter Türvorhang hängt in der Tür."),
 ("ruchka", "ру́чка", "der Türgriff", "f", "Бро́нзовая ру́чка блести́т.", "ру́чка heißt auch „Stift“ und „kleine Hand“", "Der Bronzegriff glänzt."),
 ("porog", "поро́г", "die Schwelle", "m", "На поро́ге лежи́т бе́лый мра́мор.", "на поро́ге – auf der Schwelle", "Auf der Schwelle liegt weißer Marmor."),
 ("mramor", "мра́мор", "der Marmor", "m", "Порта́л сде́лан из бе́лого мра́мора.", "из + Genitiv: из мра́мора – aus Marmor", "Das Portal ist aus weißem Marmor gemacht."),
 ("ploshchad", "пло́щадь", "der Platz", "f", "За две́рью – Кра́сная пло́щадь.", "за две́рью – hinter der Tür (Instrumental); weiblich auf -ь", "Hinter der Tür liegt der Rote Platz."),
 # Kino
 ("kinobudka", "кинобу́дка", "die Vorführkabine", "f", "Кинобу́дка нахо́дится над вхо́дом.", "над + Instrumental: над вхо́дом – über dem Eingang", "Die Vorführkabine ist über dem Eingang."),
 ("okno", "окно́", "das Fenster", "n", "В кинобу́дке есть небольшо́е окно́.", "Mehrzahl: о́кна – die Betonung wandert nach vorn", "In der Vorführkabine gibt es ein kleines Fenster."),
 ("tablichka", "табли́чка", "das Schild, die Messingtafel", "f", "Под плака́том – ме́дная табли́чка.", "под + Instrumental: под плака́том – unter dem Plakat", "Unter dem Plakat ist ein Messingschild."),
]
