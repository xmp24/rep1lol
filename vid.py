import json,sys,math,subprocess,cv2,numpy as np,bisect,functools
from mapa import *; from ui import *
T=json.load(open('tl.json')); B,S,X,CA,YR=T['B'],T['S'],T['X'],T['C'],T['Y']; FPS=60
BL,AM,VE,RO=(255,255,255),(255,214,51),(92,226,128),(255,86,86); cl=lambda x:max(0.,min(1.,x)); eo=lambda x:1-(1-cl(x))**3
def ss_(x): x=cl(x); return x*x*x*(x*(6*x-15)+10)
def bk(x): x=cl(x); return 1+2.2*(x-1)**3+1.2*(x-1)**2 if x>0 else 0
def usd(v): return f'${v/1000:.1f}T' if v>=1000 else f'${v:.0f}B' if v>=10 else f'${v:.1f}B' if v>=1 else f'${v*1000:.0f}M'
NM=lambda c:N.get(c,c)
# cámara: interpolación suave entre planos y filtro final
def _cam():
    n=int(T['total']*FPS)+2; o=np.zeros((n,3)); cur=np.array([S[0][1],S[0][2],math.log(S[0][3])]); j=0; ini=cur.copy(); tk=0.
    for f in range(n):
        t=f/FPS
        while j<len(S) and S[j][0]<=t: ini=cur.copy(); tk=S[j][0]; j+=1
        s=S[max(0,j-1)]; z=math.log(s[3]); d=max(.02,s[4])*1.15; u=ss_((t-tk)/d); fin=np.array([s[1],s[2],z]); dist=math.hypot(fin[0]-ini[0],fin[1]-ini[1])*math.exp(min(ini[2],z)); arco=-min(.55,dist/2600)*math.sin(math.pi*u)
        # posición interpolada según zoom para no barrer de lado
        k=u if abs(z-ini[2])<.05 else (math.exp(-ini[2])-math.exp(-(ini[2]+(z-ini[2])*u)))/(math.exp(-ini[2])-math.exp(-z)); k=.5*k+.5*u
        cur=np.array([ini[0]+(fin[0]-ini[0])*k,ini[1]+(fin[1]-ini[1])*k,ini[2]+(z-ini[2])*u+arco+.011*max(0,t-tk-d)]); o[f]=cur
    w=np.hanning(15); w/=w.sum(); p=np.pad(o,((7,7),(0,0)),mode='edge'); return np.stack([np.convolve(p[:,i],w,'valid') for i in range(3)],1)
CAM=_cam(); KC=[k for k in C if due(k)]; NEU=[k for k in C if not due(k)]
EV={c:[] for c in P}
for b in B:
    m=C[b['o']]['c']; cs=b['cs']; 
    for c in cs:
        r=0 if len(cs)==1 else .55*(cs.index(c))/len(cs); fb=C[c]['fb']; x=min(max(m[0],fb[0]),fb[2]); y=min(max(m[1],fb[1]),fb[3]); R=max(math.hypot(x-X_,y-Y_) for X_ in(fb[0],fb[2]) for Y_ in(fb[1],fb[3])); EV[c].append((b['t']+r,b['d'],b['o'],b['q'],x,y,R))
TB=[b['t'] for b in B]
def estado(t):
    g={c:P[c] for c in P}; n={c:1 for c in P}
    for b in B:
        if b['t']>t: break
        g[b['o']]+=g.pop(b['q']); n[b['o']]+=n.pop(b['q'])
    return g,n
@functools.lru_cache(4)
def est_i(i): return estado(TB[i-1] if i else -1)
FL={}
def flag(c,w):
    lv=64 if w<80 else 160 if w<200 else 420 if w<620 else 1100
    if (c,lv) not in FL:
        im=cv2.imread(f'assets/flags/{c.lower()}.png'); h=max(8,int(lv*.667)); FL[c,lv]=cv2.resize(im,(lv,h),interpolation=cv2.INTER_AREA if im.shape[1]>lv else cv2.INTER_CUBIC)
    return FL[c,lv]
