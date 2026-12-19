# Wörter der Küche: Geräte und Zutaten (jedes bekommt `hs-<id>` im Raum und im Ersatzbild).
# (id, Russisch, Deutsch, Genus, Beispielsatz, Satz auf Deutsch, Hinweis)
# Die ids sind mit dem Vertrag und den Bauplänen (module/kukhnya/*.js) abgestimmt – nicht ändern.
GERAETE = [
 ("kholodilnik", "холоди́льник", "der Kühlschrank", "m", "Молоко́ и ма́сло лежа́т в холоди́льнике.", "Die Milch und die Butter liegen im Kühlschrank.",
  "в холоди́льнике – im Kühlschrank (wo? → Präpositiv: -е); холоди́ть heißt „kühlen“"),
 ("plita", "плита́", "der Herd", "f", "Суп стои́т на плите́.", "Die Suppe steht auf dem Herd.",
  "на плите́ – auf dem Herd (wo? → Präpositiv); die Betonung springt: плита́ → на плите́"),
 ("dukhovka", "духо́вка", "der Backofen", "f", "Ве́ра печёт пирожки́ в духо́вке.", "Wera backt die Piroggen im Ofen.",
  "в духо́вке – im Ofen; печь / испе́чь – backen: я пеку́, ты печёшь"),
 ("mikrovolnovka", "микроволно́вка", "die Mikrowelle", "f", "Я гре́ю суп в микроволно́вке.", "Ich wärme die Suppe in der Mikrowelle auf.",
  "Kurzform für микроволно́вая печь (Mikrowellenofen); греть – wärmen: я гре́ю"),
 ("rakovina", "ра́ковина", "das Spülbecken", "f", "Таре́лки лежа́т в ра́ковине.", "Die Teller liegen im Spülbecken.",
  "Eigentlich „Muschel“ (ра́ковина) – das Becken sieht wie eine aus; в ра́ковине – im Becken"),
 ("chainik", "ча́йник", "der Wasserkessel, die Teekanne", "m", "Ча́йник стои́т на плите́.", "Der Wasserkessel steht auf dem Herd.",
  "Auch die kleine Teekanne zum Aufbrühen heißt ча́йник; Wasser „kocht“: ча́йник кипи́т"),
 ("kastryulya", "кастрю́ля", "der Topf", "f", "Я варю́ суп в кастрю́ле.", "Ich koche die Suppe im Topf.",
  "вари́ть в кастрю́ле – im Topf kochen (в + Präpositiv: wo?); Mehrzahl кастрю́ли"),
 ("skovoroda", "сковорода́", "die Pfanne", "f", "Блины́ жа́рят на сковороде́.", "Die Bliny werden in der Pfanne gebraten.",
  "на сковороде́ – in der Pfanne (Russisch: „auf“ der Pfanne); die Betonung springt: сковорода́ → на сковороде́"),
 ("kryshka", "кры́шка", "der Deckel", "f", "Закро́й кастрю́лю кры́шкой.", "Deck den Topf mit dem Deckel zu.",
  "кры́шкой – womit? → Instrumental (-ой); кры́ша ist das Dach, кры́шка der kleine Deckel"),
 ("nozh", "нож", "das Messer", "m", "Я ре́жу хлеб ножо́м.", "Ich schneide das Brot mit dem Messer.",
  "ножо́м – womit? → Instrumental (Betonung wandert: нож → ножо́м); Mehrzahl ножи́"),
 ("doska", "доска́", "das Schneidebrett", "f", "Я ре́жу лук на доске́.", "Ich schneide die Zwiebel auf dem Brett.",
  "Ganz: разде́лочная доска́; на доске́ – auf dem Brett (Präpositiv); доска́ heißt auch Tafel und Brett"),
 ("tyorka", "тёрка", "die Reibe", "f", "Я тру морко́вь на тёрке.", "Ich reibe die Möhre auf der Reibe.",
  "тере́ть – reiben: я тру, ты трёшь, они́ трут; на тёрке – auf der Reibe (Präpositiv)"),
 ("lozhka", "ло́жка", "der Löffel", "f", "Я ем суп ло́жкой.", "Ich esse die Suppe mit dem Löffel.",
  "ло́жкой – womit? → Instrumental; столо́вая ло́жка = Esslöffel, ча́йная ло́жка = Teelöffel"),
 ("vilka", "ви́лка", "die Gabel", "f", "Ви́лка лежи́т сле́ва от таре́лки.", "Die Gabel liegt links vom Teller.",
  "сле́ва от + Genitiv: links von …; in Russland liegt die Gabel links und das Messer rechts"),
 ("tarelka", "таре́лка", "der Teller", "f", "Ве́ра налива́ет борщ в таре́лку.", "Wera füllt den Borschtsch auf den Teller.",
  "в таре́лку – wohin? → Akkusativ (-у); глубо́кая таре́лка = tiefer Teller für Suppe; Mehrzahl таре́лки"),
 ("miska", "ми́ска", "die Schüssel", "f", "Те́сто лежи́т в большо́й ми́ске.", "Der Teig liegt in der großen Schüssel.",
  "в большо́й ми́ске – in der großen Schüssel (Präpositiv weiblich: -ой, -е)"),
 ("polovnik", "поло́вник", "die Schöpfkelle", "m", "Я налива́ю суп поло́вником.", "Ich fülle die Suppe mit der Kelle ein.",
  "поло́вником – womit? → Instrumental (-ом); налива́ть – eingießen, ausschenken"),
 ("venchik", "ве́нчик", "der Schneebesen", "m", "Я взбива́ю я́йца ве́нчиком.", "Ich verquirle die Eier mit dem Schneebesen.",
  "взбива́ть – schaumig schlagen, verquirlen; ве́нчик heißt wörtlich „kleiner Kranz“ (вено́к)"),
 ("skalka", "ска́лка", "das Nudelholz", "f", "Я раска́тываю те́сто ска́лкой.", "Ich rolle den Teig mit dem Nudelholz aus.",
  "ска́лкой – womit? → Instrumental; раска́тывать – ausrollen"),
 ("durshlag", "дуршла́г", "das Nudelsieb", "m", "Я отки́дываю макаро́ны на дуршла́г.", "Ich gieße die Nudeln im Sieb ab.",
  "Lehnwort aus dem Deutschen („Durchschlag“); на дуршла́г – wohin? → Akkusativ (männlich leblos: wie Nominativ)"),
 ("lopatka", "лопа́тка", "der Pfannenwender", "f", "Я перевора́чиваю блины́ лопа́ткой.", "Ich wende die Bliny mit dem Wender.",
  "лопа́та ist die Schaufel, лопа́тка die kleine; перевора́чивать – umdrehen, wenden"),
 ("stakan", "стака́н", "das Trinkglas", "m", "Я пью во́ду из стака́на.", "Ich trinke Wasser aus dem Glas.",
  "из стака́на – aus dem Glas (из + Genitiv); стака́н молока́ – ein Glas Milch (Genitiv nach Mengen)"),
 ("chashka", "ча́шка", "die Tasse", "f", "Я пью чай из ча́шки.", "Ich trinke Tee aus der Tasse.",
  "из ча́шки – aus der Tasse (из + Genitiv); ча́шка ча́я – eine Tasse Tee (Menge → Genitiv)"),
 ("vesy", "весы́", "die Waage", "pl", "Я взве́шиваю муку́ на веса́х.", "Ich wiege das Mehl auf der Waage ab.",
  "Nur Mehrzahl: весы́ (eine Waage heißt immer „die Waagen“); на веса́х – auf der Waage; Весы́ = Sternzeichen Waage"),
 ("taymer", "та́ймер", "der Küchenwecker, der Timer", "m", "Я ста́влю та́ймер на де́сять мину́т.", "Ich stelle den Timer auf zehn Minuten.",
  "Lehnwort (engl. timer); ста́вить та́ймер – den Timer stellen; на + Akkusativ = „für / auf (eine Zeit)“"),
 ("chasy", "часы́", "die Uhr", "pl", "На стене́ вися́т часы́.", "An der Wand hängt eine Uhr.",
  "Nur Mehrzahl: часы́ = die Uhr; час = die Stunde; Wie spät? – Кото́рый час?"),
 ("salfetka", "салфе́тка", "die Serviette", "f", "Салфе́тка лежи́т на таре́лке.", "Die Serviette liegt auf dem Teller.",
  "на таре́лке – auf dem Teller (wo? → Präpositiv); бума́жная салфе́тка = Papierserviette"),
 ("stol", "стол", "der Tisch", "m", "Мы за́втракаем за столо́м.", "Wir frühstücken am Tisch.",
  "за столо́м – am Tisch (за + Instrumental, wo?); Betonung wandert: стол → столо́м, на столе́; Mehrzahl столы́"),
 ("samovar", "самова́р", "der Samowar", "m", "Самова́р стои́т на столе́.", "Der Samowar steht auf dem Tisch.",
  "Wörtlich „Selbstkocher“: сам (selbst) + вари́ть (kochen) – er kocht das Teewasser von selbst"),
]

