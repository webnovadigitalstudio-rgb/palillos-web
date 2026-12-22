"""Dibuixa el pantà de Sant Antoni amb palets verticals (dades d'OpenStreetMap) a src/mapa.svg."""
import json,math,random
from pathlib import Path
A=Path(__file__).resolve().parent.parent
P=json.load(open(A/'tools/panta.json',encoding='utf-8'))
W=520; x0,x1,y0,y1=.900,.985,42.174,42.252; k=W/(x1-x0); ky=k/math.cos(math.radians(42.21)); H=round((y1-y0)*ky)
X=lambda lo:(lo-x0)*k
Y=lambda la:(y1-la)*ky
pts=[(X(a),Y(b)) for a,b in P]; random.seed(7); S=[]; x=min(p[0] for p in pts)+2
while x<max(p[0] for p in pts):
    ys=sorted(a[1]+(x-a[0])*(b[1]-a[1])/(b[0]-a[0]) for a,b in zip(pts,pts[1:]+pts[:1]) if (a[0]<=x)!=(b[0]<=x))
    for a,b in zip(ys[::2],ys[1::2]):
        if b-a>3: S.append((x+random.uniform(-.5,.5),a,x+random.uniform(-1.2,1.2),b))
    x+=6.2
o=[f'<svg class="mapa" viewBox="0 0 {W} {H}" role="img" aria-label="[[Mapa del pantà de Sant Antoni amb el Piolet i Salàs de Pallars||Mapa del pantano de Sant Antoni con el Piolet y Salàs de Pallars]]"><g class="aigua">']
o+=[f'<path style="--i:{i}" d="M{a:.1f} {b:.1f}L{c:.1f} {d:.1f}"/>' for i,(a,b,c,d) in enumerate(S)]
o.append('</g>')
for n,la,lo,dx,dy,an,cl in [('la Pobla de Segur',42.2474,.9673,-10,5,'end','p'),('Talarn',42.1860,.8995+.003,10,5,'start','p'),('Restaurant Salasse',42.21164,.93229,-14,6,'end','g'),('el Piolet',42.20448,.93849,-14,8,'end','g')]:
    x,y=X(lo),Y(la); o.append(f'<circle class="{cl}" cx="{x:.1f}" cy="{y:.1f}" r="{7 if cl=="g" else 3.5}"/><text class="{cl}" x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{an}">{n}</text>')
o.append('</svg>'); (A/'src/mapa.svg').write_text('\n'.join(o),encoding='utf-8'); print(len(S),H)
