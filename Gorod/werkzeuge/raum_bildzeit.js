// Echte Bildzeit je Standort in den Räumen: node werkzeuge/raum_bildzeit.js <raum> <raum> …   (Testserver Port 5090; Ziel: unter 16 ms auf der GT 710)
const { starte } = require('./raum_pruefen.js');
(async () => { const t = await starte({ port: 5090, breite: 1440, hoehe: 900, args: ['--disable-gpu-vsync', '--disable-frame-rate-limit'] });
  try { for (const m of process.argv.slice(2)) {
      await t.oeffne(m, 'entdecken'); await t.pause(1500); const z = [];
      const n = await t.page.evaluate(() => document.querySelectorAll('.r3-ort').length);
      for (let i = 0; i < n; i++) { await t.page.evaluate(i => document.querySelectorAll('.r3-ort')[i].click(), i); await t.ruhig(4000); z.push(await t.page.evaluate(() => Gorod.raum3d.offen().messen(40))); }
      console.log(m, z.map(x => x.mittel.toFixed(1)).join(' '), `ms; längstes Bild ${Math.max(...z.map(x => x.max)).toFixed(1)}`); }
    console.log(t.fehler.length ? t.fehler.slice(0, 5) : 'Konsole: sauber'); } finally { await t.zu(); } })().catch(e => { console.error(e); process.exit(1); });
