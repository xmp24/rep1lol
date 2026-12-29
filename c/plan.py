"""plan.py -> plan.json: tiempos absolutos de líneas, planos, rótulos y actos"""
import json,re,difflib,wave,numpy as np
from escenas import E
FPS=30; L={l['id']:l for l in json.load(open('../L.json'))}; PAL=json.load(open('../pal.json')); nz=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
def wav(i):
    w=wave.open(f'../w2/{i}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; return a,w.getframerate()
DUR={}; ENV={}
for i in L:
    a,sr=wav(i); DUR[i]=len(a)/sr; n=int(DUR[i]*FPS)+1; h=sr//FPS; e=np.array([np.sqrt((a[k*h:(k+1)*h]**2).mean()+1e-9) if k*h<len(a) else 0 for k in range(n)]); p=np.percentile(e,92)+1e-6; ENV[i]=[round(float(min(1,max(0,(x/p-.12)*1.15))),2) for x in e]
_c={}
def tabla(i):
    if i in _c: return _c[i]
    tx=L[i]['tx']; W=[(m.start(),nz(m.group())) for m in re.finditer(r'\S+',tx) if nz(m.group())]; N=len(tx); pes=lambda k:len(re.sub(r'[^\w ]','',tx[:k]))+4.5*len(re.findall(r'[.,?!]+',tx[:k])); T=pes(N); t=[DUR[i]*pes(p)/T for p,_ in W]; P=PAL.get(i)
    if P:
        sm=difflib.SequenceMatcher(None,[w for _,w in W],[nz(x[0]) for x in P],autojunk=False); ok={}
        for b in sm.get_matching_blocks():
            for k in range(b.size): ok[b.a+k]=P[b.b+k][1]
        ks=sorted(ok)
        if ks: t=list(np.interp(range(len(W)),[-1]+ks+[len(W)],[0]+[ok[k] for k in ks]+[DUR[i]]))
    _c[i]=[(p,w,float(min(x,DUR[i]))) for (p,w),x in zip(W,t)]; return _c[i]
AVISO=[]
def wt(i,q):
    m=re.match(r'fin([+-][\d.]+)?$',q)
    if m: return DUR[i]+float(m.group(1) or 0)
    if re.match(r'[\d.]+$',q): return float(q)
    m=re.match(r'(.+?)(\d)?$',q); w,n=nz(m.group(1)),int(m.group(2) or 1); c=[t for _,x,t in tabla(i) if x==w] or [t for _,x,t in tabla(i) if x.startswith(w)] or [t for _,x,t in tabla(i) if w in x]
    if len(c)<n: AVISO.append((i,q)); return (c[-1] if c else DUR[i]*.5)
    return c[n-1]
HABLA='na'
def auto(i,e,t0,ult):
    c=L[i]['c']; D=DUR[i]; r=e['rep'].get(c)
    if c=='na': cic=[x for x in('W','M','D','L','R')]; base='W' if ult!='W' else 'M'
    else: base='L' if (r and (r[1]<-.5 or (c=='ma' and len(e['rep'])>2))) else 'R'
    return [(0,base)]
F=lambda s:int(round(s*FPS)); T=0.; out=dict(esc=[],lin=[],fps=FPS); SEG={}
for ie,e in enumerate(E):
    x=dict(k=e['k'],n=e['n'],i=ie,ini=F(T),planos=[],rot=[],act=[],caras=[],mus=e['mus'],ba=[]); t0=T; TL={}
    if e['k']=='set':
        x.update({k:e[k] for k in('n','v','an','lu','rep','gente','luz','amb')}); vue=e['vuelo']; T+=1.05 if vue else dict(sea=1.5,moon=.5,train=.9).get(e['n'],.35); f0=False
        if ie==0: T=.35
        key0=e['n']+(':'+e['v'] if e['v'] else ''); 
        if vue and not f0: x['planos'].append([F(t0),'V',key0,0])
        tv=t0+2.6; ult=None; an_ini={}
        for i,sp in e['ln'].items():
            pl,ca,ro,ac=(sp.split('|')+['','','',''])[:4]; D=DUR[i]; TL[i]=T; out['lin'].append(dict(id=i,c=L[i]['c'],a=F(T),b=F(T+D),e=ie)); L_=[]
            for p in pl.split():
                a,_,w=p.partition('@'); fu=a[0]=='~'; a=a.lstrip('~'); t=T+(wt(i,w)-.10 if w else 0); 
                k=key0
                if a.startswith('A.'):
                    nm=a[2:].rstrip('+'); L_.append([t,'A',f"{e['n']}-{nm}",0,a.endswith('+')]); continue
                m=re.match(r'(?:(\w+)([./]))?([A-Z])$',a); assert m,(i,p)
                if m.group(1): k=(m.group(1) if m.group(2)=='/' and m.group(1)!='cart' else e['n']+':'+m.group(1))
                L_.append([t,m.group(3),k,int(fu),False])
            if not L_: L_=[[T+t,k,key0,0,False] for t,k in auto(i,e,T,ult)]
            # planos largos: se parten en cambios suaves de cámara
            for q in L_:
                if vue and not f0 and q[0]<tv:
                    q=[tv]+q[1:]; 
                    if x['planos'] and x['planos'][-1][1]!='V' and x['planos'][-1][0]==F(tv): x['planos'].pop()
                x['planos'].append([F(q[0]),q[1],q[2],q[3],q[4]])
            for c in ca.split(): a,_,w=c.partition('@'); a,ex=a.split('='); x['caras'].append([F(T+(wt(i,w) if w else -.12)),a,ex])
            for r in ro.split(';'):
                if r.strip(): a,_,w=r.strip().rpartition('@'); t=T+wt(i,w)-.05; x['rot'].append([F(t),F(max(t+1.5,min(t+2.4,T+D+.35))),a])
            G=dict(serio=.55).get('serio' if 'serio' in ac else '',.40); fuera=[]
            for a in ac.split():
                k,_,v=a.partition(':')
                if k.startswith('gap='): G=float(k[4:]); continue
                if '=' in k and k.startswith('gente'): x['act'].append([F(T),'gente',k[6:],F(T+D)]); continue
                if not v: x['act'].append([F(T),k,'',F(T+D+G)]); continue
                who,_,w=v.partition('@'); x['act'].append([F(T+(wt(i,w) if w else 0)),k,who,F(T+D)])
            for a in ac.split():
                if a.endswith('=fuera'): fuera.append(a[:-6])
            x['act'].append([F(t0) if i==next(iter(e['ln'])) else F(T-.3),'fuera',','.join(fuera),F(T+D+G)]); T+=D+G
        T+=.55 if e['n'] not in('today','moon','metro') or ie>8 else .08
    elif e['k']=='rew':
        T+=.32*len(e['L']); x['cl']=e['L']
    else:
        x.update({k:e[k] for k in('n','ru','te','pi','sale')}); T+=.95
        for i in e['lin']: D=DUR[i]; TL[i]=T; out['lin'].append(dict(id=i,c='na',a=F(T),b=F(T+D),e=ie)); T+=D+(.7 if e['mus']=='somber' else .4)
        def ab(q): i,_,w=q.partition(':'); return F(TL[i]+(wt(i,w) if w else -.6))
        ref=e['lin'][0]; x['an']=[[ab(a) if n else F(t0),y] for n,(a,y) in enumerate(e['an'])]; x['cam']=[[ab(c[0]) if n else F(t0)]+list(c[1:]) for n,c in enumerate(e['cam'])]
        x['te']=[[F(t0) if q[-1]==ref else ab(q[-1])]+list(q[:-1]) for q in e['te']]; x['pi']=[[ab(p[3]),p[0],p[1],p[2],p[4]] for p in e['pi']]; x['ru']=[[ab(r[2])]+[r[0],r[1],r[3]]+list(r[4:]) for r in e['ru']]; T+=.55 if e['sale']!='sube' else .8
    def ab2(q): i,_,w=q.partition(':'); return F(TL[i]+(wt(i,w) if w else 0))
    x['ba']=[[ab2(b[0]),ab2(b[1]),ab2(b[2]),*b[3:]] for b in e.get('ba',())]
    x['fin']=F(T); 
    # ordenar y limpiar planos
    if e['k']=='set':
        P=[]; 
        for p in x['planos']:
            if P and p[0]-P[-1][0]<24: P.pop() if P[-1][1]!='V' else None
            P.append(p)
        if P[0][0]>x['ini']: P[0][0]=x['ini']
        Q=[]
        for a,b in zip(P,P[1:]+[[x['fin']]]):
            a=(a+[False])[:5]; Q.append(a+[b[0]])
        x['planos']=Q
    out['esc'].append(x)
LA={l['id']:l['a'] for l in out['lin']}
for x in out['esc']:
    if x['k']=='rew': x['cl']=[[LA[i]+14,y] for _,i,y in x['cl']]
out['N']=F(T+.6); out['esc'][-1]['fin']=out['N']; out['esc'][-1]['planos'][-1][5]=out['N']; out['env']=ENV; out['esc'][-1]['rot'][-1][1]=out['N']+30
json.dump(out,open('plan.json','w')); print('N',out['N'],out['N']/FPS/60,'avisos',AVISO)
l=[(p[5]-p[0])/30 for x in out['esc'] if x['k']=='set' for p in x['planos']]; print(len(l),'planos, media',np.mean(l),'max',max(l)); m=sum(x['fin']-x['ini'] for x in out['esc'] if x['k']=='map'); print('mapa %',100*m/out['N'])
print([(x['n'],p[1],round((p[5]-p[0])/30,1)) for x in out['esc'] if x['k']=='set' for p in x['planos'] if (p[5]-p[0])/30>6 or (p[5]-p[0])<20])
