"""Stufe „Verhör“ (Допро́с) am Kontrollposten – Daten für static/bausteine/dopros.js. Alles erfunden.

Schritte: sage (eine Wache redet) · frage (antworten; `merke` = Feld der Legende) · pruefe (Kreuzverhör: nur die
Antwort, die zur Legende passt, ist richtig – die anderen Werte sind Widersprüche).
"""


def a(ru, de, wert=None, echo=None):
    """richtige Antwort; wert: Kennung für die Legende, echo: Spruch der Wache darauf"""
    d = dict(ru=ru, de=de)
    if wert:
        d["wert"] = wert
    if echo:
        d["echo"] = dict(ru=echo[0], de=echo[1])
    return d


def f(ru, de, hinweis):
    return dict(ru=ru, de=de, hinweis=hinweis)


def sage(wer, ru, de):
    return dict(art="sage", wer=wer, ru=ru, de=de)


def frage(wer, ru, de, antworten, falsch, merke=None):
    d = dict(art="frage", wer=wer, ru=ru, de=de, antworten=antworten, falsch=falsch)
    if merke:
        d["merke"] = merke
    return d


def pruefe(wer, feld, ru, de, antworten, falsch=()):
    return dict(art="pruefe", wer=wer, feld=feld, ru=ru, de=de, antworten=antworten, falsch=list(falsch))


S, L = "serezha", "lida"

FELDER = [["name", "Name"], ["stadt", "Herkunft"], ["beruf", "Beruf"], ["alter", "Alter"], ["fahrt", "Anreise"], ["wann", "Ankunft"],
          ["mit", "Begleitung"], ["nacht", "Nachtlager"], ["kuda", "Ziel"], ["zachem", "Zweck"], ["komu", "Besuch bei"], ["srok", "Dauer"],
          ["parol", "Parole"], ["rucksack", "Rucksack"], ["tasche", "Jackentasche"]]

PERSON = [
    sage(S, "Стой! Начина́ется допро́с.", "Halt! Das Verhör beginnt."),
    frage(S, "Кто идёт?", "Wer da?",
          [a("Свои́!", "Gut Freund!", echo=("«Свои́» – э́то кто?", "„Gut Freund“ – wer soll das sein?")),
           a("Э́то я, аге́нт.", "Ich bin es, ein Agent.")],
          [f("Идёт снег.", "Es schneit.", "Das stimmt, aber gefragt ist кто (wer) – sag, wer du bist.")]),
    frage(L, "Как вас зову́т?", "Wie heißen Sie?",
          [a("Меня́ зову́т Пётр Огурцо́в.", "Ich heiße Pjotr Ogurzow.", "ogurcov", ("Огурцо́в? Как огуре́ц?", "Ogurzow? Wie die Gurke?")),
           a("Меня́ зову́т А́нна Пельме́нева.", "Ich heiße Anna Pelmenewa.", "pelmeneva", ("Вку́сная фами́лия.", "Ein leckerer Nachname.")),
           a("Меня́ зову́т Макси́м Борщёв.", "Ich heiße Maxim Borschtschow.", "borshchev", ("Борщёв… Подозри́тельно.", "Borschtschow … Verdächtig."))],
          [f("Я зову́т Пётр.", "Ich „man nennt“ Pjotr.", "меня́ – Akkusativ, denn зову́т (man nennt) wen? я → меня́.")], merke="name"),
    frage(S, "Отку́да вы?", "Woher kommen Sie?",
          [a("Я из Москвы́.", "Ich komme aus Moskau.", "moskva"), a("Я из Каза́ни.", "Ich komme aus Kasan.", "kazan"),
           a("Я из Со́чи.", "Ich komme aus Sotschi.", "sochi", ("Из Со́чи? Вам не хо́лодно?", "Aus Sotschi? Frieren Sie nicht?"))],
          [f("Я из Москва́.", "Ich komme aus „Moskau“ (falsche Form).", "из Москвы́ – Genitiv, denn из (aus) verlangt ihn: -а → -ы.")], merke="stadt"),
    frage(L, "Кто вы по профе́ссии?", "Was sind Sie von Beruf?",
          [a("Я по́вар.", "Ich bin Koch.", "povar", ("По́вар! Э́то ва́жно.", "Ein Koch! Das ist wichtig.")),
           a("Я фото́граф.", "Ich bin Fotograf.", "fotograf"), a("Я музыка́нт.", "Ich bin Musiker.", "muzykant", ("Без гармо́ни?", "Ohne Ziehharmonika?"))],
          [f("Я по́варом.", "Ich „als Koch“.", "по́вар – Nominativ, denn nach «я …» ohne Verb steht der erste Fall. по́варом erst bei «рабо́таю» (als was?).")], merke="beruf"),
    frage(S, "Ско́лько вам лет?", "Wie alt sind Sie?",
          [a("Мне два́дцать оди́н год.", "Ich bin einundzwanzig.", "21"), a("Мне три́дцать два го́да.", "Ich bin zweiunddreißig.", "32"),
           a("Мне со́рок пять лет.", "Ich bin fünfundvierzig.", "45")],
          [f("Мне три́дцать два лет.", "Ich bin zweiunddreißig (falsche Form).", "го́да – Genitiv Einzahl, denn nach 2, 3, 4 steht er. лет erst ab 5.")], merke="alter"),
]

