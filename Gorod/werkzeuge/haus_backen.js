// Endgültiges Licht für Räume aus haus_blender, einer nach dem anderen; hält dabei den Prüfstand frei (sonst falsche Messungen)
//   node werkzeuge/haus_backen.js <raum> [<raum> …]
const { spawn } = require('child_process'), path = require('path');
const { sperre } = require('./raum_pruefen.js');
const BLENDER = 'C:/Program Files/Blender Foundation/Blender 4.5/blender.exe';
(async () => {
    for (const raum of process.argv.slice(2)) {
        const frei = await sperre({ allein: true }), start = Date.now(); let aus = '';
        const code = await new Promise(r => {
            const p = spawn(BLENDER, ['-b', '--factory-startup', '-P', path.join(__dirname, 'zug_blender', 'backen.py'), '--', raum], { cwd: path.join(__dirname, '..') });
            p.stdout.on('data', d => aus += d); p.stderr.on('data', d => aus += d); p.on('close', r);
        });
        frei();
        const wichtig = aus.split(/\r?\n/).filter(z => /Error|Traceback|LOCH|FLIMMERN|WARN|Dreiecke:|nie zu sehen|\] fertig/.test(z)).map(z => z.slice(0, 200));
        console.log(`== ${raum}: Ende ${code}, ${((Date.now() - start) / 60000).toFixed(1)} min\n` + wichtig.slice(-10).join('\n'));
        await new Promise(r => setTimeout(r, 1500));      // wer wartet, kommt dazwischen
    }
    process.exit(0);
})();
