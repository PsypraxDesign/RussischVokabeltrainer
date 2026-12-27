"""Stufe „Fahrt nach St. Petersburg“ (poezdka) im Zug – Inhalt. Eingebunden von werkzeuge/poezd_inhalt.py.
Baustein: static/bausteine/poezdka.js; Raum: aktion('poezdka', …) in module/poezd/raum3d.js. Belege: werkzeuge/petersburg/quellen.md
(Abschnitt „Bahnfahrt“). Keine Zugnummern; alle Mitreisenden sind erfunden.

Szene: (art, wer, ru, de, extra)  art: sage | frage | ankunft;  wer: erzaehler | provodnitsa | sosed | durchsage
extra: ort (Standplatz im Zug), licht (abend|nacht|morgen|tag), halt (Stationsname am Bahnsteig, '' = Zug fährt), antworten."""


def a(ru, de, ok=False, h=None):
    d = dict(ru=ru, de=de, ok=ok)
    if h:
        d["hinweis"] = h
    return d


def s(wer, ru, de, **kw):
    return dict(art="sage", wer=wer, ru=ru, de=de, **kw)


def f(wer, ru, de, *antworten, **kw):
    return dict(art="frage", wer=wer, ru=ru, de=de, antworten=list(antworten), **kw)


def an(wer, ru, de, **kw):
    return dict(art="ankunft", wer=wer, ru=ru, de=de, **kw)


