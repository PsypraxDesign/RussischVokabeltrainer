"""Buchhandlung „Кот учёный“ (кни́жный магази́н) im GUM. Grammatik: о чём? (Präpositiv), Ordnungszahlen (на второ́й по́лке), wo? und wohin?.
Raum: werkzeuge/haus_blender/knizhny.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py knizhny
Laden, Personen und Titel der Bücher sind erfunden. Belegte Angaben: Puschkins „Евге́ний Оне́гин“ ist ein Roman in Versen; die Zeilen „У лукомо́рья дуб зелёный …“
stammen aus dem Vorspann von „Русла́н и Людми́ла“ (gemeinfrei); Tschechow war Arzt und Schriftsteller."""
from math import pi

ZIMMER = dict(titel=("Кни́жный магази́н", "Die Buchhandlung"), praep="в", hin=("Я иду́ в кни́жный магази́н.", "Ich gehe in die Buchhandlung."),
              laden="Die Verkäuferin rückt die Bücher gerade …", farbe="#5a2830", nebenan=[],
              hinweis="Du bist in der Buchhandlung „Кот учёный“: Regale mit Leiter, Neuheitentisch, Kinderecke, Kasse, Lesesessel und eine Katze im Schaufenster. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("kniga", "кни́га", "das Buch", "f", "Э́та кни́га о́чень интере́сная.", "Dieses Buch ist sehr interessant.", "кни́га – Nominativ: Subjekt. Weibliche Wörter enden meist auf -а."),
    ("roman", "рома́н", "der Roman", "m", "Я чита́ю рома́н о любви́.", "Ich lese einen Roman über die Liebe.", "рома́н – Akkusativ, denn was lese ich? Männlich und unbelebt: wie im Nominativ. о любви́ – Präpositiv nach о (любо́вь → любви́)."),
    ("stikhi", "стихи́", "die Gedichte, Verse", "pl", "Ба́бушка лю́бит стихи́.", "Oma liebt Gedichte.", "стихи́ – Akkusativ Mehrzahl, denn was liebt sie? Unbelebt: wie im Nominativ."),
    ("slovar", "слова́рь", "das Wörterbuch", "m", "Посмотри́ э́то сло́во в словаре́.", "Schlag dieses Wort im Wörterbuch nach.", "в словаре́ – Präpositiv, denn wo? Die Betonung springt auf die Endung: слова́рь → в словаре́."),
    ("uchebnik", "уче́бник", "das Lehrbuch", "m", "У меня́ но́вый уче́бник ру́сского языка́.", "Ich habe ein neues Russischlehrbuch.", "уче́бник – Nominativ nach у меня́. ру́сского языка́ – Genitiv, denn wessen Lehrbuch?"),
    ("detskaya_kniga", "де́тская кни́га", "das Kinderbuch", "f", "Ми́ша чита́ет де́тскую кни́гу.", "Mischa liest ein Kinderbuch.", "де́тскую кни́гу – Akkusativ, denn was liest er? Weiblich: -ая → -ую, -а → -у."),
    ("zhurnal", "журна́л", "die Zeitschrift", "m", "Па́па покупа́ет журна́л о приро́де.", "Papa kauft eine Zeitschrift über die Natur.", "журна́л – Akkusativ, denn was kauft er? Männlich, unbelebt: unverändert."),
    ("otkrytka", "откры́тка", "die Postkarte", "f", "Я посыла́ю откры́тку дру́гу.", "Ich schicke einem Freund eine Postkarte.", "откры́тку – Akkusativ, denn was? дру́гу – Dativ, denn wem?"),
    ("karta", "ка́рта", "die Landkarte", "f", "На стене́ виси́т ка́рта Росси́и.", "An der Wand hängt eine Karte Russlands.", "ка́рта Росси́и – Genitiv, denn wessen Karte? Росси́я → Росси́и."),
    ("tetrad", "тетра́дь", "das Heft", "f", "Мне нужна́ тетра́дь в кле́тку.", "Ich brauche ein kariertes Heft.", "тетра́дь – weiblich, obwohl sie auf -ь endet. мне нужна́ richtet sich nach тетра́дь."),
    ("ruchka", "ру́чка", "der Kugelschreiber", "f", "Я пишу́ ру́чкой.", "Ich schreibe mit dem Kugelschreiber.", "ру́чкой – Instrumental, denn womit? Endung -а → -ой."),
    ("oblozhka", "обло́жка", "der Buchumschlag", "f", "На обло́жке нарисо́ван дом.", "Auf dem Umschlag ist ein Haus gezeichnet.", "на обло́жке – Präpositiv, denn wo? Endung -а → -е."),
    ("stranitsa", "страни́ца", "die Seite", "f", "Откро́й кни́гу на страни́це пять.", "Schlag das Buch auf Seite fünf auf.", "на страни́це – Präpositiv, denn wo? Die Zahl danach bleibt unverändert."),
    ("polka", "по́лка", "das Regalbrett", "f", "Кни́ги стоя́т на по́лке.", "Die Bücher stehen auf dem Regal.", "на по́лке – Präpositiv, denn wo? стоя́т – die Bücher „stehen“ (nicht „liegen“)."),
    ("lestnitsa", "ле́стница", "die Leiter", "f", "Продавщи́ца стои́т на ле́стнице.", "Die Verkäuferin steht auf der Leiter.", "на ле́стнице – Präpositiv, denn wo? ле́стница heißt auch „Treppe“."),
    ("kassa", "ка́сса", "die Kasse", "f", "Плати́те, пожа́луйста, в ка́ссу.", "Bitte zahlen Sie an der Kasse.", "в ка́ссу – Akkusativ, denn wohin kommt das Geld? плати́ть в ка́ссу heißt „an der Kasse zahlen“."),
    ("zakladka", "закла́дка", "das Lesezeichen", "f", "Я кладу́ закла́дку в кни́гу.", "Ich lege das Lesezeichen ins Buch.", "закла́дку – Akkusativ, denn was lege ich? в кни́гу – Akkusativ, denn wohin?"),
    ("globus", "гло́бус", "der Globus", "m", "Де́ти кру́тят гло́бус.", "Die Kinder drehen den Globus.", "гло́бус – Akkusativ, denn was drehen sie? Männlich, unbelebt: unverändert."),
]

