"""Bolschoi-Theater, Foyer: Kasse, Garderobe, Treppe, Buffet, Programmhefte. Lektionen: Karten kaufen, Garderobe, Paris 1913, 1936.
Raum: werkzeuge/haus_blender/bolshoi.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py bolshoi
Fakten: werkzeuge/bolschoi/quellen.md · Personen und Preise erfunden"""
from math import pi

ZIMMER = dict(titel=("Большо́й теа́тр", "Bolschoi-Theater"), praep="в", hin=("Я иду́ в Большо́й теа́тр.", "Ich gehe ins Bolschoi-Theater."),
              laden="Die Garderobe wird geöffnet …", farbe="#8a1c26", nebenan=["bolshoi_zal"],
              hinweis="Schau dich im Foyer um. Tippe alles an: Jedes Ding hat einen Namen. Durch die Türen an der Treppe geht es in den Saal.")

W = [
    ("kassa", "ка́сса", "die Theaterkasse", "f", "Биле́ты продаю́т в ка́ссе.", "Die Karten werden an der Kasse verkauft.", "в ка́ссе – Präpositiv, denn wo? Endung -а → -е."),
    ("kassir", "касси́р", "die Kassiererin", "f", "Касси́р даёт мне сда́чу.", "Die Kassiererin gibt mir das Wechselgeld.", "касси́р hat keine eigene weibliche Form im Standard; мне – Dativ, denn wem?"),
    ("bilet", "биле́т", "die Eintrittskarte", "m", "Два биле́та на ве́чер, пожа́луйста.", "Zwei Karten für den Abend, bitte.", "Nach два steht биле́та (Genitiv Einzahl). на ве́чер – Akkusativ: für den Abend."),
    ("garderob", "гардеро́б", "die Garderobe", "m", "Сда́йте пальто́ в гардеро́б.", "Geben Sie den Mantel an der Garderobe ab.", "в гардеро́б – Akkusativ, denn wohin?"),
    ("garderobshchitsa", "гардеро́бщица", "die Garderobenfrau", "f", "Гардеро́бщица берёт пальто́.", "Die Garderobenfrau nimmt den Mantel.", "Die weibliche Endung zeigt: Es ist eine Frau."),
    ("nomerok", "номеро́к", "die Garderobenmarke", "m", "Не потеря́йте номеро́к!", "Verlieren Sie die Marke nicht!", "Das о fällt weg: номеро́к → номерка́."),
    ("palto", "пальто́", "der Mantel", "n", "Моё пальто́ виси́т на ве́шалке.", "Mein Mantel hängt am Bügel.", "пальто́ ist sächlich und bleibt in allen Fällen gleich."),
    ("veshalka", "ве́шалка", "die Kleiderstange", "f", "На ве́шалке мно́го пальто́.", "An der Stange hängen viele Mäntel.", "мно́го + Genitiv; пальто́ bleibt unverändert."),
    ("binokl", "бино́кль", "das Opernglas", "m", "Мо́жно взять бино́кль напрока́т.", "Man kann ein Opernglas ausleihen.", "напрока́т = leihweise. бино́кль ist männlich."),
    ("lestnitsa", "ле́стница", "die Treppe", "f", "Подними́тесь по ле́стнице.", "Gehen Sie die Treppe hinauf.", "по + Dativ: по ле́стнице – die Treppe entlang."),
    ("bufet", "буфе́т", "das Buffet", "m", "В антра́кте мы идём в буфе́т.", "In der Pause gehen wir ans Buffet.", "в буфе́т – Akkusativ, denn wohin? в антра́кте – Präpositiv: wann."),
    ("bufetchik", "буфе́тчик", "der Buffetier", "m", "Буфе́тчик налива́ет чай.", "Der Buffetier schenkt Tee ein.", "чай – Akkusativ, denn was? Unbelebt: wie Nominativ."),
    ("shampanskoe", "шампа́нское", "der Sekt", "n", "Бока́л шампа́нского, пожа́луйста.", "Ein Glas Sekt, bitte.", "шампа́нское wird wie ein Adjektiv gebeugt: Genitiv шампа́нского."),
    ("pirozhnoe", "пиро́жное", "das Törtchen", "n", "Я хочу́ пиро́жное с ви́шней.", "Ich möchte ein Törtchen mit Kirsche.", "пиро́жное wird wie ein Adjektiv gebeugt. с ви́шней – Instrumental."),
    ("programmka", "програ́ммка", "das Programmheft", "f", "Купи́те програ́ммку у вхо́да.", "Kaufen Sie das Programmheft am Eingang.", "програ́ммку – Akkusativ; у вхо́да – Genitiv."),
    ("zerkalo", "зе́ркало", "der Spiegel", "n", "Она́ смо́трит на себя́ в зе́ркало.", "Sie betrachtet sich im Spiegel.", "в зе́ркало – Akkusativ, denn der Blick geht „hinein“."),
    ("afisha", "афи́ша", "das Theaterplakat", "f", "На афи́ше напи́сано: «Щелку́нчик».", "Auf dem Plakat steht: „Der Nussknacker“.", "на афи́ше – Präpositiv, denn wo?"),
    ("preyskurant", "прейскура́нт", "die Preistafel", "m", "В прейскура́нте мно́го цен.", "Auf der Preistafel stehen viele Preise.", "цен – Genitiv Mehrzahl von цена́, nach мно́го."),
]

