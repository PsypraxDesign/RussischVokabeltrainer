"""Kurs F: Klinische Psychologie und Psychotherapie (Beratungszimmer). Belege: psychologie/plan.md [20], [21]. Erfundenes Erstgespräch ohne Diagnose und ohne Fallgeschichte."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="psikholog", stud="klient")
BLICK = dict(stul="kreslo", stol="stol", chasy="chasy")

QUELLEN = [["Wikipedia ru: Мясищев", "https://ru.wikipedia.org/wiki/Мясищев,_Владимир_Николаевич"],
           ["Wikipedia ru: Карвасарский", "https://ru.wikipedia.org/wiki/Карвасарский,_Борис_Дмитриевич"]]

QUELLEN2 = [["APA: Recognition of Psychotherapy Effectiveness (2012)", "https://www.apa.org/about/policy/resolution-psychotherapy"],
            ["Wikipedia de: Kognitive Verhaltenstherapie", "https://de.wikipedia.org/wiki/Kognitive_Verhaltenstherapie"],
            ["Wikipedia de: Klientenzentrierte Psychotherapie", "https://de.wikipedia.org/wiki/Personzentrierte_Psychotherapie"]]

LEKTIONEN = [
    dict(id="psy_f", ru="Пе́рвая бесе́да", de="Das erste Gespräch", zeichen="🛋️",
         thema="Rahmen, Schweigepflicht, Ziele – ein erfundenes Beispiel", quellen=QUELLEN,
         szenen=[
             dict(ru="Здра́вствуйте. Проходи́те, сади́тесь, пожа́луйста.", de="Guten Tag. Kommen Sie herein, setzen Sie sich bitte.", wer=FIG["prof"], blick=BLICK["stul"]),
             dict(ru="Спаси́бо. Я немно́го волну́юсь.", de="Danke. Ich bin etwas aufgeregt.", wer=FIG["stud"]),
             dict(ru="Э́то норма́льно. Обрати́ться за по́мощью – не сты́дно.", de="Das ist normal. Sich Hilfe zu holen ist keine Schande.", wer=FIG["prof"]),
             dict(ru="На́ша бесе́да дли́тся пятьдеся́т мину́т.", de="Unser Gespräch dauert fünfzig Minuten.", wer=FIG["prof"], blick=BLICK["chasy"]),
             dict(ru="Всё, что вы говори́те, остаётся ме́жду на́ми.", de="Alles, was Sie sagen, bleibt unter uns.", wer=FIG["prof"]),
             dict(ru="Но е́сли есть опа́сность для жи́зни, я должна́ де́йствовать.", de="Aber wenn Lebensgefahr besteht, muss ich handeln.", wer=FIG["prof"]),
             dict(ru="Поня́тно. А что мне расска́зывать?", de="Verstehe. Und was soll ich erzählen?", wer=FIG["stud"]),
             dict(ru="Что сейча́с для вас са́мое ва́жное?", de="Was ist für Sie im Moment das Wichtigste?", wer=FIG["prof"], blick=BLICK["stol"]),
             dict(ru="Я хоте́л бы лу́чше спать и ме́ньше трево́житься.", de="Ich würde gern besser schlafen und mich weniger sorgen.", wer=FIG["stud"]),
             dict(ru="Дава́йте вме́сте поду́маем о на́ших це́лях.", de="Lassen Sie uns gemeinsam über unsere Ziele nachdenken.", wer=FIG["prof"], blick=BLICK["stol"]),
         ],
         fragen=[
             ("Ско́лько дли́тся бесе́да?", "Wie lange dauert das Gespräch?", ("Пятьдеся́т мину́т.", "Fünfzig Minuten."),
              [("Пять мину́т.", "Fünf Minuten.", "Hör noch einmal den Satz mit der Uhr."), ("Два часа́.", "Zwei Stunden.", "Hör noch einmal den Satz mit der Uhr.")]),
             ("Когда́ терапе́вт до́лжен де́йствовать?", "Wann muss der Therapeut handeln?", ("Е́сли есть опа́сность для жи́зни.", "Wenn Lebensgefahr besteht."),
              [("Е́сли идёт дождь.", "Wenn es regnet.", "Es geht um eine Ausnahme von der Schweigepflicht."), ("Ка́ждый раз.", "Jedes Mal.", "Sonst gilt die Schweigepflicht.")]),
             ("Чего́ хо́чет посети́тель?", "Was möchte der Besucher?", ("Лу́чше спать и ме́ньше трево́житься.", "Besser schlafen und sich weniger sorgen."),
              [("Нау́читься пла́вать.", "Schwimmen lernen.", "Davon ist nicht die Rede."), ("Купи́ть кре́сло.", "Einen Sessel kaufen.", "Davon ist nicht die Rede.")]),
         ], ordnen=[1, 3, 4, 8, 10]),
    dict(id="psy_f2", ru="Что тако́е клини́ческая психоло́гия?", de="Was ist klinische Psychologie?", zeichen="🧭",
         thema="Gegenstand, die großen Therapierichtungen und die Frage der Wirksamkeit", quellen=QUELLEN2,
         szenen=[
             dict(ru="Клини́ческая психоло́гия изуча́ет психи́ческие тру́дности и по́мощь при них.", de="Die klinische Psychologie erforscht seelische Schwierigkeiten und die Hilfe dabei.", wer=FIG["prof"], blick=BLICK["stul"]),
             dict(ru="Она́ занима́ется диагно́стикой, лече́нием и профила́ктикой.", de="Sie befasst sich mit Diagnostik, Behandlung und Vorbeugung.", wer=FIG["prof"], blick=BLICK["stol"]),
             dict(ru="Психоана́лиз и́щет неосо́знанные конфли́кты.", de="Die Psychoanalyse sucht unbewusste Konflikte.", wer=FIG["prof"]),
             dict(ru="В поведе́нческой терапи́и челове́к постепе́нно встреча́ется с тем, чего́ бои́тся: э́то экспози́ция.", de="In der Verhaltenstherapie begegnet man schrittweise dem, wovor man Angst hat: Das ist Exposition.", wer=FIG["prof"]),
             dict(ru="Когнити́вная терапи́я Бе́ка проверя́ет мы́сли, кото́рые меша́ют жить.", de="Becks kognitive Therapie prüft Gedanken, die das Leben erschweren.", wer=FIG["prof"]),
             dict(ru="А что у Ро́джерса?", de="Und was ist bei Rogers?", wer=FIG["stud"]),
             dict(ru="У Ро́джерса гла́вное – эмпа́тия, по́длинность и приня́тие клие́нта.", de="Bei Rogers sind Empathie, Echtheit und das Annehmen des Klienten das Wichtigste.", wer=FIG["prof"], blick=BLICK["stul"]),
             dict(ru="А отку́да мы зна́ем, что терапи́я помога́ет?", de="Und woher wissen wir, dass Therapie hilft?", wer=FIG["stud"]),
             dict(ru="Э́то проверя́ют в иссле́дованиях, наприме́р сра́внивают гру́ппы.", de="Das prüft man in Studien, zum Beispiel vergleicht man Gruppen.", wer=FIG["prof"], blick=BLICK["chasy"]),
             dict(ru="В сре́днем психотерапи́я помога́ет, но не всем одина́ково.", de="Im Durchschnitt hilft Psychotherapie, aber nicht allen gleich.", wer=FIG["prof"]),
         ],
         fragen=[
             ("Что де́лают в экспози́ции?", "Was tut man bei der Exposition?", ("Постепе́нно встреча́ются с тем, чего́ боя́тся.", "Man begegnet schrittweise dem, wovor man Angst hat."),
              [("Толку́ют сны.", "Man deutet Träume.", "Träume deuten gehört zur Psychoanalyse."), ("Избега́ют стра́ха.", "Man meidet die Angst.", "Gerade nicht: Man geht schrittweise darauf zu.")]),
             ("Что гла́вное у Ро́джерса?", "Was ist bei Rogers das Wichtigste?", ("Эмпа́тия и приня́тие.", "Empathie und Annehmen."),
              [("Наказа́ние.", "Bestrafung.", "Davon ist nicht die Rede."), ("Гипно́з.", "Hypnose.", "Davon ist nicht die Rede.")]),
             ("Как проверя́ют, помога́ет ли терапи́я?", "Wie prüft man, ob Therapie hilft?", ("В иссле́дованиях.", "In Studien."),
              [("По гороско́пу.", "Nach dem Horoskop.", "Wirksamkeit prüft man wissenschaftlich."), ("По цве́ту кре́сла.", "Nach der Farbe des Sessels.", "Wirksamkeit prüft man wissenschaftlich.")]),
         ], ordnen=[1, 3, 4, 7, 10]),
]


def _l(text, de, richtig, erkl, *falsch):
    return dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])


UEBUNGEN = [
    dict(id="psy_f", titel="Offene Fragen", zeichen="❓", art="luecke", runde=6,
         regel="<p><b>говори́ть, ду́мать о</b> + Präpositiv; <b>помога́ть</b> + Dativ. Höfliche Bitte: <b>Дава́йте …</b></p>",
         aufgaben=[
             _l("Что сейча́с для вас са́мое …?", "Was ist für Sie im Moment das Wichtigste?", "ва́жное", "са́мое + sächliche Form.",
                ("ва́жный", "der wichtige", "са́мое verlangt die sächliche Form."), ("ва́жная", "die wichtige", "са́мое verlangt die sächliche Form.")),
             _l("Дава́йте поду́маем о ….", "Lassen Sie uns über die Ziele nachdenken.", "це́лях", "о + Präpositiv Mehrzahl: -ях.",
                ("це́ли", "Ziele", "Nach о steht der Präpositiv."), ("це́лям", "den Zielen", "Das ist der Dativ.")),
             _l("Я хочу́ помо́чь ….", "Ich möchte Ihnen helfen.", "вам", "помо́чь кому́: Dativ.",
                ("вас", "Sie (Akk.)", "помо́чь verlangt den Dativ."), ("вы", "Sie (Nom.)", "Das Objekt steht im Dativ.")),
             _l("Мне ка́жется, вы немно́го ….", "Mir scheint, Sie sind etwas aufgeregt.", "волну́етесь", "вы + 2. Person Mehrzahl, mit -сь.",
                ("волну́юсь", "ich bin aufgeregt", "Das ist die 1. Person."), ("волну́ется", "er ist aufgeregt", "Zu вы gehört die Endung der 2. Person Mehrzahl.")),
             _l("Мы говори́м о ….", "Wir sprechen über Ihre Beziehungen.", "ва́ших отноше́ниях", "о + Präpositiv.",
                ("ва́ши отноше́ния", "Ihre Beziehungen", "Nach о steht der Präpositiv."), ("ва́шими отноше́ниями", "mit Ihren Beziehungen", "Das ist der Instrumental.")),
             _l("Всё остаётся ме́жду ….", "Alles bleibt unter uns.", "на́ми", "ме́жду + Instrumental.",
                ("нас", "uns (Akk./Gen.)", "ме́жду braucht den Instrumental."), ("нам", "uns (Dativ)", "ме́жду braucht den Instrumental.")),
         ]),
]
