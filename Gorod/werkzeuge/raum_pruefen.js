// Prüfstand für die 3D-Räume: öffnet ein Modul headless, prüft Raster, Wörter, Hinführen, Aufrufe.
// Läuft NUR gegen einen eigenen Testserver (nie gegen den des Nutzers auf 5083):
//   PowerShell:  $env:GOROD_PORT='5090'; $env:GOROD_DATEN='<scratchpad>\daten'; python server.py
//   node werkzeuge/raum_pruefen.js <modul> --port 5090 [--bilder <ordner>] [--fein]
//   Nur „kommt das richtige Wort?“ (Bauplan mit pruefPunkte): --woerter
//   Schneller: gleichzeitig „--teil 0“ (nur Raster) und „--teil 1/3“, „--teil 2/3“, „--teil 3/3“ (nur Hinführen, je ein Drittel)
// Als Baustein für eigene Testskripte:
//   const { starte } = require('…/werkzeuge/raum_pruefen.js');
//   const t = await starte({ port: 5090 }); await t.oeffne('zhenskaya', 'hoeren'); await t.bild('C:/…/x.png'); await t.zu();
// Ton und fremde Server sind abgeschaltet (keine Azure-Anfragen); t.gesagt() liefert, was gesprochen worden wäre.

const path = require('path');
const puppeteer = require(path.join(__dirname, '..', '..', 'Vokabeltrainer', 'node_modules', 'puppeteer-core'));
const CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe';

// Höchstens zwei Prüfläufe zur Zeit (schwache Grafikkarte → sonst falsche Meldungen): Sperrordner mit der PID des Inhabers
const fs = require('fs'), os = require('os'), SPERRE = path.join(os.tmpdir(), 'gorod_pruefstand');
// Gerechte Reihenfolge: jeder Wartende legt eine Marke <startzeit>_<pid> ab, die älteste lebende ist dran
const SCHLANGE = path.join(os.tmpdir(), 'gorod_pruefstand_schlange');
const lebtNoch = (pid) => { try { process.kill(pid, 0); return true; } catch (e) { return e.code === 'EPERM'; } };
// Windows sperrt Dateien kurz, wenn zwei Wartende dieselbe tote Marke wegräumen (EPERM/EBUSY): kein Grund abzubrechen, der nächste Umlauf räumt auf
const raeume = (pfad) => { try { fs.rmSync(pfad, { recursive: true, force: true }); } catch (e) { if (!['EPERM', 'EBUSY', 'ENOTEMPTY', 'ENOENT', 'EACCES'].includes(e.code)) throw e; } };
function vorMir(marke) {
    return fs.readdirSync(SCHLANGE).sort().filter(n => n < marke).find(n => {
        if (lebtNoch(+n.split('_')[1])) return true;
        raeume(path.join(SCHLANGE, n)); return false;
    });
}
// Zwei Prüfplätze (27.12.2026): gewöhnliche Läufe nehmen den ersten freien, { allein: true } (Zeitmessung, Lichtbacken) belegt beide.
const PLAETZE = [SPERRE, SPERRE + '_2'];
function belege(platz) {
    try { fs.mkdirSync(platz); } catch (e) {
        if (e.code === 'EPERM' || e.code === 'EBUSY') return -1;                          // Platz wird gerade geräumt: gleich noch einmal
        if (e.code !== 'EEXIST') throw e;
        return besetzt(platz);
    }
    try { fs.writeFileSync(path.join(platz, 'pid'), String(process.pid)); return 0; } catch (e) { raeume(platz); return -1; }
}
function besetzt(platz) {
    let pid = 0;
    try { pid = +fs.readFileSync(path.join(platz, 'pid'), 'utf8'); } catch (e) { /* wird gerade angelegt */ }
    if (pid && !lebtNoch(pid)) raeume(platz);      // Inhaber abgestürzt: beim nächsten Versuch frei
    return pid || -1;
}
async function sperre({ allein = false, max = 5400000 } = {}) {
    const start = Date.now(), marke = `${start}_${process.pid}`, mein = new Set();
    fs.mkdirSync(SCHLANGE, { recursive: true }); fs.writeFileSync(path.join(SCHLANGE, marke), '');
    const weg = () => raeume(path.join(SCHLANGE, marke));
    const frei = () => { for (const p of mein) { try { if (+fs.readFileSync(path.join(p, 'pid'), 'utf8') === process.pid) fs.rmSync(p, { recursive: true, force: true }); } catch (e) { /* schon frei */ } } mein.clear(); };
    process.on('exit', () => { weg(); frei(); });
    for (let gesagt = false; ; gesagt = true) {
        let pid = 0;
        if (!vorMir(marke)) for (const p of PLAETZE) {
            if (mein.has(p)) continue;
            const wer = belege(p);
            if (!wer) mein.add(p); else pid = wer;
            if (mein.size && !allein) break;
        }
        if (mein.size >= (allein ? PLAETZE.length : 1)) break;
        if (Date.now() - start > max) throw new Error('Prüfstand seit langem belegt (PID ' + pid + ')');
        if (!gesagt) console.log('warte auf den Prüfstand …');
        await new Promise(r => setTimeout(r, 500 + Math.random() * 500));
    }
    weg();
    return frei;
}

