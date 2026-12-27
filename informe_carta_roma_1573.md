# Carta de don Juan de Zúñiga, Roma, marzo de 1573 (BNE, Mss/783, f. 324r)

Estado a 2026-12-26: **leída** entera; seis palabras son deducidas. Publicada en https://github.com/coforfe/carta-roma-1573.

## En pocas líneas

- La carta es para un «Serenísimo Señor» al que llama «Vuestra Excelencia»: don Juan de Austria. Zúñiga le habla igual en otra carta del mismo tomo.
- La clave sale de otra carta del mismo volumen, la de Sancho de Padilla (Génova, 7-11-1573, ff. 560-561), que conserva su texto en claro de la época (f. 562).
- **Comprobado:** la clave, cerrada antes, lee la parte de Padilla que se había apartado, y también la carta de Zúñiga. Es la misma tabla.

## El sistema

- Un número de 10 a 22 o una letra da la consonante, por orden alfabético: 12 l, 13 m, 14 n, 17 p, 18 qu, 19 r, 20 s, 21 t, 22 v.
- La marca de detrás da la vocal: cola larga *a*, cruz *e*, palito *i*, cola en b *o*, rasgo encima *u*. Sin marca, la consonante sola.
- Letra con marca, grupos con r o l: b br, c cr, d dr, f fr, p pr, t tr; B bl, P pl.
- Vocales sueltas: a 2 o 3, e 5 o 6, o 15 o 16, u 22. Padilla usa siempre 3, 6, 16; Zúñiga, 2, 5, 15.
- Palabras enteras: sílabas (Da «aquí», lo «carta», dri «gente»), números de dos cifras (43 «más», 53 «mucho») y de tres con ángulo encima (102 «quando», 148 «su magestad»). Cada serie va por orden alfabético.
- Una cruz encima anula el signo. Tabla completa: `analisis/tabla_roma_1573.py` (sellada) y `analisis/tabla_roma_1573_v4.py` (ampliada).

## Pruebas

### Prueba 1 · La clave en la parte apartada de Padilla (2026-12-26)

- Scripts: `analisis/prueba_reserva.py` · Semilla: 20310001 · Orden: `python3 -I analisis/prueba_reserva.py . comprobar`
- Resultados: `resultados/prueba1_reserva_comprobar.json` · Predicción sellada: `resultados/prediccion_1.json` (commit 4250a0f)
- **Antes de mirar:** parecido de 0,70 o más con el texto en claro, y por encima de 200 tablas barajadas.
- **Resultado:** 0,80; la mejor barajada, 0,33. Superada. En la parte de estudio, 0,91.
- **Límite:** un solo lector. La cifra apartada se copió y repasó antes de cerrar la clave, y el f. 562 se había visto entero a tamaño pequeño.

### Prueba 2 · La clave sellada en la carta de Zúñiga (2026-12-26)

- Scripts: `analisis/prueba_zuniga.py` · Semilla: 20310002 · Orden: `python3 -I analisis/prueba_zuniga.py .`
- Resultados: `resultados/prueba2_zuniga.json` · Predicción sellada: no hay; al copiar los signos ya se reconocían palabras.
- **Medida:** cuánto se parece a castellano cada cuatro letras (Quijote); más cerca de cero es mejor.
- **Resultado:** -2,22; la mejor de 200 barajadas, -2,48; la carta de Padilla, -2,04. Superada, con 83 de 460 signos sin valor en la tabla sellada.
- **Límite:** 62 de esos 83 son la segunda forma de a, e, o (2, 5, 15), que Padilla no usa.

### Prueba 3 · La clave de 1573 en una carta de 1572 (f. 259) (2026-12-27)