REISE = [
    sage(L, "Я всё запи́сываю.", "Ich schreibe alles auf."),
    frage(L, "На чём вы прие́хали?", "Womit sind Sie angereist?",
          [a("Мы прие́хали на по́езде.", "Wir sind mit dem Zug gekommen.", "poezd"),
           a("Мы прилете́ли на самолёте.", "Wir sind mit dem Flugzeug gekommen.", "samolet"),
           a("Мы прие́хали на соба́ках.", "Wir sind mit dem Hundeschlitten gekommen.", "sobaki", ("А где же соба́ки?", "Und wo sind die Hunde?"))],
          [f("Мы прие́хали на по́езд.", "Wir sind „auf den Zug“ gekommen.", "на по́езде – Präpositiv, denn womit fährt man? Der Zug bekommt -е.")], merke="fahrt"),
    frage(S, "Когда́ вы прие́хали?", "Wann sind Sie angekommen?",
          [a("Сего́дня у́тром.", "Heute Morgen.", "utrom", ("У́тром? Здесь всегда́ ночь.", "Morgens? Hier ist immer Nacht.")),
           a("Вчера́ ве́чером.", "Gestern Abend.", "vecherom"), a("В пя́тницу.", "Am Freitag.", "pyatnica")],
          [f("В пя́тница.", "Am Freitag (falsche Form).", "в пя́тницу – Akkusativ, denn wann? Wochentag nach в: -а → -у.")], merke="wann"),
    frage(L, "С кем вы прие́хали?", "Mit wem sind Sie gekommen?",
          [a("С води́телем Ва́ней.", "Mit dem Fahrer Wanja.", "vanya"),
           a("С ба́бушкой.", "Mit der Oma.", "babushka", ("Где ба́бушка? В рюкзаке́?", "Wo ist die Oma? Im Rucksack?")),
           a("С соба́кой.", "Mit dem Hund.", "sobaka")],
          [f("С ба́бушка.", "Mit Oma (falsche Form).", "с ба́бушкой – Instrumental, denn с (mit) verlangt ihn: -а → -ой.")], merke="mit"),
    frage(S, "Где вы бу́дете спать?", "Wo werden Sie schlafen?",
          [a("На ло́дке.", "Auf dem Boot.", "lodka"), a("В гости́нице.", "Im Hotel.", "gostinica"),
           a("В сугро́бе.", "In der Schneewehe.", "sugrob", ("В сугро́бе? Ну, споко́йной но́чи!", "In der Schneewehe? Na dann, gute Nacht!"))],
          [f("В гости́ница.", "Im Hotel (falsche Form).", "в гости́нице – Präpositiv, denn wo? -а → -е.")], merke="nacht"),
]

