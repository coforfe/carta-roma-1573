"""Tabla ampliada con las cartas de Guzmán de Silva (ff. 497, 504, 566), que usan la misma clave y llevan al margen el descifrado de la época. Es edición, no prueba.
La sellada (tabla_roma_1573.py) y la v2 no cambian. comprobado = lo da un texto de la época; inferido = lo piden el sentido y el orden alfabético de la clave."""
import tabla_roma_1573 as T, tabla_roma_1573_v2 as V2
MARGEN={'5':'e','65':'negocio','^183':'vuestraexcelencia','^161':'turco','83':'pero','pru':'hombre','si':'cosa'}      # en la carta de Zúñiga; los da el margen de Guzmán
GUZMAN={'31':'libertad','36':'luego','73':'officio','ca':'alla','ce':'alli','Ra':'constantinopla','su':'christiandad','Za':'duque','zu':'embaxador','Bla':'emperador','^109':'republica'}  # solo salen en Guzmán
NUEVO={'Zo':'effecto','Ta':'christiano','ci':'amigo','vu':'dinero','30':'levante'}                           # nadie los da: orden alfabético y sentido
COMPROBADO={**V2.COMPROBADO,**MARGEN}
INFERIDO={**{s:v for s,v in V2.INFERIDO.items() if s not in MARGEN},**NUEVO}
SIN_LEER={'o2':'¿a?'}
def valor(s):
    for d in (COMPROBADO,INFERIDO,GUZMAN):
        if s in d: return d[s]
    return V2.valor(s)
