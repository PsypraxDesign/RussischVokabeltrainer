"""Durchsagen auf den Bahnsteigen der Metro (Lautsprecher mit Gong, von selbst): je Station eine eigene, danach allgemeine.

STATION: Kürzel -> (ru, de), wird an „Вы на ста́нции «…».“ angehängt. Nur Belegtes: Ausgänge und Umstiege, die es wirklich gibt."""
GRUSS = ("Уважа́емые пассажи́ры! Вы на ста́нции «{st}».", "Sehr geehrte Fahrgäste! Sie sind an der Station {st}.")
AUSGANG = ("Вы́ход в го́род – в конце́ за́ла.", "Der Ausgang zur Stadt ist am Ende der Halle.")
STATION = {
 "universitet": ("Вы́ход к Моско́вскому университе́ту – в конце́ за́ла.", "Der Ausgang zur Moskauer Universität ist am Ende der Halle."),
 "vorobyovy": ("Э́та ста́нция нахо́дится на мосту́ над Москво́й-реко́й.", "Diese Station liegt auf einer Brücke über der Moskwa."),
 "teatralnaya": ("Вы́ход к Большо́му теа́тру – в конце́ за́ла.", "Der Ausgang zum Bolschoi-Theater ist am Ende der Halle."),
 "okhotny": ("Вы́ход к Кра́сной пло́щади – в конце́ за́ла.", "Der Ausgang zum Roten Platz ist am Ende der Halle."),
 "komsomol": ("Вы́ход к вокза́лам – в конце́ за́ла.", "Der Ausgang zu den Bahnhöfen ist am Ende der Halle."),
 "revolution": ("Вы́ход к Кра́сной пло́щади – в конце́ за́ла.", "Der Ausgang zum Roten Platz ist am Ende der Halle."),
 "kiev": ("Вы́ход к Ки́евскому вокза́лу – в конце́ за́ла.", "Der Ausgang zum Kiewer Bahnhof ist am Ende der Halle."),
 "pobeda": ("Здесь мо́жно сде́лать переса́дку на жёлтую ли́нию.", "Hier kann man in die gelbe Linie umsteigen."),
 "vnukovo": ("Вы́ход в аэропо́рт – в конце́ за́ла.", "Der Ausgang zum Flughafen ist am Ende der Halle."),
}
ALLGEMEIN = [
 ("liniya", "Внима́ние! Не заходи́те за жёлтую ли́нию!", "Achtung! Treten Sie nicht über die gelbe Linie!"),
 ("veshchi", "Уважа́емые пассажи́ры! Не забыва́йте свои́ ве́щи в ваго́не!", "Sehr geehrte Fahrgäste! Vergessen Sie Ihre Sachen nicht im Wagen!"),
 ("eskalator", "На эскала́торе сто́йте спра́ва, проходи́те сле́ва. Держи́тесь за по́ручень!", "Stehen Sie auf der Rolltreppe rechts, gehen Sie links. Halten Sie sich am Handlauf fest!"),
 ("mesto", "Уважа́емые пассажи́ры! Уступа́йте места́ пожилы́м лю́дям и пассажи́рам с детьми́.", "Sehr geehrte Fahrgäste! Bieten Sie älteren Menschen und Fahrgästen mit Kindern Ihren Platz an."),
 ("dveri", "Не прислоня́йтесь к дверя́м! Э́то опа́сно.", "Lehnen Sie sich nicht an die Türen! Das ist gefährlich."),
 ("vyyti", "Снача́ла да́йте пассажи́рам вы́йти из ваго́на, пото́м входи́те.", "Lassen Sie zuerst die Fahrgäste aus dem Wagen aussteigen, steigen Sie dann ein."),
 ("chasy", "Моско́вское метро́ рабо́тает с полови́ны шесто́го утра́ до ча́су но́чи.", "Die Moskauer Metro fährt von halb sechs Uhr morgens bis ein Uhr nachts."),
 ("begat", "Не беги́те по платфо́рме! Сле́дующий по́езд придёт че́рез две мину́ты.", "Laufen Sie nicht auf dem Bahnsteig! Der nächste Zug kommt in zwei Minuten."),
 ("sumka", "Внима́ние! Вы нашли́ чужу́ю су́мку? Не тро́гайте её и позови́те сотру́дника метро́.", "Achtung! Haben Sie eine fremde Tasche gefunden? Fassen Sie sie nicht an und rufen Sie einen Mitarbeiter der Metro."),
 ("spasibo", "Уважа́емые пассажи́ры! Бу́дьте внима́тельны и ве́жливы. Счастли́вого пути́!", "Sehr geehrte Fahrgäste! Seien Sie aufmerksam und höflich. Gute Fahrt!"),
]
