"""Kurs A1 «Восприя́тие» (Wahrnehmung) – Labor. Belege: werkzeuge/psychologie/plan.md, Abschnitt „Kurstexte Labor“."""
# Platzhalter (siehe psy_a2.py): bild = Wandbild/Schirm · ball = Ball · gorilla = gemaltes Gorillakostüm · auge = Augenmodell · karten = Kippbild-Karten
BLICK = dict(bild="takhistoskop", ball="myach", gorilla="gorilla", auge="glaz", karten="kartochki")
WER = dict(prof="professor", assistent="laborant", studentin="studentka")

DEW = ["Wikipedia de: Unaufmerksamkeitsblindheit", "https://de.wikipedia.org/wiki/Unaufmerksamkeitsblindheit"]
ENW = ["Wikipedia en: Inattentional blindness", "https://en.wikipedia.org/wiki/Inattentional_blindness"]

def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d

LEKTIONEN = [
    dict(id="psy_a1", ru="Восприя́тие", de="Die Wahrnehmung", zeichen="👁️", thema="Was wir übersehen, während wir genau hinschauen", quellen=[DEW, ENW],
         hinweis="Gorilla-Versuch: Simons und Chabris, 1999. Etwa die Hälfte der Zuschauer, die Ballpässe zählten, bemerkte die Figur nicht; je nach Bedingung schwankt der Anteil.",
         szenen=[
             dict(ru="Что вы сейча́с ви́дите?", de="Was sehen Sie gerade?", wer=WER["prof"], blick=BLICK["bild"]),
             dict(ru="Мы ви́дим не всё, что пе́ред на́ми.", de="Wir sehen nicht alles, was vor uns ist.", wer=WER["prof"], blick=BLICK["auge"]),
             dict(ru="Внима́ние выбира́ет гла́вное.", de="Die Aufmerksamkeit wählt das Wichtige aus.", wer=WER["prof"]),
             dict(ru="Есть знамени́тый о́пыт с мячо́м.", de="Es gibt einen berühmten Versuch mit einem Ball.", wer=WER["assistent"], blick=BLICK["ball"]),
             dict(ru="Лю́ди смо́трят фильм и счита́ют переда́чи мяча́.", de="Die Leute sehen einen Film und zählen die Ballpässe.", wer=WER["assistent"], blick=BLICK["bild"]),
             dict(ru="В э́то вре́мя по за́лу идёт челове́к в костю́ме гори́ллы.", de="Währenddessen geht ein Mensch im Gorillakostüm durch den Raum.", wer=WER["assistent"], blick=BLICK["gorilla"]),
             dict(ru="Приме́рно полови́на зри́телей его́ не замеча́ет.", de="Etwa die Hälfte der Zuschauer bemerkt ihn nicht.", wer=WER["prof"], blick=BLICK["gorilla"]),
             dict(ru="Не мо́жет быть! Я бы то́чно заме́тила!", de="Das kann nicht sein! Ich hätte ihn bestimmt bemerkt!", wer=WER["studentin"]),
             dict(ru="Так ду́мают мно́гие.", de="So denken viele.", wer=WER["prof"]),
             dict(ru="Гла́за смо́трят, а внима́ние за́нято.", de="Die Augen schauen, aber die Aufmerksamkeit ist beschäftigt.", wer=WER["prof"], blick=BLICK["auge"]),
             dict(ru="Поэ́тому за рулём не на́до смотре́ть в телефо́н.", de="Deshalb sollte man am Steuer nicht aufs Telefon schauen.", wer=WER["prof"]),
         ],
         fragen=[
             ("Что де́лают зри́тели в о́пыте?", "Was tun die Zuschauer im Versuch?", ("Счита́ют переда́чи.", "Sie zählen die Pässe."), [("Счита́ют гори́лл.", "Sie zählen Gorillas.", "Von einem Gorilla weiß vorher niemand."), ("Игра́ют в мяч.", "Sie spielen Ball.", "Sie sehen nur zu und zählen.")]),
             ("Кто идёт по за́лу?", "Wer geht durch den Raum?", ("Челове́к в костю́ме гори́ллы.", "Ein Mensch im Gorillakostüm."), [("Настоя́щая гори́лла.", "Ein echter Gorilla.", "Es ist ein verkleideter Mensch: в костю́ме."), ("Профе́ссор с мячо́м.", "Die Professorin mit einem Ball.", "Hör den sechsten Satz noch einmal.")]),
             ("Почему́ лю́ди не замеча́ют гори́ллу?", "Warum bemerken die Leute den Gorilla nicht?", ("Их внима́ние за́нято.", "Ihre Aufmerksamkeit ist beschäftigt."), [("Они́ закры́ли глаза́.", "Sie haben die Augen geschlossen.", "Die Augen sind offen und auf den Film gerichtet."), ("Фильм сли́шком тёмный.", "Der Film ist zu dunkel.", "Es liegt nicht am Licht.")]),
             ("Ско́лько зри́телей не замеча́ют его́?", "Wie viele Zuschauer bemerken ihn nicht?", ("Приме́рно полови́на.", "Etwa die Hälfte."), [("Никто́.", "Niemand.", "Dann wäre der Versuch nicht berühmt."), ("Все.", "Alle.", "Manche sehen ihn durchaus.")]),
         ], ordnen=[2, 4, 5, 6, 7]),
]