OC=None
def oceano(cx,cy,z):
    global OC
    if OC is None:
        g=np.linspace(0,1,H)[:,None]; xx=np.linspace(-1,1,W)[None]; v=1-.28*(xx**2)-.22*((g-.5)*2)**2; OC=np.clip(np.stack([v*196,v*(128+18*g),v*(38+10*g)],-1),0,255).astype(np.uint8)
    F=OC.copy()
    paso=15 if z<3 else 5 if z<8 else 2.5
    for lo in np.arange(-180,196,paso):
        x=(((lo-L0)/360*W)-cx)*z+CX
        if 0<=x<W: cv2.line(F,(int(x),0),(int(x),H),(214,148,62),1,cv2.LINE_AA)
    for la in np.arange(-60,85,paso):
        y=(pr([0,la])[1]-cy)*z+CY
        if 0<=y<H: cv2.line(F,(0,int(y)),(W,int(y)),(214,148,62),1,cv2.LINE_AA)
    return F
CX,CY=850,590; Q=16
def pinta(F,o,polys,bbs,fbx,clip=None,al=None):
    """rellena polys (pantalla) con la bandera de o ajustada a fbx"""
    x0=max(0,int(min(p[0][:,0].min() for p in polys))-2); y0=max(0,int(min(p[0][:,1].min() for p in polys))-2); x1=min(W,int(max(p[0][:,0].max() for p in polys))+3); y1=min(H,int(max(p[0][:,1].max() for p in polys))+3)
    if x1<=x0 or y1<=y0: return
    m=np.zeros((y1-y0,x1-x0),np.uint8); ps=[np.round((r-[x0,y0])*Q).astype(np.int32) for p in polys for r in p]
    if len(ps)<60: cv2.fillPoly(m,ps,255,cv2.LINE_AA,4)
    else:
        for p in polys: 
            q=np.zeros_like(m) if len(p)>1 else m; cv2.fillPoly(q,[np.round((r-[x0,y0])*Q).astype(np.int32) for r in p],255,cv2.LINE_AA,4)
            if q is not m: m=cv2.max(m,q)
    if clip is not None:
        x,y,r=clip; c=np.zeros_like(m); cv2.circle(c,(int((x-x0)*Q),int((y-y0)*Q)),int(max(.1,min(r,30000))*Q),255,-1,cv2.LINE_AA,4); m=cv2.bitwise_and(m,c)
    bw,bh=fbx[2]-fbx[0],fbx[3]-fbx[1]; f=flag(o,bw); fh,fw=f.shape[:2]; k=max(bw/fw,bh/fh); mx,my=(fbx[0]+fbx[2])/2,(fbx[1]+fbx[3])/2
    M=np.float32([[1/k,0,fw/2+(x0-mx)/k],[0,1/k,fh/2+(y0-my)/k]]); g=cv2.warpAffine(f,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT_101)
    d=F[y0:y1,x0:x1]; a=cv2.merge([m]*3); d[:]=cv2.add(cv2.multiply(d,255-a,scale=1/255),cv2.multiply(g,a,scale=1/255))
def mapa_(F,t,cx,cy,z):
    lv=0 if z<1.9 else 1 if z<5 else 2 if z<14 else 3; vis=[]; tf=lambda r:(r-[cx,cy])*z+[CX,CY]
    for k in KC+NEU:
        q=C[k]; fb=q['fb']
        if (fb[2]-cx)*z+CX<-5 or (fb[0]-cx)*z+CX>W+5 or (fb[3]-cy)*z+CY<-5 or (fb[1]-cy)*z+CY>H+5: continue
        ps=[]
        for i,p in q['lod'][lv]:
            b=q['bb'][i]
            if (b[2]-cx)*z+CX<-2 or (b[0]-cx)*z+CX>W+2 or (b[3]-cy)*z+CY<-2 or (b[1]-cy)*z+CY>H+2: continue
            ps.append((i,[tf(r) for r in p]))
        if ps: vis.append((k,ps))
    # sombra
    for k,ps in vis:
        for i,p in ps: cv2.polylines(F,[np.round((p[0]+[0,2+z*.5])*Q).astype(np.int32)],True,(120,66,16),max(2,int(2+z*.35)),cv2.LINE_AA,4)
    for k,ps in vis:
        d=due(k); q=C[k]; sb=lambda b:((b[0]-cx)*z+CX,(b[1]-cy)*z+CY,(b[2]-cx)*z+CX,(b[3]-cy)*z+CY)
        if d is None:
            for i,p in ps: cv2.fillPoly(F,[np.round(r*Q).astype(np.int32) for r in p],(205,205,205),cv2.LINE_AA,4)
            continue
        o=d; ev=None
        for e in EV[d]:
            if t>=e[0]+e[1]: o=e[2]
            elif t>=e[0]: ev=e
        gr={}
        for i,p in ps: gr.setdefault(i if q['big'][i] else q['m'],[]).append(p)
        for i,pp in gr.items():
            pinta(F,o,pp,None,sb(q['bb'][i]))
            if ev: u=(t-ev[0])/ev[1]; pinta(F,ev[2],pp,None,sb(q['bb'][i]),((ev[4]-cx)*z+CX,(ev[5]-cy)*z+CY,ev[6]*z*ss_(u)*1.04+2))
    g=1 if z<2.2 else 2 if z<8 else 3
    for k,ps in vis: cv2.polylines(F,[np.round(r*Q).astype(np.int32) for i,p in ps for r in p],True,(52,30,16),g,cv2.LINE_AA,4)
