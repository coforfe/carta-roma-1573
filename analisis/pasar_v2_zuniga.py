"""Transcripción v2 de Zúñiga: la v1 con dos signos mejor mirados al compararlos con los de Guzmán de Silva. La v1 no se corrige. Uso: python3 -I analisis/pasar_v2_zuniga.py ."""
import sys
from pathlib import Path
R=Path(sys.argv[1]).resolve()/'resultados'; t=(R/'transcripcion_v1_zuniga.txt').read_text(encoding='utf8')
for a,b in (('Transcripción v1 (2026-12-26), misma notación que la de Padilla. No se corrige.','Transcripción v2 (analisis/pasar_v2_zuniga.py): «Po» pasa a «Zo» e «Ia» a «Ta».'),
            ('324r.14 Ia 20','324r.14 Ta 20'),(' Po? ',' Zo ')):
    assert t.count(a)==1,a; t=t.replace(a,b)
(R/'transcripcion_v2_zuniga.txt').write_text(t,encoding='utf8'); print('transcripcion_v2_zuniga.txt')