- Scripts: `analisis/prueba_f259.py` · Semilla: 20310004 · Orden: `python3 -I analisis/prueba_f259.py . ver`
- Resultados: `resultados/prueba3_f259.json` · Predicción sellada: `resultados/prediccion_3.json` (commit baf302c, antes de copiar ningún signo). Transcripción y descifrado congelados en el commit 02f04db, antes de medir.
- **Qué es:** Guzmán de Silva a don Juan de Austria, Venecia, 12 de septiembre de 1572 (imágenes 221 y 222, descargadas hoy con permiso). Es un año anterior a las cartas de las que sale la tabla. Lleva el descifrado de la época escrito entre líneas, salvo los dos últimos renglones del 259v.
- **Antes de mirar:** la tabla v4, sin tocarla, debe sacar el 70 % o más de las letras del descifrado de la época y superar a la mejor de 200 tablas barajadas. Por debajo del 40 %, la carta de 1572 usaría otra clave.
- **Resultado:** **0,886**; la mejor barajada, 0,116. **Superada.** En el 259r, 0,919; en el 259v, 0,762, porque el pliegue oculta el final de tres renglones. Con la tabla sellada sola, 0,700; con la v2, 0,849.
- **La clave es la misma en 1572 y en 1573 (comprobado).** 476 signos y 95 distintos; solo cinco no tienen valor en la v4.
- **Valores nuevos, por el descifrado de la época (inferidos, una sola vez cada uno):** `vo` «diligencia» («otra `vo`»), `106` «razón» («que es `106`»; cae entre 103 «quanto» y 109 «república», como pide el orden alfabético), `14:` «nu» («`14:`ncio»), `4:` «de» («de los `4:` la armada»). `3*`, `∂` y `4*` van detrás de «entender», donde el descifrado solo dice «que»: probablemente nulos. `20*` sale dos veces («porque … `20*` tarles», «lo que `20*` avia») sin valor claro.
- **Conflicto abierto:** en 259r.6 la cifra dice «esperado en `vu`», muy claro, y el descifrado, «en Corfu». En el f. 566v (1573), `vu` se leyó «dinero», pero allí el signo está retocado y tachado y el margen está cortado. NO VERIFICADO cuál es el valor de la tabla, ni si cambió de un año a otro. El orden alfabético favorece «dinero».
  - **Revisado en las fotos el 2026-12-27** (petición de Cyphersolver, issue 4196; figura `docs/img/formas_vu.jpg`): no hay marca que separe dos `vu`. En 259r.6 va pequeño y alzado; en 324r.14, de tamaño normal (manos distintas). En 566v.3 el signo está tachado y retocado y su primer trazo tiene cola hacia abajo, como el `zu` de 566v.1: puede ser un `zu` corregido en `vu` (inferido). «Corfu» queda comprobado; «dinero», inferido. El conflicto sigue abierto.
- **Lectura nueva (sin descifrado de la época, 259v.6-7):** «es menester llevar todas este`xs` porque son naturales en las republicas». `xs` no sale en las otras cartas: la palabra no se lee entera.
- **Correcciones de edición, no medidas:** en 259r.6, el «10» de «Corfu `10` hecho» es mejor «16» (o). Varios `21+` de esta mano valen «ti» o «ta» por el sentido (resentido, certifico, satisfechos, esta): el trazo de la marca no se distingue bien en la foto.
- **Límite:** un solo lector, con la clave conocida y el descifrado a la vista mientras copiaba; no es una prueba ciega. Lo que da fuerza al resultado es que la tabla está cerrada desde el 2026-12-26 y no se ha tocado, y el control barajado.

## Los seis signos que faltaban (2026-12-26, después de publicar)

Tres cartas de Guzmán de Silva a don Juan de Austria del mismo tomo (1573, ff. 497, 504 y 566) usan **la misma clave** y llevan al margen el descifrado de la época. Se han copiado solo quince pasajes sueltos, los que dan
el valor de un signo: `resultados/anclas_guzman.txt`. `analisis/orden_alfabetico.py` comprueba que las palabras con signo propio van por orden alfabético y dice entre cuáles cae cada signo.

| Signo | Valor propuesto | Por qué | Certeza |
|:---:|:---:|:---|:---:|
| `65` | negocio | f. 566v: «dexando los `65`s»; el margen dice «dexando los negocios» | comprobado |
| `30` | Levante | es el número anterior a 31 «libertad»; «agente de Vuestra Excelencia en Levante» | inferido, muy probable |
| `Po` | efecto | bien mirado es «Zo», entre Za «duque» y zu «embaxador»; «esperança de buen efecto» | inferido, muy probable |
| `Ia` | cristiano | bien mirado es «Ta», justo después de su «cristiandad»; «usar de la mesma arte con los cristianos» | inferido, muy probable |
| `ci` | amigo | entre ce «alli» y co «año»; «pareceme amigo de su negocio» | inferido, probable |
| `vu` | dinero | entre va «dicha» y Za «duque»; «y del dinero» | inferido, probable |

- El pasaje completo quedaría: «Pareceme amigo de su negocio y del dinero, y un Francisco Acida, que dize que es agente de Vuestra Excelencia en Levante…».
- **Pasan de inferidos a comprobados** por el margen: pru «hombre», 161 «turco», si «cosa», 183 «Vuestra Excelencia», 83 «pero» y el 5 como e.
- **Límite:** los márgenes se vieron antes de escribir el script; es edición, no prueba. Un solo lector. Las cartas de Guzmán no se han transcrito enteras.
- **Llevado a la lectura y a la página** el mismo día, con permiso: `analisis/tabla_roma_1573_v3.py`, `resultados/transcripcion_v2_zuniga.txt` y `resultados/edicion_zuniga_v2.txt`. La tabla sellada, la v2, la transcripción v1 y la primera edición no cambian.

