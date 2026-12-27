"""Kurs G «Психодиагно́стика» – Labor. Belege: werkzeuge/psychologie/plan.md, Abschnitt „Kurstexte Labor“. Keine echten Testaufgaben (Testschutz)."""
# Platzhalter (siehe psy_a2.py): waage = Waage · bogen = Fragebogen · buch = Testkoffer/Buch · uhr = Stoppuhr
BLICK = dict(waage="vesy", bogen="anketa", buch="knigi", uhr="chasy")
WER = dict(prof="professor", assistent="laborant", studentin="studentka")

DEB = ["Wikipedia de: Binet-Simon-Test", "https://de.wikipedia.org/wiki/Binet-Simon-Test"]
ENB = ["Wikipedia en: Alfred Binet", "https://en.wikipedia.org/wiki/Alfred_Binet"]

def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d

LEKTIONEN = [
    dict(id="psy_g", ru="Что пока́зывает тест?", de="Was zeigt ein Test?", zeichen="📝", thema="Binet, Simon und die Gütekriterien Reliabilität und Validität", quellen=[DEB, ENB],
         hinweis="Es werden keine echten Testaufgaben gezeigt. Binet selbst sah seinen Test als Hilfe, förderbedürftige Kinder zu finden, nicht als Urteil über ihren Wert.",
         szenen=[
             dict(ru="Е́сли весы́ пока́зывают ка́ждый раз друго́й вес, мы им не ве́рим.", de="Wenn eine Waage jedes Mal ein anderes Gewicht zeigt, glauben wir ihr nicht.", wer=WER["prof"], blick=BLICK["waage"]),
             dict(ru="Хоро́ший тест даёт похо́жий результа́т и в друго́й раз.", de="Ein guter Test liefert auch beim nächsten Mal ein ähnliches Ergebnis.", wer=WER["prof"]),
             dict(ru="Э́то называ́ется надёжность.", de="Das heißt Reliabilität.", wer=WER["assistent"]),
             dict(ru="Но да́же то́чные весы́ не изме́рят ваш рост.", de="Aber selbst eine genaue Waage misst nicht Ihre Körpergröße.", wer=WER["studentin"], blick=BLICK["waage"]),
             dict(ru="Тест до́лжен измеря́ть то, что ну́жно. Э́то вали́дность.", de="Ein Test muss messen, was er messen soll. Das ist die Validität.", wer=WER["prof"], blick=BLICK["buch"]),
             dict(ru="В 1904 году́ во Фра́нции иска́ли спо́соб помо́чь сла́бым ученика́м.", de="1904 suchte man in Frankreich einen Weg, schwachen Schülern zu helfen.", wer=WER["assistent"]),
             dict(ru="Альфре́д Бине́ и Теодо́р Симо́н в 1905 году́ предложи́ли тест интелле́кта.", de="Alfred Binet und Théodore Simon schlugen 1905 einen Intelligenztest vor.", wer=WER["assistent"], blick=BLICK["bogen"]),
             dict(ru="Пото́м тест измени́ли в 1908 и в 1911 году́.", de="Danach wurde der Test 1908 und 1911 überarbeitet.", wer=WER["assistent"]),
             dict(ru="Результа́т – э́то то́лько часть исто́рии о челове́ке.", de="Das Ergebnis ist nur ein Teil der Geschichte eines Menschen.", wer=WER["prof"]),
             dict(ru="Тест пока́зывает не всё о челове́ке.", de="Ein Test zeigt nicht alles über einen Menschen.", wer=WER["prof"], blick=BLICK["bogen"]),
         ],
         fragen=[
             ("Что тако́е надёжность?", "Was ist Reliabilität?", ("Похо́жий результа́т в друго́й раз.", "Ein ähnliches Ergebnis beim nächsten Mal."), [("Бы́стрый результа́т.", "Ein schnelles Ergebnis.", "Tempo hat damit nichts zu tun."), ("Высо́кая оце́нка.", "Eine gute Note.", "Reliabilität bewertet den Test, nicht den Menschen.")]),
             ("Что тако́е вали́дность?", "Was ist Validität?", ("Тест измеря́ет то, что ну́жно.", "Der Test misst, was er messen soll."), [("Тест о́чень дли́нный.", "Der Test ist sehr lang.", "Länge sagt nichts über den Inhalt."), ("Все отве́ты одина́ковые.", "Alle Antworten sind gleich.", "Das wäre eher nutzlos.")]),
             ("Заче́м Бине́ и Симо́н сде́лали тест?", "Wozu machten Binet und Simon den Test?", ("Что́бы помо́чь сла́бым ученика́м.", "Um schwachen Schülern zu helfen."), [("Что́бы вы́брать короле́ву.", "Um eine Königin zu wählen.", "Es ging um Schüler."), ("Что́бы прода́ть весы́.", "Um Waagen zu verkaufen.", "Die Waage ist nur ein Vergleich.")]),
             ("Пока́зывает ли тест всё о челове́ке?", "Zeigt ein Test alles über einen Menschen?", ("Нет, не всё.", "Nein, nicht alles."), [("Да, всё.", "Ja, alles.", "Ein Test erfasst nur einen Ausschnitt."), ("Да, да́же рост.", "Ja, sogar die Größe.", "Dafür braucht man ein Maßband.")]),
         ], ordnen=[1, 2, 5, 7, 8]),
]

REGEL = ("<p><b>Alter im Dativ:</b> ему́ <b>семь лет</b>. 1 год, 2–4 го́да, 5 und mehr лет. "
         "<b>Jahr:</b> в 1905 году́ (Präpositiv), в 1908 и в 1911 году́.</p>")

UEBUNGEN = [
    dict(id="g_alter", titel="Wie alt?", zeichen="📝", art="luecke", regel=REGEL, runde=6, aufgaben=[
        _l("Ему́ семь ….", "Er ist sieben Jahre alt.", "лет", "Nach 5 und mehr: лет.", ("год", "Jahr", "год nur nach 1."), ("го́да", "Jahre", "го́да nach 2–4.")),
        _l("Ей три ….", "Sie ist drei Jahre alt.", "го́да", "Nach 2, 3, 4: го́да.", ("лет", "Jahre", "лет ab 5."), ("год", "Jahr", "год nur nach 1.")),
        _l("Ребёнку оди́н ….", "Das Kind ist ein Jahr alt.", "год", "Nach 1: год.", ("го́да", "Jahre", "Ab 2."), ("лет", "Jahre", "Ab 5.")),
        _l("Ученика́м двена́дцать ….", "Die Schüler sind zwölf Jahre alt.", "лет", "11–14 nehmen лет.", ("го́да", "Jahre", "Die Zahlen 11–14 folgen der Regel für 5+."), ("год", "Jahr", "Nur nach 1.")),
        _l("В 1905 … предложи́ли тест.", "1905 schlug man den Test vor.", "году́", "в + Präpositiv: году́.", ("го́да", "des Jahres", "Nach einem Monat."), ("год", "das Jahr", "Grundform.")),
    ]),
]
