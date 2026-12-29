import json,subprocess,sys,math,pickle,numpy as np,soundfile as sf
G3=json.load(open('g3.json'));L,EV=G3['L'],G3['EV'];SR=48000;VN,VP,XG=[float(x) for x in sys.argv[1:4]];GEO=pickle.load(open('geo2.pkl','rb'))
def vel(x,v): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={v}','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
def lim(x): n=len(x)//240;e=np.sqrt((x[:n*240].reshape(n,240)**2).mean(1));on=np.where(e>max(np.percentile(e,95)*.05,1e-3))[0];return x[max(0,on[0]*240-900):on[-1]*240+2600]
BUD=dict(US=30,CN=19,DE=4.7,IN=4.1,JP=4.2,GB=3.8,FR=3.2,IT=2.4,CA=2.2,BR=2.2,RU=2.1,ES=1.8,KR=1.8,AU=1.8,MX=1.8,TR=1.4,ID=1.4,NL=1.2,SA=1.1,PL=1,CH=.95,SE=.66,NO=.5,DK=.45,FI=.3,AR=.68,UY=.08,NG=.24,GH=.11,EG=.35,GR=.26,NP=.04,MC=.01,LU=.09,NZ=.26,QA=.22,PT=.31,BE=.66,ZA=.4,MG=.02,KE=.13,TH=.53,VN=.48,MY=.44,PH=.49,CO=.42,PE=.3,CL=.34,CZ=.35,KZ=.3,MN=.02,BO=.05,IE=.58,IS=.035,PK=.4,LK=.09,AT=.53,HR=.09,PG=.03)
b=dict(BUD);own={};HIS=[];MON={};SP=[];tot=0;I=[];VO={};AU={};CAM=[];HUD=[];MUS=[];HEAD=[];BUY=[];SELLO=[];REB=[];SUB=[];REL=[];FX=[];X={'eti':-99.};CART=[]
def dinero(c,t,v,du=.8): MON.setdefault(c,[]).append((round(t,3),du,round(b[c],5),round(v,5)));b[c]=v
def toma(c,o,t,ord_=0):
    g=[c]+[k for k,w in own.items() if w==c and k!=o]
    if 'DK' in g: g.append('GL')
    for n,k in enumerate(g): HIS.append((k,o,round(t+min(1.,.22*n),3)));own[k]=o
def gasta(t,p):
    global tot;SP.append((round(t,3),round(tot,4),round(tot+p,4)));tot+=p
nb=0
CAJA=['ching1','ching2','ching3'];TH=['selosuave']*3
def compra(t,o,v,p,pag=None,dif=None):
    global nb
    pag=pag or [o];s=sum(b[c] for c in pag)
    for c in pag: q=p/len(pag) if len(pag)==3 else p*b[c]/s; assert b[c]-q>-1e-6,(o,v,p,b[c]); dinero(c,t+.05,max(0,b[c]-q))
    gasta(t+.5,p);BUY.append(dict(t=round(t,3),b=o,v=v,p=p));FX.append((CAJA[nb%3],t+.02,.36));FX.append((['wh1','wh2','wh3'][nb%3],t+.10,.05));FX.append((TH[nb%3],t+1.0,.17));nb+=1