## Las cartas de Guzmán de Silva, enteras (2026-12-26)

Transcritas las tres (ff. 497, 504 y 566): 113 renglones de cifra y su margen. Archivos: `resultados/transcripcion_v1_guzman.txt`, `resultados/margen_guzman.txt`, `resultados/cotejo_guzman.json`, `analisis/tabla_roma_1573_v4.py`.

- **La clave es la misma (comprobado).** El 91 % de las letras del margen salen al leer la cifra con la tabla v4. Con la tabla sellada, sin añadir nada, el 69 %; la mejor de 200 tablas barajadas, el 12 % (`analisis/cotejar_guzman.py`).
- **Pasan de inferidos a comprobados:** `2` a (14 veces), `15` o (18) y `vu` «dinero». En el f. 566v la cifra dice «sacarle mas `vu`s y presentes» y el margen, «sacarle m[…]neros y presentes».
  El signo está retocado y tachado y el margen corta el principio de la palabra; solo sale una vez.
- **Siguen siendo deducidas seis palabras:** `Zo` effecto, `Ta` christiano, `30` Levante, `ci` amigo, `gro` hasta y `103` quanto. Las cinco primeras no salen en estas cartas. `103` sale una vez («`103` a lo que toca»), pero el margen está cortado ahí.
- **El orden alfabético se sostiene mejor.** Ninguna excepción entre las 25 palabras de dos letras ni entre las 14 de dos cifras. En las demás hay cuatro: `dru`, 114-117, 128-132 y 147-148. «Hasta» queda ahora entre «guerra» y «hermano» (`analisis/orden_alfabetico_v2.py`).
- **Corrección de lo publicado:** `Za` no es «duque», sino «duque de Ferrara» (f. 504v: la cifra dice «tio del `Za`» y el margen, «tio del Duque de Ferrara»). «Duque» es `ya`. No afecta a la lectura de la carta de Zúñiga.
- **Límite:** es edición, no prueba ciega; el margen se tenía a la vista. Un solo lector. `yi` (un duque), `quo` y `108` quedan sin valor completo, porque el margen está cortado.
- **Llevado a la lectura y a la página** el mismo día, con permiso: tabla v4 y `resultados/edicion_zuniga_v3.txt`.

## Lo que es inferido o falta

- **Inferido** por sentido y orden alfabético: P «pl»; 103 «quanto», gro «hasta», Zo «effecto», Ta «christiano», 30 «Levante», ci «amigo».
- **Sin leer:** ningún signo.
- **Ortografía:** La cifra de esta carta no marca ñ, ç ni letras dobles: las hemos puesto nosotros en nueve palabras (ella, esperança, heziessen, engañar, quisiesse, passo, viesse y las dos veces que sale cavallero). Corregido el 2026-12-26: antes decíamos solo que era la del papel.
- **Fecha:** «a IX de março 1573»; coincide con el 9 de marzo que da la ficha 11982 de Cyphersolver.
- **Nombres:** «Juan Vareli» y «Francisco Acida». Leídos solo con la clave (commit 18c9811) y buscados después: el *Dizionario Biografico degli Italiani* tiene a Giovanni Barelli, «Bareli, Vareli», caballero de San Juan, y a
  Giovanni Acida, sacerdote de Rodas, enfrentados desde 1570. Que sea el mismo Barelli es inferido, muy probable.
- En Padilla, el signo dru corresponde a «particulares» en el texto en claro; por orden alfabético encajaría mejor «ginoveses» (inferido).
- **Lecturas anteriores:** ninguna encontrada (búsqueda del 2026-12-26). Rosell (1853) imprime cartas de este tomo de los ff. 318 y 360, no esta; en la primera, Zúñiga llama a don Juan «Serenísimo Señor» y «V. E.», como aquí.
  Sin consultar: los artículos de J. M. Floristán (1994, 1998) y los tomos 97 y 102 de la *Colección de documentos inéditos*.

Lectura comentada: [español](lectura_carta_roma_1573.md) e [inglés](lectura_carta_roma_1573.en.md). Edición línea a línea: `resultados/edicion_zuniga_v3.txt`; cotejo con la tabla: `analisis/cotejar.py`.
