// Unterrichtsstunden an der Wandtafel (Texte: inhalt.json → kino.filme, gleiche ids)
import schyot from './schyot.js';
import slozhenie from './slozhenie.js';
import vychitanie from './vychitanie.js';
import vremya from './vremya.js';
import bukvy from './bukvy.js';
import kto_chto from './kto_chto.js';
import rod from './rod.js';
import mnozhestvennoe from './mnozhestvennoe.js';
import glagol from './glagol.js';
import gde from './gde.js';
import { tafel, schreibe, unter, da, B, H, GELB, WEISS, ROT } from './kreide.js';

export const FILME = [schyot, slozhenie, vychitanie, vremya, bukvy, kto_chto, rod, mnozhestvennoe, glagol, gde];
export const film = (id) => FILME.find(f => f.id === id);

const blank = (s) => s.replace(/\u0301/g, '');
// Stundenanfang: leere, gewischte Tafel; dann schreibt die Lehrerin das Thema an
export function vorspann(c) { tafel(c); }
export function titel(c, t, f) {
    tafel(c);
    const thema = blank(f.ru); c.font = '700 84px "PT Serif"';
    const g = Math.min(84, 84 * (B - 140) / c.measureText(thema).width);
    schreibe(c, f.jahr.replace(/^№ (\d+)$/, '$1-й урок'), B / 2, 130, t, { groesse: 44, farbe: GELB, ab: 0.2, in: 0.5, aus: 'center' });
    schreibe(c, thema, B / 2, 270, t, { groesse: g, ab: 0.7, in: 1, aus: 'center' });
    unter(c, B * 0.3, B * 0.7, 340, t, { ab: 1.7 });
    c.save(); c.globalAlpha = da(t, 1.9, 0.5) * 0.85; c.fillStyle = WEISS; c.font = '600 32px Manrope'; c.textAlign = 'center'; c.fillText(f.de, B / 2, 410); c.restore();
}
export function schluss(c, t) {
    tafel(c);
    schreibe(c, 'Молодцы!', B / 2, 240, t, { groesse: 110, farbe: ROT, ab: 0.1, in: 0.6, aus: 'center' });
    schreibe(c, 'Урок окончен.', B / 2, 370, t, { groesse: 50, ab: 0.7, in: 0.5, aus: 'center' });
}
