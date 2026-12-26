"""Versión 2 de la transcripción: misma lectura, con la notación aclarada y los signos parecidos separados. Uso: python3 -I analisis/pasar_v2.py .
General: el palo con cruz pegada es un 1 con marca (t+ -> 1+) y «2t» es 21. «Ø» = o con punto dentro (ch). «gs» = 9 cerrado como un 8, distinto de «9s». Hecho antes de copiar el texto reservado."""
import sys,re
from pathlib import Path
R=Path(sys.argv[1]).resolve(); o=[]
C={ # línea: [(lo que decía, lo que dice, motivo)]
'560r.4':[("o-? 14 53:","ob? 14 53:")  ,("14b o+","14b Ø+"),("21' 4","21' 4")],
'560r.7':[("pe 9s 21+ 148?","pe gs 21+ 14 8b")],
'560r.9':[("10s'","10s'")],
'560r.12':[("22+ os 19","22+ Øs 19")],
'560v.1':[("^14?","^148?")],
'560v.2':[("bs 9s ^1?","bs gs ^182?")],
'560v.8':[("14- ob","14b ob?")],
'560v.12':[("20 1+ 13-","20 t+ 13-")],
'560v.18':[("pb s? 7b","pb 17b")],
'560v.19':[("62?","o2?")],
'560v.22':[("148?","14b")],
'560v.23':[("17+ os 19","17+ Øs 19")],
'560v.25':[("14 1+ 21-","14 t+ 21-")],
'560v.27':[("4- os? 20","4- Øs? 20")],
'561r.4':[("148? 4+","14b 4+")],
'561r.5':[("f1- o-","f- o-")]}
for l in open(R/'resultados/transcripcion_v1_padilla.txt',encoding='utf8'):
    l=l.rstrip('\n')
    if l[0]=='#': o.append(l.replace('Transcripción v1 (2026-12-26). No se corrige: los cambios van en v2.','Transcripción v2 (analisis/pasar_v2.py).')); continue
    n,t=l.split(' ',1); t=re.sub(r'\b2t(?=[+\-sb\'])','21',t); t=re.sub(r'(?<![\w^])t(?=[+\-])','1',t); t=t.replace(' ft-',' f1-')
    for a,b in C.get(n,[]): assert t.count(a)==1,(n,a,t); t=t.replace(a,b)
    o.append(n+' '+t)
(R/'resultados/transcripcion_v2_padilla.txt').write_text('\n'.join(o)+'\n',encoding='utf8'); print(len(o))
