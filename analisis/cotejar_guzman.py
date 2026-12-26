"""Coteja la cifra de Guzmán de Silva, leída con la clave, con el descifrado de la época que lleva al margen. Uso: python3 -I analisis/cotejar_guzman.py .
Es un cotejo de edición, no una prueba ciega: el margen se tenía a la vista. Control: 200 claves con los valores de los signos barajados (semilla fija). Escribe resultados/cotejo_guzman.json"""
import sys,re,json,random,difflib
from pathlib import Path
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
import tabla_roma_1573_v4 as V4, tabla_roma_1573_v2 as V2, tabla_roma_1573 as V1
from prueba_reserva import norma
L=[l.split() for l in open(R/'resultados/transcripcion_v1_guzman.txt',encoding='utf8') if l[0]!='#']; C=[(l[0],[x.rstrip('?') for x in l[1:] if x!='{…}']) for l in L]
M={l.split(' ',1)[0]:l.split(' ',1)[1] for l in open(R/'resultados/margen_guzman.txt',encoding='utf8') if l[0]!='#'}
rango=lambda f,a,b:[s for n,t in C if n.split('.')[0]==f and a<=int(n.split('.')[1])<=b for s in t]
B={'497A':rango('497r',1,3),'497B':rango('497r',4,12),'497C':rango('497r',13,18)+rango('497v',1,2),'497D':rango('497v',3,4),'504A':rango('504r',1,10),'504B':rango('504r',11,15),'504C':rango('504r',16,19),'504D':rango('504v',1,14),'504E':rango('504v',15,41),'566A':rango('566r',1,11),'566B':rango('566v',2,20)}
def trozos(m): return [t for t in (norma(x.replace('(','').replace(')','')) for x in m.split('[…]')) if len(t)>=4]
def puntos(f):   # parte de las letras del margen que salen, seguidas y en su sitio, en la lectura de la cifra
    a=b=0; d={}
    for k,t in B.items():
        c=norma(''.join(re.sub('¿.*?[?]','',f(s)) for s in t)); m=''.join(trozos(M[k])); s=sum(x.size for x in difflib.SequenceMatcher(None,m,c,autojunk=False).get_matching_blocks() if x.size>=4); a+=s; b+=len(m); d[k]=round(s/len(m),3)
    return a/b,d
r={}
for n,T in (('sellada',V1),('v2',V2),('v4',V4)): r[n],d=puntos(T.valor)
S=sorted({s for t in B.values() for s in t}); rng=random.Random(20310003); z=[]
for i in range(200):
    v=[V4.valor(s) for s in S]; rng.shuffle(v); h=dict(zip(S,v)); z.append(puntos(h.get)[0])
r.update(por_bloque_v4=d,barajadas_max=max(z),signos=sum(map(len,B.values())),distintos=len(S),letras_margen=sum(len(''.join(trozos(m))) for m in M.values()))
r={k:round(x,3) if isinstance(x,float) else x for k,x in r.items()}; json.dump(r,open(R/'resultados/cotejo_guzman.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print(r)
if 'ver' in sys.argv:
    for n,t in C: print(n,' '.join(V4.valor(s) or '·' for s in t))
