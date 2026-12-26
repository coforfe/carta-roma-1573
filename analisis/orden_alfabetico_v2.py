"""Orden alfabético de las palabras con signo propio, con las que añaden las cartas enteras de Guzmán de Silva. Dice qué pares rompen el orden y entre qué palabras cae cada una deducida.
Uso: python3 -I analisis/orden_alfabetico_v2.py ."""
import sys
from pathlib import Path
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
import tabla_roma_1573_v4 as V
SER={'dos letras':'bi ca ce ci co cu Da du fi fu he lo mo Na pe Pa Ra ro se si su Ta va vu ya Za Zo zu','tres letras':'bre bri bru cro dri dru fre fro gre gro Pra pri tru','dos cifras':'30 31 36 43 47 53 65 72 73 76 81 82 83 86 90 99','tres cifras':'^102 ^103 ^109 ^112 ^113 ^114 ^117 ^119 ^126 ^128 ^132 ^135 ^147 ^148 ^153 ^161 ^167 ^182 ^183'}
P=lambda s:V.valor({'ro':'xo'}.get(s,s)); o=lambda x:x.lower().replace('ñ','n').replace('christ','crist')
for n,l in SER.items():
    l=l.split(); F=[s for s in l if s not in V.INFERIDO and s not in V.DEDUCIDO_GUZMAN]
    print(n,len(F),'· rompen el orden:',[f'{P(a)}/{P(b)}' for a,b in zip(F,F[1:]) if o(P(a))>o(P(b))])
    for i,s in enumerate(l):
        if s in V.INFERIDO:
            a=next((P(x) for x in reversed(l[:i]) if x in F),'—'); b=next(P(x) for x in l[i+1:] if x in F); print(f'   {s} «{P(s)}»: entre «{a}» y «{b}»:',(a=='—' or o(a)<=o(P(s))) and o(P(s))<=o(b))
