"""Franjas de unas pocas líneas para transcribir. Uso: python3 -I analisis/recortar.py . página [página...]"""
import sys
from pathlib import Path
from PIL import Image, ImageOps
R=Path(sys.argv[1]).resolve(); O=R/'datos/derivados/franjas'; O.mkdir(exist_ok=True)
# página: imagen, x0, x1, y0, y1, alto de franja, solape
P={'560r':(491,1780,3226,1340,2260,330,60),'560v':(492,400,1640,220,2230,330,60),'561r':(492,1740,3157,200,920,360,60),
   '562r_a':(493,1690,3114,150,1200,300,60),'562r_b':(493,1690,3114,1140,2150,300,60),'562v':(494,300,1660,180,480,300,60),'324r':(276,1560,2994,540,2289,330,60)}
for k in sys.argv[2:]:
    n,x0,x1,y0,y1,h,s=P[k]; im=Image.open(R/f'datos/derivados/img{n}.jpeg').convert('L'); y=y0; i=1
    while y<y1-s:
        c=ImageOps.autocontrast(im.crop((x0,y,x1,min(y+h,y1))),cutoff=1); c.resize((int(c.width*1.35),int(c.height*1.35)),3).save(O/f'{k}_{i:02d}.png'); y+=h-s; i+=1
    print(k,i-1)
