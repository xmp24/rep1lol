import json,corta2 as c,numpy as np,os
J={int(k):v for k,v in json.load(open('voz/cortes.json')).items()};G=json.load(open('lin.json'));E=json.load(open('esc.json'));n=len(G)
SIL={i:1.5 for i in range(n) if i not in J};SIL[292]=1.9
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
B=[('He did not even roll over',1.3),('OW!',.7),("Good morning, Canada",.45),('Bom dia!',.55),('WHERE AM I',1.1),('I was ASLEEP',.5),('...Dad?',.8),('...You look well',.8),("It has TEETH",.6),("No refunds",.9),('Guys? ... Guys?',.5),('Probably the oven',.6),('Hola?',.5),('I HAVE A BEACH',1.0),("lovely, eh",.7),('Sure! How?',1.0),("I physically can't",.6),("You ARE the elevator",.6),('A TOY TRAIN',.8),('Mm.',1.0),('...Zero.',.7),('I miss my TRUCK',.7),('She lives in Missouri now',.7),('He is on dessert',.9),("COMING from",1.1),("asleep at work",1.1),('No reason.',.9),('BEST! SALAD',1.0),('GOOOO',1.3),('free refill',1.0),('Oui.',.6),('In the... CAN?',1.0),('You have... what?',1.0),('Nothing!',.7),('1776',.5),('...Arizona',.9),('another song',.9),('hear COLORS',1.0),('eleven oh one',.6),("I'll just...",1.1),('In her GRAVE',.6),('PINEAPPLE?',.8),('I got it.',1.3),('looked great',.6),('bins.',.5),('I LOVE GERMANY',1.1),('...Crunch.',1.0),('two hours late',.8),('It is not the cars',.6),('SORRY! OW!',1.0),('...Everybody?',1.1),('This is GOOD',1.0),('FREEEE',.9),('Zero points',.9),('Small, medium',.5),('Small.',1.0),('...Forever?',.6),('where I get milk',.7),('BEST STREET',.8),('Mmm!',.8),('Tell NO one',.7),('YELLOW BUS',.6),("just a cup",.5),('MOVIES!',.7),('Four days',.9),("Don't be mad",.5),('half the size',.7),('air conditioning',.9),('...Show me',.7),('WHAT is THAT',.5),('Good boy.',.9),('took its time',.9),('...Oui.',1.3),('They LIKE me',.9),('BIRTHDAY!',.8),('more cake',.7),('It is a solid',.6),('parked on it',.8),('... What?',.8),('OW! OW! OW!',.7),('in common',.7),('NOOO!',1.2),('hole in him',.5),('No more can',.9),("I'll go.",1.0),('It is... FREE',1.0),('HE KNOWS',.9),('Bye, Dad',.7),('NON!',.9),('PUSH!',.8),("HELPING",.5),('KEVIN!',.9),('WOOOO',1.7),("You're BACK",.45),('happen?',.8),('liquid',.5),('Portugal goes',.8),('IS Portugal?',1.1),('AAAAAH!',.5)]
g=[]
for i in range(n-1):
    x=.13 if G[i]['sp']!=G[i+1]['sp'] else .15
    if G[i]['cap'].rstrip()[-1] in '.…' and G[i]['sp']!=G[i+1]['sp']:x=.17
    if G[i]['e']!=G[i+1]['e']:x=.3
    if G[i]['ac']!=G[i+1]['ac']:x=.4
    for k,v in B:
        if k in G[i]['cap'] and (k not in('Oui.','OW!','NON!','Small.','Mm.','Bom dia!') or G[i]['cap'].startswith(k)):x=max(x,min(v*.8,1.0))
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