def panel(F,t,i):
    g,n=est_i(i); g=dict(g); b=B[i-1] if i else None
    top=sorted(g,key=lambda c:-g[c])[:6]; x,y=1614,268; pega(F,caja(292,58+len(top)*62,20,(24,32,66),al=225),x+146,y+(58+len(top)*62)/2); pega(F,txt('RICHEST OWNERS',29,AM,som=False),x+146,y+32)
    for j,c in enumerate(top):
        Y_=y+84+j*62; hot=b and b['o']==c and t-b['t']<.5
        if hot: pega(F,caja(276,56,12,(58,82,160),bw=0),x+146,Y_)
        pega(F,bandera(c,54,36,6,2),x+44,Y_); pega(F,txt(usd(g[c]),32,BL,som=False),x+84,Y_-2,ax=0); 
        if n[c]>1: pega(F,txt(f'x{n[c]}',26,VE,som=False),x+280,Y_-1,ax=1)
def hud(F,t,i):
    y=[k for a,k in YR if a<=t]
    if not y: return
    g,n=est_i(i); a=[a for a,k in YR if a<=t][-1]; pega(F,caja(292,112,22,(230,57,70)),1760,66); pega(F,txt(f'YEAR {y[-1]}',66,BL),1760,64,1+.35*max(0,1-(t-a)/.35))
    d=B[i-1] if i else None; q=1+(.18*max(0,1-(t-d['t'])/.2) if d else 0); pega(F,caja(292,112,22,(24,32,66)),1760,192); pega(F,txt(str(len(g)),58,AM),1698,190,q); pega(F,txt('OWNERS' if len(g)>1 else 'OWNER',27,BL,som=False),1812,176); pega(F,txt('LEFT',27,BL,som=False),1812,206)
def cartera(F,t,i):
    # comprador activo: de la compra más cercana o del turno
    ac=None
    for b in B:
        if b['t']-3.6<=t<=b['t']+1.15: 
            if ac is None or t>=b['t']-.02 or ac['o']!=b['o'] and t>=b['t']: ac=b
    c=next((q for q in CA if q['k'] in('tag',) and q['t0']<=t<=q['t1']),None)
    if c is not None: o,v=c['o'],c['w']; u=0
    elif ac is not None and t>=TB[0]-3.6: 
        o=ac['o']; u=ss_((t-ac['t'])/.6) if t>=ac['t'] else 0; v=ac['w0']+(ac['w1']-ac['w0'])*u
    else: return
    pega(F,caja(470,128,26,(24,32,66)),262,78); pega(F,bandera(o,112,76,10,4),94,78); pega(F,txt(f"{NM(o).upper()}'S WALLET" if len(NM(o))<9 else 'WALLET',30,BL,som=False),318,48); pega(F,txt(usd(v) if v>=.0005 else '$0',62,VE if u==0 or u==1 else AM),318,96)
