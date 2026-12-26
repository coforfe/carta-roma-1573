"""Endereza el f. 324r y lo parte en franjas ampliadas. Uso: python3 -I analisis/enderezar_324.py ."""
import sys
from pathlib import Path
from PIL import Image, ImageOps
R=Path(sys.argv[1]).resolve(); im=Image.open(R/'datos/derivados/img276.jpeg').convert('L'); W,H=im.size; print(W,H)
x0=1500; c=im.crop((x0,0,W,H)); k=-0.07; c=c.transform(c.size,Image.AFFINE,(1,0,0,k,1,0),Image.BICUBIC,fillcolor=255)
c.resize((c.width//2,c.height//2)).save(R/'datos/derivados/franjas/324r_entera.png')
for i in range(7):   # tres renglones por franja
    a=655+i*205; f=ImageOps.autocontrast(c.crop((100,a,1440,a+245)),cutoff=1); f.resize((int(f.width*1.45),int(f.height*1.45)),3).save(R/f'datos/derivados/franjas/324r_z{i+1}.png')
