"""Erklärungen zu den Sätzen des Fernsehprogramms: jeder Satz VOLLSTÄNDIG, Stück für Stück.

Je Szene („sendung/szene“) eine Zeile pro Stück: russisch | deutsch | Erklärung. Die Stücke ergeben der Reihe nach den ganzen
Satz (gostinaya_inhalt.py prüft das, Satzzeichen zählen nicht); feste Wendungen bleiben zusammen („идёт снег“ = es schneit).
Eine Zeile mit „+“ am Anfang ist Hintergrund und steht unter den Stücken. Die Übersetzung des ganzen Satzes zeigt die App darüber.
Erklärung: zuerst Fall und Grund, dann die Form.
"""
TEXT = """
# pogoda/gruss
До́брый ве́чер | Guten Abend | fester Gruß; ве́чер ist männlich, darum до́брый
Э́то | das ist | ein Wort für „ist“ braucht das Russische hier nicht
прогно́з пого́ды | der Wetterbericht | wörtlich „Prognose des Wetters“: пого́ды ist Genitiv (wessen?) von пого́да
# pogoda/sputnik
Смотри́те | schauen Sie | Aufforderung an „Sie“ oder „ihr“, von смотре́ть
над Росси́ей | über Russland | Instrumental, denn над = „über“ (wo?): Росси́я → Росси́ей
мно́го облако́в | viele Wolken | Genitiv Plural, denn so verlangt es мно́го: о́блако → облако́в
# pogoda/moskva
Сего́дня | heute | gesprochen „сево́дня“
в Москве́ | in Moskau | Präpositiv, denn wo?: Москва́ → в Москве́
идёт снег | es schneit | wörtlich „Schnee geht“; снег ist das Subjekt
ми́нус пять гра́дусов | minus fünf Grad | nach 5 bis 20 steht der Genitiv Plural: гра́дусов
# pogoda/piter
В Санкт-Петербу́рге | in Sankt Petersburg | Präpositiv, denn wo?: Endung -е; Санкт bleibt gleich
идёт дождь | es regnet | wörtlich „Regen geht“
Там | dort | Ort (wo?)
плюс два гра́дуса | plus zwei Grad | nach 2, 3, 4 steht der Genitiv Singular: гра́дуса
# pogoda/sochi
А | und, dagegen | stellt gegenüber: dort Regen, hier Sonne
в Со́чи | in Sotschi | Präpositiv, denn wo?; Со́чи ändert seine Form nie
со́лнце | Sonne | Nominativ; „scheint“ lässt man weg. Das л spricht man nicht: „со́нце“
Плюс двена́дцать гра́дусов | plus zwölf Grad | nach 5 bis 20 steht der Genitiv Plural: гра́дусов
# pogoda/novosibirsk
В Новосиби́рске | in Nowosibirsk | Präpositiv, denn wo?: Endung -е
о́чень хо́лодно | es ist sehr kalt | хо́лодно steht allein, ohne „es ist“; о́чень = sehr
ми́нус два́дцать пять гра́дусов | minus fünfundzwanzig Grad | die letzte Zahl entscheidet: nach пять steht гра́дусов (Genitiv Plural)
# pogoda/vladivostok
Во Владивосто́ке | in Wladiwostok | Präpositiv, denn wo?; vor „Вл-“ wird в zu во
ду́ет | es weht | „er weht“, von дуть (wehen)
си́льный ве́тер | ein starker Wind | Nominativ, das Subjekt; ве́тер ist männlich, darum си́льный
Ми́нус де́вять гра́дусов | minus neun Grad | nach 5 bis 20 steht der Genitiv Plural: гра́дусов
# pogoda/zavtra
А | und, dagegen | stellt „morgen“ dem „heute“ gegenüber
за́втра | morgen | Zeitangabe (wann?)
в Москве́ | in Moskau | Präpositiv, denn wo?: Москва́ → в Москве́
бу́дет со́лнечно | wird es sonnig sein | бу́дет ist die Zukunft von быть (sein); со́лнечно = sonnig
ми́нус три гра́дуса | minus drei Grad | nach 2, 3, 4 steht der Genitiv Singular: гра́дуса
# pogoda/zont
Но | aber | leitet den Gegensatz ein
на вся́кий слу́чай | sicherheitshalber, für alle Fälle | feste Wendung, wörtlich „für jeden Fall“
возьми́те | nehmen Sie (mit) | höfliche Aufforderung von взять (nehmen)
зонт | einen Schirm | Akkusativ, denn wen oder was?; bei Dingen (männlich) wie der Nominativ
# pogoda/oy
Ой | oh! | Ausruf der Überraschung
В сту́дии | im Studio | Präpositiv, denn wo?: Wörter auf -ия enden auf -ии (сту́дия → в сту́дии)
идёт дождь | es regnet | wörtlich „Regen geht“
# pogoda/sasha
Извини́те | Entschuldigung | wörtlich „entschuldigen Sie“, höflich
я полива́ю | ich gieße (gerade) | von полива́ть; unvollendet, denn es passiert gerade
цветы́ | die Blumen | Akkusativ Plural, denn wen oder was?; Einzahl: цвето́к
# novosti/gruss
До́брый ве́чер | Guten Abend | fester Gruß; ве́чер ist männlich, darum до́брый
Э́то | das sind | э́то bleibt auch bei Mehrzahl gleich, „sind“ entfällt
Но́вости | die Nachrichten | Nominativ Plural; die Einzahl но́вость heißt „Neuigkeit“
# novosti/park0
Сего́дня | heute | gesprochen „сево́дня“
в го́роде | in der Stadt | Präpositiv, denn wo?: го́род → в го́роде
откры́ли | hat man eröffnet | „sie“-Form ohne Subjekt = „man“; vollendet, von откры́ть
но́вый парк | einen neuen Park | Akkusativ, denn wen oder was?; bei Dingen (männlich) wie der Nominativ
# novosti/park1
Я здесь | ich bin hier | „bin“ entfällt im Russischen
в но́вом па́рке | im neuen Park | Präpositiv, denn wo?: но́вый парк → в но́вом па́рке
Пе́рвые го́сти | die ersten Gäste | Nominativ Plural; Einzahl: гость (Gast)
у́тки | sind Enten | der Gedankenstrich steht für „sind“; Einzahl: у́тка
# novosti/metro1
Кот Бори́с | Kater Boris | Nominativ, das Subjekt (wer?)
сам | selbst, ganz allein | männliche Form, denn кот ist männlich
пое́хал | ist (los)gefahren | vollendet, von пое́хать; männliche Vergangenheit
на метро́ | mit der Metro | Präpositiv, denn на + Fahrzeug = womit fährt man?; метро́ ändert seine Form nie
# novosti/metro2
Он сиде́л | er saß | unvollendet: ein Zustand, der andauerte; von сиде́ть
у окна́ | am Fenster | Genitiv, denn so verlangt es у (bei, an): окно́ → у окна́
Лю́ди | die Leute | Nominativ Plural; die Einzahl heißt челове́к
смотре́ли на него́ | sahen ihn an | смотре́ть на + Akkusativ = ansehen; nach einer Präposition bekommt его́ ein н-: на него́, gesprochen „нево́“
# novosti/hozyayka
Хозя́йка | sein Frauchen | „die Besitzerin“ des Katers; Nominativ (wer?)
ждала́ его́ | wartete auf ihn | ждать steht ohne Präposition mit Akkusativ: ждала́ (wen?) его́, gesprochen „ево́“
на ста́нции | an der Station | Präpositiv, denn wo?: ста́нция → на ста́нции
с ры́бой | mit einem Fisch | Instrumental, denn с = „mit“: ры́ба → с ры́бой
# novosti/blin1
На ры́нке | auf dem Markt | Präpositiv, denn wo?: ры́нок → на ры́нке (das о fällt weg)
испекли́ | hat man gebacken | „sie“-Form ohne Subjekt = „man“; vollendet, von испе́чь
са́мую большу́ю го́ру | den größten Berg | Akkusativ, denn wen oder was?: гора́ → го́ру; са́мый + Adjektiv = „der … ste“
блино́в | (von) Bliny | Genitiv Plural, denn ein Berg wovon?: блин → блино́в
+ Блины́ sind dünne Pfannkuchen.
# novosti/blin2
Три ты́сячи | dreitausend | nach три steht der Genitiv Singular: ты́сяча → ты́сячи
блино́в | Bliny | Genitiv Plural, denn so verlangt es ты́сяча: блин → блино́в
и всё | und alles | всё = alles
съе́ли | hat man aufgegessen | „sie“-Form ohne Subjekt = „man“; vollendet, von съесть
за час | in einer Stunde | за + Akkusativ: so lange hat es gedauert, bis es fertig war
# novosti/lebed1
Внима́ние | Achtung | wörtlich „Aufmerksamkeit“
На доро́ге | auf der Straße | Präpositiv, denn wo?: доро́га → на доро́ге
стои́т | steht | „er steht“, von стоя́ть
бе́лый ле́бедь | ein weißer Schwan | Nominativ, das Subjekt; ле́бедь ist männlich, darum бе́лый
# novosti/lebed2
Маши́ны | die Autos | Nominativ Plural von маши́на
ждут | warten | „sie warten“, von ждать
ле́бедь | der Schwan | Nominativ, das Subjekt des zweiten Teils
не хо́чет уходи́ть | will nicht weggehen | nach хоте́ть (wollen) steht der Infinitiv: уходи́ть
# novosti/final
Ле́бедь | der Schwan | Nominativ, das Subjekt
уже́ | schon | Zeitangabe
ушёл | ist weggegangen | vollendet, von уйти́; männliche Vergangenheit (eine Frau: ушла́)
домо́й | nach Hause | wohin?; „zu Hause“ (wo?) heißt до́ма
До за́втра | bis morgen | Abschiedsgruß: до = „bis“
# reklama/kvas1
Хо́чется пить | hast du Durst? | wörtlich „es möchte sich trinken“, ohne Person; пить = trinken
Пей | trink! | Aufforderung an „du“, von пить
квас «Бульк» | Kwass „Bulk“ | Akkusativ, denn wen oder was?; „бульк“ klingt wie unser „Gluck“
+ Kwass ist ein Getränk aus Brot.
# reklama/kvas2
Он | er | der Kwass: квас ist männlich
вкусне́е лимона́да | leckerer als Limonade | вку́сный → вкусне́е; womit man vergleicht, steht im Genitiv: лимона́да
и холодне́е зимы́ | und kälter als der Winter | холо́дный → холодне́е; Genitiv: зима́ → зимы́
# reklama/akciya1
То́лько сего́дня | nur heute | то́лько = nur; сего́дня spricht man „сево́дня“
втора́я буты́лка | die zweite Flasche | Nominativ, das Subjekt; буты́лка ist weiblich, darum втора́я
беспла́тно | (ist) kostenlos | „ist“ entfällt
# reklama/pyatno1
Ой | oh! | Ausruf des Schrecks
како́е огро́мное пятно́ | was für ein riesiger Fleck | Ausruf mit како́й; пятно́ ist sächlich, darum како́е огро́мное
# reklama/pyatno2
Не плачь | weine nicht | Verbot an „du“: не + unvollendetes Verb, von пла́кать
Бери́ | nimm | Aufforderung an „du“, von брать
порошо́к «Медве́дь» | das Waschpulver „Bär“ | Akkusativ, denn wen oder was?; медве́дь = Bär
# reklama/medved1
Он стира́ет | er wäscht | Wäsche waschen: стира́ть
быстре́е | schneller | Steigerung von бы́стро (schnell)
чем ты ду́маешь | als du denkst | чем = „als“ beim Vergleich, danach ein ganzer Satz; von ду́мать
# reklama/medved2
А кто | und wer | nach кто steht das Verb in der „er“-Form
стира́ет | wäscht | von стира́ть (Wäsche waschen)
Медве́дь | der Bär | Nominativ, denn wer?
коне́чно | natürlich | gesprochen „коне́шно“
# reklama/divan1
Ты уста́л | bist du müde? | wörtlich „bist du müde geworden“; zu einer Frau: ты уста́ла
Купи́ | kauf! | Aufforderung an „du“, von купи́ть
дива́н «Лень» | das Sofa „Faulheit“ | Akkusativ, denn wen oder was?; лень = Faulheit
# reklama/divan2
Он | es (das Sofa) | дива́н ist männlich, darum он
мя́гче о́блака | weicher als eine Wolke | мя́гкий → мя́гче (unregelmäßig, gesprochen „мя́хче“); Vergleich im Genitiv: о́блако → о́блака
и удо́бнее посте́ли | und bequemer als ein Bett | удо́бный → удо́бнее; Genitiv: посте́ль → посте́ли
# reklama/dostavka1
Доста́вка | die Lieferung | Nominativ; „ist“ entfällt
за́втра | morgen | Zeitangabe (wann?)
Сего́дня | heute | gesprochen „сево́дня“
нам лень | haben wir keine Lust | wörtlich „uns ist Faulheit“; die Person steht im Dativ: мы → нам
# zveri/vesna
Весно́й | im Frühling | Instrumental ohne Präposition, denn wann?: весна́ → весно́й
медве́дица | die Bärin | Nominativ, das Subjekt; der Bär: медве́дь
выхо́дит | kommt heraus | „sie geht hinaus“, von выходи́ть
из берло́ги | aus der Höhle | Genitiv, denn so verlangt es из (woher?): берло́га → из берло́ги
с медвежа́тами | mit ihren Jungen | Instrumental Plural, denn с = „mit“; Einzahl: медвежо́нок
+ Die Jungen werden mitten im Winter in der Höhle geboren.
# zveri/medvezhata
Медвежа́та | die Bärenjungen | Nominativ Plural; Einzahl: медвежо́нок
игра́ют | spielen | „sie spielen“, von игра́ть
а ма́ма | und die Mutter (dagegen) | а stellt gegenüber: die einen spielen, die andere sucht
и́щет | sucht | „sie sucht“, von иска́ть (ich suche: я ищу́)
пи́щу | Futter | Akkusativ, denn wen oder was?: пи́ща → пи́щу
# zveri/los
Ле́том | im Sommer | Instrumental ohne Präposition, denn wann?: ле́то → ле́том
лось | der Elch | Nominativ, das Subjekt
стои́т | steht | von стоя́ть
в реке́ | im Fluss | Präpositiv, denn wo?: река́ → в реке́
и ест | und frisst | „er isst“, von есть (essen); ich esse: я ем
расте́ния | Pflanzen | Akkusativ Plural, denn wen oder was?; Einzahl: расте́ние
+ Elche fressen im Sommer gern Wasserpflanzen und tauchen dafür den Kopf ins Wasser.
# zveri/ezh
О́сенью | im Herbst | Instrumental ohne Präposition, denn wann?: о́сень → о́сенью
ёж | der Igel | Nominativ, das Subjekt
ест о́чень мно́го | frisst sehr viel | ест = „er isst“, von есть; о́чень = sehr
ему́ ну́жен жир | er braucht Fett | wörtlich „ihm ist Fett nötig“: Person im Dativ (ему́), ну́жен richtet sich nach жир (männlich)
на зи́му | für den Winter | Akkusativ, denn für welche Zeit?: зима́ → на зи́му
+ Igel fressen sich im Herbst Fett an und halten dann Winterschlaf.
# zveri/zayats
К зиме́ | zum Winter hin | Dativ, denn so verlangt es к: зима́ → к зиме́
за́яц | der Hase | Nominativ, das Subjekt
стано́вится бе́лым | wird weiß | станови́ться (werden) steht mit Instrumental: бе́лый → бе́лым
и на снегу́ | und auf dem Schnee | Präpositiv, denn wo?; снег hat hier die Sonderendung -у́
его́ не ви́дно | sieht man ihn nicht | Genitiv, denn so verlangt es не ви́дно (nicht zu sehen): его́ (gesprochen „ево́“); ви́дно = „man sieht“
+ Nur die Ohrspitzen des Schneehasen bleiben dunkel.
# zveri/lisa1
Зимо́й | im Winter | Instrumental ohne Präposition, denn wann?: зима́ → зимо́й
лиса́ | der Fuchs | Nominativ, das Subjekt; auf Russisch weiblich
слу́шает | lauscht | von слу́шать (hören, zuhören)
и ждёт | und wartet | von ждать; ich warte: я жду
Мышь | eine Maus | Nominativ, das Subjekt; „ist“ entfällt
под сне́гом | unter dem Schnee | Instrumental, denn под = „unter“ (wo?): снег → под сне́гом
# zveri/lisa2
Лиса́ | der Fuchs | Nominativ, das Subjekt; auf Russisch weiblich
пры́гает | springt | von пры́гать
в снег | in den Schnee | Akkusativ, denn wohin?
но мышь | aber die Maus | но = aber; мышь ist weiblich
убега́ет | rennt davon | von убега́ть; у- = „weg“
# zveri/noch
Зимо́й | im Winter | Instrumental ohne Präposition, denn wann?: зима́ → зимо́й
сова́ | die Eule | Nominativ, das Subjekt
но́чью | nachts | Instrumental ohne Präposition, denn wann?: ночь → но́чью
не спит | schläft nicht | не steht direkt vor dem Verb; von спать, ich schlafe: я сплю
а медве́дь | der Bär dagegen | а stellt die beiden gegenüber
спит | schläft | von спать
в берло́ге | in der Höhle | Präpositiv, denn wo?: берло́га → в берло́ге
# sport/anpfiff1
Сего́дня | heute | gesprochen „сево́дня“
игра́ют | spielen | „sie spielen“, von игра́ть
«Медве́ди» | die „Bären“ | Nominativ Plural, das Subjekt; Einzahl: медве́дь
и «Во́лки» | und die „Wölfe“ | Nominativ Plural; Einzahl: волк
+ Die beiden Mannschaften sind erfunden.
# sport/anpfiff2
Они́ | sie | Mehrzahl: die beiden Mannschaften
игра́ют в хокке́й | spielen Eishockey | bei Sportarten: игра́ть в + Akkusativ
Нача́ло игры́ | das Spiel beginnt | wörtlich „Beginn des Spiels“: игры́ ist Genitiv (wessen?) von игра́
# sport/angriff
«Медве́ди» | die „Bären“ | Nominativ Plural, das Subjekt
атаку́ют | greifen an | „sie greifen an“, von атакова́ть
и забива́ют гол | und schießen ein Tor | unvollendet, denn es passiert gerade; гол ist Akkusativ (wen oder was?)
Оди́н — ноль | eins zu null | so spricht man den Spielstand 1:0
# sport/zeitlupe
Смотри́те | schauen Sie | Aufforderung an „Sie“ oder „ihr“, von смотре́ть
ещё раз | noch einmal | ещё = noch, раз = Mal
«Медве́ди» | die „Bären“ | Nominativ Plural, das Subjekt
забива́ют гол | schießen ein Tor | von забива́ть; гол ist Akkusativ (wen oder was?)
# sport/konter
Но «Во́лки» | aber die „Wölfe“ | но = aber; Nominativ Plural
не спят | schlafen nicht | „sie passen auf“, bildlich; von спать
они́ то́же | sie … auch | то́же = auch
забива́ют | treffen, schießen ein Tor | das Wort гол lässt man im Sport oft weg
Оди́н — оди́н | eins zu eins | so spricht man den Spielstand 1:1
# sport/vratar
Како́й бросо́к | was für ein Schuss! | Ausruf mit како́й; бросо́к ist männlich
Но врата́рь | aber der Torwart | Nominativ, das Subjekt
«Волко́в» | der „Wölfe“ | Genitiv Plural, denn wessen Torwart?: волк → волко́в
ло́вит | fängt | „er fängt“, von лови́ть
ша́йбу | die Scheibe, den Puck | Akkusativ, denn wen oder was?: ша́йба → ша́йбу
# sport/fin1
Оста́лось | es sind … übrig | wörtlich „es ist geblieben“; bei Zahlen ab fünf steht das Verb in der „es“-Form
всего́ | nur, insgesamt nur | gesprochen „всево́“
семь секу́нд | sieben Sekunden | nach 5 bis 20 steht der Genitiv Plural: секу́нда → секу́нд
# sport/fin2
Бросо́к | ein Schuss | Nominativ; ein Verb ist nicht nötig, das macht es spannend
и «Медве́ди» | und die „Bären“ | Nominativ Plural, das Subjekt
забива́ют | treffen | „sie schießen ein Tor“; гол ist weggelassen
Два — оди́н | zwei zu eins | so spricht man den Spielstand 2:1
# sport/sieg1
Игра́ | das Spiel | Nominativ, das Subjekt; weiblich
зако́нчена | ist beendet | Kurzform, weiblich wegen игра́; „ist“ entfällt
«Медве́ди» | die „Bären“ | Nominativ Plural, das Subjekt
вы́играли | haben gewonnen | vollendet, von вы́играть; Mehrzahl auf -ли
# sport/schluss
«Во́лки» | die „Wölfe“ | Nominativ Plural, das Subjekt
проигра́ли | haben verloren | vollendet, von проигра́ть; Gegenteil: вы́играли
но игра́ли | aber (sie) spielten | но = aber; unvollendet, denn es geht um das Wie
хорошо́ | gut | auf die Frage „wie?“; „gut“ als Eigenschaft (was für ein?): хоро́ший
# lyubov/sneg
В Москве́ | in Moskau | Präpositiv, denn wo?: Москва́ → в Москве́
шёл снег | schneite es | wörtlich „Schnee ging“; Vergangenheit von идёт снег
Ле́на | Lena | Nominativ, das Subjekt
ждала́ Андре́я | wartete auf Andrej | ждать steht ohne Präposition mit Akkusativ (wen?): Андре́й → Андре́я (bei Personen wie der Genitiv)
в кафе́ | im Café | Präpositiv, denn wo?; кафе́ ändert seine Form nie
# lyubov/opazdyvaet
Где он | wo ist er? | „ist“ entfällt
Он опя́ть | er … schon wieder | опя́ть = wieder, hier verärgert
опа́здывает | kommt zu spät | „er verspätet sich“, von опа́здывать
# lyubov/privet
Приве́т, Ле́на | hallo, Lena | Gruß unter Leuten, die sich duzen
Извини́ | entschuldige | du-Form; höflich: извини́те
я опозда́л | ich bin zu spät gekommen | vollendet, von опозда́ть; eine Frau sagt: я опозда́ла
# lyubov/foto
Кто | wer (ist) | „ist“ entfällt
э́та же́нщина | diese Frau | Nominativ; же́нщина ist weiblich, darum э́та
на фо́то | auf dem Foto | Präpositiv, denn wo?; фо́то ändert seine Form nie
# lyubov/ne_to
Э́то | das ist | „ist“ entfällt
не то, что | nicht das, was | feste Verbindung: то, что = „das, was“; что spricht man „што“
ты ду́маешь | du denkst | von ду́мать
# lyubov/most
Ле́на | Lena | Nominativ, das Subjekt
ушла́ | ging weg | vollendet, von уйти́; ein Mann: ушёл
из кафе́ | aus dem Café | Genitiv, denn woher? (из = „aus“); кафе́ ändert seine Form nie
и пла́кала | und weinte | unvollendet: es dauerte an; von пла́кать
на мосту́ | auf der Brücke | Präpositiv, denn wo?; мост hat hier die Sonderendung -у́
# lyubov/sestra
Ле́на | Lena | Anrede
подожди́ | warte! | Aufforderung an „du“, von подожда́ть
Э́то | das ist | „ist“ entfällt
моя́ сестра́ | meine Schwester | Nominativ; сестра́ ist weiblich, darum моя́
# lyubov/glupaya
Сестра́ | die Schwester? | Nominativ; Lena fragt erstaunt nach
Ой | oh! | Ausruf der Überraschung
кака́я я глу́пая | wie dumm ich bin! | Ausruf mit како́й; weiblich, denn eine Frau spricht (ein Mann: како́й я глу́пый)
# lyubov/cvety
Э́ти цветы́ | diese Blumen (sind) | Nominativ Plural; Einzahl: э́тот цвето́к
для тебя́ | für dich | Genitiv, denn so verlangt es для: ты → тебя́
Я люблю́ | ich liebe | von люби́ть; nur bei „ich“ kommt ein л dazu
тебя́ | dich | Akkusativ, denn wen?; sieht aus wie der Genitiv
# lyubov/prodolzhenie
Но вдруг | aber plötzlich | но = aber, вдруг = plötzlich
зазвони́л телефо́н | klingelte das Telefon | vollendet, von зазвони́ть; за- = es fing an zu klingeln
Продолже́ние сле́дует | Fortsetzung folgt | fester Schluss jeder Serienfolge; von сле́довать (folgen)
# detektiv/telefon
Но́чью | in der Nacht | Instrumental ohne Präposition, denn wann?: ночь → но́чью
шёл дождь | regnete es | wörtlich „Regen ging“; Vergangenheit von идёт дождь
Зазвони́л телефо́н | das Telefon klingelte | vollendet, von зазвони́ть; за- = es fing an zu klingeln
# detektiv/torta
Инспе́ктор | Inspektor | Anrede
кто́-то | jemand | -то: eine bestimmte, aber unbekannte Person
съел | hat aufgegessen | vollendet, von съесть; nach кто́-то steht die männliche Form
мой торт | meine Torte | Akkusativ, denn wen oder was?; торт ist auf Russisch männlich, darum мой
# detektiv/kuhnya
На столе́ | auf dem Tisch (sind) | Präpositiv, denn wo?: стол → на столе́; der Gedankenstrich steht für das Verb
пуста́я таре́лка | ein leerer Teller | Nominativ; таре́лка ist weiblich, darum пуста́я
кро́шки | Krümel | Nominativ Plural; Einzahl: кро́шка
и ви́шня | und eine Kirsche | Nominativ; ви́шня ist weiblich
# detektiv/vopros
Бори́с | Boris | Anrede
где ты был | wo warst du? | zu einem Mann: был, Vergangenheit von быть (sein)
Ве́ра | Vera | Anrede
где ты была́ | wo warst du? | zu einer Frau: была́
Ми́ша | Mischa? | Anrede; die Frage „wo warst du?“ denkt man sich dazu
# detektiv/boris
Я был | ich war | so sagt es ein Mann; von быть (sein)
в библиоте́ке | in der Bibliothek | Präpositiv, denn wo?: библиоте́ка → в библиоте́ке
Я чита́л | ich las | unvollendet: es dauerte an; männliche Form von чита́ть
кни́гу | ein Buch | Akkusativ, denn wen oder was?: кни́га → кни́гу
# detektiv/vera
Я была́ | ich war | so sagt es eine Frau; von быть (sein)
в магази́не | im Laden | Präpositiv, denn wo?: магази́н → в магази́не
Я покупа́ла | ich kaufte | unvollendet: sie war gerade dabei; weibliche Form von покупа́ть
хлеб | Brot | Akkusativ, denn wen oder was?; bei Dingen (männlich) wie der Nominativ
# detektiv/misha
Я гуля́л | ich ging spazieren | unvollendet: es dauerte an; männliche Form von гуля́ть
во дворе́ | im Hof | Präpositiv, denn wo?: двор → во дворе́; vor „дв-“ wird в zu во
с соба́кой | mit dem Hund | Instrumental, denn с = „mit“: соба́ка → с соба́кой
# detektiv/proverka
Я прове́рил | ich habe überprüft | vollendet, also fertig; männliche Form von прове́рить
все а́либи | alle Alibis | Akkusativ, denn wen oder was?; а́либи ändert seine Form nie
Все | alle | hier „alle Leute“, das Subjekt
говори́ли | sagten | unvollendet, von говори́ть; Mehrzahl auf -ли
пра́вду | die Wahrheit | Akkusativ, denn wen oder was?: пра́вда → пра́вду
# detektiv/kto
Кто был | wer war | nach кто steht immer die männliche Form: был
но́чью | nachts | Instrumental ohne Präposition, denn wann?: ночь → но́чью
на ку́хне | in der Küche | Präpositiv, denn wo?: ку́хня → на ку́хне; bei ку́хня sagt man meist на
То́лько я | nur ich | то́лько = nur
# detektiv/zerkalo
У кого́ | wer hat? | Genitiv, denn so verlangt es у (bei): кто → у кого́, gesprochen „каво́“; wörtlich „bei wem (ist)?“
крем | Creme | Nominativ: Was man hat, ist im Russischen das Subjekt
на уса́х | am Schnurrbart | Präpositiv, denn wo?; усы́ (Schnurrbart) steht in der Mehrzahl: на уса́х
У меня́ | ich! | Genitiv, denn so verlangt es у (bei): я → у меня́; wörtlich „bei mir“
# detektiv/final
Ничего́ | macht nichts | wörtlich „nichts“; gesprochen „ничево́“
инспе́ктор | Inspektor | Anrede
Я испекла́ | ich habe gebacken | vollendet, von испе́чь; so sagt es eine Frau (ein Mann: испёк)
ещё оди́н торт | noch eine Torte | Akkusativ, denn wen oder was?; торт ist männlich, darum оди́н
# kosmolyot/signal
Капита́н | Kapitän | Anrede
Я получи́л | ich habe empfangen | vollendet, von получи́ть; männlich, denn der Roboter Scharik spricht
стра́нный сигна́л | ein seltsames Signal | Akkusativ, denn wen oder was?; bei Dingen (männlich) wie der Nominativ
# kosmolyot/zvuk
Включи́те | schalten Sie ein | höfliche Aufforderung, von включи́ть
звук | den Ton | Akkusativ, denn wen oder was?; bei Dingen (männlich) wie der Nominativ
Ша́рик | Scharik | Anrede; so heißt der Bordroboter
+ Auch eine Kapitänin heißt auf Russisch капита́н.
# kosmolyot/quelle
Сигна́л | das Signal | Nominativ, das Subjekt
идёт | kommt | wörtlich „geht“; ein Signal „geht“ auf Russisch, von идти́
с плане́ты | von einem Planeten | Genitiv, denn woher? (с = „von … her“): плане́та → с плане́ты
Она́ | er (der Planet) | плане́та ist auf Russisch weiblich, darum она́
о́чень бли́зко | (ist) ganz nah | о́чень = sehr, бли́зко = nah; „ist“ entfällt
# kosmolyot/kurs
Курс | Kurs | Kommando ohne Verb
на плане́ту | auf den Planeten | Akkusativ, denn wohin?: плане́та → на плане́ту
Мы сади́мся | wir landen | wörtlich „wir setzen uns“, von сади́ться
# kosmolyot/posadka
Кора́бль | das Schiff | Nominativ, das Subjekt; auf Russisch männlich
сел | landete | wörtlich „setzte sich“; vollendet, von сесть, männlich wegen кора́бль
на кра́сную плане́ту | auf dem roten Planeten | Akkusativ, denn das Russische fragt hier wohin?: кра́сная плане́та → на кра́сную плане́ту
Бы́ло ти́хо | es war still | ohne Subjekt steht die „es“-Form: бы́ло; ти́хо = still
# kosmolyot/kto
Смотри́те | seht mal! | Aufforderung an mehrere (oder an „Sie“), von смотре́ть; zu einer Person: смотри́
Кто́-то | jemand | -то: Es ist jemand da, aber man weiß nicht, wer
идёт | kommt | „er geht“, von идти́; nach кто́-то steht die „er“-Form. Geht jemand auf uns zu, sagt das Deutsche „kommt“
к нам | zu uns | Dativ, denn so verlangt es к (zu wem?): мы → к нам
# kosmolyot/privet
Здра́вствуйте | guten Tag | höflicher Gruß, auch an mehrere; das erste в spricht man nicht
го́сти | (liebe) Gäste | Anrede, Nominativ Plural; Einzahl: гость
Я до́лго | ich … lange | до́лго = lange (wie lange?)
вас ждала́ | habe auf euch gewartet | ждать steht ohne Präposition mit Akkusativ (wen?): вы → вас; eine Frau sagt ждала́
# kosmolyot/chto
Мы то́же ра́ды | wir freuen uns auch | wörtlich „wir sind auch froh“; ра́ды ist Mehrzahl (ein Mann: рад, eine Frau: ра́да)
Что | was | Akkusativ, denn wen oder was?; gesprochen „што“
вы хоти́те | möchten Sie | вы = Sie; von хоте́ть (wollen)
# kosmolyot/borshch
Хочу́ | ich möchte | von хоте́ть; я kann wegfallen, die Endung -у zeigt „ich“
борщ | Borschtsch | Akkusativ, denn wen oder was?; bei Dingen (männlich) wie der Nominativ
Ра́дио сказа́ло | das Radio sagte | vollendet, von сказа́ть; ра́дио ist sächlich, darum -ло
э́то | das ist | „ist“ entfällt
о́чень вку́сно | sehr lecker | nach э́то steht die Form auf -о: вку́сно
+ Борщ ist die rote Suppe aus Roter Bete.
# kosmolyot/final
У меня́ есть | ich habe | Genitiv, denn so verlangt es у (bei): я → у меня́; wörtlich „bei mir gibt es“
свёкла | Rote Bete | Nominativ: Was man hat, ist im Russischen das Subjekt
и капу́ста | und Kohl | Nominativ, ebenfalls Subjekt
Борщ бу́дет | es gibt Borschtsch! | wörtlich „Borschtsch wird sein“; бу́дет ist die Zukunft von быть
"""
