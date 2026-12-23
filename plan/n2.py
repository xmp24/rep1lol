# n2.py: N2 (inmigrantes) para los otros 11 países. Datos y fuentes: data/n2/fuentes/*.md. python3 n2.py [claves] -> guion, ficha, banderas y texto Fish
import json,sys,math
sys.path.insert(0,'/home/claude/pN/plan');from n1_base import R,W,VEN,NAR
A_,N_,Q_,T_,C_,H_='surprised, conversational','conversational, natural','puzzled, conversational','quiet, a bit sad','curious, conversational','amused, conversational'
NE=dict(de='Germany',sa='Saudi Arabia',gb='United Kingdom',fr='France',es='Spain',ca='Canada',ae='United Arab Emirates',au='Australia',it='Italy',nl='Netherlands',ch='Switzerland')
CAJA=dict(de=[5.9,15,47.3,55],sa=[34.6,55.6,16.4,32.1],gb=[-8,1.8,50,58.7],fr=[-4.8,8.2,42.4,51.1],es=[-9.3,3.3,36,43.8],ca=[-141,-52.6,42,70],ae=[51.5,56.4,22.6,26.1],au=[113.3,153.6,-39,-10.7],it=[6.6,18.5,36.7,47.1],nl=[3.4,7.2,50.8,53.5],ch=[6,10.5,45.8,47.8])
CASA=dict(de=[10.4,51],sa=[45,24],gb=[-1.6,53],fr=[2.5,46.8],es=[-3.7,40.2],ca=[-100,56],ae=[54.2,23.9],au=[134,-25],it=[12.2,43],nl=[5.5,52.2],ch=[8.2,46.8]);ZO=dict(de=.5,gb=.45,it=.5,nl=.55,ca=.56)
P=dict(pl=[19.4,52],tr=[35,39],ua=[31.5,49],ru=[44,56],ye=[47.5,15.6],bd=[90.3,24],pk=[69,30],ro=[25,45.9],dz=[2.8,31],ma=[-6.5,31.8],pt=[-8.2,39.6],co=[-73,4],ve=[-65.5,8.5],ec=[-78.5,-1.5],gb=[-1.5,53],cn=[105,35],ph=[122.5,12],eg=[30,27],nz=[173,-41.5],al=[20,41],sr=[-56,4],de=[10.4,51],it=[12.4,42.8],fr=[2.5,46.8]);P['in']=[78.5,21.5]
NM=dict(pl='POLAND',tr='TURKEY',ua='UKRAINE',ru='RUSSIA',ye='YEMEN',bd='BANGLADESH',pk='PAKISTAN',ro='ROMANIA',dz='ALGERIA',ma='MOROCCO',pt='PORTUGAL',co='COLOMBIA',ve='VENEZUELA',ec='ECUADOR',gb='THE UK',cn='CHINA',ph='PHILIPPINES',eg='EGYPT',nz='NEW ZEALAND',al='ALBANIA',sr='SURINAME',de='GERMANY',it='ITALY',fr='FRANCE');NM['in']='INDIA'
GOR=dict(hospital='medico',resto='chef',campo='paja',obra='casco',lab='lab',almacen='gorra',fabrica='casco',casa='panuelo',tienda='gorra',camion='gorra',oficina='corbata',escuela='birrete',mina='casco')
LT="of immigrants here 10+ years are citizens"
# sect: (frase del anfitrión|None, edificio, frase, palabra en que se van, [n,N], cifra, pie)
D={}
D['de']=dict(nom='GERMANY',art='Germany',v='ie',l1='Moment... why is everyone packing?',tot=('Seventeen million people here were born abroad.','16.8 million','people in Germany, born abroad (UN, 2024)'),uno=("That's one in five!",'1 in 5',5,[3]),
 via=('Nearly two million to Poland. One and a half to Turkey.',5,[('pl','1.9M'),('tr','1.5M'),('ua','1.4M'),('ru','1.1M')],1.5),flujo='pl tr ua ru ro kz sy it af bg',
 sect=[("Fine. I'll go see my doctor.",'hospital','One in five doctors just left.',4,[1,5],'22%','of doctors were born abroad (2021)'),('Then... dinner?','resto','Forty-four percent of hospitality staff.',1,[4,9],'44%','of hospitality staff: foreign nationals (2025)'),(None,'almacen','Half of all temp workers.',2,[1,2],'51%','of temp workers: foreign nationals (2025)'),(None,'camion','Almost three in ten in transport.',3,[2,7],'29%','in transport & storage: foreign nationals (2025)'),(None,'campo','And more than one in four on the farms.',5,[3,11],'28%','of farm workers: foreign nationals (2025)')],
 calma='It is quiet. Too quiet.',giro=('Plot twist: over half of the long-timers are citizens!','55%',LT+' (2020)'),susto='Wait, citizens?!')
