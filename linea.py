import json,corta2 as c,numpy as np,os
J={int(k):v for k,v in json.load(open('voz/cortes.json')).items()};G=json.load(open('lin.json'));E=json.load(open('esc.json'));n=len(G)
SIL={i:1.5 for i in range(n) if i not in J}
WR={}
FR=json.load(open('voz/frases.json'))
for i in J:   # tiempos de palabra de la transcripcion de cada frase suelta
    w=FR.get(str(i))
    if not w:continue
    A,B,M,C=c.alin([i],c.une([x[:3] for x in w]))
    for a,(_,q,t) in enumerate(A):
        if a in M and C[a,M[a]]<1.2:
            z=WR.setdefault(i,{}).setdefault(q,[9e9,-1]);z[0]=min(z[0],B[M[a]][0]-J[i]['v0']);z[1]=max(z[1],B[M[a]][1]-J[i]['v0'])
def palabras(i,t0,t1):
    w=G[i]['cap'].split();d=t1-t0;R=WR.get(i,{});m=len(w);ok={k:v for k,v in R.items() if -.35<v[0]<d+.1 and v[1]<d+.5}
    st=[None]*m;cu=np.concatenate([[0],np.cumsum([len(c.nz(x))+1.5 if c.nz(x) else .3 for x in w])]);st[0]=0.;last=0
    for k in range(1,m):
        if k in ok and ok[k][0]>st[last]+.04:st[k]=min(ok[k][0],d-.05);last=k
    kn=[k for k in range(m) if st[k] is not None]+[m];ts=[st[k] for k in kn[:-1]]+[d]
    for x,y,a,b in zip(kn,kn[1:],ts,ts[1:]):
        for k in range(x,y):st[k]=a+(b-a)*(cu[k]-cu[x])/(cu[y]-cu[x])
    o=[]
    for k in range(m):
        f=st[k+1] if k<m-1 else d
        if k<m-1 and k in ok:f=min(f,max(st[k]+.08,ok[k][1]))
        o.append([w[k],round(t0+st[k],3),round(t0+f,3)])
    return o
