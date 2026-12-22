# Drumherum des Cafés: alles, was man im 3D-Raum außer den 19 Wörtern antippen kann (k.zone in module/cafe/raum3d.js).
# (id, Russisch, Deutsch, Genus, Beispielsatz, Satz auf Deutsch, Hinweis) – jeder Satz passt zur Aufstellung im Raum.
U = [
 # Hülle
 ("pol", "пол", "der Boden, der Fußboden", "m", "Пол в кафе́ в кле́тку.", "Der Boden im Café ist kariert.",
  "в кле́тку – kariert: Ein Muster steht mit в + Akkusativ (кле́тка → в кле́тку, ebenso в поло́ску – gestreift). Auf dem Boden (wo?): на полу́"),
 ("stena", "стена́", "die Wand", "f", "Внизу́ стена́ деревя́нная.", "Unten ist die Wand aus Holz.",
  "внизу́ – unten (wo?); деревя́нная – aus Holz: Nominativ, Endung -ая wegen стена́ (weiblich); „ist“ fällt im Russischen weg"),
 ("oboi", "обо́и", "die Tapete", "pl", "В кафе́ зелёные обо́и.", "Im Café ist eine grüne Tapete.",
  "обо́и gibt es nur in der Mehrzahl, auf Deutsch aber „die Tapete“; deshalb зелёные (Nominativ Plural, -ые). в кафе́ – wo? → Präpositiv, кафе́ bleibt unverändert"),
 ("potolok", "потоло́к", "die Decke (des Raumes)", "m", "Ла́мпы вися́т на потолке́.", "Die Lampen hängen an der Decke.",
  "на потолке́ – an der Decke (wo? → Präpositiv, Endung -е́). Beim Beugen fällt das zweite о vor к aus: потоло́к → потолка́"),
 ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус идёт вдоль стены́.", "Die Fußleiste läuft an der Wand entlang.",
  "вдоль стены́ – an der Wand entlang: вдоль verlangt den Genitiv (стена́ → стены́). идёт heißt hier nicht „geht“, sondern „verläuft“"),
 ("dver", "дверь", "die Tür", "f", "Закро́йте, пожа́луйста, дверь!", "Machen Sie bitte die Tür zu!",
  "дверь – Akkusativ (was zumachen?), bei weiblichen Wörtern auf -ь gleich wie der Nominativ; закро́йте ist die höfliche Befehlsform von закры́ть"),
 # Fenster
 ("podokonnik", "подоко́нник", "die Fensterbank", "m", "На подоко́ннике стоя́т цветы́.", "Auf der Fensterbank stehen Blumen.",
  "на подоко́ннике – auf der Fensterbank (wo? → Präpositiv, Endung -е); darin steckt окно́ – das Fenster"),
 ("zanaveska", "занаве́ска", "die Gardine", "f", "На окне́ бе́лые занаве́ски.", "Am Fenster sind weiße Gardinen.",
  "на окне́ – am Fenster (wo? → Präpositiv, Endung -е́). занаве́ски ist die Mehrzahl von занаве́ска (nach к steht -и, nie -ы)"),
 # Theke
 ("stoyka", "сто́йка", "die Theke", "f", "Ко́фе мо́жно вы́пить у сто́йки.", "Den Kaffee kann man an der Theke trinken.",
  "у сто́йки – an der Theke (у + Genitiv; nach к steht -и, nicht -ы); мо́жно + Infinitiv – man kann, man darf"),
 ("vitrina", "витри́на", "die Auslage, die Vitrine", "f", "В витри́не лежа́т пиро́жные.", "In der Auslage liegen Törtchen.",
  "в витри́не – in der Auslage (wo? → Präpositiv, Endung -е); витри́на heißt auch das Schaufenster"),
 ("pirozhnye", "пиро́жные", "die Törtchen, das Gebäck", "pl", "Каки́е у вас све́жие пиро́жные?", "Was für frische Törtchen haben Sie?",
  "пиро́жные – Nominativ Plural; die Einzahl пиро́жное ist sächlich und wird wie ein Adjektiv gebeugt. Nicht verwechseln mit пирожо́к, der gefüllten Teigtasche"),
 ("tort", "торт", "die Torte", "m", "Э́тот торт с я́годами.", "Diese Torte ist mit Beeren.",
  "с я́годами – mit Beeren: с „mit“ verlangt den Instrumental, im Plural -ами (я́годы → я́годами). торт ist die ganze Torte, пиро́жное das einzelne Törtchen"),
 ("shkaf", "шкаф", "der Schrank", "m", "Таре́лки стоя́т на шкафу́.", "Die Teller stehen auf dem Schrank.",
  "на шкафу́ – auf dem Schrank (wo? → Präpositiv); шкаф hat hier die betonte Sonderendung -у́ statt -е, ebenso в шкафу́ – im Schrank"),
 ("banka", "ба́нка", "das Glas (mit Deckel), die Dose", "f", "На по́лке стоя́т ба́нки с варе́ньем.", "Auf dem Regal stehen Gläser mit Marmelade.",
  "с варе́ньем – mit Marmelade: с „mit“ verlangt den Instrumental (варе́нье → варе́ньем). ба́нка ist das Glas zum Aufbewahren, стака́н das Glas zum Trinken"),
 ("stakan", "стака́н", "das Glas", "m", "Да́йте, пожа́луйста, стака́н воды́.", "Geben Sie mir bitte ein Glas Wasser.",
  "стака́н воды́ – ein Glas Wasser: Was im Glas ist, steht im Genitiv (вода́ → воды́). стака́н selbst ist Akkusativ (was geben?) und sieht aus wie der Nominativ"),
 # Tische und Bank
 ("skatert", "ска́терть", "die Tischdecke", "f", "На столе́ бе́лая ска́терть.", "Auf dem Tisch liegt eine weiße Tischdecke.",
  "на столе́ – auf dem Tisch (wo? → Präpositiv, Endung -е́). ска́терть ist weiblich, obwohl das Wort auf -ь endet, deshalb бе́лая"),
 ("saharnitsa", "са́харница", "die Zuckerdose", "f", "В са́харнице есть са́хар.", "In der Zuckerdose ist Zucker.",
  "в са́харнице – in der Zuckerdose (wo? → Präpositiv, Endung -е). са́хар ist der Zucker, са́харница das Gefäß dafür; ebenso: соль – das Salz, соло́нка – der Salzstreuer"),
 ("divan", "дива́н", "die Polsterbank, das Sofa", "m", "Мо́жно сесть на дива́н?", "Darf man sich auf die Bank setzen?",
  "на дива́н – auf die Bank (wohin? → Akkusativ); wo?: на дива́не (Präpositiv). дива́н ist das Sofa und im Café auch die gepolsterte Bank"),
 ("posetitel", "посети́тель", "der Gast, der Besucher", "m", "Посети́тель сиди́т у стены́.", "Der Gast sitzt an der Wand.",
  "у стены́ – an der Wand (у + Genitiv, стена́ → стены́). посети́тель ist der Gast im Café oder der Besucher im Museum; гость ist der Gast, den man zu sich einlädt"),
 ("gazeta", "газе́та", "die Zeitung", "f", "На столе́ лежи́т газе́та.", "Auf dem Tisch liegt eine Zeitung.",
  "газе́та ist hier Subjekt (Nominativ). Zeitung lesen: чита́ть газе́ту – Akkusativ (was lesen?), -а wird zu -у"),
 # Anrichte
 ("bufet", "буфе́т", "die Anrichte, das Büfett", "m", "Самова́р стои́т на буфе́те.", "Der Samowar steht auf der Anrichte.",
  "на буфе́те – auf der Anrichte (wo? → Präpositiv, Endung -е); буфе́т heißt auch der Imbiss, etwa im Theater"),
 ("samovar", "самова́р", "der Samowar", "m", "В самова́ре горя́чая вода́.", "Im Samowar ist heißes Wasser.",
  "в самова́ре – im Samowar (wo? → Präpositiv, Endung -е). сам – selbst, вари́ть – kochen: der „Selbstkocher“"),
 ("bubliki", "бу́блики", "die Teigkringel", "pl", "Бу́блики едя́т с ча́ем.", "Teigkringel isst man zum Tee.",
  "с ча́ем – zum Tee, wörtlich „mit Tee“: с + Instrumental (чай → ча́ем). бу́блики ist hier Akkusativ (was isst man?), Einzahl бу́блик; едя́т – man isst"),
 # Wandschmuck und Licht
 ("plakat", "плака́т", "das Plakat", "m", "На стене́ вися́т ста́рые плака́ты.", "An der Wand hängen alte Plakate.",
  "на стене́ – an der Wand (wo? → Präpositiv, Endung -е́). плака́ты ist Nominativ Plural, dazu ста́рые (-ые)"),
 ("bra", "бра", "die Wandlampe", "n", "Над дива́ном вися́т бра.", "Über der Bank hängen Wandlampen.",
  "над дива́ном – über der Bank (wo? → над + Instrumental, Endung -ом). бра ist unveränderlich: Einzahl und Mehrzahl sind gleich, die Mehrzahl zeigt hier das Verb вися́т"),
 # Eingang und Garderobe
 ("veshalka", "ве́шалка", "der Kleiderständer; der Kleiderbügel", "f", "Пальто́ виси́т на ве́шалке.", "Der Mantel hängt am Kleiderständer.",
  "на ве́шалке – am Kleiderständer (wo? → Präpositiv, Endung -е); verwandt mit ве́шать – aufhängen"),
 ("palto", "пальто́", "der Mantel", "n", "Э́то ва́ше пальто́?", "Ist das Ihr Mantel?",
  "пальто́ ist unveränderlich und sächlich, deshalb ва́ше"),
 ("sharf", "шарф", "der Schal", "m", "Не забу́дьте шарф!", "Vergessen Sie den Schal nicht!",
  "не забу́дьте – vergessen Sie nicht! (Imperativ von забы́ть); шарф – Akkusativ, bei Dingen gleich wie der Nominativ"),
 ("shlyapa", "шля́па", "der Hut", "f", "На ве́шалке виси́т шля́па.", "Am Kleiderständer hängt ein Hut.",
  "шля́па ist der Hut mit Krempe, ша́пка die Mütze"),
 ("zont", "зонт", "der Regenschirm", "m", "Возьми́те зонт, бу́дет дождь.", "Nehmen Sie den Schirm mit, es wird regnen.",
  "зонт – Akkusativ (was mitnehmen?), wie der Nominativ; бу́дет дождь – es wird regnen, wörtlich „es wird Regen sein“. Im Alltag oft auch зо́нтик"),
 ("kovrik", "ко́врик", "die Fußmatte", "m", "Пе́ред две́рью лежи́т ко́врик.", "Vor der Tür liegt eine Fußmatte.",
  "пе́ред две́рью – vor der Tür (wo? → пе́ред + Instrumental; дверь → две́рью); ко́врик – kleiner Teppich, von ковёр"),
 ("rastenie", "расте́ние", "die Pflanze", "n", "В углу́ стои́т расте́ние.", "In der Ecke steht eine Pflanze.",
  "в углу́ – in der Ecke (wo? → Präpositiv mit betontem -у́; у́гол verliert dabei das о: в углу́). расте́ние ist verwandt mit расти́ – wachsen"),
]
BLOCK = [dict(id=i, ru=r, de=d, genus=g, satz=s, satz_de=sd, hinweis=h) for i, r, d, g, s, sd, h in U]


def pruefe(block):
    f = []
    ist = [w["id"] for w in block]
    if len(set(ist)) != len(ist):
        f.append("doppelte ids")
    for w in block:
        for k in ("ru", "de", "satz", "satz_de", "hinweis"):
            if not w.get(k):
                f.append(f"{w['id']}: '{k}' fehlt")
        if w["genus"] not in ("m", "f", "n", "pl"):
            f.append(f"{w['id']}: Genus '{w['genus']}'")
        for teil in (w["ru"] + " " + w["satz"]).split():
            if "\u0301" not in teil and "ё" not in teil and sum(c in "аеёиоуыэюя" for c in teil.lower()) > 1:
                f.append(f"{w['id']}: Betonung fehlt in '{teil}'")
    return f
