"""Wintergarten (зи́мний сад): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Grammatik: Adjektivendungen, Vergleiche, Verben ums Pflanzen.
Raum: werkzeuge/haus_blender/zimniy_sad.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py zimniy_sad"""
from math import pi

ZIMMER = dict(titel=("Зи́мний сад", "Wintergarten"), praep="в", hin=("Я иду́ в зи́мний сад.", "Ich gehe in den Wintergarten."),
              laden="Die Pflanzen werden gegossen …", farbe="#4c7d5c", nebenan=["sportzal", "masterskaya", "cherdak"],
              hinweis="Schau dich im Wintergarten um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("palma", "па́льма", "die Palme", "f", "Высо́кая па́льма стои́т в углу́.", "Die hohe Palme steht in der Ecke.", "высо́кая – weiblich, denn па́льма ist weiblich: -ая. в углу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("kreslo_kachalka", "кре́сло-кача́лка", "der Schaukelstuhl", "n", "Ба́бушка сиди́т в кре́сле-кача́лке.", "Oma sitzt im Schaukelstuhl.", "в кре́сле-кача́лке – Präpositiv, denn wo? Beide Teile ändern sich: кре́сло → кре́сле, кача́лка → кача́лке."),
    ("leyka", "ле́йка", "die Gießkanne", "f", "Я набира́ю во́ду в ле́йку.", "Ich fülle Wasser in die Gießkanne.", "в ле́йку – Akkusativ, denn wohin? -а → -у."),
    ("kaktus", "ка́ктус", "der Kaktus", "m", "Колю́чий ка́ктус стои́т на по́лке.", "Der stachlige Kaktus steht auf dem Regal.", "колю́чий – männlich, denn ка́ктус ist männlich. на по́лке – Präpositiv, denn wo?"),
    ("popugay", "попуга́й", "der Papagei", "m", "Наш попуга́й о́чень у́мный.", "Unser Papagei ist sehr klug.", "у́мный – männlich: -ый. попуга́й ist männlich."),
    ("kletka", "кле́тка", "der Käfig", "f", "Попуга́й сиди́т в кле́тке.", "Der Papagei sitzt im Käfig.", "в кле́тке – Präpositiv, denn wo? Endung -а → -е."),
    ("orkhideya", "орхиде́я", "die Orchidee", "f", "На сто́лике цветёт орхиде́я.", "Auf dem Tischchen blüht eine Orchidee.", "на сто́лике – Präpositiv, denn wo? орхиде́я ist das Subjekt (Nominativ)."),
    ("limonnoe_derevo", "лимо́нное де́рево", "der Zitronenbaum", "n", "Лимо́нное де́рево растёт в большо́м я́щике.", "Der Zitronenbaum wächst in einem großen Kasten.", "лимо́нное – sächlich: -ое, denn де́рево ist sächlich. в большо́м я́щике – Präpositiv, denn wo? Adjektiv -ом."),
    ("fontan", "фонта́н", "der Brunnen", "m", "Ма́ша смо́трит на фонта́н.", "Mascha schaut auf den Brunnen.", "на фонта́н – Akkusativ, denn смотре́ть на = auf etwas schauen. Männlich und unbelebt: wie im Nominativ."),
    ("pomidory", "помидо́ры", "die Tomaten", "pl", "Ба́бушка полива́ет помидо́ры.", "Oma gießt die Tomaten.", "помидо́ры – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ."),
    ("gorshok", "горшо́к", "der Blumentopf", "m", "Цвето́к стои́т в горшке́.", "Die Blume steht im Topf.", "в горшке́ – Präpositiv, denn wo? Das о fällt aus: горшо́к → горшке́."),
    ("paporotnik", "па́поротник", "der Farn", "m", "Па́поротник лю́бит тень.", "Der Farn mag Schatten.", "тень – Akkusativ, denn was mag er? Weiblich auf -ь: unverändert."),
    ("termometr", "термо́метр", "das Thermometer", "m", "Термо́метр пока́зывает два́дцать гра́дусов.", "Das Thermometer zeigt zwanzig Grad.", "два́дцать гра́дусов – nach 5 und mehr steht der Genitiv Mehrzahl: гра́дусов."),
    ("tsvetok", "цвето́к", "die Blume", "m", "Како́й краси́вый цвето́к!", "Was für eine schöne Blume!", "краси́вый – männlich, denn цвето́к ist männlich. Mehrzahl: цветы́."),
    ("stolik", "сто́лик", "das Tischchen", "m", "Я ста́влю ча́шку на сто́лик.", "Ich stelle die Tasse auf das Tischchen.", "на сто́лик – Akkusativ, denn wohin? сто́лик ist die Verkleinerung von стол."),
    ("divan", "дива́н", "das Sofa", "m", "Кот спит на дива́не.", "Der Kater schläft auf dem Sofa.", "на дива́не – Präpositiv, denn wo? Endung -е."),
]

