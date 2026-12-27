"""Prueba 3: ¿la tabla en uso (v4, sacada de cartas de 1573) lee la carta de Guzmán de Silva del 12-9-1572 (f. 259)?
Uso: python3 -I analisis/prueba_f259.py . [ver]
Misma medida que cotejar_guzman.py: parte de las letras del descifrado de la época (entre líneas) que sale seguida (tramos de 4 o más) y en su sitio
en la lectura de la cifra. Predicción sellada en resultados/prediccion_3.json (commit baf302c). Control: 200 tablas con los valores barajados, semilla 20310004.
Normalización fijada antes de medir: en esta mano los números del 100 al 199 no muestran el ángulo encima; se leen como los de ángulo (183 = ^183).
Escribe resultados/prueba3_f259.json"""
import sys, re, json, random, difflib
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / 'analisis'))
import tabla_roma_1573_v4 as V4, tabla_roma_1573_v2 as V2, tabla_roma_1573 as V1
from prueba_reserva import norma
SEED = 20310004
def nor(s): return '^' + s if re.fullmatch(r'1\d\d', s) else s
L = [l.split() for l in open(R / 'resultados/transcripcion_v1_f259.txt', encoding='utf8') if l[0] != '#']
C = [(l[0], [nor(x.rstrip('?')) for x in l[1:] if x not in ('{…}', '/')]) for l in L]
M = {l.split(' ', 1)[0]: l.split(' ', 1)[1] for l in open(R / 'resultados/entrelineas_f259.txt', encoding='utf8') if l[0] != '#'}
def rango(f, a, b): return [s for n, t in C if n.split('.')[0] == f and a <= int(n.split('.')[1]) <= b for s in t]
B = {'259r': rango('259r', 1, 16), '259v': rango('259v', 1, 5)}
NUEVO = rango('259v', 6, 7)   # sin descifrado de la época: lectura nueva, fuera de la medida
def trozos(m): return [t for t in (norma(x.replace('(', '').replace(')', '')) for x in m.split('[…]')) if len(t) >= 4]
def puntos(f):
    a = b = 0; d = {}
    for k, t in B.items():
        c = norma(''.join(re.sub('¿.*?[?]', '', f(s)) for s in t)); m = ''.join(trozos(M[k]))
        s = sum(x.size for x in difflib.SequenceMatcher(None, m, c, autojunk=False).get_matching_blocks() if x.size >= 4)
        a += s; b += len(m); d[k] = round(s / len(m), 3)
    return a / b, d
r = {}
for n, T in (('sellada', V1), ('v2', V2), ('v4', V4)): r[n], d = puntos(T.valor)
r['por_bloque_v4'] = d
S = sorted({s for t in B.values() for s in t}); rng = random.Random(SEED); z = []
for i in range(200):
    v = [V4.valor(s) for s in S]; rng.shuffle(v); h = dict(zip(S, v)); z.append(puntos(h.get)[0])
sin = sorted({s for t in list(B.values()) + [NUEVO] for s in t if V4.valor(s).startswith('¿')})
r.update(barajadas_max=max(z), signos=sum(map(len, B.values())), distintos=len(S), letras_descifrado=sum(len(''.join(trozos(m))) for m in M.values()),
         signos_sin_valor_v4=sin, lectura_nueva_259v_6_7=' '.join(V4.valor(s) for s in NUEVO))
pred = json.load(open(R / 'resultados/prediccion_3.json', encoding='utf8'))
r['superada'] = r['v4'] >= 0.70 and r['v4'] > r['barajadas_max']
r = {k: round(x, 3) if isinstance(x, float) else x for k, x in r.items()}
json.dump(r, open(R / 'resultados/prueba3_f259.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1); print(json.dumps(r, ensure_ascii=False, indent=1))
if 'ver' in sys.argv:
    for n, t in C: print(n, ' '.join(V4.valor(s) or '·' for s in t))
