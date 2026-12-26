"""¿Las dos lecturas llevan el mismo texto cifrado, y es letra a letra el de la edición? Uso: python3 -I analisis/comprobar_lecturas.py ."""
import sys,re
from pathlib import Path
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
from prueba_reserva import norma
ed=[l.split(' ',1)[1] for l in open(R/'resultados/edicion_zuniga_v2.txt',encoding='utf8') if l[0]!='#']
E=re.sub(r'-\n','',''.join(ed)); E=norma(re.sub(r'\[¿.*?\?\]','',E)); hue=sum(l.count('[¿') for l in ed)
for f,a,b in (('lectura_carta_roma_1573.md','**En cifra**','**Sin cifra**'),('lectura_carta_roma_1573.en.md','**In cipher**','**In clear**')):
    t=(R/f).read_text(encoding='utf8'); i=t.index(a)+len(a); x=t[i:t.index(b,i)]; h=x.count('[…]'); x=norma(re.sub(r'\([a-e]\)|\[…\]','',x))
    enl=[m for m in re.findall(r'\]\((?!http)([^)]+)\)',t) if not (R/m).exists()]
    print(f,'igual que la edición:',x==E,'· huecos',h,'de',hue,'· enlaces rotos',enl)
