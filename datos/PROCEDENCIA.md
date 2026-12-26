# Procedencia de los datos

Descargas del 2026-12-26, con permiso de la persona usuaria para estos cinco archivos y ninguno más. Los originales de `raw/` no se tocan.

## Biblioteca Nacional de España, Mss/783, imágenes 276 y 491 a 494

- **Obra:** «Documentos relativos a don Juan de Austria». El visor tiene 639 imágenes.
- **Ficha:** https://bnedigital.bne.es/bd/es/card?id=96dbbaf0-f5b9-43f1-aaf8-6f1d35c6fdc2
- **Derechos** (leídos en el visor): «Obra en dominio público. CC BY 4.0 o equivalente. Atribución a la Biblioteca Nacional de España».
- **Cómo:** botón «Descargar» del visor, «PDF de esta página», de una en una; la persona usuaria acepta cada archivo. El servidor llama igual a todos; aquí solo se ha
  cambiado el nombre (`analisis/recoger.py`, que comprueba que no haya repetidos).

| Archivo | Imagen | Folios (izq. / dcha.) | Contenido | Bytes | Dimensiones (px) | Hora | SHA-256 |
|:---|:---:|:---:|:---|:---:|:---:|:---:|:---|
| `raw/bne_mss783_img276.pdf` | 276 | 323v / 324r | Juan de Zúñiga a don Juan de Austria, Roma, 9 de marzo de 1573, en cifra | 2.618.408 | 2994 × 2289 | 10:57 | `e73b96dbed27156ffa3aa6d0388c04c6e1b54fa28c5dcdc9df5fc4a68338a897` |
| `raw/bne_mss783_img491.pdf` | 491 | 559v (dirección de otra carta) / 560r | Padilla, Génova, 7 de noviembre de 1573: principio en claro y cifra | 2.982.919 | 3226 × 2500 | 11:00 | `3bbad019ecf2a9a017deaeb00cbb285444d4d1366dddfd41a5d4d2f59bb2a7ac` |
| `raw/bne_mss783_img492.pdf` | 492 | 560v / 561r | Padilla: cifra, final en claro, fecha y firma | 2.998.811 | 3157 × 2491 | 11:01 | `0c7c4357eb246bd00261239867f9ed2851d498e8e5d212502bb233cbc8d67a2f` |
| `raw/bne_mss783_img493.pdf` | 493 | 561v (dirección) / 562r | Texto en claro de la época de la de Padilla | 3.093.816 | 3114 × 2426 | 11:02 | `dce0c81d1018cf4b0e192aa7aa1ca496b501fe8e0775950f79f7916d64741422` |
| `raw/bne_mss783_img494.pdf` | 494 | 562v / 563r (en blanco) | Final del texto en claro | 2.707.515 | 3097 × 2434 | 11:02 | `e170e2b1bca6d729acbb5869b8f6dd479098fbf284d2ef4aeeaf308266c9f32b` |

**Comprobado:** cada PDF tiene una página; la fotografía se ha extraído sin cambios en `derivados/imgN.jpeg`; no hay repetidos; el contenido se ha mirado a tamaño pequeño.
**Inferido:** los folios de la izquierda, por la foliación de los rectos.

## Texto de comparación

- `datos/referencia/pg2000_es_quijote.txt`: Cervantes, *Don Quijote*, Project Gutenberg (https://www.gutenberg.org/cache/epub/2000/pg2000.txt). Copiado del proyecto de Gandía el 2026-12-26, sin descarga nueva. Solo se usa para medir si un texto suena a castellano.
  SHA-256: `8a3738c61aa507f2319fad526a886c2de74c17c7ba1d64726c53d3591fa62321`.