async function starte({ port = 5090, breite = 1440, hoehe = 900, args = [] } = {}) {
    if (+port === 5083) throw new Error('5083 ist der Server des Nutzers – eigenen Testserver starten');
    const frei = await sperre({ allein: args.includes('--disable-frame-rate-limit') });
    const browser = await puppeteer.launch({
        executablePath: CHROME, headless: 'new',
        args: ['--ignore-gpu-blocklist', '--enable-gpu', '--mute-audio', '--no-first-run', ...args],
        defaultViewport: { width: breite, height: hoehe },
    });
    const page = await browser.newPage();
    const fehler = [];
    page.on('console', m => { if (['error', 'warn', 'warning'].includes(m.type()) && !/ERR_FAILED/.test(m.text())) fehler.push(`${m.type()}: ${m.text()}`); });
    page.on('pageerror', e => fehler.push('pageerror: ' + (e.stack || e.message)));
    page.on('response', r => { if (r.status() >= 400) fehler.push(`${r.status()} ${r.url()}`); });
    await page.setRequestInterception(true);
    page.on('request', r => (/^(data|blob):|^http:\/\/(localhost|127\.0\.0\.1)[:/]/.test(r.url()) ? r.continue() : r.abort()));
    await page.goto(`http://localhost:${port}/`, { waitUntil: 'load' });
    await page.waitForFunction(() => window.Gorod && Gorod.module && Gorod.module.length && document.querySelector('.stadt'), { timeout: 120000 });
    await page.evaluate(() => {
        window.__gesagt = [];
        Stimmen.sage = (t, f) => { window.__gesagt.push([t, f || 'erzaehler']); return new Promise(r => setTimeout(r, 30)); };
        Stimmen.vorabladen = () => {};
        Gorod.stand.raum3d_hilfe = true;      // Hilfekasten nicht ins Bild
    });
    const t = {
        browser, page, fehler,
        modulFehler: () => page.evaluate(() => Gorod.fehler),
        gesagt: () => page.evaluate(() => window.__gesagt.splice(0)),
        pause: (ms) => new Promise(r => setTimeout(r, ms)),
        // drei: false = gezeichnetes Ersatzbild
        async oeffne(modul, stufe, { drei = true } = {}) {
            await page.evaluate((m, d) => { Gorod.stand.raum3d_aus = !d; Gorod.oeffneModul(m); }, modul, drei);
            // fertig, wenn die Stufe läuft; startet der Raum nicht (Toast „3D konnte nicht starten“), sofort mit dem Grund abbrechen
            const wie = await (await page.waitForFunction((d) => (document.querySelector('.stufen button.aktiv') && (!d || Gorod.raum3d.offen()) ? 'da'
                : d && /3D konnte nicht starten/.test(document.body.textContent) ? 'kaputt' : false), { timeout: 45000 }, drei)).jsonValue();
            if (wie === 'kaputt') throw new Error('3D startet nicht:\n' + [...new Set(fehler)].slice(0, 8).join('\n'));
            await t.pause(400);
            if (stufe) await t.stufe(stufe);
        },
        async stufe(s) { await page.evaluate((x) => document.querySelector(`.stufen button[data-stufe="${x}"]`).click(), s); await t.pause(700); },
        // sofort hinstellen: { x, z, dreh, neig }
        async stelle(ort) { await page.evaluate((o) => Gorod.raum3d.offen().stelle(o), ort); await t.pause(250); },
        async ruhig(max = 9000) {            // warten, bis man angekommen ist
            let alt = '';
            for (let i = 0; i < max / 250; i++) {
                await t.pause(250);
                const i2 = await page.evaluate(() => { const r = Gorod.raum3d.offen().info(); return [r.x, r.z, r.dreh, r.neig].map(v => v.toFixed(3)).join(); });
                if (i2 === alt) return true;
                alt = i2;
            }
            return false;
        },
        async bild(datei) { await page.screenshot({ path: datei }); },
        info: () => page.evaluate(() => Gorod.raum3d.offen().info()),
        // echter Klick auf eine Bildstelle des Raums (−1 … 1)
        async tippe(nx, ny) {
            const r = await page.evaluate(() => { const b = document.querySelector('.r3 canvas').getBoundingClientRect(); return [b.left, b.top, b.width, b.height]; });
            await page.mouse.click(r[0] + (nx + 1) / 2 * r[2], r[1] + (1 - ny) / 2 * r[3]);
        },
        zu: async () => { await browser.close(); frei(); },
    };
    return t;
}