AUFTRAG = [
    sage(S, "Тепе́рь – ва́ше зада́ние.", "Jetzt zu Ihrem Auftrag."),
    frage(S, "Куда́ вы идёте?", "Wohin gehen Sie?",
          [a("На подво́дную ло́дку.", "Zum U-Boot.", "lodka"), a("На прича́л.", "Zum Anleger.", "prichal")],
          [f("На подво́дной ло́дке.", "Auf dem U-Boot.", "на подво́дную ло́дку – Akkusativ, denn wohin? «на … ло́дке» heißt wo.")], merke="kuda"),
    frage(L, "Заче́м вы туда́ идёте?", "Wozu gehen Sie dorthin?",
          [a("Я несу́ реце́пт борща́.", "Ich bringe ein Borschtsch-Rezept.", "recept"),
           a("Я хочу́ снима́ть сия́ние.", "Ich will das Polarlicht fotografieren.", "siyanie"),
           a("Я бу́ду игра́ть на гармо́ни.", "Ich werde Ziehharmonika spielen.", "garmon", ("Гармо́нь на моро́зе? Ну-ну.", "Ziehharmonika im Frost? Soso."))],
          [f("Я несу́ реце́пт борщ.", "Ich bringe Rezept Borschtsch.", "реце́пт борща́ – Genitiv, denn wessen Rezept? борщ → борща́.")], merke="zachem"),
    frage(S, "К кому́ вы идёте?", "Zu wem gehen Sie?",
          [a("К ко́ку Бори́су.", "Zum Koch Boris.", "kok"), a("К капита́ну Моро́зову.", "Zu Kapitän Morosow.", "kapitan"),
           a("К коту́ Ми́чману.", "Zum Kater Mitschman.", "kot", ("Кот – ва́жный челове́к.", "Der Kater ist ein wichtiger Mann."))],
          [f("К капита́н Моро́зов.", "Zu Kapitän Morosow (falsche Form).", "к капита́ну Моро́зову – Dativ, denn к (zu) verlangt ihn.")], merke="komu"),
    frage(L, "Надо́лго?", "Für lange?",
          [a("На оди́н день.", "Für einen Tag.", "1"), a("На три дня.", "Für drei Tage.", "3"), a("На неде́лю.", "Für eine Woche.", "7")],
          [f("На три день.", "Für drei Tag.", "три дня – Genitiv Einzahl, denn nach 2, 3, 4 steht er.")], merke="srok"),
    frage(S, "Приду́майте паро́ль!", "Denken Sie sich eine Parole aus!",
          [a("Борщ горя́чий.", "Der Borschtsch ist heiß.", "borshch", ("Хоро́ший паро́ль.", "Eine gute Parole.")),
           a("Кот спит.", "Der Kater schläft.", "kot"), a("Снег бе́лый.", "Der Schnee ist weiß.", "sneg", ("Секре́тно!", "Streng geheim!"))],
          [f("Кот спят.", "Der Kater schlafen.", "спит – dritte Person Einzahl, denn кот ist einer. спят sind mehrere.")], merke="parol"),
]

GEPAECK = [
    sage(L, "А тепе́рь – рюкза́к.", "Und jetzt der Rucksack."),
    frage(L, "Что у вас в рюкзаке́?", "Was haben Sie im Rucksack?",
          [a("Там бутербро́ды.", "Da sind belegte Brote.", "buterbrody"), a("Там тёплые носки́.", "Da sind warme Socken.", "noski"),
           a("Там ба́нка варе́нья.", "Da ist ein Glas Marmelade.", "varenie", ("Прове́рим… с ча́ем.", "Das prüfen wir … zum Tee."))],
          [f("Там ба́нка варе́нье.", "Da ist Glas Marmelade.", "ба́нка варе́нья – Genitiv, denn ein Glas wovon? -е → -я.")], merke="rucksack"),
    frage(S, "Чей э́то рюкза́к?", "Wessen Rucksack ist das?",
          [a("Э́то мой рюкза́к.", "Das ist mein Rucksack."), a("Мой, и бо́льше ничей.", "Meiner, und niemandes sonst.")],
          [f("Э́то моя́ рюкза́к.", "Das ist „meine“ Rucksack.", "мой рюкза́к – Nominativ männlich, denn рюкза́к ist männlich: мой, nicht моя́.")]),
    frage(L, "А что у вас в карма́не?", "Und was haben Sie in der Tasche?",
          [a("Там ключ.", "Da ist ein Schlüssel.", "klyuch"), a("Там конфе́та.", "Da ist ein Bonbon.", "konfeta"),
           a("Там ры́бка для кота́.", "Da ist ein Fischlein für den Kater.", "rybka", ("Кот уже́ идёт сюда́.", "Der Kater kommt schon her."))],
          [f("Там ры́бка для кот.", "Da ist Fischlein für Kater.", "для кота́ – Genitiv, denn для (für) verlangt ihn.")], merke="tasche"),
    frage(S, "Мо́жно посмотре́ть?", "Darf man nachsehen?",
          [a("Да, коне́чно.", "Ja, natürlich."), a("Да, то́лько осторо́жно.", "Ja, aber vorsichtig.", echo=("Я всегда́ осторо́жен.", "Ich bin immer vorsichtig."))],
          [f("Да, я мо́жно.", "Ja, ich „darf man“.", "мо́жно steht ohne я, denn es heißt „man darf“. „Ich kann“ ist я могу́.")]),
]