D['sa']=dict(nom='SAUDI ARABIA',art='Saudi Arabia',v='za',nota='Counted here: foreign citizens',l1='Hey... why did the whole city stop?',tot=('Almost fourteen million people here are foreign citizens.','13.7 million','foreign citizens in Saudi Arabia (UN, 2024)'),uno=("That's two in five!",'2 in 5',5,[1,3]),
 via=('Two million to Yemen. Even more to Bangladesh.',4,[('ye','2.0M'),('bd','2.4M'),('in','2.0M'),('pk','1.9M')],1.5),flujo='bd ye in pk eg sd ph sy np jo',
 sect=[("Okay. Let's finish that tower.",'obra','Almost nine in ten builders just left.',5,[7,8],'88%','of registered builders: non-Saudi (2025)'),('Fine. Lunch?','resto','Four in five restaurant workers.',3,[4,5],'81%','in hotels & restaurants: non-Saudi (2025)'),(None,'campo','Nine in ten farm workers.',2,[9,10],'92%','of registered farm workers: non-Saudi (2025)'),(None,'tienda','More than three in four shop workers.',4,[7,9],'78%','in shops & trade: non-Saudi (2025)'),(None,'hospital','And almost half of health workers.',2,[1,2],'48%','of registered health staff: non-Saudi (2025)')],
 calma='I can hear the sand.',giro=('Plot twist: at work, they outnumber you three to one!','10.2M vs 3M','registered workers: non-Saudi vs Saudi (2025)'),susto='Wait, three to one?!')
D['gb']=dict(nom='THE UK',art='the UK',v='gb',l1="Hang on. Where's everyone off to?",tot=('Nearly twelve million people here were born abroad.','11.8 million','people in the UK, born abroad (UN, 2024)'),uno=("That's one in six!",'1 in 6',6,[4]),
 via=('Nine hundred thousand to Poland. A million to India.',5,[('pl','0.9M'),('ro','0.7M'),('in','1.0M'),('pk','0.7M')],1.4),flujo='in pl ro pk ie it ng bd de za',
 sect=[("Right. I'll ring my doctor.",'hospital','Two in five doctors just left.',4,[2,5],'41%','of UK doctors were born abroad (2021)'),('A sandwich, then?','fabrica','Two in five food factory workers.',2,[2,5],'40%','of food factory staff (England & Wales, 2021)'),(None,'almacen','Three in five packers.',2,[3,5],'61%','of packers & bottlers (England & Wales, 2021)'),(None,'casa','One in four care workers.',2,[1,4],'25%','of care workers (England & Wales, 2021)'),(None,'lab','And three in ten researchers.',3,[3,10],'31%','in scientific research (England & Wales, 2021)')],
 calma='Well. The queue is very short now.',giro=('Plot twist: most of the long-timers are citizens!','59%',LT+' (2020)'),susto='Hold on, citizens?!')
