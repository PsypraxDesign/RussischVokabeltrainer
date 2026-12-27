"""Wörterbuch, Seminarraum der Psychologischen Fakultät. Zeile: Form | Grundform | Deutsch | Angabe. ' nach dem Vokal = Betonung."""

_ROH = """
брэ|БРЭ|Große Russische Enzyklopädie|Abkürzung
вениаминович|Вениами'нович|Weniaminowitsch (Vatersname)|Vatersname
вики|Ви'ки|Wiki|Eigenname
включаем|включа'ть|einschalten|Verb, мы
доской|доска'|die Tafel|Nomen f, Instrumental
задавать|задава'ть|stellen (вопро'с: eine Frage)|Verb, Infinitiv
знание|зна'ние|das Wissen|Nomen n
капитонович|Капито'нович|Kapitonowitsch (Vatersname)|Vatersname
кругу|круг|der Kreis|Nomen m, Präpositiv
лови|лови'ть|fangen|Verb, Befehlsform du
малыш|малы'ш|das Kleinkind|Nomen m
материалами|материа'л|das Material|Nomen m, Instrumental Pl.
материалы|материа'л|das Material|Nomen m, Nominativ Pl.
мгпу|МГПУ|Moskauer Städtische Pädagogische Universität|Abkürzung
медведем|медве'дь|der Bär|Nomen m, Instrumental
мела|мел|die Kreide|Nomen m, Genitiv
мышлении|мышле'ние|das Denken|Nomen n, Präpositiv
налийте|нали'ть|eingießen|Verb, Befehlsform Sie
пирамидка|пирами'дка|die Stapelpyramide|Nomen f
пирамидку|пирами'дка|die Stapelpyramide|Nomen f, Akkusativ
полках|по'лка|das Regalbrett|Nomen f, Präpositiv Pl.
поэтапного|поэта'пный|etappenweise|Adjektiv n, Genitiv
презентация|презента'ция|die Präsentation|Nomen f
раскладывает|раскла'дывать|auslegen, sortieren|Verb, он/она'
речи|речь|die Sprache, das Sprechen|Nomen f, Genitiv/Präpositiv
самарканд|Самарка'нд|Samarkand|Ortsname
семинаром|семина'р|das Seminar|Nomen m, Instrumental
семинарская|семина'рская|der Seminarraum|Nomen f
середину|середи'на|die Mitte|Nomen f, Akkusativ
слайд|слайд|die Folie|Nomen m
счетах|счёты|der Rechenrahmen|Nomen Pl., Präpositiv
счеты|счёты|der Rechenrahmen|Nomen Pl.
таблицу|табли'ца|die Tabelle, Tafel|Nomen f, Akkusativ
теория|тео'рия|die Theorie|Nomen f
узбекистана|Узбекиста'н|Usbekistan|Ländername, Genitiv
умножения|умноже'ние|die Multiplikation|Nomen n, Genitiv
формирования|формирова'ние|die Ausbildung, Formung|Nomen n, Genitiv
чайника|ча'йник|die Teekanne|Nomen m, Genitiv
шерешевский|Шереше'вский|Schereschewski (Gedächtniskünstler)|Familienname
"""

EINTRAEGE = {}
for _z in _ROH.strip().splitlines():
    _f, _g, _d, _a = _z.split("|")
    EINTRAEGE[_f] = (_g.replace("'", "\u0301"), _d, _a)
