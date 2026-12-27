"""Beratungszimmer (кабине́т психоло́га): Wörter, Raum, Aufträge und das Rollenspiel „erstes Gespräch vereinbaren“ (Stufe dialog).
Die Lektionen (F, S13) stehen in haus/lektionen/psy_f.py und psy_s13.py. Keine Patientenfälle, keine Diagnosehinweise, alle Personen erfunden.
Raum: werkzeuge/haus_blender/psikhkab.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py psikhkab"""
import importlib.util
import os
from math import pi

ZIMMER = dict(titel=("Кабине́т психо́лога", "Beratungszimmer"), praep="в", hin=("Я иду́ в кабине́т психо́лога.", "Ich gehe ins Beratungszimmer."),
              laden="Die Stehlampe geht an …", farbe="#3f8a8a", nebenan=["psikhfak", "psikhlab"], stufen_dazu=["dialog"],
              titel_dazu=dict(dialog="Termin vereinbaren"),
              hinweis="Du stehst in einem ruhigen Beratungszimmer. Tippe alles an: Jedes Ding hat einen Namen. Unter „Termin vereinbaren“ spielst du einen Anruf.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("kreslo", "кре́сло", "der Sessel", "n", "Сади́тесь в кре́сло.", "Setzen Sie sich in den Sessel.", "в кре́сло – Akkusativ, denn wohin? Sächlich: wie im Nominativ."),
    ("stol", "стол", "der Tisch", "m", "На столе́ вода́.", "Auf dem Tisch steht Wasser.", "на столе́ – Präpositiv, denn wo? Betonte Endung -е́."),
    ("grafin", "графи́н", "die Karaffe", "m", "В графи́не вода́.", "In der Karaffe ist Wasser.", "в графи́не – Präpositiv, denn wo? Endung -е."),
    ("stakan", "стака́н", "das Glas", "m", "Хоти́те стака́н воды́?", "Möchten Sie ein Glas Wasser?", "стака́н – Akkusativ, denn was? воды́ – Genitiv der Menge: ein Glas (von) Wasser."),
    ("salfetki", "салфе́тки", "die Taschentücher (Papiertücher)", "pl", "Салфе́тки ря́дом с ва́ми.", "Die Taschentücher sind neben Ihnen.", "ря́дом с ва́ми – Instrumental, denn с (neben, mit) verlangt ihn."),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают ро́вно де́сять.", "Die Uhr zeigt genau zehn.", "часы́ gibt es nur in der Mehrzahl."),
    ("rastenie", "расте́ние", "die Pflanze", "n", "Расте́ние стои́т у стены́.", "Die Pflanze steht an der Wand.", "у стены́ – Genitiv, denn у (bei, an) verlangt ihn."),
    ("tablichka", "табли́чка", "das Türschild", "f", "На табли́чке напи́сано «Ти́хо».", "Auf dem Schild steht „Ruhe“.", "на табли́чке – Präpositiv, denn wo? Endung -а → -е."),
    ("bloknot", "блокно́т", "der Notizblock", "m", "Психо́лог пи́шет в блокно́те.", "Die Psychologin schreibt in den Block.", "в блокно́те – Präpositiv, denn wo wird geschrieben? Endung -е."),
    ("ruchka", "ру́чка", "der Stift", "f", "Да́йте, пожа́луйста, ру́чку.", "Geben Sie mir bitte den Stift.", "ру́чку – Akkusativ, denn was? Endung -а → -у."),
    ("telefon", "телефо́н", "das Telefon", "m", "Позвони́те по телефо́ну.", "Rufen Sie an.", "по телефо́ну – Dativ, denn по (per) verlangt ihn. Endung -у."),
    ("kalendar", "календа́рь", "der Kalender", "m", "Посмо́трим в календа́ре.", "Sehen wir im Kalender nach.", "в календа́ре – Präpositiv, denn wo? Männlich auf -ь: -е́/-е."),
    ("portret", "портре́т", "das Porträt", "m", "На портре́те врач и учёный.", "Auf dem Porträt ist ein Arzt und Wissenschaftler.", "на портре́те – Präpositiv, denn wo?"),
    ("knigi", "кни́ги", "die Bücher", "pl", "Э́ти кни́ги о психотерапи́и.", "Diese Bücher handeln von Psychotherapie.", "о психотерапи́и – Präpositiv, denn о (über). Auf -ия: -ии."),
    ("torsher", "торше́р", "die Stehlampe", "m", "Торше́р даёт мя́гкий свет.", "Die Stehlampe gibt weiches Licht.", "свет – Akkusativ, denn was gibt sie?"),
    ("kartina", "карти́на", "das Bild", "f", "На карти́не река́ и берёзы.", "Auf dem Bild sind ein Fluss und Birken.", "на карти́не – Präpositiv, denn wo? Endung -а → -е."),
]


