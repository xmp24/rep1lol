import sys,os,json,re,importlib,numpy as np,cv2
sys.path[:0]=['/home/claude/m3/src','/home/claude/m3/scr']; cv2.setNumThreads(1)
from ui import *; import scenes as S
from functools import lru_cache
nrm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
class Film:
    def __init__(s,v):
        s.v=v; s.S=importlib.import_module(v).S; s.T=json.load(open(f'/home/claude/m3/audio/{v}_t.json')); s.n=len(s.S); s.t0=[x[0] for x in s.T]; s.t0[0]=0.; s.end=s.T[-1][1]+.7; s.t1=s.t0[1:]+[s.end]; s.miss=[]
        for i,q in enumerate(s.S): q['seed']=i*.37
        s.tr=[None]+[s.trans(i) for i in range(1,s.n)]
    def at(s,i):
        W_=s.T[i][2]
        def f(w):
            if isinstance(w,(int,float)): return float(w)
            k=nrm(str(w)); ws=[(nrm(a),t-s.t0[i]) for a,t in W_]
            for a,t in ws:
                if a==k: return max(0,t-.06)
            for a,t in ws:
                if k and (a.startswith(k) or k.startswith(a) and len(a)>3): return max(0,t-.06)
            s.miss.append((i,w)); return .2
        return f
    def trans(s,i):
        a,b=s.S[i-1],s.S[i]
        if a['kind']==b['kind']=='map':
            k,l=np.array((a['keys'][-1]+(0,)*5)[:5],float),np.array((b['keys'][0]+(0,)*5)[:5],float)
            if np.hypot(*(k[:2]-l[:2]))*111<k[2]*.12 and abs(np.log(k[2]/l[2]))<.2: return ('match',.5)
            return ('zoom',.5)
        if any(o['o']=='text' and o['style']=='stamp' and o['s'][:1].isdigit() for o in b['ov']): return ('flash',.45)
        if a['kind']=='map': return ('zoom',.44) if i%2 else ('cut',.3)
        if b['kind']=='map': return [('wipe',.5),('cut',.3),('zoom',.44),('cut',.3),('fade',.35)][i%5]
        if b['kind']=='chart' or a['kind']=='chart': return [('push',.46),('cut',.3),('fade',.35),('cut',.3),('wipe',.5)][i%5]
        return [('cut',.3),('whip',.36),('cut',.3),('fade',.35)][i%4]
    def shot(s,i,u):
        q=s.S[i]; d=s.t1[i]-s.t0[i]; at=s.at(i); u=max(0,u)
        if q['kind']=='map': f=S.shot_map(q,u,d,at)
        elif q['kind']=='img': f=S.shot_img(q,u,d,at)
        elif q['kind']=='split': f=S.shot_split(q,u,d,at)
        elif q['kind']=='montage': f=S.shot_montage(q,u,d,at)
        else:
            import charts; f=charts.draw(q,u,d,at)
        return np.ascontiguousarray(f)
    def frame(s,t):
        i=max(j for j in range(s.n) if t>=s.t0[j]-1e-6 or j==0); u=t-s.t0[i]; f=s.shot(i,u)
        if i and u<s.tr[i][1]:
            k,L=s.tr[i]; x=u/L; e=1-(1-x)**3
            if k=='cut': z=1+.045*(1-x)**3; f=aff(f,z)
            elif k=='flash': f=cv2.addWeighted(aff(f,1+.12*(1-x)**3),1,np.full_like(f,255),.8*(1-x)**2,0)
            else:
                g=s.shot(i-1,s.t1[i-1]-s.t0[i-1]+u)
                if k in('fade','match'): q=x*x*(3-2*x); f=cv2.addWeighted(f,q,g,1-q,0)
                elif k=='zoom': q=x*x*(3-2*x); a=np.clip((x-.18)/.5,0,1); f=cv2.addWeighted(rad(aff(f,1+.22*(1-e)),.10*(1-x)),float(a),rad(aff(g,1+.6*q),.16*np.sin(np.pi*min(1,x+.2))),float(1-a),0)
                elif k=='whip':
                    o=int(W*(x*x*x*(x*(6*x-15)+10))); c=np.hstack([g,f])[:,o:o+W]; b=int(150*np.sin(np.pi*x))+1; f=cv2.blur(c,(b,1)) if b>3 else c
                elif k=='push': o=int(H*(x*x*x*(x*(6*x-15)+10))); c=np.vstack([g,f])[o:o+H]; b=int(90*np.sin(np.pi*x))+1; f=cv2.blur(c,(1,b)) if b>3 else c
                elif k=='wipe':
                    q=x*x*(3-2*x); X=(np.arange(W)[None]+(np.arange(H)[:,None]-540)*.35); X=X if i%2 else W-X; p=-260+q*(W+520); m=np.clip((p-X)/3,0,1)[...,None].astype(np.float32); edge=np.exp(-((X-p)/16)**2)[...,None].astype(np.float32); f=np.clip(f*m+aff(g,1+.05*q)*(1-m)+edge*np.array([235,245,255],np.float32)*.55,0,255).astype(np.uint8)
        if t<.25: f=cv2.addWeighted(f,1,np.full_like(f,255),.35*(1-t/.25),0)
        if t>s.end-.35: f=(f*clamp((s.end-t)/.35)).astype(np.uint8)
        return f
def aff(f,z): return cv2.warpAffine(f,cv2.getRotationMatrix2D((W/2,H/2),0,float(z)),(W,H),borderMode=cv2.BORDER_REFLECT) if abs(z-1)>.001 else f
def rad(f,a):
    if a<.012: return f
    s=cv2.resize(f,(W//2,H//2)); o=np.zeros(s.shape,np.float32)
    for k in range(7): o+=cv2.warpAffine(s,cv2.getRotationMatrix2D((W/4,H/4),0,1+a*k/6),(W//2,H//2),borderMode=cv2.BORDER_REFLECT)
    return cv2.resize((o/7).astype(np.uint8),(W,H))
def sheet(v,ts,out,cols=5,w=480):
    from multiprocessing import Pool
    with Pool(2) as p: Q=p.starmap(_one,[(v,t,w) for t in ts])
    Q+=[Q[0]*0]*(-len(Q)%cols); cv2.imwrite(out,np.vstack([np.hstack(Q[i:i+cols]) for i in range(0,len(Q),cols)]),[1,86])
@lru_cache(3)
def film(v): return Film(v)
def _one(v,t,w):
    F=film(v); f=cv2.resize(F.frame(t),(w,w*9//16),interpolation=3); i=max(j for j in range(F.n) if t>=F.t0[j]); s=f'{i} {t:.1f}'; cv2.putText(f,s,(4,w*9//16-6),0,.45,(0,0,0),3); cv2.putText(f,s,(4,w*9//16-6),0,.45,(255,255,255),1); return f
if __name__=='__main__':
    v,mode=sys.argv[1:3]; F=film(v)
    if mode=='shots': # shots kind frac out
        kinds=sys.argv[3].split(','); fr=[float(x) for x in sys.argv[4].split(',')]; ids=[i for i in range(F.n) if F.S[i]['kind'] in kinds]
        if len(sys.argv)>6: a,b=map(int,sys.argv[6].split(':')); ids=ids[a:b]
        sheet(v,[F.t0[i]+(F.t1[i]-F.t0[i])*x for i in ids for x in fr],sys.argv[5])
    for i in range(F.n):
        q=F.S[i]
        for w in [o.get('at') for o in q['ov']]+q.get('words',[]): 
            if w: F.at(i)(w)
    print('miss',set(F.miss))
