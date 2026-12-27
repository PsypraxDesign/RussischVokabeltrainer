"""Aquaristikabteilung (аква́риумный отде́л): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Grammatik: где? (в/на + Präpositiv,
под/над/за/ме́жду + Instrumental), Reihenfolge mit Imperativ, Mengen (две ры́бки, пять ры́бок).
Raum: werkzeuge/haus_blender/akvariumy.py · Fische: module/akvariumy/raum3d.js · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py akvariumy"""
from math import pi

ZIMMER = dict(titel=("Аква́риумный отде́л", "Aquaristikabteilung"), praep="в", hin=("Я иду́ в аква́риумный отде́л.", "Ich gehe in die Aquaristikabteilung."),
              laden="Die Fische ziehen ihre Kreise …", farbe="#2b6f96", nebenan=["zoomagazin"],
              hinweis="Du bist in der Aquaristikabteilung. Die Fische schwimmen – tippe jeden an. Durch die Tür links geht es zurück ins Zoofachgeschäft.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("akvarium", "аква́риум", "das Aquarium", "m", "В аква́риуме пла́вают ры́бки.", "Im Aquarium schwimmen Fischlein.", "в аква́риуме – Präpositiv, denn wo? Endung -е."),
    ("zolotaya", "золота́я ры́бка", "der Goldfisch", "f", "Золота́я ры́бка лю́бит просто́р.", "Der Goldfisch liebt viel Platz.", "золота́я ры́бка – Nominativ, denn wer? Im Akkusativ: золоту́ю ры́бку."),
    ("gupi", "гу́ппи", "der Guppy", "pl", "Гу́ппи — ма́ленькие и пёстрые.", "Guppys sind klein und bunt.", "гу́ппи bleibt in allen Fällen gleich (Fremdwort)."),
    ("neon", "нео́н", "der Neonsalmler", "m", "Нео́ны пла́вают ста́ей.", "Neonsalmler schwimmen im Schwarm.", "ста́ей – Instrumental, denn wie? als Schwarm."),
    ("skalyariya", "скаля́рия", "der Skalar (Segelflosser)", "f", "Скаля́рия плывёт ме́дленно.", "Der Skalar schwimmt langsam.", "weiblich: скаля́рия → акк. скаля́рию."),
    ("som", "сом", "der Wels", "m", "Сом лежи́т на дне.", "Der Wels liegt am Boden.", "на дне – Präpositiv von дно: wo? am Grund."),
    ("kloun", "ры́ба-кло́ун", "der Clownfisch", "f", "Ры́ба-кло́ун живёт в мо́ре.", "Der Clownfisch lebt im Meer.", "в мо́ре – Präpositiv, denn wo? мо́ре ändert sich nicht in der Endung -е."),
    ("krevetka", "креве́тка", "die Garnele", "f", "Креве́тка сиди́т на расте́нии.", "Die Garnele sitzt auf der Pflanze.", "на расте́нии – Präpositiv, denn wo? -ие → -ии."),
    ("ulitka", "ули́тка", "die Schnecke", "f", "Ули́тка ползёт по сте́нке.", "Die Schnecke kriecht an der Wand entlang.", "по сте́нке – Dativ, denn по (entlang) verlangt ihn."),
    ("filtr", "фильтр", "der Filter", "m", "Фильтр чи́стит во́ду.", "Der Filter reinigt das Wasser.", "во́ду – Akkusativ, denn was? вода́ → во́ду, Betonung wandert."),
    ("nasos", "насо́с", "die Pumpe", "m", "Насо́с даёт во́здух.", "Die Pumpe liefert Luft.", "во́здух – Akkusativ, denn was?"),
    ("obogrevatel", "обогрева́тель", "der Heizstab", "m", "Обогрева́тель гре́ет во́ду.", "Der Heizstab wärmt das Wasser.", "männlich: обогрева́тель гре́ет."),
    ("sachok", "сачо́к", "der Kescher", "m", "Возьми́ сачо́к.", "Nimm den Kescher.", "сачо́к – Akkusativ, denn was? Männlich, unbelebt: wie Nominativ. Im Genitiv: сачка́."),
    ("termometr", "термо́метр", "das Thermometer", "m", "Термо́метр пока́зывает два́дцать пять гра́дусов.", "Das Thermometer zeigt 25 Grad.", "пять гра́дусов – Genitiv Mehrzahl, denn nach пять."),
    ("graviy", "гра́вий", "der Kies", "m", "Снача́ла насы́пь гра́вий.", "Zuerst schütte den Kies hinein.", "гра́вий – Akkusativ, denn was? насы́пь – Befehlsform."),
    ("rasteniye", "расте́ние", "die Wasserpflanze", "n", "Расте́ния даю́т кислоро́д.", "Pflanzen geben Sauerstoff.", "расте́ния – Nominativ Mehrzahl: -ие → -ия."),
    ("koryaga", "коря́га", "die Wurzel (Deko)", "f", "Сом пря́чется под коря́гой.", "Der Wels versteckt sich unter der Wurzel.", "под коря́гой – Instrumental, denn под bei „wo?“: -а → -ой."),
    ("korall", "кора́лл", "die Koralle", "m", "Ры́ба-кло́ун живёт ря́дом с кора́ллом.", "Der Clownfisch lebt neben der Koralle.", "с кора́ллом – Instrumental, denn с (mit, neben) verlangt ihn."),
]