t=.12;pe=0.;byn={}
for e in EV: byn.setdefault(e['n'],[]).append(e)
def grupo(n,te,sig):
    """coloca los sucesos entre frases; devuelve cuando puede empezar la siguiente"""
    cur=te;E=byn.get(n,[])
    for i,e in enumerate(E):
        k,a=e['k'],e['a'].split();sg=E[i+1]['k'] if i+1<len(E) else ''
        if k=='@cam': CAM.append((round(cur-.18,3),e['a']));cur+=.42*XG
        elif k=='@hud': HUD.append((round(cur-.1,3),a))
        elif k=='@mus': MUS.append((round(max(0,cur-.25),3),e['a']))
        elif k[:4]=='!buy':
            p=float(a[2]);o,v=a[0],a[1]
            if k=='!buy4': compra(cur,o,v,p,['SE','NO','DK','FI']);HIS.append(('ES','SE',cur));HIS.append(('PT','NO',cur+.35));own['ES']='SE';own['PT']='NO'
            elif k=='!buy3': compra(cur,o,v,p,['KZ','MN','BO']);toma(v,o,cur)
            elif k=='!buy4b': compra(cur,o,v,p);[toma(c,o,cur+.25*j) for j,c in enumerate(('SE','NO','DK','FI'))]
            else: compra(cur,o,v,p);toma(v,o,cur) if v!=o else (HIS.append((v,o,cur)),own.__setitem__(v,o))
            resta=[q['k'] for q in E[i+1:]];cur+=.45 if (sg[:4]=='!buy' or (not resta and sig)) else 1.45 if '@cam' in resta else .85*XG
        elif k=='!plata':
            v=tot if a[1]=='TOTAL' else float(a[1]);
            if a[0]=='FR': gasta(cur+.4,b['FR'])
            if a[1]=='TOTAL': X['TOTAL']=round(tot,3);X['tch']=cur;b['CH']=0.
            dinero(a[0],cur,v,2.2 if a[1]=='TOTAL' else .9);cur+=2.3 if a[1]=='TOTAL' else .55;FX.append(('monbucle' if a[1]=='TOTAL' else 'k_chips',cur-(2.2 if a[1]=='TOTAL' else .5),.15))
        elif k=='!sello': SELLO.append((round(cur,3),a[0],' '.join(a[1:])));FX.append(('sello',cur+.02,.22));cur+=.35
        elif k=='!rebaja': REB.append((round(cur,3),a[0],a[1]));FX.append(('spop',cur,.16));FX.append(('ding',cur+.12,.12));cur+=.6
        elif k=='!venta': REB.append((round(cur,3),a[0],a[1],round(cur+7.2,3)));FX.append(('spop',cur,.16));cur+=.25
        elif k=='!head': HEAD.append((round(cur-.15 if i else cur,3),e['a']));FX.append(('head',cur-.12,.10))
        elif k=='!subasta': SUB.append(dict(v=a[0],t0=round(cur,3),p=[]));FX.append(('maza2',cur,.17))
        elif k=='!puja': SUB[-1]['p'].append((round(cur-.05,3),a[0],float(a[1])));FX.append((['ding','clink','ding2'][len(SUB[-1]['p'])%3],cur-.05,.12))
        elif k=='!finsubasta': SUB[-1]['t1']=round(cur+.25,3);FX.append(('maza2',cur,.24));FX.append(('apl2' if SUB[-1]['v']=='IN' else 'apl1',cur+.35,.09));cur+=.45
        elif k=='!reloj': REL.append(dict(s=e['a'],t0=round(cur,3)));FX.append(('campana' if 'BLACK' in e['a'] else 'boom',cur,.16))
        elif k=='!finreloj':
            REL[-1]['t1']=round(cur+(.1 if 'BLACK' in REL[-1]['s'] else .3),3)
            if 'BLACK' in REL[-1]['s']: FX.append(('campana',cur,.15));FX.append(('apl1',cur+.1,.08));cur+=.5
        elif k in('!carro','!carro2'): CART.append([round(cur-.1,3),0,k[1:]]);FX.append(('wh3',cur-.05,.12));cur+=.25
        elif k=='!fincarro': CART[-1][1]=round(cur+.45,3);FX.append(('spop',cur-.55,.2));FX.append(('sello2',cur-.3,.14));cur+=.35
        elif k=='!reglas': X['reg']=round(cur,3)
        elif k=='!etiquetas': X['eti']=round(cur,3)
        elif k=='!cuenta': X['cue']=round(cur,3);cur+=.4
        elif k=='!final': X['fin']=round(cur,3)
        elif k=='!todo':
            X['todo']=round(cur+.1,3);c0=GEO['CH']['c'];v=lambda c:np.array([math.cos(math.radians(c[1]))*math.cos(math.radians(c[0])),math.cos(math.radians(c[1]))*math.sin(math.radians(c[0])),math.sin(math.radians(c[1]))])
            for c in GEO:
                if c not in('AQ','CA','NZ','CH'): HIS.append((c,'CH',round(cur+.15+1.05*math.acos(max(-1,min(1,float(v(c0)@v(GEO[c]['c']))))),3)));own[c]='CH'
            FX.append(('boom',cur+.1,.2));FX.append(('grande',cur+.15,.2));cur+=1.7
        elif k=='!resto':
            R=[c for c in GEO if own.get(c,c)==c and c not in('AQ','CH','CA','NZ','US','CN','GL','NC')];us=[c for c in R if not(GEO[c]['c'][0]>45 or c=='RU')];cn=[c for c in R if c not in us];print('resto',len(us),len(cn));X['resto']=round(cur,3)
            for o,Q in(('US',us),('CN',cn)):
                O=GEO[o]['c'];Q.sort(key=lambda c:abs(GEO[c]['c'][0]-O[0])+abs(GEO[c]['c'][1]-O[1]));gasta(cur+.6+(o=='CN')*.6,b[o]);dinero(o,cur+.1+(o=='CN')*.5,0.,2.4)
                for i_,c in enumerate(Q): toma(c,o,cur+.1+(o=='CN')*.5+2.2*i_/len(Q))
            FX.append(('monbucle',cur+.1,.13));FX.extend((CAJA[j%3],cur+.3+j*.45,.22) for j in(0,1,2));cur+=1.5
        elif k=='!fx':
            n_=a[0];FX.append(({'rasca':'rasca','sube':'sube','mal':'mal','tension':'boveda' if 'tch' not in X and own.get('CA') and tot>40 else 'tens','boom':'boom'}[n_],cur-.05,{'boveda':.2}.get(n_,.15)))
            if n_=='rasca': cur+=.35
    return cur
