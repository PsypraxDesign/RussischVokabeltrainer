"""Aufführung: „Boris Godunow“ (Mussorgski; Uraufführung Petersburg 1874, nach Puschkin). Handlung stark vereinfacht."""

FILM = dict(
  id='boris', jahr='1874', ru='Бори́с Годуно́в', de='Boris Godunow', farbe='#5e1a14', musik='klang/boris.ogg',
  szenen=[
    dict(id='narod', ru='Наро́д стои́т на пло́щади и про́сит Бори́са стать царём.', de='Das Volk steht auf dem Platz und bittet Boris, Zar zu werden.'),
    dict(id='koronatsiya', ru='Под звон колоколо́в Бори́са венча́ют на ца́рство.', de='Unter Glockengeläut wird Boris zum Zaren gekrönt.'),
    dict(id='toska', ru='Душа́ скорби́т, и мне стра́шно.', de='Die Seele trauert, und mir ist bange.', wer=('Бори́с', 'Boris'), stimme='maennlich'),
    dict(id='pimen', ru='В ти́хой ке́лье ста́рый мона́х Пи́мен пи́шет ле́топись.', de='In seiner stillen Zelle schreibt der alte Mönch Pimen eine Chronik.'),
    dict(id='sluh', ru='Говоря́т, что царе́вича Дми́трия уби́ли по прика́зу Бори́са.', de="Man sagt, der Zarensohn Dmitri sei auf Befehl Boris' getötet worden.", wer=('Пи́мен', 'Pimen'), stimme='maennlich'),
    dict(id='samozvanets', ru='Молодо́й мона́х Григо́рий бежи́т в Литву́ и называ́ет себя́ Дми́трием.', de='Der junge Mönch Grigori flieht nach Litauen und nennt sich Dmitri.'),
    dict(id='sovest', ru='Мне ка́жется, я ви́жу окрова́вленного ма́льчика!', de='Mir ist, als sähe ich ein blutüberströmtes Kind!', wer=('Бори́с', 'Boris'), stimme='maennlich'),
    dict(id='yurodivyy', ru='Нельзя́ моли́ться за царя́ И́рода!', de='Für den Zaren Herodes darf man nicht beten!', wer=('Юро́дивый', 'Gottesnarr'), stimme='maennlich'),
    dict(id='smert', ru='Бори́с проща́ется с сы́ном и умира́ет.', de='Boris nimmt Abschied von seinem Sohn und stirbt.'),
  ],
  fragen=[
    dict(ru='Кем стано́вится Бори́с?', de='Was wird Boris?', richtig=('Царём.', 'Zar.'),
         falsch=[('Мона́хом.', 'Mönch.', 'Mönche sind Pimen und Grigori.'), ('Патриа́рхом.', 'Patriarch.', 'Er wird auf den Thron gekrönt.')]),
    dict(ru='Кто пи́шет ле́топись?', de='Wer schreibt die Chronik?', richtig=('Пи́мен.', 'Pimen.'),
         falsch=[('Григо́рий.', 'Grigori.', 'Grigori flieht.'), ('Юро́дивый.', 'Der Gottesnarr.', 'Er spricht auf dem Platz die Wahrheit aus.')]),
    dict(ru='Кем называ́ет себя́ Григо́рий?', de='Als wen gibt sich Grigori aus?', richtig=('Дми́трием.', 'Als Dmitri.'),
         falsch=[('Бори́сом.', 'Als Boris.', 'Boris ist der Zar.'), ('Пи́меном.', 'Als Pimen.', 'Pimen ist der alte Mönch.')]),
  ],
)