def _u(i, ru, de, g, satz, sd, hinweis):
    return (i, ru, de, g, satz, sd, hinweis)


U = [
    _u("lampa", "ла́мпа", "die Lampe", "f", "Включи́те, пожа́луйста, ла́мпу.", "Schalten Sie bitte die Lampe ein.", "ла́мпу – Akkusativ, denn was? Endung -а → -у."),
    _u("shkaf", "шкаф", "der Bücherschrank", "m", "Кни́ги стоя́т в шкафу́.", "Die Bücher stehen im Schrank.", "в шкафу́ – Präpositiv mit der besonderen Endung -у́, denn wo?"),
    _u("papka", "па́пка", "der Ordner", "f", "Бума́ги в па́пке.", "Die Papiere sind im Ordner.", "в па́пке – Präpositiv, denn wo?"),
    _u("vaza", "ва́за", "die Vase", "f", "Ва́за стои́т на по́лке.", "Die Vase steht auf dem Regal.", "на по́лке – Präpositiv, denn wo? Endung -а → -е."),
    _u("stul", "стул", "der Stuhl", "m", "У стола́ стои́т стул.", "Am Tisch steht ein Stuhl.", "у стола́ – Genitiv, denn у (bei) verlangt ihn."),
    _u("korzina", "корзи́на", "der Papierkorb", "f", "Бро́сьте э́то в корзи́ну.", "Werfen Sie das in den Korb.", "в корзи́ну – Akkusativ, denn wohin?"),
    _u("podushka", "поду́шка", "das Kissen", "f", "Возьми́те поду́шку.", "Nehmen Sie das Kissen.", "поду́шку – Akkusativ, denn was?"),
    _u("veshalka", "ве́шалка", "die Garderobe", "f", "Пове́сьте пальто́ на ве́шалку.", "Hängen Sie den Mantel an die Garderobe.", "на ве́шалку – Akkusativ, denn wohin? пальто́ ändert sich nie."),
    _u("shapka", "ша́пка", "die Mütze", "f", "Не забу́дьте ша́пку.", "Vergessen Sie die Mütze nicht.", "ша́пку – Akkusativ, denn was? Endung -а → -у."),
    _u("kovyor", "ковёр", "der Teppich", "m", "На полу́ лежи́т ковёр.", "Auf dem Boden liegt ein Teppich.", "на полу́ – Präpositiv mit -у́, denn wo?"),
    _u("psikholog", "психо́лог", "die Psychologin", "m", "Психо́лог внима́тельно слу́шает.", "Die Psychologin hört aufmerksam zu.", "психо́лог bleibt männlich, auch für eine Frau."),
    _u("klient", "клие́нт", "der Klient", "m", "Клие́нт говори́т, что его́ волну́ет.", "Der Klient sagt, was ihn bewegt.", "его́ – Akkusativ, denn wen bewegt es?"),
    _u("stena", "стена́", "die Wand", "f", "На стене́ виси́т карти́на.", "An der Wand hängt ein Bild.", "на стене́ – Präpositiv, denn wo?"),
    _u("potolok", "потоло́к", "die Decke", "m", "Ла́мпа виси́т на потолке́.", "Die Lampe hängt an der Decke.", "на потолке́ – Präpositiv, denn wo? Das о fällt aus."),
    _u("pol", "пол", "der Fußboden", "m", "Ковёр лежи́т на полу́.", "Der Teppich liegt auf dem Boden.", "на полу́ – Präpositiv mit -у́, denn wo?"),
    _u("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "пли́нтус – Nominativ."),
    _u("okno", "окно́", "das Fenster", "n", "Откро́йте окно́.", "Öffnen Sie das Fenster.", "окно́ – Akkusativ, denn was?"),
    _u("podokonnik", "подоко́нник", "die Fensterbank", "m", "На подоко́ннике пу́сто.", "Auf der Fensterbank ist nichts.", "на подоко́ннике – Präpositiv, denn wo?"),
    _u("shtory", "што́ры", "die Vorhänge", "pl", "Мо́жно закры́ть што́ры?", "Darf man die Vorhänge zuziehen?", "што́ры – Akkusativ Mehrzahl, denn was?"),
    _u("karniz", "карни́з", "die Gardinenstange", "m", "Што́ры вися́т на карни́зе.", "Die Vorhänge hängen an der Stange.", "на карни́зе – Präpositiv, denn wo?"),
    _u("dver", "дверь", "die Tür", "f", "Закро́йте, пожа́луйста, дверь.", "Schließen Sie bitte die Tür.", "дверь – Akkusativ: weiblich auf -ь, unverändert."),
    _u("batareya", "батаре́я", "der Heizkörper", "f", "Под окно́м батаре́я.", "Unter dem Fenster ist ein Heizkörper.", "под окно́м – Instrumental, denn под bei „wo?“."),
    _u("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Schalter ist an der Tür.", "у две́ри – Genitiv, denn у verlangt ihn. дверь → две́ри."),
    _u("rozetka", "розе́тка", "die Steckdose", "f", "Здесь есть розе́тка.", "Hier ist eine Steckdose.", "розе́тка – Nominativ, denn was gibt es?"),
    _u("lyustra", "лю́стра", "die Deckenlampe", "f", "Лю́стра вы́ключена.", "Die Deckenlampe ist aus.", "лю́стра – Nominativ; вы́ключена richtet sich danach."),
]

RAUM = dict(
    helligkeit=1.2, start=dict(x=2.4, z=-0.45, dreh=0.0, neig=-0.3),
    orte=[dict(ru="Весь кабине́т", de="ganzes Zimmer"),
          dict(ru="Кре́сла", de="Sessel und Tisch", x=2.45, z=-0.8, dreh=0.0, neig=-0.4),
          dict(ru="Стол у окна́", de="Schreibtisch", x=3.2, z=-2.2, dreh=-0.3, neig=-0.4),
          dict(ru="Шкаф", de="Bücherschrank", x=2.4, z=-2.0, dreh=pi / 2, neig=-0.12),
          dict(ru="Дверь", de="Tür mit Schild", x=1.8, z=-2.4, dreh=pi, neig=-0.05)],
    spiegel=[2.4, 1.4, -2.0],
    figuren=dict(
        psikholog=dict(name="Мари́на Серге́евна", stimme="weiblich", frau=True, haar="#5b4030", oben="#7a4a5a", hose="#343a4a", x=1.55, z=-2.2, ry=pi / 2, sitzt=True, beine=True, podest=0.02),
        klient=dict(name="Оле́г", stimme="maennlich", haar="#3a2a1c", oben="#4f6a52", hose="#3c3c44", x=3.35, z=-2.2, ry=-pi / 2, sitzt=True, beine=True, podest=0.02)),
)


def _lektion(nr):
    p = os.path.join(os.path.dirname(__file__), "lektionen", f"psy_{nr}.py")
    if not os.path.exists(p):
        return None
    s = importlib.util.spec_from_file_location("psy_" + nr, p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


_M = [m for m in map(_lektion, ["f", "s13"]) if m]
_GRUPPE = dict(psy_f="Einführung", psy_s13="Russische Beiträge")
# Sessel und Tisch sind von den Menschen besetzt: statt des Rahmens um das Möbel beide zusammen zeigen
_BEIDE = dict(x=2.4, z=-0.45, dreh=0.0, neig=-0.3)
_bild = lambda z: {**{k: v for k, v in z.items() if k != "blick"}, "ort": _BEIDE} if z.get("blick") in ("kreslo", "stol") else z
GESCHICHTEN = [dict(g, gruppe=_GRUPPE[m.__name__], szenen=[_bild(z) for z in g["szenen"]]) for m in _M for g in m.LEKTIONEN]


def _a(ru, de, ziel, hinweis, danach, **falsch):
    return dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach, falsch=falsch)


AUFTRAG = dict(stufe="Zimmer vorbereiten", titel="Всё гото́во к бесе́де?", text="Marina Sergejewna bereitet das Zimmer für ein erstes Gespräch vor. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    _a("Поста́вьте на стол графи́н с водо́й.", "Stellen Sie die Wasserkaraffe auf den Tisch.", "grafin", "Sie steht auf dem runden Tisch.", ("Спаси́бо. Вода́ гото́ва.", "Danke. Das Wasser ist bereit."), stakan="Das ist ein Glas, стака́н.", vaza="Das ist die Vase im Schrank."),
    _a("Принеси́те два стака́на.", "Bringen Sie zwei Gläser.", "stakan", "Kleine Gläser neben der Karaffe.", ("Хорошо́: оди́н вам, оди́н мне.", "Gut: eines für Sie, eines für mich."), grafin="Das ist die Karaffe."),
    _a("Где салфе́тки?", "Wo sind die Taschentücher?", "salfetki", "Die Schachtel auf dem Tisch.", ("Вот они́, на столе́.", "Da sind sie, auf dem Tisch."), podushka="Das ist das Kissen."),
    _a("Посмотри́те, кото́рый час.", "Schauen Sie, wie spät es ist.", "chasy", "An der Wand am Fenster.", ("Без пяти́ де́сять. Пора́!", "Fünf vor zehn. Es wird Zeit!"), kalendar="Das ist der Kalender: Er zeigt den Tag."),
    _a("Пове́сьте табли́чку на дверь.", "Hängen Sie das Schild an die Tür.", "tablichka", "An der Tür: „Ти́хо! Идёт бесе́да“.", ("Тепе́рь нам никто́ не помеша́ет.", "Jetzt stört uns niemand."), dver="Das ist die Tür selbst. Gesucht ist das Schild."),
    _a("Возьми́те блокно́т.", "Nehmen Sie den Notizblock.", "bloknot", "Er liegt auf dem Schreibtisch.", ("Спаси́бо, он мне ну́жен.", "Danke, ich brauche ihn."), kalendar="Das ist der Kalender.", ruchka="Das ist der Stift."),
    _a("Не забу́дьте ру́чку.", "Vergessen Sie den Stift nicht.", "ruchka", "Neben dem Block.", ("Тепе́рь всё есть.", "Jetzt ist alles da."), bloknot="Das ist der Block."),
    _a("Отключи́те телефо́н.", "Stellen Sie das Telefon ab.", "telefon", "Das rote Telefon auf dem Schreibtisch.", ("Ти́шина. Отли́чно.", "Stille. Ausgezeichnet."), ruchka="Das ist der Stift."),
    _a("Включи́те торше́р.", "Schalten Sie die Stehlampe ein.", "torsher", "Die große Lampe in der Ecke.", ("Мя́гкий свет – так ую́тнее.", "Weiches Licht, so ist es gemütlicher."), lampa="Das ist die kleine Tischlampe.", lyustra="Das ist die Deckenlampe."),
    _a("Поле́йте расте́ние.", "Gießen Sie die Pflanze.", "rastenie", "Sie steht am Boden an der Wand.", ("Оно́ ра́до воде́.", "Sie freut sich über das Wasser."), vaza="Das ist die Vase."),
    _a("Придви́ньте кре́сло побли́же.", "Rücken Sie den Sessel etwas näher.", "kreslo", "Einer der beiden blauen Sessel.", ("Так, что́бы бы́ло удо́бно.", "So, dass es bequem ist."), stul="Das ist der Stuhl am Schreibtisch."),
    _a("Прове́рьте календа́рь.", "Prüfen Sie den Kalender.", "kalendar", "An der Wand beim Fenster.", ("Вто́рник, де́сять часо́в. Всё ве́рно.", "Dienstag, zehn Uhr. Alles richtig."), chasy="Die Uhr zeigt die Stunde, nicht den Tag.", bloknot="Das ist der Notizblock."),
])

