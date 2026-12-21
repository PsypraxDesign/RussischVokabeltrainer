// Alle Filme des Kinos im Mausoleum in zeitlicher Reihenfolge (Texte: inhalt.json → kino.filme, gleiche ids)
import rus from './rus.js';
import kreshchenie from './kreshchenie.js';
import mongoly from './mongoly.js';
import nevskiy from './nevskiy.js';
import groznyy from './groznyy.js';
import smuta from './smuta.js';
import pyotr from './pyotr.js';
import ekaterina from './ekaterina.js';
import voyna1812 from './voyna1812.js';
import krepostnoe from './krepostnoe.js';
import revolyutsiya from './revolyutsiya.js';
import sssr from './sssr.js';
import stalin from './stalin.js';
import voyna1941 from './voyna1941.js';
import kosmos from './kosmos.js';
import perestroyka from './perestroyka.js';
import rossiya from './rossiya.js';
import platz from './platz.js';

export const FILME = [rus, kreshchenie, mongoly, nevskiy, groznyy, smuta, pyotr, ekaterina, voyna1812, krepostnoe, revolyutsiya, sssr, stalin, voyna1941, kosmos, perestroyka, rossiya, platz];
export const film = (id) => FILME.find(f => f.id === id);
