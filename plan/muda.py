# Fichas de "¿Y si X se muda a...?" (M_es, M_ar): guion, planos y datos. Voces: *_b (reparto) + M_arg (Argentina)
import json,sys
sys.path.insert(0,'/home/claude/pN/plan');from n1_base import R,W
import os
def G(i,mov,**k): return dict(i=i,mov=mov,**k)
u='https://platform.r2.fish.audio/tasks/2026-12-23/'
URL=dict(M_es_b=u+'e1ad34802f724bf2ba9093411ac31ee2.mp3',M_ar_b=u+'3ddba238103f4577a2c21f6903767bd5.mp3',M_arg=u+'99cec5c249d149ceb55a5c4923bfb6a0.mp3')
# (origen, quien, cara, antes, texto, plano[lon,lat,z,inc] o 'sigue', extras)
M={}
M['M_es']=dict(k='es',nom='ESPAÑA',tit=['¿Y SI','SE MUDA A','LATINOAMÉRICA?'],n='Spain',caja=[-10,5,35.9,44],o=[-3.6,40.2],d=[-79.3,14.2],C=[-42,28],zo=2.35,zd=2.3,cae='l5',pum='¡PLOF!',pide='¿Quién se muda ahora?',
 via=[['l3',.35,-13,35],['l4',.5,-21,28.8]],patO=1500,patD=1900,ppD=.8,
 bolas=dict(pt=[-8.3,39.7],fr=[1.8,46],ad=[1.6,42.55],ma=[-6,33],ic=[-15.6,27.6],jm=[-77.2,18.3],ni=[-85.3,12.9],hn=[-86.6,15],co=[-74.6,7.4],pa=[-81,8.3],cr=[-84.2,9.9],cu=[-78.6,21.9],ht=[-72.6,19],ve=[-68.5,8.5],mx=[-90,19.6]),
 ar=dict(id='ar',l='l11',junto=[-74.2,12.4]),gritos=dict(jm='¿QUÉ ES ESO?',ni='¡CUIDADO!',cu='¡OYE!',co='¿¡QUÉ!?',pa='¡AY!'),
 L=[('b1','es','grito',0,'¡Venga, me mudo a Latinoamérica!','O',{}),('b2','na','',.05,'España entera se arranca y cruza el Atlántico.','sigue',dict(dato=dict(k='es',n='7.800 km',pie='de mudanza en línea recta'))),
 ('b3','pt','miedo',.05,'Espera... ¿ahora soy una isla?',[-5.6,40.4,2.25,34],dict(dato=dict(k='pt',n='1.224 km',pie='tenía su única frontera, y era con España'),g=G('beach-with-umbrella','flota',q=4,s=120),mar=[-2.9,39.6])),
 ('b4','ic','grito',.05,'¡Oye! ¡Que nos dejan aquí!',[-16.4,28.6,2.2,30],dict(g=G('luggage','salta',q=0,acc='luggage'),mar=[-18,29.5])),
 ('b5','na','',.05,'Y cabe justa entre Nicaragua y Jamaica.',[-79.3,14.6,2.05,26],dict(dato=dict(k='es',n='505.370 km²',pie='a tamaño real en el Caribe'))),
 ('b6','co','duda',.15,'Parce, ¿quién pidió una península?',[-76.2,10.6,2.5,34],dict(g=G('eyes','orbita',q=0,acc='telescope'),mar=[-77,11])),
 ('b7','na','',.05,'Noveno en tamaño, cuarto en población y tercero en dinero.',[-79.3,14.8,2.15,24],dict(puestos=[['9.º','en tamaño','4'],['4.º','en población','7'],['3.º','en economía','10']],pp='Entre los países latinoamericanos')),
 ('b8','na','',.05,'Con seis horas menos, su cena cae a las cuatro de la tarde.',[-79.3,14.4,2.45,30],dict(reloj=['22:00','16:00'],pp='6 horas menos: de UTC+1 a UTC-5')),
 ('b9','es','enfado',.05,'¿Cenar con sol? Ni hablar.','B',dict(g=G('shallow-pan-of-food','orbita',q=3,s=130,amb='calor',acc='sunglasses'))),
 ('b10','cu','risa',.05,'Tranquilo, el huracán te baja la persiana.',[-78.8,19.7,2.35,34],dict(dato=dict(k='cu',n='Junio-noviembre',pie='temporada de huracanes en el Caribe'),g=G('cyclone','crece',s=130,amb='lluvia'),mar=[-81.5,17.6])),
 ('a6','ar','chulo',.05,'Cuatro Eurocopas, ¿no? Acá empezás de cero.','J',dict(dato=dict(k='es',n='4 a 0',pie='Eurocopas ganadas y Copas América'),g=G('trophy','malabar',q=4,s=120))),
 ('b11','es','feliz',.05,'Vale... digo, ¡dale!','B',dict(g=G('maracas','orbita',q=4,s=120,gorro='')) ),('b12','na','',.05,'¿Qué país debería mudarse después?',[-79.3,14.9,1.95,24],{})])
