"""Erklärungen zu den Sätzen der Geschichtsfilme (Kino im Mausoleum): jeder Satz VOLLSTÄNDIG, Stück für Stück.

Je Szene („film/szene“) eine Zeile pro Stück: russisch | deutsch | Erklärung. Die Stücke ergeben der Reihe nach den ganzen
Satz (geprüft mit werkzeuge/satzteile.py, Satzzeichen und Ziffern zählen nicht); feste Wendungen und Präposition + Nomen
bleiben zusammen. Der geschichtliche Hintergrund bleibt im Feld info der film_<id>.py. Erklärung: zuerst Fall und Grund,
dann die Form.
"""
TEXT = """
# rus/reka
По ре́кам | auf den Flüssen | Dativ Plural, denn по = „auf … entlang“: река́ → по ре́кам
плыву́т | fahren (auf dem Wasser) | „sie schwimmen“, von плыть; auch für Boote
ладьи́ | Boote | Nominativ Plural, das Subjekt; Einzahl: ладья́ (altes Holzboot)
# rus/put
Э́то | das ist | ein Wort für „ist“ braucht das Russische hier nicht
путь | der Weg | Nominativ; путь ist männlich
«из варя́г | von den Warägern | Genitiv Plural, denn из = „von … her“: варя́ги → из варя́г
в гре́ки» | zu den Griechen | alte Wendung: в + Plural, hier wohin?; heute sagt man „к гре́кам“
Он идёт | er führt | он, denn путь ist männlich; wörtlich „er geht“, von идти́
по Днепру́ | über den Dnepr | Dativ, denn по = „entlang“: Днепр → по Днепру́
# rus/rurik
Ле́топись | die Chronik | Nominativ, das Subjekt; weiblich
расска́зывает | erzählt | „sie erzählt“, von расска́зывать
в 862 году́ | im Jahr 862 | Präpositiv, denn wann? (Jahr): год → в году́; lies „в восемьсо́т шестьдеся́т второ́м году́“
Рю́рик | Rjurik | Nominativ, das Subjekt (wer?)
пришёл | kam | vollendet, von прийти́; männliche Vergangenheit
в Но́вгород | nach Nowgorod | Akkusativ, denn wohin?; bei Städten (männlich) wie der Nominativ
# rus/oleg
В 882 году́ | im Jahr 882 | Präpositiv, denn wann?; lies „в восемьсо́т во́семьдесят второ́м году́“
князь Оле́г | Fürst Oleg | Nominativ, das Subjekt (wer?)
взял | nahm ein | vollendet, von взять (nehmen); männliche Vergangenheit
Ки́ев | Kiew | Akkusativ, denn wen oder was?; sieht aus wie der Nominativ
Ки́ев | Kiew | hier Nominativ, das Subjekt des neuen Satzes
стал | wurde | vollendet, von стать (werden)
столи́цей | (die) Hauptstadt | Instrumental, denn so verlangt es стать: столи́ца → столи́цей
# rus/torg
На ры́нке | auf dem Markt | Präpositiv, denn wo?: ры́нок → на ры́нке (das о fällt weg)
продаю́т | verkauft man | „sie verkaufen“ ohne Subjekt = „man“; von продава́ть, unvollendet, weil es üblich war
мех | Pelz | Akkusativ, denn wen oder was?; wie der Nominativ
мёд | Honig | Akkusativ, denn was verkauft man?; wie der Nominativ
и воск | und Wachs | Akkusativ, ebenfalls Objekt; wie der Nominativ
# rus/nasledie
Русь | die Rus (ist) | Nominativ, das Subjekt; der Gedankenstrich steht für „ist“
о́бщее насле́дие | das gemeinsame Erbe | Nominativ; насле́дие ist sächlich, darum о́бщее
Белару́си | von Belarus | Genitiv, denn wessen Erbe?: Белару́сь → Белару́си
Росси́и | von Russland | Genitiv (wessen?): Росси́я → Росси́и
и Украи́ны | und der Ukraine | Genitiv (wessen?): Украи́на → Украи́ны
# kreshchenie/perun
Ра́ньше | früher | Zeitangabe (wann?)
славя́не | die Slawen | Nominativ Plural, das Subjekt; Einzahl: славяни́н
ве́рили в Перу́на | glaubten an Perun | ве́рить в + Akkusativ = glauben an; ein Gott zählt als Person: Перу́н → Перу́на
Перу́н | Perun (ist) | Nominativ, das Subjekt; „ist“ entfällt
бог гро́ма | der Gott des Donners | гро́ма ist Genitiv (wessen Gott?) von гром
# kreshchenie/vybor
Ле́топись | die Chronik | Nominativ, das Subjekt; weiblich
расска́зывает | erzählt | von расска́зывать
князь Влади́мир | Fürst Wladimir | Nominativ, das Subjekt (wer?)
выбира́л | wählte (war beim Aussuchen) | unvollendet, denn die Wahl dauerte; von выбира́ть
ве́ру | einen Glauben | Akkusativ, denn wen oder was?: ве́ра → ве́ру
# kreshchenie/kreshchenie
В 988 году́ | im Jahr 988 | Präpositiv, denn wann?; lies „в девятьсо́т во́семьдесят восьмо́м году́“
жи́тели Ки́ева | die Einwohner Kiews | жи́тели ist Nominativ Plural (Subjekt); Ки́ева ist Genitiv (wessen?)
крести́лись | ließen sich taufen | von крести́ться; -сь = „sich“, Mehrzahl auf -лись
в Днепре́ | im Dnepr | Präpositiv, denn wo?: Днепр → в Днепре́
# kreshchenie/sofiya
Яросла́в Му́дрый | Jaroslaw der Weise | Nominativ, das Subjekt; му́дрый = weise
постро́ил | baute | vollendet, denn der Bau wurde fertig; von постро́ить
в Ки́еве | in Kiew | Präpositiv, denn wo?: Ки́ев → в Ки́еве
большо́й собо́р | eine große Kathedrale | Akkusativ, denn wen oder was?; bei Dingen (männlich) wie der Nominativ
# kreshchenie/bukvy
Мона́хи | die Mönche | Nominativ Plural, das Subjekt; Einzahl: мона́х
писа́ли | schrieben | unvollendet, denn sie taten es immer wieder; von писа́ть
кни́ги | Bücher | Akkusativ Plural, denn wen oder was?; Einzahl: кни́га
кири́ллицей | in kyrillischer Schrift | Instrumental, denn womit schreibt man?: кири́ллица → кири́ллицей
# mongoly/step
В 1237 году́ | im Jahr 1237 | Präpositiv, denn wann?; lies „в ты́сяча две́сти три́дцать седьмо́м году́“
из сте́пи | aus der Steppe | Genitiv, denn so verlangt es из (woher?): степь → из сте́пи
пришли́ | kamen | vollendet, von прийти́; Mehrzahl
монго́лы | die Mongolen | Nominativ Plural, das Subjekt; steht hier hinter dem Verb
Их хан | ihr Khan (war) | их = „ihr“ (von den Mongolen), ändert sich nie; „war“ entfällt hier
Баты́й | Batu | Nominativ; so heißt Batu auf Russisch
# mongoly/ryazan
Зимо́й | im Winter | Instrumental ohne Präposition, denn wann?: зима́ → зимо́й
они́ сожгли́ | brannten sie nieder | vollendet, von сжечь (verbrennen); Mehrzahl
Ряза́нь | Rjasan | Akkusativ, denn wen oder was?; weiblich auf -ь, wie der Nominativ
а в 1240 году́ | und im Jahr 1240 | а führt Neues ein; Präpositiv (wann?); lies „в ты́сяча две́сти сороково́м году́“
Ки́ев | Kiew | Akkusativ, denn was noch?; das Verb сожгли́ denkt man sich dazu
# mongoly/nevsky
В 1242 году́ | im Jahr 1242 | Präpositiv, denn wann?; lies „в ты́сяча две́сти со́рок второ́м году́“
Алекса́ндр Не́вский | Alexander Newski | Nominativ, das Subjekt; Не́вский = „der von der Newa“
победи́л | besiegte | vollendet, von победи́ть
ры́царей | die Ritter | Akkusativ Plural, denn wen?; bei Personen wie der Genitiv: ры́царь → ры́царей
на Чудско́м о́зере | auf dem Peipussee | Präpositiv, denn wo?: Чудско́е о́зеро → на Чудско́м о́зере
# mongoly/dan
Ру́сские князья́ | die russischen Fürsten | Nominativ Plural, das Subjekt; Einzahl: князь
плати́ли | zahlten | unvollendet, denn immer wieder; von плати́ть
дань | Tribut | Akkusativ, denn wen oder was?; weiblich auf -ь, wie der Nominativ
Золото́й Орде́ | der Goldenen Horde | Dativ, denn wem?: Золота́я Орда́ → Золото́й Орде́
# mongoly/kulikovo
В 1380 году́ | im Jahr 1380 | Präpositiv, denn wann?; lies „в ты́сяча три́ста восьмидеся́том году́“
Дми́трий Донско́й | Dmitri Donskoi | Nominativ, das Subjekt; Донско́й = „der vom Don“
победи́л | siegte | vollendet, von победи́ть; hier ohne Objekt
на Кулико́вом по́ле | auf dem Kulikowo-Feld | Präpositiv, denn wo?: Кулико́во по́ле → на Кулико́вом по́ле
# mongoly/ugra
В 1480 году́ | im Jahr 1480 | Präpositiv, denn wann?; lies „в ты́сяча четы́реста восьмидеся́том году́“
Ива́н Тре́тий | Iwan III. | Nominativ, das Subjekt; wörtlich „Iwan der Dritte“
стоя́л | stand | unvollendet: ein Zustand, der andauerte; von стоя́ть
с а́рмией | mit seiner Armee | Instrumental, denn с = „mit“: а́рмия → с а́рмией
у реки́ Угры́ | am Fluss Ugra | Genitiv, denn so verlangt es у (bei, an): река́ Угра́ → у реки́ Угры́
Орда́ | die Horde | Nominativ, das Subjekt
ушла́ | zog ab | vollendet, von уйти́; weiblich wegen Орда́
# nevskiy/neva
В 1240 году́ | im Jahr 1240 | Präpositiv, denn wann?; lies „в ты́сяча две́сти сороково́м году́“
шве́ды | die Schweden | Nominativ Plural, das Subjekt; Einzahl: швед
вошли́ | fuhren hinein | vollendet, von войти́; wörtlich „sie gingen hinein“
в Неву́ | in die Newa | Akkusativ, denn wohin?: Нева́ → в Неву́
Алекса́ндр | Alexander | Nominativ, das Subjekt (wer siegt?)
их победи́л | besiegte sie | их ist Akkusativ (wen?) von они́; победи́ть ist vollendet
# nevskiy/pskov
Ры́цари | Ritter | Nominativ Plural, das Subjekt; Einzahl: ры́царь
из Ливо́нии | aus Livland | Genitiv, denn so verlangt es из (woher?): Ливо́ния → из Ливо́нии
взя́ли | nahmen ein | vollendet, von взять (nehmen); Mehrzahl
Псков | Pskow | Akkusativ, denn wen oder was?; sieht aus wie der Nominativ
# nevskiy/vozvrat
Новгоро́дцы | die Nowgoroder | Nominativ Plural, das Subjekt; Einzahl: новгоро́дец
попроси́ли | baten | vollendet, von попроси́ть
Алекса́ндра | Alexander | Akkusativ, denn wen bittet man?; bei Personen wie der Genitiv
верну́ться | zurückzukehren | Infinitiv, denn worum bittet man?; vollendet, -ся gehört zum Verb
Он освободи́л | er befreite | vollendet, von освободи́ть
Псков | Pskow | Akkusativ, denn wen oder was?; wie der Nominativ
# nevskiy/led
Весно́й 1242 го́да | im Frühjahr 1242 | весно́й: Instrumental (wann?); Jahr im Genitiv: „ты́сяча две́сти со́рок второ́го го́да“
ру́сские | die Russen | Nominativ Plural, das Subjekt
и ры́цари | und die Ritter | ebenfalls Subjekt, Nominativ Plural
вста́ли | stellten sich auf | vollendet, von встать (sich hinstellen); Mehrzahl
на льду́ | auf dem Eis | Präpositiv, denn wo?; лёд hat hier die Sonderendung -у́: на льду́
Чудско́го о́зера | des Peipussees | Genitiv, denn wessen Eis?: Чудско́е о́зеро → Чудско́го о́зера
Би́тва | die Schlacht | Nominativ, das Subjekt; weiblich
была́ тяжёлая | war schwer | была́ und тяжёлая sind weiblich wegen би́тва
Ры́цари | die Ritter | Nominativ Plural, das Subjekt
отступи́ли | zogen sich zurück | vollendet, von отступи́ть; Mehrzahl auf -ли
# nevskiy/orda
Алекса́ндр | Alexander | Nominativ, das Subjekt
е́здил | reiste (hin und zurück) | е́здить = fahren und wiederkommen (oder mehrmals)
к хану́ | zum Khan | Dativ, denn so verlangt es к (zu wem?): хан → к хану́
в Орду́ | in die Horde | Akkusativ, denn wohin?: Орда́ → в Орду́
В 1263 году́ | im Jahr 1263 | Präpositiv, denn wann?; lies „в ты́сяча две́сти шестьдеся́т тре́тьем году́“
он у́мер | starb er | vollendet, von умере́ть; männliche Form (eine Frau: умерла́)
# nevskiy/kino
В 1938 году́ | im Jahr 1938 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т три́дцать восьмо́м году́“
Эйзенште́йн | Eisenstein | Nominativ, das Subjekt (wer?)
снял фильм | drehte einen Film | снять фильм = einen Film drehen; фильм ist Akkusativ (was?)
об Алекса́ндре Не́вском | über Alexander Newski | Präpositiv, denn о = „über“ (vor Vokal: об): Алекса́ндре Не́вском
Му́зыку | die Musik | Akkusativ, denn wen oder was?: му́зыка → му́зыку; steht zur Betonung vorne
написа́л | schrieb | vollendet, denn das Werk ist fertig; von написа́ть
Проко́фьев | Prokofjew | Nominativ, das Subjekt (wer?)
# groznyy/sammeln
Москва́ | Moskau | Nominativ, das Subjekt; weiblich
собира́ла | sammelte | unvollendet, denn es dauerte lange; weibliche Form von собира́ть
ру́сские зе́мли | die russischen Länder | Akkusativ Plural, denn wen oder was?; Einzahl: земля́
# groznyy/krone
В 1547 году́ | im Jahr 1547 | Präpositiv, denn wann?; lies „в ты́сяча пятьсо́т со́рок седьмо́м году́“
Ива́н Четвёртый | Iwan IV. | Nominativ, das Subjekt; wörtlich „Iwan der Vierte“
стал | wurde | vollendet, von стать (werden)
царём | zum Zaren | Instrumental, denn so verlangt es стать: царь → царём
# groznyy/kazan
В 1552 году́ | im Jahr 1552 | Präpositiv, denn wann?; lies „в ты́сяча пятьсо́т пятьдеся́т второ́м году́“
ру́сские | die Russen | Nominativ Plural, das Subjekt
взя́ли | nahmen ein | vollendet, von взять (nehmen)
Каза́нь | Kasan | Akkusativ, denn wen oder was?; weiblich auf -ь, wie der Nominativ
# groznyy/sobor
В Москве́ | in Moskau | Präpositiv, denn wo?: Москва́ → в Москве́
постро́или | baute man | „sie“-Form ohne Subjekt = „man“; vollendet, von постро́ить
собо́р | die Kathedrale | Akkusativ, denn wen oder was?; wie der Nominativ
Васи́лия Блаже́нного | des seligen Basilius | Genitiv, denn wessen Kathedrale?: Васи́лий Блаже́нный → Васи́лия Блаже́нного
# groznyy/opritschnina
Чёрные вса́дники | schwarze Reiter | Nominativ Plural, das Subjekt; Einzahl: вса́дник
е́здили | ritten (umher) | е́здить = hin und her, immer wieder; auch für Reiter
по стране́ | durch das Land | Dativ, denn по = „durch, umher in“: страна́ → по стране́
Лю́ди | die Menschen | Nominativ Plural; die Einzahl heißt челове́к
боя́лись | hatten Angst | unvollendet: ein dauernder Zustand; von боя́ться
# groznyy/nachfolger
В 1581 году́ | im Jahr 1581 | Präpositiv, denn wann?; lies „в ты́сяча пятьсо́т во́семьдесят пе́рвом году́“
у́мер | starb | vollendet, von умере́ть; männliche Form
ста́рший сын | der älteste Sohn | Nominativ, das Subjekt; steht hier hinter dem Verb
царя́ | des Zaren | Genitiv, denn wessen Sohn?: царь → царя́
Дина́стия | die Dynastie | Nominativ, das Subjekt; weiblich
Рю́риковичей | der Rjurikiden | Genitiv Plural, denn wessen Dynastie?; Einzahl: Рю́рикович
ко́нчилась | endete | vollendet, von ко́нчиться; weiblich wegen дина́стия
по́зже | später | Steigerung von по́здно (spät)
# smuta/zar
В 1598 году́ | im Jahr 1598 | Präpositiv, denn wann?; lies „в ты́сяча пятьсо́т девяно́сто восьмо́м году́“
у́мер | starb | vollendet, von умере́ть; männliche Form
царь Фёдор | Zar Fjodor | Nominativ, das Subjekt (wer?)
У него́ | er (hatte) | Genitiv, denn so verlangt es у (bei): он → у него́, gesprochen „нево́“
не́ было | (hatte) keinen | „es gab nicht“; in der Verneinung immer бы́ло, betont auf не́
сы́на | Sohn | Genitiv, denn was fehlt, steht nach не́ было im Genitiv: сын → сы́на
# smuta/golod
Три го́да | drei Jahre lang | Akkusativ der Dauer (wie lange?); nach три steht го́да
был го́лод | herrschte Hunger | wörtlich „war Hunger“; был ist männlich wegen го́лод
У люде́й | die Menschen (hatten) | Genitiv Plural, denn so verlangt es у: лю́ди → у люде́й
не́ было | (hatten) kein | „es gab nicht“; in der Verneinung immer бы́ло, betont auf не́
хле́ба | Brot | Genitiv, denn was fehlt, steht nach не́ было im Genitiv: хлеб → хле́ба
# smuta/samozvanets
Пото́м | dann | Zeitangabe: danach
пришёл | kam | vollendet, von прийти́; männliche Vergangenheit
челове́к | ein Mann | Nominativ, das Subjekt; wörtlich „ein Mensch“
и сказа́л | und sagte | vollendet, von сказа́ть
«Я сын | ich bin der Sohn | Nominativ; „bin“ entfällt
Ива́на Гро́зного!» | Iwans des Schrecklichen | Genitiv, denn wessen Sohn?: Ива́н Гро́зный → Ива́на Гро́зного (spr. „…во“)
# smuta/polaki
В Москве́ | in Moskau | Präpositiv, denn wo?: Москва́ → в Москве́
бы́ли | waren | Vergangenheit von быть (sein), Mehrzahl
по́льские солда́ты | polnische Soldaten | Nominativ Plural, das Subjekt; Einzahl: солда́т
Они́ жи́ли | sie wohnten | unvollendet: ein dauernder Zustand; von жить
в Кремле́ | im Kreml | Präpositiv, denn wo?: Кремль → в Кремле́
# smuta/minin
Ми́нин и Пожа́рский | Minin und Poscharski | Nominativ, zwei Personen als Subjekt
собра́ли | stellten auf | vollendet, von собра́ть (sammeln); Mehrzahl
а́рмию | ein Heer | Akkusativ, denn wen oder was?: а́рмия → а́рмию
В 1612 году́ | im Jahr 1612 | Präpositiv, denn wann?; lies „в ты́сяча шестьсо́т двена́дцатом году́“
они́ освободи́ли | befreiten sie | vollendet, von освободи́ть
Москву́ | Moskau | Akkusativ, denn wen oder was?: Москва́ → Москву́
# smuta/romanov
В 1613 году́ | im Jahr 1613 | Präpositiv, denn wann?; lies „в ты́сяча шестьсо́т трина́дцатом году́“
царём | Zar | Instrumental, denn so verlangt es стать: царь → царём; steht zur Betonung vorne
стал | wurde | vollendet, von стать (werden)
Михаи́л Рома́нов | Michail Romanow | Nominativ, das Subjekt (wer wurde Zar?)
Ему́ бы́ло | er war (… alt) | beim Alter steht die Person im Dativ (он → ему́); бы́ло = „es war“
шестна́дцать лет | sechzehn Jahre | nach 5 bis 20 steht лет (Genitiv Plural von год)
# pyotr/gollandiya
В 1697 году́ | im Jahr 1697 | Präpositiv, denn wann?; lies „в ты́сяча шестьсо́т девяно́сто седьмо́м году́“
царь Пётр | Zar Peter | Nominativ, das Subjekt (wer?)
пое́хал | reiste | vollendet, von пое́хать (losfahren)
в Голла́ндию | nach Holland | Akkusativ, denn wohin?: Голла́ндия → в Голла́ндию
Там | dort | Ort (wo?)
он сам | er selbst | сам = selbst, männliche Form
стро́ил | baute (mit) | unvollendet: die Arbeit selbst zählt; von стро́ить
корабли́ | Schiffe | Akkusativ Plural, denn wen oder was?; Einzahl: кора́бль
# pyotr/borody
Пётр сам | Peter eigenhändig | Nominativ, das Subjekt; сам = selbst
отре́зал | schnitt ab | vollendet, von отре́зать (betont wie „отре́жу“)
боя́рам | den Bojaren | Dativ Plural, denn wem?; Einzahl: боя́рин
бо́роды | die Bärte | Akkusativ Plural, denn wen oder was?; Einzahl: борода́
Кто хоте́л | wer wollte | nach кто steht die männliche Form; unvollendet, von хоте́ть
носи́ть бо́роду | einen Bart tragen | Infinitiv nach хоте́ть; бо́роду ist Akkusativ (was?): борода́ → бо́роду
до́лжен был плати́ть | musste zahlen | до́лжен = muss, был macht es zur Vergangenheit; danach Infinitiv
нало́г | Steuern | Akkusativ, denn wen oder was?; Einzahl, wörtlich „eine Steuer“
# pyotr/peterburg
В 1703 году́ | im Jahr 1703 | Präpositiv, denn wann?; lies „в ты́сяча семьсо́т тре́тьем году́“
Пётр основа́л | gründete Peter | vollendet, von основа́ть
го́род | eine Stadt | Akkusativ, denn wen oder was?; wie der Nominativ
на боло́те | im Sumpf | Präpositiv, denn wo?: боло́то → на боло́те; bei боло́то sagt man на
Мно́гие рабо́чие | viele Arbeiter | Nominativ Plural, das Subjekt; рабо́чий sieht aus wie ein Adjektiv
там у́мерли | starben dort | vollendet, von умере́ть; Mehrzahl
# pyotr/poltava
В 1709 году́ | im Jahr 1709 | Präpositiv, denn wann?; lies „в ты́сяча семьсо́т девя́том году́“
ру́сские | die Russen | Nominativ Plural, das Subjekt
победи́ли | besiegten | vollendet, von победи́ть
шве́дов | die Schweden | Akkusativ Plural, denn wen?; bei Personen wie der Genitiv: швед → шве́дов
под Полта́вой | bei Poltawa | Instrumental, denn под = „bei, nahe“ (wo?): Полта́ва → под Полта́вой
# pyotr/stolitsa
С 1712 го́да | seit 1712 | Genitiv, denn с = „seit“; lies „с ты́сяча семьсо́т двена́дцатого го́да“
Петербу́рг был | war Petersburg | Петербу́рг ist das Subjekt; был = war, männlich
столи́цей | die Hauptstadt | Instrumental, denn nach был für eine Zeit lang: столи́ца → столи́цей
Росси́и | Russlands | Genitiv, denn wessen Hauptstadt?: Росси́я → Росси́и
Го́род стал | die Stadt wurde | го́род ist das Subjekt; стал ist vollendet, von стать
«окно́м | zum „Fenster | Instrumental, denn so verlangt es стать: окно́ → окно́м
в Евро́пу» | nach Europa“ | Akkusativ, denn wohin geht der Blick?: Евро́па → в Евро́пу
# pyotr/imperator
В 1721 году́ | im Jahr 1721 | Präpositiv, denn wann?; lies „в ты́сяча семьсо́т два́дцать пе́рвом году́“
Пётр стал | wurde Peter | vollendet, von стать (werden)
импера́тором | Kaiser | Instrumental, denn so verlangt es стать: импера́тор → импера́тором
Росси́я ста́ла | Russland wurde | weibliche Form, denn Росси́я ist weiblich
импе́рией | ein Kaiserreich | Instrumental, denn so verlangt es стать: импе́рия → импе́рией
# ekaterina/printsessa
Софи́я была́ | Sophie war | weibliche Vergangenheit von быть (sein)
неме́цкой принце́ссой | eine deutsche Prinzessin | Instrumental, denn nach была́ für einen früheren Zustand: неме́цкая принце́сса
В 1744 году́ | im Jahr 1744 | Präpositiv, denn wann?; lies „в ты́сяча семьсо́т со́рок четвёртом году́“
она́ прие́хала | kam sie | vollendet, von прие́хать (angefahren kommen)
в Росси́ю | nach Russland | Akkusativ, denn wohin?: Росси́я → в Росси́ю
# ekaterina/perevorot
В 1762 году́ | im Jahr 1762 | Präpositiv, denn wann?; lies „в ты́сяча семьсо́т шестьдеся́т второ́м году́“
солда́ты помогли́ | halfen die Soldaten | vollendet, von помо́чь (helfen); Mehrzahl
Екатери́не | Katharina | Dativ, denn помо́чь verlangt wem?: Екатери́на → Екатери́не
Она́ ста́ла | sie wurde | vollendet, von стать (werden), weibliche Form
императри́цей | Kaiserin | Instrumental, denn so verlangt es стать: императри́ца → императри́цей
# ekaterina/voltaire
Она́ писа́ла | sie schrieb | unvollendet, denn immer wieder; von писа́ть
пи́сьма | Briefe | Akkusativ Plural, denn wen oder was?; Einzahl: письмо́
Вольте́ру | an Voltaire | Dativ, denn wem?: Вольте́р → Вольте́ру
и собира́ла | und sammelte | unvollendet: eine Gewohnheit; von собира́ть
карти́ны | Gemälde | Akkusativ Plural, denn wen oder was?; Einzahl: карти́на
# ekaterina/kolonisty
В 1763 году́ | im Jahr 1763 | Präpositiv, denn wann?; lies „в ты́сяча семьсо́т шестьдеся́т тре́тьем году́“
она́ пригласи́ла | lud sie ein | vollendet, von пригласи́ть; weibliche Form
не́мцев | Deutsche | Akkusativ Plural, denn wen?; bei Personen wie der Genitiv: не́мец → не́мцев
на Во́лгу | an die Wolga | Akkusativ, denn wohin?: Во́лга → на Во́лгу
Они́ получи́ли | sie bekamen | vollendet, von получи́ть
зе́млю | Land | Akkusativ, denn wen oder was?: земля́ → зе́млю
# ekaterina/pugachev
В 1773 году́ | im Jahr 1773 | Präpositiv, denn wann?; lies „в ты́сяча семьсо́т се́мьдесят тре́тьем году́“
Пугачёв повёл | führte Pugatschow | vollendet, von повести́ (losführen)
крепостны́х | Leibeigene | Akkusativ Plural, denn wen?; bei Personen wie der Genitiv: крепостны́е → крепостны́х
на войну́ | in den Krieg | Akkusativ, denn wohin?: война́ → на войну́
Но они́ | aber sie | но = aber
проигра́ли | verloren | vollendet, von проигра́ть; Mehrzahl auf -ли
# ekaterina/rossiya
Росси́я ста́ла | Russland wurde | weibliche Form von стать (werden)
бо́льше | größer | Steigerung von большо́й (groß); ändert sich nie
Она́ взяла́ | es nahm | она́, denn Росси́я ist weiblich; vollendet, von взять
Крым | die Krim | Akkusativ, denn wen oder was?; auf Russisch männlich, wie der Nominativ
и часть По́льши | und einen Teil Polens | часть ist Akkusativ (was?); По́льши ist Genitiv (Teil wovon?)
# voyna1812/armiya
В ию́не 1812 го́да | im Juni 1812 | ию́не: Präpositiv (wann?); Jahr im Genitiv: „ты́сяча восемьсо́т двена́дцатого го́да“
Наполео́н перешёл | überschritt Napoleon | vollendet, von перейти́; пере- = „hinüber“
грани́цу | die Grenze | Akkusativ, denn wen oder was?: грани́ца → грани́цу
Росси́и | Russlands | Genitiv, denn wessen Grenze?: Росси́я → Росси́и
С ним | mit ihm | Instrumental, denn с = „mit“: он → с ним
шла | zog | unvollendet: war unterwegs; weibliche Vergangenheit von идти́
огро́мная а́рмия | ein riesiges Heer | Nominativ, das Subjekt; steht hier hinter dem Verb
# voyna1812/borodino
Под Бородино́м | bei Borodino | Instrumental, denn под = „bei, nahe“ (wo?): Бородино́ → под Бородино́м
была́ | fand statt | wörtlich „war“; weiblich wegen би́тва
огро́мная би́тва | eine riesige Schlacht | Nominativ, das Subjekt
Ты́сячи | Tausende | Nominativ Plural, das Subjekt; Einzahl: ты́сяча
солда́т | (von) Soldaten | Genitiv Plural, denn Tausende wovon?; sieht aus wie die Einzahl
поги́бли | starben (im Kampf) | vollendet, von поги́бнуть = gewaltsam ums Leben kommen
с обе́их сторо́н | auf beiden Seiten | Genitiv Plural, denn с = „von … her“; сторона́ ist weiblich, darum обе́их
# voyna1812/moskva
Наполео́н вошёл | Napoleon zog ein | vollendet, von войти́ (hineingehen)
в пусто́й го́род | in die leere Stadt | Akkusativ, denn wohin?; bei Dingen (männlich) wie der Nominativ
Москва́ | Moskau | Nominativ, das Subjekt; weiblich
загоре́лась | begann zu brennen | vollendet, von загоре́ться; за- = es fing an
# voyna1812/otstuplenie
Францу́зы | die Franzosen | Nominativ Plural, das Subjekt; Einzahl: францу́з
шли наза́д | zogen zurück | unvollendet: waren unterwegs; von идти́; наза́д = zurück
по снегу́ | durch den Schnee | Dativ, denn по = „über, durch“: снег → по снегу́ (auch „по сне́гу“)
Мно́гие | viele | Nominativ Plural, das Subjekt: viele (Menschen)
у́мерли | starben | vollendet, von умере́ть; Mehrzahl
от хо́лода | an Kälte | Genitiv, denn от nennt die Ursache: хо́лод → от хо́лода
и го́лода | und Hunger | ebenfalls Genitiv nach от: го́лод → го́лода
# voyna1812/berezina
У реки́ Березины́ | an der Beresina | Genitiv, denn so verlangt es у (bei, an): река́ Березина́
францу́зы потеря́ли | verloren die Franzosen | vollendet, von потеря́ть (etwas oder jemanden verlieren)
ещё мно́го | noch viele | ещё = noch; мно́го = viel, danach Genitiv
люде́й | Menschen | Genitiv Plural, denn so verlangt es мно́го: лю́ди → люде́й
Домо́й | nach Hause | wohin?; „zu Hause“ (wo?) heißt до́ма
верну́лись | kehrten zurück | vollendet, von верну́ться; -сь gehört zum Verb
немно́гие | nur wenige | Nominativ Plural, das Subjekt; Gegenteil von мно́гие
# voyna1812/parizh
В 1814 году́ | im Jahr 1814 | Präpositiv, denn wann?; lies „в ты́сяча восемьсо́т четы́рнадцатом году́“
ру́сские солда́ты | russische Soldaten | Nominativ Plural, das Subjekt
вошли́ | zogen ein | vollendet, von войти́ (hineingehen)
в Пари́ж | in Paris | Akkusativ, denn wohin?; wie der Nominativ
Наполео́н проигра́л | Napoleon verlor | vollendet, von проигра́ть (ein Spiel, einen Krieg verlieren)
войну́ | den Krieg | Akkusativ, denn wen oder was?: война́ → войну́
# krepostnoe/pole
Крепостны́е | die Leibeigenen | Nominativ Plural, das Subjekt; Einzahl: крепостно́й
рабо́тали | arbeiteten | unvollendet: immer, auf Dauer; von рабо́тать
на по́ле | auf dem Feld | Präpositiv, denn wo?; по́ле → на по́ле (hier gleiche Form)
Земля́ | das Land | Nominativ, das Subjekt; weiblich
принадлежа́ла | gehörte | unvollendet: ein Zustand; weibliche Form wegen земля́
поме́щику | dem Gutsherrn | Dativ, denn wem gehört es?: поме́щик → поме́щику
# krepostnoe/dekabristy
В 1825 году́ | im Jahr 1825 | Präpositiv, denn wann?; lies „в ты́сяча восемьсо́т два́дцать пя́том году́“
офице́ры вы́шли | gingen Offiziere hinaus | vollendet, von вы́йти; вы- = „hinaus“
на пло́щадь | auf den Platz | Akkusativ, denn wohin?; weiblich auf -ь, wie der Nominativ
Царь Никола́й I | Zar Nikolaus I. | Nominativ, das Subjekt; lies „Никола́й Пе́рвый“
подави́л | schlug nieder | vollendet, von подави́ть (unterdrücken)
восста́ние | den Aufstand | Akkusativ, denn wen oder was?; sächlich, wie der Nominativ
# krepostnoe/manifest
В 1861 году́ | im Jahr 1861 | Präpositiv, denn wann?; lies „в ты́сяча восемьсо́т шестьдеся́т пе́рвом году́“
царь Алекса́ндр II | Zar Alexander II. | Nominativ, das Subjekt; lies „Алекса́ндр Второ́й“
дал | gab | vollendet, von дать (geben)
крестья́нам | den Bauern | Dativ Plural, denn wem?; Einzahl: крестья́нин
свобо́ду | die Freiheit | Akkusativ, denn wen oder was?: свобо́да → свобо́ду
Но за зе́млю | aber für das Land | за = „für“ (bezahlen für) + Akkusativ: земля́ → за зе́млю
они́ до́лго плати́ли | zahlten sie lange | unvollendet, denn wie lange?; von плати́ть
# krepostnoe/attentat
В 1881 году́ | im Jahr 1881 | Präpositiv, denn wann?; lies „в ты́сяча восемьсо́т во́семьдесят пе́рвом году́“
террори́сты бро́сили | warfen Terroristen | vollendet, von бро́сить (werfen)
бо́мбу | eine Bombe | Akkusativ, denn wen oder was?: бо́мба → бо́мбу
в царя́ | auf den Zaren | в + Akkusativ = auf ein Ziel; bei Personen wie der Genitiv: царь → царя́
Алекса́ндр II у́мер | Alexander II. starb | vollendet, von умере́ть; lies „Алекса́ндр Второ́й“
# krepostnoe/doroga
В 1891 году́ | im Jahr 1891 | Präpositiv, denn wann?; lies „в ты́сяча восемьсо́т девяно́сто пе́рвом году́“
на́чали стро́ить | begann man zu bauen | „sie“-Form = „man“; nach нача́ть steht der unvollendete Infinitiv
Транссиби́рскую | die Transsibirische | Akkusativ weiblich, passt zu доро́гу
желе́зную доро́гу | Eisenbahn | Akkusativ, denn was baut man?: желе́зная доро́га, wörtlich „eiserner Weg“
Росли́ | (es) wuchsen | unvollendet: nach und nach; von расти́
фа́брики и города́ | Fabriken und Städte | Nominativ Plural, das Subjekt; Einzahl: фа́брика, го́род
# krepostnoe/knigi
Толсто́й | Tolstoi | Nominativ, Subjekt
Достое́вский и Че́хов | Dostojewski und Tschechow | Nominativ, ebenfalls Subjekt
писа́ли | schrieben | unvollendet: ihre Tätigkeit; von писа́ть
вели́кие кни́ги | große Bücher | Akkusativ Plural, denn wen oder was?; вели́кий = bedeutend
Их чита́ют | man liest sie | их: Akkusativ (wen oder was?) von они́; „sie“-Form ohne Subjekt = „man“
во всём ми́ре | auf der ganzen Welt | Präpositiv, denn wo?: весь мир → во всём ми́ре
# revolyutsiya/krovavoe
В 1905 году́ | im Jahr 1905 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т пя́том году́“
рабо́чие пошли́ | gingen Arbeiter | vollendet, von пойти́ (losgehen)
к царю́ | zum Zaren | Dativ, denn so verlangt es к (zu wem?): царь → к царю́
с про́сьбой | mit einer Bitte | Instrumental, denn с = „mit“: про́сьба → с про́сьбой
Солда́ты | Soldaten | Nominativ Plural, das Subjekt
стреля́ли в люде́й | schossen auf die Menschen | стреля́ть в + Akkusativ = auf jemanden schießen; лю́ди → в люде́й
# revolyutsiya/krieg
В 1914 году́ | im Jahr 1914 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т четы́рнадцатом году́“
начала́сь | begann | vollendet, von нача́ться; weiblich wegen война́
пе́рвая мирова́я война́ | der Erste Weltkrieg | Nominativ, das Subjekt; война́ ist weiblich
Миллио́ны солда́т | Millionen Soldaten | миллио́ны ist das Subjekt; солда́т ist Genitiv Plural (wovon?)
пошли́ | gingen | vollendet, von пойти́ (losgehen)
на фронт | an die Front | Akkusativ, denn wohin?; фронт ist männlich
# revolyutsiya/fevral
В феврале́ 1917 го́да | im Februar 1917 | февра́ль → в феврале́ (wann?); Jahr im Genitiv: „ты́сяча девятьсо́т семна́дцатого го́да“
же́нщины | die Frauen | Nominativ Plural, das Subjekt
в Петрогра́де | in Petrograd | Präpositiv, denn wo?: Петрогра́д → в Петрогра́де
тре́бовали | forderten | unvollendet: es dauerte an; von тре́бовать
хле́ба | Brot | Genitiv, denn so verlangt es тре́бовать bei Unbestimmtem: хлеб → хле́ба
Царь Никола́й II | Zar Nikolaus II. | Nominativ, das Subjekt; lies „Никола́й Второ́й“
отказа́лся от вла́сти | verzichtete auf die Macht | отказа́ться от + Genitiv = verzichten auf: власть → от вла́сти
# revolyutsiya/aurora
В октябре́ 1917 го́да | im Oktober 1917 | октя́брь → в октябре́ (wann?); Jahr im Genitiv: „…семна́дцатого го́да“
большевики́ с Ле́ниным | die Bolschewiki mit Lenin | с = „mit“ + Instrumental: Ле́нин → с Ле́ниным
взя́ли власть | ergriffen die Macht | feste Wendung; власть ist Akkusativ (was?); vollendet, von взять
Кре́йсер «Авро́ра» | der Kreuzer „Aurora“ | Nominativ, das Subjekt; кре́йсер ist männlich
стоя́л | lag (vor Anker) | wörtlich „stand“: Schiffe „stehen“ auf Russisch
на Неве́ | auf der Newa | Präpositiv, denn wo?: Нева́ → на Неве́
# revolyutsiya/zimniy
Но́чью | nachts | Instrumental ohne Präposition, denn wann?: ночь → но́чью
они́ взя́ли | nahmen sie ein | vollendet, von взять (nehmen)
Зи́мний дворе́ц | den Winterpalast | Akkusativ, denn wen oder was?; wie der Nominativ; зи́мний = Winter-
Штурм был | der Sturm war | штурм ist das Subjekt, männlich
небольши́м | klein | Instrumental, denn nach был ist das möglich: небольшо́й → небольши́м
поги́бло | es starben | vollendet, von поги́бнуть; nach ма́ло steht die „es“-Form
ма́ло люде́й | wenige Menschen | ма́ло verlangt den Genitiv Plural: лю́ди → люде́й
# revolyutsiya/semya
В 1918 году́ | im Jahr 1918 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т восемна́дцатом году́“
большевики́ уби́ли | töteten die Bolschewiki | vollendet, von уби́ть
в Екатеринбу́рге | in Jekaterinburg | Präpositiv, denn wo?: Екатеринбу́рг → в Екатеринбу́рге
бы́вшего царя́ | den früheren Zaren | Akkusativ, denn wen?; bei Personen wie der Genitiv: бы́вший царь
и его́ семью́ | und seine Familie | семью́ ist Akkusativ (wen?) von семья́; его́ = „sein“, gesprochen „ево́“
# sssr/moskva
В 1918 году́ | im Jahr 1918 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т восемна́дцатом году́“
Москва́ опя́ть ста́ла | wurde Moskau wieder | ста́ла ist weiblich wegen Москва́; опя́ть = wieder
столи́цей | Hauptstadt | Instrumental, denn so verlangt es стать: столи́ца → столи́цей
Прави́тельство | die Regierung | Nominativ, das Subjekt; sächlich
перее́хало | zog um | vollendet, von перее́хать; sächliche Form auf -ло
в Кремль | in den Kreml | Akkusativ, denn wohin?; wie der Nominativ
# sssr/voyna
С 1918 го́да | seit 1918 | Genitiv, denn с = „seit“; lies „с ты́сяча девятьсо́т восемна́дцатого го́да“
кра́сные | die Roten | Nominativ Plural, das Subjekt
воева́ли | kämpften (im Krieg) | unvollendet: es dauerte; von воева́ть (Krieg führen)
с бе́лыми | gegen die Weißen | Instrumental, denn воева́ть с = Krieg führen mit, gegen
Ру́сские | Russen | Nominativ Plural, das Subjekt
стреля́ли в ру́сских | schossen auf Russen | стреля́ть в + Akkusativ; bei Personen wie der Genitiv: ру́сских
# sssr/nep
В 1921 году́ | im Jahr 1921 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т два́дцать пе́рвом году́“
был го́лод | gab es Hunger | wörtlich „war Hunger“; был ist männlich wegen го́лод
Тогда́ | damals | Zeitangabe (wann?)
Ле́нин разреши́л | erlaubte Lenin | vollendet, von разреши́ть
ча́стную торго́влю | den Privathandel | Akkusativ, denn wen oder was?: ча́стная торго́вля → ча́стную торго́влю
# sssr/sssr
В конце́ 1922 го́да | Ende 1922 | в конце́ (коне́ц, wann?) + Genitiv: „ты́сяча девятьсо́т два́дцать второ́го го́да“
четы́ре респу́блики | vier Republiken | nach четы́ре steht der Genitiv Singular: респу́блика → респу́блики
объедини́лись | schlossen sich zusammen | vollendet, von объедини́ться; -сь = „sich“
Так | so | auf diese Weise
появи́лся СССР | entstand die UdSSR | wörtlich „erschien“; СССР ist männlich (сою́з = Union)
# sssr/lenin
В январе́ 1924 го́да | im Januar 1924 | янва́рь → в январе́ (wann?); Jahr im Genitiv: „…два́дцать четвёртого го́да“
Ле́нин у́мер | starb Lenin | vollendet, von умере́ть
Его́ те́ло | seinen Körper | Akkusativ, denn wen oder was?; те́ло ist sächlich; его́ gesprochen „ево́“
положи́ли | legte man | „sie“-Form ohne Subjekt = „man“; vollendet, von положи́ть
в мавзоле́й | in ein Mausoleum | Akkusativ, denn wohin?; wie der Nominativ
на Кра́сной пло́щади | auf dem Roten Platz | Präpositiv, denn wo?: Кра́сная пло́щадь → на Кра́сной пло́щади
# sssr/kampf
Ста́лин и Тро́цкий | Stalin und Trotzki | Nominativ, zwei Personen als Subjekt
боро́лись за власть | kämpften um die Macht | боро́ться за + Akkusativ = kämpfen um; unvollendet: es dauerte
Ста́лин победи́л | Stalin gewann | vollendet, denn der Kampf war entschieden; von победи́ть
# stalin/plan
Ста́лин объяви́л | Stalin verkündete | vollendet, von объяви́ть
пятиле́тний план | einen Fünfjahrplan | Akkusativ, denn wen oder was?; wie der Nominativ; пятиле́тний = Fünfjahres-
Росли́ | (es) wuchsen | unvollendet: nach und nach; von расти́
заво́ды | Fabriken | Nominativ Plural, das Subjekt; Einzahl: заво́д (Werk)
ша́хты | Bergwerke | Nominativ Plural; Einzahl: ша́хта
и но́вые города́ | und neue Städte | Nominativ Plural; Einzahl: го́род
# stalin/kolkhoz
Крестья́н | die Bauern | Akkusativ Plural, denn wen zwang man?; bei Personen wie der Genitiv
заста́вили | zwang man | „sie“-Form ohne Subjekt = „man“; vollendet, von заста́вить
отда́ть | abzugeben | Infinitiv nach заста́вить; vollendet
зе́млю и скот | Land und Vieh | Akkusativ, denn was abgeben?: земля́ → зе́млю; скот wie der Nominativ
в колхо́зы | in die Kolchosen | Akkusativ Plural, denn wohin?; Einzahl: колхо́з
Мно́гих | viele | Akkusativ, denn wen?; bei Personen wie der Genitiv: мно́гие → мно́гих
сосла́ли | verbannte man | „man“-Form; vollendet, von сосла́ть
в Сиби́рь | nach Sibirien | Akkusativ, denn wohin?; Сиби́рь ist weiblich
# stalin/golod
Был | es gab | wörtlich „war“; männlich wegen го́лод
стра́шный го́лод | eine furchtbare Hungersnot | Nominativ, das Subjekt
На Украи́не | in der Ukraine | Präpositiv, denn wo?; bei Украи́на hier на
в Казахста́не | in Kasachstan | Präpositiv, denn wo?: Казахста́н → в Казахста́не
и на Во́лге | und an der Wolga | Präpositiv, denn wo?: Во́лга → на Во́лге
у́мерли | starben | vollendet, von умере́ть; Mehrzahl wegen миллио́ны
миллио́ны люде́й | Millionen Menschen | миллио́ны ist das Subjekt; люде́й ist Genitiv Plural (wovon?)
# stalin/terror
В 1937 году́ | im Jahr 1937 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т три́дцать седьмо́м году́“
начался́ | begann | vollendet, von нача́ться; männlich wegen терро́р
Большо́й терро́р | der Große Terror | Nominativ, das Subjekt
Но́чью | nachts | Instrumental ohne Präposition, denn wann?: ночь → но́чью
чёрные маши́ны | schwarze Autos | Nominativ Plural, das Subjekt
увози́ли | holten ab | wörtlich „fuhren weg“; unvollendet, denn immer wieder; von увози́ть
люде́й | Menschen | Akkusativ Plural, denn wen?; bei Personen wie der Genitiv
# stalin/gulag
В 1937 и 1938 года́х | in den Jahren 1937 und 1938 | Präpositiv Plural (wann?); lies „…три́дцать седьмо́м и три́дцать восьмо́м года́х“
расстреля́ли | erschoss man | „sie“-Form ohne Subjekt = „man“; vollendet, von расстреля́ть
о́коло 700 ты́сяч | rund 700.000 | о́коло verlangt den Genitiv: „о́коло семисо́т ты́сяч“
челове́к | Menschen | nach Zahlen heißt der Genitiv Plural челове́к, nicht люде́й
Миллио́ны | Millionen | Akkusativ, denn wen schickte man?; wie der Nominativ
отпра́вили | schickte man | „man“-Form; vollendet, von отпра́вить
в лагеря́ | in Lager | Akkusativ Plural, denn wohin?; Einzahl: ла́герь
# stalin/pamyat
Сего́дня | heute | Zeitangabe; gesprochen „сево́дня“
лю́ди по́мнят | die Menschen erinnern sich an | по́мнить braucht keine Präposition; „sie erinnern sich“
жертв | die Opfer | Akkusativ Plural, denn wen?; hier wie bei Personen: же́ртва → жертв
Мандельшта́ма | Mandelstam | Akkusativ, denn an wen?; bei Männern wie der Genitiv: Мандельшта́м + -а
Мейерхо́льда | Meyerhold | Akkusativ (an wen?): Мейерхо́льд + -а
Флоре́нского | Florenski | Akkusativ (an wen?), Endung wie beim Adjektiv: Флоре́нский → Флоре́нского
и мно́гих други́х | und viele andere | Akkusativ (an wen?), bei Personen wie der Genitiv: мно́гие други́е
# voyna1941/pakt
В 1939 году́ | im Jahr 1939 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т три́дцать девя́том году́“
Ги́тлер и Ста́лин | Hitler und Stalin | Nominativ, zwei Personen als Subjekt
заключи́ли | schlossen | vollendet, von заключи́ть; Mehrzahl
догово́р | einen Vertrag | Akkusativ, denn wen oder was?; wie der Nominativ
# voyna1941/ueberfall
22 ию́ня 1941 го́да | am 22. Juni 1941 | Genitiv, denn Datum auf „wann?“: „два́дцать второ́го ию́ня … со́рок пе́рвого го́да“
Герма́ния напа́ла | überfiel Deutschland | vollendet, von напа́сть; weiblich wegen Герма́ния
на Сове́тский Сою́з | die Sowjetunion | напа́сть на + Akkusativ = überfallen; wie der Nominativ
# voyna1941/blokada
Блока́да | die Blockade | Nominativ, das Subjekt; weiblich
Ленингра́да | Leningrads | Genitiv, denn wessen Blockade?: Ленингра́д → Ленингра́да
дли́лась | dauerte | unvollendet, denn wie lange?; von дли́ться
872 дня | 872 Tage | letzte Ziffer 2, darum дня; lies „восемьсо́т се́мьдесят два дня“
Лю́ди получа́ли | die Menschen bekamen | unvollendet, denn jeden Tag neu; von получа́ть
125 грамм | 125 Gramm | lies „сто два́дцать пять грамм“; грамм = Genitiv Plural (auch гра́ммов)
хле́ба | Brot | Genitiv, denn Gramm wovon?: хлеб → хле́ба
в день | am Tag | в + Akkusativ bei „pro Zeit“: день → в день
# voyna1941/stalingrad
В Сталингра́де | bei Stalingrad | Präpositiv, denn wo?; wörtlich „in Stalingrad“
Кра́сная а́рмия | die Rote Armee | Nominativ, das Subjekt
окружи́ла | umzingelte | vollendet, von окружи́ть; weiblich wegen а́рмия
неме́цкую а́рмию | die deutsche Armee | Akkusativ, denn wen oder was?: неме́цкая а́рмия → неме́цкую а́рмию
# voyna1941/berlin
В Берли́не | in Berlin | Präpositiv, denn wo?: Берли́н → в Берли́не
война́ ко́нчилась | endete der Krieg | vollendet, von ко́нчиться; weiblich wegen война́
9 ма́я | der 9. Mai (ist) | lies „девя́тое ма́я“: Tag im Nominativ, Monat im Genitiv; „ist“ entfällt
День Побе́ды | der Tag des Sieges | Побе́ды ist Genitiv (Tag wessen?) von побе́да
# voyna1941/pamyat
Поги́бло | (es) starben | vollendet, von поги́бнуть; bei Zahlen oft die „es“-Form
о́коло 27 миллио́нов | etwa 27 Millionen | о́коло verlangt den Genitiv: „о́коло двадцати́ семи́ миллио́нов“
челове́к | Menschen | nach Zahlen heißt der Genitiv Plural челове́к, nicht люде́й
Лю́ди по́мнят | die Menschen erinnern sich | von по́мнить (sich erinnern, im Gedächtnis haben)
их | an sie | Akkusativ, denn an wen?; по́мнить braucht keine Präposition
# kosmos/otepel
Ста́лин у́мер | Stalin starb | vollendet, von умере́ть
в 1953 году́ | 1953 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т пятьдеся́т тре́тьем году́“
Пото́м | dann | Zeitangabe: danach
пришла́ | kam | vollendet, von прийти́; weiblich wegen о́ттепель
о́ттепель | das Tauwetter | Nominativ, das Subjekt; weiblich auf -ь
# kosmos/sputnik
В 1957 году́ | im Jahr 1957 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т пятьдеся́т седьмо́м году́“
в ко́смос | ins Weltall | Akkusativ, denn wohin?; wie der Nominativ
полете́л | flog | vollendet, von полете́ть (losfliegen)
пе́рвый спу́тник | der erste Satellit | Nominativ, das Subjekt; steht hier hinter dem Verb
# kosmos/start
12 апре́ля 1961 го́да | am 12. April 1961 | Genitiv beim Datum (wann?): „двена́дцатого апре́ля … шестьдеся́т пе́рвого го́да“
Ю́рий Гага́рин | Juri Gagarin | Nominativ, das Subjekt (wer?)
полете́л | flog (los) | vollendet, von полете́ть
в ко́смос | ins Weltall | Akkusativ, denn wohin?
Он сказа́л | er sagte | vollendet, von сказа́ть
«Пое́хали!» | „Los geht's!“ | wörtlich „wir sind losgefahren“; fester Ausruf beim Start, von пое́хать
# kosmos/orbit
Он лете́л | er flog | unvollendet, denn wie lange?; von лете́ть
108 мину́т | 108 Minuten | lies „сто во́семь мину́т“; nach 8 steht der Genitiv Plural: мину́т
Он уви́дел | er sah | vollendet, von уви́деть (erblicken)
Зе́млю | die Erde | Akkusativ, denn wen oder was?: Земля́ → Зе́млю
из ко́смоса | aus dem Weltall | Genitiv, denn so verlangt es из (woher?): ко́смос → из ко́смоса
# kosmos/tereshkova
В 1963 году́ | im Jahr 1963 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т шестьдеся́т тре́тьем году́“
в ко́смос | ins Weltall | Akkusativ, denn wohin?
полете́ла | flog | vollendet, von полете́ть; weibliche Form
Валенти́на Терешко́ва | Walentina Tereschkowa | Nominativ, das Subjekt (wer?)
пе́рвая же́нщина | die erste Frau | Nominativ, erklärt den Namen; же́нщина ist weiblich, darum пе́рвая
# kosmos/alltag
Миллио́ны семе́й | Millionen Familien | миллио́ны ist das Subjekt; семе́й ist Genitiv Plural von семья́
получи́ли | bekamen | vollendet, von получи́ть
но́вые кварти́ры | neue Wohnungen | Akkusativ Plural, denn wen oder was?; Einzahl: кварти́ра
Их называ́ют | man nennt sie | их: Akkusativ (wen oder was?); „sie“-Form ohne Subjekt = „man“
хрущёвками | Chruschtschowkas | Instrumental, denn называ́ть + wie? steht im Instrumental: хрущёвка
# perestroyka/polki
В магази́нах | in den Geschäften | Präpositiv Plural, denn wo?: магази́н → в магази́нах
бы́ли пусты́е | waren leer | Mehrzahl; пусты́е passt zu по́лки
по́лки | die Regale | Nominativ Plural, das Subjekt; Einzahl: по́лка
Лю́ди стоя́ли | die Leute standen | unvollendet: es dauerte; von стоя́ть
в о́череди | Schlange | Präpositiv, denn wo?: о́чередь → в о́череди, wörtlich „in der Schlange“
# perestroyka/glasnost
В 1985 году́ | im Jahr 1985 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т во́семьдесят пя́том году́“
Горбачёв на́чал | begann Gorbatschow | vollendet, von нача́ть
перестро́йку | die Perestroika | Akkusativ, denn wen oder was?: перестро́йка (Umbau) → перестро́йку
и гла́сность | und die Glasnost | Akkusativ; weiblich auf -ь, wie der Nominativ; = Offenheit
# perestroyka/tschernobyl
В 1986 году́ | im Jahr 1986 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т во́семьдесят шесто́м году́“
в Черно́быле | in Tschernobyl | Präpositiv, denn wo?: Черно́быль → в Черно́быле
случи́лась ава́рия | geschah ein Unglück | vollendet, von случи́ться; ава́рия ist das Subjekt, weiblich
Лю́ди уе́хали | die Menschen zogen weg | vollendet, von уе́хать; у- = „weg“
из го́рода | aus der Stadt | Genitiv, denn so verlangt es из (woher?): го́род → из го́рода
# perestroyka/mauer
В 1989 году́ | im Jahr 1989 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т во́семьдесят девя́том году́“
сове́тские солда́ты | die sowjetischen Soldaten | Nominativ Plural, das Subjekt
верну́лись | kehrten zurück | vollendet, von верну́ться
из Афганиста́на | aus Afghanistan | Genitiv, denn so verlangt es из (woher?): Афганиста́н → из Афганиста́на
Па́ла | (es) fiel | vollendet, von пасть (fallen); weiblich wegen стена́
Берли́нская стена́ | die Berliner Mauer | Nominativ, das Subjekt; стена́ = Wand, Mauer
# perestroyka/putsch
В а́вгусте 1991 го́да | im August 1991 | а́вгуст → в а́вгусте (wann?); Jahr im Genitiv: „…девяно́сто пе́рвого го́да“
та́нки стоя́ли | standen Panzer | unvollendet: ein Zustand; Einzahl: танк
на у́лицах | auf den Straßen | Präpositiv Plural, denn wo?: у́лица → на у́лицах
Москвы́ | Moskaus | Genitiv, denn wessen Straßen?: Москва́ → Москвы́
Е́льцин стоя́л | Jelzin stand | unvollendet: ein Zustand; von стоя́ть
на та́нке | auf einem Panzer | Präpositiv, denn wo?: танк → на та́нке
# perestroyka/flagge
25 декабря́ 1991 го́да | am 25. Dezember 1991 | Genitiv beim Datum (wann?): „два́дцать пя́того декабря́ … девяно́сто пе́рвого го́да“
над Кремлём | über dem Kreml | Instrumental, denn над = „über“ (wo?): Кремль → над Кремлём
спусти́ли | holte man ein | „sie“-Form ohne Subjekt = „man“; vollendet, von спусти́ть (herunterlassen)
кра́сный флаг | die rote Fahne | Akkusativ, denn wen oder was?; wie der Nominativ
Вме́сто СССР | anstelle der UdSSR | Genitiv, denn so verlangt es вме́сто; СССР ändert seine Form nicht
появи́лось | entstanden | vollendet, von появи́ться; bei Zahlen oft die „es“-Form auf -ось
15 стран | 15 Länder | lies „пятна́дцать стран“; nach 5 bis 20 Genitiv Plural: страна́ → стран
# rossiya/devyanostye
В 1990-е го́ды | in den 1990er Jahren | в + Akkusativ Plural bei Jahrzehnten; lies „в девяно́стые го́ды“
жить бы́ло тру́дно | war das Leben schwer | wörtlich „zu leben war schwer“; ohne Subjekt steht бы́ло
Лю́ди продава́ли | die Leute verkauften | unvollendet, denn immer wieder; von продава́ть
ве́щи | ihre Sachen | Akkusativ Plural, denn wen oder was?; Einzahl: вещь
на у́лице | auf der Straße | Präpositiv, denn wo?: у́лица → на у́лице
# rossiya/putin
В 2000 году́ | im Jahr 2000 | Präpositiv, denn wann?; lies „в двухты́сячном году́“
Влади́мир Пу́тин стал | wurde Wladimir Putin | vollendet, von стать (werden)
президе́нтом | Präsident | Instrumental, denn so verlangt es стать: президе́нт → президе́нтом
Эконо́мика росла́ | die Wirtschaft wuchs | unvollendet: nach und nach; weibliche Form von расти́
но свобо́ды | aber Freiheit | Genitiv, denn ме́ньше = weniger wovon?: свобо́да → свобо́ды
ста́ло ме́ньше | gab es weniger | wörtlich „es wurde weniger“; „es“-Form, darum ста́ло
# rossiya/ukraina
В 2014 году́ | im Jahr 2014 | Präpositiv, denn wann?; lies „в две ты́сячи четы́рнадцатом году́“
Росси́я заняла́ | besetzte Russland | vollendet, von заня́ть; weibliche Form
Крым | die Krim | Akkusativ, denn wen oder was?; männlich, wie der Nominativ
24 февраля́ 2022 го́да | am 24. Februar 2022 | Genitiv beim Datum: „два́дцать четвёртого февраля́ две ты́сячи два́дцать второ́го го́да“
она́ напа́ла | überfiel es | она́ = Росси́я (weiblich); vollendet, von напа́сть
на Украи́ну | die Ukraine | напа́сть на + Akkusativ = überfallen: Украи́на → на Украи́ну
# rossiya/flucht
Начала́сь | (es) begann | vollendet, von нача́ться; weiblich wegen война́
больша́я война́ | ein großer Krieg | Nominativ, das Subjekt
Мно́го люде́й | viele Menschen | мно́го verlangt den Genitiv Plural: лю́ди → люде́й
поги́бло | starben | vollendet, von поги́бнуть; nach мно́го die „es“-Form
миллио́ны бежа́ли | Millionen flohen | von бежа́ть (laufen, fliehen); Mehrzahl wegen миллио́ны
из свои́х домо́в | aus ihren Häusern | Genitiv Plural, denn из = „aus“: свои́ дома́ → из свои́х домо́в
# rossiya/wegzug
Мно́гие лю́ди | viele Menschen | Nominativ Plural, das Subjekt
уе́хали из Росси́и | verließen Russland | wörtlich „fuhren weg aus“; из + Genitiv (woher?): Росси́и
Проти́вников | Gegner | Akkusativ Plural, denn wen?; bei Personen wie der Genitiv: проти́вник
войны́ | des Krieges | Genitiv, denn wessen Gegner?: война́ → войны́
сажа́ют в тюрьму́ | steckt man ins Gefängnis | „sie“-Form = „man“; unvollendet, weil wiederholt; wohin?: тюрьма́ → в тюрьму́
# rossiya/most
Но | aber | leitet den Gegensatz ein
язы́к и кни́ги | Sprache und Bücher | Nominativ, das Subjekt
остаю́тся | bleiben | „sie bleiben“, von остава́ться
Лю́ди говоря́т | Menschen sprechen (weiter) | unvollendet: es geschieht immer noch; von говори́ть
друг с дру́гом | miteinander | feste Wendung; с = „mit“ + Instrumental: друг → с дру́гом
# platz/name
Ра́ньше | früher | Zeitangabe (wann?)
сло́во «кра́сный» | das Wort „rot“ | Nominativ, das Subjekt; сло́во ist sächlich
зна́чило | bedeutete | unvollendet: ein Zustand; sächlich wegen сло́во
«краси́вый» | „schön“ | das zitierte Wort bleibt im Nominativ
# platz/holz
Ле́нин у́мер | Lenin starb | vollendet, von умере́ть
в 1924 году́ | 1924 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т два́дцать четвёртом году́“
На пло́щади | auf dem Platz | Präpositiv, denn wo?: пло́щадь → на пло́щади
постро́или | baute man | „sie“-Form ohne Subjekt = „man“; vollendet, von постро́ить
мавзоле́й | ein Mausoleum | Akkusativ, denn wen oder was?; wie der Nominativ
из де́рева | aus Holz | Genitiv, denn из nennt das Material: де́рево → из де́рева
# platz/stein
В 1930 году́ | im Jahr 1930 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т тридца́том году́“
постро́или | baute man | „man“-Form; vollendet, von постро́ить
но́вый мавзоле́й | ein neues Mausoleum | Akkusativ, denn wen oder was?; wie der Nominativ
из ка́мня | aus Stein | Genitiv, denn из nennt das Material: ка́мень → из ка́мня (das е fällt weg)
# platz/parad
24 ию́ня 1945 го́да | am 24. Juni 1945 | Genitiv beim Datum: „два́дцать четвёртого ию́ня … со́рок пя́того го́да“
на Кра́сной пло́щади | auf dem Roten Platz | Präpositiv, denn wo?: Кра́сная пло́щадь → на Кра́сной пло́щади
был | fand statt | wörtlich „war“; männlich wegen пара́д
Пара́д Побе́ды | die Siegesparade | wörtlich „Parade des Sieges“: Побе́ды ist Genitiv von побе́да
# platz/flagge
В 1991 году́ | im Jahr 1991 | Präpositiv, denn wann?; lies „в ты́сяча девятьсо́т девяно́сто пе́рвом году́“
СССР распа́лся | zerfiel die UdSSR | vollendet, von распа́сться; männlich (сою́з = Union)
но мавзоле́й | aber das Mausoleum | но = aber; мавзоле́й ist das Subjekt
оста́лся | blieb | vollendet, von оста́ться; männliche Form
# platz/heute
Сего́дня | heute | gesprochen „сево́дня“
вход | der Eintritt | Nominativ, das Subjekt; auch „Eingang“
в мавзоле́й | ins Mausoleum | Akkusativ, denn wohin führt der вход?
беспла́тный | (ist) kostenlos | „ist“ entfällt; männlich wegen вход
но фотографи́ровать | aber fotografieren | но = aber; Infinitiv, unvollendet, denn нельзя́ verbietet das Tun
там нельзя́ | darf man dort nicht | нельзя́ = man darf nicht; danach steht der Infinitiv
"""
