"""Wörterbuch: Formen aus den sprachgeprüften Texten (Russisches Museum u. a.). ' = Betonung hinter dem Vokal."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = """
айвазовский|Айвазо'вский|Aiwasowski (Maler)|Name m, Nominativ
ангелу|а'нгел|dem Engel|Nomen m, Dativ Sg.
английское|англи'йский|englisches|Adjektiv n, Nominativ Sg.
аудиогид|аудиоги'д|Audioguide|Nomen m, Nom./Akk. Sg.
баржа|ба'ржа|Lastkahn|Nomen f, Nominativ Sg.
баржу|ба'ржа|den Lastkahn|Nomen f, Akkusativ Sg.
берега|бе'рег|des Ufers|Nomen m, Genitiv Sg.
бурлаки|бурла'к|Treidler|Nomen m, Nominativ Pl.
буря|бу'ря|Sturm|Nomen f, Nominativ Sg.
вал|вал|Woge; Wall|Nomen m, Nom./Akk. Sg.
вариант|вариа'нт|Fassung, Variante|Nomen m, Nom./Akk. Sg.
васнецов|Васнецо'в|Wasnezow (Maler)|Name m, Nominativ
века|век|des Jahrhunderts|Nomen m, Genitiv Sg.
витязем|ви'тязь|dem Recken (unter dem Recken)|Nomen m, Instrumental Sg.
витязь|ви'тязь|Recke, Held|Nomen m, Nominativ Sg.
власы|власы'|Haare (altes Wort)|Nomen, Nominativ Pl.
волна|волна'|Welle|Nomen f, Nominativ Sg.
волну|волна'|die Welle|Nomen f, Akkusativ Sg.
волны|волна'|der Welle; Wellen|Nomen f, Genitiv Sg. / Nom. Pl.
ворон|во'рон|Rabe|Nomen m, Nominativ Sg.
держатся|держа'ться|sie halten sich (fest)|Verb, 3. Person Pl.
древний|дре'вний|alt, uralt|Adjektiv m, Nominativ Sg.
древняя|дре'вний|alte, uralte|Adjektiv f, Nominativ Sg.
златые|злато'й|goldene (altes Wort)|Adjektiv, Nominativ Pl.
илья|Илья'|Ilja|Name m, Nominativ
искусство|иску'сство|Kunst|Nomen n, Nom./Akk. Sg.
итальянское|италья'нский|italienische|Adjektiv n, Nominativ Sg.
карло|Ка'рло|Carlo|Name m, unveränderlich
катина|Ка'тин|Katjas|besitzanzeigendes Adjektiv f, Nominativ Sg.
коне|конь|Ross, Pferd (auf dem Ross)|Nomen m, Präpositiv Sg.
коню|конь|dem Ross|Nomen m, Dativ Sg.
копье|копьё|Lanze|Nomen n, Nom./Akk. Sg.
крылья|крыло'|Flügel|Nomen n, Nominativ Pl.
луна|луна'|Mond|Nomen f, Nominativ Sg.
малевича|Мале'вич|Malewitschs|Name m, Genitiv
михайловском|Миха'йловский|Michailowski- (im Palais)|Adjektiv m, Präpositiv Sg.
молнию|мо'лния|den Blitz|Nomen f, Akkusativ Sg.
мольберту|мольбе'рт|zur Staffelei|Nomen m, Dativ Sg.
надежда|наде'жда|Hoffnung|Nomen f, Nominativ Sg.
надежде|наде'жда|der Hoffnung (über die Hoffnung)|Nomen f, Präpositiv Sg.
наступает|наступа'ть|bricht an, beginnt|Verb, 3. Person Sg.
огромную|огро'мный|riesige|Adjektiv f, Akkusativ Sg.
одним|одни'|den einen|Pronomen, Dativ Pl.
поздний|по'здний|spät, später|Adjektiv m, Nominativ Sg.
полем|по'ле|Feld (über dem Feld)|Nomen n, Instrumental Sg.
помпея|Помпе'я|Pompeji|Name f, Nominativ
прошлого|про'шлый|vergangenen|Adjektiv, Genitiv Sg.
прямой|прямо'й|gerade, direkt|Adjektiv m, Nominativ Sg.
пятидесятом|пятидеся'тый|fünfzigsten|Ordnungszahl, Präpositiv Sg.
пятнадцатом|пятна'дцатый|fünfzehnten|Ordnungszahl, Präpositiv Sg.
распутье|распу'тье|Scheideweg|Nomen n, Nom./Präp. Sg.
репин|Ре'пин|Repin (Maler)|Name m, Nominativ
русское|ру'сский|russische|Adjektiv n, Nominativ Sg.
сказочный|ска'зочный|märchenhaft, Märchen-|Adjektiv m, Nominativ Sg.
слушайте|слу'шать|hören Sie (zu)|Verb, Imperativ
совершенно|соверше'нно|völlig|Adverb
современный|совреме'нный|modern, zeitgenössisch|Adjektiv m, Nominativ Sg.
солнцу|со'лнце|der Sonne, an die Sonne|Nomen n, Dativ Sg.
табурета|табуре'т|des Hockers|Nomen m, Genitiv Sg.
третьяковке|Третьяко'вка|Tretjakow-Galerie (in der)|Name f, Präpositiv
туча|ту'ча|dunkle Wolke|Nomen f, Nominativ Sg.
тяжелую|тяжёлый|schwere|Adjektiv f, Akkusativ Sg.
тянут|тяну'ть|sie ziehen|Verb, 3. Person Pl.
четырехсот|четы'реста|vierhundert|Zahlwort, Genitiv
велел|веле'ть|befahl|Verb, Vergangenheit m
прибыл|прибы'ть|ist angekommen|Verb, Vergangenheit m
подо|подо|unter (Form von под)|Präposition
волга|Во'лга|Wolga|Name f, Nominativ
восемнадцатого|восемна'дцатый|achtzehnten|Ordnungszahl, Genitiv Sg.
двухтысячном|двухты'сячный|zweitausendsten (im Jahr 2000)|Ordnungszahl, Präpositiv Sg.
гром|гром|Donner|Nomen m, Nom./Akk. Sg.
танк|танк|Panzer|Nomen m, Nom./Akk. Sg.
тимур|Тиму'р|Timur|Name m, Nominativ
"""

EINTRAEGE = {}
for _z in _ROH.strip().split("\n"):
    _k, _g, _d, _f = _z.split("|")
    EINTRAEGE[_k] = (_b(_g), _d, _f)
