"""Aufführung: „Petruschka“ (Strawinsky; Uraufführung Paris 13.6.1911). Still: Die Musik ist bis Ende 2041 geschützt. Handlung stark vereinfacht."""

FILM = dict(
  id='petrushka', jahr='1911', ru='Петру́шка', de='Petruschka · ohne Musik', farbe='#1f4a6a',
  video=dict(id='Fzp89DVuUlI', titel='Strawinsky: Petruschka (Fassung 1947), Andrés Orozco-Estrada', kanal='hr-Sinfonieorchester'),
  szenen=[
    dict(id='maslenitsa', ru='В Петербу́рге шу́мно пра́зднуют Ма́сленицу.', de='In Petersburg wird laut die Butterwoche gefeiert.'),
    dict(id='fokusnik', ru='Ста́рый фо́кусник оживля́ет трёх ку́кол.', de='Ein alter Gaukler erweckt drei Puppen zum Leben.'),
    dict(id='lyubit', ru='Петру́шка лю́бит Балери́ну, но она́ смо́трит то́лько на Ара́па.', de='Petruschka liebt die Ballerina, aber sie sieht nur den Arap an.'),
    dict(id='komnata', ru='Почему́ я то́лько ку́кла в чужи́х рука́х?', de='Warum bin ich nur eine Puppe in fremden Händen?', wer=('Петру́шка', 'Petruschka'), stimme='maennlich'),
    dict(id='ssora', ru='Петру́шка врыва́ется к ним, и Ара́п прогоня́ет его́.', de='Petruschka stürmt zu ihnen herein, und der Arap jagt ihn fort.'),
    dict(id='udar', ru='На глаза́х у толпы́ Ара́п убива́ет Петру́шку.', de='Vor den Augen der Menge erschlägt der Arap Petruschka.'),
    dict(id='opilki', ru='Фо́кусник пока́зывает: э́то всего́ лишь ку́кла с опи́лками.', de='Der Gaukler zeigt: Das ist nur eine Puppe mit Sägespänen.'),
    dict(id='dukh', ru='Но над балага́ном появля́ется дух Петру́шки и гро́зит фо́куснику.', de='Doch über der Bude erscheint Petruschkas Geist und droht dem Gaukler.'),
  ],
  fragen=[
    dict(ru='Кто оживля́ет ку́кол?', de='Wer erweckt die Puppen?', richtig=('Фо́кусник.', 'Der Gaukler.'),
         falsch=[('Балери́на.', 'Die Ballerina.', 'Sie ist selbst eine Puppe.'), ('Толпа́.', 'Die Menge.', 'Sie schaut nur zu.')]),
    dict(ru='Кого́ лю́бит Петру́шка?', de='Wen liebt Petruschka?', richtig=('Балери́ну.', 'Die Ballerina.'),
         falsch=[('Фо́кусника.', 'Den Gaukler.', 'Der hält ihn gefangen.'), ('Ара́па.', 'Den Arap.', 'Er ist sein Rivale.')]),
    dict(ru='Что пра́зднуют?', de='Was wird gefeiert?', richtig=('Ма́сленицу.', 'Die Butterwoche.'),
         falsch=[('Рождество́.', 'Weihnachten.', 'Weihnachten ist im Nussknacker.'), ('Па́сху.', 'Ostern.', 'Gefeiert wird vor der Fastenzeit.')]),
  ],
)
