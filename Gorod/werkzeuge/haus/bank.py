"""Bankfiliale „Ла́сточка“ (банк) im GUM. Grammatik: Zahlen mit рубль/рубля́/рубле́й, снять – положи́ть – перевести́ (Aspekt, со счёта / на счёт), Imperativ am Geldautomaten.
Raum: werkzeuge/haus_blender/bank.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py bank
Die Bank, die Personen und alle Beträge und Kurse sind erfunden (auf der Tafel steht „учебные цифры“). Regeln für Ausländer werden nicht behauptet;
die einzige Sicherheitsregel – den PIN-Code niemandem sagen – gilt überall."""
from math import pi

ZIMMER = dict(titel=("Банк", "Die Bankfiliale"), praep="в", hin=("Я иду́ в банк.", "Ich gehe zur Bank."),
              laden="Die Kassiererin zählt die Scheine …", farbe="#1d4466", nebenan=[],
              hinweis="Du bist in der Bankfiliale „Ла́сточка“: zwei Schalter, Geldautomat, Nummernautomat, Beratungstisch und Tresor. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("bank", "банк", "die Bank (Geldinstitut)", "m", "Банк открыва́ется в де́вять часо́в.", "Die Bank öffnet um neun Uhr.", "банк – Nominativ: Subjekt. Die Sitzbank heißt скаме́йка."),
    ("bankomat", "банкома́т", "der Geldautomat", "m", "Я снима́ю де́ньги в банкома́те.", "Ich hebe Geld am Automaten ab.", "в банкома́те – Präpositiv, denn wo? де́ньги – Akkusativ, denn was?"),
    ("karta", "ка́рта", "die Bankkarte", "f", "Вста́вьте ка́рту, пожа́луйста.", "Stecken Sie bitte die Karte ein.", "ка́рту – Akkusativ, denn was? Weiblich: -а → -у. ка́рта heißt auch „Landkarte“."),
    ("schyot", "счёт", "das Konto, die Rechnung", "m", "На моём счёте есть де́ньги.", "Auf meinem Konto ist Geld.", "на счёте – Präpositiv, denn wo? „aufs Konto“ (wohin) heißt на счёт, „vom Konto“ со счёта."),
    ("kupyura", "купю́ра", "der Geldschein", "f", "Вот купю́ра в ты́сячу рубле́й.", "Hier ist ein Tausendrubelschein.", "в ты́сячу – Akkusativ nach в bei Werten: купю́ра в ты́сячу (рубле́й)."),
    ("moneta", "моне́та", "die Münze", "f", "Ма́льчик броса́ет моне́ту в копи́лку.", "Der Junge wirft eine Münze ins Sparschwein.", "моне́ту – Akkusativ, denn was? в копи́лку – Akkusativ, denn wohin?"),
    ("kassa", "ка́сса", "die Kasse (Schalter)", "f", "Обме́н де́нег в ка́ссе.", "Geldwechsel an der Kasse.", "в ка́ссе – Präpositiv, denn wo? де́нег – Genitiv von де́ньги."),
    ("kurs", "курс", "der Wechselkurs", "m", "Како́й сего́дня курс е́вро?", "Wie ist heute der Eurokurs?", "е́вро – unveränderlich. курс heißt auch „Lehrgang“."),
    ("ochered", "о́чередь", "die Warteschlange", "f", "Мы стои́м в о́череди.", "Wir stehen in der Schlange.", "в о́череди – Präpositiv, denn wo? о́чередь ist weiblich (-ь → -и)."),
    ("talon", "тало́н", "die Wartenummer, der Abschnitt", "m", "Возьми́те тало́н и жди́те.", "Nehmen Sie eine Nummer und warten Sie.", "тало́н – Akkusativ, denn was? Männlich unbelebt: wie im Nominativ."),
    ("podpis", "по́дпись", "die Unterschrift", "f", "Здесь нужна́ ва́ша по́дпись.", "Hier braucht es Ihre Unterschrift.", "по́дпись – weiblich: ва́ша по́дпись. нужна́ richtet sich nach по́дпись."),
    ("seyf", "сейф", "der Tresor", "m", "Де́ньги лежа́т в се́йфе.", "Das Geld liegt im Tresor.", "в се́йфе – Präpositiv, denn wo? Endung -е."),
    ("perevod", "перево́д", "die Überweisung", "m", "Я хочу́ сде́лать перево́д.", "Ich möchte eine Überweisung machen.", "перево́д – Akkusativ, denn was? перево́д heißt auch „Übersetzung“."),
    ("kvitantsiya", "квита́нция", "die Quittung", "f", "Сохраня́йте квита́нцию.", "Bewahren Sie die Quittung auf.", "квита́нцию – Akkusativ, denn was? Wörter auf -ия → -ию."),
    ("pin", "пин-ко́д", "die PIN", "m", "Введи́те пин-ко́д.", "Geben Sie die PIN ein.", "пин-ко́д – Akkusativ, denn was? Niemandem sagen!"),
    ("kopilka", "копи́лка", "das Sparschwein", "f", "Копи́лка стои́т на столе́.", "Das Sparschwein steht auf dem Tisch.", "на столе́ – Präpositiv, denn wo? копи́лка kommt von копи́ть „sparen“."),
    ("okoshko", "око́шко", "das Schalterfenster", "n", "Подойди́те к пе́рвому око́шку.", "Kommen Sie zum ersten Schalter.", "к пе́рвому око́шку – Dativ, denn к (zu) verlangt ihn."),
    ("pasport", "па́спорт", "der Reisepass", "m", "Ваш па́спорт, пожа́луйста.", "Ihren Pass, bitte.", "па́спорт – Nominativ/Akkusativ: männlich unbelebt, unverändert."),
]

