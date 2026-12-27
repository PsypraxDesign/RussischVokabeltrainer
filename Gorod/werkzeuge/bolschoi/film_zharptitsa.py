"""Aufführung: „Der Feuervogel“ (Strawinsky 1910). Still: Die Musik ist bis Ende 2041 geschützt. Handlung stark vereinfacht."""

FILM = dict(
  id='zharptitsa', jahr='1910', ru='Жар-пти́ца', de='Der Feuervogel · ohne Musik', farbe='#7a2e10',
  video=dict(id='LqMWsD5nQhU', titel='Strawinsky: Der Feuervogel, Ballettmusik (1910), Andrés Orozco-Estrada', kanal='hr-Sinfonieorchester'),
  szenen=[
    dict(id='sad', ru='Но́чью Ива́н-царе́вич захо́дит в сад Коще́я.', de='Nachts geht Iwan-Zarewitsch in den Garten Koschtschejs.'),
    dict(id='pero', ru='Он ло́вит Жар-пти́цу, а она́ про́сит отпусти́ть её.', de='Er fängt den Feuervogel, und dieser bittet, ihn freizulassen.'),
    dict(id='dar', ru='Возьми́ моё перо́: оно́ тебе́ помо́жет.', de='Nimm meine Feder: Sie wird dir helfen.', wer=('Жар-пти́ца', 'Feuervogel'), stimme='weiblich'),
    dict(id='tsarevny', ru='В саду́ танцу́ют заколдо́ванные царе́вны.', de='Im Garten tanzen verzauberte Zarentöchter.'),
    dict(id='koshchey', ru='Появля́ется злой Коще́й Бессме́ртный со свое́й сви́той.', de='Der böse Koschtschej der Unsterbliche erscheint mit seinem Gefolge.'),
    dict(id='plyaska', ru='Жар-пти́ца заставля́ет чудо́вищ пляса́ть, пока́ они́ не усну́т.', de='Der Feuervogel zwingt die Ungeheuer zu tanzen, bis sie einschlafen.'),
    dict(id='yaytso', ru='Царе́вич разбива́ет яйцо́, в кото́ром спря́тана смерть Коще́я.', de='Der Zarensohn zerschlägt das Ei, in dem Koschtschejs Tod verborgen ist.'),
    dict(id='svadba', ru='Ча́ры исчеза́ют, и Ива́н же́нится на царе́вне.', de='Der Zauber schwindet, und Iwan heiratet die Zarentochter.'),
  ],
  fragen=[
    dict(ru='Что Жар-пти́ца даёт царе́вичу?', de='Was gibt der Feuervogel dem Zarensohn?', richtig=('Перо́.', 'Eine Feder.'),
         falsch=[('Кольцо́.', 'Einen Ring.', 'Lies den dritten Satz.'), ('Меч.', 'Ein Schwert.', 'Vom Schwert ist nicht die Rede.')]),
    dict(ru='Где спря́тана смерть Коще́я?', de='Wo ist Koschtschejs Tod versteckt?', richtig=('В яйце́.', 'In einem Ei.'),
         falsch=[('В пере́.', 'In der Feder.', 'Die Feder ruft den Vogel zu Hilfe.'), ('В саду́.', 'Im Garten.', 'Nicht irgendwo im Garten: in etwas Kleinem.')]),
    dict(ru='Что де́лают чудо́вища?', de='Was tun die Ungeheuer?', richtig=('Пля́шут и засыпа́ют.', 'Sie tanzen und schlafen ein.'),
         falsch=[('Пою́т пе́сни.', 'Sie singen Lieder.', 'Gesungen wird im Ballett nicht.'), ('Бегу́т к о́зеру.', 'Sie laufen zum See.', 'Das war Schwanensee.')]),
  ],
)
