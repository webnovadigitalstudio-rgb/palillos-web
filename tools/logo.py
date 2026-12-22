"""Vectoritza el logo (avatar d'Instagram, 320 px) en peces separades: assets/logo.json."""
import cv2, numpy as np, potrace, json
from pathlib import Path
A=Path(__file__).resolve().parent.parent
g=cv2.imread(str(A/'_fonts/ig/logo.jpg'),0); E=6
g=cv2.resize(g,None,fx=E,fy=E,interpolation=cv2.INTER_LANCZOS4); g=cv2.GaussianBlur(g,(0,0),3.2)
b=(g<128).astype(np.uint8)
# peces = components connexes de tinta (cada lletra surt sola); les petites s'uneixen a la més propera
n,lab,st,ce=cv2.connectedComponentsWithStats(b,connectivity=8)
P=[]
for i in range(1,n):
    x,y,w,h,a=st[i]
    if a<60: continue
    bm=potrace.Bitmap(np.where(lab==i,0,255).astype(np.uint8)); pl=bm.trace(turdsize=30,alphamax=1.0,opttolerance=0.6)
    d=''
    f=lambda p:f'{p.x/E:.1f} {p.y/E:.1f}'
    for c in pl:
        d+='M'+f(c.start_point)
        for s in c.segments: d+=('L'+f(s.c)+'L'+f(s.end_point)) if s.is_corner else ('C'+f(s.c1)+' '+f(s.c2)+' '+f(s.end_point))
        d+='Z'
    P.append(dict(x=round(x/E,1),y=round(y/E,1),w=round(w/E,1),h=round(h/E,1),d=d))
P.sort(key=lambda p:(p['y']>105,p['x']))
json.dump(P,open(A/'src/logo.json','w'))
for k,p in enumerate(P): print(k,p['x'],p['y'],p['w'],p['h'],len(p['d']))
col=['#e33','#07a','#292','#a3a','#d80','#0aa','#555']
s=''.join(f'<path fill="{col[k%7]}" fill-rule="evenodd" d="{p["d"]}"/>' for k,p in enumerate(P))
open(A/'_fonts/logo-prova.html','w').write(f'<body style="margin:0;background:#fff"><svg viewBox="0 0 320 320" width="900" height="900">{s}</svg>')
