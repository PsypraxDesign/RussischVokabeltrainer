// Wiederholen-Knöpfe in den Geschichten: jeder Satz jeder Geschichte (gezeichnetes Bild: Untertitel; 3D-Raum: Sprechblase am Kopf).
// node werkzeuge/geschichten_pruefen.js <2d|3d> <modul,modul,…>   (Testserver Port 5090; 3d prüft je Raum die erste Geschichte)
const { starte } = require('./raum_pruefen.js');
(async () => { const drei = process.argv[2] === '3d', t = await starte({ port: 5090, breite: 1280, hoehe: 800 }), p = t.page; let summe = 0, mangel = 0;
  try { await p.evaluate(() => { window.__s = []; Stimmen.sage = x => { window.__s.push(x); return new Promise(() => {}); }; });      // Sätze enden nicht von selbst: die Prüfung blättert
    for (const m of process.argv[3].split(',')) { await t.oeffne(m, 'istoriya', { drei }); await t.pause(drei ? 1200 : 150);
      const r = await p.evaluate(async drei => { const w = ms => new Promise(r => setTimeout(r, ms)), g = x => x.replace(/\u0301|[^а-яёa-z0-9]/gi, '').toLowerCase(), o = { n: 0, blasen: 0, fehlt: [] };
        const teste = (b, was, soll) => { const k = b && b.querySelector('.satz-hoer,.blase-hoer'); if (!k) return o.fehlt.push(was + ' ohne Knopf: ' + soll.slice(0, 40)); window.__s = []; k.click(); if (window.__s.length !== 1 || g(window.__s[0]) !== g(soll)) o.fehlt.push(was + ' spricht anderes: ' + soll.slice(0, 40)); };
        const zahl = drei ? 1 : document.querySelectorAll('.ge-karte').length;
        for (let i = 0; i < zahl; i++) { document.querySelectorAll('.ge-karte')[i].click(); await w(60); const N = document.querySelectorAll('.ge-saetze li').length;
          for (let k = 0; k < N; k++) { const li = document.querySelectorAll('.ge-saetze li')[k]; li.querySelector('.ge-nr').click(); await w(drei ? 500 : 15);
            const ti = document.querySelector('.ge-titel'); const soll = ti ? ti.querySelector('.ru').textContent : '?'; o.n++; teste(ti, 'Untertitel', soll);
            if (ti && ti.classList.contains('spricht')) { const b = document.querySelector('#blase'); o.blasen++; teste(b && !b.hidden ? b : null, 'Blase', soll); } }
          document.querySelector('#ge-alle').click(); await w(60); }
        return o; }, drei);
      summe += r.n; mangel += r.fehlt.length; console.log(m, `${r.n} Sätze, ${r.blasen} Blasen`, r.fehlt.length ? 'FEHLT ' + JSON.stringify(r.fehlt.slice(0, 4)) : 'ok'); }
    console.log(`${summe} Sätze, ${mangel} Mängel; Konsole ${JSON.stringify(t.fehler.slice(0, 4))}`); } finally { await t.zu(); } })().catch(e => { console.error(e); process.exit(1); });