ZUTATEN = [
 ("svyokla", "свёкла", "die Rote Bete", "f", "Для борща́ нужна́ свёкла.", "Für den Borschtsch braucht man Rote Bete.",
  "Das ё ist betont; nur Singular (Sammelwort); Genitiv: свёклы; нужна́ + Nominativ: „… ist nötig“"),
 ("kapusta", "капу́ста", "der Kohl", "f", "Щи гото́вят из капу́сты.", "Schtschi kocht man aus Kohl.",
  "из капу́сты – aus Kohl (из + Genitiv); nur Singular; ква́шеная капу́ста = Sauerkraut"),
 ("kartofel", "карто́фель", "die Kartoffeln", "m", "Я чи́щу карто́фель.", "Ich schäle die Kartoffeln.",
  "Sammelwort, männlich, nur Singular: карто́фель = „Kartoffeln“; umgangssprachlich карто́шка (weiblich); килогра́мм карто́феля"),
 ("morkov", "морко́вь", "die Möhre, die Karotte", "f", "Я ре́жу морко́вь и лук.", "Ich schneide Möhre und Zwiebel.",
  "Weiblich auf -ь, als Sammelwort nur Singular: морко́вь = „Möhren“; Genitiv: морко́ви"),
 ("luk", "лук", "die Zwiebel", "m", "Когда́ я ре́жу лук, я пла́чу.", "Wenn ich Zwiebeln schneide, weine ich.",
  "Sammelwort, nur Singular: лук = „Zwiebeln“; eine einzelne: лу́ковица; Genitiv: лу́ка"),
 ("chesnok", "чесно́к", "der Knoblauch", "m", "Я добавля́ю чесно́к в суп.", "Ich gebe Knoblauch in die Suppe.",
  "Nur Singular; eine Zehe heißt зу́бчик чеснока́ („Zähnchen“); Genitiv: чеснока́"),
 ("pomidor", "помидо́р", "die Tomate", "m", "Я покупа́ю помидо́ры на ры́нке.", "Ich kaufe Tomaten auf dem Markt.",
  "Männlich, obwohl deutsch „die Tomate“; Mehrzahl помидо́ры; Fachwort тома́т (siehe тома́тная па́ста)"),
 ("ogurets", "огуре́ц", "die Gurke", "m", "В сала́те есть све́жий огуре́ц.", "Im Salat ist eine frische Gurke.",
  "Das е fällt aus: огуре́ц → огурца́, Mehrzahl огурцы́; männlich"),
 ("solyony_ogurets", "солёный огуре́ц", "die Salzgurke", "m", "Я люблю́ солёные огурцы́ к карто́шке.", "Ich mag Salzgurken zu Kartoffeln.",
  "солёный = gesalzen, eingelegt (sauer-salzig, im Glas); frische Gurke ohne Zusatz: све́жий огуре́ц; к + Dativ: „zu …“"),
 ("goroshek", "горо́шек", "die grünen Erbsen", "m", "В оливье́ кладу́т зелёный горо́шек.", "In den Oliviersalat tut man grüne Erbsen.",
  "Nur Singular, männlich: зелёный горо́шек = Erbsen aus der Dose; горо́х ist die Erbse allgemein, горо́шек „das Erbschen“"),
 ("ukrop", "укро́п", "der Dill", "m", "Укро́п о́чень хорошо́ па́хнет.", "Dill riecht sehr gut.",
  "Nur Singular; Dill gehört in fast jede russische Suppe und aufs Kartoffelgericht; Genitiv: укро́па"),
 ("griby", "грибы́", "die Pilze", "pl", "Мы собира́ем грибы́ в лесу́.", "Wir sammeln Pilze im Wald.",
  "Meist Mehrzahl; Einzahl: гриб; в лесу́ – im Wald (Sonderendung -у́ statt -е)"),
 ("yabloko", "я́блоко", "der Apfel", "n", "Я ем зелёное я́блоко.", "Ich esse einen grünen Apfel.",
  "Sächlich auf -о: я́блоко; Mehrzahl: я́блоки (-о wird zu -и); Genitiv Mehrzahl: я́блок"),
 ("limon", "лимо́н", "die Zitrone", "m", "Я пью чай с лимо́ном.", "Ich trinke Tee mit Zitrone.",
  "Männlich (obwohl deutsch „die Zitrone“): лимо́н, Genitiv лимо́на; с лимо́ном – mit Zitrone (с + Instrumental)"),
 ("yagody", "я́годы", "die Beeren", "pl", "В компо́т я кладу́ я́годы.", "Ins Kompott tue ich Beeren.",
  "Einzahl я́года (die Beere); клубни́ка = Erdbeere, мали́на = Himbeere; кладу́ – von класть (legen, tun)"),
 ("yaytso", "яйцо́", "das Ei", "n", "Я варю́ яйцо́ на за́втрак.", "Ich koche mir ein Ei zum Frühstück.",
  "Mehrzahl я́йца (Betonung springt nach vorn); nach 2–4: два яйца́; на за́втрак – zum Frühstück"),
 ("moloko", "молоко́", "die Milch", "n", "Я пью молоко́ на за́втрак.", "Ich trinke Milch zum Frühstück.",
  "Sächlich auf -о (nicht weiblich!): молоко́; nur Singular; стака́н молока́ – ein Glas Milch (Genitiv)"),
 ("smetana", "смета́на", "der Schmand (Schmand)", "f", "В борщ кладу́т смета́ну.", "In den Borschtsch tut man Schmand.",
  "Nicht Quark (творо́г) und nicht süße Sahne (сли́вки); ло́жка смета́ны – ein Löffel Schmand"),
 ("tvorog", "творо́г", "der Quark", "m", "Из творога́ де́лают сы́рники.", "Aus Quark macht man Syrniki.",
  "Quark – nicht сыр (Käse)! Genitiv: творога́; из + Genitiv: „aus …“"),
 ("kvas", "квас", "der Kwass", "m", "Холо́дный квас – о́чень вку́сно.", "Kalter Kwass schmeckt sehr gut.",
  "Brotgetränk, leicht gegoren und fast ohne Alkohol; Hauptzutat der kalten Suppe окро́шка"),
 ("maslo", "ма́сло", "die Butter", "n", "Я кладу́ ма́сло на хлеб.", "Ich lege Butter auf das Brot.",
  "Ohne Zusatz meint ма́сло die Butter (сли́вочное ма́сло); па́чка ма́сла – ein Päckchen Butter (Genitiv)"),
 ("rast_maslo", "расти́тельное ма́сло", "das Pflanzenöl", "n", "Я жа́рю на расти́тельном ма́сле.", "Ich brate mit Pflanzenöl.",
  "на ма́сле – in/mit Öl (Präpositiv); подсо́лнечное ма́сло = Sonnenblumenöl, das häufigste Öl in Russland"),
 ("mayonez", "майоне́з", "die Mayonnaise", "m", "В оливье́ кладу́т майоне́з.", "In den Oliviersalat tut man Mayonnaise.",
  "Männlich: майоне́з, Genitiv майоне́за; Olivier und viele Salate werden damit angemacht"),
 ("muka", "мука́", "das Mehl", "f", "Для блино́в нужна́ мука́.", "Für Bliny braucht man Mehl.",
  "Weiblich, nur Singular; килогра́мм муки́ – ein Kilo Mehl (Genitiv); Achtung: му́ка (vorn betont) heißt „Qual“!"),
 ("grechka", "гре́чка", "der Buchweizen", "f", "На обе́д у нас гре́чка с ма́слом.", "Zum Mittagessen gibt es Buchweizen mit Butter.",
  "Auch гре́ча; nur Singular; ка́ша из гре́чки – Buchweizenbrei; с ма́слом – mit Butter (Instrumental)"),
 ("sakhar", "са́хар", "der Zucker", "m", "Мне чай без са́хара, пожа́луйста.", "Mir bitte Tee ohne Zucker.",
  "без са́хара – ohne Zucker (без + Genitiv); ло́жка са́хара – ein Löffel Zucker"),
 ("sol", "соль", "das Salz", "f", "Принеси́, пожа́луйста, соль.", "Bring bitte das Salz.",
  "Weiblich auf -ь: соль, Genitiv: со́ли; щепо́тка со́ли – eine Prise Salz; хлеб-соль = Gastfreundschaft"),
 ("perets", "пе́рец", "der Pfeffer", "m", "Я добавля́ю пе́рец в суп.", "Ich gebe Pfeffer in die Suppe.",
  "Das е fällt aus: пе́рец → пе́рца; болга́рский пе́рец = Paprikaschote; чёрный пе́рец = schwarzer Pfeffer"),
 ("lavr", "лавро́вый лист", "das Lorbeerblatt", "m", "Я кладу́ в суп лавро́вый лист.", "Ich tue ein Lorbeerblatt in die Suppe.",
  "лавр = Lorbeerbaum, лист = Blatt; für die Küche sagt man лавро́вый лист (Genitiv: лавро́вого листа́)"),
 ("tomat_pasta", "тома́тная па́ста", "das Tomatenmark", "f", "В борщ добавля́ют тома́тную па́сту.", "In den Borschtsch gibt man Tomatenmark.",
  "Akkusativ weiblich: тома́тная па́ста → тома́тную па́сту; Fachwort тома́т = Tomate (im Gegensatz zu помидо́р)"),
 ("myaso", "мя́со", "das Fleisch", "n", "Ната́ша не ест мя́со.", "Natascha isst kein Fleisch.",
  "Nur Singular; без мя́са – ohne Fleisch (без + Genitiv)"),
 ("farsh", "фарш", "das Hackfleisch", "m", "Из фа́рша де́лают котле́ты.", "Aus Hackfleisch macht man Frikadellen.",
  "Nur Singular, männlich; Genitiv: фа́рша; из + Genitiv: „aus …“"),
 ("kolbasa", "колбаса́", "die Wurst", "f", "Я ре́жу колбасу́ на бутербро́д.", "Ich schneide Wurst für ein belegtes Brot.",
  "Akkusativ: колбаса́ → колбасу́; варёная колбаса́ = Brühwurst, die typische russische Scheibenwurst"),
 ("khleb", "хлеб", "das Brot", "m", "Я покупа́ю хлеб в магази́не.", "Ich kaufe Brot im Laden.",
  "Männlich: хлеб; Genitiv: хле́ба; бе́лый / чёрный хлеб; хлеб-соль = Brot und Salz, Zeichen der Gastfreundschaft"),
 ("myod", "мёд", "der Honig", "m", "Я пью чай с мёдом.", "Ich trinke Tee mit Honig.",
  "Das ё ist betont und bleibt es auch in мёдом; с мёдом – mit Honig (Instrumental)"),
 ("varenye", "варе́нье", "die Konfitüre, die Marmelade", "n", "Я ем блины́ с варе́ньем.", "Ich esse Bliny mit Konfitüre.",
  "Sächlich auf -ье; nur Singular; от вари́ть (kochen) → „das Eingekochte“; с варе́ньем – mit Konfitüre (Instrumental)"),
 ("drozhzhi", "дро́жжи", "die Hefe", "pl", "Для те́ста нужны́ дро́жжи.", "Für den Teig braucht man Hefe.",
  "Nur Mehrzahl: дро́жжи (die Hefe); Genitiv: дрожже́й; паке́тик дрожже́й – ein Tütchen Hefe"),
]