D['fr']=dict(nom='FRANCE',art='France',v='us',nota='Immigrant = foreigner at birth, born abroad',l1='Excuse me... where is everybody going?',tot=('Eight million people here are immigrants.','8 million','immigrants in France (INSEE, 2025)'),uno=("That's one in nine!",'1 in 9',9,[5]),
 via=('Almost a million to Algeria. Nine hundred thousand to Morocco.',5,[('dz','0.95M'),('pt','0.6M'),('ma','0.9M')],1.2),flujo='dz ma pt tn it tr es sn ci km',
 sect=[('I need a doctor. Gently.','hospital','Almost one in five doctors just left.',5,[2,11],'18%','of doctors were born abroad (2021)'),('A little lunch?','resto','More than one in five cooks.',4,[2,9],'22%','of cooks are immigrants (2017)'),(None,'obra','One in four builders.',2,[1,4],'25-27%','of structural builders (2017)'),(None,'oficina','More than one in four security guards.',4,[2,7],'28%','of security guards (2017)'),(None,'casa','And almost two in five household workers.',4,[2,5],'39%','of household workers (2017)')],
 calma='Even the cafés are silent.',giro=('Plot twist: one in three are already French citizens!','2.6 million','of them are already French citizens (2025)'),susto='Wait, citizens?!')
D['es']=dict(nom='SPAIN',art='Spain',v='ie',l1="Wait! It's not even dinner time!",tot=('Almost nine million people here were born abroad.','8.9 million','people in Spain, born abroad (UN, 2024)'),uno=('Nearly one in five!','1 in 5',5,[3]),
 via=('A million to Morocco. Eight hundred thousand to Colombia.',4,[('ma','1.1M'),('co','0.8M'),('ve','0.6M'),('ec','0.4M')],1.5),flujo='ma co ve ro ec ar pe hn ua gb',
 sect=[('My back hurts. Doctor?','hospital','One in six doctors just left.',4,[1,6],'17%','of doctors were born abroad (2021)'),('Fine. Tapas?','resto','Almost half of bar and hotel staff.',1,[4,9],'45%','of hospitality staff: born abroad (2024)'),(None,'obra','Almost one in three builders.',3,[1,3],'32%','of builders: born abroad (2024)'),(None,'campo','Three in ten farm workers.',2,[3,10],'31%','of farm workers: born abroad (2024)'),(None,'casa','And seven in ten home helpers.',3,[7,10],'71%','of domestic workers: born abroad (2024)')],
 calma='Even the plaza is empty.',giro=('Plot twist: almost three million are already citizens!','2.8 million','of them are already Spanish citizens (2024)'),susto='Wait, citizens?!')
D['it']=dict(nom='ITALY',art='Italy',v='us',l1='Hey! Nobody finished their coffee!',tot=('Six and a half million people here were born abroad.','6.6 million','people in Italy, born abroad (UN, 2024)'),uno=("That's one in nine!",'1 in 9',9,[5]),
 via=('Half a million to Albania. Almost a million to Romania.',5,[('al','0.5M'),('ro','0.9M'),('ua','0.4M'),('ma','0.5M')],1.5),flujo='ro al ma ua cn md in bd pk eg',
 sect=[('Okay. Who helps at home today?','casa','Seven in ten home helpers just left.',5,[7,10],'≈70%','of domestic work contracts: foreign nationals (2025)'),('Fine. Lunch out?','resto','One in five hotel and restaurant workers.',2,[1,5],'19%','in hotels & restaurants: foreign nationals (2025)'),(None,'campo','One in five farm workers.',2,[2,9],'22%','of farm workers: foreign nationals (2025)'),(None,'obra','And almost one in five builders.',4,[2,11],'18%','of builders: foreign nationals (2025)')],
 calma="Too quiet. I don't like it.",giro=('Plot twist: a third of the long-timers are citizens!','33%',LT+' (2020)'),susto='Wait, citizens?!')