NACHT_HIN = [
    s("erzaehler", "Ве́чер. Ваш по́езд идёт из Москвы́ в Санкт-Петербу́рг.", "Abend. Ihr Zug fährt von Moskau nach Sankt Petersburg.",
      ort="tambur", licht="abend", halt="moskva"),
    f("provodnitsa", "До́брый ве́чер! Ваш биле́т и па́спорт, пожа́луйста.", "Guten Abend! Ihre Fahrkarte und Ihren Pass bitte.",
      a("Вот мой биле́т и па́спорт.", "Hier sind meine Fahrkarte und mein Pass.", True),
      a("Вот моего́ биле́та и па́спорта.", "Hier meiner Fahrkarte und meines Passes.", False,
        "Nominativ, denn nach вот steht das Ding, das man zeigt: мой биле́т, nicht моего́ биле́та (das ist Genitiv)."),
      a("Ско́лько сто́ит чай?", "Was kostet der Tee?", False, "Die Schaffnerin will zuerst Fahrkarte und Pass sehen: Вот мой биле́т.")),
    s("provodnitsa", "Спаси́бо. Ва́ше купе́ – второ́е. Проходи́те!", "Danke. Ihr Abteil ist das zweite. Gehen Sie durch!", ort="gang"),
    s("durchsage", "По́езд отправля́ется. Провожа́ющие, вы́йдите из ваго́на!", "Der Zug fährt ab. Begleitpersonen, verlassen Sie den Wagen!",
      halt="moskva"),
    s("erzaehler", "Но́чью по́езд е́дет че́рез Тверь и Болого́е.", "In der Nacht fährt der Zug über Twer und Bologoje.",
      ort="abteil", licht="nacht", halt=""),
    f("sosed", "Вы то́же е́дете в Петербу́рг?", "Fahren Sie auch nach Petersburg?",
      a("Да, я е́ду в Петербу́рг.", "Ja, ich fahre nach Petersburg.", True),
      a("Да, я е́ду в Петербу́рге.", "Ja, ich fahre in Petersburg.", False,
        "Akkusativ, denn wohin? в Петербу́рг (ohne Endung). в Петербу́рге ist Präpositiv und heißt: wo."),
      a("Да, я е́ду из Петербу́рга.", "Ja, ich fahre aus Petersburg.", False,
        "Genitiv nach из heißt woher. Gefragt ist wohin: в Петербу́рг.")),
    s("sosed", "Я е́ду из Москвы́ в Петербу́рг, к сестре́.", "Ich fahre von Moskau nach Petersburg, zu meiner Schwester."),
    f("provodnitsa", "Чай? Чёрный и́ли зелёный?", "Tee? Schwarzen oder grünen?",
      a("Чёрный, пожа́луйста.", "Schwarzen bitte.", True),
      a("Зелёный, пожа́луйста.", "Grünen bitte.", True),
      a("Чёрная, пожа́луйста.", "Die schwarze bitte.", False,
        "чай ist männlich, darum die männliche Endung -ый: чёрный чай. чёрная wäre weiblich."), ort="abteil"),
    s("durchsage", "Ста́нция Тверь. Стоя́нка две мину́ты.", "Station Twer. Aufenthalt zwei Minuten.", halt="tver"),
    f("sosed", "Кака́я э́то ста́нция?", "Welche Station ist das?",
      a("Э́то Тверь.", "Das ist Twer.", True),
      a("Э́то Болого́е.", "Das ist Bologoje.", False, "Lies das Schild am Bahnsteig: ТВЕРЬ. Болого́е kommt erst später."),
      a("Э́то в Твери́.", "Das ist in Twer.", False, "Nominativ, denn э́то nennt das Ding selbst: Э́то Тверь. в Твери́ heißt „in Twer“.")),
    s("erzaehler", "Мы прое́хали Тверь и е́дем да́льше.", "Wir sind an Twer vorbei und fahren weiter.", halt=""),
    s("durchsage", "Ста́нция Болого́е. Стоя́нка две мину́ты.", "Station Bologoje. Aufenthalt zwei Minuten.", halt="bologoe"),
    f("provodnitsa", "Вы хоти́те вы́йти на платфо́рму?", "Möchten Sie auf den Bahnsteig aussteigen?",
      a("Нет, спаси́бо. Стоя́нка о́чень коро́ткая.", "Nein, danke. Der Aufenthalt ist sehr kurz.", True),
      a("Да, на мину́ту.", "Ja, für eine Minute.", True),
      a("Нет, я вы́йду в Болого́м за́втра ве́чером из до́ма.", "Nein, ich steige morgen Abend von zu Hause in Bologoje aus.", False,
        "Der Satz passt nicht zur Frage. Kurz genügt: Нет, спаси́бо."), ort="tambur"),
    s("provodnitsa", "До́брое у́тро! Встава́йте, мы подъезжа́ем к Петербу́ргу.", "Guten Morgen! Stehen Sie auf, wir nähern uns Petersburg.",
      ort="abteil", licht="morgen", halt=""),
    f("provodnitsa", "Сда́йте, пожа́луйста, бельё.", "Geben Sie bitte die Bettwäsche ab.",
      a("Вот бельё, пожа́луйста.", "Hier ist die Bettwäsche, bitte.", True),
      a("Да́йте, пожа́луйста, бельё.", "Geben Sie mir bitte Bettwäsche.", False,
        "да́йте heißt „geben Sie (mir)“, сда́йте „geben Sie ab“. Morgens gibt man die Wäsche ab."),
      a("Вот бельём.", "Hier mit der Wäsche.", False, "Nominativ nach вот: бельё. бельём ist Instrumental.")),
    f("provodnitsa", "Мы прие́дем че́рез полчаса́.", "Wir kommen in einer halben Stunde an.",
      a("Хорошо́, я гото́в.", "Gut, ich bin bereit.", True),
      a("Хорошо́, полчаса́ наза́д.", "Gut, vor einer halben Stunde.", False,
        "че́рез полчаса́ = in einer halben Stunde (Zukunft); наза́д hieße „vor“ (Vergangenheit)."),
      a("Как жаль, мы уже́ прие́хали.", "Wie schade, wir sind schon da.", False,
        "прие́дем ist Zukunft (wir werden ankommen), прие́хали Vergangenheit. Wir sind noch unterwegs.")),
    an("durchsage", "Наш по́езд при́был на Моско́вский вокза́л в Санкт-Петербу́рге.",
       "Unser Zug ist am Moskauer Bahnhof in Sankt Petersburg angekommen.", ort="tambur", licht="tag", halt="spb"),
]