U = [
    ("pol", "пол", "der Boden", "m", "Пол в фойе́ ка́менный.", "Der Boden im Foyer ist aus Stein.", "фойе́ ist unveränderlich."),
    ("stena", "стена́", "die Wand", "f", "На стене́ вися́т афи́ши.", "An der Wand hängen Plakate.", "на стене́ – Präpositiv, denn wo?"),
    ("potolok", "потоло́к", "die Decke", "m", "Потоло́к здесь о́чень высо́кий.", "Die Decke ist hier sehr hoch.", "высо́кий passt zu männlich потоло́к."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус сде́лан из ка́мня.", "Die Fußleiste ist aus Stein.", "из + Genitiv: ка́мень → ка́мня."),
    ("okno", "окно́", "das Fenster", "n", "За окно́м уже́ темне́ет.", "Draußen wird es schon dunkel.", "за окно́м – Instrumental bei „wo?“."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Су́мка стои́т на подоко́ннике.", "Die Tasche steht auf der Fensterbank.", "на подоко́ннике – Präpositiv."),
    ("dver", "дверь", "die Tür", "f", "Дверь в парте́р нале́во.", "Die Tür zum Parterre ist links.", "в парте́р – Akkusativ: hinein."),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Што́ры тяжёлые и кра́сные.", "Die Vorhänge sind schwer und rot.", "Mehrzahl: тяжёлые, кра́сные."),
    ("lyustra", "лю́стра", "der Kronleuchter", "f", "Лю́стра освеща́ет фойе́.", "Der Kronleuchter erhellt das Foyer.", "фойе́ – Akkusativ, unveränderlich."),
    ("svetilnik", "свети́льник", "die Lampe", "m", "Свети́льники горя́т у двере́й.", "An den Türen brennen Lampen.", "у двере́й – Genitiv Mehrzahl."),
    ("kovyor", "ковро́вая доро́жка", "der Läufer", "f", "Кра́сная доро́жка ведёт к ле́стнице.", "Der rote Läufer führt zur Treppe.", "к ле́стнице – Dativ nach к."),
    ("kolonna", "коло́нна", "die Säule", "f", "Ле́на ждёт у коло́нны.", "Lena wartet an der Säule.", "у коло́нны – Genitiv."),
    ("perila", "пери́ла", "das Geländer", "pl", "Держи́тесь за пери́ла!", "Halten Sie sich am Geländer fest!", "пери́ла gibt es nur in der Mehrzahl; за + Akkusativ."),
    ("statuya", "ста́туя му́зы", "die Statue der Muse", "f", "Ста́туя му́зы стои́т наверху́ ле́стницы.", "Die Musenstatue steht oben an der Treppe.", "му́зы – Genitiv: wessen Statue?"),
    ("banketka", "банке́тка", "die Polsterbank", "f", "Мо́жно посиде́ть на банке́тке.", "Man kann auf der Bank sitzen.", "на банке́тке – Präpositiv."),
    ("vaza", "ва́за", "die Vase", "f", "Ва́за стои́т у вхо́да.", "Die Vase steht am Eingang.", "у вхо́да – Genitiv."),
    ("tsvety", "цветы́", "die Blumen", "pl", "Цветы́ для арти́стов.", "Die Blumen sind für die Künstler.", "для + Genitiv: арти́стов."),
    ("samovar", "самова́р", "der Samowar", "m", "Чай кипи́т в самова́ре.", "Das Teewasser kocht im Samowar.", "в самова́ре – Präpositiv."),
    ("buterbrod", "бутербро́д", "das belegte Brot", "m", "Бутербро́д с икро́й о́чень дорого́й.", "Ein Kaviarbrot ist sehr teuer.", "с икро́й – Instrumental."),
    ("bokal", "бока́л", "das Sektglas", "m", "Бока́лы стоя́т на сто́йке.", "Die Gläser stehen auf der Theke.", "на сто́йке – Präpositiv."),
    ("sok", "сок", "der Saft", "m", "Мне я́блочный сок.", "Für mich einen Apfelsaft.", "мне – Dativ: „mir“ (bringen Sie)."),
    ("stolik", "сто́лик", "das Stehtischchen", "m", "Мы стои́м у высо́кого сто́лика.", "Wir stehen an dem hohen Tischchen.", "у + Genitiv: высо́кого сто́лика."),
    ("chashka", "ча́шка", "die Tasse", "f", "Ча́шки стоя́т на по́лке.", "Die Tassen stehen auf dem Regalbrett.", "на по́лке – Präpositiv."),
    ("shapka", "ша́пка", "die Mütze", "f", "Ша́пка лежи́т на по́лке.", "Die Mütze liegt auf dem Brett.", "на по́лке – Präpositiv."),
    ("sharf", "шарф", "der Schal", "m", "Не забу́дьте шарф!", "Vergessen Sie den Schal nicht!", "шарф – Akkusativ wie Nominativ."),
    ("sumka", "су́мка", "die Tasche", "f", "Возьми́те су́мку с собо́й.", "Nehmen Sie die Tasche mit.", "су́мку – Akkusativ; с собо́й = mit sich."),
    ("kryuchok", "крючо́к", "der Haken", "m", "Пове́сьте пальто́ на крючо́к.", "Hängen Sie den Mantel an den Haken.", "на крючо́к – Akkusativ, denn wohin?"),
    ("zontik", "зо́нтик", "der Regenschirm", "m", "Мо́крый зо́нтик стои́т в углу́.", "Der nasse Schirm steht in der Ecke.", "в углу́ – Lokativ auf -у́."),
    ("karniz", "карни́з", "die Vorhangstange", "m", "Што́ры вися́т на карни́зе.", "Die Vorhänge hängen an der Stange.", "на карни́зе – Präpositiv, denn wo?"),
    ("urna", "у́рна", "der Abfalleimer", "f", "Бро́сьте ста́рый биле́т в у́рну.", "Werfen Sie die alte Karte in den Eimer.", "в у́рну – Akkusativ, denn wohin?"),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают без че́тверти семь.", "Die Uhr zeigt Viertel vor sieben.", "без че́тверти семь: ohne ein Viertel sieben."),
    ("vyveska", "на́дпись", "die Aufschrift", "f", "На́дпись наверху́: «Большо́й теа́тр».", "Die Aufschrift oben: „Bolschoi-Theater“.", "на́дпись ist weiblich (-ь)."),
    ("tablichka", "табли́чка", "das Schild", "f", "Чита́йте табли́чку «Парте́р».", "Lesen Sie das Schild „Parterre“.", "табли́чку – Akkusativ."),
    ("ognetushitel", "огнетуши́тель", "der Feuerlöscher", "m", "Огнетуши́тель стои́т у стены́.", "Der Feuerlöscher steht an der Wand.", "у стены́ – Genitiv."),
]

RAUM = dict(
    ansicht=dict(kassa=dict(x=5.5, z=-6.4, auf=dict(x=1.0, y=1.5, z=-6.4)), zerkalo=dict(x=9.5, z=-1.4, auf=dict(x=13.0, y=1.5, z=-1.4))),
    helligkeit=1.5, start=dict(x=6.5, z=-1.3, dreh=0, neig=-0.03), boden="pol",
    hindernisse=[[0.0, -7.7, 1.45, -5.1], [0.0, -3.85, 1.6, -1.2], [11.0, -7.0, 13.0, -2.6], [4.2, -10.0, 8.8, -7.85]],
    orte=[dict(ru="Всё фойе́", de="ganzes Foyer"), dict(ru="Ле́стница", de="Treppe", x=6.5, z=-4.6, dreh=0, neig=0.02),
          dict(ru="Ка́сса", de="Kasse", x=3.2, z=-6.3, dreh=pi / 2, neig=-0.08), dict(ru="Гардеро́б", de="Garderobe", x=9.4, z=-4.8, dreh=-pi / 2, neig=-0.08),
          dict(ru="Буфе́т", de="Buffet", x=4.0, z=-2.5, dreh=pi / 2, neig=-0.1), dict(ru="Вход", de="Eingang", x=6.5, z=-3.6, dreh=pi, neig=-0.08)],
    figuren=dict(
        kassir=dict(name="Окса́на", stimme="weiblich", frau=True, haar="#5a3a24", oben="#3a4a6a", hose="#23262d", x=0.6, z=-6.4, ry=pi / 2),
        garderobshchitsa=dict(name="Ве́ра Ива́новна", stimme="weiblich", frau=True, haar="#a8a49e", oben="#4a3048", hose="#23232a", x=11.9, z=-4.6, ry=-pi / 2),
        bufetchik=dict(name="Арка́дий", stimme="maennlich", haar="#3a2a20", oben="#f0ede6", hose="#23262d", x=0.5, z=-2.6, ry=pi / 2),
        anna=dict(name="А́нна", stimme="weiblich", frau=True, haar="#c9a35a", oben="#2f6a62", hose="#2a2a30", x=6.1, z=-2.2, ry=pi, weg=True),
        lena=dict(name="Ле́на", stimme="weiblich", frau=True, haar="#3a2418", oben="#b86a7a", hose="#23232a", x=7.0, z=-2.3, ry=pi, weg=True)),
)

A_KASSE = dict(x=2.3, z=-6.0, ry=-pi / 2, weg=False)
L_KASSE = dict(x=2.5, z=-6.9, ry=-pi / 2, weg=False)
A_GARD = dict(x=10.3, z=-4.2, ry=pi / 2, weg=False)
L_GARD = dict(x=10.3, z=-5.2, ry=pi / 2, weg=False)
A_BUF = dict(x=2.3, z=-2.4, ry=-pi / 2, weg=False)
L_BUF = dict(x=3.3, z=-2.4, ry=-pi / 2, weg=False)

# Standplätze für Lektionen: die Gruppe in der Pause, und weit genug zurück für zwei Sprechende
GRUPPE = dict(x=7.0, z=-1.7, dreh=0.95, neig=-0.1)
WEIT = dict(x=6.5, z=-2.0, dreh=0, neig=-0.07)

GESCHICHTEN = [
    dict(id="bilety", ru="Покупа́ем биле́ты", de="Wir kaufen Karten", zeichen="🎟️", thema="An der Kasse: wann, wo sitzen, wie viel",
         szenen=[
             dict(ru="А́нна и Ле́на подхо́дят к ка́ссе.", de="Anna und Lena treten an die Kasse.", ort=2, figuren=dict(anna=dict(A_KASSE), lena=dict(L_KASSE))),
             dict(ru="До́брый ве́чер! Есть биле́ты на сего́дня?", de="Guten Abend! Gibt es Karten für heute?", wer="anna"),
             dict(ru="Есть. Где вы хоти́те сиде́ть?", de="Ja. Wo möchten Sie sitzen?", wer="kassir", blick="preyskurant"),
             dict(ru="Ско́лько сто́ит парте́р?", de="Wie viel kostet das Parterre?", wer="lena"),
             dict(ru="Парте́р — шесть ты́сяч, а балко́н — ты́сяча две́сти.", de="Parterre sechstausend, Balkon tausendzweihundert.", wer="kassir"),
             dict(ru="Э́то до́рого! Мы возьмём два биле́та на балко́н.", de="Das ist teuer! Wir nehmen zwei Karten für den Balkon.", wer="anna"),
             dict(ru="С вас две ты́сячи четы́реста рубле́й.", de="Das macht zweitausendvierhundert Rubel.", wer="kassir", blick="kassa"),
             dict(ru="Мо́жно ка́ртой?", de="Kann man mit Karte zahlen?", wer="anna"),
             dict(ru="Коне́чно. Вот ва́ши биле́ты.", de="Natürlich. Hier sind Ihre Karten.", wer="kassir", blick="bilet"),
             dict(ru="Нача́ло в семь часо́в. Не опа́здывайте!", de="Beginn um sieben Uhr. Kommen Sie nicht zu spät!", wer="kassir", blick="chasy"),
         ],
         fragen=[
             ("Куда́ А́нна берёт биле́ты?", "Wofür nimmt Anna Karten?", ("На балко́н.", "Für den Balkon."),
              [("В парте́р.", "Fürs Parterre.", "Das Parterre ist ihr zu teuer."), ("В ца́рскую ло́жу.", "Für die Zarenloge.", "Davon ist nicht die Rede.")]),
             ("Ско́лько они́ пла́тят?", "Wie viel bezahlen sie?", ("Две ты́сячи четы́реста рубле́й.", "2400 Rubel."),
              [("Шесть ты́сяч рубле́й.", "6000 Rubel.", "Das kostet eine Karte im Parterre."), ("Ты́сяча две́сти рубле́й.", "1200 Rubel.", "Das ist der Preis für nur eine Karte.")]),
             ("Когда́ нача́ло?", "Wann ist Beginn?", ("В семь часо́в.", "Um sieben Uhr."),
              [("В во́семь часо́в.", "Um acht Uhr.", "Die Kassiererin sagt: в семь."), ("За́втра.", "Morgen.", "Die Karten sind für heute.")]),
         ], ordnen=[1, 3, 6, 9, 10]),
    dict(id="garderob", ru="В гардеро́бе", de="An der Garderobe", zeichen="🧥", thema="Mantel abgeben, Marke, Opernglas",
         szenen=[
             dict(ru="Снача́ла на́до сдать пальто́.", de="Zuerst muss man den Mantel abgeben.", ort=3, figuren=dict(anna=dict(A_GARD), lena=dict(L_GARD))),
             dict(ru="Здра́вствуйте! Дава́йте ва́ши пальто́.", de="Guten Tag! Geben Sie Ihre Mäntel her.", wer="garderobshchitsa"),
             dict(ru="Вот, пожа́луйста. И шарф то́же.", de="Hier, bitte. Und den Schal auch.", wer="anna", blick="sharf"),
             dict(ru="Ва́ши номерки́: три́дцать семь и три́дцать во́семь.", de="Ihre Marken: siebenunddreißig und achtunddreißig.", wer="garderobshchitsa", blick="nomerok"),
             dict(ru="Бино́кль не жела́ете?", de="Möchten Sie vielleicht ein Opernglas?", wer="garderobshchitsa", blick="binokl"),
             dict(ru="Да, оди́н, пожа́луйста. Ско́лько сто́ит?", de="Ja, eines, bitte. Was kostet es?", wer="lena"),
             dict(ru="Две́сти рубле́й. Зато́ не на́до стоя́ть в о́череди по́сле спекта́кля.", de="Zweihundert Rubel. Dafür muss man nach der Vorstellung nicht anstehen.", wer="garderobshchitsa"),
             dict(ru="Почему́?", de="Warum?", wer="anna"),
             dict(ru="С бино́клем пальто́ выдаю́т без о́череди.", de="Mit Opernglas bekommt man den Mantel ohne Anstehen.", wer="garderobshchitsa", blick="veshalka"),
             dict(ru="Како́й у́мный обы́чай!", de="Was für ein kluger Brauch!", wer="lena"),
         ],
         fragen=[
             ("Что ещё сдаёт А́нна?", "Was gibt Anna noch ab?", ("Шарф.", "Den Schal."),
              [("Ша́пку.", "Die Mütze.", "Anna nennt den Schal."), ("Зо́нтик.", "Den Schirm.", "Von einem Schirm ist nicht die Rede.")]),
             ("Ско́лько сто́ит бино́кль?", "Was kostet das Opernglas?", ("Две́сти рубле́й.", "200 Rubel."),
              [("Две ты́сячи рубле́й.", "2000 Rubel.", "Es fehlt kein Tausender."), ("Беспла́тно.", "Nichts.", "Sie nennt einen Preis.")]),
             ("Заче́м ещё брать бино́кль?", "Wozu nimmt man das Opernglas außerdem?", ("Что́бы получи́ть пальто́ без о́череди.", "Um den Mantel ohne Anstehen zu bekommen."),
              [("Что́бы лу́чше слы́шать.", "Um besser zu hören.", "Durch ein Glas sieht man, man hört nicht."), ("Что́бы получи́ть ски́дку в буфе́те.", "Um Rabatt am Buffet zu bekommen.", "Davon sagt niemand etwas.")]),
         ], ordnen=[1, 2, 4, 6, 9]),
    dict(id="parizh", ru="Сканда́л в Пари́же, 1913", de="Skandal in Paris 1913", zeichen="💥", thema="Strawinskys „Frühlingsopfer“: ein Publikum außer sich",
         szenen=[
             dict(ru="В антра́кте гардеро́бщица расска́зывает исто́рию.", de="In der Pause erzählt die Garderobenfrau eine Geschichte.", ort=GRUPPE, figuren=dict(anna=dict(x=3.5, z=-2.2, ry=pi, weg=False), lena=dict(x=4.8, z=-2.3, ry=pi, weg=False), garderobshchitsa=dict(x=4.2, z=-3.5, ry=0, weg=False))),
             dict(ru="Вы зна́ете бале́т «Весна́ свяще́нная»?", de="Kennen Sie das Ballett „Das Frühlingsopfer“?", wer="garderobshchitsa"),
             dict(ru="Му́зыку написа́л И́горь Страви́нский.", de="Die Musik hat Igor Strawinsky geschrieben.", wer="garderobshchitsa", blick="afisha"),
             dict(ru="Та́нцы поста́вил Ва́цлав Нижи́нский, а костю́мы сде́лал Никола́й Ре́рих.", de="Die Tänze hat Waclaw Nijinsky gestaltet, die Kostüme Nikolai Roerich.", wer="garderobshchitsa"),
             dict(ru="Премье́ра была́ в Пари́же в ты́сяча девятьсо́т трина́дцатом году́.", de="Die Premiere war 1913 in Paris.", wer="garderobshchitsa", ort=GRUPPE),
             dict(ru="И что случи́лось?", de="Und was geschah?", wer="lena"),
             dict(ru="Пу́блика крича́ла, свисте́ла и смея́лась.", de="Das Publikum schrie, pfiff und lachte.", wer="garderobshchitsa", blick="lyustra"),
             dict(ru="Арти́сты почти́ не слы́шали орке́стра.", de="Die Tänzer hörten das Orchester kaum.", wer="garderobshchitsa", blick="lestnitsa"),
             dict(ru="Почему́ же лю́ди так серди́лись?", de="Warum ärgerten sich die Leute denn so?", wer="anna"),
             dict(ru="И му́зыка, и та́нцы бы́ли совсе́м но́вые и ре́зкие.", de="Sowohl die Musik als auch die Tänze waren ganz neu und schroff.", wer="garderobshchitsa"),
             dict(ru="А сего́дня э́то знамени́тое произведе́ние.", de="Und heute ist es ein berühmtes Werk.", wer="garderobshchitsa", blick="programmka"),
         ],
         fragen=[
             ("Где была́ премье́ра?", "Wo war die Premiere?", ("В Пари́же.", "In Paris."),
              [("В Большо́м теа́тре.", "Im Bolschoi-Theater.", "Die Garderobenfrau nennt Paris."), ("В Петербу́рге.", "In Petersburg.", "Petersburg wird nicht genannt.")]),
             ("Что де́лала пу́блика?", "Was tat das Publikum?", ("Крича́ла и свисте́ла.", "Es schrie und pfiff."),
              [("Ти́хо пла́кала.", "Es weinte leise.", "Lies den siebten Satz."), ("До́лго аплоди́ровала сто́я.", "Es applaudierte lange im Stehen.", "Es war ein Skandal, kein Triumph.")]),
             ("Кто сде́лал костю́мы?", "Wer machte die Kostüme?", ("Никола́й Ре́рих.", "Nikolai Roerich."),
              [("Ва́цлав Нижи́нский.", "Waclaw Nijinsky.", "Nijinsky machte die Tänze."), ("И́горь Страви́нский.", "Igor Strawinsky.", "Strawinsky schrieb die Musik.")]),
         ], ordnen=[2, 4, 5, 7, 11]),
    dict(id="sumbur", ru="«Сумбу́р вме́сто му́зыки», 1936", de="„Chaos statt Musik“ 1936", zeichen="📰", thema="Wie eine Zeitung eine Oper verschwinden ließ",
         szenen=[
             dict(ru="А́нна и Ле́на говоря́т о тру́дной исто́рии одно́й о́перы.", de="Anna und Lena sprechen über die schwere Geschichte einer Oper.", ort=WEIT, figuren=dict(anna=dict(x=5.6, z=-4.9, ry=pi / 2, weg=False), lena=dict(x=7.4, z=-4.9, ry=-pi / 2, weg=False))),
             dict(ru="Дми́трий Шостако́вич написа́л о́перу «Ле́ди Ма́кбет Мце́нского уе́зда».", de="Dmitri Schostakowitsch schrieb die Oper „Lady Macbeth von Mzensk“.", wer="anna"),
             dict(ru="Снача́ла у неё был большо́й успе́х.", de="Zuerst hatte sie großen Erfolg.", wer="anna", blick="afisha"),
             dict(ru="В ты́сяча девятьсо́т три́дцать пя́том году́ её поста́вили и в филиа́ле Большо́го теа́тра.", de="1935 brachte man sie auch in der Filiale des Bolschoi heraus.", wer="anna"),
             dict(ru="А пото́м?", de="Und dann?", wer="lena"),
             dict(ru="В январе́ три́дцать шесто́го года́ газе́та «Пра́вда» напеча́тала статью́.", de="Im Januar 1936 druckte die Zeitung „Prawda“ einen Artikel.", wer="anna"),
             dict(ru="Статья́ называ́лась «Сумбу́р вме́сто му́зыки».", de="Der Artikel hieß „Chaos statt Musik“.", wer="anna", blick="programmka"),
             dict(ru="Э́то была́ не про́сто кри́тика, а опа́сное обвине́ние.", de="Das war nicht bloß Kritik, sondern eine gefährliche Anschuldigung.", wer="anna"),
             dict(ru="О́перу сня́ли, и мно́го лет она́ не шла.", de="Man setzte die Oper ab, und viele Jahre lief sie nicht.", wer="anna", ort=WEIT),
             dict(ru="То́лько в шестьдеся́т второ́м году́ она́ верну́лась под назва́нием «Катери́на Изма́йлова».", de="Erst 1962 kehrte sie unter dem Titel „Katerina Ismailowa“ zurück.", wer="anna"),
             dict(ru="Жаль, что газе́та реша́ла, что лю́дям слу́шать.", de="Schade, dass eine Zeitung entschied, was die Leute hören sollten.", wer="lena"),
         ],
         fragen=[
             ("Кто написа́л о́перу?", "Wer schrieb die Oper?", ("Дми́трий Шостако́вич.", "Dmitri Schostakowitsch."),
              [("И́горь Страви́нский.", "Igor Strawinsky.", "Strawinsky schrieb „Das Frühlingsopfer“."), ("Моде́ст Му́соргский.", "Modest Mussorgski.", "Mussorgski starb schon 1881.")]),
             ("Что напеча́тала «Пра́вда»?", "Was druckte die „Prawda“?", ("Статью́ «Сумбу́р вме́сто му́зыки».", "Den Artikel „Chaos statt Musik“."),
              [("Восто́рженную реце́нзию.", "Eine begeisterte Besprechung.", "Der Artikel griff die Oper an."), ("Интервью́ с компози́тором.", "Ein Interview mit dem Komponisten.", "Davon ist keine Rede.")]),
             ("Когда́ о́пера верну́лась?", "Wann kehrte die Oper zurück?", ("В ты́сяча девятьсо́т шестьдеся́т второ́м году́.", "1962."),
              [("Че́рез ме́сяц.", "Nach einem Monat.", "Es dauerte viele Jahre."), ("Никогда́.", "Nie.", "Sie kam unter neuem Titel wieder.")]),
         ], ordnen=[2, 4, 6, 9, 10]),
]


def _a(ru, de, ziel, hinweis, danach, **falsch):
    return dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach, falsch=falsch)


AUFTRAG = dict(stufe="Vor der Vorstellung", titel="Пе́ред спекта́клем", text="Dein erster Theaterabend: Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    _a("Купи́те биле́т в ка́ссе.", "Kaufen Sie eine Karte an der Kasse.", "kassa", "Das Holzhäuschen mit dem Schild КАССА.", ("Пожа́луйста, вот ваш биле́т.", "Bitte, hier ist Ihre Karte."), bufet="Das ist das Buffet."),
    _a("Посмотри́те, ско́лько сто́ят биле́ты.", "Schauen Sie, was die Karten kosten.", "preyskurant", "Die Tafel mit den Preisen neben der Kasse.", ("Балко́н деше́вле всего́.", "Der Balkon ist am billigsten."), afisha="Das ist ein Plakat: Es sagt, was gespielt wird."),
    _a("Сда́йте пальто́ в гардеро́б.", "Geben Sie den Mantel an der Garderobe ab.", "garderob", "Die Theke rechts.", ("Спаси́бо! Вот номеро́к.", "Danke! Hier ist die Marke."), veshalka="Das ist die Stange dahinter."),
    _a("Возьми́те номеро́к.", "Nehmen Sie die Marke.", "nomerok", "Die goldenen Scheiben auf der Theke.", ("Не потеря́йте его́.", "Verlieren Sie sie nicht."), bilet="Das ist die Eintrittskarte."),
    _a("Возьми́те бино́кль.", "Nehmen Sie das Opernglas.", "binokl", "Auf der Garderobentheke.", ("Тепе́рь всё бу́дет ви́дно.", "Jetzt wird man alles sehen.")),
    _a("Купи́те програ́ммку.", "Kaufen Sie das Programmheft.", "programmka", "Auf dem Tischchen neben der Treppe.", ("В ней напи́саны и́мена арти́стов.", "Darin stehen die Namen der Künstler."), tablichka="Das ist nur das Schild."),
    _a("Посмотри́тесь в зе́ркало.", "Betrachten Sie sich im Spiegel.", "zerkalo", "Rechts neben der Garderobe.", ("Вы прекра́сно вы́глядите!", "Sie sehen wunderbar aus!"), okno="Das ist ein Fenster."),
    _a("Подними́тесь по ле́стнице.", "Gehen Sie die Treppe hinauf.", "lestnitsa", "Die weiße Treppe in der Mitte.", ("Осторо́жно, ступе́ньки!", "Vorsicht, Stufen!"), perila="Das ist das Geländer."),
    _a("Иди́те в буфе́т.", "Gehen Sie ans Buffet.", "bufet", "Die Theke mit dem Schild БУФЕТ.", ("Что вам нали́ть?", "Was darf ich Ihnen einschenken?"), kassa="Das ist die Kasse."),
    _a("Попро́буйте пиро́жное.", "Probieren Sie ein Törtchen.", "pirozhnoe", "Auf dem Teller mit Fuß.", ("Вку́сно, пра́вда?", "Lecker, nicht wahr?"), buterbrod="Das ist ein belegtes Brot."),
    _a("Вы́пейте бока́л шампа́нского.", "Trinken Sie ein Glas Sekt.", "shampanskoe", "Die grüne Flasche auf der Theke.", ("За теа́тр!", "Auf das Theater!"), sok="Das sind Saftflaschen."),
    _a("Покажи́те, где афи́ша «Щелку́нчика».", "Zeigen Sie das Plakat zum „Nussknacker“.", "afisha", "Ein Plakat hängt an der Wand beim Eingang.", ("Бале́т про щелку́нчика.", "Ein Ballett über einen Nussknacker."), preyskurant="Das ist die Preistafel."),
])

