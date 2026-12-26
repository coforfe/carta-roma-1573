"""Prueba 2. ¿La tabla sellada de Padilla da castellano en la carta de Zúñiga (f. 324r)? Uso: python3 -I analisis/prueba_zuniga.py .
Medida: verosimilitud media por letra (grupos de 4 letras contados en el Quijote). La tabla se usa sin tocar: los signos sin valor se saltan.
Control negativo: 200 tablas barajadas. Control positivo: la carta de Padilla. Refutación: que alguna barajada llegue a la real."""
import sys,random,json,math,re
from collections import Counter
from pathlib import Path
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
from tabla_roma_1573 import valor
from prueba_reserva import norma,signos,lee
SEED=20310002
Q=norma((R.parent/'CartaGandia1575/datos/referencia/pg2000_es_quijote.txt').read_text(encoding='utf8'))
c4=Counter(Q[i:i+4] for i in range(len(Q)-3)); c3=Counter(Q[i:i+3] for i in range(len(Q)-3))
def ver(t): return sum(math.log((c4[t[i:i+4]]+.1)/(c3[t[i:i+3]]+2.6)) for i in range(len(t)-3))/(len(t)-3)
P=signos('transcripcion_v2_padilla.txt'); Z=signos('transcripcion_v1_zuniga.txt'); r={}
tipos=sorted({s for L in (P,Z) for _,ts in L for s in ts}); val=[valor(s) for s in tipos]; rng=random.Random(SEED); bar=[]
for _ in range(200): v=val[:]; rng.shuffle(v); bar.append(dict(zip(tipos,v)).get)
for n,L in (('padilla',P),('zuniga',Z)):
    ts=[s for _,t in L for s in t]; neg=[ver(lee(L,f)) for f in bar]; sv=Counter(s for s in ts if '¿' in valor(s))
    r[n]=dict(real=round(ver(lee(L)),3),barajadas_max=round(max(neg),3),barajadas_media=round(sum(neg)/200,3),signos=len(ts),sin_valor=sum(sv.values()),cuales=dict(sv.most_common()))
    print(n,r[n])
(R/'resultados/prueba2_zuniga.json').write_text(json.dumps(r,indent=1,ensure_ascii=False)+'\n',encoding='utf8')