TAG_HIN = [
    s("erzaehler", "У́тро. Дневно́й по́езд идёт из Москвы́ в Санкт-Петербу́рг.", "Morgen. Der Tageszug fährt von Moskau nach Sankt Petersburg.",
      ort="sitz", licht="tag", halt="moskva"),
    f("provodnitsa", "Здра́вствуйте! Ваш биле́т, пожа́луйста.", "Guten Tag! Ihre Fahrkarte bitte.",
      a("Вот мой биле́т.", "Hier ist meine Fahrkarte.", True),
      a("Вот моя́ биле́т.", "Hier ist meine (weiblich) Fahrkarte.", False, "биле́т ist männlich, darum мой. моя́ passt zu weiblichen Wörtern."),
      a("Где мой ваго́н?", "Wo ist mein Wagen?", False, "Sie sitzen schon im Wagen. Jetzt wird die Fahrkarte kontrolliert.")),
    s("durchsage", "По́езд отправля́ется. Счастли́вого пути́!", "Der Zug fährt ab. Gute Reise!", halt=""),
    f("sosed", "Ско́лько вре́мени е́хать до Петербу́рга?", "Wie lange fährt man bis Petersburg?",
      a("О́коло четырёх часо́в.", "Etwa vier Stunden.", True),
      a("О́коло четы́ре часа́.", "Etwa vier Stunden (falsche Form).", False,
        "Genitiv nach о́коло: о́коло четырёх часо́в, nicht четы́ре часа́."),
      a("В четы́ре часа́.", "Um vier Uhr.", False, "в четы́ре часа́ ist ein Zeitpunkt (um vier). Gefragt ist die Dauer: о́коло четырёх часо́в.")),
    f("provodnitsa", "Что вы бу́дете пить: чай и́ли ко́фе?", "Was möchten Sie trinken: Tee oder Kaffee?",
      a("Чай, пожа́луйста.", "Tee bitte.", True),
      a("Ко́фе, пожа́луйста.", "Kaffee bitte.", True),
      a("Нет ча́я.", "Es gibt keinen Tee.", False, "Genitiv nach нет: нет ча́я heißt „es gibt keinen Tee“. Gefragt ist, was Sie trinken möchten: Чай, пожа́луйста.")),
    s("durchsage", "Ста́нция Тверь. Тверь стои́т на Во́лге.", "Station Twer. Twer liegt an der Wolga.", halt="tver"),
    f("sosed", "Вы здесь выхо́дите?", "Steigen Sie hier aus?",
      a("Нет, я е́ду в Петербу́рг.", "Nein, ich fahre nach Petersburg.", True),
      a("Нет, я выхожу́ в Петербу́рг.", "Nein, ich steige nach Petersburg aus.", False,
        "Präpositiv, denn wo steigen Sie aus? в Петербу́рге. в Петербу́рг (Akkusativ) heißt „nach“."),
      a("Да, э́то Петербу́рг.", "Ja, das ist Petersburg.", False, "Am Schild steht ТВЕРЬ, nicht Petersburg.")),
    s("erzaehler", "По́езд проезжа́ет Вы́шний Волочёк и лес.", "Der Zug fährt an Wyschni Wolotschok und am Wald vorbei.", halt=""),
    s("durchsage", "Ста́нция Болого́е. Э́то приме́рно полови́на пути́.", "Station Bologoje. Das ist etwa die Hälfte der Strecke.", halt="bologoe"),
    s("sosed", "Мы прое́хали полови́ну пути́!", "Wir haben die Hälfte des Weges geschafft!"),
    s("erzaehler", "По́езд идёт че́рез Окуло́вку и Чу́дово.", "Der Zug fährt über Okulowka und Tschudowo.", halt=""),
    f("durchsage", "Уважа́емые пассажи́ры! Мы подъезжа́ем к Санкт-Петербу́ргу. Не забыва́йте свои́ ве́щи!",
      "Sehr geehrte Fahrgäste! Wir nähern uns Sankt Petersburg. Vergessen Sie Ihr Gepäck nicht!",
      a("Мой рюкза́к здесь.", "Mein Rucksack ist hier.", True),
      a("Моя́ рюкза́к здесь.", "Meine (weiblich) Rucksack ist hier.", False, "рюкза́к ist männlich: мой рюкза́к."),
      a("Я забы́л прие́хать.", "Ich habe vergessen anzukommen.", False, "Das passt nicht. Man kontrolliert das Gepäck: Мой рюкза́к здесь.")),
    an("durchsage", "Наш по́езд при́был на Моско́вский вокза́л в Санкт-Петербу́рге.",
       "Unser Zug ist am Moskauer Bahnhof in Sankt Petersburg angekommen.", halt="spb"),
]

