// Город – Kleiderkammer: gemeinsame 3D-Bibliothek für Damen- und Herrenmode (und alles, was sich anziehen lässt).
// Einbinden im Bauplan eines Raums:
//     import { mode } from '/static/raum3d_mode.js';
//     export default function (k) { const M = mode(k); … }          // k = Werkzeugkasten des Raums (static/raum3d.js)
// Alles ist gemalt (Canvas-Texturen über k.bild) und aus Drehkörpern, Extrusionen und Rohren geformt – keine Bilddateien, kein zusätzliches Licht.
// Eigene Bilder/Materialien werden zwischengespeichert: gleiche Art + gleiche Farbe teilen sich ein Material (= ein Zeichenaufruf nach dem Verschmelzen).
//
// KOORDINATEN: y nach oben, Füße/Boden bei y = 0, Vorderseite +z, ry = Drehung um y (Bogenmaß; 0 = Blick nach +z, wie bei mensch()).
// ABLAGE (gilt für alle Teile): ohne `eltern` und ohne `einzeln` kommen die Netze in k.fest und werden vom Gerüst je Material verschmolzen (billig, unbeweglich);
//   `einzeln: true` → bewegliches Teil in k.szene (nicht verschmolzen); `eltern: Gruppe` → in diese Gruppe. Klickflächen meldet immer der Raum selbst
//   (k.hotspot / k.zone) – die Rückgaben liefern dafür fertige Quader (THREE.Box3, Weltkoordinaten).
// SCHATTEN: Der Raum zeichnet seine Schattenkarte nur einmal. Alles, was sich später ändert (zieheAn, zeige, Vorhang), ruft selbst k.schattenNeu() auf.
//
// ARTEN (21):  kleid rock hose jeans pulli bluse hemd jacke mantel anzug sakko schal krawatte guertel muetze handschuhe pumps schuhe stiefel tasche socken
// FARBEN (M.FARBEN, Name → Hex, für Inhalte verbindlich):
//     rot #c8302a, blau #2b5fa8, schwarz #26262c, weiss #f4f1ea, gruen #3f7d4e, grau #6d737c, braun #7a4e2d, beige #cdb48c, gelb #e8bd3c,
//     hellblau #9cc3e2, rosa #e7a7b8, violett #8d7cc3, tuerkis #2f8f86 – überall darf statt des Namens auch '#rrggbb' oder eine Zahl stehen.
// M.ARTEN = Liste der Arten.
//
// ======================================================================== KLEIDUNG
// M.stueck(art, farbe, { lage, x, y, z, ry, rx, rz, s, eltern, einzeln, kurz, passt }) → THREE.Group (userData.h = Höhe/Länge in m, userData.art, userData.lage)
//     lage:  'buegel'    hängt am Holzbügel; Ursprung = Haken oben (y = Oberkante der Stange + 0,013 setzen), Vorderseite +z, Stück ~0,55 flach.
//                        Arten: kleid rock hose jeans pulli bluse hemd jacke mantel anzug sakko (Rock/Hose am Klemmbügel), krawatte (flach hängend), tasche (am Henkel).
//                        Länge unter dem Haken: Kleid ~1,0 · Mantel ~1,2 · Hose ~0,95 · Oberteile ~0,7
//            'gefaltet'  Stapelbares; Ursprung = Mitte der Unterseite (y = Tischplatte); userData.h = Höhe (nächstes Stück bei y + h);
//                        Arten: kleid rock hose jeans pulli bluse hemd jacke mantel anzug sakko schal; Grundfläche ~0,3 × 0,35 m, Höhe 0,04–0,13
//            'stehend'   Schuhe als Paar (pumps schuhe stiefel; Ursprung zwischen den Füßen, Spitzen nach +z), tasche (steht auf dem Boden), muetze (auf dem Rand)
//            'liegend'   schal (gefaltet mit Fransen), krawatte, guertel (aufgerollt mit Schnalle), handschuhe (Paar flach), socken (Paar flach) – Ursprung auf der Unterlage
//            Wird eine Lage für die Art nicht angeboten, gilt die Standardlage der Art (Kleidung → buegel, Schal/Krawatte/Gürtel/Handschuhe/Socken → liegend,
//            Schuhe/Tasche/Mütze → stehend).
//     kurz:  kurze Form – Kleid und Rock enden über dem Knie, Hemd/Bluse mit kurzen Ärmeln.
//     passt: nur für getragene Stücke relevant (siehe zieheAn); 'klein' = sichtbar zu eng und zu kurz, 'gross' = schlackert.
//     Kosten (Dreiecke, Zeichenaufrufe: ein Material je Art+Farbe plus geteilte Knopf-/Messingmaterialien): kleid 2.800 · pulli 2.300 · sakko 3.800 · mantel 4.000 · jeans 1.800
//            · pumps 760 · schuhe 820 · stiefel 1.400 · tasche 860 · schal 320 · krawatte 210 · mütze 550 · handschuhe 1.700 · socken 380 · gürtel 440 · gefaltet je 400–900.
//
// M.kleiderreihe(art | [arten], farben[], { x1, x2, y, z, ry, abstand = 0,11, anzahl, winkel = 0,95, schau = true, kurz, ring: { x, z, r } })
//     Viele Bügelstücke auf einer Stange in Höhe y (Oberkante der Stange; Haken hängt darüber), von x1 bis x2 bei Tiefe z, Reihe um ry gedreht (um ihre Mitte).
//     Die Arten wechseln reihum, die Farben sind pseudozufällig verteilt (gleiche Eingabe → gleiches Bild). Die Stücke hängen um `winkel` gedreht (wie im Laden, man sieht
//     Seiten und Ärmel); das erste zeigt sich von vorn (schau). `ring`: Rundständer – Stücke im Kreis (r = Radius der Stange). Instanzen: je Art ein Zeichenaufruf + einer für
//     alle Bügel, ~600–1.100 Dreiecke je Stück (gröbere Ringe als bei M.stueck).  → { n, items: [{ art, farbe, x, z }], quader (Bereich der hängenden Ware) }
//     Stange/Ständer selbst: M.stange / M.rundstaender (unten).
// M.handStueck(art, farbe, { eltern = k.kamera, x = 0,3, y, z = -0,75, rx, ry, s, lage }) → Group: ein Stück „in der Hand“ vor der Kamera (Aufhängbares am Bügel, Pullover/Hemd/Bluse/Schal
//     als Stapel; Maßstab 0,34 bzw. 0,7). Hängt an der Kamera (Ebene 1, nicht im Spiegel, wirft keinen Schatten) – zum Ausblenden `.visible = false` oder `.removeFromParent()` + raeumeAb.
// M.kleiderbuegel({ x, y, z, ry, typ: 'schulter' | 'klemme', eltern, einzeln }) → leerer Holzbügel, Ursprung = Haken oben (für „leere Bügel“, ве́шалка). ~180 / 500 Dreiecke
//
// ======================================================================== PUPPE UND PERSONEN
// M.puppe({ x, z, ry, frau = true, podest = 0, kopflos = false, sockel = true, kleidung: [{ art, farbe, kurz?, passt? }] })
//     → { g, zieheAn(liste, sofort = false), leer(), aktuell(), kopfPunkt (Vector3 über dem Kopf, für Schilder/Sprechblasen), quader (ganze Puppe), x, z, ry, frau }
//     Schaufensterpuppe (helle Keramik, ~1,8 m hoch, auf kleiner dunkler Bodenplatte; podest = Höhe des Podiums darunter, y der Füße = podest + 0,014).
//     zieheAn(liste) kann beliebig oft aufgerufen werden: `liste` ist der GANZE Soll-Zustand. Pro Platz zählt das letzte Stück der Liste, Verdrängtes fällt weg:
//         kleid → oben+unten · anzug → jacke+unten · rock/hose/jeans → unten · pulli/bluse/hemd → oben · sakko → jacke · mantel/jacke → mantel · schal → hals ·
//         krawatte → kragen · guertel → taille · muetze → kopf · handschuhe → haende · pumps/schuhe/stiefel → fuesse · socken → socken · tasche → tasche
//         (Kleid verdrängt Hose/Rock und umgekehrt; Anzug, Sakko und Hose ebenso.) Schichten sitzen ohne Durchdringung übereinander
//         (Mantel über Anzug über Hemd, Krawatte auf dem Hemd, Schal über dem Kragen, Gürtel über der äußersten Schicht, Mütze auf dem Kopf).
//     Neue Stücke blenden weich ein (0,4 s); entfernte werden samt Geometrie freigegeben (dispose). Dabei wird die Schattenkarte neu gezeichnet.
//     Die Fußhöhe passt sich an: Pumps heben die Ferse (Frau ohne Schuhe steht auf Zehenspitzen), flache Schuhe nicht.
//     Kosten (gemessen): leer 3 Aufrufe / 3.800 Dreiecke · Kleid + Pumps 6 / 6.600 · Anzug mit Hemd, Krawatte, Mantel, Schuhen, Mütze und Schal 19 / 17.800
//     (Zeichenaufrufe wachsen mit der Zahl der Stücke: je Stück 1–3; die Puppe wird nicht verschmolzen).
// M.person({ x, z, ry, frau, kind = false, haut, hautFarbe, haar, brauen, tuch, podest, kleidung: [{ art, farbe, kurz?, passt? }] })
//     → wie mensch() aus raum3d_leute.js (g, kopf, kopfPunkt, x, z, ry, y) plus { zieheAn(liste, sofort), aktuell(), quader, kind }.
//     Menschen mit Gesicht, Haar, Händen; Rumpf, Arme und Beine nehmen die Farbe der äußersten Kleidung an (kurze Ärmel/Kleid → nackte Arme, Rock/Kleid → nackte Beine).
//     Ohne Kleidung steht eine schlichte graue Grundkleidung. Optionen haut (Zahl), hautFarbe ('#rrggbb'), haar (Zahl), brauen ('#rrggbb') wie bei mensch().
//     kind: Maßstab 0,62, größerer Kopf. Die Köpfe drehen sich mit `leute(k).schaut(liste, dt, s)` zum Besucher (wie mensch()).
//     Kosten (gemessen): immer 3 Zeichenaufrufe (Körper + Kleidung = ein Netz mit Eckenfarben, Kopf = Gesicht + Haar/Hals/Mütze); Kleid 5.600 Dreiecke · Mantel + Mütze 7.300 · Anzug mit
//     Hemd und Krawatte 10.100. Keine Stofftexturen (Falten, Revers, Kragen sind Form). zieheAn baut Körper und Kopfzeug neu (kein Einblenden) – für seltene Wechsel gedacht.
// M.spiegelfigur({ x, z, ry, breite = 0,8, hoehe = 1,9, frau = true, wand = false })
//     Spiegel mit Holz-/Messingrahmen und Spiegelglas-Nische (Standspiegel auf Fußleiste; wand: true = flach an der Wand). Vorderseite +z.
//     Leer spiegelt er den Laden (gemaltes, unscharfes Bild, Lichtstreifen). → { g, figur, quader, oeffnung: { b, h, y }, x, z, ry,
//         zeige({ art, farbe, passt: 'klein' | 'gross' | undefined, kurz }), weg() }
//     zeige(): hinter dem Glas steht eine Person in Straßenkleidung (Jeans + weißer Pulli/Hemd), die das Stück trägt (passt: 'klein' = zu eng/zu kurz, 'gross' = schlackert).
//     weg(): Person ausgeblendet. Kosten: ohne Person ~250 Dreiecke und 5 Materialien (Holz, Messing, Glas, Rückwand, Glanzschicht);
//     die Person kommt erst mit zeige() dazu (+3 Aufrufe, 6–10.000 Dreiecke, solange sie sichtbar ist; weg() blendet sie aus und spart sie wieder).
// M.schneiderpuppe({ x, y = 0, z, ry, eltern, einzeln }) → { g, quader }   Schneider-Büste (Leinen mit Nähten und Maßband, Messingkappe) auf Stativ, ~1,5 m. 1.500 Dreiecke, 4 Aufrufe (verschmolzen weniger).
//
// ======================================================================== LADENMÖBEL UND GUM-BAUTEILE
// (Möbel nehmen { x, z, ry, eltern, einzeln }; sie hängen Kleidung nicht selbst auf – M.kleiderreihe / M.stueck an die gelieferten Maße anschließen)
// ---------------------------------------------------------------- Möbel und GUM-Bauteile (M.…) ----------------------------------------------------------------
// Gemeinsame Regeln: y nach oben, Füße auf y = 0, Vorderseite +z, ry = Drehung um y (Bogenmaß). Alle Möbel nehmen { x, z, ry, eltern, einzeln }:
//   ohne eltern → Kinder in k.fest (werden vom Gerüst je Material verschmolzen); einzeln: true → bewegliches Teil in k.szene; eltern → in diese Gruppe
//   (Quader der Rückgabe sind Weltkoordinaten ohne Eltern-Drehung). Jede Funktion gibt { g (Gruppe), quader (Box3 der Klickfläche) … } zurück,
//   meldet aber selbst keine Klickflächen (hotspot/zone macht der Raum). Quader = k.quader-kompatible THREE.Box3.
// Linien-Möbel (stange, wandregal, wand) bekommen (x1,z1)→(x2,z2); die Vorderseite liegt LINKS der Richtung von oben gesehen = (−dz, dx):
//   Nordwand West→Ost zeigt nach Süden (+z); Ostwand Nord→Süd nach Westen; Südwand Ost→West nach Norden; Westwand Süd→Nord nach Osten.
//   Rückgabe enthält dann vorn: [fx, fz].
// M.stange({ x1, z1, x2, z2, y = 1.6, stehend = false, metall = 'messing'|'chrom', abstand = 0.28, r = 0.0125, unten })
//     Wandstange (Halter zur Wand HINTER der Stange, also −vorn, Abstand `abstand`) oder stehend (zwei Pfosten mit Fuß; unten: Höhe einer Ablagestange).
//     → { g, quader (Bereich der hängenden Ware: 0,64 m tief, von y−1,5 bis y+0,12), x1, z1, x2, z2, y, laenge, vorn }   ~700 / 400 Dreiecke, 1–2 Materialien
// M.rundstaender(x, z, { y = 1.5, r = 0.46, metall = 'chrom', schild: 'Text' })  oder M.rundstaender({ x, z, … })
//     Ring (Radius r) in Höhe y auf Mittelstange, Fuß, Speichen.  → { g, x, z, y, r, quader }   ~1200 Dreiecke, 2 Materialien
// M.wandregal({ x1, z1, x2, z2, y, faecher = 4 (Ebenen), hoehe = 2.1, tiefe = 0.4, farbe = '#8a5a35', sockel = 0.1, felder (Spalten, Standard Länge/0,95), leiste })
//     Holzregal mit Rückwand, Sockel, Deckplatte, Pfosten.  → { g, faecher: [{ x1, z1, x2, z2, y, tiefe, vorn, ebene, feld, hoch }] (Oberkante jedes Fachs, Rückenlinie;
//     vorn = Richtung zum Besucher, hoch = freie Höhe), quader, laenge, vorn, hoehe, tiefe }   ~120 Dreiecke, 3 Materialien
// M.tisch({ x, z, w = 1.2, d = 0.7, h = 0.78, platte = 'holz'|'marmor'|'glas', farbe, rund = false (dann Durchmesser w, Säulentisch), beine = 'holz'|'messing'|'schwarz', dicke })
//     → { g, x, z, w, d, h, y (= Oberkante), quader }   ~170 (eckig) / ~380 (rund) Dreiecke, 2 Materialien
// M.sessel({ x, z, ry, farbe = '#7a1f3d' })  Clubsessel aus Samt mit Knöpfen, Blick +z.  → { g, sitzhoehe, quader }   ~2700 Dreiecke, 4 Materialien
// M.hocker({ x, z, r = 0.2, h = 0.42, farbe })  → { g, sitzhoehe, quader }   ~350 Dreiecke;   M.bank({ x, z, ry, w = 1.4, d = 0.5, h = 0.46, farbe }) → { g, sitzhoehe, quader }   ~570
// M.pflanze({ x, z, h = 1.4, topf = '#e9e2d4', blatt = '#3d7a42' })  Ficus im Keramiktopf.  → { g, h, quader }   ~1400 Dreiecke, 6 Materialien (eine Pflanze je Ecke genügt)
// M.teppich({ x, z, ry, w = 2.4, d = 1.6, farbe = '#7a1f3d', muster = 'orient'|'streifen'|'schlicht' })  gemalt, 1,4 cm dick.  → { g, quader }   ~36 Dreiecke
// M.schild(text, farbe = '#7a1f3d', { x, y, z, ry, w = 1.2, h = 0.32, schrift = '#f3e9cf', rahmen = 'messing'|'holz'|'keiner', haengend, decke (y der Befestigung), px, schriftart })
//     Gemaltes Schild, Mitte bei (x, y, z); text darf '\n' enthalten; Vorderseite +z (ry = π für die andere Seite). Schrift 800 Manrope (Russisch mit Betonung möglich).
//     → { g, quader }   ~60 Dreiecke, 2 Materialien
// M.schuhregal({ x, z, ry, w = 1.4, hoehe = 1.3, reihen = 4, tiefe = 0.34, farbe = '#6b4528', neigung = 0.14 })  Schrägfächer, Rückwand an +z-abgewandter Seite (hinten = −z).
//     → { g, plaetze: [{ x, y, z, ry, rx, ebene, platz }] (Standpunkte für Schuhe: ry = Drehung des Regals, rx = Neigung des Bretts), faecher: [{ x1, z1, x2, z2, y, tiefe, neigung }], quader }   ~160 Dreiecke
// M.hutstaender({ x, z, h = 1.8, arme = 6, farbe = '#3a2416' })  gedrechselter Garderobenständer mit Messinghaken.  → { g, haken: [{ x, y, z }] (Weltpunkte), h, quader }   ~1200 Dreiecke
// M.korb({ x, z, r = 0.28, h = 0.3, farbe = '#b98c52', ware: Farbe | [Farben] (Wollknäuel), henkel = true })  → { g, quader, oben }   ~1050 (3450 mit Ware)
// M.kiste({ x, z, w = 0.6, d = 0.4, h = 0.28, farbe, ware })  offene Holzkiste.  → { g, quader, oben }   ~200 (mit Ware ~+1500)
// M.naehmaschine({ x, y = 0, z, ry, untergestell = false })  alte schwarze Maschine mit Goldschrift ПОДОЛЬСК; y = Höhe der Tischplatte, auf der sie steht (ohne untergestell);
//     mit untergestell: eigener Tritt-Tisch (Oberkante 0,78 m, y ignoriert).  → { g, quader }   ~500 / ~1250 Dreiecke, 4–6 Materialien
// M.stoffballen(farbe = '#2b5fa8', { x, y, z, ry, l = 0.5, r = 0.09, muster = 'uni'|'streifen'|'karo'|'tweed', liegend = false })  → { g, quader, hoehe }   ~140 Dreiecke, 3 Materialien
//     (liegend: Achse entlang lokalem x, Unterkante bei y)
// M.kabine({ x, z, ry, breite = 1.1, tiefe = 1.1, hoehe = 2.3, farbe = '#7a1f3d' (Vorhang, Hocker, Teppich), holz, seite = 1 (Scharnier links; −1 rechts) })
//     Öffnung +z.  → { g, vorhang(offen: true|false|0…1, sofort = false), quaderVorhang, quaderKabine, eingang: {x, z} (0,7 m vor der Öffnung), innen: Vector3, ist() }
//     vorhang() fährt animiert (k.bewege, ~0,4 s) und ruft k.schattenNeu(); quaderVorhang ist EINE Box3, die beim Fahren verändert wird (Klickfläche mit k.beweglich(id) anmelden,
//     dann folgen Rahmen und Schild). Der Vorhang ist `einzeln`.  ~2300 Dreiecke, 7 Materialien (Vorhang 2 davon)
// M.kasse({ x, z, ry, w = 1.8, d = 0.7, h = 0.98, farbe = '#4a2e1c', platte = 'marmor'|'holz' })  Ladentisch (Kundenseite +z), Marmorplatte, Bildschirm (zur Kassiererin gedreht),
//     Kartenterminal vorn, Drucker, Klingel, zwei Papiertüten „ГУМ“.  → { g, quader (Tresen), quaderGeraet (Bildschirm), quaderTerminal, quaderTueten, oben (Plattenhöhe),
//     verkaeufer: { x, z, ry } (Standort hinter dem Tresen, Blick +z), kunde: { x, z } (davor) }   ~840 Dreiecke, 5 Materialien
// M.podium({ x, z, r (rund) | w, d, h = 0.25, farbe = '#efe7d8', rand = 'messing', stufe })  → { g, oben, quader }   ~40 Dreiecke
// M.lampe({ x, z, typ = 'haenge' (Kugel an Stab; y = Höhe der Kugel, decke = Befestigung) | 'steh' (h) | 'tisch' })  leuchtet gemalt (MeshBasic), kein Licht.  → { g }   ~270–520 Dreiecke
// M.vitrine({ x, z, w = 0.9, d = 0.45, h = 1.9, faecher = 3 })  Messing/Holz mit Glasböden, offene Front.  → { g, fach: [{ x, y, z, breite, tiefe }], quader }   ~110 Dreiecke
// M.saeule({ x, z, r = 0.28, h = 4.2, stil = 'stein'|'weiss' })  Sandsteinsäule mit Basis und Kapitell.  → { g, h, r, quader }   ~680 Dreiecke
// GUM:
// M.gumFront({ x1, x2, z, tuer: [a, b], fenster: [[a, b], …], H = 4.6, fensterH, tuerH, tiefe = 0.45, sockelH = 0.5, passage = true, abstandAussen = 8, band: 'Text' })
//     Sandsteinwand mit Rundbogen-Öffnungen (a, b = x-Bereiche, absolut), Messingrahmen mit Sprossen, Sockel, Gesims; Außenseite = +z: Steinboden und eine gemalte
//     GUM-Passage (Galerien, Glasdach, Passanten) im Abstand `abstandAussen` m hinter der Wand (Boden-/Hintergrundflächen reichen so weit nach +z: Raumgrenzen beachten, grenzen/Wand
//     nicht begehbar machen). Innenseite zeigt Stein. Der Rest der Wand (Fenster sind offen, kein Glas) ist massiv.
//     → { g, z, innen (z der Innenseite), aussen, H, quader, hindernisse: [[x1,z1,x2,z2]…] (ohne Tür), fenster: [{ x1, x2, quader }], tuer: { x1, x2, mitte, hoehe, quader } | null,
//     pfeiler: [Box3] (Wandstücke zwischen den Öffnungen), ueberOeffnung: [Box3] }   ~1400 Dreiecke (+ Himmel-/Bodenflächen), 5 Materialien
// M.gumDecke({ x1, x2, z1, z2, H = 4.6 (Höhe der Wandoberkante), rise = 1.7, abstand = 1.9, zugstangen = true })  Glastonne (Bögen über x, Rippen je `abstand` in z), helle Glasfläche
//     (MeshBasic, wirft keinen Schatten, ist kein Licht), Gesims rundum.  → { g, oben (= H + rise), rise }   ~7300 Dreiecke, 3 Materialien
// M.wand({ x1, z1, x2, z2, H = 3.6, stil = 'damen' (Altrosa-Damast, Beere-Paneele, Messinglinie) | 'herren' (Dunkelblau, Nussholz-Täfelung, Messing), farbe (Tapete/Paneele), dicke = 0.12,
//     oeffnungen: [[a, b, hoehe = 2.3]] })  Mittellinie (x1,z1)→(x2,z2), Schauseite wie oben (links der Richtung), a, b = Abstand vom Anfang; Türrahmen eingebaut.
//     → { g, laenge, vorn, quader, hindernisse: [[x1,z1,x2,z2]…] (Teilstücke am Boden), segmente: [Box3 …] }   ~12 Dreiecke je Stück
// M.boden({ x1, z1, x2, z2, stil = 'herren' (Fischgrät-/Chevron-Parkett) | 'damen' (Steinplatten) })  → { mesh }  (Plane, `einzeln`, auf y = 0,002; mit k.spiegelBoden(mesh) kombinierbar)
//
// ======================================================================== INTERN
// Körpermaße wie mensch(): Rumpf = Drehkörper (halbe Breite B(y), Tiefe 0,62 davon), Beine x = ±0,09, Arme x = ±0,22 – alle Kleider sind aus diesen Maßen gebaut und passen
// deshalb auf Puppe und Person gleich. Stofftexturen (weiß-grau, Gewebe, Nähte, Taschen) werden mit der Garnfarbe multipliziert; Kragen, Revers, Knöpfe, Ärmel,
// Taschenklappen, Gürtel, Schnallen sind echte Geometrie.

import { leute } from '/static/raum3d_leute.js';