U = [
    ("kassirsha", "касси́рша", "die Kassiererin", "f", "Касси́рша счита́ет де́ньги.", "Die Kassiererin zählt Geld.", "де́ньги – Akkusativ, denn was zählt sie? (Mehrzahlwort)"),
    ("konsultant", "консульта́нт", "der Berater", "m", "Консульта́нт помога́ет ба́бушке.", "Der Berater hilft der Oma.", "ба́бушке – Dativ, denn wem hilft er?"),
    ("ohrannik", "охра́нник", "der Wachmann", "m", "Охра́нник стои́т у две́ри.", "Der Wachmann steht an der Tür.", "у две́ри – Genitiv nach у."),
    ("terminal", "термина́л", "das Kartenlesegerät", "m", "Приложи́те ка́рту к термина́лу.", "Halten Sie die Karte ans Lesegerät.", "к термина́лу – Dativ nach к."),
    ("terminal_ocheredi", "автома́т с тало́нами", "der Nummernautomat", "m", "Нажми́те кно́пку на автома́те.", "Drücken Sie den Knopf am Automaten.", "с тало́нами – Instrumental Mehrzahl nach с (mit)."),
    ("tablo", "табло́", "die Anzeigetafel", "n", "Ваш но́мер на табло́.", "Ihre Nummer steht auf der Anzeige.", "табло́ verändert sich nie."),
    ("steklo", "стекло́", "die Glasscheibe", "n", "Касси́рша сиди́т за стекло́м.", "Die Kassiererin sitzt hinter Glas.", "за стекло́м – Instrumental nach за bei „wo?“."),
    ("lotok", "лото́к", "die Geldschale", "m", "Положи́те де́ньги в лото́к.", "Legen Sie das Geld in die Schale.", "в лото́к – Akkusativ, denn wohin?"),
    ("schyotnaya", "счётная маши́нка", "die Geldzählmaschine", "f", "Счётная маши́нка счита́ет купю́ры.", "Die Zählmaschine zählt Scheine.", "купю́ры – Akkusativ Mehrzahl, denn was?"),
    ("yacheyka", "яче́йка", "das Schließfach", "f", "У меня́ яче́йка в ба́нке.", "Ich habe ein Schließfach bei der Bank.", "в ба́нке – Präpositiv, denn wo?"),
    ("kamera", "ка́мера", "die Überwachungskamera", "f", "Ка́мера всё ви́дит.", "Die Kamera sieht alles.", "Nominativ: Subjekt."),
    ("ruchka", "ру́чка", "der Kugelschreiber", "f", "Распиши́тесь э́той ру́чкой.", "Unterschreiben Sie mit diesem Stift.", "э́той ру́чкой – Instrumental, denn womit?"),
    ("kompyuter", "компью́тер", "der Computer", "m", "Консульта́нт рабо́тает на компью́тере.", "Der Berater arbeitet am Computer.", "на компью́тере – Präpositiv nach на."),
    ("kalkulyator", "калькуля́тор", "der Taschenrechner", "m", "Я счита́ю на калькуля́торе.", "Ich rechne mit dem Taschenrechner.", "на калькуля́торе – Präpositiv nach на."),
    ("portfel", "портфе́ль", "die Aktentasche", "m", "Портфе́ль стои́т под сту́лом.", "Die Aktentasche steht unter dem Stuhl.", "под сту́лом – Instrumental nach под bei „wo?“."),
    ("broshyura", "брошю́ра", "die Broschüre", "f", "Возьми́те брошю́ру.", "Nehmen Sie eine Broschüre.", "брошю́ру – Akkusativ, denn was?"),
    ("stend", "стенд", "der Prospektständer", "m", "Брошю́ры лежа́т на сте́нде.", "Die Broschüren liegen auf dem Ständer.", "на сте́нде – Präpositiv, denn wo?"),
    ("zhurnal", "букле́т", "das Faltblatt", "m", "Букле́т лежи́т на сто́лике.", "Das Faltblatt liegt auf dem Tischchen.", "на сто́лике – Präpositiv, denn wo?"),
    ("papka", "па́пка", "der Ordner", "f", "Докуме́нты в па́пке.", "Die Unterlagen sind im Ordner.", "в па́пке – Präpositiv, denn wo?"),
    ("tablichka", "табли́чка", "das Schild", "f", "На табли́чке «Консульта́нт».", "Auf dem Schild steht „Berater“.", "на табли́чке – Präpositiv, denn wo?"),
    ("plakat", "плака́т", "das Plakat", "m", "Плака́т виси́т у банкома́та.", "Das Plakat hängt beim Automaten.", "у банкома́та – Genitiv nach у."),
    ("chasy", "часы́", "die Uhr", "pl", "На часа́х пять мину́т деся́того.", "Auf der Uhr ist es fünf nach neun.", "на часа́х – Präpositiv Mehrzahl, denn wo?"),
    ("kalendar", "календа́рь", "der Kalender", "m", "Како́е сего́дня число́? Посмотри́ в календа́рь.", "Welches Datum ist heute? Schau in den Kalender.", "в календа́рь – Akkusativ, denn wohin?"),
    ("stol", "стол", "der Tisch", "m", "Докуме́нты лежа́т на столе́.", "Die Unterlagen liegen auf dem Tisch.", "на столе́ – Präpositiv, denn wo?"),
    ("stul", "стул", "der Stuhl", "m", "Сади́тесь на стул.", "Setzen Sie sich auf den Stuhl.", "на стул – Akkusativ, denn wohin?"),
    ("kreslo", "кре́сло", "der Sessel", "n", "Мо́жно подожда́ть в кре́сле.", "Man kann im Sessel warten.", "в кре́сле – Präpositiv, denn wo?"),
    ("stolik", "сто́лик", "das Tischchen", "m", "На сто́лике брошю́ры.", "Auf dem Tischchen liegen Broschüren.", "на сто́лике – Präpositiv, denn wo?"),
    ("urna", "у́рна", "der Abfalleimer", "f", "Бро́сьте чек в у́рну.", "Werfen Sie den Beleg in den Eimer.", "в у́рну – Akkusativ, denn wohin?"),
    ("kovrik", "ко́врик", "die Fußmatte", "m", "Вы́трите но́ги о ко́врик.", "Treten Sie die Schuhe auf der Matte ab.", "о ко́врик – о mit Akkusativ: „an etwas reiben“."),
    ("ognetushitel", "огнетуши́тель", "der Feuerlöscher", "m", "Огнетуши́тель стои́т в углу́.", "Der Feuerlöscher steht in der Ecke.", "в углу́ – Präpositiv auf -у́ (у́гол → в углу́)."),
    ("tsvetok", "цвето́к", "die Topfblume", "m", "Цвето́к в углу́.", "Die Pflanze steht in der Ecke.", "в углу́ – Präpositiv auf -у́."),
    ("dver", "дверь", "die Tür", "f", "Дверь открыва́ется автомати́чески.", "Die Tür öffnet automatisch.", "дверь – weiblich auf -ь."),
    ("okno", "окно́", "das Fenster", "n", "За окно́м снег.", "Vor dem Fenster liegt Schnee.", "за окно́м – Instrumental nach за."),
    ("podokonnik", "подоко́нник", "das Fensterbrett", "m", "На подоко́ннике ничего́ нет.", "Auf dem Fensterbrett ist nichts.", "на подоко́ннике – Präpositiv, denn wo?"),
    ("pol", "пол", "der Fußboden", "m", "Пол о́чень чи́стый.", "Der Boden ist sehr sauber.", "Nominativ: Subjekt."),
    ("potolok", "потоло́к", "die Decke (Zimmer)", "m", "Ла́мпы на потолке́.", "Die Lampen sind an der Decke.", "на потолке́ – Präpositiv; das о fällt aus."),
    ("stena", "стена́", "die Wand", "f", "Курс виси́т на стене́.", "Die Kurstafel hängt an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "Nominativ: Subjekt."),
    ("lyustra", "лю́стра", "die Deckenlampe", "f", "Лю́стра све́тит.", "Die Lampe leuchtet.", "Nominativ: Subjekt."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Schalter ist neben der Tür.", "у две́ри – Genitiv nach у."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка в стене́.", "Die Steckdose ist in der Wand.", "в стене́ – Präpositiv, denn wo?"),
]

RAUM = dict(
    start=dict(x=4.5, z=-1.3, dreh=0.18, neig=-0.1),
    orte=[dict(ru="Весь банк", de="ganze Filiale"),
          dict(ru="Ка́сса", de="Schalter mit Kasse", x=1.4, z=-2.9, dreh=0, neig=-0.2),
          dict(ru="Банкома́т", de="Geldautomat", x=1.8, z=-2.0, dreh=pi / 2, neig=-0.15),
          dict(ru="Консульта́нт", de="Beratungstisch", x=5.1, z=-1.5, dreh=-0.75, neig=-0.3),
          dict(ru="Сейф", de="Tresor und Schließfächer", x=6.2, z=-4.2, dreh=-0.1, neig=-0.1),
          dict(ru="Тало́ны", de="Nummernautomat und Tür", x=5.9, z=-1.5, dreh=-2.4, neig=-0.2)],
    spiegel=[4.0, 1.5, -2.2],
    figuren=dict(
        kassirsha=dict(name="Ка́тя", stimme="weiblich", frau=True, haar="#5a3a2a", oben="#1d4466", hose="#2a2a30", x=1.19, z=-5.35, ry=0.0, sitzt=True, beine=True),
        konsultant=dict(name="И́горь Серге́евич", stimme="maennlich", haar="#3a2a20", oben="#4a5660", hose="#2e3238", x=7.5, z=-2.62, ry=-pi / 2, sitzt=True, beine=True),
        ohrannik=dict(name="Охра́нник", stimme="maennlich", haar="#3a3430", oben="#23262c", hose="#1c1e22", x=4.65, z=-0.42, ry=pi),
        andrey=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", x=1.6, z=-2.0, ry=-pi / 2, weg=True),
        anna=dict(name="А́нна", stimme="weiblich", frau=True, haar="#c9a35a", oben="#c96a48", hose="#4f6f8f", x=1.2, z=-3.85, ry=pi, weg=True),
        zoya=dict(name="Ба́бушка Зо́я", stimme="weiblich", frau=True, haar="#d8d5ce", oben="#6f5a80", hose="#4a3a46", x=6.0, z=-1.82, ry=pi, sitzt=True, beine=True, weg=True)),
)

AT_ATM = dict(x=0.62, z=-1.42, ry=-2.7, weg=False)          # schräg neben dem Automaten, damit er zu sehen bleibt
AT_KASSE = dict(x=1.2, z=-3.9, ry=pi, weg=False)

GESCHICHTEN = [
    dict(id="karta_ist", ru="Банкома́т съел ка́рту", de="Der Automat hat die Karte geschluckt", zeichen="💳", thema="Vergangenheit: Der Automat hat die Karte gefressen",
         szenen=[
             dict(ru="Андре́й подхо́дит к банкома́ту.", de="Andrej geht zum Geldautomaten.", blick="bankomat", licht="morgen", figuren=dict(andrey=dict(AT_ATM))),
             dict(ru="Он вставля́ет ка́рту и вво́дит пин-ко́д.", de="Er steckt die Karte ein und gibt die PIN ein.", blick="pin", figuren=dict(andrey=dict(AT_ATM))),
             dict(ru="Вдруг на экра́не на́дпись: «Извини́те!»", de="Plötzlich erscheint auf dem Bildschirm: „Entschuldigung!“", blick="bankomat"),
             dict(ru="Банкома́т съел мою́ ка́рту!", de="Der Automat hat meine Karte gefressen!", wer="andrey", blick="karta"),
             dict(ru="Андре́й берёт тало́н и ждёт в о́череди.", de="Andrej zieht eine Nummer und wartet in der Schlange.", blick="talon", figuren=dict(andrey=dict(x=6.4, z=-1.2, ry=-0.6, weg=False))),
             dict(ru="На табло́: «А восемна́дцать, окно́ оди́н».", de="Auf der Anzeige: „A 18, Schalter eins“.", blick="tablo", figuren=dict(andrey=dict(x=2.0, z=-2.5, ry=pi, weg=False))),
             dict(ru="Ваш банкома́т съел мою́ ка́рту!", de="Ihr Automat hat meine Karte geschluckt!", wer="andrey", blick="okoshko", figuren=dict(andrey=dict(AT_KASSE))),
             dict(ru="Не волну́йтесь. Ваш па́спорт, пожа́луйста.", de="Keine Sorge. Ihren Pass, bitte.", wer="kassirsha", blick="pasport"),
             dict(ru="Андре́й даёт па́спорт.", de="Andrej gibt den Pass.", blick="pasport"),
             dict(ru="Касси́рша проверя́ет па́спорт и открыва́ет банкома́т.", de="Die Kassiererin prüft den Pass und öffnet den Automaten.", blick="bankomat"),
             dict(ru="Вот ва́ша ка́рта. Распиши́тесь здесь.", de="Hier ist Ihre Karte. Unterschreiben Sie hier.", wer="kassirsha", ort=dict(x=2.25, z=-3.92, auf=dict(x=1.15, y=1.2, z=-4.9))),
             dict(ru="И никому́ не говори́те пин-ко́д. Да́же мне!", de="Und sagen Sie niemandem die PIN. Nicht einmal mir!", wer="kassirsha"),
             dict(ru="А я и сам его́ не по́мню!", de="Die weiß ich doch selbst nicht mehr!", wer="andrey"),
         ],
         fragen=[
             ("Кто съел ка́рту?", "Wer hat die Karte gefressen?", ("Банкома́т.", "Der Automat."),
              [("Кот.", "Der Kater.", "Ein Kater kommt in dieser Geschichte nicht vor."), ("Охра́нник.", "Der Wachmann.", "Lies den vierten Satz.")]),
             ("Како́й тало́н берёт Андре́й?", "Welche Nummer hat Andrej?", ("А восемна́дцать.", "A 18."),
              [("А семна́дцать.", "A 17.", "семна́дцать ist 17. Schau auf die Anzeige im sechsten Satz."), ("А во́семь.", "A 8.", "во́семь ist 8. восемна́дцать ist 18.")]),
             ("Что даёт Андре́й касси́рше?", "Was gibt Andrej der Kassiererin?", ("Он даёт па́спорт.", "Er gibt den Pass."),
              [("Он даёт де́ньги.", "Er gibt Geld.", "Lies den neunten Satz."), ("Он даёт пин-ко́д.", "Er gibt die PIN.", "Gerade die PIN gibt man niemals jemandem.")]),
             ("Кому́ нельзя́ говори́ть пин-ко́д?", "Wem darf man die PIN nicht sagen?", ("Никому́.", "Niemandem."),
              [("То́лько друзья́м.", "Nur Freunden darf man sie nicht sagen.", "Es gibt keine Ausnahme: Lies den zwölften Satz."), ("То́лько охра́ннику.", "Nur dem Wachmann nicht.", "Es gibt keine Ausnahme: nicht einmal der Kassiererin.")]),
         ], ordnen=[1, 4, 7, 8, 11]),
    dict(id="obmen", ru="Меня́ем де́ньги", de="Geld wechseln", zeichen="💱", thema="Zahlen und Rubel beim Geldwechsel",
         szenen=[
             dict(ru="А́нна из Герма́нии идёт в банк.", de="Anna aus Deutschland geht in die Bank.", ort=dict(x=3.4, z=-2.3, auf=dict(x=5.6, y=1.25, z=-1.3)), licht=None, figuren=dict(anna=dict(x=5.6, z=-1.3, ry=pi, weg=False), andrey=dict(weg=True))),
             dict(ru="Она́ хо́чет обменя́ть е́вро на рубли́.", de="Sie möchte Euro in Rubel tauschen.", blick="kurs"),
             dict(ru="Здра́вствуйте! Како́й сего́дня курс?", de="Guten Tag! Wie ist heute der Kurs?", wer="anna", figuren=dict(anna=dict(AT_KASSE))),
             dict(ru="Мы покупа́ем е́вро по девяно́сто рубле́й.", de="Wir kaufen den Euro für 90 Rubel an.", wer="kassirsha", blick="kurs", ort=dict(x=6.0, z=-3.9, auf=dict(x=7.97, y=1.8, z=-4.05))),
             dict(ru="У меня́ сто е́вро.", de="Ich habe hundert Euro.", wer="anna"),
             dict(ru="Зна́чит, вы полу́чите де́вять ты́сяч рубле́й.", de="Dann bekommen Sie neuntausend Rubel.", wer="kassirsha", blick="kassa"),
             dict(ru="Касси́рша кладёт купю́ры в счётную маши́нку.", de="Die Kassiererin legt Scheine in die Zählmaschine.", blick="schyotnaya"),
             dict(ru="Маши́нка жужжи́т: раз, два, три, четы́ре…", de="Die Maschine surrt: eins, zwei, drei, vier …", blick="schyotnaya"),
             dict(ru="Вот пять ты́сяч и четы́ре купю́ры по ты́сяче.", de="Hier sind fünftausend und vier Tausenderscheine.", wer="kassirsha", ort=dict(x=2.0, z=-5.25, auf=dict(x=1.2, y=1.15, z=-4.2))),
             dict(ru="И ва́ша квита́нция.", de="Und Ihre Quittung.", wer="kassirsha", blick="kvitantsiya"),
             dict(ru="А копе́йки где?", de="Und wo sind die Kopeken?", wer="anna", ort=dict(x=2.0, z=-5.25, auf=dict(x=1.2, y=1.2, z=-4.2))),
             dict(ru="Копе́ек нет. Но вот конфе́тка!", de="Kopeken gibt es nicht. Aber hier ist ein Bonbon!", wer="kassirsha", blick="lotok"),
         ],
         fragen=[
             ("Отку́да А́нна?", "Woher kommt Anna?", ("Она́ из Герма́нии.", "Sie ist aus Deutschland."),
              [("Она́ из Петербу́рга.", "Sie ist aus Petersburg.", "Lies den ersten Satz."), ("Она́ из Фра́нции.", "Sie ist aus Frankreich.", "Lies den ersten Satz.")]),
             ("По како́му ку́рсу банк покупа́ет е́вро?", "Zu welchem Kurs kauft die Bank Euro?", ("По девяно́сто рубле́й.", "Zu 90 Rubel."),
              [("По девятна́дцать рубле́й.", "Zu 19 Rubel.", "девятна́дцать ist 19. девяно́сто ist 90."), ("По девяно́сто пять рубле́й.", "Zu 95 Rubel.", "95 ist der Verkaufskurs (прода́жа) auf der Tafel. Die Bank kauft Annas Euro.")]),
             ("Ско́лько рубле́й получа́ет А́нна?", "Wie viele Rubel bekommt Anna?", ("Де́вять ты́сяч.", "Neuntausend."),
              [("Девятьсо́т.", "Neunhundert.", "Rechne: hundert Euro mal neunzig."), ("Пять ты́сяч.", "Fünftausend.", "Fünftausend ist nur der große Schein. Dazu kommen noch vier Tausender.")]),
             ("Что даёт касси́рша в конце́?", "Was gibt die Kassiererin am Ende?", ("Конфе́тку.", "Ein Bonbon."),
              [("Моне́ту.", "Eine Münze.", "Lies den letzten Satz."), ("Тало́н.", "Eine Wartenummer.", "Die Nummer zieht man selbst am Automaten.")]),
         ], ordnen=[1, 3, 6, 7, 10]),
    dict(id="kopilka_ist", ru="Ба́бушкина копи́лка", de="Omas Sparschwein", zeichen="🐷", thema="Ein Konto eröffnen und Geld einzahlen",
         szenen=[
             dict(ru="У ба́бушки Зо́и есть ста́рая копи́лка.", de="Oma Soja hat ein altes Sparschwein.", blick="kopilka", licht="morgen", figuren=dict(zoya=dict(x=6.0, z=-1.82, ry=pi, sitzt=False, podest=0, weg=False), anna=dict(weg=True))),
             dict(ru="Вну́ку ну́жен велосипе́д.", de="Der Enkel braucht ein Fahrrad.", blick="kopilka"),
             dict(ru="Ба́бушка несёт копи́лку в банк.", de="Die Oma trägt das Sparschwein zur Bank.", blick="kopilka"),
             dict(ru="Здра́вствуйте! Мо́жно откры́ть счёт?", de="Guten Tag! Kann ich ein Konto eröffnen?", wer="zoya", blick="schyot"),
             dict(ru="Коне́чно! Сади́тесь, пожа́луйста.", de="Natürlich! Nehmen Sie bitte Platz.", wer="konsultant", blick="stul", figuren=dict(zoya=dict(x=6.0, z=-1.82, ry=pi, sitzt=True, beine=True, weg=False))),
             dict(ru="Снача́ла посчита́ем моне́ты.", de="Zuerst zählen wir die Münzen.", wer="konsultant", blick="kopilka"),
             dict(ru="Моне́ты звеня́т, их о́чень мно́го!", de="Die Münzen klimpern, es sind sehr viele!", blick="kopilka"),
             dict(ru="Всего́ три ты́сячи два́дцать оди́н рубль.", de="Insgesamt 3021 Rubel.", wer="konsultant", blick="kalkulyator"),
             dict(ru="Подпиши́те догово́р вот здесь.", de="Unterschreiben Sie den Vertrag genau hier.", wer="konsultant", blick="podpis"),
             dict(ru="Ба́бушка берёт ру́чку и подпи́сывает.", de="Die Oma nimmt den Stift und unterschreibt.", blick="ruchka"),
             dict(ru="Тепе́рь де́ньги лежа́т на счёте.", de="Jetzt liegt das Geld auf dem Konto.", blick="schyot"),
             dict(ru="А когда́ бу́дет велосипе́д?", de="Und wann gibt es das Fahrrad?", wer="zoya"),
             dict(ru="Весно́й! А копи́лку беру́ домо́й: бу́дем копи́ть опя́ть.", de="Im Frühling! Und das Sparschwein nehme ich mit: Wir sparen wieder.", wer="zoya", blick="kopilka", figuren=dict(zoya=dict(x=5.6, z=-1.2, ry=0.0, sitzt=False, podest=0, weg=False))),
         ],
         fragen=[
             ("Что ну́жно вну́ку?", "Was braucht der Enkel?", ("Ему́ ну́жен велосипе́д.", "Er braucht ein Fahrrad."),
              [("Ему́ ну́жен компью́тер.", "Er braucht einen Computer.", "Lies den zweiten Satz."), ("Ему́ нужна́ копи́лка.", "Er braucht ein Sparschwein.", "Das Sparschwein hat die Oma. Lies den zweiten Satz.")]),
             ("Что хо́чет откры́ть ба́бушка?", "Was will die Oma eröffnen?", ("Она́ хо́чет откры́ть счёт.", "Sie will ein Konto eröffnen."),
              [("Она́ хо́чет откры́ть окно́.", "Sie will das Fenster öffnen.", "откры́ть passt zu окно́, aber in der Bank geht es um ein Konto."), ("Она́ хо́чет откры́ть сейф.", "Sie will den Tresor öffnen.", "An den Tresor kommt sie nicht. Lies den vierten Satz.")]),
             ("Ско́лько де́нег в копи́лке?", "Wie viel Geld ist im Sparschwein?", ("Три ты́сячи два́дцать оди́н рубль.", "3021 Rubel."),
              [("Две ты́сячи два́дцать оди́н рубль.", "2021 Rubel.", "две ты́сячи sind 2000. Lies den achten Satz."), ("Три ты́сячи два́дцать рубле́й.", "3020 Rubel.", "Am Ende steht оди́н рубль.")]),
             ("Что ба́бушка берёт домо́й?", "Was nimmt die Oma mit nach Hause?", ("Копи́лку.", "Das Sparschwein."),
              [("Догово́р и стул.", "Den Vertrag und den Stuhl.", "Den Stuhl lässt sie stehen. Lies den letzten Satz."), ("Велосипе́д.", "Das Fahrrad.", "Das Fahrrad kommt erst im Frühling.")]),
         ], ordnen=[1, 4, 6, 9, 11]),
]

AUFTRAG = dict(stufe="In der Bank helfen", titel="По́мощь в ба́нке", text="In der Filiale ist viel los. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Где мо́жно снять де́ньги?", de="Wo kann man Geld abheben?", ziel="bankomat", hinweis="Er steht an der linken Wand, mit Bildschirm.", danach=("Банкома́т тут.", "Hier ist der Automat."), falsch=dict(kassa="An der Kasse geht das auch, aber hier ist der Automat gesucht.", terminal="Das Lesegerät ist zum Bezahlen mit Karte.")),
    dict(ru="Возьми́те тало́н, пожа́луйста.", de="Ziehen Sie bitte eine Nummer.", ziel="talon", hinweis="Er ragt aus dem Automaten an der Tür.", danach=("Ваш но́мер – А восемна́дцать.", "Ihre Nummer ist A 18."), falsch=dict(terminal_ocheredi="Das ist der Automat selbst. Gesucht ist der Zettel.")),
    dict(ru="Встань в о́чередь.", de="Stell dich in die Schlange.", ziel="ochered", hinweis="Die rote Absperrkordel vor den Schaltern.", danach=("Тепе́рь жди свой но́мер.", "Jetzt warte auf deine Nummer."), falsch=dict(kreslo="Sessel sind zum Warten im Sitzen. Gesucht ist die Schlange an der Kordel.")),
    dict(ru="Распиши́тесь! Где ну́жно поста́вить по́дпись?", de="Unterschreiben Sie! Wo muss die Unterschrift hin?", ziel="podpis", hinweis="Auf dem Vertrag auf dem Beratungstisch.", danach=("По́дпись на ме́сте.", "Die Unterschrift sitzt."), falsch=dict(schyot="Das ist der Kontoauszug. Gesucht ist der Vertrag mit Unterschrift.", perevod="Das ist das Überweisungsformular.")),
    dict(ru="Приложи́те ка́рту. Где ка́рта?", de="Halten Sie die Karte hin. Wo ist die Karte?", ziel="karta", hinweis="Sie steckt im Geldautomaten.", danach=("Ка́рта у меня́.", "Die Karte habe ich."), falsch=dict(terminal="Das ist das Lesegerät, die Karte steckt woanders.")),
    dict(ru="Введи́те пин-ко́д. Никому́ не говори́те!", de="Geben Sie die PIN ein. Sagen Sie sie niemandem!", ziel="pin", hinweis="Die Tastatur am Geldautomaten.", danach=("Осторо́жно, за спино́й никого́?", "Vorsicht, steht niemand hinter dir?"), falsch=dict(terminal="Am Lesegerät gibt man die PIN beim Bezahlen ein. Hier geht es um den Automaten.", kalkulyator="Das ist der Taschenrechner.")),
    dict(ru="Покажи́те ваш па́спорт.", de="Zeigen Sie Ihren Pass.", ziel="pasport", hinweis="Er liegt auf dem zweiten Schalter.", danach=("Спаси́бо.", "Danke."), falsch=dict(portfel="Das ist eine Aktentasche.")),
    dict(ru="Како́й сего́дня курс? Посмотри́!", de="Wie ist der Kurs heute? Schau!", ziel="kurs", hinweis="Die schwarze Tafel rechts an der Wand.", danach=("Мы покупа́ем е́вро по девяно́сто.", "Wir kaufen den Euro zu 90."), falsch=dict(tablo="Das ist die Nummernanzeige, nicht die Kurstafel.")),
    dict(ru="Сде́лайте перево́д. Где бланк?", de="Machen Sie eine Überweisung. Wo ist das Formular?", ziel="perevod", hinweis="Auf dem Schalter, Überschrift «Перево́д».", danach=("Де́ньги ушли́.", "Das Geld ist unterwegs."), falsch=dict(schyot="Das ist der Kontoauszug, nicht die Überweisung.")),
    dict(ru="Не забу́дьте квита́нцию!", de="Vergessen Sie die Quittung nicht!", ziel="kvitantsiya", hinweis="Der schmale Zettel am ersten Schalter.", danach=("Квита́нцию храни́те.", "Heben Sie die Quittung auf."), falsch=dict(talon="Das ist die Wartenummer, keine Quittung.")),
    dict(ru="Положи́ моне́ты в копи́лку. Где копи́лка?", de="Leg die Münzen ins Sparschwein. Wo ist es?", ziel="kopilka", hinweis="Es steht auf dem Beratungstisch.", danach=("Дзынь! Копи́лка ра́да.", "Kling! Das Schwein freut sich."), falsch=dict(yacheyka="Das sind die Schließfächer, kein Sparschwein.")),
    dict(ru="Покажи́ большу́ю купю́ру.", de="Zeig den großen Schein.", ziel="kupyura", hinweis="Scheine liegen am ersten Schalter.", danach=("Ты́сяча рубле́й!", "Tausend Rubel!"), falsch=dict(moneta="Das ist eine Münze. Gesucht ist ein Schein aus Papier.")),
    dict(ru="Где лежа́т са́мые ва́жные ве́щи? Покажи́ сейф.", de="Wo liegen die wichtigsten Sachen? Zeig den Tresor.", ziel="seyf", hinweis="Die große runde Tür hinten.", danach=("Сейф о́чень кре́пкий.", "Der Tresor ist sehr stabil."), falsch=dict(yacheyka="Das sind die Schließfächer. Der Tresor hat die große runde Tür.")),
    dict(ru="Подойди́те к око́шку.", de="Kommen Sie zum Schalter.", ziel="okoshko", hinweis="Schalter mit der gelben Nummer.", danach=("Слу́шаю вас.", "Ja, bitte?"), falsch=dict(steklo="Das ist nur die Scheibe. Gesucht ist das Schalterfenster mit Nummer.")),
    dict(ru="Где обме́н де́нег? Покажи́ ка́ссу.", de="Wo wird Geld gewechselt? Zeig die Kasse.", ziel="kassa", hinweis="Der Tresen mit dem Schild «Ка́сса».", danach=("Ка́сса рабо́тает до шести́.", "Die Kasse hat bis sechs geöffnet."), falsch=dict(bankomat="Am Automaten hebt man Geld ab, wechselt aber nicht.")),
])