NACHT_ZURUECK = [
    s("erzaehler", "Но́чь. Вы е́дете обра́тно из Петербу́рга в Москву́.", "Nacht. Sie fahren zurück von Petersburg nach Moskau.",
      ort="abteil", licht="nacht", halt="spb"),
    s("durchsage", "По́езд отправля́ется. Счастли́вого пути́!", "Der Zug fährt ab. Gute Reise!", halt=""),
    f("sosed", "Вам понра́вился Петербу́рг?", "Hat Ihnen Petersburg gefallen?",
      a("Да, о́чень понра́вился.", "Ja, sehr.", True),
      a("Да, о́чень понра́вилась.", "Ja, sehr (weiblich).", False, "Петербу́рг ist männlich, darum понра́вился ohne -а."),
      a("Да, я понра́вился Петербу́ргу.", "Ja, ich habe Petersburg gefallen.", False,
        "Nominativ ist das, was gefällt: Мне понра́вился Петербу́рг. Die Person steht im Dativ.")),
    s("durchsage", "Ста́нция Болого́е. Стоя́нка две мину́ты.", "Station Bologoje. Aufenthalt zwei Minuten.", halt="bologoe"),
    s("erzaehler", "Мы прое́хали Болого́е и Тверь.", "Wir sind an Bologoje und Twer vorbei.", halt=""),
    s("provodnitsa", "До́брое у́тро! Сда́йте бельё, мы ско́ро прие́дем в Москву́.", "Guten Morgen! Geben Sie die Bettwäsche ab, wir kommen bald in Moskau an.",
      licht="morgen"),
    an("durchsage", "Наш по́езд при́был на Ленингра́дский вокза́л в Москве́.",
       "Unser Zug ist am Leningrader Bahnhof in Moskau angekommen.", ort="tambur", licht="tag", halt="moskva"),
]

TAG_ZURUECK = [
    s("erzaehler", "Вы е́дете из Петербу́рга в Москву́.", "Sie fahren von Petersburg nach Moskau.", ort="sitz", licht="tag", halt="spb"),
    s("durchsage", "По́езд отправля́ется.", "Der Zug fährt ab.", halt=""),
    s("durchsage", "Ста́нция Болого́е.", "Station Bologoje.", halt="bologoe"),
    f("sosed", "А тепе́рь мы е́дем че́рез Тверь?", "Und jetzt fahren wir über Twer?",
      a("Да, че́рез Тверь в Москву́.", "Ja, über Twer nach Moskau.", True),
      a("Да, че́рез Твери́.", "Ja, über Twer (falsche Form).", False,
        "Akkusativ nach че́рез: че́рез Тверь. твери́ wäre Genitiv oder Dativ."),
      a("Нет, мы идём пешко́м.", "Nein, wir gehen zu Fuß.", False, "Sie sitzen im Zug: мы е́дем.")),
    s("durchsage", "Ста́нция Тверь.", "Station Twer.", halt="tver"),
    an("durchsage", "Наш по́езд при́был на Ленингра́дский вокза́л в Москве́.",
       "Unser Zug ist am Leningrader Bahnhof in Moskau angekommen.", halt="moskva"),
]

