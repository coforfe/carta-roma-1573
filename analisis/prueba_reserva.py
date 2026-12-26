"""Prueba 1. ¿La tabla cerrada lee la parte reservada (560v.19-561r.5)? Uso: python3 -I analisis/prueba_reserva.py . calibrar|comprobar
Medida: parecido (1 - distancia de edición / longitud mayor) entre lo que da la tabla y el texto en claro de la época.
Control positivo: la parte de estudio. Control negativo: 200 tablas con los valores barajados entre los signos."""
import sys,random,json,re,unicodedata
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
from tabla_roma_1573 import valor
SEED=20310001
def norma(t):
    t=t.lower().replace('ç','c').replace('ñ','n'); t=''.join(c for c in unicodedata.normalize('NFD',t) if c.isalpha())
    t=t.replace('v','u').replace('y','i').replace('j','i').replace('z','c').replace('h',''); return re.sub(r'(.)\1+',r'\1',t)
def signos(f):
    o=[]
    for l in open(R/f'resultados/{f}',encoding='utf8'):
        if l[0]=='#': continue
        n,t=l.rstrip('\n').split(' ',1); t=re.sub(r'\{[^}]*\}','',t); t=re.sub(r'\[([^\]]*)\]',lambda m:m[1].replace('_',' '),t)
        o.append((n,[s for s in (x.rstrip('/').rstrip('?') for x in t.split()) if s]))
    return [x for x in o if x[1]]
def castellano(f): return ' '.join(re.sub(r'[()]','',l.split(' ',1)[1]) for l in open(R/f'resultados/{f}',encoding='utf8') if l[0]!='#')
def dist(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def par(a,b): return 1-dist(a,b)/max(len(a),len(b))
def lee(li,f=valor): return norma(' '.join(re.sub(r'¿.*?\?','',f(s)) for _,ts in li for s in ts))
def mide(fase):
    L=signos('transcripcion_v2_padilla.txt'); i=[n for n,_ in L].index('560v.19')
    li,T=(L[:i],castellano('f562_transcripcion_epoca_estudio.txt')) if fase=='calibrar' else (L[i:],castellano('f562_transcripcion_epoca_reserva.txt')); T=norma(T)
    tipos=sorted({s for _,ts in L for s in ts}); rng=random.Random(SEED); neg=[]
    for _ in range(200):
        v=[valor(s) for s in tipos]; rng.shuffle(v); neg.append(lee(li,dict(zip(tipos,v)).get))
    with ProcessPoolExecutor(6) as ex: neg=list(ex.map(par,neg,[T]*200,chunksize=10))
    return dict(parecido=round(par(lee(li),T),3),letras=len(T),signos=sum(len(t) for _,t in li),sin_valor=sorted({s for _,t in li for s in t if '¿' in valor(s)}),barajadas_max=round(max(neg),3),barajadas_media=round(sum(neg)/200,3))
if __name__=='__main__':
    f=sys.argv[2]; r=mide(f); print(f,r); json.dump(r,open(R/f'resultados/prueba1_reserva_{f}.json','w'),indent=1,ensure_ascii=False)