REGEL_ATM = ("<p>Am Automaten steht der <b>Imperativ</b> in der höflichen Form (auf <b>-те</b>): встав<b>ьте</b>, введи́<b>те</b>, возьми́<b>те</b>. "
             "Das ist meist der <b>vollendete</b> Aspekt: eine einzelne Handlung. Nach <b>не забу́дьте</b> steht das, was man nicht liegen lassen soll, im <b>Akkusativ</b>.</p>")
REGEL_RUBLI = ("<p><b>1, 21, 31 …</b> → <b>рубль</b> · <b>2, 3, 4, 22 …</b> → <b>рубля́</b> · <b>5–20, 25–30 …</b> → <b>рубле́й</b>.</p>"
               "<p>Entscheidend ist die <b>letzte Stelle</b>, außer bei 11–14: 11 рубле́й, 12 рубле́й.</p>")
REGEL_ASP = ("<p><b>Unvollendet</b> (wiederholt, gerade dabei): снима́ть, класть, переводи́ть. <b>Vollendet</b> (einmal, Ergebnis): снять, положи́ть, перевести́.</p>"
             "<p><b>со счёта</b> (vom Konto, Genitiv) · <b>на счёт</b> (aufs Konto, Akkusativ) · <b>на счёте</b> (auf dem Konto, Präpositiv).</p>")