U = [
    ("atlas", "а́тлас", "der Atlas", "m", "В а́тласе мно́го карт.", "Im Atlas sind viele Karten.", "мно́го карт – Genitiv Mehrzahl nach мно́го."),
    ("putevoditel", "путеводи́тель", "der Reiseführer (Buch)", "m", "Я купи́л путеводи́тель по Москве́.", "Ich habe einen Reiseführer für Moskau gekauft.", "по Москве́ – Dativ nach по: ein Führer „durch“ Moskau."),
    ("podstavka", "подста́вка", "der Ständer", "f", "Откры́тки стоя́т на подста́вке.", "Die Postkarten stehen auf dem Ständer.", "на подста́вке – Präpositiv, denn wo?"),
    ("stol", "стол", "der Tisch", "m", "Но́вые кни́ги лежа́т на столе́.", "Die neuen Bücher liegen auf dem Tisch.", "на столе́ – Präpositiv, denn wo? Die Betonung springt auf die Endung."),
    ("prilavok", "прила́вок", "der Ladentisch", "m", "Продавщи́ца стои́т за прила́вком.", "Die Verkäuferin steht hinter dem Ladentisch.", "за прила́вком – Instrumental, denn за bei „wo?“; das о fällt aus."),
    ("paket", "паке́т", "die Tüte", "m", "Вам ну́жен паке́т?", "Brauchen Sie eine Tüte?", "вам ну́жен паке́т – wörtlich „Ihnen ist eine Tüte nötig“."),
    ("penal", "пена́л", "das Federmäppchen", "m", "В пена́ле лежа́т карандаши́.", "Im Federmäppchen liegen Bleistifte.", "в пена́ле – Präpositiv, denn wo?"),
    ("kraski", "кра́ски", "die Farben (Malkasten)", "pl", "Ма́ша рису́ет кра́сками.", "Mascha malt mit Farben.", "кра́сками – Instrumental Mehrzahl, denn womit? Endung -ами."),
    ("lineyka", "лине́йка", "das Lineal", "f", "Я черчу́ лине́йкой.", "Ich zeichne mit dem Lineal.", "лине́йкой – Instrumental, denn womit?"),
    ("lastik", "ла́стик", "der Radiergummi", "m", "Да́йте, пожа́луйста, ла́стик.", "Geben Sie mir bitte einen Radiergummi.", "ла́стик – Akkusativ, denn was? Unbelebt: wie im Nominativ."),
    ("karandash", "каранда́ш", "der Bleistift", "m", "У меня́ нет карандаша́.", "Ich habe keinen Bleistift.", "нет карандаша́ – Genitiv nach нет; die Betonung springt auf die Endung."),
    ("tablichka", "табли́чка", "das Schild", "f", "На табли́чке напи́сано «Ка́сса».", "Auf dem Schild steht „Kasse“.", "на табли́чке – Präpositiv, denn wo?"),
    ("portret", "портре́т", "das Porträt", "m", "На стене́ виси́т портре́т Пу́шкина.", "An der Wand hängt ein Porträt Puschkins.", "портре́т Пу́шкина – Genitiv, denn wessen Porträt?"),
    ("plakat", "плака́т", "das Plakat", "m", "На плака́те напи́сано: «Чита́й!»", "Auf dem Plakat steht: „Lies!“", "на плака́те – Präpositiv, denn wo?"),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают де́вять.", "Die Uhr zeigt neun.", "часы́ – immer Mehrzahl, auch wenn es nur eine Uhr ist."),
    ("kalendar", "календа́рь", "der Kalender", "m", "На календаре́ дека́брь.", "Auf dem Kalender ist Dezember.", "на календаре́ – Präpositiv, denn wo? Endung -ь → -е́."),
    ("korzina", "корзи́на", "der Korb", "f", "Возьми́те корзи́ну для книг.", "Nehmen Sie einen Korb für die Bücher.", "для книг – Genitiv Mehrzahl nach для."),
    ("ognetushitel", "огнетуши́тель", "der Feuerlöscher", "m", "Огнетуши́тель стои́т у две́ри.", "Der Feuerlöscher steht an der Tür.", "у две́ри – Genitiv nach у."),
    ("tsvetok", "цвето́к", "die Topfblume", "m", "Цвето́к стои́т на окне́.", "Die Topfblume steht am Fenster.", "Mehrzahl: цветы́."),
    ("nina", "продавщи́ца", "die Verkäuferin", "f", "Продавщи́ца помога́ет покупа́телю.", "Die Verkäuferin hilft dem Kunden.", "покупа́телю – Dativ, denn wem hilft sie? помога́ть verlangt den Dativ."),
    ("misha", "ма́льчик", "der Junge", "m", "Ма́льчик чита́ет у по́лки.", "Der Junge liest am Regal.", "у по́лки – Genitiv nach у."),
    ("kot", "кот", "der Kater", "m", "Наш кот спит на кни́гах.", "Unser Kater schläft auf den Büchern.", "на кни́гах – Präpositiv Mehrzahl, denn wo? Endung -ах."),
    ("kreslo", "кре́сло", "der Sessel", "n", "Де́душка сиди́т в кре́сле.", "Opa sitzt im Sessel.", "в кре́сле – Präpositiv, denn wo? Sächlich: -о → -е."),
    ("podushka", "поду́шка", "das Kissen", "f", "Поду́шка лежи́т в кре́сле.", "Das Kissen liegt im Sessel.", "Nominativ: Subjekt. в кре́сле – Präpositiv, denn wo?"),
    ("pled", "плед", "die Wolldecke", "m", "Накро́йся пле́дом.", "Deck dich mit der Decke zu.", "пле́дом – Instrumental, denn womit?"),
    ("torsher", "торше́р", "die Stehlampe", "m", "Торше́р све́тит на кни́гу.", "Die Stehlampe scheint auf das Buch.", "на кни́гу – Akkusativ, denn wohin scheint sie?"),
    ("stolik", "сто́лик", "das Tischchen", "m", "Ча́шка стои́т на сто́лике.", "Die Tasse steht auf dem Tischchen.", "на сто́лике – Präpositiv, denn wo?"),
    ("chashka", "ча́шка", "die Tasse", "f", "В ча́шке чай.", "In der Tasse ist Tee.", "в ча́шке – Präpositiv, denn wo?"),
    ("ochki", "очки́", "die Brille", "pl", "Где мои́ очки́?", "Wo ist meine Brille?", "очки́ – immer Mehrzahl."),
    ("stul", "стул", "der Stuhl", "m", "Ма́льчик сиди́т на сту́ле.", "Der Junge sitzt auf dem Stuhl.", "на сту́ле – Präpositiv, denn wo? Mehrzahl: сту́лья."),
    ("kovyor", "ковёр", "der Teppich", "m", "Де́ти игра́ют на ковре́.", "Die Kinder spielen auf dem Teppich.", "на ковре́ – Präpositiv; das ё fällt aus."),
    ("mishka", "плю́шевый ми́шка", "der Plüschbär", "m", "Ми́шка сиди́т на ковре́.", "Der Bär sitzt auf dem Teppich.", "ми́шка – männlich, obwohl es auf -а endet: плю́шевый ми́шка."),
    ("vitrina", "витри́на", "das Schaufenster (Auslage)", "f", "В витри́не стоя́т кни́ги.", "Im Schaufenster stehen Bücher.", "в витри́не – Präpositiv, denn wo?"),
    ("okno", "окно́", "das Fenster", "n", "За окно́м Кра́сная пло́щадь.", "Vor dem Fenster liegt der Rote Platz.", "за окно́м – Instrumental: за (hinter/draußen) bei „wo?“."),
    ("podokonnik", "подоко́нник", "das Fensterbrett", "m", "Не сади́тесь на подоко́нник.", "Setzen Sie sich nicht aufs Fensterbrett.", "на подоко́нник – Akkusativ, denn wohin?"),
    ("dver", "дверь", "die Tür", "f", "Закро́йте, пожа́луйста, дверь.", "Schließen Sie bitte die Tür.", "дверь – weiblich, obwohl sie auf -ь endet. Akkusativ wie Nominativ."),
    ("pol", "пол", "der Fußboden", "m", "Кни́га упа́ла на пол.", "Das Buch ist auf den Boden gefallen.", "на пол – Akkusativ, denn wohin?"),
    ("potolok", "потоло́к", "die Decke (Zimmer)", "m", "Ла́мпы вися́т под потолко́м.", "Die Lampen hängen unter der Decke.", "под потолко́м – Instrumental nach под; das о fällt aus."),
    ("stena", "стена́", "die Wand", "f", "Портре́ты вися́т на стене́.", "Die Porträts hängen an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Вдоль пли́нтуса лежи́т про́вод.", "Entlang der Fußleiste liegt ein Kabel.", "вдоль пли́нтуса – Genitiv nach вдоль."),
    ("lyustra", "лю́стра", "die Deckenlampe", "f", "Лю́стра све́тит я́рко.", "Die Deckenlampe leuchtet hell.", "Nominativ: Subjekt."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist neben der Tür.", "у две́ри – Genitiv nach у."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка в стене́.", "Die Steckdose ist in der Wand.", "в стене́ – Präpositiv, denn wo?"),
]

