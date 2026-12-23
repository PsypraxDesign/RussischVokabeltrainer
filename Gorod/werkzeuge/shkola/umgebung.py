# Drumherum des Klassenzimmers: alles, was man im 3D-Raum außer den Wörtern der Stufen antippen kann
# (k.zone in module/shkola/raum3d.js). Eingebunden von werkzeuge/shkola_inhalt.py.
# (id, Russisch, Deutsch, Genus, Beispielsatz, Satz auf Deutsch, Hinweis) – jeder Satz passt zum Raum
# (1. Klasse, sonniger Septembermorgen; Lagen: werkzeuge/schule_blender/LIESMICH.md).
import re

U = [
 # Hülle
 ("pol", "пол", "der Boden, der Fußboden", "m", "Со́лнце рису́ет на полу́ све́тлые квадра́ты.", "Die Sonne malt helle Vierecke auf den Boden.",
  "на полу́ – Präpositiv, denn wo? Männlich mit der betonten Sonderendung -у́. квадра́ты – Akkusativ Plural (was malt sie?)"),
 ("stena", "стена́", "die Wand", "f", "Де́ти пове́сили свои́ рису́нки на сте́ну.", "Die Kinder haben ihre Zeichnungen an die Wand gehängt.",
  "на сте́ну – Akkusativ, denn wohin? Weiblich: -а wird zu -у, die Betonung springt nach vorn (стена́ → сте́ну). Auf die Frage wo? heißt es на стене́"),
 ("potolok", "потоло́к", "die Decke (des Raumes)", "m", "Ла́мпы вися́т под потолко́м.", "Die Lampen hängen unter der Decke.",
  "под потолко́м – Instrumental, denn wo? (под = unter). Männlich: -ом; das о vor к fällt aus: потоло́к → потолко́м"),
 ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус идёт вдоль стены́.", "Die Fußleiste läuft an der Wand entlang.",
  "пли́нтус – Nominativ (er ist das Subjekt). вдоль стены́ – Genitiv nach вдоль (entlang), weiblich: -ы́"),
 ("dver", "дверь", "die Tür", "f", "Учи́тельница закро́ет дверь, и уро́к начнётся.", "Die Lehrerin schließt gleich die Tür, und die Stunde beginnt.",
  "дверь – Akkusativ (was schließt sie?), weiblich auf -ь: gleich wie der Nominativ. закро́ет und начнётся sind Zukunft"),
 ("ruchka_dveri", "дверна́я ру́чка", "die Türklinke", "f", "Ми́ша осторо́жно нажима́ет на дверну́ю ру́чку.", "Mischa drückt vorsichtig auf die Türklinke.",
  "на дверну́ю ру́чку – Akkusativ nach нажима́ть на (worauf drückt er?), weiblich: Adjektiv -ую, Nomen -у. ру́чка heißt Griff und auch Kuli"),
 ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель нахо́дится у две́ри.", "Der Lichtschalter ist an der Tür.",
  "у две́ри – an der Tür: у + Genitiv, -ь wird zu -и. выключа́тель kommt von выключа́ть – ausschalten"),
 # am Fenster
 ("podokonnik", "подоко́нник", "die Fensterbank", "m", "На подоко́ннике стоя́т цветы́.", "Auf der Fensterbank stehen Blumen.",
  "на подоко́ннике – Präpositiv, denn wo? Männlich: -е. цветы́ – Nominativ Plural (Subjekt)"),
 ("batareya", "батаре́я", "der Heizkörper", "f", "В сентябре́ батаре́я ещё холо́дная.", "Im September ist der Heizkörper noch kalt.",
  "батаре́я – Nominativ (Subjekt), weiblich: холо́дная. в сентябре́ – Präpositiv, denn wann? (Monat), -е́. батаре́я heißt auch Batterie"),
 ("zanaveska", "занаве́ска", "die Gardine", "f", "Со́лнце све́тит сквозь то́нкую занаве́ску.", "Die Sonne scheint durch die dünne Gardine.",
  "занаве́ску – Akkusativ nach сквозь (durch … hindurch), weiblich: Adjektiv -ую, Nomen -у"),
 ("tsvetok", "цвето́к", "die Blume, die Topfpflanze", "m", "Ка́тя уже́ полила́ цвето́к.", "Katja hat die Blume schon gegossen.",
  "цвето́к – Akkusativ (was hat sie gegossen?), männliche Sache: gleich wie der Nominativ. Beim Beugen fällt das о aus: цветка́. Mehrzahl meist цветы́"),
 ("derevo", "де́рево", "der Baum", "n", "Ли́стья на де́реве уже́ желте́ют.", "Die Blätter am Baum werden schon gelb.",
  "на де́реве – Präpositiv, denn wo? Sächlich: -е. ли́стья – Nominativ Plural von лист (Blatt), unregelmäßig"),
 ("dvor", "двор", "der Hof, der Schulhof", "m", "На переме́не мы побежи́м во двор.", "In der Pause laufen wir auf den Hof.",
  "во двор – Akkusativ, denn wohin? Männliche Sache: gleich wie der Nominativ; vor дв- wird в zu во. на переме́не – in der Pause (на + Präpositiv)"),
 # Wände
 ("lampa", "ла́мпа", "die Lampe", "f", "Кру́глая ла́мпа похо́жа на бе́лый шар.", "Die runde Lampe sieht aus wie eine weiße Kugel.",
  "на бе́лый шар – Akkusativ nach похо́ж на (ähnlich wem?), männliche Sache: gleich wie der Nominativ. ла́мпа – Nominativ (Subjekt), deshalb похо́жа"),
 ("chasy", "часы́", "die Uhr", "pl", "Ми́ша смо́трит на часы́.", "Mischa schaut auf die Uhr.",
  "на часы́ – Akkusativ, denn wohin schaut er? Mehrzahl wie der Nominativ. часы́ (Uhr) gibt es nur in der Mehrzahl"),
 ("alfavit", "алфави́т", "das Alphabet (die Buchstabenleiste)", "m", "В ру́сском алфави́те три́дцать три бу́квы.", "Das russische Alphabet hat 33 Buchstaben.",
  "в алфави́те – Präpositiv, denn wo? Männlich: Adjektiv -ом, Nomen -е. бу́квы – Genitiv Singular nach три (nach 33 zählt die letzte Ziffer)"),
 ("tsifry", "ци́фры", "die Ziffern, die Zahlenreihe", "pl", "Первокла́ссники у́чатся писа́ть ци́фры.", "Die Erstklässler lernen, Ziffern zu schreiben.",
  "ци́фры – Akkusativ (was schreiben?), Mehrzahl wie der Nominativ. Nach учи́ться steht der Infinitiv. Einzahl ци́фра; число́ ist die Zahl"),
 ("portret", "портре́т", "das Porträt", "m", "Пу́шкин, Толсто́й и Гага́рин смо́трят с портре́тов.", "Puschkin, Tolstoi und Gagarin schauen von den Porträts herab.",
  "с портре́тов – Genitiv nach с (von … herab), Mehrzahl männlich: -ов. Puschkin war Dichter, Tolstoi Schriftsteller, Gagarin der erste Mensch im Weltraum"),
 ("raspisanie", "расписа́ние", "der Stundenplan", "n", "Ди́ма перепи́сывает расписа́ние в тетра́дь.", "Dima schreibt den Stundenplan ins Heft ab.",
  "расписа́ние – Akkusativ (was schreibt er ab?), sächlich: gleich wie der Nominativ. в тетра́дь – ins Heft (Akkusativ, denn wohin?)"),
 ("pravila", "пра́вила", "die Regeln, die Klassenregeln", "pl", "Мы вме́сте прочита́ли пра́вила кла́сса.", "Wir haben zusammen die Klassenregeln gelesen.",
  "пра́вила – Akkusativ (was gelesen?), Mehrzahl wie der Nominativ. кла́сса – Genitiv (die Regeln wessen?), männlich: -а. Einzahl пра́вило"),
 ("kalendar", "календа́рь", "der Kalender", "m", "В календаре́ уже́ сентя́брь.", "Im Kalender ist schon September.",
  "в календаре́ – Präpositiv, denn wo? Männlich auf -ь: -е́ (betonte Endung). сентя́брь – Nominativ; „ist“ fällt im Russischen weg"),
 ("stengazeta", "стенгазе́та", "die Wandzeitung", "f", "Мы де́лали стенгазе́ту всем кла́ссом.", "Wir haben die Wandzeitung mit der ganzen Klasse gemacht.",
  "стенгазе́ту – Akkusativ (was gemacht?), weiblich: -а wird zu -у. всем кла́ссом – Instrumental (als ganze Klasse, gemeinsam), -ом"),
 ("risunok", "рису́нок", "die Zeichnung, das Kinderbild", "m", "Ма́ша подари́ла учи́тельнице свой рису́нок.", "Mascha hat der Lehrerin ihre Zeichnung geschenkt.",
  "рису́нок – Akkusativ (was geschenkt?), männliche Sache: gleich wie der Nominativ. учи́тельнице – Dativ (wem?), -е. Beim Beugen fällt das о aus: рису́нка"),
 # Lehrertisch
 ("stol_uchitelya", "стол учи́теля", "der Lehrertisch", "m", "Журна́л лежи́т на столе́ учи́теля.", "Das Klassenbuch liegt auf dem Lehrertisch.",
  "на столе́ – Präpositiv, denn wo? Männlich: -е́. учи́теля – Genitiv (wessen Tisch?), -я. Man sagt auch учи́тельский стол"),
 ("stul", "стул", "der Stuhl", "m", "Учи́тельница поста́вила стул к столу́.", "Die Lehrerin hat den Stuhl an den Tisch gestellt.",
  "к столу́ – Dativ nach к (an … heran), männlich: -у́. стул – Akkusativ (was gestellt?), gleich wie der Nominativ"),
 ("yabloko", "я́блоко", "der Apfel", "n", "Кто принёс учи́тельнице я́блоко?", "Wer hat der Lehrerin einen Apfel mitgebracht?",
  "учи́тельнице – Dativ (wem?), weiblich: -е. я́блоко – Akkusativ (was?), sächlich: gleich wie der Nominativ"),
 ("vaza", "ва́за", "die Vase", "f", "В ва́зе стоя́т цветы́ для учи́тельницы.", "In der Vase stehen Blumen für die Lehrerin.",
  "в ва́зе – Präpositiv, denn wo? Weiblich: -е. для учи́тельницы – Genitiv nach для (für), -ы"),
 # Bücherschrank
 ("shkaf", "кни́жный шкаф", "der Bücherschrank", "m", "Поста́вь кни́гу обра́тно в кни́жный шкаф!", "Stell das Buch zurück in den Bücherschrank!",
  "в кни́жный шкаф – Akkusativ, denn wohin? Männliche Sache: gleich wie der Nominativ. Auf die Frage wo? heißt es в шкафу́"),
 ("knigi", "кни́ги", "die Bücher", "pl", "В шкафу́ мно́го интере́сных книг.", "Im Schrank gibt es viele interessante Bücher.",
  "книг – Genitiv Plural nach мно́го (viele): bei кни́га fällt das -а weg; Adjektiv -ых. в шкафу́ – wo? Präpositiv mit der Sonderendung -у́"),
 ("kubok", "ку́бок", "der Pokal", "m", "Шко́льная кома́нда вы́играла э́тот ку́бок.", "Die Schulmannschaft hat diesen Pokal gewonnen.",
  "ку́бок – Akkusativ (was gewonnen?), männliche Sache: gleich wie der Nominativ. кома́нда – Nominativ (wer?). Beim Beugen fällt das о aus: ку́бка"),
 ("korobka", "коро́бка", "die Kiste, die Schachtel", "f", "В коро́бке лежи́т цветна́я бума́га.", "In der Kiste liegt Buntpapier.",
  "в коро́бке – Präpositiv, denn wo? Weiblich: -е. бума́га – Nominativ (Subjekt), deshalb цветна́я"),
 # Garderobe
 ("veshalka", "ве́шалка", "die Garderobe, die Hakenleiste", "f", "Пове́сь ку́ртку на ве́шалку!", "Häng die Jacke an die Garderobe!",
  "на ве́шалку – Akkusativ, denn wohin? Weiblich: -а wird zu -у. ку́ртку – Akkusativ (was aufhängen?)"),
 ("kurtka", "ку́ртка", "die Jacke", "f", "У́тром бы́ло прохла́дно, и Са́ша пришёл в ку́ртке.", "Am Morgen war es kühl, und Sascha ist in der Jacke gekommen.",
  "в ку́ртке – Präpositiv nach в bei Kleidung (worin?), weiblich: -е"),
 ("shapka", "ша́пка", "die Mütze", "f", "Сего́дня тепло́, мо́жно ходи́ть без ша́пки.", "Heute ist es warm, man kann ohne Mütze gehen.",
  "без ша́пки – Genitiv nach без (ohne), weiblich: -и (nach к steht -и, nie -ы)"),
 ("sharf", "шарф", "der Schal", "m", "Ба́бушка связа́ла Ма́ше тёплый шарф.", "Oma hat Mascha einen warmen Schal gestrickt.",
  "Ма́ше – Dativ (wem?), -е. шарф – Akkusativ (was gestrickt?), männliche Sache: gleich wie der Nominativ"),
 ("skameyka", "скаме́йка", "die Bank (zum Sitzen)", "f", "Де́ти садя́тся на скаме́йку и меня́ют о́бувь.", "Die Kinder setzen sich auf die Bank und wechseln die Schuhe.",
  "на скаме́йку – Akkusativ, denn wohin? Weiblich: -а wird zu -у. о́бувь – Akkusativ (was wechseln?); das Wort steht nur in der Einzahl"),
 ("meshok", "мешо́к для о́буви", "der Schuhbeutel", "m", "Сме́нная о́бувь лежи́т в мешке́.", "Die Wechselschuhe liegen im Beutel.",
  "в мешке́ – Präpositiv, denn wo? Männlich: -е́; das о fällt aus: мешо́к → мешке́. In russischen Schulen zieht man Wechselschuhe an"),
 ("korzina", "му́сорная корзи́на", "der Papierkorb", "f", "Брось бума́жку в корзи́ну!", "Wirf den Zettel in den Papierkorb!",
  "в корзи́ну – Akkusativ, denn wohin? Weiblich: -а wird zu -у. бума́жку – Akkusativ (was werfen?)"),
 # Tafel
 ("gubka", "гу́бка", "der Schwamm", "f", "Дежу́рный вы́трет до́ску гу́бкой.", "Der Ordnungsdienst wischt gleich die Tafel mit dem Schwamm ab.",
  "гу́бкой – Instrumental, denn womit? Weiblich: -ой. до́ску – Akkusativ (was abwischen?). дежу́рный – das Kind, das heute Dienst hat"),
]

BLOCK = [dict(id=i, ru=ru, de=de, genus=g, satz=s, satz_de=sd, hinweis=h) for i, ru, de, g, s, sd, h in U]

def pruefe(block):
    f = []
    ist = [w["id"] for w in block]
    if len(set(ist)) != len(ist):
        f.append("doppelte ids")
    for w in block:
        for k in ("ru", "de", "satz", "satz_de", "hinweis"):
            if not w.get(k):
                f.append(f"{w['id']}: '{k}' fehlt")
        if w["genus"] not in ("m", "f", "n", "pl"):
            f.append(f"{w['id']}: Genus '{w['genus']}'")
        for teil in re.findall(r"[а-яёА-ЯЁ\u0301]+", w["ru"] + " " + w["satz"]):
            if "\u0301" not in teil and "ё" not in teil and sum(c in "аеиоуыэюя" for c in teil.lower()) > 1:
                f.append(f"{w['id']}: Betonung fehlt in '{teil}'")
    return f
