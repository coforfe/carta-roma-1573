"""Endereza el f. 562r y recorta por renglones, para no ver los reservados. Uso: python3 -I analisis/enderezar.py . desde hasta (en píxeles de la página enderezada)"""
import sys
from pathlib import Path
from PIL import Image, ImageOps
R=Path(sys.argv[1]).resolve(); a,b=int(sys.argv[2]),int(sys.argv[3])
im=Image.open(R/'datos/derivados/img493.jpeg').convert('L').crop((1690,0,3114,2426)); k=-0.040   # los renglones suben hacia la derecha
im=im.transform(im.size,Image.AFFINE,(1,0,0,k,1,0),Image.BICUBIC,fillcolor=255)
c=ImageOps.autocontrast(im.crop((0,a,im.width,b)),cutoff=1); c.resize((int(c.width*1.35),int(c.height*1.35)),3).save(R/f'datos/derivados/franjas/562r_rec_{a}.png')
