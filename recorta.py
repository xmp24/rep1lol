# v4: recorte sobre lin.json de la v3 (mismos índices de voz)
import json
G=json.load(open('copia3/lin.json'));L=G['L'];C=json.load(open('voz/cortes.json'))
fuera={20, 10, 32,34,197,46,198, 199,67,71,72,73,74,75,76,77, 92,93,94,95,96,97, 116,117,118,119,120, 139,145,146,202,147,148, 167,182}
for s in G['S']:s['l']=[i for i in s['l'] if i not in fuera]
def fx(i,*a):L[i]['fx']=[f for f in L[i]['fx'] if f[0]=='*']+list(a)
fx(28,'etapa:0:5.4');fx(33,'vacia:.3','pack:p2','etapa:0:3.0:.5');fx(39,'etapa:1:5.2');fx(63,'titulo:EUROPA:30.6','etapa:0:4.6:3.0');fx(68,'vacia:.5','pack:e2','etapa:0:7.6:.9')
fx(87,'etapa:0:8.4:.5');fx(98,'vacia:.1');fx(99,'pack:s_moon','llena:0:171:6.3');fx(121,'pack:s_mercury','llena:0:189:6.6:.4')
fx(138,'titulo:TITAN:83.3','etapa:0:4.2:1.6');fx(140,'etapa:1:4.0');fx(142,'esp','etapa:2:4.4');fx(165,'todos:5.2:.3');fx(180,'llena:0:189:6.6:.1');fx(179,'lleno','vacia:1.5','pack:s_mars','num:0/195:ONE_LAST_TRY:2.7');fx(126,'vacia:.3','pack:y3','llena:0:10:5.9:.9')
# frases recortadas (mismo audio, otro punto de corte)
L[98].update(en='Now, smallest to biggest!',es='Y ahora, ¡de pequeño a grande!');L[115].update(en='World four: Mercury. Almost twice the Moon.',es='Mundo cuatro: Mercurio. Casi el doble que la Luna.')
C['en']['98']=dict(v0=2.40,v1=3.995);C['es']['98']=dict(v0=1.66,v1=3.41);C['en']['115']=dict(v0=.07,v1=3.29);C['es']['115']=dict(v0=.07,v1=3.16)
json.dump(G,open('lin.json','w'),ensure_ascii=False);json.dump(C,open('voz/cortes4.json','w'))