def _l(text, de, r, erkl, f1, f2, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=r, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in (f1, f2)])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="atm", titel="Am Geldautomaten", zeichen="🏧", art="luecke", regel=REGEL_ATM, runde=7, aufgaben=[
        _l("Снача́ла … ка́рту.", "Zuerst stecken Sie die Karte ein.", "вста́вьте", "вста́вьте – höflicher Imperativ, vollendet: eine einzelne Handlung.", ("вставля́ет", "er steckt ein", "Das ist Gegenwart einer dritten Person. Die höfliche Aufforderung endet auf -те."), ("вста́вили", "Sie haben eingesteckt", "Das ist Vergangenheit, keine Aufforderung."), blick="karta"),
        _l("Пото́м … пин-ко́д.", "Dann geben Sie die PIN ein.", "введи́те", "введи́те – höflicher Imperativ von ввести́ (eingeben).", ("вво́дит", "er gibt ein", "Das ist Gegenwart einer dritten Person, keine Aufforderung."), ("вво́дим", "wir geben ein", "Das ist „wir“, keine höfliche Aufforderung."), blick="pin"),
        _l("… су́мму на экра́не.", "Wählen Sie den Betrag auf dem Bildschirm.", "Вы́берите", "вы́берите – höflicher Imperativ von вы́брать (auswählen).", ("Выбира́ет", "er wählt aus", "Das ist Gegenwart einer dritten Person, keine Aufforderung."), ("Вы́брал", "hat ausgewählt", "Das ist Vergangenheit."), blick="bankomat"),
        _l("Не забу́дьте …!", "Vergessen Sie die Karte nicht!", "ка́рту", "ка́рту – Akkusativ: was soll man nicht vergessen?", ("ка́рта", "die Karte", "Das ist der Nominativ. Nach не забу́дьте steht der Akkusativ."), ("ка́ртой", "mit der Karte", "Das ist der Instrumental."), blick="karta"),
        _l("Пото́м … де́ньги.", "Danach nehmen Sie das Geld.", "забери́те", "забери́те – höflicher Imperativ von забра́ть (mitnehmen).", ("забира́ет", "er nimmt mit", "Das ist Gegenwart einer dritten Person, keine Aufforderung."), ("забира́л", "hat mitgenommen", "Das ist Vergangenheit."), blick="kupyura"),
        _l("… чек. Он вам пригоди́тся.", "Nehmen Sie den Beleg. Er wird Ihnen nützen.", "Возьми́те", "возьми́те – höflicher Imperativ von взять (nehmen).", ("Возьми́", "Nimm (du)", "Das ist die du-Form. Die Bank spricht höflich: -те."), ("Берём", "Wir nehmen", "Das ist „wir“, keine Aufforderung."), blick="kvitantsiya"),
        _l("Что́бы отмени́ть, … «Отме́на».", "Zum Abbrechen drücken Sie „Abbruch“.", "нажми́те", "нажми́те – höflicher Imperativ von нажа́ть (drücken).", ("нажима́ет", "er drückt", "Das ist Gegenwart einer dritten Person, keine Aufforderung."), ("нажима́ли", "haben gedrückt", "Das ist Vergangenheit."), blick="bankomat"),
    ]),
    dict(id="rubli", titel="Rubel nach Zahlen", zeichen="🪙", art="luecke", regel=REGEL_RUBLI, runde=8, aufgaben=[
        _l("Э́то сто́ит оди́н …", "Das kostet einen Rubel.", "рубль", "оди́н рубль – nach 1 steht die Grundform.", ("рубля́", "Rubel (2–4)", "Nach оди́н bleibt es bei der Grundform."), ("рубле́й", "Rubel (ab 5)", "рубле́й steht erst ab 5 (und bei 11–14)."), blick="moneta"),
        _l("У меня́ два …", "Ich habe zwei Rubel.", "рубля́", "два рубля́ – nach 2, 3, 4 steht der Genitiv Einzahl.", ("рубль", "Rubel (1)", "Nach два steht nicht die Grundform."), ("рубле́й", "Rubel (ab 5)", "рубле́й steht erst ab 5."), blick="moneta"),
        _l("Сда́чи пять …", "Fünf Rubel Wechselgeld.", "рубле́й", "пять рубле́й – ab 5 steht der Genitiv Mehrzahl.", ("рубля́", "Rubel (2–4)", "рубля́ gehört zu 2, 3, 4."), ("рубли́", "die Rubel", "Nach Zahlen steht nicht der Nominativ Mehrzahl."), blick="moneta"),
        _l("Всего́ два́дцать оди́н …", "Insgesamt 21 Rubel.", "рубль", "21: Es zählt die letzte Stelle 1 → рубль.", ("рубле́й", "Rubel (ab 5)", "Am Ende steht оди́н, also die Einzahl."), ("рубля́", "Rubel (2–4)", "Am Ende steht eins, nicht zwei bis vier."), blick="kalkulyator"),
        _l("Я плачу́ два́дцать два …", "Ich zahle 22 Rubel.", "рубля́", "22: letzte Stelle 2 → рубля́.", ("рубль", "Rubel (1)", "Am Ende steht два, nicht оди́н."), ("рубле́й", "Rubel (ab 5)", "Am Ende steht два."), blick="terminal"),
        _l("Ему́ ну́жно оди́ннадцать …", "Er braucht elf Rubel.", "рубле́й", "11–14 sind Ausnahmen: рубле́й, auch wenn die 1 am Ende steht.", ("рубль", "Rubel (1)", "11 ist eine Ausnahme: nicht рубль."), ("рубля́", "Rubel (2–4)", "11 ist eine Ausnahme."), blick="kupyura"),
        _l("Вот купю́ра в ты́сячу …", "Hier ist ein Tausendrubelschein.", "рубле́й", "ты́сяча рубле́й – nach ты́сяча steht immer Genitiv Mehrzahl.", ("рубля́", "Rubel (2–4)", "Nach ты́сяча steht die Mehrzahl."), ("рубли́", "die Rubel", "Nach ты́сяча steht Genitiv Mehrzahl."), blick="kupyura"),
        _l("У меня́ сто четы́ре …", "Ich habe 104 Rubel.", "рубля́", "104: letzte Stelle 4 → рубля́.", ("рубле́й", "Rubel (ab 5)", "Am Ende steht четы́ре."), ("рубль", "Rubel (1)", "Am Ende steht четы́ре, nicht оди́н."), blick="kassa"),
    ]),
    dict(id="aspekt", titel="Abheben, einzahlen, überweisen", zeichen="🔁", art="luecke", regel=REGEL_ASP, runde=7, aufgaben=[
        _l("Я хочу́ … де́ньги со счёта.", "Ich möchte Geld vom Konto abheben.", "снять", "снять – vollendet: eine einzelne Abhebung.", ("снима́л", "hob ab", "Das ist Vergangenheit. Nach хочу́ steht die Grundform."), ("снима́ю", "ich hebe ab", "Nach хочу́ steht die Grundform, nicht die 1. Person."), blick="bankomat"),
        _l("Вчера́ я … де́ньги на счёт.", "Gestern habe ich Geld aufs Konto eingezahlt.", "положи́л", "положи́л – vollendet, abgeschlossen: das Geld ist jetzt auf dem Konto.", ("кла́сть", "legen (Grundform)", "Das ist die Grundform, hier braucht es die Vergangenheit."), ("положу́", "ich werde einzahlen", "Das ist Zukunft. вчера́ zeigt die Vergangenheit."), blick="schyot"),
        _l("Ка́ждый ме́сяц па́па … де́ньги вну́ку.", "Jeden Monat überweist Papa dem Enkel Geld.", "перево́дит", "перево́дит – unvollendet: es wiederholt sich (ка́ждый ме́сяц).", ("перевёл", "hat (einmal) überwiesen", "Bei ка́ждый ме́сяц braucht man den unvollendeten Aspekt."), ("переведёт", "wird (einmal) überweisen", "Das ist einmalige Zukunft. Es geschieht jeden Monat."), blick="perevod"),
        _l("Мне на́до … де́ньги на друго́й счёт.", "Ich muss Geld auf ein anderes Konto überweisen.", "перевести́", "перевести́ – vollendet: diese eine Überweisung.", ("перевожу́", "ich überweise", "Nach на́до steht die Grundform."), ("перевёл", "hat überwiesen", "Nach на́до steht die Grundform, nicht die Vergangenheit."), blick="perevod"),
        _l("Она́ кладёт моне́ты … копи́лку.", "Sie steckt Münzen ins Sparschwein.", "в", "в копи́лку – Akkusativ, denn wohin?", ("на", "auf", "на bedeutet „auf“. In etwas hinein: в."), ("из", "aus", "из heißt „heraus“. Die Münzen gehen hinein."), blick="kopilka"),
        _l("Он снял де́ньги … счёта.", "Er hat Geld vom Konto abgehoben.", "со", "со счёта – „vom“ Konto, Genitiv nach с; vor сч schreibt man со.", ("на", "auf", "на счёт wäre „aufs Konto“."), ("из", "aus", "Vom Konto heißt со счёта, nicht из счёта."), blick="schyot"),
        _l("На … счёте ещё есть де́ньги.", "Auf meinem Konto ist noch Geld.", "моём", "на моём счёте – Präpositiv, denn wo?", ("мой", "mein", "Das ist der Nominativ. на … (wo?) verlangt den Präpositiv."), ("моему́", "meinem (Dativ)", "Das ist der Dativ. на (wo?) verlangt den Präpositiv."), blick="schyot"),
    ]),
    dict(id="paare", titel="Was gehört zusammen?", zeichen="🔗", art="paare", runde=3,
         regel="<p>Verbinde die russischen Bankwörter mit dem, was man damit tut.</p>", aufgaben=[
        dict(titel="Dinge am Schalter", paare=[["купю́ра", "Geld aus Papier"], ["моне́та", "Geld aus Metall"], ["квита́нция", "Nachweis einer Zahlung"], ["тало́н", "Nummer zum Warten"], ["по́дпись", "der eigene Name, von Hand"]]),
        dict(titel="Verben", paare=[["снять", "abheben"], ["положи́ть", "einzahlen"], ["перевести́", "überweisen"], ["обменя́ть", "wechseln"], ["подписа́ть", "unterschreiben"]]),
        dict(titel="Sicher bleiben", paare=[["пин-ко́д", "geheime Zahl"], ["сейф", "gepanzerter Schrank"], ["ка́мера", "beobachtet alles"], ["охра́нник", "passt auf"], ["копи́лка", "spart zu Hause"]]),
    ]),
]
