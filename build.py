"""Genera index.html (català) i es/index.html (castellà) a partir de src/pagina.html.
[[català||castellano]]  {{IMG:nom}}  {{LOGO}}  {{MAPA}}  {{R}} arrel  {{LANG}}  {{ALT}}  {{V}}  {{URL}}
On se serveix ara: canvia SEU ('salasse' o 'piolet') i torna a fer `python build.py`."""
import re,time,json
from pathlib import Path
from PIL import Image
SEU='salasse'
A=Path(__file__).resolve().parent
URL='https://webnovadigitalstudio-rgb.github.io/palillos-web/'
src=(A/'src/pagina.html').read_text(encoding='utf-8').replace('{{MAPA}}',(A/'src/mapa.svg').read_text(encoding='utf-8'))
src=re.sub(r'<!--SEU:(\w+)-->(.*?)<!--/SEU-->',lambda m:m[2] if m[1]==SEU else '',src,flags=re.S)
L=json.loads((A/'src/logo.json').read_text()); V=str(int(time.time()))
def cl(k,p):
    if p['y']>245: return 'taula'
    if p['y']>118: return 'gran'
    if 78<p['y']<104 and p['w']<16: return 'dels'
    return 'ma'
LOGO='<svg class="logo" viewBox="28 14 258 308" aria-hidden="true">'+''.join(f'<path class="{cl(k,p)}" style="--k:{k}" d="{p["d"]}"/>' for k,p in enumerate(L))+'</svg>'
def img(n,r):
    v=sorted((A/'assets/img').glob(f'{n}-*.webp'),key=lambda p:int(p.stem.rsplit('-',1)[1]))
    if not v: raise SystemExit('Falta '+n)
    m=[(p.name,*Image.open(p).size) for p in v]; g=m[-1]
    return f'src="{r}assets/img/{m[min(1,len(m)-1)][0]}" srcset="'+', '.join(f'{r}assets/img/{a} {w}w' for a,w,_ in m)+f'" width="{g[1]}" height="{g[2]}"'
for lang,out,r,alt in (('ca',A/'index.html','','es/'),('es',A/'es/index.html','../','../')):
    h=re.sub(r'\[\[(.*?)\|\|(.*?)\]\]',lambda m:m[1] if lang=='ca' else m[2],src,flags=re.S)
    h=re.sub(r'\{\{IMG:([\w-]+)\}\}',lambda m:img(m[1],r),h)
    for a,b in (('LOGO',LOGO),('URL',URL),('R',r),('LANG',lang),('ALT',alt),('V',V)): h=h.replace('{{'+a+'}}',b)
    if re.search(r'\[\[|\|\||\{\{|—|–',h): raise SystemExit('Marca oberta o guió llarg: '+lang)
    out.write_text(h,encoding='utf-8',newline='\n'); print('ok',out.name,lang,len(h))
