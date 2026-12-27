"""Spezialkurs S8 «Блю́ма Зейга́рник» – Labor. Belege: werkzeuge/psychologie/plan.md, Entwurf entwurf_s8_zeigarnik.md."""
# Platzhalter (siehe psy_a2.py): portraet = gemaltes Porträt Zeigarnik · tasse = Café-Tablett · rechnung = Rechnung · puzzle = unterbrochenes Puzzle · balken = Schaubild · tuer = Kliniktür
BLICK = dict(portraet="portret", tasse="chashka", rechnung="schet", puzzle="golovolomka", balken="diagramma", tuer="dver")
WER = dict(prof="professor", assistent="laborant", studentin="studentka")

WIKI = ["Wikipedia ru: Зейгарник, Блюма Вульфовна", "https://ru.wikipedia.org/wiki/Зейгарник,_Блюма_Вульфовна"]
MC = ["MacLeod 2020, Memory & Cognition", "https://uwaterloo.ca/memory-attention-cognition-lab/sites/default/files/uploads/files/zeigarnik2020.pdf"]
META = ["Ghibellini / Meier 2025 (Abstract)", "https://ideas.repec.org/a/pal/palcom/v12y2025i1d10.1057_s41599-025-05000-w.html"]
ERIN = ["A. W. Zeigarnik, Erinnerungen (2001)", "https://psyjournals.ru:443/journals/cpp/archive/2001_n4/cpp_2001_n4_Zeigarnik.pdf"]
def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


LEKTIONEN = [
    dict(id="psy_s8", ru="Блю́ма Зейга́рник", de="Bluma Zeigarnik", zeichen="🧩", thema="Unerledigtes – und was von dem berühmten Effekt bleibt", quellen=[WIKI, MC, META, ERIN],
         hinweis="Geburtsjahr: 1900, in manchen Werken 1901. Die Kellner-Geschichte ist in zwei Fassungen überliefert. Der Gedächtnisvorteil ließ sich nicht verlässlich wiederholen; die Neigung, Unterbrochenes wieder aufzunehmen (Owsjankina-Effekt), dagegen schon.",
         szenen=[
             dict(ru="Блю́ма Зейга́рник роди́лась в 1900 году́ в Литве́.", de="Bluma Zeigarnik wurde 1900 in Litauen geboren.", wer=WER["prof"], blick=BLICK["portraet"]),
             dict(ru="Она́ учи́лась в Берли́не у психо́лога Ку́рта Ле́вина.", de="Sie studierte in Berlin bei dem Psychologen Kurt Lewin.", wer=WER["prof"]),
             dict(ru="Расска́зывают: Ле́вин и друзья́ сиде́ли в кафе́.", de="Man erzählt: Lewin saß mit Freunden in einem Café.", wer=WER["assistent"], blick=BLICK["tasse"]),
             dict(ru="Официа́нт по́мнил весь зака́з и ничего́ не запи́сывал.", de="Der Kellner behielt die ganze Bestellung und schrieb nichts auf.", wer=WER["assistent"], blick=BLICK["tasse"]),
             dict(ru="Го́сти заплати́ли, и вско́ре он уже́ не по́мнил, что они́ зака́зывали.", de="Die Gäste zahlten, und kurz darauf wusste er nicht mehr, was sie bestellt hatten.", wer=WER["assistent"], blick=BLICK["rechnung"]),
             dict(ru="Зейга́рник прове́рила э́то в о́пытах.", de="Zeigarnik prüfte das in Versuchen.", wer=WER["prof"]),
             dict(ru="Испыту́емые выполня́ли мно́го небольши́х зада́ний. Не́которые зада́ния прерыва́ли.", de="Die Versuchspersonen bearbeiteten viele kleine Aufgaben. Einige Aufgaben wurden unterbrochen.", wer=WER["prof"], blick=BLICK["puzzle"]),
             dict(ru="Пре́рванные зада́ния они́ вспомина́ли приме́рно в два ра́за лу́чше.", de="An die unterbrochenen Aufgaben erinnerten sie sich etwa doppelt so gut.", wer=WER["studentin"], blick=BLICK["balken"]),
             dict(ru="Но пото́м други́е учёные не всегда́ получа́ли тако́й же результа́т.", de="Spätere Forscher fanden das aber nicht immer.", wer=WER["studentin"]),
             dict(ru="Лю́ди ча́сто хотя́т верну́ться к пре́рванному де́лу. Э́то подтверди́лось.", de="Menschen wollen oft zu Unterbrochenem zurückkehren. Das hat sich bestätigt.", wer=WER["prof"], blick=BLICK["puzzle"]),
             dict(ru="В СССР Зейга́рник создава́ла патопсихоло́гию. Её му́жа арестова́ли.", de="In der UdSSR baute Zeigarnik die Pathopsychologie auf. Ihr Mann wurde verhaftet.", wer=WER["prof"], blick=BLICK["tuer"]),
             dict(ru="Она́ продолжа́ла рабо́тать и пото́м преподава́ла в МГУ.", de="Sie arbeitete weiter und lehrte später an der Moskauer Universität.", wer=WER["prof"]),
         ],
         fragen=[
             ("У кого́ учи́лась Зейга́рник?", "Bei wem studierte Zeigarnik?", ("У Ку́рта Ле́вина.", "Bei Kurt Lewin."), [("У Па́влова.", "Bei Pawlow.", "Sie studierte in Berlin, nicht in Petersburg."), ("У Фре́йда.", "Bei Freud.", "Hör den zweiten Satz noch einmal.")]),
             ("Что по́мнил официа́нт по́сле опла́ты?", "Was wusste der Kellner nach dem Bezahlen noch?", ("Почти́ ничего́ из зака́за.", "Fast nichts von der Bestellung."), [("Весь зака́з.", "Die ganze Bestellung.", "Vor dem Bezahlen ja, danach nicht mehr."), ("То́лько де́ньги.", "Nur das Geld.", "Die Geschichte dreht sich um die Bestellung.")]),
             ("Что пото́м показа́ли други́е учёные?", "Was zeigten spätere Forscher?", ("Преиму́щество па́мяти быва́ет не всегда́.", "Der Gedächtnisvorteil tritt nicht immer auf."), [("Эффе́кт всегда́ одина́ковый.", "Der Effekt ist immer gleich.", "Die Befunde sind uneinheitlich."), ("Зейга́рник ничего́ не де́лала.", "Zeigarnik habe nichts gemacht.", "Ihre Versuche fanden statt; strittig ist nur, wie verlässlich der Effekt ist.")]),
             ("Что подтверди́лось?", "Was hat sich bestätigt?", ("Лю́ди хотя́т зако́нчить пре́рванное.", "Menschen wollen Unterbrochenes beenden."), [("Лю́ди лю́бят кафе́.", "Menschen mögen Cafés.", "Darum ging es nicht."), ("Лю́ди забыва́ют всё.", "Menschen vergessen alles.", "Das hat niemand behauptet.")]),
         ], ordnen=[1, 2, 6, 8, 9, 11]),
]

