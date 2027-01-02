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
B=[('and moved.',.35),('Himalayas',.5),('Sorry.',.6),('bored again',.7),('little walk',.5),('scenic route',.8),('INDIA?',.8),('find India',.45),('Well.',.9),('OW!',.6),('Good morning, Bang',.5),('Perfectly',1.0),('Stay for lunch',.8),('...India?',.5),('FOUND INDIA',.9),('found YOU',.6),('THIS way',.8),('wine grows',.5),('on my WINE',.9),('leaf water',1.0),('walking distance',.6),('TEEEEA',1.0),('your spoons',.8),('hundred years.',.6),('more chairs',.5),('more PASTA',.7),('BELOW me',.9),('holding me',.6),('a BEACH',1.0),('I WIN',.7),('Win what',.9),('know yet',.9),('Mmm-hmm',.55),('Or a NO',.35),('Yes.',.7),('making a chart',.9),('allowed to leave',.8),('Is that... the rest',.5),('ONE egg',.7),('One EGG',1.0),('for babies',.7),('FIREMEN',.9),('he hiring',.9),('what to cook',.7),('...Brother',.9),('the ball.',.9),('eight more',.6),('in FRONT',.6),('now it',.9),('Mine. Mine',.8),('Two.',.45),('One.',1.1),('Is it sick',.6),('BOIL it',1.2),('Drink.',.5),('hundred years.',.8),('YOUR national',.7),('I can tell',.9),('Everybody does',.6),('Five days.',.6),('minutes?',.9),('For TEA',.6),('SIIII',1.3),('a draw',.7),('Nobody... won',1.0),('decoration',.6),('minutes later',.9),('FASTER?',.9),('takes phones',.7),('a fax',1.0),('a railway',.7),('that to me',.9),('an idea',1.2),('ON TIME',.9),('And a door',.8),('Teach me',.9),('every MOVIE',.5),('the wind',.7),('Music, please',1.3),('THESE PEOPLE',.8),('Backup dancers',.9),('change CLOTHES',.9),('I DANCING',1.0),('...Again',.9),('Check again',1.0),('Coriander',.5),('mmm.',.8),('tells Grandma',.8),('you EATEN',.6),('THIN.',.6),('coming HOME',.8),('kshhh',.8),('Zero.',.6),('wait.',.7),('my ZEROS',.8),('so are they',.8),('SOUL!',.5),('Okay. Bye',1.0),('TWENTY!',.6),('the chair.',.6),('happened to me',.9),('on the way',.9),('a discount',1.0),('to a wedding',.6),('Just family',.9),('PEOPLE here',.5),('the groom',.6),('Good question',.8),('Not spicy',.7),('SEE THE SOUND',.8),('the yogurt',.8),('give me more',.6),('my GERMANY',1.0),('I am FULL',.6),('the snack',.6),('The WHAT',.9),('Dog.',.8),('the DOG!',1.1),('REHEARSAL',.8),('Mamma.',.8),('how this ENDS',.6),('Happy Holi',1.0),('COLOR before',.7),('ever looked',1.0),('came June',.6),('that noise',.8),('the monsoon',1.4),('INVENTED rain',.4),('Two.',.3),('Blub',.9),('RAIN DANCE',1.2),('FROM ABOVE',1.0),('September',.7),('a SPONGE',.5),('LOVELY up',1.0),('his MOTHER',1.0),('Beta.',.6),('Mummy.',.6),('on the table',.8),('getting cold',1.0),('coming home',.9),('too THIN',.5),('Ten euros',.9),('STILL DON',1.0),('in the hole',.6),('PULL!',.8),('HELPING',.5),('Coconut oil',.6),('WHEEEE',1.2),('enough people',.8),("He's back",.9),('Not my BEACH',.5),('Ow.',.9),('little taller',.8),('ALL my sides',.6),('the ball.',.7),('MY BAT',1.1),('Eat more',1.0),('so quiet',.9),('a yes?',.5),('is missing',.6),('is Britain',1.0),('Home.',.8),('Good morning!',.6),('No.',.5),('stay long',.6),('LAST TIME',.8)]
g=[]
for i in range(n-1):
    x=.13 if G[i]['sp']!=G[i+1]['sp'] else .15
    if G[i]['cap'].rstrip()[-1] in '.…' and G[i]['sp']!=G[i+1]['sp']:x=.17
    if G[i]['e']!=G[i+1]['e']:x=.3
    if G[i]['ac']!=G[i+1]['ac']:x=.4
    for k,v in B:
        if k in G[i]['cap'] and (len(k)>6 or k[-1]!='.' or G[i]['cap'].endswith(k)):x=max(x,min(v*.8,1.0))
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
