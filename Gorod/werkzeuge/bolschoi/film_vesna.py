"""Aufführung: „Das Frühlingsopfer“ (Strawinsky; Uraufführung Paris 29.5.1913, Choreografie Nijinsky, Ausstattung Roerich). Still: Musik bis Ende 2041 geschützt. Vereinfacht."""

FILM = dict(
  id='vesna', jahr='1913', ru='Весна́ свяще́нная', de='Das Frühlingsopfer · ohne Musik', farbe='#5a6a20',
  video=dict(id='U_4K4XhzIbM', titel='Strawinsky: Le sacre du printemps, Alain Altinoglu', kanal='hr-Sinfonieorchester'),
  szenen=[
    dict(id='zemlya', ru='Весно́й пле́мя выхо́дит встреча́ть тепло́.', de='Im Frühling zieht der Stamm hinaus, um die Wärme zu begrüßen.'),
    dict(id='starets', ru='Мудре́ц целу́ет зе́млю, что́бы она́ просну́лась.', de='Der Weise küsst die Erde, damit sie erwacht.'),
    dict(id='khorovod', ru='Де́вушки во́дят хорово́д.', de='Die Mädchen tanzen den Reigen.'),
    dict(id='vybor', ru='Одну́ из них выбира́ют для же́ртвы.', de='Eine von ihnen wird für das Opfer ausgewählt.'),
    dict(id='predki', ru='Старе́йшины в медве́жьих шку́рах смо́трят мо́лча.', de='Die Ältesten in Bärenfellen schauen schweigend zu.'),
    dict(id='tanets', ru='Избра́нница танцу́ет, пока́ не па́дает без сил.', de='Die Auserwählte tanzt, bis sie kraftlos zusammenbricht.'),
    dict(id='skandal', ru='В Пари́же пу́блика устро́ила сканда́л пря́мо в за́ле.', de='In Paris machte das Publikum mitten im Saal einen Skandal.'),
  ],
  fragen=[
    dict(ru='Когда́ происхо́дит де́йствие?', de='Wann spielt das Stück?', richtig=('Весно́й.', 'Im Frühling.'),
         falsch=[('Зимо́й.', 'Im Winter.', 'Der Titel sagt es: Весна́.'), ('О́сенью.', 'Im Herbst.', 'Lies den ersten Satz.')]),
    dict(ru='Что де́лают де́вушки?', de='Was tun die Mädchen?', richtig=('Во́дят хорово́д.', 'Sie tanzen den Reigen.'),
         falsch=[('Пеку́т блины́.', 'Sie backen Pfannkuchen.', 'Davon ist nicht die Rede.'), ('Шьют пла́тья.', 'Sie nähen Kleider.', 'Sie tanzen.')]),
    dict(ru='Где случи́лся сканда́л?', de='Wo gab es den Skandal?', richtig=('В Пари́же.', 'In Paris.'),
         falsch=[('В Москве́.', 'In Moskau.', 'Die Uraufführung war nicht in Moskau.'), ('В Ло́ндоне.', 'In London.', 'Lies den letzten Satz.')]),
  ],
)
