import json,re,math,numpy as np
from guion import G,A
from corta import alinea,SR,s
R='/home/claude/r1/src/'; GE=json.load(open(R+'arg_geo.json')); P,ST=GE['P'],GE['ST']
CL={}
for f in ('narr.json','quo.json'):
    for m in json.load(open(f)):
        o,_=alinea(m['k'],m['ids'])
        for i,v in o.items(): CL[i]=v
def tensa(x,mx=.2): # recorta silencios internos de las frases de paises
    h=480;db=20*np.log10(np.array([np.sqrt((x[a:a+h]**2).mean()+1e-12) for a in range(0,len(x),h)]));q=db<-34;o=[];a=0;n=len(db)
    while a<n:
        b=a
        while b<n and q[b]==q[a]: b+=1
        seg=x[a*h:b*h]
        if q[a] and b-a>mx*100: k=int(mx*SR/2);y=np.concatenate([seg[:k],seg[-k:]]).copy();f=240;y[k-f:k]*=np.linspace(1,0,f);y[k:k+f]*=np.linspace(0,1,f);seg=y
        o.append(seg);a=b
    return np.concatenate(o)
for i,g in enumerate(G):
    if g[0]!='N': CL[i]['x']=tensa(CL[i]['x'])
    x=CL[i]['x'];h=960;e=np.array([(x[a:a+h]**2).mean() for a in range(0,len(x),h)]);act=e[e>e.max()*.01].mean();CL[i]['x']=x*(10**(-17/20)/math.sqrt(act))
RT=6371.0088
def dist(a,b):
    la,lb=math.radians(a[1]),math.radians(b[1]);d=math.radians(a[0]-b[0]);return RT*math.acos(max(-1,min(1,math.sin(la)*math.sin(lb)+math.cos(la)*math.cos(lb)*math.cos(d))))
PAC=set('NR TV MH PW FM KI TO WS FJ VU'.split()); GR={'RU':([108.19,61.9],6210),'CA':([-113.2,57.95],5709),'CN':([108.2,32.5],5637),'US':([-98.2,39.3],9000),'BR':([-49.1,-12.7],6461),'AU':([132.3,-23.3],5000),'IN':([79.4,22.5],5000)}
L=[];K=[];CAM=[];RO=[[-1,'bue']];DU=[];TX=[];ME=[];OL=[];t=.31;cur='bue';HK=None;ini=None;du=None
def cam(T,d,c,v,corte=None):
    T=max(T,CAM[-1][0]+.05) if CAM else T
    if c!='G' and corte is None and CAM:
        q=CAM[-1]; corte = q[2]!='G' and dist(q[2],c)>1.15*max(v,q[3])
    CAM.append([round(T,3),round(d,3),c]+([] if c=='G' else [round(v,1)])+(['C'] if corte else []))
hs=lambda:max(ST[cur]['h'],ST[cur]['w']*.7)
def casa(z=1): return max(hs()*2.15,270)*z
def vk(c): return 3400 if c in PAC else max(1050,min(P[c]['h'],2500)*1.9,P[c]['w']*1.1,hs()*2.2)
def vd(c): return max(700 if hs()<400 else 0,max(P[c]['h'],P[c]['w']*.62)*1.75,hs()*1.85)
def grupos(cs):
    g=[]
    for c in cs:
        if g and c not in PAC and g[-1][0] not in PAC:
            h=g[-1]+[c];la=[P[z]['c'][1] for z in h];lo=[P[z]['c'][0] for z in h];sv=(max(la)-min(la))*111;sh=(max(lo)-min(lo))*111*math.cos(math.radians(sum(la)/len(la)))
            V=max(max(vk(z) for z in h),sv*1.75,sh/1.777*1.95)
            if V<=1.35*max(vk(z) for z in h): g[-1]=h;continue
        g.append([c])
    return g
def gcv(h):
    la=[P[z]['c'][1] for z in h];lo=[P[z]['c'][0] for z in h];sv=(max(la)-min(la))*111;sh=(max(lo)-min(lo))*111*math.cos(math.radians(sum(la)/len(la)))
    return [round((max(lo)+min(lo))/2,3),round((max(la)+min(la))/2,3)],max(max(vk(z) for z in h),sv*1.75,sh/1.777*1.95)