M['M_ar']=dict(k='ar',nom='ARGENTINA',tit=['¿Y SI','SE MUDA A','EUROPA?'],n='Argentina',caja=[-74,-53.5,-55.5,-21.5],o=[-65,-37],d=[14,50],C=[-27,6],zo=.92,zd=.84,cae='l6',pum='¡CRASH!',pide='¿Quién se muda ahora?',
 via=[['l3',.4,-47,-22],['l4',.5,-33,0],['l5',.3,-3,37]],patO=3000,patD=3300,ppD=.68,
 bolas=dict(cl=[-72.6,-34.5],uy=[-55.8,-32.8],br=[-51,-23],py=[-58.3,-23],bo=[-65,-18.5],de=[10,51.2],es=[-3.8,40.2],it=[15.8,41.3],fr=[2.2,47],gb=[-1.5,52.8],pt=[-8.2,39.6],ro=[25.3,45.8],ru=[38,55.5],se=[17.5,65]),
 huyen=dict(de=[3.2,52.6],pl=[27.5,52.8],cz=[-1.5,55.4],at=[4.6,44.6],ch=[0.4,43.6],sk=[25.2,48.3],dk=[0.8,58]),sale=dict(de=[10,51.2],pl=[19.4,52],cz=[15.3,49.8],at=[14.3,47.6],ch=[8.2,46.8],sk=[19.6,48.7],dk=[9.4,56]),
 gritos=dict(gb='OH DEAR!',fr='MAIS NON!',ro='¿QUÉ?!',ru='HM.'),
 L=[('a1','ar','grito',0,'¡Che, me mudo a Europa!','O',{}),('b1','na','',.05,'Tres mil seiscientos kilómetros de país, volando.','sigue',dict(dato=dict(k='ar',n='3.600 km',pie='de punta a punta, a tamaño real'))),
 ('b2','cl','duda',.05,'Oye, ¿y la mitad de mis montañas?',[-70.2,-34.2,1.75,36],dict(dato=dict(k='cl',n='6.691 km',pie='de frontera que ahora es costa'),g=G('snow-capped-mountain','flota',q=4,s=150),mar=[-67.4,-35.4])),
 ('b3','uy','triste',.05,'Bo... ¿y ahora quién trae la carne?',[-58,-33,1.95,34],dict(g=G('cut-of-meat','globo',i2='meat-on-bone',q=5,s=140,acc='mate'),mar=[-60.6,-33.5])),
 ('b4','de','grito',.05,'Nein, nein. ¡Eso aquí no cabe!',[9.6,50.2,1.45,30],dict(sombra=1)),
 ('a2','ar','nervioso',.1,'Perdón, no entro. Córranse un poquito.',[14,49.5,.8,14],{}),
 ('b5','na','',.05,'Tapa siete países enteros, de Dinamarca a Suiza.',[14,50.5,.82,14],dict(flags=['de','pl','at','cz','sk','dk','ch'],pp='tapados enteros, y toca muchos más')),
 ('b6','it','triste',.05,'Perdona, ¿has visto mi casa?',[14.6,42.4,1.8,34],dict(dato=dict(k='it',n='65%',pie='de Italia queda debajo'),g=G('house','cae',q=5,s=120),mar=[18.6,39.6])),
 ('b7','na','',.05,'Segundo de Europa en tamaño, solo detrás de Rusia.',[19,51,.8,14],dict(puestos=[['1.º','Rusia','ru'],['2.º','Argentina','ar'],['3.º','Francia','fr']],pp='Países con territorio en Europa, por superficie')),
 ('b8','na','',.05,'Y el Aconcagua deja al Elbrus en ridículo.',[10.5,54.5,1.2,34],dict(dato=dict(k='ar',n='6.962 m',pie='contra los 5.642 m del Elbrus, el techo europeo'),picos=1)),
 ('a3','ar','risa',.05,'¿Navidad con nieve? Yo llevo la pileta igual.','B',dict(g=G('ring-buoy','orbita',i2='snowflake',q=6,s=110,amb='frio',acc='tropical-drink'))),
 ('b9','es','chulo',.05,'Dieciséis Copas América... y cero Eurocopas.',[-1.2,42.6,1.9,34],dict(dato=dict(k='ar',n='16 a 0',pie='Copas América ganadas y Eurocopas'),g=G('trophy','malabar',q=5,s=120))),
 ('b10','es','duda',.05,'Una cosa. ¿A qué hora se cena?',[0.8,43,2.05,34],dict(g=G('fork-and-knife-with-plate','orbita',q=3,s=130))),
 ('a4','ar','feliz',.05,'A las diez, ¿no?','J',dict(reloj2='22:00')),('a5','ar','risa',.05,'¡Hermano!','J',dict(abrazo=1)),('b11','na','',.05,'¿Quién debería mudarse después?',[13,50.5,.84,14],{})])
