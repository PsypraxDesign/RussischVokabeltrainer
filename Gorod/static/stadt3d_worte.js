// Wörter zum Antippen in der 3D-Stadt: alles auf dem Roten Platz hat einen Namen (Regel „Alles ist antippbar“).
// Felder: ru, de, genus, satz, satz_de, hinweis (Fall + Grund zuerst, dann die Endung).
// ZONEN: Quader [x1, x2, y1, y2, z1, z2] → Wort; die erste passende gilt (Kleines vor Großem). Ein Tipp trifft die
// wirklich sichtbare Fläche; gesucht wird dann, in welcher Zone der Punkt liegt.
Gorod.stadtWorte = {
    ploshchad: { ru: 'пло́щадь', de: 'der Platz', genus: 'f', satz: 'Мы гуля́ем по Кра́сной пло́щади.', satz_de: 'Wir spazieren über den Roten Platz.', hinweis: 'по пло́щади – Dativ nach по (über eine Fläche hin), weiblich auf -ь: Endung -и; das Adjektiv: кра́сная → кра́сной' },
    bruschatka: { ru: 'брусча́тка', de: 'das Kopfsteinpflaster', genus: 'f', satz: 'Брусча́ткой покры́та вся пло́щадь.', satz_de: 'Der ganze Platz ist mit Kopfsteinpflaster bedeckt.', hinweis: 'брусча́ткой – Instrumental (womit bedeckt?), weiblich: -а wird zu -ой. пло́щадь ist das Subjekt, obwohl es hinten steht. брусча́тка hat keine Mehrzahl' },
    stena: { ru: 'стена́', de: 'die Mauer, die Wand', genus: 'f', satz: 'Вокру́г Кремля́ стои́т высо́кая стена́.', satz_de: 'Rund um den Kreml steht eine hohe Mauer.', hinweis: 'вокру́г Кремля́ – Genitiv nach вокру́г (rund um), männlich auf -ь: Endung -я (Кремль → Кремля́)' },
    zubets: { ru: 'зубе́ц', de: 'die Zinne', genus: 'm', satz: 'На стене́ мно́го зубцо́в.', satz_de: 'Auf der Mauer sind viele Zinnen.', hinweis: 'мно́го зубцо́в – Genitiv Mehrzahl nach мно́го (viele), männlich: -ов; das е fällt aus. на стене́ – Präpositiv (wo?)' },
    bashnya: { ru: 'ба́шня', de: 'der Turm', genus: 'f', satz: 'В Кремле́ два́дцать ба́шен.', satz_de: 'Der Kreml hat zwanzig Türme.', hinweis: 'два́дцать ба́шен – Genitiv Mehrzahl nach Zahlen ab fünf; weiblich ohne Endung, ein е schiebt sich ein: ба́шня → ба́шен' },
    kuranty: { ru: 'кура́нты', de: 'die Turmuhr (mit Glockenspiel)', genus: 'pl', satz: 'Кремлёвские кура́нты пока́зывают моско́вское вре́мя.', satz_de: 'Die Kremluhr zeigt die Moskauer Zeit.', hinweis: 'вре́мя – Akkusativ (was zeigt sie?); Wörter auf -мя sind sächlich, deshalb моско́вское. кура́нты gibt es nur in der Mehrzahl' },
    zvezda: { ru: 'звезда́', de: 'der Stern', genus: 'f', satz: 'На ба́шне гори́т кра́сная звезда́.', satz_de: 'Auf dem Turm leuchtet ein roter Stern.', hinweis: 'на ба́шне – Präpositiv (wo?), weiblich: -я wird zu -е. Mehrzahl mit ё: звёзды' },
    vorota: { ru: 'воро́та', de: 'das Tor', genus: 'pl', satz: 'Воро́та сего́дня закры́ты.', satz_de: 'Das Tor ist heute geschlossen.', hinweis: 'воро́та – Nominativ (Subjekt). Das Wort gibt es nur in der Mehrzahl, deshalb закры́ты – obwohl es im Deutschen „das Tor“ heißt' },
    kreml: { ru: 'Кремль', de: 'der Kreml', genus: 'm', satz: 'Тури́сты иду́т в Кремль.', satz_de: 'Die Touristen gehen in den Kreml.', hinweis: 'в Кремль – Akkusativ nach в (wohin?), männlich und unbelebt: wie der Nominativ. Wo? – в Кремле́' },
    kolokolnya: { ru: 'колоко́льня', de: 'der Glockenturm', genus: 'f', satz: 'С колоко́льни ви́дно всю Москву́.', satz_de: 'Vom Glockenturm sieht man ganz Moskau.', hinweis: 'с колоко́льни – Genitiv nach с (von … herunter), weiblich: -я wird zu -и. ви́дно всю Москву́ – Akkusativ (was sieht man?)' },
    kolokol: { ru: 'ко́локол', de: 'die Glocke', genus: 'm', satz: 'Ты слы́шишь ко́локол?', satz_de: 'Hörst du die Glocke?', hinweis: 'ко́локол – Akkusativ (was hörst du?), männlich und unbelebt: wie der Nominativ. Mehrzahl: колокола́' },
    flag: { ru: 'флаг', de: 'die Fahne, die Flagge', genus: 'm', satz: 'Росси́йский флаг – бе́ло-си́не-кра́сный.', satz_de: 'Die russische Flagge ist weiß-blau-rot.', hinweis: 'бе́ло-си́не-кра́сный – Nominativ (was ist die Flagge?), männlich wie флаг: -ый. Nur der letzte Teil bekommt die Endung' },
    khram: { ru: 'храм', de: 'die (große) Kirche', genus: 'm', satz: 'Храм Васи́лия Блаже́нного стои́т на Кра́сной пло́щади.', satz_de: 'Die Basilius-Kathedrale steht auf dem Roten Platz.', hinweis: 'Храм Васи́лия Блаже́нного – Genitiv (wessen Kirche?): „Kirche Basilius’ des Seligen“' },
    kupol: { ru: 'ку́пол', de: 'die Kuppel', genus: 'm', satz: 'У хра́ма разноцве́тные купола́.', satz_de: 'Die Kirche hat bunte Kuppeln.', hinweis: 'у хра́ма – Genitiv nach у (bei wem oder was gibt es …? = haben), männlich: -а. Die Mehrzahl ist unregelmäßig: купола́' },
    krest: { ru: 'крест', de: 'das Kreuz', genus: 'm', satz: 'На ку́поле блести́т крест.', satz_de: 'Auf der Kuppel glänzt ein Kreuz.', hinweis: 'на ку́поле – Präpositiv (wo?), männlich: Endung -е. крест ist das Subjekt: Nominativ' },
    krylo: { ru: 'крыльцо́', de: 'die (überdachte) Außentreppe', genus: 'n', satz: 'Мы стои́м на крыльце́.', satz_de: 'Wir stehen auf der Außentreppe.', hinweis: 'на крыльце́ – Präpositiv (wo?), sächlich: -о wird zu -е' },
    fasad: { ru: 'фаса́д', de: 'die Fassade', genus: 'm', satz: 'Ве́чером фаса́д ГУ́Ма краси́во освещён.', satz_de: 'Abends ist die Fassade des GUM schön beleuchtet.', hinweis: 'фаса́д ГУ́Ма – Genitiv (wessen Fassade?); auch die Abkürzung ГУМ wird gebeugt: männlich, -а' },
    okno: { ru: 'окно́', de: 'das Fenster', genus: 'n', satz: 'В э́том зда́нии мно́го о́кон.', satz_de: 'In diesem Gebäude gibt es viele Fenster.', hinweis: 'мно́го о́кон – Genitiv Mehrzahl nach мно́го, sächlich ohne Endung, ein о schiebt sich ein' },
    krysha: { ru: 'кры́ша', de: 'das Dach', genus: 'f', satz: 'У ГУ́Ма стекля́нная кры́ша.', satz_de: 'Das GUM hat ein Glasdach.', hinweis: 'у ГУ́Ма – Genitiv nach у (= haben). стекля́нная кры́ша ist Nominativ, weiblich: wörtlich „beim GUM ist ein gläsernes Dach“' },
    vkhod: { ru: 'вход', de: 'der Eingang', genus: 'm', satz: 'Где вход в ГУМ?', satz_de: 'Wo ist der Eingang zum GUM?', hinweis: 'вход в ГУМ – Akkusativ nach в (wohin führt er?), männlich und unbelebt: wie der Nominativ. Ausgang: вы́ход' },
    muzey: { ru: 'музе́й', de: 'das Museum', genus: 'm', satz: 'За́втра мы пойдём в музе́й.', satz_de: 'Morgen gehen wir ins Museum.', hinweis: 'в музе́й – Akkusativ nach в (wohin?), männlich und unbelebt: wie der Nominativ. Wo? – в музе́е' },
    chasovnya: { ru: 'часо́вня', de: 'die Kapelle', genus: 'f', satz: 'У воро́т стои́т часо́вня.', satz_de: 'Am Tor steht eine Kapelle.', hinweis: 'у воро́т – Genitiv nach у (an, bei), Mehrzahl ohne Endung: воро́та → воро́т' },
    sobor: { ru: 'собо́р', de: 'die Kathedrale, der Dom', genus: 'm', satz: 'Ря́дом с ГУ́Мом стои́т Каза́нский собо́р.', satz_de: 'Neben dem GUM steht die Kasaner Kathedrale.', hinweis: 'ря́дом с ГУ́Мом – Instrumental nach ря́дом с (neben), männlich: -ом' },
    mavzoley: { ru: 'мавзоле́й', de: 'das Mausoleum', genus: 'm', satz: 'Пе́ред мавзоле́ем стоя́т лю́ди.', satz_de: 'Vor dem Mausoleum stehen Leute.', hinweis: 'пе́ред мавзоле́ем – Instrumental nach пе́ред (vor), männlich auf -й: -ем' },
    tribuna: { ru: 'трибу́на', de: 'die Tribüne', genus: 'f', satz: 'Го́сти пара́да сидя́т на трибу́не.', satz_de: 'Die Gäste der Parade sitzen auf der Tribüne.', hinweis: 'на трибу́не – Präpositiv (wo?), weiblich: -а wird zu -е. го́сти пара́да – Genitiv (Gäste wovon?)' },
    lobnoe: { ru: 'Ло́бное ме́сто', de: 'das Lobnoje Mesto (runde Steintribüne für Bekanntmachungen)', genus: 'n', satz: 'На Ло́бном ме́сте чита́ли ца́рские ука́зы.', satz_de: 'Auf dem Lobnoje Mesto verlas man die Erlasse des Zaren.', hinweis: 'на Ло́бном ме́сте – Präpositiv (wo?), sächlich: Adjektiv -ом, Nomen -е. чита́ли ohne Subjekt = man las' },
    pamyatnik: { ru: 'па́мятник', de: 'das Denkmal', genus: 'm', satz: 'Э́то па́мятник Ми́нину и Пожа́рскому.', satz_de: 'Das ist das Denkmal für Minin und Poscharski.', hinweis: 'Ми́нину и Пожа́рскому – Dativ (Denkmal für wen?). Ми́нин bekommt -у; Пожа́рский wird wie ein Adjektiv gebeugt' },
    fonar: { ru: 'фона́рь', de: 'die Laterne', genus: 'm', satz: 'Ве́чером горя́т фонари́.', satz_de: 'Abends brennen die Laternen.', hinweis: 'фонари́ – Nominativ Mehrzahl (sie sind das Subjekt), männlich auf -ь: -и, betont auf der Endung' },
    yel: { ru: 'ель', de: 'die Fichte, die Tanne', genus: 'f', satz: 'У стены́ растёт голуба́я ель.', satz_de: 'An der Mauer wächst eine Blaufichte.', hinweis: 'у стены́ – Genitiv nach у (an, bei), weiblich: -а wird zu -ы. голуба́я ель – Nominativ (Subjekt); ель ist weiblich, deshalb -ая' },
    trava: { ru: 'газо́н', de: 'der Rasen', genus: 'm', satz: 'Нельзя́ ходи́ть по газо́ну!', satz_de: 'Man darf nicht über den Rasen gehen!', hinweis: 'по газо́ну – Dativ nach по (über eine Fläche), männlich: -у. Verbot: нельзя́ + Infinitiv des unvollendeten Verbs' },
    skameyka: { ru: 'скаме́йка', de: 'die Bank (zum Sitzen)', genus: 'f', satz: 'Дава́йте ся́дем на скаме́йку!', satz_de: 'Setzen wir uns auf die Bank!', hinweis: 'на скаме́йку – Akkusativ nach на (wohin?), weiblich: -а wird zu -у. Die Bank für Geld heißt банк' },
    tsvety: { ru: 'цветы́', de: 'die Blumen', genus: 'pl', satz: 'Ле́том пе́ред ГУ́Мом мно́го цвето́в.', satz_de: 'Im Sommer gibt es vor dem GUM viele Blumen.', hinweis: 'мно́го цвето́в – Genitiv Mehrzahl nach мно́го: -ов. Einzahl: цвето́к. пе́ред ГУ́Мом – Instrumental' },
    prokhozhiy: { ru: 'прохо́жий', de: 'der Passant', genus: 'm', satz: 'Спроси́те прохо́жего!', satz_de: 'Fragen Sie einen Passanten!', hinweis: 'прохо́жего – Akkusativ (wen fragen?), belebt: wie der Genitiv. Das Nomen wird wie ein Adjektiv gebeugt: -его' },
    golub: { ru: 'го́лубь', de: 'die Taube', genus: 'm', satz: 'На пло́щади гуля́ют го́луби.', satz_de: 'Auf dem Platz spazieren Tauben.', hinweis: 'го́луби – Nominativ Mehrzahl (Subjekt), auf -ь: -и. го́лубь ist im Russischen männlich' },
    nebo: { ru: 'не́бо', de: 'der Himmel', genus: 'n', satz: 'Сего́дня краси́вое голубо́е не́бо.', satz_de: 'Heute ist ein schöner blauer Himmel.', hinweis: 'краси́вое голубо́е не́бо – Nominativ, sächlich: beide Adjektive auf -ое. „ist“ fällt im Präsens weg' },
    oblako: { ru: 'о́блако', de: 'die Wolke', genus: 'n', satz: 'По не́бу плыву́т облака́.', satz_de: 'Am Himmel ziehen Wolken.', hinweis: 'облака́ – Nominativ Mehrzahl (Subjekt), sächlich: -а, betont auf der Endung. по не́бу – Dativ nach по' },
    zdanie: { ru: 'зда́ние', de: 'das Gebäude', genus: 'n', satz: 'Что нахо́дится в э́том зда́нии?', satz_de: 'Was befindet sich in diesem Gebäude?', hinweis: 'в э́том зда́нии – Präpositiv (wo?); sächlich auf -ие: Endung -ии' },
    reka: { ru: 'река́', de: 'der Fluss', genus: 'f', satz: 'Москва́ стои́т на реке́.', satz_de: 'Moskau liegt an einem Fluss.', hinweis: 'на реке́ – Präpositiv (wo?), weiblich: -а wird zu -е. Der Fluss heißt wie die Stadt: Москва́-река́' },
    most: { ru: 'мост', de: 'die Brücke', genus: 'm', satz: 'Мы идём че́рез мост.', satz_de: 'Wir gehen über die Brücke.', hinweis: 'че́рез мост – Akkusativ nach че́рез (über … hinüber), männlich und unbelebt: wie der Nominativ. Wo? – на мосту́' },
    teplokhod: { ru: 'теплохо́д', de: 'das Ausflugsschiff', genus: 'm', satz: 'Теплохо́д плывёт под мосто́м.', satz_de: 'Das Ausflugsschiff fährt unter der Brücke hindurch.', hinweis: 'под мосто́м – Instrumental nach под (wo? unter), männlich: -ом, betont auf der Endung. теплохо́д ist das Subjekt: Nominativ' },
    derevo: { ru: 'де́рево', de: 'der Baum', genus: 'n', satz: 'Под де́ревом прохла́дно.', satz_de: 'Unter dem Baum ist es kühl.', hinweis: 'под де́ревом – Instrumental nach под (wo? unter), sächlich: -ом. Mehrzahl: дере́вья' },
};
Gorod.stadtZonen = [
    // Kreml: Spasski-Turm (−38 / 88), Nikolski-Turm (−38 / −95), Senatsturm und Mauer
    ['kuranty', [-45, -31, 25, 32.3, 81, 95]], ['kolokol', [-42.5, -33.5, 36, 41, 83.5, 92.5]],
    ['vorota', [-29, -28, 0, 7.2, 85.8, 90.2]], ['vorota', [-31.2, -30, 0, 6.4, -97.2, -92.8]],
    ['bashnya', [-46, -27.5, 0, 70, 80, 96]], ['bashnya', [-46, -29.5, 0, 60, -102, -88]], ['bashnya', [-46, -32.5, 0, 50, -11, 1]],
    ['bashnya', [-47, -29, 0, 50, -140, -121]], ['bashnya', [-47, -29, 0, 50, 135, 153]],
    ['zubets', [-41, -35.4, 12.02, 16, -130, 144]], ['stena', [-41, -35.3, 0, 12.1, -130, 144]],
    // Basilius (14 / 122)
    ['kolokol', [23.5, 29.5, 12.8, 16.6, 107, 113]], ['kolokolnya', [23, 30, 0, 27, 106.4, 113]],
    ['krylo', [-7, -1.7, 0, 12, 111, 119]], ['krylo', [29.7, 35, 0, 12, 123, 131]],
    ['kupol', [-3, 31, 25.6, 33.2, 105, 139]], ['kupol', [11.5, 16.5, 47, 51.4, 119.5, 124.5]], ['krest', [-3, 31, 33.2, 36.5, 105, 118]], ['krest', [12, 16, 51.4, 55, 120, 124]],
    ['khram', [-3, 31, 0, 56, 105, 139]],
    // Denkmal, Lobnoje Mesto, Mausoleum mit Tribünen
    ['pamyatnik', [10, 18, 0, 9, 94, 100]], ['lobnoe', [23, 39.5, 0, 4, 69, 83]],
    ['tribuna', [-36, -21, 0, 4, 7.5, 25]], ['tribuna', [-36, -21, 0, 4, -35, -17.5]], ['mavzoley', [-36.5, -13, 0, 16, -18, 8]],
    // GUM (54 / −19), Vorderseite x = 38
    ['vkhod', [34, 36, 0, 11, -22.5, -15.5]], ['krysha', [37, 71, 18.3, 23, -101, 63]], ['fasad', [33.5, 71, 0, 45, -101, 63]],
    // Nordseite: Museum, Auferstehungstor, Kasaner Kathedrale
    ['muzey', [-34, 7.2, 0, 50, -152, -126]], ['chasovnya', [14.4, 17.6, 0, 7.5, -136, -134]], ['vorota', [8, 24, 0, 28, -141, -135]],
    ['kupol', [26.6, 31.4, 16, 21, -125.5, -120]], ['sobor', [23, 35, 0, 24, -129, -115]],
    // hinter der Mauer
    ['kolokolnya', [-122, -108, 0, 66, 53, 67]], ['kreml', [-245, -41, 0, 60, -134, 148]],
    // Fluss und Brücke
    ['most', [22, 46, -3, 2, 156, 204]], ['reka', [-700, 700, -4, -1.5, 158, 202]],
    // Boden und alles Übrige
    ['trava', [-36, -31.6, -1, 0.5, -128, 95]], ['bruschatka', [-36, 38, -1, 0.3, -128, 160]], ['ploshchad', [-250, 180, -1, 0.3, -240, -128]], ['ploshchad', [38, 180, -1, 0.3, -128, 160]],
    ['trava', [-700, 700, -1, 0.3, -700, 800]], ['zdanie', [-700, 700, 0.3, 200, -700, 800]],
];