REGEL_KASSA = "<p><b>Für wohin / für wann?</b> <b>на</b> + Akkusativ: биле́т на сего́дня, на балко́н, на бале́т. <b>в</b> + Akkusativ: биле́т в теа́тр, в парте́р, в ло́жу.</p>"
REGEL_GARD = "<p><b>Wohin?</b> Akkusativ: сдать пальто́ в гардеро́б, пове́сить на крючо́к. <b>Wo?</b> Präpositiv: пальто́ виси́т в гардеро́бе, на крючке́.</p>"


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="kassa", titel="An der Kasse", zeichen="🎟️", art="luecke", runde=8, regel=REGEL_KASSA, aufgaben=[
        _l("Два биле́та … балко́н, пожа́луйста.", "Zwei Karten für den Balkon, bitte.", "на", "на + Akkusativ (wohin): на балко́н.", ("в", "in", "Beim Balkon sagt man на."), ("у", "bei", "у verlangt den Genitiv und heißt „bei“."), blick="bilet"),
        _l("Есть биле́ты на …?", "Gibt es Karten für heute?", "сего́дня", "на сего́дня: für heute.", ("сего́дняшний", "der heutige", "Das ist ein Adjektiv und braucht ein Hauptwort."), ("днём", "am Tag", "днём heißt „tagsüber“.")),
        _l("Я хочу́ сиде́ть в ….", "Ich möchte im Parterre sitzen.", "парте́ре", "Wo? Präpositiv: в парте́ре.", ("парте́р", "ins Parterre", "Akkusativ wäre „wohin?“; сиде́ть fragt „wo?“."), ("парте́ром", "mit dem Parterre", "Das ist der Instrumental.")),
        _l("С вас две ты́сячи четы́реста ….", "Das macht 2400 Rubel.", "рубле́й", "Nach 400 steht рубле́й (Genitiv Mehrzahl).", ("рубля́", "Rubel (2–4)", "Entscheidend ist das letzte Wort der Zahl: четы́реста ist ein Hunderter."), ("рубль", "Rubel (1)", "рубль steht nach 1, 21 …"), blick="preyskurant"),
        _l("Нача́ло в семь ….", "Beginn um sieben Uhr.", "часо́в", "Nach 7 steht часо́в.", ("часа́", "der Stunde (2–4)", "часа́ steht nach 2, 3, 4."), ("час", "die Stunde", "час steht nach 1."), blick="chasy"),
        _l("Мо́жно заплати́ть …?", "Kann man mit Karte zahlen?", "ка́ртой", "Womit? Instrumental: ка́ртой.", ("ка́рта", "die Karte", "Womit? Instrumental."), ("ка́рту", "die Karte (Akk.)", "Das wäre das, was man bezahlt.")),
    ]),
    dict(id="gard", titel="Mantel und Marke", zeichen="🧥", art="luecke", runde=7, regel=REGEL_GARD, aufgaben=[
        _l("Сда́йте пальто́ в ….", "Geben Sie den Mantel an der Garderobe ab.", "гардеро́б", "Wohin? Akkusativ: в гардеро́б.", ("гардеро́бе", "in der Garderobe", "Das wäre „wo?“; hier: wohin?"), ("гардеро́бом", "mit der Garderobe", "Das ist der Instrumental."), blick="garderob"),
        _l("Пальто́ виси́т на ….", "Der Mantel hängt am Haken.", "крючке́", "Wo? Präpositiv: на крючке́ (das о fällt weg).", ("крючо́к", "an den Haken", "Das wäre „wohin?“."), ("крючка́", "des Hakens", "Das ist der Genitiv."), blick="kryuchok"),
        _l("У меня́ нет ….", "Ich habe keine Marke.", "номерка́", "нет + Genitiv: номерка́.", ("номеро́к", "die Marke", "Nach нет steht der Genitiv."), ("номерко́м", "mit der Marke", "Das ist der Instrumental."), blick="nomerok"),
        _l("Я стою́ пе́ред ….", "Ich stehe vor dem Spiegel.", "зе́ркалом", "пе́ред + Instrumental.", ("зе́ркало", "der Spiegel", "пе́ред verlangt den Instrumental."), ("зе́ркале", "im Spiegel", "Das ist der Präpositiv."), blick="zerkalo"),
        _l("В антра́кте мы бы́ли в ….", "In der Pause waren wir am Buffet.", "буфе́те", "Wo? Präpositiv: в буфе́те.", ("буфе́т", "ins Buffet", "Akkusativ: wohin; hier: wo?"), ("буфе́том", "mit dem Buffet", "Das ist der Instrumental."), blick="bufet"),
    ]),
    dict(id="sagen", titel="Was man im Theater sagt", zeichen="💬", art="bauen", runde=6, regel="<p>Höfliche Sätze an Kasse, Garderobe und Buffet. Ordne die Wörter.</p>", aufgaben=[
        dict(ru="Есть ли биле́ты на за́втра?", de="Gibt es Karten für morgen?", dazu=["за́втрак"], erkl="на за́втра – für morgen; ли macht daraus eine höfliche Frage."),
        dict(ru="Да́йте, пожа́луйста, два биле́та в парте́р.", de="Geben Sie mir bitte zwei Karten fürs Parterre.", dazu=["двух"], erkl="два биле́та – nach два Genitiv Einzahl."),
        dict(ru="Где здесь гардеро́б?", de="Wo ist hier die Garderobe?", dazu=["Куда́"], erkl="где – wo (Ort), куда́ wäre wohin."),
        dict(ru="Ско́лько сто́ит бино́кль?", de="Was kostet das Opernglas?", dazu=["сто́ят"], erkl="бино́кль ist Einzahl: сто́ит."),
        dict(ru="Мне ча́шку ча́я и пиро́жное.", de="Für mich eine Tasse Tee und ein Törtchen.", dazu=["Я"], erkl="мне – für mich; ча́шку – Akkusativ; ча́я – Genitiv."),
        dict(ru="Когда́ начина́ется второ́й акт?", de="Wann beginnt der zweite Akt?", dazu=["начина́ют"], erkl="начина́ется – beginnt (von selbst), mit -ся."),
    ]),
    dict(id="paare", titel="Wörter im Foyer", zeichen="🎭", art="paare", runde=3, regel="<p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="An der Kasse", paare=[["ка́сса", "die Kasse"], ["биле́т", "die Karte"], ["сда́ча", "das Wechselgeld"], ["нача́ло", "der Beginn"], ["цена́", "der Preis"]]),
        dict(titel="Garderobe", paare=[["пальто́", "der Mantel"], ["ша́пка", "die Mütze"], ["шарф", "der Schal"], ["номеро́к", "die Marke"], ["о́чередь", "die Schlange"]]),
        dict(titel="Buffet", paare=[["сок", "der Saft"], ["бока́л", "das Sektglas"], ["пиро́жное", "das Törtchen"], ["антра́кт", "die Pause"], ["самова́р", "der Samowar"]]),
    ]),
]