def cab(c,cx,cy,z): p=C[c]['c']; return (p[0]-cx)*z+CX,(p[1]-cy)*z+CY,C[c]['r']*z
def monedas(F,t,cx,cy,z):
    for b in B:
        if not b['big'] or not b['t']-.75<t<b['t']+.35: continue
        x0,y0,_=cab(b['o'],cx,cy,z); x1,y1,_=cab(b['q'],cx,cy,z); x0=min(max(x0,60),1540); y0=min(max(y0,160),1040)
        for k in range(16 if b['big']==1 else 60):
            u=(t-b['t']+.75-k*.027*(1 if b['big']==1 else .3))/.52
            if 0<u<1: 
                e=u*u*(3-2*u); jx=math.sin(k*2.4)*34; x=x0+(x1-x0)*e+jx*(1-e*.6); y=y0+(y1-y0)*e-math.sin(math.pi*u)*(110+18*(k%5)); r=13+k%3*3; w=abs(math.cos(t*13+k)); cv2.ellipse(F,(int(x*16),int(y*16)),(int((r*w+2)*16),int(r*16)),0,0,360,(20,90,150),-1,cv2.LINE_AA,4); cv2.ellipse(F,(int(x*16),int(y*16)),(int(max(1,(r*w-1)))*16,int((r-3)*16)),0,0,360,(60,214,255),-1,cv2.LINE_AA,4)
def caja_bub(x,cx,cy,z):
    a,b,R=cab(x['c'],cx,cy,z); lado=1 if a<900 else -1; s,(px,py)=globo(x['s'],50 if len(x['s'])<26 else 42,lado); a=max(50,min(1540,a)); X0=max(14,min(1590-s.shape[1],a-px)); Y0=max(250,min(960-s.shape[0],b-min(R*.42,74)*1.35-4-py)); return X0,Y0,X0+s.shape[1],Y0+s.shape[0]
@functools.lru_cache(200)
def sitio(t0):
    q=next(q for q in CA if q['k']=='tag' and q['t0']==t0); cx,cy,lz=CAM[min(len(CAM)-1,int((t0+.7)*FPS))]; z=math.exp(lz); x,y,R=cab(q['c'],cx,cy,z); e=min(R*.4,74); ob=[caja_bub(k,cx,cy,z) for k in X if k['t0']<q['t1']+.3 and k['t1']>t0 and k['c'] in(q['c'],q['o'])]
    for c in(q['c'],q['o']): a,b,r=cab(c,cx,cy,z); r=max(15,min(r*.4,74)); ob.append((a-2*r,b-1.2*r,a+2*r,b+1.2*r))
    ob.append((0,0,520,150)); ob.append((1600,0,1920,1080)); ob.append((400,140,1300,240)); best=None
    for i,(dx,dy) in enumerate([(-(175+2*e),20),(175+2*e,20),(0,100+1.2*e),(-(175+2*e),110),(175+2*e,110),(0,190+e),(-(200+2*e),-90),(200+2*e,-90),(-330,60),(330,60),(0,-(130+e)),(-260,230),(260,230)]):
        X_=max(215,min(1375,x+dx)); Y_=max(330,min(985,y+dy)); r=(X_-160,Y_-82,X_+160,Y_+82); s=sum(max(0,min(r[2],o[2])-max(r[0],o[0]))*max(0,min(r[3],o[3])-max(r[1],o[1])) for o in ob)+i*250+(abs(X_-x-dx)+abs(Y_-y-dy))*30
        if best is None or s<best[0]: best=(s,dx,dy)
    return best[1:]
