"""Salida literal de la tabla, línea a línea. Uso: python3 -I analisis/leer.py . padilla|zuniga [desde] [hasta]"""
import sys
from pathlib import Path
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
from prueba_reserva import signos
from tabla_roma_1573 import valor
F={'padilla':'transcripcion_v2_padilla.txt','zuniga':'transcripcion_v1_zuniga.txt'}
for n,t in signos(F[sys.argv[2]]): print(n,' '.join(valor(s) or '·' for s in t))