// Raster über das Bild: trifft jeder Tipp etwas mit Namen? Liefert { tipps, leer, stellen[] }
async function raster(t, orte, { fein = false } = {}) {
    return t.page.evaluate(async (orte, fein) => {
        const raum = Gorod.raum3d.offen(), schritt = fein ? 0.04 : 0.08, erg = { tipps: 0, leer: 0, stellen: [], aufrufe: 0, dreiecke: 0 };
        const bild = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
        for (const o of orte) for (let d = 0; d < 8; d++) for (const n of [-0.5, 0, 0.55]) {
            raum.stelle({ x: o.x, z: o.z, dreh: d * Math.PI / 4, neig: n });
            await bild();
            const i = raum.info();
            erg.aufrufe = Math.max(erg.aufrufe, i.aufrufe); erg.dreiecke = Math.max(erg.dreiecke, i.dreiecke);
            for (let x = -0.96; x <= 0.97; x += schritt) for (let y = -0.96; y <= 0.97; y += schritt * 1.5) {
                erg.tipps++;
                const t2 = raum.tippTest(x, y);
                if (!t2 || !(t2.hs || t2.name || t2.boden || t2.frag)) { erg.leer++; if (erg.stellen.length < 25) erg.stellen.push({ x: +o.x.toFixed(1), z: +o.z.toFixed(1), dreh: +(d * Math.PI / 4).toFixed(2), neig: n, nx: +x.toFixed(2), ny: +y.toFixed(2), d: t2 && t2.d }); }
            }
        }
        return erg;
    }, orte, fein);
}

// Kommt beim Antippen das RICHTIGE Wort? (Das Raster zählt nur, ob überhaupt eins kommt.) Braucht plan.pruefPunkte() im Bauplan.
async function richtig(t, stand, nr = 1, von = 1) {
    return t.page.evaluate(async (orte, nr, von) => {
        const raum = Gorod.raum3d.offen(), erg = { n: 0, falsch: 0, arten: {} };
        const bild = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
        for (const o of [...orte, ...raum.wegpunkte()].filter((x, i) => i % von === nr - 1)) for (let d = 0; d < 8; d++) for (const n of [-0.55, -0.2, 0.1]) {
            raum.stelle({ x: o.x, z: o.z, dreh: d * Math.PI / 4, neig: n });
            await bild();
            const i = raum.info();
            for (const q of raum.tippRichtig()) {
                erg.n++;
                if (q.ok) continue;
                erg.falsch++;
                const a = erg.arten[`${q.was}: ${q.soll} → ${q.ist}`] = erg.arten[`${q.was}: ${q.soll} → ${q.ist}`] || { n: 0, bei: { x: +i.x.toFixed(1), z: +i.z.toFixed(1), dreh: +i.dreh.toFixed(2), neig: n, nx: q.nx, ny: q.ny } };
                a.n++;
            }
        }
        return erg;
    }, stand, nr, von);
}

