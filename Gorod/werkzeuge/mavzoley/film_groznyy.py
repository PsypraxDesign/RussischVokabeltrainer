# Film „Iwan der Schreckliche“ (1547) – Texte; die Bilder dazu: module/mavzoley/filme/groznyy.js (gleiche Szenen-ids)
FILM = dict(
  id="groznyy", jahr="1547", ru="Ива́н Гро́зный", de="Iwan der Schreckliche",
  szenen=[
    dict(id="sammeln", jahr="15.–16. Jh.", ru="Москва́ собира́ла ру́сские зе́мли.", de="Moskau sammelte die russischen Länder.",
         info="Vom 15. bis ins 16. Jahrhundert brachte Moskau Twer, Nowgorod und viele andere Fürstentümer unter seine Herrschaft; man spricht vom „Sammeln der Länder“ (собира́ние земе́ль). Das geschah oft mit Gewalt. Unter Iwan IV. wuchs das Reich nach Osten und Südosten bis an die Wolga und das Kaspische Meer."),
    dict(id="krone", jahr="1547", ru="В 1547 году́ Ива́н Четвёртый стал царём.", de="Im Jahr 1547 wurde Iwan IV. zum Zaren.",
         info="Der 16-jährige Großfürst ließ sich als Erster zum Zaren krönen, in der Mariä-Entschlafens-Kathedrale des Kreml; Metropolit Makarios setzte ihm die Krone auf. царь kommt von „Caesar“. Der Beiname Гро́зный hängt mit гроза́ („Gewitter“) zusammen und bedeutet eher „der Gestrenge, Furchteinflößende“ als „der Schreckliche“. стал царём: nach стать („werden“) steht der Instrumental."),
    dict(id="kazan", jahr="1552", ru="В 1552 году́ ру́сские взя́ли Каза́нь.", de="Im Jahr 1552 nahmen die Russen Kasan ein.",
         info="Kasan war die Hauptstadt eines tatarischen Khanats an der Wolga. Mit der Eroberung kam die Wolga unter russische Herrschaft; sie war mit großer Gewalt verbunden, viele Einwohner kamen um. 1556 folgte Astrachan. Seitdem lebten Tataren und andere muslimische Völker im Reich, das so zum Vielvölkerstaat wurde."),
    dict(id="sobor", jahr="1555–1561", ru="В Москве́ постро́или собо́р Васи́лия Блаже́нного.", de="In Moskau baute man die Basilius-Kathedrale.",
         info="Die bunte Kirche am Roten Platz entstand zur Erinnerung an den Sieg bei Kasan; ihr eigentlicher Name ist Покро́вский собо́р (Mariä-Schutz-Kathedrale). Der „selige Basilius“ (юро́дивый, ein „Narr in Christo“) ist in einer Seitenkapelle begraben. Die Geschichte, der Zar habe die Baumeister blenden lassen, ist eine Legende ohne Beleg. постро́или ohne Subjekt: „man baute“."),
    dict(id="opritschnina", jahr="1565–1572", ru="Чёрные вса́дники е́здили по стране́. Лю́ди боя́лись.", de="Schwarze Reiter ritten durch das Land. Die Menschen hatten Angst.",
         info="1565 schuf Iwan die Опри́чнина: ein Sonderbereich mit eigener Truppe, den Опри́чники in schwarzer Kleidung (Hundekopf und Besen am Sattel: den Zaren „bewachen“ und Verrat „ausfegen“). Sie überfielen Bojaren, Klöster und Städte; in Nowgorod starben 1570 Tausende. Der Film zeigt nur die Angst, nicht das Töten. е́здили (immer wieder unterwegs sein) – ein Verb der Bewegung."),
    dict(id="nachfolger", jahr="1581", ru="В 1581 году́ у́мер ста́рший сын царя́. Дина́стия Рю́риковичей ко́нчилась по́зже.", de="Im Jahr 1581 starb der älteste Sohn des Zaren. Die Dynastie der Rjurikiden endete später.",
         info="Der Thronfolger Iwan starb im November 1581; nach der Überlieferung nach einem Streit mit dem Vater, der ihn schlug – Historiker diskutieren die Umstände. Iwan IV. starb 1584, sein kränklicher Sohn Fjodor starb 1598 ohne Thronerben: Mit ihm endete die Dynastie, die seit Rjurik (862) herrschte. Danach kam die „Zeit der Wirren“ (Сму́та)."),
  ],
  fragen=[
    dict(ru="Кем стал Ива́н Четвёртый в 1547 году́?", de="Was wurde Iwan IV. im Jahr 1547?", richtig=("царём", "Zar"),
         falsch=[("ха́ном", "Khan", "Khan nannte man die Herrscher der Mongolen und Tataren; Iwan wurde Zar."),
                 ("мона́хом", "Mönch", "Mönche schrieben Bücher; Iwan ließ sich zum Zaren krönen.")]),
    dict(ru="Что взя́ли ру́сские в 1552 году́?", de="Was nahmen die Russen im Jahr 1552 ein?", richtig=("Каза́нь", "Kasan"),
         falsch=[("Ки́ев", "Kiew", "Kiew nahmen 1240 die Mongolen ein."),
                 ("Ряза́нь", "Rjasan", "Rjasan brannten die Mongolen 1237 nieder.")]),
    dict(ru="Кто е́здил по стране́ в 1560-х года́х?", de="Wer ritt in den 1560er Jahren durch das Land?", richtig=("чёрные вса́дники", "die schwarzen Reiter"),
         falsch=[("ры́цари", "die Ritter", "Ritter kamen 1242 auf dem Peipussee vor, nicht in Iwans Zeit."),
                 ("мона́хи", "die Mönche", "Die Mönche saßen im Kloster und schrieben Bücher.")]),
  ],
)