W = GERAETE + ZUTATEN
IDS_GERAETE = [w[0] for w in GERAETE]
IDS_ZUTATEN = [w[0] for w in ZUTATEN]
BLOCK = [dict(id=i, ru=ru, de=de, genus=g, hotspot="hs-" + i, satz=satz, satz_de=satz_de, hinweis=h)
         for i, ru, de, g, satz, satz_de, h in W]
BY_ID = {w["id"]: w for w in BLOCK}

SOLL = "kholodilnik plita dukhovka mikrovolnovka rakovina chainik kastryulya skovoroda kryshka nozh doska tyorka lozhka vilka tarelka miska polovnik venchik skalka durshlag lopatka stakan chashka vesy taymer chasy salfetka stol samovar svyokla kapusta kartofel morkov luk chesnok pomidor ogurets solyony_ogurets goroshek ukrop griby yabloko limon yagody yaytso moloko smetana tvorog kvas maslo rast_maslo mayonez muka grechka sakhar sol perets lavr tomat_pasta myaso farsh kolbasa khleb myod varenye drozhzhi".split()


def pruefe(block, ids):
    f = []
    ist = [w["id"] for w in block]
    for i in SOLL:
        if i not in ist:
            f.append(f"Wort '{i}' fehlt")
    for i in ist:
        if i not in SOLL:
            f.append(f"Wort '{i}' steht nicht im Vertrag")
    if len(set(ist)) != len(ist):
        f.append("doppelte ids")
    for w in block:
        for k in ("ru", "de", "satz", "satz_de", "hinweis"):
            if not w.get(k):
                f.append(f"{w['id']}: '{k}' fehlt")
        if w["genus"] not in ("m", "f", "n", "pl"):
            f.append(f"{w['id']}: Genus '{w['genus']}'")
        if "́" not in w["ru"] and "ё" not in w["ru"] and sum(c in "аеёиоуыэюя" for c in w["ru"]) > 1:
            f.append(f"{w['id']}: Betonung fehlt in '{w['ru']}'")
    return f