D['nl']=dict(nom='THE NETHERLANDS',art='the Netherlands',v='za',l1='Hey! Your bikes are still here!',tot=('Three million people here were born abroad.','3 million','people in the Netherlands, born abroad (UN, 2024)'),uno=("That's one in six!",'1 in 6',6,[4]),
 via=('Two hundred thousand to Poland. The same to Turkey.',5,[('pl','0.2M'),('tr','0.2M'),('ma','0.2M'),('sr','0.2M')],1.5),flujo='tr pl sr ma sy de ua id cn in',
 sect=[('Okay. I need a doctor.','hospital','One in six doctors just left.',4,[1,6],'16%','of doctors were born abroad (2021)'),('And my parcel?','almacen','Half of all temp workers.',2,[1,2],'52%','of temp agency workers: born abroad (2024)'),(None,'fabrica','One in seven factory workers.',2,[1,7],'14%','of factory workers: born abroad (2022)'),(None,'tienda','And one in ten shop workers.',3,[1,10],'10%','in shops & trade: born abroad (2022)')],
 calma='Even the bike lanes are empty.',giro=('Plot twist: three in four long-timers are citizens!','75%',LT+' (2020)'),susto='Wait, citizens?!')
D['ch']=dict(nom='SWITZERLAND',art='Switzerland',v='ie',l1='Excuse me. This exit was not scheduled.',tot=('Almost three million people here were born abroad.','2.8 million','people in Switzerland, born abroad (UN, 2024)'),uno=("That's three in ten!",'3 in 10',10,[2,5,8]),
 via=('Nearly four hundred thousand to Germany. Almost three to Italy.',6,[('de','0.4M'),('fr','0.2M'),('it','0.3M'),('pt','0.2M')],1.7),flujo='de it pt fr tr mk ua es rs at',
 sect=[('I need a doctor. On time.','hospital','Half of all doctors just left.',4,[1,2],'50%','of doctors were born abroad (2021)'),('Fondue, then?','resto','Half of hotel and restaurant staff.',1,[1,2],'49%','in hotels & restaurants: foreign nationals (2024)'),(None,'obra','Almost four in ten builders.',3,[3,8],'38%','of builders: foreign nationals (2024)'),(None,'casa','And over four in ten home helpers.',4,[4,9],'45%','employed by households: foreign nationals (2024)')],
 calma='I can hear every single clock.',giro=('Plot twist: almost half of the long-timers are citizens!','45%',LT+' (2020)'),susto='Wait, citizens?!')
D['ca']=dict(nom='CANADA',art='Canada',v='ca',vuelta=1,l1='Oh, sorry... was it something I said?',tot=('Almost nine million people here were born abroad.','8.8 million','people in Canada, born abroad (UN, 2024)'),uno=('More than one in five!','22%',9,[3,7]),
 via=('Four hundred thousand to the UK. A million to India.',6,[('gb','0.4M'),('in','1.0M'),('cn','0.8M'),('ph','0.8M')],.9),flujo='in ph cn gb pk us ir hk it vn',
 sect=[("I'll just see my doctor.",'hospital','More than one in three doctors just left.',6,[3,8],'37%','of physicians: immigrants (2021)'),('Coffee, then?','resto','Half of restaurant owners.',1,[1,2],'53%','of restaurant owners with staff (2021)'),(None,'camion','One in three truckers.',2,[1,3],'35%','of truck transport workers (2021)'),(None,'casa','Two in five nurse aides.',2,[2,5],'42%','of nurse aides: immigrants (2021)'),(None,'oficina','And more than half of software engineers.',3,[5,9],'55%','of software engineers: immigrants (2021)')],
 calma="It's so quiet, I can hear a moose.",giro=('Plot twist: nine in ten long-timers are citizens!','90%',LT+' (2020)'),susto='Wait, citizens?!')
