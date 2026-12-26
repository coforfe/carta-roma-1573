"""Escribe en los dos README la tabla de la clave y el texto de la lectura, entre sus marcas <!-- … -->. Uso: python3 -I analisis/clave_en_readme.py .
Los signos de las tablas salen de las transcripciones y sus valores de tabla_roma_1573_v4.py: no se corrigen a mano."""
import sys,re,unicodedata
from pathlib import Path
from collections import Counter
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
import prueba_reserva as P, tabla_roma_1573_v4 as T, tabla_roma_1573 as S
A=Counter(s for _,ts in P.signos('transcripcion_v2_padilla.txt') for s in ts); Z=Counter(s for _,ts in P.signos('transcripcion_v2_zuniga.txt') for s in ts); N=A+Z
PROPIOS=set(S.PALABRAS)|set(S.VOCALES)|set(T.COMPROBADO)|set(T.INFERIDO)|set(T.SIN_LEER)
def celda(v): return ' '.join(f'`{s}`' for s in sorted((s for s in N if s not in PROPIOS and not s.endswith('*') and T.valor(s)==v),key=lambda s:(-N[s],s))) or '·'
def tabla(cons,cab):
    o=[cab,'|'+':---:|'*7]
    for c in cons:
        f=[celda(c+v) if not(c=='qu' and v=='u') else '·' for v in 'aeiou']+[celda(c)]
        if any(x!='·' for x in f): o.append(f'| **{c}** | '+' | '.join(f)+' |')
    return '\n'.join(o)
SIMPLE='b c ch d f g h j l m n p qu r s t v x y z'.split(); DOBLE='bl br cr dr fr pl pr tr'.split()
EN={'duquedeferrara':'Duke of Ferrara','frances':'Frenchman','consejo':'council','cavallos':'horse, cavalry','orden':'order','mente':'the ending -mente','paz':'peace','qual':'which','resolucion':'resolution','rey':'king','reyna':'queen','reydefrancia':'King of France','roma':'Rome',
 'secreto':'secret','siempre':'always','señores':'lords','susantidad':'His Holiness','tiempo':'time','verdad':'truth','hermano':'brother','hermana':'sister','inglaterra':'England','guerra':'war','grande':'great','armada':'fleet','aun':'even, still','avisa':'warns','catolico':'Catholic','polonia':'Poland','dozientos':'two hundred',
 'amigo':'friend, fond','christiano':'Christian','dinero':'money','effecto':'effect, outcome','levante':'the Levant','negocio':'business',
 'libertad':'liberty','luego':'then','officio':'office','alla':'over there','alli':'there','constantinopla':'Constantinople','christiandad':'Christendom','duque':'duke','embaxador':'ambassador','emperador':'emperor','republica':'republic',
 'agora':'now','antes':'before','aqui':'here','assi':'thus','año':'year','berveria':'Barbary','carta':'letter','como':'like, as','copia':'copy','correo':'courier','cosa':'thing','dicha':'the said (f.)','estado':'state','fin':'end','francia':'France','fuerça':'force',
 'galera':'galley','gente':'people','governador':'governor','hasta':'until','hombre':'man','mas':'more','mucho':'much','mucha':'much (f.)','occasion':'occasion','parte':'part','particular':'private person','pero':'but','porque':'because','quando':'when','quanto':'how much, all that',
 'servicio':'service','sumagestad':'His Majesty','turco':'Turk','vuestraalteza':'Your Highness','vuestraexcelencia':'Your Excellency'}