U = [
    ("limon", "лимо́н", "die Zitrone", "m", "Жёлтый лимо́н виси́т на ве́тке.", "Die gelbe Zitrone hängt am Zweig.", "жёлтый – männlich: -ый. на ве́тке – Präpositiv, denn wo?"),
    ("babochka", "ба́бочка", "der Schmetterling", "f", "Ба́бочка лети́т к цветку́.", "Der Schmetterling fliegt zur Blume.", "к цветку́ – Dativ, denn к (zu) verlangt ihn. Das о fällt aus: цвето́к → цветку́."),
    ("bazilik", "базили́к", "das Basilikum", "m", "Базили́к па́хнет о́чень вку́сно.", "Das Basilikum riecht sehr lecker.", "вку́сно – Adverb, denn wie riecht es?"),
    ("fikus", "фи́кус", "der Gummibaum", "m", "Фи́кус ни́же, чем па́льма.", "Der Gummibaum ist niedriger als die Palme.", "ни́же, чем – niedriger als. Nach чем steht der Nominativ: па́льма."),
    ("opryskivatel", "пульвериза́тор", "die Sprühflasche", "m", "Пульвериза́тор ну́жен для орхиде́и.", "Die Sprühflasche braucht man für die Orchidee.", "для орхиде́и – Genitiv, denn для verlangt ihn: -я → -и."),
    ("perchatki", "перча́тки", "die Gartenhandschuhe", "pl", "Ба́бушка надева́ет перча́тки.", "Oma zieht die Handschuhe an.", "перча́тки – Akkusativ Mehrzahl, denn was? Einzahl: перча́тка."),
    ("sovok", "сово́к", "die Pflanzschaufel", "m", "Э́тим совко́м я копа́ю зе́млю.", "Mit dieser Schaufel grabe ich die Erde um.", "совко́м – Instrumental, denn womit? Das о fällt aus: сово́к → совко́м."),
    ("nozhnitsy", "но́жницы", "die Schere", "pl", "Дай мне но́жницы!", "Gib mir die Schere!", "но́жницы gibt es nur in der Mehrzahl. мне – Dativ, denn wem?"),
    ("meshok", "мешо́к", "der Sack (mit Erde)", "m", "В мешке́ земля́ для цвето́в.", "Im Sack ist Erde für die Blumen.", "для цвето́в – Genitiv Mehrzahl, denn для verlangt ihn."),
    ("samena", "семена́", "die Samen", "pl", "Я сажа́ю семена́ в горшо́к.", "Ich säe die Samen in den Topf.", "семена́ – Mehrzahl von се́мя. в горшо́к – Akkusativ, denn wohin?"),
    ("stol", "стол", "der Tisch (Pflanztisch)", "m", "На столе́ лежа́т семена́ и но́жницы.", "Auf dem Tisch liegen Samen und eine Schere.", "на столе́ – Präpositiv, denn wo? Die Betonung wandert: стол → столе́."),
    ("polka", "по́лка", "das Regal", "f", "Ка́ктусы стоя́т на по́лке.", "Die Kakteen stehen auf dem Regal.", "на по́лке – Präpositiv, denn wo? -а → -е."),
    ("kashpo", "кашпо́", "die Blumenampel", "n", "Кашпо́ виси́т у окна́.", "Die Blumenampel hängt am Fenster.", "кашпо́ verändert sich nie. у окна́ – Genitiv, denn у (bei) verlangt ihn."),
    ("kovyor", "ковёр", "der Teppich", "m", "Кре́сло стои́т на ковре́.", "Der Sessel steht auf dem Teppich.", "на ковре́ – Präpositiv, denn wo? Das ё fällt weg: ковёр → ковре́."),
    ("pled", "плед", "die Wolldecke", "m", "Ба́бушка берёт тёплый плед.", "Oma nimmt die warme Wolldecke.", "тёплый плед – Akkusativ = Nominativ, denn männlich und unbelebt."),
    ("podushka", "поду́шка", "das Kissen", "f", "Поду́шка лежи́т на дива́не.", "Das Kissen liegt auf dem Sofa.", "на дива́не – Präpositiv, denn wo?"),
    ("kot", "кот", "der Kater", "m", "Кот смо́трит на попуга́я.", "Der Kater schaut den Papagei an.", "на попуга́я – Akkusativ; Lebewesen sehen wie im Genitiv aus: попуга́й → попуга́я."),
    ("chashka", "ча́шка", "die Tasse", "f", "В ча́шке горя́чий чай.", "In der Tasse ist heißer Tee.", "в ча́шке – Präpositiv, denn wo? -а → -е."),
    ("kniga", "кни́га", "das Buch", "f", "Ба́бушка чита́ет кни́гу.", "Oma liest ein Buch.", "кни́гу – Akkusativ, denn was? -а → -у."),
    ("kormushka", "корму́шка", "der Futternapf", "f", "Я насыпа́ю корм в корму́шку.", "Ich fülle Futter in den Napf.", "в корму́шку – Akkusativ, denn wohin? -а → -у."),
    ("kartina", "карти́на", "das Bild", "f", "На карти́не краси́вый цвето́к.", "Auf dem Bild ist eine schöne Blume.", "на карти́не – Präpositiv, denn wo? -а → -е."),
    ("tablichka", "табли́чка", "das Schild", "f", "На табли́чке напи́сано: «Наш сад».", "Auf dem Schild steht: „Unser Garten“.", "на табли́чке – Präpositiv, denn wo? напи́сано – Kurzform: ist geschrieben."),
    ("babushka", "ба́бушка", "die Oma", "f", "Ба́бушка лю́бит свои́ цветы́.", "Oma liebt ihre Blumen.", "свои́ цветы́ – Akkusativ, denn was liebt sie? свои́ – ihre eigenen."),
    ("masha", "Ма́ша", "Mascha (Tochter)", "f", "Ма́ша разгова́ривает с попуга́ем.", "Mascha unterhält sich mit dem Papagei.", "с попуга́ем – Instrumental, denn с (mit): -й → -ем."),
    ("kolya", "Ко́ля", "Kolja (Sohn)", "m", "Ко́ле пять лет.", "Kolja ist fünf Jahre alt.", "Ко́ле – Dativ, denn das Alter steht im Dativ. Ко́ля endet auf -я, ist aber männlich."),
    ("pol", "пол", "der Fußboden", "m", "Горшо́к стои́т на полу́.", "Der Topf steht auf dem Boden.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("stena", "стена́", "die Wand", "f", "На стене́ виси́т термо́метр.", "An der Wand hängt ein Thermometer.", "на стене́ – Präpositiv, denn wo? -а → -е."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Кашпо́ виси́т под потолко́м.", "Die Ampel hängt unter der Decke.", "под потолко́м – Instrumental, denn под bei „wo?“. Das о fällt aus."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "бе́лый – männlich, denn пли́нтус ist männlich."),
    ("okno", "окно́", "das Fenster", "n", "Большо́е окно́ выхо́дит в сад.", "Das große Fenster geht zum Garten hinaus.", "большо́е – sächlich: -ое, denn окно́ ist sächlich. в сад – Akkusativ, denn wohin?"),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "На подоко́ннике растёт базили́к.", "Auf der Fensterbank wächst Basilikum.", "на подоко́ннике – Präpositiv, denn wo? -е."),
    ("dver", "дверь", "die Tür", "f", "Закро́й дверь, здесь тепло́!", "Mach die Tür zu, hier ist es warm!", "дверь – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Schalter ist an der Tür.", "у две́ри – Genitiv, denn у (bei) verlangt ihn."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка внизу́ у стены́.", "Die Steckdose ist unten an der Wand.", "у стены́ – Genitiv, denn у (bei): -а → -ы."),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Зимо́й батаре́я тёплая.", "Im Winter ist der Heizkörper warm.", "зимо́й – im Winter: Instrumental der Zeit, ohne Präposition."),
    ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа гори́т ве́чером.", "Die Lampe brennt abends.", "ве́чером – Instrumental der Zeit, ohne Präposition."),
]