for k,l in enumerate(L):
    cur=grupo(k,pe,l['j']);x=lim(vel(sf.read(f'/home/claude/tts/wb/{l["id"]}.wav')[0],(VN if l['c']=='N' else VP)*(1.18 if len(l['tx'])>50 and l['c']!='N' else 1)));f=SR//60;m=len(x)//f;en=np.sqrt((x[:m*f].reshape(m,f)**2).mean(1));en=(en/(np.percentile(en,95)+1e-9)).clip(0,1);VO[l['id']]=dict(c=l['c'],env=[round(float(v),2) for v in en]);AU[l['id']]=x*.11/np.sqrt((x[np.abs(x)>.01]**2).mean());d=round(len(x)/SR,2)
    if k==0: s=.12
    elif l['j']: s=max(pe-.28 if not byn.get(k) else cur,0)
    else: s=max(pe+(.24 if l['c']=='N' or L[k-1]['c']=='N' else .15)*XG,cur)
    if l['tx']=='Hello?' : s+=.35
    I.append(dict(id=l['id'],c=l['c'],t=round(s,3),d=d,to=l['to'],tx=l['tx']));pe=max(pe,s+d)
grupo(len(L),pe,False);FIN=round(pe+.8,2)
# areas
def ar(c):
    s=0
    for R,_,_,_,_ in GEO[c]['L'][1]:
        for i,P in enumerate(R):
            lo=np.unwrap(np.arctan2(P[:,1],P[:,0]));z=P[:,2];a=abs(float(np.sum((np.roll(lo,-1)-lo)*(z+np.roll(z,-1))/2)));s+=a if i==0 else -a
    return s
AR={c:ar(c) for c in GEO if c!='AQ'};S=sum(AR.values());AR={c:round(v/S*100,3) for c,v in AR.items()};print({c:AR[c] for c in('RU','CA','US','CN','NZ','GL')})
json.dump(dict(I=I,CH=[dict(r=0,t0=0,t1=FIN,b='')],FIN=FIN,BUD=BUD,HIS=[(a,o,round(float(q),3)) for a,o,q in HIS],MON=MON,SP=SP,CAM=CAM,HUD=HUD,MUS=MUS,HEAD=HEAD,BUY=BUY,SELLO=SELLO,REB=REB,SUB=SUB,CART=CART,REL=REL,X=X,AR=AR,FX=[(f,round(q,3),g) for f,q,g in FX]),open('tl.json','w'),ensure_ascii=False)
json.dump(VO,open('vo_es.json','w'));np.savez('au.npz',**AU);print('FIN',FIN,'total',round(tot,2),{k:round(v,2) for k,v in b.items() if k in('US','CN','IN')},X)
T=sorted([x['t'] for x in BUY]+[c[0] for c in CAM]+[h[0] for h in HEAD]+[s[0] for s in SELLO+REB]+[p[0] for s in SUB for p in s['p']]);print('huecos >5s',[(round(a,1),round(b_-a,1)) for a,b_ in zip(T,T[1:]) if b_-a>5])
