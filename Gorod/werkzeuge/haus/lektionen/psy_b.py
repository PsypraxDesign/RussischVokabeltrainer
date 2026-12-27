"""Kurs B «Биологи́ческая психоло́гия» – Labor. Belege: werkzeuge/psychologie/plan.md, Abschnitt „Kurstexte Labor“."""
# Platzhalter (siehe psy_a2.py): mozg = Gehirnmodell · stange = Eisenstange (Zeichnung) · schaedel = Schädelzeichnung · bett = Schlaf-Schild
BLICK = dict(mozg="mozg", stange="prut", schaedel="cherep", bett="podushka")
WER = dict(prof="professor", assistent="laborant", studentin="studentka")

DEW = ["Wikipedia de: Phineas Gage", "https://de.wikipedia.org/wiki/Phineas_Gage"]
ENW = ["Wikipedia en: Phineas Gage", "https://en.wikipedia.org/wiki/Phineas_Gage"]

def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d

LEKTIONEN = [
    dict(id="psy_b", ru="Мозг и поведе́ние", de="Gehirn und Verhalten", zeichen="🧠", thema="Der Unfall des Phineas Gage und was man daraus (nicht) folgern kann", quellen=[DEW, ENW],
         hinweis="Wie stark und wie dauerhaft sich Gages Wesen änderte, ist umstritten; spätere Forschung hält die ältesten Schilderungen für übertrieben.",
         szenen=[
             dict(ru="Наш мозг управля́ет те́лом и поведе́нием.", de="Unser Gehirn steuert den Körper und das Verhalten.", wer=WER["prof"], blick=BLICK["mozg"]),
             dict(ru="Он состои́т из нейро́нов.", de="Es besteht aus Neuronen.", wer=WER["assistent"], blick=BLICK["mozg"]),
             dict(ru="Ло́бные до́ли помога́ют плани́ровать.", de="Die Stirnlappen helfen beim Planen.", wer=WER["assistent"]),
             dict(ru="В 1848 году́ с Фи́неасом Ге́йджем случи́лось несча́стье.", de="1848 geschah Phineas Gage ein Unglück.", wer=WER["prof"]),
             dict(ru="Он рабо́тал на стро́йке желе́зной доро́ги.", de="Er arbeitete beim Bau einer Eisenbahn.", wer=WER["prof"]),
             dict(ru="По́сле взры́ва желе́зный прут прошёл че́рез его́ го́лову.", de="Nach einer Sprengung schoss eine Eisenstange durch seinen Kopf.", wer=WER["assistent"], blick=BLICK["stange"]),
             dict(ru="Ге́йдж вы́жил и уже́ че́рез не́сколько мину́т говори́л.", de="Gage überlebte und sprach schon nach wenigen Minuten wieder.", wer=WER["studentin"], blick=BLICK["schaedel"]),
             dict(ru="Говоря́т, по́сле э́того он измени́лся.", de="Man sagt, danach habe er sich verändert.", wer=WER["prof"]),
             dict(ru="Наско́лько си́льно и надо́лго ли – учёные спо́рят.", de="Wie stark und wie lange, darüber streiten die Forscher.", wer=WER["prof"], blick=BLICK["schaedel"]),
             dict(ru="Ещё ва́жны сон и споко́йствие: стресс меша́ет мо́згу.", de="Wichtig sind auch Schlaf und Ruhe: Stress stört das Gehirn.", wer=WER["prof"], blick=BLICK["bett"]),
         ],
         fragen=[
             ("Из чего́ состои́т мозг?", "Woraus besteht das Gehirn?", ("Из нейро́нов.", "Aus Neuronen."), [("Из воды́ и со́ли.", "Aus Wasser und Salz.", "Wasser ist drin, aber gefragt sind die Zellen."), ("Из косте́й.", "Aus Knochen.", "Knochen bilden den Schädel.")]),
             ("Что случи́лось с Ге́йджем?", "Was geschah mit Gage?", ("Желе́зный прут прошёл че́рез го́лову.", "Eine Eisenstange ging durch seinen Kopf."), [("Он упа́л с по́езда.", "Er fiel vom Zug.", "Er arbeitete beim Bau, es war eine Sprengung."), ("Он заболе́л гри́ппом.", "Er bekam Grippe.", "Es war ein Unfall.")]),
             ("Что пра́вильно сказа́ть о его́ хара́ктере?", "Was kann man richtig über seinen Charakter sagen?", ("Учёные ещё спо́рят об э́том.", "Die Forscher streiten noch darüber."), [("Он ничу́ть не измени́лся.", "Er hat sich gar nicht verändert.", "Berichte sprechen von Veränderungen; strittig sind Ausmaß und Dauer."), ("Он навсегда́ стал злым.", "Er wurde für immer böse.", "Spätere Forschung zieht das in Zweifel.")]),
             ("Что меша́ет мо́згу?", "Was stört das Gehirn?", ("Стресс.", "Stress."), [("Сон.", "Schlaf.", "Schlaf hilft."), ("Споко́йствие.", "Ruhe.", "Ruhe hilft ebenfalls.")]),
         ], ordnen=[1, 4, 5, 6, 8]),
]

REGEL = ("<p><b>Genitiv – wessen?</b> кора́ <b>мо́зга</b>, рабо́та <b>нейро́нов</b>. <b>управля́ть + Instrumental:</b> мозг управля́ет <b>те́лом</b>. "
         "<b>меша́ть + Dativ:</b> стресс меша́ет <b>мо́згу</b>.</p>")

UEBUNGEN = [
    dict(id="b_fall", titel="Welcher Fall beim Gehirn?", zeichen="🧠", art="luecke", regel=REGEL, runde=5, aufgaben=[
        _l("Мозг управля́ет ….", "Das Gehirn steuert den Körper.", "те́лом", "управля́ть + Instrumental: те́лом.", ("те́ло", "der Körper", "Akkusativ; управля́ть verlangt den Instrumental."), ("те́лу", "dem Körper", "Dativ.")),
        _l("Стресс меша́ет ….", "Stress stört das Gehirn.", "мо́згу", "меша́ть + Dativ: мо́згу.", ("мозг", "das Gehirn", "меша́ть verlangt den Dativ."), ("мо́згом", "mit dem Gehirn", "Instrumental.")),
        _l("Кора́ … о́чень то́нкая.", "Die Rinde des Gehirns ist sehr dünn.", "мо́зга", "Wessen Rinde? Genitiv: мо́зга.", ("мозг", "das Gehirn", "Nominativ."), ("мо́згу", "dem Gehirn", "Dativ.")),
        _l("Мозг состои́т из ….", "Das Gehirn besteht aus Neuronen.", "нейро́нов", "из + Genitiv Mehrzahl: -ов.", ("нейро́ны", "die Neuronen", "Nach из steht der Genitiv."), ("нейро́нами", "mit Neuronen", "Instrumental.")),
        _l("Прут прошёл че́рез его́ ….", "Die Stange ging durch seinen Kopf.", "го́лову", "че́рез + Akkusativ: го́лову.", ("голова́", "der Kopf", "Grundform."), ("голове́", "im Kopf", "Präpositiv/Dativ.")),
    ]),
]
