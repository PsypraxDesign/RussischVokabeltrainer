"""Aufführung: „Schwanensee“ (Tschaikowski; Uraufführung Bolschoi 1877). Handlung vereinfacht; das Finale ist je nach Inszenierung verschieden."""

FILM = dict(
  id="ozero", jahr="1877", ru="Лебеди́ное о́зеро", de="Schwanensee", farbe="#1d3a66", musik="klang/ozero.ogg",
  szenen=[
    dict(id="prazdnik", ru="У при́нца Зи́гфрида день рожде́ния.", de="Prinz Siegfried hat Geburtstag."),
    dict(id="mat", ru="За́втра ты вы́берешь неве́сту!", de="Morgen wählst du eine Braut!", wer=("Короле́ва", "Königin"), stimme="weiblich"),
    dict(id="lebedi", ru="Но́чью принц ви́дит в не́бе бе́лых лебеде́й.", de="Nachts sieht der Prinz weiße Schwäne am Himmel."),
    dict(id="ozero", ru="Он идёт за ни́ми к лесно́му о́зеру.", de="Er folgt ihnen zum See im Wald."),
    dict(id="odetta", ru="Одна́ лебёдка превраща́ется в де́вушку.", de="Eine Schwänin verwandelt sich in ein Mädchen."),
    dict(id="zaklyatye", ru="Злой колду́н заколдова́л меня́. Но́чью я де́вушка, а днём — ле́бедь.", de="Ein böser Zauberer hat mich verwunschen. Nachts bin ich ein Mädchen und tagsüber ein Schwan.", wer=("Оде́тта", "Odette"), stimme="weiblich", bild="odetta"),
    dict(id="klyatva", ru="Я бу́ду люби́ть то́лько тебя́!", de="Ich werde nur dich lieben!", wer=("Зи́гфрид", "Siegfried"), stimme="maennlich"),
    dict(id="bal", ru="На балу́ колду́н приво́дит дочь. Она́ в чёрном, но похо́жа на Оде́тту.", de="Auf dem Ball bringt der Zauberer seine Tochter. Sie ist in Schwarz, aber sie sieht aus wie Odette."),
    dict(id="obman", ru="Принц кляне́тся ей в любви́. А в окне́ пла́чет настоя́щая Оде́тта.", de="Der Prinz schwört ihr Liebe. Und am Fenster weint die echte Odette."),
    dict(id="prosti", ru="Зи́гфрид бежи́т к о́зеру и про́сит проще́ния.", de="Siegfried läuft zum See und bittet um Verzeihung."),
    dict(id="final", ru="Фина́л в ра́зных теа́трах ра́зный. У нас любо́вь побежда́ет колдуна́.", de="Das Ende ist in verschiedenen Theatern verschieden. Bei uns besiegt die Liebe den Zauberer."),
  ],
  fragen=[
    dict(ru="Что у при́нца сего́дня?", de="Was hat der Prinz heute?", richtig=("День рожде́ния.", "Geburtstag."),
         falsch=[("Экза́мен.", "Eine Prüfung.", "Davon wird nicht erzählt. Am Anfang feiern alle."), ("Сва́дьба.", "Eine Hochzeit.", "Heiraten soll er erst noch: Morgen wählt er eine Braut.")]),
    dict(ru="Когда́ Оде́тта быва́ет де́вушкой?", de="Wann ist Odette ein Mädchen?", richtig=("Но́чью.", "Nachts."),
         falsch=[("Днём.", "Tagsüber.", "Tagsüber ist sie ein Schwan."), ("То́лько на балу́.", "Nur auf dem Ball.", "Auf dem Ball ist die Tochter des Zauberers, nicht Odette.")]),
    dict(ru="Кто приво́дит на бал де́вушку в чёрном?", de="Wer bringt das Mädchen in Schwarz auf den Ball?", richtig=("Злой колду́н.", "Der böse Zauberer."),
         falsch=[("Короле́ва.", "Die Königin.", "Die Königin verlangt nur, dass er eine Braut wählt."), ("Оде́тта.", "Odette.", "Odette steht am Fenster und weint.")]),
  ],
)