export function mode(k) {
    const M = {};
    const { THREE, netz, stoff, fest, szene } = k;
    const L = leute(k);
    const PI = Math.PI, TAU = Math.PI * 2;

    // ======================================================================== Farben
    const FARBEN = {
        rot: '#c8302a', blau: '#2b5fa8', schwarz: '#26262c', weiss: '#f4f1ea', gruen: '#3f7d4e', grau: '#6d737c',
        braun: '#7a4e2d', beige: '#cdb48c', gelb: '#e8bd3c', hellblau: '#9cc3e2', rosa: '#e7a7b8', violett: '#8d7cc3', tuerkis: '#2f8f86',
    };
    const ARTEN = ['kleid', 'rock', 'hose', 'jeans', 'pulli', 'bluse', 'hemd', 'jacke', 'mantel', 'anzug', 'sakko', 'schal', 'krawatte',
        'guertel', 'muetze', 'handschuhe', 'pumps', 'schuhe', 'stiefel', 'tasche', 'socken'];
    // Farbe als Name, '#rrggbb' oder Zahl → Zahl
    const hex = (f) => (typeof f === 'number' ? f : FARBEN[f] ? parseInt(FARBEN[f].slice(1), 16) : parseInt(String(f || '#888888').replace('#', ''), 16));
    const hell = (f) => { const h = hex(f); return (((h >> 16) & 255) * 0.3 + ((h >> 8) & 255) * 0.59 + (h & 255) * 0.11) / 255; };
    const mische = (a, b, t) => new THREE.Color(hex(a)).lerp(new THREE.Color(hex(b)), t).getHex();
    // Stofffarben wirken unter Raumlicht und Tonwertkurve zu dunkel/gesättigt: leicht aufhellen
    const _weiss = new THREE.Color(0xffffff);
    const anpass = (f) => new THREE.Color(hex(f)).lerp(_weiss, 0.06).multiplyScalar(1.1);
    const dunkler = (f, t = 0.3) => mische(f, 0x000000, t), heller = (f, t = 0.3) => mische(f, 0xffffff, t);

    // ======================================================================== Geometrie-Werkzeuge
    const rnd = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();   // feste Zufallsfolge: gleiches Bild bei jedem Start
    // Lage anwenden: Verschiebung, Drehung (YXZ), Maßstab – verändert und liefert die Geometrie
    const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _e = new THREE.Euler(), _p = new THREE.Vector3(), _s = new THREE.Vector3();
    function setze(geo, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, sx = 1, sy = sx, sz = sx) {
        _q.setFromEuler(_e.set(rx, ry, rz, 'YXZ'));
        geo.applyMatrix4(_m.compose(_p.set(x, y, z), _q, _s.set(sx, sy, sz)));
        return geo;
    }
    // Mehrere Geometrien zu einer (ohne Index, mit position, normal, uv)
    function vereine(geos) {
        const liste = geos.filter(Boolean).map(g => {
            const n = g.index ? g.toNonIndexed() : g;
            if (!n.attributes.uv) n.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(n.attributes.position.count * 2), 2));
            if (!n.attributes.normal) n.computeVertexNormals();
            return n;
        });
        const ganz = new THREE.BufferGeometry();
        [['position', 3], ['normal', 3], ['uv', 2]].forEach(([name, je]) => {
            const alle = new Float32Array(liste.reduce((sum, x) => sum + x.attributes[name].array.length, 0));
            let ab = 0;
            liste.forEach(x => { alle.set(x.attributes[name].array, ab); ab += x.attributes[name].array.length; });
            ganz.setAttribute(name, new THREE.BufferAttribute(alle, je));
        });
        liste.forEach(x => x.dispose());
        return ganz;
    }
    // Hülle um eine senkrechte Achse aus Ringen: rows = [{ y, rx, rz, cx, cz, amp, freq, t }] von unten nach oben.
    // Vorderseite (+z) liegt bei u = 0,5 (Mitte der Textur), die Naht hinten. amp/freq: Falten rundum (freq ganzzahlig).
    // o: { v0, v1 (Bildhöhe von unten nach oben), u0, u1 }
    function huelle(rows, seg = 20, o = {}) {
        const n = rows.length, pos = [], uv = [], idx = [];
        const v0 = o.v0 ?? 0, v1 = o.v1 ?? 1, u0 = o.u0 ?? 0, u1 = o.u1 ?? 1;
        const y0 = rows[0].y, span = rows[n - 1].y - y0;
        for (let j = 0; j < n; j++) {
            const r = rows[j];
            const t = r.t ?? (Math.abs(span) > 1e-4 ? (r.y - y0) / span : j / (n - 1));
            for (let i = 0; i <= seg; i++) {
                const u = i / seg, phi = (u - 0.5) * TAU;
                const f = 1 + (r.amp ? r.amp * Math.cos(r.freq * phi) : 0);
                pos.push((r.cx || 0) + r.rx * f * Math.sin(phi), r.y, (r.cz || 0) + r.rz * f * Math.cos(phi));
                uv.push(u0 + (u1 - u0) * u, v0 + (v1 - v0) * t);
            }
        }
        for (let j = 0; j < n - 1; j++) for (let i = 0; i < seg; i++) {
            const a = j * (seg + 1) + i, b = a + 1, c = a + seg + 1, d = c + 1;
            idx.push(a, b, c, b, d, c);
        }
        const g = new THREE.BufferGeometry();
        g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
        g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
        g.setIndex(idx);
        g.computeVertexNormals();
        const nm = g.attributes.normal;                       // Naht glätten
        for (let j = 0; j < n; j++) {
            const a = j * (seg + 1), b = a + seg;
            _p.set(nm.getX(a) + nm.getX(b), nm.getY(a) + nm.getY(b), nm.getZ(a) + nm.getZ(b)).normalize();
            nm.setXYZ(a, _p.x, _p.y, _p.z); nm.setXYZ(b, _p.x, _p.y, _p.z);
        }
        return g;
    }
    // Längliche Hülle entlang z (Schuhe, Handschuhfinger): stationen = [{ z, cy, rx, ry, cx }], Querschnitt eine Ellipse in der xy-Ebene
    function lang(st, seg = 14, o = {}) {
        const n = st.length, pos = [], uv = [], idx = [];
        const z0 = st[0].z, span = st[n - 1].z - z0;
        for (let j = 0; j < n; j++) {
            const r = st[j];
            for (let i = 0; i <= seg; i++) {
                const th = i / seg * TAU;
                pos.push((r.cx || 0) + r.rx * Math.cos(th), r.cy + r.ry * Math.sin(th), r.z);
                uv.push(i / seg, (o.v0 ?? 0) + ((o.v1 ?? 1) - (o.v0 ?? 0)) * (r.z - z0) / span);
            }
        }
        for (let j = 0; j < n - 1; j++) for (let i = 0; i < seg; i++) {
            const a = j * (seg + 1) + i, b = a + 1, c = a + seg + 1, d = c + 1;
            idx.push(a, b, c, b, d, c);
        }
        const g = new THREE.BufferGeometry();
        g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
        g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
        g.setIndex(idx);
        g.computeVertexNormals();
        return g;
    }
    // Rechteck mit runden Ecken als Shape (Mitte im Ursprung)
    function rundRect(w, h, r = 0.02) {
        r = Math.min(r, w / 2 - 1e-4, h / 2 - 1e-4);
        const s = new THREE.Shape(), x = -w / 2, y = -h / 2;
        s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r);
        s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
        s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r);
        s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
        return s;
    }
    // Platte aus Umriss (Liste [x, y] oder Shape), Tiefe in z (um 0 zentriert), abgerundete Kante; uv = Umriss-Rahmen (0…1)
    function platte(umriss, tiefe = 0.02, o = {}) {
        const shape = Array.isArray(umriss) ? (() => { const s = new THREE.Shape(); umriss.forEach(([x, y], i) => (i ? s.lineTo(x, y) : s.moveTo(x, y))); return s; })() : umriss;
        const b = o.bevel ?? tiefe * 0.3;
        const g = new THREE.ExtrudeGeometry(shape, { depth: Math.max(0.0001, tiefe - 2 * b), bevelEnabled: b > 0, bevelThickness: b, bevelSize: b, bevelSegments: o.bevelSeg ?? 1, curveSegments: o.kurven ?? 3 });
        g.translate(0, 0, -(tiefe - 2 * b) / 2);
        g.computeBoundingBox();
        const bb = g.boundingBox, p = g.attributes.position, uv = g.attributes.uv;
        const [ua, ub, va, vb] = o.uv || [0, 1, 0, 1];
        for (let i = 0; i < p.count; i++) uv.setXY(i, ua + (ub - ua) * (p.getX(i) - bb.min.x) / ((bb.max.x - bb.min.x) || 1), va + (vb - va) * (p.getY(i) - bb.min.y) / ((bb.max.y - bb.min.y) || 1));
        return g;
    }
    // Rohr entlang einer Linie von Punkten [x, y, z]
    function rohr(punkte, r = 0.01, o = {}) {
        const kurve = new THREE.CatmullRomCurve3(punkte.map(p => new THREE.Vector3(p[0], p[1], p[2])), !!o.geschlossen, 'catmullrom', o.spannung ?? 0.5);
        return new THREE.TubeGeometry(kurve, o.laenge ?? Math.max(6, punkte.length * 6), r, o.rund ?? 6, !!o.geschlossen);
    }
    const kugel = (rx, ry = rx, rz = rx, ws = 14, hs = 10) => { const g = new THREE.SphereGeometry(1, ws, hs); g.scale(rx, ry, rz); return g; };
    const quad = (w, h, d) => new THREE.BoxGeometry(w, h, d);
    const rohrGerade = (r, h, seg = 10, r2 = r) => new THREE.CylinderGeometry(r2, r, h, seg);

    // ======================================================================== Material
    // Kleiderstoffe: weiße Textur (Gewebe, Nähte, Knöpfe als Schatten) × Garnfarbe; gleiche Paare teilen sich ein Material
    const MALER = {};                                          // Art der Textur → (c, W, H) – in 30_texturen.js
    const matCache = new Map();
    const GLANZ = { gewebe: 0.82, strick: 0.95, denim: 0.9, glatt: 0.55, leder: 0.5, wolle: 0.92, steppung: 0.6, seide: 0.38 };
    function tuchMat(kind, farbe, extra) {
        const key = `${kind} ${hex(farbe)}`;
        if (matCache.has(key) && !extra) return matCache.get(key);
        const m = new THREE.MeshStandardMaterial({ map: k.bild(`mode-tex-${kind}`, 512, 512, MALER[kind]), color: anpass(farbe), roughness: GLANZ[kind] ?? 0.8, side: THREE.DoubleSide, ...extra });
        if (!extra) matCache.set(key, m);
        return m;
    }
    const FIX = {};                                            // feste Sondermaterialien (Knöpfe, Metall, Holz, Sohle …)
    const fix = (name, fn) => FIX[name] || (FIX[name] = fn());
    const mKnopfDunkel = () => fix('knopf-dunkel', () => stoff(0x1d1a1a, 0.35, 0.2));
    const mKnopfHell = () => fix('knopf-hell', () => stoff(0xe9e3d2, 0.4, 0.1));
    const mMessing = () => fix('messing', () => stoff(0xc9a24a, 0.28, 1));
    const mChrom = () => fix('chrom', () => stoff(0xdfe2e5, 0.2, 1));
    const mSohle = () => fix('sohle', () => stoff(0x1a1614, 0.7));
    const mHolzBuegel = () => fix('holz-buegel', () => stoff(0xb98a5a, 0.5));
    const mHaut = () => fix('haut-puppe', () => stoff(0xe4ddd1, 0.42));

    // Fertiges Kleidungsstück aus Geometrie-Listen je Material: { tuch: [], knopf: [], messing: [], futter: [], leder: [] … }
    // (jeder Schlüssel = ein Material, je Schlüssel ein Netz). stoffArt: Textur der Stoffteile.
    const NETZ_ART = {
        tuch: (c) => tuchMat(c.kind, c.farbe),
        knopf: (c) => (hell(c.farbe) > 0.55 ? mKnopfDunkel() : mKnopfHell()),
        dunkel: () => mKnopfDunkel(), messing: () => mMessing(), chrom: () => mChrom(), sohle: () => mSohle(), holz: () => mHolzBuegel(),
        futter: (c) => tuchMat('glatt', dunkler(c.farbe, 0.35)),
        leder: (c) => tuchMat('leder', c.farbe),
        innen: (c) => stoff(c.innen ?? 0xf4f1ea, 0.7),
        revers: (c) => tuchMat(c.kind, mische(c.farbe, 0xffffff, 0.1)),
        hell: () => fix('hell', () => stoff(0xf4f1ea, 0.7)),
        draht: () => mChrom(),
        haut: () => mHaut(),
    };
    function baueGruppe(teile, c, o = {}) {
        const g = new THREE.Group();
        for (const [schl, geos] of Object.entries(teile)) {
            if (!geos.length) continue;
            const mat = (NETZ_ART[schl] || NETZ_ART.tuch)(c);
            const m = new THREE.Mesh(vereine(geos), mat);
            m.castShadow = o.schatten !== false; m.receiveShadow = true;
            m.userData.teil = schl;
            g.add(m);
        }
        return g;
    }
    // Ablage für Teile beim Bauen
    const Teile = () => { const t = {}; return { t, add(schl, geo) { (t[schl] = t[schl] || []).push(geo); return geo; } }; };
    // Gruppe nachträglich je Material zusammenfassen (Puppe, Person: wenige Zeichenaufrufe)
    function fasse(wurzel) {
        wurzel.updateMatrixWorld(true);
        const zurueck = new THREE.Matrix4().copy(wurzel.matrixWorld).invert(), m4 = new THREE.Matrix4();
        const sorten = new Map(), weg = [];
        wurzel.traverse(o => {
            if (!o.isMesh || o.isInstancedMesh || o === wurzel || o.userData.nichtFassen) return;
            const geo = (o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone()).applyMatrix4(m4.multiplyMatrices(zurueck, o.matrixWorld));
            const key = `${o.material.uuid} ${+o.castShadow}${+o.receiveShadow}`;
            if (!sorten.has(key)) sorten.set(key, { mt: o.material, w: o.castShadow, f: o.receiveShadow, geos: [] });
            sorten.get(key).geos.push(geo);
            weg.push(o);
        });
        weg.forEach(o => { o.removeFromParent(); o.geometry.dispose(); });
        wurzel.children.slice().forEach(c => { if (c.isGroup && !c.children.length) c.removeFromParent(); });
        sorten.forEach(({ mt, w, f, geos }) => {
            const m = new THREE.Mesh(vereine(geos), mt);
            m.castShadow = w; m.receiveShadow = f;
            wurzel.add(m);
        });
        return wurzel;
    }
    // Gruppe samt Geometrie freigeben (Materialien aus dem Zwischenspeicher bleiben)
    function raeumeAb(g, mitMaterial = false) {
        g.traverse(o => { if (o.geometry) o.geometry.dispose(); if (mitMaterial && o.material && o.userData.eigenMat) o.material.dispose(); });
        g.removeFromParent();
    }
    // Ablageort: Kinder in k.fest (verschmolzen), einzeln in der Szene, oder in eine eigene Gruppe
    function ablegen(g, o = {}) {
        if (o.eltern) o.eltern.add(g);
        else if (o.einzeln) { szene.add(g); g.userData.einzeln = true; g.traverse(n => { n.userData.einzeln = true; }); }
        else fest.add(g);
        return g;
    }
    const lage3 = (g, o = {}) => { g.position.set(o.x || 0, o.y || 0, o.z || 0); g.rotation.set(o.rx || 0, o.ry || 0, o.rz || 0); if (o.s) g.scale.setScalar(o.s); return g; };

    // ======================================================================== Körpermaße (Meter, y nach oben, Gesicht +z)
    // Passen zu mensch() aus raum3d_leute.js: Rumpf = Drehkörper (Radius in x, Tiefe 0,62 davon), Beine bei x = ±0,09, Arme bei x = ±0,22.
    // Alle Kleider werden aus diesen Maßen + Abstand gebaut und sitzen deshalb auf Puppe und Person gleich.
    const TORSO = [[0.84, 0.155], [0.85, 0.155], [0.96, 0.168], [1.07, 0.148], [1.24, 0.172], [1.36, 0.192], [1.42, 0.13], [1.45, 0.058], [1.5, 0.05]];
    const ZF = 0.62;
    function B(y) {                                            // halbe Rumpfbreite in Höhe y
        if (y <= TORSO[0][0]) return TORSO[0][1];
        for (let i = 1; i < TORSO.length; i++) if (y <= TORSO[i][0]) {
            const [ya, ra] = TORSO[i - 1], [yb, rb] = TORSO[i];
            const t = (y - ya) / (yb - ya);
            return ra + (rb - ra) * t;
        }
        return TORSO[TORSO.length - 1][1];
    }
    const lerp = (a, b, t) => a + (b - a) * t;
    const klemme = (v, a, b) => Math.max(a, Math.min(b, v));
    const glatt = (t) => t * t * (3 - 2 * t);
    // Arm (rechts = +x; links spiegeln): Schulter, Ellbogen, Handgelenk
    const ARM = [[0.203, 1.385], [0.226, 1.07], [0.243, 0.80]];
    const armX = (y) => (y >= ARM[1][1] ? lerp(ARM[1][0], ARM[0][0], (y - ARM[1][1]) / (ARM[0][1] - ARM[1][1])) : lerp(ARM[2][0], ARM[1][0], (y - ARM[2][1]) / (ARM[1][1] - ARM[2][1])));
    const BEIN_X = 0.09;
    const NORMALE_HOEHE = 1.70;
    // Bildhöhe (0…1) für Körper-Höhe y – eine Abbildung für alle Kleidertexturen
    const VY = (y) => (y - 0.25) / 1.25;
    const YP = (y) => (1 - VY(y)) * 512;                       // Bildzeile
    // Streifen für Bündchen, Kragen, Gürtel: unterste Bildzeilen (v 0 … 0,04)
    const BAND = { v0: 0.004, v1: 0.036 };
    // plain regions: Ärmel und Beine lesen die linke Bildseite (u 0 … 0,3)
    const ARMUV = { u0: 0.0, u1: 0.3, v0: 0.3, v1: 0.7 };
    const BEINUV = { u0: 0.0, u1: 0.3, v0: 0.06, v1: 0.44 };

    // ======================================================================== Texturen der Stoffe (gemalt, weiß-grau, werden mit der Garnfarbe multipliziert)
    function grund(c, art) {
        c.fillStyle = '#f6f5f2'; c.fillRect(0, 0, 512, 512);
        if (art === 'strick') {                                // Maschen: kleine V in Reihen
            for (let y = 0; y < 512; y += 7) for (let x = ((y / 7) % 2) * 3.5; x < 512; x += 7) {
                c.strokeStyle = 'rgba(40,30,20,.17)'; c.lineWidth = 1.4;
                c.beginPath(); c.moveTo(x, y); c.lineTo(x + 3.5, y + 6); c.lineTo(x + 7, y); c.stroke();
                c.strokeStyle = 'rgba(255,255,255,.35)'; c.beginPath(); c.moveTo(x + 0.8, y + 0.4); c.lineTo(x + 3.5, y + 5); c.stroke();
            }
        } else if (art === 'denim') {                          // Köper: feine Diagonale
            for (let i = -512; i < 512; i += 3) { c.strokeStyle = `rgba(20,30,60,${0.05 + (i & 3) * 0.015})`; c.lineWidth = 1.2; c.beginPath(); c.moveTo(i, 0); c.lineTo(i + 512, 512); c.stroke(); }
            for (let i = 0; i < 2600; i++) { c.fillStyle = `rgba(${i % 2 ? '255,255,255' : '10,20,50'},${0.04 + rnd() * 0.07})`; c.fillRect(rnd() * 512, rnd() * 512, 1 + rnd() * 2, 1 + rnd() * 3); }
        } else if (art === 'wolle') {                          // Tuch: dichte Sprenkel, leichter Fischgrät
            for (let i = 0; i < 6000; i++) { c.fillStyle = `rgba(${i % 2 ? '255,255,255' : '30,25,20'},${0.04 + rnd() * 0.08})`; c.fillRect(rnd() * 512, rnd() * 512, 1 + rnd() * 2, 1 + rnd() * 2); }
            for (let y = 0; y < 512; y += 6) for (let x = 0; x < 512; x += 12) {
                c.strokeStyle = 'rgba(0,0,0,.045)'; c.lineWidth = 1;
                c.beginPath(); c.moveTo(x, y + 6); c.lineTo(x + 6, y); c.lineTo(x + 12, y + 6); c.stroke();
            }
        } else if (art === 'glatt') {                          // Satin / Futter: weicher Schimmer
            const g = c.createLinearGradient(0, 0, 512, 0);
            for (let i = 0; i <= 8; i++) g.addColorStop(i / 8, i % 2 ? 'rgba(255,255,255,.0)' : 'rgba(0,0,0,.05)');
            c.fillStyle = g; c.fillRect(0, 0, 512, 512);
            for (let i = 0; i < 900; i++) { c.fillStyle = `rgba(0,0,0,${rnd() * 0.04})`; c.fillRect(rnd() * 512, rnd() * 512, 1, 6 + rnd() * 20); }
        } else if (art === 'leder') {                          // Narben
            for (let i = 0; i < 5200; i++) { c.fillStyle = `rgba(${i % 3 ? '0,0,0' : '255,255,255'},${0.03 + rnd() * 0.07})`; c.beginPath(); c.arc(rnd() * 512, rnd() * 512, 0.7 + rnd() * 1.6, 0, 7); c.fill(); }
        } else {                                               // Webstoff: feine Kreuzfäden
            for (let i = 0; i < 512; i += 3) {
                c.fillStyle = 'rgba(0,0,0,.035)'; c.fillRect(i, 0, 1, 512); c.fillRect(0, i, 512, 1);
            }
            for (let i = 0; i < 2500; i++) { c.fillStyle = `rgba(${i % 2 ? '255,255,255' : '0,0,0'},${0.03 + rnd() * 0.05})`; c.fillRect(rnd() * 512, rnd() * 512, 1 + rnd() * 2, 1); }
        }
    }
    // Bündchen / Kragenband: untere Streifen (v 0 … 0,04)
    function bandRippe(c) {
        for (let x = 0; x < 512; x += 6) { c.fillStyle = 'rgba(0,0,0,.14)'; c.fillRect(x, 490, 2.4, 22); c.fillStyle = 'rgba(255,255,255,.3)'; c.fillRect(x + 3, 490, 1.6, 22); }
    }
    const knopfPunkt = (c, x, y, r = 3.3) => {
        c.fillStyle = 'rgba(0,0,0,.5)'; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill();
        c.fillStyle = 'rgba(255,255,255,.55)'; c.beginPath(); c.arc(x - r * 0.25, y - r * 0.25, r * 0.4, 0, 7); c.fill();
    };
    const naht = (c, x1, y1, x2, y2, a = 0.22, w = 1.2, strich = 0) => {
        c.strokeStyle = `rgba(0,0,0,${a})`; c.lineWidth = w; c.setLineDash(strich ? [strich, strich] : []);
        c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y2); c.stroke(); c.setLineDash([]);
    };
    const schatten = (c, x, y, w, h, a = 0.08) => { const g = c.createLinearGradient(x, y, x, y + h); g.addColorStop(0, `rgba(0,0,0,${a})`); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(x, y, w, h); };

    function hosenDetails(c) {
            for (let x = 0; x < 512; x += 12) { c.fillStyle = 'rgba(40,40,50,.05)'; c.fillRect(x, 0, 2, 512); }
            c.fillStyle = 'rgba(0,0,0,.2)'; c.fillRect(0, 488, 512, 24); naht(c, 0, 491, 512, 491, 0.3, 1.2); naht(c, 0, 509, 512, 509, 0.3, 1.2);
            naht(c, 256, YP(1.04), 256, YP(0.89), 0.3, 1.4); c.strokeStyle = 'rgba(0,0,0,.25)'; c.lineWidth = 1.3; c.beginPath(); c.moveTo(256, YP(0.9)); c.quadraticCurveTo(262, YP(0.86), 268, YP(0.9)); c.stroke();
            for (const s of [-1, 1]) {
                c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(256 + s * 60, YP(1.03)); c.quadraticCurveTo(256 + s * 78, YP(0.96), 256 + s * 76, YP(0.88)); c.stroke();
                naht(c, 256 + s * 30, YP(1.03), 256 + s * 28, YP(0.9), 0.16, 1.2);
            }
    }
    Object.assign(MALER, {
        gewebe: (c) => { grund(c, 'gewebe'); },
        glatt: (c) => { grund(c, 'glatt'); },
        leder: (c) => { grund(c, 'leder'); },
        strick: (c) => { grund(c, 'strick'); bandRippe(c); },
        pulli: (c) => {
            grund(c, 'strick'); bandRippe(c);
            // Bündchen am Saum (y 0,86 … 0,93) und Zopfmuster vorn
            for (let x = 0; x < 512; x += 6) { c.fillStyle = 'rgba(0,0,0,.13)'; c.fillRect(x, YP(0.935), 2.4, YP(0.86) - YP(0.935)); c.fillStyle = 'rgba(255,255,255,.28)'; c.fillRect(x + 3, YP(0.935), 1.6, YP(0.86) - YP(0.935)); }
            naht(c, 0, YP(0.935), 512, YP(0.935), 0.25, 1.6);
            for (const dx of [-26, 0, 26]) for (let y = YP(1.38); y < YP(0.96); y += 14) {
                const x = 256 + dx;
                c.strokeStyle = 'rgba(0,0,0,.22)'; c.lineWidth = 3.4; c.beginPath(); c.moveTo(x - 5, y + 14); c.quadraticCurveTo(x, y + 7, x + 5, y); c.stroke();
                c.strokeStyle = 'rgba(255,255,255,.42)'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(x - 5, y + 13); c.quadraticCurveTo(x, y + 6, x + 5, y - 1); c.stroke();
            }
            for (const dx of [-13, 13]) naht(c, 256 + dx, YP(1.38), 256 + dx, YP(0.96), 0.25, 2);
        },
        bluse: (c) => {
            grund(c, 'gewebe');
            for (let x = 0; x < 512; x += 5) { c.fillStyle = 'rgba(0,0,0,.045)'; c.fillRect(x, 490, 2, 22); }
            naht(c, 250, YP(1.40), 250, YP(0.84), 0.26, 1.2); naht(c, 262, YP(1.40), 262, YP(0.84), 0.26, 1.2);   // Knopfleiste
            for (let y = 1.37; y > 0.9; y -= 0.07) knopfPunkt(c, 256, YP(y), 3.4);
            for (const s of [-1, 1]) {                                                                           // Brustabnäher, Passe
                c.fillStyle = 'rgba(0,0,0,.05)'; c.beginPath(); c.moveTo(256 + s * 52, YP(1.2)); c.lineTo(256 + s * 74, YP(1.0)); c.lineTo(256 + s * 66, YP(1.28)); c.fill();
                naht(c, 256 + s * 110, YP(1.40), 256 + s * 100, YP(1.0), 0.07, 1.2);
            }
            naht(c, 150, YP(1.33), 362, YP(1.33), 0.14, 1);
            schatten(c, 0, YP(0.95), 512, 40, 0.05);
        },
        hemd: (c) => {
            grund(c, 'gewebe');
            for (let x = 0; x < 512; x += 14) { c.fillStyle = 'rgba(60,70,110,.07)'; c.fillRect(x, 0, 1.6, 512); }      // feine Streifen
            for (let x = 0; x < 512; x += 5) { c.fillStyle = 'rgba(0,0,0,.05)'; c.fillRect(x, 490, 2, 22); }
            naht(c, 246, YP(1.41), 246, YP(0.84), 0.28, 1.2); naht(c, 266, YP(1.41), 266, YP(0.84), 0.28, 1.2);         // Leiste
            for (let y = 1.37; y > 0.88; y -= 0.08) knopfPunkt(c, 256, YP(y), 3.4);
            const px = 332, py = YP(1.26);                                                                                // Brusttasche links
            c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(px, py); c.lineTo(px + 44, py); c.lineTo(px + 44, py + 38); c.lineTo(px + 22, py + 48); c.lineTo(px, py + 38); c.closePath(); c.stroke();
            c.fillStyle = 'rgba(0,0,0,.04)'; c.fill();
            naht(c, px, py + 10, px + 44, py + 10, 0.2, 1);
            naht(c, 140, YP(1.35), 372, YP(1.35), 0.16, 1);                                                               // Passe
            schatten(c, 0, YP(0.9), 512, 36, 0.06);
        },
        kleid: (c) => {
            grund(c, 'glatt'); for (let i = 0; i < 512; i += 4) { c.fillStyle = 'rgba(0,0,0,.025)'; c.fillRect(i, 0, 1, 512); }
            // Gürtelband (untere Streifen): dunkler
            c.fillStyle = 'rgba(0,0,0,.42)'; c.fillRect(0, 488, 512, 24);
            naht(c, 0, 490, 512, 490, 0.3, 1.2); naht(c, 0, 510, 512, 510, 0.3, 1.2);
            // Falten im Rock: weiche senkrechte Schatten, passend zur Geometrie (16 Falten)
            for (let i = 0; i < 16; i++) { const x = (i + 0.5) / 16 * 512; const g = c.createLinearGradient(x - 10, 0, x + 10, 0); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(0.5, 'rgba(0,0,0,.09)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(x - 10, YP(1.06), 20, YP(0.4) - YP(1.06)); }
            c.fillStyle = 'rgba(0,0,0,.4)'; c.fillRect(0, YP(1.095), 512, YP(1.045) - YP(1.095));                           // Gürtelband
            naht(c, 0, YP(1.07), 512, YP(1.07), 0.3, 1.4);                                                                // Taillennaht
            for (const s of [-1, 1]) { c.fillStyle = 'rgba(0,0,0,.06)'; c.beginPath(); c.moveTo(256 + s * 36, YP(1.3)); c.lineTo(256 + s * 52, YP(1.1)); c.lineTo(256 + s * 56, YP(1.3)); c.fill(); }
            naht(c, 256, YP(1.40), 256, YP(1.1), 0.12, 1);
            for (let y = 1.34; y > 1.12; y -= 0.055) knopfPunkt(c, 256, YP(y), 2.8);
            // Saum
            naht(c, 0, YP(0.43), 512, YP(0.43), 0.18, 1, 4); naht(c, 0, YP(0.61), 512, YP(0.61), 0.18, 1, 4);
        },
        rock: (c) => {
            grund(c, 'gewebe');
            c.fillStyle = 'rgba(0,0,0,.28)'; c.fillRect(0, 488, 512, 24); naht(c, 0, 490, 512, 490, 0.3, 1.2); naht(c, 0, 510, 512, 510, 0.3, 1.2);
            for (let i = 0; i < 16; i++) { const x = (i + 0.5) / 16 * 512; naht(c, x, YP(1.07), x, YP(0.44), 0.17, 1.3); const g = c.createLinearGradient(x - 14, 0, x + 14, 0); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(0.5, 'rgba(0,0,0,.08)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(x - 14, YP(1.07), 28, YP(0.44) - YP(1.07)); }
            naht(c, 0, YP(0.47), 512, YP(0.47), 0.16, 1, 4); naht(c, 0, YP(0.64), 512, YP(0.64), 0.16, 1, 4);
        },
        hose: (c) => { grund(c, 'gewebe'); hosenDetails(c); },
        anzughose: (c) => { grund(c, 'wolle'); for (let x = 0; x < 512; x += 11) { c.fillStyle = 'rgba(255,255,255,.1)'; c.fillRect(x, 0, 1.4, 512); } hosenDetails(c); },
        jeans: (c) => {
            grund(c, 'denim');
            // Abwaschungen
            for (let i = 0; i < 60; i++) { const x = rnd() * 512, y = YP(0.7) + rnd() * 120; c.fillStyle = `rgba(255,255,255,${0.04 + rnd() * 0.07})`; c.beginPath(); c.ellipse(x, y, 4 + rnd() * 14, 14 + rnd() * 30, 0, 0, 7); c.fill(); }
            c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(0, 488, 512, 24);
            naht(c, 0, 491, 512, 491, 0.55, 1.4, 5); naht(c, 0, 509, 512, 509, 0.55, 1.4, 5);
            const orange = (a) => `rgba(120,70,10,${a})`;
            for (const s of [-1, 1]) {                                                                                    // vordere Taschenöffnung, Münztasche
                c.strokeStyle = orange(0.55); c.lineWidth = 1.5; c.setLineDash([4, 3]);
                c.beginPath(); c.moveTo(256 + s * 66, YP(1.035)); c.bezierCurveTo(256 + s * 90, YP(0.99), 256 + s * 84, YP(0.93), 256 + s * 56, YP(0.9)); c.stroke(); c.setLineDash([]);
                c.fillStyle = 'rgba(0,0,0,.07)'; c.fill();
                c.strokeStyle = orange(0.45); c.setLineDash([3, 3]); c.strokeRect(256 + s * 48 - (s > 0 ? 0 : 22), YP(1.0), 22, 18); c.setLineDash([]);
                // hintere Taschen nahe der Naht (u ≈ 0,07 / 0,93)
                const bx = s > 0 ? 512 - 66 : 24; c.strokeStyle = orange(0.6); c.lineWidth = 1.4; c.setLineDash([4, 3]);
                c.beginPath(); c.moveTo(bx, YP(1.02)); c.lineTo(bx + 44, YP(1.02)); c.lineTo(bx + 44, YP(0.93)); c.lineTo(bx + 22, YP(0.89)); c.lineTo(bx, YP(0.93)); c.closePath(); c.stroke(); c.setLineDash([]);
                c.beginPath(); c.moveTo(bx + 6, YP(0.99)); c.quadraticCurveTo(bx + 22, YP(0.94), bx + 38, YP(0.99)); c.stroke();
            }
            naht(c, 256, YP(1.04), 256, YP(0.89), 0.4, 1.5);
            c.fillStyle = 'rgba(190,120,50,.85)'; [[256 - 66, YP(1.03)], [256 + 66, YP(1.03)]].forEach(([x, y]) => { c.beginPath(); c.arc(x, y, 2.6, 0, 7); c.fill(); });
        },
        sakko: (c) => {
            grund(c, 'wolle');
            for (let x = 0; x < 512; x += 11) { c.fillStyle = 'rgba(255,255,255,.1)'; c.fillRect(x, 0, 1.4, 512); }        // Nadelstreifen
            c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(0, 488, 512, 24);
            naht(c, 256, YP(1.08), 256, YP(0.74), 0.25, 1.4);
            for (const s of [-1, 1]) {
                const px = 256 + s * 108;
                c.strokeStyle = 'rgba(0,0,0,.42)'; c.lineWidth = 2.2; c.beginPath(); c.moveTo(px - 24, YP(0.935)); c.lineTo(px + 24, YP(0.935) + (s > 0 ? -2 : 2)); c.stroke();    // Leistentaschen
                schatten(c, px - 26, YP(0.935), 52, 14, 0.12);
                naht(c, 256 + s * 150, YP(1.3), 256 + s * 150, YP(0.78), 0.12, 1.2);
            }
            c.strokeStyle = 'rgba(0,0,0,.4)'; c.lineWidth = 2; c.beginPath(); c.moveTo(256 + 84, YP(1.235)); c.lineTo(256 + 124, YP(1.245)); c.stroke();            // Brusttasche
            for (const y of [1.06, 0.96]) knopfPunkt(c, 256, YP(y), 4.4);
            naht(c, 0, YP(0.77), 512, YP(0.77), 0.2, 1.2, 3);
        },
        mantel: (c) => {
            grund(c, 'wolle');
            c.fillStyle = 'rgba(0,0,0,.1)'; c.fillRect(0, 488, 512, 24);
            naht(c, 256, YP(1.06), 256, YP(0.32), 0.25, 1.4);
            for (const s of [-1, 1]) {
                for (const y of [1.14, 0.96, 0.78]) knopfPunkt(c, 256 + s * 36, YP(y), 5.2);
                // schräge Taschenklappen
                c.strokeStyle = 'rgba(0,0,0,.4)'; c.lineWidth = 2; c.beginPath(); c.moveTo(256 + s * 96, YP(0.78)); c.lineTo(256 + s * 150, YP(0.83)); c.stroke();
                schatten(c, 256 + s * 96 - (s < 0 ? 54 : 0), YP(0.78), 54, 14, 0.1);
                naht(c, 256 + s * 120, YP(1.3), 256 + s * 150, YP(0.35), 0.1, 1.4);
            }
            naht(c, 0, 20, 0, 480, 0.2, 2); naht(c, 511, 20, 511, 480, 0.2, 2);
            naht(c, 0, YP(0.36), 512, YP(0.36), 0.18, 1.4, 3);
        },
        jacke: (c) => {
            grund(c, 'glatt'); for (let y = 0; y < 512; y += 3) { c.fillStyle = 'rgba(0,0,0,.03)'; c.fillRect(0, y, 512, 1); }
            for (let y = 0.86; y < 1.42; y += 0.09) naht(c, 0, YP(y), 512, YP(y), 0.3, 1.8);                              // Steppnähte (passen zu den Wülsten)
            for (const x of [-1, 0, 1]) naht(c, 256 + x * 2, YP(1.5), 256 + x * 2, YP(0.8), x ? 0.1 : 0.55, x ? 1 : 3);   // Reißverschluss
            for (const s of [-1, 1]) naht(c, 256 + s * 100, YP(0.96), 256 + s * 80, YP(0.86), 0.5, 2);                      // Taschen
            c.fillStyle = 'rgba(0,0,0,.2)'; c.fillRect(0, 488, 512, 24);
            for (let x = 0; x < 512; x += 6) { c.fillStyle = 'rgba(0,0,0,.1)'; c.fillRect(x, 490, 2.4, 22); }
        },
    });

    // ======================================================================== Kleidungsstücke im Körperraum (getragen)
    // Jeder Bau-Aufruf füllt Teile (tuch, knopf, messing, innen …) in Körperkoordinaten: Füße bei y = 0, Gesicht +z.
    // c: { farbe, kurz, voll (Knöpfe, Beschläge), dicke(y) (Dicke der äußersten Schicht), innen (Farbe darunter), bein(y) (Beinradius), seg }
    const tab = (t) => (y) => {                                // Stückweise lineare Tabelle [[y, wert], …]
        if (y <= t[0][0]) return t[0][1];
        for (let i = 1; i < t.length; i++) if (y <= t[i][0]) return lerp(t[i - 1][1], t[i][1], (y - t[i - 1][0]) / (t[i][0] - t[i - 1][0]));
        return t[t.length - 1][1];
    };
    let GROBF = 1;                                              // >1: gröbere Ringabstände (Kleiderreihen)
    const reihenY = (y0, y1, f, step = 0.04) => {
        const n = Math.max(2, Math.round((y1 - y0) / (step * GROBF))), r = [];
        for (let i = 0; i <= n; i++) { const y = lerp(y0, y1, i / n); r.push(f(y, i / n)); }
        return r;
    };
    // Rumpfring bei Höhe y mit Abstand off; zf: Tiefenfaktor
    const rumpf = (y, off, extra = {}) => { const r = (B(y) + off) * (extra.b || 1); return { y, rx: r, rz: r * ZF * (extra.zf || 1), ...extra.row }; };
    // Hals-Abschluss oben auf einer Rumpfhülle: Rundhals
    const halsReihen = (off, rHals = 0.062) => [
        { y: 1.44, rx: B(1.44) + off, rz: (B(1.44) + off) * ZF }, { y: 1.46, rx: rHals + 0.018, rz: (rHals + 0.018) * 0.95 }, { y: 1.48, rx: rHals + 0.004, rz: rHals * 0.95 }];
    // Ärmel von Handgelenk (y0) bis Schulter: Ringe mit Rundkappe oben; s = +1 rechts (x > 0)
    function aermelReihen(s, y0, rHand, rSchulter, o = {}) {
        const rows = reihenY(y0, 1.335, (y, t) => {
            const r = lerp(rHand, rSchulter, glatt(clamp01(t * 1.15)));
            const kn = o.puff ? 1 + o.puff * Math.sin(PI * t) : 1;
            return { y, rx: r * kn, rz: r * 0.96 * kn, cx: s * armX(y) };
        }, 0.07);
        const top = rows[rows.length - 1];
        [[1.343, 0.9], [1.352, 0.7], [1.36, 0.45], [1.365, 0.2], [1.367, 0.02]].forEach(([y, f]) => rows.push({ y, rx: top.rx * f, rz: top.rz * f, cx: s * (armX(1.335) - (1 - f) * 0.035) }));
        return rows;
    }
    const clamp01 = (v) => klemme(v, 0, 1);
    // Fläche, die dem Rumpf folgt (Revers, Schalenden, Krawatte): fn(t, s) → { x, y, o } (o = Abstand zur Außenfläche)
    function haut(nT, nS, fn, schicht, o = {}) {
        const pos = [], uv = [], idx = [];
        const [u0, u1, v0, v1] = o.uv || [0.8, 0.98, 0.5, 0.9];
        for (let j = 0; j <= nT; j++) for (let i = 0; i <= nS; i++) {
            const p = fn(j / nT, i / nS);
            const L = typeof schicht === 'function' ? schicht(p.y) : schicht;
            const rx = B(p.y) + L, zz = rx * ZF * (o.zf || 1) * Math.sqrt(Math.max(0, 1 - (p.x / rx) ** 2));
            pos.push(p.x, p.y, zz + p.o);
            uv.push(lerp(u0, u1, i / nS), lerp(v0, v1, j / nT));
        }
        for (let j = 0; j < nT; j++) for (let i = 0; i < nS; i++) {
            const a = j * (nS + 1) + i, b = a + 1, c = a + nS + 1, d = c + 1;
            if (o.flip) idx.push(a, b, c, b, d, c); else idx.push(a, c, b, b, c, d);
        }
        const g = new THREE.BufferGeometry();
        g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
        g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
        g.setIndex(idx); g.computeVertexNormals();
        return g;
    }
    const knopf = (x, y, z, r = 0.0085) => setze(kugel(r, r, r * 0.55, 8, 6), x, y, z);
    // Knopf auf der Außenfläche bei (x, y); schicht = Dicke der Hülle, zf wie dort
    const zAuf = (x, y, schicht, zf = 1) => { const rx = B(y) + schicht; return rx * ZF * zf * Math.sqrt(Math.max(0, 1 - (x / rx) ** 2)); };
    function guertelSchlaufen(T, y, off, n = 6, h = 0.05) {
        const rx = B(y) + off;
        for (let i = 0; i < n; i++) {
            const phi = (i - (n - 1) / 2) * 0.62 + (i % 2 ? 0.05 : -0.05);
            if (Math.abs(phi) < 0.25 && n > 5) continue;
            const g = quad(0.013, h, 0.007);
            T.add('tuch', setze(g, rx * Math.sin(phi), y, rx * ZF * Math.cos(phi) + 0.002, 0, phi, 0));
        }
    }

    const BAU = {};
    // ------------------------------------------------------------------ Pullover
    BAU.pulli = (T, c) => {
        const off = tab([[0.86, 0.026], [0.96, 0.03], [1.07, 0.026], [1.24, 0.032], [1.36, 0.026], [1.42, 0.02]]);
        const rows = reihenY(0.86, 1.42, (y) => rumpf(y, off(y)), 0.04);
        rows.push(...halsReihen(0.02));
        if (!c.verdeckt) T.add('tuch', huelle(rows, c.seg, { v0: VY(0.86), v1: VY(1.48) }));
        T.add('tuch', huelle([{ y: 1.44, rx: 0.088, rz: 0.088 }, { y: 1.465, rx: 0.074, rz: 0.072 }, { y: 1.49, rx: 0.07, rz: 0.069 }, { y: 1.5, rx: 0.075, rz: 0.073 }].map(r => ({ ...r })), 18, { v0: BAND.v0, v1: BAND.v1, u1: 0.3 }));
        if (!c.verdeckt) for (const s of [-1, 1]) {
            T.add('tuch', huelle(aermelReihen(s, 0.84, 0.054, 0.066, { puff: 0.04 }), c.seg, ARMUV));
            T.add('tuch', huelle([0.79, 0.805, 0.835, 0.86].map((y, i) => ({ y, rx: 0.051 + i * 0.002, rz: 0.05 + i * 0.002, cx: s * armX(y) })), 14, { v0: BAND.v0, v1: BAND.v1, u1: 0.35 }));
        }
    };
    // ------------------------------------------------------------------ Bluse, Hemd
    function hemdArt(T, c, o) {
        const off = o.off;
        const y0 = o.saum;
        const rows = reihenY(y0, 1.42, (y) => rumpf(y, off(y)), 0.04);
        rows.push(...halsReihen(0.02, 0.06));
        if (!c.verdeckt) T.add('tuch', huelle(rows, c.seg, { v0: VY(y0), v1: VY(1.48) }));
        // Stehkragen + Kragenblätter
        T.add('tuch', huelle([{ y: 1.435, rx: 0.088, rz: 0.086 }, { y: 1.455, rx: 0.075, rz: 0.073 }, { y: 1.49, rx: 0.073, rz: 0.071 }, { y: 1.505, rx: 0.075, rz: 0.073 }], 18, { v0: BAND.v0, v1: BAND.v1, u1: 0.3 }));
        if (!(c.kragenR >= 0.108)) for (const s of [-1, 1]) {      // Kragenblätter (unter hohen Jacken- und Mantelkragen unsichtbar): liegen schräg um den Hals
            const phi = s * 0.62, R = 0.074;
            const blatt = platte([[-0.032 * o.kr, 0.022], [0.032 * o.kr, 0.022], [0.03 * o.kr, -0.012], [s * 0.012 * o.kr + 0.0, -0.062 * o.kr], [-0.034 * o.kr, -0.012]], 0.004, { bevel: 0.0012, uv: [0.82, 0.96, 0.5, 0.7] });
            T.add('tuch', setze(blatt, R * Math.sin(phi), 1.482, R * Math.cos(phi), -0.28, phi, 0));
        }
        if (!c.verdeckt) for (const s of [-1, 1]) {
            const kurz = c.kurz;
            T.add('tuch', huelle(aermelReihen(s, kurz ? 1.14 : 0.83, kurz ? 0.066 : 0.047 + o.puff, 0.066, { puff: o.puff * 0.7 }), c.seg, ARMUV));
            if (!kurz) {
                T.add('tuch', huelle([0.79, 0.805, 0.835, 0.87].map((y, i) => ({ y, rx: 0.052 + o.puff, rz: 0.05 + o.puff, cx: s * armX(y) })), 14, { v0: BAND.v0, v1: BAND.v1, u1: 0.35 }));
                if (c.voll) T.add('knopf', knopf(s * (armX(0.83) + 0.056), 0.835, 0.012, 0.0065));
            } else T.add('tuch', huelle([1.13, 1.145, 1.17].map((y, i) => ({ y, rx: 0.071 - i * 0.001, rz: 0.069, cx: s * armX(y) })), 14, { v0: BAND.v0, v1: BAND.v1, u1: 0.35 }));
        }
        if (c.voll && !c.verdeckt) {
            const L = (y) => off(y);
            o.knoepfe.forEach(y => T.add('knopf', knopf(0, y, zAuf(0, y, L(y)) + 0.003)));
        }
    }
    BAU.bluse = (T, c) => hemdArt(T, c, {
        off: tab([[0.84, 0.040], [0.96, 0.034], [1.07, 0.026], [1.24, 0.031], [1.36, 0.027], [1.42, 0.02]]), saum: 0.84, kr: 0.85, puff: 0.012,
        knoepfe: [1.38, 1.3, 1.22, 1.14, 1.06, 0.98, 0.9],
    });
    BAU.hemd = (T, c) => hemdArt(T, c, {
        off: tab([[0.78, 0.030], [0.96, 0.027], [1.07, 0.022], [1.24, 0.028], [1.36, 0.024], [1.42, 0.02]]), saum: 0.78, kr: 1.05, puff: 0.004, hinten: true,
        knoepfe: [1.38, 1.3, 1.22, 1.14, 1.06, 0.98, 0.9, 0.82],
    });
    // ------------------------------------------------------------------ Kleid
    function rockProfil(y, yTaille, hem, hemR, rTaille) {      // Radius und Tiefenfaktor des Rockteils
        const s = clamp01((yTaille - y) / (yTaille - hem));
        return { r: lerp(rTaille, hemR, Math.pow(s, 1.08)), zf: lerp(ZF, 0.94, glatt(s)) / ZF, s };
    }
    BAU.kleid = (T, c) => {
        const hem = c.kurz ? 0.62 : 0.40, hemR = (c.kurz ? 0.285 : 0.36) * (c.mantelDa ? 0.7 : 1);
        const rT = B(1.07) + 0.016;
        const unten = reihenY(hem, 1.065, (y) => {
            const p = rockProfil(y, 1.065, hem, hemR, rT);
            return { y, rx: p.r, rz: p.r * ZF * p.zf, amp: 0.05 * p.s * (c.kurz ? 0.8 : 1), freq: 16 };
        }, 0.05);
        const oben = reihenY(1.075, 1.42, (y) => rumpf(y, 0.016 + 0.004 * Math.sin((y - 1.075) / 0.35 * PI)), 0.04);
        const rows = c.verdeckt ? [...unten, { y: 1.07, rx: rT, rz: rT * ZF }] : [...unten, ...oben, ...halsReihen(0.016, 0.07)];
        T.add('tuch', huelle(rows, c.seg + 6, { v0: VY(hem), v1: VY(c.verdeckt ? 1.07 : 1.48) }));
        if (c.verdeckt) return;
        if (c.voll) T.add('tuch', huelle([1.045, 1.06, 1.085, 1.1].map((y, i) => ({ y, rx: rT + 0.01 - (i % 3 ? 0 : 0.003), rz: (rT + 0.01) * ZF })), c.seg, { v0: BAND.v0, v1: BAND.v1 }));
        T.add('tuch', huelle([{ y: 1.44, rx: 0.088, rz: 0.088 }, { y: 1.465, rx: 0.074, rz: 0.072 }, { y: 1.49, rx: 0.07, rz: 0.069 }], 18, { v0: BAND.v0, v1: BAND.v1, u1: 0.3 }));
        for (const s of [-1, 1]) T.add('tuch', huelle(aermelReihen(s, 1.17, 0.066, 0.068, { puff: 0.05 }), c.seg, ARMUV));
        if (c.voll) for (let y = 1.35; y > 1.12; y -= 0.06) T.add('knopf', knopf(0, y, zAuf(0, y, 0.018) + 0.003, 0.007));
    };
    // ------------------------------------------------------------------ Rock
    BAU.rock = (T, c) => {
        const hem = c.kurz ? 0.62 : 0.46, hemR = (c.kurz ? 0.27 : 0.33) * (c.mantelDa ? 0.72 : 1);
        const rT = B(1.07) + 0.016;
        const rows = reihenY(hem, 1.07, (y) => {
            const p = rockProfil(y, 1.07, hem, hemR, rT);
            return { y, rx: p.r, rz: p.r * ZF * p.zf, amp: 0.055 * p.s, freq: 16 };
        }, 0.05);
        T.add('tuch', huelle(rows, c.seg + 6, { v0: VY(hem), v1: VY(1.07) }));
        T.add('tuch', huelle([1.055, 1.07, 1.1, 1.115].map((y, i) => ({ y, rx: rT + 0.008, rz: (rT + 0.008) * ZF })), c.seg, { v0: BAND.v0, v1: BAND.v1 }));
        if (c.voll) { T.add('knopf', knopf(0.0, 1.09, (rT + 0.008) * ZF + 0.003, 0.009)); guertelSchlaufen(T, 1.085, 0.02, 6, 0.045); }
    };
    // ------------------------------------------------------------------ Hose, Jeans
    function hoseArt(T, c, o) {
        const K = o.key || 'tuch';
        const hip = reihenY(0.86, 1.045, (y) => rumpf(y, 0.016), 0.04);
        T.add(K, huelle(hip, c.seg, { v0: VY(0.86), v1: VY(1.045) }));
        T.add(K, huelle([1.04, 1.055, 1.085, 1.1].map(y => ({ y, rx: B(y) + 0.02, rz: (B(y) + 0.02) * ZF })), c.seg, { v0: BAND.v0, v1: BAND.v1 }));
        for (const s of [-1, 1]) {
            const rows = reihenY(0.07, 0.9, (y, t) => {
                const r = lerp(o.rUnten, o.rOben, Math.pow(t, 0.8));
                return { y, rx: r, rz: r * 0.98, cx: s * BEIN_X * lerp(1.0, 1.0, t) };
            }, 0.1);
            T.add(K, huelle(rows, 16, BEINUV));
            T.add(K, huelle([0.065, 0.075, 0.1, 0.12].map((y, i) => ({ y, rx: o.rUnten + (i < 2 ? -0.004 : 0.001), rz: (o.rUnten + (i < 2 ? -0.004 : 0.001)) * 0.98, cx: s * BEIN_X })), 14, { v0: BAND.v0, v1: BAND.v1, u1: 0.4 }));
        }
        if (c.voll) {
            guertelSchlaufen(T, 1.07, 0.02, 7, 0.05);
            T.add('knopf', knopf(0, 1.073, (B(1.073) + 0.02) * ZF + 0.003, 0.009));
            T.add('messing', setze(quad(0.005, 0.022, 0.003), 0, 0.99, zAuf(0, 0.99, 0.016) + 0.002));
            if (o.nieten) for (const s of [-1, 1]) T.add('messing', setze(rohrGerade(0.0045, 0.003, 8), s * 0.075, 1.035, zAuf(s * 0.075, 1.035, 0.016) + 0.002, PI / 2 - 0.15, 0, 0));
        }
    }
    BAU.hose = (T, c) => hoseArt(T, c, { rUnten: 0.087, rOben: 0.096, nieten: false });
    BAU.jeans = (T, c) => hoseArt(T, c, { rUnten: 0.084, rOben: 0.094, nieten: true });
    // ------------------------------------------------------------------ Revers (Sakko, Mantel)
    function revers(T, c, o) {                                 // zwei Revers mit Kragen und Einsatz (Hemd/Futter)
        for (const s of [-1, 1]) {
            const g = haut(10, 3, (t, u) => {
                const y = lerp(o.y0, o.y1, t);
                const xin = lerp(o.xin0, o.xin1, t);
                const w = o.w1 + (o.w0 - o.w1) * Math.pow(1 - t, 0.8) + o.spitze * Math.sin(PI * clamp01(t * 1.15)) * (1 - t * 0.4);
                const xe = xin + w * (1 - (t > 0.12 && t < 0.34 ? 0.34 * Math.sin((t - 0.12) / 0.22 * PI) : 0));
                return { x: s * lerp(xin, xe, u), y, o: 0.008 + 0.006 * Math.sin(u * PI) * (1 - t * 0.5) };
            }, o.schicht, { uv: [0.78, 0.98, 0.52, 0.88], flip: s < 0 });
            T.add('revers', g);
        }
        if (c.innen !== false) {                                // Einsatz zwischen den Revers
            const ein = haut(8, 4, (t, u) => ({ x: lerp(-1, 1, u) * lerp(o.xin0, 0.003, t), y: lerp(o.y0, o.y1, t), o: 0.002 }), o.schicht, { uv: [0.8, 0.9, 0.5, 0.6] });
            T.add('innen', ein);
        }
        // Kragen: nur im Nacken, flach umgelegt, nach vorn auslaufend (vorn offen)
        const kr = o.kr, nth = 16, ns = 2, kp = [], ku = [], ki = [];
        for (let j = 0; j <= nth; j++) for (let i = 0; i <= ns; i++) {
            const th = (j / nth * 2 - 1) * 2.0, sv = i / ns, br = kr.w * Math.pow(Math.cos(th / 2.0 * PI / 2), 0.8);
            const R = kr.r0 + sv * br;
            kp.push(R * Math.sin(th), kr.y - sv * 0.012 + (1 - Math.cos(th / 2)) * 0.0, -R * Math.cos(th)); ku.push(0.8 + sv * 0.1, 0.5 + j / nth * 0.2);
        }
        for (let j = 0; j < nth; j++) for (let i = 0; i < ns; i++) { const a = j * (ns + 1) + i, b = a + 1, c2 = a + ns + 1, d = c2 + 1; ki.push(a, b, c2, b, d, c2); }
        const kg = new THREE.BufferGeometry();
        kg.setAttribute('position', new THREE.Float32BufferAttribute(kp, 3)); kg.setAttribute('uv', new THREE.Float32BufferAttribute(ku, 2)); kg.setIndex(ki); kg.computeVertexNormals();
        T.add('revers', kg);
    }
    // ------------------------------------------------------------------ Sakko
    BAU.sakko = (T, c) => {
        const off = tab([[0.74, 0.058], [0.84, 0.046], [0.96, 0.037], [1.07, 0.034], [1.24, 0.04], [1.36, 0.034], [1.42, 0.03]]);
        const rows = reihenY(0.74, 1.42, (y) => rumpf(y, off(y)), 0.04);
        rows.push({ y: 1.445, rx: B(1.445) + 0.03, rz: (B(1.445) + 0.03) * ZF }, { y: 1.463, rx: 0.07, rz: 0.069 });
        T.add('tuch', huelle(rows, c.seg + 4, { v0: VY(0.74), v1: VY(1.465) }));
        if (!c.mantelDa) revers(T, c, {
            kr: { r0: 0.08, w: 0.026, y: 1.45 },
            y0: 1.415, y1: 1.075, xin0: 0.05, xin1: 0.006, w0: 0.1, w1: 0.03, spitze: 0.016, schicht: 0.034,
            kragen: [{ y: 1.43, rx: 0.1, rz: 0.098 }, { y: 1.47, rx: 0.088, rz: 0.086 }, { y: 1.49, rx: 0.098, rz: 0.096 }, { y: 1.484, rx: 0.114, rz: 0.112 }, { y: 1.46, rx: 0.12, rz: 0.118 }],
        });
        for (const s of [-1, 1]) {
            T.add('tuch', huelle(aermelReihen(s, 0.80, 0.059, 0.07, { puff: 0.02 }), c.seg, ARMUV));
            T.add('tuch', huelle([0.79, 0.81, 0.85, 0.86].map((y, i) => ({ y, rx: 0.06 + (i > 2 ? 0.002 : 0), rz: 0.058, cx: s * armX(y) })), 14, { v0: BAND.v0, v1: BAND.v1, u1: 0.35 }));
            if (c.voll) for (let i = 0; i < 3; i++) T.add('knopf', knopf(s * (armX(0.84 + i * 0.022) + 0.06), 0.84 + i * 0.022, 0.012, 0.0055));
        }
        if (c.voll && !c.mantelDa) {
            [1.06, 0.96].forEach(y => T.add('knopf', knopf(0, y, zAuf(0, y, off(y)) + 0.004, 0.0105)));
            // Leistentaschen: schmaler Wulst mit Klappe
            for (const s of [-1, 1]) T.add('tuch', setze(platte(rundRect(0.13, 0.036, 0.004), 0.007, { bevel: 0.002 }), s * 0.1, 0.915, zAuf(s * 0.1, 0.915, 0.046) + 0.004, 0.0, s * 0.49, 0));
            T.add('tuch', setze(platte(rundRect(0.075, 0.012, 0.002), 0.006, { bevel: 0.0015 }), 0.1, 1.235, zAuf(0.1, 1.235, 0.044) + 0.003, 0, 0.45, 0));
        }
    };
    // ------------------------------------------------------------------ Mantel
    function mantelZ(x, y, hem, hemR, rOb) { const p = rockProfil(y, 0.96, hem, hemR, rOb); return p.r * ZF * p.zf * Math.sqrt(Math.max(0, 1 - (x / p.r) ** 2)); }
    BAU.mantel = (T, c) => {
        const hem = c.kurz ? 0.52 : 0.30, hemR = c.kurz ? 0.265 : 0.31;
        const off = tab([[0.96, 0.068], [1.07, 0.066], [1.24, 0.068], [1.36, 0.058], [1.42, 0.044]]);
        const rOb = B(0.96) + 0.068;
        const unten = reihenY(hem, 0.955, (y) => {
            const p = rockProfil(y, 0.96, hem, hemR, rOb);
            return { y, rx: p.r, rz: p.r * ZF * p.zf, amp: 0.022 * p.s, freq: 12 };
        }, 0.05);
        const oben = reihenY(0.96, 1.42, (y) => rumpf(y, off(y)), 0.04);
        const rows = [...unten, ...oben, { y: 1.445, rx: B(1.445) + 0.045, rz: (B(1.445) + 0.045) * ZF }, { y: 1.47, rx: 0.098, rz: 0.096 }];
        T.add('tuch', huelle(rows, c.seg + 6, { v0: VY(hem), v1: VY(1.47) }));
        revers(T, c, {
            kr: { r0: 0.092, w: 0.04, y: 1.458 },
            y0: 1.42, y1: 1.08, xin0: 0.055, xin1: 0.008, w0: 0.115, w1: 0.04, spitze: 0.024, schicht: 0.066,
            kragen: [{ y: 1.43, rx: 0.115, rz: 0.113 }, { y: 1.46, rx: 0.1, rz: 0.098 }, { y: 1.495, rx: 0.108, rz: 0.106 }, { y: 1.49, rx: 0.128, rz: 0.126 }, { y: 1.462, rx: 0.135, rz: 0.133 }],
        });
        for (const s of [-1, 1]) {
            T.add('tuch', huelle(aermelReihen(s, 0.795, 0.07, 0.082, { puff: 0.02 }), c.seg, ARMUV));
            T.add('tuch', huelle([0.785, 0.80, 0.85, 0.87].map((y, i) => ({ y, rx: 0.076 + (i > 2 ? 0.006 : 0), rz: 0.073 + (i > 2 ? 0.006 : 0), cx: s * armX(y) })), 14, { v0: BAND.v0, v1: BAND.v1, u1: 0.35 }));
        }
        if (c.voll) {
            for (const s of [-1, 1]) {
                [1.14, 0.96, 0.78].forEach(y => T.add('knopf', knopf(s * 0.043, y, (y < 0.96 ? mantelZ(s * 0.043, y, hem, hemR, rOb) : zAuf(s * 0.043, y, off(y))) + 0.004, 0.0125)));
                T.add('tuch', setze(platte(rundRect(0.115, 0.04, 0.005), 0.008, { bevel: 0.0025 }), s * 0.125, 0.8, mantelZ(s * 0.125, 0.8, hem, hemR, rOb) + 0.005, 0.12, s * 0.5, 0));
            }
        }
    };
    // ------------------------------------------------------------------ Jacke (gesteppt)
    BAU.jacke = (T, c) => {
        const off = tab([[0.8, 0.05], [0.9, 0.062], [1.07, 0.06], [1.24, 0.064], [1.36, 0.056], [1.42, 0.04]]);
        const rows = reihenY(0.82, 1.42, (y) => {
            const w = 1 + 0.035 * Math.cos((y - 0.86) / 0.09 * TAU);
            const r = rumpf(y, off(y)); r.rx *= w; r.rz *= w; return r;
        }, 0.0225);
        rows.push({ y: 1.445, rx: B(1.445) + 0.05, rz: (B(1.445) + 0.05) * ZF }, { y: 1.47, rx: 0.1, rz: 0.098 });
        T.add('tuch', huelle(rows, c.seg + 4, { v0: VY(0.82), v1: VY(1.47) }));
        T.add('futter', huelle([0.78, 0.8, 0.83, 0.855].map((y, i) => ({ y, rx: B(y) + 0.046 - (i > 1 ? 0 : 0.004), rz: (B(y) + 0.046) * ZF })), c.seg, { v0: BAND.v0, v1: BAND.v1 }));
        T.add('futter', huelle([{ y: 1.43, rx: 0.108, rz: 0.106 }, { y: 1.46, rx: 0.094, rz: 0.093 }, { y: 1.485, rx: 0.098, rz: 0.097 }, { y: 1.502, rx: 0.1, rz: 0.099 }, { y: 1.508, rx: 0.088, rz: 0.087 }], 20, { v0: BAND.v0, v1: BAND.v1, u1: 0.5 }));
        for (const s of [-1, 1]) {
            T.add('tuch', huelle(aermelReihen(s, 0.84, 0.072, 0.082, { puff: 0.06 }).map((r, i) => ({ ...r, rx: r.rx * (1 + 0.04 * Math.cos(i * 1.7)), rz: r.rz * (1 + 0.04 * Math.cos(i * 1.7)) })), c.seg, ARMUV));
            T.add('futter', huelle([0.79, 0.805, 0.835, 0.865].map((y, i) => ({ y, rx: 0.058 + i * 0.002, rz: 0.057 + i * 0.002, cx: s * armX(y) })), 14, { v0: BAND.v0, v1: BAND.v1, u1: 0.35 }));
        }
        if (c.voll) {
            T.add('messing', setze(quad(0.007, 0.66, 0.006), 0, 1.12, zAuf(0, 1.12, 0.06) + 0.004));
            T.add('messing', setze(quad(0.014, 0.028, 0.006), 0.006, 1.405, zAuf(0, 1.405, 0.05) + 0.012, 0, 0, 0.1));
            for (const s of [-1, 1]) T.add('futter', setze(platte(rundRect(0.12, 0.02, 0.006), 0.008, { bevel: 0.003 }), s * 0.1, 0.95, zAuf(s * 0.1, 0.95, 0.07) + 0.005, 0, s * 0.42, 0));
        }
    };
    // ------------------------------------------------------------------ Anzug = Sakko + Hose
    BAU.anzug = (T, c) => { BAU.sakko(T, c); hoseArt(T, c, { rUnten: 0.087, rOben: 0.096, key: 'tuchB' }); };

    // Welche Teile eine Art im Körperraum braucht (Verankerung für den Bügel, Vorbild-Textur)
    const INFO = {
        pulli: { kind: 'pulli', anker: 1.40, typ: 'schulter' }, bluse: { kind: 'bluse', anker: 1.40, typ: 'schulter' }, hemd: { kind: 'hemd', anker: 1.40, typ: 'schulter' },
        kleid: { kind: 'kleid', anker: 1.40, typ: 'schulter' }, rock: { kind: 'rock', anker: 1.09, typ: 'klemme' }, hose: { kind: 'hose', anker: 1.09, typ: 'klemme' },
        jeans: { kind: 'jeans', anker: 1.09, typ: 'klemme' }, sakko: { kind: 'sakko', anker: 1.40, typ: 'schulter' }, mantel: { kind: 'mantel', anker: 1.40, typ: 'schulter' },
        jacke: { kind: 'jacke', anker: 1.40, typ: 'schulter' }, anzug: { kind: 'sakko', anker: 1.40, typ: 'schulter' },
    };
    const SCHICHT = { pulli: 0.03, bluse: 0.034, hemd: 0.028, kleid: 0.02, sakko: 0.04, mantel: 0.06, jacke: 0.066, rock: 0.02, hose: 0.02, jeans: 0.02, anzug: 0.04 };

    // ======================================================================== Zubehör: Schuhe, Schal, Krawatte, Gürtel, Mütze, Handschuhe, Tasche, Socken
    Object.assign(MALER, {
        krawatte: (c) => {
            grund(c, 'glatt');
            for (let i = -512; i < 512; i += 90) { c.fillStyle = 'rgba(0,0,0,.13)'; c.beginPath(); c.moveTo(i, 512); c.lineTo(i + 28, 512); c.lineTo(i + 28 + 512, 0); c.lineTo(i + 512, 0); c.fill(); }
        },
        schuh: (c) => {                                         // Lederschuh: u = rund um, v = Ferse → Spitze; oben (u = 0,25) Schnürung
            grund(c, 'leder');
            const g = c.createLinearGradient(0, 0, 512, 0); g.addColorStop(0.25, 'rgba(255,255,255,.28)'); g.addColorStop(0, 'rgba(0,0,0,.18)'); g.addColorStop(0.5, 'rgba(0,0,0,.18)'); g.addColorStop(0.75, 'rgba(0,0,0,.28)'); g.addColorStop(1, 'rgba(0,0,0,.18)');
            c.fillStyle = g; c.fillRect(0, 0, 512, 512);
            const x0 = 128;                                                                           // Mitte oben
            for (let v = 0.34; v < 0.66; v += 0.045) {                                                // Schnürsenkel
                const y = (1 - v) * 512;
                c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 3; c.beginPath(); c.moveTo(x0 - 16, y); c.lineTo(x0 + 16, y - 10); c.moveTo(x0 + 16, y); c.lineTo(x0 - 16, y - 10); c.stroke();
                c.fillStyle = 'rgba(0,0,0,.45)'; [-18, 18].forEach(d => { c.beginPath(); c.arc(x0 + d, y - 5, 2.2, 0, 7); c.fill(); });
            }
            c.fillStyle = 'rgba(0,0,0,.7)'; c.beginPath(); c.ellipse(x0, 512 * (1 - 0.18), 34, 44, 0, 0, 7); c.fill();                  // Einstieg
            c.strokeStyle = 'rgba(255,255,255,.3)'; c.lineWidth = 3; c.beginPath(); c.ellipse(x0, 512 * (1 - 0.18), 38, 49, 0, 0, 7); c.stroke();
            naht(c, x0 - 14, 512 * (1 - 0.7), x0 - 14, 512 * (1 - 0.3), 0.4, 2); naht(c, x0 + 14, 512 * (1 - 0.7), x0 + 14, 512 * (1 - 0.3), 0.4, 2);
            c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 2; c.beginPath(); c.moveTo(x0 - 70, 512 * (1 - 0.82)); c.quadraticCurveTo(x0, 512 * (1 - 0.78), x0 + 70, 512 * (1 - 0.82)); c.stroke();   // Kappe
            naht(c, 0, 512 * 0.48, 512, 512 * 0.48, 0, 0);
            for (const u of [0, 0.5, 1]) naht(c, u * 512, 0, u * 512, 512, 0.35, 2, 4);              // Rahmennaht an der Sohle
        },
        pump: (c) => {
            grund(c, 'leder');
            const g = c.createLinearGradient(0, 0, 512, 0); g.addColorStop(0.25, 'rgba(255,255,255,.35)'); g.addColorStop(0, 'rgba(0,0,0,.16)'); g.addColorStop(0.5, 'rgba(0,0,0,.2)'); g.addColorStop(0.75, 'rgba(0,0,0,.3)'); g.addColorStop(1, 'rgba(0,0,0,.16)');
            c.fillStyle = g; c.fillRect(0, 0, 512, 512);
            c.fillStyle = 'rgba(0,0,0,.62)'; c.beginPath(); c.ellipse(128, 512 * (1 - 0.27), 66, 62, 0, 0, 7); c.fill();                // Einstieg: dunkel
            c.strokeStyle = 'rgba(255,255,255,.35)'; c.lineWidth = 3; c.beginPath(); c.ellipse(128, 512 * (1 - 0.27), 70, 66, 0, 0, 7); c.stroke();
        },
    });
    Object.assign(GLANZ, { schuh: 0.4, pump: 0.32, krawatte: 0.4, pulli: 0.95, bluse: 0.6, hemd: 0.7, kleid: 0.55, rock: 0.78, hose: 0.82, anzughose: 0.9, sakko: 0.9, mantel: 0.92, jacke: 0.5 });
    Object.assign(NETZ_ART, {
        schuh: (c) => tuchMat(c.art === 'pumps' ? 'pump' : 'schuh', c.farbe),
        tuchB: (c) => tuchMat('anzughose', c.farbe),
        strick: (c) => tuchMat('strick', c.farbe),
        krawatte: (c) => tuchMat('krawatte', c.farbe),
        lederB: (c) => tuchMat('leder', c.farbe),
    });

    // ---- Schuhe: Längsschnitte (z, Sohle unten, Oberkante, halbe Breite); +z = Spitze
    const SCHUH = {
        pumps: { st: [[-0.078, 0.082, 0.088, 0.004], [-0.07, 0.072, 0.112, 0.024], [-0.05, 0.062, 0.118, 0.03], [-0.02, 0.05, 0.1, 0.032], [0.01, 0.044, 0.088, 0.034], [0.05, 0.032, 0.078, 0.04],
            [0.09, 0.018, 0.062, 0.044], [0.13, 0.01, 0.044, 0.042], [0.162, 0.01, 0.03, 0.03], [0.178, 0.014, 0.024, 0.014], [0.183, 0.018, 0.021, 0.004]], ankle: 0.1 },
        schuhe: { st: [[-0.082, 0.03, 0.036, 0.004], [-0.076, 0.024, 0.07, 0.03], [-0.05, 0.02, 0.082, 0.038], [-0.02, 0.018, 0.08, 0.04], [0.02, 0.016, 0.082, 0.042], [0.06, 0.014, 0.07, 0.046],
            [0.1, 0.012, 0.058, 0.047], [0.14, 0.012, 0.046, 0.043], [0.172, 0.014, 0.034, 0.03], [0.187, 0.016, 0.028, 0.016], [0.192, 0.02, 0.025, 0.004]], ankle: 0.07 },
    };
    SCHUH.stiefel = { st: SCHUH.schuhe.st.map(([z, a, b, w]) => [z, a + 0.012, b + 0.004, w - 0.002]), ankle: 0.08 };
    // Ein Schuh bei (x, z0), Drehung ry. teil: Schlüssel des Hauptmaterials ('schuh' = Leder mit Textur, 'haut' = Puppenfuß)
    function schuhGeo(T, art, x, ry, teil = 'schuh', z0 = 0) {
        const S = SCHUH[art === 'stiefel' ? 'stiefel' : art === 'pumps' ? 'pumps' : 'schuhe'];
        const stationen = S.st.map(([z, b, t, w]) => ({ z, cy: (b + t) / 2, ry: Math.max(0.0015, (t - b) / 2), rx: w }));
        const g = lang(stationen, 14, { v0: 0.02, v1: 0.98 });
        T.add(teil, setze(g, x, 0, z0, 0, ry, 0));
        if (teil === 'haut') return;
        if (art === 'pumps') {                                  // Pfennigabsatz
            const h = setze(rohrGerade(0.0065, 0.074, 10, 0.0115), 0, 0.037, -0.052);
            T.add('schuh', setze(h, x, 0, z0, 0, ry, 0));
            T.add('sohle', setze(lang([{ z: -0.01, cy: 0.034, rx: 0.016, ry: 0.004 }, { z: 0.06, cy: 0.022, rx: 0.04, ry: 0.003 }, { z: 0.13, cy: 0.009, rx: 0.044, ry: 0.003 }, { z: 0.18, cy: 0.013, rx: 0.014, ry: 0.003 }], 10), x, 0, z0, 0, ry, 0));
        } else {
            const L2 = [{ z: -0.085, cy: 0.0125, rx: 0.02, ry: 0.0125 }, { z: -0.07, cy: 0.0125, rx: 0.039, ry: 0.0125 }, { z: 0.0, cy: 0.0125, rx: 0.044, ry: 0.0125 }, { z: 0.1, cy: 0.0125, rx: 0.05, ry: 0.0125 }, { z: 0.17, cy: 0.0125, rx: 0.036, ry: 0.0125 }, { z: 0.193, cy: 0.0125, rx: 0.01, ry: 0.0125 }];
            T.add('sohle', setze(lang(L2, 12), x, art === 'stiefel' ? 0.01 : 0, z0, 0, ry, 0));
            T.add('sohle', setze(quad(0.062, art === 'stiefel' ? 0.04 : 0.024, 0.052), x, art === 'stiefel' ? 0.02 : 0.012, z0 - 0.05, 0, ry, 0));
        }
    }
    function stiefelSchaft(T, x, ry, bein, farbe) {
        const rows = reihenY(0.06, 0.4, (y, t) => { const r = Math.max(0.05, bein(y) + 0.01 + t * 0.003); return { y, rx: r, rz: r, cx: 0, cz: -0.004 }; }, 0.05);
        T.add('schuh', setze(huelle(rows, 16, { u0: 0, u1: 1, v0: 0.5, v1: 0.9 }), x, 0, 0, 0, ry, 0));
        T.add('schuh', setze(huelle([0.4, 0.405, 0.43].map((y, i) => ({ y, rx: rows[rows.length - 1].rx + (i ? 0.008 : 0.002), rz: rows[rows.length - 1].rz + (i ? 0.008 : 0.002), cz: -0.004 })), 16, { v0: 0.5, v1: 0.52 }), x, 0, 0, 0, ry, 0));
        T.add('messing', setze(quad(0.02, 0.026, 0.008), x + Math.sin(ry) * 0.0, 0.3, 0.07, 0, ry, 0));
    }
    BAU.pumps = (T, c) => [-1, 1].forEach(s => schuhGeo(T, 'pumps', s * BEIN_X, s * 0.06));
    BAU.schuhe = (T, c) => [-1, 1].forEach(s => schuhGeo(T, 'schuhe', s * BEIN_X, s * 0.06));
    BAU.stiefel = (T, c) => [-1, 1].forEach(s => { schuhGeo(T, 'stiefel', s * BEIN_X, s * 0.06); stiefelSchaft(T, s * BEIN_X, s * 0.06, c.bein, c.farbe); });

    // ---- Torus aus Ringen (Schal, Wulst): Mitte auf Höhe yc, Hauptradius R, Röhrenradius t (rt in x/z-Richtung)
    function torusRows(yc, R, t, n = 12, zf = 0.94, cz = 0) {
        const rows = [];
        for (let i = 0; i <= n; i++) { const th = -PI / 2 + i / n * TAU; rows.push({ y: yc + t * 0.9 * Math.sin(th), rx: R + t * Math.cos(th), rz: (R + t * Math.cos(th)) * zf, cz, t: 0.35 + 0.3 * i / n }); }
        return rows;
    }
    const kragenR = (c) => c.kragenR || 0.075;
    BAU.schal = (T, c) => {
        const R = Math.max(0.1, kragenR(c) + 0.034);
        T.add('strick', huelle(torusRows(1.425, R, 0.044, 12), 24, { u0: 0.02, u1: 0.3, v0: 0.3, v1: 0.7 }));
        T.add('strick', huelle(torusRows(1.468, R - 0.012, 0.036, 10), 22, { u0: 0.02, u1: 0.3, v0: 0.3, v1: 0.7 }));
        const enden = [[-0.04, 0.5, 0.012, 0.0], [0.04, 0.38, 0.026, 0.4]];
        enden.forEach(([xc, len, o, ph]) => {
            const y1 = 1.4 - len;
            T.add('strick', haut(12, 3, (t, u) => ({ x: xc + lerp(-0.044, 0.044, u) * (1 + 0.1 * t) + 0.008 * Math.sin(t * 3 + ph * 6), y: lerp(1.41, y1, t), o: o + 0.004 * Math.sin(t * 5 + ph) }), (y) => c.dicke(y) + 0.004, { uv: [0.02, 0.28, 0.35, 0.65] }));
            for (let i = 0; i < 7; i++) {                       // Fransen
                const x = xc - 0.039 + i * 0.013;
                T.add('strick', haut(1, 1, (t, u) => ({ x: x + u * 0.008, y: lerp(y1, y1 - 0.045, t), o: o + 0.002 }), (y) => c.dicke(1.2) + 0.004, { uv: [0.02, 0.1, 0.4, 0.5] }));
            }
        });
    };
    BAU.krawatte = (T, c) => {
        if (c.keineKrawatte) return;                                  // unter geschlossener Jacke unsichtbar
        const bis = c.bis ?? 0.97, offen = bis > 0.97;                  // unter geschlossenem Sakko/Mantel nur im V-Ausschnitt sichtbar
        const sch = (y) => (offen ? c.dicke(y) - 0.004 : c.dicke(y) + 0.002);
        const oz = offen ? 0.004 : 0.006;
        T.add('krawatte', setze(kugel(0.019, 0.015, 0.011, 12, 8), 0, 1.413, zAuf(0, 1.413, sch(1.413)) + oz + 0.003));
        const w = tab([[0, 0.018], [0.12, 0.022], [0.5, 0.042], [0.88, 0.066], [0.97, 0.07], [1, 0.0]]);
        const f = (1.40 - bis) / 0.43;
        const vh = (y) => Math.max(0.004, lerp(0.004, 0.05, clamp01((y - 1.077) / 0.33)) * 0.85);
        T.add('krawatte', haut(14, 2, (t, u) => ({ x: (u - 0.5) * 2 * (offen ? Math.min(w(t * f), vh(lerp(1.40, bis, t))) : w(t * f)), y: lerp(1.40, bis, t), o: oz + 0.003 * (1 - Math.abs(u - 0.5) * 2) }), sch, { uv: [0.1, 0.9, 0.2, 0.8] }));
    };
    BAU.guertel = (T, c) => {
        const y = 1.065, r = B(y) + c.dicke(y) + 0.006;
        T.add('lederB', huelle([{ y: y - 0.017, rx: r, rz: r * ZF }, { y: y + 0.017, rx: r, rz: r * ZF }].flatMap(a => [a]), c.seg, { u0: 0, u1: 0.4, v0: 0.3, v1: 0.5 }));
        T.add('lederB', huelle([{ y: y - 0.017, rx: r + 0.003, rz: (r + 0.003) * ZF }, { y: y + 0.017, rx: r + 0.003, rz: (r + 0.003) * ZF }], c.seg, { u0: 0, u1: 0.4, v0: 0.3, v1: 0.5 }));
        const zf = r * ZF;
        T.add('messing', setze(platte(rundRect(0.04, 0.032, 0.004), 0.007, { bevel: 0.002 }), 0, y, zf + 0.006));
        T.add('dunkel', setze(platte(rundRect(0.026, 0.02, 0.003), 0.008, { bevel: 0.002 }), 0, y, zf + 0.007));
    };
    BAU.muetze = (T, c) => {
        const kopfY = 1.585, r0 = 0.122;
        const rows = [[1.607, 1.0], [1.64, 1.03], [1.665, 1.03], [1.69, 0.95], [1.715, 0.78], [1.735, 0.52], [1.748, 0.28], [1.755, 0.06]].map(([y, f]) => ({ y, rx: r0 * f, rz: r0 * f * 1.03, cz: -0.01 }));
        T.add('strick', huelle(rows, 20, { u0: 0.02, u1: 0.3, v0: 0.3, v1: 0.7 }));
        T.add('strick', huelle([1.6, 1.608, 1.645, 1.66].map((y, i) => ({ y, rx: r0 + (i > 1 ? 0.006 : 0.002), rz: (r0 + (i > 1 ? 0.006 : 0.002)) * 1.03, cz: -0.01 })), 22, { v0: BAND.v0, v1: BAND.v1, u1: 0.5 }));
        if (c.pompon !== false) T.add('strick', setze(kugel(0.03, 0.03, 0.03, 10, 8), 0, 1.775, -0.01));
    };
    BAU.handschuhe = (T, c) => [-1, 1].forEach(s => {
        const x = s * 0.243;
        T.add('strick', setze(kugel(0.04, 0.062, 0.03, 12, 9), x, 0.745, 0.005));
        T.add('strick', setze(kugel(0.016, 0.034, 0.014, 8, 6), x - s * 0.036, 0.755, 0.02, 0, 0, s * 0.35));
        T.add('strick', huelle([0.775, 0.79, 0.83, 0.85].map((y, i) => ({ y, rx: 0.052 + i * 0.001, rz: 0.05, cx: s * armX(y) })), 14, { v0: BAND.v0, v1: BAND.v1, u1: 0.35 }));
    });
    BAU.socken = (T, c) => [-1, 1].forEach(s => {
        const rows = reihenY(0.075, 0.32, (y) => ({ y, rx: c.bein(y) + 0.006, rz: c.bein(y) + 0.006, cx: s * BEIN_X }), 0.06);
        T.add('strick', huelle(rows, 14, { u0: 0.02, u1: 0.3, v0: 0.3, v1: 0.7 }));
        T.add('strick', huelle([0.3, 0.31, 0.335, 0.345].map((y, i) => ({ y, rx: c.bein(y) + 0.01, rz: c.bein(y) + 0.01, cx: s * BEIN_X })), 14, { v0: BAND.v0, v1: BAND.v1, u1: 0.45 }));
    });
    // Handtasche: Ursprung = Scheitel des Henkels, hängt nach unten
    function taschenTeile(T, c) {
        const w = 0.3, h = 0.215, d = 0.105;
        T.add('lederB', setze(platte(rundRect(w, h, 0.03), d, { bevel: d * 0.38, uv: [0.1, 0.9, 0.1, 0.9] }), 0, -0.088 - h / 2, 0));
        T.add('lederB', setze(platte(rundRect(w + 0.004, 0.095, 0.022), d * 0.52, { bevel: 0.012, uv: [0.1, 0.9, 0.1, 0.9] }), 0, -0.138, d * 0.2));
        T.add('messing', setze(platte(rundRect(0.034, 0.03, 0.006), 0.01, { bevel: 0.003 }), 0, -0.18, d * 0.42));
        T.add('lederB', rohr([[-0.085, -0.092, 0], [-0.066, -0.035, 0], [0, 0.0, 0], [0.066, -0.035, 0], [0.085, -0.092, 0]], 0.0085, { rund: 6, laenge: 24 }));
        [-1, 1].forEach(s => T.add('messing', setze(rohrGerade(0.011, 0.012, 10), s * 0.085, -0.09, 0, 0, 0, 0)));
        T.add('sohle', setze(platte(rundRect(w * 0.9, 0.012, 0.004), d * 0.9, { bevel: 0.004 }), 0, -0.088 - h + 0.0, 0));
    }
    BAU.tasche = (T, c) => {
        const t = Teile(); taschenTeile(t, c);
        const m = new THREE.Matrix4().compose(new THREE.Vector3(0.262, 0.79, 0.0), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, PI / 2, 0.0)), new THREE.Vector3(1, 1, 1));
        Object.entries(t.t).forEach(([k2, gs]) => gs.forEach(g => T.add(k2, g.applyMatrix4(m))));
    };

    // ======================================================================== Lagen: Bügel, gefaltet, stehend, liegend
    const DEFAULT_LAGE = { kleid: 'buegel', rock: 'buegel', hose: 'buegel', jeans: 'buegel', pulli: 'buegel', bluse: 'buegel', hemd: 'buegel', jacke: 'buegel', mantel: 'buegel', anzug: 'buegel',
        sakko: 'buegel', schal: 'liegend', krawatte: 'liegend', guertel: 'liegend', muetze: 'stehend', handschuhe: 'liegend', pumps: 'stehend', schuhe: 'stehend', stiefel: 'stehend', tasche: 'stehend', socken: 'liegend' };
    const LAGEN = {
        buegel: ['kleid', 'rock', 'hose', 'jeans', 'pulli', 'bluse', 'hemd', 'jacke', 'mantel', 'anzug', 'sakko', 'krawatte', 'tasche'],
        gefaltet: ['kleid', 'rock', 'hose', 'jeans', 'pulli', 'bluse', 'hemd', 'jacke', 'mantel', 'anzug', 'sakko', 'schal'],
        stehend: ['pumps', 'schuhe', 'stiefel', 'tasche', 'muetze'],
        liegend: ['schal', 'krawatte', 'guertel', 'handschuhe', 'socken'],
    };
    const ohneBein = () => 0.072;
    const kontext = (art, farbe, o = {}) => ({
        art, farbe: hex(farbe), kind: (INFO[art] || {}).kind || 'strick', kurz: !!o.kurz, voll: o.voll !== false, seg: o.seg || 22,
        dicke: o.dicke || (() => 0), innen: o.innen, bis: o.krawatteBis, mantelDa: o.mantelDa, verdeckt: o.verdeckt, keineKrawatte: o.keineKrawatte, bein: o.bein || ohneBein, kragenR: o.kragenR,
    });
    // Teile eines Stücks im Körperraum (getragen) – Passform b (Breite), l (Länge) um den Ankerpunkt
    function stueckTeile(art, farbe, o = {}) {
        const c = kontext(art, farbe, o), T = Teile();
        (BAU[art])(T, c);
        if (o.passt) passform(T.t, art, o.passt);
        return { T, c };
    }
    function passform(teile, art, passt) {
        const b = passt === 'klein' ? 0.9 : passt === 'gross' ? 1.2 : 1, l = passt === 'klein' ? 0.9 : passt === 'gross' ? 1.08 : 1;
        const anker = (INFO[art] || {}).anker || 1.4;
        const m = new THREE.Matrix4().makeTranslation(0, anker, 0).multiply(new THREE.Matrix4().makeScale(b, l, b)).multiply(new THREE.Matrix4().makeTranslation(0, -anker, 0));
        Object.values(teile).forEach(gs => gs.forEach(g => g.applyMatrix4(m)));
    }
    function trageGruppe(art, farbe, o = {}) {
        const { T, c } = stueckTeile(art, farbe, o);
        const g = baueGruppe(T.t, c);
        g.userData.art = art;
        return g;
    }

    // ---- Bügel: Haken oben (Ursprung), Vorderseite +z
    function buegelTeile(T, typ, breit = 0.2) {
        if (typ === 'schulter') {
            T.add('holz', platte([[-breit - 0.01, -0.222], [-breit - 0.01, -0.204], [0, -0.148], [breit + 0.01, -0.204], [breit + 0.01, -0.222]], 0.014, { bevel: 0.004 }));
            T.add('holz', setze(rohrGerade(0.007, 0.03, 5), 0, -0.145, 0));
        } else {
            T.add('holz', quad(0.34, 0.02, 0.016).translate(0, -0.135, 0));
            [-0.11, 0.11].forEach(x => T.add('dunkel', quad(0.034, 0.05, 0.07).translate(x, -0.12, 0)));
            T.add('holz', setze(rohrGerade(0.007, 0.03, 5), 0, -0.125, 0));
        }
        T.add('draht', rohr([[0, typ === 'schulter' ? -0.14 : -0.12, 0], [0, -0.085, 0], [0.003, -0.055, 0], [0.018, -0.026, 0], [0.026, -0.005, 0], [0.012, 0.012, 0], [-0.012, 0.01, 0], [-0.02, -0.01, 0]], 0.0022, { rund: 4, laenge: 14 }));
    }
    function buegelMatrix(art, voll = true) {
        const i = INFO[art], m = new THREE.Matrix4();
        if (i.typ === 'schulter') return m.compose(new THREE.Vector3(0, -(i.anker + 0.15), 0), new THREE.Quaternion(), new THREE.Vector3(art === 'kleid' ? 1.0 : 1.04, 1, 0.55));
        return m.compose(new THREE.Vector3(0, -(i.anker + 0.115), 0), new THREE.Quaternion(), new THREE.Vector3(art === 'rock' ? 1 : 0.82, 1, 0.52));
    }
    // Stück am Bügel als Teile-Liste (für Einzelstück und Instanzen)
    function buegelStueck(art, farbe, o = {}) {
        const { T, c } = stueckTeile(art, farbe, { ...o, innen: o.innen ?? 0xe6e1d3, seg: o.seg || (o.voll === false ? 14 : 22) });
        const info = INFO[art];
        const m = buegelMatrix(art);
        const hosenM = new THREE.Matrix4().compose(new THREE.Vector3(0, -(1.09 + 0.115), -0.075), new THREE.Quaternion(), new THREE.Vector3(0.78, 0.75, 0.5));
        Object.entries(T.t).forEach(([key, gs]) => gs.forEach(g => g.applyMatrix4(key === 'tuchB' ? hosenM : m)));
        buegelTeile(T, info.typ, 0.2);
        return { T, c };
    }
    // ---- Einzelteile in anderen Lagen
    function taschenHaengend(T, c) { taschenTeile(T, c); }
    function krawatteFlach(T, c) {                              // flache Krawatte, Ursprung oben (Knoten)
        const umriss = [[-0.016, 0], [0.016, 0], [0.012, -0.05], [0.032, -0.2], [0.046, -0.4], [0, -0.425], [-0.046, -0.4], [-0.032, -0.2], [-0.012, -0.05]];
        T.add('krawatte', platte(umriss, 0.006, { bevel: 0.002, uv: [0.1, 0.9, 0.1, 0.9] }));
        T.add('krawatte', setze(kugel(0.02, 0.026, 0.01, 10, 8), 0, -0.02, 0.003));
    }
    const FALT = { kleid: [0.28, 0.36, 0.05], rock: [0.3, 0.3, 0.055], hose: [0.27, 0.4, 0.075], jeans: [0.28, 0.4, 0.09], pulli: [0.36, 0.32, 0.085], bluse: [0.3, 0.34, 0.045], hemd: [0.3, 0.38, 0.05],
        jacke: [0.42, 0.38, 0.12], sakko: [0.38, 0.36, 0.085], mantel: [0.42, 0.4, 0.13], anzug: [0.38, 0.36, 0.095], schal: [0.22, 0.36, 0.05] };
    // Draufsicht der gefalteten Stücke (oben = hinten): Kragen, Ausschnitt, Taschen, Saumlinien
    function faltMaler(art) {
        return (c) => {
            const kind = { jeans: 'denim', pulli: 'strick', schal: 'strick', jacke: 'glatt', mantel: 'wolle', sakko: 'wolle', anzug: 'wolle', kleid: 'glatt', rock: 'gewebe' }[art] || 'gewebe';
            grund(c, kind);
            const R = 14;                                                   // Rand: Lagen des Stapels
            for (let i = 0; i < 4; i++) naht(c, R - i * 3, 0, R - i * 3, 512, 0.0 + 0.08, 1); 
            c.fillStyle = 'rgba(0,0,0,.14)'; c.fillRect(0, 0, 6, 512); c.fillRect(506, 0, 6, 512); c.fillRect(0, 0, 512, 6); c.fillRect(0, 506, 512, 6);
            for (let i = 0; i < 6; i++) { c.fillStyle = `rgba(0,0,0,${0.08 * (i % 2 + 0.4)})`; c.fillRect(6 + i * 2, 0, 1, 512); c.fillRect(0, 6 + i * 2, 512, 1); c.fillRect(500 - i * 2, 0, 1, 512); c.fillRect(0, 500 - i * 2, 512, 1); }
            const rippe = (x, y, w, h) => { for (let xx = x; xx < x + w; xx += 6) { c.fillStyle = 'rgba(0,0,0,.14)'; c.fillRect(xx, y, 2.4, h); c.fillStyle = 'rgba(255,255,255,.3)'; c.fillRect(xx + 3, y, 1.6, h); } };
            if (art === 'pulli') {
                c.fillStyle = 'rgba(0,0,0,.5)'; c.beginPath(); c.ellipse(256, 66, 74, 46, 0, 0, 7); c.fill();
                c.strokeStyle = 'rgba(255,255,255,.4)'; c.lineWidth = 12; c.beginPath(); c.ellipse(256, 66, 80, 52, 0, 0, 7); c.stroke();
                c.strokeStyle = 'rgba(0,0,0,.28)'; c.lineWidth = 3; c.beginPath(); c.moveTo(60, 180); c.lineTo(140, 40); c.moveTo(452, 180); c.lineTo(372, 40); c.stroke();
                rippe(30, 440, 452, 50);
                naht(c, 256, 130, 256, 430, 0.18, 2);
            } else if (art === 'hemd' || art === 'bluse') {
                c.fillStyle = 'rgba(255,255,255,.7)'; [-1, 1].forEach(s => { c.beginPath(); c.moveTo(256, 24); c.lineTo(256 + s * 96, 26); c.lineTo(256 + s * 60, 112); c.closePath(); c.fill(); naht(c, 256, 24, 256 + s * 60, 112, 0.35, 2); });
                naht(c, 256, 90, 256, 500, 0.3, 2); for (let y = 140; y < 490; y += 62) knopfPunkt(c, 256, y, 6);
                c.strokeStyle = 'rgba(0,0,0,.28)'; c.lineWidth = 2; c.strokeRect(330, 170, 64, 70);
            } else if (art === 'hose' || art === 'jeans') {
                c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(30, 30, 452, 40); naht(c, 30, 52, 482, 52, 0.4, 2, 5);
                knopfPunkt(c, 256, 52, 8); for (const x of [90, 170, 342, 422]) { c.fillStyle = 'rgba(0,0,0,.2)'; c.fillRect(x, 24, 18, 54); }
                naht(c, 256, 70, 256, 280, 0.3, 2); naht(c, 256, 280, 256, 500, 0.12, 2);
            } else if (art === 'sakko' || art === 'anzug' || art === 'jacke' || art === 'mantel') {
                c.fillStyle = 'rgba(0,0,0,.22)'; c.beginPath(); c.moveTo(256, 60); c.lineTo(150, 30); c.lineTo(190, 190); c.lineTo(256, 240); c.lineTo(322, 190); c.lineTo(362, 30); c.closePath(); c.fill();
                naht(c, 256, 240, 256, 500, 0.3, 2); for (const y of [300, 380]) knopfPunkt(c, 256, y, 8);
                c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 2; c.strokeRect(340, 330, 70, 14);
            } else if (art === 'kleid' || art === 'rock') {
                c.fillStyle = 'rgba(0,0,0,.2)'; c.beginPath(); c.ellipse(256, 20, 70, 36, 0, 0, 3.15); c.fill();
                c.fillStyle = 'rgba(0,0,0,.28)'; c.fillRect(0, 250, 512, 26);
                naht(c, 0, 250, 512, 250, 0.25, 2); naht(c, 0, 276, 512, 276, 0.25, 2);
            } else if (art === 'schal') {
                for (let y = 0; y < 512; y += 64) { c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(0, y, 512, 22); }
                for (let x = 20; x < 500; x += 14) naht(c, x, 490, x, 512, 0.3, 3);
            }
        };
    }
    Object.keys(FALT).forEach(a => { MALER['falt-' + a] = faltMaler(a); });
    function faltTeile(T, art, farbe) {
        const [w, d, h] = FALT[art];
        const g = platte(rundRect(w, d, 0.03), h, { bevel: h * 0.34, uv: [0, 1, 0, 1] });
        g.rotateX(-PI / 2); g.translate(0, h / 2, 0);
        T.add('falt', g);
        return h;
    }
    NETZ_ART.falt = (c) => tuchMat('falt-' + c.art, c.farbe);

    function liegendTeile(T, art, c) {
        if (art === 'krawatte') {
            const t = Teile(); krawatteFlach(t, c);
            const m = new THREE.Matrix4().makeRotationX(-PI / 2).premultiply(new THREE.Matrix4().makeTranslation(0, 0.004, 0.2));
            Object.entries(t.t).forEach(([k2, gs]) => gs.forEach(g => T.add(k2, g.applyMatrix4(m))));
        } else if (art === 'schal') {                              // gefaltet mit Fransen
            faltTeile(T, 'schal', c.farbe);
            for (let i = 0; i < 12; i++) T.add('falt', setze(quad(0.006, 0.004, 0.035), -0.1 + i * 0.018, 0.002, 0.2));
        } else if (art === 'guertel') {                           // Gürtel aufgerollt: Spirale aus Bändern, Schnalle außen
            [0.056, 0.063, 0.07, 0.077, 0.084].forEach((r) => T.add('lederB', huelle([{ y: 0, rx: r, rz: r }, { y: 0.036, rx: r, rz: r }], 28, { u0: 0, u1: 0.4, v0: 0.3, v1: 0.5 })));
            T.add('lederB', huelle([{ y: 0.036, rx: 0.084, rz: 0.084 }, { y: 0.036, rx: 0.05, rz: 0.05 }], 28, { u0: 0, u1: 0.4, v0: 0.3, v1: 0.5 }));
            T.add('messing', setze(platte(rundRect(0.045, 0.04, 0.004), 0.008, { bevel: 0.002 }), 0, 0.018, 0.092));
            T.add('dunkel', setze(platte(rundRect(0.028, 0.024, 0.003), 0.009, { bevel: 0.002 }), 0, 0.018, 0.093));
            T.add('lederB', setze(platte(rundRect(0.036, 0.17, 0.006), 0.005, { bevel: 0.0015 }).rotateX(-PI / 2), 0.0, 0.0035, 0.18));
        } else if (art === 'handschuhe') {
            [-1, 1].forEach(s => {
                const t = Teile();
                const palm = platte(rundRect(0.085, 0.1, 0.022), 0.022, { bevel: 0.007, uv: [0.02, 0.28, 0.3, 0.7] });
                t.add('strick', palm.translate(0, 0.05, 0));
                [-0.032, -0.0107, 0.0107, 0.032].forEach((x, i) => t.add('strick', platte(rundRect(0.021, [0.085, 0.098, 0.092, 0.075][i], 0.01), 0.02, { bevel: 0.006, uv: [0.02, 0.28, 0.3, 0.7] }).translate(x, 0.1 + [0.085, 0.098, 0.092, 0.075][i] / 2 - 0.012, 0)));
                t.add('strick', setze(platte(rundRect(0.026, 0.07, 0.012), 0.02, { bevel: 0.006, uv: [0.02, 0.28, 0.3, 0.7] }), s * -0.058, 0.09, 0, 0, 0, s * 0.8));
                t.add('strick', platte(rundRect(0.092, 0.04, 0.008), 0.026, { bevel: 0.009, uv: [0, 0.35, 0.004, 0.036] }).translate(0, -0.012, 0));
                const m = new THREE.Matrix4().makeRotationX(-PI / 2).premultiply(new THREE.Matrix4().compose(new THREE.Vector3(s * 0.065, 0.011, 0.07), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, s * 0.18, 0)), new THREE.Vector3(1, 1, 1)));
                Object.entries(t.t).forEach(([k2, gs]) => gs.forEach(g => T.add(k2, g.applyMatrix4(m))));
            });
        } else if (art === 'socken') {
            [-1, 1].forEach(s => {
                const t = Teile();
                t.add('strick', platte([[-0.04, 0.2], [0.04, 0.2], [0.042, 0.06], [0.1, 0.034], [0.128, 0.0], [0.116, -0.04], [0.04, -0.056], [-0.04, -0.04], [-0.044, 0.06]], 0.022, { bevel: 0.007, uv: [0.02, 0.28, 0.3, 0.7] }));
                t.add('strick', platte(rundRect(0.088, 0.04, 0.01), 0.026, { bevel: 0.009, uv: [0, 0.4, 0.004, 0.036] }).translate(0, 0.19, 0));
                const m = new THREE.Matrix4().makeRotationX(-PI / 2).premultiply(new THREE.Matrix4().compose(new THREE.Vector3(s * 0.07, 0.011, -0.04), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, s * 0.12 + PI, 0)), new THREE.Vector3(1, 1, 1)));
                Object.entries(t.t).forEach(([k2, gs]) => gs.forEach(g => T.add(k2, g.applyMatrix4(m))));
            });
        }
    }

    // ---- öffentlich: ein Stück in einer Lage
    M.ARTEN = ARTEN; M.FARBEN = FARBEN;
    function stueckGruppe(art, farbe, o = {}) {
        if (!BAU[art] && !FALT[art]) throw new Error('Unbekannte Art: ' + art);
        let lage = o.lage || DEFAULT_LAGE[art];
        if (!LAGEN[lage] || !LAGEN[lage].includes(art)) lage = DEFAULT_LAGE[art];
        const c = kontext(art, farbe, { ...o, bein: o.bein || (lage === 'stehend' ? () => 0.05 : undefined) }), T = Teile();
        let hoehe = 0.3;
        if (lage === 'buegel') {
            if (art === 'tasche') { taschenTeile(T, c); hoehe = 0.3; }
            else if (art === 'krawatte') { krawatteFlach(T, c); hoehe = 0.43; }
            else { const r = buegelStueck(art, farbe, o); Object.assign(T.t, r.T.t); hoehe = 0.15 + (art === 'kleid' ? 1.0 : art === 'mantel' ? 1.2 : art === 'rock' ? 0.6 : 0.8); }
        } else if (lage === 'gefaltet') hoehe = faltTeile(T, art, farbe);
        else if (lage === 'stehend') {
            if (art === 'tasche') { taschenTeile(T, c); Object.values(T.t).forEach(gs => gs.forEach(g => g.translate(0, 0.088 + 0.215, 0))); hoehe = 0.3; }
            else if (art === 'muetze') { BAU.muetze(T, c); Object.values(T.t).forEach(gs => gs.forEach(g => g.translate(0, -1.6, 0.01))); hoehe = 0.18; }
            else { (BAU[art])(T, c); Object.values(T.t).forEach(gs => gs.forEach(g => g.scale(1, 1, 1).translate(0, 0, 0))); hoehe = art === 'stiefel' ? 0.43 : 0.12; }
        } else { liegendTeile(T, art, c); hoehe = 0.07; }
        const g = baueGruppe(T.t, c);
        g.userData.h = hoehe; g.userData.art = art; g.userData.lage = lage;
        return g;
    }
    M.stueck = (art, farbe, o = {}) => {
        const g = stueckGruppe(art, farbe, o);
        lage3(g, o);
        return ablegen(g, o);
    };
    // Leerer Holzbügel
    M.kleiderbuegel = (o = {}) => {
        const T = Teile(); buegelTeile(T, o.typ || 'schulter');
        const g = baueGruppe(T.t, { farbe: 0xb98a5a });
        lage3(g, o);
        return ablegen(g, o);
    };
    // Stück „in der Hand“ vor der Kamera (Aufräumen/Einkleiden): an k.kamera hängen, Ebene 1 (nicht im Spiegel), wirft keinen Schatten.
    // Voreinstellung: Aufhängbares am Bügel, Gefaltbares als Stapel. o: { eltern = k.kamera, x = 0,3, y = -0,12, z = -0,75, ry, rx, s = 0,42, lage }
    const IN_HAND = { pulli: 'gefaltet', hemd: 'gefaltet', bluse: 'gefaltet', schal: 'gefaltet' };
    M.handStueck = (art, farbe, o = {}) => {
        const g = stueckGruppe(art, farbe, { ...o, lage: o.lage || IN_HAND[art] });
        const hang = g.userData.lage === 'buegel';
        const s = o.s ?? (hang ? 0.34 : 0.7);
        g.scale.setScalar(s);
        g.position.set(o.x ?? 0.3, o.y ?? (hang ? 0.06 : -0.3), o.z ?? -0.75);
        g.rotation.set(o.rx ?? (hang ? 0 : 0.35), o.ry ?? (hang ? -0.35 : -0.4), 0);
        g.traverse(n => { n.layers.set(1); if (n.isMesh) { n.castShadow = false; n.userData.nichtFassen = true; } });
        (o.eltern || k.kamera).add(g);
        return g;
    };

    // ======================================================================== Anziehen: Plätze (Slots), Schichten, Träger
    const SLOTS = { kleid: ['oben', 'unten'], anzug: ['jacke', 'unten'], rock: ['unten'], hose: ['unten'], jeans: ['unten'], pulli: ['oben'], bluse: ['oben'], hemd: ['oben'], sakko: ['jacke'],
        mantel: ['mantel'], jacke: ['mantel'], schal: ['hals'], krawatte: ['kragen'], guertel: ['taille'], muetze: ['kopf'], handschuhe: ['haende'],
        pumps: ['fuesse'], schuhe: ['fuesse'], stiefel: ['fuesse'], socken: ['socken'], tasche: ['tasche'] };
    const REIHENFOLGE = ['socken', 'fuesse', 'unten', 'oben', 'jacke', 'kragen', 'mantel', 'taille', 'hals', 'kopf', 'haende', 'tasche'];
    const SCHUHARTEN = ['pumps', 'schuhe', 'stiefel'];
    // Liste [{ art, farbe, kurz?, passt? }] → Endzustand: je Platz das letzte Stück gewinnt, Verdrängtes fällt weg
    function normalisiere(liste) {
        const belegt = {};                                                           // Platz → Eintrag
        (liste || []).forEach(it => {
            if (!it || !SLOTS[it.art]) return;
            const e = { art: it.art, farbe: hex(it.farbe), kurz: !!it.kurz, passt: it.passt || null, roh: it };
            SLOTS[it.art].forEach(sl => { if (belegt[sl]) SLOTS[belegt[sl].art].forEach(s2 => { if (belegt[s2] === belegt[sl]) delete belegt[s2]; }); });
            SLOTS[it.art].forEach(sl => { belegt[sl] = e; });
        });
        const aus = [];
        REIHENFOLGE.forEach(sl => { const e = belegt[sl]; if (e && !aus.includes(e)) aus.push(e); });
        return aus;
    }
    // Dicke der äußersten Schicht in Höhe y (für Gürtel, Schal, Krawatte, die obendrauf liegen)
    const rTaille = B(1.07) + 0.016;
    function dickeVon(e, y) {
        switch (e.art) {
            case 'pulli': return y >= 0.86 ? 0.03 : 0;
            case 'bluse': return y >= 0.84 ? 0.034 : 0;
            case 'hemd': return y >= 0.78 ? 0.027 : 0;
            case 'sakko': case 'anzug': return y >= 0.74 ? 0.04 : (e.art === 'anzug' && y > 0.07 && y < 1.1 ? 0.02 : 0);
            case 'jacke': return y >= 0.82 ? 0.066 : 0;
            case 'mantel': { const hem = e.kurz ? 0.52 : 0.30; if (y >= 0.96) return 0.066; if (y < hem) return 0; const p = rockProfil(y, 0.96, hem, e.kurz ? 0.265 : 0.31, B(0.96) + 0.068); return p.r - B(y); }
            case 'kleid': case 'rock': {
                const hem = e.art === 'kleid' ? (e.kurz ? 0.62 : 0.40) : (e.kurz ? 0.62 : 0.46);
                if (y >= 1.07) return e.art === 'kleid' ? 0.018 : 0;
                if (y < hem) return 0;
                const p = rockProfil(y, 1.07, hem, e.kurz ? 0.28 : 0.35, rTaille); return p.r - B(y);
            }
            case 'hose': case 'jeans': return y >= 0.86 && y <= 1.1 ? 0.02 : 0;
        }
        return 0;
    }
    const KRAGEN = { pulli: 0.075, bluse: 0.078, hemd: 0.082, kleid: 0.075, sakko: 0.106, anzug: 0.106, mantel: 0.12, jacke: 0.108 };
    function schichtKontext(items, bein) {
        const dicke = (y) => items.reduce((m, e) => Math.max(m, dickeVon(e, y)), 0);
        const oben = items.find(e => ['pulli', 'bluse', 'hemd'].includes(e.art));
        const jackeE = items.find(e => ['sakko', 'anzug', 'mantel'].includes(e.art));
        return {
            dicke, bein, mantelDa: items.some(e => e.art === 'mantel' || e.art === 'jacke'), jackeDa: items.some(e => e.art === 'jacke'), oberDa: items.some(e => ['jacke', 'mantel', 'sakko', 'anzug'].includes(e.art)), krawatteBis: items.some(e => ['sakko', 'anzug', 'mantel'].includes(e.art)) ? 1.085 : 0.97, kragenR: items.reduce((m, e) => Math.max(m, KRAGEN[e.art] || 0), 0.05),
            innen: oben ? oben.farbe : jackeE ? dunkler(jackeE.farbe, 0.55) : 0xe6e1d3,
            sig: items.map(e => e.art).join(','),
        };
    }
    // Weiche Einblendung eines neuen Stücks (kurzes Überblenden über eigene Material-Kopien)
    function einblenden(gruppe, sofort) {
        if (sofort) return;
        const kopien = [];
        gruppe.traverse(n => {
            if (!n.isMesh) return;
            const orig = n.material, cp = orig.clone();
            cp.transparent = true; cp.opacity = 0; cp.depthWrite = true;
            n.material = cp; kopien.push([n, orig, cp]);
        });
        let t = 0;
        k.bewege((dt) => {
            if (!gruppe.parent) { kopien.forEach(([, , cp]) => cp.dispose()); return false; }
            t += dt;
            const a = Math.min(1, t / 0.38), e = a * a * (3 - 2 * a);
            kopien.forEach(([, , cp]) => { cp.opacity = e; });
            gruppe.scale.setScalar(0.94 + 0.06 * e);
            if (a >= 1) { kopien.forEach(([n, orig, cp]) => { n.material = orig; cp.dispose(); }); gruppe.scale.setScalar(1); k.schattenNeu(); return false; }
        });
    }
    // Träger: verwaltet die Kleidung auf einem Körper. wurzel = Gruppe des Körpers (Kleider), boden = Gruppe auf dem Boden (Schuhe)
    function traeger(koerper, boden, opt) {
        const stand = new Map();                                                      // Schlüssel → { gruppe, sig }
        let letzte = [];
        function setze(liste, sofort = false) {
            const items = normalisiere(liste);
            const ctx = schichtKontext(items, opt.bein);
            const neu = new Map();
            items.forEach(e => {
                const abh = ['schal', 'krawatte', 'guertel'].includes(e.art) ? ctx.sig : (['sakko', 'anzug', 'mantel'].includes(e.art) ? String(ctx.innen) : '');
                neu.set(`${e.art}|${e.farbe}|${e.kurz ? 1 : 0}|${e.passt || ''}`, { e, sig: abh });
            });
            stand.forEach((v, key) => { const n = neu.get(key); if (!n || n.sig !== v.sig) { raeumeAb(v.gruppe); stand.delete(key); } });
            neu.forEach((n, key) => {
                if (stand.has(key)) return;
                const e = n.e;
                const gr = trageGruppe(e.art, e.farbe, { kurz: e.kurz, dicke: ctx.dicke, innen: ctx.innen, bein: opt.bein, kragenR: ctx.kragenR, krawatteBis: ctx.krawatteBis, mantelDa: ctx.mantelDa, verdeckt: ctx.oberDa && ['pulli', 'bluse', 'hemd', 'kleid'].includes(e.art), keineKrawatte: ctx.jackeDa, passt: e.passt });
                (SCHUHARTEN.includes(e.art) ? boden : koerper).add(gr);
                gr.traverse(m => { m.userData.einzeln = true; });
                stand.set(key, { gruppe: gr, sig: n.sig });
                einblenden(gr, sofort);
            });
            letzte = items;
            if (opt.nach) opt.nach(items, ctx);
            k.schattenNeu(); k.fordere();
            return items;
        }
        return { setze, aktuell: () => letzte, freigeben: () => { stand.forEach(v => raeumeAb(v.gruppe)); stand.clear(); } };
    }

    // ======================================================================== Schaufensterpuppe
    const PUPPE_BEIN = tab([[0.1, 0.04], [0.2, 0.05], [0.38, 0.058], [0.5, 0.052], [0.68, 0.07], [0.85, 0.08], [0.95, 0.08]]);
    function puppenKoerper(frau, kopflos) {
        const T = Teile();
        const d = frau ? (y) => -0.012 * Math.exp(-(((y - 1.07) / 0.13) ** 2)) : (y) => 0.004 * glatt(clamp01((y - 1.1) / 0.26));
        const rows = [{ y: 0.79, rx: 0.001, rz: 0.001 }, ...reihenY(0.8, 1.46, (y) => { const r = B(y) + d(y) - 0.002; return { y, rx: r, rz: r * ZF }; }, 0.04), { y: 1.5, rx: 0.049, rz: 0.049 }];
        T.add('haut', huelle(rows, 22));
        T.add('haut', setze(rohrGerade(0.046, 0.1, 14), 0, 1.5, 0));
        if (!kopflos) {
            T.add('haut', setze(kugel(0.097, 0.121, 0.106, 22, 16), 0, 1.6, 0.0));
            T.add('haut', setze(kugel(0.011, 0.024, 0.015, 8, 6), 0, 1.595, 0.098, 0.35, 0, 0));
        } else {
            T.add('haut', setze(rohrGerade(0.052, 0.02, 14), 0, 1.545, 0));
            T.add('messing', setze(rohrGerade(0.055, 0.012, 14), 0, 1.557, 0));
        }
        for (const s of [-1, 1]) {
            const arm = reihenY(0.8, 1.35, (y, t) => ({ y, rx: lerp(0.034, 0.047, t), rz: lerp(0.033, 0.046, t), cx: s * armX(y) }), 0.08);
            T.add('haut', huelle(arm, 12));
            T.add('haut', setze(kugel(0.036, 0.066, 0.026, 10, 8), s * 0.243, 0.745, 0.004));
            T.add('haut', setze(kugel(0.04, 0.04, 0.038, 10, 8), s * 0.19, 1.31, 0));
            const bein = reihenY(0.1, 0.93, (y) => ({ y, rx: PUPPE_BEIN(y), rz: PUPPE_BEIN(y) * 1.02, cx: s * BEIN_X }), 0.07);
            T.add('haut', huelle(bein, 14));
        }
        return T;
    }
    M.puppe = (o = {}) => {
        const frau = o.frau !== false, podest = o.podest || 0, sockelH = o.sockel === false ? 0 : 0.014;
        const g = new THREE.Group();
        g.position.set(o.x || 0, podest + sockelH, o.z || 0); g.rotation.y = o.ry || 0;
        szene.add(g); g.userData.einzeln = true;
        const boden = new THREE.Group(), koerper = new THREE.Group();
        g.add(boden, koerper);
        const tk = puppenKoerper(frau, !!o.kopflos);
        const kg = baueGruppe(tk.t, { farbe: 0 });
        koerper.add(kg);
        if (sockelH) {
            const s = new THREE.Mesh(new THREE.CylinderGeometry(0.27, 0.28, sockelH, 28), stoff(0x24201f, 0.25, 0.3));
            s.position.y = -sockelH / 2; s.receiveShadow = true; s.castShadow = true; s.userData.nichtFassen = true; g.add(s);
        }
        let fuesse = null, fussArt = null;
        function nachAnziehen(items) {
            const schuh = items.find(e => SCHUHARTEN.includes(e.art));
            const art = schuh ? schuh.art : (frau ? 'pumps' : 'schuhe');
            const knoechel = SCHUH[art === 'stiefel' ? 'stiefel' : art === 'pumps' ? 'pumps' : 'schuhe'].ankle;
            koerper.position.y = knoechel - 0.1;
            if (!schuh && fussArt !== art) {
                if (fuesse) raeumeAb(fuesse);
                const T = Teile(); [-1, 1].forEach(s => schuhGeo(T, art, s * BEIN_X, s * 0.06, 'haut'));
                fuesse = baueGruppe(T.t, { farbe: 0 }); boden.add(fuesse); fussArt = art;
            } else if (schuh && fuesse) { raeumeAb(fuesse); fuesse = null; fussArt = null; }
        }
        const tr = traeger(koerper, boden, { bein: PUPPE_BEIN, nach: nachAnziehen });
        g.traverse(n => { n.userData.einzeln = true; });
        const p = {
            g, frau,
            zieheAn: (liste, sofort) => tr.setze(liste, sofort), leer: () => tr.setze([], true), aktuell: tr.aktuell,
            kopfPunkt: new THREE.Vector3(o.x || 0, podest + sockelH + 1.95, o.z || 0),
            quader: k.quader((o.x || 0) - 0.42, podest, (o.z || 0) - 0.42, (o.x || 0) + 0.42, podest + sockelH + 1.82, (o.z || 0) + 0.42),
            x: o.x || 0, z: o.z || 0, ry: o.ry || 0,
        };
        tr.setze(o.kleidung || [], true);
        if (!(o.kleidung && o.kleidung.length)) nachAnziehen([]);
        return p;
    };

    // ======================================================================== Person (Kunde, Kundin, Kind)
    // Körper + Kleidung = EIN Netz mit Eckenfarben (keine Texturen: Falten, Revers, Kragen kommen aus der Form), Kopf = zwei Netze (Gesicht mit Textur, Haar/Hals/Mütze
    // mit Eckenfarben) – insgesamt 3 Zeichenaufrufe. Der Kopf bleibt eine eigene Gruppe und dreht sich (leute(k).schaut). zieheAn baut Körper und Kopfzeug neu.
    function gesichtBild(haut, brauen, frau) {
        return k.bild(`pgesicht-${haut}-${brauen}-${frau}`, 256, 128, (c) => {
            c.fillStyle = haut; c.fillRect(0, 0, 256, 128);
            const x = 64, y = 62;
            c.fillStyle = 'rgba(214,120,110,.28)'; [-19, 19].forEach(d => { c.beginPath(); c.ellipse(x + d, y + 12, 8, 5, 0, 0, 7); c.fill(); });
            [-11, 11].forEach(d => {
                c.fillStyle = '#fff'; c.beginPath(); c.ellipse(x + d, y - 6, 5.5, 3.4, 0, 0, 7); c.fill();
                c.fillStyle = '#3a2a1e'; c.beginPath(); c.arc(x + d, y - 6, 2.6, 0, 7); c.fill();
                c.strokeStyle = brauen; c.lineWidth = frau ? 1.8 : 2.6; c.lineCap = 'round';
                c.beginPath(); c.moveTo(x + d - 6, y - 13); c.quadraticCurveTo(x + d, y - 16, x + d + 6, y - 13); c.stroke();
                if (frau) { c.strokeStyle = '#2a1c14'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(x + d - 5.5, y - 7.5); c.quadraticCurveTo(x + d, y - 11, x + d + 5.5, y - 7.5); c.stroke(); }
            });
            c.strokeStyle = 'rgba(120,70,50,.45)'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(x - 1, y - 2); c.quadraticCurveTo(x - 3.5, y + 7, x + 2, y + 8); c.stroke();
            c.strokeStyle = frau ? '#b84a4a' : '#9a5a4a'; c.lineWidth = frau ? 2.8 : 2; c.beginPath(); c.moveTo(x - 7, y + 17); c.quadraticCurveTo(x, y + 22, x + 7, y + 17); c.stroke();
        });
    }
    // Liste { geo, farbe } → ein Netz mit Eckenfarben (position, normal, color)
    function vereineFarbig(liste) {
        const gs = liste.map(({ geo }) => (geo.index ? geo.toNonIndexed() : geo));
        const n = gs.reduce((sum, g) => sum + g.attributes.position.count, 0);
        const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), col = new Float32Array(n * 3), cc = new THREE.Color();
        let ab = 0;
        gs.forEach((g, i) => {
            if (!g.attributes.normal) g.computeVertexNormals();
            pos.set(g.attributes.position.array, ab * 3); nor.set(g.attributes.normal.array, ab * 3);
            cc.set(liste[i].farbe);
            for (let j = 0; j < g.attributes.position.count; j++) { col[(ab + j) * 3] = cc.r; col[(ab + j) * 3 + 1] = cc.g; col[(ab + j) * 3 + 2] = cc.b; }
            ab += g.attributes.position.count; g.dispose();
        });
        const geo = new THREE.BufferGeometry();
        geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
        return geo;
    }
    const personMat = () => fix('person-farbig', () => new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.78, side: THREE.DoubleSide }));
    // Farbe je Teile-Schlüssel eines Kleidungsstücks (Eckenfarbe)
    function teilFarbe(schl, c) {
        const f = c.farbe;
        switch (schl) {
            case 'tuch': case 'tuchB': case 'strick': case 'krawatte': case 'lederB': case 'schuh': case 'leder': case 'falt': return anpass(f);
            case 'revers': return anpass(mische(f, 0xffffff, 0.1));
            case 'knopf': return hell(f) > 0.55 ? 0x1d1a1a : 0xe9e3d2;
            case 'dunkel': return 0x1d1a1a; case 'messing': return 0xc9a24a; case 'chrom': case 'draht': return 0xdfe2e5; case 'sohle': return 0x1a1614;
            case 'futter': return anpass(dunkler(f, 0.35)); case 'innen': return c.innen ?? 0xf4f1ea; case 'hell': return 0xf4f1ea; case 'holz': return 0xb98a5a;
        }
        return anpass(f);
    }
    M.person = (o = {}) => {
        const haut = o.haut ?? 0xe9bc9c, frau = !!o.frau, kind = !!o.kind, sk = kind ? 0.62 : 1;
        const g = new THREE.Group(); g.position.set(o.x || 0, o.podest || 0, o.z || 0); g.rotation.y = o.ry || 0; g.userData.einzeln = true;
        szene.add(g);
        const kopf = new THREE.Group(); kopf.position.set(0, 1.585, 0); g.add(kopf);
        if (kind) { g.scale.setScalar(sk); kopf.scale.setScalar(1.22); kopf.position.y += 0.02; }
        const mat = personMat();
        const gesicht = new THREE.Mesh((() => { const kg = new THREE.SphereGeometry(0.105, 24, 18); kg.scale(0.93, 1.12, 1); return kg; })(), new THREE.MeshStandardMaterial({ map: gesichtBild(o.hautFarbe || '#e9bc9c', o.brauen || '#4a2c1a', frau), roughness: 0.62 }));
        gesicht.castShadow = true; gesicht.receiveShadow = true; kopf.add(gesicht);
        let koerperNetz = null, kopfNetz = null;
        const haarF = o.haar ?? 0x4a2c1a;
        function kopfBasis() {                                           // Hals, Ohren, Haar
            const L2 = [];
            L2.push({ geo: setze(new THREE.CylinderGeometry(0.045, 0.05, 0.1, 10), 0, -0.11, 0), farbe: haut });
            [-1, 1].forEach(s => L2.push({ geo: setze(new THREE.SphereGeometry(0.022, 8, 6), s * 0.098, -0.005, 0), farbe: haut }));
            if (!o.tuch) {
                const hg = new THREE.SphereGeometry(0.112, 20, 12, 0, PI * 2, 0, PI * 0.52); hg.scale(0.95, 1.1, 1.03);
                L2.push({ geo: setze(hg, 0, 0.012, -0.012, -0.42, 0, 0), farbe: haarF });
                if (frau) { const zo = new THREE.SphereGeometry(0.1, 14, 10); zo.scale(1, 1.25, 0.7); L2.push({ geo: setze(zo, 0, -0.04, -0.07), farbe: haarF }, { geo: setze(new THREE.SphereGeometry(0.05, 10, 8), 0, 0.06, -0.125), farbe: haarF }); }
            } else {
                const tg = new THREE.SphereGeometry(0.118, 20, 14, 0, PI * 2, 0, PI * 0.62); tg.scale(0.98, 1.12, 1.06);
                L2.push({ geo: setze(tg, 0, 0.01, -0.012, -0.32, 0, 0), farbe: o.tuch });
            }
            return L2;
        }
        const standard = { oben: frau ? 0xe8e2d6 : 0xd7d2c8, unten: 0x3d4b5e };
        function baue(liste) {
            const items = normalisiere(liste), ctx = schichtKontext(items, ohneBein);
            const K = [], H = kopfBasis();
            const oberste = ['mantel', 'jacke', 'oben'].map(sl => items.find(e => SLOTS[e.art].includes(sl))).find(Boolean) || items.find(e => e.art === 'kleid');
            const kleid = items.find(e => e.art === 'kleid'), unten = items.find(e => SLOTS[e.art].includes('unten') && e.art !== 'kleid');
            const langarm = items.some(e => ['mantel', 'jacke', 'anzug', 'sakko', 'pulli'].includes(e.art));
            const kurz = items.some(e => (e.art === 'hemd' || e.art === 'bluse') && e.kurz) && !langarm;
            const rumpfF = anpass(oberste ? oberste.farbe : standard.oben);
            const armF = (kurz || kleid) && !langarm ? haut : rumpfF;
            const beinF = unten && unten.art !== 'rock' ? anpass(unten.farbe) : (unten || kleid ? haut : anpass(standard.unten));
            // Körper
            K.push({ geo: huelle([{ y: 0.84, rx: 0.001, rz: 0.001 }, ...reihenY(0.85, 1.46, (y) => ({ y, rx: B(y), rz: B(y) * ZF }), 0.05)], 18), farbe: rumpfF });
            for (const s of [-1, 1]) {
                K.push({ geo: huelle(reihenY(0.8, 1.335, (y, t) => ({ y, rx: lerp(0.04, 0.05, t), rz: lerp(0.04, 0.05, t), cx: s * armX(y) }), 0.13), 10), farbe: armF });
                K.push({ geo: setze(kugel(0.046, 0.046, 0.046, 8, 6), s * 0.243, 0.77, 0), farbe: haut });
                K.push({ geo: huelle(reihenY(0.07, 0.88, () => ({ y: 0, rx: 0.072, rz: 0.072, cx: s * BEIN_X })).map((r, i, a) => ({ ...r, y: lerp(0.07, 0.88, i / (a.length - 1)) })), 10), farbe: beinF });
            }
            const schuh = items.find(e => SCHUHARTEN.includes(e.art));
            if (!schuh) [-1, 1].forEach(s => K.push({ geo: setze(quad(0.1, 0.07, 0.25), s * 0.09, 0.035, 0.04), farbe: 0x1c1c1e }));
            // Kleidung
            items.forEach(e => {
                const { T, c } = stueckTeile(e.art, e.farbe, { kurz: e.kurz, dicke: ctx.dicke, innen: ctx.innen, bein: ohneBein, kragenR: ctx.kragenR, krawatteBis: ctx.krawatteBis, mantelDa: ctx.mantelDa, verdeckt: ctx.oberDa && ['pulli', 'bluse', 'hemd', 'kleid'].includes(e.art), keineKrawatte: ctx.jackeDa, passt: e.passt, seg: 16 });
                Object.entries(T.t).forEach(([schl, gs]) => {
                    const fb = teilFarbe(schl, c);
                    gs.forEach(geo => {
                        if (e.art === 'muetze') { geo.translate(0, -1.585, 0); H.push({ geo, farbe: fb }); } else K.push({ geo, farbe: fb });
                    });
                });
            });
            if (koerperNetz) { koerperNetz.geometry.dispose(); g.remove(koerperNetz); }
            if (kopfNetz) { kopfNetz.geometry.dispose(); kopf.remove(kopfNetz); }
            koerperNetz = new THREE.Mesh(vereineFarbig(K), mat); koerperNetz.castShadow = true; koerperNetz.receiveShadow = true; g.add(koerperNetz);
            kopfNetz = new THREE.Mesh(vereineFarbig(H), mat); kopfNetz.castShadow = true; kopfNetz.receiveShadow = true; kopf.add(kopfNetz);
            return items;
        }
        let letzte = baue(o.kleidung || []);
        const hoehe = (o.podest || 0) + (kind ? 1.64 * sk + 0.02 : 1.585);
        g.traverse(n => { n.userData.einzeln = true; });
        const p = {
            g, kopf, kind, ry: o.ry || 0, x: o.x || 0, z: o.z || 0, y: hoehe,
            zieheAn: (liste) => { letzte = baue(liste); k.schattenNeu(); k.fordere(); return letzte; }, aktuell: () => letzte,
            kopfPunkt: new THREE.Vector3(o.x || 0, hoehe + (kind ? 0.14 : 0.2), o.z || 0),
            quader: k.quader((o.x || 0) - 0.35 * (kind ? 0.7 : 1), o.podest || 0, (o.z || 0) - 0.3, (o.x || 0) + 0.35 * (kind ? 0.7 : 1), (o.podest || 0) + (kind ? 1.2 : 1.82), (o.z || 0) + 0.3),
        };
        return p;
    };

    // ======================================================================== Kleiderreihe (Instanzen), Schneiderpuppe
    // Viele Bügelstücke auf einer Stange: je Art ein Zeichenaufruf für die Kleider (Instanzfarben), einer für alle Bügel.
    const reiheCache = {};
    function reiheGeos(art, kurz) {
        const key = art + (kurz ? 'k' : '');
        if (reiheCache[key]) return reiheCache[key];
        GROBF = 2.0;
        const { T } = buegelStueck(art, 0xffffff, { voll: false, kurz, seg: 9 });
        GROBF = 1;
        const stoffGeos = [...(T.t.tuch || []), ...(T.t.tuchB || []), ...(T.t.innen || []), ...(T.t.futter || [])];
        const bGeos = [...(T.t.holz || []), ...(T.t.draht || []), ...(T.t.dunkel || [])];
        Object.entries(T.t).forEach(([sk, gs]) => { if (!['tuch', 'tuchB', 'innen', 'futter', 'holz', 'draht', 'dunkel'].includes(sk)) gs.forEach(g => g.dispose()); });
        return reiheCache[key] = { stoff: vereine(stoffGeos), buegel: vereine(bGeos), kind: INFO[art].kind };
    }
    M.kleiderreihe = (art, farben, o = {}) => {
        const arts = [].concat(art), cols = [].concat(farben || 'weiss');
        const ring = o.ring, ry0 = o.ry || 0;
        const x1 = o.x1 ?? 0, x2 = o.x2 ?? 1, y = o.y ?? 1.6, z = o.z ?? 0;
        const abst = o.abstand ?? 0.11;
        const laenge = ring ? TAU * ring.r : x2 - x1;
        const n = o.anzahl ?? Math.max(1, Math.floor(laenge / abst));
        const winkel = o.winkel ?? 0.95;
        const gruppen = {}, hanger = [], items = [];
        let ci = Math.floor(rnd() * cols.length);
        const mx = (x1 + x2) / 2, c0 = Math.cos(ry0), s0 = Math.sin(ry0);
        for (let i = 0; i < n; i++) {
            const a = arts[i % arts.length];
            ci = cols.length > 1 ? (ci + 1 + Math.floor(rnd() * (cols.length - 1))) % cols.length : 0;
            const farbe = cols[ci];
            let px, pz, ry;
            if (ring) { const th = i / n * TAU; px = ring.x + Math.sin(th) * ring.r; pz = ring.z + Math.cos(th) * ring.r; ry = th + (i % 2 ? 0.25 : -0.25) + winkel * 0.5 - 0.5; }
            else {
                const lx = lerp(x1, x2, n === 1 ? 0.5 : i / (n - 1)) - mx;
                px = mx + lx * c0; pz = z - lx * s0;
                ry = ry0 + ((o.schau !== false && i === 0) ? 0 : winkel * (1 + (rnd() - 0.5) * 0.25));
            }
            (gruppen[a] = gruppen[a] || []).push({ x: px, y: y + 0.013, z: pz, ry, farbe: anpass(farbe) });
            hanger.push({ x: px, y: y + 0.013, z: pz, ry });
            items.push({ art: a, farbe, x: px, z: pz });
        }
        const hAlle = { holz: null };
        Object.entries(gruppen).forEach(([a, liste]) => {
            const gg = reiheGeos(a, o.kurz);
            k.instanzen(gg.stoff, tuchMat(gg.kind, 0xffffff), liste);
        });
        const hb = reiheGeos(arts[0], o.kurz);
        k.instanzen(hb.buegel, mHolzBuegel(), hanger);
        const px1 = ring ? ring.x - ring.r : Math.min(x1, x2) - 0.12, px2 = ring ? ring.x + ring.r : Math.max(x1, x2) + 0.12;
        const pz1 = ring ? ring.z - ring.r : z - 0.4, pz2 = ring ? ring.z + ring.r : z + 0.4;
        return { n, items, quader: k.quader(Math.min(px1, px2), y - 1.45, Math.min(pz1, pz2) - 0.1, Math.max(px1, px2), y + 0.15, Math.max(pz1, pz2) + 0.1) };
    };

    // ======================================================================== Schneiderpuppe (Büste auf Stativ)
    MALER.leinen = (c) => {
        grund(c, 'gewebe');
        c.fillStyle = 'rgba(210,190,150,.5)'; c.fillRect(0, 0, 512, 512);
        for (let i = 0; i < 512; i += 4) { c.fillStyle = 'rgba(120,100,70,.06)'; c.fillRect(i, 0, 1, 512); c.fillRect(0, i, 512, 1); }
        c.strokeStyle = 'rgba(40,30,20,.55)'; c.lineWidth = 2;
        [256, 256 - 44, 256 + 44].forEach((x, i) => { c.beginPath(); c.setLineDash(i ? [6, 5] : []); c.moveTo(x, YP(1.46)); c.lineTo(x, YP(0.84)); c.stroke(); });
        c.setLineDash([]); c.beginPath(); c.moveTo(0, YP(1.07)); c.lineTo(512, YP(1.07)); c.moveTo(0, YP(1.26)); c.lineTo(512, YP(1.26)); c.moveTo(0, YP(0.93)); c.lineTo(512, YP(0.93)); c.stroke();
        c.fillStyle = '#e0b440'; c.fillRect(0, YP(1.085), 512, YP(1.055) - YP(1.085));
        c.fillStyle = '#222'; c.font = '700 11px Manrope'; for (let x = 6; x < 512; x += 22) c.fillText(String(Math.round(x / 5.12)), x, YP(1.062));
        c.fillRect(0, YP(1.085), 512, 1); c.fillRect(0, YP(1.055), 512, 1);
    };
    M.schneiderpuppe = (o = {}) => {
        const T = Teile();
        const rows = [{ y: 0.84, rx: 0.001, rz: 0.001 }, { y: 0.85, rx: 0.1, rz: 0.075 }, ...reihenY(0.87, 1.44, (y) => { const r = B(y) * 0.97; return { y, rx: r, rz: r * ZF * 0.95 }; }, 0.04), { y: 1.455, rx: 0.056, rz: 0.05 }, { y: 1.47, rx: 0.03, rz: 0.03 }];
        T.add('leinen', huelle(rows, 22, { v0: VY(0.84), v1: VY(1.47) }));
        T.add('messing', setze(rohrGerade(0.04, 0.03, 14, 0.036), 0, 1.485, 0)); T.add('messing', setze(kugel(0.026, 0.02, 0.026, 12, 8), 0, 1.508, 0));
        T.add('messing', setze(rohrGerade(0.07, 0.014, 18), 0, 0.845, 0));
        T.add('chrom', setze(rohrGerade(0.016, 0.78, 10), 0, 0.42, 0));
        T.add('chrom', setze(rohrGerade(0.024, 0.1, 10), 0, 0.44, 0));
        for (let i = 0; i < 3; i++) {
            const th = i / 3 * TAU + 0.5;
            const bein = rohrGerade(0.014, 0.42, 8); setze(bein, Math.sin(th) * 0.17, 0.095, Math.cos(th) * 0.17, Math.cos(th) * 0.55, 0, -Math.sin(th) * 0.55);
            T.add('chrom', bein);
            T.add('dunkel', setze(kugel(0.026, 0.026, 0.026, 8, 6), Math.sin(th) * 0.3, 0.026, Math.cos(th) * 0.3));
        }
        T.add('chrom', setze(rohrGerade(0.03, 0.06, 10), 0, 0.18, 0));
        NETZ_ART.leinen = () => tuchMat('leinen', 0xffffff);
        const g = baueGruppe(T.t, { farbe: 0xffffff });
        g.position.set(o.x || 0, o.y || 0, o.z || 0); g.rotation.y = o.ry || 0;
        const gg = ablegen(g, o);
        return { g: gg, quader: k.quader((o.x || 0) - 0.3, o.y || 0, (o.z || 0) - 0.3, (o.x || 0) + 0.3, (o.y || 0) + 1.55, (o.z || 0) + 0.3) };
    };

    // ======================================================================== Spiegel mit Trugbild
    // Leer: gemaltes, unscharfes Bild des Ladens (warme Flächen, Lichtstreifen). Mit zeige(): in der Nische hinter dem Rahmen steht
    // eine Person in Straßenkleidung, die das anprobierte Stück trägt.
    function spiegelBild(frau) {
        return k.bild(`mode-spiegel-${frau ? 'd' : 'h'}`, 256, 512, (c, w, h) => {
            const g = c.createLinearGradient(0, 0, 0, h);
            g.addColorStop(0, frau ? '#e8d2d2' : '#c9c2b6'); g.addColorStop(0.55, frau ? '#d6b5b8' : '#a99d8a'); g.addColorStop(1, frau ? '#9a7378' : '#6f6455');
            c.fillStyle = g; c.fillRect(0, 0, w, h);
            c.filter = 'blur(10px)';
            const farben = frau ? ['#f4e4e0', '#b0525c', '#e0c0b4', '#8e4a56', '#f7efe6'] : ['#e6dcc8', '#2f3f63', '#8a6a46', '#c9b894', '#1f2a44'];
            for (let i = 0; i < 16; i++) { c.fillStyle = farben[i % farben.length]; c.globalAlpha = 0.5; c.fillRect(rnd() * w - 20, h * 0.1 + rnd() * h * 0.7, 30 + rnd() * 70, 50 + rnd() * 160); }
            c.globalAlpha = 0.55; c.fillStyle = '#fff'; c.fillRect(w * 0.1, 0, 26, h * 0.5);
            c.filter = 'none'; c.globalAlpha = 1;
            const s = c.createLinearGradient(0, 0, w, h);                                  // Glanzstreifen
            s.addColorStop(0.18, 'rgba(255,255,255,0)'); s.addColorStop(0.28, 'rgba(255,255,255,.28)'); s.addColorStop(0.36, 'rgba(255,255,255,0)'); s.addColorStop(0.55, 'rgba(255,255,255,.12)'); s.addColorStop(0.62, 'rgba(255,255,255,0)');
            c.fillStyle = s; c.fillRect(0, 0, w, h);
            c.fillStyle = 'rgba(0,0,0,.22)'; c.fillRect(0, h * 0.86, w, h * 0.14);
        });
    }
    function glanzBild() {
        return k.bild('mode-spiegel-glanz', 128, 256, (c, w, h) => {
            c.clearRect(0, 0, w, h);
            c.fillStyle = 'rgba(190,215,235,.10)'; c.fillRect(0, 0, w, h);
            const s = c.createLinearGradient(0, 0, w, h * 0.7);
            s.addColorStop(0.12, 'rgba(255,255,255,0)'); s.addColorStop(0.24, 'rgba(255,255,255,.30)'); s.addColorStop(0.33, 'rgba(255,255,255,0)');
            s.addColorStop(0.46, 'rgba(255,255,255,.16)'); s.addColorStop(0.52, 'rgba(255,255,255,0)');
            c.fillStyle = s; c.fillRect(0, 0, w, h);
            const v = c.createLinearGradient(0, 0, w, 0); v.addColorStop(0, 'rgba(20,30,40,.28)'); v.addColorStop(0.08, 'rgba(20,30,40,0)'); v.addColorStop(0.92, 'rgba(20,30,40,0)'); v.addColorStop(1, 'rgba(20,30,40,.28)');
            c.fillStyle = v; c.fillRect(0, 0, w, h);
        });
    }
    M.spiegelfigur = (o = {}) => {
        const frau = o.frau !== false, b = o.breite ?? 0.8, hh = o.hoehe ?? 1.9, tiefe = 0.2, wand = !!o.wand;
        const x = o.x || 0, z = o.z || 0, ry = o.ry || 0;
        const holz = stoff(frau ? 0x8a5a3c : 0x3b2a1e, 0.45), messing = mMessing();
        const glas = fix('spiegel-glas', () => stoff(0xaab4ba, 0.12, 0.7));
        const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry;
        const sockel = wand ? 0.0 : 0.06, ra = 0.055, fz = 0.05;
        const add = (geo, mat, px, py, pz) => { const m = new THREE.Mesh(geo, mat); m.position.set(px, py, pz); m.castShadow = true; m.receiveShadow = true; g.add(m); return m; };
        const y0 = sockel, hi = hh - sockel, ow = b - 2 * ra, oh = hi - 2 * ra;
        // Rahmen vorn (Holz), darin Messingleiste
        add(quad(ra, hi, fz), holz, -b / 2 + ra / 2, y0 + hi / 2, -fz / 2);
        add(quad(ra, hi, fz), holz, b / 2 - ra / 2, y0 + hi / 2, -fz / 2);
        add(quad(ow, ra, fz), holz, 0, y0 + hi - ra / 2, -fz / 2);
        add(quad(ow, ra, fz), holz, 0, y0 + ra / 2, -fz / 2);
        add(quad(b + 0.016, 0.016, 0.03), messing, 0, y0 + hi + 0.008, -0.015);
        [-1, 1].forEach(s => add(quad(0.01, oh, 0.014), messing, s * (ow / 2 + 0.005), y0 + ra + oh / 2, 0.0));
        add(quad(ow, 0.01, 0.014), messing, 0, y0 + ra + 0.005, 0.0);
        // Nische: Innenwände aus Spiegelglas, Rückwand mit gemaltem Spiegelbild, Holzmantel außen
        add(quad(0.008, oh, tiefe - fz), glas, -ow / 2 + 0.004, y0 + ra + oh / 2, -fz - (tiefe - fz) / 2);
        add(quad(0.008, oh, tiefe - fz), glas, ow / 2 - 0.004, y0 + ra + oh / 2, -fz - (tiefe - fz) / 2);
        add(quad(ow, 0.008, tiefe - fz), glas, 0, y0 + ra + oh - 0.004, -fz - (tiefe - fz) / 2);
        add(quad(b, hi, 0.012), holz, 0, y0 + hi / 2, -tiefe - 0.006);
        [-1, 1].forEach(s => add(quad(0.014, hi, tiefe - fz), holz, s * (b / 2 - 0.007), y0 + hi / 2, -fz - (tiefe - fz) / 2));
        add(quad(ow, 0.014, tiefe - fz), holz, 0, y0 + hi - 0.007, -fz - (tiefe - fz) / 2);
        const rueck = add(quad(ow, oh, 0.006), new THREE.MeshStandardMaterial({ map: spiegelBild(frau), roughness: 0.2, metalness: 0.1 }), 0, y0 + ra + oh / 2, -tiefe + 0.004);
        rueck.castShadow = false;
        add(quad(ow, 0.02, tiefe - fz), holz, 0, y0 + ra + 0.01, -fz - (tiefe - fz) / 2);
        if (!wand) {                                                                   // Standspiegel: Fußleiste + Streben
            add(quad(b + 0.16, 0.05, 0.5), holz, 0, 0.025, -tiefe / 2 + 0.03);
            [-1, 1].forEach(s => add(quad(0.05, 0.05, 0.4), holz, s * (b / 2 + 0.01), 0.075, -tiefe / 2 - 0.1));
        }
        const sheen = new THREE.Mesh(new THREE.PlaneGeometry(ow, oh), new THREE.MeshBasicMaterial({ map: glanzBild(), transparent: true, depthWrite: false, toneMapped: false }));
        sheen.position.set(0, y0 + ra + oh / 2, -0.004); sheen.renderOrder = 2; sheen.userData.einzeln = true; sheen.userData.nichtFassen = true; g.add(sheen);
        g.traverse(m => { m.userData.nichtFassen = false; });
        ablegen(g, { einzeln: false });
        const figur = new THREE.Group(); figur.position.set(x, 0, z); figur.rotation.y = ry; szene.add(figur); figur.userData.einzeln = true; figur.visible = false;
        let pers = null;
        const boxMirror = (() => { g.updateMatrixWorld(true); return new THREE.Box3().setFromObject(g); })();
        const sk = Math.min(1, (oh - 0.12) / 1.74);
        const grundkleid = frau ? [{ art: 'jeans', farbe: 'blau' }, { art: 'pulli', farbe: 'weiss' }] : [{ art: 'jeans', farbe: 'blau' }, { art: 'hemd', farbe: 'weiss' }];
        return {
            g, figur, quader: boxMirror,
            zeige(t = {}) {
                if (!pers) {
                    pers = M.person({ x: 0, z: 0, ry: 0, frau, haar: frau ? 0x6b3a22 : 0x2a1c14 });
                    pers.g.removeFromParent(); figur.add(pers.g);
                    pers.g.position.set(0, y0 + ra + 0.02, -0.11); pers.g.scale.setScalar(sk);
                }
                figur.visible = true;
                pers.zieheAn([...grundkleid, { art: t.art, farbe: t.farbe, passt: t.passt === 'klein' || t.passt === 'gross' ? t.passt : null, kurz: !!t.kurz }]);
                k.schattenNeu(); k.fordere();
            },
            weg() { figur.visible = false; if (pers) pers.zieheAn(grundkleid, true); k.schattenNeu(); k.fordere(); },
            x, z, ry, oeffnung: { b: ow, h: oh, y: y0 + ra },
        };
    };

    // ======================================================================== Ladenmöbel (Teil „Möbel“)
    // Alles gemalt/geformt, Füße auf y = 0, Vorderseite +z. Eigene Hilfen tragen das Präfix mb.
    const mbCache = {};
    const mbEinmal = (key, fn) => mbCache[key] || (mbCache[key] = fn());
    const mbSt = (f, rau = 0.7, met = 0) => stoff(hex(f), rau, met);
    const mbCss = (f) => '#' + hex(f).toString(16).padStart(6, '0');

    // Holz: helle Maserung × Holzfarbe. richtung 'h' = Maserung entlang u (Bretter), 'v' = entlang v (Pfosten)
    function mbHolz(farbe = '#8a5a35', richtung = 'h', rau = 0.55) {
        return mbEinmal(`holz ${hex(farbe)} ${richtung} ${rau}`, () => {
            const t = k.bild(`mb-holz-${richtung}`, 256, 256, (c, w, h) => {
                c.fillStyle = '#ece3d6'; c.fillRect(0, 0, w, h);
                for (let i = 0; i < 150; i++) {
                    c.globalAlpha = 0.07 + rnd() * 0.2; c.fillStyle = i % 3 ? '#a8957c' : '#fff8ec';
                    const a = rnd() * h, d = 0.6 + rnd() * 2.4;
                    if (richtung === 'h') { c.beginPath(); c.moveTo(0, a); c.bezierCurveTo(w * 0.3, a + (rnd() - 0.5) * 8, w * 0.7, a + (rnd() - 0.5) * 8, w, a + (rnd() - 0.5) * 5); c.lineWidth = d; c.strokeStyle = c.fillStyle; c.stroke(); }
                    else { c.beginPath(); c.moveTo(a, 0); c.bezierCurveTo(a + (rnd() - 0.5) * 8, h * 0.3, a + (rnd() - 0.5) * 8, h * 0.7, a + (rnd() - 0.5) * 5, h); c.lineWidth = d; c.strokeStyle = c.fillStyle; c.stroke(); }
                }
                c.globalAlpha = 1;
            });
            return new THREE.MeshStandardMaterial({ map: t, color: hex(farbe), roughness: rau });
        });
    }
    // Marmor: weiß mit grauen Adern, getönt
    function mbMarmor(farbe = '#f1ede6', rau = 0.28) {
        return mbEinmal(`marmor ${hex(farbe)} ${rau}`, () => {
            const t = k.bild('mb-marmor', 512, 512, (c, w, h) => {
                c.fillStyle = '#f4f1ec'; c.fillRect(0, 0, w, h);
                for (let i = 0; i < 700; i++) { c.globalAlpha = 0.04 + rnd() * 0.07; c.fillStyle = '#b5ada3'; c.beginPath(); c.arc(rnd() * w, rnd() * h, 2 + rnd() * 14, 0, 7); c.fill(); }
                for (let v = 0; v < 9; v++) {
                    let x = rnd() * w, y = rnd() * h, a = rnd() * 6.28;
                    c.strokeStyle = v % 3 ? '#8d8780' : '#6e6963'; c.lineWidth = 0.6 + rnd() * 1.6; c.globalAlpha = 0.25 + rnd() * 0.3; c.beginPath(); c.moveTo(x, y);
                    for (let s = 0; s < 36; s++) { a += (rnd() - 0.5) * 0.9; x += Math.cos(a) * 14; y += Math.sin(a) * 14; c.lineTo(x, y); }
                    c.stroke();
                }
                c.globalAlpha = 1;
            });
            return new THREE.MeshStandardMaterial({ map: t, color: hex(farbe), roughness: rau, metalness: 0.02 });
        });
    }
    const mbMessing = () => mMessing();
    const mbChrom = () => mChrom();
    const mbMetall = (m) => (m === 'chrom' ? mChrom() : mMessing());

    // Gruppe an Ort und Drehung; kleine Bauhelfer (Mittelpunkt-Quader, Zylinder mit Fuß auf y0)
    const mbGruppe = (o = {}) => { const g = new THREE.Group(); g.position.set(o.x || 0, o.y || 0, o.z || 0); g.rotation.y = o.ry || 0; return g; };
    const mbB = (g, w, h, d, mat, x = 0, y = 0, z = 0, schatten = true) => { const n = netz(quad(w, h, d), mat, x, y, z, g); n.castShadow = schatten; return n; };
    const mbZ = (g, r, h, mat, x = 0, y0 = 0, z = 0, seg = 14, r2 = r) => netz(new THREE.CylinderGeometry(r2, r, h, seg), mat, x, y0 + h / 2, z, g);
    // Quader in Weltkoordinaten aus lokalen Ecken (Gruppe ohne Eltern-Drehung)
    function mbQ(g, x1, y1, z1, x2, y2, z2) {
        g.updateMatrix();
        const b = new THREE.Box3(), v = new THREE.Vector3();
        for (const x of [x1, x2]) for (const y of [y1, y2]) for (const z of [z1, z2]) b.expandByPoint(v.set(x, y, z).applyMatrix4(g.matrix));
        return b;
    }
    const mbWelt = (g, x, y, z) => { g.updateMatrix(); return new THREE.Vector3(x, y, z).applyMatrix4(g.matrix); };
    // Rahmen für Wand-/Linienmöbel: Rückenlinie (x1,z1)→(x2,z2); lokal +x entlang, +z nach vorn (links der Richtung von oben gesehen: (−dz, dx))
    function mbRahmen(x1, z1, x2, z2, o = {}) {
        const dx = x2 - x1, dz = z2 - z1, L = Math.hypot(dx, dz) || 1e-6;
        const g = new THREE.Group();
        g.position.set((x1 + x2) / 2, o.y || 0, (z1 + z2) / 2);
        g.rotation.y = -Math.atan2(dz, dx) + (o.spiegel ? Math.PI : 0);
        return { g, L, vorn: o.spiegel ? [dz / L, -dx / L] : [-dz / L, dx / L] };
    }
    const mbFertig = (g, o) => ablegen(g, o);

    // ------------------------------------------------------------------ Stange
    M.stange = function (o = {}) {
        const { x1 = 0, z1 = 0, x2 = 2, z2 = 0, y = 1.6, stehend = false, metall = 'messing', r = 0.0125 } = o;
        const f = mbRahmen(x1, z1, x2, z2), g = f.g, L = f.L, mat = mbMetall(metall);
        const rod = netz(new THREE.CylinderGeometry(r, r, L, 12), mat, 0, y, 0, g); rod.rotation.z = PI / 2;
        [-1, 1].forEach(s => netz(kugel(r * 1.5, r * 1.5, r * 1.5, 8, 6), mat, s * L / 2, y, 0, g));
        if (!stehend) {                                        // Halter zur Wand (Wand hinter der Stange, −z lokal)
            const ab = o.abstand ?? 0.28, n = Math.max(2, Math.round(L / 1.3) + 1);
            for (let i = 0; i < n; i++) {
                const lx = -L / 2 + 0.06 + (L - 0.12) * i / (n - 1);
                const arm = netz(new THREE.CylinderGeometry(0.009, 0.009, ab, 8), mat, lx, y, -ab / 2, g); arm.rotation.x = PI / 2;
                netz(new THREE.CylinderGeometry(0.04, 0.04, 0.012, 16), mat, lx, y, -ab, g).rotation.x = PI / 2;
                netz(new THREE.TorusGeometry(0.02, 0.006, 4, 8), mat, lx, y, 0, g).rotation.y = PI / 2;
            }
        } else {                                               // Ständer: Pfosten mit Fuß an beiden Enden
            const sx = L / 2 - 0.05, fuss = mbSt(0x2b2a2c, 0.45, 0.4);
            [-1, 1].forEach(s => {
                mbZ(g, 0.012, y, mat, s * sx, 0, 0, 10);
                mbB(g, 0.05, 0.03, 0.5, fuss, s * sx, 0.015, 0); mbZ(g, 0.02, 0.03, mat, s * sx, 0.03, 0, 12);
            });
            if (o.unten) { const r2 = netz(new THREE.CylinderGeometry(0.01, 0.01, L - 0.1, 8), mat, 0, o.unten, 0, g); r2.rotation.z = PI / 2; }
        }
        mbFertig(g, o);
        return { g, quader: mbQ(g, -L / 2, Math.max(0, y - 1.5), -0.32, L / 2, y + 0.12, 0.32), x1, z1, x2, z2, y, laenge: L, vorn: f.vorn };
    };

    // ------------------------------------------------------------------ Rundständer
    M.rundstaender = function (x, z, o = {}) {
        if (typeof x === 'object') { o = x; x = o.x; z = o.z; }
        const { y = 1.5, r = 0.46, metall = 'chrom' } = o, mat = mbMetall(metall), g = mbGruppe({ x, z, ry: o.ry });
        const fuss = mbSt(0x2b2a2c, 0.4, 0.5);
        mbZ(g, 0.3, 0.025, fuss, 0, 0, 0, 28, 0.28); mbZ(g, 0.07, 0.05, mat, 0, 0.025, 0, 16, 0.035);
        mbZ(g, 0.016, y + 0.28, mat, 0, 0.07, 0, 12);
        netz(kugel(0.03, 0.03, 0.03, 8, 6), mat, 0, y + 0.36, 0, g);
        const ring = netz(new THREE.TorusGeometry(r, 0.011, 8, 48), mat, 0, y, 0, g); ring.rotation.x = PI / 2;
        for (let i = 0; i < 3; i++) {
            const a = i * TAU / 3 + 0.5, sp = netz(new THREE.CylinderGeometry(0.007, 0.007, r, 8), mat, Math.cos(a) * r / 2, y - 0.0, Math.sin(a) * r / 2, g);
            sp.rotation.z = PI / 2; sp.rotation.y = -a;
        }
        if (o.schild) { const sc = M.schild(o.schild, o.schildFarbe || '#7a1f3d', { w: 0.34, h: 0.1, x: 0, y: y + 0.2, z: 0, eltern: g, schrift: '#fff' }); }
        mbFertig(g, o);
        return { g, x, z, y, r, quader: new THREE.Box3(new THREE.Vector3(x - r - 0.28, Math.max(0, y - 1.35), z - r - 0.28), new THREE.Vector3(x + r + 0.28, y + 0.4, z + r + 0.28)) };
    };

    // ------------------------------------------------------------------ Wandregal
    M.wandregal = function (o = {}) {
        const { x1 = 0, z1 = 0, x2 = 3, z2 = 0, faecher = 4, hoehe = 2.1, tiefe = 0.4, farbe = '#8a5a35', sockel = 0.1, felder = null } = o;
        const f = mbRahmen(x1, z1, x2, z2, { y: o.y || 0 }), g = f.g, L = f.L, d = tiefe, t = 0.03;
        const brett = mbHolz(farbe, 'h'), pfosten = mbHolz(farbe, 'v'), dunkel = mbHolz(dunkler(farbe, 0.25), 'h', 0.6);
        const nF = felder || Math.max(1, Math.round(L / 0.95));
        mbB(g, L, hoehe, 0.02, dunkel, 0, hoehe / 2, 0.01, false);                 // Rückwand
        mbB(g, L, sockel, d - 0.02, dunkel, 0, sockel / 2, d / 2 - 0.005);
        mbB(g, L + 0.06, 0.04, d + 0.04, brett, 0, hoehe + 0.02, d / 2);                                                          // Deckplatte
        for (let i = 0; i <= nF; i++) mbB(g, t, hoehe - sockel, d, pfosten, -L / 2 + t / 2 + (L - t) * i / nF, sockel + (hoehe - sockel) / 2, d / 2);
        const ys = [];
        for (let i = 0; i < faecher; i++) {
            const yy = sockel + (hoehe - sockel) * i / faecher;      // Oberkante des Bretts
            if (i > 0) mbB(g, L, t, d, brett, 0, yy - t / 2 + t, d / 2);
            ys.push(i === 0 ? sockel : yy + t);
        }
        const zeilen = [];
        ys.forEach((yy, i) => {
            for (let j = 0; j < nF; j++) {
                const a = -L / 2 + t + (L - t) * j / nF, b = -L / 2 + (L - t) * (j + 1) / nF;
                const p1 = mbWelt(g, a, yy, 0.02), p2 = mbWelt(g, b, yy, 0.02);
                zeilen.push({ x1: p1.x, z1: p1.z, x2: p2.x, z2: p2.z, y: yy, tiefe: d - 0.04, vorn: f.vorn, ebene: i, feld: j, hoch: ((i + 1 < faecher ? ys[i + 1] - t : hoehe) - yy) });
            }
        });
        if (o.leiste) mbB(g, L, 0.03, 0.02, mMessing(), 0, hoehe + 0.045, d + 0.03);
        mbFertig(g, o);
        return { g, faecher: zeilen, quader: mbQ(g, -L / 2 - 0.03, 0, -0.02, L / 2 + 0.03, hoehe + 0.04, d + 0.02), laenge: L, vorn: f.vorn, hoehe, tiefe: d };
    };

    // ------------------------------------------------------------------ Tisch
    M.tisch = function (o = {}) {
        const { x = 0, z = 0, w = 1.2, d = 0.7, h = 0.78, platte: pl = 'holz', farbe, rund = false, beine = 'holz' } = o;
        const g = mbGruppe(o), dicke = o.dicke ?? 0.04;
        const topMat = pl === 'marmor' ? mbMarmor(farbe || '#f1ede6') : pl === 'glas' ? mbSt(farbe || 0x1c2a2c, 0.06, 0.4) : mbHolz(farbe || '#8a5a35', 'h');
        const bein = beine === 'messing' ? mMessing() : beine === 'schwarz' ? mbSt(0x1d1c1e, 0.4, 0.4) : mbHolz(dunkler(farbe || '#8a5a35', 0.1), 'v');
        if (rund) {
            const r = w / 2;
            mbZ(g, r, dicke, topMat, 0, h - dicke, 0, 40);
            mbZ(g, 0.035, h - dicke - 0.04, bein, 0, 0.04, 0, 14);
            mbZ(g, r * 0.5, 0.025, bein, 0, 0, 0, 24, r * 0.46);
            mbZ(g, 0.1, 0.05, bein, 0, h - dicke - 0.05, 0, 16, 0.05);
        } else {
            mbB(g, w, dicke, d, topMat, 0, h - dicke / 2, 0);
            if (pl === 'marmor') mbB(g, w - 0.1, 0.07, d - 0.1, mbHolz('#5b3a22', 'h'), 0, h - dicke - 0.035, 0);
            const br = beine === 'messing' ? 0.016 : 0.032;
            [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => {
                const lx = a * (w / 2 - 0.07), lz = b * (d / 2 - 0.07);
                if (beine === 'messing') mbZ(g, br, h - dicke, bein, lx, 0, lz, 10, br * 0.7); else mbZ(g, br, h - dicke, bein, lx, 0, lz, 10, br * 0.65);
            });
        }
        mbFertig(g, o);
        return { g, x, z, w, d, h, y: h, quader: mbQ(g, -w / 2, 0, -d / 2, w / 2, h, d / 2) };
    };

    // ------------------------------------------------------------------ Sessel (Clubsessel, Samt, Knöpfe)
    M.sessel = function (o = {}) {
        const { farbe = '#7a1f3d' } = o, g = mbGruppe(o), samt = mbSt(farbe, 0.96), tief = mbSt(dunkler(farbe, 0.3), 0.96), holz = mbHolz('#3a2416', 'v', 0.4), knopf = mMessing();
        [-1, 1].forEach(sx => [-1, 1].forEach(sz => { const b = netz(new THREE.CylinderGeometry(0.02, 0.028, 0.16, 8), holz, sx * 0.3, 0.08, sz * 0.27, g); }));
        const sockel = netz(platte(rundRect(0.74, 0.7, 0.08), 0.12, { bevel: 0.035 }), samt, 0, 0.2, 0, g); sockel.rotation.x = -PI / 2;
        const sitz = netz(platte(rundRect(0.5, 0.52, 0.09), 0.1, { bevel: 0.04 }), samt, 0, 0.32, 0.05, g); sitz.rotation.x = -PI / 2;
        const rueck = netz(platte(rundRect(0.74, 0.58, 0.14), 0.16, { bevel: 0.05 }), samt, 0, 0.6, -0.27, g); rueck.rotation.x = -0.2;
        [-1, 1].forEach(s => {                                 // Armlehnen: Walzen
            const arm = netz(new THREE.CapsuleGeometry(0.075, 0.5, 3, 10), samt, s * 0.35, 0.47, 0.0, g); arm.rotation.x = PI / 2;
            netz(new THREE.CylinderGeometry(0.073, 0.073, 0.02, 14), tief, s * 0.35, 0.47, 0.265, g).rotation.x = PI / 2;
        });
        for (let r = 0; r < 2; r++) for (let c = 0; c < 4; c++) netz(kugel(0.011, 0.011, 0.007, 8, 6), knopf, -0.225 + c * 0.15, 0.58 + r * 0.14, -0.175 - r * 0.03 + 0.0, g).rotation.x = -0.2;
        mbFertig(g, o);
        return { g, x: o.x || 0, z: o.z || 0, sitzhoehe: 0.42, quader: mbQ(g, -0.45, 0, -0.45, 0.45, 0.95, 0.4) };
    };

    // ------------------------------------------------------------------ Pflanze (Ficus-artig im Keramiktopf)
    function mbBlatt(l = 0.2, b = 0.09) {
        const s = new THREE.Shape();
        s.moveTo(0, 0); s.bezierCurveTo(b * 0.9, l * 0.2, b * 0.7, l * 0.75, 0, l); s.bezierCurveTo(-b * 0.7, l * 0.75, -b * 0.9, l * 0.2, 0, 0);
        const g = new THREE.ShapeGeometry(s, 5); g.computeBoundingBox();
        const p = g.attributes.position, uv = g.attributes.uv;
        for (let i = 0; i < p.count; i++) { uv.setXY(i, p.getX(i) / (b * 2) + 0.5, p.getY(i) / l); const x = p.getX(i); p.setZ(i, Math.abs(x) * 0.5); }   // Mittelrippe leicht gefaltet
        g.computeVertexNormals();
        return g;
    }
    M.pflanze = function (o = {}) {
        const { h = 1.4, topf = '#e9e2d4', blatt = '#3d7a42' } = o, g = mbGruppe(o);
        const keramik = mbSt(topf, 0.4);
        const pr = [[0.001, 0], [0.12, 0], [0.16, 0.05], [0.2, 0.2], [0.22, 0.3], [0.205, 0.31], [0.19, 0.3]].map(([r, y]) => new THREE.Vector2(r, y));
        netz(new THREE.LatheGeometry(pr, 24), keramik, 0, 0, 0, g);
        netz(new THREE.CylinderGeometry(0.19, 0.19, 0.01, 18), mbSt(0x3b2a1e, 0.95), 0, 0.28, 0, g);
        mbZ(g, 0.215, 0.025, mbSt(dunkler(topf, 0.12), 0.4), 0, 0.27, 0, 24, 0.22);
        const stamm = mbSt(0x6b4c33, 0.8), laub = new THREE.MeshStandardMaterial({ color: hex(blatt), roughness: 0.55, side: THREE.DoubleSide });
        const laub2 = new THREE.MeshStandardMaterial({ color: mische(blatt, 0xa8c85a, 0.35), roughness: 0.55, side: THREE.DoubleSide });
        const stamm0 = [[0, 0.28, 0], [0.012, 0.28 + h * 0.3, 0.01], [-0.01, 0.28 + h * 0.6, -0.005], [0.01, 0.28 + h * 0.85, 0.01]];
        netz(rohr(stamm0, 0.014, { rund: 6 }), stamm, 0, 0, 0, g);
        const gl = [], gl2 = [], bl = mbBlatt(0.26, 0.12), bl2 = mbBlatt(0.2, 0.09);
        const n = Math.round(h * 24);
        for (let i = 0; i < n; i++) {
            const t = 0.3 + 0.7 * (i / n), y = 0.28 + h * t * 0.95, a = i * 2.4, rr = 0.07 + (1 - Math.abs(t - 0.65)) * 0.2;
            const px = Math.cos(a) * rr * 0.55, pz = Math.sin(a) * rr * 0.55;
            const ge = (i % 3 ? bl : bl2).clone();
            // Blatt: vom Stamm weg geneigt, an einem Stiel
            setze(ge, px, y, pz, -(0.9 + (i % 4) * 0.12), -a + PI / 2, (i % 2 ? 0.15 : -0.15));
            (i % 4 ? gl : gl2).push(ge);
            if (i % 3 === 0) { const s = rohr([[0.0, 0.28 + h * t * 0.9, 0.0], [px * 0.6, y + 0.02, pz * 0.6], [px, y, pz]], 0.004, { rund: 4, laenge: 4 }); gl2.push(s); }
        }
        netz(vereine(gl), laub, 0, 0, 0, g); netz(vereine(gl2), laub2, 0, 0, 0, g);
        mbFertig(g, o);
        return { g, x: o.x || 0, z: o.z || 0, h, quader: mbQ(g, -0.35, 0, -0.35, 0.35, h + 0.3, 0.35) };
    };

    // ------------------------------------------------------------------ Teppich (gemalt: Bordüre, Medaillon)
    M.teppich = function (o = {}) {
        const { w = 2.4, d = 1.6, farbe = '#7a1f3d', muster = 'orient' } = o, g = mbGruppe(o);
        const tex = k.bild(`mb-teppich ${hex(farbe)} ${muster}`, 512, Math.round(512 * d / w) || 512, (c, W, H) => {
            const a = mbCss(farbe), b = mbCss(dunkler(farbe, 0.4)), hh = mbCss(heller(farbe, 0.45)), gold = '#d8b45a', creme = '#efe3c8';
            c.fillStyle = a; c.fillRect(0, 0, W, H);
            for (let i = 0; i < 2500; i++) { c.globalAlpha = 0.06; c.fillStyle = i % 2 ? '#000' : '#fff'; c.fillRect(rnd() * W, rnd() * H, 2 + rnd() * 5, 1); }
            c.globalAlpha = 1;
            if (muster === 'schlicht') { c.strokeStyle = gold; c.lineWidth = 5; c.strokeRect(14, 14, W - 28, H - 28); c.strokeStyle = b; c.lineWidth = 3; c.strokeRect(24, 24, W - 48, H - 48); return; }
            if (muster === 'streifen') { for (let x = 0; x < W; x += 40) { c.fillStyle = (x / 40) % 2 ? b : hh; c.fillRect(x, 0, 20, H); } c.strokeStyle = gold; c.lineWidth = 6; c.strokeRect(10, 10, W - 20, H - 20); return; }
            c.fillStyle = b; c.fillRect(0, 0, W, 38); c.fillRect(0, H - 38, W, 38); c.fillRect(0, 0, 38, H); c.fillRect(W - 38, 0, 38, H);
            c.strokeStyle = gold; c.lineWidth = 3; c.strokeRect(8, 8, W - 16, H - 16); c.strokeRect(40, 40, W - 80, H - 80);
            c.fillStyle = creme;
            for (let x = 60; x < W - 50; x += 28) { [14, H - 24].forEach(y => { c.beginPath(); c.moveTo(x, y); c.lineTo(x + 8, y + 5); c.lineTo(x, y + 10); c.lineTo(x - 8, y + 5); c.closePath(); c.fill(); }); }
            for (let y = 60; y < H - 50; y += 28) { [14, W - 24].forEach(x => { c.beginPath(); c.moveTo(x, y); c.lineTo(x + 5, y + 8); c.lineTo(x + 10, y); c.lineTo(x + 5, y - 8); c.closePath(); c.fill(); }); }
            c.save(); c.translate(W / 2, H / 2);
            c.fillStyle = hh; c.beginPath(); c.ellipse(0, 0, W * 0.3, H * 0.34, 0, 0, 7); c.fill();
            c.fillStyle = b; c.beginPath(); c.ellipse(0, 0, W * 0.24, H * 0.27, 0, 0, 7); c.fill();
            c.fillStyle = gold; for (let i = 0; i < 12; i++) { c.rotate(TAU / 12); c.beginPath(); c.ellipse(0, -H * 0.17, 9, 26, 0, 0, 7); c.fill(); }
            c.fillStyle = creme; c.beginPath(); c.arc(0, 0, 18, 0, 7); c.fill(); c.restore();
        });
        const m = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.97 });
        const dicke = 0.014, n = netz(quad(w, dicke, d), m, 0, dicke / 2, 0, g); n.castShadow = false;
        [-1, 1].forEach(s => mbB(g, w, 0.008, 0.035, mbSt(0xe6dcc4, 0.95), 0, 0.004, s * (d / 2 + 0.017), false));
        mbFertig(g, o);
        return { g, quader: mbQ(g, -w / 2, 0, -d / 2, w / 2, dicke, d / 2) };
    };

    // ------------------------------------------------------------------ Schild (gemalter Text)
    // M.schild(text, farbe, { x, y, z, ry, w, h, haengend, decke, schrift, rahmen: 'messing'|'holz'|'keiner', px, schriftart })
    M.schild = function (text, farbe = '#7a1f3d', o = {}) {
        const { w = 1.2, h = 0.32, schrift = '#f3e9cf', rahmen = 'messing' } = o, g = mbGruppe(o);
        const tex = k.bild(`mb-schild ${text} ${farbe} ${schrift} ${w}x${h} ${o.schriftart || ''}`, 512, Math.max(32, Math.round(512 * h / w)), (c, W, H) => {
            c.fillStyle = mbCss(farbe); c.fillRect(0, 0, W, H);
            const gr = c.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, 'rgba(255,255,255,.12)'); gr.addColorStop(1, 'rgba(0,0,0,.18)'); c.fillStyle = gr; c.fillRect(0, 0, W, H);
            c.strokeStyle = 'rgba(232,200,120,.75)'; c.lineWidth = 2; c.strokeRect(6, 6, W - 12, H - 12);
            c.fillStyle = typeof schrift === 'string' ? schrift : mbCss(schrift); c.textAlign = 'center'; c.textBaseline = 'middle';
            const lines = String(text).split('\n'), fam = o.schriftart || '800 {p}px Manrope';
            let p = o.px || H * 0.5 / (lines.length > 1 ? lines.length * 0.62 : 1);
            const setf = () => { c.font = fam.replace('{p}', Math.round(p)); };
            setf(); while (Math.max(...lines.map(s => c.measureText(s).width)) > W - 40 && p > 10) { p -= 2; setf(); }
            lines.forEach((s, i) => c.fillText(s, W / 2, H / 2 + (i - (lines.length - 1) / 2) * p * 1.12 + 2));
        });
        const mTafel = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.55 });
        const mHolz = mbHolz('#4a2e1c', 'h', 0.5), rm = rahmen === 'messing' ? mMessing() : rahmen === 'holz' ? mHolz : mbSt(0x222222, 0.6);
        const tafel = netz(quad(w, h, 0.03), [rm, rm, rm, rm, mTafel, mTafel], 0, 0, 0, g); tafel.castShadow = false;
        if (rahmen !== 'keiner') {
            const e = 0.014;
            mbB(g, w + e, e, 0.036, rm, 0, h / 2, 0, false); mbB(g, w + e, e, 0.036, rm, 0, -h / 2, 0, false);
            mbB(g, e, h, 0.036, rm, -w / 2, 0, 0, false); mbB(g, e, h, 0.036, rm, w / 2, 0, 0, false);
        }
        if (o.haengend) {
            const bis = o.decke ?? ((o.y || 0) + 0.8), l = Math.max(0.05, bis - (o.y || 0) - h / 2);
            [-1, 1].forEach(s => mbB(g, 0.006, l, 0.006, mMessing(), s * (w / 2 - 0.1), h / 2 + l / 2, 0, false));
        }
        mbFertig(g, o);
        return { g, quader: mbQ(g, -w / 2, -h / 2, -0.02, w / 2, h / 2, 0.02) };
    };

    // ------------------------------------------------------------------ Schuhregal (Schrägfächer)
    M.schuhregal = function (o = {}) {
        const { w = 1.4, hoehe = 1.3, reihen = 4, tiefe = 0.34, farbe = '#6b4528', neigung = 0.14 } = o, g = mbGruppe(o);
        const brett = mbHolz(farbe, 'h'), pfosten = mbHolz(farbe, 'v'), lippe = mMessing();
        const t = 0.025, sockel = 0.08;
        [-1, 1].forEach(s => mbB(g, t, hoehe, tiefe, pfosten, s * (w / 2 - t / 2), hoehe / 2, tiefe / 2));
        mbB(g, w, hoehe - sockel, 0.015, mbHolz(dunkler(farbe, 0.3), 'h'), 0, sockel + (hoehe - sockel) / 2, 0.0075, false);
        mbB(g, w, sockel, tiefe - 0.02, mbHolz(dunkler(farbe, 0.2), 'h'), 0, sockel / 2, tiefe / 2);
        mbB(g, w + 0.04, 0.03, tiefe + 0.03, brett, 0, hoehe + 0.015, tiefe / 2);
        const plaetze = [], faecher = [], nP = Math.max(1, Math.round((w - 0.1) / 0.3));
        for (let i = 0; i < reihen; i++) {
            const yv = sockel + 0.06 + (hoehe - sockel - 0.12) * i / reihen;       // Brett vorn unten, hinten höher
            const b = netz(quad(w - 2 * t, 0.018, tiefe - 0.02), brett, 0, yv + tiefe * 0.5 * Math.tan(neigung) * 0.5 + 0.09, tiefe / 2, g); b.rotation.x = neigung;
            mbB(g, w - 2 * t, 0.032, 0.012, lippe, 0, yv + 0.09 - tiefe * 0.5 * Math.tan(neigung) * 0.5 + 0.0 + 0.016, tiefe - 0.012 - 0.02 + 0.02, true);
            const yf = yv + 0.09 + 0.009;                                           // Brettoberkante in der Mitte
            for (let j = 0; j < nP; j++) {
                const lx = -w / 2 + t + (w - 2 * t) * (j + 0.5) / nP, p = mbWelt(g, lx, yf + 0.02 + 0.0, tiefe * 0.5);
                plaetze.push({ x: p.x, y: p.y, z: p.z, ry: o.ry || 0, rx: neigung, ebene: i, platz: j, lokal: [lx, yf + 0.02, tiefe * 0.5] });
            }
            const p1 = mbWelt(g, -w / 2 + t, yf, tiefe / 2), p2 = mbWelt(g, w / 2 - t, yf, tiefe / 2);
            faecher.push({ x1: p1.x, z1: p1.z, x2: p2.x, z2: p2.z, y: yf, tiefe: tiefe - 0.06, neigung });
        }
        mbFertig(g, o);
        return { g, plaetze, faecher, quader: mbQ(g, -w / 2, 0, 0, w / 2, hoehe + 0.03, tiefe + 0.02) };
    };

    // ------------------------------------------------------------------ Hutständer / Garderobenständer
    M.hutstaender = function (o = {}) {
        const { h = 1.8, arme = 6, farbe = '#3a2416' } = o, g = mbGruppe(o);
        const holz = mbHolz(farbe, 'v', 0.4), mes = mMessing();
        const pr = [[0.001, 0], [0.2, 0], [0.2, 0.03], [0.14, 0.05], [0.05, 0.12], [0.032, 0.2], [0.028, 0.7], [0.036, 0.75], [0.026, 0.8], [0.026, h - 0.1], [0.04, h - 0.06], [0.04, h - 0.03], [0.02, h], [0.001, h + 0.02]].map(([r, y]) => new THREE.Vector2(r, y));
        netz(new THREE.LatheGeometry(pr, 14), holz, 0, 0, 0, g);
        const haken = [];
        const hg = [];
        for (let i = 0; i < arme; i++) {
            const a = i * TAU / arme + (i % 2 ? 0.3 : 0), y0 = h - 0.2 - (i % 2) * 0.17, rr = 0.2;
            const pts = [[0, 0, 0], [Math.cos(a) * 0.08, 0.02, Math.sin(a) * 0.08], [Math.cos(a) * rr * 0.9, 0.05, Math.sin(a) * rr * 0.9], [Math.cos(a) * rr, 0.12, Math.sin(a) * rr]].map(p => [p[0], p[1] + y0, p[2]]);
            hg.push(rohr(pts, 0.012, { rund: 5, laenge: 6 }));
            hg.push(setze(kugel(0.019, 0.019, 0.019, 8, 6), Math.cos(a) * rr, y0 + 0.125, Math.sin(a) * rr));
            const p = mbWelt(g, Math.cos(a) * rr, y0 + 0.1, Math.sin(a) * rr);
            haken.push({ x: p.x, y: p.y, z: p.z });
        }
        netz(vereine(hg), mes, 0, 0, 0, g);
        mbFertig(g, o);
        return { g, haken, h, quader: mbQ(g, -0.28, 0, -0.28, 0.28, h + 0.05, 0.28) };
    };

    // ------------------------------------------------------------------ Korb (Flechtwerk) und Kiste (Holz)
    const mbWare = (g, ware, rx, rz, y0, n) => {            // lose Ware: Wollknäuel/Kugeln in Farben
        const gs = {};
        for (let i = 0; i < n; i++) {
            const f = ware[i % ware.length], key = hex(f);
            (gs[key] = gs[key] || []).push(setze(kugel(0.055 + rnd() * 0.02, 0.05, 0.055 + rnd() * 0.02, 10, 7), (rnd() - 0.5) * 2 * rx, y0 + rnd() * 0.04, (rnd() - 0.5) * 2 * rz, rnd(), rnd() * 3, 0));
        }
        Object.entries(gs).forEach(([key, gl]) => netz(vereine(gl), mbSt(+key, 0.95), 0, 0, 0, g));
    };
    M.korb = function (o = {}) {
        const { r = 0.28, h = 0.3, farbe = '#b98c52', ware = null } = o, g = mbGruppe(o);
        const tex = k.bild('mb-geflecht', 128, 128, (c, w, hh) => {
            c.fillStyle = '#e7d9bf'; c.fillRect(0, 0, w, hh);
            for (let y = 0; y < hh; y += 8) for (let x = 0; x < w; x += 16) { c.fillStyle = ((x / 16 + y / 8) % 2) ? '#f6ecd6' : '#c9b48e'; c.fillRect(x + (y / 8 % 2) * 8, y, 14, 6.4); }
        });
        const mat = new THREE.MeshStandardMaterial({ map: tex, color: hex(farbe), roughness: 0.9 });
        const pr = [[0.001, 0], [r * 0.8, 0], [r * 0.9, 0.02], [r, h * 0.5], [r * 1.08, h], [r * 1.08, h + 0.02], [r * 1.04, h + 0.02], [r * 1.0, h - 0.01]].map(([a, y]) => new THREE.Vector2(a, y));
        const lg = new THREE.LatheGeometry(pr, 28);
        const uv = lg.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 6, uv.getY(i) * 2.5);
        const tx2 = tex; tx2.wrapS = tx2.wrapT = THREE.RepeatWrapping;
        netz(lg, mat, 0, 0, 0, g);
        mbZ(g, r * 0.88, 0.01, mbSt(0x5b4026, 0.9), 0, h * 0.5, 0, 20, r * 0.94);
        if (o.henkel !== false) [-1, 1].forEach(s => netz(rohr([[s * r * 1.08, h, 0], [s * r * 0.9, h + 0.18, 0], [0, h + 0.3, 0], [-s * r * 0.9, h + 0.18, 0], [-s * r * 1.08, h, 0]].slice(0, 5), 0.012, { rund: 6, laenge: 24 }), mat, 0, 0, 0, g).userData.eine = 1);
        if (ware) mbWare(g, [].concat(ware), r * 0.65, r * 0.65, h * 0.55, Math.round(r * 70));
        mbFertig(g, o);
        return { g, quader: mbQ(g, -r * 1.1, 0, -r * 1.1, r * 1.1, h + 0.3, r * 1.1), oben: h };
    };
    M.kiste = function (o = {}) {
        const { w = 0.6, d = 0.4, h = 0.28, farbe = '#b98c52', ware = null } = o, g = mbGruppe(o);
        const l = mbHolz(farbe, 'h', 0.7), b = mbHolz(dunkler(farbe, 0.15), 'v', 0.7), s = 0.018;
        mbB(g, w, s, d, b, 0, s / 2, 0);
        for (let i = 0; i < 3; i++) {
            const y = 0.035 + (h - 0.05) * i / 2.2, hh = (h - 0.05) / 3 - 0.006;
            [-1, 1].forEach(q => { mbB(g, w, hh, s, l, 0, y + hh / 2 + 0.01, q * (d / 2 - s / 2)); mbB(g, s, hh, d - 2 * s, l, q * (w / 2 - s / 2), y + hh / 2 + 0.01, 0); });
        }
        [-1, 1].forEach(a => [-1, 1].forEach(c2 => mbB(g, 0.03, h, 0.03, b, a * (w / 2 - 0.015), h / 2, c2 * (d / 2 - 0.015))));
        if (ware) mbWare(g, [].concat(ware), w * 0.4, d * 0.38, h * 0.5, Math.round(w * d * 130));
        mbFertig(g, o);
        return { g, quader: mbQ(g, -w / 2, 0, -d / 2, w / 2, h + 0.1, d / 2), oben: h };
    };

    // ------------------------------------------------------------------ Nähmaschine (alt, schwarz, Goldschrift)
    M.naehmaschine = function (o = {}) {
        const g = mbGruppe(o), lack = mbSt(0x151416, 0.22, 0.25), gold = mMessing();
        const decal = k.bild('mb-naeh-decal', 256, 64, (c, w, h) => {
            c.clearRect(0, 0, w, h); c.fillStyle = '#151416'; c.fillRect(0, 0, w, h);
            c.fillStyle = '#d8b45a'; c.font = '700 26px "PT Serif"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('ПОДОЛЬСК', w / 2, h / 2 - 8);
            c.strokeStyle = '#d8b45a'; c.lineWidth = 2; c.beginPath(); for (let x = 20; x < w - 20; x += 4) c.lineTo(x, h - 14 + Math.sin(x / 8) * 5); c.stroke();
        });
        const y = o.untergestell ? 0.78 : 0;
        if (o.untergestell) {
            const eisen = mbSt(0x1b1a1c, 0.45, 0.5), holz = mbHolz('#6b4528', 'h');
            mbB(g, 0.95, 0.035, 0.5, holz, 0, 0.78 - 0.0175, 0);
            [-1, 1].forEach(s => { mbB(g, 0.05, 0.74, 0.05, eisen, s * 0.4, 0.37, 0); mbB(g, 0.06, 0.03, 0.46, eisen, s * 0.4, 0.015, 0); const rad = netz(new THREE.TorusGeometry(0.2, 0.012, 6, 28), eisen, s * 0.4, 0.3, 0.0, g); rad.rotation.y = PI / 2; });
            mbB(g, 0.7, 0.025, 0.2, eisen, 0, 0.06, 0.0);
        }
        // Körper: Fuß (Grundplatte), Arm (Seitenprofil als Extrusion), Kopf
        mbB(g, 0.46, 0.022, 0.2, lack, 0, y + 0.011, 0);
        const profil = [[-0.23, 0.02], [0.23, 0.02], [0.23, 0.2], [0.17, 0.225], [-0.1, 0.225], [-0.16, 0.19], [-0.19, 0.1], [-0.23, 0.1]];
        const arm = netz(platte(profil, 0.07, { bevel: 0.016 }), lack, 0, y + 0.0, -0.04, g);
        mbB(g, 0.05, 0.14, 0.07, lack, 0.2, y + 0.15, 0.0);
        mbB(g, 0.34, 0.07, 0.01, lack, -0.0, y + 0.15, 0.04, false);
        const dp = netz(new THREE.PlaneGeometry(0.2, 0.05), new THREE.MeshStandardMaterial({ map: decal, roughness: 0.4, metalness: 0.2 }), -0.02, y + 0.17, 0.0405, g);
        mbZ(g, 0.004, 0.14, gold, 0.17, y + 0.04, 0.045, 8);                                    // Nadelstange
        mbB(g, 0.018, 0.02, 0.02, gold, 0.17, y + 0.04, 0.045);
        mbZ(g, 0.045, 0.014, lack, -0.17, y + 0.225, -0.04, 16, 0.045);                      // Garnrolle
        mbZ(g, 0.004, 0.06, gold, -0.17, y + 0.225, -0.04, 6);
        const rad = netz(new THREE.CylinderGeometry(0.06, 0.06, 0.018, 22), gold, -0.245, y + 0.14, -0.04, g); rad.rotation.z = PI / 2;
        netz(new THREE.CylinderGeometry(0.052, 0.052, 0.012, 22), lack, -0.255, y + 0.14, -0.04, g).rotation.z = PI / 2;
        const sp = netz(new THREE.CylinderGeometry(0.035, 0.035, 0.05, 14), mbSt(0xd3c3a0, 0.6), -0.17, y + 0.255, -0.04, g);
        mbFertig(g, o);
        return { g, quader: mbQ(g, -0.28, o.untergestell ? 0 : y, -0.2, 0.26, y + 0.3, 0.14) };
    };

    // ------------------------------------------------------------------ Stoffballen (Rolle mit Muster)
    M.stoffballen = function (farbe = '#2b5fa8', o = {}) {
        const { l = 0.5, r = 0.09, muster = 'uni', liegend = false } = o, g = mbGruppe(o);
        const tex = k.bild(`mb-stoff ${hex(farbe)} ${muster}`, 128, 128, (c, w, h) => {
            const a = mbCss(farbe), b = mbCss(dunkler(farbe, 0.3)), hh = mbCss(heller(farbe, 0.35));
            c.fillStyle = a; c.fillRect(0, 0, w, h);
            if (muster === 'streifen') { for (let x = 0; x < w; x += 16) { c.fillStyle = b; c.fillRect(x, 0, 5, h); c.fillStyle = hh; c.fillRect(x + 8, 0, 2, h); } }
            else if (muster === 'karo') { c.globalAlpha = 0.5; c.fillStyle = b; for (let x = 0; x < w; x += 32) c.fillRect(x, 0, 12, h); for (let y = 0; y < h; y += 32) c.fillRect(0, y, w, 12); c.globalAlpha = 1; c.fillStyle = hh; for (let x = 0; x < w; x += 32) c.fillRect(x + 20, 0, 2, h); }
            else if (muster === 'tweed') { for (let i = 0; i < 1400; i++) { c.fillStyle = [b, hh, '#d9d2c4', a][i % 4]; c.globalAlpha = 0.5; c.fillRect(rnd() * w, rnd() * h, 2 + rnd() * 3, 1.5); } c.globalAlpha = 1; }
            else { for (let i = 0; i < 700; i++) { c.globalAlpha = 0.1; c.fillStyle = i % 2 ? '#000' : '#fff'; c.fillRect(rnd() * w, rnd() * h, 3, 1); } c.globalAlpha = 1; }
        });
        tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
        const stirn = k.bild(`mb-stoff-stirn ${hex(farbe)}`, 128, 128, (c, w, h) => {
            c.fillStyle = mbCss(farbe); c.fillRect(0, 0, w, h);
            for (let i = 1; i < 9; i++) { c.strokeStyle = i % 2 ? mbCss(dunkler(farbe, 0.25)) : mbCss(heller(farbe, 0.2)); c.lineWidth = 3; c.beginPath(); c.arc(64, 64, 8 + i * 6.2, 0, 7); c.stroke(); }
            c.fillStyle = '#c9b48c'; c.beginPath(); c.arc(64, 64, 14, 0, 7); c.fill(); c.fillStyle = '#4a3a28'; c.beginPath(); c.arc(64, 64, 8, 0, 7); c.fill();
        });
        const mat = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.92 }), mst = new THREE.MeshStandardMaterial({ map: stirn, roughness: 0.92 });
        const cg = new THREE.CylinderGeometry(r, r, l, 24);
        const uv = cg.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 2, uv.getY(i) * 2);
        const zy = netz(cg, [mat, mst, mst], 0, 0, 0, g);
        const kern = mbSt(0xb89a6a, 0.9);
        const ende = netz(new THREE.CylinderGeometry(0.022, 0.022, l + 0.04, 10), kern, 0, 0, 0, g);
        if (liegend) { [zy, ende].forEach(n => { n.position.y = r; n.rotation.z = PI / 2; }); }
        else { [zy, ende].forEach(n => { n.position.y = l / 2; }); }
        mbFertig(g, o);
        return { g, quader: liegend ? mbQ(g, -l / 2, 0, -r, l / 2, 2 * r, r) : mbQ(g, -r, 0, -r, r, l, r), hoehe: liegend ? 2 * r : l };
    };

    // ------------------------------------------------------------------ Umkleidekabine mit schwenkendem Vorhang
    // Vorderseite (Öffnung) +z. vorhang(offen) schwenkt animiert; quaderVorhang wird dabei angepasst (selbe Box3).
    M.kabine = function (o = {}) {
        const { breite: b = 1.1, tiefe: t = 1.1, hoehe: H = 2.3, farbe = '#7a1f3d', seite = 1 } = o, g = mbGruppe(o);
        const holz = mbHolz(o.holz || '#6b4528', 'v', 0.45), holzH = mbHolz(o.holz || '#6b4528', 'h', 0.45), mes = mMessing();
        const p = 0.06;
        [-1, 1].forEach(a => [-1, 1].forEach(c2 => mbB(g, p, H, p, holz, a * (b / 2 - p / 2), H / 2, c2 * (t / 2 - p / 2))));
        mbB(g, b, H - 0.08, 0.025, holz, 0, (H - 0.08) / 2 + 0.0, -t / 2 + 0.0125);                     // Rückwand
        [-1, 1].forEach(a => mbB(g, 0.025, H - 0.08, t - 2 * p, holzH, a * (b / 2 - 0.0125), (H - 0.08) / 2, 0));  // Seitenwände
        mbB(g, b + 0.06, 0.08, t + 0.06, holzH, 0, H - 0.04, 0);                                           // Deckbalken
        mbB(g, b + 0.07, 0.012, t + 0.07, mes, 0, H + 0.006, 0);
        mbB(g, b, 0.2, 0.03, holzH, 0, H - 0.18, t / 2 - 0.015);                                            // Blende über dem Vorhang
        mbB(g, b - 0.1, 0.012, 0.034, mes, 0, H - 0.27, t / 2 - 0.015);
        mbB(g, b, 0.1, 0.03, holzH, 0, 0.05, t / 2 - 0.015);                                                // Sockelleiste vorn
        const rail = netz(new THREE.CylinderGeometry(0.011, 0.011, b - 0.04, 8), mes, 0, H - 0.3, t / 2 - 0.02, g); rail.rotation.z = PI / 2;
        // Innenleben: Teppich, Hocker, Haken, Spiegel
        mbB(g, b - 0.1, 0.01, t - 0.1, mbSt(mbCss(dunkler(farbe, 0.3)), 0.97), 0, 0.005, 0, false);
        mbZ(g, 0.19, 0.05, mbSt(farbe, 0.96), -b * 0.2 * seite, 0.4, -t * 0.22, 20, 0.2);
        [-1, 1].forEach(a => [-1, 1].forEach(c2 => mbZ(g, 0.018, 0.4, holz, -b * 0.2 * seite + a * 0.12, 0, -t * 0.22 + c2 * 0.12, 8, 0.013)));
        const mk = k.bild('mb-kabinenspiegel', 64, 128, (c, w, h) => { const gr = c.createLinearGradient(0, 0, w, h); gr.addColorStop(0, '#e9efee'); gr.addColorStop(0.4, '#b7c3c4'); gr.addColorStop(0.7, '#dde5e3'); gr.addColorStop(1, '#a9b7b8'); c.fillStyle = gr; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(255,255,255,.5)'; c.beginPath(); c.moveTo(10, 0); c.lineTo(26, 0); c.lineTo(8, h); c.lineTo(-8, h); c.fill(); });
        const sx = b * 0.18 * seite;
        mbB(g, 0.5, 1.2, 0.02, mes, sx, 1.05, -t / 2 + 0.035, false);
        netz(new THREE.PlaneGeometry(0.46, 1.16), new THREE.MeshStandardMaterial({ map: mk, roughness: 0.08, metalness: 0.5 }), sx, 1.05, -t / 2 + 0.047, g).castShadow = false;
        [-1, 1].forEach(a => { const hk = netz(rohr([[0, 0, 0], [0, 0, 0.05], [0, 0.04, 0.09]], 0.007, { rund: 5, laenge: 5 }), mes, a * 0.3 * seite - sx * 0 + (-b * 0.3 * seite) * 0.0 + (seite > 0 ? 0.0 : 0), 1.75, -t / 2 + 0.03, g); });
        // Vorhang
        const vw = b - 0.04, vh = H - 0.42, hinge = -seite * (b / 2 - 0.02);
        const vg = new THREE.Group(); vg.position.set(hinge, 0.09, t / 2 - 0.03); vg.userData.einzeln = true;
        const pg = new THREE.PlaneGeometry(vw, vh, 48, 6);
        const pp = pg.attributes.position;
        for (let i = 0; i < pp.count; i++) { const x = pp.getX(i), y = pp.getY(i), w2 = (x / vw) * 9 * TAU; pp.setZ(i, Math.sin(w2) * (0.026 + (0.5 - y / vh) * 0.012)); pp.setX(i, x + seite * 0 + vw / 2 * -(-seite)); }
        pg.translate(0, vh / 2, 0); pg.computeVertexNormals();
        const vmat = new THREE.MeshStandardMaterial({ color: hex(farbe), roughness: 0.96, side: THREE.DoubleSide });
        const vm = new THREE.Mesh(pg, vmat); vm.castShadow = true; vm.receiveShadow = true; vm.userData.einzeln = true;
        vg.add(vm);
        const ringe = []; for (let i = 0; i < 12; i++) ringe.push(setze(new THREE.TorusGeometry(0.02, 0.005, 5, 10), -seite * 0 + seite * 0 + (i / 11) * vw * -(-seite) * 1 + 0, vh + 0.12, 0.0, 0, PI / 2, 0));
        const rg = vereine(ringe); const rm = new THREE.Mesh(rg, mes); rm.userData.einzeln = true; rm.castShadow = false; vg.add(rm);
        g.add(vg);
        const quaderKabine = mbQ(g, -b / 2, 0, -t / 2, b / 2, H, t / 2), quaderVorhang = new THREE.Box3();
        let ist = 0, ziel = 0, laeuft = false;
        const setze2 = (e) => {
            ist = e;
            vg.scale.x = 1 - 0.8 * e;
            const lx1 = -b / 2, lx2 = b / 2; // Streifen am Scharnier, wenn offen; sonst voll
            const breit = vw * (1 - 0.8 * e);
            const a = seite > 0 ? hinge * 1 : hinge - breit * 0; const xs = seite > 0 ? [hinge, hinge + breit] : [hinge - breit, hinge];
            // Scharnier links (seite 1): Vorhang reicht von hinge nach rechts
            const xa = seite > 0 ? hinge : hinge - breit, xb = seite > 0 ? hinge + breit : hinge;
            quaderVorhang.copy(mbQ(g, xa, 0.09, t / 2 - 0.1, xb, 0.09 + vh + 0.1, t / 2 + 0.04));
        };
        setze2(0);
        function vorhang(offen, sofort = false) {
            ziel = offen === true ? 1 : offen === false ? 0 : Math.max(0, Math.min(1, offen));
            if (sofort) { setze2(ziel); k.schattenNeu(); return; }
            if (laeuft) return;
            laeuft = true;
            k.bewege((dt) => {
                const d = ziel - ist, s = Math.sign(d) * Math.min(Math.abs(d), dt * 2.4);
                setze2(ist + s);
                if (Math.abs(ziel - ist) < 1e-3) { setze2(ziel); laeuft = false; k.schattenNeu(); return false; }
            });
        }
        mbFertig(g, o);
        const eing = mbWelt(g, 0, 0, t / 2 + 0.7);
        return { g, vorhang, quaderVorhang, quaderKabine, eingang: { x: eing.x, z: eing.z }, innen: mbWelt(g, 0, 0, 0), ist: () => ist };
    };

    // ------------------------------------------------------------------ Kasse (Ladentisch)
    M.kasse = function (o = {}) {
        const { w = 1.8, d = 0.7, h = 0.98, farbe = '#4a2e1c', platte: pl = 'marmor' } = o, g = mbGruppe(o);
        const holz = mbHolz(farbe, 'h', 0.45), holzV = holz, mes = mMessing(), top = pl === 'marmor' ? mbMarmor('#efe9df') : mbHolz(heller(farbe, 0.1), 'h', 0.35);
        const dunkel = mbSt(0x151517, 0.4, 0.15);
        mbB(g, w, h - 0.04, d - 0.08, holz, 0, (h - 0.04) / 2, 0);                                           // Korpus
        const nf = Math.max(2, Math.round(w / 0.6));
        for (let i = 0; i < nf; i++) {                                                                        // Füllungen vorn
            const fw = w / nf - 0.1, px = -w / 2 + w / nf * (i + 0.5);
            mbB(g, fw, h - 0.34, 0.016, holzV, px, 0.16 + (h - 0.34) / 2, d / 2 - 0.04 + 0.008);
            mbB(g, fw + 0.025, 0.014, 0.022, mes, px, 0.16, d / 2 - 0.036); mbB(g, fw + 0.025, 0.014, 0.022, mes, px, h - 0.18, d / 2 - 0.036);
        }
        mbB(g, w + 0.02, 0.1, d - 0.06, dunkel, 0, 0.05, 0);                              // Sockel
        mbB(g, w + 0.02, 0.012, d - 0.055, mes, 0, 0.106, 0);
        mbB(g, w + 0.1, 0.04, d + 0.06, top, 0, h - 0.02, 0.01);                                              // Platte mit Überstand
        mbB(g, w + 0.1, 0.012, 0.012, mes, 0, h - 0.045, d / 2 + 0.04);
        const y0 = h;
        // Bildschirm (zur Kassiererin gedreht), Terminal vorn rechts, Drucker, Tüten
        // Ein Bild für Bildschirm, Kartenterminal und Tüten (Atlas 2 × 2) → ein Material
        const atlas = k.bild('mb-kassen-atlas', 256, 256, (c) => {
            c.fillStyle = '#10243a'; c.fillRect(0, 0, 128, 128); c.fillStyle = '#6fd3ff';
            for (let i = 0; i < 5; i++) { c.globalAlpha = 0.85; c.fillRect(8, 12 + i * 12, 60 + (i * 17) % 40, 5); } c.globalAlpha = 1;
            c.fillStyle = '#ffd24a'; c.font = '800 16px Manrope'; c.fillText('2 450 ₽', 40, 110);
            c.fillStyle = '#26282c'; c.fillRect(128, 0, 128, 128); c.fillStyle = '#7fe0a8'; c.fillRect(144, 8, 96, 30); c.fillStyle = '#222'; c.font = '700 14px Manrope'; c.fillText('₽', 150, 32);
            for (let r = 0; r < 4; r++) for (let q = 0; q < 3; q++) { c.fillStyle = '#d9dadd'; c.fillRect(146 + q * 30, 48 + r * 18, 24, 12); }
            c.fillStyle = '#f2ead6'; c.fillRect(0, 128, 128, 128); c.fillStyle = '#7a1f3d'; c.fillRect(0, 228, 128, 28); c.strokeStyle = '#c9a24a'; c.lineWidth = 3; c.strokeRect(10, 140, 108, 78);
            c.fillStyle = '#7a1f3d'; c.font = '800 30px "PT Serif"'; c.textAlign = 'center'; c.fillText('ГУМ', 64, 190);
        });
        const am = new THREE.MeshStandardMaterial({ map: atlas, roughness: 0.55 });
        const region = (geo, u0, u1, v0, v1) => { const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, u0 + (u1 - u0) * uv.getX(i), v0 + (v1 - v0) * uv.getY(i)); return geo; };
        const mon = new THREE.Group(); mon.position.set(-w * 0.28, y0, -0.06); mon.rotation.y = PI + 0.15; g.add(mon);
        mbB(mon, 0.34, 0.22, 0.025, dunkel, 0, 0.27, 0); netz(region(new THREE.PlaneGeometry(0.31, 0.19), 0, 0.5, 0.5, 1), am, 0, 0.27, 0.0135, mon).castShadow = false;
        mbZ(mon, 0.012, 0.13, dunkel, 0, 0.0, 0, 8); mbZ(mon, 0.09, 0.012, dunkel, 0, 0, 0, 16);
        const term = new THREE.Group(); term.position.set(w * 0.3, y0 + 0.012, d * 0.22); term.rotation.y = -0.2; g.add(term);
        mbB(term, 0.1, 0.022, 0.15, dunkel, 0, 0.0, 0);
        const tf = netz(region(new THREE.PlaneGeometry(0.092, 0.142), 0.5, 1, 0.5, 1), am, 0, 0.0125, 0, term); tf.rotation.x = -PI / 2; tf.castShadow = false;
        mbB(g, 0.18, 0.07, 0.14, dunkel, -w * 0.05, y0 + 0.035, -0.1);
        [[-w * 0.43, 0.05, 0.1], [-w * 0.35, -0.02, -0.15]].forEach(([px, pz, ry]) => {
            const tb = netz(region(quad(0.2, 0.26, 0.1), 0, 0.5, 0, 0.5), am, px, y0 + 0.13, pz, g); tb.rotation.y = ry;
            const hn = netz(rohr([[-0.05, 0.26, 0.0], [-0.04, 0.34, 0.0], [0.04, 0.34, 0.0], [0.05, 0.26, 0.0]], 0.004, { rund: 4, laenge: 12 }), dunkel, px, y0, pz, g); hn.rotation.y = ry;
        });
        netz(new THREE.CylinderGeometry(0.04, 0.045, 0.02, 16), mes, w * 0.12, y0 + 0.01, d * 0.2, g);                                        // Klingel
        netz(kugel(0.03, 0.02, 0.03), mes, w * 0.12, y0 + 0.032, d * 0.2, g);
        mbFertig(g, o);
        const vp = mbWelt(g, 0, 0, -0.62), kp = mbWelt(g, 0, 0, d / 2 + 0.7), ge = mbQ(g, -w * 0.43, y0, -0.2, w * 0.4, y0 + 0.5, d / 2);
        return { g, quader: mbQ(g, -w / 2 - 0.05, 0, -d / 2, w / 2 + 0.05, h, d / 2 + 0.04), quaderGeraet: mbQ(g, -w * 0.28 - 0.2, y0, -0.2, -w * 0.28 + 0.2, y0 + 0.45, 0.1), quaderTerminal: mbQ(g, w * 0.3 - 0.07, y0, d * 0.22 - 0.09, w * 0.3 + 0.07, y0 + 0.03, d * 0.22 + 0.09), quaderTueten: mbQ(g, -w * 0.5, y0, -0.2, -w * 0.28, y0 + 0.5, 0.2), oben: y0, verkaeufer: { x: vp.x, z: vp.z, ry: o.ry || 0 }, kunde: { x: kp.x, z: kp.z } };
    };

    // ------------------------------------------------------------------ weitere Möbel
    M.podium = function (o = {}) {
        const { r = 0, w = 1.6, d = 1.6, h = 0.25, farbe = '#efe7d8', rand = 'messing' } = o, g = mbGruppe(o);
        const mat = mbSt(farbe, 0.5), rm = rand === 'messing' ? mMessing() : mat;
        if (r) {
            mbZ(g, r, h - 0.02, mat, 0, 0, 0, 40); mbZ(g, r + 0.012, 0.02, rm, 0, h - 0.02, 0, 40);
            if (o.stufe) mbZ(g, r + 0.25, 0.1, mat, 0, 0, 0, 40);
        } else {
            mbB(g, w, h - 0.02, d, mat, 0, (h - 0.02) / 2, 0); mbB(g, w + 0.024, 0.02, d + 0.024, rm, 0, h - 0.01, 0);
            mbB(g, w + 0.0, 0.012, d + 0.0, rm, 0, 0.1, 0);
        }
        mbFertig(g, o);
        const R = r || Math.max(w, d) / 2;
        return { g, oben: h, quader: mbQ(g, -(r || w / 2), 0, -(r || d / 2), r || w / 2, h, r || d / 2) };
    };
    M.hocker = function (o = {}) {
        const { r = 0.2, h = 0.42, farbe = '#7a1f3d' } = o, g = mbGruppe(o), holz = mbHolz('#3a2416', 'v', 0.4);
        const pr = [[0.001, h], [r * 0.95, h], [r, h - 0.03], [r * 0.98, h - 0.1], [r * 0.9, h - 0.12], [0.001, h - 0.12]].map(([a, y]) => new THREE.Vector2(a, y));
        netz(new THREE.LatheGeometry(pr, 22), mbSt(farbe, 0.95), 0, 0, 0, g);
        for (let i = 0; i < 4; i++) { const a = i * PI / 2 + PI / 4, l = netz(new THREE.CylinderGeometry(0.017, 0.026, h - 0.1, 8), holz, Math.cos(a) * r * 0.62, (h - 0.1) / 2, Math.sin(a) * r * 0.62, g); l.rotation.set(Math.sin(a) * 0.1, 0, -Math.cos(a) * 0.1); }
        mbFertig(g, o);
        return { g, sitzhoehe: h, quader: mbQ(g, -r, 0, -r, r, h, r) };
    };
    M.bank = function (o = {}) {
        const { w = 1.4, d = 0.5, h = 0.46, farbe = '#7a1f3d' } = o, g = mbGruppe(o), holz = mbHolz('#3a2416', 'v', 0.4);
        netz(platte(rundRect(w, d, 0.06), 0.14, { bevel: 0.05 }), mbSt(farbe, 0.95), 0, h - 0.12, 0, g).rotation.x = -PI / 2;
        mbB(g, w - 0.06, 0.05, d - 0.06, holz, 0, h - 0.2, 0);
        [-1, 1].forEach(a => [-1, 1].forEach(c2 => mbZ(g, 0.02, h - 0.2, holz, a * (w / 2 - 0.06), 0, c2 * (d / 2 - 0.06), 8, 0.03)));
        mbFertig(g, o);
        return { g, sitzhoehe: h, quader: mbQ(g, -w / 2, 0, -d / 2, w / 2, h, d / 2) };
    };
    // Leuchten: nur gemalte/leuchtende Flächen, kein Licht im Gerüst. typ: 'haenge' (Kugel an Kette), 'steh', 'tisch'
    M.lampe = function (o = {}) {
        const { typ = 'haenge', hoehe = 3.5, farbe = 0xfff0cf } = o, g = mbGruppe(typ === 'haenge' ? { ...o, y: 0 } : o), mes = mMessing();
        const glow = fix('lampe-glow', () => new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 2.2, 1.9) }));
        if (typ === 'haenge') {
            const y = o.y ?? 2.5, bis = o.decke ?? hoehe;
            mbB(g, 0.006, bis - y, 0.006, mes, 0, y + (bis - y) / 2, 0, false);
            netz(kugel(0.2, 0.2, 0.2, 18, 12), glow, 0, y, 0, g).castShadow = false;
            mbZ(g, 0.07, 0.05, mes, 0, y + 0.18, 0, 14, 0.045); mbZ(g, 0.06, 0.04, mes, 0, y - 0.22, 0, 14, 0.03);
        } else if (typ === 'steh') {
            const hh = o.h ?? 1.65;
            mbZ(g, 0.17, 0.03, mes, 0, 0, 0, 24, 0.15); mbZ(g, 0.015, hh, mes, 0, 0.03, 0, 10);
            const sh = netz(new THREE.CylinderGeometry(0.14, 0.2, 0.26, 22, 1, true), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.9, 1.7, 1.4), side: THREE.DoubleSide }), 0, hh + 0.05, 0, g); sh.castShadow = false;
            mbZ(g, 0.2, 0.012, mes, 0, hh - 0.08, 0, 22, 0.2).castShadow = false;
        } else {
            mbZ(g, 0.08, 0.02, mes, 0, 0, 0, 16); mbZ(g, 0.01, 0.2, mes, 0, 0.02, 0, 8);
            netz(new THREE.CylinderGeometry(0.08, 0.12, 0.14, 18, 1, true), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.9, 1.7, 1.4), side: THREE.DoubleSide }), 0, 0.3, 0, g).castShadow = false;
        }
        mbFertig(g, o);
        return { g };
    };
    M.vitrine = function (o = {}) {
        const { w = 0.9, d = 0.45, h = 1.9, farbe = '#3a2416', faecher = 3 } = o, g = mbGruppe(o), holz = mbHolz(farbe, 'v', 0.4), mes = mMessing();
        mbB(g, w, 0.18, d, holz, 0, 0.09, 0); mbB(g, w, 0.1, d, holz, 0, h - 0.05, 0);
        [-1, 1].forEach(a => [-1, 1].forEach(c2 => mbB(g, 0.035, h - 0.28, 0.035, mes, a * (w / 2 - 0.0175), 0.18 + (h - 0.28) / 2, c2 * (d / 2 - 0.0175))));
        mbB(g, w - 0.04, h - 0.28, 0.01, mbSt(0x2a1c20, 0.6), 0, 0.18 + (h - 0.28) / 2, -d / 2 + 0.005, false);
        const glasMat = mbSt(0xcfe3e6, 0.05, 0.3), plaetze = [];
        for (let i = 0; i < faecher; i++) {
            const y = 0.18 + (h - 0.28) * (i + (i ? 0 : 0.0)) / faecher + (i ? 0 : 0.0);
            if (i > 0) mbB(g, w - 0.05, 0.012, d - 0.04, glasMat, 0, y, 0);
            const p = mbWelt(g, 0, y + 0.006, 0); plaetze.push({ x: p.x, y: p.y, z: p.z, breite: w - 0.08, tiefe: d - 0.08 });
        }
        mbFertig(g, o);
        return { g, fach: plaetze, quader: mbQ(g, -w / 2, 0, -d / 2, w / 2, h, d / 2) };
    };

    // ======================================================================== GUM-Bauteile, Wand, Boden, Säule
    // Sandstein: Quaderschichten, 2,4 m je Bild (Textur wiederholt sich)
    function mbStein(farbe = '#fff3dc', rau = 0.85) {
        return mbEinmal(`stein ${hex(farbe)}`, () => {
            const t = k.bild('mb-sandstein', 512, 512, (c, w, h) => {
                c.fillStyle = '#e6d9bf'; c.fillRect(0, 0, w, h);
                const reihen = 4, rh = h / reihen;
                for (let r = 0; r < reihen; r++) {
                    const bl = [140, 190, 110, 72]; let x = -(r * 61) % 200;
                    while (x < w) {
                        const bw = 110 + rnd() * 130;
                        c.fillStyle = `rgba(${150 + rnd() * 60},${120 + rnd() * 40},${70 + rnd() * 30},${0.06 + rnd() * 0.14})`; c.fillRect(x, r * rh, bw, rh);
                        c.fillStyle = 'rgba(70,55,35,.45)'; c.fillRect(x - 1, r * rh, 2, rh);
                        x += bw;
                    }
                    c.fillStyle = 'rgba(70,55,35,.5)'; c.fillRect(0, r * rh - 1, w, 2.5);
                    c.fillStyle = 'rgba(255,250,235,.35)'; c.fillRect(0, r * rh + 2, w, 2);
                }
                for (let i = 0; i < 1800; i++) { c.globalAlpha = 0.05 + rnd() * 0.1; c.fillStyle = i % 2 ? '#7a6445' : '#fff6e0'; c.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 3, 1 + rnd() * 2); }
                c.globalAlpha = 1;
            }, { kacheln: [1, 1] });
            return new THREE.MeshStandardMaterial({ map: t, color: hex(farbe), roughness: rau });
        });
    }
    const mbUvSkala = (geo, sx, sy) => { const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * sx, uv.getY(i) * sy); return geo; };
    // Öffnung mit Rundbogen als Pfad (absolute x, y)
    function mbBogenPfad(a, b, y0, yS, bogenH) {
        const p = new THREE.Path(), cx = (a + b) / 2, hw = (b - a) / 2;
        p.moveTo(a, y0); p.lineTo(b, y0); p.lineTo(b, yS);
        for (let i = 1; i <= 16; i++) { const th = i / 16 * PI; p.lineTo(cx + hw * Math.cos(th), yS + bogenH * Math.sin(th)); }
        p.lineTo(a, y0);
        return p;
    }
    function mbBogenPunkte(a, b, yS, bogenH, n = 18) { const pts = [], cx = (a + b) / 2, hw = (b - a) / 2; for (let i = 0; i <= n; i++) { const th = i / n * PI; pts.push([cx + hw * Math.cos(th), yS + bogenH * Math.sin(th), 0]); } return pts; }

    // Gemalte Passage hinter den Fenstern: zweistöckige Galerien, Glasdach, warmes Licht
    function mbPassage() {
        return k.bild('mb-gum-passage', 2048, 640, (c, W, H) => {
            const sky = c.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, '#cfe4f2'); sky.addColorStop(0.32, '#eef5f8'); sky.addColorStop(0.34, '#e8d9b8'); sky.addColorStop(1, '#cdb88f');
            c.fillStyle = sky; c.fillRect(0, 0, W, H);
            // Glasdach mit Stahlbögen
            c.strokeStyle = 'rgba(70,78,88,.55)'; c.lineWidth = 3;
            for (let x = -60; x < W + 120; x += 128) { c.beginPath(); c.moveTo(x, 205); c.quadraticCurveTo(x + 64, 40, x + 128, 205); c.stroke(); }
            c.lineWidth = 1.5; for (let y = 60; y < 205; y += 36) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); }
            for (let x = 0; x < W; x += 64) { c.beginPath(); c.moveTo(x, 40); c.lineTo(x, 205); c.stroke(); }
            // Galerien: zwei Etagen mit Bögen
            const etagen = [[210, 360], [370, 560]];
            etagen.forEach(([y0, y1], e) => {
                c.fillStyle = e ? '#d8c39a' : '#d3bc90'; c.fillRect(0, y0, W, y1 - y0);
                for (let x = 0; x < W; x += 112) {
                    const hh = y1 - y0 - 26;
                    c.fillStyle = e ? '#5a4a36' : '#493a2a'; c.beginPath(); c.moveTo(x + 14, y1 - 8); c.lineTo(x + 14, y0 + 40); c.quadraticCurveTo(x + 14, y0 + 6, x + 56, y0 + 6); c.quadraticCurveTo(x + 98, y0 + 6, x + 98, y0 + 40); c.lineTo(x + 98, y1 - 8); c.fill();
                    const g2 = c.createLinearGradient(0, y0, 0, y1); g2.addColorStop(0, 'rgba(255,214,150,.95)'); g2.addColorStop(1, 'rgba(255,190,110,.85)');
                    c.fillStyle = g2; c.beginPath(); c.moveTo(x + 22, y1 - 8); c.lineTo(x + 22, y0 + 42); c.quadraticCurveTo(x + 22, y0 + 14, x + 56, y0 + 14); c.quadraticCurveTo(x + 90, y0 + 14, x + 90, y0 + 42); c.lineTo(x + 90, y1 - 8); c.fill();
                    c.fillStyle = 'rgba(90,60,40,.55)'; c.fillRect(x + 54, y0 + 14, 3, hh);       // Sprosse
                    if (rnd() > 0.45) { c.fillStyle = 'rgba(40,30,28,.8)'; const px = x + 36 + rnd() * 40; c.beginPath(); c.arc(px, y1 - 52, 7, 0, 7); c.fill(); c.fillRect(px - 7, y1 - 46, 14, 38); }   // Passant
                }
                c.fillStyle = '#b79c6c'; c.fillRect(0, y1 - 2, W, 10);                         // Brüstungsband
                for (let x = 0; x < W; x += 16) { c.fillStyle = '#8a7048'; c.fillRect(x + 4, y1 + 2, 4, 14); }
            });
            // Eisenbrücken
            [[300, 305, 520], [980, 305, 520], [1600, 305, 520]].forEach(([x, y]) => { c.fillStyle = '#2f3338'; c.fillRect(x, y, 300, 12); c.strokeStyle = '#2f3338'; c.lineWidth = 3; c.beginPath(); c.moveTo(x, y + 12); c.quadraticCurveTo(x + 150, y + 40, x + 300, y + 12); c.stroke(); for (let q = 0; q <= 300; q += 20) { c.beginPath(); c.moveTo(x + q, y); c.lineTo(x + q, y - 28); c.stroke(); } c.beginPath(); c.moveTo(x, y - 28); c.lineTo(x + 300, y - 28); c.stroke(); });
            // Boden / Läufer
            c.fillStyle = '#c9b78f'; c.fillRect(0, 575, W, 65);
            for (let x = 0; x < W; x += 64) { c.fillStyle = (x / 64) % 2 ? 'rgba(160,130,90,.35)' : 'rgba(255,255,240,.3)'; c.fillRect(x, 575, 64, 65); }
            // Leuchten
            for (let x = 40; x < W; x += 256) { c.fillStyle = '#fff6d8'; c.beginPath(); c.arc(x, 250, 9, 0, 7); c.fill(); const gl = c.createRadialGradient(x, 250, 4, x, 250, 70); gl.addColorStop(0, 'rgba(255,240,190,.55)'); gl.addColorStop(1, 'rgba(255,240,190,0)'); c.fillStyle = gl; c.fillRect(x - 70, 180, 140, 140); }
            // Menschen unten
            for (let i = 0; i < 26; i++) { const x = 20 + rnd() * (W - 40), hgt = 66 + rnd() * 16; c.fillStyle = ['#5a3a3a', '#2f3b52', '#4a5a4a', '#6b5a48', '#3a3a3a', '#7a4a5a'][i % 6]; c.beginPath(); c.ellipse(x, 600 - hgt * 0.55, 11, hgt * 0.42, 0, 0, 7); c.fill(); c.fillStyle = '#d7b18f'; c.beginPath(); c.arc(x, 600 - hgt * 1.0, 7, 0, 7); c.fill(); }
        }, { aniso: 4 });
    }

    // M.gumFront({ x1, x2, z, tuer: [a, b], fenster: [[a, b], …], H, aussen, band }) – Außen = +z.
    M.gumFront = function (o = {}) {
        const { x1 = -8.5, x2 = 8.5, z = 6.5, tuer = null, fenster = [], H = 4.6, tiefe = 0.45, sockelH = 0.5, passage = true, abstandAussen = 8 } = o;
        const g = new THREE.Group(); g.position.set(0, 0, z);
        const stein = mbStein(), mes = mMessing(), fh = o.fensterH ?? H * 0.74, th = o.tuerH ?? fh + 0.15;
        const shape = new THREE.Shape([[x1, 0], [x2, 0], [x2, H], [x1, H]].map(p => new THREE.Vector2(p[0], p[1])));
        const oeff = [];
        fenster.forEach(([a, b]) => oeff.push({ a, b, y0: sockelH + 0.2, typ: 'fenster', top: fh }));
        if (tuer) oeff.push({ a: tuer[0], b: tuer[1], y0: 0, typ: 'tuer', top: th });
        oeff.forEach(e => { const bh = Math.min((e.b - e.a) * 0.42, 1.1); e.bogenH = bh; e.yS = e.top - bh; shape.holes.push(mbBogenPfad(e.a, e.b, e.y0, e.yS, bh)); });
        const wg = platte(shape, tiefe, { bevel: 0 });
        mbUvSkala(wg, (x2 - x1) / 2.4, H / 2.4);
        // nur der Rahmen der Platte braucht Maß: uv von platte = 0…1 über die Box
        netz(wg, stein, 0, 0, 0, g);
        // Sockel und Gesims (nach außen vorspringend)
        netz(mbUvSkala(quad(x2 - x1 + 0.2, 0.32, 0.12), (x2 - x1) / 2.4, 0.15), stein, (x1 + x2) / 2, 0.16, tiefe / 2 + 0.05, g);
        netz(mbUvSkala(quad(x2 - x1 + 0.3, 0.26, 0.5), (x2 - x1) / 2.4, 0.12), stein, (x1 + x2) / 2, H - 0.13, 0.05, g);
        netz(mbUvSkala(quad(x2 - x1 + 0.3, 0.1, 0.6), (x2 - x1) / 2.4, 0.05), stein, (x1 + x2) / 2, H - 0.31, 0.05, g);
        // Rahmen aus Messing: Bogen, Pfosten, Kämpfer, Sprossen
        const gm = [];
        oeff.forEach(e => {
            const cx = (e.a + e.b) / 2, br = e.b - e.a, zf = tiefe / 2 - 0.05;
            gm.push(setze(rohr(mbBogenPunkte(e.a + 0.02, e.b - 0.02, e.yS, e.bogenH - 0.02, 16), 0.016, { rund: 6, laenge: 24 }), 0, 0, zf));
            gm.push(setze(quad(0.04, e.yS - e.y0, 0.05), e.a + 0.02, (e.yS + e.y0) / 2, zf), setze(quad(0.04, e.yS - e.y0, 0.05), e.b - 0.02, (e.yS + e.y0) / 2, zf));
            if (e.typ === 'fenster') {
                gm.push(setze(quad(br, 0.06, 0.07), cx, e.y0 + 0.03, zf));
                const nt = Math.max(1, Math.round(br / 1.5) - 1);
                for (let i = 1; i <= nt; i++) gm.push(setze(quad(0.025, e.yS - e.y0 + e.bogenH * 0.8, 0.04), e.a + br * i / (nt + 1), (e.yS + e.y0) / 2 + e.bogenH * 0.4, zf));
                gm.push(setze(quad(br - 0.04, 0.025, 0.04), cx, e.y0 + (e.yS - e.y0) * 0.72, zf));
            } else {
                gm.push(setze(quad(br, 0.035, 0.07), cx, 0.0175, zf));
                gm.push(setze(quad(br - 0.04, 0.03, 0.05), cx, e.yS - 0.1, zf));
            }
        });
        if (gm.length) netz(vereine(gm), mes, 0, 0, 0, g);
        // Schaufensterbänke/Podeste hinter dem Glas (Schaufenstersockel, innen)
        // Namensband innen
        if (o.band) { const s = M.schild(o.band, o.bandFarbe || '#efe3c8', { x: (x1 + x2) / 2, y: H - 0.62, z: -tiefe / 2 - 0.02, ry: PI, w: Math.min(6, (x2 - x1) * 0.5), h: 0.4, schrift: o.bandSchrift || '#7a1f3d', eltern: g, schriftart: '700 {p}px "PT Serif"' }); }
        // Außenseite: Boden, gemalte Passage
        if (passage) {
            const bm = new THREE.MeshStandardMaterial({ map: k.bild('mb-gum-boden', 256, 256, (c, w, h) => { for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { c.fillStyle = (i + j) % 2 ? '#d9cdb6' : '#b8a98d'; c.fillRect(i * 64, j * 64, 64, 64); } for (let i = 0; i < 500; i++) { c.globalAlpha = 0.1; c.fillStyle = '#6a5d48'; c.fillRect(rnd() * w, rnd() * h, 3, 2); } c.globalAlpha = 1; }, { kacheln: [1, 1] }), roughness: 0.55 });
            const br = x2 - x1 + 14;
            const bg = new THREE.PlaneGeometry(br, abstandAussen + 0.5); mbUvSkala(bg, br / 3, abstandAussen / 3);
            const bd = new THREE.Mesh(bg, bm); bd.rotation.x = -PI / 2; bd.position.set((x1 + x2) / 2, 0.001, tiefe / 2 + abstandAussen / 2); bd.receiveShadow = true; g.add(bd);
            const hw = br * 1.1, hh2 = hw * 640 / 2048;
            const ruck = new THREE.Mesh(new THREE.PlaneGeometry(hw, hh2), new THREE.MeshBasicMaterial({ map: mbPassage(), color: 0xeeeeee, side: THREE.FrontSide }));
            ruck.rotation.y = PI; ruck.position.set((x1 + x2) / 2, hh2 / 2 - 0.35, tiefe / 2 + abstandAussen); ruck.castShadow = false; g.add(ruck);
            const dach = new THREE.Mesh(new THREE.PlaneGeometry(br, abstandAussen), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.1, 1.15, 1.2) }));
            dach.rotation.x = PI / 2; dach.position.set((x1 + x2) / 2, Math.max(H + 1.5, hh2 - 0.35), tiefe / 2 + abstandAussen / 2); dach.castShadow = false; g.add(dach);
        }
        ablegen(g, o);
        // Rückgabe: massive Teile (für k.hindernis/k.sperre) und die Öffnungen
        const tl = tuer ? [tuer[0], tuer[1]] : null, stuecke = [];
        if (tl) { if (tl[0] > x1) stuecke.push([x1, tl[0]]); if (tl[1] < x2) stuecke.push([tl[1], x2]); } else stuecke.push([x1, x2]);
        const hz1 = z - tiefe / 2, hz2 = z + tiefe / 2;
        return {
            g, z, innen: z - tiefe / 2, aussen: z + tiefe / 2, H,
            quader: new THREE.Box3(new THREE.Vector3(x1, 0, hz1), new THREE.Vector3(x2, H, hz2)),
            hindernisse: stuecke.map(([a, b]) => [a, hz1, b, hz2]),
            fenster: oeff.filter(e => e.typ === 'fenster').map(e => ({ x1: e.a, x2: e.b, quader: new THREE.Box3(new THREE.Vector3(e.a, e.y0, hz1), new THREE.Vector3(e.b, e.top, hz2)) })),
            tuer: tl ? { x1: tl[0], x2: tl[1], mitte: (tl[0] + tl[1]) / 2, hoehe: th, quader: new THREE.Box3(new THREE.Vector3(tl[0], 0, hz1), new THREE.Vector3(tl[1], th, hz2)) } : null,
            pfeiler: (() => { const s = [], xs = oeff.map(e => [e.a, e.b]).sort((a, b) => a[0] - b[0]); let p = x1; xs.forEach(([a, b]) => { if (a > p + 0.05) s.push(new THREE.Box3(new THREE.Vector3(p, 0, hz1), new THREE.Vector3(a, H, hz2))); p = b; }); if (p < x2) s.push(new THREE.Box3(new THREE.Vector3(p, 0, hz1), new THREE.Vector3(x2, H, hz2))); return s; })(),
            ueberOeffnung: oeff.map(e => new THREE.Box3(new THREE.Vector3(e.a, e.top, hz1), new THREE.Vector3(e.b, H, hz2))),
        };
    };

    // M.gumDecke({ x1, x2, z1, z2, H, rise, abstand }) – Glastonne über dem Raum (Bögen in x-Richtung gespannt, Rippen alle `abstand` in z)
    M.gumDecke = function (o = {}) {
        const { x1 = -8.5, x2 = 8.5, z1 = -6.5, z2 = 6.5, H = 4.6, rise = 1.7, abstand = 1.9 } = o;
        const g = new THREE.Group(), stahl = fix('gum-stahl', () => stoff(0x2c3036, 0.45, 0.7)), cx = (x1 + x2) / 2, hw = (x2 - x1) / 2;
        const arc = (n) => { const p = []; for (let i = 0; i <= n; i++) { const th = PI - i / n * PI; p.push([cx + hw * Math.cos(th), H + rise * Math.sin(th)]); } return p; };
        const nR = Math.max(2, Math.round((z2 - z1) / abstand)), rippen = [];
        const ap = arc(26);
        for (let i = 0; i <= nR; i++) {
            const zz = z1 + (z2 - z1) * i / nR;
            rippen.push(rohr(ap.map(p => [p[0], p[1] - 0.04, zz]), 0.034, { rund: 6, laenge: 40 }));
            for (let q = 2; q < ap.length - 2; q += 4) rippen.push(setze(kugel(0.045, 0.045, 0.045, 6, 5), ap[q][0], ap[q][1] - 0.04, zz));
        }
        const pfetten = [];                                      // Pfetten längs z
        for (let q = 2; q < ap.length - 2; q += 3) pfetten.push(setze(quad(0.04, 0.04, z2 - z1), ap[q][0], ap[q][1] - 0.09, (z1 + z2) / 2));
        if (o.zugstangen !== false) for (let i = 1; i < nR; i += 2) { const zz = z1 + (z2 - z1) * i / nR; const r = setze(new THREE.CylinderGeometry(0.009, 0.009, x2 - x1, 6), cx, H + rise * 0.25, zz, 0, 0, PI / 2); rippen.push(r); }
        netz(vereine(rippen.concat(pfetten)), stahl, 0, 0, 0, g).castShadow = false;
        // Glasfläche: ein Gitter über die Tonne, hell, ohne Schatten
        const nu = 40, nv = 12, pos = [], uv = [], idx = [], ps = arc(nu), len = [0];
        for (let i = 1; i < ps.length; i++) len.push(len[i - 1] + Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]));
        for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { pos.push(ps[i][0], ps[i][1] - 0.01, z1 + (z2 - z1) * j / nv); uv.push(len[i] / 0.62, (z2 - z1) * j / nv / 0.62); }
        for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = j * (nu + 1) + i, b = a + 1, c2 = a + nu + 1, d = c2 + 1; idx.push(a, c2, b, b, c2, d); }
        const gg = new THREE.BufferGeometry(); gg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); gg.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); gg.setIndex(idx); gg.computeVertexNormals();
        const glas = new THREE.MeshBasicMaterial({ map: k.bild('mb-gum-glas', 128, 128, (c, w, h) => { const gr = c.createLinearGradient(0, 0, w, h); gr.addColorStop(0, '#f4f9fc'); gr.addColorStop(1, '#dcebf5'); c.fillStyle = gr; c.fillRect(0, 0, w, h); c.strokeStyle = 'rgba(60,68,78,.9)'; c.lineWidth = 5; c.strokeRect(0, 0, w, h); c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 2; c.beginPath(); c.moveTo(18, h - 18); c.lineTo(w - 30, 24); c.stroke(); }, { kacheln: [1, 1] }), color: new THREE.Color(1.28, 1.3, 1.34), side: THREE.DoubleSide });
        const gn = netz(gg, glas, 0, 0, 0, g); gn.castShadow = false; gn.receiveShadow = false;
        // Gesims rundum an der Oberkante der Wände
        const ges = mbSt(0xefe8d8, 0.8);
        [[cx, H - 0.1, z1 + 0.15, x2 - x1, 0.2, 0.3], [cx, H - 0.1, z2 - 0.15, x2 - x1, 0.2, 0.3], [x1 + 0.15, H - 0.1, (z1 + z2) / 2, 0.3, 0.2, z2 - z1], [x2 - 0.15, H - 0.1, (z1 + z2) / 2, 0.3, 0.2, z2 - z1]].forEach(([a, b, c2, w, h, d]) => { const n = netz(quad(w, h, d), ges, a, b, c2, g); n.castShadow = false; });
        ablegen(g, o);
        return { g, oben: H + rise, rise };
    };

    // M.wand({ x1, z1, x2, z2, H, stil: 'damen'|'herren', oeffnungen: [[a, b, hoehe]], dicke, farbe }) – (x1,z1)→(x2,z2) ist die Mittellinie;
    // die Schauseite liegt links der Richtung, von oben gesehen (Nordwand West→Ost zeigt nach Süden, Ostwand Nord→Süd nach Westen,
    // Südwand Ost→West nach Norden, Westwand Süd→Nord nach Osten). a, b = Abstand vom Anfang.
    function mbWandTex(stil, H, farbe) {
        const pw = 1.6, W = 512, Hp = Math.round(512 * H / pw);
        return k.bild(`mb-wand ${stil} ${H} ${farbe || ''}`, W, Hp, (c, w, h) => {
            const m = h / H, y = (hm) => h - hm * m;                      // Höhe in m → Bildpunkt
            if (stil === 'herren') {
                const holz = '#5a371f', tapete = farbe || '#2d4673';
                c.fillStyle = tapete; c.fillRect(0, 0, w, h);
                for (let x = 0; x < w; x += 16) { c.fillStyle = 'rgba(190,210,255,.13)'; c.fillRect(x, 0, 2, h); }
                for (let i = 0; i < 400; i++) { c.globalAlpha = 0.05; c.fillStyle = '#9fb3d8'; c.fillRect(rnd() * w, rnd() * y(1.1), 2, 2); } c.globalAlpha = 1;
                // Täfelung
                c.fillStyle = holz; c.fillRect(0, y(1.05), w, y(0) - y(1.05));
                for (let i = 0; i < 160; i++) { c.globalAlpha = 0.12 + rnd() * 0.18; c.fillStyle = i % 2 ? '#2e1a0c' : '#8a5e38'; c.fillRect(0, y(1.05) + rnd() * (y(0) - y(1.05)), w, 1 + rnd()); } c.globalAlpha = 1;
                [[0.06, 0.74], [0.8, 1.54]].forEach(([a, b]) => { });
                for (let p = 0; p < 2; p++) { const px = 28 + p * (w / 2), pwid = w / 2 - 56; c.strokeStyle = 'rgba(0,0,0,.45)'; c.lineWidth = 3; c.strokeRect(px, y(0.9), pwid, y(0.18) - y(0.9)); c.strokeStyle = 'rgba(255,220,170,.28)'; c.lineWidth = 1.5; c.strokeRect(px + 4, y(0.9) + 4, pwid - 8, y(0.18) - y(0.9) - 8); }
                c.fillStyle = '#3a2010'; c.fillRect(0, y(0.1), w, y(0) - y(0.1)); c.fillStyle = 'rgba(255,200,130,.25)'; c.fillRect(0, y(0.1), w, 2);
                c.fillStyle = '#6b4528'; c.fillRect(0, y(1.12), w, y(1.04) - y(1.12)); c.fillStyle = '#c9a24a'; c.fillRect(0, y(1.045), w, 4);
                c.fillStyle = '#c9a24a'; c.fillRect(0, y(2.5), w, 2.5);
                c.fillStyle = '#4a2c18'; c.fillRect(0, 0, w, y(H - 0.28)); c.fillStyle = '#c9a24a'; c.fillRect(0, y(H - 0.28) - 2, w, 3);
            } else {
                const beere = farbe || '#8a2a4c', tap = '#ecd0cd';
                c.fillStyle = tap; c.fillRect(0, 0, w, h);
                // Damast: Blüten in Rautenraster
                for (let r = 0; r * 64 < h; r++) for (let q = 0; q < 8; q++) {
                    const cx = q * 64 + (r % 2 ? 32 : 0), cy = r * 64 + 32; c.fillStyle = 'rgba(255,255,255,.4)';
                    c.beginPath(); c.ellipse(cx, cy, 9, 18, 0, 0, 7); c.fill(); c.beginPath(); c.ellipse(cx, cy, 18, 9, 0, 0, 7); c.fill();
                    c.fillStyle = 'rgba(170,100,110,.22)'; c.beginPath(); c.arc(cx, cy, 5, 0, 7); c.fill();
                    c.strokeStyle = 'rgba(170,100,110,.2)'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(cx - 32, cy - 32); c.lineTo(cx, cy - 12); c.moveTo(cx + 32, cy - 32); c.lineTo(cx, cy - 12); c.stroke();
                }
                // Paneele unten
                c.fillStyle = beere; c.fillRect(0, y(1.0), w, y(0) - y(1.0));
                for (let p = 0; p < 2; p++) { const px = 26 + p * (w / 2), pwid = w / 2 - 52; const g1 = c.createLinearGradient(0, y(0.9), 0, y(0.16)); g1.addColorStop(0, 'rgba(255,255,255,.1)'); g1.addColorStop(1, 'rgba(0,0,0,.14)'); c.fillStyle = g1; c.fillRect(px, y(0.88), pwid, y(0.16) - y(0.88)); c.strokeStyle = '#f2e6d0'; c.lineWidth = 3; c.strokeRect(px, y(0.88), pwid, y(0.16) - y(0.88)); c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 1.5; c.strokeRect(px + 7, y(0.88) + 7, pwid - 14, y(0.16) - y(0.88) - 14); }
                c.fillStyle = '#efe4d0'; c.fillRect(0, y(0.12), w, y(0) - y(0.12)); c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(0, y(0.12), w, 2);
                c.fillStyle = '#f2e6d0'; c.fillRect(0, y(1.08), w, y(0.98) - y(1.08)); c.fillStyle = '#d3b062'; c.fillRect(0, y(1.0), w, 3); c.fillStyle = 'rgba(0,0,0,.2)'; c.fillRect(0, y(0.98), w, 3);
                c.fillStyle = '#f2e6d0'; c.fillRect(0, 0, w, y(H - 0.24)); c.fillStyle = '#d3b062'; c.fillRect(0, y(H - 0.24) - 2, w, 3);
                c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(0, y(H - 0.24) + 3, w, 6);
                for (let x = 0; x < w; x += 24) { c.fillStyle = 'rgba(180,140,90,.35)'; c.fillRect(x + 6, y(H - 0.18), 10, 8); }
            }
        }, { kacheln: [1, 1] });
    }
    M.wand = function (o = {}) {
        const { x1 = -8.5, z1 = -6.5, x2 = 8.5, z2 = -6.5, H = 3.6, stil = 'damen', dicke = 0.12, oeffnungen = [] } = o;
        const f = mbRahmen(x1, z1, x2, z2), g = f.g, L = f.L, pw = 1.6;
        const front = new THREE.MeshStandardMaterial({ map: mbWandTex(stil, H, o.farbe), roughness: 0.85 });
        const plain = mbSt(stil === 'herren' ? 0x3b2a1e : 0xe9ddc9, 0.9);
        const teile = [], segs = [];
        const op = oeffnungen.map(([a, b, h = 2.3]) => ({ a, b, h })).sort((p, q) => p.a - q.a);
        let p = 0;
        op.forEach(e => { if (e.a > p + 0.01) teile.push({ a: p, b: e.a, y0: 0, y1: H }); if (e.h < H) teile.push({ a: e.a, b: e.b, y0: e.h, y1: H }); p = e.b; });
        if (p < L - 0.01) teile.push({ a: p, b: L, y0: 0, y1: H });
        teile.forEach(t => {
            const bw = t.b - t.a, bh = t.y1 - t.y0, geo = new THREE.BoxGeometry(bw, bh, dicke), uv = geo.attributes.uv, pos = geo.attributes.position;
            for (let i = 16; i < 20; i++) uv.setXY(i, (t.a + bw / 2 + pos.getX(i)) / pw, (t.y0 + bh / 2 + pos.getY(i)) / H);
            netz(geo, [plain, plain, plain, plain, front, plain], -L / 2 + t.a + bw / 2, (t.y0 + t.y1) / 2, 0, g);
            if (t.y0 === 0) segs.push([t.a, t.b]);
        });
        const rahm = stil === 'herren' ? mbHolz('#4a2c18', 'v', 0.45) : mbSt(0xf2e6d0, 0.6);
        op.forEach(e => {                                      // Türrahmen
            mbB(g, 0.06, e.h, dicke + 0.04, rahm, -L / 2 + e.a - 0.03, e.h / 2, 0); mbB(g, 0.06, e.h, dicke + 0.04, rahm, -L / 2 + e.b + 0.03, e.h / 2, 0);
            mbB(g, e.b - e.a + 0.18, 0.08, dicke + 0.05, rahm, -L / 2 + (e.a + e.b) / 2, e.h + 0.04, 0);
        });
        ablegen(g, o);
        const dz = dicke / 2;
        const welt = (a, b) => { const p1 = mbWelt(g, -L / 2 + a, 0, 0), p2 = mbWelt(g, -L / 2 + b, 0, 0); return [Math.min(p1.x, p2.x) - (Math.abs(p1.x - p2.x) < 1e-6 ? dz : 0), Math.min(p1.z, p2.z) - (Math.abs(p1.z - p2.z) < 1e-6 ? dz : 0), Math.max(p1.x, p2.x) + (Math.abs(p1.x - p2.x) < 1e-6 ? dz : 0), Math.max(p1.z, p2.z) + (Math.abs(p1.z - p2.z) < 1e-6 ? dz : 0)]; };
        return { g, laenge: L, vorn: f.vorn, quader: mbQ(g, -L / 2, 0, -dz, L / 2, H, dz), hindernisse: segs.map(([a, b]) => welt(a, b)), segmente: teile.map(t => mbQ(g, -L / 2 + t.a, t.y0, -dz, -L / 2 + t.b, t.y1, dz)) };
    };

    // M.boden({ x1, z1, x2, z2, stil: 'herren' (Fischgrät/Chevron-Parkett) | 'damen' (Steinplatten) }) → { mesh } (einzeln; k.spiegelBoden(mesh) möglich)
    M.boden = function (o = {}) {
        const { x1 = -8.5, z1 = -6.5, x2 = 8.5, z2 = 6.5, stil = 'herren' } = o, kachel = stil === 'herren' ? 1.6 : 1.2;
        const tex = k.bild(`mb-boden ${stil}`, 512, 512, (c, w, h) => {
            if (stil === 'herren') {
                const farben = ['#8a5a35', '#9a6a40', '#7a4c2a', '#a1744a', '#86552f'];
                c.fillStyle = '#4a2c18'; c.fillRect(0, 0, w, h);
                [false, true].forEach(spiegel => {
                    c.save(); c.beginPath(); c.rect(spiegel ? w / 2 : 0, 0, w / 2, h); c.clip();
                    if (spiegel) { c.translate(w, 0); c.scale(-1, 1); }
                    c.rotate(-PI / 4); const bw = 22, bl = 128;
                    for (let v = -h * 1.5, i = 0; v < h * 1.5; v += bw, i++) for (let u = -w * 1.5 + (i % 2) * 64 - 128 * ((i * 3) % 2); u < w * 1.5; u += bl) {
                        c.fillStyle = farben[(rnd() * farben.length) | 0]; c.fillRect(u + 1, v + 1, bl - 2, bw - 2);
                        c.globalAlpha = 0.2; c.fillStyle = '#2a1608'; for (let q = 0; q < 3; q++) c.fillRect(u + 2, v + 3 + q * 6 + rnd() * 3, bl - 4, 1); c.globalAlpha = 1;
                    }
                    c.restore();
                });
                c.fillStyle = 'rgba(40,22,10,.55)'; c.fillRect(w / 2 - 1, 0, 2, h);
            } else {
                for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { c.fillStyle = (i + j) % 2 ? '#e0d2c0' : '#cdb9ad'; c.fillRect(i * w / 2, j * h / 2, w / 2, h / 2); }
                for (let i = 0; i < 1600; i++) { c.globalAlpha = 0.06 + rnd() * 0.1; c.fillStyle = i % 2 ? '#fff' : '#8f7f70'; c.beginPath(); c.arc(rnd() * w, rnd() * h, 1 + rnd() * 6, 0, 7); c.fill(); }
                c.globalAlpha = 0.6; c.fillStyle = '#8d7a6b'; c.fillRect(w / 2 - 1.5, 0, 3, h); c.fillRect(0, h / 2 - 1.5, w, 3); c.fillRect(0, 0, 2, h); c.fillRect(0, 0, w, 2); c.globalAlpha = 1;
            }
        }, { kacheln: [1, 1], aniso: 16 });
        const geo = new THREE.PlaneGeometry(x2 - x1, z2 - z1); mbUvSkala(geo, (x2 - x1) / kachel, (z2 - z1) / kachel);
        const mesh = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: tex, roughness: stil === 'herren' ? 0.42 : 0.35 }));
        mesh.rotation.x = -PI / 2; mesh.position.set((x1 + x2) / 2, 0.002, (z1 + z2) / 2); mesh.receiveShadow = true; mesh.userData.einzeln = true;
        szene.add(mesh);
        return { mesh };
    };

    // M.saeule({ x, z, r, h, stil }) – Säule mit Basis und Kapitell (Sandstein bzw. 'weiss' Stuck)
    M.saeule = function (o = {}) {
        const { r = 0.28, h = 4.2, stil = 'stein' } = o, g = mbGruppe(o), mat = stil === 'weiss' ? mbSt(0xf1ead9, 0.7) : mbStein();
        const pr = [[0.001, 0], [r * 1.5, 0], [r * 1.5, 0.12], [r * 1.25, 0.16], [r * 1.12, 0.22], [r * 1, 0.3], [r * 0.93, h * 0.5], [r * 0.9, h - 0.4], [r * 1.0, h - 0.36], [r * 1.12, h - 0.3], [r * 1.5, h - 0.2], [r * 1.65, h - 0.12], [r * 1.65, h], [0.001, h]].map(([a, y]) => new THREE.Vector2(a, y));
        const lg = new THREE.LatheGeometry(pr, 26); mbUvSkala(lg, 3, h / 2.4);
        netz(lg, mat, 0, 0, 0, g);
        mbFertig(g, o);
        return { g, h, r, quader: mbQ(g, -r * 1.5, 0, -r * 1.5, r * 1.5, h, r * 1.5) };
    };
    return M;
}