# Rollenspiel: Anruf, um ein erstes Gespräch zu vereinbaren. Auftrag = Wochentag und Uhrzeit vom Zettel.
_TAGE = [("t_vt", "во вто́рник", "am Dienstag"), ("t_sr", "в сре́ду", "am Mittwoch"), ("t_cht", "в четве́рг", "am Donnerstag"), ("t_pt", "в пя́тницу", "am Freitag")]
_ZEITEN = [("z10", "в де́сять часо́в", "um zehn Uhr"), ("z12", "в двена́дцать часо́в", "um zwölf Uhr"), ("z15", "в три часа́", "um drei Uhr (nachmittags)"), ("z17", "в пять часо́в", "um fünf Uhr (nachmittags)")]
MENUE = [dict(id=i, art="tag", ru=ru, akk=ru, de=de, preis=0) for i, ru, de in _TAGE] + [dict(id=i, art="zeit", ru=ru, akk=ru, de=de, preis=0) for i, ru, de in _ZEITEN]
_AUFTRAEGE = [dict(de=f"einen Termin {t[2]} {z[2]}", teile=[t[0], z[0]]) for t, z in
              [(_TAGE[0], _ZEITEN[0]), (_TAGE[1], _ZEITEN[2]), (_TAGE[2], _ZEITEN[1]), (_TAGE[3], _ZEITEN[3]), (_TAGE[0], _ZEITEN[3]), (_TAGE[2], _ZEITEN[0])]]