D['ae']=dict(nom='THE UAE',art='the UAE',v='za',nota='Counted here: foreign citizens',l1='Wait... the whole skyline is leaving?',tot=('Eight million people here are foreign citizens.','8.2 million','foreign citizens in the UAE (UN, 2024)'),uno=("That's three in four!",'3 in 4',4,[1,2,3]),
 via=('Eight hundred thousand to Egypt. Three million to India.',5,[('eg','0.8M'),('in','3.2M'),('pk','0.9M'),('bd','1.0M')],1.1),flujo='in bd pk eg ph id ye jo sd lk',
 sect=[("Okay. Let's finish this tower.",'obra','Practically every builder just left.',3,[7,7],'99%+','of builders: non-Emirati (2017)'),('Fine. Room service?','resto','Also ninety-nine percent.',1,[6,6],'99%+','in hotels & restaurants: non-Emirati (2017)'),(None,'hospital','Over nine in ten health workers.',3,[9,10],'94%','of health workers: non-Emirati (2017)'),(None,'escuela','And nine in ten in education.',3,[9,10],'91%','of education staff: non-Emirati (2017)')],
 calma='Hello? ... Echo?',giro=('Plot twist: they outnumber you almost three to one!','8.2M vs 2.9M','foreign citizens vs everyone else (UN, 2024)'),susto='Wait, three to one?!')
D['au']=dict(nom='AUSTRALIA',art='Australia',v='au',l1="Oi! Where's everybody off to?",tot=('Eight million people here were born overseas.','8.1 million','people in Australia, born overseas (UN, 2024)'),uno=("That's three in ten!",'3 in 10',10,[2,5,8]),
 via=('Six hundred thousand to New Zealand. A million to the UK.',6,[('nz','0.6M'),('gb','1.1M'),('in','0.9M'),('cn','0.7M')],1.1),flujo='gb in cn nz ph vn za np my lk',
 sect=[("I'd better see a doctor.",'hospital','More than half of doctors just left.',5,[5,9],'54%','of doctors were born overseas (2021)'),('Right. Flat white?','resto','Nearly four in ten hospitality workers.',3,[3,8],'37%','of hospitality workers (2017)'),(None,'oficina','Nearly four in ten in finance.',3,[3,8],'37%','of finance workers (2017)'),(None,'mina','And one in four miners.',3,[1,4],'24%','of mining workers (2017)')],
 calma='Just me and the kangaroos.',giro=('Plot twist: four in five long-timers are citizens!','81%',LT+' (2020)'),susto='Wait, citizens?!')
FIN='Which country should we try next?';ORD='de sa fr es it ch gb ca ae au nl'.split()
md=lambda a:math.degrees(math.log(math.tan(math.pi/4+math.radians(a)/2)));imd=lambda y:math.degrees(2*math.atan(math.exp(math.radians(y)))-math.pi/2)
def kU(c): return round(1624/((c[1]-c[0])*28),3)
def lineas(k):
    d=D[k];o=[('l1','ho','duda',0,A_,d['l1']),('lq','na','',.05,N_,f"What if all the immigrants left {d['art']}?"),('l2','na','',.05,N_,d['tot'][0]),('l3','na','',.05,H_,d['uno'][0]),('l4','na','',.05,N_,d['via'][0])];S=[];n=5
    for j,(h,ca,tx,va,de,cf,pie) in enumerate(d['sect']):
        s=dict(casa=ca,gorro=GOR[ca],de=de,n=cf,pie=pie,va=va)
        if h: o.append((f'l{n}','ho','nervioso' if j==0 else 'duda',.1 if j==0 else .05,Q_,h));s['h']=f'l{n}';n+=1
        o.append((f'l{n}','na','',.05,N_,tx));s['l']=f'l{n}';n+=1;assert va<len(tx.split());S.append(s)
    e=[('ho','triste',.25,T_,d['calma']),('na','',.1,H_,d['giro'][0]),('ho','grito',.05,'surprised',d['susto']),('na','',.1,C_,FIN)]
    for q,c,a,t,x in e: o.append((f'l{n}',q,c,a,t,x));n+=1
    return o,S,n
