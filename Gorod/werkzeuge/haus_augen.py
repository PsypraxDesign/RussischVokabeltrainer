# Prüft AUGEN aller Haus-Räume (haus_blender): begehbare Stellen (vom Start aus erreichbar), die kein Rechteck in AUGEN abdeckt: dort können Flächen fehlen
import re,json,glob,os
from collections import deque
for p in sorted(glob.glob('module/dom/modell/*.json')):
    r=os.path.basename(p)[:-5]; d=json.load(open(p,encoding='utf8'))
    if 'hindernisse' not in d or not os.path.exists(f'module/{r}/inhalt.json'): continue
    s=open(f'werkzeuge/haus_blender/{r}.py',encoding='utf8').read(); m=re.search(r'^AUGEN\s*(?:\[:\])?\s*=\s*(\[.*?\])\s*(?:#.*)?$',s,re.M|re.S)
    try: A=eval(m.group(1)) if m else None
    except Exception as e: A=None
    R=json.load(open(f'module/{r}/inhalt.json',encoding='utf8'))['raum']; g=R.get('grenzen') or [d['raum'][0],d['raum'][2],d['raum'][3],d['raum'][5]]
    if A is None: print(r,'AUGEN nicht lesbar'); continue
    st=.15; rr=.3; H=d['hindernisse']
    frei=lambda x,z: g[0]+rr<=x<=g[2]-rr and g[1]+rr<=z<=g[3]-rr and not any(h[0]-rr<x<h[2]+rr and h[1]-rr<z<h[3]+rr for h in H)
    s0=(round(R['start']['x']/st),round(R['start']['z']/st))
    if not frei(s0[0]*st,s0[1]*st): s0=min(((a,b) for a in range(s0[0]-14,s0[0]+15) for b in range(s0[1]-14,s0[1]+15) if frei(a*st,b*st)),key=lambda c:(c[0]-s0[0])**2+(c[1]-s0[1])**2,default=s0)     # Start dicht an einem Möbel: nächste freie Stelle
    q=deque([s0]); ges={s0}
    while q:
        a,b=q.popleft()
        for c in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
            if c not in ges and frei(c[0]*st,c[1]*st): ges.add(c); q.append(c)
    fehlt=[(round(a*st,2),round(b*st,2)) for a,b in ges if not any(min(t[0],t[2])-.35<=a*st<=max(t[0],t[2])+.35 and min(t[1],t[3])-.35<=b*st<=max(t[1],t[3])+.35 for t in A)]
    if fehlt:
        xs=[f[0] for f in fehlt]; zs=[f[1] for f in fehlt]; print(r,f'{len(fehlt)} von {len(ges)} begehbaren Stellen ohne Auge, x {min(xs)}..{max(xs)}, z {min(zs)}..{max(zs)}')
    else: print(r,'ok',len(ges))
