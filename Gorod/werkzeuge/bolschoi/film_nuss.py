"""Aufführung: „Der Nussknacker“ (Tschaikowski; Uraufführung Mariinski-Theater 1892, nach E. T. A. Hoffmann). Handlung stark vereinfacht."""

FILM = dict(
  id='nuss', jahr='1892', ru='Щелку́нчик', de='Der Nussknacker', farbe='#3d1f4e', musik='klang/nuss.ogg',
  szenen=[
    dict(id='elka', ru='Наступи́л кану́н Рождества́.', de='Der Heiligabend ist gekommen.'),
    dict(id='podarok', ru='Кре́стный да́рит Ма́ше щелку́нчика.', de='Der Patenonkel schenkt Mascha einen Nussknacker.'),
    dict(id='brat', ru='Брат лома́ет игру́шку, и де́вочка пла́чет.', de='Der Bruder macht das Spielzeug kaputt, und das Mädchen weint.'),
    dict(id='noch', ru='Уже́ по́лночь, а мне не спи́тся.', de='Es ist schon Mitternacht, und ich kann nicht schlafen.', wer=('Ма́ша', 'Mascha'), stimme='weiblich'),
    dict(id='myshi', ru='Из всех угло́в выхо́дят мы́ши во главе́ с мыши́ным королём.', de='Aus allen Ecken kommen Mäuse, angeführt vom Mäusekönig.'),
    dict(id='boy', ru='Щелку́нчик ожива́ет и ведёт солда́тиков в бой.', de='Der Nussknacker wird lebendig und führt die Zinnsoldaten in den Kampf.'),
    dict(id='tufelka', ru='Ма́ша броса́ет ту́фельку в мыши́ного короля́.', de='Mascha wirft ihr Schühchen nach dem Mäusekönig.'),
    dict(id='prints', ru='Щелку́нчик превраща́ется в прекра́сного при́нца.', de='Der Nussknacker verwandelt sich in einen schönen Prinzen.'),
    dict(id='sneg', ru='Они́ летя́т сквозь засне́женный лес.', de='Sie fliegen durch den verschneiten Wald.'),
    dict(id='slasti', ru='В ца́рстве сла́достей танцу́ет фе́я Драже́.', de='Im Reich der Süßigkeiten tanzt die Zuckerfee.'),
    dict(id='utro', ru='У́тром Ма́ша просыпа́ется под ёлкой со щелку́нчиком в рука́х.', de='Am Morgen wacht Mascha unter dem Tannenbaum auf, den Nussknacker in den Händen.'),
  ],
  fragen=[
    dict(ru='Кто да́рит Ма́ше щелку́нчика?', de='Wer schenkt Mascha den Nussknacker?', richtig=('Кре́стный.', 'Der Patenonkel.'),
         falsch=[('Брат.', 'Der Bruder.', 'Der Bruder macht ihn kaputt.'), ('Мыши́ный коро́ль.', 'Der Mäusekönig.', 'Er ist der Feind.')]),
    dict(ru='Что Ма́ша броса́ет в короля́?', de='Was wirft Mascha nach dem König?', richtig=('Ту́фельку.', 'Ein Schühchen.'),
         falsch=[('Оре́х.', 'Eine Nuss.', 'Lies den Satz mit броса́ет.'), ('Поду́шку.', 'Ein Kissen.', 'Es war ein Schuh.')]),
    dict(ru='Где танцу́ет фе́я Драже́?', de='Wo tanzt die Zuckerfee?', richtig=('В ца́рстве сла́достей.', 'Im Reich der Süßigkeiten.'),
         falsch=[('В засне́женном лесу́.', 'Im verschneiten Wald.', 'Dort fliegen sie nur hindurch.'), ('Под ёлкой.', 'Unter dem Tannenbaum.', 'Dort wacht Mascha am Ende auf.')]),
  ],
)