RAUM = dict(
    start=dict(x=4.7, z=-0.95, dreh=0.12, neig=-0.1),
    orte=[dict(ru="Весь магази́н", de="ganzer Laden"),
          dict(ru="По́лки", de="Regale mit Leiter", x=2.9, z=-3.9, dreh=0, neig=-0.05),
          dict(ru="Нови́нки", de="Tisch mit den Neuheiten", x=3.85, z=-1.6, dreh=0, neig=-0.35),
          dict(ru="Де́тский уголо́к", de="Kinderecke", x=2.6, z=-3.9, dreh=pi / 2, neig=-0.3),
          dict(ru="Ка́сса", de="Kasse und Schreibwaren", x=5.0, z=-3.0, dreh=-pi / 2, neig=-0.15),
          dict(ru="Кре́сло", de="Lesesessel", x=2.3, z=-1.8, dreh=pi / 2, neig=-0.2),
          dict(ru="Витри́на", de="Schaufenster", x=2.8, z=-2.0, dreh=pi, neig=-0.25)],
    spiegel=[4.2, 1.5, -2.0],
    figuren=dict(
        nina=dict(name="Ни́на Петро́вна", stimme="weiblich", frau=True, haar="#8a6a4a", oben="#3f5a4a", hose="#33302e", x=7.55, z=-3.0, ry=-pi / 2),
        misha=dict(name="Ми́ша", stimme="maennlich", haar="#c98a3a", oben="#c8502f", hose="#3a4a6a", gross=0.76, x=2.5, z=-4.7, ry=pi),
        lena=dict(name="Ле́на", stimme="weiblich", frau=True, haar="#3a2a20", oben="#c96a78", hose="#3a4a5a", x=5.4, z=-3.0, ry=pi / 2, weg=True),
        pyotr=dict(name="Пётр Ильи́ч", stimme="maennlich", haar="#c8c4bc", oben="#6a5a4a", hose="#444048", x=0.82, z=-1.65, ry=pi / 2, sitzt=True, beine=True, podest=0.06, weg=True)),
)

