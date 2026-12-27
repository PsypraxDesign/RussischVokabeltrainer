"""Spezialkurs S6: Алексе́й Лео́нтьев – Tätigkeit (Seminarraum). Belege: psychologie/plan.md [8], [16] und Nachträge (БРЭ; Jagdbeispiel aus Leontjew, „Tätigkeit, Bewusstsein, Persönlichkeit“)."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(portret="plakat", doska="doska", kniga="kniga")

QUELLEN = [["БРЭ: Леонтьев Алексей Николаевич", "https://bigenc.ru/c/leont-ev-aleksei-nikolaevich-3ea08c"],
           ["Wikipedia ru: Леонтьев", "https://ru.wikipedia.org/wiki/Леонтьев,_Алексей_Николаевич_(психолог)"],
           ["lchc.ucsd.edu: Jagdbeispiel", "https://lchc.ucsd.edu/MCA/Mail/xmcamail.2004_12.dir/0058.html"]]

LEKTIONEN = [
    dict(id="psy_s6", ru="Лео́нтьев: де́ятельность", de="Leontjew: die Tätigkeit", zeichen="🏹",
         thema="Motiv, Handlung, Ziel – das Beispiel der Treiberjagd", quellen=QUELLEN,
         szenen=[
             dict(ru="Алексе́й Никола́евич Лео́нтьев был ученико́м Выго́тского.", de="Alexei Nikolajewitsch Leontjew war ein Schüler Wygotskis.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Его́ гла́вная те́ма – де́ятельность.", de="Sein Hauptthema ist die Tätigkeit.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Приме́р: лю́ди вме́сте охо́тятся.", de="Ein Beispiel: Menschen jagen gemeinsam.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Оди́н челове́к пуга́ет зве́ря, что́бы он побежа́л.", de="Ein Mensch scheucht das Wild auf, damit es läuft.", wer=FIG["prof"]),
             dict(ru="Но ведь так он сам не пойма́ет добы́чу!", de="Aber so fängt er selbst doch keine Beute!", wer=FIG["stud"]),
             dict(ru="Пра́вильно. Зве́ря ло́вят други́е.", de="Richtig. Das Wild fangen die anderen.", wer=FIG["prof"]),
             dict(ru="Мя́са хотя́т все: э́то моти́в всей де́ятельности.", de="Fleisch wollen alle: Das ist das Motiv der ganzen Tätigkeit.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="А испуга́ть зве́ря – э́то цель его́ де́йствия.", de="Das Wild zu erschrecken aber ist das Ziel seiner Handlung.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Зна́чит, моти́в и цель мо́гут не совпада́ть.", de="Motiv und Ziel können also auseinanderfallen.", wer=FIG["prof"]),
             dict(ru="С 1966 го́да Лео́нтьев был пе́рвым дека́ном факульте́та психоло́гии МГУ.", de="Ab 1966 war Leontjew der erste Dekan der psychologischen Fakultät der MGU.", wer=FIG["prof"], blick=BLICK["portret"]),
         ],
         fragen=[
             ("Кого́ пуга́ет оди́н охо́тник?", "Wen scheucht der eine Jäger auf?", ("Зве́ря.", "Das Wild."),
              [("Ученико́в.", "Die Schüler.", "Es geht um eine Jagd."), ("Други́х охо́тников.", "Die anderen Jäger.", "Die anderen warten auf das Wild.")]),
             ("Како́й моти́в всей де́ятельности?", "Was ist das Motiv der ganzen Tätigkeit?", ("Получи́ть мя́со.", "Fleisch bekommen."),
              [("Испуга́ть зве́ря.", "Das Wild erschrecken.", "Das ist das Ziel der Handlung des Treibers."), ("Гуля́ть в лесу́.", "Im Wald spazieren gehen.", "Alle wollen etwas zu essen.")]),
             ("Что мо́жет не совпада́ть?", "Was kann auseinanderfallen?", ("Моти́в и цель.", "Motiv und Ziel."),
              [("Мя́со и еда́.", "Fleisch und Essen.", "Gemeint sind zwei Begriffe der Theorie."), ("Зверь и лес.", "Tier und Wald.", "Gemeint sind zwei Begriffe der Theorie.")]),
         ], ordnen=[1, 3, 4, 7, 10]),
]


UEBUNGEN = [
    dict(id="psy_s6", titel="Wozu? что́бы", zeichen="🎯", art="bauen", runde=5,
         regel="<p><b>что́бы</b> = damit, um zu. Bei gleichem Subjekt mit Infinitiv (<b>что́бы пойма́ть</b>), bei anderem Subjekt mit der Vergangenheitsform (<b>что́бы он побежа́л</b>).</p>",
         aufgaben=[
             dict(ru="Он пуга́ет зве́ря, что́бы он побежа́л.", de="Er scheucht das Wild auf, damit es läuft.", dazu=["бежи́т"], erkl="Anderes Subjekt nach что́бы: Vergangenheitsform побежа́л."),
             dict(ru="Лю́ди охо́тятся, что́бы получи́ть мя́со.", de="Die Menschen jagen, um Fleisch zu bekommen.", dazu=["получи́ли"], erkl="Gleiches Subjekt: что́бы + Infinitiv."),
             dict(ru="Моти́в и цель мо́гут не совпада́ть.", de="Motiv und Ziel können auseinanderfallen.", dazu=["совпада́ют"], erkl="мо́гут + Infinitiv."),
             dict(ru="Лео́нтьев был ученико́м Выго́тского.", de="Leontjew war ein Schüler Wygotskis.", dazu=["учени́к"], erkl="был + Instrumental: ученико́м."),
             dict(ru="Зве́ря ло́вят други́е.", de="Das Wild fangen die anderen.", dazu=["зверь"], erkl="Belebtes männliches Nomen im Akkusativ: зве́ря."),
         ]),
]
