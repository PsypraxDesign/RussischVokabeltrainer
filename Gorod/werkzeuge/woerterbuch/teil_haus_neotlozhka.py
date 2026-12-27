"""Wörterbuch: Formen aus der Notaufnahme (haus/neotlozhka.py). ' = Betonung hinter dem Vokal. Spalten: Form | Grundform | Deutsch | Angabe."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = """
аптечка|апте'чка|der Verbandskasten|Nomen f, Nominativ Sg.
аптечке|апте'чка|der Verbandskasten|Nomen f, Präpositiv Sg.
аптечки|апте'чка|der Verbandskasten|Nomen f, Genitiv Sg.
аптечку|апте'чка|der Verbandskasten|Nomen f, Akkusativ Sg.
березовая|берёзовый|Birken-|Adjektiv f, Nominativ Sg.
бинт|бинт|der Verband, die Binde|Nomen m, Nominativ/Akkusativ Sg.
боль|боль|der Schmerz|Nomen f, Nominativ/Akkusativ Sg.
больнице|больни'ца|das Krankenhaus|Nomen f, Präpositiv Sg.
бумажное|бума'жный|Papier-|Adjektiv n, Akkusativ Sg.
бумажные|бума'жный|Papier-|Adjektiv, Nominativ Pl.
везут|везти'|sie fahren (jemanden), man fährt|Verb (uv.), Präsens sie
викторовна|Ви'кторовна|Wiktorowna (Vatersname)|Name f, Nominativ
встретьте|встре'тить|empfangen Sie!|Verb (v.), Imperativ Sie
выбросьте|вы'бросить|werfen Sie weg!|Verb (v.), Imperativ Sie
вызвать|вы'звать|rufen, herbeirufen|Verb (v.), Infinitiv
вызовите|вы'звать|rufen Sie (herbei)!|Verb (v.), Imperativ Sie
гипс|гипс|der Gips|Nomen m, Nominativ/Akkusativ Sg.
го
головой|голова'|der Kopf|Nomen f, Instrumental Sg.
гуляет|гуля'ть|er/sie geht spazieren|Verb (uv.), Präsens er/sie
двигайте|дви'гать|bewegen Sie!|Verb (uv.), Imperativ Sie
двигайтесь|дви'гаться|bewegen Sie sich!|Verb (uv.), Imperativ Sie
двигать|дви'гать|bewegen|Verb (uv.), Infinitiv
девушки|де'вушка|das Mädchen, die junge Frau|Nomen f, Genitiv Sg.
дозатор|доза'тор|der Spender (für Seife)|Nomen m, Nominativ/Akkusativ Sg.
дозатора|доза'тор|der Spender|Nomen m, Genitiv Sg.
дышит|дыша'ть|er/sie atmet|Verb (uv.), Präsens er/sie
ела|есть|sie aß|Verb (uv.), Vergangenheit f
заполняет|заполня'ть|er/sie füllt aus|Verb (uv.), Präsens er/sie
земле|земля'|der Boden, die Erde|Nomen f, Präpositiv/Dativ Sg.
измерьте|изме'рить|messen Sie!|Verb (v.), Imperativ Sie
измеряет|измеря'ть|er/sie/es misst|Verb (uv.), Präsens er/sie/es
кадке|ка'дка|der Pflanzkübel|Nomen f, Präpositiv Sg.
капельница|ка'пельница|der Tropf|Nomen f, Nominativ Sg.
капельницу|ка'пельница|der Tropf|Nomen f, Akkusativ Sg.
кладите|класть|legen Sie!|Verb (uv.), Imperativ Sie
клубнику|клубни'ка|die Erdbeere(n)|Nomen f, Akkusativ Sg.
колена|коле'но|das Knie|Nomen n, Genitiv Sg.
колену|коле'но|das Knie|Nomen n, Dativ Sg.
комар|кома'р|die Mücke|Nomen m, Nominativ Sg.
костыли|косты'ль|die Krücke|Nomen m, Nominativ/Akkusativ Pl.
костыль|косты'ль|die Krücke|Nomen m, Nominativ Sg.
костылях|косты'ль|die Krücke|Nomen m, Präpositiv Pl.
красивее|краси'вый|schöner|Komparativ
кресле-коляске|кре'сло-коля'ска|der Rollstuhl|Nomen, Präpositiv Sg.
кресло-коляска|кре'сло-коля'ска|der Rollstuhl|Nomen n, Nominativ Sg.
кто-нибудь|кто'-нибудь|irgendjemand|Fürwort
кушетке|куше'тка|die Behandlungsliege|Nomen f, Präpositiv/Dativ Sg.
кушеткой|куше'тка|die Behandlungsliege|Nomen f, Instrumental Sg.
лед|лёд|das Eis|Nomen m, Nominativ/Akkusativ Sg.
лиза|Ли'за|Lisa|Name f, Nominativ
льдом|лёд|das Eis|Nomen m, Instrumental Sg.
маска|ма'ска|die Maske|Nomen f, Nominativ Sg.
маску|ма'ска|die Maske|Nomen f, Akkusativ Sg.
медсестра|медсестра'|die Krankenschwester|Nomen f, Nominativ Sg.
мигалка|мига'лка|das Blaulicht|Nomen f, Nominativ Sg.
мигалки|мига'лка|das Blaulicht|Nomen f, Nominativ Pl.
мойте|мыть|waschen Sie!|Verb (uv.), Imperativ Sie
музея|музе'й|das Museum|Nomen m, Genitiv Sg.
мчс|МЧС|Katastrophenschutzministerium (Abkürzung)|Nomen, unveränderlich
мышкой|мы'шка|die Achselhöhle (под мы'шкой – unter der Achsel)|Nomen f, Instrumental Sg.
набирает|набира'ть|er/sie wählt (eine Nummer)|Verb (uv.), Präsens er/sie
назовите|назва'ть|nennen Sie!|Verb (v.), Imperativ Sie
накладывают|накла'дывать|man legt an (Gips, Verband)|Verb (uv.), Präsens sie
наклейте|накле'ить|kleben Sie auf!|Verb (v.), Imperativ Sie
несут|нести'|sie tragen, man trägt|Verb (uv.), Präsens sie
ноге|нога'|das Bein|Nomen f, Dativ/Präpositiv Sg.
носилках|носи'лки|die Trage|Nomen, nur Mehrzahl, Präpositiv
носилки|носи'лки|die Trage|Nomen, nur Mehrzahl, Nominativ/Akkusativ
операцию|опера'ция|die Operation|Nomen f, Akkusativ Sg.
очков|очки'|die Brille|Nomen, nur Mehrzahl, Genitiv
палец|па'лец|der Finger|Nomen m, Nominativ/Akkusativ Sg.
пальцу|па'лец|der Finger|Nomen m, Dativ Sg.
пациент|пацие'нт|der Patient|Nomen m, Nominativ Sg.
пациента|пацие'нт|der Patient|Nomen m, Genitiv/Akkusativ Sg.
пластырь|пла'стырь|das Pflaster|Nomen m, Nominativ/Akkusativ Sg.
подождите|подожда'ть|warten Sie!|Verb (v.), Imperativ Sie
подоконником|подоко'нник|die Fensterbank|Nomen m, Instrumental Sg.
позвоните|позвони'ть|rufen Sie an!|Verb (v.), Imperativ Sie
покое|поко'й|приёмный поко'й – Notaufnahme|Nomen m, Präpositiv Sg.
помойте|помы'ть|waschen Sie!|Verb (v.), Imperativ Sie
помощи|по'мощь|die Hilfe|Nomen f, Genitiv/Dativ/Präpositiv Sg.
порезал|поре'зать|er hat sich geschnitten (in)|Verb (v.), Vergangenheit m
пострадавшего|пострада'вший|der Verletzte|Nomen (Partizip), Genitiv/Akkusativ Sg.
пострадавшему|пострада'вший|der Verletzte|Nomen (Partizip), Dativ Sg.
пострадавший|пострада'вший|der Verletzte|Nomen (Partizip), Nominativ Sg.
приемном|приёмный|Aufnahme- (приёмный поко'й)|Adjektiv m, Präpositiv Sg.
прикладывают|прикла'дывать|man legt auf|Verb (uv.), Präsens sie
принесите|принести'|bringen Sie!|Verb (v.), Imperativ Sie
пульс|пульс|der Puls|Nomen m, Nominativ/Akkusativ Sg.
пчел|пчела'|die Biene|Nomen f, Genitiv/Akkusativ Pl.
пчела|пчела'|die Biene|Nomen f, Nominativ Sg.
распухает|распуха'ть|er/sie/es schwillt an|Verb (uv.), Präsens er/sie/es
расскажи|рассказа'ть|erzähl!|Verb (v.), Imperativ du
расскажите|рассказа'ть|erzählen Sie!|Verb (v.), Imperativ Sie
рентген|рентге'н|das Röntgenbild, die Röntgenaufnahme|Nomen m, Nominativ/Akkusativ Sg.
села|сесть|sie setzte sich|Verb (v.), Vergangenheit f
скользкий|ско'льзкий|glatt, rutschig|Adjektiv m, Nominativ Sg.
скорая|ско'рый|schnell; ско'рая по'мощь – Rettungsdienst|Adjektiv f, Nominativ Sg.
скорой|ско'рый|ско'рая по'мощь – Rettungsdienst|Adjektiv f, Genitiv/Dativ/Präpositiv Sg.
скорую|ско'рый|ско'рая по'мощь – Rettungsdienst|Adjektiv f, Akkusativ Sg.
слезть|слезть|herunterklettern|Verb (v.), Infinitiv
сознании|созна'ние|das Bewusstsein|Nomen n, Präpositiv Sg.
спасения|спасе'ние|die Rettung|Nomen n, Genitiv Sg.
спрашивают|спра'шивать|sie fragen|Verb (uv.), Präsens sie
стетоскоп|стетоско'п|das Stethoskop|Nomen m, Nominativ/Akkusativ Sg.
стетоскопом|стетоско'п|das Stethoskop|Nomen m, Instrumental Sg.
стула|стул|der Stuhl|Nomen m, Genitiv Sg.
сфотографировать|сфотографи'ровать|fotografieren|Verb (v.), Infinitiv
сядет|сесть|er/sie wird sich setzen|Verb (v.), Futur er/sie
таблетки|табле'тка|die Tablette(n)|Nomen f, Nominativ Pl.; Genitiv Sg.
травмпункт|травмпу'нкт|die Unfallambulanz|Nomen m, Nominativ/Akkusativ Sg.
ударила|уда'рить|sie hat sich gestoßen, sie hat geschlagen|Verb (v.), Vergangenheit f
ужалил|ужа'лить|er hat gestochen|Verb (v.), Vergangenheit m
ужалила|ужа'лить|sie hat gestochen|Verb (v.), Vergangenheit f
укол|уко'л|die Spritze|Nomen m, Nominativ/Akkusativ Sg.
ушиб|ушиби'ть|er hat sich gestoßen|Verb (v.), Vergangenheit m
чистота|чистота'|die Sauberkeit|Nomen f, Nominativ Sg.
чистоте|чистота'|die Sauberkeit|Nomen f, Präpositiv Sg.
"""
EINTRAEGE = {z.split("|")[0]: tuple(_b(x) for x in z.split("|")[1:]) if "|" in z else None for z in _ROH.strip().split("\n")}
EINTRAEGE['неотложную'] = tuple(_b(x) for x in ("неотло'жный", "dringend (неотло'жная по'мощь = Bereitschaftsdienst)", 'Adjektiv, Akkusativ Sg. f'))
EINTRAEGE['шутку'] = tuple(_b(x) for x in ("шу'тка", "der Scherz (в шу'тку = im Scherz)", 'Nomen f, Akkusativ Sg.'))
