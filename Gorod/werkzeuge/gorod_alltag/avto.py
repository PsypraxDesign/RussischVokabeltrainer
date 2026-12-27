"""Daten zum Fahr-Baustein static/bausteine/avto.js (Stufe „Losfahren“): Strecken Garage → Tankstelle und zurück.
Eingebunden über DAZU in werkzeuge/haus/garazh.py und zapravka.py. Landschaft und Strecke sind austauschbar:
landschaft 'stadt' | 'tundra', wagen 'auto' | 'jeep', schritte (siehe Funktionen unten), ziel = Modul nach der Ankunft."""

# m = so viele Meter wird gefahren, bevor der Schritt erscheint


def sage(ru, de, wer="papa", m=0, **mehr):
    return dict(art="sage", wer=wer, ru=ru, de=de, m=m, **mehr)


def tat(ru, de, ziel, hinweis, wer="papa", m=0, **mehr):
    """Zuhören und im Auto das Richtige antippen (rul, remen, klyuch, gaz, tormoz …)."""
    return dict(art="tat", wer=wer, ru=ru, de=de, ziel=ziel, hinweis=hinweis, m=m, **mehr)


def wahl(ru, de, richtung, m=0, wer="navi", **mehr):
    """Kreuzung: nach dem Gehör links, rechts oder geradeaus."""
    return dict(art="wahl", wer=wer, ru=ru, de=de, richtung=richtung, m=m, **mehr)


def frage(ru, de, antworten, wer="papa", m=0, **mehr):
    return dict(art="frage", wer=wer, ru=ru, de=de, m=m, antworten=[dict(ru=a, de=b, ok=c, hinweis=d) for a, b, c, d in antworten], **mehr)


def ankunft(ru, de, wer="navi", m=0, **mehr):
    return dict(art="ankunft", wer=wer, ru=ru, de=de, m=m, **mehr)


WER = dict(papa=["Андре́й", "Andrej, Beifahrer"], navi=["Навига́тор", "Navigationsgerät"], mama=["Ве́ра", "Wera"])

