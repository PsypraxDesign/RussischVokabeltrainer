// Supermarkt in 3D – der Raum: Wände, Decke, Licht, Aufstellung, Klickflächen der 23 Wörter, Wege.
// Blick von oben: Norden = −z. Eingang im Süden, links (Westen) Obst und Gemüse, in der Mitte zwei
// Regalreihen mit Kopfregalen (Tee, Saft, Wasser, Eier) und der Brotstand, hinten das Kühlregal,
// hinten rechts die Theke, vorn rechts die Kasse mit dem Ausgang.
// Regel für die Ware: Was ein Wort der Stufen ist (сок, вода́, молоко́ …), steht nur an seiner Klickfläche –
// sonst tippt man beim Hören richtig und bekommt nichts. Alles andere ist benanntes Drumherum (NAMEN).

import { waren } from './raum3d_waren.js';
import { moebel } from './raum3d_moebel.js';

const X1 = -11, X2 = 11, Z1 = -8, Z2 = 8, H = 3.5;

// Benanntes Drumherum: wird beim Entdecken angesagt, gehört aber nicht zum Wortschatz der Stufen
const NAMEN = {
    grechka: ['гре́чка', 'der Buchweizen'], ris: ['рис', 'der Reis'], makarony: ['макаро́ны', 'die Nudeln'], muka: ['мука́', 'das Mehl'],
    sahar: ['са́хар', 'der Zucker'], sol: ['соль', 'das Salz'], maslo_p: ['подсо́лнечное ма́сло', 'das Sonnenblumenöl'],
    goroshek: ['зелёный горо́шек', 'die Erbsen (Sammelwort im Singular)'], kukuruza: ['кукуру́за', 'der Mais'], sgushchenka: ['сгущёнка', 'die gezuckerte Kondensmilch'],
    varenye: ['варе́нье', 'die Konfitüre'], myod: ['мёд', 'der Honig'], ogurtsy_m: ['марино́ванные огурцы́', 'die Gewürzgurken'], kofe: ['ко́фе', 'der Kaffee'],
    pechenye: ['пече́нье', 'die Kekse (Sammelwort im Singular)'], shokolad: ['шокола́д', 'die Schokolade'], shokolad2: ['шокола́д', 'die Schokolade'], konfety: ['конфе́ты', 'die Pralinen, Bonbons'], pryaniki: ['пря́ники', 'die Lebkuchen'],
    kvas: ['квас', 'der Kwas (Brotgetränk)'], limonad: ['лимона́д', 'die Limonade'], mors: ['морс', 'der Mors (Beerengetränk)'], kompot: ['компо́т', 'das Kompott (Fruchtgetränk)'],
    kefir: ['кефи́р', 'der Kefir'], ryazhenka: ['ря́женка', 'die Rjaschenka (gebackene Sauermilch)'], smetana: ['смета́на', 'der Schmand'],
    yogurt: ['йо́гурт', 'der Joghurt'], yogurt2: ['йо́гурт', 'der Joghurt'], tvorog: ['тво́рог', 'der Quark'], maslo_s: ['сли́вочное ма́сло', 'die Butter'],
    syrok: ['сыро́к', 'der Quarkriegel'], sosiski: ['соси́ски', 'die Würstchen'],
    pelmeni: ['пельме́ни', 'die Pelmeni (Teigtaschen mit Fleisch)'], vareniki: ['варе́ники', 'die Wareniki (gefüllte Teigtaschen)'],
    morozhenoe: ['моро́женое', 'das Eis'], ovoshchi_z: ['заморо́женные о́вощи', 'das Tiefkühlgemüse (russisch Plural)'],
    kartoffel: ['карто́фель', 'die Kartoffeln (Sammelwort im Singular)'], zwiebel: ['лук', 'die Zwiebeln (Sammelwort im Singular)'], moehre: ['морко́вь', 'die Möhren (Sammelwort im Singular)'], kohl: ['капу́ста', 'der Kohl'],
    orange: ['апельси́ны', 'die Orangen'], birne: ['гру́ши', 'die Birnen'], paprika: ['пе́рец', 'die Paprika'], melone: ['арбу́зы', 'die Wassermelonen'],
    truhe: ['морози́льник', 'die Tiefkühltruhe'],
};
const name = (sorte) => (NAMEN[sorte] ? { ru: NAMEN[sorte][0], de: NAMEN[sorte][1] } : null);
// wie hoch gestapelt wird
const STAPEL = { goroshek: 2, kukuruza: 2, sgushchenka: 2, tvorog: 3, maslo_s: 4, syrok: 4, yaytsa: 3, pechenye: 3, chay: 2, sosiski: 3, yogurt: 2, yogurt2: 2, smetana: 2, zhvachka: 4, batonchik: 3 };

