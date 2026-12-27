"""Kurs H «Ме́тоды и стати́стика» – Labor. Belege: werkzeuge/psychologie/plan.md, Abschnitt „Kurstexte Labor“."""
# Platzhalter (siehe psy_a2.py): wuerfel = Würfel · kurve = Tafel mit Mittelwert · buch = Zeitschrift · gruppen = zwei Gruppen (Schilder)
BLICK = dict(wuerfel="kubik", kurve="doska", buch="knigi", gruppen="diagramma")
WER = dict(prof="professor", assistent="laborant", studentin="studentka")

META = ["Ghibellini / Meier 2025 (Abstract)", "https://ideas.repec.org/a/pal/palcom/v12y2025i1d10.1057_s41599-025-05000-w.html"]
REG = ["Wikipedia de: Regression zur Mitte", "https://de.wikipedia.org/wiki/Regression_zur_Mitte"]
REGE = ["Wikipedia en: Regression toward the mean", "https://en.wikipedia.org/wiki/Regression_toward_the_mean"]

def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d

LEKTIONEN = [
    dict(id="psy_h", ru="Ме́тоды и стати́стика", de="Methoden und Statistik", zeichen="🎲", thema="Mittelwert, Streuung, Zufall, Replikation und Regression zur Mitte", quellen=[META, REG, REGE],
         hinweis="Die Metaanalyse 2025 fand keinen Gedächtnisvorteil für Unerledigtes, wohl aber eine Neigung, Unterbrochenes wieder aufzunehmen. Die Regression zur Mitte beschrieb zuerst Francis Galton.",
         szenen=[
             dict(ru="Оди́н приме́р ещё не доказа́тельство.", de="Ein Beispiel ist noch kein Beweis.", wer=WER["prof"]),
             dict(ru="Учёный снача́ла пи́шет гипо́тезу.", de="Zuerst schreibt der Forscher eine Hypothese auf.", wer=WER["assistent"], blick=BLICK["kurve"]),
             dict(ru="Пото́м он сра́внивает две гру́ппы.", de="Dann vergleicht er zwei Gruppen.", wer=WER["assistent"], blick=BLICK["gruppen"]),
             dict(ru="Одна́ из них – контро́льная.", de="Eine davon ist die Kontrollgruppe.", wer=WER["assistent"], blick=BLICK["gruppen"]),
             dict(ru="Мы счита́ем сре́днее и разбро́с.", de="Wir berechnen den Mittelwert und die Streuung.", wer=WER["prof"], blick=BLICK["kurve"]),
             dict(ru="Иногда́ ра́зница случа́йна.", de="Manchmal ist der Unterschied zufällig.", wer=WER["studentin"], blick=BLICK["wuerfel"]),
             dict(ru="Поэ́тому о́пыт ну́жно повтори́ть.", de="Deshalb muss man den Versuch wiederholen.", wer=WER["prof"]),
             dict(ru="В 2025 году́ учёные сно́ва прове́рили изве́стный эффе́кт Зейга́рник.", de="2025 prüften Forscher den bekannten Zeigarnik-Effekt erneut.", wer=WER["assistent"], blick=BLICK["buch"]),
             dict(ru="Па́мять не оказа́лась лу́чше, но лю́ди охо́тно возвраща́лись к пре́рванному.", de="Das Gedächtnis war nicht besser, aber die Menschen kehrten gern zum Unterbrochenen zurück.", wer=WER["assistent"]),
             dict(ru="По́сле о́чень пло́хого результа́та сле́дующий ча́сто лу́чше.", de="Nach einem sehr schlechten Ergebnis ist das nächste oft besser.", wer=WER["prof"], blick=BLICK["wuerfel"]),
             dict(ru="Э́то не всегда́ заслу́га лече́ния: э́то регре́ссия к сре́днему.", de="Das ist nicht immer ein Verdienst der Behandlung: Es ist die Regression zur Mitte.", wer=WER["prof"], blick=BLICK["kurve"]),
         ],
         fragen=[
             ("Заче́м ну́жна контро́льная гру́ппа?", "Wozu braucht man eine Kontrollgruppe?", ("Что́бы сра́внивать.", "Um zu vergleichen."), [("Что́бы бы́ло бо́льше люде́й.", "Damit es mehr Menschen sind.", "Entscheidend ist der Vergleich."), ("Что́бы никто́ не уходи́л.", "Damit niemand geht.", "Das ist nicht ihr Zweck.")]),
             ("Почему́ о́пыт на́до повтори́ть?", "Warum muss man den Versuch wiederholen?", ("Ра́зница мо́жет быть случа́йной.", "Der Unterschied kann zufällig sein."), [("Испыту́емые лю́бят о́пыты.", "Versuchspersonen lieben Versuche.", "Es geht um die Verlässlichkeit."), ("Пе́рвый раз всегда́ непра́вильный.", "Beim ersten Mal ist immer alles falsch.", "Nicht immer, aber man weiß es erst durch Wiederholung.")]),
             ("Что показа́ла прове́рка 2025 го́да?", "Was zeigte die Prüfung von 2025?", ("Па́мять не лу́чше, но лю́ди возвраща́ются.", "Das Gedächtnis ist nicht besser, aber die Menschen kehren zurück."), [("Эффе́кт всегда́ рабо́тает.", "Der Effekt wirkt immer.", "Gerade der Gedächtnisvorteil ließ sich nicht bestätigen."), ("Лю́ди всё забыва́ют.", "Menschen vergessen alles.", "Das wurde nicht behauptet.")]),
             ("Что ча́сто происхо́дит по́сле о́чень пло́хого результа́та?", "Was passiert oft nach einem sehr schlechten Ergebnis?", ("Сле́дующий результа́т лу́чше.", "Das nächste Ergebnis ist besser."), [("Сле́дующий ещё ху́же.", "Das nächste ist noch schlechter.", "Nach einem Extrem liegt das nächste meist näher am Mittel."), ("Результа́тов бо́льше нет.", "Es gibt keine Ergebnisse mehr.", "Messen kann man weiter.")]),
         ], ordnen=[2, 3, 5, 7, 8]),
]

