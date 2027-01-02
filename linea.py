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
B=[('What AM I?', 0.45), ('adore spice', 0.5), ('crumb is talking', 0.5), ('Two crumbs', 0.5), ('Swallow it', 0.35), ('CHOOO', 0.1), ('WHOO', 0.15), ('Indian Ocean', 0.5), ('I sat down', 0.9), ('Where is India?', 0.5), ('That is the problem', 0.5), ('WHERE IS MY BODY', 0.7), ('nobody to rain on', 0.8), ('GUYS!', 0.6), ('name again', 0.45), ('Define real', 0.45), ('Watch.', 1.0), ('Quack.', 0.9), ('get shorter', 0.5), ('used to be a door', 1.1), ('did not have hands', 0.8), ('...Right', 0.7), ('sweep that', 0.6), ('The WET one', 0.6), ('There!', 0.7), ('THERE!', 0.7), ('That is a sticker', 0.6), ('Lose me WHERE', 0.6), ('windy day', 0.5), ('AAAAA', 0.5), ('him go', 0.7), ('for a visa', 0.3), ('Nobody invited', 0.5), ('Lovely house', 0.5), ('hold you', 0.6), ('ever safe', 0.6), ('blub', 0.5), ('One lump', 0.7), ('in my EYE', 0.5), ("It's ready", 0.8), ('without the boot', 0.5), ('I could cry', 0.35), ('ten past one', 0.9), ('so quiet', 0.9), ('COUNTRY!', 1.0), ('needed salt', 0.6), ('COMES FROM', 0.6), ('nightmares', 0.7), ('Aww.', 0.6), ('I am a cricket bat.', 0.8), ('CRICKET?', 0.7), ('The face, mate', 0.5), ('the F...', 0.15), ('Six runs', 0.9), ('...Again', 0.7), ('Or flatter', 0.7), ('Who threw that', 0.5), ('STILL here', 0.7), ("I'm a tooth", 0.6), ('Sorry.', 0.5), ('toothache', 0.5), ("I'm the TOOTH", 0.5), ('...Sorry', 0.7), ('Ice cream?', 0.5), ('MELTING', 0.8), ('How... long', 0.4), ('NINE DAYS', 0.9), ("we're talking", 0.5), ('Amigo. No', 0.5), ('Oh dear', 0.6), ('until Thursday', 0.9), ('He had a point', 0.7), ('own BACK', 0.5), ('of ME?', 0.5), ('With rice', 0.8), ('for a minute', 0.6), ('met Asia', 0.6), ('Right here', 0.4), ('almost right', 0.8), ('dust in my eye', 0.6), ('Sharpen it again', 0.5), ('ninety-four.', 0.5), ('That is a square', 0.5), ('I ROUNDED', 0.8), ('In a box', 0.6), ('SOME?', 0.6), ('hours later', 1.0), ('left over', 0.5), ('EVER known', 0.7), ('leaning?', 0.5), ('It was for that', 1.0), ('dramatic', 0.5), ('a SPOON', 0.9), ('Three hours', 0.5), ('INTERVAL', 0.6), ('this duck', 2.2), ('part two', 0.8), ('ring a bell', 0.4), ('the tall one', 0.5), ('KITCHEN', 0.7), ('of the fan', 0.6), ('guessing.', 0.5), ('WILD guess', 0.6), ('I IMAGINE', 0.6), ('Every single morning', 0.7), ('ankles.', 0.6), ('was perfect', 1.0), ('outside of me', 0.6), ('the rest?', 0.8), ('in the middle', 1.0), ('Lunch.', 0.6), ('YOU like', 0.7), ("I'M like", 1.1), ("you're like.", 0.8), ('have looked', 0.7), ('Move.', 0.5), ('been tall', 0.8), ('never do', 1.2), ('LOOK at him', 0.6), ('they looked', 1.3), ('...Oh.', 0.8), ('right now', 0.5), ('your zero', 0.6), ('it simple', 0.5), ('the pepper!', 0.5), ("I'm fine", 0.6), ('Aww.', 0.5), ('was him', 1.2), ("I'm... ME", 0.8), ('HANDS!', 0.6), ('with hands', 0.6), ('conversation', 0.7), ('crumb on the map.', 0.9), ('was them', 0.9), ('OKAY!', 1.0), ('remembered us', 0.7), ('best beach', 0.8), ('sorry, crumb', 0.35), ('ISLANDS!', 0.5), ('Islands.', 0.8), ('moved in', 0.7), ('Nobody breathes', 0.9), ('than before', 0.5), ('ahhhh...', 0.2), ('NO!', 0.7), ('False alarm', 0.7)]
g=[]
for i in range(n-1):
    x=.13 if G[i]['sp']!=G[i+1]['sp'] else .15
    if G[i]['cap'].rstrip()[-1] in '.…' and G[i]['sp']!=G[i+1]['sp']:x=.17
    if G[i]['e']!=G[i+1]['e']:x=.3
    if G[i]['ac']!=G[i+1]['ac']:x=.4
    for k,v in B:
        if k in G[i]['cap'] and (len(k)>6 or k[-1]!='.' or G[i]['cap'].endswith(k)):x=max(x,min(v*.7,1.7))
    g.append(x)
g=np.array(g);v=np.array([J[i]['v1']-J[i]['v0'] if i in J else SIL[i] for i in range(n)]);INI,COLA=.25,3.4;OBJ=float(os.environ.get('OBJ','0'));falta=OBJ-INI-COLA-v.sum()-g.sum();nor=np.where(g>=.36,1.5,1.)
print('natural',round(INI+COLA+v.sum()+g.sum(),1),'reparto',round(falta,1));g=g+np.clip(falta,0,None)*nor/nor.sum()
t=INI;T=[]
for i in range(n):T.append((t,t+v[i]));t+=v[i]+(g[i] if i<n-1 else COLA)
dur=round(t,3);S0=[0.]+[round(T[i][0]-min(.09,g[i-1]*.5) if g[i-1]<.36 or G[i]['e']==G[i-1]['e'] else T[i][0]-.16,3) for i in range(1,n)]+[dur]
L=[dict(id=i,t0=round(T[i][0],3),t1=round(T[i][1],3),s0=S0[i],s1=S0[i+1],w=palabras(i,*T[i]) if i in J else []) for i in range(n)]
json.dump({'dur':dur,'L':L},open('linea.tmp','w'),ensure_ascii=False);os.replace('linea.tmp','linea.json')
for x in L:assert x['s0']<x['s1'] and all(a[1]<a[2] for a in x['w']),x
print('dur',dur,f'{int(dur//60)}:{dur%60:04.1f}','hueco mediano',round(float(np.median(g)),2));P=[e for e in E]
for e in P:print(e['id'],f"{L[e['l'][0]]['s0']//60:.0f}:{L[e['l'][0]]['s0']%60:04.1f}",end=' · ')
