"""Kurs A6 «Мотива́ция» (Motivation) – Labor. Belege: werkzeuge/psychologie/plan.md, Abschnitt „Kurstexte Labor“."""
# Platzhalter (siehe psy_a2.py): sweet = Süßigkeit auf dem Teller · uhr = Uhr · ziel = Zielscheibe/Schild · kind = Spielzeug
BLICK = dict(sweet="zefir", uhr="chasy", ziel="mishen", kind="zefir")
WER = dict(prof="professor", assistent="laborant", studentin="studentka")

DEW = ["Wikipedia de: Belohnungsaufschub", "https://de.wikipedia.org/wiki/Belohnungsaufschub"]
ENW = ["Wikipedia en: Stanford marshmallow experiment", "https://en.wikipedia.org/wiki/Stanford_marshmallow_experiment"]

def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d

LEKTIONEN = [
    dict(id="psy_a6", ru="Мотива́ция", de="Die Motivation", zeichen="🎯", thema="Ziele, Wünsche – und der Marshmallow-Versuch mit seiner Einschränkung", quellen=[DEW, ENW],
         hinweis="Eine Replikation von 2018 mit rund 900 Kindern fand deutlich schwächere Zusammenhänge als die früheren Studien; eine Nachuntersuchung von 2024 fand kaum Vorhersagekraft für das Erwachsenenleben. Der Leitsatz am Ende ist eine Ermutigung, kein Befund.",
         szenen=[
             dict(ru="Заче́м вы у́чите ру́сский язы́к?", de="Wozu lernen Sie Russisch?", wer=WER["prof"], blick=BLICK["ziel"]),
             dict(ru="Я хочу́ чита́ть ру́сские кни́ги.", de="Ich will russische Bücher lesen.", wer=WER["studentin"]),
             dict(ru="Цель и жела́ние даю́т нам си́лу.", de="Ziel und Wunsch geben uns Kraft.", wer=WER["prof"], blick=BLICK["ziel"]),
             dict(ru="В конце́ 1960-х годо́в психо́лог Уо́лтер Мише́ль провёл о́пыты с детьми́.", de="Ende der 1960er Jahre führte der Psychologe Walter Mischel Versuche mit Kindern durch.", wer=WER["assistent"]),
             dict(ru="Пе́ред ребёнком лежи́т сла́дость.", de="Vor dem Kind liegt eine Süßigkeit.", wer=WER["assistent"], blick=BLICK["sweet"]),
             dict(ru="Е́сли подожда́ть, мо́жно получи́ть две.", de="Wenn man wartet, kann man zwei bekommen.", wer=WER["assistent"], blick=BLICK["uhr"]),
             dict(ru="Одни́ де́ти жда́ли, други́е е́ли сра́зу.", de="Manche Kinder warteten, andere aßen sofort.", wer=WER["assistent"], blick=BLICK["sweet"]),
             dict(ru="До́лго ду́мали: кто ждёт, тот успе́шен в жи́зни.", de="Lange dachte man: Wer warten kann, hat Erfolg im Leben.", wer=WER["prof"]),
             dict(ru="Но но́вый о́пыт показа́л: связь гора́здо слабе́е.", de="Aber eine neue Untersuchung zeigte: Der Zusammenhang ist viel schwächer.", wer=WER["studentin"]),
             dict(ru="Мно́гое зави́сит от семьи́ и от дове́рия.", de="Vieles hängt von der Familie und vom Vertrauen ab.", wer=WER["prof"]),
             dict(ru="Мы де́лаем бо́льше, когда́ ви́дим смысл.", de="Wir tun mehr, wenn wir einen Sinn sehen.", wer=WER["prof"]),
         ],
         fragen=[
             ("Что лежа́ло пе́ред ребёнком?", "Was lag vor dem Kind?", ("Сла́дость.", "Eine Süßigkeit."), [("Кни́га.", "Ein Buch.", "Es ging um Essen und Warten."), ("Де́ньги.", "Geld.", "Die Belohnung war etwas Süßes.")]),
             ("Что получа́ет тот, кто ждёт?", "Was bekommt, wer wartet?", ("Две.", "Zwei."), [("Ничего́.", "Nichts.", "Warten sollte belohnt werden."), ("Одну́.", "Eine.", "Eine hat er auch, wenn er nicht wartet.")]),
             ("Что показа́л но́вый о́пыт?", "Was zeigte die neue Untersuchung?", ("Связь гора́здо слабе́е.", "Der Zusammenhang ist viel schwächer."), [("Связь о́чень си́льная.", "Der Zusammenhang ist sehr stark.", "Gerade das hielt der Nachprüfung nicht stand."), ("Де́ти не ждут никогда́.", "Kinder warten nie.", "Einige warteten durchaus.")]),
             ("Когда́ мы де́лаем бо́льше?", "Wann tun wir mehr?", ("Когда́ ви́дим смысл.", "Wenn wir einen Sinn sehen."), [("Когда́ мы уста́ли.", "Wenn wir müde sind.", "Müdigkeit bremst eher."), ("Когда́ никто́ не ви́дит.", "Wenn niemand zusieht.", "Davon war nicht die Rede.")]),
         ], ordnen=[3, 4, 5, 6, 9]),
]

REGEL = ("<p><b>хоте́ть</b> + Infinitiv: я хочу́ чита́ть. <b>хоте́ть</b> + Akkusativ: хочу́ сла́дость. "
         "<b>что́бы</b> + Infinitiv = um zu: ждать, что́бы получи́ть две.</p><p><b>е́сли</b> + Infinitiv: е́сли подожда́ть – wenn man wartet.</p>")

UEBUNGEN = [
    dict(id="a6_wollen", titel="Wollen und warten", zeichen="🎯", art="bauen", runde=5, regel=REGEL, aufgaben=[
        dict(ru="Ребёнок хо́чет сла́дость.", de="Das Kind will eine Süßigkeit.", dazu=["хочу́"], erkl="ребёнок ist „er“, also хо́чет."),
        dict(ru="Он ждёт, что́бы получи́ть две.", de="Er wartet, um zwei zu bekommen.", dazu=["получа́ет"], erkl="что́бы + Infinitiv: получи́ть."),
        dict(ru="Я хочу́ чита́ть ру́сские кни́ги.", de="Ich will russische Bücher lesen.", dazu=["чита́ю"], auch=["Я хочу́ ру́сские кни́ги чита́ть."], erkl="Nach хочу́ der Infinitiv."),
        dict(ru="Мы ви́дим цель и идём вперёд.", de="Wir sehen das Ziel und gehen vorwärts.", dazu=["ви́дит"], erkl="Zu мы gehört ви́дим."),
        dict(ru="Е́сли подожда́ть, мо́жно получи́ть бо́льше.", de="Wenn man wartet, kann man mehr bekommen.", dazu=["ждёт"], erkl="е́сли + Infinitiv: „wenn man …“."),
    ]),
]