KREUZ = [
    sage(S, "Внима́ние: перекрёстный допро́с!", "Achtung: Kreuzverhör!"),
    sage(L, "Сейча́с мы всё прове́рим.", "Jetzt prüfen wir alles."),
    pruefe(L, "name", "Повтори́те ва́шу фами́лию!", "Wiederholen Sie Ihren Nachnamen!",
           dict(ogurcov=a("Моя́ фами́лия Огурцо́в.", "Mein Nachname ist Ogurzow."), pelmeneva=a("Моя́ фами́лия Пельме́нева.", "Mein Nachname ist Pelmenewa."),
                borshchev=a("Моя́ фами́лия Борщёв.", "Mein Nachname ist Borschtschow."))),
    pruefe(S, "stadt", "Где вы живёте?", "Wo wohnen Sie?",
           dict(moskva=a("Я живу́ в Москве́.", "Ich wohne in Moskau."), kazan=a("Я живу́ в Каза́ни.", "Ich wohne in Kasan."), sochi=a("Я живу́ в Со́чи.", "Ich wohne in Sotschi.")),
           [f("Я живу́ в Москву́.", "Ich wohne „nach Moskau“.", "в Москве́ – Präpositiv, denn wo? «в Москву́» heißt wohin.")]),
    pruefe(L, "beruf", "Кем вы рабо́таете?", "Als was arbeiten Sie?",
           dict(povar=a("Я рабо́таю по́варом.", "Ich arbeite als Koch."), fotograf=a("Я рабо́таю фото́графом.", "Ich arbeite als Fotograf."),
                muzykant=a("Я рабо́таю музыка́нтом.", "Ich arbeite als Musiker.")),
           [f("Я рабо́таю по́вар.", "Ich arbeite Koch.", "по́варом – Instrumental, denn рабо́тать кем? (als was arbeiten).")]),
    pruefe(S, "fahrt", "Зна́чит, вы прилете́ли на самолёте?", "Sie sind also mit dem Flugzeug gekommen?",
           dict(poezd=a("Нет, мы прие́хали на по́езде.", "Nein, wir sind mit dem Zug gekommen."), samolet=a("Да, мы прилете́ли на самолёте.", "Ja, wir sind mit dem Flugzeug gekommen."),
                sobaki=a("Нет, мы прие́хали на соба́ках.", "Nein, wir sind mit dem Hundeschlitten gekommen."))),
    pruefe(L, "mit", "Кто был с ва́ми в доро́ге?", "Wer war unterwegs bei Ihnen?",
           dict(vanya=a("Со мной был води́тель Ва́ня.", "Bei mir war der Fahrer Wanja."), babushka=a("Со мной была́ ба́бушка.", "Bei mir war die Oma."),
                sobaka=a("Со мной была́ соба́ка.", "Bei mir war der Hund.")),
           [f("Со мной был ба́бушка.", "Bei mir „war er“ die Oma.", "была́ – weibliche Form, denn ба́бушка ist weiblich. был ist männlich.")]),
    pruefe(S, "komu", "А кто вас ждёт?", "Und wer erwartet Sie?",
           dict(kok=a("Меня́ ждёт кок Бори́с.", "Mich erwartet der Koch Boris."), kapitan=a("Меня́ ждёт капита́н Моро́зов.", "Mich erwartet Kapitän Morosow."),
                kot=a("Меня́ ждёт кот Ми́чман.", "Mich erwartet der Kater Mitschman.")),
           [f("Меня́ ждёт ко́ка Бори́са.", "Mich erwartet „den Koch Boris“.", "кок Бори́с – Nominativ, denn wer wartet? Er ist das Subjekt.")]),
    pruefe(L, "srok", "Когда́ вы пойдёте наза́д?", "Wann gehen Sie zurück?",
           {"1": a("Че́рез оди́н день.", "In einem Tag."), "3": a("Че́рез три дня.", "In drei Tagen."), "7": a("Че́рез неде́лю.", "In einer Woche.")},
           [f("Че́рез неде́ля.", "In Woche (falsche Form).", "че́рез неде́лю – Akkusativ, denn че́рез verlangt ihn: -я → -ю.")]),
    pruefe(S, "parol", "Паро́ль! Бы́стро!", "Die Parole! Schnell!",
           dict(borshch=a("Борщ горя́чий.", "Der Borschtsch ist heiß."), kot=a("Кот спит.", "Der Kater schläft."), sneg=a("Снег бе́лый.", "Der Schnee ist weiß."))),
]

