"""Aufführung: „Lady Macbeth von Mzensk“ (Schostakowitsch 1934). Still: Die Musik ist bis Ende 2045 geschützt. Handlung stark vereinfacht und zurückhaltend erzählt."""

FILM = dict(
  id='ledi', jahr='1934', ru='Ле́ди Ма́кбет Мце́нского уе́зда', de='Lady Macbeth von Mzensk · ohne Musik', farbe='#3a3a44',
  video=dict(id='Xw8OiHBSIpI', titel='Ausschnitt: Lady Macbeth von Mzensk', kanal='Bayerische Staatsoper'),
  szenen=[
    dict(id='dom', ru='Молода́я купчи́ха Катери́на скуча́ет в бога́том до́ме.', de='Die junge Kaufmannsfrau Katerina langweilt sich in einem reichen Haus.'),
    dict(id='svyokor', ru='Свёкор следи́т за ка́ждым её ша́гом.', de='Der Schwiegervater überwacht jeden ihrer Schritte.'),
    dict(id='sergey', ru='Она́ влюбля́ется в рабо́тника Серге́я.', de='Sie verliebt sich in den Arbeiter Sergei.'),
    dict(id='prestuplenie', ru='Ра́ди э́той любви́ она́ идёт на преступле́ние.', de='Für diese Liebe begeht sie ein Verbrechen.'),
    dict(id='svadba', ru='На сва́дьбе поли́ция раскрыва́ет та́йну.', de='Auf der Hochzeit deckt die Polizei das Geheimnis auf.'),
    dict(id='sibir', ru='Катери́ну и Серге́я отправля́ют в Сиби́рь.', de='Katerina und Sergei werden nach Sibirien geschickt.'),
    dict(id='konets', ru='Пре́данная Серге́ем, она́ ги́бнет в холо́дной реке́.', de='Von Sergei verraten, kommt sie in einem kalten Fluss um.'),
  ],
  fragen=[
    dict(ru='Кем была́ Катери́на?', de='Wer war Katerina?', richtig=('Купчи́хой.', 'Eine Kaufmannsfrau.'),
         falsch=[('Балери́ной.', 'Eine Ballerina.', 'Lies den ersten Satz.'), ('Учи́тельницей.', 'Eine Lehrerin.', 'Davon ist nicht die Rede.')]),
    dict(ru='Кто следи́т за ней?', de='Wer überwacht sie?', richtig=('Свёкор.', 'Der Schwiegervater.'),
         falsch=[('Серге́й.', 'Sergei.', 'Sergei ist der Geliebte.'), ('Поли́ция.', 'Die Polizei.', 'Die Polizei kommt erst später.')]),
    dict(ru='Куда́ отправля́ют Катери́ну?', de='Wohin schickt man Katerina?', richtig=('В Сиби́рь.', 'Nach Sibirien.'),
         falsch=[('В Пари́ж.', 'Nach Paris.', 'Lies den sechsten Satz.'), ('В Петербу́рг.', 'Nach Petersburg.', 'Sie wird verbannt.')]),
  ],
)