REGEL = ("<p><b>Vorgang oder Ergebnis?</b> <b>прерыва́ли</b> (unvollendet: wiederholt), <b>прерва́ли</b> (vollendet: einmal). "
         "<b>не зако́нчили</b> – kein Ergebnis erreicht. Ohne <b>они́</b> heißt die Mehrzahl „man“.</p>")

UEBUNGEN = [
    dict(id="s8_fertig", titel="Fertig oder unterbrochen?", zeichen="🧩", art="luecke", regel=REGEL, runde=5, aufgaben=[
        _l("Зада́ние не …: его́ прерва́ли.", "Die Aufgabe wurde nicht beendet: Man hat sie unterbrochen.", "зако́нчили", "Ergebnis (nicht) erreicht: vollendet зако́нчить.", ("зака́нчивать", "gerade beenden", "Infinitiv; es fehlt die Vergangenheit."), ("зако́нчит", "wird beenden", "Zukunft passt nicht zu прерва́ли.")),
        _l("Они́ хотя́т … к пре́рванному де́лу.", "Sie wollen zu der unterbrochenen Sache zurückkehren.", "верну́ться", "Nach хоте́ть der Infinitiv; ein Mal, vollendet.", ("верну́лись", "sie kehrten zurück", "Nach хотя́т steht der Infinitiv."), ("возвраща́ются", "sie kehren zurück", "Kein Infinitiv.")),
        _l("Зейга́рник учи́лась у психо́лога Ку́рта ….", "Zeigarnik studierte bei dem Psychologen Kurt Lewin.", "Ле́вина", "у + Genitiv: Ле́вин → Ле́вина.", ("Ле́вин", "Lewin", "Grundform; у verlangt den Genitiv."), ("Ле́вину", "Lewin (Dativ)", "Das ist der Dativ.")),
        _l("Пре́рванные зада́ния вспомина́ли … ра́за лу́чше.", "An unterbrochene Aufgaben erinnerte man sich doppelt so gut.", "в два", "в два ра́за + Komparativ: doppelt so gut.", ("на два", "um zwei", "на misst den Unterschied, в … раз das Vielfache."), ("за два", "in (zwei Zeiteinheiten)", "за + Zahl bezeichnet die benötigte Zeit.")),
        _l("Её … арестова́ли.", "Ihr Mann wurde verhaftet.", "му́жа", "Lebewesen: Akkusativ = Genitiv, муж → му́жа.", ("муж", "der Mann", "Das ist der Nominativ: dann wäre er der Täter."), ("му́жу", "dem Mann", "Dativ."))
    ]),
]
