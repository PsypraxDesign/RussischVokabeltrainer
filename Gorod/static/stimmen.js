// Город — Sprachausgabe
// Azure-Stimmen aus dem Vokabeltrainer (/geteilt/azure-tts.js); ohne Schlüssel
// springen die russischen Browser-Stimmen ein.
//
// Figuren haben feste Stimmen, damit man im Dialog hört, wer spricht:
//   erzaehler  – in der Kopfleiste wählbar (Wimmelbild, Hören & Zeigen)
//   weiblich   – Дария (z. B. die Kellnerin)
//   maennlich  – Дмитрий (man selbst)

(function () {
    const RATE = 0.9;
    const FIGUREN_AZURE = { weiblich: 'ru-RU-DariyaNeural', maennlich: 'ru-RU-DmitryNeural' };
    const hatAzure = () => typeof isAzureConfigured === 'function' && isAzureConfigured();

    let browserStimmen = [];
    let erzaehler = null;        // gewählte Stimme (Azure-Objekt oder Browser-Stimme)
    let beiStoerung = () => {};  // setzt der Kern: zeigt einen Hinweis

    // ---- Ton-Protokoll (Fehlersuche, 14.12.2026): jede Ausgabe, jeder Abbruch, jeder Fehler landet in
    // daten/ton.log (POST /api/tonprotokoll). Die Kennung unterscheidet mehrere offene Fenster.
    const SEITE = Math.random().toString(36).slice(2, 6);
    let puffer = [];
    function senden() {
        if (!puffer.length) return;
        const text = puffer.join('\n');
        puffer = [];
        try { navigator.sendBeacon('/api/tonprotokoll', new Blob([text], { type: 'text/plain' })); } catch (e) { /* egal */ }
    }
    function prot(...teile) {
        puffer.push(`${new Date().toISOString().slice(11, 23)} [${SEITE}] ${teile.join(' ')}`);
        if (puffer.length === 1) setTimeout(senden, 700);
    }
    addEventListener('pagehide', senden);
    // Wer hat gerufen? Zwei Stufen des Aufrufstapels, ohne Server-Adresse
    const wer = () => (new Error().stack || '').split('\n').slice(3, 6)
        .map(s => s.trim().replace(/^at /, '').replace(location.origin, '')).join(' < ');
    // Auch Aufrufe der Browser-Stimme und Tonwiedergaben, die nicht von hier kommen, protokollieren
    const echtSpeak = speechSynthesis.speak.bind(speechSynthesis);
    speechSynthesis.speak = (u) => {
        prot('BROWSER-STIMME:', JSON.stringify(u.text), 'Stimme', u.voice ? u.voice.name : '(Standard)', '|', wer());
        u.addEventListener('start', () => prot('  Browser-Stimme beginnt'));
        u.addEventListener('end', () => prot('  Browser-Stimme fertig'));
        u.addEventListener('error', (e) => prot('  Browser-Stimme Fehler', e.error));
        echtSpeak(u);
    };
    let inHalle = false;         // die laufende Ausgabe kommt aus den Lautsprechern (static/lautsprecher.js)
    const echtPlay = HTMLMediaElement.prototype.play;
    HTMLMediaElement.prototype.play = function () {
        const halle = inHalle && String(this.src).startsWith('blob:') && window.Lautsprecher && Lautsprecher.leite(this, inHalle);
        prot('  Audio.play', halle ? `(Lautsprecher ${inHalle === true ? 'halle' : inHalle})` : inHalle ? '(OHNE Lautsprecher: Ton gesperrt)' : '', (this.src || '').slice(0, 30), '|', wer());
        return echtPlay.apply(this, arguments);
    };
    prot('Seite geladen', location.pathname, 'Fenster', document.visibilityState);

    function bereinigen(text) {
        if (typeof cleanTextForSpeech === 'function') return cleanTextForSpeech(text);
        return String(text).normalize('NFD').replace(/́/g, '').normalize('NFC');
    }

    // Edge spielt Ton erst nach dem ersten Klick in die Seite.
    function darfTon() {
        return !navigator.userActivation || navigator.userActivation.hasBeenActive;
    }

    function liste() {
        const azure = hatAzure() ? AZURE_VOICES : [];
        return azure.concat(browserStimmen.filter(v => v.lang.startsWith('ru')));
    }

    function geschlecht(v) {
        if (v.gender) return v.gender;
        if (typeof getVoiceGender === 'function') return getVoiceGender(v);
        return 'unknown';
    }

    function azureName(figur) {
        if (figur === 'weiblich' || figur === 'maennlich') return FIGUREN_AZURE[figur];
        return erzaehler && erzaehler.azure ? erzaehler.name : 'ru-RU-SvetlanaNeural';
    }

    // Läuft gerade eine Ausgabe? (Die Lautsprecher am Flughafen warten, bis Ruhe ist.)
    let aktiv = null, stillAb = 0;
    let wartet = null;           // Azure-Wiederholung, die gerade wartet: stop() bricht sie ab
    function fertig(t) { if (aktiv === t) { aktiv = null; stillAb = performance.now(); } }

    function stop() {
        if (aktiv || wartet) prot('stop', '|', wer());
        if (wartet) { const w = wartet; wartet = null; w(); }
        if (typeof stopAzureSpeech === 'function') stopAzureSpeech();
        speechSynthesis.cancel();
        if (aktiv) { aktiv = null; stillAb = performance.now(); }
    }

    function perBrowser(text, figur) {
        return new Promise(resolve => {
            const u = new SpeechSynthesisUtterance(text);
            u.lang = 'ru-RU';
            u.rate = RATE;
            const ru = browserStimmen.filter(v => v.lang.startsWith('ru'));
            if (figur === 'weiblich' || figur === 'maennlich') {
                const passend = ru.find(v => geschlecht(v) === (figur === 'weiblich' ? 'female' : 'male'));
                if (passend) u.voice = passend;
            } else if (erzaehler && !erzaehler.azure) {
                u.voice = erzaehler;
            }
            const notbremse = setTimeout(resolve, 9000);   // manche Browser melden das Ende nie
            u.onend = () => { clearTimeout(notbremse); resolve(); };
            u.onerror = (e) => {
                clearTimeout(notbremse);
                if (e.error && e.error !== 'interrupted' && e.error !== 'canceled') {
                    beiStoerung(`Browser-Stimme ausgefallen (${e.error}).`);
                }
                resolve();
            };
            speechSynthesis.speak(u);
        });
    }

    // Spricht russischen Text. Löst auf, wenn fertig oder abgebrochen. opt.halle: Lautsprecherdurchsage mit Hall
    function sage(text, figur = 'erzaehler', opt = {}) {
        stop();
        inHalle = opt.halle || false;
        if (inHalle && darfTon() && window.Lautsprecher) Lautsprecher.bereit();
        const sauber = bereinigen(text);
        if (!sauber || !darfTon()) return Promise.resolve();
        const t = aktiv = {};
        prot('sage', figur, JSON.stringify(sauber), '|', wer());
        return ausgabe(sauber, figur, t).then(() => fertig(t));
    }
    // Azure-Störungen: Ein kurzer Aussetzer (Netz, Kontingent, Wiedergabe) wird zweimal neu versucht –
    // die blecherne Browser-Stimme mitten in ein Gespräch mit Azure-Stimmen springen zu lassen, klingt
    // nach Computer. Sie springt nur ein, wenn Azure gar nicht geht (Schlüssel fehlt oder ungültig).
    // Klappt es auch beim dritten Mal nicht, bleibt es still; der Satz lässt sich antippen und neu hören.
    const DAUERHAFT = ['auth', 'config'];
    const GRUENDE = { auth: 'Schlüssel ungültig', quota: 'Kontingent erschöpft', network: 'keine Verbindung', config: 'Schlüssel fehlt', http: 'Dienst antwortet nicht', audio: 'Wiedergabe gestört' };
    function ausgabe(sauber, figur, t) {
        const azureMoeglich = hatAzure() && (figur !== 'erzaehler' || !erzaehler || erzaehler.azure);
        if (!azureMoeglich) return perBrowser(sauber, figur);
        return new Promise(resolve => {
            let versuch = 0;
            const los = () => playAzureSpeech(sauber, azureName(figur), RATE, {
                onStart: () => prot('  Azure beginnt', azureName(figur).replace('ru-RU-', ''), versuch ? `(Versuch ${versuch + 1})` : ''),
                onEnd: () => { prot('  Azure fertig'); resolve(); },
                onCancel: () => { prot('  Azure abgebrochen'); resolve(); },
                onError: (err) => {
                    const code = err && err.code;
                    prot('  AZURE-FEHLER', code, err && err.message, aktiv !== t ? '(schon ersetzt)' : '');
                    if (aktiv !== t) return resolve();          // inzwischen spricht schon der nächste Satz
                    console.warn('[Stimmen] Azure-Fehler:', code, err && err.message, '–', sauber);
                    const grund = GRUENDE[code] || (err && err.message) || 'unbekannt';
                    if (DAUERHAFT.includes(code)) {
                        beiStoerung(`Azure-Stimme gestört: ${grund} – Browser-Stimme springt ein.`);
                        perBrowser(sauber, figur).then(resolve);
                        return;
                    }
                    if (versuch++ < 2) {
                        const uhr = setTimeout(() => { wartet = null; los(); }, 600 * versuch);
                        wartet = () => { clearTimeout(uhr); resolve(); };
                        return;
                    }
                    beiStoerung(`Azure-Stimme gerade nicht erreichbar (${grund}). Tippe den Satz an, um ihn noch einmal zu hören.`);
                    resolve();
                }
            });
            los();
        });
    }

    function vorabladen(text, figur = 'erzaehler') {
        if (!hatAzure()) return;
        prefetchAzureAudio(bereinigen(text), azureName(figur), RATE);
    }

    function waehlen(name) {
        erzaehler = liste().find(v => v.name === name) || erzaehler;
    }

    function laden(onFertig) {
        const neu = () => {
            browserStimmen = speechSynthesis.getVoices();
            if (!erzaehler) erzaehler = liste().find(v => v.azure) || liste()[0] || null;
            prot('Stimmen geladen: Azure', hatAzure(), '· Erzähler', erzaehler ? erzaehler.name : '–', '· Browser-Stimmen ru', browserStimmen.filter(v => v.lang.startsWith('ru')).length);
            onFertig && onFertig();
        };
        speechSynthesis.onvoiceschanged = neu;
        neu();
    }

    window.Stimmen = {
        sage, stop, vorabladen, liste, waehlen, laden, darfTon, geschlecht,
        // ms seit dem Ende der letzten Ausgabe; 0, solange gesprochen wird
        ruhe: () => (aktiv ? 0 : performance.now() - stillAb),
        get erzaehler() { return erzaehler; },
        set beiStoerung(fn) { beiStoerung = fn; },
        get mitAzure() { return hatAzure(); }
    };
})();
