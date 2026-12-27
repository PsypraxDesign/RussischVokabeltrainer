// Aufführungen im Bolschoi (Texte: inhalt.json → kino.filme, gleiche ids)
import ozero from './ozero.js';
import nuss from './nuss.js';
import boris from './boris.js';
import kartinki from './kartinki.js';
import zharptitsa from './zharptitsa.js';
import petrushka from './petrushka.js';
import vesna from './vesna.js';
import ledi from './ledi.js';

export const FILME = [ozero, nuss, boris, kartinki, zharptitsa, petrushka, vesna, ledi];
export const film = (id) => FILME.find(f => f.id === id);
export * from '/module/mavzoley/filme/pinsel.js';