def ficha(k):
    d=D[k];o,S,n=lineas(k);c=CAJA[k];Y0,Y1=md(c[2]),md(c[3]);U=kU(c);json.dump({'msgs':[dict(id=i,quien=k if q=='ho' else 'na',cara=f or 'neutral',antes=a,texto=x) for i,q,f,a,t,x in o]},open(f'{R}N2_{k}.json','w'),ensure_ascii=False,indent=1)
    fr=[(.68,.62),(.36,.58),(.6,.36),(.4,.4),(.62,.66)]
    if k=='it': fr=[(.42,.82),(.5,.62),(.66,.42),(.35,.75)]
    fl=[x for x in d['flujo'].split()]
    for j,s in enumerate(S): s['p']=[round(c[0]+(c[1]-c[0])*fr[j][0],2),round(imd(Y0+(Y1-Y0)*fr[j][1]),2)];s['ban']=[fl[(j*3+q)%len(fl)] for q in range(max(4,s['de'][0]))]
    ds=[dict(id=x,p=P[x],n=v,nom=NM[x],en='a' if j==0 else 'b') for j,(x,v) in enumerate(d['via'][2])];b=ds[1:];lo=[x['p'][0] for x in b];la=[md(x['p'][1]) for x in b];top=max(b,key=lambda x:x['p'][1]);top['arriba']=1
    zb=min(38.4/((max(lo)-min(lo))*1.45+6),38.4/((max(la)-min(la))*1.0+6),1.15)*(.84 if k=='nl' else 1)
    cb=[round((max(lo)+min(lo))/2,2),round(imd((max(la)+min(la))/2),2)]
    cf=dict(k=k,nom=d['nom'],kU=U,caja=c,casa=CASA[k],zoom=ZO.get(k,.6),vuelta=10080 if d.get('vuelta') else 0,flujo=fl,total=dict(l='l2',n=d['tot'][1],pie=d['tot'][2]),uno=dict(l='l3',n=d['uno'][1],de=d['uno'][2],van=d['uno'][3]),viaje=dict(l='l4',w2=d['via'][1],a=dict(p=ds[0]['p'],z=d['via'][3]),b=dict(p=cb,z=round(zb,3)),dest=ds),sect=S,calma=f'l{n-4}',giro=dict(l=f'l{n-3}',n=d['giro'][1],pie=d['giro'][2]),susto=f'l{n-2}',fin=f'l{n-1}',fondoB={'de':'#ffce00','es':'#c60b1e','it':'#fff','fr':'#fff','gb':'#012169','sa':'#006c35','ae':'#00732f','ch':'#d52b1e','nl':'#fff','ca':'#fff','au':'#00008b'}[k])
    if d.get('nota'): cf['nota']=d['nota']
    json.dump(cf,open(f'{R}N2_{k}_cfg.json','w'),ensure_ascii=False);return o,fl+[x['id'] for x in ds]+[k]
def fish(ks):
    ids=[NAR['en']];t=''
    for k in ks:
        v=VEN[D[k]['v']];ids+=[v] if v not in ids else [];t+=''.join(f"<|speaker:{ids.index(v) if q=='ho' else 0}|>[{to}] {x}" for i,q,f,a,to,x in lineas(k)[0])
    return ids,t
if __name__=='__main__':
    fu=W+'plan/usados.json';US=json.load(open(fu));fl=set(US['f'])
    for k in ORD: o,b=ficha(k);fl|=set(b);w=sum(len(x[5].split()) for x in o);print(k,len(o),'frases',w,'palabras')
    CI=json.load(open(W+'data/ico/circle.json'))['icons'];CI['ic']=CI.get('ic') or CI['es-cn'];print('sin bandera',[x for x in fl if x not in CI]);fl={x for x in fl if x in CI}
    US['f']=sorted(fl);json.dump(US,open(fu,'w'));I=json.load(open(R+'iconos.json'));I['f']={x:CI[x]['body'] for x in sorted(fl)};json.dump(I,open(R+'iconos.json','w'))
    if sys.argv[1:]: a,b=fish(sys.argv[1:]);print(json.dumps(a));print(b)
