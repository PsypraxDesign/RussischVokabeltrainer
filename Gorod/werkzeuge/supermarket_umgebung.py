# Drumherum des Supermarkts: alles, was man im 3D-Raum außer den 23 Wörtern der Stufen antippen kann
# (k.zone in module/supermarket/raum3d.js). Eingebunden von werkzeuge/supermarket_inhalt.py.
# (id, Russisch, Deutsch, Genus, Beispielsatz, Satz auf Deutsch, Hinweis) – jeder Satz passt zum Raum.
import re

U = [
 # Regal: Vorräte
 ("grechka", "гре́чка", "der Buchweizen", "f", "Мы ча́сто гото́вим гре́чку.", "Wir kochen oft Buchweizen.",
  "гре́чку – Akkusativ (was kochen wir?), weiblich: -а wird zu -у. In Russland ist гре́чка eine sehr beliebte Beilage"),
 ("ris", "рис", "der Reis", "m", "Мне ну́жен килогра́мм ри́са.", "Ich brauche ein Kilo Reis.",
  "ри́са – Genitiv nach einer Mengenangabe (килогра́мм чего́?), männlich: Endung -а. мне ну́жен – ich brauche (wörtlich: mir ist nötig)"),
 ("makarony", "макаро́ны", "die Nudeln", "pl", "Де́ти лю́бят макаро́ны с сы́ром.", "Die Kinder mögen Nudeln mit Käse.",
  "с сы́ром – mit Käse: Nach с „mit“ steht der Instrumental, männlich -ом (сыр → сы́ром). макаро́ны gibt es im Russischen meist nur in der Mehrzahl"),
 ("muka", "мука́", "das Mehl", "f", "Для пирога́ нужна́ мука́.", "Für den Kuchen braucht man Mehl.",
  "для пирога́ – Genitiv nach для (für), männlich: -а. мука́ ist Nominativ und weiblich, deshalb нужна́. Achtung: му́ка heißt „Qual“"),
 ("sahar", "са́хар", "der Zucker", "m", "Я пью чай без са́хара.", "Ich trinke Tee ohne Zucker.",
  "без са́хара – Genitiv nach без (ohne), männlich: Endung -а"),
 ("sol", "соль", "das Salz", "f", "До́ма нет со́ли.", "Zu Hause ist kein Salz.",
  "со́ли – Genitiv nach нет (es gibt kein …), weiblich auf -ь: Endung -и. до́ма – zu Hause"),
 ("maslo_p", "подсо́лнечное ма́сло", "das Sonnenblumenöl", "n", "Я жа́рю карто́шку на подсо́лнечном ма́сле.", "Ich brate Kartoffeln in Sonnenblumenöl.",
  "на ма́сле – Präpositiv nach на (womit, in welchem Fett?), sächlich: Adjektiv -ом, Nomen -е. ма́сло heißt Öl und auch Butter"),
 ("goroshek", "зелёный горо́шек", "die Erbsen (Sammelwort im Singular)", "m", "Для сала́та мне ну́жен зелёный горо́шек.", "Für den Salat brauche ich grüne Erbsen.",
  "горо́шек – Nominativ (er ist das Subjekt: er ist nötig), deshalb ну́жен. Sammelwort: im Russischen Einzahl. Beim Beugen fällt das е aus: горо́шка"),
 ("kukuruza", "кукуру́за", "der Mais", "f", "Ба́нка кукуру́зы сто́ит недо́рого.", "Eine Dose Mais kostet nicht viel.",
  "кукуру́зы – Genitiv nach ба́нка (eine Dose wovon?), weiblich: -а wird zu -ы"),
 ("sgushchenka", "сгущёнка", "die gezuckerte Kondensmilch", "f", "Я ем блины́ со сгущёнкой.", "Ich esse Blini mit Kondensmilch.",
  "со сгущёнкой – Instrumental nach с „mit“, weiblich: -ой. Weil danach zwei Konsonanten folgen, steht со statt с"),
 ("varenye", "варе́нье", "die Konfitüre", "n", "Ба́бушка пьёт чай с варе́ньем.", "Oma trinkt Tee mit Konfitüre.",
  "с варе́ньем – Instrumental nach с „mit“, sächlich: Endung -ем. In Russland löffelt man варе́нье gern zum Tee"),
 ("myod", "мёд", "der Honig", "m", "Возьми́те ба́нку мёда!", "Nehmen Sie ein Glas Honig!",
  "мёда – Genitiv nach ба́нку (ein Glas wovon?), männlich: -а. ба́нку selbst ist Akkusativ (was nehmen?)"),
 ("ogurtsy_m", "марино́ванные огурцы́", "die Gewürzgurken", "pl", "К карто́шке хорошо́ взять марино́ванные огурцы́.", "Zu Kartoffeln passen Gewürzgurken gut.",
  "огурцы́ – Akkusativ (was nehmen?), bei Sachen in der Mehrzahl gleich wie der Nominativ. к карто́шке – zu den Kartoffeln (к + Dativ, -е)"),
 ("kofe", "ко́фе", "der Kaffee", "m", "У́тром па́па пьёт кре́пкий ко́фе.", "Morgens trinkt Papa starken Kaffee.",
  "ко́фе – Akkusativ (was trinkt er?); das Wort wird nie gebeugt. Es ist männlich: кре́пкий ко́фе"),
 # Regal: Süßes
 ("pechenye", "пече́нье", "die Kekse (Sammelwort im Singular)", "n", "К ча́ю мы купи́ли пече́нье.", "Zum Tee haben wir Kekse gekauft.",
  "пече́нье – Akkusativ (was gekauft?), sächlich: gleich wie der Nominativ. к ча́ю – zum Tee (к + Dativ, -ю)"),
 ("shokolad", "шокола́д", "die Schokolade", "m", "Ско́лько сто́ит э́тот шокола́д?", "Was kostet diese Schokolade?",
  "шокола́д – Nominativ (er ist das Subjekt: er kostet). Im Russischen männlich: э́тот шокола́д. сто́ит „kostet“, стои́т „steht“"),
 ("konfety", "конфе́ты", "die Pralinen, Bonbons", "pl", "Я куплю́ коро́бку конфе́т для ба́бушки.", "Ich kaufe eine Schachtel Pralinen für Oma.",
  "конфе́т – Genitiv Plural nach коро́бку (eine Schachtel wovon?): bei weiblichen Wörtern fällt das -а weg. для ба́бушки – Genitiv nach для"),
 ("pryaniki", "пря́ники", "die Lebkuchen", "pl", "Ту́льские пря́ники о́чень вку́сные.", "Lebkuchen aus Tula sind sehr lecker.",
  "пря́ники – Nominativ Plural (Subjekt); Einzahl пря́ник. Die Stadt Ту́ла ist für ihre пря́ники berühmt"),
 # Regal: Getränke
 ("kvas", "квас", "der Kwas (Brotgetränk)", "m", "Ле́том все пьют холо́дный квас.", "Im Sommer trinken alle kalten Kwas.",
  "квас – Akkusativ (was trinken sie?), männliche Sache: gleich wie der Nominativ. ле́том – im Sommer (Instrumental ohne Präposition)"),
 ("limonad", "лимона́д", "die Limonade", "m", "Ма́льчик хо́чет буты́лку лимона́да.", "Der Junge möchte eine Flasche Limonade.",
  "лимона́да – Genitiv nach буты́лку (eine Flasche wovon?), männlich: -а. Im Russischen ist лимона́д männlich"),
 ("mors", "морс", "der Mors (Beerengetränk)", "m", "Да́йте, пожа́луйста, литр мо́рса.", "Geben Sie mir bitte einen Liter Mors.",
  "мо́рса – Genitiv nach der Menge литр (ein Liter wovon?), männlich: -а"),
 ("kompot", "компо́т", "das Kompott (Fruchtgetränk)", "m", "На обе́д у нас суп и компо́т.", "Zu Mittag gibt es bei uns Suppe und Kompott.",
  "компо́т – Nominativ (es ist da). Russisches компо́т wird getrunken. на обе́д – zum Mittagessen (на + Akkusativ)"),
 # Kühlregal
 ("kefir", "кефи́р", "der Kefir", "m", "Ве́чером де́душка пьёт стака́н кефи́ра.", "Abends trinkt Opa ein Glas Kefir.",
  "кефи́ра – Genitiv nach стака́н (ein Glas wovon?), männlich: -а"),
 ("ryazhenka", "ря́женка", "die Rjaschenka (gebackene Sauermilch)", "f", "Ты уже́ про́бовал ря́женку?", "Hast du schon Rjaschenka probiert?",
  "ря́женку – Akkusativ (was probiert?), weiblich: -а wird zu -у"),
 ("smetana", "смета́на", "der Schmand", "f", "Борщ едя́т со смета́ной.", "Borschtsch isst man mit Schmand.",
  "со смета́ной – Instrumental nach с „mit“, weiblich: -ой. Weil danach zwei Konsonanten folgen, steht со statt с"),
 ("yogurt", "йо́гурт", "der Joghurt", "m", "На за́втрак я ем йо́гурт.", "Zum Frühstück esse ich Joghurt.",
  "йо́гурт – Akkusativ (was esse ich?), männliche Sache: gleich wie der Nominativ. на за́втрак – zum Frühstück"),
 ("tvorog", "тво́рог", "der Quark", "m", "Из тво́рога де́лают сы́рники.", "Aus Quark macht man Syrniki.",
  "из тво́рога – Genitiv nach из (woraus?), männlich: -а. Man hört auch творо́г; beides ist richtig. сы́рники sind Quarkküchlein"),
 ("maslo_s", "сли́вочное ма́сло", "die Butter", "n", "Я нама́зываю на хлеб сли́вочное ма́сло.", "Ich streiche Butter aufs Brot.",
  "ма́сло – Akkusativ (was streiche ich?), sächlich: gleich wie der Nominativ. на хлеб – aufs Brot (wohin? → Akkusativ)"),
 ("syrok", "сыро́к", "der Quarkriegel", "m", "Ма́ма покупа́ет сы́ну сыро́к.", "Mama kauft dem Sohn einen Quarkriegel.",
  "сы́ну – Dativ (wem kauft sie?), männlich: -у. сыро́к ist Akkusativ; beim Beugen fällt das о aus: сырка́"),
 ("sosiski", "соси́ски", "die Würstchen", "pl", "Свари́ три соси́ски!", "Koch drei Würstchen!",
  "соси́ски – nach три steht der Genitiv Singular: соси́ски (sieht hier wie der Nominativ Plural aus). Einzahl соси́ска"),
 # Tiefkühltruhen
 ("pelmeni", "пельме́ни", "die Pelmeni (Teigtaschen mit Fleisch)", "pl", "Вчера́ мы е́ли пельме́ни со смета́ной.", "Gestern haben wir Pelmeni mit Schmand gegessen.",
  "пельме́ни – Akkusativ (was gegessen?), Mehrzahl wie der Nominativ. со смета́ной – Instrumental nach с „mit“, -ой"),
 ("vareniki", "варе́ники", "die Wareniki (gefüllte Teigtaschen)", "pl", "Я люблю́ варе́ники с карто́шкой.", "Ich mag Wareniki mit Kartoffelfüllung.",
  "с карто́шкой – Instrumental nach с „mit“, weiblich: -ой. варе́ники – Akkusativ Plural (was mag ich?)"),
 ("morozhenoe", "моро́женое", "das Eis", "n", "Купи́ мне, пожа́луйста, моро́женое!", "Kauf mir bitte ein Eis!",
  "моро́женое – Akkusativ (was kaufen?), sächlich: gleich wie der Nominativ; es wird wie ein Adjektiv gebeugt. мне – mir (Dativ)"),
 ("ovoshchi_z", "заморо́женные о́вощи", "das Tiefkühlgemüse (russisch Plural)", "pl", "В морози́льнике лежа́т заморо́женные о́вощи.", "In der Tiefkühltruhe liegt Tiefkühlgemüse.",
  "о́вощи – Nominativ Plural (Subjekt), deshalb лежа́т. в морози́льнике – wo? → Präpositiv, -е"),
 ("truhe", "морози́льник", "die Tiefkühltruhe", "m", "Моро́женое лежи́т в морози́льнике.", "Das Eis liegt in der Tiefkühltruhe.",
  "в морози́льнике – Präpositiv auf die Frage wo?, männlich: -е. морози́льник heißt auch das Gefrierfach"),
 # Obst und Gemüse
 ("kartoffel", "карто́фель", "die Kartoffeln (Sammelwort im Singular)", "m", "Килогра́мм карто́феля сто́ит со́рок пять рубле́й.", "Ein Kilo Kartoffeln kostet 45 Rubel.",
  "карто́феля – Genitiv nach килогра́мм (ein Kilo wovon?), männlich auf -ь: -я. рубле́й – Genitiv Plural nach 5. Im Alltag sagt man auch карто́шка"),
 ("zwiebel", "лук", "die Zwiebeln (Sammelwort im Singular)", "m", "Для су́па ну́жен лук.", "Für die Suppe braucht man Zwiebeln.",
  "лук – Nominativ (er ist das Subjekt: er ist nötig). для су́па – Genitiv nach для (für), männlich: -а"),
 ("moehre", "морко́вь", "die Möhren (Sammelwort im Singular)", "f", "Мне ну́жно полкило́ морко́ви.", "Ich brauche ein halbes Kilo Möhren.",
  "морко́ви – Genitiv nach der Menge полкило́ (wovon?), weiblich auf -ь: -и"),
 ("kohl", "капу́ста", "der Kohl", "f", "Из капу́сты ва́рят щи.", "Aus Kohl kocht man Schtschi.",
  "из капу́сты – Genitiv nach из (woraus?), weiblich: -а wird zu -ы. щи ist die russische Kohlsuppe"),
 ("orange", "апельси́ны", "die Orangen", "pl", "У вас сла́дкие апельси́ны?", "Sind Ihre Orangen süß?",
  "апельси́ны – Nominativ Plural (Subjekt). у вас – bei Ihnen (у + Genitiv); „sind“ fällt im Russischen weg"),
 ("birne", "гру́ши", "die Birnen", "pl", "Килогра́мм груш сто́ит сто пятьдеся́т де́вять рубле́й.", "Ein Kilo Birnen kostet 159 Rubel.",
  "груш – Genitiv Plural nach килогра́мм (ein Kilo wovon?): bei гру́ша fällt das -а weg. рубле́й – Genitiv Plural nach 9"),
 ("paprika", "пе́рец", "die Paprika", "m", "Покажи́те, пожа́луйста, кра́сный пе́рец.", "Zeigen Sie mir bitte die rote Paprika.",
  "пе́рец – Akkusativ (was zeigen?), männliche Sache: gleich wie der Nominativ. пе́рец heißt auch Pfeffer; beim Beugen fällt das е aus: пе́рца"),
 ("melone", "арбу́зы", "die Wassermelonen", "pl", "Ле́том здесь мно́го арбу́зов.", "Im Sommer gibt es hier viele Wassermelonen.",
  "арбу́зов – Genitiv Plural nach мно́го (viele), männlich: -ов. Einzahl арбу́з"),
 # an der Kasse
 ("zhvachka", "жва́чка", "der Kaugummi", "f", "У ка́ссы лежи́т жва́чка.", "An der Kasse liegt Kaugummi.",
  "у ка́ссы – Genitiv nach у (bei, an), weiblich: -ы. жва́чка – Nominativ (Subjekt), umgangssprachlich"),
 ("batonchik", "бато́нчик", "der Riegel (Schokoriegel)", "m", "Сын про́сит шокола́дный бато́нчик.", "Der Sohn bittet um einen Schokoriegel.",
  "бато́нчик – Akkusativ (worum bittet er?), männliche Sache: gleich wie der Nominativ. проси́ть steht hier ohne Präposition"),
 # Hülle
 ("pol", "пол", "der Boden, der Fußboden", "m", "На полу́ лежи́т пли́тка.", "Auf dem Boden liegen Fliesen.",
  "на полу́ – Präpositiv auf die Frage wo?; пол hat hier die betonte Sonderendung -у́. пли́тка – Fliesen (Sammelwort, Einzahl)"),
 ("stena", "стена́", "die Wand", "f", "На стене́ виси́т плака́т.", "An der Wand hängt ein Plakat.",
  "на стене́ – Präpositiv auf die Frage wo?, weiblich: -е́. Mehrzahl сте́ны (die Betonung springt nach vorn)"),
 ("potolok", "потоло́к", "die Decke (des Raumes)", "m", "На потолке́ горя́т ла́мпы.", "An der Decke brennen Lampen.",
  "на потолке́ – Präpositiv auf die Frage wo?, -е́. Beim Beugen fällt das о vor к aus: потоло́к → потолка́"),
 ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус идёт вдоль стены́.", "Die Fußleiste läuft an der Wand entlang.",
  "вдоль стены́ – Genitiv nach вдоль (entlang), weiblich: -ы́. идёт heißt hier „verläuft“"),
 ("lampa", "ла́мпа", "die Lampe", "f", "Э́та ла́мпа све́тит о́чень я́рко.", "Diese Lampe leuchtet sehr hell.",
  "ла́мпа – Nominativ (Subjekt), weiblich: э́та. я́рко – hell (Adverb: wie leuchtet sie?)"),
 ("okno", "окно́", "das Fenster", "n", "За окно́м гуля́ют лю́ди.", "Draußen vor dem Fenster gehen Leute spazieren.",
  "за окно́м – Instrumental nach за auf die Frage wo? (hinter, draußen vor), sächlich: -о́м"),
 ("vkhod", "вход", "der Eingang", "m", "У вхо́да стоя́т теле́жки.", "Am Eingang stehen Einkaufswagen.",
  "у вхо́да – Genitiv nach у (bei, an), männlich: -а. теле́жки – Nominativ Plural (nach к steht -и, nie -ы)"),
 ("vykhod", "вы́ход", "der Ausgang", "m", "Ка́сса нахо́дится пе́ред вы́ходом.", "Die Kasse ist vor dem Ausgang.",
  "пе́ред вы́ходом – Instrumental nach пе́ред (vor), männlich: -ом. нахо́дится – befindet sich"),
 ("dver", "дверь", "die Tür", "f", "Дверь открыва́ется сама́.", "Die Tür geht von selbst auf.",
  "дверь – Nominativ (Subjekt), weiblich auf -ь, deshalb сама́ („selbst“, weiblich)"),
 # Schilder
 ("vyveska", "вы́веска", "das Schild", "f", "Под вы́веской «Молоко́» стои́т холоди́льник.", "Unter dem Schild „Milch“ steht das Kühlregal.",
  "под вы́веской – Instrumental nach под auf die Frage wo?, weiblich: -ой"),
 ("plakat", "плака́т", "das Plakat", "m", "Я чита́ю, что напи́сано на плака́те.", "Ich lese, was auf dem Plakat steht.",
  "на плака́те – Präpositiv auf die Frage wo?, männlich: -е. напи́сано – geschrieben (es steht da)"),
 ("tsennik", "це́нник", "das Preisschild", "m", "Цена́ напи́сана на це́ннике.", "Der Preis steht auf dem Preisschild.",
  "на це́ннике – Präpositiv auf die Frage wo?, männlich: -е. напи́сана – geschrieben (weiblich wegen цена́)"),
 ("rastenie", "расте́ние", "die Pflanze", "n", "Расте́ние стои́т в горшке́.", "Die Pflanze steht in einem Topf.",
  "в горшке́ – Präpositiv auf die Frage wo?, männlich: -е́. Beim Beugen fällt das о aus: горшо́к → горшке́"),
 # Theke und dahinter
 ("prilavok", "прила́вок", "die Verkaufstheke", "m", "Покупа́тель идёт к прила́вку.", "Der Kunde geht zur Theke.",
  "к прила́вку – Dativ nach к (zu, an … heran), männlich: -у. Beim Beugen fällt das о aus: прила́вок → прила́вку"),
 ("plitka", "пли́тка", "die Fliesen (Sammelwort)", "f", "Стена́ за прила́вком покры́та бе́лой пли́ткой.", "Die Wand hinter der Theke ist weiß gefliest.",
  "пли́ткой – Instrumental (womit bedeckt?), weiblich: Adjektiv und Nomen -ой. за прила́вком – Instrumental nach за (wo?). пли́тка heißt auch die Tafel Schokolade"),
 ("nozh", "нож", "das Messer", "m", "Продавщи́ца ре́жет сыр о́стрым ножо́м.", "Die Verkäuferin schneidet den Käse mit einem scharfen Messer.",
  "ножо́м – Instrumental ohne Präposition (womit? – Werkzeug), männlich: -о́м. Die Betonung geht beim Beugen auf die Endung: нож → ножа́"),
 ("slayser", "ломтере́зка", "die Aufschnittmaschine", "f", "Ломтере́зкой ре́жут ветчину́ то́нкими ло́мтиками.", "Mit der Aufschnittmaschine schneidet man Schinken in dünne Scheiben.",
  "ломтере́зкой – Instrumental ohne Präposition (womit? – Werkzeug), weiblich: -ой. ло́мтиками – in Scheiben (Instrumental Plural)"),
 ("doska", "разде́лочная доска́", "das Schneidebrett", "f", "Разде́лочная доска́ стои́т у стены́.", "Das Schneidebrett steht an der Wand.",
  "у стены́ – Genitiv auf die Frage wo?, denn у (bei, an) verlangt immer den Genitiv; weiblich: -ы. доска́ allein heißt Brett oder Tafel"),
 ("banka", "ба́нка", "das Glas (mit Deckel), die Dose", "f", "Я не могу́ откры́ть э́ту ба́нку.", "Ich kann dieses Glas nicht öffnen.",
  "э́ту ба́нку – Akkusativ (was öffnen?), weiblich: -у. Das Trinkglas heißt стака́н"),
 ("olivki", "оли́вки", "die Oliven", "pl", "Да́йте, пожа́луйста, две́сти грамм оли́вок.", "Geben Sie mir bitte zweihundert Gramm Oliven.",
  "оли́вок – Genitiv Plural nach der Menge (200 Gramm wovon?), Endung weg, dazwischen -о-: оли́вка → оли́вок"),
 ("tarelki", "таре́лки", "die Teller", "pl", "На прила́вке стоя́т таре́лки.", "Auf der Theke stehen Teller.",
  "таре́лки – Nominativ Plural (wer oder was steht?), nach к immer -и. Teller stehen im Russischen: стоя́т"),
 ("bumaga", "бума́га", "das Papier", "f", "Продавщи́ца завора́чивает сыр в бума́гу.", "Die Verkäuferin wickelt den Käse in Papier ein.",
  "в бума́гу – Akkusativ, denn wohin? (hinein in …), weiblich: -у"),
 ("peregorodka", "перегоро́дка", "die Trennwand", "f", "Касси́р сиди́т пе́ред перегоро́дкой.", "Der Kassierer sitzt vor der Trennwand.",
  "пе́ред перегоро́дкой – Instrumental nach пе́ред auf die Frage wo?, weiblich: -ой"),
 ("kolbaski", "колба́ски", "die kleinen Würste", "pl", "За прила́вком вися́т колба́ски.", "Hinter der Theke hängen kleine Würste.",
  "за прила́вком – Instrumental nach за auf die Frage wo? (hinter), männlich: -ом. колба́ски – Verkleinerung von колбаса́, Einzahl колба́ска"),
 ("yashchik", "я́щик", "die Kiste (Obstkiste)", "m", "В я́щике нет гнилы́х я́блок.", "In der Kiste sind keine faulen Äpfel.",
  "в я́щике – Präpositiv auf die Frage wo?, männlich: -е. я́блок – Genitiv Plural nach нет"),
 # Kasse
 ("lenta", "ле́нта", "das Kassenband", "f", "Положи́те проду́кты на ле́нту.", "Legen Sie die Lebensmittel aufs Band.",
  "на ле́нту – Akkusativ auf die Frage wohin?, weiblich: -у. Liegt es schon dort (wo?): на ле́нте"),
 ("ekran", "экра́н", "das Kassendisplay, der Bildschirm", "m", "На экра́не видна́ су́мма.", "Auf dem Display sieht man die Summe.",
  "на экра́не – Präpositiv auf die Frage wo?, männlich: -е. видна́ – zu sehen (weiblich wegen су́мма)"),
 ("terminal", "термина́л", "das Kartenterminal", "m", "Приложи́те ка́рту к термина́лу!", "Halten Sie die Karte ans Terminal!",
  "к термина́лу – Dativ nach к (an … heran), männlich: -у. ка́рту – Akkusativ (was anlegen?)"),
 ("stul", "стул", "der Stuhl", "m", "Касси́р сиди́т на сту́ле.", "Der Kassierer sitzt auf einem Stuhl.",
  "на сту́ле – Präpositiv auf die Frage wo?, männlich: -е"),
 # Menschen
 ("pokupatel", "покупа́тель", "der Kunde", "m", "Продавщи́ца помога́ет покупа́телю.", "Die Verkäuferin hilft dem Kunden.",
  "покупа́телю – Dativ nach помога́ть (wem hilft sie?), männlich auf -ь: -ю"),
 ("pokupatelnitsa", "покупа́тельница", "die Kundin", "f", "У покупа́тельницы по́лная корзи́на.", "Die Kundin hat einen vollen Korb.",
  "у покупа́тельницы – Genitiv nach у (bei wem? = wer hat?), weiblich: -ы. корзи́на – Nominativ: das, was sie hat"),
 # Technik an der Decke
 ("ventilyatsiya", "вентиляцио́нная решётка", "das Lüftungsgitter", "f", "Из вентиляцио́нной решётки ду́ет холо́дный во́здух.", "Aus dem Lüftungsgitter weht kalte Luft.",
  "из решётки – Genitiv nach из (aus), weiblich: Adjektiv -ой, Nomen -и (nach к). во́здух ist das Subjekt (Nominativ): er weht"),
 ("gromkogovoritel", "громкоговори́тель", "der Lautsprecher", "m", "Из громкоговори́теля игра́ет му́зыка.", "Aus dem Lautsprecher kommt Musik.",
  "из громкоговори́теля – Genitiv, denn woher? (из + Genitiv), männlich auf -ь: -я"),
]
BLOCK = [dict(id=i, ru=r, de=d, genus=g, satz=s, satz_de=sd, hinweis=h) for i, r, d, g, s, sd, h in U]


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