# Alles, was man während der Fahrt antippen kann: [russisch, deutsch, Beispielsatz, Satz deutsch]
WORTE = {
    "rul": ["руль", "das Lenkrad", "Держи́ руль обе́ими рука́ми.", "Halte das Lenkrad mit beiden Händen."],
    "remen": ["реме́нь", "der Sicherheitsgurt", "Пристегни́ реме́нь.", "Schnall den Gurt an."],
    "klyuch": ["ключ", "der Zündschlüssel", "Поверни́ ключ.", "Dreh den Schlüssel."],
    "gaz": ["газ", "das Gaspedal", "Нажми́ на газ.", "Gib Gas."],
    "tormoz": ["то́рмоз", "die Bremse", "Нажми́ на то́рмоз.", "Tritt auf die Bremse."],
    "zerkalo": ["зе́ркало", "der Spiegel", "Посмотри́ в зе́ркало.", "Schau in den Spiegel."],
    "pribory": ["прибо́ры", "die Anzeigen am Armaturenbrett", "Прибо́ры пока́зывают ско́рость.", "Die Anzeigen zeigen die Geschwindigkeit."],
    "navigator": ["навига́тор", "das Navi", "Навига́тор пока́зывает доро́гу.", "Das Navi zeigt den Weg."],
    "steklo": ["лобово́е стекло́", "die Windschutzscheibe", "Лобово́е стекло́ чи́стое.", "Die Windschutzscheibe ist sauber."],
    "panel": ["прибо́рная пане́ль", "das Armaturenbrett", "На прибо́рной пане́ли гори́т ла́мпочка.", "Am Armaturenbrett leuchtet ein Lämpchen."],
    "doroga": ["доро́га", "die Straße", "Доро́га пряма́я и широ́кая.", "Die Straße ist gerade und breit."],
    "nebo": ["не́бо", "der Himmel", "Не́бо голубо́е.", "Der Himmel ist blau."],
    "oblako": ["о́блако", "die Wolke", "На не́бе бе́лое о́блако.", "Am Himmel ist eine weiße Wolke."],
    "trava": ["трава́", "das Gras", "Трава́ зелёная.", "Das Gras ist grün."],
    "dom": ["дом", "das Haus", "Сле́ва стои́т высо́кий дом.", "Links steht ein hohes Haus."],
    "derevo": ["де́рево", "der Baum", "У доро́ги расту́т дере́вья.", "An der Straße wachsen Bäume."],
    "fonar": ["фона́рь", "die Straßenlaterne", "Фона́рь стои́т у доро́ги.", "Die Laterne steht an der Straße."],
    "ostanovka": ["остано́вка", "die Haltestelle", "Лю́ди ждут на остано́вке.", "Die Leute warten an der Haltestelle."],
    "mashina": ["маши́на", "das Auto", "Навстре́чу е́дет маши́на.", "Ein Auto kommt entgegen."],
    "svetofor": ["светофо́р", "die Ampel", "На светофо́ре кра́сный свет.", "Die Ampel ist rot."],
    "znak60": ["знак «шестьдеся́т»", "das Schild „60“", "Э́тот знак ограни́чивает ско́рость.", "Dieses Schild begrenzt die Geschwindigkeit."],
    "perekhod": ["пешехо́дный перехо́д", "der Zebrastreifen", "Пе́ред перехо́дом на́до тормози́ть.", "Vor dem Zebrastreifen muss man bremsen."],
    "peshekhod": ["пешехо́д", "der Fußgänger", "Пешехо́д перехо́дит доро́гу.", "Ein Fußgänger überquert die Straße."],
    "zapravka": ["запра́вка", "die Tankstelle", "Спра́ва запра́вка.", "Rechts ist eine Tankstelle."],
    "garazh": ["гара́ж", "die Garage", "Маши́на стои́т в гараже́.", "Das Auto steht in der Garage."],
    "vorota": ["воро́та", "das Tor", "Воро́та открыва́ются.", "Das Tor geht auf."],
    "tserkov": ["це́рковь", "die Kirche", "У це́ркви поверни́те нале́во.", "Biegen Sie an der Kirche links ab."],
    "kiosk": ["кио́ск", "der Kiosk", "По́сле кио́ска поверни́те напра́во.", "Biegen Sie nach dem Kiosk rechts ab."],
    "gruzovik": ["грузови́к", "der Lastwagen", "Впереди́ е́дет грузови́к.", "Vor uns fährt ein Lastwagen."],
    "passazhir": ["пассажи́р", "der Fahrgast", "Пассажи́р ждёт авто́бус.", "Ein Fahrgast wartet auf den Bus."],
    "ventilyatsiya": ["вентиля́ция", "die Lüftung", "Вентиля́ция ду́ет тёплым во́здухом.", "Die Lüftung bläst warme Luft."],
    "ruchka": ["ру́чка две́ри", "der Türgriff", "Не тро́гай ру́чку две́ри на ходу́.", "Fass während der Fahrt den Türgriff nicht an."],
    "talisman": ["талисма́н", "der Glücksbringer", "На зе́ркале виси́т талисма́н.", "Am Spiegel hängt ein Glücksbringer."],
    "perekryostok": ["перекрёсток", "die Kreuzung", "На перекрёстке поверни́ напра́во.", "Bieg an der Kreuzung rechts ab."],
}

