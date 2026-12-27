# Juan de Zúñiga's letter from Rome, 1573: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1524-1687](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It gathers all the letters in historical order, with [the context and the people of this one](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1573).

> **Status: the key has been found and the letter can be read in full, with six words deduced.** The key was drawn from another letter in the same volume, which survives with its clear text of the time, and tested on a passage that had been set aside. It still needs review by a human expert. [The reading is here](lectura_carta_roma_1573.en.md).

**Go to:** [Context and people](#historical-context-and-people) · [What it says](#what-the-letter-says-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [What comes next](#what-comes-next) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 27 December 2026, after test 3 on a letter of 1572.*

On 9 March 1573 Don Juan de Zúñiga, Philip II's ambassador in Rome, wrote Don John of Austria a letter that is almost entirely in cipher. It is kept at the Biblioteca Nacional de España (Mss/783, f. 324r). We looked for earlier readings and found none, though the search was not exhaustive; archives have not been searched.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to those sixteenth-century texts.

![The letter: the heading "Ser.mo Señor", the words "Ocho dias avia que" and, below, lines of numbers, letters and signs; a red box marks the first passage in cipher](docs/img/carta_zuniga.jpg)

*Folio 324r. The heading, the first words and the farewell are in clear. The box marks the passage that says "estava aqui fray Juan Vareli, quando" (Fray Juan Vareli had been here when). Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; straightened and cropped, with the mark added.*

### What we know

- **What it is about.** Don John of Austria wants to know whether he can believe what Fray Juan Vareli promises. Zúñiga answers that he speaks very well and has managed to trick some Turks into paying their ransom: for that very reason, he would know how to use the same tricks on the Christians. He seems fond of his own business and of money. Until he sees otherwise, he trusts him.
- **The system is very regular:** the sign gives the consonant and a mark gives the vowel. There are also words with a sign of their own.
- **The key works on text that was not used to make it.** On the passage set aside from Padilla's letter, the reading is 80% similar to the clear text of the time. 70% was required, and the best of 200 shuffled keys reached 33% (test 1).
- **The same key gives Spanish in Zúñiga's letter** (test 2). It already gave a value to 82% of its signs before we read it.
- **The names exist.** They were read with the key alone and looked up afterwards. Giovanni Barelli, "Bareli" or "Vareli", was a knight of Malta and a spy in the Levant; he blamed the failure of a mission in 1570 on a priest from Rhodes called Acida. In the letter, the man who speaks ill of Vareli is "un Francisco Acida".

### What we do not know

- **Whether six words are exact.** No text of the time confirms them. "Effecto" (outcome), "christiano" (Christian), "Levante" (the Levant) and "hasta" (until) are very probable; "amigo" (friend) and "quanto" (all that), probable. They come from the alphabetical order of the key and from the sense.
- **One other deduced value:** the group "pl", which occurs once.
- **Whether Fray Juan Vareli is that Barelli.** It is very probable, but inferred. That the two Acidas were related is a conjecture.
- **How often the transcription is wrong.** The same reader, a Claude model, made it and rechecked it.

It is a sister project of the letters of 1575 from [Paris](https://github.com/coforfe/carta-paris-1575) and from the [Duke of Gandía](https://github.com/coforfe/carta-gandia-1575), in the same volume; of the London letters of [1687](https://github.com/coforfe/carta-londres-1687) and [1624](https://github.com/coforfe/carta-londres-1624); and of the [letters of Charles V of 1530](https://github.com/coforfe/cartas-carlosv-1530).

<!-- contexto -->
## Historical context and people

**Why it was written.** A year and a half had passed since the victory at Lepanto, and the alliance against the Turks was falling apart. Venice signed a separate peace on 7 March, two days before this letter. Don John commanded the fleet and needed informants in the Levant, the eastern Mediterranean.

**What was worrying them.** How far to trust him. Fray Juan Vareli speaks very well and has managed to trick some Turkish prisoners into paying their ransom. For that very reason, Zúñiga thinks, he could deceive Christians too.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Retrato_de_Juan_de_Z%C3%BA%C3%B1iga.jpg"><img src="docs/img/retratos/1573_juan_de_zuniga.jpg" width="110" alt="Portrait of Juan de Zúñiga"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Juan_de_Z%C3%BA%C3%B1iga_y_Requesens">Juan de Zúñiga</a></b><br>writer</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:John_of_Austria_portrait.jpg"><img src="docs/img/retratos/1573_don_juan_de_austria.jpg" width="110" alt="Portrait of Don John of Austria"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/John_of_Austria">Don John of Austria</a></b><br>recipient</sub></td>
</tr>
</table>

- *Writer:* **[Juan de Zúñiga](https://en.wikipedia.org/wiki/Juan_de_Z%C3%BA%C3%B1iga_y_Requesens)**, Philip II's ambassador in Rome.
- *Recipient:* **[Don John of Austria](https://en.wikipedia.org/wiki/John_of_Austria)**, Philip II's half-brother and the victor of Lepanto.
- *Mentioned:* **[Fray Juan Vareli](https://www.treccani.it/enciclopedia/giovanni-barelli_%28Dizionario-Biografico%29/)** (in Italian), very probably Giovanni Barelli, a knight of Malta and spy; and **Francisco Acida**, who calls himself Don John's agent and speaks ill of Vareli.

### The other letter on this page

**Diego Guzmán de Silva, ambassador in Venice → Don John of Austria.** *Venice, 12 September 1572. Mss/783, f. 259r-v.* Venice believes that Don John of Austria does not want to go on with the campaign against the Turks. The Spanish ambassador tells him so in cipher and looks for a way to calm the Venetians.

**Why it was written.** It was the summer after Lepanto, and the allies, Spain, the pope and Venice, were setting out against the Turks again. Part of the fleet had gone ahead without Don John. He reached Corfu, did not find it and ordered it to come back. Venice learned of this from letters of 28 August and took alarm.

**What was worrying them.** That distrust might break the alliance. Some Venetians thought that what held Don John back was not bad weather but anger that they had not waited for him at Corfu. “As they are many and suspicious, anything moves them”, Guzmán writes. As nobody had said it to him openly, he chose not to offer explanations and told the nuncio, who spoke to them and calmed them. The fleet had at last left Corfu on 8 September, four days before this letter. The campaign failed at Navarino, and in March Venice signed a separate peace.

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Portrait_of_Pope_Innocent_IX_(Fidenza_Cathedral_Museum_-_Museo_del_Duomo_di_Fidenza,_Fidenza).jpg"><img src="docs/img/retratos/1572_nuncio_facchinetti.jpg" width="110" alt="Portrait of The nuncio, Facchinetti"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Pope_Innocent_IX">The nuncio, Facchinetti</a></b><br>here, already Pope Innocent IX</sub></td>
</tr>
</table>

- *Writer:* **[Diego Guzmán de Silva](https://en.wikipedia.org/wiki/Diego_Guzm%C3%A1n_de_Silva)**, Philip II's ambassador in Venice.
- *Recipient:* **[Don John of Austria](https://en.wikipedia.org/wiki/John_of_Austria)**, Philip II's half-brother and commander of the allied fleet.
- *Mentioned:* “these lords”, the government of Venice; and the **[nuncio](https://en.wikipedia.org/wiki/Pope_Innocent_IX)**, the pope's ambassador in Venice, Giovanni Antonio Facchinetti, who years later became Pope Innocent IX.

[Its entry in the series](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1572) · [How the key was tested on it](#the-1573-key-reads-a-letter-of-1572--27-december-2026)

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Juan de Zúñiga:** anonymous print from Parrino's book on the viceroys of Naples, about 1692-1694, more than a century later than the letter; Biblioteca Nacional de España. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Retrato_de_Juan_de_Z%C3%BA%C3%B1iga.jpg)
- **Don John of Austria:** Alonso Sánchez Coello, 1567. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:John_of_Austria_portrait.jpg)
- **The nuncio, Facchinetti:** anonymous, after Hieronymus Wierix, early 17th century; Fidenza Cathedral Museum. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Pope_Innocent_IX_%28Fidenza_Cathedral_Museum_-_Museo_del_Duomo_di_Fidenza,_Fidenza%29.jpg)

</details>

<!-- /contexto -->

## What the letter says, in Spanish and English

The Spanish keeps the spelling of the paper; punctuation and capitals are ours. The cipher of this letter does not mark ñ, ç or double letters: we have added them in nine words (ella, esperança, heziessen, engañar, quisiesse, passo, viesse and both times cavallero occurs). "( )" marks missing letters or expanded abbreviations; "{ }", a letter too many. In italics, a sign that stands for a whole word. Reading by a Claude model, without expert review.

<!-- texto -->
| Spanish | English |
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

With the doubts and the notes on names: [reading in English](lectura_carta_roma_1573.en.md) · [in Spanish](lectura_carta_roma_1573.md).

<!-- clave -->
## The key and the cipher system

**What system it is.** A **regular syllabic cipher with a nomenclator**, done by hand, of the kind used by Philip II's ministers. Almost every sign is a syllable or a letter. The *nomenclator* is the list of words with a sign of their own.

**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down: it was **reconstructed** by comparing the letter Sancho de Padilla wrote to Don John from Genoa on 7 November 1573 with its clear text of the time. Three letters from Guzmán de Silva, also of 1573, complete it: they use the same key and carry the decipherment in the margin. It is not one of the keys of 1575 ([Paris](https://github.com/coforfe/carta-paris-1575) and [Gandía](https://github.com/coforfe/carta-gandia-1575)).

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

**4. Vowels on their own.** There are two numbers for a, e, o. Padilla always uses the first and Zúñiga always the second. Guzmán de Silva's margin confirms all three of the latter: `3` `2` = a · `6` `5` = e · `16` `15` = o · `22` = u. The letter y is `g`; a lone `L` is a in Padilla.

**5. Words with a sign of their own.** They run in Spanish alphabetical order: the numbered ones by their number, the two-letter ones by the consonant and vowel of the sign. Among those confirmed by texts of the time there are no exceptions in the two-letter or two-digit ones; in the rest there are four. In italics, what is deduced from the sense and from that order; the rest is given by texts of the time.

| Series | Sign and word |
|:---:|:---|
| Number with an angle above | 102 quando (when) · 103 *quanto* (how much, all that) · 135 servicio (service) · 148 su magestad (His Majesty) · 161 turco (Turk) · 182 vuestra alteza (Your Highness) · 183 vuestra excelencia (Your Excellency) |
| Two-digit number | 30 *Levante* (the Levant) · 43 mas (more) · 53 mucho (much) · 53: mucha (much (f.)) · 65 negocio (business) · 72 occasion (occasion) · 81 parte (part) · 83 pero (but) · 90 porque (because) |
| Two letters | `bi` agora (now) · `ci` *amigo* (friend, fond) · `cu` antes (before) · `co` año (year) · `Da` aqui (here) · `fi` assi (thus) · `he` Berveria (Barbary) · `lo` carta (letter) · `Ta` *christiano* (Christian) · `pe` como (like, as) · `xo` copia (copy) · `se` correo (courier) · `gi` cosa (thing) · `si` cosa (thing) · `va` dicha (the said (f.)) · `vu` dinero (money) · `Zo` *effecto* (effect, outcome) |
| Three letters | `flo` estado (state) · `glu` fin (end) · `bri` Francia (France) · `bru` fuerça (force) · `cro` galera (galley) · `dri` gente (people) · `fre` governador (governor) · `gro` *hasta* (until) · `pru` hombre (man) · `dru` particular (private person) (?) |
| Only in Guzmán de Silva: numbers | 31 libertad (liberty) · 36 luego (then) · 47 -mente (the ending -mente) · 73 officio (office) · 76 orden (order) · 82 paz (peace) · 86 *Polonia* (Poland) · 99 qual (which) · 200 *dozientos* (two hundred) · 109 republica (republic) · 112 resolucion (resolution) · 113 rey (king) · 114 reyna (queen) · 117 rey de Francia (King of France) · 119 Roma (Rome) · 126 secreto (secret) · 128 siempre (always) · 132 señores (lords) · 147 su santidad (His Holiness) · 153 tiempo (time) · 167 verdad (truth) |
| Only in Guzmán de Silva: letters | `ca` alla (over there) · `ce` alli (there) · `du` armada (fleet) · `fü` avisa(r) (warns) · `fu` aun (even, still) · `mo` católico (Catholic) · `Na` cavallos (horse, cavalry) · `su` christiandad (Christendom) · `Pa` consejo (council) · `Ra` Constantinopla (Constantinople) · `ya` duque (duke) · `Za` duque de Ferrara (Duke of Ferrara) · `zu` embaxador (ambassador) · `Bla` emperador (emperor) · `bre` francés (Frenchman) · `fro` grande (great) · `gre` guerra (war) · `Prä` hermana (sister) · `Pra` hermano (brother) · `pri` hombre (man) · `tru` Inglaterra (England) |

`53:` has two dots above. `gi` and `si` look like the same sign, written by two hands. The (?) at `dru` is there because the text of the time says “particulares”, while alphabetical order would call for something like “ginoveses” (Genoese).

**How certain it is.** Of the 460 signs in Zúñiga's letter, 377 (82%) have a value that was already in the key closed before reading it; 76 have one from the texts of the time looked at afterwards; and 7 are deduced, six of them words. That measures the key, not the mistakes made when looking at each sign.

<!-- /clave -->

## Recent changes and conclusions

*The latest is at the top. Earlier sections are kept below, as they were written.*

---

### The sign `vu` in three letters · 27 December 2026

![Four enlarged crops: a, a small raised "vu" on f. 259r; b, a normal-size "vu" on f. 324r; c, a struck-out and retouched sign on f. 566v; d, "zu" on the same f. 566v, with its tail going down](docs/img/formas_vu.jpg)

*a) f. 259r, line 6 (1572); b) f. 324r, line 14 (1573); c) f. 566v, line 3 (1573); d) "zu" on f. 566v, line 1. Images: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped, enlarged and combined.*

- **Cyphersolver asked:** in 1572 `vu` is "Corfu", and in 1573 it was read "dinero" (money). Is there a mark that separates two signs?
- **We saw no mark** (checked on the images). On f. 259r (a) the sign is smaller and raised; on f. 324r (b), normal size. These are different hands, which alone does not make two signs.
- **"Corfu" is sure and "dinero" is not.** On f. 259r the period decipherment gives it. On f. 324r, "dinero" comes only from the sense and the alphabetical order.
- **The one on f. 566v is unclear** (c). It is struck out and retouched, and its first stroke goes down with a tail, like the `zu` ("ambassador") on the same page (d). The secretary may have corrected a `zu` into a `vu`. The margin reads "…neros y presentes", which supports "dineros" (money), but it is not clean evidence for the sign.
- **Still open** (NOT VERIFIED): either the table changed `vu` between 1572 and 1573, or "dinero" is a misreading.

---

### The 1573 key reads a letter of 1572 · 27 December 2026

![Three lines of Guzmán de Silva's letter: cipher numbers and, above each line, the decipherment of the time: y no an faltado algunos que an pensa[do], a V. Ex.a ... sino el haver resentido, otra diligencia como eran obligados](docs/img/f259.jpg)

*Guzmán de Silva to Don John of Austria, Venice, 12 September 1572, f. 259r. Above each line of numbers, the decipherment of the time. Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped.*

**In one sentence:** the key also works in a letter written six months earlier, which was not used to build it.

- **Test 3, with a prediction saved before the signs were copied.** The closed key of test 1, unchanged, recovers 70 % of the letters of the decipherment of the time; 70 % was required. The enlarged key recovers 89 %. The best of 200 shuffled keys reaches 12 %.
- **The last two lines carry no decipherment** and are read with the key alone: "es menester llevar todas este`xs`, porque son naturales en las repúblicas" ("all these … must be taken, for they are natural in republics"). The sign `xs` occurs in no other letter, so that word is not read in full.
- **New values, inferred:** `vo` "diligencia", 106 "razón", and the numbers with two dots above (`14:` nu, `4:` de). Three signs look like nulls.
- **A new doubt:** in 1572 the sign `vu` is "Corfu", while in 1573 it seemed to be "dinero" (money). The table may have changed that sign between the two letters.

**What cannot be claimed.** That the test was fully blind. The decipherment of the time was in view while the signs were copied, and the copyist already knew the key.

---

### Guzmán de Silva's letters in full · 26 December 2026

![Above, the end of a line in Zúñiga's letter: su negocio y del dinero. Below it, a crossed-out line by Guzmán de Silva: de sacarle mas dineros y presentes. Further down, two pieces of the margin: de sacarle m, neros y presentes](docs/img/dinero.jpg)

*Above, f. 324r, line 14: "su negocio y del dinero" (his own business and of money). Below it, Guzmán de Silva's letter, f. 566v: "de sacarle mas dineros y presentes" (to get more money and gifts out of him), and two pieces of its margin: "de sacarle m[…]" and "[…]neros y presentes". Photos: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped and enlarged, with the values added.*

**In one sentence:** transcribed in full, the three letters confirm the key and "dinero" (money), and correct one sign in the table.

- **The key is the same.** Reading the 113 lines of cipher with the extended key gives 91% of the letters in the margin of the time. The closed key, with nothing added, gives 69%; the best of 200 shuffled keys, 12%.
- **Now confirmed:** `vu` "dinero", 2 as a and 15 as o. "Dinero" rests on a single passage, where the sign is retouched and crossed out.
- **Six words are still deduced:** "effecto", "christiano", "Levante", "amigo", "hasta" and "quanto". "Hasta" (until) gains support: it falls between "guerra" and "hermano".
- **Correction.** The table said that `Za` is "duque" (duke). It is "duque de Ferrara"; "duque" is `ya`. That sign does not occur in Zúñiga's letter, and its reading does not change.

**What cannot be claimed.** This is a comparison, not a blind test: the margin was in view during the transcription. Three signs in those letters (`yi`, `quo` and 108) have no full value, because the margin is cut off.

---

### The six missing signs · 26 December 2026

![Above, a line of Zúñiga's letter with the value of each sign: christianos, pareceme amigo de su negocio y del dinero. In the middle, a line by Guzmán de Silva: dexando los negocios. Below, the margin of that letter, with the same words](docs/img/negocio.jpg)

*Above, f. 324r, line 14: "…Christians. He seems to me fond of his own business and of money". In the middle, Guzmán de Silva's letter, f. 566v: "dexando los negocios" (leaving the business), crossed out on the paper. Below, its margin, cut off at the top: "[de]xando los negocios". The sign for "negocio" is the same. Photos: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped and enlarged, with the values added.*

**In one sentence:** three other letters in the same volume use the same key, and with them no sign is left without a value.

- **The letters** are from Guzmán de Silva to Don John of Austria, of 1573 (ff. 497, 504 and 566), and carry the decipherment of the time in the margin.
- **One of the six is confirmed:** `65`, "negocio" (business).
- **Three are very probable:** `Zo` "effecto" (outcome), `Ta` "christiano" (Christian) and `30` "Levante" (the Levant). **Two are probable:** `ci` "amigo" (friend, fond) and `vu` "dinero" (money). They are the words that the alphabetical order of the key and the sentence call for.
- **Two signs had been copied wrongly:** `Po` is `Zo` and `Ia` is `Ta`. The first transcription is kept.
- **The margin confirms** what had been deduced: "Vuestra Excelencia", "turco", "hombre", "pero", "cosa" and 5 as e.

**What cannot be claimed.** This is editing, not a test: the margins were seen first. Only scattered passages of those letters have been read. The sign for "amigo" looks like the one Guzmán uses for "cri", which makes no sense here.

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
| 3 | Does the closed key read Guzmán de Silva's letter of 1572 (f. 259)? | **Yes**: 0.70 of the letters of the decipherment of the time with the closed key (0.70 required), 0.89 with the enlarged key; the best shuffled key gives 0.12 |

The score in test 2 measures how closely the sequences of letters resemble the Spanish of *Don Quixote*: the closer to 0, the more Spanish. It is not computed as in the Gandía project and cannot be compared with the score there.

## What comes next

1. Review of the reading by an expert in palaeography or in the period.
2. A search for the six deduced words in other letters with this key.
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
| [`resultados/edicion_zuniga_v3.txt`](resultados/edicion_zuniga_v3.txt) | The edition, line by line (earlier: [first](resultados/edicion_zuniga.txt) and [second](resultados/edicion_zuniga_v2.txt)) |
| [`resultados/transcripcion_v2_zuniga.txt`](resultados/transcripcion_v2_zuniga.txt) | The signs of Zúñiga's letter ([first version](resultados/transcripcion_v1_zuniga.txt)) |
| [`resultados/transcripcion_v1_guzman.txt`](resultados/transcripcion_v1_guzman.txt) | The signs of Guzmán de Silva's three letters |
| [`resultados/margen_guzman.txt`](resultados/margen_guzman.txt) | The decipherment of the time in their margins |
| [`resultados/transcripcion_v2_padilla.txt`](resultados/transcripcion_v2_padilla.txt) | The signs of Padilla's letter |
| [`resultados/f562_transcripcion_epoca_estudio.txt`](resultados/f562_transcripcion_epoca_estudio.txt), [`reserva`](resultados/f562_transcripcion_epoca_reserva.txt) | Transcription of the clear text of the time |
| [`analisis/tabla_roma_1573.py`](analisis/tabla_roma_1573.py) | The closed key used in the tests |
| [`analisis/tabla_roma_1573_v4.py`](analisis/tabla_roma_1573_v4.py) | What was added afterwards (on top of [v2](analisis/tabla_roma_1573_v2.py) and [v3](analisis/tabla_roma_1573_v3.py)) |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photos: URL, date, licence and SHA-256 |

## How to reproduce it

Python 3.11 is needed; for the figures, also Pillow and PyMuPDF. The photos and *Don Quixote* are not included: download them following [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/prueba_reserva.py . comprobar
python3 -I analisis/prueba_zuniga.py .
python3 -I analisis/leer.py . zuniga
python3 -I analisis/cotejar.py .
python3 -I analisis/orden_alfabetico_v2.py .
python3 -I analisis/cotejar_guzman.py .
```

The first command compares hashes; the second and third repeat the tests and write their results again (the third needs *Don Quixote*); the fourth gives the letter syllable by syllable with the closed key; the fifth checks the edition against the extended key; the sixth checks the alphabetical order of the words; the seventh compares Guzmán de Silva's letters with their margins. The transcription was made by a model looking at the images, so a script cannot repeat it.

## Credits

- Photographs: Biblioteca Nacional de España, *Documentos relativos a don Juan de Austria*, Mss/783, images 276, 435, 436, 442, 443, 491 to 494, 497 and 498 ([record](https://bnedigital.bne.es/bd/es/card?id=96dbbaf0-f5b9-43f1-aaf8-6f1d35c6fdc2)), CC BY 4.0.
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
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
