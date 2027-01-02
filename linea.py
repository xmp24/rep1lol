import json,re,numpy as np,os,corta3b as c3
G=json.load(open('lin.json'));L=G['L'];C=json.load(open('voz/cortes.json'));FR=json.load(open('voz/frases.json')) if os.path.exists('voz/frases.json') else {}
dur=lambda lg,i:C[lg][str(i)]['v1']-C[lg][str(i)]['v0'] if str(i) in C[lg] else 1.7
MX=1.12;t=0.;O={};EV=[];SC=[]
AJ=json.load(open('gaps.json')) if os.path.exists('gaps.json') else {}
def pal(i,t0,d):
    w=L[i]['en'].split();m=len(w);R=c3.tiempos(i,FR.get(f'voz/en/{i}.wav'),C['en'].get(str(i)))
    cu=np.cumsum([0]+[len(re.sub(r'\W','',x))+1.5 for x in w]);st=[None]*m;st[0]=0.;last=0
    for k in range(1,m):
        if k in R and R[k][0]>st[last]+.04 and R[k][0]<d:st[k]=R[k][0];last=k
    kn=[k for k in range(m) if st[k] is not None]+[m];ts=[st[k] for k in kn[:-1]]+[d]
    for x,y,a,b in zip(kn,kn[1:],ts,ts[1:]):
        for k in range(x,y):st[k]=a+(b-a)*(cu[k]-cu[x])/(cu[y]-cu[x])
    o=[]
    for k in range(m):
        f=st[k+1] if k<m-1 else d
        if k<m-1 and k in R:f=min(f,max(st[k]+.1,R[k][1]))
        o.append([w[k],round(t0+st[k],3),round(t0+f,3)])
    return o
for s in G['S']:
    s0=t;FIN=0;CL=0;LE=None;t+=.02 if s['id']=='h1' else .22
    for n,i in enumerate(s['l']):
        l=L[i];de,ds=dur('en',i),dur('es',i);d=max(de,ds/MX) if l['t']!='x' else 1.7;fx=l['fx']
        ob=FIN-.1 if 'esp' in fx else FIN-.78*d if 'esp2' in fx else 0
        if ob>t+.55 and LE and 'fin' in LE:
            q=min(ob-t-.55,LE['fin']-LE['t']-2.6)
            if q>0:LE['fin']-=q;FIN=LE['fin'];ob-=q
        t=max(t,ob)
        t0=t
        for f in fx:
            if f[0]=='*':continue
            k,*a=f.split(':');e=dict(f=k,a=a,t=t0,i=i,s=s['id']);v=lambda j,z:float(a[j]) if len(a)>j else z
            if k=='vacia':e['t']=max(t0+v(0,.1),FIN+.05);CL=e['t']+.62
            if k=='pack':e['t']=max(t0,CL)
            if k in('etapa','llena','todos'):
                D,dl=(v(1,6),v(2,0)) if k=='etapa' else (v(2,6),v(3,0)) if k=='llena' else (v(0,8),v(1,0))
                e['t']=max(t0+dl,CL);e['fin']=e['t']+D;FIN=max(FIN,e['fin']);LE=e
            if k=='cae':e['t1']=t0+v(1,.6);FIN=max(FIN,e['t1']+.15)
            if k=='rebota':e['t1']=t0+v(1,.1)+.45
            EV.append(e)
        g=max(.15,min(.85,AJ.get(str(i),l['g'])))
        if n==len(s['l'])-1:g=max(g,.2)
        O[i]=(dict(i=i,t0=round(t0,3),t1=round(t0+de if l['t']!='x' else t0+1.7,3),d=round(d,3),es=round(max(1,ds/d),4)));t=t0+d+g
    t=max(t,FIN+.25) if FIN>t-.6 else t
    SC.append(dict(id=s['id'],t0=round(s0,3),t1=round(t,3)))
t+=.15 # cola
SC[-1]['t1']=round(t,3)
for a,b in zip(SC,SC[1:]):a['t1']=b['t0']
of=[l for s in G['S'] for l in s['l']]
for s,q in zip(G['S'],SC):
    for n,i in enumerate(s['l']):
        O[i]['s0']=q['t0'] if n==0 else round(O[i]['t0']-.06,3)
        if n:O[s['l'][n-1]]['s1']=O[i]['s0']
    O[s['l'][-1]]['s1']=q['t1']
O_=O;O=[O[i] for i in of]
for o in O:o['w']=pal(o['i'],o['t0'],o['t1']-o['t0']) if str(o['i']) in C['en'] else []
for e in EV:
    for k in('t','t1','fin'):
        if k in e:e[k]=round(e[k],3)
O_=[O_[i] for i in range(len(L))];json.dump(dict(dur=round(t,3),L=O_,EV=EV,SC=SC),open('linea.json','w'),ensure_ascii=False)
print('dur',f'{int(t//60)}:{t%60:05.2f}');print(' · '.join(f"{s['id']} {int(s['t0']//60)}:{s['t0']%60:04.1f}" for s in SC))
hu=[(round(O[k+1]['t0']-O[k]['t0']-O[k]['d'],2),k) for k in range(len(O)-1)];print('huecos >.9:',[h for h in hu if h[0]>.9]);print('EN mas corto que hueco:',[(o['i'],round(o['d']-(o['t1']-o['t0']),2)) for o in O if o['d']-(o['t1']-o['t0'])>.7])