_HIN = [
    sage("Бензи́на почти́ нет. Пое́дем на запра́вку!", "Es ist fast kein Benzin mehr da. Fahren wir zur Tankstelle!"),
    tat("Сядь за руль.", "Setz dich ans Steuer.", "rul", "руль ist das Lenkrad – сесть за руль = sich ans Steuer setzen."),
    tat("Пристегни́сь!", "Schnall dich an!", "remen", "пристегну́ться = sich anschnallen. Tippe auf den Gurt."),
    tat("Заведи́ мото́р.", "Lass den Motor an.", "klyuch", "завести́ мото́р = den Motor anlassen – das macht man mit dem Schlüssel."),
    tat("Выезжа́й из гаража́.", "Fahr aus der Garage.", "gaz", "выезжа́ть = hinausfahren. Zum Fahren braucht man das Gas.", tor=True),
    frage("Куда́ мы пое́дем?", "Wohin fahren wir?", [
        ("На запра́вку.", "Zur Tankstelle.", True, ""),
        ("На запра́вке.", "An der Tankstelle.", False, "на запра́вке ist Präpositiv und antwortet auf «где?» (wo). «Куда́?» (wohin) verlangt den Akkusativ: на запра́вку."),
        ("В гара́ж.", "In die Garage.", False, "Aus der Garage sind wir gerade herausgefahren. Hör noch einmal, warum wir losfahren.")]),
    wahl("Тепе́рь поверни́те напра́во.", "Biegen Sie jetzt rechts ab.", "rechts", m=60),
    tat("Кра́сный свет! Стой!", "Rot! Halt!", "tormoz", "стой = bleib stehen. Zum Anhalten braucht man die Bremse.", m=90, ampel="rot"),
    tat("Зелёный! Поезжа́й.", "Grün! Fahr los.", "gaz", "поезжа́й = fahr! Dafür braucht man das Gas.", ampel="gruen"),
    wahl("У це́ркви поверни́те нале́во.", "Biegen Sie an der Kirche links ab.", "links", m=70, merkmal="tserkov"),
    tat("Впереди́ пешехо́дный перехо́д. Тормози́!", "Vor uns ist ein Zebrastreifen. Brems!", "tormoz", "тормози́ = bremse! – von то́рмоз, die Bremse.", m=80, leute=True),
    tat("Лю́ди прошли́. Мо́жно е́хать.", "Die Leute sind vorbei. Du kannst fahren.", "gaz", "мо́жно е́хать = man kann fahren. Dafür braucht man das Gas."),
    wahl("Поезжа́йте пря́мо.", "Fahren Sie geradeaus.", "gerade", m=60),
    frage("Ви́дишь знак? С како́й ско́ростью мо́жно е́хать?", "Siehst du das Schild? Wie schnell darf man fahren?", [
        ("Шестьдеся́т киломе́тров в час.", "Sechzig Kilometer pro Stunde.", True, ""),
        ("Шестна́дцать киломе́тров в час.", "Sechzehn Kilometer pro Stunde.", False, "шестна́дцать ist 16. Auf dem Schild steht 60 – шестьдеся́т."),
        ("Семьдеся́т киломе́тров в час.", "Siebzig Kilometer pro Stunde.", False, "семьдеся́т ist 70. Auf dem Schild steht 60 – шестьдеся́т.")], m=55),
    frage("Где запра́вка? Ты её ви́дишь?", "Wo ist die Tankstelle? Siehst du sie?", [
        ("Вон там, спра́ва.", "Da drüben, rechts.", True, ""),
        ("Вон там, сле́ва.", "Da drüben, links.", False, "сле́ва = links. Schau auf die andere Seite."),
        ("Она́ сза́ди.", "Sie ist hinter uns.", False, "сза́ди = hinten. Die Tankstelle liegt noch vor uns.")], m=60, sicht="zapravka"),
    wahl("Поверни́те напра́во и заезжа́йте на запра́вку.", "Biegen Sie rechts ab und fahren Sie auf die Tankstelle.", "rechts", m=20),
    ankunft("Вы прие́хали. Мы на запра́вке!", "Sie haben Ihr Ziel erreicht. Wir sind an der Tankstelle!", m=25, am="am_ziel_tanke"),
]

