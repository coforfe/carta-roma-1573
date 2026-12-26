"""Tabla ampliada DESPUÉS de las pruebas 1 y 2 (edición, no prueba). La sellada es tabla_roma_1573.py y no cambia.
comprobado = lo da el texto en claro de Padilla (parte ya abierta); inferido = lo piden el sentido y el orden alfabético de la clave; sin leer = solo se sabe entre qué palabras cae."""
import re
import tabla_roma_1573 as T
COMPROBADO={'^135':'servicio','go':'porque','90':'porque','72':'occasion','dri':'gente','flo':'estado'}
INFERIDO={'2':'a','5':'e','15':'o',          # segunda forma de a, e, o: el número anterior al de Padilla (3, 6, 16)
 '^183':'vuestraexcelencia','^161':'turco','^103':'quanto','83':'pero','gro':'hasta','pru':'hombre','si':'cosa'}
SIN_LEER={'Ia':'entre «Berbería» (he) y «carta» (lo)','ci':'entre «agora» (bi) y «año» (co)','65':'entre «mucho» (53) y «occasión» (72)','vu':'después de «dicha» (va)',
 '30':'antes de «más» (43)','Po':'entre «como» (pe) y «copia» (xo, quizá «ro»)','o2':'¿a?'}
def valor(s):
    if s in COMPROBADO: return COMPROBADO[s]
    if s in INFERIDO: return INFERIDO[s]
    if s.endswith('*'): return ''            # con cruz encima no vale nada (3*, 8* en Padilla; 9* en Zúñiga)
    if s in SIN_LEER: return '¿'+s+'?'
    m=re.fullmatch(r"([BP])([+\-sb]?)('?)",s)
    if m: return {'B':'bl','P':'pl'}[m[1]]+('u' if m[3] else '')+T.VOC[m[2]]
    return T.valor(s)