AUD=[];SV=[];lastK=-9
for i,(w,e,tx,o) in enumerate(G):
    c=CL[i];d=len(c['x'])/SR;plain=s(tx);ws=plain.split()
    pv=G[i-1] if i else None
    if i: t+= .34 if 'r' in o else .16 if (w=='N' and pv[0]=='N') else .2
    t=max(t,lastK+.42)
    # etiquetas -> indice de palabra
    tg=[];n=0
    for tok in re.findall(r'<[^>]*>|\{..\}|\[..\]|[^\s<{\[]+|\s',tx):
        if tok[0] in '<{[': tg.append((tok,n if (not re.search(r'\S$',''.join(x for x in [''])) ) else n))
        elif tok.isspace(): n+=1
    pt=lambda k:t+c['p'][min(k,len(c['p'])-1)]
    if w=='N': p=c['p']
    else: p=[0]
    l=dict(i=i,w=w,x=plain,t=round(t,3),d=round(d,3),p=[round(z,3) for z in p],e=e)
    if 'a' in o: l['a']=o['a']
    if w!='N':
        x=c['x'];h=SR//15;v=[math.sqrt((x[a:a+h]**2).mean()) for a in range(0,len(x),h)];m=max(v);l['v']=[round(min(1,z/m*1.1),2) for z in v]
    L.append(l);AUD.append((i,t))
    kl=[(z[1:3],pt(k)) for z,k in tg if z[0]=='{'];ml=[(z[1:3],pt(k)) for z,k in tg if z[0]=='['];txs=[(z[1:-1].rsplit(':',1),pt(k)) for z,k in tg if z[0]=='<']
    for (T,nn),q in txs: TX.append([round(q,3),round(min(max(t+d+.25,q+1.6),q+3.4),3),T,int(nn)])
    if 'r' in o:
        cur=o['r'];RO.append([round(t-.15,3),cur]); 
        if ini is None: ini=round(t-.15,3)
    H=ST[cur]['c']
    a=o.get('a')
    def rot():
        if ml and not o.get('du') and a is None:
            if len(ml)>=3 and not kl: SV.append([round(t-.15,3),round(t+d+.15,3)])
            for j,(z,q) in enumerate(ml):
                V=max(vk(z),P[z]['h']*1.9)
                if z in('ES','DE','CZ','GB','OM'): V=max(1500,V)
                V=min(V,5200)
                T=max(q-.6,t-.12,lastK+.35 if kl else 0) if (j or 'r' in o or kl) else t-.15
                cam(T,.6,P[z]['c'],V);ME.append([z,round(max(q,T+.2),3)])
    # ---- camara
    itc=P['IT']['c'];itc=[12.3,42.0]
    if a=='h1': cam(.06,1,itc,2250,False)
    elif a=='h2': cam(t-.25,1,itc,1900,False);du=['IT',t-.1]
    elif a=='h3':
        cam(t-.25,1,itc,2200,False);k=t+c['p'][2];HK=['IT',round(k,3),0,'bue'];DU.append([round(du[1],3),round(k-.44,3),'IT','bue',0]);du=None
    elif a=='h4': cam(t-.25,1,itc,2050,False)
    elif a=='h7':
        for j,(z,q) in enumerate(ml): cam(q-.22 if j else t-.15,.5,P[z]['c'],1700,j>0);ME.append([z,round(q,3)])
    elif a=='f2':
        cam(t-.2,1,[-76,-6.5],8850,False)
        for z,q in ml: ME.append([z,round(q,3)])
    elif a=='f3': cam(t-.15,1,[-63.5,-38.6],5200,True)
    elif 'lat' in o:
        for j,(z,q) in enumerate(ml): cam(max(q-.12,t-.1),.6,GR[z][0],GR[z][1],j>0);ME.append([z,round(q,3)])
        cam(ml[-1][1]+1.3,1.5,'G',0);CAM[-1].append(-50)
    elif o.get('g'):
        cam(t-.25,1.5,'G',0)
        if a=='h5' and HK: HK[2]=round(t+.35,3)
        if a=='f4':
            siete=set(GR)|{'AR'};mu={q[0] for q in K};viv=[z for z in P if z not in mu and z not in siete];viv.sort(key=lambda z:(hash(z)*7919)%997 if False else (ord(z[0])*31+ord(z[1])*17)%97)
            z0=t+.5;z1=txs[0][1]-.05
            for j,z in enumerate(viv): OL.append([z,round(z0+(z1-z0)*j/len(viv),3)])
    elif w!='N':
        q=CAM[-1]
        if w in ST:
            if o.get('home') : cam(t-.15,1,ST[w]['c'],casa(.95),True)
            elif q[2]!='G' and dist(q[2],H)<5: cam(t-.25,1,H,casa(.78),False)
            elif q[2]!='G': cam(t-.25,1,q[2],q[3]*.86,False)
        else:
            V=max(900,P[w]['h']*1.9,P[w]['w']*1.1,hs()*1.9);
            if P[w]['r']*2<60: V=max(700,hs()*1.9)
            q=CAM[-1];lj=q[2]=='G' or dist(q[2],P[w]['c'])>.2*q[3]
            cam(t-.06 if lj else t-.25,1,P[w]['c'],V,lj)
    else:
        if o.get('du'):
            z=o['du']
            if du is None or du[0]!=z:
                s0=t
                if 'r' in o:
                    cam(t-.15,1,H,casa(),True);idx=max(k for k,x in enumerate(ws) if x in('Le','Y'));s0=pt(idx)
                elif i in ():pass
                elif z in ('GB','UY','AM','PT','CU') : s0=t
                du=[z,s0];cam(s0-.15,1,P[z]['c'],vd(z)*1.12,CAM[-1][2]=='G' or dist(CAM[-1][2],P[z]['c'])>.2*CAM[-1][3])
            else: cam(t-.2,1,P[z]['c'],vd(z)*(.94 if CAM[-1][3]>vd(z) else 1.06),False)
        elif 'r' in o or o.get('home'):
            if o.get('home') or not kl or kl[0][1]-t>1.9: cam(t-.15,1,H,casa() if 'r' in o else casa(.82),True if 'r' in o or CAM[-1][2]=='G' else None)
        if not kl: rot()
    # ---- borrados
    if kl:
        if o.get('du') and len(kl)==1:
            k=max(kl[0][1],lastK+.8);K.append([kl[0][0],round(k,3),cur]);lastK=k;DU.append([round(du[1]-.1,3),round(k-.44,3),kl[0][0],cur,0]);du=None
        else:
            tw=dict(kl);ord_=[z for z,_ in kl]
            for gi,g in enumerate(grupos(ord_)):
                cc,V=gcv(g)
                for j,z in enumerate(g):
                    k=tw[z]+.06
                    if j==0:
                        far=CAM[-1][2]=='G' or dist(CAM[-1][2],cc)>1.15*max(V,CAM[-1][3])
                        k=max(k,t+.5,lastK+(1.06 if far else .8));dur=min(.7,k-.06-max(lastK+.3,t-.15))
                        if gi==0 and 'r' not in o and not o.get('home'): cam(t-.12,.6,cc,V)
                        else: cam(k-.06-dur,max(.3,dur),cc,V)
                    else: k=max(k,lastK+.46)
                    K.append([z,round(k,3),cur]);lastK=k
    if kl: rot()
    # fin de duelo sin borrado
    nx=G[i+1] if i+1<len(G) else None
    if du and o.get('du') and (nx is None or nx[3].get('du')!=o['du']): DU.append([round(du[1]-.1,3),round(t+d+.1,3),du[0],cur,1]);du=None
    t+=d