export default function (k) {
    const { THREE, kiste, netz, stoff, fest, quader } = k;
    const W = waren(k), M = moebel(k, W), S = M.stoffe;
    k.grenzen(X1, Z1, X2, Z2);

    // ------------------------------------------------------------------ Boden, Wände, Decke
    const bodenBild = k.bild('sup-boden', 512, 512, (c) => {
        const toene = ['#d9d4c9', '#d4cfc3', '#dcd7cd', '#d6d1c6'];
        for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { c.fillStyle = toene[i * 2 + j]; c.fillRect(i * 256, j * 256, 256, 256); }
        for (let i = 0; i < 2600; i++) {
            c.globalAlpha = 0.1 + Math.random() * 0.22;
            c.fillStyle = ['#b9b2a4', '#efece4', '#a59d8e', '#c9c2b4'][i % 4];
            c.beginPath(); c.arc(Math.random() * 512, Math.random() * 512, 0.6 + Math.random() * 2.2, 0, 7); c.fill();
        }
        c.globalAlpha = 1; c.fillStyle = '#8f897c';
        [0, 256].forEach(p => { c.fillRect(p - 1.5, 0, 3, 512); c.fillRect(0, p - 1.5, 512, 3); });
        c.fillRect(510.5, 0, 1.5, 512); c.fillRect(0, 510.5, 512, 1.5);
    }, { kacheln: [(X2 - X1) / 1.2, (Z2 - Z1) / 1.2], aniso: 16 });
    const boden = new THREE.Mesh(new THREE.PlaneGeometry(X2 - X1, Z2 - Z1), new THREE.MeshStandardMaterial({ map: bodenBild, roughness: 0.55, envMapIntensity: 0.6 }));
    boden.rotation.x = -Math.PI / 2; boden.receiveShadow = true; boden.userData.einzeln = true;
    k.szene.add(boden);
    k.spiegelBoden(boden, 0.62);

    // Wand: Sockelleiste, helle Fläche, oben das grüne Band des Ladens
    const wandBild = k.bild('sup-wand', 32, 512, (c) => {
        const y = (h) => 512 - h / H * 512;
        c.fillStyle = '#f1ede3'; c.fillRect(0, 0, 32, 512);
        c.fillStyle = '#3f8f5f'; c.fillRect(0, y(3.02), 32, y(2.56) - y(3.02));
        c.fillStyle = '#2f7a4c'; c.fillRect(0, y(2.58), 32, 3);
        c.fillStyle = '#e6e1d5'; c.fillRect(0, y(2.56) + 3, 32, 8);
        c.fillStyle = '#8f949a'; c.fillRect(0, y(0.12), 32, 512 - y(0.12));
    }, { kacheln: [1, 1] });
    const wandMat = new THREE.MeshStandardMaterial({ map: wandBild, roughness: 0.92 });
    // Wandstück von a nach b (am Boden), von y1 bis y2; sichtbar von rechts der Laufrichtung a → b
    function wand(ax, az, bx, bz, y1 = 0, y2 = H) {
        const l = Math.hypot(bx - ax, bz - az);
        const g = new THREE.PlaneGeometry(l, y2 - y1);
        const uv = g.attributes.uv;
        for (let i = 0; i < uv.count; i++) uv.setY(i, (y1 + uv.getY(i) * (y2 - y1)) / H);
        const n = netz(g, wandMat, (ax + bx) / 2, (y1 + y2) / 2, (az + bz) / 2);
        n.rotation.y = Math.atan2(-(bz - az), bx - ax);
        n.castShadow = false;
        return n;
    }
    wand(X1, Z1, X2, Z1);                       // Norden
    wand(X2, Z1, X2, Z2);                       // Osten
    wand(X1, Z2, X1, Z1);                       // Westen
    // Süden mit Eingang (x −3,3 … −0,7), Schaufenster (0,2 … 5,4) und Ausgang (5,9 … 8,5)
    const TUER = 2.5;
    [[X2, 8.5, 0, H], [8.5, 5.9, TUER, H], [5.9, 5.4, 0, H], [5.4, 0.2, 0, 0.9], [5.4, 0.2, 2.6, H], [0.2, -0.7, 0, H], [-0.7, -3.3, TUER, H], [-3.3, X1, 0, H]]
        .forEach(([a, b, y1, y2]) => wand(a, Z2, b, Z2, y1, y2));
    // Laibungen und Rahmen
    const alu = stoff(0xb9bdc2, 0.35, 0.9);
    [[-3.3, -0.7], [5.9, 8.5]].forEach(([a, b]) => {
        [a, b].forEach(x => kiste(0.08, TUER, 0.24, alu, x, 0, Z2 + 0.1));
        kiste(b - a, 0.08, 0.24, alu, (a + b) / 2, TUER - 0.04, Z2 + 0.1);
        // Schiebetür aus Glas, zwei Flügel
        [[a + 0.04, (a + b) / 2], [(a + b) / 2, b - 0.04]].forEach(([p, q]) => {
            const gl = netz(new THREE.BoxGeometry(q - p - 0.03, TUER - 0.1, 0.012), S.glas, (p + q) / 2, (TUER - 0.1) / 2, Z2 + 0.1);
            gl.castShadow = false; gl.userData.einzeln = true;
            kiste(q - p, 0.05, 0.03, alu, (p + q) / 2, 0, Z2 + 0.1); kiste(0.035, TUER - 0.1, 0.03, alu, q - 0.02, 0, Z2 + 0.1); kiste(0.035, TUER - 0.1, 0.03, alu, p + 0.02, 0, Z2 + 0.1);
        });
    });
    kiste(5.2, 0.06, 0.26, alu, 2.8, 0.9, Z2 + 0.1); kiste(5.2, 0.06, 0.24, alu, 2.8, 2.56, Z2 + 0.1);
    [0.2, 1.93, 3.66, 5.4].forEach(x => kiste(0.06, 1.7, 0.24, alu, x, 0.9, Z2 + 0.1));
    const fenster = netz(new THREE.BoxGeometry(5.2, 1.66, 0.012), S.glas, 2.8, 1.75, Z2 + 0.1); fenster.castShadow = false; fenster.userData.einzeln = true;
    // Draußen: die Galerie des GUM (gemaltes Bild hinter Glas), davor ein Stück Steinboden
    const galerie = k.bild('sup-galerie', 2048, 512, (c) => {
        const g = c.createLinearGradient(0, 0, 0, 512);
        g.addColorStop(0, '#dff0f7'); g.addColorStop(0.16, '#f6efdc'); g.addColorStop(1, '#e6d6b4');
        c.fillStyle = g; c.fillRect(0, 0, 2048, 512);
        c.strokeStyle = 'rgba(120,140,150,.5)'; c.lineWidth = 3;
        for (let x = 0; x < 2048; x += 64) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x + 30, 70); c.stroke(); }
        c.fillStyle = '#cdb98c'; c.fillRect(0, 76, 2048, 14); c.fillRect(0, 250, 2048, 16);
        for (let i = 0; i < 9; i++) {
            const x = 40 + i * 228;
            c.fillStyle = '#d9c9a0'; c.fillRect(x - 26, 90, 22, 422);
            // oberes Geschoss: Bogenfenster; unten: Schaufenster mit warmem Licht
            [[110, 120, '#9bb7c4'], [290, 190, '#5a4636']].forEach(([y, h, f], stock) => {
                c.fillStyle = f; c.beginPath(); c.moveTo(x, y + h); c.lineTo(x, y + 44); c.quadraticCurveTo(x + 88, y - 34, x + 176, y + 44); c.lineTo(x + 176, y + h); c.fill();
                if (stock) {
                    const w = c.createRadialGradient(x + 88, y + 90, 8, x + 88, y + 90, 120);
                    w.addColorStop(0, 'rgba(255,214,140,.95)'); w.addColorStop(1, 'rgba(255,190,110,0)');
                    c.fillStyle = w; c.fillRect(x, y, 176, h);
                }
                c.strokeStyle = '#f3ead2'; c.lineWidth = 5; c.beginPath(); c.moveTo(x + 88, y - 2); c.lineTo(x + 88, y + h); c.moveTo(x, y + 62); c.lineTo(x + 176, y + 62); c.stroke();
            });
        }
        c.fillStyle = '#b9ae98'; c.fillRect(0, 482, 2048, 30);
        // ein paar Spaziergänger
        [[200, '#3e4855'], [520, '#8a2f28'], [610, '#2f5d4f'], [1010, '#3a3a52'], [1330, '#7a5a3a'], [1700, '#2c3e50'], [1790, '#a0523a']].forEach(([x, f]) => {
            c.fillStyle = f; c.beginPath(); c.ellipse(x, 430, 17, 52, 0, 0, 7); c.fill();
            c.fillStyle = '#e8c4a4'; c.beginPath(); c.arc(x, 366, 12, 0, 7); c.fill();
        });
    }, { aniso: 4 });
    const draussen = netz(new THREE.PlaneGeometry(22, 5.5), new THREE.MeshBasicMaterial({ map: galerie, color: new THREE.Color(1.25, 1.2, 1.1) }), 2.5, 2.2, Z2 + 2.4);
    draussen.rotation.y = Math.PI; draussen.castShadow = false;
    const stein = netz(new THREE.PlaneGeometry(22, 2.6), stoff(0xb9ae98, 0.8), 2.5, -0.01, Z2 + 1.25); stein.rotation.x = -Math.PI / 2; stein.castShadow = false;

    const deckeBild = k.bild('sup-decke', 128, 128, (c) => {
        c.fillStyle = '#e9e8e3'; c.fillRect(0, 0, 128, 128);
        for (let i = 0; i < 500; i++) { c.fillStyle = i % 2 ? '#d6d4cd' : '#f4f3ef'; c.fillRect(Math.random() * 128, Math.random() * 128, 1.5, 1.5); }
        c.fillStyle = '#fbfbf9'; c.fillRect(0, 0, 128, 4); c.fillRect(0, 0, 4, 128);
        c.fillStyle = '#c9c7c0'; c.fillRect(0, 4, 128, 1); c.fillRect(4, 0, 1, 128);
    }, { kacheln: [(X2 - X1) / 0.6, (Z2 - Z1) / 0.6] });
    const decke = netz(new THREE.PlaneGeometry(X2 - X1, Z2 - Z1), new THREE.MeshStandardMaterial({ map: deckeBild, roughness: 0.95 }), 0, H, 0);
    decke.rotation.x = Math.PI / 2; decke.castShadow = false;
    // Lichtfelder in der Decke (sie beleuchten den Raum über das Umgebungslicht)
    const lichtfeld = new THREE.MeshBasicMaterial({ color: new THREE.Color(7.5, 7.4, 7.0) });
    for (let x = -9.3; x <= 9.4; x += 3.1) for (let z = -6.3; z <= 6.4; z += 3.15) {
        const p = netz(new THREE.BoxGeometry(0.58, 0.012, 1.18), lichtfeld, x, H - 0.008, z); p.castShadow = false; p.receiveShadow = false;
    }
    // Lüftungsgitter, Lautsprecher, Kamera
    [[-6.2, -3.15], [3.1, 3.15], [6.2, -3.15]].forEach(([x, z]) => kiste(0.56, 0.02, 0.56, stoff(0xbfc2c4, 0.5, 0.4), x, H - 0.02, z).castShadow = false);
    [[-1.5, 5.6], [8.6, 0.4]].forEach(([x, z]) => { const d = netz(new THREE.SphereGeometry(0.09, 14, 8, 0, 6.3, Math.PI / 2, Math.PI / 2), stoff(0x1a1a1c, 0.15, 0.4), x, H - 0.01, z); d.castShadow = false; });

    const sonne = new THREE.DirectionalLight(0xfff4e6, 1.25);
    sonne.position.set(3.5, 14, 4.5);
    sonne.castShadow = true;
    sonne.shadow.mapSize.set(2048, 2048);
    sonne.shadow.bias = -0.0006; sonne.shadow.normalBias = 0.025; sonne.shadow.radius = 3;
    Object.assign(sonne.shadow.camera, { left: -13, right: 13, top: 11, bottom: -11, near: 2, far: 26 });
    k.szene.add(sonne, sonne.target);

    // ------------------------------------------------------------------ Schilder
    function tafel(text, farbe, w, h, px = 64, fg = '#ffffff') {
        return k.bild(`sup-schild ${text} ${farbe}`, 512, Math.round(512 * h / w), (c, cw, ch) => {
            c.fillStyle = farbe; c.fillRect(0, 0, cw, ch);
            c.fillStyle = fg; c.textAlign = 'center'; c.textBaseline = 'middle';
            let p = Math.min(px, ch * 0.62);
            do { c.font = `800 ${p}px Manrope`; p -= 2; } while (c.measureText(text).width > cw - 44 && p > 12);
            c.fillText(text, cw / 2, ch / 2 + 2);
        });
    }
    // Abteilungsschild, von der Decke abgehängt, von vorn und hinten lesbar
    function haengeschild(text, farbe, x, z, w = 2.1, y = 2.62) {
        const mat = new THREE.MeshStandardMaterial({ map: tafel(text, farbe, w, 0.44), roughness: 0.6 });
        const b = netz(new THREE.BoxGeometry(w, 0.44, 0.03), mat, x, y, z); b.castShadow = false;
        [-w / 2 + 0.12, w / 2 - 0.12].forEach(d => { kiste(0.008, H - y - 0.22, 0.008, S.stahl, x + d, y + 0.22, z).castShadow = false; });
    }
    haengeschild('ОВОЩИ И ФРУКТЫ', '#3f8f5f', -7.9, 1.6, 2.5);
    haengeschild('ПРОДУКТЫ', '#c8862f', -2.2, 2.9, 1.7);
    haengeschild('МОЛОКО', '#2b5fa8', -3.6, -6.0, 1.5);
    haengeschild('СЫРЫ И КОЛБАСЫ', '#b8392b', 6.8, -4.9, 2.5);
    haengeschild('КАССА', '#1d3557', 6.5, 1.2, 1.4);
    // Schrift auf dem grünen Band der Wände
    function wandschrift(text, x, z, ry, w) {
        const mat = new THREE.MeshStandardMaterial({ map: tafel(text, '#3f8f5f', w, 0.4, 56), roughness: 0.9 });
        const p = netz(new THREE.PlaneGeometry(w, 0.4), mat, x, 2.79, z); p.rotation.y = ry; p.castShadow = false;
    }
    wandschrift('СВЕЖИЕ ОВОЩИ И ФРУКТЫ', X1 + 0.012, -0.5, Math.PI / 2, 5.2);
    wandschrift('МОЛОЧНЫЕ ПРОДУКТЫ', -2.6, Z1 + 0.012, 0, 4.4);
    wandschrift('СЫРЫ · КОЛБАСЫ · ДЕЛИКАТЕСЫ', 6.8, Z1 + 0.012, 0, 5.6);
    wandschrift('СПАСИБО ЗА ПОКУПКУ!', X2 - 0.012, 3.4, -Math.PI / 2, 4.4);
    wandschrift('ДОБРО ПОЖАЛОВАТЬ!', -6.6, Z2 - 0.012, Math.PI, 4.0);
    // Leuchtschilder über den Türen
    [['ВХОД', -2.0], ['ВЫХОД', 7.2]].forEach(([t, x]) => {
        const p = netz(new THREE.BoxGeometry(0.9, 0.24, 0.05), new THREE.MeshBasicMaterial({ map: tafel(t, '#1f9a4e', 0.9, 0.24, 80), color: new THREE.Color(1.5, 1.5, 1.5) }), x, TUER + 0.2, Z2 - 0.03);
        p.rotation.y = Math.PI; p.castShadow = false;
    });

    // ------------------------------------------------------------------ Ware in die Fächer
    // sorten: was nebeneinander im Fach steht (teilt die Länge gleichmäßig)
    function fuelle(fa, sorten, extra = {}) {
        const n = sorten.length;
        sorten.forEach((sorte, i) => {
            if (!sorte) return;
            const lang = fa.lang / n - 0.02, a = i * fa.lang / n + 0.01;
            const o = [fa.o[0] + fa.entlang[0] * a, fa.o[1], fa.o[2] + fa.entlang[1] * a];
            const m = W.masse(sorte);
            W.fach(sorte, o, lang, fa.entlang, fa.hinein, { tiefe: fa.tiefe, stapel: STAPEL[sorte] || 1, reihen: m.d < 0.03 ? 6 : 3, ...extra });
            const nm = name(sorte);
            if (nm) {       // Klickfläche des Namens: knapp vor der Ware, so hoch wie der Stapel
                const e = [o[0] + fa.entlang[0] * lang - fa.hinein[0] * 0.03, o[2] + fa.entlang[1] * lang - fa.hinein[1] * 0.03];
                const h2 = [o[0] + fa.hinein[0] * 0.2, o[2] + fa.hinein[1] * 0.2];
                k.zone(nm, quader(Math.min(o[0], e[0], h2[0]), o[1], Math.min(o[2], e[1], h2[1]), Math.max(o[0], e[0], h2[0]), o[1] + m.h * (STAPEL[sorte] || 1), Math.max(o[2], e[1], h2[1])));
            }
        });
    }
    // Regalseite aus einem Vorrat füllen: je Boden und Hälfte eines Feldes eine Sorte, reihum versetzt
    function fuelleSeite(seite, vorrat, felder, nurNiedrig) {
        seite.forEach((fa, ebene) => {
            const sorten = [];
            for (let i = 0; i < felder * 2; i++) {
                let s = vorrat[(i + ebene * 3) % vorrat.length];
                // hohe Flaschen passen nur ganz unten und ganz oben
                if (W.masse(s).h > 0.3 && ebene > 0 && ebene < 4) s = nurNiedrig[(i + ebene) % nurNiedrig.length];
                sorten.push(s);
            }
            fuelle(fa, sorten);
        });
    }

    // Regal A (Westen) und B (Osten), dazwischen der Mittelgang
    const A = M.gondel(-3.7, -4.4, 2.6), B = M.gondel(-0.7, -4.4, 2.6);
    fuelleSeite(A.west, ['grechka', 'ris', 'makarony', 'muka', 'sahar', 'sol', 'maslo_p'], 5, ['grechka', 'ris', 'sol']);
    fuelleSeite(A.ost, ['goroshek', 'kukuruza', 'sgushchenka', 'varenye', 'myod', 'ogurtsy_m', 'kofe'], 5, ['goroshek']);
    fuelleSeite(B.west, ['pechenye', 'konfety', 'pryaniki', 'shokolad', 'shokolad2', 'kofe'], 5, ['pechenye']);
    fuelleSeite(B.ost, ['kvas', 'limonad', 'mors', 'kompot', 'limonad', 'kvas', 'mors'], 5, ['mors', 'kompot']);
    // Kopfregale: hier stehen die Wörter der Stufen
    fuelle(A.kopf[0], ['sok', 'sok2']); fuelle(A.kopf[1], ['sok3', 'sok4']);
    fuelle(A.kopf[2], ['chay']); fuelle(A.kopf[3], ['chay2', 'chay3']); fuelle(A.kopf[4], ['chay', 'chay2']);
    fuelle(B.kopf[0], ['voda5'], { reihen: 2 }); fuelle(B.kopf[1], ['voda']); fuelle(B.kopf[2], ['voda']);
    fuelle(B.kopf[3], ['yaytsa']); fuelle(B.kopf[4], ['yaytsa'], { stapel: 2 });
    [A, B].forEach(g => {
        // knapp vor der Sperre des Regals (± 0,52), aber hinter den Flächen der Ware (± 0,53) – sonst
        // verdeckt die Sperre das Regal von beiden Seiten
        k.hotspot('hs-polka', quader(g.x - 0.525, 0, g.z1 - 0.045, g.x + 0.525, 1.905, g.z2), [-2.2, -1]);
    });
    const kopfBox = (g, y1, y2) => quader(g.x - 0.5, y1, g.z2, g.x + 0.5, y2, g.z2 + 0.53);
    k.hotspot('hs-sok', kopfBox(A, 0.13, 0.82), [-3.7, 5.6]);
    k.hotspot('hs-chay', kopfBox(A, 0.84, 1.86), [-3.7, 5.6]);
    k.hotspot('hs-voda', kopfBox(B, 0.13, 1.17), [-1.2, 5.6]);
    k.hotspot('hs-yaytsa', kopfBox(B, 1.18, 1.86), [-1.2, 5.6]);

    // Brotstand
    const brot = M.brotstand(0.9, 2.3, 2.45);
    brot.forEach((b, i) => {
        const n = i === 1 ? 4 : 5;
        for (let j = 0; j < n; j++) {
            const x = b.x1 + (j + 0.5) * (b.x2 - b.x1) / n;
            for (let r = 0; r < 2; r++) {
                const sorte = i === 1 ? 'baton' : 'laib', z = b.z - 0.12 + r * 0.24, y = b.y + (b.z - z) * Math.tan(0.3) + (i === 1 ? 0.012 : 0);
                W.lege(sorte, { x: x + (W.zufall() - 0.5) * 0.02, y, z, rx: 0.3, ry: i === 1 ? 0 : (W.zufall() - 0.5) * 0.12 });
            }
        }
    });
    netz(new THREE.BoxGeometry(1.0, 0.26, 0.03), new THREE.MeshStandardMaterial({ map: tafel('ХЛЕБ', '#6a4420', 1.0, 0.26, 90, '#fbeccc'), roughness: 0.7 }), 1.6, 1.9, 2.5).castShadow = false;
    k.hotspot('hs-khleb', quader(0.9, 0.3, 2.47, 2.3, 2.04, 3.09), [1.6, 5.4]);

    // Kühlregal an der Nordwand: vier Einheiten
    const kuehl = M.kuehlregal(-6.6, 1.4, Z1);
    const KUEHLPLAN = [      // je Boden (unten → oben): vier Einheiten, je Einheit eine oder zwei Sorten
        [['ryazhenka'], ['moloko'], ['kefir'], ['kefir']],
        [['smetana'], ['moloko2'], ['kefir', 'ryazhenka'], ['sosiski']],
        [['yogurt', 'yogurt2'], ['moloko'], ['smetana', 'yogurt'], ['sosiski', 'tvorog']],
        [['tvorog', 'syrok'], ['moloko2'], ['tvorog', 'maslo_s'], ['smetana']],
        [['maslo_s', 'sosiski'], ['moloko'], ['syrok', 'yogurt2'], ['ryazhenka']],
    ];
    kuehl.faecher.forEach((fa, ebene) => {
        KUEHLPLAN[ebene].forEach((sorten, einheit) => {
            const teil = { ...fa, o: [fa.o[0] + einheit * 2 + 0.02, fa.o[1], fa.o[2]], lang: 1.9 };
            fuelle(teil, sorten, { luecke: 0.04 });
        });
    });
    k.hotspot('hs-moloko', quader(-4.57, 0.34, Z1 + 0.06, -2.63, 1.97, Z1 + 0.7), [-3.6, -5.0]);
    // der Kühlschrank selbst: Rückwand, Sockel, Haube (die Ware davor hat eigene Flächen)
    k.hotspot('hs-kholodilnik', quader(-6.62, 0, Z1, 1.42, 2.2, Z1 + 0.12), [-1.6, -4.9]);
    k.hotspot('hs-kholodilnik', quader(-6.62, 0, Z1, 1.42, 0.34, Z1 + 0.88));
    k.hotspot('hs-kholodilnik', quader(-6.62, 1.99, Z1, 1.42, 2.2, Z1 + 0.76));

    // Tiefkühltruhen
    [M.truhe(2.6, 3.7, -3.8, -1.35), M.truhe(2.6, 3.7, -1.25, 1.2)].forEach((t, nr) => {
        const sorten = nr ? ['morozhenoe', 'ovoshchi_z'] : ['pelmeni', 'vareniki'];
        sorten.forEach((sorte, i) => {
            const m = W.masse(sorte), z1 = t.z1 + 0.1 + i * (t.z2 - t.z1 - 0.2) / 2, z2 = z1 + (t.z2 - t.z1 - 0.2) / 2 - 0.04;
            const flach = true;
            const lz = flach ? m.h : m.d, lx = m.w, hoch = flach ? m.d : m.h;
            for (let x = t.x1 + 0.1 + lx / 2; x < t.x2 - 0.08 - lx / 2 + 0.001; x += lx + 0.02) for (let z = z1 + lz / 2 + 0.02; z < z2 - lz / 2 + 0.03; z += lz + 0.015) for (let s = 0; s < 3; s++) {
                if (s === 2 && W.zufall() < 0.5) continue;
                W.lege(sorte, flach ? { x, y: t.boden + m.d / 2 + s * hoch, z: z + m.h / 2, rx: -Math.PI / 2, ry: (W.zufall() - 0.5) * 0.08 } : { x, y: t.boden + s * hoch, z, ry: (W.zufall() - 0.5) * 0.1 });
            }
            k.zone(name(sorte), quader(t.x1 + 0.06, 0.38, z1, t.x2 - 0.06, 0.8, z2));
        });
        k.zone(name('truhe'), quader(t.x1, 0, t.z1, t.x2, 0.79, t.z2));
    });

    // ------------------------------------------------------------------ Obst und Gemüse
    const gruenRot = [0xffffff, 0xffe0d8, 0xfff0c0];
    const OBST = [   // unten (stufe 0) vor allem die Wörter der Stufen, oben und an den Enden das Übrige
        { z: -5.5, stufe: 0, sorte: 'kartoffel', name: 'КАРТОФЕЛЬ', preis: '45 ₽/кг', opt: { rund: false, lagen: 3 } },
        { z: -4.5, stufe: 0, sorte: 'zwiebel', name: 'ЛУК', preis: '39 ₽/кг', opt: { lagen: 3 } },
        { z: -3.5, stufe: 0, sorte: 'moehre', name: 'МОРКОВЬ', preis: '49 ₽/кг', opt: { rund: false, lagen: 3, eng: 0.5 } },
        { z: -2.5, stufe: 0, sorte: 'kohl', name: 'КАПУСТА', preis: '35 ₽/кг', opt: { lagen: 1, eng: 1.02 } },
        { z: -1.25, stufe: 0, sorte: 'apfel', hs: 'hs-yabloki', name: 'ЯБЛОКИ', preis: '30 ₽/шт', opt: { lagen: 3 } },
        { z: -0.25, stufe: 0, sorte: 'banane', hs: 'hs-banany', name: 'БАНАНЫ', preis: '25 ₽/шт', opt: { rund: false, lagen: 2, eng: 0.62, streu: 0.15 } },
        { z: 0.75, stufe: 0, sorte: 'zitrone', hs: 'hs-limony', name: 'ЛИМОНЫ', preis: '45 ₽/шт', opt: { rund: false, lagen: 3, eng: 0.8 } },
        { z: 1.75, stufe: 0, sorte: 'tomate', hs: 'hs-pomidory', name: 'ПОМИДОРЫ', preis: '40 ₽/шт', opt: { lagen: 3 } },
        { z: 2.75, stufe: 0, sorte: 'gurke', hs: 'hs-ogurtsy', name: 'ОГУРЦЫ', preis: '35 ₽/шт', opt: { rund: false, lagen: 3, eng: 0.36 } },
        { z: 3.75, stufe: 0, sorte: 'paprika', name: 'ПЕРЕЦ', preis: '199 ₽/кг', opt: { lagen: 2, farben: [0xd8281c, 0xf2c21a, 0x3f9a2f, 0xf07a1a] } },
        { z: 4.5, stufe: 1, sorte: 'paprika', opt: { lagen: 2, farben: [0xd8281c, 0xf2c21a, 0xf07a1a] } },
        { z: -5.5, stufe: 1, sorte: 'kartoffel', opt: { rund: false, lagen: 2 } },
        { z: -4.5, stufe: 1, sorte: 'zwiebel', opt: { lagen: 2 } },
        { z: -3.5, stufe: 1, sorte: 'orange', name: 'АПЕЛЬСИНЫ', preis: '129 ₽/кг', opt: { lagen: 3 } },
        { z: -2.5, stufe: 1, sorte: 'orange', opt: { lagen: 3 } },
        { z: -1.25, stufe: 1, sorte: 'apfelgruen', hs: 'hs-yabloki', opt: { lagen: 3, farben: gruenRot } },
        { z: -0.25, stufe: 1, sorte: 'birne', name: 'ГРУШИ', preis: '159 ₽/кг', opt: { lagen: 2 } },
        { z: 0.75, stufe: 1, sorte: 'birne', opt: { lagen: 2 } },
        { z: 1.75, stufe: 1, sorte: 'orange', opt: { lagen: 3 } },
        { z: 2.75, stufe: 1, sorte: 'kohl', opt: { lagen: 1, eng: 1.02 } },
        { z: 3.75, stufe: 1, sorte: 'moehre', opt: { rund: false, lagen: 3, eng: 0.5 } },
    ];
    M.obstregal(X1, -6.1, 5.1, OBST).forEach(p => {
        // oben reicht die Fläche bis über das Schild an der Rückwand; unten hängt das Schild am Sockel und
        // bekommt eine eigene Fläche knapp vor der Sperre – wer das Schild antippt, meint die Ware
        const box = p.stufe ? quader(X1 + 0.06, 0.96, p.z - 0.48, X1 + 0.66, 1.58, p.z + 0.48) : quader(X1 + 0.36, 0.46, p.z - 0.48, X1 + 1.0, 0.94, p.z + 0.48);
        const boxen = [box];
        if (p.name && !p.stufe) boxen.push(quader(X1 + 0.9, 0.17, p.z - 0.23, X1 + 1.02, 0.43, p.z + 0.23));
        boxen.forEach((b, i) => {
            if (p.hs) k.hotspot(p.hs, b, i ? undefined : [-7.6, p.z]);
            else if (name(p.sorte)) k.zone(name(p.sorte), b);
        });
    });
    k.sperre(quader(X1, 0, -6.1, X1 + 1.0, 0.46, 5.1));
    // Wassermelonen in einer großen Holzkiste
    {
        const [x, z] = [-9.2, 6.6];
        kiste(1.3, 0.12, 1.1, S.dunkel, x, 0, z);
        [[1.3, 0.03, 0, 0.535], [1.3, 0.03, 0, -0.535], [0.03, 1.04, 0.635, 0], [0.03, 1.04, -0.635, 0]].forEach(([w, d, dx, dz]) => kiste(w, 0.5, d, S.holz, x + dx, 0.12, z + dz));
        W.haufen('melone', M.lage(x, 0.14, z, 0, 0), 1.2, 1.0, { lagen: 2, rund: false, streu: 0.1 });
        M.kreideschild('АРБУЗЫ', '29 ₽/кг', x, 0.82, z - 0.56, Math.PI, 0.4);
        k.hindernis(x - 0.67, z - 0.57, x + 0.67, z + 0.57);
        k.zone(name('melone'), quader(x - 0.66, 0, z - 0.56, x + 0.66, 0.9, z + 0.56));
    }

    // ------------------------------------------------------------------ Theke
    const th = M.theke(3.9, 9.7, -5.5);
    const deck = M.lage((th.x1 + th.x2) / 2, th.deckY, th.zv - 0.38, 0, th.deckNeig);
    const ds = new THREE.Vector3(1, 1, 1), dq = new THREE.Quaternion(), dp = new THREE.Vector3(), de = new THREE.Euler();
    // Ware auf die geneigte Auslage legen (x im Raum, t = Abstand von der Mitte der Auslage nach vorn)
    function aufDeck(sorte, x, t, ry = 0, rz = 0, hoch = 0) {
        const m = W.masse(sorte);
        dp.set(x - (th.x1 + th.x2) / 2, 0.012 - m.unten + hoch, t);
        W.lege(sorte, { m: new THREE.Matrix4().compose(dp, dq.setFromEuler(de.set(0, ry, rz, 'YXZ')), ds).premultiply(deck) });
    }
    // Käse
    // eine Reihe quer über die Auslage
    function reihe(sorte, x1, x2, t, dreh = 0.25, luft = 0.035) {
        const m = W.masse(sorte);
        for (let x = x1 + m.w / 2; x < x2 - m.w / 2 + 0.001; x += m.w + luft) aufDeck(sorte, x, t + (W.zufall() - 0.5) * 0.02, (W.zufall() - 0.5) * dreh);
    }
    // Käse: hinten die Laibe, davor Keile und Stücke
    reihe('kaeselaib', 4.92, 6.12, -0.19, 0.5); aufDeck('kaeselaib', 5.1, -0.19, 0.4, 0, W.masse('kaeselaib').h);
    reihe('kaesekeil', 4.92, 6.12, 0.03, 0.9, 0.05); reihe('kaeseblock', 4.92, 6.12, 0.22, 0.2);
    // Wurst: dicke Kochwurst mit Anschnitt, dünne Salami
    for (let i = 0; i < 5; i++) {
        const x = 6.42 + (i % 2) * 0.03, t = -0.25 + i * 0.118;
        aufDeck('wurst', x, t, 0.02 * i);
        if (i > 1) aufDeck('wurstschnitt', x + 0.15, t - 0.003 * i, 0.02 * i);
    }
    for (let i = 0; i < 3; i++) aufDeck('wurst', 6.43, -0.19 + i * 0.118, 0.03, 0, 0.085);
    for (let i = 0; i < 8; i++) aufDeck('salami', 6.98 + (i % 2) * 0.05, -0.27 + i * 0.072, 0.06 * (i % 3 - 1));
    for (let i = 0; i < 5; i++) aufDeck('salami', 7.0, -0.2 + i * 0.075, 0, 0, 0.045);
    // Schinken, jeder mit Anschnitt
    [[7.58, -0.14, 0.2], [8.0, -0.16, -0.15], [7.62, 0.14, Math.PI - 0.3], [8.02, 0.15, Math.PI + 0.2]].forEach(([x, t, ry]) => {
        aufDeck('schinken', x, t, ry); aufDeck('schinkenschnitt', x + 0.1 * Math.cos(ry), t - 0.1 * Math.sin(ry), ry);
    });
    // Schilder auf Stäben, über der Ware – hinter den Käselaiben sah man sie nicht
    [['СЫР', '1200 ₽/кг', 5.45], ['КОЛБАСА', '800 ₽/кг', 6.7], ['ВЕТЧИНА', '1000 ₽/кг', 7.8]].forEach(([n, p, x]) => {
        M.kreideschild(n, p, x, 1.17, th.zv - 0.62, 0, 0.26);
        kiste(0.008, 0.22, 0.008, S.stahl, x, 0.89, th.zv - 0.63).castShadow = false;
    });
    k.hotspot('hs-syr', quader(4.86, 0.86, th.zv - 0.74, 6.14, 1.28, th.zv - 0.02), [5.6, -3.4]);
    k.hotspot('hs-kolbasa', quader(6.2, 0.86, th.zv - 0.74, 7.28, 1.28, th.zv - 0.02), [6.7, -3.4]);
    k.hotspot('hs-vetchina', quader(7.36, 0.86, th.zv - 0.74, 8.24, 1.28, th.zv - 0.02), [7.7, -3.4]);
    // Sperre: der Unterbau ganz, die Vitrine darüber nur knapp hinter und unter den Flächen der Ware –
    // eine Sperre bis 1,3 m und bis zur Vorderkante lag vor ihnen und schluckte jeden Tipp auf Käse, Wurst und Schinken
    k.sperre(quader(th.x1, 0, th.zh, th.x2, 0.86, th.zv));
    k.sperre(quader(th.x1, 0.86, th.zh, th.x2, 1.27, th.zv - 0.03));
    M.waage(8.72, 1.32, th.zh + 0.28);
    k.hotspot('hs-vesy', quader(8.52, 1.3, th.zh + 0.08, 9.08, 1.84, th.zh + 0.46), [8.5, -3.4]);
    // hinter der Theke: geflieste Wand, Arbeitsplatte, Würste an der Stange
    const fliesen = k.bild('sup-fliesen', 128, 128, (c) => {
        c.fillStyle = '#f6f6f2'; c.fillRect(0, 0, 128, 128);
        c.strokeStyle = '#cfd2d0'; c.lineWidth = 3; c.strokeRect(0, 0, 128, 128); c.beginPath(); c.moveTo(64, 0); c.lineTo(64, 128); c.stroke();
    }, { kacheln: [6.4 / 0.3, 2.5 / 0.15] });
    netz(new THREE.PlaneGeometry(6.4, 2.5), new THREE.MeshStandardMaterial({ map: fliesen, roughness: 0.25 }), 6.8, 1.25, Z1 + 0.014).castShadow = false;
    kiste(5.8, 0.9, 0.5, S.stahl, 6.8, 0, Z1 + 0.27);
    kiste(5.6, 0.02, 0.025, S.chrom, 6.8, 2.12, Z1 + 0.2).castShadow = false;
    for (let i = 0; i < 16; i++) W.lege('salami', { x: 4.4 + i * 0.3 + (i % 2) * 0.05, y: 1.95, z: Z1 + 0.2, rz: Math.PI / 2, ry: i });
    kiste(0.42, 0.3, 0.34, S.stahl, 8.9, 0.9, Z1 + 0.28);
    const messer = netz(new THREE.CylinderGeometry(0.14, 0.14, 0.012, 24), S.chrom, 8.84, 1.16, Z1 + 0.47); messer.rotation.x = Math.PI / 2;
    const verk = M.mensch({ x: 6.6, z: th.zh - 0.42, podest: 0.1, frau: true, oben: 0xffffff, kragen: 0xb8392b, schuerze: 0xfafafa, haar: 0x8a4a2a, brauen: '#6a3a1e', muetze: 0xffffff, arme: 'vor', hose: 0x3a3a42 });
    kiste(1.2, 0.1, 0.8, S.dunkel, 6.6, 0, th.zh - 0.42);
    k.hotspot('hs-prodavshchitsa', quader(6.28, 1.3, th.zh - 0.62, 6.92, 1.98, th.zh - 0.2), [6.6, -3.4]);

    // ------------------------------------------------------------------ Kasse
    const ka = M.kasse(6.7, 7.5, 1.6, 5.4, true);
    M.kasse(8.9, 9.7, 1.6, 5.4, false);
    kiste(0.05, 1.15, 2.6, S.hellgrau, 8.62, 0, 3.7);
    M.stuhl(8.05, 3.75, -Math.PI / 2);
    const kassierer = M.mensch({ x: 8.02, z: 3.75, ry: -Math.PI / 2, sitzt: true, oben: 0x3f8f5f, aermel: 0xf4f4f0, haar: 0x221a16, brauen: '#221a16', hautFarbe: '#e2b48e', haut: 0xe2b48e, arme: 'vor', schild: true });
    k.hindernis(6.7, 1.6, 9.7, 5.4);
    ka.kram.forEach((fa, i) => fuelle(fa, i === 1 ? ['batonchik', 'zhvachka'] : ['zhvachka', 'batonchik'], { reihen: 2 }));
    k.hotspot('hs-kassa', quader(6.66, 0, 1.56, 7.54, 0.93, 5.44), [5.9, 3.6]);
    // Bildschirm und Preisanzeige (stehen bei zs + 0,5 – die Fläche lag vorher unsichtbar vor dem Kassierer)
    k.hotspot('hs-kassa', quader(7.36, 0.9, ka.zs + 0.28, 7.52, 1.6, ka.zs + 0.72));
    k.hotspot('hs-kassir', quader(7.72, 0.5, 3.45, 8.32, 1.48, 4.05), [5.9, 3.8]);
    k.hotspot('hs-paket', M.tueten(7.1, 5.62), [5.9, 5.2]);
    k.hindernis(6.85, 5.4, 7.35, 5.9);
    // Wagen: eine Reihe am Eingang, einer vor der Kasse; Körbe am Eingang und an der Kasse
    for (let i = 0; i < 6; i++) M.wagen(1.2 + i * 0.34, 7.3, Math.PI / 2);
    k.hindernis(0.7, 6.95, 3.5, 7.75);
    k.hotspot('hs-telezhka', quader(4.9, 0, 5.1, 5.5, 1.14, 6.1), [3.6, 4.6]);
    k.hotspot('hs-telezhka', quader(0.72, 0, 6.98, 3.48, 1.14, 7.66));
    const meinWagen = M.wagen(5.2, 5.6, 0.12);
    k.hindernis(4.9, 5.1, 5.5, 6.1);
    k.hotspot('hs-korzina', M.korbstapel(5.45, 2.2), [3.9, 3.0]);
    k.hindernis(5.25, 1.9, 5.65, 2.5);
    k.hotspot('hs-korzina', M.korbstapel(-0.3, 7.45, 8));
    k.hindernis(-0.5, 7.15, -0.1, 7.75);

    // Kunden
    const oma = M.mensch({ x: -8.9, z: -3.9, ry: -Math.PI / 2, frau: true, tuch: 0x9a2f3a, oben: 0x5a6a8a, hose: 0x3a3a42, hautFarbe: '#e6b99a', brauen: '#8a7a6a', arme: 'vor' });
    M.korb(-9.18, 0.86, -3.9, 0, k.szene, true);
    k.hindernis(-9.2, -4.2, -8.6, -3.6);
    const mann = M.mensch({ x: 0.5, z: -6.55, ry: Math.PI, oben: 0x2f4a6a, hose: 0x2a2a30, haar: 0x3a2a1e, hautFarbe: '#dcae8a', haut: 0xdcae8a, brauen: '#3a2a1e', arme: 'unten' });
    k.hindernis(0.2, -6.85, 0.8, -6.25);

    // Mitarbeiter, die man fragen kann, wo etwas steht (grüne Weste, Namensschild). Texte: inhalt.auskunft.
    // Sie stehen so, dass sie weder einen Weg noch den Blick vom Tipp-Standplatz auf ein Wort verstellen.
    const helfer = [
        { x: -2.9, z: 4.8, ry: 0.43, frau: true, haar: 0x2a1c14, brauen: '#2a1c14', hautFarbe: '#e8bfa0', stimme: 'weiblich' },      // am Eingang
        { x: -6.4, z: -3.0, ry: Math.PI / 2, haar: 0x6a4a2a, brauen: '#5a3e22', hautFarbe: '#e2b48e', haut: 0xe2b48e, stimme: 'maennlich' },   // bei Obst und Gemüse
        { x: 2.6, z: -6.3, ry: 0, frau: true, haar: 0xb8863a, brauen: '#8a6428', hautFarbe: '#ecc4a6', stimme: 'weiblich' },          // zwischen Kühlregal und Theke
    ].map(o => {
        const p = M.mensch({ oben: 0x3f8f5f, aermel: 0xf4f4f0, hose: 0x2a2a30, arme: 'unten', schild: true, ...o });
        k.hindernis(o.x - 0.3, o.z - 0.3, o.x + 0.3, o.z + 0.3);
        return Object.assign(p, { stimme: o.stimme });
    });

    M.tafelnFertig();       // erst jetzt: vorher fehlten die Schilder der Theke im Bild (sie blieben schwarz)
    const anzahl = W.einraeumen();

    // ------------------------------------------------------------------ Wege (Punkte, über die man um die Regale geht)
    [[-8.0, 5.4], [-5.2, 5.6], [-2.2, 5.6], [0.4, 5.6], [3.0, 5.2], [4.3, 4.6], [-5.2, 3.8], [-2.2, 3.8], [0.36, 3.7], [2.7, 3.9], [4.3, 3.0],
        [-5.2, -1], [-5.2, -5.4], [-2.2, -1], [-2.2, -5.4], [0.36, 1.9], [1.2, 1.6], [1.2, -1.5], [1.2, -4.7], [2.9, 1.9], [4.6, 1.2], [4.6, -2], [4.6, -4.6], [3.0, -4.65],
        [6.6, -4.2], [9.3, -4.2], [6.15, 0.8], [6.15, 3.8], [6.15, 6.4], [8.0, 6.6], [10.35, 0.8], [10.35, 3.5], [10.35, 6.2],
        [-7.2, 1.0], [-8.6, 3.5], [-8.6, -1.5], [-7.4, -5.6], [-9.4, -6.4]].forEach(([x, z]) => k.wegpunkt(x, z));

    // ------------------------------------------------------------------ Bewegtes: Korb in der Hand, Ware auf dem Kassenband
    const SORTE = { yabloki: 'apfel', banany: 'banane', limony: 'zitrone', pomidory: 'tomate', ogurtsy: 'gurke', chay: 'chay', sok: 'sok', voda: 'voda',
        khleb: 'laib', yaytsa: 'yaytsa', moloko: 'moloko', syr: 'kaeseblock', kolbasa: 'wurst', vetchina: 'schinken' };
    const stueck = (sorte, eltern, ebene) => {
        const n = W.einzeln(sorte); n.userData.einzeln = true; n.castShadow = false;
        if (ebene) n.layers.set(ebene);
        eltern.add(n);
        return n;
    };
    // Korb: hängt vor der Kamera, unten rechts – wie am Arm getragen
    const hand = M.korb(0.37, -0.43, -0.8, 0.5, k.kamera, true);
    hand.rotation.x = 0.16; hand.scale.setScalar(0.74); hand.visible = false;
    hand.traverse(n => { n.layers.set(1); n.castShadow = false; });
    const imKorb = new THREE.Group(); hand.add(imKorb);
    function korb(inhaltKorb) {
        imKorb.clear();
        let platz = 0;
        Object.entries(inhaltKorb || {}).forEach(([ware, n]) => {
            const sorte = SORTE[ware];
            if (!sorte || !n) return;
            const m = W.masse(sorte), klein = m.h < 0.11 && m.w < 0.12;
            for (let i = 0; i < Math.min(n, klein ? 4 : 2); i++) {
                const s = stueck(sorte, imKorb, 1), p = klein ? platz + (i > 1 ? 1 : 0) : platz + i;
                s.position.set((p % 2 ? 0.07 : -0.07) + (klein ? (i % 2) * 0.05 - 0.025 : 0), 0.014 - m.unten + (klein && i > 1 ? 0.0 : 0), -0.15 + Math.floor(p / 2) * 0.1 + (klein ? 0.02 * i : 0));
                s.rotation.y = (W.zufall() - 0.5) * 0.8;
                if (m.h > 0.24) { s.rotation.set(-Math.PI / 2, 0, (W.zufall() - 0.5) * 0.3); s.position.y = 0.014 + m.d / 2 + i * m.d; s.position.z += m.h / 2 - 0.05; }       // Hohes liegt flach, Etikett nach oben
            }
            platz += klein ? 1 : Math.min(n, 2);
        });
    }
    // Kasse: jede Ware fährt auf dem Band zum Scanner, das Licht blitzt, dann rutscht sie in die Packmulde
    const band = new THREE.Group(); band.userData.einzeln = true; k.szene.add(band);
    const laserFarbe = ka.laser.material.color.clone();
    function scannen({ nr = 0, text = '', liste = [] }) {
        const p = liste.find(x => x.text === text);
        const sorte = p ? SORTE[p.ware] : /сыр/.test(text) ? 'kaeseblock' : /колбас/.test(text) ? 'wurst' : /ветчин/.test(text) ? 'schinken' : 'paeckchen';
        if (!sorte) return;
        const m = W.masse(sorte), s = stueck(sorte, band), xm = (ka.x1 + ka.x2) / 2;
        const z0 = ka.z1 + 0.35, zs = ka.zs, z1 = ka.zs + 0.45 + (nr % 3) * 0.22, x1 = xm - 0.2 + (Math.floor(nr / 3) % 3) * 0.2, y = ka.y - m.unten;
        s.rotation.y = -Math.PI / 2 + (W.zufall() - 0.5) * 0.5;
        s.position.set(xm, y, z0);
        let t = 0;
        k.bewege((dt) => {
            t += dt;
            const a = Math.min(1, t / 0.42), b = Math.max(0, Math.min(1, (t - 0.5) / 0.4));
            s.position.z = b > 0 ? zs + (z1 - zs) * (1 - (1 - b) * (1 - b)) : z0 + (zs - z0) * a;
            s.position.x = xm + (x1 - xm) * b;
            ka.bandBild.offset.y -= a < 1 ? dt * 3 : 0;
            const blitz = t > 0.4 && t < 0.56;
            ka.laser.material.color.copy(laserFarbe).multiplyScalar(blitz ? 4 : 1);
            ka.laser.scale.x = blitz ? 1.8 : 1;
            return t < 0.95;
        });
    }

    // ------------------------------------------------------------------ Was der Raum dem Grundgerüst meldet
    const leute = [verk, kassierer, oma, mann, ...helfer];
    return {
        anzahl,
        start: { x: -1.9, z: 7.0, dreh: -0.1, neig: -0.04 },
        umgebungVon: [1.4, 1.9, 4.6],
        orte: [
            { ru: 'О́вощи и фру́кты', de: 'Obst und Gemüse', x: -7.3, z: 0.75, dreh: Math.PI / 2, neig: -0.2 },
            { ru: 'Проду́кты', de: 'Lebensmittel', x: -1.9, z: 7.0, dreh: -0.1, neig: -0.04 },
            { ru: 'Молоко́', de: 'Milch', x: -3.1, z: -4.95, dreh: 0.1, neig: -0.08 },
            { ru: 'Сыры́ и колба́сы', de: 'Käse und Wurst', x: 6.6, z: -3.2, dreh: 0, neig: -0.12 },
            { ru: 'Ка́сса', de: 'Kasse', x: 2.7, z: 3.9, dreh: -Math.PI / 2, neig: -0.1 },
        ],
        stufen: {
            theke: { x: 6.6, z: -3.95, dreh: 0, neig: -0.05 },
            kasse: { x: 5.95, z: 3.75, dreh: -Math.PI / 2, neig: -0.12 },
        },
        figuren: { prodavshchitsa: verk.kopfPunkt, kassir: kassierer.kopfPunkt },
        auskunft: helfer,
        // Köpfe drehen sich zum Kunden, wenn er in der Nähe ist
        jedesBild(dt, _zeit, s) {
            leute.forEach(p => {
                const dx = s.x - p.x, dz = s.z - p.z, nah = Math.hypot(dx, dz) < 5.5;
                let ziel = nah ? Math.atan2(dx, dz) - p.ry : 0;
                while (ziel > Math.PI) ziel -= Math.PI * 2;
                while (ziel < -Math.PI) ziel += Math.PI * 2;
                ziel = Math.abs(ziel) > 1.7 ? 0 : Math.max(-1.05, Math.min(1.05, ziel));
                p.kopf.rotation.y += (ziel - p.kopf.rotation.y) * Math.min(1, dt * 4);
            });
        },
        korb,
        aktion(name, daten) { if (name === 'scannen') scannen(daten || {}); },
        stufe(name) { hand.visible = name === 'einkaufen'; if (name !== 'einkaufen') imKorb.clear(); band.clear(); },
        teile: { ka, meinWagen, W, M },
    };
}