GESCHICHTEN = [
    dict(id="podarok", ru="Пода́рок для ба́бушки", de="Ein Geschenk für Oma", zeichen="🎁", thema="о чём? (Präpositiv)",
         szenen=[
             dict(ru="За́втра у ба́бушки день рожде́ния.", de="Morgen hat Oma Geburtstag.", blick="kalendar", licht="morgen", figuren=dict(misha=dict(weg=True), lena=dict(x=5.9, z=-1.0, ry=pi, weg=False))),
             dict(ru="Ле́на идёт в кни́жный магази́н.", de="Lena geht in die Buchhandlung.", blick="dver"),
             dict(ru="Здра́вствуйте! Я ищу́ пода́рок для ба́бушки.", de="Guten Tag! Ich suche ein Geschenk für meine Oma.", wer="lena", figuren=dict(lena=dict(x=5.6, z=-3.0, ry=pi / 2, weg=False))),
             dict(ru="А что она́ лю́бит чита́ть?", de="Und was liest sie gern?", wer="nina"),
             dict(ru="Она́ лю́бит чита́ть о приро́де и о ко́шках.", de="Sie liest gern über die Natur und über Katzen.", wer="lena"),
             dict(ru="У нас есть кни́га о ко́шках. Вон она́, в витри́не.", de="Wir haben ein Buch über Katzen. Dort ist es, im Schaufenster.", wer="nina", blick="vitrina"),
             dict(ru="Ле́на смо́трит на кни́ги на столе́.", de="Lena schaut sich die Bücher auf dem Tisch an.", blick="stol", figuren=dict(lena=dict(x=3.9, z=-1.75, ry=pi, weg=False))),
             dict(ru="А о чём кни́га с до́миком на обло́жке?", de="Und wovon handelt das Buch mit dem Häuschen auf dem Umschlag?", wer="lena", blick="oblozhka"),
             dict(ru="Э́то рома́н о любви́ и о ста́ром до́ме у реки́.", de="Das ist ein Roman über die Liebe und über ein altes Haus am Fluss.", wer="nina", blick="oblozhka"),
             dict(ru="Ле́на до́лго ду́мает и берёт кни́гу о ко́шках.", de="Lena überlegt lange und nimmt das Buch über Katzen.", blick="vitrina", ort=dict(x=2.9, z=-2.05, dreh=-2.5, neig=-0.12), figuren=dict(lena=dict(x=3.9, z=-1.0, ry=pi, weg=False))),
             dict(ru="У ка́ссы она́ берёт ещё и закла́дку.", de="An der Kasse nimmt sie auch noch ein Lesezeichen.", blick="zakladka", ort=dict(x=5.0, z=-4.6, dreh=-2.5, neig=-0.12), figuren=dict(lena=dict(x=5.6, z=-2.6, ry=pi / 2, weg=False))),
             dict(ru="Заверну́ть в пода́рочную бума́гу?", de="Soll ich es in Geschenkpapier einpacken?", wer="nina", blick="kassa", ort=dict(x=5.0, z=-4.6, dreh=-2.5, neig=-0.12)),
             dict(ru="Да, пожа́луйста! Спаси́бо!", de="Ja, bitte! Danke!", wer="lena"),
             dict(ru="Вдруг наш кот пры́гает и сади́тся пря́мо на пода́рок.", de="Plötzlich springt unser Kater und setzt sich mitten auf das Geschenk.", blick="kot"),
             dict(ru="Ви́дите? Он то́же лю́бит кни́ги о ко́шках!", de="Sehen Sie? Er mag auch Bücher über Katzen!", wer="nina", blick="kot"),
         ],
         fragen=[
             ("Для кого́ пода́рок?", "Für wen ist das Geschenk?", ("Пода́рок для ба́бушки.", "Das Geschenk ist für die Oma."),
              [("Пода́рок для ма́мы.", "Das Geschenk ist für die Mutter.", "Lies den ersten Satz: Wer hat morgen Geburtstag?"), ("Пода́рок для учи́тельницы.", "Das Geschenk ist für die Lehrerin.", "Eine Lehrerin kommt in der Geschichte nicht vor.")]),
             ("О чём лю́бит чита́ть ба́бушка?", "Worüber liest Oma gern?", ("О приро́де и о ко́шках.", "Über Natur und Katzen."),
              [("О спо́рте и о маши́нах.", "Über Sport und Autos.", "Lena sagt etwas anderes. Lies den fünften Satz."), ("О ко́смосе и о звёздах.", "Über den Weltraum und die Sterne.", "Davon spricht in der Geschichte niemand.")]),
             ("О чём рома́н?", "Wovon handelt der Roman?", ("О любви́ и о ста́ром до́ме.", "Von der Liebe und einem alten Haus."),
              [("О ко́шках и о соба́ках.", "Von Katzen und Hunden.", "Das Buch über Katzen ist ein anderes. Der Roman hat ein Häuschen auf dem Umschlag."), ("О шко́ле и об уро́ках.", "Von Schule und Unterricht.", "Von der Schule ist hier keine Rede.")]),
             ("Кто сади́тся на пода́рок?", "Wer setzt sich auf das Geschenk?", ("Сади́тся кот.", "Der Kater setzt sich darauf."),
              [("Сади́тся Ни́на Петро́вна.", "Nina Petrowna setzt sich darauf.", "Die Verkäuferin lacht nur. Lies den vorletzten Satz."), ("Сади́тся ба́бушка.", "Oma setzt sich darauf.", "Die Oma ist gar nicht im Laden.")]),
         ], ordnen=[1, 3, 5, 9, 14]),
    dict(id="poet", ru="Поэ́т на по́лке", de="Der Dichter im Regal", zeichen="🪶", thema="Dichter und Bücher: был + Instrumental",
         szenen=[
             dict(ru="Ми́ша стои́т у по́лок и чита́ет фами́лии.", de="Mischa steht an den Regalen und liest die Namen.", blick="polka", ort=dict(x=1.9, z=-2.6, dreh=-0.2, neig=-0.05), licht=None, figuren=dict(misha=dict(x=2.5, z=-4.7, ry=pi, weg=False), nina=dict(x=3.9, z=-4.5, ry=pi))),
             dict(ru="Мне нужны́ стихи́ Пу́шкина для шко́лы.", de="Ich brauche Gedichte von Puschkin für die Schule.", wer="misha", blick="stikhi"),
             dict(ru="Пу́шкин – вели́кий ру́сский поэ́т.", de="Puschkin ist ein großer russischer Dichter.", wer="nina", blick="portret", ort=dict(x=1.9, z=-2.45, dreh=pi / 2, neig=0.05, zeige=[0.0, 1.37, -3.28, 0.04, 1.99, -2.76])),
             dict(ru="Он написа́л рома́н в стиха́х «Евге́ний Оне́гин».", de="Er hat den Versroman „Eugen Onegin“ geschrieben.", wer="nina", blick="portret", ort=dict(x=1.9, z=-2.45, dreh=pi / 2, neig=0.05, zeige=[0.0, 1.37, -3.28, 0.04, 1.99, -2.76])),
             dict(ru="А кто э́то, в очка́х?", de="Und wer ist das, mit der Brille?", wer="misha", blick="portret", ort=dict(x=1.9, z=-2.45, dreh=pi / 2, neig=0.05, zeige=[0.0, 1.37, -2.71, 0.04, 1.99, -2.19]), figuren=dict(misha=dict(x=1.6, z=-2.5, ry=-pi / 2, weg=False), nina=dict(x=1.8, z=-3.2, ry=-pi / 2))),
             dict(ru="Э́то Че́хов. Он был врачо́м и писа́телем.", de="Das ist Tschechow. Er war Arzt und Schriftsteller.", wer="nina", blick="portret", ort=dict(x=1.9, z=-2.45, dreh=pi / 2, neig=0.05, zeige=[0.0, 1.37, -2.71, 0.04, 1.99, -2.19])),
             dict(ru="А э́то А́нна Ахма́това. Она́ писа́ла стихи́.", de="Und das ist Anna Achmatowa. Sie hat Gedichte geschrieben.", wer="nina", blick="portret", ort=dict(x=1.9, z=-2.45, dreh=pi / 2, neig=0.05, zeige=[0.0, 1.37, -2.14, 0.04, 1.99, -1.62])),
             dict(ru="Ми́ша открыва́ет кни́гу на страни́це со́рок четы́ре.", de="Mischa schlägt das Buch auf Seite vierundvierzig auf.", blick="stranitsa", figuren=dict(misha=dict(x=2.45, z=-2.1, ry=pi, weg=False), nina=dict(x=3.2, z=-2.0, ry=-2.4))),
             dict(ru="«У лукомо́рья дуб зелёный, Злата́я цепь на ду́бе том…»", de="„Eine grüne Eiche steht an der Meeresbucht, eine goldene Kette hängt an dieser Eiche …“", wer="misha", blick="stranitsa"),
             dict(ru="«И днём и но́чью кот учёный Всё хо́дит по цепи́ круго́м».", de="„Und Tag und Nacht geht ein gelehrter Kater an der Kette rundherum.“", wer="misha", blick="stranitsa"),
             dict(ru="Учёный кот? Как наш!", de="Ein gelehrter Kater? Wie unserer!", wer="misha", blick="kot"),
             dict(ru="Да, наш кот то́же о́чень учёный. Он спит на кни́гах.", de="Ja, unser Kater ist auch sehr gelehrt. Er schläft auf den Büchern.", wer="nina", blick="kot"),
         ],
         fragen=[
             ("Что и́щет Ми́ша?", "Was sucht Mischa?", ("Он и́щет стихи́ Пу́шкина.", "Er sucht Gedichte von Puschkin."),
              [("Он и́щет расска́зы Че́хова.", "Er sucht Erzählungen von Tschechow.", "Nach Tschechow fragt Mischa erst später, beim Porträt. Lies den zweiten Satz."), ("Он и́щет слова́рь.", "Er sucht ein Wörterbuch.", "Ein Wörterbuch braucht Mischa hier nicht.")]),
             ("Кем был Че́хов?", "Was war Tschechow?", ("Он был врачо́м и писа́телем.", "Er war Arzt und Schriftsteller."),
              [("Он был учи́телем и худо́жником.", "Er war Lehrer und Maler.", "Lies den sechsten Satz: Nina Petrowna sagt etwas anderes."), ("Он был поэ́том и солда́том.", "Er war Dichter und Soldat.", "Lies den sechsten Satz. Tschechow hatte mit Medizin zu tun.")]),
             ("Что написа́л Пу́шкин?", "Was hat Puschkin geschrieben?", ("Он написа́л «Евге́ния Оне́гина».", "Er hat „Eugen Onegin“ geschrieben."),
              [("Он написа́л «Вишнёвый сад».", "Er hat den „Kirschgarten“ geschrieben.", "Den „Kirschgarten“ hat Tschechow geschrieben."), ("Он написа́л «Войну́ и мир».", "Er hat „Krieg und Frieden“ geschrieben.", "„Krieg und Frieden“ ist von Tolstoi.")]),
             ("Кто хо́дит по цепи́?", "Wer geht an der Kette?", ("По цепи́ хо́дит кот.", "An der Kette geht der Kater."),
              [("По цепи́ хо́дит пёс.", "An der Kette geht ein Hund.", "Im Gedicht ist es kein Hund. Lies den zehnten Satz."), ("По цепи́ хо́дит Ми́ша.", "Mischa geht an der Kette.", "Mischa liest das Gedicht nur vor.")]),
         ], ordnen=[1, 4, 6, 8, 11]),
    dict(id="zakladka_ist", ru="Забы́тая закла́дка", de="Das vergessene Lesezeichen", zeichen="🔖", thema="где? – in welchem Buch, auf welcher Seite?",
         szenen=[
             dict(ru="Пётр Ильи́ч ка́ждый день чита́ет здесь в кре́сле.", de="Pjotr Iljitsch liest hier jeden Tag im Sessel.", blick="kreslo", licht="abend", figuren=dict(pyotr=dict(weg=False), misha=dict(weg=True), nina=dict(x=2.0, z=-2.3, ry=-1.0))),
             dict(ru="Вчера́ он забы́л свою́ закла́дку в како́й-то кни́ге.", de="Gestern hat er sein Lesezeichen in irgendeinem Buch vergessen.", blick="zakladka"),
             dict(ru="Ни́на Петро́вна, беда́! Где моя́ закла́дка?", de="Nina Petrowna, ein Unglück! Wo ist mein Lesezeichen?", wer="pyotr"),
             dict(ru="А в како́й кни́ге вы вчера́ чита́ли?", de="In welchem Buch haben Sie denn gestern gelesen?", wer="nina"),
             dict(ru="Не по́мню. В како́й-то си́ней…", de="Ich weiß nicht mehr. In irgendeinem blauen …", wer="pyotr"),
             dict(ru="Ни́на идёт к по́лке и берёт си́ние кни́ги.", de="Nina geht zum Regal und nimmt die blauen Bücher.", blick="polka", ort=dict(x=3.2, z=-2.15, dreh=-0.4, neig=-0.05), figuren=dict(nina=dict(x=4.2, z=-4.6, ry=pi))),
             dict(ru="В пе́рвой кни́ге закла́дки нет. Во второ́й то́же нет.", de="Im ersten Buch ist kein Lesezeichen. Im zweiten auch nicht.", blick="stikhi"),
             dict(ru="Мо́жет быть, она́ в словаре́?", de="Vielleicht ist es im Wörterbuch?", wer="pyotr", blick="slovar"),
             dict(ru="В словаре́ на со́рок пя́той страни́це лежи́т фотогра́фия.", de="Im Wörterbuch liegt auf der fünfundvierzigsten Seite ein Foto.", blick="slovar"),
             dict(ru="Вот она́! Моя́ закла́дка – э́то фо́то жены́ на Байка́ле.", de="Da ist es! Mein Lesezeichen ist ein Foto meiner Frau am Baikalsee.", wer="pyotr", figuren=dict(pyotr=dict(x=4.2, z=-3.9, ry=pi, sitzt=False, podest=0, weg=False), nina=dict(x=4.6, z=-4.4, ry=-0.6))),
             dict(ru="Краси́вое ме́сто! А где ва́ша жена́ сейча́с?", de="Ein schöner Ort! Und wo ist Ihre Frau jetzt?", wer="nina", blick="karta"),
             dict(ru="До́ма, печёт пирожки́. Ой, мне пора́!", de="Zu Hause, sie bäckt Piroggen. Oh, ich muss los!", wer="pyotr", blick="chasy"),
             dict(ru="Он бежи́т домо́й. А фотогра́фия оста́лась лежа́ть на столе́!", de="Er läuft nach Hause. Und das Foto ist auf dem Tisch liegen geblieben!", blick="stol", figuren=dict(pyotr=dict(x=6.1, z=-0.9, ry=0.0, sitzt=False, podest=0, weg=False))),
         ],
         fragen=[
             ("Что забы́л Пётр Ильи́ч вчера́?", "Was hat Pjotr Iljitsch gestern vergessen?", ("Он забы́л закла́дку.", "Er hat das Lesezeichen vergessen."),
              [("Он забы́л очки́.", "Er hat die Brille vergessen.", "Lies den zweiten Satz."), ("Он забы́л пирожки́.", "Er hat die Piroggen vergessen.", "Die Piroggen bäckt seine Frau zu Hause.")]),
             ("Где лежи́т фотогра́фия?", "Wo liegt das Foto (als Nina es findet)?", ("В словаре́.", "Im Wörterbuch."),
              [("В рома́не.", "Im Roman.", "Lies den neunten Satz."), ("Под кре́слом.", "Unter dem Sessel.", "Unter dem Sessel sucht in der Geschichte niemand.")]),
             ("Кто на фотогра́фии?", "Wer ist auf dem Foto?", ("Жена́ на Байка́ле.", "Die Ehefrau am Baikalsee."),
              [("Кот на окне́.", "Der Kater am Fenster.", "Lies den zehnten Satz."), ("Ни́на в магази́не.", "Nina im Laden.", "Nina sucht das Foto, sie ist nicht darauf.")]),
             ("Почему́ Пётр Ильи́ч бежи́т домо́й?", "Warum läuft Pjotr Iljitsch nach Hause?", ("Жена́ ждёт с пирожка́ми.", "Seine Frau wartet mit Piroggen."),
              [("Магази́н уже́ закры́т.", "Der Laden ist schon geschlossen.", "Vom Ladenschluss ist nicht die Rede. Lies den zwölften Satz."), ("Он идёт на Байка́л.", "Er geht an den Baikalsee.", "Der Baikalsee ist sehr weit. Er ist nur auf dem Foto.")]),
         ], ordnen=[1, 3, 7, 9, 13]),
]

