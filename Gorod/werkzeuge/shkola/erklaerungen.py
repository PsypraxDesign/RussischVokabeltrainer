"""Erklärungen zu den Sätzen des Unterrichts („Unterricht läuft“): jeder Satz VOLLSTÄNDIG, Stück für Stück.

Format wie in werkzeuge/gostinaya/erklaerungen.py: „# stunde/szene“, dann je Stück „russisch | deutsch | Erklärung“.
Die Stücke ergeben der Reihe nach den ganzen Satz (Satzzeichen und Ziffern zählen nicht; geprüft mit werkzeuge/satzteile.py).
Die Zusatzerklärung (info) aus urok_<id>.py bleibt erhalten und steht darunter.
"""
TEXT = """
# bukvy/hallo
Здра́вствуйте | guten Tag | höflicher Gruß, auch an mehrere; wörtlich „seid gesund“
де́ти | Kinder | Anrede; Mehrzahl von ребёнок (Kind)
Сего́дня | heute | gesprochen „сево́дня“
мы чита́ем | lesen wir | von чита́ть; zu мы (wir) gehört die Endung -ем
# bukvy/freunde
«А», «ка», «эм», «о», «тэ» | „А“, „К“, „М“, „О“, „Т“ | die Namen der Buchstaben; sie ändern ihre Form nie
на́ши | unsere | Mehrzahl von наш, passend zu друзья́
друзья́ | Freunde | Nominativ Plural, hinter dem Gedankenstrich („sind“); Einzahl: друг
# bukvy/we
Э́то | das ist | ein Wort für „ist“ braucht das Russische hier nicht
не «бэ» | kein „B“ | не verneint das Wort direkt danach; бэ ist der Name des Buchstabens Б
э́то | das ist | jetzt folgt, was richtig ist
бу́ква «вэ» | der Buchstabe „We“ | Nominativ, denn nach э́то steht die Grundform; вэ ist der Name von В
# bukvy/ha
Я зна́ю | ich weiß es | von знать (wissen); zu я (ich) gehört die Endung -ю
Э́то | das ist | ohne Wort für „ist“
бу́ква «ха» | der Buchstabe „Ha“ | Nominativ nach э́то; ха heißt eigentlich der Buchstabe Х
# bukvy/en
Нет | nein | Antwort auf etwas Falsches
Ми́ша | Mischa | Anrede mit Namen; Kurzform von Михаи́л
Э́то «эн» | das ist „En“ | эн ist der Name des Buchstabens Н
как | wie | leitet den Vergleich ein
в сло́ве | im Wort | Präpositiv, denn wo?: сло́во → в сло́ве
«нос» | „нос“ (Nase) | bleibt in der Grundform, weil es nur als Name des Wortes genannt wird
# bukvy/er
А | und | leitet zu den nächsten Buchstaben über
э́то | das sind | э́то bleibt auch bei zwei Dingen gleich, „sind“ entfällt
«эр» и «эс» | „Er“ und „Es“ | die Namen der Buchstaben Р und С; и = und
# bukvy/ux
Э́то «у» | das ist „U“ | ohne Wort für „ist“; у ist der Buchstabe У
а | und | stellt den zweiten Buchstaben daneben
э́то «ха» | das ist „Cha“ | ха ist der Name des Buchstabens Х
# bukvy/glasnye
А, О, У, Э, Ы, И | А, О, У, Э, Ы, И | sechs Vokalbuchstaben
гла́сные | sind Selbstlaute | Nominativ Plural hinter dem Gedankenstrich; eigentlich ein Adjektiv: гла́сный (зву́к) = „tönender Laut“
# bukvy/soglasnye
«Эм», «эн», «ка», «тэ» | „М“, „Н“, „К“, „Т“ | die Namen der Buchstaben
согла́сные | sind Mitlaute | Nominativ Plural hinter dem Gedankenstrich; Einzahl: согла́сный
# bukvy/mama
Ма… ма… | Ma… ma… | die Silben einzeln, wie beim Lesenlernen
Ма́ма | Mama | jetzt das ganze Wort, Grundform
# bukvy/schule
«Ша», «ка», «о», «эл», «а» | „Sch“, „k“, „o“, „l“, „a“ | die Buchstaben Ш, К, О, Л, А bei ihren Namen
Шко́ла | Schule | Nominativ, die Grundform; das Wort ist weiblich (-а)
# bukvy/okno
Мы пи́шем | wir schreiben | von писа́ть; с wird zu ш (пишу́, пи́шем), zu мы gehört -ем
«окно́» | „окно́“ (Fenster) | so wird das Wort geschrieben
а | aber | stellt Schreiben und Sprechen gegenüber
говори́м | wir sagen | von говори́ть; zu мы gehört hier -им, мы steht schon vorne
«акно́» | „акно́“ | so klingt es: unbetontes о wie a
# bukvy/sobaka
Зна́чит | also, das heißt | wörtlich „es bedeutet“, von зна́чить
моя́ соба́ка | mein Hund | Nominativ; соба́ка ist weiblich (-а), darum моя́
«саба́ка» | ein „Sabaka“ | so hört es sich an; geschrieben wird es so nicht
# bukvy/molodcy
Да | ja | Zustimmung
Но | aber | jetzt kommt die Einschränkung
пи́шем | wir schreiben | von писа́ть; das мы darf hier fehlen, die Endung -ем zeigt es
«соба́ка» | „соба́ка“ (Hund) | die richtige Schreibweise
с «о» | mit „о“ | с = „mit“ (Instrumental); der Buchstabenname о ändert sich nicht
Молодцы́ | gut gemacht | Lob an mehrere; Einzahl: молоде́ц
# schyot/start
Здра́вствуйте | guten Tag | höflicher Gruß, auch an mehrere
де́ти | Kinder | Anrede; Mehrzahl von ребёнок
Сего́дня | heute | gesprochen „сево́дня“
мы счита́ем | zählen wir | von счита́ть; zu мы gehört die Endung -ем
# schyot/eins
Счита́йте | zählt | Aufforderung an mehrere („ihr“), von счита́ть
со мной | mit mir | Instrumental, denn с = „mit“: я → мной; vor мн- wird с zu со
оди́н, два, три, четы́ре, пять | eins, zwei, drei, vier, fünf | Zahlen beim Zählen, ohne Ding dahinter
# schyot/sechs
Шесть, семь, во́семь, де́вять, де́сять | sechs, sieben, acht, neun, zehn | alle fünf enden auf das weiche Zeichen ь
# schyot/ball1
Вот мяч | hier ist ein Ball | вот zeigt auf etwas; мяч steht in der Grundform
Э́то | das ist | ohne Wort für „ist“
оди́н мяч | ein Ball | Nominativ, denn nach оди́н bleibt die Grundform; мяч ist männlich, darum оди́н
# schyot/ball2
А | und | führt das Zählen weiter
э́то | das sind | э́то bleibt auch bei Mehrzahl gleich
два мяча́ | zwei Bälle | Genitiv Singular, denn so verlangt es два: мяч → мяча́
# schyot/ball34
Три мяча́ | drei Bälle | Genitiv Singular nach три: мяч → мяча́
четы́ре мяча́ | vier Bälle | auch nach четы́ре Genitiv Singular
# schyot/frage
Пе́тя | Petja | Anrede; Kurzform von Пётр
ско́лько | wie viele | Fragewort; danach steht der Genitiv
здесь | hier | Ort (wo?)
мяче́й | Bälle | Genitiv Plural, denn so verlangt es ско́лько: мяч → мяче́й
# schyot/irrtum
Пять | fünf | die Zahl stimmt
мяча́ | Bälle (falsche Form) | falsch: мяча́ passt nur nach 2, 3, 4; nach пять braucht man den Genitiv Plural мяче́й
# schyot/richtig
Почти́ | fast | freundliche Korrektur
Пе́тя | Petja | Anrede
Пять мяче́й | fünf Bälle | Genitiv Plural, denn so verlangt es пять: мяч → мяче́й
# schyot/verstanden
Пять мяче́й | fünf Bälle | Petja wiederholt richtig: nach пять der Genitiv Plural
Я по́нял | ich habe verstanden | Vergangenheit von поня́ть (vollendet: jetzt ist es klar); männliche Form
# schyot/regel
Оди́н мяч | ein Ball | nach оди́н der Nominativ Singular
два мяча́ | zwei Bälle | nach два der Genitiv Singular
пять мяче́й | fünf Bälle | nach пять der Genitiv Plural
# schyot/apfelfrage
А́ня | Anja | Anrede; Kurzform von А́нна
ско́лько | wie viele | Fragewort; danach steht der Genitiv
здесь | hier | Ort (wo?)
я́блок | Äpfel | Genitiv Plural, denn so verlangt es ско́лько: я́блоко → я́блок
# schyot/apfel
Шесть я́блок | sechs Äpfel | Genitiv Plural, denn ab 5: я́блоко → я́блок (das -о fällt weg)
# schyot/ende
Молодцы́ | prima | Lob an mehrere
Вы счита́ете | ihr zählt | von счита́ть; zu вы (ihr) gehört die Endung -ете
до десяти́ | bis zehn | Genitiv, denn so verlangt es до (bis): де́сять → десяти́
# slozhenie/start
Сего́дня | heute | gesprochen „сево́дня“
мы скла́дываем | addieren wir | von скла́дывать (unvollendet: womit man sich beschäftigt); zu мы gehört -ем
чи́сла | Zahlen | Akkusativ Plural, denn wen oder was?; wie der Nominativ; число́ → чи́сла
# slozhenie/zeichen
Э́то плюс | das ist plus | ohne Wort für „ist“; плюс ist der Name des Zeichens
а | und | stellt das zweite Zeichen daneben
э́то равно́ | das ist gleich | равно́ ist der Name des Zeichens „=“
# slozhenie/frage1
Ско́лько бу́дет | wie viel ist | wörtlich „wie viel wird sein“; бу́дет ist die Zukunft von быть
два плюс три | zwei plus drei | Zahlen in der Grundform, плюс ändert nichts daran
# slozhenie/antwort1
Два плюс три | zwei plus drei | die Rechnung, Grundformen
пять | ist fünf | das Ergebnis; der Gedankenstrich davor steht für „ist“
# slozhenie/lob
Пра́вильно | richtig | Lob für die Antwort
Ма́ша | Mascha | Anrede; Kurzform von Мари́я
Молоде́ц | gut gemacht | wörtlich „Prachtkerl“, für Jungen und Mädchen
# slozhenie/frage2
Ми́ша | Mischa | Anrede: so ruft man ein Kind auf
ско́лько бу́дет | wie viel ist | wörtlich „wie viel wird sein“
четы́ре плюс четы́ре | vier plus vier | Zahlen in der Grundform
# slozhenie/falsch
Семь | sieben | falsches Ergebnis: vier plus vier ist во́семь (acht), nicht семь
# slozhenie/nachzaehlen
Дава́й посчита́ем | lass uns zählen | дава́й + „wir“-Form = Vorschlag; посчита́ть ist vollendet: bis zum Ergebnis
я́блоки | die Äpfel | Akkusativ Plural, denn wen oder was?; wie der Nominativ: я́блоко → я́блоки
вме́сте | zusammen | wie zählen wir?
# slozhenie/acht
Ой | oh! | Ausruf, wenn man seinen Fehler bemerkt
Четы́ре плюс четы́ре | vier plus vier | die Rechnung
во́семь | ist acht | das Ergebnis; der Gedankenstrich steht für „ist“
# slozhenie/anja
У А́ни | Anja hat | wörtlich „bei Anja“: Genitiv, denn so verlangt es у: А́ня → А́ни
три я́блока | drei Äpfel | Genitiv Singular nach три: я́блоко → я́блока
# slozhenie/mama
Ма́ма | Mama | Nominativ, das Subjekt (wer?)
даёт | gibt | von дава́ть; unvollendet, denn es passiert gerade
ей | ihr | Dativ, denn wem?: она́ → ей
ещё | noch | zusätzlich zu den drei
два я́блока | zwei Äpfel | nach два der Genitiv Singular: я́блока
# slozhenie/wieviel
Ско́лько | wie viele | Fragewort; das zugehörige я́блок steht etwas später
тепе́рь | jetzt | nach der Veränderung
я́блок | Äpfel | Genitiv Plural, denn so verlangt es ско́лько
у А́ни | hat Anja | wörtlich „bei Anja“: Genitiv nach у
# slozhenie/fuenf
У меня́ | ich habe | wörtlich „bei mir“: Genitiv, denn so verlangt es у: я → меня́
пять я́блок | fünf Äpfel | nach пять der Genitiv Plural: я́блок
# slozhenie/ende
Отли́чно | ausgezeichnet | starkes Lob
Тепе́рь | jetzt | nach dieser Stunde
вы уме́ете | könnt ihr | von уме́ть; zu вы gehört die Endung -ете
скла́дывать | addieren | Grundform, denn nach уме́ть steht der Infinitiv; unvollendet: eine Fähigkeit
# vychitanie/start
Сего́дня | heute | gesprochen „сево́дня“
мы вычита́ем | ziehen wir ab | von вычита́ть (unvollendet: womit man sich beschäftigt); zu мы gehört -ем
# vychitanie/zeichen
Э́то ми́нус | das ist minus | ohne Wort für „ist“
мы что́-то убира́ем | wir nehmen etwas weg | что́-то (etwas) ist Akkusativ, denn was?; убира́ем von убира́ть
# vychitanie/tisch
На столе́ | auf dem Tisch | Präpositiv, denn wo?: стол → на столе́
семь я́блок | sind sieben Äpfel | „sind“ entfällt; nach семь der Genitiv Plural: я́блок
# vychitanie/nimmt
Пе́тя | Petja | Nominativ, das Subjekt (wer?)
берёт | nimmt | von брать; unvollendet, denn er tut es gerade
два я́блока | zwei Äpfel | nach два der Genitiv Singular: я́блока
# vychitanie/rest
Ско́лько я́блок | wie viele Äpfel | Genitiv Plural, denn so verlangt es ско́лько
оста́лось | sind übrig geblieben | Vergangenheit von оста́ться (vollendet: Ergebnis); nach Mengen sächliche Form auf -ось
# vychitanie/anja
Оста́лось | es sind übrig | wörtlich „es blieb“; bei Mengen sächliche Form
пять я́блок | fünf Äpfel | nach пять der Genitiv Plural: я́блок
# vychitanie/satz
Пра́вильно | richtig | Lob für die Antwort
Семь ми́нус два | sieben minus zwei | die Rechnung, Grundformen
пять | ist fünf | der Gedankenstrich davor steht für „ist“
# vychitanie/frage2
А | und | leitet zur nächsten Aufgabe über
ско́лько бу́дет | wie viel ist | wörtlich „wie viel wird sein“
де́сять ми́нус четы́ре | zehn minus vier | Zahlen in der Grundform, ми́нус ändert nichts daran
# vychitanie/falsch
Пять | fünf | falsches Ergebnis: zehn minus vier ist шесть (sechs), nicht пять
# vychitanie/streichen
Не совсе́м | nicht ganz | не = nicht, совсе́м = ganz
Зачеркни́ | streich durch | Aufforderung an „du“, von зачеркну́ть (vollendet: einmal, ganz)
четы́ре | vier | Akkusativ, denn was streichen?; sieht aus wie die Grundform
и посчита́й | und zähl | zweite Aufforderung an „du“, von посчита́ть (vollendet)
# vychitanie/sechs
Шесть | sechs | die richtige Antwort
Оста́лось шесть | sechs sind übrig | wörtlich „es blieb sechs“: bei Mengen sächliche Form
# vychitanie/mascha
А | und | leitet die nächste Aufgabe ein
де́вять ми́нус де́вять | neun minus neun | Grundformen; die Stimme macht daraus eine Frage
# vychitanie/null
Ноль | null | das Ergebnis
Ничего́ не оста́лось | nichts ist übrig geblieben | ничего́ ist Genitiv von ничто́; bei Verneinung bleibt не zusätzlich stehen
# vychitanie/ende
Молодцы́ | prima | Lob an mehrere
Вы хорошо́ счита́ете | ihr rechnet gut | счита́ете von счита́ть mit -ете zu вы; хорошо́ = gut (wie?)
# vremya/start
Де́ти | Kinder | Anrede; Mehrzahl von ребёнок
кото́рый сейча́с час | wie spät ist es jetzt | wörtlich „welche Stunde ist jetzt?“; кото́рый ist männlich wie час
# vremya/zeiger
Вот часы́ | hier ist eine Uhr | часы́ gibt es als „Uhr“ nur in der Mehrzahl
Э́то стре́лки | das sind die Zeiger | Nominativ Plural nach э́то; Einzahl: стре́лка
# vremya/eins
Сейча́с | jetzt ist es | wörtlich „jetzt“; „ist es“ entfällt
час | ein Uhr | Nominativ; „eins“ lässt man weg
# vremya/zwei
А тепе́рь | und jetzt | а führt weiter, тепе́рь = jetzt (nach einer Änderung)
два часа́ | zwei Uhr | Genitiv Singular, denn so verlangt es два: час → часа́
# vremya/drei
Три часа́ | drei Uhr | Genitiv Singular nach три: часа́
Четы́ре часа́ | vier Uhr | auch nach четы́ре часа́, betont hinten
# vremya/frage
Ми́ша | Mischa | Anrede
кото́рый час | wie spät ist es | wörtlich „welche Stunde?“; Nominativ, ohne „ist“
# vremya/irrtum
Пять | fünf | die Zahl stimmt
часа́ | Uhr (falsche Form) | falsch: часа́ passt nur nach 2, 3, 4; nach пять braucht man den Genitiv Plural часо́в
# vremya/richtig
Почти́ | fast | freundliche Korrektur
Пять часо́в | fünf Uhr | Genitiv Plural, denn so verlangt es пять: час → часо́в
# vremya/sieben
А э́то | und das ist | а führt weiter; „ist“ entfällt
семь часо́в | sieben Uhr | nach семь der Genitiv Plural: часо́в
# vremya/acht
В во́семь часо́в | um acht Uhr | в + Akkusativ, denn wann?; часо́в steht wegen во́семь im Genitiv Plural
начина́ется | beginnt | von начина́ться; -ся, weil der Unterricht „sich beginnt“; unvollendet: regelmäßig
уро́к | der Unterricht | Nominativ, das Subjekt (was beginnt?)
# vremya/mittag
А | und | führt weiter zur nächsten Uhrzeit
в двена́дцать | um zwölf | в + Akkusativ, denn wann?
мы обе́даем | essen wir zu Mittag | von обе́дать; zu мы gehört -ем
# vremya/regel
Час | ein Uhr | bei 1 die Grundform
два часа́ | zwei Uhr | nach 2 der Genitiv Singular
пять часо́в | fünf Uhr | nach 5 der Genitiv Plural
# vremya/halb
А э́то | und das ist | „ist“ entfällt
полови́на пе́рвого | halb eins | wörtlich „Hälfte der ersten“: пе́рвого ist Genitiv (wovon?), gesprochen „пе́рвово“
# vremya/ende
Сейча́с | jetzt ist es | „ist es“ entfällt
двена́дцать три́дцать | zwölf Uhr dreißig | erst die Stunde, dann die Minuten, beides als bloße Zahl
# kto_chto/chto
Смотри́те | schaut | Aufforderung an mehrere, von смотре́ть
Что э́то | was ist das | что = was (bei Dingen); ohne Wort für „ist“
# kto_chto/yabloko
Э́то | das ist | ohne Wort für „ist“
я́блоко | ein Apfel | Nominativ nach э́то; sächlich, Endung -о
# kto_chto/ist
По-неме́цки | auf Deutsch | wie, in welcher Sprache?; mit Bindestrich, ändert sich nie
«das ist» | „das ist“ | die deutschen Wörter
по-ру́сски | auf Russisch | wie, in welcher Sprache?
про́сто | einfach | nur ein Wort genügt
«э́то» | „э́то“ | heißt „das“ und zugleich „das ist“
# kto_chto/stol
Э́то стол | das ist ein Tisch | Nominativ nach э́то; стол ist männlich
а | und | stellt den zweiten Gegenstand daneben
э́то стул | das ist ein Stuhl | wieder Nominativ; стул ist männlich
# kto_chto/ktoeto
А | und | leitet die neue Frage ein
кто э́то | wer ist das | кто = wer (Menschen und Tiere); ohne „ist“
# kto_chto/koshka
Э́то ко́шка | das ist eine Katze | Nominativ nach э́то; ко́шка ist weiblich (-а)
# kto_chto/spalten
Лю́ди и живо́тные | Menschen und Tiere | Nominativ Plural; лю́ди ist die Mehrzahl von челове́к
«кто?» | „wer?“ | so fragt man nach Lebewesen; der Gedankenstrich heißt: dazu gehört
Ве́щи | Dinge | Nominativ Plural von вещь
«что?» | „was?“ | so fragt man nach Dingen
# kto_chto/mama
Кто э́то | wer ist das | кто, denn es geht um einen Menschen
Э́то | das ist | ohne Wort für „ist“
моя́ ма́ма | meine Mama | Nominativ; ма́ма ist weiblich, darum моя́
# kto_chto/hund
Ми́ша | Mischa | Anrede
э́то ко́шка | ist das eine Katze | wie die Aussage, nur geht die Stimme bei ко́шка hoch
# kto_chto/net
Нет | nein | Antwort auf die Frage
э́то не ко́шка | das ist keine Katze | не steht direkt vor dem verneinten Wort
Э́то соба́ка | das ist ein Hund | Nominativ nach э́то; соба́ка ist weiblich
# kto_chto/direktor
А что э́то | und was ist das | falsches Fragewort: nach einem Menschen fragt man mit кто, nicht mit что
Э́то дире́ктор | das ist der Direktor | Nominativ nach э́то
# kto_chto/kto
Пе́тя | Petja | Anrede
Дире́ктор | der Direktor | Nominativ, das Subjekt
не стол | ist kein Tisch | не = kein; der Gedankenstrich steht für „ist“
Кто э́то | wer ist das | so ist es richtig: кто, denn ein Mensch
# kto_chto/klass
А э́то | und das ist | „ist“ entfällt
наш класс | unsere Klasse | Nominativ; класс ist männlich, darum наш
# rod/start
Сего́дня | heute | gesprochen „сево́дня“
он, она́ и оно́ | er, sie und es | die drei Wörter für die drei Geschlechter; и = und
# rod/stol
Стол | der Tisch | Nominativ, das Subjekt
он | ist männlich | wörtlich „er“; der Gedankenstrich steht für „ist“
Мой стол | mein Tisch | мой ist die männliche Form, passend zu стол
# rod/kniga
Кни́га | das Buch | Nominativ, das Subjekt
она́ | ist weiblich | wörtlich „sie“, wegen der Endung -а
Моя́ кни́га | mein Buch | моя́ ist die weibliche Form, passend zu кни́га
# rod/okno
Окно́ | das Fenster | Nominativ, das Subjekt
оно́ | ist sächlich | wörtlich „es“, wegen der Endung -о
Моё окно́ | mein Fenster | моё ist die sächliche Form, passend zu окно́
# rod/endung
Смотри́те на после́днюю бу́кву | schaut auf den letzten Buchstaben | смотре́ть на + Akkusativ, denn wohin?: после́дняя бу́ква → после́днюю бу́кву
# rod/dom
Дом | das Haus | Nominativ, das Subjekt
он | ist männlich | wörtlich „er“, weil дом auf einen Mitlaut endet
Мой дом | mein Haus | мой, denn дом ist männlich
# rod/ruchka
Где | wo | Frage nach dem Ort
моя́ ру́чка | mein Stift | Nominativ; ру́чка ist weiblich, darum моя́
Вот она́ | da ist er | вот zeigt hin; она́ (sie), weil ру́чка weiblich ist
# rod/fehler
А э́то | und das ist | „ist“ entfällt
моя́ я́блоко | mein Apfel (falsche Form) | falsch: моя́ ist weiblich, я́блоко aber sächlich (-о); richtig: моё я́блоко
# rod/moyo
Не «моя́» | nicht „моя́“ | не verneint die falsche Form
а «моё я́блоко» | sondern „mein Apfel“ | а = sondern; моё, denn я́блоко ist sächlich
Ми́ша | Mischa | Anrede
# rod/papa
А па́па | und Papa? | а knüpft eine neue Frage an
Па́па | ist Papa | Nominativ, das Subjekt
она́ | eine „sie“ | falsch vermutet: па́па endet zwar auf -а, ist aber männlich
# rod/papa2
Нет | nein | Petja irrt sich
Па́па | Papa | Nominativ, das Subjekt
мужчи́на | ist ein Mann | Nominativ hinter dem Gedankenstrich („ist“); trotz -а männlich
он | „er“ | also das männliche Wort
мой па́па | mein Papa | мой (männlich), denn hier zählt das natürliche Geschlecht
# rod/weich
Слова́ | Wörter | Akkusativ Plural, denn was muss man sich merken?; wie der Nominativ: сло́во → слова́
на мя́гкий знак | auf Weichheitszeichen | на + Akkusativ = „endend auf“; wie der Nominativ, weil Sache
на́до запо́мнить | muss man sich merken | на́до + Infinitiv = „man muss“; запо́мнить ist vollendet: einmal und behalten
# rod/dver
Дверь | die Tür | Nominativ, das Subjekt
она́ | ist weiblich | wörtlich „sie“
а день | der Tag aber | а stellt gegenüber; день = Tag
он | ist männlich | wörtlich „er“, obwohl auch день auf -ь endet
# mnozhestvennoe/stol
Вот стол | hier ist ein Tisch | вот zeigt hin; Einzahl, Grundform
А вот столы́ | und hier sind Tische | Nominativ Plural: стол → столы́
# mnozhestvennoe/lampa
Ла́мпа | eine Lampe | Nominativ Singular
ла́мпы | Lampen | Nominativ Plural: -а wird zu -ы
# mnozhestvennoe/okno
Окно́ | ein Fenster | Nominativ Singular
о́кна | Fenster (Mehrzahl) | Nominativ Plural: -о wird zu -а, Betonung vorne
# mnozhestvennoe/fehler
Кни́га | ein Buch | Nominativ Singular
кни́гы | „knigy“ (falsch) | falsch: nach г schreibt man nie ы; richtig ist кни́ги
# mnozhestvennoe/igi
Нет | nein | Mischa hat einen Fehler gemacht
Ми́ша | Mischa | Anrede
по́сле «гэ» | nach „г“ | nach по́сле steht der Genitiv; der Buchstabenname гэ ändert sich aber nicht
пи́шется «и» | schreibt man „и“ | wörtlich „schreibt sich“, von писа́ться
Кни́ги | Bücher | Nominativ Plural, richtig mit и
# mnozhestvennoe/regel
По́сле | nach | verlangt den Genitiv; die Buchstabennamen ändern sich aber nicht
«гэ», «ка», «ха», «жэ», «че», «ша», «ща» | г, к, х, ж, ч, ш, щ | die Namen der sieben Buchstaben
пи́шется «и» | schreibt man „и“ | wörtlich „schreibt sich и“, von писа́ться
# mnozhestvennoe/ruchki
Ру́чка | Stift | Nominativ Singular
ру́чки | Stifte | Nominativ Plural: nach к steht и
нож | Messer (eines) | Nominativ Singular
ножи́ | Messer (mehrere) | Nominativ Plural: nach ж steht и; die Betonung geht ans Ende
# mnozhestvennoe/dver
Дверь | Tür | Nominativ Singular
две́ри | Türen | Nominativ Plural: -ь wird zu -и
неде́ля | Woche | Nominativ Singular
неде́ли | Wochen | Nominativ Plural: -я wird zu -и
# mnozhestvennoe/yabloko
Я́блоко | ein Apfel | Nominativ Singular, sächlich
я́блоки | Äpfel | Nominativ Plural mit -и: eine Ausnahme
# mnozhestvennoe/stul
А стул | und der Stuhl? | а leitet die Frage ein; Nominativ Singular
Сту́лья | Stühle | Nominativ Plural, Sonderform auf -ья
# mnozhestvennoe/doma
Дом | Haus | Nominativ Singular
дома́ | Häuser | Nominativ Plural mit betontem -а́
го́род | Stadt | Nominativ Singular, im Russischen männlich
города́ | Städte | Nominativ Plural mit betontem -а́
# mnozhestvennoe/deti
Оди́н | einer | Nominativ, männlich
ребёнок | ist ein Kind | Nominativ hinter dem Gedankenstrich („ist“)
а мы все | wir alle aber | а stellt gegenüber; все = alle
де́ти | sind Kinder | Nominativ Plural, ganz eigenes Wort zu ребёнок
# mnozhestvennoe/moi
Мой стол | mein Tisch | Einzahl: мой (männlich)
мои́ столы́ | meine Tische | Mehrzahl: мой → мои́, стол → столы́
# mnozhestvennoe/pirogi
Мой пиро́г | mein Kuchen | Einzahl; пиро́г ist männlich
мои́ пироги́ | meine Kuchen | Mehrzahl: nach г steht и
# glagol/ya
Что я де́лаю | was mache ich | что = was; де́лаю von де́лать, zu я gehört -ю
Я чита́ю | ich lese | von чита́ть; unvollendet, denn es geschieht gerade
# glagol/vopros
Ми́ша | Mischa | Anrede
что ты де́лаешь | was machst du | де́лаешь von де́лать; zu ты (du) gehört -ешь
# glagol/tozhe
Я то́же чита́ю | ich lese auch | то́же = auch; чита́ю von чита́ть, zu я gehört -ю
# glagol/komiks
Ты чита́ешь | du liest | von чита́ть; zu ты gehört -ешь
ко́микс | einen Comic | Akkusativ, denn was?; bei Dingen (männlich) wie der Nominativ
Ми́ша | Mischa | Anrede am Satzende
# glagol/on
Пе́тя чита́ет | Petja liest | von чита́ть; Petja ist „er“, darum -ет
А́ня то́же чита́ет | Anja liest auch | Anja ist „sie“, auch -ет; то́же = auch
# glagol/my
Мы чита́ем | wir lesen | von чита́ть; zu мы gehört -ем
кни́гу | ein Buch | Akkusativ, denn was?: кни́га → кни́гу
# glagol/vy
Вы чита́ете | ihr lest | von чита́ть; zu вы gehört -ете
о́чень хорошо́ | sehr gut | wie lest ihr?
# glagol/fehler
А они́ | und sie? | они́ = sie (mehrere)
Они́ чита́ет | sie „liest“ (falsch) | falsch: чита́ет gehört zu он oder она́; zu они́ braucht man чита́ют
# glagol/oni
Нет | nein | Petja hat einen Fehler gemacht
Пе́тя | Petja | Anrede
они́ чита́ют | sie lesen | von чита́ть; zu они́ gehört -ют
# glagol/govor1
Тепе́рь «говори́ть» | jetzt „sprechen“ | говори́ть ist die Grundform, unvollendet
я говорю́ | ich spreche | zu я gehört -ю
ты говори́шь | du sprichst | zu ты gehört hier -ишь
# glagol/govor2
Он говори́т | er spricht | von говори́ть: Endung -ит
мы говори́м | wir sprechen | zu мы gehört -им
вы говори́те | ihr sprecht | zu вы gehört -ите
# glagol/govor3
Они́ говоря́т | sie sprechen | von говори́ть; zu они́ gehört -ят
по-ру́сски | Russisch | wörtlich „auf Russisch“ (wie?); ändert sich nie
# glagol/petya
Пе́тя | Petja | Anrede
что ты де́лаешь | was machst du | де́лаешь von де́лать mit -ешь zu ты
# glagol/dumayu
Ничего́ не де́лаю | ich mache nichts | ничего́ (Genitiv von ничто́) braucht zusätzlich не; я fehlt, -ю zeigt es
Я ду́маю | ich denke nach | von ду́мать; unvollendet, denn er ist gerade dabei
# gde/vopros
Где | wo | Frage nach dem Ort
моя́ кни́га | ist mein Buch | Nominativ, das Subjekt; „ist“ entfällt
# gde/nastole
Кни́га | das Buch | Nominativ, das Subjekt
на столе́ | liegt auf dem Tisch | Präpositiv, denn wo?: стол → на столе́
# gde/vstole
А тепе́рь | und jetzt | а führt weiter; тепе́рь = jetzt (nach einer Änderung)
кни́га | ist das Buch | Nominativ, das Subjekt; „ist“ entfällt
в столе́ | im Tisch | Präpositiv, denn wo?: стол → в столе́; в = drinnen
# gde/regel
На столе́ | „auf dem Tisch“ | Präpositiv, denn wo?; на = auf
све́рху | ist obendrauf | Wort für „oben“; der Gedankenstrich steht für „ist“
в столе́ | „im Tisch“ | Präpositiv, denn wo?; в = in
внутри́ | ist drinnen | Wort für „innen“; ändert sich nie
# gde/endung
Стол | Tisch | Grundform (Nominativ)
на столе́ | auf dem Tisch | Präpositiv, denn wo?: Endung -е kommt dazu
шко́ла | Schule | Grundform (Nominativ)
в шко́ле | in der Schule | Präpositiv, denn wo?: -а wird zu -е
# gde/shkole
Мы | wir sind | Nominativ; „sind“ entfällt
в шко́ле | in der Schule | Präpositiv, denn wo?: шко́ла → в шко́ле
# gde/fehler
А кот то́же | und der Kater ist auch | кот ist das Subjekt; то́же = auch, „ist“ entfällt
в шко́ла | in „Schula“ (falsch) | falsch: wo? verlangt den Präpositiv, also в шко́ле
# gde/richtig
Где | wo | die Frage, die den Präpositiv verlangt
В шко́ле | in der Schule | Präpositiv, denn wo?: шко́ла → в шко́ле
Пе́тя | Petja | Anrede
Не «в шко́ла» | nicht „в шко́ла“ | не weist die falsche Form zurück: die Grundform geht hier nicht
# gde/rabota
Моя́ ма́ма | meine Mama | Nominativ; „ist“ entfällt
на рабо́те | ist bei der Arbeit | Präpositiv, denn wo?: рабо́та → на рабо́те; bei Arbeit sagt man на
# gde/moskva
А мой па́па | und mein Papa | па́па ist männlich, darum мой
в Москве́ | ist in Moskau | Präpositiv, denn wo?: Москва́ → в Москве́
# gde/sumka
Ой | huch! | Ausruf der Überraschung
В су́мке | in der Tasche | Präpositiv, denn wo?: су́мка → в су́мке
соба́ка | ist ein Hund | Nominativ, das Subjekt; „ist“ entfällt
# gde/tetradi
А где | und wo sind | где = wo?; „sind“ entfällt
твои́ тетра́ди | deine Hefte | Nominativ Plural: тетра́дь → тетра́ди; твой → твои́
Пе́тя | Petja | Anrede
# gde/doma
Тетра́ди | die Hefte | Nominativ Plural, das Subjekt
до́ма | sind zu Hause | wo?; festes Wort ohne в
Они́ отдыха́ют | sie ruhen sich aus | von отдыха́ть; zu они́ gehört -ют; ohne -ся, obwohl deutsch „sich“
"""
