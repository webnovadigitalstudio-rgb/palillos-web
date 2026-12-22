"""Fa les variants webp de les fotos (de _fonts/, que no va al repo) a assets/img, i og.jpg."""
from pathlib import Path
from PIL import Image, ImageOps
A=Path(__file__).resolve().parent.parent; F=A/'_fonts'; D=A/'assets/img'
T={ # nom: (fitxer, retall en fraccions l,t,r,b)
 'maig':('ig/llac-maig.jpg',None),'agost':('gmaps/p01.jpg',(0,.03,1,.97)),'novembre':('ig/cafe-novembre.jpg',None),'marc':('ig/pluja-marc.jpg',None),
 'croquetes':('gmaps/p06.jpg',(.05,.08,.78,1)),'faves':('ig/faves.jpg',(0,.22,1,1)),'crema':('ig/crema-bolets.jpg',None),
 'galta':('ig/galta-ceps.jpg',None),'calamars':('ig/calamars.jpg',(0,.05,1,.85)),'coulant':('gmaps/p08.jpg',(.14,.05,.89,1)),
 'estufa':('ig/menjador-estufa.jpg',None),'terrassa':('ig/terrassa-cartell.jpg',None),'servei':('ig/crema-ma.jpg',(0,.2,1,.95)),
 'taula':('ig/taula-abril.jpg',None),'llac':('gmaps/p04.jpg',None)}
for f in D.glob('*.webp'): f.unlink()
for n,(f,c) in T.items():
    i=ImageOps.exif_transpose(Image.open(F/f)).convert('RGB')
    if c: w,h=i.size; i=i.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h)))
    for a in sorted({480,900,min(i.width,1600)}):
        if a>i.width: continue
        x=i.copy(); x.thumbnail((a,9999)); x.save(D/f'{n}-{x.width}.webp',quality=80)
i=Image.open(F/'ig/llac-maig.jpg').convert('RGB'); ImageOps.fit(i,(1200,630),centering=(.5,.75)).save(D/'og.jpg',quality=84)