_ZURUECK = [
    sage("Бак по́лный. Пое́дем домо́й!", "Der Tank ist voll. Fahren wir nach Hause!"),
    tat("Пристегни́сь!", "Schnall dich an!", "remen", "пристегну́ться = sich anschnallen. Tippe auf den Gurt."),
    tat("Заведи́ мото́р.", "Lass den Motor an.", "klyuch", "Den Motor lässt man mit dem Schlüssel an."),
    tat("Выезжа́й с запра́вки.", "Fahr von der Tankstelle herunter.", "gaz", "выезжа́ть = hinausfahren. Zum Fahren braucht man das Gas."),
    wahl("Поверни́те нале́во.", "Biegen Sie links ab.", "links", m=40),
    wahl("Поезжа́йте пря́мо.", "Fahren Sie geradeaus.", "gerade", m=80),
    tat("Кра́сный свет! Тормози́.", "Rot! Brems.", "tormoz", "тормози́ = bremse! – von то́рмоз, die Bremse.", m=70, ampel="rot"),
    tat("Зелёный свет. Мо́жно е́хать.", "Grünes Licht. Du kannst fahren.", "gaz", "Jetzt darf man fahren – dafür braucht man das Gas.", ampel="gruen"),
    frage("Мы уже́ дое́хали до остано́вки. Посмотри́ в зе́ркало: за на́ми е́дет маши́на?", "Wir sind schon bis zur Haltestelle gekommen. Schau in den Spiegel: Fährt hinter uns ein Auto?", [
        ("Да, за на́ми е́дет маши́на.", "Ja, hinter uns fährt ein Auto.", True, ""),
        ("Нет, за на́ми никого́ нет.", "Nein, hinter uns ist niemand.", False, "Schau noch einmal in den Spiegel oben in der Mitte: Dort ist ein Auto."),
        ("Да, пе́ред на́ми е́дет трамва́й.", "Ja, vor uns fährt eine Straßenbahn.", False, "Gefragt ist «за на́ми» – hinter uns. «пе́ред на́ми» heißt vor uns.")], m=60, hinten=True),
    wahl("По́сле кио́ска поверни́те напра́во.", "Biegen Sie nach dem Kiosk rechts ab.", "rechts", m=50, merkmal="kiosk"),
    sage("Вот наш дом. Заезжа́й в гара́ж.", "Da ist unser Haus. Fahr in die Garage.", m=70),
    ankunft("Мы до́ма! Выходи́.", "Wir sind zu Hause! Steig aus.", wer="papa", m=20, am="am_ziel_haus"),
]


def _ding(typ, strecke, seite=1):
    return dict(typ=typ, s=strecke, seite=seite)


def _lege(schritte, extra=()):
    """Ampel, Zebrastreifen, Schild und Tankstelle an die Stelle setzen, an der ihr Schritt erscheint."""
    s, dinge = 0, list(extra)
    for q in schritte:
        s += q["m"]
        if q["art"] == "wahl" and q["richtung"] != "gerade":
            dinge.append(_ding("kreuzung", s + 13, 0))
        if q.get("merkmal"):                                    # Kirche, Kiosk: steht kurz vor der Kreuzung auf der Abbiegeseite
            seite = -1 if q["richtung"] == "links" else 1          # die Kirche hinter der Ecke (ganz im Bild), der Kiosk davor
            dinge.append(_ding(q["merkmal"], s + (23 if q["merkmal"] == "tserkov" else 9), seite))
        if q.get("ampel") == "rot":
            dinge.append(_ding("svetofor", s + 11))
        if q.get("leute"):
            dinge += [_ding("perekhod", s + 10, 0)]
        if q["art"] == "frage" and "знак" in q["ru"]:
            dinge.append(_ding("znak60", s + 16))
        if q.get("tiere"):
            dinge.append(_ding("rentiere", s + 11, 0))
        if q.get("schranke"):
            dinge.append(_ding("schlagbaum", s + 10, 0))
        if q.get("zeigt"):
            dinge.append(_ding("ukazatel", s + 14) | dict(text=q["zeigt"], de=q["zeigt_de"]))
        if q.get("sicht") == "zapravka":
            dinge.append(_ding("zapravka", s + 48))
        if q["art"] == "wahl":
            s += 16                                             # so weit fährt avto.js beim Abbiegen über die Kreuzung
        if q["art"] == "ankunft" and q.get("am"):
            dinge.append(_ding(q["am"], s + 9, 0))              # das Ziel steht groß vor der Scheibe
    return dinge


AVTO_HIN = dict(
    titel="Пое́хали на запра́вку!", titel_de="Mit dem Auto zur Tankstelle", knopf=dict(ru="Пое́хали!", de="Los geht’s!"),
    text="Du sitzt am Steuer. Hör gut zu: Andrej und das Navi sagen, was zu tun ist. Im Auto und draußen kannst du alles antippen.",
    landschaft="stadt", wagen="auto", start="garage", wer=WER, worte=WORTE, schritte=_HIN, dinge=_lege(_HIN),
    ziel=dict(modul="zapravka", knopf=dict(ru="Вы́йти из маши́ны", de="Aussteigen"), satz="Я выхожу́ из маши́ны.", satz_de="Ich steige aus dem Auto."))