DOPROS = dict(
    titel="Допро́с", titel_de="Verhör", text="Zwei Wachen wollen alles über dich wissen. In deiner Geheimakte steht, wer du heute bist.", knopf=dict(ru="Я гото́в!", de="Ich bin bereit!"),
    wachen=dict(serezha=dict(name="Часово́й Серёжа", stimme="maennlich", figur="chasovoy"), lida=dict(name="Сержа́нт Ли́да", stimme="weiblich", figur="lida")),
    ort=dict(x=4.9, z=-3.4, auf=dict(x=4.9, y=1.3, z=-6.5)), blick_auf=dict(x=4.9, z=-2.6, auf=dict(x=5.3, y=1.9, z=-6.0)),      # am Ende geht der Schlagbaum auf
    felder=FELDER,
    abschnitte=[dict(ru="Кто вы?", de="Person", schritte=PERSON), dict(ru="Доро́га", de="Reise", schritte=REISE), dict(ru="Зада́ние", de="Auftrag", schritte=AUFTRAG),
                dict(ru="Бага́ж", de="Gepäck", schritte=GEPAECK), dict(ru="Перекрёстный допро́с", de="Kreuzverhör", schritte=KREUZ)],
    wiederhole=dict(ru="Как? Повтори́те, пожа́луйста!", de="Wie bitte? Wiederholen Sie das bitte!"),     # Antwort passt nicht zur Akte, beim ersten Fragen
    widerspruch=dict(serezha=dict(ru="Стоп! Э́то не схо́дится.", de="Halt! Das passt nicht zusammen."), lida=dict(ru="Стоп! Ра́ньше вы говори́ли друго́е.", de="Halt! Vorhin haben Sie etwas anderes gesagt.")),
    ruhe=dict(ru="Споко́йно! Вот вам горя́чий чай.", de="Ganz ruhig! Hier ist heißer Tee für Sie."),
    ende=[dict(wer="serezha", ru="Всё в поря́дке.", de="Alles in Ordnung."), dict(wer="lida", ru="Ла́дно. Печа́ть я поста́влю.", de="Na gut. Den Stempel setze ich."),
          dict(wer="serezha", auf=True, ru="Шлагба́ум откры́т. Проходи́те!", de="Die Schranke ist offen. Gehen Sie durch!")],
    stempel=dict(ru="ПРОВЕ́РЕНО", de="geprüft"),
    ziele=[dict(modul="prichal", ru="Пешко́м на прича́л", de="zu Fuß zum Anleger", satz="Я иду́ на прича́л.", satz_de="Ich gehe zum Anleger."),
           dict(modul="podlodka", ru="Пешко́м на подво́дную ло́дку", de="zu Fuß zum U-Boot", satz="Я иду́ на подво́дную ло́дку.", satz_de="Ich gehe zum U-Boot.")],
)