RAUM = dict(
    start=dict(x=3.25, z=-0.95, dreh=0.62, neig=-0.2),
    orte=[dict(ru="Весь сад", de="ganzer Raum"),
          dict(ru="Окно́ и орхиде́и", de="Fenster und Orchideen", x=2.6, z=-2.5, dreh=0, neig=-0.25),
          dict(ru="Ка́ктусы", de="Kakteen", x=1.55, z=-1.55, dreh=pi / 2, neig=-0.4),
          dict(ru="Попуга́й", de="Papagei", x=2.6, z=-2.6, dreh=-1.15, neig=-0.1),
          dict(ru="Дива́н", de="Sofa", x=2.7, z=-2.1, dreh=pi, neig=-0.35)],
    spiegel=[2.5, 1.4, -2.3],
    figuren=dict(
        babushka=dict(name="Ни́на Петро́вна", stimme="weiblich", frau=True, haar="#c9c4bc", oben="#8a6f9a", hose="#5a4a58", schuerze="#6f8f5c", x=4.2, z=-0.24, ry=-2.6),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, x=4.68, z=-0.22, ry=-2.4),
        kolya=dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, x=1.25, z=-0.26, ry=pi),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", x=2.6, z=-1.9, ry=0, weg=True),
        dedushka=dict(name="Ива́н Ильи́ч", stimme="maennlich", haar="#d8d5ce", oben="#7a6a4a", hose="#4a4238", x=2.6, z=-1.9, ry=0, weg=True)),
)