def cuadro(t):
    f=min(int(round(t*FPS)),len(CAM)-1); cx,cy,lz=CAM[f]; z=math.exp(lz); i=bisect.bisect_right(TB,t); g,n=est_i(i)
    duel=next((q for q in CA if q['k']=='duelo' and q['t0']<=t<q['t1']),None)
    F=oceano(cx,cy,z); mapa_(F,t,cx,cy,z)
    # ojos de los dueños
    act={x['c'] for x in X if x['t0']<=t<=x['t1']}; sold={b['q'] for b in B if b['t']<=t}
    for c in g:
        x,y,r=cab(c,cx,cy,z); mb=C[c]['mb']; w=(mb[2]-mb[0])*z
        r=min(r*.40,74)
        if c in act: r=max(r,15)
        if r<5.5 or not(-60<x<W+60 and -60<y<H+60): continue
        h=sum(map(ord,c))*.37; ab=0 if (t*1+h)%3.4<.11 else 1; en=next((b for b in B if b['q']==c and 0<b['t']-t<2.2),None); s=next((x_ for x_ in X if x_['c']==c and x_['t0']<=t<=x_['t1']),None); ca='m' if en else 'c' if any(b['o']==c and 0<b['t']-t<2.6 for b in B if b['big']) else 'n'
        mx,my=math.sin(t*.9+h)*.5,math.sin(t*.7+h*2)*.25
        if en: X_,Y_,_=cab(en['o'],cx,cy,z); dd=math.hypot(X_-x,Y_-y)+1; mx,my=(X_-x)/dd*.9,(Y_-y)/dd*.8
        bo=abs(math.sin((t-s['t0'])*9))*r*.28*max(0,1-(t-s['t0'])/1.3) if s else 0
        ojos(F,x,y-bo+math.sin(t*2.2+h)*r*.05,r,mx,my,ab,ca)
    for b in B:   # aviso en países pequeños
        u=(t-b['t'])/1.15
        if 0<=u<1 and b['big']==0:
            x,y,r=cab(b['q'],cx,cy,z); k=eo(u*3); al=cl((1-u)*4); R=int(18+44*eo(u)); 
            if not(-50<x<1590 and 100<y<H+20): continue
            if u<.5: cv2.circle(F,(int(x),int(y)),R,(255,255,255),max(1,int(5*(1-u*2))),cv2.LINE_AA)
            pega(F,txt(NM(b['q']),36,BL),x,y-34-10*k,bk(u*5),al); pega(F,txt(usd(b['p']),34,AM),x,y+4-10*k,bk(u*5),al)
    monedas(F,t,cx,cy,z); lim=lambda v,a,b:max(a,min(b,v))
    pan=t>=YR[0][0]+2.2 and not duel and not any(q['k'] in('tabla','final','cierre','quiz') and q['t0']<=t<q['t1'] for q in CA)
    if pan: panel(F,t,i)
    if t>=YR[0][0] and not any(q['k'] in('final','cierre') and q['t0']<=t<q['t1'] for q in CA): hud(F,t,i); 
    if pan: cartera(F,t,i)
    for q in CA:
        if not q['t0']<=t<q['t1']: continue
        u=t-q['t0']; r=q['t1']-t; k=bk(u/.2)*(1 if r>.12 else cl(r/.12)); K=q['k']
        if K=='tag':
            x,y,R=cab(q['c'],cx,cy,z); dx,dy=sitio(q['t0']); x=lim(x+dx,215,1375); y=lim(y+dy,330,985); s=txt(usd(q['p']),76,(24,28,50),b=0,som=False); w=max(s.shape[1]+70,txt(NM(q['c'])+(f" +{q['n']-1}" if q['n']>1 else ''),40).shape[1]+60); pega(F,caja(w,146,26,(255,214,51),bw=7),x,y,k,1,-2+math.sin(t*3)*1.5); nm=txt(NM(q['c'])+(f" +{q['n']-1}" if q['n']>1 else ''),40,(24,28,50),b=0,som=False); pega(F,nm,x,y-40,k,1,-2+math.sin(t*3)*1.5); pega(F,s,x,y+18,k,1,-2+math.sin(t*3)*1.5)
        elif K=='sold': x,y,R=cab(q['c'],cx,cy,z); kk=2.4-1.4*eo(u/.16); pega(F,sello('SOLD!',(255,255,255),(230,57,70)),lim(x,260,1330),lim(y+10,320,960),kk*(1 if r>.1 else r/.1),cl(u/.08),-11)
        elif K=='caro': x,y,R=cab(q['c'],cx,cy,z); kk=2.2-1.2*eo(u/.16); pega(F,sello(q['s'],(255,255,255),(70,76,104)),790,985 if y<800 else 230,kk*.9,cl(u/.08),-3+(math.sin(u*50)*3*max(0,1-u/.4)))
        elif K=='nota': s=txt(q['s'],50 if len(q['s'])<44 else 42,(24,28,50),b=0,som=False); pega(F,caja(s.shape[1]+60,84,24,(255,255,255)),850,192,k); pega(F,s,850,190,k)
        elif K=='turno': s=txt(f"{NM(q['c']).upper()}'S TURN",74,AM); o=(1-eo(u/.25))*-1000+(cl(1-r/.2)**2)*1700; pega(F,caja(s.shape[1]+190,130,30,(24,32,66)),850+o,330); pega(F,bandera(q['c'],108,72,10,4),850+o-s.shape[1]/2-8,330); pega(F,s,850+o+62,330)
        elif K=='anio': pega(F,txt(f"YEAR {q['n']}",230,AM),850,470,bk(u/.22)*(1 if r>.12 else r/.12),1,-3); pega(F,txt(q['s'],66,BL),850,650,bk((u-.25)/.2)*(1 if r>.12 else r/.12))
        elif K=='h1':
            for j,(c,p) in enumerate([('BR',0),('IN',0),('RU',0),('AU',0),('DE',0),('NG',0),('JP',0),('MX',0)]):
                x,y,_=cab(c,cx,cy,z); kk=bk((t-.35-j*.16)/.2)*(1 if r>.15 else r/.15); s=txt(usd(P[c]),40,(24,28,50),b=0,som=False)
                if kk>0: pega(F,caja(s.shape[1]+36,62,18,(255,214,51),bw=5),x,y+38,kk,1,-3+j%3*3); pega(F,s,x,y+37,kk,1,-3+j%3*3)
            pega(F,txt('EVERY COUNTRY',150,BL),960,190,1.25-.25*eo(u/.2)); pega(F,txt('IS FOR SALE',190,AM),960,345,bk((u-.12)/.22) if u>.12 else 0,1,-2)
        elif K=='h2':
            x,y,_=cab('US',cx,cy,z); pega(F,txt("USA can spend $4.9T a year",78,BL),960,140,k); x1,y1,_=cab('CA',cx,cy,z)
            if u>.5: kk=bk((u-.5)/.2); s=txt('CANADA $2.5T',62,(24,28,50),b=0,som=False); pega(F,caja(s.shape[1]+50,96,24,(255,214,51)),x1,y1+95,kk,1,-3); pega(F,s,x1,y1+94,kk,1,-3)
            if u>1.7: pega(F,txt('So... what stops it?',96,AM),960,930,bk((u-1.7)/.2)*(1 if r>.12 else r/.12),1,-2)
        elif K=='h3': pega(F,txt('197 owners',150,BL),960,360,k); pega(F,txt('10 years',150,BL),960,520,bk((u-.7)/.2)*(1 if r>.12 else r/.12)); pega(F,txt('Who ends up owning the world?',104,AM),960,730,bk((u-1.7)/.22)*(1 if r>.12 else r/.12),1,-2)
        elif K=='regla':
            y=330+q['i']*205; o=(1-eo(u/.28))*-1300; col=[(255,214,51),(92,226,128),(255,120,90)][q['i']]; pega(F,caja(1240,176,34,(24,32,66)),960+o,y); pega(F,caja(330,140,26,col),540+o,y); pega(F,txt(q['s'],70,(24,28,50),b=0,som=False),540+o,y); s=txt(q['z'],52,BL); pega(F,s,1145+o,y,min(1,800/s.shape[1]))
        elif K=='tabla':
            pega(F,caja(1130,800,40,(24,32,66),al=238),850,590,k); pega(F,txt(q['s'],84,AM),850,258,k); top=sorted(g,key=lambda c:-g[c])[:7]; mxv=g[top[0]]
            for j,c in enumerate(top):
                kk=eo((u-.25-j*.09)/.3); 
                if kk<=0: continue
                y=350+j*76; pega(F,bandera(c,84,56,8,3),370,y,kk); w=int(max(20,540*math.sqrt(g[c]/mxv)*kk)); pega(F,caja(w,50,12,[(255,214,51),(255,120,90),(92,226,128),(96,170,255)][j%4],bw=4),440,y,ax=0); s=txt(usd(g[c]),44,BL); pega(F,s,1098,y,kk); pega(F,txt(f'{n[c]} countries',34,VE,som=False),1292,y,kk)
            nx=sum(1 for b in B if b['t']<=t); pega(F,txt(f'{len(g)} owners left',62,BL),850,925,bk((u-1.)/.2))
        elif K=='quiz':
            F[:]=cv2.convertScaleAbs(F,alpha=.45); pega(F,txt('Who will own the world?',120,AM),850,250,k)
            for j,c in enumerate(['US','CN','DE','BR']): kk=bk((u-.5-j*.3)/.22); x=310+j*360; pega(F,caja(320,330,34,(24,32,66)),x,560,kk); pega(F,bandera(c,230,154,16,6),x,520,kk); pega(F,txt(f"{'ABCD'[j]}. {NM(c)}",50,BL),x,665,kk)
            if u>2.6: pega(F,txt('Comment before Year 4 starts!',70,BL),850,850,bk((u-2.6)/.2)); w=int(1200*cl(r/3.5)); w>40 and pega(F,caja(w,34,16,(92,226,128),bw=5),250,940,ax=0)
        elif K=='duelo':
            pega(F,txt('ONLY 2 OWNERS LEFT',104,AM),850,110,k); ah=q['ah']; j=min(4,max(0,int((u-6.1)/2.6)+1)) if u>3.5 else 0; j=min(j,len(ah)-1); fr=cl((u-6.1-(j-1)*2.6)/1.3) if j else 1
            for a,(c,o,me,ot) in enumerate([('US','CN',1,q['cn']),('CN','US',2,q['us'])]):
                x=440+a*820; v=ah[j-1][me]+(ah[j][me]-ah[j-1][me])*ss_(fr) if j else ah[0][me]; kk=bk((u-.4-a*.5)/.25); pega(F,caja(760,330,36,(24,32,66),al=240),x,870,kk); pega(F,bandera(c,150,100,14,5),x-270,780,kk); pega(F,txt(f"{q['nus'] if a==0 else q['ncn']} countries",48,VE),x+80,752,kk); pega(F,txt(f'needs {usd(ot)}',48,BL),x+80,808,kk); pega(F,txt('SAVED',36,BL),x-270,884,kk); pega(F,txt(usd(v),66,AM),x+60,884,kk)
                if kk>.9: pega(F,caja(690,62,20,(60,70,110),bw=5),x,975); w=int(680*cl(v/ot)); w>40 and pega(F,caja(w,52,16,(92,226,128) if a==0 else (255,120,90),bw=4),x-340,975,ax=0); pega(F,txt(f'{min(100,int(100*v/ot))}%',42,BL),x,974)
        elif K=='final':
            pega(F,txt('USA OWNS THE WORLD',150,AM),960,230,k*(1+.015*math.sin(t*6)),1,-2); pega(F,txt(f"{usd(q['us'])}. 197 countries. 10 years.",84,BL),960,390,bk((u-.5)/.22))
            if u>1.8: pega(F,txt('And nobody left to sell to.',84,BL),960,900,bk((u-1.8)/.22))
        elif K=='cierre': pega(F,txt('Which country would YOU',118,BL),960,430,k); pega(F,txt('buy first?',170,AM),960,600,bk((u-.25)/.22),1,-3)
    for x in X:
        if x['t0']<=t<=x['t1']:
            u=t-x['t0']; a,b,R=cab(x['c'],cx,cy,z); lado=1 if a<900 else -1; s,(px,py)=globo(x['s'],50 if len(x['s'])<26 else 42,lado); a=lim(a,50,1540); top=250 if not duel else 200; yb=b-min(R*.42,74)*1.35-4; X0=lim(a-px,14,1590-s.shape[1]); Y0=lim(yb-py,top,960-s.shape[0]); k=bk(u/.2)*(1 if x['t1']-t>.1 else cl((x['t1']-t)/.1)); pega(F,s,X0+s.shape[1]/2,Y0+s.shape[0]/2,k)
    return F
@functools.lru_cache(20)
def sello(s,c,bg): a=txt(s,120 if len(s)<8 else 78,c); o=caja(a.shape[1]+60,a.shape[0]+26,24,bg,borde=(255,255,255),bw=8).copy(); pega(o,a,o.shape[1]/2,o.shape[0]/2); return o
if __name__=='__main__' and sys.argv[1]=='f':
    import time,os; os.makedirs('/dev/shm/buys',exist_ok=True)
    for a in sys.argv[2:]: t0=time.time(); F=cuadro(float(a)); cv2.imwrite(f'/dev/shm/buys/{float(a):07.2f}.jpg',F,[1,88]); print(a,round(time.time()-t0,2),end=' ',flush=True)
if __name__=='__main__' and sys.argv[1]=='r':
    f0,f1,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','faster','-crf','18','-maxrate','12M','-bufsize','24M','-pix_fmt','yuv420p','-g','120','-bf','2',out],stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(cv2.cvtColor(cuadro(f/60),cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); sys.exit(p.wait())
