"""Wörterbuch: Formen aus Dostojewskis Viertel (haus/dostoevskiy.py). ' = Betonung hinter dem Vokal. Spalten: Form | Grundform | Deutsch | Angabe."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = """
адреса|а'дрес|die Adresse|Nomen m, Nominativ Pl. (адреса')
адресов|а'дрес|die Adresse|Nomen m, Genitiv Pl.
анной|А'нна|Anna|Name f, Instrumental
апреле|апре'ль|der April|Nomen m, Präpositiv
бедной|бе'дный|arm|Adjektiv f, Instrumental
бросил|бро'сить|aufgeben, werfen|Verb (vo.), Vergangenheit m
веревки|верёвка|die Leine|Nomen f, Genitiv Sg.
вывели|вы'вести|hinausführen|Verb (vo.), Vergangenheit Pl.
горела|горе'ть|brennen|Verb (uv.), Vergangenheit f
громкий|гро'мкий|laut|Adjektiv m, Nominativ
двора|двор|der Hof|Nomen m, Genitiv Sg.
достоевском|Достое'вский|Dostojewski|Name m, Präpositiv
дровах|дрова'|das Brennholz|Nomen Pl., Präpositiv
женой|жена'|die Ehefrau|Nomen f, Instrumental
женщине|же'нщина|die Frau|Nomen f, Dativ Sg.
записки|запи'ски|die Aufzeichnungen|Nomen f, Akkusativ Pl.
знакомится|знако'миться|kennenlernen|Verb (uv.), 3. Person Sg.
игрок|игро'к|der Spieler|Nomen m, Nominativ/Akkusativ Sg.
игрока|игро'к|der Spieler|Nomen m, Genitiv Sg.
казнь|казнь|die Hinrichtung|Nomen f, Akkusativ Sg.
каморка|камо'рка|die Kammer|Nomen f, Nominativ Sg.
каморке|камо'рка|die Kammer|Nomen f, Präpositiv Sg.
каморку|камо'рка|die Kammer|Nomen f, Akkusativ Sg.
канала|кана'л|der Kanal|Nomen m, Genitiv Sg.
каторге|ка'торга|die Zwangsarbeit|Nomen f, Präpositiv
каторги|ка'торга|die Zwangsarbeit|Nomen f, Genitiv
клюет|клева'ть|picken|Verb (uv.), 3. Person Sg.
кокушкин|Коку'шкин|Kokuschkin- (Brücke)|Name, Adjektiv m
колонке|коло'нка|die Wasserpumpe|Nomen f, Dativ Sg.
колонку|коло'нка|die Wasserpumpe|Nomen f, Akkusativ Sg.
короткие|коро'ткий|kurz|Adjektiv, Nominativ Pl.
матрена|Матрёна|Matrjona|Name f, Nominativ
мертвого|мёртвый|tot|Adjektiv, Genitiv Sg. n
мечтателе|мечта'тель|der Träumer|Nomen m, Präpositiv
мечтатель|мечта'тель|der Träumer|Nomen m, Nominativ
мечтателя|мечта'тель|der Träumer|Nomen m, Genitiv/Akkusativ
молодым|молодо'й|jung|Adjektiv, Instrumental Sg. m
навесом|наве'с|das Vordach|Nomen m, Instrumental
названия|назва'ние|der Name|Nomen n, Nominativ Pl.
наказания|наказа'ние|die Strafe|Nomen n, Genitiv Sg.
написать|написа'ть|schreiben (fertig)|Verb (vo.), Infinitiv
напишет|написа'ть|schreiben (fertig)|Verb (vo.), Zukunft 3. Sg.
настенька|На'стенька|Nastenka (Koseform von Anastasia)|Name f, Nominativ
настенькой|На'стенька|Nastenka|Name f, Instrumental
настеньку|На'стенька|Nastenka|Name f, Akkusativ
опасная|опа'сный|gefährlich|Adjektiv f, Nominativ
писателя|писа'тель|der Schriftsteller|Nomen m, Genitiv Sg.
по-новому|по-но'вому|auf neue Weise|Adverb
поднимайтесь|поднима'ться|hinaufgehen|Verb (uv.), Imperativ
подумает|поду'мать|kurz nachdenken|Verb (vo.), Zukunft 3. Sg.
подумал|поду'мать|kurz nachdenken|Verb (vo.), Vergangenheit m
подумать|поду'мать|nachdenken|Verb (vo.), Infinitiv
помогал|помога'ть|helfen|Verb (uv.), Vergangenheit m
помогала|помога'ть|helfen|Verb (uv.), Vergangenheit f
постоял|постоя'ть|eine Weile stehen|Verb (vo.), Vergangenheit m
преступления|преступле'ние|das Verbrechen|Nomen n, Genitiv Sg.
приговор|пригово'р|das Urteil|Nomen m, Akkusativ Sg.
приговорил|приговори'ть|verurteilen|Verb (vo.), Vergangenheit m
признайся|призна'ться|gestehen|Verb (vo.), Imperativ
признание|призна'ние|das Geständnis|Nomen n, Nominativ
прочитаете|прочита'ть|lesen (zu Ende)|Verb (vo.), Zukunft 2. Pl.
путешествием|путеше'ствие|die Reise|Nomen n, Instrumental
разговаривают|разгова'ривать|sich unterhalten|Verb (uv.), 3. Pl.
расскажет|рассказа'ть|erzählen|Verb (vo.), Zukunft 3. Sg.
рассказать|рассказа'ть|erzählen|Verb (vo.), Infinitiv
робкий|ро'бкий|schüchtern|Adjektiv m, Nominativ
свадьбой|сва'дьба|die Hochzeit|Nomen f, Instrumental
сенная|Сенна'я|Heu- (Heumarkt: Сенна'я пло'щадь)|Adjektiv f, Nominativ
сенную|Сенна'я|Heu- (Heumarkt)|Adjektiv f, Akkusativ
скрипят|скрипе'ть|knarren|Verb (uv.), 3. Pl.
следам|след|die Spur|Nomen m, Dativ Pl.
смерти|смерть|der Tod|Nomen f, Dativ
совершает|соверша'ть|begehen|Verb (uv.), 3. Sg.
соней|Со'ня|Sonja|Name f, Instrumental
станет|стать|werden|Verb (vo.), Zukunft 3. Sg.
стенографистка|стенографи'стка|die Stenografin|Nomen f, Nominativ
страшное|стра'шный|schrecklich|Adjektiv n, Akkusativ
счастье|сча'стье|das Glück|Nomen n, Nominativ
телега|теле'га|der Pferdewagen|Nomen f, Nominativ
телеге|теле'га|der Pferdewagen|Nomen f, Präpositiv
телеги|теле'га|der Pferdewagen|Nomen f, Genitiv
телегу|теле'га|der Pferdewagen|Nomen f, Akkusativ
тесно|те'сно|eng|Adverb
тесной|те'сный|eng|Adjektiv f, Präpositiv
торговка|торго'вка|die Marktfrau|Nomen f, Nominativ
точный|то'чный|genau|Adjektiv m, Nominativ
точных|то'чный|genau|Adjektiv, Genitiv Pl.
узники|у'зник|der Gefangene|Nomen m, Nominativ Pl.
улиц|у'лица|die Straße|Nomen f, Genitiv Pl.
улицам|у'лица|die Straße|Nomen f, Dativ Pl.
целует|целова'ть|küssen|Verb (uv.), 3. Sg.
читатели|чита'тель|der Leser|Nomen m, Nominativ Pl.
читатель|чита'тель|der Leser|Nomen m, Nominativ Sg.
шаги|шаг|der Schritt|Nomen m, Akkusativ Pl.
эшафот|эшафо'т|das Schafott|Nomen m, Nominativ
повести|по'весть|die Erzählung|Nomen f, Präpositiv Sg.
"""
EINTRAEGE = {z.split("|")[0]: tuple(_b(x) for x in z.split("|")[1:]) for z in _ROH.strip().split("\n")}