AUFTRAG = dict(stufe="Im Laden helfen", titel="По́мощь в магази́не", text="Nina Petrowna hat viel zu tun. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Покажи́, где стоя́т стихи́.", de="Zeig, wo die Gedichte stehen.", ziel="stikhi", hinweis="Schmale Bücher im mittleren Regal, mit dem Umschlag nach vorn.", danach=("Спаси́бо! Вот они́.", "Danke! Da sind sie."), falsch=dict(roman="Das ist ein Roman. Gesucht sind Gedichte (стихи́).", slovar="Das ist das Wörterbuch. Gesucht sind Gedichte.")),
    dict(ru="Найди́ слова́рь. Покупа́тель не зна́ет э́то сло́во.", de="Finde das Wörterbuch. Der Kunde kennt dieses Wort nicht.", ziel="slovar", hinweis="Ein dickes blaues Buch im rechten Regal.", danach=("Вот спаси́бо!", "Na, vielen Dank!"), falsch=dict(uchebnik="Das ist ein Lehrbuch. Ein Wörterbuch ist zum Nachschlagen von Wörtern.")),
    dict(ru="Принеси́ уче́бник для шко́лы.", de="Bring ein Lehrbuch für die Schule.", ziel="uchebnik", hinweis="Auf dem Neuheitentisch oder im rechten Regal.", danach=("Шко́льник бу́дет рад… и́ли нет.", "Der Schüler wird sich freuen … oder auch nicht."), falsch=dict(slovar="Das ist das Wörterbuch. Gesucht ist ein Lehrbuch.", detskaya_kniga="Das ist ein Kinderbuch zum Vergnügen, kein Lehrbuch.")),
    dict(ru="Где де́тские кни́ги? Покажи́ де́вочке.", de="Wo sind die Kinderbücher? Zeig sie dem Mädchen.", ziel="detskaya_kniga", hinweis="Links, in der Kinderecke auf dem weißen Regal.", danach=("Де́вочка о́чень ра́да.", "Das Mädchen freut sich sehr."), falsch=dict(kniga="Das ist ein Buch für Erwachsene. Die Kinderbücher stehen in der Kinderecke.")),
    dict(ru="Поста́вь кни́гу на по́лку.", de="Stell das Buch ins Regal.", ziel="polka", hinweis="на по́лку – Akkusativ, denn wohin? Tippe ein Regalbrett an.", danach=("Кни́га на ме́сте.", "Das Buch steht an seinem Platz."), falsch=dict(stol="Das ist der Tisch: Da würde man das Buch hinlegen (на стол), nicht ins Regal stellen.")),
    dict(ru="Кни́га наверху́. Мне нужна́ ле́стница!", de="Das Buch ist oben. Ich brauche die Leiter!", ziel="lestnitsa", hinweis="Sie lehnt am großen Regal.", danach=("Осторо́жно, не упади́!", "Vorsicht, fall nicht!"), falsch=dict(stul="Ein Kinderstuhl ist dafür viel zu niedrig. Gesucht ist die Leiter.")),
    dict(ru="Тури́ст хо́чет откры́тку.", de="Ein Tourist möchte eine Postkarte.", ziel="otkrytka", hinweis="Am Drehständer neben der Kasse.", danach=("Откры́тка из Москвы́!", "Eine Postkarte aus Moskau!"), falsch=dict(karta="Das ist eine Landkarte: ка́рта. Die Postkarte heißt откры́тка.")),
    dict(ru="Пробе́й кни́гу на ка́ссе.", de="Kassiere das Buch an der Kasse.", ziel="kassa", hinweis="Sie steht auf dem Ladentisch.", danach=("Чек гото́в.", "Der Bon ist fertig."), falsch=dict(prilavok="Das ist der Ladentisch. Gesucht ist das Gerät darauf: die Kasse.")),
    dict(ru="Где ка́рта Росси́и?", de="Wo ist die Karte Russlands?", ziel="karta", hinweis="Sie hängt an der Wand rechts hinten.", danach=("Ви́дишь Байка́л?", "Siehst du den Baikalsee?"), falsch=dict(globus="Das ist der Globus: Auf ihm ist die ganze Welt. Gesucht ist die Karte an der Wand.", otkrytka="Das ist eine Postkarte, keine Landkarte.")),
    dict(ru="Дай мне, пожа́луйста, тетра́дь.", de="Gib mir bitte ein Heft.", ziel="tetrad", hinweis="Im Schreibwarenregal hinter der Kasse.", danach=("Тетра́дь в кле́тку – отли́чно.", "Ein kariertes Heft – prima."), falsch=dict(kniga="Ein Buch ist schon bedruckt. Gesucht ist ein leeres Heft.")),
    dict(ru="Чем подписа́ть чек? Мне нужна́ ру́чка.", de="Womit soll ich den Beleg unterschreiben? Ich brauche einen Kugelschreiber.", ziel="ruchka", hinweis="Kugelschreiber stehen im Becher auf dem Ladentisch.", danach=("Гото́во, спаси́бо.", "Fertig, danke."), falsch=dict(karandash="Das ist ein Bleistift. Unterschreiben sollte man mit dem Kugelschreiber.")),
    dict(ru="Откро́й кни́гу на страни́це со́рок четы́ре.", de="Schlag das Buch auf Seite vierundvierzig auf.", ziel="stranitsa", hinweis="Das aufgeschlagene Buch liegt auf dem Pult.", danach=("«У лукомо́рья дуб зелёный…»", "„Eine grüne Eiche an der Meeresbucht …“"), falsch=dict(oblozhka="Das ist der Umschlag, also die Außenseite. Gesucht ist eine Seite im Buch.")),
    dict(ru="Положи́ закла́дку в кни́гу.", de="Leg das Lesezeichen ins Buch.", ziel="zakladka", hinweis="Bunte Streifen auf dem Neuheitentisch oder an der Kasse.", danach=("Тепе́рь ничего́ не потеря́ется.", "Jetzt geht nichts verloren."), falsch=dict(ruchka="Das ist ein Kugelschreiber. Gesucht ist das Lesezeichen.")),
    dict(ru="Где журна́лы о приро́де?", de="Wo sind die Zeitschriften über die Natur?", ziel="zhurnal", hinweis="Am Zeitschriftenständer neben der Tür.", danach=("Вот «Наш сад».", "Hier ist „Unser Garten“."), falsch=dict(kniga="Das ist ein Buch. Zeitschriften sind dünn und erscheinen regelmäßig.")),
    dict(ru="Покрути́ гло́бус и найди́ Москву́.", de="Dreh den Globus und finde Moskau.", ziel="globus", hinweis="Er steht rechts hinten auf dem niedrigen Regal.", danach=("Вот она́ – Москва́!", "Da ist es – Moskau!"), falsch=dict(karta="Das ist die Wandkarte. Ein Globus ist rund und lässt sich drehen.")),
])

