"""Kurs A5 «Эмо́ции» (Emotion) – Labor. James/Lange, Schachter/Singer, Ekman; dazu Alltagssätze."""
# Platzhalter (siehe psy_a2.py): spiegel = Spiegel · karten = Gesichterkarten · geschenk = Geschenk · uhr = Uhr/Zug
BLICK = dict(spiegel="zerkalo", karten="litsa", geschenk="podarok", uhr="chasy")
WER = dict(prof="professor", assistent="laborant", studentin="studentka")

JAM = ["James 1884: What is an Emotion? (Classics in the History of Psychology)", "https://psychclassics.yorku.ca/James/emotion.htm"]
JL = ["Wikipedia de: James-Lange-Theorie", "https://de.wikipedia.org/wiki/James-Lange-Theorie"]
ZF = ["Wikipedia de: Zwei-Faktoren-Theorie der Emotion", "https://de.wikipedia.org/wiki/Zwei-Faktoren-Theorie_der_Emotion"]
ZFE = ["Wikipedia en: Two-factor theory of emotion", "https://en.wikipedia.org/wiki/Two-factor_theory_of_emotion"]
EK = ["Wikipedia en: Paul Ekman", "https://en.wikipedia.org/wiki/Paul_Ekman"]
EKK = ["Wikipedia en: Emotion classification", "https://en.wikipedia.org/wiki/Emotion_classification"]

def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d

LEKTIONEN = [
    dict(id="psy_a5", ru="Эмо́ции", de="Die Gefühle", zeichen="🙂", thema="Was ist ein Gefühl? James und Lange, Schachter und Singer, Ekman", quellen=[JAM, JL, ZF, ZFE, EK, EKK],
         hinweis="William James (1884) und Carl Lange (1885) kamen unabhängig voneinander auf ähnliche Ideen. Die Ergebnisse von Schachter und Singer ließen sich in späteren Versuchen nicht sauber wiederholen. Ekmans Basisemotionen sind umstritten. Gefühle lassen sich nicht sicher vom Gesicht ablesen.",
         szenen=[
             dict(ru="Что вы чу́вствуете у́тром?", de="Was empfinden Sie morgens?", wer=WER["prof"], blick=BLICK["spiegel"]),
             dict(ru="Ра́дость, страх, гнев, грусть, удивле́ние – э́то эмо́ции.", de="Freude, Angst, Zorn, Trauer, Überraschung – das sind Emotionen.", wer=WER["prof"], blick=BLICK["karten"]),
             dict(ru="За́втра экза́мен, и мне стра́шно.", de="Morgen ist Prüfung, und ich habe Angst.", wer=WER["studentin"], blick=BLICK["uhr"]),
             dict(ru="Мой друг уе́хал, и мне гру́стно.", de="Mein Freund ist weggefahren, und ich bin traurig.", wer=WER["assistent"]),
             dict(ru="В 1884 году́ Уи́льям Джеймс писа́л: мы грусти́м, потому́ что пла́чем.", de="1884 schrieb William James: Wir sind traurig, weil wir weinen.", wer=WER["prof"]),
             dict(ru="По тео́рии Дже́ймса и Ла́нге снача́ла реаги́рует те́ло, пото́м появля́ется чу́вство.", de="Nach der Theorie von James und Lange reagiert zuerst der Körper, dann entsteht das Gefühl.", wer=WER["prof"]),
             dict(ru="В 1962 году́ Ша́хтер и Си́нгер предположи́ли: ва́жно ещё и то, как мы объясня́ем возбужде́ние.", de="1962 nahmen Schachter und Singer an: Wichtig ist auch, wie wir uns die Erregung erklären.", wer=WER["assistent"]),
             dict(ru="Но бо́лее по́здние о́пыты не подтверди́ли их результа́ты однозна́чно.", de="Spätere Versuche haben ihre Ergebnisse aber nicht eindeutig bestätigt.", wer=WER["assistent"]),
             dict(ru="Пол Э́кман назва́л шесть базо́вых эмо́ций, но други́е учёные с э́тим спо́рят.", de="Paul Ekman nannte sechs Basisemotionen, doch andere Forscher bestreiten das.", wer=WER["prof"], blick=BLICK["karten"]),
             dict(ru="Чу́вство ча́сто ви́дно на лице́, но не всегда́.", de="Ein Gefühl sieht man oft im Gesicht, aber nicht immer.", wer=WER["prof"], blick=BLICK["karten"]),
             dict(ru="Поэ́тому лу́чше спроси́ть: «Как вы себя́ чу́вствуете?»", de="Deshalb fragt man besser: „Wie fühlen Sie sich?“", wer=WER["prof"]),
         ],
         fragen=[
             ("Что зна́чит «мне стра́шно»?", "Was bedeutet „мне стра́шно“?", ("Я бою́сь.", "Ich habe Angst."), [("Мне ску́чно.", "Mir ist langweilig.", "стра́шно kommt von страх – Angst."), ("Я го́лоден.", "Ich habe Hunger.", "Das hat nichts mit Angst zu tun.")]),
             ("Что, по Дже́ймсу и Ла́нге, происхо́дит снача́ла?", "Was geschieht nach James und Lange zuerst?", ("Реаги́рует те́ло.", "Der Körper reagiert."), [("Появля́ется чу́вство.", "Das Gefühl entsteht.", "Das Gefühl kommt nach dieser Theorie erst danach."), ("Мы спра́шиваем дру́га.", "Wir fragen einen Freund.", "Davon sagt die Theorie nichts.")]),
             ("Что ещё ва́жно, по Ша́хтеру и Си́нгеру?", "Was ist nach Schachter und Singer noch wichtig?", ("Как мы объясня́ем возбужде́ние.", "Wie wir uns die Erregung erklären."), [("Како́го цве́та ко́мната.", "Welche Farbe das Zimmer hat.", "Davon war keine Rede."), ("Ско́лько нам лет.", "Wie alt wir sind.", "Es geht um die Deutung der körperlichen Erregung.")]),
             ("Всегда́ ли чу́вство ви́дно на лице́?", "Sieht man ein Gefühl immer im Gesicht?", ("Нет, не всегда́.", "Nein, nicht immer."), [("Да, всегда́.", "Ja, immer.", "Man sieht es oft, aber eben nicht in jedem Fall."), ("Никогда́.", "Nie.", "Oft sieht man es schon.")]),
             ("Как лу́чше спроси́ть?", "Wie fragt man besser?", ("Как вы себя́ чу́вствуете?", "Wie fühlen Sie sich?"), [("Почему́ вы така́я гру́стная?", "Warum sind Sie so traurig?", "Damit legt man dem anderen ein Gefühl in den Mund."), ("Что у вас с лицо́м?", "Was ist mit Ihrem Gesicht?", "Das klingt kränkend und deutet nur das Äußere.")]),
         ], ordnen=[5, 6, 7, 8, 9]),
]