U = [
    ("stena", "стена́", "die Wand", "f", "Стена́ тёмно-си́няя.", "Die Wand ist dunkelblau.", "weiblich: си́няя стена́."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Ла́мпы на потолке́.", "Die Lampen sind an der Decke.", "на потолке́ – Präpositiv, denn wo?"),
    ("pol", "пол", "der Fußboden", "m", "Пол тёмный.", "Der Boden ist dunkel.", "männlich: тёмный пол."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "männlich: бе́лый пли́нтус."),
    ("dver", "дверь", "die Tür", "f", "За две́рью зоомагази́н.", "Hinter der Tür ist das Zoogeschäft.", "за две́рью – Instrumental, denn за bei „wo?“."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Schalter ist an der Tür.", "у две́ри – Genitiv, denn у verlangt ihn."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка на стене́.", "Die Steckdose ist an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("lyustra", "свети́льник", "die Deckenleuchte", "m", "Свети́льник све́тит сла́бо.", "Die Leuchte scheint schwach.", "männlich: свети́льник све́тит."),
    ("tumba", "ту́мба", "der Unterschrank", "f", "Аква́риум стои́т на ту́мбе.", "Das Aquarium steht auf dem Schrank.", "на ту́мбе – Präpositiv, denn wo?"),
    ("kryshka", "кры́шка", "der Deckel", "f", "Под кры́шкой ла́мпа.", "Unter dem Deckel ist die Lampe.", "под кры́шкой – Instrumental, denn под bei „wo?“."),
    ("lampa", "ла́мпа", "die Aquarienlampe", "f", "Ла́мпа гори́т во́семь часо́в.", "Die Lampe brennt acht Stunden.", "во́семь часо́в – Genitiv Mehrzahl, denn nach во́семь."),
    ("voda", "вода́", "das Wasser", "f", "Вода́ должна́ быть чи́стой.", "Das Wasser muss sauber sein.", "чи́стой – Instrumental nach быть."),
    ("pesok", "песо́к", "der Sand", "m", "В морско́м аква́риуме песо́к.", "Im Meeresaquarium ist Sand.", "в морско́м аква́риуме – Präpositiv, denn wo?"),
    ("tablichka", "табли́чка", "das Schildchen", "f", "На табли́чке напи́сано «Креве́тки».", "Auf dem Schild steht „Garnelen“.", "на табли́чке – Präpositiv, denn wo?"),
    ("zamok", "за́мок", "das Schlösschen (Deko)", "m", "В аква́риуме стои́т за́мок.", "Im Aquarium steht ein Schloss.", "за́мок (Schloss) – Betonung auf за; замо́к wäre das Türschloss."),
    ("zvezda", "морска́я звезда́", "der Seestern", "f", "Морска́я звезда́ сиди́т на стекле́.", "Der Seestern sitzt an der Scheibe.", "на стекле́ – Präpositiv von стекло́."),
    ("kamen", "ка́мень", "der Stein", "m", "За ка́мнем пря́чется ры́бка.", "Hinter dem Stein versteckt sich ein Fischlein.", "за ка́мнем – Instrumental, denn за bei „wo?“: е fällt aus."),
    ("grot", "грот", "die Höhle (Versteck)", "m", "Креве́тка сиди́т в гро́те.", "Die Garnele sitzt in der Höhle.", "в гро́те – Präpositiv, denn wo?"),
    ("puzyrki", "пузырьки́", "die Luftblasen", "pl", "Пузырьки́ поднима́ются вверх.", "Die Blasen steigen nach oben.", "вверх – Richtungswort: wohin? nach oben."),
    ("vanna", "ва́нна для расте́ний", "die Pflanzenwanne", "f", "В ва́нне зелёные расте́ния.", "In der Wanne sind grüne Pflanzen.", "в ва́нне – Präpositiv, denn wo?"),
    ("vodorosli", "во́доросли", "die Wasserpflanzen (im Becken)", "pl", "Во́доросли расту́т бы́стро.", "Die Pflanzen wachsen schnell.", "во́доросли – Nominativ Mehrzahl, Einzahl: во́доросль."),
    ("stellazh", "стелла́ж", "das Regal", "m", "Фильтр лежи́т на стеллаже́.", "Der Filter liegt im Regal.", "на стеллаже́ – Präpositiv, denn wo?"),
    ("polka", "по́лка", "das Regalbrett", "f", "Корм на по́лке.", "Das Futter ist auf dem Brett.", "на по́лке – Präpositiv, denn wo?"),
    ("testy", "те́сты для воды́", "die Wassertests", "pl", "Те́сты пока́зывают ка́чество воды́.", "Die Tests zeigen die Wasserqualität.", "ка́чество воды́ – Genitiv: Qualität wovon?"),
    ("korm_ryb", "корм для рыб", "das Fischfutter", "m", "Корми́ ры́бок раз в день.", "Füttere die Fische einmal am Tag.", "ры́бок – Akkusativ Mehrzahl (belebt: wie Genitiv)."),
    ("sredstvo", "сре́дство для воды́", "der Wasseraufbereiter", "n", "Доба́вь сре́дство в во́ду.", "Gib das Mittel ins Wasser.", "в во́ду – Akkusativ, denn wohin?"),
    ("meshok", "мешо́к с гра́вием", "der Kiessack", "m", "Мешо́к с гра́вием тяжёлый.", "Der Kiessack ist schwer.", "с гра́вием – Instrumental, denn с (mit) verlangt ihn."),
    ("vedro", "ведро́", "der Eimer", "n", "В ведре́ вода́.", "Im Eimer ist Wasser.", "в ведре́ – Präpositiv, denn wo?"),
    ("skameyka", "скаме́йка", "die Bank", "f", "Мы сиди́м на скаме́йке.", "Wir sitzen auf der Bank.", "на скаме́йке – Präpositiv, denn wo?"),
    ("prilavok", "прила́вок", "die Theke", "m", "За прила́вком стои́т Мари́на.", "Hinter der Theke steht Marina.", "за прила́вком – Instrumental, denn за bei „wo?“."),
    ("kassa", "ка́сса", "die Kasse", "f", "Плати́те на ка́ссе.", "Bezahlen Sie an der Kasse.", "на ка́ссе – Präpositiv, denn wo?"),
    ("paket", "паке́т с водо́й", "der Fischbeutel (mit Wasser)", "m", "Ры́бку везу́т в паке́те с водо́й.", "Das Fischlein fährt im Wasserbeutel.", "в паке́те – Präpositiv; с водо́й – Instrumental."),
    ("kovrik", "ко́врик", "die Matte", "m", "Ко́врик у две́ри.", "Die Matte liegt an der Tür.", "у две́ри – Genitiv, denn у verlangt ihn."),
    ("vyveska", "вы́веска", "das Schild", "f", "На вы́веске напи́сано «Аква́риумный отде́л».", "Auf dem Schild steht „Aquaristikabteilung“.", "на вы́веске – Präpositiv, denn wo?"),
    ("plakat", "плака́т", "das Plakat", "m", "На плака́те пять шаго́в.", "Auf dem Plakat stehen fünf Schritte.", "пять шаго́в – Genitiv Mehrzahl, denn nach пять."),
    ("kalendar", "календа́рь", "der Kalender", "m", "В календаре́ отме́чены неде́ли.", "Im Kalender sind die Wochen markiert.", "в календаре́ – Präpositiv, denn wo?"),
    ("kartina", "карти́на", "das Bild", "f", "На карти́не больша́я ры́ба.", "Auf dem Bild ist ein großer Fisch.", "на карти́не – Präpositiv, denn wo?"),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают два часа́.", "Die Uhr zeigt zwei Uhr.", "два часа́ – Genitiv Einzahl nach два."),
    ("tsvetok", "цвето́к", "die Zimmerpflanze", "m", "Цвето́к стои́т у стены́.", "Die Pflanze steht an der Wand.", "у стены́ – Genitiv, denn у verlangt ihn."),
    ("shlang", "шланг", "der Schlauch", "m", "Шланг виси́т на стене́.", "Der Schlauch hängt an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("provod", "про́вод", "das Kabel", "m", "Не тро́гай про́вод мо́крыми рука́ми.", "Fass das Kabel nicht mit nassen Händen an.", "мо́крыми рука́ми – Instrumental, denn womit?"),
    ("prodavshitsa", "продавщи́ца", "die Verkäuferin", "f", "Продавщи́ца даёт сове́т.", "Die Verkäuferin gibt Rat.", "сове́т – Akkusativ, denn was?"),
]

RAUM = dict(
    helligkeit=2.5,                                     # dunkler Raum: Umgebungslicht für die Menschen anheben
    start=dict(x=3.0, z=-0.95, dreh=0.0, neig=-0.14),
    orte=[dict(ru="Все аква́риумы", de="alle Becken"),
          dict(ru="Пре́сная вода́", de="Süßwasser", x=0.95, z=-2.85, dreh=0.0, neig=-0.22),
          dict(ru="Золоты́е ры́бки", de="Goldfische", x=2.35, z=-2.85, dreh=0.0, neig=-0.22),
          dict(ru="Мо́ре", de="Meerwasser", x=3.75, z=-2.85, dreh=0.0, neig=-0.22),
          dict(ru="Креве́тки", de="Garnelen", x=4.95, z=-2.85, dreh=-0.1, neig=-0.22),
          dict(ru="Обору́дование", de="Zubehör", x=4.0, z=-1.2, dreh=-pi / 2, neig=-0.14),
          dict(ru="Расте́ния", de="Pflanzen", x=4.5, z=-2.75, dreh=-pi / 2, neig=-0.35),
          dict(ru="Плака́т", de="Plakat und Tür", x=2.0, z=-2.4, dreh=pi / 2, neig=-0.05)],
    figuren=dict(
        prodavshitsa=dict(name="Мари́на", stimme="weiblich", frau=True, haar="#7a5238", oben="#62b4d8", hose="#66708a", x=1.45, z=-0.12, ry=pi),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#b98046", oben="#f4c25a", hose="#7fa8cc", gross=0.78, x=3.0, z=-2.0, ry=pi, weg=True),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#8a6a4a", oben="#b9cfe4", hose="#77809a", x=3.7, z=-2.0, ry=pi, weg=True),
        babushka=dict(name="Ба́бушка", stimme="weiblich", frau=True, haar="#c9c5bd", oben="#c78aa8", hose="#8a8298", x=2.6, z=-2.0, ry=pi, weg=True, sitzt=True)),
)

GESCHICHTEN = [
    dict(id="perviy", ru="Пе́рвый аква́риум", de="Das erste Aquarium", zeichen="🐠", thema="Erst das Wasser, dann die Fische",
         szenen=[
             dict(ru="Ма́ша и па́па покупа́ют аква́риум.", de="Mascha und Papa kaufen ein Aquarium.", blick="akvarium", figuren=dict(masha=dict(x=2.6, z=-2.5, ry=pi, weg=False), papa=dict(x=3.5, z=-2.5, ry=pi, weg=False), prodavshitsa=dict(x=1.45, z=-0.12, ry=pi))),
             dict(ru="Ма́ша говори́т: «Дава́й сра́зу ку́пим ры́бок!»", de="Mascha sagt: „Lass uns sofort Fische kaufen!“", blick="zolotaya"),
             dict(ru="Нет, ры́бок сра́зу нельзя́.", de="Nein, Fische geht nicht sofort.", wer="prodavshitsa", blick="prodavshitsa", figuren=dict(prodavshitsa=dict(x=2.2, z=-2.9, ry=0.9))),
             dict(ru="Снача́ла насы́пьте гра́вий.", de="Zuerst schütten Sie Kies hinein.", wer="prodavshitsa", blick="graviy"),
             dict(ru="Пото́м посади́те расте́ния.", de="Dann pflanzen Sie die Pflanzen.", wer="prodavshitsa", blick="rasteniye"),
             dict(ru="Зате́м нале́йте во́ду и включи́те фильтр.", de="Danach gießen Sie Wasser ein und schalten den Filter ein.", wer="prodavshitsa", blick="filtr"),
             dict(ru="Тепе́рь жди́те три неде́ли.", de="Jetzt warten Sie drei Wochen.", wer="prodavshitsa", blick="kalendar"),
             dict(ru="Почему́ так до́лго?", de="Warum so lange?", wer="papa"),
             dict(ru="В фи́льтре расту́т поле́зные бакте́рии.", de="Im Filter wachsen nützliche Bakterien.", wer="prodavshitsa", blick="filtr"),
             dict(ru="Без них ры́бки заболе́ют.", de="Ohne sie werden die Fische krank.", wer="prodavshitsa", blick="gupi"),
             dict(ru="Ма́ша ждёт и смо́трит в календа́рь.", de="Mascha wartet und schaut in den Kalender.", blick="kalendar", figuren=dict(masha=dict(x=1.2, z=-2.4, ry=-pi / 2, weg=False))),
             dict(ru="Че́рез три неде́ли в аква́риуме пла́вают пять гу́ппи.", de="Nach drei Wochen schwimmen fünf Guppys im Aquarium.", blick="gupi", figuren=dict(masha=dict(x=1.0, z=-3.1, ry=pi, weg=False))),
         ],
         fragen=[
             ("Что де́лают снача́ла?", "Was macht man zuerst?", ("Снача́ла насыпа́ют гра́вий.", "Zuerst schüttet man Kies hinein."),
              [("Снача́ла покупа́ют ры́бок.", "Zuerst kauft man Fische.", "Die Verkäuferin verbietet genau das."), ("Снача́ла включа́ют ла́мпу.", "Zuerst schaltet man die Lampe ein.", "Von der Lampe ist nicht die Rede. Lies den vierten Satz.")]),
             ("Ско́лько ну́жно ждать?", "Wie lange muss man warten?", ("Ну́жно ждать три неде́ли.", "Man muss drei Wochen warten."),
              [("Ну́жно ждать три дня.", "Man muss drei Tage warten.", "Die Verkäuferin nennt Wochen, nicht Tage."), ("Ждать не на́до.", "Man muss nicht warten.", "Ohne Warten werden die Fische krank.")]),
             ("Заче́м ну́жно ждать?", "Wozu muss man warten?", ("В фи́льтре расту́т бакте́рии.", "Im Filter wachsen Bakterien."),
              [("Расте́ния должны́ спать.", "Die Pflanzen müssen schlafen.", "Die Verkäuferin spricht vom Filter."), ("Вода́ должна́ стать холо́дной.", "Das Wasser muss kalt werden.", "Von Kälte ist keine Rede.")]),
             ("Ско́лько гу́ппи пла́вает в конце́?", "Wie viele Guppys schwimmen am Ende?", ("Пять гу́ппи.", "Fünf Guppys."),
              [("Три гу́ппи.", "Drei Guppys.", "Drei sind die Wochen. Lies den letzten Satz."), ("Два́дцать гу́ппи.", "Zwanzig Guppys.", "Der letzte Satz nennt eine kleinere Zahl.")]),
         ], ordnen=[4, 5, 6, 7, 12]),
    dict(id="ribka", ru="Золота́я ры́бка", de="Das goldene Fischlein", zeichen="🐟", thema="Puschkins Märchen, ganz einfach",
         szenen=[
             dict(ru="Ба́бушка расска́зывает ска́зку Пу́шкина.", de="Oma erzählt Puschkins Märchen.", blick="zolotaya", licht="abend", figuren=dict(babushka=dict(x=3.0, z=-2.28, ry=pi, sitzt=True, weg=False), masha=dict(x=2.2, z=-2.2, ry=1.1, weg=False))),
             dict(ru="Стари́к лови́л ры́бу в мо́ре.", de="Der Alte fischte im Meer.", wer="babushka", blick="voda", licht="abend"),
             dict(ru="Одна́жды он пойма́л золоту́ю ры́бку.", de="Eines Tages fing er ein goldenes Fischlein.", wer="babushka", blick="zolotaya", licht="abend"),
             dict(ru="Ры́бка проси́ла: «Отпусти́ меня́!»", de="Das Fischlein bat: „Lass mich frei!“", wer="babushka", blick="zolotaya", licht="abend"),
             dict(ru="Стари́к отпусти́л её в мо́ре.", de="Der Alte ließ es ins Meer zurück.", wer="babushka", blick="voda", licht="abend"),
             dict(ru="Стару́ха проси́ла но́вое коры́то.", de="Die Alte verlangte einen neuen Trog.", wer="babushka", blick="vedro", licht="abend"),
             dict(ru="Пото́м проси́ла но́вый дом, а зате́м захоте́ла быть цари́цей.", de="Dann verlangte sie ein neues Haus, und danach wollte sie Zarin sein.", wer="babushka", blick="zamok", licht="abend"),
             dict(ru="Ры́бка всё де́лала.", de="Das Fischlein erfüllte alles.", wer="babushka", blick="zolotaya", licht="abend"),
             dict(ru="Пото́м стару́ха захоте́ла быть влады́чицей морско́й.", de="Dann wollte die Alte Herrin des Meeres werden.", wer="babushka", blick="korall", licht="abend"),
             dict(ru="Ры́бка молча́ уплыла́.", de="Das Fischlein schwamm schweigend fort.", wer="babushka", blick="zolotaya", licht="abend"),
             dict(ru="А пе́ред стару́хой — сно́ва ста́рое коры́то.", de="Und vor der Alten steht wieder der alte Trog.", wer="babushka", blick="vedro", licht="abend"),
             dict(ru="Ма́ша говори́т: «Жа́дничать пло́хо!»", de="Mascha sagt: „Geiz und Gier sind schlecht!“", wer="masha", blick="zolotaya"),
         ],
         fragen=[
             ("Кого́ пойма́л стари́к?", "Wen fing der Alte?", ("Он пойма́л золоту́ю ры́бку.", "Er fing ein goldenes Fischlein."),
              [("Он пойма́л сома́.", "Er fing einen Wels.", "Vom Wels erzählt Oma nichts."), ("Он пойма́л креве́тку.", "Er fing eine Garnele.", "Lies den dritten Satz.")]),
             ("Что сде́лал стари́к с ры́бкой?", "Was tat der Alte mit dem Fischlein?", ("Он отпусти́л её.", "Er ließ es frei."),
              [("Он её съел.", "Er aß es.", "Das Fischlein bat um Freiheit."), ("Он отнёс её домо́й.", "Er trug es nach Hause.", "Er bringt es zurück ins Meer.")]),
             ("Кем хоте́ла быть стару́ха в конце́?", "Was wollte die Alte am Ende sein?", ("Влады́чицей морско́й.", "Herrin des Meeres."),
              [("Учи́тельницей.", "Lehrerin.", "Ihre Wünsche werden immer größer. Lies den neunten Satz."), ("Ба́бушкой.", "Großmutter.", "Sie will Macht, keine Enkel.")]),
             ("Что у стару́хи в конце́?", "Was hat die Alte am Ende?", ("То́лько ста́рое коры́то.", "Nur den alten Trog."),
              [("Но́вый дворе́ц.", "Einen neuen Palast.", "Alles verschwindet wieder."), ("Мно́го зо́лота.", "Viel Gold.", "Das Fischlein nimmt alles zurück.")]),
         ], ordnen=[3, 5, 6, 9, 11]),
    dict(id="gde", ru="Где сом?", de="Wo ist der Wels?", zeichen="🔎", thema="под, за, на – wo steckt er?",
         szenen=[
             dict(ru="Ма́ша не ви́дит со́ма.", de="Mascha sieht den Wels nicht.", blick="som", figuren=dict(masha=dict(x=1.0, z=-3.1, ry=pi, weg=False), papa=dict(x=1.9, z=-3.0, ry=pi + 0.4, weg=False), prodavshitsa=dict(x=1.45, z=-0.12, ry=pi))),
             dict(ru="Па́па, где сом? Он пропа́л!", de="Papa, wo ist der Wels? Er ist weg!", wer="masha", blick="akvarium"),
             dict(ru="Мо́жет быть, он под кры́шкой?", de="Vielleicht ist er unter dem Deckel?", wer="papa", blick="kryshka"),
             dict(ru="Нет, там то́лько ла́мпа.", de="Nein, da ist nur die Lampe.", wer="masha", blick="lampa"),
             dict(ru="Мо́жет быть, за фи́льтром?", de="Vielleicht hinter dem Filter?", wer="papa", blick="filtr"),
             dict(ru="Фильтр лежи́т на стеллаже́!", de="Der Filter liegt doch im Regal!", wer="masha", blick="stellazh"),
             dict(ru="Продавщи́ца смеётся и идёт к аква́риуму.", de="Die Verkäuferin lacht und geht zum Aquarium.", blick="prodavshitsa", figuren=dict(prodavshitsa=dict(x=0.6, z=-3.0, ry=2.3))),
             dict(ru="Сом лю́бит темноту́.", de="Der Wels liebt das Dunkel.", wer="prodavshitsa", blick="koryaga"),
             dict(ru="Посмотри́те под коря́гой.", de="Schauen Sie unter der Wurzel.", wer="prodavshitsa", blick="koryaga"),
             dict(ru="Вот он! Под коря́гой!", de="Da ist er! Unter der Wurzel!", wer="masha", blick="som"),
             dict(ru="Он спит днём и гуля́ет но́чью.", de="Er schläft am Tag und ist nachts unterwegs.", wer="prodavshitsa", blick="som"),
             dict(ru="Ма́ша говори́т: «Споко́йной но́чи, сом!»", de="Mascha sagt: „Gute Nacht, Wels!“", wer="masha", blick="som", licht="nacht"),
         ],
         fragen=[
             ("Где в конце́ сом?", "Wo ist der Wels am Ende?", ("Он под коря́гой.", "Er ist unter der Wurzel."),
              [("Он под кры́шкой.", "Er ist unter dem Deckel.", "Dort ist nur die Lampe."), ("Он за фи́льтром.", "Er ist hinter dem Filter.", "Der Filter liegt im Regal.")]),
             ("Где лежи́т фильтр?", "Wo liegt der Filter?", ("Фильтр лежи́т на стеллаже́.", "Der Filter liegt im Regal."),
              [("Фильтр лежи́т в аква́риуме.", "Der Filter liegt im Aquarium.", "Mascha sagt, wo er wirklich liegt."), ("Фильтр лежи́т на полу́.", "Der Filter liegt auf dem Boden.", "Lies den sechsten Satz.")]),
             ("Что лю́бит сом?", "Was mag der Wels?", ("Он лю́бит темноту́.", "Er mag das Dunkel."),
              [("Он лю́бит со́лнце.", "Er mag die Sonne.", "Am Tag versteckt er sich."), ("Он лю́бит шум.", "Er mag Lärm.", "Von Lärm ist nicht die Rede.")]),
             ("Когда́ сом гуля́ет?", "Wann ist der Wels unterwegs?", ("Он гуля́ет но́чью.", "Er ist nachts unterwegs."),
              [("Он гуля́ет у́тром.", "Er ist morgens unterwegs.", "Die Verkäuferin nennt eine andere Zeit."), ("Он гуля́ет днём.", "Er ist am Tag unterwegs.", "Am Tag schläft er.")]),
         ], ordnen=[2, 3, 5, 8, 10]),
]

AUFTRAG = dict(stufe="Im Laden helfen", titel="Помоги́ Мари́не", text="Die Verkäuferin Marina braucht Hilfe. Hör zu und tippe das richtige Ding oder Tier an.", runde=8, aufgaben=[
    dict(ru="Где золота́я ры́бка?", de="Wo ist der Goldfisch?", ziel="zolotaya", hinweis="Er ist gelb-orange, im zweiten Becken.", danach=("Вот она́!", "Da ist er!"), falsch=dict(kloun="Das ist der Clownfisch mit weißen Streifen.")),
    dict(ru="Покажи́ ры́бу-кло́уна.", de="Zeig den Clownfisch.", ziel="kloun", hinweis="ры́бу – Akkusativ. Er ist orange mit weißen Streifen, im Meerwasser.", danach=("Он живёт с кора́ллами.", "Er lebt bei den Korallen."), falsch=dict(zolotaya="Das ist der Goldfisch.")),
    dict(ru="Найди́ нео́нов.", de="Finde die Neonsalmler.", ziel="neon", hinweis="Kleine Fische mit leuchtend blauem Streifen, links.", danach=("Они́ пла́вают ста́ей.", "Sie schwimmen im Schwarm."), falsch=dict(gupi="Das sind Guppys mit großen bunten Schwänzen.")),
    dict(ru="Где скаля́рия?", de="Wo ist der Skalar?", ziel="skalyariya", hinweis="Er ist hoch wie ein Segel, mit Streifen.", danach=("Краси́вая!", "Schön!"), falsch=dict(som="Der Wels liegt unten.")),
    dict(ru="Где пря́чется сом?", de="Wo versteckt sich der Wels?", ziel="som", hinweis="Er liegt unten beim Kies.", danach=("Тс-с! Он спит.", "Pst! Er schläft."), falsch=dict(koryaga="Das ist die Wurzel. Der Wels ist das Tier.")),
    dict(ru="Покажи́ креве́тку.", de="Zeig die Garnele.", ziel="krevetka", hinweis="креве́тку – Akkusativ, denn wen? Im vierten Becken.", danach=("Она́ ма́ленькая.", "Sie ist klein."), falsch=dict(ulitka="Das ist die Schnecke mit Haus.")),
    dict(ru="Найди́ ули́тку.", de="Finde die Schnecke.", ziel="ulitka", hinweis="Sie kriecht im ersten Becken an der Rückwand.", danach=("Она́ не спеши́т.", "Sie hat es nicht eilig."), falsch=dict(krevetka="Das ist eine Garnele.")),
    dict(ru="Возьми́ сачо́к.", de="Nimm den Kescher.", ziel="sachok", hinweis="Er hängt am Regal rechts.", danach=("Тепе́рь осторо́жно.", "Jetzt vorsichtig."), falsch=dict(shlang="Das ist der Schlauch.")),
    dict(ru="Прове́рь температу́ру.", de="Prüf die Temperatur.", ziel="termometr", hinweis="Weiß mit roter Säule, im Regal oben.", danach=("Два́дцать пять гра́дусов.", "25 Grad."), falsch=dict(obogrevatel="Das ist der Heizstab.")),
    dict(ru="Купи́ обогрева́тель.", de="Kauf den Heizstab.", ziel="obogrevatel", hinweis="Ein Glasstab mit roter Kappe.", danach=("Тепло́ для рыб.", "Wärme für die Fische."), falsch=dict(termometr="Das ist das Thermometer.")),
    dict(ru="Покорми́ рыб.", de="Füttere die Fische.", ziel="korm_ryb", hinweis="Gelbe Dosen mit Fischbild.", danach=("То́лько немно́го!", "Nur ein wenig!"), falsch=dict(sredstvo="Das ist der Wasseraufbereiter, kein Futter.")),
    dict(ru="Нале́й во́ду в ведро́.", de="Gieß Wasser in den Eimer.", ziel="vedro", hinweis="ведро́ – Akkusativ, denn wohin? Blau, unten im Regal.", danach=("Хорошо́!", "Gut!"), falsch=dict(vanna="Das ist die Pflanzenwanne.")),
    dict(ru="Где насо́с?", de="Wo ist die Pumpe?", ziel="nasos", hinweis="Graue Kästen mit blauem Knopf im Regal.", danach=("Он даёт во́здух.", "Sie liefert Luft."), falsch=dict(filtr="Das ist der Filter.")),
])

REGEL_GDE = ("<p><b>Где?</b> (wo?) – <b>в / на</b> mit Präpositiv: в аква́риуме, на по́лке.</p>"
             "<p><b>под, над, за, ме́жду</b> mit <b>Instrumental</b>: под коря́гой, за ка́мнем, над аква́риумом.</p>"
             "<table><tr><th>Grundform</th><th>под/за + ?</th></tr><tr><td>коря́га</td><td>под <b>коря́гой</b></td></tr><tr><td>ка́мень</td><td>за <b>ка́мнем</b></td></tr><tr><td>кры́шка</td><td>под <b>кры́шкой</b></td></tr></table>")
REGEL_ZAHL = ("<p><b>Mengen:</b> 1 ры́бка (Nominativ) · 2, 3, 4 ры́бки (Genitiv Einzahl) · 5 und mehr ры́бок (Genitiv Mehrzahl).</p>"
              "<p>Weiblich: <b>две</b> ры́бки; männlich: <b>два</b> сома́.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="gde", titel="Где?", zeichen="🔎", art="luecke", regel=REGEL_GDE, runde=7, aufgaben=[
        _l("Ры́бки пла́вают в …", "Die Fischlein schwimmen im Aquarium.", "аква́риуме", "в + Präpositiv: wo?", ("аква́риум", "das Aquarium (Grundform)", "Nach в bei „wo?“ steht der Präpositiv."), ("аква́риумом", "mit dem Aquarium", "Das ist der Instrumental; в verlangt hier den Präpositiv."), blick="akvarium"),
        _l("Сом лежи́т под …", "Der Wels liegt unter der Wurzel.", "коря́гой", "под + Instrumental: -а → -ой.", ("коря́ге", "der Wurzel (Dativ)", "Nach под bei „wo?“ steht der Instrumental."), ("коря́гу", "die Wurzel (Akkusativ)", "Akkusativ wäre „wohin?“."), blick="koryaga"),
        _l("Ры́бка пря́чется за …", "Das Fischlein versteckt sich hinter dem Stein.", "ка́мнем", "за + Instrumental: ка́мень → ка́мнем.", ("ка́мень", "der Stein", "Nach за bei „wo?“ steht der Instrumental."), ("ка́мня", "des Steins", "Das ist der Genitiv."), blick="kamen"),
        _l("Аква́риум стои́т на …", "Das Aquarium steht auf dem Schrank.", "ту́мбе", "на + Präpositiv: -а → -е.", ("ту́мбу", "auf den Schrank", "Akkusativ = wohin? Hier: wo?"), ("ту́мбой", "mit dem Schrank", "Das ist der Instrumental; на + wo? will Präpositiv."), blick="tumba"),
        _l("Ла́мпа под …", "Die Lampe ist unter dem Deckel.", "кры́шкой", "под + Instrumental.", ("кры́шке", "dem Deckel (Dativ)", "под verlangt den Instrumental."), ("кры́шка", "der Deckel", "Nach под steht der Instrumental."), blick="kryshka"),
        _l("Вы́веска виси́т над …", "Das Schild hängt über den Aquarien.", "аква́риумами", "над + Instrumental Mehrzahl: -ами.", ("аква́риумах", "in den Aquarien", "Das ist der Präpositiv."), ("аква́риумы", "die Aquarien", "над verlangt den Instrumental."), blick="vyveska"),
        _l("Фильтр лежи́т на …", "Der Filter liegt im Regal.", "стеллаже́", "на + Präpositiv: wo?", ("стелла́ж", "das Regal", "Nach на bei „wo?“ steht der Präpositiv."), ("стеллажо́м", "mit dem Regal", "на + wo? will den Präpositiv."), blick="stellazh"),
    ]),
    dict(id="zahl", titel="Wie viele?", zeichen="🔢", art="luecke", regel=REGEL_ZAHL, runde=7, aufgaben=[
        _l("одна́ …", "ein Fischlein", "ры́бка", "Nach одна́ der Nominativ.", ("ры́бки", "die Fischlein", "Nach одна́ steht die Grundform."), ("ры́бок", "von Fischlein", "Nach одна́ steht die Grundform.")),
        _l("две …", "zwei Fischlein", "ры́бки", "2–4: Genitiv Einzahl.", ("ры́бка", "das Fischlein", "Nach две steht ры́бки."), ("ры́бок", "von Fischlein", "ры́бок erst ab пять.")),
        _l("пять …", "fünf Fischlein", "ры́бок", "Ab 5: Genitiv Mehrzahl (mit Fülllaut о).", ("ры́бки", "die Fischlein", "ры́бки nach 2, 3, 4."), ("ры́бка", "das Fischlein", "Nach пять steht ры́бок.")),
        _l("три …", "drei Garnelen", "креве́тки", "3: Genitiv Einzahl.", ("креве́ток", "von Garnelen", "креве́ток erst ab пять."), ("креве́тка", "die Garnele", "Nach три steht креве́тки.")),
        _l("шесть …", "sechs Schnecken", "ули́ток", "Ab 5: Genitiv Mehrzahl.", ("ули́тки", "die Schnecken", "ули́тки nach 2–4."), ("ули́тка", "die Schnecke", "Nach шесть steht ули́ток.")),
        _l("два …", "zwei Welse", "сома́", "2: Genitiv Einzahl: сом → сома́.", ("сомо́в", "von Welsen", "сомо́в erst ab пять."), ("сом", "der Wels", "Nach два steht сома́.")),
        _l("два́дцать пять …", "25 Grad", "гра́дусов", "25 endet auf пять: Genitiv Mehrzahl.", ("гра́дуса", "Grad (nach 2–4)", "Die letzte Ziffer 5 verlangt den Genitiv Mehrzahl."), ("гра́дус", "der Grad", "Nach 1 (21, 31) stünde гра́дус.")),
    ]),
    dict(id="zapusk", titel="Aquarium einrichten", zeichen="🧩", art="bauen", runde=7,
         regel="<p>Reihenfolge: <b>снача́ла</b> (zuerst), <b>пото́м</b> (dann), <b>зате́м</b> (danach). Befehlsform in der Höflichkeit: <b>насы́пьте, посади́те, нале́йте</b>.</p>", aufgaben=[
        dict(ru="Снача́ла насы́пьте гра́вий.", de="Zuerst schütten Sie Kies hinein.", dazu=["пото́м"], auch=["Гра́вий насы́пьте снача́ла."], erkl="гра́вий – Akkusativ, denn was?"),
        dict(ru="Пото́м посади́те расте́ния.", de="Dann pflanzen Sie die Pflanzen.", dazu=["ры́бки"], auch=["Расте́ния посади́те пото́м."], erkl="расте́ния – Akkusativ Mehrzahl."),
        dict(ru="Зате́м нале́йте во́ду.", de="Danach gießen Sie Wasser ein.", dazu=["вода́"], auch=["Во́ду нале́йте зате́м."], erkl="во́ду – Akkusativ, denn was? вода́ → во́ду."),
        dict(ru="Тепе́рь включи́те фильтр.", de="Jetzt schalten Sie den Filter ein.", dazu=["фи́льтром"], auch=["Фильтр включи́те тепе́рь."], erkl="фильтр – Akkusativ; unbelebt, wie Nominativ."),
        dict(ru="Жди́те три неде́ли.", de="Warten Sie drei Wochen.", dazu=["неде́ль"], auch=["Три неде́ли жди́те."], erkl="три неде́ли – Genitiv Einzahl nach три."),
        dict(ru="Пото́м купи́те пять ры́бок.", de="Dann kaufen Sie fünf Fischlein.", dazu=["ры́бки"], auch=["Купи́те пото́м пять ры́бок."], erkl="пять ры́бок – Genitiv Mehrzahl."),
        dict(ru="Корми́те ры́бок раз в день.", de="Füttern Sie die Fische einmal am Tag.", dazu=["ры́бки"], auch=["Раз в день корми́те ры́бок."], erkl="ры́бок – Akkusativ Mehrzahl, denn wen? Lebewesen."),
    ]),
]
