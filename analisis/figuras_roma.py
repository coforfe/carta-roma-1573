"""Figuras de la página, a partir de las fotos de la BNE. Uso: python3 -I analisis/figuras_roma.py ."""
import sys, io, pathlib, pymupdf
from PIL import Image, ImageDraw, ImageFont
R=pathlib.Path(sys.argv[1]); out=R/'docs/img'; out.mkdir(parents=True,exist_ok=True)
F=lambda t: ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia Bold.ttf',t)
def pagina(n):
    d=pymupdf.open(R/f'datos/raw/bne_mss783_img{n}.pdf'); return Image.open(io.BytesIO(d.extract_image(d[0].get_images()[0][0])['image'])).convert('RGB')
def recta(n,x0,x1,k): c=pagina(n); c=c.crop((x0,0,x1,c.height)); return c.transform(c.size,Image.AFFINE,(1,0,0,k,1,0),Image.BICUBIC)   # endereza los renglones
def linea(c,caja,valores,k=2):
    c=c.crop(caja); c=c.resize((c.width*k,c.height*k),Image.LANCZOS); S=Image.new('RGB',(c.width,c.height+56),'white'); S.paste(c,(0,0)); d=ImageDraw.Draw(S)
    for x,v in valores: d.text(((x-caja[0])*k,c.height+26),v,fill=(190,20,20),font=F(30),anchor='mm')
    return S
def junta(nombre,*fs):
    W=max(f.width for f in fs); S=Image.new('RGB',(W,sum(f.height for f in fs)+12*(len(fs)-1)),'white'); y=0
    for f in fs: S.paste(f,(0,y)); y+=f.height+12
    S.save(out/nombre,quality=88); print(nombre,S.size)
v=[(125,'ra'),(285,'que'),(435,'se'),(535,'a'),(680,'ne'),(815,'ce'),(945,'sa'),(1095,'ri'),(1215,'o'),(1330,'ha'),(1480,'ze'),(1625,'r'),(1760,'se'),(1950,'ta'),(2160,'l'),(2255,'de')]
z=recta(276,1500,2994,-0.07); q=recta(493,1690,3114,-0.040).crop((0,1258,1424,1332))
junta('necesario.jpg',linea(pagina(492),(400,880,1560,950),[(400+x/2,t) for x,t in v]),q.crop((560,0,1400,74)).resize((1680,148),Image.LANCZOS))
X=lambda x: 100+x/1.45
junta('nombres.jpg',linea(z,(570,672,1330,752),[(X(x),t) for x,t in [(718,'e'),(760,'s'),(828,'ta'),(920,'va'),(1025,'aqui'),(1105,'fra'),(1150,'y'),(1235,'ju'),(1290,'a'),(1340,'n'),(1430,'va'),(1545,'re'),(1625,'li'),(1720,'quando')]]),
      linea(z,(880,1510,1400,1590),[(X(x),t) for x,t in [(1180,'y'),(1240,'u'),(1300,'n'),(1385,'fra'),(1440,'n'),(1500,'ci'),(1560,'s'),(1625,'co'),(1690,'a'),(1745,'ci'),(1830,'da')]]))
a=z.crop((0,90,1470,2230)); d=ImageDraw.Draw(a); d.rectangle((560,585,1340,660),outline=(200,20,20),width=4); a.save(out/'carta_zuniga.jpg',quality=82); print(a.size)
# «negocio»: línea 14 de Zúñiga; línea 2 del f. 566v de Guzmán (tachada en el papel) y su margen, cortado por arriba
g=pagina(498); m=g.crop((1310,42,1594,100)); m=m.resize((1420,290),Image.LANCZOS)
junta('negocio.jpg',linea(z,(120,1532,920,1602),[(120+x/2,t) for x,t in [(150,'christiano'),(262,'s'),(425,'pa'),(565,'re'),(670,'ce'),(780,'me'),(885,'amigo'),(972,'de'),(1065,'su'),(1180,'negocio'),(1268,'y'),(1350,'de'),(1412,'l'),(1515,'dinero')]]),
      linea(g,(420,212,790,256),[(420+x/4,t) for x,t in [(100,'de'),(290,'xa'),(440,'n'),(615,'do'),(840,'lo'),(1035,'s'),(1230,'negocio'),(1385,'s')]],4),m)
# «dinero»: Zúñiga, línea 14; Guzmán, f. 566v, línea 3, y los dos trozos de su margen
m1=g.crop((1475,72,1592,122)).resize((585,250),Image.LANCZOS); m2=g.crop((190,112,560,160)).resize((1110,144),Image.LANCZOS)
junta('dinero.jpg',linea(z,(640,1532,925,1602),[(652,'su'),(710,'negocio'),(754,'y'),(795,'de'),(826,'l'),(878,'dinero')]),
      linea(g,(825,272,1500,332),[(843,'de'),(893,'sa'),(952,'ca'),(990,'r'),(1036,'le'),(1100,'mas'),(1154,'dinero'),(1204,'s'),(1243,'y'),(1270,'pre'),(1315,'se'),(1370,'n'),(1425,'te'),(1475,'s')]),m1,m2)
