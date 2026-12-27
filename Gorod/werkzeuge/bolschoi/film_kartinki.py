"""Konzert mit Ausstellung: „Bilder einer Ausstellung“ (Mussorgski 1874, Klavier; Orchesterfassung Ravel 1922). Die Bilder auf der Bühne sind selbst gemalt, nicht die von Hartmann."""

FILM = dict(
  id='kartinki', jahr='1874', ru='Карти́нки с вы́ставки', de='Bilder einer Ausstellung', farbe='#24463a', musik='klang/kartinki.ogg',
  szenen=[
    dict(id='pamyat', ru='Му́соргский написа́л э́ту му́зыку в па́мять о дру́ге.', de='Mussorgski schrieb diese Musik im Gedenken an einen Freund.'),
    dict(id='gartman', ru='Худо́жник Ви́ктор Га́ртман у́мер, и его́ друзья́ устро́или вы́ставку.', de='Der Maler Viktor Hartmann war gestorben, und seine Freunde richteten eine Ausstellung ein.'),
    dict(id='progulka', ru='Мы хо́дим по за́лу от карти́ны к карти́не: э́то «Прогу́лка».', de='Wir gehen durch den Saal von Bild zu Bild: Das ist die „Promenade“.'),
    dict(id='gnom', ru='Вот гном: он хрома́ет и пры́гает на кри́вых но́жках.', de='Da ist der Gnom: Er hinkt und hüpft auf krummen Beinchen.'),
    dict(id='zamok', ru='У ста́рого за́мка трубаду́р поёт гру́стную пе́сню.', de='Vor dem alten Schloss singt ein Troubadour ein trauriges Lied.'),
    dict(id='izba', ru='Изба́ на ку́рьих но́жках: в ней живёт Ба́ба-Яга́.', de='Die Hütte auf Hühnerbeinen: Darin wohnt die Baba-Jaga.'),
    dict(id='stupa', ru='Но́чью она́ лети́т в сту́пе и замета́ет след метло́й.', de='Nachts fliegt sie im Mörser und verwischt ihre Spur mit dem Besen.'),
    dict(id='vorota', ru='В конце́ открыва́ются Богаты́рские воро́та, и звоня́т колокола́.', de='Am Ende öffnet sich das große Heldentor, und die Glocken läuten.'),
    dict(id='ravel', ru='Для орке́стра э́ти пье́сы пото́м перерабо́тал францу́з Мори́с Раве́ль.', de='Für Orchester hat diese Stücke später der Franzose Maurice Ravel bearbeitet.'),
  ],
  fragen=[
    dict(ru='Почему́ Му́соргский написа́л э́ту му́зыку?', de='Warum schrieb Mussorgski diese Musik?', richtig=('В па́мять о дру́ге.', 'Im Gedenken an einen Freund.'),
         falsch=[('Для корона́ции царя́.', 'Für eine Krönung.', 'Lies den ersten Satz.'), ('Для бале́та.', 'Für ein Ballett.', 'Es ist ein Klavierzyklus.')]),
    dict(ru='Кто живёт в избе́ на ку́рьих но́жках?', de='Wer wohnt in der Hütte auf Hühnerbeinen?', richtig=('Ба́ба-Яга́.', 'Die Baba-Jaga.'),
         falsch=[('Гном.', 'Der Gnom.', 'Der Gnom ist ein eigenes Bild.'), ('Трубаду́р.', 'Der Troubadour.', 'Er singt am Schloss.')]),
    dict(ru='Кто перерабо́тал пье́сы для орке́стра?', de='Wer hat die Stücke für Orchester bearbeitet?', richtig=('Мори́с Раве́ль.', 'Maurice Ravel.'),
         falsch=[('Ви́ктор Га́ртман.', 'Viktor Hartmann.', 'Hartmann war der Maler.'), ('Пётр Чайко́вский.', 'Pjotr Tschaikowski.', 'Er schrieb die Ballette.')]),
  ],
)