AVTO_ZURUECK = dict(
    titel="Пое́хали домо́й!", titel_de="Mit dem Auto nach Hause", knopf=dict(ru="Пое́хали домо́й!", de="Fahren wir nach Hause!"),
    text="Zurück zur Garage. Hör gut zu und achte auf die Ampel und den Spiegel.",
    landschaft="stadt", wagen="auto", start="zapravka", wer=WER, worte=WORTE, schritte=_ZURUECK, dinge=_lege(_ZURUECK, [_ding("zapravka", 16)]),
    ziel=dict(modul="garazh", knopf=dict(ru="Вы́йти из маши́ны", de="Aussteigen"), satz="Мы прие́хали домо́й.", satz_de="Wir sind nach Hause gekommen."))


# ------------------------------------------------------------------ Geländewagen durch die Tundra: Murmansk → Kontrollposten (Stufe avto in kpp)
# 25 km bis Seweromorsk und die Polarnacht: werkzeuge/murmansk/quellen.md. «Осо́бый про́пуск» ist ein erfundenes Spiel-Requisit (wie in kpp).
_WORTE_NORD = dict(WORTE, **{
    "nebo": ["не́бо", "der Himmel", "Не́бо тёмное, но краси́вое.", "Der Himmel ist dunkel, aber schön."],
    "siyanie": ["поля́рное сия́ние", "das Polarlicht", "В не́бе поля́рное сия́ние.", "Am Himmel ist Polarlicht."],
    "sneg": ["снег", "der Schnee", "Вокру́г лежи́т глубо́кий снег.", "Ringsum liegt tiefer Schnee."],
    "kamen": ["ка́мень", "der Stein", "Под сне́гом большо́й ка́мень.", "Unter dem Schnee ist ein großer Stein."],
    "beryozka": ["ка́рликовая берёза", "die Zwergbirke", "В ту́ндре расту́т ка́рликовые берёзы.", "In der Tundra wachsen Zwergbirken."],
    "stolb": ["ве́ха", "die Markierungsstange", "Ве́хи пока́зывают доро́гу в мете́ль.", "Die Stangen zeigen im Schneesturm den Weg."],
    "olen": ["оле́нь", "das Rentier", "Оле́нь перехо́дит доро́гу.", "Ein Rentier überquert die Straße."],
    "sopka": ["со́пка", "der runde Berg (im Norden)", "Вдали́ видна́ бе́лая со́пка.", "In der Ferne sieht man einen weißen Berg."],
    "ukazatel": ["указа́тель", "der Wegweiser", "На указа́теле напи́сано «Североморск».", "Auf dem Wegweiser steht „Seweromorsk“."],
    "shlagbaum": ["шлагба́ум", "die Schranke", "Шлагба́ум закры́т.", "Die Schranke ist geschlossen."],
    "budka": ["бу́дка", "das Wachhäuschen", "В бу́дке гори́т свет.", "Im Wachhäuschen brennt Licht."],
    "doroga": ["доро́га", "die Straße", "Доро́га идёт че́рез ту́ндру.", "Die Straße führt durch die Tundra."],
})

