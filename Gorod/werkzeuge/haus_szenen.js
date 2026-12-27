// Szenenbilder einer Geschichte: node werkzeuge/haus_szenen.js <zimmer> <zielordner> <geschichte 0–2> <satz,satz,…>   (Testserver Port 5090)
const { starte } = require('./raum_pruefen.js');
(async () => { const [m, o, g, n] = process.argv.slice(2); require('fs').mkdirSync(o, { recursive: true }); const t = await starte({ port: 5090, breite: 1200, hoehe: 760 });
  try { await t.oeffne(m, 'istoriya'); await t.page.evaluate((g) => document.querySelectorAll('.ge-karte')[g].click(), +g); await t.pause(500);
    for (const k of n.split(',')) { await t.page.evaluate((k) => document.querySelectorAll('.ge-saetze li')[k - 1].click(), +k); await t.ruhig(4000); await t.pause(200); await (await t.page.$('.szene-rahmen')).screenshot({ path: `${o}/st_${m}_${g}_${k}.png` }); }
    console.log(t.fehler.slice(0, 8)); } finally { await t.zu(); } })().catch(e => { console.error(e); process.exit(1); });
