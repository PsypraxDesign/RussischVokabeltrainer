"""Musterschau der Kleidungsstücke (nur ansehen: --bilder)."""
import stoffe
from kit import *
from werkstatt import flaeche
AUGEN = [(0, 0, 1, 1)]


def bau():
    stoffe.alles(); kiste('d_nische', -3.2, -0.02, -0.5, 3.2, 2.4, -0.4, r=0); flaeche('d_boden', -4, -0.4, 4, 5, 0)
    stange(-3, 3, 1.86, 0, -0.4)
    reihe(kleid, ['t_rot'], -3, -2.1, 1.86, 0); reihe(kleid, ['t_blau'], -2.0, -1.1, 1.86, 0, kurz=True); reihe(rock, ['t_schwarz'], -1.0, -0.2, 1.86, 0)
    reihe(hose, ['t_blau'], -0.1, 0.7, 1.86, 0); reihe(mantel, ['t_beige'], 0.8, 1.7, 1.86, 0); reihe(jacke, ['t_gruen'], 1.8, 2.7, 1.86, 0)
    stange(-3, 3, 1.65, 1.6)
    for i, f in enumerate(('t_tweed', 't_streif', 't_schwarz')):
        anzug(f, -2.6 + i * 0.6, 1.65, 1.6)
    sakko('t_braun', -0.8, 1.65, 1.6); bluse('t_weiss', -0.2, 1.65, 1.6); mantel('t_grau', 0.4, 1.65, 1.6, damen=False); hose('t_beige', 1.0, 1.65, 1.6, guertel='l_braun')
    rundtisch(2.0, 2.6, 0.5, 0.82); handtasche('l_braun', 1.82, 0.82, 2.55, 20); handtasche('l_rot', 2.2, 0.82, 2.7, -20)
    for i, q in enumerate((('pumps', 'l_schwarz'), ('stiefel', 'l_braun'), ('halb', 'l_schwarz'))): paar(*q, -1.6 + i * 0.5, 0.3, 2.9, 20)
    kiste('d_lack', -2, 0, 2.6, 1.2, 0.3, 3.2)
    stapel(['s_rot'], 0.0, 0.3, 2.9, 0); stapel(['t_weiss'], 0.5, 0.3, 2.9, 0, kragen=True); hut('t_beige', 't_beere', 0.9, 0.3, 2.9)
    sessel(-2.7, 3.0, 40, 'd_samt', 'd_samt_d'); hutschachtel(2.8, 0, 3); strauss(2.0, 0.82, 2.35)