GESCHICHTEN = [
    dict(id="syurpriz", ru="Попуга́й-болту́н", de="Der geschwätzige Papagei", zeichen="🦜", thema="Ein Geheimnis: повторя́ть, для кого́",
         szenen=[
             dict(ru="У нас живёт попуга́й Ке́ша.", de="Bei uns wohnt der Papagei Kescha.", blick="popugay", figuren=dict(masha=dict(weg=True), babushka=dict(weg=True), kolya=dict(weg=True))),
             dict(ru="Ке́ша всё слы́шит и всё повторя́ет.", de="Kescha hört alles und plappert alles nach.", blick="popugay"),
             dict(ru="Па́па и Ко́ля стоя́т у кле́тки.", de="Papa und Kolja stehen am Käfig.", ort=dict(x=3.25, z=-1.35, auf=(3.2, 1.1, -2.8)), figuren=dict(papa=dict(x=3.0, z=-2.9, ry=1.9, weg=False), kolya=dict(x=3.1, z=-2.3, ry=2.4, weg=False))),
             dict(ru="Но́вая ле́йка — сюрпри́з для ба́бушки!", de="Die neue Gießkanne ist eine Überraschung für Oma!", wer="papa"),
             dict(ru="Я никому́ не скажу́!", de="Ich sage es niemandem!", wer="kolya"),
             dict(ru="Тут Ке́ша кричи́т: «Сюрпри́з! Сюрпри́з!»", de="Da schreit Kescha: „Überraschung! Überraschung!“", blick="popugay"),
             dict(ru="Вхо́дит ба́бушка с помидо́рами.", de="Oma kommt mit Tomaten herein.", blick="babushka", figuren=dict(babushka=dict(x=1.95, z=-1.45, ry=1.9, weg=False))),
             dict(ru="Како́й тако́й сюрпри́з?", de="Was denn für eine Überraschung?", wer="babushka"),
             dict(ru="Никако́й! Ке́ша про́сто шу́тит.", de="Gar keine! Kescha macht nur Spaß.", wer="papa"),
             dict(ru="А Ке́ша добавля́ет: «Ле́йка под дива́ном!»", de="Und Kescha fügt hinzu: „Die Gießkanne ist unter dem Sofa!“", blick="popugay"),
             dict(ru="Ба́бушка смеётся и закрыва́ет глаза́.", de="Oma lacht und macht die Augen zu.", blick="babushka"),
             dict(ru="Хорошо́, я ничего́ не слы́шала!", de="Gut, ich habe nichts gehört!", wer="babushka"),
             dict(ru="За че́стность Ке́ша получа́ет се́мечко.", de="Für seine Ehrlichkeit bekommt Kescha einen Sonnenblumenkern.", blick="popugay"),
         ],
         fragen=[
             ("Что де́лает Ке́ша?", "Was macht Kescha?", ("Он всё повторя́ет.", "Er plappert alles nach."),
              [("Он всё забыва́ет.", "Er vergisst alles.", "Im Gegenteil: Er merkt sich jedes Wort."), ("Он всё съеда́ет.", "Er isst alles auf.", "Ums Essen geht es nicht. Er hört zu und …")]),
             ("Для кого́ сюрпри́з?", "Für wen ist die Überraschung?", ("Для ба́бушки.", "Für Oma."),
              [("Для ма́мы.", "Für Mama.", "Mama kommt nicht vor. Papa nennt jemand Älteres."), ("Для Ко́ли.", "Für Kolja.", "Kolja hilft beim Verstecken. Er ist nicht der Beschenkte.")]),
             ("Где но́вая ле́йка?", "Wo ist die neue Gießkanne?", ("Она́ под дива́ном.", "Sie ist unter dem Sofa."),
              [("Она́ в кле́тке.", "Sie ist im Käfig.", "Im Käfig wohnt Kescha. Er verrät einen anderen Ort."), ("Она́ на столе́.", "Sie ist auf dem Tisch.", "Dort wäre sie für Oma zu sehen. Kescha nennt ein Versteck.")]),
             ("Что получа́ет Ке́ша?", "Was bekommt Kescha?", ("Он получа́ет се́мечко.", "Er bekommt einen Sonnenblumenkern."),
              [("Он получа́ет но́вую кле́тку.", "Er bekommt einen neuen Käfig.", "So großzügig ist die Belohnung nicht."), ("Он получа́ет ле́йку.", "Er bekommt die Gießkanne.", "Die Gießkanne ist das Geschenk für Oma.")]),
         ], ordnen=[1, 3, 6, 7, 13]),
    dict(id="kaktus", ru="Ка́ктус расцве́л!", de="Der Kaktus ist aufgeblüht!", zeichen="🌵", thema="Blühen: цвести́, колю́чий, осторо́жно",
         szenen=[
             dict(ru="У́тром Ма́ша вхо́дит в зи́мний сад.", de="Am Morgen kommt Mascha in den Wintergarten.", blick="masha", licht="morgen", figuren=dict(masha=dict(x=1.3, z=-1.6, ry=-1.7), babushka=dict(weg=True), kolya=dict(weg=True))),
             dict(ru="На ка́ктусе большо́й ро́зовый цвето́к!", de="Auf dem Kaktus ist eine große rosa Blüte!", blick="kaktus"),
             dict(ru="Ба́бушка, скоре́е иди́ сюда́!", de="Oma, komm schnell her!", wer="masha"),
             dict(ru="Не мо́жет быть! Он цветёт!", de="Das kann nicht sein! Er blüht!", wer="babushka", figuren=dict(babushka=dict(x=2.25, z=-1.75, ry=-0.5, weg=False), masha=dict(x=0.95, z=-0.95, ry=1.9))),
             dict(ru="Я ждала́ э́того пять лет.", de="Darauf habe ich fünf Jahre gewartet.", wer="babushka"),
             dict(ru="Он цветёт то́лько оди́н день.", de="Er blüht nur einen Tag.", wer="babushka"),
             dict(ru="Ма́ша зовёт бра́та.", de="Mascha ruft ihren Bruder.", blick="masha", figuren=dict(kolya=dict(x=1.2, z=-1.65, ry=0.8, weg=False))),
             dict(ru="Како́й краси́вый! Мо́жно потро́гать?", de="Wie schön! Darf ich ihn anfassen?", wer="kolya"),
             dict(ru="Осторо́жно, он колю́чий!", de="Vorsicht, er ist stachlig!", wer="babushka"),
             dict(ru="Ай! Он меня́ укуси́л!", de="Au! Er hat mich gebissen!", wer="kolya"),
             dict(ru="Ка́ктусы не куса́ются, а ко́лются.", de="Kakteen beißen nicht, sie stechen.", wer="babushka"),
             dict(ru="Ба́бушка фотографи́рует цвето́к со всех сторо́н.", de="Oma fotografiert die Blüte von allen Seiten.", blick="babushka"),
             dict(ru="Наза́втра цветка́ нет, а фотогра́фий сто!", de="Am nächsten Tag ist die Blüte weg, aber es gibt hundert Fotos!", blick="babushka", licht=None),
         ],
         fragen=[
             ("Что ви́дит Ма́ша?", "Was sieht Mascha?", ("Цвето́к на ка́ктусе.", "Eine Blüte am Kaktus."),
              [("Кота́ на дива́не.", "Den Kater auf dem Sofa.", "Mascha ruft wegen etwas Besonderem an einer Pflanze."), ("Ба́бочку на окне́.", "Einen Schmetterling am Fenster.", "Ein Schmetterling kommt nicht vor. Schau auf den Kaktus.")]),
             ("Ско́лько лет ждала́ ба́бушка?", "Wie lange hat Oma gewartet?", ("Пять лет.", "Fünf Jahre."),
              [("Оди́н год.", "Ein Jahr.", "Oma hat viel länger gewartet."), ("Два́дцать лет.", "Zwanzig Jahre.", "So lange war es nicht. Höre Omas Satz genau.")]),
             ("Кто уколо́лся?", "Wer hat sich gestochen?", ("Ко́ля.", "Kolja."),
              [("Ма́ша.", "Mascha.", "Mascha ruft nur. Wer wollte die Blüte anfassen?"), ("Ба́бушка.", "Oma.", "Oma warnt ja gerade davor.")]),
             ("Что есть у ба́бушки наза́втра?", "Was hat Oma am nächsten Tag?", ("Мно́го фотогра́фий.", "Viele Fotos."),
              [("Но́вый ка́ктус.", "Einen neuen Kaktus.", "Gekauft wird nichts. Denk an Omas Handy."), ("Второ́й цвето́к.", "Eine zweite Blüte.", "Er blüht nur einen Tag.")]),
         ], ordnen=[1, 2, 7, 10, 13]),
    dict(id="otpusk", ru="О́тпуск и поли́в", de="Urlaub und Gießen", zeichen="🚿", thema="Pflanzen gießen: полива́ть, раз в ме́сяц",
         szenen=[
             dict(ru="Ба́бушка уезжа́ет на мо́ре.", de="Oma fährt ans Meer.", blick="babushka", figuren=dict(babushka=dict(x=1.2, z=-1.3, ry=1.2), masha=dict(weg=True), kolya=dict(weg=True), dedushka=dict(x=2.0, z=-1.65, ry=-1.9, weg=False))),
             dict(ru="Ива́н, полива́й мои́ цветы́!", de="Iwan, gieß meine Blumen!", wer="babushka"),
             dict(ru="Ка́ктус — раз в ме́сяц, не ча́ще!", de="Den Kaktus einmal im Monat, nicht öfter!", wer="babushka", blick="kaktus"),
             dict(ru="А помидо́ры — ка́ждый день!", de="Und die Tomaten jeden Tag!", wer="babushka", blick="pomidory"),
             dict(ru="Не беспоко́йся, я всё запо́мнил.", de="Keine Sorge, ich habe mir alles gemerkt.", wer="dedushka"),
             dict(ru="Но де́душка всё перепу́тал.", de="Aber Opa hat alles verwechselt.", blick="leyka", figuren=dict(babushka=dict(weg=True), dedushka=dict(x=1.2, z=-1.5, ry=-pi / 2, weg=False))),
             dict(ru="Он полива́ет ка́ктус ка́ждый день.", de="Er gießt den Kaktus jeden Tag.", blick="kaktus"),
             dict(ru="А помидо́ры стоя́т без воды́.", de="Und die Tomaten stehen ohne Wasser.", blick="pomidory"),
             dict(ru="Ке́ша кричи́т: «Полива́й помидо́ры!»", de="Kescha ruft: „Gieß die Tomaten!“", blick="popugay"),
             dict(ru="Ни́на? Ты уже́ до́ма?", de="Nina? Bist du schon zu Hause?", wer="dedushka"),
             dict(ru="Нет, э́то то́лько попуга́й.", de="Nein, das ist nur der Papagei.", blick="popugay"),
             dict(ru="Де́душка бежи́т с ле́йкой к помидо́рам.", de="Opa läuft mit der Gießkanne zu den Tomaten.", blick="pomidory", figuren=dict(dedushka=dict(x=3.9, z=-1.1, ry=pi / 2, weg=False))),
             dict(ru="Ба́бушка благодари́т де́душку, а де́душка — попуга́я.", de="Oma dankt Opa, und Opa dankt dem Papagei.", ort=dict(x=4.2, z=-0.45, auf=(3.5, 1.2, -2.6)), figuren=dict(babushka=dict(x=3.7, z=-1.95, ry=-1.0, weg=False), dedushka=dict(x=2.95, z=-2.0, ry=1.0, weg=False))),
         ],
         fragen=[
             ("Куда́ уезжа́ет ба́бушка?", "Wohin fährt Oma?", ("Она́ уезжа́ет на мо́ре.", "Sie fährt ans Meer."),
              [("Она́ уезжа́ет на да́чу.", "Sie fährt auf die Datscha.", "Oma freut sich auf Wellen, nicht auf Beete."), ("Она́ идёт в магази́н.", "Sie geht einkaufen.", "Für den Einkauf braucht niemand einen Gießplan.")]),
             ("Что де́душка полива́ет ка́ждый день?", "Was gießt Opa jeden Tag?", ("Он полива́ет ка́ктус.", "Er gießt den Kaktus."),
              [("Он полива́ет помидо́ры.", "Er gießt die Tomaten.", "Das sollte er – aber er hat verwechselt."), ("Он полива́ет фи́кус.", "Er gießt den Gummibaum.", "Der Gummibaum kommt nicht vor.")]),
             ("Кто напомина́ет о помидо́рах?", "Wer erinnert an die Tomaten?", ("Попуга́й.", "Der Papagei."),
              [("Ба́бушка по телефо́ну.", "Oma am Telefon.", "Es klingt wie Oma, aber sie ist es nicht."), ("Ма́ша.", "Mascha.", "Mascha kommt in dieser Geschichte nicht vor.")]),
             ("Кого́ благодари́т де́душка?", "Wem dankt Opa?", ("Попуга́я.", "Dem Papagei."),
              [("Ба́бушку.", "Oma.", "Oma dankt ihm. Er dankt jemand anderem."), ("Кота́.", "Dem Kater.", "Der Kater hat nicht geholfen.")]),
         ], ordnen=[1, 3, 6, 9, 13]),
]