// Führt der Knopf „Hinführen“ zu allem? Danach muss ein Tipp irgendwo im Bild das Gesuchte treffen.
async function hinfuehren(t, ids, start) {
    const schlecht = [];
    for (const { id, ru } of ids) {
        await t.stelle(start);
        const ok = await t.page.evaluate((i) => Gorod.raum3d.offen().fuehreZu(i), id);
        await t.page.evaluate(() => Gorod.raum3d.offen().angekommen(null, 20));      // Weg zu Ende (headless unter Last dauert er lange)
        await t.ruhig();
        const da = ok && await t.page.evaluate((i, ru) => {
            const r = Gorod.raum3d.offen();
            for (let x = -0.9; x <= 0.91; x += 0.03) for (let y = -0.9; y <= 0.91; y += 0.03) {
                const q = r.tippTest(x, y);
                if (q && (q.hs === i || (ru && (q.name === ru || q.boden === ru)))) return true;
            }
            return false;
        }, id, ru || null);
        if (!da) schlecht.push(id);
    }
    return schlecht;
}

module.exports = { sperre, starte, raster, richtig, hinfuehren };

if (require.main === module) (async () => {
    const a = process.argv.slice(2), modul = a[0], wert = (n, s) => (a.includes(n) ? a[a.indexOf(n) + 1] : s);
    const t = await starte({ port: +wert('--port', 5090) });
    try {
        const mf = await t.modulFehler();
        if (mf.length) console.log('Modul-Fehler:', mf);
        await t.oeffne(modul, 'entdecken');
        const ordner = wert('--bilder', null);
        const orte = await t.page.evaluate(() => [...document.querySelectorAll('.r3-ort')].length);
        const stand = [await t.info()];
        for (let i = 0; i < (a.includes('--woerter') ? 0 : orte); i++) {          // die Wortprüfung nimmt die Wegpunkte
            await t.page.evaluate((n) => document.querySelectorAll('.r3-ort')[n].click(), i);
            await t.ruhig();
            stand.push(await t.info());
            if (ordner) await t.bild(path.join(ordner, `${modul}_ort${i + 1}.png`));
        }
        const teil = wert('--teil', ''), [nr, von] = teil.split('/').map(Number);
        const r = teil && teil !== '0' || a.includes('--woerter') ? null : await raster(t, stand, { fein: a.includes('--fein') });
        if (r) console.log(`Raster: ${r.tipps} Tipps, ${r.leer} ins Leere; höchstens ${r.aufrufe} Aufrufe / ${r.dreiecke} Dreiecke`);
        if (r && r.leer) console.log(r.stellen.map(s => JSON.stringify(s)).join('\n'));
        const w = teil && teil !== '0' && !a.includes('--woerter') ? { n: 0 } : await richtig(t, stand, nr || 1, von || 1);
        if (w.n) {
            console.log(`Richtiges Wort: ${w.n - w.falsch}/${w.n} sichtbare Dinge`);
            Object.entries(w.arten).sort((x, y) => y[1].n - x[1].n).slice(0, 40).forEach(([a, b]) => console.log(`  ${b.n}× ${a}  ${JSON.stringify(b.bei)}`));
        }
        const inh = await t.page.evaluate((m) => { const i = Gorod.inhalte[m]; return { w: i.woerter.map(x => ({ id: x.hotspot })), u: (i.umgebung || []).map(x => ({ id: x.id, ru: x.ru })) }; }, modul);
        if (teil === '0' || a.includes('--woerter')) inh.w = inh.u = [];
        if (von) { inh.w = inh.w.filter((x, i) => i % von === nr - 1); inh.u = inh.u.filter((x, i) => i % von === nr - 1); }
        const s1 = await hinfuehren(t, inh.w, stand[0]), s2 = await hinfuehren(t, inh.u, stand[0]);
        console.log(`Hinführen: Wörter ${inh.w.length - s1.length}/${inh.w.length}${s1.length ? ' – fehlt: ' + s1 : ''}; Drumherum ${inh.u.length - s2.length}/${inh.u.length}${s2.length ? ' – fehlt: ' + s2 : ''}`);
        console.log(t.fehler.length ? 'Konsole:\n' + [...new Set(t.fehler)].join('\n') : 'Konsole: sauber');
    } finally { await t.zu(); }
})().catch(e => { console.error(e); process.exit(1); });
