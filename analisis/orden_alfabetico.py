"""Los signos de palabra van por orden alfabético dentro de cada serie. Comprueba ese orden y dice entre qué palabras cae cada signo sin leer.
Uso: python3 -I analisis/orden_alfabetico.py .   Es edición, no prueba: los márgenes de Guzmán de Silva se vieron antes de escribirlo."""
import sys,re
from pathlib import Path
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
from tabla_roma_1573_v2 import valor
# valores que dan los márgenes de Guzmán (resultados/anclas_guzman.txt)
G={'65':'negocio','31':'libertad','36':'luego','73':'officio','ca':'alla','ce':'alli','Ra':'constantinopla','su':'cristiandad','Za':'duque','zu':'embaxador','Bla':'emperador','^109':'republica'}
# series: sílabas por consonante y vocal; números de dos cifras. «xo» de Padilla se toma por «ro» (inferido)
SIL='bi ca ce ci co cu Da fi he lo pe Ra ro se si su Ta va vu Za Zo zu'.split(); NUM='30 31 36 43 53 65 72 73 81 83 90'.split()
NUEVO={'Ta':'cristiano','ci':'amigo','vu':'dinero','Zo':'efecto','30':'levante'}   # propuesta: Ta es el «Ia» y Zo el «Po» de la transcripción v1
P=lambda s:G.get(s) or valor({'ro':'xo'}.get(s,s))
orden=lambda x:x.lower().replace('ñ','n')
for serie in (SIL,NUM):
    con=[(s,P(s)) for s in serie if s not in NUEVO]; k=[orden(v) for _,v in con]
    print('en orden:',k==sorted(k),' '.join(f'{s}={v}' for s,v in con))
    for i,s in enumerate(serie):
        if s in NUEVO:
            a=next((P(x) for x in serie[i-1::-1] if i and x not in NUEVO),'—'); b=next(P(x) for x in serie[i+1:] if x not in NUEVO)
            print(f'   {s}: entre «{a}» y «{b}»; propuesta «{NUEVO[s]}» cabe:',(a=='—' or orden(a)<orden(NUEVO[s])) and orden(NUEVO[s])<orden(b))
for l in open(R/'resultados/anclas_guzman.txt',encoding='utf8'):
    if l[0]!='#': f,c,m=[x.strip() for x in l.split('|')]; print(f,'|',' '.join(P(s) for s in c.split()),'|',m)