AUFTRAG = dict(stufe="Im Wintergarten helfen", titel="По́мощь в зи́мнем саду́", text="Oma bittet dich um Hilfe. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Поле́й помидо́ры!", de="Gieß die Tomaten!", ziel="pomidory", hinweis="Sie stehen rechts an der Wand, rot und gelb.", danach=("Спаси́бо! Они́ давно́ хоте́ли пить.", "Danke! Sie hatten schon lange Durst."), falsch=dict(tsvetok="Das sind Blumen. помидо́ры sind die roten Früchte zum Essen.")),
    dict(ru="Возьми́ ле́йку!", de="Nimm die Gießkanne!", ziel="leyka", hinweis="Die grüne Kanne auf dem Boden.", danach=("Молоде́ц! Набери́ воды́.", "Prima! Fülle Wasser ein."), falsch=dict(opryskivatel="Das ist die Sprühflasche. ле́йка ist die Kanne mit dem langen Rohr.")),
    dict(ru="Покорми́ попуга́я!", de="Füttere den Papagei!", ziel="popugay", hinweis="Er sitzt im goldenen Käfig.", danach=("«Спаси́бо!» — кричи́т Ке́ша.", "„Danke!“, ruft Kescha."), falsch=dict(kletka="Das ist der Käfig. Tippe den Vogel an.")),
    dict(ru="Сядь в кре́сло-кача́лку!", de="Setz dich in den Schaukelstuhl!", ziel="kreslo_kachalka", hinweis="Er steht auf dem runden Teppich.", danach=("Кача́йся осторо́жно!", "Schaukle vorsichtig!"), falsch=dict(divan="Das ist das Sofa. кре́сло-кача́лка wiegt sich hin und her.")),
    dict(ru="Посмотри́ на термо́метр: тепло́?", de="Schau aufs Thermometer: Ist es warm?", ziel="termometr", hinweis="Er hängt neben der Tür an der Wand.", danach=("Два́дцать гра́дусов. Тепло́!", "Zwanzig Grad. Warm!"), falsch=dict(kartina="Das ist ein Bild. Das Thermometer hat Zahlen und eine rote Säule.")),
    dict(ru="Покажи́ расте́ние, кото́рое вы́ше всех!", de="Zeig die Pflanze, die am höchsten ist!", ziel="palma", hinweis="Sie steht in der Ecke rechts hinten.", danach=("Да, па́льма вы́ше всех!", "Ja, die Palme ist die höchste!"), falsch=dict(fikus="Der Gummibaum ist ни́же – niedriger. Es gibt noch etwas Höheres.", limonnoe_derevo="Der Zitronenbaum ist kleiner als diese Pflanze.")),
    dict(ru="Осторо́жно! Покажи́ колю́чий ка́ктус.", de="Vorsicht! Zeig den stachligen Kaktus.", ziel="kaktus", hinweis="Die Kakteen stehen links auf dem Regal.", danach=("Ай, не тро́гай его́!", "Au, fass ihn nicht an!"), falsch=dict(paporotnik="Der Farn hat weiche Blätter. колю́чий heißt stachlig.")),
    dict(ru="Поню́хай орхиде́ю!", de="Riech an der Orchidee!", ziel="orkhideya", hinweis="Sie blüht auf dem kleinen Tisch am Fenster.", danach=("Ах, како́й арома́т!", "Ach, was für ein Duft!"), falsch=dict(tsvetok="Das sind die kleinen Blumen auf der Fensterbank. Die орхиде́я steht auf dem Tischchen.")),
    dict(ru="Сорви́ мне жёлтый лимо́н!", de="Pflück mir eine gelbe Zitrone!", ziel="limon", hinweis="Sie hängen am Zitronenbaum links hinten.", danach=("Вку́сный чай с лимо́ном!", "Leckerer Tee mit Zitrone!"), falsch=dict(limonnoe_derevo="Das ist der ganze Baum. Tippe eine Frucht an.")),
    dict(ru="Погла́дь кота́!", de="Streichle den Kater!", ziel="kot", hinweis="Er schläft auf dem Sofa.", danach=("Мур-мур!", "Schnurr!"), falsch=dict(popugay="Der Papagei ist пти́ца. кот ist die Katze (Kater).")),
    dict(ru="Брось моне́тку в фонта́н!", de="Wirf eine Münze in den Brunnen!", ziel="fontan", hinweis="Er steht vor dem rechten Fenster.", danach=("Загада́й жела́ние!", "Wünsch dir was!"), falsch=dict(leyka="Da ist auch Wasser drin, aber der Brunnen ist aus Stein.")),
    dict(ru="Отре́жь сухо́й лист! Где но́жницы?", de="Schneide das trockene Blatt ab! Wo ist die Schere?", ziel="nozhnitsy", hinweis="Sie liegen auf dem Pflanztisch.", danach=("Вот так, хорошо́!", "So ist es gut!"), falsch=dict(sovok="Das ist die Schaufel. Zum Schneiden braucht man но́жницы.")),
    dict(ru="Посади́ семена́! Где паке́тик?", de="Säe die Samen! Wo ist das Tütchen?", ziel="samena", hinweis="Auf dem Pflanztisch liegt ein buntes Tütchen.", danach=("Ско́ро вы́растут помидо́ры.", "Bald wachsen Tomaten."), falsch=dict(meshok="Im Sack ist Erde. семена́ sind die Samen im Tütchen.")),
    dict(ru="Возьми́ ча́шку с ча́ем.", de="Nimm die Tasse mit Tee.", ziel="chashka", hinweis="Sie steht auf dem Tischchen vor dem Sofa.", danach=("Прия́тного чаепи́тия!", "Genieß deinen Tee!"), falsch=dict(stolik="Das ist das Tischchen. Tippe die Tasse darauf an.")),
    dict(ru="Накро́й ба́бушку пле́дом.", de="Deck Oma mit der Decke zu.", ziel="pled", hinweis="Er liegt über der Lehne des Schaukelstuhls.", danach=("Спаси́бо, мне тепло́.", "Danke, mir ist warm."), falsch=dict(podushka="Das ist das Kissen. Die Decke ist плед.")),
])