# pausas: [texto que identifica la frase, hueco DESPUES]
B=[('arrancar de Europa',.2),('MUDOOOO',.45),('en pijama',.2),('se mudara a Latino',.9),('¿España?',.7),('DOS mares',1.0),('todos los mapas',.6),('Siempre igual',.5),('viene pa',.7),('que cabe!',.9),('CODO',.5),('dominó',.8),('meto barriga',1.0),('dale, dale',.5),('¡PARA!',1.0),('ya estaba roto',.5),('Qué tranquilo',.9),('SIDO ESO',.5),('MUEVE EL SUELO',.5),('avísame',.9),('LA LÁMPARA!',1.1),('sí fue temblor',.5),('adiós!',.8),('encaja perfecto',.9),('delante de Uruguay',1.0),('es Galicia',.6),('ESQUINA!',.6),('Tranquilo, gallego',.7),('tapaste la vista',.7),('Perdón.',1.0),('Un mate?',.6),('OTRA VEZ tú',.8),('sin barcos',.4),('Puedo pasar',.5),('Firme aquí',1.0),('Turismo',.5),('última vez',.8),('Por qué?',.5),('se llevó bastante',.9),('Quinientos años.',1.1),('Aceptáis... jamón',1.0),('Pásale',1.4),('mismo idioma',.5),('No.',.8),('a QUÉ?',.5),('hay niños',.4),('LOS DÍAS',.9),('Con hielo',1.1),('LA GUAGUA',.5),('BEBÉ!',.6),('Llena de gente',.5),('COLGANDO',.9),('GUAGUA, PO',1.3),('¡Órale!',.4),('bocadillo.',.6),('Sopla, güey',1.0),('Cuál?',.5),('Esta.',1.4),('servilleta',1.0),('Qué dijiste',.7),('Me la como!',1.1),('lleva cebolla',.9),('Pregunta.',.6),('Demasiado tarde',1.0),('CEBOLLA!',.6),('partió solo',1.0),('te los traigo',.4),('Espero.',.7),('Una hora',1.0),('Tres horas',1.1),('O nunca',.8),('no sabemos',.7),('No pica.',.4),('Ah, vale',.6),('PICAAA',1.3),('al hospital',.7),('corre.',1.0),('De dónde es?',.9),('MÍA.',.5),('Ay, madre',.5),('así, parce',.7),('De quién es?',.8),('¿horno?',1.0),('sobrevivido',.8),('de QUIÉN',.5),('De nadie',.8),('leche es mío',.5),('favor, NO',.7),('tintico?',.4),('Era broma',.9),('el burro?',1.1),('juepucha',.6),('mi amor',.5),('muy seria',.9),('queréis cenar',.9),('rey antiguo',.9),('¿Yo?',.4),('¡VOS!',.8),('cachái',1.0),('los ponemos',.7),('Hasta la vista!»',.5),('Sayonara',.9),('lo odio',.8),('debes saber',.5),('tu HIJO',.6),('NOOO!',.7),('Y yo.',.5),('salí a Italia',1.0),('de mesada',.7),('Continuará',1.0),('en mi sur',.5),('para acá',.5),('me ve?',.6),('fr:No.',.6),('en España.',.5),('la toalla',.6),('Se ha hundido',.9),('mi BAR',.5),('agosto. Vamos',.7),('Cuando esté',.6),('prendí el fuego',.6),('once de la noche',1.0),('Por persona',1.0),('La qué?',.6),('queda mejor',1.0),('mate, bo.',.8),('amargo. Gracias',.5),('GRACIAS!',.5),('Perdiste el turno',.5),('se mueve?',.5),('BOMBILLA',1.2),('al tacho',.7),('Tenés DOS',.4),('estrellas, bo',.6),('ganó el último',1.1),('no se habla',.6),('que fue.',.6),('al doble',.8),('Pase. Pase',.8),('No, no. PASAR',.6),('mil doscientos',1.2),('GOOOO',1.5),('PASANDO',.8),('cuándo salimos',.6),('es MÍO.',.5),('de repuesto',.6),('Por si volv',1.2),('Todas.',.9),('una siesta',.8),('empieza AHORA',.8),('de adorno',1.3),('sé, po',.9),('Seis de la ma',.9),('Qué cosa?',.5),('Ahorita!',.5),('vez no.',.8),('el verano!',.6),('es invierno',.6),('van al revés',.6),('En chancletas',.6),('agosto?',.5),('lo peor',.5),('VIVO de agosto',1.0),('Cuatro grados.',.9),('están listas',1.0),('quién es?',.5),('los primos',1.0),('millón de turistas',.5),('Ni una caña',.8),('güinos',.8),('encargado',.5),('Soy yo',.6),('OTRO lado',.7),('fueron dos',1.0),('a casa.',.8),('yo me voy.',.5),('matecito antes',.5),('horas después',1.0),('sin comer',.5),('sí... me voy',.7),('cafecito',.5),('Al día siguiente',1.0),('No se va.',.9),('DE VERDAD',.4),('Aprendió',.6),('la guagua.',.7),('Y su estacionamiento',.9),('Ahorita.',.7),('esa palabra',.8),('CASAAA',1.2),('la siesta.',.9),('CUIDADO',.9),('¡AY!',1.0),('la playa.',.5),('abre alguien',.7),('Silencio. Siesta',.9),('Qué es ESO',1.1),('«ahorita»?',.9),('LLEGAMOOO',1.1),('la parrilla',.7),('la música',.7),('PAPÁÁ',.9),('os quedáis',.5),('Un ratito',.7),('quinientos años.',.9),('NOOOOO',.8),('Tienes jamón',.9)]
g=[]
for i in range(n-1):
    x=.13 if G[i]['sp']!=G[i+1]['sp'] else .15
    if G[i]['cap'].rstrip()[-1] in '.…' and G[i]['sp']!=G[i+1]['sp']:x=.17
    if G[i]['e']!=G[i+1]['e']:x=.3
    if G[i]['ac']!=G[i+1]['ac']:x=.4
    for k,v in B:
        if k in G[i]['cap'] and (k!='No.' or G[i]['cap']=='No.'):x=max(x,min(v*.8,1.1))
    g.append(x)
g=np.array(g);v=np.array([J[i]['v1']-J[i]['v0'] if i in J else SIL[i] for i in range(n)]);INI,COLA=.35,1.2;OBJ=float(os.environ.get('OBJ','0'));falta=OBJ-INI-COLA-v.sum()-g.sum();nor=np.where(g>=.36,1.5,1.)
print('natural',round(INI+COLA+v.sum()+g.sum(),1),'reparto',round(falta,1));g=g+np.clip(falta,0,None)*nor/nor.sum()
t=INI;T=[]
for i in range(n):T.append((t,t+v[i]));t+=v[i]+(g[i] if i<n-1 else COLA)
dur=round(t,3);S0=[0.]+[round(T[i][0]-min(.09,g[i-1]*.5) if g[i-1]<.36 or G[i]['e']==G[i-1]['e'] else T[i][0]-.16,3) for i in range(1,n)]+[dur]
L=[dict(id=i,t0=round(T[i][0],3),t1=round(T[i][1],3),s0=S0[i],s1=S0[i+1],w=palabras(i,*T[i]) if i in J else []) for i in range(n)]
json.dump({'dur':dur,'L':L},open('linea.tmp','w'),ensure_ascii=False);os.replace('linea.tmp','linea.json')
for x in L:assert x['s0']<x['s1'] and all(a[1]<a[2] for a in x['w']),x
print('dur',dur,f'{int(dur//60)}:{dur%60:04.1f}','hueco mediano',round(float(np.median(g)),2));P=[e for e in E]
for e in P:print(e['id'],f"{L[e['l'][0]]['s0']//60:.0f}:{L[e['l'][0]]['s0']%60:04.1f}",end=' · ')