# „Geheime Mission“: mit der «А́рктика» nach Murmansk (nur hin; Halte: werkzeuge/petersburg/quellen.md). Der Sonderausweis ist ein erfundenes Spiel-Requisit.
ARKTIKA = [
    s("erzaehler", "Но́вое зада́ние! Ваш по́езд «А́рктика» идёт в Му́рманск.", "Ein neuer Auftrag! Ihr Zug „Arktika“ fährt nach Murmansk.",
      ort="tambur", licht="abend", halt="moskva"),
    f("provodnitsa", "Ваш биле́т, пожа́луйста.", "Ihre Fahrkarte bitte.",
      a("Вот мой биле́т.", "Hier ist meine Fahrkarte.", True),
      a("Вот моего́ биле́та.", "Hier meiner Fahrkarte.", False,
        "Nominativ, denn nach вот steht das Ding, das man zeigt: мой биле́т. моего́ биле́та ist Genitiv."),
      a("У меня́ нет вре́мени.", "Ich habe keine Zeit.", False, "Die Schaffnerin will die Fahrkarte sehen: Вот мой биле́т.")),
    s("agent", "Вот конве́рт. В нём ваш осо́бый про́пуск. Береги́те его́!", "Hier ist ein Umschlag. Darin ist Ihr Sonder-Passierschein. Passen Sie gut auf ihn auf!",
      ort="abteil", licht="nacht", halt=""),
    s("sosed", "Е́хать бу́дем до́лго: о́коло тридцати́ пяти́ часо́в.", "Wir werden lange fahren: ungefähr fünfunddreißig Stunden."),
    f("sosed", "Куда́ вы е́дете?", "Wohin fahren Sie?",
      a("Я е́ду в Му́рманск.", "Ich fahre nach Murmansk.", True),
      a("Я е́ду в Му́рманске.", "Ich fahre in Murmansk.", False, "Akkusativ, denn wohin? в Му́рманск (ohne Endung). в Му́рманске ist Präpositiv und heißt: wo."),
      a("Я е́ду из Му́рманска.", "Ich fahre aus Murmansk.", False, "Genitiv nach из heißt woher. Gefragt ist wohin: в Му́рманск.")),
    s("durchsage", "Ста́нция Петрозаво́дск. Стоя́нка три́дцать мину́т.", "Station Petrosawodsk. Aufenthalt dreißig Minuten.", licht="morgen", halt="petrozavodsk"),
    s("erzaehler", "Мы е́дем да́льше. За окно́м зи́мний лес и снег.", "Wir fahren weiter. Draußen sind Winterwald und Schnee.", licht="tag", halt=""),
    s("provodnitsa", "Внима́ние! Мы пересека́ем Поля́рный круг.", "Achtung! Wir überqueren den Polarkreis."),
    s("sosed", "Здесь уже́ поля́рная ночь. Со́лнца почти́ нет.", "Hier ist schon Polarnacht. Von der Sonne ist fast nichts zu sehen.", licht="polar"),
    f("sosed", "Что э́то на не́бе?", "Was ist das am Himmel?",
      a("Э́то поля́рное сия́ние.", "Das ist Polarlicht.", True),
      a("Э́то со́лнце.", "Das ist die Sonne.", False, "Es ist Polarnacht: Die Sonne ist nicht zu sehen. Die bunten Bänder sind сия́ние."),
      a("Э́то фона́рь.", "Das ist eine Laterne.", False, "Eine Laterne steht am Bahnsteig. Am Himmel leuchtet поля́рное сия́ние.")),
    an("durchsage", "Наш по́езд при́был в Му́рманск. На вокза́ле вас ждёт води́тель Ва́ня.",
       "Unser Zug ist in Murmansk angekommen. Am Bahnhof wartet Fahrer Wanja auf Sie.", halt="murmansk"),
]