M['M_ar']['ar']=dict(id='es',l='l14',junto=[6.5,43.6])
ARG=['¡Che, me mudo a Europa!','Perdón, no entro. Córranse un poquito.','¿Navidad con nieve? Yo llevo la pileta igual.','A las diez, ¿no?','¡Hermano!','Cuatro Eurocopas, ¿no? Acá empezás de cero.']
if __name__=='__main__':
    os.makedirs(W+'plan/guiones',exist_ok=True);f=W+'plan/voces.json';v=json.load(open(f));v.update(URL);json.dump(v,open(f,'w'),indent=1);J=lambda p,o:json.dump(o,open(p,'w'),ensure_ascii=False)
    ms=lambda T:{'msgs':[dict(id=i,quien='na',cara='neutral',antes=.1,texto=t) for i,t in T]}
    J(R+'M_arg.json',ms([(f'a{i+1}',t) for i,t in enumerate(ARG)]));ic=set();fl=set()
    for K,p in M.items():
        J(R+K+'_b.json',ms([(l[0],l[4]) for l in p['L'] if l[0][0]=='b']));L=[];E=[];O=[]
        for i,l in enumerate(p['L'],1):
            assert l[0][0]=='b' or ARG[int(l[0][1:])-1]==l[4];L.append(dict(id=f'l{i}',quien=l[1],cara=l[2] or 'neutral',antes=l[3],texto=l[4]));O.append([f'l{i}',('M_arg' if l[0][0]=='a' else K+'_b'),l[0]]);E.append(dict(l=f'l{i}',id=None if l[1]=='na' else l[1],cam=l[5],**l[6]))
            g=l[6].get('g',{});ic|={g[x] for x in('i','i2','acc','gorro') if g.get(x)}
        J(R+K+'.json',{'msgs':L});c={x:p[x] for x in p if x!='L'};c.update(L=E,origenes=O);J(R+K+'_cfg.json',c);fl|=set(p['bolas'])|set(p.get('sale',{}))|{p['k'],'ru','fr'}
    f=W+'plan/usados.json';U=json.load(open(f));ic|=set(U['i'])|{'airplane','snow-capped-mountain','red-heart','cloud'};fl|=set(U['f']);F=json.load(open(W+'data/ico/fluent.json'));C=json.load(open(W+'data/ico/circle.json'));al=F.get('aliases',{});C['icons']['ic']=C['icons'].get('ic') or C['icons']['es-cn']
    fa=[x for x in ic if x not in F['icons'] and x not in al];print('faltan',fa,[x for x in fl if x not in C['icons']]);ic-=set(fa);J(f,{'i':sorted(ic),'f':sorted(fl)});J(R+'iconos.json',{'i':{x:F['icons'][x if x in F['icons'] else al[x]['parent']]['body'] for x in sorted(ic)},'f':{x:C['icons'][x]['body'] for x in sorted(fl)}});print(len(ic),len(fl))