REGEL = ("<p><b>о чём?</b> – „worüber?“. Nach <b>о</b> steht der <b>Präpositiv</b>. Meist endet er auf <b>-е</b> (приро́да → о приро́д<b>е</b>, спорт → о спо́рт<b>е</b>), "
         "bei Wörtern auf -ия und -ие auf <b>-ии</b> (Росси́я → о Росси́<b>и</b>), in der Mehrzahl auf <b>-ах/-ях</b> (ко́шки → о ко́шк<b>ах</b>).</p>"
         "<p>Vor einem Vokal а, э, о, у, и heißt es <b>об</b>: об уро́ках.</p>")
REGEL_POLKA = ("<p><b>Wo?</b> Nach <b>на</b> und <b>в</b> steht bei „wo?“ der <b>Präpositiv</b>. Die Ordnungszahl richtet sich nach dem Wort: по́лка ist weiblich → на перв<b>ой</b>, "
               "втор<b>о́й</b>, тре́ть<b>ей</b>, пя́т<b>ой</b> по́лке.</p>")


def _l(text, de, r, erkl, f1, f2, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=r, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in (f1, f2)])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="o_chyom", titel="О чём? – Wovon handelt das Buch?", zeichen="💬", art="luecke", regel=REGEL, runde=8, aufgaben=[
        _l("Э́та кни́га о …", "Dieses Buch handelt von der Natur.", "приро́де", "о приро́де – Präpositiv nach о. Endung -а → -е.", ("приро́да", "die Natur", "Das ist der Nominativ. Nach о steht der Präpositiv."), ("приро́ду", "die Natur (Akk.)", "Das ist der Akkusativ. о (über) verlangt den Präpositiv."), blick="kniga"),
        _l("Э́тот журна́л о …", "Diese Zeitschrift handelt vom Sport.", "спо́рте", "о спо́рте – Präpositiv nach о. Endung -е.", ("спорт", "der Sport", "Das ist der Nominativ. Nach о steht der Präpositiv."), ("спо́рта", "des Sports", "Das ist der Genitiv. Nach о steht der Präpositiv."), blick="zhurnal"),
        _l("Э́та кни́га о …", "Dieses Buch handelt von Katzen.", "ко́шках", "о ко́шках – Präpositiv Mehrzahl. Endung -ах.", ("ко́шки", "die Katzen", "Das ist der Nominativ. Nach о steht der Präpositiv."), ("ко́шек", "der Katzen", "Das ist der Genitiv Mehrzahl. Nach о steht der Präpositiv."), blick="kot"),
        _l("А́тлас расска́зывает о …", "Der Atlas erzählt von Russland.", "Росси́и", "о Росси́и – Präpositiv. Wörter auf -ия enden auf -ии.", ("Росси́я", "Russland", "Das ist der Nominativ. Nach о steht der Präpositiv."), ("Росси́ю", "Russland (Akk.)", "Das ist der Akkusativ. Nach о steht der Präpositiv."), blick="atlas"),
        _l("Э́то рома́н о …", "Das ist ein Roman über die Liebe.", "любви́", "о любви́ – Präpositiv von любо́вь: Das о fällt aus, Endung -и.", ("любо́вь", "die Liebe", "Das ist der Nominativ. Nach о steht der Präpositiv."), ("любо́вью", "mit Liebe", "Das ist der Instrumental. Nach о steht der Präpositiv."), blick="roman"),
        _l("Э́ти стихи́ о …", "Diese Gedichte handeln vom Meer.", "мо́ре", "о мо́ре – Präpositiv. Sächlich: мо́ре bleibt hier gleich wie im Nominativ.", ("мо́ря", "des Meeres", "Das ist der Genitiv. Nach о steht der Präpositiv."), ("мо́рем", "mit dem Meer", "Das ist der Instrumental. Nach о steht der Präpositiv."), blick="stikhi"),
        _l("Э́та де́тская кни́га о …", "Dieses Kinderbuch handelt von der Familie.", "семье́", "о семье́ – Präpositiv. семья́ → семье́.", ("семья́", "die Familie", "Das ist der Nominativ. Nach о steht der Präpositiv."), ("семью́", "die Familie (Akk.)", "Das ist der Akkusativ. Nach о steht der Präpositiv."), blick="detskaya_kniga"),
        _l("Мой уче́бник о …", "Mein Lehrbuch handelt vom Weltraum.", "ко́смосе", "о ко́смосе – Präpositiv. Endung -е.", ("ко́смос", "der Weltraum", "Das ist der Nominativ. Nach о steht der Präpositiv."), ("ко́смоса", "des Weltraums", "Das ist der Genitiv. Nach о steht der Präpositiv."), blick="uchebnik"),
        _l("Э́та ска́зка о …", "Dieses Märchen handelt von Kindern.", "де́тях", "о де́тях – Präpositiv Mehrzahl von де́ти. Endung -ях.", ("де́ти", "die Kinder", "Das ist der Nominativ. Nach о steht der Präpositiv."), ("дете́й", "der Kinder", "Das ist der Genitiv. Nach о steht der Präpositiv."), blick="detskaya_kniga"),
        _l("О чём э́тот а́льбом? – О …", "Wovon handelt dieser Bildband? – Von Tieren.", "живо́тных", "о живо́тных – Präpositiv Mehrzahl; живо́тное beugt sich wie ein Eigenschaftswort: -ых.", ("живо́тные", "die Tiere", "Das ist der Nominativ. Nach о steht der Präpositiv."), ("живо́тным", "den Tieren", "Das ist der Dativ. Nach о steht der Präpositiv."), blick="putevoditel"),
    ]),
    dict(id="polki", titel="Auf welchem Brett?", zeichen="📚", art="luecke", regel=REGEL_POLKA, runde=7, aufgaben=[
        _l("Слова́рь стои́т на … по́лке.", "Das Wörterbuch steht auf dem zweiten Brett.", "второ́й", "на второ́й по́лке – Präpositiv, weiblich: -о́й.", ("второ́е", "das zweite (sächl.)", "по́лка ist weiblich, und wo? verlangt den Präpositiv."), ("втора́я", "die zweite", "Das ist der Nominativ. на … (wo?) verlangt den Präpositiv."), blick="slovar"),
        _l("Стихи́ стоя́т на … по́лке.", "Die Gedichte stehen auf dem dritten Brett.", "тре́тьей", "на тре́тьей по́лке – тре́тий hat ein weiches ь: тре́тья → тре́тьей.", ("тре́тья", "die dritte", "Das ist der Nominativ. на … verlangt den Präpositiv."), ("тре́тью", "die dritte (Akk.)", "Das wäre „wohin?“. Die Gedichte stehen schon dort."), blick="stikhi"),
        _l("Рома́н стои́т на … по́лке.", "Der Roman steht auf dem ersten Brett.", "пе́рвой", "на пе́рвой по́лке – Präpositiv, weiblich: -ой.", ("пе́рвый", "der erste", "Das ist männlich. по́лка ist weiblich."), ("пе́рвую", "die erste (Akk.)", "Das wäre „wohin?“. Hier ist die Frage „wo?“."), blick="roman"),
        _l("Уче́бники лежа́т на … по́лке.", "Die Lehrbücher liegen auf dem fünften Brett.", "пя́той", "на пя́той по́лке – Präpositiv, weiblich: -ой.", ("пять", "fünf", "пять ist eine Anzahl. Gesucht ist die Ordnungszahl „fünfte“."), ("пя́тая", "die fünfte", "Das ist der Nominativ. на … verlangt den Präpositiv."), blick="uchebnik"),
        _l("Ка́рта виси́т на … стене́.", "Die Karte hängt an der rechten Wand.", "пра́вой", "на пра́вой стене́ – Präpositiv, weiblich: -ой.", ("пра́вая", "die rechte", "Das ist der Nominativ. на … verlangt den Präpositiv."), ("пра́вую", "die rechte (Akk.)", "Das wäre „wohin?“. Die Karte hängt schon."), blick="karta"),
        _l("Чита́йте на … страни́це.", "Lesen Sie auf der zehnten Seite.", "деся́той", "на деся́той страни́це – Präpositiv, weiblich: -ой.", ("де́сять", "zehn", "Gesucht ist die Ordnungszahl „zehnte“, nicht die Anzahl."), ("деся́тая", "die zehnte", "Das ist der Nominativ. на … verlangt den Präpositiv."), blick="stranitsa"),
        _l("Положи́ кни́гу на … по́лку.", "Leg das Buch auf das zweite Brett.", "втору́ю", "на втору́ю по́лку – Akkusativ, denn wohin? Endung -у́ю.", ("второ́й", "auf dem zweiten (wo?)", "Das ist der Präpositiv (wo?). Hier geht es um „wohin?“."), ("втора́я", "die zweite", "Das ist der Nominativ. на + wohin? verlangt den Akkusativ."), blick="polka"),
        _l("Откры́тки стоя́т на … подста́вке.", "Die Postkarten stehen auf dem vierten Ständer.", "четвёртой", "на четвёртой подста́вке – Präpositiv, weiblich: -ой.", ("четвёртый", "der vierte", "Das ist männlich. подста́вка ist weiblich."), ("четвёртую", "die vierte (Akk.)", "Das wäre „wohin?“. Hier ist die Frage „wo?“."), blick="podstavka"),
    ]),
    dict(id="bau", titel="Sätze aus der Buchhandlung", zeichen="🧩", art="bauen", runde=7,
         regel="<p>Lege den Satz aus den Wörtern. <b>Was?</b> steht im <b>Akkusativ</b>, <b>wo?</b> nach в und на im <b>Präpositiv</b>, <b>worüber?</b> nach о ebenfalls im Präpositiv.</p>", aufgaben=[
        dict(ru="Ле́на покупа́ет кни́гу о ко́шках.", de="Lena kauft ein Buch über Katzen.", dazu=["кни́га"], namen=["Ле́на"], auch=["Кни́гу о ко́шках покупа́ет Ле́на."], erkl="кни́гу – Akkusativ, denn was? о ко́шках – Präpositiv nach о."),
        dict(ru="Ми́ша чита́ет стихи́ в кре́сле.", de="Mischa liest Gedichte im Sessel.", dazu=["кре́сло"], namen=["Ми́ша"], auch=["В кре́сле Ми́ша чита́ет стихи́.", "Ми́ша в кре́сле чита́ет стихи́."], erkl="стихи́ – Akkusativ, denn was? в кре́сле – Präpositiv, denn wo?"),
        dict(ru="Кот спит на кни́гах.", de="Der Kater schläft auf den Büchern.", dazu=["кни́ги"], auch=["На кни́гах спит кот."], erkl="на кни́гах – Präpositiv Mehrzahl, denn wo? Endung -ах."),
        dict(ru="Я ищу́ слова́рь на по́лке.", de="Ich suche das Wörterbuch im Regal.", dazu=["по́лку"], auch=["На по́лке я ищу́ слова́рь."], erkl="слова́рь – Akkusativ, denn was? на по́лке – Präpositiv, denn wo?"),
        dict(ru="Продавщи́ца ста́вит кни́гу на по́лку.", de="Die Verkäuferin stellt das Buch ins Regal.", dazu=["по́лке"], auch=["Кни́гу продавщи́ца ста́вит на по́лку.", "Продавщи́ца ста́вит на по́лку кни́гу."], erkl="на по́лку – Akkusativ, denn wohin? кни́гу – Akkusativ, denn was?"),
        dict(ru="Мы ду́маем о но́вой кни́ге.", de="Wir denken an das neue Buch.", dazu=["кни́гу"], auch=["О но́вой кни́ге мы ду́маем."], erkl="о но́вой кни́ге – Präpositiv nach о (an, über). Endungen -ой und -е."),
        dict(ru="Пётр Ильи́ч кладёт закла́дку в кни́гу.", de="Pjotr Iljitsch legt das Lesezeichen ins Buch.", dazu=["кни́ге"], namen=["Пётр", "Ильи́ч"], auch=["Закла́дку Пётр Ильи́ч кладёт в кни́гу.", "Пётр Ильи́ч кладёт в кни́гу закла́дку."], erkl="в кни́гу – Akkusativ, denn wohin? закла́дку – Akkusativ, denn was?"),
    ]),
    dict(id="paare", titel="Wer sucht was?", zeichen="🔎", art="paare", runde=3,
         regel="<p>Jeder sucht in der Buchhandlung etwas anderes. Verbinde, was zusammengehört.</p>", aufgaben=[
        dict(titel="Was braucht wer?", paare=[["шко́льник", "das Lehrbuch"], ["тури́ст", "die Postkarte"], ["де́вочка", "das Märchenbuch"], ["перево́дчик", "das Wörterbuch"], ["по́вар", "das Kochbuch"]]),
        dict(titel="Arten von Büchern", paare=[["рома́н", "eine lange Geschichte in Prosa"], ["стихи́", "Verse mit Reim und Rhythmus"], ["ска́зка", "eine Geschichte mit Zauber"], ["слова́рь", "Wörter von A bis Z"], ["путеводи́тель", "Hilfe für eine Reise"]]),
        dict(titel="Laden und Lesen", paare=[["ка́сса", "hier bezahlt man"], ["по́лка", "hier stehen die Bücher"], ["обло́жка", "die Außenseite des Buches"], ["закла́дка", "merkt die Seite"], ["витри́на", "Auslage hinter Glas"]]),
    ]),
]