REGEL = ("<p><b>ви́деть</b> / <b>слы́шать</b> – wahrnehmen; <b>смотре́ть</b> / <b>слу́шать</b> – die Sinne gezielt auf etwas richten. "
         "Akkusativ: wen oder was?</p><p><b>не</b> + Verb + Genitiv ist möglich: не ви́дит гори́ллы.</p>")

UEBUNGEN = [
    dict(id="a1_sehen", titel="Sehen oder schauen?", zeichen="👁️", art="luecke", regel=REGEL, runde=5, aufgaben=[
        _l("Мы … фильм.", "Wir sehen (uns) einen Film an.", "смо́трим", "Gezielt ansehen: смотре́ть фильм.", ("ви́дим", "wir sehen", "ви́деть фильм sagt man, wenn man ihn schon kennt: Я ви́дел э́тот фильм."), ("слы́шим", "wir hören", "Ein Film wird angesehen.")),
        _l("Я … гори́ллу!", "Ich sehe einen Gorilla!", "ви́жу", "Wahrgenommen: ви́деть. я → ви́жу.", ("смотрю́", "ich schaue", "смотре́ть braucht на: смотрю́ на гори́ллу."), ("ви́дит", "er/sie sieht", "Zum Subjekt я gehört ви́жу.")),
        _l("Зри́тели не замеча́ют ….", "Die Zuschauer bemerken den Gorilla nicht.", "гори́ллу", "замеча́ть кого́? Akkusativ: гори́лла → гори́ллу.", ("гори́лла", "der Gorilla", "Das ist der Nominativ."), ("гори́ллой", "mit dem Gorilla", "Instrumental.")),
        _l("Мы ви́дим не всё, что пе́ред ….", "Wir sehen nicht alles, was vor uns ist.", "на́ми", "пе́ред + Instrumental: мы → на́ми.", ("нас", "uns (Akk./Gen.)", "пе́ред verlangt den Instrumental."), ("нам", "uns (Dativ)", "Das ist der Dativ.")),
        _l("Внима́ние выбира́ет ….", "Die Aufmerksamkeit wählt das Wichtige.", "гла́вное", "Sächlich, Akkusativ = Nominativ: гла́вное.", ("гла́вный", "der Haupt-", "Männlich; „das Wichtige“ ist sächlich."), ("гла́вным", "dem Wichtigen", "Instrumental oder Dativ.")),
    ]),
]