VIS={'sumagestad':'su magestad','vuestraalteza':'vuestra alteza','vuestraexcelencia':'vuestra excelencia','berveria':'Berveria','francia':'Francia','levante':'Levante','constantinopla':'Constantinopla','duquedeferrara':'duque de Ferrara','reydefrancia':'rey de Francia','roma':'Roma','susantidad':'su santidad','inglaterra':'Inglaterra','polonia':'Polonia','dozientos':'dozientos','frances':'francés','mente':'-mente','avisa':'avisa(r)','catolico':'católico'}
def pal(s,lang):
    v=T.valor(s); w=VIS.get(v,v); w=f'*{w}*' if s in T.INFERIDO or s in T.DEDUCIDO_GUZMAN else w; n={'go':'90'}.get(s,s).lstrip('^')
    return (n if n[0].isdigit() else f'`{n}`')+f' {w}'+(f' ({EN[v]})' if lang=='en' else '')+(' (?)' if s=='dru' else '')
clave=lambda s:unicodedata.normalize('NFD',T.valor(s)).replace('v','u').replace('ç','c')
num=lambda s:90 if s=='go' else int(re.search(r'\d+',s)[0])
G1=sorted((s for s in {**T.GUZMAN,**T.DEDUCIDO_GUZMAN} if re.search(r'\d',s)),key=lambda s:(s[0]=='^',num(s))); G2=[s for s in T.GUZMAN if s not in G1]; G2.sort(key=clave)
W=[s for s in N if s in PROPIOS and s not in T.SIN_LEER and len(T.valor(s))>1]
TRES=sorted((s for s in W if s[0]=='^'),key=num); DOS=sorted((s for s in W if s[0].isdigit() or s=='go'),key=lambda s:(num(s),s)); LET=[s for s in W if s not in TRES+DOS]
CR=sorted((s for s in LET if len(s)==3),key=clave); CV=sorted((s for s in LET if len(s)==2),key=clave)
for ser in (TRES,[s for s in DOS if s!='53:']): v=[clave(s) for s in ser]; assert v==sorted(v),v   # el orden alfabético que se afirma en la página
nt=sum(Z.values()); sel=sum(n for s,n in Z.items() if '¿' not in S.valor(s)); no=sum(n for s,n in Z.items() if '¿' in T.valor(s)); inf=sum(n for s,n in Z.items() if s in T.INFERIDO or s=='P-'); con=nt-sel-inf; assert (nt,sel,inf,no)==(460,377,7,0),(nt,sel,inf,no); print(nt,sel,con,inf)
def bloque(lang):
    e=lang=='es'; t=lambda a,b:a if e else b
    cab=lambda x:f"| {t('Valor','Value')} | a | e | i | o | u | {x} |"
    lis=lambda L:' · '.join(pal(s,lang) for s in L)
    return f'''## {t("La clave y el sistema de cifrado","The key and the cipher system")}

{t("**Qué sistema es.** Una cifra **silábica regular con nomenclátor**, manual, de las que usaban los ministros de Felipe II. Casi todos los signos son una sílaba o una letra. El *nomenclátor* es la lista de palabras con signo propio.","**What system it is.** A **regular syllabic cipher with a nomenclator**, done by hand, of the kind used by Philip II's ministers. Almost every sign is a syllable or a letter. The *nomenclator* is the list of words with a sign of their own.")}

{t("**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita: está **reconstruida** comparando la carta que Sancho de Padilla escribió a don Juan desde Génova el 7 de noviembre de 1573 con su texto en claro de la época. La completan tres cartas de Guzmán de Silva, también de 1573, que usan la misma clave y llevan el descifrado al margen. Es distinta de las de 1575 ([París](https://github.com/coforfe/carta-paris-1575) y [Gandía](https://github.com/coforfe/carta-gandia-1575)).","**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down: it was **reconstructed** by comparing the letter Sancho de Padilla wrote to Don John from Genoa on 7 November 1573 with its clear text of the time. Three letters from Guzmán de Silva, also of 1573, complete it: they use the same key and carry the decipherment in the margin. It is not one of the keys of 1575 ([Paris](https://github.com/coforfe/carta-paris-1575) and [Gandía](https://github.com/coforfe/carta-gandia-1575)).")}

![{t("Arriba, una línea en cifra de la carta de Padilla con el valor de cada signo debajo: -ra que sea necesario hazerse tal de-. Abajo, las mismas palabras en el texto en claro de la época","Above, a line of cipher from Padilla's letter with the value of each sign below: -ra que sea necesario hazerse tal de-. Below, the same words in the clear text of the time")}](docs/img/necesario.jpg)

*{t("Carta de Padilla, f. 560v, línea 10, y debajo el texto en claro de la época (f. 562r): «[ma]nera que sea nescess(ari)o hazerse tal demos[tracion]». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortada y con los valores añadidos.","Padilla's letter, f. 560v, line 10, and below it the clear text of the time (f. 562r): “[ma]nera que sea nescess(ari)o hazerse tal demos[tracion]” (that such a show should be necessary). In red, the value of each sign. Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped, with the values added.")}*

**{t("1. La regla: el signo da la consonante y la marca da la vocal.","1. The rule: the sign gives the consonant and the mark gives the vowel.")}** {t("Los números de las consonantes siguen el orden alfabético: 12 l, 13 m, 14 n, 17 p, 18 qu, 19 r, 20 s, 21 t, 22 v.","The numbers of the consonants follow alphabetical order: 12 l, 13 m, 14 n, 17 p, 18 qu, 19 r, 20 s, 21 t, 22 v.")}

| {t("Marca","Mark")} | {t("Se escribe aquí","Written here as")} | {t("Añade","Adds")} | {t("Ejemplo","Example")} |
|:---:|:---:|:---:|:---:|
| {t("Cola larga, como una p o una e","Long tail, like a p or an e")} | `s` | a | `21s` = ta |
| {t("Cruz detrás","Cross after")} | `+` | e | `21+` = te |
| {t("Palito detrás","Small upright after")} | `-` | i | `21-` = ti |
| {t("Cola en forma de b o de 6","Tail like a b or a 6")} | `b` | o | `21b` = to |
| {t("Rasgo inclinado encima","Slanting stroke above")} | `'` | u | `21'` = tu |
| {t("Sin marca","No mark")} | | {t("nada","nothing")} | `14` = n |
| {t("Rasgo encima y otra marca","Stroke above and another mark")} | `+'` | {t("u y esa vocal","u and that vowel")} | `17+'` = pue |
| {t("Cruz encima","Cross above")} | `*` | {t("anula el signo","cancels the sign")} | `9*` = {t("nada","nothing")} |

**{t("2. Consonante y vocal.","2. Consonant and vowel.")}** {t("Solo se ponen los signos vistos en las dos cartas; «·» quiere decir que no ha salido.","Only signs seen in the two letters are shown; “·” means it has not turned up.")}

{tabla(SIMPLE,cab(t("sola","alone")))}

{t("`Ø` es una o con un punto dentro. `g` es un 9 cerrado como un 8, distinto del `9` de la h.","`Ø` is an o with a dot inside. `g` is a 9 closed like an 8, different from the `9` used for h.")}

**{t("3. Grupos con r y con l.","3. Groups with r and l.")}** {t("Aquí el signo es una letra. El valor de `P-` es inferido.","Here the sign is a letter. The value of `P-` is inferred.")}

{tabla(DOBLE,cab(t("solo","alone")))}

**{t("4. Vocales sueltas.","4. Vowels on their own.")}** {t("Hay dos números para a, e, o. Padilla usa siempre el primero y Zúñiga siempre el segundo. El margen de Guzmán de Silva confirma los tres segundos:","There are two numbers for a, e, o. Padilla always uses the first and Zúñiga always the second. Guzmán de Silva's margin confirms all three of the latter:")} `3` `2` = a · `6` `5` = e · `16` `15` = o · `22` = u. {t("La y es `g`; una `L` suelta vale a en Padilla.","The letter y is `g`; a lone `L` is a in Padilla.")}

**{t("5. Palabras con signo propio.","5. Words with a sign of their own.")}** {t("Van por orden alfabético: las numeradas, por su número, y las de dos letras, por la consonante y la vocal del signo. Entre las que confirman los textos de la época no hay excepciones en las de dos letras ni en las de dos cifras; en las demás hay cuatro. En cursiva, lo deducido por el sentido y por ese orden; lo demás lo dan los textos de la época.","They run in Spanish alphabetical order: the numbered ones by their number, the two-letter ones by the consonant and vowel of the sign. Among those confirmed by texts of the time there are no exceptions in the two-letter or two-digit ones; in the rest there are four. In italics, what is deduced from the sense and from that order; the rest is given by texts of the time.")}

| {t("Serie","Series")} | {t("Signo y palabra","Sign and word")} |
|:---:|:---|
| {t("Número con ángulo encima","Number with an angle above")} | {lis(TRES)} |
| {t("Número de dos cifras","Two-digit number")} | {lis(DOS)} |
| {t("Dos letras","Two letters")} | {lis(CV)} |
| {t("Tres letras","Three letters")} | {lis(CR)} |
| {t("Solo en Guzmán de Silva: números","Only in Guzmán de Silva: numbers")} | {lis(G1)} |
| {t("Solo en Guzmán de Silva: letras","Only in Guzmán de Silva: letters")} | {lis(G2)} |

{t("`53:` lleva dos puntos encima. `gi` y `si` parecen el mismo signo, escrito por dos manos. El (?) de `dru` es porque el texto de la época dice «particulares», pero el orden alfabético pediría algo como «ginoveses».","`53:` has two dots above. `gi` and `si` look like the same sign, written by two hands. The (?) at `dru` is there because the text of the time says “particulares”, while alphabetical order would call for something like “ginoveses” (Genoese).")}

{t(f"**Cuánta seguridad hay.** De los {nt} signos de la carta de Zúñiga, {sel} (82 %) tienen un valor que ya estaba en la clave cerrada antes de leerla; {con} lo tienen por los textos de la época mirados después; y {inf} son deducidos, seis de ellos palabras. Eso mide la clave, no los errores al mirar cada signo.",f"**How certain it is.** Of the {nt} signs in Zúñiga's letter, {sel} (82%) have a value that was already in the key closed before reading it; {con} have one from the texts of the time looked at afterwards; and {inf} are deduced, six of them words. That measures the key, not the mistakes made when looking at each sign.")}
'''
def sec(f,a): t=(R/f).read_text(encoding='utf8').split(a+'\n')[1].split('\n## ')[0]; return [re.sub(r' \([a-e]\)','',' '.join(x.split())) for x in t.split('\n\n') if x.strip() and not x.strip().startswith('- ')]
def texto(lang):
    a=sec('lectura_carta_roma_1573.md','## Texto'); b=sec('lectura_carta_roma_1573.en.md','## In English'); h=[x for x in sec('lectura_carta_roma_1573.en.md','## Text') if x.startswith('**')]
    c='Most Serene Lord: For eight days '; assert b[0].startswith(c); b=[c.strip(),b[0][len(c):]]+b[1:]; f=[]; h=iter(h); b=iter(b)
    for x in a: f.append(f'| {x} | {next(h) if x.startswith("**") else next(b)} |')
    assert next(h,None) is None and next(b,None) is None
    return '| '+('Español | Inglés' if lang=='es' else 'Spanish | English')+' |\n|:---|:---|\n'+'\n'.join(f)
if __name__=='__main__':
    for lang,f in (('es','README.es.md'),('en','README.md')):
        p=R/f; t=p.read_text(encoding='utf8')
        for m,c in (('clave',bloque(lang)),('texto',texto(lang)+'\n')):
            a,b=f'<!-- {m} -->',f'<!-- /{m} -->'; assert t.count(a)==t.count(b)==1; t=t[:t.index(a)+len(a)]+'\n'+c+'\n'+t[t.index(b):]
        p.write_text(t,encoding='utf8'); print(f,'clave y texto escritos')
