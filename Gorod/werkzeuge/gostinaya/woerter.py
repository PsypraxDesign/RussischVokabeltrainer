# Wörter des Wohnzimmers (jedes bekommt `hs-<id>` im Raum und im Ersatzbild).
# (id, Russisch, Deutsch, Genus, Beispielsatz, Satz auf Deutsch, Hinweis)
# Die ids hängen an den Klickflächen in module/gostinaya/raum3d.js und an den Lagen in werkzeuge/wohnzimmer_blender/LIESMICH.md.
W = [
 # Fernsehen
 ("televizor", "телеви́зор", "der Fernseher", "m", "Ве́чером мы смо́трим телеви́зор.", "Abends sehen wir fern.",
  "смотре́ть телеви́зор – fernsehen (wörtlich: den Fernseher ansehen). Akkusativ, denn wen/was?; bei Dingen gleich wie der Nominativ"),
 ("pult", "пульт", "die Fernbedienung", "m", "Где пульт от телеви́зора?", "Wo ist die Fernbedienung vom Fernseher?",
  "от телеви́зора – vom Fernseher (от + Genitiv, Endung -а); so auch ключ от две́ри – der Schlüssel zur Tür"),
 ("gazeta", "газе́та", "die Zeitung", "f", "В газе́те есть програ́мма переда́ч.", "In der Zeitung steht das Fernsehprogramm.",
  "в газе́те – in der Zeitung (wo? → Präpositiv, Endung -е); переда́ча – die Sendung, програ́мма переда́ч – „Programm der Sendungen“ (Genitiv Plural)"),
 # Sitzen
 ("divan", "дива́н", "das Sofa", "m", "Де́ти сидя́т на дива́не.", "Die Kinder sitzen auf dem Sofa.",
  "на дива́не – auf dem Sofa (wo? → Präpositiv, Endung -е); auf die Frage wohin?: сесть на дива́н (Akkusativ)"),
 ("podushka", "поду́шка", "das Kissen", "f", "На дива́не лежа́т поду́шки.", "Auf dem Sofa liegen Kissen.",
  "Mehrzahl поду́шки (nach ш steht -и, nie -ы); das Wort gilt für Sofakissen und Kopfkissen"),
 ("pled", "плед", "die Wolldecke", "m", "Мне хо́лодно, дай плед.", "Mir ist kalt, gib mir die Wolldecke.",
  "мне хо́лодно – mir ist kalt (Dativ, denn wem?); дай – gib! (Imperativ von дать)"),
 ("kreslo", "кре́сло", "der Sessel", "n", "Де́душка сиди́т в кре́сле.", "Opa sitzt im Sessel.",
  "в кре́сле – im Sessel (wo? → Präpositiv, Endung -е). Auf dem Sofa ist man «на дива́не», im Sessel meist «в кре́сле»"),
 ("zhurnalny_stolik", "журна́льный сто́лик", "der Couchtisch", "m", "Пульт лежи́т на журна́льном сто́лике.", "Die Fernbedienung liegt auf dem Couchtisch.",
  "на журна́льном сто́лике – auf dem Couchtisch (wo? → Präpositiv: -ом, -е); журна́л – die Zeitschrift, сто́лик – das Tischchen"),
 ("chashka", "ча́шка", "die Tasse", "f", "Я пью ча́шку ча́я.", "Ich trinke eine Tasse Tee.",
  "ча́шку – Akkusativ, denn was? (-а wird zu -у); ча́я – Genitiv: eine Tasse wovon?"),
 ("kovyor", "ковёр", "der Teppich", "m", "На полу́ лежи́т ковёр.", "Auf dem Boden liegt ein Teppich.",
  "на полу́ – auf dem Boden (wo? → Präpositiv mit Sonderendung -у́). Beim Beugen fällt das ё aus: ковёр → ковра́, на ковре́"),
 # Licht
 ("torsher", "торше́р", "die Stehlampe", "m", "Торше́р стои́т ря́дом с кре́слом.", "Die Stehlampe steht neben dem Sessel.",
  "ря́дом с кре́слом – neben dem Sessel (с + Instrumental, Endung -ом); торше́р ist nur die hohe Lampe, die auf dem Boden steht"),
 ("lyustra", "лю́стра", "der Kronleuchter", "f", "Включи́ лю́стру, здесь темно́.", "Mach den Kronleuchter an, hier ist es dunkel.",
  "лю́стру – Akkusativ, denn was? (-а wird zu -у); включи́ – mach an! (Imperativ von включи́ть)"),
 ("svechi", "све́чи", "die Kerzen", "pl", "На ками́не горя́т све́чи.", "Auf dem Kamin brennen Kerzen.",
  "Einzahl свеча́ – in der Mehrzahl springt die Betonung nach vorn: све́чи; горе́ть – brennen: они́ горя́т"),
 # Kamin
 ("kamin", "ками́н", "der Kamin", "m", "Зимо́й мы сиди́м у ками́на.", "Im Winter sitzen wir am Kamin.",
  "у ками́на – am Kamin (у + Genitiv, Endung -а); зимо́й – im Winter (Instrumental ohne Präposition)"),
 ("kot", "кот", "der Kater", "m", "Кот спит у ками́на.", "Der Kater schläft am Kamin.",
  "спать – schlafen: он спит; die Katze heißt ко́шка. Beim Beugen betont man das Ende: кот → кота́"),
 ("chasy", "часы́", "die Uhr", "pl", "Э́ти часы́ стоя́т на полу́.", "Diese Uhr steht auf dem Boden.",
  "часы́ gibt es nur in der Mehrzahl, auf Deutsch aber „die Uhr“; die Standuhr heißt genau напо́льные часы́ (пол – der Boden)"),
 # Wände
 ("kartina", "карти́на", "das Gemälde", "f", "Над ками́ном виси́т карти́на.", "Über dem Kamin hängt ein Gemälde.",
  "над ками́ном – über dem Kamin (wo? → над + Instrumental, Endung -ом); висе́ть – hängen: она́ виси́т"),
 ("fotografiya", "фотогра́фия", "das Foto", "f", "На фотогра́фии на́ша семья́.", "Auf dem Foto ist unsere Familie.",
  "на фотогра́фии – auf dem Foto (wo? → Präpositiv; Wörter auf -ия bekommen -ии); kurz auch фо́то"),
 ("knizhny_shkaf", "кни́жный шкаф", "der Bücherschrank", "m", "В кни́жном шкафу́ мно́го книг.", "Im Bücherschrank sind viele Bücher.",
  "в шкафу́ – im Schrank (wo? → Präpositiv mit Sonderendung -у́); книг – Genitiv Plural nach мно́го"),
 ("knigi", "кни́ги", "die Bücher", "pl", "Я чита́ю кни́ги по вечера́м.", "Ich lese abends Bücher.",
  "Einzahl кни́га; nach г steht -и, nie -ы. по вечера́м – abends, jeden Abend (по + Dativ Plural)"),
 # Klavier, Tee, Pflanzen
 ("pianino", "пиани́но", "das Klavier", "n", "Моя́ сестра́ игра́ет на пиани́но.", "Meine Schwester spielt Klavier.",
  "игра́ть на + Präpositiv – ein Instrument spielen; пиани́но ändert seine Form nie. Der Flügel heißt роя́ль"),
 ("samovar", "самова́р", "der Samowar", "m", "Самова́р стои́т на комо́де.", "Der Samowar steht auf der Kommode.",
  "на комо́де – auf der Kommode (wo? → Präpositiv, Endung -е); сам – selbst + вари́ть – kochen: „Selbstkocher“"),
 ("tsvetok", "цвето́к", "die Pflanze, die Blume", "m", "Я полива́ю цвето́к.", "Ich gieße die Pflanze.",
  "полива́ть – gießen (+ Akkusativ: was?); Mehrzahl цветы́. Auch grüne Zimmerpflanzen ohne Blüte heißen so"),
 # Fenster
 ("okno", "окно́", "das Fenster", "n", "За окно́м идёт снег.", "Draußen vor dem Fenster schneit es.",
  "за окно́м – vor dem Fenster, draußen (wörtlich „hinter dem Fenster“: за + Instrumental, Endung -о́м); идёт снег – es schneit"),
 ("shtory", "што́ры", "die Vorhänge", "pl", "Закро́й што́ры, пожа́луйста.", "Mach bitte die Vorhänge zu.",
  "закро́й – mach zu! (Imperativ von закры́ть); што́ры – Akkusativ, denn was?; bei Dingen in der Mehrzahl gleich wie der Nominativ"),
]

BLOCK = [dict(id=i, ru=ru, de=de, genus=g, hotspot="hs-" + i, satz=satz, satz_de=satz_de, hinweis=h)
         for i, ru, de, g, satz, satz_de, h in W]
for w in BLOCK:                         # Russisch nur Mehrzahl, Deutsch Einzahl: für „Wo ist …?“
    if w["id"] == "chasy":
        w["de_zahl"] = "sg"


def pruefe(block, ids):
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
        for teil in (w["ru"] + " " + w["satz"]).split():
            if "\u0301" not in teil and "ё" not in teil and sum(c in "аеёиоуыэюя" for c in teil.lower()) > 1:
                f.append(f"{w['id']}: Betonung fehlt in '{teil}'")
    return f
