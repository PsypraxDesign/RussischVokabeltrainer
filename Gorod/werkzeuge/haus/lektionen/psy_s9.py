"""Spezialkurs S9: Пётр Гальпе́рин – etappenweise Bildung geistiger Handlungen (Seminarraum). Belege: psychologie/plan.md [13] und Nachträge (БРЭ). Das Rechenbeispiel ist ein eigenes Lehrbeispiel, kein Versuch Galperins."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(portret="plakat", doska="doska", igrushka="kubiki")

QUELLEN = [["БРЭ: Теория поэтапного формирования", "https://bigenc.ru/c/teoriia-planomerno-poetapnogo-formirovaniia-umstvennykh-deistvii-i-poniatii-gal-perina-c90803"],
           ["МГПУ: Система П. Я. Гальперина", "https://www.mgpu.ru/wp-content/uploads/2022/07/Sistema-P.-YA.-Galperina.pdf"],
           ["Wikipedia ru: Гальперин", "https://ru.wikipedia.org/wiki/Гальперин,_Пётр_Яковлевич"]]

LEKTIONEN = [
    dict(id="psy_s9", ru="Гальпе́рин: шаг за ша́гом", de="Galperin: Schritt für Schritt", zeichen="🪜",
         thema="Wie aus einer Handlung mit Dingen ein Gedanke wird", quellen=QUELLEN,
         szenen=[
             dict(ru="Пётр Я́ковлевич Гальпе́рин изуча́л, как мы у́чимся ду́мать.", de="Pjotr Jakowlewitsch Galperin erforschte, wie wir denken lernen.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="По его́ тео́рии, у́мственное де́йствие формиру́ется по эта́пам.", de="Nach seiner Theorie bildet sich eine geistige Handlung in Etappen.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Снача́ла ребёнок до́лжен поня́ть, что и как де́лать.", de="Zuerst muss das Kind verstehen, was es wie zu tun hat.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Э́то называ́ют ориентиро́вкой.", de="Das nennt man Orientierung.", wer=FIG["prof"]),
             dict(ru="Пото́м он счита́ет на предме́тах, наприме́р на ку́биках.", de="Dann zählt es an Gegenständen, zum Beispiel an Würfeln.", wer=FIG["prof"], blick=BLICK["igrushka"]),
             dict(ru="Пото́м он говори́т всё вслух, уже́ без ку́биков.", de="Dann sagt es alles laut, schon ohne Würfel.", wer=FIG["prof"]),
             dict(ru="А пото́м про себя́?", de="Und dann leise für sich?", wer=FIG["stud"]),
             dict(ru="Да, он говори́т про себя́.", de="Ja, es spricht innerlich.", wer=FIG["prof"]),
             dict(ru="Наконе́ц де́йствие идёт бы́стро, в уме́.", de="Zuletzt läuft die Handlung schnell im Kopf ab.", wer=FIG["prof"]),
             dict(ru="Э́тот приме́р со счётом приду́мали мы, что́бы всё бы́ло поня́тно.", de="Dieses Rechenbeispiel haben wir erdacht, damit alles verständlich ist.", wer=FIG["prof"], blick=BLICK["doska"]),
         ],
         fragen=[
             ("Что быва́ет снача́ла?", "Was kommt zuerst?", ("Ориентиро́вка.", "Die Orientierung."),
              [("Счёт в уме́.", "Kopfrechnen.", "Das ist erst am Ende."), ("Переры́в.", "Eine Pause.", "Zuerst muss das Kind die Aufgabe verstehen.")]),
             ("На чём счита́ет ребёнок?", "Woran zählt das Kind?", ("На ку́биках.", "An Würfeln."),
              [("На ста́ром компью́тере.", "An einem alten Computer.", "Gemeint sind Gegenstände zum Anfassen."), ("На кры́ше.", "Auf dem Dach.", "Hör noch einmal den Satz über die Gegenstände.")]),
             ("Как идёт де́йствие наконе́ц?", "Wie läuft die Handlung zuletzt ab?", ("Бы́стро, в уме́.", "Schnell, im Kopf."),
              [("Ме́дленно, на ку́биках.", "Langsam, an Würfeln.", "Das ist eine frühe Etappe."), ("Гро́мко и ме́дленно.", "Laut und langsam.", "Am Ende braucht man die laute Sprache nicht mehr.")]),
         ], ordnen=[1, 3, 5, 6, 9]),
]


UEBUNGEN = [
    dict(id="psy_s9", titel="Zuerst – dann – zuletzt", zeichen="🔢", art="paare", runde=4,
         regel="<p><b>снача́ла</b> zuerst, <b>пото́м</b> dann, <b>наконе́ц</b> schließlich. <b>вслух</b> laut, <b>про себя́</b> leise für sich, <b>в уме́</b> im Kopf.</p>",
         aufgaben=[
             dict(titel="Wie man spricht und rechnet", paare=[["вслух", "laut hörbar"], ["про себя́", "leise für sich"], ["в уме́", "im Kopf"], ["на ку́биках", "an Würfeln"], ["шаг за ша́гом", "Schritt für Schritt"]]),
             dict(titel="Die Reihenfolge", paare=[["снача́ла", "zuerst"], ["пото́м", "dann"], ["наконе́ц", "schließlich"], ["уже́", "schon"], ["бы́стро", "schnell"]]),
         ]),
]