CAM[-1]=[CAM[-1][0],1.5,'G',-30]
nc=[]
for j,x in enumerate(CAM):
    nc.append(x);T1=CAM[j+1][0] if j+1<len(CAM) else 0
    if x[2]!='G' and T1-x[0]>5.2 and x[3]<8000:
        n=2 if T1-x[0]>9 else 1
        for z in range(1,n+1): nc.append([round(x[0]+(T1-x[0])*z/(n+1),3),1.1,x[2],round(x[3]*(.86 if z%2 else .97),1)])
CAM=nc
qs=[l['t'] for l in L if l['w']!='N']
for x in TX:
    n=[z for z in qs if x[0]<z<x[1]]
    if n: x[1]=round(max(n[0]-.03,x[0]+.8),3)
    n=[z[0] for z in RO if x[0]<z[0]<x[1]]
    if n: x[1]=round(n[0]-.02,3)
total=int((t+.55)*60)
TL=dict(total=total,SV=SV,L=L,K=K,CAM=CAM,RO=RO,DU=DU,TX=TX,ME=ME,OL=OL,GBH=[HK[1],HK[2]],ini=ini)
json.dump(TL,open(R+'arg_tl.json','w'),ensure_ascii=False,separators=(',',':'))
v=np.zeros(int(total/60*SR)+SR,np.float32)
for i,q in AUD:
    x=CL[i]['x'];a=int(q*SR);v[a:a+len(x)]+=x
np.save('/home/claude/v/voz.npy',v)
print('dur',total/60,'K',len(K),'OL',len(OL),'vivos fin',195-len(K)-len(OL),'CAM',len(CAM),'DU',len(DU))
ts=[k[1] for k in K];assert ts==sorted(ts);cs=[x[0] for x in CAM];assert cs==sorted(cs),[(a,b) for a,b in zip(cs,cs[1:]) if b<a]
big=[(round(b-a,1),round(a,1)) for a,b in zip(cs,cs[1:]) if b-a>7];print('planos largos',big)
