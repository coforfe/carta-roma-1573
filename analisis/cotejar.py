"""Compara la edición, línea a línea, con lo que da la tabla ampliada. Uso: python3 -I analisis/cotejar.py ."""
import sys,re
from pathlib import Path
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
from prueba_reserva import signos,norma
from tabla_roma_1573_v3 import valor
E={}
for l in open(R/'resultados/edicion_zuniga_v2.txt',encoding='utf8'):
    if l[0]!='#': n,t=l.rstrip('\n').split(' ',1); E[n]=norma(re.sub(r'\[¿.*?\?\]|\([^)]*\)','',t))
mal=n_s=n_v=0
for n,ts in signos('transcripcion_v2_zuniga.txt'):
    v=[valor(s) for s in ts]; n_s+=len(ts); n_v+=sum('¿' in x for x in v); a=norma(' '.join(re.sub(r'¿.*?\?','',x) for x in v))
    if a!=E[n]: mal+=1; print('DISTINTA',n,a,'|',E[n])
print(f'líneas {len(E)}, distintas {mal}; signos {n_s}, sin leer {n_v}')