POEZDKA = dict(
    titel="Куда́ вы е́дете?", titel_de="Wohin fahren Sie?",
    text="Ein Nachtzug mit Abteil oder ein Tageszug mit Sitzplatz: Beide fahren über Twer und Bologoje.",
    zuege=[
        dict(id="nacht", ru="Ночно́й по́езд", de="Nachtzug, Schlafwagen im Kupé", icon="🌙", wagen=7, hin=NACHT_HIN, zurueck=NACHT_ZURUECK),
        dict(id="tag", ru="Дневно́й по́езд", de="Tageszug, Sitzwagen", icon="☀️", wagen=9, hin=TAG_HIN, zurueck=TAG_ZURUECK),
        dict(id="arktika", ru="Секре́тное зада́ние: Му́рманск", de="Geheimauftrag: mit der „Arktika“ in die Polarnacht", icon="❄️", wagen=7, hin=ARKTIKA, winter=True,
             halte=["moskva", "petrozavodsk", "murmansk"],
             ziel=dict(modul="kpp", stufe="avto", ru="К маши́не", de="Zum Geländewagen", satz="Я иду́ к маши́не.", satz_de="Ich gehe zum Auto."),
             draussen=[["снег", "der Schnee", "За окно́м снег."], ["лес", "der Wald", "За окно́м лес."], ["поля́рное сия́ние", "das Polarlicht", "В не́бе поля́рное сия́ние."], ["со́пка", "der runde Berg (im Norden)", "Вдали́ видна́ со́пка."]],
             bahnsteig=[["платфо́рма", "der Bahnsteig", "По́езд стои́т у платфо́рмы."], ["моро́з", "der Frost", "На у́лице моро́з."], ["снег", "der Schnee", "На платфо́рме лежи́т снег."], ["фона́рь", "die Laterne", "На платфо́рме гори́т фона́рь."]]),
    ],
    halte=["moskva", "tver", "bologoe", "spb"],
    halte_ru={"moskva": dict(ru="Москва́", de="Moskau"), "tver": dict(ru="Тверь", de="Twer"),
              "bologoe": dict(ru="Болого́е", de="Bologoje"), "spb": dict(ru="Санкт-Петербу́рг", de="Sankt Petersburg"),
              "petrozavodsk": dict(ru="Петрозаво́дск", de="Petrosawodsk"), "kandalaksha": dict(ru="Кандала́кша", de="Kandalakscha"), "murmansk": dict(ru="Му́рманск", de="Murmansk")},
    wer={"erzaehler": ["", "Unterwegs"], "provodnitsa": ["Проводни́ца", "Schaffnerin"], "sosed": ["Сосе́д", "Mitreisender"],
         "durchsage": ["Объявле́ние", "Durchsage"], "agent": ["Незнако́мец", "Ein Unbekannter"]},
)

# Wörter am Bahnsteig: in der Stufe als antippbare Kärtchen, solange der Zug hält
POEZDKA["bahnsteig"] = [["платфо́рма", "der Bahnsteig", "По́езд стои́т у платфо́рмы."], ["ста́нция", "die Station", "Э́то ста́нция."],
                        ["табли́чка", "das Schild", "На табли́чке – назва́ние ста́нции."], ["фона́рь", "die Laterne", "На платфо́рме гори́т фона́рь."]]
# Was draußen vorbeizieht, während der Zug fährt
POEZDKA["draussen"] = [["лес", "der Wald", "За окно́м лес."], ["по́ле", "das Feld", "Мы проезжа́ем по́ле."], ["дере́вня", "das Dorf", "Вдали́ дере́вня."],
                       ["берёза", "die Birke", "За окно́м берёза."], ["не́бо", "der Himmel", "Не́бо над ле́сом."]]
