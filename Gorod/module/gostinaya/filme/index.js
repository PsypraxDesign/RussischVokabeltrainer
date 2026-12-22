// Fernsehprogramm im Wohnzimmer (Texte: inhalt.json → kino.filme, gleiche ids)
import pogoda from './pogoda.js';
import novosti from './novosti.js';
import reklama from './reklama.js';
import zveri from './zveri.js';
import sport from './sport.js';
import lyubov from './lyubov.js';
import detektiv from './detektiv.js';
import kosmolyot from './kosmolyot.js';

export const FILME = [pogoda, novosti, reklama, zveri, sport, lyubov, detektiv, kosmolyot];
export const film = (id) => FILME.find(f => f.id === id);
