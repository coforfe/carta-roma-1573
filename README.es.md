# La carta de Juan de Zúñiga desde Roma, 1573: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1524-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).** Allí están todas las cartas por orden histórico, con [el contexto y los personajes de esta](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1573).

> **Estado: la clave está encontrada y la carta se lee entera, con seis palabras deducidas.** La clave se sacó de otra carta del mismo tomo, que conserva su texto en claro de la época, y se comprobó en un trozo guardado aparte. Falta que la revise una persona experta. [Aquí está la lectura](lectura_carta_roma_1573.md).

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dice](#qué-dice-la-carta-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Lo siguiente](#lo-siguiente) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 27 de diciembre de 2026, tras la prueba 3 en una carta de 1572.*

El 9 de marzo de 1573 don Juan de Zúñiga, embajador de Felipe II en Roma, escribió a don Juan de Austria una carta casi toda en cifra. Se conserva en la Biblioteca Nacional de España (Mss/783, f. 324r). Hemos buscado lecturas anteriores y no hemos encontrado ninguna, sin agotar la búsqueda; no se ha mirado en archivos.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a esos textos del siglo XVI.

![La carta: el encabezado «Ser.mo Señor», las palabras «Ocho dias avia que» y, debajo, renglones de números, letras y signos; un recuadro rojo marca el primer trozo en cifra](docs/img/carta_zuniga.jpg)

*Folio 324r. En claro van el encabezado, las primeras palabras y la despedida. El recuadro marca el trozo que dice «estava aqui fray Juan Vareli, quando». Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; enderezada, recortada y con la marca añadida.*

### Lo que sabemos

- **De qué trata.** Don Juan de Austria quiere saber si puede creer lo que promete fray Juan Vareli. Zúñiga contesta que habla muy bien y que ha sabido engañar a unos turcos para que paguen su rescate: por eso mismo, sabría usar las mismas mañas con los cristianos. Le parece amigo de su negocio y del dinero. Mientras no vea otra cosa, se fía de él.
- **El sistema es muy regular:** el signo da la consonante y una marca da la vocal. Hay además palabras con signo propio.
- **La clave funciona en texto que no se usó para hacerla.** En el trozo reservado de la carta de Padilla, lo leído se parece un 80 % al texto en claro de la época. Se pedía el 70 %, y la mejor de 200 claves barajadas llegó al 33 % (prueba 1).
- **La misma clave da castellano en la carta de Zúñiga** (prueba 2). Ya daba valor al 82 % de sus signos antes de leerla.
- **Los nombres existen.** Se leyeron solo con la clave y se buscaron después. Giovanni Barelli, «Bareli» o «Vareli», era caballero de Malta y espía en Levante; culpó del fracaso de una misión de 1570 a un sacerdote de Rodas llamado Acida. En la carta, quien habla mal de Vareli es «un Francisco Acida».

### Lo que no sabemos

- **Si son exactas seis palabras** que ningún texto de la época nos confirma. «Effecto», «christiano», «Levante» y «hasta» son muy probables; «amigo» y «quanto», probables. Salen del orden alfabético de la clave y del sentido.
- **Otro valor deducido:** el grupo «pl», que sale una vez.
- **Si fray Juan Vareli es ese Barelli.** Es muy probable, pero inferido. El parentesco entre los dos Acida es una conjetura.
- **Cuánto falla la transcripción.** La hizo y la repasó el mismo lector, un modelo de Claude.

Es un proyecto hermano de las cartas de 1575 de [París](https://github.com/coforfe/carta-paris-1575) y del [duque de Gandía](https://github.com/coforfe/carta-gandia-1575), del mismo tomo; de las cartas de Londres de [1687](https://github.com/coforfe/carta-londres-1687) y [1624](https://github.com/coforfe/carta-londres-1624), y de las [cartas de Carlos V de 1530](https://github.com/coforfe/cartas-carlosv-1530).

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** Había pasado año y medio desde la victoria de Lepanto y la alianza contra los turcos se deshacía. Venecia firmó la paz por su cuenta el 7 de marzo, dos días antes de esta carta. Don Juan mandaba la flota y necesitaba informadores en Levante, es decir, en el Mediterráneo oriental.

**Qué preocupaba.** Hasta dónde fiarse. Fray Juan Vareli habla muy bien y ha sabido engañar a unos turcos presos para que paguen su rescate. Justo por eso, piensa Zúñiga, sabría engañar también a los cristianos.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Retrato_de_Juan_de_Z%C3%BA%C3%B1iga.jpg"><img src="docs/img/retratos/1573_juan_de_zuniga.jpg" width="110" alt="Retrato de Juan de Zúñiga"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Juan_de_Z%C3%BA%C3%B1iga_y_Reques%C3%A9ns">Juan de Zúñiga</a></b><br>escribe</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:John_of_Austria_portrait.jpg"><img src="docs/img/retratos/1573_don_juan_de_austria.jpg" width="110" alt="Retrato de Don Juan de Austria"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Juan_de_Austria">Don Juan de Austria</a></b><br>recibe la carta</sub></td>
</tr>
</table>

- *Escribe:* **[Juan de Zúñiga](https://es.wikipedia.org/wiki/Juan_de_Z%C3%BA%C3%B1iga_y_Reques%C3%A9ns)**, embajador de Felipe II en Roma.
- *Recibe:* **[don Juan de Austria](https://es.wikipedia.org/wiki/Juan_de_Austria)**, hermanastro de Felipe II y vencedor de Lepanto.
- *Se menciona a:* **[fray Juan Vareli](https://www.treccani.it/enciclopedia/giovanni-barelli_%28Dizionario-Biografico%29/)** (en italiano), muy probablemente Giovanni Barelli, caballero de Malta y espía; y **Francisco Acida**, que se dice agente de don Juan y habla mal de Vareli.

### La otra carta de esta página

**Diego Guzmán de Silva, embajador en Venecia → Don Juan de Austria.** *Venecia, 12 de septiembre de 1572. Mss/783, f. 259r-v.* Venecia cree que don Juan de Austria no quiere seguir la campaña contra los turcos. El embajador español se lo cuenta en cifra y busca la manera de tranquilizar a los venecianos.

**Por qué se escribió.** Era el verano siguiente a Lepanto y los aliados, España, el papa y Venecia, volvían a salir contra los turcos. Una parte de la flota se había adelantado sin don Juan. Él llegó a Corfú, no la encontró y le ordenó volver. En Venecia lo supieron por cartas del 28 de agosto y se alarmaron.

**Qué preocupaba.** Que la alianza se rompiera por la desconfianza. Algunos venecianos pensaban que a don Juan no lo detenía el mal tiempo, sino el enfado porque no lo habían esperado en Corfú. «Como son muchos y sospechosos, qualquiera cosa les mue[ve]», escribe Guzmán. Como nadie se lo había dicho a él abiertamente, prefirió no dar explicaciones y se lo contó al nuncio, que habló con ellos y los calmó. La flota había salido por fin de Corfú el 8 de septiembre, cuatro días antes de esta carta. La campaña fracasó ante Navarino, y en marzo Venecia firmó la paz por su cuenta.

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Portrait_of_Pope_Innocent_IX_(Fidenza_Cathedral_Museum_-_Museo_del_Duomo_di_Fidenza,_Fidenza).jpg"><img src="docs/img/retratos/1572_nuncio_facchinetti.jpg" width="110" alt="Retrato de El nuncio Facchinetti"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Inocencio_IX">El nuncio Facchinetti</a></b><br>aquí, ya papa, Inocencio IX</sub></td>
</tr>
</table>

- *Escribe:* **[Diego Guzmán de Silva](https://es.wikipedia.org/wiki/Diego_Guzm%C3%A1n_de_Silva)**, embajador de Felipe II en Venecia.
- *Recibe:* **[don Juan de Austria](https://es.wikipedia.org/wiki/Juan_de_Austria)**, hermanastro de Felipe II y jefe de la flota aliada.
- *Se menciona a:* «estos señores», el gobierno de Venecia; y el **[nuncio](https://es.wikipedia.org/wiki/Inocencio_IX)**, el embajador del papa en Venecia, Giovanni Antonio Facchinetti, que años después fue el papa Inocencio IX.

[Su ficha en la serie](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1572) · [Cómo se comprobó la clave en ella](#la-clave-de-1573-lee-una-carta-de-1572--27-de-diciembre-de-2026)

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Juan de Zúñiga:** grabado anónimo del libro de Parrino sobre los virreyes de Nápoles, hacia 1692-1694, más de un siglo posterior a la carta; Biblioteca Nacional de España. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Retrato_de_Juan_de_Z%C3%BA%C3%B1iga.jpg)
- **Don Juan de Austria:** Alonso Sánchez Coello, 1567. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:John_of_Austria_portrait.jpg)
- **El nuncio Facchinetti:** anónimo, según Hieronymus Wierix, principios del siglo XVII; Museo del Duomo de Fidenza. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Pope_Innocent_IX_%28Fidenza_Cathedral_Museum_-_Museo_del_Duomo_di_Fidenza,_Fidenza%29.jpg)

</details>

<!-- /contexto -->

## Qué dice la carta, en español y en inglés

Se conserva la ortografía del papel; la puntuación y las mayúsculas son nuestras. La cifra de esta carta no marca ñ, ç ni letras dobles: las hemos puesto nosotros en nueve palabras (ella, esperança, heziessen, engañar, quisiesse, passo, viesse y las dos veces que sale cavallero). «( )» son letras que faltan o abreviaturas desarrolladas; «{ }», una letra que sobra. En cursiva, un signo que vale una palabra entera. Lectura de un modelo de Claude, sin revisión experta.

<!-- texto -->
| Español | Inglés |
|:---|:---|
| **Sin cifra** | **In clear** |
| Ser(enissi)mo Señor. Ocho dias avia que | Most Serene Lord: For eight days |
| **En cifra** | **In cipher** |
| estava *aqui* fray Juan Vareli, *quando* recebi la *carta* de *Vuestra Excelencia* en cifra, en que me manda que advierta si en su modo de ablar da muestras que se puede creer lo que promete. | Fray Juan Vareli had been here when I received Your Excellency's letter in cipher, in which you order me to notice whether his way of speaking shows that what he promises can be believed. |
| La relacion que *Vuestra Excelencia* acusa en {e}sta *carta* no vino con ella, y yo he mirado con atencion a este cavallero, y el sabe tam bien dezir lo que quiere que, estandose a su relacion, no se puede dexar de tener mucha esperança de buen *effecto*. | The report that Your Excellency mentions in that letter did not come with it. I have observed this knight attentively, and he knows so well how to say what he wants that, if one goes by his account, one cannot help having great hope of a good outcome. |
| Ha ablado algunas vezes a estos *turco*s, y para traerlos a que heziessen el rescate que han ofrecido, ha sido menester usar de mucho artificio y saberlos muy bien engañar; y en esto se ha mostrado *hombre* tan astuto que se puede creer que sabria, *quando* quisiesse, usar de la mesma arte con los *christiano*s. | He has spoken several times with these Turks. To bring them to pay the ransom they have offered, it has taken much artifice and knowing very well how to deceive them; and in this he has shown himself so astute a man that one may believe he would know, whenever he wished, how to use the same art with the Christians. |
| Pareceme *amigo* de su *negocio* y del *dinero*, y un Francisco Acida, que dize que es agente de *Vuestra Excelencia* en *Levante*, que passo por *aqui* el sabado, me ha puesto algunas sospechas deste cavallero. *Vuestra Excelencia* podra mandar ynfor(mar) del de lo que sabe; y *hasta* que yo viesse otra *cosa*, sienpre creere que fray Juan Vareli trata *como* deve; *pero*, por cumplir lo que *Vuestra Excelencia* me manda, he querido dezir *quanto* he podido entender. | He seems to me fond of his own business and of money. And one Francisco Acida, who says he is Your Excellency's agent in the Levant and who passed through here on Saturday, has given me some suspicions about this knight. Your Excellency may order that he be asked what he knows. Until I see otherwise, I shall always believe that Fray Juan Vareli is acting as he should; but, to do what Your Excellency orders, I have wished to say all that I have been able to learn. |
| **Sin cifra** | **In clear** |
| Guarde N(uestro) S(eñor) y acreciente la ser(enissi)ma pers(on)a y estado de V. Ex(celenci)a como yo desseo. De Roma, a IX de março 1573. | May Our Lord keep Your Excellency's most serene person and increase your estate, as I desire. From Rome, 9 March 1573. |
| **De otra mano** | **In another hand** |
| D(e) V(uestra) Ex(celenci)a mayor servidor que sus ser(enissi)mas manos besa, Don Juan de Çuñiga. | Your Excellency's greatest servant, who kisses your most serene hands, Don Juan de Zúñiga. |

<!-- /texto -->

Con las dudas, la versión en castellano de hoy y las notas sobre los nombres: [lectura en español](lectura_carta_roma_1573.md) · [en inglés](lectura_carta_roma_1573.en.md).

<!-- clave -->
## La clave y el sistema de cifrado

**Qué sistema es.** Una cifra **silábica regular con nomenclátor**, manual, de las que usaban los ministros de Felipe II. Casi todos los signos son una sílaba o una letra. El *nomenclátor* es la lista de palabras con signo propio.

**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita: está **reconstruida** comparando la carta que Sancho de Padilla escribió a don Juan desde Génova el 7 de noviembre de 1573 con su texto en claro de la época. La completan tres cartas de Guzmán de Silva, también de 1573, que usan la misma clave y llevan el descifrado al margen. Es distinta de las de 1575 ([París](https://github.com/coforfe/carta-paris-1575) y [Gandía](https://github.com/coforfe/carta-gandia-1575)).

![Arriba, una línea en cifra de la carta de Padilla con el valor de cada signo debajo: -ra que sea necesario hazerse tal de-. Abajo, las mismas palabras en el texto en claro de la época](docs/img/necesario.jpg)

*Carta de Padilla, f. 560v, línea 10, y debajo el texto en claro de la época (f. 562r): «[ma]nera que sea nescess(ari)o hazerse tal demos[tracion]». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortada y con los valores añadidos.*

**1. La regla: el signo da la consonante y la marca da la vocal.** Los números de las consonantes siguen el orden alfabético: 12 l, 13 m, 14 n, 17 p, 18 qu, 19 r, 20 s, 21 t, 22 v.

| Marca | Se escribe aquí | Añade | Ejemplo |
|:---:|:---:|:---:|:---:|
| Cola larga, como una p o una e | `s` | a | `21s` = ta |
| Cruz detrás | `+` | e | `21+` = te |
| Palito detrás | `-` | i | `21-` = ti |
| Cola en forma de b o de 6 | `b` | o | `21b` = to |
| Rasgo inclinado encima | `'` | u | `21'` = tu |
| Sin marca | | nada | `14` = n |
| Rasgo encima y otra marca | `+'` | u y esa vocal | `17+'` = pue |
| Cruz encima | `*` | anula el signo | `9*` = nada |

**2. Consonante y vocal.** Solo se ponen los signos vistos en las dos cartas; «·» quiere decir que no ha salido.

| Valor | a | e | i | o | u | sola |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **b** | `1s` | `1+` | `1-` | · | `1'` | · |
| **c** | `os` | `o+` | `o-` | `ob` | `o'` | `o` |
| **ch** | `Øs` | `Ø+` | · | `Øb` | · | · |
| **d** | `4s` | `4+` | `4-` | `4b` | · | `4` |
| **f** | `7s` | · | `7-` | `7b` | · | · |
| **g** | `8s` | `8+` | · | `8b` | `8'` | · |
| **h** | `9s` | `9+` | · | · | · | · |
| **j** | · | · | · | · | `10'` | · |
| **l** | `12s` | `12+` | `12-` | `12b` | · | `12` |
| **m** | `13s` | `13+` | `13-` | `13b` | `13'` | `13` |
| **n** | `14s` | `14+` | `14-` | `14b` | · | `14` |
| **p** | `17s` | `17+` | · | `17b` | `17'` | · |
| **qu** | `18s'` | `18+` | `18-` | · | · | · |
| **r** | `19s` | `19+` | `19-` | `19b` | · | `19` |
| **s** | `20s` | `20+` | `20-` | `20b` | `20'` | `20` |
| **t** | `21s` | `21+` | `21-` | `21b` | `21'` | · |
| **v** | `22s` | `22+` | `22-` | · | · | · |
| **x** | `ys` | · | · | · | · | · |
| **y** | `gs` | · | · | `gb` | · | · |
| **z** | · | `x+` | `x-` | · | · | · |

`Ø` es una o con un punto dentro. `g` es un 9 cerrado como un 8, distinto del `9` de la h.

**3. Grupos con r y con l.** Aquí el signo es una letra. El valor de `P-` es inferido.

| Valor | a | e | i | o | u | solo |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **bl** | `Bs` | `B+` | · | · | · | · |
| **br** | `bs` | · | `b-` | · | · | · |
| **cr** | · | `c+` | `c-` | · | · | · |
| **dr** | `ds` | `d+` | `d-` | · | · | `d` |
| **fr** | `fs` | `f+` | `f-` | · | · | · |
| **pl** | · | · | `P-` | · | · | · |
| **pr** | · | `p+` | · | `pb` | · | · |
| **tr** | `ts` | `t+` | · | · | · | · |

**4. Vocales sueltas.** Hay dos números para a, e, o. Padilla usa siempre el primero y Zúñiga siempre el segundo. El margen de Guzmán de Silva confirma los tres segundos: `3` `2` = a · `6` `5` = e · `16` `15` = o · `22` = u. La y es `g`; una `L` suelta vale a en Padilla.

**5. Palabras con signo propio.** Van por orden alfabético: las numeradas, por su número, y las de dos letras, por la consonante y la vocal del signo. Entre las que confirman los textos de la época no hay excepciones en las de dos letras ni en las de dos cifras; en las demás hay cuatro. En cursiva, lo deducido por el sentido y por ese orden; lo demás lo dan los textos de la época.

| Serie | Signo y palabra |
|:---:|:---|
| Número con ángulo encima | 102 quando · 103 *quanto* · 135 servicio · 148 su magestad · 161 turco · 182 vuestra alteza · 183 vuestra excelencia |
| Número de dos cifras | 30 *Levante* · 43 mas · 53 mucho · 53: mucha · 65 negocio · 72 occasion · 81 parte · 83 pero · 90 porque |
| Dos letras | `bi` agora · `ci` *amigo* · `cu` antes · `co` año · `Da` aqui · `fi` assi · `he` Berveria · `lo` carta · `Ta` *christiano* · `pe` como · `xo` copia · `se` correo · `gi` cosa · `si` cosa · `va` dicha · `vu` dinero · `Zo` *effecto* |
| Tres letras | `flo` estado · `glu` fin · `bri` Francia · `bru` fuerça · `cro` galera · `dri` gente · `fre` governador · `gro` *hasta* · `pru` hombre · `dru` particular (?) |
| Solo en Guzmán de Silva: números | 31 libertad · 36 luego · 47 -mente · 73 officio · 76 orden · 82 paz · 86 *Polonia* · 99 qual · 200 *dozientos* · 109 republica · 112 resolucion · 113 rey · 114 reyna · 117 rey de Francia · 119 Roma · 126 secreto · 128 siempre · 132 señores · 147 su santidad · 153 tiempo · 167 verdad |
| Solo en Guzmán de Silva: letras | `ca` alla · `ce` alli · `du` armada · `fü` avisa(r) · `fu` aun · `mo` católico · `Na` cavallos · `su` christiandad · `Pa` consejo · `Ra` Constantinopla · `ya` duque · `Za` duque de Ferrara · `zu` embaxador · `Bla` emperador · `bre` francés · `fro` grande · `gre` guerra · `Prä` hermana · `Pra` hermano · `pri` hombre · `tru` Inglaterra |

`53:` lleva dos puntos encima. `gi` y `si` parecen el mismo signo, escrito por dos manos. El (?) de `dru` es porque el texto de la época dice «particulares», pero el orden alfabético pediría algo como «ginoveses».

**Cuánta seguridad hay.** De los 460 signos de la carta de Zúñiga, 377 (82 %) tienen un valor que ya estaba en la clave cerrada antes de leerla; 76 lo tienen por los textos de la época mirados después; y 7 son deducidos, seis de ellos palabras. Eso mide la clave, no los errores al mirar cada signo.

<!-- /clave -->

## Cambios recientes y conclusiones

*Lo último, arriba. Los apartados anteriores se conservan debajo, tal como se escribieron.*

---

### El signo `vu`, en tres cartas · 27 de diciembre de 2026

![Cuatro recortes ampliados: a, «vu» pequeño y alzado del f. 259r; b, «vu» de tamaño normal del f. 324r; c, un signo tachado y retocado del f. 566v; d, «zu» del mismo f. 566v, con la cola hacia abajo](docs/img/formas_vu.jpg)

*a) f. 259r, renglón 6 (1572); b) f. 324r, renglón 14 (1573); c) f. 566v, renglón 3 (1573); d) «zu» en el f. 566v, renglón 1. Fotos: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortadas, ampliadas y montadas.*

- **Lo pidió Cyphersolver:** en 1572 `vu` es «Corfú» y en 1573 se leyó «dinero». ¿Hay alguna marca que separe dos signos?
- **No hemos visto ninguna marca** (comprobado en las fotos). En el f. 259r (a) el signo va más pequeño y alzado; en el f. 324r (b), de tamaño normal. Son manos distintas: eso solo no separa dos signos.
- **«Corfú» es seguro y «dinero» no.** En el f. 259r lo da el descifrado de la época. En el f. 324r, «dinero» sale solo del sentido y del orden alfabético.
- **El del f. 566v no está claro** (c). Está tachado y retocado, y su primer trazo baja con una cola, como el `zu` («embajador») de la misma hoja (d). Puede que el secretario corrigiera un `zu` en `vu`. El margen dice «…neros y presentes», que apoya «dineros», pero no sirve de prueba limpia del signo.
- **Sigue abierto** (NO VERIFICADO): o la tabla cambió `vu` entre 1572 y 1573, o «dinero» está mal leído.

---

### La clave de 1573 lee una carta de 1572 · 27 de diciembre de 2026

![Tres renglones de la carta de Guzmán de Silva: números en cifra y, encima de cada renglón, el descifrado de la época: y no an faltado algunos que an pensa[do], a V. Ex.a ... sino el haver resentido, otra diligencia como eran obligados](docs/img/f259.jpg)

*Carta de Guzmán de Silva a don Juan de Austria, Venecia, 12 de septiembre de 1572, f. 259r. Encima de cada renglón de números, el descifrado de la época. Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortada.*

**En una frase:** la clave sirve también en una carta escrita seis meses antes, que no se había usado para hacerla.

- **Prueba 3, con predicción guardada antes de copiar los signos.** Con la clave cerrada de la prueba 1, sin tocar nada, sale el 70 % de las letras del descifrado de la época; se pedía el 70 %. Con la clave ampliada, el 89 %. La mejor de 200 claves barajadas llega al 12 %.
- **Los dos últimos renglones no llevan descifrado** y se leen solo con la clave: «es menester llevar todas este`xs`, porque son naturales en las repúblicas». El signo `xs` no sale en ninguna otra carta, así que esa palabra no se lee entera.
- **Valores nuevos, inferidos:** `vo` «diligencia», 106 «razón» y los números con dos puntos encima (`14:` nu, `4:` de). Hay tres signos que parecen nulos.
- **Una duda nueva:** en 1572 el signo `vu` es «Corfú», y en 1573 parecía «dinero». Puede que la tabla cambiara ese signo entre una carta y otra.

**Lo que no se puede afirmar.** Que la comprobación sea ciega del todo. El descifrado de la época estaba a la vista al copiar los signos, y quien copiaba ya conocía la clave.

---

### Las cartas de Guzmán de Silva, enteras · 26 de diciembre de 2026

![Arriba, el final de un renglón de la carta de Zúñiga: su negocio y del dinero. Debajo, un renglón tachado de Guzmán de Silva: de sacarle mas dineros y presentes. Más abajo, dos trozos del margen: de sacarle m, neros y presentes](docs/img/dinero.jpg)

*Arriba, f. 324r, línea 14: «su negocio y del dinero». Debajo, carta de Guzmán de Silva, f. 566v: «de sacarle mas dineros y presentes», y dos trozos de su margen: «de sacarle m[…]» y «[…]neros y presentes». Fotos: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortadas, ampliadas y con los valores añadidos.*

**En una frase:** transcritas enteras, las tres cartas confirman la clave y «dinero», y corrigen un signo de la tabla.

- **La clave es la misma.** Al leer los 113 renglones de cifra con la clave ampliada sale el 91 % de las letras del margen de la época. Con la clave cerrada, sin añadir nada, sale el 69 %; con la mejor de 200 claves barajadas, el 12 %.
- **Quedan confirmados** `vu` «dinero», el 2 como a y el 15 como o. «Dinero» se apoya en un solo pasaje, con el signo retocado y tachado.
- **Siguen siendo deducidas seis palabras:** «effecto», «christiano», «Levante», «amigo», «hasta» y «quanto». «Hasta» gana apoyo: cae entre «guerra» y «hermano».
- **Corrección.** La tabla decía que `Za` es «duque». Es «duque de Ferrara»; «duque» es `ya`. Ese signo no sale en la carta de Zúñiga y su lectura no cambia.

**Lo que no se puede afirmar.** Es un cotejo, no una prueba a ciegas: el margen se tenía a la vista al transcribir. Quedan sin valor completo tres signos de esas cartas (`yi`, `quo` y 108), porque el margen está cortado.

---

### Los seis signos que faltaban · 26 de diciembre de 2026

![Arriba, un renglón de la carta de Zúñiga con el valor de cada signo: christianos, pareceme amigo de su negocio y del dinero. En medio, un renglón de Guzmán de Silva: dexando los negocios. Abajo, el margen de esa carta, con las mismas palabras](docs/img/negocio.jpg)

*Arriba, f. 324r, línea 14. En medio, carta de Guzmán de Silva, f. 566v: «dexando los negocios», tachado en el papel. Abajo, su margen, cortado por arriba: «[de]xando los negocios». El signo de «negocio» es el mismo. Fotos: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortadas, ampliadas y con los valores añadidos.*

**En una frase:** otras tres cartas del mismo tomo usan la misma clave, y con ellas ya no queda ningún signo sin valor.

- **Las cartas** son de Guzmán de Silva a don Juan de Austria, de 1573 (ff. 497, 504 y 566), y llevan al margen el descifrado de la época.
- **Uno de los seis está comprobado:** `65`, «negocio».
- **Tres son muy probables:** `Zo` «effecto», `Ta` «christiano» y `30` «Levante». **Dos son probables:** `ci` «amigo» y `vu` «dinero». Son las palabras que piden el orden alfabético de la clave y la frase.
- **Dos signos estaban mal copiados:** `Po` es `Zo` e `Ia` es `Ta`. La primera transcripción se conserva.
- **El margen confirma** lo que era deducido: «Vuestra Excelencia», «turco», «hombre», «pero», «cosa» y el 5 como e.

**Lo que no se puede afirmar.** Esto es edición, no una prueba: los márgenes se vieron antes. De esas cartas solo se han leído pasajes sueltos. El signo de «amigo» se parece al que Guzmán usa para «cri», que aquí no da sentido.

---

### Pruebas 1 y 2 y primera lectura · 26 de diciembre de 2026

![Dos trozos de la carta de Zúñiga con el valor de cada signo debajo: estava aqui fray Juan Vareli quando; y un Francisco Acida](docs/img/nombres.jpg)

*Folio 324r, líneas 1 y 14: «estava aqui fray Juan Vareli, quando» y «y un Francisco Acida». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; enderezada, recortada y con los valores añadidos.*

**En una frase:** el texto en claro de una carta de Génova ha dado la clave de otra escrita en Roma ocho meses antes.

- **La clave sale de la carta de Padilla,** comparando sus signos con el texto de la época (f. 562).
- **Funciona donde no se había usado:** 80 % de parecido, frente al 33 % de la mejor clave barajada (prueba 1).
- **Lee la de Zúñiga** sin cambiar nada de lo cerrado; después se añadió lo que Padilla no usa.
- **La edición se ha cotejado letra a letra** con lo que da la clave, sin diferencias fuera de lo marcado.

**Predicciones que fallaron.** Ninguna; solo ha habido dos pruebas, y la segunda no llevaba predicción guardada.

**Lo que no se puede afirmar.** Que la lectura sea exacta, ni que seamos los primeros en leerla.

## Todas las pruebas, en orden

| N.º | Pregunta | Resultado |
|:---:|:---|:---|
| 1 | ¿Lee la clave cerrada la parte reservada de la carta de Padilla? | **Sí**: parecido de 0,80; hacía falta 0,70, y la mejor clave barajada da 0,33 |
| 2 | ¿Da la misma clave castellano en la carta de Zúñiga? | **Sí**: nota de -2,22; la mejor de 200 barajadas da -2,48, y la carta de Padilla, -2,04. Sin predicción guardada |
| 3 | ¿Lee la clave cerrada la carta de Guzmán de Silva de 1572 (f. 259)? | **Sí**: 0,70 de las letras del descifrado de la época con la clave cerrada (hacía falta 0,70), 0,89 con la ampliada; la mejor barajada da 0,12 |

La nota de la prueba 2 mide cuánto se parecen las secuencias de letras a las del castellano del *Quijote*: cuanto más cerca de 0, más castellano. No se calcula igual que en el proyecto de Gandía y no se puede comparar con la de allí.

## Lo siguiente

1. Que una persona experta en paleografía o en la época revise la lectura.
2. Buscar en otras cartas con esta clave las seis palabras deducidas.
3. Consultar los artículos de J. M. Floristán sobre Barelli (1994 y 1998) y los tomos 97 y 102 de la *Colección de documentos inéditos*, por si citan la carta.
4. Una segunda transcripción independiente, a ser posible humana.

## Límites

- Una sola transcripción, repasada por quien ya conocía el sistema.
- **La comprobación no es del todo ciega:** quien copió los signos ya adivinaba el sistema, también en el trozo reservado, y al copiar la carta de Zúñiga ya reconocía palabras.
- La página del texto en claro (f. 562) se había visto entera a tamaño pequeño antes de reservar el trozo.
- La carta de Zúñiga no tiene copia antigua con que compararla. Su apoyo es que la misma clave da en ella castellano seguido y dos nombres que existen en otras fuentes.
- La predicción se guardó en el historial antes que el resultado, pero ese historial se hizo en el ordenador del autor.

## Dónde leer los resultados

| Archivo | Contenido |
|:---|:---|
| [`lectura_carta_roma_1573.md`](lectura_carta_roma_1573.md) | **Lectura** seguida, en castellano de hoy, con dudas y notas |
| [`lectura_carta_roma_1573.en.md`](lectura_carta_roma_1573.en.md) | La misma lectura, en inglés |
| [`informe_carta_roma_1573.md`](informe_carta_roma_1573.md) | Registro de trabajo: pruebas y decisiones |
| [`resultados/edicion_zuniga_v3.txt`](resultados/edicion_zuniga_v3.txt) | La edición, línea a línea (antes: [primera](resultados/edicion_zuniga.txt) y [segunda](resultados/edicion_zuniga_v2.txt)) |
| [`resultados/transcripcion_v2_zuniga.txt`](resultados/transcripcion_v2_zuniga.txt) | Los signos de la carta de Zúñiga ([primera versión](resultados/transcripcion_v1_zuniga.txt)) |
| [`resultados/transcripcion_v1_guzman.txt`](resultados/transcripcion_v1_guzman.txt) | Los signos de las tres cartas de Guzmán de Silva |
| [`resultados/margen_guzman.txt`](resultados/margen_guzman.txt) | El descifrado de la época que llevan al margen |
| [`resultados/transcripcion_v2_padilla.txt`](resultados/transcripcion_v2_padilla.txt) | Los signos de la carta de Padilla |
| [`resultados/f562_transcripcion_epoca_estudio.txt`](resultados/f562_transcripcion_epoca_estudio.txt), [`reserva`](resultados/f562_transcripcion_epoca_reserva.txt) | Transcripción del texto en claro de la época |
| [`analisis/tabla_roma_1573.py`](analisis/tabla_roma_1573.py) | La clave cerrada con que se hicieron las pruebas |
| [`analisis/tabla_roma_1573_v4.py`](analisis/tabla_roma_1573_v4.py) | Lo añadido después (sobre la [v2](analisis/tabla_roma_1573_v2.py) y la [v3](analisis/tabla_roma_1573_v3.py)) |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origen de las fotos: URL, fecha, licencia y SHA-256 |

## Cómo reproducirlo

Hace falta Python 3.11; para las figuras, también Pillow y PyMuPDF. Las fotos y el *Quijote* no se incluyen: se descargan siguiendo [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/prueba_reserva.py . comprobar
python3 -I analisis/prueba_zuniga.py .
python3 -I analisis/leer.py . zuniga
python3 -I analisis/cotejar.py .
python3 -I analisis/orden_alfabetico_v2.py .
python3 -I analisis/cotejar_guzman.py .
```

La primera orden compara huellas; la segunda y la tercera repiten las pruebas y vuelven a escribir su resultado (la tercera necesita el *Quijote*); la cuarta da la carta sílaba a sílaba con la clave cerrada; la quinta coteja la edición con la clave ampliada; la sexta comprueba el orden alfabético de las palabras; la séptima coteja las cartas de Guzmán de Silva con su margen. La transcripción la hizo un modelo mirando las imágenes, así que no se repite con un script.

## Créditos

- Fotografías: Biblioteca Nacional de España, *Documentos relativos a don Juan de Austria*, Mss/783, imágenes 276, 435, 436, 442, 443, 491 a 494, 497 y 498 ([ficha](https://bnedigital.bne.es/bd/es/card?id=96dbbaf0-f5b9-43f1-aaf8-6f1d35c6fdc2)), CC BY 4.0.
- El texto en claro del f. 562, del que sale la clave, es de una mano de la época.
- La pista de que la carta estaba sin descifrar viene de Cyphersolver ([entrada 11982](https://cyphersolver.com/solve/11982.html)).
- Sobre Barelli y Acida: G. De Caro, [«Barelli, Giovanni»](https://www.treccani.it/enciclopedia/giovanni-barelli_(Dizionario-Biografico)/), *Dizionario Biografico degli Italiani*, 6, 1964; E. Sola, [«El caballero de Malta Juan Barelli»](https://www.archivodelafrontera.com/archivos/el-caballero-de-malta-juan-barelli-y-sus-propuestas-para-la-conquista-de-grecia-en-1574/), Archivo de la Frontera, 2014.
- Otras cartas de Zúñiga del mismo tomo: C. Rosell, [*Historia del combate naval de Lepanto*](https://archive.org/details/historiadelcomba00roseuoft), 1853.
- Texto de comparación de la prueba 2: Cervantes, *Don Quijote*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000).

Los análisis se escribieron y ejecutaron con ayuda de Claude (Anthropic) como asistente de programación.

## Licencia

- **Código** (`analisis/`): [MIT](LICENSE).
- **Informes, textos, figuras y resultados:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Fotografías:** Biblioteca Nacional de España, CC BY 4.0.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