def _o(text, de, weiter=None, hinweis=None, **mehr):
    o = dict(text=text, de=de, **mehr)
    if weiter:
        o["weiter"] = weiter
    if hinweis:
        o["hinweis"] = hinweis
    return o


DIALOG = dict(
    titel="Termin am Telefon", zettel="Vereinbare", ergebnis="Termin vereinbart! Du hast angerufen und {auftrag} bekommen.", knopf="Noch einmal anrufen",
    start="hallo",
    figuren=dict(psikholog=dict(name="Мари́на Серге́евна", stimme="weiblich"), ich=dict(stimme="maennlich")),
    auftraege=_AUFTRAEGE,
    knoten=dict(
        hallo=dict(sprecher="psikholog", text="Алло́! Психологи́ческая консульта́ция, до́брый день.", de="Hallo! Psychologische Beratung, guten Tag.", optionen=[
            _o("До́брый день! Я хоте́л бы записа́ться на пе́рвую бесе́ду.", "Guten Tag! Ich möchte mich für ein erstes Gespräch anmelden.", "gern"),
            _o("До́брый день! Я хоте́л бы купи́ть биле́т.", "Guten Tag! Ich möchte eine Karte kaufen.", hinweis="Eine Eintrittskarte gibt es hier nicht. Sich anmelden heißt записа́ться."),
            _o("До свида́ния!", "Auf Wiedersehen!", hinweis="So verabschiedet man sich – du hast gerade erst angerufen: До́брый день!")]),
        gern=dict(sprecher="psikholog", text="Хорошо́. Как вас зову́т?", de="Gut. Wie heißen Sie?", optionen=[
            _o("Меня́ зову́т Оле́г.", "Ich heiße Oleg.", "tag"),
            _o("Мне три́дцать лет.", "Ich bin dreißig Jahre alt.", hinweis="Gefragt ist der Name, nicht das Alter: Меня́ зову́т …"),
            _o("Я зову́ Оле́г.", "Ich rufe Oleg.", hinweis="меня́ – Akkusativ, denn wörtlich: „mich nennen sie“. Also Меня́ зову́т …, nicht Я зову́.")]),
        tag=dict(sprecher="psikholog", text="Оле́г, в како́й день вам удо́бно?", de="Oleg, an welchem Tag passt es Ihnen?", auswahl=dict(art="tag", muster="Мне удо́бно {akk}.", muster_de="Mir passt es {de}."), weiter="zeit"),
        zeit=dict(sprecher="psikholog", text="А в како́е вре́мя?", de="Und um welche Uhrzeit?", auswahl=dict(art="zeit", muster="Мо́жно {akk}?", muster_de="Geht es {de}?"), weiter="ok"),
        ok=dict(sprecher="psikholog", text="Да, э́то вре́мя свобо́дно. Оста́вьте, пожа́луйста, но́мер телефо́на.", de="Ja, diese Zeit ist frei. Hinterlassen Sie bitte Ihre Telefonnummer.", optionen=[
            _o("Коне́чно. Мой но́мер – пять-пять-пять, двена́дцать, три́дцать четы́ре.", "Natürlich. Meine Nummer ist 555-12-34.", "frage"),
            _o("Мой а́дрес – у́лица Ми́ра.", "Meine Adresse ist die Friedensstraße.", hinweis="Gefragt ist die Telefonnummer: но́мер телефо́на.")]),
        frage=dict(sprecher="psikholog", text="Спаси́бо. У вас есть вопро́сы?", de="Danke. Haben Sie Fragen?", optionen=[
            _o("Да. Ско́лько дли́тся бесе́да?", "Ja. Wie lange dauert das Gespräch?", "dauer"),
            _o("Да. Ско́лько стои́т бесе́да?", "Ja. Was kostet das Gespräch?", "preis"),
            _o("Нет, спаси́бо.", "Nein, danke.", "ende")]),
        dauer=dict(sprecher="psikholog", text="Пятьдеся́т мину́т. Ждём вас!", de="Fünfzig Minuten. Wir erwarten Sie!", weiter="ende"),
        preis=dict(sprecher="psikholog", text="Пе́рвая бесе́да у нас в уче́бном це́нтре беспла́тная.", de="Das erste Gespräch ist bei uns im Lehrzentrum kostenlos.", weiter="ende"),
        ende=dict(sprecher="psikholog", text="До встре́чи!", de="Bis dann!", optionen=[
            _o("Спаси́бо, до свида́ния!", "Danke, auf Wiedersehen!", ende=True),
            _o("Здра́вствуйте!", "Guten Tag!", hinweis="Das Gespräch endet – zum Abschied: До свида́ния!")])))


