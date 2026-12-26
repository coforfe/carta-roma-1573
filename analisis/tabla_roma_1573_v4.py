"""Tabla ampliada tras transcribir enteras las cartas de Guzmán de Silva (ff. 497, 504, 566). Es edición, no prueba. La sellada, la v2 y la v3 no cambian.
MARGEN: lo da el descifrado de la época. DEDUCIDO_GUZMAN: el margen está cortado en ese punto; lo piden el sentido y el orden. Cambia un valor de la v3: Za no es «duque», sino «duque de Ferrara»; «duque» es ya."""
import tabla_roma_1573 as T, tabla_roma_1573_v3 as V3
MARGEN={**V3.MARGEN,'2':'a','15':'o','vu':'dinero'}                                     # en la carta de Zúñiga
INFERIDO={s:v for s,v in V3.INFERIDO.items() if s not in MARGEN}
COMPROBADO={**V3.COMPROBADO,**MARGEN}
GUZMAN={**V3.GUZMAN,'Za':'duquedeferrara','ya':'duque','pri':'hombre','bre':'frances','Pa':'consejo','Na':'cavallos','76':'orden','47':'mente','82':'paz','99':'qual','^112':'resolucion','^113':'rey','^114':'reyna','^117':'reydefrancia','^119':'roma',
 '^126':'secreto','^128':'siempre','^132':'señores','^147':'susantidad','^153':'tiempo','^167':'verdad','Pra':'hermano','Prä':'hermana','tru':'inglaterra','gre':'guerra','fro':'grande','du':'armada','fu':'aun','fü':'avisa','mo':'catolico'}
DEDUCIDO_GUZMAN={'86':'polonia','200':'dozientos'}; SIN_LEER={'o2':'¿a?','yi':'duque de …','quo':'','^108':'…lidad'}
SILABAS={'vs':'vra',"C'":'clu','G+':'gle','bs':'bra',"8s'":'gua','10':'i','M':'e','L':'a','y':'x','x':'z','f':'f',"f'":'fru','g+':'ye'}   # gs vale «ya» y también «gra»
def valor(s):
    for d in (COMPROBADO,INFERIDO,GUZMAN,DEDUCIDO_GUZMAN,SILABAS):
        if s in d: return d[s]
    return '¿'+s+'?' if s in SIN_LEER else V3.valor(s)