REGEL = ("<p><b>Komparativ:</b> <b>бо́льше, ме́ньше, лу́чше, ху́же</b> + <b>чем</b> (als): Пе́рвая гру́ппа лу́чше, чем втора́я.</p>")

UEBUNGEN = [
    dict(id="h_vergleich", titel="Besser als …", zeichen="🎲", art="luecke", regel=REGEL, runde=5, aufgaben=[
        _l("Пе́рвая гру́ппа … , чем втора́я.", "Die erste Gruppe ist besser als die zweite.", "лу́чше", "Steigerung von хоро́ший: лу́чше.", ("хорошо́", "gut", "Das ist die Grundstufe."), ("лу́чший", "der beste", "Adjektivform, hier braucht man den Komparativ.")),
        _l("Семь … , чем пять.", "Sieben ist mehr als fünf.", "бо́льше", "Steigerung von мно́го: бо́льше.", ("мно́го", "viel", "Grundstufe."), ("ме́ньше", "weniger", "Falsche Richtung.")),
        _l("Три … , чем пять.", "Drei ist weniger als fünf.", "ме́ньше", "Steigerung von ма́ло: ме́ньше.", ("ма́ло", "wenig", "Grundstufe."), ("бо́льше", "mehr", "Falsche Richtung.")),
        _l("Сего́дня результа́т … , чем вчера́.", "Heute ist das Ergebnis schlechter als gestern.", "ху́же", "Steigerung von плохо́й: ху́же.", ("пло́хо", "schlecht", "Grundstufe."), ("лу́чше", "besser", "Falsche Richtung.")),
        _l("Ра́зница мо́жет быть ….", "Der Unterschied kann zufällig sein.", "случа́йной", "быть + Instrumental: случа́йной.", ("случа́йная", "zufällig", "Nach быть im Infinitiv steht meist der Instrumental."), ("случа́йно", "zufällig (Adverb)", "Ein Adverb beschreibt das Verb, nicht die Sache.")),
    ]),
]