_NORD = [
    sage("Приве́т! Я Ва́ня. Вы води́ть уме́ете? Тогда́ пое́хали!", "Hallo! Ich bin Wanja. Können Sie fahren? Dann los!", wer="fahrer"),
    tat("Сади́тесь за руль.", "Setzen Sie sich ans Steuer.", "rul", "руль ist das Lenkrad – сади́ться за руль = sich ans Steuer setzen.", wer="fahrer"),
    tat("Пристегни́тесь!", "Schnallen Sie sich an!", "remen", "пристегну́ться = sich anschnallen. Tippen Sie auf den Gurt.", wer="fahrer"),
    tat("Заводи́те мото́р.", "Lassen Sie den Motor an.", "klyuch", "Den Motor lässt man mit dem Schlüssel an.", wer="fahrer"),
    tat("Нажми́те на газ.", "Geben Sie Gas.", "gaz", "газ ist das rechte Pedal.", wer="fahrer"),
    wahl("Пока́ поезжа́йте пря́мо.", "Fahren Sie erst einmal geradeaus.", "gerade", m=30, wer="fahrer"),
    frage("Ви́дите указа́тель? Ско́лько киломе́тров до Северомо́рска?", "Sehen Sie den Wegweiser? Wie viele Kilometer sind es bis Seweromorsk?", [
        ("Два́дцать пять киломе́тров.", "Fünfundzwanzig Kilometer.", True, ""),
        ("Пятна́дцать киломе́тров.", "Fünfzehn Kilometer.", False, "пятна́дцать ist 15. Auf dem Wegweiser steht 25 – два́дцать пять."),
        ("Пятьдеся́т два киломе́тра.", "Zweiundfünfzig Kilometer.", False, "Die Ziffern sind vertauscht: Es sind 25, nicht 52.")], wer="fahrer", m=60, zeigt="СЕВЕРОМОРСК 25", zeigt_de="Seweromorsk 25"),
    wahl("На перекрёстке поверни́те напра́во.", "Biegen Sie an der Kreuzung rechts ab.", "rechts", m=50, wer="fahrer"),
    sage("Смотри́те, како́е сия́ние! У нас поля́рная ночь: со́лнца нет бо́льше ме́сяца.", "Schauen Sie, was für ein Polarlicht! Bei uns ist Polarnacht: Über einen Monat lang gibt es keine Sonne.", wer="fahrer", m=60),
    tat("Осторо́жно, оле́ни! Тормози́те!", "Vorsicht, Rentiere! Bremsen Sie!", "tormoz", "тормози́те = bremsen Sie! – von то́рмоз, die Bremse.", wer="fahrer", m=60, tiere=True),
    tat("Оле́ни ушли́. Поезжа́йте.", "Die Rentiere sind weg. Fahren Sie.", "gaz", "Zum Fahren braucht man das Gas.", wer="fahrer"),
    wahl("Тепе́рь нале́во.", "Jetzt links.", "links", m=60, wer="fahrer"),
    frage("Посмотри́те в зе́ркало. Кто за на́ми?", "Schauen Sie in den Spiegel. Wer ist hinter uns?", [
        ("За на́ми маши́на.", "Hinter uns ist ein Auto.", True, ""),
        ("За на́ми оле́нь.", "Hinter uns ist ein Rentier.", False, "Schauen Sie noch einmal in den Spiegel: Das Ding hat zwei Scheinwerfer."),
        ("За на́ми никого́ нет.", "Hinter uns ist niemand.", False, "Im Spiegel oben in der Mitte ist etwas zu sehen.")], wer="fahrer", m=60, hinten=True),
    frage("Ско́ро пост. Како́й у вас докуме́нт?", "Bald kommt der Posten. Was für ein Dokument haben Sie?", [
        ("У меня́ осо́бый про́пуск.", "Ich habe einen Sonder-Passierschein.", True, ""),
        ("У меня́ биле́т в теа́тр.", "Ich habe eine Theaterkarte.", False, "Am Posten braucht man einen Passierschein: про́пуск."),
        ("У меня́ реце́пт борща́.", "Ich habe ein Borschtsch-Rezept.", False, "Das Rezept hilft am Posten nicht. Gefragt ist der Passierschein: про́пуск.")], wer="fahrer", m=50),
    tat("Впереди́ шлагба́ум. Тормози́те!", "Vor uns ist eine Schranke. Bremsen Sie!", "tormoz", "Vor der Schranke muss man halten: то́рмоз.", wer="fahrer", m=70, schranke=True),
    ankunft("Прие́хали! Э́то пропускно́й пункт.", "Wir sind da! Das ist der Kontrollposten.", wer="fahrer"),
]

AVTO_KPP = dict(
    titel="Че́рез ту́ндру", titel_de="Im Geländewagen zum Kontrollposten", knopf=dict(ru="Пое́хали!", de="Los geht’s!"),
    text="Murmansk, Polarnacht. Fahrer Wanja wartet am Bahnhof mit seinem Geländewagen: Sie fahren selbst, er sagt den Weg. Alles im Auto und draußen können Sie antippen.",
    landschaft="tundra", wagen="jeep", start="bahnhof", wer=dict(WER, fahrer=["Ва́ня", "Wanja, der Fahrer"]), worte=_WORTE_NORD, schritte=_NORD,
    dinge=_lege(_NORD, [_ding("ukazatel", 14) | dict(text="МУРМАНСК", de="Murmansk")]),
    ziel=dict(modul="kpp", knopf=dict(ru="Вы́йти из маши́ны", de="Aussteigen"), satz="Мы прие́хали на пропускно́й пункт.", satz_de="Wir sind am Kontrollposten angekommen."))