REGEL_ADJ = ("<p><b>Adjektive</b> richten sich nach dem Wort: <b>высо́кий</b> фи́кус (m), <b>высо́кая</b> па́льма (f), <b>зелёное</b> де́рево (n), <b>кра́сные</b> помидо́ры (Mehrzahl).</p>"
             "<p><b>Vergleiche</b>: <b>вы́ше</b> (höher), <b>ни́же</b> (niedriger), <b>бо́льше</b> (größer), <b>ме́ньше</b> (kleiner). Dahinter <b>чем</b> + Nominativ: Па́льма вы́ше, чем фи́кус.</p>"
             "<p><b>Pflanzen</b>: полива́ть (gießen) · расти́ (wachsen) · цвести́ (blühen).</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="adj", titel="Endungen und Vergleiche", zeichen="🌿", art="luecke", regel=REGEL_ADJ, runde=10, aufgaben=[
        _l("В углу́ стои́т … па́льма.", "In der Ecke steht eine hohe Palme.", "высо́кая", "па́льма ist weiblich → -ая (Nominativ).", ("высо́кий", "hoher (m)", "Das ist die männliche Endung."), ("высо́кое", "hohes (n)", "Das ist die sächliche Endung."), blick="palma"),
        _l("Э́то … ка́ктус.", "Das ist ein stachliger Kaktus.", "колю́чий", "ка́ктус ist männlich → -ий.", ("колю́чая", "stachlige (f)", "Das ist weiblich."), ("колю́чее", "stachliges (n)", "Das ist sächlich."), blick="kaktus"),
        _l("Э́то … де́рево.", "Das ist ein grüner Baum.", "зелёное", "де́рево ist sächlich → -ое.", ("зелёный", "grüner (m)", "Das ist männlich."), ("зелёная", "grüne (f)", "Das ist weiblich."), blick="limonnoe_derevo"),
        _l("У ба́бушки … помидо́ры.", "Oma hat rote Tomaten.", "кра́сные", "Mehrzahl → -ые.", ("кра́сный", "roter (m)", "помидо́ры ist Mehrzahl."), ("кра́сная", "rote (f, Einzahl)", "Das ist weibliche Einzahl."), blick="pomidory"),
        _l("Я полива́ю … орхиде́ю.", "Ich gieße die schöne Orchidee.", "краси́вую", "Akkusativ, denn was gieße ich? Weiblich: -ую.", ("краси́вая", "schöne (Nominativ)", "Nach полива́ю steht der Akkusativ, nicht der Nominativ."), ("краси́вой", "der schönen", "-ой ist Genitiv, Dativ, Instrumental oder Präpositiv."), blick="orkhideya"),
        _l("Па́льма …, чем фи́кус.", "Die Palme ist höher als der Gummibaum.", "вы́ше", "Vergleich: вы́ше (höher).", ("высо́кая", "hoch (Grundform)", "Vor чем braucht man die Vergleichsform."), ("высоко́", "hoch (Adverb)", "Das ist „hoch (oben)“, kein Vergleich."), blick="fikus"),
        _l("Фонта́н …, чем ле́йка.", "Der Brunnen ist größer als die Gießkanne.", "бо́льше", "Vergleich von большо́й: бо́льше (größer).", ("большо́й", "groß (Grundform)", "Nach dem Subjekt steht bei чем die Vergleichsform."), ("больша́я", "große (f)", "Das ist das Adjektiv, kein Vergleich."), blick="fontan"),
        _l("Ка́ктус …, чем па́льма.", "Der Kaktus ist niedriger als die Palme.", "ни́же", "Vergleich: ни́же (niedriger).", ("ни́зкий", "niedrig (Grundform)", "Die Grundform passt nicht vor чем."), ("вы́ше", "höher", "Der Kaktus ist viel kleiner als die Palme."), blick="kaktus"),
        _l("Ба́бушка ка́ждый день … помидо́ры.", "Oma gießt jeden Tag die Tomaten.", "полива́ет", "она́ → Endung -ет.", ("полива́ют", "gießen (sie)", "Das ist Mehrzahl. ба́бушка ist eine Person."), ("полива́ть", "gießen", "Nach ба́бушка braucht man eine Form mit Person, nicht den Infinitiv."), blick="leyka"),
        _l("На де́реве … лимо́ны.", "Am Baum wachsen Zitronen.", "расту́т", "лимо́ны sind mehrere → -ут.", ("растёт", "wächst (eine)", "Die Zitronen sind Mehrzahl."), ("расти́", "wachsen", "Das ist der Infinitiv."), blick="limon"),
        _l("Орхиде́я … всю зи́му.", "Die Orchidee blüht den ganzen Winter.", "цветёт", "она́ → Endung -ёт.", ("цвету́т", "blühen (sie)", "Die орхиде́я ist Einzahl."), ("цвести́", "blühen", "Das ist der Infinitiv."), blick="orkhideya"),
    ]),
    dict(id="sad", titel="Sätze im Grünen", zeichen="🧩", art="bauen", runde=8,
         regel="<p>Adjektive stehen vor ihrem Wort und bekommen seine Endung: <b>высо́кую па́льму</b>. Vergleich: A <b>вы́ше, чем</b> B.</p>", aufgaben=[
        dict(ru="Ба́бушка полива́ет высо́кую па́льму.", de="Oma gießt die hohe Palme.", dazu=["высо́кая"], namen=["Ба́бушка"], auch=["Высо́кую па́льму полива́ет ба́бушка."], erkl="высо́кую па́льму – Akkusativ, denn was gießt sie?"),
        dict(ru="Па́льма вы́ше, чем фи́кус.", de="Die Palme ist höher als der Gummibaum.", dazu=["высо́кая"], erkl="Vergleich: вы́ше, чем."),
        dict(ru="Ка́ктус цветёт раз в год.", de="Der Kaktus blüht einmal im Jahr.", dazu=["цвету́т"], auch=["Раз в год ка́ктус цветёт."], erkl="раз в год – Akkusativ nach в: einmal im Jahr."),
        dict(ru="Попуга́й сиди́т в большо́й кле́тке.", de="Der Papagei sitzt in einem großen Käfig.", dazu=["больша́я"], auch=["В большо́й кле́тке сиди́т попуга́й."], erkl="в большо́й кле́тке – Präpositiv, denn wo? Adjektiv -ой."),
        dict(ru="Колю́чий ка́ктус стои́т на по́лке.", de="Der stachlige Kaktus steht auf dem Regal.", dazu=["по́лка"], auch=["На по́лке стои́т колю́чий ка́ктус."], erkl="на по́лке – Präpositiv, denn wo?"),
        dict(ru="Э́тот лимо́н бо́льше, чем помидо́р.", de="Diese Zitrone ist größer als die Tomate.", dazu=["большо́й"], erkl="бо́льше, чем – größer als."),
        dict(ru="В зи́мнем саду́ о́чень тепло́.", de="Im Wintergarten ist es sehr warm.", dazu=["сад"], auch=["О́чень тепло́ в зи́мнем саду́."], erkl="в зи́мнем саду́ – Präpositiv, denn wo? Adjektiv -ем, сад mit Sonderendung -у́."),
        dict(ru="Ма́ша лю́бит кра́сные цветы́.", de="Mascha liebt rote Blumen.", dazu=["кра́сный"], namen=["Ма́ша"], auch=["Кра́сные цветы́ Ма́ша лю́бит."], erkl="кра́сные цветы́ – Akkusativ Mehrzahl = Nominativ."),
    ]),
    dict(id="paare", titel="Grün und bunt", zeichen="🪴", art="paare", runde=3,
         regel="<p>Merke die Pflanzenwörter und ihr Gegenteil.</p><p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Pflanzen und Pflege", paare=[["полива́ть", "gießen"], ["расти́", "wachsen"], ["цвести́", "blühen"], ["сажа́ть", "pflanzen"], ["копа́ть", "graben"]]),
        dict(titel="Vergleiche", paare=[["вы́ше", "höher"], ["ни́же", "niedriger"], ["бо́льше", "größer"], ["ме́ньше", "kleiner"], ["тепле́е", "wärmer"]]),
        dict(titel="Adjektive", paare=[["колю́чий", "stachlig"], ["зелёный", "grün"], ["сухо́й", "trocken"], ["све́жий", "frisch"], ["паху́чий", "duftend"]]),
        dict(titel="Was steht da?", paare=[["па́поротник", "der Farn"], ["ле́йка", "die Gießkanne"], ["горшо́к", "der Blumentopf"], ["семена́", "die Samen"], ["ба́бочка", "der Schmetterling"]]),
    ]),
]
