"""Wörterbuch: Formen aus der Polizeiwache (haus/politsiya.py). ' = Betonung hinter dem Vokal. Spalten: Form | Grundform | Deutsch | Angabe."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = """
закроется|закры'ться|es wird schließen, es schließt|Verb (v.), Futur er/sie/es
батареей|батаре'я|der Heizkörper|Nomen f, Instrumental Sg.
бланк|бланк|das Formular|Nomen m, Nominativ/Akkusativ Sg.
бланке|бланк|das Formular|Nomen m, Präpositiv Sg.
бориса|Бори'с|Boris|Name m, Genitiv/Akkusativ
борису|Бори'с|Boris|Name m, Dativ
бородой|борода'|der Bart|Nomen f, Instrumental Sg.
брал|брать|er nahm, hat genommen|Verb (uv.), Vergangenheit m
бумаг|бума'га|das Papier|Nomen f, Genitiv Pl.
бумагах|бума'га|das Papier|Nomen f, Präpositiv Pl.
бумаги|бума'га|das Papier, die Papiere|Nomen f, Nominativ/Akkusativ Pl.
вещами|вещь|die Sache|Nomen f, Instrumental Pl.
видел|ви'деть|er sah, hat gesehen|Verb (uv.), Vergangenheit m
видела|ви'деть|sie sah, hat gesehen|Verb (uv.), Vergangenheit f
видели|ви'деть|sie sahen; Sie haben gesehen|Verb (uv.), Vergangenheit Mehrzahl
волосами|во'лосы|die Haare|Nomen, Mehrzahl, Instrumental
вопросы|вопро'с|die Frage|Nomen m, Nominativ/Akkusativ Pl.
вора|вор|der Dieb|Nomen m, Genitiv/Akkusativ Sg.
вызвать|вы'звать|rufen, herbeirufen|Verb (v.), Infinitiv
выпил|вы'пить|er hat ausgetrunken|Verb (v.), Vergangenheit m
гм|гм|hm|Interjektion
дадим|дать|wir werden geben|Verb (v.), Futur wir
даст|дать|er/sie wird geben|Verb (v.), Futur er/sie
девушки|де'вушка|das Mädchen, die junge Frau|Nomen f, Genitiv Sg.
девушку|де'вушка|das Mädchen, die junge Frau|Nomen f, Akkusativ Sg.
дежурная|дежу'рный|diensthabend|Adjektiv f, Nominativ Sg.
дежурного|дежу'рный|der Diensthabende|Nomen (Adjektivform), Genitiv/Akkusativ Sg.
дежурным|дежу'рный|der Diensthabende|Nomen (Adjektivform), Instrumental Sg.
длинными|дли'нный|lang|Adjektiv, Instrumental Pl.
допросим|допроси'ть|wir werden befragen|Verb (v.), Futur wir
думал|ду'мать|er dachte|Verb (uv.), Vergangenheit m
елки|ёлка|die Tanne|Nomen f, Nominativ Pl.
жалюзи|жалюзи'|die Jalousie|Nomen, nur Mehrzahl, unveränderlich
задает|задава'ть|er/sie stellt (eine Frage)|Verb (uv.), Präsens er/sie
закроем|закры'ть|wir werden schließen|Verb (v.), Futur wir
записал|записа'ть|er hat notiert|Verb (v.), Vergangenheit m
записывает|запи'сывать|er/sie notiert|Verb (uv.), Präsens er/sie
заполните|запо'лнить|füllen Sie aus!|Verb (v.), Imperativ Sie
заявление|заявле'ние|die Anzeige, der Antrag|Nomen n, Nominativ/Akkusativ Sg.
заявлении|заявле'ние|die Anzeige, der Antrag|Nomen n, Präpositiv Sg.
зонты|зонт|der Regenschirm|Nomen m, Nominativ Pl.
зоя|Зо'я|Soja|Name f, Nominativ
иначе|ина'че|anders|Adverb
инспектора|инспе'ктор|der Inspektor|Nomen m, Genitiv/Akkusativ Sg.
кармане|карма'н|die Tasche (an der Kleidung)|Nomen m, Präpositiv Sg.
кепку|ке'пка|die Kappe|Nomen f, Akkusativ Sg.
китель|ки'тель|die Uniformjacke|Nomen m, Nominativ/Akkusativ Sg.
консульство|ко'нсульство|das Konsulat|Nomen n, Nominativ/Akkusativ Sg.
косичками|коси'чка|der kleine Zopf|Nomen f, Instrumental Pl.
косички|коси'чка|der kleine Zopf|Nomen f, Nominativ Pl.
кошелька|кошелёк|die Geldbörse|Nomen m, Genitiv Sg.
кошельке|кошелёк|die Geldbörse|Nomen m, Präpositiv Sg.
кошельку|кошелёк|die Geldbörse|Nomen m, Dativ Sg.
крадут|красть|sie stehlen, man stiehlt|Verb (uv.), Präsens sie
кража|кра'жа|der Diebstahl|Nomen f, Nominativ Sg.
краже|кра'жа|der Diebstahl|Nomen f, Dativ/Präpositiv Sg.
кулера|ку'лер|der Wasserspender|Nomen m, Genitiv Sg.
лупа|лу'па|die Lupe|Nomen f, Nominativ Sg.
лупу|лу'па|die Lupe|Nomen f, Akkusativ Sg.
лысого|лы'сый|glatzköpfig|Adjektiv m, Genitiv/Akkusativ Sg.
лысый|лы'сый|glatzköpfig, kahl|Adjektiv m, Nominativ Sg.
матрешки|матрёшка|die Matroschka|Nomen f, Genitiv Sg.; Nominativ Pl.
матрешку|матрёшка|die Matroschka|Nomen f, Akkusativ Sg.
мвд|МВД|Innenministerium (Abkürzung)|Nomen, unveränderlich
наполовину|наполови'ну|zur Hälfte|Adverb
находок|нахо'дка|der Fund|Nomen f, Genitiv Pl.
нины|Ни'на|Nina|Name f, Genitiv
объявления|объявле'ние|der Aushang|Nomen n, Nominativ/Akkusativ Pl.
оказывается|ока'зываться|es stellt sich heraus; entpuppt sich|Verb (uv.), Präsens er/sie/es
окошком|око'шко|das Schalterfenster|Nomen n, Instrumental Sg.
окошку|око'шко|das Schalterfenster|Nomen n, Dativ Sg.
опущены|опусти'ть|heruntergelassen|Kurzform (Partizip), Mehrzahl
отделение|отделе'ние|die Wache, die Abteilung|Nomen n, Nominativ/Akkusativ Sg.
очков|очки'|die Brille|Nomen, nur Mehrzahl, Genitiv
папки|па'пка|die Mappe|Nomen f, Genitiv Sg.; Nominativ Pl.
передаем|передава'ть|wir übergeben, wir leiten weiter|Verb (uv.), Präsens wir
переставил|переста'вить|er hat umgestellt|Verb (v.), Vergangenheit m
петровны|Петро'вна|Petrowna (Vatersname)|Name f, Genitiv
платке|плато'к|das Kopftuch|Nomen m, Präpositiv Sg.
поговорила|поговори'ть|sie hat gesprochen|Verb (v.), Vergangenheit f
подарить|подари'ть|schenken|Verb (v.), Infinitiv
подождала|подожда'ть|sie hat gewartet|Verb (v.), Vergangenheit f
позвоните|позвони'ть|rufen Sie an!|Verb (v.), Imperativ Sie
полиции|поли'ция|die Polizei|Nomen f, Genitiv/Dativ/Präpositiv Sg.
полиция|поли'ция|die Polizei|Nomen f, Nominativ Sg.
порядку|поря'док|die Reihenfolge, die Ordnung|Nomen m, Dativ Sg.
потерян|потеря'ть|ist verloren|Kurzform (Partizip), männlich
потерять|потеря'ть|verlieren|Verb (v.), Infinitiv
пресс|пресс|die Presse; hier: пресс для бумаг – Briefbeschwerer|Nomen m, Nominativ Sg.
преступник|престу'пник|der Täter|Nomen m, Nominativ Sg.
преступника|престу'пник|der Täter|Nomen m, Genitiv/Akkusativ Sg.
принесли|принести'|sie brachten, man hat gebracht|Verb (v.), Vergangenheit Mehrzahl
произошло|произойти'|es ist passiert|Verb (v.), Vergangenheit n
пропал|пропа'сть|er ist verschwunden|Verb (v.), Vergangenheit m
пропала|пропа'сть|sie ist verschwunden|Verb (v.), Vergangenheit f
пропало|пропа'сть|es ist verschwunden|Verb (v.), Vergangenheit n
пуговицами|пу'говица|der Knopf|Nomen f, Instrumental Pl.
район|райо'н|der Stadtteil|Nomen m, Nominativ/Akkusativ Sg.
расскажите|рассказа'ть|erzählen Sie!|Verb (v.), Imperativ Sie
русые|ру'сый|dunkelblond|Adjektiv, Nominativ Pl.
рф|РФ|Russische Föderation (Abkürzung)|Nomen, unveränderlich
рынок|ры'нок|der Markt|Nomen m, Akkusativ/Nominativ Sg.
свидетели|свиде'тель|der Zeuge|Nomen m, Nominativ Pl.
свидетель|свиде'тель|der Zeuge|Nomen m, Nominativ Sg.
серьезное|серьёзный|ernst|Adjektiv n, Nominativ Sg.
следователя|сле'дователь|der Ermittler|Nomen m, Genitiv/Akkusativ Sg.
смартфон|смартфо'н|das Smartphone|Nomen m, Nominativ/Akkusativ Sg.
справки|спра'вка|die Bescheinigung|Nomen f, Genitiv Sg.
справку|спра'вка|die Bescheinigung|Nomen f, Akkusativ Sg.
спрятать|спря'тать|verstecken|Verb (v.), Infinitiv
старушка|стару'шка|die alte Frau|Nomen f, Nominativ Sg.
старушкой|стару'шка|die alte Frau|Nomen f, Instrumental Sg.
талон-уведомление|тало'н-уведомле'ние|Bestätigung über die Anzeige (mit Nummer)|Nomen n, Nominativ/Akkusativ Sg.
тамары|Тама'ра|Tamara|Name f, Genitiv
терял|теря'ть|er verlor, hat verloren|Verb (uv.), Vergangenheit m
туристка|тури'стка|die Touristin|Nomen f, Nominativ Sg.
украл|укра'сть|er hat gestohlen|Verb (v.), Vergangenheit m
украли|укра'сть|man hat gestohlen|Verb (v.), Vergangenheit Mehrzahl
усами|усы'|der Schnurrbart|Nomen, Mehrzahl, Instrumental
усов|усы'|der Schnurrbart|Nomen, Mehrzahl, Genitiv
успокойтесь|успоко'иться|beruhigen Sie sich!|Verb (v.), Imperativ Sie
форма|фо'рма|die Uniform|Nomen f, Nominativ Sg.
фотографироваться|фотографи'роваться|sich fotografieren lassen|Verb (uv.), Infinitiv
фоторобот|фоторобо'т|das Phantombild|Nomen m, Nominativ/Akkusativ Sg.
фуражка|фура'жка|die Dienstmütze|Nomen f, Nominativ Sg.
хозяина|хозя'ин|der Besitzer|Nomen m, Genitiv/Akkusativ Sg.
четырех|четы'ре|vier|Zahlwort, Genitiv
чужие|чужо'й|fremd|Adjektiv, Nominativ Pl.
чьи|чей|wessen|Fragewort, Mehrzahl
шапок|ша'пка|die Mütze|Nomen f, Genitiv Pl.
школьника|шко'льник|der Schüler|Nomen m, Genitiv/Akkusativ Sg.
экстренные|э'кстренный|Notfall-, dringend|Adjektiv, Nominativ/Akkusativ Pl.
"""
EINTRAEGE = {z.split("|")[0]: tuple(_b(x) for x in z.split("|")[1:]) if "|" in z else None for z in _ROH.strip().split("\n")}
EINTRAEGE['горячего'] = tuple(_b(x) for x in ("горя'чий", 'heiß', 'Adjektiv, Genitiv Sg. m'))
EINTRAEGE['кусп'] = tuple(_b(x) for x in ('КУСП', 'das Register der Polizei für gemeldete Straftaten', 'Abkürzung'))
EINTRAEGE['преступником'] = tuple(_b(x) for x in ("престу'пник", 'der Täter', 'Nomen m, Instrumental Sg.'))
