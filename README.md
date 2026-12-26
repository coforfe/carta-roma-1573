# Juan de Zúñiga's letter from Rome, 1573: a reproducible study

**English** · [Español](README.es.md)

> **Status: the key has been found and the letter reads as continuous text, except for six signs.** The key was drawn from another letter in the same volume, which survives with its clear text of the time, and tested on a passage that had been set aside. It still needs review by a human expert. [The reading is here](lectura_carta_roma_1573.en.md).

**Go to:** [What it says](#what-the-letter-says-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [What comes next](#what-comes-next) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 26 December 2026, after tests 1 and 2 and the first reading.*

On 9 March 1573 Don Juan de Zúñiga, Philip II's ambassador in Rome, wrote Don John of Austria a letter that is almost entirely in cipher. It is kept at the Biblioteca Nacional de España (Mss/783, f. 324r). We looked for earlier readings and found none, though the search was not exhaustive; archives have not been searched.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to those sixteenth-century texts.

![The letter: the heading "Ser.mo Señor", the words "Ocho dias avia que" and, below, lines of numbers, letters and signs; a red box marks the first passage in cipher](docs/img/carta_zuniga.jpg)

*Folio 324r. The heading, the first words and the farewell are in clear. The box marks the passage that says "estava aqui fray Juan Vareli, quando" (Fray Juan Vareli had been here when). Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; straightened and cropped, with the mark added.*

### What we know

- **What it is about.** Don John of Austria wants to know whether he can believe what Fray Juan Vareli promises. Zúñiga answers that he speaks very well and has managed to trick some Turks into paying their ransom: for that very reason, he could trick others. Until he sees otherwise, he trusts him.
- **The system is very regular:** the sign gives the consonant and a mark gives the vowel. There are also words with a sign of their own.
- **The key works on text that was not used to make it.** On the passage set aside from Padilla's letter, the reading is 80% similar to the clear text of the time. 70% was required, and the best of 200 shuffled keys reached 33% (test 1).
- **The same key gives Spanish in Zúñiga's letter** (test 2). It already gave a value to 82% of its signs before we read it.
- **The names exist.** They were read with the key alone and looked up afterwards. Giovanni Barelli, "Bareli" or "Vareli", was a knight of Malta and a spy in the Levant; he blamed the failure of a mission in 1570 on a priest from Rhodes called Acida. In the letter, the man who speaks ill of Vareli is "un Francisco Acida".

### What we do not know

- **Six words** with a sign of their own that occur only once. One is the place where Acida claimed to be Don John's agent; another, the people Fray Juan could use his tricks on.
- **Eleven values deduced afterwards:** the other form of a, e, o, the group "pl" and seven words, among them "turco" (Turk), "hombre" (man) and "Vuestra Excelencia" (Your Excellency).
- **Whether Fray Juan Vareli is that Barelli.** It is very probable, but inferred. That the two Acidas were related is a conjecture.
- **How often the transcription is wrong.** The same reader, a Claude model, made it and rechecked it.

It is a sister project of the letters of 1575 from [Paris](https://github.com/coforfe/carta-paris-1575) and from the [Duke of Gandía](https://github.com/coforfe/carta-gandia-1575), in the same volume; of the London letters of [1687](https://github.com/coforfe/carta-londres-1687) and [1624](https://github.com/coforfe/carta-londres-1624); and of the [letters of Charles V of 1530](https://github.com/coforfe/cartas-carlosv-1530).

## What the letter says, in Spanish and English

The Spanish keeps the spelling of the paper; punctuation and capitals are ours. The cipher of this letter does not mark ñ, ç or double letters: we have added them in nine words (ella, esperança, heziessen, engañar, quisiesse, passo, viesse and both times cavallero occurs). "( )" marks missing letters or expanded abbreviations; "{ }", a letter too many; "[…]", an unread sign. In italics, a sign that stands for a whole word. Reading by a Claude model, without expert review.

<!-- texto -->
| Spanish | English |
|:---|:---|
| **Sin cifra** | **In clear** |
| Ser(enissi)mo Señor. Ocho dias avia que | Most Serene Lord: For eight days |
| **En cifra** | **In cipher** |
| estava *aqui* fray Juan Vareli, *quando* recebi la *carta* de *Vuestra Excelencia* en cifra, en que me manda que advierta si en su modo de ablar da muestras que se puede creer lo que promete. | Fray Juan Vareli had been here when I received Your Excellency's letter in cipher, in which you order me to notice whether his way of speaking shows that what he promises can be believed. |
| La relacion que *Vuestra Excelencia* acusa en {e}sta *carta* no vino con ella, y yo he mirado con atencion a este cavallero, y el sabe tam bien dezir lo que quiere que, estandose a su relacion, no se puede dexar de tener mucha esperança de buen […]. | The report that Your Excellency mentions in that letter did not come with it. I have observed this knight attentively, and he knows so well how to say what he wants that, if one goes by his account, one cannot help having great hope of a good […]. |
| Ha ablado algunas vezes a estos *turco*s, y para traerlos a que heziessen el rescate que han ofrecido, ha sido menester usar de mucho artificio y saberlos muy bien engañar; y en esto se ha mostrado *hombre* tan astuto que se puede creer que sabria, *quando* quisiesse, usar de la mesma arte con los […]s. | He has spoken several times with these Turks. To bring them to pay the ransom they have offered, it has taken much artifice and knowing very well how to deceive them; and in this he has shown himself so astute a man that one may believe he would know, whenever he wished, how to use the same art with the […]. |
| Pareceme […] de su […] y del […], y un Francisco Acida, que dize que es agente de *Vuestra Excelencia* en […], que passo por *aqui* el sabado, me ha puesto algunas sospechas deste cavallero. *Vuestra Excelencia* podra mandar ynfor(mar) del de lo que sabe; y *hasta* que yo viesse otra *cosa*, sienpre creere que fray Juan Vareli trata *como* deve; *pero*, por cumplir lo que *Vuestra Excelencia* me manda, he querido dezir *quanto* he podido entender. | It seems to me […] of his […] and of the […]. And one Francisco Acida, who says he is Your Excellency's agent in […] and who passed through here on Saturday, has given me some suspicions about this knight. Your Excellency may order that he be asked what he knows. Until I see otherwise, I shall always believe that Fray Juan Vareli is acting as he should; but, to do what Your Excellency orders, I have wished to say all that I have been able to learn. |
| **Sin cifra** | **In clear** |
| Guarde N(uestro) S(eñor) y acreciente la ser(enissi)ma pers(on)a y estado de V. Ex(celenci)a como yo desseo. De Roma, a IX de março 1573. | May Our Lord keep Your Excellency's most serene person and increase your estate, as I desire. From Rome, 9 March 1573. |
| **De otra mano** | **In another hand** |
| D(e) V(uestra) Ex(celenci)a mayor servidor que sus ser(enissi)mas manos besa, Don Juan de Çuñiga. | Your Excellency's greatest servant, who kisses your most serene hands, Don Juan de Zúñiga. |

<!-- /texto -->

With the doubts and the notes on names: [reading in English](lectura_carta_roma_1573.en.md) · [in Spanish](lectura_carta_roma_1573.md).

<!-- clave -->
## The key and the cipher system

**What system it is.** A **regular syllabic cipher with a nomenclator**, done by hand, of the kind used by Philip II's ministers. Almost every sign is a syllable or a letter. The *nomenclator* is the list of words with a sign of their own.

**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down: it was **reconstructed** by comparing the letter Sancho de Padilla wrote to Don John from Genoa on 7 November 1573 with its clear text of the time. It is not one of the keys of 1575 ([Paris](https://github.com/coforfe/carta-paris-1575) and [Gandía](https://github.com/coforfe/carta-gandia-1575)).

![Above, a line of cipher from Padilla's letter with the value of each sign below: -ra que sea necesario hazerse tal de-. Below, the same words in the clear text of the time](docs/img/necesario.jpg)

*Padilla's letter, f. 560v, line 10, and below it the clear text of the time (f. 562r): “[ma]nera que sea nescess(ari)o hazerse tal demos[tracion]” (that such a show should be necessary). In red, the value of each sign. Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped, with the values added.*

**1. The rule: the sign gives the consonant and the mark gives the vowel.** The numbers of the consonants follow alphabetical order: 12 l, 13 m, 14 n, 17 p, 18 qu, 19 r, 20 s, 21 t, 22 v.

| Mark | Written here as | Adds | Example |
|:---:|:---:|:---:|:---:|
| Long tail, like a p or an e | `s` | a | `21s` = ta |
| Cross after | `+` | e | `21+` = te |
| Small upright after | `-` | i | `21-` = ti |
| Tail like a b or a 6 | `b` | o | `21b` = to |
| Slanting stroke above | `'` | u | `21'` = tu |
| No mark | | nothing | `14` = n |
| Stroke above and another mark | `+'` | u and that vowel | `17+'` = pue |
| Cross above | `*` | cancels the sign | `9*` = nothing |

**2. Consonant and vowel.** Only signs seen in the two letters are shown; “·” means it has not turned up.

| Value | a | e | i | o | u | alone |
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

`Ø` is an o with a dot inside. `g` is a 9 closed like an 8, different from the `9` used for h.

**3. Groups with r and l.** Here the sign is a letter. The value of `P-` is inferred.

| Value | a | e | i | o | u | alone |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **bl** | `Bs` | `B+` | · | · | · | · |
| **br** | `bs` | · | `b-` | · | · | · |
| **cr** | · | `c+` | `c-` | · | · | · |
| **dr** | `ds` | `d+` | `d-` | · | · | `d` |
| **fr** | `fs` | `f+` | `f-` | · | · | · |
| **pl** | · | · | `P-` | · | · | · |
| **pr** | · | `p+` | · | `pb` | · | · |
| **tr** | `ts` | `t+` | · | · | · | · |

**4. Vowels on their own.** There are two numbers for a, e, o. Padilla always uses the first and Zúñiga always the second, whose value is inferred: `3` *`2`* = a · `6` *`5`* = e · `16` *`15`* = o · `22` = u. The letter y is `g`; a lone `L` is a in Padilla.

**5. Words with a sign of their own.** The numbered ones run in Spanish alphabetical order. In italics, what is deduced from the sense and from that order; the rest is given by the clear text of the time.

| Series | Sign and word |
|:---:|:---|
| Number with an angle above | 102 quando (when) · 103 *quanto* (how much, all that) · 135 servicio (service) · 148 su magestad (His Majesty) · 161 *turco* (Turk) · 182 vuestra alteza (Your Highness) · 183 *vuestra excelencia* (Your Excellency) |
| Two-digit number | 43 mas (more) · 53 mucho (much) · 53: mucha (much (f.)) · 72 occasion (occasion) · 81 parte (part) · 83 *pero* (but) · 90 porque (because) |
| Two letters | `bi` agora (now) · `cu` antes (before) · `co` año (year) · `Da` aqui (here) · `fi` assi (thus) · `he` Berveria (Barbary) · `lo` carta (letter) · `pe` como (like, as) · `xo` copia (copy) · `se` correo (courier) · `gi` cosa (thing) · `si` *cosa* (thing) · `va` dicha (the said (f.)) |
| Three letters | `flo` estado (state) · `glu` fin (end) · `bri` Francia (France) · `bru` fuerça (force) · `cro` galera (galley) · `dri` gente (people) · `fre` governador (governor) · `gro` *hasta* (until) · `pru` *hombre* (man) · `dru` particular (private person) (?) |
| Unread | `Po` · `Ia` · `ci` · 65 · `vu` · 30 |

`53:` has two dots above. `gi` and `si` look like the same sign, written by two hands. The (?) at `dru` is there because the text of the time says “particulares”, while alphabetical order would call for something like “ginoveses” (Genoese).

**How certain it is.** Of the 460 signs in Zúñiga's letter, 377 (82%) have a value that was already in the key closed before reading it; 77 were deduced afterwards, 62 of them because they are the other form of a, e, o; and 6 are unread. That measures the key, not the mistakes made when looking at each sign.

<!-- /clave -->

## Recent changes and conclusions

*The latest is at the top. Earlier sections are kept below, as they were written.*

---

### Tests 1 and 2 and first reading · 26 December 2026

![Two passages of Zúñiga's letter with the value of each sign below: estava aqui fray Juan Vareli quando; y un Francisco Acida](docs/img/nombres.jpg)

*Folio 324r, lines 1 and 14: "estava aqui fray Juan Vareli, quando" (Fray Juan Vareli had been here when) and "y un Francisco Acida" (and one Francisco Acida). In red, the value of each sign. Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; straightened and cropped, with the values added.*

**In one sentence:** the clear text of a letter from Genoa has given the key to another written in Rome eight months earlier.

- **The key comes from Padilla's letter,** by comparing its signs with the text of the time (f. 562).
- **It works where it had not been used:** 80% similarity, against 33% for the best shuffled key (test 1).
- **It reads Zúñiga's letter** without changing anything in the closed key; what Padilla does not use was added afterwards.
- **The edition was checked letter by letter** against what the key gives, with no differences beyond what is marked.

**Predictions that failed.** None; there have been only two tests, and the second had no saved prediction.

**What cannot be claimed.** That the reading is exact, or that we are the first to read it.

## All the tests, in order

| No. | Question | Result |
|:---:|:---|:---|
| 1 | Does the closed key read the passage set aside from Padilla's letter? | **Yes**: similarity 0.80; 0.70 was required, and the best shuffled key gives 0.33 |
| 2 | Does the same key give Spanish in Zúñiga's letter? | **Yes**: score -2.22; the best of 200 shuffled keys gives -2.48, and Padilla's letter, -2.04. No saved prediction |

The score in test 2 measures how closely the sequences of letters resemble the Spanish of *Don Quixote*: the closer to 0, the more Spanish. It is not computed as in the Gandía project and cannot be compared with the score there.

## What comes next

1. Review of the reading by an expert in palaeography or in the period.
2. A look at Guzmán de Silva's letters of 1573 in the same volume (ff. 497, 504 and 566). They have the solution in the margin and could settle the six signs.
3. J. M. Floristán's articles on Barelli (1994 and 1998) and volumes 97 and 102 of the *Colección de documentos inéditos*, in case they quote the letter.
4. A second, independent transcription, preferably human.

## Limits

- A single transcription, rechecked by a reader who already knew the system.
- **The check is not fully blind:** whoever copied the signs could already guess the system, in the passage set aside too, and already recognised words while copying Zúñiga's letter.
- The page with the clear text (f. 562) had been seen whole at small size before the passage was set aside.
- Zúñiga's letter has no old copy to compare it with. Its support is that the same key gives continuous Spanish in it, and two names that exist in other sources.
- The prediction was saved in the history before the result, but that history was made on the author's computer.

## Where to read the results

| File | Contents |
|:---|:---|
| [`lectura_carta_roma_1573.en.md`](lectura_carta_roma_1573.en.md) | **Reading** as continuous text, with doubts and notes |
| [`lectura_carta_roma_1573.md`](lectura_carta_roma_1573.md) | The same reading, in Spanish, with a modern Spanish version |
| [`informe_carta_roma_1573.md`](informe_carta_roma_1573.md) | Work log: tests and decisions (in Spanish) |
| [`resultados/edicion_zuniga.txt`](resultados/edicion_zuniga.txt) | The edition, line by line |
| [`resultados/transcripcion_v1_zuniga.txt`](resultados/transcripcion_v1_zuniga.txt) | The signs of Zúñiga's letter |
| [`resultados/transcripcion_v2_padilla.txt`](resultados/transcripcion_v2_padilla.txt) | The signs of Padilla's letter |
| [`resultados/f562_transcripcion_epoca_estudio.txt`](resultados/f562_transcripcion_epoca_estudio.txt), [`reserva`](resultados/f562_transcripcion_epoca_reserva.txt) | Transcription of the clear text of the time |
| [`analisis/tabla_roma_1573.py`](analisis/tabla_roma_1573.py) | The closed key used in the tests |
| [`analisis/tabla_roma_1573_v2.py`](analisis/tabla_roma_1573_v2.py) | What was added afterwards |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photos: URL, date, licence and SHA-256 |

## How to reproduce it

Python 3.11 is needed; for the figures, also Pillow and PyMuPDF. The photos and *Don Quixote* are not included: download them following [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/prueba_reserva.py . comprobar
python3 -I analisis/prueba_zuniga.py .
python3 -I analisis/leer.py . zuniga
python3 -I analisis/cotejar.py .
```

The first command compares hashes; the second and third repeat the tests and write their results again (the third needs *Don Quixote*); the fourth gives the letter syllable by syllable with the closed key; the fifth checks the edition against the extended key. The transcription was made by a model looking at the images, so a script cannot repeat it.

## Credits

- Photographs: Biblioteca Nacional de España, *Documentos relativos a don Juan de Austria*, Mss/783, images 276 and 491 to 494 ([record](https://bnedigital.bne.es/bd/es/card?id=96dbbaf0-f5b9-43f1-aaf8-6f1d35c6fdc2)), CC BY 4.0.
- The clear text on f. 562, from which the key comes, is in a hand of the time.
- The hint that the letter was undeciphered comes from Cyphersolver ([entry 11982](https://cyphersolver.com/solve/11982.html)).
- On Barelli and Acida: G. De Caro, ["Barelli, Giovanni"](https://www.treccani.it/enciclopedia/giovanni-barelli_(Dizionario-Biografico)/), *Dizionario Biografico degli Italiani*, 6, 1964; E. Sola, ["El caballero de Malta Juan Barelli"](https://www.archivodelafrontera.com/archivos/el-caballero-de-malta-juan-barelli-y-sus-propuestas-para-la-conquista-de-grecia-en-1574/), Archivo de la Frontera, 2014.
- Other letters by Zúñiga in the same volume: C. Rosell, [*Historia del combate naval de Lepanto*](https://archive.org/details/historiadelcomba00roseuoft), 1853.
- Comparison text for test 2: Cervantes, *Don Quixote*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000).

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, text, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