def _l(text, de, richtig, erkl, *falsch):
    return dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])


TERMIN = [
    dict(id="psy_termin_l", titel="Wann passt es?", zeichen="📅", art="luecke", runde=6,
         regel="<p><b>в</b> + Akkusativ beim Wochentag (во вто́рник, в сре́ду) und bei der Uhrzeit (в де́сять часо́в): Frage „wann?“.</p>", aufgaben=[
             _l("Мо́жно в …?", "Geht es am Mittwoch?", "сре́ду", "в сре́ду – Akkusativ, denn wann? Weiblich: -а → -у.", ("среда́", "Geht es der Mittwoch?", "Nach в steht bei „wann?“ der Akkusativ: -а → -у."), ("среде́", "Geht es im Mittwoch?", "среде́ wäre Präpositiv; bei Tagen steht der Akkusativ.")),
             _l("Мне удо́бно в ….", "Mir passt es am Freitag.", "пя́тницу", "в пя́тницу – Akkusativ, denn wann? -а → -у.", ("пя́тница", "Mir passt Freitag (Nominativ).", "Nach в bei „wann?“: Akkusativ пя́тницу."), ("пя́тницы", "Mir passt des Freitags.", "пя́тницы ist Genitiv; hier braucht man den Akkusativ.")),
             _l("Мы встре́тимся во ….", "Wir treffen uns am Dienstag.", "вто́рник", "во вто́рник – Akkusativ, bei männlich und unbelebt wie der Nominativ. во statt в vor вт-.", ("вто́рнику", "Wir treffen uns zum Dienstag.", "вто́рнику ist Dativ; nach в hier Akkusativ."), ("вто́рника", "Wir treffen uns vom Dienstag.", "вто́рника ist Genitiv; hier Akkusativ.")),
             _l("Приходи́те в два ….", "Kommen Sie um zwei Uhr.", "часа́", "два часа́ – nach 2, 3, 4 steht der Genitiv Einzahl.", ("часо́в", "um zwei Stunden (Mehrzahl)", "часо́в steht erst ab пять."), ("час", "um zwei Stunde", "Nach два steht часа́.")),
             _l("Бесе́да начина́ется в де́сять ….", "Das Gespräch beginnt um zehn Uhr.", "часо́в", "де́сять часо́в – ab пять steht der Genitiv Mehrzahl.", ("часа́", "um zehn (Genitiv Einzahl)", "часа́ steht nur nach 2, 3, 4."), ("часы́", "um zehn Uhren", "часы́ ist die Uhr als Gerät.")),
             _l("Я хоте́л бы … на пе́рвую бесе́ду.", "Ich möchte mich für ein erstes Gespräch anmelden.", "записа́ться", "записа́ться – Infinitiv nach хоте́л бы; -ся: sich eintragen lassen.", ("записа́ть", "Ich möchte aufschreiben.", "Ohne -ся schreibt man etwas anderes auf, man meldet sich nicht an."), ("запи́шусь", "Ich möchte ich melde mich an.", "Nach хоте́л бы steht der Infinitiv.")),
         ]),
]

UEBUNGEN = [dict(u, gruppe="Am Telefon") for u in TERMIN] + [dict(u, gruppe=_GRUPPE[m.__name__]) for m in _M for u in getattr(m, "UEBUNGEN", [])]
DAZU = dict(dialog=DIALOG, menue=MENUE, uebungen=UEBUNGEN)