REGEL = ("<p><b>Dativ – wem ist so zumute?</b> <b>мне гру́стно</b>, <b>ему́ стра́шно</b>, <b>ей ра́достно</b> – ohne Verb „sein“. "
         "Person im Dativ + Wort auf -о.</p>")

UEBUNGEN = [
    dict(id="a5_mir", titel="Mir ist …", zeichen="🙂", art="luecke", regel=REGEL, runde=6, aufgaben=[
        _l("… гру́стно.", "Ich bin traurig.", "Мне", "Dativ: wem? мне.", ("Я", "ich", "Bei Wörtern auf -о steht die Person im Dativ."), ("Меня́", "mich", "Akkusativ/Genitiv.")),
        _l("Ма́ше стра́шно. … стра́шно.", "Mascha hat Angst. Sie hat Angst.", "Ей", "она́ → Dativ ей.", ("Она́", "sie", "Nominativ."), ("Её", "sie (Akk.), ihr", "Genitiv/Akkusativ.")),
        _l("… ра́достно.", "Er freut sich.", "Ему́", "он → Dativ ему́.", ("Он", "er", "Nominativ."), ("Его́", "ihn, sein", "Genitiv/Akkusativ.")),
        _l("Снача́ла реаги́рует ….", "Zuerst reagiert der Körper.", "те́ло", "Wer reagiert? Subjekt, also Nominativ: те́ло.", ("те́лом", "mit dem Körper", "Hier steht das Subjekt, also der Nominativ, nicht der Instrumental."), ("те́лу", "dem Körper", "Das Subjekt steht nicht im Dativ.")),
        _l("Мы грусти́м, потому́ что ….", "Wir sind traurig, weil wir weinen.", "пла́чем", "Zu мы gehört die Endung -ем: пла́чем.", ("пла́чет", "er/sie weint", "Zu мы gehört -ем."), ("пла́кать", "weinen", "Nach потому́ что braucht der Satz eine gebeugte Verbform.")),
        _l("Как вы себя́ …?", "Wie fühlen Sie sich?", "чу́вствуете", "Zu вы gehört die Endung -ете.", ("чу́вствует", "er/sie fühlt", "Zu вы gehört -ете."), ("чу́вствую", "ich fühle", "Zu я.")),
    ]),
]
